#!/usr/bin/env python3
"""Deterministic organizer-executed verification for full 64-round FIPS 180-4 SHA-256 (`sha256-r64-prefix-v1`)
64 KiB `SHA256_LUT11`, 100% stateless-decoded prefix-free native binary ISA (`24,236` B Hot / `24,208` B Cold),
exact zero-false-positive `NotDP3_117`, zero-gate 10-bit LUT loop counters, `u128` edge checks,
mini 12-bit batched Phase-2/3 two-pass recovery (zero `DP_LEN` array, Case 1 & Case 2), and
complete 5-part `H1-random-mapping-sha256-r64` witness statistics."""
from __future__ import annotations

import hashlib
import json
import math
import struct
import sys

IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
K_SHA = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
M32 = 0xFFFFFFFF
EXPECTED_HOT_LEN = 24236
EXPECTED_COLD_LEN = 24208
EXPECTED_HOT_SHA = "30ae192c7982ee44eeb1eaa0dd7b24dc4319927b826b7149183abc2d3db76167"
EXPECTED_COLD_SHA = "9d99d04cdc247fcfa2a860ded07c681812092956da08b4d40d13d1359627c3c0"


def build_sha256_lut11() -> list[int]:
    lut = [0] * 2048
    for idx in range(2048):
        a3, b3, c3 = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7
        f0 = (idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)
        f1 = a3 + b3 + c3 + ((idx >> 9) & 3)
        f2 = a3 ^ b3 ^ c3
        f3 = (a3 & b3) ^ ((~a3 & 7) & c3)
        f4 = (a3 & b3) ^ (a3 & c3) ^ (b3 & c3)
        f5 = 1 if (idx & 0x3FF) != 0 else 0
        f6 = 1 if (((idx & 0x1F) != 0) or (((idx >> 5) & 1) and ((idx >> 6) & 1))) else 0
        f7 = ((idx & 0x3FF) + 1) & 0x3FF
        f8 = 1 if (idx & 0x3FF) != 1023 else 0
        f9 = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        lut[idx] = f0 | (f1 << 6) | (f2 << 11) | (f3 << 14) | (f4 << 17) | (f5 << 20) | (f6 << 21) | (f7 << 22) | (f8 << 32) | (f9 << 33)
    return lut


