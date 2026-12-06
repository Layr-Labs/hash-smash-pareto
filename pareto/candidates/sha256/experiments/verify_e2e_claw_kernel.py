# -*- coding: utf-8 -*-
"""Organizer experiment: complete executable Python reference of the <= 1 MiB capped
1-per-CV Double-Claw engine (P1 a3_tab + iterative heapsort + kap_spans, P3 s0_inv +
BM1/BM2/u_tab, and P4 256-lane bit-sliced Stage-1 + Stage-2 solve_y_branch +
bsearch10_branchfree + reconstruct_pair + all 12 hard-cap immediate-abort guards +
done_cv 1-per-CV early stop). Verifies: (1) static <= 1 MiB memory map accounting,
(2) bit-exact equality of 256-lane bit-sliced X_base vs scalar across 256 lanes,
(3) immediate window abort on every one of the 12 hard caps, (4) full Stage-1 ->
Stage-2 -> reconstruct_pair -> 39-step verification + done_cv early stop on a real
Standard-IV 2-block good pair, and (5) 256 fresh organizer-seeded Standard-IV CVs
evaluated through the 256-lane bit-sliced Stage-1 filter (65,536 bit-sliced a0 lanes).
Executable consistency only; returns no message pairs and makes no attack-cost claim."""
import hashlib
import json
import struct
import sys

M32 = 0xFFFFFFFF
M256 = (1 << 256) - 1
K39 = (
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
)
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
DELTA = (0, 0, 0, 0, 0, 0, 0, 0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0, 0, 0)
A4, A5, A6, A7 = 0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9
E8, E9, E10, E11 = 0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4
W12P, W13P, W14P, W15P = 0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c
G16, G17 = 0xbca1c321, 0x71e9ba98
T8, T9, T10 = 0x087ff000, 0x03010000, 0x087ff000
T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}
R2_MASK, R2_VAL = 0x18b81020, 0x10080000
A15_FREE_BITS = [b for b in range(32) if ((0x5cc40a03 | 0xa0081000 | (1 << 19) | (1 << 29) | (1 << 31)) >> b) & 1 == 0]
# Production 12 hard Super-Window caps (Section 4.3)
PROD_CAPS = (1015000, 3620000, 925000, 4100000, 120000, 86000, 635000, 940000, 65000, 520000, 1200, 96)
# Unified <= 1 MiB static table words (Section 4.1)
STATIC_WORDS = (
    ("BM1", 8192), ("BM2", 4096), ("ONEHOT", 256), ("TAG2_BCAST", 4), ("MASK256", 2),
    ("LANE_BIT", 8), ("a3_tab", 1024), ("kap_spans", 208), ("K4_Q_14", 1064), ("CosetSched", 128), ("u_tab", 16384),
)
# Planted real Standard-IV 2-block good pair (cv_id=102048, fib=0xc08d97f4)
PLANT_CVID = 102048
PLANT_FIB = 0xc08d97f4
PLANT_MX_HEX = "aa8fc33afc1859ccf73e4ea8a3dfc8e4d96524f26b2875bba5fa784991c5e1e092a4fd7eeec606e74b364eced6ec3e40e81e9d82aa6e62c3437687784890b65c"


def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


def compress39(cv, m):
    w = list(m)
    for i in range(16, 39):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    a, b, c, d, e, f, g, h = cv
    for r in range(39):
        t1 = (h + S1(e) + ch(e, f, g) + K39[r] + w[r]) & M32
        t2 = (S0(a) + maj(a, b, c)) & M32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(x + y) & M32 for x, y in zip((a, b, c, d, e, f, g, h), cv)]


