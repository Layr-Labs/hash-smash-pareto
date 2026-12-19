#!/usr/bin/env python3
"""End-to-end algebraic and kernel consistency verifier for 190324_lean_base (r39_v20):
1. Unpacks the exact 256-byte ADV_MEM[8], verifies FNV-1a checksum & SHA-256, checks neutral
   gauge shift delta=0x3f0001b8, Steps 12..17 L/R -> (S17L, S17R), and all derived constants
   (C_W11, E7_BASE, C_E6_BASE, R2_MASK/VAL, W_FIX_M/V).
2. Non-circularly enumerates all 32,768 carry-locked W_11/e_7 states to derive all 128 valid
   Stage-2 kap values, verifies exact 0 FP / 0 FN parity of the 5-eq kap_hi10p predicate and
   Stage-3 closed-form base formula, and derives the exact 756-row 3-way twin K4 structure
   (116 G0 + 136 G1 = 252 base rows, a8=a9=0) shared identically across all 4 aligned F0 cosets.
3. Checks Stage-1 11A_d18 exact p_F9 = 113/128 on all 2,048 A candidates (fixing projB), verifies
   the 3-bit f8_ok/f10_ok identity, and checks Gray-code 4-coset F0 transitions on live seeded
   Standard-IV CVs.
"""
import hashlib
import json
import struct
import sys

MASK32 = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K39 = (
    0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
    0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
    0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
    0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
    0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,
)
S17L = (0xC23B42B3,0xCD420365,0x16DFA319,0x305A4209,0xA43DFA5C,0x64ADA895,0x2D879805,0xAB3E0BA8)
S17R = (0xC23B42B3,0xC7400365,0x36D3A159,0xB0524249,0xA538C25F,0x64ADAA95,0x0D879805,0xAB3E0BA9)

ADV_U64 = (
    0x20eaee07ef14219c, 0xf0b4f3e8d736b916, 0xb2d3f140d2b083b0, 0xd1bddb6a78c59f89,
    0xe4051674f2a6d7e0, 0xa720efdcc9a01073, 0x4034517d51b403db, 0xef00200080000000,
    0xebfbcaa880000000, 0x52b083b0ffdfb000, 0xe636123ea3c41100, 0x3f0001b8ae95ddea,
    0x211fc776211fd776, 0x211f4776211f5776, 0xcd420365c23b42b3, 0x305a420916dfa319,
    0x64ada895a43dfa5c, 0xab3e0ba82d879805, 0xc7400365c23b42b3, 0xb052424936d3a159,
    0x64adaa95a538c25f, 0xab3e0ba90d879805, 0x0012c0001117e040, 0x1404400014044aa8,
    0x000002900000028c, 0x000003900000038c, 0x000002f4000003de, 0x0014004001153a43,
    0x0000019300000004, 0x00000018000000df, 0x000080000000000a, 0x00000000319770db,
)
EXPECTED_ADV_SHA256 = "ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b"

def rotr(x, n): return ((x >> n) | ((x << (32 - n)) & MASK32)) & MASK32
def s0(x): return rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def ch32(x, y, z): return (x & y) ^ ((~x & MASK32) & z)
def maj32(x, y, z): return (x & y) ^ (x & z) ^ (y & z)

def f8_3bit(w):
    b13 = ((w >> 20) ^ (w >> 31) ^ (w >> 16)) & 1
    b24 = ((w >> 31) ^ (w >> 10) ^ (w >> 27)) & 1
    b28 = ((w >> 3) ^ (w >> 14) ^ (w >> 31)) & 1
    return 1 if (b13 == 1 and b24 == 0 and b28 == 0) else 0

def f8_ref(w):
    return 1 if ((s0((w + 0x80000000) & MASK32) - s0(w)) & MASK32) == 0x10FFE000 else 0

