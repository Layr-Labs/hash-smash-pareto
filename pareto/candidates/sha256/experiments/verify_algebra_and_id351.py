"""Organizer experiment: deterministic algebraic and fixture self-check across 256"""
import hashlib
import json
import struct
import sys
M32=0xFFFFFFFF
M256=(1<<256)-1
K64=(
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
  0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
  0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
  0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2,
)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
CV_351=[0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e]
MP_351=[
  0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,
  0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,
]
M_351=[
  0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,
  0xf7793b56,0x004ff0c8,0x00476f09,0x1ceed33c,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c,
]
L2_E_BASE=(0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919)
L2_E_FREE=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10))
M_SLOT8=sum(1<<(14 * s+8) for s in range(18))
M_TAG_EMP=sum(0xff<<(14 * s) for s in range(18))
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z): return (x&y)^((~x&M32)&z)
def maj(x,y,z): return (x&y)^(x&z)^(y&z)
def compress(cv,m,rounds):
  w=list(m)
  for i in range(16,max(rounds,16)):
    w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
  a,b,c,d,e,f,g,h=cv
  for r in range(rounds):
    t1=(h+S1(e)+ch(e,f,g)+K64[r]+w[r])&M32
    t2=(S0(a)+maj(a,b,c))&M32
    h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
  return [(x+y)&M32 for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def trace_24(cv,m):
  w=list(m)
  for i in range(16,24):
    w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
  A={-1-i: cv[i] for i in range(4)}
  E={-1-i: cv[4+i] for i in range(4)}
  for r in range(24):
    t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K64[r]+w[r])&M32
    t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32
    E[r]=(A[r-4]+t1)&M32
    A[r]=(t1+t2)&M32
  return w,A,E
def invert_step(A,E,w,r):
  t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32
  t1=(A[r]-t2)&M32
  A[r-4]=(E[r]-t1)&M32
  E[r-4]=(t1-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K64[r]-w[r])&M32
def scatter_9free_L2(e_idx):
  e=list(L2_E_BASE)
  for k,(wi,bit) in enumerate(L2_E_FREE):
    if (e_idx>>k)&1:
      e[wi] |= (1<<bit)
  return tuple(e)
def build_s0_inv():
  cols=[s0(1<<j) for j in range(32)]
  aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
  for col in range(32):
    p=next(r for r in range(col,32) if (aug[r]>>col)&1)
    aug[col],aug[p]=aug[p],aug[col]
    for r in range(32):
      if r != col and ((aug[r]>>col)&1):
        aug[r] ^= aug[col]
  return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
  x=0
  for j in range(32):
    if (y>>j)&1:
      x ^= INV_COLS[j]
  return x
def projA_21a_8b(a):
  return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
  base=b&0xf77be9f9
  return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pack_u6(u):
  return (((u>>4)&1)|(((u>>7)&1)<<1)|(((u>>13)&1)<<2) |
      (((u>>22)&1)<<3)|(((u>>28)&1)<<4)|(((u>>30)&1)<<5))
def rec_r39_B8_b6_u6_cse(Y,u6):
  y6,y7,y8,y9,y10=(Y>>6)&1,(Y>>7)&1,(Y>>8)&1,(Y>>9)&1,(Y>>10)&1
  y19,y20,y21,y22=(Y>>19)&1,(Y>>20)&1,(Y>>21)&1,(Y>>22)&1
  y23,y24,y25,y26=(Y>>23)&1,(Y>>24)&1,(Y>>25)&1,(Y>>26)&1
  y27,y28,y29=(Y>>27)&1,(Y>>28)&1,(Y>>29)&1
  u4,u7,u13,u22,u28,u30=(u6>>0)&1,(u6>>1)&1,(u6>>2)&1,(u6>>3)&1,(u6>>4)&1,(u6>>5)&1
  u2=u13^u30;u6b=u13^u28^1;u8=u30;u11=u22^u4^u7;u20=u22^u30^1
  c7=y6&u6b
  p7=y7^u7;c8=(y7&u7)|(c7&p7)
  p8=y8^u8;c9=(y8&u8)|(c8&p8)
  u9=c9^y9;p9=y9^u9;c10=(y9&u9)|(c9&p9)
  L_a=c8^u9^u11^p8
  u19=L_a;u15=L_a^u30;u1=u15^u4;c19=u15^u13^y19^1
  u5=u9^u13^u22^1;u24=u9^u13^u6b^y6;u26=u9^u30
  p19=y19^u19;c20=(y19&u19)|(c19&p19)
  p20=y20^u20;c21=(y20&u20)|(c20&p20)
  L_21=c21^u24^u28^u7^y21
  u21=L_21;u25=L_21^u4
  p21=y21^u21;c22=(y21&u21)|(c21&p21)
  p22=y22^u22;c23=(y22&u22)|(c22&p22)
  u23=c23^u9^u26^u30^y23
  p23=y23^u23;c24=(y23&u23)|(c23&p23)
  p24=y24^u24;c25=(y24&u24)|(c24&p24)
  p25=y25^u25;c26=(y25&u25)|(c25&p25)
  p26=y26^u26;c27=(y26&u26)|(c26&p26)
  u27=c27^u13^u2^u30^y27
  p27=y27^u27;c28=(y27&u27)|(c27&p27)
  p28=y28^u28;c29=(y28&u28)|(c28&p28)
  u29=c29^u15^u4^y29
  u0=c21^c25^u11^u24^u4^u7^y21^y25
  K_hi=c20^c23^c24^c28^u9^u20^u26^u30^u6b^y20^y23^y24^y28
  K_c7=K_hi^c7^y7
  u3=K_c7^c21^u4^y21
  u10=K_c7^u13^u24^u4^u7^1
  u12=c23^u13^u22^u26^y23^1
  u14=K_hi^c21^u13^u28^u7^y21^1
  u16=c20^u9^u13^u20^u22^u30^u6b^y20^1
  u17=K_c7^c10^u24^u28^u4^u7^y10^1
  u18=K_c7^c25^u11^u24^y25
  u31=c28^c7^u13^u4^u7^y28^y7^1
  bits=(u0,u1,u2,u3,u4,u5,u6b,u7,u8,u9,u10,u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31)
  return sum(b<<i for i,b in enumerate(bits))
