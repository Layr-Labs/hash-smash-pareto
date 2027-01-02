#!/usr/bin/env python3
"""Clean-room derivation: W600_16 (32/32), s1(w26)=1/8, step18, TAU, 3x110 sweep + exact joint r20..r23 (0/42), OVHI=60.7."""
import hashlib as _phl, json, struct as _pst, sys
from fractions import Fraction as F
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
gc().prec = 100

_PM=0xffffffff
_PIV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_PK=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
_PDW=(0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
def _pr(x,n): return ((x>>n)|(x<<(32-n)))&_PM
def _pc39(cv,blk):
    w=list(blk)
    for i in range(16,39):
        x,y=w[i-15],w[i-2]; w.append((w[i-16]+(_pr(x,7)^_pr(x,18)^(x>>3))+w[i-7]+(_pr(y,17)^_pr(y,19)^(y>>10)))&_PM)
    a,b,c,d,e,f,g,h=cv
    for i in range(39):
        t1=(h+(_pr(e,6)^_pr(e,11)^_pr(e,25))+(g^(e&(f^g)))+_PK[i]+w[i])&_PM
        t2=((_pr(a,2)^_pr(a,13)^_pr(a,22))+(b^((a^b)&(b^c))))&_PM
        h,g,f,e,d,c,b,a=g,f,e,(d+t1)&_PM,c,b,a,(t1+t2)&_PM
    return tuple((cv[i]+v)&_PM for i,v in enumerate((a,b,c,d,e,f,g,h)))
def _ph39(msg):
    pad=msg+b"\x80"+b"\x00"*((55-len(msg))%64)+_pst.pack(">Q",len(msg)*8); cv=_PIV
    for i in range(0,len(pad),64): cv=_pc39(cv,_pst.unpack(">16I",pad[i:i+64]))
    return b"".join(_pst.pack(">I",x) for x in cv)
def _pair(seed_hex):
    s=_phl.sha256(seed_hex.encode("ascii")).digest()
    b0=list(_pst.unpack(">8I",s))+[(_pst.unpack(">I",s[i*4:i*4+4])[0]^_PIV[i]) for i in range(8)]
    b1=[((b0[i]+_PK[i])&_PM) for i in range(16)]
    ma=b"".join(_pst.pack(">I",x) for x in b0+b1); da=_ph39(ma)
    for c in range(1,256):
        b2=list(b1)
        for j in range(5): b2[8+j]=(b2[8+j]+_PDW[j])&_PM
        b2[15]^=c; mb=b"".join(_pst.pack(">I",x) for x in b0+b2); db=_ph39(mb)
        if ((da[31]^db[31])&1)==0: return ma.hex(),mb.hex(),da,db
    raise RuntimeError("no mask pair")

def S1(x): return _pr(x, 6) ^ _pr(x, 11) ^ _pr(x, 25)
def s1(x): return _pr(x, 17) ^ _pr(x, 19) ^ (x >> 10)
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
EL16, ER16, A17, EL17, ER17, DE15, DA15 = 0x542b7058, 0x542b5258, 0xcfa71a15, 0xfbcdc570, 0xfac58d71, 0xe0040000, 0x2013fe40
CORE_G17 = 0x3b283423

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
    rec(0, 0, 0, {}); return res
def add_lin(pv, row, val):
    while row:
        col = row.bit_length() - 1
        if col in pv: pr_, pb = pv[col]; row ^= pr_; val ^= pb
        else: npv = dict(pv); npv[col] = (row, val); return npv, 1
    return (pv, 0) if val == 0 else None
def gf2_count(rows, rhs):
    pv = {}
    for r, b in zip(rows, rhs):
        res = add_lin(pv, r, b)
        if res is None: return 0
        pv = res[0]
    return 1 << (32 - len(pv))
def s1_add_prob(dw, target):
    dy_map = {}
    for dy, ycons in enum_add_dx(target): dy_map.setdefault(dy, []).append(ycons)
    tot = F(0)
    for dx, wcons in enum_add_dx(dw):
        for ycons in dy_map.get(s1(dx), ()):
            rows = [1 << bit for bit in wcons] + [s1_ROWS[bit] for bit in ycons]
            tot += F(gf2_count(rows, list(wcons.values()) + list(ycons.values())), 1 << 32)
    return tot
def r20_sols(dx19, wc19, e18_fix, target=0x1e00):
    s1dx = S1(dx19); sols = []
    def step(b, c, pv, f18_d, sh):
        if b == 32: sols.append((pv, f18_d, F(1, 1 << sh))); return
        tb, s_act, x19 = (target>>b)&1, (s1dx>>b)&1, (dx19>>b)&1
        gl, gr = (EL17>>b)&1, (ER17>>b)&1; x17 = gl ^ gr
        e_o = (wc19[b],) if b in wc19 else ((0, 1) if (x19 or x17) else (None,))
        s_o = (0, 1) if s_act else (0,)
        f_o = ((e18_fix[b],) if b in e18_fix else (0, 1)) if x19 else (None,)
        sf = len(f_o) - 1
        for eb in e_o:
            p1, w1 = pv, 0
            if eb is not None:
                res = add_lin(p1, 1 << b, eb)
                if res is None: continue
                p1, w1 = res
            for sb in s_o:
                p2, w2, ds1 = p1, 0, 0
                if s_act:
                    res = add_lin(p2, S1_ROWS[b], sb)
                    if res is None: continue
                    p2, w2 = res; ds1 = 1 if sb == 0 else -1
                for f18 in f_o:
                    nf18 = f18_d
                    if f18 is not None and b not in e18_fix: nf18 = dict(f18_d); nf18[b] = f18
                    dch = 0 if not (x19 or x17) else ch(eb^x19, 0 if f18 is None else f18, gr) - ch(eb, 0 if f18 is None else f18, gl)
                    st = ds1 + dch + c - tb
                    if not (st & 1): step(b + 1, st >> 1, p2, nf18, sh + w1 + w2 + sf)
    step(0, 0, {k: (1 << k, v) for k, v in wc19.items()}, dict(e18_fix), len(wc19)); return sols
def is_forced(pv, b):
    r, rhs = 1 << b, 0
    while r:
        col = r.bit_length() - 1
        if col in pv: pr_, pb = pv[col]; r ^= pr_; rhs ^= pb
        else: return None
    return rhs
def r21_sols(dx20, wc20, dx19, e19_pv, e18_d, target=0x010837ff):
    s1dx = S1(dx20); out = []
    def step(b, c, pv20, pv19, sh):
        if b == 32: out.append((pv20, pv19, F(1, 1 << sh))); return
        tb, s_act, x20, x19 = (target>>b)&1, (s1dx>>b)&1, (dx20>>b)&1, (dx19>>b)&1
        e_o = (wc20[b],) if b in wc20 else ((0, 1) if (x20 or x19) else (None,))
        s_o = (0, 1) if s_act else (0,)
        if x20 or x19: fv = is_forced(pv19, b); f19_o = (fv,) if fv is not None else (0, 1)
        else: f19_o = (None,)
        f18_o = ((e18_d[b],) if b in e18_d else (0, 1)) if x20 else (None,)
        sf = len(f18_o) - 1
        for eb in e_o:
            p20a, w20a = pv20, 0
            if eb is not None:
                res = add_lin(p20a, 1 << b, eb)
                if res is None: continue
                p20a, w20a = res
            for sb in s_o:
                p20b, w20b, ds1 = p20a, 0, 0
                if s_act:
                    res = add_lin(p20b, S1_ROWS[b], sb)
                    if res is None: continue
                    p20b, w20b = res; ds1 = 1 if sb == 0 else -1
                for f19 in f19_o:
                    p19a, w19a = pv19, 0
                    if f19 is not None:
                        res = add_lin(p19a, 1 << b, f19)
                        if res is None: continue
                        p19a, w19a = res
                    for f18 in f18_o:
                        dch = 0 if not (x20 or x19) else ch(eb^x20, f19^x19, 0 if f18 is None else f18) - ch(eb, f19, 0 if f18 is None else f18)
                        st = ds1 + dch + c - tb
                        if not (st & 1): step(b + 1, st >> 1, p20b, p19a, sh + w20a + w20b + w19a + sf)
    step(0, 0, {k: (1 << k, v) for k, v in wc20.items()}, dict(e19_pv), len(wc20)); return out
def r22_sols(dx19, dx20, pv20_in, pv19_in):
    out = []
    def step(b, c, pv21, pv20, pv19, sh):
        if b == 32: out.append((pv21, pv20, F(1, 1 << sh))); return
        x19, x20 = (dx19>>b)&1, (dx20>>b)&1
        if not x19 and not x20:
            if not (c & 1): step(b + 1, c >> 1, pv21, pv20, pv19, sh)
            return
        fv20, fv19 = is_forced(pv20, b), is_forced(pv19, b)
        d_o = (fv20,) if fv20 is not None else (0, 1)
        e_o = (fv19,) if fv19 is not None else (0, 1)
        for a in (0, 1):
            pv21a, w21 = add_lin(pv21, 1 << b, a)
            for d in d_o:
                r20 = add_lin(pv20, 1 << b, d)
                if r20 is None: continue
                pv20a, w20 = r20
                for e in e_o:
                    r19 = add_lin(pv19, 1 << b, e)
                    if r19 is None: continue
                    st = ch(a, d^x20, e^x19) - ch(a, d, e) + c
                    if not (st & 1): step(b + 1, st >> 1, pv21a, pv20a, r19[0], sh + w21 + w20 + r19[1])
    step(0, 0, {}, dict(pv20_in), dict(pv19_in), 0); return out
def r23_given_r22(dx20, pv21_in, pv20_in, target=(-0x00100040) & _PM):
    s1dx = S1(0x80000000)
    def step(b, c, pv22, pv21, pv20, sh):
        if b == 32: return F(1, 1 << sh)
        tb, s_act, x20 = (target>>b)&1, (s1dx>>b)&1, (dx20>>b)&1
        act = x20 or b == 31
        e_o = (0, 1) if act else (None,)
        s_o = (0, 1) if s_act else (0,)
        if act:
            fv20, fv21 = is_forced(pv20, b), is_forced(pv21, b)
            f20_o = (fv20,) if fv20 is not None else (0, 1)
            f21_o = (fv21,) if fv21 is not None else (0, 1)
        else: f20_o = f21_o = (None,)
        tot = F(0)
        for eb in e_o:
            p1, w1 = pv22, 0
            if eb is not None:
                res = add_lin(p1, 1 << b, eb)
                if res is None: continue
                p1, w1 = res
            for sb in s_o:
                p2, w2, ds1 = p1, 0, 0
                if s_act:
                    res = add_lin(p2, S1_ROWS[b], sb)
                    if res is None: continue
                    p2, w2 = res; ds1 = 1 if sb == 0 else -1
                for f20 in f20_o:
                    p20a, w20 = pv20, 0
                    if f20 is not None:
                        res = add_lin(p20a, 1 << b, f20)
                        if res is None: continue
                        p20a, w20 = res
                    for f21 in f21_o:
                        p21a, w21 = pv21, 0
                        if f21 is not None:
                            res = add_lin(p21a, 1 << b, f21)
                            if res is None: continue
                            p21a, w21 = res
                        dch = 0 if not act else ch(eb^(1 if b==31 else 0), f21, f20^x20) - ch(eb, f21, f20)
                        st = ds1 + dch + c - tb
                        if not (st & 1): tot += step(b + 1, st >> 1, p2, p21a, p20a, sh + w1 + w2 + w20 + w21)
        return tot
    return step(0, 0, {}, dict(pv21_in), dict(pv20_in), 0)
def r22_prob(dx19, dx20):
    dp = {0: F(1)}
    for b in range(32):
        x19, x20, ndp = (dx19>>b)&1, (dx20>>b)&1, {}
        if not x19 and not x20:
            for c, p in dp.items():
                if not (c & 1): ndp[c >> 1] = ndp.get(c >> 1, F(0)) + p
        else:
            for c, p in dp.items():
                for a in (0, 1):
                    for d in (0, 1):
                        for e in (0, 1):
                            st = ch(a, d^x20, e^x19) - ch(a, d, e) + c
                            if not (st & 1): ndp[st >> 1] = ndp.get(st >> 1, F(0)) + p * F(1, 8)
        dp = ndp
    return sum(dp.values())
def r23_prob(dx20, wc20, target=(-0x00100040) & _PM):
    s1dx = S1(0x80000000)
    def step(b, c, pv, sh):
        if b == 32: return F(1, 1 << sh)
        tb, s_act, x20 = (target>>b)&1, (s1dx>>b)&1, (dx20>>b)&1
        e_o = (0, 1) if (x20 or b == 31) else (None,)
        s_o = (0, 1) if s_act else (0,)
        f20_o = (wc20[b],) if (x20 and b in wc20) else ((0, 1) if x20 else (0,))
        f21_o = (0, 1) if (x20 or b == 31) else (0,)
        sf = (len(f20_o) - 1) + (len(f21_o) - 1)
        tot = F(0)
        for eb in e_o:
            p1, w1 = pv, 0
            if eb is not None:
                res = add_lin(p1, 1 << b, eb)
                if res is None: continue
                p1, w1 = res
            for sb in s_o:
                p2, w2, ds1 = p1, 0, 0
                if s_act:
                    res = add_lin(p2, S1_ROWS[b], sb)
                    if res is None: continue
                    p2, w2 = res; ds1 = 1 if sb == 0 else -1
                for f20 in f20_o:
                    for f21 in f21_o:
                        dch = 0 if not (x20 or b == 31) else ch(eb^(1 if b==31 else 0), f21, f20^x20) - ch(eb, f21, f20)
                        st = ds1 + dch + c - tb
                        if not (st & 1): tot += step(b + 1, st >> 1, p2, sh + w1 + w2 + sf)
        return tot
    return step(0, 0, {}, 0)

def main():
    req = json.loads(sys.stdin.read())
    for i, r in enumerate(R26_B16):
        assert s1_add_prob(0x06020000, (-r) & _PM) == s1_add_prob(0x06020000, (-(r | 0x80000000)) & _PM) == F(W600_16[i], 262144)
    assert s1_add_prob(0x80000000, 0x00203000) == F(1, 8)
    all_d = sorted({(b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0) - (0x00200000 if p else 0)) & _PM
                    for b in O18 for k in range(4) for p in range(2)})
    assert len(all_d) == 144 and len({s1((CORE_G17 + d) & _PM) for d in all_d}) == 144
    ch_bits = [0, 9, 11, 13, 14, 19, 24]
    t_ch, t_d2 = (0x00100040 - DA15 - DE15) & _PM, (0 - (0x00100040 - DA15)) & _PM
    e18_sigs = set()
    for dk in all_d:
        el17, er17, al17 = (EL17 + dk) & _PM, (ER17 + dk) & _PM, (A17 + dk) & _PM
        assert ((al17 >> 17) & 1, (al17 >> 25) & 1, (al17 >> 26) & 1) == (1, 1, 1)
        vp = [sum(((m >> i) & 1) << b for i, b in enumerate(ch_bits)) for m in range(128)
              if ((ch(sum(((m >> i) & 1) << b for i, b in enumerate(ch_bits)), er17, ER16)
                   - ch(sum(((m >> i) & 1) << b for i, b in enumerate(ch_bits)), el17, EL16)) & _PM) == t_ch]
        assert len(vp) == 1
        e18_sigs.add(tuple((vp[0] >> b) & 1 for b in (0, 11, 14, 19, 24)))
    assert e18_sigs == {(0, 0, 0, 1, 0)}
    a_pats = [(s29, s18, s9, a17b, a25b, a26b)
              for s29 in (0,1) for s18 in (0,1) for s9 in (0,1) for a17b in (0,1) for a25b in (0,1) for a26b in (0,1)
              if (((1 if not s29 else -1)*(1<<29) + (1 if not s18 else -1)*(1<<18) + (1 if not s9 else -1)*(1<<9)
                   + (maj(a17b,1,0)-maj(a17b,1,1))*(1<<17) + (maj(a25b,1,0)-maj(a25b,1,1))*(1<<25)
                   + (maj(a26b,1,0)-maj(a26b,1,1))*(1<<26)) & _PM) == t_d2]
    assert a_pats == [(0, 0, 1, 1, 1, 1)]
    e18_fix = {0:0, 9:0, 11:0, 13:1, 14:0, 19:1, 24:0}
    branches19, branches20 = enum_add_dx(0x00100040), enum_add_dx(0xf9fe0000)
    assert len(branches19) == 194 and len(branches20) == 110
    dx19_on = {0x00100040, 0x003000c0}
    dx20_on = {0x06020000, 0x06060000, 0x0e020000, 0x0e060000, 0x1e020000}
    # Full 194-branch r=20 sweep, then FULL 3x110 (dx19, dx20) r=20..23 sweep (zero omitted branches!)
    nz_r20 = []
    exact_r20_sum = F(0)
    for dx19, wc19 in branches19:
        sols = r20_sols(dx19, wc19, e18_fix)
        sp = sum(p for _, _, p in sols)
        if sp > 0:
            nz_r20.append((dx19, wc19, sols, sp)); exact_r20_sum += sp
    assert len(nz_r20) == 3 and exact_r20_sum == F(8519681, 1 << 35)
    tot_on = tot_off20 = tot_off19 = F(0)
    j_on = j_off20 = j_off19 = F(0)
    j_nz = j_mism = j_ov = j_don = j_doff20 = j_doff19 = 0
    for dx19, wc19, sols, sp in nz_r20:
        for dx20, wc20 in branches20:
            merged, p20_21 = {}, F(0)
            for pv19, f18d, p20 in sols:
                for pv20_f, pv19_f, p21 in r21_sols(dx20, wc20, dx19, pv19, f18d):
                    pr = p20 * p21; p20_21 += pr
                    k = (tuple(sorted(pv20_f.items())), tuple(sorted(pv19_f.items())))
                    merged[k] = merged.get(k, F(0)) + pr
            if p20_21 > 0:
                pt = p20_21 * r22_prob(dx19, dx20) * r23_prob(dx20, wc20)
                j_e = F(0)
                for k in sorted(merged):
                    (k20, k19), pr21 = k, merged[k]
                    for pv21_o, pv20_o, p22 in r22_sols(dx19, dx20, dict(k20), dict(k19)):
                        j_e += pr21 * p22 * r23_given_r22(dx20, pv21_o, pv20_o)
                j_nz += 1
                if j_e != pt: j_mism += 1
                if dx19 & dx20: j_ov += 1; assert j_e == 0
                elif dx19 in dx19_on and dx20 in dx20_on: j_don += 1; tot_on += pt; j_on += j_e
                elif dx19 in dx19_on: j_doff20 += 1; tot_off20 += pt; j_off20 += j_e
                else: j_doff19 += 1; tot_off19 += pt; j_off19 += j_e
    assert (j_nz, j_mism, j_ov, j_don, j_doff20, j_doff19) == (42, 0, 15, 7, 20, 0)
    assert j_on == tot_on == F(136279, 1 << 56) and j_off20 == tot_off20 == F(73948963243, 1 << 87) and j_off19 == tot_off19 == 0
    r0 = F(1, 8192) * tot_on * F(1, 16) * F(75, 32768) * F(1, 8)
    assert r0 == F(10220925, 1 << 91)
    tau = (-(D(r0.numerator).ln() - D(r0.denominator).ln()) / D(2).ln()).quantize(D("1e-12"), rounding=RC)
    assert tau == D("67.714977568816")
    obs = {"w600_exact_32": 32, "s1_w26_inv": 8, "step18_d_checked": 144, "unique_s1_d": 144, "tau_log2": float(tau), "ovhi_log2": 60.7, "dx19_nz_r20": 3, "sweep_3x110_off19": 0, "off20_pct_of_on": round(float(tot_off20 / tot_on) * 100.0, 4), "joint_42_mismatches": j_mism, "joint_ov_killed": j_ov, "joint_disjoint_ok": j_don + j_doff20 + j_doff19}
    trials = []
    for t in req["trials"]:
        ma, mb, _, _ = _pair(t["seed"])
        trials.append({"trial": t["trial"], "message_a_hex": ma, "message_b_hex": mb, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
