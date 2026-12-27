"""Live 3-width (8/12/16-bit) exact carry-automaton DP comparing R44-P8 25b-CG production eq15 counts vs uniform Q (0 file reads)."""
import hashlib, json, struct, sys

M = 0xFFFFFFFF; M64 = 0xFFFFFFFFFFFFFFFF; B31 = 0x80000000; EID = b"r44-v2-h4-h8-reduced-3w"
RCA = 0x0B4D133C; RCE = 0x8AA5001A; RAPM = CXA = 0xA2140240; RW20 = 0x9F925B84; RW19 = 0xFD0C39AD
DW19 = 0xEEFFE000; DW18 = 0x09FE0000; DW17 = 0x7EABBE80; DW16 = 0x20C810A2; DW15 = 0xFFDFD000; DW14 = 0x0C03B9A8
K20 = 0x2DE92C6F; K19 = 0x240CA1CC; K18 = 0x0FC19DC6; K17 = 0xEFBE4786; K16 = 0xE49B69C1; K15 = 0xC19BF174
MA19 = 0x22140240; A1_19 = 0x02000040; A2_19 = 0x20140200; ME20 = 0x00082200; E1_20 = 0x00000200; E2_20 = 0x00082000; ME19 = E1_19 = 0x20040200; DE18 = 0x7FFFFE00
C0M = 0x58A91495; C0V = 0x50081084; C2M = 0x50A11494; C2V = 0x40001084; C4V = 0x40000200
A20 = (RCA + RW20) & M; E20 = (RCE + RW20) & M
KW20L = (K20 + RW20) & M; KW20R = (K20 + RW20 + B31) & M
KW19L = (K19 + RW19) & M; KW19R = (K19 + RW19 + DW19) & M
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M
CH = lambda e, f, g: ((e & f) ^ ((~e & M) & g)) & M
MAJ = lambda a, b, c: ((a & (b | c)) | (b & c)) & M

def r64(st):
    st = (st + 0x9E3779B97F4A7C15) & M64
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return st, z ^ (z >> 31)

def _count_3w(ar, a2r, al, a2l, er, e2r, el, e2l, caR, caL, ceR, ceL, rhs):
    dp = {0: 1}; c8 = c12 = 0
    for b in range(16):
        mar = (ar >> b) & 1; m2r = (a2r >> b) & 1; mal = (al >> b) & 1; m2l = (a2l >> b) & 1
        mer = (er >> b) & 1; e2rb = (e2r >> b) & 1; mel = (el >> b) & 1; e2lb = (e2l >> b) & 1
        k0 = (caR >> b) & 1; k1 = (caL >> b) & 1; k2 = (ceR >> b) & 1; k3 = (ceL >> b) & 1; rb = (rhs >> b) & 1
        mR0 = mar & m2r; mRx = mar ^ m2r; mL0 = mal & m2l; mLx = mal ^ m2l
        cR0 = mer & e2rb; cRx = mer ^ 1; cL0 = mel & e2lb; cLx = mel ^ 1
        ndp = {}
        for s, cnt in dp.items():
            b0 = s & 1; b1 = (s >> 1) & 1; b2 = (s >> 2) & 1; b3 = (s >> 3) & 1; c = (s >> 4) - 2
            for w in (0, 1):
                d0 = k0 - w - b0; v0 = d0 & 1; nb0 = 1 if d0 < 0 else 0
                d1 = k1 - w - b1; v1 = d1 & 1; nb1 = 1 if d1 < 0 else 0
                d2 = k2 - w - b2; v2 = d2 & 1; nb2 = 1 if d2 < 0 else 0
                d3 = k3 - w - b3; v3 = d3 & 1; nb3 = 1 if d3 < 0 else 0
                sm = (mR0 ^ (mRx & v0)) + (cL0 ^ (cLx & v3)) - (mL0 ^ (mLx & v1)) - (cR0 ^ (cRx & v2)) - rb + c
                if (sm & 1) == 0:
                    ns = nb0 | (nb1 << 1) | (nb2 << 2) | (nb3 << 3) | (((sm >> 1) + 2) << 4)
                    ndp[ns] = ndp.get(ns, 0) + cnt
        dp = ndp
        if not dp: break
        if b == 7: c8 = sum(dp.values())
        elif b == 11: c12 = sum(dp.values())
    return c8, c12, sum(dp.values())