def compile_sha256_r64_isa(hot: bool) -> bytes:
    buf = bytearray()
    def e_tri3(op2, dst, a, b, c, ch):
        buf.append((op2 << 4) | (dst & 15)); buf.append(((a & 15) << 4) | (b & 15)); buf.append(((c & 15) << 4) | (ch & 15))
    def e_add2(dst_w, a_w, dst, a, b, ch):
        buf.append(0x40 | ((dst_w & 1) << 4) | ((a_w & 1) << 3) | (ch & 7)); buf.append(((dst & 15) << 4) | (a & 15)); buf.append((b & 15) << 4)
    def e_add2c(a_w, dst, a, ch, imm5, out_mode=0):
        buf.append(0x60 | ((a_w & 1) << 4) | ((out_mode & 1) << 3) | (ch & 7)); buf.append(((dst & 15) << 4) | (a & 15)); buf.append((imm5 & 31) << 3)
    def e_ror32(dst, src, amt): buf.append(0x80 | (amt & 31)); buf.append(((dst & 15) << 4) | (src & 15))
    def e_shr32(dst, src, amt): buf.append(0xA0 | (amt & 15)); buf.append(((dst & 15) << 4) | (src & 15))
    def e_mov(mode, a, b): buf.append(0xB0 | (mode & 3)); buf.append(((a & 15) << 4) | (b & 15))
    def e_imm32(dst, val): buf.append(0xC0 | (dst & 15)); buf.extend(struct.pack("<I", val & M32))
    def e_dp(sub, idx): buf.append(0xD0 | (sub & 7)); buf.append(idx & 15)

    T0, T1, T2, T3, T4, T5, T6, T7 = 8, 9, 10, 11, 12, 13, 14, 15
    for i in range(8): e_imm32(i, IV[i])
    e_imm32(T0, 0x80000000); e_mov(1, 8, T0)
    e_imm32(T0, 0)
    for idx in range(9, 15): e_mov(1, idx, T0)
    e_imm32(T0, 256); e_mov(1, 15, T0)
    W_PAD = {8: 0x80000000, 9: 0, 10: 0, 11: 0, 12: 0, 13: 0, 14: 0, 15: 256}
    st = [0, 1, 2, 3, 4, 5, 6, 7]
    def emit_add2c_full(a_w, dst, a, const32, out_mode=0):
        for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
            e_add2c(a_w, dst, a, ch, (const32 >> sh) & ((1 << wid) - 1), out_mode)
    for t in range(64):
        if t >= 16:
            i0, i2, i7, i15 = t & 15, (t - 2) & 15, (t - 7) & 15, (t - 15) & 15
            e_mov(0, T4, i2); e_ror32(T5, T4, 17); e_ror32(T6, T4, 19); e_shr32(T7, T4, 10)
            for ch in range(11): e_tri3(1, T0, T5, T6, T7, ch)
            e_mov(0, T4, i15); e_ror32(T5, T4, 7); e_ror32(T6, T4, 18); e_shr32(T7, T4, 3)
            for ch in range(11): e_tri3(1, T1, T5, T6, T7, ch)
            e_mov(0, T2, i7)
            for ch in range(11): e_tri3(0, T3, T0, T1, T2, ch)
            for ch in range(7): e_add2(1, 1, i0, i0, T3, ch)
        a, b, c, d, e, f, g, h = st
        e_ror32(T5, e, 6); e_ror32(T6, e, 11); e_ror32(T7, e, 25)
        for ch in range(11): e_tri3(1, T0, T5, T6, T7, ch)
        for ch in range(11): e_tri3(2, T1, e, f, g, ch)
        if 8 <= t <= 15: e_imm32(T2, (K_SHA[t] + W_PAD[t]) & M32)
        else: emit_add2c_full(1, T2, t & 15, K_SHA[t])
        for ch in range(11): e_tri3(0, T3, h, T0, T1, ch)
        for ch in range(7): e_add2(0, 0, T2, T3, T2, ch)
        e_ror32(T5, a, 2); e_ror32(T6, a, 13); e_ror32(T7, a, 22)
        for ch in range(11): e_tri3(1, T0, T5, T6, T7, ch)
        for ch in range(11): e_tri3(3, T1, a, b, c, ch)
        for ch in range(7): e_add2(0, 0, d, d, T2, ch)
        for ch in range(11): e_tri3(0, h, T2, T0, T1, ch)
        st = [h, a, b, c, d, e, f, g]
    for i in range(8): emit_add2c_full(0, i, i, IV[i], out_mode=1)
    if hot:
        for ch in range(11): e_dp(0, ch)
        e_dp(1, 0); e_dp(2, 0); e_dp(3, 0)
    buf.append(0xFF)
    return bytes(buf)


