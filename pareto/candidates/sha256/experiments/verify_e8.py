from operator import itemgetter as _ig;import gc as _gc,re as _re;bN=_re.compile(b'[^\0]');X=int.from_bytes;from array import array;from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc;import hashlib as hl,json,lzma,struct as st,sys;gc().prec=120;cT="78.170319053314";ch=0x51d72964c74da7
def cV(c,d):
 b=0
 for e in c:a=ord(e);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(d,"big")
B=lzma.decompress(cV("#x65u1k3q,E*/)L*P1.IT#8NJ&qH0|NhHC:6+VDuKE`Kb?G4@U;Utk~}X4CmnqPFRs~9>6/4;#?.f7wF`i:;n:S4Dy*<7}<~j4`NtZ>:?[#9.kslE}bUlR4RtX>Rd:5@K3bxtI%ts/fr.?Z8rS0:N7]$O+qOrKK%T)P{-Irr7q<%'Fk,c<#VytrabI4EjJWZt[_JUd:Fe;2&3GUI9HqpO/rjd_@Q>C$^(#-l%QOS.nCn(/b|<OX0;B-6*@};RO`>iha2f|:33Atl/~tZk8VGzW`u|7(~XBy1U]z%(W+'lu<`pI$t1%QuyUb_]z[;-c|dpz$()Mg7@mHw2#$N]tf3oG*h*ar-`Y000nPV,w~84?s.,eIN$9)bXOe8oriMGv|VzP?k{Ip+O}(uhFeQme;Qf.NP;E&}Usrz?PpVI>y$~sJmF{Ne'K-'#%.5F.WV+%V}qyp0B.UvxTYv+eA)Jqk?hnb9>rS;TI!/OTZZ9040R:,]cMHfK(OcV5L0ZKjDIOtceZA6M2cZcoTE4ak$?^x]x/Y4*X6)?<p}Mz8}lmjqrn;/+f)}?xKOno4wb|yF/`6!z;)&j{udh21TIKjAb2&XulV#u+0y8wJ$VSA&HzhoWzcbN9eryZD%J.'_#bBP<tXl<^PNnSe'%~?&?)IpPpW-Hq1TGP5cpvu2@/+XY>RT*_[/(JH$`i,DYtm#o&^5Q4v23Zw4_|&WJjDF`LIBg.cP?|WM&Ng_vs!A[a5xb*~*,C~45o'UP}{}soK+6|aI$JneS1B:kz8Fr,-~bhyV%@?QS~2}2J+Okm}?3MNg+/MSqlmqB0[kg]}a-8rBt2Pkg],*-Elr^#[LO7-PhEbrb6H;XkD*Fe3i)f@&PXY16ke;m2i'e8_U/dB5T2AEp^yR5>H<,Y}fK%AzBV)SC:y4VI~,g>Dq13t<56kZibPG^p&ARZE)ErNU'oRY3+*_|<j+_GhudU8~?l$%5BvQjSs>,hroY8(!t-D6}V80b]RCTBR]+wHc9C1#/r/~`ca)~CT.e8~M!NmO(1}S3bv92}LGy5gK#}DE&eWGXkR7>.$+X5Skf-VVI9?*'}/zmVZkjEDhIgJ5-Od*45hC|%)/rAAZPN`cDdE`57]8gOFQ/7(o4n%LzV5TTx]sd4N(#83kC/s4G|:0%+hmWv+W*x$LMn(zo)].H@n>l>4OIUwpT96{cT(q*#AL,,/VS`1gX]_Z>0o[ChaXg82M:LPngrxzRe]Yez|0ziT;HuP1`ol5Z7+$0e_*cmEWOL4oNF@9H7x[~2$Vy^r281obF~0ujg1.#O|RvwHkQCx,etx,fPU|YM#_PDR',7T$6_doTz*Gvje0xAG3)!wOS}.,)]sg[:]z'mG0'E1+)stOW(Nec1&54(%Ts<$lEo&yIEu6K*HF.tiq;L>eT;(]].-,/,~e>modk5e_nsm0VG;Z8-Z+8#{`:*0sn{SsZ|3ddV3*)*}uaddiS7H(|%4%&h(EDH]1Ft]Xg_~KQDJRGBj.e}v+CC*V9?T8aNy&,@*hymm|:6bph_Jrwi!,i_IqW%9oNS[rUog0v8!kL@M^F~&MKNqWi$!ich[{8xXD|G5{ab5@Tv{9k7)C#Bs$FF9]kqlyKmcG6F@C}){pWokGq[*mtT>xe@70|Ef,4U'zw_w|Td5PD10uKlVEIN::85Cg>%,n5>~*6A'JIcJH4lQ)Muo!''zZQQ&t.,,vN9tU6Oz}]Ym_Dt#wk|6AVdtR[vO$g~4geIExO>k(s_I&}wJ%[Ao%Y8Mr.pIiHa1ZvkXVPA/a8'l'RKNwcJIo`ypHKy7X8{n.ZkN8O>([$RRiNNR#Hw0SA.9X{6m_Hq*DozdD%Dj*3L`IJ-Cr`M6a*JKZt?mj&DaJJqRxYh<yB</5]5Y5-M:n@_Z`#2Fxedv^:!U(lUE6p)g_wqj,d%G*ig$NB1bzwPOF#cGC[*4#d!~lfh<Kq[qsnm9*g_>i1R[ObpuS8Y7j.h/10LBom<Ui2KFaT'#ArI3R!Us]&+e41r<YI-,R?7[h6lak4p:m`T)XL2x7T;8dkFsi.>4AA]b^6x6<D{PPz`LyVkxVM@Nw[lqS#SkA_m9v@&Kw.c'%)JwvL1_obbcnqPoZv%P@&ilU5:.b*P1N2YtpnHNB+:wf*EBwbHM[,L#Upc.;tv7a7G)YX`lv?n;!+zF5|x6|TKYghOh)Rl@K*y}u{,1#(~&B|m;3Ui@Z@yoC4v@{EZ7~Fk:j)}q3RRr2[~uGObj+#t5k^&b-5`&`W]ltN/:_VLDJ/nEa]@fQUKcs<,Y5E%lK%t4ca,;H,B62$w~-+#Q0aZcn)Xk,HCpm:Y.^6^0jpE^g3r.NeTD.(5}m+qA_[pt%wup:]1)@Z%8T(N%NTTI2S-<w{1h,z$8uyz>}H'vbH;O.R<?Qf3&dKMH:8C]x^I}G|XBoe*&33{nff73xIBLW|_1&2/T;iQY0^)h&_x^cEQLrT[W#f4K]PcE)ZJ]w}@<ccCNq+9,Y_h<FB<BV&Y0?}FrNtG9{*JJ%'yd!2R1_||B`|Yhl^smj-{s2RP)pvyk&^29*I?X0js<s7Rc+vx)5~+zy/,X4p&$`#^TR{2MW1LG4Y'+USk7>%.ae|<G<|`YTV#tXIu#Di7X~U$~5@&xZ(}#~j5TWIRWJ:MHjzf&|qQ(*q'Ug:''8W3iD0SckO*ZNhZ8eg3+iX57PDQt0LVf'Y$Zs]u|f~^iJhL.4`9vTVFk;.`iccnUH8g/z~~&<f95)69uCyJjZaMBW&f9(j|#Du/@X)pko~tb`Z0eqZ_`^:v+DHN8Ug67[k`t|jGaSi5Lgz`]!9<fh03f}sCju+6z3P5v{`%BE)SW`.62,$/.J})Qn$m3cijR+vtvfp4w5gOIsxs^qE9>:-4fa#!nT/N{qMP",2334),3,None,[{"id":33,"lc":0,"dict_size":16384}])[:7276];bz=B[:72];bp=B[72:1096];a2,bZ,j=16,4,0xffffffff;bJ,cO,c7=0x80000000,0xeeffe000,0xebfbc9a8;bU=[n for n in range(2,312)if all(n%d for d in range(2,n))];bx=tuple(int((p**.5%1)*(1<<32))for p in bU[:8]);bk=tuple(int((p**(1/3)%1)*(1<<32))for p in bU);U=bk[:39];E,al,ao,bO,I,af,aI,cs,cx,cm,c8,ci=st.unpack_from("<12I",B,1096);cH={d^s:c<<14 for i in range(16)for d,c in(st.unpack_from("<IH",B,1144+6*i),)for s in(0,bJ)};cq=st.unpack("<18I",bz);cG=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&j for b in cq for k in range(4));bK=tuple((a,(a-2097152)&j)for a in cG);bA=(0,0x80000000,0x40000000,0xc0000000);bB=tuple((2097152*p|k,l,367263744-2097152*p)for k,l in((10895,16784),(10127,16528),(10863,16768),(10095,16512))for p in(1,0));bT={k:tuple((h<<8)|b for h in(range(8)if k<999 else(1,5))for b in((73,89,105,121)if k&128 else(41,105)))for k in(655,1935,623,1903)};H=lambda x,n:((x>>n)|(x<<(32-n)))&j;S=lambda x:H(x,2)^H(x,13)^H(x,22);V=lambda x:H(x,6)^H(x,11)^H(x,25);L=lambda x:H(x,7)^H(x,18)^(x>>3);aJ=lambda x:H(x,17)^H(x,19)^(x>>10);N=lambda e,f,g:((e&f)^((~e)&g))&j;O=lambda a,b,c:(a&b)^(a&c)^(b&c);bF=lambda w:((L((w+bJ)&j)-L(w))&j)==285220864;c6=lambda w:((L((w+cO)&j)-L(w))&j)==100794368;cr=tuple(sum(((v>>i)&1)<<(32*i)for i in range(8)).to_bytes(32,"little")for v in range(256))
def Y(aO,f=32):
 b=len(aO);o=st.pack(f"<{b}I",*aO);e,d,b1,g=(int.from_bytes(a*(b//len(a)),"little")for a in(b"\x01",b"\x03\x00",b"\x0f\0\0\0",b"\xff"+b"\0"*7));c=[]
 for m in range(f):a=(int.from_bytes(o[m>>3::4],"little")>>(m&7))&e;a=(a|a>>7)&d;a=(a|a>>14)&b1;a=(a|a>>28)&g;c.append(int.from_bytes(a.to_bytes(b,"little")[::8],"little"))
 return c
def bE(d,a):return st.unpack(f"<{a}I",sum(int.from_bytes(b"".join(cr[c]for c in d[b].to_bytes(a>>3,"little")),"little")<<b for b in range(32)).to_bytes(4*a,"little"))
def C(g,h):
 d=[0]*32;b=0
 for a in range(32):e,f=g[a],h[a];c=e^f;d[a]=c^b;b=(e&f)|(c&b)
 return d
def aP(g,f,e):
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
aF=lambda x,i,m,k,s=0:[u^v^w for u,v,w in zip(x[i:]+x[:i],x[m:]+x[:m],x[k:]+[0]*k if s else x[k:]+x[:k])];c5=lambda a:aF(a,2,13,22);cL=lambda e:aF(e,6,11,25);co=lambda w:aF(w,7,18,3,1);c3=lambda w:aF(w,17,19,10,1)
def aB(b,e,f,g):return[a^(c&(d^a))for c,d,a in zip(b,e,f)]
def cp(c,d,f):return[(e&(b|a))|(b&a)for e,b,a in zip(c,d,f)]
def bG(a,m,n,j):
 a=list(a);b,d,f,h,c,e,g,i=[list(l)for l in m]
 for o in range(n):
  if o>=16:a.append(C(C(c3(a[o-2]),a[o-7]),C(co(a[o-15]),a[o-16])))
  k=C(C(C(i,cL(c)),aB(c,e,g,j)),aP(a[o],bk[o],j));p=C(c5(b),cp(b,d,f));i,g,e,c,h,f,d,b=g,e,c,C(h,k),f,d,b,C(k,p)
 return b,d,f,h,c,e,g,i
def be(e,b):a=(1<<b)-1;f=[[a if(bx[m]>>c)&1 else 0 for c in range(32)]for m in range(8)];return[bE(aP(d,bx[m],a),b)for m,d in enumerate(bG(e,f,39,a))]
def br(an,f):c=(1<<f)-1;b=[0]*32;e=[c if(320>>a)&1 else 0 for a in range(32)];g=[c if a==31 else 0 for a in range(32)];r=[Y(an[m])for m in range(8)];return[C(r[m],d)for a9 in(0,1)for m,d in enumerate(bG(list(r)+[b,[c if a9 and a==0 else 0 for a in range(32)],g,b,b,b,b,e],r,64,c))]
cj,cg=aJ(cx),aJ(cm);c9,cR,ck,cB,cQ=(af-2*al+S(E)-V(I)-U[9])&j,(cs-bO-V(aI)-N(aI,af,I)-U[11])&j,(bO-S(ao)-O(ao,al,E))&j,(ao-S(al))&j,(aI-ao-V(af)-U[10])&j;b4=tuple(0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512));aW={}
for a1,ah,cb in bB:
 aY=a1&2047;a7=(0,1024)if(ah&256)==0 else(0,)
 for ct in(1,2,5,6):
  for Q in a7:
   for aw in range(64):
    b3=((cb+(((aw>>3)&3)<<22))|ah|ct|Q|((aw&1)<<15)|(((aw>>1)&1)<<16)|(((aw>>2)&1)<<19)|(((aw>>5)&1)<<31))&j;aX=cH[(L((b3+c7)&j)-L(b3))&j];F=(cR-b3)&j;J=(F-ck)&j;A=(cB-O(al,E,J))&j;aG=(cQ-A-N(af,I,F))&j
    if(aG&4194303)==a1:
     bW=A&2047;b2=0
     for aa in bT[aY]:
      bV=O(E,J,aa)&2047;bl=N(I,F,(aa+bW)&2047)&2047
      if((bV-bl)&2047)==387:b2|=1<<((((aa+bW)>>11)<<1)|(bV<bl))
     if b2:
      bC,c1,bj,cI=(E>>11)&31,(J>>11)&31,(I>>11)&31,(A>>11)&31;cE,cn,a5,c2=bC&c1,bC^c1,bj&((F>>11)&31),~bj&31;cW=(J,A,F,aX)
      for b5 in range(32):
       bQ=0
       for bi in range(4):
        if(b2>>bi)&1:
         b7=((cE^(cn&b5))-(a5^(c2&((b5+cI+(bi>>1))&31)))-(bi&1))&31
         if(b7&17)==17 and((b7>>1)&7)<3:bQ|=1<<((b7>>1)&7)
       for by in(0,1,2):
        if(bQ>>by)&1:aW.setdefault((aG<<8)|(b5<<3)|by,[]).append(cW)
cz=tuple((943718400|a1,a1&2047,bT[a1&2047])for a1,_,_ in bB if a1&2097152);bI=tuple((ag,aY,aa)for ag,aY,fn in cz for aa in fn);R=[sum(1<<m for m in range(32)if L(1<<m)>>b&1)for b in range(32)]
def bD(q):
 a=[(R[d]^1<<d,0)for d in range(6)]+[(R[d],0)for d in(10,13,24,28)]+[(R[0]^R[11],0),(R[3]^R[20],1),(R[2]^R[30],q)];e=[];o=0
 for c in range(32):
  f=next((b for b in range(o,len(a))if a[b][0]>>c&1),None)
  if f is None:continue
  a[o],a[f]=a[f],a[o];m,n=a[o]
  for b in range(len(a)):
   if b!=o and a[b][0]>>c&1:a[b]=(a[b][0]^m,a[b][1]^n)
  e.append(c);o+=1
 l=sum(1<<c for(_,p),c in zip(a,e)if p);k=[1<<Q|sum(1<<c for(s,_),c in zip(a,e)if s>>Q&1)for Q in range(32)if Q not in e]
 def r(u,v,t):
  h,g=[v],[t]
  for j in u:h+=[i^j for i in h];w=L(j);g+=[i^w for i in g]
  return h,g
 return r(k[:15],0,0)+r(k[15:],l,L(l))
aH=(bD(0),bD(1));G=(1<<512)-1;cl=tuple(sum(1<<i for i,w in enumerate(b4)if(-w&j)>>b&1)for b in range(32))
def a0(g,f,a=0):
 d=[]
 for b,c in zip(g,f):
  if not c:d.append(b^a);a&=b
  elif c is q:d.append((b^q)^a);a|=b
  else:e=b^c;d.append(e^a);a=(b&c)|(e&a)
 return d,a
a4=2048;a8=256;t=15360;cf=(1<<a4)-1;q=(1<<(60*a4))-1;ak=lambda x:X(x.to_bytes(a8,'little')*60,'little');bh={0:0,(1<<60)-1:q};bv=lambda f:(m_:=sum((1<<i)for i,x in enumerate(bI)if f(x)))and(bh[m_]if m_ in bh else bh.setdefault(m_,sum((cf<<(i*a4))for i in range(60)if(m_>>i)&1)));cc=[bv(lambda x:(x[2]>>b)&1)for b in range(11)];bg=tuple(tuple(bv(lambda x:(((dA-x[0])&0x7fffffff)>>b)&1)for b in range(31))for dA,_ in bK);aN={}
for cM in aW.values():
 for cU,cu,cA,_ in cM:aN.setdefault(((cU>>20)&4095,(cu>>20)&4095),set()).add((cA>>20)&4095)
aN=tuple((k_[0],k_[1],tuple(v_))for k_,v_ in aN.items())
def cy(g):
 Q=[0]*15
 for f,e in enumerate(g):
  if e:
   h=e.to_bytes(t,'little')
   for c in range(0,t,a8):
    b=X(h[c:c+a8],'little');a=f
    while b:d=Q[a];Q[a]=d^b;b&=d;a+=1
 return Q
def aJ(ay,T,K):
 Y=[];ar=[];a9,aj,av,ai,a2,Z,a7,ax=ay;del ay
 for e in range(T):
  f,m,w,a4,g,d,A,aD=a9[e],aj[e],av[e],ai[e],a2[e],Z[e],a7[e],ax[e];i=(a4-S(f)-O(f,m,w))&j;aM=(i-a4-aD-V(g)-N(g,d,A)-U[0])&j;r=(-A-U[1])&j;n=(c8-cj-aM)&j;p=(n-c9-r)&j;au,ab,a8=f^m,f&m,g^d;Y.append((f,m,w,g,d,i,r,n,p));l=aP(cl,n,G);t=aP(l,i,G);a6=p-0x76fa8983;h=[-(a6>>a&1)&G for a in range(5)]
  for aG,C in(([(l[a]&(-(au>>a&1)&G))^(-(ab>>a&1)&G)for a in range(5)],0),([(t[a]&(-(a8>>a&1)&G))^(-(d>>a&1)&G)for a in range(5)],0),([l[a]^G for a in range(5)],G),([l[a+2]^l[a+13]^l[a+22]for a in range(5)],0),([t[a+6]^t[a+11]^t[a+25]for a in range(5)],0)):
   for a in range(5):H,I=h[a],aG[a];h[a]=H^I^C;C=H&I|(H^I)&C
  v=(h[0]|h[1]|h[2]|h[3]|h[4])^G;W=[]
  while v:
   X=v&-v;o=X.bit_length()-1;v^=X;aZ=b4[o];W.append((o,[((p+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+(ab|(b&au))+(((c>>6)|(c<<26))^((c>>11)|(c<<21))^((c>>25)|(c<<7)))+(d^(c&a8))-b)&j)for aU in bA for b in((n-(aZ^aU))&j,)for c in((b+i)&j,)]))
  ar.append(W)
 del a9,aj,av,ai,a2,Z,a7,ax;M=[];Q=[];ak,a1=aH[0][0],aH[0][1];b1=tuple((q>>6,y>>6)for q,y in zip(ak,a1))
 for ao in(0,1):
  s=bytearray(1<<25);am=ao*2;aE=array("Q");af=aE.append
  for k in range(T):
   for o,aV in ar[k]:
    for P in(0,1):
     at=aV[am+P]
     if(at-0x76fa8983)&63:continue
     b0=((at-0x76fa8983)&j)>>6&33554431;az=k<<17|o<<8|(am+P)<<6
     for R in(0,1):
      J=(b0-(R<<17))&33554431;aW=(J>>6)&127
      for E in(0,1,2):
       if aW<E:break
       L=(J-(E<<6))&33554431;aC=(E<<3)|(R<<1)
       for ap in(0,1)if(L>>11)&3 else(0,):
        B=(L-(ap<<11))&33554431;ae=(B-4194304)&33554431;s[B]=1;s[ae]=1;aB=aC|(ap<<2);af((az|aB)<<25|B);af((az|aB|1)<<25|ae)
  _,_,aS,aN=aH[ao];ac={};aO=ac.get
  for a5,an in zip(aS,aN):
   aK,aT=a5>>6,an>>6
   for a0,(aX,aY)in enumerate(b1):
    if s[aR:=((aY^aT)-(aX^aK))&33554431]:ac.setdefault(aR,[]).append((ak[a0]^a5,a1[a0]^an))
  del s
  for ah in aE:
   a3=aO(ah&33554431)
   if a3 is not None:
    x=ah>>25;aI,aL,o,k=x&63,x>>6&3,x>>8&511,x>>17;f,m,w,g,d,i,r,n,p=Y[k];aw=b4[o]^bA[aL];aF=Q if k>=K else M
    for q,y in a3:
     if not c6((aw-y)&j):continue
     aQ=(y-q)&j;b=(n-aw)&j;c=(b+i)&j;z,F,aA,aq=S(b),O(b,f,m),V(c),N(c,g,d);ad=cP[aI];ag=(aQ-(((p+z+F+aA+aq-b)&j)-ad&j))&j
     if ag&0x3fffffff:continue
     u=(q-(r-z-F-aA-aq))&j;aa=(w+u-z-F)&j;al=(-S(u)-O(u,b,f)-d-V(aa)-N(aa,c,g)-U[2])&j;aF.append((k,b,u,(ad-ag)&j,al,(ci-cg-q-al)&j))
 return M+Q
def cw(be,T,K,aM,aj):
 ae=[0]*T;aL=[0]*T;ch=b7=A=bX=y=bA=0;az=[[0]*6 for _ in aj];eB=aW.get
 for a in be:
  if a[0]>=K:az[aM[a[0]]][0]+=1;ch+=1
 for at in range(0,len(be),a4):
  H=bytearray();aO=[bytearray()for _ in range(21)];br=bytearray();aC=[];dJ=[a3.extend for a3 in aO]
  z=be[at:at+a4];aJ=len(z);r=z if aJ==a4 else z+[z[0]]*(a4-aJ);bb=ak((1<<aJ)-1);bw={};ag=bn=0
  for c6,a in enumerate(z):
   if a[0]>=K:ac=aM[a[0]];ag|=1<<c6;bw[ac]=bw.get(ac,0)|(1<<c6)
  if ag:bn=ak(ag)if ag!=(1<<aJ)-1 else bb;et=[(az[ac],aj[ac]==64,bz)for ac,bz in bw.items()];bL=[0]*9;bZ=[0]*9;bT=[0]*9;bh=[0]*9;bO=[0]*9
  aT=Y([a[4]for a in r],32);ca=[ak(a)for a in aT[:11]];C=[ak(a)for a in aT[11:14]];bo=[a.to_bytes(a8,'little')for a in aT[20:32]];del aT;bl=[a.to_bytes(a8,'little')for a in Y([a[3]>>20 for a in r],12)];bi=[ak(a)for a in Y([((5-(a[3]>>11))>>1)&3 for a in r],2)];am=[ak(a)for a in Y([a[5]&0x7fffffff for a in r],31)];aF,e5=a0(cc,ca);del ca;cF,cZ,d3,bs,b9,a1,aU,o,R,ad,ab=aF;cz=o.to_bytes(t,'little')
  for bV in range(18):
   es,eq=a0(am[:7],bg[4*bV][:7]);m,dK=a0(aF[:7],es);v,ar,aq,a9=bs^o^m[0],b9^R^m[1],a1^ad^m[2],ab^aU^m[3];ed,dl=v^a9^b9,cF^a9;bc,c0,bS=m[4],m[5],m[6];dy,e6,dM,e1,d8,du,ex=[a.to_bytes(t,'little')for a in(o^bc,R^c0,ad^bS,v,ar,aq,a9)]
   for co in(0,1):
    eA,de=a0(am[7:10],bg[4*bV+co][7:10],eq);bk,cm=a0(aF[7:10],eA,dK);dC,dX,ev=bk[0],bk[1],bk[2];dn,dx=o^bc^a1^dX,R^c0^aU^ev
    for dD in(0,2):
     Q=4*bV+co+dD;d4=bg[Q];x,dp=a0(am[10:21],d4[10:21],de);ck=x[0];c4=ab^ck;aA=c4^cm;d1=(ab&ck)|(c4&cm);cM=ad^bS^o^aA;dw=cM.to_bytes(t,'little');B,h,L,ef,eD=x[1:4],x[4:8],x[8:11],x[4],x[8];cX,_=a0(am[21:],d4[21:],dp);cH=[];bG=q
     for w in cX:cH.append(w^bG);bG=(w^q)&bG
     for cG in(0,1):
      u=q if cG else 0;b3=ab^dC^u;cO=ed^b3^eD;c=(L[0]&v)|((L[0]^v)&cO);b=L[1]^ar;bu=b^c;c=(L[1]&ar)|(b&c);b=L[2]^aq;bR=b^c;cq=(L[2]&aq)|(b&c);ap,au=dn^bu,dx^bR;dL,dq,dT=b9^ap,a1^au,bs^u;dI,eb,dB,do,dv=[a.to_bytes(t,'little')for a in(ap,au,b3,a1^bu,aU^bR)]
      for av,bp in((0,cX),(1,cH)):
       c8=bp[0]^a9;b8=c8^cq;eE=(bp[0]&a9)|(c8&cq);b5=cM^b8;cj=dl^b5^ef^u;c=(h[0]&u)|((h[0]^u)&cj);b=h[1]^ap;dc=b^c;c=(h[1]&ap)|(b&c);b=h[2]^au;ea=b^c;c=(h[2]&au)|(b&c);b=h[3]^b5;eG=b^c;bB=(h[3]&b5)|(b&c);g=((bB^cO)^q)&bb
       if not g:continue
       b4,aV,aY=cZ^v^dc,d3^ar^ea,bs^aq^eG;a2,a6,aH=b4^o^bc,aV^R^c0,aY^ad^bS;b=B[0]^a2;em=b^d1;c=(B[0]&a2)|(b&d1);b=B[1]^a6;dt=b^c;c=(B[1]&a6)|(b&c);b=B[2]^aH;dA=b^c;bB=(B[2]&aH)|(b&c);g&=(bB^cj)^q
       if not g:continue
       aE=((a2^q)&C[0])|(((a2^C[0])^q)&e5);b=a6^C[1];dj=b^aE;aE=((a6^q)&C[1])|((b^q)&aE);d7=((dj^bi[0])|((aH^C[2]^aE)^bi[1]))^q;aQ=g&bn
       if not aQ:
        g&=d7
        if not g:continue
       cR,cf,cL,aK,b2,bW=b4^a1^bu,aV^aU^bR,aY^o^b8,v^u^em,ap^ar^dt,au^aq^dA;W=eE;bJ=0;dP=(b4,aV,aY,b3,cR,cf,cL,aK,b2);eg=(aK^R^b3,b2^ad^cR,bW^ab^cf,cF^a2^cL,cZ^a6^aK,d3^aH^b2,dT^bW,dL,dq);e=[]
       for k in range(9):
        bQ,ax,bM=dP[k],eg[k],bp[1+k];b0=bQ^bM^W;cg=b0^ax^bJ
        if k<8:W=bQ&bM|(bQ^bM)&W;bJ=(b0^q)&ax if not k else((b0^q)&ax|(b0^ax^q)&bJ)
        if aQ:e.append(cg^q)
        elif k!=0 and k!=2:
         g&=cg^q
         if not g:break
       if aQ:
        cI=aQ&e[8];cY=cI&e[3];cr=cY&e[4];d5=cr&e[5];ec=d5&e[6]
        for cp,bE in((bL,cI),(bZ,cY),(bT,cr),(bh,d5),(bO,ec)):
         by=0
         while bE:cs=cp[by];cp[by]=cs^bE;bE&=cs;by+=1
        g&=e[8]&e[3]&e[4]&e[5]&e[6]&e[7]&e[1]&d7
       if g:
        bY=g.to_bytes(t,'little');n=[bm.start()for bm in bN.finditer(bY)];p=len(n);a7=len(H);br.extend((b'\xff' if cG else b'\0')*p)
        cA=(dy,e6,dM,cz,dw,e1,d8,du,ex,dI,eb,dB,do,dv,b4.to_bytes(t,'little'),aV.to_bytes(t,'little'),aY.to_bytes(t,'little'),aK.to_bytes(t,'little'),b2.to_bytes(t,'little'),bW.to_bytes(t,'little'),b8.to_bytes(t,'little'))
        if p==1:
         a5=n[0];H.append(bY[a5])
         for P in range(21):aO[P].append(cA[P][a5])
        else:
         d0=_ig(*n);H.extend(d0(bY))
         for P in range(21):dJ[P](d0(cA[P]))
        aC.append((a7,p,Q,av,n))
  del am,aF,C,bi,bb,cz
  if ag:
   del bn;b6=(bL,bZ,bT,bh,bO);b7,A,bX,y,bA=[e3+sum(di.bit_count()<<a3 for a3,di in enumerate(bd))for e3,bd in zip((b7,A,bX,y,bA),b6)];c7=[cy(bd)for bd in b6]
   for eF,eo,e8 in et:
    for ci in(1,2,3,4,5)if eo else(1,3):cC=c7[ci-1];eF[ci]+=sum((cC[i]&e8).bit_count()<<i for i in range(15)if cC[i])
   del bL,bZ,bT,bh,bO,b6,c7
  ah=len(H)
  if ah:
   d=(1<<(ah<<3))-1;dY,dZ,eu,dS,ew,eh,ep,dh,dk,dg,ez,ej,e2,dF,bH,ba,bD,eC,er,db,cv=[X(a3,'little')for a3 in aO];del aO;dU=X(br,'little');del br;cd=[c&(a8-1)for _,_,_,_,dH in aC for c in dH]
   if ah==1:a5=cd[0];bP=[c2[a5]for c2 in bo];c1=[w[a5]for w in bl]
   else:cJ=_ig(*cd);bP=[X(bytes(cJ(c2)),'little')for c2 in bo];c1=[X(bytes(cJ(w)),'little')for w in bl]
   del bo,bl;bv=(bH^dY,ba^dZ,bD^eu,dU,dg,ez,ew^cv,eh,ep,dh,dk,bH,ba,bD,ej,bH^e2,ba^dF,bD^dS^cv,eC,er,db);cn=bv[9:21]
   def cE(bC,dW,aD):
    G=[]
    for Z,an in zip(bC,dW):b=Z^an;G.append(b^aD);aD=((Z^d)&an)|((b^d)&aD)
    return G
   def e0(bC,dR,s):
    G=[]
    for f in range(12):
     aw=bC[f]
     if(dR>>f)&1:G.append((aw^d)^s);s=aw|s
     else:G.append(aw^s);s=aw&s
    return G
   dN=cE(cn,bP,0);en=cE(cn,bP,d);cD=(E>>20)&4095;cW=(I>>20)&4095;ct=0;ai=[d]
   for c9 in c1[6:11]:ai=[a&(c9^d)for a in ai]+[a&c9 for a in ai]
   cK=[sum(ai[i]for i in range(32)if(bz>>i)&1)for bz in aS];ce=[]
   for cb in(dN,en):
    aR=[d]
    for cQ in cb[6:9]:aR=[a&(cQ^d)for a in aR]+[a&cQ for a in aR]
    ay=sum(ds&aB for ds,aB in zip(aR,cK))
    if ay:ce.append((cb,ay))
   del ai,cK
   for cS,da,el in aN:
    df,d9=cD&cS,cD^cS
    for cP,ay in ce:
     e7=[(d if(df>>f)&1 else 0)^(cP[f]if(d9>>f)&1 else 0)for f in range(12)]
     for ei in(0,d):
      bU=e0(cP,da,ei);dV=[0 if(cW>>f)&1 else bU[f]for f in range(12)]
      for c5 in el:
       cl=(bU[11]if(c5>>11)&1 else(bU[11]^d))&ay
       if not cl:continue
       dE=cW&c5;ek=[(d if(dE>>f)&1 else 0)^dV[f]for f in range(12)]
       for c3 in(0,d):
        bf=cl
        for Z,an,aB in zip(e7,ek,c1):
         b=Z^an;bf&=(b^c3^aB)^d
         if not bf:break
         c3=((Z^d)&an)|((b^d)&c3)
        ct|=bf
   cV=(X(H,'little')&ct).to_bytes(ah,'little');del H;bt=[bm.start()for bm in bN.finditer(cV)];ey=[bq.to_bytes(ah,'little')for bq in bv]if bt else();del bv
   if bt:
    d2=0;a7,p,Q,av,n=aC[0]
    for aP in bt:
     while aP>=a7+p:d2+=1;a7,p,Q,av,n=aC[d2]
     dG,_=bK[Q];dQ,dr=divmod(n[aP-a7],a8);b1=cV[aP];cN,_,aa=bI[dQ];dd=dr<<3;dO=(cN&2097151)if av else(cN&4194303)
     while b1:
      d6=b1&-b1;cT=d6.bit_length()-1;b1^=d6;cu,ee,cB,bj,cU,e9=r[dd|cT];l=((aa+cU)&2047)|sum((bq[aP]>>cT&1)<<i for i,bq in enumerate(ey,11));M=(l-cU)&j
      if not((aS[(M>>26)&7]>>((bj>>26)&31))&1):continue
      bx=(e9+dG-((((l>>7)|(l<<25))^((l>>18)|(l<<14))^(l>>3))-l))&j
      if(bx&4194303)!=dO:continue
      dm=(((M>>11)&31)<<3)|((bj>>12)&7)
      for aG in(bx,(bx-2097152)&j):
       cx=eB((aG<<8)|dm)
       if cx:
        for J,e4,F,aX in cx:
         aZ=(M+e4)&j
         if(O(E,J,M)-N(I,F,aZ))&j==bj and(aZ^F)>>31==0:
          if not bF((aI-ao-aZ-V(af)-N(af,I,F)-U[10])&j):continue
          eH=(ee+E-S(J)-O(J,M,cB))&j;dz=(cB+al-S(E)-O(E,J,M))&j
          if not bF((I-E-eH-V(F)-N(F,aZ,dz)-U[8])&j):continue
          ae[cu]+=1;aL[cu]+=aX
 return ae,aL,(ch,b7,A,bX,y,bA),az
def aD(k,a):
 if k<=0:return D(0)
 d=1/D(360)
 if k>=a:return(d.ln()/D(a)).exp()
 g=D(1)-d;ah,e=D(0),D(k)/D(a)
 for _ in range(130):
  b=(ah+e)/D(2);f=D(1)-b;h=b/f;c=(D(a)*f.ln()).exp();a6=c
  for m in range(1,k):c=c*D(a-m+1)/D(m)*h;a6+=c
  if a6>g:ah=b
  else:e=b
 return ah
ca=hl.sha256(B[1240:1272]+b"panel").digest()
def cS():
 d=lambda u:hl.sha256(u).digest();c=B[1304:1432];assert d(b"abc")==c[:32]and d(bp)==c[32:64]and d(bz)==c[64:96];aS=st.unpack_from("<8I",B,1432);q=st.unpack_from("<24I",B,1464);a=json.loads(B[1560:]);v,m,l,A,(bd,z,x,E,j,w,y,n)=a["o"],a["c"],a["s"],a["f"],a["p"];b={};h=i=0
 for g,C,F,G in l:
  h+=g*C;i+=g*F
  for o,r,f in G:k=f"{o}:{v[r]}";b[k]=b.get(k,0)+g*f
 assert d(json.dumps(b,sort_keys=True,separators=(",",":")).encode())==c[96:];ba=sum(m[k.split(":")[0]][k.split(":")[1]]*f for k,f in b.items())+5*h+3*i+sum(M*(3*(ac-1)*s+(ac-1)*t+3*ac)for ac,s,t,M in A)+64*67133+z;ar=D(2).ln();bf=(-D(E)*ar).exp();e=(-D(x)*ar).exp();au=D(j)*(e*e+D(2)**(-32)*e)+D(4831789056)*D(2)**(-256);assert au<D(2)**(-70);return ba,bf,au,ar,bd,aS,q,w.split(),y,[p.encode()for p in n.split()]
ba,bf,au,ar,bd,aS,cP,bq,aC,(cd,cJ,cv,cN)=cS();ai=lambda x,n=4:x.to_bytes(n,"little");Z=lambda x:hl.sha256(x).digest();cY=json.loads(sys.stdin.read());bb=cY["trials"];ad=len(bb);assert ad>=1;aQ=ad*a2;an=[[]for _ in range(8)];aZ=[];bs=[];bo=[];aj=[];P=[[]for _ in range(16)];bw=[]
for y,av in enumerate(bb):
 a3=int(av["trial"]);z=bytes.fromhex(av["seed"]);aq=ai(a3);ab=st.unpack_from("<I",Z(cd+z+aq),0)[0]&2047;M=64 if a3<1 else 2;bs.append(ab);bo.append(16+aQ+len(P[0]));aj.append(M);at=Z(ca+ab.to_bytes(8,"big"));bX=st.unpack("<16I",Z(at+b"\0")+Z(at+b"\x01"))
 for cK in range(M):
  for o in range(15):P[o].append(bX[o])
  P[15].append((bX[15]+cK)&j);bw.append(y)
 for m in range(a2):
  aU=ai(m);aO=st.unpack("<8I",Z(cJ+z+aq+aU))
  for k in range(8):an[k].append(aO[k])
  a9=0;b8=-1
  while b8<0:
   bt=X(Z(cv+z+aq+aU+ai(a9,2)),"little")
   for _ in range(15):
    a6=bt&131071
    if a6<98304:b8=a6;break
    bt>>=17
   a9+=1
  aZ.append(b8)
bm=st.unpack(">8I",B[1272:1304]);del B;bM=br([[bm[m]]*8 for m in range(8)],8);b9=[bE(bM[o],8)[0]for o in range(16)];bH=[[b9[o]]*16 for o in range(15)]+[[(b9[15]+i)&j for i in b"\0ILUiqu\x83\x84\x87\x92\xa2\xad\xae\xd8\xf7"]];ac=be([Y(gx)for gx in bH],16)
am=len(P[0]);bR=(-am)&7;K=16+aQ;T=K+am;aK=br(an,aQ);aK[15]=C(aK[15],Y(aZ,32));ay=be(aK,aQ);r=[x[:am]for x in be([Y(gx+[0]*bR)for gx in P],am+bR)];bY=[ac[k]+ay[k]+r[k]for k in range(8)];del an,aZ,P,bm,bM,b9,bH,ac,aK,ay,r;_gc.collect();aE=aJ(bY,T,K);del bY,aH;_gc.collect();aM=[-1]*K+bw
ae,aL,c4,az=cw(aE,T,K,aM,aj);assert tuple(ae[:16])==(0,4,0,0,4,1,1,1,4,2,5,3,2,2,3,1);b0=9830400*bZ;cD=(1<<32)-((1<<32)%b0);aR=[];ax=0;ap=0
if ad==256:assert all(c4[u]<aC[u]*am/98304.0 for u in range(6))
for y,av in enumerate(bb):
 a3=int(av["trial"]);z=bytes.fromhex(av["seed"]);aq=ai(a3);aT=0;aV=0
 for m in range(a2):
  aV+=1;bP=min(b0,aL[16+y*a2+m])
  if bP>0:
   aU=ai(m);a9=0
   while True:
    bn=st.unpack_from("<I",Z(cN+z+aq+aU+ai(a9,2)),0)[0]
    if bn<cD:cF=bn%b0;break
    a9+=1
   if cF<bP:aT+=1
 ab=bs[y];bu=bo[y];bL=ae[bu]+ae[bu+1];bS=int(bL==((bp[ab>>1]>>((ab&1)*4))&15));W=az[y];M=aj[y]
 if M==64:a7=[W[u]/(aC[u]*64/98304.0)for u in range(6)];bc=sum(W[u]>=aC[u]for u in range(6))+(a7[1]>=1.0)+(a7[3]>=1.0)
 else:a7=[W[1]/(aC[1]*M/98304.0),W[3]/(aC[3]*M/98304.0)];bc=sum(x>=1.0 for x in a7)
 b1=round(max(a7),6);assert a3==y and aV==a2 and 0<=aT<=a2 and bS==1 and bc==0;ax+=aT;ap+=aV;aR.append({"trial":a3,"message_a_hex":None,"message_b_hex":None,"observations":dict(zip(bq,(a3,aV,aT,ab,2,bL,bS,1,M,bc,b1)))})
def P(a,e):
 f=aD(a,e);b=D(98304)*D(bZ)*f*bf
 if a<=0 or b<=au:return 0,0.0,""
 c=int(((-D("0.61").ln())/((b-au)*(D(1)-D(3)/D(2048)))).to_integral_value(rounding=RC));d=((D(c*ba+4546+bd)/59073).ln()/ar).quantize(D("1e-12"),rounding=RC);return c,float(d),str(d)
ce,_,cC=P(77,4096);assert ce==ch and cC==cT and len(aR)==ad and ap==ad*a2
if ad>1:aA,b6,cX=P(ax,ap);c0=int(ax>0 and 0<aA<(1<<62)and b6>0 and cX!="");assert c0==1,(ap,ax,aA,b6);aR[-1]["observations"].update(dict(zip(bq[11:],(ax,ap,aA,b6,c0))))
sys.stdout.write(json.dumps({"schema_version":1,"trials":aR},separators=(",",":"),sort_keys=True))
