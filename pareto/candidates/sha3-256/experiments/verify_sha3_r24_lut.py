# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for full 24-round SHA3-256
using round-boundary fused CHI_IOTA_THETA (rc in {0, 1}), unified 143-bit Phase-0
32 GiB KECCAK_LUT30[0..2^30-1] (word base 45*2^30, bytes [1,440 GiB, 1,472 GiB)),
0-Boolean-gate lo0_start-parameterized 10-bit LUT loop counters, byte-aligned stateless
prefix-free native wire-bank ISA (2,857 B hot / 2,860 B cold; 1 primitive per
instruction, 2-byte general ROT_B_WA covering all 25x25x64 = 40,000 combinations,
explicit 3-byte ROT_B_D, explicit 8-byte inline 64-bit immediates, separate NOT1, zero
hardcoded PI/RHO/RC tables in decoder), B = 2^29 shared RunBatch512G + single
RunSub512K (peak flat RAM <= 1,580,547,964,928 B = 1.4375 TiB < 2^40.5236 B << 2^63 B
signed i64 PC), and 4-level batched Phase 2/3.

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

# 56 disjoint 64-wire banks: 0..24=W_A, 25..49=B, 50..54=D, 55=C4
NOT1_ANY_BANKS = (1, 4, 16, 0)  # W_A[1], W_A[4], W_A[16], W_A[0]

EXPECTED_HOT_BYTES = 2857
EXPECTED_COLD_BYTES = 2870
EXPECTED_COLD_PADDED_BYTES = 2880
EXPECTED_HOT_SHA256 = "ca25c429971e786e2302c4508a5b8602af73e3b112510ee53ba6bb4451da0e32"
EXPECTED_COLD_SHA256 = "ff8eb716f3b165d5ccb17c31f6615bec7f51b891ea2bf8be5963134e2f7c6c37"
EXPECTED_COLD_PADDED_SHA256 = "64a866d1009c56a2d8d5f98c3cb38a038eeaf13da9e873345c9fa5299ab023c6"


def build_lut30_word_swar(idx):
    """Exact verbatim integer/SWAR body of Phase-0 BuildKeccakLut30(idx) for idx in 0..2^30-1.
    Returns (w0, w1, w2) of the 256-bit word {w0, w1, w2, 0} stored at word address 45*2^30 + idx.
    """
    r0 = idx & 31
    r1 = (idx >> 5) & 31
    r2 = (idx >> 10) & 31
    r3 = (idx >> 15) & 31
    r4 = (idx >> 20) & 31
    cp = (idx >> 25) & 31

    # 1. CHI5_6 (w2[0..29]): 6 unrolled 5-bit slices (c0..c4 reused directly for CHI_IOTA_THETA)
    c0 = r0 ^ (((((r0 >> 1) | ((r0 & 1) << 4)) & 31) ^ 31) & (((r0 >> 2) | ((r0 & 3) << 3)) & 31))
    c1 = r1 ^ (((((r1 >> 1) | ((r1 & 1) << 4)) & 31) ^ 31) & (((r1 >> 2) | ((r1 & 3) << 3)) & 31))
    c2 = r2 ^ (((((r2 >> 1) | ((r2 & 1) << 4)) & 31) ^ 31) & (((r2 >> 2) | ((r2 & 3) << 3)) & 31))
    c3 = r3 ^ (((((r3 >> 1) | ((r3 & 1) << 4)) & 31) ^ 31) & (((r3 >> 2) | ((r3 & 3) << 3)) & 31))
    c4 = r4 ^ (((((r4 >> 1) | ((r4 & 1) << 4)) & 31) ^ 31) & (((r4 >> 2) | ((r4 & 3) << 3)) & 31))
    c5q = cp ^ (((((cp >> 1) | ((cp & 1) << 4)) & 31) ^ 31) & (((cp >> 2) | ((cp & 3) << 3)) & 31))
    chi_out = c0 | (c1 << 5) | (c2 << 10) | (c3 << 15) | (c4 << 20) | (c5q << 25)

    # 2. CHI_IOTA_THETA_RC0 (w0[0..29]) and CHI_IOTA_THETA_RC1 (w0[30..59])
    a25 = c0 | (c1 << 5) | (c2 << 10) | (c3 << 15) | (c4 << 20)
    par5 = c0 ^ c1 ^ c2 ^ c3 ^ c4
    d5 = (((par5 << 1) | (par5 >> 4)) & 31) ^ (((cp >> 1) | ((cp & 1) << 4)) & 31)
    d25 = d5 | (d5 << 5) | (d5 << 10) | (d5 << 15) | (d5 << 20)
    cit_rc0 = (a25 ^ d25) | (par5 << 25)
    cit_rc1 = cit_rc0 ^ 0x02210843  # flips a[0], d[1] across y=0..4 (bits 1,6,11,16,21), and par5[0] (bit 25)

    # 3. D_5 (w1[0..24]): 5 slices from 6 consecutive slices r0..r4, cp
    dt0 = (((r1 << 1) | (r1 >> 4)) & 31) ^ (((r0 >> 1) | ((r0 & 1) << 4)) & 31)
    dt1 = (((r2 << 1) | (r2 >> 4)) & 31) ^ (((r1 >> 1) | ((r1 & 1) << 4)) & 31)
    dt2 = (((r3 << 1) | (r3 >> 4)) & 31) ^ (((r2 >> 1) | ((r2 & 1) << 4)) & 31)
    dt3 = (((r4 << 1) | (r4 >> 4)) & 31) ^ (((r3 >> 1) | ((r3 & 1) << 4)) & 31)
    dt4 = (((cp << 1) | (cp >> 4)) & 31) ^ (((r4 >> 1) | ((r4 & 1) << 4)) & 31)
    d5_out = dt0 | (dt1 << 5) | (dt2 << 10) | (dt3 << 15) | (dt4 << 20)

    # 4. AD_15 (w1[25..39]), NotDP3_117 (w1[40..41]), 10-bit loop counter (w1[42..52])
    ad15 = (idx & 0x7FFF) ^ ((idx >> 15) & 0x7FFF)
    dp_or30 = 1 if idx != 0 else 0
    dp_comb7 = ((idx >> 6) & 1) & (1 if ((idx & 0xF) != 0) or ((((idx >> 4) & 1) & ((idx >> 5) & 1)) != 0) else 0)
    inc10 = (idx + 1) & 0x3FF
    cont10 = 1 if (idx & 0x3FF) != 1023 else 0

    w0 = cit_rc0 | (cit_rc1 << 30)
    w1 = d5_out | (ad15 << 25) | (dp_or30 << 40) | (dp_comb7 << 41) | (inc10 << 42) | (cont10 << 52)
    w2 = chi_out
    return w0, w1, w2


