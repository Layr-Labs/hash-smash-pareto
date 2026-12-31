import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
DW14=(0x7EABBE80,0x7ECBBE80,0x80ABBE80,0x80CBBE80)
DW5=tuple((-x)&M for x in DW14)
DW15,DW13,DW11,DW16,DW17=0x09FE0000,0x20C810A2,0x0C03B9A8,0xEEFFE000,0x80000000
DW12_4=(0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
DS0_W12_TGT,B7_A18,B7_E18,R7,R6=0xF3FC4658,0xAADF6EC0,0x2A375B9E,0x9F925B84,0xFD0C39AD
CXA,CME,CVE=0xA2140240,0x201C2000,0x20140000
F13_A_T=struct.unpack(">12I",bytes.fromhex("8f387c788f3a7c788fbc7c788f3a74798f3874798fbe7479cfb87e7ccfba7e7ccf3c7e7ccfba767dcfb8767dcf3e767d"))
F13_B_T=struct.unpack(">12I",bytes.fromhex("0f3a78700fbc78700fbe78700f3870710fbe70710fbc70714fba7a744f3c7a744f3e7a744fb872754f3e72754f3c7275"))
F13_A_TGT,F13_B_TGT=(0x003F6000,0x003FE000,0x00406000),(0x003FA000,0x00402000,0x0040A000)
F13_REPS=struct.unpack(">8I",bytes.fromhex("8f387c788f3a7479cfb87e7ccfba767d0f3a78700f3870714fba7a744fb87275"))
CONST_PIN="3bd0529e15c36aeacc3d77aed906c309296929e418ac3d3f749bc2d0e09f2100"
NCO,CSC,NF12,NC1=8,32768,1024,4096
SUP_HI=(0x3FFE,0x4001,0xBFFE,0xC001);SUP_LO=(0x7BBF,0x7C3F,0x83BF,0x843F)
def ror(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
PIN_OK=1 if hashlib.sha256(b"".join(struct.pack(">I",x)for x in IV+K+(CXA,CME,CVE)+F13_A_T+F13_B_T)).hexdigest()==CONST_PIN else 0
def step_bwd(st,w,k):
 a1,a0,b0,c0,e1,e0,f0,g0=st;t1=(a1-(S0(a0)+maj(a0,b0,c0)))&M
 return(a0,b0,c0,(e1-t1)&M,e0,f0,g0,(t1-S1(e0)-ch(e0,f0,g0)-k-w)&M)
def _ex(w):
 f0=s0;f1=s1
 for i in range(16,41):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def _cr(cv,w,lo,hi,wk=False):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&M;t2=(S0(a)+maj(a,b,c))&M
  h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return a,b,c,d,e,f,g,h
def _c41(cv,w,wk=False):
 if not wk:_ex(w)
 a,b,c,d,e,f,g,h=_cr(cv,w,0,41,wk)
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
_PW=[0x80000000]+[0]*14+[1024]+[0]*25;_ex(_PW);PWK=tuple((K[i]+_PW[i])&M for i in range(41))
def _cLp(cv1,w,s15,w15):
 w[15]=w15;_ex(w);a,b,c,d,e,f,g,h=_cr(s15,w,15,41)
 cv2=((cv1[0]+a)&M,(cv1[1]+b)&M,(cv1[2]+c)&M,(cv1[3]+d)&M,(cv1[4]+e)&M,(cv1[5]+f)&M,(cv1[6]+g)&M,(cv1[7]+h)&M)
 return(cv2[7]+_cr(cv2,None,0,41,True)[7])&1
def _fips_kat():
 b0=[(0x11111111*(i+1))&M for i in range(16)]+[0]*25;b1=[(0x01020304+i)&M for i in range(16)]+[0]*25
 cv1=_c41(IV,b0);cv2=_c41(cv1,b1);td=_c41(cv2,None,True);s15=_cr(cv1,b1,0,15)
 return 1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and _cLp(cv1,b1,s15,b1[15])==(td[7]&1))else 0
FIPS_KAT=_fips_kat()
def bcn(dcb,ch13,mj9p,ch13p,mj9,u):
 u0,u1,u2=u&1,(u>>1)&1,(u>>2)&1;nch,nmj=ch13p^1,mj9^1;p1=dcb^ch13;s1v=p1^mj9p
 c1=(dcb&ch13)|(p1&mj9p);c2=(nch&nmj)|((nch^nmj)&u0);q=c1^c2;t0,t1=q^s1v,(c1&c2)|(q&s1v)
 nu0,t2=t0^u1,t0&u1;r=t1^t2
 return nu0|((r^u2)<<1)|(((t1&t2)|(r&u2))<<2)
W14_CODE=tuple(-1 if b in(4,5,8,11,14,26)else(-2 if b in(7,9,15,18,19,22,30)else(0 if b not in(23,25,29,31)else b))for b in range(32))
W15_CODE=tuple(-2 if b==17 else(-1 if b in(25,27)else(0 if b not in(4,14,16,19,21,23,26,28,29,31)else b))for b in range(32))
CEQ_OK=[False]*160;CEQ_NU=[0]*160
for _u in range(5):
 _c=_u-2
 for _dcb in(0,1):
  for _c13 in(0,1):
   for _m9p in(0,1):
    for _c13p in(0,1):
     for _m9 in(0,1):
      _idx=((((_u<<1)|_dcb)<<1|_c13)<<1|_m9p)<<2|(_c13p<<1)|_m9
      _ref=_dcb+_c13+_m9p-_c13p-_m9+_c
      if not(_ref&1):CEQ_OK[_idx]=True;CEQ_NU[_idx]=(_ref>>1)+2
CEQ_OK,CEQ_NU=tuple(CEQ_OK),tuple(CEQ_NU)
SH=tuple(1<<i for i in range(32))
def _chk_inv():
 cu=1
 for ceq in range(-2,3):
  u=ceq+2
  for dcb in(0,1):
   for c13 in(0,1):
    for m9p in(0,1):
     for c13p in(0,1):
      for m9 in(0,1):
       ref=dcb+c13+m9p-c13p-m9+ceq
       if(dcb^c13^m9p^c13p^m9^(u&1))!=(ref&1):cu=0
       if not(ref&1)and bcn(dcb,c13,m9p,c13p,m9,u)!=(ref>>1)+2:cu=0
 fs=set();fo=1
 for bases,tgts in((F13_A_T,F13_A_TGT),(F13_B_T,F13_B_TGT)):
  for c in range(4):
   lo7=bases[c*3]&127
   for ti in range(3):
    base=bases[c*3+ti]
    for g in range(4):
     w=base^(0x80 if(g&1)else 0)^(0x440000 if(g&2)else 0)
     if(w&127)!=lo7 or((s0((w+DW13)&M)-s0(w))&M)!=tgts[ti]:fo=0
     fs.add(w)
 f96=1 if(fo and len(fs)==96)else 0
 tw4=1;B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);E3=B6[:3]+B6[4:]
 for dw,(b0,e0)in((0x0c03b9a8,(0xbd2c2929,None)),(0x0c03c9a8,(0xbd0c2929,None)),(0xec03b968,(0xbd2ca929,0xbd29a929)),(0xec03c968,(0xbd0ca929,0xbd09a929))):
  ws={b0^sum(B6[i]for i in range(6)if(m>>i)&1)for m in range(64)}
  if e0:ws|={e0^sum(E3[i]for i in range(5)if(m>>i)&1)for m in range(32)}
  if len(ws)!=(96 if e0 else 64)or any(((s1((w+DW16)&M)-s1(w))&M)!=((-dw)&M)or((s0((w+DW16)&M)-s0(w))&M)!=((-DW15)&M)for w in ws):tw4=0
 return cu,f96,tw4
