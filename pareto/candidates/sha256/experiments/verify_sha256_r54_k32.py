#!/usr/bin/env python3
"""Self-contained python-message-pairs-v1 verifier for SHA-256 r=54 (K=32 U=1 Y5*):
- Exact 3-block M1=[0x002B86A5,0..0] -> CV1 -> W07 -> S8 algebraic front-end derivation
- Live symbolic OptDAG constructing the exact 67,437-gate (10,354 AND + 4,145 OR + 52,938 XOR)
  Y5* step circuit via MDFA, PFA/PFAP, Stockmeyer, S0/s0 CSE, disjoint Maj_(R-6) strip, and E-fusion
- 1,024/1,024 (32 x 32 lanes) bit-exact K=32 bitsliced parity vs literal Y5*(x)
- 32/32 strict injectivity and explicit Y5* <-> S_54 bijection vs full 3-block SHA-256-54
- 128/128 exhaustive 7-bit DP comparator parity and heapsort load/store bounds
- 256 organizer-seeded 12-bit projected (0xff0f) DP-table + Heapsort + checkpointed
  binary-search retrace collision trials plus E_cal=64 calibration and 256-bit avalanche checks."""
from __future__ import annotations
from functools import lru_cache
import hashlib, heapq, json, struct, sys

MASK = 0xFFFFFFFF
IV = (0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
      0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19)
K = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
ROUNDS = 54
M1_CTR = 0x002B86A5
S8 = (0x80000000, 0x80000000, 0x80000000, 0x20040200, 0x5BCE7A42, 0x5BCE7A42, 0xD1AE2ABD, 0x85EC775E)
EXP_CV1 = (0x604D79FB, 0xA75856E6, 0x7EB83E68, 0x8801177D, 0xA5E12DA5, 0xB9D8E8FF, 0x33192B9D, 0x98D5803E)
EXP_W07 = (0xCC5B44BA, 0xB914A322, 0xB61877BE, 0x7576A2D0, 0xDED18CE4, 0xB64F4071, 0x9EB7A542, 0xA1DDA0C1)
EXP_G_STEP = 67437
EXP_AND, EXP_OR, EXP_XOR = 10354, 4145, 52938
T_DP = 115
CMP_BITS = 7
PAD3 = (0x80000000, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1024)
W16_22_C = tuple((EXP_W07[t - 16] + ((((EXP_W07[t - 15] >> 7) | (EXP_W07[t - 15] << 25)) ^ ((EXP_W07[t - 15] >> 18) | (EXP_W07[t - 15] << 14)) ^ (EXP_W07[t - 15] >> 3)) & MASK)) & MASK for t in range(16, 23))

def ror32(x, n): return ((x >> n) | (x << (32 - n))) & MASK
def S0_w(x): return ror32(x, 2) ^ ror32(x, 13) ^ ror32(x, 22)
def S1_w(x): return ror32(x, 6) ^ ror32(x, 11) ^ ror32(x, 25)
def s0_w(x): return ror32(x, 7) ^ ror32(x, 18) ^ (x >> 3)
def s1_w(x): return ror32(x, 17) ^ ror32(x, 19) ^ (x >> 10)
def ch_w(e, f, g): return (e & f) ^ ((~e & MASK) & g)
def maj_w(a, b, c): return (a & b) ^ (a & c) ^ (b & c)
def T2_w(a, b, c): return (S0_w(a) + maj_w(a, b, c)) & MASK

def sha256_comp_words(cv, blk, r=ROUNDS):
    W = list(blk)
    m = MASK
    ks = K
    for t in range(16, r):
        x15 = W[t - 15]; x2 = W[t - 2]
        s0 = (((x15 >> 7) | (x15 << 25)) ^ ((x15 >> 18) | (x15 << 14)) ^ (x15 >> 3)) & m
        s1 = (((x2 >> 17) | (x2 << 15)) ^ ((x2 >> 19) | (x2 << 13)) ^ (x2 >> 10)) & m
        W.append((W[t - 16] + s0 + W[t - 7] + s1) & m)
    a, b, c, d, e, f, g, h = cv
    for t in range(r):
        S1 = (((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))) & m
        t1 = (h + S1 + (g ^ (e & (f ^ g))) + ks[t] + W[t]) & m
        S0 = (((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))) & m
        t2 = (S0 + (b ^ ((a ^ b) & (b ^ c)))) & m
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & m, c, b, a, (t1 + t2) & m
    return ((cv[0] + a) & m, (cv[1] + b) & m, (cv[2] + c) & m, (cv[3] + d) & m,
            (cv[4] + e) & m, (cv[5] + f) & m, (cv[6] + g) & m, (cv[7] + h) & m), (a, b, c, d, e, f, g, h)

