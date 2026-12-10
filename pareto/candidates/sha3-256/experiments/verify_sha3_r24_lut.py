# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for full 24-round SHA3-256
using unfused A' = W_A ^ D, the unified 79-bit Phase-0 32 MiB KECCAK_LUT20[0..2^20-1]
with slice-63 AD_COL3_PLUS folding and 0-Boolean-gate 10-bit LUT loop counters,
byte-aligned stateless prefix-free native wire-bank ISA (9,482 B hot / 9,468 B cold;
1 primitive per instruction, explicit inline 64-bit immediates, separate NOT1_BIT,
zero hardcoded PI/RHO/RC tables in decoder), B = 65,536 shared RunBatch64M
(peak RAM <= 655,123,712 B < 2^29.2872 B < 1 GiB), and 2-level batched Phase 2/3.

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

EXPECTED_HOT_BYTES = 9482
EXPECTED_COLD_BYTES = 9468
EXPECTED_HOT_SHA256 = "9b09d996b26b5e0d40c67231bef8f75ae4092ab9e0b16b26bd5d2c64e94a2dda"
EXPECTED_COLD_SHA256 = "63fdfdafbfa563a2f030acda84046e27d63e19c94acde2edf82cfc7002d85d1b"


def build_and_verify_keccak_lut20():
    """Phase-0 BuildKeccakLut20(): literally materialize all 1,048,576 79-bit words of
    KECCAK_LUT20[0..2^20-1] at aligned word addresses 0x00000..0xFFFFF (byte base 0x00000000,
    32 MiB; upper 177 bits of each 256-bit word are 0) and verify exhaustively.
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

    lo_w0 = [0] * 1024
    hi_w0 = [0] * 1024
    lo_w1 = [0] * 1024
    for v in range(1024):
        s0 = v & 31
        s1 = (v >> 5) & 31
        c0 = chi5_t[s0] | (chi5_t[s1] << 5)
        p0 = par5_t[s0] | (par5_t[s1] << 1)
        d0 = d_slice_t[s1 | (s0 << 5)]
        lo_w0[v] = c0 | (p0 << 20) | (d0 << 24)
        hi_w0[v] = (c0 << 10) | (p0 << 22) | (d0 << 34)
        inc10 = (v + 1) & 0x3FF
        cont10 = 1 if v != 1023 else 0
        comb7 = ((v >> 6) & 1) & (1 if (v & 0x3F) != 0 else 0)
        lo_w1[v] = (comb7 << 2) | (inc10 << 3) | (cont10 << 13)

    lut_w0 = array("Q", [0]) * 1048576
    lut_w1 = array("H", [0]) * 1048576

    for hi in range(1024):
        base_hi = hi_w0[hi]
        s2 = hi & 31
        idx_hi = hi << 10
        hi_nz = 1 if hi != 0 else 0
        hi_low5_nz = 1 if (hi & 0x1F) != 0 else 0
        hi_bit56 = ((hi >> 5) & 1) & ((hi >> 6) & 1)
        hi_tail_fixed = hi_low5_nz | hi_bit56
        ad_extra1 = ((hi >> 8) & 1) ^ ((hi >> 9) & 1)
        w1_hi = ad_extra1 << 14
        for lo in range(1024):
            idx = idx_hi | lo
            s1 = lo >> 5
            d1 = d_slice_t[s2 | (s1 << 5)]
            g0 = idx & 63
            g1 = (idx >> 6) & 63
            g2 = (idx >> 12) & 63
            ad3 = ad6_t[g0] | (ad6_t[g1] << 5) | (ad6_t[g2] << 10)
            ad10 = lo ^ hi
            lut_w0[idx] = base_hi | lo_w0[lo] | (d1 << 29) | (ad3 << 39) | (ad10 << 54)
            or20 = hi_nz | (1 if lo != 0 else 0)
            tail17 = hi_tail_fixed | (1 if lo != 0 else 0)
            lut_w1[idx] = w1_hi | lo_w1[lo] | or20 | (tail17 << 1)

    # Exhaustive sweep over all 1,048,576 entries for w1 bounds, or20, inc10, cont10, ad_extra1, ad_pair10
    for idx in range(1048576):
        w1 = lut_w1[idx]
        if w1 > 0x7FFF:
            raise ValueError("Unexpected upper bits in 79-bit KECCAK_LUT20 word")
        if (w1 & 1) != (1 if idx != 0 else 0):
            raise ValueError("LUT20 or20 mismatch")
        if ((w1 >> 3) & 0x3FF) != ((idx + 1) & 0x3FF):
            raise ValueError("LUT20 inc10 mismatch")
        if ((w1 >> 13) & 1) != (1 if (idx & 0x3FF) != 1023 else 0):
            raise ValueError("LUT20 cont10 mismatch")
        if ((w1 >> 14) & 1) != (((idx >> 18) & 1) ^ ((idx >> 19) & 1)):
            raise ValueError("LUT20 ad_extra1 mismatch")
        if (lut_w0[idx] >> 54) != ((idx & 1023) ^ (idx >> 10)):
            raise ValueError("LUT20 ad_pair10 mismatch")

    # Direct from-scratch full-79-bit recomputation on 4,096 deterministic edge + strided indices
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
            | (((idx + 1) & 0x3FF) << 3)
            | ((1 if (idx & 0x3FF) != 1023 else 0) << 13)
            | ((((idx >> 18) & 1) ^ ((idx >> 19) & 1)) << 14)
        )
        if lut_w0[idx] != exp_w0 or lut_w1[idx] != exp_w1:
            raise ValueError(f"LUT20 full-word recompute mismatch at idx={idx}")

    # Exhaustive 1,024-iteration verification of the 0-gate 10-bit LUT loop counter (lo0, lo1)
    lo = 0
    iters = 0
    while True:
        w1 = lut_w1[lo]
        nxt = (w1 >> 3) & 0x3FF
        cont = (w1 >> 13) & 1
        if nxt != ((iters + 1) & 0x3FF):
            raise ValueError(f"LUT20 counter next mismatch at iter={iters}")
        if cont != (1 if iters < 1023 else 0):
            raise ValueError(f"LUT20 counter cont mismatch at iter={iters}")
        lo = nxt
        iters += 1
        if cont == 0:
            break
    if iters != 1024 or lo != 0:
        raise ValueError(f"LUT20 counter ended at iters={iters}, lo={lo}")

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
    """Build the self-contained byte-aligned stateless prefix-free native binary image:
    strictly 1 primitive per instruction, explicit 8-byte inline u64 immediates (0xFE),
    explicit 3-byte fixed_rotate[64] (0xFA/0xFB), separate NOT1_BIT (0xFC), zero PI/RHO/RC in decoder.
    """
    buf = bytearray()
    # R0: canonical 32-byte input, constant-propagated theta_C, theta_D, A'=A^D, ROT_B, chi5, iota0
    for i in range(4):
        buf += bytes([0xFD, i])
    for i in range(4):
        buf += bytes([0xFD, 4 + i])
    buf += bytes([0xFC, (1 << 6) | 63])  # C[1][63] = not1(C[1][63])
    buf += bytes([0xFE, 54]) + struct.pack("<Q", 0x0000000000000006)  # C[4] = 0x06
    for g in range(22):
        buf += bytes([0xA0 + g])
    for lane in range(4):
        for c in range(7):
            buf += bytes([0xF9, lane * 7 + c])
    buf += bytes([0xFD, 8])  # W_A[4] = D[4]
    buf += bytes([0xFC, (2 << 6) | 1])
    buf += bytes([0xFC, (2 << 6) | 2])
    buf += bytes([0xFD, 9])  # W_A[16] = D[1]
    buf += bytes([0xFC, (3 << 6) | 63])
    nonzero_r0 = {0, 1, 2, 3, 4, 16}
    for i in range(25):
        dst = PI_DST[i]
        sh = RHO[i]
        if i in nonzero_r0:
            val = (dst << 11) | (i << 6) | sh
            buf += bytes([0xFA, val & 0xFF, val >> 8])
        else:
            src_d = i % 5
            val = (dst << 11) | (src_d << 6) | sh
            buf += bytes([0xFB, val & 0xFF, val >> 8])
    for y in range(5):
        for q in range(16):
            buf += bytes([(y << 4) | q])
    rc0 = KECCAK_RC[0]
    for z in range(64):
        if (rc0 >> z) & 1:
            buf += bytes([0xFC, z])

    # R1..R22: unfused A' = W_A ^ D before rho/pi with slice-63 AD_COL3_PLUS folding
    for rnd in range(1, 23):
        for x in range(5):
            for q in range(16):
                buf += bytes([0x50 + ((x << 4) | q)])
        for g in range(22):
            buf += bytes([0xA0 + g])
        for x in range(5):
            for g in range(21):
                code = x * 21 + g
                if code < 66:
                    buf += bytes([0xB6 + code])
                else:
                    buf += bytes([0xF8, code])
        for i in range(25):
            val = (PI_DST[i] << 11) | (i << 6) | RHO[i]
            buf += bytes([0xFA, val & 0xFF, val >> 8])
        for y in range(5):
            for q in range(16):
                buf += bytes([(y << 4) | q])
        rc = KECCAK_RC[rnd]
        for z in range(64):
            if (rc >> z) & 1:
                buf += bytes([0xFC, z])

    # R23: only output row y = 0 (lanes with PI_DST[i] < 5: i in {0, 6, 12, 18, 24})
    for x in range(5):
        for q in range(16):
            buf += bytes([0x50 + ((x << 4) | q)])
    for g in range(22):
        buf += bytes([0xA0 + g])
    r23_lanes = [i for i in range(25) if PI_DST[i] < 5]
    for lane in r23_lanes:
        for c in range(7):
            buf += bytes([0xF9, lane * 7 + c])
    for lane in r23_lanes:
        val = (PI_DST[lane] << 11) | (lane << 6) | RHO[lane]
        buf += bytes([0xFA, val & 0xFF, val >> 8])
    for q in range(16):
        buf += bytes([q])
    rc23 = KECCAK_RC[23]
    for z in range(64):
        if (rc23 >> z) & 1:
            buf += bytes([0xFC, z])

    if include_dp:
        for sub in range(7):
            buf += bytes([0xFF, sub])

    return bytes(buf)


class StaticKeccak20Kernel:
    """Decodes, audits, and executes the byte-aligned stateless prefix-free native binary image."""

    def __init__(self, image_bytes, include_dp):
        self.image_data = image_bytes
        self.image_bytes = len(image_bytes)
        self.image_sha256 = hashlib.sha256(image_bytes).hexdigest()
        self.include_dp = include_dp
        self.chi_count = 0
        self.c_count = 0
        self.d_count = 0
        self.ad3_1b_count = 0
        self.ad3_2b_count = 0
        self.ad10_count = 0
        self.dp_count = 0
        self.rot_wa_count = 0
        self.rot_d_count = 0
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
            if op < 0x50:
                pc += 1
                self.chi_count += 1
            elif op < 0xA0:
                pc += 1
                self.c_count += 1
            elif op < 0xB6:
                pc += 1
                self.d_count += 1
            elif op < 0xF8:
                pc += 1
                self.ad3_1b_count += 1
            elif op == 0xF8:
                code = img[pc + 1]
                pc += 2
                if not (66 <= code < 105):
                    raise ValueError(f"AD_COL3_2B code out of range: {code}")
                self.ad3_2b_count += 1
            elif op == 0xF9:
                code = img[pc + 1]
                pc += 2
                if code >= 175:
                    raise ValueError(f"AD_PAIR10 code out of range: {code}")
                self.ad10_count += 1
            elif op == 0xFA:
                val = img[pc + 1] | (img[pc + 2] << 8)
                pc += 3
                dst = (val >> 11) & 31
                src = (val >> 6) & 31
                if dst >= 25 or src >= 25:
                    raise ValueError(f"ROT_B_WA operand out of range: dst={dst}, src={src}")
                self.rot_wa_count += 1
            elif op == 0xFB:
                val = img[pc + 1] | (img[pc + 2] << 8)
                pc += 3
                dst = (val >> 11) & 31
                src_d = (val >> 6) & 7
                if dst >= 25 or src_d >= 5:
                    raise ValueError(f"ROT_B_D operand out of range: dst={dst}, src_d={src_d}")
                self.rot_d_count += 1
            elif op == 0xFC:
                pc += 2
                self.not1_count += 1
            elif op == 0xFD:
                code = img[pc + 1]
                pc += 2
                if code >= 10:
                    raise ValueError(f"MOV64 code out of range: {code}")
                self.mov64_count += 1
            elif op == 0xFE:
                bank = img[pc + 1]
                pc += 10
                if bank >= 60:
                    raise ValueError(f"LOAD_IMM64 bank out of range: {bank}")
                self.imm64_count += 1
            elif op == 0xFF:
                sub = img[pc + 1]
                pc += 2
                if sub >= 7 or not self.include_dp:
                    raise ValueError(f"DP_LUT invalid: sub={sub}, include_dp={self.include_dp}")
                self.dp_count += 1
            else:
                raise ValueError(f"Unknown opcode {op:#x}")
        if pc != n:
            raise ValueError(f"Image did not terminate cleanly: pc={pc}, len={n}")

        self.ad3_count = self.ad3_1b_count + self.ad3_2b_count
        self.rot64_count = self.rot_wa_count + self.rot_d_count
        self.load256_count = (
            self.chi_count + self.c_count + self.d_count + self.ad3_count + self.ad10_count + self.dp_count
        )
        self.total_boolean_gates = 0

        exp_bytes = EXPECTED_HOT_BYTES if self.include_dp else EXPECTED_COLD_BYTES
        exp_sha = EXPECTED_HOT_SHA256 if self.include_dp else EXPECTED_COLD_SHA256
        exp_loads = 6604 if self.include_dp else 6597
        exp_ops = 7285 if self.include_dp else 7278
        if self.image_bytes != exp_bytes or self.image_sha256 != exp_sha:
            raise ValueError(
                f"Image digest/size mismatch: got {self.image_bytes} B ({self.image_sha256}), "
                f"expected {exp_bytes} B ({exp_sha})"
            )
        if (
            self.chi_count != 1856
            or self.c_count != 1840
            or self.d_count != 528
            or self.ad3_1b_count != 1452
            or self.ad3_2b_count != 858
            or self.ad10_count != 63
            or self.dp_count != (7 if self.include_dp else 0)
            or self.rot_wa_count != 561
            or self.rot_d_count != 19
            or self.not1_count != 90
            or self.mov64_count != 10
            or self.imm64_count != 1
            or self.load256_count != exp_loads
            or self.total_instructions != exp_ops
        ):
            raise ValueError("Audited primitive instruction count mismatch")

    def execute_emulated(self, msg32, lut_w0, lut_w1, all_nz_in=1):
        """Literally decode and execute the binary image byte-by-byte over 60 64-wire banks."""
        banks = [0] * 60
        xw = struct.unpack("<4Q", msg32)
        nz = [0] * 6
        all_nz = all_nz_in
        img = self.image_data
        pc = 0
        n = len(img)
        M64 = 0xFFFFFFFFFFFFFFFF
        while pc < n:
            op = img[pc]
            if op < 0x50:
                y = op >> 4
                q = op & 15
                pc += 1
                base = 25 + 5 * y
                z0 = 4 * q
                b0 = (banks[base] >> z0) & 15
                b1 = (banks[base + 1] >> z0) & 15
                b2 = (banks[base + 2] >> z0) & 15
                b3 = (banks[base + 3] >> z0) & 15
                b4 = (banks[base + 4] >> z0) & 15
                s0 = (b0 & 1) | ((b1 & 1) << 1) | ((b2 & 1) << 2) | ((b3 & 1) << 3) | ((b4 & 1) << 4)
                s1 = ((b0 >> 1) & 1) | (((b1 >> 1) & 1) << 1) | (((b2 >> 1) & 1) << 2) | (((b3 >> 1) & 1) << 3) | (((b4 >> 1) & 1) << 4)
                s2 = ((b0 >> 2) & 1) | (((b1 >> 2) & 1) << 1) | (((b2 >> 2) & 1) << 2) | (((b3 >> 2) & 1) << 3) | (((b4 >> 2) & 1) << 4)
                s3 = (b0 >> 3) | ((b1 >> 3) << 1) | ((b2 >> 3) << 2) | ((b3 >> 3) << 3) | ((b4 >> 3) << 4)
                out = lut_w0[s0 | (s1 << 5) | (s2 << 10) | (s3 << 15)]
                c0 = out & 31
                c1 = (out >> 5) & 31
                c2 = (out >> 10) & 31
                c3 = (out >> 15) & 31
                wbase = 5 * y
                mask = ~(15 << z0) & M64
                banks[wbase] = (banks[wbase] & mask) | (((c0 & 1) | ((c1 & 1) << 1) | ((c2 & 1) << 2) | ((c3 & 1) << 3)) << z0)
                banks[wbase + 1] = (banks[wbase + 1] & mask) | ((((c0 >> 1) & 1) | (((c1 >> 1) & 1) << 1) | (((c2 >> 1) & 1) << 2) | (((c3 >> 1) & 1) << 3)) << z0)
                banks[wbase + 2] = (banks[wbase + 2] & mask) | ((((c0 >> 2) & 1) | (((c1 >> 2) & 1) << 1) | (((c2 >> 2) & 1) << 2) | (((c3 >> 2) & 1) << 3)) << z0)
                banks[wbase + 3] = (banks[wbase + 3] & mask) | ((((c0 >> 3) & 1) | (((c1 >> 3) & 1) << 1) | (((c2 >> 3) & 1) << 2) | (((c3 >> 3) & 1) << 3)) << z0)
                banks[wbase + 4] = (banks[wbase + 4] & mask) | (((c0 >> 4) | ((c1 >> 4) << 1) | ((c2 >> 4) << 2) | ((c3 >> 4) << 3)) << z0)
            elif op < 0xA0:
                v = op - 0x50
                x = v >> 4
                q = v & 15
                pc += 1
                z0 = 4 * q
                a0 = (banks[x] >> z0) & 15
                a1 = (banks[x + 5] >> z0) & 15
                a2 = (banks[x + 10] >> z0) & 15
                a3 = (banks[x + 15] >> z0) & 15
                a4 = (banks[x + 20] >> z0) & 15
                s0 = (a0 & 1) | ((a1 & 1) << 1) | ((a2 & 1) << 2) | ((a3 & 1) << 3) | ((a4 & 1) << 4)
                s1 = ((a0 >> 1) & 1) | (((a1 >> 1) & 1) << 1) | (((a2 >> 1) & 1) << 2) | (((a3 >> 1) & 1) << 3) | (((a4 >> 1) & 1) << 4)
                s2 = ((a0 >> 2) & 1) | (((a1 >> 2) & 1) << 1) | (((a2 >> 2) & 1) << 2) | (((a3 >> 2) & 1) << 3) | (((a4 >> 2) & 1) << 4)
                s3 = (a0 >> 3) | ((a1 >> 3) << 1) | ((a2 >> 3) << 2) | ((a3 >> 3) << 3) | ((a4 >> 3) << 4)
                p4 = (lut_w0[s0 | (s1 << 5) | (s2 << 10) | (s3 << 15)] >> 20) & 15
                banks[50 + x] = (banks[50 + x] & (~(15 << z0) & M64)) | (p4 << z0)
            elif op < 0xB6:
                g = op - 0xA0
                pc += 1
                c0, c1, c2, c3, c4 = banks[50], banks[51], banks[52], banks[53], banks[54]
                z0 = 3 * g
                zm = (z0 - 1) & 63
                zp1 = (z0 + 1) & 63
                zp2 = (z0 + 2) & 63
                s0 = ((c0 >> zm) & 1) | (((c1 >> zm) & 1) << 1) | (((c2 >> zm) & 1) << 2) | (((c3 >> zm) & 1) << 3) | (((c4 >> zm) & 1) << 4)
                s1 = ((c0 >> z0) & 1) | (((c1 >> z0) & 1) << 1) | (((c2 >> z0) & 1) << 2) | (((c3 >> z0) & 1) << 3) | (((c4 >> z0) & 1) << 4)
                s2 = ((c0 >> zp1) & 1) | (((c1 >> zp1) & 1) << 1) | (((c2 >> zp1) & 1) << 2) | (((c3 >> zp1) & 1) << 3) | (((c4 >> zp1) & 1) << 4)
                s3 = ((c0 >> zp2) & 1) | (((c1 >> zp2) & 1) << 1) | (((c2 >> zp2) & 1) << 2) | (((c3 >> zp2) & 1) << 3) | (((c4 >> zp2) & 1) << 4)
                dt = (lut_w0[s0 | (s1 << 5) | (s2 << 10) | (s3 << 15)] >> 24) & 0x7FFF
                if g < 21:
                    u0 = dt & 31
                    u1 = (dt >> 5) & 31
                    u2 = dt >> 10
                    mask = ~(7 << z0) & M64
                    banks[55] = (banks[55] & mask) | (((u0 & 1) | ((u1 & 1) << 1) | ((u2 & 1) << 2)) << z0)
                    banks[56] = (banks[56] & mask) | ((((u0 >> 1) & 1) | (((u1 >> 1) & 1) << 1) | (((u2 >> 1) & 1) << 2)) << z0)
                    banks[57] = (banks[57] & mask) | ((((u0 >> 2) & 1) | (((u1 >> 2) & 1) << 1) | (((u2 >> 2) & 1) << 2)) << z0)
                    banks[58] = (banks[58] & mask) | ((((u0 >> 3) & 1) | (((u1 >> 3) & 1) << 1) | (((u2 >> 3) & 1) << 2)) << z0)
                    banks[59] = (banks[59] & mask) | (((u0 >> 4) | ((u1 >> 4) << 1) | ((u2 >> 4) << 2)) << z0)
                else:
                    u0 = dt & 31
                    mask = 0x7FFFFFFFFFFFFFFF
                    banks[55] = (banks[55] & mask) | ((u0 & 1) << 63)
                    banks[56] = (banks[56] & mask) | (((u0 >> 1) & 1) << 63)
                    banks[57] = (banks[57] & mask) | (((u0 >> 2) & 1) << 63)
                    banks[58] = (banks[58] & mask) | (((u0 >> 3) & 1) << 63)
                    banks[59] = (banks[59] & mask) | ((u0 >> 4) << 63)
            elif op <= 0xF8:
                if op < 0xF8:
                    code = op - 0xB6
                    pc += 1
                else:
                    code = img[pc + 1]
                    pc += 2
                x = code // 21
                g = code % 21
                z0 = 3 * g
                a0 = (banks[x] >> z0) & 7
                a1 = (banks[x + 5] >> z0) & 7
                a2 = (banks[x + 10] >> z0) & 7
                a3 = (banks[x + 15] >> z0) & 7
                a4 = (banks[x + 20] >> z0) & 7
                dx_full = banks[55 + x]
                dx = (dx_full >> z0) & 7
                s0 = (a0 & 1) | ((a1 & 1) << 1) | ((a2 & 1) << 2) | ((a3 & 1) << 3) | ((a4 & 1) << 4) | ((dx & 1) << 5)
                s1 = ((a0 >> 1) & 1) | (((a1 >> 1) & 1) << 1) | (((a2 >> 1) & 1) << 2) | (((a3 >> 1) & 1) << 3) | (((a4 >> 1) & 1) << 4) | (((dx >> 1) & 1) << 5)
                s2 = (a0 >> 2) | ((a1 >> 2) << 1) | ((a2 >> 2) << 2) | ((a3 >> 2) << 3) | ((a4 >> 2) << 4) | ((dx >> 2) << 5)
                idx = s0 | (s1 << 6) | (s2 << 12)
                if g < 5:
                    lb = x + 5 * g
                    idx |= (((banks[lb] >> 63) & 1) << 18) | (((dx_full >> 63) & 1) << 19)
                out15 = (lut_w0[idx] >> 39) & 0x7FFF
                u0 = out15 & 31
                u1 = (out15 >> 5) & 31
                u2 = out15 >> 10
                mask = ~(7 << z0) & M64
                banks[x] = (banks[x] & mask) | (((u0 & 1) | ((u1 & 1) << 1) | ((u2 & 1) << 2)) << z0)
                banks[x + 5] = (banks[x + 5] & mask) | ((((u0 >> 1) & 1) | (((u1 >> 1) & 1) << 1) | (((u2 >> 1) & 1) << 2)) << z0)
                banks[x + 10] = (banks[x + 10] & mask) | ((((u0 >> 2) & 1) | (((u1 >> 2) & 1) << 1) | (((u2 >> 2) & 1) << 2)) << z0)
                banks[x + 15] = (banks[x + 15] & mask) | ((((u0 >> 3) & 1) | (((u1 >> 3) & 1) << 1) | (((u2 >> 3) & 1) << 2)) << z0)
                banks[x + 20] = (banks[x + 20] & mask) | (((u0 >> 4) | ((u1 >> 4) << 1) | ((u2 >> 4) << 2)) << z0)
                if g < 5:
                    banks[lb] = (banks[lb] & 0x7FFFFFFFFFFFFFFF) | (((lut_w1[idx] >> 14) & 1) << 63)
            elif op == 0xF9:
                code = img[pc + 1]
                pc += 2
                lane = code // 7
                c = code % 7
                w = 10 if c < 6 else 4
                z0 = 10 * c
                wm = (1 << w) - 1
                a_chunk = (banks[lane] >> z0) & wm
                d_chunk = (banks[55 + (lane % 5)] >> z0) & wm
                res = (lut_w0[a_chunk | (d_chunk << 10)] >> 54) & wm
                banks[lane] = (banks[lane] & (~(wm << z0) & M64)) | (res << z0)
            elif op == 0xFA:
                val = img[pc + 1] | (img[pc + 2] << 8)
                pc += 3
                dst = (val >> 11) & 31
                src = (val >> 6) & 31
                sh = val & 63
                v = banks[src]
                banks[25 + dst] = ((v << sh) | (v >> (64 - sh))) & M64 if sh else v
            elif op == 0xFB:
                val = img[pc + 1] | (img[pc + 2] << 8)
                pc += 3
                dst = (val >> 11) & 31
                src_d = (val >> 6) & 7
                sh = val & 63
                v = banks[55 + src_d]
                banks[25 + dst] = ((v << sh) | (v >> (64 - sh))) & M64 if sh else v
            elif op == 0xFC:
                arg = img[pc + 1]
                pc += 2
                banks[NOT1_BANKS[arg >> 6]] ^= 1 << (arg & 63)
            elif op == 0xFD:
                code = img[pc + 1]
                pc += 2
                if code < 4:
                    banks[code] = xw[code]
                elif code < 8:
                    banks[50 + (code - 4)] = banks[code - 4]
                elif code == 8:
                    banks[4] = banks[59]
                elif code == 9:
                    banks[16] = banks[56]
                else:
                    raise ValueError(code)
            elif op == 0xFE:
                bank = img[pc + 1]
                imm = struct.unpack_from("<Q", img, pc + 2)[0]
                pc += 10
                banks[bank] = imm
            elif op == 0xFF:
                sub = img[pc + 1]
                pc += 2
                y0, y1 = banks[0], banks[1]
                if sub < 5:
                    s0 = 20 * sub
                    if s0 + 20 <= 64:
                        idx = (y0 >> s0) & 0xFFFFF
                    elif s0 >= 64:
                        idx = (y1 >> (s0 - 64)) & 0xFFFFF
                    else:
                        lo_bits = 64 - s0
                        idx = (y0 >> s0) | ((y1 & ((1 << (20 - lo_bits)) - 1)) << lo_bits)
                    nz[sub] = lut_w1[idx] & 1
                elif sub == 5:
                    low15 = (y1 >> 36) & 0x7FFF
                    b117 = (y1 >> 53) & 1
                    b118 = (y1 >> 54) & 1
                    nz[5] = (lut_w1[low15 | (b117 << 15) | (b118 << 16)] >> 1) & 1
                elif sub == 6:
                    idx = (
                        nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3)
                        | (nz[4] << 4) | (nz[5] << 5) | (all_nz << 6)
                    )
                    all_nz = (lut_w1[idx] >> 2) & 1
                else:
                    raise ValueError(sub)
        return struct.pack("<4Q", banks[0], banks[1], banks[2], banks[3]), all_nz


def eval_not_dp3_117_lut(y0, y1, all_nz_in, lut_w1):
    """Exact 7-lookup NotDP3_117 tail from EvalStepF_Hot."""
    nz = [0] * 6
    for sub in range(5):
        s0 = 20 * sub
        if s0 + 20 <= 64:
            idx = (y0 >> s0) & 0xFFFFF
        elif s0 >= 64:
            idx = (y1 >> (s0 - 64)) & 0xFFFFF
        else:
            lo_bits = 64 - s0
            idx = (y0 >> s0) | ((y1 & ((1 << (20 - lo_bits)) - 1)) << lo_bits)
        nz[sub] = lut_w1[idx] & 1
    low15 = (y1 >> 36) & 0x7FFF
    b117 = (y1 >> 53) & 1
    b118 = (y1 >> 54) & 1
    nz[5] = (lut_w1[low15 | (b117 << 15) | (b118 << 16)] >> 1) & 1
    comb_idx = (
        nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3)
        | (nz[4] << 4) | (nz[5] << 5) | (all_nz_in << 6)
    )
    return (lut_w1[comb_idx] >> 2) & 1


def eval_not_dp3_117_bool(y0, y1):
    """Exact 116-gate pure-Boolean NotDP3_117 circuit from Phase-2 slow-path Level 2."""
    low115 = 0
    for b in range(64):
        low115 |= (y0 >> b) & 1
    for b in range(51):
        low115 |= (y1 >> b) & 1
    return low115 | (((y1 >> 53) & 1) & ((y1 >> 54) & 1))


def verify_not_dp3_117(lut_w1):
    """Exhaustively check single-bit, 16-nibble, and monotonicity properties of NotDP3_117."""
    # All-zero state is a DP (returns 0 for all_nz_in in {0, 1})
    for a_in in (0, 1):
        if eval_not_dp3_117_lut(0, 0, a_in, lut_w1) != 0:
            raise ValueError("NotDP3_117 failed on all-zero state")
    if eval_not_dp3_117_bool(0, 0) != 0:
        raise ValueError("Bool NotDP3_117 failed on all-zero state")

    # Single-bit tests across all 256 digest bits
    for bit in range(256):
        y0 = (1 << bit) if bit < 64 else 0
        y1 = (1 << (bit - 64)) if 64 <= bit < 128 else 0
        exp = 1 if bit < 115 else 0
        got_lut = eval_not_dp3_117_lut(y0, y1, 1, lut_w1)
        got_bool = eval_not_dp3_117_bool(y0, y1)
        if got_lut != exp or got_bool != exp:
            raise ValueError(f"NotDP3_117 single-bit mismatch at bit={bit}: lut={got_lut}, bool={got_bool}, exp={exp}")
        if eval_not_dp3_117_lut(y0, y1, 0, lut_w1) != 0:
            raise ValueError(f"NotDP3_117 monotonicity failed at bit={bit}")

    # All 16 nibble values of y[115..118] (bits 51..54 of y1)
    for nib in range(16):
        y1 = nib << 51
        exp = 0 if nib < 12 else 1
        got_lut = eval_not_dp3_117_lut(0, y1, 1, lut_w1)
        got_bool = eval_not_dp3_117_bool(0, y1)
        if got_lut != exp or got_bool != exp:
            raise ValueError(f"NotDP3_117 nibble mismatch at nib={nib}")
        if eval_not_dp3_117_lut(0, y1, 0, lut_w1) != 0:
            raise ValueError(f"NotDP3_117 monotonicity failed at nib={nib}")


def verify_u128_packing():
    """Verify exact 2-level u128 Phase-2/3 length-packing and diff-splitting formulas
    for B = 65,536, M_LO0 = 1,024 (BATCH_STEPS = 2^26), M_LO1 = 1,024 (SUPER_STEPS = 2^36),
    MID_MAX = 2^29 (HI_STEP = 2^65), CKPT_STRIDE = 2^111, L_MAX = 2^120.
    """
    M64 = 0xFFFFFFFFFFFFFFFF
    # Test Phase-2 len2 packing: cur_trail_blocks * 2^65 + mid * 2^36 + sub_b * 2^26 + (s_in + 1)
    cases_len2 = [
        (0, 0, 0, 0),
        (0, 0, 1023, (1 << 26) - 1),
        (0, (1 << 29) - 1, 1023, (1 << 26) - 1),
        ((1 << 55) - 1, (1 << 29) - 1, 1023, (1 << 26) - 1),
        (12345678901234567, (1 << 28) + 777, 513, 67108863),
    ]
    for tb, mid, sub_b, s_in in cases_len2:
        exact = (tb << 65) + (mid << 36) + (sub_b << 26) + (s_in + 1)
        off_in_super = ((sub_b << 26) + (s_in + 1)) & M64
        lo_part = (mid << 36) & M64
        w0 = (lo_part + off_in_super) & M64
        c0 = 1 if w0 < lo_part else 0
        w1 = (((tb << 1) + (mid >> 28)) + c0) & M64
        if (w0 | (w1 << 64)) != exact:
            raise ValueError(f"u128 len2 packing mismatch for {(tb, mid, sub_b, s_in)}")

    # Test Phase-3 Step 3a len1 packing: b_cnt * 2^26 + (k + 1)
    cases_len1 = [
        (0, 0),
        (0, (1 << 26) - 1),
        ((1 << 38) - 1, (1 << 26) - 1),
        ((1 << 94) - 1, (1 << 26) - 1),
        (339 * (1 << 85) + 9876543210987654321, 12345678),
    ]
    for b_cnt, k in cases_len1:
        exact = (b_cnt << 26) + (k + 1)
        bw0 = b_cnt & M64
        bw1 = (b_cnt >> 64) & M64
        lo_b = (bw0 << 26) & M64
        hi_b = ((bw1 << 26) | (bw0 >> 38)) & M64
        w0 = (lo_b + (k + 1)) & M64
        c0 = 1 if w0 < lo_b else 0
        w1 = (hi_b + c0) & M64
        if (w0 | (w1 << 64)) != exact:
            raise ValueError(f"u128 len1 packing mismatch for {(b_cnt, k)}")

    # Test Phase-3 Step 3b diff_len splitting into (q_diff, rem_batches, rem_tail)
    cases_diff = [
        0,
        1,
        (1 << 26) - 1,
        1 << 26,
        (1 << 111) - 1,
        1 << 111,
        511 * (1 << 111) + ((1 << 111) - 1),
        173 * (1 << 111) + 42 * (1 << 64) + 0xFEDCBA9876543210,
    ]
    for d in cases_diff:
        dw0 = d & M64
        dw1 = (d >> 64) & M64
        q_diff = dw1 >> 47
        rem_w0 = dw0
        rem_w1 = dw1 & 0x00007FFFFFFFFFFF
        rb_w0 = ((rem_w0 >> 26) | (rem_w1 << 38)) & M64
        rb_w1 = rem_w1 >> 26
        rem_batches = rb_w0 | (rb_w1 << 64)
        rem_tail = rem_w0 & 0x03FFFFFF
        rebuilt = (q_diff << 111) + (rem_batches << 26) + rem_tail
        if rebuilt != d or rem_batches >= (1 << 85) or rem_tail >= (1 << 26) or q_diff >= 512:
            raise ValueError(f"u128 diff split mismatch for {d}")


def verify_related_seeds(s0_words):
    """Verify related-seed S0 ^ tid (tid = 0..63) distinctness, bit balance, and pairwise HD."""
    digests = []
    seen = set()
    ones = 0
    for tid in range(64):
        msg = struct.pack("<4Q", s0_words[0] ^ tid, s0_words[1], s0_words[2], s0_words[3])
        dig = hashlib.sha3_256(msg).digest()
        if dig in seen:
            raise ValueError(f"Duplicate digest among related seeds at tid={tid}")
        seen.add(dig)
        digests.append(int.from_bytes(dig, "little"))
        ones += digests[-1].bit_count()
    # 64 * 256 = 16,384 bits; 6-sigma band around 8,192 is [7,808, 8,576]
    if not (7808 <= ones <= 8576):
        raise ValueError(f"Related-seed bit balance out of 6-sigma band: {ones}")
    hd_sum = 0
    pairs = 0
    for i in range(64):
        for j in range(i + 1, 64):
            hd_sum += (digests[i] ^ digests[j]).bit_count()
            pairs += 1
    mean_hd = hd_sum / pairs
    if not (120.0 <= mean_hd <= 136.0):
        raise ValueError(f"Related-seed pairwise HD out of range: {mean_hd:.2f}")
    return ones, mean_hd


def verify_mini_2level_phase2_phase3(s0_words):
    """End-to-end mini 12-bit 2-level batched Phase-2 (packed linear-probing DP_TABLE and
    multi-super-block checkpoint stride) + 2-level slow-path + 2-level batched Phase-3
    checkpoint binary-search & lockstep collision extraction.
    Returns (ckpts_recorded, bs_probes, extracted) so callers can assert non-vacuous coverage.
    """
    # Mini domain: 12-bit truncated step map F12(x) = SHA3-256(M(x))[:12 bits] with 6-bit DP (theta=3/64, mean trail ~21.3)
    # Mini schedule: BATCH = 2, SUPER = 4 (2 batches), CKPT_STRIDE = 8 (2 supers = 4 batches), L_MAX = 256 (32 ckpts)
    MASK12 = 0xFFF
    DP_SLOTS = 64

    def step12(x_int):
        msg = struct.pack("<4Q", x_int & 0xFFFFFFFFFFFFFFFF, 0, 0, 0)
        d = hashlib.sha3_256(msg).digest()
        return (d[0] | (d[1] << 8)) & MASK12

    def is_dp12(y_int):
        # 6-bit DP: low 4 bits == 0 and bits [5:4] < 3 (rate 3/64)
        return (y_int & 15) == 0 and ((y_int >> 4) & 3) < 3

    def run_batch2(cur, all_nz):
        for _ in range(2):
            cur = step12(cur)
            if is_dp12(cur):
                all_nz = 0
        return cur, all_nz

    s0 = s0_words[0] & MASK12
    dp_table = [0] * DP_SLOTS  # bit63=occ, bits62..13=tag(y), bits12..0=tid
    ckpt2 = [0] * 32
    cur_tid = 0
    cur = s0 ^ cur_tid
    ckpt2[0] = cur
    trail_steps = 0
    ckpts_recorded = 0
    found = False
    match_tid1 = match_tid2 = match_dp = len2 = 0

    for _super in range(2048):
        blk_start = cur
        all_nz = 1
        for _b in range(2):
            cur, all_nz = run_batch2(cur, all_nz)
        if all_nz == 0:
            # 2-level slow path: Level 1 (<= 2 batches) + Level 2 (<= 2 single steps)
            sub = blk_start
            sub_b = 0
            for bi in range(2):
                nxt_sub, sub_nz = run_batch2(sub, 1)
                if sub_nz == 0:
                    sub_b = bi
                    break
                sub = nxt_sub
            y = sub
            s_in = 0
            for si in range(2):
                y = step12(y)
                if is_dp12(y):
                    s_in = si
                    break
            bucket = (y >> 6) & 63
            tag = y
            inserted = False
            for p in range(DP_SLOTS):
                slot = (bucket + p) & 63
                ent = dp_table[slot]
                if (ent >> 63) == 0:
                    dp_table[slot] = (1 << 63) | (tag << 13) | cur_tid
                    inserted = True
                    break
                if ((ent >> 13) & 0xFFFF) == tag:
                    cand_tid1 = ent & 0x1FFF
                    if cand_tid1 != cur_tid:
                        match_tid1 = cand_tid1
                        match_tid2 = cur_tid
                        match_dp = y
                        len2 = trail_steps + sub_b * 2 + (s_in + 1)
                        found = True
                    inserted = True
                    break
            if not inserted:
                raise ValueError("Mini DP_TABLE full")
            if found:
                break
            cur_tid += 1
            cur = s0 ^ cur_tid
            ckpt2[0] = cur
            trail_steps = 0
        else:
            trail_steps += 4
            if (trail_steps % 8) == 0:
                cidx = trail_steps // 8
                if cidx >= 32:
                    cur_tid += 1
                    cur = s0 ^ cur_tid
                    ckpt2[0] = cur
                    trail_steps = 0
                else:
                    ckpt2[cidx] = cur
                    ckpts_recorded += 1

    if not found:
        raise ValueError("Mini 12-bit Phase-2 failed to find DP collision")

    # Phase 3 Step 3a: Replay trail 1 via run_batch2, recording ckpt1 every 4 batches (8 steps)
    ckpt1 = [0] * 32
    t1 = s0 ^ match_tid1
    ckpt1[0] = t1
    len1 = 0
    for bc in range(128):
        t1_prev = t1
        t1, sub_nz = run_batch2(t1, 1)
        if sub_nz == 0:
            y = t1_prev
            for k in range(2):
                y = step12(y)
                if y == match_dp:
                    len1 = bc * 2 + (k + 1)
                    break
            break
        if ((bc + 1) % 4) == 0 and ((bc + 1) // 4) < 32:
            ckpt1[(bc + 1) // 4] = t1
            ckpts_recorded += 1
    if len1 == 0:
        raise ValueError("Mini Phase-3a failed to locate match_dp on trail 1")

    # Step 3b: Binary search over 32 checkpoints (stride 8)
    t1_longer = len1 > len2
    diff_len = (len1 - len2) if t1_longer else (len2 - len1)
    short_len = len2 if t1_longer else len1
    q_diff = diff_len // 8
    rem_diff = diff_len % 8
    rem_batches = rem_diff // 2
    rem_tail = rem_diff % 2
    lo_c = 0
    hi_c = min(32, ((short_len - 1) // 8) + 1)
    bs_probes = 0
    while lo_c + 1 < hi_c:
        bs_probes += 1
        mid_c = (lo_c + hi_c) >> 1
        s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
        l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
        for _ in range(rem_batches):
            l_st, _ = run_batch2(l_st, 1)
        for _ in range(rem_tail):
            l_st = step12(l_st)
        if s_st == l_st:
            hi_c = mid_c
        else:
            lo_c = mid_c

    # Step 3c: Align & batched lockstep with single-batch rewind
    s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
    l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
    for _ in range(rem_batches):
        l_cur, _ = run_batch2(l_cur, 1)
    for _ in range(rem_tail):
        l_cur = step12(l_cur)
    if s_cur == l_cur:
        return ckpts_recorded, bs_probes, 0  # Robin Hood seed hit in 12-bit mini domain
    for _ in range(4):
        sp, lp = s_cur, l_cur
        s_cur, _ = run_batch2(s_cur, 1)
        l_cur, _ = run_batch2(l_cur, 1)
        if s_cur == l_cur:
            for _k in range(2):
                sn, ln = step12(sp), step12(lp)
                if sn == ln:
                    if sp == lp:
                        raise ValueError("Mini Phase-3c extracted identical preimages")
                    return ckpts_recorded, bs_probes, 1
                sp, lp = sn, ln
            raise ValueError("Mini Phase-3c rewind missed collision")
    raise ValueError("Mini Phase-3c failed to extract collision")


def main():
    req = json.load(sys.stdin)
    lut_w0, lut_w1 = build_and_verify_keccak_lut20()
    verify_not_dp3_117(lut_w1)
    verify_u128_packing()

    k_hot = StaticKeccak20Kernel(build_static_image(True), include_dp=True)
    k_cold = StaticKeccak20Kernel(build_static_image(False), include_dp=False)

    # Exact peak memory audit (strictly < 2^29.2872 B < 1 GiB << 2 GiB signed i32)
    lut_bytes = 1048576 * 32
    dp_bytes = 8192 * 8
    ckpt2_bytes = 512 * 32
    ctrl_bytes = 65536
    cold_aligned = ((k_cold.image_bytes + 31) // 32) * 32
    hot_aligned = ((65536 * k_hot.image_bytes + 31) // 32) * 32
    peak_ram = lut_bytes + dp_bytes + ckpt2_bytes + ctrl_bytes + cold_aligned + hot_aligned
    if peak_ram != 655123712 or math.log2(peak_ram) >= 29.2872 or peak_ram >= (1 << 30):
        raise ValueError(f"Peak RAM mismatch: {peak_ram} B")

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
    mini_extracted_total = 0

    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur_bytes = seed_bytes
        cur_words = struct.unpack("<4Q", cur_bytes)
        if idx == 0:
            seed0_related_ones, seed0_related_hd = verify_related_seeds(cur_words)
            mc, mb, me = verify_mini_2level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
            mini_extracted_total += me
        elif idx < 4:
            verify_related_seeds(cur_words)
            mc, mb, me = verify_mini_2level_phase2_phase3(cur_words)
            mini_ckpts_total += mc
            mini_bs_probes_total += mb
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
    if n_trials >= 4:
        if mini_ckpts_total < 4 or mini_bs_probes_total < 1 or mini_extracted_total < 1:
            raise ValueError(
                f"Mini Phase-2/3 coverage vacuous: ckpts={mini_ckpts_total}, "
                f"bs_probes={mini_bs_probes_total}, extracted={mini_extracted_total}"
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
                "mini_extracted_total": mini_extracted_total,
            })

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
