"""Organizer experiment: full <= 1 MiB Double-Claw v2 engine reference, exhaustive rec check, Window-10000 bit-exact replay, and live natural-distribution yield."""
import hashlib
import json
import struct
import sys
M32=0xFFFFFFFF
M64=0xFFFFFFFFFFFFFFFF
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
R2_MASK,R2_VAL=0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_GOOD={0x2000be60,0xe000be60,0xdfff3e60}
A21_FREE=(3,4,5,6,7,8,13,14,15,16,17)
COSETS=(
 0x008d17b4,0x008d17f4,0x008c97b4,0x008c97f4,0x008d97b4,0x008d97f4,
 0x008d15b4,0x008d15f4,0x008d1db4,0x008d1df4,0x009117b4,0x009117f4,
 0x008917b4,0x008917f4,0x008c17b4,0x008c17f4,0x008dd7b4,0x008dd7f4,
)
COSET_HI19=(
 (0x2f2bf,0x2f2b7),(0x2f2bf,0x2f2b7),(0x2f2af,0x2f2b7),(0x2f2af,0x2f2b7),
 (0x2f2c7,0x2f2c1),(0x2f2c7,0x2f2bf),(0x2f2bf,0x2f2b7),(0x2f2bf,0x2f2b7),
 (0x2f2bf,0x2f2b7),(0x2f2bf,0x2f2b7),(0x2f2bf,),(0x2f2bf,),
 (0x2f2bf,),(0x2f2bf,),(0x2f2af,),(0x2f2af,),(0x2f2c7,),(0x2f2c7,),
)
M_SLOT8=sum(1<<(14*s+8) for s in range(18))
M_TAG_EMP=sum(0xff<<(14*s) for s in range(18))
PROD_CAPS=(399000,399000,1622000,500000,250000,276000,109000,194000,291000,123000,9000,1500,128)
WIN10000_1024_C=(16219,16337,65866,20332,10002,10995,4312,7668,11431,4791,341,22,5)
STATIC_WORDS=(("BM1",8192),("BM2",4096),("TAG7_BCAST",128),("R_LUT_MASK256",6),("a3_2f2",256),("K4_Q_11",544),("CosetSched",18),("OUTBUF",8),("u_tab",16384))
PLANT_FIB=0x009117f4
PLANT_B0_HEX="eaa1e2979fd1661c88f9b2710c9ef650a91a9b0e07d02f4069c1b11d8a4691227b37cdfd287bd75ca38592a2c9d9e7334e4787c41bf884c333f7c5c7491546f3"
PLANT_MX_HEX="a9605f76ff80d934d95d68d037f66e76062bb506a66ade5eef1e368380ddf64f365d56633fbb49c343c4365196ec76c2e81e9d82aa6e62c3437687784890b65c"
PLANT_A0,PLANT_U,PLANT_A2,PLANT_A3=0xb7e9e562,0xff80d934,0x53d1c540,0x02b6838e
LANE_FREE8=[sum((1<<l) for l in range(256) if (l>>k)&1) for k in range(8)]
NLANE_FREE8=[v^M256 for v in LANE_FREE8]
def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
S1_W14,S1_W15=s1(W14P),s1(W15P)
C_BASE=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M32
E7_BASE=(A7-S0(A6)-maj(A6,A5,A4))&M32
C_E6_BASE=(A6-S0(A5))&M32
def compress39(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
 a,b,c,d,e,f,g,h=cv
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M32
  t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv+v)&M32 for iv,v in zip(cv,(a,b,c,d,e,f,g,h))]
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)]
 aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for col in range(32):
  p=next(r for r in range(col,32) if (aug[r]>>col)&1)
  aug[col],aug[p]=aug[p],aug[col]
  for r in range(32):
   if r!=col and ((aug[r]>>col)&1):aug[r]^=aug[col]
 return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
 x=0
 while y:lsb=y&-y;x^=INV_COLS[lsb.bit_length()-1];y^=lsb
 return x
def projA_from_11bit(idx):
 a=0x7ffc0e07
 for k in range(11):
  if (idx>>k)&1:a|=(1<<A21_FREE[k])
 return a
