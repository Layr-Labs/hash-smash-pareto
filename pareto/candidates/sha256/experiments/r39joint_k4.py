"""Credits: Porechna et al. (arXiv:2611.38903), pr1809 (Jbenisek, mitchuski, dariolina, newjordan, sraiw, 0xplemonade)."""
import sys,random
M=0xFFFFFFFF;ONES=(1<<256)-1;M32=M;M64=(1<<64)-1
def _cr(n):
 x=1<<(n.bit_length()//3+1)
 while 1:
  y=(2*x+n//(x*x))//3
  if y>=x:return x
  x=y
K=tuple(_cr(p<<96)&M for p in(p for p in range(2,168)if all(p%q for q in range(2,p))))
_hx=lambda s,k=8:tuple(int(s[i:i+k],16)for i in range(0,len(s),k))
IV=_hx("6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19")
ror=lambda x,k:(x>>k|x<<32-k)&M
S0=lambda x:ror(x,2)^ror(x,13)^ror(x,22);S1=lambda x:ror(x,6)^ror(x,11)^ror(x,25)
s0=lambda x:ror(x,7)^ror(x,18)^x>>3;s1=lambda x:ror(x,17)^ror(x,19)^x>>10
CH=lambda e,f,g:e&f^~e&g&M;MAJ=lambda a,b,c:a&b^a&c^b&c
CV_PUB=_hx("3927003848b1db342a52ee533ccebf950c46e14c1be67ecec419180ad107377e")
M_PUB=_hx("e3da7e0200325ad5ac6246b386b50b22e958b1fe255d831fef60aa413370e523f7793b56004ff0c800476f091ceed33ce80e8582aa6e62c3437687784890b65c")
MP_PUB=M_PUB[:8]+_hx("b7793b5608cfe0c840476f0916ecf668e81e9d82")+M_PUB[13:]
def expand(w,n=39):
 w=list(w)
 for i in range(16,n):w.append(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2])&M)
 return w
_st=lambda A,E,r,w:(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w&M,S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1])&M)
def traj(cv,w16,n=39):
 w=expand(w16,n);A=[cv[3],cv[2],cv[1],cv[0]];E=[cv[7],cv[6],cv[5],cv[4]]
 for r in range(n):t1,t2=_st(A,E,r,w[r]);A.append(t1+t2&M);E.append(A[r]+t1&M)
 return A,E,w
def compress(cv,w16,n=39):A,E,_=traj(cv,w16,n);return[s+c&M for s,c in zip((A[n+3],A[n+2],A[n+1],A[n],E[n+3],E[n+2],E[n+1],E[n]),cv)]
BA,BE,BW=traj(CV_PUB,MP_PUB)[0],traj(CV_PUB,MP_PUB)[1],MP_PUB;CA,CE,CW_=traj(CV_PUB,M_PUB)[0],traj(CV_PUB,M_PUB)[1],M_PUB
Wp_=expand(MP_PUB);G16=Wp_[16];W17PUB=Wp_[17];D8=M_PUB[8]-MP_PUB[8]&M;D9=M_PUB[9]-MP_PUB[9]&M;T8,T9=0x087FF000,0x03010000
inF=lambda w,D,T:(s0(w+D&M)-s0(w)&M)==T
def consts(cv):
 t20=S0(cv[0])+MAJ(cv[0],cv[1],cv[2])&M;eb=cv[3]-t20&M;k0=-t20-cv[7]-S1(cv[4])-CH(cv[4],cv[5],cv[6])-K[0]&M
 return G16-s1(BW[14])-(BW[9]+BA[5]+K4_HD&M)-k0+cv[6]+K[1]&M,eb,cv[0],cv[1],cv[4],cv[5]
def fstep(x,c):
 if x&1:return s0(x)-x&M
 cw,eb,c0,c1,c4,c5=c;e0=x+eb&M;return cw+S0(x)+MAJ(x,c0,c1)+S1(e0)+CH(e0,c4,c5)-x&M
recover_a1=lambda cv,a0,u:(lambda e0:u+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])+cv[6]+K[1]&M)(cv[3]+a0-(S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M)
_RM16={16:(0x05010000,0x04010000,0x00000100,0,0x08801000,0x08800000),17:(0,0,0x80829C01,0x00029C00,0x40000000,0x40000000)}
_C1617=_hx("d89a3278080cc80a12880c12441012081a0c181e1220360cd0aa328c2212600612700a0c38380ce4b834e4380cb08632f23c0c028028a9264c712a5281324c913252529432a13a4c5a9628629832013c4c7a9e328aa232210452baae28005442005c44fabe32990452513e4ce9024cc88c33d08e2df0a02d2a0a0d909a3344903542101310a83320ac2d28a42d8420138a2213e8b03392240df0b23368b42d70b62d08b83318bc33c4301390882d988a33d43413e2b835e23813488833c08a33a93853b9004d390a4df23c13792653d1124d69044d",6)
def _bbb():
 ex=[(16+(v&1),((v>>5&3,16+(v&1)-(v>>7&3),v>>9&31),)+(()if v>>14&1 else((v>>15&3,16+(v&1)-(v>>17&3),v>>19&31),)),v>>1&15)for v in _C1617]
 for _ in range(4):
  cs=set(ex)
  for k1,t1,a1 in list(ex):
   for k2,t2,a2 in list(ex):
    if k1!=k2 or len(t2)!=2 or a2 not in(6,9):continue
    for x,y in(t2[0],t2[1]),(t2[1],t2[0]):
     if len(t1)==2 and a1 in(6,9):
      for u,v in(t1[0],t1[1]),(t1[1],t1[0]):
       if v==x and u!=y and(k1,(u,y),9 if a1==a2 else 6)not in cs:nc=k1,(u,y),9 if a1==a2 else 6;cs.add(nc);ex.append(nc)
     elif len(t1)==1 and t1[0]==x:
      nc=k1,(y,),a1 if a2==9 else 3^a1
      if nc not in cs:cs.add(nc);ex.append(nc)
 bb={16:[[]for _ in range(32)],17:[[]for _ in range(32)]}
 for kr,tm,al in ex:bb[kr][max(b for _,rw,b in tm if rw==kr)].append((tm,al))
 return bb
BB16=[]
def _sre(A0,E0,W0,A1,E1,W1,r):
 ma,sa,me,se,mw,sw=_RM16[r];ds=s1(W1[r-2])+W1[r-7]+s0(W1[r-15])-(s1(W0[r-2])+W0[r-7]+s0(W0[r-15]))&M
 t10,t20=_st(A0,E0,r,0);t11,t21=_st(A1,E1,r,0);ce0,ce1,ca0,ca1=A0[r]+t10&M,A1[r]+t11+ds&M,t10+t20&M,t11+t21+ds&M;bb_=(BB16 or BB16.append(_bbb())or BB16)[0][r];out=[];st=[0]
 def dfs(b,wl):
  if b==32:out.append(wl);return
  st[0]+=1;mwb,swb,meb,seb,mab,sab=mw>>b&1,sw>>b&1,me>>b&1,se>>b&1,ma>>b&1,sa>>b&1
  for bt in 0,1:
   w=wl|bt<<b
   if bt^(w+ds>>b&1)!=mwb or bt&mwb!=swb:continue
   ef=ce0+w&M;e0=ef>>b&1
   if e0^(ce1+w>>b&1)!=meb or e0&meb!=seb:continue
   af=ca0+w&M;a0=af>>b&1
   if a0^(ca1+w>>b&1)!=mab or a0&mab!=sab:continue
   ok=1
   for tm,al in bb_[b]:
    ci=0
    for q,(kd,rw,cb)in enumerate(tm):wd=(w if kd==2 else ef if kd==1 else af)if rw==r else W0[rw]if kd==2 else E0[rw+4]if kd==1 else A0[rw+4];ci|=(wd>>cb&1)<<q
    if not al>>ci&1:ok=0;break
   if ok:dfs(b+1,w)
 dfs(0,0);return out,st[0]
def invert_downward(At,Et,W,r0=13):
 A=[0]*(r0+1)+list(At);E=[0]*(r0+1)+list(Et)
 for r in range(r0,-1,-1):t1=A[r+4]-(S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1]))&M;A[r]=E[r+4]-t1&M;E[r]=t1-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]-W[r]&M
 return[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]],A,E