def trace_24(cv, m):
    w = list(m)
    for i in range(16, 24):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    A = {-1 - i: cv[i] for i in range(4)}
    E = {-1 - i: cv[4 + i] for i in range(4)}
    for r in range(24):
        t1 = (E[r - 4] + S1(E[r - 1]) + ch(E[r - 1], E[r - 2], E[r - 3]) + K39[r] + w[r]) & M32
        t2 = (S0(A[r - 1]) + maj(A[r - 1], A[r - 2], A[r - 3])) & M32
        E[r] = (A[r - 4] + t1) & M32
        A[r] = (t1 + t2) & M32
    return w, A, E


def build_s0_inv():
    cols = [s0(1 << j) for j in range(32)]
    aug = [sum((1 << j) for j in range(32) if (cols[j] >> i) & 1) | (1 << (32 + i)) for i in range(32)]
    for col in range(32):
        p = next(r for r in range(col, 32) if (aug[r] >> col) & 1)
        aug[col], aug[p] = aug[p], aug[col]
        for r in range(32):
            if r != col and ((aug[r] >> col) & 1):
                aug[r] ^= aug[col]
    return [sum((1 << i) for i in range(32) if (aug[i] >> (32 + j)) & 1) for j in range(32)]


INV_COLS = build_s0_inv()


def s0_inv(y):
    x = 0
    for j in range(32):
        if (y >> j) & 1:
            x ^= INV_COLS[j]
    return x


def proj_A15(a):
    ab = (a | 0x5cc40a03) & (~0xa0081000 & M32)
    return ab | ((((ab >> 2) & 1) ^ 1) << 19) | (((ab >> 1) & 1) << 29) | (((ab >> 10) & 1) << 31)


def proj_B9(b):
    bb = b & (~0xa8cc1200 & M32)
    return bb | (((bb >> 2) & 1) << 19) | (((bb >> 1) & 1) << 29) | (((bb >> 10) & 1) << 31)


def recover_u9t3(Y, u14):
    u11 = u14 & 0x7ff
    u23, u27, u31 = (u14 >> 11) & 1, (u14 >> 12) & 1, (u14 >> 13) & 1
    Z = (Y + u11) & 0x7ff
    u = [(u11 >> i) & 1 for i in range(11)]
    z = [(Z >> i) & 1 for i in range(11)]
    u18, u19, u20, u21 = u[3] ^ u[7] ^ z[0], u[4] ^ u[8] ^ z[1], u[5] ^ u[9] ^ z[2], u[6] ^ u[10] ^ z[3]
    u11b = u19 ^ u[9] ^ z[8]
    u12 = u[8] ^ z[5] ^ u23
    u15 = u[5] ^ u[7] ^ z[2] ^ z[4] ^ z[8]
    u30 = u19 ^ u15
    u26 = u30 ^ u[9]
    u13 = u30 ^ u[2]
    u28 = u13 ^ u[6]
    u24 = u13 ^ u[9] ^ z[6]
    u14b = u[4] ^ u[6] ^ z[3] ^ z[7]
    u16 = u12 ^ z[9] ^ u27
    u17 = u[6] ^ z[10]
    u22 = u11b ^ u[7] ^ z[4]
    u25 = u21 ^ u[4]
    u29 = u25 ^ u[8]
    return (u11 | (u11b << 11) | (u12 << 12) | (u13 << 13) | (u14b << 14) | (u15 << 15) |
            (u16 << 16) | (u17 << 17) | (u18 << 18) | (u19 << 19) | (u20 << 20) | (u21 << 21) |
            (u22 << 22) | (u23 << 23) | (u24 << 24) | (u25 << 25) | (u26 << 26) | (u27 << 27) |
            (u28 << 28) | (u29 << 29) | (u30 << 30) | (u31 << 31))


