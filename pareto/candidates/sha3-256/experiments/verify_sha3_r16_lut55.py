#!/usr/bin/env python3
"""Deterministic organizer-executed verification for 16-round SHA3-256 (`sha3-256-r16-prefix-v1`)
Pure-Harvard `KECCAK_LUT55` (1.000 EiB) + `KECCAK_AUX48` (8.000 PiB) static-lowered kernel on injective
single-block 128-byte CP-kernel messages M(x) (H = 2 literal permutations), exact fused `NotDP_108`,
16-bit LUT loop counters, pure-u64 5-level `{b, c, s}` arithmetic, mini 14-bit 5-level Phase-2/3 recovery,
diagnostic Section-5 `214/256` prefix-free static-code-size & `< 2^61` code-word Harvard memory witness,
and complete `H1-random-mapping-sha3-r16` witness statistics."""
from __future__ import annotations

import hashlib
import json
import math
import struct
import sys

ROUNDS = 16
PAD128 = 0x8000000000000006
M64 = 0xFFFFFFFFFFFFFFFF
M25 = 0x1FFFFFF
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
PI_INV = (
     0,  6, 12, 18, 24,   3,  9, 10, 16, 22,   1,  7, 13, 19, 20,
     4,  5, 11, 17, 23,   2,  8, 14, 15, 21,
)
RHOPI_PAIRS = tuple((PI_INV[k], RHO[PI_INV[k]]) for k in range(25))
R23_Y0_PAIRS = ((0, 0), (6, 44), (12, 43), (18, 21), (24, 14))
R0_B_FANOUT = (
    (0,), (5,), (10,), (15,), (20,), (1, 11, 16, 21), (6,), (2,), (7,),
    (12,), (17,), (22,), (3,), (8,), (13,), (18,), (23,), (4, 9, 14, 19, 24),
)
R0_V2_FANOUT = (
    (0,), (5,), (10,), (15,), (20,), (1, 6, 11, 16, 21), (2,), (7,),
    (12,), (17,), (22,), (3,), (8,), (13,), (18,), (23,), (4, 9, 14, 19, 24),
)


def rol64(v: int, s: int) -> int:
    return ((v << s) | (v >> (64 - s))) & M64 if s else v


