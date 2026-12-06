"""Organizer experiment: complete executable Python reference of the <= 1 MiB capped"""
import hashlib
import json
import struct
import sys
M32=0xFFFFFFFF
M256=(1<<256)-1
K39=(
  0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
  0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
  0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
  0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
  0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,
)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9
E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W12P,W13P,W14P,W15P=0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c
G16,G17=0xbca1c321,0x71e9ba98
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_GOOD={0x2000be60,0xe000be60,0xdfff3e60}
A21_FREE=(3,4,5,6,7,8,13,14,15,16,17)
M_SLOT8=sum(1<<(14 * s+8) for s in range(18))
M_TAG_EMP=sum(0xff<<(14 * s) for s in range(18))
PROD_CAPS=(399000,399000,1622000,500000,250000,276000,109000,194000,291000,123000,9000,1500,128)
STATIC_WORDS=(
  ("BM1", 8192), ("BM2", 4096), ("TAG7_BCAST", 128), ("R_LUT_MASK256", 6),
  ("a3_2f2", 256), ("K4_Q_11", 544), ("CosetSched", 18), ("OUTBUF", 8), ("u_tab", 16384),
)
PLANT_FIB=0x009117f4
PLANT_B0_HEX = "eaa1e2979fd1661c88f9b2710c9ef650a91a9b0e07d02f4069c1b11d8a4691227b37cdfd287bd75ca38592a2c9d9e7334e4787c41bf884c333f7c5c7491546f3"
PLANT_MX_HEX = "a9605f76ff80d934d95d68d037f66e76062bb506a66ade5eef1e368380ddf64f365d56633fbb49c343c4365196ec76c2e81e9d82aa6e62c3437687784890b65c"
PLANT_A0=0xb7e9e562
PLANT_U =0xff80d934
PLANT_A2=0x53d1c540
PLANT_A3=0x02b6838e
LANE_FREE8=[sum((1<<lane) for lane in range(256) if (lane>>k)&1) for k in range(8)]
NLANE_FREE8=[v^M256 for v in LANE_FREE8]
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z): return (x&y)^((~x&M32)&z)
def maj(x,y,z): return (x&y)^(x&z)^(y&z)
def compress39(cv,m):
  w=list(m)
  for i in range(16,39):
    w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
  a,b,c,d,e,f,g,h=cv
  for r in range(39):
    t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M32
    t2=(S0(a)+maj(a,b,c))&M32
    h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
  return [(x+y)&M32 for x,y in zip((a,b,c,d,e,f,g,h),cv)]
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
def projA_from_11bit(idx):
  a=0x7ffc0e07
  for k in range(11):
    if (idx>>k)&1:
      a |= (1<<A21_FREE[k])
  return a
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
  u3=K_c7^c21^u4^y21;u10=K_c7^u13^u24^u4^u7^1
  u12=c23^u13^u22^u26^y23^1;u14=K_hi^c21^u13^u28^u7^y21^1
  u16=c20^u9^u13^u20^u22^u30^u6b^y20^1
  u17=K_c7^c10^u24^u28^u4^u7^y10^1
  u18=K_c7^c25^u11^u24^y25;u31=c28^c7^u13^u4^u7^y28^y7^1
  bits=(u0,u1,u2,u3,u4,u5,u6b,u7,u8,u9,u10,u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31)
  return sum(b<<i for i,b in enumerate(bits))
def kap_to_2f2_idx(kap):
  k_idx=((kap>>2)&1)|(((kap>>3)&1)<<1)|(((kap>>7)&1)<<2)
  h_idx=((kap>>12)&1)|(((kap>>14)&1)<<1)|(((kap>>15)&1)<<2)
  hi2=(kap>>30)&3
  return (hi2<<6)|(h_idx<<3)|k_idx
def h1_hash(x):
  t1=(x<<2)&M32
  return ((t1>>9)^(t1>>20))&0x1fffff
def h2_hash(x):
  v24=(x>>6)&0xffffff
  return (v24^(v24>>5)^((v24&0x7f)<<13))&0xfffff