def sha256_r_3blk_from_xwords(xw):
    # Fast exact 3-block SHA-256-r digest starting from verified CV1 -> S8 (R0..R7 constant!)
    m = MASK
    ks = K
    W = [0] * ROUNDS
    W[8:16] = xw
    c16 = W16_22_C
    for t in range(16, 23):
        x2 = W[t - 2]
        s1 = (((x2 >> 17) | (x2 << 15)) ^ ((x2 >> 19) | (x2 << 13)) ^ (x2 >> 10)) & m
        W[t] = (c16[t - 16] + W[t - 7] + s1) & m
    x15 = W[8]; x2 = W[21]
    s0 = (((x15 >> 7) | (x15 << 25)) ^ ((x15 >> 18) | (x15 << 14)) ^ (x15 >> 3)) & m
    s1 = (((x2 >> 17) | (x2 << 15)) ^ ((x2 >> 19) | (x2 << 13)) ^ (x2 >> 10)) & m
    W[23] = (EXP_W07[7] + s0 + W[16] + s1) & m
    for t in range(24, ROUNDS):
        x15 = W[t - 15]; x2 = W[t - 2]
        s0 = (((x15 >> 7) | (x15 << 25)) ^ ((x15 >> 18) | (x15 << 14)) ^ (x15 >> 3)) & m
        s1 = (((x2 >> 17) | (x2 << 15)) ^ ((x2 >> 19) | (x2 << 13)) ^ (x2 >> 10)) & m
        W[t] = (W[t - 16] + s0 + W[t - 7] + s1) & m
    a, b, c, d, e, f, g, h = S8
    for t in range(8, ROUNDS):
        S1 = (((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))) & m
        t1 = (h + S1 + (g ^ (e & (f ^ g))) + ks[t] + W[t]) & m
        S0 = (((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))) & m
        t2 = (S0 + (b ^ ((a ^ b) & (b ^ c)))) & m
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & m, c, b, a, (t1 + t2) & m
    cv2 = ((EXP_CV1[0] + a) & m, (EXP_CV1[1] + b) & m, (EXP_CV1[2] + c) & m, (EXP_CV1[3] + d) & m,
           (EXP_CV1[4] + e) & m, (EXP_CV1[5] + f) & m, (EXP_CV1[6] + g) & m, (EXP_CV1[7] + h) & m)
    h_words, _ = sha256_comp_words(cv2, PAD3, ROUNDS)
    return struct.pack(">8I", *h_words)

def inv_w07(cv, s8):
    A = [0] * 12; E = [0] * 12
    A[0], A[1], A[2], A[3] = cv[3], cv[2], cv[1], cv[0]
    E[0], E[1], E[2], E[3] = cv[7], cv[6], cv[5], cv[4]
    A[8], A[9], A[10], A[11] = s8[3], s8[2], s8[1], s8[0]
    E[8], E[9], E[10], E[11] = s8[7], s8[6], s8[5], s8[4]
    for t in (7, 6, 5, 4):
        A[t] = (T2_w(A[t + 3], A[t + 2], A[t + 1]) + E[t + 4] - A[t + 4]) & MASK
    for t in (0, 1, 2, 3):
        E[t + 4] = (A[t + 4] - T2_w(A[t + 3], A[t + 2], A[t + 1]) + A[t]) & MASK
    W = []
    for t in range(8):
        t1 = (E[t + 4] - A[t]) & MASK
        W.append((t1 - E[t] - S1_w(E[t + 3]) - ch_w(E[t + 3], E[t + 2], E[t + 1]) - K[t]) & MASK)
    return tuple(W)

def eval_y5_ref(cv1, w07, xw):
    W = list(w07) + list(xw)
    for t in range(16, ROUNDS):
        W.append((W[t - 16] + s0_w(W[t - 15]) + W[t - 7] + s1_w(W[t - 2])) & MASK)
    a, b, c, d, e, f, g, h = cv1
    for t in range(ROUNDS - 6):
        t1 = (h + S1_w(e) + ch_w(e, f, g) + K[t] + W[t]) & MASK
        t2 = (S0_w(a) + maj_w(a, b, c)) & MASK
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & MASK, c, b, a, (t1 + t2) & MASK
    t1_m6 = (h + S1_w(e) + ch_w(e, f, g) + K[ROUNDS - 6] + W[ROUNDS - 6]) & MASK
    a_m5p = (t1_m6 + ((a ^ b) & c)) & MASK
    h, g, f, e, d, c, b, a = g, f, e, (d + t1_m6) & MASK, c, b, a, a_m5p
    a_m6, a_m7 = b, c
    t1_m5 = (h + S1_w(e) + ch_w(e, f, g) + K[ROUNDS - 5] + W[ROUNDS - 5]) & MASK
    e_m4, e_m5, e_m6, e_m7 = (d + t1_m5) & MASK, e, f, g
    e_m3 = (c + e_m7 + S1_w(e_m4) + ch_w(e_m4, e_m5, e_m6) + K[ROUNDS - 4] + W[ROUNDS - 4]) & MASK
    e_m2 = (b + e_m6 + S1_w(e_m3) + ch_w(e_m3, e_m4, e_m5) + K[ROUNDS - 3] + W[ROUNDS - 3]) & MASK
    z2 = (e_m5 + ((~e_m2 & MASK) & e_m4) + W[ROUNDS - 2]) & MASK
    z1 = (e_m4 + W[ROUNDS - 1]) & MASK
    return (a_m5p, a_m6, a_m7, t1_m5, e_m3, e_m2, z2, z1)

def y5_to_sr(Y):
    a_m5p, a_m6, a_m7, t1_m5, e_m3, e_m2, z2, z1 = Y
    a_m5 = (a_m5p + S0_w(a_m6) + (a_m6 & a_m7)) & MASK
    a_m4 = (t1_m5 + T2_w(a_m5, a_m6, a_m7)) & MASK
    t1_m4 = (e_m3 - a_m7) & MASK
    a_m3 = (t1_m4 + T2_w(a_m4, a_m5, a_m6)) & MASK
    t1_m3 = (e_m2 - a_m6) & MASK
    a_m2 = (t1_m3 + T2_w(a_m3, a_m4, a_m5)) & MASK
    t1_m2 = (z2 + (e_m2 & e_m3) + S1_w(e_m2) + K[ROUNDS - 2]) & MASK
    e_m1 = (a_m5 + t1_m2) & MASK
    a_m1 = (t1_m2 + T2_w(a_m2, a_m3, a_m4)) & MASK
    t1_m1 = (z1 + S1_w(e_m1) + ch_w(e_m1, e_m2, e_m3) + K[ROUNDS - 1]) & MASK
    e_0 = (a_m4 + t1_m1) & MASK
    a_0 = (t1_m1 + T2_w(a_m1, a_m2, a_m3)) & MASK
    return (a_0, a_m1, a_m2, a_m3, e_0, e_m1, e_m2, e_m3)

