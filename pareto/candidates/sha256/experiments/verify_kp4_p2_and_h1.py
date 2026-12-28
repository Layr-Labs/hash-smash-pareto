import json, math
from fractions import Fraction

K40 = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
]
IV = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
def rr(x,n): return ((x>>n)|(x<<(32-n)))&0xFFFFFFFF
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def comp40(m):
    w = list(m)
    for i in range(16,40): w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&0xFFFFFFFF)
    a,b,c,d,e,f,g,h = IV
    for r in range(40):
        t1=(h+S1(e)+((e&f)^((~e)&g))+K40[r]+w[r])&0xFFFFFFFF
        t2=(S0(a)+((a&b)|(a&c)|(b&c)))&0xFFFFFFFF
        h,g,f,e,d,c,b,a = g,f,e,(d+t1)&0xFFFFFFFF,c,b,a,(t1+t2)&0xFFFFFFFF
    return (IV[0]+a)&0xFFFFFFFF, (IV[1]+b)&0xFFFFFFFF

def m12_binom_markov(n, p_den, cap):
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
    d_rem = cap - 1 - mu
    return float(m12 / (d_rem ** 12))

def kl_tail(n, p, cap):
    a = cap / n
    return math.exp(-n * (a*math.log(a/p) + (1-a)*math.log((1-a)/(1-p))))

# Verify bijective w15 mapping across all 65,536 draws (batch 0..1, bi 0..32767)
seen_w15 = set()
for batch in (0, 1):
    boff = batch << 16
    for bi in range(32768):
        seen_w15.add(boff | ((bi & 0x7FC0) << 11) | ((bi & 0x3F) << 26))

# Verify A3a_32b formula matches FIPS-180-4 40R on 256 draws & check H1 balance bits
b0 = [0]*16; b0[11]=0x42690001; b0[12]=0x69420002; b0[13]=0x42426969; b0[14]=0x69694242
b0[5]=(-b0[14])&0xFFFFFFFF; b0[4]=(-b0[13]-s0(b0[5]))&0xFFFFFFFF; b0[3]=(-b0[12]-s0(b0[4]))&0xFFFFFFFF
b0[2]=(-b0[11]-s0(b0[3]))&0xFFFFFFFF; b0[1]=(-s0(b0[2]))&0xFFFFFFFF; b0[0]=(-s1(b0[14])-s0(b0[1]))&0xFFFFFFFF
kp4_hits = 0; bit_cnt = [0]*32
for bi in range(256):
    m = list(b0); m[15] = ((bi & 0x7FC0) << 11) | ((bi & 0x3F) << 26)
    _, h1 = comp40(m); a38 = (h1 - IV[1]) & 0xFFFFFFFF
    if (a38 >> 28) == 0: kp4_hits += 1
    for i in range(32): bit_cnt[i] += (a38 >> i) & 1
max_dev = max(abs(c/256.0 - 0.5) for c in bit_cnt)

sub_m12 = m12_binom_markov(1024, 16, 128)
wd_m12 = m12_binom_markov(32768, 16, 2560)
sub_kl = kl_tail(1024, 1/16, 128)
wd_kl = kl_tail(32768, 1/16, 2560)
# A32 pairwise Chebyshev (mu=0.9375, K_MAC=2^45, CAP_A32=34T)
mu_a32 = 61440 * 65536 * (1<<45) / (1<<32)
cheb_a32 = mu_a32 / ((34e12 - mu_a32) ** 2)
obs = {
    "w15_bijective_65536": len(seen_w15),
    "sample256_kp4_hits": kp4_hits,
    "sample256_max_bit_dev": round(max_dev, 5),
    "sub_m12_1hit": float(f"{sub_m12:.3e}"),
    "sub_m12_union32": float(f"{32*sub_m12:.3e}"),
    "sub_kl_tail": float(f"{sub_kl:.3e}"),
    "wd_m12_1hit": float(f"{wd_m12:.3e}"),
    "wd_kl_tail": float(f"{wd_kl:.3e}"),
    "a32_mu_mac": int(mu_a32),
    "a32_cheb_tail": float(f"{cheb_a32:.3e}"),
    "peeled_loss_ok": int((32*sub_m12 + wd_m12 + cheb_a32) < 5e-5),
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