def stage2_q11_cse_scalar(R,u_lo_val,u14):
  u=[(u_lo_val>>i)&1 for i in range(11)]
  r=[(R>>i)&1 for i in range(30)]
  z=[0] * 11
  z[0]=u[0]^r[0];c=r[0]&u[0]
  for b in range(1,11):
    p=r[b]^u[b];z[b]=c^p;c=(r[b]&u[b])|(c&p)
  c11=c
  u18=u[3]^u[7]^z[0];u19=u[4]^u[8]^z[1];u20=u[5]^u[9]^z[2];u21=u[10]^u[6]^z[3]
  t74=u[7]^z[4];t85=u[8]^z[5];t96=u[9]^z[6]
  p_u25=u[10]^z[7];p_u15=t74^u[5]^z[8];p_u16=t85^u[6]^z[9];p_u17=t96^u[7]^z[10]
  p_u22=u[1]^u18;p_u23=u19^u[2];p_u24=u20^u[3]
  u25=p_u25^u14
  c18=u18^u21^u[4]^p_u25^r[18]^u14
  c19=(r[18]&u18)|(c18&(r[18]^u18));z19=c19^r[19]^u19
  c20=(r[19]&u19)|(c19&(r[19]^u19));z20=c20^r[20]^u20
  c21=(r[20]&u20)|(c20&(r[20]^u20));z21=c21^r[21]^u21
  c22=(r[21]&u21)|(c21&(r[21]^u21))
  u15=p_u15^z19;u16=p_u16^z20;u17=p_u17^z21
  z14=u[0]^u21^u17
  c14=u14^r[14]^z14
  c15=(r[14]|c14) if u14 else (r[14]&c14)
  p15=r[15]^u15;z15=c15^p15;c16=(r[15]&u15)|(c15&p15)
  p16=r[16]^u16;z16=c16^p16;c17=(r[16]&u16)|(c16&p16)
  p17=r[17]^u17;z17=c17^p17;c18_t=(r[17]&u17)|(c17&p17)
  u22=p_u22^z15;u23=p_u23^z16;u24=p_u24^z17
  u11=u22^t74;u12=u23^t85;u13=u24^t96
  u26=u22^u[5]^z19;u27=u23^u[6]^z20;u28=u24^u[7]^z21
  p11=r[11]^u11;z11=c11^p11;c12=(r[11]&u11)|(c11&p11)
  p12=r[12]^u12;z12=c12^p12;c13=(r[12]&u12)|(c12&p12)
  p13=r[13]^u13;z13=c13^p13;c14_t=(r[13]&u13)|(c13&p13)
  u29=u14^u18^z11;u30=u15^u19^z12;u31=u16^u20^z13
  ub=u+[u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31]
  bad=(c18_t^c18)|(c14_t^c14)
  c=c22
  for b in range(22,29):
    p=r[b]^ub[b];zb=c^p;c=(r[b]&ub[b])|(c&p)
    s0b=ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3]
    bad |= (zb^s0b)
  z29=c^r[29]^u29
  bad |= (z29^u[4]^u15)
  return sum(ub[i]<<i for i in range(32)),(bad^1)
