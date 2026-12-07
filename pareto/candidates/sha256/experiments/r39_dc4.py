import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
B=range;U=enumerate;V=tuple;J=len;cb=int;a9=random.Random;cu=lzma.decompress;aa=struct.unpack_from;bz=struct.pack;A=0xFFFFFFFF;n=0x7FFFFFFF;w=0x3FFFFFFF;b0=2097151;d=524287;x=131071;f=65535;b1=16383;k=4095;X=2047;Y=(1<<64)-1;bv=(1<<128)-1;a8=(1<<256)-1;y=list;a0=1<<30;be=0xFCFF0000;c0=0x807D6401;bf=0x7FFC0E07;I=1024;P=2048;q=16384;ab=30560;b=cu(_b85(";6jHALM;G9053IM5EXOS;9D0RwssSw>O7ib=TxBQbFa7D9|8=2dcTiUm*}3V;jlXe21M3wKD@|IiKOZ)U)ab<x7WnQ_KI`*!e!MQRZhJM7y?1NQxhXhB^h`>K#wnYDLawl8e|Mq_WA=PmIg{)QB94)cUJjXN@_mWG@#u6&~G5O32+h#lbvZ}>=Fu+%03#4)+!r=<;?1|5`po|z79^)@v2txtP{em6ZJ_Q=ldNO>@VN}XP4zB5#OD=h^%BMMS*a@&p%mJwxI2B8VL0L{s)G@A@@lmzzbCbF3@c+-5!~#F2V@-Y6WiVT(BFcG<K|I<s}PjA5_$Uc-)Xp12>_4<^w`$Iwbk#hE>&#9PWKoHMQy`|4#r)cCE(vCGvdC9M@$LDrLB(M(hg^YheB9pPwr0tS$I}8rq&Yk(v5MN{Q<~CM+r>OID27*rAB$dGt?NX}*TGh0|ds*@sZlPR#Y3lOqkx6IXnn7W@y2wlV9d7Y`sc>>UXWwiel6e>`~0(cRp`>U`8ERFbmXV!oYZ4j>sw7%;g^Kl&=Z;ok`7L)ovfsGzUPdU!X0rnr1d4dE^a`SQAQ*W{S_(QU}$28*OnpPp~%c3!8z!>uFv(I*^{0VEzrB(3~2smRJ;vyd7)Crh|yEyY|EUG>GIPZm4>`TpN+Hhi4r3Jhg1Z-~D+BNg+&g4YZLo+vSQ2_io^=9U~CN5`tE;ejK#y2m?35ObvI5&`>v8#MmH6ufE~k^R1k*`n?5qw^Kk0dkbdpE1yU8?2BUKX%}4{xlFW!M?TGU<<C!twflTE~V&om3%&Ka*KcL(nvLg-`GIVFV*^XtArfZUv>ULVF!Ze6J<Gp!JZPXEXFbx9vO%uRJK30?(Xr!I7c2yn^R6<IV>MAXnSqLeDT)XYyj#Eqhz~0a7K~DXuupa&efskZE5=~O`Eg1z~Nh2Sp2nXW&kc=k$7k#zJ?J>$691#n;&`Ko(h+5g8<E`GZnvi68hjiXg=?l?>I=j47G`DpRBN=)(-z}*mN~qZ^t!xrhDCJ0;42gr1LWGVPMwAI<)vlwF$x3kWbn60{LL7U7^Ogjtm4l#jx%29qOP_dv;lbt-t9z<(!$=+daRn=F=&e_=112>Oj%7xmuf=)auAa0(mdYbZ|viR=)T?dJE?8cDRE2MM#mvK=0Ws#O9wP`dmY$UybC~(4%3$D!Qz^<L3+2W>wYTuM2wsOp!=RZL_E9#;rIg5%7KYxL#u+(8J;&7+mfJCuhuP_ZZX=&K1|aankpy6SVC@bD6o0cC2Cd+gFqQl`=H}&8j6CpW>2BMwd)ZpnwL<%~jHKVb}|D^_yPvy&L#n-iK>EW`cg1H<(0l)jR(%ckcu*H-JEl$%1J3Hk#yLyc-3XT*&G1+>fSh*;!#1hRpF=k3?D7MT2c1m&or3*|0g%!8OEb%?BQdUv~jvu%E(Z14GDq!E<2YicpK~YG>{3>&Fkl9TZ(6`TjgO+s5nxx3hOJ2>Z;|uyMQ%>OPX642mG*D2(J<m5_7DEBRV7h-{Bmr!Uxt*<6FGe0kG>?MhlEAc`2yt^PHLWpfIgFC3t%U)H?4!2G|^z!NRip)_vr;3#Xj5HeRG#DKtwE5o<C-3+LBAG>oflguuyBI50QM5TUK=6#ZN^25L!Dth+C%-)2rw$G<ZXK~^)A5%LQgZoT2*0uvDy>U**Ev_YHb)1*y3YJeN>g$khn`HjSUenlSp-2IY9cVMSie{xkPQmrQL)Pn^bz5S|Pm^S1*tboN(m?@qIcPaB2F&=gX=0a`uoIAu03c`(K<ofzZyL?O7$2)$xHmce4ZL2~JuFBx_Aw7Dwj9trW3;2h(MB^TE}{%Kg*?b<thuY~$;)hn7w=!kFd*;3c5pWgf5y%4^!`!aM2vD<-L91yxLpvu%pq5J9fWa({ye3mP>|&+r(Qk;DQ+GwS{Fa3_tD0);&%ktsv`0yP$u@NhEVgDj35%Wxgna@k<{NhnC`rftZH2sXFVtOD*hwk{k$c5DQwCDo~kb~$9kU{$HC;Kz4?u#@s8P>BTQPN_}KYXjOU4bmOkhuXbT4iSr6)P*_xBtUQYC?m}WZxJqhuEx=X+jE;l4Ut{9M2w=3s1x~E?MrElcunu3%+@Vx$-67oxYkCf_5-{yaT(9ivf!D$Dyx9q0OI<g3`$VUlUKNs^pyt2ZV_5uj}UZFtTUs)AzG>}bz)`(o79&>cP!ye&N{|)^KiSkQ;!7{ZQH3v`tFEh*gcyK?nxyblZAdfrhsNv%Oxi2WSw~z$4u_}8<Lc10A%tt*72;CzamnmkSHz5o6A|6dh&y{7GLpwhuIZqXy5gHu3*VLwjADgE}$52g+<~?8?SLJG18x;TEuR?cflA+hF(w*EE11rnv0!BaI>n(Jqk<(S~_F}&!q!7?pB&|@<l0Afyxv2b4P9<Od2y3S}<tY_tiinx5n;1BGqM;k>*J~O$YSxKNYIfR=Nx_0tqGqBEC;Y=r!Z}P{uhlgEZZ!h+d}dAT;N-Ki-F7JN#!*ThRPuI&4gYh?A;%18s<%;$BfC8~oM-MKhoVD8kPqJ*-Yu17;7R(*C}>V!10DQIxp3F~D{2U|UFHxEKO&O=6_fFpguo;M-6o)eg_VwGd}>^rmjPYyIe3-O-uk8xD3h+46+^5(gM{sjRt_vvs*JlLyhv78M?;*YUzV7f*%BCk=9`}zLi2#%A%QJg31gN>k-<*)R@JrC);|P37ua5`UrKvw7*8j`Sr3LbKn?QaRL^)b>=Yz_bEF&})t3!l`zjtlARr4ks<o&-&N-FgxGT%xg^?M(o>!$Ti32v~0DGj%LwP!WdHT7;2yXn$cNU_NE1d&MyfE{Jz-176my52+e=1Il`N*3IR<eyFC?V)ym}vS5=Z(ICcd>kQ3|SF;^9icDx>dSen+&}sP9Z9B`s@$MH$%IkP*$Q{G4x3xz6YxX%($wlvNcPA_*X?4Rn;yJZi0urb!4=8#P7K#mn@lrtlZmXp`H-mRQr>t8T{?Atf0bX7ZtRqFgp>7RfXHt=R=PH7xGsO5Z(=K6(Vw;8?=5-gC#&aE+6c=ei(G3f$p{jo-sq;*1GG`vqF4%m;@yiDpIlJ2Hh1BAx{}`UbW;+UGfZ9<)kG=H^S!(ft5XG-KiE3w?2H`>;u!0onc`&Sgm5PW<x(o93E;*GRBcBKl9=s#_0WNnS8Whf=br-(s;ZdRX}yO&q!@kEOH82>EjX5_b}I(js=Vc0~}gPBJtOlygCfewJWn`u-2f9|COIDrV_s!{BKatyc?ykus>;dPfv~)J_>Y>>*$lH_xUz!;A}HBSU@fRr!L`*U5y{@M*AffxerntLt)#TIC>yIf~#yl><wSz34C8OOjI9@|1H~Zf&c"),3,None,[{"id":33,"lc":0,"pb":1}])
a5=[p for p in B(2,168)if all(p%d for d in B(2,p))];b2=V(cb(p**.5%1*2**32)for p in a5[:8]);K=V(cb(p**(1/3)%1*2**32)for p in a5);cv=aa("<1064H",b,0);L=b2+aa("<362I",b,2128);cw=aa("<26Q",b,3576);d5=b[3784:16648];cx=b[16648:];z=L[8:16];a1=L[16:32];Q=L[32:36];N=L[36:40];a2=L[40:44];R=L[44:60];a5=V(L[60+5*i:65+5*i]for i in B(7));c=L[95:121];a6=L[185:203];cc=L[203:227];ao=L[305:370];ae,cd,af,bm,aq,cy,a4,ce,c1,bn,cf,cz,ar,t,a7,bo,ag,b3=L[229:247];ah=L[247:249];bp=L[249:251];ac=L[251:267]
def bw(a):return a+(a>>1 if a<100 else a>>3 if a<500 else a>>4)+(16 if 100<=a<500 else 64)
def bd(c,a):b=a+(a>>4)+(c<<4)+P if a<500000 else a+(a>>7)+(c<<3)+P if a<20000000 else a+(a>>8)+(c<<2)+P;return((b<<9)+(b<<7)-(b<<3)-(b<<2)<<46)+c
at=0
for _c in ac:at|=1<<67-_c
bg=at|at<<1;bh=bg|bg<<2;d0=(8,bh|bh<<4),(4,bh),(2,bg),(1,at);ai=V(bd(u,s)for u,s in zip(c,cw));b4,bq,cg,p,m,g,H,C=16384,20480,24576,28672,29696,30208,30464,30496
def ap(a):return[a[z]+R[z]&A for z in B(16)]
def b5(a,b):return ad(a,b)==ad(a,ap(b))
def G(a):return(a>>2^a<<30^a>>13^a<<19^a>>22^a<<10)&A
def D(a):return(a>>6^a<<26^a>>11^a<<21^a>>25^a<<7)&A
def M(a):return(a>>7^a<<25^a>>18^a<<14^a>>3)&A
def S(a):return(a>>17^a<<15^a>>19^a<<13^a>>10)&A
def E(b,c,a):return a^b&(c^a)
def F(a,b,c):return a&b|c&(a^b)
def aj(a):
 b=0
 if a&f==0:b+=16;a>>=16
 if a&255==0:b+=8;a>>=8
 if a&15==0:b+=4;a>>=4
 if a&3==0:b+=2;a>>=2
 return b+(0 if(a&1)else 1)
def l(a,b):return M(a+b&A)-M(a)&A
def b6(a):return l(a,ae)==cd
def br(a):return l(a,af)==bm
def ak(a):return l(a,aq)==cy
def s(b):a=l(b,a4);return 1 if a in(536919648,0xE000BE60)else 2 if a in(536919520,0xE000BDE0,536952416,0xE0013E60,536952288,0xE0013DE0)else 0
def ad(l,o):
 a=y(o)+[0]*23
 for e in B(16,39):a[e]=a[e-16]+M(a[e-15])+a[e-7]+S(a[e-2])&A
 b,f,c,i,d,g,h,j=l
 for m in B(39):k=j+D(d)+E(d,g,h)+K[m]+a[m]&A;n=G(b)+F(b,f,c)&A;j,h,g,d,i,c,f,b=h,g,d,i+k&A,c,f,b,k+n&A
 return[v+c&A for v,c in zip((b,f,c,i,d,g,h,j),l)]
def ch(b):a=ad(b2,[0x44433452,b&A,b>>32&A,0x52484F57]+[0]*12);return a[0],a[1],a[2],a[3]
def b7(b,f):
 c=[b[3],b[2],b[1],b[0]]+[0]*16;d=[b[7],b[6],b[5],b[4]]+[0]*16
 for a in B(16):e=d[a]+D(d[a+3])+E(d[a+3],d[a+2],d[a+1])+K[a]+f[a]&A;d[a+4]=c[a]+e&A;c[a+4]=e+G(c[a+3])+F(c[a+3],c[a+2],c[a+1])&A
 return c,d
def b8(a,c,d):b=a[7]+D(a[4])+E(a[4],a[5],a[6])+c+d&A;return[b+G(a[0])+F(a[0],a[1],a[2])&A,a[0],a[1],a[2],a[3]+b&A,a[4],a[5],a[6]]
def ci(c,q,r,t,u):
 h=[c[3],c[2],c[1],c[0],q,r,t,u,*N,0,0,0,0];e=[c[7],c[6],c[5],c[4],0,0,0,0,0,0,0,0,*Q];b=[0]*12+[*a2]
 for a in B(12):
  n,v,w,x,o=h[a],e[a],e[a+1],e[a+2],e[a+3]
  if a<8:m=h[a+3];l=h[a+4]-G(m)-F(m,h[a+2],h[a+1])&A;e[a+4]=n+l&A
  else:l=e[a+4]-n&A
  b[a]=l-v-D(o)-E(o,x,w)-K[a]&A
 g=[*b,0,0,0,0];k=[*ap(b),0,0,0,0]
 for i in B(16,20):
  for j in g,k:j[i]=j[i-16]+M(j[i-15])+j[i-7]+S(j[i-2])&A
 p=s(b[11])
 if g[16]!=ce or g[17]!=c1 or k[16]-g[16]&A!=0xF7801000 or k[17]-g[17]&A!=3<<30 or not(p and b6(b[8])and br(b[9])and ak(b[10])):return 0,b
 d,f=y(c),y(c)
 for a in B(18):
  d=b8(d,K[a],g[a]);f=b8(f,K[a],k[a])
  if a==7 and d[:4]!=y(N[::-1])or a==11 and d[4:]!=y(Q[::-1])or a==16 and(f[0]-d[0]&A!=be or f[4]-d[4]&A!=256)or a==17 and(f[0]!=d[0]or f[4]-d[4]&A!=c0):return 0,b
 return p,b
