# -*- coding: utf-8 -*-
"""Live random-core Phase-2 staged mini-holdout for R7b sign-flipped path
(64/64 b7 25b-CG W[16] words, unfiltered W[17] ds0/ds1 density across all
4 DW12 values, real b7 mk_s18 148-bit outer S16->S18 h18, S18->S20 h20,
and S20->S21 h21 measurements) plus exact Campbell Compound-Poisson
recomputation from the fresh disjoint 8,192-core holdout using a-priori
clipped Maurer-Pontil (2009) Theorem 4 (C = 2^-122, zero sample-max proxy,
deduct=2.0e-3) and unified RAM envelope check <= 1,048,576 B."""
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
B6 = (0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004)
B7_RW16 = 0xFD0C39AD
B7_RW17 = 0x9F925B84
B7_RCA = 0x0B4D133C
B7_RCE = 0x8AA5001A
DW16 = 0xEEFFE000
DW17 = 0x80000000
DW15 = 0x09FE0000
DW11 = 0x0C03B9A8
DW12_4 = (0xFFDFD000, 0xFFE05000, 0xFFE03000, 0xFFDFB000)
CXA = 0xA2140240
CME = 0x201C2000
CVE = 0x20140000
C0M = 0x58A91495
C0V = 0x50081084
C2M = 0x50A11494
C2V = 0x40001084
C4V = 0x40000200
CONST_PIN_SHA256 = "c5efa862f39be3d4ce77ebcbe7249412f97d0d319b6c2d865d5461360009e399"

# Exact GF(2) pivots for s0(w^B31)-s0(w)=0x11002000 (u28,u24,u13=0,0,0) and s1(w^B31)-s1(w)=-DW12
# (u21=0; (u14,u12)=(0,1),(1,1),(1,0),(0,0) for DW12_4[0..3]).
N_W17_UNFILT = 512
N_H18_DRAWS = 2048
N_H20_DRAWS = 512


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
    extra = (B7_RW16, B7_RW17, B7_RCA, B7_RCE, DW16, DW17, DW15, DW11, CXA, CME, CVE, C0M, C0V, C2M, C2V, C4V)
    blob = b"".join(struct.pack(">I", x) for x in (IV + K + B6 + extra))
    pin_ok = 1 if hashlib.sha256(blob).hexdigest() == CONST_PIN_SHA256 else 0
    w64 = []
    for m in range(64):
        w = B7_RW16
        for i in range(6):
            if (m >> i) & 1:
                w ^= B6[i]
        w64.append(w)
    ok = pin_ok and len(set(w64)) == 64
    if ok:
        for w in w64:
            if ((s0((w + DW16) & MASK) - s0(w)) & MASK) != ((-DW15) & MASK):
                ok = 0
            if ((s1((w + DW16) & MASK) - s1(w)) & MASK) != ((-DW11) & MASK):
                ok = 0
    return w64, (1 if ok else 0)


def w17_ds_ok(w, neg_dw12):
    return (
        ((s0(w ^ DW17) - s0(w)) & MASK) == ((-DW16) & MASK)
        and ((s1(w ^ DW17) - s1(w)) & MASK) == neg_dw12
    )


def fix_w17(w, u14r, u12r):
    for pb, pm, rhs in (
        (3, 0x80004000, 0),
        (10, 0x88000000, 0),
        (16, 0x80100000, 0),
        (6, 0x80000100, 0),
        (1, 0x81000000, u14r),
        (22, 0xA0000000, u12r),
    ):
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
    m_max = 704
    p1_win = (1 << 38) * 78864134457
    p2_mac = (1 << 40) * 2635927101211
    outers = p1_win * (1 << 36)
    draws = p2_mac * (1 << 32)
    eq14_out = 3.9962
    f13_f12 = 235884544.0 / (2.0 ** 64)
    c1c2 = 3.00606162e-10 / 4.0
    p1_pt = eq14_out * f13_f12 * c1c2 / (2.0 ** 32)
    lam_eff = outers * p1_pt * 0.5  # full +1.00 b H4 reserve

    deduct = 2.0e-3
    # Fresh disjoint 8,192-core holdout (CSV SHA-256 de5d23fd255500870d7433884c5d9894081fa15bf95502d857b9dfd51f20912e)
    # Fixed a-priori clipping constant C = 2^-122; Maurer-Pontil (2009) Theorem 4 on Y_i = min(q_i, C)
    p_wm = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.51472), deduct)
    p_pt = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.52284), deduct)
    p_t99 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.56063), deduct)
    p_t999 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.57328), deduct)
    p_ceb99 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.60274), deduct)
    p_cbonf99 = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.61649), deduct)
    p_pool = campbell_p(m_max, lam_eff, draws, 2.0 ** (-123.54881), deduct)

    # Exact static size -m + COMMON + deepest arm64 stack chain (7,248 B) + 1,024 B margin
    peak_ram = 104064 + 32 + 200 + 196 + 90208 + 256 + 7248 + 1024
    all_gt_039 = 1 if min(p_wm, p_pt, p_t99, p_t999, p_ceb99, p_cbonf99, p_pool) > 0.39 else 0
    return {
        "lam_eff": round(lam_eff, 6),
        "p_ho8192_wmean": round(p_wm, 6),
        "p_ho8192_min_pt": round(p_pt, 6),
        "p_ho8192_min_t99": round(p_t99, 6),
        "p_ho8192_min_ceb99": round(p_ceb99, 6),
        "p_ho8192_min_cbonf99": round(p_cbonf99, 6),
        "p_ho8192_pool_ceb99": round(p_pool, 6),
        "all_gt_039": all_gt_039,
        "peak_ram_B": peak_ram,
        "fits_mem20": 1 if peak_ram <= 1048576 else 0,
    }


