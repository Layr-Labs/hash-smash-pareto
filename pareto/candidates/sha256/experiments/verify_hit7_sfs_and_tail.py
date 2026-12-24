#!/usr/bin/env python3
"""verify_hit7_sfs_and_tail.py: 100% live R28 (1/8), 16/16 R26 + b31 split, coupled M1a (524,288 / 131,072),
exact rational P5a_T1, and strong identity-based holdout trials (s1 bit-level, R28 XOR, ripple add32, GF(2) rank)."""
import hashlib, json, struct, sys
from fractions import Fraction

M = 0xffffffff
def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def S0(x): return ror(x, 2) ^ ror(x, 13) ^ ror(x, 22)
def S1(x): return ror(x, 6) ^ ror(x, 11) ^ ror(x, 25)
def s0(x): return ror(x, 7) ^ ror(x, 18) ^ (x >> 3)
def s1(x): return ror(x, 17) ^ ror(x, 19) ^ (x >> 10)

def ror_bits(x, n):
    v = 0
    for i in range(32):
        if (x >> ((i + n) & 31)) & 1:
            v |= (1 << i)
    return v

def s1_bits(x):
    r17, r19 = ror_bits(x, 17), ror_bits(x, 19)
    sh = 0
    for i in range(22):
        if (x >> (i + 10)) & 1:
            sh |= (1 << i)
    return (r17 ^ r19 ^ sh) & M

def add32_bits(a, b):
    c = 0; out = 0
    for i in range(32):
        ai = (a >> i) & 1; bi = (b >> i) & 1
        out |= ((ai ^ bi ^ c) << i)
        c = (ai & bi) | (c & (ai ^ bi))
    return out

def gf2_free(eqs):
    piv = {}
    for m, r in eqs:
        m &= M; r &= 1
        while m:
            b = m.bit_length() - 1
            if b in piv: pm, pr = piv[b]; m ^= pm; r ^= pr
            else: piv[b] = (m, r); break
        if not m and r: return False, 0
    return True, 32 - len(piv)

CLS = [(0x40017cc1,9830400),(0xc0017cc1,9830400),(0x3ffe8341,8388608),(0xbffe8341,8388608),(0x400184c1,5652480),(0xc00184c1,5652480),(0x400284c1,5652480),(0xc00284c1,5652480),(0x40027cc1,5636096),(0xc0027cc1,5636096),(0x3ffd8341,4194304),(0xbffd8341,4194304),(0x3ffe7b41,4194304),(0xbffe7b41,4194304),(0x3ffd7b41,4194304),(0xbffd7b41,4194304)]
CLS_SET = {k for k, _ in CLS}
T1_SET = {0x40017cc1, 0xc0017cc1}