CEQ_U_OK,F13_96_OK,TW4_OK=_chk_inv()
_RB=[0]*70;_RW=[0]*70;_RS=[0]*70
def ria(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,nb):
 sb=_RB;sw=_RW;ss=_RS;sb[0]=0;sw[0]=0;ss[0]=0x10;sp=1;sols=[];sh_t=SH
 while sp:
  sp-=1;b=sb[sp];w=sw[sp];st=ss[sp]
  if b==nb:sols.append(w);continue
  bwc=st&1;cye=(st>>1)&1;bwka=(st>>2)&1;ceq=((st>>3)&7)-2;wb=st>>6
  if wb==0:sb[sp]=b;sw[sp]=w;ss[sp]=st|64;sp+=1
  cb=(C>>b)&1;deb=(dE>>b)&1
  gb=cb^wb^bwc;nbwc=((cb^1)&(wb|bwc))|(wb&bwc)
  gpb=gb^deb^cye;ncye=(gb&deb)|(gb&cye)|(deb&cye)
  c0=gb^(((E>>b)&1)&(((F>>b)&1)^gb));c1=gpb^(((Ep>>b)&1)&(((Fp>>b)&1)^gpb))
  kab=(Ka>>b)&1;ab=gb^kab^bwka;nbwka=((gb^1)&(kab|bwka))|(kab&bwka)
  if hm:
   n_b=(N>>b)&1;npb=(Np>>b)&1
   s=c1-c0-(npb^((((Mp>>b)&1)^npb)&(ab^npb)))+(n_b^((((Mv>>b)&1)^n_b)&(ab^n_b)))-((tgt>>b)&1)+ceq
  else:s=c1-c0-((tgt>>b)&1)+ceq
  if s&1:continue
  sb[sp]=b+1;sw[sp]=w|(sh_t[b]if wb else 0);ss[sp]=nbwc|(ncye<<1)|(nbwka<<2)|(((s>>1)+2)<<3);sp+=1
 return sols