def bi(c,a,b):return(a&b)if c==1 else a|b if c else a^b
def rec_u5_bp(b,m,k):
 a=[m>>5+i&1 for i in B(25)]+[k>>i&1 for i in B(5)]+[0]*J(b.g_)
 for f,j,l,g,c,h in b.g_:a[f]=bi(j,a[l]^g,a[c]^h)
 e=0
 for c,d in U(b.u_):e|=(a[d>>1]^d&1)<<c
 return e
def au(b,a,c):return(b>>8)+(a<<c|a)&k
class c2:
 def __init__(a):
  d=a.M=[0]*ab;a.lp=[sum(1<<l for l in B(256)if l>>b&1)for b in B(8)];o=d5;r=aa("<24H",o,0);a.n_=[-k&X for k in r];a.b_=y(o[48:64]);n=0;a.s_=[(n:=n+c)-c for c in a.b_];assert n==25
  for i in B(24):bs(d,H+12,i,r[i])
  for c in B(16):W(d,H+24,c,a.b_[c]<<5|a.s_[c])
  j=lambda b,i:O(d,b,i);Z,_,aq,au=advice_slp_sram(d);a.p_=Z,_,aq,au;a.g_=V((30+i,e&3,e>>4&1023,e>>2&1,e>>14&1023,e>>3&1)for i in B(Z)for e in(j(200,i),));a.u_=V(j(240,i)for i in B(32));a.pg=V((j(260,i)>>4&1023,j(260,i)>>14&1023)for i in B(_));a.po=V(j(280,i)for i in B(24));a.l_=V((V(j(300+(l<<5),i)for i in B(j(402,l))),V(j(324+(l<<5),i)for i in B((7,7,5)[l])))for l in B(3));d[:2660]=[0]*2660;D,a8,p=advice_b8b_sram(d);a.B_=D,a8,T(d,16,19),T(d,19,19);ap=J(o)-64>>1;v=0
  for K in B(25):
   a3=K<<8;ad=m+(K<<4)
   for l in B(256):v=v+(o[64+a3+l]<<8|o[64+ap+a3+l])&f;u(d,ad,l,v)
  a.pk_,p,p=stage123_sram(d,D,a8,H+18,H+21,1<<19,1,0,0);af=ag-b3&A;a5=S(a2[3]);q=g
  for a6 in 0,1:
   for R in B(24):
    ao=-(bp[a6]<<11|r[R])-a5&w;n=[(0,0,0)]
    for i in B(32):
     I,G,C,aj,an,ae,am,at,ak=(x>>i&1 for x in(N[1],N[0],Q[1],Q[0],a7,af,ao,t,ar));a1=[]
     for h,ah,ai in n:
      for x in 0,1:
       a4=x+an+ah;M=a4&1
       if at and M!=ak:continue
       if i<30:
        a9=ai+ae+(aj if C else M)-(I&G^I&x^G&x)-am
        if a9&1:continue
        a0=a9>>1
       else:a0=0
       a1+=[(h|x<<i,a4>>1,a0)]
     n=a1
    L=[[],[],[],[]]
    for h,p,p in n:
     if s(bo-h&A):C=h+a7&A;ac=-(ag-F(N[1],N[0],h)-(b3-E(Q[1],Q[0],C)))-a5&A;L[ac>>30]+=[h]
    for P in B(4):
     Y=sorted(L[P],key=lambda x:x+a7&A);z=J(Y);assert z in(8,16);u(d,H,a6*96+R*4+P,z<<9|q-g)
     for al,h in U(Y):W(d,q,al,h)
     q+=z>>3
  assert q==g+256
class d1:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf"
 def __init__(a):a.c=[0]*38;a.ev=[0]*26;a.ok=1;a.gt1=0;a.gt2=0;a.vf=0;a.ca=0;a.cf=0
 def gates(a):return sum(a.c[i]*L[267+i]for i in B(38))
d6=V(cv[i*38:(i+1)*38]for i in B(28))
def d2(h,c):
 e=(1,h)+V(c);b=[0]*38
 for f,d in U(e):
  g=d6[f]
  for a in B(38):b[a]+=d*g[a]
 return b
