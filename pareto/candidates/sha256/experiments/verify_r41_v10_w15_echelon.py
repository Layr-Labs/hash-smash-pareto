import hashlib, json, struct, sys

M = 0xFFFFFFFF
DK = 0xC0000000
DW17 = 0x40000000
DW16 = 0x087FF000
DW15 = 0xFCFF0000
DW14 = 0x40262240
DW13 = 0xFFF487FB
DW12 = 0x00101800
DW11 = 0xF9FDDCCC
DW10 = 0xE000C0A0
DW5 = 0xBFD9DDC0
RING_W16_L = 0x97097B5E
RING_W17_REF = 0xAF4FBC63
RING_CA = 0xBFDF7E68
RING_CE = 0xBEAB4341
CORE_M_A19 = 0x110A0120
CORE_M_E20 = 0x00041100
CORE_M_E19 = 0x10020100
CORE_DE18 = 0xBFFFFF00
CG_MASK_U0, CG_VAL_U0 = 0xFDDE8B6E, 0xD98A0B6A
CG_MASK_U1, CG_VAL_U1 = 0x310A8120, 0x21008020
CG_MASK_U2, CG_VAL_U2 = 0x2B5F9BDA, 0x02080BCA
CG_MASK_U3, CG_VAL_U3 = 0x30028900, 0x30028900
CG_MASK_U4, CG_VAL_U4 = 0x60008900, 0x60008100
CG_MASK_U5, CG_VAL_U5 = 0x60008000, 0x40008000
F15_W0 = 0x17012000
F15_CTZS = (0,1,4,6,7,8,9,11,12,15,17,19,23,30)
F15_BASIS = (0x00000005,0x8010000A,0x00200010,0x00000040,0x10000080,0x20000100,0x00002200,
             0x00000800,0x08041000,0x00408000,0x04020000,0x00080000,0x00800000,0x40000000)
F15_PIV_MASK = 0x408A9BD3
VMASK_BR1 = 0x40262240
VVAL_BR1 = 0x40262240
VMASK_F13 = 0x03FFF87F
VVAL_F13 = 0x01FA403D
F13_PRIM_IM = 0xFFEFD800
IMG_DS1_PRIM = (0x000FD800,0x000FE800,0x00101800,0x00102800,0xFFEFD800,0xFFEFE800,0xFFF01800,0xFFF02800)
K6_30 = (0x40, 0x200, 0x800, 0x8000, 0x400008, 0x20100002)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)
A17 = (RING_CA + RING_W17_REF) & M
E17 = (RING_CE + RING_W17_REF) & M
KW17L = (K[17] + RING_W17_REF) & M
KW17R = (K[17] + RING_W17_REF + DW17) & M
KW16L = (K[16] + RING_W16_L) & M
KW16R = (K[16] + RING_W16_L + DW16) & M
KW14R = (K[14] + DW14) & M

rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
ch = lambda e, f, g: (e & f) ^ ((~e & M) & g)
mj = lambda a, b, c: (a & (b | c)) | (b & c)
ds0 = lambda w, d: (s0((w + d) & M) - s0(w)) & M
ds1 = lambda w, d: (s1((w + d) & M) - s1(w)) & M

M64 = 0xFFFFFFFFFFFFFFFF

def bw_step_py(cur, u, a1mb, a1mx, a2mb, a2mx, e1cb, e1ce, e2cb, e2ce, ba1, ba2, be1, be2, br):
    nxt = 0
    x = cur
    while x:
        lb = x & -x
        s = lb.bit_length() - 1
        x ^= lb
        ca1 = (s >> 5) & 1; ca2 = (s >> 4) & 1; ce1 = (s >> 3) & 1; ce2 = (s >> 2) & 1; ceq = s & 3
        sa1 = ba1 + u + ca1; sa2 = ba2 + u + ca2; se1 = be1 + u + ce1; se2 = be2 + u + ce2
        su = 6 + ceq + (a1mb ^ (a1mx & (sa1 & 1))) + (e2cb ^ (e2ce & (se2 & 1))) - (a2mb ^ (a2mx & (sa2 & 1))) - (e1cb ^ (e1ce & (se1 & 1))) - br
        if (su & 1) == 0:
            ns = ((sa1 >> 1) << 5) | ((sa2 >> 1) << 4) | ((se1 >> 1) << 3) | ((se2 >> 1) << 2) | (((su >> 1) - 2) & 3)
            nxt |= 1 << ns
    return nxt

