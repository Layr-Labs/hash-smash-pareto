#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha256-r51-prefix-v1 (OptDag Z_51(x) 5-Peel+MDFA, K=64 bitsliced, flat sorted DP array)."""
import json
import struct
import sys

ROUNDS = 51
IV0 = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
SHA256_K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
MASK = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF

def _ror(x, n): return ((x >> n) | (x << (32 - n))) & MASK
def _S0(x): return _ror(x, 2) ^ _ror(x, 13) ^ _ror(x, 22)
def _S1(x): return _ror(x, 6) ^ _ror(x, 11) ^ _ror(x, 25)
def _ch(e, f, g): return (e & f) ^ ((~e & MASK) & g)
def _maj(a, b, c): return (a & b) ^ (a & c) ^ (b & c)

def compress_r_raw(state, block):
    w = list(block)
    for i in range(16, ROUNDS):
        w15, w2 = w[i - 15], w[i - 2]
        s0 = _ror(w15, 7) ^ _ror(w15, 18) ^ (w15 >> 3)
        s1 = _ror(w2, 17) ^ _ror(w2, 19) ^ (w2 >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a, b, c, d, e, f, g, h = state
    for i in range(ROUNDS):
        t1 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[i] + w[i]) & MASK
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    return (a, b, c, d, e, f, g, h)

def compress_r(state, block):
    raw = compress_r_raw(state, block)
    return tuple((state[i] + raw[i]) & MASK for i in range(8))

def derive_prefix():
    iv2 = compress_r(IV0, [0] * 16)
    a, b, c, d, e, f, g, h = iv2
    w07 = []
    for i in range(8):
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        t1 = (-t2) & MASK
        w = (t1 - h - _S1(e) - _ch(e, f, g) - SHA256_K[i]) & MASK
        w07.append(w)
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    assert (a, b, c, d, e, f, g, h) == (0,) * 8
    return iv2, tuple(w07)

def phi_fwd(z):
    z0, z1, ep2, ep1, t1_m5, a1, a2, a3 = z
    a0 = (t1_m5 + _S0(a1) + _maj(a1, a2, a3)) & MASK
    t1_0 = (ep1 - a3) & MASK
    ap1 = (t1_0 + _S0(a0) + _maj(a0, a1, a2)) & MASK
    t1_1 = (ep2 - a2) & MASK
    ap2 = (t1_1 + _S0(ap1) + _maj(ap1, a0, a1)) & MASK
    t1_2 = (z1 + SHA256_K[ROUNDS - 2]) & MASK
    ap3 = (t1_2 + _S0(ap2) + _maj(ap2, ap1, a0)) & MASK
    ep3 = (a1 + t1_2) & MASK
    t1_3 = (z0 + _S1(ep3) + _ch(ep3, ep2, ep1) + SHA256_K[ROUNDS - 1]) & MASK
    ap4 = (t1_3 + _S0(ap3) + _maj(ap3, ap2, ap1)) & MASK
    ep4 = (a0 + t1_3) & MASK
    return (ap4, ap3, ap2, ap1, ep4, ep3, ep2, ep1)

def phi_inv(raw):
    ap4, ap3, ap2, ap1, ep4, ep3, ep2, ep1 = raw
    t1_3 = (ap4 - _S0(ap3) - _maj(ap3, ap2, ap1)) & MASK
    a0 = (ep4 - t1_3) & MASK
    z0 = (t1_3 - _S1(ep3) - _ch(ep3, ep2, ep1) - SHA256_K[ROUNDS - 1]) & MASK
    t1_2 = (ap3 - _S0(ap2) - _maj(ap2, ap1, a0)) & MASK
    z1 = (t1_2 - SHA256_K[ROUNDS - 2]) & MASK
    a1 = (ep3 - t1_2) & MASK
    t1_1 = (ap2 - _S0(ap1) - _maj(ap1, a0, a1)) & MASK
    a2 = (ep2 - t1_1) & MASK
    t1_0 = (ap1 - _S0(a0) - _maj(a0, a1, a2)) & MASK
    a3 = (ep1 - t1_0) & MASK
    t1_m5 = (a0 - _S0(a1) - _maj(a1, a2, a3)) & MASK
    return (z0, z1, ep2, ep1, t1_m5, a1, a2, a3)

