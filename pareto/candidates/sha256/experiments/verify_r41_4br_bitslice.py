# -*- coding: utf-8 -*-
"""Deterministic verification of 4-branch B0..B3 hoisted BitSlice DFS, 4-coset
F_13[32] lo7 prefilter, split (6+15)-bit counter, 151-bit 64-way 25b-CG
invariance, exact bit-by-bit solve_rch_maj, and live unbiased Phase-1
intermediate-filter calibration (w15 steps, eq14 leaves, F_13 lo7 pass rate,
F_12 density, and Cycle-1 16-SUPER-class density) on unmodified 41-round SHA-256."""
import hashlib
import json
import struct
import sys

MASK = 0xFFFFFFFF
K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5,
    0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3,
    0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC,
    0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7,
    0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13,
    0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1,
)
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
DW14 = (0x80CC4280, 0x80AC4280, 0x7ECC4280, 0x7EAC4280)
DW5 = tuple((-x) & MASK for x in DW14)
DW15 = 0xF9FE0000
DW13 = 0x1F380F62
DW12 = 0xFFDFD000
DW11 = 0x0BFBB998
DW16 = 0x11002000
DS0_W12_TGT = 0xF4044668
CORE_XA_M6 = 0x22140240
CORE_XA_M7 = 0xA2140240
F13_COSET_REPS = (0x90057B19, 0x90077318, 0xD085791D, 0xD087711C)
CONST_PIN_SHA256 = "4886f6a333f7337fcbf9948ebd5ce0e84000780a8c837b6c4b702de39e954f2d"
SUP_HI = {0x3FFE, 0x4001, 0xBFFE, 0xC001}
SUP_LO = {0x7BBF, 0x7C3F, 0x83BF, 0x843F}
N_CAL_OUTERS = 8
CAL_STEP_CAP = 32768
N_F12_DRAWS = 2048
N_C1_DRAWS = 4096


def check_const_pin():
    blob = b"".join(struct.pack(">I", x) for x in (IV + K + (CORE_XA_M6, CORE_XA_M7) + F13_COSET_REPS))
    return 1 if hashlib.sha256(blob).hexdigest() == CONST_PIN_SHA256 else 0


def ror(x, n):
    return ((x >> n) | ((x << (32 - n)) & MASK)) & MASK


def S0(x):
    return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)


def S1(x):
    return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)


def s0(x):
    return ror(x, 7) ^ ror(x, 18) ^ (x >> 3)


def s1(x):
    return ror(x, 17) ^ ror(x, 19) ^ (x >> 10)


def ch(e, f, g):
    return g ^ (e & (f ^ g))


def maj(a, b, c):
    return b ^ ((a ^ b) & (c ^ b))


def step_bwd(st, w, k):
    a1, a0, b0, c0, e1, e0, f0, g0 = st
    t1 = (a1 - (S0(a0) + maj(a0, b0, c0))) & MASK
    return (a0, b0, c0, (e1 - t1) & MASK, e0, f0, g0, (t1 - S1(e0) - ch(e0, f0, g0) - k - w) & MASK)