def bit_select256(w,p):
  w128=(w>>128) if ((p>>7)&1) else (w&((1<<128)-1))
  w64=(w128>>64) if ((p>>6)&1) else (w128&((1<<64)-1))
  w32=(w64>>32) if ((p>>5)&1) else (w64&((1<<32)-1))
  w16=(w32>>16) if ((p>>4)&1) else (w32&0xffff)
  w8=(w16>>8) if ((p>>3)&1) else (w16&0xff)
  b01=((w8>>1)&1) if (p&1) else (w8&1)
  b23=((w8>>3)&1) if (p&1) else ((w8>>2)&1)
  b45=((w8>>5)&1) if (p&1) else ((w8>>4)&1)
  b67=((w8>>7)&1) if (p&1) else ((w8>>6)&1)
  b03=b23 if ((p>>1)&1) else b01
  b47=b67 if ((p>>1)&1) else b45
  return b47 if ((p>>2)&1) else b03
def check_carriers_disjoint():
  dom = {"=": {(0, 0), (1, 1)}, "0": {(0, 0)}, "1": {(1, 1)}, "u": {(1, 0)}, "n": {(0, 1)}}
  cs=(
    ("=u==============================", "======uu=======u================", "=u==============================", "=0=============================="),
    ("un==============================", "======uu=======u================", "=u==============================", "=0=============================="),
    ("=u==============================", "======uu=======u================", "nn==============================", "=0=============================="),
    ("=u==============================", "======uu=======u================", "un==============================", "================================"),
    ("=u==============================", "=====unu=======u================", "=u==============================", "=0=============================="),
  )
  return sum(
    1 for i in range(5) for j in range(i+1,5)
    if any(dom[cs[i][r][p]].isdisjoint(dom[cs[j][r][p]]) for r in range(4) for p in range(32))
  )
