# -*- coding: utf-8 -*-
"""Organizer experiment: deterministic algebraic and fixture self-check across 256
organizer-seeded trials. Checks FIPS 180-4 64-round SHA-256 ('abc'), the id=351
39-step semi-free-start collision witness (exact steps 4..18 differential trace),
P0a L2 512-tuple membership + b=0..31 bit-serial carry transitions + backward-step
determinism (r=17..14), P0b (W3..W7) 100% invariance and exact s0^{-1} schedule
bijection (W18..22 <-> M3..7) across 256 fresh random draws, pairwise bit-level
disjointness of all 10 pairs among the 5 signed carriers, zero-error recovery of
recover_u9t3 (16,384 samples) and solve_y_branch (16,384 samples), and live
F9(proj_A15(a) - proj_B9(b)) pass rate (32,768 samples). Executable consistency
only; returns no message pairs and makes no full-collision or attack-cost claim."""
import hashlib
import json
import struct
import sys

M32 = 0xFFFFFFFF
K64 = (
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
)
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
DELTA = (0, 0, 0, 0, 0, 0, 0, 0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0, 0, 0)
CV_351 = [0x39270038, 0x48b1db34, 0x2a52ee53, 0x3ccebf95, 0x0c46e14c, 0x1be67ece, 0xc419180a, 0xd107377e]
MP_351 = [
    0xe3da7e02, 0x00325ad5, 0xac6246b3, 0x86b50b22, 0xe958b1fe, 0x255d831f, 0xef60aa41, 0x3370e523,
    0xb7793b56, 0x08cfe0c8, 0x40476f09, 0x16ecf668, 0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c,
]
M_351 = [
    0xe3da7e02, 0x00325ad5, 0xac6246b3, 0x86b50b22, 0xe958b1fe, 0x255d831f, 0xef60aa41, 0x3370e523,
    0xf7793b56, 0x004ff0c8, 0x00476f09, 0x1ceed33c, 0xe80e8582, 0xaa6e62c3, 0x43768778, 0x4890b65c,
]
# Fixed Table-10 L2_E masks and values for E[10..13] (exactly 9 free bits -> 512 tuples)
L2_E_BASE = (0x9e2a27e9, 0xef0198e0, 0xbc4a3990, 0xa87db919)
L2_E_FREE = ((0, 2), (0, 16), (1, 2), (1, 4), (1, 13), (1, 28), (2, 0), (2, 2), (3, 10))


def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


def compress(cv, m, rounds):
    w = list(m)
    for i in range(16, max(rounds, 16)):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    a, b, c, d, e, f, g, h = cv
    for r in range(rounds):
        t1 = (h + S1(e) + ch(e, f, g) + K64[r] + w[r]) & M32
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
        t1 = (E[r - 4] + S1(E[r - 1]) + ch(E[r - 1], E[r - 2], E[r - 3]) + K64[r] + w[r]) & M32
        t2 = (S0(A[r - 1]) + maj(A[r - 1], A[r - 2], A[r - 3])) & M32
        E[r] = (A[r - 4] + t1) & M32
        A[r] = (t1 + t2) & M32
    return w, A, E


def invert_step(A, E, w, r):
    t2 = (S0(A[r - 1]) + maj(A[r - 1], A[r - 2], A[r - 3])) & M32
    t1 = (A[r] - t2) & M32
    A[r - 4] = (E[r] - t1) & M32
    E[r - 4] = (t1 - S1(E[r - 1]) - ch(E[r - 1], E[r - 2], E[r - 3]) - K64[r] - w[r]) & M32


def scatter_9free_L2(e_idx):
    e = list(L2_E_BASE)
    for k, (wi, bit) in enumerate(L2_E_FREE):
        if (e_idx >> k) & 1:
            e[wi] |= (1 << bit)
    return tuple(e)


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


