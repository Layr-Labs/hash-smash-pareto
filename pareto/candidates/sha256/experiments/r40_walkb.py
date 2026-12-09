#!/usr/bin/env python3
"""SHA-256 R40 (sha256-r40-prefix-v1) Walk-B Collision Attack (PH=41991, CK=1)."""
from decimal import Decimal as Dm,getcontext
import hashlib,json,math,struct,sys
getcontext().prec=60
M32,M64,M256=0xFFFFFFFF,0xFFFFFFFFFFFFFFFF,(1<<256)-1
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K40=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85)
B0_IDX=3817273230
VAR384=102
NR0,NR1,NR2,NR4=29,32,90,3
NIN=257+NR0+NR1+NR2+NR4
ACC_SLOT=NIN-1
TAPS=((13,8,1),(14,5,0),(15,7,1))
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
_b=bytes.fromhex(_S0S1_RAW)
S0S1_STEPS=tuple((_b[i],_b[i+1])for i in range(0,len(_b),2))
def _s0(x):return((x>>7|x<<25)^(x>>18|x<<14)^(x>>3))&M32
def _s1(x):return((x>>17|x<<15)^(x>>19|x<<13)^(x>>10))&M32
def _S0(x):return((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&M32
def _S1(x):return((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&M32
def _ch(x,y,z):return z^(x&(y^z))
def _maj(x,y,z):return(x&y)|(z&(x|y))
def _c40k(cv,kw):
 m=M32;a,b,c,d,e,f,g,h=cv
 for kt in kw:
  t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+kt)&m
  t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&m,c,b,a,(t1+t2)&m
 return((a+cv[0])&m,(b+cv[1])&m,(c+cv[2])&m,(d+cv[3])&m,(e+cv[4])&m,(f+cv[5])&m,(g+cv[6])&m,(h+cv[7])&m)
def _expw(w16):
 w=list(w16);m=M32
 for t in range(16,40):
  x=w[t-2];y=w[t-15]
  w.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+w[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+w[t-16])&m)
 return tuple((K40[t]+w[t])&m for t in range(40))
def compress40(cv,w16):return _c40k(cv,_expw(w16))
_PAD128_W=struct.unpack(">16I",b"\x80"+b"\x00"*55+struct.pack(">Q",128*8))
_PK40=_expw(_PAD128_W)
def sha256_r40_digest(msg_bytes):
 if len(msg_bytes)==128:return struct.pack(">8I",*_c40k(compress40(compress40(IV,struct.unpack(">16I",msg_bytes[:64])),struct.unpack(">16I",msg_bytes[64:])),_PK40))
 pad=msg_bytes+b"\x80"+b"\x00"*((55-len(msg_bytes))%64)+struct.pack(">Q",len(msg_bytes)*8);cv=IV
 for off in range(0,len(pad),64):cv=compress40(cv,struct.unpack(">16I",pad[off:off+64]))
 return struct.pack(">8I",*cv)
CAPW=(256,256,256,0,1274,1274,511,511,1526,768,64,64,64,314,314,127,127,253,192,32,32,32,0,154,154,63,63,125,96,6137,137)
class Mach:
 __slots__=("c","check","z_wire")
 def __init__(self,check=False):self.c=[0]*31;self.check=check;self.z_wire=0
 def reset(self):self.c=[0]*31;self.z_wire=0
 def total_gates(self):return sum(a*b for a,b in zip(self.c,CAPW))
 def xor256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[0]+=1;return a^b
 def and256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[1]+=1;return a&b
 def or256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[2]+=1;return a|b
 def not256(self,a):
  if self.check:assert not(a>>256)
  self.c[3]+=1;return a^M256
 def andn256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[3]+=1;self.c[1]+=1;return a&~b
 def sub256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[5]+=1;return(a-b)&M256
 def ne256(self,a,b):
  if self.check:assert not((a|b)>>256)
  self.c[7]+=1;return 1 if a!=b else 0
 def ctz256(self,a):
  if self.check:assert 0<a<=M256
  self.c[8]+=1;return(a& -a).bit_length()-1
 def sel256(self,c,a,b):
  if self.check:assert not((c>>1)|((a|b)>>256))
  self.c[9]+=1;return a if c else b
 def shl256(self,a,sh):
  if self.check:assert not((a>>256)|(sh>>8))
  self.c[29]+=1;return(a<<sh)&M256
 def and64(self,a,b):
  if self.check:assert not((a|b)>>64)
  self.c[11]+=1;return a&b
 def or64(self,a,b):
  if self.check:assert not((a|b)>>64)
  self.c[12]+=1;return a|b
 def add64(self,a,b):
  if self.check:assert not((a|b)>>64)
  self.c[13]+=1;return(a+b)&M64
 def eq64(self,a,b):
  if self.check:assert not((a|b)>>64)
  self.c[15]+=1;return 1 if a==b else 0
 def ult64(self,a,b):
  if self.check:assert not((a|b)>>64)
  self.c[17]+=1;return 1 if a<b else 0
 def sel64(self,c,a,b):
  if self.check:assert not((c>>1)|((a|b)>>64))
  self.c[18]+=1;return a if c else b
 def xor32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[19]+=1;return a^b
 def and32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[20]+=1;return a&b
 def or32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[21]+=1;return a|b
 def not32(self,a):
  if self.check:assert not(a>>32)
  self.c[22]+=1;return a^M32
 def add32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[23]+=1;return(a+b)&M32
 def sub32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[24]+=1;return(a-b)&M32
 def eq32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[25]+=1;return 1 if a==b else 0
 def ne32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[26]+=1;return 1 if a!=b else 0
 def ult32(self,a,b):
  if self.check:assert not((a|b)>>32)
  self.c[27]+=1;return 1 if a<b else 0
 def sel32(self,c,a,b):
  if self.check:assert not((c>>1)|((a|b)>>32))
  self.c[28]+=1;return a if c else b
 def ctz32(self,a):
  if self.check:assert not(a>>32)
  self.c[30]+=1;return 32 if a==0 else(a& -a).bit_length()-1
 def ror32(self,a,n):
  if self.check:assert not(a>>32)
  self.z_wire+=1;return((a>>n)|(a<<(32-n)))&M32
 def shr32(self,a,n):
  if self.check:assert not(a>>32)
  self.z_wire+=1;return a>>n
 def br(self,c):
  if self.check:assert not(c>>1)
  self.c[23]+=1;self.c[28]+=1;return c
 def addr(self,idx,bound):
  if self.check:assert 0<=idx<bound<=M32
  self.c[23]+=1;self.c[27]+=1;self.c[18]+=1;return idx
def tz32(v):
 v&=M32
 return 32 if v==0 else((v& -v).bit_length()-1)
def a2cc(v):
 v&=M32
 if v==0:return 0
 tz=tz32(v)
 return 0 if tz==31 else(2*(30-tz)+1)
def brc(val,max_r):
 return min((a2cc((val-r)&M32),r,(val-r)&M32)for r in range(max_r+1))
def variant384_params(vi):
 fa6=vi&1;vi>>=1;fa5=vi&1;vi>>=1;fe5=vi&1;vi>>=1
 fr9=vi&1;vi>>=1;r9=vi&1;vi>>=1;fC=vi&1;vi>>=1
 rc=vi%3;mode=vi//3
 C=(((-K40[10]+rc)if mode==0 else(-K40[11]+rc))^(fC<<31))&M32
 e6=(-(C+K40[9]-r9-(fr9<<31)))&M32
 e5=(-(_S1(C)+_ch(C,C,e6)+K40[8]-(fe5<<31)))&M32
 a5=fa5<<31;a6=fa6<<31
 a4=(C+_maj(0,a6,a5))&M32
 a3=(C+_S0(a6)+_maj(a6,a5,a4))&M32
 a2=(e6-a6+_S0(a5)+_maj(a5,a4,a3))&M32
 a1=(e5-a5+_S0(a4)+_maj(a4,a3,a2))&M32
 return{
  "mode":mode,"rc":rc,"fC":fC,"r9":r9,"fr9":fr9,"fe5":fe5,
  "fa5":fa5,"fa6":fa6,"C":C,"a_tgt":(a1,a2,a3,a4,a5,a6,0,0),
 }
_VP=variant384_params(VAR384);_FL=(_VP["fe5"]^_VP["fa5"])<<31;_R9=_VP["r9"]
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
 osh={k:0 for k in range(8,16)};tot_c=0
 for k in range(10,16):
  t=k+7;max_rs=2 if k in(10,11)else 4;ks=k_eff[k]
  tot_c+=brc(ks,max_rs)[0]+min(
   a2cc((cw_msg[t]-rw)&M32)+min(brc(K40[t],4)[0],brc((K40[t]+cw_msg[t]-rw)&M32,4)[0])
   for rw in(0,1)
  )
 best1623=min(
  (a2cc((cw_msg[16]-r16)&M32)+min(brc(K40[16],4)[0],brc((K40[16]+cw_msg[16]-r16)&M32,4)[0])
  +a2cc(((cw_msg[23]if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23)&M32)
  +min(brc(K40[23],4)[0],brc((K40[23]+((cw_msg[23]if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23))&M32,4)[0]),
  r16,(cw_msg[16]-r16)&M32,m23,r23,(((cw_msg[23]if m23==0 else(cw_msg[23]+cw_msg[16]-r16))-r23)&M32))
  for r16 in(0,1)for m23 in(0,1)for r23 in(0,1,2)
 )
 c1623,r16_o,rem16_o,m23_o,r23_o,rem23_o=best1623;tot_c+=c1623
 _,cin35,delta35,rem35=min(
  (a2cc((K40[35]-ct-dl)&M32),ct,dl,(K40[35]-ct-dl)&M32)
  for ct in range(4)for dl in range(2)
 )
 tp=tuple(min((a2cc((K40[t]-c-d)&M32),c,d,(K40[t]-c-d)&M32)for c in range(4)for d in range(2))[1:]for t in(13,14,15))
 return{
  "tp":tp,"b0_idx":b0_idx,"var384":var384,"b0_w":b0_w,"b0_bytes":b0_bytes,
  "cv1":cv1,"vp":vp,"w_pre":w_pre,"cw_msg":cw_msg,"k_eff":k_eff,
  "off_shift":osh,"r16":r16_o,"rem16":rem16_o,"m23":m23_o,
  "r23":r23_o,"rem23":rem23_o,"cin35":cin35,"delta35":delta35,"rem35":rem35,
  "st8_a":tuple(A[11:7:-1]),"st8_e":tuple(E[11:7:-1]),"coupled_cost":tot_c,
 }
def _score_o1_variant(cv1,vi,m):
 ad,sb,xr,an,sl,ul,rr,sr=m.add32,m.sub32,m.xor32,m.and32,m.sel32,m.ult32,m.ror32,m.shr32
 S0=lambda x:xr(xr(rr(x,2),rr(x,13)),rr(x,22))
 S1=lambda x:xr(xr(rr(x,6),rr(x,11)),rr(x,25))
 s0=lambda x:xr(xr(rr(x,7),rr(x,18)),sr(x,3))
 ch=lambda x,y,z:xr(an(x,y),an(m.not32(x),z))
 mj=lambda x,y,z:xr(xr(an(x,y),an(x,z)),an(y,z))
 mn=lambda x,y:sl(ul(x,y),x,y)
 ac=lambda v:sl(m.or32(m.eq32(v,0),m.eq32(v,0x80000000)),0,sb(61,m.ctz32(v)<<1))
 def br(v,mr):
  b=ac(v)
  for r in range(1,mr+1):b=mn(ac(sb(v,r)),b)
  return b
 fa6=an(vi,1);v=sr(vi,1);fa5=an(v,1);v=sr(v,1);fe5=an(v,1);v=sr(v,1)
 fr9=an(v,1);v=sr(v,1);r9=an(v,1);v=sr(v,1);fC=an(v,1);q=sr(v,1)
 md=ul(2,q);rc=sl(md,sb(q,3),q)
 C=xr(ad(sl(md,(-K40[11])&M32,(-K40[10])&M32),rc),fC<<31)
 e6=sb(0,sb(sb(ad(C,K40[9]),r9),fr9<<31))
 e5=sb(0,sb(ad(ad(S1(C),ch(C,C,e6)),K40[8]),fe5<<31))
 a5=fa5<<31;a6=fa6<<31;a4=ad(C,mj(0,a6,a5))
 a3=ad(ad(C,S0(a6)),mj(a6,a5,a4))
 a2=ad(ad(sb(e6,a6),S0(a5)),mj(a5,a4,a3))
 a1=ad(ad(sb(e5,a5),S0(a4)),mj(a4,a3,a2))
 at=(a1,a2,a3,a4,a5,a6,0,0);a,b,c,d,e,f,g,h=cv1;wp=[0]*8
 for r in range(8):
  t1=sb(at[r],ad(S0(a),mj(a,b,c)))
  wp[r]=sb(sb(sb(sb(t1,h),S1(e)),ch(e,f,g)),K40[r])
  h,g,f,e,d,c,b,a=g,f,e,ad(d,t1),c,b,a,at[r]
 cw=[ad(s0(wp[i+1]),wp[i])for i in range(7)]+[wp[7]];tot=0
 for k in range(10,16):
  t=k+7;mr=2 if k<12 else 4
  ks=sl(md,ad(C,K40[10]),0)if k==10 else(sl(md,0,ad(C,K40[11]))if k==11 else K40[k])
  tot=ad(tot,br(ks,mr));ct=cw[t-16];bt=99999
  for rw in(0,1):bt=mn(ad(ac(sb(ct,rw)),mn(br(K40[t],4),br(sb(ad(K40[t],ct),rw),4))),bt)
  tot=ad(tot,bt)
 b16=99999
 for r16 in(0,1):
  rm16=sb(cw[0],r16);c16=ad(ac(rm16),mn(br(K40[16],4),br(ad(K40[16],rm16),4)))
  for m23 in(0,1):
   b23=cw[7]if m23==0 else ad(cw[7],rm16)
   for r23 in(0,1,2):
    rm23=sb(b23,r23)
    b16=mn(ad(c16,ad(ac(rm23),mn(br(K40[23],4),br(ad(K40[23],rm23),4)))),b16)
 return ad(tot,b16)
def mine_b0_prefix(idx_start,idx_count,m=None):
 if m is None:m=Mach()
 bc=99999;bi=0;bv=0;idx=idx_start;end=idx_start+idx_count
 while m.br(m.ult32(idx,end)):
  cv1=compress40(IV,(0,)*14+(0,idx));vi=0
  while m.br(m.ult32(vi,384)):
   c=_score_o1_variant(cv1,vi,m);lt=m.ult32(c,bc)
   bc=m.sel32(lt,c,bc);bi=m.sel32(lt,idx,bi);bv=m.sel32(lt,vi,bv)
   vi=m.add32(vi,1)
  idx=m.add32(idx,1)
 return(bc,bi,bv)
OP_XOR,OP_AND,OP_OR,OP_ANDN=0,1,2,3
def _verify_s0s1_plan():
 m_s0=[(1<<((i+7)&31))^(1<<((i+18)&31))^((1<<(i+3))if i+3<32 else 0)for i in range(32)]
 m_s1=[(1<<((i+17)&31))^(1<<((i+19)&31))^((1<<(i+10))if i+10<32 else 0)for i in range(32)]
 vals=[1<<i for i in range(32)]
 v2i={vals[i]:i for i in range(32)}
 for idx,(a,b)in enumerate(S0S1_STEPS):
  v=vals[a]^vals[b];vals.append(v);v2i[v]=32+idx
 s0_i=[v2i[m]for m in m_s0];s1_i=[v2i[m]for m in m_s1]
 need=set(s1_i)
 for i in range(len(S0S1_STEPS)-1,-1,-1):
  if(32+i)in need:a,b=S0S1_STEPS[i];need.add(a);need.add(b)
 return s0_i,s1_i,[i for i in range(len(S0S1_STEPS))if(32+i)in need],[i for i in range(len(S0S1_STEPS))if(32+i)not in need]
class BitDAG:
 def __init__(self):
  self.ops=[];self.cap_s0=None
 def cbit(self,b):return(-1,1 if b else 0)
 def inv(self,w):return(w[0],w[1]^1)
 def _emit(self,op,n1,n2):
  if op in(OP_XOR,OP_AND,OP_OR)and n1>n2:n1,n2=n2,n1
  nid=NIN+len(self.ops);self.ops.append((op,n1,n2));return nid
 def X(self,a,b):
  if a[0]==-1:return b if a[1]==0 else self.inv(b)
  if b[0]==-1:return a if b[1]==0 else self.inv(a)
  if a[0]==b[0]:return(-1,a[1]^b[1])
  return(self._emit(OP_XOR,a[0],b[0]),a[1]^b[1])
 def A(self,a,b):
  if a[0]==-1:return(-1,0)if a[1]==0 else b
  if b[0]==-1:return(-1,0)if b[1]==0 else a
  if a[0]==b[0]:return a if a[1]==b[1]else(-1,0)
  if a[1]==0 and b[1]==0:return(self._emit(OP_AND,a[0],b[0]),0)
  if a[1]==1 and b[1]==1:return(self._emit(OP_OR,a[0],b[0]),1)
  return(self._emit(OP_ANDN,a[0],b[0]),0)if a[1]==0 else(self._emit(OP_ANDN,b[0],a[0]),0)
 def O(self,a,b):return self.inv(self.A(self.inv(a),self.inv(b)))
 def s1_bit(self,w,i):
  b=self.X(w[(i+17)&31],w[(i+19)&31])
  return self.X(b,w[i+10])if i+10<32 else b
 def s0_bit(self,w,i):
  b=self.X(w[(i+7)&31],w[(i+18)&31])
  return self.X(b,w[i+3])if i+3<32 else b
 def S1_bit(self,w,i):return self.X(self.X(w[(i+6)&31],w[(i+11)&31]),w[(i+25)&31])
 def S0_bit(self,w,i):return self.X(self.X(w[(i+2)&31],w[(i+13)&31]),w[(i+22)&31])
 def S0p(self,w,i):self.pw=self.X(w[(i+13)&31],w[(i+22)&31]);return self.X(w[(i+2)&31],self.pw)
 def S0w(self,w):return[self.S0_bit(w,i)for i in range(32)]
 def S1w(self,w):return[self.S1_bit(w,i)for i in range(32)]
 def fa(self,a,b,c):
  if c[0]==-1:return(self.X(a,b),self.A(a,b))if c[1]==0 else(self.inv(self.X(a,b)),self.O(a,b))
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
   if(cval>>i)&1:out[i]=self.inv(self.X(a[i],c));c=self.O(a[i],c)
   else:out[i]=self.X(a[i],c);c=self.A(a[i],c)
  out[31]=self.X(a[31],c)
  if(cval>>31)&1:out[31]=self.inv(out[31])
  return out
 def a3c(self,x,y,z,u,U,need_u=True):return self.add3_col_w5(x,self.X(x,y),z,u,U,need_u)
 def add3_col_w5(self,x,w5,z,u,U,need_u=True):
  X,O,inv=self.X,self.O,self.inv
  w6=X(z,w5);s=X(U,w6);w9=X(u,w6);w10=O(U,inv(w9));w11=O(w5,X(x,z))
  return s,(X(w6,inv(w10))if need_u else self.cbit(0)),X(w10,inv(w11))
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
 def dpv(self,x):return[None,None]+[self.X(x[i],x[i+1])for i in range(2,31)]
 def dpv1(self,x):return[None]+[self.X(x[i],x[i+1])for i in range(1,31)]
 def pcol(self,s,x,d,q):return self.X(s,q),self.X(d,self.A(self.X(s,x),q))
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
 def add4_interleaved(self,s1_src,B,s0_src,D,s1_pre=None,s0_pre=None,dx=None):
  X,A,O,a3c,fa,pc=self.X,self.A,self.O,self.a3c,self.fa,self.pcol
  out=[None]*32
  a0=s1_pre[0]if s1_pre is not None else self.s1_bit(s1_src,0)
  c0=s0_pre[0]if s0_pre is not None else self.s0_bit(s0_src,0)
  p=X(a0,B[0]);q=X(c0,D[0]);out[0]=X(p,q)
  k1=A(a0,B[0]);k2=A(c0,D[0]);k3=A(p,q)
  u,U=k1,O(X(k1,k2),k3);c2=self.cbit(0)
  for i in range(1,30):
   ai=s1_pre[i]if s1_pre is not None else self.s1_bit(s1_src,i)
   ci=s0_pre[i]if(s0_pre is not None and i<len(s0_pre))else self.s0_bit(s0_src,i)
   s3,u,U=a3c(ai,B[i],ci,u,U,True)
   if dx is None:out[i],c2=fa(s3,D[i],c2)
   elif i==1:out[1]=X(s3,D[1]);c2=X(A(s3,D[1]),D[2])
   else:out[i],c2=pc(s3,D[i],dx[i],c2)
  a30=s1_pre[30]if s1_pre is not None else self.s1_bit(s1_src,30)
  c30=s0_pre[30]if(s0_pre is not None and 30<len(s0_pre))else self.s0_bit(s0_src,30)
  s30,_,U31=a3c(a30,B[30],c30,u,U,False)
  out[30],c31=fa(s30,D[30],c2)if dx is None else pc(s30,D[30],dx[30],c2)
  a31=s1_pre[31]if s1_pre is not None else self.s1_bit(s1_src,31)
  c31s=s0_pre[31]if(s0_pre is not None and 31<len(s0_pre))else self.s0_bit(s0_src,31)
  out[31]=X(X(X(a31,B[31]),X(c31s,U31)),c31 if dx is not None else X(D[31],c31));return out
 def t1hg_add3_fused(self,h,u,S1w,Ww,cin_tot=0):
  X,A,O,inv,a3c=self.X,self.A,self.O,self.inv,self.a3c
  cin0=cin_tot&1;cin1=cin_tot>>1;out=[None]*32
  s0_u=u[0]if cin0==0 else inv(u[0])
  c1=A(h[0],inv(u[0]))if cin0==0 else O(h[0],u[0])
  out[0],d1=self.fa(s0_u,S1w[0],Ww[0]);u_p=c1;U_p=X(c1,d1)
  t1_u=u[1]if cin1==0 else inv(u[1])
  c_u=A(h[1],inv(u[1]))if cin1==0 else O(h[1],u[1])
  out[1],u_p,U_p=a3c(t1_u,S1w[1],Ww[1],u_p,U_p,True)
  for i in range(2,30):
   t_cur=X(u[i],c_u);c_u=X(h[i],A(u[i],X(h[i],c_u)))
   out[i],u_p,U_p=a3c(t_cur,S1w[i],Ww[i],u_p,U_p,True)
  t30=X(u[30],c_u);c31=X(h[30],A(u[30],X(h[30],c_u)))
  out[30],_,U31=a3c(t30,S1w[30],Ww[30],u_p,U_p,False)
  out[31]=X(X(X(u[31],c31),S1w[31]),X(Ww[31],U31));return out
 def add5_w5_fused(self,Xw,W5,Zw,D,E,cin=0):
  X,O,inv,a3c,w5,fa=self.X,self.O,self.inv,self.a3c,self.add3_col_w5,self.fa
  if cin in(0,2,4):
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
   u,U=(self.cbit(0),c1)if ca==0 else(self.cbit(1),inv(c1))
  else:out[0]=inv(X(W5[0],Zw[0]));u=Xw[0];U=O(W5[0],X(Xw[0],Zw[0]))
  for i in range(1,30):out[i],u,U=w5(Xw[i],W5[i],Zw[i],u,U,True)
  out[30],_,U31=w5(Xw[30],W5[30],Zw[30],u,U,False)
  out[31]=X(W5[31],X(Zw[31],U31));return out
 def add6_piv_x38(self,s1_src,ch38,s0_pre,W22,e34,W31,dx31):
  X,a3c,fa,pc,s1b=self.X,self.a3c,self.fa,self.pcol,self.s1_bit
  out=[None]*32
  s5_0,u1,U1=self.cnt5_pair(s1b(s1_src,0),ch38[0],s0_pre[0],W22[0],e34[0])
  out[0],c6=fa(s5_0,W31[0],self.cbit(0))
  t1,u1,U1=a3c(s1b(s1_src,1),ch38[1],s0_pre[1],u1,U1,True)
  s5_1,c2=fa(t1,W22[1],e34[1]);u2,U2=self.cbit(0),c2
  out[1],c6=fa(s5_1,W31[1],c6);q6=X(c6,W31[2])
  for i in range(2,30):
   ti,u1,U1=a3c(s1b(s1_src,i),ch38[i],s0_pre[i],u1,U1,True)
   s5_i,u2,U2=a3c(ti,W22[i],e34[i],u2,U2,True)
   out[i],q6=pc(s5_i,W31[i],dx31[i],q6)
  t30,_,U1_31=a3c(s1b(s1_src,30),ch38[30],s0_pre[30],u1,U1,False)
  s5_30,_,U2_31=a3c(t30,W22[30],e34[30],u2,U2,False)
  out[30],q6=pc(s5_30,W31[30],dx31[30],q6)
  s5_31=X(X(X(X(s1b(s1_src,31),ch38[31]),X(s0_pre[31],U1_31)),W22[31]),X(e34[31],U2_31))
  out[31]=X(s5_31,q6);return out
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
 def round_interleaved(self,a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,w_use,cin_tot,delta,rem,is_r34=False,pc31_in=None,emit_pn31=False,tap=None,w_dx=None):
  X,A,O,inv,fa,a3c,w5,pc=self.X,self.A,self.O,self.inv,self.fa,self.a3c,self.add3_col_w5,self.pcol
  cin0=cin_tot&1;cin1=cin_tot>>1
  e_new=[None]*32;a_new=[None]*32;p_cur=[None]*32;D_cur=[None]*32
  tz=tz32(rem)if rem!=0 else 32;c_k=None;c_e=self.cbit(delta)
  u_a=U_a=None;t1s=[];mjs=[];c_u=u_p=U_p=q_w=None
  for i in range(32):
   dc_i=X(f[i],g_st[i]);D_cur[i]=dc_i;u_i=X(D_prev[i],A(e[i],dc_i))
   s1_i=self.S1_bit(e,i);w_i=w_use[i]
   if i==0:
    s0_u=u_i if cin0==0 else inv(u_i)
    c1=A(h[0],inv(u_i))if cin0==0 else O(h[0],u_i)
    t1r,d1=fa(s0_u,s1_i,w_i);u_p=c1;U_p=X(c1,d1)
   elif w_dx is not None:
    if i==1:f3_1,u_p,U_p=w5(h[1],u_i,s1_i,u_p,U_p,True);t1r,c2=fa(f3_1,w_i,self.cbit(cin1));q_w=X(c2,w_use[2])
    elif i<30:f3_i,u_p,U_p=w5(h[i],u_i,s1_i,u_p,U_p,True);t1r,q_w=pc(f3_i,w_i,w_dx[i],q_w)
    elif i==30:f3_30,_,U_p=w5(h[30],u_i,s1_i,u_p,U_p,False);t1r,q_w=pc(f3_30,w_i,w_dx[30],q_w)
    else:t1r=X(X(u_i,X(s1_i,U_p)),q_w)
   else:
    if i==1:t_cur=u_i if cin1==0 else inv(u_i);c_u=A(h[1],inv(u_i))if cin1==0 else O(h[1],u_i);t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,True)
    elif i<30:t_cur=X(u_i,c_u);c_u=X(h[i],A(u_i,X(h[i],c_u)));t1r,u_p,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,True)
    elif i==30:t_cur=X(u_i,c_u);c_u=X(h[30],A(u_i,X(h[30],c_u)));t1r,_,U_p=a3c(t_cur,s1_i,w_i,u_p,U_p,False)
    else:t1r=X(X(X(u_i,c_u),s1_i),X(w_i,U_p))
   if i<tz:t1_i=t1r
   elif i==tz:t1_i=inv(t1r);c_k=t1r
   elif i<31:
    if(rem>>i)&1:t1_i=inv(X(t1r,c_k));c_k=O(t1r,c_k)
    else:t1_i=X(t1r,c_k);c_k=A(t1r,c_k)
   else:
    t1_i=X(t1r,c_k)
    if(rem>>31)&1:t1_i=inv(t1_i)
   if i+1==tap:self.tw=c_k
   if is_r34:t1s.append(t1_i)
   elif i<31:e_new[i],c_e=fa(d[i],t1_i,c_e)
   else:e_new[31]=X(X(d[31],t1_i),c_e)
   pc_i=pc31_in if(i==31 and pc31_in is not None)else X(a[i],b[i]);p_cur[i]=pc_i
   if not is_r34:
    if not(i==31 and emit_pn31):mj_i=X(b[i],A(pc_i,p_prev[i]))
    pb=self.cap_s0 is not None and(1<<i)&PM
    s0_i=self.S0p(a,i)if pb else self.S0_bit(a,i)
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
 vp=plan["vp"];w_pre=plan["w_pre"];cw_msg=plan["cw_msg"]
 k_eff=plan["k_eff"];osh=plan["off_shift"]
 mode,rc,fC,r9,fr9,fe5,fa5,fa6=(vp[k]for k in("mode","rc","fC","r9","fr9","fe5","fa5","fa6"))
 C_val=vp["C"]
 s0_idx,s1_idx,s1_phase,s0_phase=_verify_s0s1_plan()
 s0s1_words=set(range(14,25))
 g=BitDAG()
 Y=[[(j*32+i,0)for i in range(32)]for j in range(8)]
 R0in=[(P0_SLOT+b,0)for b in range(NR0)];R1in=[(P1_SLOT+b,0)for b in range(NR1)]
 R2in=[(P2_SLOT+b,0)for b in range(NR2)];R4in=[(P4_SLOT+b,0)for b in range(NR4)]
 W=[None]*40;W_split={};s0s1_wires={}
 DPV={9:[None]+R2in[:30],12:[None]+R2in[30:60],14:[None]+R2in[60:90]}
 PV={24:17,25:18,26:10,27:11,28:21,29:13,30:14,31:15,32:25,33:17,34:18,35:28,36:29,37:21}
 R_PIV={12,13,14,15,17,18,21,23,25,28,29,31,32}
 assert osh[9]==0==osh[12]==osh[14]
 def dp(j,xw):
  if j not in DPV:DPV[j]=g.dpv(xw)
  return DPV[j]
 w8=Y[0];W[8]=w8
 p11_w8=[g.X(w8[j],w8[(j+11)&31])for j in range(32)]
 S0_w8=[g.X(p11_w8[(i+2)&31],w8[(i+22)&31])for i in range(32)]
 def get_s0_w8():return[g.X(p11_w8[(i+7)&31],w8[i+3])if i<29 else p11_w8[(i+7)&31]for i in range(32)]
 def get_s1_split(k):
  wk=get_W(k)
  if k not in s0s1_words:return None
  wd={i:wk[i]for i in range(32)}
  for si in s1_phase:ai,bi=S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
  s0s1_wires[k]=wd;return[wd[idx]for idx in s1_idx]
 def get_s0_split(k):
  if k not in s0s1_words:return None
  wd=s0s1_wires[k]
  for si in s0_phase:ai,bi=S0S1_STEPS[si];wd[32+si]=g.X(wd[ai],wd[bi])
  return[wd[idx]for idx in s0_idx]
 def get_W(k):
  if W[k]is not None:return W[k]
  if k<16:W[k]=Y[k-8]
  elif k==16:raw=g.add2_piv1(get_s1_split(14),get_W(9),DPV[9],plan["r16"]);W_split[16]=(raw,plan["rem16"]);W[16]=g.add2c(raw,plan["rem16"])
  elif k<23:
   j=k-7;cw=cw_msg[k]
   _,rw,rem=min((a2cc((cw-r)&M32)+min(brc(K40[k],4)[0],brc((K40[k]+cw-r)&M32,4)[0]),r,(cw-r)&M32)for r in(0,1))
   ws=get_W(j);a1=get_s1_split(k-2)
   raw=g.add2_piv1(a1,ws,DPV[j],rw)if j in(12,14)else g.add2_piv(a1,ws,dp(j,ws),rw)
   W_split[k]=(raw,rem);W[k]=g.add2c(raw,rem)
  elif k==23:
   w16u=get_W(16)if plan["m23"]==0 else W_split[16][0]
   raw=g.add3(get_s1_split(21),w16u,get_s0_w8(),plan["r23"]);W_split[23]=(raw,plan["rem23"]);W[23]=g.add2c(raw,plan["rem23"])
  else:
   s0r=list(R0in)+list(R4in)if k-15==8+JS_A32 else get_s0_split(k-15)
   j=PV.get(k);bw,dw=get_W(k-7),get_W(k-16)
   if j==k-7:bw,dw=dw,bw
   W[k]=g.add4_interleaved(get_W(k-2),bw,get_W(k-15),dw,s1_pre=get_s1_split(k-2),s0_pre=s0r,dx=dp(j,dw)if j else None)
  return W[k]
 assert mode==0 and r9 in(0,1)and all(osh[k]==0 for k in range(8,16))
 a8=list(w8);e8=list(w8);S0_a8=list(S0_w8)
 if fe5:
  a8[31]=g.inv(a8[31])
  for bi in(29,18,9):S0_a8[bi]=g.inv(S0_a8[bi])
 if fe5^fa5:e8[31]=g.inv(e8[31])
 t1_9=list(R1in)
 if fr9:t1_9[31]=g.inv(t1_9[31])
 e9=list(t1_9)
 if fa6:e9[31]=g.inv(e9[31])
 a9=g.add2(t1_9,S0_a8)
 ch10=[g.O(g.inv(e9[i]),e8[i])if((C_val>>i)&1)else g.A(e9[i],e8[i])for i in range(32)]
 a9_a8=[g.A(a9[i],a8[i])for i in range(32)];p_a9_a8=[g.X(a9[i],a8[i])for i in range(32)]
 t1_10=g.add3(g.S1w(e9),ch10,get_W(10),rc)
 if fC:t1_10[31]=g.inv(t1_10[31])
 e10=t1_10;a10=g.add3(t1_10,g.S0w(a9),a9_a8)
 p_prev=[g.X(a10[i],a9[i])for i in range(32)];maj11_lo=[g.X(a9[i],g.A(p_prev[i],p_a9_a8[i]))for i in range(31)]
 D_prev=[g.X(e9[i],e8[i])for i in range(32)];ch11=[g.X(e8[i],g.A(e10[i],D_prev[i]))for i in range(32)]
 _,r11,rem11=min((a2cc((k_eff[11]-r)&M32),r,(k_eff[11]-r)&M32)for r in range(3))
 t1_11=g.add2c(g.add3(g.S1w(e10),ch11,get_W(11),r11),rem11);e11=t1_11
 a11,pc31=g.add3_r11_pn31(t1_11,g.S0w(a10),maj11_lo,p_prev[31],p_a9_a8[31],a10[31])
 a,b,c_st,d,e,f,g_st,h=a11,a10,a9,a8,e11,e10,e9,e8
 cap=None;TT={t:j for t,j,_ in TAPS};INV={t:v for t,_,v in TAPS}
 for t in range(12,35):
  g.cap_s0=[None]*32 if t==33 else None;wt=get_W(t)
  if t in R_PIV:
   w_dx=dp(t,wt);w_use=wt;_,ct,dl,rem=min((a2cc((K40[t]-ct0-dl0)&M32),ct0,dl0,(K40[t]-ct0-dl0)&M32)for ct0 in range(4)for dl0 in range(2))
  else:
   w_dx=None;cands=[(wt,K40[t])]+([(W_split[t][0],(W_split[t][1]+K40[t])&M32)]if t in W_split else[])
   _,w_use,ct,dl,rem=min(((a2cc((kv-ct0-dl0)&M32),wc,ct0,dl0,(kv-ct0-dl0)&M32)for wc,kv in cands for ct0 in range(4)for dl0 in range(2)),key=lambda x:x[0])
  e_new,a_new,p_cur,D_cur=g.round_interleaved(a,b,c_st,d,e,f,g_st,h,p_prev,D_prev,w_use,ct,dl,rem,is_r34=(t==34),pc31_in=pc31,emit_pn31=(t<34),tap=TT.get(t),w_dx=w_dx)
  if t in TT:tw=g.inv(g.tw)if INV[t]else g.tw;acc=tw if t==13 else g.A(acc,tw)
  pc31=g.pn31 if t<34 else None
  if t==33:cap=[g.cap_s0[(5*i+13)&31]for i in range(NR0+NR4)];g.cap_s0=None
  p_prev,D_prev=p_cur,D_cur;h,g_st,f,e,d,c_st,b,a=g_st,f,e,e_new,c_st,b,a,a_new
 Q34,a33,a32,a31,e34,e33,e32,e31=a,b,c_st,d,e,f,g_st,h
 w35=get_W(35)
 D_cur=[g.X(e33[i],e32[i])for i in range(32)];u35=[g.X(D_prev[i],g.A(e34[i],D_cur[i]))for i in range(32)];D_prev=D_cur
 raw35=g.t1hg_add3_fused(e31,u35,g.S1w(e34),w35,cin_tot=plan["cin35"]);t1_35=g.add2c(raw35,plan["rem35"])
 D12=g.dpv1(t1_35);e35=g.add2_piv1(a31,t1_35,D12,cin=plan["delta35"])
 w36=get_W(36)
 _,r36,rem36=min(((517 if r in(0,2,4)else 520)+a2cc((K40[36]-r)&M32),r,(K40[36]-r)&M32)for r in range(5))
 D_cur=[g.X(e34[i],e33[i])for i in range(32)];u36=[g.X(D_prev[i],g.A(e35[i],D_cur[i]))for i in range(32)];D_prev=D_cur
 e36=g.add2c(g.add5_w5_fused(e32,u36,g.S1w(e35),a32,w36,cin=r36),rem36)
 w37=get_W(37)
 _,r37,rem37=min(((517 if r in(0,2,4)else 520)+a2cc((K40[37]-r)&M32),r,(K40[37]-r)&M32)for r in range(5))
 D_cur=[g.X(e35[i],e34[i])for i in range(32)];u37=[g.X(D_prev[i],g.A(e36[i],D_cur[i]))for i in range(32)]
 S1e36=g.S1w(e36);assert r37==3
 D14=g.dpv1(a33)
 V9=g.add2c(g.add2_piv1(g.first3_w5(e33,u37,w37,2),a33,D14,cin=1-r9),rem37)
 D9=g.dpv1(V9);e37=g.add2_piv1(S1e36,V9,D9,cin=r9)
 ch38=[g.A(g.inv(e37[i]),e35[i])for i in range(32)]
 X38=g.add6_piv_x38(get_W(36),ch38,get_s0_split(23),get_W(22),e34,get_W(31),DPV[31])
 z39=g.add5_dual_piv_z39(get_W(37),get_s0_split(24),e35,get_W(23),DPV[23],get_W(32),DPV[32])
 e36o=list(e36)
 if fe5^fa5:e36o[31]=g.inv(e36o[31])
 outs=(e36o,V9,[a32[(5*i)&31]for i in range(32)],X38,t1_35,Q34,a33,z39,cap[:NR0],e37,D9[1:],D12[1:],D14[1:],cap[NR0:],[acc])
 out_nodes=[w[0]for wl in outs for w in wl]
 out_pols=tuple(w[1]for wl in outs for w in wl)
 ops=g.ops;op_counts=[0,0,0,0]
 for op,_,_ in ops:op_counts[op]+=1
 N=NIN+len(ops);uses=[0]*N;out_slot=[-1]*N;last_use=[-1]*N
 for idx,(op,n1,n2)in enumerate(ops):
  uses[n1]+=1;uses[n2]+=1;last_use[n1]=idx;last_use[n2]=idx
 for slot,nid in enumerate(out_nodes):out_slot[nid]=slot;uses[nid]+=1
 assert len(ops)==41991 and all(u>0 for u in uses[NIN:])
 born_out=[out_nodes[r]-NIN for r in range(NIN)]
 cur_live=peak_live=sum(1 for r in range(NIN)if uses[r]);rem0=list(uses)
 for idx,(op,n1,n2)in enumerate(ops):
  rem0[n1]-=1
  if rem0[n1]==0:cur_live-=1
  rem0[n2]-=1
  if rem0[n2]==0:cur_live-=1
  cur_live+=1
  if cur_live>peak_live:peak_live=cur_live
 reg_of=[-1]*N
 for r in range(NIN):reg_of[r]=r
 rem_u=list(uses);free_hi=[];free_lo={r for r in range(NIN)if uses[r]==0};next_reg=NIN;stream=[]
 for idx,(op,n1,n2)in enumerate(ops):
  nid=NIN+idx;r1=reg_of[n1];r2=reg_of[n2]
  rem_u[n1]-=1
  if rem_u[n1]==0:(free_lo.add(r1)if r1<NIN else free_hi.append(r1))
  rem_u[n2]-=1
  if rem_u[n2]==0:(free_lo.add(r2)if r2<NIN else free_hi.append(r2))
  slot=out_slot[nid]
  if slot>=0:
   assert slot in free_lo;free_lo.remove(slot);dst=slot
  else:
   lu=last_use[nid];best_r= -1;best_bo=10**9
   for r in sorted(free_lo):
    bo=born_out[r]
    if bo>lu and bo<best_bo:best_bo=bo;best_r=r
   if best_r>=0:free_lo.remove(best_r);dst=best_r
   elif free_hi:dst=free_hi.pop()
   else:dst=next_reg;next_reg+=1
  reg_of[nid]=dst;stream.append((op,dst,r1,r2))
 assert next_reg<=2048
 packed=b"".join(struct.pack("<I",(op<<30)|((d&1023)<<20)|((x&1023)<<10)|(y&1023))for op,d,x,y in stream)
 packed+=bytes(-len(packed)%32)
 for j in(1,2,3):packed+=int("".join(str(s[j]>>10)for s in reversed(stream)),2).to_bytes(32* -(-len(stream)//256),"little")
 return{
  "stream":tuple(stream),"out_pols":out_pols,"n_regs":next_reg,"peak_live":peak_live,
  "ph":len(stream),"n_xor":op_counts[0],"n_and":op_counts[1],"n_or":op_counts[2],
  "n_andn":op_counts[3],"n_out_not":sum(out_pols),"bc_bytes":len(packed),
  "bc_sha256":hashlib.sha256(packed).hexdigest(),
 }
def rk256(kernel,regs,m=None):
 stream=kernel["stream"];out_pols=kernel["out_pols"];M=M256
 if m is None:
  for op,dst,r1,r2 in stream:
   if op==0:regs[dst]=regs[r1]^regs[r2]
   elif op==1:regs[dst]=regs[r1]&regs[r2]
   elif op==2:regs[dst]=regs[r1]|regs[r2]
   else:regs[dst]=regs[r1]&~regs[r2]
  for s,p in enumerate(out_pols):
   if p:regs[s]^=M
 else:
  for op,dst,r1,r2 in stream:
   if op==0:regs[dst]=m.xor256(regs[r1],regs[r2])
   elif op==1:regs[dst]=m.and256(regs[r1],regs[r2])
   elif op==2:regs[dst]=m.or256(regs[r1],regs[r2])
   else:regs[dst]=m.andn256(regs[r1],regs[r2])
  for s,p in enumerate(out_pols):
   if p:regs[s]=m.not256(regs[s])
def _perm5_py(x):
 y=x&0x01010101
 for r in range(1,8):y|=(((x>>(4*r))|(x<<(32-4*r)))&(0x01010101<<r))
 return y
def _unperm5_py(w):
 y=w&0x01010101
 for r in range(1,8):s=(12*r)&31;y|=(((w>>s)|(w<<(32-s)))&(0x01010101<<r))
 return y
def _S0C(x):return _S0(x)^(((x>>2|x<<30)&M32)&PM)
def _ret_words(y8):return _S0C(_unperm5_py(y8[JS_A32])),(_S1(y8[0]^_FL)+y8[1]+_R9)&M32,y8[1]^(y8[1]>>1),y8[4]^(y8[4]>>1),y8[6]^(y8[6]>>1)
def rec_eval_1lane(plan,Y8,m=None):return rec1ret(plan,Y8,m,False)[0]
def rec1ret(plan,Y8,m=None,want_ret=True):
 w_pre=plan["w_pre"];delta35=plan["delta35"];cw_msg=plan["cw_msg"];vp=plan["vp"]
 if m is None:
  M=M32;kk=K40;w=list(w_pre)+list(Y8)+[0]*24
  for t in range(16,40):
   x=w[t-2];y=w[t-15]
   w[t]=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+w[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+w[t-16])&M
  a,b,c,d=plan["st8_a"];e,f,g,h=plan["st8_e"];tf=1
  for t in range(8,34):
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+kk[t]+w[t])&M
   if want_ret and 13<=t<=15:ct,_,rem=plan["tp"][t-13];_,j,iv=TAPS[t-13];mk=(1<<j)-1;tf&=((((t1-kk[t]+ct)&mk)+(rem&mk))>>j&1)^iv
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&M
   h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
  t1_34=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+kk[34]+w[34])&M
  e34=(d+t1_34)&M;Q34=(t1_34+((a^b)&c))&M;a33,a32,a31,e33,e32,e31=a,b,c,e,f,g
  t1f=(e31+(((e34>>6)|(e34<<26))^((e34>>11)|(e34<<21))^((e34>>25)|(e34<<7)))+(e32^(e34&(e33^e32)))+kk[35]+w[35])&M
  e35=(a31+t1f)&M
  e36=(a32+e32+(((e35>>6)|(e35<<26))^((e35>>11)|(e35<<21))^((e35>>25)|(e35<<7)))+(e33^(e35&(e34^e33)))+kk[36]+w[36])&M
  S1e36=((e36>>6)|(e36<<26))^((e36>>11)|(e36<<21))^((e36>>25)|(e36<<7))
  e37=(a33+e33+S1e36+(e34^(e36&(e35^e34)))+kk[37]+w[37])&M
  out=(e36^_FL,(e37-S1e36-_R9)&M,_perm5_py(a32),(e34+((~e37&M)&e35)+w[38])&M,(t1f-delta35)&M,Q34,a33,(e35+w[39])&M)
  return(out,_S0C(a32),e37,tf)if want_ret else(out,0,0,0)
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
  if 13<=t<=15:
   ct,dl,rem=plan["tp"][t-13];_,j,iv=TAPS[t-13];mk=(1<<j)-1
   t1_pre=ad(ad(h,mS1(e)),ad(ch,ad(w[t],ct)))
   t1=ad(t1_pre,(K40[t]-ct)&M32)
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
 X38=ad(ad(e34,an(m.not32(e37),e35)),w[38])
 z39=ad(e35,w[39])
 a32p=an(a32,0x01010101)
 for r in range(1,8):a32p=m.or32(a32p,an(rr(a32,4*r),0x01010101<<r))
 return(e36,V9,a32p,X38,t1_35_raw,Q34,a33,z39),s0a,e37,tf
def enc_invert_digest(plan,walk_out):
 e36v,Rv,a32pv,X38v,t1_35_raw,Q34v,a33v,z39v=walk_out;a32v=_unperm5_py(a32pv);e36v^=_FL;e37v=(Rv+_S1(e36v)+_R9)&M32
 t1_35v=(t1_35_raw+plan["delta35"])&M32;t1_37v=(e37v-a33v)&M32;t1_36v=(e36v-a32v)&M32
 a34v=(Q34v+(a33v&a32v)+_S0(a33v))&M32
 t1_38v=(X38v+(e37v&e36v)+_S1(e37v)+K40[38])&M32;e38v=(a34v+t1_38v)&M32
 a35v=(t1_35v+_S0(a34v)+_maj(a34v,a33v,a32v))&M32
 a36v=(t1_36v+_S0(a35v)+_maj(a35v,a34v,a33v))&M32
 a37v=(t1_37v+_S0(a36v)+_maj(a36v,a35v,a34v))&M32
 a38v=(t1_38v+_S0(a37v)+_maj(a37v,a36v,a35v))&M32
 t1_39v=(z39v+_S1(e38v)+_ch(e38v,e37v,e36v)+K40[39])&M32
 a39v=(t1_39v+_S0(a38v)+_maj(a38v,a37v,a36v))&M32;e39v=(a35v+t1_39v)&M32
 cv2=tuple((st+ci)&M32 for st,ci in zip((a39v,a38v,a37v,a36v,e39v,e38v,e37v,e36v),plan["cv1"]))
 return struct.pack(">8I",*_c40k(cv2,_PK40))
def b128(plan,Y8):
 w_pre=plan["w_pre"];osh=plan["off_shift"]
 b1_w=list(w_pre)+[((Y8[j]-osh[8+j])&M32)for j in range(8)]
 return plan["b0_bytes"]+struct.pack(">16I",*b1_w)
def rec2p(sfn,is_dp_fn,seed_a,seed_b,cr,kchk):
 D=max(1,(cr+kchk-1)//kchk)
 chk_a=[None]*(kchk+1);chk_b=[None]*(kchk+1);calls=0
 def walk_p1(start,chks):
  nonlocal calls
  x=start;ci=0
  for s in range(cr):
   if s%D==0:chks[ci]=x;ci+=1
   x=sfn(x);calls+=1
   if is_dp_fn(x):return s+1,x
  return-1,None
 len_a,dp_a=walk_p1(seed_a,chk_a)
 if len_a<0:return None,None,calls
 len_b,dp_b=walk_p1(seed_b,chk_b)
 if len_b<0 or dp_a!=dp_b:return None,None,calls
 if len_a<len_b:len_a,len_b=len_b,len_a;chk_a,chk_b=chk_b,chk_a
 diff=len_a-len_b
 def eval_at(chks,step_idx):
  nonlocal calls
  q,r=divmod(step_idx,D);x=chks[q]
  for _ in range(r):x=sfn(x);calls+=1
  return x
 xa_lo=eval_at(chk_a,diff)
 if xa_lo==chk_b[0]:return None,None,calls
 lo,hi=0,(len_b-1)//D
 while lo<hi:
  mid=(lo+hi+1)//2
  xa=eval_at(chk_a,diff+mid*D)
  if xa==chk_b[mid]:hi=mid-1
  else:lo=mid;xa_lo=xa
 xa,xb=xa_lo,chk_b[lo]
 for _ in range(D+2):
  na,nb=sfn(xa),sfn(xb);calls+=2
  if na==nb:return(xa,xb,calls)if xa!=xb else(None,None,calls)
  xa,xb=na,nb
 return None,None,calls
_Z80_PLANES=tuple(range(19,32))+tuple(range(32,96))+tuple(range(108,122))
_WIN12_PLANES=tuple(range(96,108))
_TAG48_PLANES=tuple(range(128,144))+tuple(range(160,192))
def _trail_seed_y8(plan,seed8,tid,m=None):
 if m is None:return rec1ret(plan,(seed8[0]^tid,)+seed8[1:])
 return rec1ret(plan,(m.xor32(seed8[0],tid),)+seed8[1:],m=m)
def _get_bits_256(regs,lmask,planes,m,is64=False):
 v=0
 for idx,p in enumerate(planes):
  b=m.ne256(m.and256(regs[p],lmask),0)
  v=m.or64(v,b<<idx)if is64 else m.or32(v,b<<idx)
 return v
_RET_MAP=tuple(((P0_SLOT+i if i<NR0 else P4_SLOT+i-NR0),0,(5*i+13)&31)for i in range(NR0+NR4))+tuple((P1_SLOT+i,1,i)for i in range(NR1))+tuple((P2_SLOT+i,2+i//30,i%30+1)for i in range(NR2))
def _set_lane_256(regs,lmask,seed,m):
 y8,s0a,s1e=seed[:3];ne32,an32,sr32,sl256,or256,an256=m.ne32,m.and32,m.shr32,m.sel256,m.or256,m.and256
 ws=(s0a,s1e,m.xor32(y8[1],sr32(y8[1],1)),m.xor32(y8[4],sr32(y8[4],1)),m.xor32(y8[6],sr32(y8[6],1)))
 nmask=m.not256(lmask)
 for j in range(8):
  wj=y8[j];b0=j<<5
  for i in range(32):
   p=b0+i;rp=regs[p];regs[p]=sl256(ne32(an32(sr32(wj,i),1),0),or256(rp,lmask),an256(rp,nmask))
 for p,wi,sh in _RET_MAP:
  rp=regs[p];regs[p]=sl256(ne32(an32(sr32(ws[wi],sh),1),0),or256(rp,lmask),an256(rp,nmask))
def _tag48(m,x):
 t=m.or64(m.and32(x[4],0xFFFF),x[5]<<16);return m.sel64(m.eq64(t,0),1,t)
def _isdp(m,tf,x,Tp):
 z=m.or32(m.or32(m.xor32(m.shr32(x[0],12),0x7F),x[1]),m.or32(x[2],m.and32(x[3],0x03FFF000)))
 return m.and32(m.and32(m.eq32(z,0),m.ult32(m.and32(x[3],0xFFF),Tp)),tf)
def run_attack_loop_counted(plan,kernel,regs,seed8,B_lim,H1_CAP,H2_CAP,H3_CAP,tmax,CMAX,Tp,c_age,s1,s2,m,init_lanes=False,fp=None):
 n_slots=tmax+256+CMAX;ng=(n_slots+15)//16;nw=3*ng;table=[0]*nw;M48=(1<<48)-1
 wi=0
 while m.br(m.ult32(wi,nw)):table[m.addr(wi,nw)]=0;wi=m.add32(wi,1)
 lane_tid=list(range(256));age_lo=[0]*256;age_hi=[0]*256;next_tid=256
 if init_lanes:
  for k in range(256):
   _set_lane_256(regs,m.shl256(1,k),_trail_seed_y8(plan,seed8,k,m),m)
 h1_lo=h1_hi=h2_lo=h2_hi=h3=fin=cuts=0
 B_mid_lim=(B_lim+(1<<32)-1)>>32;bm_lo=bm_hi=0
 last_lo=(B_mid_lim-1)&M64;last_hi=(B_mid_lim-1)>>64;rem=B_lim&M32
 rem_chunk=rem if rem else(1<<32)
 def lt128(alo,ahi,blo,bhi):
  return m.ult64(alo,blo)if m.eq64(ahi,bhi)else m.ult64(ahi,bhi)
 def scan(tag,tid):
  gi=0
  while m.br(m.ult32(gi,ng)):
   ws=[table[m.addr(3*gi+q,nw)]for q in range(3)];hit=0;h_sl=0
   for sl in range(16):
    q,o=divmod(48*sl,256);v=(ws[q]>>o)&M64
    if o+48>256:v=m.or64(v,(ws[q+1]<<(256-o))&M64)
    eq=m.eq64(m.and64(v,M48),tag);hit=m.or64(hit,eq);h_sl=m.sel32(eq,sl,h_sl)
   if m.br(hit):return("COLL_CAND",(gi*16+h_sl,tid))
   gi=m.add32(gi,1)
 def ins(tid,tag):
  tgi,tsl=tid>>4,m.and32(tid,15);ws=[table[m.addr(3*tgi+q,nw)]for q in range(3)];wn=list(ws)
  for sl in range(16):
   q,o=divmod(48*sl,256);c=m.eq32(tsl,sl)
   wn[q]=m.sel256(c,m.or256(m.and256(ws[q],((M48<<o)&M256)^M256),(tag<<o)&M256),wn[q])
   if o+48>256:wn[q+1]=m.sel256(c,m.or256(m.and256(ws[q+1],(M48>>(256-o))^M256),tag>>(256-o)),wn[q+1])
  for q in range(3):table[m.addr(3*tgi+q,nw)]=wn[q]
 while m.br(lt128(bm_lo,bm_hi,B_mid_lim&M64,B_mid_lim>>64)):
  is_last=m.and64(m.eq64(bm_lo,last_lo),m.eq64(bm_hi,last_hi))
  end_lo=m.sel32(is_last,rem,0);chunk_lo=m.sel64(is_last,rem_chunk,1<<32)
  b_lo=0
  while True:
   rk256(kernel,regs,m=m)
   acc=regs[ACC_SLOT];f1=m.ne256(acc,0);b_lo=m.add32(b_lo,1);f2=m.eq32(b_lo,end_lo)
   if m.br(m.or32(f1,f2)):
    if m.br(f1):
     h1_lo=m.add64(h1_lo,1);h1_hi=m.add64(h1_hi,m.eq64(h1_lo,0))
     if m.br(lt128(H1_CAP&M64,H1_CAP>>64,h1_lo,h1_hi)):return("H1_CAP",None)
     for p in range(s1,s1+s2):acc=m.and256(acc,regs[p])
     if m.br(m.ne256(acc,0)):
      h2_lo=m.add64(h2_lo,1);h2_hi=m.add64(h2_hi,m.eq64(h2_lo,0))
      if m.br(lt128(H2_CAP&M64,H2_CAP>>64,h2_lo,h2_hi)):return("H2_CAP",None)
      z80=regs[_Z80_PLANES[0]]
      for p in _Z80_PLANES[1:]:z80=m.or256(z80,regs[p])
      acc=m.and256(acc,m.not256(z80))
      if m.br(m.ne256(acc,0)):
       h3=m.add32(h3,1)
       if m.br(m.ult32(H3_CAP,h3)):return("H3_CAP",None)
       while m.br(m.ne256(acc,0)):
        lane=m.ctz256(acc);acc=m.and256(acc,m.sub256(acc,1))
        lmask=m.shl256(1,lane)
        low12=_get_bits_256(regs,lmask,_WIN12_PLANES,m,False)
        if m.br(m.ult32(low12,Tp)):
         fin=m.add32(fin,1)
         if m.br(m.ult32(tmax,fin)):return("TMAX",None)
         tag=_get_bits_256(regs,lmask,_TAG48_PLANES,m,True);tag=m.sel64(m.eq64(tag,0),1,tag)
         tid=lane_tid[m.addr(lane,256)]
         r=scan(tag,tid)
         if r:return r
         ins(tid,tag)
         lane_tid[m.addr(lane,256)]=next_tid
         age_lo[m.addr(lane,256)]=0;age_hi[m.addr(lane,256)]=0
         _set_lane_256(regs,lmask,_trail_seed_y8(plan,seed8,next_tid,m),m)
         next_tid=m.add32(next_tid,1)
    if m.br(f2):break
  for k in range(256):
   prev=age_lo[k];age_lo[k]=m.add64(prev,chunk_lo)
   age_hi[k]=m.add64(age_hi[k],m.ult64(age_lo[k],prev))
   if m.br(lt128(c_age&M64,c_age>>64,age_lo[k],age_hi[k])):
    cuts=m.add32(cuts,1)
    if m.br(m.ult32(CMAX,cuts)):return("CMAX",None)
    lane_tid[m.addr(k,256)]=next_tid;age_lo[m.addr(k,256)]=0;age_hi[m.addr(k,256)]=0
    _set_lane_256(regs,m.shl256(1,k),_trail_seed_y8(plan,seed8,next_tid,m),m)
    next_tid=m.add32(next_tid,1)
  bm_lo=m.add64(bm_lo,1);bm_hi=m.add64(bm_hi,m.eq64(bm_lo,0))
 if fp is None:return("DONE",None)
 nb,off,j0=fp[:3];sf=fp[3]if len(fp)>3 else(lambda x:(lambda o:(o[0],o[3]))(rec1ret(plan,x,m=m)));df=fp[4]if len(fp)>4 else(lambda t,x:_isdp(m,t,x,Tp))
 for t_,g_ in(fp[5]if len(fp)>5 else()):ins(t_,g_)
 j=j0;bl,bh=fp[6]if len(fp)>6 else(0,0);li=0
 while m.br(m.ult32(li,256)):
  lane=m.and32(m.add32(off,li),255);lmask=m.shl256(1,lane)
  x=tuple(_get_bits_256(regs,lmask,range(32*w,32*w+32),m)for w in range(8));tid=lane_tid[m.addr(lane,256)]
  while True:
   x,tf=sf(x);j=m.add32(j,1);dp=df(tf,x);wr=m.eq32(j,0)
   if m.br(m.or32(dp,wr)):
    if m.br(dp):
     tag=_tag48(m,x)
     r=scan(tag,tid)
     if r:return r
     ins(tid,tag)
    if m.br(wr):
     bl=m.add64(bl,1);bh=m.add64(bh,m.eq64(bl,0))
     if m.br(m.and64(m.eq64(bl,nb&M64),m.eq64(bh,nb>>64))):return("POOL",x)
    if m.br(dp):break
  li=m.add32(li,1)
 return("FIN_DONE",None)
D_REF,N_COMP40=60998,69058
TWO122,TWO256,TWO257=Dm(1<<122),Dm(1<<256),Dm(1<<257)
def _bcdf(n,th,kx,ln1mt=None,r=None):
 if ln1mt is None:ln1mt=(Dm(1)-th).ln()
 if r is None:r=th/(Dm(1)-th)
 n=Dm(n);p=(n*ln1mt).exp();o=[];a=Dm(0)
 for i in range(kx+1):a+=p;o.append(a);p=p*(n-i)/(i+1)*r
 return o
def _cl(x):return int(x.to_integral_value(rounding="ROUND_CEILING"))
def certify_plan(kernel,rec_1lane_gates,rcn,s1=12,s2=7,KR=Dm("14.5"),KAPPA=24,CMAX=7,fast_pair=None):
 PH,n_regs=kernel["ph"],kernel["n_regs"]
 total_mem=kernel["bc_bytes"]+4*(kernel["n_out_not"]+sum(rcn))+5324+FIN_CODE+(n_regs+4)*32+64+5120+2048+TABLE_BYTES
 assert total_mem<=(1<<20)
 nw_tbl=TABLE_BYTES//32;n_slots=nw_tbl//3*16;tmax=n_slots-256-CMAX;kchk=(nw_tbl//2)-1
 _pool_cache={}
 def eval_lemma2(Tp,B_int,eps_hazard=Dm(0),G=0):
  theta=Dm(Tp)/TWO122;L=TWO122/Dm(Tp);E=Dm(256*B_int);Gd=Dm(G);L1=L+1
  ln1mt=(Dm(1)-theta).ln();hscale=Dm(1)-eps_hazard
  U=lambda e:(-(hscale*e*(e-1)/TWO257)).exp()
  P_no_coll=U(E)
  t_split=max(0,B_int-int(Dm(14)*L))
  pts=[0]+[(t_split*j)//50 for j in range(1,50)]
  if t_split>0:pts.append(t_split)
  pts=sorted(set(pts+[t_split+((B_int-t_split)*j)//350 for j in range(1,351)]))
  w=[min(Dm(1),(Dm(B_int-t-1)*ln1mt).exp())for t in pts]
  p_coll_and_dp=sum((Dm(1)-U(Dm(256*pts[k])))*(w[k+1]-w[k])for k in range(1,len(pts)-1))
  ubar=Dm(1);P_KF=p_coll_and_dp
  if G:
   ck=(Tp,G)
   if ck not in _pool_cache:
    rr=theta/(Dm(1)-theta);ub=sum(_bcdf(G-1,theta,255,ln1mt,rr))/256;vm=Dm(1)-ub;fs=[];ss=[]
    for i in range(1,NFS+1):
     s=(G*i)//NFS;ss.append(s)
     fs.append(min(vm,_bcdf(max(s-1,0),theta,255,ln1mt,rr)[255]*(Dm(1)-((Dm(G-s-1)*ln1mt).exp()if G-s-1>0 else Dm(1)))))
    _pool_cache[ck]=(ub,vm,fs,ss)
   ubar,vm,fs,ss=_pool_cache[ck]
   P_KF=ubar*p_coll_and_dp+(Dm(1)-P_no_coll)*(vm-fs[0])+sum((Dm(1)-U(E+ss[i]))*(fs[i]-fs[i+1])for i in range(NFS-1))+(Dm(1)-U(E+ss[-1]))*fs[-1]
  P_same=Dm(n_slots)*L*L/TWO256;P_2nd_cycle=((E+Gd)*L+L*L)/TWO256;P_active_delay=Dm(4*256*255)*L*L/TWO256
  cr=_cl(KR*L);P_rec=Dm(2)*(Dm(cr-1)*ln1mt).exp()*(Dm(1)+Dm(cr-1)*theta/(Dm(1)-theta))
  c_age=_cl(Dm(KAPPA)*L);P_any_cut=Dm(n_slots)*(Dm(c_age)*ln1mt).exp()
  tk=tmax+256*(G>0);P_key=Dm(tk*(tk-1))/Dm(1<<49)*(Dm(1)+Dm(2)**-47)
  mu=E*theta
  if mu>=tmax-60:return Dm(-1),{}
  mu_c=E*E/TWO256;assert Dm(60)*(Dm(60)/mu_c).ln()-(Dm(60)-mu_c)>Dm(150)
  t_eff=Dm(tmax-60);r_t=t_eff/mu;P_table=(-(t_eff*r_t.ln()-(t_eff-mu))).exp()+Dm("1e-60")
  P_seed=Dm(n_slots)*(E+Gd+Dm(n_slots))/TWO256;P_edge=Dm(Tp)/Dm(1<<110)
  P_fin1=(Gd*Dm(256)*L1+Gd*(Gd-1)/2)/TWO256
  P_fin2=(E+Gd)/TWO256*(Dm(256)*E/TWO256)*(Dm(256)*L*L+(Gd+Dm(n_slots))*L1)
  bc=_bcdf(cr-1,theta,2);P_fin3=Gd*(E+Gd)/TWO256*(bc[2]+bc[1])
  m1_tr=_cl(Dm("1.5")*Dm(c_age)/Dm(1<<s1));m2_tr=_cl(Dm("2")*Dm(c_age)/Dm(1<<(s1+s2)));m3_tr=256
  mu3_tr=Dm(c_age)/Dm(1<<110);assert Dm(m3_tr)*(Dm(m3_tr)/mu3_tr).ln()-(Dm(m3_tr)-mu3_tr)>Dm(200)
  p1=Dm(1)-(Dm(1)-Dm(1)/Dm(1<<s1))**256;H1_CAP=_cl(Dm(B_int)*Dm("0.06300"));h1_eff=Dm(H1_CAP-60*m1_tr)
  assert h1_eff>Dm(B_int)*p1 and h1_eff*(h1_eff/(Dm(B_int)*p1)).ln()-(h1_eff-Dm(B_int)*p1)>Dm(1000)
  p2=Dm(1)-(Dm(1)-Dm(1)/Dm(1<<(s1+s2)))**256;H2_CAP=_cl(Dm(B_int)/Dm(1<<(s1+s2-9)));h2_eff=Dm(H2_CAP-60*m2_tr)
  assert h2_eff>Dm(B_int)*p2 and h2_eff*(h2_eff/(Dm(B_int)*p2)).ln()-(h2_eff-Dm(B_int)*p2)>Dm(1000)
  p3=Dm(1)-(Dm(1)-Dm(1)/Dm(1<<110))**256;H3_CAP=_cl(Dm(B_int)*p3*Dm("1.25"));h3_eff=Dm(H3_CAP-60*m3_tr)
  assert h3_eff>Dm(B_int)*p3 and h3_eff*(h3_eff/(Dm(B_int)*p3)).ln()-(h3_eff-Dm(B_int)*p3)>Dm(1000)
  P_F=P_KF-P_same-P_2nd_cycle-P_active_delay-P_rec-P_any_cut-P_key-P_table-P_seed-P_edge-P_fin1-P_fin2-P_fin3-Dm("4e-60")
  return P_F,{"ubar":ubar,"P_KF":P_KF,"cr":cr,"H1_CAP":H1_CAP,"H2_CAP":H2_CAP,"H3_CAP":H3_CAP}
 def score_pair(Tp,B_int,Gb):
  G=Gb<<32
  PF,info=eval_lemma2(Tp,B_int,Dm(0),G)
  cr=info["cr"];D_chk=(cr+kchk-1)//kchk
  rec_calls=2*cr+(int(math.ceil(math.log2(kchk)))+3)*D_chk
  B_mid=B_int//(1<<32)+1
  G_tot=B_int*(PH*256+1010)+B_mid*(1423+256*817)+info["H1_CAP"]*(s2*256+2396)+info["H2_CAP"]*(91*256+1896)+info["H3_CAP"]*5500000+((tmax+256)*n_slots)*1377+n_slots*(rec_1lane_gates+500000)+rec_calls*rec_1lane_gates+(2*cr+kchk)*1127+B0_PREPROC_COMPRESSIONS*(N_COMP40+384*6000)+250000000+G*(rec_1lane_gates+943)+Gb*2073+256*212867
  sc=(Dm(G_tot)/Dm(D_REF)).ln()/Dm(2).ln()
  return(sc,Tp,B_int,PF,info)
 sc,Tp,B_int,PF,info=score_pair(*fast_pair)
 sens={eps:eval_lemma2(Tp,B_int,Dm(eps),fast_pair[2]<<32)[0]for eps in("0.00002","0.00003","0.05","0.10","0.25")}
 return{"total_mem":total_mem,"tmax":tmax,"P_F":PF,"info":info,"sens":sens,"time_log2_exact":sc}
def _s2y(seed_hex,tid):
 return struct.unpack(">8I",hashlib.sha256(bytes.fromhex(seed_hex)+struct.pack(">I",tid)).digest())
def _y2b(y8_list,n_regs):
 regs=[0]*n_regs
 for j in range(8):
  for i in range(32):
   v=0
   for k,y8 in enumerate(y8_list):
    if(y8[j]>>i)&1:v|=(1<<k)
   regs[j*32+i]=v
 for k,y8 in enumerate(y8_list):
  s0a,s1e,d9,d12,d14=_ret_words(y8)
  for i in range(NR0+NR4):
   if(s0a>>((5*i+13)&31))&1:regs[(P0_SLOT+i)if i<NR0 else(P4_SLOT+i-NR0)]|=(1<<k)
  for i in range(NR1):
   if(s1e>>i)&1:regs[P1_SLOT+i]|=(1<<k)
  for i in range(NR2):
   if((d9,d12,d14)[i//30]>>(i%30+1))&1:regs[P2_SLOT+i]|=(1<<k)
 return regs
def _ret_ok(regs,k,kernel):
 y=_b2y(regs,k);s0a,s1e,d9,d12,d14=_ret_words(y);dd=(d9,d12,d14)
 return(all(((regs[P0_SLOT+i if i<NR0 else P4_SLOT+i-NR0]>>k)&1)==((s0a>>((5*i+13)&31))&1)for i in range(NR0+NR4))
  and all(((regs[P1_SLOT+i]>>k)&1)==((s1e>>i)&1)for i in range(NR1))
  and all(((regs[P2_SLOT+i]>>k)&1)==((dd[i//30]>>(i%30+1))&1)for i in range(NR2)))
def _b2y(regs,k):
 return tuple(sum((((regs[j*32+i]>>k)&1)<<i)for i in range(32))for j in range(8))
_SWC={}
def _sw_consts(K):
 if K in _SWC:return _SWC[K]
 u=sum(1<<(35*i)for i in range(K))
 mm=lambda r:(u*((M32<<r)&M32),u*((1<<r)-1))
 v=(u*M32,u,mm(2),mm(13),mm(22),mm(6),mm(11),mm(25),mm(7),mm(18),mm(17),mm(19),u*((M32<<3)&M32),u*((M32<<10)&M32))
 _SWC[K]=v;return v
def _digest_low_batch(plan,ys,mask):
 K=len(ys);lm,u,(r2h,r2l),(r13h,r13l),(r22h,r22l),(r6h,r6l),(r11h,r11l),(r25h,r25l),(r7h,r7l),(r18h,r18l),(r17h,r17l),(r19h,r19l),sh3,sh10=_sw_consts(K)
 w=[u*x for x in plan["w_pre"]]+[0]*32
 for j in range(8):
  v=0
  for i,y in enumerate(ys):v|=y[j]<<(35*i)
  w[8+j]=v
 for t in range(16,40):
  x=w[t-2];y=w[t-15]
  s1=((x&r17h)>>17|(x&r17l)<<15)^((x&r19h)>>19|(x&r19l)<<13)^((x&sh10)>>10)
  s0=((y&r7h)>>7|(y&r7l)<<25)^((y&r18h)>>18|(y&r18l)<<14)^((y&sh3)>>3)
  w[t]=(s1+w[t-7]+s0+w[t-16])&lm
 def _sw_r(st,kw,r2h,r2l,r13h,r13l,r22h,r22l,r6h,r6l,r11h,r11l,r25h,r25l,lm):
  a,b,c,d,e,f,g,h=st
  for kt in kw:
   S1=((e&r6h)>>6|(e&r6l)<<26)^((e&r11h)>>11|(e&r11l)<<21)^((e&r25h)>>25|(e&r25l)<<7)
   t1=(h+S1+(g^(e&(f^g)))+kt)&lm
   S0=((a&r2h)>>2|(a&r2l)<<30)^((a&r13h)>>13|(a&r13l)<<19)^((a&r22h)>>22|(a&r22l)<<10)
   t2=(S0+((a&b)|(c&(a|b))))&lm
   h,g,f,e,d,c,b,a=g,f,e,(d+t1)&lm,c,b,a,(t1+t2)&lm
  return a,b,c,d,e,f,g,h
 st=_sw_r(tuple(u*x for x in plan["st8_a"]+plan["st8_e"]),[(u*K40[t]+w[t])&lm for t in range(8,40)],r2h,r2l,r13h,r13l,r22h,r22l,r6h,r6l,r11h,r11l,r25h,r25l,lm)
 cv=plan["cv1"];st=tuple((st[i]+u*cv[i])&lm for i in range(8));h0=st[7]
 st=_sw_r(st,[u*kt for kt in _PK40[:37]],r2h,r2l,r13h,r13l,r22h,r22l,r6h,r6l,r11h,r11l,r25h,r25l,lm)
 hf=(st[4]+h0)&lm
 return[(hf>>(35*i))&mask for i in range(K)]
def _digest_low(plan,Y8,mask):return _digest_low_batch(plan,[Y8],mask)[0]
def _digest_tail_step(plan,y8,mask_bits,salt=b""):
 low=_digest_low(plan,y8,(1<<mask_bits)-1)
 return struct.unpack(">8I",hashlib.sha256(salt+struct.pack(">H",low)).digest()),low
def find_truncated_collision_vw(plan,kernel,seed_hex,mask_bits=10,bsfirst=False):
 dp_mask=0x1 if mask_bits<=8 else 0x3
 is_dp=lambda y8:(y8[0]&dp_mask)==dp_mask
 salt=bytes.fromhex(seed_hex[:8]);msk=(1<<mask_bits)-1;memo={};hmap={}
 def _step_batch(ys):
  miss=[y for y in ys if y not in memo]
  if miss:
   for y,low in zip(miss,_digest_low_batch(plan,miss,msk)):
    r=hmap.get(low)
    if r is None:r=hmap[low]=struct.unpack(">8I",hashlib.sha256(salt+struct.pack(">H",low)).digest())
    memo[y]=r
  return[memo[y]for y in ys]
 def sfn(y8):return _step_batch([y8])[0]
 bs_checked=0
 if bsfirst:
  y_init=[_s2y(seed_hex,tid)for tid in range(256)]
  regs=_y2b(y_init,kernel["n_regs"]);rk256(kernel,regs)
  for k in range(8):
   bs_out=_b2y(regs,k)
   assert bs_out==rec_eval_1lane(plan,y_init[k])and enc_invert_digest(plan,bs_out)==sha256_r40_digest(b128(plan,y_init[k]))
  bs_checked=8
 table=[];cr=24 if mask_bits<=8 else 48;kchk=16;W=16 if mask_bits<=8 else 32
 for base in range(0,2048,W):
  xs=[_s2y(seed_hex,base+j)for j in range(W)];tags=[0]*W;act=list(range(W))
  for _ in range(cr):
   if not act:break
   nx=_step_batch([xs[j]for j in act]);nact=[]
   for j,y in zip(act,nx):
    xs[j]=y
    if is_dp(y):tags[j]=(((y[0]<<16)^y[1])&((1<<47)-1))<<1|1
    else:nact.append(j)
   act=nact
  for j in range(W):
   tid=base+j;dp_tag=tags[j]
   if dp_tag:
    for ptid,ptag in enumerate(table):
     if ptag==dp_tag:
      sa,sb=_s2y(seed_hex,ptid),_s2y(seed_hex,tid)
      pa,pb,rc=rec2p(sfn,is_dp,sa,sb,cr,kchk)
      if pa is not None and pb is not None and pa!=pb:
       ma,mb=b128(plan,pa),b128(plan,pb)
       if ma!=mb and _digest_low(plan,pa,msk)==_digest_low(plan,pb,msk):
        return ma,mb,{"trails":tid+1,"rec_calls":rc,"bs_checked":bs_checked}
   table.append(dp_tag)
 raise RuntimeError("No truncated collision found")
PINNED_TP=2060
PINNED_B=1319410838571830958234999133759181586
PINNED_GB=156244859327281005569792378
FIN_CODE=3456
TABLE_BYTES=800832
NFS=240
def _k_audit(plan,kernel):
 y_t=[_s2y("00"*32,i)for i in range(256)];rg=_y2b(y_t,kernel["n_regs"]);m256=Mach(check=True);rk256(kernel,rg,m=m256)
 assert m256.c[0]==kernel["n_xor"]and m256.c[1]==kernel["n_and"]+kernel["n_andn"]and m256.c[2]==kernel["n_or"]and m256.c[3]==kernel["n_andn"]+kernel["n_out_not"]and m256.total_gates()==kernel["ph"]*256
 for k in range(256):assert enc_invert_digest(plan,_b2y(rg,k))==sha256_r40_digest(b128(plan,y_t[k]))and _ret_ok(rg,k,kernel)
 m32=Mach(check=True)
 for k in range(4):m32.reset();assert rec_eval_1lane(plan,y_t[k],m=m32)==_b2y(rg,k)
 rec_g=m32.total_gates();rcn=tuple(m32.c)
 assert kernel["n_regs"]==kernel["peak_live"]==1384 and rec_g==52380 and sum(rcn)==639 and kernel["bc_bytes"]==183808 and kernel["bc_sha256"]=="985ac1b9e5ff39aebfca668cf2e6fc36ba8ab2e5f3a11acf4b47c4835a5b67b1"
 assert rcn[19]==298 and rcn[20]==71 and rcn[21]==7 and rcn[22]==1 and rcn[23]==262 and rcn[24]==0 and rcn[18]==0 and rcn[27]==0 and rcn[28]==0
 return y_t,rg,rec_g,rcn
def run_selftest(verbose=True,fast_cert=False,plan=None,kernel=None):
 if plan is None:plan=cpplan()
 mo1=Mach(check=True)
 assert mine_b0_prefix(B0_IDX,1,mo1)==(plan["coupled_cost"],B0_IDX,VAR384)and sum(mo1.c)<=384*4096
 if kernel is None:kernel=build_kernel(plan)
 y_tests,regs,rec_g,rcn=_k_audit(plan,kernel)
 pr=1
 for(_,j,iv),(_,_,rm)in zip(TAPS,plan["tp"]):q=(rm&((1<<j)-1))/(1<<j);pr*=(1-q)if iv else q
 assert pr==1/4096
 th=[_s2y("aa"*32,i)for i in(843,3313)];tb=th+y_tests[:254];rt=_y2b(tb,kernel["n_regs"]);rk256(kernel,rt)
 assert all(((rt[ACC_SLOT]>>k)&1)==rec1ret(plan,tb[k])[3]for k in range(256))and rt[ACC_SLOT]&3==3
 mt=Mach(check=True)
 assert all(rec1ret(plan,tb[k],m=mt)[3]==(rt[ACC_SLOT]>>k)&1 for k in range(8))
 rj=[0]*kernel["n_regs"];_set_lane_256(rj,1<<7,(th[0],)+_ret_words(th[0])[:2],Mach(check=True));rk256(kernel,rj)
 assert _b2y(rj,7)==rec_eval_1lane(plan,th[0])and(rj[ACC_SLOT]>>7)&1 and _ret_ok(rj,7,kernel)
 stub={"stream":[],"out_pols":[0]*NIN}
 def plant(rg,ln,tag,tap):
  for p in list(range(12,19))+[ACC_SLOT]*tap:rg[p]|=1<<ln
  for i,p in enumerate(_WIN12_PLANES):rg[p]|=((0x123>>i)&1)<<ln
  for i,p in enumerate(_TAG48_PLANES):rg[p]|=((tag>>i)&1)<<ln
 for la,lb,tg in((5,6,0xABCDEF012345),(10,11,0xABCDEF012345),(15,16,0xABCDEF012345),(21,22,0xABCDEF012345),(3,4,0)):
  rg=[0]*kernel["n_regs"];plant(rg,la-1,tg,0);plant(rg,la,tg,1);plant(rg,lb,tg,1)
  assert run_attack_loop_counted(plan,stub,rg,y_tests[0],1,9,9,9,32,7,PINNED_TP,10**9,12,7,Mach(check=True))==("COLL_CAND",(la,lb))
 for _ in range(2):rk256(kernel,regs)
 for k in range(8):
  x=y_tests[k]
  for _ in range(3):x=rec_eval_1lane(plan,x)
  assert _b2y(regs,k)==x and _ret_ok(regs,k,kernel)
 regs_demo=[0]*kernel["n_regs"]
 md=Mach(check=True)
 st_demo,_=run_attack_loop_counted(plan,kernel,regs_demo,y_tests[0],1,10,10,10,100,7,PINNED_TP,10**9,12,7,md,init_lanes=True)
 assert st_demo=="DONE"and md.c[0]==kernel["n_xor"]
 ml=Mach(check=True);l5=ml.shl256(1,5);y_chk=(0x3FFFFFFF,0,0,0x00000123,0x1234ABCD,0x55AA55AA,7,9)
 _set_lane_256(regs_demo,l5,(y_chk,)+_ret_words(y_chk)[:2],ml);assert _ret_ok(regs_demo,5,kernel)
 assert _get_bits_256(regs_demo,l5,_WIN12_PLANES,ml,False)==0x123
 assert _get_bits_256(regs_demo,l5,_TAG48_PLANES,ml,True)==(0x55AA55AA<<16)|0xABCD
 is_dp=lambda y8:(y8[0]&0x1)==0x1
 _m20={};sfn=lambda y8:_m20.get(y8)or _m20.setdefault(y8,_digest_tail_step(plan,y8,8)[0])
 ok20=0
 for s_idx in range(20):
  sh=hashlib.sha256(b"chk-parity-"+struct.pack(">I",s_idx)).hexdigest()
  tbl=[];found=False
  for tid in range(512):
   x=_s2y(sh,tid);tag=0
   for _ in range(48):
    x=sfn(x)
    if is_dp(x):tag=(((x[0]<<16)^x[1])&((1<<47)-1))<<1|1;break
   if tag:
    for ptid,ptag in enumerate(tbl):
     if ptag==tag:
      sa,sb=_s2y(sh,ptid),_s2y(sh,tid)
      pa1,pb1,_=rec2p(sfn,is_dp,sa,sb,48,16)
      pa2,pb2,_=rec2p(sfn,is_dp,sa,sb,48,3)
      if pa1 is not None:
       assert(pa1,pb1)in((pa2,pb2),(pb2,pa2))
       assert sfn(pa1)==sfn(pb1)and pa1!=pb1
       ok20+=1;found=True;break
   if found:break
   tbl.append(tag)
  assert found
 assert ok20==20
 yF=[_s2y("aa"*32,i)for i in range(256)];rF=_y2b(yF,kernel["n_regs"])
 def runf(fp,rg):
  mm=Mach(check=True);return run_attack_loop_counted(plan,None,rg,y_tests[0],0,1,1,1,32,7,PINNED_TP,10**9,12,7,mm,fp=fp),mm
 base=runf(None,list(rF))[1].total_gates()
 (st,x3),mf=runf((1,5,(1<<32)-3),list(rF));x=yF[5]
 for _ in range(3):x=rec_eval_1lane(plan,x)
 assert st=="POOL"and x3==x and mf.total_gates()-base==211713+3*(rec_g+943)+1823
 yT=[((8*i+100,0,0,0,7*i+1,3*i+5,0,0))for i in range(256)];yT[10]=(0,0,0,0)+yT[10][4:];yT[20]=(1,0,0,0)+yT[10][4:];yT[33]=(2,0,0,0,999,999,0,0);yT[253]=(2,0,0,0,555,555,0,0)
 rT=_y2b(yT,kernel["n_regs"]);cnt=[0]
 def sfT(x):cnt[0]+=1;return((x[0]+1)&M32,)+x[1:],1
 dfT=lambda tf,x:1 if x[0]&3==3 else 0
 assert runf((10**6,10,0,sfT,dfT),list(rT))[0]==("COLL_CAND",(10,20))
 for pb,nst in((5,5),(3,3)):
  cnt[0]=0;assert runf((1,10,(1<<32)-pb,sfT,dfT),list(rT))[0][0]=="POOL"and cnt[0]==nst
 cnt[0]=0;assert runf((10**6,250,0,sfT,dfT),list(rT))[0]==("COLL_CAND",(10,20))and cnt[0]==78
 sh,xh=run_attack_loop_counted(plan,None,list(regs_demo),y_tests[0],0,10,10,10,32,7,PINNED_TP,10**9,12,7,Mach(check=True),fp=(1,7,(1<<32)-1))
 assert sh=="POOL"and xh==rec_eval_1lane(plan,rec_eval_1lane(plan,_trail_seed_y8(plan,y_tests[0],7)[0]))
 tgT=(yT[10][5]<<16)|(yT[10][4]&0xFFFF)
 cnt[0]=0;assert runf((1,20,(1<<32)-2,sfT,dfT,[(10,tgT)]),list(rT))[0]==("COLL_CAND",(10,20))and cnt[0]==2
 cnt[0]=0;(sp,_),_=runf((1<<64,10,(1<<32)-1,sfT,dfT,[],((1<<64)-1,0)),list(rT));assert sp=="POOL"and cnt[0]==1
 assert _tag48(ml,y_chk)==_get_bits_256(regs_demo,l5,_TAG48_PLANES,ml,True)
 rg0=[0]*kernel["n_regs"];plant(rg0,7,0xABCDEF012345,1);yd=list(_b2y(rg0,7));md2=Mach(check=True)
 assert _isdp(md2,1,tuple(yd),PINNED_TP)==1 and _isdp(md2,0,tuple(yd),PINNED_TP)==0
 for wd,bt in((0,19),(1,0),(2,31),(3,12),(3,25)):
  yb=list(yd);yb[wd]^=1<<bt;assert _isdp(md2,1,tuple(yb),PINNED_TP)==0
 yb=list(yd);yb[3]=(yb[3]&~0xFFF)|PINNED_TP;assert _isdp(md2,1,tuple(yb),PINNED_TP)==0
 cert=certify_plan(kernel,rec_g,rcn,fast_pair=(PINNED_TP,PINNED_B,PINNED_GB))
 cert["rec_counts"]=rcn
 assert cert["P_F"]>=Dm("0.390006")and cert["sens"]["0.00002"]>=Dm("0.390000001")and cert["total_mem"]<=(1<<20)
 i=cert["info"];assert str(cert["P_F"])[:19]=="0.39000603247444142"and str(i["ubar"])[:17]=="0.018014079363223"and str(i["P_KF"])[:19]=="0.39010200701911123"
 if verbose:
  print("SELFTEST OK",kernel["ph"],cert["total_mem"],cert["P_F"],cert["time_log2_exact"])
 return plan,kernel,rec_g,rcn,cert
def audit_fullwidth_walkb(kernel,n_batches=128):
 r=[0]*kernel["n_regs"]
 for p in range(256):r[p]=int.from_bytes(hashlib.sha256(b"fw:"+p.to_bytes(2,"big")).digest(),"big")
 r=_y2b([_b2y(r,k)for k in range(256)],kernel["n_regs"])
 ones=ham=h8=h12=0
 for _ in range(n_batches):
  pr=r[:256];rk256(kernel,r);cu=r[:256]
  for p in range(256):ones+=cu[p].bit_count();ham+=(cu[p]^pr[p]).bit_count()
  m=cu[0]
  for p in range(1,8):m&=cu[p]
  h8+=m.bit_count()
  h12+=r[ACC_SLOT].bit_count()
 n=n_batches*256
 assert abs(ones/(n*256)-0.5)<0.005 and abs(ham/n-128.0)<2.0 and 80<=h8<=180 and 0<h12<=30
 return{"fw_evals":n,"fw_bit1_ppm":round(ones*10**6/(n*256)),"fw_aval_milli":round(ham*1000/n),"fw_h8":h8,"fw_tap":h12}
def run_organizer_mode():
 req=json.loads(sys.stdin.read())
 exp_id=req["experiment_id"];trials_req=req["trials"]
 plan=cpplan();kernel=build_kernel(plan)
 out_trials=[]
 if exp_id=="r40-walkb-n10":
  for row in trials_req:
   idx,seed=row["trial"],row["seed"];obs={}
   if idx==0:
    _,_,rec_g,_,cert=run_selftest(verbose=False,fast_cert=True,plan=plan,kernel=kernel)
    obs={"ph_gates":kernel["ph"],"n_regs":kernel["n_regs"],"rec_1lane_gates":rec_g,"time_log2_est":float(cert["time_log2_exact"]),"selftest_ok":1,"code_bytes":kernel["bc_bytes"],"total_mem_bytes":cert["total_mem"],"tmax":cert["tmax"],"p_f_cert":float(cert["P_F"])}
    _h=bytes.fromhex(kernel["bc_sha256"])
    obs.update({"bc_sha_%d"%j:int.from_bytes(_h[4*j:4*j+4],"big")for j in range(4)})
   ma,mb,st=find_truncated_collision_vw(plan,kernel,seed,mask_bits=10,bsfirst=(idx==0))
   obs.update({"trails":st["trails"],"rec_calls":st["rec_calls"],"bs_checked":st["bs_checked"]})
   out_trials.append({"trial":idx,"message_a_hex":ma.hex(),"message_b_hex":mb.hex(),"observations":obs})
 elif exp_id=="r40-walkb-kernel-audit":
  for row in trials_req:
   idx,seed=row["trial"],row["seed"];obs={}
   if idx==0:
    _,_,rec_g,_=_k_audit(plan,kernel)
    obs={"ph_gates":kernel["ph"],"n_regs":kernel["n_regs"],"rec_1lane_gates":rec_g,"selftest_ok":1}
    obs.update({k:kernel[k]for k in("n_xor","n_or","n_and","n_andn","n_out_not")})
    obs.update(audit_fullwidth_walkb(kernel,128))
   else:
    y=_s2y(seed,idx)
    assert enc_invert_digest(plan,rec_eval_1lane(plan,y))==sha256_r40_digest(b128(plan,y))
    obs={"rec_ref_ok":1}
   ma,mb,st=find_truncated_collision_vw(plan,kernel,seed,mask_bits=8,bsfirst=(idx==0))
   obs["rec_calls"]=st["rec_calls"]
   out_trials.append({"trial":idx,"message_a_hex":ma.hex(),"message_b_hex":mb.hex(),"observations":obs})
 else:
  raise ValueError(f"Unknown experiment_id: {exp_id}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out_trials},sort_keys=True,separators=(",",":")))
if __name__=="__main__":
 if len(sys.argv)>1:
  if sys.argv[1]=="--selftest":run_selftest(verbose=True)
  else:raise SystemExit(f"Unknown arg: {sys.argv[1]}")
 else:
  run_organizer_mode()
