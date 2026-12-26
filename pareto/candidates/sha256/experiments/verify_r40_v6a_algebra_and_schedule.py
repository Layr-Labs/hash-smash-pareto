"""Deterministic algebraic, ChaCha20, 15-bit echelon 32,768-way W[14], tg mod-2^16, s1-hoist, 9-state DP, and A0..A5 audit for sha256-r40 v6a_full."""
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

# Public v4_d7z_sib (v6a_full d5z_d7z, kick b=28) R3_MAX_0G crystal constants
DK = 0x10000000
NDK = 0xF0000000
W15_LOCK_MASK = 0x00000400
X0 = {
    4: 0x107b9810, 5: 0, 6: 0x02200400, 7: 0,
    8: 0x8c2ba274, 9: 0x8803d0a8, 10: 0x02808955, 11: 0x00040a00,
    12: 0x442a8054, 13: 0x107b9810, 14: 0x01c0c000, 15: 0x02200400,
    16: 0x10000000,
}
W14_FREE_MASK = 0x382c01ff
W14_FREE_BITS = (0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 29, 21, 27, 28)

# Exact 15 LSB-echelon nullspace basis vectors from r40_v6a_crystal_cfg.h
V6A_B_F = (
    0x40000001, 0x00000002, 0x00000004,
    0xc0000008, 0xc0000010, 0x00000020,
    0x00000040, 0x04000880, 0x00000f00,
)
DP13_F = (
    0x00001000, 0x00008000, 0x00010000,
    0x00021000, 0x10001000, 0x00080000,
    0x00100000, 0x00680000, 0x00000010,
)
BHI_HA = (0x00040000, 0x00080000, 0x60000000)
BHI_HB = (0x00200000, 0x08000000, 0x10000000)
DP13_HA = (0x00008800, 0x00011000, 0x00001800)
DP13_HB = (0x00000000, 0x00100000, 0x00600000)
BASIS15 = V6A_B_F + BHI_HA + BHI_HB
DP13_15 = DP13_F + DP13_HA + DP13_HB
CTZ15_EXP = (0, 1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 29, 21, 27, 28)
BHI_MASK = 0x00040000 | 0x00080000 | 0x60000000 | 0x00200000 | 0x08000000 | 0x10000000

W14_SINGLES = (
    0x03c18000, 0xe0c00001, 0x0000a000, 0x00014000, 0x00028000, 0x04408080,
    0x04809900, 0x0500aa00, 0x0600cc00, 0x8000c018, 0x0000c000, 0x00c00000,
)


def rotr(x, n):
    return ((x >> n) | (x << (32 - n))) & M32


def rotl(x, n):
    return ((x << n) | (x >> (32 - n))) & M32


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


def ctz32(x):
    assert x != 0
    return (x & -x).bit_length() - 1


def msb32(x):
    x |= x >> 1
    x |= x >> 2
    x |= x >> 4
    x |= x >> 8
    x |= x >> 16
    return (x - (x >> 1)) & M32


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


def chacha20_block(key8, ctr4):
    st = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574] + list(key8) + list(ctr4)
    x = list(st)

    def qr(a, b, c, d):
        x[a] = (x[a] + x[b]) & M32; x[d] = rotl(x[d] ^ x[a], 16)
        x[c] = (x[c] + x[d]) & M32; x[b] = rotl(x[b] ^ x[c], 12)
        x[a] = (x[a] + x[b]) & M32; x[d] = rotl(x[d] ^ x[a], 8)
        x[c] = (x[c] + x[d]) & M32; x[b] = rotl(x[b] ^ x[c], 7)

    for _ in range(10):
        qr(0, 4, 8, 12); qr(1, 5, 9, 13); qr(2, 6, 10, 14); qr(3, 7, 11, 15)
        qr(0, 5, 10, 15); qr(1, 6, 11, 12); qr(2, 7, 8, 13); qr(3, 4, 9, 14)
    out = [(x[i] + st[i]) & M32 for i in range(16)]
    c = list(ctr4)
    for i in range(4):
        c[i] = (c[i] + 1) & M32
        if c[i] != 0:
            break
    return out, c


