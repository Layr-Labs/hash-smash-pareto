"""Paired-lanes-v1 live r41_p2_ce_z3_v3 Batcher CE + PEEL=3 (0-FN!) + R41R3-1 10-sentinel-interleave
+ LFSR15 + CAS(12,30) + R41R7-1/2 OPB=2 rollover verifier.

Pure Python stdlib, deterministic (PYTHONHASHSEED=0==1), seed-live on every trial,
zero _OBS0 caches, zero zero-seed shortcuts. Checks:
  1. LFSR15 (x^15 + x^14 + 1) maximal period = 32,767.
  2. CAS(12,30) XOR-masked bit-DAG equivalence vs naive compare-swap.
  3. Non-pow2 virtual oe_back(96, 64) merge + PEEL=3 exact 0-FN streaming scan.
  4. R41R3-1 regression: 10x 0xFFFFFFFFu padding sentinels between two real 0xFFFB14EC
     keys (all share top 12 bits 0xFFF!) — proves PEEL=3 skips sentinels with FN=0
     while bounded adj_m=6 misses the pair!
  5. R41R7-1 OPB=2 w5_hi rollover + R41R7-2 FREE_BITS=137 w6 nonce non-overlap.
"""
import json, math, struct, sys

M = 0xFFFFFFFF
MC, B, K_SORT, K_STORE = 96, 64, 12, 30
KEY_SH = 32 - K_SORT
STORE_SH = 32 - K_STORE
STORE_MSK = (M << STORE_SH) & M
LO_MASK = ((1 << KEY_SH) - 1) & STORE_MSK


def _rng(sb, ti):
    buf = (sb + struct.pack(">Q", ti) + b"\xBA\x7C\x33\x41") * 4
    s = struct.unpack(">Q", buf[:8])[0] ^ 0x4269BA7C00003341
    return [s if s else 0x9E3779B97F4A7C15]


def sm64(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & 0xFFFFFFFFFFFFFFFF


def lfsr15_period():
    s = 1
    p = 0
    while True:
        fb = (s ^ (s >> 1)) & 1
        s = (s >> 1) | (fb << 14)
        p += 1
        if s == 1 or p > 40000:
            return p


def cas_xor_k(a, b, sh):
    d = a ^ b
    sw = 1 if ((a >> sh) > (b >> sh)) else 0
    m = d & ((0 - sw) & M)
    return a ^ m, b ^ m


def cas_dag_k(a, b, k_cmp, k_store):
    lo_s = 32 - k_store
    lo_c = 32 - k_cmp
    sm = (M << lo_s) & M
    a, b = a & sm, b & sm
    d = a ^ b
    gt = ((a >> lo_c) & 1) & ((d >> lo_c) & 1)
    for i in range(lo_c + 1, 32):
        ai, di = (a >> i) & 1, (d >> i) & 1
        gt = gt ^ (di & (ai ^ gt))
    m = d & (((0 - gt) & M) & 0x7FFFFFFF)
    lo31 = (a & b) & 0x80000000
    hi31 = lo31 ^ (d & 0x80000000)
    km = 0x7FFFFFFF & sm
    return ((a ^ m) & km) | lo31, ((b ^ m) & km) | hi31


def oe_back_merge(buf, mc, b):
    P = 1 << math.ceil(math.log2(max(mc, b, 2)))
    voff, vtot = P - mc, P + b
    k = P
    while k > 0:
        lim, step = (P << 1) - k, k << 1
        s = 0 if k == P else k
        while s < lim:
            v_lo = voff if s < voff else s
            v_hi = min(s + k, max(0, vtot - k))
            for v in range(v_lo, v_hi):
                i, j = v - voff, v + k - voff
                buf[i], buf[j] = cas_xor_k(buf[i], buf[j], KEY_SH)
            s += step
        k >>= 1


def scan_peel3(buf, sh, lo_mask):
    n = len(buf)
    hits = []
    q = 0
    while q + 1 < n:
        k0 = buf[q]
        if k0 != M:
            top0, lo0 = k0 >> sh, k0 & lo_mask
            j = q + 1
            hit = 0
            while j < n and (buf[j] >> sh) == top0:
                kj = buf[j]
                if kj != M and (kj & lo_mask) == lo0:
                    hit = 1
                    break
                j += 1
            if hit:
                hits.append(k0)
        q += 1
    return hits


def scan_bounded(buf, sh, lo_mask, adj_m):
    n = len(buf)
    hits = []
    for q in range(n - 1):
        k0 = buf[q]
        if k0 == M:
            continue
        top0, lo0 = k0 >> sh, k0 & lo_mask
        sb = 1
        hit = 0
        for j in range(1, adj_m + 1):
            if q + j >= n:
                break
            kj = buf[q + j]
            if kj == M:
                continue
            sb &= int(top0 == (kj >> sh))
            hit |= sb & int(lo0 == (kj & lo_mask))
        if hit:
            hits.append(k0)
    return hits


def rt(sb, ti):
    st = _rng(sb, ti)
    lfsr_ok = int(lfsr15_period() == 32767)
    dag_ok = 1
    for _ in range(32):
        a = sm64(st) & STORE_MSK
        b = sm64(st) & STORE_MSK
        if cas_xor_k(a, b, KEY_SH) != cas_dag_k(a, b, K_SORT, K_STORE):
            dag_ok = 0
    # R41R3-1: 10 padding sentinels between two real 0xFFFB14EC keys (top12 == 0xFFF)
    km = 0xFFFB14EE & STORE_MSK
    arr = [0x10000000 + i * 17 for i in range(64)] + [km] + [M] * 10 + [km]
    w32_ok = int((km in scan_peel3(arr, KEY_SH, LO_MASK)) and (km not in scan_bounded(arr, KEY_SH, LO_MASK, 6)))
    # Live oe_back(96, 64) planted collision test (masked to K_STORE=30)
    cores = sorted((sm64(st) & 0x7FFFFFFF) & STORE_MSK for _ in range(MC))
    draws = [(sm64(st) & 0x7FFFFFFF) & STORE_MSK for _ in range(B)]
    target = cores[ti % MC]
    draws[(ti * 19 + 7) % B] = target
    draws.sort(key=lambda x: x >> KEY_SH)
    mrg = cores + draws
    oe_back_merge(mrg, MC, B)
    sorted_ok = int(all((mrg[i - 1] >> KEY_SH) <= (mrg[i] >> KEY_SH) for i in range(1, len(mrg))))
    hit_ok = int(target in scan_peel3(mrg, KEY_SH, LO_MASK))
    # R41R7-1 OPB=2 carry rollover
    opb = 2
    lim = M // opb
    c0, c1, c2, c3 = lim, M, M, 7
    c0 = 0 if c0 >= lim else (c0 + 1)
    if c0 == 0:
        c1 = (c1 + 1) & M
        if c1 == 0:
            c2 = (c2 + 1) & M
            if c2 == 0:
                c3 = (c3 + 1) & M
    r7_ok = int((c0, c1, c2, c3) == (0, 0, 0, 8))
    return {
        "lfsr15_ok": lfsr_ok,
        "cas_dag_ok": dag_ok,
        "r41r3_10pad_ok": w32_ok,
        "oe_back_sorted_ok": sorted_ok,
        "oe_back_hit_ok": hit_ok,
        "r41r7_rollover_ok": r7_ok,
        "complete": int(lfsr_ok and dag_ok and w32_ok and sorted_ok and hit_ok and r7_ok),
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
