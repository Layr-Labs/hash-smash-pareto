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
CORE_XA = 0x510A0120
CORE_M_A19 = 0x110A0120
CORE_M_E20 = 0x00041100
CORE_E1_20 = 0x00000100
CORE_E2_20 = 0x00041000
CORE_M_E19 = 0x10020100
CORE_DE18 = 0xBFFFFF00
CG_MASK_U0, CG_VAL_U0 = 0xFDDE8B6E, 0xD98A0B6A
CG_MASK_U1, CG_VAL_U1 = 0x310A8120, 0x21008020
CG_MASK_U2, CG_VAL_U2 = 0x2B5F9BDA, 0x02080BCA
CG_MASK_U3, CG_VAL_U3 = 0x30028900, 0x30028900
CG_MASK_U4, CG_VAL_U4 = 0x60008900, 0x60008100
CG_MASK_U5, CG_VAL_U5 = 0x60008000, 0x40008000
F15_W0 = 0x17012000
F15_BASIS = (0x00000005,0x8010000A,0x00200010,0x00000040,0x10000080,0x20000100,0x00002200,
             0x00000800,0x08041000,0x00408000,0x04020000,0x00080000,0x00800000,0x40000000)
K6_30 = (0x40, 0x200, 0x800, 0x8000, 0x400008, 0x20100002)
ML_7_14 = (0x849ECF94,0x74FAC667,0xBA7673BC,0x4EE3A7F7,0xD114A8A7,0x707EF107,0x0605B842,0xB300DD06)
DW_7_14 = (0xE70B88F7,0x9E48DA4D,0xDD17D18F,0xE000C0A0,0xF9FDDCCC,0x00101800,0xFFF487FB,0x40262240)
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
            if (mc >> r) & 1:
                R[r] |= 1 << c
    for col in range(32):
        piv = next(r for r in range(col, 32) if (R[r] >> col) & 1)
        R[col], R[piv] = R[piv], R[col]; I[col], I[piv] = I[piv], I[col]
        for r in range(32):
            if r != col and ((R[r] >> col) & 1):
                R[r] ^= R[col]; I[r] ^= I[col]
    return tuple(I)

S0_INV = build_s0_inv()
def s0_inv(y):
    x = 0
    for r in range(32):
        if (y & S0_INV[r]).bit_count() & 1:
            x |= 1 << r
    return x

def expand41(wl16):
    w = list(wl16)
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    return w