def reconstruct_pair(cv,a0,a1,a2,a3):
  A=[0] * 16;E=[0] * 16
  for i in range(4):
    A[3-i],E[3-i]=cv[i],cv[4+i]
  A[4],A[5],A[6],A[7]=a0,a1,a2,a3
  A[8],A[9],A[10],A[11]=A4,A5,A6,A7
  for t in range(8):
    E[4+t]=(A[4+t]+A[t]-S0(A[4+t-1])-maj(A[4+t-1],A[4+t-2],A[4+t-3]))&M32
  E[12],E[13],E[14],E[15]=E8,E9,E10,E11
  mx=[0] * 16
  for t in range(12):
    mx[t]=(E[4+t]-A[t]-E[t]-S1(E[4+t-1])-ch(E[4+t-1],E[4+t-2],E[4+t-3])-K39[t])&M32
  mx[12],mx[13],mx[14],mx[15]=W12P,W13P,W14P,W15P
  my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
  return mx,my
def bcast1(bit):
  return M256 if (bit&1) else 0
def compute_band6_bs256(cv,C_e0,C9_star,C_X0,blk):
  diff3=(C9_star&7)-7
  a0_lo3_s=diff3&7
  cin3=M256 if ((diff3>>31)&1) == 0 else 0
  sum3=a0_lo3_s+(C_e0&7)
  e0_lo3_s=sum3&7
  ce=M256 if ((sum3>>3)&1) else 0
  CX0_eff=(C_X0+(maj(a0_lo3_s,cv[0]&7,cv[1]&7)&7)+(ch(e0_lo3_s,cv[4]&7,cv[5]&7)&7)-a0_lo3_s+8)&0x3f
  a0=[bcast1((a0_lo3_s>>b)&1) for b in range(3)]+[0] * 28
  cin=cin3
  for b in range(3,31):
    cb=bcast1((C9_star>>b)&1)
    if b == 12:
      a0[b]=(cb^M256)^cin
      cin=cb|cin
    elif (9 <= b <= 11) or (18 <= b <= 30):
      a0[b]=cb^cin
      if b < 30:
        cin=cb&cin
    elif 15 <= b <= 17:
      nab=((blk>>(b-15))&1)^1
      tb=bcast1(((C9_star>>b)&1)^nab)
      gb=bcast1(((C9_star>>b)&1)&nab)
      a0[b]=tb^cin
      cin=gb|(tb&cin)
    else:
      nAb=NLANE_FREE8[b-3] if b <= 8 else NLANE_FREE8[6 if b == 13 else 7]
      t=cb^nAb
      a0[b]=t^cin
      cin=(cb&nAb)|(t&cin)
  e0=[0] * 31
  for b in range(3,31):
    ceb=bcast1((C_e0>>b)&1)
    t=a0[b]^ceb
    e0[b]=t^ce
    if b < 30:
      ce=(a0[b]&ceb)|(t&ce)
  s0a=[a0[b+2]^a0[b+13]^a0[b+22] for b in range(6)]
  s1e=[e0[b+6]^e0[b+11]^e0[b+25] for b in range(6)]
  c0x1,c0a1,c4x5=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
  mj={b: bcast1((c0a1>>b)&1)^(a0[b]&bcast1((c0x1>>b)&1)) for b in range(3,6)}
  chv={b: bcast1((cv[5]>>b)&1)^(e0[b]&bcast1((c4x5>>b)&1)) for b in range(3,6)}
  cx=[bcast1((CX0_eff>>b)&1) for b in range(6)]
  ls=[0] * 6;lc=[0] * 6
  for b in range(5):
    t=s0a[b]^s1e[b]
    ls[b]=t^cx[b]
    lc[b+1]=(s0a[b]&s1e[b])|(t&cx[b])
  ls[5]=s0a[5]^s1e[5]^cx[5]
  L=[ls[0],ls[1]^lc[1],0,0,0,0]
  c=ls[1]&lc[1]
  for b in range(2,5):
    t=ls[b]^lc[b]
    L[b]=t^c
    c=(ls[b]&lc[b])|(t&c)
  L[5]=ls[5]^lc[5]^c
  na3,na4,na5=a0[3]^M256,a0[4]^M256,a0[5]^M256
  t=mj[3]^chv[3];us3=t^na3;uc4=(mj[3]&chv[3])|(t&na3)
  t=mj[4]^chv[4];us4=t^na4;uc5=(mj[4]&chv[4])|(t&na4)
  us5=mj[5]^chv[5]^na5
  X3=L[3]^us3;c4=L[3]&us3
  t4=L[4]^us4;s4=t4^uc4;c5a=(L[4]&us4)|(t4&uc4)
  X4=s4^c4;c5b=s4&c4
  X5=L[5]^us5^uc5^c5a^c5b
  return (L[0]^M256)&(L[1]^M256)&L[2]&(X3^M256)&X4&X5