def w15_adv_one_2s(EL11b, ER11b, T11L, T11R, ce10L, ce10R, EL13, ER13, ct10L, ct10R, AL9, AR9, AR8, AL8, ER12, EL12, rhs14, b, wb, c, lanes):
    a0 = (EL11b >> b) & 1; a1 = (ER11b >> b) & 1
    c0,c1,c2,c3,c4,c5,c6,c7,c8,c9,c10,c11,c12,c13 = c
    el11 = a0 ^ wb ^ c0; nc0 = 1 if (a0 < wb + c0) else 0
    er11 = a1 ^ wb ^ c1; nc1 = 1 if (a1 < wb + c1) else 0
    t11l = (T11L >> b) & 1; t11r = (T11R >> b) & 1
    al7 = el11 ^ t11l ^ c2; nc2 = 1 if (el11 < t11l + c2) else 0
    ar7 = er11 ^ t11r ^ c3; nc3 = 1 if (er11 < t11r + c3) else 0
    el13 = (EL13 >> b) & 1; er13 = (ER13 >> b) & 1; el12 = (EL12 >> b) & 1; er12 = (ER12 >> b) & 1
    chL = el11 ^ (el13 & (el12 ^ el11)); chR = er11 ^ (er13 & (er12 ^ er11))
    e10l_c = (ce10L >> b) & 1; e10r_c = (ce10R >> b) & 1
    e10L = e10l_c ^ chL ^ c4; nc4 = 1 if (e10l_c < chL + c4) else 0
    e10R = e10r_c ^ chR ^ c5; nc5 = 1 if (e10r_c < chR + c5) else 0
    al9 = (AL9 >> b) & 1; ar9 = (AR9 >> b) & 1; al8 = (AL8 >> b) & 1; ar8 = (AR8 >> b) & 1
    mL = al8 ^ ((al9 ^ al8) & (al7 ^ al8)); mR = ar8 ^ ((ar9 ^ ar8) & (ar7 ^ ar8))
    t10l_c = (ct10L >> b) & 1; t10r_c = (ct10R >> b) & 1
    t10L = t10l_c ^ mL ^ c6; nc6 = 1 if (t10l_c < mL + c6) else 0
    t10R = t10r_c ^ mR ^ c7; nc7 = 1 if (t10r_c < mR + c7) else 0
    da1 = e10R ^ t10R ^ c8; nc8 = 1 if (e10R < t10R + c8) else 0
    ba1 = da1 ^ c10; nc10 = da1 & c10
    da2 = e10L ^ t10L ^ c9; nc9 = 1 if (e10L < t10L + c9) else 0
    ba2 = da2 ^ c11; nc11 = da2 & c11
    be1 = e10R ^ c12; nc12 = e10R & c12
    be2 = e10L ^ c13; nc13 = e10L & c13
    a1mb = ar8 & ar7; a1mx = ar8 ^ ar7; a2mb = al8 & al7; a2mx = al8 ^ al7
    e1cb = er12 & er11; e1ce = 1 ^ er12; e2cb = el12 & el11; e2ce = 1 ^ el12
    br = (rhs14 >> b) & 1
    vfix = (VMASK_BR1 >> b) & 1
    s0s = 1 if b in (3, 15, 23) else 0
    s1s = 1 if b == 5 else 0
    s0e = 1 if b in (7, 19, 27) else 0
    s0r = 1 if b == 19 else 0
    s1e = 1 if b == 20 else 0
    nl = [0, 0, 0, 0]; used = 0; bwnz = 0; ornz = 0
    for q in range(4):
        cv = lanes[q]
        if not cv: continue
        q0 = q & 1; q1 = (q >> 1) & 1
        for u in ((1,) if vfix else (0, 1)):
            if s0e and ((q0 ^ u) != s0r): continue
            if s1e and ((q1 ^ u) != 0): continue
            nq = (0 if s0e else (u if s0s else q0)) | ((0 if s1e else (u if s1s else q1)) << 1)
            nv = bw_step_py(cv, u, a1mb, a1mx, a2mb, a2mx, e1cb, e1ce, e2cb, e2ce, ba1, ba2, be1, be2, br)
            bwnz += 1
            if (used >> nq) & 1: ornz += 1
            used |= 1 << nq
            nl[nq] |= nv
    return (nc0,nc1,nc2,nc3,nc4,nc5,nc6,nc7,nc8,nc9,nc10,nc11,nc12,nc13), tuple(nl), bwnz, ornz