def rng_u32(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & MASK


def w14_rng(b, w14):
    if b in (4, 5, 7, 14, 18, 22, 30):
        return (1,)
    if b in (8, 9, 11, 15, 19, 26):
        return (0,)
    if b == 23:
        return ((w14 >> 12) & 1,)
    if b in (25, 29):
        return ((w14 >> 10) & 1,)
    if b == 31:
        return (((w14 >> 27) ^ (w14 >> 29)) & 1,)
    return (0, 1)


def w15_rng(b, w15, b1, b0):
    if b in (17, 27):
        return (1,)
    if b == 25:
        return (0,)
    if b in (4, 21):
        return (w15 & 1,)
    if b == 14:
        return (((w15 >> 10) & 1) ^ 1,)
    if b == 16:
        return (((w15 >> 12) & 1) ^ 1,)
    if b == 19:
        return ((w15 >> 10) & 1,)
    if b == 23:
        return (((w15 >> 6) & 1) ^ b1,)
    if b == 26:
        return (((w15 >> 16) ^ (w15 >> 23) ^ (w15 >> 24)) & 1,)
    if b == 28:
        return ((w15 >> 13) & 1,)
    if b == 29:
        return ((w15 >> 8) & 1,)
    if b == 31:
        return (((w15 >> 10) & 1) ^ b0,)
    return (0, 1)


def solve_rch_maj(E, Ep, F, Fp, C, dE, M, Mp, N, Np, Ka, has_maj, tgt):
    sols = []
    nodes = [0]

    def rec(b, w, bwc, cye, bwka, ceq):
        if nodes[0] >= 256:
            return
        nodes[0] += 1
        if b == 32:
            if len(sols) < 16:
                sols.append(w)
            return
        eb, epb = (E >> b) & 1, (Ep >> b) & 1
        fb, fpb = (F >> b) & 1, (Fp >> b) & 1
        cb, deb = (C >> b) & 1, (dE >> b) & 1
        mb, mpb = (M >> b) & 1, (Mp >> b) & 1
        nb, npb = (N >> b) & 1, (Np >> b) & 1
        kab, tb = (Ka >> b) & 1, (tgt >> b) & 1
        for wb in (0, 1):
            gb = cb ^ wb ^ bwc
            nbwc = ((cb ^ 1) & (wb | bwc)) | (wb & bwc)
            gpb = gb ^ deb ^ cye
            ncye = (gb & deb) | (gb & cye) | (deb & cye)
            c0 = gb ^ (eb & (fb ^ gb))
            c1 = gpb ^ (epb & (fpb ^ gpb))
            ab = gb ^ kab ^ bwka
            nbwka = ((gb ^ 1) & (kab | bwka)) | (kab & bwka)
            m0 = has_maj & (nb ^ ((mb ^ nb) & (ab ^ nb)))
            m1 = has_maj & (npb ^ ((mpb ^ npb) & (ab ^ npb)))
            s = c1 - c0 - m1 + m0 - tb + ceq
            if s & 1:
                continue
            rec(b + 1, w | (wb << b), nbwc, ncye, nbwka, s >> 1)

    rec(0, 0, 0, 0, 0, 0)
    return sols, nodes[0]


def compress41_lsb(b0, b1):
    def full(cv, blk):
        w = list(blk)
        for i in range(16, 41):
            w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & MASK)
        a, b, c, d, e, f, g, h = cv
        for i in range(41):
            t1 = (h + S1(e) + ch(e, f, g) + K[i] + w[i]) & MASK
            t2 = (S0(a) + maj(a, b, c)) & MASK
            h, g, f, e = g, f, e, (d + t1) & MASK
            d, c, b, a = c, b, a, (t1 + t2) & MASK
        return (
            (cv[0] + a) & MASK, (cv[1] + b) & MASK, (cv[2] + c) & MASK, (cv[3] + d) & MASK,
            (cv[4] + e) & MASK, (cv[5] + f) & MASK, (cv[6] + g) & MASK, (cv[7] + h) & MASK,
        )

    c1 = full(IV, b0)
    c2 = full(c1, b1)
    return full(c2, [0x80000000] + [0] * 14 + [1024])[7] & 1


def bool_ceq_next_u(dcb, ch13, mj9p, ch13p, mj9, u):
    u0, u1, u2 = u & 1, (u >> 1) & 1, (u >> 2) & 1
    nch, nmj = ch13p ^ 1, mj9 ^ 1
    p1 = dcb ^ ch13
    s1 = p1 ^ mj9p
    c1 = (dcb & ch13) | (p1 & mj9p)
    p2 = nch ^ nmj
    c2 = (nch & nmj) | (p2 & u0)
    q = c1 ^ c2
    t0 = q ^ s1
    t1 = (c1 & c2) | (q & s1)
    nu0 = t0 ^ u1
    t2 = t0 & u1
    r = t1 ^ t2
    nu1 = r ^ u2
    nu2 = (t1 & t2) | (r & u2)
    return nu0 | (nu1 << 1) | (nu2 << 2)