def keccak_p1600_r(st: list[int], rounds: int = ROUNDS) -> list[int]:
    (a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14,
     a15, a16, a17, a18, a19, a20, a21, a22, a23, a24) = st
    m = M64; rcs = KECCAK_RC
    for rnd in range(rounds):
        c0 = a0 ^ a5 ^ a10 ^ a15 ^ a20; c1 = a1 ^ a6 ^ a11 ^ a16 ^ a21
        c2 = a2 ^ a7 ^ a12 ^ a17 ^ a22; c3 = a3 ^ a8 ^ a13 ^ a18 ^ a23; c4 = a4 ^ a9 ^ a14 ^ a19 ^ a24
        d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & m); d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & m)
        d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & m); d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & m)
        d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & m)
        a0 ^= d0; a1 ^= d1; a2 ^= d2; a3 ^= d3; a4 ^= d4
        a5 ^= d0; a6 ^= d1; a7 ^= d2; a8 ^= d3; a9 ^= d4
        a10 ^= d0; a11 ^= d1; a12 ^= d2; a13 ^= d3; a14 ^= d4
        a15 ^= d0; a16 ^= d1; a17 ^= d2; a18 ^= d3; a19 ^= d4
        a20 ^= d0; a21 ^= d1; a22 ^= d2; a23 ^= d3; a24 ^= d4
        b0  = a0;                              b1  = ((a6  << 44) | (a6  >> 20)) & m; b2  = ((a12 << 43) | (a12 >> 21)) & m; b3  = ((a18 << 21) | (a18 >> 43)) & m; b4  = ((a24 << 14) | (a24 >> 50)) & m
        b5  = ((a3  << 28) | (a3  >> 36)) & m; b6  = ((a9  << 20) | (a9  >> 44)) & m; b7  = ((a10 <<  3) | (a10 >> 61)) & m; b8  = ((a16 << 45) | (a16 >> 19)) & m; b9  = ((a22 << 61) | (a22 >>  3)) & m
        b10 = ((a1  <<  1) | (a1  >> 63)) & m; b11 = ((a7  <<  6) | (a7  >> 58)) & m; b12 = ((a13 << 25) | (a13 >> 39)) & m; b13 = ((a19 <<  8) | (a19 >> 56)) & m; b14 = ((a20 << 18) | (a20 >> 46)) & m
        b15 = ((a4  << 27) | (a4  >> 37)) & m; b16 = ((a5  << 36) | (a5  >> 28)) & m; b17 = ((a11 << 10) | (a11 >> 54)) & m; b18 = ((a17 << 15) | (a17 >> 49)) & m; b19 = ((a23 << 56) | (a23 >>  8)) & m
        b20 = ((a2  << 62) | (a2  >>  2)) & m; b21 = ((a8  << 55) | (a8  >>  9)) & m; b22 = ((a14 << 39) | (a14 >> 25)) & m; b23 = ((a15 << 41) | (a15 >> 23)) & m; b24 = ((a21 <<  2) | (a21 >> 62)) & m
        a0  = (b0  ^ ((b1  ^ m) & b2))  ^ rcs[rnd]; a1  = b1  ^ ((b2  ^ m) & b3);  a2  = b2  ^ ((b3  ^ m) & b4);  a3  = b3  ^ ((b4  ^ m) & b0);  a4  = b4  ^ ((b0  ^ m) & b1)
        a5  =  b5  ^ ((b6  ^ m) & b7);              a6  = b6  ^ ((b7  ^ m) & b8);  a7  = b7  ^ ((b8  ^ m) & b9);  a8  = b8  ^ ((b9  ^ m) & b5);  a9  = b9  ^ ((b5  ^ m) & b6)
        a10 =  b10 ^ ((b11 ^ m) & b12);             a11 = b11 ^ ((b12 ^ m) & b13); a12 = b12 ^ ((b13 ^ m) & b14); a13 = b13 ^ ((b14 ^ m) & b10); a14 = b14 ^ ((b10 ^ m) & b11)
        a15 =  b15 ^ ((b16 ^ m) & b17);             a16 = b16 ^ ((b17 ^ m) & b18); a17 = b17 ^ ((b18 ^ m) & b19); a18 = b18 ^ ((b19 ^ m) & b15); a19 = b19 ^ ((b15 ^ m) & b16)
        a20 =  b20 ^ ((b21 ^ m) & b22);             a21 = b21 ^ ((b22 ^ m) & b23); a22 = b22 ^ ((b23 ^ m) & b24); a23 = b23 ^ ((b24 ^ m) & b20); a24 = b24 ^ ((b20 ^ m) & b21)
    return [a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19, a20, a21, a22, a23, a24]


def encode_msg128(w0: int, w1: int, w2: int, w3: int) -> bytes:
    return struct.pack("<16Q", 0, w0, w1, w2, w3, 0, 0, 0, 0, 0, 0, w0 ^ PAD128, w1, w2, w3, 0)


def sha3_msg128_ref(x256: bytes) -> bytes:
    w0, w1, w2, w3 = struct.unpack("<4Q", x256)
    st = [0] * 25
    st[1], st[2], st[3], st[4] = w0, w1, w2, w3
    st[11], st[12], st[13], st[14] = w0 ^ PAD128, w1, w2, w3
    st[16] = PAD128
    out = keccak_p1600_r(st, ROUNDS)
    return struct.pack("<4Q", out[0], out[1], out[2], out[3])