PROJA_TAB=[projA_from_11bit(i) for i in range(2048)]
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pack_u6(u):return ((u>>4)&1)|(((u>>7)&1)<<1)|(((u>>13)&1)<<2)|(((u>>22)&1)<<3)|(((u>>28)&1)<<4)|(((u>>30)&1)<<5)
def rec_core(y6,y7,y8,y9,y10,y19,y20,y21,y22,y23,y24,y25,y26,y27,y28,y29,u4,u7,u13,u22,u28,u30,one):
 u2=u13^u30;u6b=u13^u28^one;u8=u30;u11=u22^u4^u7;u20=u22^u30^one
 c7=y6&u6b;p7=y7^u7;c8=(y7&u7)|(c7&p7);p8=y8^u8;c9=(y8&u8)|(c8&p8)
 u9=c9^y9;p9=y9^u9;c10=(y9&u9)|(c9&p9);L_a=c8^u9^u11^p8
 u19=L_a;u15=L_a^u30;u1=u15^u4;c19=u15^u13^y19^one
 u5=u9^u13^u22^one;u24=u9^u13^u6b^y6;u26=u9^u30
 p19=y19^u19;c20=(y19&u19)|(c19&p19);p20=y20^u20;c21=(y20&u20)|(c20&p20)
 L_21=c21^u24^u28^u7^y21;u21=L_21;u25=L_21^u4
 p21=y21^u21;c22=(y21&u21)|(c21&p21);p22=y22^u22;c23=(y22&u22)|(c22&p22)
 u23=c23^u9^u26^u30^y23;p23=y23^u23;c24=(y23&u23)|(c23&p23)
 p24=y24^u24;c25=(y24&u24)|(c24&p24);p25=y25^u25;c26=(y25&u25)|(c25&p25)
 p26=y26^u26;c27=(y26&u26)|(c26&p26);u27=c27^u13^u2^u30^y27
 p27=y27^u27;c28=(y27&u27)|(c27&p27);p28=y28^u28;c29=(y28&u28)|(c28&p28)
 u29=c29^u15^u4^y29;u0=c21^c25^u11^u24^u4^u7^y21^y25
 K_hi=c20^c23^c24^c28^u9^u20^u26^u30^u6b^y20^y23^y24^y28;K_c7=K_hi^c7^y7
 u3=K_c7^c21^u4^y21;u10=K_c7^u13^u24^u4^u7^one;u12=c23^u13^u22^u26^y23^one
 u14=K_hi^c21^u13^u28^u7^y21^one;u16=c20^u9^u13^u20^u22^u30^u6b^y20^one
 u17=K_c7^c10^u24^u28^u4^u7^y10^one;u18=K_c7^c25^u11^u24^y25;u31=c28^c7^u13^u4^u7^y28^y7^one
 return (u0,u1,u2,u3,u4,u5,u6b,u7,u8,u9,u10,u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31)
def rec_r39_B8_b6_u6_cse(Y,u6):
 bits=rec_core((Y>>6)&1,(Y>>7)&1,(Y>>8)&1,(Y>>9)&1,(Y>>10)&1,(Y>>19)&1,(Y>>20)&1,(Y>>21)&1,(Y>>22)&1,(Y>>23)&1,(Y>>24)&1,(Y>>25)&1,(Y>>26)&1,(Y>>27)&1,(Y>>28)&1,(Y>>29)&1,u6&1,(u6>>1)&1,(u6>>2)&1,(u6>>3)&1,(u6>>4)&1,(u6>>5)&1,1)
 return sum(b<<i for i,b in enumerate(bits))
def kap_to_2f2_idx(kap):return (((kap>>30)&3)<<6)|((((kap>>12)&1)|(((kap>>14)&1)<<1)|(((kap>>15)&1)<<2))<<3)|(((kap>>2)&1)|(((kap>>3)&1)<<1)|(((kap>>7)&1)<<2))
def h1_hash(x):t1=(x<<2)&M32;return ((t1>>9)^(t1>>20))&0x1fffff
def h2_hash(x):v24=(x>>6)&0xffffff;return (v24^(v24>>5)^((v24&0x7f)<<13))&0xfffff
def f8_ok(w):return ((s0((w+0x40000000)&M32)-s0(w))&M32)==T8
def f9_ok(w):return ((s0((w+0xf7801000)&M32)-s0(w))&M32)==T9
def f10_ok(w):return ((s0((w+0xc0000000)&M32)-s0(w))&M32)==T10
def f11_ok(w):return ((s0((w+0x0601dcd4)&M32)-s0(w))&M32) in T11_GOOD
def reconstruct_pair(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4
 E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in range(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-maj(A[3+t],A[2+t],A[1+t]))&M32
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K39[t])&M32 for t in range(12)]+[W12P,W13P,W14P,W15P]
 return mx,[(mx[i]+DELTA[i])&M32 for i in range(16)]