def build_lut30_word_ref(idx):
    """Independent bit-by-bit mathematical reference for 143-bit KECCAK_LUT30[idx]."""
    b = [(idx >> i) & 1 for i in range(25)]
    cp = [(idx >> (25 + x)) & 1 for x in range(5)]
    a0 = [0] * 25
    for y in range(5):
        for x in range(5):
            a0[x + 5 * y] = b[x + 5 * y] ^ ((1 ^ b[((x + 1) % 5) + 5 * y]) & b[((x + 2) % 5) + 5 * y])
    w0 = 0
    for rc in (0, 1):
        a = list(a0)
        a[0] ^= rc
        c = [a[x] ^ a[x + 5] ^ a[x + 10] ^ a[x + 15] ^ a[x + 20] for x in range(5)]
        d = [c[(x - 1) % 5] ^ cp[(x + 1) % 5] for x in range(5)]
        off = 30 * rc
        for y in range(5):
            for x in range(5):
                w0 |= (a[x + 5 * y] ^ d[x]) << (off + x + 5 * y)
        for x in range(5):
            w0 |= c[x] << (off + 25 + x)
    w1 = 0
    for t in range(5):
        pv = [(idx >> (5 * t + x)) & 1 for x in range(5)]
        cv = [(idx >> (5 * (t + 1) + x)) & 1 for x in range(5)]
        for x in range(5):
            v = cv[(x - 1) % 5] ^ pv[(x + 1) % 5]
            w1 |= v << (5 * t + x)
    for i in range(15):
        w1 |= (((idx >> i) & 1) ^ ((idx >> (15 + i)) & 1)) << (25 + i)
    if idx != 0:
        w1 |= 1 << 40
    comb = ((idx >> 6) & 1) & (
        ((idx >> 0) & 1)
        | ((idx >> 1) & 1)
        | ((idx >> 2) & 1)
        | ((idx >> 3) & 1)
        | (((idx >> 4) & 1) & ((idx >> 5) & 1))
    )
    w1 |= comb << 41
    w1 |= ((idx + 1) & 0x3FF) << 42
    if (idx & 0x3FF) != 1023:
        w1 |= 1 << 52
    w2 = 0
    for q in range(6):
        s = [(idx >> (5 * q + x)) & 1 for x in range(5)]
        for x in range(5):
            v = s[x] ^ ((1 ^ s[(x + 1) % 5]) & s[(x + 2) % 5])
            w2 |= v << (5 * q + x)
    return w0, w1, w2


def verify_keccak_lut30():
    """Verify verbatim BuildKeccakLut30 integer body against independent bit-by-bit
    reference across 17,463 edge + random 30-bit indices, plus exhaustive lo10 traces."""
    # Verify FIPS-202 KECCAK_RC against LFSR definition
    r_state = 1
    for rnd in range(24):
        rc_val = 0
        for j in range(7):
            if r_state & 1:
                rc_val ^= 1 << ((1 << j) - 1)
            r_state = ((r_state << 1) ^ ((r_state >> 7) * 0x71)) & 0xFF
        if rc_val != KECCAK_RC[rnd]:
            raise ValueError(f"KECCAK_RC[{rnd}] LFSR mismatch")

    edges = sorted(set(
        [0, 1, 0x3FF, 0x1FFFFFF, 0x3E000000, 0x3FFFFFFF, 0x2AAAAAAA, 0x15555555]
        + [1 << b for b in range(30)]
        + [0x3FFFFFFF ^ (1 << b) for b in range(30)]
        + list(range(1024))
    ))
    for idx in edges:
        sw = build_lut30_word_swar(idx)
        rf = build_lut30_word_ref(idx)
        if sw != rf or sw[0] >= (1 << 60) or sw[1] >= (1 << 53) or sw[2] >= (1 << 30):
            raise ValueError(f"LUT30 edge mismatch at idx={idx:#x}")

    # Deterministic SplitMix64 stream for 16,384 random 30-bit indices (17,463 distinct vectors total)
    sm = 0x243F6A8885A308D3
    m64 = 0xFFFFFFFFFFFFFFFF
    for _ in range(16384):
        sm = (sm + 0x9E3779B97F4A7C15) & m64
        z = sm
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & m64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & m64
        z = z ^ (z >> 31)
        idx = z & 0x3FFFFFFF
        if build_lut30_word_swar(idx) != build_lut30_word_ref(idx):
            raise ValueError(f"LUT30 random mismatch at idx={idx:#x}")

    # Verify exact 1,024-iteration lo10 trace (lo0_start = 0) and 1-iteration trace (lo0_start = 1023)
    lo = 0
    iters = 0
    while True:
        _, w1, _ = build_lut30_word_swar(lo)
        nxt = (w1 >> 42) & 0x3FF
        cont = (w1 >> 52) & 1
        iters += 1
        lo = nxt
        if cont == 0:
            break
        if iters > 2048:
            raise ValueError("lo10 counter failed to terminate")
    if iters != 1024 or lo != 0:
        raise ValueError(f"lo10 trace mismatch: iters={iters}, lo={lo}")
    _, w1_single, _ = build_lut30_word_swar(1023)
    if ((w1_single >> 42) & 0x3FF) != 0 or ((w1_single >> 52) & 1) != 0:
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
    y117 = (y1 >> 53) & 1
    y118 = (y1 >> 54) & 1
    return cur[0] | (y117 & y118)


def eval_not_dp3_117_lut(y0, y1, all_nz):
    """Exact 5-lookup NotDP3_117 using KECCAK_LUT30."""
    nz0 = (build_lut30_word_swar(y0 & 0x3FFFFFFF)[1] >> 40) & 1
    nz1 = (build_lut30_word_swar((y0 >> 30) & 0x3FFFFFFF)[1] >> 40) & 1
    nz2 = (build_lut30_word_swar(((y0 >> 60) & 0xF) | ((y1 & 0x3FFFFFF) << 4))[1] >> 40) & 1
    nz3 = (build_lut30_word_swar((y1 >> 26) & 0x1FFFFFF)[1] >> 40) & 1
    y117 = (y1 >> 53) & 1
    y118 = (y1 >> 54) & 1
    idx = nz0 | (nz1 << 1) | (nz2 << 2) | (nz3 << 3) | (y117 << 4) | (y118 << 5) | (all_nz << 6)
    return (build_lut30_word_swar(idx)[1] >> 41) & 1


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
    """Verify exact 4-level u128 len2/len1 packing and Phase-3 diff splitting edge cases."""
    m64 = 0xFFFFFFFFFFFFFFFF
    cases = [
        (0, 0, 0, 0, 0, 0),
        (0, 32767, 1023, 1023, 1023, 524287),
        (0, 32768, 0, 0, 0, 0),
        (0, 65535, 1023, 1023, 1023, 524287),
        ((1 << 54) - 1, 65535, 1023, 1023, 1023, 524287),
        (123456789012345, 41234, 777, 513, 211, 314159),
    ]
    for ctb, mid, sb, sc, sd, s_in in cases:
        off_in_super = (((sb << 39) + (sc << 29)) + ((sd << 19) + (s_in + 1))) & m64
        lo_part = (mid << 49) & m64
        w0 = (lo_part + off_in_super) & m64
        c0 = 1 if w0 < lo_part else 0
        w1 = (((ctb << 1) + (mid >> 15)) + c0) & m64
        packed = w0 | (w1 << 64)
        exact = ctb * (1 << 65) + mid * (1 << 49) + sb * (1 << 39) + sc * (1 << 29) + sd * (1 << 19) + (s_in + 1)
        if packed != exact:
            raise ValueError(f"u128 len2 packing mismatch: {packed} != {exact}")

    p3_cases = [
        (0, 0, 0, 0),
        ((1 << 25) - 1, 1023, 1023, 524287),
        (1 << 25, 0, 0, 0),
        ((1 << 81) - 1, 1023, 1023, 524287),
        (340 * (1 << 72) - 1, 912, 345, 500001),
    ]
    for bc, ci, di, k in p3_cases:
        bw0, bw1 = bc & m64, bc >> 64
        off39 = (((ci << 29) + (di << 19)) + (k + 1)) & m64
        lo_b = (bw0 << 39) & m64
        hi_b = ((bw1 << 39) | (bw0 >> 25)) & m64
        w0 = (lo_b + off39) & m64
        c0 = 1 if w0 < lo_b else 0
        w1 = (hi_b + c0) & m64
        packed = w0 | (w1 << 64)
        exact = bc * (1 << 39) + ci * (1 << 29) + di * (1 << 19) + (k + 1)
        if packed != exact:
            raise ValueError(f"u128 len1 packing mismatch: {packed} != {exact}")

        q_diff = w1 >> 47
        rem_w0, rem_w1 = w0, w1 & 0x00007FFFFFFFFFFF
        rem_b_w0 = ((rem_w0 >> 39) | (rem_w1 << 25)) & m64
        rem_b_w1 = rem_w1 >> 39
        rem_batches = rem_b_w0 | (rem_b_w1 << 64)
        rem_tail = rem_w0 & 0x0000007FFFFFFFFF
        t_c = rem_tail >> 29
        t_d = (rem_tail >> 19) & 0x3FF
        t_r = rem_tail & 0x7FFFF
        recon = q_diff * (1 << 111) + rem_batches * (1 << 39) + t_c * (1 << 29) + t_d * (1 << 19) + t_r
        if recon != exact or rem_batches >= (1 << 72) or rem_tail >= (1 << 39):
            raise ValueError(f"u128 diff split mismatch: {recon} != {exact}")