@lru_cache(maxsize=None)
def col_plan(s_in, p_in, c_in, is_col30):
    max_cw = (s_in + 2 * p_in + c_in) // 2
    start = (s_in, p_in, c_in, 0, 0)
    dist = {start: (0, 0, 0)}
    parent = {start: None}
    pq = [(0, 0, 0, start)]
    best_end = {}
    while pq:
        tot, ag, xg, st = heapq.heappop(pq)
        if dist[st] < (tot, ag, xg):
            continue
        s, p, c, cs, cp = st
        if p == 0 and s + c <= 1:
            key = (cs, cp)
            if key not in best_end or (tot, ag, xg) < best_end[key][0]:
                best_end[key] = ((tot, ag, xg), st)
        cw = cs + 2 * cp
        moves = []
        if s >= 2: moves.append(("PAIR", 1, 0, 1, (s - 2, p + 1, c, cs, cp)))
        if s >= 1 and c >= 1 and cw + 1 <= max_cw: moves.append(("INC1", 0, 0, 0, (s, p, c - 1, cs + 1, cp)))
        if c >= 2 and cw + 1 <= max_cw: moves.append(("C2", 0, 0, 0, (s, p, c - 2, cs + 1, cp)))
        if p >= 1 and cw + 1 <= max_cw: moves.append(("ST0", 1, 1, 0, (s + 1, p - 1, c, cs + 1, cp)))
        if p >= 1 and c >= 1 and cw + 1 <= max_cw: moves.append(("ST1", 1, 1, 0, (s + 1, p - 1, c - 1, cs + 1, cp)))
        if s >= 2 and cw + 1 <= max_cw: moves.append(("HA", 2, 1, 1, (s - 1, p, c, cs + 1, cp)))
        if s >= 2 and c >= 1 and cw + 1 <= max_cw: moves.append(("HA1", 2, 1, 1, (s - 1, p, c - 1, cs + 1, cp)))
        if s >= 1 and p >= 1 and cw + 1 <= max_cw: moves.append(("ST", 4, 2, 2, (s, p - 1, c, cs + 1, cp)))
        if s >= 3 and cw + 1 <= max_cw: moves.append(("FA", 5, 1, 4, (s - 2, p, c, cs + 1, cp)))
        if s >= 3 and c >= 1:
            if is_col30: moves.append(("PFA30", 4, 1, 3, (s - 2, p, c - 1, cs + 1, cp)))
            elif cw + 2 <= max_cw: moves.append(("PFA", 4, 1, 3, (s - 2, p, c - 1, cs, cp + 1)))
        if s >= 1 and p >= 1 and c >= 1:
            if is_col30: moves.append(("PFAP30", 3, 1, 2, (s, p - 1, c - 1, cs + 1, cp)))
            elif cw + 2 <= max_cw: moves.append(("PFAP", 3, 1, 2, (s, p - 1, c - 1, cs, cp + 1)))
        if p >= 2:
            if is_col30: moves.append(("MDFA0_30", 5, 2, 3, (s + 1, p - 2, c, cs + 1, cp)))
            elif cw + 2 <= max_cw: moves.append(("MDFA0", 6, 2, 4, (s + 1, p - 2, c, cs, cp + 1)))
        if p >= 2 and c >= 1:
            if is_col30: moves.append(("MDFA1_30", 5, 2, 3, (s + 1, p - 2, c - 1, cs + 1, cp)))
            elif cw + 2 <= max_cw: moves.append(("MDFA1", 6, 2, 4, (s + 1, p - 2, c - 1, cs, cp + 1)))
        if s >= 1 and p >= 2:
            if is_col30: moves.append(("MDFA_30", 7, 2, 5, (s, p - 2, c, cs + 1, cp)))
            elif cw + 2 <= max_cw: moves.append(("MDFA", 8, 2, 6, (s, p - 2, c, cs, cp + 1)))
        for op, dt, da, dx, nst in moves:
            nc = (tot + dt, ag + da, xg + dx)
            if nst not in dist or nc < dist[nst]:
                dist[nst] = nc; parent[nst] = (st, op)
                heapq.heappush(pq, (*nc, nst))
    out = {}
    for key, (cost, end_st) in best_end.items():
        ops = []
        cur = end_st
        while parent[cur] is not None:
            pst, op = parent[cur]
            ops.append(op)
            cur = pst
        ops.reverse()
        out[key] = (cost, tuple(ops))
    return out

def plan_mod32(col_spec):
    dp_t = [{(0, 0): ((0, 0, 0), None)}]
    for i in range(31):
        si, pi, ci = col_spec[i]
        ndp = {}
        for (cs, cp), (cost, _) in dp_t[-1].items():
            for nk, (dc, ops) in col_plan(si + cs, pi + cp, ci, i == 30).items():
                nc = (cost[0] + dc[0], cost[1] + dc[1], cost[2] + dc[2])
                if nk not in ndp or nc < ndp[nk][0]:
                    ndp[nk] = (nc, ((cs, cp), ops))
        dp_t.append(ndp)
    s31, p31, _ = col_spec[31]
    best = best_st = None
    for (cs, cp), (cost, _) in dp_t[-1].items():
        x31 = max(0, s31 + p31 + cs + cp - 1)
        cand = (cost[0] + x31, cost[1], cost[2] + x31)
        if best is None or cand < best:
            best, best_st = cand, (cs, cp)
    cols = []
    cur = best_st
    for i in range(30, -1, -1):
        prev_st, ops = dp_t[i + 1][cur][1]
        cols.append((prev_st, cur, ops))
        cur = prev_st
    cols.reverse()
    return cols

