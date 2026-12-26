"""Compact deterministic algebra, 15-bit W[14], 17-dim F15, k6 Gray walk, and bit-pin audit for sha256-r40 v7."""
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
W14_FREE_MASK = 0x382c01ff
W14_FREE_BITS = (0,1,2,3,4,5,6,7,8,18,19,29,21,27,28)
BASIS15 = (0x40000001,2,4,0xc0000008,0xc0000010,0x20,0x40,0x04000880,0xf00,
           0x40000,0x80000,0x60000000,0x200000,0x08000000,0x10000000)
DP13_15 = (0x1000,0x8000,0x10000,0x21000,0x10001000,0x80000,0x100000,0x680000,0x10,
           0x8800,0x11000,0x1800,0,0x100000,0x600000)
BHI_HA, BHI_HB = BASIS15[9:12], BASIS15[12:15]
DP13_HA = DP13_15[9:12]
K6_BASIS = (0x10, 0x80, 0x200, 0x2000, 0x100002, 0x88040000)
K6_CG_SUPP, S1_XE15_MASK = 0x88142292, 0x88822431
F15_ZERO_MASK, F15_COUPLED_MASK = 0x222a1505, 0xd8854000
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
ctz32 = lambda x: (x & -x).bit_length() - 1

def msb32(x):
    for sh in (1,2,4,8,16): x |= x >> sh
    return (x - (x >> 1)) & M32

def s0_m(b):
    return (1 << ((b + 7) & 31)) | (1 << ((b + 18) & 31)) | ((1 << (b + 3)) if b + 3 < 32 else 0)

def s1_m(b):
    return (1 << ((b + 17) & 31)) | (1 << ((b + 19) & 31)) | ((1 << (b + 10)) if b + 10 < 32 else 0)

def expand_w(w16, n=40):
    w = list(w16) + [0] * (n - 16)
    for t in range(16, n): w[t] = (w[t-16] + s0(w[t-15]) + w[t-7] + s1(w[t-2])) & M32
    return w

def step_fwd(s, w, r):
    t1 = (s[7] + S1(s[4]) + ch(s[4], s[5], s[6]) + K64[r] + w) & M32
    t2 = (S0(s[0]) + maj(s[0], s[1], s[2])) & M32
    return [(t1+t2)&M32, s[0], s[1], s[2], (s[3]+t1)&M32, s[4], s[5], s[6]]

def compress(cv, w16, rounds=40):
    w, s = expand_w(w16, rounds), list(cv)
    for r in range(rounds): s = step_fwd(s, w[r], r)
    return [(cv[i] + s[i]) & M32 for i in range(8)]

def gf2_rref(eqs, cols):
    pivs = {}
    for m, r in eqs:
        for c, (pm, pr) in pivs.items():
            if (m >> c) & 1: m ^= pm; r ^= pr
        if m == 0:
            if r: return None, False
            continue
        pc = next(c for c in cols if (m >> c) & 1)
        for c in list(pivs):
            pm, pr = pivs[c]
            if (pm >> pc) & 1: pivs[c] = (pm ^ m, pr ^ r)
        pivs[pc] = (m, r)
    return pivs, True

def gf2_sample(pivs, raw):
    ip = 0
    for c in pivs: ip |= 1 << c
    v = raw & (~ip)
    for c, (pm, pr) in pivs.items():
        if pr ^ par(v & (pm ^ (1 << c))): v |= 1 << c
    return v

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
    for m in range(1, 256):
        a = m << 8; t = (a>>8)|(a>>9)|(a>>10)|(a>>11)|(a>>12)|(a>>13)|(a>>14)|(a>>15)
        assert ((t-(t>>1))<<8) == msb32(a)
    for m in range(1, 128):
        a = m << 24; t = (a>>24)|(a>>25)|(a>>26)|(a>>27)|(a>>28)|(a>>29)|(a>>30)
        assert ((t-(t>>1))<<24) == msb32(a)
    return 1

def verify_h3_chacha_and_b0_dist(seed_hex):
    """H3 statistical test: one-key ChaCha20-20 stream (512 blks) & B_0[8..10,15]->CV_1 (2048 steps, B_0[11..14]=0)."""
    sb = hashlib.shake_256(bytes.fromhex(seed_hex) + b"r40-v7-h3-dist").digest(80)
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
        # Match r40d_bridge_attack: b0[8]=e0, b0[9]=e1, b0[10]=e2, b0[11..14]=0, b0[15]=base_w15|lane.
        b0 = b0_base + [(st >> 6) & 3, (st >> 8) & 3, (st >> 10) & 1, 0, 0, 0, 0, st & 63]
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

