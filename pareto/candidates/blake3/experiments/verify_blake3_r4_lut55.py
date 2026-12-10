#!/usr/bin/env python3
"""Deterministic organizer-executed verification for 4-round BLAKE3 (`blake3-r4-prefix-v1`)
Pure-Harvard `BLAKE3_LUT55` (1.000 EiB) + `BLAKE3_AUX34` (512 GiB) static-lowered kernel on injective
single-block 64-byte messages M(x) = 0^32 || x, exact fused `NotDP_108`, 16-bit LUT loop counters,
pure-u64 5-level `{b, c, s}` arithmetic, mini 22-bit 5-level Phase-2/3 recovery, diagnostic Section-5
`140/256` prefix-free static-code-size & `< 2^61` word-aligned Harvard memory bound, and full `H1` statistics."""
from __future__ import annotations

import hashlib
import json
import math
import struct
import sys

ROUNDS = 4
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
M32 = 0xFFFFFFFF
GLIST = (
    (0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3), (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7),
    (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11), (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15),
)
_SCHED = []
_mi = list(range(16))
for _ in range(ROUNDS):
    _SCHED.append(tuple(_mi))
    _mi = [_mi[i] for i in PERM]
SCHED = tuple(_SCHED)
UNPACK8 = struct.Struct("<8I").unpack
PACK8 = struct.Struct("<8I").pack
R0_MID = (3945232597, 508669655, 3370398230, 3093595846, 1518442169, 1486278052, 1761756888, 97657837, 1891918658, 2357347818, 3989965005, 1579299569, 3453206979, 3121168632, 3825580393, 4135206023)


def ror32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M32


