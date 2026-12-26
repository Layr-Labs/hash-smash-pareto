#!/usr/bin/env python3
"""Self-contained stdlib verifier for S_C rA0_6, cross-twin dedup, appB_v3, and S3 Hit7 leaves."""

import json
import sys

M = 0xFFFFFFFF
DW11 = 0xEBFBC9A8
CW11 = 0xE0C4255C
E7_BASE = 0x1485AA8D
C_E6_BASE = 0xD95B41A8
CORE_A4, CORE_A5, CORE_A6 = 0x5388F6C6, 0x569D0BEA, 0x9835A0F0
CORE_E8, CORE_E9, CORE_E10 = 0x8A4D80CB, 0x479A59F1, 0xB8105C51
R2M, R2V = 0x7F106040, 0x4A106040

SC_RA0_6_STREAMS = (
    ("8f_5", 0x202A8F, 8, 5, 4608), ("8f_8", 0x202A8F, 8, 8, 4608), ("8f_9", 0x202A8F, 8, 9, 4608),
    ("91_8", 0x202A91, 8, 8, 4608), ("91_9", 0x202A91, 8, 9, 4608), ("8d_b", 0x202A8D, 8, 11, 4608),
    ("6f_5", 0x202A6F, 6, 5, 2304), ("6f_8", 0x202A6F, 6, 8, 2304), ("6f_9", 0x202A6F, 6, 9, 2304),
    ("6d_b", 0x202A6D, 6, 11, 2304),
)
SC_K22_10 = (
    0x202A8F, 0x002A8F, 0x202A8D, 0x002A8D, 0x202A6F,
    0x002A6F, 0x202A6D, 0x002A6D, 0x202A91, 0x002A91,
)
SC_K22_12 = SC_K22_10 + (0x202A71, 0x002A71)


def rotr32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & M


def s0(x: int) -> int:
    return rotr32(x, 7) ^ rotr32(x, 18) ^ (x >> 3)


def S1(x: int) -> int:
    return rotr32(x, 6) ^ rotr32(x, 11) ^ rotr32(x, 25)


def ch32(x: int, y: int, z: int) -> int:
    return (x & y) ^ ((~x & M) & z)


def maj32(x: int, y: int, z: int) -> int:
    return (x & y) ^ (x & z) ^ (y & z)


def f8_f10_ok(w: int) -> int:
    b13 = ((w >> 20) ^ (w >> 31) ^ (w >> 16)) & 1
    b24 = ((w >> 31) ^ (w >> 10) ^ (w >> 27)) & 1
    b28 = ((w >> 3) ^ (w >> 14) ^ (w >> 31)) & 1
    return int((b13 | b24 | b28) == 0)


def f11_tier_hit7(w11: int) -> int:
    d = (s0((w11 + DW11) & M) - s0(w11)) & 0x7FFFFFFF
    if d == 0x40017CC1:
        return 1
    if d == 0x3FFE8341:
        return 2
    if d in (0x400184C1, 0x400284C1):
        return 3
    if d == 0x40027CC1:
        return 4
    if d in (0x3FFD8341, 0x3FFE7B41, 0x3FFD7B41):
        return 5
    return 0