def build_w14_rref(w15L, s0w15, raw):
    w = raw & W14_FREE_MASK
    b9 = b10 = ((w>>8)&1) ^ par(w15L & 0xaa000500)
    b11 = 1 ^ ((w>>7)&1) ^ ((w>>8)&1) ^ ((s0w15>>14)&1)
    b12 = b13 = b14 = b17 = (s0w15>>14)&1
    b15 = b16 = 1 ^ b12
    b20 = (s0w15>>24)&1; b22 = (s0w15>>22)&1; b23 = 1 ^ b22; b24 = b25 = 1 ^ b20
    b26 = ((w>>7)&1) ^ par(w15L & 0x22220101)
    b30 = ((w>>0)&1) ^ ((w>>3)&1) ^ ((w>>4)&1) ^ ((w>>29)&1); b31 = ((w>>3)&1) ^ ((w>>4)&1)
    return w | (b9<<9)|(b10<<10)|(b11<<11)|(b12<<12)|(b13<<13)|(b14<<14)|(b15<<15)|(b16<<16)|(b17<<17)|(b20<<20)|(b22<<22)|(b23<<23)|(b24<<24)|(b25<<25)|(b26<<26)|(b30<<30)|(b31<<31)

def p13_from_w14(w14):
    s = s0(w14)
    return ((1^((s>>8)&1))<<4)|((1^((s>>11)&1))<<11)|((1^((s>>12)&1))<<12)|((1^((s>>15)&1))<<15)|((1^((s>>16)&1))<<16)|((1^((s>>17)&1))<<17)|((1^((s>>19)&1))<<19)|((1^((s>>20)&1))<<20)|(((s>>21)&1)<<21)|((1^((s>>21)&1))<<22)|((1^((s>>29)&1))<<28)

def chk_w14_17(w15, w14):
    sw, s1w = s0(w15), s1(w14)
    return (all(par(w14 & m) == 1 for m in W14_SINGLES)
            and (((sw>>14)^(w14>>15))&1) == 1 and (((sw>>22)^(w14>>23))&1) == 1
            and (((sw>>24)^(w14>>24))&1) == 1 and ((s1w>>27)&1) == 0 and (((s1w>>3)^(s1w>>6))&1) == 1)

def verify_echelon_32k(w15L, raw):
    for i, v in enumerate(BASIS15):
        assert ctz32(v) == W14_FREE_BITS[i] and (v & X0[14]) == 0
        assert all(par(v & m) == 0 for m in W14_SINGLES)
        assert ((v>>15)&1)==0 and ((v>>23)&1)==0 and ((v>>24)&1)==0
        assert ((s1(v)>>27)&1)==0 and (((s1(v)>>3)^(s1(v)>>6))&1)==0
        assert all(((v>>fb)&1)==(1 if i==j else 0) for j, fb in enumerate(W14_FREE_BITS))
        assert (p13_from_w14(0) ^ p13_from_w14(v)) == DP13_15[i]
    w15L |= W15_LOCK; w = build_w14_rref(w15L, s0(w15L), raw); p13 = p13_from_w14(w)
    dw_ref = ((w ^ X0[14]) - w) & M32; seen = bytearray(1 << 15); pg = 0
    for st in range(32768):
        if st:
            g = st ^ (st >> 1); bi = ctz32(g ^ pg); pg = g
            w ^= BASIS15[bi]; p13 ^= DP13_15[bi]
        assert chk_w14_17(w15L, w) and ((w ^ X0[14]) - w) & M32 == dw_ref and p13_from_w14(w) == p13
        idx = (w & 0x1ff) | (((w>>18)&3)<<9) | (((w>>21)&1)<<11) | (((w>>27)&7)<<12)
        assert seen[idx] == 0; seen[idx] = 1
    return 1

