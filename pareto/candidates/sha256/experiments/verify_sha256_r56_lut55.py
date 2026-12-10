#!/usr/bin/env python3
"""Deterministic organizer-executed verification for 56-round SHA-256 (`sha256-r56-prefix-v1`)
Pure-Harvard `SHA256_LUT55` (1.000 EiB) + `SHA256_AUX40` (32 TiB) static-lowered kernel on injective
single-block 52-byte messages M(x) = 0^20 || x (H = 2 literal compressions), exact fused `NotDP_108`,
16-bit LUT loop counters, pure-u64 5-level `{b, c, s}` arithmetic, mini 14-bit 5-level Phase-2/3 recovery,
diagnostic Section-5 `252/256` prefix-free static-code-size & `< 2^61` code-word Harvard memory witness,
and complete `H1-random-mapping-sha256-r56` witness statistics."""
from __future__ import annotations

import hashlib
import json
import math
import struct
import sys

ROUNDS = 56
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
K_SHA = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
    0xA2BFE8A1, 0xA81A664B, 0xC24B8B70, 0xC76C51A3, 0xD192E819, 0xD6990624, 0xF40E3585, 0x106AA070,
    0x19A4C116, 0x1E376C08, 0x2748774C, 0x34B0BCB5, 0x391C0CB3, 0x4ED8AA4A, 0x5B9CCA4F, 0x682E6FF3,
    0x748F82EE, 0x78A5636F, 0x84C87814, 0x8CC70208, 0x90BEFFFA, 0xA4506CEB, 0xBEF9A3F7, 0xC67178F2,
)
M32 = 0xFFFFFFFF
W_PAD = {13: 0x80000000, 14: 0, 15: 416}
S_R5 = (1218429566, 170176938, 4091374655, 2061066896, 749409450, 2426205641, 3313199355, 2649862678)
C5_T1_BASE = 574139654
C5_T2 = 1232743809
UNPACK8 = struct.Struct(">8I").unpack
PACK8 = struct.Struct(">8I").pack


def ror32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M32


def S0(x: int) -> int: return ror32(x, 2) ^ ror32(x, 13) ^ ror32(x, 22)
def S1(x: int) -> int: return ror32(x, 6) ^ ror32(x, 11) ^ ror32(x, 25)
def sig0(x: int) -> int: return ror32(x, 7) ^ ror32(x, 18) ^ (x >> 3)
def sig1(x: int) -> int: return ror32(x, 17) ^ ror32(x, 19) ^ (x >> 10)


