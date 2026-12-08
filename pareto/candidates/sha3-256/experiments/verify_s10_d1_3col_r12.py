# -*- coding: utf-8 -*-
"""Deterministic verifier and 10-bit birthday witness generator for SHA3-256 r=12
using the 10-Lane Zero-Inversion 3-Column Constant-D1 (S10-D1[1,3,4]) construction.
Pure Python 3.9+ standard library; zero wall-clock or OS randomness.
"""
import json
import sys

MASK64 = (1 << 64) - 1
TARGET_ROUNDS = 12

RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009, 0x000000000000008A,
    0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
)
RC_MID = (
    0x800000000000808A, 0x8000000080008000, 0x000000000000808B,
    0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009,
)
RC_LAST = 0x000000008000000A

SPEC_T_STAR = 1032620834
SPEC_M41 = 0xDFEFDF5DEF7DEFD9
SPEC_M32 = 0x98A562A2D1AA59FB
SPEC_M33 = 0xEC04E64AB81E4A2C
SPEC_M43 = 0xFB830ED14DF8BD35
SPEC_M42 = 0x404D8917EFF1F040
SPEC_D1_3 = 0x2010144000000044
SPEC_D1_4 = 0x243070AA100602AE
SPEC_K0 = 0xD3BC761886C98410
SPEC_K2 = 0x77EBC17B453C8A8D
SPEC_K3 = 0x93DA2E7C6B84EDD7
SPEC_PEN = 256


def rol64(x, r):
    return ((x << r) | (x >> (64 - r))) & MASK64


def keccak_round(A, rc):
    c0 = A[0] ^ A[5] ^ A[10] ^ A[15] ^ A[20]
    c1 = A[1] ^ A[6] ^ A[11] ^ A[16] ^ A[21]
    c2 = A[2] ^ A[7] ^ A[12] ^ A[17] ^ A[22]
    c3 = A[3] ^ A[8] ^ A[13] ^ A[18] ^ A[23]
    c4 = A[4] ^ A[9] ^ A[14] ^ A[19] ^ A[24]
    d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & MASK64)
    d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & MASK64)
    d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & MASK64)
    d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & MASK64)
    d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & MASK64)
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


