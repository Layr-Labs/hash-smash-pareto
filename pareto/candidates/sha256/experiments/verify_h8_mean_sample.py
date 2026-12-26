#!/usr/bin/env python3
"""Organizer-run R=40 15b-CG H8 raw sufficient-statistics sample (3,072 outer trials/seed; 786,432 across 256 seeds)."""
import hashlib, json, sys

M32=0xFFFFFFFF
B31,CA,CE,APM=0x80000000,0x0b4d133c,0x8aa5001a,0xa2140240
XA,MA19,A1_19,A2_19=0xa2140240,0x22140240,0x02000040,0x20140200
ME20,E1_20,E2_20,ME19,E1_19,DE18=0x00082200,0x00000200,0x00082000,0x20040200,0x20040200,0x7ffffe00
CGM0,CGV0,CGM2,CGV2,CGV4=0x00831490,0x00031480,0x00831490,0x00031480,0x00000200
WTOP,WM1,WM2=0x9ed25b84,0x1f3ff5e3,0xc55e8033
DWM1,DWM2,DWM3,DWM4,DWLOW=0xeeffe000,0x05fe0000,0x803bc080,0xff17f0a2,0x7fc43f80
KT,KM1,KM2,KM3,KM4=0xe49b69c1,0xc19bf174,0x9bdc06a7,0x80deb1fe,0x72be5d74
VM0,VV0,VM1,VV1=0x00cc4080,0x00840080,0x01dc4080,0x010c0080
DFS_CALL,K_TR=1808896,3072
C0M=(0x00FF00FF00FF00FF,0x0F0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1M=(0xFF00FF00FF00FF00,0xF0F0F0F0F0F0F0F0,0xCCCCCCCCCCCCCCCC,0xAAAAAAAAAAAAAAAA)

def _st(A,B,C,D,bm):
  p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0=p1^p2;cab=p1&p2;k1=g1^g2^cab;k2=(g1&g2)|(cab&(g1^g2))
  po=(s0^bm)&0xFFFF;gs=(~s0&bm)&0xFFFF;return po,(k1^gs)&0xFFFF,(k2^(~k1&gs))&0xFFFF

def _bw_u(E,O,A,B,C,D,bm,fs,u):
  po,t1,t2=_st(A,B,C,D,bm);p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16)
  isO=O&p3;act=(E&(M32^p3))|isO;u1=t13^isO;u2=t23^(t13&isO)
  an2=act&(M32^u2);ay2=act&u2;m00=an2&(M32^u1);m01=an2&u1;m10=ay2&(M32^u1);m11=ay2&u1
  nx=((m00&0xFFFF)|(m11>>16)|(((m01&0xFFFF)<<16)|(m00&0xFFFF0000)))|(((m10&0xFFFF)|(m01>>16)|(((m11&0xFFFF)<<16)|(m10&0xFFFF0000)))<<32)
  if u==0:
    for f,sh,m in zip(fs,(8,4,2,1),C0M):
      if not f:nx=(nx|(nx>>sh))&m
  else:
    for f,sh,m in zip(fs,(8,4,2,1),C1M):
      if f:nx=(nx|(nx<<sh))&m
  return nx

def _bw_r(v,A,B,C,D,bm,fs,u):
  if u==0:
    for f,sh,m in zip(fs[::-1],(1,2,4,8),C0M[::-1]):
      if not f:t=v&m;v=t|(t<<sh)
  else:
    for f,sh,m in zip(fs[::-1],(1,2,4,8),C1M[::-1]):
      if f:t=v&m;v=t|(t>>sh)
  po,t1,t2=_st(A,B,C,D,bm);v0=v&0xFFFF;v1=(v>>16)&0xFFFF;v2=(v>>32)&0xFFFF;v3=(v>>48)&0xFFFF
  m00=(~t2&~t1)&0xFFFF;m01=(~t2&t1)&0xFFFF;m10=(t2&~t1)&0xFFFF;m11=(t2&t1)&0xFFFF
  c0=(~po&0xFFFF)&((v0&m00)|(v1&m01)|(v2&m10)|(v3&m11));md=(v1&m00)|(v2&m01)|(v3&m10)|(v0&m11)
  return c0|((po&md)<<16)|(((~po&0xFFFF)&md)<<32)|((po&((v2&m00)|(v3&m01)|(v0&m10)|(v1&m11)))<<48)