def verify_advice_construction():
 P0,P1=MP_PUB,M_PUB;c0,A0,E0=invert_downward(BA[14:20],BE[14:20],P0);c1,A1,E1=invert_downward(CA[14:20],CE[14:20],P1)
 ik=int(c0==list(CV_PUB)and c1==list(CV_PUB)and A0==BA[:20]and E0==BE[:20]and A1==CA[:20]and E1==CE[:20])
 sb=1,2,3,9,12,13,14,19;e0,e1,a0,a1=BE[19],CE[19],BA[19],CA[19];me,se,ma,sa=e0^e1,e0&(e0^e1),a0^a1,a0&(a0^a1)
 d16=s1(P1[14])+P1[9]+s0(P1[1])-(s1(P0[14])+P0[9]+s0(P0[1]))&M;h=ts=g6=g7=bo=0
 for ix in range(256):
  w15=P0[15]^sum((ix>>k&1)<<sb[k]for k in range(8));dw=w15-P0[15]&M;n0,n1,p0,p1=e0+dw&M,e1+dw&M,a0+dw&M,a1+dw&M
  if n0^n1!=me or n0&me!=se or p0^p1!=ma or p0&ma!=sa:continue
  X0,Y0,Z0=BA[:19]+[p0],BE[:19]+[n0],list(P0[:15])+[w15];X1,Y1,Z1=CA[:19]+[p1],CE[:19]+[n1],list(P1[:15])+[w15]
  gg,s6=_sre(X0,Y0,Z0,X1,Y1,Z1,16);ts+=s6
  if ix==0:g6=len(gg);assert G16 in gg
  for g in gg:
   w6,v6=g,g+d16&M;t0,u0=_st(X0,Y0,16,w6);t1,u1=_st(X1,Y1,16,v6)
   q7,s7=_sre(X0+[t0+u0&M],Y0+[X0[16]+t0&M],Z0+[w6],X1+[t1+u1&M],Y1+[X1[16]+t1&M],Z1+[v6],17);ts+=s7
   if ix==0 and g==G16:g7=len(q7);bo=(s6+s7)*6;assert q7==[W17PUB]
   if q7:h+=1
 return{"g16_fibre_size":g6,"g17_fibre_size":g7,"fibre_dfs_ops":bo,"downward_inv_ok":ik,"advice_slice_cands":256,"advice_slice_hits":h,"ops_per_cand":(288*256+16*ts)//256}
HM=tuple(sum(1<<p for p in range(256)if p>>k&1)for k in range(8))
C_LOG16=sum(r<<(5*((1<<r)-(1<<r>>7))&255)for r in range(16))
M8,M9,M10,M11,M12,M16=255,511,1023,2047,4095,65535;M21,M26,M30,M42,M48,M128=(1<<21)-1,(1<<26)-1,(1<<30)-1,(1<<42)-1,(1<<48)-1,(1<<128)-1
GCAPS=(256,256,256,1274,511,511,1526,768,384,64,127,253,192,32,32,32,154,154,63,63,125,96,192,16,16,74,74,31,31,61,48,34,15,29,24,1,3,1532,67133,19,37,30,44,69,72,84,87,117,123,144,156,171,309,606)
NCAT=len(GCAPS)
_SH21=tuple((i,1<<k,(1<<w)-1)for k,(i,w)in enumerate(((43,23),(44,24),(45,28),(47,39),(50,52),(52,103),(53,202))))
_EX26=tuple((i,1<<k,(1<<w)-1)for k,(i,w)in zip((6,5,4,3,2,1,0),((52,103),(51,57),(48,41),(47,39),(46,29),(45,28),(45,28))))
_EX32=tuple((i,1<<k,(1<<w)-1)for k,(i,w)in zip((6,5,4,3,2,1,0),((52,103),(12,64),(49,48),(48,41),(47,39),(47,39),(21,32))))
_OH=((34,1,M8),(34,2,M8),(34,4,M8),(30,8,M16),(21,16,M32),(12,32,M64),(8,64,M128),(7,128,ONES))
_G1=((8,128,M128),(12,64,M64),(21,32,M32),(30,16,M16),(34,8,M8),(34,4,M8),(34,2,M8),(36,1,1))
class Mach:
 def __init__(s,cw=False):s.o=0;s.c=[0]*NCAT;s.z=[0]*8;s.cw=cw;s.sink=0
 def rst(s):s.o=0;s.c[:]=[0]*NCAT;s.z[:]=[0]*8
 def ch(s,n=1):s.o+=2812*n;s.c[38]+=n
 def _(s,i,v):s.o+=1;s.c[i]+=1;return v
 def _z(s,i,v):s.o+=1;s.z[i]+=1;return v
 sw=lambda s,i,m,c,t,f:s._(i,(t if c else f)&m)
 x=lambda s,a,b:s._(0,a^b);a=lambda s,a,b:s._(1,a&b);r=lambda s,a,b:s._(2,a|b);n=lambda s,a:s._z(0,a^ONES)
 sb=lambda s,a,b:s._(3,a-b&ONES);eq=lambda s,a,b:s._(4,int(a==b));ne=lambda s,a,b:s._(5,int(a!=b))
 ctz=lambda s,a:s._(6,256 if a==0 else _ctz256(a&-a));sl=lambda s,a,k:s._z(1,a<<k&ONES);sr=lambda s,a,k:s._z(1,a>>k)
 rl=lambda s,a,k:s._z(2,a if(k&255)==0 else(a<<(k&255)|a>>256-(k&255))&ONES);rr=lambda s,a,k:s._z(2,a if(k&255)==0 else(a>>(k&255)|a<<256-(k&255))&ONES)
 sl128=lambda s,a,k:s._z(1,a<<k&M128);sr128=lambda s,a,k:s._z(1,(a&M128)>>k)
 r64=lambda s,a,b:s._(9,(a|b)&M64);eq64=lambda s,a,b:s._(10,+(a&M64==b&M64));ge64=lambda s,a,b:s._(11,+(a&M64>=b&M64))
 sl64=lambda s,a,k:s._z(1,a<<k&M64);sr64=lambda s,a,k:s._z(1,(a&M64)>>k)
 x32=lambda s,a,b:s._(13,(a^b)&M32);a32=lambda s,a,b:s._(14,a&b&M32);r32=lambda s,a,b:s._(15,(a|b)&M32);n32=lambda s,a:s._z(0,(a^M32)&M32)
 ad32=lambda s,a,b:s._(16,a+b&M32);sb32=lambda s,a,b:s._(17,a-b&M32);eq32=lambda s,a,b:s._(18,+(a&M32==b&M32))
 ne32=lambda s,a,b:s._(19,+(a&M32!=b&M32));ge32=lambda s,a,b:s._(20,+(a&M32>=b&M32))
 sl32=lambda s,a,k:s._z(1,a<<k&M32);sr32=lambda s,a,k:s._z(1,(a&M32)>>k)
 rr32=lambda s,a,k:s._z(2,(a&M32)if(k&31)==0 else((a&M32)>>(k&31)|(a&M32)<<32-(k&31))&M32)
 x16=lambda s,a,b:s._(23,(a^b)&M16);a16=lambda s,a,b:s._(24,a&b&M16);ad16=lambda s,a,b:s._(25,a+b&M16);sb16=lambda s,a,b:s._(26,a-b&M16)
 eq16=lambda s,a,b:s._(27,+(a&M16==b&M16));ne16=lambda s,a,b:s._(28,+(a&M16!=b&M16));ge16=lambda s,a,b:s._(29,+(a&M16>=b&M16))
 sl16=lambda s,a,k:s._z(1,a<<k&M16);sr16=lambda s,a,k:s._z(1,(a&M16)>>k)
 ad8=lambda s,a,b:s._(31,a+b&M8);eq8=lambda s,a,b:s._(32,+(a&M8==b&M8));ge8=lambda s,a,b:s._(33,+(a&M8>=b&M8))
 b1=lambda s,a:s._(35,a&1);br=lambda s,c:s._(37,bool(c));bb=lambda s,a:s.br(s.b1(a))
 ne10=lambda s,a,b:s._(39,+(a&M10!=b&M10));ge10=lambda s,a,b:s._(40,+(a&M10>=b&M10));sb10=lambda s,a,b:s._(42,a-b&M10)
 jz=lambda s,a:s.br(s.eq(a,0));jnz=lambda s,a:s.br(s.ne(a,0));jne=lambda s,a,b:s.br(s.ne(a,b))
 jz32=lambda s,a:s.br(s.eq32(a,0));jnz32=lambda s,a:s.br(s.ne32(a,0));je32=lambda s,a,b:s.br(s.eq32(a,b));jn32=lambda s,a,b:s.br(s.ne32(a,b));jg32=lambda s,a,b:s.br(s.ge32(a,b))
 jz16=lambda s,a:s.br(s.eq16(a,0));jnz16=lambda s,a:s.br(s.ne16(a,0));je16=lambda s,a,b:s.br(s.eq16(a,b));jg16=lambda s,a,b:s.br(s.ge16(a,b))
 je8=lambda s,a,b:s.br(s.eq8(a,b));jg8=lambda s,a,b:s.br(s.ge8(a,b))
 l8=lambda s,i,n:s.jg8(s.ad8(i,1),n);l16=lambda s,i,n:s.jg16(s.ad16(i,1),n)
 def pop32(s,a):x=a&M32;x-=x>>1&0x55555555;x=(x&0x33333333)+(x>>2&0x33333333);return s._(22,((x+(x>>4)&0x0F0F0F0F)*0x01010101>>24)&63)
 def bc1(s,b):s.z[7]+=1;return ONES if b&1 else 0
 def _ea(s,arr,i,k=29653):
  if s.cw:assert 0<=i<len(arr)<29654
  ea=s.ad16(0,i);ok=s.ge16(len(arr)-1,i);return ok,s.sw(30,M16,ok,ea,k)
 def ld(s,arr,i):ok,sf=s._ea(arr,i);s.z[3]+=1;return arr[sf]if ok else 0
 def st(s,arr,i,v):
  ok,sf=s._ea(arr,i,29652);s.z[4]+=1
  if ok:arr[sf]=v
  else:s.sink=v
 def lm(s,n=1):
  for _ in range(n):s.ad16(0,0);s.ge16(1,0);s.sw(30,M16,1,0,29653);s.z[3]+=1
 def mv(s,n=1):s.o+=n;s.z[5]+=n
 def rndw(s,n=1):s.o+=n;s.z[6]+=n
 def oh(s,q):
  v=1
  for ci,bt,mk in _OH:v=s.sw(ci,mk,q&bt,v<<bt,v)
  return v
 def sh21(s,val,l):
  v=val&M21
  for ci,bt,mk in _SH21:v=s.sw(ci,mk,l&bt,v<<bt,v)
  return s.sw(7,ONES,l&128,((v<<128)|(v>>128))&ONES,v)
 def _ex(s,Z,l,tb):
  v=s.sw(53,(1<<202)-1,l&128,(Z>>128)|(Z<<128),Z)
  for ci,bt,mk in tb:v=s.sw(ci,mk,l&bt,v>>bt,v)
  return v
 ex26=lambda s,Z,l:s._ex(Z,l,_EX26)&M26;ex32=lambda s,Z,l:s._ex(Z,l,_EX32)
 def _d2(s,q):a,b=q&1,q>>1&1;return s.b1((1^b)&(1^a)),s.b1((1^b)&a),s.b1(b&(1^a)),s.b1(b&a)
 _G=((8,M128,128),(12,M64,64),(21,M32,32),(30,M16,16))
 def _gv(s,w,sl,k):
  for j in range(k):ci,mk,sh=s._G[j];w=s.sw(ci,mk,sl>>k-1-j&1,w>>sh,w)
  return w
 g64=lambda s,w,sl:s._gv(w,sl,2);g32=lambda s,w,sl:s._gv(w,sl,3);g16=lambda s,w,sl:s._gv(w,sl,4)
 def p64(s,w,sl,v):
  d=s._d2(sl);o=0
  for k in range(4):o|=s.sw(12,M64,d[k],v,w>>64*k)<<64*k
  return o
 def p32(s,w,sl,v):
  lo=s._d2(sl);b2=sl>>2&1;o=0
  for k in range(8):o|=s.sw(21,M32,s.b1((b2 if k>=4 else 1^b2)&lo[k&3]),v,w>>32*k)<<32*k
  return o
 def p16(s,w,sl,v):
  lo,hi=s._d2(sl),s._d2(sl>>2);o=0
  for k in range(16):o|=s.sw(30,M16,s.b1(hi[k>>2]&lo[k&3]),v,w>>16*k)<<16*k
  return o
 def g1(s,w,bp):
  v=w
  for ci,bt,mk in _G1:v=s.sw(ci,mk,bp&bt,v>>bt,v)
  return v
 gates=lambda s:sum(c*g for c,g in zip(s.c,GCAPS))
mS0=lambda m,v:m.x32(m.x32(m.rr32(v,2),m.rr32(v,13)),m.rr32(v,22))
mS1=lambda m,v:m.x32(m.x32(m.rr32(v,6),m.rr32(v,11)),m.rr32(v,25))
ms0=lambda m,v:m.x32(m.x32(m.rr32(v,7),m.rr32(v,18)),m.sr32(v,3))
ms1=lambda m,v:m.x32(m.x32(m.rr32(v,17),m.rr32(v,19)),m.sr32(v,10))
def mMAJ(m,a,b,c):ab=m.a32(a,b);return m.r32(ab,m.a32(c,m.r32(a,b)))
mCH=lambda m,e,f,g:m.x32(m.a32(e,f),m.a32(m.n32(e),g))
a32=lambda m,a,b:m.ad32(a,b);s32=lambda m,a,b:m.sb32(a,b)
def _mc(m,cv):
 t20=a32(m,mS0(m,cv[0]),mMAJ(m,cv[0],cv[1],cv[2]));eb=s32(m,cv[3],t20)
 k0=s32(m,s32(m,s32(m,s32(m,s32(m,0,t20),cv[7]),mS1(m,cv[4])),mCH(m,cv[4],cv[5],cv[6])),K[0])
 return a32(m,a32(m,s32(m,s32(m,s32(m,G16,ms1(m,BW[14])),C9_CONST),k0),cv[6]),K[1]),eb,cv[0],cv[1],cv[4],cv[5]
NBANK=16
def _mps(m,c):
 cw,eb,c0,c1,c4,c5=c;cwe=a32(m,a32(m,cw,m.a32(c0,c1)),1);P_=m.x32(c0,c1);R_=m.x32(c4,c5);G_=c5
 gc=m.a32(G_,m.n32(R_));pc=m.r32(m.a32(P_,M32^1),1);j0=m.sw(21,M32,m.a32(R_,1),m.x32(m.a32(eb,1),m.a32(G_,1)),0)
 return eb,a32(m,a32(m,a32(m,cwe,gc),pc),j0),R_,P_,G_
def static_step_B(Ri,Ro,n0,sc,e0,u,sb,m,B=NBANK):
 eb,kt,Rs,Ps,Gs=sc;cy,C1,C2,S2,Sn,Cv,Cn,Cf,t1,t2,S1_,Sv=sb;mc,mz=m.c,m.z;rB=range(B)
 def cc(x=0,a=0,o=0,n=0):mc[0]+=x*B;mc[1]+=a*B;mc[2]+=o*B;mz[0]+=n*B;m.o+=(x+a+o+n)*B
 def ha(X,Y,S,C,inv,lt):
  for b in rB:
   a,d=X[b],Y[b];S[b]=(a^d)^ONES if inv else a^d
   if lt:C[b]=a|d if inv else a&d
  cc(1,0 if inv else int(lt),int(lt)if inv else 0,int(inv))
 for b in rB:u[b][0]=Ri[b][11]
 for j in range(1,32):
  k=(j+11)&31
  if k==0:
   for b in rB:u[b][j]=Ri[b][j]
  else:
   for b in rB:u[b][j]=Ri[b][j]^Ri[b][k]
   cc(1)
 c0i=m.br(eb&1);c0v=ONES if c0i else 0;eb=m.sr32(eb,1)
 for b in rB:e0[b][0]=c0v
 if m.br(eb&1):
  for b in rB:e0[b][1]=Ri[b][1]^ONES;cy[b]=Ri[b][1]
  cc(n=1)
 else:
  for b in rB:e0[b][1]=Ri[b][1];cy[b]=0
 eb=m.sr32(eb,1)
 for j in range(2,32):
  lt=j<31;inv=m.br(eb&1)
  for b in rB:
   x=Ri[b][j];cb=cy[b];e0[b][j]=(x^cb)^ONES if inv else x^cb
   if lt:cy[b]=x|cb if inv else x&cb
  cc(1,0 if inv else int(lt),int(lt)if inv else 0,int(inv));eb=m.sr32(eb,1)
 s2x=0
 for j in range(32):
  lt=j<31;k2=(j+2)&31;k22=(j+22)&31;k6=(j+6)&31;k11=(j+11)&31;k25=(j+25)&31
  kj=m.br(kt&1);kt=m.sr32(kt,1)
  if j==0:Rj=0;Pj=1;Gj=0;s2a=0
  else:Rj=m.br(Rs&1);Pj=m.br(Ps&1);Gj=m.br(Gs&1)if Rj else 0;s2a=m.br(s2x)
  Rs=m.sr32(Rs,1);Ps=m.sr32(Ps,1);Gs=m.sr32(Gs,1)
  if k22==0:
   for b in rB:t1[b]=u[b][k2]
  else:
   for b in rB:t1[b]=u[b][k2]^Ri[b][k22]
   cc(1)
  p_,q_=(k11,k25)if k6==0 else(k6,k25)if k11==0 else(k6,k11)if k25==0 else(-1,0)
  if p_>=0:
   ci=m.br(c0i)
   for b in rB:t2[b]=(e0[b][p_]^e0[b][q_])^c0v
   cc(1,0,0,int(ci))
  else:
   for b in rB:t2[b]=e0[b][k6]^e0[b][k11]^e0[b][k25]
   cc(2)
  ns2=0;kl=kj if(j==0 or s2a)else 0
  if not Rj and Pj:ha(t1,t2,S1_,C2,kl,lt)
  elif Rj and not Pj:
   gm=ONES if Gj else 0;ns2=int(lt)
   for b in rB:
    a,d=t1[b],t2[b];f=e0[b][j]^gm;h=Ri[b][j]^ONES
    if not kl:
     ab=a^d;sm=ab^f;S1_[b]=sm^h
     if lt:Sn[b]=(a&d)|(ab&f);C2[b]=sm&h
    else:
     sa=(a^d)^ONES;ab=sa^f;S1_[b]=ab^h
     if lt:Sn[b]=a|d;C2[b]=(sa&f)|(ab&h)
   cc(3,(2 if kl else 3)*lt,(2 if kl else 1)*lt,(2 if Gj else 1)+int(kl))
  else:
   nz=int((Rj and Gj)or(not Rj));gm=ONES if nz else 0;src=e0 if Rj else Ri;ns2=int(lt and kl)
   for b in rB:
    a,d=t1[b],t2[b];f=src[b][j]^gm;ab=a^d;sm=ab^f;S1_[b]=sm^ONES if kl else sm
    if lt:
     C2[b]=sm if kl else(a&d)|(ab&f)
     if kl:Sn[b]=(a&d)|(ab&f)
   cc(2,2*lt,int(lt),nz+int(kl))
  if j==0:
   for b in rB:Sv[b]=S1_[b]
  elif not s2a:ha(S1_,C1,Sv,Cn,kj,lt)
  else:
   for b in rB:
    a,d,f=S1_[b],C1[b],S2[b];ab=a^d;Sv[b]=ab^f
    if lt:Cn[b]=(a&d)|(ab&f)
   cc(2,2*lt,int(lt))
  if j==0:
   for b in rB:rb=Ri[b];x0=rb[0];od=u[b][7]^rb[3];sv=Sv[b];Ro[b][0]=sv^(x0&((od^ONES)^sv));Cf[b]=x0&od
   cc(3,2,0,1)
  elif j==1:
   for b in rB:rb=Ri[b];x0=rb[0];od=u[b][8]^rb[4];sv=Sv[b];A1=sv^(x0&(od^sv));B1=x0&(rb[1]^ONES);t=A1^B1;Ro[b][1]=t^Cf[b];Cf[b]=(A1&B1)|(t&Cf[b])
   cc(5,4,1,1)
  elif lt:
   k7=(j+7)&31;j3=(j+3)&31;fu=(k7==0 or k7==21)
   for b in rB:rb=Ri[b];x0=rb[0];uo=(u[b][k7]^ONES)if fu else u[b][k7];od=(uo^rb[j3])if j<29 else uo;sv=Sv[b];cv_=Cv[b];Aj=sv^(x0&(od^sv));Bj=cv_^(x0&((rb[j]^ONES)^cv_));t=Aj^Bj;Ro[b][j]=t^Cf[b];Cf[b]=(Aj&Bj)|(t&Cf[b])
   cc(7 if j<29 else 6,4,1,2 if fu else 1)
  else:
   for b in rB:rb=Ri[b];x0=rb[0];ev=Sv[b]^Cv[b];os=u[b][6]^(rb[31]^ONES);Ro[b][31]=(ev^(x0&(os^ev)))^Cf[b]
   cc(5,1,0,1)
  C1,C2=C2,C1;S2,Sn=Sn,S2;s2x=ns2;Cv,Cn=Cn,Cv
 for b in rB:ro=Ro[b];n0[b]=ro[0]|ro[1]|ro[2]|ro[3]|ro[4]|ro[5]
 cc(o=5)
class P:DPB=6;MAXS=384;CUTP=128;WIN=1<<26;QCAP,QFULL=1024,768;WHEEL=1024;TAB_W=20480;CMP1=11;D0,KRES=41,4;T_CV=4096;K4_MAX=1500
class CapStop(Exception):pass
class Attack:
 def __init__(s,win=P.WIN,seed=1,check=False,k4=False,wmax=1<<60,gcap=None,measure=True,t_cv=P.T_CV):
  s.wmax=wmax;s.gcap=gcap;s.t_cv=t_cv;s.glim=None if gcap is None else tuple(0 if gcap[i]==0 else gcap[i]-GR_SLACK[i]for i in range(NCAT))
  s.gR=None;s.glc=[0]*NCAT;s.max_gap=[0]*NCAT;s.k4=k4;s.km=None;s.m=Mach(cw=check);s.win=win;s.ck=check;s.W=P.TAB_W
  s.R0,s.R1,s.e0,s.u,s.sav=([[[0]*32 for _ in range(NBANK)]for _ in range(5)])
  s.n0,s.occ,s.bact,s.QW,s.QZ,s.QG,s.cut0,s.cut1,s.cut2=([[0]*NBANK for _ in range(9)])
  s.sc_b=tuple([0]*NBANK for _ in range(12));s.rnd=random.SystemRandom()if seed is None else random.Random(seed);s.ms=measure
  s.st=dict(f9=0,f8=0,claws_distinct=0)if(check or measure)else None;s.idc0=NBANK*256;s.ds=set()if(check or measure)else None;s.cv_id=0
  s.LA=[0]*(NBANK*32);s.tab=[0]*s.W;s.qw=[0]*(P.QCAP//4+1);s.rec=[0]*(NBANK*64);s.wh=[0]*(P.WHEEL//16);s.fs=[0]*(NBANK*8)
  s.s2v=[0]*6;s.s2a=0;s.kt=[0]*512;s.kb=[0]*8;s.k4_cnt=0;s.m0=[0]*16;s.out_buf=[0]*8
  s.kY=s.e0;s.kA=[0]*12;s.kE,s.kW,s.kW2=[0]*16,[0]*16,[0]*16;s.C9=C9_CONST;s.k4o=s.cap_calls=s.it=s.idc=0
 def _lg(s,lid):m=s.m;return m.g32(m.ld(s.LA,m.sr16(lid,3)),lid&7)
 def _ls(s,lid,v):m=s.m;wi=m.sr16(lid,3);m.st(s.LA,wi,m.p32(m.ld(s.LA,wi),lid&7,v))
 def wset(s,cv=None):
  m=s.m;st,ad,sl,pop=m.st,m.ad16,m.sl16,m.pop32;s.cap('g0')
  if cv is None:
   r0=s.rnd.getrandbits(256);r1=s.rnd.getrandbits(256);m.rndw(2)
   for j in range(8):s.m0[j]=m.sr(r0,32*(7-j))&M32;s.m0[8+j]=m.sr(r1,32*(7-j))&M32
   st(s.out_buf,0,r0);tc=s.t_cv
   if tc<=1:st(s.out_buf,1,r1);cv=compress(IV,s.m0);m.ch(1)
   else:
    bs=1000;bm=s.m0[15];bc=None;m.mv(3)
    for t in range(tc):
     if m.jz16(m.a16(t,31)):s.cap('g0')
     ct=compress(IV,s.m0);m.ch(1);rt=m.x32(ct[4],ct[5])&(M32^1);np_=m.n32(m.x32(ct[0],ct[1]))&(M32^1)
     ab=ad(pop(rt),pop(np_));sc=ad(ad(sl(ab,1),ab),sl(pop(m.a32(rt,np_)),2))
     if not m.jg16(sc,bs):
      eb,kt,_,_,_=_mps(m,_mc(m,ct));bal=ad(pop(eb&0x7ffffffc),pop(kt&0x7fffffff))
      sc=ad(sc,sl(m.sw(30,M16,m.ge16(bal,30),m.sb16(bal,30),m.sb16(30,bal)),2))
      if not m.jg16(sc,bs):bs=sc;bm=s.m0[15];bc=ct;m.mv(3)
     s.m0[15]=m.ad32(s.m0[15],1);m.l16(t,tc)
    s.m0[15]=bm;cv=bc;st(s.out_buf,1,m.r(m.a(r1,ONES^M32),bm))
    if s.ck:assert compress(IV,s.m0)==cv
  s.cv=cv;s.cv_id+=1;s.c=_mc(m,cv);s.CA1=s32(m,a32(m,cv[6],K[1]),s.c[0]);s.sc=_mps(m,s.c)
  for i in range(s.W):
   if m.jz16(m.a16(i,4095)):s.cap('g0')
   st(s.tab,i,0);m.l16(i,s.W)
  s.cap('g0')
  for arr in(s.qw,s.rec,s.wh):
   na=len(arr)
   for i in range(na):st(arr,i,0);m.l16(i,na)
  for i in range(8):st(s.kb,i,0);m.l8(i,8)
  s.k4_cnt=s.qn=s.cur=s.it=s.s2a=s.hgc=s.clc=0;s.cut_at=P.CUTP;s.idc=s.idc0;m.mv(10)
  for b in range(NBANK):
   st(s.cut0,b,0);st(s.cut1,b,0);st(s.cut2,b,0);rb=s.R0[b]
   for j in range(32):rb[j]=HM[j]if j<8 else(ONES if(b>>j-8)&1 else 0)if j<12 else 0
   m.mv(32);m.l8(b,NBANK)
  for wi in range(NBANK*32):
   base=wi<<3;w=0
   for q in range(8):w|=(base+q)<<32*q
   st(s.LA,wi,w);m.l16(wi,NBANK*32)
 def _ins(s,rb,low,l,val,nbits=21):
  m=s.m;nl=m.n(low)
  for j in range(nbits):t=m.bc1(m.sr32(val,j))if l is not None else(val if j==0 else m.rr(val,j));p=rb[j];rb[j]=m.x(p,m.a(m.x(p,t),low))
  for j in range(nbits,32):rb[j]=m.a(rb[j],nl)
 def _dlt(s,rb,G,ZI,Z):
  m=s.m
  for j in range(6):rb[j]=m.r(rb[j],m.a(ZI if j==0 else m.rr(ZI,j),G))
  Z=m.x(Z,m.rr(ZI,6))
  for j in range(6,21):rb[j]=m.x(rb[j],m.a(Z if j==6 else m.rr(Z,j-6),G))
 def _fl(s,mk):m=s.m;return m.a(mk,m.sb(0,mk)),m.ctz(mk)
 def _ext(s,rb,jlo,jhi,low):
  m=s.m;Z=m.a(rb[jhi],low)
  for j in range(jhi-1,jlo-1,-1):Z=m.r(m.rl(Z,1),m.a(rb[j],low))
  return Z
 def claw(s,a,b):
  m=s.m;a0,u=(b,a)if m.jnz32(m.a32(a,1))else(a,b);m.mv(2)
  if s.ms and(s.cv_id,a0,u)not in s.ds:s.ds.add((s.cv_id,a0,u));s.st['claws_distinct']+=1
  if s.ck:assert fstep(a0,s.c)==fstep(u,s.c)and a0%2==0 and u%2==1
  a1=m.ad32(m.ad32(ms0(m,u),a0),s.CA1);W9=m.sb32(s.C9,a1);ok=m.je32(m.sb32(ms0(m,m.ad32(W9,D9)),ms0(m,W9)),T9)
  if s.ck:a1c=recover_a1(s.cv,a0,u);Wk=k4_words(s.cv,a0,a1c,*K4_Q[0][4]);assert W9==BW[9]+BA[5]+K4_HD-a1c&M==Wk[9]and expand(Wk)[16]==G16 and Wk[1]==u and ok==inF(Wk[9],D9,T9)
  if not ok:return 0
  if s.ck or s.ms:s.st['f9']+=1
  if s.k4 and(s.km is None or s.st['f9']<=s.km)and s.k4d(a0,u):s.k4_eval(a0,a1,u)
  return 0
 def _qp(s,pk):m=s.m;wi=m.sr16(s.qn,2);m.st(s.qw,wi,m.p64(m.ld(s.qw,wi),s.qn&3,pk));s.qn=m.ad16(s.qn,1)
 def _qg(s,qi):m=s.m;return m.g64(m.ld(s.qw,m.sr16(qi,2)),qi&3)
 def _i1(s):
  m=s.m;mr,mx=m.r,m.x;i0=m.je16(s.cur,0);Rs,Rd=(s.R0,s.R1)if i0 else(s.R1,s.R0);s.cur=int(i0)
  static_step_B(Rs,Rd,s.n0,s.sc,s.e0,s.u,s.sc_b,m,NBANK);s.it=m.ad32(s.it,1);s.it21=m.sl32(s.it,21)
  if m.jg32(s.idc,(1<<21)-4096):s.lim=0;m.mv();return
  for b in range(NBANK):
   n0=m.ld(s.n0,b)
   if m.jne(n0,ONES):
    ht=m.n(n0);m.st(s.cut0,b,mr(m.ld(s.cut0,b),ht));rb=Rd[b];lo,l=s._fl(ht);ht=mx(ht,lo)
    G0,h0,n0_,f0,p0=lo,l,1,l,l;G1=h1=n1_=f1=p1=0;m.mv(10)
    while m.jnz(ht):
     lo,l=s._fl(ht);ht=mx(ht,lo)
     if not m.bb(m.ge16(25,m.sb16(l,p0))|m.ge16(l,m.ad16(f0,230))):G0=mr(G0,lo);h0=m.sl128(h0,8)|l;n0_=m.ad8(n0_,1);p0=l;m.mv()
     elif m.je8(n1_,0):G1,h1,n1_,f1,p1=lo,l,1,l,l;m.mv(5)
     elif not m.bb(m.ge16(25,m.sb16(l,p1))|m.ge16(l,m.ad16(f1,230))):G1=mr(G1,lo);h1=m.sl128(h1,8)|l;n1_=m.ad8(n1_,1);p1=l;m.mv()
     else:s._hg(b,rb,G0,h0,n0_);G0,h0,n0_,f0,p0=lo,l,1,l,l;m.mv(5)
    s._hg(b,rb,G0,h0,n0_)
    if not m.je8(n1_,0):s._hg(b,rb,G1,h1,n1_)
    for j in range(21,32):rb[j]=m.a(rb[j],n0)
   m.l8(b,NBANK)
  if m.jg16(s.qn,P.QFULL):s._s2()
  if m.jz32(m.a32(s.it,P.CUTP-1)):s.cap('g2');s._cs()
 def _hg(s,b,rb,G,hb,nh):
  m=s.m;s.hgc=m.ad8(s.hgc,1)
  if m.je8(s.hgc,32):s.hgc=0;s.cap('g1')
  s.ZI=0;m.mv();Z=s._ext(rb,P.DPB,31,G);ix=0;m.mv()
  while 1:
   l=hb&M8;hb=m.sr128(hb,8);ix=m.ad8(ix,1);r=m.ex26(Z,l)
   if s.ck:assert sum((rb[j]>>l&1)<<j for j in range(32))==r<<P.DPB
   s.hit(b<<8|l,l,r)
   if m.jg8(ix,nh):break
  s._dlt(rb,G,s.ZI,Z)
 def hit(s,lid,l,r):
  m=s.m;sw,b1,ge=m.sw,m.b1,m.ge10;bk=m.sr32(m.ad32(m.sl32(r,2),r),14)&M16;chk=r&M12;w=m.ld(s.tab,bk)
  sv=tuple((w>>42*k)&M42 for k in range(6));ev=tuple(x&M30 for x in sv);lv=tuple(x>>21&M9 for x in ev)
  en0=m.ad32(s._lg(lid),s.it21);e0=en0&M30;ln0=en0>>21&M9;id0=en0&M21
  if s.ck:lc=en0>>21&M11;assert 0<lc<512 and ln0==lc and bk==(r*5>>14)<P.TAB_W and e0==(id0|ln0<<21)
  hv=tuple(b1(m.eq16(sv[k]>>30,chk)&m.ne10(lv[k],0))for k in range(6));ne=e0|chk<<30
  if m.bb(b1(b1(hv[0]|hv[1])|b1(hv[2]|hv[3]))|b1(hv[4]|hv[5])):
   em,lm=ev[0],lv[0]
   for k in range(1,6):em=sw(21,M32,hv[k],ev[k],em);lm=sw(41,M10,hv[k],lv[k],lm)
   gm=ge(lm,ln0);up=1^gm;nw=0
   for k in range(6):nw|=sw(49,M48,b1(up&hv[k]),ne,sv[k])<<42*k
   m.st(s.tab,bk,nw);hl=sw(41,M10,gm,lm,ln0);ll=sw(41,M10,gm,ln0,lm)
   hi=sw(43,(1<<23)-1,gm,em&M21,id0);li=sw(43,(1<<23)-1,gm,id0,em&M21);s._qp(m.sb10(hl,ll)<<42|hi<<21|li)
  else:
   mn=lambda x,y:(lambda p:(p,sw(41,M10,p,y,x)))(ge(x,y))
   p01,m01=mn(lv[0],lv[1]);p23,m23=mn(lv[2],lv[3]);p45,m45=mn(lv[4],lv[5]);p03,m03=mn(m01,m23);p05,m05=mn(m03,m45)
   dw=ge(ln0,m05);d03=b1(dw&(1^p05));d45=b1(dw&p05);d01=b1(d03&(1^p03));d23=b1(d03&p03)
   ms=(b1(d01&(1^p01)),b1(d01&p01),b1(d23&(1^p23)),b1(d23&p23),b1(d45&(1^p45)),b1(d45&p45));nw=0
   for k in range(6):nw|=sw(49,M48,ms[k],ne,sv[k])<<42*k
   m.st(s.tab,bk,nw)
  ni=s.idc;s.idc=m.ad32(ni,1);s._ls(lid,m.sb32(ni,s.it21));s.ZI=m.r(s.ZI,m.sh21(ni,l))
 def _cl(s,b,rb,l,it21):
  m=s.m;s.clc=m.ad8(s.clc,1)
  if m.je8(s.clc,32):s.clc=0;s.cap('g2l')
  lid=b<<8|l;ln=m.ad32(s._lg(lid),it21)>>21&M11
  if m.jg16(ln,P.MAXS):
   if not m.jg32(s.idc,(1<<21)-2048):ni=s.idc;s.idc=m.ad32(ni,1);s._ls(lid,m.sb32(ni,it21));s._ins(rb,m.oh(l),l,ni)
   else:s.lim=0;m.mv()
 def _cs(s):
  m=s.m;st=m.st;Rc=s.R0 if m.je16(s.cur,0)else s.R1;rg=m.bb(m.eq32(s.it,s.cut_at)&m.ne32(s.lim,0));s.cut_at=m.ad32(s.it,P.CUTP);dc=m.jg32(s.it,P.MAXS);it21=m.sl32(s.it,21)
  for b in range(NBANK):
   c0,c1,c2=m.ld(s.cut0,b),m.ld(s.cut1,b),m.ld(s.cut2,b)
   if rg:G=m.n(m.r(c0,m.r(c1,c2)));st(s.cut2,b,c1);st(s.cut1,b,c0);st(s.cut0,b,0)
   else:G=ONES;st(s.cut2,b,0);st(s.cut1,b,0);st(s.cut0,b,0)
   if dc:
    rb=Rc[b]
    if rg:
     while m.jnz(G):lo,l=s._fl(G);G=m.x(G,lo);s._cl(b,rb,l,it21)
    else:
     for l in range(256):s._cl(b,rb,l,it21);m.l16(l,256)
   m.l8(b,NBANK)
 def _bsr(s,R1,R2,md):
  m=s.m
  for b in range(NBANK):
   sb=s.sav[b];r1=R1[b];r2=R2[b]if R2 else None
   for j in range(32):
    if md==0:m.st(sb,j,r1[j])
    elif md==1:r1[j]=m.ld(sb,j)
    else:x=r1[j];r2[j]=m.ld(sb,j);m.st(sb,j,x)
    m.l8(j,32)
   m.l8(b,NBANK)
 def _qi(s,b,rb,low,l,val):
  m=s.m;ld,st=m.ld,m.st;wl=m.sh21(M21,l);z=m.sh21(val,l);qg=ld(s.QG,b)
  if m.jz(qg):st(s.QW,b,wl);st(s.QZ,b,z);st(s.QG,b,low)
  elif m.jnz(m.a(wl,ld(s.QW,b))):s._ins(rb,qg,None,ld(s.QZ,b));st(s.QW,b,wl);st(s.QZ,b,z);st(s.QG,b,low)
  else:st(s.QW,b,m.r(ld(s.QW,b),wl));st(s.QZ,b,m.r(ld(s.QZ,b),z));st(s.QG,b,m.r(qg,low))
 def _qf(s,b,rb):
  m=s.m;qg=m.ld(s.QG,b)
  if m.jnz(qg):s._ins(rb,qg,None,m.ld(s.QZ,b));m.st(s.QG,b,0)
 def _lk(s,rec,wh,it2,d,lid,v):
  m=s.m;ix=m.ad32(it2,d);wi=m.sr16(m.a16(ix&M16,P.WHEEL-1),4);sl=ix&15;w=m.ld(wh,wi);hd=m.g16(w,sl)
  v=m.r64(v,m.sl64(hd,22));ri=m.sr16(lid,2);m.st(rec,ri,m.p64(m.ld(rec,ri),lid&3,v));m.st(wh,wi,m.p16(w,sl,m.ad16(lid,1)))
 def _fp(s,fs,nf):m=s.m;nf=m.sb16(nf,1);qf=m.g16(m.ld(fs,m.sr16(nf,4)),nf&15);return nf,qf>>7,m.oh(qf&127),qf&127
 def _fu(s,fs,nf,qf):m=s.m;fi=m.sr16(nf,4);m.st(fs,fi,m.p16(m.ld(fs,fi),nf&15,qf));return m.ad16(nf,1)
 def _s2(s,final=0):
  m=s.m;ld,st,ad,sb,jnz,jz,jg=m.ld,m.st,m.ad16,m.sb16,m.jnz16,m.jz16,m.jg16
  ro=lambda A,b,v:st(A,b,m.r(ld(A,b),v));xo=lambda A,b,v:st(A,b,m.x(ld(A,b),v))
  R_s1=s.R0 if m.je16(s.cur,0)else s.R1;rec,wh,fs,occ,bact=s.rec,s.wh,s.fs,s.occ,s.bact
  if jz(s.s2a):
   s._bsr(R_s1,None,0);cur=it2=live=0;nf=NBANK*128-1;m.mv(4)
   for b in range(NBANK):st(occ,b,0);st(bact,b,0);m.l8(b,NBANK)
   st(occ,NBANK-1,1<<127|1<<255)
   for i in range(NBANK*8):
    w=0
    for k in range(16):
     if 16*i+k<NBANK*128-1:w|=(16*i+k)<<16*k
    st(fs,i,w);m.l16(i,NBANK*8)
  else:cur,it2,live,nf=(ld(s.s2v,k)for k in range(4));s._bsr(R_s1,s.R0 if m.je16(cur,0)else s.R1,2)
  qi=pw=0;qn=s.qn;m.mv(3)
  for b in range(NBANK):st(s.QW,b,0);st(s.QZ,b,0);st(s.QG,b,0);m.l8(b,NBANK)
  KB=P.KRES*NBANK
  while 1:
   s.cap('g3');Rc=s.R0 if m.je16(cur,0)else s.R1;wi=m.sr16(m.a16(it2&M16,P.WHEEL-1),4);sl=it2&15;w=ld(wh,wi);hd=m.g16(w,sl)
   if jnz(hd):
    st(wh,wi,m.p16(w,sl,0));cb=0
    while 1:
     if m.je16(m.a16(cb,15),15):s.cap('g4')
     cb=ad(cb,1);lid=sb(hd,1);v=m.g64(ld(rec,m.sr16(lid,2)),lid&3);hd=m.sr64(v,22)&M16;cB=v&M21
     b=lid>>8;q=lid&255;qp=m.x16(q,128);lq=m.oh(q);lp=m.rl(lq,128);ob=ld(occ,b)
     if m.jnz32(m.a32(v&M32,1<<21)):s._qi(b,Rc[b],lp,qp,cB);ro(bact,b,lq)
     elif m.jz(m.a(ob,lp)):s._qi(b,Rc[b],lp,qp,cB);st(occ,b,m.r(ob,lp));ro(bact,b,m.oh(m.a16(q,127)))
     elif jnz(nf):
      nf,br_,lr,r=s._fp(fs,nf)
      if s.ck:assert not occ[br_]>>r&1 and not occ[br_]>>r+128&1
      s._qf(b,Rc[b])
      if not m.je8(br_,b):s._qf(br_,Rc[br_])
      s._ins(Rc[br_],lr,r,m.ex32(s._ext(Rc[b],0,31,lq),q),32);lrp=m.sl(lr,128);s._qi(br_,Rc[br_],lrp,ad(r,128),cB)
      st(occ,b,m.x(ob,lq));ro(occ,br_,m.r(lr,lrp));ro(bact,br_,lr)
     else:st(occ,b,m.x(ob,lq));live=sb(live,1)
     if not jnz(hd):break
   qc=hh=0
   while 1:
    if m.je16(m.a16(qc,15),15):s.cap('g5')
    qc=ad(qc,1)
    if m.br(m.eq64(pw,0)):
     if jg(qi,qn):break
     pw=s._qg(qi);qi=ad(qi,1)
    if m.br(m.ge64(pw,P.D0<<42)):
     fb=NBANK;hm=0
     for k in range(NBANK):
      bb=m.a16(ad(hh,k),NBANK-1);obb=ld(occ,bb);hmk=m.a(m.n(obb),m.rl(obb,128))
      if m.jnz(hmk):fb=bb;hm=hmk;hh=bb;break
      m.l8(k,NBANK)
     if not m.je8(fb,NBANK):lq,q=s._fl(hm);b=fb
     elif jg(nf,KB):nf,b,lq,q=s._fp(fs,nf)
     else:break
     iB=pw&M21;iA=pw>>21&M21;d=pw>>42&M10;s._qi(b,Rc[b],lq,q,iA);ro(occ,b,lq);s._lk(rec,wh,it2,d,b<<8|q,iB)
    else:
     if not jg(nf,KB):break
     iB=pw&M21;iA=pw>>21&M21;d=pw>>42&M10;nf,b,lq,q=s._fp(fs,nf);lqh=m.sl(lq,128);s._qi(b,Rc[b],lq,q,iA);ro(occ,b,m.r(lq,lqh))
     if jz(d):s._qi(b,Rc[b],lqh,q|128,iB);ro(bact,b,lq)
     else:s._lk(rec,wh,it2,d,b<<8|q,iB|1<<21)
    live=ad(live,1);pw=0;m.mv()
   for b in range(NBANK):s._qf(b,Rc[b]);m.l8(b,NBANK)
   if jz(live)or m.bb(m.eq64(pw,0)&m.eq16(final,0)):break
   c0=m.je16(cur,0);Rn=s.R1 if c0 else s.R0;static_step_B(Rc,Rn,s.n0,s.sc,s.e0,s.u,s.sc_b,m,NBANK);cur=int(c0);it2=m.ad32(it2,1);hs=0
   for b in range(NBANK):
    rb=Rn[b];ac=0
    for j in range(P.CMP1):dj=m.x(rb[j],m.rl(rb[j],128));ac=dj if j==0 else m.r(ac,dj)
    ca=m.a(m.n(ac),ld(bact,b))
    if m.jnz(ca):
     a2=0
     for j in range(P.CMP1,32):dj=m.x(rb[j],m.rl(rb[j],128));a2=dj if j==P.CMP1 else m.r(a2,dj)
     fl=m.a(ca,m.n(a2));pb=Rc[b];ppd=None;m.mv()
     while m.jnz(fl):
      s.cap('g6');lo,l=s._fl(fl);fl=m.x(fl,lo);l2=m.r(lo,m.sl(lo,128))
      if ppd is None:ppd=m.x(pb[0],m.rl(pb[0],128))
      if m.jnz(m.a(ppd,lo)):
       Z=s._ext(pb,0,31,l2);s.claw(m.ex32(Z,l),m.ex32(Z,ad(l,128)))
       if jnz(s.success):hs=1;break
      xo(bact,b,lo);xo(occ,b,l2);live=sb(live,1);nf=s._fu(fs,nf,b<<7|l)
     if jnz(hs):break
    m.l8(b,NBANK)
   if jnz(hs):break
  s.cap('g7')
  if s.ck:assert pw==0 or s.success
  Re=s.R0 if m.je16(cur,0)else s.R1
  if jnz(live):
   for k,v in enumerate((cur,it2,live,nf)):st(s.s2v,k,v)
   s.s2a=1;m.mv();s._bsr(Re,R_s1,2)
  else:
   s.s2a=0;m.mv();s._bsr(R_s1,None,1)
   if s.ck:assert not any(wh)
  s.qn=0;m.mv()
 def cap(s,k=''):
  m=s.m;gl=s.glim;s.cap_calls+=1
  if gl is not None:
   mc=m.c;mc[20]+=NCAT;mc[35]+=NCAT-1;mc[37]+=1;m.o+=2*NCAT
   if s.gR is not None:
    for i in range(NCAT):
     gp=mc[i]-s.glc[i]
     if gp>s.max_gap[i]:s.max_gap[i]=gp
     if s.ck:assert gp<=GR_SLACK[i],(s.gk,k,i,gp,GR_SLACK[i])
   for i in range(NCAT):s.glc[i]=mc[i]
   s.gR=1;s.gk=k;ov=0
   for i in range(NCAT):
    if mc[i]>gl[i]:ov=1
   if ov:
    if s.st is not None:s.st['k4_capped']=1
    raise CapStop
 def run_window(s,cv=None,iters=None):
  s.success=0;s.gR=None;m=s.m;m.rst()
  try:
   s.wset(cv);s.lim=iters if iters else m.sr32(s.win,12);m.mv()
   while m.bb(m.ge32(s.lim,m.ad32(s.it,1))&m.eq16(s.success,0)):s.cap('g8');s._i1()
   if m.bb(m.b1(m.ne16(s.qn,0)|m.ne16(s.s2a,0))&m.eq16(s.success,0)):s.cap('g9');s._s2(final=1)
   s.cap('g10')
  except CapStop:pass
  if s.ck:assert s.gcap is None or all(s.m.c[i]<=s.gcap[i]for i in range(NCAT)),'gcap'
  return s.st
def _mkw(m,cv,a0,a1,a2,a3,A,E,W):
 A[:12]=(*cv[3::-1],a0,a1,a2,a3,*BA[8:12]);E[:4]=cv[7:3:-1];E[12:16]=BE[12:16];m.mv(20)
 for r in range(8):
  t1=s32(m,A[r+4],a32(m,mS0(m,A[r+3]),mMAJ(m,A[r+3],A[r+2],A[r+1])))
  W[r]=s32(m,s32(m,s32(m,s32(m,t1,E[r]),mS1(m,E[r+3])),mCH(m,E[r+3],E[r+2],E[r+1])),K[r]);E[r+4]=a32(m,A[r],t1)
 for r in range(8,12):t1=s32(m,E[r+4],A[r]);W[r]=s32(m,s32(m,s32(m,s32(m,t1,E[r]),mS1(m,E[r+3])),mCH(m,E[r+3],E[r+2],E[r+1])),K[r])
 for r in range(12,16):W[r]=BW[r];m.mv()
 return W
_me18=lambda m,W:a32(m,a32(m,a32(m,W[1],ms0(m,W[2])),W[10]),ms1(m,W[15]))
_miF=lambda m,w,D,T:m.je32(s32(m,ms0(m,a32(m,w,D)),ms0(m,w)),T)
def _mk2(m,W,W2):
 for i in range(16):W2[i]=a32(m,W[i],K4_DL[i])
 return W2
k4_second=lambda W:[w+d&M for w,d in zip(W,K4_DL)]
def k4_words(cv,a0,a1,a2,a3):
 A=[*cv[3::-1],a0,a1,a2,a3,*BA[8:12]];E=[*cv[7:3:-1],0,0,0,0,0,0,0,0,*BE[12:16]];W=[0]*16
 for r in range(8):t1=A[r+4]-(S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1])&M)&M;W[r]=t1-E[r]-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]&M;E[r+4]=A[r]+t1&M
 for r in range(8,12):W[r]=E[r+4]-A[r]-E[r]-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]&M
 W[12:16]=BW[12:16];return W
