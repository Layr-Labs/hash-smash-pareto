import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
A=range;R=enumerate;S=tuple;K=len;P=int;a7=random.Random;cl=lzma.decompress;a2=struct.unpack_from;br=struct.pack;B=0xFFFFFFFF;p=0x7FFFFFFF;v=0x3FFFFFFF;av=2097151;d=524287;w=131071;h=65535;aw=16383;o=4095;V=2047;W=(1<<64)-1;a6=(1<<256)-1;j=list;t=1<<30;b8=0xFCFF0000;bs=0x807D6401
b=cl(_b85(";6uX;g)IO~3vW$liRoxsI7csw+;6vBPVL?8`@la4T0gJElW1)%)60@riK`@${0-Lx7-*xr_7oL{En*BS26`65#xjbeHJok>IVo#M8L!Z8*>jaP9s%l7UN%30u3=|!YZIq{MLmT;H|9+E8rR-XIy~*UUYSG5pRZ&}P|}RE`A_uBxXEUobU$~^)F$fzfGoj&*bW;GJ6QZ;JJ79_RNg{^&u=7DeN}oPywW8p267R~;zrl+p9uC(aJ;-rN#X`@C%!P@9poiKajjKr#bwy#2(H~LNvlI0k|c=!=|~0Aht7-GXF}ib#@IKBz|266*x^I1{m4(?uc=B_#`wWx+A~Z~6#yBXO|}J?9kB_IJW<O~h}&<ifavnBaQ!ZO;+9~dMM;lciUA(aX0nP}h=uTd_T(?39z2k(18Q^jL%&I%3313LtqTEyT(t^Lg&T(!-zDiyVpw|QDZFAf<>!-Dgwjg#aJmm3zci^<TR6wqlwV=ZEF=_;)|_D$pLWVCOD3sfSz(*~b8?x-?beuI+o6Le*9|)F2@o^Xjc=vUTVs|V8I#1%3VfPE)!8DF`-^0o9lrU2M8eJuh<;exT{oQM&3afFN0C3lRnK)IMRSx5zzNd15(Hu!le%W*;V2h8yAT+yE~!597p75U5909_m0>jaKzM8rKzB{4V~dY2k4Z;NjoOzBPoR?B^k%x>Mz`mT-ePZ;I>oss9X}@#@!igOoB@eRDK~i;Q7o7Z@br=_8@um8+c-ZVZ|B1xq3cjzrx6ZUh;DYr-=Ye6<3G>>@JgP6qJjC4wCCd?9CJu&C$J-yv&RiMiA)o1O-oE-KIvO@P$QM=HjZ;j%3n_l-?&gx4_haw%bCp~dzI`OowhFUw)Nah2pm3lw>k);9D(+4oHcyT_D4jCU0%XjjS<xU!T>fe)r+1_DG*@8*}60GYi;y&y85Ql1XxP%#pKx3*C5Q{WIV+PoORH9$Wlb%tYvkVpx{`n&?~CcCtNU@El|Rl!t-z>?gGGUlJAk8EKXpgz`XKI6nXHv<BsT)1V=k7S8h!WXt2R&glU|^Dm^4!Pm7`R8|Lk?*aMVs25aiNVe0zF5X4vzv<B?+Zg(I*6Q3@_>u09{$T;FMZ<Q6H=F{?Qk@TRCt0dfHUno(}nL=d&3elD4c6tWPr*BYEg0~XR7E4Y4dm7at6Uz|sMOQmB0@5*t&oLE0@I(W|87Z?~2gMUc=RrF=CfQP~M(U|Hvw*#BP*ol?ehy(QT>Yf~e`nDi$x*fC|FQ=eysB0sP;<MMxT6(#<oh-|VXXlPwNnKoLDD#}7RvCmb7IzqhELY@>2i`}q3g9Nd*zss_QuH30#2hrV6RoW!A#SF(Wcga*Xg6VEu%lygk&h(`C~oUt9{j^lQGzVvBD8xGPo~`Cmlz*{Ne0KS>6`vxz0_q|Fz?K%en=ihIYn$^>QbX&#K9MOrk&cNMlJ;_Z<S%O(iD?;-9|Q!P~;5_PdreO?T*k8<aP>rB+$ksHlX8LG+CB%x!?jc7o-_OQ#-5E2(@-GQ{t7tiCI$q1P&7D08+~miH(Q^gKma?73b=#S(wGq_QNeY2wcWw5T`e*dx5dwq&A`;x$Xt%fmZf%%z-9ONCO7)70f^G(3x<rA5NM2UU*Yv~hM3plJtU*|!;%^>2N|>3+Q+OYZ!dzHl#W^ch2ZFe}qE`0@BrAkQ6cz|L45isBE>UCxf2Z-hWKJp$<q1Wn#Kr`hgiD>!?(D>=sgi628_=P3yNk{O0}tPBc#`{v|73unX+p+9nlJX!mbl}L6X{8<PsD#Un6pg|JfU@(xP2>K(jC{5<zYnV?S|A}4L$++7-U-UYy5_#>m%G&q1<5vnG2y}{2cSS<t&mY6o_2}(+0KK+z%5`Pl2e|vIwwN6^<-=(qrsF@%^F+<9do!`%ZB$F@DDCFt0eYh2F1*)T24tmI{%6BX<CU=KM{FkFU`NL))Z>X`*b=^sQce;nq*K2^BuxSfi`QDOqt49x`*p0W3L!4Qr7LE1jp9|>MzM98A!R}hxl|ui;RLwp>cmmyZg=l;rPC{bxd(ntSOOz*Nw^gSoy-!Rv-A0%8Pb;ud()A=r>-CXEXq;+?zeHJ65D=uJ|_}@R1er~QCHPHbf^KQwQ85RrVwk!41_hMfcgd;>3Oki%F<J@uYG2*^-p#}JF=mske9_MXsnH6`fe*x-@zZE)_(v?eDtc)mzsIciF1o$;T=`54hlP`obiw$>e5@c2^OMqXoX23g}uat+arwBY)n&>v#pZ6M<57P7-IPc-o%=upD-F<MUqt92``og@=OVk!?Br#AW+NQwq4t~9?3K&)U{Tmq0wEOgiW7M1&l@^{>#H<c8DvI<Hs}>K@---*y_l3F#WE2y82XMoaV-9gM~AVp0RJDz-i&!-HQhW_H5ok4q@d(((IHEa}eg1d$YlR`VTiZToI+P5#Z)cM>OouBcf(-I)OsEnm(!MK&I+>NTGkX<QIDAzfl>@%Zs~JS?Vf@_84PLc&+mbWb^J5njOt~)4m$Jz^XLuc2FBOrtCS6&0t+LNg<Ojv9riaaRj8(BOwjPqoR{!Y<apf8#`1KkTb;>45}O(+R;1Ion`2+BKr=C(O4J=1Xn|~tgWfy;4eUo5m=_j(0Gk)fB}=mYR+}A^E08=06d>n2<s`xb(_KTg`jv<*9&zNO~5h!_w0;zYD9lFE|)855*q{D@`-Bou~dC)V<b^D@%V(&F@z2QA!?d01t?cm{kahmZZVdL9Lcrgu;ifa$5~#`EMl&3t44U#IpAr>vUoDKvr4r{u<&Q8E}*x@S{K0AZgRHd7*(>Cdv0+i%7p?~f(=P!^P9?I8Q!eO{oFgw8!#gD)H&C+3y{hL!$z{EU&f@mB4yMP6Qk!R<#$Ch6rqvp(qi<nT0IZs#0`iXR1`4yJ0~<12#{O0U2l8x9^nPY%JF=aMN=j~h)MJ&Ibu(K31ES*;aZiHz^e^04bvIO%P{?FEp^+FpFgVvm7F(F3xG->Y><QWu=v+~O00H&b*1-PC6vw#d)n~gg=WHM3LC!dl?A5;G0kz41A2}?3In|3^l{pz@7-Wo>x2s%xXf0cXv;*9@{P<wPC@njP{MZF-V1%+;7BRCKW?M?g0*q@%CkY|H(8PFee8mlcKlgS05?BDx@v~hUplY)lvRXGTDiJBwonm*BK|r9uH=PfKS*x2UkFED54qfNCPQ@7kVz!Nv_`$#d$9MVPd5iDZsRA4V|6C^3!i6G<=ZrRaoY213nQj>xDBd3jdWNqlJmdK^G#dsQ;H8qm;bsc<;A8kkLMo&7{2m|Ooqs&Uafr|OwU<H^qeWmVZ$r(WnL2^D_X=Z_{1U9Xb{t*tN@DInu*>WS7?7<8O>;{qI^^z{NAm>qBS^X^HH2L)zXS?76q{)ek{=?{V>tQXChzUl{xC>RDRB-==f?0zzJh9g-uA|RS4WauHx%XHUlSY)kPZj{*FwhKp|Er#2|)F8wIBorUTq?;?zh!369^B64Q~Y2+zRYKjKcCIukoYt?NS~Y4J&Bb7*%rhaV#bK-JI=_omG?e!PM%Z3O7>oSLo@fo(7s5%8Ew;v1?sh!joy?8;E?BuJfKYH>D;*feHWCb&ITY|x;8l0OH(nkTMtY!>k1?S+1z;A!4$)FPF=sx2TJ@Pay}vtS?f_8W(j)Fw2el52Aof$+W+dJnabqPXX92L0fSI!JR)Bd68hFYFX?e;L0NF!9|1@JG5@Xomw50{_q_*nxMf2lhT4$M)k{Y%s7z=>=C9L#RmIe+2s0-7q9tAQHmtzRTwT00"),3,None,[{"id":33,"lc":0,"pb":1}])
J=a2("<39I",b,0);cm=a2("<1064H",b,156);I=a2("<370I",b,2284);cn=a2("<26Q",b,3764);cv=b[3972:16836];co=b[16836:];bd=I[:8];y=I[8:16];z=I[16:32];N=I[32:36];M=I[36:40];a0=I[40:44];Q=I[44:60];be=S(I[60+5*i:65+5*i]for i in A(7));Z=I[95:121];a4=I[185:203];c3=I[203:227];aj=I[305:370];a9,c4,aa,bf,al,cp,a3,c5,bt,bg,c6,cq,am,q,a5,bh,ab,ax=I[229:247];ac=I[247:249];bi=I[249:251];an=I[251:267]
def bo(a):return a+(a>>1 if a<100 else a>>3 if a<500 else a>>4)+(16 if 100<=a<500 else 64)
def b7(c,a):b=a+(a>>4)+(c<<4)+2048 if a<500000 else a+(a>>7)+(c<<3)+2048 if a<20000000 else a+(a>>8)+(c<<2)+2048;return((b<<9)+(b<<7)-(b<<3)-(b<<2)<<46)+c
ad=S(b7(u,s)for u,s in zip(Z,cn));ay,bj,c7,e,m,f,D,C=16384,20480,24576,28672,29696,30208,30464,30496
def ak(a):return[a[z]+Q[z]&B for z in A(16)]
def az(a,b):return a8(a,b)==a8(a,ak(b))
def H(a):return(a>>2^a<<30^a>>13^a<<19^a>>22^a<<10)&B
def E(a):return(a>>6^a<<26^a>>11^a<<21^a>>25^a<<7)&B
def L(a):return(a>>7^a<<25^a>>18^a<<14^a>>3)&B
def X(a):return(a>>17^a<<15^a>>19^a<<13^a>>10)&B
def F(b,c,a):return a^b&(c^a)
def G(a,b,c):return a&b|c&(a^b)
def ae(a):
 b=0
 if a&h==0:b+=16;a>>=16
 if a&255==0:b+=8;a>>=8
 if a&15==0:b+=4;a>>=4
 if a&3==0:b+=2;a>>=2
 return b+(0 if(a&1)else 1)
def n(a,b):return L(a+b&B)-L(a)&B
def b0(a):return n(a,a9)==c4
def bk(a):return n(a,aa)==bf
def af(a):return n(a,al)==cp
def r(b):a=n(b,a3);return 1 if a in(536919648,0xE000BE60)else 2 if a in(536919520,0xE000BDE0,536952416,0xE0013E60,536952288,0xE0013DE0)else 0
def a8(m,p):
 a=j(p)+[0]*23
 for e in A(16,39):a[e]=a[e-16]+L(a[e-15])+a[e-7]+X(a[e-2])&B
 b,f,c,i,d,g,h,k=m
 for n in A(39):l=k+E(d)+F(d,g,h)+J[n]+a[n]&B;o=H(b)+G(b,f,c)&B;k,h,g,d,i,c,f,b=h,g,d,i+l&B,c,f,b,l+o&B
 return[v+c&B for v,c in zip((b,f,c,i,d,g,h,k),m)]
def c8(b):a=a8(bd,[0x44433452,b&B,b>>32&B,0x52484F57]+[0]*12);return a[0],a[1],a[2],a[3]
def b1(b,f):
 c=[b[3],b[2],b[1],b[0]]+[0]*16;d=[b[7],b[6],b[5],b[4]]+[0]*16
 for a in A(16):e=d[a]+E(d[a+3])+F(d[a+3],d[a+2],d[a+1])+J[a]+f[a]&B;d[a+4]=c[a]+e&B;c[a+4]=e+H(c[a+3])+G(c[a+3],c[a+2],c[a+1])&B
 return c,d
def b2(a,c,d):b=a[7]+E(a[4])+F(a[4],a[5],a[6])+c+d&B;return[b+H(a[0])+G(a[0],a[1],a[2])&B,a[0],a[1],a[2],a[3]+b&B,a[4],a[5],a[6]]
def c9(c,s,t,u,v):
 h=[c[3],c[2],c[1],c[0],s,t,u,v,*M,0,0,0,0];e=[c[7],c[6],c[5],c[4],0,0,0,0,0,0,0,0,*N];b=[0]*12+[*a0]
 for a in A(12):
  o,w,x,y,p=h[a],e[a],e[a+1],e[a+2],e[a+3]
  if a<8:n=h[a+3];m=h[a+4]-H(n)-G(n,h[a+2],h[a+1])&B;e[a+4]=o+m&B
  else:m=e[a+4]-o&B
  b[a]=m-w-E(p)-F(p,y,x)-J[a]&B
 g=[*b,0,0,0,0];l=[*ak(b),0,0,0,0]
 for i in A(16,20):
  for k in g,l:k[i]=k[i-16]+L(k[i-15])+k[i-7]+X(k[i-2])&B
 q=r(b[11])
 if g[16]!=c5 or g[17]!=bt or l[16]-g[16]&B!=0xF7801000 or l[17]-g[17]&B!=3<<30 or not(q and b0(b[8])and bk(b[9])and af(b[10])):return 0,b
 d,f=j(c),j(c)
 for a in A(18):
  d=b2(d,J[a],g[a]);f=b2(f,J[a],l[a])
  if a==7 and d[:4]!=j(M[::-1])or a==11 and d[4:]!=j(N[::-1])or a==16 and(f[0]-d[0]&B!=b8 or f[4]-d[4]&B!=256)or a==17 and(f[0]!=d[0]or f[4]-d[4]&B!=bs):return 0,b
 return q,b
