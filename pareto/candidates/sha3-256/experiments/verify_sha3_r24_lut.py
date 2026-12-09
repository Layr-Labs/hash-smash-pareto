# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for 24-round SHA3-256
using the unified 26-bit Phase-0 32 KiB KECCAK_LUT[0..1023], zero-gate LUT loop
counters, exact NotDP3_117, explicit prefix-free wire-bank ISA (1 primitive per
instruction, explicit inline 64-bit immediates, separate NOT1_WA0), and batched Phase 2/3.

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

KECCAK_LUT_WORD_BASE = 0x7C00  # 31,744..32,767 < 32,768 (byte base 0xF8000)

EXPECTED_HOT_BYTES = 23893
EXPECTED_COLD_BYTES = 23868
EXPECTED_HOT_SHA256 = "6780941d55f3d43d54603717ec1cfc8702c51fea70f24826e31cd88fd33d12fe"
EXPECTED_COLD_SHA256 = "bac7173d734c9a91abcffa6d4fa89f6241ee95740efaf772f0cb9673ea2f9001"


def build_and_verify_keccak_lut_ram():
    """Phase-0 BuildKeccakLut(): populate 26-bit aligned words 0x7C00..0x7FFF in 32,768-word RAM."""
    ram = [0] * 32768
    for idx in range(1024):
        lo = idx & 0x1F
        hi = (idx >> 5) & 0x1F
        b = lo ^ hi
        chi5 = 0
        for j in range(5):
            bj = (b >> j) & 1
            bj1 = (b >> ((j + 1) % 5)) & 1
            bj2 = (b >> ((j + 2) % 5)) & 1
            chi5 |= (bj ^ ((1 ^ bj1) & bj2)) << j
        p_lo = (lo ^ (lo >> 1) ^ (lo >> 2) ^ (lo >> 3) ^ (lo >> 4)) & 1
        p_hi = (hi ^ (hi >> 1) ^ (hi >> 2) ^ (hi >> 3) ^ (hi >> 4)) & 1
        or10 = 1 if idx != 0 else 0
        comb4 = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        inc10 = (idx + 1) & 0x3FF
        cont10 = 1 if idx != 1023 else 0
        dp_tail7 = 1 if ((idx & 0x1F) != 0 or (((idx >> 5) & 1) & ((idx >> 6) & 1)) != 0) else 0
        w0 = (
            chi5
            | (p_lo << 5)
            | (p_hi << 6)
            | (b << 7)
            | (or10 << 12)
            | (comb4 << 13)
            | (inc10 << 14)
            | (cont10 << 24)
            | (dp_tail7 << 25)
        )
        ea = KECCAK_LUT_WORD_BASE | idx
        if not (0x7C00 <= ea < 32768):
            raise ValueError("LUT word address out of bounds")
        ram[ea] = w0

    # Exhaustive verification of all 1,024 LUT words
    for idx in range(1024):
        v = ram[KECCAK_LUT_WORD_BASE | idx]
        if (v >> 26) != 0:
            raise ValueError("Unexpected upper bits in 26-bit KECCAK_LUT word")
        lo = idx & 0x1F
        hi = (idx >> 5) & 0x1F
        if ((v >> 7) & 0x1F) != (lo ^ hi):
            raise ValueError("LUT xor5 mismatch")
        if ((v >> 5) & 1) != (bin(lo).count("1") & 1):
            raise ValueError("LUT parity5(lo) mismatch")
        if ((v >> 6) & 1) != (bin(hi).count("1") & 1):
            raise ValueError("LUT parity5(hi) mismatch")
        if ((v >> 12) & 1) != (1 if idx != 0 else 0):
            raise ValueError("LUT or10 mismatch")
        if ((v >> 14) & 0x3FF) != ((idx + 1) & 0x3FF):
            raise ValueError("LUT inc10 mismatch")
        if ((v >> 24) & 1) != (1 if idx != 1023 else 0):
            raise ValueError("LUT cont10 mismatch")

    # Verify exact 1,024-iteration 10-bit LUT loop counter
    lo_reg = 0
    iters = 0
    while True:
        w = ram[KECCAK_LUT_WORD_BASE | lo_reg]
        lo_reg = (w >> 14) & 0x3FF
        cont = (w >> 24) & 1
        iters += 1
        if not cont:
            break
        if iters > 1024:
            raise ValueError("LUT 10-bit loop counter failed to halt")
    if iters != 1024 or lo_reg != 0:
        raise ValueError(f"LUT 10-bit loop counter mismatch: iters={iters}, lo={lo_reg}")

    # Exhaustive dp_tail7 check across all 32 x 16 = 512 (y[110..114], y[115..118]) combinations
    for low5 in range(32):
        for nib in range(16):
            idx = low5 | (((nib >> 2) & 1) << 5) | (((nib >> 3) & 1) << 6)
            got = (ram[KECCAK_LUT_WORD_BASE | idx] >> 25) & 1
            exp = 0 if (low5 == 0 and nib < 12) else 1
            if got != exp:
                raise ValueError(f"dp_tail7 mismatch low5={low5} nib={nib}")
    return ram


