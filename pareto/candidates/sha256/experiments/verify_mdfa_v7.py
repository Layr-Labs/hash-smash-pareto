# -*- coding: utf-8 -*-
"""
Deterministic HashSmash python-message-pairs-v1 experiment & GateDAGv7 circuit
verifier for SHA-256 r=50 (MDFA + column-DP + 6-round bijection Y_50).

Reads one JSON request from stdin and emits one JSON response to stdout:
1. Rebuilds the exact on-the-fly B_2 GateDAGv7 circuit for Y_50 from (M_1, S_8)
   and verifies bit-exact equivalence against full 3-block FIPS 180-4 SHA256_50
   (checking exact XOR=47449, AND=13223, total=60672, peak_live=960).
2. For each organizer trial seed, runs a deterministic birthday walk strictly
   inside the submitted 3-block message domain M(x) = M_1 || (W[0..7] || x) || PAD_3
   (128-byte messages; FIPS 180-4 appends PAD_3 as block 3) to produce a genuine
   distinct colliding message pair satisfying the declared 8-bit digest-xor-mask.

Stdlib only; deterministic on supplied trial seeds; zero network/OS-random/time.
"""

import hashlib
import heapq
import json
import struct
import sys

ROUNDS = 50
MASK32 = 0xFFFFFFFF
EXPECTED_XOR = 47449
EXPECTED_AND = 13223
EXPECTED_PEAK_LIVE = 960

STD_IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
STD_K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)

WIN_M1 = (0x4147595f, 0x4d315f52, 0x34385f56, 0x38000002, 0x20261222, 0xc6a079fc, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00048ef3, 0x00000000, 0x00000000)
WIN_S8 = (0x00000000, 0x00000000, 0x80000000, 0x00000000, 0x2af3823f, 0x2af3823f, 0x428922c0, 0x7a6d227c)
WIN_H1 = (0x5b730dbf, 0x28a64d04, 0x3709e4c4, 0x907234f8, 0x9cf89ad8, 0x28dfe46b, 0x213682e1, 0x7025436d)
WIN_W07 = (0x06c2b8b1, 0x8bc20c08, 0x6f7dfeff, 0xc5069cf2, 0xcc94b310, 0x113a5f48, 0xe00e4e92, 0xb1ad4b17)
PAD3_1024 = (0x80000000, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1024)


def ror32(x, n):
    return ((x >> n) | ((x << (32 - n)) & MASK32)) & MASK32


def S0_w(x):
    return ror32(x, 2) ^ ror32(x, 13) ^ ror32(x, 22)


def S1_w(x):
    return ror32(x, 6) ^ ror32(x, 11) ^ ror32(x, 25)


def s0_w(x):
    return ror32(x, 7) ^ ror32(x, 18) ^ (x >> 3)


def s1_w(x):
    return ror32(x, 17) ^ ror32(x, 19) ^ (x >> 10)