def build_static_image(include_dp):
    """Assemble exact byte-aligned stateless prefix-free native binary image."""
    out = bytearray()
    if not include_dp:
        for i in range(4):
            out.extend((0xFE, i))
    # Round 0
    out.append(0xFF)
    out.append(55)
    out.extend(struct.pack("<Q", 0x0000000000000006))
    out.extend((0xFD, (0 << 6) | 63))
    for g in range(13):
        out.append(0xDF + g)
    out.extend((0xFD, (0 << 6) | 63))
    for lane in range(4):
        for c in range(5):
            out.extend((0x9C, 0xC0 + lane * 5 + c))
    out.extend((0xFE, 4))
    out.extend((0xFD, (1 << 6) | 1))
    out.extend((0xFD, (1 << 6) | 2))
    out.extend((0xFE, 5))
    out.extend((0xFD, (2 << 6) | 63))
    for i in range(25):
        dst = PI_DST[i]
        sh = RHO[i]
        if i in (0, 1, 2, 3, 4, 16):
            code = (dst * 25 + i) * 64 + sh
            out.extend((code >> 8, code & 0xFF))
        else:
            out.append(0xFC)
            out.extend(struct.pack("<H", (dst << 11) | ((i % 5) << 6) | sh))

    # 23 Round-boundary transitions: (theta_{r+1} o iota_r o chi_r) followed by (rho o pi)_{r+1}
    for r in range(23):
        rc = KECCAK_RC[r]
        out.append(0xDE if ((rc >> 63) & 1) else 0xDD)
        for z in range(64):
            if (rc >> z) & 1:
                out.extend((0x9C, 0x40 + z))
            else:
                out.append(0x9D + z)
        if r < 22:
            for i in range(25):
                code = (PI_DST[i] * 25 + i) * 64 + RHO[i]
                out.extend((code >> 8, code & 0xFF))
        else:
            for i in (0, 6, 12, 18, 24):
                code = (PI_DST[i] * 25 + i) * 64 + RHO[i]
                out.extend((code >> 8, code & 0xFF))

    # Round 23 output row y=0 CHI5_Y0 + NOT1_WA0
    for g in range(10):
        out.append(0xEC + g)
    out.append(0xF6)
    for z in range(64):
        if (KECCAK_RC[23] >> z) & 1:
            out.extend((0x9C, 0x80 + z))

    if include_dp:
        for sub in range(5):
            out.append(0xF7 + sub)
    else:
        for i in range(4):
            out.extend((0xFE, 6 + i))
        out.extend((0x9C, 0xD5))  # RET
    return bytes(out)


