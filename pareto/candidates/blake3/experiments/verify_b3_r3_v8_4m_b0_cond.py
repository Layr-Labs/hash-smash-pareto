#!/usr/bin/env python3
"""Live organizer-seeded conditional & dependence Block-0 audit for BLAKE3 r=3 v8_4m.

Matches run_blake3_r3_kpin_attack() verbatim across 256 x 1,024 = 262,144 fresh
128-bit sequential-counter Block-0 compressions (~6.5 s total, < 20 s limit):
  - Filters LIVE on (cv1[5] & 0xFF) == 0xB2 (exp 1,024 hits total) AND
    (cv1[5] & 0xFFFF) == 0x36B2 (exp 4.0 hits total).
  - Records hit_lo8 and hit_lo8_sq per window so exact Poisson Fano dispersion
    V/M = (E[h^2] - E[h]^2) / E[h] (ideal 1.00) is directly computable across
    all 256 sequential-counter windows (H3 / H5).
  - Records live lag-1/2/4/8 LSB match counts on (cv1[5] & 1) across consecutive
    sequential-counter steps (exp 511.5 / 511.0 / 510.0 / 508.0 per window) to
    audit short- and medium-range sequential-counter dependence (H5).
  - Records conditional popcounts and LSBs of ALL u=48 unobserved bits (CV_1[0],
    CV_1[2][15:0]) conditioned on (cv1[5] & 0xFF) == 0xB2 (H1), 8 counter-bit-flip
    avalanche pairs, charged flags=2 phase_seed 3R derivation (zero CV_1[U]
    access), and 512-word zero-guarded xorshift32 balance/uniqueness (H4).
  - Schema note: python-message-pairs-v1 allows only 'full-collision' or
    'digest-xor-mask'; this diagnostic intentionally returns (null, null) on
    every trial (no full-collision pair is claimed). 16 numeric keys/trial.
"""
import hashlib
import json
import struct
import sys

M = 0xFFFFFFFF
IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7 = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
TAG_M2 = 0x5D426901
TAG_M3 = 0x69420001
CV5_LO8 = 0xB2
CV5_LO16 = 0x36B2


def comp_r3(cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7,
            m0, m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12, m13, m14, m15,
            flags):
    v0, v1, v2, v3, v4, v5, v6, v7 = cv0, cv1, cv2, cv3, cv4, cv5, cv6, cv7
    v8, v9, v10, v11, v12, v13, v14, v15 = 0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A, 0, 0, 64, flags
    for _ in range(3):
        v0=(v0+v4+m0)&M; t=v12^v0; v12=((t>>16)|(t<<16))&M; v8=(v8+v12)&M; t=v4^v8; v4=((t>>12)|(t<<20))&M; v0=(v0+v4+m1)&M; t=v12^v0; v12=((t>>8)|(t<<24))&M; v8=(v8+v12)&M; t=v4^v8; v4=((t>>7)|(t<<25))&M
        v1=(v1+v5+m2)&M; t=v13^v1; v13=((t>>16)|(t<<16))&M; v9=(v9+v13)&M; t=v5^v9; v5=((t>>12)|(t<<20))&M; v1=(v1+v5+m3)&M; t=v13^v1; v13=((t>>8)|(t<<24))&M; v9=(v9+v13)&M; t=v5^v9; v5=((t>>7)|(t<<25))&M
        v2=(v2+v6+m4)&M; t=v14^v2; v14=((t>>16)|(t<<16))&M; v10=(v10+v14)&M; t=v6^v10; v6=((t>>12)|(t<<20))&M; v2=(v2+v6+m5)&M; t=v14^v2; v14=((t>>8)|(t<<24))&M; v10=(v10+v14)&M; t=v6^v10; v6=((t>>7)|(t<<25))&M
        v3=(v3+v7+m6)&M; t=v15^v3; v15=((t>>16)|(t<<16))&M; v11=(v11+v15)&M; t=v7^v11; v7=((t>>12)|(t<<20))&M; v3=(v3+v7+m7)&M; t=v15^v3; v15=((t>>8)|(t<<24))&M; v11=(v11+v15)&M; t=v7^v11; v7=((t>>7)|(t<<25))&M
        v0=(v0+v5+m8)&M; t=v15^v0; v15=((t>>16)|(t<<16))&M; v10=(v10+v15)&M; t=v5^v10; v5=((t>>12)|(t<<20))&M; v0=(v0+v5+m9)&M; t=v15^v0; v15=((t>>8)|(t<<24))&M; v10=(v10+v15)&M; t=v5^v10; v5=((t>>7)|(t<<25))&M
        v1=(v1+v6+m10)&M; t=v12^v1; v12=((t>>16)|(t<<16))&M; v11=(v11+v12)&M; t=v6^v11; v6=((t>>12)|(t<<20))&M; v1=(v1+v6+m11)&M; t=v12^v1; v12=((t>>8)|(t<<24))&M; v11=(v11+v12)&M; t=v6^v11; v6=((t>>7)|(t<<25))&M
        v2=(v2+v7+m12)&M; t=v13^v2; v13=((t>>16)|(t<<16))&M; v8=(v8+v13)&M; t=v7^v8; v7=((t>>12)|(t<<20))&M; v2=(v2+v7+m13)&M; t=v13^v2; v13=((t>>8)|(t<<24))&M; v8=(v8+v13)&M; t=v7^v8; v7=((t>>7)|(t<<25))&M
        v3=(v3+v4+m14)&M; t=v14^v3; v14=((t>>16)|(t<<16))&M; v9=(v9+v14)&M; t=v4^v9; v4=((t>>12)|(t<<20))&M; v3=(v3+v4+m15)&M; t=v14^v3; v14=((t>>8)|(t<<24))&M; v9=(v9+v14)&M; t=v4^v9; v4=((t>>7)|(t<<25))&M
        m0,m1,m2,m3,m4,m5,m6,m7,m8,m9,m10,m11,m12,m13,m14,m15 = m2,m6,m3,m10,m7,m0,m4,m13,m1,m11,m12,m5,m9,m14,m15,m8
    return v0^v8, v1^v9, v2^v10, v3^v11, v4^v12, v5^v13, v6^v14, v7^v15