def eval_z_from_s8(w07, x8):
    w = list(w07) + list(x8)
    for i in range(16, ROUNDS):
        w15, w2 = w[i - 15], w[i - 2]
        s0 = _ror(w15, 7) ^ _ror(w15, 18) ^ (w15 >> 3)
        s1 = _ror(w2, 17) ^ _ror(w2, 19) ^ (w2 >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a = b = c = d = e = f = g = h = 0
    for i in range(8, ROUNDS - 5):
        t1 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[i] + w[i]) & MASK
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    t1_m5 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[ROUNDS - 5] + w[ROUNDS - 5]) & MASK
    e0 = (d + t1_m5) & MASK
    e1, e2, e3 = e, f, g
    a1, a2, a3 = a, b, c
    ep1 = (a3 + e3 + _S1(e0) + _ch(e0, e1, e2) + SHA256_K[ROUNDS - 4] + w[ROUNDS - 4]) & MASK
    ep2 = (a2 + e2 + _S1(ep1) + _ch(ep1, e0, e1) + SHA256_K[ROUNDS - 3] + w[ROUNDS - 3]) & MASK
    z1 = (e1 + _S1(ep2) + _ch(ep2, ep1, e0) + w[ROUNDS - 2]) & MASK
    z0 = (e0 + w[ROUNDS - 1]) & MASK
    return (z0, z1, ep2, ep1, t1_m5, a1, a2, a3)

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
    def wand(self, x, y): return [self.band(a, b) for a, b in zip(x, y)]
    def ror(self, w, n): return w[n:] + w[:n]
    def shr(self, w, n): return w[n:] + [0] * n
    def plus_opt(self, *words):
        c_sum = 0; var_words = []
        for w in words:
            if all(b <= 1 for b in w): c_sum = (c_sum + sum(b << i for i, b in enumerate(w))) & MASK
            else: var_words.append(w)
        if not var_words: return self.word(c_sum)
        # Dual-polarity constant reduction: w1+...+wm + K == ~((~w1)+...+(~wm) + (m-1-K)) (0 extra XOR/AND/OR gates!)
        m_vars = len(var_words)
        c_alt = (m_vars - 1 - c_sum) & MASK
        invert_out = False
        if c_sum != 0 and c_alt.bit_count() < c_sum.bit_count():
            var_words = [[b ^ 1 for b in w] for w in var_words]
            c_sum = c_alt
            invert_out = True
        cols = [[] for _ in range(32)]; pairs = [[] for _ in range(32)]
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
                if C >= 2: C -= 2; const_c[i + 1] += 1; continue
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
        if invert_out:
            out = [b ^ 1 for b in out]
        return out

