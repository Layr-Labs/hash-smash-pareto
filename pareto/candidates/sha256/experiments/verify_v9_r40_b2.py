#!/usr/bin/env python3
"""
verify_v9_r40_b2.py — Standalone, bit-exact builder & verifier for the SHA-256 R40
4-opcode B_2 kernel (43,078 instructions/batch, top_reg = 922, 0 MOVs) and native
32-bit scalar recovery program (RecProg32, 326 records, 1,060 ops/lane).

Depends ONLY on Python standard library and the sibling `bssha.py` module.
Reproduces and verifies:
  1. Fixed Block-1 M_1 -> IV_2 and 8-step algebraic inversion -> Block-2 prefix PW[0..7].
  2. Exact 4-opcode B_2 straight-line kernel (43,078 instr: 33,713 XOR, 4,713 AND,
     3,589 OR, 1,063 ANDN, 0 MOV), packed body size 172,312 B, and exact slp_sha256.
  3. 256/256 bit-sliced lane execution of the emitted 43,078-instruction SLP against
     full 3-block 40-step SHA-256 (standard IV, 128-byte M_1 || M_2(x) + fixed PAD3).
  4. Native 32-bit scalar RecProg32 instruction counts and 20/20 bit-exact replay
     against full 3-block 40-step SHA-256.
"""
import hashlib
import os
import random
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bssha as B

M32 = B.M32
M1_W14 = 0xDEDF360B
M1_W15 = 0x00007A91
M1_WORDS = [0] * 14 + [M1_W14, M1_W15]
M1_BYTES = b"".join(w.to_bytes(4, "big") for w in M1_WORDS)
OFFSET = {14, 15}
CPOS = {pos: ((-B.K[pos]) & M32 if pos in OFFSET else 0) for pos in range(10, 16)}
MODE16 = ("couple_zero", 0, 0)
PLAN = {
    17: (False, None),
    18: (False, 4030620220),
    19: (False, 3690159670),
    20: (False, None),
    21: (True, None),
    22: (True, 2739885608),
}
EXPECTED_IV2 = (
    0xC0850828, 0x13A313E1, 0xC91E8BBD, 0x31C86EF8,
    0x24509C94, 0x17F930F3, 0x40429FF3, 0xFDD70771,
)
EXPECTED_PW = (
    0xA49DF231, 0xE6E6C1B4, 0xB4B24FF2, 0xA983FEBD,
    0xD8B17926, 0xB48EAD97, 0x5A3BC0F9, 0x825B8903,
)
EXPECTED_SLP_SHA256 = "7836896b26aeeed354ee0fec9f2855bbc7a8a54f5bf37b03e447c90a15ba868a"


def s0(x):
    return (B._ror(x, 7) ^ B._ror(x, 18) ^ (x >> 3)) & M32


def s1(x):
    return (B._ror(x, 17) ^ B._ror(x, 19) ^ (x >> 10)) & M32


