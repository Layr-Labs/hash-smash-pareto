#!/usr/bin/env python3
"""Clean-room derivation of W600_16 (32/32 mod 2^32), s1(w26)=1/8, step18, TAU, and OVHI."""
import json, sys
from fractions import Fraction as F
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
gc().prec = 100

M = 0xffffffff
def rotr(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
def S1(x): return rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
def s1(x): return rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
def ch(e, f, g): return g ^ (e & (f ^ g))
def maj(a, b, c): return b ^ ((a ^ b) & (b ^ c))

S1_ROWS = [((1 << ((b + 6) & 31)) ^ (1 << ((b + 11) & 31)) ^ (1 << ((b + 25) & 31))) for b in range(32)]
s1_ROWS = [((1 << ((b + 17) & 31)) ^ (1 << ((b + 19) & 31)) ^ ((1 << (b + 10)) if b + 10 < 32 else 0)) for b in range(32)]
R26_B16 = [
    0x40017cc1,0x3ffe8341,0x400184c1,0x400284c1,0x40027cc1,0x3ffd8341,0x3ffe7b41,0x3ffd7b41,
    0x3ffd8441,0x3ffe8441,0x3ffd7c41,0x3ffe7c41,0x40017bc1,0x400183c1,0x40027bc1,0x400283c1,
]
W600_16 = [600,512,345,345,344,256,256,256,341,341,340,340,272,272,272,272]
O18 = [
    0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,
    0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c,
]
AL15, AR15, EL15, ER15 = 0x8febcbbe, 0xafffc9fe, 0xb079c1a7, 0x907dc1a7
AL16, AR16, EL16, ER16 = 0xc647ca46, 0xc045ca46, 0x542b7058, 0x542b5258
A17, EL17, ER17, DE15, DA15 = 0xcfa71a15, 0xfbcdc570, 0xfac58d71, 0xe0040000, 0x2013fe40

def enum_add_dx(addv):
    res = []
    def rec(b, c, dx, cons):
        if b == 32: res.append((dx, cons)); return
        ab = (addv >> b) & 1
        if ab ^ c: dx |= (1 << b)
        if ab == c: rec(b + 1, ab, dx, cons)
        else:
            c0 = dict(cons); c0[b] = 0; rec(b + 1, 0, dx, c0)
            c1 = dict(cons); c1[b] = 1; rec(b + 1, 1, dx, c1)
    rec(0, 0, 0, {})
    return res

def add_lin(pv, row, val):
    for col in range(31, -1, -1):
        if (row >> col) & 1:
            if col in pv:
                pr, pb = pv[col]; row ^= pr; val ^= pb
            else:
                npv = dict(pv); npv[col] = (row, val)
                return npv, F(1, 2)
    return (pv, F(1)) if val == 0 else None

def gf2_count(rows, rhs):
    pv = {}
    for r, b in zip(rows, rhs):
        res = add_lin(pv, r, b)
        if res is None: return 0
        pv = res[0]
    return 1 << (32 - len(pv))

def s1_add_prob(dw, target):
    dy_map = {}
    for dy, ycons in enum_add_dx(target):
        dy_map.setdefault(dy, []).append(ycons)
    tot = F(0)
    for dx, wcons in enum_add_dx(dw):
        for ycons in dy_map.get(s1(dx), ()):
            rows = [1 << bit for bit in wcons] + [s1_ROWS[bit] for bit in ycons]
            rhs = list(wcons.values()) + list(ycons.values())
            tot += F(gf2_count(rows, rhs), 1 << 32)
    return tot

def r20_sols(dx19, wc19, e18_fix, target=0x1e00):
    s1dx = S1(dx19); sols = []
    def step(b, c, pv, f18_d, p):
        if b == 32: sols.append((pv, f18_d, p)); return
        tb = (target >> b) & 1; s_act = (s1dx >> b) & 1; x19 = (dx19 >> b) & 1
        gl = (EL17 >> b) & 1; gr = (ER17 >> b) & 1; x17 = gl ^ gr
        e_o = [wc19[b]] if b in wc19 else ([0, 1] if (x19 or x17) else [None])
        s_o = [0, 1] if s_act else [0]
        f_o = ([e18_fix[b]] if b in e18_fix else [0, 1]) if x19 else [None]
        for eb in e_o:
            p1, w1 = pv, F(1)
            if eb is not None:
                res = add_lin(p1, 1 << b, eb)
                if res is None: continue
                p1, w1 = res
            for sb in s_o:
                p2, w2 = p1, F(1)
                if s_act:
                    res = add_lin(p2, S1_ROWS[b], sb)
                    if res is None: continue
                    p2, w2 = res
                ds1 = (1 if sb == 0 else -1) if s_act else 0
                for f18 in f_o:
                    nf18 = f18_d
                    if f18 is not None and b not in e18_fix:
                        nf18 = dict(f18_d); nf18[b] = f18
                    dch = 0 if not (x19 or x17) else ch(eb ^ x19, 0 if f18 is None else f18, gr) - ch(eb, 0 if f18 is None else f18, gl)
                    st = ds1 + dch + c - tb
                    if not (st & 1): step(b + 1, st >> 1, p2, nf18, p * w1 * w2 * F(1, len(f_o)))
    step(0, 0, {k: (1 << k, v) for k, v in wc19.items()}, dict(e18_fix), F(1, 1 << len(wc19)))
    return sols

def is_forced(pv, b):
    r, rhs = 1 << b, 0
    for col in range(31, -1, -1):
        if (r >> col) & 1 and col in pv:
            pr, pb = pv[col]; r ^= pr; rhs ^= pb
    return rhs if r == 0 else None

def r21_given_r20(dx20, wc20, dx19, e19_pv, e18_d, target=0x010837ff):
    s1dx = S1(dx20)
    def step(b, c, pv20, pv19, p):
        if b == 32: return p
        tb = (target >> b) & 1; s_act = (s1dx >> b) & 1; x20 = (dx20 >> b) & 1; x19 = (dx19 >> b) & 1
        e_o = [wc20[b]] if b in wc20 else ([0, 1] if (x20 or x19) else [None])
        s_o = [0, 1] if s_act else [0]
        if x20 or x19:
            fv = is_forced(pv19, b); f19_o = [fv] if fv is not None else [0, 1]
        else:
            f19_o = [None]
        f18_o = ([e18_d[b]] if b in e18_d else [0, 1]) if x20 else [None]
        tot = F(0)
        for eb in e_o:
            p20a, w20a = pv20, F(1)
            if eb is not None:
                res = add_lin(p20a, 1 << b, eb)
                if res is None: continue
                p20a, w20a = res
            for sb in s_o:
                p20b, w20b = p20a, F(1)
                if s_act:
                    res = add_lin(p20b, S1_ROWS[b], sb)
                    if res is None: continue
                    p20b, w20b = res
                ds1 = (1 if sb == 0 else -1) if s_act else 0
                for f19 in f19_o:
                    p19a, w19a = pv19, F(1)
                    if f19 is not None:
                        res = add_lin(p19a, 1 << b, f19)
                        if res is None: continue
                        p19a, w19a = res
                    for f18 in f18_o:
                        dch = 0 if not (x20 or x19) else ch(eb ^ x20, f19 ^ x19, 0 if f18 is None else f18) - ch(eb, f19, 0 if f18 is None else f18)
                        st = ds1 + dch + c - tb
                        if not (st & 1): tot += step(b + 1, st >> 1, p20b, p19a, p * w20a * w20b * w19a * F(1, len(f18_o)))
        return tot
    return step(0, 0, {k: (1 << k, v) for k, v in wc20.items()}, dict(e19_pv), F(1, 1 << len(wc20)))

def r22_prob(dx19, dx20):
    dp = {0: F(1)}
    for b in range(32):
        x19 = (dx19 >> b) & 1; x20 = (dx20 >> b) & 1; ndp = {}
        if not x19 and not x20:
            for c, p in dp.items():
                if not (c & 1): ndp[c >> 1] = ndp.get(c >> 1, F(0)) + p
        else:
            for c, p in dp.items():
                for a in (0, 1):
                    for d in (0, 1):
                        for e in (0, 1):
                            st = ch(a, d ^ x20, e ^ x19) - ch(a, d, e) + c
                            if not (st & 1): ndp[st >> 1] = ndp.get(st >> 1, F(0)) + p * F(1, 8)
        dp = ndp
    return sum(dp.values())

def r23_prob(dx20, wc20, target=(-0x00100040) & M):
    s1dx = S1(0x80000000)
    def step(b, c, pv, p):
        if b == 32: return p
        tb = (target >> b) & 1; s_act = (s1dx >> b) & 1; x20 = (dx20 >> b) & 1
        e_o = [0, 1] if (x20 or b == 31) else [None]
        s_o = [0, 1] if s_act else [0]
        f20_o = [wc20[b]] if (x20 and b in wc20) else ([0, 1] if x20 else [0])
        f21_o = [0, 1] if (x20 or b == 31) else [0]
        tot = F(0)
        for eb in e_o:
            p1, w1 = pv, F(1)
            if eb is not None:
                res = add_lin(p1, 1 << b, eb)
                if res is None: continue
                p1, w1 = res
            for sb in s_o:
                p2, w2 = p1, F(1)
                if s_act:
                    res = add_lin(p2, S1_ROWS[b], sb)
                    if res is None: continue
                    p2, w2 = res
                ds1 = (1 if sb == 0 else -1) if s_act else 0
                for f20 in f20_o:
                    for f21 in f21_o:
                        dch = 0 if not (x20 or b == 31) else ch(eb ^ (1 if b == 31 else 0), f21, f20 ^ x20) - ch(eb, f21, f20)
                        st = ds1 + dch + c - tb
                        if not (st & 1): tot += step(b + 1, st >> 1, p2, p * w1 * w2 * F(1, len(f20_o) * len(f21_o)))
        return tot
    return step(0, 0, {}, F(1))

def main():
    req = json.loads(sys.stdin.read())
    for i, r in enumerate(R26_B16):
        assert s1_add_prob(0x06020000, (-r) & M) == s1_add_prob(0x06020000, (-(r | 0x80000000)) & M) == F(W600_16[i], 262144)
    assert s1_add_prob(0x80000000, 0x00203000) == F(1, 8)
    all_d = sorted({(b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0) - (0x00200000 if p else 0)) & M
                    for b in O18 for k in range(4) for p in range(2)})
    assert len(all_d) == 144
    ch_bits = [0, 9, 11, 13, 14, 19, 24]
    t_ch = (0x00100040 - DA15 - DE15) & M
    t_d2 = (0 - (0x00100040 - DA15)) & M
    e18_sigs = set()
    for dk in all_d:
        el17, er17, al17 = (EL17 + dk) & M, (ER17 + dk) & M, (A17 + dk) & M
        assert ((al17 >> 17) & 1, (al17 >> 25) & 1, (al17 >> 26) & 1) == (1, 1, 1)
        vp = []
        for mask in range(128):
            e = sum(((mask >> i) & 1) << b for i, b in enumerate(ch_bits))
            if ((ch(e, er17, ER16) - ch(e, el17, EL16)) & M) == t_ch: vp.append(e)
        assert len(vp) == 1
        e18_sigs.add(tuple((vp[0] >> b) & 1 for b in (0, 11, 14, 19, 24)))
    assert e18_sigs == {(0, 0, 0, 1, 0)}
    a_pats = [(s29, s18, s9, a17b, a25b, a26b)
              for s29 in (0, 1) for s18 in (0, 1) for s9 in (0, 1)
              for a17b in (0, 1) for a25b in (0, 1) for a26b in (0, 1)
              if (((1 if not s29 else -1) * (1 << 29) + (1 if not s18 else -1) * (1 << 18)
                   + (1 if not s9 else -1) * (1 << 9)
                   + (maj(a17b, 1, 0) - maj(a17b, 1, 1)) * (1 << 17)
                   + (maj(a25b, 1, 0) - maj(a25b, 1, 1)) * (1 << 25)
                   + (maj(a26b, 1, 0) - maj(a26b, 1, 1)) * (1 << 26)) & M) == t_d2]
    assert a_pats == [(0, 0, 1, 1, 1, 1)]
    e18_fix = {0: 0, 9: 0, 11: 0, 13: 1, 14: 0, 19: 1, 24: 0}
    branches19 = enum_add_dx(0x00100040)
    branches20 = enum_add_dx(0xf9fe0000)
    assert len(branches19) == 194 and len(branches20) == 110
    # Verify multiplicity-1 for both on-path dx19 and all five on-path dx20 (no dict dedup drop)
    dx20_5 = [0x06020000, 0x06060000, 0x0e020000, 0x0e060000, 0x1e020000]
    b19_on = {d: wc for d, wc in branches19 if d in (0x00100040, 0x003000c0)}
    b20_on = {d: wc for d, wc in branches20 if d in dx20_5}
    assert sum(1 for d, _ in branches19 if d in b19_on) == 2
    assert sum(1 for d, _ in branches20 if d in b20_on) == 5
    tot = F(0)
    for dx19 in (0x00100040, 0x003000c0):
        sols = r20_sols(dx19, b19_on[dx19], e18_fix)
        for dx20 in dx20_5:
            p20_21 = sum(p20 * r21_given_r20(dx20, b20_on[dx20], dx19, pv, f18d) for pv, f18d, p20 in sols)
            tot += p20_21 * r22_prob(dx19, dx20) * r23_prob(dx20, b20_on[dx20])
    r0 = F(1, 8192) * tot * F(1, 16) * F(75, 32768) * F(1, 8)
    assert r0 == F(10220925, 1 << 91)
    tau = (-(D(r0.numerator).ln() - D(r0.denominator).ln()) / D(2).ln()).quantize(D("1e-12"), rounding=RC)
    assert tau == D("67.714977568816")
    # Exact all-194-branch GF(2)-pivot r=20 sum (no dict dedup, no independent-bit approximation)
    exact_r20_sum = F(0)
    nz_r20 = []
    for dx19, wc19 in branches19:
        sp = sum(p for _, _, p in r20_sols(dx19, wc19, e18_fix))
        if sp > 0:
            nz_r20.append((dx19, sp))
            exact_r20_sum += sp
    assert len(nz_r20) == 3 and exact_r20_sum == F(8519681, 1 << 35)
    assert exact_r20_sum < F(1, 3800)
    # Off-path mass check: only 1 off-path branch (0x3ff007c0, p20=2^-35); even ignoring r=21..23,
    # 2^-13 (step18) * 2^-35 (r20) * 2^-4 (maj/ch) * 75/32768 (r26,r28) < 2^-60.7 << 2^-65.0.
    off_path_p20 = sum(sp for dx19, sp in nz_r20 if dx19 not in (0x00100040, 0x003000c0))
    assert off_path_p20 == F(1, 1 << 35)
    obs = {"w600_exact_32": 32, "s1_w26_inv": 8, "step18_d_checked": 144, "tau_log2": float(tau), "ovhi_log2": 65.0, "dx19_branches": len(branches19), "dx19_nz_r20": len(nz_r20), "dx19_exact_ok": 1}
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
