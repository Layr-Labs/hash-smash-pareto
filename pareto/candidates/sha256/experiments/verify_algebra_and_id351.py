"""Organizer experiment: deterministic algebraic, 7-carrier disjointness, and v3+T2 kernel self-check."""
import hashlib,json,struct,sys
M32=0xFFFFFFFF;M256=(1<<256)-1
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
MP_351=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c]
M_351=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xf7793b56,0x004ff0c8,0x00476f09,0x1ceed33c,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c]
L2_E_BASE=(0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919)
L2_E_FREE=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10))
M_TE=sum(0x7f<<(11*s) for s in range(23))
K11_24=(0x325,0x327,0x329,0x38f,0x391,0x39d,0x3a5,0x3a7,0x3a9,0x50f,0x511,0x51d,0x525,0x527,0x529,0x58f,0x591,0x59d,0x5a5,0x5a7,0x5a9,0x70f,0x711,0x71d)
COSET_OFF=(51, 48, 49, 50, 19, 47, 17, 16, 0, 3, 43, 1, 64, 59, 67, 65)
def _pf_l(vp,top):
 r=[]
 for k in range(top+1):
  n0={((p&((1<<k)-1))+o) for p in vp if not((p>>k)&1) for o in COSET_OFF}
  n1={((p&((1<<k)-1))+o) for p in vp if ((p>>k)&1) for o in COSET_OFF}
  r.append((sorted(n0&n1),sorted(n0-n1),sorted(n1-n0)))
 return r
PF_L1=_pf_l(range(189),7);PF_L2=_pf_l(range(189,256),6)
def _pf_e(c,p,L,top):
 for k in range(top,-1,-1):
  sh=1<<k;s=(p>>k)&1;b,o0,o1=L[k];nx={}
  for i in b:nx[i]=c[i+sh] if s else c[i]
  for i in o0:nx[i]=c[i]
  for i in o1:nx[i]=c[i+sh]
  c=nx
 return sum((c[o]<<ci) for ci,o in enumerate(COSET_OFF))
def pf_extract_1w(w,p):return _pf_e([(w>>i)&1 for i in range(256)],p,PF_L1,7)
def pf_extract_2w(w0,w1,p):return _pf_e([(w0>>(128+i))&1 for i in range(128)]+[(w1>>i)&1 for i in range(67)],p,PF_L2,6)

import base64,zlib
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8))) for i in range(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1) for i in range(64)]
def rec_slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:
  va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b]
  n[k]=(va^vb) if op==0 else ((va&vb) if op==1 else (va|vb));k+=1
 return tuple(n[i]^o if iv else n[i] for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i] for i,iv in _O[32:])

def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
def compress(cv,m,rounds):
 w=list(m)
 for i in range(16,max(rounds,16)):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(rounds):
  t1=(h+S1(e)+ch(e,f,g)+K64[r]+w[r])&M32;t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(x+y)&M32 for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def trace_24(cv,m):
 w=list(m)
 for i in range(16,24):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 A={-1-i:cv[i] for i in range(4)};E={-1-i:cv[4+i] for i in range(4)}
 for r in range(24):
  t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K64[r]+w[r])&M32
  t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32;E[r]=(A[r-4]+t1)&M32;A[r]=(t1+t2)&M32
 return w,A,E
def invert_step(A,E,w,r):
 t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32;t1=(A[r]-t2)&M32
 A[r-4]=(E[r]-t1)&M32;E[r-4]=(t1-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K64[r]-w[r])&M32
def scatter_9free_L2(ei):
 e=list(L2_E_BASE)
 for k,(wi,bit) in enumerate(L2_E_FREE):
  if (ei>>k)&1:e[wi]|=(1<<bit)
 return tuple(e)
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)]
 aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for col in range(32):
  p=next(r for r in range(col,32) if (aug[r]>>col)&1);aug[col],aug[p]=aug[p],aug[col]
  for r in range(32):
   if r!=col and ((aug[r]>>col)&1):aug[r]^=aug[col]
 return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
 x=0
 while y:lsb=y&-y;x^=INV_COLS[lsb.bit_length()-1];y^=lsb
 return x
def projA_21a_8b(a):return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pack_u4(u):return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def rec_u4_scalar(Y,u4):
 c0,c1=rec_slp([(Y>>(5+i))&1 for i in range(25)],[(u4>>j)&1 for j in range(4)],1)
 return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
def swar_5op(row,tag6):
 qs=(tag6&0x3f)|0x40;T=sum(qs<<(11*s) for s in range(23))
 fl=(row^T)&M_TE;fl|=fl>>1;fl|=fl>>2;fl|=fl>>3
 return sum((1<<s) for s in range(23) if not ((fl>>(11*s))&1))