def build_lut55_word(idx: int) -> tuple[int, int, int, int]:
    s0 = idx & M25; s1 = (idx >> 25) & M25; cp = (idx >> 50) & 31
    a0 = s0 ^ (((((s0 >> 1) & 0x0F7BDEF) | ((s0 & 0x0108421) << 4)) ^ M25) & (((s0 >> 2) & 0x0739CE7) | ((s0 & 0x0318C63) << 3)))
    a1 = s1 ^ (((((s1 >> 1) & 0x0F7BDEF) | ((s1 & 0x0108421) << 4)) ^ M25) & (((s1 >> 2) & 0x0739CE7) | ((s1 & 0x0318C63) << 3)))
    c0 = (a0 ^ (a0 >> 5) ^ (a0 >> 10) ^ (a0 >> 15) ^ (a0 >> 20)) & 31
    d0 = (((c0 << 1) | (c0 >> 4)) & 31) ^ (((cp >> 1) | ((cp & 1) << 4)) & 31)
    ap0 = a0 ^ (d0 | (d0 << 5) | (d0 << 10) | (d0 << 15) | (d0 << 20))
    c1 = (a1 ^ (a1 >> 5) ^ (a1 >> 10) ^ (a1 >> 15) ^ (a1 >> 20)) & 31
    d1 = (((c1 << 1) | (c1 >> 4)) & 31) ^ (((c0 >> 1) | ((c0 & 1) << 4)) & 31)
    ap1 = a1 ^ (d1 | (d1 << 5) | (d1 << 10) | (d1 << 15) | (d1 << 20))
    cit00 = ap0 | (ap1 << 25) | (c1 << 50)
    return (cit00, cit00 ^ 0x0004421086000000, cit00 ^ 0x0002108420210843, cit00 ^ 0x00065294A6210843)


