#!/usr/bin/env python3
"""Self-contained deterministic experiment for blake3-r4-prefix-v1.

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Builds the exact 24,306-gate straight-line Boolean circuit for single-block 64-byte
unkeyed 4-round BLAKE3 on M(x) = [0x40000001]*8 || x, verifies bit-exact 16-lane
bit-sliced equivalence against independent 4-round BLAKE3, verifies all scaled
control-flow hard-cap halts (C_tier1, C_dp, C_cuts), and executes organizer-seeded
96-step walks checking 10-bit output-XOR mask repeats (mask_hex = ff0300...00).
"""

import json
import struct
import sys

ROUNDS = 4
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERMUTATION = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
K_CONST = 0x40000001
MASK32 = 0xFFFFFFFF


def _ror32(v, n):
    return ((v >> n) | (v << (32 - n))) & MASK32


def blake3_r_64b(words16):
    """Independent reference for single-block 64-byte unkeyed 4-round BLAKE3."""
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


class DagBuilder:
    """Deterministic builder for the 24,306-gate M(x)=K||x 4-round BLAKE3 circuit."""

    def __init__(self):
        self.nodes = [("const",)]
        self.n_in = 0
        self.memo = {}

    def word(self, constant=None):
        if constant is not None:
            return [(constant >> i) & 1 for i in range(32)]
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
            lit = len(self.nodes) * 2
            self.nodes.append(key)
            self.memo[key] = lit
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
                lit = len(self.nodes) * 2
                self.nodes.append(key)
                self.memo[key] = lit
            return self.memo[key] ^ 1
        key = ("and", a, b)
        if key not in self.memo:
            lit = len(self.nodes) * 2
            self.nodes.append(key)
            self.memo[key] = lit
        return self.memo[key]

    def bor(self, a, b):
        return self.band(a ^ 1, b ^ 1) ^ 1

    def wxor(self, x, y):
        return [self.xor(a, b) for a, b in zip(x, y)]

    def ror(self, w, n):
        return w[n:] + w[:n]

    def add2(self, a, b, cin=0):
        out = []
        cy = cin
        for i in range(32):
            vals = (a[i], b[i], cy)
            c1 = (vals[0] == 1) + (vals[1] == 1) + (vals[2] == 1)
            vs = [v for v in vals if v > 1]
            nv = len(vs)
            if nv == 0:
                out.append(c1 & 1)
                cy = c1 >> 1
            elif nv == 1:
                v = vs[0]
                if c1 == 0:
                    out.append(v); cy = 0
                elif c1 == 1:
                    out.append(v ^ 1); cy = v
                else:
                    out.append(v); cy = 1
            elif nv == 2:
                u, v = vs
                p = self.xor(u, v)
                if c1 == 0:
                    out.append(p)
                    cy = self.band(u, v) if i < 31 else 0
                else:
                    out.append(p ^ 1)
                    cy = self.bor(u, v) if i < 31 else 0
            else:
                u, v, w = vs
                t1 = self.xor(u, w)
                t2 = self.xor(v, w)
                out.append(self.xor(t1, v))
                cy = self.xor(w, self.band(t1, t2)) if i < 31 else 0
        return out

    def add2_k(self, a, b):
        out = []
        cy = 1
        for i in range(32):
            ai, bi = a[i], b[i]
            if i == 30 and ai > 1 and bi > 1 and cy > 1:
                t1 = self.xor(ai, cy)
                t2 = self.xor(bi, cy)
                out.append(self.xor(t1, bi) ^ 1)
                cy = self.bor(t1, t2)
            else:
                vals = (ai, bi, cy)
                c1 = (vals[0] == 1) + (vals[1] == 1) + (vals[2] == 1)
                vs = [v for v in vals if v > 1]
                nv = len(vs)
                if nv == 0:
                    out.append(c1 & 1); cy = c1 >> 1
                elif nv == 1:
                    v = vs[0]
                    if c1 == 0: out.append(v); cy = 0
                    elif c1 == 1: out.append(v ^ 1); cy = v
                    else: out.append(v); cy = 1
                elif nv == 2:
                    u, v = vs
                    p = self.xor(u, v)
                    if c1 == 0:
                        out.append(p)
                        cy = self.band(u, v) if i < 31 else 0
                    else:
                        out.append(p ^ 1)
                        cy = self.bor(u, v) if i < 31 else 0
                else:
                    u, v, w = vs
                    t1 = self.xor(u, w)
                    t2 = self.xor(v, w)
                    out.append(self.xor(t1, v))
                    cy = self.xor(w, self.band(t1, t2)) if i < 31 else 0
        return out

    def add3(self, a, b, c):
        if all(x <= 1 for x in c):
            cv = sum(x << i for i, x in enumerate(c))
            if cv == K_CONST:
                if all(x <= 1 for x in a) and all(x <= 1 for x in b):
                    av = sum(x << i for i, x in enumerate(a))
                    bv = sum(x << i for i, x in enumerate(b))
                    return self.word((av + bv + cv) & MASK32)
                return self.add2_k(a, b)
        if all(x <= 1 for x in a) and all(x <= 1 for x in b):
            av = sum(x << i for i, x in enumerate(a))
            bv = sum(x << i for i, x in enumerate(b))
            return self.add2(c, self.word((av + bv) & MASK32))
        s = []
        cy = [0]
        for i in range(32):
            u, v, w = a[i], b[i], c[i]
            t1 = self.xor(u, w)
            t2 = self.xor(v, w)
            s.append(self.xor(t1, v))
            if i < 31:
                cy.append(self.xor(w, self.band(t1, t2)))
        return self.add2(s, cy)


