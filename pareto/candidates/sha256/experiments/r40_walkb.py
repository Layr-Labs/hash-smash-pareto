#!/usr/bin/env python3
"""SHA-256 R40 Truncated-State Walk-B (d=7, PH=41657, n_regs=1363, W_W=32, Phase R0/R WALK_STEP_1 mini-DP)."""
from decimal import Decimal as Dm,getcontext
import hashlib,json,math,struct,sys
getcontext().prec=60
M8,M16,M32,M64,M256=0xFF,0xFFFF,0xFFFFFFFF,0xFFFFFFFFFFFFFFFF,(1<<256)-1
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K40=(
 0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
 0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
 0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
 0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
 0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,
)
B0_IDX=3817273230
VAR384=102
D_DROP=7
W_W,W_R=32,1
NR0,NR1,NR2,NR4=29,32,90,3
NIN=257+NR0+NR1+NR2+NR4
ACC_SLOT=NIN-1
TAPS=((13,9,1),(18,28,1),(28,21,0))
P_TAP_NUM=195220145
PM=(1<<30)|(1<<3)|(1<<8)
P0_SLOT=256
P1_SLOT=P0_SLOT+NR0
P2_SLOT=P1_SLOT+NR1
P4_SLOT=P2_SLOT+NR2
JS_A32=2
B0_PREPROC_COMPRESSIONS=1<<32
_S0S1_RAW=(
 "1115200a131521220b16241412162526220c0b0d25290e192b1715192c2d161a2f0f181a30310e10"
 "2c333111191b3612131e381c1a1e393a1b1f3c141d1f3d3e39223e16021e42170002434403184601"
 "031f47484419473102044c1b03074e1c05074f50081d520604085354501e533e0709080a090b0a0c"
 "0c0e0d0f0f1110124e1254130509621406112164240752170c1d6768090d6a182b0a3024101b6e0c"
 "0d11701c6812725c380f3d6e20002601433846142d042f05171b7c064f4652193a093c0a0b1c8200"
 "6801420d480e040f0510"
)
_W14_S0S1_RAW=(
 "0709080a090b0a0c0b0d0c0e0d0f0e100f1107121012081309140a1511151216131714181519161a"
 "171b0b1c0c1d071e0d1e171e081f0e1f181f2d133d2e3d231416400d2f0b4240422917194510320e"
 "4745472d1c1e4a150f1a4c0b4c184e334e281d1f51161a1e53095313554a554c0819581d101b5a0c"
 "1b1f5c0a5c145e515e5a0918610d0817630c0718651c121d670e0d1c691112196b1b"
)
_W23_S0S1_RAW=(
 "0709080a090b0a0c0b0d0c0e0d0f0e100f11101212162a0114162c0d1b1f2e0a1d1f3016101b320c"
 "2e1434303432071237032a0b392c3937171b3c0632193e3c3e2905094114051a4316411e45204543"
 "0e1d48120a194a0e06084c1f0a154e06111550004e13525052231517550e0419571504085913591d"
 "5b4c5b570d185e090f1a600b181c62071a1c641362116664665e0305691c02046b1b14186d031317"
 "6f02131e710f0c1773081618750f011f771802197900031a7b011c1e7d1500177f1e"
)
def _parse_steps(raw_hex):
 b=bytes.fromhex(raw_hex)
 return tuple((b[i],b[i+1]) for i in range(0,len(b),2))
S0S1_STEPS=_parse_steps(_S0S1_RAW)
W14_S0S1_STEPS=_parse_steps(_W14_S0S1_RAW)
W23_S0S1_STEPS=_parse_steps(_W23_S0S1_RAW)
def _s0(x):return ((x>>7|x<<25)^(x>>18|x<<14)^(x>>3))&M32
def _s1(x):return ((x>>17|x<<15)^(x>>19|x<<13)^(x>>10))&M32
def _S0(x):return ((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&M32
def _S1(x):return ((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&M32
def _ch(x,y,z):return z^(x&(y^z))
def _maj(x,y,z):return (x&y)|(z&(x|y))
def _c40k(cv,kw):
 m=M32;a,b,c,d,e,f,g,h=cv
 for kt in kw:
  t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+kt)&m
  t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&m,c,b,a,(t1+t2)&m
 return ((a+cv[0])&m,(b+cv[1])&m,(c+cv[2])&m,(d+cv[3])&m,
   (e+cv[4])&m,(f+cv[5])&m,(g+cv[6])&m,(h+cv[7])&m)
def _expw(w16):
 w=list(w16);m=M32
 for t in range(16,40):
  x=w[t-2];y=w[t-15]
  w.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))
     +w[t-7]
     +(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))
     +w[t-16])&m)
 return tuple((K40[t]+w[t])&m for t in range(40))
def compress40(cv,w16):return _c40k(cv,_expw(w16))
_PAD128_W=struct.unpack(">16I",b"\x80"+b"\x00"*55+struct.pack(">Q",128*8))
_PK40=_expw(_PAD128_W)
def sha256_r40_digest(msg_bytes):
 if len(msg_bytes)==128:
  return struct.pack(">8I", *_c40k(compress40(compress40(IV, struct.unpack(">16I", msg_bytes[:64])),
             struct.unpack(">16I",msg_bytes[64:])),_PK40))
 pad=msg_bytes+b"\x80"+b"\x00"*((55-len(msg_bytes))%64)+struct.pack(">Q",len(msg_bytes)*8)
 cv=IV
 for off in range(0,len(pad),64):cv=compress40(cv,struct.unpack(">16I",pad[off:off+64]))
 return struct.pack(">8I",*cv)
CAPW=(
 256,256,256,0,768,6137,
 64,64,64,314,314,127,253,192,
 32,32,32,0,154,154,63,63,125,96,137,489,
 16,8,
 1,1,1,0,
)
class Mach:
 __slots__=("c","check","z_wire")
 def __init__(self,check=False):self.c=[0]*len(CAPW);self.check=check;self.z_wire=0
 def _c(self,v):
  if self.check:assert not v
 def reset(self):self.c=[0]*len(CAPW);self.z_wire=0
 def total_gates(self):return sum(a*b for a,b in zip(self.c,CAPW))
 def rotr256_1(self,a):self._c(a>>256);self.z_wire+=1;return ((a>>1)|((a&1)<<255))&M256
 def br64(self,cond):self._c(cond>>1);self.c[13]+=1;return cond
 def xor32(self,a,b):self._c((a|b)>>32);self.c[14]+=1;return a^b
 def and32(self,a,b):self._c((a|b)>>32);self.c[15]+=1;return a&b
 def or32(self,a,b):self._c((a|b)>>32);self.c[16]+=1;return a|b
 def not32(self,a):self._c(a>>32);self.c[17]+=1;return a^M32
 def andn32(self,a,b):self._c((a|b)>>32);self.c[17]+=1;self.c[15]+=1;return a&(b^M32)
 def add32(self,a,b):self._c((a|b)>>32);self.c[18]+=1;return (a+b)&M32
 def sub32(self,a,b):self._c((a|b)>>32);self.c[19]+=1;return (a-b)&M32
 def eq32(self,a,b):self._c((a|b)>>32);self.c[20]+=1;return 1 if a==b else 0
 def ne32(self,a,b):self._c((a|b)>>32);self.c[21]+=1;return 1 if a!=b else 0
 def ult32(self,a,b):self._c((a|b)>>32);self.c[22]+=1;return 1 if a<b else 0
 def sel32(self,cond,a,b):self._c((cond>>1)|((a|b)>>32));self.c[23]+=1;return a if cond else b
 def ctz32(self,a):self._c(not(0<a<=M32));self.c[24]+=1;return (a&-a).bit_length()-1
 def shl32(self,a,sh):self._c((a>>32)|(sh>>5));self.c[25]+=1;return (a<<sh)&M32
 def ror32(self,a,n):self._c(a>>32);self.z_wire+=1;return ((a>>n)|(a<<(32-n)))&M32
 def shr32(self,a,n):self._c(a>>32);self.z_wire+=1;return a>>n
 def or16(self,a,b):self._c((a|b)>>16);self.c[26]+=1;return a|b
 def or8(self,a,b):self._c((a|b)>>8);self.c[27]+=1;return a|b
 def xor1(self,a,b):self._c((a|b)>>1);self.c[28]+=1;return a^b
 def and1(self,a,b):self._c((a|b)>>1);self.c[29]+=1;return a&b
 def or1(self,a,b):self._c((a|b)>>1);self.c[30]+=1;return a|b
 def not1(self,a):self._c(a>>1);self.c[31]+=1;return a^1
 def andn1(self,a,b):self._c((a|b)>>1);self.c[31]+=1;self.c[29]+=1;return a&(b^1)
 def or_fold32(self,x):
  a=self.or16(x&M16,x>>16)
  b=self.or8(a&M8,a>>8)
  r=b&1
  for k in range(1,8):r=self.or1(r,(b>>k)&1)
  return r
def tz32(v):
 v&=M32
 return 32 if v==0 else((v&-v).bit_length()-1)
def a2cc(v):
 v&=M32
 if v==0:return 0
 tz=tz32(v)
 return 0 if tz==31 else(2*(30-tz)+1)
def brc(val,max_r):return min((a2cc((val-r)&M32),r,(val-r)&M32) for r in range(max_r+1))
def variant384_params(vi):
 fa6=vi&1;vi>>=1;fa5=vi&1;vi>>=1;fe5=vi&1;vi>>=1
 fr9=vi&1;vi>>=1;r9=vi&1;vi>>=1;fC=vi&1;vi>>=1
 rc=vi%3;mode=vi//3
 C=(((-K40[10]+rc) if mode==0 else(-K40[11]+rc))^(fC<<31))&M32
 e6=(-(C+K40[9]-r9-(fr9<<31)))&M32
 e5=(-(_S1(C)+_ch(C,C,e6)+K40[8]-(fe5<<31)))&M32
 a5=fa5<<31;a6=fa6<<31
 a4=(C+_maj(0,a6,a5))&M32
 a3=(C+_S0(a6)+_maj(a6,a5,a4))&M32
 a2=(e6-a6+_S0(a5)+_maj(a5,a4,a3))&M32
 a1=(e5-a5+_S0(a4)+_maj(a4,a3,a2))&M32
 return {
  "mode":mode,"rc":rc,"fC":fC,"r9":r9,"fr9":fr9,"fe5":fe5,
  "fa5":fa5,"fa6":fa6,"C":C,"a_tgt":(a1,a2,a3,a4,a5,a6,0,0),
 }
