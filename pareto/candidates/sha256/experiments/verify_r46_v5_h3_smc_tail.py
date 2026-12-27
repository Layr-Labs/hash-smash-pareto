import bisect,hashlib,json,math,struct,sys,time
M=(1<<32)-1;N=(1<<64)-1;B=0x80000000;IMG22=0xffe03000;IMG31=0x001fb000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x356eb372;RCE=0x1c37953a;RW22=0x89104000;RW21=0x514a38ad;DW21=0xeeffe000
CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000;MA21=0x22140240;A121=0x02000040;A221=0x20140200
ME22=0x00082200;E122=0x00000200;E222=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
K6B=((1<<2)|(1<<21)|(1<<30),(1<<4)|(1<<23),1<<7,1<<10,1<<12,1<<16)
BWL10=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805)
COH=tuple(int.from_bytes(bytes.fromhex(h),"big") for h in("202612274630c001","202612274630c102","202612274630c203"))
SM_C0=int.from_bytes(bytes.fromhex("9e3779b97f4a7c15"),"big")
SM_C1=int.from_bytes(bytes.fromhex("bf58476d1ce4e5b9"),"big")
SM_C2=int.from_bytes(bytes.fromhex("94d049bb133111eb"),"big")
COH_M=int.from_bytes(bytes.fromhex("d1b54a32d192ed03"),"big")
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 M_=M
 t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k+w)&M_
 t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&(b|c))|(b&c)))&M_
 return((t1+t2)&M_,a,b,c,(d+t1)&M_,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R;M_=M
 lt1=(lh+(((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))+(lg^(le&(lf^lg)))+kc)&M_
 rt1=(rh+(((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))+(rg^(re&(rf^rg)))+kc)&M_
 return ((ld+lt1-rd-rt1)&M_)==te and ((lt1+(((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))+((la&(lb|lc))|(lb&lc)))&M_)==((rt1+(((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))+((ra&(rb|rc))|(rb&rc)))&M_)
def ex46(m):
 W=list(m);M_=M
 for t in range(16,46):
  x=W[t-2];y=W[t-15]
  W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&M_)
 return W
def c46(cv,blk):
 W=ex46(blk);s=cv
 for r in range(46): s=stp(*s,W[r],K46[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):
 st=(st+SM_C0)&N;z=((st^(st>>30))*SM_C1)&N;z=((z^(z>>27))*SM_C2)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
_PM=(0,16,0,1,0,0,8,0,8,0,2,0,0,0,1,0,4,0,0,0,4,0,32,0,16,0,0,2,0,32,0,63)
def _sg(ca,ce):
 dp=[[0]*256 for _ in range(33)]
 for s in range(4): dp[32][(s<<6)|40]=1
 for b in range(31,-1,-1):
  bca=(ca>>b)&1;bce=(ce>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1;pm=_PM[b];dn=dp[b+1];dc=dp[b]
  for s in range(4):
   sa0=bca+(s>>1);se0=bce+(s&1);ok0=(not ma or (sa0&1)==ma) and (not me or (se0&1)==ve)
   sa1=sa0+1;se1=se0+1;ok1=(not ma or (sa1&1)==ma) and (not me or (se1&1)==ve)
   n0=(((sa0>>1)<<1)|(se0>>1))<<6;n1=(((sa1>>1)<<1)|(se1>>1))<<6;sb=s<<6
   if ok0 and ok1:
    for p in range(64): dc[sb|p]=dn[n0|p]+dn[n1|(p^pm)]
   elif ok0:
    for p in range(64): dc[sb|p]=dn[n0|p]
   elif ok1:
    for p in range(64): dc[sb|p]=dn[n1|(p^pm)]
 return(ca,ce,dp)
def sw22(st,sgc):
 ca,ce,dp=sgc;tot=dp[0][0]
 if tot==0: return st,None
 st=(st+SM_C0)&N;z=((st^(st>>30))*SM_C1)&N;z=((z^(z>>27))*SM_C2)&N;r=(((z^(z>>31))&M)*tot)>>32
 w=s=p=0;PM=_PM;xa=CXA;me_=CME;ve_=CVE
 for b in range(32):
  bca=(ca>>b)&1;bce=(ce>>b)&1;ma=(xa>>b)&1;me=(me_>>b)&1;ve=(ve_>>b)&1
  sa0=bca+(s>>1);se0=bce+(s&1);dn=dp[b+1]
  c0=dn[((((sa0>>1)<<1)|(se0>>1))<<6)|p] if((not ma or (sa0&1)==ma) and (not me or (se0&1)==ve)) else 0
  if r<c0: s=((sa0>>1)<<1)|(se0>>1)
  else: r-=c0;w|=1<<b;sa1=sa0+1;se1=se0+1;s=((sa1>>1)<<1)|(se1>>1);p^=PM[b]
 return st,w
def mk_s21(u):
 A22=(RCA+RW22)&M;E22=(RCE+RW22)&M
 A21=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA21&M);gb=u[2]&(~(ME22|CM2)&M);hb=u[3]&(~ME21&M);ER19=u[4]|CM4
 def bk1(s,w,r):
  t1=(s[0]-S0(s[1])-((s[1]&s[2])^(s[1]&s[3])^(s[2]&s[3])))&M;d=(s[4]-t1)&M
  return(s[1],s[2],s[3],d,s[5],s[6],s[7],(t1-S1(s[5])-((s[5]&s[6])^((~s[5]&M)&s[7]))-K46[r]-w)&M)
 return bk1(bk1((A22,A21,db|A121,u[5],E22,gb|E122|CV2,hb|ME21,(ER19+DE20)&M),RW22,22),RW21,21),bk1(bk1((A22,A21,db|A221,u[5]^B,E22,gb|E222|CV2,hb,ER19),(RW22+B)&M,22),(RW21+DW21)&M,21)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);sm=sum(math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq) for i in range(k))
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^int.from_bytes(b"SMC465OR","big");N0=4096;BF1=32768;TW=float(N0*BF1)
 bw=ex46(BWL10);RW16,RW17,RW18,RW19,RW20=bw[16:21]
 cw9=(RW18+s0(BWL10[10]))&M;cw6=(s1(RW20)+BWL10[15])&M;cw5=(s1(RW19)+BWL10[14])&M;cw4=(s1(RW18)+BWL10[13])&M
 cw3=(s1(RW17)+BWL10[12])&M;cw2=(s1(RW16)+BWL10[11])&M;cw1=(s1(BWL10[15])+BWL10[10])&M;cw0=s1(BWL10[14])
 k23,k24,k25=K46[23],K46[24],K46[25];WEYL=2654435769;TE24=32505920;cps=[];tb0=tbe=tr46=tf31=rok=0
 for ci in range(4):
  cs=COH[0]^(((ci+1)*COH_M)&N);u=[]
  for _ in range(6): cs,z=r64(cs);u.append(z&M)
  bL,bR=mk_s21(u);s22a=[];sga=[]
  for w21 in(RW21,RW21^K6B[0],RW21^K6B[1]):
   sL=stp(*bL,w21,K46[21]);sR=stp(*bR,(w21+DW21)&M,K46[21])
   t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K46[22])&M
   sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
   if sg[2][0][0]>0:
    st,wt=sw22(st,sg)
    if wt is not None: s22a.append((w21,sL,sR));sga.append(sg)
   if len(s22a)==2: break
  if s22a and all((x[1][0]&CXA)==CXA for x in s22a): rok+=1
  cur=[];ns=len(s22a)
  for idx in range(N0):
   mi=idx%ns;w21,sL,sR=s22a[mi];st,w22=sw22(st,sga[mi])
   if w22 is None: continue
   st,w23=r32(st)
   L=stp(*stp(*sL,w22,K46[22]),w23,k23);R=stp(*stp(*sR,(w22+B)&M,K46[22]),w23,k23)
   if ((L[0]-R[0])&M)!=B or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k24,TE24): cur.append((L,R,w21,w22,w23))
  nxt=[]
  for L,R,w21,w22,w23 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R;M_=M;W_=WEYL
   ceL=(ld+lh+S1(le)+((le&lf)^((~le&M_)&lg))+k24)&M_;ceR=(rd+rh+S1(re)+((re&rf)^((~re&M_)&rg))+k24)&M_
   dc=(lc+lg-rc-rg)&M_;xefL=le^lf;xefR=re^rf;st,w0=r32(st);eL=(ceL+w0)&M_;eR=(ceR+w0)&M_
   for _ in range(BF1):
    if not((dc+((eL>>6)^(eL>>11)^(eL>>25))-((eR>>6)^(eR>>11)^(eR>>25)))&63):
     if ((dc+S1(eL)+(lf^(eL&xefL))-S1(eR)-(rf^(eR&xefR)))&M_)==0:
      w24=(eL-ceL)&M_;L2=stp(*L,w24,k24);R2=stp(*R,w24,k24)
      if chk(L2,R2,k25,0): nxt.append((L2,R2,w21,w22,w23,w24))
    eL=(eL+W_)&M_;eR=(eR+W_)&M_
  cr46=0
  for L,R,w21,w22,w23,w24 in nxt:
   st,w25=r32(st);W=[0]*10+list(BWL10[10:16])
   W[9]=(w25-s1(w23)-cw9)&M;W[8]=(w24-s1(w22)-RW17-s0(W[9]))&M;W[7]=(w23-s1(w21)-RW16-s0(W[8]))&M
   W[6]=(w22-cw6-s0(W[7]))&M;W[5]=(w21-cw5-s0(W[6]))&M;W[4]=(RW20-cw4-s0(W[5]))&M
   W[3]=(RW19-cw3-s0(W[4]))&M;W[2]=(RW18-cw2-s0(W[3]))&M;W[1]=(RW17-cw1-s0(W[2]))&M;W[0]=(RW16-cw0-W[9]-s0(W[1]))&M
   W=ex46(W)
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24,w25]: tbe+=1;continue
   okt=True
   for rs,te in((25,0),(26,B),(27,0),(28,0),(29,0)):
    L=stp(*L,W[rs],K46[rs]);R=stp(*R,W[rs],K46[rs])
    if not chk(L,R,K46[rs+1],te): okt=False;break
   if not okt: continue
   L=stp(*L,W[30],K46[30]);R=stp(*R,W[30],K46[30])
   if tuple((L[i]-R[i])&M for i in range(8))!=(0,0,0,0,0,0,0,B): continue
   L=stp(*L,W[31],K46[31]);R=stp(*R,(W[31]+B)&M,K46[31])
   if L!=R: continue
   for rq in range(32,46): L=stp(*L,W[rq],K46[rq]);R=stp(*R,W[rq],K46[rq])
   if L==R:
    cr46+=1;tr46+=1
    if d1a(W[31],B)==IMG31: tf31+=1
  cps.append(cr46/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return{"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r46_eq":tr46,"smc_f31_46r":tf31,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 M_=M;B_=B;I31=IMG31;st=s64^int.from_bytes(b"H1H2EMPG","big");NW=24;SW=1024;ND=NW*SW;cm17=cf31=cj=0
 bw=ex46(BWL10);RW16,RW17=bw[16],bw[17]
 a9,a8,a7,a6,e9,e8,e7,e6=struct.unpack(">8I",hashlib.sha256(b"r46_v5_h12_s10").digest())
 t19=(a9-S0(a8)-((a8&a7)^(a8&a6)^(a7&a6)))&M_;a5=(e9-t19)&M_
 t18=(a8-S0(a7)-((a7&a6)^(a7&a5)^(a6&a5)))&M_;a4=(e8-t18)&M_
 t17=(a7-S0(a6)-((a6&a5)^(a6&a4)^(a5&a4)))&M_;a3=(e7-t17)&M_
 t16=(a6-S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&M_;a2=(e6-t16)&M_
 t15=(a5-S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M_
 cr_base=(RW16-s1(BWL10[14])-((t19-S1(e8)-((e8&e7)^((~e8&M_)&e6))-K46[9])-t15))&M_
 k0,k1=K46[0],K46[1];tk=tuple(zip((a2,a3,a4,a5,a6,a7,a8,a9),K46[2:10]));w10,w11,w12,w13,w14,w15=BWL10[10:16]
 c16=s1(w14);c17=(s1(w15)+w10)&M_;s0_10=s0(w10);c26=(s0(w11)+w10)&M_;c27=(s0(w12)+w11)&M_;c28=(s0(w13)+w12)&M_;c29=(s0(w14)+w13)&M_;c30=(s0(w15)+w14)&M_
 for _ in range(NW):
  b0=[]
  for _ in range(16): st,x=r32(st);b0.append(x)
  cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c46(IV,b0)
  ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M_)&cv6))+k0)&M_
  ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M_;ce0=(cv3+ct10)&M_;cr=(cr_base+cv6+k1)&M_
  ab0=cv0&cv1_;axb0=cv0^cv1_;exf0=cv4^cv5
  for j in range(SW):
   w0=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0)&M_;e0=(ce0+w0)&M_
   s0a=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&M_
   s1e=(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&M_
   mja=ab0^(axb0&a0);che=cv5^(e0&exf0)
   r16=(cr+s0a+mja+s1e+che-w0)&M_;er16=(r16&7)==0;w1=(j^1515870810)&M_
   t1b=(cv6+s1e+che+k1+w1)&M_;sa=(t1b+s0a+mja)&M_;sb,sc,sd,se,sf,sg,sh=a0,cv0,cv1_,(cv2+t1b)&M_,e0,cv4,cv5;ws=[]
   for ti,ki in tk:
    t1=(ti-(((sa>>2)|(sa<<30))^((sa>>13)|(sa<<19))^((sa>>22)|(sa<<10)))-((sa&(sb|sc))|(sb&sc)))&M_
    ws.append((t1-sh-(((se>>6)|(se<<26))^((se>>11)|(se<<21))^((se>>25)|(se<<7)))-(sg^(se&(sf^sg)))-ki)&M_);sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&M_,sc,sb,sa,ti
   w2,w3,w4,w5,w6,w7,w8,w9=ws
   w16=(c16+w9+(((w1>>7)|(w1<<25))^((w1>>18)|(w1<<14))^(w1>>3))+w0)&M_
   w17=(c17+(((w2>>7)|(w2<<25))^((w2>>18)|(w2<<14))^(w2>>3))+w1)&M_
   w18=((((w16>>17)|(w16<<15))^((w16>>19)|(w16<<13))^(w16>>10))+w11+(((w3>>7)|(w3<<25))^((w3>>18)|(w3<<14))^(w3>>3))+w2)&M_
   w19=((((w17>>17)|(w17<<15))^((w17>>19)|(w17<<13))^(w17>>10))+w12+(((w4>>7)|(w4<<25))^((w4>>18)|(w4<<14))^(w4>>3))+w3)&M_
   w20=((((w18>>17)|(w18<<15))^((w18>>19)|(w18<<13))^(w18>>10))+w13+(((w5>>7)|(w5<<25))^((w5>>18)|(w5<<14))^(w5>>3))+w4)&M_
   w21=((((w19>>17)|(w19<<15))^((w19>>19)|(w19<<13))^(w19>>10))+w14+(((w6>>7)|(w6<<25))^((w6>>18)|(w6<<14))^(w6>>3))+w5)&M_
   w22=((((w20>>17)|(w20<<15))^((w20>>19)|(w20<<13))^(w20>>10))+w15+(((w7>>7)|(w7<<25))^((w7>>18)|(w7<<14))^(w7>>3))+w6)&M_
   w23=((((w21>>17)|(w21<<15))^((w21>>19)|(w21<<13))^(w21>>10))+w16+(((w8>>7)|(w8<<25))^((w8>>18)|(w8<<14))^(w8>>3))+w7)&M_
   w24=((((w22>>17)|(w22<<15))^((w22>>19)|(w22<<13))^(w22>>10))+w17+(((w9>>7)|(w9<<25))^((w9>>18)|(w9<<14))^(w9>>3))+w8)&M_
   w25=((((w23>>17)|(w23<<15))^((w23>>19)|(w23<<13))^(w23>>10))+w18+s0_10+w9)&M_
   w26=((((w24>>17)|(w24<<15))^((w24>>19)|(w24<<13))^(w24>>10))+w19+c26)&M_
   w27=((((w25>>17)|(w25<<15))^((w25>>19)|(w25<<13))^(w25>>10))+w20+c27)&M_
   w28=((((w26>>17)|(w26<<15))^((w26>>19)|(w26<<13))^(w26>>10))+w21+c28)&M_
   w29=((((w27>>17)|(w27<<15))^((w27>>19)|(w27<<13))^(w27>>10))+w22+c29)&M_
   w30=((((w28>>17)|(w28<<15))^((w28>>19)|(w28<<13))^(w28>>10))+w23+c30)&M_
   w31=((((w29>>17)|(w29<<15))^((w29>>19)|(w29<<13))^(w29>>10))+w24+(((w16>>7)|(w16<<25))^((w16>>18)|(w16<<14))^(w16>>3))+w15)&M_
   e1=int(er16 and ((w17^RW17)&3)==0);w31h=w31>>31;e2=int(not(((w31>>6)^(w31>>8)^w31h)&1) and ((w31>>1)^(w31>>24)^w31h)&1 and ((w31>>29)^(w31>>22)^w31h)&1);cm17+=e1;cf31+=e2
   if e1 and e2: cj+=1
 b0=[]
 for _ in range(16): st,x=r32(st);b0.append(x)
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c46(IV,b0);st,t16=r32(st);t16&=65535;t12=t16&4095
 ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M_)&cv6))+k0)&M_
 ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M_;ce0=(cv3+ct10)&M_;cr=(cr_base+cv6+k1)&M_
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();sadd=s24.add;c24=h16=h12=0
 for j in range(32768):
  w0p=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0p)&M_;e0=(ce0+w0p)&M_
  v=(cr+((((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&M_)+(ab^(axb&a0))+((((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&M_)+(cv5^(e0&exf))-w0p)&M_
  v24=v&16777215;h16+=(v&65535)==t16;h12+=(v&4095)==t12
  if v24 in s24: c24+=1
  else: sadd(v24)
 return{"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_m17_cnt":cm17,"h2_f31_cnt":cf31,"h2_joint_cnt":cj,"h2_exp_prod":round((cm17*cf31)/float(ND),2),"h2_cp99_rat_lo":round(_cp99_lo(cj,ND)*256.0,4),"complete":int(ND>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sg_ref=_sg(RCA,RCE);to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode()).digest()[:8],"little")
  if tid==0: obs=rsmc(st);obs.update(rh12(st))
  else:
   u=[]
   for _ in range(6): st,x=r32(st);u.append(x)
   bL,bR=mk_s21(u);st,km=r32(st);w22=None;sL=sR=None
   if (tid&7)==0:
    for off in range(64):
     m=(km+off)&63;w21=RW21
     for kb in range(6):
      if (m>>kb)&1: w21^=K6B[kb]
     sL=stp(*bL,w21,K46[21]);sR=stp(*bR,(w21+DW21)&M,K46[21])
     t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K46[22])&M
     sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
     if sg[2][0][0]>0:
      st,w22=sw22(st,sg)
      if w22 is not None: break
   else:
    sL=stp(*bL,RW21,K46[21]);sR=stp(*bR,(RW21+DW21)&M,K46[21]);st,w22=sw22(st,sg_ref)
   st,w23=r32(st)
   L=stp(*stp(*sL,w22,K46[22]),w23,K46[23]);R=stp(*stp(*sR,(w22+B)&M,K46[22]),w23,K46[23])
   ok23=int(((L[0]-R[0])&M)==B and L[4]==R[4]);obs={"r23_det_ok":ok23,"complete":ok23}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v5_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