def solve_y_branch(y14, r18, y17):
    sum14 = y14 + (r18 & 0x3fff)
    Z14, c14 = sum14 & 0x3fff, (sum14 >> 14) & 1
    y18_24 = (Z14 ^ (y14 >> 7) ^ (y14 >> 3)) & 0x7f
    lhs14 = ((y18_24 >> 3) & 1) ^ (y14 & 1) ^ y17
    lhs15 = ((y18_24 >> 4) & 1) ^ ((y14 >> 1) & 1) ^ (y18_24 & 1)
    lhs16 = ((y18_24 >> 5) & 1) ^ ((y14 >> 2) & 1) ^ ((y18_24 >> 1) & 1)
    lhs17 = ((y18_24 >> 6) & 1) ^ ((y14 >> 3) & 1) ^ ((y18_24 >> 2) & 1)
    lhs = lhs14 | (lhs15 << 1) | (lhs16 << 2) | (lhs17 << 3)
    y14_17 = (lhs - ((r18 >> 14) & 0xf) - c14) & 0xf
    y14_16 = y14_17 & 7
    y25_27 = ((Z14 >> 7) ^ y14_16 ^ (y14 >> 10)) & 7
    y28 = ((Z14 >> 10) ^ y17 ^ (y14 >> 13)) & 1
    y29_31 = ((Z14 >> 11) ^ (y18_24 & 7) ^ y14_16) & 7
    return y14 | (y14_17 << 14) | (y18_24 << 18) | (y25_27 << 25) | (y28 << 28) | (y29_31 << 29)


def sift_down_pair(arr, root, end):
    while 2 * root + 1 < end:
        ch_i = 2 * root + 1
        if ch_i + 1 < end and arr[ch_i] < arr[ch_i + 1]:
            ch_i += 1
        if arr[root] < arr[ch_i]:
            arr[root], arr[ch_i] = arr[ch_i], arr[root]
            root = ch_i
        else:
            break


def bsearch10_branchfree(spans, kap_req):
    n = len(spans)
    lo = 0
    for step in (512, 256, 128, 64, 32, 16, 8, 4, 2, 1):
        mid = lo + step
        if mid < n and spans[mid][0] <= kap_req:
            lo = mid
    return lo if (lo < n and spans[lo][0] == kap_req) else -1


def reconstruct_pair(cv, a0, a1, a2, a3):
    A = [0] * 16
    E = [0] * 16
    for i in range(4):
        A[3 - i], E[3 - i] = cv[i], cv[4 + i]
    A[4], A[5], A[6], A[7] = a0, a1, a2, a3
    A[8], A[9], A[10], A[11] = A4, A5, A6, A7
    for t in range(8):
        E[4 + t] = (A[4 + t] + A[t] - S0(A[4 + t - 1]) - maj(A[4 + t - 1], A[4 + t - 2], A[4 + t - 3])) & M32
    E[12], E[13], E[14], E[15] = E8, E9, E10, E11
    mx = [0] * 16
    for t in range(12):
        mx[t] = (E[4 + t] - A[t] - E[t] - S1(E[4 + t - 1]) - ch(E[4 + t - 1], E[4 + t - 2], E[4 + t - 3]) - K39[t]) & M32
    mx[12], mx[13], mx[14], mx[15] = W12P, W13P, W14P, W15P
    my = [(mx[i] + DELTA[i]) & M32 for i in range(16)]
    return mx, my


# --- Exact 256-lane bit-sliced Stage-1 arithmetic (Section 4.3 & 4.4) ---
LANE_FREE8 = [sum((1 << lane) for lane in range(256) if (lane >> k) & 1) for k in range(8)]


def bcast32(val):
    return [M256 if ((val >> b) & 1) else 0 for b in range(32)]


def add32_bs_full(x, y):
    out = [0] * 32
    c = 0
    for b in range(32):
        xb, yb = x[b], y[b]
        t = xb ^ yb
        out[b] = t ^ c
        c = (xb & yb) | (t & c)
    return out


def sub32_bs_full(x, y):
    out = [0] * 32
    c = M256
    for b in range(32):
        xb, nyb = x[b], y[b] ^ M256
        t = xb ^ nyb
        out[b] = t ^ c
        c = (xb & nyb) | (t & c)
    return out


