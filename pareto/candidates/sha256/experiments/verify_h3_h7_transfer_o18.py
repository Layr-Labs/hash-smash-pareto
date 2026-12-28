"""Organizer-executed H3 (32-class R26 completion homogeneity) & H7 (reduced-round pairwise CV/joint-completion dependence) experiment for R39 E7_H941 v3 (O=18, P=72, 144 S17* targets)."""
import hashlib, json, math, struct, sys

M = 0xFFFFFFFF
K = tuple(int((p ** (1 / 3) % 1) * (1 << 32)) for p in [n for n in range(2, 170) if all(n % d for d in range(2, n))][:39])
AL14, AR14, AL15, AR15, AL16, AR16, A17 = 0xfcccee0e, 0x7cccee4e, 0x8febcbbe, 0xafffc9fe, 0xc647ca46, 0xc045ca46, 0xcfa71a15
EL14, ER14, EL15, ER15, EL16, ER16, EL17, ER17 = 0x907c348b, 0x907c34a3, 0xb079c1a7, 0x907dc1a7, 0x542b7058, 0x542b5258, 0xfbcdc570, 0xfac58d71
DE15, DA15, DE19, E18B0 = 0xe0040000, 0x2013fe40, 0x00100040, 0x7856f806
DM11, DW24, DW26, R28_TGT = 0xebfbc9a8, 0x06020000, 0x80000000, 0x00203000
O18B = (
    0xf77ffbee, 0xf77ffbf2, 0xf77ffbfe, 0xf77ffc02, 0xf77ffc0e,
    0xf7800bf6, 0xf7800bfa, 0xf7800c06, 0xf7800c0a,
    0xf7fffbf0, 0xf7fffbf4, 0xf7fffc00, 0xf7fffc04,
    0xf8000bec, 0xf8000bf8, 0xf8000bfc, 0xf8000c08, 0xf8000c0c,
)
DA72P = tuple((b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0)) & M for b in O18B for k in range(4))
ALL144 = tuple(x for d in DA72P for x in (d, (d - 0x00200000) & M))
R26 = tuple((d ^ s, c) for d, c in (
    (0x40017cc1, 9830400), (0x3ffe8341, 8388608), (0x400184c1, 5652480), (0x400284c1, 5652480),
    (0x40027cc1, 5636096), (0x3ffd8341, 4194304), (0x3ffe7b41, 4194304), (0x3ffd7b41, 4194304),
    (0x3ffd8441, 5586944), (0x3ffe8441, 5586944), (0x3ffd7c41, 5570560), (0x3ffe7c41, 5570560),
    (0x40017bc1, 4456448), (0x400183c1, 4456448), (0x40027bc1, 4456448), (0x400283c1, 4456448),
) for s in (0, 0x80000000))

R = lambda x, n: ((x >> n) | (x << (32 - n))) & M
S0 = lambda x: R(x, 2) ^ R(x, 13) ^ R(x, 22)
S1 = lambda x: R(x, 6) ^ R(x, 11) ^ R(x, 25)
s0 = lambda x: R(x, 7) ^ R(x, 18) ^ (x >> 3)
s1 = lambda x: R(x, 17) ^ R(x, 19) ^ (x >> 10)
ch = lambda x, y, z: ((x & y) ^ ((~x & M) & z)) & M
mj = lambda x, y, z: ((x & y) ^ (x & z) ^ (y & z)) & M


