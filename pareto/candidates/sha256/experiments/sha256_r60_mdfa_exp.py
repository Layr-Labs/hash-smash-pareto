#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha256-r60-prefix-v1 (OptDag Z_60(x) + L=8 B=256 speculative batching).

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Derives IV2 = Compress_60(IV, 0^64) and W[0..7] driving S8 = (0,...,0), builds the
exact 80,262-gate MDFA + Stockmeyer PFA and W[58]/W[59]-fused straight-line
Boolean circuit for the 5-round tail-peeled bijection Z_60(x), verifies Phi_60(Z_60(x)) == RawComp_60
and Phi_60^{-1}(RawComp_60) == Z_60(x) plus 8-lane bit-sliced equivalence against complete
3-block 60-round SHA-256, verifies bit-exact equivalence between B-step speculative batching
and step-by-step execution plus all hard-cap halts (C_spec, C_tier1, C_dp, C_cuts), and runs
256 organizer-seeded 96-step walks checking 10-bit output-XOR mask repeats.
"""

import json
import struct
import sys

ROUNDS = 60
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
MASK8 = 0xFF


def _ror(x, n): return ((x >> n) | (x << (32 - n))) & MASK
def _S0(x): return _ror(x, 2) ^ _ror(x, 13) ^ _ror(x, 22)
def _S1(x): return _ror(x, 6) ^ _ror(x, 11) ^ _ror(x, 25)
def _ch(e, f, g): return (e & f) ^ ((~e & MASK) & g)
def _maj(a, b, c): return (a & b) ^ (a & c) ^ (b & c)


def compress_r_raw(state, block):
    w = list(block)
    for i in range(16, 60):
        w15, w2 = w[i - 15], w[i - 2]
        s0 = _ror(w15, 7) ^ _ror(w15, 18) ^ (w15 >> 3)
        s1 = _ror(w2, 17) ^ _ror(w2, 19) ^ (w2 >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a, b, c, d, e, f, g, h = state
    for i in range(60):
        t1 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[i] + w[i]) & MASK
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    return (a, b, c, d, e, f, g, h)


def compress_r(state, block):
    raw = compress_r_raw(state, block)
    return tuple((state[i] + raw[i]) & MASK for i in range(8))


def sha256_r(msg):
    bit_len = len(msg) * 8
    pad = bytearray(msg)
    pad.append(0x80)
    while len(pad) % 64 != 56:
        pad.append(0)
    pad.extend(struct.pack(">Q", bit_len))
    st = IV0
    for off in range(0, len(pad), 64):
        st = compress_r(st, struct.unpack_from(">16I", pad, off))
    return struct.pack(">8I", *st)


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
    t1_2 = (z1 + SHA256_K[58]) & MASK
    ap3 = (t1_2 + _S0(ap2) + _maj(ap2, ap1, a0)) & MASK
    ep3 = (a1 + t1_2) & MASK
    t1_3 = (z0 + _S1(ep3) + _ch(ep3, ep2, ep1) + SHA256_K[59]) & MASK
    ap4 = (t1_3 + _S0(ap3) + _maj(ap3, ap2, ap1)) & MASK
    ep4 = (a0 + t1_3) & MASK
    return (ap4, ap3, ap2, ap1, ep4, ep3, ep2, ep1)


def phi_inv(raw):
    ap4, ap3, ap2, ap1, ep4, ep3, ep2, ep1 = raw
    t1_3 = (ap4 - _S0(ap3) - _maj(ap3, ap2, ap1)) & MASK
    a0 = (ep4 - t1_3) & MASK
    z0 = (t1_3 - _S1(ep3) - _ch(ep3, ep2, ep1) - SHA256_K[59]) & MASK
    t1_2 = (ap3 - _S0(ap2) - _maj(ap2, ap1, a0)) & MASK
    z1 = (t1_2 - SHA256_K[58]) & MASK
    a1 = (ep3 - t1_2) & MASK
    t1_1 = (ap2 - _S0(ap1) - _maj(ap1, a0, a1)) & MASK
    a2 = (ep2 - t1_1) & MASK
    t1_0 = (ap1 - _S0(a0) - _maj(a0, a1, a2)) & MASK
    a3 = (ep1 - t1_0) & MASK
    t1_m5 = (a0 - _S0(a1) - _maj(a1, a2, a3)) & MASK
    return (z0, z1, ep2, ep1, t1_m5, a1, a2, a3)


def eval_z_from_s8(w07, x8):
    w = list(w07) + list(x8)
    for i in range(16, 60):
        w15, w2 = w[i - 15], w[i - 2]
        s0 = _ror(w15, 7) ^ _ror(w15, 18) ^ (w15 >> 3)
        s1 = _ror(w2, 17) ^ _ror(w2, 19) ^ (w2 >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a = b = c = d = e = f = g = h = 0
    for i in range(8, 55):
        t1 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[i] + w[i]) & MASK
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    t1_m5 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[55] + w[55]) & MASK
    e0 = (d + t1_m5) & MASK
    e1, e2, e3 = e, f, g
    a1, a2, a3 = a, b, c
    ep1 = (a3 + e3 + _S1(e0) + _ch(e0, e1, e2) + SHA256_K[56] + w[56]) & MASK
    ep2 = (a2 + e2 + _S1(ep1) + _ch(ep1, e0, e1) + SHA256_K[57] + w[57]) & MASK
    z1 = (e1 + _S1(ep2) + _ch(ep2, ep1, e0) + w[58]) & MASK
    z0 = (e0 + w[59]) & MASK
    return (z0, z1, ep2, ep1, t1_m5, a1, a2, a3)

class OptDag:
    """Bit-column constant-folding & W[58]/W[59]-fused straight-line builder for Z_60(x)."""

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

    def bor(self, a, b): return self.band(a ^ 1, b ^ 1) ^ 1
    def wxor(self, x, y): return [self.xor(a, b) for a, b in zip(x, y)]
    def wand(self, x, y): return [self.band(a, b) for a, b in zip(x, y)]
    def ror(self, w, n): return w[n:] + w[:n]
    def shr(self, w, n): return w[n:] + [0] * n

    def plus_opt(self, *words):
        c_sum = 0
        var_words = []
        for w in words:
            if all(b <= 1 for b in w): c_sum = (c_sum + sum(b << i for i, b in enumerate(w))) & MASK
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


def build_and_verify_dag(iv2, w07):
    dag = OptDag()
    words = [dag.word(v) for v in w07] + [dag.word() for _ in range(8)]

    def sigma(w, a, b, c, shift=False):
        t = dag.shr(w, c) if shift else dag.ror(w, c)
        return dag.wxor(dag.wxor(dag.ror(w, a), dag.ror(w, b)), t)

    for idx in range(16, 58):
        words.append(dag.plus_opt(
            words[idx - 16], sigma(words[idx - 15], 7, 18, 3, True),
            words[idx - 7], sigma(words[idx - 2], 17, 19, 10, True),
        ))
    aa, bb, cc, dd, ee, ff, gg, hh = [dag.word(0) for _ in range(8)]
    prev_ab = dag.word(0)
    for idx in range(8, 55):
        ch = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
        t1 = dag.plus_opt(hh, sigma(ee, 6, 11, 25), ch, dag.word(SHA256_K[idx]), words[idx])
        cur_ab = dag.wxor(aa, bb)
        maj = dag.wxor(bb, dag.wand(cur_ab, prev_ab))
        aa, bb, cc, dd, ee, ff, gg, hh = dag.plus_opt(t1, sigma(aa, 2, 13, 22), maj), aa, bb, cc, dag.plus_opt(dd, t1), ee, ff, gg
        prev_ab = cur_ab
    ch_m5 = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
    t1_m5 = dag.plus_opt(hh, sigma(ee, 6, 11, 25), ch_m5, dag.word(SHA256_K[55]), words[55])
    e0 = dag.plus_opt(dd, t1_m5)
    e1, e2, e3 = ee, ff, gg
    a1, a2, a3 = aa, bb, cc
    ch0 = dag.wxor(e2, dag.wand(e0, dag.wxor(e1, e2)))
    ep1 = dag.plus_opt(a3, e3, sigma(e0, 6, 11, 25), ch0, dag.word(SHA256_K[56]), words[56])
    ch1 = dag.wxor(e1, dag.wand(ep1, dag.wxor(e0, e1)))
    ep2 = dag.plus_opt(a2, e2, sigma(ep1, 6, 11, 25), ch1, dag.word(SHA256_K[57]), words[57])
    ch2 = dag.wxor(e0, dag.wand(ep2, dag.wxor(ep1, e0)))
    z1 = dag.plus_opt(e1, sigma(ep2, 6, 11, 25), ch2, words[42], sigma(words[43], 7, 18, 3, True), words[51], sigma(words[56], 17, 19, 10, True))
    z0 = dag.plus_opt(e0, words[43], sigma(words[44], 7, 18, 3, True), words[52], sigma(words[57], 17, 19, 10, True))
    outs = [z0, z1, ep2, ep1, t1_m5, a1, a2, a3]
    out_lits = [lit for w in outs for lit in w]

    live = set()
    stk = [lit >> 1 for lit in out_lits]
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
    assert (gx, ga, go, len(nots)) == (63378, 13127, 3757, 8414)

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
    assert peak == 1795

    # Verify 8-lane bit-sliced DAG against Phi_60, RawComp_60, and full 3-block SHA-256
    lanes = [tuple(((0x9E3779B9 * (l + 1) + 0x85EBCA6B * (j + 1) + (j << 17)) & MASK) for j in range(8)) for l in range(8)]
    vals = {0: 0}
    for u in live:
        if dag.nodes[u][0] == "in":
            idx = dag.nodes[u][1]; wi, bi = idx >> 5, idx & 31
            plane = 0
            for l in range(8):
                if (lanes[l][wi] >> bi) & 1: plane |= (1 << l)
            vals[u] = plane
    for u in order:
        op, l1, l2 = dag.nodes[u]
        v1 = (vals[l1 >> 1] ^ MASK8) if (l1 & 1) else vals[l1 >> 1]
        v2 = (vals[l2 >> 1] ^ MASK8) if (l2 & 1) else vals[l2 >> 1]
        vals[u] = (v1 ^ v2) if op == "xor" else (v1 & v2) if op == "and" else (v1 | v2)
    out_planes = [(vals[lit >> 1] ^ MASK8) if (lit & 1) else vals[lit >> 1] for lit in out_lits]
    prefix_bytes = b"\x00" * 64 + struct.pack(">8I", *w07)
    for l in range(8):
        got = tuple(sum((((out_planes[wi * 32 + bi] >> l) & 1) << bi) for bi in range(32)) for wi in range(8))
        raw = compress_r_raw(iv2, w07 + lanes[l])
        assert got == eval_z_from_s8(w07, lanes[l])
        assert phi_fwd(got) == raw and phi_inv(raw) == got
        full_dig = sha256_r(prefix_bytes + struct.pack(">8I", *lanes[l]))
        comp2 = tuple((iv2[i] + raw[i]) & MASK for i in range(8))
        assert struct.pack(">8I", *compress_r(comp2, (0x80000000,) + (0,) * 14 + (1024,))) == full_dig
    return gx + ga + go, peak


def run_masked_trial(seed_hex, iv2, w07, prefix_bytes):
    x = struct.unpack(">8I", bytes.fromhex(seed_hex))
    seen = {}
    for step in range(96):
        msg = prefix_bytes + struct.pack(">8I", *x)
        dig = sha256_r(msg)
        tag = dig[0] | ((dig[1] & 0x03) << 8)
        if tag in seen and seen[tag] != x:
            return (prefix_bytes + struct.pack(">8I", *seen[tag])).hex(), msg.hex(), step + 1
        seen[tag] = x
        x = eval_z_from_s8(w07, x)
    return None, None, 96


def verify_control_flow_and_caps(iv2, w07):
    """Verify bit-exact speculative-vs-stepwise equivalence AND every hard-cap halt (C_spec, C_tier1, C_dp, C_cuts)."""
    L_lanes = 8

    def step_x(x_int):
        xw = tuple((x_int >> (32 * i)) & MASK for i in range(8))
        yw = eval_z_from_s8(w07, xw)
        out = 0
        for i in range(8): out |= (yw[i] << (32 * i))
        return out

    def run_sm(n_outer, n_batches_inner, batch_B, cut_stride, e_max_epochs, c_spec, c_tier1, c_dp, c_cuts, c_verify, t1_mask, dp_mask, s0, speculative=True):
        c_trails = L_lanes + c_dp + c_cuts
        planes = [0] * 256
        meta = [0] * 16
        buckets = {b: [] for b in range(512)}

        def scatter_lane(l, x_val):
            bit = 1 << l; clr = ~bit
            for b in range(256): planes[b] = (planes[b] & clr) | (((x_val >> b) & 1) << l)

        def extract_lane(l):
            yv = 0
            for b in range(256):
                if (planes[b] >> l) & 1: yv |= (1 << b)
            return yv

        def step_all_lanes():
            for l in range(L_lanes): scatter_lane(l, step_x(extract_lane(l)))

        def check_t1():
            t1_or = 0
            for b in range(t1_mask): t1_or |= planes[b]
            return t1_or, (~t1_or) & MASK8

        for l in range(L_lanes):
            scatter_lane(l, (s0 + l) & ((1 << 256) - 1))
            meta[l] = l; meta[8 + l] = 0
        next_trail_id = L_lanes
        spec_cnt = tier1_cnt = dp_cnt = cut_cnt = verify_cnt = 0

        for outer in range(n_outer):
            for _ in range(n_batches_inner):
                if speculative:
                    saved = list(planes)
                    t1_acc = 0
                    for _ in range(batch_B):
                        step_all_lanes()
                        _, t1_hit = check_t1()
                        t1_acc |= t1_hit
                    if t1_acc == 0:
                        continue
                    spec_cnt += 1
                    if spec_cnt > c_spec:
                        return "HALT_SPEC_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                    planes = saved
                for _ in range(batch_B):
                    step_all_lanes()
                    t1_or, t1_hit = check_t1()
                    if t1_hit != 0:
                        tier1_cnt += 1
                        if tier1_cnt > c_tier1:
                            return "HALT_TIER1_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                        dp_or = t1_or
                        for b in range(t1_mask, dp_mask): dp_or |= planes[b]
                        dp_hit = (~dp_or) & MASK8
                        if dp_hit != 0:
                            for l in range(L_lanes):
                                if (dp_hit >> l) & 1:
                                    dp_cnt += 1
                                    if dp_cnt > c_dp:
                                        return "HALT_DP_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    y = extract_lane(l); cur_id = meta[l]
                                    bkt = (y >> dp_mask) & 0x1FF
                                    tag = (y >> (dp_mask + 9)) & ((1 << 47) - 1)
                                    matched = next((oid for oid, otag in buckets[bkt] if otag == tag and oid != cur_id), None)
                                    if matched is not None:
                                        verify_cnt += 1
                                        if verify_cnt > c_verify:
                                            return "HALT_VERIFY_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                        return "HALT_VERIFY_CALLED", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    if len(buckets[bkt]) < 128: buckets[bkt].append((cur_id, tag))
                                    if next_trail_id >= c_trails:
                                        return "HALT_TRAIL_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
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

    # 1. Verify bit-exact equivalence between speculative B=4 batching and stepwise execution
    r_spec = run_sm(1, 3, 4, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=True)
    r_step = run_sm(1, 3, 4, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=False)
    assert r_spec[0] == r_step[0] and r_spec[2:6] == r_step[2:6]
    # 2. Verify every hard cap halts at exact limit
    assert run_sm(1, 2, 2, 2, 10, c_spec=0, c_tier1=10, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:2] == ("HALT_SPEC_CAP", 1)
    assert run_sm(1, 2, 2, 2, 10, c_spec=10, c_tier1=0, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:3] == ("HALT_TIER1_CAP", 1, 1)
    assert run_sm(1, 2, 2, 2, 10, c_spec=10, c_tier1=10, c_dp=0, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=0, s0=2)[0:4] == ("HALT_DP_CAP", 1, 1, 1)
    assert run_sm(2, 1, 1, 1, 1, c_spec=100, c_tier1=100, c_dp=100, c_cuts=0, c_verify=1, t1_mask=16, dp_mask=32, s0=3)[0:5:4] == ("HALT_CUT_CAP", 1)
    return True


def main():
    req = json.loads(sys.stdin.read())
    iv2, w07 = derive_prefix()
    gate_total, peak_regs = build_and_verify_dag(iv2, w07)
    assert verify_control_flow_and_caps(iv2, w07)
    prefix_bytes = b"\x00" * 64 + struct.pack(">8I", *w07)
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(item["seed"], iv2, w07, prefix_bytes)
        trials_out.append({
            "trial": item["trial"],
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": {"dag_gates": gate_total, "peak_regs": peak_regs, "walk_steps": steps},
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