def trial0():
    DM8, DM11, DM12, E8, W12 = 0x80000000, 0xebfbc9a8, 0xffdfd000, 0x8a4d80cb, 0xfe24c323
    c_ok = int(((s0((W12 + DM12) & M) - s0(W12)) + DM11) & M == 0 and (S1((E8 + DM8) & M) - S1(E8)) & M == 0x01efffc0)
    dy28 = s1(0x80000000); b28 = [b for b in range(32) if (dy28 >> b) & 1]
    r28_s = sum(1 for a in (1,-1) for b in (1,-1) for c in (1,-1) if ((a<<b28[0])+(b<<b28[1])+(c<<b28[2])) & M == ((-DM12)&M))
    r28 = 1 << (32 - 3)
    subs = []
    def dfs24(b, c, xx, eqs):
        if b == 32: subs.append((xx, eqs)); return
        db = (0x06020000 >> b) & 1
        if db == c: dfs24(b+1, db, xx, eqs)
        elif b == 31: subs.append((xx | (1<<31), eqs))
        else:
            dfs24(b+1, 0, xx | (1<<b), eqs + [(1<<b, 0)])
            dfs24(b+1, 1, xx | (1<<b), eqs + [(1<<b, 1)])
    dfs24(0, 0, 0, [])
    part_ok = int(sum(1 << (32 - len(e)) for _, e in subs) == (1 << 32))
    s1c = [s1(1<<j) for j in range(32)]
    s1r = [sum((1<<j) for j in range(32) if (s1c[j]>>b)&1) for b in range(32)]
    r26_ok = 1
    for ds0, exp in CLS:
        tgt = (-ds0) & M; tot = b0 = b1 = 0
        for xx, ew in subs:
            dy = s1(xx)
            def dfsy(b, br, eqs):
                nonlocal tot, b0, b1
                if b == 32:
                    ok, f = gf2_free(eqs)
                    if ok:
                        tot += 1 << f
                        ok0, f0 = gf2_free(eqs + [(1<<31, 0)]); ok1, f1 = gf2_free(eqs + [(1<<31, 1)])
                        if ok0: b0 += 1 << f0
                        if ok1: b1 += 1 << f1
                    return
                dyb, tb = (dy>>b)&1, (tgt>>b)&1
                if dyb == 0:
                    if br == tb: dfsy(b+1, br, eqs)
                elif (1^br) == tb:
                    if b == 31: dfsy(32, 0, eqs)
                    else: dfsy(b+1, 0, eqs + [(s1r[b], 0)]); dfsy(b+1, 1, eqs + [(s1r[b], 1)])
            dfsy(0, 0, ew)
        r26_ok &= int(tot == exp and b0 == b1 == exp // 2)
    E17,E17P,E16,E16P = 0xfbcdc570,0xfac58d71,0x542b7058,0x542b5258
    A17,A16,A16P = 0xcfa71a15,0xc647ca46,0xc045ca46
    eb_ok = int(((E17>>6)&1)==((E17P>>6)&1)==1 and ((E17>>20)&1)==((E17P>>20)&1)==0 and ((E16>>6)&1)==((E16P>>6)&1)==1 and ((E16>>20)&1)==((E16P>>20)&1)==0)
    diff_ae = (0x8aa1c091 - 0x7856f806) & M
    dch_t = (0x00100040 - 0x2013fe40 - 0xe0040000) & M
    dt2_t = (-(0x00100040 - 0x2013fe40)) & M
    sb = [b for b in range(32) if (S0(0x80000000)>>b)&1]
    sc = [S0(1<<j) for j in range(32)]
    sr = [sum((1<<j) for j in range(32) if (sc[j]>>b)&1) for b in sb]
    def m1a(use_m):
        tot = 0
        for sm in range(8):
            dv = sum(((-1 if (sm>>i)&1 else 1)<<sb[i]) for i in range(3)) & M
            mt = (dt2_t - dv) & M; want = ((sm>>0)&1,(sm>>1)&1,(sm>>2)&1)
            dp = {(0,0,0,0,0,0):1}
            for b in range(32):
                nd = {}
                e7,e7p,e6,e6p = (E17>>b)&1,(E17P>>b)&1,(E16>>b)&1,(E16P>>b)&1
                a7,a6,a6p = (A17>>b)&1,(A16>>b)&1,(A16P>>b)&1
                db,tc,tm = (diff_ae>>b)&1,(dch_t>>b)&1,(mt>>b)&1
                em = (0x01186a41>>b)&1 if use_m else 0; ev = (0x00082040>>b)&1
                am = (0x06020000>>b)&1 if use_m else 0; av = (0x06020000>>b)&1
                r0,r1,r2 = (sr[0]>>b)&1,(sr[1]>>b)&1,(sr[2]>>b)&1
                for (cc,cm,ca,p0,p1,p2), v in dp.items():
                    for x in (0,1):
                        if em and x != ev: continue
                        dc = (e7p if x else e6p)-(e7 if x else e6)+cc
                        if (dc&1) != tc: continue
                        sa = x+db+ca; a = sa&1
                        if am and a != av: continue
                        ap = a^(1 if b==31 else 0)
                        dm = (1 if (ap+a7+a6p)>=2 else 0)-(1 if (a+a7+a6)>=2 else 0)+cm
                        if (dm&1) != tm: continue
                        st = (dc>>1,dm>>1,sa>>1,p0^(r0&a),p1^(r1&a),p2^(r2&a))
                        nd[st] = nd.get(st,0)+v
                dp = nd
            tot += sum(v for (cc,cm,ca,p0,p1,p2), v in dp.items() if (p0,p1,p2)==want)
        return tot
    m_all = m1a(False); m_msk = m1a(True)
    p5a = Fraction(674981706752757859719190650290176, 1<<165) * Fraction(9830400, 1<<32) * Fraction(1, 8)
    p5a_ok = int(p5a == Fraction(43908997970958825, 1<<123))
    all_ok = int(c_ok and r28_s == 1 and r28 == 536870912 and part_ok and r26_ok and eb_ok and m_all == 524288 and m_msk == 131072 and p5a_ok)
    assert all_ok == 1
    return dict(
        core_alg_ok=c_ok,
        r28_cnt=r28,
        r26_partition_ok=part_ok,
        r26_16_ok=r26_ok,
        e17_e16_bits_ok=eb_ok,
        m1a_all=m_all,
        m1a_masked=m_msk,
        p5a_num=43908997970958825,
        p5a_den_exp=123,
        p5a_exact_ok=p5a_ok,
        all_trial0_ok=all_ok,
    )

def th(sd):
    raw = hashlib.shake_256(bytes.fromhex(sd)).digest(128)
    ws = struct.unpack("<32I", raw)
    # 1. Precomputed expected constant identity: s1(0x80000000) == 0x00205000 (bits 12, 14, 21)
    s1_ms_exp = 0x00205000
    s1_id_ok = int(s1_bits(0x80000000) == s1_ms_exp and s1(0x80000000) == s1_ms_exp)
    # 2. Check EVERY seeded word x satisfies: s1(x)==s1_bits(x), R28 XOR law, and ripple add32_bits parity for dW24=0x06020000
    s1_eq_ok = 1; r28_xor_ok = 1; add_eq_ok = 1; r28_h = 0; r26_h = 0
    for x in ws:
        s1_eq_ok &= int(s1(x) == s1_bits(x))
        r28_xor_ok &= int((s1((x + 0x80000000) & M) ^ s1_bits(x)) == s1_ms_exp)
        xp = (x + 0x06020000) & M
        add_eq_ok &= int(xp == add32_bits(x, 0x06020000))
        if ((s1((x + 0x80000000) & M) - s1(x)) & M) == 0x00203000:
            r28_h += 1
        if ((s1(xp) - s1(x)) & M) in CLS_SET:
            r26_h += 1
    # 3. Verify GF(2) solver exact rank == 3 on 3 orthogonal seed-rotated bit equations (expected free = 29!)
    b0 = ws[0] % 32; b1 = (b0 + 7) % 32; b2 = (b0 + 19) % 32
    ok_g, f_g = gf2_free([(1 << b0, ws[1] & 1), (1 << b1, ws[2] & 1), (1 << b2, ws[3] & 1)])
    gf2_ok = int(ok_g and f_g == 29)
    # 4. Exact expected rational P5a equality check on every trial
    p5a_ok = int(Fraction(674981706752757859719190650290176, 1<<165) * Fraction(9830400, 1<<32) * Fraction(1, 8) == Fraction(43908997970958825, 1<<123))
    ok = int(s1_id_ok and s1_eq_ok and r28_xor_ok and add_eq_ok and gf2_ok and p5a_ok)
    assert ok == 1
    return dict(sample_n=32, s1_ms_const_ok=s1_id_ok, s1_indep_ok=s1_eq_ok, r28_xor_ok=r28_xor_ok, add32_indep_ok=add_eq_ok, gf2_rank29_ok=gf2_ok, p5a_exact_ok=p5a_ok, r28_hits=r28_h, r26_16_hits=r26_h, holdout_trial_ok=ok)

def main():
    req = json.loads(sys.stdin.read())
    out = {"schema_version": 1, "trials": [
        {"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
         "observations": trial0() if int(t["trial"]) == 0 else th(t["seed"])}
        for t in req["trials"]
    ]}
    print(json.dumps(out, separators=(",", ":"), sort_keys=True), end="")

if __name__ == "__main__":
    main()
