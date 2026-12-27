import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;DE25=32505920;EID=b"r46-p10-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW20=0x16659A9B;RW19=0x0A7441E5;RW18=0xE75AA2F2
RW16=250284390;RW17=549877136
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=0x20040200;DE20=0x7FFFFE00
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW17=0xFFDFD000;DW10=0x54F956D5
DEN=34359738368.0;SG_REF=63488.0;MITM_POP=6413633.0
R46_G_WIN=5250558136689731437523890803901244829
LAM_LCB=2.520000
EXP_PANEL_SHA="ce94b9a56bf489268d1a117a484df816be446dce014b877b52a642b2d32f7e62"
PANEL_B64="eNotlMlyE1EMRbXCxD263d24KPgydqwgCbGdBOM5nofYMZU4pFjAgj/l6MYL1dOTdK+G1uudZTawwCZWt7ZVrW+xzbF9tsTGVrNna9idhXYkZoBvZIXNiF1Zbj+4L9Bn+EZgh1bCk8KT4i9ty9mBY07MGtlZhP4OrgSuOtjMWsr/0TbEnWP3e1OYEI6AHIF1uU/wXcO35RyCvaCuT+TcEj+zM7gS9AaYV2zH3lJ31S7xHfB5D318K2r2Gg/o95xN7l+J8f6fsPUQ97WJ38A9Qm+pzxLemD4ye4C3DecI/Jr6vIY1HB10r63PbBw75+yCeWRmT+B79L7E/l09RMR7j6lNwX0jTxPdsX38D8ROsK9OXF1sN5w3nCvkqFlV4cux1agl4EztF/l9VhPsQ/gH4szEuce2xP8F3Dk+r298yrkURwQmobeMWMfU1evY3kjvg/mr/HXVtNUcvbYIX2k/NaeCM2ceFWYeMdsqNWToJXEpvRfk8p4Tzbx74thrb+rU7/kDavNdiog7I1eunGPi/iAH+0BMbleqzXsuqT2239qDVHjvdSY9JCZW30PtSozkxGfE16jTJdf+3CM94puaf6L9nmt3apK5uAryptr5Kd/ooLw+A59hle8caCcWxF6Iy/tN7Ja4W+psgb3TdymY5XtsoXJfIZvTnk7h22neFc3qGuwl++y5t3pHMbWG9FbRLndPtbn+wMxG6qnUrvq7ekQWem8F+cPTG07Zlyqz832L2L86+5jZP3D+dlbKUdO/wGe0pdcXbD3iXucSaL9ewB7BbDif9T4SvnnMvaGdXYDdcB9oH3O9rz35fVeP3P8DTKaiPQ=="
FAC=float(R46_G_WIN)*(2.0**96)*(MITM_POP*SG_REF*0.125)/(2.0**224)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274610C001,0x202612274610C102,0x202612274610C203)
BWL10=(597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
d0a=lambda w,d:(_s0((w+d)&M32)-_s0(w))&M32;d1a=lambda w,d:(_s1((w+d)&M32)-_s1(w))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M32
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
def sw22(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right;nd21=(-DW21)&M32;nd17=(-DW17)&M32
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B31)==nd21 and d1a(w,B31)==nd17:return st,w
def build_core_u(u):
 A21=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA21&M32);gb=u[2]&(~ME22&M32);hb=u[3]&(~ME21&M32);ER19=u[4];AL19=u[5]
 return(RCA,A21,db|A1_21,AL19,RCE,gb|E1_22,hb|ME21,(ER19+DE20)&M32),(RCA,A21,db|A2_21,AL19^B31,RCE,gb|E2_22,hb,ER19)
def build_core_seed(st):
 u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return build_core_u(u)
def build_core(ci):
 return build_core_seed(COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&M64))
