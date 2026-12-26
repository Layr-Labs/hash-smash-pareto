"""Deterministic algebraic, GF(2)-rank, B_hi-invariance, 9-state DP, and A0..A5 audit for sha256-r40 v5a."""
import hashlib
import json
import struct
import sys

M32 = 0xFFFFFFFF

IV = (
    0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a,
    0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19,
)

K64 = (
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
)

# Public v4_d7z_sib R3_MAX_0G constants (b=28, dW[16]=+2^28, dW[25]=-2^28)
DK = 0x10000000
NDK = 0xF0000000
X0 = {
    4: 0x107b9810, 5: 0, 6: 0x02200400, 7: 0,
    8: 0x8c2ba274, 9: 0x8803d0a8, 10: 0x02808955, 11: 0x00040a00,
    12: 0x442a8054, 13: 0x107b9810, 14: 0x01c0c000, 15: 0x02200400,
    16: 0x10000000,
}
XA14_HYP = 0x04428048
XE14_HYP = 0x04008040
XE15_HYP = 0x00010440
S0P = 0x04008040
B_HI = (0x00040000, 0x00080000, 0x00200000, 0x08000000, 0x10000000, 0x60000000)

W14_SINGLES = (
    0x03c18000, 0xe0c00001, 0x0000a000, 0x00014000, 0x00028000, 0x04408080,
    0x04809900, 0x0500aa00, 0x0600cc00, 0x8000c018, 0x0000c000, 0x00c00000,
)


def rotr(x, n):
    return ((x >> n) | (x << (32 - n))) & M32


def s0(x):
    return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)


def s1(x):
    return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)


def S0(x):
    return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)


def S1(x):
    return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)


def ch(e, f, g):
    return (e & f) ^ ((~e & M32) & g)


def maj(a, b, c):
    return (a & b) ^ ((a ^ b) & c)


def parity(x):
    return x.bit_count() & 1


def s0_bit_mask(b):
    m = (1 << ((b + 7) & 31)) | (1 << ((b + 18) & 31))
    if b + 3 < 32:
        m |= 1 << (b + 3)
    return m


def s1_bit_mask(b):
    m = (1 << ((b + 17) & 31)) | (1 << ((b + 19) & 31))
    if b + 10 < 32:
        m |= 1 << (b + 10)
    return m


def expand_w(w16, n=40):
    w = list(w16) + [0] * (n - 16)
    for t in range(16, n):
        w[t] = (w[t - 16] + s0(w[t - 15]) + w[t - 7] + s1(w[t - 2])) & M32
    return w


def step_fwd(s, w, r):
    t1 = (s[7] + S1(s[4]) + ch(s[4], s[5], s[6]) + K64[r] + w) & M32
    t2 = (S0(s[0]) + maj(s[0], s[1], s[2])) & M32
    return [
        (t1 + t2) & M32, s[0], s[1], s[2],
        (s[3] + t1) & M32, s[4], s[5], s[6],
    ]


def compress(cv, w16, rounds=40):
    w = expand_w(w16, rounds)
    s = list(cv)
    for r in range(rounds):
        s = step_fwd(s, w[r], r)
    return [(cv[i] + s[i]) & M32 for i in range(8)]


def verify_abc_sha256_64():
    blk = [0] * 16
    blk[0] = 0x61626380
    blk[15] = 24
    dig = "".join(f"{x:08x}" for x in compress(IV, blk, 64))
    assert dig == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    return 1


def build_w14_s0(s0w15, free_raw):
    w = free_raw & 0x382c01ff
    b0 = (w >> 0) & 1
    b3 = (w >> 3) & 1
    b4 = (w >> 4) & 1
    b7 = (w >> 7) & 1
    b8 = (w >> 8) & 1
    b29 = (w >> 29) & 1
    b15 = 1 ^ ((s0w15 >> 14) & 1)
    b23 = 1 ^ ((s0w15 >> 22) & 1)
    b24 = 1 ^ ((s0w15 >> 24) & 1)
    b14 = b15 ^ 1
    b13 = b15 ^ 1
    b16 = b14 ^ 1
    b17 = b15 ^ 1
    b12 = b14
    b22 = b23 ^ 1
    b25 = b24
    b26 = 1 ^ b7 ^ b15 ^ b22
    b11 = 1 ^ b8 ^ b12 ^ b15 ^ b23 ^ b26
    b9 = 1 ^ b11 ^ b13 ^ b15 ^ b24 ^ b26
    b10 = 1 ^ b11 ^ b14 ^ b15 ^ b25 ^ b26
    b31 = 1 ^ b3 ^ b4 ^ b14 ^ b15
    b30 = 1 ^ b0 ^ b22 ^ b23 ^ b29 ^ b31
    b20 = 1 ^ b13 ^ b16 ^ b22 ^ b23 ^ b25
    w |= (
        (b9 << 9) | (b10 << 10) | (b11 << 11) | (b12 << 12)
        | (b13 << 13) | (b14 << 14) | (b15 << 15) | (b16 << 16)
        | (b17 << 17) | (b20 << 20) | (b22 << 22) | (b23 << 23)
        | (b24 << 24) | (b25 << 25) | (b26 << 26) | (b30 << 30)
        | (b31 << 31)
    )
    return w


