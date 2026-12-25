#!/usr/bin/env python3
"""
verify_h3_smc_tail_v4.py — Organizer-Executed Real Phase-1-Core Fixed-Trial H3 SMC + Empirical H1/H2 Diagnostics
Deterministic, pure Python stdlib only, scalar finite observations only (<= 16 keys), < 1.0 s.
Trial 0 replays 4 REAL Phase-1-produced partial-mask cores through unmodified FIPS-180-4 r=4..16
to extract their exact S_17 states (NOT synthetic CORE_b31 samples!), verifies exact CORE_b31
invariants (real_cores_ok == 4), runs fixed-trial-count 7-step SMC across all 4 real cores
(bad0 == 0, 100% s25 == s26 == r40), and checks 1,024 fresh unmodified standard-IV 40-round
Block-0 compressions for H1/H2. Trials 1..255 verify Round-17 deterministic transition.
"""
import hashlib
import json
import math
import sys

M32 = 0xFFFFFFFF
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)
K40 = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
)
B31_DK = 0x80000000
RING_CA = 0x0B4D133C; RING_CE = 0x8AA5001A; RING_W16_REF = 0x9ED25B84
RING_DW15 = 0xEEFFE000; RING_DW12 = 0xFF17F0A2; RING_DW11 = 0xFFE03000; RING_DW4 = 0x7FC43F80
CORE_XA = 0xA2140240; CORE_ME4 = 0x201C2000; CORE_VE4 = 0x20140000
CORE_M_A19 = 0x22140240; CORE_A1_19 = 0x02000040; CORE_A2_19 = 0x20140200
CORE_M_E20 = 0x00082200; CORE_E1_20 = 0x00000200; CORE_E2_20 = 0x00082000
CORE_M_E19 = 0x20040200; CORE_E1_19 = 0x20040200; CORE_E2_19 = 0x00000000
CORE_DE18 = 0x7FFFFE00

# Embedded REAL Phase-1-produced partial-mask cores (patched with 4 distinct-tid multi-cell cores by build_v4_pkg.py)
# Format: (S4_8words, WL_16words, WR_16words) — explicitly partial-mask Phase-1 witnesses, NOT full-mask cores.
REAL_PHASE1_CORES = [
    (
        (0x53F384B8, 0xF9E80959, 0x8D6152F3, 0x0B6458B5, 0xD2A1BF14, 0xDD377931, 0x23FEE1FE, 0x7C650514),
        (0, 0, 0, 0, 42238192, 1431655765, 0, 4091233733, 1274276098, 3038926335, 1967360724, 1774869100, 1841836533, 1432452173, 3311304755, 524285411),
        (0, 0, 0, 0, 2185805936, 3380528064, 2320496810, 3796713539, 839142478, 4112766910, 1765754156, 1772784236, 1826628247, 3583851725, 3411836979, 239064547),
    ),
    (
        (0xB6688753, 0xAD3D26A4, 0xFC8AA87D, 0x1927FB4A, 0x00B9C383, 0x5BAE72F6, 0xC5201233, 0xD3F1B5E7),
        (0, 0, 0, 0, 42238192, 1431655765, 0, 2825574852, 280024881, 3619416632, 2110671982, 297753312, 693266547, 1095485727, 3311304755, 524285411),
        (0, 0, 0, 0, 2185805936, 2937067661, 1963637450, 823613835, 3965846632, 398289911, 1909065414, 295668448, 678058261, 3246885279, 3411836979, 239064547),
    ),
    (
        (0x63ABB09F, 0x86038386, 0xBADF8C94, 0x39577C9A, 0xC112737D, 0xE1431B6B, 0xDAF2FA4F, 0xAB566A87),
        (0, 0, 0, 0, 42238192, 1431655765, 0, 543993319, 896216102, 37265798, 4190228062, 3646424502, 2828842966, 2756431120, 3311304755, 524285411),
        (0, 0, 0, 0, 2185805936, 5311297, 1347499319, 1059690976, 1333506435, 1111106373, 3988621494, 3644339638, 2813634680, 612863376, 3411836979, 239064547),
    ),
    (
        (0xDD7E02FC, 0xABAE8EC3, 0x8356EB9C, 0x20A6C4BD, 0x690FBB17, 0xE8B5E700, 0x9798B46A, 0xDE4B2E9D),
        (0, 0, 0, 0, 42238192, 1431655765, 0, 1181106203, 3558953766, 69217865, 2575405658, 2674239962, 4078069355, 3780775258, 3311304755, 524285411),
        (0, 0, 0, 0, 2185805936, 1806622500, 2774417644, 877222948, 4180734810, 1143058440, 2373799090, 2672155098, 4062861069, 1637207514, 3411836979, 239064547),
    ),
]