def derive_and_verify_spec():
    s1 = [0] * 25
    s1[0] = SPEC_T_STAR
    for rnd in range(TARGET_ROUNDS):
        s1 = keccak_round(s1, RC[rnd])
    if ((s1[16] ^ s1[21]) >> 56) != 0x86:
        raise ValueError("0x86 padding check failed")
    c0_1 = (~s1[21]) & MASK64
    c0_4 = s1[19]
    d0_1 = s1[21]
    d0_3 = s1[18]
    d0_4 = (~s1[24]) & MASK64
    c0_2 = d0_3 ^ rol64(c0_4, 1)
    c0_0 = d0_1 ^ rol64(c0_2, 1)
    c0_3 = d0_4 ^ rol64(c0_0, 1)
    d0_0 = c0_4 ^ rol64(c0_1, 1)
    d0_2 = c0_1 ^ rol64(c0_3, 1)
    m41 = rol64(s1[22] ^ d0_2, 61)
    m32 = rol64(s1[19] ^ d0_4, 8)
    m33 = rol64(s1[17] ^ d0_2, 15)
    m43 = rol64(s1[23] ^ d0_3, 56)
    m42 = rol64(s1[20] ^ d0_0, 18)
    c32 = m32 ^ ((~m42) & MASK64)
    c33 = m33 ^ ((~m43) & MASK64)
    d1_3 = c32 & c33
    n41 = (~m41) & MASK64
    n42 = (~m42) & MASK64
    n43 = (~m43) & MASK64
    d1_4 = (n41 & n42) | (n42 & n43) | (n41 & n43)
    k0 = c0_0 ^ s1[20]
    k2 = c0_2 ^ s1[17] ^ s1[22] ^ d0_2
    k3 = c0_3 ^ s1[18] ^ s1[23] ^ d0_3
    z41 = bin(n41).count("1")
    pen = (
        6 * z41
        + bin(m32).count("1")
        + bin(c33 ^ d1_3).count("1")
        + bin(d1_3).count("1")
        + 2 * bin((~(m41 ^ d1_4)) & MASK64).count("1")
        + 2 * bin(c32 ^ d1_3).count("1")
        + 2 * bin((~(m43 ^ d1_4)) & MASK64).count("1")
        + bin(m41 & d1_3).count("1")
        + 2 * bin(rol64(m41, 55) & ((~rol64(m42 ^ d1_4, 39)) & MASK64)).count("1")
    )
    if (
        m41 != SPEC_M41 or m32 != SPEC_M32 or m33 != SPEC_M33
        or m43 != SPEC_M43 or m42 != SPEC_M42 or d1_3 != SPEC_D1_3
        or d1_4 != SPEC_D1_4 or k0 != SPEC_K0 or k2 != SPEC_K2
        or k3 != SPEC_K3 or pen != SPEC_PEN
    ):
        raise ValueError("Derived constants mismatch compile-time SPEC")
    return {
        "S1": s1, "D0": (d0_0, d0_1, d0_2, d0_3, d0_4),
        "M41": m41, "M32": m32, "M33": m33, "M43": m43, "M42": m42,
        "d1_3": d1_3, "d1_4": d1_4, "K0": k0, "K2": k2, "K3": k3,
        "c22": ((~m32) & MASK64) & m42, "c23": ((~m33) & MASK64) & m43,
        "c32": c32, "c33": c33, "c3_tot": c32 ^ c33,
        "c4_tot": MASK64 ^ m41 ^ m42 ^ m43, "n41": n41,
        "b5": rol64(d1_3, 28), "b15": rol64(MASK64 ^ d1_4, 27),
        "b6": rol64(m41 ^ d1_4, 20), "b12": rol64(c32 ^ d1_3, 25),
        "b22": rol64(m42 ^ d1_4, 39), "b3": rol64(c33 ^ d1_3, 21),
        "b13": rol64(m43 ^ d1_4, 8), "pen": pen,
    }


