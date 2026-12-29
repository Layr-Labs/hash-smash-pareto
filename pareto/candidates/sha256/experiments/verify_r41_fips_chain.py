# -*- coding: utf-8 -*-
"""Deterministic verification of unmodified 41-round FIPS-180-4 SHA-256 chain
for SHA-256 r=41 R7 sign-flipped path (DW16=0xeeffe000, DW15=0x09fe0000,
DW14_B0=0x7eabbe80, DW13=0x20c810a2, DW12 in {0xffdfd000, 0xffe05000,
0xffe03000, 0xffdfb000}, DW11=0x0c03b9a8, DW6=0, DW5=-DW14):
  - Fixed 41R 2-block KAT
  - dW[6]=0 S5->S7->S8 dE3==0 identity & CV1->S5->S7 back-solve
  - b7 mk_s18 S18->S19 deterministic transition (opposite-sign r=19 carry cancel)
  - All 4 DW12 quiet-tail schedule verifications (W[16,17,19..25,26,27..40])
  - Live F4 W[5] conditional uniformity & independence (256 random CV1/trial)
  - Live 8-bit digest-xor-mask colliding pair."""
import hashlib
import json
import struct
import sys

MASK = 0xFFFFFFFF
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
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
DW17 = 0x80000000
DW16 = 0xEEFFE000
DW15 = 0x09FE0000
DW13 = 0x20C810A2
DW11 = 0x0C03B9A8
DW12_4 = (0xFFDFD000, 0xFFE05000, 0xFFE03000, 0xFFDFB000)
BWL5 = (0x3A09687C, 0x55555555, 0xA73CBF81, 0x300684ED, 0xE3AF1660, 0xCE929A26,
        0x8DF3F981, 0x4A4E6110, 0x8F387479, 0x79FF8282, 0x956A1434)
BWR5 = (0xBB5DA9FC, 0x55555555, 0xCB8D7AB4, 0x6F071CD0, 0x3B1EF8F0, 0x8E911667,
        0x99F7B329, 0x4A2E3110, 0xB000851B, 0xF8AB4102, 0x9F681434)
F13_REPS = (0x8FBC7C78, 0x8F387C78, 0x0F3A7870, 0x0FBE7870)
IMG_TGT = (0xFFDFD000, 0xFFE05000, 0xFFE03000, 0xFFDFB000)
DS0_W12_TGT = 0xF3FC4658
B7_RW16 = 0xFD0C39AD
B7_A18 = 0xAADF6EC0
B7_E18 = 0x2A375B9E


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


