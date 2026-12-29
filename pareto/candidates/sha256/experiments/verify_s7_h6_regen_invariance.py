import hashlib, json, struct, sys

M32 = 0xFFFFFFFF; B31 = 0x80000000
DW4_REF, DW11, IMG6, IMG7 = 0x8303c180, 0xffe03000, 0xffe03000, 0xffdfb000
DW15, DW14, DW10 = 0xeeffe000, 0x0a020000, 0x0c03b998
W16_REF, W15_L, X12, X13 = 0xdaf283a8, 0x95393ca9, 0x0e0ba674, 0x85045e80
TGT12 = (-DW11 - IMG6) & M32
EXP_DW16_22 = (B31, 0, 0, 0, 0, DW14, DW15)
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K40 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P[:40])

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def S0(x): return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
def S1(x): return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
def ds0(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def ds1(w, d): return (s1((w + d) & M32) - s1(w)) & M32
def s0_T(b): return (((b << 7) | (b >> 25)) ^ ((b << 18) | (b >> 14)) ^ (b << 3)) & M32
def gf_build(d, x, tgt):
    y = s0(x); r = [0]*32; pv = 0; rhs = 0
    def add(m, v):
        nonlocal pv, rhs
        vm = (-v) & M32
        for i in range(31, -1, -1):
            bm = 1 << i
            if m & bm:
                if pv & bm: m ^= r[i]; vm ^= (M32 if (rhs & bm) else 0)
                else: r[i] = m; pv |= bm; rhs |= (vm & bm); return True
        return vm == 0
    cx = d ^ x; cy = tgt ^ y
    for b in range(31):
        bit = 1 << b
        if x & bit: add(bit, 1 if ((cx >> 1) & bit) else 0)
        if y & bit: add(s0_T(bit), 1 if ((cy >> 1) & bit) else 0)
    return r, pv, rhs
def gf_solve(r, pv, rhs, fb):
    x = fb & (~pv & M32)
    for i in range(32):
        bm = 1 << i
        if (pv & bm) and ((((rhs & bm) != 0) ^ ((r[i] & x).bit_count() & 1)) != 0): x |= bm
    return x
def s7_rc(t):
    t0,t1,t2,t3,t4,t5,t6,t7,t8 = [(t >> i) & 1 for i in range(9)]
    p78 = t7 | t8
    return ((1<<2)|(t0<<3)|((t0^1)<<4)|(t0<<5)|((t1^1)<<6)|(t1<<7)|(3<<8)
            |((t2^1)*0x1C00)|(t2<<13)|(t3<<14)|((t4^1)<<16)|(t4<<17)|(t5<<18)|(1<<19)
            |((t6^1)*0xF00000)|(t6<<24)|((t7^1)<<26)|((t7^t8^1)<<27)|((p78^1)*0x70000000)|(p78<<31))
def s7_d9(p): return 0x3ffd7bbf ^ (((p>>3)&1)*0x780) ^ (((p>>4)&1)*0xf800) ^ (((p>>5)&1)*0x80000000)
def s7_d13(p): return 0x7cfbbd80 ^ ((p&1)*0x7c00) ^ (((p>>1)&1)*0x01ff8000) ^ (((p>>2)&1)*0xfe000300) ^ (((p>>5)&1)*0x300)
def s7_w14(p): return 0x2a9c75ea ^ ((p&1)*0x1000) ^ (((p>>1)&1)*0x61f11000) ^ (((p>>2)&1)*0x80004800) ^ (((p>>3)&1)*0x11000) ^ (((p>>4)&1)*0x40100200) ^ (((p>>5)&1)*0xc000)

def stp(st, w, k):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + k + w) & M32
    t2 = (S0(a) + ((a & b) | (a & c) | (b & c))) & M32
    return ((t1+t2)&M32, a, b, c, (d+t1)&M32, e, f, g)

def gen_and_check(p, t, fb, ref_d17):
    d9, d13, w14 = s7_d9(p), s7_d13(p), s7_w14(p); d4 = (-d13) & M32
    d12 = (s7_rc(t) - DW4_REF) & M32
    w12 = gf_solve(*gf_build(d12, X12, TGT12), fb)
    w13 = gf_solve(*gf_build(d13, X13, (-d12)&M32), fb ^ 0x42690001)
    w4 = gf_solve(*gf_build(d4, X13, (-d12)&M32), fb ^ 0x69420002)
    ml = [0]*23
    ml[1]=0x11111111; ml[2]=0x22222222; ml[3]=0x33333333; ml[4]=w4; ml[5]=0x55555555
    ml[12]=w12; ml[13]=w13; ml[14]=w14; ml[15]=W15_L
    ml[0] = (W16_REF - s1(ml[14]) - ml[9] - s0(ml[1])) & M32
    mr = list(ml)
    mr[4]=(mr[4]+d4)&M32; mr[9]=(mr[9]+d9)&M32; mr[10]=(mr[10]+DW10)&M32; mr[11]=(mr[11]+DW11)&M32
    mr[12]=(mr[12]+d12)&M32; mr[13]=(mr[13]+d13)&M32; mr[14]=(mr[14]+DW14)&M32; mr[15]=(mr[15]+DW15)&M32
    for r in range(16, 23):
        ml[r] = (s1(ml[r-2]) + ml[r-7] + s0(ml[r-15]) + ml[r-16]) & M32
        mr[r] = (s1(mr[r-2]) + mr[r-7] + s0(mr[r-15]) + mr[r-16]) & M32
    dw16_22 = tuple((mr[r] - ml[r]) & M32 for r in range(16, 23))
    sl = sr = IV
    sl = stp(sl, ml[16], K40[16]); sr = stp(sr, mr[16], K40[16])
    d17 = tuple((sr[i] - sl[i]) & M32 for i in range(8))
    w16_ds_ok = int(ds0(ml[16], B31) == ((-DW15) & M32) and ds1(ml[16], B31) == ((-DW11) & M32))
    f12_img_ok = int(((ds0(w12, d12) + DW11) & M32) in ((-IMG6) & M32, (-IMG7) & M32))
    return d17, {
        "pair_p": p, "twin_t": t, "dw16_22_ok": int(dw16_22 == EXP_DW16_22),
        "w16_ds_ok": w16_ds_ok, "d4_neg_d13": int(((d4 + d13) & M32) == 0),
        "lo9_ok": int((w14 & 0x1ff) == 0x1ea), "f12_img_ok": f12_img_ok,
        "ds17_inv_ok": int(ref_d17 is None or d17 == ref_d17), "complete": 1,
    }

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    ref_d17, _ = gen_and_check(0, 0, 0, None)
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"H6-REGEN" + struct.pack(">Q", ti)).digest()
        p = h[0] & 63; t = struct.unpack_from("<H", h, 1)[0] & 511
        fb = struct.unpack_from("<I", h, 4)[0]
        _, obs = gen_and_check(p, t, fb, ref_d17)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