def b9(c,a,b):return(a&b)if c==1 else a|b if c else a^b
def rec_u5_bp(b,m,k):
 a=[m>>5+i&1 for i in A(25)]+[k>>i&1 for i in A(5)]+[0]*K(b.g_)
 for f,j,l,g,c,h in b.g_:a[f]=b9(j,a[l]^g,a[c]^h)
 e=0
 for c,d in R(b.u_):e|=(a[d>>1]^d&1)<<c
 return e
def ao(b,a,c):return(b>>8)+(a<<c|a)&o
class bu:
 def __init__(a):
  d=a.M=[0]*30560;a.lp=[sum(1<<l for l in A(256)if l>>b&1)for b in A(8)];p=cv;w=a2("<24H",p,0);a.n_=[-k&V for k in w];a.b_=j(p[48:64]);o=0;a.s_=[(o:=o+c)-c for c in a.b_];assert o==25
  for i in A(24):bl(d,D+12,i,w[i])
  for c in A(16):U(d,D+24,c,a.b_[c]<<5|a.s_[c])
  n=lambda b,i:O(d,b,i);Z,_,aq,at=advice_slp_sram(d);a.p_=Z,_,aq,at;a.g_=S((30+i,e&3,e>>4&1023,e>>2&1,e>>14&1023,e>>3&1)for i in A(Z)for e in(n(200,i),));a.u_=S(n(240,i)for i in A(32));a.pg=S((n(260,i)>>4&1023,n(260,i)>>14&1023)for i in A(_));a.po=S(n(280,i)for i in A(24));a.l_=S((S(n(300+(l<<5),i)for i in A(n(402,l))),S(n(324+(l<<5),i)for i in A((7,7,5)[l])))for l in A(3));d[:2660]=[0]*2660;E,a9,s=advice_b8b_sram(d);a.B_=E,a9,T(d,16,19),T(d,19,19);ap=K(p)-64>>1;y=0
  for J in A(25):
   a4=J<<8;ad=m+(J<<4)
   for l in A(256):y=y+(p[64+a4+l]<<8|p[64+ap+a4+l])&h;u(d,ad,l,y)
  a.pk_,s,s=stage123_sram(d,E,a9,D+18,D+21,1<<19,1,0,0);af=ab-ax&B;a7=X(a0[3]);t=f
  for a8 in 0,1:
   for W in A(24):
    ao=-(bi[a8]<<11|w[W])-a7&v;o=[(0,0,0)]
    for i in A(32):
     I,H,C,ai,an,ae,al,ar,aj=(x>>i&1 for x in(M[1],M[0],N[1],N[0],a5,af,ao,q,am));a3=[]
     for g,ag,ah in o:
      for x in 0,1:
       a6=x+an+ag;P=a6&1
       if ar and P!=aj:continue
       if i<30:
        aa=ah+ae+(ai if C else P)-(I&H^I&x^H&x)-al
        if aa&1:continue
        a1=aa>>1
       else:a1=0
       a3+=[(g|x<<i,a6>>1,a1)]
     o=a3
    L=[[],[],[],[]]
    for g,s,s in o:
     if r(bh-g&B):C=g+a5&B;ac=-(ab-G(M[1],M[0],g)-(ax-F(N[1],N[0],C)))-a7&B;L[ac>>30]+=[g]
    for Q in A(4):
     Y=sorted(L[Q],key=lambda x:x+a5&B);z=K(Y);assert z in(8,16);u(d,D,a8*96+W*4+Q,z<<9|t-f)
     for ak,g in R(Y):U(d,t,ak,g)
     t+=z>>3
  assert t==f+256
class cr:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf"
 def __init__(a):a.c=[0]*38;a.ev=[0]*26;a.ok=1;a.gt1=0;a.gt2=0;a.vf=0;a.ca=0;a.cf=0
 def gates(a):return sum(a.c[i]*I[267+i]for i in A(38))
cw=S(cm[i*38:(i+1)*38]for i in A(28))
def cs(h,c):
 e=(1,h)+S(c);b=[0]*38
 for f,d in R(e):
  g=cw[f]
  for a in A(38):b[a]+=d*g[a]
 return b
