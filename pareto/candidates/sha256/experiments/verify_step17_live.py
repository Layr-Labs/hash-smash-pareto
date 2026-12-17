"""Verify 190324_W12_E18Z Steps 0..18, cleared Step-18 cliffs, live witnesses, Suffix24 & 5-word schedule bijection."""
import hashlib
import json
import sys

M = 0xFFFFFFFF
DW8 = 0x80000000
DW9 = 0xEF002000
DW10 = 0x80000000
DW11 = 0xEBFBCAA8
DW12 = 0xFFDFB000
F8_TGT = 0x10FFE000
DW11_MASK = 0x14044AA8
DW11_BITS = (3, 5, 7, 9, 11, 14, 18, 26, 28)
W11_FREE = 0xE8A99155
W11_COSET_BASIS = (0x02000400, 0x01022002, 0x00400002, 0x00100002, 0x00002400)
W11_T1 = {0xC0017CBF, 0xBFFE7CBF, 0xBFFE7CC1, 0x40017CBF, 0xC0017CC1, 0x40017CC1, 0x3FFE7CBF, 0x3FFE7CC1}
W11_T2 = {0xC001833F, 0xBFFE833F, 0x4001833F, 0xBFFE8341, 0xC0018341, 0x3FFE8341, 0x3FFE833F, 0x40018341}
K39 = [
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e,
]
IV = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19]
CORE_CV = [0xd7676048, 0x023a5374, 0x1649b6af, 0x3ae22b95, 0x3646926a, 0xb7613125, 0x273ba9c7, 0xdf3dcd00]
CORE_ML = [
    0xb4eefe1c, 0xfb917431, 0x29b10c0e, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0x4bc9afd3, 0x71359d55, 0x80000408, 0x54cc4406, 0x31a6d998, 0xe4051674, 0xc9a01073, 0xa720efdc,
]
CORE_MR = [
    0xb4eefe1c, 0xfb917431, 0x29b10c0e, 0x00000000, 0x00000000, 0x00000000, 0x00000000, 0x00000000,
    0xcbc9afd3, 0x6035bd55, 0x00000408, 0x40c80eae, 0x31868998, 0xe4051674, 0xc9a01073, 0xa720efdc,
]
ST17L_190324 = [0xc23b42b3, 0xcd420365, 0x16dfa319, 0x305a4209, 0xa43dfa5c, 0x64ada895, 0x2d879805, 0xab3e0ba8]
LIVE_WITS = [(1, 4241245186, 1927863476, [4012817645, 575653220, 588191616, 147545378, 3451233656, 2481594185, 3316146920, 3030603278, 2273618068, 2187278329, 3320977498, 1821689103, 577908411, 367277421, 2239233726, 3269550494], [210586966, 749860283, 893251239, 4247706683, 4103882078, 3949038223, 4058266776, 3326971699], [2276569036, 4188086281, 2956885093, 2850724055, 1242943644, 3286868468, 994587294, 3801275393, 1677959315, 2067236358, 1373127354, 4241245186, 833018264, 3827651964, 3382710387, 2803970012], [2276569036, 4188086281, 2956885093, 2850724055, 1242943644, 3286868468, 994587294, 3801275393, 3825442963, 1782031878, 3520611002, 3905425066, 830900632, 3827651964, 3382710387, 2803970012]), (1, 1955873811, 2348051802, [4012817645, 575653220, 588191616, 147545378, 3451233656, 2481594185, 3316146920, 3030603278, 2273618068, 2187278329, 3320977498, 1821689103, 577908411, 367277421, 2239233726, 3269550642], [1165294070, 2677258394, 190440700, 2404966280, 119838078, 3634937459, 612907606, 1848175915], [1202844140, 1222108218, 1425610002, 684322483, 1509652583, 3782535875, 2470522831, 824177572, 4050151024, 2071370389, 3652065358, 1955873811, 833018264, 3827651964, 3382710387, 2803970012], [1202844140, 1222108218, 1425610002, 684322483, 1509652583, 3782535875, 2470522831, 824177572, 1902667376, 1786165909, 1504581710, 1620053691, 830900632, 3827651964, 3382710387, 2803970012]), (1, 1959543811, 787278791, [4012817645, 575653220, 588191616, 147545378, 3451233656, 2481594185, 3316146920, 3030603278, 2273618068, 2187278329, 3320977498, 1821689103, 577908411, 367277421, 2239233726, 3269550655], [1235640198, 2972379552, 2515104934, 3479473225, 3266466663, 4053806605, 3011875653, 262307961], [1202827388, 1440469343, 4074578960, 1140288743, 2313026413, 842811353, 1315393149, 1934773083, 97079658, 3216344192, 3244445282, 1959543811, 833018264, 3827651964, 3382710387, 2803970012], [1202827388, 1440469343, 4074578960, 1140288743, 2313026413, 842811353, 1315393149, 1934773083, 2244563306, 2931139712, 1096961634, 1623723691, 830900632, 3827651964, 3382710387, 2803970012]), (1, 1961640966, 756050882, [4012817645, 575653220, 588191616, 147545378, 3451233656, 2481594185, 3316146920, 3030603278, 2273618068, 2187278329, 3320977498, 1821689103, 577908411, 367277421, 2239233726, 3269550655], [1235640198, 2972379552, 2515104934, 3479473225, 3266466663, 4053806605, 3011875653, 262307961], [1202827388, 1440469343, 4074578960, 1138191588, 643799016, 1224898711, 168749478, 1358230383, 963228678, 3216344192, 3244445282, 1961640966, 833018264, 3827651964, 3382710387, 2803970012], [1202827388, 1440469343, 4074578960, 1138191588, 643799016, 1224898711, 168749478, 1358230383, 3110712326, 2931139712, 1096961634, 1625820846, 830900632, 3827651964, 3382710387, 2803970012])]


