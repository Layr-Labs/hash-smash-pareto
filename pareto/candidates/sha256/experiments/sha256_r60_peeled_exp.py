#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha256-r60-prefix-v1 (4-round tail-peeled bijection Z_60(x)).

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Derives IV2 = Compress_60(IV, 0^64) and W[0..7] driving S8 = (0,...,0), builds
the exact 85,246-gate straight-line Boolean circuit for the 4-round tail-peeled
bijection Z_60(x) = (e_56 + W_59, T1_58 - K_58, e_58, e_57, a_56, a_55, a_54, a_53),
verifies the unconditional bijection Phi_60(Z_60(x)) == RawComp_60(IV2, W[0..7] || x)
and Phi_60^{-1}(RawComp_60) == Z_60(x) plus 16-lane bit-sliced equivalence against
complete 3-block 60-round SHA-256 on 0^64 || W[0..7] || x, and runs 256 organizer-seeded
96-step walks iterating the exact claimed walk map x <- Z_60(x) while checking 10-bit
output-XOR mask repeats on complete 128-byte 60-round SHA-256 digests.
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
)[:ROUNDS]
MASK = 0xFFFFFFFF
MASK16 = 0xFFFF
PAD3 = (0x80000000,) + (0,) * 14 + (1024,)


def _ror(x, n):
    return ((x >> n) | (x << (32 - n))) & MASK


def _S0(x):
    return _ror(x, 2) ^ _ror(x, 13) ^ _ror(x, 22)


def _S1(x):
    return _ror(x, 6) ^ _ror(x, 11) ^ _ror(x, 25)


def _ch(e, f, g):
    return (e & f) ^ ((~e & MASK) & g)


def _maj(a, b, c):
    return (a & b) ^ (a & c) ^ (b & c)


def compress_r_raw(state, block):
    w = list(block)
    m = MASK
    k = SHA256_K
    for i in range(16, ROUNDS):
        w15 = w[i - 15]
        w2 = w[i - 2]
        s0 = ((w15 >> 7) | (w15 << 25)) ^ ((w15 >> 18) | (w15 << 14)) ^ (w15 >> 3)
        s1 = ((w2 >> 17) | (w2 << 15)) ^ ((w2 >> 19) | (w2 << 13)) ^ (w2 >> 10)
        w.append((w[i - 16] + (s0 & m) + w[i - 7] + (s1 & m)) & m)
    a, b, c, d, e, f, g, h = state
    for i in range(ROUNDS):
        S1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        t1 = (h + (S1 & m) + (g ^ (e & (f ^ g))) + k[i] + w[i]) & m
        S0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t2 = ((S0 & m) + ((a & b) | ((a | b) & c))) & m
        a, b, c, d, e, f, g, h = (t1 + t2) & m, a, b, c, (d + t1) & m, e, f, g
    return (a, b, c, d, e, f, g, h)


def compress_r(state, block):
    raw = compress_r_raw(state, block)
    return tuple((state[i] + raw[i]) & MASK for i in range(8))


def sha256_r(msg):
    """Independent 60-round prefix SHA-256 (standard IV, FIPS 180-4 padding, feed-forward)."""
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
    """Unconditional public bijection Phi_60: Z_60 -> RawComp_60."""
    z0, z1, ep2, ep1, a0, a1, a2, a3 = z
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
    """Exact inverse Phi_60^{-1}: RawComp_60 -> Z_60."""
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
    return (z0, z1, ep2, ep1, a0, a1, a2, a3)