def p1_outer_from_er14(A16, AL15, AR15, EL16, ER16, EL15, ER15, AL14, AR14, ER14):
    EL14 = (ER14 + CORE_DE18) & M
    a17s = (A17 - S0(A16)) & M
    T17L = (a17s - mj(A16, AL15, AL14)) & M; T17R = (a17s - mj(A16, AR15, AR14)) & M
    AL13 = (E17 - T17L) & M; AR13 = (E17 - T17R) & M
    EL13 = (T17L - S1(EL16) - ch(EL16, EL15, EL14) - KW17L) & M
    ER13 = (T17R - S1(ER16) - ch(ER16, ER15, ER14) - KW17R) & M
    T16L = (A16 - S0(AL15) - mj(AL15, AL14, AL13)) & M; T16R = (A16 - S0(AR15) - mj(AR15, AR14, AR13)) & M
    AL12 = (EL16 - T16L) & M; AR12 = (ER16 - T16R) & M
    EL12 = (T16L - S1(EL15) - ch(EL15, EL14, EL13) - KW16L) & M
    ER12 = (T16R - S1(ER15) - ch(ER15, ER14, ER13) - KW16R) & M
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
    C9Lb = (T13L - S1(EL12) - K[13]) & M; C9Rb = (T13R - S1(ER12) - K[13]) & M
    EL11b = (T15L - S1(EL14) - ch(EL14, EL13, EL12) - K[15]) & M
    ER11b = (T15R - S1(ER14) - ch(ER14, ER13, ER12) - K[15] - DW15) & M
    ce10L = (T14L - S1(EL13) - K[14]) & M; ce10R = (T14R - S1(ER13) - KW14R) & M
    ct10L = (AL10 - S0(AL9)) & M; ct10R = (AR10 - S0(AR9)) & M
    rhs14 = (DW5 - (C9Rb - C9Lb - DW13) + (T9Rb - T9Lb)) & M
    return (EL11b,ER11b,T11L,T11R,ce10L,ce10R,EL13,ER13,ct10L,ct10R,AL9,AR9,AR8,AL8,ER12,EL12,rhs14)

def pfx_step(o, b, st):
    w15, p_idx, c, lanes = st
    wb0 = (w15 >> b) & 1
    op_inc = 0 if ((VMASK_BR1 >> b) & 1) else 1
    c0, n0, bn0, on0 = w15_adv_one_2s(*o, b, wb0, c, lanes)
    is_piv = (F15_PIV_MASK >> b) & 1
    res = []; steps = 1; opens = op_inc; bwnz = bn0; ornz = on0
    if any(n0): res.append((w15, p_idx + is_piv, c0, n0))
    if is_piv:
        c1, n1, bn1, on1 = w15_adv_one_2s(*o, b, 1 ^ wb0, c, lanes)
        steps += 1; opens += op_inc; bwnz += bn1; ornz += on1
        if any(n1): res.append((w15 ^ F15_BASIS[p_idx], p_idx + 1, c1, n1))
    return res, steps, opens, bwnz, ornz