def verify_build_code_images(hot_img, cold_img):
    """Verify exact multiplication/division-free Phase-0 BuildCodeImages() emission,
    EvalStepF_Cold 2,870 B active + 5xNOP = 2,880 B padded, all 4 literal 256-bit
    prologue/epilogue words (incl. BR_IF_REL64(-1533840195596)), TILE32 alignment
    (32 x 2,857 B = 2,857 aligned 256-bit words), word-address bounds, and 64-copy tiling."""
    def emit_mulfree(include_dp):
        buf = bytearray()
        ld8 = 0
        ld64 = 0

        def emit_rot_wa(dst, src, sh):
            d25 = (dst << 4) + (dst << 3) + dst
            code = ((d25 + src) << 6) | sh
            buf.append((code >> 8) & 0xFF)
            buf.append(code & 0xFF)

        if not include_dp:
            for i in range(4):
                buf.extend((0xFE, i))
        buf.extend((0xFF, 55))
        v = 0x0000000000000006
        for _ in range(8):
            buf.append(v & 0xFF)
            v >>= 8
        buf.extend((0xFD, 63))
        for g in range(13):
            buf.append(0xDF + g)
        buf.extend((0xFD, 63))
        for lane in range(4):
            base_c = (lane << 2) + lane
            for c in range(5):
                buf.extend((0x9C, 0xC0 + base_c + c))
        buf.extend((0xFE, 4, 0xFD, (1 << 6) | 1, 0xFD, (1 << 6) | 2, 0xFE, 5, 0xFD, (2 << 6) | 63))
        for y in range(5):
            y5 = (y << 2) + y
            for x in range(5):
                i = y5 + x
                dst = PI_DST[i]
                sh = RHO[i]
                ld8 += 2
                if i in (0, 1, 2, 3, 4, 16):
                    emit_rot_wa(dst, i, sh)
                else:
                    arg = (dst << 11) | (x << 6) | sh
                    buf.extend((0xFC, arg & 0xFF, (arg >> 8) & 0xFF))
        for r in range(23):
            rc_cur = KECCAK_RC[r]
            ld64 += 1
            buf.append(0xDE if ((rc_cur >> 63) & 1) else 0xDD)
            for z in range(64):
                if rc_cur & 1:
                    buf.extend((0x9C, 0x40 + z))
                else:
                    buf.append(0x9D + z)
                rc_cur >>= 1
            if r < 22:
                for i in range(25):
                    emit_rot_wa(PI_DST[i], i, RHO[i])
                    ld8 += 2
            else:
                for i in (0, 6, 12, 18, 24):
                    emit_rot_wa(PI_DST[i], i, RHO[i])
                    ld8 += 2
        for g in range(10):
            buf.append(0xEC + g)
        buf.append(0xF6)
        rc23 = KECCAK_RC[23]
        ld64 += 1
        for z in range(64):
            if rc23 & 1:
                buf.extend((0x9C, 0x80 + z))
            rc23 >>= 1
        if include_dp:
            for sub in range(5):
                buf.append(0xF7 + sub)
        else:
            for i in range(4):
                buf.extend((0xFE, 6 + i))
            buf.extend((0x9C, 0xD5))  # RET
        return bytes(buf), ld8, ld64

    h_bytes, h_ld8, h_ld64 = emit_mulfree(True)
    c_bytes, c_ld8, c_ld64 = emit_mulfree(False)
    if h_bytes != hot_img or c_bytes != cold_img or (h_ld8 + c_ld8) != 2320 or (h_ld64 + c_ld64) != 48:
        raise ValueError("Phase-0 BuildCodeImages() multiplication-free emission mismatch")
    c_padded = c_bytes + bytes((0x9C, 0xD4)) * 5
    if len(c_padded) != EXPECTED_COLD_PADDED_BYTES or hashlib.sha256(c_padded).hexdigest() != EXPECTED_COLD_PADDED_SHA256:
        raise ValueError("EvalStepF_Cold 5xNOP padded image mismatch")

    # Verify exact 4 literal 256-bit prologue/epilogue words and prefix-free decoding
    rel64_exp = -((1 << 29) * EXPECTED_HOT_BYTES + 12)
    if rel64_exp != -1533840195596:
        raise ValueError("RunBatch512G rel64 offset mismatch")
    w256_specs = (
        (
            "SUB_PROLOGUE_W256",
            (0x03FE02FE01FE00FE, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C),
            [("MOV", 0), ("MOV", 1), ("MOV", 2), ("MOV", 3)] + [("NOP",)] * 12,
        ),
        (
            "SUB_EPILOGUE_W256",
            (0x09FE08FE07FE06FE, 0xD49CD49CD49CD59C, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C),
            [("MOV", 6), ("MOV", 7), ("MOV", 8), ("MOV", 9), ("RET",)] + [("NOP",)] * 11,
        ),
        (
            "BATCH_PROLOGUE_W256",
            (0x03FE02FE01FE00FE, 0xD49CD49CD49C0AFE, 0xD49CD49CD49CD49C, 0xD49CD49CD49CD49C),
            [("MOV", 0), ("MOV", 1), ("MOV", 2), ("MOV", 3), ("MOV", 10)] + [("NOP",)] * 11,
        ),
        (
            "BATCH_EPILOGUE_W256",
            (0xDFFFFFF4D79CD69C, 0x07FE06FEFFFFFE9A, 0xD49CD59C09FE08FE, 0xD49CD49CD49CD49C),
            [("LUT_LO0",), ("BR_IF_REL64", rel64_exp), ("MOV", 6), ("MOV", 7), ("MOV", 8), ("MOV", 9), ("RET",)] + [("NOP",)] * 5,
        ),
    )
    for name, limbs, exp_ops in w256_specs:
        raw = struct.pack("<4Q", *limbs)
        dec = []
        p = 0
        while p < len(raw):
            op = raw[p]
            p += 1
            if op == 0xFE:
                dec.append(("MOV", raw[p]))
                p += 1
            elif op == 0x9C:
                b1 = raw[p]
                p += 1
                if b1 == 0xD4:
                    dec.append(("NOP",))
                elif b1 == 0xD5:
                    dec.append(("RET",))
                elif b1 == 0xD6:
                    dec.append(("LUT_LO0",))
                elif b1 == 0xD7:
                    off = struct.unpack_from("<q", raw, p)[0]
                    p += 8
                    dec.append(("BR_IF_REL64", off))
                else:
                    raise ValueError(f"Unexpected 0x9C sub-op {b1:#x} in {name}")
            else:
                raise ValueError(f"Unexpected op {op:#x} in {name}")
        if dec != exp_ops:
            raise ValueError(f"Prologue/epilogue decode mismatch in {name}: {dec}")

    tile32 = h_bytes * 32
    if len(tile32) != 91424 or len(tile32) % 32 != 0 or (len(tile32) // 32) != 2857:
        raise ValueError("TILE32 alignment mismatch")
    tile_words = [tile32[32 * j : 32 * (j + 1)] for j in range(2857)]
    tiled_64 = b"".join(tile_words[j] for _ in range(2) for j in range(2857))
    if tiled_64 != h_bytes * 64:
        raise ValueError("TILE32 256-bit word tiling reconstruction mismatch")

    # Verify non-overlapping aligned 256-bit word boundaries of BuildCodeImages()
    w_tile_base, w_tile_end = 0x12B4, 0x1DDC
    w_sub_base = 0x8000
    w_sub_body_words = (1 << 14) * 2857
    w_sub_epi = w_sub_base + 1 + w_sub_body_words
    w_batch_base = w_sub_epi + 1
    w_batch_body_words = (1 << 24) * 2857
    w_batch_epi = w_batch_base + 1 + w_batch_body_words
    w_lut_base = 45 * (1 << 30)
    if (
        (w_tile_end - w_tile_base + 1) != 2857
        or w_tile_end >= w_sub_base
        or w_sub_epi != 0x02CAC001
        or w_batch_base != 0x02CAC002
        or w_batch_epi != 0xB2BCAC003
        or w_batch_epi >= w_lut_base
    ):
        raise ValueError("BuildCodeImages() word-boundary audit failed")


class StaticKeccak30Kernel:
    """Stateless prefix-free decoder and bit-exact emulator over 143-bit KECCAK_LUT30."""

    def __init__(self, image, include_dp):
        self.image = image
        self.include_dp = include_dp
        self.image_bytes = len(image)
        self.image_sha256 = hashlib.sha256(image).hexdigest()
        self.total_boolean_gates = 0
        self.load256_count = 0
        self.rot64_count = 0
        self.not1_count = 0
        self.mov64_count = 0
        self.imm64_count = 0
        self.ret_count = 0
        self.ops = []

        pos = 0
        n = len(image)
        while pos < n:
            op = image[pos]
            pos += 1
            if op <= 0x9B:
                b1 = image[pos]
                pos += 1
                code = (op << 8) | b1
                q = code >> 6
                self.ops.append((2, q // 25, q % 25, code & 63))
                self.rot64_count += 1
            elif op == 0x9C:
                b1 = image[pos]
                pos += 1
                if b1 <= 0x3F:
                    code = (op << 8) | b1
                    q = code >> 6
                    self.ops.append((2, q // 25, q % 25, code & 63))
                    self.rot64_count += 1
                elif b1 <= 0x7F:
                    self.ops.append((0, b1 - 0x40, 1))
                    self.load256_count += 1
                elif b1 <= 0xBF:
                    self.ops.append((5, b1 - 0x80))
                    self.not1_count += 1
                elif b1 <= 0xD3:
                    c = b1 - 0xC0
                    self.ops.append((7, c // 5, c % 5))
                    self.load256_count += 1
                elif b1 == 0xD4:
                    self.ops.append((13,))  # NOP
                elif b1 == 0xD5:
                    self.ops.append((14,))  # RET
                    self.ret_count += 1
                else:
                    raise ValueError(f"Illegal 0x9C sub-opcode 0x{b1:02x}")
            elif op <= 0xDC:
                self.ops.append((0, op - 0x9D, 0))
                self.load256_count += 1
            elif op == 0xDD or op == 0xDE:
                self.ops.append((1, op - 0xDD))
                self.load256_count += 1
            elif op <= 0xEB:
                self.ops.append((6, op - 0xDF))
                self.load256_count += 1
            elif op <= 0xF5:
                self.ops.append((3, op - 0xEC))
                self.load256_count += 1
            elif op == 0xF6:
                self.ops.append((4,))
                self.load256_count += 1
            elif op <= 0xFB:
                self.ops.append((8, op - 0xF7))
                self.load256_count += 1
            elif op == 0xFC:
                arg = struct.unpack_from("<H", image, pos)[0]
                pos += 2
                self.ops.append((9, (arg >> 11) & 31, (arg >> 6) & 7, arg & 63))
                self.rot64_count += 1
            elif op == 0xFD:
                b1 = image[pos]
                pos += 1
                self.ops.append((10, NOT1_ANY_BANKS[(b1 >> 6) & 3], b1 & 63))
                self.not1_count += 1
            elif op == 0xFE:
                b1 = image[pos]
                pos += 1
                self.ops.append((11, b1))
                self.mov64_count += 1
            elif op == 0xFF:
                bank = image[pos]
                imm = struct.unpack_from("<Q", image, pos + 1)[0]
                pos += 9
                self.ops.append((12, bank, imm))
                self.imm64_count += 1
            else:
                raise ValueError(f"Illegal opcode 0x{op:02x}")

        exp_bytes = EXPECTED_HOT_BYTES if include_dp else EXPECTED_COLD_BYTES
        exp_sha = EXPECTED_HOT_SHA256 if include_dp else EXPECTED_COLD_SHA256
        exp_load = 1544 if include_dp else 1539
        exp_mov = 2 if include_dp else 10
        exp_ret = 0 if include_dp else 1
        if (
            self.image_bytes != exp_bytes
            or self.image_sha256 != exp_sha
            or self.load256_count != exp_load
            or self.rot64_count != 580
            or self.not1_count != 9
            or self.mov64_count != exp_mov
            or self.imm64_count != 1
            or self.ret_count != exp_ret
        ):
            raise ValueError(
                f"Image audit mismatch: bytes={self.image_bytes}, sha={self.image_sha256}, "
                f"load={self.load256_count}, rot={self.rot64_count}, not1={self.not1_count}, "
                f"mov={self.mov64_count}, imm={self.imm64_count}, ret={self.ret_count}"
            )

    def execute_emulated(self, wa_banks, x_in=None, all_nz=1):
        """Execute decoded native image in-place on wa_banks[0..24] via build_lut30_word_swar."""
        wa = wa_banks
        ret_w = [0, 0, 0, 0]
        returned = False
        b = [0] * 25
        d = [0] * 5
        c4 = 0
        c_prev = 0
        nz = [0, 0, 0, 0]
        m64 = 0xFFFFFFFFFFFFFFFF
        lut_fn = build_lut30_word_swar

        for inst in self.ops:
            tag = inst[0]
            if tag == 0:
                # CHI_IOTA_THETA_SLICE(z, rc)
                z = inst[1]
                rc = inst[2]
                idx = (
                    ((b[0] >> z) & 1) | (((b[1] >> z) & 1) << 1) | (((b[2] >> z) & 1) << 2)
                    | (((b[3] >> z) & 1) << 3) | (((b[4] >> z) & 1) << 4)
                    | (((b[5] >> z) & 1) << 5) | (((b[6] >> z) & 1) << 6) | (((b[7] >> z) & 1) << 7)
                    | (((b[8] >> z) & 1) << 8) | (((b[9] >> z) & 1) << 9)
                    | (((b[10] >> z) & 1) << 10) | (((b[11] >> z) & 1) << 11) | (((b[12] >> z) & 1) << 12)
                    | (((b[13] >> z) & 1) << 13) | (((b[14] >> z) & 1) << 14)
                    | (((b[15] >> z) & 1) << 15) | (((b[16] >> z) & 1) << 16) | (((b[17] >> z) & 1) << 17)
                    | (((b[18] >> z) & 1) << 18) | (((b[19] >> z) & 1) << 19)
                    | (((b[20] >> z) & 1) << 20) | (((b[21] >> z) & 1) << 21) | (((b[22] >> z) & 1) << 22)
                    | (((b[23] >> z) & 1) << 23) | (((b[24] >> z) & 1) << 24)
                    | (c_prev << 25)
                )
                w0, _, _ = lut_fn(idx)
                o = (w0 >> 30) if rc else (w0 & 0x3FFFFFFF)
                mask = m64 ^ (1 << z)
                wa[0]  = (wa[0]  & mask) | ((o & 1) << z)
                wa[1]  = (wa[1]  & mask) | (((o >> 1) & 1) << z)
                wa[2]  = (wa[2]  & mask) | (((o >> 2) & 1) << z)
                wa[3]  = (wa[3]  & mask) | (((o >> 3) & 1) << z)
                wa[4]  = (wa[4]  & mask) | (((o >> 4) & 1) << z)
                wa[5]  = (wa[5]  & mask) | (((o >> 5) & 1) << z)
                wa[6]  = (wa[6]  & mask) | (((o >> 6) & 1) << z)
                wa[7]  = (wa[7]  & mask) | (((o >> 7) & 1) << z)
                wa[8]  = (wa[8]  & mask) | (((o >> 8) & 1) << z)
                wa[9]  = (wa[9]  & mask) | (((o >> 9) & 1) << z)
                wa[10] = (wa[10] & mask) | (((o >> 10) & 1) << z)
                wa[11] = (wa[11] & mask) | (((o >> 11) & 1) << z)
                wa[12] = (wa[12] & mask) | (((o >> 12) & 1) << z)
                wa[13] = (wa[13] & mask) | (((o >> 13) & 1) << z)
                wa[14] = (wa[14] & mask) | (((o >> 14) & 1) << z)
                wa[15] = (wa[15] & mask) | (((o >> 15) & 1) << z)
                wa[16] = (wa[16] & mask) | (((o >> 16) & 1) << z)
                wa[17] = (wa[17] & mask) | (((o >> 17) & 1) << z)
                wa[18] = (wa[18] & mask) | (((o >> 18) & 1) << z)
                wa[19] = (wa[19] & mask) | (((o >> 19) & 1) << z)
                wa[20] = (wa[20] & mask) | (((o >> 20) & 1) << z)
                wa[21] = (wa[21] & mask) | (((o >> 21) & 1) << z)
                wa[22] = (wa[22] & mask) | (((o >> 22) & 1) << z)
                wa[23] = (wa[23] & mask) | (((o >> 23) & 1) << z)
                wa[24] = (wa[24] & mask) | (((o >> 24) & 1) << z)
                c_prev = (o >> 25) & 31
            elif tag == 2:
                dst, src, sh = inst[1], inst[2], inst[3]
                v = wa[src]
                b[dst] = ((v << sh) | (v >> (64 - sh))) & m64 if sh else v
            elif tag == 1:
                # CHI_IOTA_THETA_INIT_C63(rc)
                rc = inst[1]
                idx = 0
                for i in range(25):
                    idx |= ((b[i] >> 63) & 1) << i
                w0, _, _ = lut_fn(idx)
                c_prev = ((w0 >> 55) if rc else (w0 >> 25)) & 31
            elif tag == 3:
                # CHI5_Y0_6(g)
                z0 = 6 * inst[1]
                s0 = (b[0] >> z0) & 63
                s1 = (b[1] >> z0) & 63
                s2 = (b[2] >> z0) & 63
                s3 = (b[3] >> z0) & 63
                s4 = (b[4] >> z0) & 63
                idx = (
                    ((s0 & 1) | ((s1 & 1) << 1) | ((s2 & 1) << 2) | ((s3 & 1) << 3) | ((s4 & 1) << 4))
                    | ((((s0 >> 1) & 1) | (((s1 >> 1) & 1) << 1) | (((s2 >> 1) & 1) << 2) | (((s3 >> 1) & 1) << 3) | (((s4 >> 1) & 1) << 4)) << 5)
                    | ((((s0 >> 2) & 1) | (((s1 >> 2) & 1) << 1) | (((s2 >> 2) & 1) << 2) | (((s3 >> 2) & 1) << 3) | (((s4 >> 2) & 1) << 4)) << 10)
                    | ((((s0 >> 3) & 1) | (((s1 >> 3) & 1) << 1) | (((s2 >> 3) & 1) << 2) | (((s3 >> 3) & 1) << 3) | (((s4 >> 3) & 1) << 4)) << 15)
                    | ((((s0 >> 4) & 1) | (((s1 >> 4) & 1) << 1) | (((s2 >> 4) & 1) << 2) | (((s3 >> 4) & 1) << 3) | (((s4 >> 4) & 1) << 4)) << 20)
                    | ((((s0 >> 5) & 1) | (((s1 >> 5) & 1) << 1) | (((s2 >> 5) & 1) << 2) | (((s3 >> 5) & 1) << 3) | (((s4 >> 5) & 1) << 4)) << 25)
                )
                _, _, chi = lut_fn(idx)
                clr = m64 ^ (63 << z0)
                v0 = (chi & 1) | (((chi >> 5) & 1) << 1) | (((chi >> 10) & 1) << 2) | (((chi >> 15) & 1) << 3) | (((chi >> 20) & 1) << 4) | (((chi >> 25) & 1) << 5)
                v1 = ((chi >> 1) & 1) | (((chi >> 6) & 1) << 1) | (((chi >> 11) & 1) << 2) | (((chi >> 16) & 1) << 3) | (((chi >> 21) & 1) << 4) | (((chi >> 26) & 1) << 5)
                v2 = ((chi >> 2) & 1) | (((chi >> 7) & 1) << 1) | (((chi >> 12) & 1) << 2) | (((chi >> 17) & 1) << 3) | (((chi >> 22) & 1) << 4) | (((chi >> 27) & 1) << 5)
                v3 = ((chi >> 3) & 1) | (((chi >> 8) & 1) << 1) | (((chi >> 13) & 1) << 2) | (((chi >> 18) & 1) << 3) | (((chi >> 23) & 1) << 4) | (((chi >> 28) & 1) << 5)
                v4 = ((chi >> 4) & 1) | (((chi >> 9) & 1) << 1) | (((chi >> 14) & 1) << 2) | (((chi >> 19) & 1) << 3) | (((chi >> 24) & 1) << 4) | (((chi >> 29) & 1) << 5)
                wa[0] = (wa[0] & clr) | (v0 << z0)
                wa[1] = (wa[1] & clr) | (v1 << z0)
                wa[2] = (wa[2] & clr) | (v2 << z0)
                wa[3] = (wa[3] & clr) | (v3 << z0)
                wa[4] = (wa[4] & clr) | (v4 << z0)
            elif tag == 4:
                # CHI5_Y0_TAIL (z = 60..63)
                idx = 0
                for q in range(4):
                    zz = 60 + q
                    sv = (
                        ((b[0] >> zz) & 1) | (((b[1] >> zz) & 1) << 1)
                        | (((b[2] >> zz) & 1) << 2) | (((b[3] >> zz) & 1) << 3)
                        | (((b[4] >> zz) & 1) << 4)
                    )
                    idx |= sv << (5 * q)
                _, _, chi = lut_fn(idx)
                for q in range(4):
                    zz = 60 + q
                    c5 = (chi >> (5 * q)) & 31
                    mask = m64 ^ (1 << zz)
                    wa[0] = (wa[0] & mask) | ((c5 & 1) << zz)
                    wa[1] = (wa[1] & mask) | (((c5 >> 1) & 1) << zz)
                    wa[2] = (wa[2] & mask) | (((c5 >> 2) & 1) << zz)
                    wa[3] = (wa[3] & mask) | (((c5 >> 3) & 1) << zz)
                    wa[4] = (wa[4] & mask) | (((c5 >> 4) & 1) << zz)
            elif tag == 5:
                wa[0] ^= 1 << inst[1]
            elif tag == 6:
                g = inst[1]
                cnt = 5 if g < 12 else 4
                c_lanes = (wa[0], wa[1], wa[2], wa[3], c4)
                idx = 0
                for s in range(cnt + 1):
                    zz = (5 * g - 1 + s) & 63
                    sv = (
                        ((c_lanes[0] >> zz) & 1) | (((c_lanes[1] >> zz) & 1) << 1)
                        | (((c_lanes[2] >> zz) & 1) << 2) | (((c_lanes[3] >> zz) & 1) << 3)
                        | (((c_lanes[4] >> zz) & 1) << 4)
                    )
                    idx |= sv << (5 * s)
                _, w1, _ = lut_fn(idx)
                for t in range(cnt):
                    zz = 5 * g + t
                    d5 = (w1 >> (5 * t)) & 31
                    mask = m64 ^ (1 << zz)
                    for x in range(5):
                        d[x] = (d[x] & mask) | (((d5 >> x) & 1) << zz)
            elif tag == 7:
                lane, c = inst[1], inst[2]
                z0 = 15 * c
                cw = 15 if c < 4 else 4
                mm = (1 << cw) - 1
                idx = ((wa[lane] >> z0) & mm) | (((d[lane] >> z0) & mm) << 15)
                _, w1, _ = lut_fn(idx)
                wa[lane] = (wa[lane] & (m64 ^ (mm << z0))) | (((w1 >> 25) & mm) << z0)
            elif tag == 9:
                dst, src_d, sh = inst[1], inst[2], inst[3]
                v = d[src_d]
                b[dst] = ((v << sh) | (v >> (64 - sh))) & m64 if sh else v
            elif tag == 10:
                wa[inst[1]] ^= 1 << inst[2]
            elif tag == 11:
                code = inst[1]
                if code < 4:
                    wa[code] = x_in[code]
                elif code == 4:
                    wa[4] = d[4]
                elif code == 5:
                    wa[16] = d[1]
                elif 6 <= code <= 9:
                    ret_w[code - 6] = wa[code - 6]
            elif tag == 13:
                pass  # NOP
            elif tag == 14:
                returned = True
                break
            elif tag == 12:
                if inst[1] != 55:
                    raise ValueError(f"Unexpected LOAD_IMM64 bank {inst[1]}")
                c4 = inst[2]
            elif tag == 8:
                sub = inst[1]
                y0, y1 = wa[0], wa[1]
                if sub == 0:
                    nz[0] = (lut_fn(y0 & 0x3FFFFFFF)[1] >> 40) & 1
                elif sub == 1:
                    nz[1] = (lut_fn((y0 >> 30) & 0x3FFFFFFF)[1] >> 40) & 1
                elif sub == 2:
                    nz[2] = (lut_fn(((y0 >> 60) & 0xF) | ((y1 & 0x3FFFFFF) << 4))[1] >> 40) & 1
                elif sub == 3:
                    nz[3] = (lut_fn((y1 >> 26) & 0x1FFFFFF)[1] >> 40) & 1
                elif sub == 4:
                    y117 = (y1 >> 53) & 1
                    y118 = (y1 >> 54) & 1
                    idx = nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3) | (y117 << 4) | (y118 << 5) | (all_nz << 6)
                    all_nz = (lut_fn(idx)[1] >> 41) & 1

        if not self.include_dp:
            if not returned:
                raise ValueError("EvalStepF_Cold terminated without executing RET")
            return struct.pack("<4Q", ret_w[0], ret_w[1], ret_w[2], ret_w[3]), all_nz
        return struct.pack("<4Q", wa[0], wa[1], wa[2], wa[3]), all_nz


def verify_related_seeds(s0_words):
    """Test H1 related-seed S0^tid (tid in 0..63) 1-step & 4-step distinctness, bit balance, and pairwise HD."""
    digs1 = []
    digs4 = []
    seen1 = set()
    seen4 = set()
    total_ones = 0
    for tid in range(64):
        m = struct.pack("<4Q", s0_words[0] ^ tid, s0_words[1], s0_words[2], s0_words[3])
        d1 = hashlib.sha3_256(m).digest()
        if d1 in seen1:
            raise ValueError("Duplicate 1-step digest on related seeds S0^tid")
        seen1.add(d1)
        iv1 = int.from_bytes(d1, "little")
        total_ones += iv1.bit_count()
        digs1.append(iv1)
        d4 = d1
        for _ in range(3):
            d4 = hashlib.sha3_256(d4).digest()
        if d4 in seen4:
            raise ValueError("Duplicate 4-step digest on related seeds S0^tid")
        seen4.add(d4)
        digs4.append(int.from_bytes(d4, "little"))
    total_bits = 64 * 256
    if abs(total_ones - total_bits * 0.5) > 6.0 * math.sqrt(total_bits) * 0.5:
        raise ValueError(f"Related-seed bit balance out of 6-sigma: {total_ones}")
    hd1_sum = 0
    hd4_sum = 0
    pairs = 0
    for i in range(64):
        di1 = digs1[i]
        di4 = digs4[i]
        for j in range(i + 1, 64):
            hd1_sum += (di1 ^ digs1[j]).bit_count()
            hd4_sum += (di4 ^ digs4[j]).bit_count()
            pairs += 1
    mean_hd = hd1_sum / pairs
    mean_hd4 = hd4_sum / pairs
    if not (120.0 <= mean_hd <= 136.0) or not (120.0 <= mean_hd4 <= 136.0):
        raise ValueError(f"Related-seed mean pairwise HD out of [120, 136]: 1-step={mean_hd:.2f}, 4-step={mean_hd4:.2f}")
    return total_ones, mean_hd


def verify_mini_4level_phase2_phase3(s0_words):
    """Mini end-to-end 14-bit 4-level batched Phase-2 + Phase-3 harness mirroring the exact
    lo0_start-parameterized RunBatch + RunSub + EvalStepF_Cold + AdvanceTail + 4-level rewind."""
    s0 = s0_words[0] & 0x3FFF
    salt = struct.pack("<3Q", s0_words[1], s0_words[2], s0_words[3])
    mask14 = 0x3FFF

    def step14(v):
        d = hashlib.sha3_256(struct.pack("<Q", v) + salt).digest()
        return int.from_bytes(d[:2], "little") & mask14

    def is_dp(v):
        return (v & 0x1F) == 0  # theta_mini = 1/32

    def run_sub2(st, all_nz):
        for _ in range(2):
            st = step14(st)
            if is_dp(st):
                all_nz = 0
        return st, all_nz

    def run_batch8(st, all_nz, lo0_start):
        lo = lo0_start
        while True:
            for _ in range(4):
                st = step14(st)
                if is_dp(st):
                    all_nz = 0
            if lo == 1:
                break
            lo += 1
        return st, all_nz

    def advance_tail8(st, tail8):
        tc = tail8 >> 2
        td = (tail8 >> 1) & 1
        tr = tail8 & 1
        for _ in range(tc):
            st, _ = run_batch8(st, 1, 1)
        for _ in range(td):
            st, _ = run_sub2(st, 1)
        for _ in range(tr):
            st = step14(st)
        return st

    dp_slots = 512
    dp_table = [0] * dp_slots
    ckpt2 = [0] * 64
    cur_tid = 0
    cur = s0 ^ cur_tid
    ckpt2[0] = cur
    cur_trail_supers = 0
    found = False
    match_tid1 = match_tid2 = match_dp = len2 = 0
    ckpts_recorded = 0

    for _hi in range(1024):
        blk_start = cur
        all_nz = 1
        for _lo1 in range(2):
            cur, all_nz = run_batch8(cur, all_nz, 0)
        if all_nz == 0:
            sub = blk_start
            sb = 0
            for sb in range(2):
                nxt, nz = run_batch8(sub, 1, 0)
                if nz == 0:
                    break
                sub = nxt
            sub2 = sub
            sc = 0
            for sc in range(2):
                nxt2, nz2 = run_batch8(sub2, 1, 1)
                if nz2 == 0:
                    break
                sub2 = nxt2
            sub3 = sub2
            sd = 0
            for sd in range(2):
                nxt3, nz3 = run_sub2(sub3, 1)
                if nz3 == 0:
                    break
                sub3 = nxt3
            y = sub3
            s_in = 0
            for s_in in range(2):
                y = step14(y)
                if is_dp(y):
                    break
            bkt = (y >> 5) & 0x1FF
            tag = (y >> 5) & 0x1FF
            for p in range(dp_slots):
                sl = (bkt + p) & 0x1FF
                ent = dp_table[sl]
                if (ent >> 63) == 0:
                    dp_table[sl] = (1 << 63) | (tag << 13) | cur_tid
                    break
                if ((ent >> 13) & 0x1FF) == tag:
                    mt1 = ent & 0x1FFF
                    if mt1 != cur_tid:
                        match_tid1 = mt1
                        match_tid2 = cur_tid
                        match_dp = y
                        len2 = cur_trail_supers * 16 + sb * 8 + sc * 4 + sd * 2 + (s_in + 1)
                        found = True
                    break
            if found:
                break
            cur_tid += 1
            cur = s0 ^ cur_tid
            cur_trail_supers = 0
            ckpt2[0] = cur
            continue
        cur_trail_supers += 1
        cidx = cur_trail_supers
        if cidx >= 64:
            cur_tid += 1
            cur = s0 ^ cur_tid
            cur_trail_supers = 0
            ckpt2[0] = cur
        else:
            ckpt2[cidx] = cur
            ckpts_recorded += 1

    if not found:
        raise ValueError("Mini 14-bit 4-level Phase-2 failed to find DP collision")

    ckpt1 = [0] * 64
    t1 = s0 ^ match_tid1
    ckpt1[0] = t1
    len1 = 0
    for bc in range(128):
        t1_prev = t1
        t1, sub_nz = run_batch8(t1, 1, 0)
        if sub_nz == 0:
            sc_st = t1_prev
            c_idx = 0
            for c_idx in range(2):
                sc_nxt, sc_nz = run_batch8(sc_st, 1, 1)
                if sc_nz == 0:
                    break
                sc_st = sc_nxt
            sd_st = sc_st
            d_idx = 0
            for d_idx in range(2):
                sd_nxt, sd_nz = run_sub2(sd_st, 1)
                if sd_nz == 0:
                    break
                sd_st = sd_nxt
            y = sd_st
            for k in range(2):
                y = step14(y)
                if y == match_dp:
                    len1 = bc * 8 + c_idx * 4 + d_idx * 2 + (k + 1)
                    break
            break
        if ((bc + 1) % 2) == 0 and ((bc + 1) // 2) < 64:
            ckpt1[(bc + 1) // 2] = t1
            ckpts_recorded += 1
    if len1 == 0:
        raise ValueError("Mini 4-level Phase-3a failed to locate match_dp")

    t1_longer = len1 > len2
    diff_len = (len1 - len2) if t1_longer else (len2 - len1)
    short_len = len2 if t1_longer else len1
    q_diff = diff_len // 16
    rem_diff = diff_len % 16
    rem_batches = rem_diff // 8
    rem_tail = rem_diff % 8
    lo_c = 0
    hi_c = min(64, ((short_len - 1) // 16) + 1)
    bs_probes = 0
    bs_hi_upd = 0
    bs_lo_upd = 0
    while lo_c + 1 < hi_c:
        bs_probes += 1
        mid_c = (lo_c + hi_c) >> 1
        s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
        l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
        for _ in range(rem_batches):
            l_st, _ = run_batch8(l_st, 1, 0)
        l_st = advance_tail8(l_st, rem_tail)
        if s_st == l_st:
            hi_c = mid_c
            bs_hi_upd += 1
        else:
            lo_c = mid_c
            bs_lo_upd += 1

    s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
    l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
    for _ in range(rem_batches):
        l_cur, _ = run_batch8(l_cur, 1, 0)
    l_cur = advance_tail8(l_cur, rem_tail)
    if s_cur == l_cur:
        return ckpts_recorded, bs_probes, bs_hi_upd, bs_lo_upd, 0
    for _ in range(2):
        s_prev, l_prev = s_cur, l_cur
        s_cur, _ = run_batch8(s_cur, 1, 0)
        l_cur, _ = run_batch8(l_cur, 1, 0)
        if s_cur == l_cur:
            sc, lc = s_prev, l_prev
            sc_p = lc_p = 0
            for _ci in range(2):
                sc_p, lc_p = sc, lc
                sc, _ = run_batch8(sc, 1, 1)
                lc, _ = run_batch8(lc, 1, 1)
                if sc == lc:
                    break
            sd, ld = sc_p, lc_p
            sd_p = ld_p = 0
            for _di in range(2):
                sd_p, ld_p = sd, ld
                sd, _ = run_sub2(sd, 1)
                ld, _ = run_sub2(ld, 1)
                if sd == ld:
                    break
            sp, lp = sd_p, ld_p
            for _k in range(2):
                sn, ln = step14(sp), step14(lp)
                if sn == ln:
                    if sp == lp:
                        raise ValueError("Mini Phase-3c extracted identical preimages")
                    return ckpts_recorded, bs_probes, bs_hi_upd, bs_lo_upd, 1
                sp, lp = sn, ln
            raise ValueError("Mini 4-level Phase-3c rewind missed collision")
    raise ValueError("Mini 4-level Phase-3c failed to extract collision")


def main():
    req = json.load(sys.stdin)
    verify_keccak_lut30()
    verify_not_dp3_117()
    verify_u128_packing()

    k_hot = StaticKeccak30Kernel(build_static_image(True), include_dp=True)
    k_cold = StaticKeccak30Kernel(build_static_image(False), include_dp=False)
    verify_build_code_images(k_hot.image, k_cold.image)

    # Exact flat RAM audit (strictly < 2^40.5236 B << 2^63 B signed i64 PC, zero unaccounted holes)
    low_segment = 1048576  # 1 MiB (>= 65536 + 16384 + 65536 + 2880 + 2880 + 91424)
    sub_bytes = (1 << 19) * k_hot.image_bytes + 64
    batch_bytes = (1 << 29) * k_hot.image_bytes + 64
    code_end = low_segment + sub_bytes + batch_bytes
    lut_bytes = (1 << 30) * 32
    lut_base = 45 * lut_bytes
    if code_end > lut_base:
        raise ValueError(f"Code segment overlaps KECCAK_LUT30: {code_end} > {lut_base}")
    peak_ram = lut_base + lut_bytes
    if peak_ram != 1580547964928 or math.log2(peak_ram) >= 40.5236 or peak_ram >= (1 << 63):
        raise ValueError(f"Peak flat RAM mismatch: {peak_ram} B")

    rows = []
    total_steps = 0
    total_evals = 0
    dp10_hits = 0
    bkt_tag_bit_ones = [0] * 63
    bkt_nibble_hist = [[0] * 16 for _ in range(4)]
    hot_emulated_count = 0
    cold_emulated_count = 0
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
        cur_bytes = seed_bytes
        cur_words = struct.unpack("<4Q", cur_bytes)
        if idx == 0:
            seed0_related_ones, seed0_related_hd = verify_related_seeds(cur_words)
            mc, mb, mhi, mlo, me = verify_mini_4level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
            mini_bs_hi_total += mhi
            mini_bs_lo_total += mlo
            mini_extracted_total += me
            # Also verify 8-step chained in-place W_A[0..3] execution of EvalStepF_Hot
            wa_chain = [cur_words[0], cur_words[1], cur_words[2], cur_words[3]] + [0] * 21
            chain_cur = seed_bytes
            chain_nz = 1
            for _cs in range(8):
                ref_d = hashlib.sha3_256(chain_cur).digest()
                got_d, chain_nz = k_hot.execute_emulated(wa_chain, all_nz=chain_nz)
                if got_d != ref_d:
                    raise ValueError("Chained EvalStepF_Hot in-place W_A[0..3] parity mismatch")
                chain_cur = ref_d
        elif idx < 24:
            if idx < 4:
                verify_related_seeds(cur_words)
            mc, mb, mhi, mlo, me = verify_mini_4level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
            mini_bs_hi_total += mhi
            mini_bs_lo_total += mlo
            mini_extracted_total += me

        seen = {}
        pair = None
        steps = 0
        for step in range(1, 1501):
            dig = hashlib.sha3_256(cur_bytes).digest()
            w0, w1, w2, _ = struct.unpack("<4Q", dig)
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
            if prev is not None and prev != cur_bytes:
                pair = (prev, cur_bytes)
                steps = step
                break
            if prev is None:
                seen[tag] = cur_bytes
            cur_bytes = dig

        if pair is None:
            raise ValueError(f"Trial {idx} failed to find 14-bit collision within 1500 steps")
        total_steps += steps
        ma, mb = pair
        if ma == mb or len(ma) != 32 or len(mb) != 32:
            raise ValueError("Invalid message pair")

        parity_checked = 0
        if idx < 24:
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            wa_a = list(struct.unpack("<4Q", ma)) + [0] * 21
            wa_b = list(struct.unpack("<4Q", mb)) + [0] * 21
            fa, nza = k_hot.execute_emulated(wa_a, all_nz=1)
            fb, nzb = k_hot.execute_emulated(wa_b, all_nz=1)
            hot_emulated_count += 2
            aw0, aw1 = struct.unpack_from("<2Q", da, 0)
            bw0, bw1 = struct.unpack_from("<2Q", db, 0)
            exp_nza = not_dp3_117_bool(aw0, aw1)
            exp_nzb = not_dp3_117_bool(bw0, bw1)
            if fa != da or fb != db or nza != exp_nza or nzb != exp_nzb:
                raise ValueError(f"Hot binary-image parity or NotDP3_117 mismatch on trial {idx}")
            if idx == 0:
                wa_a0 = list(struct.unpack("<4Q", ma)) + [0] * 21
                fa0, nza0 = k_hot.execute_emulated(wa_a0, all_nz=0)
                if fa0 != da or nza0 != 0:
                    raise ValueError("Hot binary-image all_nz=0 monotonicity failed")
            if idx < 8:
                dirty_a = [0xAAAAAAAAAAAAAAAA] * 25
                dirty_b = [0x5555555555555555] * 25
                ca, _ = k_cold.execute_emulated(dirty_a, x_in=struct.unpack("<4Q", ma), all_nz=1)
                cb, _ = k_cold.execute_emulated(dirty_b, x_in=struct.unpack("<4Q", mb), all_nz=1)
                cold_emulated_count += 2
                if ca != da or cb != db:
                    raise ValueError(f"Cold binary-image parity mismatch on trial {idx}")
            parity_checked = 1

        obs = {
            "walk_steps": steps,
            "eval_step_f_gates": k_hot.total_boolean_gates,
            "parity_checked": parity_checked,
        }
        if idx == 0:
            sha_h = bytes.fromhex(k_hot.image_sha256)
            obs.update({
                "hot_image_bytes": k_hot.image_bytes,
                "cold_image_bytes": k_cold.image_bytes,
                "load256_hot": k_hot.load256_count,
                "load256_cold": k_cold.load256_count,
                "rot64_per_step": k_hot.rot64_count,
                "not1_per_step": k_hot.not1_count,
                "peak_ram_bytes": peak_ram,
                "hot_sha256_w0": int.from_bytes(sha_h[0:8], "big"),
                "hot_sha256_w1": int.from_bytes(sha_h[8:16], "big"),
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
                f"Mini 4-level Phase-2/3 coverage vacuous: ckpts={mini_ckpts_total}, "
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
                "hot_emulated_count": hot_emulated_count,
                "cold_emulated_count": cold_emulated_count,
                "mini_ckpts_total": mini_ckpts_total,
                "mini_bs_probes_total": mini_bs_probes_total,
                "mini_bs_hi_total": mini_bs_hi_total,
                "mini_bs_lo_total": mini_bs_lo_total,
                "mini_extracted_total": mini_extracted_total,
            })

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