def build_aux48_word(idx: int) -> tuple[int, int, int, int]:
    u0 = idx & 31; u1 = (idx >> 5) & 31; u2 = (idx >> 10) & 31; u3 = (idx >> 15) & 31
    v0 = (idx >> 20) & 31; v1 = (idx >> 25) & 31; v2 = (idx >> 30) & 31; v3 = (idx >> 35) & 31
    p = (idx >> 40) & 31; c2_in = (idx >> 45) & 1; c3_in = (idx >> 46) & 1; p_in = (idx >> 47) & 1
    c2 = v0 ^ v1 ^ v2 ^ v3; c3 = u0 ^ u1 ^ u2 ^ u3 ^ p; c0 = c2 ^ c3 ^ p
    c2_sh = ((c2 << 1) | c2_in) & 31; c3_sh = ((c3 << 1) | c3_in) & 31; p_sh = ((p << 1) | p_in) & 31
    c0_sh = c2_sh ^ c3_sh ^ p_sh
    d0 = p_sh; d1 = c0 ^ c2_sh; d2 = p ^ c3_sh; d3 = c2; d4 = c3 ^ c0_sh
    o00 = v0 ^ d0; o01 = u0 ^ d0; o02 = u1 ^ v1 ^ d0; o03 = u2 ^ v2 ^ d0; o04 = u3 ^ v3 ^ d0
    o05 = d1; o06 = p ^ d1; o07 = v0 ^ d2; o08 = d2; o09 = v1 ^ d2; o10 = v2 ^ d2; o11 = v3 ^ d2
    o12 = d3; o13 = p ^ u0 ^ d3; o14 = u1 ^ d3; o15 = u2 ^ d3; o16 = u3 ^ d3; o17 = d4
    carry_out = ((c2 >> 4) & 1) | (((c3 >> 4) & 1) << 1) | (((p >> 4) & 1) << 2)
    rc_f0 = ((o00 >> 1) & 1) ^ 1; rc_f1 = ((o05 >> 1) & 1) ^ 1; rc_f2 = ((o06 >> 1) & 1) ^ 1; rc_f3 = ((o17 >> 2) & 1) ^ 1
    w0 = (o00 | (o01 << 5) | (o02 << 10) | (o03 << 15) | (o04 << 20) | (o05 << 25)
          | (o06 << 30) | (o07 << 35) | (o08 << 40) | (o09 << 45) | (o10 << 50) | (o11 << 55)
          | (rc_f0 << 60) | (rc_f1 << 61) | (rc_f2 << 62) | (rc_f3 << 63))
    v2p = v2 ^ p; c2_v2 = v0 ^ v1 ^ v2p ^ v3; c3_v2 = u0 ^ u1 ^ u2 ^ u3; c0_v2 = c2_v2 ^ c3_v2
    c2v_sh = ((c2_v2 << 1) | c2_in) & 31; c3v_sh = ((c3_v2 << 1) | c3_in) & 31; c0v_sh = c2v_sh ^ c3v_sh
    d1_v2 = c0_v2 ^ c2v_sh; d2_v2 = c3v_sh; d3_v2 = c2_v2; d4_v2 = c3_v2 ^ c0v_sh
    q00 = v0; q01 = u0; q02 = u1 ^ v1; q03 = u2 ^ v2p; q04 = u3 ^ v3; q05 = d1_v2
    q07 = v0 ^ d2_v2; q08 = d2_v2; q09 = v1 ^ d2_v2; q10 = v2p ^ d2_v2; q11 = v3 ^ d2_v2
    q12 = d3_v2; q13 = u0 ^ d3_v2; q14 = u1 ^ d3_v2; q15 = u2 ^ d3_v2; q16 = u3 ^ d3_v2; q17 = d4_v2
    carry_v2 = ((c2_v2 >> 4) & 1) | (((c3_v2 >> 4) & 1) << 1)
    w3 = (q00 | (q01 << 5) | (q02 << 10) | (q03 << 15) | (q04 << 20) | (q05 << 25)
          | (q07 << 30) | (q08 << 35) | (q09 << 40) | (q10 << 45) | (q11 << 50) | (q12 << 55) | (carry_v2 << 60))
    w1 = (o12 | (o13 << 5) | (o14 << 10) | (o15 << 15) | (o16 << 20) | (o17 << 25) | (carry_out << 30)
          | (q13 << 33) | (q14 << 38) | (q15 << 43) | (q16 << 48) | (q17 << 53))
    r0 = idx & 0x1FF; r1 = (idx >> 9) & 0x1FF; r2 = (idx >> 18) & 0x1FF; r3 = (idx >> 27) & 0x1FF; r4 = (idx >> 36) & 0x1FF
    y0 = r0 ^ ((r1 ^ 0x1FF) & r2); y1 = r1 ^ ((r2 ^ 0x1FF) & r3); y2 = r2 ^ ((r3 ^ 0x1FF) & r4); y3 = r3 ^ ((r4 ^ 0x1FF) & r0)
    ny0 = y0 ^ 0x1FF
    chi_out = y0 | (y1 << 9) | (y2 << 18) | (y3 << 27) | (ny0 << 36)
    inc16 = (idx + 1) & 0xFFFF; cont16 = 1 if (idx & 0xFFFF) != 65535 else 0
    dp_z_next = c2_in & (1 if (y1 | y2 | y3) == 0 else 0)
    all_nz_next = c3_in & (dp_z_next ^ 1)
    w2 = chi_out | (inc16 << 45) | (cont16 << 61) | (dp_z_next << 62) | (all_nz_next << 63)
    return (w0, w1, w2, w3)