def build_and_verify_dag(iv2, w07):
    dag = OptDag()
    words = [dag.word(v) for v in w07] + [dag.word() for _ in range(8)]
    def sigma(w, a, b, c, shift=False):
        t = dag.shr(w, c) if shift else dag.ror(w, c)
        return dag.wxor(dag.wxor(dag.ror(w, a), dag.ror(w, b)), t)
    for idx in range(16, ROUNDS - 2):
        words.append(dag.plus_opt(words[idx-16], sigma(words[idx-15],7,18,3,True), words[idx-7], sigma(words[idx-2],17,19,10,True)))
    aa, bb, cc, dd, ee, ff, gg, hh = [dag.word(0) for _ in range(8)]
    prev_ab = dag.word(0)
    for idx in range(8, ROUNDS - 5):
        ch = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
        t1 = dag.plus_opt(hh, sigma(ee,6,11,25), ch, dag.word(SHA256_K[idx]), words[idx])
        cur_ab = dag.wxor(aa, bb)
        maj = dag.wxor(bb, dag.wand(cur_ab, prev_ab))
        aa, bb, cc, dd, ee, ff, gg, hh = dag.plus_opt(t1, sigma(aa,2,13,22), maj), aa, bb, cc, dag.plus_opt(dd, t1), ee, ff, gg
        prev_ab = cur_ab
    idx = ROUNDS - 5
    ch = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
    t1_m5 = dag.plus_opt(hh, sigma(ee,6,11,25), ch, dag.word(SHA256_K[idx]), words[idx])
    e0 = dag.plus_opt(dd, t1_m5)
    e1, e2, e3 = ee, ff, gg
    a1, a2, a3 = aa, bb, cc
    ch0 = dag.wxor(e2, dag.wand(e0, dag.wxor(e1, e2)))
    ep1 = dag.plus_opt(a3, e3, sigma(e0,6,11,25), ch0, dag.word(SHA256_K[ROUNDS-4]), words[ROUNDS-4])
    ch1 = dag.wxor(e1, dag.wand(ep1, dag.wxor(e0, e1)))
    ep2 = dag.plus_opt(a2, e2, sigma(ep1,6,11,25), ch1, dag.word(SHA256_K[ROUNDS-3]), words[ROUNDS-3])
    ch2 = dag.wxor(e0, dag.wand(ep2, dag.wxor(ep1, e0)))
    z1 = dag.plus_opt(e1, sigma(ep2,6,11,25), ch2, words[ROUNDS-18], sigma(words[ROUNDS-17],7,18,3,True), words[ROUNDS-9], sigma(words[ROUNDS-4],17,19,10,True))
    z0 = dag.plus_opt(e0, words[ROUNDS-17], sigma(words[ROUNDS-16],7,18,3,True), words[ROUNDS-8], sigma(words[ROUNDS-3],17,19,10,True))
    outs = [z0, z1, ep2, ep1, t1_m5, a1, a2, a3]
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
    assert (gx, ga, go, len(nots)) == (50690, 10544, 3041, 6840)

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
    assert peak == 1507

    # Verify full 64-lane bit-sliced equivalence + Phi bijection against literal compress_r_raw!
    lanes = [tuple(((0x9E3779B9 * (l + 1) + 0x85EBCA6B * (j + 1) + (j << 17)) & MASK) for j in range(8)) for l in range(64)]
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
    for l in range(64):
        got = tuple(sum((((out_planes[wi * 32 + bi] >> l) & 1) << bi) for bi in range(32)) for wi in range(8))
        raw = compress_r_raw(iv2, w07 + lanes[l])
        assert got == eval_z_from_s8(w07, lanes[l])
        assert phi_fwd(got) == raw and phi_inv(raw) == got

    # Verify straight-line width-32 Z_R retrace op counts & bit-exact equivalence!
    W = list(w07) + list(lanes[0]); r_add = r_xor = r_and = 0
    for idx in range(16, ROUNDS):
        s0 = _ror(W[idx-15], 7) ^ _ror(W[idx-15], 18) ^ (W[idx-15] >> 3); r_xor += 2
        s1 = _ror(W[idx-2], 17) ^ _ror(W[idx-2], 19) ^ (W[idx-2] >> 10); r_xor += 2
        W.append((W[idx-16] + s0 + W[idx-7] + s1) & MASK); r_add += 3
    a = b = c = d = e = f = g = h = prev_ab = 0
    for idx in range(8, ROUNDS - 5):
        S1 = _ror(e, 6) ^ _ror(e, 11) ^ _ror(e, 25); r_xor += 2
        ch = g ^ (e & (f ^ g)); r_xor += 2; r_and += 1
        t1 = (h + S1 + ch + SHA256_K[idx] + W[idx]) & MASK; r_add += 4
        S0 = _ror(a, 2) ^ _ror(a, 13) ^ _ror(a, 22); r_xor += 2
        cur_ab = a ^ b; maj = b ^ (cur_ab & prev_ab); r_xor += 2; r_and += 1
        t2 = (S0 + maj) & MASK; r_add += 1
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g; r_add += 2
        prev_ab = cur_ab
    S1 = _ror(e, 6) ^ _ror(e, 11) ^ _ror(e, 25); ch = g ^ (e & (f ^ g)); r_xor += 4; r_and += 1
    t1_m5 = (h + S1 + ch + SHA256_K[ROUNDS-5] + W[ROUNDS-5]) & MASK; e0 = (d + t1_m5) & MASK; r_add += 5
    e1, e2, e3, a1, a2, a3 = e, f, g, a, b, c
    S1 = _ror(e0, 6) ^ _ror(e0, 11) ^ _ror(e0, 25); ch0 = e2 ^ (e0 & (e1 ^ e2)); r_xor += 4; r_and += 1
    ep1 = (a3 + e3 + S1 + ch0 + SHA256_K[ROUNDS-4] + W[ROUNDS-4]) & MASK; r_add += 5
    S1 = _ror(ep1, 6) ^ _ror(ep1, 11) ^ _ror(ep1, 25); ch1 = e1 ^ (ep1 & (e0 ^ e1)); r_xor += 4; r_and += 1
    ep2 = (a2 + e2 + S1 + ch1 + SHA256_K[ROUNDS-3] + W[ROUNDS-3]) & MASK; r_add += 5
    S1 = _ror(ep2, 6) ^ _ror(ep2, 11) ^ _ror(ep2, 25); ch2 = e0 ^ (ep2 & (ep1 ^ e0)); r_xor += 4; r_and += 1
    z1 = (e1 + S1 + ch2 + W[ROUNDS-2]) & MASK; r_add += 3
    z0 = (e0 + W[ROUNDS-1]) & MASK; r_add += 1
    assert (z0, z1, ep2, ep1, t1_m5, a1, a2, a3) == eval_z_from_s8(w07, lanes[0])
    assert (r_add, r_xor, r_and) == (10 * ROUNDS - 120, 12 * ROUNDS - 152, 2 * ROUNDS - 22)
    return gx + ga + go, peak

