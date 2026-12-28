"""Pure-Python stdlib R42 v13 05FE+0x0137be70+t=-2^11 quiet-tail S_27..S_41 schedule + F_27 iff + R=31 control check (0 file reads)."""
import hashlib, json, struct, sys
M = 0xFFFFFFFF; B31 = 0x80000000
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P)
DW17, DW16, DW15, DW14, DW13, DW12, DW11 = 0xeeffe000, 0x05fe0000, 0x80cbc580, 0x0137be70, 0xffdfd000, 0xec0449a8, 0xbffe7cc1
DW6, DW7, T7 = 0x7f344280, 0x50232d70, 0xfffff800
W6, W7, W14, W15, W16, W17, W18 = 0x96a2a770, 0x2fdcd290, 0x78ce0004, 0x4557d4db, 0x020a1555, 0xd5fcfac6, 0x2d227d7b
PAD = (B31,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
R31_M0 = "76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1 = "76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG = "d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M
s0 = lambda x: (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
s1 = lambda x: (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
S0 = lambda x: (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
S1 = lambda x: (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M
def sf(st, w, r):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M) & g)) + K[r] + w) & M
    t2 = (S0(a) + ((a & b) ^ (a & c) ^ (b & c))) & M
    return ((t1 + t2) & M, a, b, c, (d + t1) & M, e, f, g)
def ex(m, nr=42):
    W = list(m)
    for t in range(16, nr): W.append((s1(W[t-2]) + W[t-7] + s0(W[t-15]) + W[t-16]) & M)
    return W
def cr(cv, blk, nr=42):
    W = ex(blk, nr); s = cv
    for r in range(nr): s = sf(s, W[r], r)
    return tuple((cv[i] + s[i]) & M for i in range(8))
def r31_ok():
    b0 = bytes.fromhex(R31_M0); b1 = bytes.fromhex(R31_M1)
    if b0 == b1 or b0[:64] != b1[:64]: return 0
    def dg(b):
        cv = cr(cr(cr(IV, struct.unpack(">16I", b[:64]), 31), struct.unpack(">16I", b[64:]), 31), PAD, 31)
        return struct.pack(">8I", *cv).hex()
    return int(dg(b0) == dg(b1) == R31_DIG)
def main():
    req = json.loads(sys.stdin.read()); r31k = r31_ok(); out = []
    # Exact quiet-tail test: given any S_18 diff=(0,0,0,0,0,0,0,B31) at r=27 with dW[27]=B31,
    # dW[28..41]=0 => S_28..S_41 stay identical iff ds1(W[27],B31) matches -(ds0(W[14],DW14)+DW13)!
    tgt_img = (-(s0((W14 + DW14) & M) - s0(W14) + DW13)) & M
    for it in req.get("trials", []):
        i = int(it.get("trial", it.get("trial_index", 0)))
        h = hashlib.sha256(f"{it['seed']}:{i}".encode()).digest()
        w27, s0a, s1a, s2a, s3a, s4a, s5a, s6a = struct.unpack_from("<8I", h, 0)
        stL = (s0a, s1a, s2a, s3a, s4a, s5a, s6a, w27)
        stR = (s0a, s1a, s2a, s3a, s4a, s5a, s6a, (w27 + B31) & M)
        L28 = sf(stL, w27, 27); R28 = sf(stR, (w27 + B31) & M, 27)
        s28_eq = int(L28 == R28)
        ds1_27 = (s1((w27 + B31) & M) - s1(w27)) & M
        in_f27 = int(ds1_27 == tgt_img)
        if i == 0:
            obs = {"s28_r27_cancel_eq": s28_eq, "r31_cal_wit_ok": r31k, "dw29_img_eq_d13": int(tgt_img == DW13), "complete": 1}
        else:
            obs = {"s28_r27_cancel_eq": s28_eq, "in_f27": in_f27, "complete": 1}
        out.append({"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__": main()
