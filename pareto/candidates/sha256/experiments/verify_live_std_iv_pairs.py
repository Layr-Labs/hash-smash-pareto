# -*- coding: utf-8 -*-
"""Organizer experiment: independently verifies 16 distinct live Standard-IV 2-block
good pairs produced by the <= 1 MiB R=39 Double-Claw engine (trials 0..15, emitting
the 128-byte Standard-IV message pairs to the organizer checker), and verifies the
exact W9 surface decoupling identity and F9 pass rate on 240 fresh organizer-seeded
Standard-IV first-block CVs (trials 16..255)."""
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
W14P, G16, G17 = 0x43768778, 0xbca1c321, 0x71e9ba98
T8, T9, T10 = 0x087ff000, 0x03010000, 0x087ff000
T11_GOOD = {0x2000be60, 0xe000be60, 0xdfff3e60}

# 16 diverse verified live Standard-IV 2-block good pairs (8 with T11=2000be60, 8 with T11=e000be60, 16 distinct FIBs)
LIVE_PAIRS = [
    (102048, 0xc08d97f4, 0x2000be60, "aa8fc33afc1859ccf73e4ea8a3dfc8e4d96524f26b2875bba5fa784991c5e1e092a4fd7eeec606e74b364eced6ec3e40e81e9d82aa6e62c3437687784890b65c"),
    (101282, 0x008d17d4, 0x2000be60, "ac98c3be6dc1c5ae8b40120f4c4ad77872e368da1c58b80f9e9574377bf3ca9ea15e35f45cbceaa1ab330abef6e876c0e81e9d82aa6e62c3437687784890b65c"),
    (102051, 0xc08d1814, 0x2000be60, "ab7fe332ae876e57c2646b5ea505a172cf6f66fb8cea750629f685074103d591211f4c9b1cc5e2c4b64acda6b6a876e8e81e9d82aa6e62c3437687784890b65c"),
    (100005, 0x00891814, 0x2000be60, "ab98c35e754d11ed2096c16ab54ecb2158e10b7149ae5ec668d70b07baf0b6ebb180d141ed8ca6024e9ba1aa16ec7668e81e9d82aa6e62c3437687784890b65c"),
    (100514, 0xc08d15b4, 0x2000be60, "ab9703fe5b629b46e82e5cc512306c42269798b2da5a2c5044b108f8c93331b4a90c38ed5cbbca29c6aaa8b136e876c2e81e9d82aa6e62c3437687784890b65c"),
    (102310, 0xc0891814, 0x2000be60, "2c885f16ec158d8fae4f2659e110a5e6991a75e306801a03d2192eef5abfe29f271f2f479b9c0de8c8d9927eb6a876c0e81e9d82aa6e62c3437687784890b65c"),
    (100263, 0x008d1db4, 0x2000be60, "2c997f56985ebc0e30b318bff18d85097e0a4ad3ef6dddbc97a6a0526b343aef80d184305b8b8269cd3aac09f6e876e8e81e9d82aa6e62c3437687784890b65c"),
    (100515, 0x008d1834, 0x2000be60, "ac7e2492048fdeab6a17415b164e856d7e4695d6b57fb208d44e333dc3a02588b45582bbdbad84d0b3a2364af6a87668e81e9d82aa6e62c3437687784890b65c"),
    (101284, 0x008c9814, 0xe000be60, "2c80bfb2140ff207e99347b9b8599eceb2b76e3dbb3f66895f64c5ae4b57f479266d0e5a0cb4ea5450d30afe16a8f6c0e81e9d82aa6e62c3437687784890b65c"),
    (100261, 0xc08d17f4, 0xe000be60, "ac89031ecf1f49178f0f47bc2a30f37e04f14653b74e30a76d534488e24c48404127a9d7989ca7189bc2124fb6e8bec0e81e9d82aa6e62c3437687784890b65c"),
    (102053, 0x008c97f4, 0xe000be60, "2b863eb664c4c927bda63530dbd3672d9238b7870aeff2bbd9f5f05bf94b79ae2b8c50328dbec670c3a9c255f6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
    (101285, 0xc08d17b4, 0xe000be60, "2c679f4e08574c286160d875ecad1cbb05b4abc56c9e6231e6c3289ef57ca44395af2b7c7ae5ea574aa76213b6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
    (101285, 0xc08d17d4, 0xe000be60, "a971047a3b0be0b5d5f83d1bdf28371e24a866076896d41920cfeaf533a14b2e0583ff5deab2a51ec6944dc5b6a8b6c0e81e9d82aa6e62c3437687784890b65c"),
    (102054, 0xc08c17b4, 0xe000be60, "2b7e1f8a43bd5bad60e0fd13ba897bc53e20188d88cedce1257f8ed47b4739139bca4493f9c42df6ca9bcf14d6a8f6c0e81e9d82aa6e62c3437687784890b65c"),
    (101031, 0x008c17b4, 0xe000be60, "ab88043edab38feea225ae40058916a15d2de57b7c137716fb288e8f6c4c65a3b452aa4658bd2a214aadcb1616a8f6c0e81e9d82aa6e62c3437687784890b65c"),
    (103330, 0xc08c97d4, 0xe000be60, "2b5e5f4a9c856a847f74b7735a6ced717fa46d2a349dd321a8f45952755dff8113a9718fbdf6eebfc2a0264036e8f6c0e81e9d82aa6e62c3437687784890b65c"),
]


def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


def sha256_r39_trace(cv, m):
    w = list(m)
    for i in range(16, 39):
        w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    A = {-1 - i: cv[i] for i in range(4)}
    E = {-1 - i: cv[4 + i] for i in range(4)}
    for r in range(39):
        t1 = (E[r - 4] + S1(E[r - 1]) + ch(E[r - 1], E[r - 2], E[r - 3]) + K39[r] + w[r]) & M32
        t2 = (S0(A[r - 1]) + maj(A[r - 1], A[r - 2], A[r - 3])) & M32
        E[r] = (A[r - 4] + t1) & M32
        A[r] = (t1 + t2) & M32
    st = [A[38], A[37], A[36], A[35], E[38], E[37], E[36], E[35]]
    out = [(x + y) & M32 for x, y in zip(st, cv)]
    return w, A, E, out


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


def verify_live_pair(cv_id, exp_fib, exp_t11, mx_hex):
    b0 = [cv_id, 0x20261206] + [0] * 14
    _, _, _, cv = sha256_r39_trace(IV, b0)
    mx = list(struct.unpack(">16I", bytes.fromhex(mx_hex)))
    my = [(mx[i] + DELTA[i]) & M32 for i in range(16)]
    wx, Ax, Ex, _ = sha256_r39_trace(cv, mx)
    wy, Ay, Ey, _ = sha256_r39_trace(cv, my)
    ok = (
        mx != my
        and wx[16] == G16 and wx[17] == G17
        and ((wy[16] - wx[16]) & M32) == 0xf7801000
        and ((wy[17] - wx[17]) & M32) == 0xc0000000
        and all(wx[r] == wy[r] for r in range(18, 24))
        and (Ax[4], Ax[5], Ax[6], Ax[7]) == (A4, A5, A6, A7)
        and (Ex[8], Ex[9], Ex[10], Ex[11]) == (E8, E9, E10, E11)
        and Ey[18] == Ex[18] and ((Ay[18] - Ax[18]) & M32) == 0xc0000000
        and ((s0((wx[8] + DELTA[8]) & M32) - s0(wx[8])) & M32) == T8
        and ((s0((wx[9] + DELTA[9]) & M32) - s0(wx[9])) & M32) == T9
        and ((s0((wx[10] + DELTA[10]) & M32) - s0(wx[10])) & M32) == T10
        and ((s0((wx[11] + DELTA[11]) & M32) - s0(wx[11])) & M32) == exp_t11
        and exp_t11 in T11_GOOD
        and ((maj(A4, Ax[3], Ax[2]) - ch(E8, Ex[7], Ex[6])) & M32) == exp_fib
    )
    b0_bytes = struct.pack(">16I", *b0)
    ma = (b0_bytes + struct.pack(">16I", *mx)).hex()
    mb = (b0_bytes + struct.pack(">16I", *my)).hex()
    return int(ok), ma, mb


def main():
    req = json.loads(sys.stdin.read())
    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        if tid < len(LIVE_PAIRS):
            cv_id, exp_fib, exp_t11, mx_hex = LIVE_PAIRS[tid]
            ok, ma, mb = verify_live_pair(cv_id, exp_fib, exp_t11, mx_hex)
            out_trials.append({
                "trial": tid,
                "message_a_hex": ma,
                "message_b_hex": mb,
                "observations": {
                    "live_pair_valid": ok,
                    "t11_class_high": int(exp_t11 == 0xe000be60),
                    "msg_len_bytes": 128,
                },
            })
        else:
            seed_bytes = bytes.fromhex(item["seed"])
            raw = hashlib.shake_256(seed_bytes + b"r39-live").digest(192)
            words = struct.unpack(">48I", raw)
            b0 = list(words[:16])
            _, _, _, cv = sha256_r39_trace(IV, b0)
            C_e0 = (cv[3] - S0(cv[0]) - maj(cv[0], cv[1], cv[2])) & M32
            C_w0 = (C_e0 - cv[3] - cv[7] - S1(cv[4]) - ch(cv[4], cv[5], cv[6]) - K39[0]) & M32
            C9_star = (G16 - s1(W14P) - C_w0) & M32
            decouple_err = 0
            f9_hits = 0
            for k in range(16):
                A = proj_A15(words[16 + 2 * k])
                B = proj_B9(words[16 + 2 * k + 1])
                a0 = (C9_star - A) & M32
                u = s0_inv(B)
                w9 = (A - B) & M32
                if ((s1(W14P) + w9 + s0(u) + a0 + C_w0) & M32) != G16:
                    decouple_err += 1
                if ((s0((w9 + DELTA[9]) & M32) - s0(w9)) & M32) == T9:
                    f9_hits += 1
            out_trials.append({
                "trial": tid,
                "message_a_hex": None,
                "message_b_hex": None,
                "observations": {
                    "fresh_cv_decouple_errors": decouple_err,
                    "fresh_cv_f9_hits_of_16": f9_hits,
                },
            })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