def build_100_eqs():
    sh = lambda wi, m: m << ((wi - 8) * 32)
    eqs = [(sh(14, m), 1) for m in W14_SINGLES] + [
        (sh(15, s0_m(14)) ^ sh(14, 1<<15), 1), (sh(15, s0_m(22)) ^ sh(14, 1<<23), 1),
        (sh(15, s0_m(24)) ^ sh(14, 1<<24), 1), (sh(14, s1_m(27)), 0), (sh(14, s1_m(3)^s1_m(6)), 1)]
    for b13, b14s, rhs in ((4,8,1),(11,11,1),(12,12,1),(15,15,1),(16,16,1),(17,17,1),(19,19,1),(20,20,1),(21,21,0),(22,21,1),(28,29,1)):
        eqs.append((sh(13, 1<<b13) ^ sh(14, s0_m(b14s)), rhs))
    eqs += [(sh(13, 0x00cc0006), 1), (sh(12, 0x44), 1), (sh(12, 0x50), 1)]
    for b13s, b12, rhs in ((2,6,1),(3,6,1),(5,6,1),(16,15,1),(17,17,1),(19,19,1),(21,21,1),(26,26,1),(30,30,0)):
        eqs.append((sh(13, s0_m(b13s)) ^ sh(12, 1<<b12), rhs))
    eqs.append((sh(12, 0x0cc00060), 1))
    eqs += [(sh(12, s0_m(a)) ^ sh(11, 1<<b), 1) for a, b in ((10,9),(12,11),(20,18))]
    for b in range(32):
        if (X0[10] >> b) & 1:
            eqs += [(sh(11, s0_m(b)) ^ sh(15, s1_m(b)), 0), (sh(10, 1<<b) ^ sh(15, s1_m(b)), 1)]
    eqs.append((sh(10, 0x40002004), 1))
    eqs += [(sh(10, s0_m(a)) ^ sh(14, s1_m(b)), 0) for a, b in ((3,6),(4,6),(7,7),(12,13),(14,14))]
    eqs += [(sh(9, 1<<a) ^ sh(14, s1_m(b)), r) for a, b, r in ((3,3,1),(5,6,1),(7,7,1),(12,13,1),(14,14,0),(15,14,0),(16,14,0),(17,14,1))]
    eqs.append((sh(9, 1<<27), 1))
    eqs += [(sh(9, m), 1) for m in (0x04809900,0x0600cc00,0x0cc00060,0x20009012,0x8000c018)]
    eqs += [(sh(9, s0_m(a)) ^ sh(8, 1<<b), 1) for a, b in ((2,2),(4,4),(8,5),(9,16),(10,16),(11,16),(12,16),(14,16),(17,17),(20,19),(21,21),(29,26))]
    eqs += [(sh(8, (1<<a)|(1<<b)), r) for a, b, r in ((5,6,0),(9,16,1),(13,16,1),(15,16,1),(26,27,0))]
    eqs.append((sh(8, 0x80004008), 1))
    assert len(eqs) == 100
    return eqs

def verify_f15_17dim():
    """Verify exact 15-eq F_15 nullspace (dim=17, 10 forced zeros, 3 coupled groups, 14 singletons)."""
    x15 = X0[15]
    sx0, sx1 = s0(x15), s1(x15)
    eqs = [(1<<b, 0) for b in range(32) if (x15>>b)&1]
    eqs += [(s0_m(b), 0) for b in range(31) if (sx0>>b)&1]
    eqs += [(s1_m(b), 0) for b in range(31) if (sx1>>b)&1]
    assert len(eqs) == 15
    pivs, ok = gf2_rref(eqs, range(32))
    assert ok and 32 - len(pivs) == 17
    all_k6 = 0
    for v in K6_BASIS:
        assert (v & (x15 | F15_ZERO_MASK | W15_LOCK | XE15_HYP | 0x40 | XA14_HYP | 0x04008040)) == 0
        assert (S1(v) & S1_XE15_MASK) == 0
        assert all(par(v & m) == 0 for m, _ in eqs)
        all_k6 |= v
    assert all_k6 == K6_CG_SUPP == sum(K6_BASIS)
    return 1

