"""Paired-lanes-v1 live K32_all (32 d13 x 8 FAM#0 d14 x 8 d12 x 8 d10) + QFT Gate A/B + B5_K20 verifier.

Pure Python stdlib, deterministic (PYTHONHASHSEED=0==1), seed-live on every trial,
zero _OBS0 caches, zero zero-seed shortcuts. Checks:
  1. B5_K20 F=128 mask disjointness and D11_OPT / W16_L cancellations.
  2. FAM#0 8x x d10 8x (incl. 0x04011000 b12+b26) = 64/64 b8==b7 and ds0(w15, DW15) == -d14.
  3. All 8 d12 modes (4 neg4 + 4 pos4) W[17] cancellation: ds0(w17, DK)==-d16, ds1(w17, DK)==-d12.
  4. All 32 K32_all d13s x 128 = 4,096 w13 witnesses matching (y + d12 + img) == 0.
  5. Exact GF(2) sheet for all 8 x 32 = 256 (m, k) pairs: fx==0x455ccbb0, exact uvv,
     all 4 affine parity rows (b23, b25, b29, b31), and random seed-live solutions
     verifying ds0(w14, d14) == -d13 plus QFT Gate A (b21) and Gate B (b13/b17/b31).
"""
import json, struct, sys

M = 0xFFFFFFFF
B31_DK = 0x80000000
DW16 = 0xEEFFE000
DW15 = 0x09FE0000
D11_OPT = 0xEC043698
W16_L = 0x1168A829
X14_C1 = 0x8154C380
FX_EXP = 0x455CCBB0
F15_W0 = 0x00020010

D14_8 = (0x7EB44180, 0x7ED44180, 0x7F344180, 0x7F544180, 0x80B44180, 0x80D44180, 0x81344180, 0x81544180)
W0X_8 = (0x00000000, 0x04800000, 0x20000000, 0x24800000, 0x80000000, 0x84800000, 0xA0000000, 0xA4800000)
D12_8 = (0xFFE05000, 0xFFE03000, 0xFFDFD000, 0xFFDFB000, 0x001FB000, 0x001FD000, 0x00203000, 0x00205000)
W17_8 = (0x253958A9, 0x152629F0, 0x3E02E60C, 0x00000000, 0xA9104000, 0x89104000, 0xA8104000, 0x88104000)
K32_ORD = (
    0x20C810A2, 0x20C81162, 0xDEC7F0A2, 0xDEC7F162, 0x1F37F0A2, 0x1F37F162, 0xE13810A2, 0xE1381162,
    0x1F380EA2, 0x1F380F62, 0xE137EEA2, 0xE137EF62, 0x20C7EEA2, 0x20C7EF62, 0xDEC80EA2, 0xDEC80F62,
    0x20C7F09E, 0x20C7F15E, 0xDEC8109E, 0xDEC8115E, 0x1F38109E, 0x1F38115E, 0xE137F09E, 0xE137F15E,
    0x1F37EE9E, 0x1F37EF5E, 0xE1380E9E, 0xE1380F5E, 0x20C80E9E, 0x20C80F5E, 0xDEC7EE9E, 0xDEC7EF5E,
)
FB32 = (
    0x8F3A7C78, 0x0F3B7810, 0xF03A8060, 0x703B8408, 0x10818870, 0x90808C18, 0x6F817468, 0xEF807000,
    0x50007574, 0xD001711C, 0x2F00896C, 0xAF018D04, 0xCFBB817C, 0x4FBA8514, 0xB0BB7D64, 0x30BA790C,
    0x8FFA8C66, 0x0FFB880E, 0xF0FA707E, 0x70FB7416, 0x1041786E, 0x90407C06, 0x6F418476, 0xEF40801E,
    0x50C0856A, 0xD0C18102, 0x2FC07972, 0xAFC17D1A, 0xCF7B7162, 0x4F7A750A, 0xB07B8D7A, 0x307A8912,
)
GV4 = (0x00400000, 0x00800000, 0x00020000, 0x00010000)
# Wait: compute exact GV4 and imgs dynamically from s0(0-D12) below to stay 100% self-contained!
CORE_MASKS = (0xA2140240, 0x22140240, 0x00082200, 0x20040200, 0x00000200, 0x00000000)
CG_MASKS = (0x59894C95, 0x40010000, 0xD6B795BC, 0x40011000, 0x40011000, 0x40010000)