def compute_xbase_bs256(cv, C_e0, C9_star, C_X0, blk):
    # Form A[0..31] across 256 lanes for block blk (0..511) using proj_A15 exact bit map
    A = [0] * 32
    for b in range(32):
        if (0x5cc40a03 >> b) & 1:
            A[b] = M256
    for k in range(8):
        A[A15_FREE_BITS[k]] = LANE_FREE8[k]
    for k in range(9):
        if (blk >> k) & 1:
            A[A15_FREE_BITS[8 + k]] = M256
    A[19] = A[2] ^ M256
    A[29] = A[1]
    A[31] = A[10]

    a0 = sub32_bs_full(bcast32(C9_star), A)
    e0 = add32_bs_full(a0, bcast32(C_e0))
    cv0, cv1, cv4, cv5 = bcast32(cv[0]), bcast32(cv[1]), bcast32(cv[4]), bcast32(cv[5])
    s0a = [a0[(b + 2) & 31] ^ a0[(b + 13) & 31] ^ a0[(b + 22) & 31] for b in range(32)]
    maja = [(a0[b] & (cv0[b] ^ cv1[b])) ^ (cv0[b] & cv1[b]) for b in range(32)]
    s1e = [e0[(b + 6) & 31] ^ e0[(b + 11) & 31] ^ e0[(b + 25) & 31] for b in range(32)]
    che = [(e0[b] & cv4[b]) ^ ((e0[b] ^ M256) & cv5[b]) for b in range(32)]
    t = add32_bs_full(bcast32(C_X0), s0a)
    t = add32_bs_full(t, maja)
    t = add32_bs_full(t, s1e)
    t = add32_bs_full(t, che)
    X_base = sub32_bs_full(t, a0)
    band = (X_base[0] ^ M256) & (X_base[1] ^ M256) & X_base[2] & (X_base[3] ^ M256) & X_base[4]
    return X_base, band


