import hashlib, json, struct, sys

M32 = 0xFFFFFFFF; B31 = 0x80000000
DW4_REF, DW13_REF, DW11, IMG6 = 0x8303c180, 0x7cfc3e80, 0xffe03000, 0xffe03000
DW15, DW14, DW10 = 0xeeffe000, 0x0a020000, 0x0c03b998
W16_REF, W15_L = 0xd758a53a, 0x95393ca9
X12, X13, DW12_BASE = 0x0e0ba674, 0x85045e80, 0x01f59e2c
TGT12 = (-DW11 - IMG6) & M32

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def ds0(w, d): return (s0((w + d) & M32) - s0(w)) & M32
def ds1(w, d): return (s1((w + d) & M32) - s1(w)) & M32
def s0_T(b): return (((b << 7) | (b >> 25)) ^ ((b << 18) | (b >> 14)) ^ (b << 3)) & M32
def cc(d, x): c = d ^ x; return ((c & 1) == 0) and ((((c >> 1) ^ d) & ((~x) & 0x7FFFFFFF)) == 0)
def par(x): return x.bit_count() & 1

def gf_build(d, x, tgt):
    y = s0(x)
    if not cc(d, x) or not cc(tgt, y): return None
    r = [0]*32; pv = 0; rhs = 0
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
        if (x & bit) and not add(bit, 1 if ((cx >> 1) & bit) else 0): return None
        if (y & bit) and not add(s0_T(bit), 1 if ((cy >> 1) & bit) else 0): return None
    return r, pv, rhs

def gf_solve(r, pv, rhs, fb):
    x = fb & (~pv & M32)
    for i in range(32):
        bm = 1 << i
        if (pv & bm) and ((((rhs & bm) != 0) ^ par(r[i] & x)) != 0): x |= bm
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
def s7_rx(p): return 0x4080 ^ ((p&1)*0x1e28) ^ (((p>>1)&1)*0x44008) ^ (((p>>2)&1)*0xa0) ^ (((p>>5)&1)*0x80)

def check_cube64x512():
    d12_0 = (s7_rc(0) - DW4_REF) & M32
    ref_pv, ref_rhs = gf_build(DW13_REF, X13, (-d12_0) & M32)[1:]
    p_ok = d4_ok = rx_ok = lo9_ok = 0; d9s = set(); d13s = set(); d12s = set()
    for t in range(512): d12s.add((s7_rc(t) - DW4_REF) & M32)
    for p in range(64):
        d9, d13, w14, rx = s7_d9(p), s7_d13(p), s7_w14(p), s7_rx(p)
        d4 = (-d13) & M32
        d9s.add(d9); d13s.add(d13)
        if ((ds0(w14, DW14) + d13) & M32) == 0 and ((ds1(w14, DW14) + d9) & M32) == B31: p_ok += 1
        if (w14 & 0x1ff) == 0x1ea and (d13 & 0xff) == 0x80: lo9_ok += 1
        g13 = gf_build(d13, X13, (-d12_0) & M32)
        if g13 and g13[1] == ref_pv and (g13[2] ^ ref_rhs) == rx: rx_ok += 1
        g4 = gf_build(d4, X13, (-d12_0) & M32)
        if g4 and (32 - g4[1].bit_count()) == 13 and ((d4 + d13) & M32) == 0: d4_ok += 1
    return {"nd9": len(d9s), "nd13": len(d13s), "nd12": len(d12s), "k_tot": 64*len(d12s),
            "p_f14_ok": p_ok, "lo9_ok": lo9_ok, "rx_ok": rx_ok, "d4_ok": d4_ok,
            "has_3ffd843f": int(0x3ffd843f in d9s), "has_4001843f": int(0x4001843f in d9s),
            "complete": 1}

def exp40_trial(sb, ti):
    h = hashlib.sha256(sb + b"S7-64x512" + struct.pack(">Q", ti)).digest()
    p = h[0] & 63; t = struct.unpack_from("<H", h, 1)[0] & 511
    d9, d13, w14 = s7_d9(p), s7_d13(p), s7_w14(p); d4 = (-d13) & M32
    d12 = (s7_rc(t) - DW4_REF) & M32
    g12 = gf_build(d12, X12, TGT12); g13 = gf_build(d13, X13, (-d12) & M32); g4 = gf_build(d4, X13, (-d12) & M32)
    ok = bad = 0
    for j in range(4):
        fb = struct.unpack_from("<I", h, 4 + 4*j)[0]
        w12 = gf_solve(*g12, fb); w13 = gf_solve(*g13, fb ^ 0x42690001); w4 = gf_solve(*g4, fb ^ 0x69420002)
        ml = [0]*40
        ml[1]=0x11111111; ml[2]=0x22222222; ml[3]=0x33333333; ml[4]=w4; ml[5]=0x55555555
        ml[12]=w12; ml[13]=w13; ml[14]=w14; ml[15]=W15_L
        ml[0] = (W16_REF - s1(ml[14]) - ml[9] - s0(ml[1])) & M32
        mr = list(ml)
        mr[4]=(mr[4]+d4)&M32; mr[9]=(mr[9]+d9)&M32; mr[10]=(mr[10]+DW10)&M32; mr[11]=(mr[11]+DW11)&M32
        mr[12]=(mr[12]+d12)&M32; mr[13]=(mr[13]+d13)&M32; mr[14]=(mr[14]+DW14)&M32; mr[15]=(mr[15]+DW15)&M32
        for r in range(16, 21):
            ml[r] = (s1(ml[r-2]) + ml[r-7] + s0(ml[r-15]) + ml[r-16]) & M32
            mr[r] = (s1(mr[r-2]) + mr[r-7] + s0(mr[r-15]) + mr[r-16]) & M32
        if ((mr[16]-ml[16])&M32)==B31 and mr[17]==ml[17] and mr[18]==ml[18] and mr[19]==ml[19] and mr[20]==ml[20] and ((ds0(w12,d12)+DW11+IMG6)&M32)==0:
            ok += 1
        else: bad += 1
    return {"pair_p": p, "twin_t": t, "exp40_ok": ok, "exp40_bad": bad, "complete": 1}

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        if ti == 0:
            obs = check_cube64x512(); p0 = exp40_trial(sb, 0)
            obs["exp40_ok"] = p0["exp40_ok"]; obs["exp40_bad"] = p0["exp40_bad"]
        else: obs = exp40_trial(sb, ti)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