def stage2_q11_bs256(a2_bp,nk5_bp,valid_mask,C_w2,const2,hi19):
  nk={2: nk5_bp[0],3: nk5_bp[1],4: nk5_bp[2]^M256,5: nk5_bp[2],7: nk5_bp[3],9: nk5_bp[4],10: nk5_bp[4]^M256}
  u_lo=[0] * 11
  u_lo[0]=a2_bp[0]^bcast1(C_w2&1);ct=a2_bp[0]&bcast1(C_w2&1)
  for b in range(1,11):
    cw=bcast1((C_w2>>b)&1);t=a2_bp[b]^cw;u_lo[b]=t^ct
    if b < 10:
      ct=(a2_bp[b]&cw)|(t&ct)
  sum2=(const2&3)+3
  r_lo=[bcast1(sum2&1),bcast1((sum2>>1)&1)]+[0] * 9
  csb=bcast1((sum2>>2)&1)
  for b in range(2,11):
    cb=bcast1((const2>>b)&1)
    if b == 6:
      r_lo[6]=(cb^M256)^csb;csb=cb|csb
    elif b == 8:
      r_lo[8]=cb^csb;csb=cb&csb
    else:
      t=cb^nk[b];r_lo[b]=t^csb;csb=(cb&nk[b])|(t&csb)
  R_LUT=(0,csb^M256,csb,M256)
  z_lo=[u_lo[0]^r_lo[0]]+[0] * 10
  c11=u_lo[0]&r_lo[0]
  for b in range(1,11):
    t=r_lo[b]^u_lo[b];z_lo[b]=t^c11;c11=(r_lo[b]&u_lo[b])|(t&c11)
  u18=u_lo[3]^u_lo[7]^z_lo[0];u19=u_lo[4]^u_lo[8]^z_lo[1]
  u20=u_lo[5]^u_lo[9]^z_lo[2];u21=u_lo[10]^u_lo[6]^z_lo[3]
  t74=u_lo[7]^z_lo[4];t85=u_lo[8]^z_lo[5];t96=u_lo[9]^z_lo[6]
  p_u25=u_lo[10]^z_lo[7];p_u15=t74^u_lo[5]^z_lo[8];p_u16=t85^u_lo[6]^z_lo[9];p_u17=t96^u_lo[7]^z_lo[10]
  p_u22=u_lo[1]^u18;p_u23=u19^u_lo[2];p_u24=u20^u_lo[3]
  p_c18=u18^u21^u_lo[4]^p_u25;p_z14=u_lo[0]^u21
  r_m1=((const2>>11)-hi19-1)&0x7ffff;r_0=(r_m1+1)&0x7ffff
  R=[0] * 11+[R_LUT[(((r_0>>j)&1)<<1)|((r_m1>>j)&1)] for j in range(19)]
  g18,p18=R[18]&u18,R[18]^u18;g19,p19=R[19]&u19,R[19]^u19
  g20,p20=R[20]&u20,R[20]^u20;g21,p21=R[21]&u21,R[21]^u21
  c18_0=p_c18^R[18]
  results=[]
  for u14_b in (0,1):
    u25=(p_u25^M256) if u14_b else p_u25
    c18=(c18_0^M256) if u14_b else c18_0
    c19=g18|(c18&p18);z19=c19^p19
    c20=g19|(c19&p19);z20=c20^p20
    c21=g20|(c20&p20);z21=c21^p21
    c22=g21|(c21&p21)
    u15=p_u15^z19;u16=p_u16^z20;u17=p_u17^z21
    z14=p_z14^u17
    c14=(R[14]^z14)^(M256 if u14_b else 0)
    c15=(R[14]|c14) if u14_b else (R[14]&c14)
    p15=R[15]^u15;z15=c15^p15;c16=(R[15]&u15)|(c15&p15)
    p16=R[16]^u16;z16=c16^p16;c17=(R[16]&u16)|(c16&p16)
    p17=R[17]^u17;z17=c17^p17;c18_t=(R[17]&u17)|(c17&p17)
    u22=p_u22^z15;u23=p_u23^z16;u24=p_u24^z17
    u11=u22^t74;u12=u23^t85;u13=u24^t96
    u26=u22^u_lo[5]^z19;u27=u23^u_lo[6]^z20;u28=u24^u_lo[7]^z21
    p11=R[11]^u11;z11=c11^p11;c12=(R[11]&u11)|(c11&p11)
    p12=R[12]^u12;z12=c12^p12;c13=(R[12]&u12)|(c12&p12)
    p13=R[13]^u13;z13=c13^p13;c14_t=(R[13]&u13)|(c13&p13)
    u29=(u18^z11)^(M256 if u14_b else 0)
    u30=u15^u19^z12;u31=u16^u20^z13
    ub=u_lo+[u11,u12,u13,bcast1(u14_b),u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31]
    bad=(c18_t^c18)|(c14_t^c14)
    cc=c22
    for b in range(22,29):
      pb=R[b]^ub[b];zb=cc^pb;cc=(R[b]&ub[b])|(cc&pb)
      s0b=ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3]
      bad |= (zb^s0b)
    z29=cc^R[29]^u29
    bad |= (z29^u_lo[4]^u15)
    hit=(bad^M256)&valid_mask
    results.append((hit,ub))
  return results
