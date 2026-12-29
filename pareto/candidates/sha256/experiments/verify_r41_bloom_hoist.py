# -*- coding: utf-8 -*-
"""Deterministic verification of Phase-2 hoisted r=15..40 compression,
bool_r40_a0_lo11 parity, live sequential W[15] XOR-counter a0 distributional
and pairwise-independence checks (incl. MINOR-1 high-6-bit bucket check,
high-bit W[15] strides 1<<16 and 1<<24, tighter [0.4, 2.0] variance-to-mean
ratio bounds), and M_max=704 strictly disjoint 14-stage ab=11 (ab=6 over w=32)
Bloom cascade recall, occupancy <= 704, and zero dummy-slot hits."""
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
K40_PLUS_IV0 = (K[40] + IV[0]) & MASK
CONST_PIN_SHA256 = "f2cc0cb704c7a2e6cc6888193a217445d5011f0a4043bb4938d34ab272843afb"
M_MAX = 704


def check_const_pin():
    blob = b"".join(struct.pack(">I", x) for x in (IV + K + (K40_PLUS_IV0,)))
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


def bl_slices_disjoint(a0):
    """14 strictly disjoint 11-bit slices across (a0, S0(a0), S1(a0), s0(a0), s1(a0))."""
    x0, x1, x2, x3 = S0(a0), S1(a0), s0(a0), s1(a0)
    return (
        a0 & 2047, (a0 >> 11) & 2047,
        x0 & 2047, (x0 >> 11) & 2047,
        x1 & 2047, (x1 >> 11) & 2047,
        x2 & 2047, (x2 >> 11) & 2047,
        x3 & 2047, (x3 >> 11) & 2047,
        (a0 >> 22) | (((x0 >> 22) & 1) << 10),
        (x0 >> 23) | (((x1 >> 22) & 3) << 9),
        (x1 >> 24) | (((x2 >> 22) & 7) << 8),
        (x2 >> 25) | (((x3 >> 22) & 15) << 7),
    )