def verify_w14_all17(w15, w14):
    for m in W14_SINGLES:
        if parity(w14 & m) != 1:
            return False
    sw = s0(w15)
    if (((sw >> 14) ^ (w14 >> 15)) & 1) != 1:
        return False
    if (((sw >> 22) ^ (w14 >> 23)) & 1) != 1:
        return False
    if (((sw >> 24) ^ (w14 >> 24)) & 1) != 1:
        return False
    s1w = s1(w14)
    if ((s1w >> 27) & 1) != 0:
        return False
    if (((s1w >> 3) ^ (s1w >> 6)) & 1) != 1:
        return False
    return True


def build_100_eqs():
    """Return all 100 explicit GF(2) equations on W[8..15] (256-bit mask, rhs) matching r40_p1_ladder."""
    def sh(word_idx, mask32):
        return mask32 << ((word_idx - 8) * 32)

    eqs = []
    # 1. Outer (17 eqs on W[14], W[15])
    for m in W14_SINGLES:
        eqs.append((sh(14, m), 1))
    eqs.append((sh(15, s0_bit_mask(14)) ^ sh(14, 1 << 15), 1))
    eqs.append((sh(15, s0_bit_mask(22)) ^ sh(14, 1 << 23), 1))
    eqs.append((sh(15, s0_bit_mask(24)) ^ sh(14, 1 << 24), 1))
    eqs.append((sh(14, s1_bit_mask(27)), 0))
    eqs.append((sh(14, s1_bit_mask(3) ^ s1_bit_mask(6)), 1))

    # 2. A0 + A1 (27 eqs on W[14..11])
    for b13, b14s, rhs in (
        (4, 8, 1), (11, 11, 1), (12, 12, 1), (15, 15, 1), (16, 16, 1),
        (17, 17, 1), (19, 19, 1), (20, 20, 1), (21, 21, 0), (22, 21, 1), (28, 29, 1),
    ):
        eqs.append((sh(13, 1 << b13) ^ sh(14, s0_bit_mask(b14s)), rhs))
    eqs.append((sh(13, 0x00cc0006), 1))
    eqs.append((sh(12, (1 << 2) | (1 << 6)), 1))
    eqs.append((sh(12, (1 << 4) | (1 << 6)), 1))
    for b13s, b12, rhs in (
        (2, 6, 1), (3, 6, 1), (5, 6, 1), (16, 15, 1), (17, 17, 1),
        (19, 19, 1), (21, 21, 1), (26, 26, 1), (30, 30, 0),
    ):
        eqs.append((sh(13, s0_bit_mask(b13s)) ^ sh(12, 1 << b12), rhs))
    eqs.append((sh(12, 0x0cc00060), 1))
    for b12s, b11 in ((10, 9), (12, 11), (20, 18)):
        eqs.append((sh(12, s0_bit_mask(b12s)) ^ sh(11, 1 << b11), 1))

    # 3. A2 (9 new eqs: s0(W[11]) == s1(W[15]) on X0[10])
    for b in range(32):
        if (X0[10] >> b) & 1:
            eqs.append((sh(11, s0_bit_mask(b)) ^ sh(15, s1_bit_mask(b)), 0))

    # 4. A3 (15 new eqs on W[10], W[14], W[15])
    for b in range(32):
        if (X0[10] >> b) & 1:
            eqs.append((sh(10, 1 << b) ^ sh(15, s1_bit_mask(b)), 1))
    eqs.append((sh(10, 0x40002004), 1))
    for b10s, b14s in ((3, 6), (4, 6), (7, 7), (12, 13), (14, 14)):
        eqs.append((sh(10, s0_bit_mask(b10s)) ^ sh(14, s1_bit_mask(b14s)), 0))

    # 5. A4 (26 new eqs on W[9], W[8], W[14])
    for b9, b14s, rhs in (
        (3, 3, 1), (5, 6, 1), (7, 7, 1), (12, 13, 1),
        (14, 14, 0), (15, 14, 0), (16, 14, 0), (17, 14, 1),
    ):
        eqs.append((sh(9, 1 << b9) ^ sh(14, s1_bit_mask(b14s)), rhs))
    eqs.append((sh(9, 1 << 27), 1))
    for m in (0x04809900, 0x0600cc00, 0x0cc00060, 0x20009012, 0x8000c018):
        eqs.append((sh(9, m), 1))
    for b9s, b8 in (
        (2, 2), (4, 4), (8, 5), (9, 16), (10, 16), (11, 16),
        (12, 16), (14, 16), (17, 17), (20, 19), (21, 21), (29, 26),
    ):
        eqs.append((sh(9, s0_bit_mask(b9s)) ^ sh(8, 1 << b8), 1))

    # 6. A5 (6 new eqs on W[8])
    for a, b, rhs in ((5, 6, 0), (9, 16, 1), (13, 16, 1), (15, 16, 1), (26, 27, 0)):
        eqs.append((sh(8, (1 << a) | (1 << b)), rhs))
    eqs.append((sh(8, 0x80004008), 1))

    assert len(eqs) == 100
    return eqs


