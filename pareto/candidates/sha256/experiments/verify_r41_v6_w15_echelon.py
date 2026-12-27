import hashlib, json, math, struct, sys

M = 0xFFFFFFFF
M64 = 0xFFFFFFFFFFFFFFFF
DK = 0x80000000
RING_CA = 0x0B4D133C
RING_CE = 0x8AA5001A
RING_APM = 0xA2140240
RING_W17_REF = 0x9CB2D0C2
RING_W16_L = 0xFD0C39AD
RING_DW16 = 0xEEFFE000
RING_DW15 = 0x09FE0000
RING_DW14 = 0x7EABBE80
RING_DW13 = 0x20C810A2
RING_DW12 = 0xFFDFD000
RING_DW11 = 0x0C03B9A8
RING_DW10 = 0xBFFE7C41
RING_DW5 = 0x81544180
CORE_XA = 0xA2140240
CORE_M_A19 = 0x22140240
CORE_A1_19 = 0x02000040
CORE_A2_19 = 0x20140200
CORE_M_E20 = 0x00082200
CORE_E1_20 = 0x00000200
CORE_E2_20 = 0x00082000
CORE_M_E19 = 0x20040200
CORE_E1_19 = 0x20040200
CORE_E2_19 = 0x00000000
CORE_DE18 = 0x7FFFFE00
CG25_MASK_U0 = 0x58A91495
CG25_VAL_U0 = 0x50081084
CG25_MASK_U2 = 0x50A11494
CG25_VAL_U2 = 0x40001084
CG25_MASK_U4 = 0x40000200
VMASK_BR1 = 0x455CCBB0
VVAL_BR1 = 0x04004930
F15_W0 = 0x10225014
F15_VECS = {
    0: 0x00200015, 1: 0x00000002, 3: 0x00000008, 5: 0x00000020, 6: 0x00811040,
    7: 0x00000080, 8: 0x20100100, 9: 0x00000200, 10: 0x80084400, 11: 0x00000800,
    13: 0x10002000, 18: 0x00040000, 22: 0x00400000, 24: 0x05000000, 30: 0x40000000,
}
K6 = (0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004)
F13_BASE = 0x8F387479
F13_G = (0x00000080, 0x00020881, 0x00460881, 0x00C20080, 0x40C60A85)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)
IMG_DS1 = {0x00205000, 0x001FD000, 0x00203000, 0x001FB000, 0xFFE05000, 0xFFDFD000, 0xFFE03000, 0xFFDFB000}

rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
ch = lambda e, f, g: (e & f) ^ ((~e & M) & g)
mj = lambda a, b, c: (a & (b | c)) | (b & c)
ds0 = lambda w, d: (s0((w + d) & M) - s0(w)) & M
ds1 = lambda w, d: (s1((w + d) & M) - s1(w)) & M

def bw_step(cur, a1m, a1x, a2m, a2x, e1c, e1e, e2c, e2e, ba1, ba2, be1, be2, br, u):
    nxt = 0
    t = cur
    while t:
        lb = t & -t
        idx = lb.bit_length() - 1
        t ^= lb
        ca1 = (idx >> 5) & 1; ca2 = (idx >> 4) & 1; ce1 = (idx >> 3) & 1; ce2 = (idx >> 2) & 1; ceq = idx & 3
        sa1 = ba1 + u + ca1; sa2 = ba2 + u + ca2; se1 = be1 + u + ce1; se2 = be2 + u + ce2
        v = 6 + ceq + (a1m ^ (a1x & (sa1 & 1))) + (e2c ^ (e2e & (se2 & 1))) - (a2m ^ (a2x & (sa2 & 1))) - (e1c ^ (e1e & (se1 & 1))) - br
        if (v & 1) == 0:
            nc = ((v >> 1) - 2) & 3
            ns = ((sa1 >> 1) << 5) | ((sa2 >> 1) << 4) | ((se1 >> 1) << 3) | ((se2 >> 1) << 2) | nc
            nxt |= 1 << ns
    return nxt