def emulate_sha256_isa(img: bytes, lut: list[int], msg32: bytes, all_nz_in: int = 1) -> tuple[bytes, int, int]:
    """100% stateless binary-image decoder: zero SHA-256 IV/K/padding constants in decoder!"""
    W = [0] * 16; W[:8] = struct.unpack(">8I", msg32)
    S = [0] * 16; OUT = [0] * 8
    c1 = c2 = acc = t7 = c10 = n_loads = pc = 0
    or_bits = [0] * 11; all_nz = all_nz_in; n_len = len(img)
    while pc < n_len:
        b0 = img[pc]
        if b0 == 0xFF: pc += 1; break
        if b0 < 0x40:
            op2, dst = (b0 >> 4) & 3, b0 & 15; b1, b2 = img[pc + 1], img[pc + 2]; pc += 3
            a, b, c, ch = b1 >> 4, b1 & 15, b2 >> 4, b2 & 15
            sh = ch * 3; wid = 2 if ch == 10 else 3; mask = (1 << wid) - 1
            if ch == 0: acc = c2 = 0
            va, vb, vc = (S[a] >> sh) & mask, (S[b] >> sh) & mask, (S[c] >> sh) & mask
            if op2 == 0:
                r = (lut[(c2 << 9) | (vc << 6) | (vb << 3) | va] >> 6) & 0x1F
                acc |= (r & mask) << sh; c2 = (r >> 3) & 3
            elif op2 == 1: acc |= ((lut[(vc << 6) | (vb << 3) | va] >> 11) & mask) << sh
            elif op2 == 2: acc |= ((lut[(vc << 6) | (vb << 3) | va] >> 14) & mask) << sh
            else: acc |= ((lut[(vc << 6) | (vb << 3) | va] >> 17) & mask) << sh
            n_loads += 1
            if ch == 10: S[dst] = acc
        elif b0 < 0x60:
            dst_w, a_w, ch = (b0 >> 4) & 1, (b0 >> 3) & 1, b0 & 7; b1, b2 = img[pc + 1], img[pc + 2]; pc += 3
            dst, a, b = b1 >> 4, b1 & 15, b2 >> 4
            sh = ch * 5; wid = 2 if ch == 6 else 5; mask = (1 << wid) - 1
            if ch == 0: acc = c1 = 0
            va = ((W[a] if a_w else S[a]) >> sh) & mask; vb = (S[b] >> sh) & mask
            r = lut[(c1 << 10) | (vb << 5) | va] & 0x3F; n_loads += 1
            acc |= (r & mask) << sh; c1 = (r >> 5) & 1
            if ch == 6:
                if dst_w: W[dst] = acc
                else: S[dst] = acc
        elif b0 < 0x80:
            a_w, out_mode, ch = (b0 >> 4) & 1, (b0 >> 3) & 1, b0 & 7; b1, b2 = img[pc + 1], img[pc + 2]; pc += 3
            dst, a, imm5 = b1 >> 4, b1 & 15, (b2 >> 3) & 31
            sh = ch * 5; wid = 2 if ch == 6 else 5; mask = (1 << wid) - 1
            if ch == 0: acc = c1 = 0
            va = ((W[a] if a_w else S[a]) >> sh) & mask
            r = lut[(c1 << 10) | (imm5 << 5) | va] & 0x3F; n_loads += 1
            acc |= (r & mask) << sh; c1 = (r >> 5) & 1
            if ch == 6:
                if out_mode: OUT[dst] = acc
                else: S[dst] = acc
        elif b0 < 0xA0:
            amt, b1 = b0 & 31, img[pc + 1]; pc += 2; dst, src = b1 >> 4, b1 & 15
            S[dst] = ((S[src] >> amt) | (S[src] << (32 - amt))) & M32
        elif b0 < 0xB0:
            amt, b1 = b0 & 15, img[pc + 1]; pc += 2; dst, src = b1 >> 4, b1 & 15
            S[dst] = (S[src] >> amt) & M32
        elif b0 < 0xC0:
            mode, b1 = b0 & 3, img[pc + 1]; pc += 2; a, b = b1 >> 4, b1 & 15
            if mode == 0: S[a] = W[b]
            elif mode == 1: W[a] = S[b]
            else: S[a] = S[b]
        elif b0 < 0xD0:
            dst = b0 & 15; S[dst] = struct.unpack_from("<I", img, pc + 1)[0]; pc += 5
        elif b0 < 0xE0:
            sub, idx_p = b0 & 7, img[pc + 1] & 15; pc += 2
            y256 = int.from_bytes(struct.pack(">8I", *OUT), "little")
            if sub == 0: or_bits[idx_p] = (lut[(y256 >> (10 * idx_p)) & 0x3FF] >> 20) & 1
            elif sub == 1: t7 = (lut[(y256 >> 110) & 0x7F] >> 21) & 1
            elif sub == 2: c10 = (lut[sum(or_bits[k] << k for k in range(10))] >> 20) & 1
            elif sub == 3: all_nz = (lut[or_bits[10] | (t7 << 1) | (c10 << 2) | (all_nz << 3)] >> 33) & 1
            n_loads += 1
        else:
            raise ValueError("bad op")
    if pc != n_len: raise ValueError("trailing bytes")
    return struct.pack(">8I", *OUT), all_nz, n_loads


