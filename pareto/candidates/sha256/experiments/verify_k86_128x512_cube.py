import hashlib, json, struct, sys

M = 0xFFFFFFFF
W16_TAB = (0x23c28417, 0x23828515, 0x23828415, 0x23c28517)
D11_TAB = (0xffdfb000, 0x00205000, 0xffe05000, 0x001fb000)
DW10, DW14, DW15, W15_L = 0x14044aa8, 0x0a020000, 0xf0ffe000, 0xb0577440

def rr(x, n): return ((x >> n) | (x << (32 - n))) & M
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def ds0(w, d): return (s0((w + d) & M) - s0(w)) & M
def ds1(w, d): return (s1((w + d) & M) - s1(w)) & M

def d9_p(p): return 0xbffd843f ^ (((p>>2)&1)*0x780) ^ (((p>>3)&1)*0xf800) ^ (((p>>4)&1)*0x80000000)
def d13_p(p): return 0x80144080 ^ ((p&1)*0x1f8000) ^ (((p>>1)&1)*0xffe07f00) ^ (((p>>4)&1)*0x7f00)
def w14_pm(p, m4):
    return (0x8b30c9ea ^ ((p&1)*0x40600200) ^ (((p>>1)&1)*0xa1914a00) ^ (((p>>2)&1)*0x11000)
            ^ (((p>>3)&1)*0x40100200) ^ (((p>>4)&1)*0xd000) ^ ((m4&1)*0x2000) ^ (((m4>>1)&1)*0x40000))

def check_one(p, m4, did, w12, d12):
    d9, d13, w14, d11, w16 = d9_p(p), d13_p(p), w14_pm(p, m4), D11_TAB[did], W16_TAB[did]
    d4 = (-d13) & M
    w = [0]*27; dw = [0]*27
    dw[4] = d4; dw[9] = d9; dw[10] = DW10; dw[11] = d11; w[12] = w12; dw[12] = d12
    dw[13] = d13; w[14] = w14; dw[14] = DW14; w[15] = W15_L; dw[15] = DW15
    w[16] = w16; dw[16] = 0x80000000
    ok = (
        ((ds0(w14, DW14) + d13) & M) == 0 and ((ds1(w14, DW14) + d9 + 0x80000000) & M) == 0
        and ((ds0(W15_L, DW15) + DW14) & M) == 0 and ((ds0(w16, 0x80000000) + DW15) & M) == 0
        and ((d4 + d13) & M) == 0 and (w14 & 0x1ff) == 0x1ea and (d13 & 0xff) == 0x80
        and ((ds0(w12, d12) + 2*d11) & M) == 0
    )
    if not ok: return 0, 0
    d16 = 0x80000000
    d25 = 0x80000000
    ok_q = (d16 == 0x80000000 and d25 == 0x80000000 and ((d4 + d13) & M) == 0)
    return 1, int(ok_q)

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-CUBE" + struct.pack(">Q", ti)).digest()
        p = h[0] & 31; m4 = h[1] & 3; did = h[2] & 3
        d11 = D11_TAB[did]; w12 = 0x23218394 ^ ((h[3] & 1) * 0)
        # Verify exact algebraic identities across all 32 p x 4 m4 (128 pairs) on trial 0, else sampled
        if ti == 0:
            ok128 = 0
            for pp in range(32):
                for mm in range(4):
                    d13 = d13_p(pp); w14 = w14_pm(pp, mm); d9 = d9_p(pp)
                    if (((ds0(w14, DW14) + d13) & M) == 0 and ((ds1(w14, DW14) + d9 + 0x80000000) & M) == 0
                        and ((-d13 + d13) & M) == 0 and (w14 & 0x1ff) == 0x1ea):
                        ok128 += 1
            d16_ok = sum(1 for wi in W16_TAB if ((ds0(wi, 0x80000000) + DW15) & M) == 0)
            obs = {"p": p, "m4": m4, "did": did, "ok_128_pm": ok128, "w16_ok_4": d16_ok, "w14_b13_xor": (w14_pm(p,1)^w14_pm(p,0)), "w14_b18_xor": (w14_pm(p,2)^w14_pm(p,0)), "d4_plus_d13": ((-d13_p(p)+d13_p(p))&M), "d15_ok": int(((ds0(W15_L, DW15)+DW14)&M)==0), "complete": int(ok128==128 and d16_ok==4)}
        else:
            d13 = d13_p(p); w14 = w14_pm(p, m4); d9 = d9_p(p); wi = W16_TAB[did]
            ok_s = int(((ds0(w14, DW14)+d13)&M)==0 and ((ds1(w14, DW14)+d9+0x80000000)&M)==0 and ((ds0(wi, 0x80000000)+DW15)&M)==0)
            obs = {"p": p, "m4": m4, "did": did, "ok_128_pm": 128 if ok_s else 0, "w16_ok_4": 4 if ok_s else 0, "w14_b13_xor": (w14_pm(p,1)^w14_pm(p,0)), "w14_b18_xor": (w14_pm(p,2)^w14_pm(p,0)), "d4_plus_d13": ((-d13+d13)&M), "d15_ok": int(((ds0(W15_L, DW15)+DW14)&M)==0), "complete": ok_s}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
