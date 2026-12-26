import hashlib,json,math,sys
M=0xFFFFFFFF;B=0x80000000;F=0xFFFF;HF=0xFFFF0000;V0,W0,V1,W1=0xCC4080,0x484000,0x1DC4080,0xD04000;DC,KT=1808896,3072
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1=(0xFF00FF00FF00FF00,0xF0F0F0F0F0F0F0F0,0xCCCCCCCCCCCCCCCC,0xAAAAAAAAAAAAAAAA)
CB=tuple(x*10000 for x in(20300,15800,12900,10730,9020,7630,6470,4660,3660,2970,2460,2065,1735,1468,1055,828,673,558))+(3932160,)
CR0=tuple(x*10000 for x in(220,168,135,88,49,38,30,26,21,18,16,14))
CR1=tuple(x*10000 for x in(220,116,89,54,30,17,13,11,9,8,7,6))
def _ec(c,vf=1.0,bm=1.0):p=c/268435456.0;mu=p*KT;return int(math.ceil(mu+6.0*math.sqrt(max(1e-9,vf*mu*(1.0-min(0.999,p))))+2.0*bm))
EB=tuple(_ec(c) for c in CB);ER0=tuple(_ec(c) for c in CR0);ER1=tuple(_ec(c) for c in CR1);EEQ=_ec(147456,2.0,2.0);EF14=_ec(14336,6.6,12.0)
G5=(0x80,0x20801,0x440000,0x840801,0x40800204)
def _st(a,b,c,d,bm):p1=a^b;g1=a&b;p2=c^d;g2=c&d;s=p1^p2;z=p1&p2;k1=g1^g2^z;k2=(g1&g2)|(z&(g1^g2));po=(s^bm)&F;gs=(~s&bm)&F;return po,(k1^gs)&F,(k2^(~k1&gs))&F
def _bu(E,O,a,b,c,d,bm,fs,u):
 po,t1,t2=_st(a,b,c,d,bm);p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);iO=O&p3;ac=(E&(M^p3))|iO;u1=t13^iO;u2=t23^(t13&iO)
 n2=ac&(M^u2);y2=ac&u2;m0=n2&(M^u1);m1=n2&u1;m2=y2&(M^u1);m3=y2&u1
 nx=((m0&F)|(m3>>16)|(((m1&F)<<16)|(m0&HF)))|(((m2&F)|(m1>>16)|(((m3&F)<<16)|(m2&HF)))<<32)
 if u==0:
  for f,sh,m in zip(fs,(8,4,2,1),C0):
   if not f:nx=(nx|(nx>>sh))&m
 else:
  for f,sh,m in zip(fs,(8,4,2,1),C1):
   if f:nx=(nx|(nx<<sh))&m
 return nx
def _br(v,a,b,c,d,bm,fs,u):
 if u==0:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C0[::-1]):
   if not f:t=v&m;v=t|(t<<sh)
 else:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C1[::-1]):
   if f:t=v&m;v=t|(t>>sh)
 po,t1,t2=_st(a,b,c,d,bm);v0=v&F;v1=(v>>16)&F;v2=(v>>32)&F;v3=(v>>48)&F
 m0=(~t2&~t1)&F;m1=(~t2&t1)&F;m2=(t2&~t1)&F;m3=(t2&t1)&F
 c0=(~po&F)&((v0&m0)|(v1&m1)|(v2&m2)|(v3&m3));md=(v1&m0)|(v2&m1)|(v3&m2)|(v0&m3)
 return c0|((po&md)<<16)|(((~po&F)&md)<<32)|((po&((v2&m0)|(v3&m1)|(v0&m2)|(v1&m3)))<<48)
def _ab(w,b):
 q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,r=w
 fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);bm=F if (r>>b)&1 else 0
 x1=F if (q1>>b)&1 else 0;A0=F if (q0>>b)&1 else (x1&(0xFF if fs[0] else 0xFF00))
 x2=F if (q7>>b)&1 else 0;B0=F if (q6>>b)&1 else (x2&(0x5555 if fs[3] else 0xAAAA))
 x3=F if (q3>>b)&1 else 0;C0=(~(F if (q2>>b)&1 else (x3&(0xF0F if fs[1] else 0xF0F0))))&F
 x4=F if (q5>>b)&1 else 0;D0=(~(F if (q4>>b)&1 else (x4&(0x3333 if fs[2] else 0xCCCC))))&F
 return A0,B0,C0,D0,x1,x2,x3,x4,bm,fs
