#!/usr/bin/env python3
"""Deterministic verification of in-place heapsort_u64, checkpointed width-32 retrace
on scaled 2-block BLAKE3 r=4 walks, exact martingale P_real > 0.39 bound, and 10-bit pairs."""
from __future__ import annotations
import hashlib, json, math, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from verifier.blake3 import blake3 as ref_blake3

ROUNDS = 4
B0_CTR = 0x37DBB227
M_FIXED = (1073741825, 1073741825, 3221225472, 1073741824, 3221225473, 1073741825, 3221225472, 3221225473)
R_MAX = 96000
MAX_TIDS = 98048
D0 = 111
T_DP = 45
N_EPOCHS = 161710077939015834285210265976832
L_CAP_EP = 788760373475342751219058737152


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
    # 1. Verify heapsort_u64 sortedness & conservative load/store bounds
    st = 0x9E3779B97F4A7C15
    raw = []
    for i in range(256):
        st = ((st ^ (st >> 12)) & 0xFFFFFFFFFFFFFFFF)
        st = ((st ^ ((st << 25) & 0xFFFFFFFFFFFFFFFF)) & 0xFFFFFFFFFFFFFFFF)
        st = ((st ^ (st >> 27)) & 0xFFFFFFFFFFFFFFFF)
        raw.append(((0x123456789AB << 17) | i) if i < 16 else st)
    srt, rds, wrs = heapsort_u64_counted(raw)
    assert srt == sorted(raw)
    assert rds <= 110 * len(raw) and wrs <= 74 * len(raw)

    # 2. Verify scaled-down checkpointed retrace on real 2-block r-round BLAKE3 walks
    b0_bytes = struct.pack("<16I", B0_CTR, *([0]*15))
    mf_bytes = struct.pack("<8I", *M_FIXED)
    # 10-bit truncated domain walk f10: {0..1023} -> {0..1023} via literal 2-block BLAKE3-r
    def f_state(x_bytes):
        h = ref_blake3(b0_bytes + mf_bytes + x_bytes, rounds=ROUNDS)
        # Keep only bottom 10 bits live so birthday collision happens in ~35 steps!
        lo10 = int.from_bytes(h[-2:], "big") & 0x3FF
        return lo10.to_bytes(32, "little"), h

    def is_dp_small(x_bytes):
        return (x_bytes[0] & 0x07) == 0  # theta = 1/8, L = 8

    L_cap_s = 128
    Delta_s = 8
    dp_table = {}
    retrace_ok = 0
    max_steps_obs = 0
    pairs = []
    for seed_i in range(40):
        dp_table.clear()
        s0_base = hashlib.sha256(f"rt-{ROUNDS}-{seed_i}".encode()).digest()
        found_pair = None
        for tid in range(64):
            cur = ((s0_base[0] ^ tid) & 0xFF).to_bytes(1, "little") + s0_base[1:]
            # Keep starting states in the 10-bit image domain after 1 step
            cur = ((int.from_bytes(hashlib.sha256(cur).digest()[:2], "little")) & 0x3FF).to_bytes(32, "little")
            steps = 0
            while steps < L_cap_s:
                cur, _ = f_state(cur)
                steps += 1
                if is_dp_small(cur):
                    if cur in dp_table and dp_table[cur] != tid:
                        found_pair = (dp_table[cur], tid, s0_base)
                    else:
                        dp_table[cur] = tid
                    break
            if found_pair:
                break
        if not found_pair:
            continue
        ta, tb, s0b = found_pair
        # Execute exact checkpointed retrace protocol (Pass 1 + binary search + 2*Delta lockstep)
        f_calls = 0
        def start_x(tid):
            raw_s = ((s0b[0] ^ tid) & 0xFF).to_bytes(1, "little") + s0b[1:]
            return (int.from_bytes(hashlib.sha256(raw_s).digest()[:2], "little") & 0x3FF).to_bytes(32, "little")
        def walk_ck(tid):
            nonlocal f_calls
            cur = start_x(tid)
            ck = [cur]
            st_c = 0
            while st_c < L_cap_s:
                cur, _ = f_state(cur); f_calls += 1; st_c += 1
                if st_c % Delta_s == 0: ck.append(cur)
                if is_dp_small(cur): return st_c, cur, ck
            return None
        ra, rb = walk_ck(ta), walk_ck(tb)
        assert ra is not None and rb is not None and ra[1] == rb[1]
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
            continue  # robin-hood entry merge
        lo_c, hi_c = 0, len(ckb) - 1
        for _ in range(8):
            mid = (lo_c + hi_c) >> 1
            if mid * Delta_s >= lb:
                hi_c = mid; continue
            na = adv(cka, diff + mid * Delta_s)
            if na == ckb[mid]: hi_c = mid
            else: lo_c = mid
        xa, xb = adv(cka, diff + lo_c * Delta_s), ckb[lo_c]
        hit = None
        for _ in range(2 * Delta_s):
            na, ha = f_state(xa); nb, hb = f_state(xb); f_calls += 2
            if na == nb:
                if xa != xb: hit = (xa, xb, ha, hb)
                break
            xa, xb = na, nb
        if hit:
            xa, xb, ha, hb = hit
            ma = b0_bytes + mf_bytes + xa
            mb = b0_bytes + mf_bytes + xb
            assert ma != mb and ((int.from_bytes(ha[-2:], "big") ^ int.from_bytes(hb[-2:], "big")) & 0x3FF) == 0
            assert f_calls <= 2 * L_cap_s + 14 * Delta_s
            max_steps_obs = max(max_steps_obs, f_calls)
            retrace_ok += 1
            if len(pairs) < 4:
                pairs.append({"a_hex": ma.hex(), "b_hex": mb.hex()})
        if retrace_ok >= 4:
            break
    assert retrace_ok >= 4 and len(pairs) == 4

    # 3. Verify exact martingale stopping-time P_real_lb > 0.39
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

    print(json.dumps({
        "schema_version": 1,
        "observations": {
            "heapsort_reads": rds,
            "heapsort_writes": wrs,
            "retrace_collisions_found": retrace_ok,
            "retrace_max_steps_obs": max_steps_obs,
            "retrace_step_bound": 2 * L_cap_s + 14 * Delta_s,
            "p_real_lb": round(P_real_lb, 8),
        },
        "pairs": pairs,
    }))


if __name__ == "__main__":
    main()
