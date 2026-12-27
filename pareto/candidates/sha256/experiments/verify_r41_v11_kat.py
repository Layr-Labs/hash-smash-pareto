"""Pure-Python stdlib literal 2-input Boolean gate KAT for R41 v11 (RFC 9861 TurboSHAKE128 74,624g + bool_eval_outer_r41 14,266g + 9*B_det inc17=31/inc26=49/inc27=51/inc29=55 + BitSlice-Unified v6 + Phase-2 r40_lo16=845/chk16_16b=511/or16_gate=16)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v11-integrated-kat";K40=0xA2BFE8A1;G=[0]
CG25_MASK_U4=0x40000200;CORE_DE18=0x7ffffe00;W13_BASE=0x8f387479
W13_G=(0x80,0x20801,0x440000,0x840801,0x40800204);PFX_W=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
RC12=(0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
RHO=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV1=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
EV_K=(0x0b4d133c+0x9f925b84+1,0x8aa5001a+0x9f925b84+1,0x8aa5001a+0x9f925b84+1,-(0xefbe4786+0x9f925b84),-(0xefbe4786+0x9f925b84+0x80000000),-(0xe49b69c1+0xfd0c39ad),-(0xe49b69c1+0xfd0c39ad+0xeeffe000),-0xc19bf174,-(0xc19bf174+0x09fe0000),-0x9bdc06a7,-(0x9bdc06a7+0x7eabbe80),-0x80deb1fe,-0x80deb1fe,0x81544180+0x20c810a2)
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def BA64(a,b):G[0]+=64;return a&b
def BX64(a,b):G[0]+=64;return a^b
rl64=lambda x,n:(((x<<n)|(x>>(64-n)))&M64) if n else x
BR=lambda bi,x,u:BX(bi,BA(x^1,BX(u,bi)))
BRK=lambda u,cs,eb,k:BO(BA(u,cs),BA(eb^1,k))
AD=lambda a,b,x,c:BO(BA(a,b),BA(x,c))
ADK=lambda a,cs,e,k:BO(BA(a,cs),BA(e,k))
def FA(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def INC(x,n):
 r=(x&1)^1;c=x&1
 for i in range(1,n-1):xi=(x>>i)&1;r|=BX(xi,c)<<i;c=BA(xi,c)
 return r|(BX((x>>(n-1))&1,c)<<(n-1))
def ADDN(a,b,n):
 r=BX(a&1,b&1);c=BA(a&1,b&1)
 for i in range(1,n-1):s,c=FA((a>>i)&1,(b>>i)&1,c);r|=s<<i
 return r|(BX(BX((a>>(n-1))&1,(b>>(n-1))&1),c)<<(n-1))
def SUB32(a,b):
 nb=(~b)&M;r=BX(a&1,b&1);c=BO(a&1,nb&1)
 for i in range(1,31):s,c=FA((a>>i)&1,(nb>>i)&1,c);r|=s<<i
 return r|(BX(BX((a>>31)&1,(nb>>31)&1),c)<<31)
def ADDK32(x,K):
 K&=M
 if K==0:return x
 tz=0
 while ((K>>tz)&1)==0:tz+=1
 if tz==31:return x^(1<<31)
 r=(x&((1<<tz)-1))|((((x>>tz)&1)^1)<<tz);c=(x>>tz)&1
 for i in range(tz+1,31):xi=(x>>i)&1;ki=(K>>i)&1;r|=(BX(xi,c)^ki)<<i;c=BO(xi,c) if ki else BA(xi,c)
 return r|((BX((x>>31)&1,c)^((K>>31)&1))<<31)
def ADDK16(x,K):
 r=(x&1)^1;c=x&1
 for i in range(1,15):xi=(x>>i)&1;ki=(K>>i)&1;r|=((BX(xi,c)^ki)<<i);c=BO(xi,c) if ki else BA(xi,c)
 return r|((BX((x>>15)&1,c)^((K>>15)&1))<<15)
def SIG(x,r0,r1,r2,n,sh):
 r=0
 for i in range(n):
  v=BX((x>>((i+r0)&31))&1,(x>>((i+r1)&31))&1)
  t=(x>>(i+r2))&1 if sh else (x>>((i+r2)&31))&1
  r|=BX(v,t)<<i
 return r
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
pk=lambda a:sum(v<<i for i,v in enumerate(a))
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def ts128_ref(k,ctr):
 A=[0]*25
 for i in range(4):A[i]=k[i]&M64;A[4+i]=ctr[i]&M64
 A[8]=0x1F;A[20]=1<<63
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
  D=[C[(x+4)%5]^rl64(C[(x+1)%5],1) for x in range(5)]
  B=[0]*25
  for i in range(25):B[PI[i]]=rl64(A[i]^D[i%5],RHO[i])
  for y in range(0,25,5):
   for x in range(5):A[y+x]=B[y+x]^(((~B[y+(x+1)%5])&M64)&B[y+(x+2)%5])
  A[0]^=RC12[r]
 return A[:21]
def ts128_r0_r1_lit(k,ctr):
 A=[0]*25
 for i in range(4):A[i]=k[i]&M64;A[4+i]=ctr[i]&M64
 A[8]=0x1F;A[20]=1<<63
 G[0]=0
 C=[BX64(A[0],A[5])^A[20],BX64(A[1],A[6]),BX64(A[2],A[7]),A[3]^A[8],A[4]]
 D=[BX64(C[(x+4)%5],rl64(C[(x+1)%5],1)) for x in range(5)]
 B=[0]*25
 for i in range(25):B[PI[i]]=rl64(BX64(A[i],D[i%5]) if i<8 else (A[i]^D[i%5]),RHO[i])
 for y in range(0,25,5):
  for x in range(5):A[y+x]=BX64(B[y+x],BA64((~B[y+(x+1)%5])&M64,B[y+(x+2)%5]))
 A[0]^=RC12[0];gr0=G[0]
 G[0]=0
 C=[BX64(BX64(BX64(BX64(A[x],A[x+5]),A[x+10]),A[x+15]),A[x+20]) for x in range(5)]
 D=[BX64(C[(x+4)%5],rl64(C[(x+1)%5],1)) for x in range(5)]
 B=[0]*25
 for i in range(25):B[PI[i]]=rl64(BX64(A[i],D[i%5]),RHO[i])
 for y in range(0,25,5):
  for x in range(5):A[y+x]=BX64(B[y+x],BA64((~B[y+(x+1)%5])&M64,B[y+(x+2)%5]))
 A[0]^=RC12[1];gr1=G[0]
 return gr0,gr1,A
def pre15(o,cs,w,b,du=0):
 v=[(y>>b)&1 for y in o];c=[(cs>>i)&1 for i in range(6)];x=[BX(v[i],c[i]) for i in range(6)]
 nL,nR,axL,axR,al,ar,el,er=v[6],v[7],v[10],v[11],v[12],v[13],v[14],v[15];xh=pk(x)<<24
 if not du:
  u=(w>>b)&1;eL,eR,aL,aR=BX(x[0],u),BX(x[1],u),BX(x[2],u),BX(x[3],u);a0,a1=BA(nL,eL),BA(nR,eR)
  return pk([a0,a1,BX(x[4],a0),BX(x[5],a1),BA(axL,aL),BA(axR,aR),BA(ar,aR),BX(ar,aR),BA(al,aL),BX(al,aL),BA(er,eR),BA(el,eL)])|xh
 a0,a1=BA(nL,x[0]),BA(nR,x[1]);b0,b1=BX(x[4],a0),BX(x[5],a1);c0,c1=BA(axL,x[2]),BA(axR,x[3]);mR,mL=BX(ar,x[3]),BX(al,x[2])
 p0=pk([a0,a1,b0,b1,c0,c1,BA(ar,x[3]),mR,BA(al,x[2]),mL,BA(er,x[1]),BA(el,x[0])])
 p1=pk([BX(a0,nL),BX(a1,nR),BX(b0,nL),BX(b1,nR),BX(c0,axL),BX(c1,axR),BA(ar,x[3]^1),mR^1,BA(al,x[2]^1),mL^1,BA(er,x[1]^1),BA(el,x[0]^1)])
 return p0|(p1<<12)|xh
def qctx_fn(o,cs,pd,b):
 return pk([BX((o[8]>>b)&1,(cs>>8)&1),BX((o[9]>>b)&1,(cs>>10)&1),BX((cs>>12)&1,(o[16]>>b)&1),BX(BX((pd>>7)&1,(pd>>9)&1),BX((o[15]>>b)&1,(o[14]>>b)&1))])
def post_dq(o,cs,p,qc,b):
 cs6,cs7=(cs>>6)&1,(cs>>7)&1;k8L,k8R,kr,db=[(qc>>i)&1 for i in range(4)]
 x6,x7=BX((p>>2)&1,cs6),BX((p>>3)&1,cs7);tL=BX(x6,k8L);x9=BX(tL,(p>>4)&1);aL=BX(x9,(cs>>9)&1)
 tR=BX(x7,k8R);x11=BX(tR,(p>>5)&1);aR=BX(x11,(cs>>11)&1);mRx,mLx,er,el=(p>>7)&1,(p>>9)&1,(o[15]>>b)&1,(o[14]>>b)&1
 mR,mL=BX((p>>6)&1,BA(mRx,aR)),BX((p>>8)&1,BA(mLx,aL));cR,cL=BX((p>>10)&1,BA(er^1,x7)),BX((p>>11)&1,BA(el^1,x6))
 bk0=BX(kr,BX(BX(BX(mR,cL),mL^1),cR^1));bk1=BX(bk0,db)
 q0=pk([x6,x7,tL,tR,mR,mL,cR,cL]);q1=pk([x6^1,x7^1,tL^1,tR^1,BX(mR,mRx),BX(mL,mLx),BX(cR,er^1),BX(cL,el^1)])
 return q0|(q1<<8)|(bk0<<16)|(bk1<<17)|(pk([cs6,cs7,k8L,x9,k8R,x11])<<24)
def p15ctx_fn(o,cs,w,b):
 u=(w>>b)&1
 return pk([BX((cs>>6)&1,u),BX((cs>>7)&1,u),BX((o[8]>>b)&1,(cs>>8)&1),BX((o[9]>>b)&1,(cs>>10)&1),BX((cs>>12)&1,(o[16]>>b)&1)])
def post_p15(o,cs,p,ctx,b):
 k6,k7,k8L,k8R,kr=[(ctx>>i)&1 for i in range(5)];eL,eR=BX((p>>2)&1,k6),BX((p>>3)&1,k7)
 tL=BX(eL,k8L);x9=BX(tL,(p>>4)&1);aL=BX(x9,(cs>>9)&1);tR=BX(eR,k8R);x11=BX(tR,(p>>5)&1);aR=BX(x11,(cs>>11)&1)
 mR,mL=BX((p>>6)&1,BA((p>>7)&1,aR)),BX((p>>8)&1,BA((p>>9)&1,aL));cR,cL=BX((p>>10)&1,BA(((o[15]>>b)&1)^1,eR)),BX((p>>11)&1,BA(((o[14]>>b)&1)^1,eL))
 bk=BX(kr,BX(BX(BX(mR,cL),mL^1),cR^1))
 return pk([eL,eR,tL,tR,mR,mL,cR,cL,bk])|(pk([k6,k7,k8L,x9,k8R,x11])<<24)
def carry1(o,cm,cx,w4,w5,b):
 u5,u4=(w5>>b)&1,(w4>>b)&1;m=[(cm>>i)&1 for i in range(29)];x=[(cx>>i)&1 for i in range(12)]
 bs=[BR(m[i],x[i],u5) for i in range(4)]+[BR(m[4],x[4],m[15]),BR(m[5],x[5],m[16]),BRK(u4,m[6],m[17],x[6]),BRK(u4,m[7],m[18],x[7]),ADK((o[8]>>b)&1,m[8],m[21],x[8]),AD(m[23],m[19],x[9],m[9]),ADK((o[9]>>b)&1,m[10],m[22],x[10]),AD(m[24],m[20],x[11],m[11])]
 x0=BX(m[25],m[28]);s0_=BX(x0,m[26]^1);c0_=BO(BA(m[25],m[28]),BA(x0,m[26]^1));ncr=m[27]^1
 ka=BO(BO(s0_,ncr),m[12]);kl=BA(BA(s0_,ncr),m[12]);km=BX(ka,kl);u2=BO(m[14],kl)
 x1=BX(c0_,km);nc0=BX(x1,m[13]);k1=BO(BA(c0_,km),BA(x1,m[13]));return pk(bs+[nc0,BX(u2,k1),BA(u2,k1)])
def f13_lo11(ca1,ca2,ce1,ce2,mb,mx,lb,lx,rb,re,cb,ce,rh):
 ok=[0]*8;b0=[0]*8;b1=[0]*8;b2=[0]*8;b3=[0]*8;c0=[0]*8;c1=[0]*8;c2=[0]*8
 for p in (0,1):
  u=PFX_W[p]&1;x0,x1,x2,x3=(ca1&1)^u,(ca2&1)^u,(ce1&1)^u,(ce2&1)^u
  mR,mL=BX(mb&1,BA(mx&1,x0)),BX(lb&1,BA(lx&1,x1));cR,cL=BX(rb&1,BA(re&1,x2)),BX(cb&1,BA(ce&1,x3))
  xx=BX(mR,cL);s0_=BX(xx,mL^1);t=BX(s0_,cR^1);ok[p]=BX(t,(rh&1)^1)
  g0,g1=BO(BA(mR,cL),BA(xx,mL^1)),BO(BA(s0_,cR^1),BA(t,(rh&1)^1))
  sc=BX(g0,g1)^1;k2=BO(g0,g1);c0[p],c1[p],c2[p]=sc^1,BX(sc,k2),BA(sc,k2)
  b0[p],b1[p],b2[p],b3[p]=((ca1&1)^1,(ca2&1)^1,(ce1&1)^1,(ce2&1)^1) if u else (0,0,0,0)
 for b in range(1,11):
  np=2 if b<2 else (4 if b<7 else 8);nok,nb0,nb1,nb2,nb3,nc0,nc1,nc2=[0]*8,[0]*8,[0]*8,[0]*8,[0]*8,[0]*8,[0]*8,[0]*8
  for p in range(np):
   par=(p&1) if b==2 else ((p&3) if b==7 else p);u=(PFX_W[p]>>b)&1
   v0,v1,v2,v3=(ca1>>b)&1,(ca2>>b)&1,(ce1>>b)&1,(ce2>>b)&1
   d0,d1,d2,d3=BX(v0,b0[par])^u,BX(v1,b1[par])^u,BX(v2,b2[par])^u,BX(v3,b3[par])^u
   mR,mL=BX((mb>>b)&1,BA((mx>>b)&1,d0)),BX((lb>>b)&1,BA((lx>>b)&1,d1));cR,cL=BX((rb>>b)&1,BA((re>>b)&1,d2)),BX((cb>>b)&1,BA((ce>>b)&1,d3))
   xx=BX(mR,cL);s0_=BX(xx,mL^1);t=BX(s0_,cR^1);uu=BX(t,((rh>>b)&1)^1);nok[p]=BA(ok[par],BX(c0[par],uu)^1)
   if b<10:
    op=BO if u else BA;nb0[p],nb1[p],nb2[p],nb3[p]=op(v0^1,b0[par]),op(v1^1,b1[par]),op(v2^1,b2[par]),op(v3^1,b3[par])
    g0,g1=BO(BA(mR,cL),BA(xx,mL^1)),BO(BA(s0_,cR^1),BA(t,((rh>>b)&1)^1));x1=BX(g0,g1);sc=BX(x1,c0[par]);k2=BO(BA(g0,g1),BA(x1,c0[par]))
    nc0[p],h1=BX(c1[par],sc),BA(c1[par],sc);u2=BO(c2[par],h1);nc1[p],nc2[p]=BX(u2,k2),BA(u2,k2)
  ok,b0,b1,b2,b3,c0,c1,c2=nok,nb0,nb1,nb2,nb3,nc0,nc1,nc2
 return BO(BO(BO(ok[0],ok[1]),BO(ok[2],ok[3])),BO(BO(ok[4],ok[5]),BO(ok[6],ok[7])))
def eq32(o,w4,w5):
 e1L,e1R,a7L,a7R=(o[0]-w5)&M,(o[1]-w5)&M,(o[2]-w5)&M,(o[3]-w5)&M;e0L,e0R=((o[4]-(o[6]&e1L))-w4)&M,((o[5]-(o[7]&e1R))-w4)&M
 a6L,a6R=(e0L+o[8]+(o[10]&a7L))&M,(e0R+o[9]+(o[11]&a7R))&M
 mj=lambda a,b,c:(a&b)^((a^b)&c);ch=lambda e,f,g:(e&f)^((~e&M)&g)
 return (mj(o[13],a7R,a6R)-mj(o[12],a7L,a6L)+ch(o[14],e1L,e0L)-ch(o[15],e1R,e0R)-o[16])&M
def r40_lo16(w38,w33,w25,w24,e,f,g,h,a,b,xab):
 w40=ADDN(ADDN(ADDN(SIG(w38,17,19,10,16,1),w33&0xFFFF,16),SIG(w25,7,18,3,16,1),16),w24&0xFFFF,16)
 S1e=SIG(e,6,11,25,16,0);ch=mj=0
 for i in range(16):ch|=BX((g>>i)&1,BA((e>>i)&1,BX((f>>i)&1,(g>>i)&1)))<<i
 t1=ADDN(ADDN(ADDN(h&0xFFFF,S1e,16),ADDK16(ch,K40),16),w40,16);S0a=SIG(a,2,13,22,16,0)
 for i in range(16):mj|=BX((b>>i)&1,BA(BX((a>>i)&1,(b>>i)&1),(xab>>i)&1))<<i
 return ADDN(t1,ADDN(S0a,mj,16),16)
def chk16(a16,tgts):
 hit=0
 for j in range(16):
  eq=BX(a16&1,tgts[j]&1)^1
  for k in range(1,16):eq=BA(eq,BX((a16>>k)&1,(tgts[j]>>k)&1)^1)
  hit=eq if j==0 else BO(hit,eq)
 return hit
def or16g(op,hh):
 h=hh[0]
 for j in range(1,16):h=BO(h,hh[j])
 return BA(h,op)
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 bad=gp1=gpd=gqc=gdq=gpc=gp15=gcy=gf13=gr40=gc16=go16=0
 tv_got=tuple(ts128_ref((0,0,0,0),(0,0,0,0))[:4]);rfc_ok=int(tv_got==TV1);bad+=(1-rfc_ok)
 rk=struct.unpack("<4Q",hashlib.sha256(sb).digest());gr0,gr1,_=ts128_r0_r1_lit(rk,(ti,0,0,0))
 gts=gr0+11*gr1;bad+=(gts!=74624 or ts128_ref(rk,(ti,0,0,0))==ts128_ref(rk,(ti+1,0,0,0)))
 rng,za=r64(rng);rng,zb=r64(rng);u0,u1=za&M,zb&M
 G[0]=0;bad+=(ADDN(u0,u1,32)!=((u0+u1)&M));ga32=G[0]
 G[0]=0;bad+=(SUB32(u0,u1)!=((u0-u1)&M));gs32=G[0]
 gck=0
 for K in EV_K:
  G[0]=0;bad+=(ADDK32(u0,K)!=((u0+K)&M));gck+=G[0]
 bad+=(ga32!=154 or gs32!=154);gev=22*64+65*ga32+gck+63*32
 sl=1;per=0
 while True:
  sl=((sl<<1)&14)|(((sl>>3)^(sl>>2))&1);per+=1
  if sl==1 or per>=20:break
 bad+=(per!=15)
 for k in range(2):
  o=[]
  for _ in range(17):rng,z=r64(rng);o.append(z&M)
  rng,zw=r64(rng);w4,w5=zw&M,(zw>>32)&M;cs=0x3000;ok=1
  if k==0:o[16]=(o[16]+eq32(o,w4,w5))&M
  G[0]=0;pd=pre15(o,cs,0,0,1);gpd=G[0];G[0]=0;qc=qctx_fn(o,cs,pd,0);gqc=G[0];G[0]=0;qd=post_dq(o,cs,pd&0xFFF,qc,0);gdq=G[0]
  G[0]=0;pc=p15ctx_fn(o,cs,w4,0);gpc=G[0];G[0]=0;qp=post_p15(o,cs,pd&0xFFF,pc,0);gp15=G[0]
  for b in range(32):
   G[0]=0;pr=pre15(o,cs,w5,b);gp1=G[0];qr=post_p15(o,cs,pr,p15ctx_fn(o,cs,w4,b),b)
   if not ((qr>>8)&1):ok=0;break
   if b<31:G[0]=0;cs=carry1(o,(cs&0x7FFF)|((pr&63)<<15)|((qr&255)<<21),((pr>>24)&63)|(((qr>>24)&63)<<6),w4,w5,b);gcy=G[0]
  bad+=(ok!=(1 if eq32(o,w4,w5)==0 else 0))
 rng,zx=r64(rng);u4=zx&M;er=u4|CG25_MASK_U4
 bad+=((er+CORE_DE18)&M)!=(er^0x80000200) or S1((er+CORE_DE18)&M)!=(S1(er)^0x42110048)
 for nb,eg in ((17,31),(26,49),(27,51),(29,55)):
  rng,zi=r64(rng);msk=(1<<nb)-1;G[0]=0;bad+=(INC(zi&msk,nb)!=((zi+1)&msk) or G[0]!=eg)
 G[0]=0;bad+=(SIG(u4,2,13,22,32,0)!=S0(u4) or G[0]!=64);G[0]=0;bad+=(SIG(u4,6,11,25,32,0)!=S1(u4) or G[0]!=64)
 for plf in (0,1):
  vs=[]
  for _ in range(13):rng,z=r64(rng);vs.append(z&M)
  if plf:
   w13=W13_BASE
   for j in range(5):
    if ((ti>>j)&1):w13^=W13_G[j]
   mR=vs[4]^(vs[5]&((vs[0]-w13)&M));mL=vs[6]^(vs[7]&((vs[1]-w13)&M));cR=vs[8]^(vs[9]&((vs[2]-w13)&M));cL=vs[10]^(vs[11]&((vs[3]-w13)&M));vs[12]=((mR+cL)-(mL+cR))&M
  G[0]=0;hl=f13_lo11(*vs);gf13=G[0]
  hr=int(any((((vs[4]^(vs[5]&((vs[0]-w)&M)))+(vs[10]^(vs[11]&((vs[3]-w)&M))))-((vs[6]^(vs[7]&((vs[1]-w)&M)))+(vs[8]^(vs[9]&((vs[2]-w)&M)))+vs[12]))&0x7FF==0 for w in PFX_W))
  bad+=(hl!=hr)
 v=[]
 for _ in range(11):rng,z=r64(rng);v.append(z&M)
 w38,w33,w25,w24,e,f,g,h,a,b,xab=v
 G[0]=0;lo16=r40_lo16(w38,w33,w25,w24,e,f,g,h,a,b,xab);gr40=G[0]
 ref16=(((h+S1(e)+(g^(e&(f^g)))+K40+s1(w38)+w33+s0(w25)+w24)+(S0(a)+(b^((a^b)&xab))))&0xFFFF)
 bad+=(lo16!=ref16)
 tgts=[]
 for _ in range(16):rng,zt=r64(rng);tgts.append(zt&0xFFFF)
 rng,za2=r64(rng);a16=tgts[ti&15] if (ti&1)==0 else (za2&0xFFFF)
 G[0]=0;ht=chk16(a16,tgts);gc16=G[0];bad+=(ht!=(1 if any(t==a16 for t in tgts) else 0))
 rng,zh=r64(rng);hh=[(zh>>j)&1 for j in range(16)];op=(ti>>1)&1
 G[0]=0;og=or16g(op,hh);go16=G[0];bad+=(og!=(1 if (op and any(hh)) else 0))
 return {"kat_bad":bad,"g_ts128":gts,"g_eval_outer":gev,"g_pre15_chk":gp1,"g_pre15_dual":gpd,"g_qctx":gqc,"g_dual_q":gdq,"g_p15ctx":gpc,"g_chk1_p15":gp15,"g_carry":gcy,"g_f13_lo11":gf13,"g_r40_lo16":gr40,"g_chk16_16b":gc16,"g_or16_gate":go16,"turboshake128_rfc_ok":rfc_ok}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
