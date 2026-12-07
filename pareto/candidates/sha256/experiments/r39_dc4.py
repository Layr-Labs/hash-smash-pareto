import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
B=range;V=enumerate;W=tuple;N=len;b1=int;ab=random.Random;cz=lzma.decompress;ac=struct.unpack_from;c4=struct.pack;A=0xFFFFFFFF;n=0x7FFFFFFF;a0=0x3FFFFFFF;b2=2097151;d=524287;x=131071;f=65535;b3=16383;k=4095;Y=2047;T=(1<<64)-1;bz=(1<<128)-1;aa=(1<<256)-1;_=list;a1=1<<30;bh=0xFCFF0000;c5=0x807D6401;bi=0x7FFC0E07;I=1024;M=2048;u=4096;bj=8192;q=16384;aq=32768;y=1023;r=30560;af=cz(_b85(";6g_V1uXzX053IM5EXOS;9D0RwssSw>O7ib=TxBQbFa7D9|8=2dcTiUm*}3V;jlXe21M3wKD@|IiKOZ)U)ab<x7WnQ_KI`*!e!MQRZhJM7y?1NQxhXhB^h`>K#wnYDLawl8e|Mq_WA=PmIg{)QB94)cUJjXN@_mWG@#u6&~G5O32+h#lbvZ}>=Fu+%03#4)+!r=<;?1|5`po|z79^)@v2txtP{em6ZJ_Q=ldNO>@VN}XP4zB5#OD=h^%BMMS*a@&p%mJwxI2B8VL0L{s)G@A@@lmzzbCbF3@c+-5!~#F2V@-Y6WiVT(BFcG<K|I<s}PjA5_$Uc-)Xp12>_4<^w`$Iwbk#hE>&#9PWKoHMQy`|4#r)cCE(vCGvdC9M@$LDrLB(M(hg^YheB9pPwr0tS$I}8rq&Yk(v5MN{Q<~CM+r>OID27*rAB$dGt?NX}*TGh0|ds*@sZlPR#Y3lOqkx6IXnn7W@y2wlV9d7Y`sc>>UXWwiel6e>`~0(cRp`>U`8ERFbmXV!oYZ4j>sw7%;g^Kl&=Z;ok`7L)ovfsGzUPdU!X0rnr1d4dE^a`SQAQ*W{S_(QU}$28*OnpPp~%c3!8z!>uFv(I*^{0VEzrB(3~2smQeScWV(fb(QAW`2GO!rnA#5w4#L5py>bGi_BVS3NC({S<$VgFpa{_pgP?ck3`iaRBhbVpZsybn6T)A>{VoXZNVd6XU{wY3k_bPT@bZJ2kxk<>wg;nr{PhEKg$AZ6n{pX1qqYP3$>fw4RDsQCvLX=E4VKB)Q|Q<01pu^ol^q9$k8{*B@d8(ZbUso{2N%1`vZ;_?6$vf`D{#|>clpZRgve&FM>KsI>9p2ig*CaC^Cj#iyQ*N3kt)n*`T|&c$<k7miFaZ)BEO2$;U3E8b&~L2W;wDtH#a@q%Jf=1NCN|y&cTo^AaB5^(PLJ;AfzeEnWI_y?eWIshlKV;Beqd`>$HXFlDYdBF>Ioc0mpkVFoUavKru`wv?q)aH0uhwqc8vF04Y*3SR!6j$<l&fmMtuyUO^(5A3n>V?;sd?w(?t2F`Pn0A1Gp7Do}GWORU>2>ifog7KsRn=Xk`z+Dc$y5tB)b6wIO@4j2>migH>>Bpq`w1L1yZ)#3jRiRaa352;8ki3qYhju?Na>@CbO`-t#I*hx2iZI@GP@bq%U%=%}V+Q1JdMMaGCf>yL^7g7`-p<MyftbDFy<ZY@Ma!OL$`OxL=dNPMT>&JB^0YXUNiBJ_AZSP~?{5}*C~>$Z9<otP8j)gA8g=NO4ImI1(i_KXQ8a8cRrotC;_^~yO|?fBdx=)Xve-C$P4|{(u`Pl{_Udc!8e~Q_N=A2IlhBd)xh4;iNK{sl=p?a@Q)gsaf3kHb5?y!?LgY@*R0YJ81u+@gg0!MMwHaTbMIuGB+)W6kn>ka3z5<L;o+Tz9M?@p%oh10;6+H-1D*xX|Lp$CHdF`(MDBM4pQP2yKd;p8#VegVb^J$y*&;sz}Zo?lUa^MA>9rb%-PtB#Dgk>BrVEcHBTK7!?ncUZ;sKNrYR~9mx5=K+$N5z0`q`W+6(0xnGypjLkG}@6bENXF}bf4R(k<zG5f4Lu_;I5?Nq`PL#meP%_aY-L7GC-SttH1m72ORu<aZ$@g#Mg2MOe9ip$t#ggX&Hi;(sbzs;Pt@w8Z83`m6S2(y7QxOFiH4sVsvSp=Zw%0+@EgWz3;7v?3hzeA6h*jenv`ewHc~QE?$0HSNT7V607?U|EwWGU-V)MXin+G5U3yCdWbT9$o_(i0UKo%*m#!|fioSNVF6{?3E992>A)Jn%t#7iB0^+LL~^t%3@>VbVls!Nbl#P+v*2cdS-@mqjg&{5vTxf{JmbE;=R$4tX@cy$tY{G|_g%(bAV^tr{VD2K!LtO}0$q%|#RePHy^K4vThF{OcnWT4;!~R+t+5|w{<XuZ3}k<->BHCb&*WLJRE76fZ+9Y|R^KKB5>7nh1?SU8tOGUZo+3#-kUoHcTjlV-lUm2pqpqVz1AY~|hymdYfD@CfR9HjU%?Ad>X)p~L!Dj0tyq7=yLWY^BWcv5!Cl5imyiMXbzou`qETM3&_Z18bDkXh$We$z%APEa}2P<Z=W#AlWRF{}d@iW?7Jf`TI<9*v;ww@YTLm5=Jo^X|n^l&Sto!}7p-|?lzYgt6S<elIAR}F`|z-#n!V$}I)vhYT(>M7D-jaNy}r0Cg7wu!{?d=_^T5=!a4CjiPAi!J0*9(qm(lMc`O+p^T{5e;U6^Oin*>^N(v>MUj*12wvT;RIT5Sc2<ABWGxZfThTlE0WG>#M1lZDF|Cwm_VOi_3V9nI0jrE3z?`w_;PJECaLVNt14xY-SdDaNXH97ESNv1v8+@XCpUP#Ggel!ym@uOu+_ctp{0W0W{RxEY@BKOJ}FrQVZ{y2RI-nPG?54rSy6R4k6HXmvJ2T7DBSeO@Pd-%!$Up$>A%%{z4Mf^Rq87j{~Bl&wUfe<=TcS){PouBNTlcg<XhpT6b+1g6`Ku>QBuZcn>*<qU)lH>a?uL47~mHKv~@dYeypA-dU1pjLrly9CJe1?mh<C4c$vN-O57wiZGHZS7RQJ<s(@RYCS>Qa7G{>KGI*H^hi7!pe+WOk_k=H!C*UAY=vkK#a$gSWH5q(p$AFV0G?`T!Q0GPjJ!&lx>FqbZS)ccS@)jG;#i}eA05h=&@1V`r5m*%H)?**8l(lbK*iLcxl3fX?%8|A?ctF<q;E^s^9TMO9s)6~^3m#a7Q$KX|S)njp7D~Dr=ShJNaI@br%rD|Y&OIv@YkHPT`E0E-(&iY;IC?3?4XqRRWiAE42ubBdprJ!jk*{>e%zcmM82IDY4uMA>uoNbY{I0;O?vS{Go`f&2R=Ad^ft=e!Jbbe&+MoFwy4SWAM)5x@MjiQxr`oh#VCIJiwRT;X37vw`Qh9rWA!tOMIv=Vk35_!8bBxaZBJHo(eXOPVB+4D?$+eJ)#eUGpnzk)`*7-x5Q$3^Mi87`;04dINQ(s_51PO@IIqFXqAVedrAh#wh298qaeXiW+D+7=;S_z$BSKTF@K3bGv+<l?1NQ$FV?pe10cN#3fR0R({YLN;aW(x<63%T|iz+u=x@h<*a{N*N-WOP#@OR|XPGByfk!`s2a(eZ_P_>Up3n1Rd;j%qUl&%36SZCFh%`u?~opLNRm>jibuYnu!sOnd6lJ;wdrm#TTbVvLnsie_%n@9=0CP%^LC=4n*SaXRDF(fcN*UEt<oZm_)aP%TRV7ZoGtI8Vydl*tY;e$~EoYUPxj9U2`L00"),3,None,[{"id":33,"lc":0,"pb":1}])
a7=[p for p in B(2,168)if all(p%d for d in B(2,p))];b4=W(b1(p**.5%1*2**32)for p in a7[:8]);J=W(b1(p**(1/3)%1*2**32)for p in a7);d0=ac("<1064H",af,0);K=b4+ac("<362I",af,2128);d1=ac("<26Q",af,3576);d9=af[3784:16648];d2=af[16648:];a2=K[8:16];a3=K[16:32];O=K[32:36];L=K[36:40];a4=K[40:44];R=K[44:60];a7=W(K[60+5*i:65+5*i]for i in B(7));c=K[95:121];a8=K[185:203];ci=K[203:227];ap=K[305:370];ag,cj,b5,b6,bk,c6,a6,ck,c7,bq,cl,d3,at,t,a9,br,ah,b7=K[229:247];ai=K[247:249];bs=K[249:251];ad=K[251:267]
def c0(a):return a+(a>>1 if a<100 else a>>3 if a<500 else a>>4)+(16 if 100<=a<500 else 64)
def bg(c,a):b=a+(a>>4)+(c<<4)+M if a<500000 else a+(a>>7)+(c<<3)+M if a<80000000 else a+(a>>9)+(c<<2)+M;return((b<<11)-(b<<7)-(b<<6)-(b<<1)<<43)+c
au=0
for _c in ad:au|=1<<67-_c
bl=au|au<<1;bm=bl|bl<<2;d4=(8,bm|bm<<4),(4,bm),(2,bl),(1,au);aj=W(bg(u,s)for u,s in zip(c,d1));b8,bt,cm,p,m,g,H,C=16384,20480,24576,28672,29696,30208,30464,30496
def ar(a):return[a[z]+R[z]&A for z in B(16)]
def b9(a,b):return ae(a,b)==ae(a,ar(b))
def G(a):return(a>>2^a<<30^a>>13^a<<19^a>>22^a<<10)&A
def D(a):return(a>>6^a<<26^a>>11^a<<21^a>>25^a<<7)&A
def P(a):return(a>>7^a<<25^a>>18^a<<14^a>>3)&A
def S(a):return(a>>17^a<<15^a>>19^a<<13^a>>10)&A
def E(b,c,a):return a^b&(c^a)
def F(a,b,c):return a&b|c&(a^b)
def ak(a):
 b=0
 if a&f==0:b+=16;a>>=16
 if a&255==0:b+=8;a>>=8
 if a&15==0:b+=4;a>>=4
 if a&3==0:b+=2;a>>=2
 return b+(0 if(a&1)else 1)
def l(a,b):return P(a+b&A)-P(a)&A
def ba(a):return l(a,ag)==cj
def bu(a):return l(a,b5)==b6
def al(a):return l(a,bk)==c6
def v(c):a=l(c,a6);b=a&536870911;return 0 if a>>29 not in(1,7)else 1 if b==48736 else 2 if b in(48608,81504,81376)else 0
def ae(l,o):
 a=_(o)+[0]*23
 for e in B(16,39):a[e]=a[e-16]+P(a[e-15])+a[e-7]+S(a[e-2])&A
 b,f,c,i,d,g,h,j=l
 for m in B(39):k=j+D(d)+E(d,g,h)+J[m]+a[m]&A;n=G(b)+F(b,f,c)&A;j,h,g,d,i,c,f,b=h,g,d,i+k&A,c,f,b,k+n&A
 return[v+c&A for v,c in zip((b,f,c,i,d,g,h,j),l)]
def cn(a):return W(ae(b4,[0x44433452,a&A,a>>32&A,0x52484F57]+[0]*12)[:4])
def bb(b,f):
 c=[b[3],b[2],b[1],b[0]]+[0]*16;d=[b[7],b[6],b[5],b[4]]+[0]*16
 for a in B(16):e=d[a]+D(d[a+3])+E(d[a+3],d[a+2],d[a+1])+J[a]+f[a]&A;d[a+4]=c[a]+e&A;c[a+4]=e+G(c[a+3])+F(c[a+3],c[a+2],c[a+1])&A
 return c,d
def bc(a,c,d):b=a[7]+D(a[4])+E(a[4],a[5],a[6])+c+d&A;return[b+G(a[0])+F(a[0],a[1],a[2])&A,a[0],a[1],a[2],a[3]+b&A,a[4],a[5],a[6]]
def co(c,q,r,s,t):
 h=[c[3],c[2],c[1],c[0],q,r,s,t,*L,0,0,0,0];e=[c[7],c[6],c[5],c[4],0,0,0,0,0,0,0,0,*O];b=[0]*12+[*a4]
 for a in B(12):
  n,u,w,x,o=h[a],e[a],e[a+1],e[a+2],e[a+3]
  if a<8:m=h[a+3];l=h[a+4]-G(m)-F(m,h[a+2],h[a+1])&A;e[a+4]=n+l&A
  else:l=e[a+4]-n&A
  b[a]=l-u-D(o)-E(o,x,w)-J[a]&A
 g=[*b,0,0,0,0];k=[*ar(b),0,0,0,0]
 for i in B(16,20):
  for j in g,k:j[i]=j[i-16]+P(j[i-15])+j[i-7]+S(j[i-2])&A
 p=v(b[11])
 if g[16]!=ck or g[17]!=c7 or k[16]-g[16]&A!=0xF7801000 or k[17]-g[17]&A!=3<<30 or not(p and ba(b[8])and bu(b[9])and al(b[10])):return 0,b
 d,f=_(c),_(c)
 for a in B(18):
  d=bc(d,J[a],g[a]);f=bc(f,J[a],k[a])
  if a==7 and d[:4]!=_(L[::-1])or a==11 and d[4:]!=_(O[::-1])or a==16 and(f[0]-d[0]&A!=bh or f[4]-d[4]&A!=256)or a==17 and(f[0]!=d[0]or f[4]-d[4]&A!=c5):return 0,b
 return p,b
def c8(c,a,b):return(a&b)if c==1 else a|b if c else a^b
def rec_u5_bp(b,m,k):
 a=[m>>5+i&1 for i in B(25)]+[k>>i&1 for i in B(5)]+[0]*N(b.g_)
 for n,g,l,o,c,j in b.g_:d=a[l]^o;e=a[c]^j;a[n]=d&e if g==1 else d|e if g else d^e
 h=0
 for c,f in V(b.u_):h|=(a[f>>1]^f&1)<<c
 return h