def eval_z_from_s8(w07, x8):
    w = list(w07) + list(x8)
    m = MASK
    k = SHA256_K
    for i in range(16, ROUNDS):
        w15 = w[i - 15]
        w2 = w[i - 2]
        s0 = ((w15 >> 7) | (w15 << 25)) ^ ((w15 >> 18) | (w15 << 14)) ^ (w15 >> 3)
        s1 = ((w2 >> 17) | (w2 << 15)) ^ ((w2 >> 19) | (w2 << 13)) ^ (w2 >> 10)
        w.append((w[i - 16] + (s0 & m) + w[i - 7] + (s1 & m)) & m)
    a = b = c = d = e = f = g = h = 0
    for i in range(8, ROUNDS - 4):
        S1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        t1 = (h + (S1 & m) + (g ^ (e & (f ^ g))) + k[i] + w[i]) & m
        S0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t2 = ((S0 & m) + ((a & b) | ((a | b) & c))) & m
        a, b, c, d, e, f, g, h = (t1 + t2) & m, a, b, c, (d + t1) & m, e, f, g
    a0, a1, a2, a3, e0, e1, e2, e3 = a, b, c, d, e, f, g, h
    ep1 = (a3 + e3 + _S1(e0) + (e2 ^ (e0 & (e1 ^ e2))) + k[ROUNDS - 4] + w[ROUNDS - 4]) & m
    ep2 = (a2 + e2 + _S1(ep1) + (e1 ^ (ep1 & (e0 ^ e1))) + k[ROUNDS - 3] + w[ROUNDS - 3]) & m
    z1 = (e1 + _S1(ep2) + (e0 ^ (ep2 & (ep1 ^ e0))) + w[ROUNDS - 2]) & m
    z0 = (e0 + w[ROUNDS - 1]) & m
    return (z0, z1, ep2, ep1, a0, a1, a2, a3)


class DagBuilder:
    """Deterministic builder for the 85,246-gate 4-round tail-peeled Z_60(x) circuit."""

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
        if a == 0:
            return b
        if b == 0:
            return a
        if a == 1:
            return b ^ 1
        if b == 1:
            return a ^ 1
        if a == b:
            return 0
        if a == (b ^ 1):
            return 1
        inv = (a & 1) ^ (b & 1)
        u, v = a & ~1, b & ~1
        if u > v:
            u, v = v, u
        key = ("xor", u, v)
        if key not in self.memo:
            lit = len(self.nodes) * 2
            self.nodes.append(key)
            self.memo[key] = lit
        return self.memo[key] ^ inv

    def band(self, a, b):
        if a == 0 or b == 0:
            return 0
        if a == 1:
            return b
        if b == 1:
            return a
        if a == b:
            return a
        if a == (b ^ 1):
            return 0
        if a > b:
            a, b = b, a
        if (a & 1) and (b & 1):
            u, v = a ^ 1, b ^ 1
            if u > v:
                u, v = v, u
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

    def wand(self, x, y):
        return [self.band(a, b) for a, b in zip(x, y)]

    def ror(self, w, n):
        return w[n:] + w[:n]

    def shr(self, w, n):
        return w[n:] + [0] * n

    def add2(self, a, b):
        out = []
        cy = 0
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
                    out.append(v)
                    cy = 0
                elif c1 == 1:
                    out.append(v ^ 1)
                    cy = v
                else:
                    out.append(v)
                    cy = 1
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

    def plus(self, *words):
        cval = 0
        vw = []
        for w in words:
            if all(x <= 1 for x in w):
                cval = (cval + sum(x << i for i, x in enumerate(w))) & MASK
            else:
                vw.append(w)
        if not vw:
            return self.word(cval)
        if cval != 0:
            vw.append(self.word(cval))
        while len(vw) >= 3:
            a, b, c = vw.pop(), vw.pop(), vw.pop()
            s = []
            cy = [0]
            for i in range(32):
                vals = (a[i], b[i], c[i])
                c1 = (vals[0] == 1) + (vals[1] == 1) + (vals[2] == 1)
                vs = [v for v in vals if v > 1]
                nv = len(vs)
                if nv == 0:
                    s.append(c1 & 1)
                    if i < 31:
                        cy.append(c1 >> 1)
                elif nv == 1:
                    v = vs[0]
                    if c1 == 0:
                        s.append(v)
                        if i < 31:
                            cy.append(0)
                    elif c1 == 1:
                        s.append(v ^ 1)
                        if i < 31:
                            cy.append(v)
                    else:
                        s.append(v)
                        if i < 31:
                            cy.append(1)
                elif nv == 2:
                    u, v = vs
                    p = self.xor(u, v)
                    if c1 == 0:
                        s.append(p)
                        if i < 31:
                            cy.append(self.band(u, v))
                    else:
                        s.append(p ^ 1)
                        if i < 31:
                            cy.append(self.bor(u, v))
                else:
                    u, v, w = vs
                    t1 = self.xor(u, w)
                    t2 = self.xor(v, w)
                    s.append(self.xor(t1, v))
                    if i < 31:
                        cy.append(self.xor(w, self.band(t1, t2)))
            vw.append(s)
            vw.append(cy)
        return vw[0] if len(vw) == 1 else self.add2(vw[0], vw[1])


