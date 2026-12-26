from operator import itemgetter as _ig;import gc as _gc,re as _re;bk=_re.compile(b'[^\0]');Y=int.from_bytes;from array import array;from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc;import hashlib as hl,json,lzma,struct as st,sys;gc().prec=120;cp="77.984326660746";cc=0x473264e5be8d45
def cr(d,e):
 b=0
 for c in d:a=ord(c);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(e,"big")
A=lzma.decompress(cr("#@YMP(+XCE}*E@AJlBVD|?uW<JFHTOCt@3_HEj0HkY,}V{,AqIVbHYCeqJ^aw)B%y(B^A]K)a$[qA5K`b9zIk`4;q>PgJKw+QUxG[j'R>7$},]AH%oC6%Spx{ICv*ZLSS^!*e50OcxF_ei;,+B)$#i,f+K,X~yQbkSW?Z#]?$qu/g0P2|ZbRj8$7X/|ENfod#alnl(#D5>Ell'ic3AO3.,MpNNk/@5)/#qm%FYJ0yaEB!T0fx%x|_L_)'DM$%P]Z]GhWhuhqd{60<_rB8VbaOrw9y7LvO]P61UT~.z}wm;>wzPIsa|V.D'vS6<aWmVHc9B2tmWe(Del9dfI~MPla)^9PV6L'X/~U7|u|gZ#.Pw9%#@NX5;mnwc`];mU`SRksN}J);J}M?5o1YU1;ml<l!bdwMu}D;e8m8<(O'xCh9kD)W+`~6zk(|ss`UxXwGhE$5`$bOmzsO8j`RD|~vLI6%~[P^M@2L>5Y49naL:_Nt-]y6Od71hjY>(95JM>7p_)O),e8Gbtt&D6,.Evflkf9:gy{nVZY1e,?tmP1!{@H/Lr{$.o+p({x?DjMHk3w)U&VA&}^87tf1$w<N$-!UpN2+1?qEDowoBVUXa>#6$9rUyDK1dB~bM9K`Zln5R;rtfOemCQJoKv7lZ1X%r9.u1oJ09{0p^U6a0W[FAK1jhFy(OuU{o&A.Mj+zsL]:C|:[@h6/!UO,z?k9qnCF%-r;b%*[GtQ1Z;bZf<ab+J$AHb^HSb(E*ye!]`[)gO>ZQ>{'t3ic9R!plXZi[kEi4>MdX}Vqi8QV^;tU`C5nJ@v3fTcxP3'Q_):i30`B<SZ.jp~3^!h.xdD%lcybF&:hFxjR%yd#8_ImiBeZ5Fjh[w%fY*HSq(#ZP&TD;yE^,*(P`3hxdP@NW59G5*#Z<~FT{ddl5O[J%6V*N$su2YQ]bN`*feN0{''gHnIi>O&]tnHYz}udI%NX(B|@lJO>x)cdg]lE2AG}&B)hIDb-99o<j}awytE#.aAB{}Ko8-MfhpUsE(p.kbpk++l6qJ9O-,nQASE:<RI]m7yKfFFq{ARMB0$AOJ]jDIB)w3+F:VIRpclGPm__/!Z,~MC;C6c'Jutbb<JD'2[gt:;(m):]1P/bFFRg]s-/2cCDx#IrBj_[i4j9zmQ!E29?YvkkC3*n1Fi|yopHhgMAud,GD*YuRRnC$tkJ>>69@fJC#.KDaH(1l_Yfhh7f#Co-}U|WDS7&:`Q!lDcR.%Ylw;3n3fx+t0PdPO%F}a4]X!tMEOI!>F0h(!KDA>^vy#!qjY?E@}kBj?L*#UP+4&)G<-pW13k?4^HNu2g3-cIE_B>^4?^OHAKw}FlrOv}q_R1,BWIJ?cCEEl)Y#hr%9J^*v{aV&|5yum1W4.B$Q4U6Ejw~f3~/{NoCD@&}4.J'}{V({!:49Sun{8#Q'hRh4m'[5+BH'K0;U(`!]_k)W*5AP(6t^M*4~v+j7tZR^Ufo&Q|`'Ao4WQtMqZ'r([ZHS:kuF2{p/:Q5SRSp[Q?kc[dI/~_wuES4gb*C3V%,ba1)*a_g#ITMQ9[<.0&;4jC0!QH`1Ndyx'G9EYpLC!j~^]!3$p.(mx/dl~zmBepI610g!3$~d./16[;Tt&ha*NV#B9cAH&$EXQ%{/~hb9p-#4w}MW,&h-'(,2uI,0fDqQZ@(*v|T(AhahfkE`Z4K>*|9AZzeph%21aX.8]KRn~!J0S;7f8zd^*j8T_Tcz,k-9!Y{&vEa(5Wd.~S:o~BDp!R!G|aMzy8ob'%U?fhU+QCh6z`gzT?<4+oHMhF80mgiX~^&Hb_{:|yR~?PG:!ZVoI@a_IvanSdl#1Xmh[5'b4i6cn)H2o{{@K]gpQ5uLMU%U:1@Pj`5'tL(FyMXH5)I%l*~!`8@K|YNu2U$1zPs;+FqsbwY&;%>qdgypgk/x)CC1[fN@Ss:}.mS0uHFf;:iJ$W|smEa*/>[$'wW!{0{5pd8TA*PvO{L_rrY35w~N,J-Sd9-be~FzI?U^/o3pLg]i7T<|%DkDACGS]<F6*A8mrC@,;<V4L1*tOMOFFmI{imSc#P0[*%$+2l&hhU;7|!H~8T.eDAw-{aS(+8bWby,QnJ9+~oJf5W`7to88dc/.+esR&1Q273vn)K+u!j%:bhZx6v?P/up@%C}RE;?!d+K:S*ca_v(L>w1FJ<U`m.gGg:e'^tQe1Qzk$6u)t}FT-(!$cgXR-i,2|@m%!%PHE.'T,J'[.YMSLK<Ss)mS-Xl&i]8#1%g/tmCQ5J0.Lu3aM7xw8Bd{]fYUXc%OEi2a[dt9rGN@!Mdi-`UC%'9rJjY6Ys*j[/F(;[7c0xVqwrwc,*'2Av@W77hzP-eEc3Xc?cG#DljXX~-JeObE[q+08/Y(nz.2[okmJo--2Wb#OsaR}U?pUVApv8!^kd6CWy4ub`tMA?R'>R#7jcMw:gwhYVWhf#n^>gDHj%#,I9?Rct.`8XVVM4TiB82yYY(SMAlony([#Jc_GT!]Fgb.?FrB@OSPeK&#+?Jl;d9Sna#+H_?C6'@.'L*;-).sH.21X0W:({v_W1+y'rok*xp/KBK[FA801I.Kk+`8fZD;QK+RmxOmQ6*[3mXAB[6Bk|EUP|f0JHCNVMGvz/.lm}h0VigXUpCPx'uG^ZHa,-d3wlkrYR>]lSb@)QY{<AD~vNU)cb!_H.Yt:N'6u|%A}+UR'('h6B`F)R{wC_%W<LL:TkKPKW`USnApe.J}3Db!'r0{]!C#dU6pOu(:3lKQ*2|w/.n(OqAO|gj7h@6Kknt:#P7CQ~}0`vU249ZRD5d^$Wb3,G1+nB:O6?_o7*g16rvdFh{y+@ho};N]zlJHfD&l{m/Icqq4EdZqo0YKO]&p8<o^#k5g6M';YAHHgL*M!p]jH}VSV}%K(c1-T",2338),3,None,[{"id":33,"lc":0,"dict_size":16384}])[:7278];bM=A[:72];by=A[72:1096];a9,bG,j=16,4,0xffffffff;bR,cP,cS=0x80000000,0xeeffe000,0xebfbc9a8;bZ=[n for n in range(2,312)if all(n%d for d in range(2,n))];bI=tuple(int((p**.5%1)*(1<<32))for p in bZ[:8]);bv=tuple(int((p**(1/3)%1)*(1<<32))for p in bZ);V=bv[:39];z,ap,at,bY,I,af,aR,cU,cH,cG,cV,cd=st.unpack_from("<12I",A,1096);cx={d^s:c<<14 for i in range(16)for d,c in(st.unpack_from("<IH",A,1144+6*i),)for s in(0,bR)};cC=st.unpack("<18I",bM);cw=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&j for b in cC for k in range(4));bm=tuple((a,(a-2097152)&j)for a in cw);bS=(0,0x80000000,0x40000000,0xc0000000);bV=tuple((2097152*p|k,l,367263744-2097152*p)for k,l in((10895,16784),(10127,16528),(10863,16768),(10095,16512))for p in(1,0));bU={k:tuple((h<<8)|b for h in(range(8)if k<999 else(1,5))for b in((73,89,105,121)if k&128 else(41,105)))for k in(655,1935,623,1903)};G=lambda x,n:((x>>n)|(x<<(32-n)))&j;U=lambda x:G(x,2)^G(x,13)^G(x,22);S=lambda x:G(x,6)^G(x,11)^G(x,25);Q=lambda x:G(x,7)^G(x,18)^(x>>3);aT=lambda x:G(x,17)^G(x,19)^(x>>10);K=lambda e,f,g:((e&f)^((~e)&g))&j;L=lambda a,b,c:(a&b)^(a&c)^(b&c);br=lambda w:((Q((w+bR)&j)-Q(w))&j)==285220864;cy=lambda w:((Q((w+cP)&j)-Q(w))&j)==100794368;cj=tuple(sum(((v>>i)&1)<<(32*i)for i in range(8)).to_bytes(32,"little")for v in range(256))
def T(aV,g=32):
 b=len(aV);o=st.pack(f"<{b}I",*aV);e,d,b5,f=(int.from_bytes(a*(b//len(a)),"little")for a in(b"\x01",b"\x03\x00",b"\x0f\0\0\0",b"\xff"+b"\0"*7));c=[]
 for m in range(g):a=(int.from_bytes(o[m>>3::4],"little")>>(m&7))&e;a=(a|a>>7)&d;a=(a|a>>14)&b5;a=(a|a>>28)&f;c.append(int.from_bytes(a.to_bytes(b,"little")[::8],"little"))
 return c
def bN(d,a):return st.unpack(f"<{a}I",sum(int.from_bytes(b"".join(cj[c]for c in d[b].to_bytes(a>>3,"little")),"little")<<b for b in range(32)).to_bytes(4*a,"little"))
def F(g,h):
 d=[0]*32;a=0
 for b in range(32):c,f=g[b],h[b];e=c^f;d[b]=e^a;a=(c&f)|(e&a)
 return d
def aL(g,f,e):
 c=[0]*32;a=0
 for b in range(32):
  d=g[b]
  if not d:
   if(f>>b)&1:c[b]=e^a
   else:c[b]=a;a=0
  elif d==e:
   if(f>>b)&1:c[b]=a;a=e
   else:c[b]=e^a
  elif(f>>b)&1:c[b]=(d^e)^a;a=d|a
  else:c[b]=d^a;a=d&a
 return c
aS=lambda x,i,m,k,s=0:[u^v^w for u,v,w in zip(x[i:]+x[:i],x[m:]+x[:m],x[k:]+[0]*k if s else x[k:]+x[:k])];cL=lambda a:aS(a,2,13,22);cz=lambda e:aS(e,6,11,25);cn=lambda w:aS(w,7,18,3,1);cE=lambda w:aS(w,17,19,10,1)
def ao(d,f,e,g):return[a^(b&(c^a))for b,c,a in zip(d,f,e)]
def cB(e,f,d):return[(c&(a|b))|(a&b)for c,a,b in zip(e,f,d)]
def bW(a,l,n,j):
 a=list(a);c,e,d,i,b,g,f,h=[list(p)for p in l]
 for o in range(n):
  if o>=16:a.append(F(F(cE(a[o-2]),a[o-7]),F(cn(a[o-15]),a[o-16])))
  k=F(F(F(h,cz(b)),ao(b,g,f,j)),aL(a[o],bv[o],j));m=F(cL(c),cB(c,e,d));h,f,g,b,i,d,e,c=f,g,b,F(i,k),d,e,c,F(k,m)
 return c,e,d,i,b,g,f,h
def b4(f,b):a=(1<<b)-1;d=[[a if(bI[m]>>e)&1 else 0 for e in range(32)]for m in range(8)];return[bN(aL(c,bI[m],a),b)for m,c in enumerate(bW(f,d,39,a))]
def bJ(am,e):c=(1<<e)-1;a=[0]*32;f=[c if(320>>b)&1 else 0 for b in range(32)];g=[c if b==31 else 0 for b in range(32)];r=[T(am[m])for m in range(8)];return[F(r[m],d)for a1 in(0,1)for m,d in enumerate(bW(list(r)+[a,[c if a1 and b==0 else 0 for b in range(32)],g,a,a,a,a,f],r,64,c))]
cJ,cD=aT(cH),aT(cG);c5,cF,cK,ca,cM=(af-2*ap+U(z)-S(I)-V[9])&j,(cU-bY-S(aR)-K(aR,af,I)-V[11])&j,(bY-U(at)-L(at,ap,z))&j,(at-U(ap))&j,(aR-at-S(af)-V[10])&j;b3=tuple(0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512));bi={}
for a8,ab,c8 in bV:
 bc=a8&2047;a6=(0,1024)if(ab&256)==0 else(0,)
 for cm in(1,2,5,6):
  for N in a6:
   for an in range(64):
    aW=((c8+(((an>>3)&3)<<22))|ab|cm|N|((an&1)<<15)|(((an>>1)&1)<<16)|(((an>>2)&1)<<19)|(((an>>5)&1)<<31))&j;aZ=cx[(Q((aW+cS)&j)-Q(aW))&j];C=(cF-aW)&j;P=(C-cK)&j;B=(ca-L(ap,z,P))&j;aH=(cM-B-K(af,I,C))&j
    if(aH&4194303)==a8:
     bw=B&2047;aY=0
     for a4 in bU[bc]:
      bp=L(z,P,a4)&2047;bK=K(I,C,(a4+bw)&2047)&2047
      if((bp-bK)&2047)==387:aY|=1<<((((a4+bw)>>11)<<1)|(bp<bK))
     if aY:
      bu,bj,bo,cQ=(z>>11)&31,(P>>11)&31,(I>>11)&31,(B>>11)&31;ck,cY,a7,c7=bu&bj,bu^bj,bo&((C>>11)&31),~bo&31;c3=(P,B,C,aZ)
      for b0 in range(32):
       bE=0
       for b7 in range(4):
        if(aY>>b7)&1:
         b9=((ck^(cY&b0))-(a7^(c7&((b0+cQ+(b7>>1))&31)))-(b7&1))&31
         if(b9&17)==17 and((b9>>1)&7)<3:bE|=1<<((b9>>1)&7)
       for bH in(0,1,2):
        if(bE>>bH)&1:bi.setdefault((aH<<8)|(b0<<3)|bH,[]).append(c3)
cu=tuple((943718400|a8,a8&2047,bU[a8&2047])for a8,_,_ in bV if a8&2097152);bP=tuple((ag,bc,a4)for ag,bc,fn in cu for a4 in fn);W=[sum(1<<m for m in range(32)if Q(1<<m)>>b&1)for b in range(32)]
def bD(v):
 a=[(W[d]^1<<d,0)for d in range(6)]+[(W[d],0)for d in(10,13,24,28)]+[(W[0]^W[11],0),(W[3]^W[20],1),(W[2]^W[30],v)];e=[];o=0
 for c in range(32):
  h=next((b for b in range(o,len(a))if a[b][0]>>c&1),None)
  if h is None:continue
  a[o],a[h]=a[h],a[o];p,n=a[o]
  for b in range(len(a)):
   if b!=o and a[b][0]>>c&1:a[b]=(a[b][0]^p,a[b][1]^n)
  e.append(c);o+=1
 j=sum(1<<c for(_,u),c in zip(a,e)if u);k=[1<<N|sum(1<<c for(m,_),c in zip(a,e)if m>>N&1)for N in range(32)if N not in e]
 def r(s,q,t):
  g,i=[q],[t]
  for l in s:g+=[f^l for f in g];w=Q(l);i+=[f^w for f in i]
  return g,i
 return r(k[:15],0,0)+r(k[15:],j,Q(j))
aI=(bD(0),bD(1));H=(1<<512)-1;cA=tuple(sum(1<<i for i,w in enumerate(b3)if(-w&j)>>b&1)for b in range(32))
def a3(f,g,a=0):
 c=[]
 for b,d in zip(f,g):
  if not d:c.append(b^a);a&=b
  elif d is q:c.append((b^q)^a);a|=b
  else:e=b^d;c.append(e^a);a=(b&d)|(e&a)
 return c,a
a0=4096;Z=512;t=30720;cs=(1<<a0)-1;q=(1<<(60*a0))-1;aj=lambda x:Y(x.to_bytes(Z,'little')*60,'little');aX={0:0,(1<<60)-1:q};bB=lambda f:(m_:=sum((1<<i)for i,x in enumerate(bP)if f(x)))and(aX[m_]if m_ in aX else aX.setdefault(m_,sum((cs<<(i*a0))for i in range(60)if(m_>>i)&1)));cf=[bB(lambda x:(x[2]>>b)&1)for b in range(11)];b2=tuple(tuple(bB(lambda x:(((dA-x[0])&0x7fffffff)>>b)&1)for b in range(31))for dA,_ in bm);aN={}
for c6 in bi.values():
 for c4,cI,cT,_ in c6:aN.setdefault(((c4>>20)&4095,(cI>>20)&4095),set()).add((cT>>20)&4095)
aN=tuple((k_[0],k_[1],tuple(v_))for k_,v_ in aN.items())
def cv(f):
 N=[0]*15
 for h,c in enumerate(f):
  if c:
   g=c.to_bytes(t,'little')
   for e in range(0,t,Z):
    a=Y(g[e:e+Z],'little');b=h
    while a:d=N[b];N[b]=d^a;a&=d;b+=1
 return N
def aT(aD,R,J):
 am=[];ah=[];Y,T,ao,au,X,a5,a3,az=aD;del aD
 for e in range(R):
  f,m,s,a9,h,d,B,aF=Y[e],T[e],ao[e],au[e],X[e],a5[e],a3[e],az[e];n=(a9-U(f)-L(f,m,s))&j;aW=(n-a9-aF-S(h)-K(h,d,B)-V[0])&j;u=(-B-V[1])&j;l=(cV-cJ-aW)&j;p=(l-c5-u)&j;a4,O,ay=f^m,f&m,h^d;am.append((f,m,s,h,d,n,u,l,p));i=aL(cA,l,H);w=aL(i,n,H);aa=p-0x76fa8983;g=[-(aa>>a&1)&H for a in range(5)]
  for aZ,F in(([(i[a]&(-(a4>>a&1)&H))^(-(O>>a&1)&H)for a in range(5)],0),([(w[a]&(-(ay>>a&1)&H))^(-(d>>a&1)&H)for a in range(5)],0),([i[a]^H for a in range(5)],H),([i[a+2]^i[a+13]^i[a+22]for a in range(5)],0),([w[a+6]^w[a+11]^w[a+25]for a in range(5)],0)):
   for a in range(5):A,E=g[a],aZ[a];g[a]=A^E^F;F=A&E|(A^E)&F
  t=(g[0]|g[1]|g[2]|g[3]|g[4])^H;P=[]
  while t:
   Z=t&-t;k=Z.bit_length()-1;t^=Z;aB=b3[k];P.append((k,[((p+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+(O|(b&a4))+(((c>>6)|(c<<26))^((c>>11)|(c<<21))^((c>>25)|(c<<7)))+(d^(c&ay))-b)&j)for aG in bS for b in((l-(aB^aG))&j,)for c in((b+n)&j,)]))
  ah.append(P)
 del Y,T,ao,au,X,a5,a3,az;ak=[];a1=[];ac,Q=aI[0][0],aI[0][1];aQ=tuple((q>>6,r>>6)for q,r in zip(ac,Q))
 for ax in(0,1):
  v=bytearray(1<<25);ae=ax*2;aE=array("Q");at=aE.append
  for o in range(R):
   for k,b1 in ah[o]:
    for an in(0,1):
     a8=b1[ae+an]
     if(a8-0x76fa8983)&63:continue
     aJ=((a8-0x76fa8983)&j)>>6&33554431;af=o<<17|k<<8|(ae+an)<<6
     for ab in(0,1):
      aw=(aJ-(ab<<17))&33554431;aO=(aw>>6)&127
      for C in(0,1,2):
       if aO<C:break
       ap=(aw-(C<<6))&33554431;aH=(C<<3)|(ab<<1)
       for aA in(0,1)if(ap>>11)&3 else(0,):
        z=(ap-(aA<<11))&33554431;ag=(z-4194304)&33554431;v[z]=1;v[ag]=1;ar=aH|(aA<<2);at((af|ar)<<25|z);at((af|ar|1)<<25|ag)
  _,_,aV,aK=aI[ax];aq={};aY=aq.get
  for ad,aj in zip(aV,aK):
   aN,b0=ad>>6,aj>>6
   for N,(aU,aS)in enumerate(aQ):
    if v[aM:=((aS^b0)-(aU^aN))&33554431]:aq.setdefault(aM,[]).append((ac[N]^ad,Q[N]^aj))
  del v
  for a0 in aE:
   W=aY(a0&33554431)
   if W is not None:
    x=a0>>25;aP,aC,k,o=x&63,x>>6&3,x>>8&511,x>>17;f,m,s,h,d,n,u,l,p=am[o];M=b3[k]^bS[aC];aR=a1 if o>=J else ak
    for q,r in W:
     if not cy((M-r)&j):continue
     aX=(r-q)&j;b=(l-M)&j;c=(b+n)&j;I,G,al,ai=U(b),L(b,f,m),S(c),K(c,h,d);a7=cb[aP];a6=(aX-(((p+I+G+al+ai-b)&j)-a7&j))&j
     if a6&0x3fffffff:continue
     y=(q-(u-I-G-al-ai))&j;av=(s+y-I-G)&j;a2=(-U(y)-L(y,b,f)-d-S(av)-K(av,c,h)-V[2])&j;aR.append((o,b,y,(a7-a6)&j,a2,(cd-cD-q-a2)&j))
 return ak+a1
def ci(bY,R,J,aQ,ac):
 ah=[0]*R;aU=[0]*R;cK=bE=B=bL=y=bV=0;al=[[0]*6 for _ in ac];dH=bi.get
 for a in bY:
  if a[0]>=J:al[aQ[a[0]]][0]+=1;cK+=1
 for aA in range(0,len(bY),a0):
  N=bytearray();aI=[bytearray()for _ in range(21)];bw=bytearray();aD=[];eg=[au.extend for au in aI]
  E=bY[aA:aA+a0];aS=len(E);r=E if aS==a0 else E+[E[0]]*(a0-aS);bW=aj((1<<aS)-1);bs={};aa=ba=0
  for ck,a in enumerate(E):
   if a[0]>=J:a6=aQ[a[0]];aa|=1<<ck;bs[a6]=bs.get(a6,0)|(1<<ck)
  if aa:ba=aj(aa)if aa!=(1<<aS)-1 else bW;ep=[(al[a6],ac[a6]==64,bg)for a6,bg in bs.items()];bF=[0]*9;bd=[0]*9;bj=[0]*9;bM=[0]*9;bn=[0]*9
  aE=T([a[4]for a in r],32);c8=[aj(a)for a in aE[:11]];A=[aj(a)for a in aE[11:14]];bT=[a.to_bytes(Z,'little')for a in aE[20:32]];del aE;b8=[a.to_bytes(Z,'little')for a in T([a[3]>>20 for a in r],12)];b6=[aj(a)for a in T([((5-(a[3]>>11))>>1)&3 for a in r],2)];ax=[aj(a)for a in T([a[5]&0x7fffffff for a in r],31)];aV,ez=a3(cf,c8);del c8;c5,d2,cA,bU,bJ,a8,aY,m,a2,ar,ag=aV;cY=m.to_bytes(t,'little')
  for c2 in range(18):
   dW,dz=a3(ax[:7],b2[4*c2][:7]);n,dM=a3(aV[:7],dW);s,ae,a9,am=bU^m^n[0],bJ^a2^n[1],a8^ar^n[2],ag^aY^n[3];dX,dP=s^am^bJ,c5^am;bv,bp,bN=n[4],n[5],n[6];dg,eq,ek,dZ,dh,dx,dk=[a.to_bytes(t,'little')for a in(m^bv,a2^bp,ar^bN,s,ae,a9,am)]
   for cF in(0,1):
    dG,et=a3(ax[7:10],b2[4*c2+cF][7:10],dz);bb,d4=a3(aV[7:10],dG,dM);ds,eG,en=bb[0],bb[1],bb[2];dV,dw=m^bv^a8^eG,a2^bp^aY^en
    for de in(0,2):
     a5=4*c2+cF+de;cW=b2[a5];G,d8=a3(ax[10:21],cW[10:21],et);cD=G[0];cZ=ag^cD;aw=cZ^d4;cn=(ag&cD)|(cZ&d4);cQ=ar^bN^m^aw;dt=cQ.to_bytes(t,'little');p,h,M,dp,eu=G[1:4],G[4:8],G[8:11],G[4],G[8];cr,_=a3(ax[21:],cW[21:],d8);d3=[];bB=q
     for u in cr:d3.append(u^bB);bB=(u^q)&bB
     for ca in(0,1):
      v=q if ca else 0;b1=ag^ds^v;d7=dX^b1^eu;c=(M[0]&s)|((M[0]^s)&d7);b=M[1]^ae;bD=b^c;c=(M[1]&ae)|(b&c);b=M[2]^a9;bI=b^c;d6=(M[2]&a9)|(b&c);ak,ai=dV^bD,dw^bI;dy,e2,dK=bJ^ak,a8^ai,bU^v;eB,eH,dr,dn,eb=[a.to_bytes(t,'little')for a in(ak,ai,b1,a8^bD,aY^bI)]
      for aP,bz in((0,cr),(1,d3)):
       cq=bz[0]^am;bf=cq^d6;di=(bz[0]&am)|(cq&d6);bQ=cQ^bf;c7=dP^bQ^dp^v;c=(h[0]&v)|((h[0]^v)&c7);b=h[1]^ak;ev=b^c;c=(h[1]&ak)|(b&c);b=h[2]^ai;e6=b^c;c=(h[2]&ai)|(b&c);b=h[3]^bQ;dB=b^c;bA=(h[3]&bQ)|(b&c);g=((bA^d7)^q)&bW
       if not g:continue
       b3,b0,aF=d2^s^ev,cA^ae^e6,bU^a9^dB;an,ad,ay=b3^m^bv,b0^a2^bp,aF^ar^bN;b=p[0]^an;dj=b^cn;c=(p[0]&an)|(b&cn);b=p[1]^ad;db=b^c;c=(p[1]&ad)|(b&c);b=p[2]^ay;df=b^c;bA=(p[2]&ay)|(b&c);g&=(bA^c7)^q
       if not g:continue
       b4=((an^q)&A[0])|(((an^A[0])^q)&ez);b=ad^A[1];ei=b^b4;b4=((ad^q)&A[1])|((b^q)&b4);ct=((ei^b6[0])|((ay^A[2]^b4)^b6[1]))^q;aK=g&ba
       if not aK:
        g&=ct
        if not g:continue
       cX,cB,cw,az,aB,bl=b3^a8^bD,b0^aY^bI,aF^m^bf,s^v^dj,ak^ae^db,ai^a9^df;X=di;bS=0;ea=(b3,b0,aF,b1,cX,cB,cw,az,aB);em=(az^a2^b1,aB^ar^cX,bl^ag^cB,c5^an^cw,d2^ad^az,cA^ay^aB,dK^bl,dy,e2);e=[]
       for k in range(9):
        bu,aX,bo=ea[k],em[k],bz[1+k];aJ=bu^bo^X;cL=aJ^aX^bS
        if k<8:X=bu&bo|(bu^bo)&X;bS=(aJ^q)&aX if not k else((aJ^q)&aX|(aJ^aX^q)&bS)
        if aK:e.append(cL^q)
        elif k!=0 and k!=2:
         g&=cL^q
         if not g:break
       if aK:
        cz=aK&e[8];cM=cz&e[3];cP=cM&e[4];cC=cP&e[5];eE=cC&e[6]
        for cx,bt in((bF,cz),(bd,cM),(bj,cP),(bM,cC),(bn,eE)):
         c1=0
         while bt:cy=cx[c1];cx[c1]=cy^bt;bt&=cy;c1+=1
        g&=e[8]&e[3]&e[4]&e[5]&e[6]&e[7]&e[1]&ct
       if g:
        bq=g.to_bytes(t,'little');l=[bK.start()for bK in bk.finditer(bq)];x=len(l);av=len(N);bw.extend((b'\xff' if ca else b'\0')*x)
        cI=(dg,eq,ek,cY,dt,dZ,dh,dx,dk,eB,eH,dr,dn,eb,b3.to_bytes(t,'little'),b0.to_bytes(t,'little'),aF.to_bytes(t,'little'),az.to_bytes(t,'little'),aB.to_bytes(t,'little'),bl.to_bytes(t,'little'),bf.to_bytes(t,'little'))
        if x==1:
         a7=l[0];N.append(bq[a7])
         for ab in range(21):aI[ab].append(cI[ab][a7])
        else:
         cN=_ig(*l);N.extend(cN(bq))
         for ab in range(21):eg[ab](cN(cI[ab]))
        aD.append((av,x,a5,aP,l))
  del ax,aV,A,b6,bW,cY
  if aa:
   del ba;bG=(bF,bd,bj,bM,bn);bE,B,bL,y,bV=[dN+sum(ey.bit_count()<<au for au,ey in enumerate(bh))for dN,bh in zip((bE,B,bL,y,bV),bG)];cJ=[cv(bh)for bh in bG]
   for da,e0,dD in ep:
    for cS in(1,2,3,4,5)if e0 else(1,3):d1=cJ[cS-1];da[cS]+=sum((d1[i]&dD).bit_count()<<i for i in range(15)if d1[i])
   del bF,bd,bj,bM,bn,bG,cJ
  W=len(N)
  if W:
   d=(1<<(W<<3))-1;e9,eD,dq,dY,eh,ex,er,ec,dI,dU,dT,dS,eC,eo,b5,be,b7,eF,dd,dE,cT=[Y(au,'little')for au in aI];del aI;e1=Y(bw,'little');del bw;cm=[c&(Z-1)for _,_,_,_,eA in aD for c in eA]
   if W==1:a7=cm[0];by=[bC[a7]for bC in bT];bZ=[u[a7]for u in b8]
   else:cu=_ig(*cm);by=[Y(bytes(cu(bC)),'little')for bC in bT];bZ=[Y(bytes(cu(u)),'little')for u in b8]
   del bT,b8;b9=(b5^e9,be^eD,b7^dq,e1,dU,dT,eh^cT,ex,er,ec,dI,b5,be,b7,dS,b5^eC,be^eo,b7^dY^cT,eF,dd,dE);ce=b9[9:21]
   def cH(c3,dQ,aq):
    H=[]
    for O,a1 in zip(c3,dQ):b=O^a1;H.append(b^aq);aq=((O^d)&a1)|((b^d)&aq)
    return H
   def el(c3,dm,F):
    H=[]
    for f in range(12):
     aC=c3[f]
     if(dm>>f)&1:H.append((aC^d)^F);F=aC|F
     else:H.append(aC^F);F=aC&F
    return H
   ed=cH(ce,by,0);dO=cH(ce,by,d);d5=(z>>20)&4095;cE=(I>>20)&4095;cl=0;Q=[d]
   for cp in bZ[6:11]:Q=[a&(cp^d)for a in Q]+[a&cp for a in Q]
   cs=[sum(Q[i]for i in range(32)if(bg>>i)&1)for bg in aG];cb=[]
   for cR in(ed,dO):
    aO=[d]
    for cO in cR[6:9]:aO=[a&(cO^d)for a in aO]+[a&cO for a in aO]
    aW=sum(ef&ao for ef,ao in zip(aO,cs))
    if aW:cb.append((cR,aW))
   del Q,cs
   for cV,ee,dv in aN:
    e3,es=d5&cV,d5^cV
    for cj,aW in cb:
     du=[(d if(e3>>f)&1 else 0)^(cj[f]if(es>>f)&1 else 0)for f in range(12)]
     for e4 in(0,d):
      c0=el(cj,ee,e4);ew=[0 if(cE>>f)&1 else c0[f]for f in range(12)]
      for co in dv:
       cU=(c0[11]if(co>>11)&1 else(c0[11]^d))&aW
       if not cU:continue
       dA=cE&co;dF=[(d if(dA>>f)&1 else 0)^ew[f]for f in range(12)]
       for bc in(0,d):
        bX=cU
        for O,a1,ao in zip(du,dF,bZ):
         b=O^a1;bX&=(b^bc^ao)^d
         if not bX:break
         bc=((O^d)&a1)|((b^d)&bc)
        cl|=bX
   c6=(Y(N,'little')&cl).to_bytes(W,'little');del N;bH=[bK.start()for bK in bk.finditer(c6)];dc=[bx.to_bytes(W,'little')for bx in b9]if bH else();del b9
   if bH:
    cc=0;av,x,a5,aP,l=aD[0]
    for aT in bH:
     while aT>=av+x:cc+=1;av,x,a5,aP,l=aD[cc]
     ej,_=bm[a5];e5,e8=divmod(l[aT-av],Z);aM=c6[aT];c9,_,a4=bP[e5];d9=e8<<3;do=(c9&2097151)if aP else(c9&4194303)
     while aM:
      cd=aM&-aM;ch=cd.bit_length()-1;aM^=cd;cG,dC,d0,bO,cg,dl=r[d9|ch];o=((a4+cg)&2047)|sum((bx[aT]>>ch&1)<<i for i,bx in enumerate(dc,11));w=(o-cg)&j
      if not((aG[(w>>26)&7]>>((bO>>26)&31))&1):continue
      bR=(dl+ej-((((o>>7)|(o<<25))^((o>>18)|(o<<14))^(o>>3))-o))&j
      if(bR&4194303)!=do:continue
      dJ=(((w>>11)&31)<<3)|((bO>>12)&7)
      for aH in(bR,(bR-2097152)&j):
       c4=dH((aH<<8)|dJ)
       if c4:
        for P,e7,C,aZ in c4:
         aL=(w+e7)&j
         if(L(z,P,w)-K(I,C,aL))&j==bO and(aL^C)>>31==0:
          if not br((aR-at-aL-S(af)-K(af,I,C)-V[10])&j):continue
          dL=(dC+z-U(P)-L(P,w,d0))&j;dR=(d0+ap-U(z)-L(z,P,w))&j
          if not br((I-z-dL-S(C)-K(C,aL,dR)-V[8])&j):continue
          ah[cG]+=1;aU[cG]+=aZ
 return ah,aU,(cK,bE,B,bL,y,bV),al
def aq(k,a):
 if k<=0:return D(0)
 f=D("0.05")
 if k>=a:return(f.ln()/D(a)).exp()
 g=D(1)-f;ab,e=D(0),D(k)/D(a)
 for _ in range(130):
  b=(ab+e)/D(2);d=D(1)-b;h=b/d;c=(D(a)*d.ln()).exp();aa=c
  for m in range(1,k):c=c*D(a-m+1)/D(m)*h;aa+=c
  if aa>g:ab=b
  else:e=b
 return ab
c9=hl.sha256(A[1240:1272]+b"panel").digest()
def ch():
 c=lambda l:hl.sha256(l).digest();d=A[1304:1432];assert c(b"abc")==d[:32]and c(by)==d[32:64]and c(bM)==d[64:96];aG=st.unpack_from("<8I",A,1432);F=st.unpack_from("<24I",A,1464);a=json.loads(A[1560:]);t,s,E,q,(b1,G,n,z,r,p,B,y)=a["o"],a["c"],a["s"],a["f"],a["p"];b={};h=i=0
 for e,w,j,x in E:
  h+=e*w;i+=e*j
  for v,C,g in x:k=f"{v}:{t[C]}";b[k]=b.get(k,0)+e*g
 assert c(json.dumps(b,sort_keys=True,separators=(",",":")).encode())==d[96:];bg=sum(s[k.split(":")[0]][k.split(":")[1]]*g for k,g in b.items())+5*h+3*i+sum(O*(3*(ae-1)*m+(ae-1)*o+3*ae)for ae,m,o,O in q)+64*67133+G;aB=D(2).ln();bf=(-D(z)*aB).exp();f=(-D(n)*aB).exp();ax=D(r)*(f*f+D(2)**(-32)*f)+D(4831789056)*D(2)**(-256);assert ax<D(2)**(-70);return bg,bf,ax,aB,b1,aG,F,p.split(),B,[u.encode()for u in y.split()]
bg,bf,ax,aB,b1,aG,cb,bA,az,(ct,cO,cg,cX)=ch();ai=lambda x,n=4:x.to_bytes(n,"little");a2=lambda x:hl.sha256(x).digest();cW=json.loads(sys.stdin.read());ba=cW["trials"];ak=len(ba);assert ak>=1;aO=ak*a9;am=[[]for _ in range(8)];bb=[];bQ=[];bn=[];ac=[];M=[[]for _ in range(16)];bs=[]
for y,av in enumerate(ba):
 a5=int(av["trial"]);E=bytes.fromhex(av["seed"]);ay=ai(a5);ad=st.unpack_from("<I",a2(ct+E+ay),0)[0]&2047;O=64 if a5<1 else 2;bQ.append(ad);bn.append(16+aO+len(M[0]));ac.append(O);aA=a2(c9+ad.to_bytes(8,"big"));c0=st.unpack("<16I",a2(aA+b"\0")+a2(aA+b"\x01"))
 for ce in range(O):
  for o in range(15):M[o].append(c0[o])
  M[15].append((c0[15]+ce)&j);bs.append(y)
 for m in range(a9):
  aK=ai(m);aV=st.unpack("<8I",a2(cO+E+ay+aK))
  for k in range(8):am[k].append(aV[k])
  a1=0;b6=-1
  while b6<0:
   bX=Y(a2(cg+E+ay+aK+ai(a1,2)),"little")
   for _ in range(15):
    aa=bX&131071
    if aa<98304:b6=aa;break
    bX>>=17
   a1+=1
  bb.append(b6)
bt=st.unpack(">8I",A[1272:1304]);del A;bF=bJ([[bt[m]]*8 for m in range(8)],8);b8=[bN(bF[o],8)[0]for o in range(16)];bC=[[b8[o]]*16 for o in range(15)]+[[(b8[15]+i)&j for i in b"\0ILUiqu\x83\x84\x87\x92\xa2\xad\xae\xd8\xf7"]];ae=b4([T(gx)for gx in bC],16)
ar=len(M[0]);bq=(-ar)&7;J=16+aO;R=J+ar;aF=bJ(am,aO);aF[15]=F(aF[15],T(bb,32));aD=b4(aF,aO);r=[x[:ar]for x in b4([T(gx+[0]*bq)for gx in M],ar+bq)];c1=[ae[k]+aD[k]+r[k]for k in range(8)];del am,bb,M,bt,bF,b8,bC,ae,aF,aD,r;_gc.collect();aE=aT(c1,R,J);del c1,aI;_gc.collect();aQ=[-1]*J+bs
ah,aU,cl,al=ci(aE,R,J,aQ,ac);assert tuple(ah[:16])==(0,4,0,0,4,1,1,1,4,2,5,3,2,2,3,1);bh=9830400*bG;c2=(1<<32)-((1<<32)%bh);aM=[];au=0;aC=0
if ak==256:assert all(cl[u]<az[u]*ar/98304.0 for u in range(6))
for y,av in enumerate(ba):
 a5=int(av["trial"]);E=bytes.fromhex(av["seed"]);ay=ai(a5);aP=0;aJ=0
 for m in range(a9):
  aJ+=1;bl=min(bh,aU[16+y*a9+m])
  if bl>0:
   aK=ai(m);a1=0
   while True:
    bz=st.unpack_from("<I",a2(cX+E+ay+aK+ai(a1,2)),0)[0]
    if bz<c2:cN=bz%bh;break
    a1+=1
   if cN<bl:aP+=1
 ad=bQ[y];bx=bn[y];bO=ah[bx]+ah[bx+1];bL=int(bO==((by[ad>>1]>>((ad&1)*4))&15));X=al[y];O=ac[y]
 if O==64:a6=[X[u]/(az[u]*64/98304.0)for u in range(6)];be=sum(X[u]>=az[u]for u in range(6))+(a6[1]>=1.0)+(a6[3]>=1.0)
 else:a6=[X[1]/(az[1]*O/98304.0),X[3]/(az[3]*O/98304.0)];be=sum(x>=1.0 for x in a6)
 b5=round(max(a6),6);assert a5==y and aJ==a9 and 0<=aP<=a9 and bL==1 and be==0;au+=aP;aC+=aJ;aM.append({"trial":a5,"message_a_hex":None,"message_b_hex":None,"observations":dict(zip(bA,(a5,aJ,aP,ad,2,bO,bL,1,O,be,b5)))})
def M(d,e):
 f=aq(d,e);b=D(98304)*D(bG)*f*bf
 if d<=0 or b<=ax:return 0,0.0,""
 c=int(((-D("0.61").ln())/((b-ax)*(D(1)-D(3)/D(2048)))).to_integral_value(rounding=RC));a=((D(c*bg+4546+b1)/59073).ln()/aB).quantize(D("1e-12"),rounding=RC);return c,float(a),str(a)
co,_,cq=M(77,4096);assert co==cc and cq==cp and len(aM)==ak and aC==ak*a9
if ak>1:aw,bd,cR=M(au,aC);bT=int(au>0 and 0<aw<(1<<62)and bd>0 and cR!="");assert bT==1,(aC,au,aw,bd);aM[-1]["observations"].update(dict(zip(bA[11:],(au,aC,aw,bd,bT))))
sys.stdout.write(json.dumps({"schema_version":1,"trials":aM},separators=(",",":"),sort_keys=True))