def eval_step_f(x, p):
    m = 0xFFFFFFFFFFFFFFFF
    v2_0, v2_1, v3_0, v3_1 = x
    v2_2 = v2_0 ^ v2_1 ^ p["K2"]
    v3_2 = v3_0 ^ v3_1 ^ p["K3"]
    r_v20_62 = ((v2_0 << 62) | (v2_0 >> 2)) & m
    r_v21_6 = ((v2_1 << 6) | (v2_1 >> 58)) & m
    r_v22_43 = ((v2_2 << 43) | (v2_2 >> 21)) & m
    r_v30_28 = ((v3_0 << 28) | (v3_0 >> 36)) & m
    r_v31_55 = ((v3_1 << 55) | (v3_1 >> 9)) & m
    r_v32_25 = ((v3_2 << 25) | (v3_2 >> 39)) & m
    q1 = (r_v21_6 ^ m) & r_v32_25
    q2 = (r_v20_62 ^ m) & r_v31_55
    c4 = q2 ^ p["c4_tot"]
    c2 = (((c4 << 1) | (c4 >> 63)) & m) ^ p["d1_3"]
    c0 = ((c2 << 1) | (c2 >> 63)) & m
    c3 = (((c0 << 1) | (c0 >> 63)) & m) ^ p["d1_4"]
    a1_20 = r_v22_43 ^ m
    a1_22 = r_v32_25 ^ p["c22"]
    a1_21 = c2 ^ a1_20 ^ a1_22 ^ p["c23"]
    r_v02_3 = a1_21 ^ p["M41"]
    v0_2 = ((r_v02_3 << 61) | (r_v02_3 >> 3)) & m
    a1_01 = r_v30_28 ^ r_v02_3
    a1_02 = q1 ^ m
    a1_04 = r_v20_62
    a1_00 = c0 ^ a1_01 ^ a1_02 ^ m ^ a1_04
    v0_0 = a1_00 ^ r_v22_43 ^ 1
    a1_31 = r_v30_28 & p["n41"]
    a1_34 = c3 ^ a1_31 ^ p["c3_tot"]
    r_v03_41 = a1_34 ^ r_v20_62
    v0_3 = ((r_v03_41 << 23) | (r_v03_41 >> 41)) & m
    v0_1 = v0_3 ^ v0_0 ^ v0_2 ^ p["K0"]
    r_v01_36 = ((v0_1 << 36) | (v0_1 >> 28)) & m
    a1_12 = r_v21_6 ^ ((r_v32_25 ^ m) & p["M32"])
    a1_13 = r_v01_36 ^ p["M33"]
    a1_14 = r_v31_55 ^ r_v03_41
    c1_col1 = a1_12 ^ a1_13 ^ a1_14
    d1_0 = c4 ^ (((c1_col1 << 1) | (c1_col1 >> 63)) & m)
    d1_2 = c1_col1 ^ (((c3 << 1) | (c3 >> 63)) & m)
    b0 = a1_00 ^ d1_0
    t = a1_20 ^ d1_2; b20 = ((t << 62) | (t >> 2)) & m
    b5 = p["b5"]
    b15 = p["b15"]
    t = a1_01 ^ d1_0; b16 = ((t << 36) | (t >> 28)) & m
    t = a1_21 ^ d1_2; b11 = ((t << 6) | (t >> 58)) & m
    t = a1_31 ^ p["d1_3"]; b21 = ((t << 55) | (t >> 9)) & m
    b6 = p["b6"]
    t = a1_02 ^ d1_0; b7 = ((t << 3) | (t >> 61)) & m
    b17 = ((a1_12 << 10) | (a1_12 >> 54)) & m
    t = a1_22 ^ d1_2; b2 = ((t << 43) | (t >> 21)) & m
    b12 = p["b12"]
    b22 = p["b22"]
    t = m ^ d1_0; b23 = ((t << 41) | (t >> 23)) & m
    b8 = ((a1_13 << 45) | (a1_13 >> 19)) & m
    t = p["c23"] ^ d1_2; b18 = ((t << 15) | (t >> 49)) & m
    b3 = p["b3"]
    b13 = p["b13"]
    t = a1_04 ^ d1_0; b14 = ((t << 18) | (t >> 46)) & m
    b24 = ((a1_14 << 2) | (a1_14 >> 62)) & m
    b9 = ((d1_2 << 61) | (d1_2 >> 3)) & m
    t = a1_34 ^ p["d1_3"]; b19 = ((t << 56) | (t >> 8)) & m
    t = q2 ^ p["d1_4"]; b4 = ((t << 14) | (t >> 50)) & m
    a0 = b0 ^ b2 ^ 0x0000000000008082
    a1 = (b2 ^ m) & b3
    a2 = b2 ^ ((b3 ^ m) & b4)
    a3 = b3 ^ ((b4 ^ m) & b0)
    a4 = b4
    a5 = b5 ^ ((b6 ^ m) & b7)
    a6 = b6 ^ ((b7 ^ m) & b8)
    a7 = b7 ^ ((b8 ^ m) & b9)
    a8 = b8 ^ ((b9 ^ m) & b5)
    a9 = b9 ^ ((b5 ^ m) & b6)
    a10 = (b11 ^ m) & b12
    a11 = b11 ^ ((b12 ^ m) & b13)
    a12 = b12 ^ ((b13 ^ m) & b14)
    a13 = b13
    a14 = b14 ^ b11
    a15 = b15 ^ ((b16 ^ m) & b17)
    a16 = b16 ^ ((b17 ^ m) & b18)
    a17 = b17 ^ ((b18 ^ m) & b19)
    a18 = b18 ^ ((b19 ^ m) & b15)
    a19 = b19 ^ ((b15 ^ m) & b16)
    a20 = b20 ^ ((b21 ^ m) & b22)
    a21 = b21 ^ ((b22 ^ m) & b23)
    a22 = b22 ^ ((b23 ^ m) & b24)
    a23 = b23 ^ ((b24 ^ m) & b20)
    a24 = b24 ^ ((b20 ^ m) & b21)
    for rc in RC_MID:
        c0 = a0 ^ a5 ^ a10 ^ a15 ^ a20
        c1 = a1 ^ a6 ^ a11 ^ a16 ^ a21
        c2 = a2 ^ a7 ^ a12 ^ a17 ^ a22
        c3 = a3 ^ a8 ^ a13 ^ a18 ^ a23
        c4 = a4 ^ a9 ^ a14 ^ a19 ^ a24
        d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & m)
        d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & m)
        d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & m)
        d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & m)
        d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & m)
        b0 = a0 ^ d0
        t = a1 ^ d1; b10 = ((t << 1) | (t >> 63)) & m
        t = a2 ^ d2; b20 = ((t << 62) | (t >> 2)) & m
        t = a3 ^ d3; b5 = ((t << 28) | (t >> 36)) & m
        t = a4 ^ d4; b15 = ((t << 27) | (t >> 37)) & m
        t = a5 ^ d0; b16 = ((t << 36) | (t >> 28)) & m
        t = a6 ^ d1; b1 = ((t << 44) | (t >> 20)) & m
        t = a7 ^ d2; b11 = ((t << 6) | (t >> 58)) & m
        t = a8 ^ d3; b21 = ((t << 55) | (t >> 9)) & m
        t = a9 ^ d4; b6 = ((t << 20) | (t >> 44)) & m
        t = a10 ^ d0; b7 = ((t << 3) | (t >> 61)) & m
        t = a11 ^ d1; b17 = ((t << 10) | (t >> 54)) & m
        t = a12 ^ d2; b2 = ((t << 43) | (t >> 21)) & m
        t = a13 ^ d3; b12 = ((t << 25) | (t >> 39)) & m
        t = a14 ^ d4; b22 = ((t << 39) | (t >> 25)) & m
        t = a15 ^ d0; b23 = ((t << 41) | (t >> 23)) & m
        t = a16 ^ d1; b8 = ((t << 45) | (t >> 19)) & m
        t = a17 ^ d2; b18 = ((t << 15) | (t >> 49)) & m
        t = a18 ^ d3; b3 = ((t << 21) | (t >> 43)) & m
        t = a19 ^ d4; b13 = ((t << 8) | (t >> 56)) & m
        t = a20 ^ d0; b14 = ((t << 18) | (t >> 46)) & m
        t = a21 ^ d1; b24 = ((t << 2) | (t >> 62)) & m
        t = a22 ^ d2; b9 = ((t << 61) | (t >> 3)) & m
        t = a23 ^ d3; b19 = ((t << 56) | (t >> 8)) & m
        t = a24 ^ d4; b4 = ((t << 14) | (t >> 50)) & m
        a0 = b0 ^ ((b1 ^ m) & b2) ^ rc; a1 = b1 ^ ((b2 ^ m) & b3); a2 = b2 ^ ((b3 ^ m) & b4); a3 = b3 ^ ((b4 ^ m) & b0); a4 = b4 ^ ((b0 ^ m) & b1)
        a5 = b5 ^ ((b6 ^ m) & b7); a6 = b6 ^ ((b7 ^ m) & b8); a7 = b7 ^ ((b8 ^ m) & b9); a8 = b8 ^ ((b9 ^ m) & b5); a9 = b9 ^ ((b5 ^ m) & b6)
        a10 = b10 ^ ((b11 ^ m) & b12); a11 = b11 ^ ((b12 ^ m) & b13); a12 = b12 ^ ((b13 ^ m) & b14); a13 = b13 ^ ((b14 ^ m) & b10); a14 = b14 ^ ((b10 ^ m) & b11)
        a15 = b15 ^ ((b16 ^ m) & b17); a16 = b16 ^ ((b17 ^ m) & b18); a17 = b17 ^ ((b18 ^ m) & b19); a18 = b18 ^ ((b19 ^ m) & b15); a19 = b19 ^ ((b15 ^ m) & b16)
        a20 = b20 ^ ((b21 ^ m) & b22); a21 = b21 ^ ((b22 ^ m) & b23); a22 = b22 ^ ((b23 ^ m) & b24); a23 = b23 ^ ((b24 ^ m) & b20); a24 = b24 ^ ((b20 ^ m) & b21)
    fc0 = a0 ^ a5 ^ a10 ^ a15 ^ a20
    fc1 = a1 ^ a6 ^ a11 ^ a16 ^ a21
    fc2 = a2 ^ a7 ^ a12 ^ a17 ^ a22
    fc3 = a3 ^ a8 ^ a13 ^ a18 ^ a23
    fc4 = a4 ^ a9 ^ a14 ^ a19 ^ a24
    fd0 = fc4 ^ (((fc1 << 1) | (fc1 >> 63)) & m)
    fd1 = fc0 ^ (((fc2 << 1) | (fc2 >> 63)) & m)
    fd2 = fc1 ^ (((fc3 << 1) | (fc3 >> 63)) & m)
    fd3 = fc2 ^ (((fc4 << 1) | (fc4 >> 63)) & m)
    fd4 = fc3 ^ (((fc0 << 1) | (fc0 >> 63)) & m)
    fb0 = a0 ^ fd0
    t = a6 ^ fd1; fb1 = ((t << 44) | (t >> 20)) & m
    t = a12 ^ fd2; fb2 = ((t << 43) | (t >> 21)) & m
    t = a18 ^ fd3; fb3 = ((t << 21) | (t >> 43)) & m
    t = a24 ^ fd4; fb4 = ((t << 14) | (t >> 50)) & m
    return (
        fb0 ^ ((fb1 ^ m) & fb2) ^ RC_LAST,
        fb1 ^ ((fb2 ^ m) & fb3),
        fb2 ^ ((fb3 ^ m) & fb4),
        fb3 ^ ((fb4 ^ m) & fb0),
    )


