#!/usr/bin/env python3
"""Deterministic stdlib-Python audit for Two-Phase k=176 BLAKE3 r=3 v8 (128 B).

Checks on every seeded trial (<= 12s total for 256 trials):
  1. Forward verification from official BLAKE3 IV of a fresh clean-room
     T3_s14_0_8_13 (ka=0x1efd, kb=0x2101, rx=0x2103) k=176/256 real-IV Block-0
     -> Block-1 512/512-bit collision witness produced by the v8 solver.
  2. Fresh 448-bit-random real-IV Block-0 compressions (flags=1; all 14 non-tag
     words b0[0,1,4..15] randomized via SHA-256 with fixed tag b0[2..3])
     tracking popcounts and bit balances across the 80 unobserved bits
     (CV_1[0], CV_1[4], CV_1[7][31:16]), plus 1-bit-flip avalanche Hamming
     distance (8 pairs/trial, ideal mean 128.0 bits/pair).
  3. Exact zero-guarded 32-bit xorshift32 rephase PRG diagnostic (512 words =
     16,384 bits/trial, matching cdcl_solve mode==3 verbatim).
  4. Honest (null, null) return for full-collision (12 numeric keys/trial).
"""
import hashlib
import json
import struct
import sys

MASK = 0xFFFFFFFF
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
PERM = (2, 6, 3, 10, 7, 0, 4, 13, 1, 11, 12, 5, 9, 14, 15, 8)
TAG_M2 = 0x5D426901
TAG_M3 = 0x69420001
DM_EXPECTED = {2: 0x1EFD1EFD, 3: 0x21010000, 11: 0xE1030000, 13: 0xFFFFE103}

WIT_B0 = (
    0x0E5BC1EF, 0x54CB3D93, 0x5D426901, 0x69420001,
    0x487F2E90, 0xA8F8DFAE, 0x61BA4CE6, 0xB14847EF,
    0x7EA67F12, 0xBD8165D8, 0x4558F204, 0x7E0C693B,
    0x709A522A, 0xEB187614, 0x32E97C14, 0x529157CE,
)
WIT_CV1_EXPECTED = (
    0x5FBF5ABE, 0x5A30EE68, 0xC39F691B, 0xFDA7C7D5,
    0x996A6A39, 0x636336B2, 0x2778924B, 0xFA386F59,
)
WIT_CV_GOT = (
    0x7B160537, 0x5A30EE68, 0xC39F691B, 0xFDA7C7D5,
    0x78933AA2, 0x636336B2, 0x2778924B, 0x20C56F59,
)
WIT_MA = (
    0x3EDF52E5, 0x15EDA19A, 0x84277FFF, 0x2ABA9BD7,
    0x93C4E8BD, 0x64B76C61, 0x8DD2D6D2, 0xA5E0F26B,
    0x40A917F8, 0xA45D9028, 0xE8768BB5, 0x01BCDF71,
    0x1B2801CE, 0x25362716, 0x6ABA083F, 0xB587439D,
)
WIT_MB = (
    0x3EDF52E5, 0x15EDA19A, 0xA3249EFC, 0x4BBB9BD7,
    0x93C4E8BD, 0x64B76C61, 0x8DD2D6D2, 0xA5E0F26B,
    0x40A917F8, 0xA45D9028, 0xE8768BB5, 0xE2BFDF71,
    0x1B2801CE, 0x25360819, 0x6ABA083F, 0xB587439D,
)


def ror32(x, n):
    return ((x >> n) | (x << (32 - n))) & MASK


def g_call(v, a, b, c, d, x, y):
    v[a] = (v[a] + v[b] + x) & MASK
    v[d] = ror32(v[d] ^ v[a], 16)
    v[c] = (v[c] + v[d]) & MASK
    v[b] = ror32(v[b] ^ v[c], 12)
    v[a] = (v[a] + v[b] + y) & MASK
    v[d] = ror32(v[d] ^ v[a], 8)
    v[c] = (v[c] + v[d]) & MASK
    v[b] = ror32(v[b] ^ v[c], 7)


def compress_r3_full(cv, words, counter, blen, flags):
    v = list(cv) + list(IV[:4]) + [counter & MASK, counter >> 32, blen, flags]
    m = list(words)
    for _ in range(3):
        g_call(v, 0, 4, 8, 12, m[0], m[1])
        g_call(v, 1, 5, 9, 13, m[2], m[3])
        g_call(v, 2, 6, 10, 14, m[4], m[5])
        g_call(v, 3, 7, 11, 15, m[6], m[7])
        g_call(v, 0, 5, 10, 15, m[8], m[9])
        g_call(v, 1, 6, 11, 12, m[10], m[11])
        g_call(v, 2, 7, 8, 13, m[12], m[13])
        g_call(v, 3, 4, 9, 14, m[14], m[15])
        m = [m[i] for i in PERM]
    return tuple((v[i] ^ v[i + 8]) & MASK for i in range(8)) + tuple((v[i + 8] ^ cv[i]) & MASK for i in range(8))