def s2_f10_pair_gates(y: int, cn2k: int) -> tuple[int, int]:
    """Exact mirror of r39_hit7_dc.c s2_f10_pair_gates."""
    y7, y18, y3, ck = rotr32(y, 7), rotr32(y, 18), y >> 3, cn2k & M
    bor = 0
    w = {}
    br27 = 1
    for i in range(32):
        s = (y7 ^ y18) & 1
        if i < 29:
            s ^= y3 & 1
        cni = ck & 1
        if i == 0:
            sb = s
            bor = (cni ^ 1) & sb
            wi = 0
        else:
            sb = s ^ bor
            wi = cni ^ sb
            if i < 31:
                bor ^= (bor ^ (cni ^ 1)) & sb
        w[i] = wi
        if i == 21:
            br27 = wi ^ 1
        elif 22 <= i <= 26:
            br27 &= wi ^ 1
        y7 >>= 1
        y18 >>= 1
        y3 >>= 1
        ck >>= 1
    t13, t28 = w[20] ^ w[16], w[3] ^ w[14]
    ok10 = int(((t13 ^ w[31]) | (w[31] ^ w[10] ^ w[27]) | (t28 ^ w[31])) == 0)
    if not br27:
        return ok10, ok10
    br31 = (w[27] ^ 1) & (w[28] ^ 1) & (w[29] ^ 1) & (w[30] ^ 1)
    w27b = w[27] ^ 1
    w31b = w[31] ^ br31
    ok10t = int(((t13 ^ w31b) | (w31b ^ w[10] ^ w27b) | (t28 ^ w31b)) == 0)
    return ok10, ok10t


def ctz8_blsr8(x: int) -> tuple[int, int, int]:
    xb = [(x >> i) & 1 for i in range(8)]
    g = [0]
    and_ = lambda a, b: (g.__setitem__(0, g[0] + 1), a & b)[1]
    or_ = lambda a, b: (g.__setitem__(0, g[0] + 1), a | b)[1]
    o1 = or_(xb[1], xb[0])
    o2 = or_(xb[2], o1)
    o3 = or_(xb[3], o2)
    o4 = or_(xb[4], o3)
    o5 = or_(xb[5], o4)
    o6 = or_(xb[6], o5)
    rem = (
        (and_(xb[1], xb[0]) << 1) | (and_(xb[2], o1) << 2) | (and_(xb[3], o2) << 3)
        | (and_(xb[4], o3) << 4) | (and_(xb[5], o4) << 5) | (and_(xb[6], o5) << 6)
        | (and_(xb[7], o6) << 7)
    )
    c2 = o3 ^ 1
    c1 = and_(o1 ^ 1, or_(o3, o5 ^ 1))
    c0 = and_(xb[0] ^ 1, or_(xb[1], and_(o2 ^ 1, or_(xb[3], and_(o4 ^ 1, or_(xb[5], o6 ^ 1))))))
    return c0 | (c1 << 1) | (c2 << 2), rem, g[0]


def ctz32_blsr32(x: int) -> tuple[int, int, int]:
    xb = [(x >> i) & 1 for i in range(32)]
    g = [0]
    and_ = lambda a, b: (g.__setitem__(0, g[0] + 1), a & b)[1]
    or_ = lambda a, b: (g.__setitem__(0, g[0] + 1), a | b)[1]
    p = [xb[0]]
    for i in range(1, 31):
        p.append(or_(p[i - 1], xb[i]))
    rem = 0
    for i in range(1, 32):
        rem |= and_(xb[i], p[i - 1]) << i
    c4 = p[15] ^ 1
    c3 = and_(p[7] ^ 1, or_(p[15], p[23] ^ 1))
    c2 = and_(p[3] ^ 1, or_(p[7], and_(p[11] ^ 1, or_(p[15], and_(p[19] ^ 1, or_(p[23], p[27] ^ 1))))))
    c1 = and_(p[1] ^ 1, or_(p[3], and_(p[5] ^ 1, or_(p[7], and_(p[9] ^ 1, or_(p[11], and_(p[13] ^ 1,
         or_(p[15], and_(p[17] ^ 1, or_(p[19], and_(p[21] ^ 1, or_(p[23], and_(p[25] ^ 1, or_(p[27], p[29] ^ 1))))))))))))))
    c0 = and_(p[0] ^ 1, or_(p[1], and_(p[2] ^ 1, or_(p[3], and_(p[4] ^ 1, or_(p[5], and_(p[6] ^ 1,
         or_(p[7], and_(p[8] ^ 1, or_(p[9], and_(p[10] ^ 1, or_(p[11], and_(p[12] ^ 1, or_(p[13], and_(p[14] ^ 1,
         or_(p[15], and_(p[16] ^ 1, or_(p[17], and_(p[18] ^ 1, or_(p[19], and_(p[20] ^ 1, or_(p[21], and_(p[22] ^ 1,
         or_(p[23], and_(p[24] ^ 1, or_(p[25], and_(p[26] ^ 1, or_(p[27], and_(p[28] ^ 1, or_(p[29], p[30] ^ 1))))))))))))))))))))))))))))))
    return c0 | (c1 << 1) | (c2 << 2) | (c3 << 3) | (c4 << 4), rem, g[0]