def build_static_image(include_dp):
    """Build the self-contained byte-aligned stateless prefix-free native binary image:
    1 primitive per instruction, explicit inline 64-bit immediates (0xF4), separate NOT1_WA0 (0xF5).
    """
    buf = bytearray()
    for i in range(4):
        buf += bytes([0xEF, (0 << 5) | i])
    for i in range(4):
        buf += bytes([0xEF, (1 << 5) | i])
    buf += bytes([0xEF, (2 << 5) | 1])
    buf += bytes([0xF4, 79]) + struct.pack("<Q", 0x0000000000000006)
    for x in range(4):
        buf += bytes([0xE8 + x])
    buf += bytes([0xF4, 84]) + struct.pack("<Q", 0x000000000000000C)
    for z in range(64):
        buf += bytes([z])
    for i in range(4):
        buf += bytes([0xED]) + struct.pack("<H", PI_DST[i] | (i << 5) | (RHO[i] << 10))
    buf += bytes([0xF4, 25 + 15]) + struct.pack("<Q", 0x0000000030000000)
    buf += bytes([0xF4, 25 + 8]) + struct.pack("<Q", 0x0000100000000000)
    nonzero_r0_ba = {PI_DST[0], PI_DST[1], PI_DST[2], PI_DST[3], PI_DST[4], PI_DST[16]}
    for d in range(25):
        if d not in nonzero_r0_ba:
            buf += bytes([0xEF, (4 << 5) | d])
    for i in range(25):
        buf += bytes([0xEE]) + struct.pack("<H", PI_DST[i] | ((i % 5) << 5) | (RHO[i] << 10))
    rc0 = KECCAK_RC[0]
    for y in range(5):
        for z in range(64):
            buf += bytes([0xE0 + y, z])
            if y == 0 and ((rc0 >> z) & 1):
                buf += bytes([0xF5, z])

    for rnd in range(1, 24):
        for x in range(5):
            for k in range(32):
                buf += bytes([((x + 2) << 5) | k])
        for x in range(5):
            buf += bytes([0xE8 + x])
        for z in range(64):
            buf += bytes([z])
        for i in range(25):
            if rnd < 23 or PI_DST[i] < 5:
                dst = PI_DST[i]
                sh = RHO[i]
                buf += bytes([0xED]) + struct.pack("<H", dst | (i << 5) | (sh << 10))
                buf += bytes([0xEE]) + struct.pack("<H", dst | ((i % 5) << 5) | (sh << 10))
        rc = KECCAK_RC[rnd]
        if rnd < 23:
            for y in range(5):
                for z in range(64):
                    buf += bytes([0xE0 + y, z])
                    if y == 0 and ((rc >> z) & 1):
                        buf += bytes([0xF5, z])
        else:
            for z in range(64):
                buf += bytes([0xE5, z])
                if (rc >> z) & 1:
                    buf += bytes([0xF5, z])

    if include_dp:
        for chunk in range(11):
            buf += bytes([0xF0, chunk])
        buf += bytes([0xF1, 0xF2, 0xF3])

    return bytes(buf)