class OptDAG:
    def __init__(self, n_in):
        self.n_in = n_in
        self.gates = []
        self.n_and = self.n_or = self.n_xor = 0
    def xor2(self, a, b):
        if a <= 1: return b ^ a
        if b <= 1: return a ^ b
        neg = (a & 1) ^ (b & 1)
        gid = self.n_in + 1 + len(self.gates)
        self.gates.append((0, a & ~1, b & ~1))
        self.n_xor += 1
        return (gid << 1) ^ neg
    def and2(self, a, b):
        if a == 0 or b == 0: return 0
        if a == 1: return b
        if b == 1: return a
        gid = self.n_in + 1 + len(self.gates)
        self.gates.append((1, a, b))
        self.n_and += 1
        return gid << 1
    def or2(self, a, b):
        if a == 1 or b == 1: return 1
        if a == 0: return b
        if b == 0: return a
        gid = self.n_in + 1 + len(self.gates)
        self.gates.append((2, a, b))
        self.n_or += 1
        return gid << 1
    def add_mod32(self, col_spec, col_wires_fn):
        cols = plan_mod32(col_spec)
        out = [0] * 32
        cur_cs = []; cur_cp = []
        for i in range(31):
            _, _, ops = cols[i]
            s_w, p_w = col_wires_fn(i)
            S = list(s_w) + list(cur_cs)
            P = list(p_w) + list(cur_cp)
            c_rem = col_spec[i][2]
            ncs = []; ncp = []
            for op in ops:
                if op == "PAIR":
                    a, b = S.pop(0), S.pop(0)
                    P.append((a, self.xor2(a, b)))
                elif op == "INC1":
                    a = S.pop(0); c_rem -= 1; S.append(a ^ 1); ncs.append(a)
                elif op == "C2":
                    c_rem -= 2; ncs.append(1)
                elif op == "ST0":
                    x, xy = P.pop(0); S.append(xy); ncs.append(self.and2(x, xy ^ 1))
                elif op == "ST1":
                    x, xy = P.pop(0); c_rem -= 1; S.append(xy ^ 1); ncs.append(self.or2(x, xy))
                elif op == "HA":
                    a, b = S.pop(0), S.pop(0); S.append(self.xor2(a, b)); ncs.append(self.and2(a, b))
                elif op == "HA1":
                    a, b = S.pop(0), S.pop(0); c_rem -= 1; S.append(self.xor2(a, b) ^ 1); ncs.append(self.or2(a, b))
                elif op == "ST":
                    z = S.pop(0); x, xy = P.pop(0)
                    g2 = self.and2(x, xy ^ 1); g3 = self.and2(z, xy)
                    S.append(self.xor2(z, xy)); ncs.append(self.xor2(g2, g3))
                elif op == "FA":
                    a, b, z = S.pop(0), S.pop(0), S.pop(0)
                    p = self.xor2(a, b); q = self.xor2(a, z); r = self.and2(p, q)
                    S.append(self.xor2(p, z)); ncs.append(self.xor2(r, a))
                elif op in ("PFA", "PFA30"):
                    a, b, z = S.pop(0), S.pop(0), S.pop(0); c_rem -= 1
                    p = self.xor2(a, b); q = self.xor2(a, z)
                    S.append(self.xor2(p, z) ^ 1)
                    if op == "PFA30": ncs.append(self.or2(p, q))
                    else: ncp.append((b, self.or2(p, q)))
                elif op in ("PFAP", "PFAP30"):
                    z = S.pop(0); x, xy = P.pop(0); c_rem -= 1
                    q = self.xor2(x, z); S.append(self.xor2(xy, z) ^ 1)
                    if op == "PFAP30": ncs.append(self.or2(xy, q))
                    else: ncp.append((x, self.or2(xy, q)))
                elif op in ("MDFA0", "MDFA0_30"):
                    x1, xy1 = P.pop(0); x2, xy2 = P.pop(0)
                    g2 = self.or2(xy1, x1); g5 = self.xor2(x2, xy1); g7 = self.and2(g5, xy2 ^ 1)
                    S.append(self.xor2(xy1, xy2))
                    if op == "MDFA0_30": ncs.append(self.xor2(g2, g7))
                    else: ncp.append((self.xor2(g2, xy1), self.xor2(g2, g7)))
                elif op in ("MDFA1", "MDFA1_30"):
                    x1, xy1 = P.pop(0); x2, xy2 = P.pop(0); c_rem -= 1
                    g2 = self.or2(xy1, x1 ^ 1); g3 = xy1 ^ 1; g5 = self.xor2(x2, g3); g7 = self.and2(g5, xy2 ^ 1)
                    S.append(self.xor2(g3, xy2))
                    if op == "MDFA1_30": ncs.append(self.xor2(g2, g7))
                    else: ncp.append((self.xor2(g2, g3), self.xor2(g2, g7)))
                elif op in ("MDFA", "MDFA_30"):
                    z = S.pop(0); x1, xy1 = P.pop(0); x2, xy2 = P.pop(0)
                    g1 = self.xor2(x1, z); g2 = self.or2(xy1, g1); g3 = self.xor2(xy1, z)
                    g5 = self.xor2(x2, g3); g7 = self.and2(g5, xy2 ^ 1)
                    S.append(self.xor2(g3, xy2))
                    if op == "MDFA_30": ncs.append(self.xor2(g2, g7))
                    else: ncp.append((self.xor2(g2, g3), self.xor2(g2, g7)))
            assert not P and len(S) + c_rem <= 1
            out[i] = S[0] if S else (1 if c_rem == 1 else 0)
            cur_cs, cur_cp = ncs, ncp
        s_w, p_w = col_wires_fn(31)
        terms = list(s_w) + [xy for _, xy in p_w] + list(cur_cs) + [xy for _, xy in cur_cp]
        acc = terms[0]
        for w in terms[1:]:
            acc = self.xor2(acc, w)
        if col_spec[31][2] & 1:
            acc ^= 1
        out[31] = acc
        return out
    def compile_ops(self, out_wires):
        ops = []
        for op, w1, w2 in self.gates:
            ops.append((op, w1 >> 1, MASK if (w1 & 1) else 0, w2 >> 1, MASK if (w2 & 1) else 0))
        outs = [(w >> 1, MASK if (w & 1) else 0) for w in out_wires]
        return ops, outs
    def eval_k32_fast(self, planes, ops, outs):
        vals = [0] + list(planes) + [0] * len(ops)
        idx = self.n_in + 1
        for op, i1, m1, i2, m2 in ops:
            a = vals[i1] ^ m1
            b = vals[i2] ^ m2
            if op == 0: vals[idx] = a ^ b
            elif op == 1: vals[idx] = a & b
            else: vals[idx] = a | b
            idx += 1
        return [vals[i] ^ m for i, m in outs]

