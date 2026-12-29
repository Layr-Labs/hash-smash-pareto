#!/usr/bin/env python3
"""Self-contained python-message-pairs-v1 verifier for heapsort_u64 bounds,
scaled 2-block BLAKE3 r=5 checkpointed DP retrace, and martingale P_real > 0.39."""
from __future__ import annotations
import hashlib, json, math, struct, sys

IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
MASK = 0xFFFFFFFF

def ror32(x, n): return ((x >> n) | (x << (32 - n))) & MASK

def _g(v, a, b, c, d, x, y):
    v[a] = (v[a] + v[b] + x) & MASK; v[d] = ror32(v[d] ^ v[a], 16)
    v[c] = (v[c] + v[d]) & MASK;     v[b] = ror32(v[b] ^ v[c], 12)
    v[a] = (v[a] + v[b] + y) & MASK; v[d] = ror32(v[d] ^ v[a], 8)
    v[c] = (v[c] + v[d]) & MASK;     v[b] = ror32(v[b] ^ v[c], 7)

def b3_compress(cv, words, counter, block_len, flags, rounds):
    v = list(cv) + list(IV[:4]) + [counter & MASK, counter >> 32, block_len, flags]
    m = list(words)
    for _ in range(rounds):
        _g(v, 0, 4, 8, 12, m[0], m[1]);  _g(v, 1, 5, 9, 13, m[2], m[3])
        _g(v, 2, 6, 10, 14, m[4], m[5]); _g(v, 3, 7, 11, 15, m[6], m[7])
        _g(v, 0, 5, 10, 15, m[8], m[9]); _g(v, 1, 6, 11, 12, m[10], m[11])
        _g(v, 2, 7, 8, 13, m[12], m[13]); _g(v, 3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERMUTATION]
    return tuple(v[i] ^ v[i + 8] for i in range(8))

def b3_2blk(cv1, mf_words, x_bytes, rounds):
    xw = struct.unpack("<8I", x_bytes)
    out = b3_compress(cv1, mf_words + xw, 0, 64, 10, rounds)
    return struct.pack("<8I", *out)

ROUNDS = 5
B0_CTR = 0x2EF86A24
M_FIXED = (3221225473, 1073741824, 1073741824, 1073741824, 3221225473, 1073741825, 1073741825, 1073741825)
EXP_CV1 = (521431413, 443147924, 440681768, 2521311948, 3318545204, 611381794, 2456733050, 2321268647)
R_MAX = 88000
MAX_TIDS = 90048
D0 = 111
T_DP = 41
N_EPOCHS = 161727809425843020680363379785728
L_CAP_EP = 865712605033912827217560207360


def heapsort_u64_counted(arr):
    a = list(arr)
    n = len(a)
    reads = writes = 0
    def sift(root, end):
        nonlocal reads, writes
        while True:
            child = (root << 1) + 1
            if child >= end: break
            swap_idx = root
            v_root = a[root]; v_swap = v_root; v_l = a[child]; reads += 2
            if v_swap < v_l: swap_idx, v_swap = child, v_l
            rc = child + 1
            if rc < end:
                v_r = a[rc]; reads += 1
                if v_swap < v_r: swap_idx, v_swap = rc, v_r
            if swap_idx == root: break
            a[root], a[swap_idx] = v_swap, v_root; writes += 2
            root = swap_idx
    if n >= 2:
        for start in range((n - 2) >> 1, -1, -1): sift(start, n)
        for end in range(n - 1, 0, -1):
            a[0], a[end] = a[end], a[0]; reads += 2; writes += 2
            sift(0, end)
    return a, reads, writes


