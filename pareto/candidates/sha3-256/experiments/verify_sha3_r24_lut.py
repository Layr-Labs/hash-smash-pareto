# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for full 24-round SHA3-256
under the Card 4D two-stage static-lowering architecture:
- Stage A (Offline Phase 0a GenerateStaticProgram): deterministic, multiplication-free
  construction of the static compiled structured program STATIC_CODE_OUT (EvalStepF_Cold
  54 words = 1,728 B, RunSub1M 56,066,050 words, RunBatch2T 114,823,266,306 words; 1,711 B
  per EvalStepF_Hot stage, structured LOOP_BEGIN/BR_IF_LOOP/RET/NOP wrappers, 0 host I/O).
- Stage B (Online Phase 0b BuildKeccakLut30 + Phases 1-3): Harvard-separated static-lowered
  execution over contiguous zero-hole Data RAM (32 GiB KECCAK_LUT30[0..2^30-1] at words
  0..2^30-1 + 1 MiB i32-addressed checked linear data memory at words 2^30..2^30+32,767;
  total peak memory <= 3,710,499,489,600 B < 2^41.7548 B, zero alignment pad).

Note on host simulation: This offline verification harness packs 64-wire banks into Python
ints using bitmasks solely for host simulation; in the statically lowered circuit of proof.md
Section 2.2, every 1-bit wire connection dst[k][z] and address bundle concat(0#226, idx[29..0])
is compile-time fixed wiring (0 gates under operation_gate_caps_v7.gate_basis), with zero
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

EXPECTED_HOT_BYTES = 1711
EXPECTED_COLD_BYTES = 1724
EXPECTED_COLD_PADDED_BYTES = 1728
EXPECTED_HOT_SHA256 = "9a10839da6e14345bdf0a3bd1e2a0ee4b8f4c675a5f7c11e7398d2bb1d704273"
EXPECTED_COLD_SHA256 = "0c6169e0bc4737e033c4a209f2b9095af31ac8a2e71b9bc95d56c06b046d55b4"
EXPECTED_COLD_PADDED_SHA256 = "359f64eb336bb626b0d0676e2324bc604115118a966aca872e3d0409d6079834"


def build_lut30_word_swar(idx):
    """Exact verbatim integer/SWAR body of Online Phase-0b BuildKeccakLut30(idx) for idx in 0..2^30-1.
    Returns (w0, w1, w2) of the 256-bit word {w0, w1, w2, 0} stored at Data RAM word address idx.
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
    """Verify exact 4-level u128 len2/len1 packing and Phase-3 diff splitting edge cases
    for B = 2^31, B_SUB = 2^20, BATCH_STEPS = 2^41, SUPER_STEPS = 2^51, MID_MAX = 2^14."""
    m64 = 0xFFFFFFFFFFFFFFFF
    cases = [
        (0, 0, 0, 0, 0, 0),
        (0, 8191, 1023, 1023, 2047, 1048575),
        (0, 8192, 0, 0, 0, 0),
        (0, 16383, 1023, 1023, 2047, 1048575),
        ((1 << 54) - 1, 16383, 1023, 1023, 2047, 1048575),
        (123456789012345, 11234, 777, 513, 1411, 814159),
    ]
    for ctb, mid, sb, sc, sd, s_in in cases:
        off_in_super = (((sb << 41) + (sc << 31)) + ((sd << 20) + (s_in + 1))) & m64
        lo_part = (mid << 51) & m64
        w0 = (lo_part + off_in_super) & m64
        c0 = 1 if w0 < lo_part else 0
        w1 = (((ctb << 1) + (mid >> 13)) + c0) & m64
        packed = w0 | (w1 << 64)
        exact = ctb * (1 << 65) + mid * (1 << 51) + sb * (1 << 41) + sc * (1 << 31) + sd * (1 << 20) + (s_in + 1)
        if packed != exact:
            raise ValueError(f"u128 len2 packing mismatch: {packed} != {exact}")

    p3_cases = [
        (0, 0, 0, 0),
        ((1 << 23) - 1, 1023, 2047, 1048575),
        (1 << 23, 0, 0, 0),
        ((1 << 79) - 1, 1023, 2047, 1048575),
        (340 * (1 << 70) - 1, 912, 1345, 900001),
    ]
    for bc, ci, di, k in p3_cases:
        bw0, bw1 = bc & m64, bc >> 64
        off41 = (((ci << 31) + (di << 20)) + (k + 1)) & m64
        lo_b = (bw0 << 41) & m64
        hi_b = ((bw1 << 41) | (bw0 >> 23)) & m64
        w0 = (lo_b + off41) & m64
        c0 = 1 if w0 < lo_b else 0
        w1 = (hi_b + c0) & m64
        packed = w0 | (w1 << 64)
        exact = bc * (1 << 41) + ci * (1 << 31) + di * (1 << 20) + (k + 1)
        if packed != exact:
            raise ValueError(f"u128 len1 packing mismatch: {packed} != {exact}")

        q_diff = w1 >> 47
        rem_w0, rem_w1 = w0, w1 & 0x00007FFFFFFFFFFF
        rem_b_w0 = ((rem_w0 >> 41) | (rem_w1 << 23)) & m64
        rem_b_w1 = rem_w1 >> 41
        rem_batches = rem_b_w0 | (rem_b_w1 << 64)
        rem_tail = rem_w0 & 0x000001FFFFFFFFFF
        t_c = rem_tail >> 31
        t_d = (rem_tail >> 20) & 0x7FF
        t_r = rem_tail & 0xFFFFF
        recon = q_diff * (1 << 111) + rem_batches * (1 << 41) + t_c * (1 << 31) + t_d * (1 << 20) + t_r
        if recon != exact or rem_batches >= (1 << 70) or rem_tail >= (1 << 41):
            raise ValueError(f"u128 diff split mismatch: {recon} != {exact}")


def eval_step_f_static_lowered(
    wa_banks, x_in=None, all_nz=1, include_dp=True,
    init_b=None, init_d=None, init_c4=0, init_c_prev=0, init_nz=None, audit_counts=False
):
    """Direct execution of the statically lowered straight-line circuit EvalStepF_Hot / EvalStepF_Cold
    over the 56 wire banks + on-demand build_lut30_word_swar (zero bytecode fetch/decode loop, zero PC)."""
    wa = wa_banks
    b = list(init_b) if init_b is not None else [0] * 25
    d = list(init_d) if init_d is not None else [0] * 5
    c4 = init_c4
    c_prev = init_c_prev
    nz = list(init_nz) if init_nz is not None else [0, 0, 0, 0]
    m64 = 0xFFFFFFFFFFFFFFFF
    lut_fn = build_lut30_word_swar

    load256_cnt = 0
    mov64_cnt = 0
    imm64_cnt = 0
    rot64_cnt = 0
    not1_cnt = 0

    if not include_dp:
        wa[0] = x_in[0]
        wa[1] = x_in[1]
        wa[2] = x_in[2]
        wa[3] = x_in[3]
        mov64_cnt += 4

    # 1. Round-0 constant-propagated theta_0 directly into W_A[0..24]
    c4 = 0x0000000000000006
    imm64_cnt += 1
    wa[1] ^= 1 << 63
    not1_cnt += 1

    c_lanes = (wa[0], wa[1], wa[2], wa[3], c4)
    for g in range(13):
        cnt = 5 if g < 12 else 4
        idx = 0
        for s_idx in range(cnt + 1):
            zz = (5 * g - 1 + s_idx) & 63
            sv = (
                ((c_lanes[0] >> zz) & 1) | (((c_lanes[1] >> zz) & 1) << 1)
                | (((c_lanes[2] >> zz) & 1) << 2) | (((c_lanes[3] >> zz) & 1) << 3)
                | (((c_lanes[4] >> zz) & 1) << 4)
            )
            idx |= sv << (5 * s_idx)
        _, w1, _ = lut_fn(idx)
        load256_cnt += 1
        for t in range(cnt):
            zz = 5 * g + t
            d5 = (w1 >> (5 * t)) & 31
            mask = m64 ^ (1 << zz)
            d[0] = (d[0] & mask) | ((d5 & 1) << zz)
            d[1] = (d[1] & mask) | (((d5 >> 1) & 1) << zz)
            d[2] = (d[2] & mask) | (((d5 >> 2) & 1) << zz)
            d[3] = (d[3] & mask) | (((d5 >> 3) & 1) << zz)
            d[4] = (d[4] & mask) | (((d5 >> 4) & 1) << zz)

    wa[1] ^= 1 << 63
    not1_cnt += 1

    for lane in range(4):
        for c in range(5):
            z0 = 15 * c
            cw = 15 if c < 4 else 4
            mm = (1 << cw) - 1
            idx = ((wa[lane] >> z0) & mm) | (((d[lane] >> z0) & mm) << 15)
            _, w1, _ = lut_fn(idx)
            load256_cnt += 1
            wa[lane] = (wa[lane] & (m64 ^ (mm << z0))) | (((w1 >> 25) & mm) << z0)

    for i in range(4, 25):
        wa[i] = d[i % 5]
        mov64_cnt += 1
        if i == 4:
            wa[4] ^= (1 << 1) | (1 << 2)
            not1_cnt += 2
        elif i == 16:
            wa[16] ^= 1 << 63
            not1_cnt += 1

    # 2. 23 ping-pong transitions r = 0..22: (theta_{r+1} o iota_r o chi_r o (rho o pi)_r)
    for r in range(23):
        is_ba = r & 1
        s = b if is_ba else wa
        dst = wa if is_ba else b
        rc_word = KECCAK_RC[r]
        rc63 = (rc_word >> 63) & 1
        idx63 = (
            ((s[0]  >> 63) & 1)
            | (((s[6]  >> 19) & 1) << 1)
            | (((s[12] >> 20) & 1) << 2)
            | (((s[18] >> 42) & 1) << 3)
            | (((s[24] >> 49) & 1) << 4)
            | (((s[3]  >> 35) & 1) << 5)
            | (((s[9]  >> 43) & 1) << 6)
            | (((s[10] >> 60) & 1) << 7)
            | (((s[16] >> 18) & 1) << 8)
            | (((s[22] >>  2) & 1) << 9)
            | (((s[1]  >> 62) & 1) << 10)
            | (((s[7]  >> 57) & 1) << 11)
            | (((s[13] >> 38) & 1) << 12)
            | (((s[19] >> 55) & 1) << 13)
            | (((s[20] >> 45) & 1) << 14)
            | (((s[4]  >> 36) & 1) << 15)
            | (((s[5]  >> 27) & 1) << 16)
            | (((s[11] >> 53) & 1) << 17)
            | (((s[17] >> 48) & 1) << 18)
            | (((s[23] >>  7) & 1) << 19)
            | (((s[2]  >>  1) & 1) << 20)
            | (((s[8]  >>  8) & 1) << 21)
            | (((s[14] >> 24) & 1) << 22)
            | (((s[15] >> 22) & 1) << 23)
            | (((s[21] >> 61) & 1) << 24)
        )
        w0, _, _ = lut_fn(idx63)
        load256_cnt += 1
        c_prev = ((w0 >> 55) if rc63 else (w0 >> 25)) & 31
        for z in range(64):
            rc_z = (rc_word >> z) & 1
            idx = (
                ((s[0]  >> z) & 1)
                | (((s[6]  >> ((z - 44) & 63)) & 1) << 1)
                | (((s[12] >> ((z - 43) & 63)) & 1) << 2)
                | (((s[18] >> ((z - 21) & 63)) & 1) << 3)
                | (((s[24] >> ((z - 14) & 63)) & 1) << 4)
                | (((s[3]  >> ((z - 28) & 63)) & 1) << 5)
                | (((s[9]  >> ((z - 20) & 63)) & 1) << 6)
                | (((s[10] >> ((z -  3) & 63)) & 1) << 7)
                | (((s[16] >> ((z - 45) & 63)) & 1) << 8)
                | (((s[22] >> ((z - 61) & 63)) & 1) << 9)
                | (((s[1]  >> ((z -  1) & 63)) & 1) << 10)
                | (((s[7]  >> ((z -  6) & 63)) & 1) << 11)
                | (((s[13] >> ((z - 25) & 63)) & 1) << 12)
                | (((s[19] >> ((z -  8) & 63)) & 1) << 13)
                | (((s[20] >> ((z - 18) & 63)) & 1) << 14)
                | (((s[4]  >> ((z - 27) & 63)) & 1) << 15)
                | (((s[5]  >> ((z - 36) & 63)) & 1) << 16)
                | (((s[11] >> ((z - 10) & 63)) & 1) << 17)
                | (((s[17] >> ((z - 15) & 63)) & 1) << 18)
                | (((s[23] >> ((z - 56) & 63)) & 1) << 19)
                | (((s[2]  >> ((z - 62) & 63)) & 1) << 20)
                | (((s[8]  >> ((z - 55) & 63)) & 1) << 21)
                | (((s[14] >> ((z - 39) & 63)) & 1) << 22)
                | (((s[15] >> ((z - 41) & 63)) & 1) << 23)
                | (((s[21] >> ((z -  2) & 63)) & 1) << 24)
                | (c_prev << 25)
            )
            w0, _, _ = lut_fn(idx)
            load256_cnt += 1
            o = (w0 >> 30) if rc_z else (w0 & 0x3FFFFFFF)
            mask = m64 ^ (1 << z)
            dst[0]  = (dst[0]  & mask) | ((o & 1) << z)
            dst[1]  = (dst[1]  & mask) | (((o >> 1) & 1) << z)
            dst[2]  = (dst[2]  & mask) | (((o >> 2) & 1) << z)
            dst[3]  = (dst[3]  & mask) | (((o >> 3) & 1) << z)
            dst[4]  = (dst[4]  & mask) | (((o >> 4) & 1) << z)
            dst[5]  = (dst[5]  & mask) | (((o >> 5) & 1) << z)
            dst[6]  = (dst[6]  & mask) | (((o >> 6) & 1) << z)
            dst[7]  = (dst[7]  & mask) | (((o >> 7) & 1) << z)
            dst[8]  = (dst[8]  & mask) | (((o >> 8) & 1) << z)
            dst[9]  = (dst[9]  & mask) | (((o >> 9) & 1) << z)
            dst[10] = (dst[10] & mask) | (((o >> 10) & 1) << z)
            dst[11] = (dst[11] & mask) | (((o >> 11) & 1) << z)
            dst[12] = (dst[12] & mask) | (((o >> 12) & 1) << z)
            dst[13] = (dst[13] & mask) | (((o >> 13) & 1) << z)
            dst[14] = (dst[14] & mask) | (((o >> 14) & 1) << z)
            dst[15] = (dst[15] & mask) | (((o >> 15) & 1) << z)
            dst[16] = (dst[16] & mask) | (((o >> 16) & 1) << z)
            dst[17] = (dst[17] & mask) | (((o >> 17) & 1) << z)
            dst[18] = (dst[18] & mask) | (((o >> 18) & 1) << z)
            dst[19] = (dst[19] & mask) | (((o >> 19) & 1) << z)
            dst[20] = (dst[20] & mask) | (((o >> 20) & 1) << z)
            dst[21] = (dst[21] & mask) | (((o >> 21) & 1) << z)
            dst[22] = (dst[22] & mask) | (((o >> 22) & 1) << z)
            dst[23] = (dst[23] & mask) | (((o >> 23) & 1) << z)
            dst[24] = (dst[24] & mask) | (((o >> 24) & 1) << z)
            c_prev = (o >> 25) & 31

    # 3. Round-23 explicit fixed_rotate[64] (B -> D[0..4]) + CHI5_Y0 + separate iota_23
    for i in (0, 6, 12, 18, 24):
        sh = RHO[i]
        v = b[i]
        d[PI_DST[i]] = ((v << sh) | (v >> (64 - sh))) & m64 if sh else v
        rot64_cnt += 1

    for g in range(10):
        z0 = 6 * g
        s0 = (d[0] >> z0) & 63
        s1 = (d[1] >> z0) & 63
        s2 = (d[2] >> z0) & 63
        s3 = (d[3] >> z0) & 63
        s4 = (d[4] >> z0) & 63
        idx = (
            ((s0 & 1) | ((s1 & 1) << 1) | ((s2 & 1) << 2) | ((s3 & 1) << 3) | ((s4 & 1) << 4))
            | ((((s0 >> 1) & 1) | (((s1 >> 1) & 1) << 1) | (((s2 >> 1) & 1) << 2) | (((s3 >> 1) & 1) << 3) | (((s4 >> 1) & 1) << 4)) << 5)
            | ((((s0 >> 2) & 1) | (((s1 >> 2) & 1) << 1) | (((s2 >> 2) & 1) << 2) | (((s3 >> 2) & 1) << 3) | (((s4 >> 2) & 1) << 4)) << 10)
            | ((((s0 >> 3) & 1) | (((s1 >> 3) & 1) << 1) | (((s2 >> 3) & 1) << 2) | (((s3 >> 3) & 1) << 3) | (((s4 >> 3) & 1) << 4)) << 15)
            | ((((s0 >> 4) & 1) | (((s1 >> 4) & 1) << 1) | (((s2 >> 4) & 1) << 2) | (((s3 >> 4) & 1) << 3) | (((s4 >> 4) & 1) << 4)) << 20)
            | ((((s0 >> 5) & 1) | (((s1 >> 5) & 1) << 1) | (((s2 >> 5) & 1) << 2) | (((s3 >> 5) & 1) << 3) | (((s4 >> 5) & 1) << 4)) << 25)
        )
        _, _, chi = lut_fn(idx)
        load256_cnt += 1
        clr = m64 ^ (63 << z0)
        v0 = (chi & 1) | (((chi >> 5) & 1) << 1) | (((chi >> 10) & 1) << 2) | (((chi >> 15) & 1) << 3) | (((chi >> 20) & 1) << 4) | (((chi >> 25) & 1) << 5)
        v1 = ((chi >> 1) & 1) | (((chi >> 6) & 1) << 1) | (((chi >> 11) & 1) << 2) | (((chi >> 16) & 1) << 3) | (((chi >> 21) & 1) << 4) | (((chi >> 26) & 1) << 5)
        v2 = ((chi >> 2) & 1) | (((chi >> 7) & 1) << 1) | (((chi >> 12) & 1) << 2) | (((chi >> 17) & 1) << 3) | (((chi >> 22) & 1) << 4) | (((chi >> 27) & 1) << 5)
        v3 = ((chi >> 3) & 1) | (((chi >> 8) & 1) << 1) | (((chi >> 13) & 1) << 2) | (((chi >> 18) & 1) << 3) | (((chi >> 23) & 1) << 4) | (((chi >> 28) & 1) << 5)
        wa[0] = (wa[0] & clr) | (v0 << z0)
        wa[1] = (wa[1] & clr) | (v1 << z0)
        wa[2] = (wa[2] & clr) | (v2 << z0)
        wa[3] = (wa[3] & clr) | (v3 << z0)

    idx_tail = 0
    for q in range(4):
        zz = 60 + q
        sv = (
            ((d[0] >> zz) & 1) | (((d[1] >> zz) & 1) << 1)
            | (((d[2] >> zz) & 1) << 2) | (((d[3] >> zz) & 1) << 3)
            | (((d[4] >> zz) & 1) << 4)
        )
        idx_tail |= sv << (5 * q)
    _, _, chi_t = lut_fn(idx_tail)
    load256_cnt += 1
    for q in range(4):
        zz = 60 + q
        c5 = (chi_t >> (5 * q)) & 31
        mask = m64 ^ (1 << zz)
        wa[0] = (wa[0] & mask) | ((c5 & 1) << zz)
        wa[1] = (wa[1] & mask) | (((c5 >> 1) & 1) << zz)
        wa[2] = (wa[2] & mask) | (((c5 >> 2) & 1) << zz)
        wa[3] = (wa[3] & mask) | (((c5 >> 3) & 1) << zz)

    for z in range(64):
        if (KECCAK_RC[23] >> z) & 1:
            wa[0] ^= 1 << z
            not1_cnt += 1

    if include_dp:
        y0, y1 = wa[0], wa[1]
        nz[0] = (lut_fn(y0 & 0x3FFFFFFF)[1] >> 40) & 1
        nz[1] = (lut_fn((y0 >> 30) & 0x3FFFFFFF)[1] >> 40) & 1
        nz[2] = (lut_fn(((y0 >> 60) & 0xF) | ((y1 & 0x3FFFFFF) << 4))[1] >> 40) & 1
        nz[3] = (lut_fn((y1 >> 26) & 0x1FFFFFF)[1] >> 40) & 1
        y117 = (y1 >> 53) & 1
        y118 = (y1 >> 54) & 1
        cidx = nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3) | (y117 << 4) | (y118 << 5) | (all_nz << 6)
        all_nz = (lut_fn(cidx)[1] >> 41) & 1
        load256_cnt += 5
    else:
        mov64_cnt += 4

    if audit_counts:
        exp_load = 1544 if include_dp else 1539
        exp_mov = 21 if include_dp else 29
        if (
            load256_cnt != exp_load
            or mov64_cnt != exp_mov
            or imm64_cnt != 1
            or rot64_cnt != 5
            or not1_cnt != 9
        ):
            raise ValueError(
                f"Static-lowered op count mismatch: load={load256_cnt}, mov={mov64_cnt}, "
                f"imm={imm64_cnt}, rot={rot64_cnt}, not1={not1_cnt}"
            )

    return struct.pack("<4Q", wa[0], wa[1], wa[2], wa[3]), all_nz


def verify_structured_batch_static():
    """Verify static-lowered structured RunSub1M and RunBatch2T (lo0_start in {1023, 1022})
    using KECCAK_LUT30[lo0] loop counters and eval_step_f_static_lowered (zero dynamic PC)."""
    probe_x = hashlib.sha3_256(b"card4d-static-batch-probe").digest()
    probe_x1 = hashlib.sha3_256(probe_x).digest()
    probe_x2 = hashlib.sha3_256(probe_x1).digest()

    # 1-stage structured RunSub wrapper
    wa = list(struct.unpack("<4Q", probe_x)) + [0] * 21
    got_sub, _ = eval_step_f_static_lowered(wa, all_nz=1, include_dp=True, audit_counts=True)
    if got_sub != probe_x1:
        raise ValueError("Static-lowered RunSub1M probe mismatch")

    # Structured RunBatch loop with lo0_start = 1023 (1 iter) and lo0_start = 1022 (2 iters)
    for lo0_start, expected_digest in ((1023, probe_x1), (1022, probe_x2)):
        wa = list(struct.unpack("<4Q", probe_x)) + [0] * 21
        lo0 = lo0_start
        all_nz = 1
        while True:
            got_b, all_nz = eval_step_f_static_lowered(wa, all_nz=all_nz, include_dp=True)
            _, w1_lo, _ = build_lut30_word_swar(lo0)
            lo0 = (w1_lo >> 42) & 0x3FF
            cont_lo0 = (w1_lo >> 52) & 1
            if cont_lo0 == 0:
                break
        if got_b != expected_digest:
            raise ValueError(f"Static-lowered RunBatch2T lo0_start={lo0_start} mismatch")


def verify_offline_static_codegen():
    """Verify Offline Phase-0a GenerateStaticProgram():
    1. Multiplication/division-free EmitEvalStepF + TILE32 byte-copy packing (exact combined
       54,772 load_u8 [20 EmitEvalStepF + 54,752 TILE32], 48 load_u64, 58,208 store_u8
       [3,456 EmitEvalStepF + 54,752 TILE32], exact hot 1,711 B and cold 1,724 B active /
       1,728 B 2xNOP padded SHA-256).
    2. Static structural 1-to-1 bijection check verifying every emitted record maps to exactly one
       static operation_gate_caps_v7 primitive or structured wasm.control operator (LOOP_BEGIN /
       BR_IF_LOOP / RET / NOP; zero BR_IF_ABS64, zero byte-address PC).
    3. Exact 4 structured 256-bit prologue/epilogue words, TILE32 alignment + 64-copy word tiling,
       non-overlapping Stage-A STATIC_CODE_OUT bounds (0x8000..0x1ABF580039), and Stage-B Harvard
       contiguous Data RAM (32 GiB + 1 MiB) + static code peak memory (<= 3,710,499,489,600 B < 2^41.7548 B).
    """
    def emit_mulfree(include_dp):
        buf = bytearray()
        ld8 = 0
        ld64 = 0
        if not include_dp:
            for i in range(4):
                buf.extend((0xFB, i))
        buf.extend((0xFF, 55))
        v = 0x0000000000000006
        for _ in range(8):
            buf.append(v & 0xFF)
            v >>= 8
        buf.extend((0xFD, 63))
        for g in range(13):
            buf.append(0x84 + g)
        buf.extend((0xFD, 63))
        for lane in range(4):
            base_c = (lane << 2) + lane
            for c in range(5):
                buf.append(0x91 + base_c + c)
        for y in range(5):
            y5 = (y << 2) + y
            for x in range(5):
                i = y5 + x
                if i >= 4:
                    i5 = (i << 2) + i
                    buf.extend((0xFA, i5 + x))
                    if i == 4:
                        buf.extend((0xFD, 0x41, 0xFD, 0x42))
                    elif i == 16:
                        buf.extend((0xFD, 0xBF))
        for r in range(23):
            rc_cur = KECCAK_RC[r]
            ld64 += 1
            is_ba = r & 1
            rc63 = (rc_cur >> 63) & 1
            buf.append(0x80 + (is_ba << 1) + rc63)
            base_dir = is_ba << 6
            for z in range(64):
                if rc_cur & 1:
                    buf.extend((0xF8, base_dir + z))
                else:
                    buf.append(base_dir + z)
                rc_cur >>= 1
        for i in (0, 6, 12, 18, 24):
            dst_d = PI_DST[i]
            sh = RHO[i]
            ld8 += 2
            arg = (dst_d << 11) | (i << 6) | sh
            buf.extend((0xFC, arg & 0xFF, (arg >> 8) & 0xFF))
        for g in range(10):
            buf.append(0xA5 + g)
        buf.append(0xAF)
        rc23 = KECCAK_RC[23]
        ld64 += 1
        for z in range(64):
            if rc23 & 1:
                buf.extend((0xF8, 0x80 + z))
            rc23 >>= 1
        if include_dp:
            for sub in range(5):
                buf.append(0xB0 + sub)
            active = bytes(buf)
            while len(buf) < 1728:
                buf.append(0)
        else:
            for i in range(4):
                buf.extend((0xFB, 4 + i))
            buf.extend((0xF8, 0xC1))  # RET
            active = bytes(buf)
            while len(buf) < 1728:
                buf.extend((0xF8, 0xC0))  # 2xNOP -> 1,728 B
        return active, bytes(buf), ld8, ld64, len(buf)

    h_bytes, h_padded, h_ld8, h_ld64, h_st8 = emit_mulfree(True)
    c_bytes, c_padded, c_ld8, c_ld64, c_st8 = emit_mulfree(False)
    tile32_buf = bytearray()
    tile_ld8 = 0
    tile_st8 = 0
    for _copy in range(32):
        for k in range(EXPECTED_HOT_BYTES):
            tile32_buf.append(h_padded[k])
            tile_ld8 += 1
            tile_st8 += 1
    tile32 = bytes(tile32_buf)
    total_ld8 = h_ld8 + c_ld8 + tile_ld8
    total_st8 = h_st8 + c_st8 + tile_st8
    hot_sha = hashlib.sha256(h_bytes).hexdigest()
    cold_sha = hashlib.sha256(c_bytes).hexdigest()
    cold_pad_sha = hashlib.sha256(c_padded).hexdigest()
    if (
        len(h_bytes) != EXPECTED_HOT_BYTES
        or len(c_bytes) != EXPECTED_COLD_BYTES
        or len(c_padded) != EXPECTED_COLD_PADDED_BYTES
        or len(h_padded) != 1728
        or hot_sha != EXPECTED_HOT_SHA256
        or cold_sha != EXPECTED_COLD_SHA256
        or cold_pad_sha != EXPECTED_COLD_PADDED_SHA256
        or (h_ld8 + c_ld8) != 20
        or total_ld8 != 54772
        or (h_ld64 + c_ld64) != 48
        or total_st8 != 58208
    ):
        raise ValueError("Offline Phase-0a EmitEvalStepF / TILE32 audit mismatch")

    # Static 1-to-1 structural record bijection check (offline format check, NOT runtime execution)
    def audit_static_records(raw, exp_load, exp_mov, exp_imm, exp_rot, exp_not1, exp_ret, exp_nop):
        cnt = {"load256": 0, "mov64": 0, "imm64": 0, "rot64": 0, "not1": 0, "ret": 0, "nop": 0}
        pos = 0
        n = len(raw)
        while pos < n:
            op = raw[pos]
            pos += 1
            if op <= 0xB4:
                cnt["load256"] += 1
            elif op == 0xF8:
                b1 = raw[pos]
                pos += 1
                if b1 <= 0x7F:
                    cnt["load256"] += 1
                elif b1 <= 0xBF:
                    cnt["not1"] += 1
                elif b1 == 0xC0:
                    cnt["nop"] += 1
                elif b1 == 0xC1:
                    cnt["ret"] += 1
                else:
                    raise ValueError(f"Unexpected 0xF8 record 0x{b1:02x}")
            elif op == 0xFA:
                if raw[pos] >= 125:
                    raise ValueError("Invalid MOV_WA_D record")
                pos += 1
                cnt["mov64"] += 1
            elif op == 0xFB:
                if raw[pos] > 8:
                    raise ValueError("Invalid MOV_ARG_RET record")
                pos += 1
                cnt["mov64"] += 1
            elif op == 0xFC:
                arg = struct.unpack_from("<H", raw, pos)[0]
                pos += 2
                if ((arg >> 11) & 7) >= 5 or ((arg >> 6) & 31) >= 25:
                    raise ValueError("Invalid ROT_D_B record")
                cnt["rot64"] += 1
            elif op == 0xFD:
                pos += 1
                cnt["not1"] += 1
            elif op == 0xFF:
                if raw[pos] != 55 or struct.unpack_from("<Q", raw, pos + 1)[0] != 6:
                    raise ValueError("Invalid LOAD_IMM64 record")
                pos += 9
                cnt["imm64"] += 1
            else:
                raise ValueError(f"Illegal static record lead byte 0x{op:02x}")
        if (
            cnt["load256"] != exp_load
            or cnt["mov64"] != exp_mov
            or cnt["imm64"] != exp_imm
            or cnt["rot64"] != exp_rot
            or cnt["not1"] != exp_not1
            or cnt["ret"] != exp_ret
            or cnt["nop"] != exp_nop
        ):
            raise ValueError(f"Static record bijection mismatch: {cnt}")

    audit_static_records(h_bytes, 1544, 21, 1, 5, 9, 0, 0)
    audit_static_records(c_bytes, 1539, 29, 1, 5, 9, 1, 0)
    audit_static_records(c_padded, 1539, 29, 1, 5, 9, 1, 2)

    # Verify exact 4 structured 256-bit prologue/epilogue words (LOOP_BEGIN = 0xF8 0xC4, BR_IF_LOOP = 0xF8 0xC3)
    w256_specs = (
        (
            "SUB_PROLOGUE_W256",
            (0x03FB02FB01FB00FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8),
            [("MOV_AR", 0), ("MOV_AR", 1), ("MOV_AR", 2), ("MOV_AR", 3)] + [("NOP",)] * 12,
        ),
        (
            "SUB_EPILOGUE_W256",
            (0x07FB06FB05FB04FB, 0xC0F8C0F8C0F8C1F8, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8),
            [("MOV_AR", 4), ("MOV_AR", 5), ("MOV_AR", 6), ("MOV_AR", 7), ("RET",)] + [("NOP",)] * 11,
        ),
        (
            "BATCH_PROLOGUE_W256",
            (0x03FB02FB01FB00FB, 0xC0F8C0F8C4F808FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8),
            [("MOV_AR", 0), ("MOV_AR", 1), ("MOV_AR", 2), ("MOV_AR", 3), ("MOV_AR", 8), ("LOOP_BEGIN",)] + [("NOP",)] * 10,
        ),
        (
            "BATCH_EPILOGUE_W256",
            (0x05FB04FBC3F8C2F8, 0xC0F8C1F807FB06FB, 0xC0F8C0F8C0F8C0F8, 0xC0F8C0F8C0F8C0F8),
            [("LUT_LO0",), ("BR_IF_LOOP",), ("MOV_AR", 4), ("MOV_AR", 5), ("MOV_AR", 6), ("MOV_AR", 7), ("RET",)] + [("NOP",)] * 9,
        ),
    )
    for name, limbs, exp_ops in w256_specs:
        raw = struct.pack("<4Q", *limbs)
        dec = []
        p = 0
        while p < len(raw):
            op = raw[p]
            p += 1
            if op == 0xFB:
                dec.append(("MOV_AR", raw[p]))
                p += 1
            elif op == 0xF8:
                b1 = raw[p]
                p += 1
                if b1 == 0xC0:
                    dec.append(("NOP",))
                elif b1 == 0xC1:
                    dec.append(("RET",))
                elif b1 == 0xC2:
                    dec.append(("LUT_LO0",))
                elif b1 == 0xC3:
                    dec.append(("BR_IF_LOOP",))
                elif b1 == 0xC4:
                    dec.append(("LOOP_BEGIN",))
                else:
                    raise ValueError(f"Unexpected 0xF8 sub-op {b1:#x} in {name}")
            else:
                raise ValueError(f"Unexpected op {op:#x} in {name}")
        if dec != exp_ops:
            raise ValueError(f"Structured prologue/epilogue mismatch in {name}: {dec}")

    if tile32 != h_bytes * 32 or len(tile32) != 54752 or len(tile32) % 32 != 0 or (len(tile32) // 32) != 1711:
        raise ValueError("TILE32 alignment mismatch")
    tile_words = [tile32[32 * j : 32 * (j + 1)] for j in range(1711)]
    tiled_64 = b"".join(tile_words[j] for _ in range(2) for j in range(1711))
    if tiled_64 != h_bytes * 64:
        raise ValueError("TILE32 256-bit word tiling reconstruction mismatch")

    # Verify non-overlapping Stage-A STATIC_CODE_OUT word boundaries & Stage-B Harvard peak memory
    w_cold_out = 0x8000
    w_cold_end = w_cold_out + 54
    w_sub_base = w_cold_end
    w_sub_body_words = (1 << 15) * 1711
    w_sub_epi = w_sub_base + 1 + w_sub_body_words
    w_batch_base = w_sub_epi + 1
    w_batch_body_words = (1 << 26) * 1711
    w_batch_epi = w_batch_base + 1 + w_batch_body_words
    w_total_end = w_batch_epi + 1
    n_code_words_tot = 54 + (1 + w_sub_body_words + 1) + (1 + w_batch_body_words + 1)
    if (
        w_cold_end != 0x8036
        or w_sub_epi != 0x03580037
        or w_batch_base != 0x03580038
        or w_batch_epi != 0x1ABF580039
        or w_total_end != 0x1ABF58003A
        or (w_total_end - w_cold_out) != n_code_words_tot
        or n_code_words_tot != 114879332410
    ):
        raise ValueError("Stage-A STATIC_CODE_OUT word-boundary audit failed")

    offline_peak = w_total_end * 32
    online_data = (1 << 30) * 32 + (1 << 20)  # 32 GiB KECCAK_LUT30 + 1 MiB checked i32 linear memory
    online_code = 65536 + n_code_words_tot * 32
    online_peak = online_data + online_code
    peak_mem = max(offline_peak, online_peak)
    if (
        offline_peak != 3676139685696
        or online_peak != 3710499489600
        or peak_mem != 3710499489600
        or math.log2(peak_mem) >= 41.7548
    ):
        raise ValueError(f"Harvard peak memory audit failed: {peak_mem}")
    return hot_sha, peak_mem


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
            bkt = (y >> 5) & 0x1F  # 32 buckets for 9-bit tags -> exercises real linear-probing collisions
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
    verify_structured_batch_static()
    hot_sha, peak_ram = verify_offline_static_codegen()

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
            # Verify 8-step chained in-place W_A[0..3] execution of static-lowered EvalStepF_Hot
            wa_chain = [cur_words[0], cur_words[1], cur_words[2], cur_words[3]] + [0] * 21
            chain_cur = seed_bytes
            chain_nz = 1
            for _cs in range(8):
                ref_d = hashlib.sha3_256(chain_cur).digest()
                got_d, chain_nz = eval_step_f_static_lowered(wa_chain, all_nz=chain_nz, include_dp=True, audit_counts=True)
                if got_d != ref_d:
                    raise ValueError("Chained static-lowered EvalStepF_Hot parity mismatch")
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
                wa_a0 = list(struct.unpack("<4Q", ma)) + [0] * 21
                fa0, nza0 = eval_step_f_static_lowered(wa_a0, all_nz=0, include_dp=True)
                if fa0 != da or nza0 != 0:
                    raise ValueError("Static-lowered hot all_nz=0 monotonicity failed")
            if idx < 8:
                dirty_wa_a = [0xAAAAAAAAAAAAAAAA] * 25
                dirty_wa_b = [0x5555555555555555] * 25
                dirty_b_a = [0xF0F0F0F0F0F0F0F0] * 25
                dirty_b_b = [0x0F0F0F0F0F0F0F0F] * 25
                dirty_d_a = [0xCCCCCCCCCCCCCCCC] * 5
                dirty_d_b = [0x3333333333333333] * 5
                ca, _ = eval_step_f_static_lowered(
                    dirty_wa_a, x_in=struct.unpack("<4Q", ma), all_nz=1, include_dp=False,
                    init_b=dirty_b_a, init_d=dirty_d_a, init_c4=0xDEAD, init_c_prev=31, init_nz=[1, 1, 1, 1],
                    audit_counts=(idx == 0),
                )
                cb, _ = eval_step_f_static_lowered(
                    dirty_wa_b, x_in=struct.unpack("<4Q", mb), all_nz=1, include_dp=False,
                    init_b=dirty_b_b, init_d=dirty_d_b, init_c4=0xBEEF, init_c_prev=21, init_nz=[1, 0, 1, 0],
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
            sha_h = bytes.fromhex(hot_sha)
            obs.update({
                "hot_image_bytes": EXPECTED_HOT_BYTES,
                "cold_image_bytes": EXPECTED_COLD_BYTES,
                "load256_hot": 1544,
                "load256_cold": 1539,
                "rot64_per_step": 5,
                "not1_per_step": 9,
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