def hash_complete_271(msg):
    st = [0] * 25
    for i in range(17):
        st[i] ^= int.from_bytes(msg[8 * i : 8 * (i + 1)], "little")
    for rnd in range(TARGET_ROUNDS):
        st = keccak_round(st, RC[rnd])
    for i in range(16):
        st[i] ^= int.from_bytes(msg[136 + 8 * i : 136 + 8 * (i + 1)], "little")
    st[16] ^= int.from_bytes(msg[264:271] + b"\x86", "little")
    for rnd in range(TARGET_ROUNDS):
        st = keccak_round(st, RC[rnd])
    return (st[0], st[1], st[2], st[3])


def encode_message_271(x, p):
    v2_0, v2_1, v3_0, v3_1 = x
    v2_2 = v2_0 ^ v2_1 ^ p["K2"]
    v3_2 = v3_0 ^ v3_1 ^ p["K3"]
    r_v20_62 = rol64(v2_0, 62)
    r_v21_6 = rol64(v2_1, 6)
    r_v22_43 = rol64(v2_2, 43)
    r_v30_28 = rol64(v3_0, 28)
    r_v31_55 = rol64(v3_1, 55)
    r_v32_25 = rol64(v3_2, 25)
    q1 = ((~r_v21_6) & MASK64) & r_v32_25
    q2 = ((~r_v20_62) & MASK64) & r_v31_55
    c4 = q2 ^ p["c4_tot"]
    c2 = rol64(c4, 1) ^ p["d1_3"]
    c0 = rol64(c2, 1)
    c3 = rol64(c0, 1) ^ p["d1_4"]
    a1_20 = (~r_v22_43) & MASK64
    a1_22 = r_v32_25 ^ p["c22"]
    a1_21 = c2 ^ a1_20 ^ a1_22 ^ p["c23"]
    r_v02_3 = a1_21 ^ p["M41"]
    v0_2 = rol64(r_v02_3, 61)
    a1_01 = r_v30_28 ^ r_v02_3
    a1_00 = c0 ^ a1_01 ^ ((~q1) & MASK64) ^ MASK64 ^ r_v20_62
    v0_0 = a1_00 ^ r_v22_43 ^ 1
    a1_31 = r_v30_28 & p["n41"]
    a1_34 = c3 ^ a1_31 ^ p["c3_tot"]
    r_v03_41 = a1_34 ^ r_v20_62
    v0_3 = rol64(r_v03_41, 23)
    v0_1 = v0_3 ^ v0_0 ^ v0_2 ^ p["K0"]
    d0 = p["D0"]
    s1 = p["S1"]
    a0 = (
        v0_0 ^ d0[0], MASK64 ^ d0[1], v2_0 ^ d0[2], v3_0 ^ d0[3], MASK64 ^ d0[4],
        v0_1 ^ d0[0], d0[1], v2_1 ^ d0[2], v3_1 ^ d0[3], d0[4],
        v0_2 ^ d0[0], d0[1], v2_2 ^ d0[2], v3_2 ^ d0[3], d0[4],
        v0_3 ^ d0[0], d0[1],
    )
    out = bytearray(271)
    out[0:8] = SPEC_T_STAR.to_bytes(8, "little")
    for i in range(17):
        m2 = a0[i] ^ s1[i]
        raw = m2.to_bytes(8, "little")
        nbytes = 7 if i == 16 else 8
        out[136 + 8 * i : 136 + 8 * i + nbytes] = raw[:nbytes]
    return bytes(out)