def _ab(w,b):
  a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e,c1,c2,d1,d2,r=w
  fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);bm=0xFFFF if ((r>>b)&1) else 0
  x1=0xFFFF if ((a1x>>b)&1) else 0;A0=0xFFFF if ((a1m>>b)&1) else (x1&(0x00FF if fs[0] else 0xFF00))
  x2=0xFFFF if ((e2e>>b)&1) else 0;B0=0xFFFF if ((e2c>>b)&1) else (x2&(0x5555 if fs[3] else 0xAAAA))
  x3=0xFFFF if ((a2x>>b)&1) else 0;C0=(~(0xFFFF if ((a2m>>b)&1) else (x3&(0x0F0F if fs[1] else 0xF0F0))))&0xFFFF
  x4=0xFFFF if ((e1e>>b)&1) else 0;D0=(~(0xFFFF if ((e1c>>b)&1) else (x4&(0x3333 if fs[2] else 0xCCCC))))&0xFFFF
  return A0,B0,C0,D0,x1,x2,x3,x4,bm,fs

def _fw(br,sp,wa,vm0,vv0):
  if vm0:return vv0^1
  if br==0:
    if sp==8:return(wa>>28)&1
    if sp in(12,28):return((wa>>28)^1)&1
    if sp==20:return((wa>>28)^(wa>>22)^(wa>>18))&1
    if sp in(25,30):return(wa>>17)&1
    if sp in(26,27):return(wa>>11)&1
    if sp==31:return((wa>>7)^(wa>>11))&1
    return 2
  if sp in(8,9):return(wa>>28)&1
  if sp in(12,13):return((wa>>28)^1)&1
  if sp in(25,30):return(wa>>17)&1
  if sp in(26,27):return(wa>>11)&1
  if sp==31:return((wa>>28)^(wa>>11))&1
  return 2