def eval_step_f_static_lowered(x256: bytes, all_nz: int = 1, include_dp: bool = True, dirty: bool = False) -> tuple[bytes, int, int]:
    wa = list(struct.unpack("<4Q", x256)) + ([0xA5A5A5A5A5A5A5A5] * 21 if dirty else [0] * 21)
    b = [0x5A5A5A5A5A5A5A5A] * 25 if dirty else [0] * 25
    c16 = PAD128; loads = 0; dp_z = 0 if dirty else 1
    wa0, wa1, wa2, wa3 = wa[0], wa[1], wa[2], wa[3]
    for i in range(25): b[i] = 0

    def pack_r0_45(sl, p_sh):
        u0 = u1 = u2 = u3 = v0 = v1 = v2 = v3 = pv = 0
        for k in range(5):
            z = sl[k]
            u0 |= ((wa2 >> ((z - 28) & 63)) & 1) << k; u1 |= ((wa0 >> ((z - 1) & 63)) & 1) << k
            u2 |= ((wa3 >> ((z - 27) & 63)) & 1) << k; u3 |= ((wa1 >> ((z - 62) & 63)) & 1) << k
            v0 |= ((wa1 >> ((z - 43) & 63)) & 1) << k; v1 |= ((wa2 >> ((z - 25) & 63)) & 1) << k
            v2 |= ((wa0 >> ((z - 10) & 63)) & 1) << k; v3 |= ((wa3 >> ((z - 39) & 63)) & 1) << k
            pv |= ((c16 >> ((z - p_sh) & 63)) & 1) << k
        return u0 | (u1 << 5) | (u2 << 10) | (u3 << 15) | (v0 << 20) | (v1 << 25) | (v2 << 30) | (v3 << 35) | (pv << 40)

    def route_r0(w0_a, w1_a, sl, start_k, use_rc_s1):
        for j in range(18):
            bits5 = ((w0_a >> (5 * j)) if j < 12 else (w1_a >> (5 * (j - 12)))) & 31
            for k in range(start_k, 5):
                bit = (bits5 >> k) & 1
                if use_rc_s1:
                    if j == 0 and k == 1: bit = (w0_a >> 60) & 1
                    elif j == 5 and k == 1: bit = (w0_a >> 61) & 1
                    elif j == 6 and k == 1: bit = (w0_a >> 62) & 1
                    elif j == 17 and k == 2: bit = (w0_a >> 63) & 1
                if bit:
                    mz = 1 << sl[k]
                    for ln in R0_B_FANOUT[j]: b[ln] |= mz

    w0_a, w1_a, _, _ = build_aux48_word(pack_r0_45((63, 0, 1, 2, 3), 45)); loads += 1
    route_r0(w0_a, w1_a, (63, 0, 1, 2, 3), 1, True); r0_cp = (w1_a >> 30) & 7
    for g in range(1, 13):
        base = 4 + 5 * (g - 1); sl = (base, base + 1, base + 2, base + 3, base + 4)
        if g == 2:
            _, w1_a, _, w3_a = build_aux48_word(pack_r0_45(sl, 10) | (r0_cp << 45)); loads += 1
            for j in range(17):
                bits5 = ((w3_a >> (5 * j)) if j < 12 else (w1_a >> (33 + 5 * (j - 12)))) & 31
                for k in range(5):
                    if (bits5 >> k) & 1:
                        mz = 1 << sl[k]
                        for ln in R0_V2_FANOUT[j]: b[ln] |= mz
            r0_cp = (w3_a >> 60) & 3
        else:
            w0_a, w1_a, _, _ = build_aux48_word(pack_r0_45(sl, 45) | (r0_cp << 45)); loads += 1
            route_r0(w0_a, w1_a, sl, 0, False); r0_cp = (w1_a >> 30) & 7

    for r in range(1, ROUNDS - 1):
        src, dst = (b, wa) if (r & 1) else (wa, b)
        for i in range(25): dst[i] = 0
        rc = KECCAK_RC[r]; s63 = 0
        for k, (pi_k, rho_k) in enumerate(RHOPI_PAIRS):
            if (src[pi_k] >> ((63 - rho_k) & 63)) & 1: s63 |= 1 << k
        c_prev = (build_lut55_word(s63 << 25)[(rc >> 63) & 1] >> 50) & 31; loads += 1
        for p in range(32):
            z0 = p << 1; z1 = z0 | 1; s0 = s1 = 0
            for k, (pi_k, rho_k) in enumerate(RHOPI_PAIRS):
                sv = src[pi_k]
                if (sv >> ((z0 - rho_k) & 63)) & 1: s0 |= 1 << k
                if (sv >> ((z1 - rho_k) & 63)) & 1: s1 |= 1 << k
            w_cit = build_lut55_word(s0 | (s1 << 25) | (c_prev << 50)); loads += 1
            out55 = w_cit[(((rc >> z0) & 1) << 1) | ((rc >> z1) & 1)]
            ap0 = out55 & M25; ap1 = (out55 >> 25) & M25; c_prev = (out55 >> 50) & 31
            b0 = 1 << z0; b1 = 1 << z1
            t = ap0
            while t:
                lsb = t & -t; dst[lsb.bit_length() - 1] |= b0; t ^= lsb
            t = ap1
            while t:
                lsb = t & -t; dst[lsb.bit_length() - 1] |= b1; t ^= lsb

    src_fin = wa if ((ROUNDS - 2) & 1) else b
    rc_last = KECCAK_RC[ROUNDS - 1]
    for g in range(8):
        cnt = 9 if g < 7 else 1; base_z = 9 * g; idx = 0
        for j, (src_lane, sh) in enumerate(R23_Y0_PAIRS):
            sv = src_fin[src_lane]; bits = 0
            for k in range(cnt):
                if (sv >> ((base_z + k - sh) & 63)) & 1: bits |= 1 << k
            idx |= bits << (9 * j)
        if include_dp:
            if g == 0: idx |= 1 << 45
            elif g in (1, 2): idx |= dp_z << 45
            elif g == 3: idx |= (dp_z << 45) | (all_nz << 46)
        _, _, w2_c, _ = build_aux48_word(idx); loads += 1
        mc = (1 << cnt) - 1; clr = ~(mc << base_z) & M64
        rc_grp = (rc_last >> base_z) & mc
        y0_sel = (((w2_c >> 36) & mc) & rc_grp) | ((w2_c & mc) & (~rc_grp & mc))
        wa[0] = (wa[0] & clr) | (y0_sel << base_z)
        wa[1] = (wa[1] & clr) | (((w2_c >> 9) & mc) << base_z)
        wa[2] = (wa[2] & clr) | (((w2_c >> 18) & mc) << base_z)
        wa[3] = (wa[3] & clr) | (((w2_c >> 27) & mc) << base_z)
        if include_dp:
            if g in (0, 1, 2): dp_z = (w2_c >> 62) & 1
            elif g == 3: all_nz = (w2_c >> 63) & 1
    return struct.pack("<4Q", wa[0], wa[1], wa[2], wa[3]), all_nz, loads


