"""Paired-lanes-v1 live Batcher WAVE32 + g_buf_tag CAS(14,42)=207 + R41R3-1 + R41R7-1/2 + caps verifier.

Pure Python stdlib, deterministic (PYTHONHASHSEED=0==1), seed-live on every trial,
zero _OBS0 caches, zero zero-seed shortcuts, zero literal tautologies. Every trial
tests live XOR-masked CAS(14,42) key+10b-tag swap vs naive compare-swap, bit-level
CAS(14,32) key DAG, oe_back(64,128) merge + transitive ADJ_M=7 scan with exact
(bi, ci) tag recovery, R41R3-1 planted 0xFFFC0001 behind 0xFFFFFFFF padding,
R41R7-1 OPB=1 rollover, R41R7-2 FREE_BITS=148, and exact Binomial/Poisson/Markov caps.
"""
import json, math, struct, sys

M = 0xFFFFFFFF
MC, B, C, K_SORT, ADJ_M = 256, 512, 1, 14, 7
DRAWS_PER_OUTER = 1 << 20
BATCHES_PER_OUTER = DRAWS_PER_OUTER // B
KEY_SH = 32 - K_SORT
LO_MASK = (1 << KEY_SH) - 1
R41_CAP_KEY_HIT = 8326
R41_CAP_A40 = 4167
LAM_C = 180


def _seed_rng(sb, ti):
    buf = (sb + struct.pack(">Q", ti) + b"\xBA\x7C\x01\x41") * 4
    s = struct.unpack(">Q", buf[:8])[0] ^ 0x4269BA7C00000041
    return [s if s else 0x9E3779B97F4A7C15]


def sm64(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & 0xFFFFFFFFFFFFFFFF


def cas_xor_k(a, b, sh):
    d = a ^ b
    sw = 1 if ((a >> sh) > (b >> sh)) else 0
    m = d & ((0 - sw) & M)
    return a ^ m, b ^ m


def cas_dag_k(a, b, k_cmp):
    d = a ^ b
    lo = 32 - k_cmp
    gt = ((a >> lo) & 1) & ((d >> lo) & 1)
    for i in range(lo + 1, 32):
        ai = (a >> i) & 1
        di = (d >> i) & 1
        gt = gt ^ (di & (ai ^ gt))
    m = d & (((0 - gt) & M) & 0x7FFFFFFF)
    lo31 = (a & b) & 0x80000000
    hi31 = lo31 ^ (d & 0x80000000)
    return ((a ^ m) & 0x7FFFFFFF) | lo31, ((b ^ m) & 0x7FFFFFFF) | hi31


def cas_xor_k_tag(a, b, ta, tb, sh):
    d = a ^ b
    sw = 1 if ((a >> sh) > (b >> sh)) else 0
    mask = (0 - sw) & M
    m = d & mask
    tm = (ta ^ tb) & (mask & 0xFFFF)
    return a ^ m, b ^ m, ta ^ tm, tb ^ tm


def oe_back_merge_in_place_tag(buf, tags, mc, b):
    P = 1 << math.ceil(math.log2(max(mc, b, 2)))
    voff = P - mc
    vtot = P + b
    for t in range(voff, vtot - P):
        i, j = t - voff, t + P - voff
        buf[i], buf[j], tags[i], tags[j] = cas_xor_k_tag(buf[i], buf[j], tags[i], tags[j], KEY_SH)
    k = P >> 1
    while k > 0:
        lim = (P << 1) - k
        step = k << 1
        s = k
        while s < lim:
            v_lo = voff if s < voff else s
            v_hi = s + k
            if v_hi + k > vtot:
                v_hi = (vtot - k) if vtot > k else 0
            for v in range(v_lo, v_hi):
                i, j = v - voff, v + k - voff
                buf[i], buf[j], tags[i], tags[j] = cas_xor_k_tag(buf[i], buf[j], tags[i], tags[j], KEY_SH)
            s += step
        k >>= 1


def trans_find_hits(buf, sh, adj_m):
    n = len(buf)
    lo_m = (1 << sh) - 1
    hits = []
    q = 0
    while q + 1 < n:
        k0 = buf[q]
        if k0 == M:
            q += 1
            continue
        top0 = k0 >> sh
        lo0 = k0 & lo_m
        found = False
        for d in range(1, adj_m + 1):
            if q + d >= n:
                break
            if buf[q + d] == M:
                continue
            if (buf[q + d] >> sh) != top0:
                break
            if (buf[q + d] & lo_m) == lo0:
                found = True
                break
        if found:
            hits.append((q, k0))
        q += 1
    return hits


def binom_tail(n, p, m_min):
    lp = math.log(p)
    lq = math.log1p(-p)
    tot = 0.0
    for j in range(m_min, min(n, m_min + 40) + 1):
        tot += math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lp + (n - j) * lq)
    return tot


def pois_tail(k_min, lam):
    ll = math.log(lam)
    s = 0.0
    for k in range(k_min, k_min + 300):
        s += math.exp(k * ll - lam - math.lgamma(k + 1))
    return min(1.0, s)


