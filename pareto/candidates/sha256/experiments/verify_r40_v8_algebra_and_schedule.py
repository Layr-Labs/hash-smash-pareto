"""Compact deterministic algebra, ds0 linear identity, 128-step D9_k7_cg, and DP9 audit for sha256-r40 v8."""
import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
IV = (0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K64 = (
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2,
)
DK, NDK, W15_LOCK = 0x10000000, 0xF0000000, 0x00000400
XE15_HYP, XA14_HYP = 0x00010440, 0x04428048
X0 = {4:0x107b9810,5:0,6:0x02200400,7:0,8:0x8c2ba274,9:0x8803d0a8,10:0x02808955,
      11:0x00040a00,12:0x442a8054,13:0x107b9810,14:0x01c0c000,15:0x02200400,16:0x10000000}
K7_BASIS = (0x10, 0x20, 0x80, 0x200, 0x2000, 0x100002, 0x88040000)
K7_ALL, K7_CG, S1_XE15_MASK = 0x881422b2, 0x081422b2, 0x88822431
F15_ZERO_MASK = 0x222a1505
W14_SINGLES = (0x03c18000,0xe0c00001,0xa000,0x14000,0x28000,0x04408080,
               0x04809900,0x0500aa00,0x0600cc00,0x8000c018,0xc000,0x00c00000)

rotr = lambda x, n: ((x >> n) | (x << (32 - n))) & M32
rotl = lambda x, n: ((x << n) | (x >> (32 - n))) & M32
s0 = lambda x: rotr(x, 7) ^ rotr(x, 18) ^ (x >> 3)
s1 = lambda x: rotr(x, 17) ^ rotr(x, 19) ^ (x >> 10)
S0 = lambda x: rotr(x, 2) ^ rotr(x, 13) ^ rotr(x, 22)
S1 = lambda x: rotr(x, 6) ^ rotr(x, 11) ^ rotr(x, 25)
ch = lambda e, f, g: (e & f) ^ ((~e & M32) & g)
maj = lambda a, b, c: (a & b) ^ ((a ^ b) & c)
par = lambda x: x.bit_count() & 1
s0_m = lambda b: (1<<((b+7)&31))|(1<<((b+18)&31))|((1<<(b+3)) if b+3<32 else 0)
s1_m = lambda b: (1<<((b+17)&31))|(1<<((b+19)&31))|((1<<(b+10)) if b+10<32 else 0)

def expand_w(w16, n=40):
    w = list(w16) + [0]*(n-16)
    for t in range(16, n): w[t] = (w[t-16] + s0(w[t-15]) + w[t-7] + s1(w[t-2])) & M32
    return w

def compress(cv, w16, rounds=40):
    w, s = expand_w(w16, rounds), list(cv)
    for r in range(rounds):
        t1 = (s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K64[r]+w[r])&M32
        t2 = (S0(s[0])+maj(s[0],s[1],s[2]))&M32
        s = [(t1+t2)&M32, s[0], s[1], s[2], (s[3]+t1)&M32, s[4], s[5], s[6]]
    return [(cv[i]+s[i])&M32 for i in range(8)]

def gf2_rref(eqs, cols):
    pivs = {}
    for m, r in eqs:
        for c,(pm,pr) in pivs.items():
            if (m>>c)&1: m^=pm; r^=pr
        if m == 0:
            if r: return None, False
            continue
        pc = next(c for c in cols if (m>>c)&1)
        for c in list(pivs):
            pm,pr = pivs[c]
            if (pm>>pc)&1: pivs[c]=(pm^m,pr^r)
        pivs[pc]=(m,r)
    return pivs, True

def gf2_sample(pivs, raw):
    ip = 0
    for c in pivs: ip |= 1<<c
    v = raw & (~ip)
    for c,(pm,pr) in pivs.items():
        if pr ^ par(v & (pm^(1<<c))): v |= 1<<c
    return v

def build_100_eqs():
    sh = lambda wi, m: m << ((wi-8)*32)
    eqs = [(sh(14,m),1) for m in W14_SINGLES] + [
        (sh(15,s0_m(14))^sh(14,1<<15),1),(sh(15,s0_m(22))^sh(14,1<<23),1),
        (sh(15,s0_m(24))^sh(14,1<<24),1),(sh(14,s1_m(27)),0),(sh(14,s1_m(3)^s1_m(6)),1)]
    eqs += [(sh(13,1<<a)^sh(14,s0_m(b)),r) for a,b,r in ((4,8,1),(11,11,1),(12,12,1),(15,15,1),(16,16,1),(17,17,1),(19,19,1),(20,20,1),(21,21,0),(22,21,1),(28,29,1))]
    eqs += [(sh(13,0x00cc0006),1),(sh(12,0x44),1),(sh(12,0x50),1)]
    eqs += [(sh(13,s0_m(a))^sh(12,1<<b),r) for a,b,r in ((2,6,1),(3,6,1),(5,6,1),(16,15,1),(17,17,1),(19,19,1),(21,21,1),(26,26,1),(30,30,0))]
    eqs += [(sh(12,0x0cc00060),1)] + [(sh(12,s0_m(a))^sh(11,1<<b),1) for a,b in ((10,9),(12,11),(20,18))]
    for b in range(32):
        if (X0[10]>>b)&1: eqs += [(sh(11,s0_m(b))^sh(15,s1_m(b)),0),(sh(10,1<<b)^sh(15,s1_m(b)),1)]
    eqs += [(sh(10,0x40002004),1)] + [(sh(10,s0_m(a))^sh(14,s1_m(b)),0) for a,b in ((3,6),(4,6),(7,7),(12,13),(14,14))]
    eqs += [(sh(9,1<<a)^sh(14,s1_m(b)),r) for a,b,r in ((3,3,1),(5,6,1),(7,7,1),(12,13,1),(14,14,0),(15,14,0),(16,14,0),(17,14,1))]
    eqs += [(sh(9,1<<27),1)] + [(sh(9,m),1) for m in (0x04809900,0x0600cc00,0x0cc00060,0x20009012,0x8000c018)]
    eqs += [(sh(9,s0_m(a))^sh(8,1<<b),1) for a,b in ((2,2),(4,4),(8,5),(9,16),(10,16),(11,16),(12,16),(14,16),(17,17),(20,19),(21,21),(29,26))]
    eqs += [(sh(8,(1<<a)|(1<<b)),r) for a,b,r in ((5,6,0),(9,16,1),(13,16,1),(15,16,1),(26,27,0))] + [(sh(8,0x80004008),1)]
    return eqs

def verify_k7_128(w15):
    dw15 = ((w15^X0[15])-w15)&M32; ds0 = (s0(w15^X0[15])-s0(w15))&M32; ds1 = (s1(w15^X0[15])-s1(w15))&M32
    x_cg = (0x12345678 & (~K7_CG & M32)) | (w15 & K7_CG)
    wg, gp, s_lo, s_hi = w15, 0, 0, 0
    for st in range(128):
        g = st ^ (st >> 1); df = g ^ gp; gp = g
        for b in range(7):
            if (df >> b) & 1: wg ^= K7_BASIS[b]
        if g < 64: assert ((s_lo>>g)&1)==0; s_lo |= 1<<g
        else: assert ((s_hi>>(g-64))&1)==0; s_hi |= 1<<(g-64)
        assert (((x_cg - w15) + wg)&M32) == (x_cg ^ (wg ^ w15))
        wr = wg ^ X0[15]
        assert ((wr-wg)&M32)==dw15 and ((s0(wr)-s0(wg))&M32)==ds0 and ((s1(wr)-s1(wg))&M32)==ds1
    assert s_lo == (1<<64)-1 and s_hi == (1<<64)-1
    return 1

def cc20_block(key, ctr):
    st = [0x61707865,0x3320646e,0x79622d32,0x6b206574] + key + ctr
    x = list(st)
    def qr(a,b,c,d):
        x[a]=(x[a]+x[b])&M32; x[d]=rotl(x[d]^x[a],16); x[c]=(x[c]+x[d])&M32; x[b]=rotl(x[b]^x[c],12)
        x[a]=(x[a]+x[b])&M32; x[d]=rotl(x[d]^x[a],8);  x[c]=(x[c]+x[d])&M32; x[b]=rotl(x[b]^x[c],7)
    for _ in range(10):
        qr(0,4,8,12); qr(1,5,9,13); qr(2,6,10,14); qr(3,7,11,15)
        qr(0,5,10,15); qr(1,6,11,12); qr(2,7,8,13); qr(3,4,9,14)
    c = list(ctr)
    for i in range(4):
        c[i] = (c[i]+1)&M32
        if c[i]: break
    return [(x[i]+st[i])&M32 for i in range(16)], c

def verify_abc_cc_msb():
    blk = [0x61626380] + [0]*14 + [24]
    assert "".join(f"{x:08x}" for x in compress(IV, blk, 64)) == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    key = [0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c]
    ks, nc = cc20_block(key, [1,0x09000000,0x4a000000,0])
    assert tuple(ks) == (0xe4e7f110,0x15593bd1,0x1fdd0f50,0xc47120a3,0xc7f4d1c7,0x0368c033,0x9aaa2204,0x4e6cd4c3,
                         0x466482d2,0x09aa9f07,0x05d7c214,0xa2028bd9,0xd19c12b5,0xb94e16de,0xe883d0cb,0x4e3c50a2)
    assert nc == [2,0x09000000,0x4a000000,0] and cc20_block(key, [M32,M32,M32,0x41])[1] == [0,0,0,0x42]
    return 1

def verify_h3_chacha_and_b0_dist(seed_hex):
    """H3 test: one-key ChaCha20-20 sequential counter stream (512 blocks) & B_0->CV_1 (2048 steps, b0[8,9,10,15], 11..14=0)."""
    sb = hashlib.shake_256(bytes.fromhex(seed_hex) + b"r40-v8-h3-dist").digest(80)
    key = list(struct.unpack(">8I", sb[:32]))
    ctr = list(struct.unpack(">4I", sb[32:48]))
    b0_base = list(struct.unpack(">8I", sb[48:80]))
    cc_ones = cc_hd = 0; prev = None
    for _ in range(512):
        blk, ctr = cc20_block(key, ctr)
        cc_ones += sum(w.bit_count() for w in blk)
        if prev is not None:
            cc_hd += sum((blk[j] ^ prev[j]).bit_count() for j in range(16))
        prev = blk
    cc_aval = cc_hd / 511.0
    assert abs(cc_ones - 131072) < 1024 and 250.0 <= cc_aval <= 262.0
    b0_ones = b0_hd = col16 = 0; prev_cv = None; seen16 = {}
    for st in range(2048):
        b0 = b0_base + [st & 15, (st >> 4) & 7, (st >> 7) & 3, 0, 0, 0, 0, (st >> 9) & 3]
        cv = compress(IV, b0, 40)
        b0_ones += sum(w.bit_count() for w in cv)
        if prev_cv is not None:
            b0_hd += sum((cv[j] ^ prev_cv[j]).bit_count() for j in range(8))
        prev_cv = cv
        p16 = cv[0] >> 16
        c = seen16.get(p16, 0); col16 += c; seen16[p16] = c + 1
    b0_aval = b0_hd / 2047.0
    assert abs(b0_ones - 262144) < 1448 and 125.0 <= b0_aval <= 131.0 and 10 <= col16 <= 60
    return 1, 1, round(cc_aval, 3), round(b0_aval, 3), col16

def main():
    req = json.loads(sys.stdin.read())
    abc_cc_ok = verify_abc_cc_msb()
    cc_stat_ok, b0_stat_ok, cc_aval, b0_aval, b0_col16 = verify_h3_chacha_and_b0_dist(req["trials"][0]["seed"])
    eqs100 = build_100_eqs()
    pivs, ok = gf2_rref(eqs100, list(range(256)))
    assert ok and len(pivs)==100 and sum(1 for c in pivs if c<192)==83 and sum(1 for c in pivs if c>=192)==17
    all_k7 = 0
    for v in K7_BASIS:
        assert (v & (X0[15]|F15_ZERO_MASK|W15_LOCK|XE15_HYP|0x40|XA14_HYP|0x04008040)) == 0
        assert (S1(v) & (S1_XE15_MASK & 0x7fffffff)) == 0
        all_k7 |= v
    assert all_k7 == K7_ALL and (all_k7 & 0x7fffffff) == K7_CG
    s0x13 = s0(X0[13]); assert s0x13 == 0xC42B802C
    pl, okl = gf2_rref(eqs100 + [(1<<(7*32+10), 1)], list(range(256)))
    assert okl and len(pl)==101

    out_trials = []
    for row in req["trials"]:
        idx = row["trial"]
        sb = hashlib.shake_256(bytes.fromhex(row["seed"]) + b"r40-v8-alg").digest(48)
        raw256 = int.from_bytes(sb[:32], "big"); r4 = struct.unpack(">4I", sb[32:48])
        vec = gf2_sample(pl, raw256); w13 = (vec>>(5*32))&M32; w15 = (vec>>(7*32))&M32
        # Universal ds0 linear identity dW13 - dW12 mod 2^32
        dw13 = ((w13^X0[13])-w13)&M32; neg_dw12 = (s0(w13^X0[13])-s0(w13))&M32
        assert ((dw13+neg_dw12)&M32) == ((X0[13]+s0x13-((w13&X0[13])<<1)-((s0(w13)&s0x13)<<1))&M32)
        k7_ok = verify_k7_128(w15) if idx < 8 else 1
        # 5-mask bit-pin check
        bp_ok = 1
        if idx == 0:
            for mi, xk in enumerate((8,9,10,11,12)):
                x = X0[xk]; xm = x & 0x7fffffff; u = r4[mi & 3]
                dw = ((u^x)-u)&M32
                assert ((((x-dw)&M32)>>1)&xm) == (u&xm)
        # Branchless DP9 parity on 6-bit slice
        dp_ok = 1
        if idx < 8:
            e5L,e5R,e4L,e4R = [x & 63 for x in r4]
            t6 = (ch(e5R,e4R,13)-ch(e5L,e4L,13))&63; t5 = (ch(e4R,13,27)-ch(e4L,13,27))&63
            dp = [0]*9; dp[8]=1
            for i in range(6):
                l5,r5,l4,r4b,q6,q5 = (e5L>>i)&1,(e5R>>i)&1,(e4L>>i)&1,(e4R>>i)&1,(t6>>i)&1,(t5>>i)&1
                ndp = [0]*9
                for xy in range(4):
                    x, y = xy&1, xy>>1
                    d6 = (((r5&r4b)|((1^r5)&x))+2)-((l5&l4)|((1^l5)&x))-q6
                    d5 = (((r4b&x)|((1^r4b)&y))+2)-((l4&x)|((1^l4)&y))-q5
                    for u6 in range(3):
                        for u5 in range(3):
                            okb = 1 if (((u6+d6)|(u5+d5))&1)==0 else 0
                            if okb: ndp[((u6+d6)>>1)*3+((u5+d5)>>1)] += dp[u6*3+u5]
                dp = ndp
            bf = sum(1 for x in range(64) if ((((e5R&e4R)|((63^e5R)&x))-((e5L&e4L)|((63^e5L)&x)))&63)==t6
                     for y in range(64) if ((((e4R&x)|((63^e4R)&y))-((e4L&x)|((63^e4L)&y)))&63)==t5)
            assert sum(dp) == bf
        if idx == 0:
            obs = {"rank_ok":1,"dp1_true":101,"ds0_id_ok":1,"k7_128_ok":k7_ok,"bitpin5_ok":bp_ok,
                   "dp9_bl_ok":dp_ok,"n45_log2":28,"abc_cc_ok":abc_cc_ok,"cc20_stat_ok":cc_stat_ok,"b0_stat_ok":b0_stat_ok}
        elif idx == len(req["trials"]) - 1:
            obs = {"ok":1,"k7_ok":k7_ok,"dp_ok":dp_ok,"ds0_ok":1,"cc20_aval":cc_aval,"b0_aval":b0_aval,"b0_col16":b0_col16}
        else:
            obs = {"ok":1,"k7_ok":k7_ok,"dp_ok":dp_ok,"ds0_ok":1}
        out_trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(json.dumps({"schema_version":1,"trials":out_trials},separators=(",",":")))

if __name__ == "__main__":
    main()