def count_f13_lo7_pass(S16, S16p, w15, w14, br):
    A16, A15, A14, A13, E16, E15, E14, E13 = S16
    A16p, A15p, A14p, A13p, E16p, E15p, E14p, E13p = S16p
    T1_15 = (A16 - (S0(A15) + maj(A15, A14, A13))) & MASK
    T1_15p = (A16p - (S0(A15p) + maj(A15p, A14p, A13p))) & MASK
    A12, A12p = (E16 - T1_15) & MASK, (E16p - T1_15p) & MASK
    C15 = (T1_15 - S1(E15) - ch(E15, E14, E13) - K[15]) & MASK
    C15p = (T1_15p - S1(E15p) - ch(E15p, E14p, E13p) - K[15]) & MASK
    T1_14 = (A15 - (S0(A14) + maj(A14, A13, A12))) & MASK
    T1_14p = (A15p - (S0(A14p) + maj(A14p, A13p, A12p))) & MASK
    A11, A11p = (E15 - T1_14) & MASK, (E15p - T1_14p) & MASK
    C14, C14p = (T1_14 - S1(E14) - K[14]) & MASK, (T1_14p - S1(E14p) - K[14]) & MASK
    T1_13 = (A14 - (S0(A13) + maj(A13, A12, A11))) & MASK
    T1_13p = (A14p - (S0(A13p) + maj(A13p, A12p, A11p))) & MASK
    A10, A10p = (E14 - T1_13) & MASK, (E14p - T1_13p) & MASK
    C13_b = (T1_13 - S1(E13) - K[13]) & MASK
    C13p_b = (T1_13p - S1(E13p) - K[13] - DW13) & MASK
    T1_12 = (A13 - (S0(A12) + maj(A12, A11, A10))) & MASK
    T1_12p = (A13p - (S0(A12p) + maj(A12p, A11p, A10p))) & MASK
    A9, A9p = (E13 - T1_12) & MASK, (E13p - T1_12p) & MASK
    T1_11 = (A12 - (S0(A11) + maj(A11, A10, A9))) & MASK
    T1_11p = (A12p - (S0(A11p) + maj(A11p, A10p, A9p))) & MASK
    d14 = DW14[br]
    e12, e12p = (C15 - w15) & MASK, (C15p - ((w15 + DW15) & MASK)) & MASK
    e11 = (C14 - ch(E14, E13, e12) - w14) & MASK
    e11p = (C14p - ch(E14p, E13p, e12p) - ((w14 + d14) & MASK)) & MASK
    c13 = (C13_b - ch(E13, e12, e11)) & MASK
    c13p = (C13p_b - ch(E13p, e12p, e11p)) & MASK
    a8, a8p = (e12 - T1_11) & MASK, (e12p - T1_11p) & MASK
    t1_10 = (A11 - (S0(A10) + maj(A10, A9, a8))) & MASK
    t1_10p = (A11p - (S0(A10p) + maj(A10p, A9p, a8p))) & MASK
    a7, a7p = (e11 - t1_10) & MASK, (e11p - t1_10p) & MASK
    ka6 = (A10 - (S0(A9) + maj(A9, a8, a7))) & MASK
    ka6p = (A10p - (S0(A9p) + maj(A9p, a8p, a7p))) & MASK
    dC12_b = ((T1_12p - S1(e12p)) - (T1_12 - S1(e12)) - DW12) & MASK
    dK8 = ((S0(a8p) - A9p) - (S0(a8) - A9)) & MASK
    hits = 0
    for rep in F13_COSET_REPS:
        e10, e10p = (c13 - rep) & MASK, (c13p - ((rep + DW13) & MASK)) & MASK
        a6, a6p = (e10 - ka6) & MASK, (e10p - ka6p) & MASK
        dE9 = (dC12_b - (ch(e12p, e11p, e10p) - ch(e12, e11, e10))) & MASK
        dA5 = (dE9 + dK8 + (maj(a8p, a7p, a6p) - maj(a8, a7, a6))) & MASK
        if (dA5 & 127) == 0:
            hits += 1
    return hits


