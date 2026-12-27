import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r47-p10-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW23=0x00000040;RW22=0xEA6D586F;RW21=0x011B2504;RW20=0xB2DE7693;RW19=0x77359563;RW18=0x43EDB8CA;RW17=0x391C2CCA;RW16=0x44000944
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA22=0x22140240;A1_22=0x02000040;A2_22=0x20140200;ME23=0x00082200;E1_23=0x00000200;E2_23=0x00082000;ME22=0x20040200;DE21=0x7FFFFE00
DW22=0xEEFFE000;DW21=0x09FE0000;DW20=0x812C3E80;DW19=0x1EED0FBE;DW18=0xB48FDFE5;DW10=0xCADA62E5;IMG23=0xFFE05000
DEN=34359738368.0;SG_REF=202752.0;MITM_POP=10162.0;MITM_SZ=16384.0
R47_G_WIN=105705694746155020847290465734722936000
LAM_LCB=36.000000
EXP_PANEL_SHA="eddee0f75f89b1db40495e521f790a61ded6d8e779c4806a1a1a508a117cccbf"
PANEL_B64="eNotlFtz2kAMhfVYLrbX2KZhOv17bZp0GgqkAcLN3JwQaEhI+9Tpb+2nUx40a2mlI+lI65E1rbLUviMTa9ncYltZ3V6sbVMLdo9tawn2hi2QR/yG+PzFfsc5wWdshW3Qv+HnZ4V9Cu7QatzXbYk+Q78n9kFnTbgbe29ri2yPzXG7yBWyA+cW2xN+S+FH4FxQQ5NagpXovywHq7Ce8FPwg/1ERuCe0PtgPPI94bzE/w7fW8UW+ASwE2wJfbfRG0jTrrF38R0ppk5tCd8ROEHnK32ckCvsK8vsQA0l8T3q7IvHDD2xP3yPqffZPlJTTp6cXnNxOAZrSl0z64Abq9cjcV/B7yPO1Qs+uzNfC6QkbiZOCnvju+T+AMYn8q7FQ4szEJdw16KeiLhEeX+AdymOInG0h/M9egnuGJ8+Pl/4fqOPk30gzucSqN37CsQ30NvynYFRaU4xXHiNwW60Kzn2oF1Yc384c1MRs9csAvge985+gz9Af+DOMbb0dISrofL6zHL4bVJvC58OmG14awl/S97P9LxVrpjagvhxzhbIXnzF3F+oj4F2KxV3PfEQwX2uHEPkpNg630H7ttLO+k53wPC5pcw91mx8p2/0HYPl78V3PMEvJY/XHmmXvf+55pBrp3banZr4d66P51xrONrhew0nFfmWqi0RB0/qr0G+CA4idqhGTMIM/M1F1FkgPqMO3MfiZqq3lQvDuSmZ80Y7GbNHMe+lgJNM726g2jLtq7+fse58v3zW/9+2+3W1I85/hF7Xm1nj4zvwDP6cvNX5P7DV/yMIZ6dZ5JwZGBm4kWK74iUQl6ruBfZ/slSh2g=="
FAC=float(R47_G_WIN)*(2.0**130)*(MITM_POP/MITM_SZ)*(SG_REF*0.125)/(2.0**242)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274710C001,0x202612274710C102,0x202612274710C203)
BWL10=(951715323,708616610,3788869117,4192999402,689154127,242452364,2259088190,3236872196,983691068,502486435,1087169829,2370280354,2012465334,640460541,2844873527,3430029005)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M32
d0a=lambda w,d:(_s0((w+d)&M32)-_s0(w))&M32;d1a=lambda w,d:(_s1((w+d)&M32)-_s1(w))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+k)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+k)&M32
 if((ld+lt1-rd-rt1)&M32)!=te:return False
 return((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in(0,1):
    sa=bca+u+ca;se=bce+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+ca;se=ceb+v+ce
    if((sa&mab)==mab) and((se&meb)==veb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw23(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B31)==0x11002000 and d1a(w,B31)==IMG23:return st,w
def build_core_u(u):
 A22=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA22&M32);gb=u[2]&(~ME23&M32);hb=u[3]&(~ME22&M32);ER20=u[4];AL20=u[5]
 return(RCA,A22,db|A1_22,AL20,RCE,gb|E1_23,hb|ME22,(ER20+DE21)&M32),(RCA,A22,db|A2_22,AL20^B31,RCE,gb|E2_23,hb,ER20)
def build_core_seed(st):
 u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return build_core_u(u)
def build_core(ci):
 return build_core_seed(COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&M64))
def eq19_lo4(u):
 M=M32;A23=(RCA+RW23)&M;E23=(RCE+RW23)&M;KW23L=(K47[23]+RW23)&M;KW23R=(K47[23]+RW23+B31)&M
 KW22L=(K47[22]+RW22)&M;KW22R=(K47[22]+RW22+DW22)&M;KW20L=(K47[20]+RW20)&M;KW20R=(K47[20]+RW20+DW20)&M
 A22=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA22&M);AL21=db|A1_22;AR21=db|A2_22
 gb=u[2]&(~ME23&M);EL22=gb|E1_23;ER22=gb|E2_23;hb=u[3]&(~ME22&M);EL21=hb|ME22;ER21=hb
 ER20=u[4];EL20=(ER20+DE21)&M;AL20=u[5];AR20=AL20^B31
 a23s=(A23-_S0(A22))&M;T23L=(a23s-MAJ(A22,AL21,AL20))&M;T23R=(a23s-MAJ(A22,AR21,AR20))&M
 AL19=(E23-T23L)&M;AR19=(E23-T23R)&M;EL19=(T23L-_S1(EL22)-CH(EL22,EL21,EL20)-KW23L)&M;ER19=(T23R-_S1(ER22)-CH(ER22,ER21,ER20)-KW23R)&M
 T22L=(A22-_S0(AL21)-MAJ(AL21,AL20,AL19))&M;T22R=(A22-_S0(AR21)-MAJ(AR21,AR20,AR19))&M
 AL18=(EL22-T22L)&M;AR18=(ER22-T22R)&M;EL18=(T22L-_S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-_S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(AL21-_S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(AR21-_S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M
 EL17=(T21L-_S1(EL20)-CH(EL20,EL19,EL18)-K47[21]-RW21)&M;ER17=(T21R-_S1(ER20)-CH(ER20,ER19,ER18)-K47[21]-RW21-DW21)&M
 T20L=(AL20-_S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-_S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;EL16=(T20L-_S1(EL19)-CH(EL19,EL18,EL17)-KW20L)&M;ER16=(T20R-_S1(ER19)-CH(ER19,ER18,ER17)-KW20R)&M
 T19L=(AL19-_S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-_S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;EL15=(T19L-_S1(EL18)-CH(EL18,EL17,EL16)-K47[19]-RW19)&M;ER15=(T19R-_S1(ER18)-CH(ER18,ER17,ER16)-K47[19]-RW19-DW19)&M
 T18L=(AL18-_S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-_S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-_S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-_S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-_S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-_S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(AL15-_S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-_S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;T14L=(AL14-_S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-_S0(AR13)-MAJ(AR13,AR12,AR11))&M
 EL14=(T18L-_S1(EL17)-CH(EL17,EL16,EL15)-K47[18]-RW18)&M;ER14=(T18R-_S1(ER17)-CH(ER17,ER16,ER15)-K47[18]-RW18-DW18)&M
 return ((ER14-T14R)-(EL14-T14L)-DW10)&0xF
def select_runtime_arm(sb,ti,slot):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,slot)).digest()[:8],"big")
 for idx in range(64):
  u=[]
  for _ in range(6): st,z=r64(st);u.append(z&M32)
  if eq19_lo4(u)==0: return idx+1,0,build_core_u(u)
 return 64,1,None
def eval_arm_8(bL,bR,sb,ti,slot):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">QI",ti,slot)+ck).digest()[:8],"big")
 m=M32;k47=K47;bw10=BWL10[10:];W=[0]*47;W[10:16]=bw10
 cw9=(RW18+_s0(BWL10[10]))&m;cw8=(_s1(RW22)+RW17)&m;cw7=(_s1(RW21)+RW16)&m;cw6=(_s1(RW20)+BWL10[15])&m
 cw5=(_s1(RW19)+BWL10[14])&m;cw4=(_s1(RW18)+BWL10[13])&m;cw3=(_s1(RW17)+BWL10[12])&m;cw2=(_s1(RW16)+BWL10[11])&m
 cw1=(_s1(BWL10[15])+BWL10[10])&m;cw0=_s1(BWL10[14])
 e8=t8=be=0
 for _ in range(8):
  st,w23=sw23(st);st,z1=r64(st);w24=z1&m;w25=(z1>>32)&m
  W[9]=(w25-_s1(w23)-cw9)&m;W[8]=(w24-cw8-_s0(W[9]))&m;W[7]=(w23-cw7-_s0(W[8]))&m
  W[6]=(RW22-cw6-_s0(W[7]))&m;W[5]=(RW21-cw5-_s0(W[6]))&m;W[4]=(RW20-cw4-_s0(W[5]))&m
  W[3]=(RW19-cw3-_s0(W[4]))&m;W[2]=(RW18-cw2-_s0(W[3]))&m;W[1]=(RW17-cw1-_s0(W[2]))&m
  W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m
  for t in range(16,47):
   x2=W[t-2];x15=W[t-15]
   W[t]=(((((x2>>17)|(x2<<15))^((x2>>19)|(x2<<13))^(x2>>10))&m)+W[t-7]+((((x15>>7)|(x15<<25))^((x15>>18)|(x15<<14))^(x15>>3))&m)+W[t-16])&m
  if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,RW22,w23,w24,w25]: be+=1;continue
  la,lb,lc,ld,le,lf,lg,lh=(bL[0]+w23)&m,bL[1],bL[2],bL[3],(bL[4]+w23)&m,bL[5],bL[6],bL[7]
  ra,rb,rc,rd,re,rf,rg,rh=(bR[0]+w23)&m,bR[1],bR[2],bR[3],(bR[4]+w23)&m,bR[5],bR[6],bR[7]
  for r in range(24,47):
   wl=W[r];wr=(wl+B31)&m if r==32 else wl;kr=k47[r]
   lt1=(lh+((((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))&m)+(lg^(le&(lf^lg)))+kr+wl)&m
   lt2=(((((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))&m)+((la&lb)^(la&lc)^(lb&lc)))&m
   lh,lg,lf,le,ld,lc,lb,la=lg,lf,le,(ld+lt1)&m,lc,lb,la,(lt1+lt2)&m
   rt1=(rh+((((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))&m)+(rg^(re&(rf^rg)))+kr+wr)&m
   rt2=(((((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))&m)+((ra&rb)^(ra&rc)^(rb&rc)))&m
   rh,rg,rf,re,rd,rc,rb,ra=rg,rf,re,(rd+rt1)&m,rc,rb,ra,(rt1+rt2)&m
   if r==25 and (((le-re-0x01F00040)&0xFF)==0): t8+=1
  if ((la^ra)&0xFF)==0: e8+=1
 return e8,t8,be
def live_r47_pair(bL,bR,st,n0,bf1):
 cur=[];m32=M32;m64=M64;k24=K47[24];k25=K47[25];k26=K47[26]
 cw9=(RW18+_s0(BWL10[10]))&m32;cw8=(_s1(RW22)+RW17)&m32;cw7=(_s1(RW21)+RW16)&m32;cw6=(_s1(RW20)+BWL10[15])&m32
 cw5=(_s1(RW19)+BWL10[14])&m32;cw4=(_s1(RW18)+BWL10[13])&m32;cw3=(_s1(RW17)+BWL10[12])&m32;cw2=(_s1(RW16)+BWL10[11])&m32
 cw1=(_s1(BWL10[15])+BWL10[10])&m32;cw0=_s1(BWL10[14])
 for _ in range(n0):
  st,w23=sw23(st);st,z=r64(st);w24=z&m32
  L2=stp((bL[0]+w23)&m32,bL[1],bL[2],bL[3],(bL[4]+w23)&m32,bL[5],bL[6],bL[7],w24,k24)
  R2=stp((bR[0]+w23)&m32,bR[1],bR[2],bR[3],(bR[4]+w23)&m32,bR[5],bR[6],bR[7],w24,k24)
  if chk(L2,R2,k25,0x01F00040):cur.append((L2,R2,w23,w24))
 nxt=[];WEYL=0x9E3779B9
 for L2,R2,w23,w24 in cur:
  la,lb,lc,ld,le,lf,lg,lh=L2;ra,rb,rc,rd,re,rf,rg,rh=R2
  ceL=(ld+lh+_S1(le)+((le&lf)^((~le&m32)&lg))+k25)&m32
  ceR=(rd+rh+_S1(re)+((re&rf)^((~re&m32)&rg))+k25)&m32
  dc=(lc+lg-rc-rg)&m32;xefL=le^lf;xefR=re^rf
  st,z=r64(st);w0=z&m32;eL=(ceL+w0)&m32;eR=(ceR+w0)&m32
  for _ in range(bf1):
   if ((dc+((eL>>6)^(eL>>11)^(eL>>25))+(lf^(eL&xefL))-((eR>>6)^(eR>>11)^(eR>>25))-(rf^(eR&xefR)))&0x7F)==0:
    if ((dc+((((eL>>6)|(eL<<26))^((eL>>11)|(eL<<21))^((eL>>25)|(eL<<7)))&m32)+(lf^(eL&xefL))-((((eR>>6)|(eR<<26))^((eR>>11)|(eR<<21))^((eR>>25)|(eR<<7)))&m32)-(rf^(eR&xefR)))&m32)==0:
     w25=(eL-ceL)&m32;L3=stp(*L2,w25,k25);R3=stp(*R2,w25,k25)
     if chk(L3,R3,k26,0): nxt.append((L3,R3,w23,w24,w25))
   eL=(eL+WEYL)&m32;eR=(eR+WEYL)&m32
 hits=berr=0
 for L3,R3,w23,w24,w25 in nxt:
   W=[0]*47
   for j in range(10,16):W[j]=BWL10[j]
   W[9]=(w25-_s1(w23)-cw9)&m32;W[8]=(w24-cw8-_s0(W[9]))&m32;W[7]=(w23-cw7-_s0(W[8]))&m32
   W[6]=(RW22-cw6-_s0(W[7]))&m32;W[5]=(RW21-cw5-_s0(W[6]))&m32;W[4]=(RW20-cw4-_s0(W[5]))&m32
   W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32
   W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m32
   for t in range(16,47):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,RW22,w23,w24,w25]:berr+=1;continue
   L3=stp(*L3,W[26],K47[26]);R3=stp(*R3,W[26],K47[26])
   if not chk(L3,R3,K47[27],0):continue
   L3=stp(*L3,W[27],K47[27]);R3=stp(*R3,W[27],K47[27])
   if not chk(L3,R3,K47[28],B31):continue
   okt=True
   for rs in(28,29,30):
    L3=stp(*L3,W[rs],K47[rs]);R3=stp(*R3,W[rs],K47[rs])
    if not chk(L3,R3,K47[rs+1],0):okt=False;break
   if not okt:continue
   L3=stp(*stp(*L3,W[31],K47[31]),W[32],K47[32]);R3=stp(*stp(*R3,W[31],K47[31]),(W[32]+B31)&m32,K47[32])
   for rq in range(33,47):L3=stp(*L3,W[rq],K47[rq]);R3=stp(*R3,W[rq],K47[rq])
   if L3==R3:hits+=1
 return st,hits,berr,hits/float(n0*bf1)
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr47=tf32=0
 for ci,(r47,f32) in enumerate(prows):
  coh=ci//96;pi=r47/DEN;gi=1.0-math.exp(-FAC*pi);tr47+=r47;tf32+=f32
  cl.append(json.dumps({"core":ci,"cohort":coh,"r47":r47,"f32":f32,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pi));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5
 pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf32/float(tr47),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f32r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343750414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:bL,bR=build_core(ci);st,hts,ber,ph=live_r47_pair(bL,bR,st,1024,73728);rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f32_given_47r":f32r,"live_cores":len(sel),"live_r47_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/len(sel),6),"complete":int(len(sel)==6)}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=a_col=0;aids=[]
   for sl in (0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids: a_col+=1
    aids.append(aid);bLa,bRa=build_core(aid)
    a1,a2,a3=eval_arm_8(bLa,bRa,sb,ti,sl);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=select_runtime_arm(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:
     r1,r2,r3=eval_arm_8(cR[0],cR[1],sb,ti,2+sl);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":int(dA==16)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