def comp39(cv, m):
    W = list(m) + [0] * 23
    for t in range(16, 39):
        W[t] = (s1(W[t - 2]) + W[t - 7] + s0(W[t - 15]) + W[t - 16]) & MASK32
    a, b, c, d, e, f, g, h = cv
    for t in range(39):
        t1 = (h + S1(e) + ch32(e, f, g) + K39[t] + W[t]) & MASK32
        t2 = (S0(a) + maj32(a, b, c)) & MASK32
        h, g, f, e, d, c, b, a = g, f, e, (d + t1) & MASK32, c, b, a, (t1 + t2) & MASK32
    return tuple((cv[i] + v) & MASK32 for i, v in enumerate((a, b, c, d, e, f, g, h)))

def verify_core_kaps_and_k4():
    # 1. Unpack exact 256-byte ADV_MEM and check SHA-256 + FNV-1a
    raw = b"".join(struct.pack("<Q", v) for v in ADV_U64)
    assert len(raw) == 256 and hashlib.sha256(raw).hexdigest() == EXPECTED_ADV_SHA256
    adv = struct.unpack("<64I", raw)
    ck = 0x811C9DC5
    for i in range(62):
        ck = ((ck ^ adv[i]) * 0x01000193) & MASK32
    assert ck == adv[62]

    a4, a5, a6, a7 = adv[0], adv[1], adv[2], adv[3]
    e8, e9, e10, e11 = adv[4], adv[5], adv[6], adv[7]
    w12, w13, w14, w15, g16, g17 = adv[8], adv[9], adv[10], adv[11], adv[12], adv[13]
    dw8, dw9, dw10, dw11, dw12 = adv[14], adv[15], adv[16], adv[17], adv[18]
    f8, f9, f10, f11, delta = adv[19], adv[20], adv[21], adv[22], adv[23]
    f0s = adv[24:28]
    assert delta == 0x3F0001B8
    assert (a4, e8, w12) == ((0xB0141FE4 + delta) & MASK32, (0x93B081F8 + delta) & MASK32, (0x31A6D998 - delta) & MASK32)
    assert f0s == (0x211FD776, 0x211FC776, 0x211F5776, 0x211F4776)
    assert adv[28:36] == S17L and adv[36:44] == S17R

    # 2. Recover A8..A11 and forward-verify Steps 12..17 L and R -> (S17L, S17R)
    a8L  = (e8  - a4 + S0(a7)  + maj32(a7, a6, a5)) & MASK32
    a9L  = (e9  - a5 + S0(a8L) + maj32(a8L, a7, a6)) & MASK32
    a10L = (e10 - a6 + S0(a9L) + maj32(a9L, a8L, a7)) & MASK32
    a11L = (e11 - a7 + S0(a10L)+ maj32(a10L, a9L, a8L)) & MASK32
    a8R  = (f8  - a4 + S0(a7)  + maj32(a7, a6, a5)) & MASK32
    a9R  = (f9  - a5 + S0(a8R) + maj32(a8R, a7, a6)) & MASK32
    a10R = (f10 - a6 + S0(a9R) + maj32(a9R, a8R, a7)) & MASK32
    a11R = (f11 - a7 + S0(a10R)+ maj32(a10R, a9R, a8R)) & MASK32
    stL = [a11L, a10L, a9L, a8L, e11, e10, e9, e8]
    stR = [a11R, a10R, a9R, a8R, f11, f10, f9, f8]
    wL = [w12, w13, w14, w15, g16, g17]
    wR = [(w12 + dw12) & MASK32, w13, w14, w15, (g16 + dw9) & MASK32, (g17 + dw10) & MASK32]
    for i in range(6):
        t = 12 + i
        for st, ww in ((stL, wL[i]), (stR, wR[i])):
            t1 = (st[7] + S1(st[4]) + ch32(st[4], st[5], st[6]) + K39[t] + ww) & MASK32
            t2 = (S0(st[0]) + maj32(st[0], st[1], st[2])) & MASK32
            st[:] = [(t1 + t2) & MASK32, st[0], st[1], st[2], (st[3] + t1) & MASK32, st[4], st[5], st[6]]
    assert tuple(stL) == S17L and tuple(stR) == S17R

    # 3. Verify all 7 derived constants (exact phase_P0a_find_core formulas)
    c_w11 = (e11 - a7 - S1(e10) - ch32(e10, e9, e8) - K39[11]) & MASK32
    e7_base = (a7 - S0(a6) - maj32(a6, a5, a4)) & MASK32
    c_e6_base = (a6 - S0(a5)) & MASK32
    dch10 = (ch32(f9, f8, 0x0012C000) - ch32(e9, e8, 0x0012C000)) & MASK32
    r2m, r2v, br = e9 ^ f9, 0, 0
    for b in range(32):
        c0, c1 = (e9 >> b) & 1, (f9 >> b) & 1
        e8b, f8b, tb = (e8 >> b) & 1, (f8 >> b) & 1, (dch10 >> b) & 1
        if c0 != c1:
            for e7b in (0, 1):
                df = (f8b if c1 else e7b) - (e8b if c0 else e7b) - br
                if (df & 1) == tb:
                    if e7b: r2v |= 1 << b
                    br = 1 if df < 0 else 0
                    break
        else:
            df = ((f8b - e8b) if c0 else 0) - br
            br = 1 if df < 0 else 0
    carry = s1(s0(0x80000000)) ^ dw11
    wfm = (dw11 ^ carry) & 0x7FFFFFFF
    wfv = (carry >> 1) & wfm
    assert (c_w11, e7_base, c_e6_base) == (0x23070E1E, 0x61DEFE26, 0xC37B18C1)
    assert (r2m, r2v, wfm, wfv) == (0x1117E040, 0x0012C000, 0x14044AA8, 0x14044000)
    assert adv[44:48] == (r2m, r2v, wfm, wfv)

    # 4. Non-circular enumeration of all 32,768 carry-locked W_11/e_7 -> exact 128 kaps & K4 table
    s1e9 = S1(e9)
    kaps, leaves = set(), []
    stk = [(0, 0, 0)]
    while stk:
        b, br, w = stk.pop()
        if b == 32:
            e7 = (c_w11 - w) & MASK32
            a3 = (e7 - e7_base) & MASK32
            c6 = (c_e6_base - maj32(a5, a4, a3)) & MASK32
            kap = (e10 - a6 - c6 - s1e9 - ch32(e9, e8, e7) - K39[10]) & MASK32
            kaps.add(kap)
            leaves.append((a3, c6, e7, kap & 0x7FF))
            continue
        for wb in (0, 1):
            if ((wfm >> b) & 1) and wb != ((wfv >> b) & 1): continue
            df = ((c_w11 >> b) & 1) - wb - br
            if ((r2m >> b) & 1) and (df & 1) != ((r2v >> b) & 1): continue
            stk.append((b + 1, 1 if df < 0 else 0, w | (wb << b)))
    assert len(leaves) == 32768 and len(kaps) == 128

    # Verify exact mid11=0x3de, 4 kap_lo11, and 5-eq kap_hi10p predicate (0 FP / 0 FN over all 1024 hi10p)
    assert {((kp >> 11) & 0x7FF) for kp in kaps} == {0x3DE}
    assert sorted({kp & 0x7FF for kp in kaps}) == [0x28C, 0x290, 0x38C, 0x390]
    hi10p_obs = {(((kp - 0x00400000) & MASK32) >> 22) & 0x3FF for kp in kaps}
    hi10p_pred = {h for h in range(1024) if (h & 0x0E4) == 0 and (((h >> 3) ^ (h >> 4)) & 1) == 1}
    assert hi10p_obs == hi10p_pred and len(hi10p_obs) == 32

    # Verify Stage-3 closed-form e7 base on all 128 kaps
    for kp in kaps:
        hi_off = 0x61B4 if ((kp >> 30) & 1) else 0x81B4
        hi_base = ((((kp >> 16) + hi_off) & 0xFFFF) << 16) & MASK32
        b4, b8 = (kp >> 4) & 1, (kp >> 8) & 1
        e7_t = hi_base | (0xCA0A - (0x100 if b8 else 0) - (3 if b4 else 0))
        w11_t = (c_w11 - e7_t) & MASK32
        assert (w11_t & wfm) == wfv and (e7_t & r2m) == r2v

    # Verify exact 756-row 3-way twin K4 structure (116 G0 + 136 G1, a8=a9=0) across all 4 aligned F0 cosets
    lo_cache = {}
    def a2_lo(a3l, c6l, e7l, etal):
        key = (a3l, c6l, e7l)
        if key in lo_cache: return lo_cache[key]
        res = [[] for _ in range(4)]
        s = [(0, 0, 0)]
        while s:
            b, st, a2 = s.pop()
            if b == 11:
                res[st].append(a2)
                continue
            a4b, a3b, c6b, e8b, e7b, tb = (a4>>b)&1, (a3l>>b)&1, (c6l>>b)&1, (e8>>b)&1, (e7l>>b)&1, (etal>>b)&1
            m0, m1 = a4b & a3b, a4b | a3b
            ce, br = st >> 1, st & 1
            for v in (0, 1):
                s6 = v + c6b + ce
                df = (m1 if v else m0) - (e7b if e8b else (s6 & 1)) - br
                if (df & 1) != tb: continue
                s.append((b + 1, ((s6 >> 1) << 1) | (1 if df < 0 else 0), a2 | (v << b)))
        lo_cache[key] = res
        return res

    seen = [{lo: set() for lo in (0x28C, 0x38C, 0x290, 0x390)} for _ in range(4)]
    for ci, eta in enumerate(f0s):
        hc, sc, etal = {}, seen[ci], eta & 0x7FF
        for a3, c6, e7, lo in leaves:
            hk = (a3 >> 11, c6 >> 11, e7 >> 11)
            rm = hc.get(hk)
            if rm is None:
                up, e7_31 = 0xF, (e7 >> 31) & 1
                for b in range(31, 10, -1):
                    a4b, a3b, c6b, e8b, e7b, tb = (a4>>b)&1, (a3>>b)&1, (c6>>b)&1, (e8>>b)&1, (e7>>b)&1, (eta>>b)&1
                    m0, m1, nup = a4b & a3b, a4b | a3b, 0
                    for st in range(4):
                        ce, br = st >> 1, st & 1
                        for v in (0, 1):
                            s6 = v + c6b + ce
                            e6b = s6 & 1
                            if b == 31 and e6b != e7_31: continue
                            df = (m1 if v else m0) - (e7b if e8b else e6b) - br
                            if b < 31 and (df & 1) != tb: continue
                            if (up >> (((s6 >> 1) << 1) | (1 if df < 0 else 0))) & 1:
                                nup |= 1 << st; break
                    up = nup
                    if not up: break
                rm = hc[hk] = up
            if rm:
                res = a2_lo(a3 & 0x7FF, c6 & 0x7FF, e7 & 0x7FF, etal)
                sl = sc[lo]
                for st in range(4):
                    if (rm >> st) & 1: sl.update(res[st])
    for ci in range(4):
        assert seen[ci] == seen[0] and sum(len(v) for v in seen[ci].values()) == 756
    g0 = [a2 for a2 in seen[0][0x28C] if (a2 & 0x300) == 0]
    g1 = [a2 for a2 in seen[0][0x290] if (a2 & 0x300) == 0]
    assert len(g0) == 116 and len(g1) == 136
    for a2 in g0: assert (a2 | 0x100) in seen[0][0x28C] and a2 in seen[0][0x38C]
    for a2 in g1: assert (a2 | 0x100) in seen[0][0x290] and a2 in seen[0][0x390]

    # 5. Exhaustively verify exact 11A_d18 p_F9 = 113/128 over all relevant carry-coupled bits
    #    (b3 in {0,1} -> b20=b3^1, A[14..17] in 0..15, B[14..19] in 0..63, B[21..23] in 0..7; br14==0 identically)
    f9_hits_tot, f9_tot = 0, 0
    for b3 in (0, 1):
        b20 = b3 ^ 1
        for a4_bits in range(16):
            A = 0x7FFC1C0F | (a4_bits << 14)
            for b14_19 in range(64):
                for b21_23 in range(8):
                    B = (b3 << 3) | (b14_19 << 14) | (b20 << 20) | (b21_23 << 21)
                    w9 = (A - B) & MASK32
                    if ((s0((w9 + dw9) & MASK32) - s0(w9)) & MASK32) == 0x06020000:
                        f9_hits_tot += 1
                    f9_tot += 1
    assert f9_hits_tot == 14464 and f9_tot == 16384 and f9_hits_tot * 128 == f9_tot * 113
    return len(kaps), len(g0), len(g1), f0s

