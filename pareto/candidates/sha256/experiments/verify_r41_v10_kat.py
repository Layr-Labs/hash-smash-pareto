"""Pure-Python stdlib literal 2-input Boolean gate KAT for R41 v10 (RFC 8439 ChaCha20 + HChaCha20 rekey + BitSlice-Unified v6 carry=54/qctx=6/dual_q=25/p15ctx=5/chk1_p15=20/inc14=25/inc23=43/inc24=45/inc26=49/f13_lo11=1943 + Phase-2 r40_lo16=845/chk16_16b=511/or16_gate=16)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v10-integrated-kat";K40=0xA2BFE8A1;G=[0]
CG25_MASK_U4=0x40000200;CORE_DE18=0x7ffffe00;W13_BASE=0x8f387479
W13_G=(0x80,0x20801,0x440000,0x840801,0x40800204);PFX_W=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
RFC_EXP=(0xe4e7f110,0x15593bd1,0x1fdd0f50,0xc47120a3,0xc7f4d1c7,0x0368c033,0x9aaa2204,0x4e6cd4c3,0x466482d2,0x09aa9f07,0x05d7c214,0xa2028bd9,0xd19c12b5,0xb94e16de,0xe883d0cb,0x4e3c50a2)
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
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
rl=lambda x,n:((x<<n)|(x>>(32-n)))&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
pk=lambda a:sum(v<<i for i,v in enumerate(a))
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def XOR32(a,b):
 r=0
 for i in range(32):r|=BX((a>>i)&1,(b>>i)&1)<<i
 return r
def qr_lit(a,b,c,d):
 a=ADDN(a,b,32);d=rl(XOR32(d,a),16);c=ADDN(c,d,32);b=rl(XOR32(b,c),12)
 a=ADDN(a,b,32);d=rl(XOR32(d,a),8);c=ADDN(c,d,32);b=rl(XOR32(b,c),7)
 return a,b,c,d
def cc_qr(x,a,b,c,d):
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],12)
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],7)
def chacha20_core(key,v12,v13,v14,v15,ff=1):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(key)+[v12&M,v13&M,v14&M,v15&M]
 x=list(st)
 for _ in range(10):
  cc_qr(x,0,4,8,12);cc_qr(x,1,5,9,13);cc_qr(x,2,6,10,14);cc_qr(x,3,7,11,15)
  cc_qr(x,0,5,10,15);cc_qr(x,1,6,11,12);cc_qr(x,2,7,8,13);cc_qr(x,3,4,9,14)
 return [(x[i]+st[i])&M for i in range(16)] if ff else x[:4]+x[12:]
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
 rfc_k=(0x03020100,0x07060504,0x0b0a0908,0x0f0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c)
 rfc_ok=int(tuple(chacha20_core(rfc_k,1,0x09000000,0x4a000000,0,1))==RFC_EXP)
 bad+=(1-rfc_ok)
 rk0=struct.unpack("<8I",hashlib.sha256(sb).digest());sub0=chacha20_core(rk0,0,0,0,0,0);sub1=chacha20_core(rk0,1,0,0,0,0)
 rng_ok=int(rfc_ok and sub0!=sub1 and chacha20_core(sub0,0,0,0,0,1)!=chacha20_core(sub0,1,0,0,0,1))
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
 for nb,eg in ((14,25),(23,43),(24,45),(26,49)):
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
 rng,za=r64(rng);a16=tgts[ti&15] if (ti&1)==0 else (za&0xFFFF)
 G[0]=0;ht=chk16(a16,tgts);gc16=G[0];bad+=(ht!=(1 if any(t==a16 for t in tgts) else 0))
 rng,zh=r64(rng);hh=[(zh>>j)&1 for j in range(16)];op=(ti>>1)&1
 G[0]=0;og=or16g(op,hh);go16=G[0];bad+=(og!=(1 if (op and any(hh)) else 0))
 G[0]=0;qa,qb,qc2,qd2=qr_lit(w38,w33,w25,w24);gqr=G[0]
 qx=[w38,w33,w25,w24];cc_qr(qx,0,1,2,3);bad+=((qa,qb,qc2,qd2)!=tuple(qx))
 G[0]=0;s32=ADDN(w38,w33,32);ga32=G[0];bad+=(s32!=((w38+w33)&M))
 gcc20=80*gqr+16*ga32
 return {"kat_bad":bad,"g_cc20":gcc20,"g_pre15_chk":gp1,"g_pre15_dual":gpd,"g_qctx":gqc,"g_dual_q":gdq,"g_p15ctx":gpc,"g_chk1_p15":gp15,"g_carry":gcy,"g_f13_lo11":gf13,"g_r40_lo16":gr40,"g_chk16_16b":gc16,"g_or16_gate":go16,"chacha20_rfc_ok":rng_ok}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