def gf2_rref(eqs, col_order):
    """Exact GF(2) Gauss-Jordan elimination in specified column order; returns (pivots_dict, consistent)."""
    pivs = {}
    for mask, rhs in eqs:
        for col, (pm, pr) in pivs.items():
            if (mask >> col) & 1:
                mask ^= pm
                rhs ^= pr
        if mask == 0:
            if rhs:
                return None, False
            continue
        pcol = next(c for c in col_order if (mask >> c) & 1)
        for col in list(pivs):
            pm, pr = pivs[col]
            if (pm >> pcol) & 1:
                pivs[col] = (pm ^ mask, pr ^ rhs)
        pivs[pcol] = (mask, rhs)
    return pivs, True


def gf2_sample(pivs, nbits, raw_bits):
    is_piv = 0
    for c in pivs:
        is_piv |= 1 << c
    vec = raw_bits & (~is_piv)
    for c, (pm, pr) in pivs.items():
        if pr ^ parity(vec & (pm ^ (1 << c))):
            vec |= 1 << c
    return vec


def verify_f4_f16_f25_proofs():
    # F_4: exact s0(X0[13]) and 10x10 triangular pivot proof -> rank 21
    sx13 = s0(X0[13])
    assert sx13 == 0xC42B802C  # bits {2,3,5,15,16,17,19,21,26,30,31}
    free_mask = (~X0[13]) & M32
    rows_m = (30, 2, 19, 3, 5, 16, 15, 26, 17, 21)
    piv_bits = (5, 9, 26, 6, 8, 2, 18, 29, 3, 7)
    assert len(set(piv_bits)) == 10
    seen_pivs = 0
    for i, (m, p) in enumerate(zip(rows_m, piv_bits)):
        row_free = s0_bit_mask(m) & free_mask
        assert (row_free >> p) & 1 == 1
        # Verify pivot p does not appear in any earlier row (lower-triangular!)
        for j in range(i):
            assert ((s0_bit_mask(rows_m[j]) & free_mask) >> p) & 1 == 0
        seen_pivs |= 1 << p
    f4_eqs = [(1 << b, 0) for b in range(32) if (X0[13] >> b) & 1]
    f4_eqs += [(s0_bit_mask(m), 0) for m in rows_m]
    p_f4, ok_f4 = gf2_rref(f4_eqs, range(32))
    assert ok_f4 and len(p_f4) == 21

    # F_16: 7 pairwise-disjoint bit supports -> exact rank 7 across all 32 sign patterns (W15[10]=1)
    disj = ({28}, {13, 17}, {7, 24}, {0, 11}, {19, 26}, {21, 30}, {3, 5})
    assert sum(len(s) for s in disj) == len(set().union(*disj))
    assert s0(DK) == X0[15] and s1(DK) == X0[11]
    for pat in range(32):
        eqs16 = [
            (1 << 28, 0),
            (s0_bit_mask(10), 0),
            (s0_bit_mask(21), (pat >> 0) & 1),
            (s0_bit_mask(25), (pat >> 1) & 1),
            (s1_bit_mask(9), (pat >> 2) & 1),
            (s1_bit_mask(11), (pat >> 3) & 1),
            (s1_bit_mask(18), (pat >> 4) & 1),
        ]
        p16, ok16 = gf2_rref(eqs16, range(32))
        assert ok16 and len(p16) == 7

    # F_25: k=0 (2^28) + k=1 (2^24) across all 8 sign patterns -> >= 17/256; k=2 iff s9 == s11
    for pat in range(8):
        s9 = 1 if ((pat >> 0) & 1) == 0 else -1
        s11 = 1 if ((pat >> 1) & 1) == 0 else -1
        s18 = 1 if ((pat >> 2) & 1) == 0 else -1
        tgt = (s9 * (1 << 9) + s11 * (1 << 11) + s18 * (1 << 18)) & M32
        # k=0: W[28]=1, s1 bits {9,11,18}; W^R = W^L - 2^28 = W^L ^ 2^28 => +2^b iff s1(W^L)[b] == 0
        eq_k0 = [
            (1 << 28, 1),
            (s1_bit_mask(9), 0 if s9 == 1 else 1),
            (s1_bit_mask(11), 0 if s11 == 1 else 1),
            (s1_bit_mask(18), 0 if s18 == 1 else 1),
        ]
        pk0, ok0 = gf2_rref(eq_k0, range(32))
        assert ok0 and len(pk0) == 4
        w0 = gf2_sample(pk0, 32, 0x42690001 ^ pat)
        assert ((s1((w0 + NDK) & M32) - s1(w0)) & M32) == tgt

        # k=1: W[28]=0, W[29]=1, pairs (9,10), (11,12), (18,19): s_b*2^b = (-s_b)*2^b + s_b*2^{b+1}
        eq_k1 = [
            (1 << 28, 0), (1 << 29, 1),
            (s1_bit_mask(9), 1 if s9 == 1 else 0), (s1_bit_mask(10), 0 if s9 == 1 else 1),
            (s1_bit_mask(11), 1 if s11 == 1 else 0), (s1_bit_mask(12), 0 if s11 == 1 else 1),
            (s1_bit_mask(18), 1 if s18 == 1 else 0), (s1_bit_mask(19), 0 if s18 == 1 else 1),
        ]
        pk1, ok1 = gf2_rref(eq_k1, range(32))
        assert ok1 and len(pk1) == 8
        w1 = gf2_sample(pk1, 32, 0x69420001 ^ pat)
        assert ((s1((w1 + NDK) & M32) - s1(w1)) & M32) == tgt

        # k=2: bit 11 cancels; reachable iff s9 == s11 (unique solution +/-(-1-2-8+16)=+/-5)
        k2_sols = [
            (a, b, c, d)
            for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1)
            if a + 2 * b + 8 * c + 16 * d == s9 + 4 * s11
        ]
        assert len(k2_sols) == (1 if s9 == s11 else 0)
    return 1