K4_DL=tuple(b-a&M for a,b in zip(BW[:16],M_PUB[:16]));K4_C11=BA[11]-S0(BA[10])-MAJ(BA[10],BA[9],BA[8])&M;K4_CA10=BA[10]-S0(BA[9])&M
def _k4ctup(a3):E11=a3+K4_C11&M;t16=K4_CA10-MAJ(BA[9],BA[8],a3)&M;C17K=s1(BW[15])+BE[14]-BA[10]-S1(BE[13])-CH(BE[13],BE[12],E11)-K[10]&M;return a3,E11,t16,C17K,t16-C17K&M
def _k4class(a3):a3,E11,t16,C17K,kap=_k4ctup(a3);return dict(a3=a3,E11=E11,t16=t16,C17K=C17K,kap=kap,S0a3=S0(a3),CW8=BE[12]-BA[8]-S1(E11)-K[8]&M,CE5B=BA[9]-S0(BA[8])&M)
_K4TM=tuple((s_,sum(mk<<32*t for t in range(8)))for s_,mk in((16,0xFFFF),(8,0xFF00FF),(4,0x0F0F0F0F),(2,0x33333333),(1,0x55555555)))
def _k4new(m):
 if m:m.o+=96
 return[0]*32
def _k4acc(W,j,v,m):
 W[j&31]|=v<<32*(j>>5)
 if m:m.o+=12
