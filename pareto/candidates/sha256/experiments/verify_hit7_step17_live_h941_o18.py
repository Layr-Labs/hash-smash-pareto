import hashlib,json,lzma,math,struct as st,sys;i,S,aE,aa,az,ah=range,st.unpack_from,st.unpack,st.pack,hashlib.shake_256,int.from_bytes;a=0xFFFFFFFF;y=0x80000000;aJ,be,O,aQ=0xEEFFE000,y,0xEBFBC9A8,0xFFDFD000;aA=[0]*8+[y,aJ,be,O,aQ,0,0,0];an=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));F=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in i(2,168)if all(n%d for d in i(2,n))])
def b2(d,b):
 a=0
 for c in d:N=ord(c);a=a*91+(N-33)-(N>34)-(N>61)-(N>92)
 return a.to_bytes(b,"big")
P=lzma.decompress(b2("$zt.8M?:jweNTBW)>1%Wss@TBmT[U>J3uSzAgwMdrWxo/V+~^kC,!**&B|OI,!Sx;roDUwLS+ccF,IlZc&qVgiRA]vZj'nf:#rz&E,<`7j01Rz,,#b7*Y@3EeF>}_/bj^sxFL0gOG{,&O.Jl|&6,Ue@/>k*}#9Ybt>)V>d9?]!$66CQ:LVcd5ZFGKiPR~M`?LTDU{3R*GEL`Lhb:351dFAJ,jzV<POe&5WXS>Y{)Tkb_3KFlC$h{:r*{;k6x|?})m,&X$xk94X<PbQHf-tD&4IWC!h7pzQ*z3jA7lmRd20Iol;(eigpNI)JQtIO!C`hUDN.<5ObD'IQLfv-$Z'Ob'-<;I?;CXyJf}B7oH`HJ+@nHl$,3;tZ?3/sK9fA/}4EaTP9W4.6Dg%({fZ%'2}I<Z~R?MPYxcn#0<+8-'Ye{x}:pNLsb6TUd]Nx}E-6g}a~DT`Pl^I5;U(/O,dKAFk-0H5WXw-p8dwT'9^p|mVa}GI$(NKn;S<)H)'sLn~ikE>;'s0`*9Iw{sd%3dspM}K]o']hKE)j'ua1Lh;a)+jnU<*V:HMKnmQxw:8mMa!gf+|7&$;ahAyS/[-/D^6Yz&a0v4yDS@P7Ht+a;'KMtcYG/B/;W*%:HZo0N.t#d$uT)+)'IAXUq<SQ3|t%pM'XQPFrrtR{:wANkD(1K;.F!Cm)W3bLK#p5>x'^a{/4Fr5m6z5TDy?p<3jA$a:(KOn4G?[A]ua-yv@_c:Q(^P-{gj<+Ac{UyAiaa^p}A~LIFA*.//j~*hm32BLOD|zqS9;(X?6'OEGoST.4Egc0Vx^Tuh,KjY|RQw(+^:hQHYmpu^g(r'6ejT_oXiG`#kh%8ZRfl+70muHsF`k$![9[Uz.P*|6Uss~]*K/t3]7vXapjBi'kM-zv9pXRI.(kD4-mnnO$L/bXi9~/AKJXCD]$sXw[88d6U84F4+'E{r;|r[>9k((GElC}8Sctx&YVBH~`0JUf<n.~T%,r,qlYkuTo>[*BkEUIheDl0A$LhZL3{iHyBNG*a';xpBH!|@_^^<<q%ghmJ,&{N0ZeIBq9U]XNvfTE.r'w#K!!et>!b<HLkYmpt(M<,r;T08$!v$7*M0#jbEJ4o;;fdM*Sqqg^#R.n8petX@O7&:L`fQ`NMjvw*5]?q{dmP+D,F?e},v&XZL.uB0I<J|cjd{FYLocxqolqh&/3",965),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1177];z,I,J,a1,A,L,U,ap,a4,ay,a9,a5,ba,b3,aW,ac,at,M,aF,aw,av,a6,a3,a0,a2,bj,b7,aH,aD=S("<29I",P,660);a7={d^s:c<<14 for b in i(8)for d,c in(S("<IH",P,776+6*b),)for s in(0,y)};bb,aI=S("<8I",P,824),P[856:].decode().split();b9=S(">15I",P,0);b6=S("<18I",P,60);K=tuple((h+(128 if k&1 else 0)+(134218752 if k&2 else 0))&a for h in b6 for k in i(4));aR=tuple((m,(m-2097152)&a)for m in K);b8=tuple((m,(m-2097152)&a)for m in S("<16I",P,132));ax=tuple(S(">B7I",P,196+29*b)for b in i(16));aS=(0,y,0x40000000,0xC0000000);bg=23666.700061/98304.0;Y=tuple((2097152*p|(k+d),l,365166592+2097152*(d==15)*(1-p),int(d==15))for d in(15,13,17)for k,l in((10880,16784),(10112,16528),(10848,16768),(10080,16512))for p in((1,0)if d==15 else(1,)));G=lambda x,n:((x>>n)|(x<<(32-n)))&a;B=lambda x:G(x,2)^G(x,13)^G(x,22);r=lambda x:G(x,6)^G(x,11)^G(x,25);o=lambda x:G(x,7)^G(x,18)^(x>>3);C=lambda x:G(x,17)^G(x,19)^(x>>10);q=lambda e,f,g:((e&f)^((~e&a)&g))&a;t=lambda m,h,c:(m&h)^(m&c)^(h&c);ae=lambda w:((o((w+y)&a)-o(w))&a)==285220864;aL=lambda w:((o((w+aJ)&a)-o(w))&a)==100794368
def ao(a):
 for c,b in((13,20),(24,10),(28,3)):
  if(o(a)>>c)&1:a^=1<<b
 return a