def run_window_py(u,z,an,a1=None,T=None):
 a=d1();o=a.c;l=a8;n=ac;b=u.M;i=u.lp;_=S(a2[3])
 if T is None:T=ch(z)
 def q(a=1):o[36]+=a
 def r(*a):
  for b in B(0,J(a),2):o[a[b]]+=a[b+1]
 def a3():o[2]+=3;o[3]+=1;q()
 def C():o[2]+=7;o[3]+=1;q()
 def t(b):
  nonlocal c;o[14]+=1;q()
  if a1 is not None and a.ev[b]>=a1[b]:a.ca+=1;c=1;return 1
  o[15]+=1;a.ev[b]+=1;return 0
 def af(a,b,c):q();o[35]+=2;return(a^b^l,a|b)if c else(a^b,a&b)
 def R(c,a,b):q();o[35]+=2;return(a^b^l,a&b)if c else(a^b,a|b)
 def e(a,b):return(a^l)if b else a
 def L(a,b,c):o[0]+=1;q(2);return(l if a else 0)if a==b else e(c,1-b)
 def I(a,c,d):return s(s(b[b4|a&k],b[bq|c&k]),b[cg|d&k])
 def O(a,c,d,e):o[c]+=1;o[d]+=1;o[e]+=1;b=a&-a;return aj(b),a^b
 def ab(b):o[30]+=1;o[31]+=1;o[29]+=1;a=b&-b;return aj(a)if a&A else 32+aj(a>>32),b^a
 def h(a,b):o[35]+=1;return a^b
 def s(a,b):o[35]+=1;return a&b
 def v(a,b):o[35]+=1;return a|b
 def U(a,b,e,f,c,g):d=h(a,b);return h(d,c),h(h(e,f),h(g,v(s(a,b),s(d,c))))
 def V(p,i,r,e,m,a,b,c):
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
 def W(c,d,g,n,k,f,i,a,b):
  if f==0:o=h(d,k);m=(v if i else s)(g,n);return s(c,e(o,i)),*j(a,b,m)
  if f==1:return s(c,d^l),*j(a,b,g)
  return s(c,d),a,b
 def j(a,c,b):return h(a,b),h(c,s(a,b))
 def ai(a,c,f,b,d):
  q(2)
  if f:g=e(d,c);o[35]+=4;return a&b|(a^b)&g
  o[35]+=1;return(a|b)if c else a&b
 def y(b,c,g,a,i):
  q(2)
  if g:d=e(i,c);f=h(a,d);o[35]+=3;return(b^d)&f^d,f
  o[35]+=1;return b|a if c else b&a,e(a,c)
 def ao(a,d,c,b):
  q()
  if c:a=h(a,b)
  q();return e(a,d)
 def a5(a,b,c):o[35]+=2;return(a^b^l,a|b)if c else(a^b,a&b)
 def al(a7,L,bo,I):
  at=I&X;bp=(bo&X)+at;cf=bp&X;c2=bp>>11&1;o[12]+=1;b2,ax,a8,a0,Z=[[0]*L for _ in B(5)];ad,au,av,bm=[-1,-1],[[],[]],[0,0],[0,0];C=(I>>11)+ah[0]&d;H=(I>>11)+ah[1]&d
  def ay(a):
   f=a&127
   if f&120==120:return 3
   g=a+8&d;h=a>>3&1;c=0
   for b in 0,1:e=g if(h^b)else a;i=e>>4&1^b;j=e>>5&1^b;k=e>>6&1^b;c+=13 if i else 7 if j else 1 if k else 0
   return 0 if c<=14 else 1 if c<=20 else 2
  for m in B(L):
   Y=p|a7+m<<5;b2[m]=b[Y|22];ax[m]=b[Y|28];b9=b[Y|29];r(4,1,5,1,36,3,12,2,11,2);a0[m]=0 if at+(b9>>16)<P else 1 if at+(b9&f)>=2048 else 2
   if a0[m]<2:
    x=a0[m]
    if not au[x]:
     av[x]=(I>>11)+ah[0]+x&d;bm[x]=(I>>11)+ah[1]+x&d;ad[x]=ay(av[x]);r(15,2,3,2,36,2,0,8)
     if t(8 if ad[x]<3 else 9):return None
    Z[m]=ad[x]
    if t(10+Z[m]):return None
    au[x]+=[m]
   else:
    ap=C&127;Z[m]=5 if ap in(119,127)else 4 if ap&120==120 else 3 if ap&7==7 else ay(C);o[0]+=8
    if t(14+Z[m]):return None
  def bs(i,g):
   q();f=[];c=[]
   for a in B(L):j=p|a7+a<<5;h=b[j|i];f+=[[e(h,g&1)]+[0]*10];c+=[h if g&1 else 0]
   for d in B(1,11):
    k=g>>d&1;q()
    for a in B(L):f[a][d],c[a]=a5(b[p|a7+a<<5|i+d],c[a],k)
   return f,c
  cg,c3=bs(0,bo);bw,c1=bs(11,cf);q();a4=[None]*L;aa=[None]*L
  for m in B(L):
   b0=h(h(c1[m],b2[m]),c3[m])^e(0,c2^(a0[m]==1));a8[m]=b0;F=bw[m]+cg[m]+[b0];o[35]+=J(u.pg)
   for bx,by in u.pg:F+=[F[bx]^F[by]]
   a4[m]=[F[o_]for o_ in u.po];aa[m]=[[0]*4,(F[45],F[6],F[20],F[3],F[25],F[58],F[67],a4[m][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]
  def K(a,b,c):return h(h(a,b),c)
  def V(a):return[a>>j&1 for j in B(19)]
  def W(a,b,c):return e(a,c)if b is None else h(a,b)
  def bq(b,c,d,a):return(s(b^l,a^l)if c else s(b,a))if d==0 else v(b,a^l)if c else v(b^l,a)
  def bv(c,b,I,B,a,r,u,i,j,v,x,y,F,G,H,J,q):a=s(a,I);C=D(11,u,B);k=e(A(14,r),c);m=D(14,e(g[4],c),k);n=D(15,v,m);a=s(a,e(A(15,h(F,m)),c)^l);E,d=z(12,i,C);t,f=z(13,j,E);a=s(a,h(t,k)^l);o=D(16,x,n);a=s(a,A(16,K(G,d,n))^l);p=D(17,y,o);a=s(a,e(A(17,K(H,f,o)),c)^l);w[0][b]=s(s(a,e(A(18,h(p,J)),c)^l),h(q,d)^l);w[5][b]=i;w[6][b]=j;w[11][b]=d;w[12][b]=f
  def af(b):c=D(7,g[0],b);i,d=z(8,g[1],c);j,e=z(9,g[2],i);a,f=z(10,g[3],j);return a,d,e,f,s(bn,A(11,h(a6,a))^l)
  def G(c,a,b):return(v if c else s)(a,b)
  def bt(c):d=lambda ix,a,b:G(c[ix],a,b);return d,lambda ix,a,b:(d(ix,a,b),e(b,c[ix])),lambda ix,a:e(a,c[ix])
  def br(T,aj,ak,al,a4,ae,ag,B,a1):
   nonlocal D,z,A;D,z,A=bt(T)
   for b in 0,1:
    a6=e(0,b);p=e(g[5],T[7]^b);ah,u,H,v,ai=af(p);w[9][b]=u;w[10][b]=H;N=h(g[7],u);C=h(g[8],H);E=h(g[9],v);V=h(g[11],u);a8=h(g[13],u);P=h(U,s(M^l,u));ab=K(a2,u,H);a9=h(g[14],H);X=K(g[17],H,v);aa=h(g[19],v);ac=h(g[18],v);r=K(g[10],v,B)if a4 else h(g[10],v)^l
    for x in 0,1:
     f=b<<1|x;O=T[3]^x;t=aj[x];m=ak[x];n=al[x];o=I=J=0
     if a4:
      S=bq(r,O,b,B)
      if not O:q(3);d=G(t,N,S);c=G(m,C,d);F=h(G(n,E,c),p)^l;i,j,k=e(S,t),e(d,m),e(c,n)
      else:R=ag if x else ae;d,i=y(N,t,R>>4&1,S,B);c,j=y(C,m,R>>5&1,d,B);ad,k=y(E,n,R>>6&1,c,B);F=h(ad,p)^l
      w[7][f]=i;w[8][f]=j;w[13][f]=e(r,O^b)
     elif O==b:
      o=t^b;i=None;d=N if o else a6
      if a1:q(4)
      if o:c=G(m,C,d);j=e(d,m);a0=0
      else:I=m^b;j=None;c=C if I else a6;a0=1-I
      if a0:J=n^b;k=None;F=h(E,p)^l if J else e(p,1-b)
      else:F=h(G(n,E,c),p)^l;k=e(c,n)
      w[7][f]=e(0,o);w[8][f]=e(0,I)if j is None else j;w[13][f]=r^l
     else:
      if a1:q(4)
      d=G(t,N,r);c=G(m,C,d);F=h(G(n,E,c),p)^l;i,j,k=e(r,t),e(d,m),e(c,n);w[7][f]=i;w[8][f]=j;w[13][f]=r
     if i is not None:a7=h(i,k);_=h(V,a7);a5=h(X,a7);Z=h(P,s(M^l,i))
     else:_=W(e(V,o),k,J);a5=W(e(X,o),k,J);Z=h(P,M^l)if o else P
     Q=lambda a:W(a,i,o);L=lambda a:W(a,j,I);Y=lambda a:W(a,k,J);bv(b,f,ai,ah,F,_,Q(a8),L(a9),Y(aa),Q(g[15]),L(g[16]),Y(g[20]),L(ab),a5,L(ac),Q(a3),Z)
  def bu(v,k,u,q,t,e,f,i,d,m,n,o):c,j,p=(h(d,e),h(m,f),h(n,i))if o else(e,f,i);b=lambda a,r:h(a,r)if o else a;w[7][k]=c;w[8][k]=j;bv(v,k,u,q,t,b(h(g[11],c),n),h(g[13],c),h(g[14],j),h(g[19],p),b(g[15],d),b(g[16],m),b(g[20],n),K(a2,e,j),b(K(g[17],f,p),d),b(h(g[18],i),m),b(a3,d),h(U,s(M^l,c)))
  def az(F,E,G):
   nonlocal D,z,A
   if G:o[35]+=4
   for a in 0,1:
    q=V(E if a else F);D,z,A=bt(q);f=v if a==0 else s
    for b in 0,1:
     d=b<<1|a;j=e(g[5],q[7]^b);B,x,y,c,C=af(j);k=b==a
     if k:i=h(g[10],c)^l;m=f(h(g[7],x),i);n=f(h(g[8],y),m);p=h(f(h(g[9],c),n),j)^l;r,t,u=e(i,1-a),e(m,1-a),e(n,1-a);w[13][d]=i
     else:r=t=u=0;p=e(j,1-b);w[13][d]=h(g[10],c)
     bu(b,d,C,B,p,x,y,c,r,t,u,k)
  D=z=A=None
  for x in 0,1:
   b5=au[x]
   if not b5:continue
   bi,ab,bl=av[x],bm[x],ad[x];k=V(bi);o[0]+=2;q(30 if bl<3 else 26);N,Q,O=e(0,k[1]),e(0,k[2]),e(0,k[1]^k[2])
   for m in b5:
    g=a4[m];w=aa[m];bn=ax[m];w[2]=[N,N];w[3]=[Q,Q];w[4]=[O,O];M=e(a8[m],k[0]);U=h(s(M,e(g[22],k[0])),e(g[23],k[0]^k[1]));a6=e(g[6],k[0]);a2=e(g[12],k[0]);a3=e(g[21],k[0])
    if bl<3:br(k,(k[4],ab>>4&1),(k[5],ab>>5&1),(k[6],ab>>6&1),0,0,0,0,0)
    else:az(bi,ab,1)
  for m in B(L):
   if a0[m]!=2:continue
   Y=p|a7+m<<5;g=a4[m];w=aa[m];bn=ax[m];aw=Z[m];a9,ba,bb,bc,bd=[b[Y|23+i]for i in B(5)];aq=h(ba,bb)^l;c8=l,a9,ba,bb,s(aq,a9)^l,aq,l,bc,0,bd,s(bd^l,s(bc,aq)^l);ca=I&1;bh=I>>1&1;q(2);a1=(l if bh else a9)if ca else a9 if bh else 0
   for ae in B(2,11):ar=I>>ae&1;q();a1=(l if ar else a1)if ae==6 else(a1 if ar else 0)if ae==8 else G(ar,a1,c8[ae])
   E=a1;r(15,2,3,2,36,2);bf=h(g[22],E)
   def ag(b,f):q();a,d,i,j,k,c=(a8[m]^l,bf^l,g[23],g[6]^l,g[12]^l,g[21]^l)if b else(a8[m],bf,h(g[23],E),g[6],g[12],g[21]);o[0]+=1;q();return a,h(s(a,d),e(i,b^f)),j,k,c
   def aj(b,a,c,d):
    h=e(E,b)if c else e(0,b)
    if c:q();g=e(E,a)if d else e(0,a);f=e(E,b^a)if(c^d)else e(0,b^a)
    else:g,f=e(0,a),e(0,b^a)
    o[0]+=1;return h,g,f
   if aw<4:
    b6=aw==3;k=V(C);M,U,a6,a2,a3=ag(k[0],k[1]);q(13);N,Q,O=aj(k[1],k[2],k[0],k[0]&k[1]);w[2]=[N,N];w[3]=[Q,Q];w[4]=[O,O];b3=b4=0
    if b6:b3=C^C+1&d;b4=H^H+1&d;o[15]+=2;o[13]+=2;q(2)
    br(k,(k[4],H>>4&1),(k[5],H>>5&1),(k[6],H>>6&1),b6,b3,b4,E,1)
   elif aw==4:o[3]+=1;q(25);ak=C&1;am=C>>1&1;M,U,a6,a2,a3=ag(ak,am);N,Q,O=aj(am,C>>2&1,ak,ak&am);w[2]=[N,N];w[3]=[Q,Q];w[4]=[O,O];az(C,H,0)
   else:
    o[3]+=1;q();ce=C,H;c4=C^C+1&d,H^H+1&d;o[15]+=2;o[13]+=2
    for T in 0,1:
     k=V(ce[T]);S=V(c4[T]);M,U,a6,a2,a3=ag(k[0],k[1]);w[2][T],w[3][T],w[4][T]=aj(k[1],k[2],S[1],S[2]);D=lambda j,a,c:ai(a,k[j],S[j],c,E);z=lambda j,a,c:y(a,k[j],S[j],c,E);A=lambda j,a:ao(a,k[j],S[j],E);bz=A(7,g[5])
     for R in 0,1:
      be=R<<1|T;bg=e(0,R);b8=bz^bg;c5,bj,bk,ac,c9=af(b8);q(2)
      if not S[3]:an=e(h(g[10],ac),k[3]^R);b7=bg if k[3]==R else an
      else:b1=K(g[10],ac,E);an=e(b1,k[3]^R);b7=bq(b1,k[3],R,E)
      c6,cb=z(4,h(g[7],bj),b7);c7,cc=z(5,h(g[8],bk),c6);c0,cd=z(6,h(g[9],ac),c7);w[13][be]=an;bu(R,be,c9,c5,h(c0,b8)^l,bj,bk,ac,cb,cc,cd,1)
  return aa
 def am(q,r,l,e):
  o[12]+=2;o[0]+=180;p=q+r&X;m=p+(l&X);k=lambda z,n:[z>>g&1 for g in B(n)];b=k(m,11);a=k(p,11)+[0]*21;d=k(l,30);c=[0]*31;c[11]=m>>11&1;a[14]=e;a[25]=b[7]^e^a[10]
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
  assert M(h)-h&w==l;return h
 def Z(a,b):a=a>>128 if b&8 else a;a=a>>64 if b&4 else a;a=a>>32 if b&2 else a;return(a>>16 if b&1 else a)&f
 def a9(d,c):
  a=[d>>o&31 for o in B(0,250,10)]
  for b in B(5):a=[a[i+1]if(c>>b&1)and i+1<J(a)else a[i]for i in B(0,J(a),2)]
  return a[0]
 o[34]+=26+1;o[33]+=26+1;q(26+3);c=0
 def a4(a2,R,s,x,an,L,W,ay):
  r(0,29,4,1,24,24,28,19);P=u.s_[W];O=u.b_[W];ac=al(P,O,x,L)
  if ac is None:return 1
  for V in B(O):
   at=P+V;d=ac[V];b8,b9,be,b3,b2,b4,b7,b1=d[1]
   for e in B(4):
    i=e&1;p=e>>1;b0=d[0][e]
    for a6 in B(4):
     aa=a6<<6;j=b0>>aa&Y;C()
     if not j:continue
     if t(20):return 1
     o[29]+=22;c=lambda z:z>>aa&Y;ai,J,aj=c(d[2][i]),c(d[3][i]),c(d[4][i]);av=c(b1)^c(d[7][e])^c(d[9][p])^c(d[11][e]);a1=c(b3)^c(b2)^c(b4)^c(b7)^c(d[8][e])^c(d[10][p])^c(d[12][e]);aw=(c(d[5][e])^c(b8)^ai)&av^a1^aj;ax=(c(d[6][e])^c(b9)^c(be)^J)&a1^c(d[13][e])^J;j&=~(aw|ax)&Y;C()
     while j:
      au,j=ab(j)
      if t(21):return 1
      a5=a6<<6|au;a9=Z(b[m|at<<4|a5>>4],a5&15);r(36,1,32,1,26,1,9,1);ar=a9&X;a3=a9>>11;ao=L+(ah[i]<<11|u.n_[a3])&w;o[0]+=68;o[23]+=1;y=am(ar,x,ao,p);aq=M(y)-y-an&A;I=-aq-_&A;az=I>>30;h=y-x&A;ap=I-h&A;r(28,7,24,6,25,1,36,1)
      if not ak(ap):C();continue
      T=(i<<6|i<<5)+(a3<<2|az);a8=Z(b[H|T>>4],T&15);l=a8>>9;U=a8&255;r(36,1,32,1,26,1,9,1)
      if t(23 if l>8 else 22):return 1
      bb=b[g|U];bc=b[g|U+1&255]if l>8 else 0;r(4,4+(l>8),36,1)
      for S in B(l):
       q();f=(bb if S<8 else bc)>>((S&7)<<5)&A;k=f+a7&A;ba=ag-F(N[1],N[0],f)&A;n=h+ba&A;r(28,4,24,11,25,1,0,1,36,2)
       if(n^k)&a0 or F(N[0],f,h)-E(Q[0],k,n)&A!=ay:continue
       if t(24):return 1
       ae=s+(N[1]-G(N[0])-F(N[0],f,h))&A;ad=R+(N[0]-G(f)-F(f,h,s))&A;bd=Q[0]-N[0]-ad-D(k)-E(k,n,ae)-K[8]&A;r(28,13,24,19,25,1,36,1)
       if not b6(bd):continue
       if t(25):return 1
       r(28,420,24,596,25,35,0,14,36,28,37,2);v,af=ci(a2,R,s,h,f)
       if v==1:a.gt1+=1
       elif v==2:a.gt2+=1
       else:a.vf+=1
       if v and b5(a2,af):a.cf=1
       return 1
      C()
  return 0
 def aa(bw):
  nonlocal c;q();o[12]+=1;o[11]+=1;br=[bw&A,z&A,z>>32&A,970735620,*T,z>>64&A]+[0]*7;am=ad(b2,br);o[37]+=1;a4,ac,cr,cd,a5,at,cq,cs=am;c2,b1,bq,k=c3(am);M=cd-c2&A;bx=b1+bn-9246132&A;bv=bq+9246132-bn&A;bz=a4^ac;by=a4&ac;c1=a5^at;p=(k>>15)-65528&x;w=p+(M>>15)&x;r(24,14,28,15,15,2,11,3,36,3);bk=(k&7)-7;K=bk&7;bo=1 if bk<0 else 0;a=[0]*15;au=k>>3&1;r(28,13,24,10,0,4,36,2);a[3]=e(i[0],au^bo);G=(0 if au else i[0])if bo==0 else i[0]if au else l
  for b in B(4,9):a[b],G=R(k>>b&1,i[b-3],G)
  bp=G;ax=(k>>9&15)-7;bf=ax-1;bs=1 if ax<0 else 0;bt=1 if bf<0 else 0
  for b in B(9,13):a[b]=L(ax>>b-9&1,bf>>b-9&1,bp)
  G=L(bs,bt,bp);a[13],G=R(k>>13&1,i[6],G);a[14],D=R(k>>14&1,i[7],G);ao=K+(M&7);c0=ao&7;H=[0]*15;ai=M>>3&1;q(2);H[3]=e(a[3],ai^(ao>=8));an=(a[3]if ai else 0)if ao<8 else l if ai else a[3]
  for b in B(4,15):H[b],an=af(a[b],an,M>>b&1)
  av=an;b8=h(D,av);ah=h(a[3],a[14]);Z=h(a[4],D);ay=h(a[5],D);az=h(a[6],D);a7=h(H[10],b8);C=[h(H[b+6],H[b+11])for b in B(4)];bi=h(a[13],C[0]);bj=h(ah,C[1]);b0=h(Z,C[2]);O=bn+b1+1+(F(K,a4,ac)&7)+(E(c0,a5,at)&7)+(~K&7)&31;a9=a[3]^l;N=a[4]^l
  for v,bm,ck,cl in(3,8,a[3],H[3]),(4,16,a[4],H[4]):
   for a1,ak,bh in(a4>>v&1,ac>>v&1,ck),(a5>>v&1,at>>v&1,e(cl,1-(a5>>v&1))):
    q(2)
    if a1==ak:O=O+bm&31 if a1 else O
    elif bm==8:a9,N=j(a9,N,bh)
    else:N=h(N,bh)
  if p&127>=8 and 8<=w&1023<=1022:
   o[0]+=4;q(8);Q,S,aq,ab,X=(K>>2^p>>7)&1,p>>8&1,w>>10&1,w>>11&1,w>>12&1;ar,al,aw,c4,c5,g=V(e(bi,Q^aq),e(bj,S^ab),e(a[13],Q),e(ah,S),e(C[1],ab),O^(w>>14&1)<<4,a9,N);o[0]+=3;q(4);I=(p>>9^1-(p-1&1))&1;ce,cp,cj=(e(Z,I),e(Z,1-I)),(e(b0,I^X),e(b0,1-(I^X))),(e(a7,w&1),e(a7,1-(w&1)));ch,ci=e(C[2],X),e(C[3],w>>13&1);ca=g>>2&1;bb,b6,b7=[],[],[]
   for J in 0,1:c8,a1,ak=W(ar,cp[J],ce[J],ch,al,aw,ca,c4,c5);bb+=[c8];b6+=[a1];b7+=[ak]
   bd=g>>3&1;cb=(g>>4^bd)&1;b9,ba,cc,Y=p>>10&1,p>>11&1,p&127,[0]*8
   for a3 in B(4):J=a3&1;_=cc-a3;bg=_-1;r(4,1,0,3,36,4);cf=e(a[5],(_>>1^b9)&1)if(_&1)else e(ay,(b9^1-(bg>>1&1))&1);cg,ae=(a[6],(_>>2^ba)&1)if(_&3)else(az,(ba^1-(bg>>2&1))&1);y,ag=U(cf,ci,cg,cj[J],b6[J],b7[J]);ag=e(ag,cb^ae);bc=s(bb[J],e(y,1-bd));Y[a3]=s(bc,ag);Y[a3+4]=s(bc,ag^l)
  else:
   if t(0):return
   Y=[]
   for bu in B(8):
    r(36,3,4,1,5,1,15,5,13,6,0,2,3,2);d=(k>>15)-(65528|bu)&x;u=d-1&x;bl=not(d^u)&2;aj=not(d^u)&4;a2=d&127!=0;f=d+(M>>15)&x;b3=f+1&x;b4=f-1&x;a8=not(b3^f|b4^f)&31744;ae=be=0;Q=(K>>2^d>>7)&1;S=d>>8&1;I=(d>>9^1-(u&1))&1;aq=f>>10&1;ab=f>>11&1;X=f>>12&1
    if a2 and a8:q(14);o[0]+=3
    else:q(2+(8 if a2 else 6)+(5 if a8 else 0))
    if a2:m=e(a[13],Q),e(ah,S),e(Z,I),e(a[5],(d>>1^d>>10)&1)if bl else e(ay,(d>>10^1-(u>>1&1))&1),a[6]if aj else az;ae=(((d>>2 if aj else 1-(u>>2&1))^d>>11)&1)<<4
    else:P=[L(d>>b+7&1,u>>b+7&1,D)for b in B(5)];m=e(h(a[13],P[0]),K>>2&1),h(ah,P[1]),h(e(Z,1-(u&1)),P[2]),h(e(a[5],d>>1&1)if bl else e(ay,1-(u>>1&1)),P[3]),h(e(a[6],d>>2&1)if aj else e(az,1-(u>>2&1)),P[4])
    if a8:n=[e(C[b],f>>10+b&1)for b in B(4)]+[e(a7,f&1)];be=(f>>14&1)<<4
    else:
     c7,c6=s(D^l,av),s(D,av^l);n=[]
     for b in B(5):v=b+10;ap=(b3^f)>>v&1;b5=(b4^f)>>v&1;q(3);n+=[h(C[b]if b<4 else e(a7,f&1),e(0 if not(ap|b5)else b8 if ap&b5 else c7 if ap else c6,f>>v&1))]
     q()
    cm,cn,co=(e(bi,Q^aq),e(bj,S^ab),e(b0,I^X))if a2 and a8 else(h(m[0],n[0]),h(m[1],n[1]),h(m[2],n[2]));g=O^ae^be;y,a0=U(m[3],n[3],m[4],n[4],a9,N);ar,al,aw,y,a0,g=V(cm,cn,m[0],m[1],n[1],g,y,a0);c9,y,a0=W(ar,co,m[2],n[2],al,aw,g>>2&1,y,a0);q(2)
    if g>>3&1:y^=l;g^=16
    Y+=[s(c9,s(y^l,e(a0,g>>4&1)))]
  a6(am,Y,k,M,bx,bv,bz,by,c1)
 def a6(Q,ap,ab,al,ag,af,ai,ah,am):
  s,U,Y,at,aj,V,ac,ac=Q
  for P in B(8):
   r(4,1,5,1,36,1);ao=ap[P]
   for W in B(8):
    y=ao>>(W<<5)&A;a3()
    while y:
     ae,y=O(y,27,28,24);X=W<<5|ae;aa=bf|(X&63)<<3|(X>>6&3)<<13|P<<15;a=ab-aa&A;R=a+al&A;i=ag+G(a)+(a&ai|ah)+D(R)+(R&am^V)-a&A;p=i>>5&b0;T=i>>26&15;r(24,8,28,7,14,1,36,1);l=0
     if p>=67:
      a2=p>>8&k;e=p&255;a5=au(p,T,8);a7=au(p,T,7);r(5,1,36,1)
      if t(1 if e>=67 else 2):return
      h=I(a2,a5,a7);o[1]+=132;ad=0 if e>=67 else I(a2-1,a5-1,a7-1);r(12,2 if e>=67 else 5,0,1 if e>=67 else 0,36,4 if e>=67 else 3);g,aq=e>>4,e&15
      if e>=67:
       d=h<<67
       if g&8:d>>=128
      else:d=(h<<256|ad)>>189
      if g&4:d>>=64
      if g&2:d>>=32
      if g&1:d>>=16
      for m,ar in d0:d=(d>>m if aq&m else d)&ar
      l=0
      for c in B(16):l|=(d>>67-n[c]&1)<<c
     else:
      if t(3):return
      for c in B(16):
       j=(i>>5)-n[c]&0x7FFFFFF;f=j&b0;g=j>>21&15;h=I(f>>8,au(f,g,8),au(f,g,7));r(20,1,12,2,1,255)
       for m in 128,64,32,16,8,4,2,1:h=(h>>m if f&m else h)&(1<<m)-1
       l|=h<<c
     r(8,1,36,1)
     while l:
      c,l=O(l,10,12,7)
      if t(4):return
      j=(i>>5)-n[c]&0x7FFFFFF;f=j&b0;L=j>>21&15;H=(j&33554431)<<5;a0=f>>14^(L<<2)+L;C=(a0>>5)+(a0&31);ax=1+(C-31 if C>=31 else C);r(0,263,20,1,2,2,4,4,5,1,6,1,17,1,36,1);a1=b[f&b1];v=0;Z=5
      for av in B(25):
       if a1>>Z&31==ax:v|=1<<av
       Z+=10
      while v:
       aw,v=O(v,18,19,16)
       if t(5):return
       x=rec_u5_bp(u,H,a9(a1,aw));J=M(x)-x&A;r(1,120,0,215,24,2,28,1,22,1,36,1)
       if J&w!=H:r(17,1,36,1);continue
       if t(6):return
       z=(i-J&A)>>30;r(28,1,0,1,36,1)
       if(z^z>>1)&1:r(17,1,36,1);continue
       if t(7):return
       an=z<<30|9240596|(173+n[c]&255)<<5;q=i+a+x+af&A;ak=at+a-G(s)-F(s,U,Y)&A;S=Y+q-G(a)-F(a,s,U)&A;a8=-G(q)-F(q,a,s)-V-D(S)-E(S,ak,aj)-K[2]&A;N=c1-x-a8&A
       if a4(Q,a,q,a8,N,N-_&w,c,an):return
       r(17,1,36,1)
      r(8,1,36,1)
     a3()
 for ae in B(an):
  if c:break
  aa(ae)
  if not c:
   q()
   if not a.ok:a.ca+=1;c=1
 r(34,26,0,128,9,128,11,128,12,128,35,128,36,24);return a
def c3(k):d,l,i,n,e,m,g,j=k;f=G(d)+F(d,l,i)&A;h=-f-j-D(e)-E(e,m,g)-K[0]&A;b=g+K[1]&A;c=ce-cz-cf-h+b&A;a=b-c&A;return f,c,a,cf-a&A
def bx(s=8,t=8,w=0):
 d,e,h=[],[],[]
 for i in B(32):
  b=1 if i<8 else 2
  if(b==1 and J(d)>=s)or b==2 and J(e)>=t:continue
  v,c,m,n,o=aa("<2H3I",cx,i*16);j,q=divmod(v,24576);u=ch(j);f=[q,j,0,970735620,*u]+[0]*8;g=ad(b2,f);k,k,k,p=c3(g);l=p-(bf|(c&63)<<3|(c>>6&3)<<13|c>>8<<15)&A;r,a=ci(g,l,m,n,o);assert r==b;(d if b==1 else e).append((a[8],a[9],a[10],a[11]))
  if w:h+=[(b,f,a,ap(a))]
 return d,e,h
def v(b,e):c=e^b;a=e&n;d=c>>1;return(-1,0)if(c&1)or(a^n)&(d^b)else(a,d&a)
def cl(ss_,Q,bl,d1,az,b0,bx,bz):
 Z=[a-b&A for a,b in zip(a1,R)];d3,d4=b7(z,Z);d5,d9=b7(z,a1);au,av=0xCC19E60C,0xF9983C0F
 def b1(b,d,e):
  c=[];a=0
  while 1:
   if l(a,d)==e:c+=[a]
   a=a-b&b
   if not a:return c
 br,bs=b1(au,ae,cd),b1(av,af,bm);dq,dr,dt,c3=J(br),J(bs),~au&A,~av&A
 def bg(d,e,c,b):a,f=v(b,c);return a>=0 and not(f^e)&a&d
 p=[0]*24
 for j in B(4):
  for c5,H in(0,d3),(2,d4),(4,d5),(6,d9):W(p,c5,j,H[16+j])
 for j in B(16):W(p,8,j,Z[j]);W(p,12,j,a1[j])
 r(p,16,L[227]);r(p,17,L[228]);bq={m:[0,0,0.0,0]for m in bl};a7=0,0,0
 for si,(an,bu,bv,df,dg)in U(a5):
  aa=lambda x,m:(x&n,(m^x)>>1&(x&n));ar=((*aa(an,3<<30),an),)+(a7,)*5;at=a6[:3],a6[3:6],(*aa(bu,be),bu),a7,(*aa(bv,3<<30),bv),(df,dg,0);d6=an==a0;bt=a9(ss_+"|c"+str(si));cf=bt.getrandbits;y=[p[:]for _ in B(Q)];bi=0.0;bd=0
  for c in B(18,24):
   bo=(256,768,768,32,128,16)[c-18];o=[];ao=0.0;k=c<23;a8,ag,dk=at[c-18];da,dc,cv=ar[c-18];h=c-12;d7,db,d8=ar[c-17]if k else a7;dj,dm,dl=at[c-17]if k else a7
   for pi,f in U(y):
    d=lambda b,i:O(f,b,i);do,_,bc,ap,P,_=ay(f,c)
    if c>18 and(P or ap or c<22 and d(12,c-5)-d(8,c-5)+R[c-14]+M(d(12,c-13))-M(d(8,c-13))&A):continue
    V,ad=v(bc,dk)
    if V<0 or(ad^ag)&V&a8:continue
    if c==18:de,b2=d(2,5),d(0,5);ah=a8|524320|V;bh=ag|de&524320|ad;c9,cb=v(ap,cv);b6=a0 if d6 else 0;ca=da|c9|83952640|b6;cc=dc|cb|b2&(83951616|b6)|(b2>>21&1)<<10
    else:ah,bh=a8|V,ag|ad
    c4=~ah&A;c0=2.0**-ah.bit_count();ac=ax(f,c+1)if k else 0
    if c>18 and k and ac:continue
    ct=d(4,h-3)+d(6,h-3)-d(0,h-3)-d(2,h-3)+ac&A if k else 0;cu=d(0,h-3)-d(4,h-3)&A if k else 0;cx,cy,d2,ch,cz,d0,dd,ci=(d(q,h-j)for q in(4,0,6,2)for j in(1,2))
    for _ in B(bo):
     u=cf(32)&c4|bh
     if k:
      e=u+do&A
      if c==18 and(e&ca!=cc or(e>>7^e>>19)&1!=1 or(e>>9^e>>18)&1!=1):continue
      H=u+bc&A;q=e+ap&A
      if ct+D(H)+E(H,cz,d0)-D(u)-E(u,dd,ci)+(G(q)-G(e)if c==18 else 0)+F(q,cx,cy)-F(e,d2,ch)+cu&A:continue
      c8,_,ba,ce=bk(f,h+1,e,u,q,H,ac)
      if not bg(d7,db,d8,ba+ce-c8&A)or not bg(dj,dm,dl,ba):continue
     o+=[(pi,u,c0)];ao+=c0
   if not o:bd=1;break
   bi+=math.log2(ao/(Q*bo));al=[]
   def aw(b,d):a=y[b][:];r(a,c,d);return a
   if k:
    bw=ao/Q;cm=bt.random()*bw;bb=0.0;j=0
    for dp in B(Q):
     cj=cm+dp*bw
     while bb+o[j][2]<cj and j+1<J(o):bb+=o[j][2];j+=1
     al+=[aw(o[j][0],o[j][1])]
   else:al=[aw(pi,u)for pi,u,_ in o]
   y=al
  if bd:continue
  for mode in bl:
   bj=a9(f"{ss_}|c{si}|m{mode}");X=bj.getrandbits;Y=bj.randrange;a2=bq[mode];a2[3]+=1;ai=0;bn=J(az)if mode==1 else J(b0)if mode==5 else 64
   for f in y:
    c2=c6(f)
    if not c2:continue
    C,cg,cw=c2
    for ck in B(bn):
     if mode in(1,5):N,s,t,w=(az if mode==1 else b0)[ck]
     else:
      N=br[Y(dq)]|X(32)&dt;t,w=(Z[10],Z[11])if mode==3 else bx[Y(J(bx))]if mode<4 else bz[Y(J(bz))]
      if mode in(2,6):
       b4=X(11);P,_,dn,_=d1;ds=X(19)
       for b9 in B(19):P^=dn[b9]if ds>>b9&1 else 0
       s=(bf|(b4&63)<<3|b4>>6<<13)-P&A
      else:s=bs[Y(dr)]|X(32)&c3
     bp=c7(C,cg,cw,N,s,t,w)
     if not bp:continue
     cn,co,cp,cq,cr,cs,b3,ab,dh,di,c1=bp;aj=T(f,8,24)+[cn,cp,cr]+[0]*12;ak=T(f,12,24)+[co,cq,cs]+[0]*12;aj[8:12]=N,s,t,w;ak[8:12]=N+ae&A,s+af&A,t+aq&A,w+a4&A;a3=[c1+G(ab)+F(ab,b3,C[0])&A,ab,b3,C[0],C[1]+c1&A,di,dh,C[4]];am=a3[:]
     for g in B(27,39):
      for I in aj,ak:I[g]=S(I[g-2])+I[g-7]+M(I[g-15])+I[g-16]&A
      a3=b8(a3,K[g],aj[g]);am=b8(am,K[g],ak[g])
     if a3==am:ai+=1;x=f[:];by(x,N,s,t,w);a2[1]+=not b5(T(x,16,4)[::-1]+T(x,19,4)[::-1],T(x,8,16))
   a2[0]+=ai;a2[2]+=ai/(J(y)*bn)*2.0**bi
 return bq
def _(b,a):return b[a if 0<=a<ab else 0]
def h(b,a,c):
 if 0<=a<ab:b[a]=c&a8
def al(e,c,b,a,d):return _(e,c+(b>>8-a))>>((b&(1<<8-a)-1)<<a)&d
def am(d,g,b,i,a,c):f=g+(b>>8-a);e=(b&(1<<8-a)-1)<<a;h(d,f,_(d,f)&~(c<<e)|(i&c)<<e)
def o(c,a,b):return al(c,a,b,4,f)
def u(c,a,b,d):am(c,a,b,d,4,f)
def O(c,a,b):return al(c,a,b,5,A)
def W(c,a,b,d):am(c,a,b,d,5,A)
def b9(c,a,b):return al(c,a,b,6,Y)
def bs(c,a,b,d):am(c,a,b,d,6,Y)
def an(c,a,b):return al(c,a,b,7,bv)
def ba(c,a,b,d):am(c,a,b,d,7,bv)
def T(b,a,c):return[O(b,a,i)for i in B(c)]
def Z(b,a,c=0):return O(b,a,c),O(b,a,c+1),O(b,a,c+2),O(b,a,c+3)
def _comp39_sram(l,m,t,c,u):
 o,x,b,q,o,o=e(l)
 for a in B(16):q(c,a,b(t,a))
 for a in B(16,39):q(c,a,b(c,a-16)+M(b(c,a-15))+b(c,a-7)+S(b(c,a-2))&A)
 d,g,h,n=Z(l,m);f,i,j,k=Z(l,m,4)
 for r in B(39):s=k+D(f)+E(f,i,j)+K[r]+b(c,r)&A;v=G(d)+F(d,g,h)&A;k,j,i,f,n,h,g,d=j,i,f,n+s&A,h,g,d,s+v&A
 p=0;a=0
 for w in d,g,h,n,f,i,j,k:p|=(w+b(m,a)&A)<<(a<<5);a+=1
 x(u,p)
def bj(m,n,o,q,d,c,i,p):
 h,h,b,g,h,h=e(m)
 for f in B(4):g(d,i+f,b(n,f));g(c,i+f,b(o,f))
 a=i+3
 while a>=4:l=b(d,a-1);j=b(c,a)-b(d,a)+G(l)+F(l,b(d,a-2),b(d,a-3))&A;g(d,a-4,j);k=b(c,a-1);g(c,a-4,b(c,a)-j-D(k)-E(k,b(c,a-2),b(c,a-3))-K[a-4+p]-b(q,a-4)&A);a-=1
av=2,9,15,3,10,16;aw=13,26,19,14,27,20;c4=7,7,7,6,6,6;cm=256,1536,1536,32,128,16
def bb(a):
 b=0
 while a>>32:b+=32;a>>=32
 return b+aj(a)
def cj(c):
 b=0
 for a in 16,8,4,2,1:
  if c>>a:b+=a;c>>=a
 return b
def i(f):e=_(f,31);b=e&Y;c=e>>64&Y;d=e>>128&Y;a=e>>192&Y;g=b+a&Y;j=c<<17&Y;d^=b;a^=c;c^=d;b^=a;d^=j;a=(a<<45|a>>19)&Y;h(f,31,b|c<<64|d<<128|a<<192);return g>>32&A
def e(c):return lambda w:_(c,w),lambda a,v:h(c,a,v),lambda b,i:O(c,b,i),lambda b,i,v:W(c,b,i,v),lambda b,i:b9(c,b,i),lambda b,i,v:bs(c,b,i,v)
def bk(n,a,g,j,d,f,o):c=lambda b,i:O(n,b,i);h=c(0,a-4);p=c(2,a-4);e=c(4,a-4);m=c(6,a-4);k=h+p+D(j)+E(j,c(2,a-2),c(2,a-3))&A;l=e+m+D(f)+E(f,c(6,a-2),c(6,a-3))&A;return-h+G(g)+F(g,c(0,a-2),c(0,a-3))&A,k,l-k+o&A,-e+G(d)+F(d,c(4,a-2),c(4,a-3))&A
def ax(d,a):c=lambda b,i:O(d,b,i);return S(c(12,a-2))-S(c(8,a-2))+(c(12,a-7)-c(8,a-7))+R[a-16]+(M(c(12,a-15))-M(c(8,a-15)))&A
def ay(d,e):c=lambda b,i:O(d,b,i);a=e-12;g=ax(d,e);h,k,f,j=bk(d,a,c(0,a-1),c(2,a-1),c(4,a-1),c(6,a-1),g);return h,k+K[e]&A,f,f+j-h&A,g,j
def r(g,d,e):c=lambda b,i,v:W(g,b,i,v);j,l,m,o,n,k=ay(g,d);a=d-12;c(2,a,e);h=e-l&A;c(8,d,h);c(0,a,e+j&A);f=e+m&A;c(6,a,f);c(12,d,h+n&A);c(4,a,f+k&A)
def c5(b,c,d,e,a,f):return f-c-D(a)-E(a,e,d)-K[11]&A,a-b&A
def bu(a):
 b=0
 while a:a&=a-1;b+=1
 return b
def c6(e):a=lambda b,i:O(e,b,i);c=*Z(e,0,8)[::-1],*Z(e,2,8)[::-1];d=*Z(e,4,8)[::-1],*Z(e,6,8)[::-1];f=S(a(8,22))+a(8,17)&A;g=S(a(12,22))+a(12,17)&A;m=S(a(8,23))+a(8,18)&A;n=S(a(12,23))+a(12,18)&A;k=c[7]+D(c[4])+E(c[4],c[5],c[6])+K[24]&A;l=d[7]+D(d[4])+E(d[4],d[5],d[6])+K[24]&A;h=G(c[0])+F(c[0],c[1],c[2])&A;j=G(d[0])+F(d[0],d[1],d[2])&A;return 0 if(l+g+j+bm+ae-k-f-h&A)else(c,d,(f,g,m,n,a(8,19),a(12,19),k,l,h,j))
def by(a,f,g,c,d):
 for e,h in U((f,g,c,d)):W(a,8,8+e,h)
 for b in B(23,15,-1):W(a,8,b-16,O(a,8,b)-S(O(a,8,b-2))-O(a,8,b-7)-M(O(a,8,b-15))&A)
 bj(a,0,2,8,16,19,16,0)
def c7(Y,Z,w,r,f,d,k):
 y,B,H,J,m,p,N,x=Y;z,C,I,L,n,q,O,x=Z;P,Q,R,T,U,V,_,a0,W,X=w;i=P+M(f)+r&A;j=Q+M(f+af&A)+(r+ae&A)&A;a=_+i&A;c=a0+j&A;b=a+W&A
 if b!=c+X&A:return 0
 e=J+a&A;g=L+c&A;s=R+M(d)+f&A;t=T+M(d+aq&A)+(f+af&A)&A;a=N+D(e)+E(e,m,p)+K[25]+s&A;c=O+D(g)+E(g,n,q)+K[25]+t&A;l=a+G(b)+F(b,y,B)&A
 if l!=c+G(b)+F(b,z,C)&A:return 0
 h=H+a&A;o=I+c&A;u=S(i)+U+M(k)+d&A;v=S(j)+V+M(k+a4&A)+(d+aq&A)&A;a=p+D(h)+E(h,e,m)+K[26]+u&A
 if a!=q+D(o)+E(o,g,n)+K[26]+v&A:return 0
 return i,j,s,t,u,v,b,l,e,h,a
def bt(f,w,x,o,m,p,n):
 l,l,c,q,l,l=e(f);bj(f,0,2,w,o,m,4,12);bj(f,4,6,x,p,n,4,12);i,g,s,y=Z(f,m);j,h,u,z=Z(f,n)
 if(i>>30&1)or j!=i^a0 or h!=g-D(i)+D(j)+R[9]&A or bu(g^h)!=8:return-1,0
 v=u-s-(D(h)-D(g))-R[10]&A;k=(g^h)&A;d=0
 while 1:
  if E(h,j,d)-E(g,i,d)&A==v:
   for b,t in(o,m),(p,n):
    for a in B(3,-1,-1):q(b,a+4,c(b,a))
    for a in B(3,-1,-1):r=c(b,a+3);q(b,a,c(t,a)-c(b,a+4)+G(r)+F(r,c(b,a+2),c(b,a+1))&A)
   return d,k
  d=d-k&k
  if not d:return-1,0
def c8(d):
 c,c,b,f,c,c=e(d)
 for a in B(16):
  if a<8:f(8,a,0);f(12,a,0)
  else:f(12,a,b(8,a)+R[a]&A)
 if l(b(8,12),R[12])!=-a4&A:return 0
 for a in B(4):f(10,a,b(8,12+a));f(14,a,b(12,12+a))
 s,c=bt(d,10,14,16,18,20,22)
 if s<0:return 0
 g,m=b(16,4),b(20,4);o,p,h,q=Z(d,18);t,u,i,v=Z(d,22)
 if b(16,6)!=b(20,6)or b(16,7)!=b(20,7)or(g>>30&1)or m!=g^a0 or v-q&A!=D(i)-D(h)+E(i,u,t)-E(h,p,o)+R[11]&A:return 0
 for j in B(4):
  if b(16,j)!=b(20,j):return 0
 r(d,16,b(C+1,6));r(d,17,b(C+1,7))
 if b(4,4)-b(0,4)&A!=be or b(6,4)-b(2,4)&A!=256 or b(4,5)!=b(0,5)or b(6,5)-b(2,5)&A!=c0:return 0
 c,c,n,k,c,c=ay(d,18);return 1 if n==0 and k==3<<30 else 0
def j(b):a=ao[b+10];c=a&n;return c,(a^ao[b])>>1&c,a
def a3(h,j):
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
def cn(D,E,q,s,n,K,I,e):
 F,L,N=j(q)if e==3 else j(n)if n>=0 else(1<<28|256,ao[46],0)if n==-2 else(0,0,0);G,M,O=j(s)if e==3 else(0,0,0);k=1;C=0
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
def ck(a,c,q,f,r):
 l=f&n;s=(f^q)>>1&l;j=G(f);m=j&n;t=(j^r)>>1&m
 for b in B(32):a[c+b]=0
 def k(b,h):
  while b:
   d=cj(b);e=a[c+d]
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
def bc(a,b):
 d=a[b+32];e=a[b+33];f=i(a)
 for c in B(e):
  if f>>c&1:d^=a[b+34+c]
 return d
def stage0_core_sram(o,al,ak=1<<36,ae=1<<60):
 w=a5=aa=L=0;h(o,31,al&a8|1);s,s,s,H,s,s=e(o);g=ao
 def p(a):
  nonlocal w,L
  if L or w+a>ae:L=1;return 1
  w+=a;return 0
 def k(g,a,b,c,d,h,e=1,f=1):return-1 if p(8192)else cn(g,a,b,c,d,h,i(o)if f else 0,e)
 m=lambda f,x,d:f(x^d)-f(x)&A;Q=lambda a,b,c,x,y,z:F(a^x,b^y,c^z)-F(a,b,c)&A;J=lambda a,b,c,d:a-G(b)-F(b,c,d)&A;V=lambda t,a,b,c,d,r:t-D(a)-E(a,b,c)-K[r]-d&A
 if p(P):return 0,0,w
 for X in 1,2,4:
  if p(32768):return 0,0,w
  ck(o,200+(X<<6),g[4+X],g[14+X],g[40+X])
 ai,an,Z=j(28);aj,ap,s=j(29);ag,am,O=j(0);ah,ab,M=j(1);s,ad,S=j(25);s,ac,Y=j(24)
 def aq(j,r,K,_,u):
  W,X,a0=j^g[14],r^g[15],u^Z;F=J(_,K,r,j);a2=g[52]-m(D,u,Z)&A
  def a1():
   _=a^Y;ab=J(d,h,c,e);a9,u,U,W=g[30:34]
   for L in B(q):
    j=k(b,t,a,_,23,w)
    if j<0:break
    P=j-ab&A
    if Q(c,e,P,M,O,0)!=v:continue
    Z=j^W;a8=g[57]-m(D,j,W)&A
    if not a3(W|U|u,a8):continue
    aa=J(h,c,e,P)
    for L in B(32):
     r=k(a,_,j,Z,22,T)
     if r<0:break
     if(r-aa^P)>>30&1:continue
     S=r^U;a7=g[58]-m(D,r,U)&A
     if k(r,S,21,20,0,a7,3,0)<0:continue
     for L in B(256):
      s=k(j,Z,r,S,21,a8)
      if s<0:break
      a0=s^u;a6=g[59]-m(D,s,u)&A
      if not a3(u,a6-((s>>30&1)<<30)&A):continue
      ac=V(x,j,r,s,0,12)
      for L in B(q):
       G=k(r,S,s,a0,20,a7)
       if G<0:break
       if m(D,G,a9)!=g[60]:continue
       K=a5=0
       while 1:
        if p(64):return 0
        if E(a0,G^a9,K)-E(s,G,K)&A==a6:a5=1;break
        K=K-u&u
        if not K:break
       if not a5:continue
       X=ac-G&A
       if l(X,R[12])!=-a4&A:continue
       if p(I):return 0
       for N,a2,ad in(0,a,X),(1,b,V(y,a,j,r,s,13)),(2,f,V(z,b,a,j,r,14)),(3,n,V(F,f,b,a,j,15)):H(2,N,a2);H(6,N,a2+g[24+N]&A);H(8,12+N,ad)
       for L in B(4096):
        if p(18432):return 0
        H(C+1,7,i(o)&(~aj&A)|ap)
        if c8(o):return 1
   return 0
  for s in B(4096):
   d=k(r,X,j,W,-1,g[50],0)
   if d<0:break
   n=d+F&A
   if n&(1<<28|256|S)!=g[45]:continue
   N=n^g[37];U=g[53]-m(D,n,g[37])&A
   if not a3(g[37]|S,U):continue
   z=J(K,r,j,d)
   for s in B(512):
    f=k(ad,ad^S,ac,ac^Y,-2,g[54],2)
    if f<0:break
    h=f-z&A
    if E(a0,N,f)-E(u,n,f)&A!=a2 or Q(j,d,h,g[14],0,0)!=g[51]or Q(d,h,ab,0,0,M)!=g[61]:continue
    y=J(r,j,d,h)
    for s in B(I):
     b=k(n,N,f,f,25,U)
     if b<0:break
     c=b-y&A
     if c&ah!=ab:continue
     v=g[62]-m(G,c,M)&A
     if not a3(M|O,v):continue
     t=b^S;w=g[55]-m(D,b,S)&A
     if k(b,t,24,23,0,w,3,0)<0:continue
     x=J(j,d,h,c)
     for s in B(P):
      a=k(b,t,24,23,0,w,3)
      if a<0:break
      e=a-x&A
      if e&ag!=am or m(G,e,O)!=g[63]or Q(h,c,e,0,M,O)!=g[64]:continue
      if p(P):return 0
      T=g[56]-m(D,a,Y)&A
      if not a3(Y|g[33]|g[32],T)or k(c,c^M,e,e^O,-1,v,0,0)<0:continue
      if a1():return 1
      if L:return 0
  return 0
 while aa<ak and not L:
  aa+=1
  if p(512):break
  v=bc(o,264);_=v^g[15];u=bc(o,328);a0=u^g[16];a1=lambda ix,tg,r=1:k(u,a0,v,_,ix,tg,0,r)
  if a1(7,g[48],0)<0 or a1(4,g[49],0)<0:continue
  af=~(u^v|a0^_)&A
  def a7(e,g,c,j,d):
   f=af&(~(c&n)&A)
   for h in B(16):
    b=a1(e,g)
    if b<0:return-1
    for h in B(32):
     if p(256):return-1
     a=b^i(o)&f
     if m(G,a,c)==j and d(a)>=0:return a
   return-1
  N=a7(7,g[48],g[17],g[43],lambda x:k(x,x^g[17],u,a0,8,g[47],0,0))
  if N<0:continue
  T=a7(4,g[49],g[14],g[40],lambda x:k(v,_,x,x^g[14],-1,g[50],0,0))
  if T<0:continue
  for s in B(512):
   if p(P):break
   a9=bc(o,456)
   if Q(a9,N,u,g[18],g[17],g[16])!=g[47]:continue
   W=T+J(a9,N,u,v)&A
   if W&ai==an and a3(Z|g[37],g[52]-m(D,W,Z)&A):break
  else:continue
  if L:continue
  a5=1
  for a2,a6 in U((T,v,u,N)):H(0,a2,a6);H(4,a2,a6+g[4+a2]&A)
  H(C+1,6,W)
  if aq(T,v,u,N,W):return 1,a5,w
 return 0,a5,w
def stage0a_sram(c,b9,b2=1<<50,aq=1<<75,at=1<<78):
 u=p=w=W=0;h(c,31,b9&a8|1);o,o,b,g,o,o=e(c)
 def k(a):
  nonlocal p,w
  if w or p+a>at:w=1;return 1
  p+=a;return 0
 if k(512):return 0,0,p
 az,ae=b(C,12),b(C,13);bb,ag=b(C,8),b(C,9);av,ba=c5(b(C,6),b(C,7),*Z(c,C,8))
 while W<b2 and not w:
  if W&63==0:
   for a5 in 0,1:
    n=0
    while n<16 and not k(512):
     q=i(c)
     if b6(q)if a5==0 else br(q):g(36+(a5<<1),n,q);n+=1
   n=0
   while n<16 and not k(512):
    L=i(c)&(ae^A)|az&ae;ai=av-L&A
    if s(ai):
     au=ba-D(ag)-E(ag,bb,L)-K[10]&A
     while not k(512):
      ah=au-(i(c)&(1<<30^A)|L&1<<30)&A
      if ak(ah):g(40,n,ah);g(42,n,ai);n+=1;break
   if k(P):break
   for d in B(4):l=b(36+(d<<1),0);g(8,8+d,l);g(12,8+d,l+R[8+d]&A);g(12,12+d,b(8,12+d)+R[12+d]&A)
   r(c,16,b(C+1,6));r(c,17,b(C+1,7))
  a=0;H=1
  while a>=0 and not w:
   if H:
    if k(4096):break
    j=18+a;f=j-12;ac=a+a+a;N,O,b0=a6[ac:ac+3];Q,o,y,X,an,o=ay(c,j);z,J=v(y,b0);a4=ax(c,j+1)if a<5 else 0;T=z>=0 and not(J^O)&z&N and(a==0 or not(an or X or a4 or j<22 and b(12,j-5)-b(8,j-5)+R[j-14]+M(b(12,j-13))-M(b(8,j-13))&A))
    if T and a==0:
     ad,b4=v(X,a0)
     if ad<0:T=0
     else:aw,a2=b(2,5),b(0,5);a7=N|524320|z;a9=O|aw&524320|J;g(30,0,0x45010400|ad);g(30,1,a0|b4|a2&0x45010000|(a2>>21&1)<<10)
    else:a7,a9=N|z,O|J
    if not T:a-=1;H=0;continue
    ao=b(4,f-3)+b(6,f-3)-b(0,f-3)-b(2,f-3)+a4&A if a<5 else 0;ap=b(0,f-3)-b(4,f-3)&A if a<5 else 0
    for d,x in U((cm[a],~a7&A,a9,Q,y,ao,ap,X)):g(24+a,d,x)
    H=0
   l=24+a
   if k(64):break
   af=b(l,0)
   if af<=0:a-=1;continue
   if k(4096):break
   g(l,0,af-1);j=18+a;f=j-12;t=i(c)&b(l,1)|b(l,2);Q,y=b(l,3),b(l,4)
   if a<5:
    m=t+Q&A
    if a==0 and(m&b(30,0)!=b(30,1)or(m>>7^m>>19)&1!=1 or(m>>9^m>>18)&1!=1):continue
    x=t+y&A;V=m+b(l,7)&A
    if b(l,5)+D(x)+E(x,b(6,f-1),b(6,f-2))-D(t)-E(t,b(2,f-1),b(2,f-2))+(G(V)-G(m)if a==0 else 0)+F(V,b(4,f-1),b(4,f-2))-F(m,b(0,f-1),b(0,f-2))+b(l,6)&A:continue
    b3,o,a3,b5=bk(c,f+1,m,t,V,x,ax(c,19)if a==0 else 0);S=a+a+a+3;b1,o=v(a3+b5-b3&A,0);ab,bc=v(a3,a6[S+2])
    if b1<0 or ab<0 or(bc^a6[S+1])&ab&a6[S]:continue
   if k(I):break
   r(c,j,t)
   if a<5:a+=1;H=1;continue
   if k(P):break
   am=c6(c)
   if not am:continue
   b7,b8,ar=am
   for bd in B(128):
    if k(I):break
    q=i(c);aa=q&15;aj,al,Y,a1=b(36,q>>4&15),b(38,q>>8&15),b(40,aa),b(42,aa)
    if not c7(b7,b8,ar,aj,al,Y,a1):continue
    if u+2>aq or k(8192):return 0,u,p
    by(c,aj,al,Y,a1)
    for d in B(4):g(C+12,d,b(16,3-d));g(C+12,4+d,b(19,3-d))
    for d in B(16):g(12,d,b(8,d)+R[d]&A)
    _comp39_sram(c,C+12,8,C+5,C+10);_comp39_sram(c,C+12,12,C+5,C+11);u+=2
    if _(c,C+10)==_(c,C+11):return 1,u,p
  W+=1
 return 0,u,p
def c9(e,d):
 c=0
 for b in B(32):a=d&b9(e,0,b)>>32;a^=a>>16;a^=a>>8;a^=a>>4;a^=a>>2;a^=a>>1;c|=(a&1)<<b
 return c
def advice_b8b_sram(s,L=1<<24):
 f=0;K,K,b,d,m,t=e(s)
 def n(a):
  nonlocal f
  if f+a>L:return 1
  f+=a;return 0
 if n(32768):return 0,0,f
 for a in B(32):
  k=1<<32+a
  for c in B(32):k|=(M(1<<c)>>a&1)<<c
  t(0,a,k)
 for h in B(32):
  if n(P):return 0,0,f
  for w in B(h,32):
   if m(0,w)>>h&1:break
  i=m(0,w);t(0,w,m(0,h));t(0,h,i)
  for a in B(32):
   if a!=h and m(0,a)>>h&1:t(0,a,m(0,a)^i)
 D=c9(s,1028);v=0
 for l in B(32):
  if 142874118>>l&1:continue
  if n(I):return 0,0,f
  z=1<<l|(4 if l==19 else I if l==31 else 2 if l==29 else 0);d(8,v,z);d(11,v,c9(s,z));v+=1
 if n(q):return 0,0,f
 for a in B(5):
  k=((1028^D)>>a&1)<<24
  for c in B(24):k|=((b(8,c)^b(11,c))>>a&1)<<c
  d(14,a,k)
 C=a=0
 for c in B(24):
  if a>=5:break
  r=-1
  for g in B(a,5):
   if b(14,g)>>c&1:r=g;break
  if r<0:continue
  i=b(14,r);d(14,r,b(14,a));d(14,a,i)
  for g in B(5):
   if g!=a and b(14,g)>>c&1:d(14,g,b(14,g)^i)
  d(15,a,c);C|=1<<c;a+=1
 x,E=1028,D
 for j in B(5):
  p=b(15,j)
  if b(14,j)>>24&1:x^=b(8,p);E^=b(11,p)
 u=0
 for c in B(24):
  if C>>c&1:continue
  y,F=b(8,c),b(11,c)
  for j in B(5):
   if b(14,j)>>c&1:p=b(15,j);y^=b(8,p);F^=b(11,p)
  d(16,u,y);d(19,u,F);u+=1
 for o in B(19):
  if n(I):return 0,0,f
  G,J=b(16,o),b(19,o)
  for A in B(o):G^=b(16,A);J^=b(19,A)
  d(H+18,o,G);d(H+21,o,J)
 return x,E,f
def ca(g,c,h,a,y,D,A,x,C):
 o,s,l,i,n,d=h&1,h>>1&1,h>>2&1,g-1,0,0;b=lambda z:z>>c&1;p=lambda j:c4[j]>>g&1
 for j in B(6):
  if p(j)and av[j]<c<=aw[j]:n|=(h>>3+d&1)<<j;d+=1
 u,w,r,t=b(y),b(D),b(A),b(x);q=w^a^o;k=r|a if b(N[0])else r&a;m=t if b(Q[0])else q
 if not 1^k^m^s^b(C):return-1
 e=u^a^l
 for j in B(6):
  if p(j)and aw[j]==c:
   f=n>>j&1
   if e!=(1^f if j<2 else f if j==2 else f^i if j<5 else 1^f^i):return-1
 if c==30 and(e!=(0 if g else 1)or q!=t)or c==31 and g and e!=(1 if i else 0):return-1
 v=a&o|(a|o)&w|((1^k)&m|(1^k^m)&s)<<1|(a&l|(a|l)&(1^u))<<2;d=0
 for j in B(6):
  if p(j)and av[j]<c+1<=aw[j]:v|=(e if av[j]==c else n>>j&1)<<3+d;d+=1
 return v
def advice_k4dp_sram(a,al=16,ak=2048,am=256,ad=1<<40):
 z=h=c=0;aq,aa,ab,ab,n,q=e(a);an=S(a2[3])
 def b(a):
  nonlocal z,c
  if c or z+a>ad:c=1;return 1
  z+=a;return 0
 for a1 in B(al):
  if c:break
  a3=9246132+(ac[a1]<<5)
  for ap in B(12288):
   if b(12):break
   aa(ap,0)
  for af in B(ak):
   if b(512):break
   r=O(a,g,af);a9=s(bo-r&A)
   if not a9:continue
   J=r+a7&A;U=ag-F(N[1],N[0],r)&A;K=-(U-(b3-E(Q[1],Q[0],J)))-an&A;ah=K&X;w=0
   while w<24 and n(H+12,w)!=ah:w+=1
   if w>23:continue
   for R in B(3):
    if b(512):break
    t,M=12288,12416
    def V(c):
     b=3
     for a in B(6):
      if(c4[a]>>R&1)and av[a]<c<=aw[a]:b+=1
     return 1<<b
    for l in B(V(32)):q(t,l,1)
    for j in B(31,10,-1):
     for l in B(V(j)):
      if b(I):break
      Z=0
      for G in 0,1:
       x=ca(R,j,l,G,K,U,r,J,a3)
       if x>=0:Z+=n(t,x)
      q(M,l,Z)
     if c:break
     t,M=M,t
    q(12544,0,0);y=1
    while y and not b(I):
     y-=1;T=n(12544,y);_,l,j=T>>16,T>>4&k,T&15
     if j==11:
      i=n(t,l)
      if i:v=(w<<11)+_;q(0,v,n(0,v)+((i<<6)+(i<<5)+(i<<2)if a9==1 else(i<<5)+(i<<4)+(i<<2)))
     else:
      for G in 0,1:
       x=ca(R,j,l,G,K,U,r,J,a3)
       if x>=0:q(12544,y,(_|G<<j)<<16|x<<4|j+1);y+=1
  if c:break
  C=h
  for ae in B(3):
   if h>=25 or b(256):break
   a0=0;d=m+(h<<4)
   for ao in B(16):aa(d+ao,a8)
   for aj in B(am):
    L,D=0,-1
    for v in B(49152):
     if b(32):break
     a6=n(0,v)
     if a6>L:L,D=a6,v
    if c or D<0 or b(128):break
    q(0,D,0);a0+=L;u(a,d,aj,D)
   if c or ae and a0<2200000000:break
   h+=1
  if not(c or b(128)):
   W(a,H+24,a1,h-C<<5|C);d=m+(C<<4);Y=lambda v_:(P,0)if v_==f else(-n(H+12,v_>>11)&X,v_&X)
   for a4 in B(1,h-C<<8):
    if b(128):break
    a5=o(a,d,a4);ai=Y(a5);p=a4
    while p and Y(o(a,d,p-1))>ai:
     if b(128):break
     u(a,d,p,o(a,d,p-1));p-=1
    u(a,d,p,a5)
 return h,z
def a(b):
 c=1<<(b+7&31)|1<<(b+18&31)
 if b<29:c|=1<<b+3
 return c
def bl(s,b,h,j,p,k,G,l,P,t,Q=0):
 H,U,S,n,m,J=e(s);c=(1<<h)-1;d=0
 def g(a):
  nonlocal t,d
  if d or t+a>P:d=1;return 1
  t+=a;return 0
 def K(i,e):
  nonlocal b,l;g,f=bb(i),bb(e);n(G,l,g<<4|f<<14);l+=1;J(k,b,m(k,g)^m(k,f));d=i|e;o=1<<b
  for a in B(h):
   if c>>a&1 and H(j+a)&d==d:U(j+a,H(j+a)^d|o)
  b+=1
 for a in B(h):
  if g(4096):break
  q=m(p,a)
  if not q:c&=~(1<<a);continue
  for L in B(b):
   if m(k,L)==q:n(p+16,a,L);c&=~(1<<a);break
 while c and not d:
  i=0
  for a in B(h):
   if not c>>a&1:continue
   if g(I):break
   v=H(j+a)
   if not v:c&=~(1<<a);continue
   f=v&-v;o=v^f
   if not o:n(p+16,a,bb(f));c&=~(1<<a);i=1
   elif not o^o&-o:n(p+16,a,b);c&=~(1<<a);K(f,o&-o);i=1
  if i or d:continue
  if Q:
   for a in B(h):
    if not c>>a&1:continue
    q=m(p,a)
    for y in B(b):
     if g(4096):break
     M=m(k,y)
     if not M:continue
     R=q^M
     for D in B(y+1,b):
      if m(k,D)==R:n(G,l,y<<4|D<<14);l+=1;J(k,b,q);n(p+16,a,b);c&=~(1<<a);b+=1;i=1;break
     if i or d:break
    if i or d:break
   if i or d:continue
  if g(512):break
  O=0
  for a in B(h):
   if c>>a&1:O|=s[j+a]
  A=E=0;F=1;r=O
  while r and not g(512):
   f=r&-r;r^=f;u=0
   for a in B(h):
    if c>>a&1 and s[j+a]&f:u|=1<<a
   if A and not u&u-1:continue
   x=r
   while x and not g(I):
    z=x&-x;x^=z;C=0;w=u
    while w:
     N=w&-w;w^=N
     if s[j+bb(N)]&z:C+=1
    if C>A:A,E,F=C,f,z
  if not g(I):K(E,F)
 return b,l,t,0 if d else 1
def d3(a,V,Z,T,p):
 Q=lambda b,i,v:W(a,b,i,v);g=23;K=l=0;h=0xFBD64DB4B2015106;e=2200;n=2300;f=2330;F=2400
 def w(a):
  nonlocal p,l
  if l or p+a>T:l=1;return 1
  p+=a;return 0
 def R(b):a[I+((b&b1)>>8)]|=1<<(b&255)
 def y(b,d):
  if a[I+((b&b1)>>8)]>>(b&255)&1:
   for c in B(d):
    if a[e+c]==b:return c
  return-1
 def J(f,d):
  for b in B(d):
   c=y(f^a[e+b],d)
   if c>b:return b,c
  return-1,-1
 for _ in B(I,1088):
  if w(12):break
  a[_]=0
 if not w(P):
  for i in B(23):v=1<<i;a[e+i]=v;R(v)
  for c in B(24):S=cc[c];a[n+c]=a[500+c]=S;a[f+c]=bu(S)-1
 while not l:
  O=0;x=-1
  for c in B(24):
   d=a[f+c]
   if d:O+=1
   if d==1 and x<0:x=c
  if not O:return K,p,1
  if w(q):break
  if x>=0:D,E=J(a[n+x],g)
  else:
   u=-1;G=-1000000;j=0
   for i in B(g):
    U=a[e+i];X=1<<i
    for z in B(i+1,g):
     if w(32768):break
     H=U^a[e+z]
     if y(H,g)>=0:continue
     m=X|1<<z;t=C=0
     for c in B(24):
      d=a[f+c]
      if d and(a[500+c]&m==m or(d==2 and y(a[n+c]^H,g)>=0)or d==3 and J(a[n+c]^H,g)[0]>=0):t+=1;C+=(d<<1)-1
     if t>u or t==u and C>G:u,G,j=t,C,1;a[F]=i<<8|z
     elif t==u and C==G and j<256:a[F+j]=i<<8|z;j+=1
    if l:break
   if l:break
   h^=h<<13&Y;h^=h>>7;h^=h<<17&Y;k=j;L=h
   while k<=h>>1:k<<=1
   while k>=j:
    if L>=k:L-=k
    k>>=1
   N=a[F+L];D,E=N>>8,N&255
  s=a[e+D]^a[e+E];r=g;g+=1;a[e+r]=s;R(s);Q(V,K,D<<4|E<<14);K+=1;m=1<<D|1<<E;A=1<<r
  for c in B(24):
   d=a[f+c]
   if not d:continue
   M=a[n+c]
   if M==s:a[f+c]=0;Q(Z,c,r);a[500+c]=A
   elif a[500+c]&m==m:a[500+c]=a[500+c]^m|A;a[f+c]=d-1
   elif d==2:
    o=y(M^s,r)
    if o>=0:a[500+c]=A|1<<o;a[f+c]=1
   elif d==3:
    o,b=J(M^s,r)
    if o>=0:a[500+c]=A|1<<o|1<<b;a[f+c]=2
 return 0,p,0
def advice_slp_sram(C,D=1<<55):
 c=u=r=i=a8=a9=z=0;az,a1,g,m,p,k=e(C)
 def n(a):
  nonlocal c,z
  if z or c+a>D:z=1;return 1
  c+=a;return 0
 def Q(b,e,d):
  for a in B(u):
   c=g(0,a)
   if b>>cj(c)&1:b^=c;e^=p(4,a);d^=r>>a&1
  return b,e,d
 def t(b,d,c):
  nonlocal u,r;b,d,c=Q(b,d,c)
  if b:
   a=u
   while a and g(0,a-1)<b:m(0,a,g(0,a-1));k(4,a,p(4,a-1));r=r&~(1<<a)|(r>>a-1&1)<<a;a-=1
   m(0,a,b);k(4,a,d);r=r&~(1<<a)|c<<a;u+=1
 if n(256):return 0,0,0,c
 for bg in B(16):a1(bg,0)
 if not n(32768):
  for b in 9,12,18,23,27:t(a(b),0,0)
  t(a(2)^a(19),0,1);t(a(10)^a(31),0,1);t(a(1)^a(29),0,0)
  for b7,bd in U((26,28,30,31)):t(1<<bd,1<<26+b7,0)
 G,a5,a6,N,aa,b0=63|1<<26,0,0,30,0,142873088
 if not n(I):
  for b in B(30):k(12,b,1<<25 if b==26 else 0)
 F=1
 while F and u<32 and not z:
  F=0
  for b in B(30):
   if u>=32 or n(8192):break
   ai=a(b)^1<<b;O=0 if b<5 else 1<<b-5
   if not G>>b&1:
    A,b6,b5=Q(ai,0,0)
    if not A:k(12,b,b6^O);a5=a5&~(1<<b)|b5<<b;G|=1<<b;a6|=1<<b;F=1
   if G>>b&1:
    J,E=p(12,b),a5>>b&1
    if not a6>>b&1:t(ai,O^J,E);a6|=1<<b;F=1
    if b<29 and not G>>b+1&1:
     if b0>>b&1:al,aw,ax,ab=2|N<<2|E<<9,J,0,1
     else:
      A,ak,aj=Q(1<<b,0,0)
      if A:
       A,b4,b3=Q(a(b),0,0)
       if not A:ak,aj=b4^O^J,b3^E
      ab=0 if A else 1
      if ab:ay=not J|E;al,aw,ax=(1 if ay else 3)|N<<2|aj<<9|E<<10,ak,0 if ay else J
     if ab:
      for b8,be in U((al,O,aw,ax)):k(20+aa,b8,be)
      aa+=1;k(12,b+1,1<<N);N+=1;G|=1<<b+1;F=1
 j=30
 if not n(I):
  for b in B(30):k(48,b,1<<b)
 def aq(a):
  b=a&w
  for c in B(30,N):
   if a>>c&1:b|=1<<g(36,c)
  return b
 def K(b,a=0):nonlocal j,i;m(200,i,b);k(48,j,a);i+=1;j+=1;return j-1
 for Y in B(aa):
  if n(I):break
  R,ap,ar,bb=p(20+Y,0),p(20+Y,1),p(20+Y,2),p(20+Y,3);an,Z,a4,b1=R&3,R>>2&127,R>>9&1,R>>10&1;x=0
  for a3 in ap,ar,bb:
   if a3:k(180,x,a3);a1(500+x,aq(a3));x+=1
  j,i,c,s=bl(C,j,x,500,180,48,200,i,D,c,1)
  if not s or n(4096):z=1;break
  af,ag=g(196,0),g(196,1)
  if an<3:m(36,Z,K(an|a4<<3|af<<4|ag<<14,1<<Z))
  else:
   bf=g(196,2);bh=K(1|a4<<3|af<<4|ag<<14);at=ap^ar;a2=-1
   for am in B(j):
    if p(48,am)==at:a2=am;break
   if a2<0:a2=K(af<<4|ag<<14,at)
   m(36,Z,K(2|bh<<4|K(1|a4<<2|b1<<3|a2<<4|bf<<14)<<14,1<<Z))
 if z:return 0,0,0,c
 au=0
 for l in B(32):
  if n(P):return 0,0,0,c
  az,av,b2=Q(1<<l,0,0);k(180,l,av);a1(500+l,aq(av));au|=b2<<l
 j,i,c,s=bl(C,j,32,500,180,48,200,i,D,c,1)
 if not s or n(P):return 0,0,0,c
 for l in B(32):m(240,l,g(196,l)<<1|au>>l&1)
 a8,c,s=d3(C,260,280,D,c)
 if not s or n(I):return i,a8,a9,c
 for L in B(3):
  V,x,W=((4,16,7),(4,16,7),(5,24,5))[L];a0=1<<V;a7=300+(L<<5);ba=a7+24;T=ah=0
  if n(q):break
  for h in B(W):
   o=0
   for _ in B(x):
    if L==0:ae=ac[_]
    elif L==1:ae=g(H+24,_)
    else:M=-p(H+12,_)&X;ae=M>>1&1|(M>>2&1)<<1|(M>>3&1)<<2|(M>>7&1)<<3|(M>>9&1)<<4
    if ae>>h&1:o|=1<<_
   for bc,b9 in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):o^=(o&b9)<<bc
   if V==5:o^=(o&f)<<16
   o&=(1<<a0)-1;ah|=(o&1)<<h;S=o&~1;m(404,h,S);T|=S
  for d in B(a0-1,0,-1):
   if(T>>d&1)and d&d-1:T|=1<<(d^d&-d)
  y,v=V,0
  for b in B(V):m(408,1<<b,b);k(48,b,1<<b)
  for d in B(1,a0):
   if(T>>d&1)and d&d-1:ao=d&-d;m(a7,v,1|g(408,ao)<<4|g(408,d^ao)<<14);v+=1;m(408,d,y);k(48,y,1<<y);y+=1
  for h in B(W):
   S=g(404,h);ad=0
   for d in B(1,a0):
    if S>>d&1:ad|=1<<g(408,d)
   k(180,h,ad);a1(500+h,ad);m(196,h,f)
  y,v,c,s=bl(C,y,W,500,180,48,a7,v,D,c,0)
  if not s:break
  for h in B(W):m(ba,h,g(196,h)<<1|ah>>h&1)
  m(402,L,v);a9+=v
 return i,a8,a9,c
def stage0b_sram(d,P,O=2,N=4096,j=1<<50):
 if j<256:return 0,0,0,0
 g,g,f,c,g,g=e(d);b=256;k=p=r=0;h(d,31,P&a8|1)
 for J in B(O):
  if b+q>j:break
  for a in B(4):z=f(8,12+a)if J==0 else i(d);c(9,a,z);c(10,a,z+R[12+a]&A)
  if l(f(9,0),R[12])!=-a4&A:b+=256;continue
  b+=12288;m,n=bt(d,9,10,11,13,15,17)
  if m<0:continue
  H,I,v,w=Z(d,11);M,S,y,L=Z(d,13);x=w-G(v)-F(v,I,H)&A;T=L-w-x-D(y)-E(y,S,M)-K[11]&A;o=n^A;Q=0x9E3779B9&o|o&-o;u=t=0
  for g in B(N):
   if b+256>j:return p,r,k,b
   if s(T-((t|m)-x&A)&A):u+=1
   t=(t|n)+Q&o;b+=256
  if b+256>j:break
  b+=256
  if u>k:
   k,p,r=u,m,n
   for a in B(4):c(C,a,f(9,a));c(C,4+a,f(11,a));c(C+1,a,f(13,a))
   c(C+1,4,m);c(C+1,5,n)
 return p,r,k,b
def startup_sram(c,e,d=1000000):
 a=0
 for b in B(16):
  if a+64>d:return a
  h(c,C+b,0);a+=64
 for b in B(6):
  if a+64>d:return a
  h(c,H+12+b,_(e,H+12+b));a+=64
 return a
def stage123_sram(a,av,ba,b5,bc,ah=1<<19,az=1,an=0,ai=0,aw=1<<37):
 bf,a0,ab,be,a4,bd=e(a);v=ak=a6=i=0
 def c(a):
  nonlocal v,i
  if i or v+a>aw:i=1;return 1
  v+=a;return 0
 def a1(a,b):
  for d in B(a,b):
   if c(12):return 1
   a0(d,0)
  return 0
 G,j=av,ba
 if ah and not a1(0,p):
  for T in B(ah):
   if c(512):break
   if T:at=aj(T&-T);G^=ab(b5,at);j^=ab(bc,at)
   K=G-j&A;y=K>>5&b0;l=K>>26&15;a9=y&b1;au=a[a9];h=0
   while h<25 and au>>(h<<3)+(h<<1)+5&31:h+=1
   if h<25:
    ax=K^j^G;bb=ax>>26&1|(j>>26&1)<<1|(j>>28&1)<<2|(j>>30&1)<<3|(j>>31&1)<<4;aq=y>>14^(l<<2)+l;Y=(aq>>5)+(aq&31)
    if Y>=31:Y-=31
    a[a9]=au|(Y+1<<5|bb)<<(h<<3)+(h<<1);O=1<<(y&255);P=y>>8;a[b4|P&k]|=O;a[bq|P+(l<<8|l)&k]|=O;a[cg|P+(l<<7|l)&k]|=O;ak+=1
 if az and not i and not a1(p,m):
  d,a5=p,m
  for M in B(25):
   V,W=2047,0
   for ae in B(256):
    if c(512):break
    _=o(a,a5,ae)
    if _==f:continue
    a8=_&X;n=-a4(H+12,_>>11)&X;ap=a8+n;r=1<<ae
    if n<V:V=n
    if n>W:W=n
    for x in B(11):
     if a8>>x&1:a[d+x]|=r
     if ap>>x&1:a[d+11+x]|=r
    if ap>>11&1:a[d+22]|=r
    for b2,z in U((1,2,3,7,9)):
     if n>>z&1:a[d+23+b2]|=r
    a[d+28]|=r
   if i:break
   a[d+29]=W<<16|V;d+=32;a5+=16
 b9=S(a2[3])
 if ai and not i and not(a1(g,g+256)or c(128)):
  for b in B(12):a0(H+b,0)
  for ao in B(2):
   if ao:
    D=0
    for b in B(192):
     if c(64):break
     aa=o(a,H,b)>>9;u(a,H,b,aa<<9|D);D+=aa+7>>3
    if c(64):break
    for ay in B(6):a0(C+40+ay,0)
   for b8 in B(an,an+ai):
    if c(I):break
    J=ar&t;z=0
    for M in B(32):
     if not t>>M&1:
      if b8>>z&1:J|=1<<M
      z+=1
    L=J-a7&A
    if not s(bo-L&A):continue
    a3=-(ag-F(N[1],N[0],L)-(b3-E(Q[1],Q[0],J)))-b9&A;b6=a3>>30;ad=a3&w;ac=ad>>11;b7=ad&X;Z=0 if ac==bp[0]else 1 if ac==bp[1]else 2
    if Z>1:continue
    q=0
    while q<24 and a4(H+12,q)!=b7:q+=1
    if q>23:continue
    b=(Z<<6)+(Z<<5)+(q<<2)+b6;af=o(a,H,b)
    if not ao:u(a,H,b,(af>>9)+1<<9);a6+=1
    else:D=af&511;R=al(a,C+40,b,3,255);be(g+D+(R>>3),R&7,L);am(a,C+40,b,R+1,3,255)
   if i:break
 return ak,a6,v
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
   f=O(b,k,a)
   if f>O(b,C,a):W(b,C,a,f)
   bs(b,C+4,a,b9(b,C+4,a)+f)
  else:
   e=bw(O(b,C,a))
   if e>c[a]:e=c[a]
   g=bd(e,b9(b,C+4,a))
   if g>ai[a]:g=ai[a]
   W(b,C+13,a,e);ba(b,C+17,a,g)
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
def dc4_drive_sram(m,p,f=0,q=24576,i=c,n=ai):
 b=m.M;f=f or 628<<57
 for a in B(26):ba(b,C,a,0);ba(b,C+17,a,n[a]);W(b,C+13,a,i[a])
 e=0;g=0;j=0
 while e<f:
  l=0
  for a in B(26):
   if an(b,C,a)+O(b,C+13,a)>an(b,C+17,a):l=1;break
  if l:j=1;break
  d=p();h(b,C+30,d);o=d&A,d>>32&A,d>>64&A,d>>96&A;k=run_window_py(m,e,q,i,o)
  if k.cf:g=1;break
  for a in B(26):ba(b,C,a,an(b,C,a)+k.ev[a])
  e+=1
 return g,e,j
def co(d):
 o,z,r,r=d.B_;t,u=T(d.M,H+18,19),T(d.M,H+21,19);a=(1<<q)-1;p=[a//((1<<(1<<j))+1)<<(1<<j)for j in B(14)];n=0
 for s in B(32):
  g,b=[a if o>>i&1 else 0 for i in B(32)],[a if z>>i&1 else 0 for i in B(32)]
  for j in B(19):
   l=p[j]if j<14 else a if s>>j-14&1 else 0
   if l:
    for i in B(32):g[i]^=l if t[j]>>i&1 else 0;b[i]^=l if u[j]>>i&1 else 0
  h=[0]*32;k=a
  for i in B(32):e=g[i];c=b[i]^a;h[i]=e^c^k;k=e&c|k&(e^c)
  f=h[5:30]+[h[26]^b[26]^g[26],b[26],b[28],b[30],b[31]]+[0]*J(d.g_)
  for v,y,e,w,c,x in d.g_:f[v]=bi(y,f[e]^(a if w else 0),f[c]^(a if x else 0))
  for c,m in U(d.u_):n+=(f[m>>1]^(a if m&1 else 0)^b[c]).bit_count()
 return n
def az(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def d4(g):b,c,d,e,f=(g>>j&1 for j in(1,2,3,7,9));a=1^c^d;return 1|b<<1|c<<2|d<<3|(1^a&b)<<4|a<<5|1<<6|e<<7|f<<9|((1^f)&(1^e&a))<<10
def cp(cn):
 j=c2();X=[a-b&A for a,b in zip(a1,R)];bf=b5(z,X)|0;au=sum(a5[a][:3]!=a5[b][:3]for a in B(7)for b in B(a+1,7));ak=sum(d4(k)==k for k in j.n_);assert bf and au==21 and j.pk_==407627 and ak==24;bj=[]
 for bh in cn["trials"]:
  ay=bh["trial"];b2=None
  if ay==0:
   u=j.M;ba=a9("alg|"+bh["seed"]);b9=co(j);assert b9==0;ag=0;b8=ba.randrange
   for r in B(I):cy,cx=u[b8(q)],1+b8(31);ag+=all((d==0)==(d|d>>1|d>>2|d>>3|d>>4)&1^1 for s in B(5,255,10)for d in((cy>>s^cx)&31,))
   assert ag==I;h=[0]*ab;r,r,S,x,r,r=e(h)
   for v in B(16):
    x(C+1,v,X[v]);x(C+3,v,a1[v])
    if v<8:x(C,v,z[v])
   at=_comp39_sram;at(h,C,C+1,C+5,C+10);at(h,C,C+3,C+5,C+11);bg=(h[C+10]==h[C+11])|0;ao,d7=b7(z,X);bn,br=b7(z,a1)
   def a4():
    for a in B(4):
     for b,c in(0,ao),(2,d7),(4,bn),(6,br):x(b,a,c[16+a])
     x(8,12+a,X[12+a])
    x(C+1,6,L[227]);x(C+1,7,L[228])
   a4();d8=c8(h);aw=ba.getrandbits;K,cq=aw(256),aw(256);be=stage0_core_sram;bc=stage0a_sram;r,bs,bo=be(h,K,1<<20,1<<28);aq=bs==1 and 0<bo<=1<<28 and S(0,3)!=ao[19]and S(C+1,6)!=L[227];r,bt,bp=be(h,K,8,10000);a4();cj,cl,cm,r=stage0b_sram(h,K,2,P);b3=cl==t and cj&t==ar&t and T(h,C,12)==y(a2+N+Q)and cm>=1;Y=bool(d8 and aq and not bt and 0<bp<=10000);a8=[]
   for cr in K,cq:a4();ce,bz,r=bc(h,cr,500,10000,1<<36);a7=T(h,C+12,8);ah=T(h,8,16);bm=T(h,12,16);Y&=ce and bz>=2 and S(C,0)==a2[0]and V(a7)!=z and ah!=bm and b5(a7,ah)and bm==ap(ah);a8+=[a7]
   cd,by,cz=bc(h,K,4,2,P);Y&=a8[0]!=a8[1]and not(cd|by)and 0<cz<=P;b0=run_window_py(j,0,8,c)
   for k in B(26):W(u,C+46,k,b0.ev[k])
   _=stage4_sel_sram;cg=_(u,0)+_(u,1)+_(u,2);ch=_(h,1,C+46,200);ae=0<cg<=8000000 and 0<ch<=200
   for k in B(26):b1=b0.ev[k];bl=min(c[k],bw(b1));ae&=O(u,C+13,k)==bl and an(u,C+17,k)==min(ai[k],bd(bl,b1))
   aj,bk,r,r=j.B_;cw=startup_sram(h,u);d1,d6,d3=advice_b8b_sram(h);av=lambda a,n:h[a:a+n]==u[a:a+n];d5=d1==aj and d6==bk and d3<=1<<24 and av(H+18,6)
   def a3(a,b):h[a:a+b]=u[a:a+b]
   a3(m,400);ck,d0,ci=stage123_sram(h,aj,bk,H+18,H+21,256,1,0xd83d38,64);b6=ck==256 and d0==8 and any(h[b4:bq])and not any(h[w]&~u[w]for w in B(b4,p))and not(h[g]^u[g])&A and av(p,800)and ci<=1<<37 and cw==1408;a3(g,256);am=advice_k4dp_sram;c3,c1=am(h,2,4,4,1<<28);r,c4=am(h,1,1,256,P);c5={o(u,m,l)for l in B(256)};c0=c3>=2 and S(H+24,0)and S(H+24,1)and 0<c1<=1<<28 and 0<c4<=P and all(o(h,m,l)in c5 if l<4 else o(h,m,l)==f for l in B(256));a3(H+24,2);r,r,r,cu=advice_slp_sram(h,4096);c6,c7,c9,ct=j.p_;Z=[1<<i for i in B(23)]
   for d2,b_ in j.pg:Z+=[Z[d2]^Z[b_]]
   cv=sum(Z[j.po[t_]]==cc[t_]for t_ in B(24));aa=0
   for ad,(ax,cf)in U(j.l_):
    ca,cb,bu=((4,16,38),(4,16,29),(5,24,64))[ad]
    for G in B(cb):
     a0=[G>>i&1 for i in B(ca)]
     for M in ax:a0+=[bi(M&3,a0[M>>4&1023]^M>>2&1,a0[M>>14&1023]^M>>3&1)]
     bx=sum(1<<b_ for b_,oe in U(cf)if(oe&1 if oe>>1==f else a0[oe>>1]^oe&1));bv=ac[G]if ad==0 else j.b_[G]<<5|j.s_[G]if ad==1 else sum((j.n_[G]>>q_&1)<<i for i,q_ in U((1,2,3,7,9)));aa+=J(ax)<=bu and bx==bv
   cs=0<c6<=215 and c7==63 and 0<c9<=123 and cv==24 and aa==56 and 0<ct<=1<<55 and 0<cu<=4096;al=d5&c0&cs;bb=s13_out_sram(h,[0]*16,X,a1);a6=1
   for F in B(P):
    for E in j.n_:
     D=(1 if F&2 else E>>1&1)if F&1 else(E&F)>>1&1
     for b_ in B(2,11):af=F>>b_&1;D=af|D if b_==6 else D&af if b_==8 else D|E>>b_&1 if af else D&(E>>b_&1)
     a6&=D==F+E>>11
   assert bg&Y&al&b3&b6&ae&a6 and bb<=1024;b2={"sfs_ok":bf,"sfs_sram":bg,"disjoint_21":au,"packed_utab":j.pk_,"nk5_ok_24":ak,"lut3_ok_56":aa,"rec_u5_524k_fails":b9,"tag_ok_1024":ag,"csb_2048_ok":a6,"p0_core_s1_ok":aq|0,"p0a_live_ok":Y|0,"adv_sram_ok":al|0,"p0b_ok":b3|0,"p13_ok":b6|0,"p4_exact_ok":ae|0,"s13_aux":bb}
  bj+=[az(ay,b2)]
 return bj
def cq(p):
 n,n,e=bx(8,8,1);j=[]
 for q in p["trials"]:
  b=q["trial"];f=g=None;h=None
  if b<J(e):i,k,a,o=e[b];f=bz(">32I",*k+a).hex();g=bz(">32I",*k+o).hex();c,d,l,m=b6(a[8])|0,br(a[9])|0,ak(a[10])|0,s(a[11]);assert c&d&l and m==i;h={"tier":i,"f8":c,"f9":d,"f10":l,"f11_tier":m}
  j+=[az(b,h,f,g)]
 return j
def cr(A):
 f=c2();G=[];K=A["experiment_id"][-1]=="d";m=run_window_py
 def j(e,c):d=d2(e,c.ev);return d,sum(a>b for a,b in zip(c.c,d))
 for D in A["trials"]:
  w=D["trial"];l=None
  if w==0:
   if not K:d=m(f,10000,I,c);N,n=j(I,d);p=sum(abs(a-b)for a,b in zip(d.c,L[147:]));u=sum(abs(a-b)for a,b in zip(d.ev,L[121:]));assert n|p|u|d.vf|d.ca==0 and d.gt1==9 and d.gt2==5;l={"win_id":10000,"n_cvs":I,"cdiff_l1":p,"ediff_l1":u,"thm41_viol":n,"verif_fail":d.vf,"good_t1":d.gt1,"good_t2":d.gt2,"gates":d.gates(),"thm41_ub":sum(a*b for a,b in zip(N,L[267:]))}
   else:M=a9("nat|"+D["seed"]);g=M.getrandbits;o=g(48);z=g(32),g(32),g(32),g(32);d=m(f,o,I,c,z);i,H=j(I,d);x=d.ev[1]+d.ev[2];assert H|d.vf|d.ca==0 and d.ok and d.gt1+d.gt2 and 55000<=x<=76000 and 45000<=d.ev[4]<=65000 and 45000<=d.ev[5]<=65000 and 5000<=d.ev[7]<=8600;F=[max(1,e>>10)for e in c];h=m(f,o,32,F,z);i,O=j(32,h);q=all(a<=b for a,b in zip(h.ev,F))|0;y=lambda:g(256);s=dc4_drive_sram;i,t,J=s(f,y,2,8,c,ai);E=V(e+100 for e in c);i,P,r=s(f,y,4,16,c,E);v=all(an(f.M,C,k)<=E[k]for k in B(26))|0;assert O|h.vf|J==0 and h.ca&q&r&v and t==2;l={"nat_cvs":I,"nat_t1":d.gt1,"nat_t2":d.gt2,"nat_band":x,"nat_bmh":d.ev[4],"nat_claw":d.ev[7],"nat_viol":H,"tight_abort":h.ca,"tight_ok":q,"drv_wins":t,"drv_halt":r,"drv_ok":v}
  G+=[az(w,l)]
 return G
def cs(i):
 h=a9("w1011|"+i);g=h.getrandbits;l,j=c5(N[2],N[3],Q[0],Q[1],Q[2],Q[3]);a,b=[],[]
 while J(a)<16 or J(b)<16:
  c=g(32)&(~t&A)|ar&t;f=l-c&A;d=s(f)
  if(d==1 and J(a)<16)or d==2 and J(b)<16:
   k=j-D(Q[1])-E(Q[1],Q[0],c)-K[10]&A
   while 1:
    m=g(32)&~(1<<30)|c&1<<30;e=k-m&A
    if ak(e):(a if d==1 else b).append((e,f));break
 return a,b
def ct(n):
 d=n["experiment_id"];p=[];k=[0]*ab;q,D,r=advice_b8b_sram(k);s=q,D,T(k,16,19),T(k,19,19);a=(1,)if d[-1]=="1" else(0,2,3)if d[-1]=="3" else(4,6)if d[-1]=="6" else(5,);v,w,r=bx(8 if 1 in a else 0,16 if 5 in a else 0,0);u,t=(-86.0,-70.0)if a[0]<4 else(-87.0,-71.0);g,x=(8,64)if J(a)==1 else(2,72)
 for o in n["trials"]:
  l=o["trial"];h=None
  if l==0:
   j=d+"|"+o["seed"];A,C=cs(j);i={m_:[0,0,0.0,0]for m_ in a}
   for y in B(g):
    z=cl(j if g==1 else j+"|r"+str(y),x,a,s,v,w,A,C)
    for m_ in a:c,f=i[m_],z[m_];i[m_]=[c[0]+f[0],c[1]+f[1],c[2]+f[2]/g,max(c[3],f[3])]
   h={"disjoint_cars":7}
   for m_ in a:b=i[m_];m=round(math.log2(b[2]),5)if b[2]>0 else-999.0;assert b[1]==0 and b[0]>=2 and b[3]>=4 and u<=m<=t;e="m"+str(m_)+"_";h|={e+"hits":b[0],e+"alive":b[3],e+"vf":b[1],e+"log2":m}
  p+=[az(l,h)]
 return p
def main():b=json.load(sys.stdin);a=b["experiment_id"];c=(cp if a[-1]=="a" else cq if a[-1]=="s" else cr if a[-1]in("y","d")else ct)(b);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