def main():
  req=json.loads(sys.stdin.read())
  abc = b"abc\x80" + b"\x00" * 52 + struct.pack(">Q", 24)
  fips_ok = int("".join(f"{x:08x}" for x in compress(IV, struct.unpack(">16I", abc), 64)) == hashlib.sha256(b"abc").hexdigest())
  id351_sfs_ok=int(MP_351 != M_351 and compress(CV_351,MP_351,39) == compress(CV_351,M_351,39))
  disjoint_ok=int(check_carriers_disjoint() == 10)
  wx351,Ax351,Ex351=trace_24(CV_351,MP_351)
  wy351,Ay351,Ey351=trace_24(CV_351,M_351)
  target_e10_13=(Ex351[10],Ex351[11],Ex351[12],Ex351[13])
  l2_found=int(any(scatter_9free_L2(ei) == target_e10_13 for ei in range(512)))
  bs_carry_ok=1
  for r in range(14,18):
    t2=(S0(Ax351[r-1])+maj(Ax351[r-1],Ax351[r-2],Ax351[r-3]))&M32
    c1=c2=0
    for b in range(32):
      s1b=((Ex351[r]>>b)&1)+((t2>>b)&1)+c1
      s2b=((Ax351[r]>>b)&1)+((Ax351[r-4]>>b)&1)+c2
      if (s1b&1) != (s2b&1):
        bs_carry_ok=0
      c1,c2=s1b>>1,s2b>>1
  Ab={r: Ax351[r] for r in range(14,18)}
  Eb={r: Ex351[r] for r in range(14,18)}
  for r in (17,16,15,14):
    invert_step(Ab,Eb,wx351,r)
  p0a_ok=int(
    l2_found and bs_carry_ok
    and all(Ab[r] == Ax351[r] and Eb[r] == Ex351[r] for r in range(10,14))
    and ((Ay351[17]-Ax351[17])&M32) == 0
    and ((Ey351[18]-Ex351[18])&M32) == 0
    and ((Ay351[18]-Ax351[18])&M32) == 0xc0000000
  )
  out_trials=[]
  for item in req["trials"]:
    tid = item["trial"]
    seed_bytes = bytes.fromhex(item["seed"])
    words = struct.unpack(">410I", hashlib.shake_256(seed_bytes + b"r39-v2-alg").digest(1640))
    f9_hits=0
    for i in range(128):
      w9=(projA_21a_8b(words[2 * i])-projB_21a_8b(words[2 * i+1]))&M32
      if ((s0((w9+0xf7801000)&M32)-s0(w9))&M32) == 0x03010000:
        f9_hits += 1
    u6_err=0
    found_b6=0
    cur=words[256]
    for step in range(512):
      B=projB_21a_8b((cur+step * 0x9e3779b9)&M32)
      u=s0_inv(B)
      Y=(B-u)&M32
      if (Y&0x3f) == 0:
        if rec_r39_B8_b6_u6_cse(Y&0x3fffffff,pack_u6(u)) != u:
          u6_err += 1
        found_b6 += 1
        if found_b6 >= 2:
          break
    q11_err=0
    rlut_err=0
    for i in range(64):
      y=words[260+i]
      R=(s0(y)-y)&0x3fffffff
      u_rec,ok=stage2_q11_cse_scalar(R,y&0x7ff,(y>>14)&1)
      if ok != 1 or u_rec != y:
        q11_err += 1
      u_alt,ok_alt=stage2_q11_cse_scalar(R,y&0x7ff,((y>>14)&1)^1)
      if ok_alt == 1 and ((s0(u_alt)-u_alt)&0x3fffffff) != R:
        q11_err += 1
      c30=words[324+(i&31)]&0x3fffffff
      k30=words[356+(i&31)]&0x3fffffff
      s12=(c30&0x7ff)+((~k30)&0x7ff)+1
      c_sub11=(s12>>11)&1
      r_m1=((c30>>11)-(k30>>11)-1)&0x7ffff
      r_0=(r_m1+1)&0x7ffff
      lut=(0,c_sub11^1,c_sub11,1)
      r_hi=sum(lut[(((r_0>>j)&1)<<1)|((r_m1>>j)&1)]<<j for j in range(19))
      if ((r_hi<<11)|(s12&0x7ff)) != ((c30-k30)&0x3fffffff):
        rlut_err += 1
    w256=sum(words[388+k]<<(32 * k) for k in range(8))
    tag7=words[396]&0x7f
    T256=sum(tag7<<(14 * s) for s in range(18))
    r_swar=((M_SLOT8-((w256^T256)&M_TAG_EMP))&M256)&M_SLOT8
    swar_err=0
    for s in range(18):
      sv=(w256>>(14 * s))&0x3fff
      exp=int((sv&0x7f) == tag7 and ((sv>>7)&1) == 0)
      got=(r_swar>>(14 * s+8))&1
      if got != exp:
        swar_err += 1
    bitsel_err=0
    for k in range(8):
      p=(words[397+k]>>(k * 3))&0xff
      if bit_select256(w256,p) != ((w256>>p)&1):
        bitsel_err += 1
    mc=list(MP_351)
    for k in range(5):
      mc[3+k]=words[405+k]
    mcp=[(mc[i]+DELTA[i])&M32 for i in range(16)]
    Ai={r: Ax351[r] for r in range(4,8)}
    Ei={r: Ex351[r] for r in range(4,8)}
    for r in range(7,-1,-1):
      invert_step(Ai,Ei,mc,r)
    cv_cand=[Ai[-1],Ai[-2],Ai[-3],Ai[-4],Ei[-1],Ei[-2],Ei[-3],Ei[-4]]
    wxc,Axc,Exc=trace_24(cv_cand,mc)
    wyc,Ayc,Eyc=trace_24(cv_cand,mcp)
    r3=s0_inv((wxc[18]-s1(wxc[16])-wxc[11]-mc[2])&M32)
    r4=s0_inv((wxc[19]-s1(wxc[17])-wxc[12]-r3)&M32)
    r5=s0_inv((wxc[20]-s1(wxc[18])-wxc[13]-r4)&M32)
    r6=s0_inv((wxc[21]-s1(wxc[19])-wxc[14]-r5)&M32)
    r7=s0_inv((wxc[22]-s1(wxc[20])-wxc[15]-r6)&M32)
    p0b_bij_ok=int(
      (r3,r4,r5,r6,r7) == tuple(mc[3:8])
      and all(Axc[r] == Ax351[r] and Exc[r] == Ex351[r] for r in range(4,18))
      and wxc[16] == 0xbca1c321 and wxc[17] == 0x71e9ba98
      and ((wyc[16]-wxc[16])&M32) == 0xf7801000
      and ((wyc[17]-wxc[17])&M32) == 0xc0000000
      and all(wxc[r] == wyc[r] for r in range(18,24))
      and ((Ayc[17]-Axc[17])&M32) == 0
      and ((Eyc[18]-Exc[18])&M32) == 0
      and ((Ayc[18]-Axc[18])&M32) == 0xc0000000
    )
    obs={
      "fips_ok": fips_ok,
      "id351_sfs_ok": id351_sfs_ok,
      "carriers_disjoint_10": disjoint_ok,
      "p0a_dfs_bwd_ok": p0a_ok,
      "p0b_bij_inv_ok": p0b_bij_ok,
      "f9_21a8b_hits_of_128": f9_hits,
      "u6_cse_errors": u6_err,
      "q11_cse_errors": q11_err,
      "rlut_errors": rlut_err,
      "swar_bitsel_errors": swar_err + bitsel_err,
    }
    out_trials.append({"trial": tid, "message_a_hex": None, "message_b_hex": None, "observations": obs})
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
if __name__ == "__main__":
  main()