def verify_good_pair_full(cv,mx,my):
 if any(((my[i]-mx[i])&M32)!=DELTA[i] for i in range(16)):return False
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in range(16,24):
  wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M32
  wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M32
 if wx[16]!=G16 or wx[17]!=G17 or ((wy[16]-wx[16])&M32)!=0xf7801000 or ((wy[17]-wx[17])&M32)!=0xc0000000:return False
 if any(wx[r]!=wy[r] for r in range(18,24)):return False
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in range(19):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+wx[r])&M32;t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32;A.append(a);E.append(e)
  t1p=(hp+S1(ep)+ch(ep,fp,gp)+K39[r]+wy[r])&M32;t2p=(S0(ap)+maj(ap,bp,cp))&M32
  hp,gp,fp,ep,dp,cp,bp,ap=gp,fp,ep,(dp+t1p)&M32,cp,bp,ap,(t1p+t2p)&M32
  if r==17 and ap!=a:return False
  if r==18 and (ep!=e or ((ap-a)&M32)!=0xc0000000):return False
 return A[4:8]==[A4,A5,A6,A7] and E[8:12]==[E8,E9,E10,E11] and f8_ok(mx[8]) and f9_ok(mx[9]) and f10_ok(mx[10]) and f11_ok(mx[11])
def bcast1(bit):return M256 if (bit&1) else 0
def compute_band6_bs256(cv,C_e0,C9_star,C_X0,blk):
 diff3=(C9_star&7)-7;a0_lo3_s=diff3&7;cin3=M256 if diff3>=0 else 0
 sum3=a0_lo3_s+(C_e0&7);e0_lo3_s=sum3&7;ce=M256 if ((sum3>>3)&1) else 0
 CX0_eff=(C_X0+(maj(a0_lo3_s,cv[0]&7,cv[1]&7)&7)+(ch(e0_lo3_s,cv[4]&7,cv[5]&7)&7)-a0_lo3_s+8)&0x3f
 a0=[bcast1((a0_lo3_s>>b)&1) for b in range(3)]+[0]*28;cin=cin3
 for b in range(3,31):
  cb=bcast1((C9_star>>b)&1)
  if b==12:a0[b]=(cb^M256)^cin;cin=cb|cin
  elif (9<=b<=11) or (18<=b<=30):
   a0[b]=cb^cin
   if b<30:cin=cb&cin
  elif 15<=b<=17:
   nab=((blk>>(b-15))&1)^1;tb=bcast1(((C9_star>>b)&1)^nab);gb=bcast1(((C9_star>>b)&1)&nab)
   a0[b]=tb^cin;cin=gb|(tb&cin)
  else:
   nAb=NLANE_FREE8[b-3] if b<=8 else NLANE_FREE8[6 if b==13 else 7]
   t=cb^nAb;a0[b]=t^cin;cin=(cb&nAb)|(t&cin)
 e0=[0]*31
 for b in range(3,31):
  ceb=bcast1((C_e0>>b)&1);t=a0[b]^ceb;e0[b]=t^ce
  if b<30:ce=(a0[b]&ceb)|(t&ce)
 s0a=[a0[b+2]^a0[b+13]^a0[b+22] for b in range(6)]
 s1e=[e0[b+6]^e0[b+11]^e0[b+25] for b in range(6)]
 c0x1,c0a1,c4x5=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
 mj={b:bcast1((c0a1>>b)&1)^(a0[b]&bcast1((c0x1>>b)&1)) for b in range(3,6)}
 chv={b:bcast1((cv[5]>>b)&1)^(e0[b]&bcast1((c4x5>>b)&1)) for b in range(3,6)}
 cx=[bcast1((CX0_eff>>b)&1) for b in range(6)]
 ls=[0]*6;lc=[0]*6
 for b in range(5):t=s0a[b]^s1e[b];ls[b]=t^cx[b];lc[b+1]=(s0a[b]&s1e[b])|(t&cx[b])
 ls[5]=s0a[5]^s1e[5]^cx[5];L=[ls[0],ls[1]^lc[1],0,0,0,0];c=ls[1]&lc[1]
 for b in range(2,5):t=ls[b]^lc[b];L[b]=t^c;c=(ls[b]&lc[b])|(t&c)
 L[5]=ls[5]^lc[5]^c;na3,na4,na5=a0[3]^M256,a0[4]^M256,a0[5]^M256
 t=mj[3]^chv[3];us3=t^na3;uc4=(mj[3]&chv[3])|(t&na3)
 t=mj[4]^chv[4];us4=t^na4;uc5=(mj[4]&chv[4])|(t&na4);us5=mj[5]^chv[5]^na5
 X3=L[3]^us3;c4=L[3]&us3;t4=L[4]^us4;s4=t4^uc4;c5a=(L[4]&us4)|(t4&uc4)
 X4=s4^c4;c5b=s4&c4;X5=L[5]^us5^uc5^c5a^c5b
 return (L[0]^M256)&(L[1]^M256)&L[2]&(X3^M256)&X4&X5
