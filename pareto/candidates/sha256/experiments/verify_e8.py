from operator import itemgetter as _ig;import gc as _gc,re as _re;bL=_re.compile(b'[^\0]');U=int.from_bytes;from array import array;from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc;import hashlib as hl,json,lzma,struct as st,sys;gc().prec=120;c9="77.984326660746";ca=0x473264e5be8d45
def c4(e,c):
 b=0
 for d in e:a=ord(d);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(c,"big")
F=lzma.decompress(c4("n%iu_*u;Eg%hoEOIW+AK0I/_:qQJlw9aMd8^uS4}6VV#k*Od@Hx`]2LXrh[V}cD*NwV@P48T:m#B2++&d5+#_mX(~zCEpg<-1?kwxL3mVD!|@JP7kAN5J;$,8Q$[Dnj4b>'}A<Qg**}*j?YI0<0aGiB4-Lj^9~x(%8Y,x6D+Dk;/$cm|u.oLjZKxL[!rh:d{M#,AmNoPPq[w(A(E6>lfxe&QF#DTOrc3J8K/X2bQ:n|Iyv(F-LWdTa0PnqCp)!'uj3~2[15YeYDivs5aR83L[<h`Dm9_OR(qrgNvmfnC3,CsZ9M{Z-qKL~Kr{X!.(:T0xg;C`u]<b1pE',J6UdciqZls)_@bfKz#5?[(:qys4~OUs/NwC:^z&_)`/TYv2'z^62v6hAButl/.GS>fPggP~UGDKBVc1nWiI'qkzwM06Qe4qj1b`dZDj]IEpSw*6;b&Sx&/x6uV:sSk@cIpuzXXW(Vh/1s`#Q,6`Va'S.a2vvP))CwSG0I_Q]Bf*osKR!p8RpZZvIVja{<ZErw'[rx84A0GZl]p[A)*xCFi~cY6CGa;]hpP)E0QF.$l1<z_[,wGO<}Jc4ST&O^&^F6b:)%%alM&*)*,fWnBmxsf/|rn(yAgx`Irj/-h3Ul;C:vC7WIh#8k`XyDEI5Qkgn|C(v6lG4V^#9Dt;N'zG,98?yz3]-9o1P7hGEEXk_1!iG3Kd@TH-eNfE[*w%nR?l2qpJ88-ALCs]C22NXa/}s68L%c'>$'h+mCM+RCVb]81Vjj,Fz$}6!0w:bodmtO,Ll7`T]Q-I.6{PIR.E#0FA{pLF3ea,Ut7F3Q|7>k!5JSsr]W7-@;CxRD~H]gfpO6D%YWh!iFs*Skl|btx7`4dvF8+zLz7$^fMX#QIu:4e@MM/@w8IkwE*20(5E#h?w?8z}oRFRo9w'H~:8kgl~1-UkA6RRK^g)X+'fn&8t~BH~0V^foq-)JRJd^kzkyzCm3mI*I3F1AZrZRUdo.bB7ewU|<@p7bH5W!F$,]enGs~5Zk@7,&giu6B)(,E.EYYooEaQ@H;Oa4S7IwtDd2^7xMVp_Eebm7(s[Iv{8!06se_@y&TzC;C%#s5|k7>YJQK4As(Bvyj3&2PHs8f,ggUpi7tygQ~dmBK{5-#)pB;E5!)'[y!On:3E)R>3%h:K{zKWr!ZAG@*9BmhEM#|l.d$QoMq8wjm.wOomG>`Ew.]/5tA'zwT?5Vr'Ya/kUeTQb?G^yDiaS-U<m9^lm$(bgQ/m]A5Bqx!Fv;P70pyw5YCWM3v%isj<M#e<UEsOo-7Eb2+Gl{KHO0]_-{LH<)|C%6yhc8%r2ec'@a1SI[ltK3qS#S}MyRsW-Z$dTbrEQ-@_&S4^?}E?|{1>r,m@4ljCMt]]T`~p|}wSN]N*,#x/PJ$kjE$'@PeYwkC~P<<T}B8OOHiZOjC$^6jP'@P/zw@HIH[bp$1ozJ.>v?E2LuB#^fg,CHXGbfWK.[vfk`)(QNF-h6BPS>tIj8.GE@sXqGw~<#:4sC'ZcvQ(2r_VwA,9#bwrO+/AGmyf?~0m]-kgw4[g3M6uOHzOcz>5k$d.^ol^Tp#hp%x^*!KLPy@c2re%9@&W^A^NWK&8&]Hg8&AkDi)C?cdVqu:dR(b?^'(Y^z]?7*)O.2Ipn%nQy{BO0IreJr?1{)KVX{KvpqE;DU^37^T5pY_:RtjiM|6(1G[O}?q7mF,7lnV%|-Y_K3D3-IvDc[L>?Xb3]fXU>&c{pp>6ov`N?H'Dci4s6IB$Xw$S>oN-^(VDN+Jg3&h`1<Bm_F|B,9_$6!~8zAD~P)l0<VB7Ih]Zf*D0H2~~$jHj,)UM~v4BSVb{B7C+w``c9B8JO/_4STwhO&Q:754]7C#Rfd^/nm&a4TxkQVZ]0;X]xt1.HKd!s<&j/AS+1Rx(h;KrP(</:xXz%7OZ%pclfN7oz*EYyxxA`w8A^L+UR$ucXg*8:x^CLoAB[R];hFZF5B@SDS'u%A_.6Zz>*TY[B/Dv<DZ/E{Z;RMH<FUj^t%6$O9}c^.]6lJ{m#GFUxR3[B63T5dUqa&JRLrWxpvD(Qg/)C1s5Ik[2N<RGB]g/*9BZNK(&Zuso,I2rE6Yi%&ua0Fahq,Z<NLPZqbXrZ-WPkg'hRO??r)F^m`)FD.as6Lx<}Qnh1rnwjw+Fk8GZOgh&v)SEY6:%!QG<I0wJ#euf>f|+QOuXExWwe''%%Dw{T2eW'OvG4_}zG+^5Pb2;tT]9+3|raCqh63Y^zgf%1`n(kk-m^@TxE#?jonm80^Q'bX6bd*(/$HUKS?SY:$Wc:w@v[Y_zO/*JL%@L@BOEiZ(+d9J7QPR&:zOb+~(p9/|n/2bS}*4eMd7LvCTok(j3s.-r0U)F5D](Lw0Qo1/;v7}rr9_7ka5X>y!M+i4e2$k-%Xi(NJ&us.$-:;ykz)V|X,CWXR%[DEhu([gj`~w6f&@y'7l'@B0l1.`#a.PcIfA!76Qc>`(+8kY'C#YbXO.#uK~^BF2~LJjO`qi~wUgi(W/L++xMdbvq>?<:<Y3y!TO+'Ee61|WcXWNa.3%Y+Sm^jXX-8(A0gG[6Y&1LJLdKix<Rp6FCg5FUt*gUEZg}^#KfE:Vj;ABI)y:jT>CD.UoQDLJ;hIn(*yf5;f;Lmc1ryh?LU2&V'bzJAUx{dPn{K#b}]eXY~`CnJ3J3U~y@^E%!][%<{qIs{K_hKlL.17BHOf1qD*MB4tE[RsC![m#FGE^%Y@WO*&{Aau}hU@(A1h)z7#J7;9-'@SCeQt+}tsm:(V[K%vq?tN^Q;B{^1Z~D.1Y*Ec7I%T8jy]kNY?m*z(a6uI.0DkT8]y4LsE[*.m$zhNS<X{{nc$n!%}7kRYqFcgOR[KxJ)E^J",2307),3,None,[{"id":33,"lc":0,"dict_size":16384}])[:7231];bk=F[:72];bT=F[72:1096];ai,bX,j=16,4,0xffffffff;bu,cH,cs=0x80000000,0xeeffe000,0xebfbc9a8;bQ=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));bv=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,312)if all(n%d for d in range(2,n))]);S=bv[:39];B,ay,aq,bU,I,ad,aR,cc,cy,cd,cG,cP=st.unpack_from("<12I",F,1096);cV={d^s:c<<14 for i in range(16)for d,c in(st.unpack_from("<IH",F,1144+6*i),)for s in(0,bu)};cb=st.unpack("<18I",bk);cT=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&j for b in cb for k in range(4));bx=tuple((a,(a-2097152)&j)for a in cT);bN=(0,0x80000000,0x40000000,0xc0000000);bJ=tuple((2097152*p|k,l,367263744-2097152*p)for k,l in((10895,16784),(10127,16528),(10863,16768),(10095,16512))for p in(1,0));bo={k:tuple((h<<8)|b for h in(range(8)if k<999 else(1,5))for b in((73,89,105,121)if k&128 else(41,105)))for k in(655,1935,623,1903)};H=lambda x,n:((x>>n)|(x<<(32-n)))&j;Q=lambda x:H(x,2)^H(x,13)^H(x,22);T=lambda x:H(x,6)^H(x,11)^H(x,25);J=lambda x:H(x,7)^H(x,18)^(x>>3);aT=lambda x:H(x,17)^H(x,19)^(x>>10);K=lambda e,f,g:((e&f)^((~e)&g))&j;N=lambda a,b,c:(a&b)^(a&c)^(b&c);bz=lambda w:((J((w+bu)&j)-J(w))&j)==285220864;cL=lambda w:((J((w+cH)&j)-J(w))&j)==100794368;ct=tuple(sum(((v>>i)&1)<<(32*i)for i in range(8)).to_bytes(32,"little")for v in range(256))
def W(aE,e=32):
 b=len(aE);o=st.pack(f"<{b}I",*aE);d,g,aW,f=(int.from_bytes(a*(b//len(a)),"little")for a in(b"\x01",b"\x03\x00",b"\x0f\0\0\0",b"\xff"+b"\0"*7));c=[]
 for m in range(e):a=(int.from_bytes(o[m>>3::4],"little")>>(m&7))&d;a=(a|a>>7)&g;a=(a|a>>14)&aW;a=(a|a>>28)&f;c.append(int.from_bytes(a.to_bytes(b,"little")[::8],"little"))
 return c
def bM(c,a):return st.unpack(f"<{a}I",sum(int.from_bytes(b"".join(ct[d]for d in c[b].to_bytes(a>>3,"little")),"little")<<b for b in range(32)).to_bytes(4*a,"little"))
def C(g,h):
 e=[0]*32;b=0
 for a in range(32):d,c=g[a],h[a];f=d^c;e[a]=f^b;b=(d&c)|(f&b)
 return e
def aI(g,f,e):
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
aN=lambda x,i,m,k,s=0:[x[(b+i)&31]^x[(b+m)&31]^(0 if s and b>=32-k else x[(b+k)&31])for b in range(32)];ci=lambda a:aN(a,2,13,22);cF=lambda e:aN(e,6,11,25);c5=lambda w:aN(w,7,18,3,1);c6=lambda w:aN(w,17,19,10,1)
def au(b,c,e,d):return[(b[a]&c[a])^((b[a]^d)&e[a])for a in range(32)]
def cW(d,c,b):return[(d[a]&c[a])^(d[a]&b[a])^(c[a]&b[a])for a in range(32)]
def bK(a,k,m,j):
 a=list(a);b,d,f,h,c,e,g,i=[list(n)for n in k]
 for o in range(m):
  if o>=16:a.append(C(C(c6(a[o-2]),a[o-7]),C(c5(a[o-15]),a[o-16])))
  ao=C(C(C(i,cF(c)),au(c,e,g,j)),aI(a[o],bv[o],j));l=C(ci(b),cW(b,d,f));i,g,e,c,h,f,d,b=g,e,c,C(h,ao),f,d,b,C(ao,l)
 return b,d,f,h,c,e,g,i
def b6(e,b):a=(1<<b)-1;c=[[a if(bQ[m]>>f)&1 else 0 for f in range(32)]for m in range(8)];return[bM(aI(d,bQ[m],a),b)for m,d in enumerate(bK(e,c,39,a))]
def bP(ar,e):c=(1<<e)-1;a=[0]*32;f=[c if(320>>b)&1 else 0 for b in range(32)];g=[c if b==31 else 0 for b in range(32)];r=[W(ar[m])for m in range(8)];return[C(r[m],d)for a6 in(0,1)for m,d in enumerate(bK(list(r)+[a,[c if a6 and b==0 else 0 for b in range(32)],g,a,a,a,a,f],r,64,c))]
cw,cr=aT(cy),aT(cd);cS,cq,c7,c2,c3=(ad-2*ay+Q(B)-T(I)-S[9])&j,(cc-bU-T(aR)-K(aR,ad,I)-S[11])&j,(bU-Q(aq)-N(aq,ay,B))&j,(aq-Q(ay))&j,(aR-aq-T(ad)-S[10])&j;aV=tuple(0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512));b3={}
for a5,af,cA in bJ:
 aZ=a5&2047;Y=(0,1024)if(af&256)==0 else(0,)
 for cx in(1,2,5,6):
  for L in Y:
   for al in range(64):
    bf=((cA+(((al>>3)&3)<<22))|af|cx|L|((al&1)<<15)|(((al>>1)&1)<<16)|(((al>>2)&1)<<19)|(((al>>5)&1)<<31))&j;bc=cV[(J((bf+cs)&j)-J(bf))&j];y=(cq-bf)&j;O=(y-c7)&j;z=(c2-N(ay,B,O))&j;aL=(c3-z-K(ad,I,y))&j
    if(aL&4194303)==a5:
     by=z&2047;b5=0
     for a4 in bo[aZ]:
      bW=N(B,O,a4)&2047;bG=K(I,y,(a4+by)&2047)&2047
      if((bW-bG)&2047)==387:b5|=1<<((((a4+by)>>11)<<1)|(bW<bG))
     if b5:
      bZ,bt,bw,cB=(B>>11)&31,(O>>11)&31,(I>>11)&31,(z>>11)&31;cC,cM,a2,cU=bZ&bt,bZ^bt,bw&((y>>11)&31),~bw&31;cz=(O,z,y,bc)
      for aX in range(32):
       bR=0
       for b0 in range(4):
        if(b5>>b0)&1:
         b8=((cC^(cM&aX))-(a2^(cU&((aX+cB+(b0>>1))&31)))-(b0&1))&31
         if(b8&17)==17 and((b8>>1)&7)<3:bR|=1<<((b8>>1)&7)
       for bA in(0,1,2):
        if(bR>>bA)&1:b3.setdefault((aL<<8)|(aX<<3)|bA,[]).append(cz)
c1=tuple((943718400|a5,a5&2047,bo[a5&2047])for a5,_,_ in bJ if a5&2097152);bV=tuple((ag,aZ,a4)for ag,aZ,fn in c1 for a4 in fn);R=[sum(1<<m for m in range(32)if J(1<<m)>>b&1)for b in range(32)]
def bE(m):
 a=[(R[d]^1<<d,0)for d in range(6)]+[(R[d],0)for d in(10,13,24,28)]+[(R[0]^R[11],0),(R[3]^R[20],1),(R[2]^R[30],m)];e=[];o=0
 for c in range(32):
  h=next((b for b in range(o,len(a))if a[b][0]>>c&1),None)
  if h is None:continue
  a[o],a[h]=a[h],a[o];q,s=a[o]
  for b in range(len(a)):
   if b!=o and a[b][0]>>c&1:a[b]=(a[b][0]^q,a[b][1]^s)
  e.append(c);o+=1
 k=sum(1<<c for(_,n),c in zip(a,e)if n);l=[1<<L|sum(1<<c for(p,_),c in zip(a,e)if p>>L&1)for L in range(32)if L not in e]
 def r(w,v,t):
  i,g=[v],[t]
  for j in w:i+=[f^j for f in i];u=J(j);g+=[f^u for f in g]
  return i,g
 return r(l[:15],0,0)+r(l[15:],k,J(k))
aG=(bE(0),bE(1));G=(1<<512)-1;cl=tuple(sum(1<<i for i,w in enumerate(aV)if(-w&j)>>b&1)for b in range(32))
def a7(f,g,a=0):
 d=[]
 for b,c in zip(f,g):
  if not c:d.append(b^a);a&=b
  elif c is q:d.append((b^q)^a);a|=b
  else:e=b^c;d.append(e^a);a=(b&c)|(e&a)
 return d,a
a0=2048;a1=256;t=15360;b4=(1,2,4,8,16,32,64,128);cE=(1<<a0)-1;q=(1<<(60*a0))-1;ae=lambda x:U(x.to_bytes(a1,'little')*60,'little');b7={0:0,(1<<60)-1:q};bY=lambda f:(m_:=sum((1<<i)for i,x in enumerate(bV)if f(x)))and(b7[m_]if m_ in b7 else b7.setdefault(m_,sum((cE<<(i*a0))for i in range(60)if(m_>>i)&1)));cj=[bY(lambda x:(x[2]>>b)&1)for b in range(11)];bj=tuple(tuple(bY(lambda x:(((dA-x[0])&0x7fffffff)>>b)&1)for b in range(31))for dA,_ in bx);aQ={}
for cm in b3.values():
 for cN,cu,ck,_ in cm:aQ.setdefault(((cN>>20)&4095,(cu>>20)&4095),set()).add((ck>>20)&4095)
aQ=tuple((k_[0],k_[1],tuple(v_))for k_,v_ in aQ.items())
def ch(h):
 L=[0]*15
 for f,c in enumerate(h):
  if c:
   g=c.to_bytes(t,'little')
   for d in range(0,t,a1):
    a=U(g[d:d+a1],'little');b=f
    while a:e=L[b];L[b]=e^a;a&=e;b+=1
 return L
def aT(aw,X,P):
 ag=[];aj=[];a0,ap,am,a6,Y,U,af,ab=aw;del aw
 for e in range(X):
  f,l,x,ao,g,d,z,aF=a0[e],ap[e],am[e],a6[e],Y[e],U[e],af[e],ab[e];o=(ao-Q(f)-N(f,l,x))&j;aH=(o-ao-aF-T(g)-K(g,d,z)-S[0])&j;B=(-z-S[1])&j;q=(cG-cw-aH)&j;s=(q-cS-B)&j;av,ah,ad=f^l,f&l,g^d;ag.append((f,l,x,g,d,o,B,q,s));p=aI(cl,q,G);y=aI(p,o,G);Z=s-0x76fa8983;h=[-(Z>>a&1)&G for a in range(5)]
  for aW,F in(([(p[a]&(-(av>>a&1)&G))^(-(ah>>a&1)&G)for a in range(5)],0),([(y[a]&(-(ad>>a&1)&G))^(-(d>>a&1)&G)for a in range(5)],0),([p[a]^G for a in range(5)],G),([p[a+2]^p[a+13]^p[a+22]for a in range(5)],0),([y[a+6]^y[a+11]^y[a+25]for a in range(5)],0)):
   for a in range(5):J,E=h[a],aW[a];h[a]=J^E^F;F=J&E|(J^E)&F
  v=(h[0]|h[1]|h[2]|h[3]|h[4])^G;a1=[]
  while v:
   ae=v&-v;n=ae.bit_length()-1;v^=ae;aA=aV[n];a1.append((n,[((s+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+(ah|(b&av))+(((c>>6)|(c<<26))^((c>>11)|(c<<21))^((c>>25)|(c<<7)))+(d^(c&ad))-b)&j)for aZ in bN for b in((q-(aA^aZ))&j,)for c in((b+o)&j,)]))
  aj.append(a1)
 del a0,ap,am,a6,Y,U,af,ab;M=[];al=[];aS=tuple((i>>6,r>>6,i,r)for i,r in zip(aG[0][0],aG[0][1]))
 for O in(0,1):
  u=bytearray(1<<22);ax=O*2;aK=array("Q");a2=aK.append
  for m in range(X):
   for n,aL in aj[m]:
    for aa in(0,1):
     W=aL[ax+aa]
     if(W-0x76fa8983)&63:continue
     b1=((W-0x76fa8983)&j)>>6&33554431;a8=m<<17|n<<8|(ax+aa)<<6
     for ai in(0,1):
      aq=(b1-(ai<<17))&33554431;aY=(aq>>6)&127
      for L in(0,1,2):
       if aY<L:break
       ac=(aq-(L<<6))&33554431;aP=(L<<3)|(ai<<1)
       for at in(0,1)if(ac>>11)&3 else(0,):
        t=(ac-(at<<11))&33554431;I=(t-4194304)&33554431;u[t>>3]|=b4[t&7];u[I>>3]|=b4[I&7];az=aP|(at<<2);a2((a8|az)<<25|t);a2((a8|az|1)<<25|I)
  _,_,aO,aR=aG[O];ay={};aJ=ay.get
  for an,V in zip(aO,aR):
   aN,aB=an>>6,V>>6
   for aE,b2,aD,aC in aS:
    k=((b2^aB)-(aE^aN))&33554431
    if(aU:=u[k>>3])and aU&b4[k&7]:ay.setdefault(k,[]).append((aD^an,aC^V))
  del u
  for a3 in aK:
   a4=aJ(a3&33554431)
   if a4 is not None:
    w=a3>>25;aQ,aX,n,m=w&63,w>>6&3,w>>8&511,w>>17;f,l,x,g,d,o,B,q,s=ag[m];R=aV[n]^bN[aX];aM=al if m>=P else M
    for i,r in a4:
     if not cL((R-r)&j):continue
     b0=(r-i)&j;b=(q-R)&j;c=(b+o)&j;C,H,ak,a7=Q(b),N(b,f,l),T(c),K(c,g,d);a5=c8[aQ];a9=(b0-(((s+C+H+ak+a7-b)&j)-a5&j))&j
     if a9&0x3fffffff:continue
     A=(i-(B-C-H-ak-a7))&j;au=(x+A-C-H)&j;ar=(-Q(A)-N(A,b,f)-d-T(au)-K(au,c,g)-S[2])&j;aM.append((m,b,A,(a5-a9)&j,ar,(cP-cr-i-ar)&j))
 return M+al
def co(bB,X,P,aS,a9):
 ac=[0]*X;aF=[0]*X;d1=bE=z=bU=A=bg=0;am=[[0]*6 for _ in a9];dn=b3.get
 for a in bB:
  if a[0]>=P:am[aS[a[0]]][0]+=1;d1+=1
 for at in range(0,len(bB),a0):
  s=bytearray();aO=[bytearray()for _ in range(21)];bP=bytearray();b0=[];dO=[ai.extend for ai in aO]
  E=bB[at:at+a0];aB=len(E);r=E if aB==a0 else E+[E[0]]*(a0-aB);bh=ae((1<<aB)-1);bn={};Y=bK=0
  for cp,a in enumerate(E):
   if a[0]>=P:Z=aS[a[0]];Y|=1<<cp;bn[Z]=bn.get(Z,0)|(1<<cp)
  if Y:bK=ae(Y)if Y!=(1<<aB)-1 else bh;dY=[(am[Z],a9[Z]==64,bT)for Z,bT in bn.items()];c1=[0]*9;by=[0]*9;bW=[0]*9;bY=[0]*9;bD=[0]*9
  aP=W([a[4]for a in r],32);c4=[ae(a)for a in aP[:11]];u=[ae(a)for a in aP[11:14]];bb=[a.to_bytes(a1,'little')for a in aP[20:32]];del aP;bm=[a.to_bytes(a1,'little')for a in W([a[3]>>20 for a in r],12)];bF=[ae(a)for a in W([((5-(a[3]>>11))>>1)&3 for a in r],2)];al=[ae(a)for a in W([a[5]&0x7fffffff for a in r],31)];aA,dC=a7(cj,c4);del c4;cJ,cR,cW,bA,br,aj,aC,n,a6,ah,av=aA;cz=n.to_bytes(t,'little')
  for bS in range(18):
   eB,et=a7(al[:7],bj[4*bS][:7]);o,ex=a7(aA[:7],eB);H,aa,a3,a5=bA^n^o[0],br^a6^o[1],aj^ah^o[2],av^aC^o[3];eo,eu=H^a5^br,cJ^a5;bo,bN,c2=o[4],o[5],o[6];ey,eA,e2,el,dd,dT,ez=[a.to_bytes(t,'little')for a in(n^bo,a6^bN,ah^c2,H,aa,a3,a5)]
   for cn in(0,1):
    ed,e9=a7(al[7:10],bj[4*bS+cn][7:10],et);bJ,d5=a7(aA[7:10],ed,ex);e4,dU,en=bJ[0],bJ[1],bJ[2];d7,dK=n^bo^aj^dU,a6^bN^aC^en
    for dk in(0,2):
     ar=4*bS+cn+dk;d2=bj[ar];G,eH=a7(al[10:21],d2[10:21],e9);cd=G[0];cx=av^cd;dg=cx^d5;cK=(av&cd)|(cx&d5);d0=ah^c2^n^dg;dG=d0.to_bytes(t,'little');v,h,x,ds,df=G[1:4],G[4:8],G[8:11],G[4],G[8];cv,_=a7(al[21:],d2[21:],eH);cs=[];b5=q
     for C in cv:cs.append(C^b5);b5=(C^q)&b5
     for cc in(0,1):
      p=q if cc else 0;aH=av^e4^p;d3=eo^aH^df;c=(x[0]&H)|((x[0]^H)&d3);b=x[1]^aa;bR=b^c;c=(x[1]&aa)|(b&c);b=x[2]^a3;bk=b^c;cb=(x[2]&a3)|(b&c);ab,a8=d7^bR,dK^bk;d8,dX,dc=br^ab,aj^a8,bA^p;e8,ev,dV,eh,dD=[a.to_bytes(t,'little')for a in(ab,a8,aH,aj^bR,aC^bk)]
      for aU,bp in((0,cv),(1,cs)):
       cr=bp[0]^a5;bH=cr^cb;eb=(bp[0]&a5)|(cr&cb);b4=d0^bH;c5=eu^b4^ds^p;c=(h[0]&p)|((h[0]^p)&c5);b=h[1]^ab;dB=b^c;c=(h[1]&ab)|(b&c);b=h[2]^a8;eq=b^c;c=(h[2]&a8)|(b&c);b=h[3]^b4;dr=b^c;bq=(h[3]&b4)|(b&c);g=((bq^d3)^q)&bh
       if not g:continue
       aE,aD,aI=cR^H^dB,cW^aa^eq,bA^a3^dr;ao,R,aT=aE^n^bo,aD^a6^bN,aI^ah^c2;b=v[0]^ao;ea=b^cK;c=(v[0]&ao)|(b&cK);b=v[1]^R;dS=b^c;c=(v[1]&R)|(b&c);b=v[2]^aT;dA=b^c;bq=(v[2]&aT)|(b&c);g&=(bq^c5)^q
       if not g:continue
       aV=((ao^q)&u[0])|(((ao^u[0])^q)&dC);b=R^u[1];dq=b^aV;aV=((R^q)&u[1])|((b^q)&aV);cO=((dq^bF[0])|((aT^u[2]^aV)^bF[1]))^q;aW=g&bK
       if not aW:
        g&=cO
        if not g:continue
       cf,ca,cC,az,aJ,bu=aE^aj^bR,aD^aC^bk,aI^n^bH,H^p^ea,ab^aa^dS,a8^a3^dA;V=eb;bt=0;er=(aE,aD,aI,aH,cf,ca,cC,az,aJ);dF=(az^a6^aH,aJ^ah^cf,bu^av^ca,cJ^ao^cC,cR^R^az,cW^aT^aJ,dc^bu,d8,dX);e=[]
       for k in range(9):
        bM,aZ,bl=er[k],dF[k],bp[1+k];aX=bM^bl^V;cl=aX^aZ^bt
        if k<8:V=bM&bl|(bM^bl)&V;bt=(aX^q)&aZ if not k else((aX^q)&aZ|(aX^aZ^q)&bt)
        if aW:e.append(cl^q)
        elif k!=0 and k!=2:
         g&=cl^q
         if not g:break
       if aW:
        cT=aW&e[8];cD=cT&e[3];cQ=cD&e[4];c3=cQ&e[5];eG=c3&e[6]
        for c7,bv in((c1,cT),(by,cD),(bW,cQ),(bY,c3),(bD,eG)):
         ba=0
         while bv:cB=c7[ba];c7[ba]=cB^bv;bv&=cB;ba+=1
        g&=e[8]&e[3]&e[4]&e[5]&e[6]&e[7]&e[1]&cO
       if g:
        bX=g.to_bytes(t,'little');m=[bf.start()for bf in bL.finditer(bX)];F=len(m);ak=len(s);bP.extend((b'\xff' if cc else b'\0')*F)
        cX=(ey,eA,e2,cz,dG,el,dd,dT,ez,e8,ev,dV,eh,dD,aE.to_bytes(t,'little'),aD.to_bytes(t,'little'),aI.to_bytes(t,'little'),az.to_bytes(t,'little'),aJ.to_bytes(t,'little'),bu.to_bytes(t,'little'),bH.to_bytes(t,'little'))
        if F==1:
         a2=m[0];s.append(bX[a2])
         for ag in range(21):aO[ag].append(cX[ag][a2])
        else:
         cq=_ig(*m);s.extend(cq(bX))
         for ag in range(21):dO[ag](cq(cX[ag]))
        b0.append((ak,F,ar,aU,m))
  del al,aA,u,bF,bh,cz
  if Y:
   del bK;bd=(c1,by,bW,bY,bD);bE,z,bU,A,bg=[dR+sum(eg.bit_count()<<ai for ai,eg in enumerate(be))for dR,be in zip((bE,z,bU,A,bg),bd)];cu=[ch(be)for be in bd]
   for ef,e3,do in dY:
    for c6 in(1,2,3,4,5)if e3 else(1,3):cI=cu[c6-1];ef[c6]+=sum((cI[i]&do).bit_count()<<i for i in range(15)if cI[i])
   del c1,by,bW,bY,bD,bd,cu
  aw=len(s)
  if aw:
   d=(1<<(aw<<3))-1;dL,dI,ei,dt,eC,dJ,ek,e0,du,dh,dH,dl,dm,e1,bG,c0,b8,dw,da,e5,cN=[U(ai,'little')for ai in aO];del aO;eF=U(bP,'little');del bP;cG=[c&(a1-1)for _,_,_,_,dZ in b0 for c in dZ]
   if aw==1:a2=cG[0];bs=[b6[a2]for b6 in bb];b7=[C[a2]for C in bm]
   else:cM=_ig(*cG);bs=[U(bytes(cM(b6)),'little')for b6 in bb];b7=[U(bytes(cM(C)),'little')for C in bm]
   del bb,bm;bI=(bG^dL,c0^dI,b8^ei,eF,dh,dH,eC^cN,dJ,ek,e0,du,bG,c0,b8,dl,bG^dm,c0^e1,b8^dt^cN,dw,da,e5);ci=bI[9:21]
   def cZ(bC,d9,an):
    w=[]
    for af,ap in zip(bC,d9):b=af^ap;w.append(b^an);an=((af^d)&ap)|((b^d)&an)
    return w
   def dN(bC,dW,J):
    w=[]
    for f in range(12):
     ax=bC[f]
     if(dW>>f)&1:w.append((ax^d)^J);J=ax|J
     else:w.append(ax^J);J=ax&J
    return w
   di=cZ(ci,bs,0);ec=cZ(ci,bs,d);cE=(B>>20)&4095;d4=(I>>20)&4095;c9=0;M=[d]
   for cL in b7[6:11]:M=[a&(cL^d)for a in M]+[a&cL for a in M]
   d6=[sum(M[i]for i in range(32)if(bT>>i)&1)for bT in aM];c8=[]
   for cw in(di,ec):
    aG=[d]
    for cy in cw[6:9]:aG=[a&(cy^d)for a in aG]+[a&cy for a in aG]
    b1=sum(de&au for de,au in zip(aG,d6))
    if b1:c8.append((cw,b1))
   del M,d6
   for cF,ee,dp in aQ:
    em,dj=cE&cF,cE^cF
    for ct,b1 in c8:
     dy=[(d if(em>>f)&1 else 0)^(ct[f]if(dj>>f)&1 else 0)for f in range(12)]
     for eD in(0,d):
      b9=dN(ct,ee,eD);dE=[0 if(d4>>f)&1 else b9[f]for f in range(12)]
      for ce in dp:
       cP=(b9[11]if(ce>>11)&1 else(b9[11]^d))&b1
       if not cP:continue
       dP=d4&ce;ep=[(d if(dP>>f)&1 else 0)^dE[f]for f in range(12)]
       for b2 in(0,d):
        bO=cP
        for af,ap,au in zip(dy,ep,b7):
         b=af^ap;bO&=(b^b2^au)^d
         if not bO:break
         b2=((af^d)&ap)|((b^d)&b2)
        c9|=bO
   cV=(U(s,'little')&c9).to_bytes(aw,'little');del s;bi=[bf.start()for bf in bL.finditer(cV)];db=[bQ.to_bytes(aw,'little')for bQ in bI]if bi else();del bI
   if bi:
    cm=0;ak,F,ar,aU,m=b0[0]
    for aY in bi:
     while aY>=ak+F:cm+=1;ak,F,ar,aU,m=b0[cm]
     e7,_=bx[ar];e6,dM=divmod(m[aY-ak],a1);aK=cV[aY];cg,_,a4=bV[e6];ej=dM<<3;dQ=(cg&2097151)if aU else(cg&4194303)
     while aK:
      cY=aK&-aK;ck=cY.bit_length()-1;aK^=cY;cH,eE,cU,bw,cS,ew=r[ej|ck];l=((a4+cS)&2047)|sum((bQ[aY]>>ck&1)<<i for i,bQ in enumerate(db,11));L=(l-cS)&j
      if not((aM[(L>>26)&7]>>((bw>>26)&31))&1):continue
      bZ=(ew+e7-((((l>>7)|(l<<25))^((l>>18)|(l<<14))^(l>>3))-l))&j
      if(bZ&4194303)!=dQ:continue
      dx=(((L>>11)&31)<<3)|((bw>>12)&7)
      for aL in(bZ,(bZ-2097152)&j):
       cA=dn((aL<<8)|dx)
       if cA:
        for O,es,y,bc in cA:
         aN=(L+es)&j
         if(N(B,O,L)-K(I,y,aN))&j==bw and(aN^y)>>31==0:
          if not bz((aR-aq-aN-T(ad)-K(ad,I,y)-S[10])&j):continue
          dv=(eE+B-Q(O)-N(O,L,cU))&j;dz=(cU+ay-Q(B)-N(B,O,L))&j
          if not bz((I-B-dv-T(y)-K(y,aN,dz)-S[8])&j):continue
          ac[cH]+=1;aF[cH]+=bc
 return ac,aF,(d1,bE,z,bU,A,bg),am
def an(k,a):
 if k<=0:return D(0)
 e=D("0.05")
 if k>=a:return(e.ln()/D(a)).exp()
 g=D(1)-e;af,f=D(0),D(k)/D(a)
 for _ in range(130):
  b=(af+f)/D(2);d=D(1)-b;h=b/d;c=(D(a)*d.ln()).exp();Z=c
  for m in range(1,k):c=c*D(a-m+1)/D(m)*h;Z+=c
  if Z>g:af=b
  else:f=b
 return af
cK=hl.sha256(F[1240:1272]+b"panel").digest()
def cQ():
 c=lambda l:hl.sha256(l).digest();d=F[1304:1432];assert c(b"abc")==d[:32]and c(bT)==d[32:64]and c(bk)==d[64:96];aM=st.unpack_from("<8I",F,1432);t=st.unpack_from("<24I",F,1464);a=json.loads(F[1560:]);y,o,w,G,(ba,j,r,C,p,z,E,v)=a["o"],a["c"],a["s"],a["f"],a["p"];b={};i=h=0
 for g,m,B,n in w:
  i+=g*m;h+=g*B
  for q,s,e in n:k=f"{q}:{y[s]}";b[k]=b.get(k,0)+g*e
 assert c(json.dumps(b,sort_keys=True,separators=(",",":")).encode())==d[96:];bg=sum(o[k.split(":")[0]][k.split(":")[1]]*e for k,e in b.items())+5*i+3*h+sum(M*(3*(a8-1)*u+(a8-1)*A+3*a8)for a8,u,A,M in G)+64*67133+j;av=D(2).ln();b2=(-D(C)*av).exp();f=(-D(r)*av).exp();aJ=D(p)*(f*f+D(2)**(-32)*f)+D(4831789056)*D(2)**(-256);assert aJ<D(2)**(-70);return bg,b2,aJ,av,ba,aM,t,z.split(),E,[x.encode()for x in v.split()]
bg,b2,aJ,av,ba,aM,c8,cI,aA,(cf,cv,cn,cp)=cQ();ah=lambda x,n=4:x.to_bytes(n,"little");a3=lambda x:hl.sha256(x).digest();cg=json.loads(sys.stdin.read());bd=cg["trials"];ak=len(bd);assert ak>=1;aD=ak*ai;ar=[[]for _ in range(8)];b1=[];bF=[];bD=[];a9=[];ab=[[]for _ in range(16)];bl=[]
for A,az in enumerate(bd):
 aj=int(az["trial"]);E=bytes.fromhex(az["seed"]);ax=ah(aj);aa=st.unpack_from("<I",a3(cf+E+ax),0)[0]&2047;M=64 if aj<1 else 2;bF.append(aa);bD.append(16+aD+len(ab[0]));a9.append(M);at=a3(cK+aa.to_bytes(8,"big"));bm=st.unpack("<16I",a3(at+b"\0")+a3(at+b"\x01"))
 for cO in range(M):
  for o in range(15):ab[o].append(bm[o])
  ab[15].append((bm[15]+cO)&j);bl.append(A)
 for m in range(ai):
  aH=ah(m);aE=st.unpack("<8I",a3(cv+E+ax+aH))
  for k in range(8):ar[k].append(aE[k])
  a6=0;b9=-1
  while b9<0:
   bp=U(a3(cn+E+ax+aH+ah(a6,2)),"little")
   for _ in range(15):
    Z=bp&131071
    if Z<98304:b9=Z;break
    bp>>=17
   a6+=1
  b1.append(b9)
bB=st.unpack(">8I",F[1272:1304]);del F;bn=bP([[bB[m]]*8 for m in range(8)],8);aY=[bM(bn[o],8)[0]for o in range(16)];bq=[[aY[o]]*16 for o in range(15)]+[[(aY[15]+i)&j for i in b"\0ILUiqu\x83\x84\x87\x92\xa2\xad\xae\xd8\xf7"]];a8=b6([W(gx)for gx in bq],16)
ap=len(ab[0]);bS=(-ap)&7;P=16+aD;X=P+ap;aP=bP(ar,aD);aP[15]=C(aP[15],W(b1,32));aw=b6(aP,aD);r=[x[:ap]for x in b6([W(gx+[0]*bS)for gx in ab],ap+bS)];bC=[a8[k]+aw[k]+r[k]for k in range(8)];del ar,b1,ab,bB,bn,aY,bq,a8,aP,aw,r;_gc.collect();aK=aT(bC,X,P);del bC,aG;_gc.collect();aS=[-1]*P+bl
ac,aF,c0,am=co(aK,X,P,aS,a9);assert tuple(ac[:16])==(0,4,0,0,4,1,1,1,4,2,5,3,2,2,3,1);aU=9830400*bX;cR=(1<<32)-((1<<32)%aU);bb=[];be=0;aB=0
if ak==256:assert all(c0[u]<aA[u]*ap/98304.0 for u in range(6))
for A,az in enumerate(bd):
 aj=int(az["trial"]);E=bytes.fromhex(az["seed"]);ax=ah(aj);aO=0;aC=0
 for m in range(ai):
  aC+=1;bI=min(aU,aF[16+A*ai+m])
  if bI>0:
   aH=ah(m);a6=0
   while True:
    bs=st.unpack_from("<I",a3(cp+E+ax+aH+ah(a6,2)),0)[0]
    if bs<cR:ce=bs%aU;break
    a6+=1
   if ce<bI:aO+=1
 aa=bF[A];br=bD[A];bH=ac[br]+ac[br+1];bO=int(bH==((bT[aa>>1]>>((aa&1)*4))&15));V=am[A];M=a9[A]
 if M==64:Y=[V[u]/(aA[u]*64/98304.0)for u in range(6)];bi=sum(V[u]>=aA[u]for u in range(6))+(Y[1]>=1.0)+(Y[3]>=1.0)
 else:Y=[V[1]/(aA[1]*M/98304.0),V[3]/(aA[3]*M/98304.0)];bi=sum(x>=1.0 for x in Y)
 aW=round(max(Y),6);assert aC==ai and 0<=aO<=ai and bO==1 and bi==0;be+=aO;aB+=aC;bb.append({"trial":aj,"message_a_hex":None,"message_b_hex":None,"observations":dict(zip(cI,(aj,aC,aO,aa,2,bH,bO,1,M,bi,aW)))})
assert len(bb)==ak
if ak==256:cJ=an(be,aB);cD=D(98304)*D(bX)*cJ*b2;bh=int(((-D("0.61").ln())/((cD-aJ)*(D(1)-D(3)/D(2048)))).to_integral_value(rounding=RC));ao=((D(bh*bg+4546+ba)/59073).ln()/av).quantize(D("1e-12"),rounding=RC);assert aB==4096 and bh==ca and str(ao)==c9,(aB,be,bh,ao)
sys.stdout.write(json.dumps({"schema_version":1,"trials":bb},separators=(",",":"),sort_keys=True))