def _k4tr(W,m):
 W=list(W)
 for s_,mk in _K4TM:
  for q in range(16):r=q//s_*2*s_+q%s_;a,b=W[r],W[r+s_];t=(a>>s_^b)&mk;W[r+s_]=b^t;W[r]=a^t<<s_&ONES
 if m:m.o+=2500
 return W
K4_NG,K4_NC,K4_NB,K4_IND=34,512,140,9;FIB=0x008d17b4;K4_CUBE=0xa247cfda;K4_E11A=BA[7]+K4_C11&M
K4_HD=FIB-MAJ(BA[8],BA[7],BA[6])+CH(BE[12],K4_E11A,BA[6]+K4_CA10-MAJ(BA[9],BA[8],BA[7])&M)&M
C9_CONST=BW[9]+BA[5]+K4_HD&M;K4_W11C=BE[15]-BA[11]-K4_C11-S1(BE[14])-CH(BE[14],BE[13],BE[12])-K[11]&M
K4_DIF10=CE[14]-BE[14]-K4_DL[10]-(S1(CE[13])-S1(BE[13]))&M;K4_GOOD=(0x2000be60,0xe000be60)
_K4CAP=((2,13,7),(9,26,7),(15,19,7),(3,14,6),(10,27,6),(16,20,6))
_LV=tuple(tuple(tuple(j for j,(a,b,c)in enumerate(_K4CAP)if c>>s&1 and a<i<=b)for i in range(33))for s in range(3))
_KM=tuple(tuple((len(_LV[s][i]),tuple((3+k,j)for k,j in enumerate(_LV[s][i])if _K4CAP[j][1]==i),tuple((3+k,3+_LV[s][i+1].index(j))for k,j in enumerate(_LV[s][i])if j in _LV[s][i+1]),next((3+k for k,j in enumerate(_LV[s][i+1])if j not in _LV[s][i]),-1))for i in range(32))for s in range(3))
_k4tbl=lambda v,n=32:[[[v]*(8<<len(_LV[s][i]))for i in range(n)]for s in range(3)]
def _ctz256(lo):
 l=0
 for k in 7,6,5,4:
  if lo&HM[k]:l|=1<<k
 x=lo>>l;y=x-(x>>7);return l|(C_LOG16>>((y+(y<<2))&255)&15)