def count_ch45_w(e5L, e5R, e4L, e4R, t6, t5, w=32):
    """Exact 9-state shifted-by-2 scalar carry-DP (matching r40p_rung6_count_from)."""
    dp = [0] * 9
    dp[8] = 1  # u6=2, u5=2 (r6=0, r5=0)
    for i in range(w):
        e5l = (e5L >> i) & 1
        e5r = (e5R >> i) & 1
        e4l = (e4L >> i) & 1
        e4r = (e4R >> i) & 1
        t6i = (t6 >> i) & 1
        t5i = (t5 >> i) & 1
        ndp = [0] * 9
        for xy in range(4):
            x = xy & 1
            y = (xy >> 1) & 1
            c6r = (e5r & e4r) | ((1 ^ e5r) & x)
            c6l = (e5l & e4l) | ((1 ^ e5l) & x)
            dd6 = (c6r + 2) - c6l - t6i
            c5r = (e4r & x) | ((1 ^ e4r) & y)
            c5l = (e4l & x) | ((1 ^ e4l) & y)
            dd5 = (c5r + 2) - c5l - t5i
            for u6 in range(3):
                for u5 in range(3):
                    val = dp[u6 * 3 + u5]
                    if val:
                        s6v = u6 + dd6
                        s5v = u5 + dd5
                        if ((s6v | s5v) & 1) == 0:
                            ndp[(s6v >> 1) * 3 + (s5v >> 1)] += val
        dp = ndp
    return sum(dp)


def verify_dp9_vs_bruteforce():
    # Exhaustive check over 32 random w=6 instances (4,096 pairs each) + 2 w=8 instances (65,536 pairs each)
    for w, n_inst in ((6, 32), (8, 2)):
        mw = (1 << w) - 1
        for k in range(n_inst):
            h = hashlib.shake_256(f"dp9-{w}-{k}".encode()).digest(24)
            e5L, e5R, e4L, e4R, t6, t5 = [v & mw for v in struct.unpack(">6I", h)]
            dp_cnt = count_ch45_w(e5L, e5R, e4L, e4R, t6, t5, w=w)
            bf_cnt = 0
            for x in range(1 << w):
                c6 = (((e5R & e4R) | ((~e5R & mw) & x)) - ((e5L & e4L) | ((~e5L & mw) & x))) & mw
                if c6 != t6:
                    continue
                for y in range(1 << w):
                    c5 = (((e4R & x) | ((~e4R & mw) & y)) - ((e4L & x) | ((~e4L & mw) & y))) & mw
                    if c5 == t5:
                        bf_cnt += 1
            assert dp_cnt == bf_cnt
    return 1


def verify_bhi_and_deriv():
    # 1. Exact nullspace membership & bit-0..17 / s0-tap invariance of B_HI
    for v in B_HI:
        assert (v & 0x3FFFF) == 0
        for m in W14_SINGLES:
            assert parity(v & m) == 0
        assert (v >> 15) & 1 == 0 and (v >> 23) & 1 == 0 and (v >> 24) & 1 == 0
        assert (s1(v) >> 27) & 1 == 0
        assert (((s1(v) >> 3) ^ (s1(v) >> 6)) & 1) == 0
        assert (s0(v) >> 8) & 1 == 0  # p13[4] invariant across ALL 64!
    # Subspace (b21, b27, b28) leaves s0[8,11,12,15,16,17,19] invariant (8x bits 11..19!)
    for v in (B_HI[2], B_HI[3], B_HI[4]):
        sv = s0(v)
        for m in (8, 11, 12, 15, 16, 17, 19):
            assert ((sv >> m) & 1) == 0

    # 2. Verify err0 ^ deriv algebraic identity across all 32 bits (both X0[k]=0 and X0[k]=1)
    for t in range(16):
        h = hashlib.shake_256(f"deriv-{t}".encode()).digest(40)
        cEL, cER, cAL, cAR, axL, axR, neL, neR, tgt, u_raw = struct.unpack(">10I", h)
        deriv = axR ^ axL ^ neR ^ neL
        for k in range(32):
            bit = 1 << k
            u0 = u_raw & (~bit & M32)
            u1 = u0 | bit
            def ev(u):
                uR = u ^ X0[13]
                d1 = ((axR & ((cAR - uR) & M32)) - (axL & ((cAL - u) & M32))) & M32
                d2 = ((neR & ((cER - uR) & M32)) - (neL & ((cEL - u) & M32))) & M32
                return (d1 - d2 - tgt) & M32
            e0, e1 = ev(u0), ev(u1)
            assert (e0 & (bit - 1)) == (e1 & (bit - 1))
            assert ((e0 ^ e1) & bit) == (deriv & bit)
    return 1