def outer_from_u(u0, u1, u2, u3, u4, u5):
    A17 = (RING_CA + RING_W17_REF) & M; E17 = (RING_CE + RING_W17_REF) & M
    KW17L = (K[17] + RING_W17_REF) & M; KW17R = (K[17] + RING_W17_REF + DK) & M
    KW16L = (K[16] + RING_W16_L) & M; KW16R = (K[16] + RING_W16_L + RING_DW16) & M
    KW14R = (K[14] + RING_DW14) & M
    A16 = (u0 & ~(CORE_XA | CG25_MASK_U0)) | (RING_APM | CG25_VAL_U0)
    db = u1 & ~CORE_M_A19; AL15 = db | CORE_A1_19; AR15 = db | CORE_A2_19
    gb = u2 & ~(CORE_M_E20 | CG25_MASK_U2); EL16 = gb | (CORE_E1_20 | CG25_VAL_U2); ER16 = gb | (CORE_E2_20 | CG25_VAL_U2)
    hb = u3 & ~CORE_M_E19; EL15 = hb | CORE_E1_19; ER15 = hb | CORE_E2_19
    ER14 = u4 | CG25_MASK_U4; EL14 = (ER14 + CORE_DE18) & M
    AL14 = u5; AR14 = AL14 ^ DK
    a17s = (A17 - S0(A16)) & M
    T17L = (a17s - mj(A16, AL15, AL14)) & M; T17R = (a17s - mj(A16, AR15, AR14)) & M
    AL13 = (E17 - T17L) & M; AR13 = (E17 - T17R) & M
    EL13 = (T17L - S1(EL16) - ch(EL16, EL15, EL14) - KW17L) & M; ER13 = (T17R - S1(ER16) - ch(ER16, ER15, ER14) - KW17R) & M
    T16L = (A16 - S0(AL15) - mj(AL15, AL14, AL13)) & M; T16R = (A16 - S0(AR15) - mj(AR15, AR14, AR13)) & M
    AL12 = (EL16 - T16L) & M; AR12 = (ER16 - T16R) & M
    EL12 = (T16L - S1(EL15) - ch(EL15, EL14, EL13) - KW16L) & M; ER12 = (T16R - S1(ER15) - ch(ER15, ER14, ER13) - KW16R) & M
    T15L = (AL15 - S0(AL14) - mj(AL14, AL13, AL12)) & M; T15R = (AR15 - S0(AR14) - mj(AR14, AR13, AR12)) & M
    AL11 = (EL15 - T15L) & M; AR11 = (ER15 - T15R) & M
    T14L = (AL14 - S0(AL13) - mj(AL13, AL12, AL11)) & M; T14R = (AR14 - S0(AR13) - mj(AR13, AR12, AR11)) & M
    AL10 = (EL14 - T14L) & M; AR10 = (ER14 - T14R) & M
    T13L = (AL13 - S0(AL12) - mj(AL12, AL11, AL10)) & M; T13R = (AR13 - S0(AR12) - mj(AR12, AR11, AR10)) & M
    AL9 = (EL13 - T13L) & M; AR9 = (ER13 - T13R) & M
    T12L = (AL12 - S0(AL11) - mj(AL11, AL10, AL9)) & M; T12R = (AR12 - S0(AR11) - mj(AR11, AR10, AR9)) & M
    AL8 = (EL12 - T12L) & M; AR8 = (ER12 - T12R) & M
    T11L = (AL11 - S0(AL10) - mj(AL10, AL9, AL8)) & M; T11R = (AR11 - S0(AR10) - mj(AR10, AR9, AR8)) & M
    T9Lb = (AL9 - S0(AL8)) & M; T9Rb = (AR9 - S0(AR8)) & M
    CE9Lb = (T13L - S1(EL12) - K[13]) & M; CE9Rb = (T13R - S1(ER12) - K[13]) & M
    return (
        (T15L - S1(EL14) - ch(EL14, EL13, EL12) - K[15]) & M,
        (T15R - S1(ER14) - ch(ER14, ER13, ER12) - K[15] - RING_DW15) & M,
        T11L, T11R,
        (T14L - S1(EL13) - K[14]) & M, (T14R - S1(ER13) - KW14R) & M,
        EL13 & EL12, (~EL13) & M, ER13 & ER12, (~ER13) & M,
        (AL10 - S0(AL9)) & M, (AR10 - S0(AR9)) & M,
        AL9 & AL8, AL9 ^ AL8, AR9 & AR8, AR9 ^ AR8,
        AR8, AL8, ER12, EL12,
        (RING_DW5 - (CE9Rb - CE9Lb - RING_DW13) + (T9Rb - T9Lb)) & M,
    )

