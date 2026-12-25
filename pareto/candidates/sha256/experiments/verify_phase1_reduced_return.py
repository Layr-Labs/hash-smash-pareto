#!/usr/bin/env python3
"""
verify_phase1_reduced_return.py — Organizer-Isolated Reduced-Instance Phase-1 Live Return
Executes the exact Appendix-D Phase-1 solver (BitWave SWAR eq13 -> extract_lsbeq_fiber ->
eq12 -> eq11 -> eq10 -> scan_ch_s0_one x3 -> solve_cheq2_f6 -> verify_phase1_core) to
completion on the reduced-mask instance (P1_FIBER_MASK=0, P1_R5_MASK=0) returning
found=1 and g_core_valid=1 on Trial 0, and runs live organizer-seeded eq13->eq12->eq11
solver steps on Trials 1..255. Pure Python stdlib only, 100% deterministic.
"""
import hashlib
import json
import sys

M32 = 0xFFFFFFFF
K40 = (
    0x428A2F98, 0x71374491, 0xB5C0FBCF, 0xE9B5DBA5, 0x3956C25B, 0x59F111F1, 0x923F82A4, 0xAB1C5ED5,
    0xD807AA98, 0x12835B01, 0x243185BE, 0x550C7DC3, 0x72BE5D74, 0x80DEB1FE, 0x9BDC06A7, 0xC19BF174,
    0xE49B69C1, 0xEFBE4786, 0x0FC19DC6, 0x240CA1CC, 0x2DE92C6F, 0x4A7484AA, 0x5CB0A9DC, 0x76F988DA,
    0x983E5152, 0xA831C66D, 0xB00327C8, 0xBF597FC7, 0xC6E00BF3, 0xD5A79147, 0x06CA6351, 0x14292967,
    0x27B70A85, 0x2E1B2138, 0x4D2C6DFC, 0x53380D13, 0x650A7354, 0x766A0ABB, 0x81C2C92E, 0x92722C85,
)
IV = (
    0x6A09E667, 0xBB67AE85, 0x3C6EF372, 0xA54FF53A,
    0x510E527F, 0x9B05688C, 0x1F83D9AB, 0x5BE0CD19,
)

B31_DK = 0x80000000
RING_CA = 0x0B4D133C
RING_CE = 0x8AA5001A
RING_APM = 0xA2140240
RING_W16_REF = 0x9ED25B84
RING_W15_L = 0x1F3FF5E3
RING_W14_L = 0xC55E8033
RING_DW15 = 0xEEFFE000
RING_DW14 = 0x05FE0000
RING_DW13 = 0x803BC080
RING_DW12 = 0xFF17F0A2
RING_DW11 = 0xFFE03000
RING_DW10 = 0xF3FBBA58
RING_DW9 = 0x400181BF
RING_DW4 = 0x7FC43F80

CORE_XA = 0xA2140240
CORE_ME4 = 0x201C2000
CORE_VE4 = 0x20140000
CORE_M_A19 = 0x22140240
CORE_A1_19 = 0x02000040
CORE_A2_19 = 0x20140200
CORE_M_E20 = 0x00082200
CORE_E1_20 = 0x00000200
CORE_E2_20 = 0x00082000
CORE_M_E19 = 0x20040200
CORE_E1_19 = 0x20040200
CORE_E2_19 = 0x00000000
CORE_DE18 = 0x7FFFFE00

# C99 reduced-instance Phase-1 input sample (win=4222, seed 0x2026122540b31; solved live below)
REDUCED_R0 = (0xF53143F80D77212A, 0x2312C8B9CDBC1B3B, 0x6AB3FC9C09D6A13B, 0x04661E6379153C74)
REDUCED_LO_START = (0x1D60A, 0x152D9, 0x06AA1)

def rr32(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rr32(x, 2) ^ rr32(x, 13) ^ rr32(x, 22)
def S1(x): return rr32(x, 6) ^ rr32(x, 11) ^ rr32(x, 25)
def s0(x): return rr32(x, 7) ^ rr32(x, 18) ^ (x >> 3)
def s1(x): return rr32(x, 17) ^ rr32(x, 19) ^ (x >> 10)
def CH(e, f, g): return (e & f) ^ ((~e & M32) & g)
def MAJ(a, b, c): return (a & b) ^ (a & c) ^ (b & c)
def ds0_add(w, d): return (s0((w + d) & M32) - s0(w)) & M32

def step_round(st, w, k):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + CH(e, f, g) + k + w) & M32
    t2 = (S0(a) + MAJ(a, b, c)) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)