def compress_r(state, block_words, rounds=ROUNDS):
    w = list(block_words)
    K = STD_K
    for i in range(16, rounds):
        x = w[i - 15]
        y = w[i - 2]
        s0 = ((x >> 7) | ((x << 25) & 0xFFFFFFFF)) ^ ((x >> 18) | ((x << 14) & 0xFFFFFFFF)) ^ (x >> 3)
        s1 = ((y >> 17) | ((y << 15) & 0xFFFFFFFF)) ^ ((y >> 19) | ((y << 13) & 0xFFFFFFFF)) ^ (y >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & 0xFFFFFFFF)
    a, b, c, d, e, f, g, h = state
    for i in range(rounds):
        S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
        t1 = (h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
        S0 = ((a >> 2) | ((a << 30) & 0xFFFFFFFF)) ^ ((a >> 13) | ((a << 19) & 0xFFFFFFFF)) ^ ((a >> 22) | ((a << 10) & 0xFFFFFFFF))
        t2 = (S0 + ((a & b) ^ (a & c) ^ (b & c))) & 0xFFFFFFFF
        h = g; g = f; f = e; e = (d + t1) & 0xFFFFFFFF; d = c; c = b; b = a; a = (t1 + t2) & 0xFFFFFFFF
    return (
        (state[0] + a) & 0xFFFFFFFF, (state[1] + b) & 0xFFFFFFFF,
        (state[2] + c) & 0xFFFFFFFF, (state[3] + d) & 0xFFFFFFFF,
        (state[4] + e) & 0xFFFFFFFF, (state[5] + f) & 0xFFFFFFFF,
        (state[6] + g) & 0xFFFFFFFF, (state[7] + h) & 0xFFFFFFFF,
    )


def eval_yr_word(x_words, rounds=ROUNDS):
    """Word-level reference implementation of the exact 6-round partial bijection Y_r(x)."""
    w = list(WIN_W07) + list(x_words)
    K = STD_K
    for i in range(16, rounds):
        xi = w[i - 15]
        yi = w[i - 2]
        s0 = ((xi >> 7) | ((xi << 25) & 0xFFFFFFFF)) ^ ((xi >> 18) | ((xi << 14) & 0xFFFFFFFF)) ^ (xi >> 3)
        s1 = ((yi >> 17) | ((yi << 15) & 0xFFFFFFFF)) ^ ((yi >> 19) | ((yi << 13) & 0xFFFFFFFF)) ^ (yi >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & 0xFFFFFFFF)
    a, b, c, d, e, f, g, h = WIN_S8
    for i in range(8, rounds - 6):
        S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
        t1 = (h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
        S0 = ((a >> 2) | ((a << 30) & 0xFFFFFFFF)) ^ ((a >> 13) | ((a << 19) & 0xFFFFFFFF)) ^ ((a >> 22) | ((a << 10) & 0xFFFFFFFF))
        t2 = (S0 + ((a & b) ^ (a & c) ^ (b & c))) & 0xFFFFFFFF
        h = g; g = f; f = e; e = (d + t1) & 0xFFFFFFFF; d = c; c = b; b = a; a = (t1 + t2) & 0xFFFFFFFF
    # Round rounds - 6
    i = rounds - 6
    S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
    t1 = (h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
    ap_rm5 = (t1 + ((a & b) ^ (a & c) ^ (b & c))) & 0xFFFFFFFF
    e_next = (d + t1) & 0xFFFFFFFF
    a_rm6, a_rm7, a_rm8 = a, b, c
    h = g; g = f; f = e; e = e_next
    # Round rounds - 5
    i = rounds - 5
    S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
    t1_rm5 = (h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
    e_next = (a_rm8 + t1_rm5) & 0xFFFFFFFF
    h = g; g = f; f = e; e = e_next
    # Round rounds - 4
    i = rounds - 4
    S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
    e_next = (a_rm7 + h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
    h = g; g = f; f = e; e = e_next
    # Round rounds - 3
    i = rounds - 3
    S1 = ((e >> 6) | ((e << 26) & 0xFFFFFFFF)) ^ ((e >> 11) | ((e << 21) & 0xFFFFFFFF)) ^ ((e >> 25) | ((e << 7) & 0xFFFFFFFF))
    e_next = (a_rm6 + h + S1 + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + K[i] + w[i]) & 0xFFFFFFFF
    h = g; g = f; f = e; e = e_next
    # Partial rounds - 2 and rounds - 1
    t1p_rm2 = (w[rounds - 2] + ((e & f) ^ ((~e & 0xFFFFFFFF) & g)) + h) & 0xFFFFFFFF
    hw_rm1 = (g + w[rounds - 1]) & 0xFFFFFFFF
    return (hw_rm1, t1p_rm2, a_rm6, a_rm7, t1_rm5, ap_rm5, e, f)


def reconstruct_s_r(y, rounds=ROUNDS):
    hw_rm1, t1p_rm2, a_rm6, a_rm7, t1_rm5, ap_rm5, e_rm2, e_rm3 = y
    maj = lambda a, b, c: ((a & b) ^ (a & c) ^ (b & c)) & MASK32
    ch = lambda e, f, g: ((e & f) ^ ((~e & MASK32) & g)) & MASK32
    t2 = lambda a, b, c: (S0_w(a) + maj(a, b, c)) & MASK32
    a_rm5 = (ap_rm5 + S0_w(a_rm6)) & MASK32
    a_rm4 = (t1_rm5 + t2(a_rm5, a_rm6, a_rm7)) & MASK32
    t1_rm4 = (e_rm3 - a_rm7) & MASK32
    a_rm3 = (t1_rm4 + t2(a_rm4, a_rm5, a_rm6)) & MASK32
    t1_rm3 = (e_rm2 - a_rm6) & MASK32
    a_rm2 = (t1_rm3 + t2(a_rm3, a_rm4, a_rm5)) & MASK32
    t1_rm2 = (t1p_rm2 + S1_w(e_rm2) + STD_K[rounds - 2]) & MASK32
    a_rm1 = (t1_rm2 + t2(a_rm2, a_rm3, a_rm4)) & MASK32
    e_rm1 = (a_rm5 + t1_rm2) & MASK32
    t1_rm1 = (hw_rm1 + S1_w(e_rm1) + ch(e_rm1, e_rm2, e_rm3) + STD_K[rounds - 1]) & MASK32
    a_r = (t1_rm1 + t2(a_rm1, a_rm2, a_rm3)) & MASK32
    e_r = (a_rm4 + t1_rm1) & MASK32
    return (a_r, a_rm1, a_rm2, a_rm3, e_r, e_rm1, e_rm2, e_rm3)


class GateDAGv7:
    """Exact B_2 Boolean circuit DAG (AND2=1, XOR2=1, NOT=0) with MDFA/P1S2/PFA column DP."""

    def __init__(self):
        self.nodes = [("const0",)]
        self.cse = {}
        self.n_inputs = 0
        self._col_cache = {}

    def const_word(self, val):
        return [(val >> i) & 1 for i in range(32)]

    def new_input_word(self, width=32):
        out = []
        for _ in range(width):
            idx = len(self.nodes)
            self.nodes.append(("in", self.n_inputs))
            self.n_inputs += 1
            out.append(idx * 2)
        return out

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
        if key in self.cse:
            return self.cse[key] ^ inv
        lit = len(self.nodes) * 2
        self.nodes.append(key)
        self.cse[key] = lit
        return lit ^ inv

    def band(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        if a == b: return a
        if a == (b ^ 1): return 0
        if a > b: a, b = b, a
        key = ("and", a, b)
        if key in self.cse:
            return self.cse[key]
        lit = len(self.nodes) * 2
        self.nodes.append(key)
        self.cse[key] = lit
        return lit

    def bor(self, a, b):
        return self.band(a ^ 1, b ^ 1) ^ 1

    def wxor(self, x, y): return [self.xor(a, b) for a, b in zip(x, y)]
    def wand(self, x, y): return [self.band(a, b) for a, b in zip(x, y)]
    def ror(self, x, n): return x[n:] + x[:n]
    def shr(self, x, n): return x[n:] + [0] * n

    def half_adder(self, a, b):
        return self.xor(a, b), self.band(a, b)

    def full_adder(self, a, b, c):
        vals = [a, b, c]
        if 0 in vals:
            rem = [v for v in vals if v != 0]
            if not rem: return 0, 0
            if len(rem) == 1: return rem[0], 0
            return self.half_adder(rem[0], rem[1])
        if 1 in vals:
            rem = [v for v in vals if v != 1]
            if not rem: return 1, 1
            if len(rem) == 1: return rem[0] ^ 1, rem[0]
            return self.xor(rem[0], rem[1]) ^ 1, self.bor(rem[0], rem[1])
        x = self.xor(a, c)
        y = self.xor(b, c)
        s = self.xor(x, b)
        cout = self.xor(self.band(x, y), c)
        return s, cout

    def mdfa(self, p1, x2, x3, x4, p2):
        g1 = self.xor(p1, x3); g2 = self.xor(x2, g1); g3 = self.xor(p2, g1)
        g4 = self.bor(p1, g2); g5 = self.xor(g1, g4); g6 = self.xor(x4, g3)
        g7 = self.band(p2 ^ 1, g6); g8 = self.xor(g4, g7)
        return g3, g8, g5

    def mdfa_c0(self, p1, x2, x4, p2):
        g1 = self.xor(p1, x4); g2 = self.bor(p1, x2); g3 = self.band(p2 ^ 1, g1)
        g4 = self.xor(p1, p2); g5 = self.xor(g2, g3); g6 = self.xor(p1, g2)
        return g4, g5, g6

    def mdfa_c1(self, p1, x2, x4, p2):
        g1 = self.bor(x4, p2); g2 = self.xor(x2, p2); g3 = self.band(p1, g2 ^ 1)
        g4 = self.xor(g1, g3); g5 = self.xor(p1, p2); g6 = self.xor(x2, g4)
        return g5 ^ 1, g6, g1

    def pfa(self, p, x2, w):
        if w == 0: return p, self.band(p ^ 1, x2)
        if w == 1: return p ^ 1, self.bor(p, x2)
        s = self.xor(p, w); q = self.xor(x2, w); r = self.band(p, q)
        return s, self.xor(x2, r)

    def p1s2(self, p1, x2, x3, x4):
        g1 = self.band(x3, x4); g2 = self.xor(x3, x4); g3 = self.bor(p1, x2)
        g4 = self.band(p1, g2 ^ 1); g5 = self.band(g3, g4 ^ 1); g6 = self.xor(p1, g2)
        return g6, self.xor(g1, g5), g1

    def _plan_add(self, col_pairs, col_singles, col_k):
        def get_col_plans(p, s, k):
            key = (p, s, k)
            if key in self._col_cache:
                return self._col_cache[key]
            start = (p, s, k, 0, 0)
            dist = {start: 0}
            parent = {}
            pq = [(0, start)]
            best_end = {}
            while pq:
                cost, st = heapq.heappop(pq)
                if cost > dist.get(st, 10**9): continue
                cp, cs, ck, op, os_ = st
                if cp == 0 and cs + ck <= 1:
                    ek = (op, os_)
                    if ek not in best_end or cost < best_end[ek][0]:
                        ops = []
                        cur = st
                        while cur in parent:
                            prev, opname = parent[cur]
                            ops.append(opname)
                            cur = prev
                        ops.reverse()
                        best_end[ek] = (cost, ops)
                    continue
                moves = []
                if ck >= 1 and cs >= 1: moves.append((0, "cHA", (cp, cs, ck - 1, op, os_ + 1)))
                if cp >= 1 and ck >= 1: moves.append((1, "cPFA", (cp - 1, cs + 1, ck - 1, op, os_ + 1)))
                if cp >= 1: moves.append((1, "pHA", (cp - 1, cs + 1, ck, op, os_ + 1)))
                if cs >= 2 and ck >= 1: moves.append((2, "cFA", (cp, cs - 1, ck - 1, op, os_ + 1)))
                if cs >= 2:
                    moves.append((1, "pair", (cp + 1, cs - 2, ck, op, os_)))
                    moves.append((2, "HA", (cp, cs - 1, ck, op, os_ + 1)))
                if cp >= 1 and cs >= 1: moves.append((4, "PFA", (cp - 1, cs, ck, op, os_ + 1)))
                if cs >= 3: moves.append((5, "FA", (cp, cs - 2, ck, op, os_ + 1)))
                if cp >= 2: moves.append((6, "MDFA0", (cp - 2, cs + 1, ck, op + 1, os_)))
                if cp >= 2 and ck >= 1: moves.append((6, "MDFA1", (cp - 2, cs + 1, ck - 1, op + 1, os_)))
                if cp >= 1 and cs >= 2: moves.append((7, "P1S2", (cp - 1, cs - 1, ck, op + 1, os_)))
                if cp >= 2 and cs >= 1: moves.append((8, "MDFA", (cp - 2, cs, ck, op + 1, os_)))
                for dc, opname, nst in moves:
                    nc = cost + dc
                    if nc < dist.get(nst, 10**9):
                        dist[nst] = nc
                        parent[nst] = (st, opname)
                        heapq.heappush(pq, (nc, nst))
            res = [(ek, val[0], val[1]) for ek, val in best_end.items()]
            self._col_cache[key] = res
            return res

        dp = [{(0, 0): (0, None, None)}]
        for col in range(31):
            dp_w, ds_w, ki = len(col_pairs[col]), len(col_singles[col]), col_k[col]
            ndp = {}
            for (cp, cs), (c, _, _) in dp[col].items():
                for (op, os_), dc, ops in get_col_plans(dp_w + cp, ds_w + cs, ki):
                    if op * 2 + os_ > 8: continue
                    nc = c + dc
                    if (op, os_) not in ndp or nc < ndp[(op, os_)][0]:
                        ndp[(op, os_)] = (nc, (cp, cs), ops)
            dp.append(ndp)
        best_cost, best_st = 10**9, None
        for (cp, cs), (c, _, _) in dp[31].items():
            tot = c + max(0, len(col_pairs[31]) + len(col_singles[31]) + cp + cs - 1)
            if tot < best_cost:
                best_cost, best_st = tot, (cp, cs)
        plans = [[] for _ in range(31)]
        cur = best_st
        for col in range(30, -1, -1):
            _, prev, ops = dp[col + 1][cur]
            plans[col] = ops
            cur = prev
        return best_cost, plans

    def _build_cols(self, words, const_val, pre_pairs, complement=False):
        c_acc = const_val & MASK32
        var_words, var_pairs = [], []
        for w in words:
            if all(b in (0, 1) for b in w):
                c_acc = (c_acc + sum(b << i for i, b in enumerate(w))) & MASK32
            else:
                var_words.append(w)
        if pre_pairs:
            for p_w, x2_w in pre_pairs:
                if all(b in (0, 1) for b in p_w) and all(b in (0, 1) for b in x2_w):
                    c_acc = (c_acc + sum(((p_w[i] ^ x2_w[i]) << i) for i in range(32)) + sum((x2_w[i] << i) for i in range(32))) & MASK32
                elif all(b == 0 for b in x2_w):
                    var_words.append(p_w)
                elif all(b == 1 for b in x2_w):
                    var_words.append([b ^ 1 for b in p_w])
                    c_acc = (c_acc + MASK32) & MASK32
                else:
                    var_pairs.append((p_w, x2_w))
        n_var = len(var_words) + 2 * len(var_pairs)
        if complement:
            var_words = [[b ^ 1 for b in w] for w in var_words]
            var_pairs = [(p_w, [b ^ 1 for b in x2_w]) for p_w, x2_w in var_pairs]
            c_acc = ((n_var - 1) - c_acc) & MASK32
        col_pairs, col_singles, col_k = [[] for _ in range(32)], [[] for _ in range(32)], [0] * 32
        for p_w, x2_w in var_pairs:
            for i in range(32):
                pi, x2i = p_w[i], x2_w[i]
                if pi in (0, 1) and x2i in (0, 1): col_k[i] += (pi ^ x2i) + x2i
                elif x2i == 0: col_singles[i].append(pi)
                elif x2i == 1: col_singles[i].append(pi ^ 1); col_k[i] += 1
                elif pi == 0:
                    if i + 1 < 32: col_singles[i + 1].append(x2i)
                elif pi == 1: col_k[i] += 1
                else: col_pairs[i].append((pi, x2i))
        for w in var_words:
            for i in range(32):
                bi = w[i]
                if bi == 1: col_k[i] += 1
                elif bi != 0: col_singles[i].append(bi)
        for i in range(32): col_k[i] += (c_acc >> i) & 1
        for i in range(31):
            if col_k[i] >= 2:
                col_k[i + 1] += col_k[i] // 2
                col_k[i] %= 2
        col_k[31] %= 2
        return col_pairs, col_singles, col_k

    def add_exact_dp(self, words, const_val=0, pre_pairs=None):
        cp0, cs0, ck0 = self._build_cols(words, const_val, pre_pairs, False)
        cost0, plans0 = self._plan_add(cp0, cs0, ck0)
        cp1, cs1, ck1 = self._build_cols(words, const_val, pre_pairs, True)
        cost1, plans1 = self._plan_add(cp1, cs1, ck1)
        use_comp = cost1 < cost0
        col_pairs, col_singles, col_k, plans = (cp1, cs1, ck1, plans1) if use_comp else (cp0, cs0, ck0, plans0)
        out = [0] * 32
        for col in range(31):
            ps, ss, kk = list(col_pairs[col]), list(col_singles[col]), col_k[col]
            for opname in plans[col]:
                if opname == "cHA":
                    kk -= 1; x = ss.pop(); ss.append(x ^ 1); col_singles[col + 1].append(x)
                elif opname == "cPFA":
                    kk -= 1; p, x2 = ps.pop(); s, cout = self.pfa(p, x2, 1); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "pHA":
                    p, x2 = ps.pop(); s, cout = self.pfa(p, x2, 0); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "cFA":
                    kk -= 1; a, b = ss.pop(), ss.pop(); s, cout = self.full_adder(1, a, b); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "pair":
                    a, b = ss.pop(), ss.pop(); ps.append((self.xor(a, b), b))
                elif opname == "HA":
                    a, b = ss.pop(), ss.pop(); s, cout = self.half_adder(a, b); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "PFA":
                    p, x2 = ps.pop(); w = ss.pop(); s, cout = self.pfa(p, x2, w); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "FA":
                    a, b, c = ss.pop(), ss.pop(), ss.pop(); s, cout = self.full_adder(a, b, c); ss.append(s); col_singles[col + 1].append(cout)
                elif opname == "MDFA0":
                    p1, x2 = ps.pop(); p2, x4 = ps.pop(); b0, pc, a1 = self.mdfa_c0(p1, x2, x4, p2); ss.append(b0); col_pairs[col + 1].append((pc, a1))
                elif opname == "MDFA1":
                    kk -= 1; p1, x2 = ps.pop(); p2, x4 = ps.pop(); b0, pc, a1 = self.mdfa_c1(p1, x2, x4, p2); ss.append(b0); col_pairs[col + 1].append((pc, a1))
                elif opname == "P1S2":
                    p1, x2 = ps.pop(); x3, x4 = ss.pop(), ss.pop(); b0, pc, a1 = self.p1s2(p1, x2, x3, x4); ss.append(b0); col_pairs[col + 1].append((pc, a1))
                elif opname == "MDFA":
                    p1, x2 = ps.pop(); p2, x4 = ps.pop(); x3 = ss.pop(); b0, pc, a1 = self.mdfa(p1, x2, x3, x4, p2); ss.append(b0); col_pairs[col + 1].append((pc, a1))
            out[col] = ss[0] if len(ss) == 1 else (1 if kk == 1 else 0)
        acc = col_k[31] & 1
        for t in [p for p, _ in col_pairs[31]] + list(col_singles[31]):
            acc = self.xor(acc, t)
        out[31] = acc
        return [b ^ 1 for b in out] if use_comp else out

    def eval_words(self, out_words, in_words):
        in_bits = [(w >> i) & 1 for w in in_words for i in range(32)]
        vals = [0] * len(self.nodes)
        for idx in range(1, len(self.nodes)):
            node = self.nodes[idx]
            op = node[0]
            if op == "in": vals[idx] = in_bits[node[1]]
            elif op == "xor":
                u, v = node[1], node[2]
                vals[idx] = (vals[u // 2] ^ (u & 1)) ^ (vals[v // 2] ^ (v & 1))
            else:
                u, v = node[1], node[2]
                vals[idx] = (vals[u // 2] ^ (u & 1)) & (vals[v // 2] ^ (v & 1))
        return [sum((vals[lit // 2] ^ (lit & 1)) << i for i, lit in enumerate(word)) for word in out_words]


    def eval_words_64(self, out_words, batch_in_words):
        """Bitsliced evaluation of 64 256-bit input vectors simultaneously."""
        k_lanes = len(batch_in_words)
        mask_all = (1 << k_lanes) - 1
        in_planes = [0] * 256
        for lane, in_w in enumerate(batch_in_words):
            bit = 1 << lane
            for wi in range(8):
                val = in_w[wi]
                base = wi * 32
                for bi in range(32):
                    if (val >> bi) & 1:
                        in_planes[base + bi] |= bit
        vals = [0] * len(self.nodes)
        for idx in range(1, len(self.nodes)):
            node = self.nodes[idx]
            op = node[0]
            if op == "in":
                vals[idx] = in_planes[node[1]]
            elif op == "xor":
                u, v = node[1], node[2]
                vu = vals[u // 2] ^ (mask_all if (u & 1) else 0)
                vv = vals[v // 2] ^ (mask_all if (v & 1) else 0)
                vals[idx] = vu ^ vv
            else:
                u, v = node[1], node[2]
                vu = vals[u // 2] ^ (mask_all if (u & 1) else 0)
                vv = vals[v // 2] ^ (mask_all if (v & 1) else 0)
                vals[idx] = vu & vv
        out_planes = [[(vals[lit // 2] ^ (mask_all if (lit & 1) else 0)) for lit in word] for word in out_words]
        res = []
        for lane in range(k_lanes):
            words = []
            for wi in range(8):
                acc = 0
                planes = out_planes[wi]
                for bi in range(32):
                    if (planes[bi] >> lane) & 1:
                        acc |= 1 << bi
                words.append(acc)
            res.append(tuple(words))
        return res


def verify_primitives_exhaustive():
    """Exhaustively verify all 5 SAT-synthesized B_2 compressor cells over all 2^k inputs."""
    d = GateDAGv7()
    # MDFA (32/32)
    for x1 in (0, 1):
        for x2 in (0, 1):
            for x3 in (0, 1):
                for x4 in (0, 1):
                    for x5 in (0, 1):
                        b0, pc, a1 = d.mdfa(x1 ^ x2, x2, x3, x4, x4 ^ x5)
                        if b0 + 2 * (a1 + (pc ^ a1)) != x1 + x2 + x3 + x4 + x5:
                            raise RuntimeError("MDFA truth table mismatch")
    # MDFA_c0 (16/16) & MDFA_c1 (16/16) & P1S2 (16/16)
    for x1 in (0, 1):
        for x2 in (0, 1):
            for x3 in (0, 1):
                for x4 in (0, 1):
                    b0, pc, a1 = d.mdfa_c0(x1 ^ x2, x2, x4, x3 ^ x4)
                    if b0 + 2 * (a1 + (pc ^ a1)) != x1 + x2 + x3 + x4:
                        raise RuntimeError("MDFA_c0 mismatch")
                    b0, pc, a1 = d.mdfa_c1(x1 ^ x2, x2, x4, x3 ^ x4)
                    if b0 + 2 * (a1 + (pc ^ a1)) != x1 + x2 + x3 + x4 + 1:
                        raise RuntimeError("MDFA_c1 mismatch")
                    b0, pc, a1 = d.p1s2(x1 ^ x2, x2, x3, x4)
                    if b0 + 2 * (a1 + (pc ^ a1)) != x1 + x2 + x3 + x4:
                        raise RuntimeError("P1S2 mismatch")
    # PFA (8/8)
    for x1 in (0, 1):
        for x2 in (0, 1):
            for w in (0, 1):
                s, co = d.pfa(x1 ^ x2, x2, w)
                if s + 2 * co != x1 + x2 + w:
                    raise RuntimeError("PFA mismatch")


def build_and_verify_dag():
    verify_primitives_exhaustive()
    dag = GateDAGv7()
    w = [dag.const_word(val) for val in WIN_W07] + [dag.new_input_word(32) for _ in range(8)]
    sig0 = lambda x: dag.wxor(dag.wxor(dag.ror(x, 7), dag.ror(x, 18)), dag.shr(x, 3))
    sig1 = lambda x: dag.wxor(dag.wxor(dag.ror(x, 17), dag.ror(x, 19)), dag.shr(x, 10))
    Sig0 = lambda x: dag.wxor(dag.wxor(dag.ror(x, 2), dag.ror(x, 13)), dag.ror(x, 22))
    Sig1 = lambda x: dag.wxor(dag.wxor(dag.ror(x, 6), dag.ror(x, 11)), dag.ror(x, 25))
    def get_w(t):
        while len(w) <= t:
            j = len(w)
            w.append(dag.add_exact_dp([w[j - 16], sig0(w[j - 15]), w[j - 7], sig1(w[j - 2])]))
        return w[t]
    a, b, c, d, e, f, g, h = [dag.const_word(v) for v in WIN_S8]
    x_prev = dag.wxor(b, c)
    y_ef, y_fg, y_gh = dag.wxor(e, f), dag.wxor(f, g), dag.wxor(g, h)
    for t in range(8, ROUNDS - 6):
        wt = get_w(t)
        ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
        t1 = dag.add_exact_dp([Sig1(e), wt], const_val=STD_K[t], pre_pairs=[(ch_xor_h, h)])
        x_cur = dag.wxor(a, b)
        maj = [dag.band(ai, bi) if ci == 0 else (dag.bor(ai, bi) if ci == 1 else dag.xor(bi, dag.band(xci, xpi)))
               for ai, bi, ci, xci, xpi in zip(a, b, c, x_cur, x_prev)]
        x_prev = x_cur
        a_next = dag.add_exact_dp([t1, Sig0(a), maj])
        e_next = dag.add_exact_dp([d, t1])
        y_gh, y_fg, y_ef = y_fg, y_ef, dag.wxor(e_next, e)
        a, b, c, d, e, f, g, h = a_next, a, b, c, e_next, e, f, g
    t = ROUNDS - 6
    wt = get_w(t); ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
    t1 = dag.add_exact_dp([Sig1(e), wt], const_val=STD_K[t], pre_pairs=[(ch_xor_h, h)])
    x_cur = dag.wxor(a, b); maj = dag.wxor(b, dag.wand(x_cur, x_prev))
    ap_rm5 = dag.add_exact_dp([t1, maj]); e_next = dag.add_exact_dp([d, t1])
    y_gh, y_fg, y_ef = y_fg, y_ef, dag.wxor(e_next, e)
    a_rm6, a_rm7, a_rm8 = a, b, c; e, f, g, h = e_next, e, f, g
    t = ROUNDS - 5
    wt = get_w(t); ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
    t1_rm5 = dag.add_exact_dp([Sig1(e), wt], const_val=STD_K[t], pre_pairs=[(ch_xor_h, h)])
    e_next = dag.add_exact_dp([a_rm8, t1_rm5])
    y_gh, y_fg, y_ef = y_fg, y_ef, dag.wxor(e_next, e); e, f, g, h = e_next, e, f, g
    t = ROUNDS - 4
    wt = get_w(t); ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
    e_next = dag.add_exact_dp([a_rm7, Sig1(e), wt], const_val=STD_K[t], pre_pairs=[(ch_xor_h, h)])
    y_gh, y_fg, y_ef = y_fg, y_ef, dag.wxor(e_next, e); e, f, g, h = e_next, e, f, g
    t = ROUNDS - 3
    wt = get_w(t); ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
    e_next = dag.add_exact_dp([a_rm6, Sig1(e), wt], const_val=STD_K[t], pre_pairs=[(ch_xor_h, h)])
    y_gh, y_fg = y_fg, y_ef; e, f, g, h = e_next, e, f, g
    t2 = ROUNDS - 2
    ch_xor_h = dag.wxor(y_gh, dag.wand(e, y_fg))
    t1p_rm2 = dag.add_exact_dp([w[t2 - 16], sig0(w[t2 - 15]), w[t2 - 7], sig1(w[t2 - 2])], pre_pairs=[(ch_xor_h, h)])
    t1 = ROUNDS - 1
    hw_rm1 = dag.add_exact_dp([g, w[t1 - 16], sig0(w[t1 - 15]), w[t1 - 7], sig1(w[t1 - 2])])
    outs = [hw_rm1, t1p_rm2, a_rm6, a_rm7, t1_rm5, ap_rm5, e, f]
    out_lits = [b for word in outs for b in word]
    live = set()
    stack = [lit // 2 for lit in out_lits if lit // 2 > 0]
    while stack:
        u = stack.pop()
        if u in live or u == 0: continue
        live.add(u)
        node = dag.nodes[u]
        if node[0] != "in":
            for lit in (node[1], node[2]):
                v = lit // 2
                if v > 0 and v not in live: stack.append(v)
    order = sorted(live)
    last_use = {u: -1 for u in order}
    for lit in out_lits:
        if lit // 2 > 0: last_use[lit // 2] = len(order)
    for idx, u in enumerate(order):
        node = dag.nodes[u]
        if node[0] != "in":
            for lit in (node[1], node[2]):
                v = lit // 2
                if v > 0 and last_use[v] < idx: last_use[v] = idx
    active = {u for u in order if dag.nodes[u][0] == "in"}
    peak = len(active)
    for idx, u in enumerate(order):
        node = dag.nodes[u]
        if node[0] != "in":
            active.add(u)
            if len(active) > peak: peak = len(active)
            for lit in (node[1], node[2]):
                v = lit // 2
                if v in active and last_use[v] <= idx: active.remove(v)
    nx = sum(1 for u in live if dag.nodes[u][0] == "xor")
    na = sum(1 for u in live if dag.nodes[u][0] == "and")
    if nx != EXPECTED_XOR or na != EXPECTED_AND or peak != EXPECTED_PEAK_LIVE:
        raise RuntimeError("GateDAGv7 count mismatch")
    # Bit-exact check on 64 deterministic vectors via 64-lane bitsliced evaluation against Y_r & 3-block SHA256_r
    h1_chk = compress_r(STD_IV, WIN_M1, ROUNDS)
    if h1_chk != WIN_H1:
        raise RuntimeError("H1 mismatch")
    vecs = [list(struct.unpack(">8I", hashlib.sha256(f"dag-check-{ROUNDS}-{k}".encode()).digest())) for k in range(64)]
    ys = dag.eval_words_64(outs, vecs)
    for x, y in zip(vecs, ys):
        if y != eval_yr_word(x, ROUNDS):
            raise RuntimeError("DAG != word-level Y_r")
        sr = reconstruct_s_r(y, ROUNDS)
        h2_dag = tuple((WIN_H1[i] + sr[i]) & MASK32 for i in range(8))
        h2_ref = compress_r(WIN_H1, list(WIN_W07) + x, ROUNDS)
        if h2_dag != h2_ref:
            raise RuntimeError("DAG != reference SHA256_r")
    return nx, na, peak


def run_trial(seed_hex, mask_bytes, exp_bytes, dag_obs):
    prefix_bytes = struct.pack(">16I", *WIN_M1) + struct.pack(">8I", *WIN_W07)
    # Counter-salted start matching Phase 2: s_1 = salt XOR 1 (here salt = organizer 256-bit seed)
    x = list(struct.unpack(">8I", bytes.fromhex(seed_hex)))
    x[7] ^= 1
    seen = {}
    dp_8bit_hits = 0
    mask_int = int.from_bytes(mask_bytes, "big")
    exp_int = int.from_bytes(exp_bytes, "big")
    for step in range(4096):
        # Advance via exact Y_r(x) bijection (same transition as online vOW walk!)
        y = eval_yr_word(x, ROUNDS)
        if (y[0] & 0xFF) == 0:
            dp_8bit_hits += 1
        sr = reconstruct_s_r(y, ROUNDS)
        h2 = tuple((WIN_H1[i] + sr[i]) & MASK32 for i in range(8))
        h3 = compress_r(h2, PAD3_1024, ROUNDS)
        d_int = int.from_bytes(struct.pack(">8I", *h3), "big")
        key = d_int & mask_int
        target = key ^ exp_int
        if target in seen and seen[target] != tuple(x):
            xa = seen[target]
            xb = tuple(x)
            ma = (prefix_bytes + struct.pack(">8I", *xa)).hex()
            mb = (prefix_bytes + struct.pack(">8I", *xb)).hex()
            obs = dict(dag_obs)
            obs["steps"] = step + 1
            obs["yr_dp_8bit_hits"] = dp_8bit_hits
            obs["dag_vectors_verified"] = 64
            return ma, mb, obs
        if key not in seen:
            seen[key] = tuple(x)
        x = list(y)
    return None, None, dict(dag_obs)


def run_h1_diagnostics():
    """Deterministic scaled statistical diagnostics of x -> Y_r(x) supporting H1 plausibility."""
    salt0 = list(struct.unpack(">8I", hashlib.sha256(f"h1-diag-salt-{ROUNDS}".encode()).digest()))
    # 1. Counter-salted start uniformity & 1-bit avalanche (512 starts)
    ones = 0
    avalanche_sum = 0
    prev_y = None
    for i in range(1, 513):
        x = list(salt0)
        x[7] ^= i
        y = eval_yr_word(x, ROUNDS)
        ones += sum(w.bit_count() for w in y)
        if prev_y is not None:
            avalanche_sum += sum((a ^ b).bit_count() for a, b in zip(prev_y, y))
        prev_y = y
    start_bit1_freq = round(ones / (512 * 256), 5)
    start_avalanche = round(avalanche_sum / 511.0, 3)

    # 2. Scaled 5-bit DP geometric hitting times & disjoint tag47=y[116..162] balance (128 trails, theta=1/32)
    dp_lens = []
    tag47_ones = 0
    for i in range(1, 129):
        x = list(salt0)
        x[6] ^= 0x5A5A0000 | i
        steps = 0
        while steps < 512:
            y = eval_yr_word(x, ROUNDS)
            steps += 1
            if (y[0] & 0x1F) == 0:
                # Extract y[116..162] (bits 20..31 of word 3, bits 0..31 of word 4, bits 0..2 of word 5)
                t47 = ((y[3] >> 20) & 0xFFF) | (y[4] << 12) | ((y[5] & 0x7) << 44)
                tag47_ones += t47.bit_count()
                break
            x = list(y)
        dp_lens.append(steps)
    dp5_mean = round(sum(dp_lens) / len(dp_lens), 3)
    dp5_tail64 = round(sum(1 for ln in dp_lens if ln > 64) / len(dp_lens), 4)
    dp5_tag47_freq = round(tag47_ones / (128 * 47), 5)

    # 3. Scaled 12-bit birthday collision step distribution under x -> Y_r(x) (32 trails; theory sqrt(pi/2 * 2^12) = 80.21)
    bday_steps = []
    for i in range(1, 33):
        x = list(salt0)
        x[5] ^= 0xA5A50000 | i
        seen12 = set()
        for st in range(1, 1025):
            y = eval_yr_word(x, ROUNDS)
            k12 = y[0] & 0xFFF
            if k12 in seen12:
                bday_steps.append(st)
                break
            seen12.add(k12)
            x = list(y)
    bday12_mean = round(sum(bday_steps) / len(bday_steps), 3)
    return {
        "h1_start_bit1_freq": start_bit1_freq,
        "h1_start_avalanche_mean": start_avalanche,
        "h1_dp5_trails": 128,
        "h1_dp5_mean_len": dp5_mean,
        "h1_dp5_tail_gt64": dp5_tail64,
        "h1_dp5_tag47_bit1_freq": dp5_tag47_freq,
        "h1_bday12_trials": 32,
        "h1_bday12_mean_steps": bday12_mean,
    }


def main():
    req = json.loads(sys.stdin.read())
    ev = req["event"]
    if ev["kind"] == "digest-xor-mask":
        mask_b = bytes.fromhex(ev["mask_hex"])
        exp_b = bytes.fromhex(ev["expected_hex"])
    else:
        mask_b = bytes([0xFF] * 32)
        exp_b = bytes([0x00] * 32)
    nx, na, peak = build_and_verify_dag()
    dag_obs = {"yr_xor_gates": nx, "yr_and_gates": na, "yr_total_gates": nx + na, "peak_live_wires": peak}
    dag_obs.update(run_h1_diagnostics())
    out_trials = []
    for item in req["trials"]:
        ma, mb, obs = run_trial(item["seed"], mask_b, exp_b, dag_obs)
        out_trials.append({
            "trial": item["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