def adv_bit(o, b, wb, c, cur):
    EL11b,ER11b,T11L,T11R,ce10l,ce10r,cchL,mchL,cchR,mchR,ct10L,ct10R,cm98L,xm98L,cm98R,xm98R,AR8,AL8,ER12,EL12,rhs14 = o
    c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13 = [(c >> j) & 1 for j in range(14)]
    a0=(EL11b>>b)&1; a1=(ER11b>>b)&1
    el11=a0^wb^c0; nb0=((a0^1)&(wb|c0))|(wb&c0)
    er11=a1^wb^c1; nb1=((a1^1)&(wb|c1))|(wb&c1)
    t11l=(T11L>>b)&1; t11r=(T11R>>b)&1
    al7=el11^t11l^c2; nb2=((el11^1)&(t11l|c2))|(t11l&c2)
    ar7=er11^t11r^c3; nb3=((er11^1)&(t11r|c3))|(t11r&c3)
    chL=((cchL>>b)&1)^(((mchL>>b)&1)&el11); chR=((cchR>>b)&1)^(((mchR>>b)&1)&er11)
    q0=(ce10l>>b)&1; q1=(ce10r>>b)&1
    e10L=q0^chL^c4; nb4=((q0^1)&(chL|c4))|(chL&c4)
    e10R=q1^chR^c5; nb5=((q1^1)&(chR|c5))|(chR&c5)
    mL=((cm98L>>b)&1)^(((xm98L>>b)&1)&al7); mR=((cm98R>>b)&1)^(((xm98R>>b)&1)&ar7)
    p0=(ct10L>>b)&1; p1=(ct10R>>b)&1
    t10L=p0^mL^c6; nb6=((p0^1)&(mL|c6))|(mL&c6)
    t10R=p1^mR^c7; nb7=((p1^1)&(mR|c7))|(mR&c7)
    da1=e10R^t10R^c8; nb8=((e10R^1)&(t10R|c8))|(t10R&c8); ba1=da1^c10; nb10=da1&c10
    da2=e10L^t10L^c9; nb9=((e10L^1)&(t10L|c9))|(t10L&c9); ba2=da2^c11; nb11=da2&c11
    be1=e10R^c12; nb12=e10R&c12; be2=e10L^c13; nb13=e10L&c13
    ar8=(AR8>>b)&1; al8=(AL8>>b)&1; er12=(ER12>>b)&1; el12=(EL12>>b)&1
    a1m=ar8&ar7; a1x=ar8^ar7; a2m=al8&al7; a2x=al8^al7; e1c=er12&er11; e1e=er12^1; e2c=el12&el11; e2e=el12^1
    br=(rhs14>>b)&1
    if (VMASK_BR1 >> b) & 1:
        nxt = bw_step(cur, a1m, a1x, a2m, a2x, e1c, e1e, e2c, e2e, ba1, ba2, be1, be2, br, (VVAL_BR1 >> b) & 1)
    else:
        nxt = (bw_step(cur, a1m, a1x, a2m, a2x, e1c, e1e, e2c, e2e, ba1, ba2, be1, be2, br, 0)
             | bw_step(cur, a1m, a1x, a2m, a2x, e1c, e1e, e2c, e2e, ba1, ba2, be1, be2, br, 1))
    nc = nb0|(nb1<<1)|(nb2<<2)|(nb3<<3)|(nb4<<4)|(nb5<<5)|(nb6<<6)|(nb7<<7)|(nb8<<8)|(nb9<<9)|(nb10<<10)|(nb11<<11)|(nb12<<12)|(nb13<<13)
    return nc, nxt