class StaticKeccakKernel:
    """Decodes, audits, and emulates the serialized straight-line native image."""

    def __init__(self, image_bytes, include_dp):
        self.image_data = image_bytes
        self.image_bytes = len(image_bytes)
        self.image_sha256 = hashlib.sha256(image_bytes).hexdigest()
        self.include_dp = include_dp
        self.mov64_count = 0
        self.imm64_count = 0
        self.rot64_count = 0
        self.not1_count = 0
        self.load_c_count = 0
        self.load_d_count = 0
        self.load_chi5_count = 0
        self.dp_lut_count = 0
        self.total_instructions = 0
        self._audit_image()

    def _audit_image(self):
        img = self.image_data
        pc = 0
        n = len(img)
        while pc < n:
            op = img[pc]
            pc += 1
            self.total_instructions += 1
            if op < 0x40:
                self.load_d_count += 1
            elif op < 0xE0:
                x = (op >> 5) - 2
                if x < 0 or x >= 5:
                    raise ValueError("LOAD_C_PAIR x out of range")
                self.load_c_count += 1
            elif op <= 0xE5:
                z = img[pc]
                pc += 1
                if z >= 64:
                    raise ValueError("LOAD_CHI5_SLICE z out of range")
                self.load_chi5_count += 1
            elif 0xE8 <= op <= 0xEC:
                self.rot64_count += 1
            elif op == 0xED:
                p = img[pc] | (img[pc + 1] << 8)
                pc += 2
                if (p & 31) >= 25 or ((p >> 5) & 31) >= 25:
                    raise ValueError("ROT_BA lane out of range")
                self.rot64_count += 1
            elif op == 0xEE:
                p = img[pc] | (img[pc + 1] << 8)
                pc += 2
                if (p & 31) >= 25 or ((p >> 5) & 7) >= 5:
                    raise ValueError("ROT_BD operand out of range")
                self.rot64_count += 1
            elif op == 0xEF:
                spec = img[pc]
                pc += 1
                kind = spec >> 5
                arg = spec & 31
                if kind in (0, 1):
                    if arg >= 4:
                        raise ValueError("INIT move operand out of range")
                    self.mov64_count += 1
                elif kind == 2:
                    if arg != 1:
                        raise ValueError("INIT not1 operand out of range")
                    self.not1_count += 1
                elif kind == 4:
                    if arg >= 25:
                        raise ValueError("INIT zero operand out of range")
                    self.imm64_count += 1
                else:
                    raise ValueError("Unknown INIT_SIMPLE kind")
            elif op == 0xF0:
                ch = img[pc]
                pc += 1
                if ch >= 11:
                    raise ValueError("DP_OR10 chunk out of range")
                self.dp_lut_count += 1
            elif op in (0xF1, 0xF2, 0xF3):
                self.dp_lut_count += 1
            elif op == 0xF4:
                bank = img[pc]
                pc += 9  # 1-byte bank + 8-byte explicit little-endian u64 immediate
                if bank >= 90:
                    raise ValueError("LOAD_IMM64 bank out of range")
                self.imm64_count += 1
            elif op == 0xF5:
                z = img[pc]
                pc += 1
                if z >= 64:
                    raise ValueError("NOT1_WA0 z out of range")
                self.not1_count += 1
            else:
                raise ValueError(f"Unknown opcode 0x{op:02x}")
        if pc != n:
            raise ValueError("Image decode misalignment")
        self.load256_count = self.load_c_count + self.load_d_count + self.load_chi5_count + self.dp_lut_count
        self.total_boolean_gates = 0
        exp_bytes = EXPECTED_HOT_BYTES if self.include_dp else EXPECTED_COLD_BYTES
        exp_sha = EXPECTED_HOT_SHA256 if self.include_dp else EXPECTED_COLD_SHA256
        exp_loads = 12654 if self.include_dp else 12640
        exp_insns = 14030 if self.include_dp else 14016
        if self.image_bytes != exp_bytes or self.image_sha256 != exp_sha:
            raise ValueError(f"Image size/SHA256 mismatch: {self.image_bytes} / {self.image_sha256}")
        if (
            self.total_instructions != exp_insns
            or self.mov64_count != 8
            or self.imm64_count != 23
            or self.rot64_count != 1258
            or self.not1_count != 87
            or self.load_c_count != 3680
            or self.load_d_count != 1536
            or self.load_chi5_count != 7424
            or self.load256_count != exp_loads
        ):
            raise ValueError("Exact native op count mismatch")

    def execute_emulated(self, msg32, ram, all_nz_in=1):
        """Literally decode and execute the serialized binary image on 90 disjoint 1-bit wire banks."""
        x_words = struct.unpack("<4Q", msg32)
        wires = [bytearray(64) for _ in range(90)]
        nz = [0] * 12
        c0 = 0
        all_nz = all_nz_in
        img = self.image_data
        pc = 0
        n = len(img)
        lut_base = KECCAK_LUT_WORD_BASE

        while pc < n:
            op = img[pc]
            pc += 1
            if op < 0x40:
                z = op
                idx = (
                    wires[79][z]
                    | (wires[75][z] << 1)
                    | (wires[76][z] << 2)
                    | (wires[77][z] << 3)
                    | (wires[78][z] << 4)
                    | (wires[81][z] << 5)
                    | (wires[82][z] << 6)
                    | (wires[83][z] << 7)
                    | (wires[84][z] << 8)
                    | (wires[80][z] << 9)
                )
                val = ram[lut_base | idx]
                wires[85][z] = (val >> 7) & 1
                wires[86][z] = (val >> 8) & 1
                wires[87][z] = (val >> 9) & 1
                wires[88][z] = (val >> 10) & 1
                wires[89][z] = (val >> 11) & 1
            elif op < 0xE0:
                x = (op >> 5) - 2
                z0 = (op & 31) << 1
                z1 = z0 | 1
                idx = (
                    wires[x][z0]
                    | (wires[x + 5][z0] << 1)
                    | (wires[x + 10][z0] << 2)
                    | (wires[x + 15][z0] << 3)
                    | (wires[x + 20][z0] << 4)
                    | (wires[x][z1] << 5)
                    | (wires[x + 5][z1] << 6)
                    | (wires[x + 10][z1] << 7)
                    | (wires[x + 15][z1] << 8)
                    | (wires[x + 20][z1] << 9)
                )
                val = ram[lut_base | idx]
                cw = wires[75 + x]
                cw[z0] = (val >> 5) & 1
                cw[z1] = (val >> 6) & 1
            elif op <= 0xE5:
                z = img[pc]
                pc += 1
                if op <= 0xE4:
                    y, sq4 = op - 0xE0, 0
                else:
                    y, sq4 = 0, 1
                rb = y * 5
                ba = 25 + rb
                bd = 50 + rb
                idx = (
                    wires[ba][z]
                    | (wires[ba + 1][z] << 1)
                    | (wires[ba + 2][z] << 2)
                    | (wires[ba + 3][z] << 3)
                    | (wires[ba + 4][z] << 4)
                    | (wires[bd][z] << 5)
                    | (wires[bd + 1][z] << 6)
                    | (wires[bd + 2][z] << 7)
                    | (wires[bd + 3][z] << 8)
                    | (wires[bd + 4][z] << 9)
                )
                val = ram[lut_base | idx]
                wires[rb][z] = val & 1
                wires[rb + 1][z] = (val >> 1) & 1
                wires[rb + 2][z] = (val >> 2) & 1
                wires[rb + 3][z] = (val >> 3) & 1
                if not sq4:
                    wires[rb + 4][z] = (val >> 4) & 1
            elif 0xE8 <= op <= 0xEC:
                x = op - 0xE8
                sw = wires[75 + x]
                wires[80 + x] = sw[63:] + sw[:63]
            elif op == 0xED:
                p = img[pc] | (img[pc + 1] << 8)
                pc += 2
                dst_i = p & 31
                src_i = (p >> 5) & 31
                sh = (p >> 10) & 63
                sw = wires[src_i]
                wires[25 + dst_i] = sw[64 - sh:] + sw[:64 - sh] if sh else sw[:]
            elif op == 0xEE:
                p = img[pc] | (img[pc + 1] << 8)
                pc += 2
                dst_i = p & 31
                src_i = (p >> 5) & 7
                sh = (p >> 10) & 63
                sw = wires[85 + src_i]
                wires[50 + dst_i] = sw[64 - sh:] + sw[:64 - sh] if sh else sw[:]
            elif op == 0xEF:
                spec = img[pc]
                pc += 1
                kind = spec >> 5
                arg = spec & 31
                if kind == 0:
                    dw = wires[arg]
                    v = x_words[arg]
                    for z in range(64):
                        dw[z] = (v >> z) & 1
                elif kind == 1:
                    wires[75 + arg] = wires[arg][:]
                elif kind == 2:
                    wires[76][63] ^= 1
                else:
                    wires[25 + arg] = bytearray(64)
            elif op == 0xF0:
                ch = img[pc]
                pc += 1
                base_bit = ch * 10
                idx = 0
                for j in range(10):
                    bp = base_bit + j
                    idx |= wires[bp >> 6][bp & 63] << j
                nz[ch] = (ram[lut_base | idx] >> 12) & 1
            elif op == 0xF1:
                w1 = wires[1]
                idx = w1[46] | (w1[47] << 1) | (w1[48] << 2) | (w1[49] << 3) | (w1[50] << 4) | (w1[53] << 5) | (w1[54] << 6)
                nz[11] = (ram[lut_base | idx] >> 25) & 1
            elif op == 0xF2:
                idx = (
                    nz[0] | (nz[1] << 1) | (nz[2] << 2) | (nz[3] << 3) | (nz[4] << 4)
                    | (nz[5] << 5) | (nz[6] << 6) | (nz[7] << 7) | (nz[8] << 8) | (nz[9] << 9)
                )
                c0 = (ram[lut_base | idx] >> 12) & 1
            elif op == 0xF3:
                idx = c0 | (nz[10] << 1) | (nz[11] << 2) | (all_nz << 3)
                all_nz = (ram[lut_base | idx] >> 13) & 1
            elif op == 0xF4:
                bank = img[pc]
                imm = struct.unpack_from("<Q", img, pc + 1)[0]
                pc += 9
                dw = wires[bank]
                for z in range(64):
                    dw[z] = (imm >> z) & 1
            else:
                z = img[pc]
                pc += 1
                wires[0][z] ^= 1

        out_words = []
        for wi in range(4):
            v = 0
            ww = wires[wi]
            for z in range(64):
                if ww[z]:
                    v |= 1 << z
            out_words.append(v)
        return struct.pack("<4Q", *out_words), all_nz


