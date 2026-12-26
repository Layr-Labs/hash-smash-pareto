import hashlib,json,sys
M32=0xFFFFFFFF;F16=0xFFFF;B31,CA,CE,APM=0x80000000,0xb4d133c,0x8aa5001a,0xa2140240
XA,MA19,A1_19,A2_19=0xa2140240,0x22140240,0x2000040,0x20140200
ME20,E1_20,E2_20,ME19,DE18=0x82200,0x200,0x82000,0x20040200,0x7ffffe00
GM0,GV0,GM2,GV2,GV4=0x58a91495,0x10291481,0x50a11494,0x10211480,0x40000200
WT,WM1,WM2=0x9ed25b84,0x3f397eab,0xea045ba5
DM1,DM2,DM3,DM4,DWL=0xeeffe000,0x0a020000,0x7cfc3e80,0x01f59e2c,0x8303c180
KT,KM1,KM2,KM3,KM4=0xe49b69c1,0xc19bf174,0x9bdc06a7,0x80deb1fe,0x72be5d74
VM0,VV0,VM1,VV1,VM2,VV2=0x05045e80,0x01004e80,0x05047e80,0x01005e80,0x05043e80,0x01003e80
DC,KTR=8192,8192
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1=(0xFF00FF00FF00FF00,0xF0F0F0F0F0F0F0F0,0xCCCCCCCCCCCCCCCC,0xAAAAAAAAAAAAAAAA)
def _st(A,B,C,D,bm):
 p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0=p1^p2;cab=p1&p2;k1=g1^g2^cab;k2=(g1&g2)|(cab&(g1^g2))
 po=(s0^bm)&F16;gs=(~s0&bm)&F16;return po,(k1^gs)&F16,(k2^(~k1&gs))&F16
def _bw_u(E,O,A,B,C,D,bm,fs,u):
 po,t1,t2=_st(A,B,C,D,bm);p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16)
 isO=O&p3;act=(E&(M32^p3))|isO;u1=t13^isO;u2=t23^(t13&isO)
 an2=act&(M32^u2);ay2=act&u2;m00=an2&(M32^u1);m01=an2&u1;m10=ay2&(M32^u1);m11=ay2&u1
 nx=((m00&F16)|(m11>>16)|(((m01&F16)<<16)|(m00&0xFFFF0000)))|(((m10&F16)|(m01>>16)|(((m11&F16)<<16)|(m10&0xFFFF0000)))<<32)
 if u==0:
  for f,sh,m in zip(fs,(8,4,2,1),C0):
   if not f: nx=(nx|(nx>>sh))&m
 else:
  for f,sh,m in zip(fs,(8,4,2,1),C1):
   if f: nx=(nx|(nx<<sh))&m
 return nx
def _bw_r(v,A,B,C,D,bm,fs,u):
 if u==0:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C0[::-1]):
   if not f: t=v&m;v=t|(t<<sh)
 else:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C1[::-1]):
   if f: t=v&m;v=t|(t>>sh)
 po,t1,t2=_st(A,B,C,D,bm);v0=v&F16;v1=(v>>16)&F16;v2=(v>>32)&F16;v3=(v>>48)&F16
 m00=(~t2&~t1)&F16;m01=(~t2&t1)&F16;m10=(t2&~t1)&F16;m11=(t2&t1)&F16;np=~po&F16
 c0=np&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));md=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11)
 return c0|((po&md)<<16)|((np&md)<<32)|((po&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)))<<48)