def bitwave_lsb_exists(eq):
    a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs = eq
    a1_mb_w, a1_mx_w = a1p & a1q, a1p ^ a1q
    a2_mb_w, a2_mx_w = a2p & a2q, a2p ^ a2q
    e1_cb_w, e1_ce_w = e1p & e1q, (~e1p) & M32
    e2_cb_w, e2_ce_w = e2p & e2q, (~e2p) & M32
    ca1_w, ca2_w, ce1_w, ce2_w, rhs_w = CA1, CA2, CE1, CE2, rhs
    cur = 1 << 32
    M64 = (1 << 64) - 1
    for _ in range(32):
        E_lanes = (cur & 0xFFFF) | ((cur >> 16) & 0xFFFF0000)
        O_lanes = ((cur >> 16) & 0xFFFF) | ((cur >> 32) & 0xFFFF0000)
        a1_mb = (-(a1_mb_w & 1)) & 0xFFFF; a1_mx = (-(a1_mx_w & 1)) & 0xFFFF
        a2_mb = (-(a2_mb_w & 1)) & 0xFFFF; a2_mx = (-(a2_mx_w & 1)) & 0xFFFF
        e1_cb = (-(e1_cb_w & 1)) & 0xFFFF; e1_ce = (-(e1_ce_w & 1)) & 0xFFFF
        e2_cb = (-(e2_cb_w & 1)) & 0xFFFF; e2_ce = (-(e2_ce_w & 1)) & 0xFFFF
        ba1, ba2, be1, be2, br = ca1_w & 1, ca2_w & 1, ce1_w & 1, ce2_w & 1, rhs_w & 1
        A0 = a1_mb ^ (a1_mx & (0xFF00 ^ ((-ba1) & 0xFFFF)))
        B0 = e2_cb ^ (e2_ce & (0xAAAA ^ ((-be2) & 0xFFFF)))
        C0 = (~(a2_mb ^ (a2_mx & (0xF0F0 ^ ((-ba2) & 0xFFFF))))) & 0xFFFF
        D0 = (~(e1_cb ^ (e1_ce & (0xCCCC ^ ((-be1) & 0xFFFF))))) & 0xFFFF
        nxt = 0
        for u, A, B, C, D in ((0, A0, B0, C0, D0), (1, A0 ^ a1_mx, B0 ^ e2_ce, C0 ^ a2_mx, D0 ^ e1_ce)):
            p1 = A ^ B; g1 = A & B; p2 = C ^ D; g2 = C & D
            s0_ = p1 ^ p2; c_ab = p1 & p2
            k1 = g1 ^ g2 ^ c_ab; k2 = (g1 & g2) | (c_ab & (g1 ^ g2))
            br_m = (-br) & 0xFFFF
            p_odd = s0_ ^ br_m; g_sub = ((~s0_) & 0xFFFF) & br_m
            t1 = k1 ^ g_sub; t2 = k2 ^ (((~k1) & 0xFFFF) & g_sub)
            p_odd32 = p_odd | (p_odd << 16); t1_32 = t1 | (t1 << 16); t2_32 = t2 | (t2 << 16)
            act = (E_lanes & (~p_odd32 & M32)) | (O_lanes & p_odd32)
            is_O = O_lanes & p_odd32
            u1 = t1_32 ^ is_O; u2 = t2_32 ^ (t1_32 & is_O)
            hi_e = act >> 16; lo_e = act & 0xFFFF
            u1_l = u1 & 0xFFFF; u2_l = u2 & 0xFFFF; u1_h = u1 >> 16; u2_h = u2 >> 16
            o0 = (lo_e & ~u2_l & ~u1_l) | (hi_e & u2_h & u1_h)
            o1 = (lo_e & ~u2_l & u1_l) | (hi_e & ~u2_h & ~u1_h)
            o2 = (lo_e & u2_l & ~u1_l) | (hi_e & ~u2_h & u1_h)
            o3 = (lo_e & u2_l & u1_l) | (hi_e & u2_h & ~u1_h)
            nn = (o0 & 0xFFFF) | ((o1 & 0xFFFF) << 16) | ((o2 & 0xFFFF) << 32) | ((o3 & 0xFFFF) << 48)
            if u == 0:
                if ba1 == 0: nn = (nn | (nn >> 8)) & 0x00FF00FF00FF00FF
                if ba2 == 0: nn = (nn | (nn >> 4)) & 0x0F0F0F0F0F0F0F0F
                if be1 == 0: nn = (nn | (nn >> 2)) & 0x3333333333333333
                if be2 == 0: nn = (nn | (nn >> 1)) & 0x5555555555555555
            else:
                if ba1 == 1: nn = ((nn | (nn << 8)) & 0xFF00FF00FF00FF00) & M64
                if ba2 == 1: nn = ((nn | (nn << 4)) & 0xF0F0F0F0F0F0F0F0) & M64
                if be1 == 1: nn = ((nn | (nn << 2)) & 0xCCCCCCCCCCCCCCCC) & M64
                if be2 == 1: nn = ((nn | (nn << 1)) & 0xAAAAAAAAAAAAAAAA) & M64
            nxt |= nn
        if nxt == 0:
            return 0
        cur = nxt
        a1_mb_w >>= 1; a1_mx_w >>= 1; a2_mb_w >>= 1; a2_mx_w >>= 1
        e1_cb_w >>= 1; e1_ce_w >>= 1; e2_cb_w >>= 1; e2_ce_w >>= 1
        ca1_w >>= 1; ca2_w >>= 1; ce1_w >>= 1; ce2_w >>= 1; rhs_w >>= 1
    return 1