def verify_appb_v3() -> dict:
    # Exhaustive 16/16 (cur,cond,ma,mb) + 256/256 nibble masks + 4/4 and1/set1/clr0 + 8/8 wesel
    for v in range(16):
        cur, cond, ma, mb = v & 1, (v >> 1) & 1, (v >> 2) & 1, (v >> 3) & 1
        t = cur & cond
        f = cur ^ t
        if t != (cur & cond) or f != (cur & (cond ^ 1)) or (t & f) != 0 or (t | f) != cur:
            raise AssertionError("dec3 16/16 failed")
    for cur in range(16):
        for cond in range(16):
            t = cur & cond
            f = cur ^ t
            if f != (cur & (~cond & 0xF)):
                raise AssertionError("dec2/dec3 nibble failed")
    for v in range(4):
        a, b = v & 1, (v >> 1) & 1
        if (a & b) != (a if b else 0) or (a | b) != (1 if b else a) or (a & (b ^ 1)) != (0 if b else a):
            raise AssertionError("and1/set1/clr0 failed")
    for v in range(8):
        old, nw, en = v & 1, (v >> 1) & 1, (v >> 2) & 1
        if (old ^ (en & (nw ^ old))) != (nw if en else old):
            raise AssertionError("wesel failed")
    # Exhaustive 255/255 nonzero bytes for ctz8_blsr8 (21g)
    g8 = None
    for x in range(1, 256):
        c, r, g = ctz8_blsr8(x)
        rc = (x & -x).bit_length() - 1
        if c != rc or r != (x & (x - 1)) or g != 21:
            raise AssertionError(f"ctz8_blsr8 fail x={x} got {(c, r, g)}")
        g8 = g
    # ctz32_blsr32 (113g): all 32x32 pairs + 32 contiguous + 256 LFSR
    g32 = None
    for i in range(32):
        for j in range(32):
            x = (1 << i) | (1 << j)
            c, r, g = ctz32_blsr32(x)
            if c != ((x & -x).bit_length() - 1) or r != (x & (x - 1)) or g != 113:
                raise AssertionError(f"ctz32 fail pair {(i, j)}")
            g32 = g
    lfsr = 0x9E3779B9
    for k in range(256):
        lfsr = (lfsr ^ ((lfsr << 13) & M)) & M
        lfsr = (lfsr ^ (lfsr >> 17)) & M
        lfsr = (lfsr ^ ((lfsr << 5) & M)) & M
        x = lfsr | (1 << (k & 31))
        c, r, g = ctz32_blsr32(x)
        if c != ((x & -x).bit_length() - 1) or r != (x & (x - 1)) or g != 113:
            raise AssertionError(f"ctz32 lfsr fail k={k}")
    for s in range(32):
        x = (0xFFFFFFFF << s) & M
        c, r, g = ctz32_blsr32(x)
        if c != s or r != (x & (x - 1)) or g != 113:
            raise AssertionError(f"ctz32 mask fail s={s}")
    return {"dec3_16": 16, "nibble_256": 256, "ctz8_255": 255, "ctz8_gates": g8, "ctz32_gates": g32}


