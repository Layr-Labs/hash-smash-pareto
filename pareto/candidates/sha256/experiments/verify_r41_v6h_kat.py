"""Pure-Python stdlib literal 2-input Boolean gate-counting KAT for R41 v6j BitSlice-Unified (all 5 circuits)."""
import hashlib, json, struct, sys

M32 = 0xFFFFFFFF; M64 = 0xFFFFFFFFFFFFFFFF
EID = b"r41-v6j-integrated-kat"
G = [0]
def BA(a, b): G[0] += 1; return a & b
def BO(a, b): G[0] += 1; return a | b
def BX(a, b): G[0] += 1; return a ^ b
def BN(a): return a ^ 1
def B_SUB1(ck, u, bi):
    x = BX(ck, bi); return BX(x, u), BX(bi, BA(BN(x), BX(u, bi)))
def B_FA(a, b, c):
    x = BX(a, b); return BX(x, c), BO(BA(a, b), BA(x, c))
def B_INC(x, n):
    res = BN(x & 1); c = x & 1
    for i in range(1, n - 1):
        xi = (x >> i) & 1; res |= BX(xi, c) << i; c = BA(xi, c)
    res |= BX((x >> (n - 1)) & 1, c) << (n - 1)
    return res
def B_INC_CO(x, n):
    res = BN(x & 1); c = x & 1
    for i in range(1, n - 1):
        xi = (x >> i) & 1; res |= BX(xi, c) << i; c = BA(xi, c)
    xn = (x >> (n - 1)) & 1
    res |= BX(xn, c) << (n - 1)
    co = BA(xn, c)
    return res, co
def r64(st):
    st = (st + 0x9E3779B97F4A7C15) & M64
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return st, z ^ (z >> 31)
def run_lane112(o, cs, u14, u15, b):
    be11L=(cs>>0)&1; be11R=(cs>>1)&1; ba7L=(cs>>2)&1; ba7R=(cs>>3)&1
    be10L=(cs>>4)&1; be10R=(cs>>5)&1; bewL=(cs>>6)&1; bewR=(cs>>7)&1
    caL0=(cs>>8)&1;  caL1=(cs>>9)&1;  caR0=(cs>>10)&1; caR1=(cs>>11)&1
    c0=(cs>>12)&1;   c1=(cs>>13)&1;   c2=(cs>>14)&1
    e11L,be11L = B_SUB1((o[0]>>b)&1, u15, be11L)
    e11R,be11R = B_SUB1((o[1]>>b)&1, u15, be11R)
    a7L,ba7L   = B_SUB1((o[2]>>b)&1, u15, ba7L)
    a7R,ba7R   = B_SUB1((o[3]>>b)&1, u15, ba7R)
    e10bL,be10L = B_SUB1((o[4]>>b)&1, BA((o[6]>>b)&1, e11L), be10L)
    e10bR,be10R = B_SUB1((o[5]>>b)&1, BA((o[7]>>b)&1, e11R), be10R)
    e10L,bewL  = B_SUB1(e10bL, u14, bewL)
    e10R,bewR  = B_SUB1(e10bR, u14, bewR)
    fsL,fk0L = B_FA(e10bL, (o[8]>>b)&1, BA((o[10]>>b)&1, a7L))
    a6L,fk1L = B_FA(fsL, BN(u14), caL0)
    caL0,caL1 = B_FA(fk0L, fk1L, caL1)
    fsR,fk0R = B_FA(e10bR, (o[9]>>b)&1, BA((o[11]>>b)&1, a7R))
    a6R,fk1R = B_FA(fsR, BN(u14), caR0)
    caR0,caR1 = B_FA(fk0R, fk1R, caR1)
    ar8=(o[13]>>b)&1; al8=(o[12]>>b)&1; er12=(o[15]>>b)&1; el12=(o[14]>>b)&1
    majR = BX(BA(ar8, a7R), BA(BX(ar8, a7R), a6R))
    majL = BX(BA(al8, a7L), BA(BX(al8, a7L), a6L))
    chR  = BX(BA(er12, e11R), BA(BN(er12), e10R))
    chL  = BX(BA(el12, e11L), BA(BN(el12), e10L))
    s0_,c0_ = B_FA(majR, chL, BN(majL))
    s1_,c1_ = B_FA(s0_, BN(chR), BN((o[16]>>b)&1))
    out_bit = BX(c0, s1_)
    sc,cc2 = B_FA(c0_, c1_, BA(c0, s1_))
    nc0 = BX(c1, sc)
    c1,c2 = B_FA(c2, cc2, BA(c1, sc))
    c0 = nc0
    ncs = (be11L|(be11R<<1)|(ba7L<<2)|(ba7R<<3)|(be10L<<4)|(be10R<<5)|(bewL<<6)|(bewR<<7)
          |(caL0<<8)|(caL1<<9)|(caR0<<10)|(caR1<<11)|(c0<<12)|(c1<<13)|(c2<<14))
    return ncs, out_bit