def build_and_verify_dag():
    dag = DagBuilder()
    cv = [dag.word(v) for v in IV]
    msg = [dag.word(K_CONST) for _ in range(8)] + [dag.word() for _ in range(8)]
    st = cv + [dag.word(v) for v in IV[:4]] + [dag.word(v) for v in (0, 0, 64, 11)]

    def g(a, b, c, d, x, y):
        st[a] = dag.add3(st[a], st[b], x)
        st[d] = dag.ror(dag.wxor(st[d], st[a]), 16)
        st[c] = dag.add2(st[c], st[d])
        st[b] = dag.ror(dag.wxor(st[b], st[c]), 12)
        st[a] = dag.add3(st[a], st[b], y)
        st[d] = dag.ror(dag.wxor(st[d], st[a]), 8)
        st[c] = dag.add2(st[c], st[d])
        st[b] = dag.ror(dag.wxor(st[b], st[c]), 7)

    m = list(msg)
    for _ in range(ROUNDS):
        g(0, 4, 8, 12, m[0], m[1]); g(1, 5, 9, 13, m[2], m[3])
        g(2, 6, 10, 14, m[4], m[5]); g(3, 7, 11, 15, m[6], m[7])
        g(0, 5, 10, 15, m[8], m[9]); g(1, 6, 11, 12, m[10], m[11])
        g(2, 7, 8, 13, m[12], m[13]); g(3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERMUTATION]

    outs = [dag.wxor(st[i], st[i + 8]) for i in range(8)]
    out_lits = [lit for w in outs for lit in w]

    live = set()
    stk = [lit >> 1 for lit in out_lits]
    while stk:
        u = stk.pop()
        if u in live: continue
        live.add(u)
        op = dag.nodes[u][0]
        if op in ("xor", "and", "or"):
            stk.append(dag.nodes[u][1] >> 1)
            stk.append(dag.nodes[u][2] >> 1)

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

    assert (gx, ga, go, len(nots)) == (20009, 3248, 1049, 2264)

    last_use = {}
    for step_idx, u in enumerate(order):
        last_use[dag.nodes[u][1] >> 1] = step_idx
        last_use[dag.nodes[u][2] >> 1] = step_idx
    for lit in out_lits:
        last_use[lit >> 1] = len(order)
    alive = {u for u in live if dag.nodes[u][0] == "in"}
    peak = len(alive)
    for step_idx, u in enumerate(order):
        alive.add(u)
        if len(alive) > peak: peak = len(alive)
        for ch in (dag.nodes[u][1] >> 1, dag.nodes[u][2] >> 1):
            if last_use.get(ch, -1) == step_idx and ch in alive:
                alive.remove(ch)
    assert peak == 801

    # Verify 16-lane bit-sliced equivalence against blake3_r_64b
    L = 16
    maskL = (1 << L) - 1
    lanes = []
    for l in range(L):
        w = tuple(((0x9E3779B9 * (l + 1) + 0x85EBCA6B * (j + 1) + (j << 17)) & MASK32) for j in range(8))
        lanes.append(w)

    vals = {0: 0}
    for u in live:
        if dag.nodes[u][0] == "in":
            idx = dag.nodes[u][1]
            wi, bi = idx >> 5, idx & 31
            plane = 0
            for l in range(L):
                if (lanes[l][wi] >> bi) & 1:
                    plane |= (1 << l)
            vals[u] = plane

    for u in order:
        op, l1, l2 = dag.nodes[u]
        v1 = (vals[l1 >> 1] ^ maskL) if (l1 & 1) else vals[l1 >> 1]
        v2 = (vals[l2 >> 1] ^ maskL) if (l2 & 1) else vals[l2 >> 1]
        vals[u] = (v1 ^ v2) if op == "xor" else (v1 & v2) if op == "and" else (v1 | v2)

    out_planes = [(vals[lit >> 1] ^ maskL) if (lit & 1) else vals[lit >> 1] for lit in out_lits]
    k_prefix = (K_CONST,) * 8
    for l in range(L):
        got = []
        for wi in range(8):
            wv = 0
            for bi in range(32):
                if (out_planes[wi * 32 + bi] >> l) & 1:
                    wv |= (1 << bi)
            got.append(wv)
        ref = blake3_r_64b(k_prefix + lanes[l])
        assert tuple(got) == ref, f"16-lane DAG mismatch at lane {l}"
    return gx + ga + go, peak