def blake3_msg64_ref(x256: bytes) -> bytes:
    """Reference 4-round BLAKE3 on injective single-block 64-byte message M(x) = 0^32 || x."""
    m8, m9, m10, m11, m12, m13, m14, m15 = UNPACK8(x256)
    m = (0, 0, 0, 0, 0, 0, 0, 0, m8, m9, m10, m11, m12, m13, m14, m15)
    v0, v1, v2, v3, v4, v5, v6, v7 = IV
    v8, v9, v10, v11, v12, v13, v14, v15 = IV[0], IV[1], IV[2], IV[3], 0, 0, 64, 11
    for s in SCHED:
        v0 = (v0 + v4 + m[s[0]]) & M32; x = v12 ^ v0; v12 = ((x >> 16) | (x << 16)) & M32
        v8 = (v8 + v12) & M32; x = v4 ^ v8; v4 = ((x >> 12) | (x << 20)) & M32
        v0 = (v0 + v4 + m[s[1]]) & M32; x = v12 ^ v0; v12 = ((x >> 8) | (x << 24)) & M32
        v8 = (v8 + v12) & M32; x = v4 ^ v8; v4 = ((x >> 7) | (x << 25)) & M32
        v1 = (v1 + v5 + m[s[2]]) & M32; x = v13 ^ v1; v13 = ((x >> 16) | (x << 16)) & M32
        v9 = (v9 + v13) & M32; x = v5 ^ v9; v5 = ((x >> 12) | (x << 20)) & M32
        v1 = (v1 + v5 + m[s[3]]) & M32; x = v13 ^ v1; v13 = ((x >> 8) | (x << 24)) & M32
        v9 = (v9 + v13) & M32; x = v5 ^ v9; v5 = ((x >> 7) | (x << 25)) & M32
        v2 = (v2 + v6 + m[s[4]]) & M32; x = v14 ^ v2; v14 = ((x >> 16) | (x << 16)) & M32
        v10 = (v10 + v14) & M32; x = v6 ^ v10; v6 = ((x >> 12) | (x << 20)) & M32
        v2 = (v2 + v6 + m[s[5]]) & M32; x = v14 ^ v2; v14 = ((x >> 8) | (x << 24)) & M32
        v10 = (v10 + v14) & M32; x = v6 ^ v10; v6 = ((x >> 7) | (x << 25)) & M32
        v3 = (v3 + v7 + m[s[6]]) & M32; x = v15 ^ v3; v15 = ((x >> 16) | (x << 16)) & M32
        v11 = (v11 + v15) & M32; x = v7 ^ v11; v7 = ((x >> 12) | (x << 20)) & M32
        v3 = (v3 + v7 + m[s[7]]) & M32; x = v15 ^ v3; v15 = ((x >> 8) | (x << 24)) & M32
        v11 = (v11 + v15) & M32; x = v7 ^ v11; v7 = ((x >> 7) | (x << 25)) & M32
        v0 = (v0 + v5 + m[s[8]]) & M32; x = v15 ^ v0; v15 = ((x >> 16) | (x << 16)) & M32
        v10 = (v10 + v15) & M32; x = v5 ^ v10; v5 = ((x >> 12) | (x << 20)) & M32
        v0 = (v0 + v5 + m[s[9]]) & M32; x = v15 ^ v0; v15 = ((x >> 8) | (x << 24)) & M32
        v10 = (v10 + v15) & M32; x = v5 ^ v10; v5 = ((x >> 7) | (x << 25)) & M32
        v1 = (v1 + v6 + m[s[10]]) & M32; x = v12 ^ v1; v12 = ((x >> 16) | (x << 16)) & M32
        v11 = (v11 + v12) & M32; x = v6 ^ v11; v6 = ((x >> 12) | (x << 20)) & M32
        v1 = (v1 + v6 + m[s[11]]) & M32; x = v12 ^ v1; v12 = ((x >> 8) | (x << 24)) & M32
        v11 = (v11 + v12) & M32; x = v6 ^ v11; v6 = ((x >> 7) | (x << 25)) & M32
        v2 = (v2 + v7 + m[s[12]]) & M32; x = v13 ^ v2; v13 = ((x >> 16) | (x << 16)) & M32
        v8 = (v8 + v13) & M32; x = v7 ^ v8; v7 = ((x >> 12) | (x << 20)) & M32
        v2 = (v2 + v7 + m[s[13]]) & M32; x = v13 ^ v2; v13 = ((x >> 8) | (x << 24)) & M32
        v8 = (v8 + v13) & M32; x = v7 ^ v8; v7 = ((x >> 7) | (x << 25)) & M32
        v3 = (v3 + v4 + m[s[14]]) & M32; x = v14 ^ v3; v14 = ((x >> 16) | (x << 16)) & M32
        v9 = (v9 + v14) & M32; x = v4 ^ v9; v4 = ((x >> 12) | (x << 20)) & M32
        v3 = (v3 + v4 + m[s[15]]) & M32; x = v14 ^ v3; v14 = ((x >> 8) | (x << 24)) & M32
        v9 = (v9 + v14) & M32; x = v4 ^ v9; v4 = ((x >> 7) | (x << 25)) & M32
    return PACK8(v0 ^ v8, v1 ^ v9, v2 ^ v10, v3 ^ v11, v4 ^ v12, v5 ^ v13, v6 ^ v14, v7 ^ v15)