def verify_chacha20_rfc8439_and_narrow_msb():
    key = [0x03020100, 0x07060504, 0x0b0a0908, 0x0f0e0d0c,
           0x13121110, 0x17161514, 0x1b1a1918, 0x1f1e1d1c]
    ctr = [0x00000001, 0x09000000, 0x4a000000, 0x00000000]
    ks, nctr = chacha20_block(key, ctr)
    exp = (
        0xe4e7f110, 0x15593bd1, 0x1fdd0f50, 0xc47120a3,
        0xc7f4d1c7, 0x0368c033, 0x9aaa2204, 0x4e6cd4c3,
        0x466482d2, 0x09aa9f07, 0x05d7c214, 0xa2028bd9,
        0xd19c12b5, 0xb94e16de, 0xe883d0cb, 0x4e3c50a2,
    )
    assert tuple(ks) == exp and nctr == [2, 0x09000000, 0x4a000000, 0]
    _, wctr = chacha20_block(key, [M32, M32, M32, 0x41])
    assert wctr == [0, 0, 0, 0x42]
    # Narrow-span msb exactness on all 15 masks in [11..14] and all 127 masks in [3..9]
    for m in range(1, 16):
        alt = m << 11
        a4 = alt >> 11
        a4 |= a4 >> 1
        a4 |= a4 >> 2
        assert ((a4 - (a4 >> 1)) << 11) == msb32(alt)
    for m in range(1, 128):
        alt = m << 3
        a7 = alt >> 3
        a7 |= a7 >> 1
        a7 |= a7 >> 2
        a7 |= a7 >> 4
        assert ((a7 - (a7 >> 1)) << 3) == msb32(alt)
    # Also check v6a_err32 8-bit s0_8_15 ([8..15]) and 7-bit stage2 ([24..30]) narrow msb helpers
    for m in range(1, 256):
        alt = m << 8
        a8 = (alt >> 8) | (alt >> 9) | (alt >> 10) | (alt >> 11) | (alt >> 12) | (alt >> 13) | (alt >> 14) | (alt >> 15)
        assert ((a8 - (a8 >> 1)) << 8) == msb32(alt)
    for m in range(1, 128):
        alt = m << 24
        a7 = (alt >> 24) | (alt >> 25) | (alt >> 26) | (alt >> 27) | (alt >> 28) | (alt >> 29) | (alt >> 30)
        assert ((a7 - (a7 >> 1)) << 24) == msb32(alt)
    return 1


def v5b_build_w14_rref(w15L, s0w15, free_raw):
    """Exact mirror of v5b_build_w14_rref() in r40_v6a_crystal_cfg.h."""
    w = free_raw & W14_FREE_MASK
    bp9 = ((w >> 8) & 1) ^ parity(w15L & 0xaa000500)
    bp10 = ((w >> 8) & 1) ^ parity(w15L & 0xaa000500)
    bp11 = 1 ^ ((w >> 7) & 1) ^ ((w >> 8) & 1) ^ ((s0w15 >> 14) & 1)
    bp12 = (s0w15 >> 14) & 1
    bp13 = (s0w15 >> 14) & 1
    bp14 = (s0w15 >> 14) & 1
    bp15 = 1 ^ ((s0w15 >> 14) & 1)
    bp16 = 1 ^ ((s0w15 >> 14) & 1)
    bp17 = (s0w15 >> 14) & 1
    bp20 = (s0w15 >> 24) & 1
    bp22 = (s0w15 >> 22) & 1
    bp23 = 1 ^ ((s0w15 >> 22) & 1)
    bp24 = 1 ^ ((s0w15 >> 24) & 1)
    bp25 = 1 ^ ((s0w15 >> 24) & 1)
    bp26 = ((w >> 7) & 1) ^ parity(w15L & 0x22220101)
    bp30 = ((w >> 0) & 1) ^ ((w >> 3) & 1) ^ ((w >> 4) & 1) ^ ((w >> 29) & 1)
    bp31 = ((w >> 3) & 1) ^ ((w >> 4) & 1)
    w |= (
        (bp9 << 9) | (bp10 << 10) | (bp11 << 11) | (bp12 << 12) | (bp13 << 13)
        | (bp14 << 14) | (bp15 << 15) | (bp16 << 16) | (bp17 << 17) | (bp20 << 20)
        | (bp22 << 22) | (bp23 << 23) | (bp24 << 24) | (bp25 << 25) | (bp26 << 26)
        | (bp30 << 30) | (bp31 << 31)
    )
    return w


def build_w14_v5a_ref(s0w15, free_raw):
    w = free_raw & W14_FREE_MASK
    b0, b3, b4 = (w >> 0) & 1, (w >> 3) & 1, (w >> 4) & 1
    b7, b8, b29 = (w >> 7) & 1, (w >> 8) & 1, (w >> 29) & 1
    b15 = 1 ^ ((s0w15 >> 14) & 1)
    b23 = 1 ^ ((s0w15 >> 22) & 1)
    b24 = 1 ^ ((s0w15 >> 24) & 1)
    b14 = b13 = b17 = b15 ^ 1
    b16 = b14 ^ 1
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
    return w | (
        (b9 << 9) | (b10 << 10) | (b11 << 11) | (b12 << 12) | (b13 << 13)
        | (b14 << 14) | (b15 << 15) | (b16 << 16) | (b17 << 17) | (b20 << 20)
        | (b22 << 22) | (b23 << 23) | (b24 << 24) | (b25 << 25) | (b26 << 26)
        | (b30 << 30) | (b31 << 31)
    )


