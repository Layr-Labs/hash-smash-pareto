"""Pure-Python stdlib literal 2-input Boolean gate-counting KAT for R44 v2 BitSlice-Unified v2 + 25b-CG k6 (0 file reads)."""
import hashlib, json, struct, sys

M32 = 0xFFFFFFFF; M64 = 0xFFFFFFFFFFFFFFFF
EID = b"r44-v2-integrated-kat"
RW19 = 0xFD0C39AD; K6_SUP = 0x40A11494
B6 = (0x80, 0x400, 0x1000, 0x10000, 0x800010, 0x40200004)
PFX_VEC = (0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)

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

def r64(st):
    st = (st + 0x9E3779B97F4A7C15) & M64
    z = ((st ^ (st >> 30)) * 0xBF58476D1CE4E5B9) & M64
    z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
    return st, z ^ (z >> 31)

def run_slice1(o, cs, w17, w18, o_sl, b):
    u17 = (w17 >> b) & 1; u18 = (w18 >> b) & 1
    be14L=(cs>>0)&1; be14R=(cs>>1)&1; ba10L=(cs>>2)&1; ba10R=(cs>>3)&1
    be13L=(cs>>4)&1; be13R=(cs>>5)&1; bewL=(cs>>6)&1;  bewR=(cs>>7)&1
    caL0=(cs>>8)&1;  caL1=(cs>>9)&1;  caR0=(cs>>10)&1; caR1=(cs>>11)&1
    c0=(cs>>12)&1;   c1=(cs>>13)&1;   c2=(cs>>14)&1
    e14L,be14L   = B_SUB1((o[0]>>b)&1, u18, be14L)
    e14R,be14R   = B_SUB1((o[1]>>b)&1, u18, be14R)
    a10L,ba10L   = B_SUB1((o[2]>>b)&1, u18, ba10L)
    a10R,ba10R   = B_SUB1((o[3]>>b)&1, u18, ba10R)
    e13bL,be13L  = B_SUB1((o[4]>>b)&1, BA((o[6]>>b)&1, e14L), be13L)
    e13bR,be13R  = B_SUB1((o[5]>>b)&1, BA((o[7]>>b)&1, e14R), be13R)
    e13L,bewL    = B_SUB1(e13bL, u17, bewL)
    e13R,bewR    = B_SUB1(e13bR, u17, bewR)
    fsL,fk0L = B_FA(e13bL, (o[8]>>b)&1, BA((o[10]>>b)&1, a10L))
    a9L,fk1L = B_FA(fsL, BN(u17), caL0)
    caL0,caL1 = B_FA(fk0L, fk1L, caL1)
    fsR,fk0R = B_FA(e13bR, (o[9]>>b)&1, BA((o[11]>>b)&1, a10R))
    a9R,fk1R = B_FA(fsR, BN(u17), caR0)
    caR0,caR1 = B_FA(fk0R, fk1R, caR1)
    ar11=(o[13]>>b)&1; al11=(o[12]>>b)&1; er15=(o[15]>>b)&1; el15=(o[14]>>b)&1
    majR = BX(BA(ar11, a10R), BA(BX(ar11, a10R), a9R))
    majL = BX(BA(al11, a10L), BA(BX(al11, a10L), a9L))
    chR  = BX(BA(er15, e14R), BA(BN(er15), e13R))
    chL  = BX(BA(el15, e14L), BA(BN(el15), e13L))
    s0_,c0_ = B_FA(majR, chL, BN(majL))
    s1_,c1_ = B_FA(s0_, BN(chR), BN((o[16]>>b)&1))
    bok = BN(BX(c0, s1_))
    sc,cc2 = B_FA(c0_, c1_, BA(c0, s1_))
    nc0 = BX(c1, sc)
    c1,c2 = B_FA(c2, cc2, BA(c1, sc))
    c0 = nc0
    ncs = (be14L|(be14R<<1)|(ba10L<<2)|(ba10R<<3)|(be13L<<4)|(be13R<<5)|(bewL<<6)|(bewR<<7)
          |(caL0<<8)|(caL1<<9)|(caR0<<10)|(caR1<<11)|(c0<<12)|(c1<<13)|(c2<<14))
    no_sl = B_INC(o_sl, 16)
    ok = BA(bok, BN((no_sl >> 15) & 1))
    return ncs, no_sl, ok

def run_trial(sb, ti):
    st = int.from_bytes(hashlib.sha256(sb + EID + struct.pack(">QQ", ti, 0)).digest()[:8], "big")
    nchk = 8 if ti == 0 else 2
    bad = 0; g_sl1 = 0; g_nd = 0; max_tog = 0
    for _ in range(nchk):
        o = []
        for _ in range(17): st, z = r64(st); o.append(z & M32)
        st, z = r64(st); cs = z & 0x7FFF; o_sl = (z >> 15) & 0x7FFF; o_nd = (z >> 30) & 0x3FFF
        st, z2 = r64(st); w17 = z2 & M32; w18 = (z2 >> 32) & M32
        G[0] = 0
        ncs, no_sl, ok = run_slice1(o, cs, w17, w18, o_sl, 5)
        g_sl1 = G[0]
        if no_sl != ((o_sl + 1) & 0xFFFF): bad += 1
        G[0] = 0
        no_nd = B_INC(o_nd, 15)
        g_nd = G[0]
        if no_nd != ((o_nd + 1) & 0x7FFF): bad += 1
    for vec in PFX_VEC:
        G[0] = 0
        w = 0xA5A55A5A; res = w
        for k in range(32):
            if (vec >> k) & 1:
                bit = BX((w >> k) & 1, 1)
                res = (res & ~(1 << k)) | (bit << k)
        if G[0] > max_tog: max_tog = G[0]
        if res != (w ^ vec): bad += 1
    k6_ok = 0
    for j in range(64):
        w19 = RW19
        for k in range(6):
            if (j >> k) & 1: w19 ^= B6[k]
        dw = w19 ^ RW19
        if ((dw & ~K6_SUP) == 0 and (((dw >> 4) ^ (dw >> 23)) & 1) == 0
            and (((dw >> 2) ^ (dw >> 21)) & 1) == 0 and (((dw >> 2) ^ (dw >> 30)) & 1) == 0):
            k6_ok += 1
    return {"kat_bad": bad, "g_slice1": g_sl1, "g_node_inc": g_nd, "g_cond_tog_max": max_tog, "k6_valid": k6_ok}

def main():
    pl = json.loads(sys.stdin.read())
    out = [{"trial": int(tr.get("trial", tr.get("trial_index", 0))),
            "message_a_hex": None, "message_b_hex": None,
            "observations": run_trial(bytes.fromhex(str(tr["seed"])), int(tr.get("trial", tr.get("trial_index", 0))))}
           for tr in pl.get("trials", [])]
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