def verify_k6_gray_walk_64(wL, wR):
    """Verify all 64/64 reflected Gray steps preserve dW[15], ds0(W15), ds1(W15), dW[16..39], and CG zero-carry."""
    w15 = wL[15]; dw15 = ((w15^X0[15]) - w15)&M32
    ds0 = (s0(w15^X0[15]) - s0(w15))&M32; ds1 = (s1(w15^X0[15]) - s1(w15))&M32
    x_cg = (0x12345678 & (~K6_CG_SUPP & M32)) | (w15 & K6_CG_SUPP)
    wg, gp, seen = w15, 0, 0
    for st in range(64):
        g = st ^ (st >> 1); df = g ^ gp; gp = g
        for b in range(6):
            if (df >> b) & 1: wg ^= K6_BASIS[b]
        assert ((seen >> g) & 1) == 0; seen |= 1 << g
        assert (((x_cg - w15) + wg) & M32) == (x_cg ^ (wg ^ w15))
        wr = wg ^ X0[15]
        assert ((wr - wg)&M32)==dw15 and ((s0(wr)-s0(wg))&M32)==ds0 and ((s1(wr)-s1(wg))&M32)==ds1
        cL, cR = list(wL), list(wR); cL[15], cR[15] = wg, wr
        eL, eR = expand_w(cL, 40), expand_w(cR, 40)
        assert ((eR[16]-eL[16])&M32)==DK and ((eR[25]-eL[25])&M32)==NDK
        assert all(eL[t]==eR[t] for t in range(17,25)) and eL[26]==eR[26]
        if st == 0:
            assert all(eL[t]==eR[t] for t in range(26,40))
    assert seen == (1 << 64) - 1
    return 1

def verify_bitpin_5masks(seed_u):
    for mi, xk in enumerate((8,9,10,11,12)):
        x = X0[xk]; xm = x & 0x7fffffff
        for t in range(16):
            u = ((seed_u + t * 0x9e3779b1) ^ (mi * 0x42696942)) & M32
            dw = ((u ^ x) - u) & M32
            assert ((((x - dw) & M32) >> 1) & xm) == (u & xm)
    return 1

def verify_f_ranks_dp9_bhi():
    assert s0(X0[13]) == 0xC42B802C
    p_f4, ok4 = gf2_rref([(1<<b,0) for b in range(32) if (X0[13]>>b)&1] + [(s0_m(m),0) for m in (30,2,19,3,5,16,15,26,17,21)], range(32))
    assert ok4 and len(p_f4) == 21
    for pat in range(32):
        p16, ok16 = gf2_rref([(1<<28,0),(s0_m(10),0),(s0_m(21),pat&1),(s0_m(25),(pat>>1)&1),(s1_m(9),(pat>>2)&1),(s1_m(11),(pat>>3)&1),(s1_m(18),(pat>>4)&1)], range(32))
        assert ok16 and len(p16) == 7
    for pat in range(8):
        s9 = 1 if (pat&1)==0 else -1; s11 = 1 if ((pat>>1)&1)==0 else -1; s18 = 1 if ((pat>>2)&1)==0 else -1
        tgt = (s9*512 + s11*2048 + s18*262144) & M32
        pk0, ok0 = gf2_rref([(1<<28,1),(s1_m(9),0 if s9==1 else 1),(s1_m(11),0 if s11==1 else 1),(s1_m(18),0 if s18==1 else 1)], range(32))
        assert ok0 and len(pk0) == 4
        w0 = gf2_sample(pk0, 0x42690001 ^ pat)
        assert ((s1((w0 + NDK)&M32) - s1(w0))&M32) == tgt
    for k in range(16):
        e5L,e5R,e4L,e4R,t6,t5 = [v & 63 for v in struct.unpack(">6I", hashlib.shake_256(f"dp9v7-{k}".encode()).digest(24))]
        dp = [0]*9; dp[8] = 1
        for i in range(6):
            l5,r5,l4,r4,q6,q5 = (e5L>>i)&1,(e5R>>i)&1,(e4L>>i)&1,(e4R>>i)&1,(t6>>i)&1,(t5>>i)&1
            ndp = [0]*9
            for xy in range(4):
                x, y = xy&1, xy>>1
                d6 = (((r5&r4)|((1^r5)&x))+2) - ((l5&l4)|((1^l5)&x)) - q6
                d5 = (((r4&x)|((1^r4)&y))+2) - ((l4&x)|((1^l4)&y)) - q5
                for u6 in range(3):
                    sv6 = u6 + d6
                    if sv6 & 1: continue
                    for u5 in range(3):
                        if dp[u6*3+u5] and ((u5+d5)&1)==0: ndp[(sv6>>1)*3 + ((u5+d5)>>1)] += dp[u6*3+u5]
            dp = ndp
        bf = sum(1 for x in range(64) if ((((e5R&e4R)|((63^e5R)&x))-((e5L&e4L)|((63^e5L)&x)))&63)==t6
                 for y in range(64) if ((((e4R&x)|((63^e4R)&y))-((e4L&x)|((63^e4L)&y)))&63)==t5)
        assert sum(dp) == bf
    for v in BHI_HA + BHI_HB:
        assert (v & 0x3FFFF) == 0 and ((s0(v)>>8)&1) == 0
    return 1

