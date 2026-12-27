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
PAD1 = (0x80000000,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x200)

M_CORES = 96
LAM_LCB = 34.0
CAP_A40 = 98
CAP_F13 = 72
CAP_EQ11 = 16
CAP_R10 = 4
CAP_BM1, CAP_BM2, CAP_BM3, CAP_BM4 = (25418,10057,4102,1750)
BLK_SPECS = [(3519.19, 2637.3595, 65536, 944000000), (2306.0906, 1724.6441, 65536, 620000000), (544.0174, 414.6889, 16384, 147000000), (6818.0817, 5132.0292, 131072, 1830000000), (1898.7644, 1411.0589, 65536, 511000000), (4919.3173, 3727.7601, 131072, 1322000000), (717.9978, 557.5253, 16384, 193000000), (15.1903, 19.8106, 2048, 4250000), (15.9034, 33.4954, 6144, 4850000), (3343.343, 5208.3349, 1048576, 982000000), (49.098, 116.6824, 32768, 16000000), (32.833, 18.9112, 91, 8750000), (10226.7757, 7701.9116, 262144, 2748000000), (3409.0487, 2569.5939, 98304, 917000000), (62.7285, 36.3022, 149, 17000000), (35.8993, 23.1041, 128, 9600000)]

def sf(st, w, r):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)