def not_dp3_117_lut(lut: list[int], y256: int, all_nz: int = 1) -> int:
    or_b = [(lut[(y256 >> (10 * k)) & 0x3FF] >> 20) & 1 for k in range(11)]
    t7 = (lut[(y256 >> 110) & 0x7F] >> 21) & 1
    c10 = (lut[sum(or_b[k] << k for k in range(10))] >> 20) & 1
    return (lut[or_b[10] | (t7 << 1) | (c10 << 2) | (all_nz << 3)] >> 33) & 1


def verify_unit_and_isa(lut: list[int], img_hot: bytes, img_cold: bytes, seeds: list[bytes]) -> dict:
    for idx in range(2048):
        w = lut[idx]
        a3, b3, c3 = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7
        if (w & 0x3F) != ((idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)): raise ValueError("f0")
        if ((w >> 6) & 0x1F) != (a3 + b3 + c3 + ((idx >> 9) & 3)): raise ValueError("f1")
        if ((w >> 11) & 7) != (a3 ^ b3 ^ c3): raise ValueError("f2")
        if ((w >> 14) & 7) != ((a3 & b3) ^ ((~a3 & 7) & c3)): raise ValueError("f3")
        if ((w >> 17) & 7) != ((a3 & b3) ^ (a3 & c3) ^ (b3 & c3)): raise ValueError("f4")
        if ((w >> 20) & 1) != (1 if (idx & 0x3FF) != 0 else 0): raise ValueError("f5")
        if ((w >> 21) & 1) != (1 if (((idx & 0x1F) != 0) or (((idx >> 5) & 1) and ((idx >> 6) & 1))) else 0): raise ValueError("f6")
        if ((w >> 22) & 0x3FF) != (((idx & 0x3FF) + 1) & 0x3FF): raise ValueError("f7")
        if ((w >> 32) & 1) != (1 if (idx & 0x3FF) != 1023 else 0): raise ValueError("f8")
        if ((w >> 33) & 1) != (((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)): raise ValueError("f9")
    lo, steps = 0, 0
    while True:
        steps += 1; w = lut[lo]; cont = (w >> 32) & 1; lo = (w >> 22) & 0x3FF
        if not cont: break
    if steps != 1024 or lo != 0: raise ValueError("LUT counter fail")
    for b in range(256):
        if not_dp3_117_lut(lut, 1 << b, 1) != (1 if b < 115 else 0): raise ValueError("NotDP bit fail")
    for nib in range(16):
        y = nib << 113
        exp = 0 if ((y & ((1 << 115) - 1)) == 0 and ((y >> 115) & 3) != 3) else 1
        if not_dp3_117_lut(lut, y, 1) != exp or not_dp3_117_lut(lut, y, 0) != 0: raise ValueError("NotDP nib fail")
    if len(img_hot) != EXPECTED_HOT_LEN or hashlib.sha256(img_hot).hexdigest() != EXPECTED_HOT_SHA: raise ValueError("Hot img mismatch")
    if len(img_cold) != EXPECTED_COLD_LEN or hashlib.sha256(img_cold).hexdigest() != EXPECTED_COLD_SHA: raise ValueError("Cold img mismatch")
    # 320/320 stateless decoded binary-image emulations (256 hot + 64 cold)
    for i in range(256):
        m = seeds[i]
        out_h, nz, nl = emulate_sha256_isa(img_hot, lut, m, 1)
        ref = hashlib.sha256(m).digest()
        if out_h != ref or nl != 7502: raise ValueError("Hot decode mismatch")
        y256 = int.from_bytes(out_h, "little")
        is_dp = ((y256 & ((1 << 115) - 1)) == 0) and (((y256 >> 115) & 3) != 3)
        if nz != (0 if is_dp else 1): raise ValueError("Hot NotDP mismatch")
        out_h0, nz0, _ = emulate_sha256_isa(img_hot, lut, m, 0)
        if out_h0 != ref or nz0 != 0: raise ValueError("all_nz=0 monotonicity fail")
    for i in range(64):
        m = hashlib.sha256(b"cold:" + seeds[i]).digest()
        out_c, _, nl = emulate_sha256_isa(img_cold, lut, m, 1)
        if out_c != hashlib.sha256(m).digest() or nl != 7488: raise ValueError("Cold decode mismatch")
    for a, b in ((0, 0), (1, 0), ((1 << 64) - 1, 1), (1 << 64, (1 << 64) - 1), ((1 << 117) - 1, (1 << 111) + 7), (384 << 111, 17)):
        alo, ahi = a & ((1 << 64) - 1), a >> 64; blo, bhi = b & ((1 << 64) - 1), b >> 64
        if a >= b:
            br = 1 if alo < blo else 0
            if (((ahi - bhi - br) & ((1 << 64) - 1)) << 64) | ((alo - blo) & ((1 << 64) - 1)) != a - b: raise ValueError("u128_sub fail")
        nlo = (alo + 1) & ((1 << 64) - 1); nhi = (ahi + (1 if nlo == 0 else 0)) & ((1 << 64) - 1)
        if (nhi << 64) | nlo != a + 1: raise ValueError("u128_add1 fail")
    return {"hot_bytes": len(img_hot), "cold_bytes": len(img_cold), "decoded_emulations_ok": 320}


def verify_mini_phase23_twopass(seeds: list[bytes]) -> dict:
    """Mini 12-bit batched Phase-2 (packed 64-bit DP_TABLE ONLY, zero DP_LEN array!) + two-pass Phase-3
    (Pass 3a-1 measures exact len1 & verifies x_dp; Pass 3a-2 records aligned CKPT1; binary search + batched lockstep)."""
    def step12(x: int) -> int:
        return int.from_bytes(hashlib.sha256(x.to_bytes(32, "little")).digest()[:2], "little") & 0xFFF
    def is_dp_mini(x: int) -> bool:
        return (x & 0x7) == 0
    BATCH_M, SUPER_M, STRIDE_M, N_SLOTS = 8, 16, 16, 128
    extracted = 0
    for t in range(4):
        s0 = int.from_bytes(seeds[t][:2], "little") & 0xFFF
        dp_tbl = [0] * N_SLOTS  # NO dp_len array!
        hit = None
        for tid in range(64):
            cur = s0 ^ tid; ckpt2 = [cur]; steps = 0; found = False
            while steps < 256:
                snap = cur; all_nz = 1
                for _ in range(SUPER_M):
                    cur = step12(cur)
                    if is_dp_mini(cur): all_nz = 0
                if all_nz == 0:
                    bcur = snap
                    for bi in range(SUPER_M // BATCH_M):
                        bsnap = bcur; bnz = 1
                        for _ in range(BATCH_M):
                            bcur = step12(bcur)
                            if is_dp_mini(bcur): bnz = 0
                        if bnz == 0:
                            c = bsnap
                            for si in range(1, BATCH_M + 1):
                                c = step12(c)
                                if is_dp_mini(c): steps += bi * BATCH_M + si; cur = c; found = True; break
                            break
                else:
                    steps += SUPER_M
                    if steps % STRIDE_M == 0: ckpt2.append(cur)
                if found: break
            if not found: continue
            bkt = (cur >> 5) & (N_SLOTS - 1)
            for probe in range(N_SLOTS):
                slot = (bkt + probe) & (N_SLOTS - 1)
                ent = dp_tbl[slot]
                if (ent >> 63) == 0:
                    dp_tbl[slot] = (1 << 63) | (cur << 13) | tid; break
                if ((ent >> 13) & 0xFFF) == cur:
                    hit = (s0, ent & 0x1FFF, tid, steps, ckpt2, cur); break
            if hit is not None: break
        if hit is None: raise ValueError("Mini Phase 2 no hit")
        s0, tid1, tid2, len2, ckpt2, x_dp = hit
        # Pass 3a-1: measure exact len1 by replaying tid1 until first DP!
        c1 = s0 ^ tid1; len1 = 0
        for st in range(1, 257):
            c1 = step12(c1)
            if is_dp_mini(c1): len1 = st; break
        if c1 != x_dp or len1 == 0: raise ValueError("Pass 3a-1 len1 mismatch")
        # Pass 3a-2: replay tid1 recording aligned CKPT1
        if len1 >= len2:
            delta = len1 - len2; c1 = s0 ^ tid1; ckpt1 = []
            for st in range(len1 + 1):
                if st >= delta and (st - delta) % STRIDE_M == 0: ckpt1.append(c1)
                if st < len1: c1 = step12(c1)
            if ckpt1[0] == ckpt2[0]: extracted += 1; continue
            lo_k, hi_k = 0, len(ckpt1) - 1
            while lo_k + 1 < hi_k:
                mid = (lo_k + hi_k) // 2
                if ckpt1[mid] == ckpt2[mid]: hi_k = mid
                else: lo_k = mid
            p1, p2 = ckpt1[lo_k], ckpt2[lo_k]; rem = min(STRIDE_M, len2 - lo_k * STRIDE_M)
        else:
            delta = len2 - len1; q, r = divmod(delta, STRIDE_M)
            c1 = s0 ^ tid1; ckpt1 = [c1]
            for st in range(1, len1 + 1):
                c1 = step12(c1)
                if (st + r) % STRIDE_M == 0: ckpt1.append(c1)
            if len(ckpt1) == 1 or ckpt1[1] == ckpt2[q + 1]:
                p1 = s0 ^ tid1; p2 = ckpt2[q]
                for _ in range(r): p2 = step12(p2)
                rem = min(STRIDE_M, len1)
            else:
                lo_k, hi_k = 1, len(ckpt1) - 1
                while lo_k + 1 < hi_k:
                    mid = (lo_k + hi_k) // 2
                    if ckpt1[mid] == ckpt2[q + mid]: hi_k = mid
                    else: lo_k = mid
                p1, p2 = ckpt1[lo_k], ckpt2[q + lo_k]; rem = STRIDE_M
        if p1 == p2: extracted += 1; continue
        done = False; st = 0
        while st < rem and not done:
            s1, s2 = p1, p2; step_n = min(BATCH_M, rem - st)
            for _ in range(step_n): p1 = step12(p1); p2 = step12(p2)
            if p1 == p2:
                q1, q2 = s1, s2
                for _ in range(step_n):
                    n1, n2 = step12(q1), step12(q2)
                    if n1 == n2:
                        if q1 == q2 or step12(q1) != step12(q2): raise ValueError("Bad collision")
                        done = True; break
                    q1, q2 = n1, n2
            st += step_n
        if not done: raise ValueError("Mini lockstep failed")
        extracted += 1
    return {"mini_phase23_ok": extracted}


def main() -> None:
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    seeds = [bytes.fromhex(t["seed"]) for t in trials]
    if len(seeds) < 4: raise ValueError("Need >= 4 trials")
    lut = build_sha256_lut11()
    img_hot = compile_sha256_r64_isa(hot=True)
    img_cold = compile_sha256_r64_isa(hot=False)
    u_info = verify_unit_and_isa(lut, img_hot, img_cold, seeds if len(seeds) >= 256 else [hashlib.sha256(f"s{i}".encode()).digest() for i in range(256)])
    m_info = verify_mini_phase23_twopass(seeds)

    rs_ones = rs_bits = rs_ham_sum = rs_ham_pairs = 0
    for t in range(4):
        s0_int = int.from_bytes(seeds[t], "little")
        outs = []
        for tid in range(64):
            y = int.from_bytes(hashlib.sha256((s0_int ^ tid).to_bytes(32, "little")).digest(), "little")
            outs.append(y); rs_ones += y.bit_count(); rs_bits += 256
        if len(set(outs)) != 64: raise ValueError("Related-seed dup")
        for i in range(64):
            yi = outs[i]
            for j in range(i + 1, 64):
                rs_ham_sum += (yi ^ outs[j]).bit_count(); rs_ham_pairs += 1
    mean_ham = rs_ham_sum / rs_ham_pairs
    if abs(rs_ones - 0.5 * rs_bits) / math.sqrt(0.25 * rs_bits) > 6.0 or not (120.0 <= mean_ham <= 136.0):
        raise ValueError("Related-seed H1 fail")

    out_trials = []
    tot_evals = dp10_hits = 0
    bit_ones = [0] * 63
    nib_bins = [[0] * 16 for _ in range(4)]
    seen_pairs = set()
    for idx, t in enumerate(trials):
        cur = bytes.fromhex(t["seed"]); seen = {}; pair = (None, None)
        for _ in range(1500):
            dig = hashlib.sha256(cur).digest(); tot_evals += 1
            y256 = int.from_bytes(dig, "little")
            if (y256 & 0xFF) == 0 and ((y256 >> 8) & 3) != 3: dp10_hits += 1
            bt = (y256 >> 117) & ((1 << 63) - 1)
            for k in range(63):
                if (bt >> k) & 1: bit_ones[k] += 1
            for ni in range(4): nib_bins[ni][(bt >> (4 * ni)) & 0xF] += 1
            key = (dig[0] << 6) | (dig[1] >> 2)
            if key in seen and seen[key] != cur:
                a_hex, b_hex = seen[key].hex(), cur.hex()
                pk = (min(a_hex, b_hex), max(a_hex, b_hex))
                if pk in seen_pairs: raise ValueError("Duplicate pair")
                seen_pairs.add(pk); pair = (a_hex, b_hex); break
            seen[key] = cur; cur = dig
        if pair[0] is None: raise ValueError("14-bit walk cap exceeded")
        obs = {}
        if idx == 0:
            obs = {
                "hot_isa_bytes": u_info["hot_bytes"], "cold_isa_bytes": u_info["cold_bytes"],
                "decoded_emulations_ok": u_info["decoded_emulations_ok"],
                "mini_phase23_ok": m_info["mini_phase23_ok"],
                "related_seed_ones": rs_ones, "related_seed_mean_ham": round(mean_ham, 4),
            }
        out_trials.append({"trial": t["trial"], "message_a_hex": pair[0], "message_b_hex": pair[1], "observations": obs})

    if len(trials) >= 64:
        mean_walk = tot_evals / len(trials)
        if not (115.0 <= mean_walk <= 205.0): raise ValueError("Walk len out of range")
        exp_dp10 = tot_evals * (3.0 / 1024.0)
        if abs(dp10_hits - exp_dp10) / math.sqrt(exp_dp10 * (1.0 - 3.0 / 1024.0)) > 6.0: raise ValueError("DP10 z > 6")
        max_bit_z = max(abs(c - 0.5 * tot_evals) / math.sqrt(0.25 * tot_evals) for c in bit_ones)
        if max_bit_z > 6.0: raise ValueError("Bit63 z > 6")
        exp_bin = tot_evals / 16.0
        max_chi2 = max(sum(((b - exp_bin) ** 2) / exp_bin for b in bins) for bins in nib_bins)
        if max_chi2 > 60.0: raise ValueError("Nibble chi2 > 60")
        out_trials[0]["observations"].update({
            "total_evals": tot_evals, "mean_walk_len": round(mean_walk, 4),
            "dp10_hits": dp10_hits, "max_bit63_z": round(max_bit_z, 4), "max_nib_chi2": round(max_chi2, 4),
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