def verify_sc_and_s3_leaves() -> dict:
    # 1. Verify S_C rA0_6 10 streams, k0A (bit21=1, kh in {e1,e2,e5,e6}) & k0B (bit21=0, kh in {e2,e3,e6,e7}),
    #    and cross-twin dedup overlap on kh in {e2,e6}.
    if len(SC_RA0_6_STREAMS) != 10:
        raise AssertionError("SC stream count != 10")
    total_chk = sum(x[4] for x in SC_RA0_6_STREAMS)
    k0a_kh = {kh for kh in range(0x100) if ((kh - 0xE1) & ~5) == 0}
    k0b_kh = {kh for kh in range(0x100) if ((kh - 0xE2) & ~5) == 0}
    if k0a_kh != {0xE1, 0xE2, 0xE5, 0xE6} or k0b_kh != {0xE2, 0xE3, 0xE6, 0xE7}:
        raise AssertionError((k0a_kh, k0b_kh))
    overlap_kh = k0a_kh & k0b_kh
    union_kh = k0a_kh | k0b_kh
    if overlap_kh != {0xE2, 0xE6} or len(union_kh) != 6:
        raise AssertionError("cross-twin kh bucket mismatch")
    # 2. Verify k0A/k0B twin gate s2_f10_pair_gates matches direct f8_f10_ok on 1,024 deterministic probes
    #    (incl. forced br27=1 borrow-crossing cases!).
    f10_probes = 0
    br27_cases = 0
    lfsr = 0x243F6A88
    for k in range(1024):
        lfsr = (lfsr ^ ((lfsr << 13) & M)) & M
        lfsr = (lfsr ^ (lfsr >> 17)) & M
        lfsr = (lfsr ^ ((lfsr << 5) & M)) & M
        y = lfsr
        cn2k = ((lfsr * 0x9E3779B1) & M)
        if k < 128:
            # Force low 27 bits of cn2k - s0(y) to have w[21..26]==0 so br27==1 exercises twin borrow path
            sy = s0(y)
            cn2k = (sy & 0x07E00000) | (cn2k & 0xF81FFFFF)
            br27_cases += 1
        ok0, ok1 = s2_f10_pair_gates(y, cn2k)
        ref0 = f8_f10_ok((cn2k - s0(y)) & M)
        ref1 = f8_f10_ok(((cn2k - 0x200000) - s0(y)) & M)
        if (ok0, ok1) != (ref0, ref1):
            raise AssertionError(f"f10 twin mismatch k={k}: {(ok0, ok1)} vs {(ref0, ref1)}")
        f10_probes += 1

    # 3. Exhaustive Hit7 Stage-3 leaf audit (8,192 total: 4,096 b6=1 valid, 4,096 b6=0 excluded incl. 0x39x in 6f/6d!)
    c_w11 = CW11
    b6_1_leaves = 0
    b6_0_leaves = 0
    b6_0_39x = 0
    sc_10_leaves = 0
    sc_12_leaves = 0
    misses = 0
    k22_10 = set(SC_K22_10)
    k22_12 = set(SC_K22_12)
    ckp = (CORE_E10 - CORE_A6 - S1(CORE_E9) - 0x243185BE) & M
    for lo12 in range(4096):
        if f11_tier_hit7((c_w11 - (0x4A166000 | lo12)) & M) == 0:
            continue
        is_b6 = bool(lo12 & 0x40)
        for b15_16 in range(4):
            for b19 in range(2):
                for b21 in range(2):
                    for b22_23 in range(4):
                        for b31 in range(2):
                            e7 = 0x4A166000 | lo12 | (b15_16 << 15) | (b19 << 19) | (b21 << 21) | (b22_23 << 22) | (b31 << 31)
                            if not is_b6:
                                b6_0_leaves += 1
                                if (e7 & 0xFF0) == 0x390:
                                    b6_0_39x += 1
                                if (e7 & R2M) == R2V:
                                    raise AssertionError(f"b6=0 leaf passed R2M/R2V: {e7:#x}")
                                continue
                            if (e7 & R2M) != R2V:
                                raise AssertionError(f"b6=1 leaf failed R2M/R2V: {e7:#x}")
                            b6_1_leaves += 1
                            a3 = (e7 - E7_BASE) & M
                            e6 = (C_E6_BASE - maj32(CORE_A5, CORE_A4, a3)) & M
                            kap = (ckp - ch32(CORE_E9, CORE_E8, e7) - e6) & M
                            k22 = kap & 0x3FFFFF
                            if k22 not in k22_12:
                                continue
                            sc_12_leaves += 1
                            if k22 in k22_10:
                                sc_10_leaves += 1
                            kh = (kap >> 22) & 0x1FF
                            is_b = ((k22 >> 21) & 1) == 0
                            s_lo = (kh - (0xE2 if is_b else 0xE1)) & M
                            ok_kh = (s_lo & ~5) == 0
                            is_6x = (k22 & 0xE0) == 0x60
                            is_91 = (k22 & 0xFF) in (0x91, 0x71)
                            is_xd = (k22 & 0xFE) in (0x8C, 0x6C)
                            base = (0x4A1663C0 if is_b else 0x4A3663C0) | (kap & 0x80000000) | ((3 - ((s_lo & 1) | ((s_lo >> 1) & 2))) << 22)
                            eb = (base ^ 0x10) if is_6x else base
                            ds = (5, 9) if is_91 else (8, 12) if is_xd else (6, 7, 10, 11)
                            hit = False
                            if ok_kh:
                                for dd in ds:
                                    for o15 in (0, 0x8000, 0x10000):
                                        for o19 in (0, 0x80000):
                                            if (eb | dd | o15 | o19) == e7:
                                                hit = True
                            if not hit:
                                misses += 1
    if b6_1_leaves + b6_0_leaves != 8192 or b6_1_leaves != 4096 or misses != 0:
        raise AssertionError((b6_1_leaves, b6_0_leaves, b6_0_39x, sc_10_leaves, sc_12_leaves, misses))
    return {
        "sc_streams": len(SC_RA0_6_STREAMS),
        "sc_chk_per_cl": total_chk,
        "twin_union_buckets": 2 * len(union_kh),
        "f10_probes_ok": f10_probes,
        "f10_br27_cases": br27_cases,
        "hit7_leaves_total": b6_1_leaves + b6_0_leaves,
        "b6_1_leaves": b6_1_leaves,
        "b6_0_excluded": b6_0_leaves,
        "b6_0_39x_excluded": b6_0_39x,
        "sc_10_leaves": sc_10_leaves,
        "sc_12_leaves": sc_12_leaves,
        "s3_misses": misses,
    }