def p13_from_w14(w14):
    s14 = s0(w14)
    return (
        ((1 ^ ((s14 >> 8) & 1)) << 4) | ((1 ^ ((s14 >> 11) & 1)) << 11)
        | ((1 ^ ((s14 >> 12) & 1)) << 12) | ((1 ^ ((s14 >> 15) & 1)) << 15)
        | ((1 ^ ((s14 >> 16) & 1)) << 16) | ((1 ^ ((s14 >> 17) & 1)) << 17)
        | ((1 ^ ((s14 >> 19) & 1)) << 19) | ((1 ^ ((s14 >> 20) & 1)) << 20)
        | (((s14 >> 21) & 1) << 21) | ((1 ^ ((s14 >> 21) & 1)) << 22)
        | ((1 ^ ((s14 >> 29) & 1)) << 28)
    )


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
    return ((s1w >> 27) & 1) == 0 and (((s1w >> 3) ^ (s1w >> 6)) & 1) == 1


def compact_free15(w14):
    return (
        (w14 & 0x1ff)
        | (((w14 >> 18) & 3) << 9)
        | (((w14 >> 21) & 1) << 11)
        | (((w14 >> 27) & 7) << 12)
    )


def build_100_eqs():
    def sh(word_idx, mask32):
        return mask32 << ((word_idx - 8) * 32)

    eqs = [(sh(14, m), 1) for m in W14_SINGLES]
    eqs += [
        (sh(15, s0_bit_mask(14)) ^ sh(14, 1 << 15), 1),
        (sh(15, s0_bit_mask(22)) ^ sh(14, 1 << 23), 1),
        (sh(15, s0_bit_mask(24)) ^ sh(14, 1 << 24), 1),
        (sh(14, s1_bit_mask(27)), 0),
        (sh(14, s1_bit_mask(3) ^ s1_bit_mask(6)), 1),
    ]
    for b13, b14s, rhs in (
        (4, 8, 1), (11, 11, 1), (12, 12, 1), (15, 15, 1), (16, 16, 1),
        (17, 17, 1), (19, 19, 1), (20, 20, 1), (21, 21, 0), (22, 21, 1), (28, 29, 1),
    ):
        eqs.append((sh(13, 1 << b13) ^ sh(14, s0_bit_mask(b14s)), rhs))
    eqs += [(sh(13, 0x00cc0006), 1), (sh(12, 0x44), 1), (sh(12, 0x50), 1)]
    for b13s, b12, rhs in (
        (2, 6, 1), (3, 6, 1), (5, 6, 1), (16, 15, 1), (17, 17, 1),
        (19, 19, 1), (21, 21, 1), (26, 26, 1), (30, 30, 0),
    ):
        eqs.append((sh(13, s0_bit_mask(b13s)) ^ sh(12, 1 << b12), rhs))
    eqs.append((sh(12, 0x0cc00060), 1))
    for b12s, b11 in ((10, 9), (12, 11), (20, 18)):
        eqs.append((sh(12, s0_bit_mask(b12s)) ^ sh(11, 1 << b11), 1))
    for b in range(32):
        if (X0[10] >> b) & 1:
            eqs.append((sh(11, s0_bit_mask(b)) ^ sh(15, s1_bit_mask(b)), 0))
            eqs.append((sh(10, 1 << b) ^ sh(15, s1_bit_mask(b)), 1))
    eqs.append((sh(10, 0x40002004), 1))
    for b10s, b14s in ((3, 6), (4, 6), (7, 7), (12, 13), (14, 14)):
        eqs.append((sh(10, s0_bit_mask(b10s)) ^ sh(14, s1_bit_mask(b14s)), 0))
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
    for a, b, rhs in ((5, 6, 0), (9, 16, 1), (13, 16, 1), (15, 16, 1), (26, 27, 0)):
        eqs.append((sh(8, (1 << a) | (1 << b)), rhs))
    eqs.append((sh(8, 0x80004008), 1))
    assert len(eqs) == 100
    return eqs


def gf2_rref(eqs, col_order):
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


def gf2_sample(pivs, raw_bits):
    is_piv = 0
    for c in pivs:
        is_piv |= 1 << c
    vec = raw_bits & (~is_piv)
    for c, (pm, pr) in pivs.items():
        if pr ^ parity(vec & (pm ^ (1 << c))):
            vec |= 1 << c
    return vec


def verify_echelon_basis_static():
    """Verify exact 15x15 identity on W14_FREE_MASK, ctz, disjointness, nullspace, and dp13."""
    union_m = 0
    for i, v in enumerate(BASIS15):
        union_m |= v
        assert ctz32(v) == CTZ15_EXP[i]
        assert (v & X0[14]) == 0
        for m in W14_SINGLES:
            assert parity(v & m) == 0
        assert ((v >> 15) & 1) == 0 and ((v >> 23) & 1) == 0 and ((v >> 24) & 1) == 0
        s1v = s1(v)
        assert ((s1v >> 27) & 1) == 0 and (((s1v >> 3) ^ (s1v >> 6)) & 1) == 0
        # Restriction to the 15 free bits must be the exact 15x15 identity matrix
        for j, fb in enumerate(W14_FREE_BITS):
            assert ((v >> fb) & 1) == (1 if i == j else 0)
        # dp13 XOR delta matches r40_v6a_crystal_cfg.h exactly
        assert (p13_from_w14(0) ^ p13_from_w14(v)) == DP13_15[i]
    assert (union_m & W14_FREE_MASK) == W14_FREE_MASK
    assert (union_m & X0[14]) == 0
    return 1


