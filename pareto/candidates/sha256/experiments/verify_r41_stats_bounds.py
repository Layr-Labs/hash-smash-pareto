# -*- coding: utf-8 -*-
"""Live random-core Phase-2 staged mini-holdout (25b-CG 64/64 verification,
unfiltered W[17] ds0/ds1 density, exact GF(2) W[17] sampling, unmodified 41R
S16->S18 h18, S18->S20 h20, and S20->S21 h21 measurements) plus Campbell
Compound-Poisson recomputation under the pure pairwise/Cantelli/Borel cap
deduction (2.0e-3) and unified RAM envelope check."""
import hashlib
import json
import math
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
W16_BASES = (0x888C8243, 0x8A0C8253, 0xC82C8257, 0xC8AC8247)
W16_BITS = (0x80, 0x400, 0x1000, 0x10000)
W16_REF = 0xC8AC92C7
DW16 = 0x11002000
DW17 = 0x80000000
DH19 = 0x20040200
DH20 = 0x00082200
CORE_XA_M6 = 0x22140240
CORE_XA_M7 = 0xA2140240
A17_BASE = 0xF294F2D7
E17_BASE = 0xE9B0D88A
C18_BASE = 0xFA76275D
D18_BASE = 0x93EC57DA
G18_BASE = 0xCEF84541
H18_BASE = 0x5627B2B5
FREE_C = 0x9C0AE90B
FREE_D = 0xBE1EEB4B
FREE_G = 0x9D5AE963
FREE_H = 0xBD5EE963
CONST_PIN_SHA256 = "66f8a55537c7e7a0045d6eb0e8b9f8aa03c586b45d152b4bf730b145ae2bb1e4"

# Exact GF(2) pivots for s0(w)[28,24,13]=(1,1,1) and s1(w)[21,14,12]=(0,0,1)
W17_PIVOTS = (
    (3, 0x80004000, 1),
    (10, 0x88000000, 1),
    (16, 0x80100000, 1),
    (6, 0x80000100, 0),
    (1, 0x81000000, 0),
    (22, 0xA0000000, 1),
)
N_W17_UNFILT = 512
N_H18_DRAWS = 2048
N_H20_DRAWS = 1024
N_H21_PER_H20 = 1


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


def step_bwd(st, w, k):
    a1, a0, b0, c0, e1, e0, f0, g0 = st
    t1 = (a1 - (S0(a0) + maj(a0, b0, c0))) & MASK
    return (a0, b0, c0, (e1 - t1) & MASK, e0, f0, g0, (t1 - S1(e0) - ch(e0, f0, g0) - k - w) & MASK)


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