def verify_dp_tail_circuit_exhaustively(hot_img, ram):
    """Test the exact decoded NotDP3_117 tail (last 25 bytes of EvalStepF_Hot) on all 256 single bits and 16 nibbles."""
    tail = hot_img[-25:]
    if tail[0] != 0xF0 or tail[-1] != 0xF3:
        raise ValueError("Unexpected NotDP3_117 tail boundaries")

    def run_tail(y_bytes, all_nz_in=1):
        wires = [bytearray(64) for _ in range(4)]
        words = struct.unpack("<4Q", y_bytes)
        for wi in range(4):
            v = words[wi]
            for z in range(64):
                wires[wi][z] = (v >> z) & 1
        nz = [0] * 12
        c0 = 0
        all_nz = all_nz_in
        pc = 0
        while pc < len(tail):
            op = tail[pc]
            pc += 1
            if op == 0xF0:
                ch = tail[pc]
                pc += 1
                idx = 0
                for j in range(10):
                    bp = ch * 10 + j
                    idx |= wires[bp >> 6][bp & 63] << j
                nz[ch] = (ram[KECCAK_LUT_WORD_BASE | idx] >> 12) & 1
            elif op == 0xF1:
                w1 = wires[1]
                idx = w1[46] | (w1[47] << 1) | (w1[48] << 2) | (w1[49] << 3) | (w1[50] << 4) | (w1[53] << 5) | (w1[54] << 6)
                nz[11] = (ram[KECCAK_LUT_WORD_BASE | idx] >> 25) & 1
            elif op == 0xF2:
                idx = sum(nz[j] << j for j in range(10))
                c0 = (ram[KECCAK_LUT_WORD_BASE | idx] >> 12) & 1
            else:
                idx = c0 | (nz[10] << 1) | (nz[11] << 2) | (all_nz << 3)
                all_nz = (ram[KECCAK_LUT_WORD_BASE | idx] >> 13) & 1
        return all_nz

    if run_tail(b"\x00" * 32, 1) != 0:
        raise ValueError("NotDP3_117 failed on all-zero digest")
    for bit in range(256):
        yb = (1 << bit).to_bytes(32, "little")
        exp = 1 if bit < 115 else 0
        if run_tail(yb, 1) != exp:
            raise ValueError(f"NotDP3_117 single-bit mismatch at bit {bit}")
    for nib in range(16):
        yb = (nib << 115).to_bytes(32, "little")
        exp = 0 if nib < 12 else 1
        if run_tail(yb, 1) != exp or run_tail(yb, 0) != 0:
            raise ValueError(f"NotDP3_117 nibble/monotonicity mismatch at nib={nib}")


