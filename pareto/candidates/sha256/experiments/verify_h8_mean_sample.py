import hashlib,json,sys
M=0xFFFFFFFF;F=0xFFFF;B,CA,CE,XA=0x80000000,0xB4D133C,0x8AA5001A,0xA2140240
M9,A1,A2,M0,E1,E2,N9,DE=0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
WT,W1,W2,D1,D2,D3,D4_,DL=0x9ED25B84,0x3F397EAB,0xEA045BA5,0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0x8303C180
KT,K1,K2,K3,K4=0xE49B69C1,0xC19BF174,0x9BDC06A7,0x80DEB1FE,0x72BE5D74
U0,W0,U1,Z1_,U2,Z2=0x5045E80,0x1004E80,0x5047E80,0x1005E80,0x5043E80,0x1003E80;DC,KR=8192,8192
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555);C1=tuple(x<<s for x,s in zip(C0,(8,4,2,1)))
def _s(A,B_,C,D,bm):p1=A^B_;g1=A&B_;p2=C^D;g2=C&D;s0=p1^p2;cb=p1&p2;k1=g1^g2^cb;k2=(g1&g2)|(cb&(g1^g2));g=(~s0&bm)&F;return(s0^bm)&F,(k1^g)&F,(k2^(~k1&g))&F
def _u(E,O,A,B_,C,D,bm,fs,u):
 po,t1,t2=_s(A,B_,C,D,bm);p3=po|(po<<16);q1=t1|(t1<<16);q2=t2|(t2<<16);iO=O&p3;ac=(E&(M^p3))|iO;u1=q1^iO;u2=q2^(q1&iO)
 n2=ac&(M^u2);y2=ac&u2;m0=n2&(M^u1);m1=n2&u1;m2=y2&(M^u1);m3=y2&u1
 nx=((m0&F)|(m3>>16)|(((m1&F)<<16)|(m0&0xFFFF0000)))|(((m2&F)|(m1>>16)|(((m3&F)<<16)|(m2&0xFFFF0000)))<<32)
 for f,sh,m in zip(fs,(8,4,2,1),C1 if u else C0):
  if f==u:nx=(nx|(nx<<sh if u else nx>>sh))&m
 return nx
def _r(v,A,B_,C,D,bm,fs,u):
 for f,sh,m in zip(fs[::-1],(1,2,4,8),(C1 if u else C0)[::-1]):
  if f==u:t=v&m;v=t|(t>>sh if u else t<<sh)
 po,t1,t2=_s(A,B_,C,D,bm);v0,v1,v2,v3=v&F,(v>>16)&F,(v>>32)&F,(v>>48)&F
 m0=(~t2&~t1)&F;m1=(~t2&t1)&F;m2=(t2&~t1)&F;m3=(t2&t1)&F;np=~po&F;md=(v1&m0)|(v2&m1)|(v3&m2)|(v0&m3)
 return (np&((v0&m0)|(v1&m1)|(v2&m2)|(v3&m3)))|((po&md)<<16)|((np&md)<<32)|((po&((v2&m0)|(v3&m1)|(v0&m2)|(v1&m3)))<<48)
def _ab(w,b):
 a1,x1,a2,x2,e1,y1,e2,y2,c1,c2,d1,d2,r=w;fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);g=lambda v:F if (v>>b)&1 else 0;bm=g(r)
 p1,p2,p3,p4=g(x1),g(y2),g(x2),g(y1)
 return g(a1) or (p1&(0xFF if fs[0] else 0xFF00)),g(e2) or (p2&(0x5555 if fs[3] else 0xAAAA)),F^(g(a2) or (p3&(0xF0F if fs[1] else 0xF0F0))),F^(g(e1) or (p4&(0x3333 if fs[2] else 0xCCCC))),p1,p2,p3,p4,bm,fs
