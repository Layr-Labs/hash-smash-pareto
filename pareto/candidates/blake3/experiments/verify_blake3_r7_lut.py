#!/usr/bin/env python3
"""Deterministic organizer-executed verification for full 7-round BLAKE3 (`blake3-r7-prefix-v1`)
64 KiB `BLAKE3_LUT11`, 100% stateless-decoded prefix-free native binary ISA (`8,661` B Hot / `8,633` B Cold),
exact zero-false-positive `NotDP3_117`, zero-gate 10-bit LUT loop counters, `u128` packing/diff edges,
mini 12-bit batched Phase-2/3 checkpointed binary-search recovery (both Case 1 and Case 2), and
complete 5-part `H1-random-mapping-blake3-r7` witness statistics."""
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
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
M32 = 0xFFFFFFFF
_SCHED = []
_mi = list(range(16))
for _ in range(7):
    _SCHED.append(tuple(_mi))
    _mi = [_mi[i] for i in PERM]
SCHED = tuple(_SCHED)
UNPACK8 = struct.Struct("<8I").unpack
PACK8 = struct.Struct("<8I").pack
EXPECTED_HOT_LEN = 8661
EXPECTED_COLD_LEN = 8633
EXPECTED_HOT_SHA = "dbf236dbdeffadec61db1cbc6ce720d0912107e2f033b743ccc826b28ee09e06"
EXPECTED_COLD_SHA = "75907974aaa9495e845e71074c5c68ffa9e252b5a90bbdc03c7018361e8c17f9"

TAG_FUSED3, TAG_ADD3, TAG_XOR5, TAG_ADD2C, TAG_ROR32, TAG_NOT32, TAG_DP, TAG_HALT = range(8)


def blake3_r7_ref(msg32: bytes) -> bytes:
    m0, m1, m2, m3, m4, m5, m6, m7 = UNPACK8(msg32)
    m = (m0, m1, m2, m3, m4, m5, m6, m7, 0, 0, 0, 0, 0, 0, 0, 0)
    v0, v1, v2, v3, v4, v5, v6, v7 = IV
    v8, v9, v10, v11, v12, v13, v14, v15 = IV[0], IV[1], IV[2], IV[3], 0, 0, 32, 11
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


def build_lut11() -> list[int]:
    lut = [0] * 2048
    for idx in range(2048):
        f0 = (idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)
        f1 = (idx & 31) ^ ((idx >> 5) & 31)
        f2 = (idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3)
        fa, fb, fd, fc = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7, (idx >> 9) & 1
        fs = fa + fb + fc
        f3 = (fs & 7) | (((fs >> 3) & 1) << 3) | ((fd ^ (fs & 7)) << 4)
        f4 = 1 if (idx & 0x3FF) != 0 else 0
        f5 = 1 if (((idx & 0x1F) != 0) or (((idx >> 5) & 1) and ((idx >> 6) & 1))) else 0
        f6 = ((idx & 0x3FF) + 1) & 0x3FF
        f7 = 1 if (idx & 0x3FF) != 1023 else 0
        f8 = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        lut[idx] = f0 | (f1 << 6) | (f2 << 11) | (f3 << 16) | (f4 << 23) | (f5 << 24) | (f6 << 25) | (f7 << 35) | (f8 << 36)
    return lut