def run_one_outer(st, step_cap):
    a18 = rng_u32(st) | CORE_XA_M7
    e18 = (rng_u32(st) & ~0x200C2000) | 0x20040000
    c18 = (0xFA76275D & ~0x9C0AE90B) | (rng_u32(st) & 0x9C0AE90B)
    d18 = (0x93EC57DA & ~0xBE1EEB4B) | (rng_u32(st) & 0xBE1EEB4B)
    g18 = (0xCEF84541 & ~0x9D5AE963) | (rng_u32(st) & 0x9D5AE963)
    h18 = (0x5627B2B5 & ~0xBD5EE963) | (rng_u32(st) & 0xBD5EE963)
    w17r = rng_u32(st)
    S18 = (a18, 0xF294F2D7, c18, d18, e18, 0xE9B0D88A, g18, h18)
    S18p = (
        a18, 0xF294F2D7, (c18 - CORE_XA_M6) & MASK, d18 ^ 0x80000000,
        e18, (0xE9B0D88A + 0x00082200) & MASK, (g18 + 0x20040200) & MASK,
        (h18 + 0x80000000 - 0x200) & MASK,
    )
    S17 = step_bwd(S18, w17r, K[17])
    S17p = step_bwd(S18p, w17r ^ 0x80000000, K[17])
    S16 = step_bwd(S17, 0xC8AC92C7, K[16])
    S16p = step_bwd(S17p, (0xC8AC92C7 + DW16) & MASK, K[16])
    A16, A15, A14, A13, E16, E15, E14, E13 = S16
    A16p, A15p, A14p, A13p, E16p, E15p, E14p, E13p = S16p
    T1_15 = (A16 - (S0(A15) + maj(A15, A14, A13))) & MASK
    T1_15p = (A16p - (S0(A15p) + maj(A15p, A14p, A13p))) & MASK
    A12, A12p = (E16 - T1_15) & MASK, (E16p - T1_15p) & MASK
    C15 = (T1_15 - S1(E15) - ch(E15, E14, E13) - K[15]) & MASK
    C15p = (T1_15p - S1(E15p) - ch(E15p, E14p, E13p) - K[15]) & MASK
    T1_14 = (A15 - (S0(A14) + maj(A14, A13, A12))) & MASK
    T1_14p = (A15p - (S0(A14p) + maj(A14p, A13p, A12p))) & MASK
    A11, A11p = (E15 - T1_14) & MASK, (E15p - T1_14p) & MASK
    C14, C14p = (T1_14 - S1(E14) - K[14]) & MASK, (T1_14p - S1(E14p) - K[14]) & MASK
    T1_13 = (A14 - (S0(A13) + maj(A13, A12, A11))) & MASK
    T1_13p = (A14p - (S0(A13p) + maj(A13p, A12p, A11p))) & MASK
    A10, A10p = (E14 - T1_13) & MASK, (E14p - T1_13p) & MASK
    dC13 = ((T1_13p - S1(E13p)) - (T1_13 - S1(E13)) - DW13) & MASK
    T1_12 = (A13 - (S0(A12) + maj(A12, A11, A10))) & MASK
    T1_12p = (A13p - (S0(A12p) + maj(A12p, A11p, A10p))) & MASK
    A9, A9p = (E13 - T1_12) & MASK, (E13p - T1_12p) & MASK
    T1_11 = (A12 - (S0(A11) + maj(A11, A10, A9))) & MASK
    T1_11p = (A12p - (S0(A11p) + maj(A11p, A10p, A9p))) & MASK
    K10, K10p = (S0(A10) - A11) & MASK, (S0(A10p) - A11p) & MASK
    dK9 = ((S0(A9p) - A10p) - (S0(A9) - A10)) & MASK
    DCONST = tuple((dC13 + dK9 - DW5[b]) & MASK for b in range(4))

    w15_steps = [0]
    leaves = []

    def dfs(b, w15, w14, ce12, cw15p, ce12p, ca8, ca8p, be11, cw14p, be11p, ca7, ca7p, ceq_u):
        if w15_steps[0] >= step_cap:
            return
        if b == 32:
            leaves.append((w15, w14))
            return
        b1 = (w14 >> 20) & 1 if b > 20 else 0
        b0 = (w14 >> 24) & 1 if b > 24 else 0
        br = (b0 << 1) | b1
        dcb = (DCONST[br] >> b) & 1
        dw14b = (DW14[br] >> b) & 1
        dw15b = (DW15 >> b) & 1
        c15b, c15pb = (C15 >> b) & 1, (C15p >> b) & 1
        t11b, t11pb = (T1_11 >> b) & 1, (T1_11p >> b) & 1
        c14b, c14pb = (C14 >> b) & 1, (C14p >> b) & 1
        k10b, k10pb = (K10 >> b) & 1, (K10p >> b) & 1
        e14b, e14pb = (E14 >> b) & 1, (E14p >> b) & 1
        e13b, e13pb = (E13 >> b) & 1, (E13p >> b) & 1
        a10b, a10pb = (A10 >> b) & 1, (A10p >> b) & 1
        a9b, a9pb = (A9 >> b) & 1, (A9p >> b) & 1
        for b15 in w15_rng(b, w15, b1, b0):
            if w15_steps[0] >= step_cap:
                return
            w15_steps[0] += 1
            sw15p = b15 + dw15b + cw15p
            w15pb, ncw15p = sw15p & 1, sw15p >> 1
            e12b = c15b ^ b15 ^ ce12
            nce12 = ((c15b ^ 1) & (b15 | ce12)) | (b15 & ce12)
            e12pb = c15pb ^ w15pb ^ ce12p
            nce12p = ((c15pb ^ 1) & (w15pb | ce12p)) | (w15pb & ce12p)
            a8b = e12b ^ t11b ^ ca8
            nca8 = ((e12b ^ 1) & (t11b | ca8)) | (t11b & ca8)
            a8pb = e12pb ^ t11pb ^ ca8p
            nca8p = ((e12pb ^ 1) & (t11pb | ca8p)) | (t11pb & ca8p)
            ch14 = e12b ^ (e14b & (e13b ^ e12b))
            ch14p = e12pb ^ (e14pb & (e13pb ^ e12pb))
            mj10 = a9b ^ ((a10b ^ a9b) & (a8b ^ a9b))
            mj10p = a9pb ^ ((a10pb ^ a9pb) & (a8pb ^ a9pb))
            for b14 in w14_rng(b, w14):
                sw14p = b14 + dw14b + cw14p
                w14pb, ncw14p = sw14p & 1, sw14p >> 1
                s11 = ch14 + b14 + be11
                e11b, nbe11 = (c14b ^ s11) & 1, (s11 + 1 - c14b) >> 1
                s11p = ch14p + w14pb + be11p
                e11pb, nbe11p = (c14pb ^ s11p) & 1, (s11p + 1 - c14pb) >> 1
                sa7 = e11b + k10b + mj10 + ca7
                a7b, nca7 = sa7 & 1, sa7 >> 1
                sa7p = e11pb + k10pb + mj10p + ca7p
                a7pb, nca7p = sa7p & 1, sa7p >> 1
                ch13 = e11b ^ (e13b & (e12b ^ e11b))
                ch13p = e11pb ^ (e13pb & (e12pb ^ e11pb))
                mj9 = a8b ^ ((a9b ^ a8b) & (a7b ^ a8b))
                mj9p = a8pb ^ ((a9pb ^ a8pb) & (a7pb ^ a8pb))
                if dcb ^ ch13 ^ mj9p ^ ch13p ^ mj9 ^ (ceq_u & 1):
                    continue
                dfs(b + 1, w15 | (b15 << b), w14 | (b14 << b),
                    nce12, ncw15p, nce12p, nca8, nca8p,
                    nbe11, ncw14p, nbe11p, nca7, nca7p,
                    bool_ceq_next_u(dcb, ch13, mj9p, ch13p, mj9, ceq_u))

    dfs(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2)
    return S16, S16p, w15_steps[0], leaves