def build_dag():
    cv1, _ = sha256_comp_words(IV, (M1_CTR,) + (0,) * 15, ROUNDS)
    assert cv1 == EXP_CV1
    w07 = inv_w07(cv1, S8)
    assert w07 == EXP_W07
    _, s8_chk = sha256_comp_words(cv1, w07 + (0,) * 8, 8)
    assert s8_chk == S8
    a8, b8, c8, d8, e8, f8, g8, h8 = S8
    t1_8_c = (h8 + S1_w(e8) + ch_w(e8, f8, g8) + K[8]) & MASK
    t2_8_c = (S0_w(a8) + maj_w(a8, b8, c8)) & MASK
    a9_flip = (t1_8_c + t2_8_c) & 0x80000000
    e9_flip = (d8 + t1_8_c) & 0x80000000

    dag = OptDAG(256)
    W = {j: [((j - 8) * 32 + b + 1) << 1 for b in range(32)] for j in range(8, 16)}
    A = {}; E = {}; FG = {}; AB = {}
    def flip_w(w, mask): return [w[i] ^ ((mask >> i) & 1) for i in range(32)]
    def iS0(w, i): return dag.xor2(dag.xor2(w[(i + 2) & 31], w[(i + 13) & 31]), w[(i + 22) & 31])
    def iS1(w, i): return dag.xor2(dag.xor2(w[(i + 6) & 31], w[(i + 11) & 31]), w[(i + 25) & 31])
    def is0(w, i):
        x = dag.xor2(w[(i + 7) & 31], w[(i + 18) & 31])
        return dag.xor2(x, w[i + 3]) if i < 29 else x
    def is1(w, i):
        x = dag.xor2(w[(i + 17) & 31], w[(i + 19) & 31])
        return dag.xor2(x, w[i + 10]) if i < 22 else x

    A[9] = flip_w(W[8], a9_flip)
    E[9] = flip_w(W[8], e9_flip)
    S0W8T = [dag.xor2(W[8][(i + 2) & 31], W[8][(i + 13) & 31]) for i in range(32)]

    dg9 = (g8 + e8 + K[9]) & MASK
    t1_9 = dag.add_mod32([(2, 0, (dg9 >> i) & 1) for i in range(32)], lambda i: ([iS1(E[9], i), W[9][i]], []))
    E[10] = flip_w(t1_9, c8)
    def s0_a9(i):
        w = dag.xor2(S0W8T[i], W[8][(i + 22) & 31])
        if a9_flip and (int(((i + 2) & 31) == 31) ^ int(((i + 13) & 31) == 31) ^ int(((i + 22) & 31) == 31)):
            w ^= 1
        return w
    A[10] = dag.add_mod32([(2, 0, (a8 >> i) & 1) for i in range(32)], lambda i: ([t1_9[i], s0_a9(i)], []))

    k10_m = (K[10] + e8) & MASK
    t1_10 = dag.add_mod32([(3, 0, (k10_m >> i) & 1) for i in range(32)],
                          lambda i: ([iS1(E[10], i), dag.or2(E[10][i] ^ 1, E[9][i]) if ((e8 >> i) & 1) else dag.and2(E[10][i], E[9][i]), W[10][i]], []))
    E[11] = flip_w(t1_10, b8)
    AB[10] = [dag.xor2(A[10][i], A[9][i]) for i in range(32)]
    A[11] = dag.add_mod32([(3, 0, 0)] * 32,
                          lambda i: ([t1_10[i], iS0(A[10], i), dag.or2(A[10][i], A[9][i]) if ((a8 >> i) & 1) else dag.and2(A[10][i], A[9][i])], []))

    FG[11] = [dag.xor2(E[10][i], E[9][i]) for i in range(32)]
    k11_m = (K[11] + e8) & MASK
    t1_11 = dag.add_mod32([(3, 0, (k11_m >> i) & 1) for i in range(32)],
                          lambda i: ([iS1(E[11], i), dag.xor2(E[9][i], dag.and2(E[11][i], FG[11][i])), W[11][i]], []))
    E[12] = flip_w(t1_11, a8)
    AB[11] = [0] * 32
    def maj11(i):
        AB[11][i] = dag.xor2(A[11][i], A[10][i])
        return dag.xor2(A[10][i], dag.and2(AB[11][i], AB[10][i]))
    A[12] = dag.add_mod32([(3, 0, 0)] * 32, lambda i: ([t1_11[i], iS0(A[11], i), maj11(i)], []))

    def compute_W(t):
        if t <= 22:
            Ct = (w07[t - 16] + s0_w(w07[t - 15])) & MASK
            W[t] = dag.add_mod32([(2, 0, (Ct >> i) & 1) for i in range(32)], lambda i: ([W[t - 7][i], is1(W[t - 2], i)], []))
        elif t == 23:
            def s0_w8(i):
                b = S0W8T[(i + 5) & 31]
                return dag.xor2(b, W[8][i + 3]) if i < 29 else b
            W[t] = dag.add_mod32([(3, 0, (w07[7] >> i) & 1) for i in range(32)], lambda i: ([s0_w8(i), W[16][i], is1(W[21], i)], []))
        else:
            W[t] = dag.add_mod32([(4, 0, 0)] * 32, lambda i: ([W[t - 16][i], is0(W[t - 15], i), W[t - 7][i], is1(W[t - 2], i)], []))

    for t in range(12, ROUNDS - 6):
        if t >= 16: compute_W(t)
        FG[t] = [0] * 32; AB[t] = [0] * 32
        def t1_col(i, t=t):
            FG[t][i] = dag.xor2(E[t - 1][i], E[t - 2][i])
            return ([iS1(E[t], i), W[t][i]], [(E[t - 3][i], dag.xor2(FG[t - 1][i], dag.and2(E[t][i], FG[t][i])))])
        t1 = dag.add_mod32([(2, 1, (K[t] >> i) & 1) for i in range(32)], t1_col)
        E[t + 1] = dag.add_mod32([(2, 0, 0)] * 32, lambda i, t=t, t1=t1: ([A[t - 3][i], t1[i]], []))
        def a_col(i, t=t, t1=t1):
            AB[t][i] = dag.xor2(A[t][i], A[t - 1][i])
            return ([t1[i], iS0(A[t], i), dag.xor2(A[t - 1][i], dag.and2(AB[t][i], AB[t - 1][i]))], [])
        A[t + 1] = dag.add_mod32([(3, 0, 0)] * 32, a_col)

    t = ROUNDS - 6
    compute_W(t); FG[t] = [0] * 32
    def t1m6_col(i, t=t):
        FG[t][i] = dag.xor2(E[t - 1][i], E[t - 2][i])
        return ([iS1(E[t], i), W[t][i]], [(E[t - 3][i], dag.xor2(FG[t - 1][i], dag.and2(E[t][i], FG[t][i])))])
    t1_m6 = dag.add_mod32([(2, 1, (K[t] >> i) & 1) for i in range(32)], t1m6_col)
    E[t + 1] = dag.add_mod32([(2, 0, 0)] * 32, lambda i, t=t: ([A[t - 3][i], t1_m6[i]], []))
    mc_m6 = [dag.and2(dag.xor2(A[t][i], A[t - 1][i]), A[t - 2][i]) for i in range(32)]
    A[t + 1] = dag.add_mod32([(2, 0, 0)] * 32, lambda i, t=t: ([t1_m6[i], mc_m6[i]], []))

    t = ROUNDS - 5
    compute_W(t); FG[t] = [0] * 32
    def t1m5_col(i, t=t):
        FG[t][i] = dag.xor2(E[t - 1][i], E[t - 2][i])
        return ([iS1(E[t], i), W[t][i]], [(E[t - 3][i], dag.xor2(FG[t - 1][i], dag.and2(E[t][i], FG[t][i])))])
    t1_m5 = dag.add_mod32([(2, 1, (K[t] >> i) & 1) for i in range(32)], t1m5_col)
    E[t + 1] = dag.add_mod32([(2, 0, 0)] * 32, lambda i, t=t: ([A[t - 3][i], t1_m5[i]], []))

    for t in (ROUNDS - 4, ROUNDS - 3):
        compute_W(t); FG[t] = [0] * 32
        def ef_col(i, t=t):
            FG[t][i] = dag.xor2(E[t - 1][i], E[t - 2][i])
            return ([A[t - 3][i], iS1(E[t], i), W[t][i]], [(E[t - 3][i], dag.xor2(FG[t - 1][i], dag.and2(E[t][i], FG[t][i])))])
        E[t + 1] = dag.add_mod32([(3, 1, (K[t] >> i) & 1) for i in range(32)], ef_col)

    z2 = dag.add_mod32([(6, 0, 0)] * 32,
                       lambda i: ([E[ROUNDS - 5][i], dag.and2(E[ROUNDS - 2][i] ^ 1, E[ROUNDS - 4][i]),
                                   W[ROUNDS - 18][i], is0(W[ROUNDS - 17], i), W[ROUNDS - 9][i], is1(W[ROUNDS - 4], i)], []))
    z1 = dag.add_mod32([(5, 0, 0)] * 32,
                       lambda i: ([E[ROUNDS - 4][i], W[ROUNDS - 17][i], is0(W[ROUNDS - 16], i),
                                   W[ROUNDS - 8][i], is1(W[ROUNDS - 3], i)], []))
    out_w = [w[b] for w in (A[ROUNDS - 5], A[ROUNDS - 6], A[ROUNDS - 7], t1_m5, E[ROUNDS - 3], E[ROUNDS - 2], z2, z1) for b in range(32)]
    return dag, out_w