def H(s,w,y=39):
 c=list(w)
 for b in i(16,39):c.append((C(c[b-2])+c[b-7]+o(c[b-15])+c[b-16])&a)
 m,h,e,k,d,g,f,j=s;p=[];u=[]
 for n in i(y):l=(j+r(d)+q(d,g,f)+F[n]+c[n])&a;x=(B(m)+t(m,h,e))&a;j,f,g,d,k,e,h,m=f,g,d,(k+l)&a,e,h,m,(l+x)&a;p.append(m);u.append(d)
 return[(s[b]+v)&a for b,v in enumerate((m,h,e,k,d,g,f,j))],p,u,c
def aG(s,w,x,u,v):
 m,h,e,d,c,g,f,l=s;j=(w,x,u,v,z,I,J,a1,A,L,U,ap);p=[]
 for b in i(12):n=(B(m)+t(m,h,e))&a;k=(j[b]+d-n)&a if b<8 else j[b];o=(k-d)&a;p.append((o-l-r(c)-q(c,g,f)-F[b])&a);l,f,g,c,d,e,h,m=f,g,c,k,e,h,m,(o+n)&a
 return p+[a4,ay,a9,a5]
def aj(c,f,e=39):j=[(f[b]+aA[b])&a for b in i(16)];_,l,m,d=H(c,f,e);_,k,h,g=H(c,j,e);return l,m,d,k,h,g,[(g[b]-d[b])&a for b in i(39)]
def b4():
 k,x=0x907dc1a7,0xafffc9fe;v=(C(M^y)-C(M))&a;A=(o(M^y)-o(M))&a;E=(r(a2)-r(a0))&a;z=(q(a2,a3,k)-q(a0,a6,ac))&a;n=[];l=0;m=0;w=(0x7cccee4e-ba)&a;D=(0x907c34a3-aW)&a
 for f,h in aR:
  if h!=(f-2097152)&a:continue
  for c in(f,h):n.append(c);g=(M+c)&a;j=(av+c)&a;d=(a0+c)&a;e=(a2+c)&a;p=(D+(r(e)-r(d))+(q(e,a3,k)-q(d,a6,ac)))&a;B=(t(j,aw,x)-t(j,aF,b3))&a;l+=((j>>31)==1 and(d^e)==17319937 and(C(g^y)-C(g))&a==v and(o(g^y)-o(g))&a==A and(w+p)&a==0 and(p+B)&a==y and(r(e)-r(d))&a==E and(q(e,a3,k)-q(d,a6,ac))&a==z)
  m+=all((((f-947923599)&a)==((h-945826447)&a))and(((f-947923599-s)&a)==((h-945826447-s)&a))for s in(0,305419896,0xfedcba98))
 u=all(((K[4*b+1]-K[4*b])&a)==128 and((K[4*b+2]-K[4*b])&a)==134218752 and((K[4*b+3]-K[4*b])&a)==134218880 for b in i(18));return l,len(set(n)),m,int(u)