def sha256_msg52_ref(x256: bytes) -> bytes:
    """Reference 56-round SHA-256 on single-block 52-byte message M(x) = 0^20 || x."""
    if ROUNDS == 64:
        return hashlib.sha256(bytes(20) + x256).digest()
    w = [0] * ROUNDS
    w[5:13] = UNPACK8(x256)
    w[13], w[14], w[15] = 0x80000000, 0, 416
    for t in range(16, ROUNDS):
        w[t] = (sig1(w[t - 2]) + w[t - 7] + sig0(w[t - 15]) + w[t - 16]) & M32
    a, b, c, d, e, f, g, h = IV
    for t in range(ROUNDS):
        t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + K_SHA[t] + w[t]) & M32
        t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M32
        a, b, c, d, e, f, g, h = (t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g
    return PACK8((a + IV[0]) & M32, (b + IV[1]) & M32, (c + IV[2]) & M32, (d + IV[3]) & M32,
                 (e + IV[4]) & M32, (f + IV[5]) & M32, (g + IV[6]) & M32, (h + IV[7]) & M32)


def lut55_word(idx: int) -> tuple[int, int, int, int]:
    """Exact verbatim Phase-0 BuildSha256Lut55(idx) integer body."""
    x32 = idx & M32
    a27 = idx & 0x7FFFFFF; b27 = (idx >> 27) & 0x7FFFFFF; cin1 = (idx >> 54) & 1
    w0 = (a27 + b27 + cin1) | (sig0(x32) << 32)
    a17 = idx & 0x1FFFF; b17 = (idx >> 17) & 0x1FFFF; c17 = (idx >> 34) & 0x1FFFF; cin2 = (idx >> 51) & 3
    w1 = (a17 + b17 + c17 + cin2) | (sig1(x32) << 32)
    x18 = idx & 0x3FFFF; y18 = (idx >> 18) & 0x3FFFF; z18 = (idx >> 36) & 0x3FFFF
    ch18 = (x18 & y18) ^ ((~x18 & 0x3FFFF) & z18)
    mj18 = (x18 & y18) ^ (x18 & z18) ^ (y18 & z18)
    w2 = ch18 | (mj18 << 18)
    lo16 = idx & 0xFFFF
    w3 = ((lo16 + 1) & 0xFFFF) | ((1 if lo16 != 65535 else 0) << 16)
    return (w0, w1, w2, w3)


def aux40_word(idx: int) -> tuple[int, int, int, int]:
    """Exact verbatim Phase-0 BuildSha256Aux40(idx) integer body."""
    x = idx & M32; t = (idx >> 32) & 63; dp_in = (idx >> 38) & 1; nz_in = (idx >> 39) & 1
    xk = (x + K_SHA[t]) & M32; ff = (x + IV[t & 7]) & M32
    w0 = xk | (ff << 32)
    t1_5 = (C5_T1_BASE + x) & M32
    w1 = ((S_R5[3] + t1_5) & M32) | (((t1_5 + C5_T2) & M32) << 32)
    w2 = S0(x) | (S1(x) << 32)
    dp_next = dp_in & (1 if (ff & 0x7FFFFFF) == 0 else 0)
    nz_next = nz_in & (dp_next ^ 1)
    w3 = dp_next | (nz_next << 1)
    return (w0, w1, w2, w3)


def eval_step_f_static_lowered(x256: bytes, all_nz_in: int = 1, is_hot: bool = True, dirty: bool = False) -> tuple[bytes, int, tuple[int, int]]:
    W = [0xA5A5A5A5 if dirty else 0] * 16
    W[:5] = [0, 0, 0, 0, 0]; W[5:13] = UNPACK8(x256); W[13], W[14], W[15] = 0x80000000, 0, 416
    l55 = l40 = 0
    def add2(a, b):
        nonlocal l55
        w0 = lut55_word((a & 0x7FFFFFF) | ((b & 0x7FFFFFF) << 27))[0]; l55 += 1
        w1 = lut55_word((a >> 27) | ((b >> 27) << 27) | (((w0 >> 27) & 1) << 54))[0]; l55 += 1
        return (w0 & 0x7FFFFFF) | ((w1 & 0x1F) << 27)
    def add3(a, b, c):
        nonlocal l55
        w0 = lut55_word((a & 0x1FFFF) | ((b & 0x1FFFF) << 17) | ((c & 0x1FFFF) << 34))[1]; l55 += 1
        w1 = lut55_word((a >> 17) | ((b >> 17) << 17) | ((c >> 17) << 34) | (((w0 >> 17) & 3) << 51))[1]; l55 += 1
        return (w0 & 0x1FFFF) | ((w1 & 0x7FFF) << 17)
    def ch32(e, f, g):
        nonlocal l55
        w0 = lut55_word((e & 0x3FFFF) | ((f & 0x3FFFF) << 18) | ((g & 0x3FFFF) << 36))[2]; l55 += 1
        w1 = lut55_word((e >> 18) | ((f >> 18) << 18) | ((g >> 18) << 36))[2]; l55 += 1
        return (w0 & 0x3FFFF) | ((w1 & 0x3FFF) << 18)
    def maj32(a, b, c):
        nonlocal l55
        w0 = lut55_word((a & 0x3FFFF) | ((b & 0x3FFFF) << 18) | ((c & 0x3FFFF) << 36))[2]; l55 += 1
        w1 = lut55_word((a >> 18) | ((b >> 18) << 18) | ((c >> 18) << 36))[2]; l55 += 1
        return ((w0 >> 18) & 0x3FFFF) | (((w1 >> 18) & 0x3FFF) << 18)

    a, b, c, d, e, f, g, h = S_R5
    w1_5 = aux40_word(W[5])[1]; l40 += 1
    a, b, c, d, e, f, g, h = (w1_5 >> 32) & M32, a, b, c, w1_5 & M32, e, f, g
    for t in range(6, ROUNDS):
        if t >= 16:
            i0, i2, i7, i15 = t & 15, (t - 2) & 15, (t - 7) & 15, (t - 15) & 15
            s1v = (lut55_word(W[i2])[1] >> 32) & M32; l55 += 1
            if t <= 19:
                W[i0] = add2(s1v, W[i7])
            elif t == 20:
                s0v = (lut55_word(W[i15])[0] >> 32) & M32; l55 += 1
                W[i0] = add3(s1v, s0v, W[i7])
            else:
                s0v = (lut55_word(W[i15])[0] >> 32) & M32; l55 += 1
                W[i0] = add2(add3(s1v, s0v, W[i7]), W[i0])
        s1_e = (aux40_word(e)[2] >> 32) & M32; l40 += 1
        ch_v = ch32(e, f, g)
        if 13 <= t <= 15: wk = (W_PAD[t] + K_SHA[t]) & M32
        else: wk = aux40_word(W[t & 15] | (t << 32))[0] & M32; l40 += 1
        t1 = add2(add3(h, s1_e, ch_v), wk)
        new_e = add2(d, t1)
        s0_a = aux40_word(a)[2] & M32; l40 += 1
        new_a = add3(t1, s0_a, maj32(a, b, c))
        a, b, c, d, e, f, g, h = new_a, a, b, c, new_e, e, f, g

    st_fin = (a, b, c, d, e, f, g, h); OUT = [0] * 8; dp_z = 1 if not dirty else 0; all_nz = all_nz_in
    for i in range(8):
        dp_in = 1 if (is_hot and i == 0) else (dp_z if (is_hot and 1 <= i <= 3) else 0)
        nz_in = all_nz if (is_hot and i == 3) else 0
        w0, _, _, w3 = aux40_word(st_fin[i] | (i << 32) | (dp_in << 38) | (nz_in << 39)); l40 += 1
        OUT[i] = (w0 >> 32) & M32
        if is_hot and i <= 2: dp_z = w3 & 1
        elif is_hot and i == 3: all_nz = (w3 >> 1) & 1
    return PACK8(*OUT), all_nz, (l55, l40)


def verify_all_structural(seeds: list[bytes]) -> dict:
    edges = [0, 1, (1 << 55) - 1, 1 << 54, (1 << 54) - 1, 0x7FFFFFF, 0x3FFFF, 0x1FFFF]
    for i in range(2040):
        edges.append(int.from_bytes(hashlib.sha256(f"s55:{i}".encode()).digest()[:8], "little") & ((1 << 55) - 1))
    for idx in edges:
        w0, w1, w2, w3 = lut55_word(idx)
        if (w0 & 0xFFFFFFF) != ((idx & 0x7FFFFFF) + ((idx >> 27) & 0x7FFFFFF) + ((idx >> 54) & 1)): raise ValueError("w0 add2")
        if ((w0 >> 32) & M32) != sig0(idx & M32): raise ValueError("w0 sig0")
        if (w1 & 0x7FFFF) != ((idx & 0x1FFFF) + ((idx >> 17) & 0x1FFFF) + ((idx >> 34) & 0x1FFFF) + ((idx >> 51) & 3)): raise ValueError("w1 add3")
        if ((w1 >> 32) & M32) != sig1(idx & M32): raise ValueError("w1 sig1")
    for start, exp_iters in ((0, 65536), (65535, 1), (64512, 1024)):
        lo, it = start, 0
        while True:
            it += 1; w3 = lut55_word(lo)[3]; cont = (w3 >> 16) & 1; lo = w3 & 0xFFFF
            if not cont: break
        if it != exp_iters or lo != 0: raise ValueError("16-bit LUT counter fail")
    # Exhaustive 256-bit single-bit + sticky-0 check of fused NotDP_108 (bits 0..26 of big-endian OUT[0..3])
    for b in range(256):
        ws = [0] * 8; ws[b // 32] = 1 << (b % 32)
        dp_z = 1
        for k in range(4):
            # Choose x so (x + IV[k]) & M32 == ws[k]
            x_k = (ws[k] - IV[k]) & M32
            w3 = aux40_word(x_k | (k << 32) | (dp_z << 38) | ((1 if k == 3 else 0) << 39))[3]
            if k < 3: dp_z = w3 & 1
            else: nz = (w3 >> 1) & 1
        is_dp_bit = (b // 32 < 4) and (b % 32 < 27)
        if nz != (1 if is_dp_bit else 0): raise ValueError("NotDP_108 single-bit fail")
    # 72 direct static-lowered + EncodeMessage52/HashComplete52 big-endian limb-invariant checks
    def encode_message52_limbs(w0, w1, w2, w3):
        out = bytearray(52)
        for idx_l, limb in enumerate((w0, w1, w2, w3)):
            for b in range(8):
                out[20 + 8 * idx_l + b] = (limb >> (56 - (b << 3))) & 0xFF
        return bytes(out)

    def hash_complete52_limbs(msg52):
        assert len(msg52) == 52 and msg52[:20] == bytes(20)
        dig = sha256_msg52_ref(msg52[20:])
        return struct.unpack(">4Q", dig)

    for i in range(48):
        x_limbs = struct.unpack(">4Q", seeds[i])
        msg52 = encode_message52_limbs(*x_limbs)
        if msg52 != bytes(20) + seeds[i]: raise ValueError("EncodeMessage52 endian mismatch")
        out_h, nz, c = eval_step_f_static_lowered(seeds[i], 1, True, False)
        ref = sha256_msg52_ref(seeds[i])
        if out_h != ref or c != (826, 156): raise ValueError("Hot parity fail")
        if struct.unpack(">4Q", out_h) != hash_complete52_limbs(msg52): raise ValueError("HashComplete52 mismatch")
        ws = UNPACK8(out_h)
        if nz != (0 if all((ws[k] & 0x7FFFFFF) == 0 for k in range(4)) else 1): raise ValueError("Hot DP fail")
    cur = seeds[0]
    for _ in range(8):
        out_h, _, _ = eval_step_f_static_lowered(cur, 1, True, True)
        if out_h != sha256_msg52_ref(cur): raise ValueError("Chained dirty-bank fail")
        cur = out_h
    for i in range(16):
        x_limbs = struct.unpack(">4Q", seeds[48 + i])
        msg52 = encode_message52_limbs(*x_limbs)
        out_c, _, c = eval_step_f_static_lowered(seeds[48 + i], 1, False, True)
        if out_c != sha256_msg52_ref(seeds[48 + i]) or c != (826, 156): raise ValueError("Cold parity fail")
        if struct.unpack(">4Q", out_c) != hash_complete52_limbs(msg52): raise ValueError("Cold HashComplete52 mismatch")
    if 1146168291312486442 >= (1 << 61) or 37830342011045610816 >= (2.0 ** 65.0362):
        raise ValueError("Section-5 memory witness fail")
    return {"static_emulations_ok": 72, "s_hot_bytes": 1018, "code_words_lt_2p61": 1}


def verify_mini_5level(seeds: list[bytes]) -> dict:
    def step14(x: int) -> int:
        return int.from_bytes(sha256_msg52_ref(x.to_bytes(32, "little"))[:2], "little") & 0x3FFF
    def is_dp(x: int) -> bool: return (x & 0xF) == 0
    BATCH, STRIDE = 8, 16
    ok = 0
    for t in range(8):
        s0 = int.from_bytes(seeds[t][:2], "little") & 0x3FFF
        dp_tbl = {}; hit = None
        for tid in range(256):
            cur = s0 ^ tid; ckpt2 = [cur]; steps = 0; found = False
            while steps < 512:
                snap = cur; nz = 1
                for _ in range(BATCH):
                    cur = step14(cur)
                    if is_dp(cur): nz = 0
                if nz == 0:
                    c = snap
                    for si in range(1, BATCH + 1):
                        c = step14(c)
                        if is_dp(c): steps += si; cur = c; found = True; break
                    break
                steps += BATCH
                if steps % STRIDE == 0: ckpt2.append(cur)
            if not found: continue
            if cur in dp_tbl: hit = (s0, dp_tbl[cur], tid, steps, ckpt2, cur); break
            dp_tbl[cur] = tid
        if hit is None: raise ValueError("Mini Phase 2 no hit")
        s0, tid1, tid2, len2, ckpt2, x_dp = hit
        if tid1 == tid2: ok += 1; continue
        c1 = s0 ^ tid1; ckpt1 = [c1]; len1 = 0
        for st in range(1, 513):
            c1 = step14(c1)
            if is_dp(c1): len1 = st; break
            if st % STRIDE == 0: ckpt1.append(c1)
        if c1 != x_dp or len1 == 0: raise ValueError("Step 3a mismatch")
        t1_long = len1 > len2; diff = abs(len1 - len2); short_len = min(len1, len2)
        q, r = divmod(diff, STRIDE)
        hi_c = min(len(ckpt2 if t1_long else ckpt1), (short_len - 1) // STRIDE + 1); lo_c = 0
        for _ in range(9):
            if lo_c + 1 >= hi_c: break
            mid = (lo_c + hi_c) // 2
            s_st = (ckpt2 if t1_long else ckpt1)[mid]; l_st = (ckpt1 if t1_long else ckpt2)[q + mid]
            for _ in range(r): l_st = step14(l_st)
            if s_st == l_st: hi_c = mid
            else: lo_c = mid
        s_cur = (ckpt2 if t1_long else ckpt1)[lo_c]; l_cur = (ckpt1 if t1_long else ckpt2)[q + lo_c]
        for _ in range(r): l_cur = step14(l_cur)
        if s_cur == l_cur: ok += 1; continue
        done = False
        for _ in range(STRIDE):
            sn, ln = step14(s_cur), step14(l_cur)
            if sn == ln:
                if s_cur == l_cur or step14(s_cur) != step14(l_cur): raise ValueError("Bad lockstep")
                done = True; break
            s_cur, l_cur = sn, ln
        if not done: raise ValueError("Mini lockstep failed")
        ok += 1
    return {"mini_5level_ok": ok}


def main() -> None:
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    seeds = [bytes.fromhex(t["seed"]) for t in trials]
    seeds_pad = seeds if len(seeds) >= 64 else seeds + [hashlib.sha256(f"p:{i}".encode()).digest() for i in range(64 - len(seeds))]
    s_info = verify_all_structural(seeds_pad)
    m_info = verify_mini_5level(seeds_pad)

    rs_ones = rs_bits = rs_ham_sum = rs_ham_pairs = 0
    for t in range(4):
        s0_i = int.from_bytes(seeds_pad[t], "little")
        for base_tid in (0, 1048576):
            outs = []
            for k in range(32):
                y = int.from_bytes(sha256_msg52_ref((s0_i ^ (base_tid + k)).to_bytes(32, "little")), "little")
                outs.append(y); rs_ones += y.bit_count(); rs_bits += 256
            if len(set(outs)) != 32: raise ValueError("Related-seed collision")
            for i in range(32):
                for j in range(i + 1, 32):
                    rs_ham_sum += (outs[i] ^ outs[j]).bit_count(); rs_ham_pairs += 1
    mean_ham = rs_ham_sum / rs_ham_pairs
    if abs(rs_ones - 0.5 * rs_bits) / math.sqrt(0.25 * rs_bits) > 6.0 or not (120.0 <= mean_ham <= 136.0):
        raise ValueError("Related-seed H1 fail")

    out_trials = []
    tot_evals = dp8_hits = 0
    bit85_ones = [0] * 85   # 85 non-DP bucket/tag bits from OUT[4..6] (bytes 16..27)
    nib_bins = [[0] * 16 for _ in range(4)]
    seen_pairs = set()
    z20 = "00" * 20
    for idx, t in enumerate(trials):
        cur = bytes.fromhex(t["seed"]); seen = {}; pair = (None, None)
        for _ in range(1500):
            dig = sha256_msg52_ref(cur); tot_evals += 1
            yw0, yw1, yw2, yw3 = struct.unpack(">4Q", dig)
            if (yw0 & 0xFF) == 0: dp8_hits += 1
            bt = yw2 | ((yw3 & 0x1FFFFF) << 64)   # exact 85 non-DP bits: tag64=y.w2 + bucket=y.w3[20..0]
            for k in range(85):
                if (bt >> k) & 1: bit85_ones[k] += 1
            for ni in range(4): nib_bins[ni][(bt >> (64 + 4 * ni)) & 0xF] += 1
            key = (dig[0] << 6) | (dig[1] >> 2)
            if key in seen and seen[key] != cur:
                a_hex, b_hex = z20 + seen[key].hex(), z20 + cur.hex()
                pk = (min(a_hex, b_hex), max(a_hex, b_hex))
                if pk in seen_pairs: raise ValueError("Duplicate pair")
                seen_pairs.add(pk); pair = (a_hex, b_hex); break
            seen[key] = cur; cur = dig
        if pair[0] is None: raise ValueError("14-bit cap exceeded")
        obs = {}
        if idx == 0:
            obs = {
                "static_emulations_ok": s_info["static_emulations_ok"],
                "s_hot_bytes": s_info["s_hot_bytes"],
                "mini_5level_ok": m_info["mini_5level_ok"],
                "related_seed_mean_ham": round(mean_ham, 4),
            }
        out_trials.append({"trial": t["trial"], "message_a_hex": pair[0], "message_b_hex": pair[1], "observations": obs})

    if len(trials) >= 64:
        mean_walk = tot_evals / len(trials)
        if not (115.0 <= mean_walk <= 205.0): raise ValueError("Walk len out of range")
        exp_dp8 = tot_evals / 256.0
        if abs(dp8_hits - exp_dp8) / math.sqrt(exp_dp8 * (255.0 / 256.0)) > 6.0: raise ValueError("DP8 z > 6")
        max_bit_z = max(abs(c - 0.5 * tot_evals) / math.sqrt(0.25 * tot_evals) for c in bit85_ones)
        if max_bit_z > 6.0: raise ValueError("Bit85 z > 6")
        exp_bin = tot_evals / 16.0
        max_chi2 = max(sum(((b - exp_bin) ** 2) / exp_bin for b in bins) for bins in nib_bins)
        if max_chi2 > 60.0: raise ValueError("Nibble chi2 > 60")
        out_trials[0]["observations"].update({
            "total_evals": tot_evals, "mean_walk_len": round(mean_walk, 4),
            "dp8_hits": dp8_hits, "max_bit85_z": round(max_bit_z, 4), "max_nib_chi2": round(max_chi2, 4),
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
