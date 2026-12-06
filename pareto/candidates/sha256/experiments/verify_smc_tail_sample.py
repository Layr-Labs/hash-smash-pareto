# -*- coding: utf-8 -*-
"""Organizer experiment: executable pure-Python reference of the complete 6-stage
(rows 18..23 importance resampling + rows 24..38 forward check) 5-carrier signed-disjoint
SMC estimator from smc39_r39_claw_verify_64.c on 8 real live Standard-IV 2-block good
pairs across all 3 W9 modes (Mode 1 frozen live mx[9], Mode 2 engine proj_A15-proj_B9,
Mode 0 uniform F9(W9)). Bounded executable-consistency check (reduced particle/draw count
for the 20s container limit; does not replace the 64-replicate full-scale C SMC dataset
embedded in proof.md Appendix A and makes no standalone full-attack cost claim)."""
import hashlib
import json
import math
import random
import struct
import sys

M32 = 0xFFFFFFFF
K39 = (
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
)
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
DELTA = (0, 0, 0, 0, 0, 0, 0, 0, 0x40000000, 0xf7801000, 0xc0000000, 0x0601dcd4, 0xffefe800, 0, 0, 0)
T8, T9 = 0x087ff000, 0x03010000

LIVE_8 = (
    (102048, "aa8fc33afc1859ccf73e4ea8a3dfc8e4d96524f26b2875bba5fa784991c5e1e092a4fd7eeec606e74b364eced6ec3e40e81e9d82aa6e62c3437687784890b65c"),
    (101282, "ac98c3be6dc1c5ae8b40120f4c4ad77872e368da1c58b80f9e9574377bf3ca9ea15e35f45cbceaa1ab330abef6e876c0e81e9d82aa6e62c3437687784890b65c"),
    (102051, "ab7fe332ae876e57c2646b5ea505a172cf6f66fb8cea750629f685074103d591211f4c9b1cc5e2c4b64acda6b6a876e8e81e9d82aa6e62c3437687784890b65c"),
    (100005, "ab98c35e754d11ed2096c16ab54ecb2158e10b7149ae5ec668d70b07baf0b6ebb180d141ed8ca6024e9ba1aa16ec7668e81e9d82aa6e62c3437687784890b65c"),
    (101284, "2c80bfb2140ff207e99347b9b8599eceb2b76e3dbb3f66895f64c5ae4b57f479266d0e5a0cb4ea5450d30afe16a8f6c0e81e9d82aa6e62c3437687784890b65c"),
    (100261, "ac89031ecf1f49178f0f47bc2a30f37e04f14653b74e30a76d534488e24c48404127a9d7989ca7189bc2124fb6e8bec0e81e9d82aa6e62c3437687784890b65c"),
    (102053, "2b863eb664c4c927bda63530dbd3672d9238b7870aeff2bbd9f5f05bf94b79ae2b8c50328dbec670c3a9c255f6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
    (101285, "2c679f4e08574c286160d875ecad1cbb05b4abc56c9e6231e6c3289ef57ca44395af2b7c7ae5ea574aa76213b6e8b6c0e81e9d82aa6e62c3437687784890b65c"),
)

REL18 = (
    (0, 17, 16, 0, 18, 16, 0), (0, 17, 24, 0, 18, 24, 0),
    (0, 17, 26, 0, 18, 26, 0), (0, 17, 30, 0, 18, 30, 0),
    (0, 18, 10, 0, 17, 21, 0), (0, 18, 7,  0, 18, 19, 1),
    (0, 18, 9,  0, 18, 18, 1), (1, 17, 5,  1, 18, 5,  0),
    (1, 17, 19, 1, 18, 19, 0),
)

CARRIER_SPECS = (
    ("C0_strict",     "=u==============================", "0=======0=====100==000=0=======0",
     "============u=============n=====", "======uu=======u================", "=u==============================", "=0==============================", 1),
    ("a18_un_e18fix", "un==============================", "0=======0=====100==000=0=======0",
     "============u=============n=====", "======uu=======u================", "=u==============================", "=0==============================", 0),
    ("e22_nn_e23z",   "=u==============================", "0=======0=====100==000=0=======0",
     "============u=============n=====", "======uu=======u================", "nn==============================", "=0==============================", 1),
    ("e22_un_e23f",   "=u==============================", "0=======0=====100==000=0=======0",
     "============u=============n=====", "======uu=======u================", "un==============================", "================================", 1),
    ("e20_7",         "=u==============================", "0=======0=====100==000=0=======0",
     "============u=============n=====", "=====unu=======u================", "=u==============================", "=0==============================", 1),
)


def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(x, y, z): return (x & y) ^ ((~x & M32) & z)
def maj(x, y, z): return (x & y) ^ (x & z) ^ (y & z)


def proj_A15(a):
    ab = (a | 0x5cc40a03) & (~0xa0081000 & M32)
    return ab | ((((ab >> 2) & 1) ^ 1) << 19) | (((ab >> 1) & 1) << 29) | (((ab >> 10) & 1) << 31)


def proj_B9(b):
    bb = b & (~0xa8cc1200 & M32)
    return bb | (((bb >> 2) & 1) << 19) | (((bb >> 1) & 1) << 29) | (((bb >> 10) & 1) << 31)


def parse_cell(p):
    fm = fv = xv = 0
    for i, c in enumerate(p):
        bit = 1 << (31 - i)
        if c in "01un": fm |= bit
        if c in "1u": fv |= bit
        if c in "un": xv |= bit
    return (fm, fv, xv, fm.bit_count())


def make_carrier(spec):
    eq = parse_cell("=" * 32)
    ca = {r: eq for r in range(18, 24)}
    ce = {r: eq for r in range(18, 24)}
    ca[18] = parse_cell(spec[1])
    ce[18] = parse_cell(spec[2])
    ce[19] = parse_cell(spec[3])
    ce[20] = parse_cell(spec[4])
    ce[22] = parse_cell(spec[5])
    ce[23] = parse_cell(spec[6])
    return (ca, ce, spec[7])


def add_realize(cell, d):
    fm, fv, xv, _ = cell
    car = 1
    for b in range(32):
        nxt = 0
        db = (d >> b) & 1
        fmb = (fm >> b) & 1
        fvb = (fv >> b) & 1
        xvb = (xv >> b) & 1
        if car & 1:
            if db == xvb:
                if fmb:
                    nxt |= 1 << (fvb & db)
                else:
                    nxt |= 1 | (1 << db)
        if car & 2:
            if (db ^ 1) == xvb:
                if fmb:
                    nxt |= 1 << (fvb | db)
                else:
                    nxt |= (1 << db) | 2
        car = nxt
        if not car:
            return False
    return True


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


def trace_pair(cv, mx):
    my = [(mx[i] + DELTA[i]) & M32 for i in range(16)]
    def tr(m):
        w = list(m) + [0] * 8
        for i in range(16, 24):
            w[i] = (s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32
        a = [0] * 28
        e = [0] * 28
        for i in range(4):
            a[3 - i] = cv[i]
            e[3 - i] = cv[4 + i]
        for r in range(24):
            t1 = (a[r] + e[r] + S1(e[r + 3]) + ch(e[r + 3], e[r + 2], e[r + 1]) + K39[r] + w[r]) & M32
            e[r + 4] = t1
            a[r + 4] = (t1 - a[r] + S0(a[r + 3]) + maj(a[r + 3], a[r + 2], a[r + 1])) & M32
        return (a, e, w)
    return (tr(mx), tr(my))


def sched_diff(tx, ty, row):
    wx, wy = tx[2], ty[2]
    return (s1(wy[row - 2]) - s1(wx[row - 2]) + wy[row - 7] - wx[row - 7]
            + s0(wy[row - 15]) - s0(wx[row - 15]) + DELTA[row - 16]) & M32


def rterms(tx, ty, row):
    ax, ex, _ = tx
    ay, ey, _ = ty
    r = row + 4
    rx = (ax[r - 4] + ex[r - 4] + S1(ex[r - 1]) + ch(ex[r - 1], ex[r - 2], ex[r - 3])) & M32
    ry = (ay[r - 4] + ey[r - 4] + S1(ey[r - 1]) + ch(ey[r - 1], ey[r - 2], ey[r - 3])) & M32
    cx = (-ax[r - 4] + S0(ax[r - 1]) + maj(ax[r - 1], ax[r - 2], ax[r - 3])) & M32
    cy = (-ay[r - 4] + S0(ay[r - 1]) + maj(ay[r - 1], ay[r - 2], ay[r - 3])) & M32
    dw = sched_diff(tx, ty, row)
    de = (ry - rx + dw) & M32
    da = (de + cy - cx) & M32
    return (cx, (rx + K39[row]) & M32, de, da, dw, cy)


def rel18_ok(ax, ex):
    for k1, r1, b1, k2, r2, b2, exp in REL18:
        v1 = ax[r1 + 4] if k1 == 0 else ex[r1 + 4]
        v2 = ax[r2 + 4] if k2 == 0 else ex[r2 + 4]
        if (((v1 >> b1) ^ (v2 >> b2)) & 1) != exp:
            return False
    return True


def run_smc_6stage(carrier, base_pair, live_w9, seed_bytes, n_part=8, stage_draws=(512, 8192, 6144, 128, 256, 8), fwd_n=64):
    ca, ce, use_rel18 = carrier
    rng = random.Random(seed_bytes)
    grb = rng.getrandbits
    part = [base_pair] * n_part
    log_c = 0.0
    stages_ok = 0
    min_pool = 999999
    for idx, row in enumerate(range(18, 24)):
        draws = stage_draws[idx]
        afm, afv, axv, _ = ca[row]
        efm, efv, exv, efb = ce[row]
        inv_efm = (~efm) & M32
        nxt_ca = ca[row + 1] if row < 23 else None
        nxt_ce = ce[row + 1] if row < 23 else None
        pool = []
        r = row + 4
        for p in part:
            tx, ty = p
            cx, rxk, de, da, dw, cy = rterms(tx, ty, row)
            if dw != 0:
                continue
            for _ in range(draws):
                xe = (grb(32) & inv_efm) | efv
                ye = (xe + de) & M32
                if (xe ^ ye) != exv:
                    continue
                xa = (xe + cx) & M32
                if (xa & afm) != afv:
                    continue
                ya = (xa + da) & M32
                if (xa ^ ya) != axv:
                    continue
                ax2, ex2, wx2 = tx[0][:], tx[1][:], tx[2][:]
                ay2, ey2, wy2 = ty[0][:], ty[1][:], ty[2][:]
                ex2[r] = xe
                wx2[row] = (xe - rxk) & M32
                ax2[r] = xa
                ey2[r] = ye
                wy2[row] = wx2[row]
                ay2[r] = (ye + cy) & M32
                if row == 18 and use_rel18 and not rel18_ok(ax2, ex2):
                    continue
                cand_x, cand_y = (ax2, ex2, wx2), (ay2, ey2, wy2)
                if row < 23:
                    _, _, nde, nda, ndw, _ = rterms(cand_x, cand_y, row + 1)
                    if ndw != 0 or not add_realize(nxt_ca, nda) or not add_realize(nxt_ce, nde):
                        continue
                if row < 22 and sched_diff(cand_x, cand_y, row + 2) != 0:
                    continue
                pool.append((cand_x, cand_y))
        cnt = len(pool)
        if cnt == 0:
            return (stages_ok, -999.0, 0, 0, 0, 0)
        stages_ok += 1
        if cnt < min_pool:
            min_pool = cnt
        log_c += math.log2(cnt / (n_part * draws)) - efb
        part = [pool[grb(32) % cnt] for _ in range(n_part)]

    # Forward rows 24..38 check across all 3 W9 modes (Mode 1 live, Mode 2 engine, Mode 0 uniform)
    m_hits = [0, 0, 0]
    for mode in (1, 2, 0):
        for _ in range(fwd_n):
            tx, ty = part[grb(32) % n_part]
            wx = tx[2][:24] + [0] * 15
            wy = ty[2][:24] + [0] * 15
            while True:
                w8 = grb(32)
                if ((s0((w8 + DELTA[8]) & M32) - s0(w8)) & M32) == T8:
                    wx[8] = w8
                    break
            if mode == 1:
                wx[9] = live_w9
            elif mode == 2:
                while True:
                    w9 = (proj_A15(grb(32)) - proj_B9(grb(32))) & M32
                    if ((s0((w9 + DELTA[9]) & M32) - s0(w9)) & M32) == T9:
                        wx[9] = w9
                        break
            else:
                while True:
                    w9 = grb(32)
                    if ((s0((w9 + DELTA[9]) & M32) - s0(w9)) & M32) == T9:
                        wx[9] = w9
                        break
            wy[8] = (wx[8] + DELTA[8]) & M32
            wy[9] = (wx[9] + DELTA[9]) & M32
            for r in range(24, 39):
                wx[r] = (s1(wx[r - 2]) + wx[r - 7] + s0(wx[r - 15]) + wx[r - 16]) & M32
                wy[r] = (s1(wy[r - 2]) + wy[r - 7] + s0(wy[r - 15]) + wy[r - 16]) & M32
            ax, ex, _ = tx
            ay, ey, _ = ty
            a0, b0, c0, d0, e0, f0, g0, h0 = ax[27], ax[26], ax[25], ax[24], ex[27], ex[26], ex[25], ex[24]
            a1, b1, c1, d1, e1, f1, g1, h1 = ay[27], ay[26], ay[25], ay[24], ey[27], ey[26], ey[25], ey[24]
            for r in range(24, 39):
                t1x = (h0 + S1(e0) + ch(e0, f0, g0) + K39[r] + wx[r]) & M32
                t2x = (S0(a0) + maj(a0, b0, c0)) & M32
                h0, g0, f0, e0, d0, c0, b0, a0 = g0, f0, e0, (d0 + t1x) & M32, c0, b0, a0, (t1x + t2x) & M32
                t1y = (h1 + S1(e1) + ch(e1, f1, g1) + K39[r] + wy[r]) & M32
                t2y = (S0(a1) + maj(a1, b1, c1)) & M32
                h1, g1, f1, e1, d1, c1, b1, a1 = g1, f1, e1, (d1 + t1y) & M32, c1, b1, a1, (t1y + t2y) & M32
            if a0 == a1 and b0 == b1 and c0 == c1 and d0 == d1 and e0 == e1 and f0 == f1 and g0 == g1 and h0 == h1:
                m_hits[mode] += 1
    return (stages_ok, round(log_c, 3), min_pool, m_hits[1], m_hits[2], m_hits[0])


def main():
    req = json.loads(sys.stdin.read())
    carriers = [make_carrier(sp) for sp in CARRIER_SPECS]
    bases = []
    for cv_id, mx_hex in LIVE_8:
        cv = compress39(IV, [cv_id, 0x20261206] + [0] * 14)
        mx = list(struct.unpack(">16I", bytes.fromhex(mx_hex)))
        bp = trace_pair(cv, mx)
        tx, ty = bp
        dw_ok = int(all(tx[2][r] == ty[2][r] for r in range(18, 24)))
        f9_ok = int(((s0((mx[9] + DELTA[9]) & M32) - s0(mx[9])) & M32) == T9)
        bases.append((bp, mx[9], dw_ok, f9_ok, rterms(tx, ty, 18)))

    out_trials = []
    for item in req["trials"]:
        tid = item["trial"]
        bp, live_w9, dw_ok, f9_ok, rt18 = bases[tid % len(bases)]
        seed_bytes = bytes.fromhex(item["seed"])
        if tid < 2:
            st_ok, log_c, mpool, h_m1, h_m2, h_m0 = run_smc_6stage(
                carriers[0], bp, live_w9, seed_bytes + b"smc6",
                n_part=16, stage_draws=(384, 5120, 4096, 128, 256, 8), fwd_n=64,
            )
            obs = {
                "dw18_23_zero": dw_ok,
                "f9_live_ok": f9_ok,
                "smc6_stages_ok": st_ok,
                "smc6_log2_p18_23_x100": int(round(log_c * 100)),
                "smc6_min_pool": mpool,
                "fwd39_hits_m1_m2_m0": h_m1 + h_m2 + h_m0,
            }
        else:
            cx, _, de, da, _, _ = rt18
            words = struct.unpack(">64I", hashlib.shake_256(seed_bytes + b"r39-smc").digest(256))
            c0_cell = c0_rel = un_cell = 0
            for xe in words:
                if ((xe + de) & M32) != xe:
                    continue
                xa = (xe + cx) & M32
                dx = xa ^ ((xa + da) & M32)
                if dx == 0x40000000 and ((xa >> 30) & 1) == 1:
                    c0_cell += 1
                    ax_tmp = bp[0][0][:]
                    ex_tmp = bp[0][1][:]
                    ax_tmp[22], ex_tmp[22] = xa, xe
                    if rel18_ok(ax_tmp, ex_tmp):
                        c0_rel += 1
                elif dx == 0xc0000000 and ((xa >> 30) & 3) == 2:
                    un_cell += 1
            obs = {
                "dw18_23_zero": dw_ok,
                "f9_live_ok": f9_ok,
                "row18_c0_cell_of_64": c0_cell,
                "row18_c0_rel18_of_64": c0_rel,
                "row18_un_cell_of_64": un_cell,
            }
        out_trials.append({
            "trial": tid,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))


if __name__ == "__main__":
    main()