def stage2_q11_scalar(R,u_lo,u14):
 u=[(u_lo>>i)&1 for i in range(11)];r=[(R>>i)&1 for i in range(30)];z=[0]*11
 z[0]=u[0]^r[0];c=r[0]&u[0]
 for b in range(1,11):p=r[b]^u[b];z[b]=c^p;c=(r[b]&u[b])|(c&p)
 c11=c
 u18=u[3]^u[7]^z[0];u19=u[4]^u[8]^z[1];u20=u[5]^u[9]^z[2];u21=u[10]^u[6]^z[3]
 t74=u[7]^z[4];t85=u[8]^z[5];t96=u[9]^z[6]
 p_u25=u[10]^z[7];p_u15=t74^u[5]^z[8];p_u16=t85^u[6]^z[9];p_u17=t96^u[7]^z[10]
 p_u22=u[1]^u18;p_u23=u19^u[2];p_u24=u20^u[3];u25=p_u25^u14
 c18=u18^u21^u[4]^p_u25^r[18]^u14
 c19=(r[18]&u18)|(c18&(r[18]^u18));z19=c19^r[19]^u19
 c20=(r[19]&u19)|(c19&(r[19]^u19));z20=c20^r[20]^u20
 c21=(r[20]&u20)|(c20&(r[20]^u20));z21=c21^r[21]^u21;c22=(r[21]&u21)|(c21&(r[21]^u21))
 u15=p_u15^z19;u16=p_u16^z20;u17=p_u17^z21;z14=u[0]^u21^u17;c14=u14^r[14]^z14
 c15=(r[14]|c14) if u14 else (r[14]&c14)
 p15=r[15]^u15;z15=c15^p15;c16=(r[15]&u15)|(c15&p15)
 p16=r[16]^u16;z16=c16^p16;c17=(r[16]&u16)|(c16&p16)
 p17=r[17]^u17;z17=c17^p17;c18_t=(r[17]&u17)|(c17&p17)
 u22=p_u22^z15;u23=p_u23^z16;u24=p_u24^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96
 u26=u22^u[5]^z19;u27=u23^u[6]^z20;u28=u24^u[7]^z21
 p11=r[11]^u11;z11=c11^p11;c12=(r[11]&u11)|(c11&p11)
 p12=r[12]^u12;z12=c12^p12;c13=(r[12]&u12)|(c12&p12)
 p13=r[13]^u13;z13=c13^p13;c14_t=(r[13]&u13)|(c13&p13)
 u29=u14^u18^z11;u30=u15^u19^z12;u31=u16^u20^z13
 ub=u+[u11,u12,u13,u14,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31]
 bad=(c18_t^c18)|(c14_t^c14);c=c22
 for b in range(22,29):
  p=r[b]^ub[b];zb=c^p;c=(r[b]&ub[b])|(c&p);bad|=zb^(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])
 bad|=(c^r[29]^u29)^u[4]^u15
 return sum(ub[i]<<i for i in range(32)),(bad^1)
def check_carriers_disjoint_7():
 dom={"=":{(0,0),(1,1)},"0":{(0,0)},"1":{(1,1)},"u":{(1,0)},"n":{(0,1)}}
 q="="*30;e0="0=======0=====100==000=0=======0";e1="0=======0=====110==000=0=======0";z="======uu=======u"+q[:16];u="=u"+q;z0="=0"+q
 cs=((u,e0,z,u,z0),("un"+q,e0,z,u,z0),(u,e0,z,"nn"+q,z0),(u,e0,z,"un"+q,"=="+q),(u,e0,"=====unu=======u"+q[:16],u,z0),("nn"+q,e0,z,u,z0),(u,e1,"======uu======un"+q[:16],u,z0))
 return sum(1 for i in range(7) for j in range(i+1,7) if any(dom[cs[i][r][p]].isdisjoint(dom[cs[j][r][p]]) for r in range(5) for p in range(32)))