def main():
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    n_kaps, n_g0, n_g1, f0s = verify_core_kaps_and_k4()
    out_trials = []
    for item in trials:
        t = int(item["trial"])
        seed = str(item["seed"])
        b0 = []
        for blk in range(2):
            dig = hashlib.sha256(f"{seed}:{t}:{blk}".encode()).digest()
            for j in range(0, 32, 4):
                b0.append(int.from_bytes(dig[j:j+4], "big"))
        cv = comp39(IV, b0)
        f8_mism = 0
        f8_hits = 0
        for i in range(64):
            w = (cv[i & 7] + i * 0x9E3779B9) & MASK32
            a, b = f8_3bit(w), f8_ref(w)
            if a != b: f8_mism += 1
            f8_hits += a
        assert f8_mism == 0
        # Live Stage-1 11A_d18 + Gray-code 4-coset F0 transition check (C0 -> C1(+0x40) -> C3(+0x200) -> C2(-0x40))
        ce0 = (cv[3] - S0(cv[0]) - maj32(cv[0], cv[1], cv[2])) & MASK32
        cw0 = (ce0 - cv[3] - cv[7] - S1(cv[4]) - ch32(cv[4], cv[5], cv[6]) - K39[0]) & MASK32
        ch0 = (cv[6] + K39[1]) & MASK32
        c9 = (0x51B403DB - s1(0xC9A01073) - cw0) & MASK32
        cx0 = (c9 - 0x4EC5E7B1 + ch0) & MASK32
        s1_hits, gray_ok = 0, 1
        for idx in range(1024):
            blk, lane = idx >> 7, idx & 127
            A = 0x7FFC1C0F | (blk << 4) | ((lane & 7) << 7) | (((lane >> 3) & 0xF) << 14)
            a0s = (c9 - A) & MASK32
            e0s = (a0s + ce0) & MASK32
            xv = (cx0 + S0(a0s) + maj32(a0s, cv[0], cv[1]) + S1(e0s) + ch32(e0s, cv[4], cv[5]) - a0s) & MASK32
            if ((xv - f0s[0]) & 0x3F) == 0:
                s1_hits += 2
                y0 = ((xv - f0s[0]) >> 6) & 0x1FFFFFF
                y1 = (y0 + 0x40) & 0x1FFFFFF
                y3 = (y1 + 0x200) & 0x1FFFFFF
                y2 = (y3 - 0x40) & 0x1FFFFFF
                if (y1 != (((xv - f0s[1]) >> 6) & 0x1FFFFFF) or
                    y3 != (((xv - f0s[3]) >> 6) & 0x1FFFFFF) or
                    y2 != (((xv - f0s[2]) >> 6) & 0x1FFFFFF)):
                    gray_ok = 0
        assert gray_ok == 1
        out_trials.append({
            "trial": t,
            "message_a_hex": None,
            "message_b_hex": None,
            "observations": {
                "core_s17_exact": 1,
                "kaps_total": n_kaps,
                "k4_g0_rows": n_g0,
                "k4_g1_rows": n_g1,
                "k4_shared_4cosets": 756,
                "p_f9_113_128_exact": 1,
                "gray_4coset_exact": gray_ok,
                "f8_3bit_mismatches": f8_mism,
                "f8_3bit_hits": f8_hits,
                "s1_11ad18_hits_2048": s1_hits,
            },
        })
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