def _ssort(K_,V_,o):
 n=len(V_)
 for gp in 701,301,132,57,23,10,4,1:
  for i in range(gp,n):
   tk=K_[i];tv=V_[i];j=i
   while j>=gp and K_[j-gp]>tk:K_[j]=K_[j-gp];V_[j]=V_[j-gp];j-=gp;o.o+=20
   K_[j]=tk;V_[j]=tv;o.o+=16
def _k4st(s,i,v,x,Kv,Tv,A7,E1,L,o):
 n,dr,kp,ap=_KM[s][i];cy=v&1;bw=v>>1&1;b10=v>>2&1;g=s-1;o.o+=512
 Y=Tv^(L if x^cy else 0);mj=(A7|(L if x else 0))if BA[8]>>i&1 else A7&(L if x else 0);ch=E1 if BE[12]>>i&1 else Y
 ok=L^mj^ch^(L if bw^FIB>>i&1 else 0);W=Kv^(L if x^b10 else 0)
 for bp,j in dr:c=v>>bp&1;ok&=W if(1^c,1^c,c,c^g,c^g,1^c^g)[j]else L^W
 if i==30:ok&=(L^W if s else W)&(L^Y^E1)
 if i==31 and s:ok&=W if g else L^W
 if not ok:return()
 bc=0
 for ob,nb in kp:
  if v>>ob&1:bc|=1<<nb
 v0=L if x&cy else(Tv if x|cy else 0);v1=((L^mj)&ch)|((L^mj^ch)&(L if bw else 0));v2=L if x&b10 else((L^Kv)if x|b10 else 0);out=[]
 for b0,p0 in((1,ok&v0),(0,ok&~v0)):
  if not p0:continue
  for b1,p1 in((2,p0&v1),(0,p0&~v1)):
   if not p1:continue
   for b2,p2 in((4,p1&v2),(0,p1&~v2)):
    if not p2:continue
    nv=b0|b1|b2|bc
    if ap>=0:
     q1=p2&W;q0=p2&~W
     if q1:out.append((nv|1<<ap,q1))
     if q0:out.append((nv,q0))
    else:out.append((nv,p2))
 return out
def _k4fe(C,o):
 nc=len(C);L=(1<<nc)-1;V=[(c[3]-s1(BW[15])-c[2]&M,c[2],c[0],c[1])for c in C]if isinstance(C[0],tuple)else[(c['C17K']-s1(BW[15])-c['t16']&M,c['t16'],c['a3'],c['E11'])for c in C]
 PL=[[sum((v[q]>>b&1)<<l for l,v in enumerate(V))for q in range(4)]for b in range(32)];o.o+=128*nc
 F=[[[0]*(8<<len(_LV[s][i]))for s in range(3)]for i in range(33)]
 for s in range(3):
  for v in range(8):F[32][s][v]=L
 for i in range(31,-1,-1):
  Ki,Ti,A7i,E1i=PL[i]
  for s in range(3):
   fi,fn=F[i][s],F[i+1][s]
   for v in range(8<<len(_LV[s][i])):
    a=0
    for x in 0,1:
     for ns,p in _k4st(s,i,v,x,Ki,Ti,A7i,E1i,L,o):a|=p&fn[ns]
    fi[v]=a
 return F,V
def _k4lf(F,V,l,d,o,Mm=None,Tg=None,tag=1):
 Kv,Tv,Av,Ev=V[l]
 if Mm is None:Mm,Tg=_k4tbl(None),_k4tbl(0)
 S=[(s,0,0,0)for s in range(3)if F[0][s][0]>>l&1]
 while S:
  s,i,v,p=S.pop();o.o+=64
  if i==d:yield p;continue
  if Tg[s][i][v]!=tag:fn=F[i+1][s];Mm[s][i][v]=[(ns,x)for x in(0,1)for ns,_ in _k4st(s,i,v,x,Kv>>i&1,Tv>>i&1,Av>>i&1,Ev>>i&1,1,o)if fn[ns]>>l&1];Tg[s][i][v]=tag
  for ns,x in Mm[s][i][v]:S.append((s,i+1,ns,p|x<<i))
def _k4dp(F,V,l,o):
 Kv,Tv,Av,Ev=V[l];M_,C_=_k4tbl(None),_k4tbl(0,33)
 for s in range(3):
  for v in range(8):C_[s][32][v]=1
 for i in range(31,-1,-1):
  k,t,a,e=Kv>>i&1,Tv>>i&1,Av>>i&1,Ev>>i&1
  for s in range(3):
   fn,cn,ci,mi=F[i+1][s],C_[s][i+1],C_[s][i],M_[s][i]
   for v in range(8<<len(_LV[s][i])):
    if F[i][s][v]>>l&1:tr=[(ns,x,cn[ns])for x in(0,1)for ns,_ in _k4st(s,i,v,x,k,t,a,e,1,o)if fn[ns]>>l&1];mi[v]=tr;ci[v]=sum(w for _,_,w in tr)
 rt=[(s,C_[s][0][0])for s in range(3)if F[0][s][0]>>l&1];return sum(w for _,w in rt),rt,M_
def _k4dr(D,u):
 for a3,tot,rt,M_ in D:
  if u<tot:
   for s,w in rt:
    if u<w:
     v=p=0
     for i in range(32):
      for ns,x,cw in M_[s][i][v]:
       if u<cw:p|=x<<i;v=ns;break
       u-=cw
     return p,a3
    u-=w
  u-=tot
def _k4cls(o):
 rc=[[0,0]for _ in range(33)];rc[32]=[1,1];nx=[[[-1,-1],[-1,-1]]for _ in range(32)]
 for b in range(31,-1,-1):
  e9,e8,e9p,e8p,di=BE[13]>>b&1,BE[12]>>b&1,CE[13]>>b&1,CE[12]>>b&1,K4_DIF10>>b&1;al=(0,1)if K4_CUBE>>b&1 else(K4_E11A>>b&1,)
  for bw in 0,1:
   for bt in al:
    d=(e8p if e9p else bt)-(e8 if e9 else bt)-bw;o.o+=20
    if(d&1)==di and rc[b+1][d<0]:rc[b][bw]=1;nx[b][bw][bt]=int(d<0)
 C=[];S=[(0,0,0)];c11e=K4_W11C+K4_C11&M
 while S:
  b,v,bw=S.pop();o.o+=16
  if b==32:
   w11=c11e-v&M;o.o+=32
   if(s0(w11+K4_DL[11]&M)-s0(w11)&M)in K4_GOOD:C.append(_k4ctup(v-K4_C11&M));o.o+=48
   continue
  for bt in 0,1:
   nb=nx[b][bw][bt]
   if nb>=0:S.append((b+1,v|bt<<b,nb))
 o.o+=8*len(C);_ssort([(c[4]<<32)|c[0]for c in C],C,o);return C
class _K4C:o=0
_k4c=_K4C();K4_Q=[]
def _k4fin(k,cs,bmp,sm,o):
 B=[];W=_k4new(o);j=0
 for wi in range(1024):
  x=bmp[wi];o.o+=24
  if not x:continue
  bmp[wi]=0
  while x:
   lo=x&-x;x^=lo;_k4acc(W,j,wi<<8|_ctz256(lo),o);j+=1;o.o+=64
   if j==256:B.append((tuple(_k4tr(W,o)[:18]),256,ONES));W=_k4new(o);j=0
 if j:B.append((tuple(_k4tr(W,o)[:18]),j,(1<<j)-1))
 K4_Q.append((k,tuple(cs),tuple(B),sm))
def _k4build(o):
 C=_k4cls(o);g=-1;cs=[];sm=None;bmp=[0]*1024;o.o+=8192;Mm,Tg=_k4tbl(None),_k4tbl(0);tag=0
 for lo in range(0,len(C),256):
  F,V=_k4fe(C[lo:lo+256],o)
  for l,c in enumerate(C[lo:lo+256]):
   k=c[4]
   if k!=g:
    if cs:_k4fin(g,cs,bmp,sm,o)
    g=k;cs=[];sm=None
   e=0;tag+=1
   for p in _k4lf(F,V,l,18,o,Mm,Tg,tag):bmp[p>>8]|=1<<(p&255);e=1;o.o+=14
   if e:
    cs.append(c[0])
    if sm is None:tag+=1;sm=(next(_k4lf(F,V,l,32,o,Mm,Tg,tag)),c[0])
  F=V=None
 if cs:_k4fin(g,cs,bmp,sm,o)
 _ssort([((q[0]&0x7fffffff)<<1)|(q[0]>>31)for q in K4_Q],K4_Q,o);pr=[]
 for i in range(0,len(K4_Q),2):
  k0,cs0,B0,sm0=K4_Q[i];k1,cs1,B1,sm1=K4_Q[i+1];assert(k0&0x7fffffff)==(k1&0x7fffffff)and not(k0>>31)and(k1>>31)and B0==B1,'lo31'
  pr.append((k0&0x7fffffff,cs0,cs1,B0,sm0,sm1));o.o+=32
 K4_Q[:]=pr
_k4build(_k4c)
assert len(K4_Q)==K4_NG and sum(len(g[1])+len(g[2])for g in K4_Q)==K4_NC and sum(len(g[3])for g in K4_Q)==K4_NB,'k4 list'
K4_SETUP=_k4c.o;K4_T10=s0(BW[10]+K4_DL[10]&M)-s0(BW[10])&M;_KCC={}
def h4ok(a2,a3):c=_k4class(a3);return int(MAJ(BA[8],a3,a2)-CH(BE[12],c['E11'],a2+c['t16']&M)&M==FIB and inF(c['C17K']-s1(BW[15])-c['t16']-a2&M,K4_DL[10],K4_T10)and not(a2+c['t16']^c['E11'])>>30&1)
class _L:
 __slots__=('v',)
 def __init__(s,v):s.v=v