def verify_echelon_32768_disjoint(w15L, raw_base):
    """Exhaustive 32,768/32,768 W[14] disjointness, all 17 outer eqs, constant dW[14], and RREF parity."""
    w15L = w15L | W15_LOCK_MASK
    s0w15 = s0(w15L)
    w14_0 = v5b_build_w14_rref(w15L, s0w15, raw_base)
    assert w14_0 == build_w14_v5a_ref(s0w15, raw_base)
    dw14_ref = ((w14_0 ^ X0[14]) - w14_0) & M32
    seen = bytearray(1 << 15)
    distinct = 0
    # Gray-like increment via ctz for fast exhaustive scan over all 2^15 subsets
    w = w14_0
    p13 = p13_from_w14(w)
    prev_g = 0
    for step in range(32768):
        if step > 0:
            g = step ^ (step >> 1)
            bit = ctz32(g ^ prev_g)
            prev_g = g
            w ^= BASIS15[bit]
            p13 ^= DP13_15[bit]
        assert verify_w14_all17(w15L, w)
        assert ((w ^ X0[14]) - w) & M32 == dw14_ref
        assert p13_from_w14(w) == p13
        idx = compact_free15(w)
        assert seen[idx] == 0
        seen[idx] = 1
        distinct += 1
    assert distinct == 32768
    return 1


def verify_tg_mod16_and_ha_recovery(w15L, raw_base, s6_bit):
    """Verify tg = tg_base_pre + ((u & 0x1800) << 1) mod 2^16 and exact (HA0, HA1, HA2) recovery."""
    w15L = w15L | W15_LOCK_MASK
    w14_0 = v5b_build_w14_rref(w15L, s0(w15L), raw_base)
    p13_0 = p13_from_w14(w14_0)
    p13_clr = p13_0 & (~0x00001800 & M32)
    dW13_clr = ((p13_clr ^ X0[13]) - p13_clr) & M32
    dW12_s6 = (0x442a802c - ((0 - s6_bit) & 0x58)) & M32
    # Mock base parameter offset (invariant mod 2^18 under HA0, HA1, HA2 since ctz >= 18)
    b0_bs_0 = 0x12345678
    tg_base_pre = (dW12_s6 - (b0_bs_0 + dW13_clr)) & M32
    for ha in range(8):
        ha0, ha1, ha2 = (ha & 1), ((ha >> 1) & 1), ((ha >> 2) & 1)
        w14_a = (
            w14_0
            ^ ((0 - ha0) & BHI_HA[0])
            ^ ((0 - ha1) & BHI_HA[1])
            ^ ((0 - ha2) & BHI_HA[2])
        )
        assert ((w14_a ^ w14_0) & 0x0003ffff) == 0
        p13_a = p13_from_w14(w14_a)
        assert p13_a == (
            p13_0
            ^ ((0 - ha0) & DP13_HA[0])
            ^ ((0 - ha1) & DP13_HA[1])
            ^ ((0 - ha2) & DP13_HA[2])
        )
        dW13_a = ((p13_a ^ X0[13]) - p13_a) & M32
        tg_exact = (dW12_s6 - (b0_bs_0 + dW13_a)) & M32
        # Substitute u matching p13_a on bits {11, 12, 15}
        u_probe = (raw_base & ~0x00009800) | (p13_a & 0x00009800)
        tg_fast = (tg_base_pre + ((u_probe & 0x00001800) << 1)) & M32
        assert (tg_fast & 0xFFFF) == (tg_exact & 0xFFFF)
        # Exact recovery formula from r40p_rung0_s0_15_leaf / r40p_rung0_s1_lo
        x11 = ((u_probe >> 11) ^ (p13_0 >> 11)) & 1
        x12 = ((u_probe >> 12) ^ (p13_0 >> 12)) & 1
        r_ha0 = ((u_probe >> 15) ^ (p13_0 >> 15)) & 1
        r_ha2 = x11 ^ r_ha0
        r_ha1 = x12 ^ r_ha2
        assert (r_ha0, r_ha1, r_ha2) == (ha0, ha1, ha2)
    return 1


