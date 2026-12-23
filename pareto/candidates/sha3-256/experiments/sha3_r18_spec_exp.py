#!/usr/bin/env python3
"""Self-contained deterministic experiment for sha3-256-r18-prefix-v1 (CL5-Z8 two-block).

Reads one organizer JSON request on stdin and writes one JSON response on stdout.
Derives the fixed-zero-first-block (M_1 = 0^136) CL5-Z8 2-round clustered 8-slice
linear structure for 18-round prefix FIPS 202 SHA3-256 (rounds 0..17),
constructs the exact 100,112-gate straight-line Boolean circuit, verifies strict
injectivity (M_2(x) -> x) and 16-lane bit-sliced equivalence against independent
18-round SHA3-256 on 271-byte messages 0^136 || M_2(x), and executes 256
organizer-seeded 96-step walks checking 10-bit output-XOR mask repeats
(mask_hex = ff0300...00, expected_hex = 00...00).
"""

from collections import deque
import json
import struct
import sys

ROUNDS = 18
RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)
RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)[:ROUNDS]
MASK16 = 0xFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF
Z_ACT = (58, 59, 60, 61, 62, 63, 0, 1)
Z_ACT_SET = frozenset(Z_ACT)
Z_ACT_MASK = sum(1 << z for z in Z_ACT)
Z_FRZ_MASK = MASK64 ^ Z_ACT_MASK
PI_SRC = tuple(
    (y + 5 * ((2 * x + 3 * y) % 5), x + 5 * y, RHO[x + 5 * y])
    for y in range(5)
    for x in range(5)
)


def rol64(v, n):
    n %= 64
    return ((v << n) | (v >> (64 - n))) & MASK64 if n else v & MASK64


def ror64(v, n):
    return rol64(v, -n)


def keccak_pr(st):
    """Independent 18-round prefix Keccak-f[1600] permutation (rounds 0..17)."""
    st = list(st)
    m64 = MASK64
    for rc in RC:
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
    return st


def sha3_256_r(msg):
    """Independent 18-round prefix SHA3-256 (rate 136, suffix 0x06, pad10*1)."""
    rate = 136
    pad = bytearray(msg)
    pad.append(0x06)
    while len(pad) % rate != 0:
        pad.append(0x00)
    pad[-1] ^= 0x80
    st = [0] * 25
    for off in range(0, len(pad), rate):
        lanes = struct.unpack_from("<17Q", pad, off)
        for i in range(17):
            st[i] ^= lanes[i]
        st = keccak_pr(st)
    return struct.pack("<4Q", st[0], st[1], st[2], st[3])


def solve_theta_inv(D):
    rhs = ror64(D[4], 1) ^ ror64(D[2], 2) ^ ror64(D[0], 3) ^ ror64(D[3], 4) ^ ror64(D[1], 5)
    assert bin(rhs).count("1") % 2 == 0
    c0, cur = 0, 0
    for _ in range(63):
        nxt = (cur + 5) % 64
        b = ((c0 >> cur) & 1) ^ ((rhs >> cur) & 1)
        c0 |= b << nxt
        cur = nxt
    C = [0] * 5
    C[0] = c0
    C[2] = ror64(C[0] ^ D[1], 1)
    C[4] = ror64(C[2] ^ D[3], 1)
    C[1] = ror64(C[4] ^ D[0], 1)
    C[3] = ror64(C[1] ^ D[2], 1)
    for x in range(5):
        assert (C[(x - 1) % 5] ^ rol64(C[(x + 1) % 5], 1)) == D[x]
    return C