def heapsort_u64(arr):
    n = len(arr); loads = stores = 0
    def sift(start, end):
        nonlocal loads, stores
        root = start
        while 2 * root + 1 <= end:
            child = 2 * root + 1; swap = root; loads += 2
            if arr[swap] < arr[child]: swap = child
            if child + 1 <= end:
                loads += 2
                if arr[swap] < arr[child + 1]: swap = child + 1
            if swap == root: return
            loads += 2; stores += 2
            arr[root], arr[swap] = arr[swap], arr[root]; root = swap
    for start in range((n - 2) // 2, -1, -1): sift(start, n - 1)
    for end in range(n - 1, 0, -1):
        loads += 2; stores += 2; arr[end], arr[0] = arr[0], arr[end]; sift(0, end - 1)
    return loads, stores

PAD3 = (0x80000000,) + (0,) * 14 + (1024,)

def sha256_r_128b_digest(iv2, w07, x):
    cv2 = compress_r(iv2, w07 + x)
    cv3 = compress_r(cv2, PAD3)
    return struct.pack(">8I", *cv3)

def run_masked_trial(iv2, w07, seed_hex):
    x = struct.unpack(">8I", bytes.fromhex(seed_hex))
    seen = {}
    p0 = b"\x00" * 64 + struct.pack(">8I", *w07)
    for step in range(96):
        dig = sha256_r_128b_digest(iv2, w07, x)
        tag = dig[0] | ((dig[1] & 0x03) << 8)
        if tag in seen and seen[tag] != x:
            return (p0 + struct.pack(">8I", *seen[tag])).hex(), (p0 + struct.pack(">8I", *x)).hex(), step + 1
        seen[tag] = x
        x = eval_z_from_s8(w07, x)
    return None, None, 96

def run_scaling_control(iv2, w07):
    """Scaled empirical H1 diagnostics: multi-width repeat scaling, counter-salted start avalanche, scaled 5-bit DP hitting times, and disjoint tag47 balance."""
    out = {}
    for bits, max_steps, n_trials in ((10, 96, 64), (12, 256, 32)):
        mask = (1 << bits) - 1
        tot_steps = 0; hits = 0
        for tid in range(n_trials):
            x = tuple(((tid * 0x9E3779B9 + j * 0x85EBCA6B + bits) & MASK) for j in range(8))
            seen = {}
            for s in range(1, max_steps + 1):
                dig = sha256_r_128b_digest(iv2, w07, x)
                val = dig[0] | (dig[1] << 8)
                tag = val & mask
                if tag in seen and seen[tag] != x:
                    tot_steps += s; hits += 1; break
                seen[tag] = x
                x = eval_z_from_s8(w07, x)
        out[f"w{bits}_hits"] = hits
        out[f"w{bits}_mean_steps"] = round(tot_steps / max(hits, 1), 2)
    s0 = (0x243F6A88, 0x85A308D3, 0x13198A2E, 0x03707344, 0xA4093822, 0x299F31D0, 0x082EFA98, 0xEC4E6C89)
    av_sum = 0
    for l in range(0, 128, 2):
        y0 = eval_z_from_s8(w07, ((s0[0] ^ l),) + s0[1:])
        y1 = eval_z_from_s8(w07, ((s0[0] ^ (l ^ 1)),) + s0[1:])
        av_sum += sum((a ^ b).bit_count() for a, b in zip(y0, y1))
    out["start_avalanche_mean"] = round(av_sum / 64.0, 2)
    dp_lens = []; tag_wt = 0
    for tid in range(48):
        x = ((s0[0] ^ (0x1000 + tid)),) + s0[1:]
        for s in range(1, 257):
            y = eval_z_from_s8(w07, x)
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
    iv2, w07 = derive_prefix()
    gate_total, peak_regs = build_and_verify_dag(iv2, w07)
    arr = [((i * 0x9E3779B97F4A7C15) ^ (i << 17)) & MASK64 for i in range(65536)]
    l_cnt, s_cnt = heapsort_u64(arr)
    assert arr == sorted(arr) and l_cnt <= 90 * 65536 and s_cnt <= 40 * 65536
    scale_obs = run_scaling_control(iv2, w07)
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(iv2, w07, item["seed"])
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