def stage2_q11_bs256(a2_bp,nk5_bp,valid_mask,C_w2,const2,hi19_list):
 nk2,nk3,nk5,nk7,nk9=nk5_bp;nk4=nk5^M256;nk10=nk9^M256
 u_lo=[0]*11;cw0=bcast1(C_w2&1);u_lo[0]=a2_bp[0]^cw0;ct=a2_bp[0]&cw0
 for b in range(1,11):
  cw=bcast1((C_w2>>b)&1);t=a2_bp[b]^cw;u_lo[b]=t^ct
  if b<10:ct=(a2_bp[b]&cw)|(t&ct)
 sum2=(const2&3)+3;r_lo=[bcast1(sum2&1),bcast1((sum2>>1)&1)]+[0]*9;csb=bcast1((sum2>>2)&1)
 nk_map={2:nk2,3:nk3,4:nk4,5:nk5,7:nk7,9:nk9,10:nk10}
 for b in range(2,11):
  cb=bcast1((const2>>b)&1)
  if b==6:r_lo[6]=(cb^M256)^csb;csb=cb|csb
  elif b==8:r_lo[8]=cb^csb;csb=cb&csb
  else:nkb=nk_map[b];t=cb^nkb;r_lo[b]=t^csb;csb=(cb&nkb)|(t&csb)
 R_LUT=(0,csb^M256,csb,M256)
 z_lo=[u_lo[0]^r_lo[0]]+[0]*10;c11=u_lo[0]&r_lo[0]
 for b in range(1,11):t=r_lo[b]^u_lo[b];z_lo[b]=t^c11;c11=(r_lo[b]&u_lo[b])|(t&c11)
 u18=u_lo[3]^u_lo[7]^z_lo[0];u19=u_lo[4]^u_lo[8]^z_lo[1];u20=u_lo[5]^u_lo[9]^z_lo[2];u21=u_lo[10]^u_lo[6]^z_lo[3]
 t74=u_lo[7]^z_lo[4];t85=u_lo[8]^z_lo[5];t96=u_lo[9]^z_lo[6]
 p_u25=u_lo[10]^z_lo[7];np_u25=p_u25^M256
 p_u15=t74^u_lo[5]^z_lo[8];p_u16=t85^u_lo[6]^z_lo[9];p_u17=t96^u_lo[7]^z_lo[10]
 p_u22=u_lo[1]^u18;p_u23=u19^u_lo[2];p_u24=u20^u_lo[3];p_c18=u18^u21^u_lo[4]^p_u25;p_z14=u_lo[0]^u21
 nu18=u18^M256;nu3=u_lo[3]^M256;p_s022=u_lo[8]^p_u25;np_s022=p_s022^M256
 for hi19 in hi19_list:
  r_m1=((const2>>11)-hi19-1)&0x7ffff;r_0=(r_m1+1)&0x7ffff
  R=[0]*11+[R_LUT[(((r_0>>j)&1)<<1)|((r_m1>>j)&1)] for j in range(19)]
  g18,p18=R[18]&u18,R[18]^u18;g19,p19=R[19]&u19,R[19]^u19;g20,p20=R[20]&u20,R[20]^u20;g21,p21=R[21]&u21,R[21]^u21
  c18_0=p_c18^R[18];hits=[]
  for u14_b in (0,1):
   u25=np_u25 if u14_b else p_u25;c18=(c18_0^M256) if u14_b else c18_0
   c19=g18|(c18&p18);z19=c19^p19;c20=g19|(c19&p19);z20=c20^p20;c21=g20|(c20&p20);z21=c21^p21;c22=g21|(c21&p21)
   u15=p_u15^z19;u16=p_u16^z20;u17=p_u17^z21;z14=p_z14^u17
   c14=(R[14]^z14)^(M256 if u14_b else 0);c15=(R[14]|c14) if u14_b else (R[14]&c14)
   p15=R[15]^u15;z15=c15^p15;c16=(R[15]&u15)|(c15&p15)
   p16=R[16]^u16;z16=c16^p16;c17=(R[16]&u16)|(c16&p16)
   p17=R[17]^u17;z17=c17^p17;c18_t=(R[17]&u17)|(c17&p17)
   u22=p_u22^z15;u23=p_u23^z16;u24=p_u24^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96
   u26=u22^u_lo[5]^z19;u27=u23^u_lo[6]^z20;u28=u24^u_lo[7]^z21
   p11=R[11]^u11;z11=c11^p11;c12=(R[11]&u11)|(c11&p11)
   p12=R[12]^u12;z12=c12^p12;c13=(R[12]&u12)|(c12&p12)
   p13=R[13]^u13;z13=c13^p13;c14_t=(R[13]&u13)|(c13&p13)
   u29=(nu18 if u14_b else u18)^z11;u30=u15^u19^z12;u31=u16^u20^z13
   ub=u_lo+[u11,u12,u13,bcast1(u14_b),u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31]
   bad=(c18_t^c18)|(c14_t^c14);cc=c22
   for b in range(22,29):
    pb=R[b]^ub[b];zb=cc^pb;cc=(R[b]&ub[b])|(cc&pb)
    bad|=zb^(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])
   bad|=(cc^R[29]^u29)^u_lo[4]^u15
   hit=(bad^M256)&valid_mask
   if hit:hits.append((hit,ub))
  yield hits