def eq19_lo4(u):
 M=M32;A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K46[22]+RW22)&M;KW22R=(K46[22]+RW22+B31)&M
 KW21L=(K46[21]+RW21)&M;KW21R=(K46[21]+RW21+DW21)&M;KW19L=(K46[19]+RW19)&M;KW19R=(K46[19]+RW19+DW19)&M
 A21=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA21&M);AL20=db|A1_21;AR20=db|A2_21
 gb=u[2]&(~ME22&M);EL21=gb|E1_22;ER21=gb|E2_22;hb=u[3]&(~ME21&M);EL20=hb|ME21;ER20=hb
 ER19=u4=u[4];EL19=(ER19+DE20)&M;AL19=u[5];AR19=AL19^B31;s0=_S0;s1=_S1;ch=CH;mj=MAJ
 a22s=(A22-s0(A21))&M;T22L=(a22s-mj(A21,AL20,AL19))&M;T22R=(a22s-mj(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M;EL18=(T22L-s1(EL21)-ch(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-s1(ER21)-ch(ER21,ER20,ER19)-KW22R)&M
 T21L=(A21-s0(AL20)-mj(AL20,AL19,AL18))&M;T21R=(A21-s0(AR20)-mj(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;EL17=(T21L-s1(EL20)-ch(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-s1(ER20)-ch(ER20,ER19,ER18)-KW21R)&M
 T20L=(AL20-s0(AL19)-mj(AL19,AL18,AL17))&M;T20R=(AR20-s0(AR19)-mj(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;EL16=(T20L-s1(EL19)-ch(EL19,EL18,EL17)-K46[20]-RW20)&M;ER16=(T20R-s1(ER19)-ch(ER19,ER18,ER17)-K46[20]-DW20-RW20)&M
 T19L=(AL19-s0(AL18)-mj(AL18,AL17,AL16))&M;T19R=(AR19-s0(AR18)-mj(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;EL15=(T19L-s1(EL18)-ch(EL18,EL17,EL16)-KW19L)&M;ER15=(T19R-s1(ER18)-ch(ER18,ER17,ER16)-KW19R)&M
 T18L=(AL18-s0(AL17)-mj(AL17,AL16,AL15))&M;T18R=(AR18-s0(AR17)-mj(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-s0(AL16)-mj(AL16,AL15,AL14))&M;T17R=(AR17-s0(AR16)-mj(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-s0(AL15)-mj(AL15,AL14,AL13))&M;T16R=(AR16-s0(AR15)-mj(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(AL15-s0(AL14)-mj(AL14,AL13,AL12))&M;T15R=(AR15-s0(AR14)-mj(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
 T14L=(AL14-s0(AL13)-mj(AL13,AL12,AL11))&M;T14R=(AR14-s0(AR13)-mj(AR13,AR12,AL11))&M
 CE14L=(T18L-s1(EL17)-ch(EL17,EL16,EL15)-K46[18])&M;CE14R=(T18R-s1(ER17)-ch(ER17,ER16,ER15)-K46[18])&M
 return ((CE14R-CE14L-DW18)-(T14R-T14L)-DW10)&0xF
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
 m=M32;b31=B31;de25=DE25;k46=K46;s0=_s0;s1=_s1;b10,b11,b12,b13,b14,b15=BWL10
 cw9=(RW18+s0(b10))&m;cw8=RW17;cw7=RW16;cw6=(s1(RW20)+b15)&m;cw5=(s1(RW19)+b14)&m
 cw4=(s1(RW18)+b13)&m;cw3=(s1(RW17)+b12)&m;cw2=(s1(RW16)+b11)&m;cw1=(s1(b15)+b10)&m;cw0=s1(b14);s1r21=s1(RW21)
 e8=t8=be=0
 for _ in range(8):
  st,w22=sw22(st);st,z1=r64(st);st,z2=r64(st);w23=z1&m;w24=(z1>>32)&m;w25=z2&m
  W=[0]*46;W[10:16]=BWL10
  W[9]=(w25-s1(w23)-cw9)&m;W[8]=(w24-s1(w22)-cw8-s0(W[9]))&m;W[7]=(w23-s1r21-cw7-s0(W[8]))&m;W[6]=(w22-cw6-s0(W[7]))&m
  W[5]=(RW21-cw5-s0(W[6]))&m;W[4]=(RW20-cw4-s0(W[5]))&m;W[3]=(RW19-cw3-s0(W[4]))&m;W[2]=(RW18-cw2-s0(W[3]))&m
  W[1]=(RW17-cw1-s0(W[2]))&m;W[0]=(RW16-cw0-W[9]-s0(W[1]))&m
  for t in range(16,46):
   x=W[t-2];y=W[t-15]
   W[t]=(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&m)+W[t-7]+((((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))&m)+W[t-16])&m
  if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,w22,w23,w24,w25]: be+=1;continue
  la,lb,lc,ld,le,lf,lg,lh=(bL[0]+w22)&m,bL[1],bL[2],bL[3],(bL[4]+w22)&m,bL[5],bL[6],bL[7]
  ra,rb,rc,rd,re,rf,rg,rh=(bR[0]+w22)&m,bR[1],bR[2],bR[3],(bR[4]+w22)&m,bR[5],bR[6],bR[7]
  for r in range(23,46):
   wr=W[r];kr=k46[r];wR=(wr+b31)&m if r==31 else wr
   lt1=(lh+(((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))+(lg^(le&(lf^lg)))+kr+wr)&m
   lt2=((((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))+((la&(lb|lc))|(lb&lc)))&m
   la,lb,lc,ld,le,lf,lg,lh=(lt1+lt2)&m,la,lb,lc,(ld+lt1)&m,le,lf,lg
   rt1=(rh+(((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))+(rg^(re&(rf^rg)))+kr+wR)&m
   rt2=((((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))+((ra&(rb|rc))|(rb&rc)))&m
   ra,rb,rc,rd,re,rf,rg,rh=(rt1+rt2)&m,ra,rb,rc,(rd+rt1)&m,re,rf,rg
   if r==24 and (((le-re-de25)&0xFF)==0): t8+=1
  if ((la^ra)&0xFF)==0: e8+=1
 return e8,t8,be
def live_r46_pair(bL,bR,st,n0,bf):
 dEt=(DE25,0,0);cur=[];m32=M32;m64=M64;k23=K46[23];k24=K46[24];nw23=16;te0=dEt[0];S0=_S0;S1=_S1;mj=MAJ
 c1=0x9E3779B97F4A7C15;c2=0xBF58476D1CE4E5B9;c3=0x94D049BB133111EB
 cw9=(RW18+_s0(BWL10[0]))&m32;cw8=RW17;cw7=RW16;cw6=(_s1(RW20)+BWL10[5])&m32;cw5=(_s1(RW19)+BWL10[4])&m32
 cw4=(_s1(RW18)+BWL10[3])&m32;cw3=(_s1(RW17)+BWL10[2])&m32;cw2=(_s1(RW16)+BWL10[1])&m32
 cw1=(_s1(BWL10[5])+BWL10[0])&m32;cw0=_s1(BWL10[4])
 la1,la2,la3,la4,la5,la6,la7=bL[1],bL[2],bL[3],bL[5],bL[6],bL[7],bL[0]
 ra1,ra2,ra3,ra4,ra5,ra6,ra7=bR[1],bR[2],bR[3],bR[5],bR[6],bR[7],bR[0]
 for _ in range(n0):
  st,w22=sw22(st)
  l0=(la7+w22)&m32;l4=(bL[4]+w22)&m32;r0=(ra7+w22)&m32;r4=(bR[4]+w22)&m32
  lt1b=(la6+S1(l4)+(la5^(l4&(la4^la5)))+k23)&m32;lt2b=(S0(l0)+mj(l0,la1,la2))&m32
  rt1b=(ra6+S1(r4)+(ra5^(r4&(ra4^ra5)))+k23)&m32;rt2b=(S0(r0)+mj(r0,ra1,ra2))&m32
  l4x=l4^la4;r4x=r4^ra4;l5k=(la5+k24)&m32;r5k=(ra5+k24)&m32
  for _ in range(nw23):
   st=(st+c1)&m64;z=((st^(st>>30))*c2)&m64;z=((z^(z>>27))*c3)&m64;w23=(z^(z>>31))&m32
   lt1=(lt1b+w23)&m32;na=(lt1+lt2b)&m32;ne=(la3+lt1)&m32
   rt1=(rt1b+w23)&m32;ra=(rt1+rt2b)&m32;rne=(ra3+rt1)&m32
   ctL=(l5k+(((ne>>6)|(ne<<26))^((ne>>11)|(ne<<21))^((ne>>25)|(ne<<7)))+(la4^(ne&l4x)))&m32
   ctR=(r5k+(((rne>>6)|(rne<<26))^((rne>>11)|(rne<<21))^((rne>>25)|(rne<<7)))+(ra4^(rne&r4x)))&m32
   if ((la2+ctL-ra2-ctR)&m32)!=te0: continue
   if ((ctL+S0(na)+mj(na,l0,la1))&m32)==((ctR+S0(ra)+mj(ra,r0,ra1))&m32):
    cur.append(((na,l0,la1,la2,ne,l4,la4,la5),(ra,r0,ra1,ra2,rne,r4,ra4,ra5),w22,w23,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K46[23+si],K46[24+si],dEt[si],bf[si]
  for L2,R2,w22,w23,w24,w25 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L2;ra,rb,rc,rd,re,rf,rg,rh=R2
   lt1b=(lh+S1(le)+(lg^(le&(lf^lg)))+kw)&m32;lt2b=(S0(la)+mj(la,lb,lc))&m32
   rt1b=(rh+S1(re)+(rg^(re&(rf^rg)))+kw)&m32;rt2b=(S0(ra)+mj(ra,rb,rc))&m32
   lex=le^lf;rex=re^rf;lgk=(lg+kc)&m32;rgk=(rg+kc)&m32
   for _ in range(bi):
    st=(st+c1)&m64;z=((st^(st>>30))*c2)&m64;z=((z^(z>>27))*c3)&m64;w=(z^(z>>31))&m32
    lt1=(lt1b+w)&m32;na=(lt1+lt2b)&m32;ne=(ld+lt1)&m32
    rt1=(rt1b+w)&m32;nra=(rt1+rt2b)&m32;nre=(rd+rt1)&m32
    ctL=(lgk+(((ne>>6)|(ne<<26))^((ne>>11)|(ne<<21))^((ne>>25)|(ne<<7)))+(lf^(ne&lex)))&m32
    ctR=(rgk+(((nre>>6)|(nre<<26))^((nre>>11)|(nre<<21))^((nre>>25)|(nre<<7)))+(rf^(nre&rex)))&m32
    if ((lc+ctL-rc-ctR)&m32)!=te: continue
    if ((ctL+S0(na)+mj(na,la,lb))&m32)==((ctR+S0(nra)+mj(nra,ra,rb))&m32):
     nxt.append(((na,la,lb,lc,ne,le,lf,lg),(nra,ra,rb,rc,nre,re,rf,rg),w22,w23,w if si==1 else w24,w if si==2 else w25))
  cur=nxt
 hits=berr=0
 for L2,R2,w22,w23,w24,w25 in cur:
  W=[0]*46
  for j in range(6):W[10+j]=BWL10[j]
  W[9]=(w25-_s1(w23)-cw9)&m32;W[8]=(w24-_s1(w22)-cw8-_s0(W[9]))&m32
  W[7]=(w23-_s1(RW21)-cw7-_s0(W[8]))&m32;W[6]=(w22-cw6-_s0(W[7]))&m32
  W[5]=(RW21-cw5-_s0(W[6]))&m32;W[4]=(RW20-cw4-_s0(W[5]))&m32
  W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32
  W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m32
  for t in range(16,46):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,w22,w23,w24,w25]:berr+=1;continue
  L2=stp(*L2,W[26],K46[26]);R2=stp(*R2,W[26],K46[26])
  if not chk(L2,R2,K46[27],B31):continue
  okt=True
  for rs in(27,28,29):
   L2=stp(*L2,W[rs],K46[rs]);R2=stp(*R2,W[rs],K46[rs])
   if not chk(L2,R2,K46[rs+1],0):okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[30],K46[30]),W[31],K46[31]);R2=stp(*stp(*R2,W[30],K46[30]),(W[31]+B31)&m32,K46[31])
  for rq in range(32,46):L2=stp(*L2,W[rq],K46[rq]);R2=stp(*R2,W[rq],K46[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*nw23*bf[1]*bf[2])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr46=tf31=0
 for ci,(r46,f31) in enumerate(prows):
  coh=ci//96;pi=r46/DEN;gi=1.0-math.exp(-FAC*pi);tr46+=r46;tf31+=f31
  cl.append(json.dumps({"core":ci,"cohort":coh,"r46":r46,"f31":f31,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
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
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf31/float(tr46),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f31r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343650414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:bL,bR=build_core(ci);st,hts,ber,ph=live_r46_pair(bL,bR,st,512,(1,512,64));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f31_given_46r":f31r,"live_cores":6,"live_r46_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6.0,6),"complete":1}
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
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
