import hashlib,json,lzma,math,struct as st,sys;i,V,aV,ab,aN,am=range,st.unpack_from,st.unpack,st.pack,hashlib.shake_256,int.from_bytes;a=0xFFFFFFFF;v=0x80000000;aS,bi,R,aL=0xEEFFE000,v,0xEBFBC9A8,0xFFDFD000;ay=[0]*8+[v,aS,bi,R,aL,0,0,0];at=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));F=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in i(2,168)if all(n%d for d in i(2,n))])
def b4(d,b):
 a=0
 for c in d:H=ord(c);a=a*91+(H-33)-(H>34)-(H>61)-(H>92)
 return a.to_bytes(b,"big")
P=lzma.decompress(b4("$zt.8M?:jweNTBW)>1%Wss@TBmT[U>J3uSzAgwMdrWxo/V+~^kC,!**&B|OI,!Sx;roDUwLS+ccF,IlZc&qVgiRA]vZj'nf:#rz&E,<`7j01Rz,,#b7*Y@3EeF>}_/bj^sxFL0gOG{,&O.Jl|&6,Ue@/>k*}#9Ybt>)V>d9?]!$66CQ:LVcd5ZFGKiPR~M`?LTDU{3R*GEL`Lhb:351dFAJ,jzV<POe&5WXS>Y{)Tkb_3KFlC$h{:r*{;k6x|?})m,&X$xk94X<PbQHf-tD&4IWC!h7pzQ*z3jA7lmRd20Iol;(eigpNI)JQtIO!C`hUDN.<5ObD'IQLfv-$Z'Ob'-<;I?;CXyJf}B7oH`HJ+@nHl$,3;tZ?3/sK9fA/}4EaTP9W4.6Dg%({fZ%'2}I<Z~R?MPYxcn#0<+8-'Ye{x}:pNLsb6TUd]Nx}E-6g}a~DT`Pl^I5;U(/O,dKAFk-0H5WXw-p8dwT'9^p|mVa}GI$(NKn;S<)H)'sLn~ikE>;'s0`*9Iw{sd%3dspM}K]o']hKE)j'ua1Lh;a)+jnU<*V:HMKnmQxw:8mMa!gf+|7&$;ahAyS/[-/D^6Yz&a0v4yDS@P7Ht+a;'KMtcYG/B/;W*%:HZo0N.t#d$uT)+)'IAXUq<SQ3|t%pM'XQPFrrtR{:wANkD(1K;.F!Cm)W3bLK#p5>x'^a{/4Fr5m6z5TDy?p<3jA$a:(KOn4G?[A]ua-yv@_c:Q(^P-{gj<+Ac{UyAiaa^p}A~LIFA*.//j~*hm32BLOD|zqS9;(X?6'OEGoST.4Egc0Vx^Tuh,KjY|RQw(+^:hQHYmpu^g(r'6ejT_oXiG`#kh%8ZRfl+70muHsF`k$![9[Uz.P*|6Uss~]*K/t3]7vXapjBi'kM-zv9pXRI.(kD4-mnnO$L/bXi9~/AKJXCD]$sXw[88d6U84F4+'E{r;|r[>9k((GElC}8Sctx&YVBH~`0JUf<n.~T%,r,qlYkuTo>[*BkEUIheDl0A$LhZL3{iHyBNG*a';xpBH!|@_^^<<q%ghmJ,&{N0ZeIBq9U]XNvfTE.r'w#K!!et>!b<HLkYmpt(M<,r;T08$!v$7*M0#jbEJ4o;;fdM*Sqqg^#R.n8petX@O7&:L`fQ`NMjvw*5]?q{dmP+D,F?e},v&XZL.uB0I<J|cjd{FYLocxqolqh&/3",965),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1177];B,N,K,a2,z,J,S,aq,a7,aD,a8,a3,bb,bd,b8,ap,au,M,aU,aI,aa,a5,a9,a1,Y,b6,bh,aE,aB=V("<29I",P,660);a6={d^s:c<<14 for b in i(8)for d,c in(V("<IH",P,776+6*b),)for s in(0,v)};b9,aC=V("<8I",P,824),P[856:].decode().split();b5=V(">15I",P,0);bf=V("<18I",P,60);I=tuple((h+(128 if k&1 else 0)+(134218752 if k&2 else 0))&a for h in bf for k in i(4));aO=tuple((m,(m-2097152)&a)for m in I);aW=tuple((m,(m-2097152)&a)for m in V("<16I",P,132));az=tuple(V(">B7I",P,196+29*b)for b in i(16));aM=(0,v,0x40000000,0xC0000000);aX=23666.700061/98304.0;Z=tuple((2097152*p|(k+d),l,365166592+2097152*(d==15)*(1-p),int(d==15))for d in(15,13,17)for k,l in((10880,16784),(10112,16528),(10848,16768),(10080,16512))for p in((1,0)if d==15 else(1,)));G=lambda x,n:((x>>n)|(x<<(32-n)))&a;A=lambda x:G(x,2)^G(x,13)^G(x,22);r=lambda x:G(x,6)^G(x,11)^G(x,25);o=lambda x:G(x,7)^G(x,18)^(x>>3);C=lambda x:G(x,17)^G(x,19)^(x>>10);q=lambda e,f,g:((e&f)^((~e&a)&g))&a;t=lambda m,h,c:(m&h)^(m&c)^(h&c);ag=lambda w:((o((w+v)&a)-o(w))&a)==285220864;aT=lambda w:((o((w+aS)&a)-o(w))&a)==100794368
def ao(a):
 for b,c in((13,20),(24,10),(28,3)):
  if(o(a)>>b)&1:a^=1<<c
 return a