def run_suffix_from_b6(o, st6):
    stk = [st6]; steps = opens = pops = eq14 = bwnz_t = ornz_t = stknz_t = 0
    w15, p_idx, c, lanes = stk.pop(); b = 6
    for _ in range(16384):
        op_inc = 0 if ((VMASK_BR1 >> b) & 1) else 1
        wb0 = (w15 >> b) & 1
        steps += 1; opens += op_inc
        c0, n0, bn0, on0 = w15_adv_one_2s(*o, b, wb0, c, lanes)
        bwnz_t += bn0; ornz_t += on0
        is_piv = (F15_PIV_MASK >> b) & 1
        n1 = (0,0,0,0); c1 = c0
        if is_piv:
            steps += 1; opens += op_inc
            c1, n1, bn1, on1 = w15_adv_one_2s(*o, b, 1 ^ wb0, c, lanes)
            bwnz_t += bn1; ornz_t += on1
        h0 = any(n0); h1 = any(n1)
        if b == 31:
            if h0: eq14 += 1
            if h1: eq14 += 1
            if not stk: break
            w15, p_idx, b, c, lanes = stk.pop(); continue
        if h0 and h1:
            pops += 1; stknz_t += sum(1 for v in n1 if v)
            stk.append((w15 ^ F15_BASIS[p_idx], p_idx + 1, b + 1, c1, n1))
            c = c0; lanes = n0; b += 1; p_idx += 1
        elif h0:
            c = c0; lanes = n0; b += 1; p_idx += is_piv
        elif h1:
            w15 ^= F15_BASIS[p_idx]; c = c1; lanes = n1; b += 1; p_idx += 1
        else:
            if not stk: break
            w15, p_idx, b, c, lanes = stk.pop()
    return steps, opens, pops, eq14, bwnz_t, ornz_t, stknz_t