def av(b,a,c):return(b>>8)+(a<<c|a)&k
class c9:
 def __init__(a):
  d=a.M=[0]*r;a.lp=[sum(1<<l for l in B(256)if l>>b&1)for b in B(8)];o=d9;s=ac("<24H",o,0);a.n_=[-k&Y for k in s];a.b_=_(o[48:64]);n=0;a.s_=[(n:=n+c)-c for c in a.b_];assert n==25
  for i in B(24):bw(d,H+12,i,s[i])
  for c in B(16):X(d,H+24,c,a.b_[c]<<5|a.s_[c])
  j=lambda b,i:Q(d,b,i);Z,a1,ar,av=advice_slp_sram(d);a.p_=Z,a1,ar,av;a.g_=W((30+i,e&3,e>>4&y,e>>2&1,e>>14&y,e>>3&1)for i in B(Z)for e in(j(200,i),));a.u_=W(j(240,i)for i in B(32));a.pg=W((j(260,i)>>4&y,j(260,i)>>14&y)for i in B(a1));a.po=W(j(280,i)for i in B(24));a.l_=W((W(j(300+(l<<5),i)for i in B(j(402,l))),W(j(324+(l<<5),i)for i in B((7,7,5)[l])))for l in B(3));d[:2660]=[0]*2660;D,aa,p=advice_b8b_sram(d);a.B_=D,aa,U(d,16,19),U(d,19,19);aq=N(o)-64>>1;u=0
  for J in B(25):
   a5=J<<8;ae=m+(J<<4)
   for l in B(256):u=u+(o[64+a5+l]<<8|o[64+aq+a5+l])&f;z(d,ae,l,u)
  a.pk_,p,p=stage123_sram(d,D,aa,H+18,H+21,1<<19,1,0,0);ag=ah-b7&A;a7=S(a4[3]);q=g
  for a8 in 0,1:
   for R in B(24):
    ap=-(bs[a8]<<11|s[R])-a7&a0;n=[(0,0,0)]
    for i in B(32):
     I,G,C,ak,ao,af,an,au,al=(x>>i&1 for x in(L[1],L[0],O[1],O[0],a9,ag,ap,t,at));a3=[]
     for h,ai,aj in n:
      for x in 0,1:
       a6=x+ao+ai;M=a6&1
       if au and M!=al:continue
       if i<30:
        ab=aj+af+(ak if C else M)-(I&G^I&x^G&x)-an
        if ab&1:continue
        a2=ab>>1
       else:a2=0
       a3+=[(h|x<<i,a6>>1,a2)]
     n=a3
    K=[[],[],[],[]]
    for h,p,p in n:
     if v(br-h&A):C=h+a9&A;ad=-(ah-F(L[1],L[0],h)-(b7-E(O[1],O[0],C)))-a7&A;K[ad>>30]+=[h]
    for P in B(4):
     T=sorted(K[P],key=lambda x:x+a9&A);w=N(T);assert w in(8,16);z(d,H,a8*96+R*4+P,w<<9|q-g)
     for am,h in V(T):X(d,q,am,h)
     q+=w>>3
  assert q==g+256
class d5:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf"
 def __init__(a):a.c=[0]*38;a.ev=[0]*26;a.ok=1;a.gt1=0;a.gt2=0;a.vf=0;a.ca=0;a.cf=0
 def gates(a):return sum(a.c[i]*K[267+i]for i in B(38))
