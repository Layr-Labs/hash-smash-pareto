_LE='little'
from operator import itemgetter as _ig;import gc as _gc,re as _re;bJ=_re.compile(b'[^\0]');U=int.from_bytes;from array import array;from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc;import hashlib as hl,json,lzma,struct as st,sys;gc().prec=120;cl="78.201350283051";cR=0x52929683a58f88
def cr(e,c):
 b=0
 for d in e:a=ord(d);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(c,"big")
z=lzma.decompress(cr("r;5&l,/-9'nqfPd!b`y<pb1dn#13{T&V%4h0VIW(l8>FN9<Ceo~KZjTmgH_V3D:s]{B?(+5)+MM2Msh#?b7RDzIwyVUlwMHT!F$CqMNkwkC0Dft6bh*b98|NlU,N3+[<+ZU;9A]'/v1AwY*2Dl'f,dkTI.:wST|.jCQwKkGkvOBF/v)<V>9t$l[r<Hn|2E36Vdu;Dm'j2#;u_Y.+|a&CsSp')vXFM</K5GDM0X>x6J2RCx3]yj:!a0a5n]i65>|#o/em/Meix3NW/b}zI|m,YwprJC32s#E^yCVZoBjD1/wRI-oZtr#~2TO+(`(*./_6zpjN~yUUy(siCR$tJE'sc#jczV3/>.1Y;+g&~(V5<Q_'^%-!&LA]+3&`^J.^U.PY~?_{/wG;fbP<iOY2XFA1?/KCO?qg8B7o?we?{+sneRwdw_:ki'E-YwILwXF1YWt`V>vA!p`9%Ms[/a8}WYpsl#/rU25:+]7q*IA*U}uztF^[Z{W'YSGed5$6[tLBC[GCkVnwe2{!p>U17skZP[S,_c0qFJ]9-,)ti'`sX`27/:|XSHozG)R';|'NBFFT!kj2_hBMw#cpMHZ97PS6c?h+l<O@le%R$eE@-Pzj;Fb[$s~+9$`Ii}h|M0)~ip6J?Ka-ry/5RBI?xKh~u'@9t7Sm|yc`q9Rv~-%j`GfQ^:U6w|--jq.fv}rs8nN8LN@iT+A/XR][K/rTz[`-+!&WG~<9&LM+?KS`#Ob]?QPS3x1]SoDGbp!:8-{)tk4*;)>ELB-k&15e5~?-hq/cwX8N0]9$&W2T%gZhb`?_q3BtZLrWu^>bg^^0>Vu%r%g3L'*tEx1Qbp}au$j][[*>O3?d|EE.0hM*p.!PJiT`LX,-j~Q3]7PM%xx:U>4Lnd:>XbOac`|PAoZN:-6]nS^P&GR0mP))?I5($a@3D~uy?W|<TXv.OG<@/#y*SKAWd'd6QYXu9&Gnxb'zZor`.iYIMtj@Lth&2rInq&!)p.;:C#]hpL9m+_fruj/m%-CWl);&!U^MgS?N/U0-Q1re4{Uaiv*hZVSiNu)Ey.17xXgl-}z>UH?9-&/AhJ6nyz|h9uN'pJ:ZFQ`>'uTz5}P{x&YHk-/g:;$'U1q(2#e!S2u%Wn9IrBsa<lA9u^mj{W~U%-W8VYWvY#r<5~fC]<9HY1%Mok{>rO}Pj:@0)O/MO5*B0b_hmIZNmBbxWJU@dVCe,Z7rZz|(3?^5U8#9VbVAUWCH4L?q9_E$%]EKm#sbgh[K)Z>YCyK,WS]hH?9wj;dpF'm/`82YXUiDR`pXpkR5>LuF+qUf}!88'n|MiE:LzGd<Assl-AuIpXYywfN;TaL0D0I/fo:k.(8)z/7kJ&F.&A-UV@x9b+2ZZ+?o^55)]j+b.S*zsTA`SYc--3B![@Wb:V?L7j'V#<eMf4~pjVF}>`sq(6DRNxJkeo9u~8pL9vTf05?1wnC,qBx0i#v3opkT3A{-o3/i9upl6z1M$|jP2~<!&6WQrnn&c*HhslJ/I<*A1(4J8]~eishO'QlSPSS$oO!W{J.FO5_eatRy*cWX}8_O5{am2EvQJMn'W>9qWEzoTtm(aYO;e,v[QceOOnDifcXziSDFY/9+Krs-V%B;_<MsCi.7q8k,sJ@e0)SVrE,!_NVo:O/sqBOY^7^,MB+iF!Q/Xe2Va1@#Cu8w#tv(A}4+f3LwAoa8w+J3cJ-_DltqH!#;&(2l3$UFY^GRL$meN^J'-NeDUq,$r]UI(5Rud@KRuPbDP~a.-#~bAXmU-IqF4D<w|0EuSBw6rqy3%UG9XI4_ueAhN$V95V~W_rXb4]y+T,O_;Nd<IkUNU]sld4HwRCBWHj^Q0)?j6_($kVJ_k%?n[4GD0f{-J$tL5!Hv9/S814Op%BUw29l#J1yP$'Dl,4eq(|QkJ9D~a6i{d4<KKYynSv]Qy*^+yxJzc)/1R{L,><e0fbsTy!#{[VwtGC;0;K@K,Z]N~l_LM2t)&B34Q&lH$5$pkaIJ^LojC/jP541K.(pCeeY`]mr!a&Xx81L<x<puLQDW}d@('wbTI~${gq/lq#RzrqHK06_&&Npsa8Q@OX0(-Mdix}c3,<Wz6.y2Is+V_`g)a*g>0Xe%4wKqqNb;I}SDF%hS16+dulP'3O*aFO70k2Hn#O'pr*|}'XfO4tx9-5-0<nw9EqE]twSr%M#^UN2&K;]ujFT,oVVBHw?]`TNo$~T.P:bOCW5pu>YML#x4YgqxcZC|,IQ}C@d4QVu!%%cnA{;L-[#l6)E;;J[nbSz[{N?**~At:?j6t_z%{(;NN3-y^Qe@$$:}U:VNp/7:|q]H@,QHA@(tg>QV`JE!y>1C|8.,2/i,M'/HprHb3dOw@iu|G*~&74H!w%G955';ISc247E1O5W.Oa#UinXR]:Y(#_pOn|:#zM^D*[~zpt*LDh{Qa%2dDEB<}87rFps)nd/T<%KN0$|lhV4[y_N&$v9d208-EI)hCbl2/RieOfh|mSxj^F8u!aR>D<4?R88bLj?w7BBK~]FUde5Ex%grVa98sJ66Sy$J`NtfvYsPpM;.0NHbE~J2|%nSCa2U*x%JT53`Nq+#_@!Q3jgY/_c~]cuE]`Zsj3H>~{`Mj>{G:NSH[Q8jV2Dee,X]8&SOr[,b&w._^5!b_D3g<E_Y?GjlrAxfKkV#Lz6e0G#6)?dNd<^ERWIvKsV-o;_f4~e-?k}.fkfa*N3~w4y6keK|pfH*$lGslV1d6[]!add;dS,3;Lroegh,WE`pPki+67$iBnIqMut>/0z#<dh8#+a>#|MWvMSh2..#I/I2BSt8?w*PDu6*z{ws~G(gi'jl;(QAl6>paB*G9k}UF-3&@[v-ZS[d@;(8/'[y7I%EO:^?,/50kVdyMm;A_K,9*alg$p<MpQU#,s87*6+6ynM0jQq?aR]U?nrg'Hwl5e<u}>2d7}vJBf(qY{$-[GMagU[}#N[JF+we:E*qNYz+7lHuf86C'l",2403),3,None,[{"id":33,"lc":0,"dict_size":16384}])[:7478];by=z[:72];bx=z[72:1096];ac,bt,j=16,4,0xffffffff;bq,d0,ce=0x80000000,0xeeffe000,0xebfbc9a8;bW=[n for n in range(2,312)if all(n%d for d in range(2,n))];c5=tuple(int((p**.5%1)*(1<<32))for p in bW[:8]);bC=tuple(int((p**(1/3)%1)*(1<<32))for p in bW);W=bC[:39];F,aI,ax,bK,M,ak,aJ,cd,cZ,cW,cn,cw=st.unpack_from("<12I",z,1096);c7={d^s:c<<14 for i in range(16)for d,c in(st.unpack_from("<IH",z,1144+6*i),)for s in(0,bq)};cD=st.unpack("<18I",by);cH=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&j for b in cD for k in range(4));bY=tuple((a,(a-2097152)&j)for a in cH);bH=(0,0x80000000,0x40000000,0xc0000000);bP=tuple((2097152*p|k,l,367263744-2097152*p)for k,l in((10895,16784),(10127,16528),(10863,16768),(10095,16512))for p in(1,0));bw={k:tuple((h<<8)|b for h in(range(8)if k<999 else(1,5))for b in((73,89,105,121)if k&128 else(41,105)))for k in(655,1935,623,1903)};H=lambda x,n:((x>>n)|(x<<(32-n)))&j;a0=lambda x:H(x,2)^H(x,13)^H(x,22);S=lambda x:H(x,6)^H(x,11)^H(x,25);P=lambda x:H(x,7)^H(x,18)^(x>>3);aV=lambda x:H(x,17)^H(x,19)^(x>>10);J=lambda e,f,g:((e&f)^((~e)&g))&j;N=lambda a,b,c:(a&b)^(a&c)^(b&c);bV=lambda w:((P((w+bq)&j)-P(w))&j)==285220864;cQ=lambda w:((P((w+d0)&j)-P(w))&j)==100794368;cu=tuple(sum(((v>>i)&1)<<(32*i)for i in range(8)).to_bytes(32,"little")for v in range(256))
def Y(b0,d=32):
 b=len(b0);o=st.pack(f"<{b}I",*b0);e,g,ao,f=(int.from_bytes(a*(b//len(a)),"little")for a in(b"\x01",b"\x03\x00",b"\x0f\0\0\0",b"\xff"+b"\0"*7));c=[]
 for m in range(d):a=(int.from_bytes(o[m>>3::4],"little")>>(m&7))&e;a=(a|a>>7)&g;a=(a|a>>14)&ao;a=(a|a>>28)&f;c.append(int.from_bytes(a.to_bytes(b,"little")[::8],"little"))
 return c
def c4(d,a):return st.unpack(f"<{a}I",sum(int.from_bytes(b"".join(cu[c]for c in d[b].to_bytes(a>>3,"little")),"little")<<b for b in range(32)).to_bytes(4*a,"little"))
def C(h,g):
 d=[0]*32;b=0
 for a in range(32):f,e=h[a],g[a];c=f^e;d[a]=c^b;b=(f&e)|(c&b)
 return d
def aU(g,f,e):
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
aX=lambda x,i,m,k,s=0:[u^v^w for u,v,w in zip(x[i:]+x[:i],x[m:]+x[:m],x[k:]+[0]*k if s else x[k:]+x[:k])];cf=lambda a:aX(a,2,13,22);cp=lambda e:aX(e,6,11,25);cb=lambda w:aX(w,7,18,3,1);cq=lambda w:aX(w,17,19,10,1)
def aq(d,f,b,g):return[a^(e&(c^a))for e,c,a in zip(d,f,b)]
def cU(d,c,e):return[(f&(a|b))|(a&b)for f,a,b in zip(d,c,e)]
def bT(a,m,p,k):
 a=list(a);c,e,f,i,b,g,d,h=[list(l)for l in m]
 for o in range(p):
  if o>=16:a.append(C(C(cq(a[o-2]),a[o-7]),C(cb(a[o-15]),a[o-16])))
  j=C(C(C(h,cp(b)),aq(b,g,d,k)),aU(a[o],bC[o],k));n=C(cf(c),cU(c,e,f));h,d,g,b,i,f,e,c=d,g,b,C(i,j),f,e,c,C(j,n)
 return c,e,f,i,b,g,d,h
def bk(f,b):a=(1<<b)-1;c=[[a if(c5[m]>>d)&1 else 0 for d in range(32)]for m in range(8)];return[c4(aU(e,c5[m],a),b)for m,e in enumerate(bT(f,c,39,a))]
def bA(aD,d):c=(1<<d)-1;a=[0]*32;e=[c if(320>>b)&1 else 0 for b in range(32)];f=[c if b==31 else 0 for b in range(32)];r=[Y(aD[m])for m in range(8)];return[C(r[m],g)for a3 in(0,1)for m,g in enumerate(bT(list(r)+[a,[c if a3 and b==0 else 0 for b in range(32)],f,a,a,a,a,e],r,64,c))]
ct,cJ=aV(cZ),aV(cW);cV,cB,cm,cz,cP=(ak-2*aI+a0(F)-S(M)-W[9])&j,(cd-bK-S(aJ)-J(aJ,ak,M)-W[11])&j,(bK-a0(ax)-N(ax,aI,F))&j,(ax-a0(aI))&j,(aJ-ax-S(ak)-W[10])&j;b2=tuple(0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512));bj={}
for aa,af,aP in bP:
 b9=aa&2047;a4=(0,1024)if(af&256)==0 else(0,)
 for cT in(1,2,5,6):
  for K in a4:
   for ar in range(64):
    bd=((aP+(((ar>>3)&3)<<22))|af|cT|K|((ar&1)<<15)|(((ar>>1)&1)<<16)|(((ar>>2)&1)<<19)|(((ar>>5)&1)<<31))&j;bm=c7[(P((bd+ce)&j)-P(bd))&j];B=(cB-bd)&j;Q=(B-cm)&j;G=(cz-N(aI,F,Q))&j;aM=(cP-G-J(ak,M,B))&j
    if(aM&4194303)==aa:
     bv=G&2047;bl=0
     for a2 in bw[b9]:
      bZ=N(F,Q,a2)&2047;bo=J(M,B,(a2+bv)&2047)&2047
      if((bZ-bo)&2047)==387:bl|=1<<((((a2+bv)>>11)<<1)|(bZ<bo))
     if bl:
      bu,bD,c2,cY=(F>>11)&31,(Q>>11)&31,(M>>11)&31,(G>>11)&31;cc,ck,a7,c8=bu&bD,bu^bD,c2&((B>>11)&31),~c2&31;cN=(Q,G,B,bm)
      for b6 in range(32):
       bN=0
       for ba in range(4):
        if(bl>>ba)&1:
         bi=((cc^(ck&b6))-(a7^(c8&((b6+cY+(ba>>1))&31)))-(ba&1))&31
         if(bi&17)==17 and((bi>>1)&7)<3:bN|=1<<((bi>>1)&7)
       for bp in(0,1,2):
        if(bN>>bp)&1:bj.setdefault((aM<<8)|(b6<<3)|bp,[]).append(cN)
d2=tuple((943718400|aa,aa&2047,bw[aa&2047])for aa,_,_ in bP if aa&2097152);c0=tuple((ag,b9,a2)for ag,b9,fn in d2 for a2 in fn);T=[sum(1<<m for m in range(32)if P(1<<m)>>b&1)for b in range(32)]
def c3(q):
 a=[(T[d]^1<<d,0)for d in range(6)]+[(T[d],0)for d in(10,13,24,28)]+[(T[0]^T[11],0),(T[3]^T[20],1),(T[2]^T[30],q)];e=[];o=0
 for c in range(32):
  i=next((b for b in range(o,len(a))if a[b][0]>>c&1),None)
  if i is None:continue
  a[o],a[i]=a[i],a[o];v,n=a[o]
  for b in range(len(a)):
   if b!=o and a[b][0]>>c&1:a[b]=(a[b][0]^v,a[b][1]^n)
  e.append(c);o+=1
 k=sum(1<<c for(_,t),c in zip(a,e)if t);l=[1<<K|sum(1<<c for(p,_),c in zip(a,e)if p>>K&1)for K in range(32)if K not in e]
 def r(s,w,m):
  g,f=[w],[m]
  for j in s:g+=[h^j for h in g];u=P(j);f+=[h^u for h in f]
  return g,f
 return r(l[:15],0,0)+r(l[15:],k,P(k))
aK=(c3(0),c3(1));I=(1<<512)-1;cK=tuple(sum(1<<i for i,w in enumerate(b2)if(-w&j)>>b&1)for b in range(32))
def a5(f,g,a=0):
 c=[]
 for b,d in zip(f,g):
  if not d:c.append(b^a);a&=b
  elif d is q:c.append((b^q)^a);a|=b
  else:e=b^d;c.append(e^a);a=(b&d)|(e&a)
 return c,a
ab=2048;a1=256;V=15360;ca=(1<<ab)-1;q=(1<<(60*ab))-1;ai=lambda x:U(x.to_bytes(a1,_LE)*60,_LE);bL={0:0,(1<<60)-1:q};bE=lambda f:(m_:=sum((1<<i)for i,x in enumerate(c0)if f(x)))and(bL.get(m_)or bL.setdefault(m_,sum(ca<<i*ab for i in range(60)if m_>>i&1)));cA=[bE(lambda x:(x[2]>>b)&1)for b in range(11)];bg=tuple(tuple(bE(lambda x:(((dA-x[0])&0x7fffffff)>>b)&1)for b in range(31))for dA,_ in bY);aZ={}
for cC in bj.values():
 for cG,cO,cs,_ in cC:aZ.setdefault(((cG>>20)&4095,(cO>>20)&4095),set()).add((cs>>20)&4095)
aZ=tuple((k_[0],k_[1],tuple(v_))for k_,v_ in aZ.items())
def cF(h):
 K=[0]*15
 for g,e in enumerate(h):
  if e:
   f=e.to_bytes(V,_LE)
   for c in range(0,V,a1):
    a=U(f[c:c+a1],_LE);b=g
    while a:d=K[b];K[b]=d^a;a&=d;b+=1
 return K
def aV(aE,R,L):
 a8=[];X=[];Q,a3,Y,ay,a7,a4,Z,a2=aE;del aE
 for e in range(R):
  f,o,v,aA,h,d,G,b0=Q[e],a3[e],Y[e],ay[e],a7[e],a4[e],Z[e],a2[e];n=(aA-a0(f)-N(f,o,v))&j;aX=(n-aA-b0-S(h)-J(h,d,G)-W[0])&j;t=(-G-W[1])&j;i=(cn-ct-aX)&j;p=(i-cV-t)&j;P,M,ao=f^o,f&o,h^d;a8.append((f,o,v,h,d,n,t,i,p));l=aU(cK,i,I);w=aU(l,n,I);a6=p-0x76fa8983;g=[-(a6>>a&1)&I for a in range(5)]
  for aB,H in(([(l[a]&(-(P>>a&1)&I))^(-(M>>a&1)&I)for a in range(5)],0),([(w[a]&(-(ao>>a&1)&I))^(-(d>>a&1)&I)for a in range(5)],0),([l[a]^I for a in range(5)],I),([l[a+2]^l[a+13]^l[a+22]for a in range(5)],0),([w[a+6]^w[a+11]^w[a+25]for a in range(5)],0)):
   for a in range(5):A,F=g[a],aB[a];g[a]=A^F^H;H=A&F|(A^F)&H
  x=(g[0]|g[1]|g[2]|g[3]|g[4])^I;az=[]
  while x:
   am=x&-x;m=am.bit_length()-1;x^=am;aF=b2[m];az.append((m,[((p+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+(M|(b&P))+(((c>>6)|(c<<26))^((c>>11)|(c<<21))^((c>>25)|(c<<7)))+(d^(c&ao))-b)&j)for aZ in bH for b in((i-(aF^aZ))&j,)for c in((b+n)&j,)]))
  X.append(az)
 del Q,a3,Y,ay,a7,a4,Z,a2;O=[];ah=[];ar,T=aK[0][0],aK[0][1];aP=tuple((q>>6,r>>6)for q,r in zip(ar,T))
 for aw in(0,1):
  s=bytearray(1<<25);ae=aw*2;aR=array("Q");au=aR.append
  for k in range(R):
   for m,aC in X[k]:
    for ac in(0,1):
     al=aC[ae+ac]
     if(al-0x76fa8983)&63:continue
     aL=((al-0x76fa8983)&j)>>6&33554431;aj=k<<17|m<<8|(ae+ac)<<6
     for a1 in(0,1):
      ag=(aL-(a1<<17))&33554431;aS=(ag>>6)&127
      for B in(0,1,2):
       if aS<B:break
       ax=(ag-(B<<6))&33554431;aJ=(B<<3)|(a1<<1)
       for ap in(0,1)if(ax>>11)&3 else(0,):
        E=(ax-(ap<<11))&33554431;aa=(E-4194304)&33554431;s[E]=1;s[aa]=1;V=aJ|(ap<<2);au((aj|V)<<25|E);au((aj|V|1)<<25|aa)
  _,_,aY,aG=aK[aw];ai={};aN=ai.get
  for ak,K in zip(aY,aG):
   aO,aH=ak>>6,K>>6
   for a9,(aQ,aW)in enumerate(aP):
    if s[aI:=((aW^aH)-(aQ^aO))&33554431]:ai.setdefault(aI,[]).append((ar[a9]^ak,T[a9]^K))
  del s
  for av in aR:
   af=aN(av&33554431)
   if af is not None:
    u=av>>25;aD,aM,m,k=u&63,u>>6&3,u>>8&511,u>>17;f,o,v,h,d,n,t,i,p=a8[k];ab=b2[m]^bH[aM];aT=ah if k>=L else O
    for q,r in af:
     if not cQ((ab-r)&j):continue
     b1=(r-q)&j;b=(i-ab)&j;c=(b+n)&j;C,z,ad,a5=a0(b),N(b,f,o),S(c),J(c,h,d);at=cy[aD];an=(b1-(((p+C+z+ad+a5-b)&j)-at&j))&j
     if an&0x3fffffff:continue
     y=(q-(t-C-z-ad-a5))&j;aq=(v+y-C-z)&j;U=(-a0(y)-N(y,b,f)-d-S(aq)-J(aq,c,h)-W[2])&j;aT.append((k,b,y,(at-an)&j,U,(cw-cJ-q-U)&j))
 return O+ah
def cX(bq,R,L,aT,al):
 a9=[0]*R;aL=[0]*R;c8=bo=G=bk=t=bA=0;an=[[0]*6 for _ in al];df=bj.get
 for a in bq:
  if a[0]>=L:an[aT[a[0]]][0]+=1;c8+=1
 for at in range(0,len(bq),ab):
  K=bytearray();aV=[bytearray()for _ in range(21)];by=bytearray();az=[];e6=[ap.extend for ap in aV]
  E=bq[at:at+ab];b1=len(E);r=E if b1==ab else E+[E[0]]*(ab-b1);bU=ai((1<<b1)-1);bE={};T=b3=0
  for c4,a in enumerate(E):
   if a[0]>=L:aa=aT[a[0]];T|=1<<c4;bE[aa]=bE.get(aa,0)|(1<<c4)
  if T:b3=ai(T)if T!=(1<<b1)-1 else bU;eb=[(an[aa],al[aa]==64,bX)for aa,bX in bE.items()];bC,ba,bB,b6,bW=([0]*9 for _ in range(5))
  aK=Y([a[4]for a in r],32);cY=[ai(a)for a in aK[:11]];v=[ai(a)for a in aK[11:14]];bu=[a.to_bytes(a1,_LE)for a in aK[20:32]];del aK;bi=[a.to_bytes(a1,_LE)for a in Y([a[3]>>20 for a in r],12)];br=[ai(a)for a in Y([((5-(a[3]>>11))>>1)&3 for a in r],2)];ac=[ai(a)for a in Y([a[5]&0x7fffffff for a in r],31)];aG,dr=a5(cA,cY);del cY;cu,cN,d1,bd,bO,Z,aP,o,ar,a6,a3=aG;d5=o.to_bytes(V,_LE)
  for bc in range(18):
   ep,dC=a5(ac[:7],bg[4*bc][:7]);m,dO=a5(aG[:7],ep);u,au,av,a8=bd^o^m[0],bO^ar^m[1],Z^a6^m[2],a3^aP^m[3];ed,dZ=u^a8^bO,cu^a8;bN,b9,bP=m[4],m[5],m[6];eH,e0,dt,e3,ev,dV,dH=[a.to_bytes(V,_LE)for a in(o^bN,ar^b9,a6^bP,u,au,av,a8)]
   for cK in(0,1):
    eu,ek=a5(ac[7:10],bg[4*bc+cK][7:10],dC);bD,cj=a5(aG[7:10],eu,dO);ds,dd,dY=bD[0],bD[1],bD[2];dN,ez=o^bN^Z^dd,ar^b9^aP^dY
    for eq in(0,2):
     ao=4*bc+cK+eq;cB=bg[ao];H,dL=a5(ac[10:21],cB[10:21],ek);cU=H[0];d2=a3^cU;ay=d2^cj;ct=(a3&cU)|(d2&cj);cP=a6^bP^o^ay;dm=cP.to_bytes(V,_LE);I,h,s,em,dK=H[1:4],H[4:8],H[8:11],H[4],H[8];cg,_=a5(ac[21:],cB[21:],dL);cn=[];bv=q
     for w in cg:cn.append(w^bv);bv=(w^q)&bv
     for ci in(0,1):
      A=q if ci else 0;aW=a3^ds^A;cp=ed^aW^dK;c=(s[0]&u)|((s[0]^u)&cp);b=s[1]^au;bI=b^c;c=(s[1]&au)|(b&c);b=s[2]^av;b4=b^c;cS=(s[2]&av)|(b&c);y,ad=dN^bI,ez^b4;ei,dJ,el=bO^y,Z^ad,bd^A;eB,eA,d8,eF,e9=[a.to_bytes(V,_LE)for a in(y,ad,aW,Z^bI,aP^b4)]
      for aE,bK in((0,cg),(1,cn)):
       cV=bK[0]^a8;bp=cV^cS;dD=(bK[0]&a8)|(cV&cS);bl=cP^bp;co=dZ^bl^em^A;c=(h[0]&A)|((h[0]^A)&co);b=h[1]^y;ej=b^c;c=(h[1]&y)|(b&c);b=h[2]^ad;e5=b^c;c=(h[2]&ad)|(b&c);b=h[3]^bl;dA=b^c;bM=(h[3]&bl)|(b&c);g=((bM^cp)^q)&bU
       if not g:continue
       aA,aw,b2=cN^u^ej,d1^au^e5,bd^av^dA;ah,af,aU=aA^o^bN,aw^ar^b9,b2^a6^bP;b=I[0]^ah;ey=b^ct;c=(I[0]&ah)|(b&ct);b=I[1]^af;e8=b^c;c=(I[1]&af)|(b&c);b=I[2]^aU;du=b^c;bM=(I[2]&aU)|(b&c);g&=(bM^co)^q
       if not g:continue
       aD=((ah^q)&v[0])|(((ah^v[0])^q)&dr);b=af^v[1];dB=b^aD;aD=((af^q)&v[1])|((b^q)&aD);c5=((dB^br[0])|((aU^v[2]^aD)^br[1]))^q;aB=g&b3
       if not aB:
        g&=c5
        if not g:continue
       d4,cm,cE,b0,aF,bF=aA^Z^bI,aw^aP^b4,b2^o^bp,u^A^ey,y^au^e8,ad^av^du;X=dD;bn=0;eC=(aA,aw,b2,aW,d4,cm,cE,b0,aF);ea=(b0^ar^aW,aF^a6^d4,bF^a3^cm,cu^ah^cE,cN^af^b0,d1^aU^aF,el^bF,ei,dJ);e=[]
       for k in range(9):
        c2,aH,bG=eC[k],ea[k],bK[1+k];aC=c2^bG^X;cy=aC^aH^bn
        if k<8:X=c2&bG|(c2^bG)&X;bn=(aC^q)&aH if not k else((aC^q)&aH|(aC^aH^q)&bn)
        if aB:e.append(cy^q)
        elif k!=0 and k!=2:
         g&=cy^q
         if not g:break
       if aB:
        cc=aB&e[8];ce=cc&e[3];d3=ce&e[4];c7=d3&e[5];es=c7&e[6]
        for c6,b5 in((bC,cc),(ba,ce),(bB,d3),(b6,c7),(bW,es)):
         bQ=0
         while b5:d0=c6[bQ];c6[bQ]=d0^b5;b5&=d0;bQ+=1
        g&=e[8]&e[3]&e[4]&e[5]&e[6]&e[7]&e[1]&c5
       if g:
        c1=g.to_bytes(V,_LE);n=[bh.start()for bh in bJ.finditer(c1)];x=len(n);P=len(K);by.extend((b'\xff' if ci else b'\0')*x)
        cW=(eH,e0,dt,d5,dm,e3,ev,dV,dH,eB,eA,d8,eF,e9,*(a.to_bytes(V,_LE)for a in(aA,aw,b2,b0,aF,bF,bp)))
        if x==1:
         a7=n[0];K.append(c1[a7])
         for a4 in range(21):aV[a4].append(cW[a4][a7])
        else:
         cZ=_ig(*n);K.extend(cZ(c1))
         for a4 in range(21):e6[a4](cZ(cW[a4]))
        az.append((P,x,ao,aE,n))
  del ac,aG,v,br,bU,d5
  if T:
   del b3;c3=(bC,ba,bB,b6,bW);bo,G,bk,t,bA=[ew+sum(d9.bit_count()<<ap for ap,d9 in enumerate(bH))for ew,bH in zip((bo,G,bk,t,bA),c3)];cD=[cF(bH)for bH in c3]
   for dl,en,et in eb:
    for cQ in(1,2,3,4,5)if en else(1,3):cb=cD[cQ-1];dl[cQ]+=sum((cb[i]&et).bit_count()<<i for i in range(15)if cb[i])
   del bC,ba,bB,b6,bW,c3,cD
  ag=len(K)
  if ag:
   d=(1<<(ag<<3))-1;dy,ef,ex,dj,dp,e1,e7,dk,dw,ee,eE,de,dP,eo,b7,bw,bR,dq,do,dW,cx=[U(ap,_LE)for ap in aV];del aV;dF=U(by,_LE);del by;cI=[c&(a1-1)for _,_,_,_,dc in az for c in dc]
   if ag==1:a7=cI[0];bL=[be[a7]for be in bu];bS=[w[a7]for w in bi]
   else:cw=_ig(*cI);bL=[U(bytes(cw(be)),_LE)for be in bu];bS=[U(bytes(cw(w)),_LE)for w in bi]
   del bu,bi;bT=(b7^dy,bw^ef,bR^ex,dF,ee,eE,dp^cx,e1,e7,dk,dw,b7,bw,bR,de,b7^dP,bw^eo,bR^dj^cx,dq,do,dW);c9=bT[9:21]
   def cG(b8,eG,am):
    C=[]
    for O,aj in zip(b8,eG):b=O^aj;C.append(b^am);am=((O^d)&aj)|((b^d)&am)
    return C
   def dx(b8,dE,p):
    C=[]
    for f in range(12):
     aS=b8[f]
     if(dE>>f)&1:C.append((aS^d)^p);p=aS|p
     else:C.append(aS^p);p=aS&p
    return C
   dv=cG(c9,bL,0);di=cG(c9,bL,d);ch=(F>>20)&4095;cR=(M>>20)&4095;cz=0;ae=[d]
   for cr in bS[6:11]:ae=[a&(cr^d)for a in ae]+[a&cr for a in ae]
   cl=[sum(ae[i]for i in range(32)if(bX>>i)&1)for bX in aN];ck=[]
   for cv in(dv,di):
    aR=[d]
    for cO in cv[6:9]:aR=[a&(cO^d)for a in aR]+[a&cO for a in aR]
    aQ=sum(dn&aq for dn,aq in zip(aR,cl))
    if aQ:ck.append((cv,aQ))
   del ae,cl
   for ca,dh,dM in aZ:
    eh,dQ=ch&ca,ch^ca
    for cd,aQ in ck:
     ec=[(d if(eh>>f)&1 else 0)^(cd[f]if(dQ>>f)&1 else 0)for f in range(12)]
     for dT in(0,d):
      bz=dx(cd,dh,dT);e4=[0 if(cR>>f)&1 else bz[f]for f in range(12)]
      for cH in dM:
       cq=(bz[11]if(cH>>11)&1 else(bz[11]^d))&aQ
       if not cq:continue
       da=cR&cH;dI=[(d if(da>>f)&1 else 0)^e4[f]for f in range(12)]
       for bZ in(0,d):
        bt=cq
        for O,aj,aq in zip(ec,dI,bS):
         b=O^aj;bt&=(b^bZ^aq)^d
         if not bt:break
         bZ=((O^d)&aj)|((b^d)&bZ)
        cz|=bt
   cL=(U(K,_LE)&cz).to_bytes(ag,_LE);del K;bb=[bh.start()for bh in bJ.finditer(cL)];dX=[bx.to_bytes(ag,_LE)for bx in bT]if bb else();del bT
   if bb:
    d6=0;P,x,ao,aE,n=az[0]
    for aX in bb:
     while aX>=P+x:d6+=1;P,x,ao,aE,n=az[d6]
     dU,_=bY[ao];eg,dS=divmod(n[aX-P],a1);aY=cL[aX];cT,_,a2=c0[eg];dg=dS<<3;dG=(cT&2097151)if aE else(cT&4194303)
     while aY:
      cM=aY&-aY;cs=cM.bit_length()-1;aY^=cM;cJ,e2,d7,bf,cf,dz=r[dg|cs];l=((a2+cf)&2047)|sum((bx[aX]>>cs&1)<<i for i,bx in enumerate(dX,11));z=(l-cf)&j
      if not((aN[(z>>26)&7]>>((bf>>26)&31))&1):continue
      bs=(dz+dU-((((l>>7)|(l<<25))^((l>>18)|(l<<14))^(l>>3))-l))&j
      if(bs&4194303)!=dG:continue
      dR=(((z>>11)&31)<<3)|((bf>>12)&7)
      for aM in(bs,(bs-2097152)&j):
       cC=df((aM<<8)|dR)
       if cC:
        for Q,db,B,bm in cC:
         aO=(z+db)&j
         if(N(F,Q,z)-J(M,B,aO))&j==bf and(aO^B)>>31==0:
          if not bV((aJ-ax-aO-S(ak)-J(ak,M,B)-W[10])&j):continue
          er=(e2+F-a0(Q)-N(Q,z,d7))&j;eD=(d7+aI-a0(F)-N(F,Q,z))&j
          if not bV((M-F-er-S(B)-J(B,aO,eD)-W[8])&j):continue
          a9[cJ]+=1;aL[cJ]+=bm
 return a9,aL,(c8,bo,G,bk,t,bA),an
def am(k,a):
 if k<=0:return D(0)
 e=1/D(360)
 if k>=a:return(e.ln()/D(a)).exp()
 g=D(1)-e;af,d=D(0),D(k)/D(a)
 for _ in range(130):
  c=(af+d)/D(2);f=D(1)-c;h=c/f;b=(D(a)*f.ln()).exp();a6=b
  for m in range(1,k):b=b*D(a-m+1)/D(m)*h;a6+=b
  if a6>g:af=c
  else:d=c
 return af
cv=hl.sha256(z[1240:1272]+b"panel").digest()
def ch():
 d=lambda x:hl.sha256(x).digest();c=z[1304:1432];assert d(b"abc")==c[:32]and d(bx)==c[32:64]and d(by)==c[64:96];aN=st.unpack_from("<8I",z,1432);v=st.unpack_from("<24I",z,1464);a=json.loads(z[1560:]);y,w,q,C,(bn,G,o,E,H,j,r,s)=a["o"],a["c"],a["s"],a["f"],a["p"];b={};i=h=0
 for g,l,n,m in q:
  i+=g*l;h+=g*n
  for t,B,e in m:k=f"{t}:{y[B]}";b[k]=b.get(k,0)+g*e
 assert d(json.dumps(b,sort_keys=True,separators=(",",":")).encode())==c[96:];be=sum(w[k.split(":")[0]][k.split(":")[1]]*e for k,e in b.items())+5*i+3*h+sum(A*(3*(ah-1)*p+(ah-1)*u+3*ah)for ah,p,u,A in C)+64*67133+G;av=D(2).ln();bb=(-D(E)*av).exp();f=(-D(o)*av).exp();aG=D(H)*(f*f+D(2)**(-32)*f)+D(4831789056)*D(2)**(-256);assert aG<D(2)**(-70);return be,bb,aG,av,bn,aN,v,j.split(),r,[F.encode()for F in s.split()]
be,bb,aG,av,bn,aN,cy,b8,aw,(c9,cL,cg,d1)=ch();aj=lambda x,n=4:x.to_bytes(n,"little");a8=lambda x:hl.sha256(x).digest();cM=json.loads(sys.stdin.read());b7=cM["trials"];ae=len(b7);assert ae>=1;aQ=ae*ac;aD=[[]for _ in range(8)];b4=[];bR=[];c6=[];al=[];O=[[]for _ in range(16)];bM=[]
for t,aC in enumerate(b7):
 Z=int(aC["trial"]);E=bytes.fromhex(aC["seed"]);aA=aj(Z);ad=st.unpack_from("<I",a8(c9+E+aA),0)[0]&2047;A=64 if Z<1 else 2;bR.append(ad);c6.append(16+aQ+len(O[0]));al.append(A);at=a8(cv+ad.to_bytes(8,"big"));bB=st.unpack("<16I",a8(at+b"\0")+a8(at+b"\x01"))
 for cS in range(A):
  for o in range(15):O[o].append(bB[o])
  O[15].append((bB[15]+cS)&j);bM.append(t)
 for m in range(ac):
  aW=aj(m);b0=st.unpack("<8I",a8(cL+E+aA+aW))
  for k in range(8):aD[k].append(b0[k])
  a3=0;bc=-1
  while bc<0:
   bG=U(a8(cg+E+aA+aW+aj(a3,2)),"little")
   for _ in range(15):
    a6=bG&131071
    if a6<98304:bc=a6;break
    bG>>=17
   a3+=1
  b4.append(bc)
br=st.unpack(">8I",z[1272:1304]);del z;bF=bA([[br[m]]*8 for m in range(8)],8);bh=[c4(bF[o],8)[0]for o in range(16)];bO=[[bh[o]]*16 for o in range(15)]+[[(bh[15]+i)&j for i in b"\0ILUiqu\x83\x84\x87\x92\xa2\xad\xae\xd8\xf7"]];ah=bk([Y(gx)for gx in bO],16)
az=len(O[0]);bU=(-az)&7;L=16+aQ;R=L+az;aY=bA(aD,aQ);aY[15]=C(aY[15],Y(b4,32));aE=bk(aY,aQ);r=[x[:az]for x in bk([Y(gx+[0]*bU)for gx in O],az+bU)];c1=[ah[k]+aE[k]+r[k]for k in range(8)];del aD,b4,O,br,bF,bh,bO,ah,aY,aE,r;_gc.collect();aR=aV(c1,R,L);del c1,aK;_gc.collect();aT=[-1]*L+bM
a9,aL,cx,an=cX(aR,R,L,aT,al);assert tuple(a9[:16])==(0,4,0,0,4,1,1,1,4,2,5,3,2,2,3,1);bf=9830400*bt;cE=(1<<32)-((1<<32)%bf);b1=[];aB=0;aH=0;aP=bS=aS=0;b5=0.0
if ae==256:assert all(cx[u]<aw[u]*az/98304.0 for u in range(6))
for t,aC in enumerate(b7):
 Z=int(aC["trial"]);E=bytes.fromhex(aC["seed"]);aA=aj(Z);aF=0;ap=0
 for m in range(ac):
  ap+=1;bz=min(bf,aL[16+t*ac+m])
  if bz>0:
   aW=aj(m);a3=0
   while True:
    bQ=st.unpack_from("<I",a8(d1+E+aA+aW+aj(a3,2)),0)[0]
    if bQ<cE:cI=bQ%bf;break
    a3+=1
   if cI<bz:aF+=1
 ad=bR[t];aO=c6[t];bI=a9[aO]+a9[aO+1];bX=int(bI==((bx[ad>>1]>>((ad&1)*4))&15));X=an[t];A=al[t]
 if A==64:a4=[X[u]/(aw[u]*64/98304.0)for u in range(6)];au=sum(X[u]>=aw[u]for u in range(6))+(a4[1]>=1.0)+(a4[3]>=1.0)
 else:a4=[X[1]/(aw[1]*A/98304.0),X[3]/(aw[3]*A/98304.0)];au=sum(x>=1.0 for x in a4)
 ao=round(max(a4),6);y=sum(a9[aO:aO+A]);assert Z==t and ap==ac and 0<=aF<=ac and bX==1 and au==0;aB+=aF;aH+=ap;aP+=y>0;bS+=y;aS+=au*(y>0);b5=max(b5,ao*(y>0));b1.append({"trial":Z,"message_a_hex":None,"message_b_hex":None,"observations":dict(zip(b8[:12],(Z,ap,aF,ad,2,bI,bX,1,A,y,au,ao)))})
def O(a,f):
 e=am(a,f);c=D(98304)*D(bt)*e*bb
 if a<=0 or c<=aG:return 0,0.0,""
 d=int(((-D("0.61").ln())/((c-aG)*(D("0.01").ln()/D(444)).exp())).to_integral_value(rounding=RC));b=((D(d*be+4546+bn)/59073).ln()/av).quantize(D("1e-12"),rounding=RC);return d,float(b),str(b)
ci,_,cj=O(77,4096);assert ci==cR and cj==cl and len(b1)==ae and aH==ae*ac
if ae>1:ay,b3,co=O(aB,aH);bs=int(aB>0 and 0<ay<(1<<62)and b3>0 and co!="" and aS==0);assert bs==1,(aH,aB,ay,b3,aS);b1[-1]["observations"]=dict(zip(b8[:3]+b8[8:],(Z,ap,aF,A,y,au,ao,aP,bS,aS,b5,aB,aH,ay,b3,bs)))
sys.stdout.write(json.dumps({"schema_version":1,"trials":b1},separators=(",",":"),sort_keys=True))