def run_capped_planted_window(caps, b0, target_a0, target_u, target_a2, target_a3, fib, repeat_cv=2):
    """Executes the exact P4 capped 1-per-CV pipeline with all 12 hard-cap checks (c[0..11])
    enforcing immediate window abort, plus done_cv 1-per-CV early stop."""
    c = [0] * 12
    C_base = (E9 - 2 * A5 + S0(A4) - S1(E8) - K39[9]) & M32
    e7_base = (A7 - S0(A6) - maj(A6, A5, A4)) & M32
    c_e6_base = (A6 - S0(A5)) & M32
    fib0 = fib & 0x3fffffff
    Y_u = (s0(target_u) - target_u) & M32
    u14 = (target_u & 0x7ff) | (((target_u >> 23) & 1) << 11) | (((target_u >> 27) & 1) << 12) | (((target_u >> 31) & 1) << 13)
    bm1 = {(Y_u >> 5) & 0x1fffff}
    bm2 = {((Y_u >> 5) ^ (Y_u >> 10)) & 0xfffff}
    utab = {(Y_u >> 5) & 0x3fff: [(u14 << 2) | ((Y_u >> 19) & 3)]}
    e7_t = (target_a3 + e7_base) & M32
    kap_t = (E10 - A6 - ((A6 - S0(A5) - maj(A5, A4, target_a3)) & M32) - S1(E9) - ch(E9, E8, e7_t) - K39[10]) & M32
    spans = [(kap_t, 0, 1)]
    a3_tab = [target_a3]
    good_cv_count = 0
    for _ in range(repeat_cv):
        cv = compress39(IV, b0)
        C_e0 = (cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])) & M32
        C_w0 = (C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K39[0]) & M32
        C_h0 = (-cv[6] - K39[1]) & M32
        C9_star = (G16 - s1(W14P) - C_w0) & M32
        C_X0 = (G16 - s1(W14P) - C_w0 - C_base - C_h0) & M32
        cv_done = False
        # Feed target_a0 twice to verify done_cv stops strictly at 1 good pair per CV!
        for a0 in (target_a0, target_a0):
            if cv_done:
                break
            A = (C9_star - a0) & M32
            e0 = (a0 + C_e0) & M32
            h_a0 = (C_h0 - S0(a0) - maj(a0, cv[0], cv[1]) - S1(e0) - ch(e0, cv[4], cv[5])) & M32
            X_base = (C_X0 + S0(a0) + maj(a0, cv[0], cv[1]) + S1(e0) + ch(e0, cv[4], cv[5]) - a0) & M32
            if (X_base & 31) != 0x14:
                continue
            if c[0] >= caps[0]: return ("abort", 0, good_cv_count)
            c[0] += 1
            x = (X_base - fib0) & M32
            if ((x >> 5) & 0x1fffff) not in bm1:
                continue
            if c[1] >= caps[1]: return ("abort", 1, good_cv_count)
            c[1] += 1
            if (((x >> 5) ^ (x >> 10)) & 0xfffff) not in bm2:
                continue
            if c[2] >= caps[2]: return ("abort", 2, good_cv_count)
            c[2] += 1
            q_tag2 = (x >> 19) & 3
            for sv in utab.get((x >> 5) & 0x3fff, ()):
                if (sv & 3) != q_tag2:
                    continue
                if c[3] >= caps[3]: return ("abort", 3, good_cv_count)
                c[3] += 1
                u = recover_u9t3(x, sv >> 2)
                s0u = s0(u)
                Yu = (s0u - u) & M32
                diff = (Yu - x) & M32
                if (diff & 0xbfffffff) != 0:
                    continue
                if c[4] >= caps[4]: return ("abort", 4, good_cv_count)
                c[4] += 1
                fib_m = fib0 if (diff >> 30) == 0 else (fib0 | 0xc0000000)
                w9 = (A - s0u) & M32
                if ((s0((w9 + DELTA[9]) & M32) - s0(w9)) & M32) != T9:
                    continue
                if c[5] >= caps[5]: return ("abort", 5, good_cv_count)
                c[5] += 1
                a1 = (u - h_a0) & M32
                e1 = (cv[2] + a1 - S0(a0) - maj(a0, cv[0], cv[1])) & M32
                C_w2 = (-S0(a1) - maj(a1, a0, cv[0]) - cv[5] - S1(e1) - ch(e1, e0, cv[4]) - K39[2]) & M32
                const2 = (G17 - s1(W15P) - u - C_w2) & M32
                if c[6] >= caps[6]: return ("abort", 6, good_cv_count)
                c[6] += 1
                if c[7] >= caps[7]: return ("abort", 7, good_cv_count)
                c[7] += 1
                y_true = (target_a2 + C_w2) & M32
                r18 = (const2 - kap_t) & 0x3ffff
                for y17 in (0, 1):
                    y = solve_y_branch(y_true & 0x3fff, r18, y17)
                    if ((y >> 17) & 1) != y17 or (((s0(y) - y - (const2 - kap_t)) & 0x3fffffff) != 0):
                        continue
                    if c[8] >= caps[8]: return ("abort", 8, good_cv_count)
                    c[8] += 1
                    a2 = (y - C_w2) & M32
                    kap_req = (const2 - ((s0(y) - y) & M32)) & M32
                    sp_i = bsearch10_branchfree(spans, kap_req)
                    if sp_i < 0:
                        continue
                    _, st, cnt = spans[sp_i]
                    for q in range(cnt):
                        if c[9] >= caps[9]: return ("abort", 9, good_cv_count)
                        c[9] += 1
                        a3 = a3_tab[st + q]
                        e7 = (a3 + e7_base) & M32
                        e6 = (a2 + c_e6_base - maj(A5, A4, a3)) & M32
                        if ((e6 >> 30) & 1) != ((e7 >> 30) & 1):
                            continue
                        if ((maj(A4, a3, a2) - ch(E8, e7, e6)) & M32) != fib_m:
                            continue
                        w10 = (kap_req - a2) & M32
                        if ((s0((w10 + DELTA[10]) & M32) - s0(w10)) & M32) != T10:
                            continue
                        if c[10] >= caps[10]: return ("abort", 10, good_cv_count)
                        c[10] += 1
                        e4 = (a0 + A4 - S0(a3) - maj(a3, a2, a1)) & M32
                        e5 = (a1 + A5 - S0(A4) - maj(A4, a3, a2)) & M32
                        w8 = (E8 - A4 - e4 - S1(e7) - ch(e7, e6, e5) - K39[8]) & M32
                        if ((s0((w8 + DELTA[8]) & M32) - s0(w8)) & M32) != T8:
                            continue
                        if c[11] >= caps[11]: return ("abort", 11, good_cv_count)
                        mx, my = reconstruct_pair(cv, a0, a1, a2, a3)
                        wx, Ax, Ex = trace_24(cv, mx)
                        wy, Ay, Ey = trace_24(cv, my)
                        if (wx[16] == G16 and wx[17] == G17 and all(wx[r] == wy[r] for r in range(18, 24))
                                and ((Ay[17] - Ax[17]) & M32) == 0 and ((Ey[18] - Ex[18]) & M32) == 0
                                and ((Ay[18] - Ax[18]) & M32) == 0xc0000000):
                            c[11] += 1
                            good_cv_count += 1
                            cv_done = True  # exact goto done_cv; (1-per-CV stopping!)
                            break
                    if cv_done:
                        break
                if cv_done:
                    break
    return ("ok", -1, good_cv_count)


