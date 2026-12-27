import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r46-p10-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW20=0x16659A9B;RW19=0x0A7441E5;RW18=0xE75AA2F2;RW17=0x20C67590;RW16=0x0EEB0966
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=0x20040200;DE20=0x7FFFFE00
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW17=0xFFDFD000;DW10=0x54F956D5
DEN=34359738368.0;SG_REF=63488.0;MITM_POP=10162.0
R46_G_WIN=30868019246578178152571981578634252253
LAM_LCB=3.400000
EXP_PANEL_SHA="b974f33cbaf33cd3df70f9f7fdac5196d6b0fedbe43a187101be344f92b74a50"
PANEL_B64="eNotlMlyE1EMRbXCxD263d24KPgydqwgCbGdBOM5nofYMZU4pFjAgj/l6MYL1dOTdK+G1uudZTawwCZWt7ZVrW+xzbF9tsTGVrNna9idhXYkZoBvZIXNiF1Zbj+4L9Bn+EZgh1bCk8KT4i9ty9mBY07MGtlZhP4OrgSuOtjMWsr/0TbEnWP3e1OYEI6AHIF1uU/wXcO35RyCvaCuT+TcEj+zM7gS9AaYV2zH3lJ31S7xHfB5D318K2r2Gg/o95xN7l+J8f6fsPUQ97WJ38A9Qm+pzxLemD4ye4C3DecI/Jr6vIY1HB10r63PbBw75+yCeWRmT+B79L7E/l09RMR7j6lNwX0jTxPdsX38D8ROsK9OXF1sN5w3nCvkqFlV4cux1agl4EztF/l9VhPsQ/gH4szEuce2xP8F3Dk+r298yrkURwQmobeMWMfU1evY3kjvg/mr/HXVtNUcvbYIX2k/NaeCM2ceFWYeMdsqNWToJXEpvRfk8p4Tzbx74thrb+rU7/kDavNdiog7I1eunGPi/iAH+0BMbleqzXsuqT2239qDVHjvdSY9JCZW30PtSozkxGfE16jTJdf+3CM94puaf6L9nmt3apK5uAryptr5Kd/ooLw+A59hle8caCcWxF6Iy/tN7Ja4W+psgb3TdymY5XtsoXJfIZvTnk7h22neFc3qGuwl++y5t3pHMbWG9FbRLndPtbn+wMxG6qnUrvq7ekQWem8F+cPTG07Zlyqz832L2L86+5jZP3D+dlbKUdO/wGe0pdcXbD3iXucSaL9ewB7BbDif9T4SvnnMvaGdXYDdcB9oH3O9rz35fVeP3P8DTKaiPQ=="
FAC=float(R46_G_WIN)*(2.0**102)*(MITM_POP*SG_REF*0.125)/(2.0**224)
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
 A21=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA21&M32);gb=u[2]&(~ME22&M32);hb=u[3]&(~ME21&M32);ER19=u4=u[4];AL19=u[5]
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
 ER19=u[4];EL19=(ER19+DE20)&M;AL19=u[5];AR19=AL19^B31
 a22s=(A22-_S0(A21))&M;T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M;EL18=(T22L-_S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-_S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(A21-_S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-_S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;EL17=(T21L-_S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-_S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M
 T20L=(AL20-_S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-_S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;EL16=(T20L-_S1(EL19)-CH(EL19,EL18,EL17)-K46[20]-RW20)&M;ER16=(T20R-_S1(ER19)-CH(ER19,ER18,ER17)-K46[20]-DW20-RW20)&M
 T19L=(AL19-_S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-_S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;EL15=(T19L-_S1(EL18)-CH(EL18,EL17,EL16)-KW19L)&M;ER15=(T19R-_S1(ER18)-CH(ER18,ER17,ER16)-KW19R)&M
 T18L=(AL18-_S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-_S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-_S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-_S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-_S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-_S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(AL15-_S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-_S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
 T14L=(AL14-_S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-_S0(AR13)-MAJ(AR13,AR12,AR11))&M
 CE14L=(T18L-_S1(EL17)-CH(EL17,EL16,EL15)-K46[18])&M;CE14R=(T18R-_S1(ER17)-CH(ER17,ER16,ER15)-K46[18])&M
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
 m32=M32;cw9=(RW18+_s0(BWL10[0]))&m32;cw8=RW17;cw7=RW16;cw6=(_s1(RW20)+BWL10[5])&m32;cw5=(_s1(RW19)+BWL10[4])&m32
 cw4=(_s1(RW18)+BWL10[3])&m32;cw3=(_s1(RW17)+BWL10[2])&m32;cw2=(_s1(RW16)+BWL10[1])&m32
 cw1=(_s1(BWL10[5])+BWL10[0])&m32;cw0=_s1(BWL10[4])
 e8=t8=be=0
 for _ in range(8):
  st,w22=sw22(st);st,z1=r64(st);st,z2=r64(st);w23=z1&m32;w24=(z1>>32)&m32;w25=z2&m32
  W=[0]*46
  for j in range(6): W[10+j]=BWL10[j]
  W[9]=(w25-_s1(w23)-cw9)&m32;W[8]=(w24-_s1(w22)-cw8-_s0(W[9]))&m32
  W[7]=(w23-_s1(RW21)-cw7-_s0(W[8]))&m32;W[6]=(w22-cw6-_s0(W[7]))&m32
  W[5]=(RW21-cw5-_s0(W[6]))&m32;W[4]=(RW20-cw4-_s0(W[5]))&m32
  W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32
  W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m32
  for t in range(16,46): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,w22,w23,w24,w25]: be+=1;continue
  L=((bL[0]+w22)&m32,bL[1],bL[2],bL[3],(bL[4]+w22)&m32,bL[5],bL[6],bL[7])
  R=((bR[0]+w22)&m32,bR[1],bR[2],bR[3],(bR[4]+w22)&m32,bR[5],bR[6],bR[7])
  for r in range(23,46):
   wR=(W[r]+B31)&m32 if r==31 else W[r]
   L=stp(*L,W[r],K46[r]);R=stp(*R,wR,K46[r])
   if r==24 and (((L[4]-R[4]-0x01F00040)&0xFF)==0): t8+=1
  if ((L[0]^R[0])&0xFF)==0: e8+=1
 return e8,t8,be
def live_r46_pair(bL,bR,st,n0,bf):
 dEt=(0x01F00040,0,0);cur=[];m32=M32;k23=K46[23];k24=K46[24];nw23=16
 cw9=(RW18+_s0(BWL10[0]))&m32;cw8=RW17;cw7=RW16;cw6=(_s1(RW20)+BWL10[5])&m32;cw5=(_s1(RW19)+BWL10[4])&m32
 cw4=(_s1(RW18)+BWL10[3])&m32;cw3=(_s1(RW17)+BWL10[2])&m32;cw2=(_s1(RW16)+BWL10[1])&m32
 cw1=(_s1(BWL10[5])+BWL10[0])&m32;cw0=_s1(BWL10[4])
 for _ in range(n0):
  st,w22=sw22(st)
  L0=((bL[0]+w22)&m32,bL[1],bL[2],bL[3],(bL[4]+w22)&m32,bL[5],bL[6],bL[7])
  R0=((bR[0]+w22)&m32,bR[1],bR[2],bR[3],(bR[4]+w22)&m32,bR[5],bR[6],bR[7])
  for _ in range(nw23):
   st,z=r64(st);w23=z&m32
   L2=stp(*L0,w23,k23);R2=stp(*R0,w23,k23)
   if chk(L2,R2,k24,dEt[0]):cur.append((L2,R2,w22,w23,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K46[23+si],K46[24+si],dEt[si],bf[si]
  for L2,R2,w22,w23,w24,w25 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m32;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w22,w23,w if si==1 else w24,w if si==2 else w25))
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