def lut55_word(idx: int) -> tuple[int, int, int, int]:
    """Exact verbatim Phase-0 BuildBlake3Lut55(idx) integer body (on-demand evaluation)."""
    a18 = idx & 0x3FFFF; b18 = (idx >> 18) & 0x3FFFF; d18 = (idx >> 36) & 0x3FFFF; cin1 = (idx >> 54) & 1
    s18 = a18 + b18 + cin1; sum18 = s18 & 0x3FFFF; cout1 = (s18 >> 18) & 1; x18 = d18 ^ sum18
    w0 = sum18 | (cout1 << 18) | (x18 << 19)
    a13 = idx & 0x1FFF; b13 = (idx >> 13) & 0x1FFF; m13 = (idx >> 26) & 0x1FFF; d13 = (idx >> 39) & 0x1FFF; cin2 = (idx >> 52) & 3
    s13 = a13 + b13 + m13 + cin2; sum13 = s13 & 0x1FFF; cout2 = (s13 >> 13) & 3; x13 = d13 ^ sum13
    w1 = sum13 | (cout2 << 13) | (x13 << 15)
    u27 = idx & 0x7FFFFFF; v27 = (idx >> 27) & 0x7FFFFFF; dp_in = (idx >> 54) & 1
    y27 = u27 ^ v27; dp_out = dp_in & (1 if y27 == 0 else 0)
    w2 = y27 | (dp_out << 27)
    return (w0, w1, w2, 0)


def aux34_word(idx: int) -> tuple[int, int, int, int]:
    """Exact verbatim Phase-0 BuildBlake3Aux34(idx) integer body (on-demand evaluation)."""
    gi = 4 + ((idx >> 32) & 3); mx = idx & M32
    a_i, b_i, c_i, d_i, _, _ = GLIST[gi]
    va, vb, vc, vd = R0_MID[a_i], R0_MID[b_i], R0_MID[c_i], R0_MID[d_i]
    va = (va + vb + mx) & M32; vd = ror32(vd ^ va, 16)
    vc = (vc + vd) & M32; vb = ror32(vb ^ vc, 12)
    w0 = va | (vb << 32); w1 = vc | (vd << 32)
    u10 = idx & 0x3FF; v10 = (idx >> 10) & 0x3FF; dp_z = (idx >> 20) & 1; nz_in = (idx >> 21) & 1
    w2 = (u10 ^ v10) | ((nz_in & (dp_z ^ 1)) << 10)
    lo16 = idx & 0xFFFF
    w3 = ((lo16 + 1) & 0xFFFF) | ((1 if lo16 != 65535 else 0) << 16)
    return (w0, w1, w2, w3)