def solve_f4_f6_f16_f25_complete(w8_15L, raw_words):
    """Given valid W^L[8..15], construct complete 16-word (wL, wR) satisfying all 40R R3_MAX_0G eqs."""
    wL = [0] * 16
    wR = [0] * 16
    for i in range(8, 16):
        wL[i] = w8_15L[i - 8]
        wR[i] = wL[i] ^ X0[i]

    # W[5], W[7]: zero diff
    wL[5] = wR[5] = raw_words[0]
    wL[7] = wR[7] = raw_words[1]

    # W[6]: k=0 ~-flip of W[15] (dW[6] = -dW[15], ds0(W[6]) = ds0(W[15]) = -dW[14])
    sx15 = s0(X0[15])
    s0w15 = s0(wL[15])
    eq6 = [(1 << b, ((wL[15] >> b) & 1) ^ 1) for b in range(32) if (X0[15] >> b) & 1]
    eq6 += [(s0_bit_mask(b), (s0w15 >> b) & 1) for b in range(31) if (sx15 >> b) & 1]
    p6, ok6 = gf2_rref(eq6, range(32))
    assert ok6
    wL[6] = gf2_sample(p6, 32, raw_words[2])
    wR[6] = wL[6] ^ X0[15]

    # W[4]: k=0 ~-flip of W[13] via exact 10x10 pivots (dW[4] = -dW[13], ds0(W[4]) = ds0(W[13]) = -dW[12])
    s0w13 = s0(wL[13])
    w4 = raw_words[3] & (~X0[13] & M32)
    for b in range(32):
        if (X0[13] >> b) & 1 and ((wL[13] >> b) & 1) == 0:
            w4 |= 1 << b
    for m, p in zip((30, 2, 19, 3, 5, 16, 15, 26, 17, 21), (5, 9, 26, 6, 8, 2, 18, 29, 3, 7)):
        cur = parity(w4 & (s0_bit_mask(m) ^ (1 << p)))
        want = (s0w13 >> m) & 1
        w4 = (w4 & ~(1 << p)) | ((cur ^ want) << p)
    wL[4] = w4
    wR[4] = w4 ^ X0[13]

    # W[16]: k=0 disjoint-pair construction
    w16 = raw_words[4] & ~(1 << 28)
    for m, p, want in (
        (s0_bit_mask(10), 13, ((wL[15] >> 10) & 1) ^ 1),
        (s0_bit_mask(21), 7, ((wL[15] >> 21) & 1) ^ 1),
        (s0_bit_mask(25), 0, ((wL[15] >> 25) & 1) ^ 1),
        (s1_bit_mask(9), 19, ((wL[11] >> 9) & 1) ^ 1),
        (s1_bit_mask(11), 21, ((wL[11] >> 11) & 1) ^ 1),
        (s1_bit_mask(18), 3, ((wL[11] >> 18) & 1) ^ 1),
    ):
        cur = parity(w16 & (m ^ (1 << p)))
        w16 = (w16 & ~(1 << p)) | ((cur ^ want) << p)

    # W[25]: k=0 disjoint-pair construction (W[25][28]=1 => +2^b iff s1(W[25]^L)[b] == 0)
    t25 = (-(wR[11] - wL[11]) - (s0(wR[12]) - s0(wL[12]))) & M32
    w25 = raw_words[5] | (1 << 28)
    s9 = 1 if (t25 & (1 << 9)) and not ((t25 >> 10) & 1) else -1
    rem = (t25 - s9 * (1 << 9)) & M32
    s11 = 1 if (rem & (1 << 11)) and not ((rem >> 12) & 1) else -1
    rem = (rem - s11 * (1 << 11)) & M32
    s18 = 1 if rem == (1 << 18) else -1
    assert ((s9 * (1 << 9) + s11 * (1 << 11) + s18 * (1 << 18)) & M32) == t25
    for b, p, sv in ((9, 19, s9), (11, 21, s11), (18, 3, s18)):
        want = 0 if sv == 1 else 1
        cur = parity(w25 & (s1_bit_mask(b) ^ (1 << p)))
        w25 = (w25 & ~(1 << p)) | ((cur ^ want) << p)

    # Close W[0..3] with exact O(1) W[2] lift
    wL[3] = raw_words[6]
    wL[2] = 0
    wL[1] = (0 - s0(0) - wL[10] - s1(wL[15])) & M32
    wL[0] = (w16 - s0(wL[1]) - wL[9] - s1(wL[14])) & M32
    tmp = expand_w(wL, 26)
    wL[2] = (w25 - tmp[25]) & M32
    wL[1] = (0 - s0(wL[2]) - wL[10] - s1(wL[15])) & M32
    wL[0] = (w16 - s0(wL[1]) - wL[9] - s1(wL[14])) & M32
    for i in range(4):
        wR[i] = wL[i]
    return wL, wR