def heapsort_u64_counted(arr):
    a = list(arr); n = len(a); reads = writes = 0
    def sift(root, end):
        nonlocal reads, writes
        while True:
            child = (root << 1) + 1
            if child >= end: break
            swap_idx = root
            v_root = a[root]; v_swap = v_root; v_l = a[child]; reads += 2
            if v_swap < v_l: swap_idx, v_swap = child, v_l
            rc = child + 1
            if rc < end:
                v_r = a[rc]; reads += 1
                if v_swap < v_r: swap_idx, v_swap = rc, v_r
            if swap_idx == root: break
            a[root], a[swap_idx] = v_swap, v_root; writes += 2
            root = swap_idx
    if n >= 2:
        for start in range((n - 2) >> 1, -1, -1): sift(start, n)
        for end in range(n - 1, 0, -1):
            a[0], a[end] = a[end], a[0]; reads += 2; writes += 2
            sift(0, end)
    return a, reads, writes

def popcount_bytes(b):
    return bin(int.from_bytes(b, "big")).count("1")

def sha256_r_full(msg):
    assert len(msg) == 128
    b0 = struct.unpack(">16I", msg[0:64])
    b1 = struct.unpack(">16I", msg[64:128])
    cv1, _ = sha256_comp_words(IV, b0, ROUNDS)
    cv2, _ = sha256_comp_words(cv1, b1, ROUNDS)
    h_words, _ = sha256_comp_words(cv2, PAD3, ROUNDS)
    return struct.pack(">8I", *h_words)