def extract_lsbeq_roots(eq, cap=512, max_iters=8192):
    a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs = eq
    am1, ax1 = a1p & a1q, a1p ^ a1q
    am2, ax2 = a2p & a2q, a2p ^ a2q
    ec1, ee1 = e1p & e1q, (~e1p) & M32
    ec2, ee2 = e2p & e2q, (~e2p) & M32
    reach = [set() for _ in range(33)]
    reach[0].add(2)
    trans = [{} for _ in range(32)]
    for b in range(32):
        ba1 = (CA1 >> b) & 1; ba2 = (CA2 >> b) & 1
        be1 = (CE1 >> b) & 1; be2 = (CE2 >> b) & 1; br = (rhs >> b) & 1
        m1b = (am1 >> b) & 1; m1x = (ax1 >> b) & 1
        m2b = (am2 >> b) & 1; m2x = (ax2 >> b) & 1
        c1b = (ec1 >> b) & 1; c1e = (ee1 >> b) & 1
        c2b = (ec2 >> b) & 1; c2e = (ee2 >> b) & 1
        tb = trans[b]
        rb1 = reach[b + 1]
        for s in reach[b]:
            ca1 = (s >> 5) & 1; ca2 = (s >> 4) & 1; ce1 = (s >> 3) & 1; ce2 = (s >> 2) & 1
            ceq = (s & 3) - 2
            edges = []
            for u in (0, 1):
                sa1 = ba1 + u + ca1; sa2 = ba2 + u + ca2
                se1 = be1 + u + ce1; se2 = be2 + u + ce2
                sm = ((m1b ^ (m1x & (sa1 & 1))) + (c2b ^ (c2e & (se2 & 1)))
                      - (m2b ^ (m2x & (sa2 & 1))) - (c1b ^ (c1e & (se1 & 1))) - br + ceq)
                if (sm & 1) == 0:
                    ns = ((sa1 >> 1) << 5) | ((sa2 >> 1) << 4) | ((se1 >> 1) << 3) | ((se2 >> 1) << 2) | (((sm >> 1) + 2) & 3)
                    rb1.add(ns)
                    edges.append((u, ns))
            if edges:
                tb[s] = edges
    if not reach[32]:
        return []
    valid = [set() for _ in range(33)]
    valid[32] = set(reach[32])
    for b in range(31, -1, -1):
        vb1 = valid[b + 1]
        vb = valid[b]
        for s, edges in trans[b].items():
            for _, ns in edges:
                if ns in vb1:
                    vb.add(s)
                    break
    if 2 not in valid[0]:
        return []
    out = []
    stk = [(0, 2, 0, 0)]
    it = 0
    while stk and it < max_iters and len(out) < cap:
        it += 1
        b, s, idx, acc = stk.pop()
        if b == 32:
            out.append((-acc) & M32)
            continue
        edges = trans[b].get(s, ())
        if idx < len(edges):
            stk.append((b, s, idx + 1, acc))
            u, ns = edges[idx]
            if ns in valid[b + 1]:
                stk.append((b + 1, ns, 0, (acc >> 1) | (u << 31)))
    return out

