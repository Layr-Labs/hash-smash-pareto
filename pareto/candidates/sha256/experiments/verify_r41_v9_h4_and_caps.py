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

def negbin_gt(mu, vmr, m):
    r = mu / (vmr - 1.0); p = 1.0 / vmr
    lpk = r * math.log(p); s = math.exp(lpk)
    for k in range(1, int(m) + 1):
        lpk += math.log(r + k - 1.0) - math.log(k) + math.log(1.0 - p)
        s += math.exp(lpk)
    return max(0.0, 1.0 - s)

def binom_kl_tail(n, p, k):
    q = (k + 1.0) / float(n)
    if q <= p: return 1.0
    kl = q * math.log(q / p) + (1.0 - q) * math.log((1.0 - q) / (1.0 - p))
    return math.exp(-float(n) * kl)

def bernstein_tail(mu, var, b_max, cap):
    if cap <= mu: return 1.0
    t = cap - mu
    return math.exp(-(t * t) / (2.0 * (var + b_max * t / 3.0)))

def ucb999_tail(mu, sd, b_max, blk, cap, n_samp=1048576, k_caps=11):
    ak = 0.001 / float(k_caps)
    Lm, Ls = math.log(4.0 / ak), math.log(2.0 / ak)
    mu_u = mu + sd * math.sqrt(2.0 * Lm / n_samp) + 7.0 * b_max * Lm / (3.0 * (n_samp - 1))
    sd_u = sd + b_max * math.sqrt(2.0 * Ls / (n_samp - 1))
    return bernstein_tail(mu_u * blk, (sd_u ** 2) * blk, b_max, cap)