def invert8(cv1, st8):
    a7, a6, a5, a4, e7, e6, e5, e4 = st8
    A0, A1, A2, A3 = cv1[3], cv1[2], cv1[1], cv1[0]
    E0, E1, E2, E3 = cv1[7], cv1[6], cv1[5], cv1[4]
    E8, E9, E10, E11 = e4, e5, e6, e7
    A7 = (e7 - a7 + S0(a6) + maj(a6, a5, a4)) & M32
    A6 = (e6 - a6 + S0(a5) + maj(a5, a4, A7)) & M32
    A5 = (e5 - a5 + S0(a4) + maj(a4, A7, A6)) & M32
    A4 = (e4 - a4 + S0(A7) + maj(A7, A6, A5)) & M32
    A = [A0, A1, A2, A3, A4, A5, A6, A7]
    E = [E0, E1, E2, E3, 0, 0, 0, 0, E8, E9, E10, E11]
    w = [0] * 8
    for r in range(4):
        t2 = (S0(A[r + 3]) + maj(A[r + 3], A[r + 2], A[r + 1])) & M32
        t1 = (A[r + 4] - t2) & M32
        E[r + 4] = (A[r] + t1) & M32
        w[r] = (t1 - E[r] - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K64[r]) & M32
    for r in range(4, 8):
        t1 = (E[r + 4] - A[r]) & M32
        w[r] = (t1 - E[r] - S1(E[r + 3]) - ch(E[r + 3], E[r + 2], E[r + 1]) - K64[r]) & M32
    return w


def verify_planted_rungs_and_inv8(cv1, wL, wR):
    sL, sR = list(cv1), list(cv1)
    s8L = s8R = None
    for r in range(16):
        sL = step_fwd(sL, wL[r], r)
        sR = step_fwd(sR, wR[r], r)
        if r == 7:
            s8L, s8R = list(sL), list(sR)
    # 1. Exact r40d_invert8_s round-trip on BOTH lanes
    assert invert8(cv1, s8L) == wL[:8]
    assert invert8(cv1, s8R) == wR[:8]
    # 2. Backward A0..A5 equations from S_16 (sL, sR) match planted W[13..8] and S_8
    A15L, A14L, A13L, A12L, E15L, E14L, E13L, E12L = sL
    A15R, A14R, A13R, A12R, E15R, E14R, E13R, E12R = sR
    A_L = {15: A15L, 14: A14L, 13: A13L, 12: A12L}
    A_R = {15: A15R, 14: A14R, 13: A13R, 12: A12R}
    E_L = {15: E15L, 14: E14L, 13: E13L, 12: E12L}
    E_R = {15: E15R, 14: E14R, 13: E13R, 12: E12R}
    for r in range(15, 7, -1):
        A_L[r - 4] = (E_L[r] - A_L[r] + S0(A_L[r - 1]) + maj(A_L[r - 1], A_L[r - 2], A_L[r - 3])) & M32
        A_R[r - 4] = (E_R[r] - A_R[r] + S0(A_R[r - 1]) + maj(A_R[r - 1], A_R[r - 2], A_R[r - 3])) & M32
        E_L[r - 4] = (E_L[r] - A_L[r - 4] - S1(E_L[r - 1]) - ch(E_L[r - 1], E_L[r - 2], E_L[r - 3]) - K64[r] - wL[r]) & M32
        E_R[r - 4] = (E_R[r] - A_R[r - 4] - S1(E_R[r - 1]) - ch(E_R[r - 1], E_R[r - 2], E_R[r - 3]) - K64[r] - wR[r]) & M32
    assert [A_L[7], A_L[6], A_L[5], A_L[4], E_L[7], E_L[6], E_L[5], E_L[4]] == s8L
    assert [A_R[7], A_R[6], A_R[5], A_R[4], E_R[7], E_R[6], E_R[5], E_R[4]] == s8R
    # Recover A[3..0] from S_8 (independent of W[4..7])
    for r in range(7, 3, -1):
        A_L[r - 4] = (E_L[r] - A_L[r] + S0(A_L[r - 1]) + maj(A_L[r - 1], A_L[r - 2], A_L[r - 3])) & M32
        A_R[r - 4] = (E_R[r] - A_R[r] + S0(A_R[r - 1]) + maj(A_R[r - 1], A_R[r - 2], A_R[r - 3])) & M32
    # Check A0..A3 (dA4 = dW4, dA3=dA2=dA1=dA0=0), A4 (dE4=dA4), A6 (n45 >= 1)
    assert ((A_R[4] - A_L[4]) & M32) == ((wR[4] - wL[4]) & M32)
    assert A_R[3] == A_L[3] and A_R[2] == A_L[2] and A_R[1] == A_L[1] and A_R[0] == A_L[0]
    assert ((E_R[4] - E_L[4]) & M32) == ((A_R[4] - A_L[4]) & M32)
    t_ch6 = ((E_R[6] - E_L[6]) - (S1(E_R[5]) - S1(E_L[5])) + (wR[15] - wL[15])) & M32
    t_ch5 = ((E_R[5] - E_L[5]) - (S1(E_R[4]) - S1(E_L[4]))) & M32
    n45 = count_ch45_w(E_L[5], E_R[5], E_L[4], E_R[4], t_ch6, t_ch5, w=32)
    assert n45 >= 1
    return n45