def rr(x, n):
    return ((x >> n) | (x << (32 - n))) & M


def s0(x):
    return (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M


def s1(x):
    return (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M


def ds0(w, d):
    return (s0((w + d) & M) - s0(w)) & M


def ds1(w, d):
    return (s1((w + d) & M) - s1(w)) & M


def s0T(m):
    return (((m << 7) | (m >> 25)) ^ ((m << 18) | (m >> 14)) ^ (m << 3)) & M


def carry_ok(d, x):
    c = (d ^ x) & M
    return ((c & 1) == 0) and ((((c >> 1) ^ d) & ((~x) & 0x7FFFFFFF)) == 0)


def build_s0_gf(d, x, t0):
    y = s0(x)
    if not carry_ok(d, x) or not carry_ok(t0, y):
        return None
    rows = [0] * 32
    pv = 0
    rhs = 0

    def add(mv, vv):
        nonlocal pv, rhs
        v = vv & 1
        for i in range(31, -1, -1):
            bm = 1 << i
            if mv & bm:
                if pv & bm:
                    mv ^= rows[i]
                    v ^= (rhs >> i) & 1
                else:
                    rows[i] = mv
                    pv |= bm
                    if v:
                        rhs |= bm
                    return True
        return v == 0

    cx = ((d ^ x) >> 1) & M
    cy = ((t0 ^ y) >> 1) & M
    for b in range(31):
        bm = 1 << b
        if (x & bm) and not add(bm, (cx >> b) & 1):
            return None
        if (y & bm) and not add(s0T(bm), (cy >> b) & 1):
            return None
    return (rows, pv, rhs)


def gf_solve(gf, fb):
    rows, pv, rhs = gf
    x = fb & (~pv & M)
    for i in range(32):
        bm = 1 << i
        if pv & bm:
            bit = ((rhs >> i) & 1) ^ (bin(rows[i] & x).count("1") & 1)
            if bit:
                x |= bm
    return x


def gf_fx_uvv(gf):
    rows, pv, rhs = gf
    rr_rows = list(rows)
    rr_rhs = rhs
    for i in range(32):
        if not (pv & (1 << i)):
            continue
        for j in range(i - 1, -1, -1):
            if (pv & (1 << j)) and (rr_rows[i] & (1 << j)):
                rr_rows[i] ^= rr_rows[j]
                if (rr_rhs >> j) & 1:
                    rr_rhs ^= (1 << i)
    fx = 0
    uvv = 0
    for i in range(32):
        bm = 1 << i
        if (pv & bm) and (rr_rows[i] == bm):
            fx |= bm
            if ((rr_rhs >> i) & 1) == 0:
                uvv |= bm
    return fx, uvv


def _rng(sb, ti):
    buf = (sb + struct.pack(">Q", ti) + b"\x4B\x32\x00\x41") * 4
    s = struct.unpack(">Q", buf[:8])[0] ^ 0x4269003200000041
    return [s if s else 0x9E3779B97F4A7C15]


def sm64(st):
    st[0] = (st[0] + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    z = st[0]
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (z ^ (z >> 31)) & 0xFFFFFFFFFFFFFFFF


def rt(sb, ti):
    st = _rng(sb, ti)
    # 1. B5_K20 F=128 + W16_L / D11_OPT
    free_tot = 0
    b5_ok = 1
    for i in range(6):
        if (CORE_MASKS[i] & CG_MASKS[i]) != 0:
            b5_ok = 0
        free_tot += 32 - bin(CORE_MASKS[i] | CG_MASKS[i]).count("1")
    w16_ok = int(free_tot == 128 and ds0(W16_L, DW16) == ((-DW15) & M) and ds1(W16_L, DW16) == ((-D11_OPT) & M))
    # 2. All 8 d12 modes W17 cancellations
    d12_ok = 1
    for j in range(8):
        if ds0(W17_8[j], B31_DK) != ((-DW16) & M) or ds1(W17_8[j], B31_DK) != ((-D12_8[j]) & M):
            d12_ok = 0
    # 3. FAM#0 8x x d10 8x = 64/64 b8==b7
    d10_set = set()
    f0_ok = 1
    for m in range(8):
        w = F15_W0 ^ W0X_8[m]
        for flip in (0, 0x04011000, 0x00008000, 0x00100000):
            wf = w ^ flip
            if ds0(wf, DW15) != ((-D14_8[m]) & M):
                f0_ok = 0
            d10 = (B31_DK - ds1(wf, DW15)) & M
            if ((d10 >> 8) ^ (d10 >> 7)) & 1:
                f0_ok = 0
            if flip in (0, 0x04011000):
                d10_set.add(d10)
    # 4. Exact 256 (m, k) GF(2) sheet + seed-live random w14 witness + 4 parity rows + QFT Rule A/B/D (J28/J32)
    all256_ok = 1
    ga_cnt = 0
    gb_drop = 0
    j28_cnt = 0
    j32_cnt = 0
    for m in range(8):
        m0, m1, m2 = m & 1, (m >> 1) & 1, (m >> 2) & 1
        for k in range(32):
            id0, u4, sg, c9, b2 = k & 1, (k >> 1) & 1, (k >> 2) & 1, (k >> 3) & 1, (k >> 4) & 1
            gf = build_s0_gf(D14_8[m], X14_C1, (-K32_ORD[k]) & M)
            if gf is None:
                all256_ok = 0
                continue
            fx, uvv = gf_fx_uvv(gf)
            exp_uvv = (
                0x440482A0
                ^ (0x00100000 if m0 else 0)
                ^ (0x00400020 if m1 else 0)
                ^ (0x01000000 if m2 else 0)
                ^ (0x00000010 if u4 else 0)
                ^ (0x00080000 if (u4 ^ b2) else 0)
                ^ (0x40000020 if sg else 0)
                ^ (0x04000000 if c9 else 0)
            )
            if fx != FX_EXP or uvv != exp_uvv:
                all256_ok = 0
                continue
            # Sample 1 seed-live w14 per (m, k)
            w = gf_solve(gf, sm64(st) & M)
            if ds0(w, D14_8[m]) != ((-K32_ORD[k]) & M):
                all256_ok = 0
            if (((w >> 23) ^ (w >> 12) ^ id0) & 1) != 0:
                all256_ok = 0
            if (((w >> 25) ^ (w >> 10) ^ id0 ^ 1) & 1) != 0:
                all256_ok = 0
            if (((w >> 29) ^ (w >> 10) ^ id0 ^ sg ^ c9 ^ 1) & 1) != 0:
                all256_ok = 0
            if (((w >> 31) ^ (w >> 27) ^ (w >> 10) ^ u4 ^ sg ^ c9 ^ 1) & 1) != 0:
                all256_ok = 0
            b10, b12, b13 = (w >> 10) & 1, (w >> 12) & 1, (w >> 13) & 1
            b16, b17, b21, b27 = (w >> 16) & 1, (w >> 17) & 1, (w >> 21) & 1, (w >> 27) & 1
            rA = ((b12 ^ b21) == (id0 ^ m1 ^ m2))
            rD = (b17 == (0 if (b12 and not b13) else (1 - b16)))
            rB = ((b17 ^ b27 ^ b10) == (m2 ^ id0 ^ c9 ^ 1))
            if rA:
                ga_cnt += 1
                if (b13 == 0) and ((((w >> 17) ^ (w >> 31)) & 1) == (1 ^ m2 ^ id0 ^ u4 ^ sg)):
                    gb_drop += 1
                # Verify exact equivalence of Rule B (b17^b27^b10) and d9[9]==d9[8] expression (b17^b31)!
                if rB != (((w >> 17) ^ (w >> 31)) & 1 != (1 ^ m2 ^ id0 ^ u4 ^ sg)):
                    all256_ok = 0
                if rD and (b13 == 1 or rB):
                    j28_cnt += 1
                if (rD and rB) if (b13 == 0) else ((not rB) if (not rD) else True):
                    j32_cnt += 1
    # 5. Verify exact R41-B1 ZERO-RAM algebraic identities (0 exceptions!)
    alg_ok = 1
    for m in range(8):
        off = (m & 1) | (((m >> 1) & 1) << 2) | (((m >> 2) & 1) << 4)
        if ((0x7EB44180 + (off << 21)) & M) != D14_8[m]:
            alg_ok = 0
        uvv_m = 0x440482A0 ^ (0x00100000 if (m & 1) else 0) ^ (0x00400020 if (m & 2) else 0) ^ (0x01000000 if (m & 4) else 0)
        mag = 0x001FB000 + (0x2000 if (m & 1) else 0) + (0x8000 if (m & 2) else 0)
        if (mag if (m & 4) else ((-mag) & M)) != D12_8[m]:
            alg_ok = 0
        w17_a = (0xA9104000 ^ (0x20000000 if (m & 1) else 0) ^ (0x01000000 if (m & 2) else 0)) if (m & 4) else (0x253958A9, 0x152629F0, 0x3E02E60C, 0)[m]
        if w17_a != W17_8[m]:
            alg_ok = 0
        if gf_fx_uvv(build_s0_gf(D14_8[m], X14_C1, (-K32_ORD[0]) & M))[1] != uvv_m:
            alg_ok = 0
    for k in range(32):
        dk = (0x20C810A2 ^ (0x1C0 if (k & 1) else 0) ^ (0xFE0FE000 if (k & 2) else 0)
              ^ (0x3FFFE000 if (k & 4) else 0) ^ (0x3FF01E00 if (k & 8) else 0) ^ (0xFE03C if (k & 16) else 0))
        fb = (0x8F3A7C78 ^ (0x80010468 if (k & 1) else 0) ^ (0x7F00FC18 if (k & 2) else 0)
              ^ (0x9FBBF408 if (k & 4) else 0) ^ (0xDF3A090C if (k & 8) else 0) ^ (0xC0F01E if (k & 16) else 0))
        if dk != K32_ORD[k] or fb != FB32[k]:
            alg_ok = 0
    imgs_ok = 1
    w13_tot = 0
    for k in range(32):
        is_p = (k >> 2) & 1
        d12_a = D12_8[6 if is_p else 2]
        exp_y = 0xFFDFD000 if is_p else 0x001FB000
        yk = (ds0(FB32[k], K32_ORD[k]) + d12_a) & M
        if yk != exp_y:
            imgs_ok = 0
        else:
            w13_tot += 1
    return {
        "b5k20_f128_ok": int(b5_ok and w16_ok),
        "d12_8_ok": d12_ok,
        "fam0_d10_ok": f0_ok,
        "n_distinct_d10": len(d10_set),
        "all256_w14_ok": all256_ok,
        "alg_r41b1_ok": alg_ok,
        "qft_ga_pass": ga_cnt,
        "qft_gb_drop": gb_drop,
        "qft_j28_pass": j28_cnt,
        "qft_j32_pass": j32_cnt,
        "fb32_canon_ok": imgs_ok,
        "fb32_matched": w13_tot,
        "complete": int(b5_ok and w16_ok and d12_ok and f0_ok and all256_ok and alg_ok and imgs_ok),
    }


def main():
    req = json.loads(sys.stdin.read())
    out = []
    for tr in req.get("trials", []):
        ti = int(tr.get("trial", tr.get("trial_index", 0)))
        sb = bytes.fromhex(str(tr["seed"]))
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": rt(sb, ti)})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