def L(s,x,y=39):
 c=list(x)
 for b in i(16,39):c.append((C(c[b-2])+c[b-7]+o(c[b-15])+c[b-16])&a)
 m,h,e,j,d,f,g,k=s;u=[];p=[]
 for n in i(y):l=(k+r(d)+q(d,f,g)+F[n]+c[n])&a;w=(A(m)+t(m,h,e))&a;k,g,f,d,j,e,h,m=g,f,d,(j+l)&a,e,h,m,(l+w)&a;u.append(m);p.append(d)
 return[(s[b]+v)&a for b,v in enumerate((m,h,e,j,d,f,g,k))],u,p,c
def aQ(w,v,s,u,y):
 m,h,e,d,c,f,g,n=w;o=(v,s,u,y,B,N,K,a2,z,J,S,aq);l=[]
 for b in i(12):p=(A(m)+t(m,h,e))&a;k=(o[b]+d-p)&a if b<8 else o[b];j=(k-d)&a;l.append((j-n-r(c)-q(c,f,g)-F[b])&a);n,g,f,c,d,e,h,m=g,f,c,k,e,h,m,(j+p)&a
 return l+[a7,aD,a8,a3]
def an(f,c,g=39):j=[(c[b]+ay[b])&a for b in i(16)];_,m,h,e=L(f,c,g);_,k,l,d=L(f,j,g);return m,h,e,k,l,d,[(d[b]-e[b])&a for b in i(39)]
def aY():
 k,D=0x907dc1a7,0xafffc9fe;B=(C(M^v)-C(M))&a;w=(o(M^v)-o(M))&a;E=(r(Y)-r(a1))&a;x=(q(Y,a9,k)-q(a1,a5,ap))&a;m=[];n=0;p=0;u=(0x7cccee4e-bb)&a;A=(0x907c34a3-b8)&a
 for g,f in aO:
  if f!=(g-2097152)&a:continue
  for c in(g,f):m.append(c);h=(M+c)&a;j=(aa+c)&a;d=(a1+c)&a;e=(Y+c)&a;s=(A+(r(e)-r(d))+(q(e,a9,k)-q(d,a5,ap)))&a;z=(t(j,aI,D)-t(j,aU,bd))&a;n+=((j>>31)==1 and(d^e)==17319937 and(C(h^v)-C(h))&a==B and(o(h^v)-o(h))&a==w and(u+s)&a==0 and(s+z)&a==v and(r(e)-r(d))&a==E and(q(e,a9,k)-q(d,a5,ap))&a==x)
  p+=all((((g-947923599)&a)==((f-945826447)&a))and(((g-947923599-l)&a)==((f-945826447-l)&a))for l in(0,305419896,0xfedcba98))
 y=all(((I[4*b+1]-I[4*b])&a)==128 and((I[4*b+2]-I[4*b])&a)==134218752 and((I[4*b+3]-I[4*b])&a)==134218880 for b in i(18));return n,len(set(m)),p,int(y)