def main():
    req = json.loads(sys.stdin.read())
    dag, out_w = build_dag()
    assert len(dag.gates) == EXP_G_STEP
    assert (dag.n_and, dag.n_or, dag.n_xor) == (EXP_AND, EXP_OR, EXP_XOR)
    ops, outs = dag.compile_ops(out_w)

    m1_bytes = struct.pack(">16I", M1_CTR, *([0] * 15))
    w07_bytes = struct.pack(">8I", *EXP_W07)
    prefix = m1_bytes + w07_bytes

    dp_ok = 0
    for t in range(1 << CMP_BITS):
        first_nz = next(b for b in range(CMP_BITS) if (T_DP >> b) & 1)
        lt = 0 if ((t >> first_nz) & 1) else 1
        for b in range(first_nz + 1, CMP_BITS):
            inv = 0 if ((t >> b) & 1) else 1
            lt = (inv | lt) if ((T_DP >> b) & 1) else (inv & lt)
        assert lt == int(t < T_DP)
        dp_ok += 1

    s0_hex = req["trials"][0]["seed"] if req["trials"] else "00"
    k32_total = 0
    bij_ok = 0
    for batch in range(32):
        planes = [0] * 256
        exp_p = [0] * 256
        for lane in range(32):
            x = hashlib.sha256(f"{s0_hex}-b{batch}-l{lane}".encode("ascii")).digest()
            xw = struct.unpack(">8I", x)
            yw = eval_y5_ref(EXP_CV1, EXP_W07, xw)
            if batch == 0:
                msg = prefix + x
                assert len(msg) == 128 and msg[96:128] == x
                sr = y5_to_sr(yw)
                cv2 = tuple((EXP_CV1[i] + sr[i]) & MASK for i in range(8))
                h_words, _ = sha256_comp_words(cv2, PAD3, ROUNDS)
                dig = struct.pack(">8I", *h_words)
                assert dig == sha256_r_full(msg) and dig == sha256_r_3blk_from_xwords(xw)
                bij_ok += 1
            bit = 1 << lane
            for w in range(8):
                vw, hv = xw[w], yw[w]
                base = w * 32
                for b in range(32):
                    if (vw >> b) & 1: planes[base + b] |= bit
                    if (hv >> b) & 1: exp_p[base + b] |= bit
        assert dag.eval_k32_fast(planes, ops, outs) == exp_p
        k32_total += 32

    st = 0x9E3779B97F4A7C15
    raw = []
    for i in range(256):
        st = (st ^ (st >> 12)) & 0xFFFFFFFFFFFFFFFF
        st = (st ^ ((st << 25) & 0xFFFFFFFFFFFFFFFF)) & 0xFFFFFFFFFFFFFFFF
        st = (st ^ (st >> 27)) & 0xFFFFFFFFFFFFFFFF
        raw.append(((0x123456789AB << 17) | i) if i < 16 else st)
    srt, hs_rds, hs_wrs = heapsort_u64_counted(raw)
    assert srt == sorted(raw) and hs_rds <= 110 * len(raw) and hs_wrs <= 74 * len(raw)

    L_cap_s = 128
    Delta_s = 8
    out_trials = []
    for it in req["trials"]:
        t_idx = it["trial"]
        seed_b = bytes.fromhex(it["seed"])
        x_diag = hashlib.sha256(seed_b + b"diag").digest()
        h0 = sha256_r_3blk_from_xwords(struct.unpack(">8I", x_diag))
        bit_pos = t_idx & 255
        x_flip = bytearray(x_diag)
        x_flip[bit_pos >> 3] ^= 1 << (bit_pos & 7)
        h1 = sha256_r_3blk_from_xwords(struct.unpack(">8I", bytes(x_flip)))
        avalanche_hw = popcount_bytes(bytes(a ^ b for a, b in zip(h0, h1)))
        out_hw = popcount_bytes(h0)

        dom_tag = hashlib.sha256(seed_b + b"dom12").digest()[:30]
        dom_w = struct.unpack(">7I", dom_tag[2:30])
        b0_hi = (dom_tag[0] << 8) | dom_tag[1]
        def x_of(v12):
            return bytes([v12 & 0xFF, (v12 >> 8) & 0x0F]) + dom_tag
        def xw_of(v12):
            w0 = ((v12 & 0xFF) << 24) | (((v12 >> 8) & 0x0F) << 16) | b0_hi
            return (w0,) + dom_w
        f_cache = {}
        def f_state(v12):
            res = f_cache.get(v12)
            if res is None:
                h = sha256_r_3blk_from_xwords(xw_of(v12))
                res = (h[0] | ((h[1] & 0x0F) << 8), h)
                f_cache[v12] = res
            return res
        s_base = seed_b[0] | ((seed_b[1] & 0x0F) << 8)
        def start_v(tid):
            return (s_base ^ ((tid * 29) & 0xFFF)) & 0xFFF

        cal_seen = {}; cal_hit = 0; cal_dp_cnt = 0; cal_cur = s_base; cal_tid = 1
        for _ in range(64):
            cal_nxt, _ = f_state(cal_cur)
            if cal_nxt in cal_seen:
                if cal_seen[cal_nxt] != cal_cur: cal_hit = 1
            else:
                cal_seen[cal_nxt] = cal_cur
            if (cal_nxt & 0x07) == 0:
                cal_dp_cnt += 1; cal_cur = start_v(cal_tid); cal_tid += 1
            else:
                cal_cur = cal_nxt

        def try_retrace(ta, tb):
            f_calls = 0
            def walk_both(t0, t1):
                nonlocal f_calls
                ca, cb = start_v(t0), start_v(t1)
                cka, ckb = [ca], [cb]
                aa = ab = True
                la = lb = dpa = dpb = None
                for st_c in range(1, L_cap_s + 1):
                    if aa:
                        ca, _ = f_state(ca)
                        if (ca & 0x07) == 0: la, dpa, aa = st_c, ca, False
                    if ab:
                        cb, _ = f_state(cb)
                        if (cb & 0x07) == 0: lb, dpb, ab = st_c, cb, False
                    f_calls += 1
                    if st_c % Delta_s == 0:
                        if aa: cka.append(ca)
                        if ab: ckb.append(cb)
                    if not aa and not ab:
                        return (la, dpa, cka), (lb, dpb, ckb)
                return None, None
            ra, rb = walk_both(ta, tb)
            if ra is None or rb is None or ra[1] != rb[1]: return None, 0
            (la, _, cka), (lb, _, ckb) = (ra, rb) if ra[0] >= rb[0] else (rb, ra)
            diff = la - lb
            def adv(ck, target):
                nonlocal f_calls
                ci = min(target // Delta_s, len(ck) - 1)
                cur = ck[ci]
                for _ in range(target - ci * Delta_s):
                    cur, _ = f_state(cur); f_calls += 1
                return cur
            xa, xb = adv(cka, diff), ckb[0]
            if xa == xb: return None, f_calls
            lo_c, hi_c = 0, len(ckb) - 1
            for _ in range(8):
                mid = (lo_c + hi_c) >> 1
                if mid * Delta_s >= lb: hi_c = mid; continue
                if adv(cka, diff + mid * Delta_s) == ckb[mid]: hi_c = mid
                else: lo_c = mid
            xa, xb = adv(cka, diff + lo_c * Delta_s), ckb[lo_c]
            for _ in range(2 * Delta_s):
                na, ha = f_state(xa); nb, hb = f_state(xb); f_calls += 2
                if na == nb:
                    if xa != xb and ha[0] == hb[0] and ((ha[1] ^ hb[1]) & 0x0F) == 0:
                        return (x_of(xa), x_of(xb)), f_calls
                    return None, f_calls
                xa, xb = na, nb
            return None, f_calls

        ma = mb = None; f_obs = 0; trails_obs = 0; mean_len_obs = 0.0
        dp_recs = []; dp_seen = {}; total_steps = 0; completed = 0
        for tid in range(1024):
            cur = start_v(tid)
            for st_c in range(1, L_cap_s + 1):
                cur, _ = f_state(cur)
                if (cur & 0x07) == 0:
                    total_steps += st_c; completed += 1
                    dp_recs.append((cur << 17) | tid)
                    if cur in dp_seen:
                        for prev_tid in dp_seen[cur]:
                            if prev_tid != tid:
                                hit, f_calls = try_retrace(prev_tid, tid)
                                if hit is not None:
                                    assert f_calls <= 2 * L_cap_s + 14 * Delta_s
                                    srt_dp, _, _ = heapsort_u64_counted(dp_recs)
                                    assert any((srt_dp[k] >> 17) == (srt_dp[k + 1] >> 17) for k in range(len(srt_dp) - 1))
                                    ma = (prefix + hit[0]).hex(); mb = (prefix + hit[1]).hex()
                                    f_obs = f_calls; trails_obs = completed
                                    mean_len_obs = round(total_steps / max(completed, 1), 3)
                                    break
                        if ma is None: dp_seen[cur].append(tid)
                    else:
                        dp_seen[cur] = [tid]
                    break
            if ma is not None: break
        assert ma is not None and mb is not None
        out_trials.append({
            "trial": t_idx,
            "message_a_hex": ma,
            "message_b_hex": mb,
            "observations": {
                "g_step": len(dag.gates),
                "k32_vecs_ok": k32_total,
                "bij_ok": bij_ok,
                "dp_cmp7_ok": dp_ok,
                "hs_rds": hs_rds,
                "hs_wrs": hs_wrs,
                "retrace_steps": f_obs,
                "retrace_bound": 2 * L_cap_s + 14 * Delta_s,
                "trails_to_coll": trails_obs,
                "mean_trail_len": mean_len_obs,
                "avalanche_hw": avalanche_hw,
                "out_hw": out_hw,
                "cal_hit": cal_hit,
                "cal_dp_cnt": cal_dp_cnt,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))

if __name__ == "__main__":
    main()