aZ,bc=C(a9),C(a5);aX,am,ad,ai,a8=(L-2*I+B(z)-r(A)-F[9])&a,(ap-a1-r(U)-q(U,L,A)-F[11])&a,(a1-B(J)-t(J,I,z))&a,(J-B(I))&a,(U-J-r(L)-F[10])&a;aO=[(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)];ak=[0x3ffe3c0f|b>>6<<4|(b&7)<<7|(b>>3&7)<<14 for b in i(512)];bd={s[0]for s in Y};aU={}
for X,Z,aY,_ in Y:
 for b in i(512):
  E=((aY+((b>>6&3)<<22))|Z|(b>>3&1)<<15|b&7|(b>>4&1)*65536|(b>>5&1)<<19|b>>8<<31)&a
  if(o((E+O)&a)-o(E))&a not in a7:continue
  D=(am-E)&a;v=(D-ad)&a;W=(ai-t(I,z,v))&a;R=(a8-W-q(L,A,D))&a
  if R&4194303==X:aU.setdefault(R,[]).append((v,W,D,E))
aV={};aN={}
for aK,bh in aU.items():
 b0=aK&2047
 for al,af,ab,bf in bh:
  for Z in i(128):
   if((t(z,al,Z)-q(A,ab,Z+af))&127)==3:
    for u in i(Z,2048,128):
     if((t(z,al,u)-q(A,ab,(u+af)&2047))&2047)==387:aN.setdefault((aK,u),[]).append((al,af,ab,bf));aV.setdefault(b0,set()).add(u)
aC=[(943718400|X,X&2047,pf,sorted(aV[X&2047]))for X,_,_,pf in Y if X&2097152];Q=[sum(1<<j for j in i(32)if o(1<<j)>>h&1)for h in i(32)]
def aM(y):
 a=[(Q[h]^1<<h,0)for h in i(6)]+[(Q[h],0)for h in(10,13,24,28)]+[(Q[0]^Q[11],0),(Q[3]^Q[20],1),(Q[2]^Q[30],y)];e=[];d=0
 for c in i(32):
  j=next((b for b in i(d,len(a))if a[b][0]>>c&1),None)
  if j is None:continue
  a[d],a[j]=a[j],a[d];t,s=a[d]
  for b in i(len(a)):
   if b!=d and a[b][0]>>c&1:a[b]=(a[b][0]^t,a[b][1]^s)
  e.append(c);d+=1
 m=sum(1<<c for(_,x),c in zip(a,e)if x);p=[1<<l|sum(1<<c for(r,_),c in zip(a,e)if r>>l&1)for l in i(32)if l not in e]
 def n(v,u,w):
  g,k=[u],[w]
  for q in v:g+=[f^q for f in g];z=o(q);k+=[f^z for f in k]
  return g,k
 return n(p[:15],0,0)+n(p[15:],m,o(m))