def build_full_tables():
 C_w11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M32
 w11_free=[b for b in range(32) if (0xe044c8aa>>b)&1]
 a3_2f2=[[] for _ in range(256)];span_kap=[0]*256
 for i in range(4096):
  w11=0x16a83640
  for k in range(12):
   if (i>>k)&1:w11|=(1<<w11_free[k])
  if not f11_ok(w11):continue
  e7=(C_w11-w11)&M32
  if (e7&R2_MASK)!=R2_VAL:continue
  a3=(e7-E7_BASE)&M32;c6=(C_E6_BASE-maj(A5,A4,a3))&M32
  kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K39[10])&M32
  if ((kap>>11)&0x7ff00)!=0x2f200:continue
  si=kap_to_2f2_idx(kap);span_kap[si]=kap;a3_2f2[si].append((e7,a3))
 a3_sorted=[[a3 for _,a3 in sorted(v)] for v in a3_2f2]
 trans=[[0]*16 for _ in range(64)]
 for cfg in range(64):
  ba4,ba3,bc6,be8,be7,bf=(cfg>>5)&1,(cfg>>4)&1,(cfg>>3)&1,(cfg>>2)&1,(cfg>>1)&1,cfg&1
  m0=ba4&ba3;m1=ba4|ba3
  for nxt in range(1,16):
   cur=0
   for ce in (0,1):
    for br in (0,1):
     for v in (0,1):
      s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
      if (d&1)==bf and ((nxt>>(((s6>>1)<<1)|(1 if d<0 else 0)))&1):cur|=1<<((ce<<1)|br);break
   trans[cfg][nxt]=cur
 sched=[];q11_blks=[]
 for ci in range(18):
  fib0=COSETS[ci];hi_list=COSET_HI19[ci];pairs=set()
  for si in range(256):
   kap=span_kap[si];hi19=(kap>>11)&0x7ffff
   if hi19 not in hi_list:continue
   k11=kap&0x7ff
   for a3 in a3_sorted[si]:
    e7=(a3+E7_BASE)&M32;e7_b30=(e7>>30)&1;c6=(C_E6_BASE-maj(A5,A4,a3))&M32
    cfgs=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)|((fib0>>b)&1) for b in range(30)]
    for fi in (0,1):
     fib=fib0|(0xc0000000 if fi else 0);nxt=0xf
     for b in (31,30):
      ba4,ba3,bc6,be8,be7,bf=(A4>>b)&1,(a3>>b)&1,(c6>>b)&1,(E8>>b)&1,(e7>>b)&1,(fib>>b)&1
      cur=0;m0=ba4&ba3;m1=ba4|ba3
      for ce in (0,1):
       for br in (0,1):
        for v in (0,1):
         s6=v+bc6+ce
         if b==30 and (s6&1)!=e7_b30:continue
         d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
         if (d&1)==bf and ((nxt>>(((s6>>1)<<1)|(1 if d<0 else 0)))&1):cur|=1<<((ce<<1)|br);break
      nxt=cur
     if not nxt:continue
     reach=[0]*31;reach[30]=nxt
     for b in range(29,-1,-1):
      nxt=trans[cfgs[b]][nxt];reach[b]=nxt
      if not nxt:break
     if not (reach[0]&1):continue
     stack=[(0,0,0,0)]
     while stack:
      b,a2,ce,br=stack.pop()
      if b==11:pairs.add((k11<<11)|a2);continue
      cfg=cfgs[b];ba4,ba3,bc6,be8,be7,bf=(cfg>>5)&1,(cfg>>4)&1,(cfg>>3)&1,(cfg>>2)&1,(cfg>>1)&1,cfg&1
      rn=reach[b+1];m0=ba4&ba3;m1=ba4|ba3
      for v in (0,1):
       s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
       if (d&1)==bf:
        st2=((s6>>1)<<1)|(1 if d<0 else 0)
        if (rn>>st2)&1:stack.append((b+1,a2|(v<<b),s6>>1,1 if d<0 else 0))
  sp=sorted(pairs);nb=(len(sp)+255)//256;sched.append((fib0,hi_list,len(q11_blks),nb))
  for bi in range(nb):
   chunk=sp[bi*256:(bi+1)*256];a2b=[0]*11;nkf=[0]*5;val=0
   for lane,pk in enumerate(chunk):
    bit=1<<lane;val|=bit;a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff
    for b in range(11):
     if (a2>>b)&1:a2b[b]|=bit
    for k,bp in enumerate((2,3,5,7,9)):
     if (nk>>bp)&1:nkf[k]|=bit
   q11_blks.append((a2b,nkf,val))
 B0=projB_21a_8b(0);u0=s0_inv(B0);fb=[b for b in range(32) if (0xf77be9f9>>b)&1]
 B_bas=[projB_21a_8b(1<<b)^B0 for b in fb];u_bas=[s0_inv(v) for v in B_bas]
 rhs=(B0^u0)&0x3f;eq=[(B_bas[i]^u_bas[i])&0x3f for i in range(24)]
 rows=[sum((1<<c) for c in range(24) if (eq[c]>>r)&1)|(((rhs>>r)&1)<<24) for r in range(6)]
 pivs=[]
 for r in range(6):
  pc=next(c for c in range(24) if (rows[r]>>c)&1);pivs.append(pc)
  for r2 in range(6):
   if r2!=r and ((rows[r2]>>pc)&1):rows[r2]^=rows[r]
 fcols=[c for c in range(24) if c not in pivs]
 xp=sum((1<<pc) for r,pc in enumerate(pivs) if (rows[r]>>24)&1)
 Bp,up=B0,u0
 for c in range(24):
  if (xp>>c)&1:Bp^=B_bas[c];up^=u_bas[c]
 nB,nU=[],[]
 for fc in fcols:
  bv,uv=B_bas[fc],u_bas[fc]
  for r,pc in enumerate(pivs):
   if (rows[r]>>fc)&1:bv^=B_bas[pc];uv^=u_bas[pc]
  nB.append(bv);nU.append(uv)
 B_lo=[];U_lo=[]
 for b in range(32):
  mB=mU=0
  for k in range(8):
   if (nB[k]>>b)&1:mB^=LANE_FREE8[k]
   if (nU[k]>>b)&1:mU^=LANE_FREE8[k]
  B_lo.append(mB);U_lo.append(mU)
 rec_ex_err=0;curB,curU=Bp,up
 for hi in range(1,1025):
  Bb=[B_lo[b]^(M256 if (curB>>b)&1 else 0) for b in range(32)]
  Ub=[U_lo[b]^(M256 if (curU>>b)&1 else 0) for b in range(32)]
  Yb=[0]*30;br=0
  for b in range(6,30):
   t=Bb[b]^Ub[b];Yb[b]=t^br
   if b<29:br=((Bb[b]^M256)&Ub[b])|((t^M256)&br)
  rec=rec_core(Yb[6],Yb[7],Yb[8],Yb[9],Yb[10],Yb[19],Yb[20],Yb[21],Yb[22],Yb[23],Yb[24],Yb[25],Yb[26],Yb[27],Yb[28],Yb[29],Ub[4],Ub[7],Ub[13],Ub[22],Ub[28],Ub[30],M256)
  for b in range(32):
   if rec[b]!=Ub[b]:rec_ex_err+=1
  if hi<1024:
   bit=(hi&-hi).bit_length()-1;curB^=nB[8+bit];curU^=nU[8+bit]
 raw=[[] for _ in range(16384)];curB,curU=Bp,up
 for g in range(1,1<<18):
  Y=(curB-curU)&M32;raw[(Y>>6)&0x3fff].append(((curB&0xf77be9f9)<<13)|(((Y>>23)&0x7f)<<6)|pack_u6(curU))
  bit=(g&-g).bit_length()-1;curB^=nB[bit];curU^=nU[bit]
 Y=(curB-curU)&M32;raw[(Y>>6)&0x3fff].append(((curB&0xf77be9f9)<<13)|(((Y>>23)&0x7f)<<6)|pack_u6(curU))
 bm1=bytearray(1<<21);bm2=bytearray(1<<20);utab=[None]*16384;n_stored=0
 for bk,lst in enumerate(raw):
  if len(lst)>18:lst.sort();lst=lst[:18]
  n_stored+=len(lst);d=[]
  for pk in lst:
   base=pk>>13;B=projB_21a_8b(base);Yv=(B-s0_inv(B))&M32
   bm1[h1_hash(Yv)]=1;bm2[h2_hash(Yv)]=1;d.append(((pk>>6)&0x7f,pk&0x3f))
  utab[bk]=d
 del raw
 return a3_sorted,sched,q11_blks,bm1,bm2,utab,n_stored,rec_ex_err