def run_u4_16x_base(u0, u1, u2, u3, u4, u5, check_parity=False):
    A16 = (u0 & ~CG_MASK_U0) | CG_VAL_U0
    AL15 = (u1 & ~CG_MASK_U1) | CG_VAL_U1; AR15 = AL15 ^ CORE_M_A19
    EL16 = (u2 & ~CG_MASK_U2) | CG_VAL_U2; ER16 = EL16 ^ CORE_M_E20
    EL15 = (u3 & ~CG_MASK_U3) | CG_VAL_U3; ER15 = EL15 ^ CORE_M_E19
    er0 = (u4 & ~CG_MASK_U4) | CG_VAL_U4
    AL14 = (u5 & ~CG_MASK_U5) | CG_VAL_U5; AR14 = (AL14 + DK) & M
    init = (F15_W0, 0, (0,0,0,0,0,0,0,0,0,0,1,1,1,1), (1 << 32, 0, 0, 0))
    o0 = p1_outer_from_er14(A16, AL15, AR15, EL16, ER16, EL15, ER15, AL14, AR14, er0)
    uupd = 1; st_t = op_t = pu_t = eq_t = bn_t = on_t = sn_t = 0; cg_bad = 0
    r1, s, o, bn, on_ = pfx_step(o0, 0, init); st_t += s; op_t += o; bn_t += bn; on_t += on_
    for s1 in r1:
        for f26 in (0, 1):
            er26 = er0 ^ (f26 << 26)
            if f26: o26 = p1_outer_from_er14(A16,AL15,AR15,EL16,ER16,EL15,ER15,AL14,AR14,er26); uupd += 1
            else: o26 = o0
            r2, s, o, bn, on_ = pfx_step(o26, 1, s1); st_t += s; op_t += o; bn_t += bn; on_t += on_
            for s2 in r2:
                for f27 in (0, 1):
                    er27 = er26 ^ (f27 << 27)
                    if f27: o27 = p1_outer_from_er14(A16,AL15,AR15,EL16,ER16,EL15,ER15,AL14,AR14,er27); uupd += 1
                    else: o27 = o26
                    r3, s, o, bn, on_ = pfx_step(o27, 2, s2); st_t += s; op_t += o; bn_t += bn; on_t += on_
                    for s3 in r3:
                        for f28 in (0, 1):
                            er28 = er27 ^ (f28 << 28)
                            if f28: o28 = p1_outer_from_er14(A16,AL15,AR15,EL16,ER16,EL15,ER15,AL14,AR14,er28); uupd += 1
                            else: o28 = o27
                            r4, s, o, bn, on_ = pfx_step(o28, 3, s3); st_t += s; op_t += o; bn_t += bn; on_t += on_
                            for s4 in r4:
                                r5, s, o, bn, on_ = pfx_step(o28, 4, s4); st_t += s; op_t += o; bn_t += bn; on_t += on_
                                for s5 in r5:
                                    r6, s, o, bn, on_ = pfx_step(o28, 5, s5); st_t += s; op_t += o; bn_t += bn; on_t += on_
                                    for s6 in r6:
                                        ds, do, dp, de, db, dn, dk = run_suffix_from_b6(o28, s6)
                                        st_t+=ds; op_t+=do; pu_t+=dp; eq_t+=de; bn_t+=db; on_t+=dn; sn_t+=dk
                                        er31 = er28 ^ (1 << 31)
                                        if (er31 & CG_MASK_U4) != CG_VAL_U4: cg_bad += 1
                                        o31 = p1_outer_from_er14(A16,AL15,AR15,EL16,ER16,EL15,ER15,AL14,AR14,er31); uupd += 1
                                        ds, do, dp, de, db, dn, dk = run_suffix_from_b6(o31, s6)
                                        st_t+=ds; op_t+=do; pu_t+=dp; eq_t+=de; bn_t+=db; on_t+=dn; sn_t+=dk
    par_ok = 1
    if check_parity:
        eq_ref = 0
        for m in range(16):
            er = er0 ^ ((m&1)<<26) ^ (((m>>1)&1)<<27) ^ (((m>>2)&1)<<28) ^ (((m>>3)&1)<<31)
            if (er & CG_MASK_U4) != CG_VAL_U4: cg_bad += 1
            oo = p1_outer_from_er14(A16,AL15,AR15,EL16,ER16,EL15,ER15,AL14,AR14,er)
            cur_s = [init]
            for bb in range(6):
                nxt = []
                for ss in cur_s:
                    rr_, *_ = pfx_step(oo, bb, ss); nxt.extend(rr_)
                cur_s = nxt
            for ss in cur_s:
                eq_ref += run_suffix_from_b6(oo, ss)[3]
        if eq_ref != eq_t: par_ok = 0
    return st_t, op_t, pu_t, eq_t, bn_t, on_t, sn_t, uupd, (1 if (par_ok and cg_bad == 0) else 0)

def check_br1_word(w):
    u = (~w) & M
    if (u & VMASK_BR1) != VVAL_BR1: return False
    if ((w >> 7) & 1) != ((w >> 3) & 1): return False
    if ((w >> 19) & 1) != (((w >> 15) ^ 1) & 1): return False
    if ((w >> 20) & 1) != ((w >> 5) & 1): return False
    if ((w >> 22) & 1) != (((w >> 1) ^ 1) & 1): return False
    if ((w >> 25) & 1) != (((w >> 4) ^ 1) & 1): return False
    if ((w >> 27) & 1) != ((w >> 23) & 1): return False
    if ((w >> 29) & 1) != ((w >> 14) & 1): return False
    return ds0(w, DW14) == ((-DW13) & M)

def check_f13_word(w):
    u = (~w) & M
    if (u & VMASK_F13) != VVAL_F13: return False
    if ((w >> 28) & 1) != ((w >> 7) & 1): return False
    if ((w >> 29) & 1) != ((w >> 8) & 1): return False
    return ((ds0(w, DW13) + DW12 - F13_PRIM_IM) & M) == 0