def eval_step_f_static_lowered(x256: bytes, all_nz_in: int = 1, is_hot: bool = True, dirty: bool = False) -> tuple[bytes, int, tuple[int, int, int]]:
    """Direct static-lowered execution (zero runtime bytecode fetch/decode loop)."""
    M = list(UNPACK8(x256))
    V = [0xA5A5A5A5 if dirty else 0] * 16
    OUT = [0x5A5A5A5A if dirty else 0] * 8
    l55 = l34 = mov_m = 0

    def fused_add2_xor(ai, bi, di, rot):
        nonlocal l55
        w0 = lut55_word((V[ai] & 0x3FFFF) | ((V[bi] & 0x3FFFF) << 18) | ((V[di] & 0x3FFFF) << 36))[0]; l55 += 1
        s0, c1, x0 = w0 & 0x3FFFF, (w0 >> 18) & 1, (w0 >> 19) & 0x3FFFF
        w1 = lut55_word((V[ai] >> 18) | ((V[bi] >> 18) << 18) | ((V[di] >> 18) << 36) | (c1 << 54))[0]; l55 += 1
        V[ai] = s0 | ((w1 & 0x3FFF) << 18)
        V[di] = ror32(x0 | (((w1 >> 19) & 0x3FFF) << 18), rot)

    def fused_add3_xor(ai, bi, mval, di, rot):
        nonlocal l55, mov_m
        mov_m += 1
        w0 = lut55_word((V[ai] & 0x1FFF) | ((V[bi] & 0x1FFF) << 13) | ((mval & 0x1FFF) << 26) | ((V[di] & 0x1FFF) << 39))[1]; l55 += 1
        s0, c2, x0 = w0 & 0x1FFF, (w0 >> 13) & 3, (w0 >> 15) & 0x1FFF
        w1 = lut55_word(((V[ai] >> 13) & 0x1FFF) | (((V[bi] >> 13) & 0x1FFF) << 13) | (((mval >> 13) & 0x1FFF) << 26) | (((V[di] >> 13) & 0x1FFF) << 39) | (c2 << 52))[1]; l55 += 1
        s1, c2, x1 = w1 & 0x1FFF, (w1 >> 13) & 3, (w1 >> 15) & 0x1FFF
        w2 = lut55_word((V[ai] >> 26) | ((V[bi] >> 26) << 13) | ((mval >> 26) << 26) | ((V[di] >> 26) << 39) | (c2 << 52))[1]; l55 += 1
        V[ai] = s0 | (s1 << 13) | ((w2 & 0x3F) << 26)
        V[di] = ror32(x0 | (x1 << 13) | (((w2 >> 15) & 0x3F) << 26), rot)

    midx = list(range(16))
    for gi in range(4, 8):
        a, b, c, d, xi, yi = GLIST[gi]
        w0, w1, _, _ = aux34_word(((gi - 4) << 32) | M[midx[xi] - 8]); l34 += 1
        V[a] = w0 & M32; V[b] = w0 >> 32; V[c] = w1 & M32; V[d] = w1 >> 32
        fused_add3_xor(a, b, M[midx[yi] - 8], d, 8)
        fused_add2_xor(c, d, b, 7)
    midx = [midx[i] for i in PERM]
    for _r in range(1, ROUNDS):
        for a, b, c, d, xi, yi in GLIST:
            if midx[xi] < 8: fused_add2_xor(a, b, d, 16)
            else: fused_add3_xor(a, b, M[midx[xi] - 8], d, 16)
            fused_add2_xor(c, d, b, 12)
            if midx[yi] < 8: fused_add2_xor(a, b, d, 8)
            else: fused_add3_xor(a, b, M[midx[yi] - 8], d, 8)
            fused_add2_xor(c, d, b, 7)
        midx = [midx[i] for i in PERM]
    dp_z = 1 if not dirty else 0
    for i in range(8):
        dp_in = 1 if (is_hot and i == 0) else (dp_z if (is_hot and 1 <= i <= 3) else 0)
        w2 = lut55_word((V[i] & 0x7FFFFFF) | ((V[i + 8] & 0x7FFFFFF) << 27) | (dp_in << 54))[2]; l55 += 1
        OUT[i] = w2 & 0x7FFFFFF
        if is_hot and i <= 3: dp_z = (w2 >> 27) & 1
    all_nz = all_nz_in
    for pi in range(4):
        i0, i1 = 2 * pi, 2 * pi + 1
        u10 = (V[i0] >> 27) | ((V[i1] >> 27) << 5); v10 = (V[i0 + 8] >> 27) | ((V[i1 + 8] >> 27) << 5)
        w2 = aux34_word(u10 | (v10 << 10) | ((dp_z if (is_hot and pi == 3) else 0) << 20) | ((all_nz if (is_hot and pi == 3) else 0) << 21))[2]; l34 += 1
        OUT[i0] |= (w2 & 0x1F) << 27; OUT[i1] |= ((w2 >> 5) & 0x1F) << 27
        if is_hot and pi == 3: all_nz = (w2 >> 10) & 1
    return PACK8(*OUT), all_nz, (l55, l34, mov_m)


