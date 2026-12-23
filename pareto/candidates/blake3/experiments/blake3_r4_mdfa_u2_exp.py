#!/usr/bin/env python3
"""Self-contained deterministic experiment for blake3-r4-prefix-v1 (OptDag K=0xC0000001, L=8, U=2, B=256 spec).

Builds the exact 23,460-gate straight-line Boolean circuit for single-block 64-byte
unkeyed 4-round BLAKE3 on M(x) = [0xC0000001]*8 || x, verifies bit-exact 8-lane
bit-sliced equivalence, verifies bit-exact equivalence between U-unrolled B-step
speculative batching and stepwise execution plus all hard-cap halts (C_spec, C_tier1,
C_dp, C_cuts), and runs organizer-seeded 96-step walks checking 10-bit output-XOR repeats.
"""

import json
import struct
import sys

ROUNDS = 4
UNROLL_U = 2
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
K_CONST = 0xC0000001
MASK32 = 0xFFFFFFFF
MASK8 = 0xFF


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
    msg = [dag.word(K_CONST) for _ in range(8)] + [dag.word() for _ in range(8)]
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
    assert (gx, ga, go, len(nots)) == (19166, 3206, 1088, 2204)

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

    lanes = [tuple(((0x9E3779B9 * (l + 1) + 0x85EBCA6B * (j + 1) + (j << 17)) & MASK32) for j in range(8)) for l in range(8)]
    vals = {0: 0}
    for u in live:
        if dag.nodes[u][0] == "in":
            idx = dag.nodes[u][1]; wi, bi = idx >> 5, idx & 31; plane = 0
            for l in range(8):
                if (lanes[l][wi] >> bi) & 1: plane |= (1 << l)
            vals[u] = plane
    for u in order:
        op, l1, l2 = dag.nodes[u]
        v1 = (vals[l1 >> 1] ^ MASK8) if (l1 & 1) else vals[l1 >> 1]
        v2 = (vals[l2 >> 1] ^ MASK8) if (l2 & 1) else vals[l2 >> 1]
        vals[u] = (v1 ^ v2) if op == "xor" else (v1 & v2) if op == "and" else (v1 | v2)
    out_planes = [(vals[lit >> 1] ^ MASK8) if (lit & 1) else vals[lit >> 1] for lit in out_lits]
    k_prefix = (K_CONST,) * 8
    for l in range(8):
        got = tuple(sum((((out_planes[wi * 32 + bi] >> l) & 1) << bi) for bi in range(32)) for wi in range(8))
        assert got == blake3_r_64b(k_prefix + lanes[l])
    return gx + ga + go, peak


def run_masked_trial(seed_hex):
    x = struct.unpack("<8I", bytes.fromhex(seed_hex))
    k_prefix = (K_CONST,) * 8
    seen = {}
    for step in range(96):
        y = blake3_r_64b(k_prefix + x)
        tag = y[0] & 0x3FF
        if tag in seen and seen[tag] != x:
            return struct.pack("<16I", *(k_prefix + seen[tag])).hex(), struct.pack("<16I", *(k_prefix + x)).hex(), step + 1
        seen[tag] = x; x = y
    return None, None, 96


