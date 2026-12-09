# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for 24-round SHA3-256
using unfused A' = A ^ D, the unified 67-bit Phase-0 32 MiB KECCAK_LUT20[0..2^20-1],
fixed-width 16/32-bit native wire-bank ISA (1 primitive per instruction, explicit inline
64-bit immediates, separate NOT1_BIT, zero runtime PI/RHO/RC table), pure-Boolean add8/ne8
RunBatch (B = 65,536, peak RAM <= 1,079,541,344 B < 2 GiB), and 3-level batched Phase 2/3.

Only Python's standard library is used. Deterministically driven by organizer seeds.
"""

from array import array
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

# 60 disjoint 64-wire banks: 0..24=W_A, 25..49=B, 50..54=C, 55..59=D
NOT1_BANKS = (0, 51, 4, 16)  # W_A[0], C[1], W_A[4], W_A[16]

EXPECTED_HOT_BYTES = 15958
EXPECTED_COLD_BYTES = 15944
EXPECTED_HOT_SHA256 = "371d32bee1e10cafb30e6ef530130a7d72da5ccb76deb520d3a4a94357547345"
EXPECTED_COLD_SHA256 = "b42f5e4be80a8cae7435ebe05d35209150f606bc5b567e52d4cb6e1846e8f62c"


def build_and_verify_keccak_lut20():
    """Phase-0 BuildKeccakLut20(): literally materialize all 1,048,576 67-bit words of
    KECCAK_LUT20[0..2^20-1] at aligned word addresses 0x00000..0xFFFFF (byte base 0x00000000,
    32 MiB; upper 189 bits of each 256-bit word are 0) and verify exhaustively.
    """
    chi5_t = [0] * 32
    par5_t = [0] * 32
    for v in range(32):
        c = 0
        for j in range(5):
            bj = (v >> j) & 1
            bj1 = (v >> ((j + 1) % 5)) & 1
            bj2 = (v >> ((j + 2) % 5)) & 1
            c |= (bj ^ ((1 ^ bj1) & bj2)) << j
        chi5_t[v] = c
        par5_t[v] = (v ^ (v >> 1) ^ (v >> 2) ^ (v >> 3) ^ (v >> 4)) & 1

    d_slice_t = [0] * 1024
    for cur in range(32):
        rot_l = ((cur << 1) | (cur >> 4)) & 31
        for prev in range(32):
            rot_r = ((prev >> 1) | ((prev & 1) << 4)) & 31
            d_slice_t[cur | (prev << 5)] = rot_l ^ rot_r

    ad6_t = [(a ^ (31 if d else 0)) for d in range(2) for a in range(32)]

    lo_chi_par_d0 = [0] * 1024
    hi_chi_par_d2 = [0] * 1024
    for v in range(1024):
        s0 = v & 31
        s1 = (v >> 5) & 31
        c0 = chi5_t[s0] | (chi5_t[s1] << 5)
        p0 = par5_t[s0] | (par5_t[s1] << 1)
        d0 = d_slice_t[s1 | (s0 << 5)]
        lo_chi_par_d0[v] = c0 | (p0 << 20) | (d0 << 24)
        hi_chi_par_d2[v] = (c0 << 10) | (p0 << 22) | (d0 << 34)

    lut_w0 = array("Q", [0]) * 1048576
    lut_w1 = bytearray(1048576)

    for hi in range(1024):
        base_hi = hi_chi_par_d2[hi]
        s2 = hi & 31
        idx_hi = hi << 10
        for lo in range(1024):
            idx = idx_hi | lo
            s1 = lo >> 5
            d1 = d_slice_t[s2 | (s1 << 5)]
            g0 = idx & 63
            g1 = (idx >> 6) & 63
            g2 = (idx >> 12) & 63
            ad3 = ad6_t[g0] | (ad6_t[g1] << 5) | (ad6_t[g2] << 10)
            ad10 = lo ^ hi
            lut_w0[idx] = base_hi | lo_chi_par_d0[lo] | (d1 << 29) | (ad3 << 39) | (ad10 << 54)
            or20 = 1 if idx != 0 else 0
            tail17 = 1 if ((idx & 0x7FFF) != 0 or (((idx >> 15) & 1) & ((idx >> 16) & 1)) != 0) else 0
            comb7 = ((idx >> 6) & 1) & (1 if (idx & 0x3F) != 0 else 0)
            lut_w1[idx] = or20 | (tail17 << 1) | (comb7 << 2)

    # Exhaustive sweep over all 1,048,576 entries for w1 bounds, or20, and ad_pair10
    for idx in range(1048576):
        w1 = lut_w1[idx]
        if w1 > 7:
            raise ValueError("Unexpected upper bits in 67-bit KECCAK_LUT20 word")
        if (w1 & 1) != (1 if idx != 0 else 0):
            raise ValueError("LUT20 or20 mismatch")
        if (lut_w0[idx] >> 54) != ((idx & 1023) ^ (idx >> 10)):
            raise ValueError("LUT20 ad_pair10 mismatch")

    # Direct from-scratch full-67-bit recomputation on 4,096 deterministic edge + strided indices
    for i in range(4096):
        if i < 64:
            idx = i
        elif i < 128:
            idx = 0xFFFFF - (i - 64)
        else:
            idx = (i * 2654435761) & 0xFFFFF
        exp_chi = 0
        exp_par = 0
        for q in range(4):
            s = (idx >> (5 * q)) & 31
            for j in range(5):
                bj = (s >> j) & 1
                bj1 = (s >> ((j + 1) % 5)) & 1
                bj2 = (s >> ((j + 2) % 5)) & 1
                exp_chi |= (bj ^ ((1 ^ bj1) & bj2)) << (5 * q + j)
            exp_par |= (bin(s).count("1") & 1) << q
        exp_d = 0
        for t in range(3):
            prev = (idx >> (5 * t)) & 31
            cur = (idx >> (5 * (t + 1))) & 31
            for x in range(5):
                bit = ((cur >> ((x - 1) % 5)) & 1) ^ ((prev >> ((x + 1) % 5)) & 1)
                exp_d |= bit << (5 * t + x)
        exp_ad3 = 0
        for t in range(3):
            g = (idx >> (6 * t)) & 63
            a5 = g & 31
            d1 = (g >> 5) & 1
            for y in range(5):
                exp_ad3 |= (((a5 >> y) & 1) ^ d1) << (5 * t + y)
        exp_ad10 = (idx & 1023) ^ (idx >> 10)
        exp_w0 = exp_chi | (exp_par << 20) | (exp_d << 24) | (exp_ad3 << 39) | (exp_ad10 << 54)
        exp_w1 = (
            (1 if idx != 0 else 0)
            | ((1 if ((idx & 0x7FFF) != 0 or (((idx >> 15) & 1) & ((idx >> 16) & 1)) != 0) else 0) << 1)
            | ((((idx >> 6) & 1) & (1 if (idx & 0x3F) != 0 else 0)) << 2)
        )
        if lut_w0[idx] != exp_w0 or lut_w1[idx] != exp_w1:
            raise ValueError(f"LUT20 full-word recompute mismatch at idx={idx}")

    # Exhaustive dp_tail17 verification across all 16 nibble values for y[115..118]
    for low15 in (0, 1, 2, 0x4000, 0x7FFF):
        for nib in range(16):
            idx = low15 | (((nib >> 2) & 1) << 15) | (((nib >> 3) & 1) << 16)
            got = (lut_w1[idx] >> 1) & 1
            exp = 0 if (low15 == 0 and nib < 12) else 1
            if got != exp:
                raise ValueError(f"LUT20 dp_tail17 mismatch low15={low15} nib={nib}")
    return lut_w0, lut_w1


def build_static_image(include_dp):
    """Build the self-contained fixed-width 16/32-bit native binary image:
    1 primitive per instruction, explicit 8-byte inline u64 immediates (0x09),
    explicit 32-bit fixed_rotate[64] (0x06), separate NOT1_BIT (0x07), zero PI/RHO/RC in decoder.
    """
    buf = bytearray()
    # R0: canonical 32-byte input, constant-propagated theta_C, theta_D, A'=A^D, ROT_B, chi5, iota0
    for i in range(4):
        buf += bytes([0x08, i])
    for i in range(4):
        buf += bytes([0x08, 4 + i])
    buf += bytes([0x07, (1 << 6) | 63])
    buf += bytes([0x09, 54]) + struct.pack("<Q", 0x0000000000000006)
    for g in range(22):
        buf += bytes([0x02, g])
    for lane in range(4):
        for c in range(7):
            buf += bytes([0x04, lane * 7 + c])
    buf += bytes([0x08, 8])
    buf += bytes([0x07, (2 << 6) | 1])
    buf += bytes([0x07, (2 << 6) | 2])
    buf += bytes([0x08, 9])
    buf += bytes([0x07, (3 << 6) | 63])
    nonzero_r0 = {0, 1, 2, 3, 4, 16}
    for i in range(25):
        src = i if i in nonzero_r0 else (55 + (i % 5))
        buf += bytes([0x06, 25 + PI_DST[i], src, RHO[i]])
    for y in range(5):
        for q in range(16):
            buf += bytes([0x00, (y << 4) | q])
    rc0 = KECCAK_RC[0]
    for z in range(64):
        if (rc0 >> z) & 1:
            buf += bytes([0x07, (0 << 6) | z])

    # R1..R22: unfused A' = W_A ^ D before rho/pi
    for rnd in range(1, 23):
        for x in range(5):
            for q in range(16):
                buf += bytes([0x01, (x << 4) | q])
        for g in range(22):
            buf += bytes([0x02, g])
        for x in range(5):
            for g in range(22):
                buf += bytes([0x03, x * 22 + g])
        for i in range(25):
            buf += bytes([0x06, 25 + PI_DST[i], i, RHO[i]])
        for y in range(5):
            for q in range(16):
                buf += bytes([0x00, (y << 4) | q])
        rc = KECCAK_RC[rnd]
        for z in range(64):
            if (rc >> z) & 1:
                buf += bytes([0x07, (0 << 6) | z])

    # R23: only row y = 0 (lanes with PI_DST[i] < 5: i in {0, 6, 12, 18, 24})
    for x in range(5):
        for q in range(16):
            buf += bytes([0x01, (x << 4) | q])
    for g in range(22):
        buf += bytes([0x02, g])
    r23_lanes = [i for i in range(25) if PI_DST[i] < 5]
    for lane in r23_lanes:
        for c in range(7):
            buf += bytes([0x04, lane * 7 + c])
    for lane in r23_lanes:
        buf += bytes([0x06, 25 + PI_DST[lane], lane, RHO[lane]])
    for q in range(16):
        buf += bytes([0x00, (0 << 4) | q])
    rc23 = KECCAK_RC[23]
    for z in range(64):
        if (rc23 >> z) & 1:
            buf += bytes([0x07, (0 << 6) | z])

    if include_dp:
        for sub in range(7):
            buf += bytes([0x05, sub])

    return bytes(buf)


class StaticKeccak20Kernel:
    """Decodes, audits, and executes the fixed-width 16/32-bit native binary image."""

    def __init__(self, image_bytes, include_dp):
        self.image_data = image_bytes
        self.image_bytes = len(image_bytes)
        self.image_sha256 = hashlib.sha256(image_bytes).hexdigest()
        self.include_dp = include_dp
        self.chi_count = 0
        self.c_count = 0
        self.d_count = 0
        self.ad3_count = 0
        self.ad10_count = 0
        self.dp_count = 0
        self.rot64_count = 0
        self.not1_count = 0
        self.mov64_count = 0
        self.imm64_count = 0
        self.total_instructions = 0
        self._audit_image()

    def _audit_image(self):
        img = self.image_data
        pc = 0
        n = len(img)
        while pc < n:
            op = img[pc]
            self.total_instructions += 1
            if op == 0x00:
                arg = img[pc + 1]; pc += 2
                if (arg >> 4) >= 5:
                    raise ValueError("CHI5_QUAD row out of range")
                self.chi_count += 1
            elif op == 0x01:
                arg = img[pc + 1]; pc += 2
                if (arg >> 4) >= 5:
                    raise ValueError("C_QUAD col out of range")
                self.c_count += 1
            elif op == 0x02:
                g = img[pc + 1]; pc += 2
                if g >= 22:
                    raise ValueError("D_TRIPLE group out of range")
                self.d_count += 1
            elif op == 0x03:
                arg = img[pc + 1]; pc += 2
                if arg >= 110:
                    raise ValueError("AD_COL3 operand out of range")
                self.ad3_count += 1
            elif op == 0x04:
                arg = img[pc + 1]; pc += 2
                if arg >= 175:
                    raise ValueError("AD_PAIR10 operand out of range")
                self.ad10_count += 1
            elif op == 0x05:
                sub = img[pc + 1]; pc += 2
                if sub >= 7:
                    raise ValueError("DP_LUT sub out of range")
                self.dp_count += 1
            elif op == 0x06:
                dst, src, sh = img[pc + 1], img[pc + 2], img[pc + 3]; pc += 4
                if not (25 <= dst < 50) or src >= 60 or sh >= 64:
                    raise ValueError("ROT_B operand out of range")
                self.rot64_count += 1
            elif op == 0x07:
                arg = img[pc + 1]; pc += 2
                if (arg >> 6) >= 4:
                    raise ValueError("NOT1_BIT bank out of range")
                self.not1_count += 1
            elif op == 0x08:
                arg = img[pc + 1]; pc += 2
                if arg >= 10:
                    raise ValueError("MOV64 operand out of range")
                self.mov64_count += 1
            elif op == 0x09:
                bank = img[pc + 1]; pc += 10
                if bank >= 60:
                    raise ValueError("LOAD_IMM64 bank out of range")
                self.imm64_count += 1
            else:
                raise ValueError(f"Unknown opcode 0x{op:02x}")
        if pc != n:
            raise ValueError("Image decode misalignment")
        self.load256_count = (
            self.chi_count + self.c_count + self.d_count
            + self.ad3_count + self.ad10_count + self.dp_count
        )
        self.total_boolean_gates = 0
        exp_bytes = EXPECTED_HOT_BYTES if self.include_dp else EXPECTED_COLD_BYTES
        exp_sha = EXPECTED_HOT_SHA256 if self.include_dp else EXPECTED_COLD_SHA256
        exp_loads = 6714 if self.include_dp else 6707
        exp_insns = 7395 if self.include_dp else 7388
        if self.image_bytes != exp_bytes or self.image_sha256 != exp_sha:
            raise ValueError(f"Image size/SHA256 mismatch: {self.image_bytes} / {self.image_sha256}")
        if (
            self.total_instructions != exp_insns
            or self.mov64_count != 10
            or self.imm64_count != 1
            or self.rot64_count != 580
            or self.not1_count != 90
            or self.chi_count != 1856
            or self.c_count != 1840
            or self.d_count != 528
            or self.ad3_count != 2420
            or self.ad10_count != 63
            or self.load256_count != exp_loads
        ):
            raise ValueError("Exact native op count mismatch")

    def execute_emulated(self, msg32, lut_w0, lut_w1, all_nz_in=1):
        """Literally decode and execute the serialized binary image on 60 disjoint 64-wire banks."""
        x_words = struct.unpack("<4Q", msg32)
        banks = [0] * 60
        nz = [0] * 6
        all_nz = all_nz_in
        img = self.image_data
        pc = 0
        n = len(img)
        M64 = 0xFFFFFFFFFFFFFFFF
        not1_banks = NOT1_BANKS

        while pc < n:
            op = img[pc]
            if op == 0x03:  # AD_COL3 (most frequent)
                arg = img[pc + 1]; pc += 2
                x = arg // 22; g = arg % 22
                z_base = g * 3
                cnt = 3 if g < 21 else 1
                idx = 0
                b0 = banks[x]; b1 = banks[x + 5]; b2 = banks[x + 10]
                b3 = banks[x + 15]; b4 = banks[x + 20]; bd = banks[55 + x]
                for t in range(cnt):
                    zt = z_base + t
                    g6 = (
                        ((b0 >> zt) & 1)
                        | (((b1 >> zt) & 1) << 1)
                        | (((b2 >> zt) & 1) << 2)
                        | (((b3 >> zt) & 1) << 3)
                        | (((b4 >> zt) & 1) << 4)
                        | (((bd >> zt) & 1) << 5)
                    )
                    idx |= g6 << (6 * t)
                ad15 = (lut_w0[idx] >> 39) & 0x7FFF
                for t in range(cnt):
                    zt = z_base + t
                    at = (ad15 >> (5 * t)) & 31
                    bm = ~(1 << zt) & M64
                    b0 = (b0 & bm) | ((at & 1) << zt)
                    b1 = (b1 & bm) | (((at >> 1) & 1) << zt)
                    b2 = (b2 & bm) | (((at >> 2) & 1) << zt)
                    b3 = (b3 & bm) | (((at >> 3) & 1) << zt)
                    b4 = (b4 & bm) | (((at >> 4) & 1) << zt)
                banks[x] = b0; banks[x + 5] = b1; banks[x + 10] = b2
                banks[x + 15] = b3; banks[x + 20] = b4
            elif op == 0x00:  # CHI5_QUAD
                arg = img[pc + 1]; pc += 2
                y = arg >> 4; z0 = (arg & 15) << 2
                rb = y * 5; bb = 25 + rb
                b0 = (banks[bb] >> z0) & 15
                b1 = (banks[bb + 1] >> z0) & 15
                b2 = (banks[bb + 2] >> z0) & 15
                b3 = (banks[bb + 3] >> z0) & 15
                b4 = (banks[bb + 4] >> z0) & 15
                idx = (
                    ((b0 & 1) | ((b1 & 1) << 1) | ((b2 & 1) << 2) | ((b3 & 1) << 3) | ((b4 & 1) << 4))
                    | ((((b0 >> 1) & 1) | (((b1 >> 1) & 1) << 1) | (((b2 >> 1) & 1) << 2) | (((b3 >> 1) & 1) << 3) | (((b4 >> 1) & 1) << 4)) << 5)
                    | ((((b0 >> 2) & 1) | (((b1 >> 2) & 1) << 1) | (((b2 >> 2) & 1) << 2) | (((b3 >> 2) & 1) << 3) | (((b4 >> 2) & 1) << 4)) << 10)
                    | ((((b0 >> 3) & 1) | (((b1 >> 3) & 1) << 1) | (((b2 >> 3) & 1) << 2) | (((b3 >> 3) & 1) << 3) | (((b4 >> 3) & 1) << 4)) << 15)
                )
                v = lut_w0[idx]
                cm = ~(0xF << z0) & M64
                for j in range(5):
                    bits = (
                        ((v >> j) & 1)
                        | (((v >> (5 + j)) & 1) << 1)
                        | (((v >> (10 + j)) & 1) << 2)
                        | (((v >> (15 + j)) & 1) << 3)
                    )
                    banks[rb + j] = (banks[rb + j] & cm) | (bits << z0)
            elif op == 0x01:  # C_QUAD
                arg = img[pc + 1]; pc += 2
                x = arg >> 4; z0 = (arg & 15) << 2
                a0 = (banks[x] >> z0) & 15
                a1 = (banks[x + 5] >> z0) & 15
                a2 = (banks[x + 10] >> z0) & 15
                a3 = (banks[x + 15] >> z0) & 15
                a4 = (banks[x + 20] >> z0) & 15
                idx = (
                    ((a0 & 1) | ((a1 & 1) << 1) | ((a2 & 1) << 2) | ((a3 & 1) << 3) | ((a4 & 1) << 4))
                    | ((((a0 >> 1) & 1) | (((a1 >> 1) & 1) << 1) | (((a2 >> 1) & 1) << 2) | (((a3 >> 1) & 1) << 3) | (((a4 >> 1) & 1) << 4)) << 5)
                    | ((((a0 >> 2) & 1) | (((a1 >> 2) & 1) << 1) | (((a2 >> 2) & 1) << 2) | (((a3 >> 2) & 1) << 3) | (((a4 >> 2) & 1) << 4)) << 10)
                    | ((((a0 >> 3) & 1) | (((a1 >> 3) & 1) << 1) | (((a2 >> 3) & 1) << 2) | (((a3 >> 3) & 1) << 3) | (((a4 >> 3) & 1) << 4)) << 15)
                )
                p4 = (lut_w0[idx] >> 20) & 15
                banks[50 + x] = (banks[50 + x] & (~(0xF << z0) & M64)) | (p4 << z0)
            elif op == 0x06:  # ROT_B
                dst = img[pc + 1]; src = img[pc + 2]; sh = img[pc + 3]; pc += 4
                v = banks[src]
                banks[dst] = ((v << sh) | (v >> (64 - sh))) & M64 if sh else v
            elif op == 0x02:  # D_TRIPLE
                g = img[pc + 1]; pc += 2
                z_base = g * 3
                c0 = banks[50]; c1 = banks[51]; c2 = banks[52]; c3 = banks[53]; c4 = banks[54]
                idx = 0
                for t in range(4):
                    zt = (z_base - 1 + t) & 63
                    s = (
                        ((c0 >> zt) & 1)
                        | (((c1 >> zt) & 1) << 1)
                        | (((c2 >> zt) & 1) << 2)
                        | (((c3 >> zt) & 1) << 3)
                        | (((c4 >> zt) & 1) << 4)
                    )
                    idx |= s << (5 * t)
                d15 = (lut_w0[idx] >> 24) & 0x7FFF
                cnt = 3 if g < 21 else 1
                d0 = banks[55]; d1 = banks[56]; d2 = banks[57]; d3 = banks[58]; d4 = banks[59]
                for t in range(cnt):
                    zt = z_base + t
                    dt = (d15 >> (5 * t)) & 31
                    bm = ~(1 << zt) & M64
                    d0 = (d0 & bm) | ((dt & 1) << zt)
                    d1 = (d1 & bm) | (((dt >> 1) & 1) << zt)
                    d2 = (d2 & bm) | (((dt >> 2) & 1) << zt)
                    d3 = (d3 & bm) | (((dt >> 3) & 1) << zt)
                    d4 = (d4 & bm) | (((dt >> 4) & 1) << zt)
                banks[55] = d0; banks[56] = d1; banks[57] = d2; banks[58] = d3; banks[59] = d4
            elif op == 0x07:  # NOT1_BIT
                arg = img[pc + 1]; pc += 2
                banks[not1_banks[arg >> 6]] ^= (1 << (arg & 63))
            elif op == 0x04:  # AD_PAIR10
                arg = img[pc + 1]; pc += 2
                lane = arg // 7; c = arg % 7
                z0 = c * 10
                w = 10 if c < 6 else 4
                m = (1 << w) - 1
                lo10 = (banks[lane] >> z0) & m
                hi10 = (banks[55 + (lane % 5)] >> z0) & m
                res = (lut_w0[lo10 | (hi10 << 10)] >> 54) & m
                banks[lane] = (banks[lane] & (~(m << z0) & M64)) | (res << z0)
            elif op == 0x08:  # MOV64
                arg = img[pc + 1]; pc += 2
                if arg < 4:
                    banks[arg] = x_words[arg]
                elif arg < 8:
                    banks[50 + (arg - 4)] = banks[arg - 4]
                elif arg == 8:
                    banks[4] = banks[59]
                elif arg == 9:
                    banks[16] = banks[56]
                else:
                    raise ValueError("Invalid MOV64")
            elif op == 0x05:  # DP_LUT
                sub = img[pc + 1]; pc += 2
                if sub < 5:
                    y_int = banks[0] | (banks[1] << 64) | (banks[2] << 128) | (banks[3] << 192)
                    nz[sub] = lut_w1[(y_int >> (20 * sub)) & 0xFFFFF] & 1
                elif sub == 5:
                    y_int = banks[0] | (banks[1] << 64) | (banks[2] << 128) | (banks[3] << 192)
                    idx = ((y_int >> 100) & 0x7FFF) | (((y_int >> 117) & 1) << 15) | (((y_int >> 118) & 1) << 16)
                    nz[5] = (lut_w1[idx] >> 1) & 1
                else:
                    idx = (
                        nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3)
                        | (nz[4] << 4) | (nz[5] << 5) | (all_nz << 6)
                    )
                    all_nz = (lut_w1[idx] >> 2) & 1
            elif op == 0x09:  # LOAD_IMM64
                bank = img[pc + 1]
                imm = struct.unpack_from("<Q", img, pc + 2)[0]
                pc += 10
                banks[bank] = imm
            else:
                raise ValueError(f"Unknown opcode 0x{op:02x}")
        return struct.pack("<4Q", banks[0], banks[1], banks[2], banks[3]), all_nz


def verify_dp_tail_exhaustively(hot_img, lut_w1):
    """Decode the final 14 bytes of EvalStepF_Hot (7 DP_LUT ops) and verify exact NotDP3_117."""
    tail = hot_img[-14:]
    expected = bytes([0x05, 0, 0x05, 1, 0x05, 2, 0x05, 3, 0x05, 4, 0x05, 5, 0x05, 6])
    if tail != expected:
        raise ValueError("Decoded NotDP3_117 tail bytes mismatch")

    def run_dp_tail(y_int, all_nz_in):
        nz = [0] * 6
        all_nz = all_nz_in
        for pos in range(0, 14, 2):
            sub = tail[pos + 1]
            if sub < 5:
                nz[sub] = lut_w1[(y_int >> (20 * sub)) & 0xFFFFF] & 1
            elif sub == 5:
                idx = ((y_int >> 100) & 0x7FFF) | (((y_int >> 117) & 1) << 15) | (((y_int >> 118) & 1) << 16)
                nz[5] = (lut_w1[idx] >> 1) & 1
            else:
                idx = (
                    nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3)
                    | (nz[4] << 4) | (nz[5] << 5) | (all_nz << 6)
                )
                all_nz = (lut_w1[idx] >> 2) & 1
        return all_nz

    for nib in range(16):
        y = nib << 115
        exp = 0 if nib < 12 else 1
        if run_dp_tail(y, 1) != exp or run_dp_tail(y, 0) != 0:
            raise ValueError(f"NotDP3_117 nibble test failed at nib={nib}")
    for bit in range(256):
        y = 1 << bit
        exp = 1 if bit < 115 else 0
        if run_dp_tail(y, 1) != exp or run_dp_tail(y, 0) != 0:
            raise ValueError(f"NotDP3_117 single-bit test failed at bit={bit}")
    for high_mask in (1 << 119, 1 << 200, (1 << 255) | (1 << 120)):
        if run_dp_tail(high_mask | (11 << 115), 1) != 0:
            raise ValueError("NotDP3_117 upper-bit invariance failed")
        if run_dp_tail(high_mask | (12 << 115), 1) != 1:
            raise ValueError("NotDP3_117 threshold 12 failed")


def verify_u128_length_formulas():
    """Verify exact u128 Phase-2 len2 packing, Phase-3a len1 packing, and Phase-3b/3c 3-level splitting."""
    M64 = (1 << 64) - 1
    # Phase-2 len2 = cur_trail_blocks * 2^65 + mid * 2^30 + sub_idx * 2^23 + blk_idx * 2^16 + (s_in + 1)
    for ctb in (0, 1, 70368744177663, 511 * (1 << 46)):
        for mid in (0, 1, (1 << 34) - 1, 1 << 34, (1 << 35) - 1):
            for sub_idx, blk_idx, s_in in ((0, 0, 0), (127, 127, 65535), (63, 64, 32767)):
                off = ((sub_idx << 23) + (blk_idx << 16) + (s_in + 1)) & M64
                lo_part = (mid << 30) & M64
                w0 = (lo_part + off) & M64
                c0 = 1 if w0 < lo_part else 0
                w1 = (((ctb << 1) + (mid >> 34)) + c0) & M64
                got = w0 | (w1 << 64)
                exp = ctb * (1 << 65) + mid * (1 << 30) + sub_idx * (1 << 23) + blk_idx * (1 << 16) + (s_in + 1)
                if got != exp or got >= (1 << 128):
                    raise ValueError("Phase-2 u128 len2 packing mismatch")

    # Phase-3a len1 = sub_cnt * 2^23 + blk_idx * 2^16 + (k + 1)
    for sub_cnt in (0, 1, (1 << 41) - 1, 1 << 41, (1 << 88) - 1, (1 << 97) - 1):
        for blk_idx, k in ((0, 0), (127, 65535)):
            sc0 = sub_cnt & M64
            sc1 = sub_cnt >> 64
            lo_b = (sc0 << 23) & M64
            hi_b = ((sc1 << 23) | (sc0 >> 41)) & M64
            off = ((blk_idx << 16) + (k + 1)) & M64
            w0 = (lo_b + off) & M64
            c0 = 1 if w0 < lo_b else 0
            w1 = (hi_b + c0) & M64
            got = w0 | (w1 << 64)
            exp = sub_cnt * (1 << 23) + blk_idx * (1 << 16) + (k + 1)
            if got != exp:
                raise ValueError("Phase-3a u128 len1 packing mismatch")

    # Phase-3b/3c diff_len splitting: q_diff * 2^111 + rem_subs * 2^23 + rem_blks * 2^16 + rem_tail
    for diff in (0, 1, 65535, 65536, (1 << 23) - 1, (1 << 64) - 1, (1 << 111) - 1, (1 << 111), 511 * (1 << 111) + 123456789):
        d0 = diff & M64
        d1 = diff >> 64
        q_diff = d1 >> 47
        r0 = d0
        r1 = d1 & 0x00007FFFFFFFFFFF
        rs0 = ((r0 >> 23) | (r1 << 41)) & M64
        rs1 = r1 >> 23
        rem_subs = rs0 | (rs1 << 64)
        rem_blks = (r0 >> 16) & 0x7F
        rem_tail = r0 & 0xFFFF
        recon = q_diff * (1 << 111) + rem_subs * (1 << 23) + rem_blks * (1 << 16) + rem_tail
        if recon != diff or rem_blks >= 128 or rem_tail >= 65536 or rem_subs >= (1 << 88):
            raise ValueError("Phase-3b u128 diff_len split mismatch")


def verify_related_seeds(seed_words):
    """Verify H1 related-seed S0^tid (tid=0..63) distinctness, bit balance, and pairwise Hamming distance."""
    outputs = []
    ones_total = 0
    for tid in range(64):
        m = struct.pack("<4Q", seed_words[0] ^ tid, seed_words[1], seed_words[2], seed_words[3])
        dig = hashlib.sha3_256(m).digest()
        outputs.append(dig)
        ones_total += bin(int.from_bytes(dig, "little")).count("1")
    if len(set(outputs)) != 64:
        raise ValueError("Related-seed SHA3-256 outputs not distinct")
    total_bits = 64 * 256
    if abs(ones_total - total_bits * 0.5) > 6.0 * math.sqrt(total_bits) * 0.5:
        raise ValueError(f"Related-seed bit balance out of 6-sigma band: {ones_total}/{total_bits}")
    hd_sum = 0
    pairs = 0
    for i in range(64):
        ai = int.from_bytes(outputs[i], "little")
        for j in range(i + 1, 64):
            bj = int.from_bytes(outputs[j], "little")
            hd_sum += bin(ai ^ bj).count("1")
            pairs += 1
    mean_hd = hd_sum / pairs
    if not (120.0 <= mean_hd <= 136.0):
        raise ValueError(f"Related-seed pairwise Hamming distance out of range: {mean_hd:.2f}")
    return ones_total, mean_hd


def verify_mini_3level_phase2_phase3(seed0_words):
    """Mini end-to-end 12-bit 3-level batched Phase-2 (packed 64-bit linear-probing DP_TABLE,
    multi-super-block checkpoint stride = 2*64 = 128, B=4, M_LO0=4, M_LO1=4) + 3-level slow-path
    + 3-level batched Phase-3 binary-search & lockstep recovery.
    """
    mask12 = 0xFFF
    B = 4
    N_LO0 = 4
    N_LO1 = 4
    SUB_STEPS = B * N_LO0            # 16
    SUPER_STEPS = SUB_STEPS * N_LO1  # 64
    STRIDE_STEPS = 128               # 2 * SUPER_STEPS = 8 * SUB_STEPS
    STRIDE_SUBS = 8

    def step_f12(st_int):
        m = struct.pack("<4Q", st_int, 0, 0, 0)
        dig = hashlib.sha3_256(m).digest()
        return int.from_bytes(dig[0:2], "little") & mask12

    def is_dp(y):
        return (y & 7) == 0 and ((y >> 3) & 3) < 3

    def run_batch(cur, all_nz, n_lo0, n_lo1):
        for _ in range(n_lo1):
            for _ in range(n_lo0):
                for _ in range(B):
                    cur = step_f12(cur)
                    if is_dp(cur):
                        all_nz = 0
        return cur, all_nz

    s0 = seed0_words[0] & mask12
    extracted = None
    dp_slots = 64
    dp_mask = dp_slots - 1
    for shift in range(16):
        seed_base = (s0 + shift * 257) & mask12
        dp_table = [0] * dp_slots
        ckpt2 = {0: seed_base}
        cur = seed_base
        cur_tid = 0
        cur_len = 0
        found = False
        match_tid1 = match_tid2 = match_dp = len2 = None

        for _ in range(96):
            blk_start = cur
            blk_len = cur_len
            cur, all_nz = run_batch(cur, 1, N_LO0, N_LO1)
            cur_len += SUPER_STEPS
            if all_nz == 0:
                # Level 1: sub-batches of 16 steps (n_lo0=4, n_lo1=1)
                sub = blk_start
                sub_idx = 0
                sub_found = False
                for j in range(N_LO1):
                    nxt, nz1 = run_batch(sub, 1, N_LO0, 1)
                    if nz1 == 0:
                        sub_idx = j
                        sub_found = True
                        break
                    sub = nxt
                if not sub_found:
                    raise ValueError("Mini 3-level slow-path Level 1 failed")
                # Level 2: single blocks of 4 steps (n_lo0=1, n_lo1=1)
                blk = sub
                blk_idx = 0
                blk_found = False
                for j in range(N_LO0):
                    nxt, nz2 = run_batch(blk, 1, 1, 1)
                    if nz2 == 0:
                        blk_idx = j
                        blk_found = True
                        break
                    blk = nxt
                if not blk_found:
                    raise ValueError("Mini 3-level slow-path Level 2 failed")
                # Level 3: single cold steps
                y = blk
                s_in = 0
                dp_found = False
                for k in range(B):
                    y = step_f12(y)
                    if is_dp(y):
                        s_in = k + 1
                        dp_found = True
                        break
                if not dp_found:
                    raise ValueError("Mini 3-level slow-path Level 3 failed")
                exact_len = blk_len + sub_idx * SUB_STEPS + blk_idx * B + s_in
                bucket = (y >> 3) & dp_mask
                tag = y
                inserted = False
                for p in range(dp_slots):
                    slot = (bucket + p) & dp_mask
                    ent = dp_table[slot]
                    if (ent >> 63) == 0:
                        dp_table[slot] = (1 << 63) | (tag << 13) | (cur_tid & 0x1FFF)
                        inserted = True
                        break
                    if ((ent >> 13) & 0x0003FFFFFFFFFFFF) == tag:
                        prev_tid = ent & 0x1FFF
                        if prev_tid != cur_tid:
                            match_tid1 = prev_tid
                            match_tid2 = cur_tid
                            match_dp = y
                            len2 = exact_len
                            found = True
                        inserted = True
                        break
                if not inserted:
                    break
                if found:
                    break
                cur_tid += 1
                cur = seed_base ^ cur_tid
                cur_len = 0
                ckpt2 = {0: cur}
                continue
            if (cur_len & (STRIDE_STEPS - 1)) == 0:
                cidx = cur_len >> 7
                if cidx < 32:
                    ckpt2[cidx] = cur
                else:
                    cur_tid += 1
                    cur = seed_base ^ cur_tid
                    cur_len = 0
                    ckpt2 = {0: cur}

        if not found:
            continue

        # Phase 3a: replay trail 1 in SUB_STEPS=16 chunks + Level-2 B=4 + Level-3 cold
        t1 = seed_base ^ match_tid1
        ckpt1 = {0: t1}
        sub_cnt = 0
        len1 = None
        for _ in range(256):
            prev_t1 = t1
            nxt_t1, nz1 = run_batch(t1, 1, N_LO0, 1)
            if nz1 == 0:
                blk = prev_t1
                blk_idx = 0
                for j in range(N_LO0):
                    nxt_b, nz2 = run_batch(blk, 1, 1, 1)
                    if nz2 == 0:
                        blk_idx = j
                        break
                    blk = nxt_b
                y = blk
                for k in range(B):
                    y = step_f12(y)
                    if y == match_dp:
                        len1 = sub_cnt * SUB_STEPS + blk_idx * B + (k + 1)
                        break
                break
            t1 = nxt_t1
            sub_cnt += 1
            if (sub_cnt & (STRIDE_SUBS - 1)) == 0:
                ckpt1[sub_cnt >> 3] = t1
        if len1 is None:
            raise ValueError("Mini Phase 3a 3-level replay failed")

        # Phase 3b: binary search over checkpoints
        t1_longer = len1 > len2
        diff_len = (len1 - len2) if t1_longer else (len2 - len1)
        short_len = len2 if t1_longer else len1
        q_diff = diff_len >> 7
        rem_diff = diff_len & 127
        rem_subs = rem_diff >> 4
        rem_blks = (rem_diff >> 2) & 3
        rem_tail = rem_diff & 3
        lo_c = 0
        hi_c = ((short_len - 1) >> 7) + 1
        while lo_c + 1 < hi_c:
            mid_c = (lo_c + hi_c) >> 1
            s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
            l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
            for _ in range(rem_subs):
                l_st, _ = run_batch(l_st, 1, N_LO0, 1)
            for _ in range(rem_blks):
                l_st, _ = run_batch(l_st, 1, 1, 1)
            for _ in range(rem_tail):
                l_st = step_f12(l_st)
            if s_st == l_st:
                hi_c = mid_c
            else:
                lo_c = mid_c

        # Phase 3c: align + 3-level batched lockstep
        s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
        l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
        for _ in range(rem_subs):
            l_cur, _ = run_batch(l_cur, 1, N_LO0, 1)
        for _ in range(rem_blks):
            l_cur, _ = run_batch(l_cur, 1, 1, 1)
        for _ in range(rem_tail):
            l_cur = step_f12(l_cur)
        if s_cur == l_cur:
            continue
        for _ in range(STRIDE_SUBS):
            sp0, lp0 = s_cur, l_cur
            s_cur, _ = run_batch(s_cur, 1, N_LO0, 1)
            l_cur, _ = run_batch(l_cur, 1, N_LO0, 1)
            if s_cur == l_cur:
                sb, lb = sp0, lp0
                for _ in range(N_LO0):
                    sb0, lb0 = sb, lb
                    sb, _ = run_batch(sb, 1, 1, 1)
                    lb, _ = run_batch(lb, 1, 1, 1)
                    if sb == lb:
                        sc, lc = sb0, lb0
                        for _ in range(B):
                            sn, ln = step_f12(sc), step_f12(lc)
                            if sn == ln:
                                if sc != lc and step_f12(sc) == step_f12(lc):
                                    extracted = (sc, lc)
                                break
                            sc, lc = sn, ln
                        break
                break
        if extracted is not None:
            break
    if extracted is None:
        raise ValueError("Mini 3-level Phase-2/3 recovery failed to extract a 12-bit collision")


def main():
    req = json.load(sys.stdin)
    lut_w0, lut_w1 = build_and_verify_keccak_lut20()
    img_hot = build_static_image(include_dp=True)
    img_cold = build_static_image(include_dp=False)
    k_hot = StaticKeccak20Kernel(img_hot, include_dp=True)
    k_cold = StaticKeccak20Kernel(img_cold, include_dp=False)
    verify_dp_tail_exhaustively(img_hot, lut_w1)
    verify_u128_length_formulas()

    # Check RAM budget arithmetic: 65536*15958 + 15944 -> aligned words + 32 MiB LUT20 + 64K DP + 16K CKPT2 + 64K ctrl
    hot_aligned = ((65536 * k_hot.image_bytes + 31) // 32) * 32
    cold_aligned = ((k_cold.image_bytes + 31) // 32) * 32
    peak_ram = 33554432 + 65536 + 16384 + hot_aligned + cold_aligned + 65536
    if hot_aligned != 1045823488 or cold_aligned != 15968 or peak_ram != 1079541344 or peak_ram >= (1 << 31):
        raise ValueError(f"RAM layout check failed: hot={hot_aligned}, cold={cold_aligned}, peak={peak_ram}")

    rows = []
    total_steps = 0
    total_evals = 0
    dp10_hits = 0
    bkt_tag_bit_ones = [0] * 63
    bkt_nibble_hist = [[0] * 16 for _ in range(4)]
    seed0_related_ones = 0
    seed0_related_hd = 0.0
    hot_emulated_count = 0
    cold_emulated_count = 0

    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur_bytes = seed_bytes
        cur_words = struct.unpack("<4Q", cur_bytes)
        if idx == 0:
            seed0_related_ones, seed0_related_hd = verify_related_seeds(cur_words)
            verify_mini_3level_phase2_phase3(cur_words)
        elif idx < 4:
            verify_related_seeds(cur_words)
            verify_mini_3level_phase2_phase3(cur_words)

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
        if idx < 48:
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            fa, nza = k_hot.execute_emulated(ma, lut_w0, lut_w1, all_nz_in=1)
            fb, nzb = k_hot.execute_emulated(mb, lut_w0, lut_w1, all_nz_in=1)
            hot_emulated_count += 2
            aw0, aw1 = struct.unpack_from("<2Q", da, 0)
            bw0, bw1 = struct.unpack_from("<2Q", db, 0)
            exp_nza = 0 if (aw0 == 0 and (aw1 & ((1 << 51) - 1)) == 0 and (((aw1 >> 51) & 0xF) < 12)) else 1
            exp_nzb = 0 if (bw0 == 0 and (bw1 & ((1 << 51) - 1)) == 0 and (((bw1 >> 51) & 0xF) < 12)) else 1
            if fa != da or fb != db or nza != exp_nza or nzb != exp_nzb:
                raise ValueError(f"Hot binary-image parity or NotDP3_117 mismatch on trial {idx}")
            if idx == 0:
                fa0, nza0 = k_hot.execute_emulated(ma, lut_w0, lut_w1, all_nz_in=0)
                if fa0 != da or nza0 != 0:
                    raise ValueError("Hot binary-image all_nz=0 monotonicity failed")
            if idx < 16:
                ca, _ = k_cold.execute_emulated(ma, lut_w0, lut_w1, all_nz_in=1)
                cb, _ = k_cold.execute_emulated(mb, lut_w0, lut_w1, all_nz_in=1)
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
                "related_seed_ones": seed0_related_ones,
                "related_seed_mean_hd_x100": int(round(seed0_related_hd * 100)),
            })
        rows.append({
            "trial": idx,
            "message_a_hex": ma.hex(),
            "message_b_hex": mb.hex(),
            "observations": obs,
        })

    n_trials = len(rows)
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
            })

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