def compile_blake3_r7_isa(hot: bool) -> bytes:
    buf = bytearray()
    def e_fused(a, b, d, ch): buf.extend(((TAG_FUSED3 << 21) | (a << 17) | (b << 13) | (d << 9) | (ch << 5)).to_bytes(3, "big"))
    def e_add3(a, b, m, ch): buf.extend(((TAG_ADD3 << 21) | (a << 17) | (b << 13) | (m << 10) | (ch << 6)).to_bytes(3, "big"))
    def e_xor5(d, a, ch, om): buf.extend(((TAG_XOR5 << 13) | (d << 9) | (a << 5) | (ch << 2) | (om << 1)).to_bytes(2, "big"))
    def e_add2c(dst, ism, src, ch, imm5): buf.extend(((TAG_ADD2C << 21) | (dst << 17) | (ism << 16) | (src << 12) | (ch << 9) | (imm5 << 4)).to_bytes(3, "big"))
    def e_ror32(v, rot): buf.extend(((TAG_ROR32 << 13) | (v << 9) | (rot << 4)).to_bytes(2, "big"))
    def e_not32(dst, src, mask32):
        buf.extend(((TAG_NOT32 << 13) | (dst << 9) | (src << 5)).to_bytes(2, "big"))
        buf.extend(struct.pack("<I", mask32 & M32))
    def e_dp(sub, idx): buf.extend(((TAG_DP << 13) | (sub << 10) | (idx << 6)).to_bytes(2, "big"))

    midx = list(range(16))
    for r in range(7):
        glist = (
            (0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3), (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7),
            (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11), (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15),
        )
        for gi, (a, b, c, d, xi, yi) in enumerate(glist):
            mx_i, my_i = midx[xi], midx[yi]
            if r == 0 and gi < 4:
                k_ab = (IV[a] + IV[b]) & M32
                for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                    e_add2c(a, 1, mx_i, ch, (k_ab >> sh) & ((1 << wid) - 1))
                e_not32(d, a, (0, 0, 32, 11)[d - 12]); e_ror32(d, 16)
                k_c = IV[c - 8]
                for ch, (sh, wid) in enumerate(((0, 5), (5, 5), (10, 5), (15, 5), (20, 5), (25, 5), (30, 2))):
                    e_add2c(c, 0, d, ch, (k_c >> sh) & ((1 << wid) - 1))
                e_not32(b, c, IV[b]); e_ror32(b, 12)
                for ch in range(11): e_add3(a, b, my_i, ch)
                for ch in range(7): e_xor5(d, a, ch, 0)
                e_ror32(d, 8)
                for ch in range(11): e_fused(c, d, b, ch)
                e_ror32(b, 7)
            else:
                if mx_i >= 8:
                    for ch in range(11): e_fused(a, b, d, ch)
                else:
                    for ch in range(11): e_add3(a, b, mx_i, ch)
                    for ch in range(7): e_xor5(d, a, ch, 0)
                e_ror32(d, 16)
                for ch in range(11): e_fused(c, d, b, ch)
                e_ror32(b, 12)
                if my_i >= 8:
                    for ch in range(11): e_fused(a, b, d, ch)
                else:
                    for ch in range(11): e_add3(a, b, my_i, ch)
                    for ch in range(7): e_xor5(d, a, ch, 0)
                e_ror32(d, 8)
                for ch in range(11): e_fused(c, d, b, ch)
                e_ror32(b, 7)
        midx = [midx[i] for i in PERM]
    for i in range(8):
        for ch in range(7): e_xor5(i, i + 8, ch, 1)
    if hot:
        for ch in range(11): e_dp(0, ch)
        e_dp(1, 0); e_dp(2, 0); e_dp(3, 0)
    buf.append(TAG_HALT << 5)
    return bytes(buf)