def main():
    req = json.loads(sys.stdin.read()); out = []
    piv_ok = 1 if (sum(1 << b for b in F15_CTZS) == F15_PIV_MASK and all((F15_BASIS[k] & -F15_BASIS[k]) == (1 << F15_CTZS[k]) for k in range(14))) else 0
    w16_set = set()
    for m in range(64):
        w16 = RING_W16_L
        for k in range(6):
            if (m >> k) & 1: w16 ^= K6_30[k]
        if ds0(w16, DW16) == ((-DW15) & M) and ds1(w16, DW16) == ((-DW11) & M):
            w16_set.add(w16)
    k6_ok = 1 if len(w16_set) == 64 else 0
    prim_hit_ok = 1 if any(((F13_PRIM_IM + im) & M) == 0 for im in IMG_DS1_PRIM) else 0
    free14 = [b for b in range(32) if not ((VMASK_BR1 | (1<<7)|(1<<19)|(1<<20)|(1<<22)|(1<<25)|(1<<27)|(1<<29)) & (1 << b))]
    free13 = [b for b in range(32) if not ((VMASK_F13 | (1<<28) | (1<<29)) & (1 << b))]
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:ech10:{i}".encode()).digest()
        m15, rw14, rw13, w26_r = struct.unpack_from("<4I", dig, 0)
        f15_sub_bad = 0
        w15_base = F15_W0
        for k in range(14):
            if (m15 >> k) & 1: w15_base ^= F15_BASIS[k]
        for s in range(64):
            w = w15_base
            for k in range(6):
                if (s >> k) & 1: w ^= F15_BASIS[k]
            if ds0(w, DW15) != ((-DW14) & M) or ds1(w, DW15) != ((DW17 - DW10) & M):
                f15_sub_bad += 1
        ud = struct.unpack_from("<6I", hashlib.sha256(dig + b"u4grp").digest(), 0)
        st, op, pu, eq, bn, on_, sn, uupd, par_ok = run_u4_16x_base(*ud, check_parity=(i < 16))
        trips = 1 if (st > 65536 or bn > 131072 or sn > 16384 or eq > 2048 or uupd > 91) else 0
        w14 = (~VVAL_BR1) & VMASK_BR1
        for k in range(18):
            if (rw14 >> k) & 1: w14 |= 1 << free14[k]
        w14 |= (((w14>>3)&1)<<7)|((((w14>>15)^1)&1)<<19)|(((w14>>5)&1)<<20)|((((w14>>1)^1)&1)<<22)|((((w14>>4)^1)&1)<<25)|(((w14>>23)&1)<<27)|(((w14>>14)&1)<<29)
        br1_ok = 1 if check_br1_word(w14) else 0
        w13 = (~VVAL_F13) & VMASK_F13
        for k in range(8):
            if (rw13 >> k) & 1: w13 |= 1 << free13[k]
        w13 |= (((w13>>7)&1)<<28) | (((w13>>8)&1)<<29)
        f13_ok = 1 if check_f13_word(w13) else 0
        prim_hits = sum(1 for j in range(64) if ds1((w26_r + j * 0x01000003) & M, DK) in IMG_DS1_PRIM)
        obs = {
            "w15_sub_bad": f15_sub_bad,
            "alg_id_ok": 1 if (piv_ok and k6_ok and prim_hit_ok) else 0,
            "u4_16x_parity_ok": par_ok,
            "br1_ok": br1_ok,
            "f13_ok": f13_ok,
            "k6_30_distinct": len(w16_set),
            "f26_prim_hits_64": prim_hits,
            "grp_steps": st,
            "grp_open": op,
            "grp_pops": pu,
            "grp_bwnz": bn,
            "grp_ornz": on_,
            "grp_stknz": sn,
            "grp_uupd": uupd,
            "grp_eq14": eq,
            "grp_cap_trips": trips,
        }
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
