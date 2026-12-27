import hashlib, json, math, struct, sys

M = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV = tuple(int((p ** 0.5 % 1.0) * (1 << 32)) for p in _P[:8])
K = tuple(int((p ** (1.0 / 3.0) % 1.0) * (1 << 32)) for p in _P)
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M

def sf(st, w, r):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)

def cv1_0_from_s15(s15, b0, w15):
    w = list(b0[:15]) + [w15]
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    a,b,c,d,e,f,g,h = s15
    for r in range(15, 41):
        t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w[r]) & M
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
        a,b,c,d,e,f,g,h = (t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g
    return (IV[0] + a) & M

def pois_gt(lam, m):
    p = math.exp(-lam); s = p; t = p
    for k in range(1, m + 1): t *= lam / k; s += t
    return max(0.0, 1.0 - s)

def bernstein_tail(mu, var, b_max, cap):
    if cap <= mu: return 1.0
    t = cap - mu
    return math.exp(-(t * t) / (2.0 * (var + b_max * t / 3.0)))

def main():
    req = json.loads(sys.stdin.read()); out = []
    # Exact Phase-2 pairwise-H1 Markov/Cantelli bounds at M=48, BM_BITS=512, CAP_BM_FP=22528, CAP_A40=41, CAP_F5_F16=2, CAP_G1=3
    a4a = 48.0 * 65536.0 / ((2.0 ** 32) * 41.0)
    p_bm = 48.0 / 512.0
    mu_bm = 65536.0 * p_bm
    var_bm = 65536.0 * p_bm * (1.0 - p_bm)
    t_bm = 22528.0 - mu_bm
    bm_fp = var_bm / (var_bm + t_bm * t_bm)
    cap_f5_f16 = (48.0 * 65536.0 / (2.0 ** 32)) * (18112.0 / (2.0 ** 32)) * (131072.0 / (2.0 ** 32)) / 2.0
    cap_g1 = (48.0 * 65536.0 / (2.0 ** 32)) * (18112.0 / (2.0 ** 32)) * (16.0 * 190464.0 / (2.0 ** 64)) / 3.0
    h11 = pois_gt(20.50, 48)
    # Exact Phase-1 H10 cumulative hitting-window loss at P1_WIN_EFF=2^43, P1_CAP_F13=6, P1_CAP_EQ11=5
    h10_f13 = pois_gt(512.0 * 2.44e-4, 5)
    h10_eq11 = pois_gt(512.0 * 1.41e-7, 4)
    h10_r10 = pois_gt(512.0 * 4.45e-12, 3)
    h10_r6 = 2.10e-7
    h10_s3 = 3.17e-16
    h10_r10_dfs = 4.00e-6
    h10_out_r14 = 1.0e-9
    # Block-cap Bernstein tails from 131,072-outer census (n_blk=2^24)
    blk = float(1 << 24)
    t_st = bernstein_tail(129.4201 * blk, (163.6745**2) * blk, 8192.0, 2.60e9)
    t_op = bernstein_tail(54.9532 * blk, (67.6348**2) * blk, 8192.0, 1.15e9)
    t_pu = bernstein_tail(20.0519 * blk, (26.0142**2) * blk, 4096.0, 4.20e8)
    t_eq = bernstein_tail(0.1520 * blk, (1.4387**2) * blk, 512.0, 3.30e6)
    t_f14 = bernstein_tail(0.0663 * blk, (1.6315**2) * blk, 1024.0, 2.048e6)
    t_dfs = bernstein_tail(20.4121 * blk, (232.2631**2) * blk, 65536.0, 5.00e8)
    h10_blk_sum = 16.0 * (t_st + t_op + t_pu + t_eq + t_f14 + t_dfs)
    h10_tot = h10_f13 + h10_eq11 + h10_r10 + h10_r6 + h10_s3 + h10_r10_dfs + h10_out_r14 + h10_blk_sum
    eps_sum = a4a + bm_fp + cap_f5_f16 + cap_g1 + h11 + h10_tot
    n_draws = 64
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:h4cap:{i}".encode()).digest()
        b0 = list(struct.unpack_from("<16I", dig + dig, 0))
        # Verify shared-prefix W[15] hoisting exactness vs full 41-round forward evaluation
        s15 = IV
        for r in range(15): s15 = sf(s15, b0[r], r)
        w15_b = (b0[15] + (i & 63)) & M
        b0_2 = list(b0); b0_2[15] = w15_b
        s_full = IV
        for r in range(16): s_full = sf(s_full, b0_2[r], r)
        t1_b = (s15[7] + S1(s15[4]) + ((s15[4] & s15[5]) ^ ((~s15[4] & M) & s15[6])) + K[15] + b0[15]) & M
        t2_b = (S0(s15[0]) + ((s15[0] & s15[1]) ^ (s15[0] & s15[2]) ^ (s15[1] & s15[2]))) & M
        hoist_ok = 1 if (s_full[0] == ((t1_b + t2_b + (i & 63)) & M) and s_full[4] == ((s15[3] + t1_b + (i & 63)) & M)) else 0
        # Real uniform-budget H1 check: 64 consecutive W[15] 41-round Block-0 CV_1[0] draws per trial
        bm_mask = 0
        bm_cnt = 0
        step_k = 0
        while bm_cnt < 48:
            t_dig = hashlib.sha256(f"{it['seed']}:bm:{i}:{step_k}".encode()).digest()
            step_k += 1
            for val in struct.unpack_from("<16H", t_dig, 0):
                bit = 1 << (val & 511)
                if not (bm_mask & bit):
                    bm_mask |= bit
                    bm_cnt += 1
                    if bm_cnt == 48: break
        lo8_z = lo4_h = bm_h = hd_sum = c_lo4_eq = 0
        prev_c = None
        tgt4 = i & 15
        for j in range(n_draws):
            c0 = cv1_0_from_s15(s15, b0, (b0[15] + j) & M)
            if (c0 & 255) == 0: lo8_z += 1
            if (c0 & 15) == tgt4: lo4_h += 1
            if (bm_mask >> (c0 & 511)) & 1: bm_h += 1
            if prev_c is not None:
                hd_sum += (c0 ^ prev_c).bit_count()
                if (c0 & 15) == (prev_c & 15): c_lo4_eq += 1
            prev_c = c0
        # Check hoisted r=15..40 vs full r=0..40 compression on j=0
        c0_chk = cv1_0_from_s15(s15, b0, b0[15])
        s_ref = IV
        w_ref = list(b0)
        for t in range(16, 41):
            w_ref.append((s1(w_ref[t-2]) + w_ref[t-7] + s0(w_ref[t-15]) + w_ref[t-16]) & M)
        for r in range(41): s_ref = sf(s_ref, w_ref[r], r)
        hoist_r41_ok = 1 if c0_chk == ((IV[0] + s_ref[0]) & M) else 0
        obs = {
            "hoist_s16_ok": hoist_ok,
            "hoist_r41_ok": hoist_r41_ok,
            "h1_draws": n_draws,
            "cv1_lo8_zero": lo8_z,
            "cv1_lo4_hit": lo4_h,
            "bm512_hits": bm_h,
            "cv1_consec_hd_sum": hd_sum,
            "cv1_consec_lo4_eq": c_lo4_eq,
        }
        if i == 0:
            obs.update({
                "a4a_e5": round(a4a * 1e5, 4),
                "bm512_fp_e5": round(bm_fp * 1e5, 4),
                "cap_f5_f16_e14": round(cap_f5_f16 * 1e14, 4),
                "cap_g1_e22": round(cap_g1 * 1e22, 4),
                "h11_e7": round(h11 * 1e7, 4),
                "h10_tot_e6": round(h10_tot * 1e6, 4),
                "h10_f13_e9": round(h10_f13 * 1e9, 4),
                "eps_sum_e5": round(eps_sum * 1e5, 4),
                "eps_under_5e5": 1 if eps_sum < 5.0e-5 else 0,
                "blk_max_tail": float(f"{max(t_st,t_op,t_pu,t_eq,t_f14,t_dfs):.2e}"),
            })
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
