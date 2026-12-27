import hashlib, json, struct, sys

M = 0xFFFFFFFF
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
RING_DW10 = 0xBFFE7C41
RING_DW5 = 0x81544180
CORE_XA = 0xA2140240
CORE_ME4 = 0x201C2000
CORE_VE4 = 0x20140000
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
F15_W0 = 0x10225014
F15_BASIS = (0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
K6 = (0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004)
ML_7_14 = (0xA73CBF81,0x300684ED,0xE3AF1660,0xCE929A26,0x8DF3F981,0x4A4E6110,0x8F387479,0x79FF8282)
DW_7_14 = (0x2450BB33,0x3F0097E3,0x576FE290,0xBFFE7C41,0x0C03B9A8,0xFFDFD000,0x20C810A2,0x7EABBE80)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)

rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
ch = lambda e, f, g: (e & f) ^ ((~e & M) & g)
mj = lambda a, b, c: (a & (b | c)) | (b & c)
ds0 = lambda w, d: (s0((w + d) & M) - s0(w)) & M
ds1 = lambda w, d: (s1((w + d) & M) - s1(w)) & M

def build_s0_inv():
    R = [0] * 32; I = [1 << r for r in range(32)]
    for c in range(32):
        mc = s0(1 << c)
        for r in range(32):
            if (mc >> r) & 1: R[r] |= 1 << c
    for col in range(32):
        piv = next(r for r in range(col, 32) if (R[r] >> col) & 1)
        R[col], R[piv] = R[piv], R[col]; I[col], I[piv] = I[piv], I[col]
        for r in range(32):
            if r != col and ((R[r] >> col) & 1): R[r] ^= R[col]; I[r] ^= I[col]
    return tuple(I)

S0_INV = build_s0_inv()
def s0_inv(y):
    x = 0
    for r in range(32):
        if (y & S0_INV[r]).bit_count() & 1: x |= 1 << r
    return x

def expand41(wl16):
    w = list(wl16)
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    return w

def main():
    req = json.loads(sys.stdin.read()); out = []
    A17 = (RING_CA + RING_W17_REF) & M; E17 = (RING_CE + RING_W17_REF) & M
    KW17L = (K[17] + RING_W17_REF) & M; KW17R = (K[17] + RING_W17_REF + DK) & M
    KW16L = (K[16] + RING_W16_L) & M; KW16R = (K[16] + RING_W16_L + RING_DW16) & M
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:panel:{i}".encode()).digest()
        u0,u1,u2,u3,u4,u5,m15,rw = struct.unpack_from("<8I", dig, 0)
        w15 = F15_W0
        for k in range(15):
            if (m15 >> k) & 1: w15 ^= F15_BASIS[k]
        w15_ok = 1 if (ds0(w15, RING_DW15) == (-RING_DW14) & M and ds1(w15, RING_DW15) == (DK - RING_DW10) & M) else 0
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
        bL = (EL12 + S1(EL15) + ch(EL15, EL14, EL13) + K[16]) & M
        bR = (ER12 + S1(ER15) + ch(ER15, ER14, ER13) + K[16]) & M
        t2L = (S0(AL15) + mj(AL15, AL14, AL13)) & M; t2R = (S0(AR15) + mj(AR15, AR14, AR13)) & M
        vld = 0
        for m in range(64):
            w16 = RING_W16_L
            for k in range(6):
                if (m >> k) & 1: w16 ^= K6[k]
            t1L = (bL + w16) & M; t1R = (bR + w16 + RING_DW16) & M
            aL = (t1L + t2L) & M; aR = (t1R + t2R) & M; eL = (AL12 + t1L) & M; eR = (AR12 + t1R) & M
            if aL == aR and (aL & CORE_XA) == RING_APM and (eL & CORE_M_E20) == CORE_E1_20 and (eR & CORE_M_E20) == CORE_E2_20:
                tl = (EL13 + S1(eL) + ch(eL, EL15, EL14) + K[17]) & M
                tr = (ER13 + S1(eR) + ch(eR, ER15, ER14) + K[17] + DK) & M
                if ((tl + S0(aL) + mj(aL, AL15, AL14)) & M) == ((tr + S0(aR) + mj(aR, AR15, AR14)) & M) and ((AL13 + tl) & M) == ((AR13 + tr) & M):
                    vld += 1
        # Verify s0_inv bijection + expand41 on fresh F_15_full draw
        w16 = RING_W16_L ^ (K6[rw & 5] if (rw & 1) else 0)
        w17, w18, w19, w20, w21 = struct.unpack_from("<5I", hashlib.sha256(dig + b"w").digest(), 0)
        d16n, d12n = (-RING_DW16) & M, (-RING_DW12) & M
        ctr_w = 0
        while ds0(w17, DK) != d16n or ds1(w17, DK) != d12n:
            ctr_w += 1
            w17 = struct.unpack_from("<I", hashlib.sha256(dig + struct.pack("<I", ctr_w)).digest(), 0)[0]
        wL = [0]*16; wR = [0]*16
        for j in range(8): wL[7+j] = ML_7_14[j]; wR[7+j] = (ML_7_14[j] + DW_7_14[j]) & M
        wL[15] = w15; wR[15] = (w15 + RING_DW15) & M
        wL[5] = 0x3A09687C; wR[5] = (0x3A09687C + RING_DW5) & M
        wL[6] = wR[6] = s0_inv((w21 - s1(w19) - wL[14] - wL[5]) & M)
        wL[4] = wR[4] = (w20 - s1(w18) - wL[13] - s0(wL[5])) & M
        wL[3] = wR[3] = (w19 - s1(w17) - wL[12] - s0(wL[4])) & M
        wL[2] = wR[2] = (w18 - s1(w16) - wL[11] - s0(wL[3])) & M
        wL[1] = wR[1] = (w17 - s1(wL[15]) - wL[10] - s0(wL[2])) & M
        wL[0] = wR[0] = (w16 - s1(wL[14]) - wL[9] - s0(wL[1])) & M
        EL = expand41(wL); ER = expand41(wR)
        bij_ok = 1 if (EL[16]==w16 and ER[16]==(w16+RING_DW16)&M and EL[17]==w17 and ER[17]==(w17+DK)&M and EL[18:26]==ER[18:26]) else 0
        obs = {"w15_ok": w15_ok, "valid_w16_64": vld, "biject_ok": bij_ok}
        if i == 0:
            s0_inv_ok = 1 if all(s0(s0_inv(1 << b)) == (1 << b) and s0_inv(s0(1 << b)) == (1 << b) for b in range(32)) else 0
            obs["s0_inv_ok"] = s0_inv_ok
        else:
            obs["s0_inv_ok"] = 1 if s0(s0_inv(w17)) == w17 else 0
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
