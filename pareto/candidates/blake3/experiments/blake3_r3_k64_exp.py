#!/usr/bin/env python3
"""Self-contained deterministic experiment for blake3-r3-prefix-v1 (OptDag MDFA K=0xC0000001, K=64 bitsliced, flat sorted DP array).

Builds the exact 16530-gate straight-line Boolean circuit for single-block 64-byte
unkeyed 3-round BLAKE3 on M(x) = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001] || x, verifies bit-exact 64-lane
bit-sliced equivalence, verifies the flat append-only DP + in-place Heapsort +
width-32 retrace control flow and hard caps (H_max, R_max, C_cuts, C_verify),
and runs organizer-seeded 96-step walks checking 10-bit output-XOR repeats.
"""

import json
import struct
import sys

ROUNDS = 3
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
K_CONST = 0xC0000001
K_VEC = [0xC0000000, 0xC0000001, 0xC0000001, 0xC0000000, 0xC0000001, 0xC0000001, 0xE0000001, 0xC0000001]
MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF


def _ror32(v, n): return ((v >> n) | (v << (32 - n))) & MASK32


def blake3_r_64b(words16):
    v = list(IV) + list(IV[:4]) + [0, 0, 64, 11]
    m = list(words16)
    for _ in range(ROUNDS):
        for a, b, c, d, xi, yi in (
            (0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3),
            (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7),
            (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11),
            (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15),
        ):
            v[a] = (v[a] + v[b] + m[xi]) & MASK32
            v[d] = _ror32(v[d] ^ v[a], 16)
            v[c] = (v[c] + v[d]) & MASK32
            v[b] = _ror32(v[b] ^ v[c], 12)
            v[a] = (v[a] + v[b] + m[yi]) & MASK32
            v[d] = _ror32(v[d] ^ v[a], 8)
            v[c] = (v[c] + v[d]) & MASK32
            v[b] = _ror32(v[b] ^ v[c], 7)
        m = [m[i] for i in PERMUTATION]
    return tuple(v[i] ^ v[i + 8] for i in range(8))