def verify_u128_length_formulas():
    """Verify exact u128 Phase-2 len2 packing, Phase-3a len1 packing, and Phase-3b diff splitting."""
    mask64 = (1 << 64) - 1
    for ctb, mid, b, s_in in (
        (0, 0, 0, 0),
        (0, 0, 1023, 32767),
        (0, (1 << 39) - 1, 1023, 32767),
        (0, (1 << 40) - 1, 1023, 32767),
        ((1 << 55) - 1, (1 << 40) - 1, 1023, 32767),
    ):
        exact = ctb * (1 << 65) + mid * (1 << 25) + b * (1 << 15) + (s_in + 1)
        off_in_super = (b << 15) + (s_in + 1)
        lo_part = (mid << 25) & mask64
        w0 = (lo_part + off_in_super) & mask64
        c0 = 1 if w0 < lo_part else 0
        w1 = (((ctb << 1) + (mid >> 39)) + c0) & mask64
        if ((w1 << 64) | w0) != exact:
            raise ValueError("u128 len2 formula mismatch")

    for b_cnt_val, k in (
        (0, 0),
        (0, 32767),
        ((1 << 49) - 1, 32767),
        (1 << 49, 0),
        ((1 << 96) - 1, 32767),
        ((1 << 105) - 1, 32767),
    ):
        exact = b_cnt_val * 32768 + (k + 1)
        bw0 = b_cnt_val & mask64
        bw1 = b_cnt_val >> 64
        lo_b = (bw0 << 15) & mask64
        hi_b = ((bw1 << 15) | (bw0 >> 49)) & mask64
        w0 = (lo_b + (k + 1)) & mask64
        c0 = 1 if w0 < lo_b else 0
        w1 = (hi_b + c0) & mask64
        if ((w1 << 64) | w0) != exact:
            raise ValueError("u128 len1 formula mismatch")

    for diff_val in (0, 1, 32767, 32768, mask64, 1 << 64, (1 << 111) - 1, 1 << 111, (1 << 120) - 1):
        dw0 = diff_val & mask64
        dw1 = diff_val >> 64
        q_diff = dw1 >> 47
        rem_w0 = dw0
        rem_w1 = dw1 & 0x00007FFFFFFFFFFF
        rem_val = (rem_w1 << 64) | rem_w0
        rb_w0 = ((rem_w0 >> 15) | ((rem_w1 << 49) & mask64)) & mask64
        rb_w1 = rem_w1 >> 15
        rt = rem_w0 & 0x7FFF
        if q_diff * (1 << 111) + rem_val != diff_val or (((rb_w1 << 64) | rb_w0) << 15) + rt != rem_val:
            raise ValueError("u128 diff split formula mismatch")