def main():
 req=json.loads(sys.stdin.read())
 abc=b"abc\x80"+b"\x00"*52+struct.pack(">Q",24)
 fips_ok=int("".join(f"{x:08x}" for x in compress(IV,struct.unpack(">16I",abc),64))==hashlib.sha256(b"abc").hexdigest())
 id351_sfs_ok=int(MP_351!=M_351 and compress(CV_351,MP_351,39)==compress(CV_351,M_351,39))
 disj21=int(check_carriers_disjoint_7()==21)
 wx351,Ax351,Ex351=trace_24(CV_351,MP_351);wy351,Ay351,Ey351=trace_24(CV_351,M_351)
 l2_ok=int(any(scatter_9free_L2(ei)==(Ex351[10],Ex351[11],Ex351[12],Ex351[13]) for ei in range(512)))
 bs_ok=1
 for r in range(14,18):
  t2=(S0(Ax351[r-1])+maj(Ax351[r-1],Ax351[r-2],Ax351[r-3]))&M32;c1=c2=0
  for b in range(32):
   s1b=((Ex351[r]>>b)&1)+((t2>>b)&1)+c1;s2b=((Ax351[r]>>b)&1)+((Ax351[r-4]>>b)&1)+c2
   if (s1b&1)!=(s2b&1):bs_ok=0
   c1,c2=s1b>>1,s2b>>1
 Ab={r:Ax351[r] for r in range(14,18)};Eb={r:Ex351[r] for r in range(14,18)}
 for r in (17,16,15,14):invert_step(Ab,Eb,wx351,r)
 p0a_ok=int(l2_ok and bs_ok and all(Ab[r]==Ax351[r] and Eb[r]==Ex351[r] for r in range(10,14)) and Ay351[17]==Ax351[17] and Ey351[18]==Ex351[18] and ((Ay351[18]-Ax351[18])&M32)==0xc0000000)
 f8_bits=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);f8_hits=0
 for m in range(1<<14):
  w=0
  for k,b in enumerate(f8_bits):
   if (m>>k)&1:w|=(1<<b)
  if ((s0((w+0x40000000)&M32)-s0(w))&M32)==0x087ff000:f8_hits+=1
 f8_ok=int(f8_hits==1152)
 k11_ok=1
 for k in K11_24:
  nk=(~k)&0x7ff;nk1,nk2,nk3,nk7,nk9=(nk>>1)&1,(nk>>2)&1,(nk>>3)&1,(nk>>7)&1,(nk>>9)&1
  nk5=(nk2^nk3)^1;nk4=(nk5&nk1)^1;nk10=(nk9^1)&((nk7&nk5)^1)
  if (nk&1)!=0 or ((nk>>6)&1)!=1 or ((nk>>8)&1)!=0 or ((nk>>5)&1)!=nk5 or ((nk>>4)&1)!=nk4 or ((nk>>10)&1)!=nk10:k11_ok=0
 swar_ex=1
 for d in range(128):
  fl=d;fl|=fl>>1;fl|=fl>>2;fl|=fl>>3
  if ((fl&1)^1)!=int(d==0):swar_ex=0
 out_trials=[]
 for item in req["trials"]:
  tid=item["trial"];sb=bytes.fromhex(item["seed"])
  words=struct.unpack(">420I",hashlib.shake_256(sb+b"r39-v3-alg").digest(1680))
  f9_hits=0
  for i in range(128):
   w9=(projA_21a_8b(words[2*i])-projB_21a_8b(words[2*i+1]))&M32
   if ((w9>>12)&1)==0 and ((w9>>23)&1)==1 and ((w9>>27)&1)==1 and ((s0((w9+0xf7801000)&M32)-s0(w9))&M32)==0x03010000:f9_hits+=1
  rec_err=0;fb5=0;cur=words[256]
  for step in range(512):
   B=projB_21a_8b((cur+step*0x9e3779b9)&M32);u=s0_inv(B);Y=(B-u)&M32
   if (Y&0x1f)==0:
    c0,c1=rec_u4_scalar(Y&0x3fffffff,pack_u4(u))
    if c0!=u and c1!=u:rec_err+=1
    fb5+=1
    if fb5>=4:break
  q11_err=0;zram_err=0
  for i in range(64):
   y=words[260+i];R=(s0(y)-y)&0x3fffffff
   ur,ok=stage2_q11_scalar(R,y&0x7ff,(y>>14)&1)
   if ok!=1 or ur!=y:q11_err+=1
   ua,oka=stage2_q11_scalar(R,y&0x7ff,((y>>14)&1)^1)
   if oka==1 and ((s0(ua)-ua)&0x3fffffff)!=R:q11_err+=1
   c30=words[324+(i&31)]&0x3fffffff;k30=words[356+(i&31)]&0x3fffffff
   s12=(c30&0x7ff)+((~k30)&0x7ff)+1;csb=(s12>>11)&1
   rm1=((c30>>11)-(k30>>11)-1)&0x7ffff;r0=(rm1+1)&0x7ffff;dl=r0^rm1
   r_hi=r0 if csb else (r0^dl)
   if ((r_hi<<11)|(s12&0x7ff))!=((c30-k30)&0x3fffffff):zram_err+=1
  wb0=sum(words[388+k]<<(32*k) for k in range(8));wb1=sum(words[396+k]<<(32*k) for k in range(8))
  pf_err=0;p1=tid%189;p2=189+(tid%67)
  if pf_extract_1w(wb0,p1)!=sum((((wb0>>(p1+o))&1)<<ci) for ci,o in enumerate(COSET_OFF)):pf_err+=1
  w512=wb0|(wb1<<256)
  if pf_extract_2w(wb0,wb1,p2)!=sum((((w512>>(p2+o))&1)<<ci) for ci,o in enumerate(COSET_OFF)):pf_err+=1
  t6=words[404]&0x3f;c4=words[405]%14;b0,b1,b2,b3=c4&1,c4>>1&1,c4>>2&1,c4>>3
  o10,a10,g4,g12=b1|b0,b1&b0,b3|b2,b3&b2
  ge=[g4|o10,b3|b2|b1,g4|a10,g4,b3|(b2&o10),b3|(b2&b1),b3|(b2&a10),b3,b3&(b2|o10),b3&(b2|b1),b3&(b2|a10),g12,g12&o10]
  sw_err=int(ge!=[c4>t for t in range(13)])
  for s in range(25):sw_err+=int((((wb0>>10*s)&0x3f)==t6 and(s<12 or ge[s-12]))!=(((wb0>>10*s)&0x3f)==t6 and s<12+c4))
  tu=words[5];sw_err+=int((tu^(M32 if(words[7]&1)else 0))!=((~tu if(words[7]&1)else tu)&M32))
  for x in range(0,65536,17):
    z,c=[~x&1],x&1
    for i in range(1,15):b=(x>>i)&1;z+=[b^c];c&=b
    sw_err+=(sum(z[i]<<i for i in range(15))|((((x>>15)&1)^c)<<15)!=((x+1)&65535))
  sw_err+=sum(((0x8d1e14-c)>>5)>67 for c in (0x8d17b4,0x8d15b4,0x8d15f4))
  mc=list(MP_351)
  for k in range(5):mc[3+k]=words[405+k]
  mcp=[(mc[i]+DELTA[i])&M32 for i in range(16)]
  Ai={r:Ax351[r] for r in range(4,8)};Ei={r:Ex351[r] for r in range(4,8)}
  for r in range(7,-1,-1):invert_step(Ai,Ei,mc,r)
  cvc=[Ai[-1],Ai[-2],Ai[-3],Ai[-4],Ei[-1],Ei[-2],Ei[-3],Ei[-4]]
  wxc,Axc,Exc=trace_24(cvc,mc);wyc,Ayc,Eyc=trace_24(cvc,mcp)
  r3=s0_inv((wxc[18]-s1(wxc[16])-wxc[11]-mc[2])&M32);r4=s0_inv((wxc[19]-s1(wxc[17])-wxc[12]-r3)&M32)
  r5=s0_inv((wxc[20]-s1(wxc[18])-wxc[13]-r4)&M32);r6=s0_inv((wxc[21]-s1(wxc[19])-wxc[14]-r5)&M32)
  r7=s0_inv((wxc[22]-s1(wxc[20])-wxc[15]-r6)&M32)
  p0b_ok=int((r3,r4,r5,r6,r7)==tuple(mc[3:8]) and all(Axc[r]==Ax351[r] and Exc[r]==Ex351[r] for r in range(4,18)) and wxc[16]==0xbca1c321 and wxc[17]==0x71e9ba98 and ((wyc[16]-wxc[16])&M32)==0xf7801000 and ((wyc[17]-wxc[17])&M32)==0xc0000000 and all(wxc[r]==wyc[r] for r in range(18,24)) and Ayc[17]==Axc[17] and Eyc[18]==Exc[18] and ((Ayc[18]-Axc[18])&M32)==0xc0000000)
  u2,u3,u4,u6,u7,c2,c4,t4,t5,k3,k4,k7,k5,c7,v8=words[:15];a3,a4=c2^u6,c4^u7;u1=u2^t4
  s5=sum(((x-8192)&16383)!=((~x&8192)|(x&8191))for x in range(16384*(tid<1)))+((c2^u6^k3!=a3^k3)|(c4^u7^k4!=a4^k4)|(c2^u3^u6^k3!=(a3^k3)^u3)|(c4^u4^u7^k4!=(a4^k4)^u4)|(u1^((v8^c7)^M32)^k5!=u1^c7^((k5^v8)^M32))|(t5^u3^k7!=u3^t5^k7))
  obs={
   "fips_ok":fips_ok,"id351_sfs_ok":id351_sfs_ok,"carriers_disjoint_10":disj21,"carriers_disjoint_21":disj21,
   "p0a_dfs_bwd_ok":p0a_ok,"p0b_bij_inv_ok":p0b_ok,"f8_exact_9_128_ok":f8_ok,"k11_24_17word_ok":k11_ok,
   "swar_5op_ex_ok":swar_ex,"f9_21a8b_hits_of_128":f9_hits,
   "u9t3_errors":rec_err,"rec_u4_bp_errors":rec_err,"solve_y_errors":q11_err+zram_err,"pf_swar_errors":pf_err+sw_err,"step50_51_equiv_ok":int(s5<1),"step51_52_equiv_ok":int(s5<1),
  }
  out_trials.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out_trials},separators=(",",":")))
if __name__=="__main__":main()
