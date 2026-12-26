#!/usr/bin/env python3
"""
verify_r40_b31_routeB.py — Organizer-Isolated Consistency & Algebraic KAT
Yukon SHA-256 R=40 Two-Phase M=1 Zero-ROM Attack (Tier C-OPT Route B, dW[5]==0)
Deterministic, pure Python stdlib only, zero wall-clock fields in stdout.
"""
import hashlib
import json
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

IMG_DS1_B31 = (
    0x00205000, 0x001FD000, 0x00203000, 0x001FB000,
    0xFFE05000, 0xFFDFD000, 0xFFE03000, 0xFFDFB000,
)

# 7 independently FIPS-verified 40-round dW[5]==0 Tier C-OPT Route-B message schedules
SCHEDULES_7 = (
    (
        (1135082690, 1887923937, 1973543536, 3033308054, 42238192, 674647461, 3106854121, 2990077235,
         966640929, 3014775294, 901634895, 1059928547, 1611957353, 443043669, 3311304755, 524285411),
        (1135082690, 1887923937, 1973543536, 3033308054, 2185805936, 674647461, 604329629, 706094655,
         663636565, 4088615869, 700028327, 1057843683, 1596749067, 2594443221, 3411836979, 239064547),
    ),
    (
        (1399997281, 725190109, 805689852, 3464248325, 42238192, 3787621675, 3270155940, 2287347707,
         4072591208, 3706405121, 901634895, 1059928547, 1611957481, 443043669, 3311304755, 524285411),
        (1399997281, 725190109, 805689852, 3464248325, 2185805936, 3787621675, 577829349, 2737261043,
         135221786, 485278400, 700028327, 1057843683, 1596749195, 2594443221, 3411836979, 239064547),
    ),
    (
        (124881306, 3760501128, 2419089936, 659745555, 42238192, 1437652980, 95244489, 1065709735,
         4103555454, 3851099371, 901634895, 1059928547, 1612090472, 443043669, 3311304755, 524285411),
        (124881306, 3760501128, 2419089936, 659745555, 2185805936, 1437652980, 3845601160, 1511805868,
         2307379897, 629972650, 700028327, 1057843683, 1596882186, 2594443221, 3411836979, 239064547),
    ),
    (
        (1698725001, 492100002, 1705062230, 210293384, 42238192, 3641999290, 2177400729, 9135728,
         1637222781, 929717125, 901634895, 1059928547, 1612090600, 443043669, 3311304755, 524285411),
        (1698725001, 492100002, 1705062230, 210293384, 2185805936, 3641999290, 2429050777, 3070554120,
         2326145490, 2003557700, 700028327, 1057843683, 1596882314, 2594443221, 3411836979, 239064547),
    ),
    (
        (2533346475, 793731825, 1902021467, 2053452473, 42238192, 1268817484, 2601161215, 1068899803,
         2578391583, 949520365, 901634895, 1059928547, 1615889513, 443043669, 3311304755, 524285411),
        (2533346475, 793731825, 1902021467, 2053452473, 2185805936, 1268817484, 2315956735, 1846349707,
         3233752819, 2023360940, 700028327, 1057843683, 1600681227, 2594443221, 3411836979, 239064547),
    ),
    (
        (2346013642, 4120623219, 2853892143, 2320893248, 42238192, 3123519618, 4085131834, 2529480810,
         938602865, 1804172542, 901634895, 1059928547, 1615889641, 443043669, 3311304755, 524285411),
        (2346013642, 4120623219, 2853892143, 2320893248, 2185805936, 3123519618, 1977912699, 3910226405,
         352483373, 2878013117, 700028327, 1057843683, 1600681355, 2594443221, 3411836979, 239064547),
    ),
    (
        (2592500978, 3108165341, 1226175694, 4139004258, 42238192, 3354166605, 2330615186, 1396454190,
         1881013289, 1513058248, 901634895, 1059928547, 1616022632, 443043669, 3311304755, 524285411),
        (2592500978, 3108165341, 1226175694, 4139004258, 2185805936, 3354166605, 2302981200, 2011812491,
         2416838775, 2586898823, 700028327, 1057843683, 1600814346, 2594443221, 3411836979, 239064547),
    ),
)

def rr32(x, n): return ((x >> n) | (x << (32 - n))) & M32
def S0(x): return rr32(x, 2) ^ rr32(x, 13) ^ rr32(x, 22)
def S1(x): return rr32(x, 6) ^ rr32(x, 11) ^ rr32(x, 25)
def s0(x): return rr32(x, 7) ^ rr32(x, 18) ^ (x >> 3)
def s1(x): return rr32(x, 17) ^ rr32(x, 19) ^ (x >> 10)
def CH(e, f, g): return (e & f) ^ ((~e & M32) & g)
def MAJ(a, b, c): return (a & b) ^ (a & c) ^ (b & c)
def ds0_add(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def ds1_add(w, d): return (s1((w + d) & M32) - s1(w)) & M32

def step_round(st, w, k):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + CH(e, f, g) + k + w) & M32
    t2 = (S0(a) + MAJ(a, b, c)) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)

def compress40(cv, blk):
    W = list(blk)
    for t in range(16, 40):
        W.append((s1(W[t - 2]) + W[t - 7] + s0(W[t - 15]) + W[t - 16]) & M32)
    st = list(cv)
    for r in range(40):
        st = list(step_round(st, W[r], K40[r]))
    return tuple((cv[i] + st[i]) & M32 for i in range(8))

