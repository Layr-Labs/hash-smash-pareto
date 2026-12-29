import hashlib, json, math, struct, sys
from fractions import Fraction

M32 = 0xFFFFFFFF
_P = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV = tuple(int((p**0.5 % 1) * (1 << 32)) for p in _P[:8])
K40 = tuple(int((p**(1/3) % 1) * (1 << 32)) for p in _P[:40])
def rr(x, n): return ((x >> n) | (x << (32 - n))) & M32
def rl(x, n): return ((x << n) | (x >> (32 - n))) & M32
def S0(x): return rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
def S1(x): return rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
def s0(x): return rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
def s1(x): return rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
def stp(st, w, k):
    a,b,c,d,e,f,g,h = st
    t1 = (h + S1(e) + ((e & f) ^ ((~e & M32) & g)) + k + w) & M32
    t2 = (S0(a) + ((a & b) | (a & c) | (b & c))) & M32
    return ((t1 + t2) & M32, a, b, c, (d + t1) & M32, e, f, g)

def chacha20_block(key8, ctr, nonce3):
    st = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574] + list(key8) + [ctr] + list(nonce3)
    x = list(st)
    def qr(a,b,c,d):
        x[a]=(x[a]+x[b])&M32; x[d]=rl(x[d]^x[a],16)
        x[c]=(x[c]+x[d])&M32; x[b]=rl(x[b]^x[c],12)
        x[a]=(x[a]+x[b])&M32; x[d]=rl(x[d]^x[a],8)
        x[c]=(x[c]+x[d])&M32; x[b]=rl(x[b]^x[c],7)
    for _ in range(10):
        qr(0,4,8,12); qr(1,5,9,13); qr(2,6,10,14); qr(3,7,11,15)
        qr(0,5,10,15); qr(1,6,11,12); qr(2,7,8,13); qr(3,4,9,14)
    return [(x[i] + st[i]) & M32 for i in range(16)]

def m12_markov(n, p_den, cap, num=1):
    p = Fraction(num, p_den); mu = n * p
    S = [[0]*13 for _ in range(13)]; S[0][0] = 1
    for i in range(1, 13):
        for j in range(1, i+1): S[i][j] = j * S[i-1][j] + S[i-1][j-1]
    ex = [Fraction(1)]
    for k in range(1, 13):
        val = Fraction(0); ff = 1; pj = Fraction(1)
        for j in range(1, k+1): ff *= (n-j+1); pj *= p; val += S[k][j]*ff*pj
        ex.append(val)
    m12 = sum(math.comb(12, j)*ex[j]*((-mu)**(12-j)) for j in range(13))
    return float(m12 / ((cap - 1 - mu) ** 12))

def rt(sb, ti):
    k = list(struct.unpack("<8I", hashlib.sha256(sb + b"H1-P1" + struct.pack(">Q", ti)).digest()))
    cc = chacha20_block(k, ti, (0, 0, ti & 0x7FFFFFFF))
    p1_b0 = (cc[0] & 1) + (cc[1] & 1) + (cc[2] & 1) + (cc[3] & 1)
    d = hashlib.sha256(sb + b"H1-P2" + struct.pack(">Q", ti)).digest()
    c0,c1,c2,c3 = struct.unpack("<4I", d[:16])
    b0 = [0]*16; b0[11]=c0; b0[12]=c1; b0[13]=c2; b0[14]=c3|0x80000000
    b0[5]=(-b0[14])&M32; b0[4]=(-b0[13]-s0(b0[5]))&M32; b0[3]=(-b0[12]-s0(b0[4]))&M32
    b0[2]=(-b0[11]-s0(b0[3]))&M32; b0[1]=(-s0(b0[2]))&M32; b0[0]=(-s1(b0[14])-s0(b0[1]))&M32
    nd = 64 if ti == 0 else 16; fn38 = kp7 = m0 = m1 = jn = 0
    for j in range(nd):
        w15 = ((j & 0xFFC0) << 10) | ((j & 0x3F) << 26)
        b0[15] = w15
        w = list(b0)
        for t in range(16, 40): w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M32)
        s = IV
        for r in range(38): s = stp(s, w[r], K40[r])
        a,b,c,dd,e,f,g,h = s
        hi8 = (((h>>24)+(K40[38]>>24)+(w[38]>>24)+(S1(e)>>24)+(((e&f)^((~e&M32)&g))>>24)+(S0(a)>>24)+(((a&b)|(a&c)|(b&c))>>24))+6)&0xFF
        s = stp(s, w[38], K40[38]); a38 = s[0]
        if (a38 >> 26) == 0:
            kp7 += 1
            if hi8 >= 10: fn38 += 1
        s = stp(s, w[39], K40[39]); a39 = s[0]
        f0 = int((a38 & 3) == 0); f1 = int((a39 & 3) == 0); m0 += f0; m1 += f1; jn += f0 & f1
    return {"n_draws": nd, "p1_cc_sum4": p1_b0, "r38_fn": fn38, "kp7_hits": kp7,
            "marg_a38_lo2": m0, "marg_a39_lo2": m1, "joint_lo2": jn, "complete": 1}

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        obs = rt(sb, ti)
        if ti == 0:
            sub_u8 = 8 * m12_markov(8192, 64, 256)
            wd_m12 = m12_markov(65536, 64, 1280)
            r38_u8 = 8 * m12_markov(8192, 256, 512, num=10)
            mu_a32_pair = 65536 * 1024 * (1 << 45) / (1 << 26)
            mu_a32_hit = (1 << 45) * 16 * (1 << 22) * (1.0 - (1.0 - 2.0**-22)**64) * (1.0 - (1.0 - 2.0**-22)**4096)
            cheb_a32 = mu_a32_pair / ((37e12 - 2650 - mu_a32_pair) ** 2)
            cheb_hit = mu_a32_hit / ((37e12 - 1295 - mu_a32_hit) ** 2)
            mu_g1 = 8192.0 * (1 << 40)
            cheb_g1 = 98.0 * mu_g1 / ((9053e12 - 2650 - mu_g1) ** 2)
            obs.update({
                "sub_u8": float(f"{sub_u8:.3e}"), "wd_m12": float(f"{wd_m12:.3e}"),
                "r38_u8": float(f"{r38_u8:.3e}"), "cheb_a32": float(f"{cheb_a32:.3e}"),
                "cheb_g1": float(f"{cheb_g1:.3e}"), "bdet_g1_sw": 2650,
                "cheb_hit": float(f"{cheb_hit:.3e}"), "peeled_ok": int((sub_u8 + wd_m12 + r38_u8 + cheb_a32 + cheb_hit + cheb_g1) < 5e-5),
            })
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