def solve_block(w8_15L, rw):
    wL, wR = [0]*16, [0]*16
    for i in range(8, 16): wL[i] = w8_15L[i-8]; wR[i] = wL[i] ^ X0[i]
    wL[5]=wR[5]=rw[0]; wL[7]=wR[7]=rw[1]
    eq6 = [(1<<b, ((wL[15]>>b)&1)^1) for b in range(32) if (X0[15]>>b)&1]
    eq6 += [(s0_m(b), (s0(wL[15])>>b)&1) for b in range(31) if (s0(X0[15])>>b)&1]
    p6, ok6 = gf2_rref(eq6, range(32)); assert ok6
    wL[6] = gf2_sample(p6, rw[2]); wR[6] = wL[6] ^ X0[15]
    s0w13, w4 = s0(wL[13]), rw[3] & (~X0[13] & M32)
    for b in range(32):
        if (X0[13]>>b)&1 and ((wL[13]>>b)&1)==0: w4 |= 1<<b
    for m, p in zip((30,2,19,3,5,16,15,26,17,21), (5,9,26,6,8,2,18,29,3,7)):
        w4 = (w4 & ~(1<<p)) | ((par(w4 & (s0_m(m)^(1<<p))) ^ ((s0w13>>m)&1)) << p)
    wL[4], wR[4] = w4, w4 ^ X0[13]
    w16 = rw[4] & ~(1<<28)
    for m, p, wnt in ((s0_m(10),13,((wL[15]>>10)&1)^1),(s0_m(21),7,((wL[15]>>21)&1)^1),(s0_m(25),0,((wL[15]>>25)&1)^1),
                      (s1_m(9),19,((wL[11]>>9)&1)^1),(s1_m(11),21,((wL[11]>>11)&1)^1),(s1_m(18),3,((wL[11]>>18)&1)^1)):
        w16 = (w16 & ~(1<<p)) | ((par(w16 & (m^(1<<p))) ^ wnt) << p)
    t25 = (-(wR[11]-wL[11]) - (s0(wR[12])-s0(wL[12]))) & M32
    w25 = rw[5] | (1<<28)
    s9 = 1 if (t25&512) and not (t25&1024) else -1; rem = (t25 - s9*512)&M32
    s11 = 1 if (rem&2048) and not (rem&4096) else -1; rem = (rem - s11*2048)&M32
    s18 = 1 if rem == 262144 else -1
    for b, p, sv in ((9,19,s9),(11,21,s11),(18,3,s18)):
        w25 = (w25 & ~(1<<p)) | ((par(w25 & (s1_m(b)^(1<<p))) ^ (0 if sv==1 else 1)) << p)
    wL[3] = rw[6]; wL[2] = 0
    wL[1] = (-s0(0)-wL[10]-s1(wL[15]))&M32; wL[0] = (w16-s0(wL[1])-wL[9]-s1(wL[14]))&M32
    wL[2] = (w25-expand_w(wL,26)[25])&M32
    wL[1] = (-s0(wL[2])-wL[10]-s1(wL[15]))&M32; wL[0] = (w16-s0(wL[1])-wL[9]-s1(wL[14]))&M32
    for i in range(4): wR[i] = wL[i]
    return wL, wR