def run_slice1(o, cs, u14, u15, o_sl, n_sl_up, b):
    ncs, out_bit = run_lane112(o, cs, u14, u15, b)
    bok = BN(out_bit)
    no_sl = B_INC(o_sl, 16)
    nn_sl, blk_ovf = B_INC_CO(n_sl_up, 31)
    cap_hit = BO((no_sl >> 15) & 1, blk_ovf)
    ok = BA(bok, BN(cap_hit))
    return ncs, no_sl, nn_sl, blk_ovf, ok
def run_bs64_s21(o, cs, u14, u15):
    ncs0, out0 = run_lane112(o, cs, u14, u15, 21)
    ncs1, out1 = run_lane112(o, cs, u14 ^ 1, u15, 21)
    return ncs0, out0, ncs1, out1
def run_bs64_ex(o, cs_arr, u14_m, u15_b, alive_m, o_ex, b):
    new_alive = 0
    for k in range(64):
        _, out_bit = run_lane112(o, cs_arr[k], (u14_m >> k) & 1, u15_b, b)
        ak = BA((alive_m >> k) & 1, BN(out_bit))
        new_alive |= (ak << k)
    no_ex = B_INC(o_ex, 13)
    return new_alive, no_ex
def run_chk128_12b(a12, tgts, gate):
    any_hit = 0
    for i in range(128):
        t = tgts[i]
        eq = BN(BX((a12 >> 0) & 1, (t >> 0) & 1))
        for b in range(1, 12):
            eq = BA(eq, BN(BX((a12 >> b) & 1, (t >> b) & 1)))
        any_hit = eq if i == 0 else BO(any_hit, eq)
    return BA(any_hit, gate)
def run_trial(sb, ti):
    st = int.from_bytes(hashlib.sha256(sb + EID + struct.pack(">QQ", ti, 0)).digest()[:8], "big")
    nchk = 4 if ti == 0 else 1
    bad = 0; g_sl1 = 0; g_nd = 0; g_s21 = 0; g_ex = 0; g_c128 = 0
    for _ in range(nchk):
        o = []
        for _ in range(17): st, z = r64(st); o.append(z & M32)
        st, z = r64(st); cs = z & 0x7FFF; u14 = (z >> 15) & 1; u15 = (z >> 16) & 1
        o_sl = (z >> 17) & 0x7FFF; o_nd = (z >> 32) & 0x3FFF; o_ex = (z >> 46) & 0x1FFF
        st, z2 = r64(st); n_sl = z2 & 0x7FFFFFFF; n_nd = (z2 >> 32) & 0x3FFFFFFF
        G[0] = 0
        ncs, no_sl, nn_sl, ovf_sl, ok = run_slice1(o, cs, u14, u15, o_sl, n_sl, 5)
        g_sl1 = G[0]
        if no_sl != ((o_sl + 1) & 0xFFFF) or nn_sl != ((n_sl + 1) & 0x7FFFFFFF) or ovf_sl != (1 if n_sl == 0x7FFFFFFF else 0): bad += 1
        G[0] = 0
        no_nd = B_INC(o_nd, 15); nn_nd, ovf_nd = B_INC_CO(n_nd, 30); _ = BO((no_nd >> 14) & 1, ovf_nd)
        g_nd = G[0]
        if no_nd != ((o_nd + 1) & 0x7FFF) or nn_nd != ((n_nd + 1) & 0x3FFFFFFF) or ovf_nd != (1 if n_nd == 0x3FFFFFFF else 0): bad += 1
        G[0] = 0
        run_bs64_s21(o, cs, u14, u15)
        g_s21 = G[0]
        cs_arr = [((cs + k * 257) & 0x7FFF) for k in range(64)]
        st, u14_m = r64(st); st, alive_m = r64(st)
        G[0] = 0
        _, no_ex = run_bs64_ex(o, cs_arr, u14_m, u15, alive_m, o_ex, 22)
        g_ex = G[0]
        if no_ex != ((o_ex + 1) & 0x1FFF): bad += 1
        tgts = []
        for _ in range(128): st, zt = r64(st); tgts.append(zt & 0xFFF)
        st, za = r64(st); a12 = za & 0xFFF; gate = (za >> 12) & 1
        G[0] = 0
        hit = run_chk128_12b(a12, tgts, gate)
        g_c128 = G[0]
        ref_hit = 1 if (gate and any(t == a12 for t in tgts)) else 0
        if hit != ref_hit: bad += 1
    return {"kat_bad": bad, "g_slice1": g_sl1, "g_node_inc": g_nd, "g_bs64_s21": g_s21, "g_bs64_ex": g_ex, "g_chk128": g_c128}
trials = json.load(sys.stdin).get("trials", [])
out = [{"trial": int(t["trial"]), "message_a_hex": None, "message_b_hex": None,
        "observations": run_trial(bytes.fromhex(str(t["seed"])), int(t["trial"]))} for t in trials]
print(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")))