def run_one_cv(b0,tables,st,caps):
 a3_2f2,sched,q11_blks,bm1,bm2,utab=tables
 cv=compress39(IV,b0)
 C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
 C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
 C_h0=(-cv[6]-K39[1])&M32;C9_star=(G16-S1_W14-C_w0)&M32;C_X0=(G16-S1_W14-C_w0-C_BASE-C_h0)&M32
 for blk in range(8):
  bm=compute_band6_bs256(cv,C_e0,C9_star,C_X0,blk)
  while bm:
   lsb=bm&-bm;lane=lsb.bit_length()-1;bm^=lsb
   a0_s=(C9_star-PROJA_TAB[(blk<<8)|lane])&M32;e0_s=(a0_s+C_e0)&M32
   s0a_s=S0(a0_s);maja_s=maj(a0_s,cv[0],cv[1]);s1e_s=S1(e0_s);che_s=ch(e0_s,cv[4],cv[5])
   X_val=(C_X0+s0a_s+maja_s+s1e_s+che_s-a0_s)&M32;bm1_mask=0
   if (X_val>>6)&1:
    if st[0]>=caps[0]:return (-1,0)
    st[0]+=1
    for p in range(9):
     if bm1[h1_hash((X_val-COSETS[2*p])&M32)]:bm1_mask|=(3<<(2*p))
   else:
    if st[1]>=caps[1]:return (-2,0)
    st[1]+=1
    for ci in range(18):
     if bm1[h1_hash((X_val-COSETS[ci])&M32)]:bm1_mask|=(1<<ci)
   while bm1_mask:
    if st[2]>=caps[2]:return (-3,0)
    st[2]+=1
    cl=bm1_mask&-bm1_mask;ci=cl.bit_length()-1;bm1_mask^=cl
    fib0,hi_list,blk_st,nb=sched[ci];x=(X_val-fib0)&M32
    if not bm2[h2_hash(x)]:continue
    if st[3]>=caps[3]:return (-4,0)
    st[3]+=1
    t7=(x>>23)&0x7f;hits_slot=[u6 for tg,u6 in utab[(x>>6)&0x3fff] if tg==t7]
    if not hits_slot:continue
    if st[4]>=caps[4]:return (-5,0)
    st[4]+=1
    for u6 in hits_slot:
     if st[5]>=caps[5]:return (-6,0)
     st[5]+=1
     u=rec_r39_B8_b6_u6_cse(x&0x3fffffff,u6);diff=(((s0(u)-u)&M32)-x)&M32
     if (diff&0xbfffffff)!=0:continue
     if st[6]>=caps[6]:return (-7,0)
     st[6]+=1
     fib=fib0|(0xc0000000 if (diff>>30) else 0)
     h_a0=(C_h0-s0a_s-maja_s-s1e_s-che_s)&M32
     a1=(u-h_a0)&M32;e1=(cv[2]+a1-s0a_s-maja_s)&M32
     C_w2=(-S0(a1)-maj(a1,a0_s,cv[0])-cv[5]-S1(e1)-ch(e1,e0_s,cv[4])-K39[2])&M32
     const2=(G17-S1_W15-u-C_w2)&M32;seen=set()
     for bi in range(nb):
      if st[7]>=caps[7]:return (-8,0)
      st[7]+=1
      a2b,nkf,val=q11_blks[blk_st+bi]
      for hits in stage2_q11_bs256(a2b,nkf,val,C_w2,const2,hi_list):
       if st[8]>=caps[8]:return (-9,0)
       st[8]+=1
       for hit,ub in hits:
        while hit:
         if st[9]>=caps[9]:return (-10,0)
         st[9]+=1
         lb2=hit&-hit;ln=lb2.bit_length()-1;hit^=lb2
         y=sum((((ub[b]>>ln)&1)<<b) for b in range(32))
         a2=(y-C_w2)&M32;kap_req=(const2-((s0(y)-y)&M32))&M32
         if not f10_ok((kap_req-a2)&M32):continue
         if st[10]>=caps[10]:return (-11,0)
         st[10]+=1
         for a3 in a3_2f2[kap_to_2f2_idx(kap_req)]:
          e7=(a3+E7_BASE)&M32;e6=(a2+C_E6_BASE-maj(A5,A4,a3))&M32
          if ((e6>>30)&1)!=((e7>>30)&1):continue
          if ((maj(A4,a3,a2)-ch(E8,e7,e6))&M32)!=fib:continue
          if st[11]>=caps[11]:return (-12,0)
          st[11]+=1
          if (a2,a3) in seen:continue
          seen.add((a2,a3))
          e4=(a0_s+A4-S0(a3)-maj(a3,a2,a1))&M32;e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M32
          w8=(E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M32
          if not f8_ok(w8):continue
          if st[12]>=caps[12]:return (-13,0)
          st[12]+=1
          mx,my=reconstruct_pair(cv,a0_s,a1,a2,a3)
          return (1,int(not verify_good_pair_full(cv,mx,my)))
 return (0,0)
def splitmix64(x):
 x=(x+0x9e3779b97f4a7c15)&M64;z=x
 z=((z^(z>>30))*0xbf58476d1ce4e5b9)&M64
 z=((z^(z>>27))*0x94d049bb133111eb)&M64
 return x,(z^(z>>31))&M64
def main():
 req=json.loads(sys.stdin.read())
 static_bytes=sum(w*32 for _,w in STATIC_WORDS)
 mem_1mib_ok=int(static_bytes==948224 and static_bytes+22028<=(1<<20))
 a3_2f2,sched,q11_blks,bm1,bm2,utab,n_stored,rec_ex_err=build_full_tables()
 tables=(a3_2f2,sched,q11_blks,bm1,bm2,utab)
 tables_ok=int(len(q11_blks)==32 and n_stored==250888 and rec_ex_err==0)
 b0_p=list(struct.unpack(">16I",bytes.fromhex(PLANT_B0_HEX)))
 st_p=[0]*13
 r_p1,vf_p1=run_one_cv(b0_p,tables,st_p,PROD_CAPS)
 r_p2,vf_p2=run_one_cv(b0_p,tables,st_p,PROD_CAPS)
 planted_e2e_ok=int(r_p1==1 and r_p2==1 and vf_p1==0 and vf_p2==0 and st_p[12]==2)
 aborts_ok=0
 for ci in range(13):
  tc=list(PROD_CAPS);tc[ci]=0;st_t=[0]*13
  rc,_=run_one_cv(b0_p,tables,st_t,tuple(tc))
  if rc==-(ci+1):aborts_ok+=1
 pair_bm1_ok=int(all(h1_hash(((((t*0x01010101)&~0x7f)|0x74)-0x008d17b4)&M32)==h1_hash(((((t*0x01010101)&~0x7f)|0x74)-0x008d17f4)&M32) for t in range(256)))
 st_w=[0]*13;vf_w=0
 rng=(0x5233395632434c57^((10000*0x9e3779b97f4a7c15)&M64))&M64
 for _ in range(1024):
  b0=[0]*16
  for i in range(8):rng,r=splitmix64(rng);b0[2*i]=r&M32;b0[2*i+1]=(r>>32)&M32
  _,vf=run_one_cv(b0,tables,st_w,PROD_CAPS);vf_w+=vf
 win10000_exact_ok=int(tuple(st_w)==WIN10000_1024_C and vf_w==0)
 out_trials=[]
 st_nat=[0]*13
 for item in req["trials"]:
  tid=item["trial"];seed_bytes=bytes.fromhex(item["seed"])
  words=struct.unpack(">66I",hashlib.shake_256(seed_bytes+b"r39-v2-e2e").digest(264))
  b0=list(words[:16]);cv=compress39(IV,b0)
  C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
  C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
  C_h0=(-cv[6]-K39[1])&M32;C9_star=(G16-S1_W14-C_w0)&M32;C_X0=(G16-S1_W14-C_w0-C_BASE-C_h0)&M32
  blk=words[64]&7;band_bs=compute_band6_bs256(cv,C_e0,C9_star,C_X0,blk);bs_mismatch=0
  if tid==0:
   for lane in range(256):
    a0=(C9_star-PROJA_TAB[(blk<<8)|lane])&M32;e0=(a0+C_e0)&M32
    X_sc=(C_X0+S0(a0)+maj(a0,cv[0],cv[1])+S1(e0)+ch(e0,cv[4],cv[5])-a0)&M32
    if int((X_sc&0x3f)==0x34)!=((band_bs>>lane)&1):bs_mismatch+=1
  nat_g=nat_vf=0
  for k in range(4):
   rc,vf=run_one_cv(list(words[16*k:16*(k+1)]),tables,st_nat,PROD_CAPS)
   if rc==1:nat_g+=1
   nat_vf+=vf
  obs={
   "mem_1mib_ok": mem_1mib_ok,"tables_ex_262144_ok": tables_ok,"pair_bm1_ok": pair_bm1_ok,
   "cap_aborts_13": aborts_ok,"planted_e2e_ok": planted_e2e_ok,"win10000_1024_13exact": win10000_exact_ok,
   "bs256_mismatches": bs_mismatch,"band6_hits_of_256": band_bs.bit_count(),
   "nat_live_cvs": 4,"nat_live_good": nat_g,"nat_live_vfail": nat_vf,
  }
  out_trials.append({"trial": tid,"message_a_hex": None,"message_b_hex": None,"observations": obs})
 sys.stdout.write(json.dumps({"schema_version": 1,"trials": out_trials},separators=(",",":")))
if __name__ == "__main__":
 main()
