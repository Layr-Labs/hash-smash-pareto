#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha256-r64-prefix-v1 (4-round tail-peeled bijection Z(x)).

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Derives IV2 = Compress_64(IV, 0^64) and W[0..7] driving S8 = (0,...,0), builds
the exact 92,754-gate straight-line Boolean circuit for the 4-round tail-peeled
bijection Z(x) = (e_60 + W_63, T1_62 - K_62, e_62, e_61, a_60, a_59, a_58, a_57),
verifies the unconditional bijection Phi(Z(x)) == RawComp_64(IV2, W[0..7] || x)
and Phi^{-1}(RawComp_64) == Z(x) plus 16-lane bit-sliced equivalence against
complete 3-block hashlib.sha256(0^64 || W[0..7] || x), and runs 256 organizer-seeded
96-step walks iterating the exact claimed walk map x <- Z(x) while checking 10-bit
output-XOR mask repeats on complete 128-byte SHA-256 digests.
"""

import hashlib
import json
import struct
import sys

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
MASK16 = 0xFFFF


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


def compress64_raw(state, block):
    w = list(block)
    for i in range(16, 64):
        s0 = _ror(w[i - 15], 7) ^ _ror(w[i - 15], 18) ^ (w[i - 15] >> 3)
        s1 = _ror(w[i - 2], 17) ^ _ror(w[i - 2], 19) ^ (w[i - 2] >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a, b, c, d, e, f, g, h = state
    for i in range(64):
        t1 = (h + _S1(e) + _ch(e, f, g) + SHA256_K[i] + w[i]) & MASK
        t2 = (_S0(a) + _maj(a, b, c)) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    return (a, b, c, d, e, f, g, h)


def compress64(state, block):
    raw = compress64_raw(state, block)
    return tuple((state[i] + raw[i]) & MASK for i in range(8))


def derive_prefix():
    iv2 = compress64(IV0, [0] * 16)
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
    """Unconditional public bijection Phi: Z -> RawComp_64."""
    z0, z1, e62, e61, a60, a59, a58, a57 = z
    t1_60 = (e61 - a57) & MASK
    a61 = (t1_60 + _S0(a60) + _maj(a60, a59, a58)) & MASK
    t1_61 = (e62 - a58) & MASK
    a62 = (t1_61 + _S0(a61) + _maj(a61, a60, a59)) & MASK
    t1_62 = (z1 + SHA256_K[62]) & MASK
    a63 = (t1_62 + _S0(a62) + _maj(a62, a61, a60)) & MASK
    e63 = (a59 + t1_62) & MASK
    t1_63 = (z0 + _S1(e63) + _ch(e63, e62, e61) + SHA256_K[63]) & MASK
    a64 = (t1_63 + _S0(a63) + _maj(a63, a62, a61)) & MASK
    e64 = (a60 + t1_63) & MASK
    return (a64, a63, a62, a61, e64, e63, e62, e61)


def phi_inv(raw):
    """Exact inverse Phi^{-1}: RawComp_64 -> Z."""
    a64, a63, a62, a61, e64, e63, e62, e61 = raw
    t1_63 = (a64 - _S0(a63) - _maj(a63, a62, a61)) & MASK
    a60 = (e64 - t1_63) & MASK
    z0 = (t1_63 - _S1(e63) - _ch(e63, e62, e61) - SHA256_K[63]) & MASK
    t1_62 = (a63 - _S0(a62) - _maj(a62, a61, a60)) & MASK
    z1 = (t1_62 - SHA256_K[62]) & MASK
    a59 = (e63 - t1_62) & MASK
    t1_61 = (a62 - _S0(a61) - _maj(a61, a60, a59)) & MASK
    a58 = (e62 - t1_61) & MASK
    t1_60 = (a61 - _S0(a60) - _maj(a60, a59, a58)) & MASK
    a57 = (e61 - t1_60) & MASK
    return (z0, z1, e62, e61, a60, a59, a58, a57)


def eval_z_from_s8(w07, x8):
    w = list(w07) + list(x8)
    for i in range(16, 64):
        w15 = w[i - 15]
        w2 = w[i - 2]
        s0 = ((w15 >> 7) | (w15 << 25)) ^ ((w15 >> 18) | (w15 << 14)) ^ (w15 >> 3)
        s1 = ((w2 >> 17) | (w2 << 15)) ^ ((w2 >> 19) | (w2 << 13)) ^ (w2 >> 10)
        w.append((w[i - 16] + s0 + w[i - 7] + s1) & MASK)
    a = b = c = d = e = f = g = h = 0
    for i in range(8, 60):
        S1 = ((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))
        t1 = (h + (S1 & MASK) + (g ^ (e & (f ^ g))) + SHA256_K[i] + w[i]) & MASK
        S0 = ((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))
        t2 = ((S0 & MASK) + ((a & b) | ((a | b) & c))) & MASK
        a, b, c, d, e, f, g, h = (t1 + t2) & MASK, a, b, c, (d + t1) & MASK, e, f, g
    a60, a59, a58, a57, e60, e59, e58, e57 = a, b, c, d, e, f, g, h
    e61 = (a57 + e57 + _S1(e60) + (e58 ^ (e60 & (e59 ^ e58))) + SHA256_K[60] + w[60]) & MASK
    e62 = (a58 + e58 + _S1(e61) + (e59 ^ (e61 & (e60 ^ e59))) + SHA256_K[61] + w[61]) & MASK
    z1 = (e59 + _S1(e62) + (e60 ^ (e62 & (e61 ^ e60))) + w[62]) & MASK
    z0 = (e60 + w[63]) & MASK
    return (z0, z1, e62, e61, a60, a59, a58, a57)


class DagBuilder:
    """Deterministic builder for the 92,754-gate 4-round tail-peeled Z(x) circuit."""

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

    for idx in range(16, 64):
        words.append(dag.plus(
            words[idx - 16], sigma(words[idx - 15], 7, 18, 3, True),
            words[idx - 7], sigma(words[idx - 2], 17, 19, 10, True),
        ))
    aa, bb, cc, dd, ee, ff, gg, hh = [dag.word(0) for _ in range(8)]
    prev_ab = dag.word(0)
    for idx in range(8, 60):
        ch = dag.wxor(gg, dag.wand(ee, dag.wxor(ff, gg)))
        t1 = dag.plus(hh, sigma(ee, 6, 11, 25), ch, dag.word(SHA256_K[idx]), words[idx])
        cur_ab = dag.wxor(aa, bb)
        maj = dag.wxor(bb, dag.wand(cur_ab, prev_ab))
        t2 = dag.plus(sigma(aa, 2, 13, 22), maj)
        aa, bb, cc, dd, ee, ff, gg, hh = dag.plus(t1, t2), aa, bb, cc, dag.plus(dd, t1), ee, ff, gg
        prev_ab = cur_ab
    a60, a59, a58, a57, e60, e59, e58, e57 = aa, bb, cc, dd, ee, ff, gg, hh
    ch60 = dag.wxor(e58, dag.wand(e60, dag.wxor(e59, e58)))
    e61 = dag.plus(a57, e57, sigma(e60, 6, 11, 25), ch60, dag.word(SHA256_K[60]), words[60])
    ch61 = dag.wxor(e59, dag.wand(e61, dag.wxor(e60, e59)))
    e62 = dag.plus(a58, e58, sigma(e61, 6, 11, 25), ch61, dag.word(SHA256_K[61]), words[61])
    ch62 = dag.wxor(e60, dag.wand(e62, dag.wxor(e61, e60)))
    z1 = dag.plus(e59, sigma(e62, 6, 11, 25), ch62, words[62])
    z0 = dag.plus(e60, words[63])
    out = [z0, z1, e62, e61, a60, a59, a58, a57]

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

    assert ops["xor"] == 74033
    assert ops["and"] == 13876
    assert ops["or"] == 4845
    assert ops["not"] == 9463
    assert peak_regs == 1986

    # Bit-exact 16-lane bit-sliced equivalence check against Z(x), Phi -> RawComp_64, Phi^{-1}, and full 128-byte SHA-256!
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
    pad3 = [0x80000000] + [0] * 14 + [1024]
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
        assert got_raw == compress64_raw(iv2, list(w07) + lanes_in[l])
        assert phi_inv(got_raw) == got_z
        iv3 = [(got_raw[i] + iv2[i]) & MASK for i in range(8)]
        dig = struct.pack(">8I", *compress64(iv3, pad3))
        msg = prefix_bytes + struct.pack(">8I", *lanes_in[l])
        assert dig == hashlib.sha256(msg).digest()
    return ops["xor"] + ops["and"] + ops["or"], peak_regs


def run_masked_trial(seed_hex, w07, prefix_bytes):
    """Run a 96-step walk strictly under the claimed map x <- Z(x),
    checking 10-bit complete-digest output-XOR mask repeats on M(x) = 0^64 || W[0..7] || x."""
    x = struct.unpack(">8I", bytes.fromhex(seed_hex))
    seen_dig = {}
    for step in range(96):
        x_bytes = struct.pack(">8I", *x)
        msg = prefix_bytes + x_bytes
        dig = hashlib.sha256(msg).digest()
        proj = dig[0] | ((dig[1] & 0x03) << 8)  # matches mask_hex = ff0300...00
        prev = seen_dig.get(proj)
        if prev is not None and prev != x_bytes:
            return (prefix_bytes + prev).hex(), msg.hex(), step + 1
        seen_dig[proj] = x_bytes
        x = eval_z_from_s8(w07, x)
    return None, None, 96


def main():
    req = json.loads(sys.stdin.read())
    iv2, w07 = derive_prefix()
    gate_total, peak_regs = build_and_verify_dag(iv2, w07)
    prefix_bytes = b"\x00" * 64 + struct.pack(">8I", *w07)
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(item["seed"], w07, prefix_bytes)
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