def verify_bhi_coset_stage0a_invariance(wL, s16L, s16R):
    """Verify 64-way B_HI bit-0..10 invariance & 8-way (b21,b27,b28) bit-11..19 invariance."""
    w15L, w14_base = wL[15], wL[14]
    w15R = w15L ^ X0[15]
    A15L, A14L, A13L, A12L, E15L, E14L, E13L, E12L = s16L
    A15R, A14R, A13R, A12R, E15R, E14R, E13R, E12R = s16R
    AL = {15: A15L, 14: A14L, 13: A13L, 12: A12L}
    AR = {15: A15R, 14: A14R, 13: A13R, 12: A12R}
    for r in (15, 14, 13, 12):
        EL_r = s16L[4 + (15 - r)]
        ER_r = s16R[4 + (15 - r)]
        AL[r - 4] = (EL_r - AL[r] + S0(AL[r - 1]) + maj(AL[r - 1], AL[r - 2], AL[r - 3])) & M32
        AR[r - 4] = (ER_r - AR[r] + S0(AR[r - 1]) + maj(AR[r - 1], AR[r - 2], AR[r - 3])) & M32
    E11L = (E15L - AL[11] - S1(E14L) - ch(E14L, E13L, E12L) - K64[15] - w15L) & M32
    E11R = (E15R - AR[11] - S1(E14R) - ch(E14R, E13R, E12R) - K64[15] - w15R) & M32
    A7L = (E11L - AL[11] + S0(AL[10]) + maj(AL[10], AL[9], AL[8])) & M32
    A7R = (E11R - AR[11] + S0(AR[10]) + maj(AR[10], AR[9], AR[8])) & M32
    cE10L = (E14L - AL[10] - S1(E13L) - ch(E13L, E12L, E11L) - K64[14]) & M32
    cE10R = (E14R - AR[10] - S1(E13R) - ch(E13R, E12R, E11R) - K64[14]) & M32
    cA6L = (cE10L - AL[10] + S0(AL[9]) + maj(AL[9], AL[8], A7L)) & M32
    cA6R = (cE10R - AR[10] + S0(AR[9]) + maj(AR[9], AR[8], A7R)) & M32
    bB0 = (
        (E12R - E12L) - 2 * (AR[8] - AL[8])
        - (S1(E11R) - S1(E11L)) + (S0(A7R) - S0(A7L))
    ) & M32

    def stage0a_params(w14):
        w14R = w14 ^ X0[14]
        s14 = s0(w14)
        p13 = (
            ((1 ^ ((s14 >> 8) & 1)) << 4) | ((1 ^ ((s14 >> 11) & 1)) << 11)
            | ((1 ^ ((s14 >> 12) & 1)) << 12) | ((1 ^ ((s14 >> 15) & 1)) << 15)
            | ((1 ^ ((s14 >> 16) & 1)) << 16) | ((1 ^ ((s14 >> 17) & 1)) << 17)
            | ((1 ^ ((s14 >> 19) & 1)) << 19) | ((1 ^ ((s14 >> 20) & 1)) << 20)
            | (((s14 >> 21) & 1) << 21) | ((1 ^ ((s14 >> 21) & 1)) << 22)
            | ((1 ^ ((s14 >> 29) & 1)) << 28)
        )
        dW13 = ((p13 ^ X0[13]) - p13) & M32
        e10L = (cE10L - w14) & M32
        e10R = (cE10R - w14R) & M32
        a6L = (cA6L - w14) & M32
        a6R = (cA6R - w14R) & M32
        cE9L = (E13L - AL[9] - S1(E12L) - ch(E12L, E11L, e10L) - K64[13]) & M32
        cE9R = (E13R - AR[9] - S1(E12R) - ch(E12R, E11R, e10R) - K64[13]) & M32
        cA5L = (cE9L - AL[9] + S0(AL[8]) + maj(AL[8], A7L, a6L)) & M32
        cA5R = (cE9R - AR[9] + S0(AR[8]) + maj(AR[8], A7R, a6R)) & M32
        B0 = (bB0 + ((A7R & a6R) - (A7L & a6L)) - ((E11R & e10R) - (E11L & e10L)) + dW13) & M32
        return p13, cE9L, cE9R, cA5L, cA5R, A7L ^ a6L, A7R ^ a6R, B0

    ref0 = stage0a_params(w14_base)
    seen = set()
    for mask in range(64):
        delta = 0
        for j in range(6):
            if (mask >> j) & 1:
                delta ^= B_HI[j]
        w14 = w14_base ^ delta
        assert verify_w14_all17(w15L, w14)
        seen.add(w14)
        cur = stage0a_params(w14)
        # All 64 identical on bits 0..10 (mask 0x7FF)
        for a, b in zip(ref0, cur):
            assert (a & 0x7FF) == (b & 0x7FF)
        # All 8 in (b21, b27, b28) with same (b18, b19, b29) identical on bits 0..19 (mask 0xFFFFF)
        if (mask & 0b100011) == 0:
            for a, b in zip(ref0, cur):
                assert (a & 0xFFFFF) == (b & 0xFFFFF)
    assert len(seen) == 64
    return 1