def verify_stage1_s0_hoist(wL):
    """Assert every hoisted Stage-1 s0(W[13]) bijection check matches full s0(W[13]) identically."""
    u = wL[13]
    s6 = (wL[12] >> 6) & 1
    s15 = (wL[12] >> 15) & 1
    b19 = (u >> 19) & 1
    # 1. r40p_rung0_s1_lo: s5 ^ s16 == s6 ^ s15
    assert (((u >> 2) ^ (u >> 8) ^ (u >> 12) ^ b19 ^ s6 ^ s15) & 1) == 0
    # 2. r40p_rung0_s1_lo18: b18 solved from s3 ^ p_lo ^ s5_lo == 0
    b18_exp = ((u >> 1) ^ (u >> 2) ^ (u >> 6) ^ (u >> 8) ^ (u >> 10) ^ (u >> 12) ^ b19) & 1
    assert ((u >> 18) & 1) == b18_exp
    # 3. r40p_rung0_s1_hi: b20 solved from s2 == s6 ^ 1
    assert ((u >> 20) & 1) == (((u >> 5) ^ (u >> 9) ^ s6 ^ 1) & 1)
    # 4. r40p_rung0_s1_k21: b21 solved from s3 == s6 ^ 1 and b22 = ~b21
    assert ((u >> 21) & 1) == (((u >> 6) ^ (u >> 10) ^ s6 ^ 1) & 1)
    assert ((u >> 22) & 1) == (((u >> 21) & 1) ^ 1)
    # 5. r40p_rung0_s1_hi_leaf: b23 solved from s5 == s6 ^ 1
    assert ((u >> 23) & 1) == (((u >> 8) ^ (u >> 12) ^ s6 ^ 1) & 1)
    return 1


def verify_f4_f16_f25_proofs():
    assert s0(X0[13]) == 0xC42B802C
    free_mask = (~X0[13]) & M32
    rows_m = (30, 2, 19, 3, 5, 16, 15, 26, 17, 21)
    piv_bits = (5, 9, 26, 6, 8, 2, 18, 29, 3, 7)
    assert len(set(piv_bits)) == 10
    for i, (m, p) in enumerate(zip(rows_m, piv_bits)):
        assert ((s0_bit_mask(m) & free_mask) >> p) & 1 == 1
        for j in range(i):
            assert ((s0_bit_mask(rows_m[j]) & free_mask) >> p) & 1 == 0
    f4_eqs = [(1 << b, 0) for b in range(32) if (X0[13] >> b) & 1]
    f4_eqs += [(s0_bit_mask(m), 0) for m in rows_m]
    p_f4, ok_f4 = gf2_rref(f4_eqs, range(32))
    assert ok_f4 and len(p_f4) == 21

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

    for pat in range(8):
        s9 = 1 if ((pat >> 0) & 1) == 0 else -1
        s11 = 1 if ((pat >> 1) & 1) == 0 else -1
        s18 = 1 if ((pat >> 2) & 1) == 0 else -1
        tgt = (s9 * (1 << 9) + s11 * (1 << 11) + s18 * (1 << 18)) & M32
        pk0, ok0 = gf2_rref([
            (1 << 28, 1),
            (s1_bit_mask(9), 0 if s9 == 1 else 1),
            (s1_bit_mask(11), 0 if s11 == 1 else 1),
            (s1_bit_mask(18), 0 if s18 == 1 else 1),
        ], range(32))
        assert ok0 and len(pk0) == 4
        w0 = gf2_sample(pk0, 0x42690001 ^ pat)
        assert ((s1((w0 + NDK) & M32) - s1(w0)) & M32) == tgt
        pk1, ok1 = gf2_rref([
            (1 << 28, 0), (1 << 29, 1),
            (s1_bit_mask(9), 1 if s9 == 1 else 0), (s1_bit_mask(10), 0 if s9 == 1 else 1),
            (s1_bit_mask(11), 1 if s11 == 1 else 0), (s1_bit_mask(12), 0 if s11 == 1 else 1),
            (s1_bit_mask(18), 1 if s18 == 1 else 0), (s1_bit_mask(19), 0 if s18 == 1 else 1),
        ], range(32))
        assert ok1 and len(pk1) == 8
        w1 = gf2_sample(pk1, 0x69420001 ^ pat)
        assert ((s1((w1 + NDK) & M32) - s1(w1)) & M32) == tgt
        k2_sols = sum(
            1 for a in (-1, 1) for b in (-1, 1) for c in (-1, 1) for d in (-1, 1)
            if a + 2 * b + 8 * c + 16 * d == s9 + 4 * s11
        )
        assert k2_sols == (1 if s9 == s11 else 0)
    return 1