def verify_related_seeds(seed0_words):
    """Test H1 related-seed S0 ^ tid (tid = 0..63) distinctness, bit balance, and Hamming distance."""
    outputs = []
    ones_total = 0
    for tid in range(64):
        m = struct.pack("<4Q", seed0_words[0] ^ tid, seed0_words[1], seed0_words[2], seed0_words[3])
        dig = hashlib.sha3_256(m).digest()
        outputs.append(dig)
        ones_total += sum(bin(b).count("1") for b in dig)
    if len(set(outputs)) != 64:
        raise ValueError("Related seeds S0^tid produced duplicate outputs")
    if abs(ones_total - 8192) > 384:
        raise ValueError(f"Related-seed bit balance out of 6-sigma band: {ones_total}")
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


def verify_mini_batched_phase2_phase3(seed0_words):
    """Mini end-to-end 12-bit batched Phase-2 (packed 64-bit linear-probing DP_TABLE, multi-super-block
    checkpoint stride 128 = 2*64) + two-level slow-path + batched Phase-3 binary-search & lockstep recovery.
    """
    mask12 = 0xFFF

    def step_f12(st_int):
        m = struct.pack("<4Q", st_int, 0, 0, 0)
        dig = hashlib.sha3_256(m).digest()
        return int.from_bytes(dig[0:2], "little") & mask12

    def is_dp(y):
        return (y & 7) == 0 and ((y >> 3) & 3) < 3

    def run_batch16(cur, all_nz):
        for _ in range(16):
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
        # Packed 64-bit DP_TABLE: bit63=occ, bits62..13=tag, bits12..0=tid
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
            all_nz = 1
            for _lo1 in range(4):
                cur, all_nz = run_batch16(cur, all_nz)
            cur_len += 64
            if all_nz == 0:
                sub = blk_start
                sub_off = 0
                sub_found = False
                for _b in range(4):
                    nxt, sub_nz = run_batch16(sub, 1)
                    if sub_nz == 0:
                        sub_found = True
                        break
                    sub = nxt
                    sub_off += 16
                if not sub_found:
                    raise ValueError("Mini two-level slow-path Level 1 failed")
                y = sub
                s_in = 0
                dp_found = False
                for k in range(16):
                    y = step_f12(y)
                    if is_dp(y):
                        s_in = k + 1
                        dp_found = True
                        break
                if not dp_found:
                    raise ValueError("Mini two-level slow-path Level 2 failed")
                exact_len = blk_len + sub_off + s_in
                bucket = (y >> 3) & dp_mask
                tag = y  # full 12-bit tag packed in bits 62..13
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
            # Multi-super-block checkpoint stride = 128 = 2 * 64 = 8 * 16 batches
            if (cur_len & 127) == 0:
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

        # Phase 3a: batched replay of trail 1 (batch=16, stride=128=8 batches)
        t1 = seed_base ^ match_tid1
        ckpt1 = {0: t1}
        b_cnt = 0
        len1 = None
        for _ in range(256):
            prev_t1 = t1
            nxt_t1, sub_nz = run_batch16(t1, 1)
            if sub_nz == 0:
                y = prev_t1
                for k in range(16):
                    y = step_f12(y)
                    if y == match_dp:
                        len1 = b_cnt * 16 + (k + 1)
                        break
                break
            t1 = nxt_t1
            b_cnt += 1
            if (b_cnt & 7) == 0:
                ckpt1[b_cnt >> 3] = t1
        if len1 is None:
            raise ValueError("Mini Phase 3a batched replay failed to locate match_dp")

        # Phase 3b: binary search over checkpoints (stride=128 = 2^7)
        t1_longer = len1 > len2
        diff_len = (len1 - len2) if t1_longer else (len2 - len1)
        short_len = len2 if t1_longer else len1
        q_diff = diff_len >> 7
        rem_diff = diff_len & 127
        rem_batches = rem_diff >> 4
        rem_tail = rem_diff & 15
        lo_c = 0
        hi_c = ((short_len - 1) >> 7) + 1
        while lo_c + 1 < hi_c:
            mid_c = (lo_c + hi_c) >> 1
            s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
            l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
            for _ in range(rem_batches):
                l_st, _ = run_batch16(l_st, 1)
            for _ in range(rem_tail):
                l_st = step_f12(l_st)
            if s_st == l_st:
                hi_c = mid_c
            else:
                lo_c = mid_c

        # Phase 3c: align + batched lockstep (8 batches per stride 128) + rewind
        s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
        l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
        for _ in range(rem_batches):
            l_cur, _ = run_batch16(l_cur, 1)
        for _ in range(rem_tail):
            l_cur = step_f12(l_cur)
        if s_cur == l_cur:
            continue
        for _ in range(8):
            s_prev, l_prev = s_cur, l_cur
            s_cur, _ = run_batch16(s_cur, 1)
            l_cur, _ = run_batch16(l_cur, 1)
            if s_cur == l_cur:
                sp, lp = s_prev, l_prev
                for _ in range(16):
                    sn, ln = step_f12(sp), step_f12(lp)
                    if sn == ln:
                        if sp != lp and step_f12(sp) == step_f12(lp):
                            extracted = (sp, lp)
                        break
                    sp, lp = sn, ln
                break
        if extracted is not None:
            break
    if extracted is None:
        raise ValueError("Mini batched Phase-2/3 recovery failed to extract a 12-bit collision")