def main():
    req = json.loads(sys.stdin.read())
    # Run global deterministic algebraic proofs once (must all pass; any assert fails container)
    abc_ok = verify_abc_sha256_64()
    eqs100 = build_100_eqs()
    # Order cols W[8..13] (0..191) first, then W[14,15] (192..255) to verify exact D_rem=83 and d_outer=17
    col_order = list(range(192)) + list(range(192, 256))
    pivs_full, ok_full = gf2_rref(eqs100, col_order)
    assert ok_full and len(pivs_full) == 100
    d_rem = sum(1 for c in pivs_full if c < 192)
    d_outer = sum(1 for c in pivs_full if c >= 192)
    assert d_rem == 83 and d_outer == 17 and (256 - len(pivs_full)) == 156

    f_proofs_ok = verify_f4_f16_f25_proofs()
    dp9_ok = verify_dp9_vs_bruteforce()
    bhi_deriv_ok = verify_bhi_and_deriv()

    # Pre-solve RREF in W[15]..W[8] order with W[15][10]=1 locked for fast per-trial sampling
    pivs_lock, ok_lock = gf2_rref(eqs100 + [(1 << (7 * 32 + 10), 1)], list(range(256)))
    assert ok_lock and len(pivs_lock) == 101

    out_trials = []
    for row in req["trials"]:
        idx = row["trial"]
        seed_bytes = hashlib.shake_256(bytes.fromhex(row["seed"]) + b"r40-v5a-alg").digest(100)
        raw256 = int.from_bytes(seed_bytes[:32], "big")
        raw_extra = struct.unpack(">15I", seed_bytes[32:92])
        vec = gf2_sample(pivs_lock, 256, raw256)
        w8_15L = [(vec >> (32 * i)) & M32 for i in range(8)]
        assert verify_w14_all17(w8_15L[7], w8_15L[6])
        assert (w8_15L[7] >> 10) & 1 == 1

        wL, wR = solve_f4_f6_f16_f25_complete(w8_15L, raw_extra[:7])
        # Verify complete unmodified 40-round schedule cancellation
        sL40 = expand_w(wL, 40)
        sR40 = expand_w(wR, 40)
        for t in range(4):
            assert sL40[t] == sR40[t]
        assert ((sR40[16] - sL40[16]) & M32) == DK
        for t in range(17, 25):
            assert sL40[t] == sR40[t]
        assert ((sR40[25] - sL40[25]) & M32) == NDK
        for t in range(26, 40):
            assert sL40[t] == sR40[t]

        cv1 = list(raw_extra[7:15])
        n45 = verify_planted_rungs_and_inv8(cv1, wL, wR)

        bhi_trial_ok = 1
        if idx < 32:
            stL, stR = list(cv1), list(cv1)
            for r in range(16):
                stL = step_fwd(stL, wL[r], r)
                stR = step_fwd(stR, wR[r], r)
            bhi_trial_ok = verify_bhi_coset_stage0a_invariance(wL, stL, stR)

        if idx == 0:
            obs = {
                "abc_ok": abc_ok,
                "rank_100_ok": 1,
                "dim_8_15": 156,
                "d_rem": d_rem,
                "d_outer": d_outer,
                "f4_f16_f25_ok": f_proofs_ok,
                "dp9_exact_ok": dp9_ok,
                "bhi_deriv_ok": bhi_deriv_ok,
                "sched40_ok": 1,
                "planted_rungs_ok": 1,
                "bhi_64_ok": bhi_trial_ok,
                "n45_log2": round(n45.bit_length() - 1.0, 2),
            }
        else:
            obs = {"ok": 1, "bhi_ok": bhi_trial_ok, "n45_pos": 1 if n45 >= 1 else 0}
        out_trials.append({
            "trial": idx,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": obs,
        })

    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