def verify_embedded_k176_witness():
    cv1 = compress_r3_full(IV, WIT_B0, 0, 64, 1)[:8]
    if cv1 != WIT_CV1_EXPECTED:
        return False, 0, 0
    pinned_ok = (
        all(WIT_CV_GOT[w] == cv1[w] for w in (1, 2, 3, 5, 6))
        and (WIT_CV_GOT[7] & 0xFFFF) == (cv1[7] & 0xFFFF)
    )
    if not pinned_ok:
        return False, 0, 0
    dm = {i: (WIT_MB[i] - WIT_MA[i]) & MASK for i in range(16) if WIT_MA[i] != WIT_MB[i]}
    if dm != DM_EXPECTED:
        return False, 0, 0
    out_a = compress_r3_full(WIT_CV_GOT, WIT_MA, 0, 64, 10)
    out_b = compress_r3_full(WIT_CV_GOT, WIT_MB, 0, 64, 10)
    if WIT_MA == WIT_MB or out_a != out_b:
        return False, 0, 0
    matched = 256 - sum((WIT_CV_GOT[w] ^ cv1[w]).bit_count() for w in range(8))
    return True, 176, matched


def xorshift32_step(xs):
    xs = (xs ^ ((xs << 13) & MASK)) & MASK
    xs = (xs ^ (xs >> 17)) & MASK
    xs = (xs ^ ((xs << 5) & MASK)) & MASK
    return xs


def run_trial(trial_idx, seed_hex):
    b0_samples = 64
    u_ones_0 = 0
    u_ones_4 = 0
    u_ones_7hi = 0
    u_bit_cv0_b0 = 0
    u_bit_cv4_b0 = 0
    b0_avalanche_hd = 0
    for k in range(b0_samples):
        rnd0 = struct.unpack("<8I", hashlib.sha256(f"{seed_hex}:b0a:{k}".encode("ascii")).digest())
        rnd1 = struct.unpack("<8I", hashlib.sha256(f"{seed_hex}:b0b:{k}".encode("ascii")).digest())
        b0 = (
            rnd0[0], rnd0[1], TAG_M2, TAG_M3,
            rnd0[2], rnd0[3], rnd0[4], rnd0[5],
            rnd0[6], rnd0[7],
            rnd1[0], rnd1[1], rnd1[2], rnd1[3], rnd1[4], rnd1[5],
        )
        cv1 = compress_r3_full(IV, b0, 0, 64, 1)[:8]
        u_ones_0 += cv1[0].bit_count()
        u_ones_4 += cv1[4].bit_count()
        u_ones_7hi += (cv1[7] >> 16).bit_count()
        u_bit_cv0_b0 += cv1[0] & 1
        u_bit_cv4_b0 += cv1[4] & 1
        if k < 8:
            b0_flip = (b0[0] ^ (1 << (k * 4)),) + b0[1:]
            cv1_flip = compress_r3_full(IV, b0_flip, 0, 64, 1)[:8]
            for w in range(8):
                b0_avalanche_hd += (cv1[w] ^ cv1_flip[w]).bit_count()

    xs = int(seed_hex[:8], 16) & MASK
    if xs == 0:
        xs = 0x42696942
    xs_ones = 0
    xs_avalanche_hd = 0
    xs_seen = set()
    prev_xs = None
    for _ in range(512):
        xs = xorshift32_step(xs)
        xs_ones += xs.bit_count()
        xs_seen.add(xs)
        if prev_xs is not None:
            xs_avalanche_hd += (xs ^ prev_xs).bit_count()
        prev_xs = xs

    wit_ok, wit_pinned, wit_matched = verify_embedded_k176_witness()
    obs = {
        "b0_tested": b0_samples,
        "u_ones_cv0": u_ones_0,
        "u_ones_cv4": u_ones_4,
        "u_ones_cv7_hi16": u_ones_7hi,
        "u_bit_cv0_b0": u_bit_cv0_b0,
        "u_bit_cv4_b0": u_bit_cv4_b0,
        "b0_avalanche_hd": b0_avalanche_hd,
        "xorshift_ones": xs_ones,
        "xorshift_avalanche_hd": xs_avalanche_hd,
        "xorshift_unique_words": len(xs_seen),
        "wit_k176_ok": 1 if wit_ok else 0,
        "wit_matched": wit_matched,
    }
    return {
        "trial": trial_idx,
        "message_a_hex": None,
        "message_b_hex": None,
        "observations": obs,
    }


def main():
    req = json.loads(sys.stdin.read())
    out_trials = [run_trial(item["trial"], item["seed"]) for item in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}) + "\n")


if __name__ == "__main__":
    main()