def _fw(br,sp,wa,vm,vv):
 if vm:return vv^1
 if sp in(8,12,25,30):return((wa>>(36-sp if sp<13 else 17))^1)&1
 if sp in(26,27):return(wa>>11)&1
 if sp==31:return((wa>>7)^(wa>>11))&1
 if br==0:return((wa>>18)^(wa>>22)^(wa>>28))&1 if sp==20 else (((wa>>28)^1)&1 if sp==28 else 2)
 return((wa>>28)^1)&1 if sp==9 else (((wa>>24)^1)&1 if sp==13 else 2)
def _sc(cur,w,b,vm,vv):
 A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b);E=(cur&F)|((cur>>16)&HF);O=((cur>>16)&F)|((cur>>32)&HF)
 if(vm>>b)&1:return _bu(E,O,A0,B0,C0,D0,bm,fs,0) if ((vv>>b)&1)==0 else _bu(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
 return _bu(E,O,A0,B0,C0,D0,bm,fs,0)|_bu(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
def _dfs(w,br):
 vm,vv=(V0,W0) if br==0 else (V1,W1);cur=1<<32;rc=[cur]+[0]*32;vl=[0]*33
 for b in range(32):
  cur=_sc(cur,w,b,vm,vv);rc[b+1]=cur
  if not cur:return 0,[]
 vn=rc[32];vl[32]=vn
 for b in range(31,-1,-1):
  A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
  if(vm>>b)&1:rv=_br(vn,A0,B0,C0,D0,bm,fs,0) if ((vv>>b)&1)==0 else _br(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  else:rv=_br(vn,A0,B0,C0,D0,bm,fs,0)|_br(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  vn=rc[b]&rv;vl[b]=vn
 if(vl[0]&(1<<32))==0:return 0,[]
 q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,r=w;sp=wa=it=0;sk=[2]+[0]*32;rs=[]
 while it<DC and sp>=0:
  it+=1
  if sp==32:rs.append(wa);sp-=1;wa=(wa<<1)&M;continue
  pk=sk[sp];ui=pk>>6;f=_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
  if ui>=(1 if f<2 else 2):
   sp-=1
   if sp>=0:wa=(wa<<1)&M
   continue
  s=pk&63;sk[sp]=((ui+1)<<6)|s;wb=f if f<2 else ui;u=wb^1
  s1=((c1>>sp)&1)+u+((s>>5)&1);s2=((c2>>sp)&1)+u+((s>>4)&1);e1=((d1>>sp)&1)+u+((s>>3)&1);e2=((d2>>sp)&1)+u+((s>>2)&1)
  su=6+(s&3)+(((q0>>sp)&1)^(((q1>>sp)&1)&(s1&1)))+(((q6>>sp)&1)^(((q7>>sp)&1)&(e2&1)))-(((q2>>sp)&1)^(((q3>>sp)&1)&(s2&1)))-(((q4>>sp)&1)^(((q5>>sp)&1)&(e1&1)))-((r>>sp)&1)
  if(su&1)==0:
   nc=((su>>1)-2)&3;ln=((s1>>1)<<3)|((s2>>1)<<2)|((e1>>1)<<1)|(e2>>1)
   if(vl[sp+1]>>((nc<<4)|ln))&1:sp+=1;sk[sp]=(ln<<2)|nc;wa=(wa>>1)|(wb<<31)
 return it,rs
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def _f13(sv,w14):
 a8,A8,a9,A9,a0,A0,e5,E5,e6,E6,t5,T5,t7,T7,q9,Q9,cL,cR,e7,E7=sv
 e0=(e7-w14)&M;E0=(E7-w14)&M;a6=(e0-t7)&M;A6=(E0-T7)&M
 t9=(q9-((a9&(a0|a6))|(a0&a6)))&M;T9=(Q9-((A9&(A0|A6))|(A0&A6)))&M
 u9=(cL-((e5&e6)^((M^e5)&e0)))&M;U9=(cR-((E5&E6)^((M^E5)&E0)))&M
 r13=(((A9-a9)-(_S0(A0)-_S0(a0)))-((T5-t5)-(_S1(E6)-_S1(e6))-0xffe03000))&M
 ca1=(U9-T9-0xfee7f0a2)&M;ca2=(u9-t9)&M;ce1=(U9-0xfee7f0a2)&M;ce2=u9
 mbR=A0&A6;mxR=A0^A6;mbL=a0&a6;mxL=a0^a6;cbR=E6&E0;ceR=M^E6;cbL=e6&e0;ceL=M^e6;w13=0xa0a88265
 for i in range(32):
  if i:w13^=G5[next(k for k in range(5) if(i>>k)&1)]
  if(((mbR^(mxR&((ca1-w13)&M)))+(cbL^(ceL&((ce2-w13)&M))))&M)==(((mbL^(mxL&((ca2-w13)&M)))+(cbR^(ceR&((ce1-w13)&M)))+r13)&M):return 1
 return 0
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 return(K,R,sp(M),R<<32,sp(F),sp(HF),{n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in(2,6,11,13,22,25)},
  tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555)),
  tuple(sp(x) for x in(0xFF00FF00,0xF0F0F0F0,0xCCCCCCCC,0xAAAAAAAA)),
  tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),
  tuple(sp(x) for x in(0xaa1f6ec0,0x29775b9e,0x8e90a30a,0xe90a30a,0x7dfce656,0x6cfcc656,0x14014d9a,0xe034d9a,0x9bdc06a7,0x1ba04627,0x80deb1fe,0xfee7f0a2,0x803bc080,B,0x7ffffe00,M^0xfabd16d5,0xba3d16d5,M^0x22140240,0x2000040,0x20140200,M^0x50a93694,0x10211694,0x10293494,M^0x60040200,0x20040200,0x200)),(33*K+7)//8)
def _eval(S,u0,u1,u2,u3,u4,u5):
 K,R,MK,G,L16,H16,RM,M0,M1,LM,CS,_=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 sAT,sET,sKL,sKR,sK1L,sK1R,sK2L,sK2R,sK3,sK3R,sK4,sDM4,sDWL,sB,sDE,sXM,sXV,sAM,sA1,sA2,sEM,sE1,sE2,sH9,sH1,sU4=CS
 r2l,r2h,r2s=RM[2];r13l,r13h,r13s=RM[13];r22l,r22h,r22s=RM[22];r6l,r6h,r6s=RM[6];r11l,r11h,r11s=RM[11];r25l,r25h,r25s=RM[25]
 S0=lambda x:(((x>>2)&r2l)|((x&r2h)<<r2s))^(((x>>13)&r13l)|((x&r13h)<<r13s))^(((x>>22)&r22l)|((x&r22h)<<r22s))
 S1=lambda x:(((x>>6)&r6l)|((x&r6h)<<r6s))^(((x>>11)&r11l)|((x&r11h)<<r11s))^(((x>>25)&r25l)|((x&r25h)<<r25s))
 sb=lambda a,b:((a|G)-b)&MK;ad=lambda a,b:(a+b)&MK;mj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
 def st(an,a0,a1,a2,e0,e1,e2,e3,kw):t1=sb(an,ad(S0(a0),mj(a0,a1,a2)));return t1,sb(e0,t1),sb(sb(sb(t1,S1(e1)),ch(e1,e2,e3)),kw)
 def sA(an,a0,a1,a2,e0):t1=sb(an,ad(S0(a0),mj(a0,a1,a2)));return t1,sb(e0,t1)
 A1=(u0&sXM)|sXV;db=u1&sAM;aL2=db|sA1;aR2=db|sA2;gb=u2&sEM;eL1=gb|sE1;eR1=gb|sE2
 hb=u3&sH9;eL2=hb|sH1;eR2=hb;eR3=u4|sU4;eL3=ad(eR3,sDE);aL3=u5;aR3=aL3^sB
 at=sb(sAT,S0(A1));tL=sb(at,mj(A1,aL2,aL3));tR=sb(at,mj(A1,aR2,aR3));aL4=sb(sET,tL);aR4=sb(sET,tR)
 eL4=sb(sb(sb(tL,S1(eL1)),ch(eL1,eL2,eL3)),sKL);eR4=sb(sb(sb(tR,S1(eR1)),ch(eR1,eR2,eR3)),sKR)
 _,aL5,eL5=st(A1,aL2,aL3,aL4,eL1,eL2,eL3,eL4,sK1L);_,aR5,eR5=st(A1,aR2,aR3,aR4,eR1,eR2,eR3,eR4,sK1R)
 _,aL6,eL6=st(aL2,aL3,aL4,aL5,eL2,eL3,eL4,eL5,sK2L);_,aR6,eR6=st(aR2,aR3,aR4,aR5,eR2,eR3,eR4,eR5,sK2R)
 _,aL7,eL7=st(aL3,aL4,aL5,aL6,eL3,eL4,eL5,eL6,sK3);_,aR7,eR7=st(aR3,aR4,aR5,aR6,eR3,eR4,eR5,eR6,sK3R)
 t4L,aL8=sA(aL4,aL5,aL6,aL7,eL4);t4R,aR8=sA(aR4,aR5,aR6,aR7,eR4);t5L,aL9=sA(aL5,aL6,aL7,aL8,eL5);t5R,aR9=sA(aR5,aR6,aR7,aR8,eR5)
 _,aL0=sA(aL6,aL7,aL8,aL9,eL6);_,aR0=sA(aR6,aR7,aR8,aR9,eR6)
 t7L=sb(aL7,ad(S0(aL8),mj(aL8,aL9,aL0)));t7R=sb(aR7,ad(S0(aR8),mj(aR8,aR9,aR0)))
 t9Lb=sb(aL8,S0(aL9));t9Rb=sb(aR8,S0(aR9));cLb=sb(sb(t4L,S1(eL5)),sK4);cRb=sb(sb(t4R,S1(eR5)),sK4)
 rhs=ad(sb(sDWL,sb(sb(cRb,cLb),sDM4)),sb(t9Rb,t9Lb))
 q0=aR9&aR0;q1=aR9^aR0;q2=aL9&aL0;q3=aL9^aL0;q4=eR5&eR6;q5=MK^eR5;q6=eL5&eL6;q7=MK^eL5
 c1=ad(sb(eR7,t7R),R);c2=ad(sb(eL7,t7L),R);d1=ad(eR7,R);d2=ad(eL7,R)
 def stu(E,O,A,B_,C,D,bm,ms,u):
  p1=A^B_;g1=A&B_;p2=C^D;g2=C&D;s0=p1^p2;z=p1&p2;k1=g1^g2^z;k2=(g1&g2)|(z&(g1^g2))
  po=(s0^bm)&L16;gs=(L16^s0)&bm;t1=(k1^gs)&L16;t2=(k2^((L16^k1)&gs))&L16
  p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);iO=O&p3;ac=(E&(MK^p3))|iO;u1=t13^iO;u2=t23^(t13&iO)
  n2=ac&(MK^u2);y2=ac&u2;m0=n2&(MK^u1);m1=n2&u1;m2=y2&(MK^u1);m3=y2&u1
  lo=(m0&L16)|((m3>>16)&L16)|(((m1&L16)<<16)|(m0&H16));hi=(m2&L16)|((m1>>16)&L16)|(((m3&L16)<<16)|(m2&H16))
  if u==0:
   for mk,sh,m0 in zip(ms,(8,4,2,1),M0):z=MK^mk;lo=(lo&mk)|(((lo|((lo>>sh)&m0))&m0)&z);hi=(hi&mk)|(((hi|((hi>>sh)&m0))&m0)&z)
  else:
   for mk,sh,m0,m1 in zip(ms,(8,4,2,1),M0,M1):z=MK^mk;lo=(lo&z)|(((lo|((lo&m0)<<sh))&m1)&mk);hi=(hi&z)|(((hi|((hi&m0)<<sh))&m1)&mk)
  return lo,hi
 E=R<<16;O=0;bc=[0]*19;trp=0
 for b in range(19):
  b1,b2,p1,p2,bm,x0,x1,x6,x7,x2,x3,x4,x5=(((t<<16)-t) for t in(((v>>b)&R) for v in(c1,c2,d1,d2,rhs,q0,q1,q6,q7,q2,q3,q4,q5)))
  ms=tuple(z|(z<<16) for z in(b1,b2,p1,p2))
  A0=x0|((L16^x0)&x1&((b1&l0f)|((L16^b1)&lf0)));B0=x6|((L16^x6)&x7&((p2&l55)|((L16^p2)&laa)))
  C0=L16^(x2|((L16^x2)&x3&((b2&l09)|((L16^b2)&l90))));D0=L16^(x4|((L16^x4)&x5&((p1&l33)|((L16^p1)&lcc))))
  if(V0>>b)&1:lo,hi=stu(E,O,A0,B0,C0,D0,bm,ms,0) if((W0>>b)&1)==0 else stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1)
  else:l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1);lo=l0|l1;hi=h0|h1
  E=(lo&L16)|((hi&L16)<<16);O=((lo>>16)&L16)|(hi&H16)
  v=E|O;v|=(v>>16);v&=L16;v|=(v>>8);v|=(v>>4);v|=(v>>2);v|=(v>>1);bc[b]=bin(v&R).count("1");trp+=bc[b]>EB[b]
 r0=[0]*12;r1=[0]*12;nz=sy=s2=my=eq14=f14=mx14=f13=0;al=E|O
 if al:
  hs=[]
  def fl(lo,hi,v):
   if hi-lo==1:hs.append(lo);return
   md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
   if lv:fl(lo,md,lv)
   if hv:fl(md,hi,hv)
  fl(0,K,al)
  for ix in hs:
   sh=ix*33;ei=(E>>sh)&M;oi=(O>>sh)&M;c8=(ei&F)|((oi&F)<<16)|((ei>>16)<<32)|((oi>>16)<<48)
   w=tuple((v>>sh)&M for v in(q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,rhs));y=0;rts=[]
   for br,vm,vv,ra in((0,V0,W0,r0),(1,V1,W1,r1)):
    c=c8
    for b in range(19,32):
     c=_sc(c,w,b,vm,vv)
     if not c:break
     if b<=30:ra[b-19]+=1
     else:eq14+=1;it0,r_=_dfs(w,br);y+=it0;rts.extend(r_)
   if y:nz+=1;sy+=y;s2+=y*y;my=y if y>my else my
   n14=len(rts)
   if n14:
    f14+=n14;mx14=n14 if n14>mx14 else mx14
    sv=tuple((v>>sh)&M for v in(aL8,aR8,aL9,aR9,aL0,aR0,eL5,eR5,eL6,eR6,t5L,t5R,t7L,t7R,t9Lb,t9Rb,cLb,cRb,eL7,eR7))
    for w14 in rts:f13+=_f13(sv,w14)
 trp+=sum(r0[j]>ER0[j] for j in range(12))+sum(r1[j]>ER1[j] for j in range(12))+(eq14>EEQ)+(f14>EF14)+(mx14>128)+(f13>3)
 return {"n":KT,"sum_Y":sy,"sum_Y2":s2,"max_Y":my,"nonzero_count":nz,"b0":bc[0],"b1":bc[1],"b18":bc[18],"br0_20":r0[1],"br0_30":r0[11],"br1_23":r1[4],"br1_30":r1[11],"eq14":eq14,"f14":f14,"max_r14":mx14,"trips_all47":trp}
def main():
 trs=json.load(sys.stdin).get("trials",[]);S=_mk(KT);MK=S[2];nb=S[-1];out=[]
 for tr in trs:
  ti=int(tr["trial"]);raw=hashlib.shake_256(b"r41-v3-h8-cg25:"+bytes.fromhex(tr["seed"])).digest(6*nb)
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval(S,*(int.from_bytes(raw[j*nb:(j+1)*nb],"little")&MK for j in range(6)))})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
if __name__=="__main__":main()