def verify_control_flow_and_caps():
    k_prefix = (K_CONST,) * 8
    L_lanes = 8

    def step_x(x_int):
        xw = tuple((x_int >> (32 * i)) & MASK32 for i in range(8))
        yw = blake3_r_64b(k_prefix + xw)
        out = 0
        for i in range(8): out |= (yw[i] << (32 * i))
        return out

    def run_sm(n_outer, n_batches_inner, batch_B, unroll_U, cut_stride, e_max_epochs, c_spec, c_tier1, c_dp, c_cuts, c_verify, t1_mask, dp_mask, s0, speculative=True):
        assert batch_B % unroll_U == 0
        c_trails = L_lanes + c_dp + c_cuts
        planes = [0] * 256; meta = [0] * 16; buckets = {b: [] for b in range(512)}

        def scatter_lane(l, x_val):
            bit = 1 << l; clr = ~bit
            for b in range(256): planes[b] = (planes[b] & clr) | (((x_val >> b) & 1) << l)

        def extract_lane(l):
            yv = 0
            for b in range(256):
                if (planes[b] >> l) & 1: yv |= (1 << b)
            return yv

        def step_all():
            for l in range(L_lanes): scatter_lane(l, step_x(extract_lane(l)))

        def check_t1():
            t1_or = 0
            for b in range(t1_mask): t1_or |= planes[b]
            return t1_or, (~t1_or) & MASK8

        for l in range(L_lanes):
            scatter_lane(l, (s0 + l) & ((1 << 256) - 1)); meta[l] = l; meta[8 + l] = 0
        next_trail_id = L_lanes
        spec_cnt = tier1_cnt = dp_cnt = cut_cnt = verify_cnt = 0

        for outer in range(n_outer):
            for _ in range(n_batches_inner):
                if speculative:
                    saved = list(planes); t1_acc = 0
                    for _ in range(batch_B // unroll_U):
                        for _ in range(unroll_U):
                            step_all(); _, t1_hit = check_t1(); t1_acc |= t1_hit
                    if t1_acc == 0: continue
                    spec_cnt += 1
                    if spec_cnt > c_spec: return "HALT_SPEC_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                    planes = saved
                for _ in range(batch_B):
                    step_all(); t1_or, t1_hit = check_t1()
                    if t1_hit != 0:
                        tier1_cnt += 1
                        if tier1_cnt > c_tier1: return "HALT_TIER1_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                        dp_or = t1_or
                        for b in range(t1_mask, dp_mask): dp_or |= planes[b]
                        dp_hit = (~dp_or) & MASK8
                        if dp_hit != 0:
                            for l in range(L_lanes):
                                if (dp_hit >> l) & 1:
                                    dp_cnt += 1
                                    if dp_cnt > c_dp: return "HALT_DP_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    y = extract_lane(l); cur_id = meta[l]
                                    bkt = (y >> dp_mask) & 0x1FF; tag = (y >> (dp_mask + 9)) & ((1 << 47) - 1)
                                    matched = next((oid for oid, otag in buckets[bkt] if otag == tag and oid != cur_id), None)
                                    if matched is not None:
                                        verify_cnt += 1
                                        if verify_cnt > c_verify: return "HALT_VERIFY_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                        return "HALT_VERIFY_CALLED", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    if len(buckets[bkt]) < 128: buckets[bkt].append((cur_id, tag))
                                    if next_trail_id >= c_trails: return "HALT_TRAIL_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                                    meta[l] = next_trail_id; meta[8 + l] = outer; next_trail_id += 1
            if ((outer + 1) & (cut_stride - 1)) == 0:
                for l in range(L_lanes):
                    if (outer + 1 - meta[8 + l]) >= e_max_epochs:
                        cut_cnt += 1
                        if cut_cnt > c_cuts or next_trail_id >= c_trails:
                            return "HALT_CUT_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                        scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                        meta[l] = next_trail_id; meta[8 + l] = outer + 1; next_trail_id += 1
        return "DONE", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)

    r_spec = run_sm(1, 3, 8, UNROLL_U, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=True)
    r_step = run_sm(1, 3, 8, 1, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=False)
    assert r_spec[0] == r_step[0] and r_spec[2:6] == r_step[2:6]
    assert run_sm(1, 2, 4, UNROLL_U, 2, 10, c_spec=0, c_tier1=10, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:2] == ("HALT_SPEC_CAP", 1)
    assert run_sm(1, 2, 4, UNROLL_U, 2, 10, c_spec=10, c_tier1=0, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:3] == ("HALT_TIER1_CAP", 1, 1)
    assert run_sm(1, 2, 4, UNROLL_U, 2, 10, c_spec=10, c_tier1=10, c_dp=0, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=0, s0=2)[0:4] == ("HALT_DP_CAP", 1, 1, 1)
    assert run_sm(2, 1, 4, UNROLL_U, 1, 1, c_spec=100, c_tier1=100, c_dp=100, c_cuts=0, c_verify=1, t1_mask=16, dp_mask=32, s0=3)[0:5:4] == ("HALT_CUT_CAP", 1)
    return True


def main():
    req = json.loads(sys.stdin.read())
    gate_total, peak_regs = build_and_verify_dag()
    assert verify_control_flow_and_caps()
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(item["seed"])
        trials_out.append({
            "trial": item["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": {"dag_gates": gate_total, "peak_regs": peak_regs, "walk_steps": steps},
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