def _ab(w,b):
 a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e,c1,c2,d1,d2,r=w;F=F16
 fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);bm=F if ((r>>b)&1) else 0
 x1=F if ((a1x>>b)&1) else 0;A0=F if ((a1m>>b)&1) else (x1&(0xFF if fs[0] else 0xFF00))
 x2=F if ((e2e>>b)&1) else 0;B0=F if ((e2c>>b)&1) else (x2&(0x5555 if fs[3] else 0xAAAA))
 x3=F if ((a2x>>b)&1) else 0;C0=F^(F if ((a2m>>b)&1) else (x3&(0xF0F if fs[1] else 0xF0F0)))
 x4=F if ((e1e>>b)&1) else 0;D0=F^(F if ((e1c>>b)&1) else (x4&(0x3333 if fs[2] else 0xCCCC)))
 return A0,B0,C0,D0,x1,x2,x3,x4,bm,fs
def _fw(br,sp,wa,vm0,vv0):
 if vm0:return vv0^1
 t={3:(30,1),5:(28,0),20:(13,1),21:(17,1),22:(11,1),23:(17,0),28:(4,0),29:(4,0)}.get(sp)
 if t:return((wa>>t[0])^t[1])&1
 if br<2:
  if sp==27:return((wa>>21)^1)&1
  if sp==31:return((wa>>2)^(wa>>17))&1
  if br==1:
   if sp==17:return((wa>>15)^1)&1
   if sp==30:return(wa>>4)&1
  return 2
 t={14:(19,1),16:(17,1),17:(15,1),25:(8,0),27:(6,0),30:(4,0)}.get(sp)
 return(((wa>>t[0])^t[1])&1)if t else(1 if sp==31 else 2)
def _sc(cur,w,b,vm,vv):
 A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
 E=(cur&F16)|((cur>>16)&0xFFFF0000);O=((cur>>16)&F16)|((cur>>32)&0xFFFF0000)
 if(vm>>b)&1:return _bw_u(E,O,A0,B0,C0,D0,bm,fs,0)if not((vv>>b)&1)else _bw_u(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
 return _bw_u(E,O,A0,B0,C0,D0,bm,fs,0)|_bw_u(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
def _t13(cur,w,vm,vv):
 for b in range(13,32):
  cur=_sc(cur,w,b,vm,vv)
  if not cur:return 0
 return 1
def _dfs(w,br,lim):
 vm,vv=(VM0,VV0)if br==0 else((VM1,VV1)if br==1 else(VM2,VV2))
 cur=1<<32;rc=[0]*33;vd=[0]*33;rc[0]=cur
 for b in range(32):
  cur=_sc(cur,w,b,vm,vv);rc[b+1]=cur
  if not cur:return 0
 vn=rc[32];vd[32]=vn
 for b in range(31,-1,-1):
  A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
  if(vm>>b)&1:rv=_bw_r(vn,A0,B0,C0,D0,bm,fs,0)if not((vv>>b)&1)else _bw_r(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  else:rv=_bw_r(vn,A0,B0,C0,D0,bm,fs,0)|_bw_r(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  vn=rc[b]&rv;vd[b]=vn
 if not(vd[0]&(1<<32)):return 0
 a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e,c1,c2,d1,d2,r=w;sp=wa=it=0;stk=[0]*33;stk[0]=2
 while it<lim and sp>=0:
  it+=1
  if sp==32:sp-=1;wa=(wa<<1)&M32;continue
  pk=stk[sp];ui=pk>>6;f=_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
  if ui>=(1 if f<2 else 2):
   sp-=1
   if sp>=0:wa=(wa<<1)&M32
   continue
  s=pk&63;stk[sp]=((ui+1)<<6)|s;wb=f if f<2 else ui;u=wb^1
  sa1=((c1>>sp)&1)+u+((s>>5)&1);sa2=((c2>>sp)&1)+u+((s>>4)&1);se1=((d1>>sp)&1)+u+((s>>3)&1);se2=((d2>>sp)&1)+u+((s>>2)&1)
  su=6+(s&3)+(((a1m>>sp)&1)^(((a1x>>sp)&1)&(sa1&1)))+(((e2c>>sp)&1)^(((e2e>>sp)&1)&(se2&1)))-(((a2m>>sp)&1)^(((a2x>>sp)&1)&(sa2&1)))-(((e1c>>sp)&1)^(((e1e>>sp)&1)&(se1&1)))-((r>>sp)&1)
  if not(su&1):
   nc=((su>>1)-2)&3;ln=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1)
   if(vd[sp+1]>>((nc<<4)|ln))&1:sp+=1;stk[sp]=(ln<<2)|nc;wa=(wa>>1)|(wb<<31)
 return it
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M32)
 rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n)for n in(2,6,11,13,22,25)}
 return(K,R,sp(M32),R<<32,sp(F16),sp(0xFFFF0000),rm,
  (tuple(sp(x&M32) for x in C0)),
  (tuple(sp(x&M32) for x in C1)),
  (tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA))),
  sp(CA+WT),sp(CE+WT),sp(KT+WT),sp(KT+WT+B31),sp(KM1+WM1),sp(KM1+WM1+DM1),
  sp(KM2+WM2),sp(KM2+WM2+DM2),sp(KM3),sp(KM3+DM3),sp(KM4),sp(DM4),sp(DWL),sp(B31),sp(DE18),
  sp(M32^(XA|GM0)),sp(APM|GV0),sp(M32^MA19),sp(A1_19),sp(A2_19),
  sp(M32^(ME20|GM2)),sp(E1_20|GV2),sp(E2_20|GV2),sp(M32^ME19),sp(ME19),sp(GV4),(33*K+7)//8)
