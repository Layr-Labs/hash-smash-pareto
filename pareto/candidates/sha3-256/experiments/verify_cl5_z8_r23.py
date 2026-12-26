# -*- coding: utf-8 -*-
"""Deterministic verifier and 14-bit birthday witness generator for SHA3-256 r=23
using the Clustered 8-Slice 2-Round Linear Structure (CL5-Z8, win=58, t*=5453)
with Free D0 Flips and Deterministic Bitwise (C1[0], C1[2]) Optimization.
Pure Python standard library; zero wall-clock or OS randomness.
"""
import hashlib
import json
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

SPEC_T_STAR = 5453
SPEC_M3_0 = 0x84E1713100224243
SPEC_M3_2 = 0x2C0D0098040D2EC2
SPEC_M3_3 = 0x1B82E80754900421
SPEC_C4_0 = 0x27FFFFFFFFFFFFFF
SPEC_C4_1 = 0x07FFFFFFFFFFFFFC
SPEC_C4_2 = 0xFFFFFFFFFFFFFFFF
SPEC_C4_3 = 0x17FFFFFFFFFFFFFD
SPEC_C4_4 = 0x9FFFFFFFFFFFFFFF
SPEC_C1_0 = 0xFFB74CD7285FB453
SPEC_C1_2 = 0xFBDBA7EFFEFFFBB9
SPEC_KB0_0 = 0x71AB666126006A64
SPEC_KB0_1 = 0x34F9AE83ACA8F76E
SPEC_KB0_2 = 0xEA86CE0D93E6DEA1
SPEC_KB0_3 = 0x22436053279ACA9C
SPEC_KB0_4 = 0x90393F5E493306EF
SPEC_KV4 = 0x974AC1BE51BF6CE7
SPEC_KRHS = 0x6E41579BD679D77E
SPEC_CANCEL_0 = 0x0060112000224000
SPEC_CANCEL_2 = 0x000C0088000D2880
SPEC_CANCEL_3 = 0x0302880650900020
SPEC_CANCEL_VAL = 0xF922CCA35E812EBF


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


def eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0_tgt, c2_tgt):
    c1_v = [0] * 5
    c1_c = [0] * 5
    r1x = 0
    r1a = 0
    for x in range(5):
        if x == 0:
            c1_v[0] = Z_ACT_MASK
            c1_c[0] = c0_tgt & Z_FRZ_MASK
            vs = [a1_v[5 * y] & Z_ACT_MASK for y in range(5)]
            or_all = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
            r1x += sum(v.bit_count() for v in vs) - or_all.bit_count()
        elif x == 2:
            c1_v[2] = 0
            c1_c[2] = c2_tgt
        else:
            vs = [a1_v[x + 5 * y] for y in range(5)]
            or_all = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
            c1_v[x] = or_all
            cc = a1_c[x] ^ a1_c[x + 5] ^ a1_c[x + 10] ^ a1_c[x + 15] ^ a1_c[x + 20]
            c1_c[x] = cc & (~or_all & MASK64)
            r1x += sum(v.bit_count() for v in vs) - or_all.bit_count()

    d1_v = [0] * 5
    d1_c = [0] * 5
    for x in range(5):
        lv = c1_v[(x - 1) % 5]
        lc = c1_c[(x - 1) % 5]
        rv = rol64(c1_v[(x + 1) % 5], 1)
        rc = rol64(c1_c[(x + 1) % 5], 1)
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
            av = a1_v[idx]
            ac = a1_c[idx]
            dv = d1_v[ax]
            dc = d1_c[ax]
            cm = cancel_y[ay] if (ax == 2 and ay in cancel_y) else 0
            ncm = (~cm) & MASK64
            r1x += ((av & dv) & ncm).bit_count()
            sv = (av | dv) & ncm
            sc = ((ac ^ dc) & (~sv & MASK64) & ncm) | ((~c1_3_r1 & MASK64) & cm)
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
            a2_v[i0] = ov
            a2_c[i0] = oc
            r1a += na
            r1x += nx

    r2x = 0
    r2a = 0
    c2_v = [0] * 5
    c2_c = [0] * 5
    for x in range(5):
        vs = [a2_v[x + 5 * y] for y in range(5)]
        or_all = vs[0] | vs[1] | vs[2] | vs[3] | vs[4]
        c2_v[x] = or_all
        cc = a2_c[x] ^ a2_c[x + 5] ^ a2_c[x + 10] ^ a2_c[x + 15] ^ a2_c[x + 20]
        c2_c[x] = cc & (~or_all & MASK64)
        r2x += sum(v.bit_count() for v in vs) - or_all.bit_count()

    d2_v = [0] * 5
    d2_c = [0] * 5
    for x in range(5):
        lv = c2_v[(x - 1) % 5]
        lc = c2_c[(x - 1) % 5]
        rv = rol64(c2_v[(x + 1) % 5], 1)
        rc = rol64(c2_c[(x + 1) % 5], 1)
        d2_v[x] = lv | rv
        d2_c[x] = (lc ^ rc) & (~d2_v[x] & MASK64)
        r2x += (lv & rv).bit_count()

    b2_v = [0] * 25
    b2_c = [0] * 25
    for ax in range(5):
        for ay in range(5):
            idx = ax + 5 * ay
            av = a2_v[idx]
            ac = a2_c[idx]
            dv = d2_v[ax]
            dc = d2_c[ax]
            r2x += (av & dv).bit_count()
            sv = av | dv
            sc = (ac ^ dc) & (~sv & MASK64)
            xp, yp = PI_FWD[idx]
            b2_v[xp + 5 * yp] = rol64(sv, RHO[idx])
            b2_c[xp + 5 * yp] = rol64(sc, RHO[idx])

    for y in range(5):
        for x in range(5):
            i0 = x + 5 * y
            i1 = ((x + 1) % 5) + 5 * y
            i2 = ((x + 2) % 5) + 5 * y
            _, _, na, nx = chi_bp(b2_v[i0], b2_c[i0], b2_v[i1], b2_c[i1], b2_v[i2], b2_c[i2])
            r2a += na
            r2x += nx

    return r1x + r1a + r2x + r2a


def optimize_c1_targets(m3_0, m3_2, m3_3, c4_m):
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
            a1_v[x + 5 * y] = ov
            a1_c[x + 5 * y] = oc

    c0 = MASK64
    c2 = MASK64
    best_g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2)
    for _ in range(3):
        bit_m = 1
        for _z in range(64):
            if (Z_ACT_MASK & bit_m) == 0:
                g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0 ^ bit_m, c2)
                if g < best_g:
                    best_g = g
                    c0 ^= bit_m
            g = eval_r1_r2_bp(a1_v, a1_c, m3_0, m3_2, m3_3, c0, c2 ^ bit_m)
            if g < best_g:
                best_g = g
                c2 ^= bit_m
            bit_m = rol64(bit_m, 1)
    return c0, c2, best_g


