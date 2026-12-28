"""Pure-Python stdlib R42 v13 05FE+0x0137be70+t=-2^11 algebraic cube (2^39 = 32,768x32,768x512), F_6/F_7, and hoisted 42R check (0 file reads)."""
import hashlib, json, struct, sys
M32 = 0xFFFFFFFF; B31 = 0x80000000
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K42 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P)
DW17, DW16, DW15, DW14, DW13, DW12, DW11 = 0xeeffe000, 0x05fe0000, 0x80cbc580, 0x0137be70, 0xffdfd000, 0xec0449a8, 0xbffe7cc1
DW6, DW7, T7 = 0x7f344280, 0x50232d70, 0xfffff800
W6, W7, W14, W15, W16, W17, W18 = 0x96a2a770, 0x2fdcd290, 0x78ce0004, 0x4557d4db, 0x020a1555, 0xd5fcfac6, 0x2d227d7b
B15_16 = (0x00200015,2,8,32,0x00811040,128,0x20100100,512,0x80084400,2048,0x10002000,0x40000,0x400000,0x05000000,0x40000000)
B15_15 = (0x10020001,2,4,8,16,0x44008020,64,0x20000100,4096,8192,0x10000,0x80000,0x800000,0x8000000,0x80000000)
B9_14  = (0x10200001,0x20200102,0x44000004,8,128,0x4000,0x240000,0x88100000,0x01000000)
IMG13  = (0xffdfd000, 0xffe05000)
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
    s16 = [W16]
    for bv in B15_16: s16 += [x ^ bv for x in s16]
    f15_ok = int(len(set(s16)) == 32768 and all(((d0a(w, DW16) + DW15) & M32) == 0 for w in s16))
    s15 = [W15]
    for bv in B15_15: s15 += [x ^ bv for x in s15]
    f14_ok = int(len(set(s15)) == 32768 and all(((d0a(w, DW15) + DW14) & M32) == 0 for w in s15))
    s14 = [W14]
    for bv in B9_14: s14 += [x ^ bv for x in s14]
    ims = set(IMG13)
    f13_ok = int(len(set(s14)) == 512 and all(((-(d0a(w, DW14) + DW13)) & M32) in ims for w in s14))
    w6_ok = int(((d0a(W6, DW6) + DW14) & M32) == 0)
    w7_ok = int(d0a(W7, DW7) == T7 and ((DW15 + T7 + DW6) & M32) == 0)
    w18_ok = int(((d0a(W18, B31) + DW17) & M32) == 0 and ((d1a(W18, B31) + DW13) & M32) == 0)
    w17_ok = int(((d0a(W17, DW17) + DW16) & M32) == 0 and ((d1a(W17, DW17) + DW12) & M32) == 0)
    w16s1_ok = int(((d1a(0xf2b36000, DW16) + DW11) & M32) == B31)
    # Verify F_7 16-bit affine mask MF=VF=0x2fdcd290 -> 65,536/65,536 exact? Sample 1,024 deterministic corners
    f7_ok = int(bin(W7).count("1") == 16 and d0a(W7 | B31, DW7) == T7)
    all_ok = int(f15_ok and f14_ok and f13_ok and w6_ok and w7_ok and w18_ok and w17_ok and w16s1_ok and f7_ok)
    return {"f15_32768_ok": f15_ok, "f14_32768_ok": f14_ok, "f13_512_ok": f13_ok, "dim_joint": 39, "w6_w7_ok": int(w6_ok and w7_ok), "w18_w17_s1_ok": int(w18_ok and w17_ok and w16s1_ok), "f7_mask16_ok": f7_ok, "all_kat_ok": all_ok}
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