be,bc=C(a8),C(a3);bj,ai,al,ar,a4=(J-2*N+A(B)-r(z)-F[9])&a,(aq-a2-r(S)-q(S,J,z)-F[11])&a,(a2-A(K)-t(K,N,B))&a,(K-A(N))&a,(S-K-r(J)-F[10])&a;aw=[(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)];ak=[0x3ffe3c0f|b>>6<<4|(b&7)<<7|(b>>3&7)<<14 for b in i(512)];bg={s[0]for s in Z};aF={}
for X,a0,ba,_ in Z:
 for b in i(512):
  E=((ba+((b>>6&3)<<22))|a0|(b>>3&1)<<15|b&7|(b>>4&1)*65536|(b>>5&1)<<19|b>>8<<31)&a
  if(o((E+R)&a)-o(E))&a not in a6:continue
  D=(ai-E)&a;y=(D-al)&a;W=(ar-t(N,B,y))&a;Q=(a4-W-q(J,z,D))&a
  if Q&4194303==X:aF.setdefault(Q,[]).append((y,W,D,E))
aR={};ax={}
for aP,b7 in aF.items():
 aZ=aP&2047
 for af,aj,ac,b1 in b7:
  for a0 in i(128):
   if((t(B,af,a0)-q(z,ac,a0+aj))&127)==3:
    for u in i(a0,2048,128):
     if((t(B,af,u)-q(z,ac,(u+aj)&2047))&2047)==387:ax.setdefault((aP,u),[]).append((af,aj,ac,b1));aR.setdefault(aZ,set()).add(u)
aA=[(943718400|X,X&2047,pf,sorted(aR[X&2047]))for X,_,_,pf in Z if X&2097152];O=[sum(1<<j for j in i(32)if o(1<<j)>>h&1)for h in i(32)]
def aH(r):
 a=[(O[h]^1<<h,0)for h in i(6)]+[(O[h],0)for h in(10,13,24,28)]+[(O[0]^O[11],0),(O[3]^O[20],1),(O[2]^O[30],r)];e=[];d=0
 for c in i(32):
  k=next((b for b in i(d,len(a))if a[b][0]>>c&1),None)
  if k is None:continue
  a[d],a[k]=a[k],a[d];u,v=a[d]
  for b in i(len(a)):
   if b!=d and a[b][0]>>c&1:a[b]=(a[b][0]^u,a[b][1]^v)
  e.append(c);d+=1
 n=sum(1<<c for(_,s),c in zip(a,e)if s);p=[1<<j|sum(1<<c for(t,_),c in zip(a,e)if t>>j&1)for j in i(32)if j not in e]
 def q(z,y,w):
  l,g=[y],[w]
  for m in z:l+=[f^m for f in l];x=o(m);g+=[f^x for f in g]
  return l,g
 return q(p[:15],0,0)+q(p[15:],n,o(n))