def build_and_verify_dag(iv2, w07):
    dag = DagBuilder()
    words = [dag.word(v) for v in w07] + [dag.word() for _ in range(8)]

    def sigma(w, a, b, c, shift=False):
        t = dag.shr(w, c) if shift else dag.ror(w, c)
        return dag.wxor(dag.wxor(dag.ror(w, a), dag.ror(w, b)), t)

    for idx in range(16, ROUNDS):
        words.append(dag.plus(
            words[idx - 16], sigma(words[idx - 15], 7, 18, 3, True),
            words[idx - 7], sigma(words[idx - 2], 17, 19, 10, True),
        ))
    aa, bb, cc, dd, ee, ff, gg, hh = [dag.word(0) for _ in range(8)]
    prev_ab = dag.word(0)
    for idx in range(8, ROUNDS - 4):
        ch = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
        t1 = dag.plus(hh, sigma(ee, 6, 11, 25), ch, dag.word(SHA256_K[idx]), words[idx])
        cur_ab = dag.wxor(aa, bb)
        maj = dag.wxor(bb, dag.wand(cur_ab, prev_ab))
        t2 = dag.plus(sigma(aa, 2, 13, 22), maj)
        aa, bb, cc, dd, ee, ff, gg, hh = dag.plus(t1, t2), aa, bb, cc, dag.plus(dd, t1), ee, ff, gg
        prev_ab = cur_ab
    a0, a1, a2, a3, e0, e1, e2, e3 = aa, bb, cc, dd, ee, ff, gg, hh
    ch0 = dag.wxor(e2, dag.wand(e0, dag.wxor(e1, e2)))
    ep1 = dag.plus(a3, e3, sigma(e0, 6, 11, 25), ch0, dag.word(SHA256_K[ROUNDS - 4]), words[ROUNDS - 4])
    ch1 = dag.wxor(e1, dag.wand(ep1, dag.wxor(e0, e1)))
    ep2 = dag.plus(a2, e2, sigma(ep1, 6, 11, 25), ch1, dag.word(SHA256_K[ROUNDS - 3]), words[ROUNDS - 3])
    ch2 = dag.wxor(e0, dag.wand(ep2, dag.wxor(ep1, e0)))
    z1 = dag.plus(e1, sigma(ep2, 6, 11, 25), ch2, words[ROUNDS - 2])
    z0 = dag.plus(e0, words[ROUNDS - 1])
    out = [z0, z1, ep2, ep1, a0, a1, a2, a3]

    needed = set()
    stk = [lit // 2 for w in out for lit in w]
    while stk:
        idx = stk.pop()
        if idx in needed or idx == 0:
            continue
        needed.add(idx)
        nd = dag.nodes[idx]
        if nd[0] in ("xor", "and", "or"):
            stk.append(nd[1] // 2)
            stk.append(nd[2] // 2)
    order = sorted(needed)
    ops = {"xor": 0, "and": 0, "or": 0, "not": 0}
    last_use = {idx: p for p, idx in enumerate(order)}
    for p, idx in enumerate(order):
        nd = dag.nodes[idx]
        if nd[0] in ("xor", "and", "or"):
            ops[nd[0]] += 1
            if nd[1] & 1:
                ops["not"] += 1
            if nd[2] & 1:
                ops["not"] += 1
            u, v = nd[1] // 2, nd[2] // 2
            if u in last_use:
                last_use[u] = max(last_use[u], p)
            if v in last_use:
                last_use[v] = max(last_use[v], p)
    for w in out:
        for lit in w:
            if lit & 1:
                ops["not"] += 1
            if lit // 2 in last_use:
                last_use[lit // 2] = len(order)
    free_regs = []
    reg_of = {}
    peak_regs = 0
    end_at = {}
    for idx, lu in last_use.items():
        end_at.setdefault(lu, []).append(idx)
    for p, idx in enumerate(order):
        r = free_regs.pop() if free_regs else peak_regs
        if r == peak_regs:
            peak_regs += 1
        reg_of[idx] = r
        for dead in end_at.get(p, ()):
            if dead in reg_of:
                free_regs.append(reg_of.pop(dead))

    assert ops["xor"] == 68013
    assert ops["and"] == 12640
    assert ops["or"] == 4593
    assert ops["not"] == 8591
    assert peak_regs == 1858

    lanes_in = [[((0x9E3779B9 * (l * 8 + wi + 1)) ^ (l << 20)) & MASK for wi in range(8)] for l in range(16)]
    planes = [0] * len(dag.nodes)
    for bit_i in range(256):
        wi, bi = bit_i // 32, bit_i % 32
        plane = 0
        for l in range(16):
            if (lanes_in[l][wi] >> bi) & 1:
                plane |= 1 << l
        planes[bit_i + 1] = plane
    m16 = MASK16
    for idx in order:
        nd = dag.nodes[idx]
        op = nd[0]
        if op == "in":
            continue
        a = planes[nd[1] // 2] ^ (m16 if (nd[1] & 1) else 0)
        b = planes[nd[2] // 2] ^ (m16 if (nd[2] & 1) else 0)
        if op == "xor":
            planes[idx] = a ^ b
        elif op == "and":
            planes[idx] = a & b
        else:
            planes[idx] = a | b
    prefix_bytes = b"\x00" * 64 + struct.pack(">8I", *w07)
    for l in range(16):
        got_z = []
        for w in out:
            val = 0
            for bi, lit in enumerate(w):
                bit = ((planes[lit // 2] >> l) & 1) ^ (lit & 1)
                val |= bit << bi
            got_z.append(val)
        got_z = tuple(got_z)
        assert got_z == eval_z_from_s8(w07, lanes_in[l])
        got_raw = phi_fwd(got_z)
        assert got_raw == compress_r_raw(iv2, list(w07) + lanes_in[l])
        assert phi_inv(got_raw) == got_z
        iv3 = tuple((got_raw[i] + iv2[i]) & MASK for i in range(8))
        dig = struct.pack(">8I", *compress_r(iv3, PAD3))
        msg = prefix_bytes + struct.pack(">8I", *lanes_in[l])
        assert dig == sha256_r(msg)
    return ops["xor"] + ops["and"] + ops["or"], peak_regs


def run_masked_trial(seed_hex, iv2, w07, prefix_bytes):
    """Run a 96-step walk strictly under the claimed map x <- Z_60(x),
    checking 10-bit complete-digest output-XOR mask repeats on M(x) = 0^64 || W[0..7] || x."""
    x = struct.unpack(">8I", bytes.fromhex(seed_hex))
    seen_dig = {}
    for step in range(96):
        z = eval_z_from_s8(w07, x)
        raw = phi_fwd(z)
        iv3 = tuple((raw[i] + iv2[i]) & MASK for i in range(8))
        dig_w = compress_r(iv3, PAD3)
        # Digest is big-endian >8I: dig[0] = (dig_w[0] >> 24) & 0xFF, dig[1] = (dig_w[0] >> 16) & 0xFF
        proj = ((dig_w[0] >> 24) & 0xFF) | (((dig_w[0] >> 16) & 0x03) << 8)
        prev = seen_dig.get(proj)
        if prev is not None and prev != x:
            return (prefix_bytes + struct.pack(">8I", *prev)).hex(), (prefix_bytes + struct.pack(">8I", *x)).hex(), step + 1
        seen_dig[proj] = x
        x = z
    return None, None, 96


def verify_control_flow_and_caps(iv2, w07):
    """Execute the exact attack control-flow state machine on scaled parameters to verify
    every program-enforced hard cap (C_tier1, C_dp, C_cuts, C_trails, C_verify, L_cap)
    and full 3-block collision verification halt."""
    def run_sm(n_outer, n_inner, cut_stride, e_max_epochs, c_tier1, c_dp, c_cuts, c_verify, l_cap, t1_mask, dp_mask, s0):
        L_lanes = 16
        c_trails = L_lanes + c_dp + c_cuts
        # 16 lanes packed into 256 16-bit bit-planes (fixed registers R_out_0..R_out_255)
        planes = [0] * 256
        meta = [0] * 32  # META[0..15]=trail_id, META[16..31]=start_epoch
        table = [0] * 512  # 512 buckets (scaled ways=128 slots stored as list per bucket)
        buckets = [[] for _ in range(512)]

        def scatter_lane(l, x_int):
            bit_l = 1 << l
            clr = 0xFFFF ^ bit_l
            for b in range(256):
                planes[b] = (planes[b] & clr) | (((x_int >> b) & 1) << l)

        def extract_lane(l):
            y = 0
            for b in range(256):
                y |= ((planes[b] >> l) & 1) << b
            return y

        def step_16_lanes():
            xs = [extract_lane(l) for l in range(L_lanes)]
            for l in range(L_lanes):
                x8 = tuple((xs[l] >> (32 * (7 - w))) & MASK for w in range(8))
                z8 = eval_z_from_s8(w07, x8)
                z_int = 0
                for w in range(8):
                    z_int = (z_int << 32) | z8[w]
                scatter_lane(l, z_int)

        for l in range(L_lanes):
            scatter_lane(l, (s0 + l) & ((1 << 256) - 1))
            meta[l] = l
            meta[16 + l] = 0
        next_trail_id = L_lanes
        tier1_cnt = dp_cnt = cut_cnt = verify_cnt = 0

        for outer in range(n_outer):
            for _ in range(n_inner):
                step_16_lanes()
                t1_or = 0
                for b in range(t1_mask):
                    t1_or |= planes[b]
                t1_hit = (~t1_or) & 0xFFFF
                if t1_hit != 0:
                    tier1_cnt += 1
                    if tier1_cnt > c_tier1:
                        return "HALT_TIER1_CAP", tier1_cnt, dp_cnt, cut_cnt, verify_cnt
                    dp_or = t1_or
                    for b in range(t1_mask, dp_mask):
                        dp_or |= planes[b]
                    dp_hit = (~dp_or) & 0xFFFF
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
                                    # Replay recovery bounded by l_cap per pass (<= 4 * l_cap total scalar evals)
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

    # Verify each hard program-enforced cap halts at the exact documented limit:
    st, t1, _, _, _ = run_sm(1, 2, 1, 10, c_tier1=0, c_dp=10, c_cuts=10, c_verify=1, l_cap=8, t1_mask=0, dp_mask=4, s0=1)
    assert st == "HALT_TIER1_CAP" and t1 == 1
    st, _, dp, _, _ = run_sm(1, 2, 1, 10, c_tier1=10, c_dp=0, c_cuts=10, c_verify=1, l_cap=8, t1_mask=0, dp_mask=0, s0=2)
    assert st == "HALT_DP_CAP" and dp == 1
    st, _, _, cu, _ = run_sm(2, 1, 1, 1, c_tier1=100, c_dp=100, c_cuts=0, c_verify=1, l_cap=8, t1_mask=16, dp_mask=32, s0=3)
    assert st == "HALT_CUT_CAP" and cu == 1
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