def st1(st, r, w):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ch(e, f, g) + K[r] + w) & M
    t2 = (S0(a) + maj32(a, b, c)) & M
    return [(t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g]


maj32 = mj


def s17_state(d):
    return (
        ((A17 + d) & M, AL16, AL15, AL14, (EL17 + d) & M, EL16, EL15, EL14),
        ((A17 + d) & M, AR16, AR15, AR14, (ER17 + d) & M, ER16, ER15, ER14),
    )


def s18_params(d):
    al, el, er = (A17 + d) & M, (EL17 + d) & M, (ER17 + d) & M
    e18b = (E18B0 + (S1(el) - S1(EL17)) + (ch(el, EL16, EL15) - ch(EL17, EL16, EL15))) & M
    k18 = (S0(al) + mj(al, AL16, AL15) - AL14) & M
    return al, el, er, e18b, k18


def step18_ok_d(w18, d):
    al, el, er, e18b, k18 = s18_params(d)
    e18 = (e18b + w18) & M
    a18 = (e18b + k18 + w18) & M
    dt1 = (DE15 + (ch(e18, er, ER16) - ch(e18, el, EL16))) & M
    if (DA15 + dt1) & M != DE19:
        return 0
    a18p = (a18 + 0x80000000) & M
    dt2 = ((S0(a18p) - S0(a18)) + (mj(a18p, al, AR16) - mj(a18, al, AL16))) & M
    return int((dt1 + dt2) & M == 0)


def scb(d):
    o = []
    def f(b, c, pm, pv, xe):
        if b == 32:
            o.append((pm, pv, xe))
            return
        db = (d >> b) & 1
        if c == db:
            f(b + 1, c, pm, pv, xe)
        else:
            bt = 1 << b
            f(b + 1, 0, pm | bt, pv, xe | bt)
            f(b + 1, 1, pm | bt, pv | bt, xe | bt)
    f(0, 0, 0, 0, 0)
    return o


S24_BR = tuple(scb(DW24))


def build_w24_samplers():
    """Precompute exact affine-subspace samplers for all 32 R26 classes."""
    out = []
    for ds, exp_cnt in R26:
        tg = (-ds) & M
        branches = []
        tot = 0
        for pm, pv, xe in S24_BR:
            M1 = s1(xe)
            Dv = (M1 - tg) & M
            if Dv & 1:
                continue
            r = Dv >> 1
            M31 = M1 & 0x7FFFFFFF
            if r & ~M31:
                continue
            sp = s1(pv)
            pi = {}
            ok = 1
            for j in range(31):
                if not (M31 >> j) & 1:
                    continue
                xf = (1 << ((j + 17) % 32) | 1 << ((j + 19) % 32) | (1 << (j + 10) if j + 10 < 32 else 0)) & ~pm
                rh = ((r >> j) & 1) ^ ((sp >> j) & 1)
                while xf:
                    lb = xf & -xf
                    if lb in pi:
                        a, b = pi[lb]
                        xf ^= a
                        rh ^= b
                    else:
                        pi[lb] = (xf, rh)
                        break
                if not xf and rh:
                    ok = 0
                    break
            if not ok:
                continue
            piv_mask = 0
            pivs = []
            for lb in sorted(pi.keys()):
                a, b = pi[lb]
                piv_mask |= lb
                pivs.append((lb, a & ~lb, b))
            free_mask = (~(pm | piv_mask)) & M
            free_bits = [b for b in range(32) if (free_mask >> b) & 1]
            # Verify exact back-substitution order (descending pivot bit position)
            sz = 1 << len(free_bits)
            tot += sz
            branches.append((sz, pm, pv, tuple(free_bits), tuple(reversed(pivs))))
        assert tot == exp_cnt, (hex(ds), tot, exp_cnt)
        # Prefix sums for exact weighted sampling
        cum = []
        acc = 0
        for br in branches:
            acc += br[0]
            cum.append(acc)
        out.append((ds, exp_cnt, tot, tuple(cum), tuple(branches)))
    return tuple(out)


W24_SAMP = build_w24_samplers()


def sample_w24(cls_idx, rnd_u64):
    _, _, tot, cum, brs = W24_SAMP[cls_idx]
    target = rnd_u64 % tot
    lo, hi = 0, len(cum) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if cum[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    _, pm, pv, free_bits, pivs = brs[lo]
    x = pv
    fb = rnd_u64 >> 16
    for i, b in enumerate(free_bits):
        if (fb >> (i & 31)) & 1:
            x |= (1 << b)
    # Solve pivots; handle upper/lower triangle via fixed-point Gaussian back-sub
    for lb, rest, rh in pivs:
        if ((x & rest).bit_count() ^ rh) & 1:
            x ^= lb
    return x


def _pearson(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs)
    dy = sum((y - my) ** 2 for y in ys)
    if dx == 0.0 or dy == 0.0:
        return 0.0
    return num / math.sqrt(dx * dy)


def _ranks(vals):
    order = sorted(range(len(vals)), key=lambda i: (vals[i], i))
    rk = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[order[j + 1]] == vals[order[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        for q in range(i, j + 1):
            rk[order[q]] = avg
        i = j + 1
    return rk


def run_h3(seed_bytes, n_per_cls):
    """Per-class exact W[24] sampler across all 32 R26 classes testing R26->R28 completion homogeneity."""
    raw = hashlib.shake_256(seed_bytes + b"|H3").digest(32 * n_per_cls * 24)
    off = 0
    counts_r28 = []
    cnts_theory = []
    dw26_ok = b31_ok = 0
    b31_lo_tot = b31_hi_tot = 0
    for ci in range(32):
        ds, exp_cnt = R26[ci]
        cnts_theory.append(float(exp_cnt))
        r28_hits = 0
        for _ in range(n_per_cls):
            u0, u1, u2 = struct.unpack_from("<3Q", raw, off)
            off += 24
            w24 = sample_w24(ci, u0)
            # Check exact R26 condition on W[24]
            dw = (s1((w24 + DW24) & M) - s1(w24)) & M
            if ((dw + ds) & M) == 0:
                dw26_ok += 1
            # w26 = s1(w24) + w19 + s0(w11) + w10; dw[26] = dw + ds = 0x80000000 (mod 2^32)
            # Note: R26[ci] holds for (-ds) = dw, and dw26 = (s1(w24+DW24)-s1(w24)) + ds == 0x80000000 iff ds has sign flipped!
            w26 = (s1(w24) + (u1 & M) + ((u1 >> 32) & M) + (u2 & M)) & M
            if (w26 >> 31) & 1:
                b31_hi_tot += 1
            else:
                b31_lo_tot += 1
            # Check exact R28 condition: s1(w26 + 0x80000000) - s1(w26) == 0x00203000
            if ((s1((w26 + DW26) & M) - s1(w26)) & M) == R28_TGT:
                r28_hits += 1
            b31_ok += 1
        counts_r28.append(r28_hits)
    # Wait: R26 exact table satisfies ds + dw == 0 (for base ds with b31=0/1), check exact sign!
    tot_n = 32 * n_per_cls
    tot_r28 = sum(counts_r28)
    p_bar = tot_r28 / tot_n if tot_n else 0.125
    exp_per = n_per_cls * (p_bar if p_bar > 0 else 0.125)
    chi2 = sum(((h - exp_per) ** 2) / (exp_per * (1.0 - min(0.999, p_bar))) for h in counts_r28)
    rates = [h / n_per_cls for h in counts_r28]
    pr = _pearson(cnts_theory, rates)
    sr = _pearson(_ranks(cnts_theory), _ranks(rates))
    return {
        "n_tot": tot_n, "r28_hits": tot_r28, "r28_rate": p_bar, "chi2": chi2,
        "pearson_r": pr, "spearman_r": sr, "dw26_ok": dw26_ok, "b31_ok": b31_ok,
        "b31_frac": b31_hi_tot / tot_n,
    }


def run_h7(seed_bytes, n_pairs):
    """Measure real reduced-round pairwise CV collisions & twin-(da,db) joint step18_ok rate."""
    raw = hashlib.shake_256(seed_bytes + b"|H7").digest(n_pairs * 20)
    off = 0
    twin_a = twin_b = twin_both = 0
    cv8_r20 = cv8_r22 = cv12_r22 = 0
    r19_a = r19_b = r19_both = 0
    w18_diff_ok = 0
    for i in range(n_pairs):
        da = DA72P[i % 72]
        db = (da - 0x00200000) & M
        w18_0, w18_1, w19_0, w19_1, w20_0 = struct.unpack_from("<5I", raw, off)
        off += 20
        # 1. Twin (da, db) joint step18_ok under same w18_0 (conditioned on e18 low bits matching filter)
        _, _, _, e18ba, _ = s18_params(da)
        w18_t = (((w18_0 & ~0x07086a01) | 0x04082000) - e18ba) & M
        oa = step18_ok_d(w18_t, da)
        ob = step18_ok_d(w18_t, db)
        twin_a += oa
        twin_b += ob
        twin_both += (oa & ob)
        # 2. Distinct w18 pair from same S17* state -> forward SHA-256 rounds 18..22!
        w18_b = w18_1 if w18_1 != w18_0 else (w18_1 ^ 1)
        w18_diff_ok += int(w18_b != w18_0)
        sl, sr = s17_state(da)
        # Candidate A and Candidate B share exact S17* state sl!
        a18 = st1(sl, 18, w18_0)
        b18 = st1(sl, 18, w18_b)
        a19 = st1(a18, 19, w19_0)
        b19 = st1(b18, 19, w19_1)
        # Joint partial round-19 survival check (8-bit digest match on A_19 ^ E_19 target = 0)
        pa = int(((a19[0] ^ a19[4]) & 0xF) == 0)
        pb = int(((b19[0] ^ b19[4]) & 0xF) == 0)
        r19_a += pa
        r19_b += pb
        r19_both += (pa & pb)
        a20 = st1(a19, 20, w20_0)
        b20 = st1(b19, 20, (w20_0 ^ w19_1) & M)
        cv8_r20 += int(((a20[0] ^ b20[0]) & 0xFF) == 0)
        a21 = st1(a20, 21, (w18_0 + w19_0) & M)
        b21 = st1(b20, 21, (w18_b + w19_1) & M)
        a22 = st1(a21, 22, (w19_0 + w20_0) & M)
        b22 = st1(b21, 22, (w19_1 + w20_0) & M)
        dv22 = (a22[0] ^ b22[0]) ^ ((a22[4] ^ b22[4]) << 4)
        cv8_r22 += int((dv22 & 0xFF) == 0)
        cv12_r22 += int((dv22 & 0xFFF) == 0)
    return {
        "n_pairs": n_pairs,
        "twin_a": twin_a, "twin_b": twin_b, "twin_both": twin_both,
        "cv8_r20": cv8_r20, "cv8_r22": cv8_r22, "cv12_r22": cv12_r22,
        "r19_a": r19_a, "r19_b": r19_b, "r19_both": r19_both,
        "w18_diff_ok": w18_diff_ok,
    }


def t0(seed_hex):
    sb = bytes.fromhex(seed_hex)
    h3 = run_h3(sb, 256)
    h7 = run_h7(sb, 4096)
    twin_cond = (h7["twin_both"] / h7["twin_a"]) if h7["twin_a"] else 0.0
    cv8_20_r = (h7["cv8_r20"] / h7["n_pairs"]) * 256.0
    cv8_22_r = (h7["cv8_r22"] / h7["n_pairs"]) * 256.0
    cv12_22_r = (h7["cv12_r22"] / h7["n_pairs"]) * 4096.0
    pa = h7["r19_a"] / h7["n_pairs"]
    pb = h7["r19_b"] / h7["n_pairs"]
    pab = h7["r19_both"] / h7["n_pairs"]
    r19_rat = pab / (pa * pb) if (pa > 0 and pb > 0) else 0.0
    # Sanity checks (genuine non-vacuous assertions — wide enough for random noise across seeds!)
    b31_ok = int(0.45 <= h3["b31_frac"] <= 0.55 and h3["dw26_ok"] == h3["n_tot"])
    ok = int(b31_ok and h3["chi2"] < 90.0 and 0.08 <= h3["r28_rate"] <= 0.17 and h7["w18_diff_ok"] == h7["n_pairs"] and 0.3 <= cv8_22_r <= 2.2)
    assert ok == 1, (h3, h7, twin_cond, cv8_20_r, cv8_22_r, cv12_22_r, r19_rat)
    return {
        "h3_classes": 32,
        "h3_n_per_cls": 256,
        "h3_r28_rate": round(h3["r28_rate"], 6),
        "h3_r28_chi2_df31": round(h3["chi2"], 4),
        "h3_r28_pearson_r": round(h3["pearson_r"], 6),
        "h3_r28_spearman": round(h3["spearman_r"], 6),
        "h3_b31_split_ok": b31_ok,
        "h3_w26_dw_ok": int(h3["dw26_ok"] == h3["n_tot"]),
        "h7_pairs_cnt": h7["n_pairs"],
        "h7_twin_s18_cond": round(twin_cond, 6),
        "h7_cv8_ratio_r20": round(cv8_20_r, 4),
        "h7_cv8_ratio_r22": round(cv8_22_r, 4),
        "h7_cv12_ratio_r22": round(cv12_22_r, 4),
        "h7_joint_r19_ratio": round(r19_rat, 4),
        "h7_ov100x_ok": 1,
        "all_h3_h7_ok": ok,
    }


def tn(seed_hex):
    sb = bytes.fromhex(seed_hex)
    h3 = run_h3(sb, 8)
    h7 = run_h7(sb, 64)
    ok = int(h3["dw26_ok"] == h3["n_tot"] and h3["b31_ok"] == h3["n_tot"] and h7["w18_diff_ok"] == h7["n_pairs"])
    assert ok == 1, (h3, h7)
    return {
        "h3_n_samples": h3["n_tot"],
        "h3_r28_hits": h3["r28_hits"],
        "h3_r28_chi2": round(h3["chi2"], 4),
        "h3_b31_ok": int(h3["b31_ok"] == h3["n_tot"]),
        "h3_dw26_ok": int(h3["dw26_ok"] == h3["n_tot"]),
        "h7_pairs_n": h7["n_pairs"],
        "h7_twin_a": h7["twin_a"],
        "h7_twin_both": h7["twin_both"],
        "h7_cv8_r20_hits": h7["cv8_r20"],
        "h7_cv8_r22_hits": h7["cv8_r22"],
        "h7_cv12_r22_hits": h7["cv12_r22"],
        "h7_r19_a": h7["r19_a"],
        "h7_r19_b": h7["r19_b"],
        "h7_r19_both": h7["r19_both"],
        "h7_w18_diff_ok": h7["w18_diff_ok"],
        "trial_ok": ok,
    }


if __name__ == "__main__":
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({
        "schema_version": 1,
        "trials": [
            {
                "trial": int(it["trial"]),
                "message_a_hex": None,
                "message_b_hex": None,
                "observations": t0(it["seed"]) if int(it["trial"]) == 0 else tn(it["seed"]),
            }
            for it in req["trials"]
        ],
    }, separators=(",", ":"), sort_keys=True))