def count_ch45_w(e5L, e5R, e4L, e4R, t6, t5, w=32):
    dp = [0] * 9
    dp[8] = 1
    for i in range(w):
        e5l, e5r = (e5L >> i) & 1, (e5R >> i) & 1
        e4l, e4r = (e4L >> i) & 1, (e4R >> i) & 1
        t6i, t5i = (t6 >> i) & 1, (t5 >> i) & 1
        ndp = [0] * 9
        for xy in range(4):
            x, y = xy & 1, (xy >> 1) & 1
            c6r = (e5r & e4r) | ((1 ^ e5r) & x)
            c6l = (e5l & e4l) | ((1 ^ e5l) & x)
            dd6 = (c6r + 2) - c6l - t6i
            c5r = (e4r & x) | ((1 ^ e4r) & y)
            c5l = (e4l & x) | ((1 ^ e4l) & y)
            dd5 = (c5r + 2) - c5l - t5i
            for u6 in range(3):
                s6v = u6 + dd6
                if s6v & 1:
                    continue
                nu6 = (s6v >> 1) * 3
                for u5 in range(3):
                    val = dp[u6 * 3 + u5]
                    if val:
                        s5v = u5 + dd5
                        if (s5v & 1) == 0:
                            ndp[nu6 + (s5v >> 1)] += val
        dp = ndp
    return sum(dp)


def verify_dp9_vs_bruteforce():
    for w, n_inst in ((6, 32), (8, 2)):
        mw = (1 << w) - 1
        for k in range(n_inst):
            h = hashlib.shake_256(f"dp9-v6a-{w}-{k}".encode()).digest(24)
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
    for v in BHI_HA + BHI_HB:
        assert (v & 0x3FFFF) == 0
        for m in W14_SINGLES:
            assert parity(v & m) == 0
        assert ((v >> 15) & 1) == 0 and ((v >> 23) & 1) == 0 and ((v >> 24) & 1) == 0
        assert ((s1(v) >> 27) & 1) == 0 and (((s1(v) >> 3) ^ (s1(v) >> 6)) & 1) == 0
        assert ((s0(v) >> 8) & 1) == 0
    for v in BHI_HB:
        sv = s0(v)
        for m in (8, 11, 12, 15, 16, 17, 19):
            assert ((sv >> m) & 1) == 0
    for t in range(16):
        h = hashlib.shake_256(f"deriv-v6a-{t}".encode()).digest(40)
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
    wL = [0] * 16
    wR = [0] * 16
    for i in range(8, 16):
        wL[i] = w8_15L[i - 8]
        wR[i] = wL[i] ^ X0[i]
    wL[5] = wR[5] = raw_words[0]
    wL[7] = wR[7] = raw_words[1]
    sx15, s0w15 = s0(X0[15]), s0(wL[15])
    eq6 = [(1 << b, ((wL[15] >> b) & 1) ^ 1) for b in range(32) if (X0[15] >> b) & 1]
    eq6 += [(s0_bit_mask(b), (s0w15 >> b) & 1) for b in range(31) if (sx15 >> b) & 1]
    p6, ok6 = gf2_rref(eq6, range(32))
    assert ok6
    wL[6] = gf2_sample(p6, raw_words[2])
    wR[6] = wL[6] ^ X0[15]
    s0w13 = s0(wL[13])
    w4 = raw_words[3] & (~X0[13] & M32)
    for b in range(32):
        if (X0[13] >> b) & 1 and ((wL[13] >> b) & 1) == 0:
            w4 |= 1 << b
    for m, p in zip((30, 2, 19, 3, 5, 16, 15, 26, 17, 21), (5, 9, 26, 6, 8, 2, 18, 29, 3, 7)):
        cur = parity(w4 & (s0_bit_mask(m) ^ (1 << p)))
        w4 = (w4 & ~(1 << p)) | ((cur ^ ((s0w13 >> m) & 1)) << p)
    wL[4], wR[4] = w4, w4 ^ X0[13]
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
    wL[3] = raw_words[6]
    wL[2] = 0
    wL[1] = (0 - s0(0) - wL[10] - s1(wL[15])) & M32
    wL[0] = (w16 - s0(wL[1]) - wL[9] - s1(wL[14])) & M32
    wL[2] = (w25 - expand_w(wL, 26)[25]) & M32
    wL[1] = (0 - s0(wL[2]) - wL[10] - s1(wL[15])) & M32
    wL[0] = (w16 - s0(wL[1]) - wL[9] - s1(wL[14])) & M32
    for i in range(4):
        wR[i] = wL[i]
    return wL, wR