def run_masked_trial(seed_hex):
    """Run one 96-step walk on M(x) = [0x40000001]*8 || x checking 10-bit digest-XOR repeats."""
    s = bytes.fromhex(seed_hex)
    x = struct.unpack("<8I", s)
    k_prefix = (K_CONST,) * 8
    seen = {}
    for step in range(96):
        y = blake3_r_64b(k_prefix + x)
        tag = y[0] & 0x3FF
        if tag in seen and seen[tag] != x:
            ma = struct.pack("<16I", *(k_prefix + seen[tag]))
            mb = struct.pack("<16I", *(k_prefix + x))
            return ma.hex(), mb.hex(), step + 1
        seen[tag] = x
        x = y
    return None, None, 96


def verify_control_flow_and_caps():
    """Exercise exact Appendix A control-flow state machine and assert every hard-cap halt."""
    k_prefix = (K_CONST,) * 8
    L_lanes = 16

    def step_x(x_int):
        xw = tuple((x_int >> (32 * i)) & MASK32 for i in range(8))
        yw = blake3_r_64b(k_prefix + xw)
        out = 0
        for i in range(8):
            out |= (yw[i] << (32 * i))
        return out

    def run_sm(n_outer, n_inner, cut_stride, e_max_epochs, c_tier1, c_dp, c_cuts, c_verify, l_cap, t1_mask, dp_mask, s0):
        c_trails = L_lanes + c_dp + c_cuts
        planes = [0] * 256
        meta = [0] * 32
        buckets = {b: [] for b in range(512)}

        def scatter_lane(l, x_val):
            bit = 1 << l
            clr = ~bit
            for b in range(256):
                planes[b] = (planes[b] & clr) | (((x_val >> b) & 1) << l)

        def extract_lane(l):
            yv = 0
            for b in range(256):
                if (planes[b] >> l) & 1:
                    yv |= (1 << b)
            return yv

        for l in range(L_lanes):
            scatter_lane(l, (s0 + l) & ((1 << 256) - 1))
            meta[l] = l
            meta[16 + l] = 0
        next_trail_id = L_lanes
        tier1_cnt = dp_cnt = cut_cnt = verify_cnt = 0

        for outer in range(n_outer):
            for _ in range(n_inner):
                for l in range(L_lanes):
                    scatter_lane(l, step_x(extract_lane(l)))
                t1_or = 0
                for b in range(t1_mask):
                    t1_or |= planes[b]
                t1_hit = (~t1_or) & ((1 << L_lanes) - 1)
                if t1_hit != 0:
                    tier1_cnt += 1
                    if tier1_cnt > c_tier1:
                        return "HALT_TIER1_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                    dp_or = t1_or
                    for b in range(t1_mask, dp_mask):
                        dp_or |= planes[b]
                    dp_hit = (~dp_or) & ((1 << L_lanes) - 1)
                    if dp_hit != 0:
                        for l in range(L_lanes):
                            if (dp_hit >> l) & 1:
                                dp_cnt += 1
                                if dp_cnt > c_dp:
                                    return "HALT_DP_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                                y = extract_lane(l)
                                cur_id = meta[l]
                                bkt = (y >> dp_mask) & 0x1FF
                                tag = (y >> (dp_mask + 9)) & ((1 << 47) - 1)
                                matched_id = None
                                for occ_id, occ_tag in buckets[bkt]:
                                    if occ_tag == tag and occ_id != cur_id:
                                        matched_id = occ_id
                                        break
                                if matched_id is not None:
                                    verify_cnt += 1
                                    if verify_cnt > c_verify:
                                        return "HALT_VERIFY_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                                    return "HALT_VERIFY_CALLED", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                                if len(buckets[bkt]) < 128:
                                    buckets[bkt].append((cur_id, tag))
                                if next_trail_id >= c_trails:
                                    return "HALT_TRAIL_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                                scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                                meta[l] = next_trail_id
                                meta[16 + l] = outer
                                next_trail_id += 1
            if ((outer + 1) & (cut_stride - 1)) == 0:
                for l in range(L_lanes):
                    if (outer + 1 - meta[16 + l]) >= e_max_epochs:
                        cut_cnt += 1
                        if cut_cnt > c_cuts or next_trail_id >= c_trails:
                            return "HALT_CUT_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                        scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                        meta[l] = next_trail_id
                        meta[16 + l] = outer + 1
                        next_trail_id += 1
        return "DONE", tier1_cnt, dp_cnt, cut_cnt, verify_cnt

    st, t1, _, _, _ = run_sm(1, 2, 1, 10, c_tier1=0, c_dp=10, c_cuts=10, c_verify=1, l_cap=8, t1_mask=0, dp_mask=4, s0=1)
    assert st == "HALT_TIER1_CAP" and t1 == 1
    st, _, dp, _, _ = run_sm(1, 2, 1, 10, c_tier1=10, c_dp=0, c_cuts=10, c_verify=1, l_cap=8, t1_mask=0, dp_mask=0, s0=2)
    assert st == "HALT_DP_CAP" and dp == 1
    st, _, _, cu, _ = run_sm(2, 1, 1, 1, c_tier1=100, c_dp=100, c_cuts=0, c_verify=1, l_cap=8, t1_mask=16, dp_mask=32, s0=3)
    assert st == "HALT_CUT_CAP" and cu == 1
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
            "observations": {
                "dag_gates": gate_total,
                "peak_regs": peak_regs,
                "walk_steps": steps,
            },
        })
    resp = {"schema_version": 1, "trials": trials_out}
    sys.stdout.write(json.dumps(resp, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