def derive_cl5z8_params():
    """Deterministically derive S_1, D_0, C_0, and fixed B_0 constants from M_1 = 0^136."""
    S1 = keccak_pr([0] * 25)
    D0 = [(~S1[20 + x]) & MASK64 for x in range(5)]
    pad_mask = 0xFF << 56
    D0[1] = (D0[1] & ~pad_mask) | ((S1[16] ^ (0x86 << 56)) & pad_mask)
    for x, cap_idx, r4, r3 in ((2, 17, 61, 15), (3, 18, 56, 21), (4, 19, 14, 8)):
        useful = ror64(Z_ACT_MASK, r4) & ror64(Z_FRZ_MASK, r3)
        D0[x] = (D0[x] & ~useful) | (S1[cap_idx] & useful)
    if bin(D0[0] ^ D0[1] ^ D0[2] ^ D0[3] ^ D0[4]).count("1") % 2 == 1:
        D0[0] ^= 1 << 40
    C0 = solve_theta_inv(D0)
    B4_c = [0] * 5
    for x in range(5):
        B4_c[(2 * x + 12) % 5] = rol64(S1[20 + x] ^ D0[x], RHO[20 + x])
    B3_c = [0] * 5
    for x, cap_idx in ((2, 17), (3, 18), (4, 19)):
        B3_c[(2 * x + 9) % 5] = rol64(S1[cap_idx] ^ D0[x], RHO[cap_idx])
    adj = {i: [] for i in range(64)}
    for z in range(2, 58):
        u, v = (z + 9) % 64, (z + 12) % 64
        adj[u].append((v, z))
        adj[v].append((u, z))
    bfs_edges = []
    seen = set(range(6, 14))
    for s in range(6, 14):
        q = deque([s])
        while q:
            u = q.popleft()
            for nb, z in adj[u]:
                if nb not in seen:
                    seen.add(nb)
                    bfs_edges.append((u, nb, z))
                    q.append(nb)
    return S1, D0, C0, B3_c, B4_c, tuple(bfs_edges)


def gather_act8(word):
    return (((word >> 58) & 0x3F) | ((word & 0x03) << 6)) & 0xFF


def encode_cl5z8_msg271(x_bytes, params):
    """Map 32-byte x to 271-byte message 0^136 || M_2(x)."""
    S1, D0, C0, B3_c, B4_c, bfs_edges = params
    m64 = MASK64
    v0, v1, v2, w3 = struct.unpack("<4Q", x_bytes)
    b10 = (((w3 & 0x3F) << 58) | ((w3 >> 6) & 3)) & m64
    b11 = ((((w3 >> 8) & 0x3F) << 58) | ((w3 >> 14) & 3)) & m64
    b12 = ((((w3 >> 16) & 0x3F) << 58) | ((w3 >> 22) & 3)) & m64
    b13 = ((((w3 >> 24) & 0x3F) << 58) | ((w3 >> 30) & 3)) & m64
    b14 = ((((w3 >> 32) & 0x3F) << 58) | ((w3 >> 38) & 3)) & m64
    b3_1 = ((((w3 >> 40) & 0x3F) << 58) | ((w3 >> 46) & 3)) & m64
    b3_4 = ((((w3 >> 48) & 0x3F) << 58) | ((w3 >> 54) & 3)) & m64
    seed8 = (w3 >> 56) & 0xFF
    b1 = (b10, b11, b12, b13, b14)
    B3 = (B3_c[0], b3_1, B3_c[2], B3_c[3], b3_4)
    k2_sum = (
        m64
        ^ ((~B3[0] & m64) & B4_c[0])
        ^ ((~b3_1 & m64) & B4_c[1])
        ^ ((~B3[2] & m64) & B4_c[2])
        ^ ((~B3[3] & m64) & B4_c[3])
        ^ ((~b3_4 & m64) & B4_c[4])
    )
    rhs = (m64 ^ RC[0]) ^ k2_sum
    for x in range(5):
        r0 = RHO[x]
        rhs ^= rol64(C0[x] ^ D0[x], r0)
        rhs ^= rol64(b1[(2 * x + 3) % 5], r0 - RHO[x + 5])
        rhs ^= rol64(B3[(2 * x + 9) % 5], r0 - RHO[x + 15])
        rhs ^= rol64(B4_c[(2 * x + 12) % 5], r0 - RHO[x + 20])
    rhs ^= rol64(v1, 61) ^ rol64(v0, 19) ^ rol64(v2, 3) ^ rol64(v0 ^ v1 ^ v2 ^ k2_sum, 52)
    v3 = seed8 << 6
    for u, nb, z in bfs_edges:
        if ((v3 >> u) ^ (rhs >> z)) & 1:
            v3 |= 1 << nb
    v4 = v0 ^ v1 ^ v2 ^ v3 ^ k2_sum
    B2 = (v0, v1, v2, v3, v4)
    B0_0 = [0] * 5
    for x in range(5):
        r0 = RHO[x]
        B0_0[(2 * x) % 5] = (
            rol64(C0[x] ^ D0[x], r0)
            ^ rol64(b1[(2 * x + 3) % 5], r0 - RHO[x + 5])
            ^ rol64(B2[(2 * x + 6) % 5], r0 - RHO[x + 10])
            ^ rol64(B3[(2 * x + 9) % 5], r0 - RHO[x + 15])
            ^ rol64(B4_c[(2 * x + 12) % 5], r0 - RHO[x + 20])
        )
    B0 = (
        B0_0[0], b10, v0, B3[0], B4_c[0],
        B0_0[1], b11, v1, b3_1, B4_c[1],
        B0_0[2], b12, v2, B3[2], B4_c[2],
        B0_0[3], b13, v3, B3[3], B4_c[3],
        B0_0[4], b14, v4, b3_4, B4_c[4],
    )
    M2_lanes = [0] * 17
    for idx in range(17):
        x = idx % 5
        y = idx // 5
        M2_lanes[idx] = (ror64(B0[y + 5 * ((2 * x + 3 * y) % 5)], RHO[idx]) ^ D0[x]) ^ S1[idx]
    return b"\x00" * 136 + struct.pack("<17Q", *M2_lanes)[:135]