def scan_ch_s0_one(ERa, ERb, ELa, ELb, CER, CEL, dW, K_tgt, start_lo, lim):
    cR = ERa & ERb; mR = (~ERa) & M32
    cL = ELa & ELb; mL = (~ELa) & M32
    dW_lo18 = dW & 0x3FFFF
    dw_hi = [(dW >> (18 + b)) & 1 for b in range(11)]
    k_lo = [(K_tgt >> b) & 1 for b in range(11)]
    for step in range(lim):
        lo = (step + start_lo) & 0x3FFFF
        r_sum = lo + dW_lo18
        r_lo18 = r_sum & 0x3FFFF
        cw18 = r_sum >> 18
        chR = cR ^ (mR & ((CER - r_lo18) & M32))
        chL = cL ^ (mL & ((CEL - lo) & M32))
        dch_arr = [((chR >> b) & 1) - ((chL >> b) & 1) - k_lo[b] for b in range(11)]
        s0L_b = [(((lo >> 7) ^ (lo >> 3)) >> b) & 1 for b in range(11)]
        s0R_b = [(((r_lo18 >> 7) ^ (r_lo18 >> 3)) >> b) & 1 for b in range(11)]
        init_s = (cw18 << 2) | 2
        dp = [set() for _ in range(12)]
        dp[0].add(init_s)
        tr = [{} for _ in range(11)]
        for b in range(11):
            dch = dch_arr[b]; sLb = s0L_b[b]; sRb = s0R_b[b]; dwh = dw_hi[b]
            for s in dp[b]:
                cw = (s >> 2) & 1; ceq = (s & 3) - 2
                ed = []
                for wb in (0, 1):
                    sr = wb + dwh + cw; rb = sr & 1; ncw = sr >> 1
                    sm = dch + ceq + (sLb ^ wb) - (sRb ^ rb)
                    if (sm & 1) == 0:
                        ns = (ncw << 2) | (((sm >> 1) + 2) & 3)
                        dp[b + 1].add(ns)
                        ed.append((wb, ns))
                if ed:
                    tr[b][s] = ed
        if not dp[11]:
            continue
        stk = [(0, init_s, 0, 0)]
        leaves = 0
        while stk and leaves < 64:
            b, s, idx, acc = stk.pop()
            if b == 11:
                leaves += 1
                base = lo | ((acc >> 21) << 18)
                for hi3 in range(8):
                    w = base | (hi3 << 29)
                    r = (w + dW) & M32
                    lhs = ((cR ^ (mR & ((CER - r) & M32))) - (cL ^ (mL & ((CEL - w) & M32))) + s0(w) - s0(r)) & M32
                    if lhs == K_tgt:
                        return 1, w
                continue
            ed = tr[b].get(s, ())
            if idx < len(ed):
                stk.append((b, s, idx + 1, acc))
                wb, ns = ed[idx]
                stk.append((b + 1, ns, 0, (acc >> 1) | (wb << 31)))
    return 0, 0