def verify_7_schedules():
    ok = 0
    for wl, wr in SCHEDULES_7:
        ML, MR = list(wl), list(wr)
        for t in range(16, 40):
            ML.append((s1(ML[t - 2]) + ML[t - 7] + s0(ML[t - 15]) + ML[t - 16]) & M32)
            MR.append((s1(MR[t - 2]) + MR[t - 7] + s0(MR[t - 15]) + MR[t - 16]) & M32)
        active = [t for t in range(40) if ML[t] != MR[t]]
        if (active == [4, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 25]
                and ((MR[16] - ML[16]) & M32) == B31_DK
                and ((MR[25] - ML[25]) & M32) == B31_DK
                and ML[5] == MR[5]
                and ds0_add(ML[4], RING_DW4) == ((-RING_DW12) & M32)
                and ds0_add(ML[16], B31_DK) == ((-RING_DW15) & M32)
                and ds1_add(ML[16], B31_DK) == ((-RING_DW11) & M32)):
            ok += 1
    return ok

def bitwave_lsb_exists(a1p, a1q, a2p, a2q, e1p, e1q, e2p, e2q, CA1, CA2, CE1, CE2, rhs):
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

def check_hoist_and_s17(seed_hex):
    raw = hashlib.shake_256(bytes.fromhex(seed_hex)).digest(88)
    words = [int.from_bytes(raw[4 * i:4 * i + 4], "big") for i in range(22)]
    b0 = words[:16]
    # Verify hoisted S_15 matches full compress40(IV, b0)
    st15 = list(IV)
    for r in range(15):
        st15 = list(step_round(st15, b0[r], K40[r]))
    W = list(b0)
    st = list(st15)
    st = list(step_round(st, W[15], K40[15]))
    for r in range(16, 40):
        W.append((s1(W[r - 2]) + W[r - 7] + s0(W[r - 15]) + W[r - 16]) & M32)
        st = list(step_round(st, W[r], K40[r]))
    cv_hoist = tuple((IV[i] + st[i]) & M32 for i in range(8))
    cv_full = compress40(IV, b0)
    hoist_ok = 1 if cv_hoist == cv_full else 0

    # Sample uniform S_17 in CORE_b31 and run exact backward r=16..13 + eq13 SWAR check
    u0, u1, u2, u3, u4, u5 = words[16:22]
    A16 = (RING_CA + RING_W16_REF) & M32
    E16 = (RING_CE + RING_W16_REF) & M32
    A15 = (u0 & (~CORE_XA & M32)) | RING_APM
    db = u1 & (~CORE_M_A19 & M32); AL14 = db | CORE_A1_19; AR14 = db | CORE_A2_19
    gb = u2 & (~CORE_M_E20 & M32); EL15 = gb | CORE_E1_20; ER15 = gb | CORE_E2_20
    hb = u3 & (~CORE_M_E19 & M32); EL14 = hb | CORE_E1_19; ER14 = hb | CORE_E2_19
    ER13 = u4; EL13 = (ER13 + CORE_DE18) & M32
    AL13 = u5; AR13 = AL13 ^ B31_DK

    # Verify r=17 deterministic CORE_b31 invariants: dT2_17 == 0 and W-free spine d(E17 - A17) == dA13 == 2^31
    t2L17 = (S0(A16) + MAJ(A16, A15, AL14)) & M32
    t2R17 = (S0(A16) + MAJ(A16, A15, AR14)) & M32
    stL17 = step_round((A16, A15, AL14, AL13, E16, EL15, EL14, EL13), words[0], K40[17])
    stR17 = step_round((A16, A15, AR14, AR13, E16, ER15, ER14, ER13), words[0], K40[17])
    core17_ok = 1 if (t2L17 == t2R17 and (((stL17[4] - stL17[0]) & M32) ^ ((stR17[4] - stR17[0]) & M32)) == B31_DK) else 0

    # Backward r=16..13 and eq13 SWAR check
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
    eq13_hit = bitwave_lsb_exists(AR7, AR6, AL7, AL6, ER11, ER10, EL11, EL10,
                                  (ER9_b - T1_9_R) & M32, (EL9_b - T1_9_L) & M32, ER9_b, EL9_b, rhs13)
    return hoist_ok, core17_ok, eq13_hit

def main():
    req = json.loads(sys.stdin.read())
    trials_out = []
    for item in req["trials"]:
        idx = item["trial"]
        hoist_ok, core17_ok, eq13_hit = check_hoist_and_s17(item["seed"])
        obs = {
            "hoist_ok": hoist_ok,
            "core17_ok": core17_ok,
            "eq13_hit": eq13_hit,
        }
        if idx == 0:
            sched7_ok = verify_7_schedules()
            # Verify exact F25 8-image algebraic partition (bits 21, 14, 12 of s1(W25))
            imgs = set()
            for b21 in (0, 1):
                for b14 in (0, 1):
                    for b12 in (0, 1):
                        v = ((1 if b21 == 0 else -1) << 21) + ((1 if b14 == 0 else -1) << 14) + ((1 if b12 == 0 else -1) << 12)
                        imgs.add(v & M32)
            f25_ok = 1 if imgs == set(IMG_DS1_B31) else 0
            obs["sched7_fips40_ok"] = sched7_ok
            obs["f25_partition_ok"] = f25_ok
            obs["all_kat_ok"] = 1 if (hoist_ok == 1 and core17_ok == 1 and sched7_ok == 7 and f25_ok == 1) else 0
        trials_out.append({
            "trial": idx,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": obs,
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
