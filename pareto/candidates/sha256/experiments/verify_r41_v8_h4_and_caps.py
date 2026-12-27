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

PAD1 = (0x80000000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x200)
def cr41_pad(cv, blk):
    w = list(blk)
    for t in range(16, 41):
        w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M)
    s = cv
    for r in range(41):
        s = sf(s, w[r], r)
    return tuple((cv[j] + s[j]) & M for j in range(8))

def pois_gt(lam, m):
    p = math.exp(-lam); s = p; t = p
    for k in range(1, m + 1):
        t *= lam / k; s += t
    return max(0.0, 1.0 - s)

def bernstein_tail(mu, var, b_max, cap):
    if cap <= mu: return 1.0
    t = cap - mu
    return math.exp(-(t * t) / (2.0 * (var + b_max * t / 3.0)))

def ucb999_tail(mu, sd, b_max, blk, cap, n_samp=1048576, k_caps=7):
    alpha_k = 0.001 / float(k_caps)
    L_mu = math.log(4.0 / alpha_k)
    L_sd = math.log(2.0 / alpha_k)
    mu_u = mu + sd * math.sqrt(2.0 * L_mu / n_samp) + 7.0 * b_max * L_mu / (3.0 * (n_samp - 1))
    sd_u = sd + b_max * math.sqrt(2.0 * L_sd / (n_samp - 1))
    return bernstein_tail(mu_u * blk, (sd_u ** 2) * blk, b_max, cap)

def main():
    req = json.loads(sys.stdin.read()); out = []
    ev = req.get("event", {}); mk = 0x0F
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mk = int(ev["mask_hex"], 16) & M
    a4a = 64.0 * 65536.0 / ((2.0 ** 32) * 44.0)
    f5_cap = (64.0 * 65536.0 / (2.0 ** 32)) * (327680.0 / (2.0 ** 32)) / 2.0
    g1_cap = 1.488e-22
    h11 = pois_gt(25.5000000000, 64)
    h10_f13 = pois_gt(4.0, 23)
    h10_eq11 = pois_gt(4.0 * (2501344.0 / 2.0**32), 7)
    h10_r10 = pois_gt(4.0 * (2501344.0 / 2.0**32) * (66560.0 / 2.0**32), 3)
    h10_r6 = 2.10e-7
    h10_s3 = 3.17e-16
    h10_r10_dfs = 4.00e-6
    h10_out_r14 = 1.0e-9
    blk = float(4194304)
    u_st = ucb999_tail(377.0523, 502.0042, 16384.0, blk, float(1692200000))
    u_op = ucb999_tail(259.5935, 350.809, 16384.0, blk, float(1165100000))
    u_pu = ucb999_tail(59.0714, 76.2268, 8192.0, blk, float(265200000))
    u_eq = ucb999_tail(4.5238, 13.398, 1024.0, blk, float(20900000))
    u_f14 = ucb999_tail(0.9858, 7.5307, 2048.0, blk, float(4700000))
    u_dfs = ucb999_tail(600.335, 2168.0814, 262144.0, blk, float(2820200000))
    u_f13d = ucb999_tail(3.023, 26.728, 16384.0, blk, float(16777216))
    h10_blk = 16.0 * (u_st + u_op + u_pu + u_eq + u_f14 + u_dfs + u_f13d)
    h8_ucb_log10 = round(math.log10(max(h10_blk, 1e-300)), 4)
    h10_tot = h10_f13 + h10_eq11 + h10_r10 + h10_r6 + h10_s3 + h10_r10_dfs + h10_out_r14 + h10_blk
    eps_sum = a4a + f5_cap + g1_cap + h11 + h10_tot
    N_CONSEC = 64
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:h4cap8:{i}".encode()).digest()
        dig2 = hashlib.sha256(f"{it['seed']}:h1w15v8:{i}".encode()).digest()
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
        # Emit first distinct 64-byte Block-0 pair matching 41R digest-xor-mask
        h0 = cr41_pad(cvs[0], PAD1)
        ma = mbh = None; mh_ok = 0
        for j in range(1, N_CONSEC):
            hj = cr41_pad(cvs[j], PAD1)
            if ((h0[7] ^ hj[7]) & mk) == 0:
                ma = struct.pack(">16I", *b0_15, w15_0).hex()
                mbh = struct.pack(">16I", *b0_15, (w15_0 + j) & M).hex()
                mh_ok = 1
                break
        obs = {
            "hoist_s16_ok": hoist_ok,
            "k40_fold_ok": k40_ok,
            "mask_hit_ok": mh_ok,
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
            "h8_ucb999_log10": h8_ucb_log10,
            "h10_tot_e6": round(h10_tot * 1e6, 4),
            "eps_sum_e5": round(eps_sum * 1e5, 4),
        }
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