def verify_exact_zero_cse_gate_count(p):
    """Symbolically evaluate the exact mask-before-XOR straight-line EvalStepF(x)
    without cross-expression CSE and verify 98,976 XOR1 + 32,610 AND1 = 131,586 gates.
    Wire encoding: 0 = const 0, 1 = const 1, 2*k = node k, 2*k+1 = NOT(node k).
    """
    state = [1, 0, 0]  # [next_id, xor_count, and_count]

    def new_word():
        base = state[0]
        state[0] += 64
        return [2 * (base + z) for z in range(64)]

    def xor2(a, b):
        if a == 0:
            return b
        if b == 0:
            return a
        if a == 1:
            return b ^ 1
        if b == 1:
            return a ^ 1
        if a == b:
            return 0
        if a == (b ^ 1):
            return 1
        state[1] += 1
        nid = state[0]
        state[0] = nid + 1
        return 2 * nid

    def and2(a, b):
        if a == 0 or b == 0:
            return 0
        if a == 1:
            return b
        if b == 1:
            return a
        if a == b:
            return a
        if a == (b ^ 1):
            return 0
        state[2] += 1
        nid = state[0]
        state[0] = nid + 1
        return 2 * nid

    def xorw(a, b):
        return [xor2(x, y) for x, y in zip(a, b)]

    def andw(a, b):
        return [and2(x, y) for x, y in zip(a, b)]

    def invw(a):
        return [x ^ 1 for x in a]

    def rolw(a, r):
        r &= 63
        return a if r == 0 else a[64 - r:] + a[:64 - r]

    def rorw(a, r):
        return rolw(a, (64 - r) & 63)

    def cw(val):
        return [(val >> z) & 1 for z in range(64)]

    def maskw(a, m):
        return [a[z] if ((m >> z) & 1) else 0 for z in range(64)]

    def or_disj(a, b):
        out = []
        for x, y in zip(a, b):
            if x != 0 and y != 0:
                raise ValueError("Non-disjoint wiring OR in EvalStepF")
            out.append(y if x == 0 else x)
        return out

    def byte_rot(w, sh, rot):
        tmp = [w[sh + i] if i < 8 else 0 for i in range(64)]
        return rolw(tmp, rot)

    v0 = new_word()
    v1 = new_word()
    v2 = new_word()
    w3 = new_word()

    u0 = byte_rot(w3, 0, 58)
    u1 = byte_rot(w3, 8, 58)
    u2 = byte_rot(w3, 16, 58)
    u3 = byte_rot(w3, 24, 58)
    u4 = byte_rot(w3, 32, 58)
    w1v = byte_rot(w3, 40, 58)
    w4v = byte_rot(w3, 48, 58)
    v3 = byte_rot(w3, 56, 6)

    c4 = p["C4"]
    t0 = xorw(xorw(v0, v1), v2)
    w14_eff = xorw(maskw(w1v, c4[1]), maskw(w4v, c4[4]))
    r_u0 = rorw(u0, 43)
    r_u1 = rolw(u1, 7)
    r_u2 = rorw(u2, 8)
    r_u3 = rorw(u3, 36)
    r_u4 = rorw(u4, 27)
    r_w1v = rorw(w1v, 44)
    r_w4v = rorw(w4v, 41)

    b0_0 = xorw(xorw(xorw(rorw(v1, 3), r_u3), r_w4v), cw(p["KB0"][0]))
    b0_1 = xorw(xorw(rolw(v2, 3), r_u4), cw(p["KB0"][1]))
    b0_4 = xorw(xorw(rorw(v0, 45), r_u2), cw(p["KB0"][4]))
    rhs = xorw(
        xorw(
            xorw(maskw(b0_0, Z_FRZ_MASK), maskw(b0_1, Z_FRZ_MASK)),
            xorw(maskw(b0_4, Z_FRZ_MASK), maskw(rorw(t0, 12), Z_FRZ_MASK)),
        ),
        xorw(
            xorw(maskw(r_u0, Z_FRZ_MASK), maskw(r_w1v, Z_FRZ_MASK)),
            xorw(
                maskw(r_u1, Z_FRZ_MASK),
                xorw(maskw(rorw(w14_eff, 12), Z_FRZ_MASK), cw(p["KRHS"] & Z_FRZ_MASK)),
            ),
        ),
    )
    rhs_r12 = rolw(rhs, 12)
    for m in STEP_MASKS:
        v3 = or_disj(v3, xorw(maskw(rolw(v3, 3), m), maskw(rhs_r12, m)))
    v4 = xorw(xorw(xorw(t0, v3), w14_eff), cw(p["KV4"]))
    b0_2 = xorw(xorw(xorw(rorw(v3, 9), r_u0), r_w1v), cw(p["KB0"][2]))
    b0_3 = xorw(xorw(rorw(v4, 12), r_u1), cw(p["KB0"][3]))

    B0 = [
        b0_0, u0, v0, cw(p["M3_0"]), cw(c4[0]),
        b0_1, u1, v1, w1v, cw(c4[1]),
        b0_2, u2, v2, cw(p["M3_2"]), cw(c4[2]),
        b0_3, u3, v3, cw(p["M3_3"]), cw(c4[3]),
        b0_4, u4, v4, w4v, cw(c4[4]),
    ]
    A1 = [None] * 25
    for y in range(5):
        for x in range(5):
            val = xorw(B0[x + 5 * y], andw(invw(B0[((x + 1) % 5) + 5 * y]), B0[((x + 2) % 5) + 5 * y]))
            if x == 0 and y == 0:
                val = xorw(val, cw(RC[0]))
            A1[x + 5 * y] = val

    c1_0_act = xorw(
        xorw(maskw(A1[0], Z_ACT_MASK), maskw(A1[5], Z_ACT_MASK)),
        xorw(xorw(maskw(A1[10], Z_ACT_MASK), maskw(A1[15], Z_ACT_MASK)), maskw(A1[20], Z_ACT_MASK)),
    )
    C1 = [
        or_disj(c1_0_act, cw(p["C1_0"] & Z_FRZ_MASK)),
        xorw(xorw(A1[1], A1[6]), xorw(xorw(A1[11], A1[16]), A1[21])),
        cw(p["C1_2"]),
        xorw(xorw(A1[3], A1[8]), xorw(xorw(A1[13], A1[18]), A1[23])),
        xorw(xorw(A1[4], A1[9]), xorw(xorw(A1[14], A1[19]), A1[24])),
    ]
    D1 = [xorw(C1[(x - 1) % 5], rolw(C1[(x + 1) % 5], 1)) for x in range(5)]
    cancel_map = {2: p["CANCEL_0"], 12: p["CANCEL_2"], 17: p["CANCEL_3"]}
    B1 = [None] * 25
    for ax in range(5):
        for ay in range(5):
            idx = ax + 5 * ay
            xp, yp = PI_FWD[idx]
            if idx in cancel_map:
                cm = cancel_map[idx]
                ncm = (~cm) & MASK64
                lane = or_disj(xorw(maskw(A1[idx], ncm), maskw(D1[ax], ncm)), cw(p["CANCEL_VAL"] & cm))
            else:
                lane = xorw(A1[idx], D1[ax])
            B1[xp + 5 * yp] = rolw(lane, RHO[idx])

    A = [None] * 25
    for y in range(5):
        for x in range(5):
            val = xorw(B1[x + 5 * y], andw(invw(B1[((x + 1) % 5) + 5 * y]), B1[((x + 2) % 5) + 5 * y]))
            if x == 0 and y == 0:
                val = xorw(val, cw(RC[1]))
            A[x + 5 * y] = val

    for rnd in range(2, 22):
        C = [xorw(xorw(A[x], A[x + 5]), xorw(xorw(A[x + 10], A[x + 15]), A[x + 20])) for x in range(5)]
        D = [xorw(C[(x - 1) % 5], rolw(C[(x + 1) % 5], 1)) for x in range(5)]
        B = [None] * 25
        for ax in range(5):
            for ay in range(5):
                idx = ax + 5 * ay
                xp, yp = PI_FWD[idx]
                B[xp + 5 * yp] = rolw(xorw(A[idx], D[ax]), RHO[idx])
        An = [None] * 25
        for y in range(5):
            for x in range(5):
                val = xorw(B[x + 5 * y], andw(invw(B[((x + 1) % 5) + 5 * y]), B[((x + 2) % 5) + 5 * y]))
                if x == 0 and y == 0:
                    val = xorw(val, cw(RC[rnd]))
                An[x + 5 * y] = val
        A = An

    fC = [xorw(xorw(A[x], A[x + 5]), xorw(xorw(A[x + 10], A[x + 15]), A[x + 20])) for x in range(5)]
    fD = [xorw(fC[(x - 1) % 5], rolw(fC[(x + 1) % 5], 1)) for x in range(5)]
    fb = [rolw(xorw(A[x + 5 * x], fD[x]), RHO[x + 5 * x]) for x in range(5)]
    _ = xorw(xorw(fb[0], andw(invw(fb[1]), fb[2])), cw(RC[22]))
    _ = xorw(fb[1], andw(invw(fb[2]), fb[3]))
    _ = xorw(fb[2], andw(invw(fb[3]), fb[4]))
    _ = xorw(fb[3], andw(invw(fb[4]), fb[0]))
    return state[1], state[2]