def recover_u9t3(Y, u11, u23, u27, u31):
    Z = (Y + u11) & 0x7ff
    u2, u3, u4, u5, u6 = (u11 >> 2) & 1, (u11 >> 3) & 1, (u11 >> 4) & 1, (u11 >> 5) & 1, (u11 >> 6) & 1
    u7, u8, u9, u10 = (u11 >> 7) & 1, (u11 >> 8) & 1, (u11 >> 9) & 1, (u11 >> 10) & 1
    z = [(Z >> i) & 1 for i in range(11)]
    u18, u19, u20, u21 = u3 ^ u7 ^ z[0], u4 ^ u8 ^ z[1], u5 ^ u9 ^ z[2], u6 ^ u10 ^ z[3]
    u11b = u19 ^ u9 ^ z[8]
    u12 = u8 ^ z[5] ^ u23
    u15 = u5 ^ u7 ^ z[2] ^ z[4] ^ z[8]
    u30 = u19 ^ u15
    u26 = u30 ^ u9
    u13 = u30 ^ u2
    u28 = u13 ^ u6
    u24 = u13 ^ u9 ^ z[6]
    u14 = u4 ^ u6 ^ z[3] ^ z[7]
    u16 = u12 ^ z[9] ^ u27
    u17 = u6 ^ z[10]
    u22 = u11b ^ u7 ^ z[4]
    u25 = u21 ^ u4
    u29 = u25 ^ u8
    return (u11 | (u11b << 11) | (u12 << 12) | (u13 << 13) | (u14 << 14) | (u15 << 15) |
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


def check_carriers_disjoint():
    dom = {"=": {(0, 0), (1, 1)}, "0": {(0, 0)}, "1": {(1, 1)}, "u": {(1, 0)}, "n": {(0, 1)}}
    cs = (
        ("=u==============================", "======uu=======u================", "=u==============================", "=0=============================="),
        ("un==============================", "======uu=======u================", "=u==============================", "=0=============================="),
        ("=u==============================", "======uu=======u================", "nn==============================", "=0=============================="),
        ("=u==============================", "======uu=======u================", "un==============================", "================================"),
        ("=u==============================", "=====unu=======u================", "=u==============================", "=0=============================="),
    )
    return sum(
        1 for i in range(5) for j in range(i + 1, 5)
        if any(dom[cs[i][r][p]].isdisjoint(dom[cs[j][r][p]]) for r in range(4) for p in range(32))
    )


def main():
    req = json.loads(sys.stdin.read())
    abc = b"abc\x80" + b"\x00" * 52 + struct.pack(">Q", 24)
    fips_ok = int("".join(f"{x:08x}" for x in compress(IV, struct.unpack(">16I", abc), 64)) == hashlib.sha256(b"abc").hexdigest())
    id351_sfs_ok = int(MP_351 != M_351 and compress(CV_351, MP_351, 39) == compress(CV_351, M_351, 39))
    disjoint_ok = int(check_carriers_disjoint() == 10)

    # P0a check: L2 512-tuple membership + b=0..31 bit-serial full-adder carry check + r=17..14 backward determinism
    wx351, Ax351, Ex351 = trace_24(CV_351, MP_351)
    wy351, Ay351, Ey351 = trace_24(CV_351, M_351)
    target_e10_13 = (Ex351[10], Ex351[11], Ex351[12], Ex351[13])
    l2_found = int(any(scatter_9free_L2(ei) == target_e10_13 for ei in range(512)))
    # Bit-serial b=0..31 carry verification of E[r] + T2[r] == A[r] + A[r-4] across steps r=14..17
    bs_carry_ok = 1
    for r in range(14, 18):
        t2 = (S0(Ax351[r - 1]) + maj(Ax351[r - 1], Ax351[r - 2], Ax351[r - 3])) & M32
        c1 = c2 = 0
        for b in range(32):
            s1b = ((Ex351[r] >> b) & 1) + ((t2 >> b) & 1) + c1
            s2b = ((Ax351[r] >> b) & 1) + ((Ax351[r - 4] >> b) & 1) + c2
            if (s1b & 1) != (s2b & 1):
                bs_carry_ok = 0
            c1, c2 = s1b >> 1, s2b >> 1
    Ab = {r: Ax351[r] for r in range(14, 18)}
    Eb = {r: Ex351[r] for r in range(14, 18)}
    for r in (17, 16, 15, 14):
        invert_step(Ab, Eb, wx351, r)
    p0a_ok = int(
        l2_found and bs_carry_ok
        and all(Ab[r] == Ax351[r] and Eb[r] == Ex351[r] for r in range(10, 14))
        and ((Ay351[17] - Ax351[17]) & M32) == 0
        and ((Ey351[18] - Ex351[18]) & M32) == 0
        and ((Ay351[18] - Ax351[18]) & M32) == 0xc0000000
    )

    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        seed_bytes = bytes.fromhex(item["seed"])
        words = struct.unpack(">389I", hashlib.shake_256(seed_bytes + b"r39-alg").digest(1556))
        u_err = 0
        for i in range(64):
            b = proj_B9(words[i])
            u = s0_inv(b)
            if recover_u9t3((b - u) & M32, u & 0x7ff, (u >> 23) & 1, (u >> 27) & 1, (u >> 31) & 1) != u:
                u_err += 1
        y_err = 0
        for i in range(64):
            y = words[64 + i]
            if solve_y_branch(y & 0x3fff, (s0(y) - y) & 0x3ffff, 0) != y and solve_y_branch(y & 0x3fff, (s0(y) - y) & 0x3ffff, 1) != y:
                y_err += 1
        f9_hits = 0
        for i in range(128):
            w9 = (proj_A15(words[128 + 2 * i]) - proj_B9(words[128 + 2 * i + 1])) & M32
            if ((s0((w9 + 0xf7801000) & M32) - s0(w9)) & M32) == 0x03010000:
                f9_hits += 1

        # P0b exact (W3..W7) invariance + exact s0^{-1} schedule bijection (W18..22 <-> M3..7)
        mc = list(MP_351)
        for k in range(5):
            mc[3 + k] = words[384 + k]
        mcp = [(mc[i] + DELTA[i]) & M32 for i in range(16)]
        Ai = {r: Ax351[r] for r in range(4, 8)}
        Ei = {r: Ex351[r] for r in range(4, 8)}
        for r in range(7, -1, -1):
            invert_step(Ai, Ei, mc, r)
        cv_cand = [Ai[-1], Ai[-2], Ai[-3], Ai[-4], Ei[-1], Ei[-2], Ei[-3], Ei[-4]]
        wxc, Axc, Exc = trace_24(cv_cand, mc)
        wyc, Ayc, Eyc = trace_24(cv_cand, mcp)
        # Verify exact s0_inv recovers mc[3..7] from wxc[18..22]!
        r3 = s0_inv((wxc[18] - s1(wxc[16]) - wxc[11] - mc[2]) & M32)
        r4 = s0_inv((wxc[19] - s1(wxc[17]) - wxc[12] - r3) & M32)
        r5 = s0_inv((wxc[20] - s1(wxc[18]) - wxc[13] - r4) & M32)
        r6 = s0_inv((wxc[21] - s1(wxc[19]) - wxc[14] - r5) & M32)
        r7 = s0_inv((wxc[22] - s1(wxc[20]) - wxc[15] - r6) & M32)
        p0b_bij_ok = int(
            (r3, r4, r5, r6, r7) == tuple(mc[3:8])
            and all(Axc[r] == Ax351[r] and Exc[r] == Ex351[r] for r in range(4, 18))
            and wxc[16] == 0xbca1c321 and wxc[17] == 0x71e9ba98
            and ((wyc[16] - wxc[16]) & M32) == 0xf7801000
            and ((wyc[17] - wxc[17]) & M32) == 0xc0000000
            and all(wxc[r] == wyc[r] for r in range(18, 24))
            and ((Ayc[17] - Axc[17]) & M32) == 0
            and ((Eyc[18] - Exc[18]) & M32) == 0
            and ((Ayc[18] - Axc[18]) & M32) == 0xc0000000
        )

        obs = {
            "fips_ok": fips_ok,
            "id351_sfs_ok": id351_sfs_ok,
            "carriers_disjoint_10": disjoint_ok,
            "p0a_dfs_bwd_ok": p0a_ok,
            "p0b_bij_inv_ok": p0b_bij_ok,
            "u9t3_errors": u_err,
            "solve_y_errors": y_err,
            "f9_hits_of_128": f9_hits,
        }
        out_trials.append({"trial": tid, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
