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

def compress41_from_s15(b0_15, w15, s15):
    w = list(b0_15) + [w15]
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    st = s15
    for r in range(15, 41):
        st = sf(st, w[r], r)
    return tuple((IV[j] + st[j]) & M for j in range(8)), st[0]

def pois_gt(lam, m):
    p = math.exp(-lam); s = p; t = p
    for k in range(1, m + 1):
        t *= lam / k; s += t
    return max(0.0, 1.0 - s)

def bernstein_tail(mu, var, b_max, cap):
    if cap <= mu: return 1.0
    t = cap - mu
    return math.exp(-(t * t) / (2.0 * (var + b_max * t / 3.0)))

def main():
    req = json.loads(sys.stdin.read()); out = []
    a4a = 42.0 * 65536.0 / ((2.0 ** 32) * 36.0)
    f5_cap = (42.0 * 65536.0 / (2.0 ** 32)) * (327680.0 / (2.0 ** 32)) / 2.0
    g1_cap = 1.488e-22
    h11 = pois_gt(19.5000000000, 42)
    h10_f13 = pois_gt(4.0, 23)
    h10_eq11 = pois_gt(4.0 * (2501344.0 / 2.0**32), 4)
    h10_r10 = pois_gt(4.0 * (2501344.0 / 2.0**32) * (66560.0 / 2.0**32), 3)
    h10_r6 = 2.10e-7
    h10_s3 = 3.17e-16
    h10_r10_dfs = 4.00e-6
    h10_out_r14 = 1.0e-9
    blk = float(8388608)
    t_st = bernstein_tail(377.6498 * blk, (504.7399**2) * blk, 16384.0, float(3360000000))
    t_op = bernstein_tail(259.9986 * blk, (352.7727**2) * blk, 16384.0, float(2312000000))
    t_pu = bernstein_tail(59.1707 * blk, (76.6656**2) * blk, 8192.0, float(527000000))
    t_eq = bernstein_tail(4.5381 * blk, (13.4521**2) * blk, 1024.0, float(41120000))
    t_fw = bernstein_tail(147.2435 * blk, (437.1812**2) * blk, 98304.0, float(1334000000))
    t_rv = bernstein_tail(145.2198 * blk, (430.4670**2) * blk, 98304.0, float(1316000000))
    t_f14 = bernstein_tail(0.9995 * blk, (7.5825**2) * blk, 2048.0, float(9222000))
    t_dfs = bernstein_tail(434.7694 * blk, (1593.9896**2) * blk, 131072.0, float(3939000000))
    h10_blk = 8.0 * (t_st + t_op + t_pu + t_eq + t_fw + t_rv + t_f14 + t_dfs)
    n_cen, df_cen, z_999 = 1048576.0, 1048575.0, 3.090232
    var_mult = df_cen / (df_cen * ((1.0 - 2.0 / (9.0 * df_cen) - z_999 * math.sqrt(2.0 / (9.0 * df_cen))) ** 3))
    h8_ucb999 = 8.0 * sum(
        bernstein_tail((mu + z_999 * sd / math.sqrt(n_cen)) * blk, (sd ** 2) * var_mult * blk, bmax, float(cap))
        for mu, sd, bmax, cap in (
            (377.6498, 504.7399, 16384.0, 3360000000), (259.9986, 352.7727, 16384.0, 2312000000),
            (59.1707, 76.6656, 8192.0, 527000000), (4.5381, 13.4521, 1024.0, 41120000),
            (147.2435, 437.1812, 98304.0, 1334000000), (145.2198, 430.4670, 98304.0, 1316000000),
            (0.9995, 7.5825, 2048.0, 9222000), (434.7694, 1593.9896, 131072.0, 3939000000),
        )
    )
    h10_tot = h10_f13 + h10_eq11 + h10_r10 + h10_r6 + h10_s3 + h10_r10_dfs + h10_out_r14 + h10_blk
    eps_sum = a4a + f5_cap + g1_cap + h11 + h10_tot
    N_CONSEC = 64
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:h4cap7:{i}".encode()).digest()
        dig2 = hashlib.sha256(f"{it['seed']}:h1w15:{i}".encode()).digest()
        b0 = list(struct.unpack_from("<16I", dig + dig2, 0))
        b0_15 = b0[:15]; w15_0 = b0[15]
        s15 = IV
        for r in range(15):
            s15 = sf(s15, b0_15[r], r)
        b0_2 = list(b0); b0_2[15] = (w15_0 + (i & 63)) & M
        s_full = IV
        for r in range(16):
            s_full = sf(s_full, b0_2[r], r)
        t1_b = (s15[7] + S1(s15[4]) + ((s15[4] & s15[5]) ^ ((~s15[4] & M) & s15[6])) + K[15] + w15_0) & M
        t2_b = (S0(s15[0]) + ((s15[0] & s15[1]) ^ (s15[0] & s15[2]) ^ (s15[1] & s15[2]))) & M
        hoist_ok = 1 if (s_full[0] == ((t1_b + t2_b + (i & 63)) & M) and s_full[4] == ((s15[3] + t1_b + (i & 63)) & M)) else 0
        cvs = []; pop_sum = 0; lo4_bins = [0] * 16; k40_eq_ok = 1; hit_lo4 = 0
        tv = b0[0]; tv_fold = (tv - K[40]) & M; tgt_lo4 = tv & 15
        for j in range(N_CONSEC):
            cv1, a40_full = compress41_from_s15(b0_15, (w15_0 + j) & M, s15)
            cvs.append(cv1)
            pop_sum += cv1[0].bit_count()
            lo4_bins[cv1[0] & 15] += 1
            if (cv1[0] & 15) == tgt_lo4:
                hit_lo4 += 1
            a40_pre = (a40_full - K[40]) & M
            if (a40_pre == tv_fold) != (a40_full == tv):
                k40_eq_ok = 0
        adj_hd0 = sum((cvs[j][0] ^ cvs[j + 1][0]).bit_count() for j in range(N_CONSEC - 1)) / float(N_CONSEC - 1)
        adj_hd8 = sum(sum((cvs[j][k] ^ cvs[j + 1][k]).bit_count() for k in range(8)) for j in range(N_CONSEC - 1)) / float(N_CONSEC - 1)
        lo4_chi2 = sum((c - N_CONSEC / 16.0) ** 2 / (N_CONSEC / 16.0) for c in lo4_bins)
        lo8_bday_coll = N_CONSEC - len(set(cv[0] & 255 for cv in cvs))
        k40_ok = 1 if ((b0[1] == ((tv - K[40]) & M)) == (((b0[1] + K[40]) & M) == tv)) and k40_eq_ok else 0
        obs = {
            "hoist_s16_ok": hoist_ok,
            "k40_fold_ok": k40_ok,
            "h1_cv0_pop_mean": round(pop_sum / float(N_CONSEC), 4),
            "h1_cv0_adj_xor_hd": round(adj_hd0, 4),
            "h1_cv256_adj_xor_hd": round(adj_hd8, 4),
            "h1_cv0_lo4_chi2": round(lo4_chi2, 4),
            "h1_cv0_lo4_hits": hit_lo4,
            "h1_cv0_lo8_bday_coll": lo8_bday_coll,
            "a4a_e5": round(a4a * 1e5, 4),
            "f5_cap_e8": round(f5_cap * 1e8, 4),
            "h11_e6": round(h11 * 1e6, 4),
            "h10_f13_e11": round(h10_f13 * 1e11, 4),
            "h10_tot_e6": round(h10_tot * 1e6, 4),
            "eps_sum_e5": round(eps_sum * 1e5, 4),
            "h8_ucb999_log10": round(math.log10(h8_ucb999), 2),
        }
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