def run_window_py(y,P,al,a2=None,U=None):
 a=cr();q=a.c;p=a6;C=an;b=y.M;j=y.lp;a1=X(a0[3])
 if U is None:U=c8(P)
 def r(a=1):q[36]+=a
 def u(*a):
  for b in A(0,K(a),2):q[a[b]]+=a[b+1]
 def a3():q[2]+=3;q[3]+=1;r()
 def O():q[2]+=7;q[3]+=1;r()
 def x(b):
  nonlocal c;q[14]+=1;r()
  if a2 is not None and a.ev[b]>=a2[b]:a.ca+=1;c=1;return 1
  q[15]+=1;a.ev[b]+=1;return 0
 def ah(a,b,c):r();q[35]+=2;return(a^b^p,a|b)if c else(a^b,a&b)
 def T(c,a,b):r();q[35]+=2;return(a^b^p,a&b)if c else(a^b,a|b)
 def k(a,b):return(a^p)if b else a
 def R(a,b,c):q[0]+=1;r(2);return(p if a else 0)if a==b else k(c,1-b)
 def Q(a,c,d):return s(s(b[ay|a&o],b[bj|c&o]),b[c7|d&o])
 def S(a,c,d,e):q[c]+=1;q[d]+=1;q[e]+=1;b=a&-a;return ae(b),a^b
 def ad(b):q[30]+=1;q[31]+=1;q[29]+=1;a=b&-b;return ae(a)if a&B else 32+ae(a>>32),b^a
 def l(a,b):q[35]+=1;return a^b
 def s(a,b):q[35]+=1;return a&b
 def z(a,b):q[35]+=1;return a|b
 def Y(a,b,e,f,c,g):d=l(a,b);return l(d,c),l(l(e,f),l(g,z(s(a,b),s(d,c))))
 def Z(o,h,q,e,j,a,b,c):
  g=d=0;r(3)
  if a&1==0:
   m=o;k=l(h,q)
   if a>>1&1:f=k^p;i=s(e,j);d=i^p;b,c=n(b,c,i)
   else:f=k;d=z(e,j)
  else:
   m=o^p
   if a>>1&1:f=h;d=e^p;b,c=n(b,c,e)
   else:
    f=h^p
    if a>>2&1:g=2;a=a+8&31
    else:g=1
  return s(m^p,f^p),d,g,b,c,a
 def _(c,d,f,j,h,e,g,a,b):
  if e==0:m=l(d,h);i=(z if g else s)(f,j);return s(c,k(m,g)),*n(a,b,i)
  if e==1:return s(c,d^p),*n(a,b,f)
  return s(c,d),a,b
 def n(a,c,b):return l(a,b),l(c,s(a,b))
 def ai(a,c,e,b,d):
  r(2)
  if e:f=k(d,c);q[35]+=4;return a&b|(a^b)&f
  q[35]+=1;return(a|b)if c else a&b
 def I(b,c,f,a,g):
  r(2)
  if f:d=k(g,c);e=l(a,d);q[35]+=3;return(b^d)&e^d,e
  q[35]+=1;return b|a if c else b&a,k(a,c)
 def am(a,d,c,b):
  r()
  if c:a=l(a,b)
  r();return k(a,d)
 def a7(a,b,c):q[35]+=2;return(a^b^p,a|b)if c else(a^b,a&b)
 def aj(a5,L,bn,H):
  ar=H&V;bo=(bn&V)+ar;ce=bo&V;c1=bo>>11&1;q[12]+=1;b1,aw,a6,Z,Y=([0]*L for _ in A(5));ad,at,au,bl=[-1,-1],[[],[]],[0,0],[0,0];B=(H>>11)+ac[0]&d;G=(H>>11)+ac[1]&d
  def ax(a):
   f=a&127
   if f&120==120:return 3
   g=a+8&d;h=a>>3&1;c=0
   for b in 0,1:e=g if(h^b)else a;i=e>>4&1^b;j=e>>5&1^b;k=e>>6&1^b;c+=13 if i else 7 if j else 1 if k else 0
   return 0 if c<=14 else 1 if c<=20 else 2
  for m in A(L):
   X=e|a5+m<<5;b1[m]=b[X|22];aw[m]=b[X|28];b8=b[X|29];u(4,1,5,1,36,3,12,2,11,2);Z[m]=0 if ar+(b8>>16)<2048 else 1 if ar+(b8&h)>=2048 else 2
   if Z[m]<2:
    t=Z[m]
    if not at[t]:
     au[t]=(H>>11)+ac[0]+t&d;bl[t]=(H>>11)+ac[1]+t&d;ad[t]=ax(au[t]);u(15,2,3,2,36,2,0,8)
     if x(8 if ad[t]<3 else 9):return None
    Y[m]=ad[t]
    if x(10+Y[m]):return None
    at[t]+=[m]
   else:
    ao=B&127;Y[m]=5 if ao in(119,127)else 4 if ao&120==120 else 3 if ao&7==7 else ax(B);q[0]+=8
    if x(14+Y[m]):return None
  def br(i,g):
   r();f=[];c=[]
   for a in A(L):j=e|a5+a<<5;h=b[j|i];f+=[[k(h,g&1)]+[0]*10];c+=[h if g&1 else 0]
   for d in A(1,11):
    l=g>>d&1;r()
    for a in A(L):f[a][d],c[a]=a7(b[e|a5+a<<5|i+d],c[a],l)
   return f,c
  cf,c2=br(0,bn);bv,c0=br(11,ce);r();a3=[None]*L;a9=[None]*L
  for m in A(L):
   az=l(l(c0[m],b1[m]),c2[m])^k(0,c1^(Z[m]==1));a6[m]=az;E=bv[m]+cf[m]+[az];q[35]+=K(y.pg)
   for bw,bx in y.pg:E+=[E[bw]^E[bx]]
   a3[m]=[E[o_]for o_ in y.po];a9[m]=[[0]*4,(E[45],E[6],E[20],E[3],E[25],E[58],E[67],a3[m][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]
  def J(a,b,c):return l(l(a,b),c)
  def U(a):return[a>>j&1 for j in A(19)]
  def W(a,b,c):return k(a,c)if b is None else l(a,b)
  def bp(b,c,d,a):return(s(b^p,a^p)if c else s(b,a))if d==0 else z(b,a^p)if c else z(b^p,a)
  def bu(c,b,I,B,a,t,x,g,h,y,z,A,F,G,H,K,r):a=s(a,I);D=C(11,x,B);i=k(w(14,t),c);j=C(14,k(f[4],c),i);m=C(15,y,j);a=s(a,k(w(15,l(F,j)),c)^p);E,d=v(12,g,D);u,e=v(13,h,E);a=s(a,l(u,i)^p);n=C(16,z,m);a=s(a,w(16,J(G,d,m))^p);q=C(17,A,n);a=s(a,k(w(17,J(H,e,n)),c)^p);o[0][b]=s(s(a,k(w(18,l(q,K)),c)^p),l(r,d)^p);o[5][b]=g;o[6][b]=h;o[11][b]=d;o[12][b]=e
  def af(b):c=C(7,f[0],b);h,d=v(8,f[1],c);i,e=v(9,f[2],h);a,g=v(10,f[3],i);return a,d,e,g,s(bm,w(11,l(a4,a))^p)
  def F(c,a,b):return(z if c else s)(a,b)
  def bs(c):d=lambda ix,a,b:F(c[ix],a,b);return d,lambda ix,a,b:(d(ix,a,b),k(b,c[ix])),lambda ix,a:k(a,c[ix])
  def bq(U,aj,ak,al,a4,ae,ag,A,a3):
   nonlocal C,v,w;C,v,w=bs(U)
   for b in 0,1:
    a6=k(0,b);q=k(f[5],U[7]^b);ah,x,G,y,ai=af(q);o[9][b]=x;o[10][b]=G;N=l(f[7],x);B=l(f[8],G);D=l(f[9],y);V=l(f[11],x);a8=l(f[13],x);P=l(T,s(M^p,x));ab=J(a1,x,G);a9=l(f[14],G);X=J(f[17],G,y);aa=l(f[19],y);ac=l(f[18],y);t=J(f[10],y,A)if a4 else l(f[10],y)^p
    for z in 0,1:
     e=b<<1|z;O=U[3]^z;u=aj[z];j=ak[z];m=al[z];n=H=K=0
     if a4:
      S=bp(t,O,b,A)
      if not O:r(3);d=F(u,N,S);c=F(j,B,d);E=l(F(m,D,c),q)^p;g,h,i=k(S,u),k(d,j),k(c,m)
      else:R=ag if z else ae;d,g=I(N,u,R>>4&1,S,A);c,h=I(B,j,R>>5&1,d,A);ad,i=I(D,m,R>>6&1,c,A);E=l(ad,q)^p
      o[7][e]=g;o[8][e]=h;o[13][e]=k(t,O^b)
     elif O==b:
      n=u^b;g=None;d=N if n else a6
      if a3:r(4)
      if n:c=F(j,B,d);h=k(d,j);a0=0
      else:H=j^b;h=None;c=B if H else a6;a0=1-H
      if a0:K=m^b;i=None;E=l(D,q)^p if K else k(q,1-b)
      else:E=l(F(m,D,c),q)^p;i=k(c,m)
      o[7][e]=k(0,n);o[8][e]=k(0,H)if h is None else h;o[13][e]=t^p
     else:
      if a3:r(4)
      d=F(u,N,t);c=F(j,B,d);E=l(F(m,D,c),q)^p;g,h,i=k(t,u),k(d,j),k(c,m);o[7][e]=g;o[8][e]=h;o[13][e]=t
     if g is not None:a7=l(g,i);_=l(V,a7);a5=l(X,a7);Z=l(P,s(M^p,g))
     else:_=W(k(V,n),i,K);a5=W(k(X,n),i,K);Z=l(P,M^p)if n else P
     Q=lambda a:W(a,g,n);L=lambda a:W(a,h,H);Y=lambda a:W(a,i,K);bu(b,e,ai,ah,E,_,Q(a8),L(a9),Y(aa),Q(f[15]),L(f[16]),Y(f[20]),L(ab),a5,L(ac),Q(a2),Z)
  def bt(w,j,v,t,u,e,g,h,d,k,m,n):c,i,q=(l(d,e),l(k,g),l(m,h))if n else(e,g,h);b=lambda a,r:l(a,r)if n else a;o[7][j]=c;o[8][j]=i;bu(w,j,v,t,u,b(l(f[11],c),m),l(f[13],c),l(f[14],i),l(f[19],q),b(f[15],d),b(f[16],k),b(f[20],m),J(a1,e,i),b(J(f[17],g,q),d),b(l(f[18],h),k),b(a2,d),l(T,s(M^p,c)))
  def ay(F,E,G):
   nonlocal C,v,w
   if G:q[35]+=4
   for a in 0,1:
    r=U(E if a else F);C,v,w=bs(r);e=z if a==0 else s
    for b in 0,1:
     d=b<<1|a;h=k(f[5],r[7]^b);B,y,A,c,D=af(h);i=b==a
     if i:g=l(f[10],c)^p;j=e(l(f[7],y),g);m=e(l(f[8],A),j);n=l(e(l(f[9],c),m),h)^p;t,u,x=k(g,1-a),k(j,1-a),k(m,1-a);o[13][d]=g
     else:t=u=x=0;n=k(h,1-b);o[13][d]=l(f[10],c)
     bt(b,d,D,B,n,y,A,c,t,u,x,i)
  C=v=w=None
  for t in 0,1:
   b4=at[t]
   if not b4:continue
   bh,aa,bk=au[t],bl[t],ad[t];g=U(bh);q[0]+=2;r(30 if bk<3 else 26);N,P,O=k(0,g[1]),k(0,g[2]),k(0,g[1]^g[2])
   for m in b4:
    f=a3[m];o=a9[m];bm=aw[m];o[2]=[N,N];o[3]=[P,P];o[4]=[O,O];M=k(a6[m],g[0]);T=l(s(M,k(f[22],g[0])),k(f[23],g[0]^g[1]));a4=k(f[6],g[0]);a1=k(f[12],g[0]);a2=k(f[21],g[0])
    if bk<3:bq(g,(g[4],aa>>4&1),(g[5],aa>>5&1),(g[6],aa>>6&1),0,0,0,0,0)
    else:ay(bh,aa,1)
  for m in A(L):
   if Z[m]!=2:continue
   X=e|a5+m<<5;f=a3[m];o=a9[m];bm=aw[m];av=Y[m];a8,b9,ba,bb,bc=[b[X|23+i]for i in A(5)];ap=l(b9,ba)^p;c7=p,a8,b9,ba,s(ap,a8)^p,ap,p,bb,0,bc,s(bc^p,s(bb,ap)^p);c9=H&1;bg=H>>1&1;r(2);a0=(p if bg else a8)if c9 else a8 if bg else 0
   for ae in A(2,11):aq=H>>ae&1;r();a0=(p if aq else a0)if ae==6 else(a0 if aq else 0)if ae==8 else F(aq,a0,c7[ae])
   D=a0;u(15,2,3,2,36,2);be=l(f[22],D)
   def ag(b,e):r();a,d,g,h,i,c=(a6[m]^p,be^p,f[23],f[6]^p,f[12]^p,f[21]^p)if b else(a6[m],be,l(f[23],D),f[6],f[12],f[21]);q[0]+=1;r();return a,l(s(a,d),k(g,b^e)),h,i,c
   def ah(b,a,c,d):
    g=k(D,b)if c else k(0,b)
    if c:r();f=k(D,a)if d else k(0,a);e=k(D,b^a)if(c^d)else k(0,b^a)
    else:f,e=k(0,a),k(0,b^a)
    q[0]+=1;return g,f,e
   if av<4:
    b5=av==3;g=U(B);M,T,a4,a1,a2=ag(g[0],g[1]);r(13);N,P,O=ah(g[1],g[2],g[0],g[0]&g[1]);o[2]=[N,N];o[3]=[P,P];o[4]=[O,O];b2=b3=0
    if b5:b2=B^B+1&d;b3=G^G+1&d;q[15]+=2;q[13]+=2;r(2)
    bq(g,(g[4],G>>4&1),(g[5],G>>5&1),(g[6],G>>6&1),b5,b2,b3,D,1)
   elif av==4:q[3]+=1;r(25);ak=B&1;al=B>>1&1;M,T,a4,a1,a2=ag(ak,al);N,P,O=ah(al,B>>2&1,ak,ak&al);o[2]=[N,N];o[3]=[P,P];o[4]=[O,O];ay(B,G,0)
   else:
    q[3]+=1;r();cd=B,G;c3=B^B+1&d,G^G+1&d;q[15]+=2;q[13]+=2
    for S in 0,1:
     g=U(cd[S]);R=U(c3[S]);M,T,a4,a1,a2=ag(g[0],g[1]);o[2][S],o[3][S],o[4][S]=ah(g[1],g[2],R[1],R[2]);C=lambda j,a,c:ai(a,g[j],R[j],c,D);v=lambda j,a,c:I(a,g[j],R[j],c,D);w=lambda j,a:am(a,g[j],R[j],D);by=w(7,f[5])
     for Q in 0,1:
      bd=Q<<1|S;bf=k(0,Q);b7=by^bf;c4,bi,bj,ab,c8=af(b7);r(2)
      if not R[3]:an=k(l(f[10],ab),g[3]^Q);b6=bf if g[3]==Q else an
      else:b0=J(f[10],ab,D);an=k(b0,g[3]^Q);b6=bp(b0,g[3],Q,D)
      c5,ca=v(4,l(f[7],bi),b6);c6,cb=v(5,l(f[8],bj),c5);bz,cc=v(6,l(f[9],ab),c6);o[13][bd]=an;bt(Q,bd,c8,c4,l(bz,b7)^p,bi,bj,ab,ca,cb,cc,1)
  return a9
 def ak(p,r,g,e):
  q[12]+=2;q[0]+=180;o=p+r&V;m=o+(g&V);l=lambda z,n:[z>>i&1 for i in A(n)];b=l(m,11);a=l(o,11)+[0]*21;d=l(g,30);c=[0]*31;c[11]=m>>11&1;a[14]=e;a[25]=b[7]^e^a[10]
  for j in A(4):a[18+j]=b[j]^a[3+j]^a[7+j]
  c[18]=d[18]^b[0]^b[3]^b[7]^e^a[3]^a[4]^a[6]^a[7]
  def h(e,f):
   for b in A(e,f):c[b+1]=G(a[b],d[b],c[b])
  h(18,22)
  for j in A(3):a[15+j]=d[19+j]^b[1+j]^b[4+j]^b[8+j]^c[19+j]^a[4+j]^a[5+j]^a[7+j]^a[8+j]
  c[14]=d[14]^d[21]^b[10]^b[6]^c[21]^e^a[0]^a[7]^a[9];h(14,17);f=[d[j]^c[j]for j in(15,16,17,19,20,21)]
  for j in A(3):a[26+j]=f[j]^b[j]^b[4+j]^b[8+j]^a[1+j]^a[3+j];a[22+j]=a[26+j]^f[3+j]^b[1+j]^a[4+j]^a[5+j]^a[8+j];a[11+j]=a[22+j]^b[4+j]^a[7+j]
  a[29]=d[11]^f[0]^f[3]^b[1]^b[8]^c[11]^e^a[1]^a[4]^a[5]^a[8];h(22,24)
  for j in 0,1:a[30+j]=a[26+j]^a[27+j]^f[4+j]^d[23+j]^c[23+j]^b[2+j]^a[5+j]^a[6+j]
  k=sum(a[i]<<i for i in A(32));assert L(k)-k&v==g;return k
 q[34]+=26+1;q[33]+=26+1;r(26+3);c=0
 def a4(a0,T,s,C,al,Q,Z,aw):
  u(0,29,4,1,24,24,28,19);S=y.s_[Z];R=y.b_[Z];a9=aj(S,R,C,Q)
  if a9 is None:return 1
  for Y in A(R):
   aq=S+Y;d=a9[Y];b7,b8,bd,b4,b3,b5,b6,b2=d[1]
   for e in A(4):
    k=e&1;p=e>>1;b1=d[0][e]
    for a3 in A(4):
     a8=a3<<6;j=b1>>a8&W;O()
     if not j:continue
     if x(20):return 1
     q[29]+=22;c=lambda z:z>>a8&W;ah,P,ai=c(d[2][k]),c(d[3][k]),c(d[4][k]);at=c(b2)^c(d[7][e])^c(d[9][p])^c(d[11][e]);_=c(b4)^c(b3)^c(b5)^c(b6)^c(d[8][e])^c(d[10][p])^c(d[12][e]);au=(c(d[5][e])^c(b7)^ah)&at^_^ai;av=(c(d[6][e])^c(b8)^c(bd)^P)&_^c(d[13][e])^P;j&=~(au|av)&W;O()
     while j:
      ar,j=ad(j)
      if x(21):return 1
      ay=a3<<6|ar;a7=g(b,m|aq<<4,ay);u(36,1,32,1,26,1,9,1);ap=a7&V;a2=a7>>11;am=Q+(ac[k]<<11|y.n_[a2])&v;q[0]+=68;q[23]+=1;I=ak(ap,C,am,p);ao=L(I)-I-al&B;K=-ao-a1&B;ax=K>>30;i=I-C&B;an=K-i&B;u(28,7,24,6,25,1,36,1)
      if not af(an):O();continue
      a6=g(b,D,k*96+a2*4+ax);n=a6>>9;X=a6&255;u(36,1,32,1,26,1,9,1)
      if x(23 if n>8 else 22):return 1
      ba=b[f|X];bb=b[f|X+1&255]if n>8 else 0;u(4,4+(n>8),36,1)
      for U in A(n):
       r();h=(ba if U<8 else bb)>>(U&7)*32&B;l=h+a5&B;b9=ab-G(M[1],M[0],h)&B;o=i+b9&B;u(28,4,24,11,25,1,0,1,36,2)
       if(o^l)&t or G(M[0],h,i)-F(N[0],l,o)&B!=aw:continue
       if x(24):return 1
       ae=s+(M[1]-H(M[0])-G(M[0],h,i))&B;aa=T+(M[0]-H(h)-G(h,i,s))&B;bc=N[0]-M[0]-aa-E(l)-F(l,o,ae)-J[8]&B;u(28,13,24,19,25,1,36,1)
       if not b0(bc):continue
       if x(25):return 1
       u(28,420,24,596,25,35,0,14,36,28,37,2);w,ag=c9(a0,T,s,i,h)
       if w==1:a.gt1+=1
       elif w==2:a.gt2+=1
       else:a.vf+=1
       if w and az(a0,ag):a.cf=1
       return 1
      O()
  return 0
 def aa(bx):
  nonlocal c;r();q[12]+=1;q[11]+=1;br=[bx&B,P&B,P>>32&B,970735620,*U,P>>64&B]+[0]*7;am=a8(bd,br);q[37]+=1;a4,ad,cr,cd,a5,at,cq,cs=am;c3,b1,bq,g=bv(am);K=cd-c3&B;by=b1+bg-9246132&B;bw=bq+9246132-bg&B;c0=a4^ad;bz=a4&ad;c2=a5^at;m=(g>>15)-65528&w;v=m+(K>>15)&w;u(24,14,28,15,15,2,11,3,36,3);bl=(g&7)-7;J=bl&7;bo=1 if bl<0 else 0;a=[0]*15;au=g>>3&1;u(28,13,24,10,0,4,36,2);a[3]=k(j[0],au^bo);D=(0 if au else j[0])if bo==0 else j[0]if au else p
  for b in A(4,9):a[b],D=T(g>>b&1,j[b-3],D)
  bp=D;ax=(g>>9&15)-7;bf=ax-1;bs=1 if ax<0 else 0;bt=1 if bf<0 else 0
  for b in A(9,13):a[b]=R(ax>>b-9&1,bf>>b-9&1,bp)
  D=R(bs,bt,bp);a[13],D=T(g>>13&1,j[6],D);a[14],C=T(g>>14&1,j[7],D);ao=J+(K&7);c1=ao&7;E=[0]*15;ai=K>>3&1;r(2);E[3]=k(a[3],ai^(ao>=8));an=(a[3]if ai else 0)if ao<8 else p if ai else a[3]
  for b in A(4,15):E[b],an=ah(a[b],an,K>>b&1)
  av=an;b7=l(C,av);ag=l(a[3],a[14]);W=l(a[4],C);ay=l(a[5],C);az=l(a[6],C);a6=l(E[10],b7);z=[l(E[b+6],E[b+11])for b in A(4)];bj=l(a[13],z[0]);bk=l(ag,z[1]);b0=l(W,z[2]);M=bg+b1+1+(G(J,a4,ad)&7)+(F(c1,a5,at)&7)+(~J&7)&31;ab=a[3]^p;L=a[4]^p
  for t,bn,ck,cl in(3,8,a[3],E[3]),(4,16,a[4],E[4]):
   for a1,ak,bi in(a4>>t&1,ad>>t&1,ck),(a5>>t&1,at>>t&1,k(cl,1-(a5>>t&1))):
    r(2)
    if a1==ak:M=M+bn&31 if a1 else M
    elif bn==8:ab,L=n(ab,L,bi)
    else:L=l(L,bi)
  if m&127>=8 and 8<=v&1023<=1022:
   q[0]+=4;r(8);O,Q,aq,ac,S=(J>>2^m>>7)&1,m>>8&1,v>>10&1,v>>11&1,v>>12&1;ar,al,aw,c4,c5,f=Z(k(bj,O^aq),k(bk,Q^ac),k(a[13],O),k(ag,Q),k(z[1],ac),M^(v>>14&1)<<4,ab,L);q[0]+=3;r(4);H=(m>>9^1-(m-1&1))&1;ce,cp,cj=(k(W,H),k(W,1-H)),(k(b0,H^S),k(b0,1-(H^S))),(k(a6,v&1),k(a6,1-(v&1)));ch,ci=k(z[2],S),k(z[3],v>>13&1);ca=f>>2&1;ba,b5,b6=[],[],[]
   for I in 0,1:c8,a1,ak=_(ar,cp[I],ce[I],ch,al,aw,ca,c4,c5);ba+=[c8];b5+=[a1];b6+=[ak]
   bc=f>>3&1;cb=(f>>4^bc)&1;b8,b9,cc,V=m>>10&1,m>>11&1,m&127,[0]*8
   for a3 in A(4):I=a3&1;X=cc-a3;bh=X-1;u(4,1,0,3,36,4);cf=k(a[5],(X>>1^b8)&1)if(X&1)else k(ay,(b8^1-(bh>>1&1))&1);cg,ae=(a[6],(X>>2^b9)&1)if(X&3)else(az,(b9^1-(bh>>2&1))&1);y,af=Y(cf,ci,cg,cj[I],b5[I],b6[I]);af=k(af,cb^ae);bb=s(ba[I],k(y,1-bc));V[a3]=s(bb,af);V[a3+4]=s(bb,af^p)
  else:
   if x(0):return
   V=[]
   for bu in A(8):
    u(36,3,4,1,5,1,15,5,13,6,0,2,3,2);d=(g>>15)-(65528|bu)&w;o=d-1&w;bm=not(d^o)&2;aj=not(d^o)&4;a2=d&127!=0;e=d+(K>>15)&w;b2=e+1&w;b3=e-1&w;a7=not(b2^e|b3^e)&31744;ae=be=0;O=(J>>2^d>>7)&1;Q=d>>8&1;H=(d>>9^1-(o&1))&1;aq=e>>10&1;ac=e>>11&1;S=e>>12&1
    if a2 and a7:r(14);q[0]+=3
    else:r(2+(8 if a2 else 6)+(5 if a7 else 0))
    if a2:h=k(a[13],O),k(ag,Q),k(W,H),k(a[5],(d>>1^d>>10)&1)if bm else k(ay,(d>>10^1-(o>>1&1))&1),a[6]if aj else az;ae=(((d>>2 if aj else 1-(o>>2&1))^d>>11)&1)<<4
    else:N=[R(d>>b+7&1,o>>b+7&1,C)for b in A(5)];h=k(l(a[13],N[0]),J>>2&1),l(ag,N[1]),l(k(W,1-(o&1)),N[2]),l(k(a[5],d>>1&1)if bm else k(ay,1-(o>>1&1)),N[3]),l(k(a[6],d>>2&1)if aj else k(az,1-(o>>2&1)),N[4])
    if a7:i=[k(z[b],e>>10+b&1)for b in A(4)]+[k(a6,e&1)];be=(e>>14&1)<<4
    else:
     c7,c6=s(C^p,av),s(C,av^p);i=[]
     for b in A(5):t=b+10;ap=(b2^e)>>t&1;b4=(b3^e)>>t&1;r(3);i+=[l(z[b]if b<4 else k(a6,e&1),k(0 if not(ap|b4)else b7 if ap&b4 else c7 if ap else c6,e>>t&1))]
     r()
    cm,cn,co=(k(bj,O^aq),k(bk,Q^ac),k(b0,H^S))if a2 and a7 else(l(h[0],i[0]),l(h[1],i[1]),l(h[2],i[2]));f=M^ae^be;y,a0=Y(h[3],i[3],h[4],i[4],ab,L);ar,al,aw,y,a0,f=Z(cm,cn,h[0],h[1],i[1],f,y,a0);c9,y,a0=_(ar,co,h[2],i[2],al,aw,f>>2&1,y,a0);r(2)
    if f>>3&1:y^=p;f^=16
    V+=[s(c9,s(y^p,k(a0,f>>4&1)))]
  a9(am,V,g,K,by,bw,c0,bz,c2)
 def a9(I,al,a5,ah,ac,ab,ae,ad,ai):
  k,P,V,am,af,R,a7,a7=I
  for D in A(8):
   u(4,1,5,1,36,1);ak=al[D]
   for T in A(8):
    m=ak>>T*32&B;a3()
    while m:
     aa,m=S(m,27,28,24);U=T<<5|aa;a2=0x7FFC0E07|(U&63)<<3|(U>>6&3)<<13|D<<15;a=a5-a2&B;K=a+ah&B;e=ac+H(a)+(a&ae|ad)+E(K)+(K&ai^R)-a&B;i=e>>5&av;O=e>>26&15;u(24,8,28,7,14,1,36,1);h=0
     if i>=67:
      Y=i>>8&o;g=i&255;Z=ao(i,O,8);_=ao(i,O,7);u(5,1,36,1)
      if x(1 if g>=67 else 2):return
      n=Q(Y,Z,_);q[1]+=132;a8=0 if g>=67 else Q(Y-1,Z-1,_-1);u(12,2 if g>=67 else 5,0,1 if g>=67 else 0,36,4 if g>=67 else 3);h=sum((n>>pc&1 if pc>=0 else a8>>pc+256&1)<<c for c in A(16)for pc in(g-C[c],))
     else:
      if x(3):return
      for c in A(16):f=(e>>5)-C[c]&0x7FFFFFF;d=f&av;N=f>>21&15;n=Q(d>>8,ao(d,N,8),ao(d,N,7));u(20,1,12,2,1,255);h|=(n>>(d&255)&1)<<c
     u(8,1,36,1)
     while h:
      c,h=S(h,10,12,7)
      if x(4):return
      f=(e>>5)-C[c]&0x7FFFFFF;d=f&av;a6=f>>21&15;t=(f&33554431)<<5;W=d>>14^a6*5;ap=1+((W>>5)+(W&31))%31;u(0,263,20,1,2,2,4,4,5,1,6,1,17,1,36,1);X=b[d&aw];p=sum(1<<s for s in A(25)if X>>10*s+5&31==ap)
      while p:
       an,p=S(p,18,19,16)
       if x(5):return
       l=rec_u5_bp(y,t,X>>an*10&31);w=L(l)-l&B;u(1,120,0,215,24,2,28,1,22,1,36,1)
       if w&v!=t:u(17,1,36,1);continue
       if x(6):return
       r=(e-w&B)>>30;u(28,1,0,1,36,1)
       if(r^r>>1)&1:u(17,1,36,1);continue
       if x(7):return
       aj=r<<30|9240596|(173+C[c]&255)<<5;j=e+a+l+ab&B;ag=am+a-H(k)-G(k,P,V)&B;M=V+j-H(a)-G(a,k,P)&B;a0=-H(j)-G(j,a,k)-R-E(M)-F(M,ag,af)-J[2]&B;z=bt-l-a0&B
       if a4(I,a,j,a0,z,z-a1&v,c,aj):return
       u(17,1,36,1)
      u(8,1,36,1)
     a3()
 for ag in A(al):
  if c:break
  aa(ag)
  if not c:
   r()
   if not a.ok:a.ca+=1;c=1
 u(34,26,0,128,9,128,11,128,12,128,35,128,36,24);return a
def bv(k):d,l,i,n,e,m,g,j=k;f=H(d)+G(d,l,i)&B;h=-f-j-E(e)-F(e,m,g)-J[0]&B;b=g+J[1]&B;c=c5-cq-c6-h+b&B;a=b-c&B;return f,c,a,c6-a&B
def bp(s=8,t=8,w=0):
 d,e,h=[],[],[]
 for i in A(32):
  b=1 if i<8 else 2
  if(b==1 and K(d)>=s)or b==2 and K(e)>=t:continue
  v,c,m,n,o=a2("<2H3I",co,i*16);j,q=divmod(v,24576);u=c8(j);f=[q,j,0,970735620,*u]+[0]*8;g=a8(bd,f);k,k,k,p=bv(g);l=p-(0x7FFC0E07|(c&63)<<3|(c>>6&3)<<13|c>>8<<15)&B;r,a=c9(g,l,m,n,o);assert r==b;(d if b==1 else e).append((a[8],a[9],a[10],a[11]))
  if w:h+=[(b,f,a,ak(a))]
 return d,e,h
def s(b,e):c=e^b;a=e&p;d=c>>1;return(-1,0)if(c&1)or(a^p)&(d^b)else(a,d&a)
def cc(ss_,W,bk,d3,ax,ay,bw,bx):
 a1=[z[i]-Q[i]&B for i in A(16)];d6,d7=b1(y,a1);d8,db=b1(y,z);au,av=0xCC19E60C,0xF9983C0F
 def b0(b,d,e):
  c=[];a=0
  while 1:
   if n(a,d)==e:c+=[a]
   a=a-b&b
   if not a:return c
 bp,br=b0(au,a9,c4),b0(av,aa,bf);ds,dt,c3,c5=K(bp),K(br),~au&B,~av&B;bg=lambda cm,cv,cd,D:any(rm>=0 and not(rv^cv)&rm&cm for rm,rv in(s(D,cd),));o=[0]*24
 for j in A(4):
  for c7,N in(0,d6),(2,d7),(4,d8),(6,db):U(o,c7,j,N[16+j])
 for j in A(16):U(o,8,j,a1[j]);U(o,12,j,z[j])
 c(o,16,I[227]);c(o,17,I[228]);bo={m:[0,0,0.0,0]for m in bk}
 for si,(am,bt,bu,dh,di)in R(be):
  a8=lambda x,m:(x&p,(m^x)>>1&(x&p));ap=((*a8(am,3<<30),am),)+((0,0,0),)*5;aq=a4[:3],a4[3:6],(*a8(bt,b8),bt),(0,0,0),(*a8(bu,3<<30),bu),(dh,di,0);b9=am==t;bs=a7(f"{ss_}|c{si}");cg=bs.getrandbits;C=[o[:]for _ in A(W)];bi=0.0;bd=0
  for a in A(18,24):
   bm=(256,768,768,32,128,16)[a-18];l=[];an=0.0;k=a<23;a6,ae,dm=aq[a-18];dc,de,cx=ap[a-18];h=a-12;d9,dd,da=ap[a-17]if k else(0,0,0);dl,do,dn=aq[a-17]if k else(0,0,0)
   for pi,f in R(C):
    d=lambda b,i:O(f,b,i);dq,_,bc,ao,V,_=at(f,a)
    if a>18 and(V or ao or a<22 and d(12,a-5)-d(8,a-5)+Q[a-14]+L(d(12,a-13))-L(d(8,a-13))&B):continue
    Y,ad=s(bc,dm)
    if Y<0 or(ad^ae)&Y&a6:continue
    if a==18:dg,b3=d(2,5),d(0,5);af=a6|524320|Y;bh=ae|dg&524320|ad;c9,cb=s(ao,cx);d5=83952640|(t if b9 else 0);ca=dc|c9|d5;ce=de|cb|b3&(83951616|(t if b9 else 0))|(b3>>21&1)<<10
    else:af,bh=a6|Y,ae|ad
    c6=~af&B;c0=2.0**-af.bit_count();ac=ar(f,a+1)if k else 0
    if a>18 and k and ac:continue
    cu=d(4,h-3)+d(6,h-3)-d(0,h-3)-d(2,h-3)+ac&B if k else 0;cw=d(0,h-3)-d(4,h-3)&B if k else 0;cz,d0,d4,ci,d1,d2,df,cj=(d(q,h-j)for q in(4,0,6,2)for j in(1,2))
    for _ in A(bm):
     u=cg(32)&c6|bh
     if k:
      e=u+dq&B
      if a==18 and(e&ca!=ce or(e>>7^e>>19)&1!=1 or(e>>9^e>>18)&1!=1):continue
      N=u+bc&B;q=e+ao&B
      if cu+E(N)+F(N,d1,d2)-E(u)-F(u,df,cj)+(H(q)-H(e)if a==18 else 0)+G(q,cz,d0)-G(e,d4,ci)+cw&B:continue
      c8,_,b7,cf=bb(f,h+1,e,u,q,N,ac)
      if not bg(d9,dd,da,b7+cf-c8&B)or not bg(dl,do,dn,b7):continue
     l+=[(pi,u,c0)];an+=c0
   if not l:bd=1;break
   bi+=math.log2(an/(W*bm));aj=[]
   def aw(d,e):b=C[d][:];c(b,a,e);return b
   if k:
    bv=an/W;cn=bs.random()*bv;ba=0.0;j=0
    for dr in A(W):
     ck=cn+dr*bv
     while ba+l[j][2]<ck and j+1<K(l):ba+=l[j][2];j+=1
     aj+=[aw(l[j][0],l[j][1])]
   else:aj=[aw(pi,u)for pi,u,_ in l]
   C=aj
  if bd:continue
  for mode in bk:
   bj=a7(f"{ss_}|c{si}|m{mode}");Z=bj.getrandbits;a0=bj.randrange;a2=bo[mode];a2[3]+=1;ag=0;bl=K(ax)if mode==1 else K(ay)if mode==5 else 64
   for f in C:
    c2=by(f)
    if not c2:continue
    M,ch,cy=c2
    for cl in A(bl):
     if mode in(1,5):S,r,v,w=(ax if mode==1 else ay)[cl]
     else:
      S=bp[a0(ds)]|Z(32)&c3;v,w=(a1[10],a1[11])if mode==3 else bw[a0(K(bw))]if mode<4 else bx[a0(K(bx))]
      if mode in(2,6):
       b5=Z(11);V,_,dp,_=d3;du=Z(19)
       for b6 in A(19):V^=dp[b6]if du>>b6&1 else 0
       r=(0x7FFC0E07|(b5&63)<<3|b5>>6<<13)-V&B
      else:r=br[a0(dt)]|Z(32)&c5
     bn=bz(M,ch,cy,S,r,v,w)
     if not bn:continue
     co,cp,cq,cr,cs,ct,b4,ab,dj,dk,c1=bn;ah=T(f,8,24)+[co,cq,cs]+[0]*12;ai=T(f,12,24)+[cp,cr,ct]+[0]*12;ah[8:12]=S,r,v,w;ai[8:12]=S+a9&B,r+aa&B,v+al&B,w+a3&B;a5=[c1+H(ab)+G(ab,b4,M[0])&B,ab,b4,M[0],M[1]+c1&B,dk,dj,M[4]];ak=a5[:]
     for g in A(27,39):
      for P in ah,ai:P[g]=X(P[g-2])+P[g-7]+L(P[g-15])+P[g-16]&B
      a5=b2(a5,J[g],ah[g]);ak=b2(ak,J[g],ai[g])
     if a5==ak:ag+=1;x=f[:];bq(x,S,r,v,w);a2[1]+=not az(T(x,16,4)[::-1]+T(x,19,4)[::-1],T(x,8,16))
   a2[0]+=ag;a2[2]+=ag/(K(C)*bl)*2.0**bi
 return bo
def x(b,a):return b[a if 0<=a<30560 else 0]
def k(b,a,c):
 if 0<=a<30560:b[a]=c&a6
def ag(e,c,b,a,d):return x(e,c+(b>>8-a))>>((b&(1<<8-a)-1)<<a)&d
def ah(d,g,b,h,a,c):f=g+(b>>8-a);e=(b&(1<<8-a)-1)<<a;k(d,f,x(d,f)&~(c<<e)|(h&c)<<e)
def g(c,a,b):return ag(c,a,b,4,h)
def u(c,a,b,d):ah(c,a,b,d,4,h)
def O(c,a,b):return ag(c,a,b,5,B)
def U(c,a,b,d):ah(c,a,b,d,5,B)
def b3(c,a,b):return ag(c,a,b,6,W)
def bl(c,a,b,d):ah(c,a,b,d,6,W)
def ai(c,a,b):return ag(c,a,b,7,(1<<128)-1)
def b4(c,a,b,d):ah(c,a,b,d,7,(1<<128)-1)
def T(b,a,c):return[O(b,a,i)for i in A(c)]
def _comp39_sram(q,m,r,a,s):
 l,w,b,o,l,l=Y(q)
 for i in A(16):o(a,i,b(r,i))
 for i in A(16,39):o(a,i,b(a,i-16)+L(b(a,i-15))+b(a,i-7)+X(b(a,i-2))&B)
 c,e,f,j,d,g,h,k=(b(m,i)for i in A(8))
 for n in A(39):p=k+E(d)+F(d,g,h)+J[n]+b(a,n)&B;t=H(c)+G(c,e,f)&B;k,h,g,d,j,f,e,c=h,g,d,j+p&B,f,e,c,p+t&B
 w(s,sum((v+b(m,i)&B)<<(i<<5)for i,v in R((c,e,f,j,d,g,h,k))))
def ba(l,m,n,p,d,c,h,o):
 g,g,b,f,g,g=Y(l)
 for e in A(4):f(d,h+e,b(m,e));f(c,h+e,b(n,e))
 a=h+3
 while a>=4:k=b(d,a-1);i=b(c,a)-b(d,a)+H(k)+G(k,b(d,a-2),b(d,a-3))&B;f(d,a-4,i);j=b(c,a-1);f(c,a-4,b(c,a)-i-E(j)-F(j,b(c,a-2),b(c,a-3))-J[a-4+o]-b(p,a-4)&B);a-=1
ap=2,9,15,3,10,16;aq=13,26,19,14,27,20;bw=7,7,7,6,6,6;cd=256,1536,1536,32,128,16
def b5(a):
 b=0
 while a>>32:b+=32;a>>=32
 return b+ae(a)
def ca(c):
 b=0
 for a in 16,8,4,2,1:
  if c>>a:b+=a;c>>=a
 return b
def l(f):e=x(f,31);b=e&W;c=e>>64&W;d=e>>128&W;a=e>>192&W;g=b+a&W;h=c<<17&W;d^=b;a^=c;c^=d;b^=a;d^=h;a=(a<<45|a>>19)&W;k(f,31,b|c<<64|d<<128|a<<192);return g>>32&B
def Y(c):return lambda w:x(c,w),lambda a,v:k(c,a,v),lambda b,i:O(c,b,i),lambda b,i,v:U(c,b,i,v),lambda b,i:b3(c,b,i),lambda b,i,v:bl(c,b,i,v)
def bb(n,a,g,j,c,f,o):d=lambda b,i:O(n,b,i);h=d(0,a-4);p=d(2,a-4);e=d(4,a-4);m=d(6,a-4);k=h+p+E(j)+F(j,d(2,a-2),d(2,a-3))&B;l=e+m+E(f)+F(f,d(6,a-2),d(6,a-3))&B;return-h+H(g)+G(g,d(0,a-2),d(0,a-3))&B,k,l-k+o&B,-e+H(c)+G(c,d(4,a-2),d(4,a-3))&B
def ar(c,a):d=lambda b,i:O(c,b,i);return X(d(12,a-2))-X(d(8,a-2))+(d(12,a-7)-d(8,a-7))+Q[a-16]+(L(d(12,a-15))-L(d(8,a-15)))&B
def at(c,e):d=lambda b,i:O(c,b,i);a=e-12;g=ar(c,e);h,k,f,j=bb(c,a,d(0,a-1),d(2,a-1),d(4,a-1),d(6,a-1),g);return h,k+J[e]&B,f,f+j-h&B,g,j
def c(h,e,f):d=lambda b,i,v:U(h,b,i,v);k,m,n,p,o,l=at(h,e);a=e-12;d(2,a,f);j=f-m&B;d(8,e,j);d(0,a,f+k&B);g=f+n&B;d(6,a,g);d(12,e,j+o&B);d(4,a,g+l&B)
def bx(b,c,d,e,a,f):return f-c-E(a)-F(a,e,d)-J[11]&B,a-b&B
def bn(a):
 b=0
 while a:a&=a-1;b+=1
 return b
def by(m):d=lambda b,i:O(m,b,i);a=S(d(q,j)for q in(0,2)for j in(11,10,9,8));c=S(d(q,j)for q in(4,6)for j in(11,10,9,8));e,f,n,o=(X(d(q,22+j))+d(q,17+j)&B for j in(0,1)for q in(8,12));k=a[7]+E(a[4])+F(a[4],a[5],a[6])+J[24]&B;l=c[7]+E(c[4])+F(c[4],c[5],c[6])+J[24]&B;g=H(a[0])+G(a[0],a[1],a[2])&B;h=H(c[0])+G(c[0],c[1],c[2])&B;return 0 if(l+f+h+bf+a9-k-e-g&B)else(a,c,(e,f,n,o,d(8,19),d(12,19),k,l,g,h))
def bq(a,f,g,c,d):
 for e,h in R((f,g,c,d)):U(a,8,8+e,h)
 for b in A(23,15,-1):U(a,8,b-16,O(a,8,b)-X(O(a,8,b-2))-O(a,8,b-7)-L(O(a,8,b-15))&B)
 ba(a,0,2,8,16,19,16,0)
def bz(Y,Z,w,r,f,d,k):
 y,A,D,K,m,p,N,x=Y;z,C,I,M,n,q,O,x=Z;P,Q,R,S,T,U,_,a0,V,W=w;i=P+L(f)+r&B;j=Q+L(f+aa&B)+(r+a9&B)&B;a=_+i&B;c=a0+j&B;b=a+V&B
 if b!=c+W&B:return 0
 e=K+a&B;g=M+c&B;s=R+L(d)+f&B;t=S+L(d+al&B)+(f+aa&B)&B;a=N+E(e)+F(e,m,p)+J[25]+s&B;c=O+E(g)+F(g,n,q)+J[25]+t&B;l=a+H(b)+G(b,y,A)&B
 if l!=c+H(b)+G(b,z,C)&B:return 0
 h=D+a&B;o=I+c&B;u=X(i)+T+L(k)+d&B;v=X(j)+U+L(k+a3&B)+(d+al&B)&B;a=p+E(h)+F(h,e,m)+J[26]+u&B
 if a!=q+E(o)+F(o,g,n)+J[26]+v&B:return 0
 return i,j,s,t,u,v,b,l,e,h,a
def bm(l,x,y,o,n,p,h):
 m,m,b,q,m,m=Y(l);ba(l,0,2,x,o,n,4,12);ba(l,4,6,y,p,h,4,12);g,e,s,z=(b(n,i)for i in A(4));j,f,v,C=(b(h,i)for i in A(4))
 if(g>>30&1)or j!=g^t or f!=e-E(g)+E(j)+Q[9]&B or bn(e^f)!=8:return-1,0
 w=v-s-(E(f)-E(e))-Q[10]&B;k=(e^f)&B;d=0
 while 1:
  if F(f,j,d)-F(e,g,d)&B==w:
   for c,u in(o,n),(p,h):
    for a in A(3,-1,-1):q(c,a+4,b(c,a))
    for a in A(3,-1,-1):r=b(c,a+3);q(c,a,b(u,a)-b(c,a+4)+H(r)+G(r,b(c,a+2),b(c,a+1))&B)
   return d,k
  d=d-k&k
  if not d:return-1,0
def c0(d):
 a,a,b,e,a,a=Y(d)
 for i in A(16):
  if i<8:e(8,i,0);e(12,i,0)
  else:e(12,i,b(8,i)+Q[i]&B)
 if n(b(8,12),Q[12])!=-a3&B:return 0
 for i in A(4):e(10,i,b(8,12+i));e(14,i,b(12,12+i))
 s,a=bm(d,10,14,16,18,20,22)
 if s<0:return 0
 f,m=b(16,4),b(20,4);p,q,g,r=(b(18,i)for i in A(4));u,v,h,k=(b(22,i)for i in A(4))
 if b(16,6)!=b(20,6)or b(16,7)!=b(20,7)or(f>>30&1)or m!=f^t or k-r&B!=E(h)-E(g)+F(h,v,u)-F(g,q,p)+Q[11]&B:return 0
 for j in A(4):
  if b(16,j)!=b(20,j):return 0
 c(d,16,b(C+1,6));c(d,17,b(C+1,7))
 if b(4,4)-b(0,4)&B!=b8 or b(6,4)-b(2,4)&B!=256 or b(4,5)!=b(0,5)or b(6,5)-b(2,5)&B!=bs:return 0
 a,a,o,l,a,a=at(d,18);return 1 if o==0 and l==3<<30 else 0
def i(b):a=aj[b+10];c=a&p;return c,(a^aj[b])>>1&c,a
def a1(h,j):
 a=1
 for c in A(32):
  i=j>>c&1;f=h>>c&1;d=0
  for b in 0,1:
   if not a>>b&1:continue
   for g in(-1,0,1)if f else(0,):
    e=g-b
    if e&1==i:d|=1<<(1 if e<0 else 0)
  a=d
  if not a:return 0
 return 1
def ce(D,E,q,s,n,K,I,e):
 F,L,N=i(q)if e==3 else i(n)if n>=0 else(1<<28|256,aj[46],0)if n==-2 else(0,0,0);G,M,O=i(s)if e==3 else(0,0,0);k=1;C=0
 for c in A(32):
  a=lambda z:z>>c&1;f,g,l,m,J,y,x,H=a(D),a(E),a(q),a(s),a(K),a(F),a(G),a(I);p=B=0
  for b in 0,1:
   if not k>>b&1:continue
   for u in 0,1:
    if y and u:break
    d=a(L)if y else H^u;j=d^a(N)
    for v in(0,1)if e==3 else(0,):
     if e==3:
      if x and v:break
      r=a(M)if x else v;h=(j if g else r^a(O))-(d if f else r)-b
     elif e==0:h=(g&m|j&(g^m))-(f&l|d&(f^l))-b
     elif e==1:h=(m if g else j)-(l if f else d)-b
     else:h=(g if j else m)-(f if d else l)-b
     if h&1==J:
      o=1 if h<0 else 0
      if not p>>o&1:p|=1<<o;B|=(b<<1|d)<<(o<<1)
  k=p;C|=B<<(c<<2)
  if not k:return-1
 b=0 if(k&1)else 1;t=0;c=31
 while c>=0:w=C>>(c<<2)+(b<<1)&3;t|=(w&1)<<c;b=w>>1;c-=1
 return t
def cb(a,c,q,f,r):
 l=f&p;s=(f^q)>>1&l;j=H(f);m=j&p;t=(j^r)>>1&m
 for b in A(32):a[c+b]=0
 def k(b,h):
  while b:
   d=ca(b);e=a[c+d]
   if e:b^=e>>1;h^=e&1
   else:
    f=b<<1|h
    for g in A(32):
     if a[c+g]>>d+1&1:a[c+g]^=f
    a[c+d]=f;return
 for b in A(32):
  if l>>b&1:k(1<<b,s>>b&1)
  if m>>b&1:k(1<<(b+2&31)|1<<(b+13&31)|1<<(b+22&31),t>>b&1)
 n=e=0
 for d in A(32):
  h=a[c+d]
  if h:n|=(h&1)<<d
  else:
   i=1<<d
   for o in A(32):
    g=a[c+o]
    if g and g>>d+1&1:i|=1<<o
   a[c+34+e]=i;e+=1
 a[c+32]=n;a[c+33]=e
def b6(a,b):
 d=a[b+32];e=a[b+33];f=l(a)
 for c in A(e):
  if f>>c&1:d^=a[b+34+c]
 return d
def stage0_core_sram(g,ai,ah=1<<36,ab=1<<60):
 v=a0=a7=u=0;k(g,31,ai&a6|1);o,o,o,w,o,o=Y(g);e=aj
 def m(a):
  nonlocal v,u
  if u or v+a>ab:u=1;return 1
  v+=a;return 0
 def h(i,a,b,c,d,j,e=1,f=1):return-1 if m(8192)else ce(i,a,b,c,d,j,l(g)if f else 0,e)
 j=lambda f,x,d:f(x^d)-f(x)&B;M=lambda a,b,c,x,y,z:G(a^x,b^y,c^z)-G(a,b,c)&B;D=lambda a,b,c,d:a-H(b)-G(b,c,d)&B;P=lambda t,a,b,c,d,r:t-E(a)-F(a,b,c)-J[r]-d&B
 if m(2048):return 0,0,v
 for T in 1,2,4:
  if m(32768):return 0,0,v
  cb(g,200+(T<<6),e[4+T],e[14+T],e[40+T])
 af,am,V=i(28);ag,an,o=i(29);ad,ak,L=i(0);ae,a8,I=i(1);o,aa,N=i(25);o,a9,U=i(24)
 def al(o,q,K,X,t):
  T,W,Y=o^e[14],q^e[15],t^V;J=D(X,K,q,o);_=e[52]-j(E,t,V)&B
  def Z():
   Y=a^U;a9=D(d,k,c,f);a7,t,T,V=e[30:34]
   for K in A(16384):
    o=h(b,s,a,Y,23,x)
    if o<0:break
    O=o-a9&B
    if M(c,f,O,I,L,0)!=v:continue
    X=o^V;a6=e[57]-j(E,o,V)&B
    if not a1(V|T|t,a6):continue
    a8=D(k,c,f,O)
    for K in A(32):
     q=h(a,Y,o,X,22,R)
     if q<0:break
     if(q-a8^O)>>30&1:continue
     S=q^T;a5=e[58]-j(E,q,T)&B
     if h(q,S,21,20,0,a5,3,0)<0:continue
     for K in A(256):
      r=h(o,X,q,S,21,a6)
      if r<0:break
      _=r^t;a4=e[59]-j(E,r,t)&B
      if not a1(t,a4-((r>>30&1)<<30)&B):continue
      aa=P(y,o,q,r,0,12)
      for K in A(16384):
       u=h(q,S,r,_,20,a5)
       if u<0:break
       if j(E,u,a7)!=e[60]:continue
       H=a2=0
       while 1:
        if m(64):return 0
        if F(_,u^a7,H)-F(r,u,H)&B==a4:a2=1;break
        H=H-t&t
        if not H:break
       if not a2:continue
       W=aa-u&B
       if n(W,Q[12])!=-a3&B:continue
       if m(1024):return 0
       for N,a0,ab in(0,a,W),(1,b,P(z,a,o,q,r,13)),(2,i,P(G,b,a,o,q,14)),(3,p,P(J,i,b,a,o,15)):w(2,N,a0);w(6,N,a0+e[24+N]&B);w(8,12+N,ab)
       for K in A(4096):
        if m(18432):return 0
        w(C+1,7,l(g)&(~ag&B)|an)
        if c0(g):return 1
   return 0
  for r in A(4096):
   d=h(q,W,o,T,-1,e[50],0)
   if d<0:break
   p=d+J&B
   if p&(1<<28|256|N)!=e[45]:continue
   O=p^e[37];S=e[53]-j(E,p,e[37])&B
   if not a1(e[37]|N,S):continue
   G=D(K,q,o,d)
   for r in A(512):
    i=h(aa,aa^N,a9,a9^U,-2,e[54],2)
    if i<0:break
    k=i-G&B
    if F(Y,O,i)-F(t,p,i)&B!=_ or M(o,d,k,e[14],0,0)!=e[51]or M(d,k,a8,0,0,I)!=e[61]:continue
    z=D(q,o,d,k)
    for r in A(1024):
     b=h(p,O,i,i,25,S)
     if b<0:break
     c=b-z&B
     if c&ae!=a8:continue
     v=e[62]-j(H,c,I)&B
     if not a1(I|L,v):continue
     s=b^N;x=e[55]-j(E,b,N)&B
     if h(b,s,24,23,0,x,3,0)<0:continue
     y=D(o,d,k,c)
     for r in A(2048):
      a=h(b,s,24,23,0,x,3)
      if a<0:break
      f=a-y&B
      if f&ad!=ak or j(H,f,L)!=e[63]or M(k,c,f,0,I,L)!=e[64]:continue
      if m(2048):return 0
      R=e[56]-j(E,a,U)&B
      if not a1(U|e[33]|e[32],R)or h(c,c^I,f,f^L,-1,v,0,0)<0:continue
      if Z():return 1
      if u:return 0
  return 0
 while a7<ah and not u:
  a7+=1
  if m(512):break
  s=b6(g,264);W=s^e[15];q=b6(g,328);X=q^e[16];Z=lambda ix,tg,r=1:h(q,X,s,W,ix,tg,0,r)
  if Z(7,e[48],0)<0 or Z(4,e[49],0)<0:continue
  ac=~(q^s|X^W)&B
  def a4(e,h,c,k,d):
   f=ac&(~(c&p)&B)
   for i in A(16):
    b=Z(e,h)
    if b<0:return-1
    for i in A(32):
     if m(256):return-1
     a=b^l(g)&f
     if j(H,a,c)==k and d(a)>=0:return a
   return-1
  K=a4(7,e[48],e[17],e[43],lambda x:h(x,x^e[17],q,X,8,e[47],0,0))
  if K<0:continue
  O=a4(4,e[49],e[14],e[40],lambda x:h(s,W,x,x^e[14],-1,e[50],0,0))
  if O<0:continue
  for o in A(512):
   if m(2048):break
   a5=b6(g,456)
   if M(a5,K,q,e[18],e[17],e[16])!=e[47]:continue
   S=O+D(a5,K,q,s)&B
   if S&af==am and a1(V|e[37],e[52]-j(E,S,V)&B):break
  else:continue
  if u:continue
  a0=1
  for _,a2 in R((O,s,q,K)):w(0,_,a2);w(4,_,a2+e[4+_]&B)
  w(C+1,6,S)
  if al(O,s,q,K,S):return 1,a0,v
 return 0,a0,v
def stage0a_sram(d,b7,b1=1<<50,ao=1<<75,aq=1<<78):
 w=q=y=W=0;k(d,31,b7&a6|1);p,p,b,h,p,p=Y(d)
 def m(a):
  nonlocal q,y
  if y or q+a>aq:y=1;return 1
  q+=a;return 0
 if m(512):return 0,0,q
 ax,ac=b(C,12),b(C,13);b9,ae=b(C,8),b(C,9);av,b8=bx(*(b(C,j)for j in A(6,12)))
 while W<b1 and not y:
  if W&63==0:
   for a3 in 0,1:
    o=0
    while o<16 and not m(512):
     u=l(d)
     if b0(u)if a3==0 else bk(u):h(36+(a3<<1),o,u);o+=1
   o=0
   while o<16 and not m(512):
    N=l(d)&(ac^B)|ax&ac;ah=av-N&B
    if r(ah):
     au=b8-E(ae)-F(ae,b9,N)-J[10]&B
     while not m(512):
      ag=au-(l(d)&(1<<30^B)|N&1<<30)&B
      if af(ag):h(40,o,ag);h(42,o,ah);o+=1;break
   if m(2048):break
   for e in A(4):i=b(36+(e<<1),0);h(8,8+e,i);h(12,8+e,i+Q[8+e]&B);h(12,12+e,b(8,12+e)+Q[12+e]&B)
   c(d,16,b(C+1,6));c(d,17,b(C+1,7))
  a=0;K=1
  while a>=0 and not y:
   if K:
    if m(4096):break
    g=18+a;f=g-12;aa=a+a+a;O,P,ay=a4[aa:aa+3];S,p,D,X,al,p=at(d,g);I,M=s(D,ay);a2=ar(d,g+1)if a<5 else 0;U=I>=0 and not(M^P)&I&O and(a==0 or not(al or X or a2 or g<22 and b(12,g-5)-b(8,g-5)+Q[g-14]+L(b(12,g-13))-L(b(8,g-13))&B))
    if U and a==0:
     ab,b3=s(X,t)
     if ab<0:U=0
     else:aw,a0=b(2,5),b(0,5);a5=O|524320|I;a7=P|aw&524320|M;h(30,0,0x45010400|ab);h(30,1,t|b3|a0&0x45010000|(a0>>21&1)<<10)
    else:a5,a7=O|I,P|M
    if not U:a-=1;K=0;continue
    am=b(4,f-3)+b(6,f-3)-b(0,f-3)-b(2,f-3)+a2&B if a<5 else 0;an=b(0,f-3)-b(4,f-3)&B if a<5 else 0
    for e,z in R((cd[a],~a5&B,a7,S,D,am,an,X)):h(24+a,e,z)
    K=0
   i=24+a
   if m(64):break
   ad=b(i,0)
   if ad<=0:a-=1;continue
   if m(4096):break
   h(i,0,ad-1);g=18+a;f=g-12;v=l(d)&b(i,1)|b(i,2);S,D=b(i,3),b(i,4)
   if a<5:
    n=v+S&B
    if a==0 and(n&b(30,0)!=b(30,1)or(n>>7^n>>19)&1!=1 or(n>>9^n>>18)&1!=1):continue
    z=v+D&B;V=n+b(i,7)&B
    if b(i,5)+E(z)+F(z,b(6,f-1),b(6,f-2))-E(v)-F(v,b(2,f-1),b(2,f-2))+(H(V)-H(n)if a==0 else 0)+G(V,b(4,f-1),b(4,f-2))-G(n,b(0,f-1),b(0,f-2))+b(i,6)&B:continue
    b2,p,a1,b4=bb(d,f+1,n,v,V,z,ar(d,19)if a==0 else 0);T=a+a+a+3;az,p=s(a1+b4-b2&B,0);a9,ba=s(a1,a4[T+2])
    if az<0 or a9<0 or(ba^a4[T+1])&a9&a4[T]:continue
   if m(1024):break
   c(d,g,v)
   if a<5:a+=1;K=1;continue
   if m(2048):break
   ak=by(d)
   if not ak:continue
   b5,b6,ap=ak
   for bc in A(128):
    if m(1024):break
    u=l(d);a8=u&15;ai,aj,Z,_=b(36,u>>4&15),b(38,u>>8&15),b(40,a8),b(42,a8)
    if not bz(b5,b6,ap,ai,aj,Z,_):continue
    if w+2>ao or m(8192):return 0,w,q
    bq(d,ai,aj,Z,_)
    for e in A(4):h(C+12,e,b(16,3-e));h(C+12,4+e,b(19,3-e))
    for e in A(16):h(12,e,b(8,e)+Q[e]&B)
    _comp39_sram(d,C+12,8,C+5,C+10);_comp39_sram(d,C+12,12,C+5,C+11);w+=2
    if x(d,C+10)==x(d,C+11):return 1,w,q
  W+=1
 return 0,w,q
def c1(e,d):
 c=0
 for b in A(32):a=d&b3(e,0,b)>>32;a^=a>>16;a^=a>>8;a^=a>>4;a^=a>>2;a^=a>>1;c|=(a&1)<<b
 return c
def advice_b8b_sram(q,H=1<<24):
 e=0;G,G,b,d,m,p=Y(q)
 def o(a):
  nonlocal e
  if e+a>H:return 1
  e+=a;return 0
 if o(32768):return 0,0,e
 for a in A(32):p(0,a,1<<32+a|sum((L(1<<c)>>a&1)<<c for c in A(32)))
 for g in A(32):
  if o(2048):return 0,0,e
  for t in A(g,32):
   if m(0,t)>>g&1:break
  j=m(0,t);p(0,t,m(0,g));p(0,g,j)
  for a in A(32):
   if a!=g and m(0,a)>>g&1:p(0,a,m(0,a)^j)
 z=c1(q,1028);s=0
 for l in A(32):
  if 142874118>>l&1:continue
  if o(1024):return 0,0,e
  w=1<<l|(4 if l==19 else 1024 if l==31 else 2 if l==29 else 0);d(8,s,w);d(11,s,c1(q,w));s+=1
 if o(16384):return 0,0,e
 for a in A(5):d(14,a,((1028^z)>>a&1)<<24|sum(((b(8,c)^b(11,c))>>a&1)<<c for c in A(24)))
 y=a=0
 for c in A(24):
  if a>=5:break
  n=-1
  for f in A(a,5):
   if b(14,f)>>c&1:n=f;break
  if n<0:continue
  j=b(14,n);d(14,n,b(14,a));d(14,a,j)
  for f in A(5):
   if f!=a and b(14,f)>>c&1:d(14,f,b(14,f)^j)
  d(15,a,c);y|=1<<c;a+=1
 u,B=1028,z
 for k in A(5):
  i=b(15,k)
  if b(14,k)>>24&1:u^=b(8,i);B^=b(11,i)
 r=0
 for c in A(24):
  if y>>c&1:continue
  v,C=b(8,c),b(11,c)
  for k in A(5):
   if b(14,k)>>c&1:i=b(15,k);v^=b(8,i);C^=b(11,i)
  d(16,r,v);d(19,r,C);r+=1
 for h in A(19):
  if o(1024):return 0,0,e
  E,F=b(16,h),b(19,h)
  for x in A(h):E^=b(16,x);F^=b(19,x)
  d(D+18,h,E);d(D+21,h,F)
 return u,B,e
def c2(g,c,h,a,y,D,B,x,C):
 p,s,l,i,n,d=h&1,h>>1&1,h>>2&1,g-1,0,0;b=lambda z:z>>c&1;o=lambda j:bw[j]>>g&1
 for j in A(6):
  if o(j)and ap[j]<c<=aq[j]:n|=(h>>3+d&1)<<j;d+=1
 u,w,r,t=b(y),b(D),b(B),b(x);q=w^a^p;k=r|a if b(M[0])else r&a;m=t if b(N[0])else q
 if not 1^k^m^s^b(C):return-1
 e=u^a^l
 for j in A(6):
  if o(j)and aq[j]==c:
   f=n>>j&1
   if e!=(1^f if j<2 else f if j==2 else f^i if j<5 else 1^f^i):return-1
 if c==30 and(e!=(0 if g else 1)or q!=t)or c==31 and g and e!=(1 if i else 0):return-1
 v=a&p|(a|p)&w|((1^k)&m|(1^k^m)&s)<<1|(a&l|(a|l)&(1^u))<<2;d=0
 for j in A(6):
  if o(j)and ap[j]<c+1<=aq[j]:v|=(e if ap[j]==c else n>>j&1)<<3+d;d+=1
 return v
def advice_k4dp_sram(a,ai=16,ah=2048,aj=256,aa=1<<40):
 y=i=c=0;ao,a9,a8,a8,e,p=Y(a);ak=X(a0[3])
 def b(a):
  nonlocal y,c
  if c or y+a>aa:c=1;return 1
  y+=a;return 0
 for _ in A(ai):
  if c:break
  a1=9246132+(an[_]<<5)
  for am in A(12288):
   if b(12):break
   a9(am,0)
  for ad in A(ah):
   if b(512):break
   q=O(a,f,ad);a7=r(bh-q&B)
   if not a7:continue
   H=q+a5&B;Q=ab-G(M[1],M[0],q)&B;I=-(Q-(ax-F(N[1],N[0],H)))-ak&B;ae=I&V;v=0
   while v<24 and e(D+12,v)!=ae:v+=1
   if v>23:continue
   for L in A(3):
    if b(512):break
    s,K=12288,12416
    def R(c):
     b=3
     for a in A(6):
      if(bw[a]>>L&1)and ap[a]<c<=aq[a]:b+=1
     return 1<<b
    for l in A(R(32)):p(s,l,1)
    for k in A(31,10,-1):
     for l in A(R(k)):
      if b(1024):break
      T=0
      for E in 0,1:
       w=c2(L,k,l,E,I,Q,q,H,a1)
       if w>=0:T+=e(s,w)
      p(K,l,T)
     if c:break
     s,K=K,s
    p(12544,0,0);x=1
    while x and not b(1024):
     x-=1;P=e(12544,x);W,l,k=P>>16,P>>4&o,P&15
     if k==11:
      j=e(s,l)
      if j:t=(v<<11)+W;p(0,t,e(0,t)+((j<<6)+(j<<5)+(j<<2)if a7==1 else(j<<5)+(j<<4)+(j<<2)))
     else:
      for E in 0,1:
       w=c2(L,k,l,E,I,Q,q,H,a1)
       if w>=0:p(12544,x,(W|E<<k)<<16|w<<4|k+1);x+=1
  if c:break
  z=i
  for ac in A(3):
   if i>=25 or b(256):break
   Z=0;d=m+(i<<4)
   for al in A(16):a9(d+al,a6)
   for ag in A(aj):
    J,C=0,-1
    for t in A(49152):
     if b(32):break
     a4=e(0,t)
     if a4>J:J,C=a4,t
    if c or C<0 or b(128):break
    p(0,C,0);Z+=J;u(a,d,ag,C)
   if c or ac and Z<2200000000:break
   i+=1
  if not(c or b(128)):
   U(a,D+24,_,i-z<<5|z);d=m+(z<<4);S=lambda v_:(2048,0)if v_==h else(-e(D+12,v_>>11)&V,v_&V)
   for a2 in A(1,i-z<<8):
    if b(128):break
    a3=g(a,d,a2);af=S(a3);n=a2
    while n and S(g(a,d,n-1))>af:
     if b(128):break
     u(a,d,n,g(a,d,n-1));n-=1
    u(a,d,n,a3)
 return i,y
def a(b):
 c=1<<(b+7&31)|1<<(b+18&31)
 if b<29:c|=1<<b+3
 return c
def bc(r,b,g,i,n,j,H,k,N,s,O=0):
 C,Q,R,o,m,D=Y(r);c=(1<<g)-1;d=0
 def f(a):
  nonlocal s,d
  if d or s+a>N:d=1;return 1
  s+=a;return 0
 def I(l,e):
  nonlocal b,k;h,f=b5(l),b5(e);o(H,k,h<<4|f<<14);k+=1;D(j,b,m(j,h)^m(j,f));d=l|e;n=1<<b
  for a in A(g):
   if c>>a&1 and C(i+a)&d==d:Q(i+a,C(i+a)^d|n)
  b+=1
 for a in A(g):
  if f(4096):break
  p=m(n,a)
  if not p:c&=~(1<<a);continue
  for J in A(b):
   if m(j,J)==p:o(n+16,a,J);c&=~(1<<a);break
 while c and not d:
  h=0
  for a in A(g):
   if not c>>a&1:continue
   if f(1024):break
   u=C(i+a)
   if not u:c&=~(1<<a);continue
   e=u&-u;l=u^e
   if not l:o(n+16,a,b5(e));c&=~(1<<a);h=1
   elif not l^l&-l:o(n+16,a,b);c&=~(1<<a);I(e,l&-l);h=1
  if h or d:continue
  if O:
   for a in A(g):
    if not c>>a&1:continue
    p=m(n,a)
    for x in A(b):
     if f(4096):break
     K=m(j,x)
     if not K:continue
     P=p^K
     for E in A(x+1,b):
      if m(j,E)==P:o(H,k,x<<4|E<<14);k+=1;D(j,b,p);o(n+16,a,b);c&=~(1<<a);b+=1;h=1;break
     if h or d:break
    if h or d:break
   if h or d:continue
  if f(512):break
  M=0
  for a in A(g):
   if c>>a&1:M|=r[i+a]
  z=F=0;G=1;q=M
  while q and not f(512):
   e=q&-q;q^=e;t=0
   for a in A(g):
    if c>>a&1 and r[i+a]&e:t|=1<<a
   if z and not t&t-1:continue
   w=q
   while w and not f(1024):
    y=w&-w;w^=y;B=0;v=t
    while v:
     L=v&-v;v^=L
     if r[i+b5(L)]&y:B+=1
    if B>z:z,F,G=B,e,y
  if not f(1024):I(F,G)
 return b,k,s,0 if d else 1
def ct(a,S,V,Q,p):
 M=lambda b,i,v:U(a,b,i,v);g=23;H=l=0;h=0xFBD64DB4B2015106;e=2200;n=2300;f=2330;E=2400
 def w(a):
  nonlocal p,l
  if l or p+a>Q:l=1;return 1
  p+=a;return 0
 def P(b):a[1024+((b&aw)>>8)]|=1<<(b&255)
 def y(b,d):
  if a[1024+((b&aw)>>8)]>>(b&255)&1:
   for c in A(d):
    if a[e+c]==b:return c
  return-1
 def I(f,d):
  for b in A(d):
   c=y(f^a[e+b],d)
   if c>b:return b,c
  return-1,-1
 for X in A(1024,1088):
  if w(12):break
  a[X]=0
 if not w(2048):
  for i in A(23):v=1<<i;a[e+i]=v;P(v)
  for c in A(24):O=c3[c];a[n+c]=a[500+c]=O;a[f+c]=bn(O)-1
 while not l:
  N=0;u=-1
  for c in A(24):
   d=a[f+c]
   if d:N+=1
   if d==1 and u<0:u=c
  if not N:return H,p,1
  if w(16384):break
  if u>=0:C,D=I(a[n+u],g)
  else:
   t=-1;F=-1000000;j=0
   for i in A(g):
    R=a[e+i];T=1<<i
    for x in A(i+1,g):
     if w(32768):break
     G=R^a[e+x]
     if y(G,g)>=0:continue
     m=T|1<<x;s=B=0
     for c in A(24):
      d=a[f+c]
      if d and(a[500+c]&m==m or(d==2 and y(a[n+c]^G,g)>=0)or d==3 and I(a[n+c]^G,g)[0]>=0):s+=1;B+=(d<<1)-1
     if s>t or s==t and B>F:t,F,j=s,B,1;a[E]=i<<8|x
     elif s==t and B==F and j<256:a[E+j]=i<<8|x;j+=1
    if l:break
   if l:break
   h^=h<<13&W;h^=h>>7;h^=h<<17&W;k=j;J=h
   while k<=h>>1:k<<=1
   while k>=j:
    if J>=k:J-=k
    k>>=1
   L=a[E+J];C,D=L>>8,L&255
  r=a[e+C]^a[e+D];q=g;g+=1;a[e+q]=r;P(r);M(S,H,C<<4|D<<14);H+=1;m=1<<C|1<<D;z=1<<q
  for c in A(24):
   d=a[f+c]
   if not d:continue
   K=a[n+c]
   if K==r:a[f+c]=0;M(V,c,q);a[500+c]=z
   elif a[500+c]&m==m:a[500+c]=a[500+c]^m|z;a[f+c]=d-1
   elif d==2:
    o=y(K^r,q)
    if o>=0:a[500+c]=z|1<<o;a[f+c]=1
   elif d==3:
    o,b=I(K^r,q)
    if o>=0:a[500+c]=z|1<<o|1<<b;a[f+c]=2
 return 0,p,0
def advice_slp_sram(z,B=1<<55):
 c=r=p=i=a5=a6=x=0;aw,Z,e,j,o,f=Y(z)
 def m(a):
  nonlocal c,x
  if x or c+a>B:x=1;return 1
  c+=a;return 0
 def M(b,f,d):
  for a in A(r):
   c=e(0,a)
   if b>>ca(c)&1:b^=c;f^=o(4,a);d^=p>>a&1
  return b,f,d
 def t(b,d,c):
  nonlocal r,p;b,d,c=M(b,d,c)
  if b:
   a=r
   while a and e(0,a-1)<b:j(0,a,e(0,a-1));f(4,a,o(4,a-1));p=p&~(1<<a)|(p>>a-1&1)<<a;a-=1
   j(0,a,b);f(4,a,d);p=p&~(1<<a)|c<<a;r+=1
 if m(256):return 0,0,0,c
 for be in A(16):Z(be,0)
 if not m(32768):
  for b in 9,12,18,23,27:t(a(b),0,0)
  t(a(2)^a(19),0,1);t(a(10)^a(31),0,1);t(a(1)^a(29),0,0)
  for b4,ba in R((26,28,30,31)):t(1<<ba,1<<26+b4,0)
 F,a2,a3,K,a7,ax=63|1<<26,0,0,30,0,142873088
 if not m(1024):
  for b in A(30):f(12,b,1<<25 if b==26 else 0)
 E=1
 while E and r<32 and not x:
  E=0
  for b in A(30):
   if r>=32 or m(8192):break
   ae=a(b)^1<<b;L=0 if b<5 else 1<<b-5
   if not F>>b&1:
    y,b3,b2=M(ae,0,0)
    if not y:f(12,b,b3^L);a2=a2&~(1<<b)|b2<<b;F|=1<<b;a3|=1<<b;E=1
   if F>>b&1:
    G,C=o(12,b),a2>>b&1
    if not a3>>b&1:t(ae,L^G,C);a3|=1<<b;E=1
    if b<29 and not F>>b+1&1:
     if ax>>b&1:ah,at,au,a8=2|K<<2|C<<9,G,0,1
     else:
      y,ag,af=M(1<<b,0,0)
      if y:
       y,b1,b0=M(a(b),0,0)
       if not y:ag,af=b1^L^G,b0^C
      a8=0 if y else 1
      if a8:av=not G|C;ah,at,au=(1 if av else 3)|K<<2|af<<9|C<<10,ag,0 if av else G
     if a8:
      for b5,bb in R((ah,L,at,au)):f(20+a7,b5,bb)
      a7+=1;f(12,b+1,1<<K);K+=1;F|=1<<b+1;E=1
 k=30
 if not m(1024):
  for b in A(30):f(48,b,1<<b)
 def al(a):
  b=a&v
  for c in A(30,K):
   if a>>c&1:b|=1<<e(36,c)
  return b
 def I(b,a=0):nonlocal k,i;j(200,i,b);f(48,k,a);i+=1;k+=1;return k-1
 for T in A(a7):
  if m(1024):break
  N,am,ao,b8=o(20+T,0),o(20+T,1),o(20+T,2),o(20+T,3);aj,U,a1,ay=N&3,N>>2&127,N>>9&1,N>>10&1;u=0
  for a0 in am,ao,b8:
   if a0:f(180,u,a0);Z(500+u,al(a0));u+=1
  k,i,c,q=bc(z,k,u,500,180,48,200,i,B,c,1)
  if not q or m(4096):x=1;break
  ab,ac=e(196,0),e(196,1)
  if aj<3:j(36,U,I(aj|a1<<3|ab<<4|ac<<14,1<<U))
  else:
   bd=e(196,2);bf=I(1|a1<<3|ab<<4|ac<<14);ap=am^ao;_=-1
   for ai in A(k):
    if o(48,ai)==ap:_=ai;break
   if _<0:_=I(ab<<4|ac<<14,ap)
   j(36,U,I(2|bf<<4|I(1|a1<<2|ay<<3|_<<4|bd<<14)<<14,1<<U))
 if x:return 0,0,0,c
 aq=0
 for l in A(32):
  if m(2048):return 0,0,0,c
  aw,ar,az=M(1<<l,0,0);f(180,l,ar);Z(500+l,al(ar));aq|=az<<l
 k,i,c,q=bc(z,k,32,500,180,48,200,i,B,c,1)
 if not q or m(2048):return 0,0,0,c
 for l in A(32):j(240,l,e(196,l)<<1|aq>>l&1)
 a5,c,q=ct(z,260,280,B,c)
 if not q or m(1024):return i,a5,a6,c
 for H in A(3):
  Q,u,S=((4,16,7),(4,16,7),(5,24,5))[H];X=1<<Q;a4=300+(H<<5);b7=a4+24;P=ad=0
  if m(16384):break
  for g in A(S):
   n=0
   for W in A(u):
    if H==0:aa=an[W]
    elif H==1:aa=e(D+24,W)
    else:J=-o(D+12,W)&V;aa=J>>1&1|(J>>2&1)<<1|(J>>3&1)<<2|(J>>7&1)<<3|(J>>9&1)<<4
    if aa>>g&1:n|=1<<W
   for b9,b6 in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):n^=(n&b6)<<b9
   if Q==5:n^=(n&h)<<16
   n&=(1<<X)-1;ad|=(n&1)<<g;O=n&~1;j(404,g,O);P|=O
  for d in A(X-1,0,-1):
   if(P>>d&1)and d&d-1:P|=1<<(d^d&-d)
  w,s=Q,0
  for b in A(Q):j(408,1<<b,b);f(48,b,1<<b)
  for d in A(1,X):
   if(P>>d&1)and d&d-1:ak=d&-d;j(a4,s,1|e(408,ak)<<4|e(408,d^ak)<<14);s+=1;j(408,d,w);f(48,w,1<<w);w+=1
  for g in A(S):
   O=e(404,g);a9=0
   for d in A(1,X):
    if O>>d&1:a9|=1<<e(408,d)
   f(180,g,a9);Z(500+g,a9);j(196,g,h)
  w,s,c,q=bc(z,w,S,500,180,48,a4,s,B,c,0)
  if not q:break
  for g in A(S):j(b7,g,e(196,g)<<1|ad>>g&1)
  j(402,H,s);a6+=s
 return i,a5,a6,c
def stage0b_sram(c,O,N=2,M=4096,g=1<<50):
 if g<256:return 0,0,0,0
 f,f,d,e,f,f=Y(c);b=256;h=p=q=0;k(c,31,O&a6|1)
 for I in A(N):
  if b+16384>g:break
  for a in A(4):y=d(8,12+a)if I==0 else l(c);e(9,a,y);e(10,a,y+Q[12+a]&B)
  if n(d(9,0),Q[12])!=-a3&B:b+=256;continue
  b+=12288;j,m=bm(c,9,10,11,13,15,17)
  if j<0:continue
  z,D,u,v=(d(11,i)for i in A(4));L,R,x,K=(d(13,i)for i in A(4));w=v-H(u)-G(u,D,z)&B;S=K-v-w-E(x)-F(x,R,L)-J[11]&B;o=m^B;P=0x9E3779B9&o|o&-o;t=s=0
  for f in A(M):
   if b+256>g:return p,q,h,b
   if r(S-((s|j)-w&B)&B):t+=1
   s=(s|m)+P&o;b+=256
  if b+256>g:break
  b+=256
  if t>h:
   h,p,q=t,j,m
   for a in A(4):e(C,a,d(9,a));e(C,4+a,d(11,a));e(C+1,a,d(13,a))
   e(C+1,4,j);e(C+1,5,m)
 return p,q,h,b
def startup_sram(c,e,d=1000000):
 a=0
 for b in A(16):
  if a+64>d:return a
  k(c,C+b,0);a+=64
 for b in A(6):
  if a+64>d:return a
  k(c,D+12+b,x(e,D+12+b));a+=64
 return a
def stage123_sram(a,au,ba,b4,bc,aj=1<<19,b2=1,an=0,ak=0,az=1<<37):
 be,_,aa,b8,a3,bd=Y(a);t=al=a6=j=0
 def d(a):
  nonlocal t,j
  if j or t+a>az:j=1;return 1
  t+=a;return 0
 def a2(a,b):
  for c in A(a,b):
   if d(12):return 1
   _(c,0)
  return 0
 E,k=au,ba
 if aj and not a2(0,e):
  for Q in A(aj):
   if d(512):break
   if Q:ar=ae(Q&-Q);E^=aa(b4,ar);k^=aa(bc,ar)
   I=E-k&B;x=I>>5&av;l=I>>26&15;a8=x&aw;at=a[a8];i=0
   while i<25 and at>>(i<<3)+(i<<1)+5&31:i+=1
   if i<25:
    b0=I^k^E;bb=b0>>26&1|(k>>26&1)<<1|(k>>28&1)<<2|(k>>30&1)<<3|(k>>31&1)<<4;aq=x>>14^(l<<2)+l;U=(aq>>5)+(aq&31)
    if U>=31:U-=31
    a[a8]=at|(U+1<<5|bb)<<(i<<3)+(i<<1);L=1<<(x&255);O=x>>8;a[ay|O&o]|=L;a[bj|O+(l<<8|l)&o]|=L;a[c7|O+(l<<7|l)&o]|=L;al+=1
 if b2 and not j and not a2(e,m):
  c,a4=e,m
  for K in A(25):
   S,T=2047,0
   for af in A(256):
    if d(512):break
    Z=g(a,a4,af)
    if Z==h:continue
    a7=Z&V;n=-a3(D+12,Z>>11)&V;ap=a7+n;s=1<<af
    if n<S:S=n
    if n>T:T=n
    for w in A(11):
     if a7>>w&1:a[c+w]|=s
     if ap>>w&1:a[c+11+w]|=s
    if ap>>11&1:a[c+22]|=s
    for b3,y in R((1,2,3,7,9)):
     if n>>y&1:a[c+23+b3]|=s
    a[c+28]|=s
   if j:break
   a[c+29]=T<<16|S;c+=32;a4+=16
 b9=X(a0[3])
 if ak and not j and not(a2(f,f+256)or d(128)):
  for b in A(12):_(D+b,0)
  for ao in A(2):
   if ao:
    z=0
    for b in A(192):
     if d(64):break
     a9=g(a,D,b)>>9;u(a,D,b,a9<<9|z);z+=a9+7>>3
    if d(64):break
    for b1 in A(6):_(C+40+b1,0)
   for b7 in A(an,an+ak):
    if d(1024):break
    H=am&q;y=0
    for K in A(32):
     if not q>>K&1:
      if b7>>y&1:H|=1<<K
      y+=1
    J=H-a5&B
    if not r(bh-J&B):continue
    a1=-(ab-G(M[1],M[0],J)-(ax-F(N[1],N[0],H)))-b9&B;b5=a1>>30;ad=a1&v;ac=ad>>11;b6=ad&V;W=0 if ac==bi[0]else 1 if ac==bi[1]else 2
    if W>1:continue
    p=0
    while p<24 and a3(D+12,p)!=b6:p+=1
    if p>23:continue
    b=(W<<6)+(W<<5)+(p<<2)+b5;ai=g(a,D,b)
    if not ao:u(a,D,b,(ai>>9)+1<<9);a6+=1
    else:z=ai&511;P=ag(a,C+40,b,3,255);b8(f+z+(P>>3),P&7,J);ah(a,C+40,b,P+1,3,255)
   if j:break
 return al,a6,t
def stage4_sel_sram(b,h,i=C+46,g=8000000):
 c=0
 if h==0:
  for j in A(C,C+30):
   if c+12>g:return c
   k(b,j,0);c+=12
  return c
 for a in A(26):
  if c+128>g:return c
  c+=128
  if h==1:
   e=O(b,i,a)
   if e>O(b,C,a):U(b,C,a,e)
   bl(b,C+4,a,b3(b,C+4,a)+e)
  else:
   d=bo(O(b,C,a))
   if d>Z[a]:d=Z[a]
   f=b7(d,b3(b,C+4,a))
   if f>ad[a]:f=ad[a]
   U(b,C+13,a,d);b4(b,C+17,a,f)
 return c
def s13_out_sram(l,b,i,j,f=1024):
 a=0;d=C+32
 for g in b,i,b,j:
  for h in 0,8:
   if a+96>f:return a
   e=0
   for c in A(8):e|=(g[h+c]&B)<<224-(c<<5)
   k(l,d,e);d+=1;a+=96
 return a
def dc4_drive_sram(l,n,e=0,p=24576,g=Z,m=ad):
 b=l.M;e=e or 628<<57
 for a in A(26):b4(b,C,a,0);b4(b,C+17,a,m[a]);U(b,C+13,a,g[a])
 d=0;f=0;h=0
 while d<e:
  j=0
  for a in A(26):
   if ai(b,C,a)+O(b,C+13,a)>ai(b,C+17,a):j=1;break
  if j:h=1;break
  c=n.getrandbits(128);k(b,C+30,c);o=c&B,c>>32&B,c>>64&B,c>>96&B;i=run_window_py(l,d,p,g,o)
  if i.cf:f=1;break
  for a in A(26):b4(b,C,a,ai(b,C,a)+i.ev[a])
  d+=1
 return f,d,h
def cf(d):
 o,y,q,q=d.B_;s,t=T(d.M,D+18,19),T(d.M,D+21,19);a=(1<<16384)-1;p=[a//((1<<(1<<j))+1)<<(1<<j)for j in A(14)];n=0
 for r in A(32):
  g,b=[a if o>>i&1 else 0 for i in A(32)],[a if y>>i&1 else 0 for i in A(32)]
  for j in A(19):
   l=p[j]if j<14 else a if r>>j-14&1 else 0
   if l:
    for i in A(32):g[i]^=l if s[j]>>i&1 else 0;b[i]^=l if t[j]>>i&1 else 0
  h=[0]*32;k=a
  for i in A(32):e=g[i];c=b[i]^a;h[i]=e^c^k;k=e&c|k&(e^c)
  f=h[5:30]+[h[26]^b[26]^g[26],b[26],b[28],b[30],b[31]]+[0]*K(d.g_)
  for u,x,e,v,c,w in d.g_:f[u]=b9(x,f[e]^(a if v else 0),f[c]^(a if w else 0))
  for c,m in R(d.u_):n+=(f[m>>1]^(a if m&1 else 0)^b[c]).bit_count()
 return n
def au(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def cu(g):b,c,d,e,f=(g>>j&1 for j in(1,2,3,7,9));a=1^c^d;return 1|b<<1|c<<2|d<<3|(1^a&b)<<4|a<<5|1<<6|e<<7|f<<9|((1^f)&(1^e&a))<<10
def cg(cn):
 n=bu();L=[z[i]-Q[i]&B for i in A(16)];b3=P(az(y,L));al=sum(be[a][:3]!=be[b][:3]for a in A(7)for b in A(a+1,7));af=sum(cu(k)==k for k in n.n_);assert b3==1 and al==21 and n.pk_==407627 and af==24;b6=[]
 for t in cn["trials"]:
  aq=t["trial"];av=None
  if aq==0:
   p=n.M;aa=a7(f"alg|{t['seed']}");b0=cf(n);assert b0==0;ab=0
   for o in A(1024):bb,b5=p[aa.randrange(16384)],1+aa.randrange(31);ab+=sum((bb>>s&31==b5)<<s//10 for s in A(5,255,10))==sum(((d|d>>1|d>>2|d>>3|d>>4)&1^1)<<s//10 for s in A(5,255,10)for d in((bb>>s^b5)&31,))
   assert ab==1024;c=[0]*30560;o,o,J,u,o,o=Y(c)
   for r in A(16):
    u(C+1,r,L[r]);u(C+3,r,z[r])
    if r<8:u(C,r,y[r])
   _comp39_sram(c,C,C+1,C+5,C+10);_comp39_sram(c,C,C+3,C+5,C+11);b4=P(c[C+10]==c[C+11]);ah,bk=b1(y,L);bm,bq=b1(y,z)
   def a1():
    for a in A(4):
     for b,c in(0,ah),(2,bk),(4,bm),(6,bq):u(b,a,c[16+a])
     u(8,12+a,L[12+a])
    u(C+1,6,I[227]);u(C+1,7,I[228])
   a1();bl=c0(c);ao=aa.getrandbits;G,co=ao(256),ao(256);o,br,bn=stage0_core_sram(c,G,1<<20,1<<28);aj=P(br==1 and 0<bn<=1<<28 and J(0,3)!=ah[19]and J(C+1,6)!=I[227]);o,bs,bp=stage0_core_sram(c,G,8,10000);a1();cj,cl,cm,o=stage0b_sram(c,G,2,2048);aw=P(cl==q and cj&q==am&q and T(c,C,12)==j(a0+M+N)and cm>=1);V=P(bl and aj and bs==0 and 0<bp<=10000);a4=[]
   for cq,cp in(0,G),(1,co):
    if cq:a1()
    cc,by,o=stage0a_sram(c,cp,500,10000,1<<36);a3=T(c,C+12,8);ac=T(c,8,16);bc=T(c,12,16);V&=P(cc and by>=2 and J(C,0)==a0[0]and S(a3)!=y and ac!=bc and az(a3,ac)and bc==ak(ac));a4+=[a3]
   cb,bx,cx=stage0a_sram(c,G,4,2,2048);V&=P(a4[0]!=a4[1]and cb|bx==0 and 0<cx<=2048);ar=run_window_py(n,0,8,Z)
   for k in A(26):U(p,C+46,k,ar.ev[k])
   ce=stage4_sel_sram(p,0)+stage4_sel_sram(p,1)+stage4_sel_sram(p,2);ch=stage4_sel_sram(c,1,C+46,200);a8=P(0<ce<=8000000 and 0<ch<=200)
   for k in A(26):at=ar.ev[k];ba=min(Z[k],bo(at));a8&=O(p,C+13,k)==ba and ai(p,C+17,k)==min(ad[k],b7(ba,at))
   ae,b8,o,o=n.B_;cw=startup_sram(c,p);bd,bi,bg=advice_b8b_sram(c);bh=P(bd==ae and bi==b8 and bg<=1<<24 and c[D+18:D+24]==p[D+18:D+24])
   def _(a,b):c[a:a+b]=p[a:a+b]
   _(m,400);ck,cy,ci=stage123_sram(c,ae,b8,D+18,D+21,256,1,0xd83d38,64);ax=P(ck==256 and cy==8 and any(c[ay:bj])and all(c[w]&p[w]==c[w]for w in A(ay,e))and c[f]&B==p[f]&B and c[e:e+800]==p[e:e+800]and ci<=1<<37 and cw==1408);_(f,256);c2,c1=advice_k4dp_sram(c,2,4,4,1<<28);o,c4=advice_k4dp_sram(c,1,1,256,2048);c5={g(p,m,l)for l in A(256)};bz=P(c2>=2 and J(D+24,0)>0 and J(D+24,1)>0 and 0<c1<=1<<28 and 0<c4<=2048 and all(g(c,m,l)in c5 if l<4 else g(c,m,l)==h for l in A(256)));_(D+24,2);o,o,o,ct=advice_slp_sram(c,4096);c6,c7,c8,cs=n.p_;W=[1<<i for i in A(23)]
   for bf,b_ in n.pg:W+=[W[bf]^W[b_]]
   cv=sum(W[n.po[t_]]==c3[t_]for t_ in A(24));a5=0
   for a6,(ap,cd)in R(n.l_):
    c9,ca,bt=((4,16,38),(4,16,29),(5,24,64))[a6]
    for F in A(ca):
     X=[F>>i&1 for i in A(c9)]
     for H in ap:X+=[b9(H&3,X[H>>4&1023]^H>>2&1,X[H>>14&1023]^H>>3&1)]
     bw=sum(1<<b_ for b_,oe in R(cd)if(oe&1 if oe>>1==h else X[oe>>1]^oe&1));bv=an[F]if a6==0 else n.b_[F]<<5|n.s_[F]if a6==1 else sum((n.n_[F]>>q_&1)<<i for i,q_ in R((1,2,3,7,9)));a5+=K(ap)<=bt and bw==bv
   cr=P(0<c6<=215 and c7==63 and 0<c8<=123 and cv==24 and a5==56 and 0<cs<=1<<55 and 0<ct<=4096);ag=bh&bz&cr;b2=s13_out_sram(c,[0]*16,L,j(z));a2=1
   for E in A(2048):
    for x in n.n_:
     v=(1 if E&2 else x>>1&1)if E&1 else(x&E)>>1&1
     for b_ in A(2,11):a9=E>>b_&1;v=a9|v if b_==6 else v&a9 if b_==8 else v|x>>b_&1 if a9 else v&(x>>b_&1)
     a2&=v==E+x>>11
   assert b4&V&ag&aw&ax&a8&a2 and b2<=1024;av={"sfs_ok":b3,"sfs_sram":b4,"disjoint_21":al,"packed_utab":n.pk_,"nk5_ok_24":af,"lut3_ok_56":a5,"rec_u5_524k_fails":b0,"tag_ok_1024":ab,"csb_2048_ok":a2,"p0_core_s1_ok":aj,"p0a_live_ok":V,"adv_sram_ok":ag,"p0b_ok":aw,"p13_ok":ax,"p4_exact_ok":a8,"s13_aux":b2}
  b6+=[au(aq,av)]
 return b6
def ch(m):
 k,k,e=bp(8,8,1);i=[]
 for j in m["trials"]:
  c=j["trial"];f=g=None;a=None
  if c<K(e):h,d,b,l=e[c];f=br(">32I",*d+b).hex();g=br(">32I",*d+l).hex();a={"tier":h,"f8":P(b0(b[8])),"f9":P(bk(b[9])),"f10":P(af(b[10])),"f11_tier":r(b[11])};assert a["f8"]==a["f9"]==a["f10"]==1 and a["f11_tier"]==h
  i+=[au(c,a,f,g)]
 return i
def ci(x):
 b=bu();h=[];D=x["experiment_id"][-1]=="d"
 def d(c,a):b=cs(c,a.ev);return b,sum(1 for k in A(38)if a.c[k]>b[k])
 for t in x["trials"]:
  u=t["trial"];f=None
  if u==0:
   if not D:a=run_window_py(b,10000,1024,Z);E,j=d(1024,a);m=sum(abs(a.c[k]-I[147+k])for k in A(38));q=sum(abs(a.ev[k]-I[121+k])for k in A(26));assert j|m|q|a.vf|a.ca==0 and a.gt1==9 and a.gt2==5;f={"win_id":10000,"n_cvs":1024,"cdiff_l1":m,"ediff_l1":q,"thm41_viol":j,"verif_fail":a.vf,"good_t1":a.gt1,"good_t2":a.gt2,"gates":a.gates(),"thm41_ub":sum(E[k]*I[267+k]for k in A(38))}
   else:g=a7(f"nat|{t['seed']}");r=g.getrandbits;l=r(48);w=S(r(32)for _ in A(4));a=run_window_py(b,l,1024,Z,w);_,i=d(1024,a);v=a.ev[1]+a.ev[2];assert i|a.vf|a.ca==0 and a.ok and a.gt1+a.gt2 and 55000<=v<=76000 and 45000<=a.ev[4]<=65000 and 45000<=a.ev[5]<=65000 and 5000<=a.ev[7]<=8600;z=[max(1,e>>10)for e in Z];c=run_window_py(b,l,32,z,w);_,F=d(32,c);n=P(all(c.ev[k]<=z[k]for k in A(26)));_,p,B=dc4_drive_sram(b,g,2,8,Z,ad);y=S(e+100 for e in Z);_,G,o=dc4_drive_sram(b,g,4,16,Z,y);s=P(all(ai(b.M,C,k)<=y[k]for k in A(26)));assert F|c.vf|B==0 and c.ca&n&o&s and p==2;f={"nat_cvs":1024,"nat_t1":a.gt1,"nat_t2":a.gt2,"nat_band":v,"nat_bmh":a.ev[4],"nat_claw":a.ev[7],"nat_viol":i,"tight_abort":c.ca,"tight_ok":n,"drv_wins":p,"drv_halt":o,"drv_ok":s}
  h+=[au(u,f)]
 return h
def cj(ss_):
 i=a7(f"w1011|{ss_}");g=i.getrandbits;l,j=bx(M[2],M[3],N[0],N[1],N[2],N[3]);a,b=[],[]
 while K(a)<16 or K(b)<16:
  c=g(32)&(~q&B)|am&q;f=l-c&B;d=r(f)
  if(d==1 and K(a)<16)or d==2 and K(b)<16:
   k=j-E(N[1])-F(N[1],N[0],c)-J[10]&B
   while 1:
    h=g(32)&~(1<<30)|c&1<<30;e=k-h&B
    if af(e):(a if d==1 else b).append((e,f));break
 return a,b
def ck(i):
 eid=i["experiment_id"];j=[];e=[0]*30560;m,y,n=advice_b8b_sram(e);o=m,y,T(e,16,19),T(e,19,19);a=(1,)if eid[-1]=="1" else(0,2,3)if eid[-1]=="3" else(4,6)if eid[-1]=="6" else(5,);r,s,n=bp(8 if 1 in a else 0,24 if 5 in a else 0,0);q,p=(-86.0,-70.0)if a[0]<4 else(-87.0,-71.0);f,u=(6,64)if K(a)==1 else(1,112)
 for t in i["trials"]:
  k=t["trial"];g=None
  if k==0:
   sd=f"{eid}|{t['seed']}";w,x=cj(sd);h={m_:[0,0,0.0,0]for m_ in a}
   for ri in A(f):
    v=cc(sd if f==1 else f"{sd}|r{ri}",u,a,o,r,s,w,x)
    for m_ in a:c,d=h[m_],v[m_];c[0]+=d[0];c[1]+=d[1];c[2]+=d[2]/f;c[3]=max(c[3],d[3])
   g={"disjoint_cars":7}
   for m_ in a:b=h[m_];l=round(math.log2(b[2]),5)if b[2]>0 else-999.0;assert b[1]==0 and b[0]>=2 and b[3]>=4 and q<=l<=p;g|={f"m{m_}_hits":b[0],f"m{m_}_alive":b[3],f"m{m_}_vf":b[1],f"m{m_}_log2":l}
  j+=[au(k,g)]
 return j
def main():b=json.load(sys.stdin);a=b["experiment_id"];c=(cg if a[-1]=="a" else ch if a[-1]=="s" else ci if a[-1]in("y","d")else ck)(b);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