_VP=variant384_params(VAR384)
_FL=(_VP["fe5"]^_VP["fa5"])<<31
_R9=_VP["r9"]
def cpplan(b0_idx=B0_IDX,var384=VAR384):
 b0_w=tuple([0]*14+[(b0_idx>>32)&M32,b0_idx&M32])
 b0_bytes=struct.pack(">16I",*b0_w)
 cv1=compress40(IV,b0_w)
 vp=variant384_params(var384);a_tgt=vp["a_tgt"]
 A=[cv1[3],cv1[2],cv1[1],cv1[0]];E=[cv1[7],cv1[6],cv1[5],cv1[4]]
 w_pre=[]
 for r in range(8):
  a,b,c,d=A[r+3],A[r+2],A[r+1],A[r]
  e,f,g,h=E[r+3],E[r+2],E[r+1],E[r]
  t1=(a_tgt[r]-(_S0(a)+_maj(a,b,c)))&M32
  w_pre.append((t1-h-_S1(e)-_ch(e,f,g)-K40[r])&M32)
  A.append(a_tgt[r]);E.append((d+t1)&M32)
 w_pre=tuple(w_pre)
 cw_msg={t:(_s0(w_pre[t-15])+w_pre[t-16])&M32 for t in range(16,23)}
 cw_msg[23]=w_pre[7]
 k_eff={
  10:0 if vp["mode"]==0 else(vp["C"]+K40[10])&M32,
  11:0 if vp["mode"]==1 else(vp["C"]+K40[11])&M32,
 }
 for k in range(12,16):k_eff[k]=K40[k]
 best1623=min(
  (a2cc((cw_msg[16]-r16)&M32)+min(brc(K40[16],4)[0],brc((K40[16]+cw_msg[16]-r16)&M32,4)[0])
   +a2cc(((cw_msg[23] if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23)&M32)
   +min(brc(K40[23],4)[0],brc((K40[23]+((cw_msg[23] if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23))&M32,4)[0]),
   r16,(cw_msg[16]-r16)&M32,m23,r23,(((cw_msg[23] if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23)&M32))
  for r16 in (0,1) for m23 in (0,1) for r23 in (0,1,2)
 )
 _,r16_o,rem16_o,m23_o,r23_o,rem23_o=best1623
 _,cin35,delta35,rem35=min(
  (a2cc((K40[35]-ct-dl)&M32),ct,dl,(K40[35]-ct-dl)&M32)
  for ct in range(4) for dl in range(2)
 )
 tp={}
 for t,j,iv in TAPS:
  _,ct,dl,rem=min((a2cc((K40[t]-c-d)&M32),c,d,(K40[t]-c-d)&M32) for c in range(4) for d in range(2))
  tp[t]=(ct,dl,rem,j,iv)
 return {
  "tp":tp,"b0_idx":b0_idx,"var384":var384,"b0_w":b0_w,"b0_bytes":b0_bytes,
  "cv1":cv1,"vp":vp,"w_pre":w_pre,"cw_msg":cw_msg,"k_eff":k_eff,
  "r16":r16_o,"rem16":rem16_o,"m23":m23_o,"r23":r23_o,"rem23":rem23_o,
  "cin35":cin35,"delta35":delta35,"rem35":rem35,
  "st8_a":tuple(A[11:7:-1]),"st8_e":tuple(E[11:7:-1]),
 }
OP_XOR,OP_AND,OP_OR,OP_ANDN=0,1,2,3
def _verify_slp(steps,zero_lo=0,s0_bits=32):
 mask=((1<<32)-1)^((1<<zero_lo)-1)
 m_s0=[(((1<<((i+7)&31))^(1<<((i+18)&31))^((1<<(i+3)) if i+3<32 else 0))&mask) for i in range(s0_bits)]
 m_s1=[(((1<<((i+17)&31))^(1<<((i+19)&31))^((1<<(i+10)) if i+10<32 else 0))&mask) for i in range(32)]
 vals=[1<<i for i in range(32)]
 v2i={vals[i]:i for i in range(32)}
 for idx,(a,b) in enumerate(steps):v=vals[a]^vals[b];vals.append(v);v2i[v]=32+idx
 s0_i=[v2i[m] if m else-1 for m in m_s0]
 s1_i=[v2i[m] if m else-1 for m in m_s1]
 need={x for x in s1_i if x>=32}
 for i in range(len(steps)-1,-1,-1):
  if (32+i) in need:
   a,b=steps[i]
   if a>=32:need.add(a)
   if b>=32:need.add(b)
 return s0_i,s1_i,[i for i in range(len(steps)) if (32+i) in need],[i for i in range(len(steps)) if (32+i) not in need]
class BitDAG:
 def __init__(self):self.ops=[];self.cse={};self.cap_s0=None
 def cbit(self,b):return (-1,1 if b else 0)
 def inv(self,w):return (w[0],w[1]^1)
 def _emit(self,op,n1,n2):
  if op in (OP_XOR,OP_AND,OP_OR) and n1>n2:n1,n2=n2,n1
  key=(op,n1,n2)
  if key in self.cse:return self.cse[key]
  nid=NIN+len(self.ops);self.ops.append(key);self.cse[key]=nid;return nid
 def X(self,a,b):
  if a[0]==-1:return b if a[1]==0 else self.inv(b)
  if b[0]==-1:return a if b[1]==0 else self.inv(a)
  if a[0]==b[0]:return (-1,a[1]^b[1])
  return (self._emit(OP_XOR,a[0],b[0]),a[1]^b[1])
 def A(self,a,b):
  if a[0]==-1:return (-1,0) if a[1]==0 else b
  if b[0]==-1:return (-1,0) if b[1]==0 else a
  if a[0]==b[0]:return a if a[1]==b[1] else(-1,0)
  if a[1]==0 and b[1]==0:return (self._emit(OP_AND,a[0],b[0]),0)
  if a[1]==1 and b[1]==1:return (self._emit(OP_OR,a[0],b[0]),1)
  return (self._emit(OP_ANDN,a[0],b[0]),0) if a[1]==0 else(self._emit(OP_ANDN,b[0],a[0]),0)
 def O(self,a,b):return self.inv(self.A(self.inv(a),self.inv(b)))
 def s1_bit(self,w,i):
  b=self.X(w[(i+17)&31],w[(i+19)&31])
  return self.X(b,w[i+10]) if i+10<32 else b
 def s0_bit(self,w,i):
  b=self.X(w[(i+7)&31],w[(i+18)&31])
  return self.X(b,w[i+3]) if i+3<32 else b
 def S1_bit(self,w,i):return self.X(self.X(w[(i+6)&31],w[(i+11)&31]),w[(i+25)&31])
 def S0_bit(self,w,i):return self.X(self.X(w[(i+2)&31],w[(i+13)&31]),w[(i+22)&31])
 def S0p(self,w,i):self.pw=self.X(w[(i+13)&31],w[(i+22)&31]);return self.X(w[(i+2)&31],self.pw)
 def S0w(self,w):return [self.S0_bit(w,i) for i in range(32)]
 def S1w(self,w):return [self.S1_bit(w,i) for i in range(32)]
 def fa(self,a,b,c):
  if c[0]==-1:return (self.X(a,b),self.A(a,b)) if c[1]==0 else(self.inv(self.X(a,b)),self.O(a,b))
  if b[0]==-1:return self.fa(a,c,b)
  if a[0]==-1:return self.fa(b,c,a)
  t1=self.X(a,c);t2=self.X(b,c);return self.X(a,t2),self.X(c,self.A(t1,t2))
 def add2(self,a,b,cin=0):
  out=[None]*32;c=self.cbit(cin)
  for i in range(31):out[i],c=self.fa(a[i],b[i],c)
  out[31]=self.X(self.X(a[31],b[31]),c);return out
 def add2c(self,a,cval):
  cval&=M32
  if cval==0:return a
  out=list(a);tz=tz32(cval);out[tz]=self.inv(a[tz])
  if tz==31:return out
  c=a[tz]
  for i in range(tz+1,31):
   if (cval>>i)&1:out[i]=self.inv(self.X(a[i],c));c=self.O(a[i],c)
   else:out[i]=self.X(a[i],c);c=self.A(a[i],c)
  out[31]=self.X(a[31],c)
  if (cval>>31)&1:out[31]=self.inv(out[31])
  return out
 def add2c_hint(self,a,cval):
  cval&=M32;out=self.add2c(a,cval)
  if cval==0:return out,None
  tz=tz32(cval)
  if tz>=30:return out,None
  return out,(tz,a[tz+1] if ((cval>>(tz+1))&1) else self.inv(a[tz+1]))
 def a3c(self,x,y,z,u,U,need_u=True):return self.add3_col_w5(x,self.X(x,y),z,u,U,need_u)
 def add3_col_w5(self,x,w5,z,u,U,need_u=True):
  X,O,inv=self.X,self.O,self.inv
  w6=X(z,w5);s=X(U,w6);w9=X(u,w6);w10=O(U,inv(w9));w11=O(w5,X(x,z))
  return s,(X(w6,inv(w10)) if need_u else self.cbit(0)),X(w10,inv(w11))
 def a5_col(self,hi,ui,cb,u_cs,U_cs,need_u=True):
  X,O,inv=self.X,self.O,self.inv
  w6=inv(ui) if cb else ui;s=X(U_cs,w6);w9=X(u_cs,w6)
  w10=O(U_cs,inv(w9));w11=O(ui,inv(hi) if cb else hi)
  return s,(X(w6,inv(w10)) if need_u else self.cbit(0)),X(w10,inv(w11))
 def add3(self,A,B,C,cin=0):
  out=[None]*32
  if cin==0:out[0],c1=self.fa(A[0],B[0],C[0]);u,U=self.cbit(0),c1
  elif cin==2:out[0],c1=self.fa(A[0],B[0],C[0]);u,U=self.cbit(1),self.inv(c1)
  else:u0=self.X(A[0],C[0]);out[0]=self.inv(self.X(u0,B[0]));u=C[0];U=self.O(u0,self.X(B[0],C[0]))
  for i in range(1,30):out[i],u,U=self.a3c(A[i],B[i],C[i],u,U,True)
  out[30],_,U31=self.a3c(A[30],B[30],C[30],u,U,False)
  out[31]=self.X(self.X(A[31],B[31]),self.X(C[31],U31));return out
 def add3_r11_pn31(self,t1_11,s0_a10,maj11_lo,p_prev31,p_a9a8_31,a10_31):
  out=[None]*32
  out[0],c1=self.fa(t1_11[0],s0_a10[0],maj11_lo[0]);u,U=self.cbit(0),c1
  for i in range(1,30):out[i],u,U=self.a3c(t1_11[i],s0_a10[i],maj11_lo[i],u,U,True)
  out[30],_,U31=self.a3c(t1_11[30],s0_a10[30],maj11_lo[30],u,U,False)
  pn31=self.X(self.X(self.X(t1_11[31],s0_a10[31]),U31),self.A(p_prev31,self.inv(p_a9a8_31)))
  out[31]=self.X(pn31,a10_31);return out,pn31
 def cnt5_pair(self,w0,w1,w2,w3,w4):
  w5=self.X(w0,w1);w6=self.X(w0,w2);w7=self.X(w2,w5);w8=self.O(w5,w6)
  w9=self.X(w3,w7);w10=self.X(w4,w7);w11=self.A(w9,w10)
  return self.X(w3,w10),self.X(w7,w11),self.X(w8,w11)
 def cnt5_w5_pair(self,w0,w1,w2,w3,w4):
  w5=self.X(w2,w3);w6=self.X(w2,w4);w7=self.X(w4,w5);w8=self.O(w5,w6)
  w9=self.X(w1,w7);w10=self.X(w0,w7);w12=self.A(self.inv(w1),w10)
  return w9,self.X(w7,w8),self.X(w8,w12)
 def dpv(self,x,hint=None):return [None,None]+[hint[1] if (hint is not None and i==hint[0]) else self.X(x[i],x[i+1]) for i in range(2,31)]
 def dpv1(self,x,hint=None):return [None]+[hint[1] if (hint is not None and i==hint[0]) else self.X(x[i],x[i+1]) for i in range(1,31)]
 def pcol(self,s,x,d,q):return self.X(s,q),self.X(d,self.A(self.X(s,x),q))
 def pcol_c0(self,s,x,x_next):return self.X(s,x),self.X(x_next,self.A(s,x))
 def add2_piv(self,a,x,dx,cin=0):
  out=[None]*32;c=self.cbit(cin)
  for i in range(2):out[i],c=self.fa(a[i],x[i],c)
  q=self.X(c,x[2])
  for i in range(2,31):out[i],q=self.pcol(a[i],x[i],dx[i],q)
  out[31]=self.X(a[31],q);return out
 def add2_piv1(self,a,x,dx1,cin=0):
  out=[None]*32
  out[0],c1=self.fa(a[0],x[0],self.cbit(cin));q=self.X(c1,x[1])
  for i in range(1,31):out[i],q=self.pcol(a[i],x[i],dx1[i],q)
  out[31]=self.X(a[31],q);return out
 def add2_piv_const_tz1(self,A,Xw,dx,rw,rem):
  X,A_,O,inv,fa=self.X,self.A,self.O,self.inv,self.fa
  out=[None]*32
  out[0],c1=fa(A[0],Xw[0],self.cbit(rw))
  u0=X(A[1],c1);out[1]=inv(X(u0,Xw[1]));U1=O(u0,X(Xw[1],c1))
  p=dx[1] if dx[1] is not None else X(Xw[1],Xw[2]);Q=X(U1,Xw[2])
  for i in range(2,31):
   cb=(rem>>i)&1;out[i]=X(A[i],Q)
   if cb:out[i]=inv(out[i]);g=O(A[i],Q)
   else:g=A_(A[i],Q)
   p_n=X(dx[i],A_(p,X(Xw[i],inv(Q))));Q=X(g,p_n);p=p_n
  out[31]=X(A[31],Q)
  if (rem>>31)&1:out[31]=inv(out[31])
  return out
 def add2_piv_w14(self,a1,ws,dx):
  out=[None]*32
  for i in range(D_DROP):out[i]=a1[i]
  out[D_DROP],q=self.pcol_c0(a1[D_DROP],ws[D_DROP],ws[D_DROP+1])
  for i in range(D_DROP+1,31):out[i],q=self.pcol(a1[i],ws[i],dx[i],q)
  out[31]=self.X(a1[31],q);return out
 def add4_interleaved(self,s1_src,B,s0_src,D,s1_pre=None,s0_pre=None,dx=None,w14_zero_lo=False):
  X,A,O,a3c,fa,pc=self.X,self.A,self.O,self.a3c,self.fa,self.pcol
  out=[None]*32
  a0=s1_pre[0] if s1_pre is not None else self.s1_bit(s1_src,0)
  c0=s0_pre[0] if s0_pre is not None else self.s0_bit(s0_src,0)
  if w14_zero_lo:out[0],c1=fa(a0,B[0],c0);u,U=self.cbit(0),c1;c2=None
  else:
   p=X(a0,B[0]);q=X(c0,D[0]);out[0]=X(p,q)
   k1=A(a0,B[0]);k2=A(c0,D[0]);k3=A(p,q)
   u,U=k1,O(X(k1,k2),k3);c2=self.cbit(0)
  for i in range(1,30):
   ai=s1_pre[i] if s1_pre is not None else self.s1_bit(s1_src,i)
   ci=s0_pre[i] if (s0_pre is not None and i<len(s0_pre)) else self.s0_bit(s0_src,i)
   s3,u,U=a3c(ai,B[i],ci,u,U,True)
   if w14_zero_lo:
    if i<D_DROP:out[i]=s3
    elif i==D_DROP:out[i],c2=self.pcol_c0(s3,D[i],D[i+1])
    else:out[i],c2=pc(s3,D[i],dx[i],c2)
   elif dx is None:out[i],c2=fa(s3,D[i],c2)
   elif i==1:out[1]=X(s3,D[1]);c2=X(A(s3,D[1]),D[2])
   else:out[i],c2=pc(s3,D[i],dx[i],c2)
  a30=s1_pre[30] if s1_pre is not None else self.s1_bit(s1_src,30)
  c30=s0_pre[30] if (s0_pre is not None and 30<len(s0_pre)) else self.s0_bit(s0_src,30)
  s30,_,U31=a3c(a30,B[30],c30,u,U,False)
  out[30],c31=fa(s30,D[30],c2) if (dx is None and not w14_zero_lo) else pc(s30,D[30],dx[30],c2)
  a31=s1_pre[31] if s1_pre is not None else self.s1_bit(s1_src,31)
  c31s=s0_pre[31] if (s0_pre is not None and 31<len(s0_pre)) else self.s0_bit(s0_src,31)
  out[31]=X(X(X(a31,B[31]),X(c31s,U31)),c31 if (dx is not None or w14_zero_lo) else X(D[31],c31))
  return out
 def t1hg_add3_adduc(self,h,u,S1w,Ww,cin_tot=0,rem=0):
  X,A,O,inv,a3c=self.X,self.A,self.O,self.inv,self.a3c
  cin0=cin_tot&1;cin1=cin_tot>>1;rem&=M32
  tz=tz32(rem) if rem!=0 else 32;out=[None]*32
  s0_u=u[0] if cin0==0 else inv(u[0])
  c1=A(h[0],inv(u[0])) if cin0==0 else O(h[0],u[0])
  out[0],d1=self.fa(s0_u,S1w[0],Ww[0]);u_p=c1;U_p=X(c1,d1)
  t1_u=u[1] if cin1==0 else inv(u[1])
  c_u=A(h[1],inv(u[1])) if cin1==0 else O(h[1],u[1])
  out[1],u_p,U_p=a3c(t1_u,S1w[1],Ww[1],u_p,U_p,True)
  u_cs=U_cs=None
  for i in range(2,31):
   if i<tz:t_cur=X(u[i],c_u);c_u=X(h[i],A(u[i],X(h[i],c_u)))
   elif i==tz:t_cur=inv(X(u[i],c_u));u_cs=h[i];U_cs=O(u[i],X(h[i],c_u))
   else:t_cur,u_cs,U_cs=self.a5_col(h[i],u[i],(rem>>i)&1,u_cs,U_cs,need_u=(i<30))
   out[i],u_p,U_p=a3c(t_cur,S1w[i],Ww[i],u_p,U_p,i<30)
  if tz==32:t31=X(u[31],c_u)
  elif tz==31:t31=inv(X(u[31],c_u))
  else:
   t31=X(u[31],U_cs)
   if (rem>>31)&1:t31=inv(t31)
  out[31]=X(X(t31,S1w[31]),X(Ww[31],U_p));return out
 def add5_w5_fused(self,Xw,W5,Zw,D,E,cin=0):
  X,O,inv,a3c,w5,fa=self.X,self.O,self.inv,self.a3c,self.add3_col_w5,self.fa
  if cin in (0,2,4):
   cb1=cin>>1;out=[None]*32
   out[0],u1,U1=self.cnt5_w5_pair(Xw[0],W5[0],Zw[0],D[0],E[0])
   t1,u1,U1=w5(Xw[1],W5[1],Zw[1],u1,U1,True)
   if cb1==0:out[1],c2=fa(t1,D[1],E[1]);u2,U2=self.cbit(0),c2
   elif cb1==2:out[1],c2=fa(t1,D[1],E[1]);u2,U2=self.cbit(1),inv(c2)
   else:u0=X(t1,E[1]);out[1]=inv(X(u0,D[1]));u2=E[1];U2=O(u0,X(D[1],E[1]))
   for i in range(2,30):
    ti,u1,U1=w5(Xw[i],W5[i],Zw[i],u1,U1,True)
    out[i],u2,U2=a3c(ti,D[i],E[i],u2,U2,True)
   t30,_,U1_31=w5(Xw[30],W5[30],Zw[30],u1,U1,False)
   out[30],_,U2_31=a3c(t30,D[30],E[30],u2,U2,False)
   out[31]=X(X(X(W5[31],X(Zw[31],U1_31)),D[31]),X(E[31],U2_31));return out
  ca=min(2,cin);return self.add3(self.first3_w5(Xw,W5,Zw,ca),D,E,cin=cin-ca)
 def first3_w5(self,Xw,W5,Zw,ca):
  X,A,O,inv,w5=self.X,self.A,self.O,self.inv,self.add3_col_w5
  out=[None]*32
  if ca!=1:
   out[0]=X(W5[0],Zw[0]);c1=X(Xw[0],A(W5[0],X(Xw[0],Zw[0])))
   u,U=(self.cbit(0),c1) if ca==0 else(self.cbit(1),inv(c1))
  else:out[0]=inv(X(W5[0],Zw[0]));u=Xw[0];U=O(W5[0],X(Xw[0],Zw[0]))
  for i in range(1,30):out[i],u,U=w5(Xw[i],W5[i],Zw[i],u,U,True)
  out[30],_,U31=w5(Xw[30],W5[30],Zw[30],u,U,False)
  out[31]=X(W5[31],X(Zw[31],U31));return out
 def add6_piv_x38_trunc(self,s1_src,ch38,s0_pre,W22,e34,W31,dx31,nbits=25):
  X,A,a3c,pc,s1b=self.X,self.A,self.a3c,self.pcol,self.s1_bit
  out=[None]*nbits
  s5_0,u1,U1=self.cnt5_pair(s1b(s1_src,0),ch38[0],s0_pre[0],W22[0],e34[0])
  out[0]=X(s5_0,W31[0]);c6=A(s5_0,W31[0])
  t1,u1,U1=a3c(s1b(s1_src,1),ch38[1],s0_pre[1],u1,U1,True)
  out[1],u2,U2=self.cnt5_pair(t1,W22[1],e34[1],W31[1],c6)
  last=nbits-1
  ti,u1,U1=a3c(s1b(s1_src,2),ch38[2],s0_pre[2],u1,U1,True)
  s5_2,u2,U2=a3c(ti,W22[2],e34[2],u2,U2,True)
  out[2],q6=self.pcol_c0(s5_2,W31[2],W31[3])
  for i in range(3,last-1):
   ti,u1,U1=a3c(s1b(s1_src,i),ch38[i],s0_pre[i],u1,U1,True)
   s5_i,u2,U2=a3c(ti,W22[i],e34[i],u2,U2,True)
   out[i],q6=pc(s5_i,W31[i],dx31[i],q6)
  ti,_,U1=a3c(s1b(s1_src,last-1),ch38[last-1],s0_pre[last-1],u1,U1,False)
  s5_m,_,U2=a3c(ti,W22[last-1],e34[last-1],u2,U2,False)
  out[last-1],q6=pc(s5_m,W31[last-1],dx31[last-1],q6)
  s5_l=X(X(X(X(s1b(s1_src,last),ch38[last]),X(s0_pre[last],U1)),W22[last]),X(e34[last],U2))
  out[last]=X(s5_l,q6);return out
 def add5_dual_piv_z39(self,s1_src,s0_pre,e35,W23,dx23,W32,dx32):
  X,A,a3c,pc,s1b=self.X,self.A,self.a3c,self.pcol,self.s1_bit
  out=[None]*32
  out[0],u,U=self.cnt5_pair(s1b(s1_src,0),s0_pre[0],e35[0],W23[0],W32[0])
  s3_1,u,U=a3c(s1b(s1_src,1),s0_pre[1],e35[1],u,U,True)
  s4_1=X(s3_1,W23[1]);q4=X(A(s3_1,W23[1]),W23[2])
  out[1]=X(s4_1,W32[1]);q5=X(A(s4_1,W32[1]),W32[2])
  for i in range(2,30):
   s3_i,u,U=a3c(s1b(s1_src,i),s0_pre[i],e35[i],u,U,True)
   s4_i,q4=pc(s3_i,W23[i],dx23[i],q4)
   out[i],q5=pc(s4_i,W32[i],dx32[i],q5)
  s3_30,_,U31=a3c(s1b(s1_src,30),s0_pre[30],e35[30],u,U,False)
  s4_30,q4=pc(s3_30,W23[30],dx23[30],q4)
  out[30],q5=pc(s4_30,W32[30],dx32[30],q5)
  s3_31=X(X(s1b(s1_src,31),s0_pre[31]),X(e35[31],U31))
  out[31]=X(X(s3_31,q4),q5);return out
 def round_interleaved(self,a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,
       w_use,cin_tot,delta,rem,is_r34=False,pc31_in=None,
       emit_pn31=False,tap=None,w_dx=None,is_r14=False):
  X,A,O,inv,fa,a3c,w5,pc=self.X,self.A,self.O,self.inv,self.fa,self.a3c,self.add3_col_w5,self.pcol
  cin0=cin_tot&1;cin1=cin_tot>>1
  e_new=[None]*32;a_new=[None]*32;p_cur=[None]*32;D_cur=[None]*32
  rem&=M32;tz=tz32(rem) if rem!=0 else 32
  use_adduc=(w_dx is None) and (tap is None) and (2<=tz<=30)
  c_k=None;c_e=self.cbit(delta);u_a=U_a=None
  t1s=[];mjs=[];c_u=u_p=U_p=q_w=u_cs=U_cs=None
  for i in range(32):
   dc_i=X(f[i],g_st[i]);D_cur[i]=dc_i;u_i=X(D_prev[i],A(e[i],dc_i))
   s1_i=self.S1_bit(e,i);w_i=w_use[i]
   if is_r14:
    assert cin0==0 and cin1==1 and w_dx is not None
    if i==0:
     c1=A(h[0],inv(u_i));t1r=X(u_i,s1_i);d1=A(u_i,s1_i)
     u_p=self.cbit(1);U_p=inv(O(c1,d1))
    elif i<D_DROP:f3_i,u_p,U_p=w5(h[i],u_i,s1_i,u_p,U_p,True);t1r=f3_i
    elif i==D_DROP:
     f3_i,u_p,U_p=w5(h[i],u_i,s1_i,u_p,U_p,True)
     t1r,q_w=self.pcol_c0(f3_i,w_use[i],w_use[i+1])
    elif i<30:f3_i,u_p,U_p=w5(h[i],u_i,s1_i,u_p,U_p,True);t1r,q_w=pc(f3_i,w_i,w_dx[i],q_w)
    elif i==30:f3_30,_,U_p=w5(h[30],u_i,s1_i,u_p,U_p,False);t1r,q_w=pc(f3_30,w_i,w_dx[30],q_w)
    else:t1r=X(X(u_i,X(s1_i,U_p)),q_w)
   elif i==0:
    s0_u=u_i if cin0==0 else inv(u_i)
    c1=A(h[0],inv(u_i)) if cin0==0 else O(h[0],u_i)
    t1r,d1=fa(s0_u,s1_i,w_i);u_p=c1;U_p=X(c1,d1)
   elif w_dx is not None:
    if i==1:f3_1,u_p,U_p=w5(h[1],u_i,s1_i,u_p,U_p,True);t1r,c2=fa(f3_1,w_i,self.cbit(cin1));q_w=X(c2,w_use[2])
    elif i<30:f3_i,u_p,U_p=w5(h[i],u_i,s1_i,u_p,U_p,True);t1r,q_w=pc(f3_i,w_i,w_dx[i],q_w)
    elif i==30:f3_30,_,U_p=w5(h[30],u_i,s1_i,u_p,U_p,False);t1r,q_w=pc(f3_30,w_i,w_dx[30],q_w)
    else:t1r=X(X(u_i,X(s1_i,U_p)),q_w)
   elif use_adduc:
    if i==1:
     t_cur=u_i if cin1==0 else inv(u_i)
     c_u=A(h[1],inv(u_i)) if cin1==0 else O(h[1],u_i)
     t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,True)
    elif i<31:
     if i<tz:t_cur=X(u_i,c_u);c_u=X(h[i],A(u_i,X(h[i],c_u)))
     elif i==tz:t_cur=inv(X(u_i,c_u));u_cs=h[i];U_cs=O(u_i,X(h[i],c_u))
     else:t_cur,u_cs,U_cs=self.a5_col(h[i],u_i,(rem>>i)&1,u_cs,U_cs,need_u=(i<30))
     t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,i<30)
    else:
     t31=X(u_i,U_cs)
     if (rem>>31)&1:t31=inv(t31)
     t1r=X(X(t31,s1_i),X(w_i,U_p))
   else:
    if i==1:t_cur=u_i if cin1==0 else inv(u_i);c_u=A(h[1],inv(u_i)) if cin1==0 else O(h[1],u_i);t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,True)
    elif i<30:t_cur=X(u_i,c_u);c_u=X(h[i],A(u_i,X(h[i],c_u)));t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,True)
    elif i==30:t_cur=X(u_i,c_u);c_u=X(h[30],A(u_i,X(h[30],c_u)));t1r,_,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,False)
    else:t1r=X(X(X(u_i,c_u),s1_i),X(w_i,U_p))
   if use_adduc:t1_i=t1r
   else:
    if i<tz:t1_i=t1r
    elif i==tz:t1_i=inv(t1r);c_k=t1r
    elif i<31:
     if (rem>>i)&1:t1_i=inv(X(t1r,c_k));c_k=O(t1r,c_k)
     else:t1_i=X(t1r,c_k);c_k=A(t1r,c_k)
    else:
     t1_i=X(t1r,c_k)
     if (rem>>31)&1:t1_i=inv(t1_i)
    if i+1==tap:self.tw=c_k
   if is_r34:t1s.append(t1_i)
   elif i<31:e_new[i],c_e=fa(d[i],t1_i,c_e)
   else:e_new[31]=X(X(d[31],t1_i),c_e)
   pc_i=pc31_in if (i==31 and pc31_in is not None) else X(a[i],b[i]);p_cur[i]=pc_i
   if not is_r34:
    if not (i==31 and emit_pn31):mj_i=X(b[i],A(pc_i,p_prev[i]))
    pb=self.cap_s0 is not None and (1<<i)&PM
    s0_i=self.S0p(a,i) if pb else self.S0_bit(a,i)
    if self.cap_s0 is not None:self.cap_s0[i]=self.pw if pb else s0_i
    if i==0:
     if delta==0:a_new[0],c1a=fa(t1_i,s0_i,mj_i);u_a,U_a=self.cbit(0),c1a
     else:u0a=X(t1_i,mj_i);a_new[0]=inv(X(u0a,s0_i));u_a=mj_i;U_a=O(u0a,X(s0_i,mj_i))
    elif i<30:a_new[i],u_a,U_a=a3c(t1_i,s0_i,mj_i,u_a,U_a,True)
    elif i==30:a_new[30],_,U_a=a3c(t1_i,s0_i,mj_i,u_a,U_a,False)
    elif emit_pn31:
     pn31=X(X(X(t1_i,s0_i),U_a),A(pc_i,inv(p_prev[31])))
     a_new[31]=X(pn31,a[31]);self.pn31=pn31
    else:a_new[31]=X(X(t1_i,s0_i),X(mj_i,U_a))
   else:mjs.append(A(pc_i,c_st[i]))
  if is_r34:dx=self.dpv1(t1s);e_new=self.add2_piv1(d,t1s,dx,delta);a_new=self.add2_piv1(mjs,t1s,dx,delta)
  return e_new,a_new,p_cur,D_cur