def compress41_from_s15_fast(b0_15, w15, s15):
    W = list(b0_15) + [w15]; Mm = M
    for t in range(16, 41):
        x = W[t-15]; y = W[t-2]
        v0 = (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & Mm
        v1 = (((y >> 17) | (y << 15)) ^ ((y >> 19) | (y << 13)) ^ (y >> 10)) & Mm
        W.append((v1 + W[t-7] + v0 + W[t-16]) & Mm)
    a,b,c,d,e,f,g,h = s15; Kk = K
    for r in range(15, 41):
        S1e = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        S0a = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t1 = (h + S1e + ((e & f) ^ ((~e) & g)) + Kk[r] + W[r]) & Mm
        t2 = (S0a + ((a & b) ^ (a & c) ^ (b & c))) & Mm
        h = g; g = f; f = e; e = (d + t1) & Mm; d = c; c = b; b = a; a = (t1 + t2) & Mm
    return ((IV[0]+a)&Mm,(IV[1]+b)&Mm,(IV[2]+c)&Mm,(IV[3]+d)&Mm,(IV[4]+e)&Mm,(IV[5]+f)&Mm,(IV[6]+g)&Mm,(IV[7]+h)&Mm), a

def cr41_pad(cv, blk):
    W = list(blk); Mm = M
    for t in range(16, 41):
        x = W[t-15]; y = W[t-2]
        v0 = (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & Mm
        v1 = (((y >> 17) | (y << 15)) ^ ((y >> 19) | (y << 13)) ^ (y >> 10)) & Mm
        W.append((v1 + W[t-7] + v0 + W[t-16]) & Mm)
    a,b,c,d,e,f,g,h = cv; Kk = K
    for r in range(41):
        S1e = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        S0a = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t1 = (h + S1e + ((e & f) ^ ((~e) & g)) + Kk[r] + W[r]) & Mm
        t2 = (S0a + ((a & b) ^ (a & c) ^ (b & c))) & Mm
        h = g; g = f; f = e; e = (d + t1) & Mm; d = c; c = b; b = a; a = (t1 + t2) & Mm
    return ((cv[0]+a)&Mm,(cv[1]+b)&Mm,(cv[2]+c)&Mm,(cv[3]+d)&Mm,(cv[4]+e)&Mm,(cv[5]+f)&Mm,(cv[6]+g)&Mm,(cv[7]+h)&Mm)

def pois_gt_log(lam, m):
    if lam <= 0.0: return 0.0
    ll = math.log(lam); s = 0.0
    for k in range(m + 1, m + 300):
        t = math.exp(-lam + k * ll - math.lgamma(k + 1.0))
        s += t
        if t < 1e-22 * max(s, 1e-300): break
    return min(1.0, s)

def negbin_gt(mu, vmr, m):
    r = mu / (vmr - 1.0); p = 1.0 / vmr
    lpk = r * math.log(p); s = math.exp(lpk)
    for k in range(1, int(m) + 1):
        lpk += math.log(r + k - 1.0) - math.log(k) + math.log(1.0 - p)
        s += math.exp(lpk)
    return max(0.0, 1.0 - s)

def polya_aeppli_gt(mu, c, m):
    p = 1.0 / c; q = 1.0 - p; lc = mu / c
    tot = math.exp(-lc)
    for k in range(1, int(m) + 1):
        sk = 0.0
        for j in range(1, k + 1):
            lp = -lc + j * math.log(lc) - math.lgamma(j + 1.0) + math.lgamma(k) - math.lgamma(j) - math.lgamma(k - j + 1.0) + j * math.log(p) + (k - j) * math.log(q)
            sk += math.exp(lp)
        tot += sk
    return max(0.0, 1.0 - tot)

def binom_kl_tail(n, p, k):
    q = (k + 1.0) / float(n)
    if q <= p: return 1.0
    kl = q * math.log(q / p) + (1.0 - q) * math.log((1.0 - q) / (1.0 - p))
    return math.exp(-float(n) * kl)

def bernstein_tail(mu, var, b_max, cap):
    if cap <= mu: return 1.0
    t = cap - mu
    return math.exp(-(t * t) / (2.0 * (var + b_max * t / 3.0)))

def ucb999_tail(mu, sd, b_max, blk, cap, n_samp, k_caps):
    ak = 0.001 / float(k_caps)
    Lm, Ls = math.log(4.0 / ak), math.log(2.0 / ak)
    mu_u = mu + sd * math.sqrt(2.0 * Lm / n_samp) + 7.0 * b_max * Lm / (3.0 * max(1, n_samp - 1))
    sd_u = sd + b_max * math.sqrt(2.0 * Ls / max(1, n_samp - 1))
    return bernstein_tail(mu_u * blk, (sd_u ** 2) * blk, b_max, cap)

def main():
    req = json.loads(sys.stdin.read()); out = []
    ev = req.get("event", {}); mk = 0x0F
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mk = int(ev["mask_hex"], 16) & M
    a4a = float(M_CORES) * 65536.0 / ((2.0 ** 32) * float(CAP_A40))
    f5_cap = (float(M_CORES) * 65536.0 / (2.0 ** 32)) * (327680.0 / (2.0 ** 32)) / 2.0
    g1_cap = 1.488e-22
    pwc = float(M_CORES) / 256.0
    bm_cap = (binom_kl_tail(65536, pwc, CAP_BM1) + binom_kl_tail(CAP_BM1, pwc, CAP_BM2)
              + binom_kl_tail(CAP_BM2, pwc, CAP_BM3) + binom_kl_tail(CAP_BM3, pwc, CAP_BM4))
    mu_f13 = 16.0
    mu_eq = mu_f13 * (2501344.0 / 2.0 ** 32)
    h10_r10 = pois_gt_log(mu_eq * (66560.0 / 2.0 ** 32), CAP_R10 - 1)
    h10_other = h10_r10 + 2.10e-7 + 3.17e-16 + 4.00e-6 + 1.0e-9
    h10_blk = 64.0 * sum(
        ucb999_tail(mu, sd, float(bm), 262144.0, float(cv), 262144, 16)
        for mu, sd, bm, cv in BLK_SPECS
    )
    ref_pois = a4a + f5_cap + g1_cap + bm_cap + pois_gt_log(LAM_LCB, M_CORES) + pois_gt_log(mu_f13, CAP_F13 - 1) + pois_gt_log(mu_eq, CAP_EQ11 - 1) + h10_other + h10_blk
    ref_nb20 = a4a + f5_cap + g1_cap + bm_cap + negbin_gt(LAM_LCB, 2.0, M_CORES) + negbin_gt(mu_f13, 2.0, CAP_F13 - 1) + negbin_gt(mu_eq, 2.0, CAP_EQ11 - 1) + h10_other + h10_blk
    ref_pa25 = a4a + f5_cap + g1_cap + bm_cap + polya_aeppli_gt(LAM_LCB, 2.5, M_CORES) + polya_aeppli_gt(mu_f13, 2.5, CAP_F13 - 1) + polya_aeppli_gt(mu_eq, 2.5, CAP_EQ11 - 1) + h10_other + h10_blk
    N_WIN = 4
    N_CONSEC = 64
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig0 = hashlib.sha256(f"{it['seed']}:v10h4:{i}".encode()).digest()
        bmA = bmB = bmC = bmD = 0
        bank_a40 = set()
        planted = 0
        for km in range(M_CORES):
            tv_k = struct.unpack_from("<I", hashlib.sha256(dig0 + struct.pack("<I", km)).digest(), 0)[0]
            if km == 0: planted = tv_k
            bank_a40.add(tv_k)
            bmA |= 1 << (tv_k & 255); bmB |= 1 << ((tv_k >> 8) & 255)
            bmC |= 1 << ((tv_k >> 16) & 255); bmD |= 1 << ((tv_k >> 24) & 255)
        bm_ok = 1 if (((bmA >> (planted & 255)) & 1) and ((bmB >> ((planted >> 8) & 255)) & 1)
                      and ((bmC >> ((planted >> 16) & 255)) & 1) and ((bmD >> ((planted >> 24) & 255)) & 1)) else 0
        v3_sched_ok = 1; k40_eq_ok = 1; cap_trips = 0
        bm1_ws = []; bm4_tot = 0; a40_tot = 0; toy_arr_tot = 0
        pop_sum = 0; hd_sum = 0; hd_cnt = 0
        ma = mbh = None; mh_ok = 0
        toy_tgt = dig0[0]
        for wn in range(N_WIN):
            dw = hashlib.sha256(dig0 + struct.pack("<I", 0x100 + wn)).digest()
            w1, w3, w4, w5, whi = struct.unpack_from("<5I", dw, 0)
            w15_0 = whi & 0xFFFF0000
            b0_15 = [(-s0(w1)) & M, w1, (-s0(w3)) & M, w3, w4, w5] + [0] * 9
            s15 = IV
            for r in range(15):
                s15 = sf(s15, b0_15[r], r)
            wv = list(b0_15) + [w15_0]
            for t in range(16, 21):
                wv.append((s1(wv[t-2]) + wv[t-7] + s0(wv[t-15]) + wv[t-16]) & M)
            if not (wv[16] == 0 and wv[18] == 0 and wv[20] == ((s0(w5) + w4) & M)):
                v3_sched_ok = 0
            tv = w1; tv_fold = (tv - K[40]) & M
            b1 = b2 = b3 = b4 = a40_w = 0; prev_cv0 = None; h0 = None
            for j in range(N_CONSEC):
                cv1, a40_full = compress41_from_s15_fast(b0_15, (w15_0 | j) & M, s15)
                cv0 = cv1[0]
                if j == 0 and wn == 0: h0 = cr41_pad(cv1, PAD1)
                pop_sum += cv0.bit_count()
                if prev_cv0 is not None:
                    hd_sum += (cv0 ^ prev_cv0).bit_count(); hd_cnt += 1
                prev_cv0 = cv0
                if (cv0 & 255) == toy_tgt: toy_arr_tot += 1
                a40_pre = (a40_full - K[40]) & M
                if (a40_pre == tv_fold) != (a40_full == tv): k40_eq_ok = 0
                if (bmA >> (a40_pre & 255)) & 1:
                    b1 += 1
                    if (bmB >> ((a40_pre >> 8) & 255)) & 1:
                        b2 += 1
                        if (bmC >> ((a40_pre >> 16) & 255)) & 1:
                            b3 += 1
                            if (bmD >> ((a40_pre >> 24) & 255)) & 1:
                                b4 += 1
                                if a40_pre in bank_a40: a40_w += 1
                if wn == 0 and j > 0 and ma is None:
                    hj = cr41_pad(cv1, PAD1)
                    if ((h0[7] ^ hj[7]) & mk) == 0:
                        ma = struct.pack(">16I", *b0_15, w15_0).hex()
                        mbh = struct.pack(">16I", *b0_15, (w15_0 | j) & M).hex()
                        mh_ok = 1
            bm1_ws.append(b1); bm4_tot += b4; a40_tot += a40_w
            if b1 > 48 or b2 > 32 or b3 > 20 or b4 > 12 or a40_w > 2: cap_trips += 1
        bm1_mu = sum(bm1_ws) / float(N_WIN)
        bm1_var = sum((x - bm1_mu) ** 2 for x in bm1_ws) / float(N_WIN - 1)
        bm1_fano = (bm1_var / bm1_mu) if bm1_mu > 0.0 else 0.0
        p_emp = bm1_mu / 64.0
        live_bm1_t = binom_kl_tail(65536, max(1e-6, p_emp), CAP_BM1)
        obs = {
            "v3_sched_ok": v3_sched_ok,
            "k40_fold_ok": k40_eq_ok,
            "bm4_planted_ok": bm_ok,
            "mask_hit_ok": mh_ok,
            "live_cap_trips": cap_trips,
            "live_bm1_rate": round(bm1_mu / 64.0, 4),
            "live_bm1_fano_vm": round(bm1_fano, 4),
            "live_bm4_hits_256": bm4_tot,
            "live_a40_hits_256": a40_tot,
            "live_toy_arr_hits": toy_arr_tot,
            "live_bm1_kl_l10": round(math.log10(max(live_bm1_t, 1e-300)), 4),
            "h1_cv0_pop_mean": round(pop_sum / float(N_WIN * N_CONSEC), 4),
            "h1_cv0_adj_xor_hd": round(hd_sum / float(hd_cnt), 4),
            "ref_pois_e5": round(ref_pois * 1e5, 4),
            "ref_nb20_e5": round(ref_nb20 * 1e5, 4),
            "ref_pa25_e5": round(ref_pa25 * 1e5, 4),
        }
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