def _fw(br,sp,wa,m0,v0):
 if m0:return v0^1
 t={3:(30,1),5:(28,0),20:(13,1),21:(17,1),22:(11,1),23:(17,0),28:(4,0),29:(4,0)}.get(sp) or ({17:(15,1),30:(4,0)} if br==1 else ({14:(19,1),16:(17,1),17:(15,1),25:(8,0),27:(6,0),30:(4,0)} if br==2 else {})).get(sp)
 if t:return((wa>>t[0])^t[1])&1
 if br<2:return(((wa>>21)^1)&1) if sp==27 else ((((wa>>2)^(wa>>17))&1) if sp==31 else 2)
 return 1 if sp==31 else 2
def _sc(cu,w,b,vm,vv):
 A0,B0,C0_,D0,p1,p2,p3,p4,bm,fs=_ab(w,b);E=(cu&F)|((cu>>16)&0xFFFF0000);O=((cu>>16)&F)|((cu>>32)&0xFFFF0000)
 f=lambda u:_u(E,O,A0^(p1 if u else 0),B0^(p2 if u else 0),C0_^(p3 if u else 0),D0^(p4 if u else 0),bm,fs,u)
 return f((vv>>b)&1) if (vm>>b)&1 else f(0)|f(1)
def _t3(cu,w,vm,vv):
 for b in range(13,32):
  cu=_sc(cu,w,b,vm,vv)
  if not cu:return 0
 return 1