def invert8(cv1, st8):
    a7, a6, a5, a4, e7, e6, e5, e4 = st8
    A = [cv1[3], cv1[2], cv1[1], cv1[0], 0, 0, 0, 0]
    E = [cv1[7], cv1[6], cv1[5], cv1[4], 0, 0, 0, 0, e4, e5, e6, e7]
    A[7] = (e7 - a7 + S0(a6) + maj(a6, a5, a4)) & M32
    A[6] = (e6 - a6 + S0(a5) + maj(a5, a4, A[7])) & M32
    A[5] = (e5 - a5 + S0(a4) + maj(a4, A[7], A[6])) & M32
    A[4] = (e4 - a4 + S0(A[7]) + maj(A[7], A[6], A[5])) & M32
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
    assert invert8(cv1, s8L) == wL[:8] and invert8(cv1, s8R) == wR[:8]
    AL = {15: sL[0], 14: sL[1], 13: sL[2], 12: sL[3]}
    AR = {15: sR[0], 14: sR[1], 13: sR[2], 12: sR[3]}
    EL = {15: sL[4], 14: sL[5], 13: sL[6], 12: sL[7]}
    ER = {15: sR[4], 14: sR[5], 13: sR[6], 12: sR[7]}
    for r in range(15, 7, -1):
        AL[r - 4] = (EL[r] - AL[r] + S0(AL[r - 1]) + maj(AL[r - 1], AL[r - 2], AL[r - 3])) & M32
        AR[r - 4] = (ER[r] - AR[r] + S0(AR[r - 1]) + maj(AR[r - 1], AR[r - 2], AR[r - 3])) & M32
        EL[r - 4] = (EL[r] - AL[r - 4] - S1(EL[r - 1]) - ch(EL[r - 1], EL[r - 2], EL[r - 3]) - K64[r] - wL[r]) & M32
        ER[r - 4] = (ER[r] - AR[r - 4] - S1(ER[r - 1]) - ch(ER[r - 1], ER[r - 2], ER[r - 3]) - K64[r] - wR[r]) & M32
    assert [AL[7], AL[6], AL[5], AL[4], EL[7], EL[6], EL[5], EL[4]] == s8L
    assert [AR[7], AR[6], AR[5], AR[4], ER[7], ER[6], ER[5], ER[4]] == s8R
    for r in range(7, 3, -1):
        AL[r - 4] = (EL[r] - AL[r] + S0(AL[r - 1]) + maj(AL[r - 1], AL[r - 2], AL[r - 3])) & M32
        AR[r - 4] = (ER[r] - AR[r] + S0(AR[r - 1]) + maj(AR[r - 1], AR[r - 2], AR[r - 3])) & M32
    assert ((AR[4] - AL[4]) & M32) == ((wR[4] - wL[4]) & M32)
    assert AR[3] == AL[3] and AR[2] == AL[2] and AR[1] == AL[1] and AR[0] == AL[0]
    assert ((ER[4] - EL[4]) & M32) == ((AR[4] - AL[4]) & M32)
    t_ch6 = ((ER[6] - EL[6]) - (S1(ER[5]) - S1(EL[5])) + (wR[15] - wL[15])) & M32
    t_ch5 = ((ER[5] - EL[5]) - (S1(ER[4]) - S1(EL[4]))) & M32
    n45 = count_ch45_w(EL[5], ER[5], EL[4], ER[4], t_ch6, t_ch5, w=32)
    assert n45 >= 1
    return n45


def verify_bhi_stage0a_invariance(wL, s16L, s16R):
    w15L, w14_base = wL[15], wL[14]
    w15R = w15L ^ X0[15]
    AL = {15: s16L[0], 14: s16L[1], 13: s16L[2], 12: s16L[3]}
    AR = {15: s16R[0], 14: s16R[1], 13: s16R[2], 12: s16R[3]}
    for r in (15, 14, 13, 12):
        EL_r, ER_r = s16L[4 + (15 - r)], s16R[4 + (15 - r)]
        AL[r - 4] = (EL_r - AL[r] + S0(AL[r - 1]) + maj(AL[r - 1], AL[r - 2], AL[r - 3])) & M32
        AR[r - 4] = (ER_r - AR[r] + S0(AR[r - 1]) + maj(AR[r - 1], AR[r - 2], AR[r - 3])) & M32
    E11L = (s16L[4] - AL[11] - S1(s16L[5]) - ch(s16L[5], s16L[6], s16L[7]) - K64[15] - w15L) & M32
    E11R = (s16R[4] - AR[11] - S1(s16R[5]) - ch(s16R[5], s16R[6], s16R[7]) - K64[15] - w15R) & M32
    A7L = (E11L - AL[11] + S0(AL[10]) + maj(AL[10], AL[9], AL[8])) & M32
    A7R = (E11R - AR[11] + S0(AR[10]) + maj(AR[10], AR[9], AR[8])) & M32
    cE10L = (s16L[5] - AL[10] - S1(s16L[6]) - ch(s16L[6], s16L[7], E11L) - K64[14]) & M32
    cE10R = (s16R[5] - AR[10] - S1(s16R[6]) - ch(s16R[6], s16R[7], E11R) - K64[14]) & M32
    cA6L = (cE10L - AL[10] + S0(AL[9]) + maj(AL[9], AL[8], A7L)) & M32
    cA6R = (cE10R - AR[10] + S0(AR[9]) + maj(AR[9], AR[8], A7R)) & M32
    bB0 = (
        (s16R[7] - s16L[7]) - 2 * (AR[8] - AL[8])
        - (S1(E11R) - S1(E11L)) + (S0(A7R) - S0(A7L))
    ) & M32

    def params(w14):
        w14R = w14 ^ X0[14]
        p13 = p13_from_w14(w14)
        dW13 = ((p13 ^ X0[13]) - p13) & M32
        e10L, e10R = (cE10L - w14) & M32, (cE10R - w14R) & M32
        a6L, a6R = (cA6L - w14) & M32, (cA6R - w14R) & M32
        cE9L = (s16L[6] - AL[9] - S1(s16L[7]) - ch(s16L[7], E11L, e10L) - K64[13]) & M32
        cE9R = (s16R[6] - AR[9] - S1(s16R[7]) - ch(s16R[7], E11R, e10R) - K64[13]) & M32
        cA5L = (cE9L - AL[9] + S0(AL[8]) + maj(AL[8], A7L, a6L)) & M32
        cA5R = (cE9R - AR[9] + S0(AR[8]) + maj(AR[8], A7R, a6R)) & M32
        B0 = (bB0 + ((A7R & a6R) - (A7L & a6L)) - ((E11R & e10R) - (E11L & e10L)) + dW13) & M32
        return p13, cE9L, cE9R, cA5L, cA5R, A7L ^ a6L, A7R ^ a6R, B0

    ref0 = params(w14_base)
    bhi_all = BHI_HA + BHI_HB
    seen = set()
    for mask in range(64):
        delta = 0
        for j in range(6):
            if (mask >> j) & 1:
                delta ^= bhi_all[j]
        w14 = w14_base ^ delta
        assert verify_w14_all17(w15L, w14)
        seen.add(w14)
        cur = params(w14)
        for a, b in zip(ref0, cur):
            assert (a & 0x7FF) == (b & 0x7FF)
        if (mask & 0b000111) == 0:
            for a, b in zip(ref0, cur):
                assert (a & 0xFFFFF) == (b & 0xFFFFF)
    assert len(seen) == 64
    return 1