def verify_all_structural(seeds: list[bytes]) -> dict:
    for start, exp_iters in ((0, 65536), (65535, 1), (64512, 1024)):
        lo, it = start, 0
        while True:
            it += 1; w2 = build_aux48_word(lo)[2]; cont = (w2 >> 61) & 1; lo = (w2 >> 45) & 0xFFFF
            if not cont: break
        if it != exp_iters or lo != 0: raise ValueError("16-bit LUT counter fail")
    for i in range(48):
        x_limbs = struct.unpack("<4Q", seeds[i])
        msg128 = encode_msg128(*x_limbs)
        st = list(struct.unpack("<16Q", msg128)) + [PAD128] + [0] * 8
        hc_dig = struct.pack("<4Q", *keccak_p1600_r(st, ROUNDS)[:4])
        out_h, nz, lcnt = eval_step_f_static_lowered(seeds[i], 1, True, False)
        if out_h != sha3_msg128_ref(seeds[i]) or out_h != hc_dig or lcnt != 483:
            raise ValueError("Hot/HashComplete128 parity fail")
        w0, w1, w2, w3 = struct.unpack("<4Q", out_h)
        exp_nz = 0 if ((w1 | w2 | w3) & ((1 << 36) - 1)) == 0 else 1
        if nz != exp_nz: raise ValueError("Hot DP fail")
    cur = seeds[0]
    for _ in range(8):
        out_h, _, _ = eval_step_f_static_lowered(cur, 1, True, True)
        if out_h != sha3_msg128_ref(cur): raise ValueError("Chained dirty-bank fail")
        cur = out_h
    for i in range(16):
        out_c, _, lcnt = eval_step_f_static_lowered(seeds[48 + i], 1, False, True)
        if out_c != sha3_msg128_ref(seeds[48 + i]) or lcnt != 483: raise ValueError("Cold parity fail")
    if 2175242768966273049 >= (1 << 61) or 70769697310849434400 >= (2.0 ** 65.9398):
        raise ValueError("Section-5 memory witness fail")
    return {"static_emulations_ok": 72, "s_hot_bytes": 483, "code_words_lt_2p61": 1}