def derive_and_verify_spec():
    s1 = [0] * 25
    s1[0] = SPEC_T_STAR
    for rnd in range(23):
        s1 = keccak_round(s1, RC[rnd])

    d0 = [(~s1[20 + x]) & MASK64 for x in range(5)]
    d0[1] ^= (s1[16] ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000
    d0[2] ^= (s1[17] ^ d0[2]) & 0xE00000000000001F
    d0[3] ^= (s1[18] ^ d0[3]) & 0x00000000000003FC
    d0[4] ^= (s1[19] ^ d0[4]) & 0x0003F00000000000
    if ((d0[0] ^ d0[1] ^ d0[2] ^ d0[3] ^ d0[4]).bit_count() & 1) != 0:
        d0[0] ^= (1 << 40)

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
    w1_pad = ((s1[16] ^ 0x8600000000000000 ^ d0[1]) & 0xFF00000000000000)
    if w1_pad != 0:
        raise ValueError("Free d0[1] flip failed to zero lane-16 padding bits")

    wt_unp = (m3_0 & UNP_0).bit_count() + (m3_2 & UNP_2).bit_count() + (m3_3 & UNP_3).bit_count()
    if wt_unp > 50:
        raise ValueError("PreprocessM1 wt_unp threshold failed")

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

    c1_0, c1_2, r12_gates = optimize_c1_targets(m3_0, m3_2, m3_3, c4_m)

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
        "S1": tuple(s1),
        "D0": tuple(d0),
        "C4": c4_m,
        "M3_0": m3_0,
        "M3_2": m3_2,
        "M3_3": m3_3,
        "C1_0": c1_0,
        "C1_2": c1_2,
        "KB0": kb0,
        "KV4": k_v4,
        "KRHS": k_rhs,
        "CANCEL_0": cancel_0,
        "CANCEL_2": cancel_2,
        "CANCEL_3": cancel_3,
        "CANCEL_VAL": cancel_val,
        "wt_unp": wt_unp,
        "r12_bp_gates": r12_gates,
    }
    nx, na = verify_exact_zero_cse_gate_count(p)
    if nx != 98976 or na != 32610:
        raise ValueError(f"Exact zero-CSE gate count mismatch: {nx} XOR1 + {na} AND1")
    p["xor_gates"] = nx
    p["and_gates"] = na
    p["total_gates"] = nx + na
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
    kb0 = p["KB0"]
    t0 = v0 ^ v1 ^ v2
    w14_eff = (w1v & c4[1]) ^ (w4v & c4[4])
    r_u0 = ror64(u0, 43)
    r_u1 = rol64(u1, 7)
    r_u2 = ror64(u2, 8)
    r_u3 = ror64(u3, 36)
    r_u4 = ror64(u4, 27)
    r_w1v = ror64(w1v, 44)
    r_w4v = ror64(w4v, 41)

    b0_0 = ror64(v1, 3) ^ r_u3 ^ r_w4v ^ kb0[0]
    b0_1 = rol64(v2, 3) ^ r_u4 ^ kb0[1]
    b0_4 = ror64(v0, 45) ^ r_u2 ^ kb0[4]
    rhs = (
        (b0_0 & Z_FRZ_MASK)
        ^ (b0_1 & Z_FRZ_MASK)
        ^ (b0_4 & Z_FRZ_MASK)
        ^ (ror64(t0, 12) & Z_FRZ_MASK)
        ^ (r_u0 & Z_FRZ_MASK)
        ^ (r_w1v & Z_FRZ_MASK)
        ^ (r_u1 & Z_FRZ_MASK)
        ^ (ror64(w14_eff, 12) & Z_FRZ_MASK)
        ^ (p["KRHS"] & Z_FRZ_MASK)
    )
    rhs_r12 = rol64(rhs, 12)
    for m in STEP_MASKS:
        v3 |= (rol64(v3, 3) & m) ^ (rhs_r12 & m)
    v4 = t0 ^ v3 ^ w14_eff ^ p["KV4"]
    b0_2 = ror64(v3, 9) ^ r_u0 ^ r_w1v ^ kb0[2]
    b0_3 = ror64(v4, 12) ^ r_u1 ^ kb0[3]
    return (
        b0_0, u0, v0, p["M3_0"], c4[0],
        b0_1, u1, v1, w1v, c4[1],
        b0_2, u2, v2, p["M3_2"], c4[2],
        b0_3, u3, v3, p["M3_3"], c4[3],
        b0_4, u4, v4, w4v, c4[4],
    )


