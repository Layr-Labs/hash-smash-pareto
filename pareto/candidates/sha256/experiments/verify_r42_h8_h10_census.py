import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;F=0xFFFF;HF=0xFFFF0000;VM,VV=0x455CCBB0,0x04004930;DC,KT=2048,8192
EID=b"r42-b31-h8-h10-census"
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1=(0xFF00FF00FF00FF00,0xF0F0F0F0F0F0F0F0,0xCCCCCCCCCCCCCCCC,0xAAAAAAAAAAAAAAAA)
CB=(203300000,158900000,128700000,106300000,73500000,41200000,31200000,18500000,9950000,5060000,3800000,2210000,1690000,1350000,870000,506000,383000,303000,195000,107000,60416,46592,28672,22528,14848,11776,7680,6656,5632,4608,3584)
def _ec(c,vf=1.0,bm=1.0):p=c/268435456.0;mu=p*KT;return int(math.ceil(mu+6.0*math.sqrt(max(1e-9,vf*mu*(1.0-min(0.999,p))))+2.0*bm))
EB=tuple(_ec(c) for c in CB);EEQ=_ec(2560,2.0,2.0);EF15=_ec(2048,9.0,16.0)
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
def _fw(sp,wa,vm,vv):
 if vm:return vv^1
 if sp==23:return((wa>>21)^1)&1
 if sp==25:return(wa>>17)&1
 if sp==29:return((wa>>13)^1)&1
 if sp==31:return((wa>>11)^(wa>>28)^1)&1
 return 2
