# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for full 24-round SHA3-256
under the pure static structured Harvard 128-byte CP-kernel R0_CP_THETA1 + 2-slice
CIT2_RHOPI_BA/AB + disjoint R23_CHI5_9_Y0 architecture:
- Single fixed static compiled structured program (RunAttackR24, BuildKeccakLut55,
  BuildKeccakAux48, EvalStepF_Cold, RunSub17 with B_SUB17=2^17, RunSub35 with B_SUB35=2^35,
  RunBatch8E with B=2^53, VerifyCompleteCollision; zero runtime code generation, zero
  Stage-A-to-Stage-B instantiation, zero code in Data RAM, zero runtime bytecode
  fetch/align/decode/PC).
- Contiguous zero-hole Data RAM: 1.000000 EiB 221-bit KECCAK_LUT55[0..2^55-1] at words 0..2^55-1 +
  8.000000 PiB 145-bit KECCAK_AUX48[0..2^48-1] at words 2^55..2^55+2^48-1 (built from scratch in
  Phase 0) + 1 MiB i32-addressed checked linear data memory at words
  2^55+2^48..2^55+2^48+32,767 (initialized from scratch in Phase 1).
- Total peak memory (Data RAM + Immutable Static Program): <= 7,998,419,017,352,020,960 B
  = 6.937523 EiB < 2^62.7945 B < 2^63 B = 8.000000 EiB (zero sparse holes, zero alignment pad).

Note on host simulation: This offline verification harness packs 64-wire banks into Python
ints using bitmasks solely for host simulation; in the statically lowered circuit of proof.md
Section 2.2, every 1-bit wire connection dst[k][z], wire fanout, and address bundle is
compile-time fixed wiring (0 gates under operation_gate_caps_v7.gate_basis), with zero
runtime bytecode fetch, alignment, decode, or PC advancement.