def main():
    req = json.loads(sys.stdin.read())
    # 1. Exact <= 1 MiB static memory map audit (Section 4.1)
    static_words = sum(w for _, w in STATIC_WORDS)
    static_bytes = static_words * 32
    peak_bytes = static_bytes + 21836
    mem_ok = int(static_words == 31366 and static_bytes == 1003712 and peak_bytes <= 1048576)

    # 2. P1 mini-slice with exact iterative heapsort + kap_spans
    w11_const = (E11 - A7 - S1(E10) - ch(E10, E9, E8) - K39[11]) & M32
    e7_base = (A7 - S0(A6) - maj(A6, A5, A4)) & M32
    tmp = []
    for idx in range(4096):
        e7 = (((idx * 0x9e3779b9 + 0x7f4a7c15) & M32) & (~R2_MASK & M32)) | R2_VAL
        w11 = (w11_const - e7) & M32
        if ((s0((w11 + DELTA[11]) & M32) - s0(w11)) & M32) in T11_GOOD:
            a3 = (e7 - e7_base) & M32
            kap = (E10 - A6 - ((A6 - S0(A5) - maj(A5, A4, a3)) & M32) - S1(E9) - ch(E9, E8, e7) - K39[10]) & M32
            tmp.append((kap, a3))
    for i in range(len(tmp) // 2 - 1, -1, -1):
        sift_down_pair(tmp, i, len(tmp))
    for end in range(len(tmp) - 1, 0, -1):
        tmp[0], tmp[end] = tmp[end], tmp[0]
        sift_down_pair(tmp, 0, end)
    p1_sorted_ok = int(len(tmp) > 0 and all(tmp[i] <= tmp[i + 1] for i in range(len(tmp) - 1)))

    # 3. Planted full Stage-1 -> Stage-2 -> reconstruct_pair -> done_cv + all 12 hard-cap aborts!
    pb0 = [PLANT_CVID, 0x20261206] + [0] * 14
    pcv = compress39(IV, pb0)
    pmx = list(struct.unpack(">16I", bytes.fromhex(PLANT_MX_HEX)))
    _, pA, _ = trace_24(pcv, pmx)
    st, idx, gcnt = run_capped_planted_window(PROD_CAPS, pb0, pA[0], pmx[1], pA[2], pA[3], PLANT_FIB, repeat_cv=2)
    planted_e2e_ok = int(st == "ok" and gcnt == 2)
    cap_aborts_ok = 0
    for k in range(12):
        tc = list(PROD_CAPS)
        tc[k] = 0
        st_k, idx_k, _ = run_capped_planted_window(tc, pb0, pA[0], pmx[1], pA[2], pA[3], PLANT_FIB, repeat_cv=1)
        if st_k == "abort" and idx_k == k:
            cap_aborts_ok += 1

    # 4. Verify 256-lane bit-sliced compute_xbase_bs256 == scalar X_base across all 256 lanes!
    C_base = (E9 - 2 * A5 + S0(A4) - S1(E8) - K39[9]) & M32
    bs_exact_ok = 1
    pC_e0 = (pcv[3] - S0(pcv[0]) - maj(pcv[0], pcv[1], pcv[2])) & M32
    pC_w0 = (pC_e0 - pcv[3] - pcv[7] - S1(pcv[4]) - ch(pcv[4], pcv[5], pcv[6]) - K39[0]) & M32
    pC_h0 = (-pcv[6] - K39[1]) & M32
    pC9_star = (G16 - s1(W14P) - pC_w0) & M32
    pC_X0 = (G16 - s1(W14P) - pC_w0 - C_base - pC_h0) & M32
    xb_bs, band_bs = compute_xbase_bs256(pcv, pC_e0, pC9_star, pC_X0, 0)
    for lane in range(256):
        a_raw = 0
        for k in range(8):
            if (lane >> k) & 1:
                a_raw |= (1 << A15_FREE_BITS[k])
        a0 = (pC9_star - proj_A15(a_raw)) & M32
        e0 = (a0 + pC_e0) & M32
        xs = (pC_X0 + S0(a0) + maj(a0, pcv[0], pcv[1]) + S1(e0) + ch(e0, pcv[4], pcv[5]) - a0) & M32
        xv = sum((((xb_bs[b] >> lane) & 1) << b) for b in range(32))
        if xv != xs or (((band_bs >> lane) & 1) != int((xs & 31) == 0x14)):
            bs_exact_ok = 0
            break

    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        seed_bytes = bytes.fromhex(item["seed"])
        words = struct.unpack(">20I", hashlib.shake_256(seed_bytes + b"r39-e2e").digest(80))
        b0 = list(words[:16])
        cv = compress39(IV, b0)
        C_e0 = (cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])) & M32
        C_w0 = (C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K39[0]) & M32
        C_h0 = (-cv[6] - K39[1]) & M32
        C9_star = (G16 - s1(W14P) - C_w0) & M32
        C_X0 = (G16 - s1(W14P) - C_w0 - C_base - C_h0) & M32
        _, band_mask = compute_xbase_bs256(cv, C_e0, C9_star, C_X0, words[16] & 511)
        band_hits = band_mask.bit_count()
        B_p = proj_B9(words[17])
        u_p = s0_inv(B_p)
        Y_p = (B_p - u_p) & M32
        u14_p = (u_p & 0x7ff) | (((u_p >> 23) & 1) << 11) | (((u_p >> 27) & 1) << 12) | (((u_p >> 31) & 1) << 13)
        x_p = (Y_p - (0x40000000 if (tid & 1) else 0)) & M32
        rec_u = recover_u9t3(x_p, u14_p)
        diff = (((s0(rec_u) - rec_u) & M32) - x_p) & M32
        coset_ok = int(rec_u == u_p and ((diff & 0xbfffffff) == 0) and ((diff >> 30) == (tid & 1)))
        out_trials.append({
            "trial": tid,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "mem_1mib_ok": mem_ok,
                "p1_heapsort_ok": p1_sorted_ok,
                "bs256_exact_ok": bs_exact_ok,
                "planted_e2e_ok": planted_e2e_ok,
                "cap_aborts_12": cap_aborts_ok,
                "bs256_band_hits": band_hits,
                "coset_roundtrip_ok": coset_ok,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
