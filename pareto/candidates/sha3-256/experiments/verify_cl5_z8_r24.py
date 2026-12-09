# -*- coding: utf-8 -*-
"""Deterministic verifier, self-contained static gate-RAM-256 EvalStepF pure 1-bit wire-bank image builder/emulator,
and 14-bit birthday witness generator for SHA3-256 r=24 using CL5-Z8 (win=58,
t*=799683) + uniform all-24-round Phase-0 32 KiB THETA_CHI5_LUT[0..1023] (0x7C00..0x7FFF) with Stage-1 R1 fusion, Stage-2 R2..R23 explicit fixed_rotate[64] wiring, and pure-Boolean C[x] & D[x] across all 24 rounds.
Pure Python standard library; zero wall-clock or OS randomness.
"""
import hashlib
import json
import math
import sys

MASK64 = (1 << 64) - 1

RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009, 0x000000000000008A,
    0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)

RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)

PI_FWD = tuple((y, (2 * x + 3 * y) % 5) for y in range(5) for x in range(5))
PI_DST = tuple(xp + 5 * yp for (xp, yp) in PI_FWD)

Z_ACT_MASK = 0xFC00000000000003
Z_FRZ_MASK = 0x03FFFFFFFFFFFFFC
UNP_0 = 0x03FFFFFF807FFFFC
UNP_2 = 0x000FFFFFFFFFFFFC
UNP_3 = 0x03FFFFFFFFF00FFC

STEP_MASKS = (
    0x000000000001C000, 0x00000000000E0000, 0x0000000000700000, 0x0000000003800000,
    0x000000001C000000, 0x00000000E0000000, 0x0000000700000000, 0x0000003800000000,
    0x000001C000000000, 0x00000E0000000000, 0x0000700000000000, 0x0003800000000000,
    0x001C000000000000, 0x00E0000000000000, 0x0700000000000000, 0x3800000000000000,
    0xC000000000000001, 0x000000000000000E, 0x0000000000000030,
)

THETA_CHI5_LUT_BASE = 0x7C00  # 1,024 aligned 256-bit words: 0x7C00..0x7FFF (< 32768); d=0 slice 0x7C00..0x7C1F = CHI5_LUT[0..31]

SPEC_T_STAR = 799683
SPEC_M3_0 = 0x2D9819C500225881
SPEC_M3_2 = 0xCC0002022900A900
SPEC_M3_3 = 0xD09AE12822500A02
SPEC_C4_0 = 0xBBFFFFFFFFFFFFFF
SPEC_C4_1 = 0xEBFFFFFFFFFFFFFD
SPEC_C4_2 = 0xFFFFFFFFFFFFFFFF
SPEC_C4_3 = 0x83FFFFFFFFFFFFFF
SPEC_C4_4 = 0x7BFFFFFFFFFFFFFF
SPEC_C1_0 = 0xFE817D7785B97DF3
SPEC_C1_2 = 0xFB65BEFFDADCBEF9
SPEC_KB0_0 = 0x4A7AE26A55EA6EF7
SPEC_KB0_1 = 0x63D24CD607166FCF
SPEC_KB0_2 = 0x19DFE3A485F7E442
SPEC_KB0_3 = 0xF3B9A9EC3E114918
SPEC_KB0_4 = 0x19AC730E063460C3
SPEC_KV4 = 0xC998BBEF2E51BA87
SPEC_KRHS = 0x7503155BAEFC8F34
SPEC_CANCEL_0 = 0x010018C500225080
SPEC_CANCEL_2 = 0x000002020900A100
SPEC_CANCEL_3 = 0x0002E02802500200
SPEC_CANCEL_VAL = 0xFDFA0A21E91A08FF


def rol64(x, r):
    r &= 63
    if r == 0:
        return x & MASK64
    return ((x << r) | (x >> (64 - r))) & MASK64


def ror64(x, r):
    return rol64(x, (64 - r) & 63)


def keccak_round(A, rc):
    c0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20]
    c1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21]
    c2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22]
    c3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23]
    c4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24]
    d0 = c4 ^ rol64(c1, 1)
    d1 = c0 ^ rol64(c2, 1)
    d2 = c1 ^ rol64(c3, 1)
    d3 = c2 ^ rol64(c4, 1)
    d4 = c3 ^ rol64(c0, 1)
    b0 = A[0] ^ d0
    b10 = rol64(A[1] ^ d1, 1)
    b20 = rol64(A[2] ^ d2, 62)
    b5 = rol64(A[3] ^ d3, 28)
    b15 = rol64(A[4] ^ d4, 27)
    b16 = rol64(A[5] ^ d0, 36)
    b1 = rol64(A[6] ^ d1, 44)
    b11 = rol64(A[7] ^ d2, 6)
    b21 = rol64(A[8] ^ d3, 55)
    b6 = rol64(A[9] ^ d4, 20)
    b7 = rol64(A[10] ^ d0, 3)
    b17 = rol64(A[11] ^ d1, 10)
    b2 = rol64(A[12] ^ d2, 43)
    b12 = rol64(A[13] ^ d3, 25)
    b22 = rol64(A[14] ^ d4, 39)
    b23 = rol64(A[15] ^ d0, 41)
    b8 = rol64(A[16] ^ d1, 45)
    b18 = rol64(A[17] ^ d2, 15)
    b3 = rol64(A[18] ^ d3, 21)
    b13 = rol64(A[19] ^ d4, 8)
    b14 = rol64(A[20] ^ d0, 18)
    b24 = rol64(A[21] ^ d1, 2)
    b9 = rol64(A[22] ^ d2, 61)
    b19 = rol64(A[23] ^ d3, 56)
    b4 = rol64(A[24] ^ d4, 14)
    return [
        b0 ^ ((~b1 & MASK64) & b2) ^ rc,
        b1 ^ ((~b2 & MASK64) & b3),
        b2 ^ ((~b3 & MASK64) & b4),
        b3 ^ ((~b4 & MASK64) & b0),
        b4 ^ ((~b0 & MASK64) & b1),
        b5 ^ ((~b6 & MASK64) & b7),
        b6 ^ ((~b7 & MASK64) & b8),
        b7 ^ ((~b8 & MASK64) & b9),
        b8 ^ ((~b9 & MASK64) & b5),
        b9 ^ ((~b5 & MASK64) & b6),
        b10 ^ ((~b11 & MASK64) & b12),
        b11 ^ ((~b12 & MASK64) & b13),
        b12 ^ ((~b13 & MASK64) & b14),
        b13 ^ ((~b14 & MASK64) & b10),
        b14 ^ ((~b10 & MASK64) & b11),
        b15 ^ ((~b16 & MASK64) & b17),
        b16 ^ ((~b17 & MASK64) & b18),
        b17 ^ ((~b18 & MASK64) & b19),
        b18 ^ ((~b19 & MASK64) & b15),
        b19 ^ ((~b15 & MASK64) & b16),
        b20 ^ ((~b21 & MASK64) & b22),
        b21 ^ ((~b22 & MASK64) & b23),
        b22 ^ ((~b23 & MASK64) & b24),
        b23 ^ ((~b24 & MASK64) & b20),
        b24 ^ ((~b20 & MASK64) & b21),
    ]


def chi_bp(v0, c0, v1, c1, v2, c2):
    nc1 = (~c1) & MASK64
    q_zero = ((~v1 & ~nc1) | (~v2 & ~c2)) & MASK64
    q_one = (~v1 & nc1 & ~v2 & c2) & MASK64
    and_m = v1 & v2
    q_var = (~q_zero & ~q_one) & MASK64
    xor_m = v0 & q_var
    out_v = v0 | q_var
    out_c = (c0 ^ q_one) & (~out_v & MASK64)
    return out_v, out_c, and_m.bit_count(), xor_m.bit_count()


def eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0_tgt, c2_tgt, theta_only=False):
    c1_v = [0] * 5
    c1_c = [0] * 5
    r1x = 0
    r1a = 0
    for x in range(5):
        if x == 0:
            c1_v[0] = Z_ACT_MASK
            c1_c[0] = c0_tgt & Z_FRZ_MASK
            vs = [a1_v[5 * y] & Z_ACT_MASK for y in range(5)]
            oa = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
            r1x += sum(v.bit_count() for v in vs) - oa.bit_count()
        elif x == 2:
            c1_v[2] = 0
            c1_c[2] = c2_tgt
        else:
            vs = [a1_v[x + 5 * y] for y in range(5)]
            oa = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
            c1_v[x] = oa
            cc = a1_c[x] ^ a1_c[x + 5] ^ a1_c[x + 10] ^ a1_c[x + 15] ^ a1_c[x + 20]
            c1_c[x] = cc & (~oa & MASK64)
            r1x += sum(v.bit_count() for v in vs) - oa.bit_count()

    d1_v = [0] * 5
    d1_c = [0] * 5
    for x in range(5):
        lv, lc = c1_v[(x - 1) % 5], c1_c[(x - 1) % 5]
        rv, rc = rol64(c1_v[(x + 1) % 5], 1), rol64(c1_c[(x + 1) % 5], 1)
        d1_v[x] = lv | rv
        d1_c[x] = (lc ^ rc) & (~d1_v[x] & MASK64)
        r1x += (lv & rv).bit_count()

    ok_cancel = Z_FRZ_MASK & (~rol64(c1_v[3], 1) & MASK64)
    cancel_y = {
        0: ok_cancel & m3_0 & (~m3_2 & MASK64) & (~m3_3 & MASK64),
        2: ok_cancel & m3_2 & (~m3_0 & MASK64) & (~m3_3 & MASK64),
        3: ok_cancel & m3_3 & (~m3_0 & MASK64) & (~m3_2 & MASK64),
    }
    c1_3_r1 = rol64(c1_c[3], 1)

    b1_v = [0] * 25
    b1_c = [0] * 25
    for ax in range(5):
        for ay in range(5):
            idx = ax + 5 * ay
            cm = cancel_y[ay] if (ax == 2 and ay in cancel_y) else 0
            ncm = (~cm) & MASK64
            r1x += ((a1_v[idx] & d1_v[ax]) & ncm).bit_count()
            sv = (a1_v[idx] | d1_v[ax]) & ncm
            sc = ((a1_c[idx] ^ d1_c[ax]) & (~sv & MASK64) & ncm) | ((~c1_3_r1 & MASK64) & cm)
            xp, yp = PI_FWD[idx]
            b1_v[xp + 5 * yp] = rol64(sv, RHO[idx])
            b1_c[xp + 5 * yp] = rol64(sc, RHO[idx])

    a2_v = [0] * 25
    a2_c = [0] * 25
    for y in range(5):
        for x in range(5):
            i0 = x + 5 * y
            i1 = ((x + 1) % 5) + 5 * y
            i2 = ((x + 2) % 5) + 5 * y
            ov, oc, na, nx = chi_bp(b1_v[i0], b1_c[i0], b1_v[i1], b1_c[i1], b1_v[i2], b1_c[i2])
            if x == 0 and y == 0:
                oc ^= RC[1] & (~ov & MASK64)
            a2_v[i0], a2_c[i0] = ov, oc
            if not theta_only:
                r1a += na
                r1x += nx

    r2x = 0
    c2_v = [0] * 5
    for x in range(5):
        vs = [a2_v[x + 5 * y] for y in range(5)]
        oa = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
        c2_v[x] = oa
        r2x += sum(v.bit_count() for v in vs) - oa.bit_count()

    d2_v = [0] * 5
    for x in range(5):
        lv, rv = c2_v[(x - 1) % 5], rol64(c2_v[(x + 1) % 5], 1)
        d2_v[x] = lv | rv
        r2x += (lv & rv).bit_count()

    for ax in range(5):
        for ay in range(5):
            r2x += (a2_v[ax + 5 * ay] & d2_v[ax]).bit_count()

    if theta_only:
        return r1x + r2x
    return r1x + r1a + r2x + 3200


def optimize_c1_targets_2stage(m3_0, m3_2, m3_3, c4_m):
    b3_v = (0, Z_ACT_MASK, 0, 0, Z_ACT_MASK)
    b3_c = (m3_0, 0, m3_2, m3_3, 0)
    a1_v = [0] * 25
    a1_c = [0] * 25
    for y in range(5):
        bv = (MASK64, Z_ACT_MASK, MASK64, b3_v[y], 0)
        bc = (0, 0, 0, b3_c[y], c4_m[y])
        for x in range(5):
            ov, oc, _, _ = chi_bp(
                bv[x], bc[x],
                bv[(x + 1) % 5], bc[(x + 1) % 5],
                bv[(x + 2) % 5], bc[(x + 2) % 5],
            )
            if x == 0 and y == 0:
                oc ^= RC[0] & (~ov & MASK64)
            a1_v[x + 5 * y], a1_c[x + 5 * y] = ov, oc

    # Stage A: 3-pass single-bit minimization of full R1+R2
    c0 = MASK64
    c2 = MASK64
    best_a = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2, theta_only=False)
    for _ in range(3):
        bm = 1
        for _z in range(64):
            if (Z_ACT_MASK & bm) == 0:
                g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2, theta_only=False)
                if g < best_a:
                    best_a = g
                    c0 ^= bm
            g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bm, theta_only=False)
            if g < best_a:
                best_a = g
                c2 ^= bm
            bm = rol64(bm, 1)

    # Stage B: 3-pass single + paired minimization of R1_theta + R2_theta
    best_b = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2, theta_only=True)
    for _ in range(3):
        bm = 1
        for _z in range(64):
            bm_prev = ror64(bm, 1)
            if (Z_ACT_MASK & bm) == 0:
                g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2, theta_only=True)
                if g < best_b:
                    best_b = g
                    c0 ^= bm
                g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2 ^ bm_prev, theta_only=True)
                if g < best_b:
                    best_b = g
                    c0 ^= bm
                    c2 ^= bm_prev
                g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bm, c2 ^ bm, theta_only=True)
                if g < best_b:
                    best_b = g
                    c0 ^= bm
                    c2 ^= bm
            g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bm, theta_only=True)
            if g < best_b:
                best_b = g
                c2 ^= bm
            bm = rol64(bm, 1)
    return c0, c2, best_b


def build_theta_chi5_lut_ram():
    """Phase 0 deterministic BuildThetaChi5Lut: populate MEM[0x7C00..0x7FFF] (1,024 words = 32,768 B).
    Index idx = a0 | (a1<<1) | (a2<<2) | (a3<<3) | (a4<<4) | (d0<<5) | (d1<<6) | (d2<<7) | (d3<<8) | (d4<<9).
    The d=0 slice (0x7C00..0x7C1F) is bit-for-bit identical to CHI5_LUT[0..31].
    """
    ram = [0] * 32768
    for idx in range(1024):
        b0 = ((idx >> 0) & 1) ^ ((idx >> 5) & 1)
        b1 = ((idx >> 1) & 1) ^ ((idx >> 6) & 1)
        b2 = ((idx >> 2) & 1) ^ ((idx >> 7) & 1)
        b3 = ((idx >> 3) & 1) ^ ((idx >> 8) & 1)
        b4 = ((idx >> 4) & 1) ^ ((idx >> 9) & 1)
        a0 = b0 ^ ((1 - b1) & b2)
        a1 = b1 ^ ((1 - b2) & b3)
        a2 = b2 ^ ((1 - b3) & b4)
        a3 = b3 ^ ((1 - b4) & b0)
        a4 = b4 ^ ((1 - b0) & b1)
        ram[THETA_CHI5_LUT_BASE | idx] = a0 | (a1 << 1) | (a2 << 2) | (a3 << 3) | (a4 << 4)
    return ram


