# -*- coding: utf-8 -*-
"""Organizer-executed verification and H1 empirical witness for 24-round SHA3-256
using the unified Phase-0 32 KiB KECCAK_LUT[0..1023] pure 1-bit wire-bank kernel.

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

BANK_WA  = 0   # 0..24
BANK_BA  = 25  # 25..49
BANK_BD  = 50  # 50..74
BANK_C   = 75  # 75..79
BANK_CR1 = 80  # 80..84
BANK_D   = 85  # 85..89

EXPECTED_HOT_BYTES = 30778
EXPECTED_COLD_BYTES = 30770
EXPECTED_HOT_SHA256 = "9143be75e1aa3fbf8f41267d8f37e873439fe3d4245f790b71a1260d5c65c275"
EXPECTED_COLD_SHA256 = "0baf634b7b3257a9240e90a2a469feb668aef5e7d7b3c3248951b927a946a68a"


def build_and_verify_keccak_lut_ram():
    """Phase-0 BuildKeccakLut(): populate aligned words 0x7C00..0x7FFF in 32,768-word RAM."""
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
        comb = ((idx >> 3) & 1) & (1 if (idx & 7) != 0 else 0)
        w0 = chi5 | (p_lo << 5) | (p_hi << 6) | (b << 7) | (or10 << 12) | (comb << 13)
        ea = KECCAK_LUT_WORD_BASE | idx
        if not (0x7C00 <= ea < 32768):
            raise ValueError("LUT word address out of bounds")
        ram[ea] = w0

    # Exhaustive verification of all 1,024 LUT words & OrLow30 single-bit patterns
    for idx in range(1024):
        v = ram[KECCAK_LUT_WORD_BASE | idx]
        if (v >> 14) != 0:
            raise ValueError("Unexpected upper bits in KECCAK_LUT word")
        lo = idx & 0x1F
        hi = (idx >> 5) & 0x1F
        b = lo ^ hi
        if ((v >> 7) & 0x1F) != b:
            raise ValueError("LUT xor5 mismatch")
        if ((v >> 5) & 1) != (bin(lo).count("1") & 1):
            raise ValueError("LUT parity5(lo) mismatch")
        if ((v >> 6) & 1) != (bin(hi).count("1") & 1):
            raise ValueError("LUT parity5(hi) mismatch")
        if ((v >> 12) & 1) != (1 if idx != 0 else 0):
            raise ValueError("LUT or10 mismatch")
    for bit_pos in range(30):
        chunk = bit_pos // 10
        local_bit = bit_pos % 10
        nz = [0, 0, 0]
        nz[chunk] = (ram[KECCAK_LUT_WORD_BASE | (1 << local_bit)] >> 12) & 1
        if nz[chunk] != 1:
            raise ValueError("OrLow30 single-bit detection failed")
        c_idx = nz[0] | (nz[1] << 1) | (nz[2] << 2) | (1 << 3)
        if ((ram[KECCAK_LUT_WORD_BASE | c_idx] >> 13) & 1) != 1:
            raise ValueError("OrLow30 combine failed on nonzero bit")
        c_idx0 = nz[0] | (nz[1] << 1) | (nz[2] << 2)
        if ((ram[KECCAK_LUT_WORD_BASE | c_idx0] >> 13) & 1) != 0:
            raise ValueError("OrLow30 all_nz=0 monotonicity failed")
    if ((ram[KECCAK_LUT_WORD_BASE | 0] >> 12) & 1) != 0:
        raise ValueError("OrLow30 zero-chunk mismatch")
    if ((ram[KECCAK_LUT_WORD_BASE | (1 << 3)] >> 13) & 1) != 0:
        raise ValueError("OrLow30 all-zero detection failed")
    return ram


def build_static_image(include_orlow30):
    """Build the self-contained straight-line fixed-width native binary image."""
    buf = bytearray()
    for i in range(25):
        if i < 4:
            kind = i
        elif i == 4:
            kind = 5  # 0x06
        elif i == 16:
            kind = 6  # 1 << 63
        else:
            kind = 4  # 0
        buf += struct.pack("<H", 0 | (0 << 2) | (i << 4) | (kind << 9))

    for rnd in range(24):
        for x in range(5):
            for k in range(32):
                buf += struct.pack("<H", 2 | (x << 2) | (k << 5))
        for x in range(5):
            buf += struct.pack("<I", 3 | ((BANK_CR1 + x) << 2) | ((BANK_C + x) << 9) | (1 << 16))
        for z in range(64):
            buf += struct.pack("<H", 0 | (3 << 2) | (z << 4))
        for i in range(25):
            if rnd < 23 or PI_DST[i] < 5:
                w_a = 3 | ((BANK_BA + PI_DST[i]) << 2) | ((BANK_WA + i) << 9) | (RHO[i] << 16)
                w_d = 3 | ((BANK_BD + PI_DST[i]) << 2) | ((BANK_D + (i % 5)) << 9) | (RHO[i] << 16)
                buf += struct.pack("<II", w_a, w_d)
        sq4 = 1 if rnd == 23 else 0
        max_y = 1 if rnd == 23 else 5
        rc = KECCAK_RC[rnd]
        for y in range(max_y):
            for z in range(64):
                iota = 1 if (y == 0 and ((rc >> z) & 1)) else 0
                buf += struct.pack("<H", 1 | (sq4 << 2) | (iota << 3) | (y << 4) | (z << 7))

    if include_orlow30:
        for chunk in range(3):
            buf += struct.pack("<H", 0 | (1 << 2) | (chunk << 4))
        buf += struct.pack("<H", 0 | (2 << 2))

    return bytes(buf)


class StaticKeccakKernel:
    """Decodes, audits, and emulates the serialized straight-line native image."""

    def __init__(self, image_bytes, include_orlow30):
        self.image_data = image_bytes
        self.image_bytes = len(image_bytes)
        self.image_sha256 = hashlib.sha256(image_bytes).hexdigest()
        self.include_orlow30 = include_orlow30
        self.mov64_count = 0
        self.imm64_count = 0
        self.rot64_count = 0
        self.not1_count = 0
        self.load_c_count = 0
        self.load_d_count = 0
        self.load_chi5_count = 0
        self.or10_count = 0
        self.comb_nz_count = 0
        self._audit_image()

    def _audit_image(self):
        img = self.image_data
        pc = 0
        n = len(img)
        while pc < n:
            b0 = img[pc]
            tag = b0 & 3
            if tag == 3:
                w32 = b0 | (img[pc + 1] << 8) | (img[pc + 2] << 16) | (img[pc + 3] << 24)
                pc += 4
                dst = (w32 >> 2) & 0x7F
                src = (w32 >> 9) & 0x7F
                if dst >= 90 or src >= 90:
                    raise ValueError("FIXED_ROT64 bank ID out of range")
                self.rot64_count += 1
            else:
                w16 = b0 | (img[pc + 1] << 8)
                pc += 2
                if tag == 1:
                    iota = (w16 >> 3) & 1
                    y = (w16 >> 4) & 7
                    if y >= 5:
                        raise ValueError("LOAD_CHI5_SLICE y out of range")
                    self.load_chi5_count += 1
                    if iota:
                        self.not1_count += 1
                elif tag == 2:
                    x = (w16 >> 2) & 7
                    if x >= 5:
                        raise ValueError("LOAD_C_PAIR x out of range")
                    self.load_c_count += 1
                else:
                    sub = (w16 >> 2) & 3
                    if sub == 0:
                        dst = (w16 >> 4) & 31
                        kind = (w16 >> 9) & 7
                        if dst >= 25 or kind > 6:
                            raise ValueError("INIT_LANE operand out of range")
                        if kind < 4:
                            self.mov64_count += 1
                        else:
                            self.imm64_count += 1
                    elif sub == 1:
                        chunk = (w16 >> 4) & 3
                        if chunk >= 3:
                            raise ValueError("OR10_SLICE chunk out of range")
                        self.or10_count += 1
                    elif sub == 2:
                        self.comb_nz_count += 1
                    else:
                        self.load_d_count += 1
        if pc != n:
            raise ValueError("Image decode misalignment")
        self.load256_count = (
            self.load_c_count + self.load_d_count + self.load_chi5_count + self.or10_count + self.comb_nz_count
        )
        self.total_boolean_gates = 0
        exp_bytes = EXPECTED_HOT_BYTES if self.include_orlow30 else EXPECTED_COLD_BYTES
        exp_sha = EXPECTED_HOT_SHA256 if self.include_orlow30 else EXPECTED_COLD_SHA256
        exp_loads = 12804 if self.include_orlow30 else 12800
        if self.image_bytes != exp_bytes or self.image_sha256 != exp_sha:
            raise ValueError(f"Image size/SHA256 mismatch: {self.image_bytes} / {self.image_sha256}")
        if (
            self.mov64_count != 4
            or self.imm64_count != 21
            or self.rot64_count != 1280
            or self.not1_count != 86
            or self.load_c_count != 3840
            or self.load_d_count != 1536
            or self.load_chi5_count != 7424
            or self.load256_count != exp_loads
        ):
            raise ValueError("Exact native op count mismatch")

    def execute_emulated(self, msg32, ram, all_nz_in=1):
        """Literally decode and execute the serialized binary image on 90 disjoint 1-bit wire banks."""
        x_words = struct.unpack("<4Q", msg32)
        wires = [bytearray(64) for _ in range(90)]
        nz0 = nz1 = nz2 = 0
        all_nz = all_nz_in
        img = self.image_data
        pc = 0
        n = len(img)
        lut_base = KECCAK_LUT_WORD_BASE

        while pc < n:
            b0 = img[pc]
            tag = b0 & 3
            if tag == 1:
                w16 = b0 | (img[pc + 1] << 8)
                pc += 2
                sq4 = (w16 >> 2) & 1
                iota = (w16 >> 3) & 1
                y = (w16 >> 4) & 7
                z = (w16 >> 7) & 63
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
                wires[rb][z] = (val & 1) ^ iota
                wires[rb + 1][z] = (val >> 1) & 1
                wires[rb + 2][z] = (val >> 2) & 1
                wires[rb + 3][z] = (val >> 3) & 1
                if not sq4:
                    wires[rb + 4][z] = (val >> 4) & 1
            elif tag == 2:
                w16 = b0 | (img[pc + 1] << 8)
                pc += 2
                x = (w16 >> 2) & 7
                z0 = ((w16 >> 5) & 31) << 1
                z1 = z0 + 1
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
            elif tag == 3:
                w32 = b0 | (img[pc + 1] << 8) | (img[pc + 2] << 16) | (img[pc + 3] << 24)
                pc += 4
                dst = (w32 >> 2) & 127
                src = (w32 >> 9) & 127
                sh = (w32 >> 16) & 63
                sw = wires[src]
                wires[dst] = sw[64 - sh:] + sw[:64 - sh] if sh else sw[:]
            else:
                w16 = b0 | (img[pc + 1] << 8)
                pc += 2
                sub = (w16 >> 2) & 3
                if sub == 3:
                    z = (w16 >> 4) & 63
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
                elif sub == 0:
                    dst = (w16 >> 4) & 31
                    kind = (w16 >> 9) & 7
                    if kind < 4:
                        dw = wires[dst]
                        v = x_words[kind]
                        for z in range(64):
                            dw[z] = (v >> z) & 1
                    elif kind == 4:
                        wires[dst] = bytearray(64)
                    elif kind == 5:
                        dw = bytearray(64)
                        dw[1] = 1
                        dw[2] = 1
                        wires[dst] = dw
                    else:
                        dw = bytearray(64)
                        dw[63] = 1
                        wires[dst] = dw
                elif sub == 1:
                    chunk = (w16 >> 4) & 3
                    base = chunk * 10
                    w0 = wires[0]
                    idx = (
                        w0[base]
                        | (w0[base + 1] << 1)
                        | (w0[base + 2] << 2)
                        | (w0[base + 3] << 3)
                        | (w0[base + 4] << 4)
                        | (w0[base + 5] << 5)
                        | (w0[base + 6] << 6)
                        | (w0[base + 7] << 7)
                        | (w0[base + 8] << 8)
                        | (w0[base + 9] << 9)
                    )
                    bit = (ram[lut_base | idx] >> 12) & 1
                    if chunk == 0:
                        nz0 = bit
                    elif chunk == 1:
                        nz1 = bit
                    else:
                        nz2 = bit
                else:
                    idx = nz0 | (nz1 << 1) | (nz2 << 2) | (all_nz << 3)
                    all_nz = (ram[lut_base | idx] >> 13) & 1

        out_words = []
        for wi in range(4):
            v = 0
            ww = wires[wi]
            for z in range(64):
                if ww[z]:
                    v |= 1 << z
            out_words.append(v)
        return struct.pack("<4Q", *out_words), all_nz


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
    # 64 * 256 = 16,384 bits -> mean 8,192, sd = 64 -> 6-sigma band [7808, 8576]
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


def verify_mini_dp_phase2_phase3(seed0_words):
    """Mini end-to-end 10-bit Phase-2 DP-table + Phase-3 CKPT1/CKPT2 binary-search extraction."""
    # Scaled 10-bit state space over canonical 32-byte SHA3-256 outputs (low 10 bits kept in w0)
    def step_f10(st_int):
        m = struct.pack("<4Q", st_int, 0, 0, 0)
        dig = hashlib.sha3_256(m).digest()
        return int.from_bytes(dig[0:2], "little") & 0x3FF

    # Scaled parameters mirroring full algorithm:
    # SUPER_STEPS = 4, MID_MAX = 4 -> HI_STEP = 16, CKPT_STRIDE = 8, L_MAX = 128, DP predicate: (y & 7) == 0
    dp_table = {}
    extracted = None
    s0 = seed0_words[0] & 0x3FF
    for tid in range(64):
        cur = s0 ^ tid
        ckpt2 = [cur]
        step_cnt = 0
        hit = None
        while step_cnt < 128:
            cur = step_f10(cur)
            step_cnt += 1
            if (step_cnt & 7) == 0:
                ckpt2.append(cur)
            if (cur & 7) == 0:
                hit = (cur, step_cnt)
                break
        if hit is None:
            continue
        dp_val, len2 = hit
        prev_tid = dp_table.get(dp_val)
        if prev_tid is None:
            dp_table[dp_val] = tid
            continue
        if prev_tid == tid:
            continue
        # Phase 3 Step 3a: replay trail 1 recording CKPT1 every 8 steps
        t1 = s0 ^ prev_tid
        ckpt1 = [t1]
        len1 = 0
        while len1 < 128:
            t1 = step_f10(t1)
            len1 += 1
            if (len1 & 7) == 0:
                ckpt1.append(t1)
            if t1 == dp_val:
                break
        if t1 != dp_val:
            continue
        # Step 3b: binary search over checkpoints
        t1_longer = len1 > len2
        diff_len = (len1 - len2) if t1_longer else (len2 - len1)
        short_len = len2 if t1_longer else len1
        if short_len == 0:
            continue
        q_diff = diff_len >> 3
        rem_diff = diff_len & 7
        hi_c = ((short_len - 1) >> 3) + 1
        lo_c = 0
        while lo_c + 1 < hi_c:
            mid_c = (lo_c + hi_c) >> 1
            s_st = ckpt2[mid_c] if t1_longer else ckpt1[mid_c]
            l_st = ckpt1[q_diff + mid_c] if t1_longer else ckpt2[q_diff + mid_c]
            for _ in range(rem_diff):
                l_st = step_f10(l_st)
            if s_st == l_st:
                hi_c = mid_c
            else:
                lo_c = mid_c
        # Step 3c: linear lockstep scan in [lo_c * 8, (lo_c + 1) * 8]
        s_cur = ckpt2[lo_c] if t1_longer else ckpt1[lo_c]
        l_cur = ckpt1[q_diff + lo_c] if t1_longer else ckpt2[q_diff + lo_c]
        for _ in range(rem_diff):
            l_cur = step_f10(l_cur)
        if s_cur == l_cur:
            continue
        for _ in range(8):
            s_nxt = step_f10(s_cur)
            l_nxt = step_f10(l_cur)
            if s_nxt == l_nxt:
                if s_cur != l_cur and step_f10(s_cur) == step_f10(l_cur):
                    extracted = (s_cur, l_cur)
                break
            s_cur, l_cur = s_nxt, l_nxt
        if extracted is not None:
            break
    if extracted is None:
        raise ValueError("Mini Phase-2/3 DP-table checkpoint binary-search failed to extract a 10-bit collision")


def main():
    req = json.load(sys.stdin)
    ram = build_and_verify_keccak_lut_ram()
    img_hot = build_static_image(include_orlow30=True)
    img_cold = build_static_image(include_orlow30=False)
    k_hot = StaticKeccakKernel(img_hot, include_orlow30=True)
    k_cold = StaticKeccakKernel(img_cold, include_orlow30=False)

    # Check RAM budget arithmetic: 8*30778 + 30770 = 276,994 B -> 277,024 B word-aligned
    kernel_ram = ((8 * k_hot.image_bytes + k_cold.image_bytes + 31) // 32) * 32
    peak_ram = 524288 + 16384 + 32768 + kernel_ram + 65536
    if kernel_ram != 277024 or peak_ram != 916000 or peak_ram >= 1048576:
        raise ValueError(f"RAM layout check failed: kernel={kernel_ram}, peak={peak_ram}")

    rows = []
    total_steps = 0
    total_evals = 0
    pref8_hits = 0
    dp12_hits = 0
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
            verify_mini_dp_phase2_phase3(cur_words)
        elif idx < 4:
            verify_related_seeds(cur_words)

        seen = {}
        pair = None
        steps = 0
        for step in range(1, 1501):
            dig = hashlib.sha3_256(cur_bytes).digest()
            w0, w1, w2, _ = struct.unpack("<4Q", dig)
            total_evals += 1
            if (w0 & 0xFF) == 0:
                pref8_hits += 1
                if ((w0 >> 8) & 0xF) < 13:
                    dp12_hits += 1
            bkt = ((w1 >> 52) & 0xFFF) | ((w2 & 0xF) << 12)
            tag47 = (w2 >> 4) & 0x7FFFFFFFFFFF
            bkt_tag63 = bkt | (tag47 << 16)
            bkt_nibble_hist[0][bkt & 0xF] += 1
            bkt_nibble_hist[1][(bkt >> 4) & 0xF] += 1
            bkt_nibble_hist[2][(bkt >> 8) & 0xF] += 1
            bkt_nibble_hist[3][(bkt >> 12) & 0xF] += 1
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

        # Literally decode and execute the binary image on colliding endpoint states
        # (256 hot-image evals on trials 0..127 + 64 cold-image evals on trials 0..31 = 320 full bit-exact decoded emulations)
        parity_checked = 0
        if idx < 128:
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            fa, nza = k_hot.execute_emulated(ma, ram, all_nz_in=1)
            fb, nzb = k_hot.execute_emulated(mb, ram, all_nz_in=1)
            hot_emulated_count += 2
            exp_nza = 1 if (struct.unpack_from("<Q", da, 0)[0] & 0x3FFFFFFF) != 0 else 0
            exp_nzb = 1 if (struct.unpack_from("<Q", db, 0)[0] & 0x3FFFFFFF) != 0 else 0
            if fa != da or fb != db or nza != exp_nza or nzb != exp_nzb:
                raise ValueError(f"Hot binary-image parity or OrLow30 mismatch on trial {idx}")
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

    # Host-enforced statistical assertions for ALL H1 sub-claims
    n_trials = len(rows)
    if n_trials >= 64:
        mean_steps = total_steps / n_trials
        if not (115.0 <= mean_steps <= 205.0):
            raise ValueError(f"H1 birthday walk-length mean out of [115, 205]: {mean_steps:.2f}")
    if total_evals >= 4000:
        p_pre = 1.0 / 256.0
        exp_pre = total_evals * p_pre
        sd_pre = math.sqrt(total_evals * p_pre * (1.0 - p_pre))
        if abs(pref8_hits - exp_pre) > 6.0 * sd_pre:
            raise ValueError(f"H1 scaled prefilter rate out of 6-sigma band: {pref8_hits} vs {exp_pre:.1f}")
        p_dp = 13.0 / 4096.0
        exp_dp = total_evals * p_dp
        sd_dp = math.sqrt(total_evals * p_dp * (1.0 - p_dp))
        if abs(dp12_hits - exp_dp) > 6.0 * sd_dp:
            raise ValueError(f"H1 scaled DP(13/2^12) rate out of 6-sigma band: {dp12_hits} vs {exp_dp:.1f}")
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
                "pref8_hits": pref8_hits,
                "dp12_hits": dp12_hits,
                "mean_steps_x100": int(round((total_steps / n_trials) * 100)),
                "max_nibble_chi2_x100": int(round(max_chi2 * 100)),
                "hot_emulated_count": hot_emulated_count,
                "cold_emulated_count": cold_emulated_count,
            })

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