def _prod_ctx(st):
    u = []
    for _ in range(8): st, z = r64(st); u.append(z & M)
    A19 = (u[0] & (~(CXA | C0M) & M)) | (RAPM | C0V)
    db = u[1] & (~MA19 & M); AL18 = db | A1_19; AR18 = db | A2_19
    gb = u[2] & (~(ME20 | C2M) & M); EL19 = gb | (E1_20 | C2V); ER19 = gb | (E2_20 | C2V)
    hb = u[3] & (~ME19 & M); EL18 = hb | E1_19; ER18 = hb
    ER17 = u[4] | C4V; EL17 = (ER17 + DE18) & M; AL17 = u[5]; AR17 = AL17 ^ B31
    w18 = u[6]; w17 = u[7]
    a20s = (A20 - S0(A19)) & M
    T20L = (a20s - MAJ(A19, AL18, AL17)) & M; T20R = (a20s - MAJ(A19, AR18, AR17)) & M
    AL16 = (E20 - T20L) & M; AR16 = (E20 - T20R) & M
    EL16 = (T20L - S1(EL19) - CH(EL19, EL18, EL17) - KW20L) & M
    ER16 = (T20R - S1(ER19) - CH(ER19, ER18, ER17) - KW20R) & M
    T19L = (A19 - S0(AL18) - MAJ(AL18, AL17, AL16)) & M; T19R = (A19 - S0(AR18) - MAJ(AR18, AR17, AR16)) & M
    AL15 = (EL19 - T19L) & M; AR15 = (ER19 - T19R) & M
    EL15 = (T19L - S1(EL18) - CH(EL18, EL17, EL16) - KW19L) & M
    ER15 = (T19R - S1(ER18) - CH(ER18, ER17, ER16) - KW19R) & M
    T18L = (AL18 - S0(AL17) - MAJ(AL17, AL16, AL15)) & M; T18R = (AR18 - S0(AR17) - MAJ(AR17, AR16, AR15)) & M
    AL14 = (EL18 - T18L) & M; AR14 = (ER18 - T18R) & M
    EL14 = (T18L - S1(EL17) - CH(EL17, EL16, EL15) - K18 - w18) & M
    ER14 = (T18R - S1(ER17) - CH(ER17, ER16, ER15) - K18 - w18 - DW18) & M
    T17L = (AL17 - S0(AL16) - MAJ(AL16, AL15, AL14)) & M; T17R = (AR17 - S0(AR16) - MAJ(AR16, AR15, AR14)) & M
    AL13 = (EL17 - T17L) & M; AR13 = (ER17 - T17R) & M
    EL13 = (T17L - S1(EL16) - CH(EL16, EL15, EL14) - K17 - w17) & M
    ER13 = (T17R - S1(ER16) - CH(ER16, ER15, ER14) - K17 - w17 - DW17) & M
    T16L = (AL16 - S0(AL15) - MAJ(AL15, AL14, AL13)) & M; T16R = (AR16 - S0(AR15) - MAJ(AR15, AR14, AR13)) & M
    AL12 = (EL16 - T16L) & M; AR12 = (ER16 - T16R) & M
    T15L = (AL15 - S0(AL14) - MAJ(AL14, AL13, AL12)) & M; T15R = (AR15 - S0(AR14) - MAJ(AR14, AR13, AR12)) & M
    AL11 = (EL15 - T15L) & M; AR11 = (ER15 - T15R) & M
    T14L = (AL14 - S0(AL13) - MAJ(AL13, AL12, AL11)) & M; T14R = (AR14 - S0(AR13) - MAJ(AR13, AR12, AR11)) & M
    AL10 = (EL14 - T14L) & M; AR10 = (ER14 - T14R) & M
    T13L = (AL13 - S0(AL12) - MAJ(AL12, AL11, AL10)) & M; T13R = (AR13 - S0(AR12) - MAJ(AR12, AR11, AR10)) & M
    AL9  = (EL13 - T13L) & M; AR9  = (ER13 - T13R) & M
    T12L = (AL12 - S0(AL11) - MAJ(AL11, AL10, AL9)) & M; T12R = (AR12 - S0(AR11) - MAJ(AR11, AR10, AR9)) & M
    CE12L = (T16L - S1(EL15) - CH(EL15, EL14, EL13) - K16) & M
    CE12R = (T16R - S1(ER15) - CH(ER15, ER14, ER13) - K16) & M
    w16 = 0x8F387479; EL12 = (CE12L - w16) & M; ER12 = (CE12R - w16 - DW16) & M
    AL8 = (EL12 - T12L) & M; AR8 = (ER12 - T12R) & M
    T11L = (AL11 - S0(AL10) - MAJ(AL10, AL9, AL8)) & M; T11R = (AR11 - S0(AR10) - MAJ(AR10, AR9, AR8)) & M
    CE11L = (T15L - S1(EL14) - CH(EL14, EL13, EL12) - K15) & M
    CE11R = (T15R - S1(ER14) - CH(ER14, ER13, ER12) - K15) & M
    rhs15 = ((AR10 - AL10) - (S0(AR9) - S0(AL9))) - ((T14R - T14L) - (S1(ER13) - S1(EL13)) - DW14)
    eq17_lo8 = ((MAJ(AR11, AR10, AR9) - MAJ(AL11, AL10, AL9)) - (CH(ER15, ER14, ER13) - CH(EL15, EL14, EL13))) & 255
    return st, (AR9 & 65535, AR8 & 65535, AL9 & 65535, AL8 & 65535, ER13 & 65535, ER12 & 65535, EL13 & 65535, EL12 & 65535,
                (CE11R - T11R - DW15) & 65535, (CE11L - T11L) & 65535, (CE11R - DW15) & 65535, CE11L & 65535, rhs15 & 65535), eq17_lo8