def emulate_decoded_isa(img: bytes, lut: list[int], msg32: bytes, all_nz_in: int = 1) -> tuple[bytes, int, int]:
    """100% stateless binary-image decoder: zero BLAKE3 constants, zero schedule tables, zero metadata."""
    M = list(UNPACK8(msg32))
    V = [0] * 16; OUT = [0] * 8
    c1 = c2 = acc_s = acc_x = t7 = c10 = n_loads = pc = 0
    or_bits = [0] * 11; all_nz = all_nz_in
    n_len = len(img)
    while pc < n_len:
        tag = img[pc] >> 5
        if tag == TAG_HALT:
            pc += 1; break
        if tag == TAG_FUSED3:
            w = int.from_bytes(img[pc:pc + 3], "big"); pc += 3
            a, b, d, ch = (w >> 17) & 15, (w >> 13) & 15, (w >> 9) & 15, (w >> 5) & 15
            sh = ch * 3; wid = 2 if ch == 10 else 3; mask = (1 << wid) - 1
            if ch == 0: c1 = acc_s = acc_x = 0
            r = (lut[(c1 << 9) | (((V[d] >> sh) & mask) << 6) | (((V[b] >> sh) & mask) << 3) | ((V[a] >> sh) & mask)] >> 16) & 0x7F
            n_loads += 1; acc_s |= (r & mask) << sh; c1 = (r >> 3) & 1; acc_x |= ((r >> 4) & mask) << sh
            if ch == 10: V[a] = acc_s; V[d] = acc_x
        elif tag == TAG_ADD3:
            w = int.from_bytes(img[pc:pc + 3], "big"); pc += 3
            a, b, m, ch = (w >> 17) & 15, (w >> 13) & 15, (w >> 10) & 7, (w >> 6) & 15
            sh = ch * 3; wid = 2 if ch == 10 else 3; mask = (1 << wid) - 1
            if ch == 0: c2 = acc_s = 0
            r = (lut[(c2 << 9) | (((M[m] >> sh) & mask) << 6) | (((V[b] >> sh) & mask) << 3) | ((V[a] >> sh) & mask)] >> 11) & 0x1F
            n_loads += 1; acc_s |= (r & mask) << sh; c2 = (r >> 3) & 3
            if ch == 10: V[a] = acc_s
        elif tag == TAG_XOR5:
            w = int.from_bytes(img[pc:pc + 2], "big"); pc += 2
            d, a, ch, om = (w >> 9) & 15, (w >> 5) & 15, (w >> 2) & 7, (w >> 1) & 1
            sh = ch * 5; wid = 2 if ch == 6 else 5; mask = (1 << wid) - 1
            if ch == 0: acc_x = 0
            r = (lut[(((V[a] >> sh) & mask) << 5) | ((V[d] >> sh) & mask)] >> 6) & mask
            n_loads += 1; acc_x |= r << sh
            if ch == 6:
                if om == 0: V[d] = acc_x
                else: OUT[d] = acc_x
        elif tag == TAG_ADD2C:
            w = int.from_bytes(img[pc:pc + 3], "big"); pc += 3
            dst, ism, src, ch, imm5 = (w >> 17) & 15, (w >> 16) & 1, (w >> 12) & 15, (w >> 9) & 7, (w >> 4) & 31
            sh = ch * 5; wid = 2 if ch == 6 else 5; mask = (1 << wid) - 1
            if ch == 0: c1 = acc_s = 0
            xval = ((M[src] if ism else V[src]) >> sh) & mask
            r = lut[(c1 << 10) | (imm5 << 5) | xval] & 0x3F
            n_loads += 1; acc_s |= (r & mask) << sh; c1 = (r >> 5) & 1
            if ch == 6: V[dst] = acc_s
        elif tag == TAG_ROR32:
            w = int.from_bytes(img[pc:pc + 2], "big"); pc += 2
            v, rot = (w >> 9) & 15, (w >> 4) & 31
            V[v] = ((V[v] >> rot) | (V[v] << (32 - rot))) & M32
        elif tag == TAG_NOT32:
            w = int.from_bytes(img[pc:pc + 2], "big"); pc += 2
            dst, src = (w >> 9) & 15, (w >> 5) & 15
            mask32 = struct.unpack_from("<I", img, pc)[0]; pc += 4
            V[dst] = V[src] ^ mask32
        elif tag == TAG_DP:
            w = int.from_bytes(img[pc:pc + 2], "big"); pc += 2
            sub, idx_p = (w >> 10) & 7, (w >> 6) & 15
            y256 = sum(OUT[i] << (32 * i) for i in range(8))
            if sub == 0: or_bits[idx_p] = (lut[(y256 >> (10 * idx_p)) & 0x3FF] >> 23) & 1
            elif sub == 1: t7 = (lut[(y256 >> 110) & 0x7F] >> 24) & 1
            elif sub == 2: c10 = (lut[sum(or_bits[k] << k for k in range(10))] >> 23) & 1
            elif sub == 3: all_nz = (lut[or_bits[10] | (t7 << 1) | (c10 << 2) | (all_nz << 3)] >> 36) & 1
            n_loads += 1
        else:
            raise ValueError(f"bad tag {tag}")
    if pc != n_len:
        raise ValueError("trailing bytes in ISA image")
    return PACK8(*OUT), all_nz, n_loads


def not_dp3_117_lut(lut: list[int], y256: int, all_nz: int = 1) -> int:
    or_b = [(lut[(y256 >> (10 * k)) & 0x3FF] >> 23) & 1 for k in range(11)]
    t7 = (lut[(y256 >> 110) & 0x7F] >> 24) & 1
    c10 = (lut[sum(or_b[k] << k for k in range(10))] >> 23) & 1
    return (lut[or_b[10] | (t7 << 1) | (c10 << 2) | (all_nz << 3)] >> 36) & 1