def compress_40(iv, m):
    W = list(m)
    for i in range(16, 40):
        W.append((W[i - 16] + s0(W[i - 15]) + W[i - 7] + s1(W[i - 2])) & M32)
    a, b, c, d, e, f, g, h = iv
    for i in range(40):
        t1 = (h + B._SIG1(e) + B._CH(e, f, g) + B.K[i] + W[i]) & M32
        t2 = (B._SIG0(a) + B._MAJ(a, b, c)) & M32
        a, b, c, d, e, f, g, h = (t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g
    return tuple((u + v) & M32 for u, v in zip(iv, (a, b, c, d, e, f, g, h)))


def solve_pw(iv2):
    st8 = (0, 0, 0, 0, 0, 0, (-B.K[9]) & M32, (B.K[9] - B.K[8]) & M32)
    A = {0: iv2[0], -1: iv2[1], -2: iv2[2], -3: iv2[3], 8: st8[0], 7: st8[1], 6: st8[2], 5: st8[3]}
    E = {0: iv2[4], -1: iv2[5], -2: iv2[6], -3: iv2[7], 8: st8[4], 7: st8[5], 6: st8[6], 5: st8[7]}
    for r in (7, 6, 5, 4):
        t2 = (B._SIG0(A[r]) + B._MAJ(A[r], A[r - 1], A[r - 2])) & M32
        t1 = (A[r + 1] - t2) & M32
        A[r - 3] = (E[r + 1] - t1) & M32
    W = [0] * 8
    for r in range(8):
        t2 = (B._SIG0(A[r]) + B._MAJ(A[r], A[r - 1], A[r - 2])) & M32
        t1 = (A[r + 1] - t2) & M32
        if r < 4:
            E[r + 1] = (A[r - 3] + t1) & M32
        W[r] = (t1 - E[r - 3] - B._SIG1(E[r]) - B._CH(E[r], E[r - 1], E[r - 2]) - B.K[r]) & M32
    return tuple(W)


def sha256_r40_digest(msg_bytes):
    bit_len = len(msg_bytes) * 8
    padded = msg_bytes + b"\x80"
    while (len(padded) % 64) != 56:
        padded += b"\x00"
    padded += bit_len.to_bytes(8, "big")
    cv = list(B.IV)
    for off in range(0, len(padded), 64):
        blk = [int.from_bytes(padded[off + 4 * i : off + 4 * i + 4], "big") for i in range(16)]
        cv = list(compress_40(cv, blk))
    return B.int_of(cv)


def message_v9(pw, x):
    Y = B.words_of(x)
    m2_words = list(pw) + [(Y[k] + CPOS.get(8 + k, 0)) & M32 for k in range(8)]
    return M1_BYTES + b"".join(w.to_bytes(4, "big") for w in m2_words)


def digest_of_enc_v9(iv2, enc_words_list):
    s = B.enc_invert(enc_words_list)
    cv2 = [(u + v) & M32 for u, v in zip(iv2, s)]
    pad3 = bytes([0x80]) + bytes(55) + (1024).to_bytes(8, "big")
    pad3_w = [int.from_bytes(pad3[4 * i : 4 * i + 4], "big") for i in range(16)]
    cv3 = compress_40(cv2, pad3_w)
    return B.int_of(cv3)


def build_v9_net(G_cls, pw):
    def add2c_split(g, A, Bw, cv, rem):
        if rem is None:
            return g.add2c(A, Bw, cv) if cv else g.add(A, Bw)
        c_sub = (cv - rem) & M32
        s = g.add2c(A, Bw, c_sub) if c_sub else g.add(A, Bw)
        out = g.add(s, B._constw(rem)) if rem else s
        g.split[tuple(out)] = (s, rem)
        return out

    g = G_cls(256)
    g.split = {}
    Y = [[g.inputs[32 * (7 - k) + j] for j in range(32)] for k in range(8)]
    W = [None] * 40
    for i in range(8):
        W[i] = B._constw(pw[i])
    for k in range(8):
        pos = 8 + k
        cp = CPOS.get(pos, 0)
        W[pos] = g.add(Y[k], B._constw(cp)) if cp else Y[k]
    z, nk9 = B._constw(0), B._constw((-B.K[9]) & M32)
    st = (Y[0], z, z, z, Y[0], z, z, nk9, z, nk9)

    def make_w(i):
        if W[i] is not None:
            return
        if i >= 38:
            W[i] = g.add3(W[i - 16], B._sigma(g, W[i - 15], 7, 18, 3, True), W[i - 7])
            return
        if i == 16:
            c0 = (pw[0] + s0(pw[1])) & M32
            rem16 = (MODE16[1] - pw[7]) & M32
            W[16] = add2c_split(g, W[9], B._sigma(g, W[14], 17, 19, 10, True), c0, rem16)
            return
        if 17 <= i <= 22:
            use_y, rem = PLAN[i]
            base_c = (pw[i - 16] + s0(pw[i - 15])) & M32
            if use_y:
                w7 = Y[i - 15]
                c0 = (base_c + CPOS.get(i - 7, 0)) & M32
            else:
                w7 = W[i - 7]
                c0 = base_c
            W[i] = add2c_split(g, w7, B._sigma(g, W[i - 2], 17, 19, 10, True), c0, rem)
            return
        if i == 23:
            s0w8 = B._sigma(g, W[8], 7, 18, 3, True)
            s1w21 = B._sigma(g, W[21], 17, 19, 10, True)
            W[23] = g.add3(s0w8, g.split[tuple(W[16])][0], s1w21, MODE16[1])
            return
        W[i] = g.addm(
            W[i - 16],
            B._sigma(g, W[i - 15], 7, 18, 3, True),
            W[i - 7],
            B._sigma(g, W[i - 2], 17, 19, 10, True),
        )

    s23_buf = None
    for i in range(9, 40):
        if i >= 16:
            if i == 19:
                make_w(19)
                make_w(21)
                s23_buf = g.add3(
                    B._sigma(g, W[8], 7, 18, 3, True),
                    g.split[tuple(W[16])][0],
                    B._sigma(g, W[21], 17, 19, 10, True),
                    MODE16[1],
                )
            elif i == 23 and s23_buf is not None:
                W[23] = s23_buf
            else:
                make_w(i)
                if i == 31:
                    make_w(32)
        if i < 34:
            if i in CPOS and CPOS[i] != 0:
                rem_k = (CPOS[i] + B.K[i]) & M32
                wdi = (Y[i - 8],) if rem_k == 0 else (B._constw(rem_k), Y[i - 8])
                st = B._rnd2(g, st, wdi)
            else:
                st = B._rnd2(g, st, (B._constw(B.K[i]), W[i]))

    a6, a7, a8, a9, e6, e7, e8, e9, prev, hg = st
    T5, fg, _ = B._t1hg(g, e6, e7, e8, e9, hg, (B._constw(B.K[34] - 1), W[34]))
    e5 = g.add(a9, T5, B.ONE)
    mj = [
        g.OR((ab[0], ab[1] ^ 1), a8[j]) if (B.QM >> j) & 1 else g.AND(ab, a8[j])
        for j in range(32)
        for ab in (g.XOR(a6[j], a7[j]),)
    ]
    Q = g.add(T5, mj, B.ONE)
    T4, fg, _ = B._t1hg(g, e5, e6, e7, e8, fg, (B._constw(B.K[35]), W[35]))
    e4 = g.add(a8, T4)
    e3, fg = B._ch3(g, [W[36], a7, B._sigma(g, e4, 6, 11, 25, False)], e7, e4, e5, e6, fg, B.K[36] - 2)
    e2, _ = B._ch3(g, [W[37], a6, B._sigma(g, e3, 6, 11, 25, False)], e6, e3, e4, e5, fg, B.K[37] - 2)
    X = g.addm(
        W[38],
        B._sigma(g, W[36], 17, 19, 10, True),
        e5,
        [
            g.OR(e2[j], e4[j]) if (B.XM >> j) & 1 else g.AND((e2[j][0], e2[j][1] ^ 1), e4[j])
            for j in range(32)
        ],
    )
    Y_out = g.addm(W[39], B._sigma(g, W[37], 17, 19, 10, True), e4)
    bw = [e3, e2, a7, a6, Q, T4, X, Y_out]
    return g, [t for k in range(8) for t in bw[B.PERM[k]]]


def eval_slp_256_lanes(records, oneg, top_regs, xs):
    """Execute the 4-opcode B_2 SLP across 256 bit-sliced lanes simultaneously."""
    assert len(xs) == 256
    M256 = (1 << 256) - 1
    regs = [0] * top_regs
    for bit_idx in range(256):
        plane = 0
        for lane, xv in enumerate(xs):
            if (xv >> bit_idx) & 1:
                plane |= 1 << lane
        regs[B.INREG(bit_idx)] = plane
    for op, d, a, b in records:
        if op == 1:
            regs[d] = regs[a] ^ regs[b]
        elif op == 2:
            regs[d] = regs[a] & regs[b]
        elif op == 3:
            regs[d] = regs[a] | regs[b]
        elif op == 4:
            regs[d] = regs[a] & (M256 ^ regs[b])
        else:
            raise ValueError(f"Unexpected opcode {op}")
    # Outputs sit in registers 256..511 with per-bit polarities oneg[0..255]
    out_planes = [regs[256 + i] ^ (M256 if oneg[i] else 0) for i in range(256)]
    lane_words = []
    for lane in range(256):
        words = []
        for k in range(8):
            w = 0
            for j in range(32):
                if (out_planes[32 * k + j] >> lane) & 1:
                    w |= 1 << j
            words.append(w)
        lane_words.append(words)
    return lane_words


class RecProg32:
    def __init__(self, pw):
        n = B.ROUNDS
        self.imm, self.init = [], []
        T0, T1 = 11, 12
        ST, PB = list(range(1, 9)), [9, 10]
        W0, W1, W2, W3, WC0, WC1, WC2, WC3, E0, WN = 19, 20, 21, 22, 24, 25, 26, 27, 28, 30

        def S(out, x, v):
            self.imm.append(v & M32)
            out.append(("S", x, len(self.imm) - 1, 0))

        S(self.init, WN, pw[0])
        for i in range(10, n - 6):
            S(self.init, T0, B.K[i])
            self.init.append(("T", B.KM + i, T0, 2))
        for i in range(1, 8):
            S(self.init, T0, pw[i])
            self.init.append(("T", B.WM + i, T0, 2))
        hregs = [5, 6, 10, 11, 12, 15]
        for j, k in enumerate(range(2, 8)):
            if 8 + k in OFFSET:
                S(self.init, hregs[j], (-B.K[8 + k]) & M32)
        for rk, vk in zip((13, 14, 16, 18, 23, 29), (B.K[n - 6], B.K[n - 5], B.K[n - 4], B.K[n - 3], B.XM, B.QM)):
            S(self.init, rk, vk)

        def sigma(out, dst, src, rs, shr):
            out += [("r", dst, src, rs[0]), ("r", T1, src, rs[1]), ("^", dst, dst, T1)]
            out += [(">", T1, src, shr) if shr else ("r", T1, src, rs[2]), ("^", dst, dst, T1)]

        def rnd(out, st, pi, wreg, addrk):
            a, b, c, d, e, f, g, h = st
            P, PN = PB[pi], PB[1 - pi]
            sigma(out, E0, e, (6, 11, 25), 0)
            out += [("^", T1, f, g), ("&", T1, e, T1), ("^", T1, g, T1)]
            out += [("L", T0, addrk + B.KM, 0), ("+", E0, h, E0), ("+", E0, E0, T1), ("+", E0, E0, wreg), ("+", E0, E0, T0)]
            sigma(out, h, a, (2, 13, 22), 0)
            out += [("^", PN, a, b), ("&", T0, PN, P), ("^", T0, T0, b), ("+", T1, h, T0)]
            out += [("+", h, d, E0), ("+", d, E0, T1)]
            return [d, a, b, c, h, e, f, g], 1 - pi

        body = []
        st, pi = list(ST), 0
        stl, pil = list(st), pi
        for j, wr in enumerate((WC0, WC1, W0, W1)):
            stl, pil = rnd(body, stl, pil, wr, 10 + j)
        assert stl == st and pil == pi
        body += [("L", WN, 4, 0)]
        sigma(body, E0, WN, (7, 18, 0), 3)
        body += [("+", WC2, W0, E0), ("L", W0, 1, 0)]
        sigma(body, E0, W0, (7, 18, 0), 3)
        body += [("+", E0, WC3, E0), ("+", WC3, WN, W1), ("+", W1, W0, WC0)]
        sigma(body, W0, W2, (17, 19, 0), 10)
        body += [("+", W0, W0, E0), ("T", 16, W0, 0), ("M", WC0, W2, 0), ("L", W2, 2, 0)]
        sigma(body, E0, W2, (7, 18, 0), 3)
        body += [("+", W1, W1, E0), ("+", W2, W2, WC1)]
        sigma(body, E0, W3, (17, 19, 0), 10)
        body += [("+", W1, W1, E0), ("T", 17, W1, 0), ("M", WC1, W3, 0), ("L", W3, 3, 0)]
        sigma(body, E0, W3, (7, 18, 0), 3)
        body += [("+", W2, W2, E0), ("+", W3, W3, WC2)]
        sigma(body, E0, W0, (17, 19, 0), 10)
        body += [("+", W2, W2, E0), ("T", 18, W2, 0)]
        sigma(body, E0, W1, (17, 19, 0), 10)
        body += [("+", W3, W3, E0), ("T", 19, W3, 0)]

        ra, rb, rc, rd, re, rf, rg, rh = st

        def t1(out, dst, hr, er, fr, gr, wreg, kreg):
            sigma(out, E0, er, (6, 11, 25), 0)
            out += [("^", T1, fr, gr), ("&", T1, er, T1), ("^", T1, gr, T1)]
            out += [("+", E0, hr, E0), ("+", E0, E0, T1), ("+", E0, E0, wreg), ("+", dst, E0, kreg)]

        R5, QQ, E5, R4, E4, E3, E2, XX, YY = rh, 17, rd, 24, 25, 26, WC3, PB[0], 31
        tail = []
        t1(tail, R5, rh, re, rf, rg, WC0, 13)
        tail += [("+", E5, rd, R5)]
        t1(tail, R4, rg, E5, re, rf, WC1, 14)
        tail += [("+", E4, rc, R4)]
        t1(tail, E0, rf, E4, E5, re, W0, 16)
        tail += [("+", E3, rb, E0)]
        t1(tail, E0, re, E3, E4, E5, W1, 18)
        tail += [("+", E2, ra, E0)]
        tail += [("^", T1, E4, 23), ("&", T1, E2, T1), ("^", T1, E4, T1), ("+", XX, E5, T1), ("+", XX, XX, W2), ("+", YY, E4, W3)]
        tail += [("^", T0, ra, rb), ("^", E0, rc, 29), ("&", T0, T0, E0), ("^", T0, 29, T0), ("+", QQ, R5, T0)]
        fb = [E3, E2, ST[1], ST[0], QQ, R4, XX, YY]
        self.fin = [fb[B.PERM[k]] for k in range(8)]

        head = []
        wregs = (WC0, WC1, W0, W1, W2, W3)
        for k in range(7, -1, -1):
            if 8 + k in OFFSET:
                dst_reg = wregs[k - 2]
                head += [("+", dst_reg, self.fin[k], hregs[k - 2]), ("T", B.WM + 8 + k, dst_reg, 2)]
            else:
                if k >= 2:
                    head.append(("M", wregs[k - 2], self.fin[k], 0))
                head.append(("T", B.WM + 8 + k, self.fin[k], 2))
        y0, y1 = self.fin[0], self.fin[1]
        sigma(head, ST[4], y0, (6, 11, 25), 0)
        head += [("+", ST[4], ST[4], y1), ("+", WC3, y1, WN)]
        sigma(head, ST[0], y0, (2, 13, 22), 0)
        head += [("+", ST[0], ST[0], ST[4]), ("M", ST[1], y0, 0), ("M", ST[5], y0, 0)]
        self.flat = head + [("R", 0, 0, 0), ("R", 1, 24, 0)]
        top_pc = len(self.flat)
        self.flat += body + [("A", 0, 4, 0), ("C", 0, 1, 0), ("J", top_pc, 0, 0)] + tail
        self.instr = len(self.init) + len(self.flat)
        self.mem, self.regs = [0] * (2 * B.ROUNDS - 16), [0] * 32
        self.run(self.init)
        self.mem0, self.regs0 = list(self.mem), list(self.regs)
        self.ops, self.op_counts = self.run(self.flat)

    def run(self, recs):
        r, mem, p, flag, pc, cnt = self.regs, self.mem, [0, 0, 0], False, 0, 0
        c = Counter()
        while pc < len(recs):
            op, x, y, z = recs[pc]
            pc += 1
            cnt += 1
            c[op] += 1
            if op == "^":
                r[x] = r[y] ^ r[z]
            elif op == "&":
                r[x] = r[y] & r[z]
            elif op == "|":
                r[x] = r[y] | r[z]
            elif op == "+":
                r[x] = (r[y] + r[z]) & M32
            elif op == "r":
                r[x] = ((r[y] >> z) | (r[y] << (32 - z))) & M32
            elif op == ">":
                r[x] = r[y] >> z
            elif op == "M":
                r[x] = r[y]
            elif op == "S":
                r[x] = self.imm[y]
            elif op == "L":
                r[x] = mem[p[z] + y]
            elif op == "T":
                mem[p[z] + x] = r[y]
            elif op == "R":
                p[x] = y
            elif op == "A":
                p[x] += y
            elif op == "C":
                flag = p[x] < p[y]
            elif op == "J" and flag:
                pc = x
        return cnt, c

    def f_one(self, x):
        self.regs[:], self.mem[:] = self.regs0, self.mem0
        for k in range(8):
            self.regs[self.fin[k]] = (x >> (32 * (7 - k))) & M32
        self.run(self.flat)
        out = 0
        for k in range(8):
            out |= (self.regs[self.fin[k]] & M32) << (32 * (7 - k))
        return out


def main():
    iv2 = compress_40(B.IV, M1_WORDS)
    assert iv2 == EXPECTED_IV2, f"IV2 mismatch: {iv2}"
    pw = solve_pw(iv2)
    assert pw == EXPECTED_PW, f"PW mismatch: {pw}"
    print("1. IV_2 & 8-step inversion PW[0..7]: EXACT MATCH")

    old_r, old_net = B.REGISTERS, B._net_u
    B.REGISTERS = 922
    B._net_u = lambda G_cls=B.Gen: build_v9_net(G_cls, pw)
    em = B.BoundedEmitter()
    info_em, pol_q, _ = em.run()
    B._net_u, B.REGISTERS = old_net, old_r

    ops = Counter(op for op, _, _, _ in em.records)
    body = B._encode_body(em.records)
    slp_sha = hashlib.sha256(body).hexdigest()
    assert em.err == 0, f"Emitter errors: {em.err}"
    assert info_em[1] == 922, f"top_reg {info_em[1]} != 922"
    assert len(em.records) == 43078, f"Record count {len(em.records)} != 43078"
    assert (ops[1], ops[2], ops[3], ops[4], ops[5]) == (33713, 4713, 3589, 1063, 0), f"Ops mismatch: {ops}"
    assert len(body) == 172312, f"Body bytes {len(body)} != 172312"
    assert slp_sha == EXPECTED_SLP_SHA256, f"slp_sha256 {slp_sha} != {EXPECTED_SLP_SHA256}"
    print(
        f"2. 4-opcode B_2 kernel: {len(em.records)} instr "
        f"(XOR={ops[1]}, AND={ops[2]}, OR={ops[3]}, ANDN={ops[4]}, MOV={ops[5]}), "
        f"top_reg={info_em[1]}, body={len(body)} B, slp_sha256={slp_sha[:16]}... EXACT MATCH"
    )

    rng = random.Random(20261217)
    xs_256 = [0, (1 << 256) - 1] + [rng.getrandbits(256) for _ in range(254)]
    lane_words = eval_slp_256_lanes(em.records, em.oneg, 922, xs_256)
    for idx, (xv, ew) in enumerate(zip(xs_256, lane_words)):
        got = digest_of_enc_v9(iv2, ew)
        exp = sha256_r40_digest(message_v9(pw, xv))
        assert got == exp, f"Lane {idx} mismatch!"
    print("3. 256/256 bit-sliced SLP lane replay vs 3-block SHA-256 R40: PASS")

    rp = RecProg32(pw)
    c = rp.op_counts
    assert rp.instr == 326 and len(rp.init) == 71 and len(rp.flat) == 255
    assert rp.ops == 1060
    assert (c["^"], c["&"], c["|"], c["+"], c["r"], c[">"], c["M"], c["L"], c["T"], c["R"], c["A"], c["C"], c["J"]) == (
        313, 54, 0, 269, 258, 48, 18, 48, 32, 2, 6, 6, 6
    ), f"RecProg32 op counts mismatch: {c}"
    for idx, xv in enumerate(xs_256[:20]):
        fv = rp.f_one(xv)
        got = digest_of_enc_v9(iv2, B.words_of(fv))
        exp = sha256_r40_digest(message_v9(pw, xv))
        assert got == exp, f"RecProg32 sample {idx} mismatch!"
    print(
        f"4. RecProg32: {rp.instr} records ({len(rp.init)} init, {len(rp.flat)} per-lane), "
        f"{rp.ops} ops/lane, 20/20 bit-exact replay vs 3-block SHA-256 R40: PASS"
    )
    print("ALL VERIFICATION CHECKS PASSED.")


if __name__ == "__main__":
    main()