_LZ,_LO=_L(0),_L(1)
class K4BS:
 def __init__(s,m):s.m=m
 lit=lambda s,v:[_LO if v>>i&1 else _LZ for i in range(32)];bcast=lambda s,v:[ONES if v>>i&1 else 0 for i in range(32)]
 N=lambda s,a:(_LO if a.v==0 else _LZ)if isinstance(a,_L)else a^ONES
 X=lambda s,a,b:(b if a.v==0 else s.N(b))if isinstance(a,_L)else(a if b.v==0 else s.N(a))if isinstance(b,_L)else a^b
 A=lambda s,a,b:(_LZ if a.v==0 else b)if isinstance(a,_L)else(_LZ if b.v==0 else a)if isinstance(b,_L)else a&b
 R=lambda s,a,b:(b if a.v==0 else _LO)if isinstance(a,_L)else(a if b.v==0 else _LO)if isinstance(b,_L)else a|b
 def _as(s,A,B,sb):
  c=_LO if sb else _LZ;O=[_LZ]*32
  for i in range(32):b=s.N(B[i])if sb else B[i];t=s.X(A[i],b);O[i]=s.X(t,c);c=s.R(s.A(A[i],b),s.A(t,c))if i<31 else _LZ
  return O
 add=lambda s,A,B:s._as(A,B,0);sub=lambda s,A,B:s._as(A,B,1)
 s0p=lambda s,A:[s.X(s.X(A[(i+7)&31],A[(i+18)&31]),A[i+3]if i<29 else _LZ)for i in range(32)]
def _k4ind():
 f=_k4ind.__dict__
 if'X'not in f:
  X=f['X']=[];o=_K4C()
  for k,cs0,_,_,_,_ in K4_Q[::K4_IND]:
   C=[_k4class(cs0[0])];F,V=_k4fe(C,o)
   for l,c in enumerate(C):
    G=[];z=n=M;e=[v for ix,v in enumerate(_k4lf(F,V,l,32,o))if not ix&15]
    for i in range(0,len(e),256):
     W=_k4new(None)
     for j,v in enumerate(e[i:i+256]):_k4acc(W,j,v,None)
     P_=_k4tr(W,None);r=len(e[i:i+256]);R_=(1<<r)-1;zb=ob=M
     for b in range(32):
      if P_[b]&R_:zb&=~(1<<b)
      if P_[b]&R_!=R_:ob&=~(1<<b)
     G.append((P_,r,zb,ob));z&=zb;n&=ob
     if len(G)==28:X.append((c,G));G=[]
    if G:X.append((c,G))
    _KCC[c['a3']]=z,n
 return f['X']
k4_x=lambda pl,j:sum((pl[b]>>j&1)<<b for b in range(32))
def k4_eval(s,a0,a1,u):
 s.cap('g11');t0=s.m.o;s.k4q(a0,u);s.k4o+=s.m.o-t0
 if s.ck or s.ms:
  m=s.m;o=m.o;cc=list(m.c);zz=list(m.z);z=dict(s.st)
  if s.ck and s.st['f9']<2:
   _gc=s.gcap;s.gcap=None
   for g in K4_Q:
    for ix,kv in((4,g[0]),(5,g[0]|0x80000000)):n=s.st.get('k4_w17a',0);s.k4q(a0,u,(kv,expand(k4_words(s.cv,a0,a1,*g[ix]),18)[17]));assert s.st.get('k4_w17a',0)>n,'k4 plant'
   s.st=z;s.gcap=_gc
  s.__dict__.setdefault('k4D',[]).append((a0,u));m.o=o;m.c=cc;m.z=zz
def _k4_hit(s,m,cv,a0,a1,w,tg,T,cs,y,h,rv):
 jn,b1=m.jn32,m.b1
 while m.jnz(h):
  s.cap('g13');lo,j=s._fl(h);h=m.x(h,lo);x=0;m.mv()
  for b in range(32):x=m.r32(x,m.sl32(m.ne(m.a(y[b],lo),0),b))
  if s.st is not None:s.st['k4s']=s.st.get('k4s',0)+1
  if s.ck:assert s0(x)==x+rv&M
  x=s32(m,x,w);w9=s32(m,s.C9,a1);ncs=len(cs)
  for ci in range(ncs):
   s.cap('g14');m.lm(1);a3=cs[ci];m.l8(ci,ncs);W=_mkw(m,cv,a0,a1,x,a3,s.kA,s.kE,s.kW)
   if jn(W[9],w9)or jn(_me18(m,W),tg)or not _miF(m,W[10],K4_DL[10],K4_T10):continue
   if s.st is not None:s.st['k4_w17a']=s.st.get('k4_w17a',0)+1
   if T:break
   for bi2 in range(ncs):
    s.cap('g15');m.lm(1);b=cs[bi2];m.l8(bi2,ncs);W1=_mkw(m,cv,a0,a1,x,b,s.kA,s.kE,s.kW)
    if jn(W1[9],w9)or jn(_me18(m,W1),W17PUB)or not _miF(m,W1[8],D8,T8):continue
    if s.st is not None:s.st['k4_w17']=s.st.get('k4_w17',0)+1
    W2=_mk2(m,W1,s.kW2);h1=compress(cv,W1);h2=compress(cv,W2);m.ch(2);neq=0;eqh=1
    for q in range(16):neq=b1(neq|m.ne32(W1[q],W2[q]))
    for q in range(8):eqh=b1(eqh&m.eq32(h1[q],h2[q]))
    if m.bb(neq&eqh):
     for p_ in 0,1:
      w1=w2=0
      for q in range(8):w1=m.r(w1,m.sl(W1[8*p_+q],32*(7-q)));w2=m.r(w2,m.sl(W2[8*p_+q],32*(7-q)))
      m.st(s.out_buf,2+p_,w1);m.st(s.out_buf,4+p_,m.ld(s.out_buf,p_));m.st(s.out_buf,6+p_,w2)
     s.success=1;m.mv()
     if s.st is not None:s.st['collisions']=s.st.get('collisions',0)+1
     return 1
   break
 return 0
def _k4_bk(s,m,cv,a0,a1,w,tg,T,cs0,cs1,B,b0,K_,r):
 mx,ma,mr,mn,ld=m.x,m.a,m.r,m.n,m.ld;Ys=s.kY;m.lm(2*K_);Ps=tuple(B[b0+q][0]for q in range(K_));nms=tuple(B[b0+q][2]for q in range(K_));cs=[0]*K_;acs=[0]*K_;ws=w;rK=range(K_)
 for i in range(18):
  inv=m.br(ws&1);ws=m.sr32(ws,1)
  for q in rK:
   p=ld(Ps[q],i)
   if i==0:Ys[q][0]=mn(p)if inv else p;cs[q]=p if inv else 0
   else:
    c=cs[q];Ys[q][i]=mn(mx(p,c))if inv else mx(p,c)
    if i<17:cs[q]=mr(p,c)if inv else ma(p,c)
 rs=r;al=1;vs=[0]*K_
 for i in range(31):
  inv=m.br(rs&1);rs=m.sr32(rs,1)
  for q in rK:
   yq=Ys[q][i]
   if i==0:vs[q]=mn(yq)if inv else yq;cs[q]=yq if inv else 0
   else:c=cs[q];vs[q]=mn(mx(yq,c))if inv else mx(yq,c);cs[q]=mr(yq,c)if inv else ma(yq,c)
  i7=(i+7)&31;i3=(i+3)&31;i18=(i+18)&31
  if i<14:
   for q in rK:Ys[q][i18]=mx(mx(vs[q],Ys[q][i7]),Ys[q][i3])
  else:
   for q in rK:
    e=mx(Ys[q][i7],Ys[q][i18])
    if i<29:e=mx(e,Ys[q][i3])
    e=mx(vs[q],e);acs[q]=e if i==14 else mr(acs[q],e)
   if not T and i in(23,25,27):
    mk=ma(mn(acs[0]),nms[0])
    for q in range(1,K_):mk=mr(mk,ma(mn(acs[q]),nms[q]))
    if not m.jnz(mk):al=0;break
 if s.st is not None:s.st['k4q']=s.st.get('k4q',0)+2*sum(B[b0+q][1]for q in rK)
 if al:
  r31=m.bc1(rs&1)
  for q in rK:
   Yb=Ys[q];el=mx(mx(mx(Yb[31],r31),cs[q]),mx(Yb[6],Yb[17]))
   h0=ma(mn(mr(acs[q],el)),nms[q]);h1=ma(mn(mr(acs[q],mn(el))),nms[q])
   if(not T or not(T[0]>>31))and _k4_hit(s,m,cv,a0,a1,w,tg,T,cs0,Yb,h0,r):return 1
   if(not T or(T[0]>>31))and _k4_hit(s,m,cv,a0,a1,w,tg,T,cs1,Yb,h1,r^0x80000000):return 1
 return 0
def k4q(s,a0,u,T=None):
 m=s.m;cv=s.cv;a0,a1,u,w=s.k4x((a0,u));tg=T[1]if T else W17PUB
 for gi in range(K4_NG):
  m.lm(2);kd,cs0,cs1,B,_,_=K4_Q[gi]
  if T and(T[0]&0x7fffffff)!=kd:continue
  m.l8(gi,K4_NG);r=s32(m,s32(m,a32(m,kd,tg),u),w);nb=len(B);b0=0
  while not m.jg16(m.ad16(b0,3),nb):
   if _k4_bk(s,m,cv,a0,a1,w,tg,T,cs0,cs1,B,b0,4,r):return
   b0=m.ad16(b0,4)
  while not m.jg16(b0,nb):
   if _k4_bk(s,m,cv,a0,a1,w,tg,T,cs0,cs1,B,b0,1,r):return
   b0=m.ad16(b0,1)
def k4x(s,q):
 m=s.m;cv=s.cv;a0,u=q;a1=a32(m,a32(m,ms0(m,u),a0),s.CA1);e1=s32(m,s32(m,a32(m,cv[2],a1),mS0(m,a0)),mMAJ(m,a0,cv[0],cv[1]));e0=a32(m,a0,s.c[1])
 return a0,a1,u,s32(m,s32(m,s32(m,s32(m,s32(m,s32(m,0,mS0(m,a1)),mMAJ(m,a1,a0,cv[0])),cv[5]),mS1(m,e1)),mCH(m,e1,e0,cv[4])),K[2])
def k4f(s,ks):
 for C,G in _k4ind():
  for q in ks:s.k4p(*s.k4x(q),C,G)
def k4p(s,a0,a1,u,w2b,C,G):
 ib=getattr(s,'k4_ib',0)
 if not ib:return
 B=K4BS(s.m);L_,bc,sb,ad,X,A,R,N=B.lit,B.bcast,B.sub,B.add,B.X,B.A,B.R,B.N;a3=C['a3']
 P0=sb(L_(C['CW8']),sb(bc(a0+BA[8]&M),L_(C['S0a3'])));P1=ad(bc(a1),L_(C['CE5B']))
 L8,La,Po,Pa=L_(BA[8]),L_(a3),bc(a3|a1),bc(a3&a1);zz,oo=_KCC[a3]
 for pl,nl,zb,ob in G:
  zc,oc=zz|zb,oo|ob;Xp=[_LO if oc>>i&1 else _LZ if zc>>i&1 else pl[i]for i in range(32)];E10=ad(Xp,L_(C['t16']))
  MJ=[R(A(Xp[i],Po[i]),Pa[i])for i in range(32)];M2=[R(A(L8[i],La[i]),A(Xp[i],R(L8[i],La[i])))for i in range(32)]
  W8=sb(ad(P0,MJ),[E10[i]if C['E11']>>i&1 else sb(P1,M2)[i]for i in range(32)])
  WD=list(W8);WD[30]=N(W8[30]);WD[31]=X(W8[31],W8[30]);Sb=B.s0p(W8);Sa=list(Sb)
  for i in 12,13,23,24,27,28:Sa[i]=X(X(WD[(i+7)&31],WD[(i+18)&31]),WD[i+3])
  Sb=ad(Sb,L_(T8));a8=_LZ
  for i in range(32):a8=R(a8,X(Sa[i],Sb[i]))
  F=(1<<nl)-1;q=~(a8&F if not isinstance(a8,_L)else F*a8.v)&F
  while q:
   j=_ctz256(q&-q);q&=q-1;x=k4_x(pl,j);c=C['C17K']-x-C['t16']&M;y=x,c;R_=s.__dict__.setdefault('k4i',{}).setdefault((a0,u),[0,set(),0,set()]);R_[0]+=1;R_[1].add(y)
   if((c+s0(x+w2b&M)+u&M)*2654435761&M)>>32-ib==0:R_[2]+=1;R_[3].add(y)
def k4d(s,a0,u):
 m=s.m;t0=m.o;s.cap('g12');k=m.r64(m.sl64(a0,32),u);h=m.a16(m.x32(m.x32(a0,u),m.sr32(a0,11))&M16,2047)
 for st in range(2048):
  if m.je16(m.a16(st,63),63):s.cap('g12')
  m.l16(st,2048);bi=m.sr16(h,8);bp=h&255;bw=m.ld(s.kb,bi)
  if m.jz16(m.g1(bw,bp)):
   if m.jg16(s.k4_cnt,P.K4_MAX):s.k4o+=m.o-t0;return 0
   wi=m.sr16(h,2);m.st(s.kt,wi,m.p64(m.ld(s.kt,wi),h&3,k))
   m.st(s.kb,bi,m.r(bw,m.oh(bp)));s.k4_cnt=m.ad16(s.k4_cnt,1);s.k4o+=m.o-t0;return 1
  if m.br(m.eq64(m.g64(m.ld(s.kt,m.sr16(h,2)),h&3),k)):s.k4o+=m.o-t0;return 0
  h=m.a16(m.ad16(h,1),2047)
 s.k4o+=m.o-t0;return 0
Attack.k4_eval=k4_eval;Attack.k4q=k4q;Attack.k4x=k4x;Attack.k4d=k4d;Attack.k4f=k4f;Attack.k4p=k4p
GR_SLACK=(45000,25000,25000,900,600,1500,900,1000,1000,500,500,500,2100,1200,1200,500,1300,1000,500,500,600,5700,500,500,10500,21000,1700,10500,500,21000,11000,2500,1000,2000,1000,15000,500,21000,40,2500,2500,2900,500,1300,500,1300,500,900,500,2500,500,500,900,900)
GCAP_WIN=(228000000,134360000,68000000,1430000,560000,2910000,1430000,2290000,2300000,220000,235000,225000,4140000,830000,480000,85000,4000000,1790000,130000,325000,13960000,12180000,16000,220000,990000,21300000,1770000,8230000,550000,20820000,25290000,3630000,1510000,2360000,1330000,69480000,4900,19800000,4240,7580000,6500000,6750000,220000,2560000,2130000,4650000,1270000,4050000,1600000,7050000,2130000,1270000,3320000,3320000)
K4_EN_F9_LB=7243190.0;Y_LB=1172.69;PTAIL_EXP=74.5464;K4_DIV=1.0-0.0140;BW_CONST=6992938269855800490709
def k4_budget():
 S=1<<64;t=S;a=0
 for k in range(1,70):t=(t*39+99)//100;a+=(t+k-1)//k
 lm=((a+(1<<24)+1)*1000+985)//986;l2=sum(((1<<64-k)+k-1)//k for k in range(1,65))+2;u=(5464*l2+9999)//10000;t=e=S
 for k in range(1,25):d=k<<64;t=(t*u+d-1)//d;e+=t
 p=((lm*(e+1)+S-1)>>64)*100<<106;D=117269*7243190<<64;bw=(p+D-1)//D
 return bw,bw*(sum(c*g for c,g in zip(GCAP_WIN,GCAPS))+6040095*1532+64*183+1274+31+1021+2*1532)