def _df(w,br,lm):
 vm,vv=((U0,W0),(U1,Z1_),(U2,Z2))[br];cu=1<<32;rc=[0]*33;vd=[0]*33;rc[0]=cu
 for b in range(32):
  cu=_sc(cu,w,b,vm,vv);rc[b+1]=cu
  if not cu:return 0
 vn=rc[32];vd[32]=vn
 for b in range(31,-1,-1):
  A0,B0,C0_,D0,p1,p2,p3,p4,bm,fs=_ab(w,b);f=lambda u:_r(vn,A0^(p1 if u else 0),B0^(p2 if u else 0),C0_^(p3 if u else 0),D0^(p4 if u else 0),bm,fs,u)
  vn=rc[b]&(f((vv>>b)&1) if (vm>>b)&1 else f(0)|f(1));vd[b]=vn
 if not(vd[0]&(1<<32)):return 0
 a1,x1,a2,x2,e1,y1,e2,y2,c1,c2,d1,d2,r=w;sp=wa=it=0;sk=[0]*33;sk[0]=2
 while it<lm and sp>=0:
  it+=1
  if sp==32:sp-=1;wa=(wa<<1)&M;continue
  pk=sk[sp];ui=pk>>6;f=_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
  if ui>=(1 if f<2 else 2):
   sp-=1
   if sp>=0:wa=(wa<<1)&M
   continue
  s=pk&63;sk[sp]=((ui+1)<<6)|s;wb=f if f<2 else ui;u=wb^1;g=lambda v:(v>>sp)&1
  sa1,sa2,se1,se2=g(c1)+u+((s>>5)&1),g(c2)+u+((s>>4)&1),g(d1)+u+((s>>3)&1),g(d2)+u+((s>>2)&1)
  su=6+(s&3)+(g(a1)^(g(x1)&(sa1&1)))+(g(e2)^(g(y2)&(se2&1)))-(g(a2)^(g(x2)&(sa2&1)))-(g(e1)^(g(y1)&(se1&1)))-g(r)
  if not(su&1):
   nc=((su>>1)-2)&3;ln=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1)
   if (vd[sp+1]>>((nc<<4)|ln))&1:sp+=1;sk[sp]=(ln<<2)|nc;wa=(wa>>1)|(wb<<31)
 return it
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M);rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in (2,6,11,13,22,25)}
 return(K,R,sp(M),R<<32,sp(F),sp(0xFFFF0000),rm,tuple(sp(x&M) for x in C0),tuple(sp(x&M) for x in C1),
  tuple(sp(x) for x in (0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),
  tuple(sp(x) for x in (CA+WT,CE+WT,KT+WT,KT+WT+B,K1+W1,K1+W1+D1,K2+W2,K2+W2+D2,K3,K3+D3,K4,D4_,DL,B,DE,M^(XA|G0),XA|V0,M^M9,A1,A2,M^(M0|G2),E1|V2,E2|V2,M^N9,N9,G4)),(33*K+7)//8)
def _ev(S,u0,u1,u2,u3,u4,u5):
 K,R,MK,G,L6,H6,RM,M0_,M1_,LM,P_,_=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 sAT,sET,sKL,sKR,s1L,s1R,s2L,s2R,s3,s3R,s4,sD4,sDL,sB,sDE,sXM,sXV,sAM,sA1,sA2,sEM,sE1,sE2,sH9,sH1,sU4=P_
 def rt(x,n):a,b,q=RM[n];return((x>>n)&a)|((x&b)<<q)
 S0=lambda x:rt(x,2)^rt(x,13)^rt(x,22);S1=lambda x:rt(x,6)^rt(x,11)^rt(x,25)
 sb=lambda a,b:((a|G)-b)&MK;ad=lambda a,b:(a+b)&MK;mj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
 def sA(an,a0,a1,a2,e0):t1=sb(an,ad(S0(a0),mj(a0,a1,a2)));return t1,sb(e0,t1)
 def rl_(A,E,ks):
  for i,kw in enumerate(ks):t1,an=sA(*A[i:i+4],E[i]);A.append(an);E.append(sb(sb(sb(t1,S1(E[i+1])),ch(*E[i+1:i+4])),kw))
  for i in (4,5,6):
   t1,an=sA(*A[i:i+4],E[i]);A.append(an)
   if i==4:t4=t1
  return t4,sb(A[7],ad(S0(A[8]),mj(*A[8:11])))
 A1_=(u0&sXM)|sXV;db=u1&sAM;gb=u2&sEM;hb=u3&sH9;ER3=u4|sU4
 AL=[sAT,A1_,db|sA1,u5];AR=[sAT,A1_,db|sA2,u5^sB];EL=[sET,gb|sE1,hb|sH1,ad(ER3,sDE)];ER=[sET,gb|sE2,hb,ER3]
 T4L,T7L=rl_(AL,EL,(sKL,s1L,s2L,s3));T4R,T7R=rl_(AR,ER,(sKR,s1R,s2R,s3R))
 CL=sb(sb(T4L,S1(EL[5])),s4);CR=sb(sb(T4R,S1(ER[5])),s4);rh=ad(sb(sDL,sb(sb(CR,CL),sD4)),sb(sb(AR[8],S0(AR[9])),sb(AL[8],S0(AL[9]))))
 a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e=AR[9]&AR[10],AR[9]^AR[10],AL[9]&AL[10],AL[9]^AL[10],ER[5]&ER[6],MK^ER[5],EL[5]&EL[6],MK^EL[5]
 c1=ad(sb(ER[7],T7R),R);c2=ad(sb(EL[7],T7L),R);d1=ad(ER[7],R);d2=ad(EL[7],R)
 def tu(E,O,A,B_,C,D_,bm,ms,u):
  p1=A^B_;g1=A&B_;p2=C^D_;g2=C&D_;s0=p1^p2;cb=p1&p2;k1=g1^g2^cb;k2=(g1&g2)|(cb&(g1^g2))
  po=(s0^bm)&L6;gs=(L6^s0)&bm;t1=(k1^gs)&L6;t2=(k2^((L6^k1)&gs))&L6;p3=po|(po<<16);q1=t1|(t1<<16);q2=t2|(t2<<16)
  iO=O&p3;ac=(E&(MK^p3))|iO;u1=q1^iO;u2=q2^(q1&iO);n2=ac&(MK^u2);y2=ac&u2;m0=n2&(MK^u1);m1=n2&u1;m2=y2&(MK^u1);m3=y2&u1
  lo=(m0&L6)|((m3>>16)&L6)|(((m1&L6)<<16)|(m0&H6));hi=(m2&L6)|((m1>>16)&L6)|(((m3&L6)<<16)|(m2&H6))
  for mk,sh,z0,z1 in zip(ms,(8,4,2,1),M0_,M1_):
   z=MK^mk;fn=(lambda v:(v&z)|(((v|((v&z0)<<sh))&z1)&mk)) if u else (lambda v:(v&mk)|(((v|((v>>sh)&z0))&z0)&z));lo,hi=fn(lo),fn(hi)
  return lo,hi
 q=lambda x,b:(((x>>b)&R)<<16)-((x>>b)&R)
 def sb_(E,O,b,vm,vv):
  b1,b2,q1,q2,bm=q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rh,b);ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16))
  x1,y1,z2,w2,x2,y2,z1,w1_=q(a1m,b),q(a1x,b),q(e2c,b),q(e2e,b),q(a2m,b),q(a2x,b),q(e1c,b),q(e1e,b)
  mx=lambda a,c,d,e,f:a|((L6^a)&c&((d&e)|((L6^d)&f)))
  A0,B0,C0_,D0=mx(x1,y1,b1,l0f,lf0),mx(z2,w2,q2,l55,laa),L6^mx(x2,y2,b2,l09,l90),L6^mx(z1,w1_,q1,l33,lcc)
  fn=lambda u:tu(E,O,A0^(y1 if u else 0),B0^(w2 if u else 0),C0_^(y2 if u else 0),D0^(w1_ if u else 0),bm,ms,u)
  if (vm>>b)&1:lo,hi=fn((vv>>b)&1)
  else:l0,h0=fn(0);l1,h1=fn(1);lo,hi=l0|l1,h0|h1
  return(lo&L6)|((hi&L6)<<16),((lo>>16)&L6)|(hi&H6)
 E=R<<16;O=0
 for b in range(12):E,O=sb_(E,O,b,U0,W0)
 E0,O0=sb_(E,O,12,U0,W0);E2_,O2=sb_(E,O,12,U1,Z1_);al=(E0|O0)|(E2_|O2)
 if not al:return 0,0,0,0
 hs=[]
 def fl(lo,hi,v):
  if hi-lo==1:hs.append(lo);return
  md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
  if lv:fl(lo,md,lv)
  if hv:fl(md,hi,hv)
 fl(0,K,al);nz=sy=s2=my=0;pk_=lambda e,o:(e&F)|((o&F)<<16)|((e>>16)<<32)|((o>>16)<<48)
 for ix in hs:
  sh=ix*33;w=tuple((x>>sh)&M for x in (a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e,c1,c2,d1,d2,rh));y=0;e0,o0=(E0>>sh)&M,(O0>>sh)&M
  if e0|o0 and _t3(pk_(e0,o0),w,U0,W0):y+=_df(w,0,DC-y)
  e1,o1=(E2_>>sh)&M,(O2>>sh)&M
  if (e1|o1) and y<DC:
   c_=pk_(e1,o1)
   if _t3(c_,w,U1,Z1_):y+=_df(w,1,DC-y)
   if y<DC and _t3(c_,w,U2,Z2):y+=_df(w,2,DC-y)
  if y:nz+=1;sy+=y;s2+=y*y;my=y if y>my else my
 return nz,sy,s2,my
def main():
 ts=json.load(sys.stdin).get("trials",[]);S=_mk(KR);MK=S[2];nb=S[-1];ot=[]
 for tr in ts:
  td=int(tr["trial"]);rw=hashlib.shake_256(b"r40-v17-h8-cg25:"+bytes.fromhex(tr["seed"])).digest(6*nb)
  nz,sy,s2,my=_ev(S,*(int.from_bytes(rw[j*nb:(j+1)*nb],"little")&MK for j in range(6)))
  ot.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":{"n":KR,"sum_Y":sy,"sum_Y2":s2,"max_Y":my,"nonzero_count":nz}})
 json.dump({"schema_version":1,"trials":ot},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
if __name__=="__main__":main()