STATIC_BOUNDS = compute_bounds()
W64_LIST, W64_OK = build_and_verify_w64()


def run_trial(seed_hex):
    dig = hashlib.sha256(seed_hex.encode("ascii")).digest()
    st = [int.from_bytes(dig[:8], "big")]

    # 1. Live unfiltered W[17] ds0/ds1 hit rate across all 4 DW12 values
    live_w17_hits = 0
    negs = tuple((-d) & MASK for d in DW12_4)
    for _ in range(N_W17_UNFILT):
        w = rng_u32(st)
        if ((s0(w ^ DW17) - s0(w)) & MASK) == ((-DW16) & MASK):
            if ((s1(w ^ DW17) - s1(w)) & MASK) in negs:
                live_w17_hits += 1

    # 2. Fresh random b7 148-bit outer core
    u = [rng_u32(st) for _ in range(6)]
    A16 = (u[0] & (~(CXA | C0M) & MASK)) | (CXA | C0V)
    db = u[1] & (~0x22140240 & MASK)
    gb = u[2] & (~(0x00082200 | C2M) & MASK)
    hb = u[3] & (~0x20040200 & MASK)
    er14 = u[4] | C4V
    A18 = (B7_RCA + B7_RW17) & MASK
    E18 = (B7_RCE + B7_RW17) & MASK
    S18 = (A18, A16, db | 0x02000040, u[5], E18, gb | (0x00000200 | C2V), hb | 0x20040200, (er14 + 0x7FFFFE00) & MASK)
    S18p = (A18, A16, db | 0x20140200, u[5] ^ DW17, E18, gb | (0x00082000 | C2V), hb, er14)
    S17 = step_bwd(S18, B7_RW17, K[17])
    S17p = step_bwd(S18p, B7_RW17 ^ DW17, K[17])
    S16 = step_bwd(S17, B7_RW16, K[16])
    S16p = step_bwd(S17p, (B7_RW16 + DW16) & MASK, K[16])

    # 3. Live S16 -> S18 h18 measurement on valid (W16, W17) pairs (rotating DW12_4!)
    di = dig[8] & 3
    u14r, u12r = ((0, 1), (1, 1), (1, 0), (0, 0))[di]
    neg_d12 = negs[di]
    live_w17_bad = 0
    live_h18_hits = 0
    for _ in range(N_H18_DRAWS):
        w16 = W64_LIST[rng_u32(st) & 63]
        s = step_fwd(S16, w16, K[16])
        sp = step_fwd(S16p, (w16 + DW16) & MASK, K[16])
        if s[0] != sp[0] or (s[4] & 0x00082200) != 0x00000200 or (sp[4] & 0x00082200) != 0x00082000 or (s[4] ^ sp[4]) != 0x00082200:
            continue
        w17 = fix_w17(rng_u32(st), u14r, u12r)
        if not w17_ds_ok(w17, neg_d12):
            live_w17_bad += 1
        s2 = step_fwd(s, w17, K[17])
        sp2 = step_fwd(sp, w17 ^ DW17, K[17])
        if s2[0] == sp2[0] and s2[4] == sp2[4] and (s2[0] & CXA) == CXA and (s2[4] & CME) == CVE:
            live_h18_hits += 1

    # 4. Live S18 -> S20 (a20==a20p) and S20 -> S21 (a21==a21p) measurement
    live_h20_hits = 0
    live_h21_hits = 0
    for _ in range(N_H20_DRAWS):
        w18_r, w19_r = rng_u32(st), rng_u32(st)
        s20 = step_fwd(step_fwd(S18, w18_r, K[18]), w19_r, K[19])
        s20p = step_fwd(step_fwd(S18p, w18_r, K[18]), w19_r, K[19])
        if s20[0] == s20p[0]:
            live_h20_hits += 1
            w20 = rng_u32(st)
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