def eval_step_f(x, p):
    B0 = solve_b0(x, p)
    A1 = [
        B0[x0 + 5 * y0] ^ (((~B0[((x0 + 1) % 5) + 5 * y0]) & MASK64) & B0[((x0 + 2) % 5) + 5 * y0])
        for y0 in range(5)
        for x0 in range(5)
    ]
    A1[0] ^= RC[0]

    c1_0 = (
        (A1[0] & Z_ACT_MASK)
        ^ (A1[5] & Z_ACT_MASK)
        ^ (A1[10] & Z_ACT_MASK)
        ^ (A1[15] & Z_ACT_MASK)
        ^ (A1[20] & Z_ACT_MASK)
    ) | (p["C1_0"] & Z_FRZ_MASK)
    c1_1 = A1[1] ^ A1[6] ^ A1[11] ^ A1[16] ^ A1[21]
    c1_2 = p["C1_2"]
    c1_3 = A1[3] ^ A1[8] ^ A1[13] ^ A1[18] ^ A1[23]
    c1_4 = A1[4] ^ A1[9] ^ A1[14] ^ A1[19] ^ A1[24]
    d1 = (
        c1_4 ^ rol64(c1_1, 1),
        c1_0 ^ rol64(c1_2, 1),
        c1_1 ^ rol64(c1_3, 1),
        c1_2 ^ rol64(c1_4, 1),
        c1_3 ^ rol64(c1_0, 1),
    )

    cancel_map = {2: p["CANCEL_0"], 12: p["CANCEL_2"], 17: p["CANCEL_3"]}
    cval = p["CANCEL_VAL"]
    B1 = [0] * 25
    for ax in range(5):
        for ay in range(5):
            idx = ax + 5 * ay
            xp, yp = PI_FWD[idx]
            if idx in cancel_map:
                cm = cancel_map[idx]
                ncm = (~cm) & MASK64
                lane = ((A1[idx] & ncm) ^ (d1[ax] & ncm)) | (cval & cm)
            else:
                lane = A1[idx] ^ d1[ax]
            B1[xp + 5 * yp] = rol64(lane, RHO[idx])

    A = [
        B1[x0 + 5 * y0] ^ (((~B1[((x0 + 1) % 5) + 5 * y0]) & MASK64) & B1[((x0 + 2) % 5) + 5 * y0])
        for y0 in range(5)
        for x0 in range(5)
    ]
    A[0] ^= RC[1]
    for rnd in range(2, 22):
        A = keccak_round(A, RC[rnd])

    fc0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20]
    fc1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21]
    fc2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22]
    fc3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23]
    fc4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24]
    fd0 = fc4 ^ rol64(fc1, 1)
    fd1 = fc0 ^ rol64(fc2, 1)
    fd2 = fc1 ^ rol64(fc3, 1)
    fd3 = fc2 ^ rol64(fc4, 1)
    fd4 = fc3 ^ rol64(fc0, 1)
    fb0 = A[0] ^ fd0
    fb1 = rol64(A[6] ^ fd1, 44)
    fb2 = rol64(A[12] ^ fd2, 43)
    fb3 = rol64(A[18] ^ fd3, 21)
    fb4 = rol64(A[24] ^ fd4, 14)
    return (
        fb0 ^ (((~fb1) & MASK64) & fb2) ^ RC[22],
        fb1 ^ (((~fb2) & MASK64) & fb3),
        fb2 ^ (((~fb3) & MASK64) & fb4),
        fb3 ^ (((~fb4) & MASK64) & fb0),
    )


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