def decode_x_from_msg271(msg271, params):
    """Explicit inverse M_2(x) -> x proving unconditional injectivity on {0,1}^256."""
    S1, D0, _, _, _, _ = params
    b2 = struct.unpack("<17Q", msg271[136:] + b"\x86")
    A0 = [S1[i] ^ (b2[i] if i < 17 else 0) for i in range(25)]
    B0 = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            B0[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(A0[idx] ^ D0[x], RHO[idx])
    v0, v1, v2 = B0[2], B0[7], B0[12]
    w3 = 0
    for i in range(5):
        w3 |= gather_act8(B0[1 + 5 * i]) << (8 * i)
    w3 |= gather_act8(B0[3 + 5 * 1]) << 40
    w3 |= gather_act8(B0[3 + 5 * 4]) << 48
    w3 |= ((B0[17] >> 6) & 0xFF) << 56
    return struct.pack("<4Q", v0, v1, v2, w3)


class DagBuilder:
    """Deterministic builder for the 100,112-gate CL5-Z8 18-round SHA3-256 circuit."""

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
            self.memo[key] = len(self.nodes) * 2
            self.nodes.append(key)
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
                self.memo[key] = len(self.nodes) * 2
                self.nodes.append(key)
            return self.memo[key] ^ 1
        key = ("and", a, b)
        if key not in self.memo:
            self.memo[key] = len(self.nodes) * 2
            self.nodes.append(key)
        return self.memo[key]

    def wxor(self, x, y):
        return [self.xor(a, b) for a, b in zip(x, y)]

    def wand(self, x, y):
        return [self.band(a, b) for a, b in zip(x, y)]

    def rol(self, w, n):
        n %= 64
        return w[-n:] + w[:-n] if n else w


def build_and_verify_dag(params):
    S1, D0, C0, B3_c, B4_c, bfs_edges = params
    dag = DagBuilder()
    v0 = dag.word()
    v1 = dag.word()
    v2 = dag.word()
    w3 = dag.word()

    def scatter_sym(byte_bits):
        w = [0] * 64
        for idx, z in enumerate(Z_ACT):
            w[z] = byte_bits[idx]
        return w

    b1 = [scatter_sym(w3[8 * i : 8 * (i + 1)]) for i in range(5)]
    b3_1 = scatter_sym(w3[40:48])
    b3_4 = scatter_sym(w3[48:56])
    v3_seed = w3[56:64]

    B4 = [dag.word(B4_c[y]) for y in range(5)]
    B3 = [dag.word(B3_c[0]), b3_1, dag.word(B3_c[2]), dag.word(B3_c[3]), b3_4]

    k2 = [dag.wand([b ^ 1 for b in B3[y]], B4[y]) for y in range(5)]
    k2_sum = dag.word(MASK64)
    for y in range(5):
        k2_sum = dag.wxor(k2_sum, k2[y])

    rhs_w = dag.wxor(dag.word(MASK64 ^ RC[0]), k2_sum)
    for x in range(5):
        r0 = RHO[x]
        rhs_w = dag.wxor(rhs_w, dag.word(rol64(C0[x] ^ D0[x], r0)))
        rhs_w = dag.wxor(rhs_w, dag.rol(b1[(2 * x + 3) % 5], r0 - RHO[x + 5]))
        rhs_w = dag.wxor(rhs_w, dag.rol(B3[(2 * x + 9) % 5], r0 - RHO[x + 15]))
        rhs_w = dag.wxor(rhs_w, dag.rol(B4[(2 * x + 12) % 5], r0 - RHO[x + 20]))
    rhs_w = dag.wxor(rhs_w, dag.rol(v1, -RHO[10]))
    rhs_w = dag.wxor(rhs_w, dag.rol(v0, 62 - RHO[12]))
    rhs_w = dag.wxor(rhs_w, dag.rol(v2, 28 - RHO[13]))
    rhs_w = dag.wxor(rhs_w, dag.rol(dag.wxor(dag.wxor(v0, v1), dag.wxor(v2, k2_sum)), 27 - RHO[14]))

    v3 = [None] * 64
    for i, b in enumerate(v3_seed):
        v3[6 + i] = b
    for u, nb, z in bfs_edges:
        v3[nb] = dag.xor(v3[u], rhs_w[z])

    v4 = dag.wxor(dag.wxor(v0, v1), dag.wxor(dag.wxor(v2, v3), k2_sum))
    B2 = [v0, v1, v2, v3, v4]
    B0_0 = [None] * 5
    for x in range(5):
        r0 = RHO[x]
        w = dag.word(rol64(C0[x] ^ D0[x], r0))
        w = dag.wxor(w, dag.rol(b1[(2 * x + 3) % 5], r0 - RHO[x + 5]))
        w = dag.wxor(w, dag.rol(B2[(2 * x + 6) % 5], r0 - RHO[x + 10]))
        w = dag.wxor(w, dag.rol(B3[(2 * x + 9) % 5], r0 - RHO[x + 15]))
        w = dag.wxor(w, dag.rol(B4[(2 * x + 12) % 5], r0 - RHO[x + 20]))
        B0_0[(2 * x) % 5] = w

    B0 = [None] * 25
    for y in range(5):
        B0[0 + 5 * y] = B0_0[y]
        B0[1 + 5 * y] = b1[y]
        B0[2 + 5 * y] = B2[y]
        B0[3 + 5 * y] = B3[y]
        B0[4 + 5 * y] = B4[y]

    lanes = [
        dag.wxor(B0[x + 5 * y], dag.wand([b ^ 1 for b in B0[(x + 1) % 5 + 5 * y]], B0[(x + 2) % 5 + 5 * y]))
        for y in range(5)
        for x in range(5)
    ]
    lanes[0] = dag.wxor(lanes[0], dag.word(RC[0]))

    for r_idx, rc in enumerate(RC[1:], start=1):
        parity = []
        for x in range(5):
            if r_idx == 1 and x == 2:
                parity.append(dag.word(MASK64))
            elif r_idx == 1 and x == 0:
                col = [lanes[5 * y] for y in range(5)]
                parity.append([
                    dag.xor(dag.xor(dag.xor(col[0][z], col[1][z]), dag.xor(col[2][z], col[3][z])), col[4][z])
                    if z in Z_ACT_SET else 1
                    for z in range(64)
                ])
            else:
                col = [lanes[x + 5 * y] for y in range(5)]
                parity.append(dag.wxor(dag.wxor(dag.wxor(col[0], col[1]), dag.wxor(col[2], col[3])), col[4]))
        theta = [dag.wxor(parity[(x - 1) % 5], dag.rol(parity[(x + 1) % 5], 1)) for x in range(5)]
        moved = [None] * 25
        for y in range(5):
            for x in range(5):
                idx = x + 5 * y
                moved[y + 5 * ((2 * x + 3 * y) % 5)] = dag.rol(dag.wxor(lanes[idx], theta[x]), RHO[idx])
        lanes = [
            dag.wxor(moved[x + 5 * y], dag.wand([b ^ 1 for b in moved[(x + 1) % 5 + 5 * y]], moved[(x + 2) % 5 + 5 * y]))
            for y in range(5)
            for x in range(5)
        ]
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

    assert ops["xor"] == 75449
    assert ops["and"] == 18531
    assert ops["or"] == 6132
    assert ops["not"] == 12519
    assert peak_regs == 2049

    lanes_in = [
        [(((0x9E3779B97F4A7C15 * (l * 4 + wi + 1)) ^ (l << 40)) & MASK64) for wi in range(4)]
        for l in range(16)
    ]
    planes = [0] * len(dag.nodes)
    for bit_i in range(256):
        wi, bi = bit_i // 64, bit_i % 64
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
    for l in range(16):
        got_words = []
        for w in out:
            val = 0
            for bi, lit in enumerate(w):
                bit = ((planes[lit // 2] >> l) & 1) ^ (lit & 1)
                val |= bit << bi
            got_words.append(val)
        got_dig = struct.pack("<4Q", *got_words)
        x_bytes = struct.pack("<4Q", *lanes_in[l])
        msg271 = encode_cl5z8_msg271(x_bytes, params)
        assert decode_x_from_msg271(msg271, params) == x_bytes
        assert got_dig == sha3_256_r(msg271)
    return ops["xor"] + ops["and"] + ops["or"], peak_regs


def eval_fast_second_block(x_bytes, params):
    """Fast exact evaluation of sha3_256_r(0^136 || M_2(x)) starting from precomputed S_1."""
    S1 = params[0]
    msg271 = encode_cl5z8_msg271(x_bytes, params)
    b2 = struct.unpack("<17Q", msg271[136:] + b"\x86")
    st = [S1[i] ^ (b2[i] if i < 17 else 0) for i in range(25)]
    st = keccak_pr(st)
    return msg271, struct.pack("<4Q", st[0], st[1], st[2], st[3])


def run_masked_trial(seed_hex, params):
    """Run a 96-step walk under f(x) = SHA3_256_r18(0^136 || M_2(x)) checking 10-bit output-XOR mask repeats."""
    x_bytes = bytes.fromhex(seed_hex)
    seen = {}
    for step in range(96):
        msg271, dig = eval_fast_second_block(x_bytes, params)
        proj = dig[0] | ((dig[1] & 0x03) << 8)
        prev = seen.get(proj)
        if prev is not None and prev != x_bytes:
            return encode_cl5z8_msg271(prev, params).hex(), msg271.hex(), step + 1
        seen[proj] = x_bytes
        x_bytes = dig
    return None, None, 96


def verify_control_flow_and_caps(params):
    """Verify bit-exact speculative-vs-stepwise equivalence and every hard-cap halt (C_spec, C_tier1, C_dp, C_cuts) at L=8."""
    L_lanes = 8
    MASK8 = 0xFF

    def step_x(x_int):
        x_bytes = x_int.to_bytes(32, "little")
        _, dig = eval_fast_second_block(x_bytes, params)
        return int.from_bytes(dig, "little")

    def run_sm(n_outer, n_batches_inner, batch_B, cut_stride, e_max_epochs, c_spec, c_tier1, c_dp, c_cuts, c_verify, t1_mask, dp_mask, s0, speculative=True):
        c_trails = L_lanes + c_dp + c_cuts
        planes = [0] * 256
        meta = [0] * 16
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

        def step_all():
            for l in range(L_lanes):
                scatter_lane(l, step_x(extract_lane(l)))

        def check_t1():
            t1_or = 0
            for b in range(t1_mask):
                t1_or |= planes[b]
            return t1_or, (~t1_or) & MASK8

        for l in range(L_lanes):
            scatter_lane(l, (s0 + l) & ((1 << 256) - 1))
            meta[l] = l
            meta[8 + l] = 0
        next_trail_id = L_lanes
        spec_cnt = tier1_cnt = dp_cnt = cut_cnt = verify_cnt = 0

        for outer in range(n_outer):
            for _ in range(n_batches_inner):
                if speculative:
                    saved = list(planes)
                    t1_acc = 0
                    for _ in range(batch_B):
                        step_all()
                        _, t1_hit = check_t1()
                        t1_acc |= t1_hit
                    if t1_acc == 0:
                        continue
                    spec_cnt += 1
                    if spec_cnt > c_spec:
                        return "HALT_SPEC_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                    planes = saved
                for _ in range(batch_B):
                    step_all()
                    t1_or, t1_hit = check_t1()
                    if t1_hit != 0:
                        tier1_cnt += 1
                        if tier1_cnt > c_tier1:
                            return "HALT_TIER1_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                        dp_or = t1_or
                        for b in range(t1_mask, dp_mask):
                            dp_or |= planes[b]
                        dp_hit = (~dp_or) & MASK8
                        if dp_hit != 0:
                            for l in range(L_lanes):
                                if (dp_hit >> l) & 1:
                                    dp_cnt += 1
                                    if dp_cnt > c_dp:
                                        return "HALT_DP_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    y = extract_lane(l)
                                    cur_id = meta[l]
                                    bkt = (y >> dp_mask) & 0x1FF
                                    tag = (y >> (dp_mask + 9)) & ((1 << 47) - 1)
                                    matched = next((oid for oid, otag in buckets[bkt] if otag == tag and oid != cur_id), None)
                                    if matched is not None:
                                        verify_cnt += 1
                                        if verify_cnt > c_verify:
                                            return "HALT_VERIFY_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                        return "HALT_VERIFY_CALLED", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    if len(buckets[bkt]) < 128:
                                        buckets[bkt].append((cur_id, tag))
                                    if next_trail_id >= c_trails:
                                        return "HALT_TRAIL_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                                    scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                                    meta[l] = next_trail_id
                                    meta[8 + l] = outer
                                    next_trail_id += 1
            if ((outer + 1) & (cut_stride - 1)) == 0:
                for l in range(L_lanes):
                    if (outer + 1 - meta[8 + l]) >= e_max_epochs:
                        cut_cnt += 1
                        if cut_cnt > c_cuts or next_trail_id >= c_trails:
                            return "HALT_CUT_CAP", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)
                        scatter_lane(l, (s0 + next_trail_id) & ((1 << 256) - 1))
                        meta[l] = next_trail_id
                        meta[8 + l] = outer + 1
                        next_trail_id += 1
        return "DONE", spec_cnt, tier1_cnt, dp_cnt, cut_cnt, list(planes)

    r_spec = run_sm(1, 3, 4, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=True)
    r_step = run_sm(1, 3, 4, 4, 10, c_spec=10, c_tier1=50, c_dp=50, c_cuts=10, c_verify=1, t1_mask=3, dp_mask=5, s0=7, speculative=False)
    assert r_spec[0] == r_step[0] and r_spec[2:6] == r_step[2:6]
    assert run_sm(1, 2, 2, 2, 10, c_spec=0, c_tier1=10, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:2] == ("HALT_SPEC_CAP", 1)
    assert run_sm(1, 2, 2, 2, 10, c_spec=10, c_tier1=0, c_dp=10, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=4, s0=1)[0:3] == ("HALT_TIER1_CAP", 1, 1)
    assert run_sm(1, 2, 2, 2, 10, c_spec=10, c_tier1=10, c_dp=0, c_cuts=10, c_verify=1, t1_mask=0, dp_mask=0, s0=2)[0:4] == ("HALT_DP_CAP", 1, 1, 1)
    assert run_sm(2, 1, 1, 1, 1, c_spec=100, c_tier1=100, c_dp=100, c_cuts=0, c_verify=1, t1_mask=16, dp_mask=32, s0=3)[0:5:4] == ("HALT_CUT_CAP", 1)
    return True


def main():
    req = json.loads(sys.stdin.read())
    params = derive_cl5z8_params()
    gate_total, peak_regs = build_and_verify_dag(params)
    assert verify_control_flow_and_caps(params)
    trials_out = []
    for item in req["trials"]:
        ma, mb, steps = run_masked_trial(item["seed"], params)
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