def build_kernel(plan):
 vp=plan["vp"];cw_msg=plan["cw_msg"];k_eff=plan["k_eff"]
 mode,rc,fC,r9,fr9,fe5,fa5,fa6=(vp[k] for k in ("mode","rc","fC","r9","fr9","fe5","fa5","fa6"))
 C_val=vp["C"]
 s0_idx,s1_idx,s1_phase,s0_phase=_verify_slp(S0S1_STEPS,0,32)
 w14_s0i,w14_s1i,w14_p1,w14_p0=_verify_slp(W14_S0S1_STEPS,D_DROP,32)
 w23_s0i,w23_s1i,w23_p1,w23_p0=_verify_slp(W23_S0S1_STEPS,0,32-D_DROP)
 s0s1_words=set(range(14,25))
 g=BitDAG()
 Y=[[(j*32+i,0) for i in range(32)] for j in range(8)]
 for i in range(D_DROP):Y[6][i]=(-1,0)
 R0in=[(P0_SLOT+b,0) for b in range(NR0)]
 R1in=[(P1_SLOT+b,0) for b in range(NR1)]
 R2in=[(P2_SLOT+b,0) for b in range(NR2)]
 R4in=[(P4_SLOT+b,0) for b in range(NR4)]
 W=[None]*40;W_split={};W_hint={};s0s1_wires={}
 DPV={9:[None]+R2in[:30],12:[None]+R2in[30:60],15:[None]+R2in[60:90]}
 PV={24:17,25:18,26:10,27:11,28:21,29:13,30:14,31:15,32:25,33:17,34:18,35:28,36:29,37:21}
 R_PIV={12,13,14,15,17,18,21,23,25,28,29,31,32}
 def dp(j,xw):
  if j not in DPV:DPV[j]=g.dpv(xw,W_hint.get(j))
  return DPV[j]
 w8=Y[0];W[8]=w8
 p11_w8=[g.X(w8[j],w8[(j+11)&31]) for j in range(32)]
 S0_w8=[g.X(p11_w8[(i+2)&31],w8[(i+22)&31]) for i in range(32)]
 def get_s0_w8():return [g.X(p11_w8[(i+7)&31],w8[i+3]) if i<29 else p11_w8[(i+7)&31] for i in range(32)]
 def get_s1_split(k):
  wk=get_W(k)
  if k not in s0s1_words:return None
  wd={i:wk[i] for i in range(32)}
  if k==14:
   for si in w14_p1:ai,bi=W14_S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
   s0s1_wires[k]=wd
   return [(-1,0) if idx<0 else wd[idx] for idx in w14_s1i]
  if k==23:
   for si in w23_p1:ai,bi=W23_S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
   s0s1_wires[k]=wd
   return [wd[idx] for idx in w23_s1i]
  for si in s1_phase:ai,bi=S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
  s0s1_wires[k]=wd;return [wd[idx] for idx in s1_idx]
 def get_s0_split(k):
  if k not in s0s1_words:return None
  wd=s0s1_wires[k]
  if k==14:
   for si in w14_p0:ai,bi=W14_S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
   return [(-1,0) if idx<0 else wd[idx] for idx in w14_s0i]
  if k==23:
   for si in w23_p0:ai,bi=W23_S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
   return [wd[idx] for idx in w23_s0i]
  for si in s0_phase:ai,bi=S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
  return [wd[idx] for idx in s0_idx]
 def get_W(k):
  if W[k] is not None:return W[k]
  if k<16:W[k]=Y[k-8]
  elif k==16:
   raw=g.add2_piv1(get_s1_split(14),get_W(9),DPV[9],plan["r16"])
   W_split[16]=(raw,plan["rem16"]);W[16],W_hint[16]=g.add2c_hint(raw,plan["rem16"])
  elif k<23:
   j=k-7;cw=cw_msg[k]
   def w_sc(r):
    rem=(cw-r)&M32;c=a2cc(rem)
    if k not in R_PIV:c+=min(brc(K40[k],4)[0],brc((K40[k]+rem)&M32,4)[0])
    if j==14 and r==1:c+=2*D_DROP
    return c
   _,rw,rem=min((w_sc(r),r,(cw-r)&M32) for r in (0,1))
   ws=get_W(j);a1=get_s1_split(k-2)
   if (k in R_PIV) and rem!=0 and tz32(rem)==1:
    dx=DPV[j] if j in (12,15) else dp(j,ws)
    W[k]=g.add2_piv_const_tz1(a1,ws,dx,rw,rem)
   elif j==14 and rw==0:
    raw=g.add2_piv_w14(a1,ws,dp(14,ws))
    W_split[k]=(raw,rem);W[k],W_hint[k]=g.add2c_hint(raw,rem)
   else:
    raw=g.add2_piv1(a1,ws,DPV[j],rw) if j in (12,15) else g.add2_piv(a1,ws,dp(j,ws),rw)
    W_split[k]=(raw,rem);W[k],W_hint[k]=g.add2c_hint(raw,rem)
  elif k==23:
   w16u=get_W(16) if plan["m23"]==0 else W_split[16][0]
   raw=g.add3(get_s1_split(21),w16u,get_s0_w8(),plan["r23"])
   W_split[23]=(raw,plan["rem23"]);W[23],W_hint[23]=g.add2c_hint(raw,plan["rem23"])
  elif k==30:
   W[30]=g.add4_interleaved(get_W(28),get_W(23),get_W(15),get_W(14),
          s1_pre=None,s0_pre=get_s0_split(15),dx=dp(14,get_W(14)),w14_zero_lo=True)
  else:
   s0r=list(R0in)+list(R4in) if k-15==8+JS_A32 else get_s0_split(k-15)
   j=PV.get(k);bw,dw=get_W(k-7),get_W(k-16)
   if j==k-7:bw,dw=dw,bw
   W[k]=g.add4_interleaved(get_W(k-2),bw,get_W(k-15),dw,
          s1_pre=get_s1_split(k-2),s0_pre=s0r,dx=dp(j,dw) if j else None)
  return W[k]
 assert mode==0 and r9 in (0,1)
 a8=list(w8);e8=list(w8);S0_a8=list(S0_w8)
 if fe5:
  a8[31]=g.inv(a8[31])
  for bi in (29,18,9):S0_a8[bi]=g.inv(S0_a8[bi])
 if fe5^fa5:e8[31]=g.inv(e8[31])
 t1_9=list(R1in)
 if fr9:t1_9[31]=g.inv(t1_9[31])
 e9=list(t1_9)
 if fa6:e9[31]=g.inv(e9[31])
 a9=g.add2(t1_9,S0_a8)
 ch10=[g.O(g.inv(e9[i]),e8[i]) if ((C_val>>i)&1) else g.A(e9[i],e8[i]) for i in range(32)]
 a9_a8=[g.A(a9[i],a8[i]) for i in range(32)];p_a9_a8=[g.X(a9[i],a8[i]) for i in range(32)]
 t1_10=g.add3(g.S1w(e9),ch10,get_W(10),rc)
 if fC:t1_10[31]=g.inv(t1_10[31])
 e10=t1_10;a10=g.add3(t1_10,g.S0w(a9),a9_a8)
 p_prev=[g.X(a10[i],a9[i]) for i in range(32)];maj11_lo=[g.X(a9[i],g.A(p_prev[i],p_a9_a8[i])) for i in range(31)]
 D_prev=[g.X(e9[i],e8[i]) for i in range(32)];ch11=[g.X(e8[i],g.A(e10[i],D_prev[i])) for i in range(32)]
 _,r11,rem11=min((a2cc((k_eff[11]-r)&M32),r,(k_eff[11]-r)&M32) for r in range(3))
 t1_11=g.add2c(g.add3(g.S1w(e10),ch11,get_W(11),r11),rem11);e11=t1_11
 a11,pc31=g.add3_r11_pn31(t1_11,g.S0w(a10),maj11_lo,p_prev[31],p_a9_a8[31],a10[31])
 a,b,c_st,d,e,f,g_st,h=a11,a10,a9,a8,e11,e10,e9,e8
 cap=None;TT={t:j for t,j,_ in TAPS};INV={t:v for t,_,v in TAPS};acc=None
 for t in range(12,35):
  g.cap_s0=[None]*32 if t==33 else None;wt=get_W(t)
  if t in R_PIV:
   w_dx=dp(t,wt);w_use=wt
   if t==14:ct,dl,rem=2,1,(K40[14]-3)&M32
   else:_,ct,dl,rem=min((a2cc((K40[t]-ct0-dl0)&M32),ct0,dl0,(K40[t]-ct0-dl0)&M32) for ct0 in range(4) for dl0 in range(2))
  else:
   w_dx=None;cands=[(wt,K40[t])]+([(W_split[t][0],(W_split[t][1]+K40[t])&M32)] if t in W_split else[])
   _,w_use,ct,dl,rem=min(((a2cc((kv-ct0-dl0)&M32),wc,ct0,dl0,(kv-ct0-dl0)&M32) for wc,kv in cands for ct0 in range(4) for dl0 in range(2)),key=lambda x:x[0])
  e_new,a_new,p_cur,D_cur=g.round_interleaved(
   a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,w_use,ct,dl,rem,
   is_r34=(t==34),pc31_in=pc31,emit_pn31=(t<34),tap=TT.get(t),w_dx=w_dx,is_r14=(t==14),
  )
  if t in TT:
   tw=g.inv(g.tw) if INV[t] else g.tw
   acc=tw if acc is None else g.A(acc,tw)
  pc31=g.pn31 if t<34 else None
  if t==33:cap=[g.cap_s0[(5*i+13)&31] for i in range(NR0+NR4)];g.cap_s0=None
  p_prev,D_prev=p_cur,D_cur;h,g_st,f,e,d,c_st,b,a=g_st,f,e,e_new,c_st,b,a,a_new
 Q34,a33,a32,a31,e34,e33,e32,e31=a,b,c_st,d,e,f,g_st,h
 w35=get_W(35)
 D_cur=[g.X(e33[i],e32[i]) for i in range(32)];u35=[g.X(D_prev[i],g.A(e34[i],D_cur[i])) for i in range(32)];D_prev=D_cur
 t1_35=g.t1hg_add3_adduc(e31,u35,g.S1w(e34),w35,cin_tot=plan["cin35"],rem=plan["rem35"])
 D12=g.dpv1(t1_35);e35=g.add2_piv1(a31,t1_35,D12,cin=plan["delta35"])
 w36=get_W(36)
 _,r36,rem36=min(((517 if r in (0,2,4) else 520)+a2cc((K40[36]-r)&M32),r,(K40[36]-r)&M32) for r in range(5))
 D_cur=[g.X(e34[i],e33[i]) for i in range(32)];u36=[g.X(D_prev[i],g.A(e35[i],D_cur[i])) for i in range(32)];D_prev=D_cur
 e36=g.add2c(g.add5_w5_fused(e32,u36,g.S1w(e35),a32,w36,cin=r36),rem36)
 w37=get_W(37)
 _,r37,rem37=min(((517 if r in (0,2,4) else 520)+a2cc((K40[37]-r)&M32),r,(K40[37]-r)&M32) for r in range(5))
 D_cur=[g.X(e35[i],e34[i]) for i in range(32)];u37=[g.X(D_prev[i],g.A(e36[i],D_cur[i])) for i in range(32)]
 S1e36=g.S1w(e36);assert r37==3
 D15=g.dpv1(a33)
 raw_v9=g.add2_piv1(g.first3_w5(e33,u37,w37,2),a33,D15,cin=1-r9)
 V9,h_v9=g.add2c_hint(raw_v9,rem37)
 D9=g.dpv1(V9,h_v9);e37=g.add2_piv1(S1e36,V9,D9,cin=r9)
 ch38=[g.A(g.inv(e37[i]),e35[i]) for i in range(32-D_DROP)]
 X38_lo=g.add6_piv_x38_trunc(get_W(36),ch38,get_s0_split(23),get_W(22),e34,get_W(31),dp(31,get_W(31)),nbits=32-D_DROP)
 z39=g.add5_dual_piv_z39(get_W(37),get_s0_split(24),e35,get_W(23),dp(23,get_W(23)),get_W(32),dp(32,get_W(32)))
 e36o=list(e36)
 if fe5^fa5:e36o[31]=g.inv(e36o[31])
 X38_sh=[(-1,0)]*D_DROP+X38_lo
 outs=(e36o,V9,[a32[(5*i)&31] for i in range(32)],Q34,t1_35,z39,X38_sh,a33,
   cap[:NR0],e37,D9[1:],D12[1:],D15[1:],cap[NR0:],[acc])
 n_ops_raw=len(g.ops)
 live=[False]*(NIN+n_ops_raw)
 st=[w[0] for wl in outs for w in wl if w[0]>=NIN]
 while st:
  u=st.pop()
  if not live[u]:
   live[u]=True
   _,x,y=g.ops[u-NIN]
   if x>=NIN and not live[x]:st.append(x)
   if y>=NIN and not live[y]:st.append(y)
 old2new={i:i for i in range(NIN)};ops=[]
 for i in range(n_ops_raw):
  if live[NIN+i]:
   op,n1,n2=g.ops[i]
   old2new[NIN+i]=NIN+len(ops)
   ops.append((op,old2new[n1],old2new[n2]))
 out_nodes=[old2new[w[0]] if w[0]>=0 else-1 for wl in outs for w in wl]
 out_pols=tuple(w[1] if w[0]>=0 else 0 for wl in outs for w in wl)
 out_zero_slots=tuple(slot for slot,nid in enumerate(out_nodes) if nid<0)
 assert out_zero_slots==tuple(range(6*32,6*32+D_DROP))
 op_counts=[0,0,0,0]
 for op,_,_ in ops:op_counts[op]+=1
 N=NIN+len(ops);uses=[0]*N;out_slot=[-1]*N;last_use=[-1]*N
 for idx,(op,n1,n2) in enumerate(ops):uses[n1]+=1;uses[n2]+=1;last_use[n1]=idx;last_use[n2]=idx
 for slot,nid in enumerate(out_nodes):
  if nid>=0:out_slot[nid]=slot;uses[nid]+=1
 assert all(u>0 for u in uses[NIN:])
 born_out=[out_nodes[r]-NIN if out_nodes[r]>=NIN else-1 for r in range(NIN)]
 cur_live=peak_live=sum(1 for r in range(NIN) if uses[r]>0);rem0=list(uses)
 for idx,(op,n1,n2) in enumerate(ops):
  rem0[n1]-=1
  if rem0[n1]==0:cur_live-=1
  rem0[n2]-=1
  if rem0[n2]==0:cur_live-=1
  cur_live+=1
  if cur_live>peak_live:peak_live=cur_live
 reg_of=[-1]*N
 for r in range(NIN):reg_of[r]=r
 rem_u=list(uses);free_hi=[];free_lo={r for r in range(NIN) if uses[r]==0};next_reg=NIN;stream=[]
 for idx,(op,n1,n2) in enumerate(ops):
  nid=NIN+idx;r1=reg_of[n1];r2=reg_of[n2]
  rem_u[n1]-=1
  if rem_u[n1]==0:(free_lo.add(r1) if r1<NIN else free_hi.append(r1))
  rem_u[n2]-=1
  if rem_u[n2]==0:(free_lo.add(r2) if r2<NIN else free_hi.append(r2))
  slot=out_slot[nid]
  if slot>=0:assert slot in free_lo;free_lo.remove(slot);dst=slot
  else:
   lu=last_use[nid];best_r=-1;best_bo=10**9
   for r in sorted(free_lo):
    bo=born_out[r]
    if bo>lu and bo<best_bo:best_bo=bo;best_r=r
   if best_r>=0:free_lo.remove(best_r);dst=best_r
   elif free_hi:dst=free_hi.pop()
   else:dst=next_reg;next_reg+=1
  reg_of[nid]=dst;stream.append((op,dst,r1,r2))
 assert next_reg<=2048
 packed=b"".join(struct.pack("<I",(op<<30)|((d&1023)<<20)|((x&1023)<<10)|(y&1023)) for op,d,x,y in stream)
 packed+=bytes(-len(packed)%32)
 for j in (1,2,3):packed+=int("".join(str(s[j]>>10) for s in reversed(stream)),2).to_bytes(32*-(-len(stream)//256),"little")
 return {
  "stream":tuple(stream),"out_pols":out_pols,"out_zero_slots":out_zero_slots,
  "n_regs":next_reg,"peak_live":peak_live,"ph":len(stream),
  "n_xor":op_counts[0],"n_and":op_counts[1],"n_or":op_counts[2],
  "n_andn":op_counts[3],"n_out_not":sum(out_pols),
  "bc_bytes":len(packed),"bc_sha256":hashlib.sha256(packed).hexdigest(),
 }
def _rk(k,r,W,m=None):
 st,op0=k["stream"],k["out_pols"];M=(1<<W)-1
 if m is None:
  for o,d,a,b in st:r[d]=r[a]^r[b]if o==0 else(r[a]&r[b]if o==1 else(r[a]|r[b]if o==2 else r[a]&(r[b]^M)))
  for s,p in enumerate(op0):
   if p:r[s]^=M
 else:
  fn=(m.xor32,m.and32,m.or32,m.andn32,m.not32)if W==32 else(m.xor1,m.and1,m.or1,m.andn1,m.not1)
  for o,d,a,b in st:r[d]=fn[o](r[a],r[b])
  for s,p in enumerate(op0):
   if p:r[s]=fn[4](r[s])
def rk32(k,r,m=None):_rk(k,r,32,m)
def rk1(k,r,m=None):_rk(k,r,1,m)
def _perm5_py(x):
 y=x&0x01010101
 for r in range(1,8):y|=(((x>>(4*r))|(x<<(32-4*r)))&(0x01010101<<r))
 return y
def _unperm5_py(w):
 y=w&0x01010101
 for r in range(1,8):s=(12*r)&31;y|=(((w>>s)|(w<<(32-s)))&(0x01010101<<r))
 return y
def _S0C(x):return _S0(x)^(((x>>2|x<<30)&M32)&PM)
def _ret_words(y8):
 return (_S0C(_unperm5_py(y8[JS_A32])),(_S1(y8[0]^_FL)+y8[1]+_R9)&M32,
   y8[1]^(y8[1]>>1),y8[4]^(y8[4]>>1),y8[7]^(y8[7]>>1))
def rec1ret(plan,Y8,m=None,want_ret=True):
 w_pre=plan["w_pre"];delta35=plan["delta35"];cw_msg=plan["cw_msg"];vp=plan["vp"];tp=plan["tp"]
 if m is None:
  M=M32;kk=K40;w=list(w_pre)+list(Y8)+[0]*24
  for t in range(16,40):
   x=w[t-2];y=w[t-15]
   w[t]=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+w[t-7]
     +(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+w[t-16])&M
  a,b,c,d=plan["st8_a"];e,f,g,h=plan["st8_e"];tf=1
  for t in range(8,34):
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))
     +(g^(e&(f^g)))+kk[t]+w[t])&M
   if want_ret and t in tp:
    _,_,rem,j,iv=tp[t];mk=(1<<j)-1
    t1_pre=(t1-rem)&M
    tf&=((((t1_pre&mk)+(rem&mk))>>j)&1)^iv
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))
     +((a&b)|(c&(a|b))))&M
   h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
  t1_34=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))
     +(g^(e&(f^g)))+kk[34]+w[34])&M
  e34=(d+t1_34)&M;Q34=(t1_34+((a^b)&c))&M;a33,a32,a31,e33,e32,e31=a,b,c,e,f,g
  t1f=(e31+(((e34>>6)|(e34<<26))^((e34>>11)|(e34<<21))^((e34>>25)|(e34<<7)))
    +(e32^(e34&(e33^e32)))+kk[35]+w[35])&M
  e35=(a31+t1f)&M
  e36=(a32+e32+(((e35>>6)|(e35<<26))^((e35>>11)|(e35<<21))^((e35>>25)|(e35<<7)))
    +(e33^(e35&(e34^e33)))+kk[36]+w[36])&M
  S1e36=((e36>>6)|(e36<<26))^((e36>>11)|(e36<<21))^((e36>>25)|(e36<<7))
  e37=(a33+e33+S1e36+(e34^(e36&(e35^e34)))+kk[37]+w[37])&M
  X38_full=(e34+((~e37&M)&e35)+w[38])&M
  z39=(e35+w[39])&M
  out=(e36^_FL,(e37-S1e36-_R9)&M,_perm5_py(a32),Q34,(t1f-delta35)&M,z39,(X38_full<<D_DROP)&M,a33)
  return (out,_S0C(a32),e37,tf,X38_full) if want_ret else(out,0,0,0,X38_full)
 assert vp["mode"]==0 and vp["fe5"]==1 and vp["fa5"]==1 and vp["r9"]==0 and vp["fr9"]==0 and vp["fa6"]==0
 C_val=vp["C"];ad,xr,an,rr,sr=m.add32,m.xor32,m.and32,m.ror32,m.shr32
 ms0=lambda x:xr(xr(rr(x,7),rr(x,18)),sr(x,3))
 ms1=lambda x:xr(xr(rr(x,17),rr(x,19)),sr(x,10))
 mS0=lambda x:xr(xr(rr(x,2),rr(x,13)),rr(x,22))
 mS1=lambda x:xr(xr(rr(x,6),rr(x,11)),rr(x,25))
 mch=lambda x,y,z:xr(z,an(x,xr(y,z)))
 w=list(w_pre)+list(Y8)+[0]*24
 for t in range(16,23):w[t]=ad(ad(ms1(w[t-2]),w[t-7]),cw_msg[t])
 w[23]=ad(ad(ms1(w[21]),w[16]),ad(ms0(w[8]),cw_msg[23]))
 for t in range(24,40):w[t]=ad(ad(ms1(w[t-2]),w[t-7]),ad(ms0(w[t-15]),w[t-16]))
 a8=xr(w[8],0x80000000);e8=w[8]
 t1_9=ad(mS1(e8),w[9]);e9=t1_9;a9=ad(t1_9,mS0(a8))
 ch10=xr(C_val,an(e9,xr(e8,C_val)))
 t1_10=ad(ad(mS1(e9),ch10),ad(w[10],(C_val+K40[10])&M32))
 e10=t1_10;a10=ad(t1_10,ad(mS0(a9),an(a9,a8)))
 p_a9a8=xr(a9,a8);p_prev=xr(a10,a9)
 maj11=xr(a9,an(p_prev,p_a9a8))
 ch11=xr(e8,an(e10,xr(e9,e8)))
 t1_11=ad(ad(mS1(e10),ch11),ad(w[11],(C_val+K40[11])&M32))
 e11=t1_11;a11=ad(t1_11,ad(mS0(a10),maj11))
 a,b,c,d,e,f,g,h=a11,a10,a9,a8,e11,e10,e9,e8;tf=None
 for t in range(12,34):
  ch=mch(e,f,g);p_cur=xr(a,b);mj=xr(b,an(p_cur,p_prev))
  if t in tp:
   ct,dl,rem,j,iv=tp[t];mk=(1<<j)-1
   t1_pre=ad(ad(h,mS1(e)),ad(ch,ad(w[t],(ct+dl)&M32)))
   t1=ad(t1_pre,rem)
   tb=an(sr(ad(an(t1_pre,mk),rem&mk),j),1)
   if iv:tb=xr(tb,1)
   tf=tb if tf is None else an(tf,tb)
  else:t1=ad(ad(h,mS1(e)),ad(ch,ad(K40[t],w[t])))
  sa=mS0(a)
  if t==33:s0a=xr(sa,an(rr(a,2),PM))
  t2=ad(sa,mj);p_prev=p_cur
  h,g,f,e,d,c,b,a=g,f,e,ad(d,t1),c,b,a,ad(t1,t2)
 t1_34=ad(ad(h,mS1(e)),ad(mch(e,f,g),ad(K40[34],w[34])))
 e34=ad(d,t1_34);Q34=ad(t1_34,an(xr(a,b),c))
 a33,a32,a31,e33,e32,e31=a,b,c,e,f,g
 t1_35_raw=ad(ad(e31,mS1(e34)),ad(mch(e34,e33,e32),ad((K40[35]-delta35)&M32,w[35])))
 e35=ad(a31,ad(t1_35_raw,delta35))
 e36=ad(ad(a32,e32),ad(ad(mS1(e35),mch(e35,e34,e33)),ad(K40[36],w[36])))
 V9=ad(ad(a33,e33),ad(mch(e36,e35,e34),ad(K40[37],w[37])))
 e37=ad(V9,mS1(e36))
 X38_full=ad(ad(e34,an(m.not32(e37),e35)),w[38])
 z39=ad(e35,w[39])
 a32p=an(a32,0x01010101)
 for r in range(1,8):a32p=m.or32(a32p,an(rr(a32,4*r),0x01010101<<r))
 m.z_wire+=1
 X38_sh=(X38_full<<D_DROP)&M32
 return (e36,V9,a32p,Q34,t1_35_raw,z39,X38_sh,a33),s0a,e37,tf,X38_full
