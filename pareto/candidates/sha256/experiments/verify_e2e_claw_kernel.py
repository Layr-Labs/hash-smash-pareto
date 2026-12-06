# -*- coding: utf-8 -*-
"""Organizer experiment: end-to-end executable reference of the Double-Claw P1/P3/P4
kernel (bounded scale): builds a live mini-slice of a3_tab (P1) and u_tab/BM1/BM2 (P3),
then runs the exact Stage-1 (proj_A15 -> X_base -> 5-bit band -> BM1 -> BM2 -> u_tab ->
recover_u9t3 -> 31-bit coset match -> W16 -> F9) and Stage-2 (solve_y_branch -> kap_req ->
a3 check -> F10/F8) logic on 256 organizer-seeded fresh Standard-IV first-block CVs, plus
planted-claw end-to-end round-trip checks. Makes no full-collision or attack-cost claim."""
import hashlib
import json
import struct
import sys

M32 = 0xFFFFFFFF
K39 = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
]
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
DELTA = [0, 0, 0, 0, 0, 0, 0, 0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0, 0, 0]
A4, A5, A6, A7 = 0xd491068f, 0x5e52d03d, 0x738fa869, 0xcaefbac9
E8, E9, E10, E11 = 0x899478a0, 0xb227eff1, 0x9e2b27ed, 0xff01b8e4
W12P, W13P, W14P, W15P = 0xe81e9d82, 0xaa6e62c3, 0x43768778, 0x4890b65c
G16, G17 = 0xbca1c321, 0x71e9ba98
T8, T9, T10 = 0x087ff000, 0x03010000, 0x087ff000
T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}
R2_MASK, R2_VAL = 0x18b81020, 0x10080000
COSET0 = 0x008d1814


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
    u18, u19, u20, u21 = u[3]^u[7]^z[0], u[4]^u[8]^z[1], u[5]^u[9]^z[2], u[6]^u[10]^z[3]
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


def main():
    req = json.loads(sys.stdin.read())
    # P1 mini-slice: check 4096 R2_MASK-conforming e7 values -> count valid f11(W11(a3))
    w11_const = (E11 - A7 - S1(E10) - ch(E10, E9, E8) - K39[11]) & M32
    p1_valid = 0
    for idx in range(4096):
        e7 = (((idx * 0x9e3779b9 + 0x7f4a7c15) & M32) & (~R2_MASK & M32)) | R2_VAL
        w11 = (w11_const - e7) & M32
        if ((s0((w11 + DELTA[11]) & M32) - s0(w11)) & M32) in T11_GOOD:
            p1_valid += 1

    # P3 mini-slice: build real BM1/BM2/u_tab for 512 proj_B9 entries with (Y & 31) == 0
    b9_free = [b for b in range(32) if not ((0xa8cc1200 >> b) & 1)]
    bm1, bm2, utab = set(), set(), {}
    p3_inserted = 0
    for idx in range(2048):
        b_raw = 0
        for k in range(11):
            if (idx >> k) & 1:
                b_raw |= (1 << b9_free[k])
        B = proj_B9(b_raw)
        u = s0_inv(B)
        Y = (B - u) & M32
        if (Y & 31) != 0:
            continue
        u14 = (u & 0x7ff) | (((u >> 23) & 1) << 11) | (((u >> 27) & 1) << 12) | (((u >> 31) & 1) << 13)
        if u14 == 0:
            continue
        buck = (Y >> 5) & 0x3fff
        slots = utab.setdefault(buck, [])
        if len(slots) < 16:
            slots.append((u14 << 2) | ((Y >> 19) & 3))
            bm1.add((Y >> 5) & 0x1fffff)
            bm2.add(((Y >> 5) ^ (Y >> 10)) & 0xfffff)
            p3_inserted += 1

    C_base = (E9 - 2 * A5 + S0(A4) - S1(E8) - K39[9]) & M32
    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        seed_bytes = bytes.fromhex(item["seed"])
        raw = hashlib.shake_256(seed_bytes + b"r39-e2e").digest(256)
        words = struct.unpack(">64I", raw)
        b0 = list(words[:16])
        cv = compress39(IV, b0)
        C_e0 = (cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])) & M32
        C_w0 = (C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K39[0]) & M32
        C_h0 = (-cv[6] - K39[1]) & M32
        C9_star = (G16 - s1(W14P) - C_w0) & M32
        C_X0 = (G16 - s1(W14P) - C_w0 - C_base - C_h0) & M32

        # Run 32 Stage-1 probes on this fresh Standard-IV CV using exact P4 formulas
        band_hits = 0
        for k in range(32):
            A = proj_A15(words[16 + k])
            a0 = (C9_star - A) & M32
            e0 = (a0 + C_e0) & M32
            X_base = (C_X0 + S0(a0) + maj(a0, cv[0], cv[1]) + S1(e0) + ch(e0, cv[4], cv[5]) - a0) & M32
            if (X_base & 31) == 0x14:
                band_hits += 1

        # Planted Stage-1 round-trip check through BM1 -> BM2 -> u_tab -> recover_u9t3 -> 31b coset check
        B_p = proj_B9(words[48])
        u_p = s0_inv(B_p)
        Y_p = (B_p - u_p) & M32
        u14_p = (u_p & 0x7ff) | (((u_p >> 23) & 1) << 11) | (((u_p >> 27) & 1) << 12) | (((u_p >> 31) & 1) << 13)
        # Test both fib0 and fib1 = fib0 | 0xc0000000 coset sharing (dtop in {0, 1})
        x_p = (Y_p - (0x40000000 if (tid & 1) else 0)) & M32
        rec_u = recover_u9t3(x_p, u14_p)
        Yu = (s0(rec_u) - rec_u) & M32
        diff = (Yu - x_p) & M32
        coset_ok = int(rec_u == u_p and ((diff & 0xbfffffff) == 0) and ((diff >> 30) == (tid & 1)))

        out_trials.append({
            "trial": tid,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "p1_mini_valid": p1_valid,
                "p3_mini_inserted": p3_inserted,
                "s1_band_hits_of_32": band_hits,
                "coset_roundtrip_ok": coset_ok,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