def main():
    req = json.loads(sys.stdin.read())
    abc_ok = verify_abc_sha256_64()
    chacha_msb_ok = verify_chacha20_rfc8439_and_narrow_msb()
    echelon_static_ok = verify_echelon_basis_static()
    eqs100 = build_100_eqs()
    pivs_full, ok_full = gf2_rref(eqs100, list(range(256)))
    assert ok_full and len(pivs_full) == 100
    d_rem = sum(1 for c in pivs_full if c < 192)
    d_outer = sum(1 for c in pivs_full if c >= 192)
    assert d_rem == 83 and d_outer == 17 and (256 - len(pivs_full)) == 156

    f_proofs_ok = verify_f4_f16_f25_proofs()
    dp9_ok = verify_dp9_vs_bruteforce()
    bhi_deriv_ok = verify_bhi_and_deriv()

    pivs_lock, ok_lock = gf2_rref(eqs100 + [(1 << (7 * 32 + 10), 1)], list(range(256)))
    assert ok_lock and len(pivs_lock) == 101

    out_trials = []
    for row in req["trials"]:
        idx = row["trial"]
        seed_b = hashlib.shake_256(bytes.fromhex(row["seed"]) + b"r40-v6a-alg").digest(100)
        raw256 = int.from_bytes(seed_b[:32], "big")
        raw_extra = struct.unpack(">15I", seed_b[32:92])
        vec = gf2_sample(pivs_lock, raw256)
        w8_15L = [(vec >> (32 * i)) & M32 for i in range(8)]
        assert verify_w14_all17(w8_15L[7], w8_15L[6])
        assert ((w8_15L[7] >> 10) & 1) == 1

        echelon_32768_ok = 1
        if idx == 0:
            echelon_32768_ok = verify_echelon_32768_disjoint(w8_15L[7], raw_extra[0])

        tg_ha_id_ok = 1
        if idx < 16:
            tg_ha_id_ok = verify_tg_mod16_and_ha_recovery(w8_15L[7], raw_extra[0], idx & 1)

        wL, wR = solve_f4_f6_f16_f25_complete(w8_15L, raw_extra[:7])
        s1_hoist_ok = verify_stage1_s0_hoist(wL)
        sL40, sR40 = expand_w(wL, 40), expand_w(wR, 40)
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
            bhi_trial_ok = verify_bhi_stage0a_invariance(wL, stL, stR)

        if idx == 0:
            obs = {
                "abc_ok": abc_ok,
                "chacha_msb_ok": chacha_msb_ok,
                "echelon_static_ok": echelon_static_ok,
                "echelon_32768_ok": echelon_32768_ok,
                "tg_ha_id_ok": tg_ha_id_ok,
                "s1_hoist_ok": s1_hoist_ok,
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
            obs = {
                "ok": 1,
                "tg_ha_ok": tg_ha_id_ok,
                "s1_hoist_ok": s1_hoist_ok,
                "bhi_ok": bhi_trial_ok,
                "n45_pos": 1 if n45 >= 1 else 0,
            }
        out_trials.append({
            "trial": idx,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": obs,
        })

    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