aq=aM(0),aM(1);
aT=(y,)+(0,)*14+(1024,)
def b1(cU,p=256,T=63):
 d8=bytes.fromhex(cU);bo=[0]*p;ca=cg=co=c8=0;aB=[];bp=[];bP=bS=None;n=(1<<512)-1;d9=[sum(1<<b for b,cX in enumerate(ak)if(-cX&a)>>h&1)for h in i(32)]
 for bE in i(0,p,256):
  cp=[];c2=[]
  for a7 in i(min(256,p-bE)):
   al=bE+a7;cw=aE('>16I',az(b"h932_e2e:"+d8+al.to_bytes(2,"big")).digest(64));bp.append(cw);d,_,_,_=H(an,cw);S=(d[3]-B(d[0])-t(d[0],d[1],d[2]))&a;cG=(S-d[3]-d[7]-r(d[4])-q(d[4],d[5],d[6])-F[0])&a;b4=(-d[6]-F[1])&a;a5=(at-aZ-cG)&a;ag=(a5-aX-b4)&a;cE,dt,dm=d[0]^d[1],d[0]&d[1],d[4]^d[5];cp.append((d,S,b4,a5,ag));m=[0]*32;ap=[0]*32;bx=bi=0
   for h in i(32):bF,ao,bk=-(a5>>h&1)&n,d9[h],-(S>>h&1)&n;aM=bF^ao^bx;bx=bF&ao|(bF^ao)&bx;m[h]=aM;cO=aM^bk^bi;bi=aM&bk|(aM^bk)&bi;ap[h]=cO
   O=[-((ag-0x76fa8983)>>h&1)&n for h in i(5)]
   def cD(bM,j=0):
    for h in i(5):G,bu=O[h],bM[h];O[h]=G^bu^j;j=G&bu|(G^bu)&j
   for bM,j in(([(m[h]&(-(cE>>h&1)&n))^(-(dt>>h&1)&n)for h in i(5)],0),([(ap[h]&(-(dm>>h&1)&n))^(-(d[5]>>h&1)&n)for h in i(5)],0),([m[h]^n for h in i(5)],n),([m[h+2&31]^m[h+13&31]^m[h+22&31]for h in i(5)],0),([ap[h+6&31]^ap[h+11&31]^ap[h+25&31]for h in i(5)],0)):cD(bM,j)
   Y=(O[0]|O[1]|O[2]|O[3]|O[4])^n;be=[]
   while Y:
    ad=Y&-Y;Z=ad.bit_length()-1;Y^=ad;a9=[]
    for cH in aS:k=(a5-(ak[Z]^cH))&a;a6=(k+S)&a;a9.append((ag+B(k)+t(k,d[0],d[1])+r(a6)+q(a6,d[4],d[5])-k)&a)
    be.append((Z,a9))
   c2.append(be)
  dr=tuple(zip(aq[0][0],aq[0][1]))
  for cu in(0,1):
   ai={};bf=bytearray(1<<22);bZ=cu*2
   for a7,be in enumerate(c2):
    for Z,a9 in be:
     for ce in(0,1):
      bY=a9[bZ+ce]
      if(bY-0x76fa8983)&63:continue
      d6=a7<<17|Z<<8|(bZ+ce)<<6
      for bz,aK in enumerate(aO):
       Q=((bY-aK)&a)>>6&33554431;bf[Q>>3]=1;x=d6|bz;J=ai.get(Q)
       if J is None:ai[Q]=x
       elif type(J)is int:ai[Q]=[J,x]
       else:J.append(x)
   dg=ai.get;_,_,dq,cZ=aq[cu]
   for c3,c9 in zip(dq,cZ):
    for ci,c4 in dr:
     if not bf[((c4^c9)-(ci^c3))>>9&4194303]:continue
     c=ci^c3;f=c4^c9;b6=dg((f-c)>>6&33554431)
     if b6 is not None:
      dn=(f-c)&a
      for x in((b6,)if type(b6)is int else b6):
       bz,cC,Z,a7=x&63,x>>6&3,x>>8&511,x>>17;d,S,b4,a5,ag=cp[a7];bR=ak[Z]^aS[cC]
       if not aL((bR-f)&a):continue
       k=(a5-bR)&a;a6=(k+S)&a;by,bD,cm,cr=B(k),t(k,d[0],d[1]),r(a6),q(a6,d[4],d[5]);aK=aO[bz];bW=(dn-(((ag+by+bD+cm+cr-k)&a)-aK&a))&a
       if bW&0x3FFFFFFF:continue
       y=(c-(b4-by-bD-cm-cr))&a;cs=(d[2]+y-by-bD)&a;ab=(-B(y)-t(y,k,d[0])-d[5]-r(cs)-q(cs,a6,d[4])-F[2])&a;aB.append((bE+a7,d,k,y,(aK-bW)&a,ab,(M-bc-c-ab)&a))
   ai.clear();del bf
 def a3(a9,cW,j=0):
  V=[]
  for C,X in zip(a9,cW):
   if not C:V.append(X^j);j&=X
   elif C is g:V.append((X^g)^j);j|=X
   else:J=C^X;V.append(J^j);j=C&X|J&j
  return V,j
 def bn(bO,ao,di=1):
  bI=len(bO);bt=(-bI)&7;bh=bI+bt;dl=aa(f"<{bh}I",*(bO+[0]*bt)if bt else bO);cL,cP,cR,dp=(ah(e*(bh//len(e)),"little")for e in(b"\x01",b"\x03\0",b"\x0f\0\0\0",b"\xff"+b"\0"*7));Y=(1<<bI)-1;N=[]
  for ax in i(ao):e=(ah(dl[ax>>3::4],"little")>>(ax&7))&cL;e=(e|e>>7)&cP;e=(e|e>>14)&cR;e=(e|e>>28)&dp;N.append((ah(e.to_bytes(bh,"little")[::8],"little")&Y)*di)
  return N
 s=512;c5=(1<<s)-1;cv=s*len(K);cF=cv>>3;g=(1<<cv)-1;aU=g//c5;cB={aD:[sum(c5<<(bs*s)for bs,bG in enumerate(K)if(((bG-aD)&0x7fffffff)>>h)&1)for h in i(31)]for aD,_,_,_ in aC}
 for cf in i(0,len(aB),s):
  b5=aB[cf:cf+s];bm=len(b5);b9=b5 if bm==s else b5+[b5[0]]*(s-bm);d3=((1<<bm)-1)*aU;bQ=bn([e[5]&16383 for e in b9],14,aU);dd,au=bQ[:11],bQ[11:14];c0=bn([((5-(e[4]>>11))>>1)&3 for e in b9],2,aU);dc=bn([e[6]&0x7fffffff for e in b9],31,aU)
  for aD,de,cK,d2 in aC:
   aF,_=a3(dc,cB[aD])
   if cK:
    bU=list(aF);w=g
    for h in i(21,31):C=aF[h];bU[h]=C^w;w=w&(C^g)
    bT=((0,aF),(1,bU))
   else:bT=((0,aF),)
   for bK in d2:
    c,ds=a3([g if(bK>>h)&1 else 0 for h in i(11)],dd)
    for da,P in bT:
     f,cJ=a3(c,P[:11]);am,aP,aQ,b8=c[3]^c[7]^f[0],c[4]^c[8]^f[1],c[5]^c[9]^f[2],c[10]^c[6]^f[3];cz,d4,cY,dk,d5=am^b8^c[4],c[0]^b8,c[7]^f[4]^c[5]^f[8],c[8]^f[5]^c[6]^f[9],c[9]^f[6]^c[7]^f[10]
     for dh in(0,1):
      a4=g if dh else 0;ay=c[10]^f[7]^a4;c6=cz^ay^P[18];(_,aV,aW,bX),cQ=a3(P[18:22],(am,aP,aQ,b8),c6);ba,aw,bH=cY^aV,dk^aW,d5^bX;cb=d4^bH^P[14]^a4;(_,dj,cx,cN),bv=a3(P[14:18],(a4,ba,aw,bH),cb);l=((bv^c6)^g)&d3
      if not l:continue
      b2,b3,b0=c[1]^am^dj,c[2]^aP^cx,c[3]^aQ^cN;ac,ar,aJ=b2^c[7]^f[4],b3^c[8]^f[5],b0^c[9]^f[6];(cS,d0,cI),bv=a3(P[11:14],(ac,ar,aJ),cJ);l&=(bv^cb)^g
      if not l:continue
      w=((ac^g)&au[0])|(((ac^au[0])^g)&ds);cj=ar^au[1];cy=cj^w;w=((ar^g)&au[1])|((cj^g)&w);l&=((cy^c0[0])|((aJ^au[2]^w)^c0[1]))^g
      if not l:continue
      bA,bw,bJ,aI,a1,bq=b2^c[5]^aV,b3^c[6]^aW,b0^c[7]^bX,am^a4^cS,ba^aP^d0,aw^aQ^cI;bN=cQ;bL=0
      for Q,br,bC in zip(i(9),(b2,b3,b0,ay,bA,bw,bJ,aI,a1),(aI^c[8]^ay,a1^c[9]^bA,bq^c[10]^bw,c[0]^ac^bJ,c[1]^ar^aI,c[2]^aJ^a1,c[3]^a4^bq,c[4]^ba,c[5]^aw)):
       bl=P[22+Q];G=br^bl^bN;bN=br&bl|(br^bl)&bN;db=G^bC^bL;bL=(G^g)&bC|(G^bC^g)&bL
       if Q not in(0,2):
        l&=db^g
        if not l:break
      if l:
       cM=[e.to_bytes(cF,'little')for e in(ac,ar,aJ,a4,ba,aw,bH,am,aP,aQ,b8,b2,b3,b0,ay,bA,bw,bJ,aI,a1,bq)]
       while l:
        ad=l&-l;bj=ad.bit_length()-1;l^=ad;bs,ax=divmod(bj,s);bG,cT=aR[bs];al,d,k,y,ck,ab,df=b9[ax];cV,d1=bj>>3,bj&7;bB=((bK+ab)&2047)|sum(((a1[cV]>>d1)&1)<<b for b,a1 in enumerate(cM,11));u=(bB-ab)&a
        if not(bb[(u>>26)&7]>>((ck>>26)&31)&1):continue
        do=(o(bB)-bB)&a
        for d7,af in((0,bG),(1,cT)):
         R=((df+af)-do)&a
         if R&2047!=de or R&4194303 not in bd:continue
         for v,W,D,E in aN.get((R,bK),()):
          aY=(u+W)&a
          if(t(z,v,u)-q(A,D,aY))&a==ck and(aY^D)>>31==0:
           if not ae((a8-aY-q(L,A,D))&a):continue
           aV=(k+z-B(v)-t(v,u,y))&a;aW=(y+I-B(z)-t(z,v,u))&a
           if not ae((A-z-aV-r(D)-q(D,aY,aW)-F[8])&a):continue
           U=aG(d,k,y,u,v)
           ch,cc,c7,cl,cn,du,b7=aj(d,U)
           if c7[16]==at and c7[17]==(M+af)&a and U[11]==E and ch[17]==cl[17]==(av+af)&a and cc[17]==(a0+af)&a and cn[17]==(a2+af)&a and(cl[18]-ch[18])&a==aH and cn[18]==cc[18]and aL(U[9])and not any(b7[18:24])and b7[24]==100794368 and b7[25]==b7[27]==0:
            bo[al]+=1;c1=[(U[c]+aA[c])&a for c in i(16)]
            if bP is None and((H(H(d,U)[0],aT)[0][7]^H(H(d,c1)[0],aT)[0][7])&T)==0:bP,bS=aa('>32I',*bp[al],*U).hex(),aa('>32I',*bp[al],*c1).hex()
            if d7==0:cg+=1
            elif da:co+=1
            else:c8+=1
           else:ca+=1
 cd=sum(bo);cq=cd/p;cA=sum((e-cq)**2 for e in bo)/(p-1);bV=math.log(200.0);ct=cq+math.sqrt(2*cA*bV/p)+7*64*bV/(3*(p-1));return p,len(aB),cd,cg,co,c8,ca,ct,int(ct>=bg),bP,bS
ar=int(((o((a4+aQ)&a)-o(a4)+O)&a)==0);au=int(((r(A^y)-r(A))&a)==32505792)
def bi(aE,T=63):
 G=x=w=X=P=aL=S=0;y=set();aq=set();am,ad,ai,a8=(ap-a1-r(U)-q(U,L,A)-F[11])&a,(a1-B(J)-t(J,I,z))&a,(J-B(I))&a,(U-J-r(L)-F[10])&a;l={};ag=0
 for c in i(1<<12):
  b=((365183104+((c>>9&3)<<22))|(c&7)|((c>>3&1)<<4)|((c>>4&1)<<8)|((c>>5&1)<<15)|((c>>6&1)<<16)|((c>>7&1)<<19)|((c>>8&1)<<21)|((c>>11&1)<<31))&a
  if(b^(b+O))&a!=aD or(o((b+O)&a)-o(b))&a not in a7:continue
  D=(am-b)&a;v=(D-ad)&a;W=(ai-t(I,z,v))&a;R=(a8-W-q(L,A,D))&a;ag+=1;l.setdefault(R&4194303,[]).append((b,b&16784,365166592|(b&2097152)))
 n={(d,h[0][1],h[0][2],1 if len(h)==192 else 0)for d,h in l.items()if len(h)==192 or(len(h)==96 and d&2097152 and d&15 in(1,13))};a5=int(ag==4096 and len(l)==48 and n==set(Y)and len({d&4095 for d,_,_,_ in n})==12 and{943718400|d for d,_,_,_ in n}=={943718400|aK[0]for aK in Y});aN={b for d,_,_,_ in n for b,_,_ in l[d]};al,ah,V,a4=b4()
 for af,aB,m,aJ,u,v,E,aC in ax:
  ac,K=af>>1,af&1;p=b8[ac][K];N,_,_,_=H(an,list(b9)+[aB]);ae=aG(N,m,aJ,u,v);e,j,a9,g,f,aM,s=aj(N,ae);C=all(e[k]==g[k]and j[k]==f[k]for k in i(8))and ae[11]==E and a9[17]==(M+p)&a and a9[18]==aM[18]==aC and e[16]==aF and g[16]==aw and e[17]==g[17]==(av+p)&a and j[16]==a6 and f[16]==a3 and j[17]==(a0+p)&a and f[17]==(a2+p)&a and(f[15]-j[15])&a==bj and(g[15]-e[15])&a==b7;G+=C;x+=(C and K==0);w+=(C and K==1);aq.add(ac);X+=(g[18]-e[18])&a==aH and f[18]==j[18];P+=not any(s[18:24])and s[24]==100794368 and s[25]==s[27]==0;ao=(o((E+O)&a)-o(E))&a;ak=a7.get(ao,0)
  if ak>0:y.add(ao);aL+=ak
  S+=((E^(E+O))&a)==aD
 Q,aQ,aA,aR,at,ay,aa,az,aO,Z,aP=b1(aE,256,T);ab=int(ar and au and a5);m=int(G==X==P==S==16 and x==8 and w==8 and a5 and al==144 and ah==144 and V==72 and a4==1 and len(aN)==2304 and len(y)==5 and ab and Q==256 and aa==0);assert m==1;return Z,aP,dict(zip(aI[:16],(G,int(x==8 and w==8),al,ah,V,a4,len(y),ab,Q,aA,at+ay,aa,round(az,6),aO,int(Z is not None),m)))
def b5(w,z,T=63):
 d=aE('>24I',az(bytes.fromhex(w)).digest(96));j=ax[0][6];q=sum((o((l+O)&a)-o(l))&a in a7 for h in d[:16]for l in((j^h&0xE8E91000)&a,));m=sum(ae(ao(h))for h in d[:16]);c=list(d[:16]);c[8:16]=[ao(c[8]),332162092,ao(c[10]),j,a4,ay,a9,a5];c[1]=(M-C(a5)-c[10]-o(c[2]))&a;c[0]=(at-C(a9)-c[9]-o(c[1]))&a;s,_,_,_=H(an,d[:16]);t,x,k,v,u,_,f=aj(s,c,8);n=int(all(t[g]==v[g]and x[g]==u[g]for g in i(8)));p=int(f[23]==f[25]==f[27]==0 and f[24]==100794368 and(f[26]!=y or(C((k[26]+y)&a)-C(k[26]))&a!=2109440 or not any(f[28:])));e=list(d[:16])+[0]*5
 for b in i(4,-1,-1):e[b]=(d[b+16]-C(d[b+14])-d[b+9]-o(e[b+1]))&a
 for b in i(16,21):e[b]=(C(e[b-2])+e[b-7]+o(e[b-15])+e[b-16])&a
 r=int(e[16:21]==list(d[16:21]));assert n and ar and p and r and au and q==m==16;return None,None,dict(zip(aI[16:],(n,ar,p,q,m,r,au)))
aB=json.loads(sys.stdin.read());V=aB.get("event",{});T=int(V.get("mask_hex","3f"),16)&a if V.get("kind")=="digest-xor-mask" else 63;aP=[]
for ag in aB["trials"]:b=int(ag["trial"]);m,h,N=bi(ag["seed"],T)if b==0 else b5(ag["seed"],b,T);aP.append({"trial":b,"message_a_hex":m,"message_b_hex":h,"observations":N})
sys.stdout.write(json.dumps({"schema_version":1,"trials":aP},separators=(",",":"),sort_keys=True))