def rr(x, n):
    return ((x >> n) | (x << (32 - n))) & M


def S0(x):
    return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)


def S1(x):
    return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)


def s0(x):
    return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)


def s1(x):
    return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)


def step(st, r, w):
    a, b, c, d, e, f, g, h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K39[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return [(t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g]


def expand_w39(m16):
    w = list(m16) + [0] * 23
    for i in range(16, 39):
        w[i] = (s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M
    return w


def run_steps(cv, w, n):
    st = list(cv)
    for r in range(n):
        st = step(st, r, w[r])
    return st


def compress39_full(cv, m16):
    w = expand_w39(m16)
    st = run_steps(cv, w, 39)
    return [(cv[i] + st[i]) & M for i in range(8)]


def compress39_suffix24(cv, m15, w15):
    st = list(cv)
    for r in range(15):
        st = step(st, r, m15[r])
    w = list(m15) + [w15] + [0] * 23
    st = step(st, 15, w15)
    for i in range(16, 39):
        w[i] = (s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M
        st = step(st, i, w[i])
    return [(cv[i] + st[i]) & M for i in range(8)]


def derive_w11_base(dw11):
    v11 = ((DW11_MASK - dw11) & M) >> 1
    w = v11
    y = s0(w)
    if (((y >> 6) ^ (y >> 7)) & 1) != 0:
        w ^= 1 << 10
    if (((y >> 6) ^ (y >> 10)) & 1) != 1:
        w ^= 1 << 17
    if (((y >> 15) ^ (y >> 17)) & 1) != 1:
        w ^= 1 << 1
    return w


def force_f8_b31(w8):
    y = s0(w8)
    for bit_y, bit_w, target in ((13, 20, 1), (24, 10, 0), (28, 3, 0)):
        if ((y >> bit_y) & 1) != target:
            w8 ^= 1 << bit_w
            y = s0(w8)
    return w8


def check_190324_core(cv, mL, mR):
    wL = expand_w39(mL)
    wR = expand_w39(mR)
    s17L = run_steps(cv, wL, 18)
    s17R = run_steps(cv, wR, 18)
    s18L = step(s17L, 18, wL[18])
    s18R = step(s17R, 18, wR[18])
    c18 = (S0(s17L[0]) + ((s17L[0] & s17L[1]) ^ (s17L[0] & s17L[2]) ^ (s17L[1] & s17L[2])) - s17L[3]) & M
    cliffs_ok = (
        c18 == 0x9E1ACFA6
        and ((c18 >> 16) & 1) == 0
        and (((c18 >> 17) ^ (s17L[0] >> 17)) & 1) == 0
        and ((c18 >> 24) & 1) == 0
        and (((c18 >> 25) ^ (s17L[0] >> 25)) & 1) == 0
    )
    core_ok = (
        ((s17R[1] - s17L[1]) & M) == 0xF9FE0000
        and (s17L[1] ^ s17R[1]) == 0x0A020000
        and ((s17R[0] - s17L[0]) & M) == 0
        and (s17L[4] ^ s17R[4]) == 0x01053803
        and ((s17R[4] - s17L[4]) & M) == 0x00FAC803
        and ((s18R[0] - s18L[0]) & M) == 0x80000000
        and ((s18R[4] - s18L[4]) & M) == 0
        and all(((wR[i] - wL[i]) & M) == 0 for i in range(18, 24))
        and ((wR[24] - wL[24]) & M) == 0x06020000
        and ((wR[25] - wL[25]) & M) == 0
        and ((wR[27] - wL[27]) & M) == 0
        and ((s17L[0] >> 31) & 1) == ((s17L[1] >> 31) & 1)
        and ((s17L[0] >> 26) & 1) == 0
    )
    return core_ok, cliffs_ok


def trial0_core_cliffs_and_w11():
    core_ok, cliffs_ok = check_190324_core(CORE_CV, CORE_ML, CORE_MR)
    live_ok = 0
    for tr, w11, w18, b0, cv, mL, mR in LIVE_WITS:
        if compress39_full(IV, b0) != cv:
            continue
        ok_c, ok_f = check_190324_core(cv, mL, mR)
        wL = expand_w39(mL)
        if ok_c and ok_f and tr == 1 and wL[11] == w11 and wL[18] == w18:
            live_ok += 1
    spans_ok = split_ok = subspace_ok = 0
    for m in range(512):
        v11 = 0
        for i, b in enumerate(DW11_BITS):
            if (m >> i) & 1:
                v11 |= 1 << b
        dw11 = (DW11_MASK - 2 * v11) & M
        base = derive_w11_base(dw11)
        y = s0(base)
        ds = (s0((base + dw11) & M) - y) & M
        eq12 = (
            (base & DW11_MASK) == v11
            and ((y >> 6) & 1) == ((y >> 7) & 1)
            and ((y >> 6) & 1) != ((y >> 10) & 1)
            and ((y >> 15) & 1) != ((y >> 17) & 1)
        )
        if (ds in W11_T1 or ds in W11_T2) and eq12:
            spans_ok += 1
        if (((y >> 6) & 1) == 0 and ds in W11_T1) or (((y >> 6) & 1) == 1 and ds in W11_T2):
            split_ok += 1
        if (base & W11_FREE) == 0 and all(((s0(((base ^ v) + dw11) & M) - s0(base ^ v)) & M) in (W11_T1 | W11_T2) for v in W11_COSET_BASIS):
            subspace_ok += 1
    return {
        "core_190324_ok": int(core_ok),
        "step18_cliffs_ok": int(cliffs_ok),
        "live_wits_ok": live_ok,
        "live_wits_total": len(LIVE_WITS),
        "w11_spans_512_ok": spans_ok,
        "w11_t12_split_512_ok": split_ok,
        "w11_subspace_512_ok": subspace_ok,
        "all_trial0_ok": int(core_ok and cliffs_ok and live_ok == len(LIVE_WITS) and spans_ok == 512 and split_ok == 512 and subspace_ok == 512),
    }


def trial_step17_live(seed_hex):
    raw = hashlib.shake_256(bytes.fromhex(seed_hex)).digest(96)
    words = [int.from_bytes(raw[4 * i : 4 * i + 4], "big") for i in range(24)]
    m5_15 = words[:11]
    w16, w17, w18, w19, w20 = words[11:16]
    # 1. Exact 5-word backward triangular schedule bijection (m0..m4) <-> (W16..W20)
    m4 = (w20 - s1(w18) - m5_15[8] - s0(m5_15[0])) & M
    m3 = (w19 - s1(w17) - m5_15[7] - s0(m4)) & M
    m2 = (w18 - s1(w16) - m5_15[6] - s0(m3)) & M
    m1 = (w17 - s1(m5_15[10]) - m5_15[5] - s0(m2)) & M
    m0 = (w16 - s1(m5_15[9]) - m5_15[4] - s0(m1)) & M
    w = [m0, m1, m2, m3, m4] + m5_15 + [0] * 5
    for i in range(16, 21):
        w[i] = (s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M
    bwd5_ok = int(w[16:21] == [w16, w17, w18, w19, w20])

    # 2. W[15] Suffix24 equivalence vs full unmodified 39-round compression
    m15 = words[:15]
    w15_a, w15_b = words[15], (words[15] + 1) & M
    s24_ok = int(
        compress39_full(IV, m15 + [w15_a]) == compress39_suffix24(IV, m15, w15_a)
        and compress39_full(IV, m15 + [w15_b]) == compress39_suffix24(IV, m15, w15_b)
    )

    # 3. b=31 orthogonal 3-bit f8_ok/f10_ok forcing & Bit-31 sink identity
    w8f = force_f8_b31(words[16])
    f8_ok = int(((s0((w8f + DW8) & M) - s0(w8f)) & M) == F8_TGT)
    w10f = force_f8_b31(words[17])
    f10_ok = int(((s0((w10f + DW10) & M) - s0(w10f)) & M) == F8_TGT)
    x = words[18]
    sink_ok = int(((x + DW8) & M) == (x ^ DW8) == ((x - DW8) & M))

    # 4. Universal hidden Step-18 carry-highway law on 190324_W12_E18Z for random w18
    st18 = step(ST17L_190324, 18, words[19])
    e18, a18 = st18[4], st18[0]
    a17 = ST17L_190324[0]
    cliff17_ok = int(not (((e18 >> 16) & 1) == 0 and ((a18 >> 17) & 1) == ((a17 >> 17) & 1)) or ((e18 >> 17) & 1) == 0)
    cliff25_ok = int(not (((e18 >> 24) & 1) == 0 and ((a18 >> 25) & 1) == ((a17 >> 25) & 1)) or ((e18 >> 25) & 1) == 0)
    return {
        "sfs_bwd5_bijection_ok": bwd5_ok,
        "suffix24_ok": s24_ok,
        "f8_forced_ok": f8_ok,
        "f10_forced_ok": f10_ok,
        "b31_sink_ok": sink_ok,
        "cliff17_law_ok": cliff17_ok,
        "cliff25_law_ok": cliff25_ok,
    }


def main():
    req = json.loads(sys.stdin.read())
    trials = []
    for item in req["trials"]:
        idx = int(item["trial"])
        obs = trial0_core_cliffs_and_w11() if idx == 0 else trial_step17_live(item["seed"])
        trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, separators=(",", ":"), sort_keys=True))


if __name__ == "__main__":
    main()
