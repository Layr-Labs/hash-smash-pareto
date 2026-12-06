# -*- coding: utf-8 -*-
"""Organizer experiment: verifies step-18 differential entry and zero W9-conditioning
bias between frozen live mx[9] from real Standard-IV 2-block good pairs vs uniform
F9(W9) control across organizer-seeded draws (bounded step-18 probe; does NOT measure
the full 2^-74.4 39-step tail probability)."""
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
T9 = 0x03010000

# 8 diverse live Standard-IV 2-block good pairs (4 with T11=2000be60, 4 with T11=e000be60)
LIVE_8 = [
    (102048, "aa8fc33afc1859ccf73e4ea8a3dfc8e4d96524f26b2875bba5fa784991c5e1e092a4fd7eeec606e74b364eced6ec3e40e81e9d82aa6e62c3437687784890b65c"),
    (101282, "ac98c3be6dc1c5ae8b40120f4c4ad77872e368da1c58b80f9e9574377bf3ca9ea15e35f45cbceaa1ab330abef6e876c0e81e9d82aa6e62c3437687784890b65c"),
    (102051, "ab7fe332ae876e57c2646b5ea505a172cf6f66fb8cea750629f685074103d591211f4c9b1cc5e2c4b64acda6b6a876e8e81e9d82aa6e62c3437687784890b65c"),
    (100005, "ab98c35e754d11ed2096c16ab54ecb2158e10b7149ae5ec668d70b07baf0b6ebb180d141ed8ca6024e9ba1aa16ec7668e81e9d82aa6e62c3437687784890b65c"),
    (101284, "2c80bfb2140ff207e99347b9b8599eceb2b76e3dbb3f66895f64c5ae4b57f479266d0e5a0cb4ea5450d30afe16a8f6c0e81e9d82aa6e62c3437687784890b65c"),
    (100261, "ac89031ecf1f49178f0f47bc2a30f37e04f14653b74e30a76d534488e24c48404127a9d7989ca7189bc2124fb6e8bec0e81e9d82aa6e62c3437687784890b65c"),
    (102053, "2b863eb664c4c927bda63530dbd3672d9238b7870aeff2bbd9f5f05bf94b79ae2b8c50328dbec670c3a9c255f6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
    (101285, "2c679f4e08574c286160d875ecad1cbb05b4abc56c9e6231e6c3289ef57ca44395af2b7c7ae5ea574aa76213b6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
]

REL18 = [
    (0, 17, 16, 0, 18, 16, 0), (0, 17, 24, 0, 18, 24, 0),
    (0, 17, 26, 0, 18, 26, 0), (0, 17, 30, 0, 18, 30, 0),
    (0, 18, 10, 0, 17, 21, 0), (0, 18, 7,  0, 18, 19, 1),
    (0, 18, 9,  0, 18, 18, 1), (1, 17, 5,  1, 18, 5,  0),
    (1, 17, 19, 1, 18, 19, 0),
]


def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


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


def rel18_ok(a17, e17, a18, e18):
    for k1, r1, b1, k2, r2, b2, exp in REL18:
        v1 = (a17 if r1 == 17 else a18) if k1 == 0 else (e17 if r1 == 17 else e18)
        v2 = (a17 if r2 == 17 else a18) if k2 == 0 else (e17 if r2 == 17 else e18)
        if (((v1 >> b1) ^ (v2 >> b2)) & 1) != exp:
            return False
    return True


def main():
    req = json.loads(sys.stdin.read())
    # Precompute 18-step state terms for all 8 real live Standard-IV 2-block good pairs
    bases = []
    for cv_id, mx_hex in LIVE_8:
        b0 = [cv_id, 0x20261206] + [0] * 14
        cv = compress39(IV, b0)
        mx = list(struct.unpack(">16I", bytes.fromhex(mx_hex)))
        my = [(mx[i] + DELTA[i]) & M32 for i in range(16)]
        wx, Ax, Ex = trace_24(cv, mx)
        wy, Ay, Ey = trace_24(cv, my)
        dw18_23_zero = int(all(wx[r] == wy[r] for r in range(18, 24)))
        # Row 18 exact additive terms cx, cy, de, da
        rx = (Ax[14] + Ex[14] + S1(Ex[17]) + ch(Ex[17], Ex[16], Ex[15])) & M32
        ry = (Ay[14] + Ey[14] + S1(Ey[17]) + ch(Ey[17], Ey[16], Ey[15])) & M32
        cx = (-Ax[14] + S0(Ax[17]) + maj(Ax[17], Ax[16], Ax[15])) & M32
        cy = (-Ay[14] + S0(Ay[17]) + maj(Ay[17], Ay[16], Ay[15])) & M32
        de = (ry - rx) & M32
        da = (de + cy - cx) & M32
        f9_live = int(((s0((mx[9] + DELTA[9]) & M32) - s0(mx[9])) & M32) == T9)
        bases.append((Ax[17], Ex[17], cx, de, da, dw18_23_zero, f9_live))

    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        a17, e17, cx, de, da, dw_ok, f9_live = bases[tid % len(bases)]
        seed_bytes = bytes.fromhex(item["seed"])
        words = struct.unpack(">64I", hashlib.shake_256(seed_bytes + b"r39-smc").digest(256))
        c0_cell = 0
        c0_rel = 0
        un_cell = 0
        for xe in words:
            ye = (xe + de) & M32
            if ye != xe:
                continue
            xa = (xe + cx) & M32
            ya = (xa + da) & M32
            dx = xa ^ ya
            # C0_strict: a18 = "=u====...====" -> bit 30 is u (xa[30]=1, dx=0x40000000)
            if dx == 0x40000000 and ((xa >> 30) & 1) == 1:
                c0_cell += 1
                if rel18_ok(a17, e17, xa, xe):
                    c0_rel += 1
            # a18_un_e18fix: a18 = "un===...====" -> bit 31=u (xa[31]=1), bit 30=n (xa[30]=0), dx=0xc0000000
            elif dx == 0xc0000000 and ((xa >> 30) & 3) == 2:
                un_cell += 1
        out_trials.append({
            "trial": tid,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "dw18_23_zero": dw_ok,
                "f9_live_ok": f9_live,
                "row18_c0_cell_of_64": c0_cell,
                "row18_c0_rel18_of_64": c0_rel,
                "row18_un_cell_of_64": un_cell,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