def verify_unit_and_isa(lut: list[int], img_hot: bytes, img_cold: bytes, seeds: list[bytes]) -> dict:
    for idx in range(2048):
        w = lut[idx]
        if (w & 0x3F) != ((idx & 31) + ((idx >> 5) & 31) + ((idx >> 10) & 1)): raise ValueError("f0")
        if ((w >> 6) & 0x1F) != ((idx & 31) ^ ((idx >> 5) & 31)): raise ValueError("f1")
        if ((w >> 11) & 0x1F) != ((idx & 7) + ((idx >> 3) & 7) + ((idx >> 6) & 7) + ((idx >> 9) & 3)): raise ValueError("f2")
        fa, fb, fd, fc = idx & 7, (idx >> 3) & 7, (idx >> 6) & 7, (idx >> 9) & 1
        fs = fa + fb + fc
        if ((w >> 16) & 0x7F) != ((fs & 7) | (((fs >> 3) & 1) << 3) | ((fd ^ (fs & 7)) << 4)): raise ValueError("f3")
        if ((w >> 23) & 1) != (1 if (idx & 0x3FF) != 0 else 0): raise ValueError("f4")
        if ((w >> 24) & 1) != (1 if (((idx & 0x1F) != 0) or (((idx >> 5) & 1) and ((idx >> 6) & 1))) else 0): raise ValueError("f5")
        if ((w >> 25) & 0x3FF) != (((idx & 0x3FF) + 1) & 0x3FF): raise ValueError("f6")
        if ((w >> 35) & 1) != (1 if (idx & 0x3FF) != 1023 else 0): raise ValueError("f7")
        if ((w >> 36) & 1) != (((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)): raise ValueError("f8")
    lo, steps = 0, 0
    while True:
        steps += 1
        w = lut[lo]
        cont = (w >> 35) & 1
        lo = (w >> 25) & 0x3FF
        if not cont:
            break
    if steps != 1024 or lo != 0:
        raise ValueError("LUT counter fail")
    for b in range(256):
        if not_dp3_117_lut(lut, 1 << b, 1) != (1 if b < 115 else 0):
            raise ValueError("NotDP single-bit fail")
    for nib in range(16):
        y = nib << 113
        exp = 0 if ((y & ((1 << 115) - 1)) == 0 and ((y >> 115) & 3) != 3) else 1
        if not_dp3_117_lut(lut, y, 1) != exp or not_dp3_117_lut(lut, y, 0) != 0:
            raise ValueError("NotDP nibble fail")
    if len(img_hot) != EXPECTED_HOT_LEN or hashlib.sha256(img_hot).hexdigest() != EXPECTED_HOT_SHA:
        raise ValueError("Hot image mismatch")
    if len(img_cold) != EXPECTED_COLD_LEN or hashlib.sha256(img_cold).hexdigest() != EXPECTED_COLD_SHA:
        raise ValueError("Cold image mismatch")
    for i in range(256):
        m = seeds[i]
        out_h, nz, nl = emulate_decoded_isa(img_hot, lut, m, 1)
        ref = blake3_r7_ref(m)
        if out_h != ref or nl != 2866:
            raise ValueError("Hot decode mismatch")
        y256 = int.from_bytes(out_h, "little")
        is_dp = ((y256 & ((1 << 115) - 1)) == 0) and (((y256 >> 115) & 3) != 3)
        if nz != (0 if is_dp else 1):
            raise ValueError("Hot NotDP mismatch")
        out_h0, nz0, _ = emulate_decoded_isa(img_hot, lut, m, 0)
        if out_h0 != ref or nz0 != 0:
            raise ValueError("all_nz=0 monotonicity fail")
    for i in range(64):
        m = hashlib.sha256(b"cold:" + seeds[i]).digest()
        out_c, _, nl = emulate_decoded_isa(img_cold, lut, m, 1)
        if out_c != blake3_r7_ref(m) or nl != 2852:
            raise ValueError("Cold decode mismatch")
    for a, b in ((0, 0), (1, 0), ((1 << 64) - 1, 1), (1 << 64, (1 << 64) - 1), ((1 << 117) - 1, (1 << 111) + 7), (384 << 111, 17)):
        alo, ahi = a & ((1 << 64) - 1), a >> 64
        blo, bhi = b & ((1 << 64) - 1), b >> 64
        if a >= b:
            br = 1 if alo < blo else 0
            dlo = (alo - blo) & ((1 << 64) - 1); dhi = (ahi - bhi - br) & ((1 << 64) - 1)
            if (dhi << 64) | dlo != a - b: raise ValueError("u128_sub fail")
        nlo = (alo + 1) & ((1 << 64) - 1); nhi = (ahi + (1 if nlo == 0 else 0)) & ((1 << 64) - 1)
        if (nhi << 64) | nlo != a + 1: raise ValueError("u128_add1 fail")
    return {"hot_bytes": len(img_hot), "cold_bytes": len(img_cold), "decoded_emulations_ok": 320}


def verify_mini_phase23(seeds: list[bytes]) -> dict:
    def step12(x: int) -> int:
        return int.from_bytes(blake3_r7_ref(x.to_bytes(32, "little"))[:2], "little") & 0xFFF
    def is_dp_mini(x: int) -> bool:
        return (x & 0x7) == 0
    BATCH_M, SUPER_M, STRIDE_M, N_SLOTS = 8, 16, 16, 128
    extracted = 0
    saw_c1 = saw_c2 = False
    for t in range(4):
        s0 = int.from_bytes(seeds[t][:2], "little") & 0xFFF
        dp_tbl = [0] * N_SLOTS; dp_len = [0] * N_SLOTS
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
                                if is_dp_mini(c):
                                    steps += bi * BATCH_M + si; cur = c; found = True; break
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
                    dp_tbl[slot] = (1 << 63) | (cur << 13) | tid; dp_len[slot] = steps; break
                if ((ent >> 13) & 0xFFF) == cur:
                    hit = (s0, ent & 0x1FFF, dp_len[slot], tid, steps, ckpt2, cur); break
            if hit is not None: break
        if hit is None: raise ValueError("Mini Phase 2 no hit")
        s0, tid1, len1, tid2, len2, ckpt2, x_dp = hit
        if len1 >= len2:
            saw_c1 = True
            delta = len1 - len2; c1 = s0 ^ tid1; ckpt1 = []
            for st in range(len1 + 1):
                if st >= delta and (st - delta) % STRIDE_M == 0: ckpt1.append(c1)
                if st < len1: c1 = step12(c1)
            if c1 != x_dp: raise ValueError("C1 replay mismatch")
            if ckpt1[0] == ckpt2[0]:
                extracted += 1; continue
            lo_k, hi_k = 0, len(ckpt1) - 1
            while lo_k + 1 < hi_k:
                mid = (lo_k + hi_k) // 2
                if ckpt1[mid] == ckpt2[mid]: hi_k = mid
                else: lo_k = mid
            p1, p2 = ckpt1[lo_k], ckpt2[lo_k]; rem = min(STRIDE_M, len2 - lo_k * STRIDE_M)
        else:
            saw_c2 = True
            delta = len2 - len1; q, r = divmod(delta, STRIDE_M)
            c1 = s0 ^ tid1; ckpt1 = [c1]
            for st in range(1, len1 + 1):
                c1 = step12(c1)
                if (st + r) % STRIDE_M == 0: ckpt1.append(c1)
            if c1 != x_dp: raise ValueError("C2 replay mismatch")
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
        if p1 == p2:
            extracted += 1; continue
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
    return {"mini_phase23_ok": extracted, "saw_case1": int(saw_c1), "saw_case2": int(saw_c2)}


def main() -> None:
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    seeds = [bytes.fromhex(t["seed"]) for t in trials]
    if len(seeds) < 4:
        raise ValueError("Need >= 4 trials")
    lut = build_lut11()
    img_hot = compile_blake3_r7_isa(hot=True)
    img_cold = compile_blake3_r7_isa(hot=False)
    u_info = verify_unit_and_isa(lut, img_hot, img_cold, seeds if len(seeds) >= 256 else [hashlib.sha256(f"s{i}".encode()).digest() for i in range(256)])
    m_info = verify_mini_phase23(seeds)

    rs_ones = rs_bits = rs_ham_sum = rs_ham_pairs = 0
    for t in range(4):
        s0_int = int.from_bytes(seeds[t], "little")
        outs = []
        for tid in range(64):
            y = int.from_bytes(blake3_r7_ref((s0_int ^ tid).to_bytes(32, "little")), "little")
            outs.append(y); rs_ones += y.bit_count(); rs_bits += 256
        if len(set(outs)) != 64: raise ValueError("Related-seed dup")
        for i in range(64):
            yi = outs[i]
            for j in range(i + 1, 64):
                rs_ham_sum += (yi ^ outs[j]).bit_count(); rs_ham_pairs += 1
    mean_ham = rs_ham_sum / rs_ham_pairs
    rs_z = abs(rs_ones - 0.5 * rs_bits) / math.sqrt(0.25 * rs_bits)
    if rs_z > 6.0 or not (120.0 <= mean_ham <= 136.0):
        raise ValueError("Related-seed H1 fail")

    out_trials = []
    tot_evals = dp10_hits = 0
    bit_ones = [0] * 63
    nib_bins = [[0] * 16 for _ in range(4)]
    seen_pairs = set()
    for idx, t in enumerate(trials):
        cur = bytes.fromhex(t["seed"]); seen = {}; pair = (None, None)
        for _ in range(1500):
            dig = blake3_r7_ref(cur); tot_evals += 1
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