assert K4_HD==0 and 32*(P.TAB_W+P.QCAP//4+1+18*K4_NB)+300000<=2**20,'k4 mem'
def _xd(w):
 w[1]=W17PUB-s1(w[15])-w[10]-s0(w[2])&M;w[0]=G16-s1(w[14])-w[9]-s0(w[1])&M;c=invert_downward(BA[14:20],BE[14:20],w)[0];A,E,_=traj(c,w,21);B,F,_=traj(c,k4_second(w),21)
 d2=A[22]^B[22];e2=E[22]^F[22]==BE[22]^CE[22];return int(d2==BA[22]^CA[22]and e2)+2*int(d2 in(0x40000000,0xc0000000)and e2 and A[23]^B[23]==BA[23]^CA[23]and E[23]^F[23]==BE[23]^CE[23])
GEN_EXPERIMENTS="r39-transplant-claw","r39k4-window-small"
def _e1(i,sd):
 if i==0:
  adv=verify_advice_construction();assert tuple(adv.values())==(2,1,1944,1,256,1,422)
  tr=random.Random(1);tc=consts([tr.getrandbits(32)for _ in range(8)]);sc=_mps(Mach(),tc);bm=Mach()
  R1,Ro,e1,u1=([[[0]*32 for _ in range(NBANK)]for _ in range(4)]);n1=[0]*NBANK;xs=[[tr.getrandbits(32)for _ in range(256)]for _ in range(NBANK)]
  for b in range(NBANK):
   for j in range(32):R1[b][j]=sum(((xs[b][l]>>j)&1)<<l for l in range(256))
  static_step_B(R1,Ro,n1,sc,e1,u1,tuple([0]*NBANK for _ in range(12)),bm,NBANK);assert(bm.o,bm.gates(),bm.c[:3],bm.z[0],bm.c[37])==(14145,3433276,[7424,3328,1600],1456,177)
  for b in range(NBANK):
   for l in range(256):assert sum(((Ro[b][j]>>l)&1)<<j for j in range(32))==fstep(xs[b][l],tc)
  sr0,sr1=tr.getrandbits(256),tr.getrandbits(256);pk8=lambda W,p:sum(W[8*p+q]<<32*(7-q)for q in range(8))
  ob=[sr0,sr1,pk8(MP_PUB,0),pk8(MP_PUB,1),sr0,sr1,pk8(M_PUB,0),pk8(M_PUB,1)]
  b1,b2=(bytes.fromhex("".join("%064x"%ob[k+j]for j in range(4)))for k in(0,4));u32=lambda b:[int.from_bytes(b[4*k:4*k+4],"big")for k in range(16)]
  assert len(b1)==len(b2)==128 and b1[:64]==b2[:64]and b1!=b2 and u32(b1[64:])==list(MP_PUB)and u32(b2[64:])==list(M_PUB)and compress(CV_PUB,u32(b1[64:]))==compress(CV_PUB,u32(b2[64:]))
  Q=[g[ix]for g in K4_Q for ix in(4,5)];W=[k4_words(CV_PUB,BA[4],BA[5],*q)for q in Q];A0,E0,_=traj(CV_PUB,MP_PUB,16);A1,E1,_=traj(CV_PUB,M_PUB,16);T=[]
  for w in W:a,e,_=traj(CV_PUB,w,16);b,f,_=traj(CV_PUB,k4_second(w),16);T.append(int(all(a[r]^b[r]==A0[r]^A1[r]and e[r]^f[r]==E0[r]^E1[r]for r in range(20))and a[8:20]==A0[8:20]and e[12:20]==E0[12:20]))
  ks="sfs_collision advice_w16_is_g advice_w17 fibre fibre_shift groups classes sample_valid sample_w9_shifted sample_w16_one_value sample_trail g16_fibre_size g17_fibre_size fibre_dfs_ops advice_slice_hits static_step_ok".split()
  vs=(int(compress(CV_PUB,MP_PUB)==compress(CV_PUB,M_PUB)and MP_PUB!=M_PUB),int(expand(MP_PUB)[16]==G16),int(expand(MP_PUB)[17]==W17PUB),FIB,K4_HD,len(Q),sum(len(g[1])+len(g[2])for g in K4_Q),sum(h4ok(*q)for q in Q),sum(w[9]==BW[9]+K4_HD&M for w in W),len({expand(w)[16]for w in W}),sum(T),adv["g16_fibre_size"],adv["g17_fibre_size"],adv["fibre_dfs_ops"],adv["advice_slice_hits"],1)
  assert vs==(1,1,1,9246644,0,68,512,68,68,1,68,2,1,1944,1,1);return dict(zip(ks,vs))
 rnd=random.Random(sd);cv=[rnd.getrandbits(32)for _ in range(8)];a0=rnd.getrandbits(32)&~1;u=rnd.getrandbits(32)|1;c=consts(cv)
 a1=recover_a1(cv,a0,u);g=K4_Q[sd%K4_NG];W=k4_words(cv,a0,a1,*g[4+(sd>>8&1)]);A1,E1,_=traj(cv,W);A2,E2,_=traj(cv,k4_second(W))
 assert A1[8:20]==BA[8:20]and E1[12:20]==BE[12:20]and A2[8:20]==CA[8:20]and E2[12:20]==CE[12:20]and W[1]==u and expand(W)[16]-G16&M==fstep(u,c)-fstep(a0,c)&M
 out={"transplant_ok":1,"w1_is_u":1,"w16_identity":1}
 if i==1:out.update(verify_advice_construction())
 return out
def _k4e(i,sd):
 if i>3:return None
 wn=1<<21 if i==0 else 1<<20;tc=P.T_CV if i==0 else 128;A=Attack(win=wn,seed=sd,check=(i==0),k4=True,gcap=GCAP_WIN,t_cv=tc);A.k4_ib=7;A.run_window();st=A.st;assert all(A.m.c[j]<=GCAP_WIN[j]for j in range(NCAT))
 if i==1:
  gm=tuple(0 if A.m.c[j]==0 else max(GR_SLACK[j]+100,A.m.c[j]//2)for j in range(NCAT))
  C=Attack(win=wn,seed=sd,k4=True,check=False,gcap=gm,t_cv=tc);C.run_window();assert all(C.m.c[j]<=gm[j]for j in range(NCAT)),'gcap_mid'
 A.k4f(getattr(A,'k4D',[]));I=[(len(r[1]),len(r[3]))for r in getattr(A,'k4i',{}).values()]
 v=sum(d for d,k in I),sum(k for d,k in I),round(sum((k-d/128)**2/(d/128*127/128)for d,k in I),4),len(I)
 R=_k4e.__dict__.setdefault('R',[]);R+=[v];d,q,x,nc=[sum(e[j]for e in R)for j in range(4)]
 if len(R)==4 and d>0:assert(q-d/128)**2<10.83*d/128,'k4 diag'
 if i!=1:
  kw=k4_words;c=K4_Q[sd%K4_NG][1];o=_K4C();F,V=_k4fe([_k4class(a)for a in c],o);D=[(c[l],*_k4dp(F,V,l,o))for l in range(len(c))];tot=sum(d[1]for d in D)
  r=random.Random(sd);g=r.getrandbits;C=A.cv;X=_k4e.__dict__.setdefault('X',[0]*3);x=X[:]
  for a0,u in getattr(A,'k4D',[]):
   a1=recover_a1(C,a0,u)
   for _ in range(1000):
    w=kw(C,a0,a1,*_k4dr(D,r.randrange(tot)))
    if inF(w[8],D8,T8):
     X[0]+=1;X[1]+=_xd(w)&1
     while 1:
      a2,a3=_k4dr(D,r.randrange(tot));W9=W8=1
      while not inF(W9,D9,T9):W9=g(32)
      while not inF(W8,D8,T8):W8=g(32)
      b1=kw(C,0,0,a2,a3)[9]-W9&M;k=kw(C,0,b1,a2,a3)[8];W8^=k-W8&1;y=kw(C,k-W8&M,b1,a2,a3)
      if y[1]&1:break
     X[2]+=_xd(y)&1
  if i==3 and X[0]>0:assert(X[1]-X[2])**2<=4.5*X[0]
 ks="distinct_claws passed_f9 k4_lanes k4_surv k4_w17 k4_ops ops gates k4_setup ind_D ind_K ind_x2 ind_claws".split()
 vs=(st["claws_distinct"],st["f9"],st.get("k4q",0),st.get("k4s",0),st.get("k4_w17",0),A.k4o,A.m.o,A.m.gates(),K4_SETUP,*v)
 return{**dict(zip(ks,vs)),**({"gcap_mid_ok":1}if i==1 else{"xr_n":X[0]-x[0],"xr18":X[1]-x[1],"xv18":X[2]-x[2]})}
def serve():
 import json
 req=json.load(sys.stdin);eid=req["experiment_id"]
 if eid[:9]=="r39-mate-":return exec(open(__file__).read().split("'"*3)[1],{"L":sys.modules[__name__],"Q_":req})
 if eid not in GEN_EXPERIMENTS:raise SystemExit("unknown experiment id")
 fn=_h8 if eid==GEN_EXPERIMENTS[0]else _k4e;rows=[]
 for t in req["trials"]:
  obs=fn(t["trial"],int(t["seed"][:16],16));row={"trial":t["trial"],"message_a_hex":None,"message_b_hex":None}
  if obs:row["observations"]=obs
  rows.append(row)
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":"))+"\n")
def main():
 a=sys.argv[1:]
 if"--attack"in a:
  seed=int(a[a.index("--seed")+1])if"--seed"in a else None;w=0;BW_=BW_CONST;A=Attack(win=P.WIN,seed=seed,check=False,k4=True,gcap=GCAP_WIN,measure=False)
  while w<BW_:
   A.run_window();w+=1
   if A.success:print("collision","".join("%064x"%A.out_buf[j]for j in range(4)),"".join("%064x"%A.out_buf[4+j]for j in range(4)),flush=True);return
  print("no collision %d %d"%(w,BW_),flush=True);sys.exit(1)
 serve()
H8T=(2,3)
def _h8w(sd):
 A=Attack(win=1<<21,seed=sd,k4=True,gcap=GCAP_WIN,measure=True,t_cv=P.T_CV);A.run_window();assert all(A.m.c[j]<=GCAP_WIN[j]for j in range(NCAT))
 return A.st['f9'],A.m.o,A.m.gates()
def _h8(i,sd):
 o=_e1(i,sd)
 if i in H8T:f9,op,gt=_h8w(sd);o.update({'h8_F':f9,'h8_ops':op,'h8_gates':gt})
 return o