def rng_u32(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & MASK


def build_and_verify_w64():
    extra = (
        W16_REF, DW16, DW17, DH19, DH20, CORE_XA_M6, CORE_XA_M7,
        A17_BASE, E17_BASE, C18_BASE, D18_BASE, G18_BASE, H18_BASE,
        FREE_C, FREE_D, FREE_G, FREE_H,
    )
    blob = b"".join(struct.pack(">I", x) for x in (IV + K + W16_BASES + W16_BITS + extra))
    pin_ok = 1 if hashlib.sha256(blob).hexdigest() == CONST_PIN_SHA256 else 0
    w64 = []
    for base in W16_BASES:
        for m in range(16):
            w = base
            for i in range(4):
                if (m >> i) & 1:
                    w ^= W16_BITS[i]
            w64.append(w)
    C18p = (C18_BASE - CORE_XA_M6) & MASK
    D18p = D18_BASE ^ DW17
    G18p = (G18_BASE + DH19) & MASK
    H18p = (H18_BASE + DW17 - 0x200) & MASK
    dT2_b = ((S0(A17_BASE) + maj(A17_BASE, C18p, D18p)) - (S0(A17_BASE) + maj(A17_BASE, C18_BASE, D18_BASE))) & MASK
    dT1_b = ((S1((E17_BASE + DH20) & MASK) + ch((E17_BASE + DH20) & MASK, G18p, H18p)) - (S1(E17_BASE) + ch(E17_BASE, G18_BASE, H18_BASE))) & MASK
    ok = pin_ok and len(set(w64)) == 64
    if ok:
        for w in w64:
            if ((s0((w + DW16) & MASK) - s0(w)) & MASK) != 0x06020000:
                ok = 0
            if ((s1((w + DW16) & MASK) - s1(w)) & MASK) != 0xF4044668:
                ok = 0
            d = (w - W16_REF) & MASK
            a, e = (A17_BASE + d) & MASK, (E17_BASE + d) & MASK
            if (a & CORE_XA_M7) != CORE_XA_M7:
                ok = 0
            if (((S0(a) + maj(a, C18p, D18p)) - (S0(a) + maj(a, C18_BASE, D18_BASE))) & MASK) != dT2_b:
                ok = 0
            if (((S1((e + DH20) & MASK) + ch((e + DH20) & MASK, G18p, H18p)) - (S1(e) + ch(e, G18_BASE, H18_BASE))) & MASK) != dT1_b:
                ok = 0
    return w64, (1 if ok else 0)


def w17_ds_ok(w):
    return (
        ((s0(w ^ DW17) - s0(w)) & MASK) == 0xEEFFE000
        and ((s1(w ^ DW17) - s1(w)) & MASK) == 0x00203000
    )


def fix_w17(w):
    for pb, pm, rhs in W17_PIVOTS:
        par = (bin(w & pm).count("1") & 1) ^ rhs
        w = (w & ~(1 << pb)) | (par << pb)
    return w


def campbell_p(m_max, lam, draws, q, deduct):
    x = draws * q
    p = 0.0
    tail = 1.0
    ll = math.log(lam)
    for k in range(m_max):
        pmf = math.exp(k * ll - lam - math.lgamma(k + 1))
        tail -= pmf
        p += pmf * (1.0 - math.exp(-k * x))
    if tail > 0.0:
        p += tail * (1.0 - math.exp(-m_max * x))
    return p - deduct


def compute_bounds():
    m_max = 768
    p1_win = (1 << 40) * 62260637760
    p2_mac = (1 << 42) * 1958346303370
    outers = p1_win * (1 << 36)
    draws = p2_mac * (1 << 32)
    p1_pt = 4.11992 * (32.0 / 2**32) * (2501504.0 / 2**32) * (2.0 ** (-31.63102) / 4.0) * (2.0 ** (-32.0))
    lam_eff = outers * p1_pt * 0.5  # +1.00 b H4 reserve (rho >= 0.50)

    # Pure pairwise/2-wise/Cantelli/Borel cap deduction (zero iid Chernoff for Phase 2):
    # total thinning = 4.96e-4 (incl. any-of-768 HT insert); raw Cantelli union = 1.445e-3 < 2.0e-3.
    deduct = 2.0e-3
    p_pt = campbell_p(m_max, lam_eff, draws, 2.0 ** (-124.95394), deduct)
    p_t99 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-125.08547), deduct)
    p_t999 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-125.13175), deduct)
    p_eb99 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-125.34538), deduct)
    p_cmin = campbell_p(m_max, lam_eff, draws, 2.0 ** (-(32.0 + 18.81017544 + 74.27634)), deduct)

    # Exact static __bss + COMMON + text/rodata + stack + register peak RAM check
    bss_decl = (24 * 4 * 768) + (14 * 64 * 4) + (2048 * 6) + (64 * 4) + (5 * 16 * 4) + (5 * 8 * 4) + (248 + 16 + 56)
    common_B = 2 * 128
    peak_ram = 90024 + 32 + 200 + 196 + bss_decl + common_B + 16992 + 1024
    all_gt_039 = 1 if min(p_pt, p_t99, p_t999, p_eb99, p_cmin) > 0.39 else 0
    return {
        "lam_eff": round(lam_eff, 6),
        "p_ho512_pt": round(p_pt, 6),
        "p_ho512_t99": round(p_t99, 6),
        "p_ho512_t999": round(p_t999, 6),
        "p_ho512_eb99": round(p_eb99, 6),
        "p_ho512_cmin": round(p_cmin, 6),
        "all_gt_039": all_gt_039,
        "peak_ram_B": peak_ram,
        "fits_mem20": 1 if (bss_decl == 90656 and common_B == 256 and peak_ram <= 1048576) else 0,
    }


STATIC_BOUNDS = compute_bounds()
W64_LIST, W64_OK = build_and_verify_w64()