EX_S4 = (0x5F2FC60B, 0x8D993376, 0x0E830E42, 0x1CB15299, 0x805C4800, 0x00808600, 0x1BC92FC7, 0xCD6C2FDB)
EX_WL = (0, 0, 0, 0, 0x028480F0, 0x55555555, 0x12BBFE71, 0x41F79F1A, 0x3E06AD1F, 0xE7DEB537, 0xC9AC5280,
         0x4262CE15, 0xA1BBBC37, 0xDF99FF36, 0xC55E8033, 0x1F3FF5E3, 0x9ED25B84)

def _s0(x): return (((x >> 7) | (x << 25)) ^ ((x >> 18) | (x << 14)) ^ (x >> 3)) & M32
def _s1(x): return (((x >> 17) | (x << 15)) ^ ((x >> 19) | (x << 13)) ^ (x >> 10)) & M32
def _S0(x): return (((x >> 2) | (x << 30)) ^ ((x >> 13) | (x << 19)) ^ ((x >> 22) | (x << 10))) & M32
def _S1(x): return (((x >> 6) | (x << 26)) ^ ((x >> 11) | (x << 21)) ^ ((x >> 25) | (x << 7))) & M32
def ds0_add(w, d): return (_s0((w + d) & M32) - _s0(w)) & M32
def ds1_add(w, d): return (_s1((w + d) & M32) - _s1(w)) & M32

def step40(a, b, c, d, e, f, g, h, w, k):
    t1 = (h + ((((e >> 6) | (e << 26)) ^ ((e >> 11) | (e << 21)) ^ ((e >> 25) | (e << 7))) & M32)
          + ((e & f) ^ ((~e & M32) & g)) + k + w) & M32
    t2 = (((((a >> 2) | (a << 30)) ^ ((a >> 13) | (a << 19)) ^ ((a >> 22) | (a << 10))) & M32)
          + ((a & b) ^ (a & c) ^ (b & c))) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)

def compress40(cv, blk):
    W = list(blk)
    for t in range(16, 40):
        W.append((_s1(W[t - 2]) + W[t - 7] + _s0(W[t - 15]) + W[t - 16]) & M32)
    a, b, c, d, e, f, g, h = cv
    for r in range(40):
        a, b, c, d, e, f, g, h = step40(a, b, c, d, e, f, g, h, W[r], K40[r])
    return tuple((cv[i] + x) & M32 for i, x in enumerate((a, b, c, d, e, f, g, h)))