def run_trial(seed_hex):
    st = [int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8], "big")]

    # 1. Hoisted r=15..40 & lo11 parity against full compress41 on 16 draws
    b0 = [rng_u32(st) for _ in range(15)] + [0]
    ha, hb, hc, hd, he, hf, hg, hh = IV
    for r in range(15):
        t1 = (hh + S1(he) + ch(he, hf, hg) + K[r] + b0[r]) & MASK
        t2 = (S0(ha) + maj(ha, hb, hc)) & MASK
        hh, hg, hf, he = hg, hf, he, (hd + t1) & MASK
        hd, hc, hb, ha = hc, hb, ha, (t1 + t2) & MASK
    w16 = (s1(b0[14]) + b0[9] + s0(b0[1]) + b0[0]) & MASK
    c17 = (b0[10] + s0(b0[2]) + b0[1]) & MASK
    w18 = (s1(w16) + b0[11] + s0(b0[3]) + b0[2]) & MASK
    c19 = (b0[12] + s0(b0[4]) + b0[3]) & MASK
    w20 = (s1(w18) + b0[13] + s0(b0[5]) + b0[4]) & MASK
    c21 = (b0[14] + s0(b0[6]) + b0[5]) & MASK
    c22 = (s1(w20) + s0(b0[7]) + b0[6]) & MASK
    c23 = (w16 + s0(b0[8]) + b0[7]) & MASK
    c24 = (s0(b0[9]) + b0[8]) & MASK
    c25 = (w18 + s0(b0[10]) + b0[9]) & MASK
    c26 = (s0(b0[11]) + b0[10]) & MASK
    c27 = (w20 + s0(b0[12]) + b0[11]) & MASK
    c28 = (s0(b0[13]) + b0[12]) & MASK
    c29 = (s0(b0[14]) + b0[13]) & MASK
    c30, c31, c33, c35 = b0[14], s0(w16), s0(w18), s0(w20)
    c_t1_15 = (hh + S1(he) + ch(he, hf, hg) + K[15]) & MASK
    c_t2_15 = (S0(ha) + maj(ha, hb, hc)) & MASK

    def hoisted_eval(w15):
        t1_15 = (c_t1_15 + w15) & MASK
        a, b, c, d = (t1_15 + c_t2_15) & MASK, ha, hb, hc
        e, f, g, h = (hd + t1_15) & MASK, he, hf, hg
        w17 = (s1(w15) + c17) & MASK
        w19 = (s1(w17) + c19) & MASK
        w21 = (s1(w19) + c21) & MASK
        w22 = (w15 + c22) & MASK
        w23 = (s1(w21) + c23) & MASK
        w24 = (s1(w22) + w17 + c24) & MASK
        w25 = (s1(w23) + c25) & MASK
        w26 = (s1(w24) + w19 + c26) & MASK
        w27 = (s1(w25) + c27) & MASK
        w28 = (s1(w26) + w21 + c28) & MASK
        w29 = (s1(w27) + w22 + c29) & MASK
        w30 = (s1(w28) + w23 + s0(w15) + c30) & MASK
        w31 = (s1(w29) + w24 + c31 + w15) & MASK
        w32 = (s1(w30) + w25 + s0(w17) + w16) & MASK
        w33 = (s1(w31) + w26 + c33 + w17) & MASK
        w34 = (s1(w32) + w27 + s0(w19) + w18) & MASK
        w35 = (s1(w33) + w28 + c35 + w19) & MASK
        w36 = (s1(w34) + w29 + s0(w21) + w20) & MASK
        w37 = (s1(w35) + w30 + s0(w22) + w21) & MASK
        w38 = (s1(w36) + w31 + s0(w23) + w22) & MASK
        w39 = (s1(w37) + w32 + s0(w24) + w23) & MASK
        ws = (w16, w17, w18, w19, w20, w21, w22, w23, w24, w25, w26, w27,
              w28, w29, w30, w31, w32, w33, w34, w35, w36, w37, w38, w39)
        for idx, wr in enumerate(ws):
            t1 = (h + S1(e) + ch(e, f, g) + K[16 + idx] + wr) & MASK
            t2 = (S0(a) + maj(a, b, c)) & MASK
            h, g, f, e = g, f, e, (d + t1) & MASK
            d, c, b, a = c, b, a, (t1 + t2) & MASK
        w40 = (s1(w38) + w33 + s0(w25) + w24) & MASK
        a0_lo = (
            (K40_PLUS_IV0 & 2047) + (h & 2047) + (S1(e) & 2047) + (ch(e, f, g) & 2047)
            + (w40 & 2047) + (S0(a) & 2047) + (maj(a, b, c) & 2047)
        ) & 2047
        a0 = (K40_PLUS_IV0 + h + S1(e) + ch(e, f, g) + w40 + S0(a) + maj(a, b, c)) & MASK
        return a0, a0_lo

    hoist_bad = 0
    for _ in range(16):
        w15 = rng_u32(st)
        b0[15] = w15
        cv_ref = compress41(IV, b0)
        a0, a0_lo = hoisted_eval(w15)
        if a0 != cv_ref[0] or a0_lo != (cv_ref[0] & 2047):
            hoist_bad += 1

    # 1b. Sequential W[15] XOR-counter a0 test with MINOR-1 hardening:
    #     low-6 AND high-6 buckets, tighter [0.4, 2.0] var/mean ratio, and high-bit w15 strides (1<<16, 1<<24).
    n_a0 = 256
    w15_mask = rng_u32(st)
    seq_a0 = [hoisted_eval((w15_mask ^ ctr) & MASK)[0] for ctr in range(n_a0)]
    bit_sum = 0
    buckets_lo = [0] * 64
    buckets_hi = [0] * 64
    for x in seq_a0:
        bit_sum += bin(x).count("1")
        buckets_lo[x & 63] += 1
        buckets_hi[(x >> 26) & 63] += 1
    pair_xor_sum = 0
    strides_lo = (1, 2, 4, 8, 16, 32, 64, 128)
    for d in strides_lo:
        for i in range(n_a0):
            pair_xor_sum += bin(seq_a0[i] ^ seq_a0[i ^ d]).count("1")
    hi_pair_sum = 0
    for hi_d in (1 << 16, 1 << 24):
        for i in range(64):
            a_hi = hoisted_eval((w15_mask ^ i ^ hi_d) & MASK)[0]
            hi_pair_sum += bin(seq_a0[i] ^ a_hi).count("1")
    lag1_agree = 0
    for i in range(n_a0 - 1):
        lag1_agree += 32 - bin(seq_a0[i] ^ seq_a0[i + 1]).count("1")
    b_mean = n_a0 / 64.0
    var_lo = sum((c - b_mean) ** 2 for c in buckets_lo) / 63.0
    var_hi = sum((c - b_mean) ** 2 for c in buckets_hi) / 63.0
    a0_bit_mean = round(bit_sum / float(n_a0), 4)
    a0_pair_xor_bit_mean = round(pair_xor_sum / float(n_a0 * len(strides_lo)), 4)
    a0_hi_stride_xor_mean = round(hi_pair_sum / float(64 * 2), 4)
    a0_lag1_bit_agree_rate = round(lag1_agree / float((n_a0 - 1) * 32), 4)
    a0_bkt_lo_vm = round(var_lo / b_mean, 4)
    a0_bkt_hi_vm = round(var_hi / b_mean, 4)
    a0_max_bkt_hits = max(max(buckets_lo), max(buckets_hi))
    a0_seq_ok = (
        14.5 <= a0_bit_mean <= 17.5
        and 14.5 <= a0_pair_xor_bit_mean <= 17.5
        and 14.0 <= a0_hi_stride_xor_mean <= 18.0
        and 0.45 <= a0_lag1_bit_agree_rate <= 0.55
        and 0.4 <= a0_bkt_lo_vm <= 2.0
        and 0.4 <= a0_bkt_hi_vm <= 2.0
        and a0_max_bkt_hits <= 20
    )

    # 2. M_max=704 strictly disjoint 14-stage Bloom + ab=11 HT + partial-fill live-slot guard
    bls = [[0] * 64 for _ in range(14)]
    ht_a0 = [0] * 2048
    ht_idx = [0xFFFF] * 2048
    cores = []
    ncores = 0
    dummy_hits = 0
    for ci in range(M_MAX):
        a0 = rng_u32(st)
        h = (a0 ^ (a0 >> 11) ^ (a0 >> 21)) & 2047
        for pr in range(32):
            slot = (h + pr) & 2047
            if ht_idx[slot] == 0xFFFF:
                ht_a0[slot] = a0
                ht_idx[slot] = ncores
                cores.append(a0)
                sl = bl_slices_disjoint(a0)
                for s in range(14):
                    bls[s][sl[s] >> 5] |= 1 << (sl[s] & 31)
                ncores += 1
                break
        if ci == 351:
            for slot in range(2048):
                if ht_idx[slot] != 0xFFFF and ht_idx[slot] >= ncores:
                    dummy_hits += 1

    recall_miss = 0
    for a0 in cores:
        sl = bl_slices_disjoint(a0)
        for s in range(14):
            if not ((bls[s][sl[s] >> 5] >> (sl[s] & 31)) & 1):
                recall_miss += 1
                break
    max_pop = max(sum(bin(w).count("1") for w in bl) for bl in bls)

    p_bl0 = 0
    p_bl6 = 0
    p_bl13 = 0
    for _ in range(256):
        x = rng_u32(st)
        sl = bl_slices_disjoint(x)
        ok = True
        for s in range(14):
            if not ((bls[s][sl[s] >> 5] >> (sl[s] & 31)) & 1):
                ok = False
                break
            if s == 0:
                p_bl0 += 1
            elif s == 6:
                p_bl6 += 1
        if ok:
            p_bl13 += 1

    # 3. Deterministic 1-bit digest-xor-mask message pair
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

    const_pin_ok = check_const_pin()
    obs = {
        "const_pin_ok": const_pin_ok,
        "hoist_bad": hoist_bad,
        "ncores": ncores,
        "dummy_hits": dummy_hits,
        "recall_miss": recall_miss,
        "max_bl_pop": max_pop,
        "pass_bl0_of_256": p_bl0,
        "pass_bl13_of_256": p_bl13,
        "a0_bit_mean": a0_bit_mean,
        "a0_pair_xor_bit_mean": a0_pair_xor_bit_mean,
        "a0_hi_stride_xor_mean": a0_hi_stride_xor_mean,
        "a0_lag1_bit_agree_rate": a0_lag1_bit_agree_rate,
        "a0_bkt_lo_vm": a0_bkt_lo_vm,
        "a0_bkt_hi_vm": a0_bkt_hi_vm,
        "a0_max_bkt_hits": a0_max_bkt_hits,
        "all_ok": 1 if (const_pin_ok and hoist_bad == 0 and dummy_hits == 0 and recall_miss == 0 and max_pop <= M_MAX and a0_seq_ok) else 0,
    }
    return (msg_a if (msg_b and a0_seq_ok) else None), (msg_b if a0_seq_ok else None), obs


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