r'''import json,random,math,struct,zlib,base64
M,K,NR=L.M,L.K,39;CV,MX,DL,MY=list(L.CV_PUB),list(L.MP_PUB),list(L.K4_DL),list(L.M_PUB)
S0,S1,s0,s1,CH,MJ,KW,TJ,DR=L.S0,L.S1,L.s0,L.s1,L.CH,L.MAJ,L.k4_words,L.traj,L._k4dr
PIN={16:0x9776869e,17:0x771adf7e};T8,T9,M8,M9=0x087ff000,0x03010000,0xCC19E60C,0xF9983C0F
LIN=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0))
class Sw:
 def __init__(w,n):w.L=n;f=lambda x:int.from_bytes(x.to_bytes(8,"little")*n,"little");w.m=f(M);w.o=f(1)
 bc=lambda w,c:(c&M)*w.o;rnd=lambda w,r:r.getrandbits(64*w.L)&w.m;get=lambda w,x,i:x>>64*i&M
 S1=lambda w,e:((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))&w.m;S0=lambda w,a:((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))&w.m
 s1=lambda w,u:((u>>17|u<<15)^(u>>19|u<<13)^(u>>10))&w.m;s0=lambda w,v:((v>>7|v<<25)^(v>>18|v<<14)^(v>>3))&w.m
 neg=lambda w,z:((z&w.m)^w.m)+w.o
 def zero(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:lo=f&-f;o.append((lo.bit_length()-1)>>6);f^=lo
  return o
EQ=(0,0,0);BCA={18:(0x40000000,0x40000000,0x40000000)}
BCE={18:(0x80839d01,0x20000,0),19:(0x80020,0x80000,0x80020),20:(0x3010000,0x3010000,0x3010000),22:(0x40000000,0x40000000,0x40000000),23:(0x40000000,0,0)}
C0={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)};C1={**C0,18:(2048,8)};C4={**C1,19:(2048,16),20:(2048,16)}
CS=(("C0",{},{},1,640,C0,360),("C1",{18:(0xc0000000,0x80000000,0xc0000000)},{},0,80,C1,16),("C2",{},{20:(0x7010000,0x5010000,0x7010000)},1,80,C0,16),("C3",{},{22:(0xc0000000,0x80000000,0xc0000000),23:(0xc0000000,0,0)},1,80,C0,16),("C4",{},{18:(0x80829d01,0x20000,0),20:(0x3030000,0x3020000,0x3030000)},0,80,C4,16))
CARS=[]
for nm,ao,eo,ul,np_,cf,nb in CS:
 ca={**BCA,**ao};ce={**BCE,**eo};cr={t:ca.get(t,EQ)for t in range(18,24)};er={t:ce.get(t,EQ)for t in range(18,24)}
 CARS.append((nm,cr,er,{t:bin(er[t][0]).count("1")for t in er},ul,np_,cf,nb,(cr[18][2],er[20][2],er[22][2])))
for i in range(5):
 for j in range(i+1,5):assert CARS[i][8]!=CARS[j][8],'disjoint'
def dok(c,D):
 m,v,d=c;cs=1
 for b in range(32):
  ns=0;db=D>>b&1
  for ci in 0,1:
   if cs>>ci&1:
    for xb in 0,1:
     if(m>>b&1 and xb!=(v>>b&1))or db^ci!=(d>>b&1):continue
     ns|=1<<((xb&db)|(xb&ci)|(db&ci))
  cs=ns
  if not cs:return 0
 return 1
class St:pass
def _cp(s):n=St();n.xa,n.xe,n.xw,n.ya,n.ye,n.yw=s.xa[:],s.xe[:],s.xw[:],s.ya[:],s.ye[:],s.yw[:];return n
wd=lambda s,u:s1(s.yw[u-2])-s1(s.xw[u-2])+s.yw[u-7]-s.xw[u-7]+DL[u-16]+s0(s.yw[u-15])-s0(s.xw[u-15])
_rc=lambda a,e,i,a1,e1:(a[i-4]+e[i-4]+S1(e1)+CH(e1,e[i-2],e[i-3]),-a[i-4]+S0(a1)+MJ(a1,a[i-2],a[i-3]))
def cn(s,t):
 i=t+4;rx,cx=_rc(s.xa,s.xe,i,s.xa[i-1],s.xe[i-1]);ry,cy=_rc(s.ya,s.ye,i,s.ya[i-1],s.ye[i-1])
 d=wd(s,t);de=ry-rx+d;return cx&M,rx+K[t]&M,de&M,de+cy-cx&M,d&M,cy&M
def sr_(s,t,ex):
 cx,rx,de,da,d,cy=cn(s,t);i=t+4;s.xe[i]=ex;s.xw[t]=ex-rx&M;s.xa[i]=ex+cx&M;s.ye[i]=ex+de&M;s.yw[t]=s.xw[t]+d&M;s.ya[i]=s.ye[i]+cy&M
cok=lambda c,x,y:(x&c[0])==c[1]and(x^y)==c[2]
def ro(s,t,xw,ex,ax,yw,ye,ay,cr,er,ul):
 if not(cok(cr[t],ax,ay)and cok(er[t],ex,ye)and cok(EQ,xw,yw)):return 0
 if t!=18 or not ul:return 1
 for k1,r1,b1,k2,r2,b2,df in LIN:
  v1=(ax if k1==0 else ex)if r1==18 else(s.xa if k1==0 else s.xe)[r1+4];v2=(ax if k2==0 else ex)if r2==18 else(s.xa if k2==0 else s.xe)[r2+4]
  if((v1>>b1)^(v2>>b2))&1!=df:return 0
 return 1
def l1(s,t,ex,ax,ye,ay,cr,er):
 i=t+5;d=wd(s,t+1)&M
 if d:return 0
 rx,cx=_rc(s.xa,s.xe,i,ax,ex);ry,cy=_rc(s.ya,s.ye,i,ay,ye);de=ry-rx+d
 return dok(cr[t+1],de+cy-cx&M)and dok(er[t+1],de&M)
def cands(s,t,nb,sw,rng,cr,er,ul):
 cx,rx,de,da,dw,cy=cn(s,t)
 if dw:return[]
 mA,vA,dA=cr[t];mE,vE,dE=er[t];nx=t<23;m=sw.m;xa,xe,ya,ye=s.xa,s.xe,s.ya,s.ye;i=t+4;bc=sw.bc;S0v,S1v=sw.S0,sw.S1
 DE,CX,DA,NM,VE,DEc,MA,VA,DAc=(bc(z)for z in(de,cx,da,~mE,vE,dE,mA,vA,dA))
 if nx:CD,CN,xe1,xe2,ye1,ye2,xa1,xa2,ya1,ya2=(bc(z)for z in(ya[i-3]+ye[i-3]-xa[i-3]-xe[i-3]+wd(s,t+1),xa[i-3]-ya[i-3],xe[i-1],xe[i-2],ye[i-1],ye[i-2],xa[i-1],xa[i-2],ya[i-1],ya[i-2]))
 gd=[]
 for _ in range(nb):
  ex=(sw.rnd(rng)&NM)|VE;ey=ex+DE&m;ax=ex+CX&m;ay=ax+DA&m;bd=(ex^ey^DEc)|((ax&MA)^VA)|(ax^ay^DAc)
  if nx:du=(CD+S1v(ey)+(ye2^(ey&(ye1^ye2)))+sw.neg(S1v(ex)+(xe2^(ex&(xe1^xe2)))))&m;bd|=(du+S0v(ay)+((ay&(ya1|ya2))|(ya1&ya2))+sw.neg(S0v(ax)+((ax&(xa1|xa2))|(xa1&xa2)))+CN)&m
  gd+=[sw.get(ex,q)for q in sw.zero(bd)]
 o=[]
 for ex in gd:
  av=ex+cx&M;yv=ex+de&M;xv=ex-rx&M;wv=xv+dw&M;ayv=yv+cy&M
  if not ro(s,t,xv,ex,av,wv,yv,ayv,cr,er,ul)or(nx and not l1(s,t,ex,av,yv,ayv,cr,er)):continue
  if t<22 and(s1(wv)-s1(xv)+s.yw[t-5]-s.xw[t-5]+DL[t-14]+s0(s.yw[t-13])-s0(s.xw[t-13]))&M:continue
  o.append(ex)
 return o
def start():
 s=St();s.xa=[0]*43;s.xe=[0]*43;s.ya=[0]*43;s.ye=[0]*43;s.xw=MX[:]+[0]*23;s.yw=MY[:]+[0]*23
 for r in range(15,20):s.xa[r],s.xe[r],s.ya[r],s.ye[r]=L.BA[r],L.BE[r],L.CA[r],L.CE[r]
 for t in 16,17:sr_(s,t,PIN[t])
 return s
SW={}
def smc(car,rng):
 _,cr,er,nf,ul,NP,cf,_,_=car;P=[start()]*NP;ks=[];l2=0.0
 for t in range(18,24):
  L_,nb=cf[t];sw=SW.setdefault(L_,Sw(L_));pl=[]
  for pi,p in enumerate(P):
   for ex in cands(p,t,nb,sw,rng,cr,er,ul):pl.append(pi<<32|ex)
  ks.append(len(pl))
  if not pl:return None,ks,None
  l2+=math.log2(len(pl)/(NP*nb*L_))-nf[t];P2=[];u0=rng.random();st=len(pl)/NP
  for k in range(NP):e=pl[int((u0+k)*st)];s2=_cp(P[e>>32]);sr_(s2,t,e&M);P2.append(s2)
  P=P2
 return P,ks,l2
def mb(mk,i,T):
 o=[];sb=0
 while 1:
  if L.inF(sb,DL[i],T):o.append(sb)
  sb=sb-mk&mk
  if sb==0:return o
def fn(s,sw,x8,x9):
 m=sw.m;bc=sw.bc;S0v,S1v,s0v,s1v=sw.S0,sw.S1,sw.s0,sw.s1
 if not hasattr(sw,"kp"):sw.kp=(bc(DL[8]),bc(DL[9]),[bc(K[t])for t in range(NR)])
 k8,k9,kb=sw.kp;xw=[bc(v)for v in s.xw[:24]]+[0]*15;yw=[bc(v)for v in s.yw[:24]]+[0]*15;xw[8]=x8;xw[9]=x9;yw[8]=x8+k8&m;yw[9]=x9+k9&m
 a,b,c,d,e,f,g,h=[bc(v)for v in(s.xa[27],s.xa[26],s.xa[25],s.xa[24],s.xe[27],s.xe[26],s.xe[25],s.xe[24])]
 A,B,C,D,E,F,G,H=[bc(v)for v in(s.ya[27],s.ya[26],s.ya[25],s.ya[24],s.ye[27],s.ye[26],s.ye[25],s.ye[24])]
 def st(a,b,c,d,e,f,g,h,w,k):t1=h+S1v(e)+(g^(e&(f^g)))+k+w;t2=S0v(a)+((a&(b|c))|(b&c));return t1+t2&m,a,b,c,d+t1&m,e,f,g
 for t in range(24,NR):
  xw[t]=s1v(xw[t-2])+xw[t-7]+s0v(xw[t-15])+xw[t-16]&m;yw[t]=s1v(yw[t-2])+yw[t-7]+s0v(yw[t-15])+yw[t-16]&m;k=kb[t]
  a,b,c,d,e,f,g,h=st(a,b,c,d,e,f,g,h,xw[t],k);A,B,C,D,E,F,G,H=st(A,B,C,D,E,F,G,H,yw[t],k)
 return sw.zero((a^A)|(b^B)|(c^C)|(d^D)|(e^E)|(f^F)|(g^G)|(h^H))
def vf(s,w8,w9):
 xw=s.xw[:];xw[8]=w8;xw[9]=w9
 for t in range(23,15,-1):xw[t-16]=xw[t]-s1(xw[t-2])-xw[t-7]-s0(xw[t-15])&M
 w=xw[:16];cv,_,_=L.invert_downward(s.xa[16:20],s.xe[16:20],w,15)
 return L.compress(cv,w)==L.compress(cv,[a+b&M for a,b in zip(w,DL)]),cv,w
def ka():
 s=start();_,cr,er,_,ul,_,_,_,_=CARS[0]
 for t in range(18,24):
  sr_(s,t,L.BE[t+4])
  if not ro(s,t,s.xw[t],s.xe[t+4],s.xa[t+4],s.yw[t],s.ye[t+4],s.ya[t+4],cr,er,ul):return 0
 return int(fn(s,Sw(1),MX[8],MX[9])==[0]and vf(s,MX[8],MX[9])[0])
LF=2048;DA=[(L.BA[t+4]^L.CA[t+4],L.BE[t+4]^L.CE[t+4])for t in range(NR)]
z=zlib.decompress(base64.b85decode(b'c-rGX|AaB)16x>w{v&A?XI`#<a~M{cFgQ0bF>PaLy~V0{hoR^XldJ=O>k-D-Kg_FL7=5NNv@<ZjJH*Jnh2g&ggAM~jK?5@j14A1F!=VNSJ_ZIZ7-@8XK^02MFOOl`@`LBmfdp|E4$})_Wg?8;Z{X%|ab__5n!zIIAXn7K^ecc}D1m8u3nL!```s2M@eIa~2N;qa7)~{?K4W0iV_=MDV31~D5OIK#i4Pb&6(A%48Y?<!'));G=[int.from_bytes(z[i:i+3],'big')*4 for i in range(0,len(z),3)]
def fd_u(c,w):
 x=TJ(c,w,21);y=TJ(c,[p+q&M for p,q in zip(w,DL)],21)
 for t in range(20):
  da,de=x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4]
  if t==18:
   if da not in(0x40000000,0xc0000000)or de!=DA[18][1]:return t
  elif(da,de)!=DA[t]:return t
 return 20
def main(q):
 tr=q['trials'];assert sum(G)==103620408 and ka()==1;R=random.Random;g=R(tr[0]['seed']+'g');C=[];X=[]
 GQ=sorted((gk,cs)for lo,c0,c1,_,_,_ in L.K4_Q for gk,cs in((lo,c0),(lo|0x80000000,c1)))
 for _ in range(4):
  u=g.randrange(103620408);i=0
  while u>=G[i]:u-=G[i];i+=1
  c=GQ[i][1];o=L._K4C();F,V=L._k4fe([L._k4class(a)for a in c],o);D=[(c[l],*L._k4dp(F,V,l,o))for l in range(len(c))];tot=sum(d[1]for d in D);assert tot==G[i];C+=[c];X+=[(tot,D)]
 p8=mb(M8,8,T8);p9=mb(M9,9,T9);w=Sw(LF);n8=w.bc(~M8);n9=w.bc(~M9);pk=lambda v:int.from_bytes(struct.pack('<%dQ'%LF,*v),'little')
 th=tm=tf=t19=0;H=[];ps=0.0;v={}
 for ci,car in enumerate(CARS):
  nm,cr,er,nf,ul,NP,cf,nb,sg=car;P,ks,l2=smc(car,R(tr[0]['seed']+nm));assert P is not None,nm;r=R(tr[ci+1]['seed']);hc=0
  for b in range(nb):
   s=_cp(P[b%NP]);k=r.randrange(4);tot,D=X[k];a2,a3=DR(D,r.randrange(tot));vv=KW([0]*8,0,0,a2,a3)
   s.xw[10],s.xw[11]=vv[10],vv[11];s.yw[10],s.yw[11]=vv[10]+DL[10]&M,vv[11]+DL[11]&M
   x8=pk(r.choices(p8,k=LF))|(w.rnd(r)&n8);x9=pk(r.choices(p9,k=LF))|(w.rnd(r)&n9)
   for l in fn(s,w,x8,x9):
    ok,c,mw=vf(s,w.get(x8,l),w.get(x9,l));assert ok;Ax,Ex,_=TJ(c,mw,NR);Ay,Ey,_=TJ(c,[a+b_&M for a,b_ in zip(mw,DL)],NR)
    assert(Ax[22]^Ay[22],Ex[24]^Ey[24],Ex[26]^Ey[26])==sg and Ax[6:8]==[a2,a3]and KW(c,*Ax[4:8])==mw;hc+=1;th+=1;H+=[(c,Ax[4:8])]
    for b3 in C[k]:
     if b3!=a3 and L.h4ok(a2,b3):
      tm+=1;u=KW(c,*Ax[4:6],a2,b3)
      if L.inF(u[8],DL[8],T8):tf+=1;d=fd_u(c,u);assert d>17;t19+=d>19
  ps+=(hc/(nb*LF))*2.0**l2;v['h%d'%ci]=hc
  if ci==0:v['l2_0']=round(l2,5)
 assert t19==0;Z=[0]*4;T=sum(t for t,_ in X)
 for i,(c,A)in enumerate(H):
  for a in 0,1:
   r=R(tr[0]['seed']+'xc%d'%i+'AU'[a]);gb=r.getrandbits;u=[gb(32)for _ in c]if a else c
   for _ in range(16):
    z=r.randrange(T);j=0
    while z>=X[j][0]:z-=X[j][0];j+=1
    b2,b3=DR(X[j][1],z)
    while 1:
     W9=r.choice(p9)|gb(32)&~M9;a1=KW(c,0,0,b2,b3)[9]-W9&M;W8=r.choice(p8)|gb(32)&~M8;k8=KW(c,0,a1,b2,b3)[8];wm=KW(u,k8-(W8&~1|k8&1)&M,a1,b2,b3)
     if wm[1]&1:break
    d=L._xd(wm);Z[a]+=d&1;Z[a+2]+=d>>1
 assert Z[2]<=17;v.update(hits=th,mates=tm,mates_f8=tf,through19=t19,disjoint_ok=1,log2_psum=round(math.log2(ps),6),xc_n=16*len(H),xa18=Z[0],xa20=Z[2],xu20=Z[3])
 print(json.dumps({'schema_version':1,'trials':[{'trial':j,'message_a_hex':None,'message_b_hex':None,**({'observations':v}if j<1 else{})}for j in range(len(tr))]}))
main(Q_)
'''
if __name__=="__main__":
 main()