def step_fwd(st, w, k):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ch(e, f, g) + k + w) & MASK
    t2 = (S0(a) + maj(a, b, c)) & MASK
    return ((t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g)


def compress41(cv, blk):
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


def digest_2blk_r41(b0, b1):
    cv1 = compress41(IV, b0)
    cv2 = compress41(cv1, b1)
    pad = [0x80000000] + [0] * 14 + [1024]
    return compress41(cv2, pad)


def rng_u32(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & MASK


def run_trial(seed_hex):
    st = [int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8], "big")]

    # 1. Fixed FIPS-180-4 41R 2-block KAT
    tb0 = [(0x11111111 * (i + 1)) & MASK for i in range(16)]
    tb1 = [(0x01020304 + i) & MASK for i in range(16)]
    td = digest_2blk_r41(tb0, tb1)
    fips_kat_ok = 1 if (td[0] == 0xB185CBEA and td[1] == 0xEBAA49E5 and td[7] == 0xDC5B686A) else 0

    # 2. Sign-flipped dW[6]=0 S5->S7->S8 dE3==0 identity & CV1->S5->S7 back-solve
    d5 = 0x81544180
    s5 = tuple(rng_u32(st) for _ in range(8))
    w5, w6, w7, dw7 = rng_u32(st), rng_u32(st), rng_u32(st), rng_u32(st)
    s6 = step_fwd(s5, w5, K[5])
    s6p = step_fwd(s5, (w5 + d5) & MASK, K[5])
    s7 = step_fwd(s6, w6, K[6])
    s7p = step_fwd(s6p, w6, K[6])
    s8 = step_fwd(s7, w7, K[7])
    s8p = step_fwd(s7p, (w7 + dw7) & MASK, K[7])
    a7, a6, a5, a4, e7, e6, e5, e4 = s7
    a7p, a6p, a5p, a4p, e7p, e6p, e5p, e4p = s7p
    de3_lhs = (ch(e6p, e5, e4) - ch(e6, e5, e4)) & MASK
    de3_rhs = ((e7p - e7) - (S1(e6p) - S1(e6))) & MASK
    s5_s8_dw6_ok = 1 if (de3_lhs == de3_rhs and a5 == a5p and a4 == a4p and e5 == e5p and e4 == e4p) else 0

    t1_6 = (a7 - (S0(a6) + maj(a6, a5, a4))) & MASK
    a3 = (e7 - t1_6) & MASK
    t1_5 = (a6 - (S0(a5) + maj(a5, a4, a3))) & MASK
    a2 = (e6 - t1_5) & MASK
    a1 = (S0(a4) + maj(a4, a3, a2) - (a5 - e5)) & MASK
    a0 = (S0(a3) + maj(a3, a2, a1) - (a4 - e4)) & MASK
    cv1_syn = (a0,) + tuple(rng_u32(st) for _ in range(7))
    A0, B0, C0, D0, E0, F0, G0, H0 = cv1_syn
    E3 = (a3 + B0 - (S0(a2) + maj(a2, a1, A0))) & MASK
    E2 = (a2 + C0 - (S0(a1) + maj(a1, A0, B0))) & MASK
    E1 = (a1 + D0 - (S0(A0) + maj(A0, B0, C0))) & MASK
    bw = [
        ((E1 - D0) - H0 - S1(E0) - ch(E0, F0, G0) - K[0]) & MASK,
        ((E2 - C0) - G0 - S1(E1) - ch(E1, E0, F0) - K[1]) & MASK,
        ((E3 - B0) - F0 - S1(E2) - ch(E2, E1, E0) - K[2]) & MASK,
        ((e4 - A0) - E0 - S1(E3) - ch(E3, E2, E1) - K[3]) & MASK,
        ((e5 - a1) - E1 - S1(e4) - ch(e4, E3, E2) - K[4]) & MASK,
        (t1_5 - S1(e5) - ch(e5, e4, E3) - K[5] - E2) & MASK,
        (t1_6 - S1(e6) - ch(e6, e5, e4) - K[6] - E3) & MASK,
        w7,
    ]
    bwp = bw[:5] + [(bw[5] + d5) & MASK, bw[6], (w7 + dw7) & MASK]
    ts, tsp = cv1_syn, cv1_syn
    for r in range(8):
        ts = step_fwd(ts, bw[r], K[r])
        tsp = step_fwd(tsp, bwp[r], K[r])
    backsolve_s5_ok = 1 if (ts == s8 and tsp == s8p) else 0

    # 3. Sign-flipped b7 mk_s18 S18->S19 & opposite-sign r=19 carry check (2/64 vs 1/64)
    u = [rng_u32(st) for _ in range(6)]
    A16 = (u[0] & (~(0xA2140240 | 0x58A91495) & MASK)) | (0xA2140240 | 0x50081084)
    db = u[1] & (~0x22140240 & MASK)
    gb = u[2] & (~(0x00082200 | 0x50A11494) & MASK)
    hb = u[3] & (~0x20040200 & MASK)
    er14 = u[4] | 0x40000200
    S18 = (B7_A18, A16, db | 0x02000040, u[5], B7_E18, gb | (0x00000200 | 0x40001084), hb | 0x20040200, (er14 + 0x7FFFFE00) & MASK)
    S18p = (B7_A18, A16, db | 0x20140200, u[5] ^ DW17, B7_E18, gb | (0x00082000 | 0x40001084), hb, er14)
    w18 = rng_u32(st)
    S19 = step_fwd(S18, w18, K[18])
    S19p = step_fwd(S18p, w18, K[18])
    s19_det_ok = 1 if (((S19[0] - S19p[0]) & MASK) == DW17 and S19[4] == S19p[4]) else 0

    s26 = tuple(rng_u32(st) for _ in range(8))
    s26p = s26[:7] + (s26[7] ^ DW17,)
    w26 = rng_u32(st)
    s27 = step_fwd(s26, w26, K[26])
    s27p = step_fwd(s26p, w26 ^ DW17, K[26])
    s27_cancel_ok = 1 if s27 == s27p else 0
    qt, qtp = s27, s27p
    for r in range(27, 41):
        wr = rng_u32(st)
        qt = step_fwd(qt, wr, K[r])
        qtp = step_fwd(qtp, wr, K[r])
    s41_quiet_ok = 1 if qt == qtp else 0

    # 3b. All 4 DW12 schedule quiet-tail verification
    dw12_sched_ok = 0
    for di, dw12 in enumerate(DW12_4):
        m1 = [rng_u32(st) for _ in range(5)] + list(BWL5)
        m1p = list(m1[:5]) + list(BWR5)
        while True:
            w12 = rng_u32(st)
            if ((s0((w12 + dw12) & MASK) - s0(w12)) & MASK) == DS0_W12_TGT:
                break
        m1[12], m1p[12] = w12, (w12 + dw12) & MASK
        m1[13], m1p[13] = F13_REPS[di], (F13_REPS[di] + DW13) & MASK
        while True:
            w17 = rng_u32(st)
            if ((s0(w17 ^ DW17) - s0(w17)) & MASK) == ((-DW16) & MASK) and ((s1(w17 ^ DW17) - s1(w17)) & MASK) == ((-dw12) & MASK):
                break
        m1[1] = m1p[1] = (w17 - s1(m1[15]) - m1[10] - s0(m1[2])) & MASK
        m1[0] = m1p[0] = (B7_RW16 - s1(m1[14]) - m1[9] - s0(m1[1])) & MASK
        while True:
            m1[4] = m1p[4] = rng_u32(st)
            wl, wr = list(m1), list(m1p)
            for t in range(16, 41):
                wl.append((s1(wl[t - 2]) + wl[t - 7] + s0(wl[t - 15]) + wl[t - 16]) & MASK)
                wr.append((s1(wr[t - 2]) + wr[t - 7] + s0(wr[t - 15]) + wr[t - 16]) & MASK)
            if ((s1(wl[26] ^ DW17) - s1(wl[26])) & MASK) == IMG_TGT[di]:
                break
        if (
            ((wr[16] - wl[16]) & MASK) == DW16
            and ((wr[17] - wl[17]) & MASK) == DW17
            and wr[19] == wl[19]
            and ((wr[26] - wl[26]) & MASK) == DW17
            and all(wl[t] == wr[t] for t in range(20, 26))
            and all(wl[t] == wr[t] for t in range(27, 41))
        ):
            dw12_sched_ok += 1

    # 3c. Live F4 check: W[5] back-solve conditional uniformity & independence
    w5_match_n = 256
    w5_bs_bad = 0
    w5_pop_sum = 0
    w5_lo8_set = set()
    w5_xor_ones = 0
    ext_par_bit = rng_u32(st) & 1
    for _ in range(w5_match_n):
        c1 = (a0,) + tuple(rng_u32(st) for _ in range(7))
        cA0, cB0, cC0, cD0, cE0, cF0, cG0, cH0 = c1
        tE3 = (a3 + cB0 - (S0(a2) + maj(a2, a1, cA0))) & MASK
        tE2 = (a2 + cC0 - (S0(a1) + maj(a1, cA0, cB0))) & MASK
        tE1 = (a1 + cD0 - (S0(cA0) + maj(cA0, cB0, cC0))) & MASK
        tw = [
            ((tE1 - cD0) - cH0 - S1(cE0) - ch(cE0, cF0, cG0) - K[0]) & MASK,
            ((tE2 - cC0) - cG0 - S1(tE1) - ch(tE1, cE0, cF0) - K[1]) & MASK,
            ((tE3 - cB0) - cF0 - S1(tE2) - ch(tE2, tE1, cE0) - K[2]) & MASK,
            ((e4 - cA0) - cE0 - S1(tE3) - ch(tE3, tE2, tE1) - K[3]) & MASK,
            ((e5 - a1) - tE1 - S1(e4) - ch(e4, tE3, tE2) - K[4]) & MASK,
            (t1_5 - S1(e5) - ch(e5, e4, tE3) - K[5] - tE2) & MASK,
            (t1_6 - S1(e6) - ch(e6, e5, e4) - K[6] - tE3) & MASK,
            w7,
        ]
        twp = tw[:5] + [(tw[5] + d5) & MASK, tw[6], (w7 + dw7) & MASK]
        x_s, x_sp = c1, c1
        for r in range(8):
            x_s = step_fwd(x_s, tw[r], K[r])
            x_sp = step_fwd(x_sp, twp[r], K[r])
        if x_s != s8 or x_sp != s8p:
            w5_bs_bad += 1
        w5v = tw[5]
        w5_pop_sum += bin(w5v).count("1")
        w5_lo8_set.add(w5v & 0xFF)
        if (((w5v >> 16) ^ (cH0 >> 16) ^ ext_par_bit) & 1):
            w5_xor_ones += 1

    # 4. Seeded distinct 128-byte 2-block pair hitting 8-bit digest-xor-mask
    b0 = [rng_u32(st) for _ in range(16)]
    b1_base = [rng_u32(st) for _ in range(16)]
    cv1 = compress41(IV, b0)
    pad = [0x80000000] + [0] * 14 + [1024]
    seen = {}
    msg_a = None
    msg_b = None
    draws = 0
    for ctr in range(64):
        draws += 1
        b1 = list(b1_base)
        b1[15] = (b1[15] ^ ctr) & MASK
        d = compress41(compress41(cv1, b1), pad)
        key = d[7] & 0xFF
        if key in seen and seen[key] != b1:
            b1_a = seen[key]
            msg_a = b"".join(struct.pack(">I", x) for x in (b0 + b1_a)).hex()
            msg_b = b"".join(struct.pack(">I", x) for x in (b0 + b1)).hex()
            break
        seen[key] = b1

    obs = {
        "fips_kat_ok": fips_kat_ok,
        "s5_s8_dw6_ok": s5_s8_dw6_ok,
        "backsolve_s5_ok": backsolve_s5_ok,
        "s19_det_ok": s19_det_ok,
        "s27_cancel_ok": s27_cancel_ok,
        "s41_quiet_ok": s41_quiet_ok,
        "dw12_sched_ok": dw12_sched_ok,
        "w5_match_n": w5_match_n,
        "w5_bs_bad": w5_bs_bad,
        "w5_bit_mean": round(w5_pop_sum / float(w5_match_n), 4),
        "w5_lo8_uniq": len(w5_lo8_set),
        "w5_indep_frac": round(w5_xor_ones / float(w5_match_n), 4),
        "mask_bits": 8,
        "draws_used": draws,
        "mask_hit_ok": 1 if msg_a is not None else 0,
    }
    return msg_a, msg_b, obs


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