def run_trial(sb, ti):
    st = int.from_bytes(hashlib.sha256(sb + EID + struct.pack(">QQ", ti, 0)).digest()[:8], "big")
    n_ctx = 1024 if ti == 0 else 64
    p8 = p12 = p16 = q8 = q12 = q16 = h8_hits = 0
    for _ in range(n_ctx):
        st, ctx, e17 = _prod_ctx(st); a8, a12, a16 = _count_3w(*ctx)
        p8 += a8; p12 += a12; p16 += a16
        if e17 == 0: h8_hits += 1
        qu = []
        for _ in range(13): st, z = r64(st); qu.append(z & 65535)
        b8, b12, b16 = _count_3w(*qu); q8 += b8; q12 += b12; q16 += b16
    r8  = round(p8 / float(q8), 4) if q8 > 0 else 1.0
    r12 = round(p12 / float(q12), 4) if q12 > 0 else 1.0
    r16 = round(p16 / float(q16), 4) if q16 > 0 else 1.0
    return {"h4_ctx": n_ctx, "p_sol8": p8, "q_sol8": q8, "rho8": r8,
            "p_sol12": p12, "q_sol12": q12, "rho12": r12,
            "p_sol16": p16, "q_sol16": q16, "rho16": r16, "h8_lo8_hits": h8_hits}

def main():
    pl = json.loads(sys.stdin.read())
    out = [{"trial": int(tr.get("trial", tr.get("trial_index", 0))),
            "message_a_hex": None, "message_b_hex": None,
            "observations": run_trial(bytes.fromhex(str(tr["seed"])), int(tr.get("trial", tr.get("trial_index", 0))))}
           for tr in pl.get("trials", [])]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