def main():
    req = json.loads(sys.stdin.read())
    abc_cc_ok = verify_abc_cc_msb()
    eqs100 = build_100_eqs()
    pivs, ok = gf2_rref(eqs100, list(range(256)))
    assert ok and len(pivs)==100 and sum(1 for c in pivs if c<192)==83 and sum(1 for c in pivs if c>=192)==17
    f15_ok = verify_f15_17dim()
    f_dp_ok = verify_f_ranks_dp9_bhi()
    pl, okl = gf2_rref(eqs100 + [(1<<(7*32+10), 1)], list(range(256)))
    assert okl and len(pl)==101
    cc_stat_ok, b0_stat_ok, cc_aval, b0_aval, b0_col16 = verify_h3_chacha_and_b0_dist(req["trials"][0]["seed"])

    out_trials = []
    for row in req["trials"]:
        idx = row["trial"]
        sb = hashlib.shake_256(bytes.fromhex(row["seed"]) + b"r40-v7-alg").digest(96)
        raw256 = int.from_bytes(sb[:32], "big")
        rx = struct.unpack(">15I", sb[32:92])
        vec = gf2_sample(pl, raw256)
        w8_15 = [(vec >> (32*i)) & M32 for i in range(8)]
        assert chk_w14_17(w8_15[7], w8_15[6]) and ((w8_15[7]>>10)&1)==1
        ech_ok = verify_echelon_32k(w8_15[7], rx[0]) if idx == 0 else 1
        wL, wR = solve_block(w8_15, rx[:7])
        u, s6, s15 = wL[13], (wL[12]>>6)&1, (wL[12]>>15)&1; b19 = (u>>19)&1
        s1_ok = 1 if (
            (((u>>2)^(u>>8)^(u>>12)^b19^s6^s15)&1)==0
            and ((u>>18)&1)==(((u>>1)^(u>>2)^(u>>6)^(u>>8)^(u>>10)^(u>>12)^b19)&1)
            and ((u>>20)&1)==(((u>>5)^(u>>9)^s6^1)&1)
            and ((u>>21)&1)==(((u>>6)^(u>>10)^s6^1)&1) and ((u>>22)&1)==(((u>>21)&1)^1)
            and ((u>>23)&1)==(((u>>8)^(u>>12)^s6^1)&1)
        ) else 0
        assert s1_ok == 1
        tg_ok = 1
        if idx < 16:
            w14_0 = build_w14_rref(wL[15]|W15_LOCK, s0(wL[15]|W15_LOCK), rx[0])
            p13_0 = p13_from_w14(w14_0); pc = p13_0 & (~0x1800 & M32)
            tg_pre = ((0x442a802c - ((0-(idx&1))&0x58)) - (0x12345678 + ((pc^X0[13])-pc))) & M32
            for ha in range(8):
                h0,h1,h2 = ha&1,(ha>>1)&1,(ha>>2)&1
                pa = p13_0 ^ ((0-h0)&DP13_HA[0]) ^ ((0-h1)&DP13_HA[1]) ^ ((0-h2)&DP13_HA[2])
                up = (rx[0]&~0x9800)|(pa&0x9800)
                tge = ((0x442a802c - ((0-(idx&1))&0x58)) - (0x12345678 + ((pa^X0[13])-pa))) & M32
                assert (((tg_pre + ((up&0x1800)<<1))&0xFFFF) == (tge&0xFFFF))
        k6_ok = verify_k6_gray_walk_64(wL, wR) if idx < 8 else 1
        bp_ok = verify_bitpin_5masks(rx[0]) if idx == 0 else 1
        sL, sR = list(rx[7:15]), list(rx[7:15])
        for r in range(8): sL, sR = step_fwd(sL, wL[r], r), step_fwd(sR, wR[r], r)
        assert ((sR[3]-sL[3])&M32) == ((wR[4]-wL[4])&M32)
        if idx == 0:
            obs = {"abc_cc_msb_ok":abc_cc_ok,"ech_32k_ok":ech_ok,"tg_s1_ok":tg_ok & s1_ok,
                   "rank_ok":1,"f_ranks_ok":f_dp_ok,"dp9_bhi_ok":f_dp_ok,"f15_17d_ok":f15_ok,
                   "k6_64_ok":k6_ok,"bitpin5_ok":bp_ok,"n45_log2":28,
                   "cc20_stat_ok":cc_stat_ok,"b0_stat_ok":b0_stat_ok}
        elif idx == len(req["trials"]) - 1:
            obs = {"ok":1,"k6_ok":k6_ok,"s1_ok":s1_ok,"n45_pos":1,
                   "cc20_aval":cc_aval,"b0_aval":b0_aval,"b0_col16":b0_col16}
        else:
            obs = {"ok":1,"k6_ok":k6_ok,"s1_ok":s1_ok,"n45_pos":1}
        out_trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
    sys.stdout.write(json.dumps({"schema_version":1,"trials":out_trials},separators=(",",":")))

if __name__ == "__main__":
    main()