def _step_sc(cur,w,b,vm,vv):
  A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
  E=(cur&0xFFFF)|((cur>>16)&0xFFFF0000);O=((cur>>16)&0xFFFF)|((cur>>32)&0xFFFF0000)
  if(vm>>b)&1:return _bw_u(E,O,A0,B0,C0,D0,bm,fs,0) if ((vv>>b)&1)==0 else _bw_u(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  return _bw_u(E,O,A0,B0,C0,D0,bm,fs,0)|_bw_u(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)

def _tail19(cur,w,vm,vv):
  for b in range(19,32):
    cur=_step_sc(cur,w,b,vm,vv)
    if not cur:return 0
  return 1

def _dfs_cnt(w,br):
  vm,vv=(VM0,VV0) if br==0 else (VM1,VV1)
  cur=1<<32;reach=[0]*33;valid=[0]*33;reach[0]=cur
  for b in range(32):
    cur=_step_sc(cur,w,b,vm,vv);reach[b+1]=cur
    if not cur:return 0
  vn=reach[32];valid[32]=vn
  for b in range(31,-1,-1):
    A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
    if(vm>>b)&1:rv=_bw_r(vn,A0,B0,C0,D0,bm,fs,0) if ((vv>>b)&1)==0 else _bw_r(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
    else:rv=_bw_r(vn,A0,B0,C0,D0,bm,fs,0)|_bw_r(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
    vn=reach[b]&rv;valid[b]=vn
  if(valid[0]&(1<<32))==0:return 0
  a1m,a1x,a2m,a2x,e1c,e1e,e2c,e2e,c1,c2,d1,d2,r=w
  sp=0;wa=0;stk=[0]*33;stk[0]=2;it=0
  while it<DFS_CALL and sp>=0:
    it+=1
    if sp==32:sp-=1;wa=(wa<<1)&M32;continue
    pk=stk[sp];ui=pk>>6;f=_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
    if ui>=(1 if f<2 else 2):
      sp-=1
      if sp>=0:wa=(wa<<1)&M32
      continue
    s=pk&63;stk[sp]=((ui+1)<<6)|s;wb=f if f<2 else ui;u=wb^1
    sa1=((c1>>sp)&1)+u+((s>>5)&1);sa2=((c2>>sp)&1)+u+((s>>4)&1)
    se1=((d1>>sp)&1)+u+((s>>3)&1);se2=((d2>>sp)&1)+u+((s>>2)&1)
    su=(6+(s&3)+(((a1m>>sp)&1)^(((a1x>>sp)&1)&(sa1&1)))+(((e2c>>sp)&1)^(((e2e>>sp)&1)&(se2&1)))
       -(((a2m>>sp)&1)^(((a2x>>sp)&1)&(sa2&1)))-(((e1c>>sp)&1)^(((e1e>>sp)&1)&(se1&1)))-((r>>sp)&1))
    if(su&1)==0:
      nc=((su>>1)-2)&3;ln=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1)
      if(valid[sp+1]>>((nc<<4)|ln))&1:sp+=1;stk[sp]=(ln<<2)|nc;wa=(wa>>1)|(wb<<31)
  return it

def _mk(K):
  R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M32)
  rm={n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in(2,6,11,13,22,25)}
  return(K,R,sp(M32),R<<32,sp(0xFFFF),sp(0xFFFF0000),rm,
         (sp(0x00FF00FF),sp(0x0F0F0F0F),sp(0x33333333),sp(0x55555555)),
         (sp(0xFF00FF00),sp(0xF0F0F0F0),sp(0xCCCCCCCC),sp(0xAAAAAAAA)),
         (sp(0x00FF),sp(0xFF00),sp(0x0F0F),sp(0xF0F0),sp(0x3333),sp(0xCCCC),sp(0x5555),sp(0xAAAA)),
         sp(CA+WTOP),sp(CE+WTOP),sp(KT+WTOP),sp(KT+WTOP+B31),
         sp(KM1+WM1),sp(KM1+WM1+DWM1),sp(KM2+WM2),sp(KM2+WM2+DWM2),
         sp(KM3),sp(KM3+DWM3),sp(KM4),sp(DWM4),sp(DWLOW),sp(B31),sp(DE18),
         sp(M32^(XA|CGM0)),sp(APM|CGV0),sp(M32^MA19),sp(A1_19),sp(A2_19),
         sp(M32^(ME20|CGM2)),sp(E1_20|CGV2),sp(E2_20|CGV2),sp(M32^ME19),sp(E1_19),sp(CGV4),(33*K+7)//8)

def _eval(S,u0,u1,u2,u3,u4,u5):
  (K,R,MK,G,L16,H16,RM,M0,M1,LM,sAT,sET,sKL,sKR,sK1L,sK1R,sK2L,sK2R,
   sK3,sK3R,sK4,sDM4,sDWL,sB31,sDE,sXM,sXV,sAM,sA1,sA2,sEM,sE1,sE2,sH9,sH1,sU4,_)=S
  l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
  r2l,r2h,r2s=RM[2];r13l,r13h,r13s=RM[13];r22l,r22h,r22s=RM[22]
  r6l,r6h,r6s=RM[6];r11l,r11h,r11s=RM[11];r25l,r25h,r25s=RM[25]
  S0=lambda x:(((x>>2)&r2l)|((x&r2h)<<r2s))^(((x>>13)&r13l)|((x&r13h)<<r13s))^(((x>>22)&r22l)|((x&r22h)<<r22s))
  S1=lambda x:(((x>>6)&r6l)|((x&r6h)<<r6s))^(((x>>11)&r11l)|((x&r11h)<<r11s))^(((x>>25)&r25l)|((x&r25h)<<r25s))
  sub=lambda a,b:((a|G)-b)&MK;add=lambda a,b:(a+b)&MK
  maj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
  def stp(an,a0,a1,a2,e0,e1,e2,e3,kw):
    t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return t1,sub(e0,t1),sub(sub(sub(t1,S1(e1)),ch(e1,e2,e3)),kw)
  def stA(an,a0,a1,a2,e0):
    t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return t1,sub(e0,t1)
  A1=(u0&sXM)|sXV;db=u1&sAM;AL2=db|sA1;AR2=db|sA2;gb=u2&sEM;EL1=gb|sE1;ER1=gb|sE2
  hb=u3&sH9;EL2=hb|sH1;ER2=hb;ER3=u4|sU4;EL3=add(ER3,sDE);AL3=u5;AR3=AL3^sB31
  ats=sub(sAT,S0(A1));T0L=sub(ats,maj(A1,AL2,AL3));T0R=sub(ats,maj(A1,AR2,AR3))
  AL4=sub(sET,T0L);AR4=sub(sET,T0R)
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
      for mk,sh,m0 in zip(ms,(8,4,2,1),M0):
        z=MK^mk;lo=(lo&mk)|(((lo|((lo>>sh)&m0))&m0)&z);hi=(hi&mk)|(((hi|((hi>>sh)&m0))&m0)&z)
    else:
      for mk,sh,m0,m1 in zip(ms,(8,4,2,1),M0,M1):
        z=MK^mk;lo=(lo&z)|(((lo|((lo&m0)<<sh))&m1)&mk);hi=(hi&z)|(((hi|((hi&m0)<<sh))&m1)&mk)
    return lo,hi

  E=R<<16;O=0
  for b in range(19):
    t=(c1>>b)&R;b1=(t<<16)-t;t=(c2>>b)&R;b2=(t<<16)-t;t=(d1>>b)&R;q1=(t<<16)-t;t=(d2>>b)&R;q2=(t<<16)-t
    ms=(b1|(b1<<16),b2|(b2<<16),q1|(q1<<16),q2|(q2<<16));t=(rhs>>b)&R;bm=(t<<16)-t
    t=(a1m>>b)&R;xm1=(t<<16)-t;t=(a1x>>b)&R;xx1=(t<<16)-t;t=(e2c>>b)&R;xc2=(t<<16)-t;t=(e2e>>b)&R;xe2=(t<<16)-t
    t=(a2m>>b)&R;xm2=(t<<16)-t;t=(a2x>>b)&R;xx2=(t<<16)-t;t=(e1c>>b)&R;xc1=(t<<16)-t;t=(e1e>>b)&R;xe1=(t<<16)-t
    A0=xm1|((L16^xm1)&xx1&((b1&l0f)|((L16^b1)&lf0)));B0=xc2|((L16^xc2)&xe2&((q2&l55)|((L16^q2)&laa)))
    C0=L16^(xm2|((L16^xm2)&xx2&((b2&l09)|((L16^b2)&l90))));D0=L16^(xc1|((L16^xc1)&xe1&((q1&l33)|((L16^q1)&lcc))))
    if(VM0>>b)&1:lo,hi=stu(E,O,A0,B0,C0,D0,bm,ms,0) if ((VV0>>b)&1)==0 else stu(E,O,A0^xx1,B0^xe2,C0^xx2,D0^xe1,bm,ms,1)
    else:l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^xx1,B0^xe2,C0^xx2,D0^xe1,bm,ms,1);lo=l0|l1;hi=h0|h1
    E=(lo&L16)|((hi&L16)<<16);O=((lo>>16)&L16)|(hi&H16)
  al=E|O
  if not al:return 0,0,0,0
  hits=[]
  def fl(lo_i,hi_i,v):
    if hi_i-lo_i==1:hits.append(lo_i);return
    md=(lo_i+hi_i)>>1;sh=(md-lo_i)*33;lv=v&((1<<sh)-1);hv=v>>sh
    if lv:fl(lo_i,md,lv)
    if hv:fl(md,hi_i,hv)
  fl(0,K,al);nnz=sy=sy2=my=0
  for idx in hits:
    sh=idx*33;ei=(E>>sh)&M32;oi=(O>>sh)&M32;cur18=(ei&0xFFFF)|((oi&0xFFFF)<<16)|((ei>>16)<<32)|((oi>>16)<<48)
    w=((a1m>>sh)&M32,(a1x>>sh)&M32,(a2m>>sh)&M32,(a2x>>sh)&M32,(e1c>>sh)&M32,(e1e>>sh)&M32,(e2c>>sh)&M32,(e2e>>sh)&M32,
       (c1>>sh)&M32,(c2>>sh)&M32,(d1>>sh)&M32,(d2>>sh)&M32,(rhs>>sh)&M32)
    y=0
    if _tail19(cur18,w,VM0,VV0):y+=_dfs_cnt(w,0)
    if _tail19(cur18,w,VM1,VV1):y+=_dfs_cnt(w,1)
    if y>0:
      nnz+=1;sy+=y;sy2+=y*y
      if y>my:my=y
  return nnz,sy,sy2,my

def main():
  trs=json.load(sys.stdin).get("trials",[]);S=_mk(K_TR);MK=S[2];nb=S[-1];out=[]
  for tr in trs:
    tid=int(tr["trial"]);raw=hashlib.shake_256(b"r40-v13g-h8-cg15:"+bytes.fromhex(tr["seed"])).digest(6*nb)
    u=[int.from_bytes(raw[j*nb:(j+1)*nb],"little")&MK for j in range(6)]
    nz,sy,sy2,my=_eval(S,*u)
    out.append({"trial":tid,"message_a_hex":"","message_b_hex":"","observations":{"n":K_TR,"sum_Y":sy,"sum_Y2":sy2,"max_Y":my,"nonzero_count":nz}})
  json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")

if __name__=="__main__":main()