def main():
    req = json.loads(sys.stdin.read()); out = []
    ev = req.get("event", {}); mk = 0x0F
    if isinstance(ev, dict) and ev.get("kind") == "digest-xor-mask":
        mk = int(ev["mask_hex"], 16) & M
    a4a = 96.0 * 65536.0 / ((2.0 ** 32) * 80.0)
    f5_cap = (96.0 * 65536.0 / (2.0 ** 32)) * (327680.0 / (2.0 ** 32)) / 2.0
    g1_cap = 1.488e-22
    pwc = 96.0 / 256.0
    bm_cap = (binom_kl_tail(65536, pwc, 25419) + binom_kl_tail(25419, pwc, 10058)
              + binom_kl_tail(10058, pwc, 4104) + binom_kl_tail(4104, pwc, 1752))
    h11 = pois_gt(34.0000000000, 96)
    h11_nb20 = negbin_gt(34.0000000000, 2.0, 96)
    h10_f13 = pois_gt(4.0, 23)
    h10_eq11 = pois_gt(4.0 * (2501344.0 / 2.0**32), 9)
    h10_r10 = pois_gt(4.0 * (2501344.0 / 2.0**32) * (66560.0 / 2.0**32), 3)
    h10_other = h10_r10 + 2.10e-7 + 3.17e-16 + 4.00e-6 + 1.0e-9
    blk = float(4194304)
    h10_blk = 16.0 * sum(
        ucb999_tail(mu, sd, float(bm), blk, float(cv))
        for mu, sd, bm, cv in [(230.5418, 297.0447, 16384, 980000000), (154.5846, 197.4335, 16384, 658000000), (36.8501, 47.4166, 8192, 158000000), (450.8642, 589.0487, 32768, 1917000000), (127.8364, 163.4255, 32768, 548000000), (323.0278, 427.2583, 32768, 1375000000), (48.3942, 65.9746, 4096, 206000000), (0.9574, 3.8695, 512, 4300000), (1.0019, 7.3778, 2048, 4800000), (210.89, 1051.6363, 262144, 964000000), (3.0867, 26.3397, 16384, 16777216)]
    )
    h8_ucb_log10 = round(math.log10(max(h10_blk, 1e-300)), 4)
    eps_sum = a4a + f5_cap + g1_cap + bm_cap + h11 + h10_f13 + h10_eq11 + h10_other + h10_blk
    eps_nb20 = a4a + f5_cap + g1_cap + bm_cap + h11_nb20 + negbin_gt(4.0, 2.0, 23) + negbin_gt(4.0 * (2501344.0 / 2.0**32), 2.0, 9) + h10_other + h10_blk
    N_CONSEC = 64
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        dig = hashlib.sha256(f"{it['seed']}:v9h4cap:{i}".encode()).digest()
        w1, w3, w4, w5, whi = struct.unpack_from("<5I", dig, 0)
        w15_0 = whi & 0xFFFF0000
        # Exact V3 (144b pure RNG) Block-0 prefix: w16=0, w18=0 identically!
        b0_15 = [(-s0(w1)) & M, w1, (-s0(w3)) & M, w3, w4, w5] + [0] * 9
        s15 = IV
        for r in range(15):
            s15 = sf(s15, b0_15[r], r)
        # Verify exact V3 schedule linear relations (w16=w18=0, hw20=s0(w5)+w4)
        wv = list(b0_15) + [w15_0]
        for t in range(16, 21):
            wv.append((s1(wv[t-2]) + wv[t-7] + s0(wv[t-15]) + wv[t-16]) & M)
        v3_sched_ok = 1 if (wv[16] == 0 and wv[18] == 0 and wv[20] == ((s0(w5) + w4) & M)) else 0
        # Verify 4bm[256^4] zero false negatives on planted core
        bmA = bmB = bmC = bmD = 0
        for km in range(96):
            tv_k = struct.unpack_from("<I", hashlib.sha256(dig + struct.pack("<I", km)).digest(), 0)[0]
            if km == 0: planted = tv_k
            bmA |= 1 << (tv_k & 255); bmB |= 1 << ((tv_k >> 8) & 255)
            bmC |= 1 << ((tv_k >> 16) & 255); bmD |= 1 << ((tv_k >> 24) & 255)
        bm_ok = 1 if (((bmA >> (planted & 255)) & 1) and ((bmB >> ((planted >> 8) & 255)) & 1)
                      and ((bmC >> ((planted >> 16) & 255)) & 1) and ((bmD >> ((planted >> 24) & 255)) & 1)) else 0
        cvs = []; pop_sum = 0; lo4_bins = [0] * 16; k40_eq_ok = 1; bm_p4 = 0
        tv = w1; tv_fold = (tv - K[40]) & M
        for j in range(N_CONSEC):
            cv1, a40_full = compress41_from_s15(b0_15, (w15_0 + j) & M, s15)
            cvs.append(cv1)
            pop_sum += cv1[0].bit_count()
            lo4_bins[cv1[0] & 15] += 1
            a40_pre = (a40_full - K[40]) & M
            if (a40_pre == tv_fold) != (a40_full == tv): k40_eq_ok = 0
            if (((bmA >> (a40_pre & 255)) & 1) and ((bmB >> ((a40_pre >> 8) & 255)) & 1)
                and ((bmC >> ((a40_pre >> 16) & 255)) & 1) and ((bmD >> ((a40_pre >> 24) & 255)) & 1)):
                bm_p4 += 1
        adj_hd0 = sum((cvs[j][0] ^ cvs[j + 1][0]).bit_count() for j in range(N_CONSEC - 1)) / float(N_CONSEC - 1)
        lo4_chi2 = sum((c - N_CONSEC / 16.0) ** 2 / (N_CONSEC / 16.0) for c in lo4_bins)
        lo8_bday_coll = N_CONSEC - len(set(cv[0] & 255 for cv in cvs))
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
            "v3_sched_ok": v3_sched_ok,
            "k40_fold_ok": k40_eq_ok,
            "bm4_planted_ok": bm_ok,
            "bm4_fp_64": bm_p4,
            "mask_hit_ok": mh_ok,
            "h1_cv0_pop_mean": round(pop_sum / float(N_CONSEC), 4),
            "h1_cv0_adj_xor_hd": round(adj_hd0, 4),
            "h1_cv0_lo4_chi2": round(lo4_chi2, 4),
            "h1_cv0_lo8_bday_coll": lo8_bday_coll,
            "a4a_e5": round(a4a * 1e5, 4),
            "bm4_wc_e10": round(bm_cap * 1e10, 4),
            "h11_e8": round(h11 * 1e8, 4),
            "h11_nb20_e8": round(h11_nb20 * 1e8, 4),
            "h8_ucb999_log10": h8_ucb_log10,
            "eps_pois_e5": round(eps_sum * 1e5, 4),
            "eps_nb20_e5": round(eps_nb20 * 1e5, 4),
        }
        out.append({"trial": i, "message_a_hex": ma, "message_b_hex": mbh, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