def _eval(S,u0,u1,u2,u3,u4,u5):
 (K,R,MK,G,L16,H16,RM,M0,M1,LM,sAT,sET,sKL,sKR,sK1L,sK1R,sK2L,sK2R,sK3,sK3R,sK4,sDM4,sDWL,sB31,sDE,sXM,sXV,sAM,sA1,sA2,sEM,sE1,sE2,sH9,sH1,sU4,_)=S
 l0f,lf0,l09,l90,l33,lcc,l55,laa=LM;r2l,r2h,r2s=RM[2];r13l,r13h,r13s=RM[13];r22l,r22h,r22s=RM[22]
 r6l,r6h,r6s=RM[6];r11l,r11h,r11s=RM[11];r25l,r25h,r25s=RM[25]
 S0=lambda x:(((x>>2)&r2l)|((x&r2h)<<r2s))^(((x>>13)&r13l)|((x&r13h)<<r13s))^(((x>>22)&r22l)|((x&r22h)<<r22s))
 S1=lambda x:(((x>>6)&r6l)|((x&r6h)<<r6s))^(((x>>11)&r11l)|((x&r11h)<<r11s))^(((x>>25)&r25l)|((x&r25h)<<r25s))
 sub=lambda a,b:((a|G)-b)&MK;add=lambda a,b:(a+b)&MK;maj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
 def stp(an,a0,a1,a2,e0,e1,e2,e3,kw):t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return t1,sub(e0,t1),sub(sub(sub(t1,S1(e1)),ch(e1,e2,e3)),kw)
 def stA(an,a0,a1,a2,e0):t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return t1,sub(e0,t1)
 A1=(u0&sXM)|sXV;db=u1&sAM;AL2=db|sA1;AR2=db|sA2;gb=u2&sEM;EL1=gb|sE1;ER1=gb|sE2
 hb=u3&sH9;EL2=hb|sH1;ER2=hb;ER3=u4|sU4;EL3=add(ER3,sDE);AL3=u5;AR3=AL3^sB31
 ats=sub(sAT,S0(A1));T0L=sub(ats,maj(A1,AL2,AL3));T0R=sub(ats,maj(A1,AR2,AR3));AL4=sub(sET,T0L);AR4=sub(sET,T0R)
 EL4=sub(sub(sub(T0L,S1(EL1)),ch(EL1,EL2,EL3)),sKL);ER4=sub(sub(sub(T0R,S1(ER1)),ch(ER1,ER2,ER3)),sKR)
 _,AL5,EL5=stp(A1,AL2,AL3,AL4,EL1,EL2,EL3,EL4,sK1L);_,AR5,ER5=stp(A1,AR2,AR3,AR4,ER1,ER2,ER3,ER4,sK1R)
 _,AL6,EL6=stp(AL2,AL3,AL4,AL5,EL2,EL3,EL4,EL5,sK2L);_,AR6,ER6=stp(AR2,AR3,AR4,AR5,ER2,ER3,ER4,ER5,sK2R)
 _,AL7,EL7b=stp(AL3,AL4,AL5,AL6,EL3,EL4,EL5,EL6,sK3);_,AR7,ER7b=stp(AR3,AR4,AR5,AR6,ER3,ER4,ER5,ER6,sK3R)
 T4L,AL8=stA(AL4,AL5,AL6,AL7,EL4);T4R,AR8=stA(AR4,AR5,AR6,AR7,ER4)
 _,AL9=stA(AL5,AL6,AL7,AL8,EL5);_,AR9=stA(AR5,AR6,AR7,AR8,ER5)
 _,AL10=stA(AL6,AL7,AL8,AL9,EL6);_,AR10=stA(AR6,AR7,AR8,AR9,ER6)
 T7L=sub(AL7,add(S0(AL8),maj(AL8,AL9,AL10)));T7R=sub(AR7,add(S0(AR8),maj(AR8,AR9,AR10)))
 CELb=sub(sub(T4L,S1(EL5)),sK4);CERb=sub(sub(T4R,S1(ER5)),sK4)
 rhs=add(sub(sDWL,sub(sub(CERb,CELb),sDM4)),sub(sub(AR8,S0(AR9)),sub(AL8,S0(AL9))))
 a1m=AR9&AR10;a1x=AR9^AR10;a2m=AL9&AL10;a2x=AL9^AL10;e1c=ER5&ER6;e1e=MK^ER5;e2c=EL5&EL6;e2e=MK^EL5
 c1=add(sub(ER7b,T7R),R);c2=add(sub(EL7b,T7L),R);d1=add(ER7b,R);d2=add(EL7b,R)
 def stu(E,O,A,B,C,D,bm,ms,u):
  p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0=p1^p2;cab=p1&p2;k1=g1^g2^cab;k2=(g1&g2)|(cab&(g1^g2))
  po=(s0^bm)&L16;gs=(L16^s0)&bm;t1=(k1^gs)&L16;t2=(k2^((L16^k1)&gs))&L16
  p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);isO=O&p3;act=(E&(MK^p3))|isO;u1=t13^isO;u2=t23^(t13&isO)
  an2=act&(MK^u2);ay2=act&u2;m00=an2&(MK^u1);m01=an2&u1;m10=ay2&(MK^u1);m11=ay2&u1
  lo=(m00&L16)|((m11>>16)&L16)|(((m01&L16)<<16)|(m00&H16));hi=(m10&L16)|((m01>>16)&L16)|(((m11&L16)<<16)|(m10&H16))
  if u==0:
   for mk,sh,m0 in zip(ms,(8,4,2,1),M0):z=MK^mk;lo=(lo&mk)|(((lo|((lo>>sh)&m0))&m0)&z);hi=(hi&mk)|(((hi|((hi>>sh)&m0))&m0)&z)
  else:
   for mk,sh,m0,m1 in zip(ms,(8,4,2,1),M0,M1):z=MK^mk;lo=(lo&z)|(((lo|((lo&m0)<<sh))&m1)&mk);hi=(hi&z)|(((hi|((hi&m0)<<sh))&m1)&mk)
  return lo,hi
 def q(x,b):t=(x>>b)&R;return(t<<16)-t
 def sb(E,O,b,vm,vv):
  b1,b2,q1,q2,bm=q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rhs,b);ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16))
  xm1,xx1,xc2,xe2,xm2,xx2,xc1,xe1=q(a1m,b),q(a1x,b),q(e2c,b),q(e2e,b),q(a2m,b),q(a2x,b),q(e1c,b),q(e1e,b)
  A0=xm1|((L16^xm1)&xx1&((b1&l0f)|((L16^b1)&lf0)));B0=xc2|((L16^xc2)&xe2&((q2&l55)|((L16^q2)&laa)))
  C0=L16^(xm2|((L16^xm2)&xx2&((b2&l09)|((L16^b2)&l90))));D0=L16^(xc1|((L16^xc1)&xe1&((q1&l33)|((L16^q1)&lcc))))
  if(vm>>b)&1:lo,hi=stu(E,O,A0,B0,C0,D0,bm,ms,0)if not((vv>>b)&1)else stu(E,O,A0^xx1,B0^xe2,C0^xx2,D0^xe1,bm,ms,1)
  else:l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^xx1,B0^xe2,C0^xx2,D0^xe1,bm,ms,1);lo=l0|l1;hi=h0|h1
  return(lo&L16)|((hi&L16)<<16),((lo>>16)&L16)|(hi&H16)
 E=R<<16;O=0
 for b in range(12):E,O=sb(E,O,b,VM0,VV0)
 E0,O0=sb(E,O,12,VM0,VV0);E12,O12=sb(E,O,12,VM1,VV1);al=(E0|O0)|(E12|O12)
 if not al:return 0,0,0,0
 hits=[]
 def fl(lo_i,hi_i,v):
  if hi_i-lo_i==1:hits.append(lo_i);return
  md=(lo_i+hi_i)>>1;sh=(md-lo_i)*33;lv=v&((1<<sh)-1);hv=v>>sh
  if lv:fl(lo_i,md,lv)
  if hv:fl(md,hi_i,hv)
 fl(0,K,al);nnz=sy=sy2=my=0
 for idx in hits:
  sh=idx*33
  w=((a1m>>sh)&M32,(a1x>>sh)&M32,(a2m>>sh)&M32,(a2x>>sh)&M32,(e1c>>sh)&M32,(e1e>>sh)&M32,(e2c>>sh)&M32,(e2e>>sh)&M32,(c1>>sh)&M32,(c2>>sh)&M32,(d1>>sh)&M32,(d2>>sh)&M32,(rhs>>sh)&M32)
  y=0;e0i=(E0>>sh)&M32;o0i=(O0>>sh)&M32
  if e0i|o0i:
   c12=(e0i&F16)|((o0i&F16)<<16)|((e0i>>16)<<32)|((o0i>>16)<<48)
   if _t13(c12,w,VM0,VV0):y+=_dfs(w,0,DC-y)
  e1i=(E12>>sh)&M32;o1i=(O12>>sh)&M32
  if (e1i|o1i) and y<DC:
   c12=(e1i&F16)|((o1i&F16)<<16)|((e1i>>16)<<32)|((o1i>>16)<<48)
   if _t13(c12,w,VM1,VV1):y+=_dfs(w,1,DC-y)
   if y<DC and _t13(c12,w,VM2,VV2):y+=_dfs(w,2,DC-y)
  if y>0:
   nnz+=1;sy+=y;sy2+=y*y
   if y>my:my=y
 return nnz,sy,sy2,my
def main():
 trs=json.load(sys.stdin).get("trials",[]);S=_mk(KTR);MK=S[2];nb=S[-1];out=[]
 for tr in trs:
  tid=int(tr["trial"]);raw=hashlib.shake_256(b"r40-v15-h8-cg25:"+bytes.fromhex(tr["seed"])).digest(6*nb)
  u=[int.from_bytes(raw[j*nb:(j+1)*nb],"little")&MK for j in range(6)]
  nz,sy,sy2,my=_eval(S,*u)
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"n":KTR,"sum_Y":sy,"sum_Y2":sy2,"max_Y":my,"nonzero_count":nz}})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
if __name__=="__main__":main()