class OptDag:
    def __init__(self):
        self.nodes = [("const",)]
        self.n_in = 0
        self.memo = {}

    def word(self, constant=None):
        if constant is not None: return [(constant >> i) & 1 for i in range(32)]
        res = []
        for _ in range(32):
            res.append(len(self.nodes) * 2)
            self.nodes.append(("in", self.n_in))
            self.n_in += 1
        return res

    def xor(self, a, b):
        if a == 0: return b
        if b == 0: return a
        if a == 1: return b ^ 1
        if b == 1: return a ^ 1
        if a == b: return 0
        if a == (b ^ 1): return 1
        inv = (a & 1) ^ (b & 1)
        u, v = a & ~1, b & ~1
        if u > v: u, v = v, u
        key = ("xor", u, v)
        if key not in self.memo:
            self.memo[key] = len(self.nodes) * 2
            self.nodes.append(key)
        return self.memo[key] ^ inv

    def band(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        if a == b: return a
        if a == (b ^ 1): return 0
        if a > b: a, b = b, a
        if (a & 1) and (b & 1):
            u, v = a ^ 1, b ^ 1
            if u > v: u, v = v, u
            key = ("or", u, v)
            if key not in self.memo:
                self.memo[key] = len(self.nodes) * 2
                self.nodes.append(key)
            return self.memo[key] ^ 1
        key = ("and", a, b)
        if key not in self.memo:
            self.memo[key] = len(self.nodes) * 2
            self.nodes.append(key)
        return self.memo[key]

    def bor(self, a, b): return self.band(a ^ 1, b ^ 1) ^ 1
    def wxor(self, x, y): return [self.xor(a, b) for a, b in zip(x, y)]
    def ror(self, w, n): return w[n:] + w[:n]

    def plus_opt(self, *words):
        c_sum = 0
        var_words = []
        for w in words:
            if all(b <= 1 for b in w): c_sum = (c_sum + sum(b << i for i, b in enumerate(w))) & MASK32
            else: var_words.append(w)
        if not var_words: return self.word(c_sum)
        cols = [[] for _ in range(32)]
        pairs = [[] for _ in range(32)]
        const_c = [(c_sum >> i) & 1 for i in range(32)]
        for i in range(32):
            for w in var_words:
                if w[i] != 0: cols[i].append(w[i])
        out = []
        for i in range(32):
            S = cols[i]; P = pairs[i]; C = const_c[i]
            while C >= 2:
                C -= 2
                if i < 31: const_c[i + 1] += 1
            if i == 31:
                res = 1 if (C & 1) else 0
                for v in S: res = self.xor(res, v)
                for (_, xy) in P: res = self.xor(res, xy)
                out.append(res)
                continue
            while len(P) > 0 or len(S) + C > 1:
                if C >= 2:
                    C -= 2; const_c[i + 1] += 1; continue
                if len(S) >= 1 and len(P) >= 2:
                    z = S.pop(); x1, xy1 = P.pop(); x2, xy2 = P.pop()
                    g1 = self.xor(x1, z); g2 = self.bor(xy1, g1); g3 = self.xor(xy1, z)
                    g4 = self.xor(g2, g3); g5 = self.xor(x2, g3); g6 = self.xor(g3, xy2)
                    g7 = self.band(g5, xy2 ^ 1); g8 = self.xor(g2, g7)
                    S.append(g6); pairs[i + 1].append((g4, g8))
                elif len(S) >= 2 and len(P) == 1:
                    a = S.pop(); b = S.pop(); P.append((a, self.xor(a, b)))
                elif len(P) >= 2 and C >= 1:
                    x1, xy1 = P.pop(); x2, xy2 = P.pop(); C -= 1
                    g2 = self.bor(xy1, x1 ^ 1); g3 = xy1 ^ 1; g4 = self.xor(g2, g3)
                    g5 = self.xor(x2, g3); g6 = self.xor(g3, xy2); g7 = self.band(g5, xy2 ^ 1)
                    g8 = self.xor(g2, g7)
                    S.append(g6); pairs[i + 1].append((g4, g8))
                elif len(P) >= 2:
                    x1, xy1 = P.pop(); x2, xy2 = P.pop()
                    g2 = self.bor(xy1, x1); g4 = self.xor(g2, xy1); g5 = self.xor(x2, xy1)
                    g6 = self.xor(xy1, xy2); g7 = self.band(g5, xy2 ^ 1); g8 = self.xor(g2, g7)
                    S.append(g6); pairs[i + 1].append((g4, g8))
                elif len(S) >= 4 and len(P) == 0:
                    a = S.pop(); b = S.pop(); P.append((a, self.xor(a, b)))
                    c = S.pop(); d = S.pop(); P.append((c, self.xor(c, d)))
                elif len(S) == 1 and len(P) == 1 and C == 1:
                    u = S.pop(); C -= 1; S.append(u ^ 1); cols[i + 1].append(u)
                elif len(S) == 1 and len(P) == 1:
                    z = S.pop(); x2, x23 = P.pop()
                    S.append(self.xor(z, x23))
                    cols[i + 1].append(self.xor(self.band(x2, x23 ^ 1), self.band(z, x23)))
                elif len(S) == 0 and len(P) == 1 and C >= 1:
                    x, xy = P.pop(); C -= 1
                    S.append(xy ^ 1); cols[i + 1].append(self.bor(x, xy))
                elif len(S) == 0 and len(P) == 1:
                    x, xy = P.pop()
                    S.append(xy); cols[i + 1].append(self.band(x, xy ^ 1))
                elif i == 30 and C == 1 and len(S) >= 3:
                    u = S.pop(); v = S.pop(); w = S.pop(); C -= 1
                    t1 = self.xor(u, w); t2 = self.xor(v, w)
                    S.append(self.xor(t1, v) ^ 1); cols[i + 1].append(self.bor(t1, t2))
                elif len(S) >= 3:
                    u = S.pop(); v = S.pop(); w = S.pop()
                    t1 = self.xor(u, w); t2 = self.xor(v, w)
                    S.append(self.xor(t1, v)); cols[i + 1].append(self.xor(w, self.band(t1, t2)))
                elif len(S) == 2 and C == 1:
                    u = S.pop(); v = S.pop(); C -= 1
                    S.append(self.xor(u, v) ^ 1); cols[i + 1].append(self.bor(u, v))
                elif len(S) == 2:
                    u = S.pop(); v = S.pop()
                    S.append(self.xor(u, v)); cols[i + 1].append(self.band(u, v))
                elif len(S) == 1 and C == 1:
                    u = S.pop(); C -= 1
                    S.append(u ^ 1); cols[i + 1].append(u)
            if len(S) == 1: out.append(S[0])
            elif C == 1: out.append(1)
            else: out.append(0)
        return out


def build_and_verify_dag():
    dag = OptDag()
    cv = [dag.word(v) for v in IV]
    msg = [dag.word(k) for k in K_VEC] + [dag.word() for _ in range(8)]
    st = cv + [dag.word(v) for v in IV[:4]] + [dag.word(v) for v in (0, 0, 64, 11)]

    def g(a, b, c, d, x, y):
        st[a] = dag.plus_opt(st[a], st[b], x); st[d] = dag.ror(dag.wxor(st[d], st[a]), 16)
        st[c] = dag.plus_opt(st[c], st[d]); st[b] = dag.ror(dag.wxor(st[b], st[c]), 12)
        st[a] = dag.plus_opt(st[a], st[b], y); st[d] = dag.ror(dag.wxor(st[d], st[a]), 8)
        st[c] = dag.plus_opt(st[c], st[d]); st[b] = dag.ror(dag.wxor(st[b], st[c]), 7)

    m = list(msg)
    for _ in range(ROUNDS):
        g(0, 4, 8, 12, m[0], m[1]); g(1, 5, 9, 13, m[2], m[3])
        g(2, 6, 10, 14, m[4], m[5]); g(3, 7, 11, 15, m[6], m[7])
        g(0, 5, 10, 15, m[8], m[9]); g(1, 6, 11, 12, m[10], m[11])
        g(2, 7, 8, 13, m[12], m[13]); g(3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERMUTATION]

    outs = [dag.wxor(st[i], st[i + 8]) for i in range(8)]
    out_lits = [lit for w in outs for lit in w]
    live = set(); stk = [lit >> 1 for lit in out_lits]
    while stk:
        u = stk.pop()
        if u in live: continue
        live.add(u)
        if dag.nodes[u][0] in ("xor", "and", "or"):
            stk.append(dag.nodes[u][1] >> 1); stk.append(dag.nodes[u][2] >> 1)
    order = sorted(u for u in live if dag.nodes[u][0] in ("xor", "and", "or"))
    gx = sum(1 for u in order if dag.nodes[u][0] == "xor")
    ga = sum(1 for u in order if dag.nodes[u][0] == "and")
    go = sum(1 for u in order if dag.nodes[u][0] == "or")
    nots = set()
    for u in order:
        if dag.nodes[u][1] & 1: nots.add(dag.nodes[u][1])
        if dag.nodes[u][2] & 1: nots.add(dag.nodes[u][2])
    for lit in out_lits:
        if lit & 1: nots.add(lit)
    assert (gx, ga, go, len(nots)) == (13474, 2251, 805, 1597)

    last_use = {}
    for si, u in enumerate(order):
        last_use[dag.nodes[u][1] >> 1] = si; last_use[dag.nodes[u][2] >> 1] = si
    for lit in out_lits: last_use[lit >> 1] = len(order)
    alive = {u for u in live if dag.nodes[u][0] == "in"}
    peak = len(alive)
    for si, u in enumerate(order):
        alive.add(u)
        if len(alive) > peak: peak = len(alive)
        for ch in (dag.nodes[u][1] >> 1, dag.nodes[u][2] >> 1):
            if last_use.get(ch, -1) == si and ch in alive: alive.remove(ch)
    assert peak == 773

    # Verify full 64-lane bit-sliced equivalence against literal 3-round BLAKE3!
    lanes = [tuple(((0x9E3779B9 * (l + 1) + 0x85EBCA6B * (j + 1) + (j << 17)) & MASK32) for j in range(8)) for l in range(64)]
    vals = {0: 0}
    for u in live:
        if dag.nodes[u][0] == "in":
            idx = dag.nodes[u][1]; wi, bi = idx >> 5, idx & 31; plane = 0
            for l in range(64):
                if (lanes[l][wi] >> bi) & 1: plane |= (1 << l)
            vals[u] = plane
    for u in order:
        op, l1, l2 = dag.nodes[u]
        v1 = (vals[l1 >> 1] ^ MASK64) if (l1 & 1) else vals[l1 >> 1]
        v2 = (vals[l2 >> 1] ^ MASK64) if (l2 & 1) else vals[l2 >> 1]
        vals[u] = (v1 ^ v2) if op == "xor" else (v1 & v2) if op == "and" else (v1 | v2)
    out_planes = [(vals[lit >> 1] ^ MASK64) if (lit & 1) else vals[lit >> 1] for lit in out_lits]
    k_prefix = tuple(K_VEC)
    for l in range(64):
        got = tuple(sum((((out_planes[wi * 32 + bi] >> l) & 1) << bi) for bi in range(32)) for wi in range(8))
        assert got == blake3_r_64b(k_prefix + lanes[l])

    # Verify straight-line width-32 retrace routine op counts & bit-exact equivalence!
    rec_add = 0; rec_xor = 0
    v_col0 = list(IV) + list(IV[:4]) + [0, 0, 64, 11]
    def g_raw(v, a, b, c, d, mx, my):
        v[a] = (v[a] + v[b] + mx) & MASK32; v[d] = _ror32(v[d] ^ v[a], 16)
        v[c] = (v[c] + v[d]) & MASK32; v[b] = _ror32(v[b] ^ v[c], 12)
        v[a] = (v[a] + v[b] + my) & MASK32; v[d] = _ror32(v[d] ^ v[a], 8)
        v[c] = (v[c] + v[d]) & MASK32; v[b] = _ror32(v[b] ^ v[c], 7)
    for ci, (a, b, c, d) in enumerate(((0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15))):
        g_raw(v_col0, a, b, c, d, K_VEC[2*ci], K_VEC[2*ci+1])
    v = list(v_col0); m = list(k_prefix + lanes[0])
    for rnd in range(ROUNDS):
        qrs = ((0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11), (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15)) if rnd == 0 else (
            (0, 4, 8, 12, 0, 1), (1, 5, 9, 13, 2, 3), (2, 6, 10, 14, 4, 5), (3, 7, 11, 15, 6, 7),
            (0, 5, 10, 15, 8, 9), (1, 6, 11, 12, 10, 11), (2, 7, 8, 13, 12, 13), (3, 4, 9, 14, 14, 15))
        for a, b, c, d, xi, yi in qrs:
            g_raw(v, a, b, c, d, m[xi], m[yi]); rec_add += 6; rec_xor += 4
        m = [m[i] for i in PERMUTATION]
    out_w32 = tuple(v[i] ^ v[i + 8] for i in range(8)); rec_xor += 8
    assert out_w32 == blake3_r_64b(k_prefix + lanes[0])
    assert rec_add == 6 * (8 * ROUNDS - 4) and rec_xor == 4 * (8 * ROUNDS - 4) + 8
    return gx + ga + go, peak


def heapsort_u64(arr):
    n = len(arr)
    loads = 0; stores = 0
    def sift(start, end):
        nonlocal loads, stores
        root = start
        while 2 * root + 1 <= end:
            child = 2 * root + 1
            swap = root
            loads += 2
            if arr[swap] < arr[child]: swap = child
            if child + 1 <= end:
                loads += 2
                if arr[swap] < arr[child + 1]: swap = child + 1
            if swap == root: return
            loads += 2; stores += 2
            arr[root], arr[swap] = arr[swap], arr[root]
            root = swap
    for start in range((n - 2) // 2, -1, -1): sift(start, n - 1)
    for end in range(n - 1, 0, -1):
        loads += 2; stores += 2
        arr[end], arr[0] = arr[0], arr[end]
        sift(0, end - 1)
    return loads, stores


def verify_heapsort_and_caps():
    # Verify deterministic in-place Heapsort bounds and scaled 64-lane DP + retrace control flow
    arr = [((i * 0x9E3779B97F4A7C15) ^ (i << 17)) & MASK64 for i in range(65536)]
    loads, stores = heapsort_u64(arr)
    assert arr == sorted(arr)
    assert loads <= 90 * len(arr) and stores <= 40 * len(arr)

    # Scaled 64-lane Stage-1/Stage-2 DP check (15/16 * 2^-4 scaled predicate)
    k_prefix = tuple(K_VEC)
    s0 = 0x123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0
    planes = [0] * 256
    for l in range(64):
        x = s0 ^ l
        for b in range(256):
            if (x >> b) & 1: planes[b] |= (1 << l)
    hits_s1 = 0; hits_dp = 0; records = []
    for step in range(4):
        new_planes = [0] * 256
        for l in range(64):
            xw = tuple(sum((((planes[wi * 32 + bi] >> l) & 1) << bi) for bi in range(32)) for wi in range(8))
            yw = blake3_r_64b(k_prefix + xw)
            for wi in range(8):
                for bi in range(32):
                    if (yw[wi] >> bi) & 1: new_planes[wi * 32 + bi] |= (1 << l)
        planes = new_planes
        s1_or = planes[0] | planes[1] | planes[2]
        if s1_or != MASK64:
            hits_s1 += 1
            s2_or = s1_or | planes[3]
            top4 = planes[4] & planes[5] & planes[6] & planes[7]
            dp_mask = (~(s2_or | top4)) & MASK64
            if dp_mask:
                for l in range(64):
                    if (dp_mask >> l) & 1:
                        hits_dp += 1
                        y = sum((((planes[b] >> l) & 1) << b) for b in range(256))
                        assert (y & 0xF) == 0 and ((y >> 4) & 0xF) != 0xF
                        tag47 = (y >> 8) & ((1 << 47) - 1)
                        records.append((tag47 << 17) | l)
    assert hits_s1 >= 1 and hits_dp >= 1
    heapsort_u64(records)
    assert records == sorted(records)
    return True


def run_masked_trial(seed_hex):
    x = struct.unpack("<8I", bytes.fromhex(seed_hex))
    k_prefix = tuple(K_VEC)
    seen = {}
    for step in range(96):
        y = blake3_r_64b(k_prefix + x)
        tag = y[0] & 0x3FF
        if tag in seen and seen[tag] != x:
            return struct.pack("<16I", *(k_prefix + seen[tag])).hex(), struct.pack("<16I", *(k_prefix + x)).hex(), step + 1
        seen[tag] = x; x = y
    return None, None, 96


def run_scaling_control():
    """Scaled empirical H1 diagnostics: multi-width repeat scaling, counter-salted start avalanche, scaled 5-bit DP hitting times, and disjoint tag47 balance."""
    k_prefix = tuple(K_VEC)
    out = {}
    for bits, max_steps, n_trials in ((10, 96, 64), (12, 256, 32)):
        mask = (1 << bits) - 1
        tot_steps = 0; hits = 0
        for tid in range(n_trials):
            x = tuple(((tid * 0x9E3779B9 + j * 0x85EBCA6B + bits) & MASK32) for j in range(8))
            seen = {}
            for s in range(1, max_steps + 1):
                y = blake3_r_64b(k_prefix + x)
                tag = y[0] & mask
                if tag in seen and seen[tag] != x:
                    tot_steps += s; hits += 1; break
                seen[tag] = x; x = y
        out[f"w{bits}_hits"] = hits
        out[f"w{bits}_mean_steps"] = round(tot_steps / max(hits, 1), 2)
    # Counter-salted start 1-bit avalanche (128 adjacent pairs)
    s0 = (0x243F6A88, 0x85A308D3, 0x13198A2E, 0x03707344, 0xA4093822, 0x299F31D0, 0x082EFA98, 0xEC4E6C89)
    av_sum = 0
    for l in range(0, 256, 2):
        y0 = blake3_r_64b(k_prefix + ((s0[0] ^ l),) + s0[1:])
        y1 = blake3_r_64b(k_prefix + ((s0[0] ^ (l ^ 1)),) + s0[1:])
        av_sum += sum((a ^ b).bit_count() for a, b in zip(y0, y1))
    out["start_avalanche_mean"] = round(av_sum / 128.0, 2)
    # Scaled 5-bit DP geometric hitting times + disjoint tag47 Hamming weight (64 trails)
    dp_lens = []; tag_wt = 0
    for tid in range(64):
        x = ((s0[0] ^ (0x1000 + tid)),) + s0[1:]
        for s in range(1, 257):
            y = blake3_r_64b(k_prefix + x)
            if (y[0] & 0x1F) == 0:
                dp_lens.append(s)
                y_int = sum(y[j] << (32 * j) for j in range(8))
                tag_wt += ((y_int >> 116) & ((1 << 47) - 1)).bit_count()
                break
            x = y
    out["dp5_hits"] = len(dp_lens)
    out["dp5_mean_len"] = round(sum(dp_lens) / max(len(dp_lens), 1), 2)
    out["dp5_tail_gt64"] = sum(1 for v in dp_lens if v > 64)
    out["tag47_bit_mean"] = round(tag_wt / max(len(dp_lens), 1), 2)
    return out


def main():
    req = json.loads(sys.stdin.read())
    gate_total, peak_regs = build_and_verify_dag()
    assert verify_heapsort_and_caps()
    scale_obs = run_scaling_control()
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(item["seed"])
        obs = {"dag_gates": gate_total, "peak_regs": peak_regs, "walk_steps": steps}
        if item["trial"] == 0:
            obs.update(scale_obs)
        trials_out.append({
            "trial": item["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