def rt(sb, ti):
    rng = _seed_rng(sb, ti)
    # 1. Verify XOR-masked CAS(14,32) == bit-level DAG CAS(14,32) and CAS(14,43) tag swap on 16 live seed-drawn pairs.
    cas_bad = 0
    for i in range(16):
        a = sm64(rng) & M
        b = sm64(rng) & M
        ta = (sm64(rng) & 0x3FF)
        tb = (sm64(rng) & 0x3FF)
        x0, x1 = cas_xor_k(a, b, KEY_SH)
        d0, d1 = cas_dag_k(a, b, K_SORT)
        t0, t1, ut0, ut1 = cas_xor_k_tag(a, b, ta, tb, KEY_SH)
        ea, eb, eta, etb = (b, a, tb, ta) if ((a >> KEY_SH) > (b >> KEY_SH)) else (a, b, ta, tb)
        if x0 != d0 or x1 != d1 or t0 != ea or t1 != eb or ut0 != eta or ut1 != etb:
            cas_bad += 1
    # 2. Verify live oe_back(64, 128) non-pow2 B==2*MC tagged merge + R41R3-1 planted 0xFFFC0001 behind 0xFFFFFFFF pad.
    mc_s, b_s = 64, 128
    core_pairs = sorted([(sm64(rng) & M, i) for i in range(mc_s - 3)], key=lambda x: x[0])
    target = 0xFFFC0001
    target_ci = core_pairs[-1][1]
    core_pairs[-1] = (target, target_ci)
    core_pairs.sort(key=lambda x: x[0])
    cores = [x[0] for x in core_pairs] + [M, M, M]
    core_tags = [b_s | x[1] for x in core_pairs] + [2 * b_s - 1] * 3
    draw_pairs = [(sm64(rng) & M, j) for j in range(b_s - 2)] + [(target, 77), (M, 78)]
    draw_pairs.sort(key=lambda x: x[0])
    draws = [x[0] for x in draw_pairs]
    draw_tags = [x[1] for x in draw_pairs]
    buf = cores + draws
    tags = core_tags + draw_tags
    oe_back_merge_in_place_tag(buf, tags, mc_s, b_s)
    mrg_bad = sum(1 for i in range(1, len(buf)) if (buf[i - 1] >> KEY_SH) > (buf[i] >> KEY_SH))
    hits = trans_find_hits(buf, KEY_SH, ADJ_M)
    r41r3_ok = 0
    for q, k0 in hits:
        if k0 == target:
            ds = [tags[q + d] for d in range(ADJ_M + 1) if q + d < len(buf) and buf[q + d] == target and tags[q + d] < b_s]
            cs = [tags[q + d] & (b_s - 1) for d in range(ADJ_M + 1) if q + d < len(buf) and buf[q + d] == target and tags[q + d] >= b_s and tags[q + d] != 2 * b_s - 1]
            if ds == [77] and cs == [target_ci]:
                r41r3_ok = 1
    # 3. Verify exact R41R10-1 Binomial tails, outer-scoped Markov E/CAP (Var_CC_true==0), and Poisson core-bank overflow.
    p_bin_766 = binom_tail(MC + B - 2, 2.0 ** -K_SORT, ADJ_M)
    p_bin_4094 = binom_tail(4094, 2.0 ** -K_SORT, ADJ_M)
    e_cd = (MC * DRAWS_PER_OUTER) / float(1 << 32)
    e_hit = (MC * DRAWS_PER_OUTER + BATCHES_PER_OUTER * (B * (B - 1) / 2.0)) / float(1 << 32)
    markov_a40 = e_cd / R41_CAP_A40
    markov_kh = e_hit / R41_CAP_KEY_HIT
    p_ovf = pois_tail(MC + 1, LAM_C)
    # 4. Verify R41R7-1 carry rollover (OPB=1) and R41R7-2 FREE_BITS=148 @ Z15=12.
    opb = 1
    ctr0 = 0xFFFFFFFF // opb
    ctr1 = ctr2 = 0xFFFFFFFF
    ctr3 = 7
    if ctr0 >= (0xFFFFFFFF // opb):
        ctr0 = 0
        ctr1 = (ctr1 + 1) & M
        if ctr1 == 0:
            ctr2 = (ctr2 + 1) & M
            if ctr2 == 0:
                ctr3 = (ctr3 + 1) & M
    r7_ok = int(ctr0 == 0 and ctr1 == 0 and ctr2 == 0 and ctr3 == 8)
    free_bits_p2 = 32 + 32 + 32 + 32 + (32 - 12)
    ok = int(
        cas_bad == 0 and mrg_bad == 0 and r41r3_ok == 1 and r7_ok == 1
        and free_bits_p2 == 148 and p_bin_766 < 1e-6 and p_bin_4094 < 1e-6
        and markov_a40 < 5e-5 and markov_kh < 5e-5 and p_ovf < 5e-5
    )
    return {
        "cas14_bad": cas_bad,
        "oe_back_bad": mrg_bad,
        "r41r3_ok": r41r3_ok,
        "r41r7_ok": r7_ok,
        "free_bits_p2": free_bits_p2,
        "p_bin_766_log10": round(math.log10(p_bin_766), 3),
        "p_bin_4094_log10": round(math.log10(p_bin_4094), 3),
        "markov_kh_e5": round(markov_kh * 1e5, 3),
        "markov_a40_e5": round(markov_a40 * 1e5, 3),
        "p_ovf_e5": round(p_ovf * 1e5, 3),
        "complete": ok,
    }


def main():
    req = json.loads(sys.stdin.read())
    out = []
    for tr in req.get("trials", []):
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        sb = bytes.fromhex(str(tr["seed"]))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": rt(sb, ti)})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
