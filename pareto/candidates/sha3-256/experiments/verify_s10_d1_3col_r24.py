# -*- coding: utf-8 -*-
"""Deterministic verifier and 14-bit birthday witness generator for SHA3-256 r=24
using the 10-Lane Zero-Inversion 3-Column Constant-D1 (S10-D1[1,3,4]) construction.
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

SPEC_T_STAR = 792100278
SPEC_M41 = 0xFF7DF7EDBBDFFBEF
SPEC_M32 = 0x9454BA9BB45C01EA
SPEC_M33 = 0x6DDB614A00AAF1BC
SPEC_M43 = 0xC700173F3C83EA0F
SPEC_M42 = 0xA1E205A616588E4C
SPEC_D1_3 = 0x4000008241D26048
SPEC_D1_4 = 0x189FE850C12415B0
SPEC_K0 = 0xFC061465AC831745
SPEC_K2 = 0x1E3A9D53D445CCE1
SPEC_K3 = 0x29B91ADD8E30AE46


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
    for rnd in range(24):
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
        or k3 != SPEC_K3 or pen != 255
    ):
        raise ValueError("Derived constants mismatch compile-time SPEC")

    return {
        "S1": s1,
        "D0": (d0_0, d0_1, d0_2, d0_3, d0_4),
        "M41": m41, "M32": m32, "M33": m33, "M43": m43, "M42": m42,
        "d1_3": d1_3, "d1_4": d1_4, "K0": k0, "K2": k2, "K3": k3,
        "c22": ((~m32) & MASK64) & m42,
        "c23": ((~m33) & MASK64) & m43,
        "c32": c32, "c33": c33,
        "c3_tot": c32 ^ c33,
        "c4_tot": MASK64 ^ m41 ^ m42 ^ m43,
        "n41": n41,
        "b5": rol64(d1_3, 28),
        "b15": rol64(MASK64 ^ d1_4, 27),
        "b6": rol64(m41 ^ d1_4, 20),
        "b12": rol64(c32 ^ d1_3, 25),
        "b22": rol64(m42 ^ d1_4, 39),
        "b3": rol64(c33 ^ d1_3, 21),
        "b13": rol64(m43 ^ d1_4, 8),
        "pen": pen,
    }


def eval_step_f(x, p):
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
    a1_02 = (~q1) & MASK64
    a1_04 = r_v20_62
    a1_00 = c0 ^ a1_01 ^ a1_02 ^ MASK64 ^ a1_04
    v0_0 = a1_00 ^ r_v22_43 ^ 1

    a1_31 = r_v30_28 & p["n41"]
    a1_34 = c3 ^ a1_31 ^ p["c3_tot"]
    r_v03_41 = a1_34 ^ r_v20_62
    v0_3 = rol64(r_v03_41, 23)
    v0_1 = v0_3 ^ v0_0 ^ v0_2 ^ p["K0"]
    r_v01_36 = rol64(v0_1, 36)

    a1_12 = r_v21_6 ^ (((~r_v32_25) & MASK64) & p["M32"])
    a1_13 = r_v01_36 ^ p["M33"]
    a1_14 = r_v31_55 ^ r_v03_41

    c1_col1 = a1_12 ^ a1_13 ^ a1_14
    d1_0 = c4 ^ rol64(c1_col1, 1)
    d1_2 = c1_col1 ^ rol64(c3, 1)

    b0 = a1_00 ^ d1_0
    b20 = rol64(a1_20 ^ d1_2, 62)
    b5 = p["b5"]
    b15 = p["b15"]
    b16 = rol64(a1_01 ^ d1_0, 36)
    b11 = rol64(a1_21 ^ d1_2, 6)
    b21 = rol64(a1_31 ^ p["d1_3"], 55)
    b6 = p["b6"]
    b7 = rol64(a1_02 ^ d1_0, 3)
    b17 = rol64(a1_12, 10)
    b2 = rol64(a1_22 ^ d1_2, 43)
    b12 = p["b12"]
    b22 = p["b22"]
    b23 = rol64(MASK64 ^ d1_0, 41)
    b8 = rol64(a1_13, 45)
    b18 = rol64(p["c23"] ^ d1_2, 15)
    b3 = p["b3"]
    b13 = p["b13"]
    b14 = rol64(a1_04 ^ d1_0, 18)
    b24 = rol64(a1_14, 2)
    b9 = rol64(d1_2, 61)
    b19 = rol64(a1_34 ^ p["d1_3"], 56)
    b4 = rol64(q2 ^ p["d1_4"], 14)

    A = [
        b0 ^ b2 ^ 0x0000000000008082,
        ((~b2) & MASK64) & b3,
        b2 ^ (((~b3) & MASK64) & b4),
        b3 ^ (((~b4) & MASK64) & b0),
        b4,
        b5 ^ (((~b6) & MASK64) & b7),
        b6 ^ (((~b7) & MASK64) & b8),
        b7 ^ (((~b8) & MASK64) & b9),
        b8 ^ (((~b9) & MASK64) & b5),
        b9 ^ (((~b5) & MASK64) & b6),
        ((~b11) & MASK64) & b12,
        b11 ^ (((~b12) & MASK64) & b13),
        b12 ^ (((~b13) & MASK64) & b14),
        b13,
        b14 ^ b11,
        b15 ^ (((~b16) & MASK64) & b17),
        b16 ^ (((~b17) & MASK64) & b18),
        b17 ^ (((~b18) & MASK64) & b19),
        b18 ^ (((~b19) & MASK64) & b15),
        b19 ^ (((~b15) & MASK64) & b16),
        b20 ^ (((~b21) & MASK64) & b22),
        b21 ^ (((~b22) & MASK64) & b23),
        b22 ^ (((~b23) & MASK64) & b24),
        b23 ^ (((~b24) & MASK64) & b20),
        b24 ^ (((~b20) & MASK64) & b21),
    ]
    for rnd in range(2, 23):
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
        fb0 ^ (((~fb1) & MASK64) & fb2) ^ RC[23],
        fb1 ^ (((~fb2) & MASK64) & fb3),
        fb2 ^ (((~fb3) & MASK64) & fb4),
        fb3 ^ (((~fb4) & MASK64) & fb0),
    )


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
        cur = tuple(
            int.from_bytes(seed_bytes[8 * i : 8 * (i + 1)], "little")
            for i in range(4)
        )
        seen = {}
        pair = None
        steps = 0
        for step in range(1, 16386):
            msg_cur = encode_message_271(cur, p)
            dig = hashlib.sha3_256(msg_cur).digest()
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
                "observations": {"walk_steps": 16385, "pen_tot": p["pen"]},
            })
        else:
            ma = encode_message_271(pair[0], p)
            mb = encode_message_271(pair[1], p)
            # Independently verify bit-exact parity of straight-line eval_step_f on both states
            fa = eval_step_f(pair[0], p)
            fb = eval_step_f(pair[1], p)
            da = hashlib.sha3_256(ma).digest()
            db = hashlib.sha3_256(mb).digest()
            ea = tuple(int.from_bytes(da[8 * i : 8 * (i + 1)], "little") for i in range(4))
            eb = tuple(int.from_bytes(db[8 * i : 8 * (i + 1)], "little") for i in range(4))
            if fa != ea or fb != eb:
                raise ValueError("eval_step_f parity mismatch")
            rows.append({
                "trial": idx,
                "message_a_hex": ma.hex(),
                "message_b_hex": mb.hex(),
                "observations": {"walk_steps": steps, "pen_tot": p["pen"], "parity_ok": 1},
            })
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True)


if __name__ == "__main__":
    main()