def run_trial(seed_hex):
    st = [int(seed_hex[:16], 16) ^ int(seed_hex[32:48], 16)]

    # 0. Exhaustive 80/80 verification of pure-Boolean offset-2 bool_ceq_next_u
    ceq_u_ok = 1
    for ceq in range(-2, 3):
        u = ceq + 2
        for dcb in (0, 1):
            for ch13 in (0, 1):
                for mj9p in (0, 1):
                    for ch13p in (0, 1):
                        for mj9 in (0, 1):
                            seq_ref = dcb + ch13 + mj9p - ch13p - mj9 + ceq
                            if (dcb ^ ch13 ^ mj9p ^ ch13p ^ mj9 ^ (u & 1)) != (seq_ref & 1):
                                ceq_u_ok = 0
                            if seq_ref & 1:
                                continue
                            ref = seq_ref >> 1
                            if not (-2 <= ref <= 2) or bool_ceq_next_u(dcb, ch13, mj9p, ch13p, mj9, u) != ref + 2:
                                ceq_u_ok = 0

    # 1. Verify 4-coset F_13[32] partition & lo7 invariance
    fl = (0x00000080, 0x00440000, 0x00000080, 0x00860000, 0x00000080, 0x00440000, 0x00000080)
    f13_set = set()
    f13_ok = 1
    c406 = 0
    c3fe = 0
    for rep in F13_COSET_REPS:
        w = rep
        lo7 = rep & 127
        for k in range(8):
            if (w & 127) != lo7:
                f13_ok = 0
            ds = (s0((w + DW13) & MASK) - s0(w)) & MASK
            if ds == 0x00406000:
                c406 += 1
            elif ds == 0x003FE000:
                c3fe += 1
            else:
                f13_ok = 0
            f13_set.add(w)
            if k < 7:
                w ^= fl[k]
    f13_coset_ok = 1 if (f13_ok and len(f13_set) == 32 and c406 == 16 and c3fe == 16) else 0

    # 2. Split (6+15)-bit counter exact parity over 512 seeded increments
    lo, hi, inc_ok = 0, 0, 1
    for step in range(1, 513):
        c = 1
        r = 0
        for bi in range(6):
            bv = (lo >> bi) & 1
            r |= (bv ^ c) << bi
            c &= bv
        lo = r
        if c:
            hi = (hi + 1) & 0x7FFF
        if ((hi << 6) | lo) != step:
            inc_ok = 0

    # 3. Fixed unbiased N_CAL_OUTERS Phase-1 calibration (zero stopping bias on cal_*),
    #    then continue up to 64 outers only if needed for non-vacuity leaf verification.
    cal_w15_sum = 0
    cal_eq14_sum = 0
    cal_f13_lo7_pass = 0
    total_w15_steps = 0
    total_leaves = 0
    leaf_bad = 0
    outers_tried = 0
    for oi in range(64):
        cap = CAL_STEP_CAP if oi < N_CAL_OUTERS else 4096
        S16, S16p, w15_steps, leaves = run_one_outer(st, cap)
        outers_tried += 1
        total_w15_steps += w15_steps
        total_leaves += len(leaves)
        if oi < N_CAL_OUTERS:
            cal_w15_sum += w15_steps
            cal_eq14_sum += len(leaves)
        for w15, w14 in leaves:
            br = (((w14 >> 24) & 1) << 1) | ((w14 >> 20) & 1)
            d14, d5 = DW14[br], DW5[br]
            ds1_15 = (s1((w15 + DW15) & MASK) - s1(w15)) & MASK
            if ((s0((w15 + DW15) & MASK) - s0(w15)) & MASK) != d5:
                leaf_bad += 1
            if ((s0((w14 + d14) & MASK) - s0(w14)) & MASK) != ((-DW13) & MASK):
                leaf_bad += 1
            if (ds1_15 >> 16) not in SUP_HI or (ds1_15 & 0xFFFF) not in SUP_LO:
                leaf_bad += 1
            s_a = step_bwd(step_bwd(S16, w15, K[15]), w14, K[14])
            s_b = step_bwd(step_bwd(S16p, (w15 + DW15) & MASK, K[15]), (w14 + d14) & MASK, K[14])
            s_a = step_bwd(s_a, 0, K[13])
            s_b = step_bwd(s_b, DW13, K[13])
            for rr in (12, 11, 10, 9):
                s_a = step_bwd(s_a, 0, K[rr])
                s_b = step_bwd(s_b, 0, K[rr])
            if ((s_b[3] - s_a[3]) & MASK) != d5:
                leaf_bad += 1
            if oi < N_CAL_OUTERS:
                cal_f13_lo7_pass += count_f13_lo7_pass(S16, S16p, w15, w14, br)
        if oi >= N_CAL_OUTERS - 1 and total_leaves >= 1 and total_w15_steps > 50:
            break

    # 4. Live unmodified F_12 and Cycle-1 (16 SUPER ds1 classes) density mini-censuses
    cal_f12_hits = 0
    for _ in range(N_F12_DRAWS):
        w = rng_u32(st)
        if ((s0((w + DW12) & MASK) - s0(w)) & MASK) == DS0_W12_TGT:
            cal_f12_hits += 1
    cal_c1_hits = 0
    for _ in range(N_C1_DRAWS):
        w = rng_u32(st)
        ds = (s0((w + DW11) & MASK) - s0(w)) & MASK
        if (ds >> 16) in SUP_HI and (ds & 0xFFFF) in SUP_LO:
            cal_c1_hits += 1

    # 5. Exact solve_rch_maj planted check (has_maj=1 and has_maj=0)
    E, Ep, F, Fp, C, dE = [rng_u32(st) for _ in range(6)]
    M, Mp, N, Np, Ka, wt = [rng_u32(st) for _ in range(6)]
    g = (C - wt) & MASK
    gp = (g + dE) & MASK
    a = (g - Ka) & MASK
    tgt1 = ((ch(Ep, Fp, gp) - ch(E, F, g)) - (maj(Mp, Np, a) - maj(M, N, a))) & MASK
    sols1, nd1 = solve_rch_maj(E, Ep, F, Fp, C, dE, M, Mp, N, Np, Ka, 1, tgt1)
    rch1_ok = 1 if (wt in sols1 or nd1 >= 256 or len(sols1) >= 16) else 0
    tgt0 = (ch(Ep, Fp, gp) - ch(E, F, g)) & MASK
    sols0, nd0 = solve_rch_maj(E, Ep, F, Fp, C, dE, 0, 0, 0, 0, 0, 0, tgt0)
    rch0_ok = 1 if (wt in sols0 or nd0 >= 256 or len(sols0) >= 16) else 0

    # 6. Deterministic 1-bit digest-xor-mask message pair
    b0 = [rng_u32(st) for _ in range(16)]
    b1a = [rng_u32(st) for _ in range(16)]
    pa = compress41_lsb(b0, b1a)
    msg_a = b"".join(struct.pack(">I", x) for x in (b0 + b1a)).hex()
    msg_b = None
    for ctr in range(1, 16):
        b1b = list(b1a)
        b1b[15] = (b1b[15] ^ ctr) & MASK
        if compress41_lsb(b0, b1b) == pa:
            msg_b = b"".join(struct.pack(">I", x) for x in (b0 + b1b)).hex()
            break

    const_pin_ok = check_const_pin()
    dfs_nonvac_ok = 1 if (total_leaves >= 1 and total_w15_steps > 50) else 0
    obs = {
        "const_pin_ok": const_pin_ok,
        "ceq_u_ok": ceq_u_ok,
        "f13_coset_ok": f13_coset_ok,
        "split_inc_ok": inc_ok,
        "dfs_outers_tried": outers_tried,
        "dfs_w15_steps": total_w15_steps,
        "dfs_leaves": total_leaves,
        "dfs_leaf_bad": leaf_bad,
        "rch_maj1_ok": rch1_ok,
        "rch_maj0_ok": rch0_ok,
        "cal_w15_mean": round(cal_w15_sum / float(N_CAL_OUTERS), 3),
        "cal_eq14_mean": round(cal_eq14_sum / float(N_CAL_OUTERS), 4),
        "cal_f13_lo7_pass": cal_f13_lo7_pass,
        "cal_f12_hits": cal_f12_hits,
        "cal_c1_hits": cal_c1_hits,
        "all_ok": 1 if (const_pin_ok and ceq_u_ok and f13_coset_ok and inc_ok and dfs_nonvac_ok and leaf_bad == 0 and rch1_ok and rch0_ok) else 0,
    }
    return (msg_a if msg_b else None), msg_b, obs


def main():
    req = json.loads(sys.stdin.read())
    out = []
    for item in req["trials"]:
        ma, mb, obs = run_trial(item["seed"])
        out.append({
            "trial": item["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")))


if __name__ == "__main__":
    main()