def run_trial(t_idx, seed_hex):
    s = struct.unpack("<8I", hashlib.sha256(seed_hex.encode("ascii")).digest())
    m4, m5, m6, m7, m8, m9, m10, m11 = s
    c0, c1, c12, c13 = 0, 0, 0, 0
    b0_samples = 1024
    hit_lo8 = 0
    hit_lo16 = 0
    cond_u_ones_cv0 = 0
    cond_u_ones_cv2lo = 0
    cond_u_bit0_cv0 = 0
    cond_u_bit0_cv2 = 0
    lag1_eq = 0
    lag2_eq = 0
    lag4_eq = 0
    lag8_eq = 0
    hist = 0
    b0_avalanche_hd = 0
    phase_seed_ones = 0
    last_phase_seed = (s[0] ^ t_idx ^ 0x42696942) & M

    for k in range(b0_samples):
        c0 = (c0 + 1) & M
        if c0 == 0:
            c1 = (c1 + 1) & M
            if c1 == 0:
                c12 = (c12 + 1) & M
                if c12 == 0:
                    c13 = (c13 + 1) & M
        o0, o1, o2, o3, o4, o5, o6, o7 = comp_r3(
            IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7,
            c0, c1, TAG_M2, TAG_M3, m4, m5, m6, m7, m8, m9, m10, m11, c12, c13, 0, 0,
            1,
        )
        b = o5 & 1
        if k >= 1:
            lag1_eq += (b == (hist & 1))
        if k >= 2:
            lag2_eq += (b == ((hist >> 1) & 1))
        if k >= 4:
            lag4_eq += (b == ((hist >> 3) & 1))
        if k >= 8:
            lag8_eq += (b == ((hist >> 7) & 1))
        hist = ((hist << 1) | b) & 0xFF

        if (o5 & 0xFF) == CV5_LO8:
            hit_lo8 += 1
            cond_u_ones_cv0 += o0.bit_count()
            cond_u_ones_cv2lo += (o2 & 0xFFFF).bit_count()
            cond_u_bit0_cv0 += o0 & 1
            cond_u_bit0_cv2 += o2 & 1
            ps = comp_r3(
                0, o1, o2 & 0xFFFF0000, o3, o4, o5, o6, o7,
                hit_lo8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
                2,
            )[0]
            phase_seed_ones += ps.bit_count()
            last_phase_seed = ps
            if (o5 & 0xFFFF) == CV5_LO16:
                hit_lo16 += 1
        if k < 8:
            f = comp_r3(
                IV0, IV1, IV2, IV3, IV4, IV5, IV6, IV7,
                c0 ^ (1 << (k * 4)), c1, TAG_M2, TAG_M3, m4, m5, m6, m7, m8, m9, m10, m11, c12, c13, 0, 0,
                1,
            )
            b0_avalanche_hd += (
                (o0 ^ f[0]).bit_count() + (o1 ^ f[1]).bit_count()
                + (o2 ^ f[2]).bit_count() + (o3 ^ f[3]).bit_count()
                + (o4 ^ f[4]).bit_count() + (o5 ^ f[5]).bit_count()
                + (o6 ^ f[6]).bit_count() + (o7 ^ f[7]).bit_count()
            )

    xs = (last_phase_seed ^ 0x42696942) & M
    if xs == 0:
        xs = 0x42696942
    xs_ones = 0
    xs_seen = set()
    for _ in range(512):
        xs = (xs ^ ((xs << 13) & M)) & M
        xs = (xs ^ (xs >> 17)) & M
        xs = (xs ^ ((xs << 5) & M)) & M
        xs_ones += xs.bit_count()
        xs_seen.add(xs)

    return {
        "trial": t_idx,
        "message_a_hex": None,
        "message_b_hex": None,
        "observations": {
            "b0_tested": b0_samples,
            "hit_lo8": hit_lo8,
            "hit_lo8_sq": hit_lo8 * hit_lo8,
            "hit_lo16": hit_lo16,
            "cond_u_ones_cv0": cond_u_ones_cv0,
            "cond_u_ones_cv2lo": cond_u_ones_cv2lo,
            "cond_u_bit0_cv0": cond_u_bit0_cv0,
            "cond_u_bit0_cv2": cond_u_bit0_cv2,
            "lag1_eq_cv5_b0": lag1_eq,
            "lag2_eq_cv5_b0": lag2_eq,
            "lag4_eq_cv5_b0": lag4_eq,
            "lag8_eq_cv5_b0": lag8_eq,
            "b0_avalanche_hd": b0_avalanche_hd,
            "phase_seed_ones": phase_seed_ones,
            "xorshift_ones": xs_ones,
            "xorshift_unique_words": len(xs_seen),
        },
    }


def main():
    req = json.loads(sys.stdin.read())
    out_trials = [run_trial(item["trial"], item["seed"]) for item in req["trials"]]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}) + "\n")


if __name__ == "__main__":
    main()