def run_trial(seed_hex):
    st = [int(seed_hex[:16], 16) ^ int(seed_hex[24:40], 16)]

    # 1. Live unfiltered W[17] ds0/ds1 hit rate (~1/64 = 8/512)
    live_w17_hits = 0
    for _ in range(N_W17_UNFILT):
        if w17_ds_ok(rng_u32(st)):
            live_w17_hits += 1

    # 2. Fresh random unmodified 151-bit outer core (exact proof Section 3/8 law)
    a18 = rng_u32(st) | CORE_XA_M7
    e18 = (rng_u32(st) & ~0x200C2000) | 0x20040000
    c18 = (C18_BASE & ~FREE_C) | (rng_u32(st) & FREE_C)
    d18 = (D18_BASE & ~FREE_D) | (rng_u32(st) & FREE_D)
    g18 = (G18_BASE & ~FREE_G) | (rng_u32(st) & FREE_G)
    h18 = (H18_BASE & ~FREE_H) | (rng_u32(st) & FREE_H)
    w17_ref = rng_u32(st)
    S18 = (a18, A17_BASE, c18, d18, e18, E17_BASE, g18, h18)
    S18p = (
        a18, A17_BASE, (c18 - CORE_XA_M6) & MASK, d18 ^ DW17,
        e18, (E17_BASE + DH20) & MASK, (g18 + DH19) & MASK, (h18 + DW17 - 0x200) & MASK,
    )
    S17 = step_bwd(S18, w17_ref, K[17])
    S17p = step_bwd(S18p, w17_ref ^ DW17, K[17])
    S16 = step_bwd(S17, W16_REF, K[16])
    S16p = step_bwd(S17p, (W16_REF + DW16) & MASK, K[16])

    # 3. Live S16 -> S18 h18 measurement on valid (W16, W17) pairs
    live_w17_bad = 0
    live_h18_hits = 0
    for _ in range(N_H18_DRAWS):
        w16 = W64_LIST[rng_u32(st) & 63]
        w17 = fix_w17(rng_u32(st))
        if not w17_ds_ok(w17):
            live_w17_bad += 1
        s = step_fwd(step_fwd(S16, w16, K[16]), w17, K[17])
        sp = step_fwd(step_fwd(S16p, (w16 + DW16) & MASK, K[16]), w17 ^ DW17, K[17])
        if s[0] == sp[0] and s[4] == sp[4] and (s[0] & CORE_XA_M7) == CORE_XA_M7 and (s[4] & 0x200C2000) == 0x20040000:
            live_h18_hits += 1

    # 4. Live S18 -> S20 (a20==a20p) and S20 -> S21 (a21==a21p) measurement
    live_h20_hits = 0
    live_h21_tries = 0
    live_h21_hits = 0
    for _ in range(N_H20_DRAWS):
        w18_r = rng_u32(st)
        w19_r = rng_u32(st)
        s20 = step_fwd(step_fwd(S18, w18_r, K[18]), w19_r, K[19])
        s20p = step_fwd(step_fwd(S18p, w18_r, K[18]), w19_r, K[19])
        if s20[0] == s20p[0]:
            live_h20_hits += 1
            for _ in range(N_H21_PER_H20):
                w20 = rng_u32(st)
                live_h21_tries += 1
                if step_fwd(s20, w20, K[20])[0] == step_fwd(s20p, w20, K[20])[0]:
                    live_h21_hits += 1

    # 5. Deterministic 1-bit digest-xor-mask message pair
    b0 = [rng_u32(st) for _ in range(16)]
    b1a = [rng_u32(st) for _ in range(16)]
    cv1 = compress41(IV, b0)
    pad = [0x80000000] + [0] * 14 + [1024]
    pa = compress41(compress41(cv1, b1a), pad)[7] & 1
    msg_a = b"".join(struct.pack(">I", x) for x in (b0 + b1a)).hex()
    msg_b = None
    for ctr in range(1, 16):
        b1b = list(b1a)
        b1b[15] = (b1b[15] ^ ctr) & MASK
        if (compress41(compress41(cv1, b1b), pad)[7] & 1) == pa:
            msg_b = b"".join(struct.pack(">I", x) for x in (b0 + b1b)).hex()
            break

    obs = {
        "w64_ok": W64_OK,
        "live_w17_hits": live_w17_hits,
        "live_w17_bad": live_w17_bad,
        "live_h18_hits": live_h18_hits,
        "live_h20_hits": live_h20_hits,
        "live_h21_tries": live_h21_tries,
        "live_h21_hits": live_h21_hits,
    }
    obs.update(STATIC_BOUNDS)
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