def enc_invert_digest(plan,walk_out,X38_full):
 e36v,Rv,a32pv,Q34v,t1_35_raw,z39v,X38_sh,a33v=walk_out
 assert X38_sh==((X38_full<<D_DROP)&M32)
 a32v=_unperm5_py(a32pv);e36v^=_FL;e37v=(Rv+_S1(e36v)+_R9)&M32
 t1_35v=(t1_35_raw+plan["delta35"])&M32;t1_37v=(e37v-a33v)&M32;t1_36v=(e36v-a32v)&M32
 a34v=(Q34v+(a33v&a32v)+_S0(a33v))&M32
 t1_38v=(X38_full+(e37v&e36v)+_S1(e37v)+K40[38])&M32;e38v=(a34v+t1_38v)&M32
 a35v=(t1_35v+_S0(a34v)+_maj(a34v,a33v,a32v))&M32
 a36v=(t1_36v+_S0(a35v)+_maj(a35v,a34v,a33v))&M32
 a37v=(t1_37v+_S0(a36v)+_maj(a36v,a35v,a34v))&M32
 a38v=(t1_38v+_S0(a37v)+_maj(a37v,a36v,a35v))&M32
 t1_39v=(z39v+_S1(e38v)+_ch(e38v,e37v,e36v)+K40[39])&M32
 a39v=(t1_39v+_S0(a38v)+_maj(a38v,a37v,a36v))&M32;e39v=(a35v+t1_39v)&M32
 cv2=tuple((st+ci)&M32 for st,ci in zip((a39v,a38v,a37v,a36v,e39v,e38v,e37v,e36v),plan["cv1"]))
 return struct.pack(">8I",*_c40k(cv2,_PK40))
