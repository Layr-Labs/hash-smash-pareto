#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha3-256-r24-prefix-v1.

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Constructs the exact 141,489-gate straight-line Boolean circuit for the 135-byte
single-block zero-advice Round-0-bypass message map M(x), verifies exact gate/register
counts and 32-lane bit-sliced equivalence against stdlib hashlib.sha3_256, and executes
256 organizer-seeded 96-step walks checking 10-bit output-XOR mask repeats
(mask_hex = ff0300...00, expected_hex = 00...00).
"""

import hashlib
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
ROUND_CONSTANTS = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)
# Variable lane pairs: (1,0)&(1,2)=x0, (2,0)&(2,2)=x1, (3,0)&(3,2)=x2, (4,0)&(4,2)=x3
SRC_MAP = {1: 0, 11: 0, 2: 1, 12: 1, 3: 2, 13: 2, 4: 3, 14: 3}
MASK32 = 0xFFFFFFFF


class DagBuilder:
    """Deterministic builder for the 141,489-gate 135-byte single-block SHA3-256 circuit."""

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
    cv[16] = 0x86 << 56  # SHA3-256 0x06 | 0x80 padding byte at byte 135 of 135-byte message
    lanes = [vs[SRC_MAP[i]] if i in SRC_MAP else dag.word(cv[i]) for i in range(25)]
    for rc in ROUND_CONSTANTS:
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

    assert ops["xor"] == 106039
    assert ops["and"] == 26934
    assert ops["or"] == 8516
    assert ops["not"] == 18559
    assert peak_regs == 2049

    # Bit-exact 32-lane bit-sliced equivalence check against stdlib hashlib.sha3_256!
    lanes_in = [
        [(((0x9E3779B97F4A7C15 * (l * 4 + wi + 1)) ^ (l << 40)) & ((1 << 64) - 1)) for wi in range(4)]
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
        assert got_dig == hashlib.sha3_256(msg).digest()
    return ops["xor"] + ops["and"] + ops["or"], peak_regs


def run_masked_trial(seed_hex):
    """Run a 96-step walk under f(x) = SHA3_256(M(x)) checking 10-bit output-XOR mask repeats."""
    x_bytes = bytes.fromhex(seed_hex)
    seen = {}
    for step in range(96):
        x4 = struct.unpack("<4Q", x_bytes)
        msg = encode_msg135(x4)
        dig = hashlib.sha3_256(msg).digest()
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