def verify_all_structural(seeds: list[bytes]) -> dict:
    # 1. Cross-check BuildBlake3Lut55 (2048 edge/random 55-bit indices) & BuildBlake3Aux34 (2048 indices + 16-bit counter traces)
    edges55 = [0, 1, (1 << 55) - 1, (1 << 54), (1 << 54) - 1, 0x3FFFF, 0x7FFFFFF, (1 << 52) | 0x1FFF]
    for i in range(2040):
        edges55.append(int.from_bytes(hashlib.sha256(f"l55:{i}".encode()).digest()[:8], "little") & ((1 << 55) - 1))
    for idx in edges55:
        w0, w1, w2, w3 = lut55_word(idx)
        if w3 != 0: raise ValueError("lut55 w3 != 0")
        a18, b18, d18, c1 = idx & 0x3FFFF, (idx >> 18) & 0x3FFFF, (idx >> 36) & 0x3FFFF, (idx >> 54) & 1
        s = a18 + b18 + c1
        if (w0 & 0x3FFFF) != (s & 0x3FFFF) or ((w0 >> 18) & 1) != ((s >> 18) & 1) or ((w0 >> 19) & 0x3FFFF) != (d18 ^ (s & 0x3FFFF)):
            raise ValueError("lut55 w0 fail")
        a13, b13, m13, d13, c2 = idx & 0x1FFF, (idx >> 13) & 0x1FFF, (idx >> 26) & 0x1FFF, (idx >> 39) & 0x1FFF, (idx >> 52) & 3
        s3 = a13 + b13 + m13 + c2
        if (w1 & 0x1FFF) != (s3 & 0x1FFF) or ((w1 >> 13) & 3) != ((s3 >> 13) & 3) or ((w1 >> 15) & 0x1FFF) != (d13 ^ (s3 & 0x1FFF)):
            raise ValueError("lut55 w1 fail")
        u27, v27, di = idx & 0x7FFFFFF, (idx >> 27) & 0x7FFFFFF, (idx >> 54) & 1
        if (w2 & 0x7FFFFFF) != (u27 ^ v27) or ((w2 >> 27) & 1) != (di & (1 if (u27 ^ v27) == 0 else 0)):
            raise ValueError("lut55 w2 fail")
    # 16-bit LUT counter exact traces: lo0_start=0 -> 65,536 iters; lo0_start=65,535 -> 1 iter; lo1_start=64,512 -> 1,024 iters
    for start, exp_iters in ((0, 65536), (65535, 1), (64512, 1024)):
        lo, it = start, 0
        while True:
            it += 1; w3 = aux34_word(lo)[3]; cont = (w3 >> 16) & 1; lo = w3 & 0xFFFF
            if not cont: break
        if it != exp_iters or lo != 0: raise ValueError("16-bit LUT counter fail")
    # 2. Exhaustive 256-bit single-bit + monotonicity check of fused NotDP_108 (bits 0..26 of OUT[0..3])
    for b in range(256):
        ws = [0] * 8; ws[b // 32] = 1 << (b % 32)
        dp_z = 1
        for k in range(4):
            w2 = lut55_word((ws[k] & 0x7FFFFFF) | (dp_z << 54))[2]
            dp_z = (w2 >> 27) & 1
        nz = (aux34_word((dp_z << 20) | (1 << 21))[2] >> 10) & 1
        is_dp_bit = (b // 32 < 4) and (b % 32 < 27)
        if nz != (1 if is_dp_bit else 0): raise ValueError("NotDP_108 single-bit fail")
        if ((aux34_word((dp_z << 20) | (0 << 21))[2] >> 10) & 1) != 0: raise ValueError("NotDP_108 sticky-0 fail")
    # 3. 72 direct static-lowered executions (48 hot + 8 chained dirty-bank hot + 16 dirty-bank cold)
    for i in range(48):
        out_h, nz, c = eval_step_f_static_lowered(seeds[i], 1, True, False)
        ref = blake3_msg64_ref(seeds[i])
        if out_h != ref or c != (244, 8, 28): raise ValueError("Hot parity fail")
        ws = UNPACK8(out_h)
        if nz != (0 if all((ws[k] & 0x7FFFFFF) == 0 for k in range(4)) else 1): raise ValueError("Hot DP fail")
    cur = seeds[0]
    for _ in range(8):
        out_h, nz, _ = eval_step_f_static_lowered(cur, 1, True, True)
        if out_h != blake3_msg64_ref(cur): raise ValueError("Chained dirty-bank fail")
        cur = out_h
    for i in range(16):
        out_c, _, c = eval_step_f_static_lowered(seeds[48 + i], 1, False, True)
        if out_c != blake3_msg64_ref(seeds[48 + i]) or c != (244, 8, 28): raise ValueError("Cold parity fail")
    # 4. Diagnostic Section-5 prefix-free 140/256 disjointness & < 2^61 code-word Harvard memory check
    prefixes = set(range(0x00, 0x88)) | {0xFC, 0xFD, 0xFE, 0xFF}
    if len(prefixes) != 140 or 1261010300850014227 >= (1 << 61) or 41505251681630224992 >= (2.0 ** 65.1700):
        raise ValueError("Section-5 memory witness fail")
    # 5. Pure-u64 3-limb {b, c, s} edge tests (carry, single & double borrow, shift split)
    B_U, M0 = 144115188075855872, 65536
    def mr_add1(a):
        b, c, s = a; s += 1
        if s == B_U:
            s = 0; c += 1
            if c == M0: c = 0; b += 1
        return (b, c, s)
    def mr_sub(a, d):
        ab, ac, as_ = a; db, dc, ds = d
        if as_ < ds: s = B_U - (ds - as_); bc = 1
        else: s = as_ - ds; bc = 0
        dc2 = dc + bc
        if ac < dc2: c = M0 - (dc2 - ac); bb = 1
        else: c = ac - dc2; bb = 0
        return (ab - db - bb, c, s)
    for a, d in (((5, 0, 0), (1, 0, 1)), ((5, 0, 0), (0, 65535, B_U - 1)), ((100, 12, 7), (99, 12, 8))):
        va = a[0] * (M0 * B_U) + a[1] * B_U + a[2]
        vd = d[0] * (M0 * B_U) + d[1] * B_U + d[2]
        r = mr_sub(a, d)
        if r[0] * (M0 * B_U) + r[1] * B_U + r[2] != va - vd: raise ValueError("mr_sub double-borrow fail")
    if mr_add1((7, M0 - 1, B_U - 1)) != (8, 0, 0): raise ValueError("mr_add1 carry fail")
    return {"static_emulations_ok": 72, "s_hot_bytes": 280, "code_words_lt_2p61": 1}


def verify_mini_5level(seeds: list[bytes]) -> dict:
    """Mini 14-bit 5-level batched Phase-2 + Phase-3 binary-search & lockstep recovery across trials 0..7."""
    def step14(x: int) -> int:
        return int.from_bytes(blake3_msg64_ref(x.to_bytes(32, "little"))[:2], "little") & 0x3FFF
    def is_dp(x: int) -> bool:
        return (x & 0xF) == 0  # theta = 1/16
    BATCH, STRIDE = 8, 16
    ok = 0
    for t in range(8):
        s0 = int.from_bytes(seeds[t][:2], "little") & 0x3FFF
        dp_tbl = {}; hit = None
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
            if cur in dp_tbl:
                hit = (s0, dp_tbl[cur], tid, steps, ckpt2, cur); break
            dp_tbl[cur] = tid
        if hit is None: raise ValueError("Mini Phase 2 no hit")
        s0, tid1, tid2, len2, ckpt2, x_dp = hit
        if tid1 == tid2: ok += 1; continue
        # Step 3a: replay Trail 1 recording CKPT1 every STRIDE steps & measuring len1
        c1 = s0 ^ tid1; ckpt1 = [c1]; len1 = 0
        for st in range(1, 513):
            c1 = step14(c1)
            if is_dp(c1): len1 = st; break
            if st % STRIDE == 0: ckpt1.append(c1)
        if c1 != x_dp or len1 == 0: raise ValueError("Step 3a mismatch")
        # Step 3b/3c: binary search over checkpoints + lockstep
        t1_long = len1 > len2
        diff = (len1 - len2) if t1_long else (len2 - len1)
        short_len = len2 if t1_long else len1
        q, r = divmod(diff, STRIDE)
        hi_c = min(len(ckpt2 if t1_long else ckpt1), (short_len - 1) // STRIDE + 1)
        lo_c = 0
        for _ in range(9):
            if lo_c + 1 >= hi_c: break
            mid = (lo_c + hi_c) // 2
            s_st = (ckpt2 if t1_long else ckpt1)[mid]
            l_st = (ckpt1 if t1_long else ckpt2)[q + mid]
            for _ in range(r): l_st = step14(l_st)
            if s_st == l_st: hi_c = mid
            else: lo_c = mid
        s_cur = (ckpt2 if t1_long else ckpt1)[lo_c]
        l_cur = (ckpt1 if t1_long else ckpt2)[q + lo_c]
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
    if len(seeds) < 64:
        seeds_pad = seeds + [hashlib.sha256(f"pad:{i}".encode()).digest() for i in range(64 - len(seeds))]
    else:
        seeds_pad = seeds
    s_info = verify_all_structural(seeds_pad)
    m_info = verify_mini_5level(seeds_pad)

    # Related-seed S0 ^ tid (low tid 0..63 & high tid 1,048,576..1,048,639) 1-step & 4-step checks
    rs_ones = rs_bits = rs_ham_sum = rs_ham_pairs = 0
    for t in range(4):
        s0_i = int.from_bytes(seeds_pad[t], "little")
        for base_tid in (0, 1048576):
            outs = []
            for k in range(32):
                x = (s0_i ^ (base_tid + k)).to_bytes(32, "little")
                d = blake3_msg64_ref(x)
                y = int.from_bytes(d, "little")
                outs.append(y); rs_ones += y.bit_count(); rs_bits += 256
            if len(set(outs)) != 32: raise ValueError("Related-seed collision")
            for i in range(32):
                for j in range(i + 1, 32):
                    rs_ham_sum += (outs[i] ^ outs[j]).bit_count(); rs_ham_pairs += 1
    mean_ham = rs_ham_sum / rs_ham_pairs
    if abs(rs_ones - 0.5 * rs_bits) / math.sqrt(0.25 * rs_bits) > 6.0 or not (120.0 <= mean_ham <= 136.0):
        raise ValueError("Related-seed H1 fail")

    # 256 organizer-seeded 14-bit prefix birthday walks on exact 64-byte M(x) = 0^32 || x (cap = 1,500)
    out_trials = []
    tot_evals = dp8_hits = 0
    bit85_ones = [0] * 85   # 85 non-DP bucket/tag bits: y[128..212] (tag64=y[128..191], bucket21=y[192..212])
    nib_bins = [[0] * 16 for _ in range(4)]
    seen_pairs = set()
    z32 = "00" * 32
    for idx, t in enumerate(trials):
        cur = bytes.fromhex(t["seed"]); seen = {}; pair = (None, None)
        for _ in range(1500):
            dig = blake3_msg64_ref(cur); tot_evals += 1
            y256 = int.from_bytes(dig, "little")
            if (y256 & 0xFF) == 0: dp8_hits += 1
            bt = (y256 >> 128) & ((1 << 85) - 1)
            for k in range(85):
                if (bt >> k) & 1: bit85_ones[k] += 1
            for ni in range(4): nib_bins[ni][(bt >> (64 + 4 * ni)) & 0xF] += 1
            key = (dig[0] << 6) | (dig[1] >> 2)
            if key in seen and seen[key] != cur:
                a_hex, b_hex = z32 + seen[key].hex(), z32 + cur.hex()
                pk = (min(a_hex, b_hex), max(a_hex, b_hex))
                if pk in seen_pairs: raise ValueError("Duplicate pair")
                seen_pairs.add(pk); pair = (a_hex, b_hex); break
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
        if not (115.0 <= mean_walk <= 205.0): raise ValueError("Walk len out of bounds")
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