def b128(plan,Y8):return plan["b0_bytes"]+struct.pack(">16I",*(list(plan["w_pre"])+list(Y8)))
def _y2b(y8_list,n_regs):
 regs=[0]*n_regs
 for j in range(8):
  for i in range(32):
   v=0
   for k,y8 in enumerate(y8_list):
    if (y8[j]>>i)&1:v|=(1<<k)
   regs[j*32+i]=v
 for k,y8 in enumerate(y8_list):
  s0a,s1e,d9,d12,d15=_ret_words(y8)
  for i in range(NR0+NR4):
   if (s0a>>((5*i+13)&31))&1:regs[(P0_SLOT+i) if i<NR0 else(P4_SLOT+i-NR0)]|=(1<<k)
  for i in range(NR1):
   if (s1e>>i)&1:regs[P1_SLOT+i]|=(1<<k)
  for i in range(NR2):
   if ((d9,d12,d15)[i//30]>>(i%30+1))&1:regs[P2_SLOT+i]|=(1<<k)
 return regs
def _b2y(regs,k):return tuple(sum((((regs[j*32+i]>>k)&1)<<i) for i in range(32)) for j in range(8))
def _ret_ok(regs,k):
 y=_b2y(regs,k);s0a,s1e,d9,d12,d15=_ret_words(y);dd=(d9,d12,d15)
 return (y[6]&((1<<D_DROP)-1)==0
   and all(((regs[P0_SLOT+i if i<NR0 else P4_SLOT+i-NR0]>>k)&1)==((s0a>>((5*i+13)&31))&1) for i in range(NR0+NR4))
   and all(((regs[P1_SLOT+i]>>k)&1)==((s1e>>i)&1) for i in range(NR1))
   and all(((regs[P2_SLOT+i]>>k)&1)==((dd[i//30]>>(i%30+1))&1) for i in range(NR2)))
PINNED_PH=41657
PINNED_NREGS=1363
PINNED_BC_BYTES=182304
PINNED_TABLE_BYTES=845056
PINNED_NSLOTS=211264
PINNED_TMAX=211225;PINNED_CMAX=7;PINNED_H2_CAP=400000;PINNED_MCAP=512
PINNED_KMINI=12800;PINNED_MR=320;PINNED_R_MINI_CAP=200000;PINNED_TP=4471
PINNED_SR_L=274;PINNED_DELTA_MINI_L=2;PINNED_SEG_L=3;PINNED_EXTRA=8
PINNED_B=10579576925280976629525565339305198080;PINNED_H1_CAP=59287686065258824544092933257776
PINNED_R_STEPS=448043943995310711706511766142723840;PINNED_SEG_CAP=4905590627685883704815822257037312;PINNED_C_AGE=39244725021487069638526578056296964
def _s2y(seed_hex,tid):
 h=hashlib.sha256(bytes.fromhex(seed_hex)+struct.pack(">I",tid)).digest()
 y=list(struct.unpack(">8I",h))
 y[6]&=~((1<<D_DROP)-1)
 return tuple(y)
def _trail_seed_y8(seed8,tid,m=None):
 if m is None:
  return ((seed8[0]^(tid&M32))&M32,seed8[1],seed8[2],seed8[3],
    seed8[4],seed8[5],seed8[6]&~((1<<D_DROP)-1),seed8[7])
 return (m.xor32(seed8[0],tid&M32),seed8[1],seed8[2],seed8[3],
   seed8[4],seed8[5],m.and32(seed8[6],~((1<<D_DROP)-1)&M32),seed8[7])
def mine_b0_prefix(start_idx,count,m=None):
 best=(10**9,-1,-1)
 ad,sb,xr,an,or_,ror,shr=(
  (m.add32,m.sub32,m.xor32,m.and32,m.or32,m.ror32,m.shr32) if m is not None
  else (lambda a,b: (a+b)&M32,lambda a,b: (a-b)&M32,lambda a,b: a^b,
    lambda a,b:a&b,lambda a,b:a|b,
    lambda a,n:((a>>n)|(a<<(32-n)))&M32,lambda a,n:a>>n)
 )
 def score_v(v):
  if m is not None:m.eq32(v,0);m.ctz32(v if v else 1);m.sub32(30,0);m.add32(0,1)
  return a2cc(v)
 for off in range(count):
  idx=start_idx+off
  b0_w=tuple([0]*14+[(idx>>32)&M32,idx&M32])
  cv1=compress40(IV,b0_w)
  for vi in range(384):
   vp=variant384_params(vi);a_tgt=vp["a_tgt"]
   A=[cv1[3],cv1[2],cv1[1],cv1[0]];E=[cv1[7],cv1[6],cv1[5],cv1[4]]
   w_pre=[]
   for r in range(8):
    a,b,c,d=A[r+3],A[r+2],A[r+1],A[r]
    e,f,g,h=E[r+3],E[r+2],E[r+1],E[r]
    S0a=xr(xr(ror(a,2),ror(a,13)),ror(a,22))
    mja=or_(an(a,b),an(c,or_(a,b)))
    S1e=xr(xr(ror(e,6),ror(e,11)),ror(e,25))
    che=xr(g,an(e,xr(f,g)))
    t1=sb(a_tgt[r],ad(S0a,mja))
    wp=sb(sb(sb(sb(t1,h),S1e),che),K40[r])
    w_pre.append(wp);A.append(a_tgt[r]);E.append(ad(d,t1))
   cw=[ad(xr(xr(ror(w_pre[t-15],7),ror(w_pre[t-15],18)),shr(w_pre[t-15],3)),w_pre[t-16])
     for t in range(16,23)]+[w_pre[7]]
   cost=0
   for j in range(1,7):
    c0=score_v(cw[j])+min(score_v(K40[16+j]),score_v(ad(K40[16+j],cw[j])))
    c1=score_v(sb(cw[j],1))+min(score_v(K40[16+j]),score_v(ad(K40[16+j],sb(cw[j],1))))
    cost+=c0 if c0<=c1 else c1
   c1623=10**9
   for r16 in (0,1):
    rm16=sb(cw[0],r16)
    b16=score_v(rm16)+min(score_v(K40[16]),score_v(ad(K40[16],rm16)))
    for m23 in (0,1):
     c23b=cw[7] if m23==0 else ad(cw[7],rm16)
     for r23 in (0,1,2):
      rm23=sb(c23b,r23)
      v=b16+score_v(rm23)+min(score_v(K40[23]),score_v(ad(K40[23],rm23)))
      if v<c1623:c1623=v
   cost+=c1623
   k10=0 if vp["mode"]==0 else ad(vp["C"],K40[10])
   k11=0 if vp["mode"]==1 else ad(vp["C"],K40[11])
   cost+=min(score_v(sb(k10,r)) for r in range(3))+min(score_v(sb(k11,r)) for r in range(3))
   if cost<best[0]:best=(cost,idx,vi)
 return best
def _is_dp_u100(tf,y8,tp_thr,m=None):
 if m is None:
  if not tf:return 0
  if y8[0]!=0 or y8[1]!=0 or (y8[2]>>9)!=0:return 0
  u13=((y8[2]&0x1FF)<<4)|(y8[3]>>28)
  return 1 if u13<tp_thr else 0
 z=m.or32(m.or32(y8[0],y8[1]),m.shr32(y8[2],9))
 u13=m.or32(m.and32(y8[2],0x1FF)<<4,m.shr32(y8[3],28))
 return m.and1(tf,m.and1(m.eq32(z,0),m.ult32(u13,tp_thr)))
def _set_lane_32(regs,lmask,y8,m):
 nlmask=m.not32(lmask)
 s0c,e37,d9,d12,d15=_ret_words(y8)
 s0c_p=m.and32(m.ror32(s0c,13),0x01010101)
 for r in range(1,8):s0c_p=m.or32(s0c_p,m.and32(m.ror32(s0c,(4*r+13)&31),0x01010101<<r))
 def inj(base,nbits,val):
  for i in range(nbits):
   bit=m.ne32(m.and32(val,1),0);val=m.shr32(val,1)
   pw=regs[base+i]
   regs[base+i]=m.sel32(bit,m.or32(pw,lmask),m.and32(pw,nlmask))
 for j in range(8):inj(32*j,32,y8[j])
 inj(P0_SLOT,NR0,s0c_p)
 inj(P1_SLOT,NR1,e37)
 inj(P2_SLOT,30,d9>>1)
 inj(P2_SLOT+30,30,d12>>1)
 inj(P2_SLOT+60,30,d15>>1)
 inj(P4_SLOT,NR4,s0c_p>>NR0)
def _extract_lane_32(regs,lmask,m):
 y=[0]*8
 for j in range(8):
  w=0
  for i in range(32):
   b=m.ne32(m.and32(regs[32*j+i],lmask),0)
   w=m.or32(w,b<<i)
  y[j]=w
 return tuple(y)
def run_phase_w_counted(plan,kernel,regs,seed8,n_batches,h1_cap,n_slots,m_cap,tp_thr,m,init_lanes=False,h2_cap=PINNED_H2_CAP):
 lane_tid=list(range(W_W));next_tid=W_W;table=[0]*n_slots;matches=[];h1_cnt=h2_cnt=0
 if init_lanes:
  for ln in range(W_W):_set_lane_32(regs,m.shl32(1,ln),_trail_seed_y8(seed8,ln,m),m)
 ring=1
 for _ in range(n_batches):
  if kernel is not None:rk32(kernel,regs,m=m)
  f1=m.or_fold32(regs[ACC_SLOT]);ring=m.rotr256_1(ring);f2=ring&1;fl=m.or1(f1,f2)
  if m.br64(fl):
   if m.br64(f1):
    h1_cnt=m.add32(h1_cnt,1)
    if m.br64(m.ult32(h1_cap,h1_cnt)):return"H1_CAP",table,matches
    mask=regs[ACC_SLOT]
    while m.br64(m.ne32(mask,0)):
     ln=m.ctz32(mask);lmask=m.shl32(1,ln);mask=m.xor32(mask,lmask)
     y8=_extract_lane_32(regs,lmask,m)
     if m.br64(m.eq32(m.or32(m.or32(y8[0],y8[1]),m.shr32(y8[2],9)),0)):
      h2_cnt=m.add32(h2_cnt,1)
      if m.br64(m.ult32(h2_cap,h2_cnt)):return"H2_CAP",table,matches
      if m.br64(m.ult32(m.or32(m.and32(y8[2],0x1FF)<<4,m.shr32(y8[3],28)),tp_thr)):
       tag_e=m.sel32(m.eq32(y8[4],0),1,y8[4]);cur_tid=lane_tid[ln]
       for tid_a in range(next_tid):
        if m.br64(m.eq32(table[tid_a],tag_e)) and m.br64(m.ult32(len(matches),m_cap)):matches.append((tid_a,cur_tid))
       table[cur_tid]=tag_e
       if not m.br64(m.ult32(next_tid,n_slots)):return"TMAX",table,matches
       new_tid=next_tid;next_tid=m.add32(next_tid,1);lane_tid[ln]=new_tid
       _set_lane_32(regs,lmask,_trail_seed_y8(seed8,new_tid,m),m)
 return"DONE",table,matches
def recover_pair_minidp(step_fn,is_mini_fn,is_dp_fn,seed_a,seed_b,max_steps,seg_cap,k_mini,burst=256):
 xa,xb=seed_a,seed_b
 done_a=done_b=False
 mini_a=[]
 mini_b=[]
 map_a={}
 map_b={}
 steps=0
 hit_info=None
 side=0
 while steps<max_steps and not (done_a and done_b):
  if side==0 and done_a:side=1
  if side==1 and done_b:side=0
  for _ in range(burst):
   if steps>=max_steps:break
   if side==0:
    if done_a:break
    xa,tf=step_fn(xa);steps+=1
    if is_mini_fn(tf,xa):
     if xa in map_b:
      idx_b=map_b[xa]
      prev_a=mini_a[-1] if mini_a else seed_a
      prev_b=mini_b[idx_b-1] if idx_b>0 else seed_b
      hit_info=(prev_a,prev_b,xa)
      break
     if not done_b and len(mini_a)<k_mini:map_a[xa]=len(mini_a);mini_a.append(xa)
     if is_dp_fn(tf,xa):
      if not done_b and xa not in map_a and len(mini_a)<k_mini:map_a[xa]=len(mini_a);mini_a.append(xa)
      done_a=True;break
   else:
    if done_b:break
    xb,tf=step_fn(xb);steps+=1
    if is_mini_fn(tf,xb):
     if xb in map_a:
      idx_a=map_a[xb]
      prev_a=mini_a[idx_a-1] if idx_a>0 else seed_a
      prev_b=mini_b[-1] if mini_b else seed_b
      hit_info=(prev_a,prev_b,xb)
      break
     if not done_a and len(mini_b)<k_mini:map_b[xb]=len(mini_b);mini_b.append(xb)
     if is_dp_fn(tf,xb):
      if not done_a and xb not in map_b and len(mini_b)<k_mini:map_b[xb]=len(mini_b);mini_b.append(xb)
      done_b=True;break
  if hit_info is not None:break
  side^=1
 if hit_info is None:return None,None,steps,0
 prev_a,prev_b,hit_y=hit_info
 seg=0
 la=0;cur=prev_a
 while cur!=hit_y and seg<seg_cap:cur,_=step_fn(cur);la+=1;seg+=1
 if cur!=hit_y:return None,None,steps,seg
 lb=0;cur=prev_b
 while cur!=hit_y and seg<seg_cap:cur,_=step_fn(cur);lb+=1;seg+=1
 if cur!=hit_y:return None,None,steps,seg
 pa,pb=prev_a,prev_b
 while la>lb and seg<seg_cap:pa,_=step_fn(pa);la-=1;seg+=1
 while lb>la and seg<seg_cap:pb,_=step_fn(pb);lb-=1;seg+=1
 if pa==pb:return None,None,steps,seg
 while seg+2<=seg_cap:
  na,_=step_fn(pa);nb,_=step_fn(pb);seg+=2
  if na==nb:return pa,pb,steps,seg
  pa,pb=na,nb
 return None,None,steps,seg
def _cl_dec(x):
 i=int(x)
 return i if Dm(i)==x else i+1
def _exact_p_miss_dec(lo,S_L,dm=PINNED_DELTA_MINI_L,ex=PINNED_EXTRA):
 Sm=Dm(S_L)-Dm(dm);xm=Dm(PINNED_MR//2)*Dm(dm);jm=int(float(lo)+12*math.sqrt(max(1.0,float(lo)))+40);mm=3*(jm+ex+2)
 cS=[Dm(0)]*(mm+1);t=(-Sm).exp();a=Dm(0)
 for k in range(mm):a+=t;cS[k+1]=min(Dm(1),a);t=t*Sm/Dm(k+1)
 cm=[Dm(0)]*(mm+1);tm=(-xm).exp();am=Dm(0)
 for k in range(mm):am+=tm;cm[k+1]=min(Dm(1),am);tm=tm*xm/Dm(k+1)
 pg=[Dm(0)]*(jm+1);tl=(-lo).exp();al=Dm(0)
 for j in range(jm+1):al+=tl;pg[j]=max(Dm(0),Dm(1)-al);tl=tl*lo/Dm(j+1)
 il=Dm(1)/lo;h=Dm("0.5");bn=[Dm(1)]
 for _ in range(ex):bn=[bn[0]*h]+[(bn[b-1]+bn[b])*h for b in range(1,len(bn))]+[bn[-1]*h]
 tot=Dm(0)
 for j in range(jm+1):
  n=j+1+ex;bn=[bn[0]*h]+[(bn[b-1]+bn[b])*h for b in range(1,n)]+[bn[-1]*h];pj=pg[j]*il
  if pj<Dm("1e-30"):continue
  bs=2*n;em=sum(pb*(cS[bs+b] if bs+b<=mm else Dm(1)) for b,pb in enumerate(bn))
  tot+=pj*min(Dm(1),em+(cm[n] if n<=mm else Dm(1)))
 return tot+pg[jm]
def _p_true_pm_dec(EW,L,d,eh,Wu=W_W,bs=1):
 pd=Dm(1)/Dm(1<<d);qd=Dm(1)-pd;hs=Dm(1)-eh;den=EW/L-Dm(1300)
 l0=hs*EW*(EW-1)/Dm(1<<(257-d));kh=int(float(l0)+11*math.sqrt(max(1.0,float(l0)))+45)
 mm=kh-1+Wu;rm=((int(mm+9.0*math.sqrt(max(1.0,mm))+45)+bs-1)//bs)*bs
 rv=list(range(bs,rm+bs,bs));ra=list(range(bs,rm+720+bs,bs));cl={};cr={}
 for r in ra:
  vb=EW-Dm(r)*L
  if vb<=0:cl[r]=[Dm(1)]*(kh+1)
  else:
   lb=hs*vb*(vb-1)/Dm(1<<(257-d));t=(-lb).exp();ac=Dm(0);a2=[Dm(0)]*(kh+1)
   for j in range(kh):ac+=t;a2[j+1]=min(Dm(1),ac);t=t*lb/Dm(j+1)
   cl[r]=a2
 for r in rv:
  t=(-Dm(r)).exp();ac=Dm(0);ar=[Dm(0)]*(mm+2)
  for j in range(mm+1):ac+=t;ar[j+1]=min(Dm(1),ac);t=t*Dm(r)/Dm(j+1)
  cr[r]=ar
 pn=qd**kh;w=pd;Lk=Dm(0)
 for k in range(1,kh+1):
  if k>=2:Lk+=-(Dm(1)-Dm(2*(22*(k-2)+100))/den).ln()
  eL=(-Lk).exp();pc=[];tp=eL;ps=Dm(0)
  for c in range(31):pc.append(tp);ps+=tp;tp=tp*Lk/Dm(c+1)
  tc=max(Dm(0),Dm(1)-ps);m=k-1+Wu;rh=min(((int(m+9.0*math.sqrt(m)+42)+bs-1)//bs)*bs,rv[-1])
  pk=cr[rh][m]+tc;pr=Dm(0)
  for r in rv:
   if r>rh:break
   cb=Dm(1)-cr[r][m];pb=cb-pr
   if pb>0:pk+=pb*sum(wc*cl[r+24*c][k] for c,wc in enumerate(pc) if wc>=Dm("1e-25"))
   pr=cb
  pn+=w*min(Dm(1),pk);w*=qd
 return Dm(1)-pn-Dm("1e-24")
def certify_plan(kernel,bin_step=1):
 T50,T100,T249,T250,T256=Dm(1<<50),Dm(1<<100),Dm(1<<249),Dm(1<<250),Dm(1<<256)
 pt=Dm(P_TAP_NUM)/T50;th=pt*Dm(PINNED_TP)/T100;L=Dm(1)/th;ln1=(Dm(1)-th).ln()
 EW=Dm(PINNED_B*W_W);lam_ft=Dm(PINNED_TMAX*(PINNED_TMAX-1))/Dm(2)*(Dm(1<<32)+Dm(2))/Dm(1<<64)
 lam_f=EW*(EW-1)/T250;pm_d=_exact_p_miss_dec(lam_f+lam_ft,PINNED_SR_L)
 mu_dp=EW*th;te=Dm(PINNED_TMAX-450);rt=te/mu_dp
 P_table=(-(te*rt.ln()-(te-mu_dp))).exp()+Dm("1e-40")
 P_any_cut=Dm(PINNED_NSLOTS)*(Dm(PINNED_C_AGE)*ln1).exp()
 P_same_true=Dm(PINNED_NSLOTS)*L*L/T256;P_wl=Dm(2)*L*L/T249;llp=Dm(PINNED_NSLOTS)*L*L/T249
 P_seed=Dm(PINNED_NSLOTS)*(EW+Dm(PINNED_NSLOTS))/T249;P_edge=Dm(1280)*th
 rm=Dm(PINNED_KMINI)/Dm(24*PINNED_MR);P_mb=Dm(2*PINNED_MCAP)*(-(Dm(PINNED_KMINI)*rm.ln()-Dm(PINNED_KMINI-24*PINNED_MR))).exp()
 mh2=EW*pt/Dm(1<<87);rh2=Dm(PINNED_H2_CAP)/mh2;P_h2=(-(Dm(PINNED_H2_CAP)*rh2.ln()-(Dm(PINNED_H2_CAP)-mh2))).exp()
 l3=Dm(2)*(lam_f+lam_ft)**2/mu_dp;l4=Dm(4)*(lam_f+lam_ft)**3/(mu_dp**2);e3=(-l3).exp();p3=e3;s3=Dm(0)
 for j in range(PINNED_EXTRA-2):s3+=p3;p3=p3*l3/Dm(j+1)
 P_3w=max(Dm(0),Dm(1)-s3)+l4*l4/Dm(2)
 xs=Dm(PINNED_MR//2)*Dm(PINNED_SEG_L);mhi=int(float(lam_f)+12*math.sqrt(max(1.0,float(lam_f)))+40);km=3*(mhi+PINNED_EXTRA+2)
 cs=[Dm(0)]*(km+1);ts=(-xs).exp();ac=Dm(0)
 for k in range(km):ac+=ts;cs[k+1]=min(Dm(1),ac);ts=ts*xs/Dm(k+1)
 ef=(-lam_f).exp();pf=ef;P_sg=Dm(0);psf=Dm(0)
 for m in range(mhi+1):psf+=pf;P_sg+=pf*cs[3*(m+PINNED_EXTRA)];pf=pf*lam_f/Dm(m+1)
 P_sg+=max(Dm(0),Dm(1)-psf)
 P_true_0=_p_true_pm_dec(EW,L,D_DROP,Dm(0),W_W,bin_step)
 P_true_02=_p_true_pm_dec(EW,L,D_DROP,Dm("0.00002"),W_W,bin_step)
 P_true_02m=_p_true_pm_dec(EW-Dm(24)*L,L,D_DROP,Dm("0.00002"),W_W,bin_step)
 P_lp=llp*(P_true_02-P_true_02m)+llp*llp/Dm(2)
 P_small=P_any_cut+P_same_true+P_lp+P_wl+P_seed+P_edge+P_table+P_mb+P_h2+P_3w+P_sg+Dm("1e-18")
 PF0=P_true_0*(Dm(1)-pm_d)-P_small;PF02=P_true_02*(Dm(1)-pm_d)-P_small
 mem_w=kernel["bc_bytes"]+10240+5472+1152+4096+PINNED_TABLE_BYTES
 mem_r0=10240+4096+32+936608
 mem_r=kernel["bc_bytes"]+10240+384+4096+2*PINNED_KMINI*32+352
 return {
  "PF0":PF0,"PF02":PF02,"P_true_0":P_true_0,"P_true_02":P_true_02,
  "pm":pm_d,"P_small":P_small,"P_table":P_table,"P_any_cut":P_any_cut,
  "mu_dp":mu_dp,"lam_f":lam_f,"lam_ft":lam_ft,
  "mem_w":mem_w,"mem_r0":mem_r0,"mem_r":mem_r,"total_mem":max(mem_w,mem_r0,mem_r),
  "tmax":PINNED_TMAX,
 }
def _k_audit(plan,kernel):
 y_t=[_s2y("00"*32,i) for i in range(W_W)]
 rg32=_y2b(y_t,kernel["n_regs"]);m32=Mach(check=True);rk32(kernel,rg32,m=m32)
 assert (m32.c[14] == kernel["n_xor"] and m32.c[15] == kernel["n_and"] + kernel["n_andn"]
   and m32.c[16]==kernel["n_or"] and m32.c[17]==kernel["n_andn"]+kernel["n_out_not"]
   and m32.total_gates()==kernel["ph"]*W_W)
 rg1=_y2b(y_t[:1],kernel["n_regs"]);m1=Mach(check=True);rk1(kernel,rg1,m=m1)
 assert (m1.c[28] == kernel["n_xor"] and m1.c[29] == kernel["n_and"] + kernel["n_andn"]
   and m1.c[30]==kernel["n_or"] and m1.c[31]==kernel["n_andn"]+kernel["n_out_not"]
   and m1.total_gates()==kernel["ph"])
 for k in range(W_W):
  y_bs=_b2y(rg32,k)
  r_y,_,_,r_tf,r_x38=rec1ret(plan,y_t[k])
  assert y_bs==r_y and ((rg32[ACC_SLOT]>>k)&1)==r_tf and _ret_ok(rg32,k)
  assert enc_invert_digest(plan,r_y,r_x38)==sha256_r40_digest(b128(plan,y_t[k]))
 assert _b2y(rg1,0)==_b2y(rg32,0) and rg1[ACC_SLOT]==(rg32[ACC_SLOT]&1) and _ret_ok(rg1,0)
 mrec=Mach(check=True)
 for k in range(4):
  mrec.reset()
  assert rec1ret(plan,y_t[k],m=mrec)==rec1ret(plan,y_t[k])
 rec_g=mrec.total_gates();rcn=tuple(mrec.c)
 assert kernel["ph"]==PINNED_PH and kernel["n_regs"]==PINNED_NREGS and kernel["bc_bytes"]==PINNED_BC_BYTES and kernel["bc_sha256"]=="dbc86ee7510c16542ee9ac783d212402c75f399049e25c27362e156cf85b129c"
 assert rec_g==52380 and rcn[19]==0
 return y_t,rg32,rec_g,rcn
def _digest_low(plan,y8,msk):return int.from_bytes(sha256_r40_digest(b128(plan,y8))[-4:],"big")&msk
def find_truncated_collision_vw(plan,kernel,seed_hex,mask_bits=10,bsfirst=False):
 dp_mask=0x3 if mask_bits<=8 else 0x7
 mini_mask=0x1
 is_dp=lambda tf,y8:(y8[0]&dp_mask)==dp_mask
 is_mini=lambda tf,y8:(y8[0]&mini_mask)==mini_mask
 salt=bytes.fromhex(seed_hex[:8]);msk=(1<<mask_bits)-1;memo={};hmap={}
 def sfn(y8):
  r=memo.get(y8)
  if r is None:
   low=_digest_low(plan,y8,msk)
   r=hmap.get(low)
   if r is None:
    v=list(struct.unpack(">8I",hashlib.sha256(salt+struct.pack(">H",low)).digest()))
    v[6]&=~((1<<D_DROP)-1)
    r=hmap[low]=tuple(v)
   memo[y8]=r
  return r,1
 bs_checked=0
 if bsfirst:
  y_init=[_s2y(seed_hex,tid) for tid in range(W_W)]
  regs=_y2b(y_init,kernel["n_regs"]);rk32(kernel,regs)
  for k in range(8):
   bs_out=_b2y(regs,k)
   r_y,_,_,r_tf,r_x38=rec1ret(plan,y_init[k])
   assert bs_out==r_y and ((regs[ACC_SLOT]>>k)&1)==r_tf
   assert enc_invert_digest(plan,r_y,r_x38)==sha256_r40_digest(b128(plan,y_init[k]))
  bs_checked=8
 table=[];cr=48 if mask_bits<=8 else 96
 for tid in range(2048):
  x=_s2y(seed_hex,tid);tag=None
  for _ in range(cr):
   x,tf=sfn(x)
   if is_dp(tf,x):tag=x[4];break
  if tag is not None:
   for ptid,ptag in enumerate(table):
    if ptag==tag:
     sa,sb=_s2y(seed_hex,ptid),_s2y(seed_hex,tid)
     pa,pb,st_u,sg_u=recover_pair_minidp(sfn,is_mini,is_dp,sa,sb,4*cr,2*cr,128,burst=4)
     if pa is not None and pb is not None and pa!=pb:
      ma,mb=b128(plan,pa),b128(plan,pb)
      if ma!=mb and _digest_low(plan,pa,msk)==_digest_low(plan,pb,msk):return ma,mb,{"trails":tid+1,"rec_steps":st_u+sg_u,"bs_checked":bs_checked}
  table.append(tag)
 raise RuntimeError("No truncated collision found")
def audit_fullwidth_walkb(kernel,n_batches=1024):
 r=[0]*kernel["n_regs"]
 for p in range(256):
  if 192<=p<192+D_DROP:r[p]=0
  else:r[p]=int.from_bytes(hashlib.sha256(b"fw32:"+p.to_bytes(2,"big")).digest()[:4],"big")
 r=_y2b([_b2y(r,k) for k in range(W_W)],kernel["n_regs"])
 ones=ham=h8=h_tap=0
 for _ in range(n_batches):
  pr=r[:256];rk32(kernel,r);cu=r[:256]
  for p in range(256):
   if 192<=p<192+D_DROP:assert cu[p]==0;continue
   ones+=cu[p].bit_count();ham+=(cu[p]^pr[p]).bit_count()
  m=cu[0]
  for p in range(1,8):m&=cu[p]
  h8+=m.bit_count();h_tap+=r[ACC_SLOT].bit_count()
 n=n_batches*W_W
 assert abs(ones/(n*249)-0.5)<0.005 and abs(ham/n-124.5)<2.0 and 30<=h8<=110
 return {"fw_evals":n,"fw_bit1_ppm":round(ones*10**6/(n*249)),"fw_aval_milli":round(ham*1000/n),"fw_h8":h8,"fw_tap":h_tap}
def run_selftest(verbose=True,fast_cert=False,plan=None,kernel=None):
 if plan is None:plan=cpplan()
 mo1=Mach(check=True)
 _,b0_got,v_got=mine_b0_prefix(B0_IDX,1,mo1)
 assert b0_got==B0_IDX and v_got==VAR384 and sum(mo1.c)<=384*4096
 if kernel is None:kernel=build_kernel(plan)
 y_t,rg32,rec_g,rcn=_k_audit(plan,kernel)
 tp=plan["tp"]
 num=1;den=1
 for t,j,iv in TAPS:
  rem=tp[t][2];r_lo=rem&((1<<j)-1)
  num*=((1<<j)-r_lo) if iv else r_lo;den*=(1<<j)
 g_cd=math.gcd(num,den)
 assert num//g_cd==P_TAP_NUM and den//g_cd==(1<<50)
 rg3=list(rg32);rg1_3=_y2b(y_t[:1],kernel["n_regs"]);rk1(kernel,rg1_3)
 for _ in range(2):rk32(kernel,rg3);rk1(kernel,rg1_3)
 for k in range(8):
  x=y_t[k]
  for _ in range(3):x,_,_,_,_=rec1ret(plan,x)
  assert _b2y(rg3,k)==x and _ret_ok(rg3,k)
 assert _b2y(rg1_3,0)==_b2y(rg3,0) and _ret_ok(rg1_3,0)
 rg_inj=[0]*kernel["n_regs"];ml=Mach(check=True)
 _set_lane_32(rg_inj,ml.shl32(1,5),y_t[3],ml)
 assert _b2y(rg_inj,5)==y_t[3] and _ret_ok(rg_inj,5)
 assert _extract_lane_32(rg_inj,1<<5,ml)==y_t[3]
 stub={"stream":[],"out_pols":[0]*NIN}
 rg_p=[0]*kernel["n_regs"]
 def plant32(rg,ln,tag,tap):
  rg[ACC_SLOT]|=(tap<<ln)
  for i in range(32):
   if (tag>>i)&1:rg[4*32+i]|=(1<<ln)
 plant32(rg_p,2,0xCAFEBABE,1);plant32(rg_p,7,0xCAFEBABE,1);plant32(rg_p,19,0xCAFEBABE,1)
 mp=Mach(check=True)
 st,tbl,mts=run_phase_w_counted(plan,stub,rg_p,y_t[0],1,10,100,16,PINNED_TP,mp)
 assert st=="DONE" and sum(1 for x in tbl if x)==3 and mts==[(2,7),(2,19),(7,19)]
 mh=Mach(check=True)
 rg_h=_y2b(y_t,kernel["n_regs"])
 st_h,_,_=run_phase_w_counted(plan,kernel,rg_h,y_t[0],1,10,100,16,PINNED_TP,mh)
 assert st_h=="DONE"
 if rg_h[ACC_SLOT]==0:assert mh.total_gates()==kernel["ph"]*W_W+224
 is_dp_t=lambda tf,y8:(y8[0]&0x3)==0x3
 is_mini_t=lambda tf,y8:(y8[0]&0x1)==0x1
 ok20=0
 for s_idx in range(20):
  sh=hashlib.sha256(b"minidp-test-"+struct.pack(">I",s_idx)).hexdigest()
  salt=bytes.fromhex(sh[:8]);memo={};hmap={}
  def sfn_t(y8):
   r=memo.get(y8)
   if r is None:
    low=_digest_low(plan,y8,0xFF)
    r=hmap.get(low)
    if r is None:
     v=list(struct.unpack(">8I",hashlib.sha256(salt+struct.pack(">H",low)).digest()))
     v[6]&=~((1<<D_DROP)-1);r=hmap[low]=tuple(v)
    memo[y8]=r
   return r,1
  tbl_t=[];found=False
  for tid in range(512):
   x=_s2y(sh,tid);tg=None
   for _ in range(48):
    x,tf=sfn_t(x)
    if is_dp_t(tf,x):tg=x[4];break
   if tg is not None:
    for ptid,ptag in enumerate(tbl_t):
     if ptag==tg:
      pa,pb,_,_=recover_pair_minidp(sfn_t,is_mini_t,is_dp_t,_s2y(sh,ptid),_s2y(sh,tid),200,100,64,burst=4)
      if pa is not None and pb is not None and pa!=pb and sfn_t(pa)[0]==sfn_t(pb)[0]:ok20+=1;found=True;break
   if found:break
   tbl_t.append(tg)
  assert found
 assert ok20==20
 cert=certify_plan(kernel,bin_step=(2 if fast_cert else 1))
 assert cert["PF0"]>=Dm("0.390015") and cert["PF02"]>=Dm("0.390009") and cert["total_mem"]<=(1<<20)
 if verbose:
  print(f"SELFTEST OK: PH={kernel['ph']} n_regs={kernel['n_regs']} bc_bytes={kernel['bc_bytes']} "
    f"bc_sha256={kernel['bc_sha256']} rec_g={rec_g} mem_w={cert['mem_w']} mem_r0={cert['mem_r0']} mem_r={cert['mem_r']} "
    f"PF0={cert['PF0']:.10f} PF02={cert['PF02']:.10f}")
 return plan,kernel,rec_g,rcn,cert
def run_organizer_mode():
 req=json.loads(sys.stdin.read())
 exp_id=req["experiment_id"];trials_req=req["trials"]
 plan=cpplan();kernel=build_kernel(plan)
 out_trials=[]
 if exp_id=="r40-walkb-n10":
  for row in trials_req:
   idx,seed=row["trial"],row["seed"];obs={}
   if idx==0:
    _,_,rec_g,_,cert=run_selftest(verbose=False,fast_cert=False,plan=plan,kernel=kernel)
    obs={
     "ph_gates":kernel["ph"],"n_regs":kernel["n_regs"],"rec_1lane_gates":rec_g,
     "selftest_ok":1,"code_bytes":kernel["bc_bytes"],"total_mem_bytes":cert["total_mem"],
     "tmax":cert["tmax"],"p_f_cert":float(cert["PF0"]),"p_f_02_cert":float(cert["PF02"]),
    }
    _h=bytes.fromhex(kernel["bc_sha256"])
    obs.update({"bc_sha_%d"%j:int.from_bytes(_h[4*j:4*j+4],"big") for j in range(4)})
   ma,mb,st=find_truncated_collision_vw(plan,kernel,seed,mask_bits=10,bsfirst=(idx==0))
   obs.update({"trails":st["trails"],"rec_steps":st["rec_steps"],"bs_checked":st["bs_checked"]})
   out_trials.append({"trial":idx,"message_a_hex":ma.hex(),"message_b_hex":mb.hex(),"observations":obs})
 elif exp_id=="r40-walkb-kernel-audit":
  for row in trials_req:
   idx,seed=row["trial"],row["seed"];obs={}
   if idx==0:
    _,_,rec_g,_=_k_audit(plan,kernel)
    obs={"ph_gates":kernel["ph"],"n_regs":kernel["n_regs"],"rec_1lane_gates":rec_g,"selftest_ok":1}
    obs.update({k:kernel[k] for k in ("n_xor","n_or","n_and","n_andn","n_out_not")})
    obs.update(audit_fullwidth_walkb(kernel,512))
   else:
    y=_s2y(seed,idx)
    r_y,_,_,_,r_x38=rec1ret(plan,y)
    assert enc_invert_digest(plan,r_y,r_x38)==sha256_r40_digest(b128(plan,y))
    obs={"rec_ref_ok":1}
   ma,mb,st=find_truncated_collision_vw(plan,kernel,seed,mask_bits=8,bsfirst=(idx==0))
   obs["rec_steps"]=st["rec_steps"]
   out_trials.append({"trial":idx,"message_a_hex":ma.hex(),"message_b_hex":mb.hex(),"observations":obs})
 else:raise ValueError(f"Unknown experiment_id: {exp_id}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out_trials},sort_keys=True,separators=(",",":")))
if __name__=="__main__":
 if len(sys.argv)>1:
  if sys.argv[1]=="--selftest":run_selftest(verbose=True)
  else:raise SystemExit(f"Unknown arg: {sys.argv[1]}")
 else:run_organizer_mode()