def run_tree(o):
    stk = [(F15_W0, 0, (1<<10)|(1<<11)|(1<<12)|(1<<13), 1<<32)]
    hits = []; steps = opens = pushes = 0
    while stk:
        w, b, c, cur = stk.pop()
        while True:
            vec = F15_VECS.get(b, 0)
            wb = (w >> b) & 1
            if ((VMASK_BR1 >> b) & 1) == 0: opens += 1
            steps += 1
            c0, n0 = adv_bit(o, b, wb, c, cur)
            c1 = n1 = 0
            if vec:
                if ((VMASK_BR1 >> b) & 1) == 0: opens += 1
                steps += 1
                c1, n1 = adv_bit(o, b, wb ^ 1, c, cur)
            if b == 31:
                if n0: hits.append(w)
                if n1: hits.append(w ^ vec)
                break
            if n0 and n1:
                pushes += 1; stk.append((w ^ vec, b + 1, c1, n1))
                c, cur, b = c0, n0, b + 1
            elif n0:
                c, cur, b = c0, n0, b + 1
            elif n1:
                w ^= vec; c, cur, b = c1, n1, b + 1
            else:
                break
    return sorted(hits), steps, opens, pushes

def brute_eq14(o, w15):
    c = (1<<10)|(1<<11)|(1<<12)|(1<<13); cur = 1 << 32
    for b in range(32):
        c, cur = adv_bit(o, b, (w15 >> b) & 1, c, cur)
        if not cur: return False
    return True

def pois_tail_gt(lam, m):
    p = math.exp(-lam); s = p; t = p
    for k in range(1, m + 1):
        t *= lam / k; s += t
    return max(0.0, 1.0 - s)

def main():
    req = json.loads(sys.stdin.read())
    f15_bad = 0
    if True:
        vecs = [F15_VECS[b] for b in sorted(F15_VECS)]
        t0, t1 = (-RING_DW14) & M, (DK - RING_DW10) & M
        for i in range(0, 32768, 64):
            w = F15_W0
            for k in range(15):
                if (i >> k) & 1: w ^= vecs[k]
            if ds0(w, RING_DW15) != t0 or ds1(w, RING_DW15) != t1: f15_bad += 1
    f13_ok = 1
    w13 = F13_BASE
    for m in range(32):
        if ((ds0(w13, RING_DW13) + RING_DW12) & M) not in IMG_DS1: f13_ok = 0
        if m < 31: w13 ^= F13_G[((m + 1) & -(m + 1)).bit_length() - 1]
    w16_vals = []
    k6_bad = 0
    for m in range(64):
        w16 = RING_W16_L
        for k in range(6):
            if (m >> k) & 1: w16 ^= K6[k]
        w16_vals.append(w16)
        if ds0(w16, RING_DW16) != (-RING_DW15) & M or ds1(w16, RING_DW16) != (-RING_DW11) & M: k6_bad += 1
    k6_ok = 1 if (k6_bad == 0 and len(set(w16_vals)) == 64) else 0
    h11_gt48 = pois_tail_gt(20.50, 48)
    h10_f13_ge6 = pois_tail_gt(512.0 * 2.44e-4, 5)
    out = []
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        u0,u1,u2,u3,u4,u5 = struct.unpack_from("<6I", hashlib.sha256(f"{it['seed']}:v6:{i}".encode()).digest(), 0)
        o = outer_from_u(u0, u1, u2, u3, u4, u5)
        th, st, op, pu = run_tree(o)
        obs = {
            "w15_steps": st, "w15_open": op, "w15_push": pu, "eq14_hits": len(th),
            "trips_cap": 1 if (st > 8192 or pu > 4096 or len(th) > 512) else 0,
        }
        if i == 0:
            vecs = [F15_VECS[b] for b in sorted(F15_VECS)]
            bh = []
            for m in range(32768):
                w = F15_W0
                for k in range(15):
                    if (m >> k) & 1: w ^= vecs[k]
                if brute_eq14(o, w): bh.append(w)
            obs["f15_512_ok"] = 1 if f15_bad == 0 else 0
            obs["f13_gray32_ok"] = f13_ok
            obs["k6_64_ok"] = k6_ok
            obs["parity_mm"] = 0 if th == sorted(bh) else 1
            obs["h11_gt48_e7"] = round(h11_gt48 * 1e7, 4)
            obs["h10_f13_ge6_e9"] = round(h10_f13_ge6 * 1e9, 4)
        else:
            # Verify every tree hit matches brute_eq14
            mm = 0
            for w in th:
                if not brute_eq14(o, w): mm += 1
            obs["parity_mm"] = mm
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