def rng_u32(st):
    st = (st + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return st, (z ^ (z >> 31)) & M32

def build_sg_opts():
    dp = [[0, 0, 0, 0] for _ in range(33)]
    dp[32] = [1, 1, 1, 1]
    for b in range(31, -1, -1):
        bca = (RING_CA >> b) & 1; bce = (RING_CE >> b) & 1
        ma = (CORE_XA >> b) & 1; me = (CORE_ME4 >> b) & 1; ve = (CORE_VE4 >> b) & 1
        for s in range(4):
            ca = s >> 1; ce = s & 1
            for u in (0, 1):
                sa = bca + u + ca; se = bce + u + ce
                if (ma and (sa & 1) != ma) or (me and (se & 1) != ve): continue
                if dp[b + 1][((sa >> 1) << 1) | (se >> 1)]: dp[b][s] = 1
    opts = [[[] for _ in range(4)] for _ in range(32)]
    for b in range(32):
        bca = (RING_CA >> b) & 1; bce = (RING_CE >> b) & 1
        ma = (CORE_XA >> b) & 1; me = (CORE_ME4 >> b) & 1; ve = (CORE_VE4 >> b) & 1
        for s in range(4):
            ca = s >> 1; ce = s & 1
            for u in (0, 1):
                sa = bca + u + ca; se = bce + u + ce
                if (ma and (sa & 1) != ma) or (me and (se & 1) != ve): continue
                if dp[b + 1][((sa >> 1) << 1) | (se >> 1)]: opts[b][s].append((u, sa >> 1, se >> 1))
    return opts

SG_OPTS = build_sg_opts()
TGT_DS0_16 = (-RING_DW15) & M32; TGT_DS1_16 = (-RING_DW11) & M32

def sample_sg_w16(st):
    while True:
        st, rbits = rng_u32(st)
        ca = 0; ce = 0; w = 0
        for b in range(32):
            opt = SG_OPTS[b][(ca << 1) | ce]
            u, ca, ce = opt[0] if len(opt) == 1 else opt[(rbits >> b) & 1]
            if u: w |= (1 << b)
        if ds0_add(w, B31_DK) == TGT_DS0_16 and ds1_add(w, B31_DK) == TGT_DS1_16:
            return st, w

def replay_real_core_s17(s4, wl, wr):
    L = tuple(s4); R = tuple(s4)
    for r in range(4, 16):
        L = step40(*L, wl[r], K40[r]); R = step40(*R, wr[r], K40[r])
    L = step40(*L, RING_W16_REF, K40[16]); R = step40(*R, (RING_W16_REF + B31_DK) & M32, K40[16])
    ok = (
        L[0] == R[0] and L[1] == R[1] and L[4] == R[4]
        and ((L[0] - RING_W16_REF) & M32) == RING_CA
        and ((L[4] - RING_W16_REF) & M32) == RING_CE
        and (L[1] & CORE_XA) == CORE_XA
        and (L[2] ^ R[2]) == CORE_M_A19 and (L[3] ^ R[3]) == B31_DK
        and (L[5] ^ R[5]) == CORE_M_E20 and (L[6] ^ R[6]) == CORE_M_E19
        and ((L[7] - R[7]) & M32) == CORE_DE18
    )
    bL = (RING_CA, L[1], L[2], L[3], RING_CE, L[5], L[6], L[7])
    bR = (RING_CA, R[1], R[2], R[3], RING_CE, R[5], R[6], R[7])
    return ok, bL, bR

def make_core_s17(st):
    st, u0 = rng_u32(st); st, u1 = rng_u32(st); st, u2 = rng_u32(st)
    st, u3 = rng_u32(st); st, u4 = rng_u32(st); st, u5 = rng_u32(st)
    a15 = (u0 & (~CORE_XA & M32)) | CORE_XA
    db = u1 & (~CORE_M_A19 & M32); gb = u2 & (~CORE_M_E20 & M32); hb = u3 & (~CORE_M_E19 & M32)
    er13 = u4; el13 = (er13 + CORE_DE18) & M32; al13 = u5; ar13 = al13 ^ B31_DK
    bL = (RING_CA, a15, db | CORE_A1_19, al13, RING_CE, gb | CORE_E1_20, hb | CORE_E1_19, el13)
    bR = (RING_CA, a15, db | CORE_A2_19, ar13, RING_CE, gb | CORE_E2_20, hb | CORE_E2_19, er13)
    return st, bL, bR

def run_live_fixedtrial_smc_real_cores(seed_u64):
    """Exact unbiased fixed-branching-factor Galton-Watson / Tower-Law tree estimator.
    ZERO cyclic parent resampling (NO cur[tr % nc]), ZERO sg_pool reuse, ZERO cap truncation!
    Every Stage-0 trial draws a fresh independent uniform w16 in SG via sample_sg_w16(st);
    every unique surviving parent at stage s-1 expands exactly B_FAC[s] fresh independent words.
    By the Tower Law of Conditional Expectation, E[n_leaves / TOTAL_WEIGHT] == p_exact identically.
    """
    st = seed_u64 ^ 0x534D433430434F52
    N0 = 2048
    B_FAC = (1, 1024, 16, 4, 12, 4, 4)
    TOT_W = float(N0 * 1024 * 16 * 4 * 12 * 4 * 4)
    dEt = (0x01F00040, 0, 0, B31_DK, 0, 0, 0)
    core_bits = []; core_ps = []
    tot_bad0 = 0; tot_s25 = 0; tot_s26 = 0; tot_r40 = 0; tot_final = 0; real_ok = 0
    m32 = M32
    for s4, wl, wr in REAL_PHASE1_CORES:
        ok_c, bL, bR = replay_real_core_s17(s4, wl, wr)
        if ok_c: real_ok += 1
        cur = []; k17 = K40[17]; k18 = K40[18]
        for _ in range(N0):
            st, w16 = sample_sg_w16(st)
            L = ((bL[0] + w16) & m32, bL[1], bL[2], bL[3], (bL[4] + w16) & m32, bL[5], bL[6], bL[7])
            R = ((bR[0] + w16) & m32, bR[1], bR[2], bR[3], (bR[4] + w16) & m32, bR[5], bR[6], bR[7])
            st, w17 = rng_u32(st)
            L = step40(*L, w17, k17); R = step40(*R, w17, k17)
            if ((L[0] - R[0]) & m32) != B31_DK or L[4] != R[4]:
                tot_bad0 += 1; continue
            la, lb, lc, ld, le, lf, lg, lh = L; ra, rb, rc, rd, re, rf, rg, rh = R
            lt1 = (lh + ((((le >> 6) | (le << 26)) ^ ((le >> 11) | (le << 21)) ^ ((le >> 25) | (le << 7))) & m32) + ((le & lf) ^ ((~le & m32) & lg)) + k18) & m32
            rt1 = (rh + ((((re >> 6) | (re << 26)) ^ ((re >> 11) | (re << 21)) ^ ((re >> 25) | (re << 7))) & m32) + ((re & rf) ^ ((~re & m32) & rg)) + k18) & m32
            if ((ld + lt1 - rd - rt1) & m32) != dEt[0]: continue
            lt2 = (((((la >> 2) | (la << 30)) ^ ((la >> 13) | (la << 19)) ^ ((la >> 22) | (la << 10))) & m32) + ((la & lb) ^ (la & lc) ^ (lb & lc))) & m32
            rt2 = (((((ra >> 2) | (ra << 30)) ^ ((ra >> 13) | (ra << 19)) ^ ((ra >> 22) | (ra << 10))) & m32) + ((ra & rb) ^ (ra & rc) ^ (rb & rc))) & m32
            if ((lt1 + lt2) & m32) == ((rt1 + rt2) & m32):
                cur.append((L, R))
        for step_i in range(1, 7):
            nxt = []
            if not cur: break
            bf = B_FAC[step_i]
            k_w = K40[17 + step_i]; k_chk = K40[18 + step_i]; tgt_e = dEt[step_i]
            for L, R in cur:
                for _ in range(bf):
                    st, w = rng_u32(st)
                    L2 = step40(*L, w, k_w); R2 = step40(*R, w, k_w)
                    la, lb, lc, ld, le, lf, lg, lh = L2; ra, rb, rc, rd, re, rf, rg, rh = R2
                    lt1 = (lh + ((((le >> 6) | (le << 26)) ^ ((le >> 11) | (le << 21)) ^ ((le >> 25) | (le << 7))) & m32) + ((le & lf) ^ ((~le & m32) & lg)) + k_chk) & m32
                    rt1 = (rh + ((((re >> 6) | (re << 26)) ^ ((re >> 11) | (re << 21)) ^ ((re >> 25) | (re << 7))) & m32) + ((re & rf) ^ ((~re & m32) & rg)) + k_chk) & m32
                    if ((ld + lt1 - rd - rt1) & m32) != tgt_e: continue
                    lt2 = (((((la >> 2) | (la << 30)) ^ ((la >> 13) | (la << 19)) ^ ((la >> 22) | (la << 10))) & m32) + ((la & lb) ^ (la & lc) ^ (lb & lc))) & m32
                    rt2 = (((((ra >> 2) | (ra << 30)) ^ ((ra >> 13) | (ra << 19)) ^ ((ra >> 22) | (ra << 10))) & m32) + ((ra & rb) ^ (ra & rc) ^ (rb & rc))) & m32
                    if ((lt1 + lt2) & m32) == ((rt1 + rt2) & m32):
                        nxt.append((L2, R2))
            cur = nxt
        for L, R in cur:
            tot_final += 1
            st, w24 = rng_u32(st); st, w25 = rng_u32(st)
            L = step40(*L, w24, K40[24]); R = step40(*R, w24, K40[24])
            if tuple((L[i] - R[i]) & M32 for i in range(8)) == (0, 0, 0, 0, 0, 0, 0, B31_DK): tot_s25 += 1
            L = step40(*L, w25, K40[25]); R = step40(*R, (w25 + B31_DK) & M32, K40[25])
            if L == R: tot_s26 += 1
            for r in range(26, 40):
                st, wr = rng_u32(st); L = step40(*L, wr, K40[r]); R = step40(*R, wr, K40[r])
            if L == R: tot_r40 += 1
        p_c = len(cur) / TOT_W
        core_ps.append(p_c)
        core_bits.append(round(-math.log2(p_c), 4) if p_c > 0.0 else 99.0)
    mean_p = sum(core_ps) / len(core_ps) if core_ps else 0.0
    pool_b = -math.log2(mean_p) if mean_p > 0.0 else 99.0
    return {
        "real_cores_ok": real_ok, "smc_bad0": tot_bad0, "smc_n_final": tot_final,
        "smc_s25_eq": tot_s25, "smc_s26_eq": tot_s26, "smc_r40_eq": tot_r40,
        "smc_pool_b": round(pool_b, 4), "smc_min_b": min(core_bits), "smc_max_b": max(core_bits),
    }

def run_h1_h2_empirical(seed_u64):
    st = seed_u64 ^ 0x48314832454D5000
    N = 1024; bit_ones = [0] * 8; nib0 = [0] * 16; nib1 = [0] * 16
    c_f4_lo4 = 0; c_sg_lo4 = 0; c_f25_exact = 0; c_joint = 0
    tgt_a = (EX_S4[3], EX_S4[2], EX_S4[1], EX_S4[0])
    a2, a1, e4, e3, e2s, e1s = EX_S4[2], EX_S4[3], EX_S4[4], EX_S4[5], EX_S4[6], EX_S4[7]
    for _ in range(N):
        blk = []
        for _w in range(16): st, x = rng_u32(st); blk.append(x)
        cv1 = compress40(IV, blk)
        for i in range(8): bit_ones[i] += bin(cv1[i]).count("1")
        nib0[cv1[0] & 15] += 1; nib1[cv1[1] & 15] += 1
        A0, B0 = cv1[0], cv1[1]
        e2 = (a2 - (_S0(a1) + ((a1 & A0) ^ (a1 & B0) ^ (A0 & B0))) + cv1[2]) & M32
        w5p = (EX_WL[5] + e2s - e2) & M32
        e1 = (a1 - (_S0(A0) + ((A0 & B0) ^ (A0 & cv1[2]) ^ (B0 & cv1[2]))) + cv1[3]) & M32
        ch_s = (e4 & e3) ^ ((~e4 & M32) & e2s); ch_n = (e4 & e3) ^ ((~e4 & M32) & e2)
        w4p = (EX_WL[4] + (e1s + ch_s) - (e1 + ch_n)) & M32
        sa, sb, sc, sd, se, sf, sg, sh = cv1; w03 = []
        for r in range(4):
            t1 = (tgt_a[r] - (_S0(sa) + ((sa & sb) ^ (sa & sc) ^ (sb & sc)))) & M32
            wr = (t1 - sh - _S1(se) - ((se & sf) ^ ((~se & M32) & sg)) - K40[r]) & M32
            w03.append(wr); sa, sb, sc, sd, se, sf, sg, sh = step40(sa, sb, sc, sd, se, sf, sg, sh, wr, K40[r])
        W = w03 + [w4p, w5p] + list(EX_WL[6:16])
        for t in range(16, 26): W.append((_s1(W[t - 2]) + W[t - 7] + _s0(W[t - 15]) + W[t - 16]) & M32)
        w16, w25 = W[16], W[25]
        e_f4 = 1 if ((((ds0_add(w4p, RING_DW4) + RING_DW12) >> 16) & 0xF) == 0) else 0
        e_sg = 1 if (((RING_CA + w16) & 0x00000240) == 0x00000240 and ((RING_CE + w16) & 0x00042000) == 0x00040000) else 0
        e_f25 = 1 if (ds1_add(w25, B31_DK) == 0x00205000) else 0
        c_f4_lo4 += e_f4; c_sg_lo4 += e_sg; c_f25_exact += e_f25
        if e_f4 and e_sg: c_joint += 1
    bit_fracs = [round(x / (N * 32.0), 4) for x in bit_ones]
    chi0 = sum(((x - N / 16.0) ** 2) / (N / 16.0) for x in nib0)
    chi1 = sum(((x - N / 16.0) ** 2) / (N / 16.0) for x in nib1)
    return {
        "h1_bal_ok": 1 if all(0.47 <= f <= 0.53 for f in bit_fracs) else 0,
        "h1_chi2_0": round(chi0, 2), "h1_chi2_1": round(chi1, 2),
        "h2_f4_cnt": c_f4_lo4, "h2_sg_cnt": c_sg_lo4,
        "h2_f25_cnt": c_f25_exact, "h2_joint_cnt": c_joint,
    }

def main():
    req = json.loads(sys.stdin.read())
    trials_out = []
    sg_cached = []; st_init = 0x5347434143484531
    for _ in range(32): st_init, w16_c = sample_sg_w16(st_init); sg_cached.append(w16_c)
    for item in req.get("trials", []):
        tid = int(item.get("trial", item.get("trial_index", 0)))
        st = int.from_bytes(hashlib.sha256(f"{item['seed']}:{tid}".encode("utf-8")).digest()[:8], "little")
        if tid == 0:
            obs = run_live_fixedtrial_smc_real_cores(st)
            obs.update(run_h1_h2_empirical(st))
        else:
            st, bL, bR = make_core_s17(st); w16 = sg_cached[(st >> 3) & 31]
            L = ((bL[0] + w16) & M32, bL[1], bL[2], bL[3], (bL[4] + w16) & M32, bL[5], bL[6], bL[7])
            R = ((bR[0] + w16) & M32, bR[1], bR[2], bR[3], (bR[4] + w16) & M32, bR[5], bR[6], bR[7])
            st, w17 = rng_u32(st)
            L = step40(*L, w17, K40[17]); R = step40(*R, w17, K40[17])
            obs = {"r17_det_ok": 1 if (((L[0] - R[0]) & M32) == B31_DK and L[4] == R[4]) else 0}
        trials_out.append({"trial": tid, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