class StaticEvalStepFKernel:
    """Exact static gate-RAM-256 EvalStepF image builder, slot allocator, binary encoder, and emulator."""

    def __init__(self, p):
        self.p = p
        self.next_wid = 257  # 1..256 = input bits x[0..255]
        self.ops_prefix = []  # ('xor1', ...), ('load_chi5', ...), or ('load_theta_chi5', ...)
        self.counts = {
            "r0_sol": 0, "r0_chi_lin": 0, "r0_chi_lut": 0,
            "r1_cd": 0, "r1_chi_lut": 0, "r1_nonlut_rows": 0, "r1_nonlut_ad_xors": 0,
            "r2_cd": 0,
        }
        self._build_ir()
        self._allocate_and_encode()

    def _xor2(self, a, b):
        if a == 0:
            return b
        if b == 0:
            return a
        if a == 1:
            return b ^ 1
        if b == 1:
            return a ^ 1
        if a == b or a == (b ^ 1):
            raise ValueError("Unexpected implicit XOR cancellation in EvalStepF")
        wid = self.next_wid
        self.next_wid += 1
        self.ops_prefix.append(("xor1", wid, a, b))
        return 2 * wid

    def _xorw(self, a, b):
        return [self._xor2(x, y) for x, y in zip(a, b)]

    def _rolw(self, a, r):
        r &= 63
        return a if r == 0 else a[64 - r :] + a[: 64 - r]

    def _rorw(self, a, r):
        return self._rolw(a, (64 - r) & 63)

    def _cw(self, val):
        return [(val >> z) & 1 for z in range(64)]

    def _maskw(self, a, m):
        return [a[z] if ((m >> z) & 1) else 0 for z in range(64)]

    def _or_disj(self, a, b):
        out = []
        for x, y in zip(a, b):
            if x != 0 and y != 0:
                raise ValueError("Non-disjoint wiring OR")
            out.append(y if x == 0 else x)
        return out

    def _byte_rot(self, w, sh, rot):
        tmp = [w[sh + i] if i < 8 else 0 for i in range(64)]
        return self._rolw(tmp, rot)

    def _chi_row_const_analysis(self, a5, d5):
        """Symbolic constant-wire analysis for b_k = a_k ^ d_k where d_k == 0 means single wire/const a_k,
        and d_k >= 2 means canonicalized non-constant 2-wire sum a_k ^ d_k (a_k >= 2, d_k >= 2)."""
        b5 = [a if d == 0 else -1 for a, d in zip(a5, d5)]
        is_c = [False] * 5
        cval = [0] * 5
        n_and = 0
        n_xor = 0
        for x in range(5):
            w0 = b5[x]
            w1_raw = b5[(x + 1) % 5]
            w1 = (w1_raw ^ 1) if w1_raw >= 0 else -1
            w2 = b5[(x + 2) % 5]
            if w1 == 0 or w2 == 0:
                q_c, q_v = True, 0
            elif w1 == 1 and w2 == 1:
                q_c, q_v = True, 1
            elif w1 == 1:
                q_c, q_v = False, w2
            elif w2 == 1:
                q_c, q_v = False, w1
            else:
                n_and += 1
                q_c, q_v = False, None
            if w0 in (0, 1) and q_c:
                is_c[x] = True
                cval[x] = w0 ^ q_v
            elif w0 in (0, 1) or q_c:
                is_c[x] = False
            else:
                n_xor += 1
                is_c[x] = False
        return is_c, cval, n_and, n_xor

    def _emit_r0_chi(self, B0, rc_val):
        A1 = [[0] * 64 for _ in range(25)]
        luts = 0
        zeros5 = (0, 0, 0, 0, 0)
        for y in range(5):
            for z in range(64):
                b5 = [B0[5 * y + x][z] for x in range(5)]
                is_c, cval, n_and, _ = self._chi_row_const_analysis(b5, zeros5)
                if n_and >= 1:
                    dst5, out5, exp_c5 = [], [], []
                    for x in range(5):
                        if is_c[x]:
                            dst5.append(0)
                            out5.append(cval[x])
                            exp_c5.append(cval[x])
                        else:
                            wid = self.next_wid
                            self.next_wid += 1
                            dst5.append(wid)
                            out5.append(2 * wid)
                            exp_c5.append(-1)
                    self.ops_prefix.append(("load_chi5", tuple(dst5), tuple(b5), tuple(exp_c5)))
                    luts += 1
                    for x in range(5):
                        w = out5[x]
                        if x == 0 and y == 0 and ((rc_val >> z) & 1):
                            w ^= 1
                        A1[5 * y + x][z] = w
                else:
                    for x in range(5):
                        w0 = b5[x]
                        w1 = b5[(x + 1) % 5] ^ 1
                        w2 = b5[(x + 2) % 5]
                        if w1 == 0 or w2 == 0:
                            q = 0
                        elif w1 == 1:
                            q = w2
                        elif w2 == 1:
                            q = w1
                        else:
                            raise ValueError("Unexpected AND in non-LUT R0 row")
                        w = self._xor2(w0, q)
                        if x == 0 and y == 0 and ((rc_val >> z) & 1):
                            w ^= 1
                        A1[5 * y + x][z] = w
        return A1, luts

    def _emit_r1_theta_chi_fused(self, B1_A, B1_D, rc_val):
        """Fuse R1 (A1^D1) into THETA_CHI5_LUT on the exact 283 non-trivial rows (150 nonlinear n_and>=1 + 133 linear-chi n_and==0,n_xor==1);
        keep the 37 zero-chi rows (35 A1^D1 xor[1]) 100% pure Boolean so zero zero-chi (A^D-only) LUT calls occur."""
        A2 = [[0] * 64 for _ in range(25)]
        luts = 0
        nonlut_rows = 0
        nonlut_ad_xors = 0
        for y in range(5):
            for z in range(64):
                a5 = [B1_A[5 * y + x][z] for x in range(5)]
                d5 = [B1_D[5 * y + x][z] for x in range(5)]
                is_c, cval, n_and, n_xor = self._chi_row_const_analysis(a5, d5)
                if (n_and + n_xor) >= 1:
                    dst5, out5, exp_c5 = [], [], []
                    for x in range(5):
                        if is_c[x]:
                            dst5.append(0)
                            out5.append(cval[x])
                            exp_c5.append(cval[x])
                        else:
                            wid = self.next_wid
                            self.next_wid += 1
                            dst5.append(wid)
                            out5.append(2 * wid)
                            exp_c5.append(-1)
                    self.ops_prefix.append(("load_theta_chi5", tuple(dst5), tuple(a5), tuple(d5), tuple(exp_c5)))
                    luts += 1
                    for x in range(5):
                        w = out5[x]
                        if x == 0 and y == 0 and ((rc_val >> z) & 1):
                            w ^= 1
                        A2[5 * y + x][z] = w
                else:
                    nonlut_rows += 1
                    pre_ops = len(self.ops_prefix)
                    b5 = [self._xor2(a5[k], d5[k]) for k in range(5)]
                    nonlut_ad_xors += len(self.ops_prefix) - pre_ops
                    for x in range(5):
                        w0 = b5[x]
                        w1 = b5[(x + 1) % 5] ^ 1
                        w2 = b5[(x + 2) % 5]
                        if w1 == 0 or w2 == 0:
                            q = 0
                        elif w1 == 1:
                            q = w2
                        elif w2 == 1:
                            q = w1
                        else:
                            raise ValueError("Unexpected AND in pure-Boolean zero-chi R1 row")
                        w = self._xor2(w0, q)
                        if x == 0 and y == 0 and ((rc_val >> z) & 1):
                            w ^= 1
                        A2[5 * y + x][z] = w
        return A2, luts, nonlut_rows, nonlut_ad_xors

    def _build_ir(self):
        p = self.p
        v0 = [2 * (1 + z) for z in range(64)]
        v1 = [2 * (65 + z) for z in range(64)]
        v2 = [2 * (129 + z) for z in range(64)]
        w3 = [2 * (193 + z) for z in range(64)]

        u0 = self._byte_rot(w3, 0, 58)
        u1 = self._byte_rot(w3, 8, 58)
        u2 = self._byte_rot(w3, 16, 58)
        u3 = self._byte_rot(w3, 24, 58)
        u4 = self._byte_rot(w3, 32, 58)
        w1v = self._byte_rot(w3, 40, 58)
        w4v = self._byte_rot(w3, 48, 58)
        v3 = self._byte_rot(w3, 56, 6)

        c4 = p["C4"]
        t0 = self._xorw(self._xorw(v0, v1), v2)
        w14_eff = self._xorw(self._maskw(w1v, c4[1]), self._maskw(w4v, c4[4]))
        r_u0 = self._rorw(u0, 43)
        r_u1 = self._rolw(u1, 7)
        r_u2 = self._rorw(u2, 8)
        r_u3 = self._rorw(u3, 36)
        r_u4 = self._rorw(u4, 27)
        r_w1v = self._rorw(w1v, 44)
        r_w4v = self._rorw(w4v, 41)

        b0_0 = self._xorw(self._xorw(self._xorw(self._rorw(v1, 3), r_u3), r_w4v), self._cw(p["KB0"][0]))
        b0_1 = self._xorw(self._xorw(self._rolw(v2, 3), r_u4), self._cw(p["KB0"][1]))
        b0_4 = self._xorw(self._xorw(self._rorw(v0, 45), r_u2), self._cw(p["KB0"][4]))

        rhs = self._xorw(
            self._xorw(
                self._xorw(self._maskw(b0_0, Z_FRZ_MASK), self._maskw(b0_1, Z_FRZ_MASK)),
                self._xorw(self._maskw(b0_4, Z_FRZ_MASK), self._maskw(self._rorw(t0, 12), Z_FRZ_MASK)),
            ),
            self._xorw(
                self._xorw(self._maskw(r_u0, Z_FRZ_MASK), self._maskw(r_w1v, Z_FRZ_MASK)),
                self._xorw(
                    self._maskw(r_u1, Z_FRZ_MASK),
                    self._xorw(self._maskw(self._rorw(w14_eff, 12), Z_FRZ_MASK), self._maskw(self._cw(p["KRHS"]), Z_FRZ_MASK)),
                ),
            ),
        )
        rhs_r12 = self._rolw(rhs, 12)
        for sm in STEP_MASKS:
            v3 = self._or_disj(v3, self._xorw(self._maskw(self._rolw(v3, 3), sm), self._maskw(rhs_r12, sm)))
        v4 = self._xorw(self._xorw(self._xorw(t0, v3), w14_eff), self._cw(p["KV4"]))
        b0_2 = self._xorw(self._xorw(self._xorw(self._rorw(v3, 9), r_u0), r_w1v), self._cw(p["KB0"][2]))
        b0_3 = self._xorw(self._xorw(self._rorw(v4, 12), r_u1), self._cw(p["KB0"][3]))
        self.counts["r0_sol"] = len(self.ops_prefix)

        B0 = [
            b0_0, u0, v0, self._cw(p["M3_0"]), self._cw(c4[0]),
            b0_1, u1, v1, w1v,                 self._cw(c4[1]),
            b0_2, u2, v2, self._cw(p["M3_2"]), self._cw(c4[2]),
            b0_3, u3, v3, self._cw(p["M3_3"]), self._cw(c4[3]),
            b0_4, u4, v4, w4v,                 self._cw(c4[4]),
        ]
        pre = len(self.ops_prefix)
        A1, r0_luts = self._emit_r0_chi(B0, RC[0])
        self.counts["r0_chi_lut"] = r0_luts
        self.counts["r0_chi_lin"] = (len(self.ops_prefix) - pre) - r0_luts

        # R1 pure-Boolean C1 and D1 (139 xor[1])
        pre = len(self.ops_prefix)
        c1_0 = self._or_disj(
            self._xorw(
                self._xorw(self._maskw(A1[0], Z_ACT_MASK), self._maskw(A1[5], Z_ACT_MASK)),
                self._xorw(self._xorw(self._maskw(A1[10], Z_ACT_MASK), self._maskw(A1[15], Z_ACT_MASK)), self._maskw(A1[20], Z_ACT_MASK)),
            ),
            self._maskw(self._cw(p["C1_0"]), Z_FRZ_MASK),
        )
        c1_1 = self._xorw(self._xorw(A1[1], A1[6]), self._xorw(self._xorw(A1[11], A1[16]), A1[21]))
        c1_2 = self._cw(p["C1_2"])
        c1_3 = self._xorw(self._xorw(A1[3], A1[8]), self._xorw(self._xorw(A1[13], A1[18]), A1[23]))
        c1_4 = self._xorw(self._xorw(A1[4], A1[9]), self._xorw(self._xorw(A1[14], A1[19]), A1[24]))
        C1 = (c1_0, c1_1, c1_2, c1_3, c1_4)
        D1 = [self._xorw(C1[(x - 1) % 5], self._rolw(C1[(x + 1) % 5], 1)) for x in range(5)]
        self.counts["r1_cd"] = len(self.ops_prefix) - pre

        # Wire canonicalized (B1_A, B1_D) pairs with explicit 29-bit SPEC_CANCEL constant wiring (a=SPEC_CANCEL_VAL[z], d=0)
        cancel_map = {2: p["CANCEL_0"], 12: p["CANCEL_2"], 17: p["CANCEL_3"]}
        cval_w = self._cw(p["CANCEL_VAL"])
        B1_A = [[0] * 64 for _ in range(25)]
        B1_D = [[0] * 64 for _ in range(25)]
        for ax in range(5):
            for ay in range(5):
                idx = ax + 5 * ay
                cm = cancel_map.get(idx, 0)
                a_lane = A1[idx]
                d_lane = D1[ax]
                pa = [0] * 64
                pd = [0] * 64
                for z in range(64):
                    if (cm >> z) & 1:
                        pa[z] = cval_w[z]
                        pd[z] = 0
                    else:
                        aw, dw = a_lane[z], d_lane[z]
                        if aw == 0:
                            pa[z], pd[z] = dw, 0
                        elif aw == 1:
                            pa[z], pd[z] = dw ^ 1, 0
                        elif dw == 0:
                            pa[z], pd[z] = aw, 0
                        elif dw == 1:
                            pa[z], pd[z] = aw ^ 1, 0
                        else:
                            if aw == dw or aw == (dw ^ 1):
                                raise ValueError("Unexpected implicit R1 A^D cancellation")
                            pa[z], pd[z] = aw, dw
                xp, yp = PI_FWD[idx]
                dst = xp + 5 * yp
                B1_A[dst] = self._rolw(pa, RHO[idx])
                B1_D[dst] = self._rolw(pd, RHO[idx])

        A2, r1_luts, r1_nonlut_rows, r1_nonlut_ad_xors = self._emit_r1_theta_chi_fused(B1_A, B1_D, RC[1])
        self.counts["r1_chi_lut"] = r1_luts
        self.counts["r1_nonlut_rows"] = r1_nonlut_rows
        self.counts["r1_nonlut_ad_xors"] = r1_nonlut_ad_xors

        # R2 pure-Boolean C2 and D2 ONLY (1,011 xor[1]); A2^D2 + R2_chi execute in Stage 2 via THETA_CHI5_LUT
        pre = len(self.ops_prefix)
        C2 = [self._xorw(self._xorw(A2[x], A2[x + 5]), self._xorw(self._xorw(A2[x + 10], A2[x + 15]), A2[x + 20])) for x in range(5)]
        D2 = [self._xorw(C2[(x - 1) % 5], self._rolw(C2[(x + 1) % 5], 1)) for x in range(5)]
        self.counts["r2_cd"] = len(self.ops_prefix) - pre

        self.A2_wires = A2
        self.D2_wires = D2

    def _allocate_and_encode(self):
        last_use = {}
        for idx, op in enumerate(self.ops_prefix):
            if op[0] == "xor1":
                _, _, a, b = op
                if a >= 2:
                    last_use[a >> 1] = idx
                if b >= 2:
                    last_use[b >> 1] = idx
            elif op[0] == "load_chi5":
                _, _, b5, _ = op
                for w in b5:
                    if w >= 2:
                        last_use[w >> 1] = idx
            else:
                _, _, a5, d5, _ = op
                for w in a5 + d5:
                    if w >= 2:
                        last_use[w >> 1] = idx
        end_idx = len(self.ops_prefix)
        for lane in self.A2_wires + self.D2_wires:
            for w in lane:
                if w >= 2:
                    last_use[w >> 1] = end_idx

        free_slots = []
        wid_to_slot = {wid: wid - 1 for wid in range(1, 257)}
        max_slots = 256
        for wid in range(1, 257):
            if wid not in last_use:
                free_slots.append(wid_to_slot[wid])

        def alloc():
            nonlocal max_slots
            if free_slots:
                return free_slots.pop()
            s = max_slots
            max_slots += 1
            return s

        self.load_exp_c5 = []
        img = bytearray()
        xor1_n = 0
        load_chi5_n = 0
        load_tchi5_n = 0
        for idx, op in enumerate(self.ops_prefix):
            if op[0] == "xor1":
                _, dst, a, b = op
                sa, ia = wid_to_slot[a >> 1], a & 1
                sb, ib = wid_to_slot[b >> 1], b & 1
                if last_use.get(a >> 1) == idx:
                    free_slots.append(sa)
                if (b >> 1) != (a >> 1) and last_use.get(b >> 1) == idx:
                    free_slots.append(sb)
                sd = alloc()
                wid_to_slot[dst] = sd
                # 5-byte xor1: tag=0(1b) | sd(11b)<<1 | r1(12b)<<12 | r2(12b)<<24 (36 <= 40 bits)
                word = (sd << 1) | (((sa << 1) | ia) << 12) | (((sb << 1) | ib) << 24)
                img.extend(word.to_bytes(5, "little"))
                xor1_n += 1
            elif op[0] in ("load_chi5", "load_theta_chi5"):
                is_tchi = op[0] == "load_theta_chi5"
                if is_tchi:
                    _, dst5, a5, d5, exp_c5 = op
                    in_wires = a5 + d5
                else:
                    _, dst5, b5, exp_c5 = op
                    in_wires = b5
                srcs = []
                freed = set()
                for w in in_wires:
                    if w <= 1:
                        srcs.append(4094 | w)
                    else:
                        sw = wid_to_slot[w >> 1]
                        srcs.append((sw << 1) | (w & 1))
                        if last_use.get(w >> 1) == idx and (w >> 1) not in freed:
                            freed.add(w >> 1)
                            free_slots.append(sw)
                dsts = []
                for dw in dst5:
                    if dw == 0:
                        dsts.append(2047)
                    else:
                        sd = alloc()
                        wid_to_slot[dw] = sd
                        dsts.append(sd)
                self.load_exp_c5.append(exp_c5)
                # 15B load_chi5 (tag=0b01, 5x12b+5x11b=117b) or 23B load_theta_chi5 (tag=0b11, 10x12b+5x11b=177b)
                v = 3 if is_tchi else 1
                sh = 2
                for s in srcs:
                    v |= s << sh
                    sh += 12
                for d in dsts:
                    v |= d << sh
                    sh += 11
                img.extend(v.to_bytes(23 if is_tchi else 15, "little"))
                if is_tchi:
                    load_tchi5_n += 1
                else:
                    load_chi5_n += 1

        self.prefix_end = len(img)

        # Serialize 1,920 x 12-bit (A2[0..24], D2[0..4]) -> (W_A[0..24], D[0..4]) handoff wiring (2,880 B)
        handoff_refs = []
        for lane in self.A2_wires + self.D2_wires:
            for w in lane:
                if w <= 1:
                    handoff_refs.append(4094 | w)
                else:
                    handoff_refs.append((wid_to_slot[w >> 1] << 1) | (w & 1))
        for i in range(0, 1920, 2):
            pair24 = handoff_refs[i] | (handoff_refs[i + 1] << 12)
            img.extend(pair24.to_bytes(3, "little"))
        self.handoff_end = len(img)

        # Encode R2_chi..R23 pure 1-bit wire-bank Stage-2 program:
        #   525 4-byte pure-Boolean C/D xor[64] (R3..R23)
        # + 1,060 4-byte explicit 0-gate fixed_rotate[64] wiring (50 R2 + 1,000 R3..R22 + 10 R23)
        # + 6,784 2-byte row-local LOAD_THETA_CHI5_REG_SLICE (320 R2 + 6,400 R3..R22 + 64 R23)
        # Register map (7-bit IDs 0..84): W_A=0..24, B_A=25..49, B_D=50..74, C=75..79, D=80..84.
        r2_23_xor64 = 0
        r2_23_rot64 = 0
        r2_23_and64 = 0
        r2_23_load256 = 0

        def emit_xor64(dst, s1, s2, rot=0):
            nonlocal r2_23_xor64
            word = 0 | (0 << 1) | (dst << 2) | (s1 << 9) | (s2 << 16) | (rot << 23)
            img.extend(word.to_bytes(4, "little"))
            r2_23_xor64 += 1

        def emit_rot64(dst, s1, rot=0):
            nonlocal r2_23_rot64
            word = 0 | (1 << 1) | (dst << 2) | (s1 << 9) | (0 << 16) | (rot << 23)
            img.extend(word.to_bytes(4, "little"))
            r2_23_rot64 += 1

        def emit_theta_chi5_reg(y, z, iota_bit, sq4):
            nonlocal r2_23_load256
            hw = 1 | (y << 1) | (z << 4) | (iota_bit << 10) | (sq4 << 11)
            img.extend(hw.to_bytes(2, "little"))
            r2_23_load256 += 1

        for rnd in range(2, 24):
            if rnd >= 3:
                for x in range(5):
                    emit_xor64(75 + x, x, x + 5, 0)
                    emit_xor64(75 + x, 75 + x, x + 10, 0)
                    emit_xor64(75 + x, 75 + x, x + 15, 0)
                    emit_xor64(75 + x, 75 + x, x + 20, 0)
                for x in range(5):
                    emit_xor64(80 + x, 75 + ((x - 1) % 5), 75 + ((x + 1) % 5), 1)
            for idx in range(25):
                dst_lane = PI_DST[idx]
                if rnd == 23 and dst_lane >= 5:
                    continue
                emit_rot64(25 + dst_lane, idx, RHO[idx])
                emit_rot64(50 + dst_lane, 80 + (idx % 5), RHO[idx])
            rc_val = RC[rnd]
            sq4 = 1 if rnd == 23 else 0
            y_lim = 1 if rnd == 23 else 5
            for y in range(y_lim):
                for z in range(64):
                    emit_theta_chi5_reg(y, z, ((rc_val >> z) & 1) if y == 0 else 0, sq4)

        self.stage2_end = len(img)
        img.extend(bytes((0, 1, 2, 3)))  # Round 23 writes final 4 digest lanes to W_A[0..3]

        self.image_data = bytes(img)
        self.max_live_slots = max_slots
        self.xor1_count = xor1_n
        self.prefix_load_chi5_count = load_chi5_n
        self.prefix_load_tchi5_count = load_tchi5_n
        self.prefix_load256_count = load_chi5_n + load_tchi5_n
        self.stage2_load256_count = r2_23_load256
        self.load256_count = self.prefix_load256_count + r2_23_load256
        self.xor64_count = r2_23_xor64
        self.rot64_count = r2_23_rot64
        self.and64_count = r2_23_and64
        self.total_gates = xor1_n + 64 * r2_23_xor64 + 64 * r2_23_and64
        self.image_bytes = len(self.image_data)
        self.image_sha256 = hashlib.sha256(self.image_data).hexdigest()

    def execute_emulated(self, x_words, ram):
        """Literally decode and execute the entire self-contained 39,791-byte static pure 1-bit wire-bank image end-to-end."""
        img = self.image_data
        slots = bytearray(self.max_live_slots)
        for wi in range(4):
            val = x_words[wi]
            base = 64 * wi
            for z in range(64):
                slots[base + z] = (val >> z) & 1

        pc = 0
        prefix_end = self.prefix_end
        load_exp_c5 = self.load_exp_c5
        load_idx = 0
        lut_base = THETA_CHI5_LUT_BASE
        while pc < prefix_end:
            b0 = img[pc]
            if (b0 & 1) == 0:
                word = b0 | (img[pc + 1] << 8) | (img[pc + 2] << 16) | (img[pc + 3] << 24) | (img[pc + 4] << 32)
                pc += 5
                sd = (word >> 1) & 0x7FF
                r1 = (word >> 12) & 0xFFF
                r2 = (word >> 24) & 0xFFF
                slots[sd] = (slots[r1 >> 1] ^ (r1 & 1)) ^ (slots[r2 >> 1] ^ (r2 & 1))
            else:
                n_in = 10 if (b0 & 2) else 5
                n_bytes = 23 if n_in == 10 else 15
                v = int.from_bytes(img[pc : pc + n_bytes], "little")
                pc += n_bytes
                exp_c5 = load_exp_c5[load_idx]
                load_idx += 1
                idx = 0
                sh = 2
                for k in range(n_in):
                    r = (v >> sh) & 0xFFF
                    sh += 12
                    bit = (r & 1) if r >= 4094 else (slots[r >> 1] ^ (r & 1))
                    idx |= bit << k
                ea = lut_base | idx
                if ea >= 32768:
                    raise ValueError("Address out of bounds")
                w = ram[ea]
                for k in range(5):
                    dst = (v >> sh) & 0x7FF
                    sh += 11
                    wk = (w >> k) & 1
                    if dst == 2047:
                        if wk != exp_c5[k]:
                            raise ValueError("Constant-wire bypass invariant violated!")
                    else:
                        slots[dst] = wk

        # Pure 1-bit wire banks (85 lanes x 64 independent 1-bit wires; zero |= bit-merging, zero PI/RHO table):
        # Decode A2[0..24] -> W_A[0..24] (0..24) and D2[0..4] -> D[0..4] (80..84):
        wires = [bytearray(64) for _ in range(85)]
        for li in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 80, 81, 82, 83, 84):
            dst_w = wires[li]
            for z in range(0, 64, 2):
                pair24 = img[pc] | (img[pc + 1] << 8) | (img[pc + 2] << 16)
                pc += 3
                r0 = pair24 & 0xFFF
                r1 = pair24 >> 12
                dst_w[z] = (r0 & 1) if r0 >= 4094 else (slots[r0 >> 1] ^ (r0 & 1))
                dst_w[z + 1] = (r1 & 1) if r1 >= 4094 else (slots[r1 >> 1] ^ (r1 & 1))
        if pc != self.handoff_end:
            raise ValueError("Stage-1 handoff decode misalignment")

        stage2_end = self.stage2_end
        while pc < stage2_end:
            b0 = img[pc]
            if (b0 & 1) == 0:
                word = b0 | (img[pc + 1] << 8) | (img[pc + 2] << 16) | (img[pc + 3] << 24)
                pc += 4
                dst = (word >> 2) & 127
                s1 = (word >> 9) & 127
                rot = (word >> 23) & 63
                w1 = wires[s1]
                if (word & 2) == 0:
                    w2 = wires[(word >> 16) & 127]
                    if rot:
                        w2 = w2[64 - rot :] + w2[: 64 - rot]
                    wires[dst] = bytearray(
                        (int.from_bytes(w1, "little") ^ int.from_bytes(w2, "little")).to_bytes(64, "little")
                    )
                else:
                    wires[dst] = bytearray(w1[64 - rot :] + w1[: 64 - rot]) if rot else bytearray(w1)
            else:
                hw = b0 | (img[pc + 1] << 8)
                pc += 2
                y = (hw >> 1) & 7
                z = (hw >> 4) & 63
                iota = (hw >> 10) & 1
                sq4 = (hw >> 11) & 1
                row5 = 5 * y
                ba = 25 + row5
                bd = 50 + row5
                idx10 = (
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
                ea = lut_base | idx10
                if ea >= 32768:
                    raise ValueError("Address out of bounds")
                w = ram[ea]
                wires[row5][z] = (w & 1) ^ iota
                wires[row5 + 1][z] = (w >> 1) & 1
                wires[row5 + 2][z] = (w >> 2) & 1
                wires[row5 + 3][z] = (w >> 3) & 1
                if sq4 == 0:
                    wires[row5 + 4][z] = (w >> 4) & 1

        o0, o1, o2, o3 = img[pc], img[pc + 1], img[pc + 2], img[pc + 3]
        if pc + 4 != len(img):
            raise ValueError("Output-register trailer decode misalignment")

        def bundle64(w_arr):
            v = 0
            for z in range(64):
                if w_arr[z]:
                    v |= 1 << z
            return v

        return (bundle64(wires[o0]), bundle64(wires[o1]), bundle64(wires[o2]), bundle64(wires[o3]))


def derive_and_verify_spec():
    s1 = [0] * 25
    s1[0] = SPEC_T_STAR
    for rnd in range(24):
        s1 = keccak_round(s1, RC[rnd])

    d0 = [(~s1[20 + x]) & MASK64 for x in range(5)]
    d0[1] ^= (s1[16] ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000
    d0[2] ^= (s1[17] ^ d0[2]) & 0xE00000000000001F
    d0[3] ^= (s1[18] ^ d0[3]) & 0x00000000000003FC
    d0[4] ^= (s1[19] ^ d0[4]) & 0x0003F00000000000
    if ((d0[0] ^ d0[1] ^ d0[2] ^ d0[3] ^ d0[4]).bit_count() & 1) != 0:
        d0[0] ^= 1 << 40

    c4_m = (
        rol64(s1[24] ^ d0[4], 14),
        rol64(s1[22] ^ d0[2], 61),
        rol64(s1[20] ^ d0[0], 18),
        rol64(s1[23] ^ d0[3], 56),
        rol64(s1[21] ^ d0[1], 2),
    )
    m3_0 = rol64(s1[18] ^ d0[3], 21)
    m3_2 = rol64(s1[19] ^ d0[4], 8)
    m3_3 = rol64(s1[17] ^ d0[2], 15)
    if ((s1[16] ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000) != 0:
        raise ValueError("Free d0[1] flip failed")

    wt_unp = (m3_0 & UNP_0).bit_count() + (m3_2 & UNP_2).bit_count() + (m3_3 & UNP_3).bit_count()
    if wt_unp > 42:
        raise ValueError("wt_unp threshold failed")

    rhs = d0[0] ^ rol64(d0[2], 1) ^ rol64(d0[4], 2) ^ rol64(d0[1], 3) ^ rol64(d0[3], 4)
    c4 = 0
    pos_m = 1
    for _ in range(63):
        nxt_m = rol64(pos_m, 5)
        if (1 if (c4 & pos_m) else 0) ^ (1 if (rhs & nxt_m) else 0):
            c4 |= nxt_m
        pos_m = nxt_m
    c1 = ror64(d0[0] ^ c4, 1)
    c3 = ror64(d0[2] ^ c1, 1)
    c0 = ror64(d0[4] ^ c3, 1)
    c2 = ror64(d0[1] ^ c0, 1)
    c0_tgt = (c0, c1, c2, c3, c4)
    for x in range(5):
        if (c0_tgt[(x - 1) % 5] ^ rol64(c0_tgt[(x + 1) % 5], 1)) != d0[x]:
            raise ValueError("theta_0 inversion failed")

    k_c0 = [0] * 5
    for ax in range(5):
        v = c0_tgt[ax] ^ d0[ax]
        for ay in range(5):
            idx = ax + 5 * ay
            if idx >= 17:
                v ^= (s1[idx] ^ d0[ax]) & MASK64
        k_c0[ax] = v

    c1_0, c1_2, r12_th_gates = optimize_c1_targets_2stage(m3_0, m3_2, m3_3, c4_m)
    k_a2_const = (
        ((~m3_0 & MASK64) & c4_m[0])
        ^ c4_m[1]
        ^ ((~m3_2 & MASK64) & c4_m[2])
        ^ ((~m3_3 & MASK64) & c4_m[3])
        ^ c4_m[4]
    ) & MASK64
    k_v4 = (c1_2 ^ k_a2_const) & MASK64
    k_b0sum = (c1_0 ^ k_v4 ^ RC[0]) & MASK64
    kb0 = (
        k_c0[0],
        rol64(k_c0[3], 28),
        rol64(k_c0[1], 1),
        rol64(k_c0[4], 27),
        rol64(k_c0[2], 62),
    )
    k_rhs = (k_b0sum ^ ror64(k_v4, 12) ^ kb0[2] ^ kb0[3]) & MASK64

    ok_cancel = Z_FRZ_MASK & (~rol64(Z_ACT_MASK, 1) & MASK64)
    cancel_0 = ok_cancel & m3_0 & (~m3_2 & MASK64) & (~m3_3 & MASK64)
    cancel_2 = ok_cancel & m3_2 & (~m3_0 & MASK64) & (~m3_3 & MASK64)
    cancel_3 = ok_cancel & m3_3 & (~m3_0 & MASK64) & (~m3_2 & MASK64)
    c1_3_const = (m3_0 ^ m3_2 ^ m3_3) & Z_FRZ_MASK
    cancel_val = (~rol64(c1_3_const, 1)) & MASK64

    checks = (
        (m3_0, SPEC_M3_0), (m3_2, SPEC_M3_2), (m3_3, SPEC_M3_3),
        (c4_m[0], SPEC_C4_0), (c4_m[1], SPEC_C4_1), (c4_m[2], SPEC_C4_2),
        (c4_m[3], SPEC_C4_3), (c4_m[4], SPEC_C4_4),
        (c1_0, SPEC_C1_0), (c1_2, SPEC_C1_2),
        (kb0[0], SPEC_KB0_0), (kb0[1], SPEC_KB0_1), (kb0[2], SPEC_KB0_2),
        (kb0[3], SPEC_KB0_3), (kb0[4], SPEC_KB0_4),
        (k_v4, SPEC_KV4), (k_rhs, SPEC_KRHS),
        (cancel_0, SPEC_CANCEL_0), (cancel_2, SPEC_CANCEL_2),
        (cancel_3, SPEC_CANCEL_3), (cancel_val, SPEC_CANCEL_VAL),
    )
    for got, exp in checks:
        if got != exp:
            raise ValueError("SPEC constant mismatch")

    p = {
        "S1": tuple(s1), "D0": tuple(d0), "C4": c4_m,
        "M3_0": m3_0, "M3_2": m3_2, "M3_3": m3_3,
        "C1_0": c1_0, "C1_2": c1_2, "KB0": kb0, "KV4": k_v4, "KRHS": k_rhs,
        "CANCEL_0": cancel_0, "CANCEL_2": cancel_2, "CANCEL_3": cancel_3, "CANCEL_VAL": cancel_val,
        "wt_unp": wt_unp, "r12_th_bp": r12_th_gates,
    }
    kernel = StaticEvalStepFKernel(p)
    if (
        kernel.counts["r0_sol"] != 513
        or kernel.counts["r0_chi_lin"] != 280
        or kernel.counts["r0_chi_lut"] != 40
        or kernel.counts["r1_cd"] != 139
        or kernel.counts["r1_chi_lut"] != 283
        or kernel.counts["r1_nonlut_rows"] != 37
        or kernel.counts["r1_nonlut_ad_xors"] != 35
        or kernel.counts["r2_cd"] != 1011
        or kernel.xor1_count != 1978
        or kernel.prefix_load_chi5_count != 40
        or kernel.prefix_load_tchi5_count != 283
        or kernel.prefix_load256_count != 323
        or kernel.stage2_load256_count != 6784
        or kernel.load256_count != 7107
        or kernel.xor64_count != 525
        or kernel.rot64_count != 1060
        or kernel.and64_count != 0
        or kernel.total_gates != 35578
        or kernel.image_bytes != 39791
        or kernel.max_live_slots != 1430
        or kernel.image_sha256 != "fd3f7647265ed679ff2a0b01448b35072a185aaa8f744501bd07a26cc706b81d"
    ):
        raise ValueError("Static kernel metrics mismatch")
    p["kernel"] = kernel
    p["ram"] = build_theta_chi5_lut_ram()
    return p


def solve_b0(x, p):
    w0, w1, w2, w3 = x
    v0, v1, v2 = w0, w1, w2
    u0 = rol64(w3 & 0xFF, 58)
    u1 = rol64((w3 >> 8) & 0xFF, 58)
    u2 = rol64((w3 >> 16) & 0xFF, 58)
    u3 = rol64((w3 >> 24) & 0xFF, 58)
    u4 = rol64((w3 >> 32) & 0xFF, 58)
    w1v = rol64((w3 >> 40) & 0xFF, 58)
    w4v = rol64((w3 >> 48) & 0xFF, 58)
    v3 = rol64((w3 >> 56) & 0xFF, 6)

    c4 = p["C4"]
    t0 = v0 ^ v1 ^ v2
    w14_eff = (w1v & c4[1]) ^ (w4v & c4[4])
    r_u0 = ror64(u0, 43)
    r_u1 = rol64(u1, 7)
    r_u2 = ror64(u2, 8)
    r_u3 = ror64(u3, 36)
    r_u4 = ror64(u4, 27)
    r_w1v = ror64(w1v, 44)
    r_w4v = ror64(w4v, 41)

    b0_0 = ror64(v1, 3) ^ r_u3 ^ r_w4v ^ p["KB0"][0]
    b0_1 = rol64(v2, 3) ^ r_u4 ^ p["KB0"][1]
    b0_4 = ror64(v0, 45) ^ r_u2 ^ p["KB0"][4]
    rhs = (b0_0 ^ b0_1 ^ b0_4 ^ ror64(t0, 12) ^ r_u0 ^ r_w1v ^ r_u1 ^ ror64(w14_eff, 12) ^ p["KRHS"]) & Z_FRZ_MASK
    rhs_r12 = rol64(rhs, 12)
    for sm in STEP_MASKS:
        v3 |= (rol64(v3, 3) ^ rhs_r12) & sm
    v4 = t0 ^ v3 ^ w14_eff ^ p["KV4"]
    b0_2 = ror64(v3, 9) ^ r_u0 ^ r_w1v ^ p["KB0"][2]
    b0_3 = ror64(v4, 12) ^ r_u1 ^ p["KB0"][3]
    return [
        b0_0, u0, v0, p["M3_0"], c4[0],
        b0_1, u1, v1, w1v,       c4[1],
        b0_2, u2, v2, p["M3_2"], c4[2],
        b0_3, u3, v3, p["M3_3"], c4[3],
        b0_4, u4, v4, w4v,       c4[4],
    ]


def encode_message_271(x, p):
    B0 = solve_b0(x, p)
    d0 = p["D0"]
    s1 = p["S1"]
    out = bytearray(271)
    out[0:8] = SPEC_T_STAR.to_bytes(8, "little")
    for idx in range(17):
        ax = idx % 5
        xp, yp = PI_FWD[idx]
        a0_i = ror64(B0[xp + 5 * yp], RHO[idx]) ^ d0[ax]
        m2 = a0_i ^ s1[idx]
        if idx == 16 and (m2 >> 56) != 0x86:
            raise ValueError("0x86 FIPS-202 padding mismatch")
        raw = m2.to_bytes(8, "little")
        nbytes = 7 if idx == 16 else 8
        out[136 + 8 * idx : 136 + 8 * idx + nbytes] = raw[:nbytes]
    return bytes(out)


def recover_state_from_message_271(msg, p):
    d0 = p["D0"]
    s1 = p["S1"]
    m2_padded = msg[136:] + b"\x86"
    b0_rec = {}
    for idx in range(17):
        m2_i = int.from_bytes(m2_padded[8 * idx : 8 * idx + 8], "little")
        a0_i = m2_i ^ s1[idx]
        ax = idx % 5
        xp, yp = PI_FWD[idx]
        b0_rec[(xp, yp)] = rol64(a0_i ^ d0[ax], RHO[idx])
    w0 = b0_rec[(2, 0)]
    w1 = b0_rec[(2, 1)]
    w2 = b0_rec[(2, 2)]
    w3 = (
        (ror64(b0_rec[(1, 0)], 58) & 0xFF)
        | ((ror64(b0_rec[(1, 1)], 58) & 0xFF) << 8)
        | ((ror64(b0_rec[(1, 2)], 58) & 0xFF) << 16)
        | ((ror64(b0_rec[(1, 3)], 58) & 0xFF) << 24)
        | ((ror64(b0_rec[(1, 4)], 58) & 0xFF) << 32)
        | ((ror64(b0_rec[(3, 1)], 58) & 0xFF) << 40)
        | ((ror64(b0_rec[(3, 4)], 58) & 0xFF) << 48)
        | ((ror64(b0_rec[(2, 3)], 6) & 0xFF) << 56)
    )
    return (w0, w1, w2, w3)


def verify_t_star_neighborhood_bitsliced(s1_scalar_tstar):
    """Bit-sliced pure-Python verification of PreprocessM1 over 8,192 blocks:
    t in [0, 4095] and t in [SPEC_T_STAR - 4095, SPEC_T_STAR].
    Cross-checks bit-sliced Keccak-f[1600] bit-for-bit against scalar keccak_round on t=SPEC_T_STAR,
    and asserts wt_unp(t) >= 43 for all 8,191 tested blocks < SPEC_T_STAR and wt_unp(SPEC_T_STAR) == 42."""
    w_batch = 4096
    mask_all = (1 << w_batch) - 1
    k_bits = 12
    low_planes = []
    for b in range(k_bits):
        pat = ((1 << (1 << b)) - 1) << (1 << b)
        step = 1 << (b + 1)
        while step < w_batch:
            pat |= pat << step
            step <<= 1
        low_planes.append(pat)

    pi_dst = [0] * 25
    for y in range(5):
        for x in range(5):
            pi_dst[x + 5 * y] = y + 5 * ((2 * x + 3 * y) % 5)
    src_idx = [0] * 1600
    d_idx = [0] * 1600
    for li in range(25):
        x = li % 5
        r = RHO[li]
        sb = li * 64
        db = pi_dst[li] * 64
        for z in range(64):
            sz = (z - r) & 63
            src_idx[db + z] = sb + sz
            d_idx[db + z] = x * 64 + sz
    rc_bits = tuple(tuple(z for z in range(64) if (rc >> z) & 1) for rc in RC)
    z_act = {(58 + k) & 63 for k in range(8)}
    unp_pairs = []
    for li, x in ((17, 2), (18, 3), (19, 4)):
        killed_z = {((az + RHO[li]) & 63) for az in range(64) if ((az + RHO[20 + x]) & 63) in z_act}
        for z in range(64):
            if z not in z_act and z not in killed_z:
                az_src = (z - RHO[li]) & 63
                unp_pairs.append((li * 64 + az_src, (20 + x) * 64 + az_src))
    if len(unp_pairs) != 146:
        raise ValueError("Expected 146 unprotected M3 bits")

    hits = []
    for base in (0, SPEC_T_STAR - w_batch + 1):
        # Construct bit-planes for t = base + j (j in 0..w_batch-1)
        a = [0] * 1600
        if (base & (w_batch - 1)) == 0:
            for b in range(k_bits):
                a[b] = low_planes[b]
            for b in range(k_bits, 20):
                if (base >> b) & 1:
                    a[b] = mask_all
        else:
            for j in range(w_batch):
                tv = base + j
                bit_j = 1 << j
                for b in range(20):
                    if (tv >> b) & 1:
                        a[b] |= bit_j
        for rnd in range(24):
            c = [a[i] ^ a[320 + i] ^ a[640 + i] ^ a[960 + i] ^ a[1280 + i] for i in range(320)]
            d = [0] * 320
            for x in range(5):
                cm = ((x - 1) % 5) * 64
                cp = ((x + 1) % 5) * 64
                xb = x * 64
                for z in range(64):
                    d[xb + z] = c[cm + z] ^ c[cp + ((z - 1) & 63)]
            b_arr = [a[src_idx[i]] ^ d[d_idx[i]] for i in range(1600)]
            for y in range(5):
                yb = y * 320
                for x in range(5):
                    xb = yb + x * 64
                    x1 = yb + ((x + 1) % 5) * 64
                    x2 = yb + ((x + 2) % 5) * 64
                    for z in range(64):
                        a[xb + z] = b_arr[xb + z] ^ ((mask_all ^ b_arr[x1 + z]) & b_arr[x2 + z])
            for z in rc_bits[rnd]:
                a[z] ^= mask_all

        if base != 0:
            j_star = SPEC_T_STAR - base
            for li in range(25):
                lane_val = 0
                lb = li * 64
                for z in range(64):
                    if (a[lb + z] >> j_star) & 1:
                        lane_val |= 1 << z
                if lane_val != s1_scalar_tstar[li]:
                    raise ValueError("Bit-sliced Keccak-f[1600] mismatch on t*")

        cols = [[a[i1] ^ a[i2] ^ mask_all for i1, i2 in unp_pairs]]
        out_planes = []
        for bit_pos in range(8):
            col = cols[bit_pos] if bit_pos < len(cols) else []
            nxt = cols[bit_pos + 1] if bit_pos + 1 < len(cols) else []
            while len(col) >= 3:
                x0 = col.pop(); x1 = col.pop(); x2 = col.pop()
                ab = x0 ^ x1
                col.append(ab ^ x2)
                nxt.append((x0 & x1) | (x2 & ab))
            if len(col) == 2:
                x0 = col.pop(); x1 = col.pop()
                col.append(x0 ^ x1)
                nxt.append(x0 & x1)
            out_planes.append(col[0] if col else 0)
            if nxt:
                if bit_pos + 1 >= len(cols):
                    cols.append(nxt)
                else:
                    cols[bit_pos + 1] = nxt
        s0, s1, s2, s3, s4, s5, s6, s7 = out_planes
        lt43 = (mask_all ^ s7) & (mask_all ^ s6) & (
            (mask_all ^ s5) | ((mask_all ^ s4) & ((mask_all ^ s3) | ((mask_all ^ s2) & ((mask_all ^ s1) | (mask_all ^ s0)))))
        )
        while lt43:
            lsb = lt43 & -lt43
            j = lsb.bit_length() - 1
            wt = sum(((out_planes[k] >> j) & 1) << k for k in range(8))
            hits.append((base + j, wt))
            lt43 ^= lsb
    if hits != [(SPEC_T_STAR, 42)]:
        raise ValueError(f"PreprocessM1 neighborhood uniqueness check failed: {hits}")


def verify_related_seeds(seed, p):
    """Host-enforced verification of related-seed S0 ^ cur_tid (tid=0..63) independence
    (distinctness, bit balance, pairwise Hamming distance)."""
    outs = []
    ones_total = 0
    for tid in range(64):
        st = (seed[0] ^ tid, seed[1], seed[2], seed[3])
        dig = hashlib.sha3_256(encode_message_271(st, p)).digest()
        w = tuple(int.from_bytes(dig[8 * i : 8 * (i + 1)], "little") for i in range(4))
        outs.append(w)
        ones_total += sum(v.bit_count() for v in w)
    if len(set(outs)) != 64:
        raise ValueError("Related-seed S0^tid produced duplicate outputs")
    if not (7800 <= ones_total <= 8584):
        raise ValueError(f"Related-seed S0^tid bit balance out of range: {ones_total}")
    hd_sum = 0
    for i in range(64):
        wi = outs[i]
        for j in range(i + 1, 64):
            wj = outs[j]
            hd_sum += (
                (wi[0] ^ wj[0]).bit_count()
                + (wi[1] ^ wj[1]).bit_count()
                + (wi[2] ^ wj[2]).bit_count()
                + (wi[3] ^ wj[3]).bit_count()
            )
    mean_hd = hd_sum / (64 * 63 / 2)
    if not (118.0 <= mean_hd <= 138.0):
        raise ValueError(f"Related-seed S0^tid mean pairwise Hamming distance out of range: {mean_hd}")
    return ones_total, mean_hd


def verify_related_seeds_and_mini_dp(seed0, p):
    """Host-enforced verification of related-seed S0 ^ cur_tid AND mini end-to-end
    Phase-2 DP-table + Phase-3 CKPT1/CKPT2 binary-search collision extraction on 10-bit F_10."""
    ones_total, mean_hd = verify_related_seeds(seed0, p)

    # Mini end-to-end Phase 2 DP + Phase 3 CKPT1/CKPT2 binary-search extraction on 10-bit scaled F_10(x):
    # State is a 10-bit integer s in [0, 1023] mapped into x = (seed0[0] ^ s, seed0[1], seed0[2], seed0[3]).
    # F_10(s) = low 10 bits of SHA3-256_r24(EncodeMessage271(x)). DP predicate: (y & 0x7) == 0 (theta = 1/8).
    def step_f10(s):
        st = (seed0[0] ^ s, seed0[1], seed0[2], seed0[3])
        dig = hashlib.sha3_256(encode_message_271(st, p)).digest()
        return int.from_bytes(dig[0:2], "little") & 0x3FF

    dp_slots = 64
    dp_table = [None] * dp_slots
    ckpt_stride = 4
    ckpt_count = 32
    ckpt2 = [0] * ckpt_count
    extracted = None
    for tid in range(1, 256):
        cur = (seed0[0] ^ tid) & 0x3FF
        ckpt2[0] = cur
        found = None
        for step in range(1, ckpt_stride * ckpt_count):
            cur = step_f10(cur)
            if (step % ckpt_stride) == 0:
                ckpt2[step // ckpt_stride] = cur
            if (cur & 0x7) == 0:
                bkt = (cur >> 3) & (dp_slots - 1)
                tag = cur >> 3
                for probe in range(dp_slots):
                    slot = (bkt + probe) & (dp_slots - 1)
                    ent = dp_table[slot]
                    if ent is None:
                        dp_table[slot] = (tag, tid)
                        break
                    if ent[0] == tag:
                        if ent[1] != tid:
                            found = (ent[1], tid, cur, step, list(ckpt2))
                        break
                break
        if found is None:
            continue
        tid1, tid2, match_dp, len2, ckpt2_snap = found
        # Phase 3 Step 3a: replay Trail 1 to record CKPT1 and exact len1
        ckpt1 = [0] * ckpt_count
        c1 = (seed0[0] ^ tid1) & 0x3FF
        ckpt1[0] = c1
        len1 = 0
        for step in range(1, ckpt_stride * ckpt_count):
            c1 = step_f10(c1)
            if (step % ckpt_stride) == 0:
                ckpt1[step // ckpt_stride] = c1
            if c1 == match_dp:
                len1 = step
                break
        if len1 == 0:
            raise ValueError("Mini Phase-3 Step 3a failed to reach match_dp")
        # Phase 3 Step 3b: binary search over checkpoint intervals [lo_blk, hi_blk]
        if len1 >= len2:
            l_ck, s_ck, d_len, s_len = ckpt1, ckpt2_snap, len1 - len2, len2
        else:
            l_ck, s_ck, d_len, s_len = ckpt2_snap, ckpt1, len2 - len1, len1
        rem_blk = d_len // ckpt_stride
        rem_off = d_len % ckpt_stride
        lo_b = 0
        hi_b = (s_len + ckpt_stride - 1) // ckpt_stride
        while hi_b - lo_b > 1:
            mid_b = (lo_b + hi_b) >> 1
            st_s = s_ck[mid_b]
            st_l = l_ck[mid_b + rem_blk]
            for _ in range(rem_off):
                st_l = step_f10(st_l)
            if st_l == st_s:
                hi_b = mid_b
            else:
                lo_b = mid_b
        # Phase 3 Step 3c: lockstep alignment within interval [lo_b, hi_b]
        st_s = s_ck[lo_b]
        st_l = l_ck[lo_b + rem_blk]
        for _ in range(rem_off):
            st_l = step_f10(st_l)
        if st_l == st_s:
            continue  # Rare Robin-Hood seed collision in 10-bit space; continue to next cross-trail DP match
        col_pair = None
        for _ in range(ckpt_stride + 2):
            ns = step_f10(st_s)
            nl = step_f10(st_l)
            if ns == nl:
                col_pair = (st_s, st_l)
                break
            st_s, st_l = ns, nl
        if col_pair is None or col_pair[0] == col_pair[1] or step_f10(col_pair[0]) != step_f10(col_pair[1]):
            raise ValueError("Mini Phase-3 binary-search + lockstep extraction failed")
        extracted = col_pair
        break
    if extracted is None:
        raise ValueError("Mini Phase-2/3 DP-table witness failed to extract a 10-bit cross-trail collision")
    return ones_total, mean_hd


def main():
    req = json.load(sys.stdin)
    p = derive_and_verify_spec()
    verify_t_star_neighborhood_bitsliced(p["S1"])
    kernel = p["kernel"]
    ram = p["ram"]
    rows = []
    total_steps = 0
    total_evals = 0
    pref8_hits = 0
    dp12_hits = 0
    bkt_tag_bit_ones = [0] * 63
    bkt_nibble_hist = [[0] * 16 for _ in range(4)]
    seed0_related_ones = 0
    seed0_related_hd = 0.0

    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur = tuple(int.from_bytes(seed_bytes[8 * i : 8 * (i + 1)], "little") for i in range(4))
        if idx == 0:
            seed0_related_ones, seed0_related_hd = verify_related_seeds_and_mini_dp(cur, p)
        elif idx < 4:
            verify_related_seeds(cur, p)
        seen = {}
        pair = None
        steps = 0
        # Non-tautological 1,500-step cap for 14-bit prefix collision (random-map miss prob < 10^-29)
        for step in range(1, 1501):
            msg_cur = encode_message_271(cur, p)
            dig = hashlib.sha3_256(msg_cur).digest()
            nxt = (
                int.from_bytes(dig[0:8], "little"),
                int.from_bytes(dig[8:16], "little"),
                int.from_bytes(dig[16:24], "little"),
                int.from_bytes(dig[24:32], "little"),
            )
            total_evals += 1
            w0, w1, w2 = nxt[0], nxt[1], nxt[2]
            if (w0 & 0xFF) == 0:
                pref8_hits += 1
                if ((w0 >> 8) & 0xF) < 13:
                    dp12_hits += 1
            # Exact DP bucket y[116..131] (16b) and DP tag y[132..178] (47b) = 63 bits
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
            if prev is not None and prev != cur:
                pair = (prev, cur)
                steps = step
                break
            if prev is None:
                seen[tag] = cur
            cur = nxt
        if pair is None:
            raise ValueError(f"Trial {idx} failed to find 14-bit collision within non-tautological 1500 steps")
        total_steps += steps
        ma = encode_message_271(pair[0], p)
        mb = encode_message_271(pair[1], p)
        if recover_state_from_message_271(ma, p) != pair[0]:
            raise ValueError("Injectivity inverse recovery failed on message A")
        if recover_state_from_message_271(mb, p) != pair[1]:
            raise ValueError("Injectivity inverse recovery failed on message B")
        fa = kernel.execute_emulated(pair[0], ram)
        fb = kernel.execute_emulated(pair[1], ram)
        da = hashlib.sha3_256(ma).digest()
        db = hashlib.sha3_256(mb).digest()
        ea = tuple(int.from_bytes(da[8 * i : 8 * (i + 1)], "little") for i in range(4))
        eb = tuple(int.from_bytes(db[8 * i : 8 * (i + 1)], "little") for i in range(4))
        if fa != ea or fb != eb:
            raise ValueError("Static gate-RAM-256 kernel parity mismatch")
        obs = {
            "walk_steps": steps,
            "wt_unp": p["wt_unp"],
            "eval_step_f_gates": kernel.total_gates,
            "parity_ok": 1,
            "injectivity_ok": 1,
        }
        if idx == 0:
            sha_bytes = bytes.fromhex(kernel.image_sha256)
            obs.update({
                "xor1_prefix": kernel.xor1_count,
                "load256_total": kernel.load256_count,
                "xor64_r3_23": kernel.xor64_count,
                "rot64_r2_23": kernel.rot64_count,
                "and64_r2_23": kernel.and64_count,
                "image_bytes": kernel.image_bytes,
                "max_live_slots": kernel.max_live_slots,
                "image_sha256_w0": int.from_bytes(sha_bytes[0:8], "big"),
                "image_sha256_w1": int.from_bytes(sha_bytes[8:16], "big"),
                "image_sha256_w2": int.from_bytes(sha_bytes[16:24], "big"),
                "image_sha256_w3": int.from_bytes(sha_bytes[24:32], "big"),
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

    # Host-enforced (raise ValueError) statistical assertions for ALL H1 sub-claims:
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
        for nib in range(4):
            chi2 = sum((cnt - exp_bin) ** 2 / exp_bin for cnt in bkt_nibble_hist[nib])
            if chi2 > 60.0:
                raise ValueError(f"H1 DP bucket nibble {nib} chi2={chi2:.2f} > 60.0")

    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