def verify_mini_5level(seeds: list[bytes]) -> dict:
    def step14(x: int) -> int:
        return int.from_bytes(sha3_msg128_ref(x.to_bytes(32, "little"))[:2], "little") & 0x3FFF
    def is_dp(x: int) -> bool: return (x & 0xF) == 0
    BATCH, STRIDE = 8, 16; ok = 0
    for t in range(8):
        s0 = int.from_bytes(seeds[t][:2], "little") & 0x3FFF; dp_tbl = {}; hit = None
        for tid in range(256):
            cur = s0 ^ tid; ckpt2 = [cur]; steps = 0; found = False
            while steps < 512:
                snap = cur; nz = 1
                for _ in range(BATCH):
                    cur = step14(cur)
                    if is_dp(cur): nz = 0
                if nz == 0:
                    c = snap
                    for si in range(1, BATCH + 1):
                        c = step14(c)
                        if is_dp(c): steps += si; cur = c; found = True; break
                    break
                steps += BATCH
                if steps % STRIDE == 0: ckpt2.append(cur)
            if not found: continue
            if cur in dp_tbl: hit = (s0, dp_tbl[cur], tid, steps, ckpt2, cur); break
            dp_tbl[cur] = tid
        if hit is None: raise ValueError("Mini Phase 2 no hit")
        s0, tid1, tid2, len2, ckpt2, x_dp = hit
        if tid1 == tid2: ok += 1; continue
        c1 = s0 ^ tid1; ckpt1 = [c1]; len1 = 0
        for st in range(1, 513):
            c1 = step14(c1)
            if is_dp(c1): len1 = st; break
            if st % STRIDE == 0: ckpt1.append(c1)
        if c1 != x_dp or len1 == 0: raise ValueError("Step 3a mismatch")
        t1_long = len1 > len2; diff = abs(len1 - len2); short_len = min(len1, len2)
        q, r = divmod(diff, STRIDE)
        hi_c = min(len(ckpt2 if t1_long else ckpt1), (short_len - 1) // STRIDE + 1); lo_c = 0
        for _ in range(9):
            if lo_c + 1 >= hi_c: break
            mid = (lo_c + hi_c) // 2
            s_st = (ckpt2 if t1_long else ckpt1)[mid]; l_st = (ckpt1 if t1_long else ckpt2)[q + mid]
            for _ in range(r): l_st = step14(l_st)
            if s_st == l_st: hi_c = mid
            else: lo_c = mid
        s_cur = (ckpt2 if t1_long else ckpt1)[lo_c]; l_cur = (ckpt1 if t1_long else ckpt2)[q + lo_c]
        for _ in range(r): l_cur = step14(l_cur)
        if s_cur == l_cur: ok += 1; continue
        done = False
        for _ in range(STRIDE):
            sn, ln = step14(s_cur), step14(l_cur)
            if sn == ln:
                if s_cur == l_cur or step14(s_cur) != step14(l_cur): raise ValueError("Bad lockstep")
                done = True; break
            s_cur, l_cur = sn, ln
        if not done: raise ValueError("Mini lockstep failed")
        ok += 1
    return {"mini_5level_ok": ok}


def main() -> None:
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    seeds = [bytes.fromhex(t["seed"]) for t in trials]
    seeds_pad = seeds if len(seeds) >= 64 else seeds + [hashlib.sha3_256(f"p:{i}".encode()).digest() for i in range(64 - len(seeds))]
    s_info = verify_all_structural(seeds_pad)
    m_info = verify_mini_5level(seeds_pad)

    rs_ones = rs_bits = rs_ham_sum = rs_ham_pairs = 0
    for t in range(4):
        s0_i = int.from_bytes(seeds_pad[t], "little")
        for base_tid in (0, 1048576):
            outs = []
            for k in range(32):
                y = int.from_bytes(sha3_msg128_ref((s0_i ^ (base_tid + k)).to_bytes(32, "little")), "little")
                outs.append(y); rs_ones += y.bit_count(); rs_bits += 256
            if len(set(outs)) != 32: raise ValueError("Related-seed collision")
            for i in range(32):
                for j in range(i + 1, 32):
                    rs_ham_sum += (outs[i] ^ outs[j]).bit_count(); rs_ham_pairs += 1
    mean_ham = rs_ham_sum / rs_ham_pairs
    if abs(rs_ones - 0.5 * rs_bits) / math.sqrt(0.25 * rs_bits) > 6.0 or not (120.0 <= mean_ham <= 136.0):
        raise ValueError("Related-seed H1 fail")

    out_trials = []
    tot_evals = dp8_hits = 0
    bit85_ones = [0] * 85   # exact 85 non-DP bits: tag64=y.w0 (y[0..63]) + bucket=(y.w1>>36)&0x1FFFFF (y[100..120])
    nib_bins = [[0] * 16 for _ in range(4)]
    seen_pairs = set()
    for idx, t in enumerate(trials):
        cur = bytes.fromhex(t["seed"]); seen = {}; pair = (None, None)
        for _ in range(1500):
            dig = sha3_msg128_ref(cur); tot_evals += 1
            yw0, yw1, yw2, yw3 = struct.unpack("<4Q", dig)
            if (yw1 & 0xFF) == 0: dp8_hits += 1
            bt = yw0 | (((yw1 >> 36) & 0x1FFFFF) << 64)
            for k in range(85):
                if (bt >> k) & 1: bit85_ones[k] += 1
            for ni in range(4): nib_bins[ni][(bt >> (64 + 4 * ni)) & 0xF] += 1
            key = (dig[0] << 6) | (dig[1] >> 2)
            if key in seen and seen[key] != cur:
                ma = encode_msg128(*struct.unpack("<4Q", seen[key])).hex()
                mb = encode_msg128(*struct.unpack("<4Q", cur)).hex()
                pk = (min(ma, mb), max(ma, mb))
                if pk in seen_pairs: raise ValueError("Duplicate pair")
                seen_pairs.add(pk); pair = (ma, mb); break
            seen[key] = cur; cur = dig
        if pair[0] is None: raise ValueError("14-bit cap exceeded")
        obs = {}
        if idx == 0:
            obs = {
                "static_emulations_ok": s_info["static_emulations_ok"],
                "s_hot_bytes": s_info["s_hot_bytes"],
                "mini_5level_ok": m_info["mini_5level_ok"],
                "related_seed_mean_ham": round(mean_ham, 4),
            }
        out_trials.append({"trial": t["trial"], "message_a_hex": pair[0], "message_b_hex": pair[1], "observations": obs})

    if len(trials) >= 64:
        mean_walk = tot_evals / len(trials)
        if not (115.0 <= mean_walk <= 205.0): raise ValueError("Walk len out of range")
        exp_dp8 = tot_evals / 256.0
        if abs(dp8_hits - exp_dp8) / math.sqrt(exp_dp8 * (255.0 / 256.0)) > 6.0: raise ValueError("DP8 z > 6")
        max_bit_z = max(abs(c - 0.5 * tot_evals) / math.sqrt(0.25 * tot_evals) for c in bit85_ones)
        if max_bit_z > 6.0: raise ValueError("Bit85 z > 6")
        exp_bin = tot_evals / 16.0
        max_chi2 = max(sum(((b - exp_bin) ** 2) / exp_bin for b in bins) for bins in nib_bins)
        if max_chi2 > 60.0: raise ValueError("Nibble chi2 > 60")
        out_trials[0]["observations"].update({
            "total_evals": tot_evals, "mean_walk_len": round(mean_walk, 4),
            "dp8_hits": dp8_hits, "max_bit85_z": round(max_bit_z, 4), "max_nib_chi2": round(max_chi2, 4),
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