def run_capped_planted_window(caps,b0,target_a0,target_u,target_a2,target_a3,fib,repeat_cv=2):
  """Executes the exact P4 capped 1-per-CV pipeline with all 13 hard-cap checks (c[0..12])
  enforcing immediate window abort, plus done_cv 1-per-CV early stop."""
  c=[0] * 13
  C_base=(E9-2 * A5+S0(A4)-S1(E8)-K39[9])&M32
  e7_base=(A7-S0(A6)-maj(A6,A5,A4))&M32
  c_e6_base=(A6-S0(A5))&M32
  fib0=fib&0x3fffffff
  Y_u=(s0(target_u)-target_u)&M32
  u6=pack_u6(target_u)
  buck_t=(Y_u>>6)&0x3fff
  tag7_t=(Y_u>>23)&0x7f
  bm1={h1_hash(Y_u)}
  bm2={h2_hash(Y_u)}
  sw_t=(tag7_t|(u6<<8))|sum(0x80<<(14 * s) for s in range(1,18))
  utab={buck_t: sw_t}
  e7_t=(target_a3+e7_base)&M32
  kap_t=(E10-A6-((A6-S0(A5)-maj(A5,A4,target_a3))&M32)-S1(E9)-ch(E9,E8,e7_t)-K39[10])&M32
  a3_2f2={kap_to_2f2_idx(kap_t): [target_a3]}
  hi19_t=(kap_t>>11)&0x7ffff
  nk_t=(~kap_t)&0x7ff
  a2_bp=[1 if ((target_a2>>b)&1) else 0 for b in range(11)]
  nk5_bp=[1 if ((nk_t>>b)&1) else 0 for b in (2,3,5,7,9)]
  good_cv_count=0
  for _ in range(repeat_cv):
    cv=compress39(IV,b0)
    C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
    C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
    C_h0=(-cv[6]-K39[1])&M32
    C9_star=(G16-s1(W14P)-C_w0)&M32
    C_X0=(G16-s1(W14P)-C_w0-C_base-C_h0)&M32
    cv_done=False
    for a0 in (target_a0,target_a0):
      if cv_done:
        break
      e0=(a0+C_e0)&M32
      h_a0=(C_h0-S0(a0)-maj(a0,cv[0],cv[1])-S1(e0)-ch(e0,cv[4],cv[5]))&M32
      X_val=(C_X0+S0(a0)+maj(a0,cv[0],cv[1])+S1(e0)+ch(e0,cv[4],cv[5])-a0)&M32
      if (X_val&0x3f) != 0x34:
        continue
      odd=(X_val>>6)&1
      if odd:
        if c[0] >= caps[0]: return ("abort", 0, good_cv_count)
        c[0] += 1
      else:
        if c[1] >= caps[1]: return ("abort", 1, good_cv_count)
        c[1] += 1
      x=(X_val-fib0)&M32
      if h1_hash(x) not in bm1:
        continue
      if c[2] >= caps[2]: return ("abort", 2, good_cv_count)
      c[2] += 1
      if h2_hash(x) not in bm2:
        continue
      if c[3] >= caps[3]: return ("abort", 3, good_cv_count)
      c[3] += 1
      sw=utab.get((x>>6)&0x3fff,sum(0x80<<(14 * s) for s in range(18)))
      t7=(x>>23)&0x7f
      T=sum(t7<<(14 * s) for s in range(18))
      r_swar=((M_SLOT8-((sw^T)&M_TAG_EMP))&M256)&M_SLOT8
      if r_swar == 0:
        continue
      if c[4] >= caps[4]: return ("abort", 4, good_cv_count)
      c[4] += 1
      for s in range(18):
        if ((r_swar>>(14 * s+8))&1) == 0:
          continue
        if c[5] >= caps[5]: return ("abort", 5, good_cv_count)
        c[5] += 1
        u6_s=(sw>>(14 * s+8))&0x3f
        u=rec_r39_B8_b6_u6_cse(x&0x3fffffff,u6_s)
        Yu=(s0(u)-u)&M32
        diff=(Yu-x)&M32
        if (diff&0xbfffffff) != 0:
          continue
        if c[6] >= caps[6]: return ("abort", 6, good_cv_count)
        c[6] += 1
        fib_m=fib0 if (diff>>30) == 0 else (fib0|0xc0000000)
        a1=(u-h_a0)&M32
        e1=(cv[2]+a1-S0(a0)-maj(a0,cv[0],cv[1]))&M32
        C_w2=(-S0(a1)-maj(a1,a0,cv[0])-cv[5]-S1(e1)-ch(e1,e0,cv[4])-K39[2])&M32
        const2=(G17-s1(W15P)-u-C_w2)&M32
        if c[7] >= caps[7]: return ("abort", 7, good_cv_count)
        c[7] += 1
        if c[8] >= caps[8]: return ("abort", 8, good_cv_count)
        c[8] += 1
        for hit,ub in stage2_q11_bs256(a2_bp,nk5_bp,1,C_w2,const2,hi19_t):
          if hit == 0:
            continue
          if c[9] >= caps[9]: return ("abort", 9, good_cv_count)
          c[9] += 1
          y=sum(((ub[b]&1)<<b) for b in range(32))
          a2=(y-C_w2)&M32
          kap_req=(const2-((s0(y)-y)&M32))&M32
          if ((s0((kap_req-a2+DELTA[10])&M32)-s0((kap_req-a2)&M32))&M32) != T10:
            continue
          if c[10] >= caps[10]: return ("abort", 10, good_cv_count)
          c[10] += 1
          for a3 in a3_2f2.get(kap_to_2f2_idx(kap_req),()):
            e7=(a3+e7_base)&M32
            e6=(a2+c_e6_base-maj(A5,A4,a3))&M32
            if ((e6>>30)&1) != ((e7>>30)&1):
              continue
            if ((maj(A4,a3,a2)-ch(E8,e7,e6))&M32) != fib_m:
              continue
            if c[11] >= caps[11]: return ("abort", 11, good_cv_count)
            c[11] += 1
            e4=(a0+A4-S0(a3)-maj(a3,a2,a1))&M32
            e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M32
            w8=(E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M32
            if ((s0((w8+DELTA[8])&M32)-s0(w8))&M32) != T8:
              continue
            if c[12] >= caps[12]: return ("abort", 12, good_cv_count)
            c[12] += 1
            mx,my=reconstruct_pair(cv,a0,a1,a2,a3)
            if mx == list(struct.unpack(">16I", bytes.fromhex(PLANT_MX_HEX))):
              good_cv_count += 1
              cv_done=True
              break
  return ("ok", -1, good_cv_count)
def main():
  req=json.loads(sys.stdin.read())
  static_bytes=sum(w * 32 for _,w in STATIC_WORDS)
  mem_1mib_ok=int(static_bytes == 948224 and static_bytes+22028 <= (1<<20))
  b0_p = list(struct.unpack(">16I", bytes.fromhex(PLANT_B0_HEX)))
  st_ok,_,gcnt=run_capped_planted_window(PROD_CAPS,b0_p,PLANT_A0,PLANT_U,PLANT_A2,PLANT_A3,PLANT_FIB,repeat_cv=2)
  planted_e2e_ok = int(st_ok == "ok" and gcnt == 2)
  aborts_ok=0
  for ci in range(13):
    tc=list(PROD_CAPS)
    tc[ci]=0
    st,which,_=run_capped_planted_window(tuple(tc),b0_p,PLANT_A0,PLANT_U,PLANT_A2,PLANT_A3,PLANT_FIB,repeat_cv=1)
    if st == "abort" and which == ci:
      aborts_ok += 1
  if aborts_ok == 12:
    cv_p=compress39(IV,b0_p)
    C_base=(E9-2 * A5+S0(A4)-S1(E8)-K39[9])&M32
    C_e0=(cv_p[3]-S0(cv_p[0])-maj(cv_p[0],cv_p[1],cv_p[2]))&M32
    C_w0=(C_e0-cv_p[3]-cv_p[7]-S1(cv_p[4])-ch(cv_p[4],cv_p[5],cv_p[6])-K39[0])&M32
    C_h0=(-cv_p[6]-K39[1])&M32
    C9_star=(G16-s1(W14P)-C_w0)&M32
    C_X0=(G16-s1(W14P)-C_w0-C_base-C_h0)&M32
    e0_p=(PLANT_A0+C_e0)&M32
    Xp=(C_X0+S0(PLANT_A0)+maj(PLANT_A0,cv_p[0],cv_p[1])+S1(e0_p)+ch(e0_p,cv_p[4],cv_p[5])-PLANT_A0)&M32
    need_odd=((Xp>>6)&1)^1
    for idx in range(2048):
      a0_c=(C9_star-projA_from_11bit(idx))&M32
      e0_c=(a0_c+C_e0)&M32
      Xc=(C_X0+S0(a0_c)+maj(a0_c,cv_p[0],cv_p[1])+S1(e0_c)+ch(e0_c,cv_p[4],cv_p[5])-a0_c)&M32
      if (Xc&0x3f) == 0x34 and ((Xc>>6)&1) == need_odd:
        tc=list(PROD_CAPS)
        tc[0 if need_odd else 1]=0
        st,which,_=run_capped_planted_window(tuple(tc),b0_p,a0_c,PLANT_U,PLANT_A2,PLANT_A3,PLANT_FIB,repeat_cv=1)
        if st == "abort" and which == (0 if need_odd else 1):
          aborts_ok += 1
        break
  pair_bm1_ok=1
  for t in range(256):
    Xv=((t * 0x01010101)&~0x7f)|0x74
    if h1_hash((Xv-0x008d17b4)&M32) != h1_hash((Xv-0x008d17f4)&M32):
      pair_bm1_ok=0
  C_base=(E9-2 * A5+S0(A4)-S1(E8)-K39[9])&M32
  out_trials=[]
  for item in req["trials"]:
    tid = item["trial"]
    seed_bytes = bytes.fromhex(item["seed"])
    words = struct.unpack(">20I", hashlib.shake_256(seed_bytes + b"r39-v2-e2e").digest(80))
    b0=list(words[:16])
    cv=compress39(IV,b0)
    C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
    C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
    C_h0=(-cv[6]-K39[1])&M32
    C9_star=(G16-s1(W14P)-C_w0)&M32
    C_X0=(G16-s1(W14P)-C_w0-C_base-C_h0)&M32
    blk=words[16]&7
    band_bs=compute_band6_bs256(cv,C_e0,C9_star,C_X0,blk)
    bs_mismatch=0
    if tid == 0:
      for lane in range(256):
        a0=(C9_star-projA_from_11bit((blk<<8)|lane))&M32
        e0=(a0+C_e0)&M32
        X_sc=(C_X0+S0(a0)+maj(a0,cv[0],cv[1])+S1(e0)+ch(e0,cv[4],cv[5])-a0)&M32
        if int((X_sc&0x3f) == 0x34) != ((band_bs>>lane)&1):
          bs_mismatch += 1
    coset_ok=1
    cur=words[17]
    for step in range(512):
      B=projB_21a_8b((cur+step * 0x9e3779b9)&M32)
      u=s0_inv(B)
      Yu=(B-u)&M32
      if (Yu&0x3f) == 0:
        fib0=0x008d17b4
        fib_t=fib0|(0xc0000000 if (words[18]&1) else 0)
        X_syn=(Yu+fib_t)&M32
        x=(X_syn-fib0)&M32
        u_rec=rec_r39_B8_b6_u6_cse(x&0x3fffffff,pack_u6(u))
        diff=(((s0(u_rec)-u_rec)&M32)-x)&M32
        fib_rec=fib0|(0xc0000000 if (diff>>30)&1 else 0)
        if u_rec != u or (diff&0xbfffffff) != 0 or fib_rec != fib_t:
          coset_ok=0
        break
    obs={
      "mem_1mib_ok": mem_1mib_ok,
      "pair_bm1_ok": pair_bm1_ok,
      "cap_aborts_13": aborts_ok,
      "planted_e2e_ok": planted_e2e_ok,
      "bs256_mismatches": bs_mismatch,
      "band6_hits_of_256": band_bs.bit_count(),
      "coset_roundtrip_ok": coset_ok,
    }
    out_trials.append({"trial": tid, "message_a_hex": None, "message_b_hex": None, "observations": obs})
  sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}, separators=(",", ":")))
if __name__ == "__main__":
  main()