def _b11(S,P):
 A,B,C,D,E,F,G,H=S;a,b,c,d,e,f,g,h=P
 t5=(A-(S0(B)+maj(B,C,D)))&M;T5=(a-(S0(b)+maj(b,c,d)))&M;X=(E-t5)&M;x=(e-T5)&M
 c5=(t5-S1(F)-ch(F,G,H)-K[15])&M;C5=(T5-S1(f)-ch(f,g,h)-K[15])&M
 t4=(B-(S0(C)+maj(C,D,X)))&M;T4=(b-(S0(c)+maj(c,d,x)))&M;Y=(F-t4)&M;y=(f-T4)&M
 c4=(t4-S1(G)-K[14])&M;C4=(T4-S1(g)-K[14])&M
 t3=(C-(S0(D)+maj(D,X,Y)))&M;T3=(c-(S0(d)+maj(d,x,y)))&M;Z=(G-t3)&M;z=(g-T3)&M
 t2=(D-(S0(X)+maj(X,Y,Z)))&M;T2=(d-(S0(x)+maj(x,y,z)))&M;Q=(H-t2)&M;q=(h-T2)&M
 t1=(X-(S0(Y)+maj(Y,Z,Q)))&M;T1=(x-(S0(y)+maj(y,z,q)))&M
 return c5,C5,c4,C4,t3,T3,t2,T2,t1,T1,Z,z,Q,q,Y,y,G,g,H,h
def cf13(S16,S16p,w15,w14,br):
 C15,C15p,C14,C14p,p3,q3,p2,q2,p1,q1,A10,A10p,A9,A9p,A11,A11p,E14,E14p,E13,E13p=_b11(S16,S16p)
 C13_b,C13p_b=(p3-S1(E13)-K[13])&M,(q3-S1(E13p)-K[13])&M
 e12,e12p=(C15-w15)&M,(C15p-((w15+DW15)&M))&M
 e11=(C14-ch(E14,E13,e12)-w14)&M;e11p=(C14p-ch(E14p,E13p,e12p)-((w14+DW14[br])&M))&M
 c13,c13p=(C13_b-ch(E13,e12,e11))&M,(C13p_b-ch(E13p,e12p,e11p))&M
 a8,a8p=(e12-p1)&M,(e12p-q1)&M
 t1_10=(A11-(S0(A10)+maj(A10,A9,a8)))&M;t1_10p=(A11p-(S0(A10p)+maj(A10p,A9p,a8p)))&M
 a7,a7p=(e11-t1_10)&M,(e11p-t1_10p)&M
 ka6=(A10-(S0(A9)+maj(A9,a8,a7)))&M;ka6p=(A10p-(S0(A9p)+maj(A9p,a8p,a7p)))&M
 eq_ok=((c13p-c13-DW13+S0(A9p)-A10p-S0(A9)+A10+maj(A9p,a8p,a7p)-maj(A9,a8,a7)-DW5[br])&M)==0
 dC12_b=((q2-S1(e12p))-(p2-S1(e12))-DW12_4[0])&M
 dK8=((S0(a8p)-A9p)-(S0(a8)-A9))&M;hits=0
 for rep in F13_REPS:
  e10,e10p=(c13-rep)&M,(c13p-((rep+DW13)&M))&M;a6,a6p=(e10-ka6)&M,(e10p-ka6p)&M
  dE9=(dC12_b-(ch(e12p,e11p,e10p)-ch(e12,e11,e10)))&M
  if((dE9+dK8+(maj(a8p,a7p,a6p)-maj(a8,a7,a6)))&127)==0:hits+=1
 return hits,eq_ok