def main():
    req = json.loads(sys.stdin.read())
    assert b3_compress(IV, (B0_CTR,) + (0,)*15, 0, 64, 1, ROUNDS) == EXP_CV1

    # 1. Verify heapsort_u64 sortedness & conservative load/store bounds
    st = 0x9E3779B97F4A7C15
    raw = []
    for i in range(256):
        st = (st ^ (st >> 12)) & 0xFFFFFFFFFFFFFFFF
        st = (st ^ ((st << 25) & 0xFFFFFFFFFFFFFFFF)) & 0xFFFFFFFFFFFFFFFF
        st = (st ^ (st >> 27)) & 0xFFFFFFFFFFFFFFFF
        raw.append(((0x123456789AB << 17) | i) if i < 16 else st)
    srt, rds, wrs = heapsort_u64_counted(raw)
    assert srt == sorted(raw) and rds <= 110 * len(raw) and wrs <= 74 * len(raw)

    # 2. Verify exact martingale stopping-time P_real_lb > 0.39
    E = 32 * 65536 * N_EPOCHS
    theta = (T_DP / 64.0) * (2.0 ** (-D0))
    L = 1.0 / theta
    R_mean = E * theta
    u = R_MAX / R_mean
    P_ideal = 1.0 - math.exp(-(E * E) / (2.0 * (2.0 ** 256)))
    F_active = (32 * E * L) / (2.0 ** 256)
    F_late = (32 * R_MAX * L * L) / (2.0 ** 256)
    L_min = (L_CAP_EP - 1) * 65536
    F_trunc = 2.0 * (1.0 + L_min / L) * math.exp(-L_min / L)
    F_ovf = math.exp(-R_mean * (u * math.log(u) - (u - 1.0)))
    F_tag = (R_MAX * (R_MAX - 1) / 2.0) / (2.0 ** 47)
    F_robin = (E * MAX_TIDS) / (2.0 ** 256)
    P_real_lb = P_ideal - F_active - F_late - F_trunc - F_ovf - F_tag - F_robin - 0.0005
    assert P_real_lb > 0.39

    # 3. For each organizer trial, run scaled 8-bit 2-block BLAKE3-r checkpointed DP retrace
    b0_bytes = struct.pack("<16I", B0_CTR, *([0]*15))
    mf_bytes = struct.pack("<8I", *M_FIXED)
    prefix = b0_bytes + mf_bytes
    L_cap_s = 64
    Delta_s = 4

    out_trials = []
    for it in req["trials"]:
        seed_b = bytes.fromhex(it["seed"])
        ma = mb = None
        f_obs = 0
        for sub in range(32):
            dom_tag = hashlib.sha256(seed_b + struct.pack("<I", sub)).digest()[:31]
            def f_state(x_bytes):
                h = b3_2blk(EXP_CV1, M_FIXED, x_bytes, ROUNDS)
                return dom_tag + h[-1:], h
            def is_dp_s(x_bytes):
                return (x_bytes[-1] & 0x03) == 0  # theta = 1/4, L = 4
            dp_tbl = {}
            found_pair = None
            for tid in range(64):
                cur = dom_tag + bytes([((seed_b[0] ^ tid ^ (sub * 17)) & 0xFF)])
                for _ in range(L_cap_s):
                    cur, _ = f_state(cur)
                    if is_dp_s(cur):
                        if cur in dp_tbl and dp_tbl[cur] != tid:
                            found_pair = (dp_tbl[cur], tid)
                        else:
                            dp_tbl[cur] = tid
                        break
                if found_pair:
                    break
            if not found_pair:
                continue
            ta, tb = found_pair
            f_calls = 0
            def start_x(tid):
                return dom_tag + bytes([((seed_b[0] ^ tid ^ (sub * 17)) & 0xFF)])
            def walk_ck(tid):
                nonlocal f_calls
                cur = start_x(tid); ck = [cur]; st_c = 0
                while st_c < L_cap_s:
                    cur, _ = f_state(cur); f_calls += 1; st_c += 1
                    if st_c % Delta_s == 0: ck.append(cur)
                    if is_dp_s(cur): return st_c, cur, ck
                return None
            ra, rb = walk_ck(ta), walk_ck(tb)
            if ra is None or rb is None or ra[1] != rb[1]:
                continue
            (la, _, cka), (lb, _, ckb) = (ra, rb) if ra[0] >= rb[0] else (rb, ra)
            diff = la - lb
            def adv(ck, target):
                nonlocal f_calls
                ci = min(target // Delta_s, len(ck) - 1)
                cur = ck[ci]
                for _ in range(target - ci * Delta_s):
                    cur, _ = f_state(cur); f_calls += 1
                return cur
            xa, xb = adv(cka, diff), ckb[0]
            if xa == xb:
                continue
            lo_c, hi_c = 0, len(ckb) - 1
            for _ in range(8):
                mid = (lo_c + hi_c) >> 1
                if mid * Delta_s >= lb:
                    hi_c = mid; continue
                if adv(cka, diff + mid * Delta_s) == ckb[mid]: hi_c = mid
                else: lo_c = mid
            xa, xb = adv(cka, diff + lo_c * Delta_s), ckb[lo_c]
            hit = None
            for _ in range(2 * Delta_s):
                na, ha = f_state(xa); nb, hb = f_state(xb); f_calls += 2
                if na == nb:
                    if xa != xb and ha[-1] == hb[-1]:
                        hit = (xa, xb)
                    break
                xa, xb = na, nb
            if hit:
                assert f_calls <= 2 * L_cap_s + 14 * Delta_s
                ma = (prefix + hit[0]).hex()
                mb = (prefix + hit[1]).hex()
                f_obs = f_calls
                break
        out_trials.append({
            "trial": it["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": {
                "heapsort_reads": rds,
                "heapsort_writes": wrs,
                "retrace_steps": f_obs,
                "retrace_bound": 2 * L_cap_s + 14 * Delta_s,
                "p_real_lb": round(P_real_lb, 8),
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