def main():
    req = json.load(sys.stdin)
    ram = build_and_verify_keccak_lut_ram()
    img_hot = build_static_image(include_dp=True)
    img_cold = build_static_image(include_dp=False)
    k_hot = StaticKeccakKernel(img_hot, include_dp=True)
    k_cold = StaticKeccakKernel(img_cold, include_dp=False)
    verify_dp_tail_circuit_exhaustively(img_hot, ram)
    verify_u128_length_formulas()

    # Check RAM budget arithmetic: 32*23893 + 23868 = 788,444 B -> 788,448 B word-aligned
    kernel_ram = ((32 * k_hot.image_bytes + k_cold.image_bytes + 31) // 32) * 32
    peak_ram = 65536 + 16384 + 32768 + kernel_ram + 65536
    if kernel_ram != 788448 or peak_ram != 968672 or peak_ram >= 1048576:
        raise ValueError(f"RAM layout check failed: kernel={kernel_ram}, peak={peak_ram}")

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
            verify_mini_batched_phase2_phase3(cur_words)
        elif idx < 4:
            verify_related_seeds(cur_words)
            verify_mini_batched_phase2_phase3(cur_words)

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
        if idx < 128:
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            fa, nza = k_hot.execute_emulated(ma, ram, all_nz_in=1)
            fb, nzb = k_hot.execute_emulated(mb, ram, all_nz_in=1)
            hot_emulated_count += 2
            aw0, aw1 = struct.unpack_from("<2Q", da, 0)
            bw0, bw1 = struct.unpack_from("<2Q", db, 0)
            exp_nza = 0 if (aw0 == 0 and (aw1 & ((1 << 51) - 1)) == 0 and (((aw1 >> 51) & 0xF) < 12)) else 1
            exp_nzb = 0 if (bw0 == 0 and (bw1 & ((1 << 51) - 1)) == 0 and (((bw1 >> 51) & 0xF) < 12)) else 1
            if fa != da or fb != db or nza != exp_nza or nzb != exp_nzb:
                raise ValueError(f"Hot binary-image parity or NotDP3_117 mismatch on trial {idx}")
            if idx == 0:
                fa0, nza0 = k_hot.execute_emulated(ma, ram, all_nz_in=0)
                if fa0 != da or nza0 != 0:
                    raise ValueError("Hot binary-image all_nz=0 monotonicity failed")
            if idx < 32:
                ca, _ = k_cold.execute_emulated(ma, ram, all_nz_in=1)
                cb, _ = k_cold.execute_emulated(mb, ram, all_nz_in=1)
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