da=W(d0[i*38:(i+1)*38]for i in B(28))
def d6(b,a):return[sum(m*da[r][k]for r,m in V((1,b,*a)))for k in B(38)]
def run_window_py(u,z,ao,a2=None,U=None):
 a=d5();o=a.c;l=aa;n=ad;b=u.M;i=u.lp;_=S(a4[3])
 if U is None:U=cn(z)
 def q(a=1):o[36]+=a
 def r(*a):
  for b in B(0,N(a),2):o[a[b]]+=a[b+1]
 def a3():o[2]+=3;o[3]+=1;q()
 def C():o[2]+=7;o[3]+=1;q()
 def t(b):
  nonlocal c;o[14]+=1;q()
  if a2 is not None and a.ev[b]>=a2[b]:a.ca+=1;c=1;return 1
  o[15]+=1;a.ev[b]+=1;return 0
 def ag(a,b,c):q();o[35]+=2;return(a^b^l,a|b)if c else(a^b,a&b)
 def R(c,a,b):q();o[35]+=2;return(a^b^l,a&b)if c else(a^b,a|b)
 def e(a,b):return(a^l)if b else a
 def K(a,b,c):o[0]+=1;q(2);return(l if a else 0)if a==b else e(c,1-b)
 def I(a,c,d):return s(s(b[b8|a&k],b[bt|c&k]),b[cm|d&k])
 def Q(a,c,d,e):o[c]+=1;o[d]+=1;o[e]+=1;b=a&-a;return ak(b),a^b
 def ac(b):o[30]+=1;o[31]+=1;o[29]+=1;a=b&-b;return ak(a)if a&A else 32+ak(a>>32),b^a
 def h(a,b):o[35]+=1;return a^b
 def s(a,b):o[35]+=1;return a&b
 def v(a,b):o[35]+=1;return a|b
 def V(a,b,e,f,c,g):d=h(a,b);return h(d,c),h(h(e,f),h(g,v(s(a,b),s(d,c))))
 def W(p,i,r,e,m,a,b,c):
  g=d=0;q(3)
  if a&1==0:
   o=p;n=h(i,r)
   if a>>1&1:f=n^l;k=s(e,m);d=k^l;b,c=j(b,c,k)
   else:f=n;d=v(e,m)
  else:
   o=p^l
   if a>>1&1:f=i;d=e^l;b,c=j(b,c,e)
   else:
    f=i^l
    if a>>2&1:g=2;a=a+8&31
    else:g=1
  return s(o^l,f^l),d,g,b,c,a
 def X(c,d,g,n,k,f,i,a,b):
  if f==0:o=h(d,k);m=(v if i else s)(g,n);return s(c,e(o,i)),*j(a,b,m)
  if f==1:return s(c,d^l),*j(a,b,g)
  return s(c,d),a,b
 def j(a,c,b):return h(a,b),h(c,s(a,b))
 def aj(a,c,f,b,d):
  q(2)
  if f:g=e(d,c);o[35]+=4;return a&b|(a^b)&g
  o[35]+=1;return(a|b)if c else a&b
 def w(b,c,g,a,i):
  q(2)
  if g:d=e(i,c);f=h(a,d);o[35]+=3;return(b^d)&f^d,f
  o[35]+=1;return b|a if c else b&a,e(a,c)
 def ap(a,d,c,b):
  q()
  if c:a=h(a,b)
  q();return e(a,d)
 def a6(a,b,c):o[35]+=2;return(a^b^l,a|b)if c else(a^b,a&b)
 def am(a7,K,bo,I):
  at=I&Y;bp=(bo&Y)+at;cf=bp&Y;c2=bp>>11&1;o[12]+=1;b2,ax,a8,a0,Z=[[0]*K for _ in B(5)];ad,au,av,bm=[-1,-1],[[],[]],[0,0],[0,0];C=(I>>11)+ai[0]&d;H=(I>>11)+ai[1]&d
  def ay(a):
   f=a&127
   if f&120==120:return 3
   g=a+8&d;h=a>>3&1;c=0
   for b in 0,1:e=g if(h^b)else a;i=e>>4&1^b;j=e>>5&1^b;k=e>>6&1^b;c+=13 if i else 7 if j else 1 if k else 0
   return 0 if c<=14 else 1 if c<=20 else 2
  for m in B(K):
   X=p|a7+m<<5;b2[m]=b[X|22];ax[m]=b[X|28];b9=b[X|29];r(4,1,5,1,36,3,12,2,11,2);a0[m]=0 if at+(b9>>16)<M else 1 if at+(b9&f)>=2048 else 2
   if a0[m]<2:
    y=a0[m]
    if not au[y]:
     av[y]=(I>>11)+ai[0]+y&d;bm[y]=(I>>11)+ai[1]+y&d;ad[y]=ay(av[y]);r(15,2,3,2,36,2,0,8)
     if t(8 if ad[y]<3 else 9):return
    Z[m]=ad[y]
    if t(10+Z[m]):return
    au[y]+=[m]
   else:
    ao=C&127;Z[m]=5 if ao in(119,127)else 4 if ao&120==120 else 3 if ao&7==7 else ay(C);o[0]+=8
    if t(14+Z[m]):return
  def bs(i,g):
   q();f=[];c=[]
   for a in B(K):j=p|a7+a<<5;h=b[j|i];f+=[[e(h,g&1)]+[0]*10];c+=[h if g&1 else 0]
   for d in B(1,11):
    k=g>>d&1;q()
    for a in B(K):f[a][d],c[a]=a6(b[p|a7+a<<5|i+d],c[a],k)
   return f,c
  cg,c3=bs(0,bo);bw,c1=bs(11,cf);q();a4=[None]*K;aa=[None]*K
  for m in B(K):
   b0=h(h(c1[m],b2[m]),c3[m])^e(0,c2^(a0[m]==1));a8[m]=b0;F=bw[m]+cg[m]+[b0];o[35]+=N(u.pg)
   for bx,by in u.pg:F+=[F[bx]^F[by]]
   a4[m]=[F[o_]for o_ in u.po];aa[m]=[[0]*4,(F[45],F[6],F[20],F[3],F[25],F[58],F[67],a4[m][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]
  def J(a,b,c):return h(h(a,b),c)
  def V(a):return[a>>j&1 for j in B(19)]
  def W(a,b,c):return e(a,c)if b is None else h(a,b)
  def bq(b,c,d,a):return(s(b^l,a^l)if c else s(b,a))if d==0 else v(b,a^l)if c else v(b^l,a)
  def bv(c,b,I,B,a,r,u,i,j,v,w,y,F,G,H,K,q):a=s(a,I);C=D(11,u,B);k=e(A(14,r),c);m=D(14,e(g[4],c),k);n=D(15,v,m);a=s(a,e(A(15,h(F,m)),c)^l);E,d=z(12,i,C);t,f=z(13,j,E);a=s(a,h(t,k)^l);o=D(16,w,n);a=s(a,A(16,J(G,d,n))^l);p=D(17,y,o);a=s(a,e(A(17,J(H,f,o)),c)^l);x[0][b]=s(s(a,e(A(18,h(p,K)),c)^l),h(q,d)^l);x[5][b]=i;x[6][b]=j;x[11][b]=d;x[12][b]=f
  def af(b):c=D(7,g[0],b);i,d=z(8,g[1],c);j,e=z(9,g[2],i);a,f=z(10,g[3],j);return a,d,e,f,s(bn,A(11,h(a5,a))^l)
  def G(c,a,b):return(v if c else s)(a,b)
  def bt(c):d=lambda ix,a,b:G(c[ix],a,b);return d,lambda ix,a,b:(d(ix,a,b),e(b,c[ix])),lambda ix,a:e(a,c[ix])
  def br(T,aj,ak,al,a4,ae,ag,B,a1):
   nonlocal D,z,A;D,z,A=bt(T)
   for b in 0,1:
    a6=e(0,b);p=e(g[5],T[7]^b);ah,u,H,v,ai=af(p);x[9][b]=u;x[10][b]=H;N=h(g[7],u);C=h(g[8],H);E=h(g[9],v);V=h(g[11],u);a8=h(g[13],u);P=h(U,s(L^l,u));ab=J(a2,u,H);a9=h(g[14],H);X=J(g[17],H,v);aa=h(g[19],v);ac=h(g[18],v);r=J(g[10],v,B)if a4 else h(g[10],v)^l
    for y in 0,1:
     f=b<<1|y;O=T[3]^y;t=aj[y];m=ak[y];n=al[y];o=I=K=0
     if a4:
      S=bq(r,O,b,B)
      if not O:q(3);d=G(t,N,S);c=G(m,C,d);F=h(G(n,E,c),p)^l;i,j,k=e(S,t),e(d,m),e(c,n)
      else:R=ag if y else ae;d,i=w(N,t,R>>4&1,S,B);c,j=w(C,m,R>>5&1,d,B);ad,k=w(E,n,R>>6&1,c,B);F=h(ad,p)^l
      x[7][f]=i;x[8][f]=j;x[13][f]=e(r,O^b)
     elif O==b:
      o=t^b;i=None;d=N if o else a6
      if a1:q(4)
      if o:c=G(m,C,d);j=e(d,m);a0=0
      else:I=m^b;j=None;c=C if I else a6;a0=1-I
      if a0:K=n^b;k=None;F=h(E,p)^l if K else e(p,1-b)
      else:F=h(G(n,E,c),p)^l;k=e(c,n)
      x[7][f]=e(0,o);x[8][f]=e(0,I)if j is None else j;x[13][f]=r^l
     else:
      if a1:q(4)
      d=G(t,N,r);c=G(m,C,d);F=h(G(n,E,c),p)^l;i,j,k=e(r,t),e(d,m),e(c,n);x[7][f]=i;x[8][f]=j;x[13][f]=r
     if i is not None:a7=h(i,k);_=h(V,a7);a5=h(X,a7);Z=h(P,s(L^l,i))
     else:_=W(e(V,o),k,K);a5=W(e(X,o),k,K);Z=h(P,L^l)if o else P
     Q=lambda a:W(a,i,o);M=lambda a:W(a,j,I);Y=lambda a:W(a,k,K);bv(b,f,ai,ah,F,_,Q(a8),M(a9),Y(aa),Q(g[15]),M(g[16]),Y(g[20]),M(ab),a5,M(ac),Q(a3),Z)
  def bu(v,k,u,q,t,e,f,i,d,m,n,o):c,j,p=(h(d,e),h(m,f),h(n,i))if o else(e,f,i);b=lambda a,r:h(a,r)if o else a;x[7][k]=c;x[8][k]=j;bv(v,k,u,q,t,b(h(g[11],c),n),h(g[13],c),h(g[14],j),h(g[19],p),b(g[15],d),b(g[16],m),b(g[20],n),J(a2,e,j),b(J(g[17],f,p),d),b(h(g[18],i),m),b(a3,d),h(U,s(L^l,c)))
  def az(F,E,G):
   nonlocal D,z,A
   if G:o[35]+=4
   for a in 0,1:
    q=V(E if a else F);D,z,A=bt(q);f=v if a==0 else s
    for b in 0,1:
     d=b<<1|a;j=e(g[5],q[7]^b);B,w,y,c,C=af(j);k=b==a
     if k:i=h(g[10],c)^l;m=f(h(g[7],w),i);n=f(h(g[8],y),m);p=h(f(h(g[9],c),n),j)^l;r,t,u=e(i,1-a),e(m,1-a),e(n,1-a);x[13][d]=i
     else:r=t=u=0;p=e(j,1-b);x[13][d]=h(g[10],c)
     bu(b,d,C,B,p,w,y,c,r,t,u,k)
  D=z=A=None
  for y in 0,1:
   b5=au[y]
   if not b5:continue
   bi,ab,bl=av[y],bm[y],ad[y];k=V(bi);o[0]+=2;q(30 if bl<3 else 26);O,Q,P=e(0,k[1]),e(0,k[2]),e(0,k[1]^k[2])
   for m in b5:
    g=a4[m];x=aa[m];bn=ax[m];x[2]=[O,O];x[3]=[Q,Q];x[4]=[P,P];L=e(a8[m],k[0]);U=h(s(L,e(g[22],k[0])),e(g[23],k[0]^k[1]));a5=e(g[6],k[0]);a2=e(g[12],k[0]);a3=e(g[21],k[0])
    if bl<3:br(k,(k[4],ab>>4&1),(k[5],ab>>5&1),(k[6],ab>>6&1),0,0,0,0,0)
    else:az(bi,ab,1)
  for m in B(K):
   if a0[m]!=2:continue
   X=p|a7+m<<5;g=a4[m];x=aa[m];bn=ax[m];aw=Z[m];a9,ba,bb,bc,bd=[b[X|23+i]for i in B(5)];aq=h(ba,bb)^l;c8=l,a9,ba,bb,s(aq,a9)^l,aq,l,bc,0,bd,s(bd^l,s(bc,aq)^l);ca=I&1;bh=I>>1&1;q(2);a1=(l if bh else a9)if ca else a9 if bh else 0
   for ae in B(2,11):ar=I>>ae&1;q();a1=(l if ar else a1)if ae==6 else(a1 if ar else 0)if ae==8 else G(ar,a1,c8[ae])
   E=a1;r(15,2,3,2,36,2);bf=h(g[22],E)
   def ag(b,f):q();a,d,i,j,k,c=(a8[m]^l,bf^l,g[23],g[6]^l,g[12]^l,g[21]^l)if b else(a8[m],bf,h(g[23],E),g[6],g[12],g[21]);o[0]+=1;q();return a,h(s(a,d),e(i,b^f)),j,k,c
   def ah(b,a,c,d):
    h=e(E,b)if c else e(0,b)
    if c:q();g=e(E,a)if d else e(0,a);f=e(E,b^a)if(c^d)else e(0,b^a)
    else:g,f=e(0,a),e(0,b^a)
    o[0]+=1;return h,g,f
   if aw<4:
    b6=aw==3;k=V(C);L,U,a5,a2,a3=ag(k[0],k[1]);q(13);O,Q,P=ah(k[1],k[2],k[0],k[0]&k[1]);x[2]=[O,O];x[3]=[Q,Q];x[4]=[P,P];b3=b4=0
    if b6:b3=C^C+1&d;b4=H^H+1&d;o[15]+=2;o[13]+=2;q(2)
    br(k,(k[4],H>>4&1),(k[5],H>>5&1),(k[6],H>>6&1),b6,b3,b4,E,1)
   elif aw==4:o[3]+=1;q(25);ak=C&1;al=C>>1&1;L,U,a5,a2,a3=ag(ak,al);O,Q,P=ah(al,C>>2&1,ak,ak&al);x[2]=[O,O];x[3]=[Q,Q];x[4]=[P,P];az(C,H,0)
   else:
    o[3]+=1;q();ce=C,H;c4=C^C+1&d,H^H+1&d;o[15]+=2;o[13]+=2
    for T in 0,1:
     k=V(ce[T]);S=V(c4[T]);L,U,a5,a2,a3=ag(k[0],k[1]);x[2][T],x[3][T],x[4][T]=ah(k[1],k[2],S[1],S[2]);D=lambda j,a,c:aj(a,k[j],S[j],c,E);z=lambda j,a,c:w(a,k[j],S[j],c,E);A=lambda j,a:ap(a,k[j],S[j],E);bz=A(7,g[5])
     for R in 0,1:
      be=R<<1|T;bg=e(0,R);b8=bz^bg;c5,bj,bk,ac,c9=af(b8);q(2)
      if not S[3]:an=e(h(g[10],ac),k[3]^R);b7=bg if k[3]==R else an
      else:b1=J(g[10],ac,E);an=e(b1,k[3]^R);b7=bq(b1,k[3],R,E)
      c6,cb=z(4,h(g[7],bj),b7);c7,cc=z(5,h(g[8],bk),c6);c0,cd=z(6,h(g[9],ac),c7);x[13][be]=an;bu(R,be,c9,c5,h(c0,b8)^l,bj,bk,ac,cb,cc,cd,1)
  return aa
 def an(q,r,l,e):
  o[12]+=2;o[0]+=180;p=q+r&Y;m=p+(l&Y);k=lambda z,n:[z>>g&1 for g in B(n)];b=k(m,11);a=k(p,11)+[0]*21;d=k(l,30);c=[0]*31;c[11]=m>>11&1;a[14]=e;a[25]=b[7]^e^a[10]
  for j in B(4):a[18+j]=b[j]^a[3+j]^a[7+j]
  c[18]=d[18]^b[0]^b[3]^b[7]^e^a[3]^a[4]^a[6]^a[7]
  def i(e,f):
   for b in B(e,f):c[b+1]=F(a[b],d[b],c[b])
  i(18,22)
  for j in B(3):a[15+j]=d[19+j]^b[1+j]^b[4+j]^b[8+j]^c[19+j]^a[4+j]^a[5+j]^a[7+j]^a[8+j]
  c[14]=d[14]^d[21]^b[10]^b[6]^c[21]^e^a[0]^a[7]^a[9];i(14,17);f=[d[j]^c[j]for j in(15,16,17,19,20,21)]
  for j in B(3):a[26+j]=f[j]^b[j]^b[4+j]^b[8+j]^a[1+j]^a[3+j];a[22+j]=a[26+j]^f[3+j]^b[1+j]^a[4+j]^a[5+j]^a[8+j];a[11+j]=a[22+j]^b[4+j]^a[7+j]
  a[29]=d[11]^f[0]^f[3]^b[1]^b[8]^c[11]^e^a[1]^a[4]^a[5]^a[8];i(22,24)
  for j in 0,1:a[30+j]=a[26+j]^a[27+j]^f[4+j]^d[23+j]^c[23+j]^b[2+j]^a[5+j]^a[6+j]
  h=0
  for g in B(32):h|=a[g]<<g
  assert P(h)-h&a0==l;return h
 def Z(a,b):a=a>>128 if b&8 else a;a=a>>64 if b&4 else a;a=a>>32 if b&2 else a;return(a>>16 if b&1 else a)&f
 def a8(d,c):
  a=[d>>o&31 for o in B(0,250,10)]
  for b in B(5):a=[a[i+1]if(c>>b&1)and i+1<N(a)else a[i]for i in B(0,N(a),2)]
  return a[0]
 o[34]+=26+1;o[33]+=26+1;q(26+3);c=0
 def a5(a2,Q,s,w,ak,K,W,ay):
  r(0,29,4,1,24,24,28,19);N=u.s_[W];M=u.b_[W];ab=am(N,M,w,K)
  if ab is None:return 1
  for V in B(M):
   at=N+V;d=ab[V];b6,b7,be,b3,b2,b4,b5,b1=d[1]
   for e in B(4):
    i=e&1;p=e>>1;b0=d[0][e]
    for a6 in B(4):
     aa=a6<<6;j=b0>>aa&T;C()
     if not j:continue
     if t(20):return 1
     o[29]+=22;c=lambda z:z>>aa&T;ag,I,aj=c(d[2][i]),c(d[3][i]),c(d[4][i]);av=c(b1)^c(d[7][e])^c(d[9][p])^c(d[11][e]);X=c(b3)^c(b2)^c(b4)^c(b5)^c(d[8][e])^c(d[10][p])^c(d[12][e]);aw=(c(d[5][e])^c(b6)^ag)&av^X^aj;ax=(c(d[6][e])^c(b7)^c(be)^I)&X^c(d[13][e])^I;j&=~(aw|ax)&T;C()
     while j:
      au,j=ac(j)
      if t(21):return 1
      a4=a6<<6|au;a8=Z(b[m|at<<4|a4>>4],a4&15);r(36,1,32,1,26,1,9,1);ar=a8&Y;a3=a8>>11;ao=K+(ai[i]<<11|u.n_[a3])&a0;o[0]+=68;o[23]+=1;x=an(ar,w,ao,p);aq=P(x)-x-ak&A;y=-aq-_&A;az=y>>30;h=x-w&A;ap=y-h&A;r(28,7,24,6,25,1,36,1)
      if not al(ap):C();continue
      S=(i<<6|i<<5)+(a3<<2|az);a7=Z(b[H|S>>4],S&15);l=a7>>9;U=a7&255;r(36,1,32,1,26,1,9,1)
      if t(23 if l>8 else 22):return 1
      bb=b[g|U];bc=b[g|U+1&255]if l>8 else 0;r(4,4+(l>8),36,1)
      for R in B(l):
       q();f=(bb if R<8 else bc)>>((R&7)<<5)&A;k=f+a9&A;b8=ah-F(L[1],L[0],f)&A;n=h+b8&A;r(28,4,24,11,25,1,0,1,36,2)
       if(n^k)&a1 or F(L[0],f,h)-E(O[0],k,n)&A!=ay:continue
       if t(24):return 1
       ae=s+(L[1]-G(L[0])-F(L[0],f,h))&A;ad=Q+(L[0]-G(f)-F(f,h,s))&A;bd=O[0]-L[0]-ad-D(k)-E(k,n,ae)-J[8]&A;r(28,13,24,19,25,1,36,1)
       if not ba(bd):continue
       if t(25):return 1
       r(28,420,24,596,25,35,0,14,36,28,37,2);v,af=co(a2,Q,s,h,f)
       if v==1:a.gt1+=1
       elif v==2:a.gt2+=1
       else:a.vf+=1
       if v and b9(a2,af):a.cf=1
       return 1
      C()
  return 0
 def ab(bx):
  nonlocal c;q();o[12]+=1;o[11]+=1;bs=[bx&A,z&A,z>>32&A,970735620,*U,z>>64&A]+[0]*7;an=ae(b4,bs);o[37]+=1;a5,ad,cs,ce,a6,au,cr,ct=an;c3,b2,br,k=ca(an);N=ce-c3&A;by=b2+bq-9246132&A;bw=br+9246132-bq&A;c0=a5^ad;bz=a5&ad;c2=a6^au;p=(k>>15)-65528&x;w=p+(N>>15)&x;r(24,14,28,15,15,2,11,3,36,3);bl=(k&7)-7;M=bl&7;bo=1 if bl<0 else 0;a=[0]*15;av=k>>3&1;r(28,13,24,10,0,4,36,2);a[3]=e(i[0],av^bo);H=(0 if av else i[0])if bo==0 else i[0]if av else l
  for b in B(4,9):a[b],H=R(k>>b&1,i[b-3],H)
  bp=H;ay=(k>>9&15)-7;bg=ay-1;bt=1 if ay<0 else 0;bu=1 if bg<0 else 0
  for b in B(9,13):a[b]=K(ay>>b-9&1,bg>>b-9&1,bp)
  H=K(bt,bu,bp);a[13],H=R(k>>13&1,i[6],H);a[14],G=R(k>>14&1,i[7],H);ap=M+(N&7);c1=ap&7;I=[0]*15;aj=N>>3&1;q(2);I[3]=e(a[3],aj^(ap>=8));ao=(a[3]if aj else 0)if ap<8 else l if aj else a[3]
  for b in B(4,15):I[b],ao=ag(a[b],ao,N>>b&1)
  aw=ao;b9=h(G,aw);ai=h(a[3],a[14]);_=h(a[4],G);az=h(a[5],G);b0=h(a[6],G);a8=h(I[10],b9);D=[h(I[b+6],I[b+11])for b in B(4)];bj=h(a[13],D[0]);bk=h(ai,D[1]);b1=h(_,D[2]);P=bq+b2+1+(F(M,a5,ad)&7)+(E(c1,a6,au)&7)+(~M&7)&31;aa=a[3]^l;O=a[4]^l
  for v,bn,cl,cm in(3,8,a[3],I[3]),(4,16,a[4],I[4]):
   for a2,al,bi in(a5>>v&1,ad>>v&1,cl),(a6>>v&1,au>>v&1,e(cm,1-(a6>>v&1))):
    q(2)
    if a2==al:P=P+bn&31 if a2 else P
    elif bn==8:aa,O=j(aa,O,bi)
    else:O=h(O,bi)
  if p&127>=8 and 8<=w&y<=1022:
   o[0]+=4;q(8);S,T,ar,ac,Y=(M>>2^p>>7)&1,p>>8&1,w>>10&1,w>>11&1,w>>12&1;at,am,ax,c4,c5,g=W(e(bj,S^ar),e(bk,T^ac),e(a[13],S),e(ai,T),e(D[1],ac),P^(w>>14&1)<<4,aa,O);o[0]+=3;q(4);J=(p>>9^1-(p-1&1))&1;cf,cq,ck=(e(_,J),e(_,1-J)),(e(b1,J^Y),e(b1,1-(J^Y))),(e(a8,w&1),e(a8,1-(w&1)));ci,cj=e(D[2],Y),e(D[3],w>>13&1);cb=g>>2&1;bc,b7,b8=[],[],[]
   for L in 0,1:c8,a2,al=X(at,cq[L],cf[L],ci,am,ax,cb,c4,c5);bc+=[c8];b7+=[a2];b8+=[al]
   be=g>>3&1;cc=(g>>4^be)&1;ba,bb,cd,Z=p>>10&1,p>>11&1,p&127,[0]*8
   for a4 in B(4):L=a4&1;a0=cd-a4;bh=a0-1;r(4,1,0,3,36,4);cg=e(a[5],(a0>>1^ba)&1)if(a0&1)else e(az,(ba^1-(bh>>1&1))&1);ch,af=(a[6],(a0>>2^bb)&1)if(a0&3)else(b0,(bb^1-(bh>>2&1))&1);C,ah=V(cg,cj,ch,ck[L],b7[L],b8[L]);ah=e(ah,cc^af);bd=s(bc[L],e(C,1-be));Z[a4]=s(bd,ah);Z[a4+4]=s(bd,ah^l)
  else:
   if t(0):return
   Z=[]
   for bv in B(8):
    r(36,3,4,1,5,1,15,5,13,6,0,2,3,2);d=(k>>15)-(65528|bv)&x;u=d-1&x;bm=not(d^u)&2;ak=not(d^u)&4;a3=d&127!=0;f=d+(N>>15)&x;b3=f+1&x;b5=f-1&x;a9=not(b3^f|b5^f)&31744;af=bf=0;S=(M>>2^d>>7)&1;T=d>>8&1;J=(d>>9^1-(u&1))&1;ar=f>>10&1;ac=f>>11&1;Y=f>>12&1
    if a3 and a9:q(14);o[0]+=3
    else:q(2+(8 if a3 else 6)+(5 if a9 else 0))
    if a3:m=e(a[13],S),e(ai,T),e(_,J),e(a[5],(d>>1^d>>10)&1)if bm else e(az,(d>>10^1-(u>>1&1))&1),a[6]if ak else b0;af=(((d>>2 if ak else 1-(u>>2&1))^d>>11)&1)<<4
    else:Q=[K(d>>b+7&1,u>>b+7&1,G)for b in B(5)];m=e(h(a[13],Q[0]),M>>2&1),h(ai,Q[1]),h(e(_,1-(u&1)),Q[2]),h(e(a[5],d>>1&1)if bm else e(az,1-(u>>1&1)),Q[3]),h(e(a[6],d>>2&1)if ak else e(b0,1-(u>>2&1)),Q[4])
    if a9:n=[e(D[b],f>>10+b&1)for b in B(4)]+[e(a8,f&1)];bf=(f>>14&1)<<4
    else:
     c7,c6=s(G^l,aw),s(G,aw^l);n=[]
     for b in B(5):v=b+10;aq=(b3^f)>>v&1;b6=(b5^f)>>v&1;q(3);n+=[h(D[b]if b<4 else e(a8,f&1),e(0 if not(aq|b6)else b9 if aq&b6 else c7 if aq else c6,f>>v&1))]
     q()
    cn,co,cp=(e(bj,S^ar),e(bk,T^ac),e(b1,J^Y))if a3 and a9 else(h(m[0],n[0]),h(m[1],n[1]),h(m[2],n[2]));g=P^af^bf;C,a1=V(m[3],n[3],m[4],n[4],aa,O);at,am,ax,C,a1,g=W(cn,co,m[0],m[1],n[1],g,C,a1);c9,C,a1=X(at,cp,m[2],n[2],am,ax,g>>2&1,C,a1);q(2)
    if g>>3&1:C^=l;g^=16
    Z+=[s(c9,s(C^l,e(a1,g>>4&1)))]
  a7(an,Z,k,N,by,bw,c0,bz,c2)
 def a7(N,ap,ab,al,ag,af,ai,ah,am):
  s,T,X,at,aj,U,ac,ac=N
  for M in B(8):
   r(4,1,5,1,36,1);ao=ap[M]
   for V in B(8):
    x=ao>>(V<<5)&A;a3()
    while x:
     ae,x=Q(x,27,28,24);W=V<<5|ae;aa=bi|(W&63)<<3|W>>6<<13|M<<15;a=ab-aa&A;O=a+al&A;i=ag+G(a)+(a&ai|ah)+D(O)+(O&am^U)-a&A;p=i>>5&b2;S=i>>26&15;r(24,8,28,7,14,1,36,1);l=0
     if p>=67:
      a2=p>>8&k;e=p&255;a4=av(p,S,8);a6=av(p,S,7);r(5,1,36,1)
      if t(1 if e>=67 else 2):return
      h=I(a2,a4,a6);o[1]+=132;ad=0 if e>=67 else I(a2-1,a4-1,a6-1);r(12,2 if e>=67 else 5,0,1 if e>=67 else 0,36,4 if e>=67 else 3);g,aq=e>>4,e&15
      if e>=67:
       d=h<<67
       if g&8:d>>=128
      else:d=(h<<256|ad)>>189
      if g&4:d>>=64
      if g&2:d>>=32
      if g&1:d>>=16
      for m,ar in d4:d=(d>>m if aq&m else d)&ar
      l=0
      for c in B(16):l|=(d>>67-n[c]&1)<<c
     else:
      if t(3):return
      for c in B(16):
       j=(i>>5)-n[c]&0x7FFFFFF;f=j&b2;g=j>>21&15;h=I(f>>8,av(f,g,8),av(f,g,7));r(20,1,12,2,1,255)
       for m in 128,64,32,16,8,4,2,1:h=(h>>m if f&m else h)&(1<<m)-1
       l|=h<<c
     r(8,1,36,1)
     while l:
      c,l=Q(l,10,12,7)
      if t(4):return
      j=(i>>5)-n[c]&0x7FFFFFF;f=j&b2;K=j>>21&15;C=(j&33554431)<<5;Z=f>>14^(K<<2)+K;z=(Z>>5)+(Z&31);ax=1+(z-31 if z>=31 else z);r(0,263,20,1,2,2,4,4,5,1,6,1,17,1,36,1);a1=b[f&b3];v=0;Y=5
      for au in B(25):
       if a1>>Y&31==ax:v|=1<<au
       Y+=10
      while v:
       aw,v=Q(v,18,19,16)
       if t(5):return
       w=rec_u5_bp(u,C,a8(a1,aw));H=P(w)-w&A;r(1,120,0,215,24,2,28,1,22,1,36,1)
       if H&a0!=C:r(17,1,36,1);continue
       if t(6):return
       y=(i-H&A)>>30;r(28,1,0,1,36,1)
       if(y^y>>1)&1:r(17,1,36,1);continue
       if t(7):return
       an=y<<30|9240596|(173+n[c]&255)<<5;q=i+a+w+af&A;ak=at+a-G(s)-F(s,T,X)&A;R=X+q-G(a)-F(a,s,T)&A;a9=-G(q)-F(q,a,s)-U-D(R)-E(R,ak,aj)-J[2]&A;L=c7-w-a9&A
       if a5(N,a,q,a9,L,L-_&a0,c,an):return
       r(17,1,36,1)
      r(8,1,36,1)
     a3()
 for af in B(ao):
  if c:break
  ab(af)
  if not c:
   q()
   if not a.ok:a.ca+=1;c=1
 r(34,26,0,128,9,128,11,128,12,128,35,128,36,24);return a
def ca(k):d,l,i,n,e,m,g,j=k;f=G(d)+F(d,l,i)&A;h=-f-j-D(e)-E(e,m,g)-J[0]&A;b=g+J[1]&A;c=ck-d3-cl-h+b&A;a=b-c&A;return f,c,a,cl-a&A
def c1(s=8,t=8,w=0):
 c,d,h=[],[],[]
 for i in B(20):
  b=1 if i<8 else 2
  if(b==1 and N(c)>=s)or b==2 and N(d)>=t:continue
  v,f,m,n,o=ac("<2H3I",d2,i*16);j,q=divmod(v,24576);u=cn(j);e=[q,j,0,970735620,*u]+[0]*8;g=ae(b4,e);k,k,k,p=ca(g);l=p-(bi|(f&63)<<3|f>>6<<13)&A;r,a=co(g,l,m,n,o);assert r==b;(c if b==1 else d).append((a[8],a[9],a[10],a[11]))
  if w:h+=[(b,e,a,ar(a))]
 return c,d,h
def w(b,e):c=e^b;a=e&n;d=c>>1;return(-1,0)if(c&1)or(a^n)&(d^b)else(a,d&a)
def cr(ss_,e1,bs,cx,cy,cz,cf,cg):
 M=[a-b&A for a,b in zip(a3,R)];d0,d1=bb(a2,M);d2,d6=bb(a2,a3);at,au=0xCC19E60C,0xF9983C0F
 def b2(b,d,e):
  c=[];a=0
  while 1:
   if l(a,d)==e:c+=[a]
   a=a-b&b
   if not a:return c
 bw,bx=b2(at,ag,cj),b2(au,b5,b6);dm,dn,dp,dq=N(bw),N(bx),~at&A,~au&A
 def bm(d,e,c,b):a,f=w(b,c);return a>=0 and not(f^e)&a&d
 k=[0]*24
 for j in B(4):
  for dt,p in(0,d0),(2,d1),(4,d2),(6,d6):X(k,dt,j,p[16+j])
 for j in B(16):X(k,8,j,M[j]);X(k,12,j,a3[j])
 s(k,16,K[227]);s(k,17,K[228]);bv={m:[0,0,0.0,0]for m in bs};a0=0,0,0
 for si,(ao,c3,c4,dc,dd)in V(a7):
  a5=lambda x,m:(x&n,(m^x)>>1&(x&n));aq=((*a5(ao,3<<30),ao),)+(a0,)*5;ar=a8[:3],a8[3:6],(*a5(c3,bh),c3),a0,(*a5(c4,3<<30),c4),(dc,dd,0);O=256 if si==0 else 16;d3=ao==a1;by=ab(ss_+"|c"+str(si));bz=by.getrandbits;y=[k[:]for _ in B(O)];bn=0.0;bl=0
  for c in B(18,24):
   al=(256,768,768,32,128,16)[c-18];f=[];Y=0.0;h=c<23;a4,ae,ad=ar[c-18];d7,d9,cu=aq[c-18];L=c-12;d4,d8,d5=aq[c-17]if h else a0;dg,di,dh=ar[c-17]if h else a0;c8=D(ad)
   for pi,st in V(y):
    e=lambda b,i:Q(st,b,i);dk,_,bj,ap,H,_=az(st,c)
    if c>18 and(H or ap or c<22 and e(12,c-5)-e(8,c-5)+R[c-14]+P(e(12,c-13))-P(e(8,c-13))&A):continue
    I,ac=w(bj,ad)
    if I<0 or(ac^ae)&I&a4:continue
    if c==18:db,b4=e(2,5),e(0,5);af=a4|524320|I;ah=ae|db&524320|ac;dv,dx=w(ap,cu);ba=a1 if d3 else 0;dw=d7|dv|83952640|ba;dy=d9|dx|b4&(83951616|ba)|(b4>>21&1)<<10
    else:af,ah=a4|I,ae|ac
    bp=~af&A;Z=2.0**-af.bit_count();aa=ay(st,c+1)if h else 0
    if c>18 and h and aa:continue
    ct=e(6,L-3)-e(2,L-3)+aa&A if h else 0;av,aw,b3,c0,cw,ax,da,c1=(e(q,L-j)for q in(4,0,6,2)for j in(1,2));ca,cc,c9,cb,dr,ds=cw^ax,da^c1,av^aw,b3^c0,av&aw,b3&c0
    if h:
     for _ in B(al):
      u=bz(32)&bp|ah;d=u+dk&A
      if c==18:
       if d&dw!=dy or not(d>>7^d>>19)&(d>>9^d>>18)&1:continue
       p=u+bj&A;q=d+ap&A;bg=D(p)-D(u)+G(q)-G(d)
      else:p=u^ad;q=d;c6=(u>>6^u<<26^u>>11^u<<21^u>>25^u<<7)&A;bg=(c6^c8)-c6
      if ct+bg+(ax^p&ca)-(c1^u&cc)+(dr^q&c9)-(ds^d&cb)&A:continue
      du,_,be,dz=bo(st,L+1,d,u,q,p,aa)
      if bm(d4,d8,d5,be+dz-du&A)and bm(dg,di,dh,be):f+=[(pi,u,Z)];Y+=Z
    else:
     for _ in B(al):f+=[(pi,bz(32)&bp|ah,Z)];Y+=Z
   if not f:bl=1;break
   bn+=math.log2(Y/(O*al));am=[]
   def b0(b,d):a=y[b][:];s(a,c,d);return a
   if h:
    c5=Y/O;ck=by.random()*c5;bf=0.0;j=0
    for dl in B(O):
     ch=ck+dl*c5
     while bf+f[j][2]<ch and j+1<N(f):bf+=f[j][2];j+=1
     am+=[b0(f[j][0],f[j][1])]
   else:am=[b0(pi,u)for pi,u,_ in f]
   y=am
  if bl:continue
  cs=[(st,zk)for st in y if(zk:=cd(st))]
  for md_ in bs:
   br=ab(f"{ss_}|c{si}|m{md_}");o=br.getrandbits;bq=br.random;T=bv[md_];T[3]+=1;ai=0;bt=8 if md_==1 else 12 if md_==5 else 32
   for st,(z,e0,cv)in cs:
    for ci in B(bt):
     if md_ in(1,5):E,r,t,v=(cy if md_==1 else cz)[ci]
     else:
      E=bw[b1(bq()*dm)]|o(32)&dp;t,v=(M[10],M[11])if md_==3 else cf[o(4)]if md_<4 else cg[o(4)]
      if md_ in(2,6):
       b8=o(11);H,_,dj,_=cx;do=o(19)
       for bd in B(19):H^=dj[bd]if do>>bd&1 else 0
       r=(bi|(b8&63)<<3|b8>>6<<13)-H&A
      else:r=bx[b1(bq()*dn)]|o(32)&dq
     bu=ce(z,e0,cv,E,r,t,v)
     if not bu:continue
     cl,cm,cn,co,cp,cq,b7,a9,de,df,c7=bu;aj=U(st,8,24)+[cl,cn,cp]+[0]*12;ak=U(st,12,24)+[cm,co,cq]+[0]*12;aj[8:12]=E,r,t,v;ak[8:12]=E+ag&A,r+b5&A,t+bk&A,v+a6&A;W=[c7+G(a9)+F(a9,b7,z[0])&A,a9,b7,z[0],z[1]+c7&A,df,de,z[4]];an=W[:]
     for g in B(27,39):
      for C in aj,ak:C[g]=S(C[g-2])+C[g-7]+P(C[g-15])+C[g-16]&A
      W=bc(W,J[g],aj[g]);an=bc(an,J[g],ak[g])
     if W==an:ai+=1;x=st[:];c2(x,E,r,t,v);T[1]+=not b9(U(x,16,4)[::-1]+U(x,19,4)[::-1],U(x,8,16))
   T[0]+=ai;T[2]+=ai/(N(y)*bt)*2.0**bn
 return bv
def b(c,a):return c[a if 0<=a<r else 0]
def h(b,a,c):
 if 0<=a<r:b[a]=c&aa
def am(f,d,c,a,e):return b(f,d+(c>>8-a))>>((c&(1<<8-a)-1)<<a)&e
def an(e,i,c,j,a,d):g=i+(c>>8-a);f=(c&(1<<8-a)-1)<<a;h(e,g,b(e,g)&~(d<<f)|(j&d)<<f)
def o(c,a,b):return am(c,a,b,4,f)
def z(c,a,b,d):an(c,a,b,d,4,f)
def Q(c,a,b):return am(c,a,b,5,A)
def X(c,a,b,d):an(c,a,b,d,5,A)
def bv(c,a,b):return am(c,a,b,6,T)
def bw(c,a,b,d):an(c,a,b,d,6,T)
def ao(c,a,b):return am(c,a,b,7,bz)
def bd(c,a,b,d):an(c,a,b,d,7,bz)
def U(b,a,c):return[Q(b,a,i)for i in B(c)]
def Z(b,a,c=0):return Q(b,a,c),Q(b,a,c+1),Q(b,a,c+2),Q(b,a,c+3)
def _comp39_sram(l,m,t,b,u):
 o,x,c,q,o,o=e(l)
 for a in B(16):q(b,a,c(t,a))
 for a in B(16,39):q(b,a,c(b,a-16)+P(c(b,a-15))+c(b,a-7)+S(c(b,a-2))&A)
 d,g,h,n=Z(l,m);f,i,j,k=Z(l,m,4)
 for r in B(39):s=k+D(f)+E(f,i,j)+J[r]+c(b,r)&A;v=G(d)+F(d,g,h)&A;k,j,i,f,n,h,g,d=j,i,f,n+s&A,h,g,d,s+v&A
 p=0;a=0
 for w in d,g,h,n,f,i,j,k:p|=(w+c(m,a)&A)<<(a<<5);a+=1
 x(u,p)
def bn(m,n,o,q,d,b,i,p):
 h,h,c,g,h,h=e(m)
 for f in B(4):g(d,i+f,c(n,f));g(b,i+f,c(o,f))
 a=i+3
 while a>=4:l=c(d,a-1);j=c(b,a)-c(d,a)+G(l)+F(l,c(d,a-2),c(d,a-3))&A;g(d,a-4,j);k=c(b,a-1);g(b,a-4,c(b,a)-j-D(k)-E(k,c(b,a-2),c(b,a-3))-J[a-4+p]-c(q,a-4)&A);a-=1
aw=2,9,15,3,10,16;ax=13,26,19,14,27,20;cb=7,7,7,6,6,6;cs=256,1536,1536,32,128,16
def be(a):
 b=0
 while a>>32:b+=32;a>>=32
 return b+ak(a)
def cp(c):
 b=0
 for a in 16,8,4,2,1:
  if c>>a:b+=a;c>>=a
 return b
def i(g):f=b(g,31);c=f&T;d=f>>64&T;e=f>>128&T;a=f>>192&T;j=c+a&T;k=d<<17&T;e^=c;a^=d;d^=e;c^=a;e^=k;a=(a<<45|a>>19)&T;h(g,31,c|d<<64|e<<128|a<<192);return j>>32&A
def e(c):return lambda w:c[w if 0<=w<r else 0],lambda a,v:h(c,a,v),lambda b,i:c[w if 0<=(w:=b+(i>>3))<r else 0]>>((i&7)<<5)&A,lambda b,i,v:X(c,b,i,v),lambda b,i:c[w if 0<=(w:=b+(i>>2))<r else 0]>>((i&3)<<6)&T,lambda b,i,v:bw(c,b,i,v)
def bo(n,a,g,j,d,f,o):c=lambda b,i:Q(n,b,i);h=c(0,a-4);p=c(2,a-4);e=c(4,a-4);m=c(6,a-4);k=h+p+D(j)+E(j,c(2,a-2),c(2,a-3))&A;l=e+m+D(f)+E(f,c(6,a-2),c(6,a-3))&A;return-h+G(g)+F(g,c(0,a-2),c(0,a-3))&A,k,l-k+o&A,-e+G(d)+F(d,c(4,a-2),c(4,a-3))&A
def ay(d,a):c=lambda b,i:Q(d,b,i);return S(c(12,a-2))-S(c(8,a-2))+(c(12,a-7)-c(8,a-7))+R[a-16]+(P(c(12,a-15))-P(c(8,a-15)))&A
def az(d,e):c=lambda b,i:Q(d,b,i);a=e-12;g=ay(d,e);h,k,f,j=bo(d,a,c(0,a-1),c(2,a-1),c(4,a-1),c(6,a-1),g);return h,k+J[e]&A,f,f+j-h&A,g,j
def s(g,d,e):c=lambda b,i,v:X(g,b,i,v);j,l,m,o,n,k=az(g,d);a=d-12;c(2,a,e);h=e-l&A;c(8,d,h);c(0,a,e+j&A);f=e+m&A;c(6,a,f);c(12,d,h+n&A);c(4,a,f+k&A)
def cc(b,c,d,e,a,f):return f-c-D(a)-E(a,e,d)-J[11]&A,a-b&A
def by(a):
 b=0
 while a:a&=a-1;b+=1
 return b
def cd(e):a=lambda b,i:Q(e,b,i);c=*Z(e,0,8)[::-1],*Z(e,2,8)[::-1];d=*Z(e,4,8)[::-1],*Z(e,6,8)[::-1];f=S(a(8,22))+a(8,17)&A;g=S(a(12,22))+a(12,17)&A;m=S(a(8,23))+a(8,18)&A;n=S(a(12,23))+a(12,18)&A;k=c[7]+D(c[4])+E(c[4],c[5],c[6])+J[24]&A;l=d[7]+D(d[4])+E(d[4],d[5],d[6])+J[24]&A;h=G(c[0])+F(c[0],c[1],c[2])&A;j=G(d[0])+F(d[0],d[1],d[2])&A;return 0 if(l+g+j+b6+ag-k-f-h&A)else(c,d,(f,g,m,n,a(8,19),a(12,19),k,l,h,j))
def c2(a,f,g,c,d):
 for e,h in V((f,g,c,d)):X(a,8,8+e,h)
 for b in B(23,15,-1):X(a,8,b-16,Q(a,8,b)-S(Q(a,8,b-2))-Q(a,8,b-7)-P(Q(a,8,b-15))&A)
 bn(a,0,2,8,16,19,16,0)
def ce(a0,a1,y,t,h,e,k):
 B,I,L,N,l,o,Q,z=a0;C,K,M,O,m,p,R,z=a1;T,U,V,W,X,Y,a2,a3,Z,_=y;s=P(h);i=T+s+t&A;j=U+(s+b6&A)+(t+ag&A)&A;a=a2+i&A;c=a3+j&A;b=a+Z&A
 if b!=c+_&A:return 0
 d=N+a&A;f=O+c&A;r=P(e);u=V+r+h&A;v=W+(r+c6&A)+(h+b5&A)&A;a=Q+D(d)+E(d,l,o)+J[25]+u&A;c=R+D(f)+E(f,m,p)+J[25]+v&A;q=F(b,B,I)
 if a+q&A!=c+F(b,C,K)&A:return 0
 H=a+G(b)+q&A;g=L+a&A;n=M+c&A;w=S(i)+X+P(k)+e&A;x=S(j)+Y+P(k+a6&A)+(e+bk&A)&A;a=o+D(g)+E(g,d,l)+J[26]+w&A
 if a!=p+D(n)+E(n,f,m)+J[26]+x&A:return 0
 return i,j,u,v,w,x,b,H,d,g,a
def bx(f,w,x,o,m,p,n):
 l,l,c,q,l,l=e(f);bn(f,0,2,w,o,m,4,12);bn(f,4,6,x,p,n,4,12);i,g,s,y=Z(f,m);j,h,u,z=Z(f,n)
 if(i>>30&1)or j!=i^a1 or h!=g-D(i)+D(j)+R[9]&A or by(g^h)!=8:return-1,0
 v=u-s-(D(h)-D(g))-R[10]&A;k=(g^h)&A;d=0
 while 1:
  if E(h,j,d)-E(g,i,d)&A==v:
   for b,t in(o,m),(p,n):
    for a in B(3,-1,-1):q(b,a+4,c(b,a))
    for a in B(3,-1,-1):r=c(b,a+3);q(b,a,c(t,a)-c(b,a+4)+G(r)+F(r,c(b,a+2),c(b,a+1))&A)
   return d,k
  d=d-k&k
  if not d:return-1,0
def cf(d):
 b,b,c,f,b,b=e(d)
 for a in B(16):
  if a<8:f(8,a,0);f(12,a,0)
  else:f(12,a,c(8,a)+R[a]&A)
 if l(c(8,12),R[12])!=-a6&A:return 0
 for a in B(4):f(10,a,c(8,12+a));f(14,a,c(12,12+a))
 r,b=bx(d,10,14,16,18,20,22)
 if r<0:return 0
 g,m=c(16,4),c(20,4);o,p,h,q=Z(d,18);t,u,i,v=Z(d,22)
 if c(16,6)!=c(20,6)or c(16,7)!=c(20,7)or(g>>30&1)or m!=g^a1 or v-q&A!=D(i)-D(h)+E(i,u,t)-E(h,p,o)+R[11]&A:return 0
 for j in B(4):
  if c(16,j)!=c(20,j):return 0
 s(d,16,c(C+1,6));s(d,17,c(C+1,7))
 if c(4,4)-c(0,4)&A!=bh or c(6,4)-c(2,4)&A!=256 or c(4,5)!=c(0,5)or c(6,5)-c(2,5)&A!=c5:return 0
 b,b,n,k,b,b=az(d,18);return 1 if n==0 and k==3<<30 else 0
def j(b):a=ap[b+10];c=a&n;return c,(a^ap[b])>>1&c,a
def a5(h,j):
 a=1
 for c in B(32):
  i=j>>c&1;f=h>>c&1;d=0
  for b in 0,1:
   if not a>>b&1:continue
   for g in(-1,0,1)if f else(0,):
    e=g-b
    if e&1==i:d|=1<<(1 if e<0 else 0)
  a=d
  if not a:return 0
 return 1
def ct(D,E,q,s,n,K,I,e):
 F,L,N=j(q)if e==3 else j(n)if n>=0 else(1<<28|256,ap[46],0)if n==-2 else(0,0,0);G,M,O=j(s)if e==3 else(0,0,0);k=1;C=0
 for c in B(32):
  a=lambda z:z>>c&1;f,g,l,m,J,y,x,H=a(D),a(E),a(q),a(s),a(K),a(F),a(G),a(I);p=A=0
  for b in 0,1:
   if not k>>b&1:continue
   for u in 0,1:
    if y and u:break
    d=a(L)if y else H^u;i=d^a(N)
    for v in(0,1)if e==3 else(0,):
     if e==3:
      if x and v:break
      r=a(M)if x else v;h=(i if g else r^a(O))-(d if f else r)-b
     elif e==0:h=(g&m|i&(g^m))-(f&l|d&(f^l))-b
     elif e==1:h=(m if g else i)-(l if f else d)-b
     else:h=(g if i else m)-(f if d else l)-b
     if h&1==J:
      o=1 if h<0 else 0
      if not p>>o&1:p|=1<<o;A|=(b<<1|d)<<(o<<1)
  k=p;C|=A<<(c<<2)
  if not k:return-1
 b=0 if(k&1)else 1;t=0;c=31
 while c>=0:w=C>>(c<<2)+(b<<1)&3;t|=(w&1)<<c;b=w>>1;c-=1
 return t
def cq(a,c,q,f,r):
 l=f&n;s=(f^q)>>1&l;j=G(f);m=j&n;t=(j^r)>>1&m
 for b in B(32):a[c+b]=0
 def k(b,h):
  while b:
   d=cp(b);e=a[c+d]
   if e:b^=e>>1;h^=e&1
   else:
    f=b<<1|h
    for g in B(32):
     if a[c+g]>>d+1&1:a[c+g]^=f
    a[c+d]=f;return
 for b in B(32):
  if l>>b&1:k(1<<b,s>>b&1)
  if m>>b&1:k(1<<(b+2&31)|1<<(b+13&31)|1<<(b+22&31),t>>b&1)
 o=e=0
 for d in B(32):
  h=a[c+d]
  if h:o|=(h&1)<<d
  else:
   i=1<<d
   for p in B(32):
    g=a[c+p]
    if g and g>>d+1&1:i|=1<<p
   a[c+34+e]=i;e+=1
 a[c+32]=o;a[c+33]=e
def bf(a,b):
 d=a[b+32];e=a[b+33];f=i(a)
 for c in B(e):
  if f>>c&1:d^=a[b+34+c]
 return d
def stage0_core_sram(o,am,al=1<<36,af=1<<60):
 H=a4=ab=N=0;h(o,31,am&aa|1);s,s,s,K,s,s=e(o);g=ap
 def p(a):
  nonlocal H,N
  if N or H+a>af:N=1;return 1
  H+=a;return 0
 def k(g,a,b,c,d,h,e=1,f=1):return-1 if p(bj)else ct(g,a,b,c,d,h,i(o)if f else 0,e)
 m=lambda f,x,d:f(x^d)-f(x)&A;T=lambda a,b,c,x,y,z:F(a^x,b^y,c^z)-F(a,b,c)&A;L=lambda a,b,c,d:a-G(b)-F(b,c,d)&A;W=lambda t,a,b,c,d,r:t-D(a)-E(a,b,c)-J[r]-d&A
 if p(M):return 0,0,H
 for Y in 1,2,4:
  if p(aq):return 0,0,H
  cq(o,200+(Y<<6),g[4+Y],g[14+Y],g[40+Y])
 aj,ao,_=j(28);ak,ar,s=j(29);ah,an,Q=j(0);ai,ac,O=j(1);s,ae,S=j(25);s,ad,Z=j(24)
 def at(j,r,J,a0,v):
  X,Y,a1=j^g[14],r^g[15],v^_;H=L(a0,J,r,j);a3=g[52]-m(D,v,_)&A
  def a2():
   a0=a^Z;ac=L(d,h,c,e);aa,v,V,X=g[30:34]
   for M in B(q):
    j=k(b,t,a,a0,23,x)
    if j<0:break
    P=j-ac&A
    if T(c,e,P,O,Q,0)!=w:continue
    _=j^X;a9=g[57]-m(D,j,X)&A
    if not a5(X|V|v,a9):continue
    ab=L(h,c,e,P)
    for M in B(32):
     r=k(a,a0,j,_,22,U)
     if r<0:break
     if(r-ab^P)>>30&1:continue
     S=r^V;a8=g[58]-m(D,r,V)&A
     if k(r,S,21,20,0,a8,3,0)<0:continue
     for M in B(256):
      s=k(j,_,r,S,21,a9)
      if s<0:break
      a1=s^v;a7=g[59]-m(D,s,v)&A
      if not a5(v,a7-((s>>30&1)<<30)&A):continue
      ad=W(y,j,r,s,0,12)
      for M in B(q):
       G=k(r,S,s,a1,20,a8)
       if G<0:break
       if m(D,G,aa)!=g[60]:continue
       J=a4=0
       while 1:
        if p(64):return 0
        if E(a1,G^aa,J)-E(s,G,J)&A==a7:a4=1;break
        J=J-v&v
        if not J:break
       if not a4:continue
       Y=ad-G&A
       if l(Y,R[12])!=-a6&A:continue
       if p(I):return 0
       for N,a3,ae in(0,a,Y),(1,b,W(z,a,j,r,s,13)),(2,f,W(F,b,a,j,r,14)),(3,n,W(H,f,b,a,j,15)):K(2,N,a3);K(6,N,a3+g[24+N]&A);K(8,12+N,ae)
       for M in B(u):
        if p(18432):return 0
        K(C+1,7,i(o)&(~ak&A)|ar)
        if cf(o):return 1
   return 0
  for s in B(u):
   d=k(r,Y,j,X,-1,g[50],0)
   if d<0:break
   n=d+H&A
   if n&(1<<28|256|S)!=g[45]:continue
   P=n^g[37];V=g[53]-m(D,n,g[37])&A
   if not a5(g[37]|S,V):continue
   F=L(J,r,j,d)
   for s in B(512):
    f=k(ae,ae^S,ad,ad^Z,-2,g[54],2)
    if f<0:break
    h=f-F&A
    if E(a1,P,f)-E(v,n,f)&A!=a3 or T(j,d,h,g[14],0,0)!=g[51]or T(d,h,ac,0,0,O)!=g[61]:continue
    z=L(r,j,d,h)
    for s in B(I):
     b=k(n,P,f,f,25,V)
     if b<0:break
     c=b-z&A
     if c&ai!=ac:continue
     w=g[62]-m(G,c,O)&A
     if not a5(O|Q,w):continue
     t=b^S;x=g[55]-m(D,b,S)&A
     if k(b,t,24,23,0,x,3,0)<0:continue
     y=L(j,d,h,c)
     for s in B(M):
      a=k(b,t,24,23,0,x,3)
      if a<0:break
      e=a-y&A
      if e&ah!=an or m(G,e,Q)!=g[63]or T(h,c,e,0,O,Q)!=g[64]:continue
      if p(M):return 0
      U=g[56]-m(D,a,Z)&A
      if not a5(Z|g[33]|g[32],U)or k(c,c^O,e,e^Q,-1,w,0,0)<0:continue
      if a2():return 1
      if N:return 0
  return 0
 while ab<al and not N:
  ab+=1
  if p(512):break
  w=bf(o,264);a0=w^g[15];v=bf(o,328);a1=v^g[16];a2=lambda ix,tg,r=1:k(v,a1,w,a0,ix,tg,0,r)
  if a2(7,g[48],0)<0 or a2(4,g[49],0)<0:continue
  ag=~(v^w|a1^a0)&A
  def a8(e,g,c,j,d):
   f=ag&(~(c&n)&A)
   for h in B(16):
    b=a2(e,g)
    if b<0:return-1
    for h in B(32):
     if p(256):return-1
     a=b^i(o)&f
     if m(G,a,c)==j and d(a)>=0:return a
   return-1
  P=a8(7,g[48],g[17],g[43],lambda x:k(x,x^g[17],v,a1,8,g[47],0,0))
  if P<0:continue
  U=a8(4,g[49],g[14],g[40],lambda x:k(w,a0,x,x^g[14],-1,g[50],0,0))
  if U<0:continue
  for s in B(512):
   if p(M):break
   a9=bf(o,456)
   if T(a9,P,v,g[18],g[17],g[16])!=g[47]:continue
   X=U+L(a9,P,v,w)&A
   if X&aj==ao and a5(_|g[37],g[52]-m(D,X,_)&A):break
  else:continue
  if N:continue
  a4=1
  for a3,a7 in V((U,w,v,P)):K(0,a3,a7);K(4,a3,a7+g[4+a3]&A)
  K(C+1,6,X)
  if at(U,w,v,P,X):return 1,a4,H
 return 0,a4,H
def stage0a_sram(d,b9,b3=1<<50,ar=1<<75,au=1<<78):
 x=q=y=Y=0;h(d,31,b9&aa|1);p,p,c,k,p,p=e(d)
 def m(a):
  nonlocal q,y
  if y or q+a>au:y=1;return 1
  q+=a;return 0
 if m(512):return 0,0,q
 b0,af=c(C,12),c(C,13);bc,ah=c(C,8),c(C,9);aw,bb=cc(c(C,6),c(C,7),*Z(d,C,8))
 while Y<b3 and not y:
  if Y&63==0:
   for a6 in 0,1:
    o=0
    while o<16 and not m(512):
     r=i(d)
     if ba(r)if a6==0 else bu(r):k(36+(a6<<1),o,r);o+=1
   o=0
   while o<16 and not m(512):
    O=i(d)&(af^A)|b0&af;aj=aw-O&A
    if v(aj):
     av=bb-D(ah)-E(ah,bc,O)-J[10]&A
     while not m(512):
      ai=av-(i(d)&(1<<30^A)|O&1<<30)&A
      if al(ai):k(40,o,ai);k(42,o,aj);o+=1;break
   if m(M):break
   for f in B(4):l=c(36+(f<<1),0);k(8,8+f,l);k(12,8+f,l+R[8+f]&A);k(12,12+f,c(8,12+f)+R[12+f]&A)
   s(d,16,c(C+1,6));s(d,17,c(C+1,7))
  a=0;L=1
  while a>=0 and not y:
   if L:
    if m(u):break
    j=18+a;g=j-12;ad=a+a+a;Q,S,b1=a8[ad:ad+3];T,p,H,_,ao,p=az(d,j);K,N=w(H,b1);a5=ay(d,j+1)if a<5 else 0;W=K>=0 and not(N^S)&K&Q and(a==0 or not(ao or _ or a5 or j<22 and c(12,j-5)-c(8,j-5)+R[j-14]+P(c(12,j-13))-P(c(8,j-13))&A))
    if W and a==0:
     ae,b5=w(_,a1)
     if ae<0:W=0
     else:ax,a3=c(2,5),c(0,5);a7=Q|524320|K;a9=S|ax&524320|N;k(30,0,0x45010400|ae);k(30,1,a1|b5|a3&0x45010000|(a3>>21&1)<<10)
    else:a7,a9=Q|K,S|N
    if not W:a-=1;L=0;continue
    ap=c(4,g-3)+c(6,g-3)-c(0,g-3)-c(2,g-3)+a5&A if a<5 else 0;aq=c(0,g-3)-c(4,g-3)&A if a<5 else 0
    for f,z in V((cs[a],~a7&A,a9,T,H,ap,aq,_)):k(24+a,f,z)
    L=0
   l=24+a
   if m(64):break
   ag=c(l,0)
   if ag<=0:a-=1;continue
   if m(u):break
   k(l,0,ag-1);j=18+a;g=j-12;t=i(d)&c(l,1)|c(l,2);T,H=c(l,3),c(l,4)
   if a<5:
    n=t+T&A
    if a==0 and(n&c(30,0)!=c(30,1)or(n>>7^n>>19)&1!=1 or(n>>9^n>>18)&1!=1):continue
    z=t+H&A;X=n+c(l,7)&A
    if c(l,5)+D(z)+E(z,c(6,g-1),c(6,g-2))-D(t)-E(t,c(2,g-1),c(2,g-2))+(G(X)-G(n)if a==0 else 0)+F(X,c(4,g-1),c(4,g-2))-F(n,c(0,g-1),c(0,g-2))+c(l,6)&A:continue
    b4,p,a4,b6=bo(d,g+1,n,t,X,z,ay(d,19)if a==0 else 0);U=a+a+a+3;b2,p=w(a4+b6-b4&A,0);ac,bd=w(a4,a8[U+2])
    if b2<0 or ac<0 or(bd^a8[U+1])&ac&a8[U]:continue
   if m(I):break
   s(d,j,t)
   if a<5:a+=1;L=1;continue
   if m(M):break
   an=cd(d)
   if not an:continue
   b7,b8,at=an
   for be in B(128):
    if m(I):break
    r=i(d);ab=r&15;ak,am,a0,a2=c(36,r>>4&15),c(38,r>>8&15),c(40,ab),c(42,ab)
    if not ce(b7,b8,at,ak,am,a0,a2):continue
    if x+2>ar or m(bj):return 0,x,q
    c2(d,ak,am,a0,a2)
    for f in B(4):k(C+12,f,c(16,3-f));k(C+12,4+f,c(19,3-f))
    for f in B(16):k(12,f,c(8,f)+R[f]&A)
    _comp39_sram(d,C+12,8,C+5,C+10);_comp39_sram(d,C+12,12,C+5,C+11);x+=2
    if b(d,C+10)==b(d,C+11):return 1,x,q
  Y+=1
 return 0,x,q
def cg(e,d):
 c=0
 for b in B(32):a=d&bv(e,0,b)>>32;a^=a>>16;a^=a>>8;a^=a>>4;a^=a>>2;a^=a>>1;c|=(a&1)<<b
 return c
def advice_b8b_sram(t,L=1<<24):
 f=0;K,K,c,d,m,r=e(t)
 def n(a):
  nonlocal f
  if f+a>L:return 1
  f+=a;return 0
 if n(aq):return 0,0,f
 for a in B(32):
  k=1<<32+a
  for b in B(32):k|=(P(1<<b)>>a&1)<<b
  r(0,a,k)
 for h in B(32):
  if n(M):return 0,0,f
  for w in B(h,32):
   if m(0,w)>>h&1:break
  i=m(0,w);r(0,w,m(0,h));r(0,h,i)
  for a in B(32):
   if a!=h and m(0,a)>>h&1:r(0,a,m(0,a)^i)
 D=cg(t,1028);v=0
 for l in B(32):
  if 142874118>>l&1:continue
  if n(I):return 0,0,f
  z=1<<l|(4 if l==19 else I if l==31 else 2 if l==29 else 0);d(8,v,z);d(11,v,cg(t,z));v+=1
 if n(q):return 0,0,f
 for a in B(5):
  k=((1028^D)>>a&1)<<24
  for b in B(24):k|=((c(8,b)^c(11,b))>>a&1)<<b
  d(14,a,k)
 C=a=0
 for b in B(24):
  if a>=5:break
  s=-1
  for g in B(a,5):
   if c(14,g)>>b&1:s=g;break
  if s<0:continue
  i=c(14,s);d(14,s,c(14,a));d(14,a,i)
  for g in B(5):
   if g!=a and c(14,g)>>b&1:d(14,g,c(14,g)^i)
  d(15,a,b);C|=1<<b;a+=1
 x,E=1028,D
 for j in B(5):
  p=c(15,j)
  if c(14,j)>>24&1:x^=c(8,p);E^=c(11,p)
 u=0
 for b in B(24):
  if C>>b&1:continue
  y,F=c(8,b),c(11,b)
  for j in B(5):
   if c(14,j)>>b&1:p=c(15,j);y^=c(8,p);F^=c(11,p)
  d(16,u,y);d(19,u,F);u+=1
 for o in B(19):
  if n(I):return 0,0,f
  G,J=c(16,o),c(19,o)
  for A in B(o):G^=c(16,A);J^=c(19,A)
  d(H+18,o,G);d(H+21,o,J)
 return x,E,f
def ch(g,b,h,a,y,D,A,x,C):
 o,s,l,i,n,d=h&1,h>>1&1,h>>2&1,g-1,0,0;c=lambda z:z>>b&1;p=lambda j:cb[j]>>g&1
 for j in B(6):
  if p(j)and aw[j]<b<=ax[j]:n|=(h>>3+d&1)<<j;d+=1
 u,w,r,t=c(y),c(D),c(A),c(x);q=w^a^o;k=r|a if c(L[0])else r&a;m=t if c(O[0])else q
 if not 1^k^m^s^c(C):return-1
 e=u^a^l
 for j in B(6):
  if p(j)and ax[j]==b:
   f=n>>j&1
   if e!=(1^f if j<2 else f if j==2 else f^i if j<5 else 1^f^i):return-1
 if b==30 and(e!=(0 if g else 1)or q!=t)or b==31 and g and e!=(1 if i else 0):return-1
 v=a&o|(a|o)&w|((1^k)&m|(1^k^m)&s)<<1|(a&l|(a|l)&(1^u))<<2;d=0
 for j in B(6):
  if p(j)and aw[j]<b+1<=ax[j]:v|=(e if aw[j]==b else n>>j&1)<<3+d;d+=1
 return v
def advice_k4dp_sram(a,al=16,ak=2048,am=256,ac=1<<40):
 y=h=b=0;aq,a8,ab,ab,n,q=e(a);an=S(a4[3])
 def c(a):
  nonlocal y,b
  if b or y+a>ac:b=1;return 1
  y+=a;return 0
 for a1 in B(al):
  if b:break
  a2=9246132+(ad[a1]<<5)
  for ap in B(12288):
   if c(12):break
   a8(ap,0)
  for af in B(ak):
   if c(512):break
   r=Q(a,g,af);a7=v(br-r&A)
   if not a7:continue
   J=r+a9&A;U=ah-F(L[1],L[0],r)&A;K=-(U-(b7-E(O[1],O[0],J)))-an&A;ag=K&Y;u=0
   while u<24 and n(H+12,u)!=ag:u+=1
   if u>23:continue
   for R in B(3):
    if c(512):break
    s,P=12288,12416
    def V(c):
     b=3
     for a in B(6):
      if(cb[a]>>R&1)and aw[a]<c<=ax[a]:b+=1
     return 1<<b
    for l in B(V(32)):q(s,l,1)
    for j in B(31,10,-1):
     for l in B(V(j)):
      if c(I):break
      Z=0
      for G in 0,1:
       w=ch(R,j,l,G,K,U,r,J,a2)
       if w>=0:Z+=n(s,w)
      q(P,l,Z)
     if b:break
     s,P=P,s
    q(12544,0,0);x=1
    while x and not c(I):
     x-=1;T=n(12544,x);_,l,j=T>>16,T>>4&k,T&15
     if j==11:
      i=n(s,l)
      if i:t=(u<<11)+_;q(0,t,n(0,t)+((i<<6)+(i<<5)+(i<<2)if a7==1 else(i<<5)+(i<<4)+(i<<2)))
     else:
      for G in 0,1:
       w=ch(R,j,l,G,K,U,r,J,a2)
       if w>=0:q(12544,x,(_|G<<j)<<16|w<<4|j+1);x+=1
  if b:break
  C=h
  for ae in B(3):
   if h>=25 or c(256):break
   a0=0;d=m+(h<<4)
   for ao in B(16):a8(d+ao,aa)
   for aj in B(am):
    N,D=0,-1
    for t in B(49152):
     if c(32):break
     a6=n(0,t)
     if a6>N:N,D=a6,t
    if b or D<0 or c(128):break
    q(0,D,0);a0+=N;z(a,d,aj,D)
   if b or ae and a0<2200000000:break
   h+=1
  if not(b or c(128)):
   X(a,H+24,a1,h-C<<5|C);d=m+(C<<4);W=lambda v_:(M,0)if v_==f else(-n(H+12,v_>>11)&Y,v_&Y)
   for a3 in B(1,h-C<<8):
    if c(128):break
    a5=o(a,d,a3);ai=W(a5);p=a3
    while p and W(o(a,d,p-1))>ai:
     if c(128):break
     z(a,d,p,o(a,d,p-1));p-=1
    z(a,d,p,a5)
 return h,y
def a(b):
 c=1<<(b+7&31)|1<<(b+18&31)
 if b<29:c|=1<<b+3
 return c
def bp(q,b,h,j,p,k,L,l,Q,t,R=0):
 H,V,U,n,m,J=e(q);c=(1<<h)-1;d=0
 def g(a):
  nonlocal t,d
  if d or t+a>Q:d=1;return 1
  t+=a;return 0
 def K(i,e):
  nonlocal b,l;g,f=be(i),be(e);n(L,l,g<<4|f<<14);l+=1;J(k,b,m(k,g)^m(k,f));d=i|e;o=1<<b
  for a in B(h):
   if c>>a&1 and H(j+a)&d==d:V(j+a,H(j+a)^d|o)
  b+=1
 for a in B(h):
  if g(u):break
  r=m(p,a)
  if not r:c&=~(1<<a);continue
  for M in B(b):
   if m(k,M)==r:n(p+16,a,M);c&=~(1<<a);break
 while c and not d:
  i=0
  for a in B(h):
   if not c>>a&1:continue
   if g(I):break
   w=H(j+a)
   if not w:c&=~(1<<a);continue
   f=w&-w;o=w^f
   if not o:n(p+16,a,be(f));c&=~(1<<a);i=1
   elif not o^o&-o:n(p+16,a,b);c&=~(1<<a);K(f,o&-o);i=1
  if i or d:continue
  if R:
   for a in B(h):
    if not c>>a&1:continue
    r=m(p,a)
    for z in B(b):
     if g(u):break
     N=m(k,z)
     if not N:continue
     S=r^N
     for A in B(z+1,b):
      if q[k+(A>>2)]>>((A&3)<<6)&T==S:n(L,l,z<<4|A<<14);l+=1;J(k,b,r);n(p+16,a,b);c&=~(1<<a);b+=1;i=1;break
     if i or d:break
    if i or d:break
   if i or d:continue
  if g(512):break
  P=0
  for a in B(h):
   if c>>a&1:P|=q[j+a]
  D=F=0;G=1;s=P
  while s and not g(512):
   f=s&-s;s^=f;v=0
   for a in B(h):
    if c>>a&1 and q[j+a]&f:v|=1<<a
   if D and not v&v-1:continue
   y=s
   while y and not g(I):
    C=y&-y;y^=C;E=0;x=v
    while x:
     O=x&-x;x^=O
     if q[j+be(O)]&C:E+=1
    if E>D:D,F,G=E,f,C
  if not g(I):K(F,G)
 return b,l,t,0 if d else 1
def d7(a,W,Z,S,p):
 R=lambda b,i,v:X(a,b,i,v);g=23;K=l=0;h=0xFBD64DB4B2015106;e=2200;n=2300;f=2330;F=2400
 def x(a):
  nonlocal p,l
  if l or p+a>S:l=1;return 1
  p+=a;return 0
 def V(b):a[I+((b&b3)>>8)]|=1<<(b&255)
 def y(b,d):
  if a[I+((b&b3)>>8)]>>(b&255)&1:
   for c in B(d):
    if a[e+c]==b:return c
  return-1
 def J(f,d):
  for b in B(d):
   c=y(f^a[e+b],d)
   if c>b:return b,c
  return-1,-1
 for _ in B(I,1088):
  if x(12):break
  a[_]=0
 if not x(M):
  for i in B(23):v=1<<i;a[e+i]=v;V(v)
  for c in B(24):Q=ci[c];a[n+c]=a[500+c]=Q;a[f+c]=by(Q)-1
 while not l:
  P=0;w=-1
  for c in B(24):
   d=a[f+c]
   if d:P+=1
   if d==1 and w<0:w=c
  if not P:return K,p,1
  if x(q):break
  if w>=0:D,E=J(a[n+w],g)
  else:
   u=-1;G=-1000000;j=0
   for i in B(g):
    U=a[e+i];Y=1<<i
    for z in B(i+1,g):
     if x(aq):break
     H=U^a[e+z]
     if y(H,g)>=0:continue
     m=Y|1<<z;t=C=0
     for c in B(24):
      d=a[f+c]
      if d and(a[500+c]&m==m or(d==2 and y(a[n+c]^H,g)>=0)or d==3 and J(a[n+c]^H,g)[0]>=0):t+=1;C+=(d<<1)-1
     if t>u or t==u and C>G:u,G,j=t,C,1;a[F]=i<<8|z
     elif t==u and C==G and j<256:a[F+j]=i<<8|z;j+=1
    if l:break
   if l:break
   h^=h<<13&T;h^=h>>7;h^=h<<17&T;k=j;L=h
   while k<=h>>1:k<<=1
   while k>=j:
    if L>=k:L-=k
    k>>=1
   O=a[F+L];D,E=O>>8,O&255
  s=a[e+D]^a[e+E];r=g;g+=1;a[e+r]=s;V(s);R(W,K,D<<4|E<<14);K+=1;m=1<<D|1<<E;A=1<<r
  for c in B(24):
   d=a[f+c]
   if not d:continue
   N=a[n+c]
   if N==s:a[f+c]=0;R(Z,c,r);a[500+c]=A
   elif a[500+c]&m==m:a[500+c]=a[500+c]^m|A;a[f+c]=d-1
   elif d==2:
    o=y(N^s,r)
    if o>=0:a[500+c]=A|1<<o;a[f+c]=1
   elif d==3:
    o,b=J(N^s,r)
    if o>=0:a[500+c]=A|1<<o|1<<b;a[f+c]=2
 return 0,p,0
def advice_slp_sram(C,D=1<<55):
 c=v=r=i=a9=aa=z=0;b1,a2,g,m,p,k=e(C)
 def n(a):
  nonlocal c,z
  if z or c+a>D:z=1;return 1
  c+=a;return 0
 def R(b,e,d):
  for a in B(v):
   c=g(0,a)
   if b>>cp(c)&1:b^=c;e^=p(4,a);d^=r>>a&1
  return b,e,d
 def t(b,d,c):
  nonlocal v,r;b,d,c=R(b,d,c)
  if b:
   a=v
   while a and g(0,a-1)<b:m(0,a,g(0,a-1));k(4,a,p(4,a-1));r=r&~(1<<a)|(r>>a-1&1)<<a;a-=1
   m(0,a,b);k(4,a,d);r=r&~(1<<a)|c<<a;v+=1
 if n(256):return 0,0,0,c
 for bi in B(16):a2(bi,0)
 if not n(aq):
  for b in 9,12,18,23,27:t(a(b),0,0)
  t(a(2)^a(19),0,1);t(a(10)^a(31),0,1);t(a(1)^a(29),0,0)
  for b9,bf in V((26,28,30,31)):t(1<<bf,1<<26+b9,0)
 G,a6,a7,O,ab,b2=63|1<<26,0,0,30,0,142873088
 if not n(I):
  for b in B(30):k(12,b,1<<25 if b==26 else 0)
 F=1
 while F and v<32 and not z:
  F=0
  for b in B(30):
   if v>=32 or n(bj):break
   aj=a(b)^1<<b;P=0 if b<5 else 1<<b-5
   if not G>>b&1:
    A,b8,b7=R(aj,0,0)
    if not A:k(12,b,b8^P);a6=a6&~(1<<b)|b7<<b;G|=1<<b;a7|=1<<b;F=1
   if G>>b&1:
    J,E=p(12,b),a6>>b&1
    if not a7>>b&1:t(aj,P^J,E);a7|=1<<b;F=1
    if b<29 and not G>>b+1&1:
     if b2>>b&1:am,ay,az,ac=2|O<<2|E<<9,J,0,1
     else:
      A,al,ak=R(1<<b,0,0)
      if A:
       A,b6,b5=R(a(b),0,0)
       if not A:al,ak=b6^P^J,b5^E
      ac=0 if A else 1
      if ac:b0=not J|E;am,ay,az=(1 if b0 else 3)|O<<2|ak<<9|E<<10,al,0 if b0 else J
     if ac:
      for ba,bg in V((am,P,ay,az)):k(20+ab,ba,bg)
      ab+=1;k(12,b+1,1<<O);O+=1;G|=1<<b+1;F=1
 j=30
 if not n(I):
  for b in B(30):k(48,b,1<<b)
 def at(a):
  b=a&a0
  for c in B(30,O):
   if a>>c&1:b|=1<<g(36,c)
  return b
 def K(b,a=0):nonlocal j,i;m(200,i,b);k(48,j,a);i+=1;j+=1;return j-1
 for X in B(ab):
  if n(I):break
  Q,ar,au,bd=p(20+X,0),p(20+X,1),p(20+X,2),p(20+X,3);ao,Z,a5,b3=Q&3,Q>>2&127,Q>>9&1,Q>>10&1;x=0
  for a4 in ar,au,bd:
   if a4:k(180,x,a4);a2(500+x,at(a4));x+=1
  j,i,c,s=bp(C,j,x,500,180,48,200,i,D,c,1)
  if not s or n(u):z=1;break
  ag,ah=g(196,0),g(196,1)
  if ao<3:m(36,Z,K(ao|a5<<3|ag<<4|ah<<14,1<<Z))
  else:
   bh=g(196,2);bk=K(1|a5<<3|ag<<4|ah<<14);av=ar^au;a3=-1
   for an in B(j):
    if p(48,an)==av:a3=an;break
   if a3<0:a3=K(ag<<4|ah<<14,av)
   m(36,Z,K(2|bk<<4|K(1|a5<<2|b3<<3|a3<<4|bh<<14)<<14,1<<Z))
 if z:return 0,0,0,c
 aw=0
 for l in B(32):
  if n(M):return 0,0,0,c
  b1,ax,b4=R(1<<l,0,0);k(180,l,ax);a2(500+l,at(ax));aw|=b4<<l
 j,i,c,s=bp(C,j,32,500,180,48,200,i,D,c,1)
 if not s or n(M):return 0,0,0,c
 for l in B(32):m(240,l,g(196,l)<<1|aw>>l&1)
 a9,c,s=d7(C,260,280,D,c)
 if not s or n(I):return i,a9,aa,c
 for L in B(3):
  U,x,W=((4,16,7),(4,16,7),(5,24,5))[L];a1=1<<U;a8=300+(L<<5);bc=a8+24;T=ai=0
  if n(q):break
  for h in B(W):
   o=0
   for _ in B(x):
    if L==0:af=ad[_]
    elif L==1:af=g(H+24,_)
    else:N=-p(H+12,_)&Y;af=N>>1&1|(N>>2&1)<<1|(N>>3&1)<<2|(N>>7&1)<<3|(N>>9&1)<<4
    if af>>h&1:o|=1<<_
   for be,bb in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):o^=(o&bb)<<be
   if U==5:o^=(o&f)<<16
   o&=(1<<a1)-1;ai|=(o&1)<<h;S=o&~1;m(404,h,S);T|=S
  for d in B(a1-1,0,-1):
   if(T>>d&1)and d&d-1:T|=1<<(d^d&-d)
  y,w=U,0
  for b in B(U):m(408,1<<b,b);k(48,b,1<<b)
  for d in B(1,a1):
   if(T>>d&1)and d&d-1:ap=d&-d;m(a8,w,1|g(408,ap)<<4|g(408,d^ap)<<14);w+=1;m(408,d,y);k(48,y,1<<y);y+=1
  for h in B(W):
   S=g(404,h);ae=0
   for d in B(1,a1):
    if S>>d&1:ae|=1<<g(408,d)
   k(180,h,ae);a2(500+h,ae);m(196,h,f)
  y,w,c,s=bp(C,y,W,500,180,48,a8,w,D,c,0)
  if not s:break
  for h in B(W):m(bc,h,g(196,h)<<1|ai>>h&1)
  m(402,L,w);aa+=w
 return i,a9,aa,c
def stage0b_sram(d,P,O=2,N=4096,j=1<<50):
 if j<256:return 0,0,0,0
 g,g,f,c,g,g=e(d);b=256;k=p=r=0;h(d,31,P&aa|1)
 for K in B(O):
  if b+q>j:break
  for a in B(4):z=f(8,12+a)if K==0 else i(d);c(9,a,z);c(10,a,z+R[12+a]&A)
  if l(f(9,0),R[12])!=-a6&A:b+=256;continue
  b+=12288;m,n=bx(d,9,10,11,13,15,17)
  if m<0:continue
  H,I,u,w=Z(d,11);M,S,y,L=Z(d,13);x=w-G(u)-F(u,I,H)&A;T=L-w-x-D(y)-E(y,S,M)-J[11]&A;o=n^A;Q=0x9E3779B9&o|o&-o;t=s=0
  for g in B(N):
   if b+256>j:return p,r,k,b
   if v(T-((s|m)-x&A)&A):t+=1
   s=(s|n)+Q&o;b+=256
  if b+256>j:break
  b+=256
  if t>k:
   k,p,r=t,m,n
   for a in B(4):c(C,a,f(9,a));c(C,4+a,f(11,a));c(C+1,a,f(13,a))
   c(C+1,4,m);c(C+1,5,n)
 return p,r,k,b
def startup_sram(d,f,e=1000000):
 a=0
 for c in B(16):
  if a+64>e:return a
  h(d,C+c,0);a+=64
 for c in B(6):
  if a+64>e:return a
  h(d,H+12+c,b(f,H+12+c));a+=64
 return a
def stage123_sram(a,aw,ba,b1,bc,ai=1<<19,az=1,ao=0,aj=0,a6=1<<37):
 be,_,ac,bh,a2,bd=e(a);j=al=a7=c=0
 def n(a):
  nonlocal j,c
  if c or j+a>a6:c=1;return 1
  j+=a;return 0
 def a1(a,b):
  for c in B(a,b):
   if n(12):return 1
   _(c,0)
  return 0
 D,h=aw,ba
 if ai and not a1(0,p):
  for R in B(ai):
   if j+512>a6:c=1;break
   j+=512
   if R:au=ak(R&-R);D^=ac(b1,au);h^=ac(bc,au)
   J=D-h&A;w=J>>5&b2;i=J>>26&15;aa=w&b3;av=a[aa];q=0
   while q<250 and av>>q+5&31:q+=10
   if q<250:
    ax=J^h^D;bb=ax>>26&1|(h>>26&1)<<1|(h>>28&1)<<2|(h>>30&1)<<3|(h>>31&1)<<4;ar=w>>14^(i<<2)+i;W=(ar>>5)+(ar&31)
    if W>=31:W-=31
    a[aa]=av|(W+1<<5|bb)<<q;N=1<<(w&255);P=w>>8;a[b8|P&k]|=N;a[bt|P+(i<<8|i)&k]|=N;a[cm|P+(i<<7|i)&k]|=N;al+=1
 if az and not c and not a1(p,m):
  d,a5=p,m
  for M in B(25):
   T,U=2047,0
   for af in B(256):
    if n(512):break
    Z=o(a,a5,af)
    if Z==f:continue
    a8=Z&Y;l=-a2(H+12,Z>>11)&Y;aq=a8+l;r=1<<af
    if l<T:T=l
    if l>U:U=l
    for u in B(11):
     if a8>>u&1:a[d+u]|=r
     if aq>>u&1:a[d+11+u]|=r
    if aq>>11&1:a[d+22]|=r
    for b0,x in V((1,2,3,7,9)):
     if l>>x&1:a[d+23+b0]|=r
    a[d+28]|=r
   if c:break
   a[d+29]=U<<16|T;d+=32;a5+=16
 b9=S(a4[3])
 if aj and not c and not(a1(g,g+256)or n(128)):
  for b in B(12):_(H+b,0)
  for ap in B(2):
   if ap:
    y=0
    for b in B(192):
     if n(64):break
     ab=o(a,H,b)>>9;z(a,H,b,ab<<9|y);y+=ab+7>>3
    if n(64):break
    for ay in B(6):_(C+40+ay,0)
   for b6 in B(ao,ao+aj):
    if n(I):break
    G=at&t;x=0
    for M in B(32):
     if not t>>M&1:
      if b6>>x&1:G|=1<<M
      x+=1
    K=G-a9&A
    if not v(br-K&A):continue
    a3=-(ah-F(L[1],L[0],K)-(b7-E(O[1],O[0],G)))-b9&A;b4=a3>>30;ae=a3&a0;ad=ae>>11;b5=ae&Y;X=0 if ad==bs[0]else 1 if ad==bs[1]else 2
    if X>1:continue
    s=0
    while s<24 and a2(H+12,s)!=b5:s+=1
    if s>23:continue
    b=(X<<6)+(X<<5)+(s<<2)+b4;ag=o(a,H,b)
    if not ap:z(a,H,b,(ag>>9)+1<<9);a7+=1
    else:y=ag&511;Q=am(a,C+40,b,3,255);bh(g+y+(Q>>3),Q&7,K);an(a,C+40,b,Q+1,3,255)
   if c:break
 return al,a7,j
def stage4_sel_sram(b,j,k=C+46,i=8000000):
 d=0
 if j==0:
  for l in B(C,C+30):
   if d+12>i:return d
   h(b,l,0);d+=12
  return d
 for a in B(26):
  if d+128>i:return d
  d+=128
  if j==1:
   f=Q(b,k,a)
   if f>Q(b,C,a):X(b,C,a,f)
   bw(b,C+4,a,bv(b,C+4,a)+f)
  else:
   e=c0(Q(b,C,a))
   if e>c[a]:e=c[a]
   g=bg(e,bv(b,C+4,a))
   if g>aj[a]:g=aj[a]
   X(b,C+13,a,e);bd(b,C+17,a,g)
 return d
def s13_out_sram(l,b,j,k,f=1024):
 a=0;d=C+32
 for g in b,j,b,k:
  for i in 0,8:
   if a+96>f:return a
   e=0
   for c in B(8):e|=(g[i+c]&A)<<224-(c<<5)
   h(l,d,e);d+=1;a+=96
 return a
def dc4_drive_sram(m,p,f=0,q=65280,i=c,n=aj):
 b=m.M;f=f or 1854<<54
 for a in B(26):bd(b,C,a,0);bd(b,C+17,a,n[a]);X(b,C+13,a,i[a])
 e=0;g=0;j=0
 while e<f:
  l=0
  for a in B(26):
   if ao(b,C,a)+Q(b,C+13,a)>ao(b,C+17,a):l=1;break
  if l:j=1;break
  d=p();h(b,C+30,d);o=d&A,d>>32&A,d>>64&A,d>>96&A;k=run_window_py(m,e,q,i,o)
  if k.cf:g=1;break
  for a in B(26):bd(b,C,a,ao(b,C,a)+k.ev[a])
  e+=1
 return g,e,j
def cu(d):
 o,z,r,r=d.B_;t,u=U(d.M,H+18,19),U(d.M,H+21,19);a=(1<<q)-1;p=[a//((1<<(1<<j))+1)<<(1<<j)for j in B(14)];n=0
 for s in B(32):
  g,b=[a if o>>i&1 else 0 for i in B(32)],[a if z>>i&1 else 0 for i in B(32)]
  for j in B(19):
   l=p[j]if j<14 else a if s>>j-14&1 else 0
   if l:
    for i in B(32):g[i]^=l if t[j]>>i&1 else 0;b[i]^=l if u[j]>>i&1 else 0
  h=[0]*32;k=a
  for i in B(32):e=g[i];c=b[i]^a;h[i]=e^c^k;k=e&c|k&(e^c)
  f=h[5:30]+[h[26]^b[26]^g[26],b[26],b[28],b[30],b[31]]+[0]*N(d.g_)
  for v,y,e,w,c,x in d.g_:f[v]=c8(y,f[e]^(a if w else 0),f[c]^(a if x else 0))
  for c,m in V(d.u_):n+=(f[m>>1]^(a if m&1 else 0)^b[c]).bit_count()
 return n
def b0(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def d8(b):c,d,e,f,g=(b>>j&1 for j in(1,2,3,7,9));a=1^d^e;return 65|b&14|(1^a&c)<<4|a<<5|b&640|((1^g)&(1^f&a))<<10
def cv(cp):
 j=c9();Y=[a-b&A for a,b in zip(a3,R)];bh=b9(a2,Y)|0;aw=sum(a7[a][:3]!=a7[b][:3]for a in B(7)for b in B(a+1,7));am=sum(d8(k)==k for k in j.n_);assert bh and aw==21 and j.pk_==407627 and am==24;bk=[]
 for bj in cp["trials"]:
  b1=bj["trial"];b4=None
  if b1==0:
   x=j.M;bc=ab("alg|"+bj["seed"]);ba=cu(j);assert ba==0;ai=0;b7=bc.randrange
   for v in B(I):d0,cz=x[b7(q)],1+b7(31);ai+=all((d==0)==(d|d>>1|d>>2|d>>3|d>>4)&1^1 for s in B(5,255,10)for d in((d0>>s^cz)&31,))
   assert ai==I;h=[0]*r;v,v,T,D,v,v=e(h)
   for z in B(16):
    D(C+1,z,Y[z]);D(C+3,z,a3[z])
    if z<8:D(C,z,a2[z])
   av=_comp39_sram;av(h,C,C+1,C+5,C+10);av(h,C,C+3,C+5,C+11);bi=(h[C+10]==h[C+11])|0;aq,d9=bb(a2,Y);bo,br=bb(a2,a3)
   def a8():
    for a in B(4):
     for b,c in(0,aq),(2,d9),(4,bo),(6,br):D(b,a,c[16+a])
     D(8,12+a,Y[12+a])
    D(C+1,6,K[227]);D(C+1,7,K[228])
   a8();da=cf(h);ay=bc.getrandbits;P,cq=ay(256),ay(256);bf=stage0_core_sram;be=stage0a_sram;v,bs,bp=bf(h,P,1<<20,1<<28);au=bs==1 and 0<bp<=1<<28 and T(0,3)!=aq[19]and T(C+1,6)!=K[227];v,bu,bq=bf(h,P,8,10000);a8();cl,cn,co,v=stage0b_sram(h,P,2,M);b5=cn==t and cl&t==at&t and U(h,C,12)==_(a4+L+O)and co>=1;Z=bool(da and au and not bu and 0<bq<=10000);ac=[]
   for cr in P,cq:a8();ce,bz,v=be(h,cr,500,10000,1<<36);aa=U(h,C+12,8);ak=U(h,8,16);bn=U(h,12,16);Z&=ce and bz>=2 and T(C,0)==a4[0]and W(aa)!=a2 and ak!=bn and b9(aa,ak)and bn==ar(ak);ac+=[aa]
   cd,by,d1=be(h,P,4,2,M);Z&=ac[0]!=ac[1]and not(cd|by)and 0<d1<=M;b2=run_window_py(j,0,8,c)
   for k in B(26):X(x,C+46,k,b2.ev[k])
   a1=stage4_sel_sram;ch=a1(x,0)+a1(x,1)+a1(x,2);cj=a1(h,1,C+46,200);ag=0<ch<=8000000 and 0<cj<=200
   for k in B(26):b3=b2.ev[k];bm=min(c[k],c0(b3));ag&=Q(x,C+13,k)==bm and ao(x,C+17,k)==min(aj[k],bg(bm,b3))
   al,bl,v,v=j.B_;cy=startup_sram(h,x);d3,d7,d5=advice_b8b_sram(h);ax=lambda a,n:h[a:a+n]==x[a:a+n];d6=d3==al and d7==bl and d5<=1<<24 and ax(H+18,6)
   def a6(a,b):h[a:a+b]=x[a:a+b]
   a6(m,400);cm,d2,ck=stage123_sram(h,al,bl,H+18,H+21,256,1,0xd83d38,64);b6=cm==256 and d2==8 and any(h[b8:bt])and not any(h[w]&~x[w]for w in B(b8,p))and not(h[g]^x[g])&A and ax(p,800)and ck<=1<<37 and cy==1408;a6(g,256);ap=advice_k4dp_sram;c3,c2=ap(h,2,4,4,1<<28);v,c4=ap(h,1,1,256,M);c5={o(x,m,l)for l in B(256)};c1=c3>=2 and T(H+24,0)and T(H+24,1)and 0<c2<=1<<28 and 0<c4<=M and all(o(h,m,l)in c5 if l<4 else o(h,m,l)==f for l in B(256));a6(H+24,2);v,v,v,cw=advice_slp_sram(h,u);c6,c7,ca,ct=j.p_;a0=[1<<i for i in B(23)]
   for d4,b_ in j.pg:a0+=[a0[d4]^a0[b_]]
   cx=sum(a0[j.po[t_]]==ci[t_]for t_ in B(24));ae=0
   for af,(az,cg)in V(j.l_):
    cb,cc,bv=((4,16,38),(4,16,29),(5,24,64))[af]
    for J in B(cc):
     a5=[J>>i&1 for i in B(cb)]
     for S in az:a5+=[c8(S&3,a5[S>>4&y]^S>>2&1,a5[S>>14&y]^S>>3&1)]
     bx=sum(1<<b_ for b_,oe in V(cg)if(oe&1 if oe>>1==f else a5[oe>>1]^oe&1));bw=ad[J]if af==0 else j.b_[J]<<5|j.s_[J]if af==1 else sum((j.n_[J]>>q_&1)<<i for i,q_ in V((1,2,3,7,9)));ae+=N(az)<=bv and bx==bw
   cs=0<c6<=215 and c7==63 and 0<ca<=123 and cx==24 and ae==56 and 0<ct<=1<<55 and 0<cw<=4096;an=d6&c1&cs;bd=s13_out_sram(h,[0]*16,Y,a3);a9=1
   for G in B(M):
    for F in j.n_:
     E=(1 if G&2 else F>>1&1)if G&1 else(F&G)>>1&1
     for b_ in B(2,11):ah=G>>b_&1;E=ah|E if b_==6 else E&ah if b_==8 else E|F>>b_&1 if ah else E&(F>>b_&1)
     a9&=E==G+F>>11
   assert bi&Z&an&b5&b6&ag&a9 and bd<=1024;b4={"sfs_ok":bh,"sfs_sram":bi,"disjoint_21":aw,"packed_utab":j.pk_,"nk5_ok_24":am,"lut3_ok_56":ae,"rec_u5_524k_fails":ba,"tag_ok_1024":ai,"csb_2048_ok":a9,"p0_core_s1_ok":au|0,"p0a_live_ok":Z|0,"adv_sram_ok":an|0,"p0b_ok":b5|0,"p13_ok":b6|0,"p4_exact_ok":ag|0,"s13_aux":bd}
  bk+=[b0(b1,b4)]
 return bk
def cw(p):
 n,n,e=c1(8,8,1);j=[]
 for q in p["trials"]:
  b=q["trial"];f=g=None;h=None
  if b<N(e):i,k,a,o=e[b];f=c4(">32I",*k+a).hex();g=c4(">32I",*k+o).hex();c,d,l,m=ba(a[8])|0,bu(a[9])|0,al(a[10])|0,v(a[11]);assert c&d&l and m==i;h={"tier":i,"f8":c,"f9":d,"f10":l,"f11_tier":m}
  j+=[b0(b,h,f,g)]
 return j
def c3(A):
 f=c9();G=[];L=A["experiment_id"][-1]=="d";m=run_window_py
 def j(e,c):d=d6(e,c.ev);return d,sum(a>b for a,b in zip(c.c,d))
 for D in A["trials"]:
  w=D["trial"];l=None
  if w==0:
   if not L:d=m(f,10000,I,c);N,n=j(I,d);p=sum(abs(a-b)for a,b in zip(d.c,K[147:]));u=sum(abs(a-b)for a,b in zip(d.ev,K[121:]));assert n|p|u|d.vf|d.ca==0 and d.gt1==9 and d.gt2==5;l={"win_id":10000,"n_cvs":I,"cdiff_l1":p,"ediff_l1":u,"thm41_viol":n,"verif_fail":d.vf,"good_t1":d.gt1,"good_t2":d.gt2,"gates":d.gates(),"thm41_ub":sum(a*b for a,b in zip(N,K[267:]))}
   else:M=ab("nat|"+D["seed"]);g=M.getrandbits;o=g(48);z=g(32),g(32),g(32),g(32);d=m(f,o,I,c,z);i,H=j(I,d);x=d.ev[1]+d.ev[2];assert H|d.vf|d.ca==0 and d.ok and d.gt1+d.gt2 and 55000<=x<=76000 and 45000<=d.ev[4]<=65000 and 45000<=d.ev[5]<=65000 and 5000<=d.ev[7]<=8600;F=[max(1,e>>12)for e in c];h=m(f,o,32,F,z);i,O=j(32,h);q=all(a<=b for a,b in zip(h.ev,F))|0;y=lambda:g(256);s=dc4_drive_sram;i,t,J=s(f,y,2,8,c,aj);E=W(e+100 for e in c);i,P,r=s(f,y,4,16,c,E);v=all(ao(f.M,C,k)<=E[k]for k in B(26))|0;assert O|h.vf|J==0 and h.ca&q&r&v and t==2;l={"nat_cvs":I,"nat_t1":d.gt1,"nat_t2":d.gt2,"nat_band":x,"nat_bmh":d.ev[4],"nat_claw":d.ev[7],"nat_viol":H,"tight_abort":h.ca,"tight_ok":q,"drv_wins":t,"drv_halt":r,"drv_ok":v}
  G+=[b0(w,l)]
 return G
def cx(i):
 h=ab("w1011|"+i);g=h.getrandbits;l,j=cc(L[2],L[3],O[0],O[1],O[2],O[3]);a,b=[],[]
 while N(a)<16 or N(b)<16:
  c=g(32)&(~t&A)|at&t;f=l-c&A;d=v(f)
  if(d==1 and N(a)<16)or d==2 and N(b)<16:
   k=j-D(O[1])-E(O[1],O[0],c)-J[10]&A
   while 1:
    m=g(32)&~(1<<30)|c&1<<30;e=k-m&A
    if al(e):(a if d==1 else b).append((e,f));break
 return a,b
def cy(o):
 k=o["experiment_id"];j=[];f=[0]*r;q,D,s=advice_b8b_sram(f);t=q,D,U(f,16,19),U(f,19,19);a={"1":(1,),"3":(0,2,3),"6":(4,6),"5":(5,)}[k[-1]];w,x,s=c1(8 if 1 in a else 0,12 if 5 in a else 0,0);v,u=(-86.0,-70.0)if a[0]<4 else(-87.0,-71.0);n=7 if N(a)==1 else 2
 for i in o["trials"]:
  l=i["trial"];g=None
  if l==0:
   p=k+"|"+i["seed"];A,C=cx(p);h={m_:[0,0,0.0,0]for m_ in a}
   for y in B(n):
    z=cr(p+"|r"+str(y),0,a,t,w,x,A,C)
    for m_ in a:c,e=h[m_],z[m_];h[m_]=[c[0]+e[0],c[1]+e[1],c[2]+e[2]/n,max(c[3],e[3])]
   g={"disjoint_cars":7}
   for m_ in a:b=h[m_];m=round(math.log2(b[2]),5)if b[2]>0 else-999.0;assert b[1]==0 and b[0]>=1 and b[3]>=1 and v<=m<=u;d="m"+str(m_)+"_";g|={d+"hits":b[0],d+"alive":b[3],d+"vf":b[1],d+"log2":m}
  j+=[b0(l,g)]
 return j
def main():a=json.load(sys.stdin);b=a["experiment_id"];c={"a":cv,"s":cw,"y":c3,"d":c3}.get(b[-1],cy)(a);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