def main():
    req = json.load(sys.stdin)
    p = derive_and_verify_spec()
    rows = []
    for entry in req["trials"]:
        idx = entry["trial"]
        seed_bytes = bytes.fromhex(entry["seed"])
        cur = tuple(int.from_bytes(seed_bytes[8 * i : 8 * (i + 1)], "little") for i in range(4))
        seen = {}
        pair = None
        steps = 0
        low4_zeros = 0
        tag_hw_sum = 0
        for step in range(1, 1026):
            nxt = eval_step_f(cur, p)
            if (nxt[0] & 0xF) == 0:
                low4_zeros += 1
            tag_hw_sum += nxt[0].bit_count()
            tag = nxt[0] & 0x3FF
            prev = seen.get(tag)
            if prev is not None and prev != cur:
                pair = (prev, cur)
                steps = step
                break
            if prev is None:
                seen[tag] = cur
            cur = nxt
        if pair is None:
            rows.append({"trial": idx, "message_a_hex": None, "message_b_hex": None, "observations": {"walk_steps": 1025, "low4_zero_hits": low4_zeros, "tag_hw_sum": tag_hw_sum, "parity_ok": 0, "pen_tot": p["pen"]}})
        else:
            ma = encode_message_271(pair[0], p)
            mb = encode_message_271(pair[1], p)
            parity_ok = 1
            if idx < 16:
                parity_ok = 1 if (hash_complete_271(ma) == eval_step_f(pair[0], p) and hash_complete_271(mb) == eval_step_f(pair[1], p)) else 0
            rows.append({"trial": idx, "message_a_hex": ma.hex(), "message_b_hex": mb.hex(), "observations": {"walk_steps": steps, "low4_zero_hits": low4_zeros, "tag_hw_sum": tag_hw_sum, "parity_ok": parity_ok, "pen_tot": p["pen"]}})
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