def main():
    req = json.loads(sys.stdin.read()); out = []
    A17 = (RING_CA + RING_W17_REF) & M; E17 = (RING_CE + RING_W17_REF) & M
    KW17L = (K[17] + RING_W17_REF) & M; KW17R = (K[17] + RING_W17_REF + DW17) & M
    KW16L = (K[16] + RING_W16_L) & M; KW16R = (K[16] + RING_W16_L + DW16) & M
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:p7:{i}".encode()).digest()
        u0,u1,u2,u3,u4,u5,m15,rw = struct.unpack_from("<8I", dig, 0)
        w15 = F15_W0
        for k in range(14):
            if (m15 >> k) & 1:
                w15 ^= F15_BASIS[k]
        w15_ok = 1 if (ds0(w15, DW15) == ((-DW14) & M) and ds1(w15, DW15) == ((DW17 - DW10) & M)) else 0
        A16  = (u0 & ~CG_MASK_U0) | CG_VAL_U0
        AL15 = (u1 & ~CG_MASK_U1) | CG_VAL_U1; AR15 = AL15 ^ CORE_M_A19
        EL16 = (u2 & ~CG_MASK_U2) | CG_VAL_U2; ER16 = EL16 ^ CORE_M_E20
        EL15 = (u3 & ~CG_MASK_U3) | CG_VAL_U3; ER15 = EL15 ^ CORE_M_E19
        ER14 = (u4 & ~CG_MASK_U4) | CG_VAL_U4; EL14 = (ER14 + CORE_DE18) & M
        AL14 = (u5 & ~CG_MASK_U5) | CG_VAL_U5; AR14 = (AL14 + DK) & M
        a17s = (A17 - S0(A16)) & M
        T17L = (a17s - mj(A16, AL15, AL14)) & M; T17R = (a17s - mj(A16, AR15, AR14)) & M
        AL13 = (E17 - T17L) & M; AR13 = (E17 - T17R) & M
        EL13 = (T17L - S1(EL16) - ch(EL16, EL15, EL14) - KW17L) & M
        ER13 = (T17R - S1(ER16) - ch(ER16, ER15, ER14) - KW17R) & M
        T16L = (A16 - S0(AL15) - mj(AL15, AL14, AL13)) & M; T16R = (A16 - S0(AR15) - mj(AR15, AR14, AR13)) & M
        AL12 = (EL16 - T16L) & M; AR12 = (ER16 - T16R) & M
        EL12 = (T16L - S1(EL15) - ch(EL15, EL14, EL13) - KW16L) & M
        ER12 = (T16R - S1(ER15) - ch(ER15, ER14, ER13) - KW16R) & M
        bL = (EL12 + S1(EL15) + ch(EL15, EL14, EL13) + K[16]) & M
        bR = (ER12 + S1(ER15) + ch(ER15, ER14, ER13) + K[16]) & M
        t2L = (S0(AL15) + mj(AL15, AL14, AL13)) & M; t2R = (S0(AR15) + mj(AR15, AR14, AR13)) & M
        vld = 0
        for m in range(64):
            w16 = RING_W16_L
            for k in range(6):
                if (m >> k) & 1:
                    w16 ^= K6_30[k]
            t1L = (bL + w16) & M; t1R = (bR + w16 + DW16) & M
            aL = (t1L + t2L) & M; aR = (t1R + t2R) & M; eL = (AL12 + t1L) & M; eR = (AR12 + t1R) & M
            if aL == aR and (aL & CORE_XA) == CORE_XA and (eL & CORE_M_E20) == CORE_E1_20 and (eR & CORE_M_E20) == CORE_E2_20:
                tl = (EL13 + S1(eL) + ch(eL, EL15, EL14) + K[17]) & M
                tr = (ER13 + S1(eR) + ch(eR, ER15, ER14) + K[17] + DW17) & M
                if ((tl + S0(aL) + mj(aL, AL15, AL14)) & M) == ((tr + S0(aR) + mj(aR, AR15, AR14)) & M) and ((AL13 + tl) & M) == ((AR13 + tr) & M):
                    vld += 1
        # Live s0_inv bijection + unmodified 41R expand41 replay
        w16 = RING_W16_L ^ (K6_30[rw % 6] if (rw & 1) else 0)
        w17, w18, w19, w20, w21 = struct.unpack_from("<5I", hashlib.sha256(dig + b"w").digest(), 0)
        d16n, d12n = (-DW16) & M, (-DW12) & M
        ctr_w = 0
        while ds0(w17, DW17) != d16n or ds1(w17, DW17) != d12n:
            ctr_w += 1
            w17 = struct.unpack_from("<I", hashlib.sha256(dig + struct.pack("<I", ctr_w)).digest(), 0)[0]
        wL = [0]*16; wR = [0]*16
        for j in range(8):
            wL[7+j] = ML_7_14[j]; wR[7+j] = (ML_7_14[j] + DW_7_14[j]) & M
        wL[15] = w15; wR[15] = (w15 + DW15) & M
        wL[5] = 0xFA7BB6D3; wR[5] = (0xFA7BB6D3 + DW5) & M
        wL[6] = wR[6] = s0_inv((w21 - s1(w19) - wL[14] - wL[5]) & M)
        wL[4] = wR[4] = (w20 - s1(w18) - wL[13] - s0(wL[5])) & M
        wL[3] = wR[3] = (w19 - s1(w17) - wL[12] - s0(wL[4])) & M
        wL[2] = wR[2] = (w18 - s1(w16) - wL[11] - s0(wL[3])) & M
        wL[1] = wR[1] = (w17 - s1(wL[15]) - wL[10] - s0(wL[2])) & M
        wL[0] = wR[0] = (w16 - s1(wL[14]) - wL[9] - s0(wL[1])) & M
        EL = expand41(wL); ER = expand41(wR)
        bij_ok = 1 if (EL[16]==w16 and ER[16]==(w16+DW16)&M and EL[17]==w17 and ER[17]==(w17+DW17)&M and EL[18:26]==ER[18:26]) else 0
        s0_rt = 1 if s0(s0_inv(u0)) == u0 else 0
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None,
                    "observations": {"w15_ok": w15_ok, "valid_w16_64": vld, "biject_ok": bij_ok, "s0_inv_ok": s0_rt}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
