#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha3-256-r7-prefix-v1.

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Constructs the exact 32,689-gate straight-line Boolean circuit for the 135-byte
single-block zero-advice Round-0-bypass message map M(x) under prefix 7-round
SHA3-256 (rounds 0..6), verifies exact gate/register counts and 32-lane bit-sliced
equivalence against independent 7-round Keccak-f[1600] SHA3-256, and executes
256 organizer-seeded 96-step walks checking 10-bit output-XOR mask repeats
(mask_hex = ff0300...00, expected_hex = 00...00).
"""

import json
import struct
import sys

RHO_OFFSETS = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)
ROUND_CONSTANTS_7 = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081,
)
SRC_MAP = {1: 0, 11: 0, 2: 1, 12: 1, 3: 2, 13: 2, 4: 3, 14: 3}
MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF
PI_SRC = tuple(
    (y + 5 * ((2 * x + 3 * y) % 5), x + 5 * y, RHO_OFFSETS[x + 5 * y])
    for y in range(5)
    for x in range(5)
)


def sha3_256_r7_single_block(msg135):
    """Independent reference for prefix 7-round FIPS 202 SHA3-256 on 135-byte messages."""
    st = list(struct.unpack("<17Q", msg135 + b"\x86")) + [0] * 8
    m64 = MASK64
    for rc in ROUND_CONSTANTS_7:
        c0 = st[0] ^ st[5] ^ st[10] ^ st[15] ^ st[20]
        c1 = st[1] ^ st[6] ^ st[11] ^ st[16] ^ st[21]
        c2 = st[2] ^ st[7] ^ st[12] ^ st[17] ^ st[22]
        c3 = st[3] ^ st[8] ^ st[13] ^ st[18] ^ st[23]
        c4 = st[4] ^ st[9] ^ st[14] ^ st[19] ^ st[24]
        d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & m64)
        d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & m64)
        d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & m64)
        d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & m64)
        d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & m64)
        t = [
            st[0] ^ d0, st[1] ^ d1, st[2] ^ d2, st[3] ^ d3, st[4] ^ d4,
            st[5] ^ d0, st[6] ^ d1, st[7] ^ d2, st[8] ^ d3, st[9] ^ d4,
            st[10] ^ d0, st[11] ^ d1, st[12] ^ d2, st[13] ^ d3, st[14] ^ d4,
            st[15] ^ d0, st[16] ^ d1, st[17] ^ d2, st[18] ^ d3, st[19] ^ d4,
            st[20] ^ d0, st[21] ^ d1, st[22] ^ d2, st[23] ^ d3, st[24] ^ d4,
        ]
        b = [0] * 25
        for dst, src, rot in PI_SRC:
            v = t[src]
            b[dst] = (((v << rot) | (v >> (64 - rot))) & m64) if rot else v
        for y5 in (0, 5, 10, 15, 20):
            b0, b1, b2, b3, b4 = b[y5], b[y5 + 1], b[y5 + 2], b[y5 + 3], b[y5 + 4]
            st[y5] = b0 ^ ((~b1 & m64) & b2)
            st[y5 + 1] = b1 ^ ((~b2 & m64) & b3)
            st[y5 + 2] = b2 ^ ((~b3 & m64) & b4)
            st[y5 + 3] = b3 ^ ((~b4 & m64) & b0)
            st[y5 + 4] = b4 ^ ((~b0 & m64) & b1)
        st[0] ^= rc
    return struct.pack("<4Q", st[0], st[1], st[2], st[3])


class DagBuilder:
    """Deterministic builder for the 32,689-gate 135-byte single-block 7-round SHA3-256 circuit."""

    def __init__(self):
        self.nodes = [("const",)]
        self.n_in = 0
        self.memo = {}

    def word(self, constant=None):
        if constant is not None:
            return [(constant >> i) & 1 for i in range(64)]
        res = []
        for _ in range(64):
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

    def wxor(self, x, y):
        return [self.xor(a, b) for a, b in zip(x, y)]

    def wand(self, x, y):
        return [self.band(a, b) for a, b in zip(x, y)]

    def rol(self, w, n):
        n %= 64
        return w[-n:] + w[:-n] if n else w


def encode_msg135(x4):
    """Map 4 little-endian 64-bit words x = (x0, x1, x2, x3) to 135-byte SHA3-256 input M(x)."""
    lanes = [0] * 17
    lanes[6] = 0x86 << 56  # cancels padding byte 0x86 at lane 16 in column 1 -> C[1] == 0
    for idx, k in SRC_MAP.items():
        lanes[idx] = x4[k]
    return struct.pack("<17Q", *lanes)[:135]


def build_and_verify_dag():
    dag = DagBuilder()
    vs = [dag.word() for _ in range(4)]
    cv = [0] * 25
    cv[6] = 0x86 << 56
    cv[16] = 0x86 << 56
    lanes = [vs[SRC_MAP[i]] if i in SRC_MAP else dag.word(cv[i]) for i in range(25)]
    for rc in ROUND_CONSTANTS_7:
        parity = []
        for x in range(5):
            col = [lanes[x + 5 * y] for y in range(5)]
            parity.append(dag.wxor(dag.wxor(dag.wxor(col[0], col[1]), dag.wxor(col[2], col[3])), col[4]))
        theta = [dag.wxor(parity[(x - 1) % 5], dag.rol(parity[(x + 1) % 5], 1)) for x in range(5)]
        moved = [None] * 25
        for y in range(5):
            for x in range(5):
                idx = x + 5 * y
                moved[y + 5 * ((2 * x + 3 * y) % 5)] = dag.rol(dag.wxor(lanes[idx], theta[x]), RHO_OFFSETS[idx])
        nxt = []
        for y in range(5):
            for x in range(5):
                cur = moved[x + 5 * y]
                r1 = moved[(x + 1) % 5 + 5 * y]
                r2 = moved[(x + 2) % 5 + 5 * y]
                nxt.append(dag.wxor(cur, dag.wand([b ^ 1 for b in r1], r2)))
        lanes = nxt
        lanes[0] = dag.wxor(lanes[0], dag.word(rc))
    out = lanes[:4]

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

    assert ops["xor"] == 24439
    assert ops["and"] == 6523
    assert ops["or"] == 1727
    assert ops["not"] == 4922
    assert peak_regs == 2049

    lanes_in = [
        [(((0x9E3779B97F4A7C15 * (l * 4 + wi + 1)) ^ (l << 40)) & MASK64) for wi in range(4)]
        for l in range(32)
    ]
    planes = [0] * len(dag.nodes)
    for bit_i in range(256):
        wi, bi = bit_i // 64, bit_i % 64
        plane = 0
        for l in range(32):
            if (lanes_in[l][wi] >> bi) & 1:
                plane |= 1 << l
        planes[bit_i + 1] = plane
    m32 = MASK32
    for idx in order:
        nd = dag.nodes[idx]
        op = nd[0]
        if op == "in":
            continue
        a = planes[nd[1] // 2] ^ (m32 if (nd[1] & 1) else 0)
        b = planes[nd[2] // 2] ^ (m32 if (nd[2] & 1) else 0)
        if op == "xor":
            planes[idx] = a ^ b
        elif op == "and":
            planes[idx] = a & b
        else:
            planes[idx] = a | b
    for l in range(32):
        got_words = []
        for w in out:
            val = 0
            for bi, lit in enumerate(w):
                bit = ((planes[lit // 2] >> l) & 1) ^ (lit & 1)
                val |= bit << bi
            got_words.append(val)
        got_dig = struct.pack("<4Q", *got_words)
        msg = encode_msg135(lanes_in[l])
        assert got_dig == sha3_256_r7_single_block(msg)
    return ops["xor"] + ops["and"] + ops["or"], peak_regs


def run_masked_trial(seed_hex):
    """Run a 96-step walk under f(x) = SHA3_256_r7(M(x)) checking 10-bit output-XOR mask repeats."""
    x_bytes = bytes.fromhex(seed_hex)
    seen = {}
    for step in range(96):
        x4 = struct.unpack("<4Q", x_bytes)
        msg = encode_msg135(x4)
        dig = sha3_256_r7_single_block(msg)
        proj = dig[0] | ((dig[1] & 0x03) << 8)  # matches mask_hex = ff0300...00
        prev = seen.get(proj)
        if prev is not None and prev != x_bytes:
            return encode_msg135(struct.unpack("<4Q", prev)).hex(), msg.hex(), step + 1
        seen[proj] = x_bytes
        x_bytes = dig
    return None, None, 96


def main():
    req = json.loads(sys.stdin.read())
    gate_total, peak_regs = build_and_verify_dag()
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
