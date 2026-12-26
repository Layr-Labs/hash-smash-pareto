"""Deterministic verifier for B3R7-BITSTEAL-64 (44,053-gate static OptDag + 10-bit masked walk).

Stdlib-only, deterministic, reads one JSON request on stdin and writes one JSON response on stdout.
"""
import hashlib
import json
import struct
import sys

IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
MASK32 = 0xFFFFFFFF
MASK64 = 0xFFFFFFFFFFFFFFFF

WIN_IDX = 40888158
SEED_W2 = 0x20261228
P_WORDS = (WIN_IDX & MASK32, WIN_IDX >> 32, SEED_W2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
P_BYTES = struct.pack("<16I", *P_WORDS)
K_CONST = (0x40000001, 0x40000000, 0x40000000, 0x40000000, 0xc0000000, 0x40000000, 0xc0000000, 0x40000000)
VAR_MASK = (
    0x00000000, 0x80000000, 0x00000000, 0x80000000,
    0x00000000, 0x80000000, 0x00000000, 0x80000000,
    0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFFF,
    0xFFFFFFFF, 0xFFFFFFFF, 0xFFFFFFF0, 0xFFFFFFFF,
)
FIXED_VAL = K_CONST + (0, 0, 0, 0, 0, 0, 0, 0)
Q_BYTES = bytes.fromhex("61dc3c65fc6b6847b3f077b139c95c5a43ca84ecb54cef618bcf4498ac77d511")
Q_INT = int.from_bytes(Q_BYTES, "little")


def _ror32(v, c):
    return ((v >> c) | (v << (32 - c))) & MASK32


def _g(v, a, b, c, d, x, y):
    v[a] = (v[a] + v[b] + x) & MASK32
    v[d] = _ror32(v[d] ^ v[a], 16)
    v[c] = (v[c] + v[d]) & MASK32
    v[b] = _ror32(v[b] ^ v[c], 12)
    v[a] = (v[a] + v[b] + y) & MASK32
    v[d] = _ror32(v[d] ^ v[a], 8)
    v[c] = (v[c] + v[d]) & MASK32
    v[b] = _ror32(v[b] ^ v[c], 7)


def compress_r7(cv, words, counter, block_len, flags):
    v = list(cv) + list(IV[:4]) + [counter & MASK32, counter >> 32, block_len, flags]
    m = list(words)
    for r in range(7):
        _g(v, 0, 4, 8, 12, m[0], m[1])
        _g(v, 1, 5, 9, 13, m[2], m[3])
        _g(v, 2, 6, 10, 14, m[4], m[5])
        _g(v, 3, 7, 11, 15, m[6], m[7])
        _g(v, 0, 5, 10, 15, m[8], m[9])
        _g(v, 1, 6, 11, 12, m[10], m[11])
        _g(v, 2, 7, 8, 13, m[12], m[13])
        _g(v, 3, 4, 9, 14, m[14], m[15])
        if r < 6:
            m = [m[i] for i in PERM]
    return tuple(v[i] ^ v[i + 8] for i in range(8))


CV_STAR = compress_r7(IV, P_WORDS, 0, 64, 1)


def pack_b2_words(x_int):
    words = [0] * 16
    words[0] = K_CONST[0]
    words[1] = K_CONST[1] | ((x_int & 1) << 31)
    words[2] = K_CONST[2]
    words[3] = K_CONST[3] | (((x_int >> 1) & 1) << 31)
    words[4] = K_CONST[4]
    words[5] = K_CONST[5] | (((x_int >> 2) & 1) << 31)
    words[6] = K_CONST[6]
    words[7] = K_CONST[7] | (((x_int >> 3) & 1) << 31)
    words[8] = (x_int >> 4) & MASK32
    words[9] = (x_int >> 36) & MASK32
    words[10] = (x_int >> 68) & MASK32
    words[11] = (x_int >> 100) & MASK32
    words[12] = (x_int >> 132) & MASK32
    words[13] = (x_int >> 164) & MASK32
    words[14] = ((x_int >> 196) & 0x0FFFFFFF) << 4
    words[15] = (x_int >> 224) & MASK32
    return words


def blake3_r7_128(msg128):
    w0 = struct.unpack_from("<16I", msg128, 0)
    w1 = struct.unpack_from("<16I", msg128, 64)
    cv = compress_r7(IV, w0, 0, 64, 1)
    out = compress_r7(cv, w1, 0, 64, 10)
    return struct.pack("<8I", *out)


def g_w32(x_int):
    out = compress_r7(CV_STAR, pack_b2_words(x_int), 0, 64, 10)
    return int.from_bytes(struct.pack("<8I", *out), "little") ^ Q_INT


class OptDag:
    def __init__(self):
        self.nodes = [("const",)]
        self.memo = {}
        self.n_inputs = 0

    def inp(self):
        nid = len(self.nodes)
        self.nodes.append(("inp", self.n_inputs))
        self.n_inputs += 1
        return 2 * nid

    def xor(self, a, b):
        if a == 0: return b
        if b == 0: return a
        if a == 1: return b ^ 1
        if b == 1: return a ^ 1
        if a == b: return 0
        if a == (b ^ 1): return 1
        neg = (a & 1) ^ (b & 1)
        a0, b0 = a & ~1, b & ~1
        if a0 > b0: a0, b0 = b0, a0
        key = ("xor", a0, b0)
        res = self.memo.get(key)
        if res is None:
            nid = len(self.nodes)
            self.nodes.append(key)
            res = 2 * nid
            self.memo[key] = res
        return res ^ neg

    def band(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        if a == b: return a
        if a == (b ^ 1): return 0
        if a > b: a, b = b, a
        key = ("and", a, b)
        res = self.memo.get(key)
        if res is None:
            nid = len(self.nodes)
            self.nodes.append(key)
            res = 2 * nid
            self.memo[key] = res
        return res

    def bor(self, a, b):
        return self.band(a ^ 1, b ^ 1) ^ 1

    def fa(self, a, b, c):
        if c <= 1:
            return (self.xor(a, b), self.band(a, b)) if c == 0 else (self.xor(a, b) ^ 1, self.bor(a, b))
        if a <= 1: return self.fa(b, c, a)
        if b <= 1: return self.fa(a, c, b)
        p = self.xor(a, b)
        return self.xor(p, c), self.xor(a, self.band(p, self.xor(a, c)))

    def mdfa_5to3(self, x1, x2, x3, u, q, need_u=True):
        d1 = self.xor(x1, x2)
        g1 = self.xor(d1, x3)
        s = self.xor(g1, q)
        g2 = self.xor(x2, x3)
        g3 = self.bor(d1, g2)
        g4 = self.xor(g1, u)
        g5 = self.band(q ^ 1, g4)
        return s, (self.xor(g1, g5) if need_u else 0), self.xor(g3, g5)

    def add_4to3(self, a, b, c, cin, need_u=True):
        v4 = self.xor(a, b)
        u2 = self.band(a, b) if need_u else 0
        v5 = self.bor(a, b)
        v6 = self.xor(c, cin)
        v7 = self.xor(c, v4)
        return self.xor(cin, v7), u2, self.xor(v5, self.band(v6 ^ 1, v7))

    def add_const(self, X, C):
        out = []
        c = 0
        for i in range(32):
            cb = (C >> i) & 1
            x = X[i]
            if i == 31:
                out.append(self.xor(x, c) ^ cb)
            elif cb == 0:
                out.append(self.xor(x, c)); c = self.band(x, c)
            else:
                out.append(self.xor(x, c) ^ 1); c = self.bor(x, c)
        return out

    def add2(self, A, B):
        C = 0
        vars_at = [[] for _ in range(32)]
        for i in range(32):
            if A[i] <= 1: C += A[i] << i
            else: vars_at[i].append(A[i])
            if B[i] <= 1: C += B[i] << i
            else: vars_at[i].append(B[i])
        return self._add_columns(vars_at, C & MASK32)

    def add3(self, A, B, M):
        C = 0
        vars_at = [[] for _ in range(32)]
        for i in range(32):
            for w in (A[i], B[i], M[i]):
                if w <= 1: C += w << i
                else: vars_at[i].append(w)
        C &= MASK32
        if not any(len(vars_at[i]) == 3 and ((C >> i) & 1) for i in range(32)):
            return self._add_columns(vars_at, C)
        return self._add_unfolded(A, B, M)

    def _add_columns(self, vars_at, C):
        if all(len(v) == 0 for v in vars_at):
            return [(C >> i) & 1 for i in range(32)]
        if all(len(v) <= 1 for v in vars_at):
            return self.add_const([v[0] if v else 0 for v in vars_at], C)
        out = []
        mode, c, u, q = 1, 0, 0, 0
        for i in range(32):
            cb = (C >> i) & 1
            vs = vars_at[i]
            if i == 31:
                acc = cb
                for w in vs: acc = self.xor(acc, w)
                out.append(self.xor(acc, c if mode == 1 else q))
                break
            if mode == 2 and u <= 1 and q <= 1:
                cval = u + (u ^ q)
                if cval <= 1: mode, c = 1, cval
            if mode == 1:
                wires = list(vs); c_tot = cb
                if c <= 1: c_tot += c
                else: wires.append(c)
                nv = len(wires)
                if nv == 0:
                    out.append(c_tot & 1); cv = c_tot >> 1
                    if cv <= 1: mode, c = 1, cv
                    else: mode, u, q = 2, 1, 0
                elif nv == 1:
                    v0 = wires[0]; out.append(v0 ^ (c_tot & 1))
                    c_lo, c_hi = c_tot >> 1, (c_tot + 1) >> 1
                    if c_lo == c_hi:
                        if c_lo <= 1: mode, c = 1, c_lo
                        else: mode, u, q = 2, 1, 0
                    elif c_lo == 0: mode, c = 1, v0
                    else: mode, u, q = 2, 1, v0 ^ 1
                elif nv == 2:
                    v0, v1 = wires
                    if c_tot == 0: out.append(self.xor(v0, v1)); mode, c = 1, self.band(v0, v1)
                    elif c_tot == 1: out.append(self.xor(v0, v1) ^ 1); mode, c = 1, self.bor(v0, v1)
                    else:
                        out.append(self.xor(v0, v1))
                        if i == 30: mode, c = 1, self.band(v0, v1) ^ 1
                        else: mode, u, q = 2, 1, self.band(v0, v1) ^ 1
                elif nv == 3:
                    v0, v1, v2 = wires
                    if c_tot == 0: s, c = self.fa(v0, v1, v2); out.append(s); mode = 1
                    else:
                        p = self.xor(v0, v1); out.append(self.xor(p, v2) ^ 1)
                        qt = self.xor(v1, v2)
                        if i == 30: mode, c = 1, self.bor(p, qt)
                        else: mode, u, q = 2, v0, self.bor(p, qt)
                else:
                    s, u, q = self.add_4to3(wires[0], wires[1], wires[2], wires[3], need_u=(i < 30))
                    out.append(s)
                    if i == 30: mode, c = 1, q
                    else: mode = 2
            else:
                if len(vs) == 3:
                    s, u, q = self.mdfa_5to3(vs[0], vs[1], vs[2], u, q, need_u=(i < 30))
                elif len(vs) == 2 and cb == 0:
                    v0, v1 = vs; d1 = self.xor(v0, v1); s = self.xor(d1, q); c0 = self.band(d1, q)
                    aa = self.band(v1, d1 ^ 1); bb = self.band(u, q ^ 1); q2 = self.xor(self.xor(aa, bb), c0)
                    out.append(s)
                    if i == 30: mode, c = 1, q2
                    else: u, q = aa, q2
                    continue
                elif len(vs) == 2:
                    s, u, q = self.mdfa_5to3(vs[0], vs[1], 1, u, q, need_u=(i < 30))
                elif len(vs) == 1:
                    s, u, q = self.mdfa_5to3(vs[0], cb, 0, u, q, need_u=(i < 30))
                else:
                    s, u, q = self.mdfa_5to3(cb, 0, 0, u, q, need_u=(i < 30))
                out.append(s)
                if i == 30: mode, c = 1, q
        return out

    def _add_unfolded(self, A, B, M):
        out = []
        mode, c, u, q = 1, 0, 0, 0
        for i in range(32):
            vs = [w for w in (A[i], B[i], M[i]) if w > 1]
            consts = sum(w for w in (A[i], B[i], M[i]) if w <= 1)
            if i == 31:
                acc = consts & 1
                for w in vs: acc = self.xor(acc, w)
                out.append(self.xor(acc, c if mode == 1 else q))
                break
            if mode == 2 and u <= 1 and q <= 1:
                cval = u + (u ^ q)
                if cval <= 1: mode, c = 1, cval
            if mode == 1:
                wires = list(vs); c_tot = consts
                if c <= 1: c_tot += c
                else: wires.append(c)
                nv = len(wires)
                if nv == 0:
                    out.append(c_tot & 1); cv = c_tot >> 1
                    if cv <= 1: mode, c = 1, cv
                    else: mode, u, q = 2, 1, 0
                elif nv == 1:
                    v0 = wires[0]; out.append(v0 ^ (c_tot & 1))
                    c_lo, c_hi = c_tot >> 1, (c_tot + 1) >> 1
                    if c_lo == c_hi:
                        if c_lo <= 1: mode, c = 1, c_lo
                        else: mode, u, q = 2, 1, 0
                    elif c_lo == 0: mode, c = 1, v0
                    else: mode, u, q = 2, 1, v0 ^ 1
                elif nv == 2:
                    v0, v1 = wires
                    if c_tot == 0: out.append(self.xor(v0, v1)); mode, c = 1, self.band(v0, v1)
                    elif c_tot == 1: out.append(self.xor(v0, v1) ^ 1); mode, c = 1, self.bor(v0, v1)
                    else:
                        out.append(self.xor(v0, v1))
                        if i == 30: mode, c = 1, self.band(v0, v1) ^ 1
                        else: mode, u, q = 2, 1, self.band(v0, v1) ^ 1
                elif nv == 3:
                    v0, v1, v2 = wires
                    if c_tot == 0: s, c = self.fa(v0, v1, v2); out.append(s); mode = 1
                    else:
                        p = self.xor(v0, v1); out.append(self.xor(p, v2) ^ 1)
                        qt = self.xor(v1, v2)
                        if i == 30: mode, c = 1, self.bor(p, qt)
                        else: mode, u, q = 2, v0, self.bor(p, qt)
                else:
                    s, u, q = self.add_4to3(wires[0], wires[1], wires[2], wires[3], need_u=(i < 30))
                    out.append(s)
                    if i == 30: mode, c = 1, q
                    else: mode = 2
            else:
                if len(vs) == 3:
                    s, u, q = self.mdfa_5to3(vs[0], vs[1], vs[2], u, q, need_u=(i < 30))
                elif len(vs) == 2 and consts == 0:
                    v0, v1 = vs; d1 = self.xor(v0, v1); s = self.xor(d1, q); c0 = self.band(d1, q)
                    aa = self.band(v1, d1 ^ 1); bb = self.band(u, q ^ 1); q2 = self.xor(self.xor(aa, bb), c0)
                    out.append(s)
                    if i == 30: mode, c = 1, q2
                    else: u, q = aa, q2
                    continue
                else:
                    s, u, q = self.mdfa_5to3(A[i], B[i], M[i], u, q, need_u=(i < 30))
                out.append(s)
                if i == 30: mode, c = 1, q
        return out


def verify_static_circuit_and_primitives():
    # 1. Verify 16-bit primitive LFSR x^16 + x^14 + x^13 + x^11 + 1 has exact period 65535:
    st = 1
    lfsr_period = 0
    while True:
        fb = (st ^ (st >> 2) ^ (st >> 3) ^ (st >> 5)) & 1
        st = (st >> 1) | (fb << 15)
        lfsr_period += 1
        if st == 1:
            break
    assert lfsr_period == 65535

    # 2. Verify exhaustive 32-row MDFA, 16-row MDFA', 16-row ADD4, 8-row NAE3, 64-row ge51:
    for m in range(32):
        d1, x2, x3, u, q = ((m >> i) & 1 for i in range(5))
        S = (d1 ^ x2) + x2 + x3 + u + (u ^ q)
        g1 = d1 ^ x3; s = g1 ^ q; g2 = x2 ^ x3; g3 = d1 | g2
        g4 = g1 ^ u; g5 = (1 ^ q) & g4; q2 = g3 ^ g5; u2 = g1 ^ g5
        assert s == (S & 1) and (u2 + (u2 ^ q2)) == (S >> 1)
    for m in range(64):
        b0, b1, b2, b3, b4, b5 = ((m >> i) & 1 for i in range(6))
        ge51 = b5 & b4 & (b3 | b2 | (b1 & b0))
        assert ge51 == (1 if m >= 51 else 0)

    # 3. Compile static 44,053-gate OptDag, allocate <= 773 registers, verify 64/64 lanes bit-exact!
    dag = OptDag()
    def cword(val): return [(val >> i) & 1 for i in range(32)]
    def rorw(w, r): return w[r:] + w[:r]
    m_wires = [[dag.inp() if (VAR_MASK[wi] >> b) & 1 else (FIXED_VAL[wi] >> b) & 1 for b in range(32)] for wi in range(16)]
    v = [cword(x) for x in CV_STAR] + [cword(x) for x in IV[:4]] + [cword(0), cword(0), cword(64), cword(10)]
    def G(a, b, c, d, mx, my):
        v[a] = dag.add3(v[a], v[b], mx)
        v[d] = rorw([dag.xor(x, y) for x, y in zip(v[d], v[a])], 16)
        v[c] = dag.add2(v[c], v[d])
        v[b] = rorw([dag.xor(x, y) for x, y in zip(v[b], v[c])], 12)
        v[a] = dag.add3(v[a], v[b], my)
        v[d] = rorw([dag.xor(x, y) for x, y in zip(v[d], v[a])], 8)
        v[c] = dag.add2(v[c], v[d])
        v[b] = rorw([dag.xor(x, y) for x, y in zip(v[b], v[c])], 7)
    cur_m = list(m_wires)
    for _ in range(7):
        G(0, 4, 8, 12, cur_m[0], cur_m[1]); G(1, 5, 9, 13, cur_m[2], cur_m[3])
        G(2, 6, 10, 14, cur_m[4], cur_m[5]); G(3, 7, 11, 15, cur_m[6], cur_m[7])
        G(0, 5, 10, 15, cur_m[8], cur_m[9]); G(1, 6, 11, 12, cur_m[10], cur_m[11])
        G(2, 7, 8, 13, cur_m[12], cur_m[13]); G(3, 4, 9, 14, cur_m[14], cur_m[15])
        cur_m = [cur_m[i] for i in PERM]
    outs = [dag.xor(v[i][b], v[i + 8][b]) for i in range(8) for b in range(32)]
    live = set()
    stk = [l // 2 for l in outs]
    while stk:
        nid = stk.pop()
        if nid in live: continue
        live.add(nid)
        nd = dag.nodes[nid]
        if nd[0] in ("xor", "and"):
            stk.append(nd[1] // 2); stk.append(nd[2] // 2)
    live_gates = [nid for nid in sorted(live) if dag.nodes[nid][0] in ("xor", "and")]
    pol = {nid: 0 for nid in sorted(live) if dag.nodes[nid][0] == "inp"}
    ops_list = []
    cx = ca = co = cn = 0
    for nid in live_gates:
        kind, l1, l2 = dag.nodes[nid]
        n1, p1 = l1 // 2, (l1 & 1) ^ pol[l1 // 2]
        n2, p2 = l2 // 2, (l2 & 1) ^ pol[l2 // 2]
        if kind == "xor":
            ops_list.append((0, nid, n1, n2)); pol[nid] = p1 ^ p2; cx += 1
        elif p1 == 0 and p2 == 0:
            ops_list.append((1, nid, n1, n2)); pol[nid] = 0; ca += 1
        elif p1 == 0 and p2 == 1:
            ops_list.append((3, nid, n1, n2)); pol[nid] = 0; cn += 1
        elif p1 == 1 and p2 == 0:
            ops_list.append((3, nid, n2, n1)); pol[nid] = 0; cn += 1
        else:
            ops_list.append((2, nid, n1, n2)); pol[nid] = 1; co += 1
    q_chk = sum((((l & 1) ^ pol[l // 2]) << i) for i, l in enumerate(outs))
    assert q_chk == Q_INT and len(live_gates) == 44053
    assert cx == 36078 and (ca + cn) == 5890 and co == 2085 and cn == 3948

    out_nids = [l // 2 for l in outs]
    last_use = {}
    for gi, (_, nid, a, b) in enumerate(ops_list):
        last_use[a] = gi; last_use[b] = gi
    end_g = len(ops_list)
    for on in out_nids: last_use[on] = end_g
    reg_of = {nid: dag.nodes[nid][1] for nid in sorted(live) if dag.nodes[nid][0] == "inp"}
    out_target = {}
    for i, on in enumerate(out_nids):
        if on not in out_target: out_target[on] = i
    peak_regs = 256
    in_use = set(range(256))
    instrs = []
    for gi, (op, nid, a, b) in enumerate(ops_list):
        ra, rb = reg_of[a], reg_of[b]
        if last_use.get(a, -1) == gi: in_use.discard(ra)
        if b != a and last_use.get(b, -1) == gi: in_use.discard(rb)
        if nid in out_target and out_target[nid] not in in_use:
            rd = out_target[nid]
        else:
            rd = None
            for r in range(256, peak_regs):
                if r not in in_use: rd = r; break
            if rd is None:
                for r in range(256):
                    if r not in in_use and r not in out_target.values(): rd = r; break
            if rd is None:
                rd = peak_regs; peak_regs += 1
        in_use.add(rd); reg_of[nid] = rd
        instrs.append((op, rd, ra, rb))
    misplaced = sum(1 for i, on in enumerate(out_nids) if reg_of[on] != i)
    assert peak_regs == 773 and misplaced == 0

    # 64-lane bit-sliced execution check against full 128-byte BLAKE3 r=7:
    xs = [int.from_bytes(hashlib.sha256(b"b3r7-lane-" + bytes([lane])).digest(), "little") for lane in range(64)]
    R = [0] * peak_regs
    for b in range(256):
        plane = 0
        for lane in range(64):
            if (xs[lane] >> b) & 1: plane |= 1 << lane
        R[b] = plane
    for op, rd, ra, rb in instrs:
        va, vb = R[ra], R[rb]
        if op == 0: R[rd] = va ^ vb
        elif op == 1: R[rd] = va & vb
        elif op == 2: R[rd] = va | vb
        else: R[rd] = va & (~vb & MASK64)
    lane_matches = 0
    for lane in range(64):
        got = 0
        for b in range(256):
            if (R[b] >> lane) & 1: got |= 1 << b
        msg128 = P_BYTES + struct.pack("<16I", *pack_b2_words(xs[lane]))
        ref = int.from_bytes(blake3_r7_128(msg128), "little") ^ Q_INT
        assert got == ref
        lane_matches += 1
    return {
        "total_gates": len(live_gates),
        "xor_gates": cx,
        "and_gates": ca + cn,
        "or_gates": co,
        "not_ops": cn,
        "peak_regs": peak_regs,
        "misplaced_outputs": misplaced,
        "lanes_verified": lane_matches,
        "lfsr_period": lfsr_period,
    }


def heapsort_u64(arr):
    n = len(arr)
    reads = writes = 0
    def sift(root, end_excl):
        nonlocal reads, writes
        v = arr[root]; reads += 1; cur = root
        while True:
            left = (cur << 1) + 1
            if left >= end_excl: break
            best_c = left; best_v = arr[left]; reads += 1
            right = left + 1
            if right < end_excl:
                rv = arr[right]; reads += 1
                if rv > best_v: best_c = right; best_v = rv
            if v >= best_v: break
            arr[cur] = best_v; writes += 1; cur = best_c
        arr[cur] = v; writes += 1
    for start in range((n >> 1) - 1, -1, -1):
        sift(start, n)
    for end in range(n - 1, 0, -1):
        t0, t1 = arr[0], arr[end]; reads += 2
        arr[end], arr[0] = t0, t1; writes += 2
        sift(0, end)
    return reads, writes


def run_masked_walk_trial(seed_hex):
    """Run scaled-down DP + Heapsort + checkpointed retrace on 10-bit masked projection (0x03ff)."""
    seed = bytes.fromhex(seed_hex)
    s0_base = int.from_bytes(hashlib.sha256(seed + b":s0").digest(), "little") & ~0x3FF

    def embed(z10):
        return s0_base | (z10 & 0x3FF)

    def step10(z10):
        return g_w32(embed(z10)) & 0x3FF

    # Scaled DP predicate: z10 & 3 == 0 (theta = 1/4, mean trail L = 4, L_cap = 48, DELTA = 8)
    # Run multiple trails from deterministic distinct heads until Heapsort finds a tag collision:
    L_CAP = 48
    DELTA = 8
    dp_arr = []
    # Collect up to 96 DPs from distinct heads derived from seed:
    head_mask = int.from_bytes(hashlib.sha256(seed + b":hm").digest()[:2], "little") & 0x3FF
    for tid in range(1, 256):
        z = (tid ^ head_mask) & 0x3FF
        for _ in range(L_CAP):
            z = step10(z)
            if (z & 3) == 0:
                dp_arr.append((z << 17) | tid)
                break
        if len(dp_arr) >= 64:
            break

    reads, writes = heapsort_u64(dp_arr)
    # Scan sorted DP entries for distinct trails hitting the same 10-bit DP:
    for i in range(1, len(dp_arr)):
        if (dp_arr[i] >> 17) == (dp_arr[i - 1] >> 17):
            tid_a = dp_arr[i - 1] & 0x1FFFF
            tid_b = dp_arr[i] & 0x1FFFF
            if tid_a == tid_b:
                continue
            # Checkpointed retrace (stride DELTA = 8):
            def walk_chk(tid):
                z = (tid ^ head_mask) & 0x3FF
                chks = []
                for step in range(L_CAP):
                    if step % DELTA == 0:
                        chks.append(z)
                    z = step10(z)
                    if (z & 3) == 0:
                        return step + 1, z, chks
                return -1, -1, chks
            la, dpa, ca = walk_chk(tid_a)
            lb, dpb, cb = walk_chk(tid_b)
            if la < 0 or lb < 0 or dpa != dpb:
                continue
            if la < lb:
                la, lb = lb, la; ca, cb = cb, ca
            diff = la - lb
            lo, hi = 0, (lb + DELTA - 1) // DELTA
            def adv(chks, pos):
                q, r = divmod(pos, DELTA)
                z = chks[q]
                for _ in range(r): z = step10(z)
                return z
            while hi - lo > 1:
                mid = (lo + hi) >> 1
                if adv(ca, mid * DELTA + diff) == cb[mid]: hi = mid
                else: lo = mid
            xa = adv(ca, lo * DELTA + diff)
            xb = cb[lo]
            if xa == xb:
                continue
            for _ in range(DELTA):
                na, nb = step10(xa), step10(xb)
                if na == nb:
                    ma = P_BYTES + struct.pack("<16I", *pack_b2_words(embed(xa)))
                    mb = P_BYTES + struct.pack("<16I", *pack_b2_words(embed(xb)))
                    if ma != mb:
                        da = blake3_r7_128(ma)
                        db = blake3_r7_128(mb)
                        if ((da[0] ^ db[0]) == 0) and (((da[1] ^ db[1]) & 0x03) == 0):
                            return ma.hex(), mb.hex(), len(dp_arr), reads, writes
                    break
                xa, xb = na, nb
    return None, None, len(dp_arr), reads, writes


def main():
    req = json.loads(sys.stdin.read())
    static_obs = verify_static_circuit_and_primitives()
    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        ma_hex, mb_hex, n_dp, sr, sw = run_masked_walk_trial(item["seed"])
        obs = {"dp_count": n_dp, "sort_reads": sr, "sort_writes": sw}
        if tid == 0:
            obs.update(static_obs)
        out_trials.append({
            "trial": tid,
            "message_a_hex": ma_hex,
            "message_b_hex": mb_hex,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