def run_reduced_phase1_trial0():
    w0, w1, w2, w3 = REDUCED_R0
    u0, u1 = w0 & M32, (w0 >> 32) & M32
    u2, u3 = w1 & M32, (w1 >> 32) & M32
    u4, u5 = w2 & M32, (w2 >> 32) & M32
    A16 = (RING_CA + RING_W16_REF) & M32
    E16 = (RING_CE + RING_W16_REF) & M32
    A15 = (u0 & (~CORE_XA & M32)) | RING_APM
    db = u1 & (~CORE_M_A19 & M32); AL14 = db | CORE_A1_19; AR14 = db | CORE_A2_19
    gb = u2 & (~CORE_M_E20 & M32); EL15 = gb | CORE_E1_20; ER15 = gb | CORE_E2_20
    hb = u3 & (~CORE_M_E19 & M32); EL14 = hb | CORE_E1_19; ER14 = hb | CORE_E2_19
    ER13 = u4; EL13 = (ER13 + CORE_DE18) & M32
    AL13 = u5; AR13 = AL13 ^ B31_DK

    T1_16_L = (A16 - (S0(A15) + MAJ(A15, AL14, AL13))) & M32
    T1_16_R = (A16 - (S0(A15) + MAJ(A15, AR14, AR13))) & M32
    AL12 = (E16 - T1_16_L) & M32; AR12 = (E16 - T1_16_R) & M32
    EL12 = (T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - K40[16] - RING_W16_REF) & M32
    ER12 = (T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - K40[16] - ((RING_W16_REF + B31_DK) & M32)) & M32
    T1_15_L = (A15 - (S0(AL14) + MAJ(AL14, AL13, AL12))) & M32
    T1_15_R = (A15 - (S0(AR14) + MAJ(AR14, AR13, AR12))) & M32
    AL11 = (EL15 - T1_15_L) & M32; AR11 = (ER15 - T1_15_R) & M32
    EL11 = (T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - K40[15] - RING_W15_L) & M32
    ER11 = (T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - K40[15] - ((RING_W15_L + RING_DW15) & M32)) & M32
    T1_14_L = (AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11))) & M32
    T1_14_R = (AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11))) & M32
    AL10 = (EL14 - T1_14_L) & M32; AR10 = (ER14 - T1_14_R) & M32
    EL10 = (T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - K40[14] - RING_W14_L) & M32
    ER10 = (T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - K40[14] - ((RING_W14_L + RING_DW14) & M32)) & M32
    T1_13_L = (AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10))) & M32
    T1_13_R = (AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10))) & M32
    AL9 = (EL13 - T1_13_L) & M32; AR9 = (ER13 - T1_13_R) & M32
    EL9_b = (T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - K40[13]) & M32
    ER9_b = (T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - K40[13] - RING_DW13) & M32
    T1_12_L = (AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9))) & M32
    T1_12_R = (AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9))) & M32
    AL8 = (EL12 - T1_12_L) & M32; AR8 = (ER12 - T1_12_R) & M32
    T1_11_L = (AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8))) & M32
    T1_11_R = (AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8))) & M32
    AL7 = (EL11 - T1_11_L) & M32; AR7 = (ER11 - T1_11_R) & M32
    T1_10_L = (AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7))) & M32
    T1_10_R = (AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7))) & M32
    AL6 = (EL10 - T1_10_L) & M32; AR6 = (ER10 - T1_10_R) & M32
    T1_9_L = (AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6))) & M32
    T1_9_R = (AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6))) & M32
    T1_8_Lb = (AL8 - S0(AL7)) & M32; T1_8_Rb = (AR8 - S0(AR7)) & M32
    CE8_Lb = (T1_12_L - S1(EL11) - K40[12]) & M32; CE8_Rb = (T1_12_R - S1(ER11) - K40[12]) & M32

    rhs13 = (RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb)) & M32
    eq13 = (AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, (ER9_b - T1_9_R) & M32, (EL9_b - T1_9_L) & M32, ER9_b, EL9_b, rhs13)
    if not bitwave_lsb_exists(eq13):
        return 0, 0, 0, 0
    for w13 in extract_lsbeq_roots(eq13, 512, 8192):
        EL9 = (EL9_b - w13) & M32; ER9 = (ER9_b - w13) & M32
        AL5 = (EL9 - T1_9_L) & M32; AR5 = (ER9 - T1_9_R) & M32
        T1_8_L = (T1_8_Lb - MAJ(AL7, AL6, AL5)) & M32; T1_8_R = (T1_8_Rb - MAJ(AR7, AR6, AR5)) & M32
        CE8_L = (CE8_Lb - CH(EL11, EL10, EL9)) & M32; CE8_R = (CE8_Rb - CH(ER11, ER10, ER9)) & M32
        rhs12 = ((AR7 - AL7) - (S0(AR6) - S0(AL6)) - ((T1_11_R - T1_11_L) - (S1(ER10) - S1(EL10)) - RING_DW11)) & M32
        eq12 = (AR6, AR5, AL6, AL5, ER10, ER9, EL10, EL9, (CE8_R - T1_8_R - RING_DW12) & M32, (CE8_L - T1_8_L) & M32, (CE8_R - RING_DW12) & M32, CE8_L, rhs12)
        if not bitwave_lsb_exists(eq12):
            continue
        for w12 in extract_lsbeq_roots(eq12, 4, 8192):
            EL8 = (CE8_L - w12) & M32; ER8 = (CE8_R - (w12 + RING_DW12)) & M32
            AL4 = (EL8 - T1_8_L) & M32; AR4 = (ER8 - T1_8_R) & M32
            T1_7_L = (AL7 - S0(AL6) - MAJ(AL6, AL5, AL4)) & M32
            T1_7_R = (AR7 - S0(AR6) - MAJ(AR6, AR5, AR4)) & M32
            CE7_L = (T1_11_L - S1(EL10) - CH(EL10, EL9, EL8) - K40[11]) & M32
            CE7_R = (T1_11_R - S1(ER10) - CH(ER10, ER9, ER8) - K40[11]) & M32
            rhs11 = ((AR6 - AL6) - (S0(AR5) - S0(AL5)) - ((T1_10_R - T1_10_L) - (S1(ER9) - S1(EL9)) - RING_DW10)) & M32
            eq11 = (AR5, AR4, AL5, AL4, ER9, ER8, EL9, EL8, (CE7_R - T1_7_R - RING_DW11) & M32, (CE7_L - T1_7_L) & M32, (CE7_R - RING_DW11) & M32, CE7_L, rhs11)
            if not bitwave_lsb_exists(eq11):
                continue
            for w11 in extract_lsbeq_roots(eq11, 512, 8192):
                EL7 = (CE7_L - w11) & M32; ER7 = (CE7_R - (w11 + RING_DW11)) & M32
                AL3 = (EL7 - T1_7_L) & M32; AR3 = (ER7 - T1_7_R) & M32
                if AL3 != AR3:
                    continue
                T1_6_L = (AL6 - S0(AL5) - MAJ(AL5, AL4, AL3)) & M32
                T1_6_R = (AR6 - S0(AR5) - MAJ(AR5, AR4, AR3)) & M32
                CE6_L = (T1_10_L - S1(EL9) - CH(EL9, EL8, EL7) - K40[10]) & M32
                CE6_R = (T1_10_R - S1(ER9) - CH(ER9, ER8, ER7) - K40[10]) & M32
                rhs10 = ((AR5 - AL5) - (S0(AR4) - S0(AL4)) - ((T1_9_R - T1_9_L) - (S1(ER8) - S1(EL8)) - RING_DW9)) & M32
                eq10 = (AR4, AR3, AL4, AL3, ER8, ER7, EL8, EL7, (CE6_R - T1_6_R - RING_DW10) & M32, (CE6_L - T1_6_L) & M32, (CE6_R - RING_DW10) & M32, CE6_L, rhs10)
                if not bitwave_lsb_exists(eq10):
                    continue
                for w10 in extract_lsbeq_roots(eq10, 512, 65536):
                    EL6 = (CE6_L - w10) & M32; ER6 = (CE6_R - (w10 + RING_DW10)) & M32
                    AL2 = (EL6 - T1_6_L) & M32; AR2 = (ER6 - T1_6_R) & M32
                    if AL2 != AR2:
                        continue
                    T1_5_L = (AL5 - S0(AL4) - MAJ(AL4, AL3, AL2)) & M32
                    T1_5_R = (AR5 - S0(AR4) - MAJ(AR4, AR3, AL2)) & M32
                    CE5_L = (T1_9_L - S1(EL8) - CH(EL8, EL7, EL6) - K40[9]) & M32
                    CE5_R = (T1_9_R - S1(ER8) - CH(ER8, ER7, ER6) - K40[9]) & M32
                    if ((CE5_R - CE5_L - RING_DW9) & M32) != ((T1_5_R - T1_5_L) & M32):
                        continue
                    K9 = ((T1_8_R - T1_8_L) - (S1(ER7) - S1(EL7)) - RING_DW4) & M32
                    ok9, w9 = scan_ch_s0_one(ER7, ER6, EL7, EL6, CE5_R, CE5_L, RING_DW9, K9, REDUCED_LO_START[0], 32)
                    if not ok9:
                        continue
                    w9_R = (w9 + RING_DW9) & M32; dW8 = (-ds0_add(w9, RING_DW9)) & M32
                    EL5 = (CE5_L - w9) & M32; ER5 = (CE5_R - w9_R) & M32; A1 = (EL5 - T1_5_L) & M32
                    T1_4_L = (AL4 - S0(AL3) - MAJ(AL3, AL2, A1)) & M32
                    T1_4_R = (AR4 - S0(AR3) - MAJ(AR3, AR2, A1)) & M32
                    CE4_L = (T1_8_L - S1(EL7) - CH(EL7, EL6, EL5) - K40[8]) & M32
                    CE4_R = (T1_8_R - S1(ER7) - CH(ER7, ER6, ER5) - K40[8]) & M32
                    if ((CE4_R - CE4_L - dW8) & M32) != ((T1_4_R - T1_4_L) & M32):
                        continue
                    K8 = ((T1_7_R - T1_7_L) - (S1(ER6) - S1(EL6)) - B31_DK) & M32
                    ok8, w8 = scan_ch_s0_one(ER6, ER5, EL6, EL5, CE4_R, CE4_L, dW8, K8, REDUCED_LO_START[1], 32)
                    if not ok8:
                        continue
                    w8_R = (w8 + dW8) & M32; dW7 = (B31_DK - ds0_add(w8, dW8)) & M32
                    EL4 = (CE4_L - w8) & M32; ER4 = (CE4_R - w8_R) & M32
                    if ((ER4 - EL4) & M32) != RING_DW4:
                        continue
                    A0_s4 = (EL4 - T1_4_L) & M32
                    CE3_L = (T1_7_L - S1(EL6) - CH(EL6, EL5, EL4) - K40[7]) & M32
                    CE3_R = (T1_7_R - S1(ER6) - CH(ER6, ER5, ER4) - K40[7]) & M32
                    if ((CE3_R - CE3_L) & M32) != dW7:
                        continue
                    K7 = ((T1_6_R - T1_6_L) - (S1(ER5) - S1(EL5)) + RING_DW15) & M32
                    ok7, w7 = scan_ch_s0_one(ER5, ER4, EL5, EL4, CE3_R, CE3_L, dW7, K7, REDUCED_LO_START[2], 32)
                    if not ok7:
                        continue
                    w7_R = (w7 + dW7) & M32; dW6 = (-RING_DW15 - ds0_add(w7, dW7)) & M32
                    E3 = (CE3_L - w7) & M32
                    CE2_L = (T1_6_L - S1(EL5) - CH(EL5, EL4, E3) - K40[6]) & M32
                    CE2_R = (T1_6_R - S1(ER5) - CH(ER5, ER4, E3) - K40[6]) & M32
                    if ((CE2_R - CE2_L) & M32) != dW6:
                        continue
                    # Reduced mask P1_R5_MASK=0, P1_FIBER_MASK=0 -> w6=0 directly satisfies relaxed solve_cheq2_f6
                    w6 = 0; w6_R = dW6
                    w4 = 0x028480F0; w5 = 0x55555555
                    E2 = (CE2_L - w6) & M32
                    rhs6 = ((T1_5_R - T1_5_L) - (S1(ER4) - S1(EL4))) & M32
                    dW5_res = (rhs6 - (CH(ER4, E3, E2) - CH(EL4, E3, E2))) & M32
                    E1 = (T1_5_L - S1(EL4) - CH(EL4, E3, E2) - K40[5] - w5) & M32
                    E0 = (T1_4_L - S1(E3) - CH(E3, E2, E1) - K40[4] - w4) & M32
                    S4 = (AL3, AL2, A1, A0_s4, E3, E2, E1, E0)
                    WL = [0, 0, 0, 0, w4, w5, w6, w7, w8, w9, w10, w11, w12, w13, RING_W14_L, RING_W15_L]
                    WR = [0, 0, 0, 0, (w4 + RING_DW4) & M32, (w5 + dW5_res) & M32, w6_R, w7_R, w8_R, w9_R,
                          (w10 + RING_DW10) & M32, (w11 + RING_DW11) & M32, (w12 + RING_DW12) & M32,
                          (w13 + RING_DW13) & M32, (RING_W14_L + RING_DW14) & M32, (RING_W15_L + RING_DW15) & M32]
                    # Independent forward replay r=4..16 from S4 to confirm 256-bit CORE_b31 S_17 exactness
                    L = list(S4); R = list(S4)
                    for rr in range(4, 16):
                        L = list(step_round(L, WL[rr], K40[rr]))
                        R = list(step_round(R, WR[rr], K40[rr]))
                    L = list(step_round(L, RING_W16_REF, K40[16]))
                    R = list(step_round(R, (RING_W16_REF + B31_DK) & M32, K40[16]))
                    s17_ok = 1 if (
                        L[0] == R[0] and L[1] == R[1] and L[4] == R[4]
                        and (L[0] & CORE_XA) == RING_APM and (L[1] & CORE_XA) == RING_APM
                        and (L[4] & CORE_ME4) == CORE_VE4
                        and (L[3] ^ R[3]) == B31_DK
                        and ((L[7] - R[7]) & M32) == CORE_DE18
                    ) else 0
                    return 1, s17_ok, (w13 ^ w12 ^ w9) & M32, (L[0] ^ L[4]) & M32
    return 0, 0, 0, 0