_BRW=[None]*32;_CW=[0]*41
def r1o(u0,u1,u2,u3,u4,u5,step_cap):
 A16=(u0&(~(CXA|0x58A91495)&M))|(CXA|0x50081084)
 db=u1&(~0x22140240&M);AL15,AR15=db|0x02000040,db|0x20140200
 gb=u2&(~(0x00082200|0x50A11494)&M);EL16,ER16=gb|0x40001284,gb|0x40083084
 hb=u3&(~0x20040200&M);ER14=u4|0x40000200;EL14=(ER14+0x7FFFFE00)&M
 S18=(B7_A18,A16,AL15,u5,B7_E18,EL16,hb|0x20040200,EL14)
 S18p=(B7_A18,A16,AR15,u5^DW17,B7_E18,ER16,hb,ER14)
 S16=step_bwd(step_bwd(S18,R7,K[17]),R6,K[16])
 S16p=step_bwd(step_bwd(S18p,R7^DW17,K[17]),(R6+DW16)&M,K[16])
 C15,C15p,C14,C14p,p3,q3,p2,q2,p1,q1,A10,A10p,A9,A9p,A11,A11p,E14,E14p,E13,E13p=_b11(S16,S16p)
 dC13=((q3-S1(E13p))-(p3-S1(E13))-DW13)&M
 K10,K10p=(S0(A10)-A11)&M,(S0(A10p)-A11p)&M
 base=dC13+((S0(A9p)-A10p)-(S0(A9)-A10))
 d0=(base-DW5[0])&M;d1=(base-DW5[1])&M;d2=(base-DW5[2])&M;d3=(base-DW5[3])&M
 dw14_0,dw14_1,dw14_2,dw14_3=DW14;brw=_BRW
 for b in range(32):
  brw[b]=((C15>>b)&1,(C15p>>b)&1,(p1>>b)&1,(q1>>b)&1,(C14>>b)&1,(C14p>>b)&1,(K10>>b)&1,(K10p>>b)&1,(E14>>b)&1,(E14p>>b)&1,(E13>>b)&1,(E13p>>b)&1,(A10>>b)&1,(A10p>>b)&1,(A9>>b)&1,(A9p>>b)&1,(DW15>>b)&1,((d0>>b)&1)|(((d1>>b)&1)<<1)|(((d2>>b)&1)<<2)|(((d3>>b)&1)<<3),((dw14_0>>b)&1)|(((dw14_1>>b)&1)<<1)|(((dw14_2>>b)&1)<<2)|(((dw14_3>>b)&1)<<3))
 w15c=W15_CODE;w14c=W14_CODE;nu_t=CEQ_NU;sh_t=SH;brw=_BRW
 leaves=[];steps=0;stack=[(0,0,0,0,0,0,0,0,0,0,0,0,0,2)]
 while stack:
  if steps>=step_cap:break
  b,w15,w14,c2,w5,c2p,a8,a8p,b1_,w4,b1p,a7_,a7p,cu=stack.pop()
  if b==32:leaves.append((w15,w14));continue
  if b>20:
   b1=((w14>>20)&1)^1;b0=(((w14>>24)&1)^1)if b>24 else 0;br=(b0<<1)|b1
  else:b0=b1=br=0
  c15b,c15pb,t11b,t11pb,c14b,c14pb,k10b,k10pb,e14b,e14pb,e13b,e13pb,a10b,a10pb,a9b,a9pb,dw15b,dcm,dwm=brw[b]
  dcb=(dcm>>br)&1;dw14b=(dwm>>br)&1
  wc=w15c[b]
  if wc==0:r15=(0,1)
  elif wc==-2:r15=(1,)
  elif wc==-1:r15=(0,)
  elif b==4 or b==21:r15=((w15&1)^1,)
  elif b==14:r15=(((w15>>10)&1)^1,)
  elif b==16:r15=(((w15>>12)&1)^1,)
  elif b==19:r15=((w15>>10)&1,)
  elif b==23:r15=(((w15>>6)&1)^b1,)
  elif b==26:r15=(((w15>>16)^(w15>>23)^(w15>>24))&1,)
  elif b==28:r15=(((w15>>13)&1)^1,)
  elif b==29:r15=((w15>>8)&1,)
  else:r15=(((w15>>10)&1)^b0,)
  c14k=w14c[b]
  if c14k==0:r14=(0,1)
  elif c14k==-1:r14=(0,)
  elif c14k==-2:r14=(1,)
  elif b==23:r14=(((w14>>12)&1)^1,)
  elif b==25:r14=((w14>>10)&1,)
  elif b==29:r14=(((w14>>10)&1)^1,)
  else:r14=(((w14>>10)^(w14>>27)^1)&1,)
  sh=sh_t[b];nb=b+1;par0=(cu^dcb)&1;bix=((cu<<1)|dcb)<<4
  for b15 in r15:
   if steps>=step_cap:break
   steps+=1
   sw15p=b15+dw15b+w5;w15pb,nw5=sw15p&1,sw15p>>1
   e12b=c15b^b15^c2;nc2=((c15b^1)&(b15|c2))|(b15&c2)
   e12pb=c15pb^w15pb^c2p;nc2p=((c15pb^1)&(w15pb|c2p))|(w15pb&c2p)
   a8b=e12b^t11b^a8;na8=((e12b^1)&(t11b|a8))|(t11b&a8)
   a8pb=e12pb^t11pb^a8p;na8p=((e12pb^1)&(t11pb|a8p))|(t11pb&a8p)
   ch14=e12b^(e14b&(e13b^e12b));ch14p=e12pb^(e14pb&(e13pb^e12pb))
   mj10=a9b^((a10b^a9b)&(a8b^a9b));mj10p=a9pb^((a10pb^a9pb)&(a8pb^a9pb))
   nw15=w15|sh if b15 else w15
   for b14 in r14:
    sw14p=b14+dw14b+w4;w14pb,nw4=sw14p&1,sw14p>>1
    s11=ch14+b14+b1_;e11b,nb1=(c14b^s11)&1,(s11+1-c14b)>>1
    s11p=ch14p+w14pb+b1p;e11pb,nb1p=(c14pb^s11p)&1,(s11p+1-c14pb)>>1
    sa7=e11b+k10b+mj10+a7_;a7b,na7=sa7&1,sa7>>1
    sa7p=e11pb+k10pb+mj10p+a7p;a7pb,na7p=sa7p&1,sa7p>>1
    ch13=e11b^(e13b&(e12b^e11b));ch13p=e11pb^(e13pb&(e12pb^e11pb))
    mj9=a8b^((a9b^a8b)&(a7b^a8b));mj9p=a8pb^((a9pb^a8pb)&(a7pb^a8pb))
    if(par0^ch13^mj9p^ch13p^mj9):continue
    stack.append((nb,nw15,w14|sh if b14 else w14,nc2,nw5,nc2p,na8,na8p,nb1,nw4,nb1p,na7,na7p,nu_t[bix|(ch13<<3)|(mj9p<<2)|(ch13p<<1)|mj9]))
 return S16,S16p,steps,leaves