def main() -> int:
    req = json.load(sys.stdin)
    ab = verify_appb_v3()
    sc = verify_sc_and_s3_leaves()
    obs0 = {
        "dec3_16_ok": ab["dec3_16"],
        "nibble_256_ok": ab["nibble_256"],
        "ctz8_255_ok": ab["ctz8_255"],
        "ctz8_gates": ab["ctz8_gates"],
        "ctz32_gates": ab["ctz32_gates"],
        "sc_streams": sc["sc_streams"],
        "sc_chk_per_cl": sc["sc_chk_per_cl"],
        "twin_union_buckets": sc["twin_union_buckets"],
        "f10_probes_ok": sc["f10_probes_ok"],
        "hit7_leaves_total": sc["hit7_leaves_total"],
        "b6_1_leaves": sc["b6_1_leaves"],
        "b6_0_excluded": sc["b6_0_excluded"],
        "b6_0_39x_excluded": sc["b6_0_39x_excluded"],
        "sc_10_leaves": sc["sc_10_leaves"],
        "sc_12_leaves": sc["sc_12_leaves"],
        "s3_misses": sc["s3_misses"],
    }
    rows = []
    for t in req["trials"]:
        row = {"trial": t["trial"], "message_a_hex": None, "message_b_hex": None}
        if t["trial"] == 0:
            row["observations"] = obs0
        rows.append(row)
    json.dump({"schema_version": 1, "trials": rows}, sys.stdout, sort_keys=True, separators=(",", ":"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
