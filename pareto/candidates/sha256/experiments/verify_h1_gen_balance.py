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
def comp40(m):
    w = list(m)
    for i in range(16, 40): w.append((s1(w[i-2]) + w[i-7] + s0(w[i-15]) + w[i-16]) & M32)
    s = IV
    for r in range(40): s = stp(s, w[r], K40[r])
    return tuple((IV[i] + s[i]) & M32 for i in range(8))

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

def m12_markov(n, p_den, cap):
    p = Fraction(1, p_den); mu = n * p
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
    # P1 generator (c3 MSB=0): ChaCha20-CTR
    k = list(struct.unpack("<8I", hashlib.sha256(sb + b"H1-P1" + struct.pack(">Q", ti)).digest()))
    cc = chacha20_block(k, ti, (0, 0, ti & 0x7FFFFFFF))
    p1_b0 = (cc[0] & 1) + (cc[1] & 1) + (cc[2] & 1) + (cc[3] & 1)
    # P2 generator (c3 MSB=1): 40R FIPS-180-4 compress40(IV, B_0) with hoisted r=15 parity
    d = hashlib.sha256(sb + b"H1-P2" + struct.pack(">Q", ti)).digest()
    c0,c1,c2,c3 = struct.unpack("<4I", d[:16])
    b0 = [0]*16; b0[11]=c0; b0[12]=c1; b0[13]=c2; b0[14]=c3|0x80000000
    b0[5]=(-b0[14])&M32; b0[4]=(-b0[13]-s0(b0[5]))&M32; b0[3]=(-b0[12]-s0(b0[4]))&M32
    b0[2]=(-b0[11]-s0(b0[3]))&M32; b0[1]=(-s0(b0[2]))&M32; b0[0]=(-s1(b0[14])-s0(b0[1]))&M32
    s15 = IV
    for r in range(15): s15 = stp(s15, b0[r], K40[r])
    nd = 64 if ti == 0 else 16; err = kp4 = m0 = m1 = jn = 0
    for j in range(nd):
        w15 = ((j & 0x7FC0) << 11) | ((j & 0x3F) << 26)
        b0[15] = w15; cv = comp40(b0)
        w = list(b0)
        for t in range(16, 40): w.append((s1(w[t-2]) + w[t-7] + s0(w[t-15]) + w[t-16]) & M32)
        sh = s15
        for r in range(15, 40): sh = stp(sh, w[r], K40[r])
        if tuple((IV[i] + sh[i]) & M32 for i in range(8)) != cv: err += 1
        a38 = (cv[1] - IV[1]) & M32; a39 = (cv[0] - IV[0]) & M32
        if (a38 >> 28) == 0: kp4 += 1
        f0 = int((a38 & 3) == 0); f1 = int((a39 & 3) == 0); m0 += f0; m1 += f1; jn += f0 & f1
    return {"n_draws": nd, "p1_cc_sum4": p1_b0, "p2_par_err": err, "kp4_hits": kp4,
            "marg_a38_lo2": m0, "marg_a39_lo2": m1, "joint_lo2": jn, "complete": 1}

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        obs = rt(sb, ti)
        if ti == 0:
            sub_m12 = m12_markov(1024, 16, 128)
            wd_m12 = m12_markov(32768, 16, 2560)
            mu_a32 = 53248 * 65536 * (1 << 45) / (1 << 32)
            cheb_a32 = mu_a32 / ((29.5e12 - mu_a32) ** 2)
            mu_g1 = 53248 * 65536 * (1 << 45) / (1 << 64)
            cheb_g1 = mu_g1 / ((32768 - 1 - mu_g1) ** 2)
            obs.update({
                "sub_m12_union32": float(f"{32*sub_m12:.3e}"),
                "wd_m12_1hit": float(f"{wd_m12:.3e}"),
                "a32_cheb_tail": float(f"{cheb_a32:.3e}"),
                "g1_cheb_tail": float(f"{cheb_g1:.3e}"),
                "peeled_tot_ok": int((32*sub_m12 + wd_m12 + cheb_a32 + cheb_g1) < 5e-5),
            })
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