def run_trial(seed_hex):
 z=int.from_bytes(hashlib.sha256(seed_hex.encode("utf-8")).digest()[:8],"big");M64=0xFFFFFFFFFFFFFFFF
 def ru():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&M64;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&M64
  t=((t^(t>>27))*0x94D049BB133111EB)&M64
  return(t^(t>>31))&M
 cu_ok,f13_96_ok,tw4_ok=CEQ_U_OK,F13_96_OK,TW4_OK
 ws_s=ws_m=eq_s=f3_s=lb_=0;br_cnt=[0,0,0,0]
 for _ in range(NCO):
  S16,S16p,ws,leaves=r1o(ru(),ru(),ru(),ru(),ru(),ru(),CSC)
  ws_s+=ws;ws_m+=ws*ws;eq_s+=len(leaves)
  for w15,w14 in leaves:
   br=((((w14>>24)&1)^1)<<1)|(((w14>>20)&1)^1);br_cnt[br]+=1
   if((s0((w15+DW15)&M)-s0(w15))&M)!=((-DW14[br])&M):lb_+=1
   if((s0((w14+DW14[br])&M)-s0(w14))&M)!=((-DW13)&M):lb_+=1
   fh,eo=cf13(S16,S16p,w15,w14,br);f3_s+=fh
   if not eo:lb_+=1
 f12_hits=[0,0,0,0]
 for di in range(4):
  dw12=DW12_4[di];hc=0
  for _ in range(NF12):
   w12=ru()
   if((s0((w12+dw12)&M)-s0(w12))&M)==DS0_W12_TGT:hc+=1
  f12_hits[di]=hc
 c1_hits=0;sh_set=SUP_HI;sl_set=SUP_LO
 for _ in range(NC1):
  w11=ru();d=(s0((w11+DW11)&M)-s0(w11))&M
  if(d>>16)in sh_set and(d&0xFFFF)in sl_set:c1_hits+=1
 rch_bad=rch_sols=0
 for i in range(12):
  E,Ep,F,Fp=ru()&1023,ru()&1023,ru()&1023,ru()&1023;C,dE,Mv,Mp=ru()&1023,ru()&1023,ru()&1023,ru()&1023
  N,Np,Ka,tgt=ru()&1023,ru()&1023,ru()&1023,ru()&1023;hm=i&1
  sols=ria(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,10);bf=[]
  if hm:
   xm=Mv^N;xp=Mp^Np
   for w in range(1024):
    g=(C-w)&1023;gp=(g+dE)&1023;a=(g-Ka)&1023
    if((((gp^(Ep&(Fp^gp)))-(g^(E&(F^g))))-((Np^(xp&(a^Np)))-(N^(xm&(a^N)))))&1023)==tgt:bf.append(w)
  else:
   for w in range(1024):
    g=(C-w)&1023;gp=(g+dE)&1023
    if(((gp^(Ep&(Fp^gp)))-(g^(E&(F^g))))&1023)==tgt:bf.append(w)
  if set(sols)!=set(bf)or len(sols)!=len(bf):rch_bad+=1
  rch_sols+=len(sols)
 for hm in(0,1):
  fm=0
  while bin(fm).count("1")<5:fm|=1<<(ru()&31)
  if hm==0:E,F,Ep,Fp=fm,M,M,0;Mv,Mp,N,Np=ru(),ru(),ru(),ru()
  else:E,F,Ep,Fp=M,0,M,0;Mv,N,Mp,Np=fm,M,0,0
  Ka,C,dE,w0=ru(),ru(),0x80000000,ru();g0=(C-w0)&M;gp0,a0=(g0+dE)&M,(g0-Ka)&M
  tgt=((ch(Ep,Fp,gp0)-ch(E,F,g0))-hm*(maj(Mp,Np,a0)-maj(Mv,N,a0)))&M
  sols=ria(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,32)
  if w0 not in sols or len(sols)!=32:rch_bad+=1
  for w in sols:
   g=(C-w)&M;gp,a=(g+dE)&M,(g-Ka)&M
   if(((ch(Ep,Fp,gp)-ch(E,F,g))-hm*(maj(Mp,Np,a)-maj(Mv,N,a)))&M)!=tgt:rch_bad+=1
  rch_sols+=len(sols)
 b0=[ru()for _ in range(16)];b1a=[ru()for _ in range(16)];w=_CW
 for i in range(16):w[i]=b0[i]
 cv1=_c41(IV,w)
 for i in range(15):w[i]=b1a[i]
 s15=_cr(cv1,w,0,15);o15=b1a[15];pa=_cLp(cv1,w,s15,o15)
 msg_a=struct.pack(">32I",*(b0+b1a)).hex();msg_b=None
 for ctr in range(1,16):
  b1a[15]=(o15^ctr)&M
  if _cLp(cv1,w,s15,b1a[15])==pa:msg_b=struct.pack(">32I",*(b0+b1a)).hex();break
 all_ok=1 if(PIN_OK and FIPS_KAT and cu_ok and f13_96_ok and tw4_ok and lb_==0 and rch_bad==0 and ws_s>=1)else 0
 obs={"const_pin_ok":PIN_OK,"ceq_u_ok":cu_ok,"f13_96_ok":f13_96_ok,"tw4_ok":tw4_ok,"cal_w15_sum":ws_s,"cal_w15_m2":round(ws_m/float(NCO),2),"cal_eq14_sum":eq_s,"cal_eq14_br_max":max(br_cnt),"cal_f13_lo7_pass":f3_s,"leaf_bad":lb_,"f12_hi_sum":f12_hits[0]+f12_hits[2],"f12_lo_sum":f12_hits[1]+f12_hits[3],"c1_hits":c1_hits,"rch_bad":rch_bad,"rch_sols":rch_sols,"all_ok":all_ok}
 return(msg_a if(msg_b and all_ok)else None),(msg_b if all_ok else None),obs
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 n=len(out)
 if n>=64 and(sum(x["observations"]["cal_w15_sum"]for x in out)<4000*n or sum(x["observations"]["cal_eq14_sum"]for x in out)<6*n or sum(x["observations"]["cal_f13_lo7_pass"]for x in out)<1 or any(x["observations"]["leaf_bad"]for x in out)):
  for x in out:x["observations"]["all_ok"]=0;x["message_a_hex"]=x["message_b_hex"]=None
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
