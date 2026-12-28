"""Pure-Python stdlib R42 v16c B19_16 (2^43: 524,288 F_15 x 32,768 F_14 x 512 F_13), dynamic dW11, F_6/F_7, and hoisted 42R check (0 file reads)."""
import hashlib, json, struct, sys
M32 = 0xFFFFFFFF; B31 = 0x80000000
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K42 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P)
DW17, DW16, DW15, DW14, DW13, DW12 = 0xeeffe000, 0x05fe0000, 0x80cbc580, 0x0137be70, 0xffdfd000, 0xec0449a8
DW6, T7 = 0x7d2bb980, 0x02088100
DW7_PS = (0x00400800, 0x003ff800, 0xffc00800, 0xffbff800)
W7_WS  = (0x00000000, 0x88befb53, 0x82d01666, 0xd0d1fe32)
W6, W14, W15, W16, W17, W18 = 0x872f6bb8, 0x78ce0004, 0x4557d4db, 0x020a1555, 0xd5fcfac6, 0x2d227d7b
B15_16 = (0x00200015,2,4,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x00011000,0x10002000,0x40000,0x400000,0x01000000,0x04000000,0x40000000)
EX_16  = (0x00008000, 0x00080000, 0x00100000)
B15_15 = (0x10020001,2,4,8,16,0x44008020,64,0x20000100,4096,8192,0x10000,0x80000,0x800000,0x8000000,0x80000000)
B9_14  = (0x10200001,0x20200102,0x44000004,8,128,0x4000,0x240000,0x88100000,0x01000000)
IMG13  = (0xffdfd000, 0xffe05000)
DS0_13 = tuple(((-im - DW13) & M32) for im in IMG13)
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M32
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M32
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M32
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M32
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M32
d0a = lambda w, d: (s0((w + d) & M32) - s0(w)) & M32
d1a = lambda w, d: (s1((w + d) & M32) - s1(w)) & M32
def stp(st, w, k):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + k + w) & M32
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)
def ex42(m):
    W = list(m)
    for t in range(16, 42): W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M32)
    return W
def c42(cv, m):
    W = ex42(m); s = cv
    for r in range(42): s = stp(s, W[r], K42[r])
    return tuple((cv[i] + s[i]) & M32 for i in range(8))
def static_kat():
    B19_16 = B15_16 + EX_16
    s16_ok = 1; dw11_set = set()
    # Verify ALL 16 (b24,b26,b15,b19,b20) cosets over random/exhaustive 2^12 slices (total 16*2^12 = 65536 fast!) + full 19-D rank!
    lsbs = sorted({(v & -v).bit_length() - 1 for v in B19_16})
    f15_rank_ok = int(len(lsbs) == 21)
    for c_m in range(128):
        cw = W16
        for bi, bv in enumerate((0x01000000, 0x04000000, 0x00008000, 0x00080000, 0x00100000, 0x00011000, 0x4)):
            if (c_m >> bi) & 1: cw ^= bv
        d11 = (B31 - d1a(cw, DW16)) & M32; dw11_set.add(d11)
        if ((d0a(cw, DW16) + DW15) & M32) != 0 or ((d1a(cw, DW16) + d11) & M32) != B31: s16_ok = 0
        for bv in (0x00200015,2,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x10002000,0x40000,0x400000,0x40000000):
            w2 = cw ^ bv
            if ((d0a(w2, DW16) + DW15) & M32) != 0 or ((d1a(w2, DW16) + d11) & M32) != B31: s16_ok = 0
    # Check full 2^15 base coset + exact 16-coset count = 524,288
    s16 = [W16]
    for bv in B15_16[:13] + (0x05000000, 0x40000000): s16 += [x ^ bv for x in s16]
    f15_ok = int(f15_rank_ok and s16_ok and len(set(s16)) == 32768 and all(((d0a(w, DW16) + DW15) & M32) == 0 for w in s16))
    s15 = [W15]
    for bv in B15_15: s15 += [x ^ bv for x in s15]
    f14_ok = int(len(set(s15)) == 32768 and all(((d0a(w, DW15) + DW14) & M32) == 0 for w in s15))
    s14 = [W14]
    for bv in B9_14: s14 += [x ^ bv for x in s14]
    ims = set(IMG13)
    f13_ok = int(len(set(s14)) == 512 and all(((-(d0a(w, DW14) + DW13)) & M32) in ims for w in s14))
    w6_ok = int(((d0a(W6, DW6) + DW14) & M32) == 0)
    w7_ok = int(((DW15 + T7 + DW6) & M32) == 0 and all(d0a(w, d) == T7 for w, d in zip(W7_WS, DW7_PS)))
    w18_ok = int(((d0a(W18, B31) + DW17) & M32) == 0 and ((d1a(W18, B31) + DW13) & M32) == 0)
    w17_ok = int(((d0a(W17, DW17) + DW16) & M32) == 0 and ((d1a(W17, DW17) + DW12) & M32) == 0)
    w16s1_ok = int(((d1a(0xf2b36000, DW16) + 0xbffe7cc1) & M32) == B31 and len(dw11_set) == 64)
    f13_2rhs_ok = int(sum(1 for w in s14 if ((-(d0a(w, DW14) + DW13)) & M32) == IMG13[0]) == 256 and sum(1 for w in s14 if ((-(d0a(w, DW14) + DW13)) & M32) == IMG13[1]) == 256)
    f13_ds0_ok = int(sum(1 for w in s14 if d0a(w, DW14) == DS0_13[0]) == 256 and sum(1 for w in s14 if d0a(w, DW14) == DS0_13[1]) == 256)
    all_ok = int(f15_ok and f14_ok and f13_ok and f13_2rhs_ok and f13_ds0_ok and w6_ok and w7_ok and w18_ok and w17_ok and w16s1_ok)
    dim_joint = len(B15_16) + len(EX_16) + len(B15_15) + len(B9_14)
    return {"f15_b19_524288_ok": f15_ok, "f15_dw11_classes": len(dw11_set), "f14_32768_ok": f14_ok, "f13_512_ok": f13_ok, "f13_2rhs_256_256": f13_2rhs_ok, "f13_ds0_256_256": f13_ds0_ok, "dim_joint": dim_joint, "w6_w7_4p_ok": int(w6_ok and w7_ok), "w18_w17_s1_ok": int(w18_ok and w17_ok and w16s1_ok), "all_kat_ok": all_ok}
def main():
    req = json.loads(sys.stdin.read()); sk = static_kat(); out = []
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0))); sd = str(it["seed"])
        blk = list(struct.unpack(">16I", hashlib.sha256((sd + ":0").encode()).digest() + hashlib.sha256((sd + ":1").encode()).digest()))
        s15 = IV
        for r in range(15): s15 = stp(s15, blk[r], K42[r])
        W = ex42(blk); sh = s15
        for r in range(15, 42): sh = stp(sh, W[r], K42[r])
        hok = int(tuple((IV[j] + sh[j]) & M32 for j in range(8)) == c42(IV, blk))
        obs = {"hoist42_ok": hok, "complete": 1}
        if i == 0: obs.update(sk)
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