ae=aH(0),aH(1);
aG=(v,)+(0,)*14+(1024,)
def b0(cH,v=256,U=63):
 cV=bytes.fromhex(cH);bq=[0]*v;cq=cf=c6=c8=0;aP=[];bA=[];bd=cg=None;n=(1<<512)-1;de=[sum(1<<b for b,d4 in enumerate(ak)if(-d4&a)>>h&1)for h in i(32)]
 for bP in i(0,v,256):
  c7=[];bX=[]
  for a5 in i(min(256,v-bP)):
   ar=bP+a5;bR=aV('>16I',aN(b"h932_e2e:"+cV+ar.to_bytes(2,"big")).digest(64));bA.append(bR);d,_,_,_=L(at,bR);a3=(d[3]-A(d[0])-t(d[0],d[1],d[2]))&a;cG=(a3-d[3]-d[7]-r(d[4])-q(d[4],d[5],d[6])-F[0])&a;b3=(-d[6]-F[1])&a;a8=(au-be-cG)&a;af=(a8-bj-b3)&a;d2,cY,cR=d[0]^d[1],d[0]&d[1],d[4]^d[5];c7.append((d,a3,b3,a8,af));m=[0]*32;av=[0]*32;bI=by=0
   for h in i(32):bp,ad,br=-(a8>>h&1)&n,de[h],-(a3>>h&1)&n;b5=bp^ad^bI;bI=bp&ad|(bp^ad)&bI;m[h]=b5;cZ=b5^br^by;by=b5&br|(b5^br)&by;av[h]=cZ
   O=[-((af-0x76fa8983)>>h&1)&n for h in i(5)]
   def dh(bK,j=0):
    for h in i(5):R,bt=O[h],bK[h];O[h]=R^bt^j;j=R&bt|(R^bt)&j
   for bK,j in(([(m[h]&(-(d2>>h&1)&n))^(-(cY>>h&1)&n)for h in i(5)],0),([(av[h]&(-(cR>>h&1)&n))^(-(d[5]>>h&1)&n)for h in i(5)],0),([m[h]^n for h in i(5)],n),([m[h+2&31]^m[h+13&31]^m[h+22&31]for h in i(5)],0),([av[h+6&31]^av[h+11&31]^av[h+25&31]for h in i(5)],0)):dh(bK,j)
   V=(O[0]|O[1]|O[2]|O[3]|O[4])^n;az=[]
   while V:
    aq=V&-V;a6=aq.bit_length()-1;V^=aq;a2=[]
    for dj in aM:k=(a8-(ak[a6]^dj))&a;X=(k+a3)&a;a2.append((af+A(k)+t(k,d[0],d[1])+r(X)+q(X,d[4],d[5])-k)&a)
    az.append((a6,a2))
   bX.append(az)
  cz=tuple(zip(ae[0][0],ae[0][1]))
  for bQ in(0,1):
   ah={};bh=bytearray(1<<22);bT=bQ*2
   for a5,az in enumerate(bX):
    for a6,a2 in az:
     for cd in(0,1):
      bZ=a2[bT+cd]
      if(bZ-0x76fa8983)&63:continue
      cT=a5<<17|a6<<8|(bT+cd)<<6
      for bF,aK in enumerate(aw):
       K=((bZ-aK)&a)>>6&33554431;bh[K>>3]=1;p=cT|bF;P=ah.get(K)
       if P is None:ah[K]=p
       elif type(P)is int:ah[K]=[P,p]
       else:P.append(p)
   d8=ah.get;_,_,d6,cW=ae[bQ]
   for cm,bY in zip(d6,cW):
    for c4,c0 in cz:
     if not bh[((c0^bY)-(c4^cm))>>9&4194303]:continue
     c=c4^cm;f=c0^bY;aY=d8((f-c)>>6&33554431)
     if aY is not None:
      dr=(f-c)&a
      for p in((aY,)if type(aY)is int else aY):
       bF,db,a6,a5=p&63,p>>6&3,p>>8&511,p>>17;d,a3,b3,a8,af=c7[a5];bU=ak[a6]^aM[db]
       if not aT((bU-f)&a):continue
       k=(a8-bU)&a;X=(k+a3)&a;bx,bw,c3,cs=A(k),t(k,d[0],d[1]),r(X),q(X,d[4],d[5]);aK=aw[bF];cb=(dr-(((af+bx+bw+c3+cs-k)&a)-aK&a))&a
       if cb&0x3FFFFFFF:continue
       w=(c-(b3-bx-bw-c3-cs))&a;cr=(d[2]+w-bx-bw)&a;ac=(-A(w)-t(w,k,d[0])-d[5]-r(cr)-q(cr,X,d[4])-F[2])&a;aP.append((bP+a5,d,k,w,(aK-cb)&a,ac,(M-bc-c-ac)&a))
   ah.clear();del bh
 def a9(a2,cD,j=0):
  T=[]
  for G,Z in zip(a2,cD):
   if not G:T.append(Z^j);j&=Z
   elif G is g:T.append((Z^g)^j);j|=Z
   else:P=G^Z;T.append(P^j);j=G&Z|P&j
  return T,j
 def bD(bm,ad,df=1):
  bk=len(bm);bf=(-bk)&7;bl=bk+bf;cU=ab(f"<{bl}I",*(bm+[0]*bf)if bf else bm);cS,do,cA,cI=(am(e*(bl//len(e)),"little")for e in(b"\x01",b"\x03\0",b"\x0f\0\0\0",b"\xff"+b"\0"*7));V=(1<<bk)-1;H=[]
  for aJ in i(ad):e=(am(cU[aJ>>3::4],"little")>>(aJ&7))&cS;e=(e|e>>7)&do;e=(e|e>>14)&cA;e=(e|e>>28)&cI;H.append((am(e.to_bytes(bl,"little")[::8],"little")&V)*df)
  return H
 s=512;cn=(1<<s)-1;cv=s*len(I);da=cv>>3;g=(1<<cv)-1;aI=g//cn;d1={b6:[sum(cn<<(bL*s)for bL,bJ in enumerate(I)if(((bJ-b6)&0x7fffffff)>>h)&1)for h in i(31)]for b6,_,_,_ in aA}
 for cj in i(0,len(aP),s):
  bb=aP[cj:cj+s];bC=len(bb);aF=bb if bC==s else bb+[bb[0]]*(s-bC);dn=((1<<bC)-1)*aI;ct=bD([e[5]&16383 for e in aF],14,aI);cx,ao=ct[:11],ct[11:14];cl=bD([((5-(e[4]>>11))>>1)&3 for e in aF],2,aI);cM=bD([e[6]&0x7fffffff for e in aF],31,aI)
  for b6,cL,cy,dc in aA:
   b4,_=a9(cM,d1[b6])
   if cy:
    cu=list(b4);x=g
    for h in i(21,31):G=b4[h];cu[h]=G^x;x=x&(G^g)
    ca=((0,b4),(1,cu))
   else:ca=((0,b4),)
   for bz in dc:
    c,dd=a9([g if(bz>>h)&1 else 0 for h in i(11)],cx)
    for dm,C in ca:
     f,d5=a9(c,C[:11]);al,aC,aW,b2=c[3]^c[7]^f[0],c[4]^c[8]^f[1],c[5]^c[9]^f[2],c[10]^c[6]^f[3];dp,ds,cF,d3,cK=al^b2^c[4],c[0]^b2,c[7]^f[4]^c[5]^f[8],c[8]^f[5]^c[6]^f[9],c[9]^f[6]^c[7]^f[10]
     for cQ in(0,1):
      S=g if cQ else 0;aR=c[10]^f[7]^S;co=dp^aR^C[18];(_,aH,aL,bW),d9=a9(C[18:22],(al,aC,aW,b2),co);b7,ba,bN=cF^aH,d3^aL,cK^bW;c1=ds^bN^C[14]^S;(_,cN,cB,dg),bu=a9(C[14:18],(S,b7,ba,bN),c1);l=((bu^co)^g)&dn
      if not l:continue
      aD,aS,aU=c[1]^al^cN,c[2]^aC^cB,c[3]^aW^dg;ai,ap,aB=aD^c[7]^f[4],aS^c[8]^f[5],aU^c[9]^f[6];(dl,cC,cX),bu=a9(C[11:14],(ai,ap,aB),d5);l&=(bu^c1)^g
      if not l:continue
      x=((ai^g)&ao[0])|(((ai^ao[0])^g)&dd);ck=ap^ao[1];d7=ck^x;x=((ap^g)&ao[1])|((ck^g)&x);l&=((d7^cl[0])|((aB^ao[2]^x)^cl[1]))^g
      if not l:continue
      bn,bO,bE,b8,a7,bv=aD^c[5]^aH,aS^c[6]^aL,aU^c[7]^bW,al^S^dl,b7^aC^cC,ba^aW^cX;bB=d9;bG=0
      for K,bH,bM in zip(i(9),(aD,aS,aU,aR,bn,bO,bE,b8,a7),(b8^c[8]^aR,a7^c[9]^bn,bv^c[10]^bO,c[0]^ai^bE,c[1]^ap^b8,c[2]^aB^a7,c[3]^S^bv,c[4]^b7,c[5]^ba)):
       bs=C[22+K];R=bH^bs^bB;bB=bH&bs|(bH^bs)&bB;cO=R^bM^bG;bG=(R^g)&bM|(R^bM^g)&bG
       if K not in(0,2):
        l&=cO^g
        if not l:break
      if l:
       d0=[e.to_bytes(da,'little')for e in(ai,ap,aB,S,b7,ba,bN,al,aC,aW,b2,aD,aS,aU,aR,bn,bO,bE,b8,a7,bv)]
       while l:
        aq=l&-l;bo=aq.bit_length()-1;l^=aq;bL,aJ=divmod(bo,s);bJ,di=aO[bL];ar,d,k,w,cw,ac,dk=aF[aJ];cP,dq=bo>>3,bo&7;bi=((bz+ac)&2047)|sum(((a7[cP]>>dq)&1)<<b for b,a7 in enumerate(d0,11));u=(bi-ac)&a
        if not(b9[(u>>26)&7]>>((cw>>26)&31)&1):continue
        cE=(o(bi)-bi)&a
        for dt,aj in((0,bJ),(1,di)):
         Q=((dk+aj)-cE)&a
         if Q&2047!=cL or Q&4194303 not in bg:continue
         for y,W,D,E in ax.get((Q,bz),()):
          b1=(u+W)&a
          if(t(B,y,u)-q(z,D,b1))&a==cw and(b1^D)>>31==0:
           if not ag((a4-b1-q(J,z,D))&a):continue
           aH=(k+B-A(y)-t(y,u,w))&a;aL=(w+N-A(B)-t(B,y,u))&a
           if not ag((z-B-aH-r(D)-q(D,b1,aL)-F[8])&a):continue
           a0=aQ(d,k,w,u,y)
           ch,cc,bS,c2,bV,du,aZ=an(d,a0)
           if bS[16]==au and bS[17]==(M+aj)&a and a0[11]==E and ch[17]==c2[17]==(aa+aj)&a and cc[17]==(a1+aj)&a and bV[17]==(Y+aj)&a and(c2[18]-ch[18])&a==aE and bV[18]==cc[18]and aT(a0[9])and not any(aZ[18:24])and aZ[24]==100794368 and aZ[25]==aZ[27]==0:
            bq[ar]+=1;ci=[(a0[c]+ay[c])&a for c in i(16)]
            if bd is None and((L(L(d,a0)[0],aG)[0][7]^L(L(d,ci)[0],aG)[0][7])&U)==0:bd,cg=ab('>32I',*bA[ar],*a0).hex(),ab('>32I',*bA[ar],*ci).hex()
            if dt==0:cf+=1
            elif dm:c6+=1
            else:c8+=1
           else:cq+=1
 c5=sum(bq);ce=c5/v;cJ=sum((e-ce)**2 for e in bq)/(v-1);cp=math.log(200.0);c9=ce+math.sqrt(2*cJ*cp/v)+7*64*cp/(3*(v-1));return v,len(aP),c5,cf,c6,c8,cq,c9,int(c9>=aX),bd,cg
ad=int(((o((a7+aL)&a)-o(a7)+R)&a)==0);ah=int(((r(z^v)-r(z))&a)==32505792)
def b2(aJ,U=63):
 G=x=v=a8=ag=aN=V=0;C=set();aw=set();ai,al,ar,a4=(aq-a2-r(S)-q(S,J,z)-F[11])&a,(a2-A(K)-t(K,N,B))&a,(K-A(N))&a,(S-K-r(J)-F[10])&a;n={};ak=0
 for c in i(1<<12):
  b=((365183104+((c>>9&3)<<22))|(c&7)|((c>>3&1)<<4)|((c>>4&1)<<8)|((c>>5&1)<<15)|((c>>6&1)<<16)|((c>>7&1)<<19)|((c>>8&1)<<21)|((c>>11&1)<<31))&a
  if(b^(b+R))&a!=aB or(o((b+R)&a)-o(b))&a not in a6:continue
  D=(ai-b)&a;y=(D-al)&a;W=(ar-t(N,B,y))&a;Q=(a4-W-q(J,z,D))&a;ak+=1;n.setdefault(Q&4194303,[]).append((b,b&16784,365166592|(b&2097152)))
 s={(d,e[0][1],e[0][2],1 if len(e)==192 else 0)for d,e in n.items()if len(e)==192 or(len(e)==96 and d&2097152 and d&15 in(1,13))};P=int(ak==4096 and len(n)==48 and s==set(Z)and len({d&4095 for d,_,_,_ in s})==12 and{943718400|d for d,_,_,_ in s}=={943718400|aK[0]for aK in Z});aH={b for d,_,_,_ in s for b,_,_ in n[d]};O,af,ab,ac=aY()
 for ap,aG,l,av,u,y,E,aF in az:
  X,H=ap>>1,ap&1;m=aW[X][H];ae,_,_,_=L(at,list(b5)+[aG]);aj=aQ(ae,l,av,u,y);f,j,T,g,h,aL,k=an(ae,aj);w=all(f[p]==g[p]and j[p]==h[p]for p in i(8))and aj[11]==E and T[17]==(M+m)&a and T[18]==aL[18]==aF and f[16]==aU and g[16]==aI and f[17]==g[17]==(aa+m)&a and j[16]==a5 and h[16]==a9 and j[17]==(a1+m)&a and h[17]==(Y+m)&a and(h[15]-j[15])&a==b6 and(g[15]-f[15])&a==bh;G+=w;x+=(w and H==0);v+=(w and H==1);aw.add(X);a8+=(g[18]-f[18])&a==aE and h[18]==j[18];ag+=not any(k[18:24])and k[24]==100794368 and k[25]==k[27]==0;I=(o((E+R)&a)-o(E))&a;au=a6.get(I,0)
  if au>0:C.add(I);aN+=au
  V+=((E^(E+R))&a)==aB
 ao,aO,ax,aP,ay,aA,a0,aD,am,a3,aM=b0(aJ,256,U);a7=int(ad and ah and P);l=int(G==a8==ag==V==16 and x==8 and v==8 and P and O==144 and af==144 and ab==72 and ac==1 and len(aH)==2304 and len(C)==5 and a7 and ao==256 and a0==0 and am==1);assert l==1;return a3,aM,dict(zip(aC[:16],(G,int(x==8 and v==8),O,af,ab,ac,len(C),a7,ao,ax,ay+aA,a0,round(aD,6),am,int(a3 is not None),l)))
def b3(t,z,U=63):
 d=aV('>24I',aN(bytes.fromhex(t)).digest(96));q=az[0][6];m=sum((o((p+R)&a)-o(p))&a in a6 for h in d[:16]for p in((q^h&0xE8E91000)&a,));k=sum(ag(ao(h))for h in d[:16]);c=list(d[:16]);c[8:16]=[ao(c[8]),332162092,ao(c[10]),q,a7,aD,a8,a3];c[1]=(M-C(a3)-c[10]-o(c[2]))&a;c[0]=(au-C(a8)-c[9]-o(c[1]))&a;w,_,_,_=L(at,d[:16]);s,y,l,u,x,_,f=an(w,c,8);j=int(all(s[g]==u[g]and y[g]==x[g]for g in i(8)));r=int(f[23]==f[25]==f[27]==0 and f[24]==100794368 and(f[26]!=v or(C((l[26]+v)&a)-C(l[26]))&a!=2109440 or not any(f[28:])));e=list(d[:16])+[0]*5
 for b in i(4,-1,-1):e[b]=(d[b+16]-C(d[b+14])-d[b+9]-o(e[b+1]))&a
 for b in i(16,21):e[b]=(C(e[b-2])+e[b-7]+o(e[b-15])+e[b-16])&a
 n=int(e[16:21]==list(d[16:21]));assert j and ad and r and n and ah and m==k==16;return None,None,dict(zip(aC[16:],(j,ad,r,m,k,n,ah)))
aK=json.loads(sys.stdin.read());T=aK.get("event",{});U=int(T.get("mask_hex","3f"),16)&a if T.get("kind")=="digest-xor-mask" else 63;aJ=[]
for av in aK["trials"]:b=int(av["trial"]);m,h,H=b2(av["seed"],U)if b==0 else b3(av["seed"],b,U);aJ.append({"trial":b,"message_a_hex":m,"message_b_hex":h,"observations":H})
sys.stdout.write(json.dumps({"schema_version":1,"trials":aJ},separators=(",",":"),sort_keys=True))