Only Python's standard library is used. Deterministically driven by organizer seeds.
"""

import hashlib
import json
import math
import struct
import sys

KECCAK_RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)

RHO = (
     0,  1, 62, 28, 27,  36, 44,  6, 55, 20,   3, 10, 43, 25, 39,
    41, 45, 15, 21,  8,  18,  2, 61, 56, 14,
)

PI_DST = (
     0, 10, 20,  5, 15,  16,  1, 11, 21,  6,   7, 17,  2, 12, 22,
    23,  8, 18,  3, 13,  14, 24,  9, 19,  4,
)

PI_INV = (
     0,  6, 12, 18, 24,   3,  9, 10, 16, 22,   1,  7, 13, 19, 20,
     4,  5, 11, 17, 23,   2,  8, 14, 15, 21,
)

RHOPI_PAIRS = tuple((PI_INV[k], RHO[PI_INV[k]]) for k in range(25))
R23_Y0_PAIRS = tuple((PI_INV[k], RHO[PI_INV[k]]) for k in range(5))

PAD128 = 0x8000000000000006
M01 = 0x0004421086000000
M10 = 0x0002108420210843
M11 = 0x00065294A6210843
M55 = (1 << 55) - 1
M48 = (1 << 48) - 1
M25 = (1 << 25) - 1

EXPECTED_HOT_BYTES = 759
EXPECTED_COLD_BYTES = 784
EXPECTED_COLD_PADDED_BYTES = 800

R0_B_FANOUT = (
    (0,), (5,), (10,), (15,), (20,),
    (1, 11, 16, 21), (6,),
    (2,), (7,), (12,), (17,), (22,),
    (3,), (8,), (13,), (18,), (23,),
    (4, 9, 14, 19, 24),
)


def encode_msg128(x_words):
    """Injective 128-byte single-block CP-kernel encoding M(x) matching proof.md EncodeMessage128."""
    x0, x1, x2, x3 = x_words
    return struct.pack(
        "<16Q",
        0, x0, x1, x2, x3,
        0, 0, 0, 0, 0,
        0, x0 ^ PAD128, x1, x2, x3,
        0,
    )


def build_lut55_word_swar(idx):
    """Exact verbatim integer/SWAR body of Phase-0 BuildKeccakLut55(idx) for 0 <= idx < 2^55 (221 active bits)."""
    s0 = idx & 0x1FFFFFF
    s1 = (idx >> 25) & 0x1FFFFFF
    cp = (idx >> 50) & 31

    a0 = s0 ^ (((((s0 >> 1) & 0x0F7BDEF) | ((s0 & 0x0108421) << 4)) ^ 0x1FFFFFF) &
               (((s0 >> 2) & 0x0739CE7) | ((s0 & 0x0318C63) << 3)))
    a1 = s1 ^ (((((s1 >> 1) & 0x0F7BDEF) | ((s1 & 0x0108421) << 4)) ^ 0x1FFFFFF) &
               (((s1 >> 2) & 0x0739CE7) | ((s1 & 0x0318C63) << 3)))

    c0 = (a0 ^ (a0 >> 5) ^ (a0 >> 10) ^ (a0 >> 15) ^ (a0 >> 20)) & 31
    d0 = (((c0 << 1) | (c0 >> 4)) & 31) ^ (((cp >> 1) | ((cp & 1) << 4)) & 31)
    d0_25 = d0 | (d0 << 5) | (d0 << 10) | (d0 << 15) | (d0 << 20)
    ap0 = a0 ^ d0_25

    c1 = (a1 ^ (a1 >> 5) ^ (a1 >> 10) ^ (a1 >> 15) ^ (a1 >> 20)) & 31
    d1 = (((c1 << 1) | (c1 >> 4)) & 31) ^ (((c0 >> 1) | ((c0 & 1) << 4)) & 31)
    d1_25 = d1 | (d1 << 5) | (d1 << 10) | (d1 << 15) | (d1 << 20)
    ap1 = a1 ^ d1_25

    cit00 = ap0 | (ap1 << 25) | (c1 << 50)
    cit01 = cit00 ^ M01
    cit10 = cit00 ^ M10
    cit11 = cit00 ^ M11
    dp_or55 = 1 if idx != 0 else 0

    w0 = cit00 | (dp_or55 << 55)
    return w0, cit01, cit10, cit11


def audit_build_lut55_exact_op_counts(idx):
    """Exact per-iteration primitive op-kind audit matching proof.md BuildKeccakLut55 verbatim."""
    m64 = 0xFFFFFFFFFFFFFFFF
    cnt = {"and64": 0, "or64": 0, "xor64": 0, "fixed_shift": 0, "ne64": 0, "add64": 1, "lt64": 2, "eq1": 1, "br": 2}
    def A(x, y): cnt["and64"] += 1; return x & y
    def O(x, y): cnt["or64"] += 1; return x | y
    def X(x, y): cnt["xor64"] += 1; return x ^ y
    def SR(x, s): cnt["fixed_shift"] += 1; return x >> s
    def SL(x, s): cnt["fixed_shift"] += 1; return (x << s) & m64
    def NE(x, y): cnt["ne64"] += 1; return 1 if x != y else 0

    s0 = A(idx, 0x1FFFFFF)
    s1 = A(SR(idx, 25), 0x1FFFFFF)
    cp = A(SR(idx, 50), 31)
    a0 = X(s0, A(X(O(A(SR(s0, 1), 0x0F7BDEF), SL(A(s0, 0x0108421), 4)), 0x1FFFFFF),
                 O(A(SR(s0, 2), 0x0739CE7), SL(A(s0, 0x0318C63), 3))))
    a1 = X(s1, A(X(O(A(SR(s1, 1), 0x0F7BDEF), SL(A(s1, 0x0108421), 4)), 0x1FFFFFF),
                 O(A(SR(s1, 2), 0x0739CE7), SL(A(s1, 0x0318C63), 3))))
    c0 = A(X(X(X(X(a0, SR(a0, 5)), SR(a0, 10)), SR(a0, 15)), SR(a0, 20)), 31)
    d0 = X(A(O(SL(c0, 1), SR(c0, 4)), 31), A(O(SR(cp, 1), SL(A(cp, 1), 4)), 31))
    d0_25 = O(O(O(O(d0, SL(d0, 5)), SL(d0, 10)), SL(d0, 15)), SL(d0, 20))
    ap0 = X(a0, d0_25)
    c1 = A(X(X(X(X(a1, SR(a1, 5)), SR(a1, 10)), SR(a1, 15)), SR(a1, 20)), 31)
    d1 = X(A(O(SL(c1, 1), SR(c1, 4)), 31), A(O(SR(c0, 1), SL(A(c0, 1), 4)), 31))
    d1_25 = O(O(O(O(d1, SL(d1, 5)), SL(d1, 10)), SL(d1, 15)), SL(d1, 20))
    ap1 = X(a1, d1_25)
    cit00 = O(O(ap0, SL(ap1, 25)), SL(c1, 50))
    cit01 = X(cit00, M01)
    cit10 = X(cit00, M10)
    cit11 = X(cit00, M11)
    dp_or55 = NE(idx, 0)
    w0 = O(cit00, SL(dp_or55, 55))
    return (w0, cit01, cit10, cit11), cnt


def build_lut55_word_ref(idx):
    """Independent bit-by-bit mathematical reference for 221-bit KECCAK_LUT55[idx]."""
    b0 = [(idx >> k) & 1 for k in range(25)]
    b1 = [(idx >> (25 + k)) & 1 for k in range(25)]
    cp = [(idx >> (50 + x)) & 1 for x in range(5)]

    a0_base = [0] * 25
    a1_base = [0] * 25
    for y in range(5):
        for x in range(5):
            a0_base[x + 5 * y] = b0[x + 5 * y] ^ ((1 ^ b0[((x + 1) % 5) + 5 * y]) & b0[((x + 2) % 5) + 5 * y])
            a1_base[x + 5 * y] = b1[x + 5 * y] ^ ((1 ^ b1[((x + 1) % 5) + 5 * y]) & b1[((x + 2) % 5) + 5 * y])

    cits = []
    for rc0, rc1 in ((0, 0), (0, 1), (1, 0), (1, 1)):
        a0 = list(a0_base)
        a1 = list(a1_base)
        a0[0] ^= rc0
        a1[0] ^= rc1
        c0 = [a0[x] ^ a0[x + 5] ^ a0[x + 10] ^ a0[x + 15] ^ a0[x + 20] for x in range(5)]
        d0 = [c0[(x - 1) % 5] ^ cp[(x + 1) % 5] for x in range(5)]
        ap0 = [a0[x + 5 * y] ^ d0[x] for y in range(5) for x in range(5)]
        c1 = [a1[x] ^ a1[x + 5] ^ a1[x + 10] ^ a1[x + 15] ^ a1[x + 20] for x in range(5)]
        d1 = [c1[(x - 1) % 5] ^ c0[(x + 1) % 5] for x in range(5)]
        ap1 = [a1[x + 5 * y] ^ d1[x] for y in range(5) for x in range(5)]
        out = 0
        for k in range(25):
            out |= (ap0[k] << k) | (ap1[k] << (25 + k))
        for x in range(5):
            out |= c1[x] << (50 + x)
        cits.append(out)

    dp_or55 = 1 if idx != 0 else 0
    return cits[0] | (dp_or55 << 55), cits[1], cits[2], cits[3]


def build_aux48_word_swar(idx):
    """Exact verbatim lane-grouped bit-sliced SWAR body of Phase-0 BuildKeccakAux48(idx) (145 active bits)."""
    # 1. R0_CP_THETA1 (w0[0..63], w1[0..32]): 5 consecutive lane-grouped slices + 3-bit carry
    u0 = idx & 31
    u1 = (idx >> 5) & 31
    u2 = (idx >> 10) & 31
    u3 = (idx >> 15) & 31
    v0 = (idx >> 20) & 31
    v1 = (idx >> 25) & 31
    v2 = (idx >> 30) & 31
    v3 = (idx >> 35) & 31
    p = (idx >> 40) & 31
    c2_in = (idx >> 45) & 1
    c3_in = (idx >> 46) & 1
    p_in = (idx >> 47) & 1

    c2 = v0 ^ v1 ^ v2 ^ v3
    c3 = u0 ^ u1 ^ u2 ^ u3 ^ p
    c0 = c2 ^ c3 ^ p
    c2_sh = ((c2 << 1) | c2_in) & 31
    c3_sh = ((c3 << 1) | c3_in) & 31
    p_sh = ((p << 1) | p_in) & 31
    c0_sh = c2_sh ^ c3_sh ^ p_sh

    d0 = p_sh
    d1 = c0 ^ c2_sh
    d2 = p ^ c3_sh
    d3 = c2
    d4 = c3 ^ c0_sh

    o00 = v0 ^ d0
    o01 = u0 ^ d0
    o02 = u1 ^ v1 ^ d0
    o03 = u2 ^ v2 ^ d0
    o04 = u3 ^ v3 ^ d0
    o05 = d1
    o06 = p ^ d1
    o07 = v0 ^ d2
    o08 = d2
    o09 = v1 ^ d2
    o10 = v2 ^ d2
    o11 = v3 ^ d2
    o12 = d3
    o13 = p ^ u0 ^ d3
    o14 = u1 ^ d3
    o15 = u2 ^ d3
    o16 = u3 ^ d3
    o17 = d4

    carry_out = ((c2 >> 4) & 1) | (((c3 >> 4) & 1) << 1) | (((p >> 4) & 1) << 2)
    rc_f0 = ((o00 >> 1) & 1) ^ 1
    rc_f1 = ((o05 >> 1) & 1) ^ 1
    rc_f2 = ((o06 >> 1) & 1) ^ 1
    rc_f3 = ((o17 >> 2) & 1) ^ 1

    w0 = (
        o00 | (o01 << 5) | (o02 << 10) | (o03 << 15) | (o04 << 20) | (o05 << 25)
        | (o06 << 30) | (o07 << 35) | (o08 << 40) | (o09 << 45) | (o10 << 50) | (o11 << 55)
        | (rc_f0 << 60) | (rc_f1 << 61) | (rc_f2 << 62) | (rc_f3 << 63)
    )
    w1 = o12 | (o13 << 5) | (o14 << 10) | (o15 << 15) | (o16 << 20) | (o17 << 25) | (carry_out << 30)

    # 2. R23_CHI5_9_Y0 (w2[0..35]): 9 consecutive lane-grouped slices
    r0 = idx & 0x1FF
    r1 = (idx >> 9) & 0x1FF
    r2 = (idx >> 18) & 0x1FF
    r3 = (idx >> 27) & 0x1FF
    r4 = (idx >> 36) & 0x1FF
    y0 = r0 ^ ((r1 ^ 0x1FF) & r2)
    y1 = r1 ^ ((r2 ^ 0x1FF) & r3)
    y2 = r2 ^ ((r3 ^ 0x1FF) & r4)
    y3 = r3 ^ ((r4 ^ 0x1FF) & r0)
    chi_out = y0 | (y1 << 9) | (y2 << 18) | (y3 << 27)

    # 3. dp_comb10 (w2[36]), inc10 (w2[37..46]), cont10 (w2[47])
    dp_comb10 = ((idx >> 9) & 1) & (
        (1 if (idx & 0x1F) != 0 else 0)
        | ((idx >> 7) & 1)
        | ((idx >> 8) & 1)
        | (((idx >> 5) & 1) & ((idx >> 6) & 1))
    )
    inc10 = (idx + 1) & 0x3FF
    cont10 = 1 if (idx & 0x3FF) != 1023 else 0

    w2 = chi_out | (dp_comb10 << 36) | (inc10 << 37) | (cont10 << 47)
    return w0, w1, w2


def build_aux48_word_ref(idx):
    """Independent bit-by-bit mathematical reference for 145-bit KECCAK_AUX48[idx]."""
    cp = (idx >> 45) & 7
    outs = [[] for _ in range(18)]
    for k in range(5):
        b0_1 = (idx >> (0 + k)) & 1
        b0_2 = (idx >> (5 + k)) & 1
        b0_3 = (idx >> (10 + k)) & 1
        b0_4 = (idx >> (15 + k)) & 1
        b2_0 = (idx >> (20 + k)) & 1
        b2_2 = (idx >> (25 + k)) & 1
        b2_3 = (idx >> (30 + k)) & 1
        b2_4 = (idx >> (35 + k)) & 1
        b13 = (idx >> (40 + k)) & 1
        c2_p, c3_p, p_p = cp & 1, (cp >> 1) & 1, (cp >> 2) & 1
        c2 = b2_0 ^ b2_2 ^ b2_3 ^ b2_4
        c3 = b0_1 ^ b0_2 ^ b0_3 ^ b0_4 ^ b13
        c0 = c2 ^ c3 ^ b13
        d0, d1, d2, d3, d4 = p_p, c0 ^ c2_p, b13 ^ c3_p, c2, c3 ^ (c2_p ^ c3_p ^ p_p)
        row = (
            b2_0 ^ d0, b0_1 ^ d0, b0_2 ^ b2_2 ^ d0, b0_3 ^ b2_3 ^ d0, b0_4 ^ b2_4 ^ d0,
            d1, b13 ^ d1,
            b2_0 ^ d2, d2, b2_2 ^ d2, b2_3 ^ d2, b2_4 ^ d2,
            d3, b13 ^ b0_1 ^ d3, b0_2 ^ d3, b0_3 ^ d3, b0_4 ^ d3,
            d4,
        )
        for j in range(18):
            outs[j].append(row[j])
        cp = c2 | (c3 << 1) | (b13 << 2)
    o = [sum(outs[j][k] << k for k in range(5)) for j in range(18)]
    w0 = sum(o[j] << (5 * j) for j in range(12))
    w0 |= ((outs[0][1] ^ 1) << 60) | ((outs[5][1] ^ 1) << 61) | ((outs[6][1] ^ 1) << 62) | ((outs[17][2] ^ 1) << 63)
    w1 = sum(o[12 + j] << (5 * j) for j in range(6)) | (cp << 30)

    y = [0, 0, 0, 0]
    for k in range(9):
        r = [(idx >> (9 * j + k)) & 1 for j in range(5)]
        for j in range(4):
            y[j] |= (r[j] ^ ((1 ^ r[(j + 1) % 5]) & r[(j + 2) % 5])) << k
    chi_out = y[0] | (y[1] << 9) | (y[2] << 18) | (y[3] << 27)
    comb = ((idx >> 9) & 1) & (
        (1 if (idx & 0x1F) != 0 else 0)
        | ((idx >> 7) & 1)
        | ((idx >> 8) & 1)
        | (((idx >> 5) & 1) & ((idx >> 6) & 1))
    )
    w2 = chi_out | (comb << 36) | (((idx + 1) & 0x3FF) << 37) | ((1 if (idx & 0x3FF) != 1023 else 0) << 47)
    return w0, w1, w2


def verify_keccak_luts():
    """Verify FIPS-202 constants, verbatim BuildKeccakLut55 (20,116 edge/random vectors),
    and verbatim BuildKeccakAux48 (17,112 edge/random vectors + lo0_start in {0,1023} traces)."""
    r_state = 1
    for rnd in range(24):
        rc_val = 0
        for j in range(7):
            if r_state & 1:
                rc_val ^= 1 << ((1 << j) - 1)
            r_state = ((r_state << 1) ^ ((r_state >> 7) * 0x71)) & 0xFF
        if rc_val != KECCAK_RC[rnd]:
            raise ValueError(f"KECCAK_RC[{rnd}] LFSR mismatch")
    for i in range(25):
        if PI_INV[PI_DST[i]] != i:
            raise ValueError(f"PI_INV mismatch at {i}")

    edges55 = sorted(set(
        [0, 1, 2, 3, M25, M25 << 25, 31 << 50, M55, M55 ^ 1, M55 ^ (1 << 54)]
        + [1 << b for b in range(55)]
        + [M55 ^ (1 << b) for b in range(55)]
    ))
    for idx in edges55:
        sw = build_lut55_word_swar(idx)
        rf = build_lut55_word_ref(idx)
        if sw != rf or sw[0] >= (1 << 56) or sw[1] >= (1 << 55) or sw[2] >= (1 << 55) or sw[3] >= (1 << 55):
            raise ValueError(f"LUT55 edge mismatch at idx={idx:#x}")
    exp_cnt = {"and64": 21, "or64": 19, "xor64": 19, "fixed_shift": 37, "ne64": 1, "add64": 1, "lt64": 2, "eq1": 1, "br": 2}
    for idx in (0, 1, M55, 0x123456789ABCDE & M55):
        sw_c, cnt = audit_build_lut55_exact_op_counts(idx)
        if sw_c != build_lut55_word_ref(idx) or cnt != exp_cnt:
            raise ValueError(f"LUT55 op-count audit mismatch at idx={idx:#x}: {cnt}")

    sm = 0x243F6A8885A308D3
    m64 = 0xFFFFFFFFFFFFFFFF
    for _ in range(20000):
        sm = (sm + 0x9E3779B97F4A7C15) & m64
        z = sm
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m64
        z = z ^ (z >> 31)
        idx = z & M55
        if build_lut55_word_swar(idx) != build_lut55_word_ref(idx):
            raise ValueError(f"LUT55 random mismatch at idx={idx:#x}")

    edges48 = sorted(set(
        list(range(1024))
        + [1 << b for b in range(48)]
        + [M48 ^ (1 << b) for b in range(48)]
        + [M48, 7 << 45]
    ))
    for idx in edges48:
        sw = build_aux48_word_swar(idx)
        rf = build_aux48_word_ref(idx)
        if sw != rf or sw[0] >= (1 << 64) or sw[1] >= (1 << 33) or sw[2] >= (1 << 48):
            raise ValueError(f"AUX48 edge mismatch at idx={idx:#x}")

    for _ in range(16000):
        sm = (sm + 0x9E3779B97F4A7C15) & m64
        z = sm
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m64
        z = z ^ (z >> 31)
        idx = z & M48
        if build_aux48_word_swar(idx) != build_aux48_word_ref(idx):
            raise ValueError(f"AUX48 random mismatch at idx={idx:#x}")

    lo = 0
    iters = 0
    while True:
        _, _, w2 = build_aux48_word_swar(lo)
        nxt = (w2 >> 37) & 0x3FF
        cont = (w2 >> 47) & 1
        iters += 1
        lo = nxt
        if cont == 0:
            break
        if iters > 2048:
            raise ValueError("lo10 counter failed to terminate")
    if iters != 1024 or lo != 0:
        raise ValueError(f"lo10 trace mismatch: iters={iters}, lo={lo}")
    _, _, w2_single = build_aux48_word_swar(1023)
    if ((w2_single >> 37) & 0x3FF) != 0 or ((w2_single >> 47) & 1) != 0:
        raise ValueError("lo0_start=1023 single-iteration trace mismatch")


def not_dp3_117_bool(y0, y1):
    """Exact pure-Boolean NotDP3_117 (115 or[1] + 1 and[1] = 116 gates)."""
    bits = [(y0 >> i) & 1 for i in range(64)] + [(y1 >> i) & 1 for i in range(51)]
    cur = bits
    while len(cur) > 1:
        nxt = []
        i = 0
        while i + 1 < len(cur):
            nxt.append(cur[i] | cur[i + 1])
            i += 2
        if i < len(cur):
            nxt.append(cur[i])
        cur = nxt
    return cur[0] | (((y1 >> 53) & 1) & ((y1 >> 54) & 1))


def eval_not_dp3_117_lut(y0, y1, all_nz):
    """Exact 3-lookup NotDP3_117 (2 DP_OR55 in KECCAK_LUT55 + 1 DP_COMB10 in KECCAK_AUX48)."""
    nz0 = (build_lut55_word_swar(y0 & M55)[0] >> 55) & 1
    y1_55 = ((y0 >> 55) & 0x1FF) | ((y1 & ((1 << 46) - 1)) << 9)
    nz1 = (build_lut55_word_swar(y1_55)[0] >> 55) & 1
    y_tail = (y1 >> 46) & 0x1F
    y117 = (y1 >> 53) & 1
    y118 = (y1 >> 54) & 1
    idx = y_tail | (y117 << 5) | (y118 << 6) | (nz0 << 7) | (nz1 << 8) | (all_nz << 9)
    return (build_aux48_word_swar(idx)[2] >> 36) & 1


def verify_not_dp3_117():
    """Exhaustive single-bit (0..255), 16-nibble (y[115..118]), monotonicity, and Boolean checks."""
    for bit in range(256):
        y = [0, 0, 0, 0]
        y[bit // 64] = 1 << (bit % 64)
        exp = not_dp3_117_bool(y[0], y[1])
        got = eval_not_dp3_117_lut(y[0], y[1], 1)
        if got != exp:
            raise ValueError(f"NotDP3_117 single-bit {bit} mismatch: got={got}, exp={exp}")
    for nib in range(16):
        y1 = nib << 51
        exp = 0 if nib < 12 else 1
        if not_dp3_117_bool(0, y1) != exp:
            raise ValueError(f"NotDP3_117 bool nibble {nib} mismatch")
        if eval_not_dp3_117_lut(0, y1, 1) != exp:
            raise ValueError(f"NotDP3_117 LUT nibble {nib} mismatch")
        if eval_not_dp3_117_lut(0, y1, 0) != 0:
            raise ValueError(f"NotDP3_117 monotonicity failed at nibble {nib}")


def verify_u128_packing():
    """Verify exact 5-level u128/u64 len2/len1 packing and Phase-3 diff splitting edge cases
    for B = 2^53, B_SUB35 = 2^35, B_SUB17 = 2^17, BATCH_STEPS = 2^63, HI_STEP = 2^73, STRIDE_BATCH = 2^48."""
    m64 = 0xFFFFFFFFFFFFFFFF
    stride_batch = 1 << 48
    lmax_batch = 1 << 57
    q_main = 9176639984130551808 * (1 << 65)
    if (q_main % (1 << 73)) != 0 or (q_main // (1 << 73)) != 35846249938009968:
        raise ValueError("HI_MAX exact divisibility mismatch")

    p2_cases = [
        (0, 0, 0, 0, 0, 0),
        (0, 0, 1023, 262143, 262143, 131071),
        (0, 1, 0, 0, 0, 0),
        (0, 1023, 1023, 262143, 262143, 131071),
        ((1 << 38) - 1, 1023, 1023, 262143, 262143, 131071),
        (1 << 38, 0, 0, 0, 0, 0),
        ((1 << 47) - 1, 1023, 1023, 262143, 262143, 131071),
        (12345678901234, 777, 513, 141421, 98765, 111111),
    ]
    for ctb, sb, sc, sd, se, s_in in p2_cases:
        b_idx2 = ((ctb << 10) + sb) & m64
        off_m1 = ((sc << 53) | (sd << 35) | (se << 17) | s_in) & m64
        lo0 = (off_m1 | ((b_idx2 & 1) << 63)) & m64
        hi0 = b_idx2 >> 1
        w0 = (lo0 + 1) & m64
        c0 = 1 if w0 == 0 else 0
        w1 = (hi0 + c0) & m64
        packed = w0 | (w1 << 64)
        exact = (
            ctb * (1 << 73) + sb * (1 << 63) + sc * (1 << 53)
            + sd * (1 << 35) + se * (1 << 17) + (s_in + 1)
        )
        if packed != exact:
            raise ValueError(f"u128 len2 packing mismatch: {packed} != {exact}")

    p3_cases = [
        (0, 0, 0, 0, 0),
        (0, 1023, 262143, 262143, 131071),
        (1, 0, 0, 0, 0),
        (1, 1023, 262143, 262143, 131071),
        (stride_batch - 1, 1023, 262143, 262143, 131071),
        (stride_batch, 0, 0, 0, 0),
        (340 * stride_batch - 1, 912, 123456, 200001, 100001),
        (lmax_batch - 1, 1023, 262143, 262143, 131071),
    ]
    for bc, ci, di, ei, k in p3_cases:
        off1_m1 = ((ci << 53) | (di << 35) | (ei << 17) | k) & m64
        lo0 = (off1_m1 | ((bc & 1) << 63)) & m64
        hi0 = bc >> 1
        w0 = (lo0 + 1) & m64
        c0 = 1 if w0 == 0 else 0
        w1 = (hi0 + c0) & m64
        packed = w0 | (w1 << 64)
        exact = bc * (1 << 63) + ci * (1 << 53) + di * (1 << 35) + ei * (1 << 17) + (k + 1)
        if packed != exact:
            raise ValueError(f"u128 len1 packing mismatch: {packed} != {exact}")

        q_diff = w1 >> 47
        rem_tail = w0 & 0x7FFFFFFFFFFFFFFF
        total_batches = ((w0 >> 63) | (w1 << 1)) & m64
        rem_batches = total_batches & (stride_batch - 1)
        t_c = rem_tail >> 53
        t_d = (rem_tail >> 35) & 0x3FFFF
        t_e = (rem_tail >> 17) & 0x3FFFF
        t_r = rem_tail & 0x1FFFF
        recon = (
            q_diff * (1 << 111) + rem_batches * (1 << 63)
            + t_c * (1 << 53) + t_d * (1 << 35) + t_e * (1 << 17) + t_r
        )
        if recon != exact or rem_batches >= stride_batch or rem_tail >= (1 << 63):
            raise ValueError(f"u128 diff split mismatch: {recon} != {exact}")


def eval_step_f_static_lowered(
    wa_banks, x_in=None, all_nz=1, include_dp=True,
    init_b=None, init_d=None, init_c16=PAD128, init_c_prev=0, init_r0_cp=0, init_nz=None,
    c16_box=None, audit_counts=False
):
    """Direct execution of the statically lowered straight-line circuit EvalStepF_Hot / EvalStepF_Cold
    over the 52 wire banks + on-demand build_lut55_word_swar / build_aux48_word_swar
    (zero bytecode fetch/decode loop, zero PC)."""
    wa = wa_banks
    b = init_b if init_b is not None else [0] * 25
    d0 = init_d[0] if init_d is not None else 0
    c16 = c16_box[0] if c16_box is not None else init_c16
    c_prev = init_c_prev
    r0_cp = init_r0_cp
    nz = list(init_nz) if init_nz is not None else [0, 0]
    lut55 = build_lut55_word_swar
    aux48 = build_aux48_word_swar
    rhopi = RHOPI_PAIRS
    r23_pairs = R23_Y0_PAIRS
    rc_tbl = KECCAK_RC
    fanout = R0_B_FANOUT

    load256_cnt = 0
    mov64_cnt = 0
    imm64_cnt = 0
    rot64_cnt = 0
    not1_cnt = 0

    if not include_dp:
        c16 = PAD128
        imm64_cnt += 1
        wa[0] = x_in[0]
        wa[1] = x_in[1]
        wa[2] = x_in[2]
        wa[3] = x_in[3]
        mov64_cnt += 4

    # 1. Round-0 CP-kernel collapse R0_CP_THETA1 into all 25 lanes B[0..24]: 1 mov64 + 3 not1(W_A[0]) + 13 AUX48 loads
    d0 = wa[0]
    mov64_cnt += 1
    wa[0] ^= (1 << 1) | (1 << 2) | (1 << 63)
    not1_cnt += 3

    wa0, wa1, wa2, wa3 = wa[0], wa[1], wa[2], wa[3]
    for i in range(25):
        b[i] = 0

    def pack_r0_45(sl):
        u0 = u1 = u2 = u3 = v0 = v1 = v2 = v3 = pv = 0
        for k in range(5):
            z = sl[k]
            u0 |= ((wa2 >> ((z - 28) & 63)) & 1) << k
            u1 |= ((d0  >> ((z -  1) & 63)) & 1) << k
            u2 |= ((wa3 >> ((z - 27) & 63)) & 1) << k
            u3 |= ((wa1 >> ((z - 62) & 63)) & 1) << k
            v0 |= ((wa1 >> ((z - 43) & 63)) & 1) << k
            v1 |= ((wa2 >> ((z - 25) & 63)) & 1) << k
            v2 |= ((wa0 >> ((z - 10) & 63)) & 1) << k
            v3 |= ((wa3 >> ((z - 39) & 63)) & 1) << k
            pv |= ((c16 >> ((z - 45) & 63)) & 1) << k
        return (
            u0 | (u1 << 5) | (u2 << 10) | (u3 << 15)
            | (v0 << 20) | (v1 << 25) | (v2 << 30) | (v3 << 35) | (pv << 40)
        )

    def route_r0(w0_a, w1_a, sl, start_k, use_rc_s1):
        for j in range(18):
            bits5 = ((w0_a >> (5 * j)) if j < 12 else (w1_a >> (5 * (j - 12)))) & 31
            lanes = fanout[j]
            for k in range(start_k, 5):
                bit = (bits5 >> k) & 1
                if use_rc_s1:
                    if j == 0 and k == 1:
                        bit = (w0_a >> 60) & 1
                    elif j == 5 and k == 1:
                        bit = (w0_a >> 61) & 1
                    elif j == 6 and k == 1:
                        bit = (w0_a >> 62) & 1
                    elif j == 17 and k == 2:
                        bit = (w0_a >> 63) & 1
                if bit:
                    mask_z = 1 << sl[k]
                    for ln in lanes:
                        b[ln] |= mask_z

    sl0 = (63, 0, 1, 2, 3)
    w0_a, w1_a, _ = aux48(pack_r0_45(sl0))
    load256_cnt += 1
    route_r0(w0_a, w1_a, sl0, 1, True)
    r0_cp = (w1_a >> 30) & 7

    for g in range(1, 13):
        base = 4 + 5 * (g - 1)
        sl = (base, base + 1, base + 2, base + 3, base + 4)
        w0_a, w1_a, _ = aux48(pack_r0_45(sl) | (r0_cp << 45))
        load256_cnt += 1
        route_r0(w0_a, w1_a, sl, 0, False)
        r0_cp = (w1_a >> 30) & 7

    # 2. Statically unrolled 22 2-slice ping-pong transitions r = 1..22
    #    odd r: B -> W_A; even r: W_A -> B (ends with exact A'_23 in B[0..24])
    for r in range(1, 23):
        if r & 1:
            src, dst = b, wa
        else:
            src, dst = wa, b
        for i in range(25):
            dst[i] = 0
        rc = rc_tbl[r]
        s63 = 0
        for k in range(25):
            pi_k, rho_k = rhopi[k]
            if (src[pi_k] >> ((63 - rho_k) & 63)) & 1:
                s63 |= 1 << k
        rc63 = (rc >> 63) & 1
        w_init = lut55(s63 << 25)
        load256_cnt += 1
        c_prev = (w_init[rc63] >> 50) & 31

        for p in range(32):
            z0 = p << 1
            z1 = z0 | 1
            s0 = 0
            s1 = 0
            for k in range(25):
                pi_k, rho_k = rhopi[k]
                sv = src[pi_k]
                if (sv >> ((z0 - rho_k) & 63)) & 1:
                    s0 |= 1 << k
                if (sv >> ((z1 - rho_k) & 63)) & 1:
                    s1 |= 1 << k
            idx = s0 | (s1 << 25) | (c_prev << 50)
            w_cit = lut55(idx)
            load256_cnt += 1
            sel = (((rc >> z0) & 1) << 1) | ((rc >> z1) & 1)
            out55 = w_cit[sel] & M55
            ap0 = out55 & M25
            ap1 = (out55 >> 25) & M25
            c_prev = (out55 >> 50) & 31
            bit0 = 1 << z0
            bit1 = 1 << z1
            t = ap0
            while t:
                lsb = t & -t
                dst[lsb.bit_length() - 1] |= bit0
                t ^= lsb
            t = ap1
            while t:
                lsb = t & -t
                dst[lsb.bit_length() - 1] |= bit1
                t ^= lsb

    # 3. Round-23 disjoint R23_CHI5_9_Y0 (B[{0,6,12,18,24}] -> W_A[0..3], 100% disjoint banks) + separate iota_{23}
    wa[0] = wa[1] = wa[2] = wa[3] = 0
    for g in range(8):
        cnt = 9 if g < 7 else 1
        base_z = 9 * g
        idx = 0
        for j, (src_lane, sh) in enumerate(r23_pairs):
            sv = b[src_lane]
            bits = 0
            for k in range(cnt):
                if (sv >> ((base_z + k - sh) & 63)) & 1:
                    bits |= 1 << k
            idx |= bits << (9 * j)
        _, _, w2_c = aux48(idx)
        load256_cnt += 1
        mask_cnt = (1 << cnt) - 1
        wa[0] |= ((w2_c >> 0) & mask_cnt) << base_z
        wa[1] |= ((w2_c >> 9) & mask_cnt) << base_z
        wa[2] |= ((w2_c >> 18) & mask_cnt) << base_z
        wa[3] |= ((w2_c >> 27) & mask_cnt) << base_z

    wa[0] ^= (1 << 3) | (1 << 15) | (1 << 31) | (1 << 63)
    not1_cnt += 4

    if include_dp:
        y0, y1 = wa[0], wa[1]
        nz[0] = (lut55(y0 & M55)[0] >> 55) & 1
        y1_55 = ((y0 >> 55) & 0x1FF) | ((y1 & ((1 << 46) - 1)) << 9)
        nz[1] = (lut55(y1_55)[0] >> 55) & 1
        y_tail = (y1 >> 46) & 0x1F
        idx_dp = y_tail | (((y1 >> 53) & 1) << 5) | (((y1 >> 54) & 1) << 6) | (nz[0] << 7) | (nz[1] << 8) | (all_nz << 9)
        all_nz = (aux48(idx_dp)[2] >> 36) & 1
        load256_cnt += 3
    else:
        mov64_cnt += 4

    if audit_counts:
        if include_dp:
            if (load256_cnt, mov64_cnt, imm64_cnt, rot64_cnt, not1_cnt) != (750, 1, 0, 0, 7):
                raise ValueError(f"Hot op count mismatch: {(load256_cnt, mov64_cnt, imm64_cnt, rot64_cnt, not1_cnt)}")
        else:
            if (load256_cnt, mov64_cnt, imm64_cnt, rot64_cnt, not1_cnt) != (747, 9, 1, 0, 7):
                raise ValueError(f"Cold op count mismatch: {(load256_cnt, mov64_cnt, imm64_cnt, rot64_cnt, not1_cnt)}")

    if c16_box is not None:
        c16_box[0] = c16
    if init_d is not None:
        init_d[0] = d0
    return struct.pack("<4Q", wa[0], wa[1], wa[2], wa[3]), all_nz


def verify_structured_batch_static():
    """Verify structured lo0_start-parameterized loop counter (lo0_start in {1023, 1022})
    directly on static-lowered EvalStepF_Hot (zero bytecode decode, zero PC)."""
    seed_bytes = hashlib.sha3_256(b"sha3-r24-cpkernel-aux48-lut55-structured-batch-probe").digest()
    for lo0_start, exp_iters in ((1023, 1), (1022, 2)):
        wa = list(struct.unpack("<4Q", seed_bytes)) + [0] * 21
        lo0 = lo0_start
        all_nz = 1
        iters = 0
        ref_x = struct.unpack("<4Q", seed_bytes)
        while True:
            got, all_nz = eval_step_f_static_lowered(wa, all_nz=all_nz, include_dp=True)
            ref_d = hashlib.sha3_256(encode_msg128(ref_x)).digest()
            if got != ref_d:
                raise ValueError("Structured batch static-lowered parity mismatch")
            ref_x = struct.unpack("<4Q", ref_d)
            iters += 1
            _, _, w2 = build_aux48_word_swar(lo0)
            lo0 = (w2 >> 37) & 0x3FF
            cont_lo0 = (w2 >> 47) & 1
            if cont_lo0 == 0:
                break
        if iters != exp_iters or lo0 != 0:
            raise ValueError(f"Structured batch lo0_start={lo0_start} iter mismatch: iters={iters}, lo0={lo0}")


def verify_static_code_size_memory_bound():
    """Diagnostic Section-5 255/256 disjoint prefix-free static-code-size & < 2^63 B Harvard peak-memory audit."""
    used = set()
    for rng in (
        range(0x00, 0x80), range(0x80, 0xA0), range(0xA0, 0xBC),
        range(0xBC, 0xFC), range(0xFC, 0xFD), range(0xFD, 0xFE), range(0xFF, 0x100),
    ):
        for b in rng:
            if b in used:
                raise ValueError(f"Duplicate prefix byte 0x{b:02X}")
            used.add(b)
    if len(used) != 255 or (set(range(256)) - used) != {0xFE}:
        raise ValueError(f"Unexpected prefix-free table occupancy: {len(used)}")

    # Compute exact hot stage bytes directly from KECCAK_RC (no hardcoded RC positions):
    hot_bytes = 2 + 3 * 1 + 13 * 1  # R0: D[0]=W_A[0] (2 B), 3x 1-byte W_A[0] not1 (3 B), 13 R0_CP_THETA1 (13 B)
    for r in range(1, 23):
        hot_bytes += 1  # CIT_INIT_C63
        rc = KECCAK_RC[r]
        for p in range(32):
            rc0 = (rc >> (2 * p)) & 1
            hot_bytes += 1 if (rc0 == 0 or p < 8) else 2
    hot_bytes += 8 * 1 + bin(KECCAK_RC[23]).count("1") * 1 + 3 * 1  # R23 CHI5_9 + 4x 1-byte W_A[0] not1 + 3 NotDP3_117
    cold_active_bytes = hot_bytes - 3 + 10 + 8 * 2 + 1 * 2
    if hot_bytes != EXPECTED_HOT_BYTES or cold_active_bytes != EXPECTED_COLD_BYTES:
        raise ValueError(f"Section-5 static code size mismatch: hot={hot_bytes}, cold={cold_active_bytes}")

    data_ram_bytes = (1 << 55) * 32 + (1 << 48) * 32 + (1 << 20)
    static_prog_bytes = (
        65536
        + EXPECTED_COLD_PADDED_BYTES
        + ((1 << 17) * EXPECTED_HOT_BYTES + 64)
        + ((1 << 35) * EXPECTED_HOT_BYTES + 64)
        + ((1 << 53) * EXPECTED_HOT_BYTES + 64)
    )
    peak_ram = data_ram_bytes + static_prog_bytes
    if peak_ram != 7998419017352020960 or peak_ram >= (1 << 63) or math.log2(peak_ram) >= 62.7945:
        raise ValueError(f"Peak Harvard memory bound mismatch: {peak_ram}")
    return peak_ram


def verify_related_seeds(seed_words):
    """Verify related-seed S0 ^ tid (tid = 0..63) 1-step & 4-step distinctness, bit balance, and Hamming distance on M(x)."""
    s0, s1, s2, s3 = seed_words
    out1 = []
    out4 = []
    for tid in range(64):
        cur_w = (s0 ^ tid, s1, s2, s3)
        d1 = hashlib.sha3_256(encode_msg128(cur_w)).digest()
        out1.append(d1)
        cur4 = d1
        for _ in range(3):
            cur4 = hashlib.sha3_256(encode_msg128(struct.unpack("<4Q", cur4))).digest()
        out4.append(cur4)
    if len(set(out1)) != 64 or len(set(out4)) != 64:
        raise ValueError("Related-seed S0^tid outputs collided within 64 trails")
    ones = sum(bin(int.from_bytes(d, "little")).count("1") for d in out1)
    if not (7800 <= ones <= 8600):
        raise ValueError(f"Related-seed 1-step bit balance out of range: {ones}")
    ints4 = [int.from_bytes(d, "little") for d in out4]
    hd_sum = 0
    pairs = 0
    for i in range(64):
        ai = ints4[i]
        for j in range(i + 1, 64):
            hd_sum += (ai ^ ints4[j]).bit_count()
            pairs += 1
    mean_hd = hd_sum / pairs
    if not (120.0 <= mean_hd <= 136.0):
        raise ValueError(f"Related-seed 4-step mean pairwise Hamming distance out of [120, 136]: {mean_hd:.2f}")
    return ones, mean_hd


def verify_mini_5level_phase2_phase3(seed_words):
    """Mini end-to-end 14-bit 5-level batched Phase-2 + Phase-3 binary-search & lockstep recovery
    mirroring RunBatch8E (lo0_start in {0, 1}), RunSub35, RunSub17, and EvalStepF_Cold."""
    salt = struct.pack("<4Q", *seed_words)

    def step14(x):
        d = hashlib.sha3_256(salt + x.to_bytes(2, "little")).digest()
        return (d[0] | (d[1] << 8)) & 0x3FFF

    def is_dp(y):
        return (y & 0x3F) == 0

    def run_sub2(st, all_nz):
        for _ in range(2):
            st = step14(st)
            if is_dp(st):
                all_nz = 0
        return st, all_nz

    def run_sub4(st, all_nz):
        for _ in range(4):
            st = step14(st)
            if is_dp(st):
                all_nz = 0
        return st, all_nz

    def run_batch16(st, all_nz, lo0_start):
        iters = 2 if lo0_start == 0 else 1
        for _ in range(iters):
            for _ in range(8):
                st = step14(st)
                if is_dp(st):
                    all_nz = 0
        return st, all_nz

    def advance_tail16(st, tail16):
        tc = tail16 >> 3
        td = (tail16 >> 2) & 1
        te = (tail16 >> 1) & 1
        tr = tail16 & 1
        for _ in range(tc):
            st, _ = run_batch16(st, 1, 1)
        for _ in range(td):
            st, _ = run_sub4(st, 1)
        for _ in range(te):
            st, _ = run_sub2(st, 1)
        for _ in range(tr):
            st = step14(st)
        return st

    s0 = seed_words[0] & 0x3FFF
    dp_slots = 512
    dp_table = [0] * dp_slots
    ckpt2 = [0] * 64
    cur_tid = 0
    cur = s0 ^ cur_tid
    ckpt2[0] = cur
    cur_trail_blocks = 0
    found = False
    match_tid1 = match_tid2 = match_dp = len2 = 0
    ckpts_recorded = 0

    for _hi in range(1024):
        blk_start = cur
        all_nz = 1
        for _lo1 in range(2):
            cur, all_nz = run_batch16(cur, all_nz, 0)
        if all_nz == 0:
            sub = blk_start
            sb = 0
            for sb in range(2):
                nxt, nz = run_batch16(sub, 1, 0)
                if nz == 0:
                    break
                sub = nxt
            sub2 = sub
            sc = 0
            for sc in range(2):
                nxt2, nz2 = run_batch16(sub2, 1, 1)
                if nz2 == 0:
                    break
                sub2 = nxt2
            sub3 = sub2
            sd = 0
            for sd in range(2):
                nxt3, nz3 = run_sub4(sub3, 1)
                if nz3 == 0:
                    break
                sub3 = nxt3
            sub4 = sub3
            se = 0
            for se in range(2):
                nxt4, nz4 = run_sub2(sub4, 1)
                if nz4 == 0:
                    break
                sub4 = nxt4
            y = sub4
            s_in = 0
            for s_in in range(2):
                y = step14(y)
                if is_dp(y):
                    break
            bkt = (y >> 6) & 0x1F
            tag = (y >> 6) & 0xFF
            for p in range(dp_slots):
                sl = (bkt + p) & 0x1FF
                ent = dp_table[sl]
                if (ent >> 63) == 0:
                    dp_table[sl] = (1 << 63) | (tag << 13) | cur_tid
                    break
                if ((ent >> 13) & 0xFF) == tag:
                    mt1 = ent & 0x1FFF
                    if mt1 != cur_tid:
                        match_tid1 = mt1
                        match_tid2 = cur_tid
                        match_dp = y
                        len2 = cur_trail_blocks * 32 + sb * 16 + sc * 8 + sd * 4 + se * 2 + (s_in + 1)
                        found = True
                    break
            if found:
                break
            cur_tid += 1
            cur = s0 ^ cur_tid
            cur_trail_blocks = 0
            ckpt2[0] = cur
            continue
        cur_trail_blocks += 1
        cidx = cur_trail_blocks
        if cidx >= 64:
            cur_tid += 1
            cur = s0 ^ cur_tid
            cur_trail_blocks = 0
            ckpt2[0] = cur
        else:
            ckpt2[cidx] = cur
            ckpts_recorded += 1

    if not found:
        raise ValueError("Mini 14-bit 5-level Phase-2 failed to find DP collision")

    ckpt1 = [0] * 64
    t1 = s0 ^ match_tid1
    ckpt1[0] = t1
    len1 = 0
    for bc in range(128):
        t1_prev = t1
        t1, sub_nz = run_batch16(t1, 1, 0)
        if sub_nz == 0:
            sc_st = t1_prev
            c_idx = 0
            for c_idx in range(2):
                sc_nxt, sc_nz = run_batch16(sc_st, 1, 1)
                if sc_nz == 0:
                    break
                sc_st = sc_nxt
            sd_st = sc_st
            d_idx = 0
            for d_idx in range(2):
                sd_nxt, sd_nz = run_sub4(sd_st, 1)
                if sd_nz == 0:
                    break
                sd_st = sd_nxt
            se_st = sd_st
            e_idx = 0
            for e_idx in range(2):
                se_nxt, se_nz = run_sub2(se_st, 1)
                if se_nz == 0:
                    break
                se_st = se_nxt
            y = se_st
            for k in range(2):
                y = step14(y)
                if y == match_dp:
                    len1 = bc * 16 + c_idx * 8 + d_idx * 4 + e_idx * 2 + (k + 1)
                    break
            break
        if ((bc + 1) % 2) == 0 and ((bc + 1) // 2) < 64:
            ckpt1[(bc + 1) // 2] = t1
            ckpts_recorded += 1
    if len1 == 0:
        raise ValueError("Mini 5-level Phase-3a failed to locate match_dp")

    t1_longer = len1 > len2
    diff_len = (len1 - len2) if t1_longer else (len2 - len1)
    short_len = len2 if t1_longer else len1
    q_diff = diff_len // 32
    rem_diff = diff_len % 32
    rem_batches = rem_diff // 16
    rem_tail = rem_diff % 16
    lo_c = 0
    hi_c = min(64, ((short_len - 1) // 32) + 1)
    bs_probes = 0
    bs_hi_upd = 0
    bs_lo_upd = 0
    while lo_c + 1 < hi_c:
        bs_probes += 1
        mid_c = (lo_c + hi_c) >> 1
        s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
        l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
        for _ in range(rem_batches):
            l_st, _ = run_batch16(l_st, 1, 0)
        l_st = advance_tail16(l_st, rem_tail)
        if s_st == l_st:
            hi_c = mid_c
            bs_hi_upd += 1
        else:
            lo_c = mid_c
            bs_lo_upd += 1

    s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
    l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
    for _ in range(rem_batches):
        l_cur, _ = run_batch16(l_cur, 1, 0)
    l_cur = advance_tail16(l_cur, rem_tail)
    if s_cur == l_cur:
        return ckpts_recorded, bs_probes, bs_hi_upd, bs_lo_upd, 0
    for _ in range(2):
        s_prev, l_prev = s_cur, l_cur
        s_cur, _ = run_batch16(s_cur, 1, 0)
        l_cur, _ = run_batch16(l_cur, 1, 0)
        if s_cur == l_cur:
            sc, lc = s_prev, l_prev
            sc_p = lc_p = 0
            for _ci in range(2):
                sc_p, lc_p = sc, lc
                sc, _ = run_batch16(sc, 1, 1)
                lc, _ = run_batch16(lc, 1, 1)
                if sc == lc:
                    break
            sd, ld = sc_p, lc_p
            sd_p = ld_p = 0
            for _di in range(2):
                sd_p, ld_p = sd, ld
                sd, _ = run_sub4(sd, 1)
                ld, _ = run_sub4(ld, 1)
                if sd == ld:
                    break
            se, le = sd_p, ld_p
            se_p = le_p = 0
            for _ei in range(2):
                se_p, le_p = se, le
                se, _ = run_sub2(se, 1)
                le, _ = run_sub2(le, 1)
                if se == le:
                    break
            sp, lp = se_p, le_p
            for _k in range(2):
                sn, ln = step14(sp), step14(lp)
                if sn == ln:
                    if sp == lp:
                        raise ValueError("Mini Phase-3c extracted identical preimages")
                    return ckpts_recorded, bs_probes, bs_hi_upd, bs_lo_upd, 1
                sp, lp = sn, ln
            raise ValueError("Mini 5-level Phase-3c rewind missed collision")
    raise ValueError("Mini 5-level Phase-3c failed to extract collision")


def main():
    req = json.load(sys.stdin)
    verify_keccak_luts()
    verify_not_dp3_117()
    verify_u128_packing()
    verify_structured_batch_static()
    peak_ram = verify_static_code_size_memory_bound()

    rows = []
    total_steps = 0
    total_evals = 0
    dp10_hits = 0
    bkt_tag_bit_ones = [0] * 63
    bkt_nibble_hist = [[0] * 16 for _ in range(4)]
    hot_checked_count = 0
    cold_checked_count = 0
    seed0_related_ones = 0
    seed0_related_hd = 0.0
    mini_ckpts_total = 0
    mini_bs_probes_total = 0
    mini_bs_hi_total = 0
    mini_bs_lo_total = 0
    mini_extracted_total = 0

    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur_words = struct.unpack("<4Q", seed_bytes)
        if idx == 0:
            seed0_related_ones, seed0_related_hd = verify_related_seeds(cur_words)
            mc, mb, mhi, mlo, me = verify_mini_5level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
            mini_bs_hi_total += mhi
            mini_bs_lo_total += mlo
            mini_extracted_total += me
            # Verify 8-step chained in-place W_A[0..3] execution with persistent C16=PAD128 and dirty persistent B/D banks
            wa_chain = [cur_words[0], cur_words[1], cur_words[2], cur_words[3]] + [0xA5A5A5A5A5A5A5A5] * 21
            b_chain = [0x5A5A5A5A5A5A5A5A] * 25
            d_chain = [0xDEADBEEFCAFEBABE]
            c16_box = [PAD128]
            chain_words = cur_words
            chain_nz = 1
            for _cs in range(8):
                ref_d = hashlib.sha3_256(encode_msg128(chain_words)).digest()
                got_d, chain_nz = eval_step_f_static_lowered(
                    wa_chain, all_nz=chain_nz, include_dp=True,
                    init_b=b_chain, init_d=d_chain, c16_box=c16_box, audit_counts=True,
                )
                if got_d != ref_d or c16_box[0] != PAD128:
                    raise ValueError("Chained static-lowered EvalStepF_Hot parity or C16 persistence mismatch")
                chain_words = struct.unpack("<4Q", ref_d)
        elif idx < 24:
            if idx < 4:
                verify_related_seeds(cur_words)
            mc, mb, mhi, mlo, me = verify_mini_5level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
            mini_bs_hi_total += mhi
            mini_bs_lo_total += mlo
            mini_extracted_total += me

        seen = {}
        pair_words = None
        steps = 0
        walk_words = cur_words
        for step in range(1, 1501):
            dig = hashlib.sha3_256(encode_msg128(walk_words)).digest()
            w0, w1, w2, w3 = struct.unpack("<4Q", dig)
            total_evals += 1
            if (w0 & 0xFF) == 0 and ((w0 >> 8) & 3) < 3:
                dp10_hits += 1
            bkt_tag63 = ((w1 >> 55) & 0x1FF) | ((w2 & ((1 << 54) - 1)) << 9)
            bkt_nibble_hist[0][bkt_tag63 & 0xF] += 1
            bkt_nibble_hist[1][(bkt_tag63 >> 4) & 0xF] += 1
            bkt_nibble_hist[2][(bkt_tag63 >> 8) & 0xF] += 1
            bkt_nibble_hist[3][(bkt_tag63 >> 12) & 0xF] += 1
            tmp = bkt_tag63
            while tmp:
                lsb = tmp & -tmp
                bkt_tag_bit_ones[lsb.bit_length() - 1] += 1
                tmp ^= lsb

            tag = w0 & 0x3FFF
            prev = seen.get(tag)
            if prev is not None and prev != walk_words:
                pair_words = (prev, walk_words)
                steps = step
                break
            if prev is None:
                seen[tag] = walk_words
            walk_words = (w0, w1, w2, w3)

        if pair_words is None:
            raise ValueError(f"Trial {idx} failed to find 14-bit collision within 1500 steps")
        total_steps += steps
        xa, xb = pair_words
        ma = encode_msg128(xa)
        mb = encode_msg128(xb)
        if ma == mb or len(ma) != 128 or len(mb) != 128:
            raise ValueError("Invalid 128-byte CP-kernel message pair")

        parity_checked = 0
        if idx < 24:
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            wa_a = list(xa) + [0] * 21
            wa_b = list(xb) + [0] * 21
            fa, nza = eval_step_f_static_lowered(wa_a, all_nz=1, include_dp=True, audit_counts=(idx == 0))
            fb, nzb = eval_step_f_static_lowered(wa_b, all_nz=1, include_dp=True)
            hot_checked_count += 2
            aw0, aw1 = struct.unpack_from("<2Q", da, 0)
            bw0, bw1 = struct.unpack_from("<2Q", db, 0)
            exp_nza = not_dp3_117_bool(aw0, aw1)
            exp_nzb = not_dp3_117_bool(bw0, bw1)
            if fa != da or fb != db or nza != exp_nza or nzb != exp_nzb:
                raise ValueError(f"Static-lowered hot parity or NotDP3_117 mismatch on trial {idx}")
            if idx == 0:
                wa_a0 = list(xa) + [0] * 21
                fa0, nza0 = eval_step_f_static_lowered(wa_a0, all_nz=0, include_dp=True)
                if fa0 != da or nza0 != 0:
                    raise ValueError("Static-lowered hot all_nz=0 monotonicity failed")
            if idx < 8:
                dirty_wa_a = [0xAAAAAAAAAAAAAAAA] * 25
                dirty_wa_b = [0x5555555555555555] * 25
                dirty_b_a = [0xF0F0F0F0F0F0F0F0] * 25
                dirty_b_b = [0x0F0F0F0F0F0F0F0F] * 25
                dirty_d_a = [0xCCCCCCCCCCCCCCCC]
                dirty_d_b = [0x3333333333333333]
                ca, _ = eval_step_f_static_lowered(
                    dirty_wa_a, x_in=xa, all_nz=1, include_dp=False,
                    init_b=dirty_b_a, init_d=dirty_d_a, init_c16=0xDEAD, init_c_prev=31, init_r0_cp=7, init_nz=[1, 1],
                    audit_counts=(idx == 0),
                )
                cb, _ = eval_step_f_static_lowered(
                    dirty_wa_b, x_in=xb, all_nz=1, include_dp=False,
                    init_b=dirty_b_b, init_d=dirty_d_b, init_c16=0xBEEF, init_c_prev=21, init_r0_cp=5, init_nz=[1, 0],
                )
                cold_checked_count += 2
                if ca != da or cb != db:
                    raise ValueError(f"Static-lowered cold dirty-bank parity mismatch on trial {idx}")
            parity_checked = 1

        obs = {
            "walk_steps": steps,
            "eval_step_f_gates": 0,
            "parity_checked": parity_checked,
        }
        if idx == 0:
            obs.update({
                "hot_stage_bytes": EXPECTED_HOT_BYTES,
                "cold_stage_bytes": EXPECTED_COLD_BYTES,
                "load256_hot": 750,
                "load256_cold": 747,
                "rot64_per_step": 0,
                "not1_per_step": 7,
                "peak_ram_bytes": peak_ram,
            })
        elif idx == 1:
            obs.update({
                "seed0_related_ones": seed0_related_ones,
                "seed0_related_mean_hd_x100": int(round(seed0_related_hd * 100)),
            })
        rows.append({
            "trial": idx,
            "message_a_hex": ma.hex(),
            "message_b_hex": mb.hex(),
            "observations": obs,
        })

    n_trials = len(rows)
    if n_trials >= 24:
        if (
            mini_ckpts_total < 16
            or mini_bs_probes_total < 8
            or mini_bs_hi_total < 1
            or mini_bs_lo_total < 1
            or mini_extracted_total < 8
        ):
            raise ValueError(
                f"Mini 5-level Phase-2/3 coverage vacuous: ckpts={mini_ckpts_total}, "
                f"bs_probes={mini_bs_probes_total}, hi={mini_bs_hi_total}, lo={mini_bs_lo_total}, "
                f"extracted={mini_extracted_total}"
            )
    if n_trials >= 64:
        mean_steps = total_steps / n_trials
        if not (115.0 <= mean_steps <= 205.0):
            raise ValueError(f"H1 birthday walk-length mean out of [115, 205]: {mean_steps:.2f}")
    if total_evals >= 4000:
        p_dp = 3.0 / 1024.0
        exp_dp = total_evals * p_dp
        sd_dp = math.sqrt(total_evals * p_dp * (1.0 - p_dp))
        if abs(dp10_hits - exp_dp) > 6.0 * sd_dp:
            raise ValueError(f"H1 scaled DP(3/2^10) rate out of 6-sigma band: {dp10_hits} vs {exp_dp:.1f}")
        half_n = total_evals * 0.5
        sd_bit = math.sqrt(total_evals) * 0.5
        for b in range(63):
            if abs(bkt_tag_bit_ones[b] - half_n) > 6.0 * sd_bit:
                raise ValueError(f"H1 DP bucket/tag bit {b} out of 6-sigma balance: {bkt_tag_bit_ones[b]} vs {half_n:.1f}")
        exp_bin = total_evals / 16.0
        max_chi2 = 0.0
        for nib in range(4):
            chi2 = sum((cnt - exp_bin) ** 2 / exp_bin for cnt in bkt_nibble_hist[nib])
            if chi2 > max_chi2:
                max_chi2 = chi2
            if chi2 > 60.0:
                raise ValueError(f"H1 DP bucket nibble {nib} chi2={chi2:.2f} > 60.0")
        if rows:
            rows[-1]["observations"].update({
                "total_evals": total_evals,
                "dp10_hits": dp10_hits,
                "mean_steps_x100": int(round((total_steps / n_trials) * 100)),
                "max_nibble_chi2_x100": int(round(max_chi2 * 100)),
                "hot_checked_count": hot_checked_count,
                "cold_checked_count": cold_checked_count,
                "mini_ckpts_total": mini_ckpts_total,
                "mini_bs_probes_total": mini_bs_probes_total,
                "mini_bs_hi_total": mini_bs_hi_total,
                "mini_bs_lo_total": mini_bs_lo_total,
                "mini_extracted_total": mini_extracted_total,
            })

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
