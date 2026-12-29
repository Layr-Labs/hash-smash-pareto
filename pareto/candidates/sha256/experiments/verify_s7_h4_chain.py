import hashlib, json, struct, sys

M32 = 0xFFFFFFFF; B31 = 0x80000000
DW4_REF, DW11, IMG6, IMG7 = 0x8303c180, 0xffe03000, 0xffe03000, 0xffdfb000
DW15, DW14, DW10, W16_REF, W15_L = 0xeeffe000, 0x0a020000, 0x0c03b998, 0xdaf283a8, 0x95393ca9
X12, X13, F12_VM = 0x0e0ba674, 0x85045e80, 0x0e0ba674
TGT12 = (-DW11 - IMG6) & M32

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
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

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"H4-CHAIN" + struct.pack(">Q", ti)).digest()
        p = h[0] & 63; t = struct.unpack_from("<H", h, 1)[0] & 511; fb = struct.unpack_from("<I", h, 4)[0]
        d9, d13, w14 = s7_d9(p), s7_d13(p), s7_w14(p); d4 = (-d13) & M32; d12 = (s7_rc(t) - DW4_REF) & M32
        w12 = gf_solve(*gf_build(d12, X12, TGT12), fb)
        w13 = gf_solve(*gf_build(d13, X13, (-d12) & M32), fb ^ 0x42690001)
        w4 = gf_solve(*gf_build(d4, X13, (-d12) & M32), fb ^ 0x69420002)
        f14_ok = int(((ds0(w14, DW14) + d13) & M32) == 0 and ((ds1(w14, DW14) + d9) & M32) == B31)
        f13_ok = int(((ds0(w13, d13) + d12) & M32) == 0 and ((ds0(w4, d4) + d12) & M32) == 0)
        f12_ok = int(((ds0(w12, d12) + DW11) & M32) in ((-IMG6) & M32, (-IMG7) & M32))
        obs = {"pair_p": p, "twin_t": t, "f14_ok": f14_ok, "f13_ok": f13_ok, "f12_ok": f12_ok,
               "bw_pop": F12_VM.bit_count(), "h4_chain_ok": int(f14_ok and f13_ok and f12_ok), "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