def _sc(cur,w,b):
 A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b);E=(cur&F)|((cur>>16)&HF);O=((cur>>16)&F)|((cur>>32)&HF)
 if(VM>>b)&1:return _bu(E,O,A0,B0,C0,D0,bm,fs,0) if ((VV>>b)&1)==0 else _bu(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
 return _bu(E,O,A0,B0,C0,D0,bm,fs,0)|_bu(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
def _dfs(w):
 cur=1<<32;rc=[cur]+[0]*32;vl=[0]*33
 for b in range(32):
  cur=_sc(cur,w,b);rc[b+1]=cur
  if not cur:return 0,[]
 vn=rc[32];vl[32]=vn
 for b in range(31,-1,-1):
  A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b)
  if(VM>>b)&1:rv=_br(vn,A0,B0,C0,D0,bm,fs,0) if ((VV>>b)&1)==0 else _br(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  else:rv=_br(vn,A0,B0,C0,D0,bm,fs,0)|_br(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
  vn=rc[b]&rv;vl[b]=vn
 if(vl[0]&(1<<32))==0:return 0,[]
 q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,r=w;sp=wa=it=0;sk=[2]+[0]*32;rs=[]
 while it<DC and sp>=0:
  it+=1
  if sp==32:rs.append(wa);sp-=1;wa=(wa<<1)&M;continue
  pk=sk[sp];ui=pk>>6;f=_fw(sp,wa,(VM>>sp)&1,(VV>>sp)&1)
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
 return it,([] if sp>=0 else rs)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def _f14(sv,w15):
 a9,A9,a8,A8,e13,E13,e12,E12,t13,T13,t11,T11,q10,Q10,cL,cR,e11,E11=sv
 el11=(e11-w15)&M;er11=(E11-w15)&M;a7=(el11-t11)&M;A7=(er11-T11)&M
 t10=(q10-((a9&(a8|a7))|(a8&a7)))&M;T10=(Q10-((A9&(A8|A7))|(A8&A7)))&M
 u10=(cL-((e13&e12)^((M^e13)&el11)))&M;U10=(cR-((E13&E12)^((M^E13)&er11)))&M
 r14=(((A9-a9)-(_S0(A8)-_S0(a8)))-((T13-t13)-(_S1(E12)-_S1(e12))-0xffdfd000))&M
 ca1=(U10-T10-0x20c810a2)&M;ca2=(u10-t10)&M;ce1=(U10-0x20c810a2)&M;ce2=u10
 mbR=A8&A7;mxR=A8^A7;mbL=a8&a7;mxL=a8^a7;cbR=E12&er11;ceR=M^E12;cbL=e12&el11;ceL=M^e12;w14=0x8f387479
 for i in range(32):
  if i:w14^=G5[next(k for k in range(5) if(i>>k)&1)]
  if(((mbR^(mxR&((ca1-w14)&M)))+(cbL^(ceL&((ce2-w14)&M))))&M)==(((mbL^(mxL&((ca2-w14)&M)))+(cbR^(ceR&((ce1-w14)&M)))+r14)&M):return 1
 return 0
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 return(K,R,sp(M),R<<32,sp(F),sp(HF),{n:(sp((1<<(32-n))-1),sp((1<<n)-1),32-n) for n in(2,6,11,13,22,25)},
  tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555)),
  tuple(sp(x) for x in(0xFF00FF00,0xF0F0F0F0,0xCCCCCCCC,0xAAAAAAAA)),
  tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),
  tuple(sp(x) for x in(0xaadf6ec0,0x2a375b9e,0xaf53f94a,0x2f53f94a,0xacca8133,0x9bca6133,0x7a057df5,0x84037df5,0xc19bf174,0x4047aff4,0x9bdc06a7,0x20c810a2,0x81544180,B,0x7ffffe00,M^0xa2140240,0xa2140240,M^0x22140240,0x02000040,0x20140200,M^0x00082200,0x00000200,0x00082000,M^0x20040200,0x20040200)),(33*K+7)//8)
def _eval(S,u0,u1,u2,u3,u4,u5):
 K,R,MK,G,L16,H16,RM,M0,M1,LM,CS,_=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 sAT,sET,sKL,sKR,sK1L,sK1R,sK2L,sK2R,sK3,sK3R,sK4,sDM4,sDWL,sB,sDE,sXM,sXV,sAM,sA1,sA2,sEM,sE1,sE2,sH9,sH1=CS
 r2l,r2h,r2s=RM[2];r13l,r13h,r13s=RM[13];r22l,r22h,r22s=RM[22];r6l,r6h,r6s=RM[6];r11l,r11h,r11s=RM[11];r25l,r25h,r25s=RM[25]
 S0=lambda x:(((x>>2)&r2l)|((x&r2h)<<r2s))^(((x>>13)&r13l)|((x&r13h)<<r13s))^(((x>>22)&r22l)|((x&r22h)<<r22s))
 S1=lambda x:(((x>>6)&r6l)|((x&r6h)<<r6s))^(((x>>11)&r11l)|((x&r11h)<<r11s))^(((x>>25)&r25l)|((x&r25h)<<r25s))
 sb=lambda a,b:((a|G)-b)&MK;ad=lambda a,b:(a+b)&MK;mj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((MK^e)&g)
 def st(an,a0,a1,a2,e0,e1,e2,e3,kw):t1=sb(an,ad(S0(a0),mj(a0,a1,a2)));return t1,sb(e0,t1),sb(sb(sb(t1,S1(e1)),ch(e1,e2,e3)),kw)
 def sA(an,a0,a1,a2,e0):t1=sb(an,ad(S0(a0),mj(a0,a1,a2)));return t1,sb(e0,t1)
 A1=(u0&sXM)|sXV;db=u1&sAM;aL2=db|sA1;aR2=db|sA2;gb=u2&sEM;eL1=gb|sE1;eR1=gb|sE2
 hb=u3&sH9;eL2=hb|sH1;eR2=hb;eR3=u4;eL3=ad(eR3,sDE);aL3=u5;aR3=aL3^sB
 at=sb(sAT,S0(A1));tL=sb(at,mj(A1,aL2,aL3));tR=sb(at,mj(A1,aR2,aR3));aL4=sb(sET,tL);aR4=sb(sET,tR)
 eL4=sb(sb(sb(tL,S1(eL1)),ch(eL1,eL2,eL3)),sKL);eR4=sb(sb(sb(tR,S1(eR1)),ch(eR1,eR2,eR3)),sKR)
 _,aL5,eL5=st(A1,aL2,aL3,aL4,eL1,eL2,eL3,eL4,sK1L);_,aR5,eR5=st(A1,aR2,aR3,aR4,eR1,eR2,eR3,eR4,sK1R)
 _,aL6,eL6=st(aL2,aL3,aL4,aL5,eL2,eL3,eL4,eL5,sK2L);_,aR6,eR6=st(aR2,aR3,aR4,aR5,eR2,eR3,eR4,eR5,sK2R)
 _,aL7,eL7=st(aL3,aL4,aL5,aL6,eL3,eL4,eL5,eL6,sK3);_,aR7,eR7=st(aR3,aR4,aR5,aR6,eR3,eR4,eR5,eR6,sK3R)
 t4L,aL8=sA(aL4,aL5,aL6,aL7,eL4);t4R,aR8=sA(aR4,aR5,aR6,aR7,eR4);t5L,aL9=sA(aL5,aL6,aL7,aL8,eL5);t5R,aR9=sA(aR5,aR6,aR7,aR8,eR5)
 _,aL0=sA(aL6,aL7,aL8,aL9,eL6);_,aR0=sA(aR6,aR7,aR8,aR9,eR6)
 t7L=sb(aL7,ad(S0(aL8),mj(aL8,aL9,aL0)));t7R=sb(aR7,ad(S0(aR8),mj(aR8,aR9,aR0)))
 t0Lb=sb(aL8,S0(aL9));t0Rb=sb(aR8,S0(aR9));cLb=sb(sb(t4L,S1(eL5)),sK4);cRb=sb(sb(t4R,S1(eR5)),sK4)
 rhs=ad(sb(sDWL,sb(sb(cRb,cLb),sDM4)),sb(t0Rb,t0Lb))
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
 E=R<<16;O=0;bc=[0]*31;trp=0
 for b in range(14):
  b1,b2,p1,p2,bm,x0,x1,x6,x7,x2,x3,x4,x5=(((t<<16)-t) for t in(((v>>b)&R) for v in(c1,c2,d1,d2,rhs,q0,q1,q6,q7,q2,q3,q4,q5)))
  ms=tuple(z|(z<<16) for z in(b1,b2,p1,p2))
  A0=x0|((L16^x0)&x1&((b1&l0f)|((L16^b1)&lf0)));B0=x6|((L16^x6)&x7&((p2&l55)|((L16^p2)&laa)))
  C0=L16^(x2|((L16^x2)&x3&((b2&l09)|((L16^b2)&l90))));D0=L16^(x4|((L16^x4)&x5&((p1&l33)|((L16^p1)&lcc))))
  if(VM>>b)&1:lo,hi=stu(E,O,A0,B0,C0,D0,bm,ms,0) if((VV>>b)&1)==0 else stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1)
  else:l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1);lo=l0|l1;hi=h0|h1
  E=(lo&L16)|((hi&L16)<<16);O=((lo>>16)&L16)|(hi&H16)
  v=E|O;v|=(v>>16);v&=L16;v|=(v>>8);v|=(v>>4);v|=(v>>2);v|=(v>>1);bc[b]=bin(v&R).count("1");trp+=bc[b]>EB[b]
 nz=sy=s2=my=eq15=f15=mx15=f14=0;al=E|O
 if al:
  hs=[]
  def fl(lo,hi,v):
   if hi-lo==1:hs.append(lo);return
   md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
   if lv:fl(lo,md,lv)
   if hv:fl(md,hi,hv)
  fl(0,K,al)
  for ix in hs:
   sh=ix*33;ei=(E>>sh)&M;oi=(O>>sh)&M;c=(ei&F)|((oi&F)<<16)|((ei>>16)<<32)|((oi>>16)<<48)
   w=tuple((v>>sh)&M for v in(q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,rhs))
   for b in range(14,32):
    c=_sc(c,w,b)
    if not c:break
    if b<=30:bc[b]+=1
    else:
     eq15+=1;it0,rts=_dfs(w)
     if it0:nz+=1;sy+=it0;s2+=it0*it0;my=it0 if it0>my else my
     n15=len(rts)
     if n15:
      f15+=n15;mx15=n15 if n15>mx15 else mx15
      sv=tuple((v>>sh)&M for v in(aL9,aR9,aL0,aR0,eL5,eR5,eL6,eR6,t5L,t5R,t7L,t7R,t0Lb,t0Rb,cLb,cRb,eL7,eR7))
      for w15 in rts:f14+=_f14(sv,w15)
 trp+=sum(bc[b]>EB[b] for b in range(14,31))+(eq15>EEQ)+(f15>EF15)+(mx15>128)+(f14>3)
 return {"n":KT,"sum_Y":sy,"sum_Y2":s2,"max_Y":my,"nonzero_count":nz,"b0":bc[0],"b1":bc[1],"b10":bc[10],"b20":bc[20],"b30":bc[30],"eq15":eq15,"f15":f15,"f14":f14,"trips_all35":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);S=_mk(KT);MK=S[2];nb=S[-1];out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)));rt=hashlib.sha256(bytes.fromhex(str(tr["seed"]))+EID+struct.pack(">QQ",ti,0)).digest()
  raw=hashlib.shake_256(rt).digest(6*nb)
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval(S,*(int.from_bytes(raw[j*nb:(j+1)*nb],"little")&MK for j in range(6)))})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r42_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