def sha3_256_r(msg):
    """Exact FIPS-202 SHA3-256 sponge with reduced rounds."""
    rate = 136
    padded = bytearray(msg)
    padded.append(0x06)
    while len(padded) % rate != 0:
        padded.append(0)
    padded[-1] |= 0x80
    st = [0] * 25
    for off in range(0, len(padded), rate):
        for i in range(17):
            st[i] ^= int.from_bytes(padded[off + 8 * i : off + 8 * (i + 1)], "little")
        for rnd in range(23):
            st = keccak_round(st, RC[rnd])
    return b"".join(st[i].to_bytes(8, "little") for i in range(4))

def main():
    req = json.load(sys.stdin)
    p = derive_and_verify_spec()
    rows = []
    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur = tuple(
            int.from_bytes(seed_bytes[8 * i : 8 * (i + 1)], "little")
            for i in range(4)
        )
        seen = {}
        pair = None
        steps = 0
        for step in range(1, 16386):
            msg_cur = encode_message_271(cur, p)
            dig = sha3_256_r(msg_cur)
            nxt = (
                int.from_bytes(dig[0:8], "little"),
                int.from_bytes(dig[8:16], "little"),
                int.from_bytes(dig[16:24], "little"),
                int.from_bytes(dig[24:32], "little"),
            )
            tag = nxt[0] & 0x3FFF
            prev = seen.get(tag)
            if prev is not None and prev != cur:
                pair = (prev, cur)
                steps = step
                break
            if prev is None:
                seen[tag] = cur
            cur = nxt
        if pair is None:
            rows.append({
                "trial": idx,
                "message_a_hex": None,
                "message_b_hex": None,
                "observations": {
                    "walk_steps": 16385,
                    "wt_unp": p["wt_unp"],
                    "eval_step_f_gates": p["total_gates"],
                },
            })
        else:
            ma = encode_message_271(pair[0], p)
            mb = encode_message_271(pair[1], p)
            if recover_state_from_message_271(ma, p) != pair[0]:
                raise ValueError("Injectivity inverse recovery failed on message A")
            if recover_state_from_message_271(mb, p) != pair[1]:
                raise ValueError("Injectivity inverse recovery failed on message B")
            fa = eval_step_f(pair[0], p)
            fb = eval_step_f(pair[1], p)
            da = sha3_256_r(ma)
            db = sha3_256_r(mb)
            ea = tuple(int.from_bytes(da[8 * i : 8 * (i + 1)], "little") for i in range(4))
            eb = tuple(int.from_bytes(db[8 * i : 8 * (i + 1)], "little") for i in range(4))
            if fa != ea or fb != eb:
                raise ValueError("eval_step_f parity mismatch")
            rows.append({
                "trial": idx,
                "message_a_hex": ma.hex(),
                "message_b_hex": mb.hex(),
                "observations": {
                    "walk_steps": steps,
                    "wt_unp": p["wt_unp"],
                    "eval_step_f_gates": p["total_gates"],
                    "parity_ok": 1,
                    "injectivity_ok": 1,
                },
            })
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