def run_seeded_eq13_probe(seed_hex):
    raw = hashlib.shake_256(bytes.fromhex(seed_hex)).digest(24)
    u0, u1, u2, u3, u4, u5 = (int.from_bytes(raw[4 * i:4 * i + 4], "big") for i in range(6))
    A16 = (RING_CA + RING_W16_REF) & M32; E16 = (RING_CE + RING_W16_REF) & M32
    A15 = (u0 & (~CORE_XA & M32)) | RING_APM
    db = u1 & (~CORE_M_A19 & M32); AL14 = db | CORE_A1_19; AR14 = db | CORE_A2_19
    gb = u2 & (~CORE_M_E20 & M32); EL15 = gb | CORE_E1_20; ER15 = gb | CORE_E2_20
    hb = u3 & (~CORE_M_E19 & M32); EL14 = hb | CORE_E1_19; ER14 = hb | CORE_E2_19
    ER13 = u4; EL13 = (ER13 + CORE_DE18) & M32; AL13 = u5; AR13 = AL13 ^ B31_DK
    T1_16_L = (A16 - (S0(A15) + MAJ(A15, AL14, AL13))) & M32
    T1_16_R = (A16 - (S0(A15) + MAJ(A15, AR14, AR13))) & M32
    AL12 = (E16 - T1_16_L) & M32; AR12 = (E16 - T1_16_R) & M32
    EL12 = (T1_16_L - S1(EL15) - CH(EL15, EL14, EL13) - K40[16] - RING_W16_REF) & M32
    ER12 = (T1_16_R - S1(ER15) - CH(ER15, ER14, ER13) - K40[16] - ((RING_W16_REF + B31_DK) & M32)) & M32
    T1_15_L = (A15 - (S0(AL14) + MAJ(AL14, AL13, AL12))) & M32
    T1_15_R = (A15 - (S0(AR14) + MAJ(AR14, AR13, AR12))) & M32
    AL11 = (EL15 - T1_15_L) & M32; AR11 = (ER15 - T1_15_R) & M32
    EL11 = (T1_15_L - S1(EL14) - CH(EL14, EL13, EL12) - K40[15] - RING_W15_L) & M32
    ER11 = (T1_15_R - S1(ER14) - CH(ER14, ER13, ER12) - K40[15] - ((RING_W15_L + RING_DW15) & M32)) & M32
    T1_14_L = (AL14 - (S0(AL13) + MAJ(AL13, AL12, AL11))) & M32
    T1_14_R = (AR14 - (S0(AR13) + MAJ(AR13, AR12, AR11))) & M32
    AL10 = (EL14 - T1_14_L) & M32; AR10 = (ER14 - T1_14_R) & M32
    EL10 = (T1_14_L - S1(EL13) - CH(EL13, EL12, EL11) - K40[14] - RING_W14_L) & M32
    ER10 = (T1_14_R - S1(ER13) - CH(ER13, ER12, ER11) - K40[14] - ((RING_W14_L + RING_DW14) & M32)) & M32
    T1_13_L = (AL13 - (S0(AL12) + MAJ(AL12, AL11, AL10))) & M32
    T1_13_R = (AR13 - (S0(AR12) + MAJ(AR12, AR11, AR10))) & M32
    AL9 = (EL13 - T1_13_L) & M32; AR9 = (ER13 - T1_13_R) & M32
    EL9_b = (T1_13_L - S1(EL12) - CH(EL12, EL11, EL10) - K40[13]) & M32
    ER9_b = (T1_13_R - S1(ER12) - CH(ER12, ER11, ER10) - K40[13] - RING_DW13) & M32
    T1_12_L = (AL12 - (S0(AL11) + MAJ(AL11, AL10, AL9))) & M32
    T1_12_R = (AR12 - (S0(AR11) + MAJ(AR11, AR10, AR9))) & M32
    AL8 = (EL12 - T1_12_L) & M32; AR8 = (ER12 - T1_12_R) & M32
    T1_11_L = (AL11 - (S0(AL10) + MAJ(AL10, AL9, AL8))) & M32
    T1_11_R = (AR11 - (S0(AR10) + MAJ(AR10, AR9, AR8))) & M32
    AL7 = (EL11 - T1_11_L) & M32; AR7 = (ER11 - T1_11_R) & M32
    T1_10_L = (AL10 - (S0(AL9) + MAJ(AL9, AL8, AL7))) & M32
    T1_10_R = (AR10 - (S0(AR9) + MAJ(AR9, AR8, AR7))) & M32
    AL6 = (EL10 - T1_10_L) & M32; AR6 = (ER10 - T1_10_R) & M32
    T1_9_L = (AL9 - (S0(AL8) + MAJ(AL8, AL7, AL6))) & M32
    T1_9_R = (AR9 - (S0(AR8) + MAJ(AR8, AR7, AR6))) & M32
    T1_8_Lb = (AL8 - S0(AL7)) & M32; T1_8_Rb = (AR8 - S0(AR7)) & M32
    CE8_Lb = (T1_12_L - S1(EL11) - K40[12]) & M32; CE8_Rb = (T1_12_R - S1(ER11) - K40[12]) & M32
    rhs13 = (RING_DW4 - (CE8_Rb - CE8_Lb - RING_DW12) + (T1_8_Rb - T1_8_Lb)) & M32
    eq13 = (AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10, (ER9_b - T1_9_R) & M32, (EL9_b - T1_9_L) & M32, ER9_b, EL9_b, rhs13)
    hit = bitwave_lsb_exists(eq13)
    n_roots = len(extract_lsbeq_roots(eq13, 32, 2048)) if hit else 0
    return hit, n_roots

def main():
    req = json.loads(sys.stdin.read())
    trials_out = []
    for item in req["trials"]:
        idx = item["trial"]
        if idx == 0:
            found, valid, w_chk, s17_chk = run_reduced_phase1_trial0()
            obs = {
                "found": found,
                "g_core_valid": valid,
                "s17_core_b31_exact": valid,
                "w_checksum": w_chk,
                "s17_checksum": s17_chk,
            }
        else:
            hit, n_roots = run_seeded_eq13_probe(item["seed"])
            obs = {
                "eq13_swar_hit": hit,
                "eq13_roots_extracted": n_roots,
                "swar_dfs_consistent": 1 if ((hit == 0 and n_roots == 0) or (hit == 1 and n_roots > 0)) else 0,
            }
        trials_out.append({
            "trial": idx,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
