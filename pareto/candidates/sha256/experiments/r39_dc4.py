B=range;W=enumerate;y=zip;T=tuple;S=len;al=int;P=128;g=255;H=256;X=500;Y=512;I=1024;N=2048;v=4096;bo=8192;u=16384;ag=32768;a0=1023;aj=24576;A=2**32-1;s=2**31-1;a2=2**30-1;ay=2**25-1;l=524287;x=131071;m=65535;b8=16383;o=4095;d=2047;e=2**64-1;c5=2**P-1;a8=2**H-1;bv=list;a3=1<<30;bp=0xFCFF0000;cc=0x807D6401;az=0x7FFC0E07;af,t,p,G,C=u,17408,17920,18176,18208;_1=a8//m
def ah(s):import random;return random.Random(s)
def lg(x):import math;return math.log2(x)
def a7(b,a):return b[a if 0<=a<aj else 0]
def j(b,a,c):
 if 0<=a<aj:b[a]=c&a8
def at(e,c,b,a,d):return a7(e,c+(b>>8-a))>>((b&(1<<8-a)-1)<<a)&d
def au(d,g,b,h,a,c):f=g+(b>>8-a);e=(b&(1<<8-a)-1)<<a;j(d,f,a7(d,f)&~(c<<e)|(h&c)<<e)
def r(c,a,b):return at(c,a,b,4,m)
def _(c,a,b,d):au(c,a,b,d,4,m)
def K(c,a,b):i=a+(b>>3);return c[i if 0<=i<aj else 0]>>((b&7)<<5)&A
def f(c,a,b,d):au(c,a,b,d,5,A)
def bi(c,a,b):return at(c,a,b,6,e)
def c1(c,a,b,d):au(c,a,b,d,6,e)
def av(c,a,b):return at(c,a,b,7,c5)
def bj(c,a,b,d):au(c,a,b,d,7,c5)
def Z(b,a,c):return[K(b,a,i)for i in B(c)]
def a(c,b,d=0):return K(c,b,d),K(c,b,d+1),K(c,b,d+2),K(c,b,d+3)
def _ss(e,Z,X,Y,R):
 R-=Y;r=s=0
 def y(a):return a7(e,a)
 def h(a,v):j(e,a,v)
 def w(a):
  nonlocal r,s
  if r+a>R:s=1;return 1
  r+=a;return 0
 def c(a):return at(e,23968,a,3,g)
 def n(a):return c(a)|c(a+1)<<8
 def l(a):return n(a)|n(a+2)<<16
 if X<-1:
  def U(a):return at(e,23343,a,3,g)
  i=L=o=x=0
  while i<4714:
   if w(24):return 1,r
   D,W=Z[i],Z[i+1];D-=35+(D>92);W-=35+(W>92);o|=((D<<6)+(D<<4)+(D<<3)+(D<<1)+D+W)<<x;x+=13;i+=2
   while x>7:
    if L<3829:au(e,23343,L,o&g,3,g)
    o>>=8;x-=8;L+=1
  if w(56976):return 1,r
  for i in B(2700):h(i,I)
  Y=A;C=U(7)<<24|U(8)<<16|U(9)<<8|U(10);k=11;v=T=J=M=S=o=0
  def ll(a):
   nonlocal o;au(e,23968,o,a,3,g);o+=1
  def b(a):
   nonlocal Y,C,k
   if w(48):return 0
   if Y<1<<24:Y=(Y<<8)&A;C=(C<<8|U(k))&A;k+=1
   W=Y>>11;D=y(a);L=0
   for i in B(11):
    if D>>i&1:L+=W<<i
   if C<L:Y=L;h(a,D+(N-D>>5));return 0
   Y-=L;C-=L;h(a,D-(D>>5));return 1
  def a(x,L,D=0):
   W=1;i=0
   for Z in B(L):X=b(x+W);W=(W<<1)+X;i+=X<<Z
   return i if D else W-(1<<L)
  def tt(k,x):return(16+a(k+34,8)if b(k+1)else 8+a(k+18+(x<<3),3))if b(k)else a(k+2+(x<<3),3)
  while o<19266:
   if w(32)or s:return 1,r
   x=o&1
   if b(v<<4|x)<1:
    Z=1;W=H;D=c(o-T-1)<<1 if v>6 else 0
    while Z<H:
     if w(24)or s:return 1,r
     L=D&W;D<<=1;i=b(1847+Z+(W+L if v>6 else 0));Z=(Z<<1)+i;W&=L if i else~L
    ll(Z&g);v=0 if v<4 else v-3-(3 if v>9 else 0);continue
   if b(192+v):
    if b(204+v):D,M,S=(J,M,S)if not b(216+v)else(S,J,M)if b(228+v)else(M,J,S);J,T=T,D
    elif b(240+(v<<4)+x)<1:v=9+((v>6)<<1);ll(c(o-T-1));continue
    W=tt(1333,x);v=8+(3 if v>6 else 0)
   else:
    S=M;M=J;J=T;W=tt(819,x);v=7+(3 if v>6 else 0);D=a(432+((3 if W>3 else W)<<6),6)
    if D<4:T=D
    else:
     L=(D>>1)-1;T=(2|D&1)<<L
     if D<14:T+=a(687+T-D,L,1)
     else:
      i=L-5
      while i>=0:
       if w(20):return 1,r
       if Y<1<<24:Y=(Y<<8)&A;C=(C<<8|U(k))&A;k+=1
       Y>>=1
       if C>=Y:C-=Y;T+=1<<i+4
       i-=1
      T+=a(803,4,1)
   if s or w(W+2<<4):return 1,r
   for i in B(W+2):ll(c(o-T-1))
  if s or w(24000):return 1,r
  for i in B(1247):h(2700+i,n(i<<1))
  for i in B(401):h(3947+i,l(2494+(i<<2)))
  for i in B(47):h(23296+i,l(19078+(i<<2)))
  for i in B(27):W=y(4034+i);D=l(4098+(i<<3))|l(4102+(i<<3))<<32;h(4348+i,D);L=D+(D>>5)+(W<<2)+N if D<500000 else D+(D>>7)+(W<<1)+N if D<20000000 else D+(D>>8)+(D>>9)+(W>>1)+N;h(4375+i,((L<<10)+(L<<7)+(L<<6)+(L<<4)+(L<<2)+(L<<1)+L<<45)+W)
  return 0,r
 if X<0:
  if w(((603)<<4)+264576):return 1,r
  for k in B(603):h(23968+k,Z[k])
  D=17498;k=n(D);W=D+134
  if w(k<<4):return 1,r
  for i in B(k):L=c(W+i);h(i,(L&7)|((30+i-(c(W+k+i)|((L>>3&1)<<8)))<<3)|((30+i-(c(W+k+k+i)|((L>>4&1)<<8)))<<13))
  for i in B(2048,18432):h(i,0)
  L=0
  def U(a,J,M):
   nonlocal L;D=a|J<<3|M<<16;W=(D^(D>>11)^(D>>21))&b8
   while 1:
    if w(24):return 0
    if not(C:=y(2048+W)):S=26+L;h(2048+W,S+1|D<<16);T=22500+(L>>3);h(T,(y(T)if L&7 else 0)|(D<<((L&7)<<5)));L+=1;return S
    if C>>16==D:return(C&m)-1
    W=W+1&b8
  J,Y=n(D+2),n(D+4)
  for W in B(16):
   for i in B(30):h(500+i,i if i<25 else 25);h(1100+i,W>>i-25&1 if 24<i<29 else 0)
   for i in B(466):
    D=y(i);S=D>>3&a0;T=D>>13&a0;C,M,Z,v=y(500+S),y(1100+S)^(D>>1&1),y(500+T),y(1100+T)^(D>>2&1)
    if not D&1:x=M^v;o=25 if C==Z else Z if C==25 else C if Z==25 else U(0,Z if C>Z else C,C if C>Z else Z)
    else:
     if C>Z or(C==Z and M>v):C,M,Z,v=Z,v,C,M
     if(C==Z and M!=v)or(Z==25 and not v)or(C==25 and not M):o,x=25,0
     elif C==Z or Z==25 or C==25:o,x=(Z,v)if C==25 else(C,M)
     else:o,x=U(4|M|v<<1,C,Z),0
    if s:return 1,r
    h(530+i,o);h(1130+i,x)
   for S,T in((23288,J),(23290,Y)):D=T>>1;h(S+(W>>3),(y(S+(W>>3))if W&7 else 0)|((y(500+D)|((y(1100+D)^(T&1))<<15))<<((W&7)<<4)))
  if w(300000):return 1,r
  h(23292,L|k<<16)
  for i in B(18432):h(i,0)
  L=0
  for i in B(16):W=c(4362+i);f(e,G+24,i,W<<5|L);L+=W
  for i in B(32):h(23800+i,0)
  for i in B(24):D=n(4314+(i<<1));c1(e,G+12,i,D);W=-D&d;h(23800+((W>>1&7)|(W>>4&8)|(W>>5&16)),i)
  return 0,r
 if X==1:
  if w(240000):return 1,r
  for i in B(2660):h(i,0)
  D=0
  for i in B(25):
   W=i<<8;L=t+(i<<4)
   for k in B(H):D=(D+((c(4378+W+k)<<8)|c(10778+W+k)))&m;_(e,L,k,D)
  return 0,r
 if X==2:
  if w(bo):return 1,r
  for i in B(p,G+12):h(i,0)
  D,W,J,M,Y,C=O[1],O[0],Q[1],Q[0],V(a6[3]),p
  for k in B(2):
   Z=bx[k]
   for S in B(24):
    T=-(Z<<11|bi(e,G+12,S))-Y&a2;L=1;h(18272,0);v=0
    for i in B(32):
     o=18272+(v<<9);v^=1;x=18272+(v<<9);U=0
     if w(L<<5):return 1,r
     for a in B(L):
      b=y(o+a);X=b>>34&g
      if X&P:X-=H
      for R_ in 0,1:
       c_=R_+(ae>>i&1)+(b>>32&3)
       if not((z>>i&1)and(c_&1)!=b0>>i&1)and(i>29 or not((dv:=X+((ao-bc&A)>>i&1)+E(J>>i&1,M>>i&1,c_&1)-F(D>>i&1,W>>i&1,R_)-(T>>i&1))&1)):
        h(x+U,(b&A|R_<<i)|((c_>>1)<<32)|((dv>>1&g)<<34 if i<30 else 0));U+=1
     L=U
    U=0;o=18272+(v<<9)
    if w(L<<5):return 1,r
    for a in B(L):
     b=y(o+a)&A
     if q(bw-b&A):x=(-(ao-F(D,W,b)-(bc-E(J,M,b+ae&A)))-Y&A)>>30;h(19296+(x<<5)+((U>>(x<<3))&g),b);U+=1<<(x<<3)
    for i in B(4):
     o=19296+(i<<5);L=U>>(i<<3)&g
     for x in B(1,L):
      if w(16):return 1,r
      b=y(o+x);X=b+ae&A;a=x
      while a and(y(o+a-1)+ae&A)>X:
       if w(12):return 1,r
       h(o+a,y(o+a-1));a-=1
      h(o+a,b)
     _(e,G,(k<<6)+(k<<5)+(S<<2)+i,L<<9|C-p)
     if w(L<<5):return 1,r
     for x in B(L):f(e,C,x,y(o+x))
     C+=L+7>>3
  return 0,r
 def U(o,L):
  S=1<<L
  if w(((S<<7)+(S<<6))if L==8 else S<<6):return 1
  for i in B(L):
   for k in B(S):
    if k>>i&1:h(o+k,y(o+k)^y(o+(k^(1<<i))))
  return 0
 if w(114688):return 1,r
 for k in B(H):D=(y(G+(k>>4))>>((k&15)<<4))&m if k<192 else 0;h(18272+k,((D>>13)<<8)|(D&g)if k<192 else 0);h(18528+k,y(p+k))
 U(18272,8);U(18528,8)
 for k in B(32):h(18784+k,y(23800+k))
 U(18784,5);D=18864
 for k in B(3):
  for W in B(16):
   L=D+W;C=K(e,G+24,W);Y,J=C>>5,C&31;h(18816+(k<<4)+W,y(u|((J+k)<<5)|29)if Y>k else 0)
   for i in B(25):h(L+(i<<4)if i<17 else 20283+i,y(u|((J+k)<<5)|(i+11 if i>11 else i-1 if i else 28))if Y>k else 0)
   Y,J,M,S,T,Z=y(L),y(L+(12<<4)),y(L+(13<<4)),y(L+(14<<4)),y(L+(15<<4)),y(L+(16<<4));C=Y^M^S;x=0
   for i in B(11):v=y(L+((1+i)<<4));o=(Y,J,M,S,Y^(C&J),C,Y,T,0,Z,(Y^Z)&(Y^(T&C)))[i];h(L+((17+i)<<4),v^o^x);x=(v&o)|((v^o)&x)
   h(L+(28<<4),x)
  D+=464
 for k in B(87):
  if U(18864+(k<<4),4):return 1,r
 return 0,r
_bs=b"DHUhpc$#.{GW[`ene^SmZ]e@ai>H,32h;<p;=Pf8vNs%8j+qd`4SOF2Y#zAnT{R_t,0UBcIK+b529|{gj2hJh)[zOuEp)YVx,ohpOl4+d5)TRKw&/b8u_B5'>|`jylEM9@@Y;6;Wzf/br39p{]^9k2O{-,pup.%ir)3+qoqEiuy55LR^rN}ms.#;QQ1NrprOVZ2@8oX,p3IhdEwWbHabW$7q|)$&kfXC7fNvmgd#,qSf7ia8x^l`IS07+cvV@VV>EPSSWlMdZg[Zmx*TBM@F5NN#wU3IBdHaJmlWf$KS%<i,LDorLP_+>6-:GMp^w+E{*o4ZKU?,t^1JNrD,B.N9IUppP#]qTTi{b@tuF.{i3;CWxeet2k^wogfy7mW9;siy9ni+N/+n1qTD=enHBe/|qB8[*FEAek'x5mrD1zL8=QAPk$@FCw|_%@+83@Tqv?=et`8$@LH&-,}Q,^/(#C0_2SVX4v;Ijc,b])I1Z*r7l[0{Nj+9y(f'z/nrH)#1Sc4E%z=ALx<?Oyi,h`j)v,hgnpV>M@$'1$W6/y40AMF$PCEE-M37mF&+Z^>D>~>`(;whc(t>23?fkHs[F6fMi/:Z)&'KOjA3OE;^kF:V3>5bX>a_9hDJVvM6ygysxB@6g*'+zQP:mkQZ*<9cI#qyO8C|Yv:)v5:'=vEFbR$i]t,p8lFKrEOQfGMnQJ*v,^`4[6AEXvHxObKSa(m>NIj?S$FZ_>djR4L#t0z`Mn.<$tRs@8@h#(M688jyC'SnWLq1h>|d#.r=@QUM4Wi0;p^x&XUu;}_~Egx4yiVuHFotN3r@OW5J3tEHHx.t|9aG/%j1teNvQ^^.)nFLC^ts0`{PLiM4Ycl.4SxZ5uV%ec^bo7O.qZEW:I+>K'DWL_=Pne|C]U{,7M+SNPzgIW*6Lw58VRrkg`'>r'EhPSje1`P}Vyo6AVpJcjPuOP%8rSHNu{Kj8PMEXT]n-tKU.jB3;urcvo1-j$LJfq6v#DUZCE/&-,UtVzx]{IoBDXrpA/1lIjf.RJ`bsoKj9CY-s2Oi(+*}^)p+s0Zt9>Gb2(1+>aU%_ru_WOLjF#k^3sTYgfl2lR1i?_50LDc{GXS`Qg)=*4^FE+`.YW[5g_T@sGkzSbjlzlvN^R@RUW]`4oX-a=lhX5gfsULH,[K$f^VR?A33xmx2{d,zU5R%H{+G#DROD<Gne48h]OwZ8I|NMa3_{,NA&MS?9kUvGV6,]B[m;&XAs_3g]y[_@Z2n*Opengc4lh|I0(jMW;=@@XeAyklb5,H/=Rhi4wyg.0`33ZU8W>5[s9&K$IR9kSup`_.Y;#vZ#el*QwtR[e,5t258ZN^0#3@_D4K7QdF@4ClL^Ty{.Ha#<4$y6G-56<}'OgEx0>svcp#?%MB%1*;rE2YnjDoI.'`3M~P]fNxk/C9W>WZ?osm_2*%aS}@;Gyk^{KY(+@kl4OPFy(JlDG$g<s&42*A/It?bZiEYgA^H$T3?'WN[-u&VA=H6#:8#(u4&i'`fILGcrXq[|*+D>%F83N@E_7q*Ittd<fbZX{{rNmn0%N<k.Ko<FLV+X0NhEd/nXjUTe^7QEh|,+`8RNTb,I]]gZ#$B`htoIFlhC/}>'0E>+MuZ0=_$7C=v9b1*AX]|sk]LIYYI@*Oz8jwB^VanUnuy1{d~9]r51=@3Ds)=Pa3mV3uCt(VfUXTwb$5[g0v^0.$HH>UWP,.-?znjk_5ULNtyNZyU7xN,dCbu_KjoKW_R,?;'+AklC?szq8(4/<u:):nkL&;@iW+3p(7Fw8B|^7;'1kbPwrb7caEV:E?%@5)_=PFWTN-=0Fg=}xT$3Njj?,pfn=V#5{*7(~yHa[6a{ePi9MU>l6:dZq/{xYVoY6+6/}o[h(wE)$Yk;b}e>i+.9Q+1:-{wV.E'Vd^n]lZk:/--dHe0xR]PHU-@vQH8cICA*JpX<.ysg$qU<{#)2]4y[2P9k[yck3LkcW;j5+60_Yd23pqMItCpj,_5Cs[~I,mAzzC#@g^Wal<d<z3J`Ir$<@>3MU'ee-S),VkWwd%DQYr&<${LTy;w$w'c+vE0A#:FD{%}-t`IG_K(]a#2o-'pgv+.w6<&I%FQ9G^i_8^1#vRdypuPe/Y,z2}&PN?g>/VDLR4FtNNle/c#aW&}dnpmv`'B+vncnrRWl0eqmUq@+jy`L-84fb)MNb=B2,&ycKgu`4a*YOHp^^jY{N&UQ&X)>*H.?HHrJ29jYe{)@/67xeUHM.v;dBQ>5]xxAMj,XR|5i0SQ5(X@MU]OZKD#}}/@aBtx}?-3_2<#PEZFu~ztA}K?eDNA}^R`$rAOL]<Ww);cVBxVy|SGJ*1(IO'3Fj:{gU>GD$O;X|cxBA[r'^h9cnS{B/Q0E(q?0d?5CC@PGV>HDBT];t|^gYds23W0HSd@%_>_2lr5X`AEN:aVB%P-qU[G+D4c4d=60>)y7Hq9=ZtpUdr1aHZG[=<Ew'yVZ/0t>Gd])'*nt8xCU<F%-,Pb7X^r[*xF(?;bQ50LkW3_sqi/N}:05Ep|P~81K3lmj^w*W^gX}#BR_X9R(8$+pTU*7T47]$uIX}_){2>kW[Ydcv'66943O:yGmi]jLCpbIrPHQ.-HP/|j=;zu=95%&~1<.#uAWhy8?pBAOfE<cK#&J>T3hp:[Z)C8CQ/BRlzf=z&NA9W,W1H1]?*'K+UY.n^E{Fg%*?LDXS?xR]Bdx<Bbc%|Q(&c*Le*[w0}.}O:I?;1~:*:RO){/)yP`:YFnTE),nM}5f_wA1y}l_4'C{~Tm'NzrM/J?X;in|ONl`~5ei?.egw2grEh:F;u3u3w?xOfz=#4j@I2s(;Bw@3BXYyqL/fqBe54]_3{9t0uAK.<*|=J_.1';]TuE=Jrz-|hb2.j]3iD;W#,cd{Hj#s+A[0n._XL,r8QB#2aW<W1&VF6Zz-(1[GYGR=`X&A?hzs>[Ff[|+SBj{Q|iH#^GoDTZI:+~'YJ}q;hVNl8fX.0VEtdNNywf8$`%xtLs^Tx^gZO}9/w,9__8*{=syEk=@HH62p{'Bm/4}jV;5aZ5vR|qoj>ut.Xsizi?Ss4Fflj=v)Z+qF0,/[+M;SLr[VrQsqtLW4,=C}i_h<B,_5v+x(<wz[=jEyQmO83;L&$1losnH#@e:0>MiB[.Z,B2B#oWqZG$OM(m(VV<]l%Fb@/60}aYRM_$0=FKRtt8|Az48nF7}N'MhOa}(s%LiBqd`lbI5^(xF~G=}['w-F|VD/-g#w0sp2Vh2`Z$%1l~k'e>9fULw~[Zpw<,Li#LErC^38[T9DTdO2jDq]]D3`aUdB_k.;?4C[CI>CU,Q{mmrO1VAGQ*B@QAY'B,#|u'3o9oJ+.NII67)+_9$}O}$LbdWT>mf^#YSBhWVJH75u.M@JZ8GJ}x@Svc/=5<[}Z*8a<5m0%2rUXNL`n.[]C]&c;Y3)XK$/E<(6CPN-&OdC>5?**yz>4bW>0bdQqtY.Hpx>s]C%'V&sFnn3S3$q_5ys{#-w(ms:DA@6.gj)D0dqOw$@q2Yhk3g<nUGEL[r-@wM=Hh=NL0Jxw2%g{Whx$Y*GK%Fq5w`:EL?vdZ=|UCGQ[O-B5%wO/vnsOJR{vD2Enm^9;Ed{cQv.PI]5xX&m'I3VlIw.SKQtg#'Pl>[LqAS;^M}py>@mQ2nL*mGIYQ9Pt~av+IP#rS^h&Be]I(*0PIs1.OB^o~>eJ/Yh]Tz|@[N{ChNX9NOO<bK7I9X~+[Lj%|Ny0s'Y9,A#1sNHE_wlC3=5^$34.)R9w52x:C[L%I6;66l}p2FdW1Ixc/Kp@wnMXNAAF=`Nq1b<uV8($6[40nsTp%sP@(Zq2fxGWW35vJ]d*-m*i;@5^}E)m*Upa+TLF<9*2=7Iy}u6zAb$XrZ$@f}[-QHHeyMfzwrB:C,[}l'c|WN8+SD`GBe#[8OVquUVp9OW'.`%DGc~`U]kzcUG-gouXZgS=1So=aVR9k#vliq'e&{tJmECdlFD0BMIflOuPm>&B%O+.P-a)tcY&cT$:6NixkVCFi59(Ue.RR:O67kdF%W3*URE0~]h(<_ywpgb=|wCO&$;+VMFJK'tC0W{l,|1c#fD#~M,F|aj_.6de.L'VY%qz9EKD@wF<(q@_Z3_/.C+3/vY:5FV5)RSmm.s6ZSU[Tj<HR7)B>_gn(WpR^E<lXmP*phisGPku]QJO;{4fbD_)@s1Dg:}W3YH3($pq8W^H@KUR0WQf+_uME:O[<IXo^7Z1GCS#4.|dBx>WWDM#xot<ey[Rbq:VH_$sd2Q/2Ay1MpCzG5(bOubkt9K09+r4:UwSD%Z50#v=F1OdDm'Jnz+)]gn&G,GwcX{PfX(rL@g:PWY#|<u[ZuYqwM2()rWmyWtahKIt=(8d=8tOif:{i(={?Fo-~Kbmsr6ybbK{?__NdL:0/+V5P87CdZc+IF4%M=s{zz&Q~23;ND/f;&JTF{xS2[aFS#_A;||u&X{^o^8Xr;@q`$zb#&k+d<{X+B46w2m,.@hQ(*NeE+S[PO$QwMO|RR^LC$5Wg*}e6p.6At1$+]a$)(IQ[63ZF:JJPgKZodd=X2QA]7<|VS^dtLaCsjr.^<mC.yD$qGmFxiaIdHo]BnAP[V*p=WZ1CL',hv(<2^L.{Ihk2rGE<JKRR{$9da+Hp.3&?1E};k_L/ZO1@zg9^W];s]BwpQErK%>}+N9Zx1'*erlJY(6'6jDKg:gErx8?AM>Lzj~TRSjL:]9v[1b;0=~l^`,AQTj}sp1UCfNATCg:39*A5MM&m##";_M0=[0]*aj;_bk,_bo=_ss(_M0,_bs,-2,0,1<<26);assert not _bk and _bo<=1<<26;_sl=lambda a,b:T(_M0[a:b]);b9,M,d8,d9,aq,_AB0=*(_sl(a,b)for a,b in((23296,23304),(23304,23343),(2700,3947),(4348,4375),(4375,4402),(23968,24571))),;L=b9+_sl(3947,4348);_M0=0;dl=T(d8[i*43:(i+1)*43]for i in B(29));a4,a5,Q,O,a6,U,c,ad,cp,aw,bm,ap,bx,b1=L[8:16],L[16:32],L[32:36],L[36:40],L[40:44],L[44:60],L[95:122],L[192:210],L[210:234],L[317:382],L[382:409],L[254:H],L[H:258],L[258:274];ac=T(L[60+5*i:65+5*i]for i in B(7));an,cq,ba,bb,bq,cd,aa,cr,ce,dk,cs,db,b0,z,ae,bw,ao,bc=L[236:254]
def c6(a,b):return(a+(a>>2)+P if a<2000 else a+(a>>4)+64 if a<ag else a+(a>>5)+64)+bm[b]
def bn(c,a):b=a+(a>>5)+(c<<2)+N if a<500000 else a+(a>>7)+(c<<1)+N if a<20000000 else a+(a>>8)+(a>>9)+(c>>1)+N;return(b*1239<<45)+c
def _S(J):
 Z=[0]*25
 for e in B(16):
  k,c=-b1[e]&ay,0
  for b in B(25):x=J[b];d=k>>b&1;w,c=(x^c^m*d,x|c if d else x&c)if c else(x^m*d,x*d);Z[b]|=w<<(e<<4)
 return Z
def ax(a):return[a[z]+U[z]&A for z in B(16)]
def be(a,b):return ak(a,b)==ak(a,ax(b))
def J(a):return(a>>2^a<<30^a>>13^a<<19^a>>22^a<<10)&A
def D(a):return(a>>6^a<<26^a>>11^a<<21^a>>25^a<<7)&A
def R(a):return(a>>7^a<<25^a>>18^a<<14^a>>3)&A
def V(a):return(a>>17^a<<15^a>>19^a<<13^a>>10)&A
def E(b,c,a):return a^b&(c^a)
def F(a,b,c):return a&b|c&(a^b)
def ar(a):return(a&-a).bit_length()-1 if a&A else 32
def n(a,b):return R(a+b&A)-R(a)&A
def bz(a):return n(a,an)==cq
def c0(a):return n(a,ba)==bb
def bf(a):return n(a,bq)==cd
def q(c):a=n(c,aa);b=a&536870911;return 0 if a>>29 not in(1,7)else 1 if b==48736 else 2 if b in(48608,81504,81376)else 0
def ak(l,o):
 a=[*o]+[0]*23;[a.__setitem__(e,a[e-16]+R(a[e-15])+a[e-7]+V(a[e-2])&A)for e in B(16,39)];d=[*l]
 for m in B(39):d=bh(d,M[m],a[m])
 return[v+c&A for v,c in y(d,l)]
def cu(a):return T(ak(b9,[0x44433452,a&A,a>>32&A,0x52484F57]+[0]*12)[:4])
def bg(b,f):
 c=[b[3],b[2],b[1],b[0]]+[0]*16;d=[b[7],b[6],b[5],b[4]]+[0]*16
 for a in B(16):e=d[a]+D(d[a+3])+E(d[a+3],d[a+2],d[a+1])+M[a]+f[a]&A;d[a+4]=c[a]+e&A;c[a+4]=e+J(c[a+3])+F(c[a+3],c[a+2],c[a+1])&A
 return c,d
def bh(a,c,d):b=a[7]+D(a[4])+E(a[4],a[5],a[6])+c+d&A;return[b+J(a[0])+F(a[0],a[1],a[2])&A,a[0],a[1],a[2],a[3]+b&A,a[4],a[5],a[6]]
def cv(c,r,s,t,u):
 h=[c[3],c[2],c[1],c[0],r,s,t,u,*O]+[0]*4;e=[c[7],c[6],c[5],c[4]]+[0]*8+[*Q];b=[0]*12+[*a6]
 for a in B(12):
  n,v,w,x,o=h[a],e[a],e[a+1],e[a+2],e[a+3]
  if a<8:m=h[a+3];l=h[a+4]-J(m)-F(m,h[a+2],h[a+1])&A;e[a+4]=n+l&A
  else:l=e[a+4]-n&A
  b[a]=l-v-D(o)-E(o,x,w)-M[a]&A
 g=[*b]+[0]*4;k=[*ax(b)]+[0]*4;[j.__setitem__(i,j[i-16]+R(j[i-15])+j[i-7]+V(j[i-2])&A)for i in B(16,20)for j in(g,k)]
 if g[16]!=cr or g[17]!=ce or k[16]-g[16]&A!=0xF7801000 or k[17]-g[17]&A!=3<<30 or not((p:=q(b[11]))and bz(b[8])and c0(b[9])and bf(b[10])):return 0,b
 d,f=[*c],[*c]
 for a in B(18):
  d=bh(d,M[a],g[a]);f=bh(f,M[a],k[a])
  if a==7 and d[:4]!=[*O[::-1]]or a==11 and d[4:]!=[*Q[::-1]]or a==16 and(f[0]-d[0]&A!=bp or f[4]-d[4]&A!=256)or a==17 and(f[0]!=d[0]or f[4]-d[4]&A!=cc):return 0,b
 return p,b
def cf(c,a,b):return(a&b)if c==1 else a|b if c else a^b
class cg:
 def __init__(a):
  g=a.M=[0]*aj;a.lp=[a8//((1<<(1<<b))+1)<<(1<<b)for b in B(8)]
  def q(a,b=0):c,d=_ss(g,_AB0,a,b,1<<29 if a<3 else 1<<30);assert not c;return b+d
  o=q(-1);a.g16=g[23292]&m;k=g[23292]>>16&m;y=lambda x:at(g,23968,x,3,255);n=lambda x:y(x)|y(x+1)<<8;t=[((f:=y(17632+i))&1,f>>1&1,f>>2&1,30+i-(y(17632+k+i)|((f>>3&1)<<8)),30+i-(y(17632+k+k+i)|((f>>4&1)<<8)))for i in B(k)]
  def h(o,l):r=[((v:=n(17500+((o+i)<<1)))>>1,v&1)for i in B(l)];return lambda z:(w:=[z>>i&1 for i in B(30)],[w.append((w[c]^e)&(w[b]^s)if p else w[c]^e^w[b]^s)for p,e,s,c,b in t],sum((w[c]^v)<<i for i,(c,v)in W(r)))[2]
  a._p0,a._p1,a._0,a._1_=(h(o,l)for o,l in((0,1),(1,1),(2,32),(34,32)));e=[((w:=a7(g,22500+(i>>3))>>((i&7)<<5))&7,w>>3&8191,w>>16&8191)for i in B(a.g16)];u=[((v:=a7(g,23288+(z>>3))>>((z&7)<<4))&b8,v>>15&1)for z in B(32)];a._r=lambda Z,M:(w:=[*Z,0],[w.append(w[c]^w[b]if p<1 else(w[c]^M*(p&1))&(w[b]^M*(p>>1&1)))for p,c,b in e],[w[i]^M*v for i,v in u])[2];j=lambda b,i:K(g,b,i);a.n_=[-bi(g,G+12,i)&d for i in B(24)];v=[j(G+24,i)for i in B(16)];a.b_=[x>>5 for x in v];a.s_=[x&31 for x in v];U,X,b,c=_as(g);a.p_=U,X,b,c;a.pg=T(((x:=j(260,i))>>4&a0,x>>14&a0)for i in B(X));a.po=T(j(280,i)for i in B(24));a.l_=T((T(j(300+(l<<5),i)for i in B(j(402,l))),T(j(324+(l<<5),i)for i in B((7,7,5)[l])))for l in B(3));o=q(1,o);C,b,r=_ab(g);a.B_=C,b,Z(g,16,19),Z(g,19,19);_s3(g,C,b,G+18,G+21,0,1,0,0);a.su=_bo+q(3,q(2,o));a.al0,a.al1,a.al2=(T(g[18816+i:18832+i])for i in(0,16,32))
  def M(s,b):v=g[s:s+(1<<b)];[[v.__setitem__(x,v[x]^v[x^(1<<i)])for x in B(1<<b)if x>>i&1]for i in B(b)];return T(v)
  a.a3f,a.a3t,a.ik=M(18272,8).__getitem__,M(18528,8).__getitem__,M(18784,5).__getitem__
  def L(i):p=[M(18864+(i*29+l<<4),4)for l in B(29)];return T((p[0][c],[p[1+x][c]for x in B(11)],[p[12+x][c]for x in B(5)],[p[17+x][c]for x in B(11)],p[28][c])for c in B(16)).__getitem__
  a.k0,a.k1,a.k2=(L(i)for i in B(3))
class de:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf","mb","m0"
 def __init__(a):a.c=[0]*43;a.ev=[0]*27;a.ok=1;a.gt1=a.gt2=a.vf=a.ca=a.cf=a.mb=a.m0=0
 def gates(a):return sum(a.c[i]*L[274+i]for i in B(43))
dl=T(d8[i*43:(i+1)*43]for i in B(29))
def df(b,a):return[sum(m*dl[r][k]for r,m in W((1,b,*a)))for k in B(43)]
def dg(l,k,c,f):
 a=l+k&d;b=a+(c&d);e=b&N;b&=d;a|=f<<14|((b>>7^f^a>>10)&1)<<25|((b^a>>3^a>>7)&15)<<18
 def i(d,f):
  nonlocal e
  for b in B(d,f):e|=F(a>>b&1,c>>b&1,e>>b&1)<<b+1
 e|=((c>>18^b^b>>3^b>>7^f^a>>3^a>>4^a>>6^a>>7)&1)<<18;i(18,22);a|=((c>>19^b>>1^b>>4^b>>8^e>>19^a>>4^a>>5^a>>7^a>>8)&7)<<15;e|=((c>>14^c>>21^b>>10^b>>6^e>>21^f^a^a>>7^a>>9)&1)<<14;i(14,17);g=c^e;h=(g>>15^b^b>>4^b>>8^a>>1^a>>3)&7;j=(h^g>>19^b>>1^a>>4^a>>5^a>>8)&7;a|=h<<26|j<<22|((j^b>>4^a>>7)&7)<<11|((c>>11^g>>15^g>>19^b>>1^b>>8^e>>11^f^a>>1^a>>4^a>>5^a>>8)&1)<<29;i(22,24);a|=((h^h>>1^g>>20^c>>23^e>>23^b>>2^a>>5^a>>6)&3)<<30;assert R(a)-a&a2==c;return a
def c7(a,c):return a>>(c<<4)&m
def c3(c,e):d=c>>30&1^e;a=lambda b:(c>>(b+7&31)^c>>(b+18&31)^c>>b+3)&1;return(a(12)^d^1)&(a(23)^d)&(a(27)^d)&(d|a(13)&(a(24)^1)&(a(28)^1))!=0
def _rw(f,W,at,K=None,_=None,pz=None):
 c=de();r=c.c;a=c.ev;s=a8;v=b1;b=f.M;z=f.lp;aj=V(a6[3]);ab=ce-aj&A;_r,_0,_1_,_g16=f._r,f._0,f._1_,f.g16;_=_ or cu(W);pz=pz or(lambda:_)
 def u(a=1):r[41]+=a
 def y(*a):
  for b in B(0,S(a),2):r[a[b]]+=a[b+1]
 def aa():r[6]+=3;r[7]+=1;u()
 def U():r[6]+=7;r[7]+=1;u()
 def i(b):
  nonlocal n;r[19]+=1;u()
  if K and a[b]>=K[b]:c.ca+=1;n=1;return 1
  r[20]+=1;a[b]+=1;return 0
 def Z(*d):
  nonlocal n
  if a9 and any(a[b]>a9[b]for b in d):c.ca+=1;n=1;return 1
  return 0
 def L(a,b,c,d=0):u();r[40]+=2;return a^b^s*c,a|b if c^d else a&b
 def h(a,b):return a^s*b
 def X(a,b,c):r[0]+=1;r[18]+=1;return s*a if a==b else h(c,b^1)
 def a7(a,c,d,e):y(c,1,d,1,e,1);b=a&-a;return ar(b),a^b
 def q(a,b):r[40]+=1;return a^b
 def w(a,b):r[40]+=1;return a&b
 def j(a,b):r[40]+=1;return a|b
 def a1(a,b,e,f,c,g):d=q(a,b);return q(d,c),q(q(e,f),q(g,j(w(a,b),w(d,c))))
 def a4(n,h,o,e,k,a,b,c):
  g=d=0;u(3);m=n^s*(a&1)
  if not a&1:l=q(h,o);f,d,(b,c)=(l^s,(i:=w(e,k))^s,C(b,c,i))if a&2 else(l,j(e,k),(b,c))
  elif a&2:f,d,(b,c)=h,e^s,C(b,c,e)
  else:f=h^s;g=1+(i:=a>>2&1);a=a+8*i&31
  return w(m^s,f^s),d,g,b,c,a
 def a5(c,d,f,l,i,e,g,a,b):return(w(c,h(q(d,i),g)),*C(a,b,(j if g else w)(f,l)))if not e else(w(c,d^s),*C(a,b,f))if e==1 else(w(c,d),a,b)
 C=lambda a,c,b:(q(a,b),q(c,w(a,b)))
 def an(a,c,e,b,d):u(2);r[40]+=4 if e else 1;return a&b|(a^b)&h(d,c)if e else a|b if c else a&b
 def T(b,c,f,a,g):u(2);r[40]+=3 if f else 1;return((b^(d:=h(g,c)))&(e:=q(a,d))^d,e)if f else(b|a if c else b&a,h(a,c))
 def au(a,d,c,b):u(2);return h(q(a,b)if c else a,d)
 def ad(a,b,c):r[40]+=2;return(a^b^s,a|b)if c else(a^b,a&b)
 def aq(b,C,V,E):
  a1=E&d;x=(V&d)+a1;b4=x&d;b2=x>>11&1;r[16]+=1;r[32]+=22;ag,a4,R,O,M,Q,U1,U2=[[0]*C for _ in B(8)];W,Z,_,ar=[-1,-1],[[],[]],[0,0],[0,0];x=(f.al0[b],f.al1[b],f.al2[b]);v=(E>>11)+ap[0]&l;D=(E>>11)+ap[1]&l
  def ab(a):f=a+8&l;g=a>>3&1;return 3 if a&120==120 else((c:=sum(13 if(d:=f if g^b else a)>>4&1^b else 7 if d>>5&1^b else d>>6&1^b for b in(0,1)))>14)+(c>20)
  for k in B(C):
   al=x[k];y(8,1,9,1,2,2,16,2,15,2);c=O[k]=0 if a1+(al>>16)<N else 1 if a1+(al&m)>=N else 2
   if c<2:
    if not Z[c]:
     _[c]=v+c&l;ar[c]=D+c&l;W[c]=ab(_[c]);y(20,2,7,2,41,2,0,8)
     if i(8+(W[c]>2)):return
    M[k]=W[c]
    if i(10+M[k]):return
    Z[c]+=[k]
   else:
    a0=v&127;M[k]=5 if a0 in(119,127)else 4 if a0&120==120 else 3 if a0&7==7 else ab(v);r[0]+=8
    if i(14+M[k]):return
  for k in B(C):r[0]+=(5406,166,31)[k];a4[k],Q[k],U2[k],U1[k],ag[k]=(f.k0,f.k1,f.k2)[k](b)
  def a7(b,f):
   u();a=f&1;e=[[h(r[0],a)]+[0]*10 for r in b];c=[r[0]if a else 0 for r in b]
   for d in B(1,11):
    j=f>>d&1;u()
    for a in B(C):e[a][d],c[a]=ad(b[a][d],c[a],j)
   return e,c
  V,b3=a7(Q,V);aw,b1=a7(U1,b4);u();P,U=[0]*C,[0]*C
  for k in B(C):
   b=q(q(b1[k],ag[k]),b3[k])^h(0,b2^(O[k]==1));R[k]=b;x=aw[k]+V[k]+[b];r[40]+=S(f.pg)
   for b,az in f.pg:x+=[x[b]^x[az]]
   P[k]=[x[o_]for o_ in f.po];U[k]=[[0]*4,(x[45],x[6],x[20],x[3],x[25],x[58],x[67],P[k][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]+[[1,1]]
  F=lambda a,b,c:q(q(a,b),c);K=lambda a:[a>>j&1 for j in B(19)];L=lambda a,b,c:h(a,c)if b is None else q(a,b);a5=lambda b,c,d,a:(w(b^s,a^s)if c else w(b,a))if not d else j(b,a^s)if c else j(b^s,a)
  def aa(c,b,J,C,a,v,y,f,i,z,A,B,G,H,I,K,u):a=w(a,J);D=t(11,y,C);j=h(p(14,v),c);k=t(14,h(e[4],c),j);l=t(15,z,k);a=w(a,h(p(15,q(G,k)),c)^s);E,d=o(12,f,D);x,n=o(13,i,E);a=w(a,q(x,j)^s);m=t(16,A,l);a=w(a,p(16,F(H,d,l))^s);r=t(17,B,m);a=w(a,h(p(17,F(I,n,m)),c)^s);g[0][b]=w(w(a,h(p(18,q(r,K)),c)^s),q(u,d)^s);g[5][b]=f;g[6][b]=i;g[11][b]=d;g[12][b]=n
  def Y(b):c=t(7,e[0],b);h,d=o(8,e[1],c);i,f=o(9,e[2],h);a,g=o(10,e[3],i);return a,d,f,g,w(X,p(11,q(J,a))^s)
  z=lambda c,a,b:(j if c else w)(a,b)
  def a8(c):d=lambda k,a,b:z(c[k],a,b);return d,lambda k,a,b:(d(k,a,b),h(b,c[k])),lambda k,a:h(a,c[k])
  def a6(X,an,ao,ap,a,aj,ak,D,a4):
   nonlocal t,o,p;t,o,p=a8(X)
   for b in 0,1:
    ab=h(0,b);r=h(e[5],X[7]^b);al,y,M,B,am=Y(r);g[9][b]=y;g[10][b]=M;Q=q(e[7],y);E=q(e[8],M);J=q(e[9],B);Z=q(e[11],y);ad=q(e[13],y);S=q(G,w(A^s,y));ag=F(H,y,M);ae=q(e[14],M);_=F(e[17],M,B);M=q(e[19],B);ah=q(e[18],B);v=F(e[10],B,D)if a else q(e[10],B)^s
    for C in 0,1:
     d=b<<1|C;R=X[3]^C;x=an[C];l=ao[C];m=ap[C];n=N=O=0
     if a:
      W=a5(v,R,b,D)
      if not R:u(3);f=z(x,Q,W);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(W,x),h(f,l),h(c,m)
      else:V=ak if C else aj;f,i=T(Q,x,V>>4&1,W,D);c,j=T(E,l,V>>5&1,f,D);y,k=T(J,m,V>>6&1,c,D);K=q(y,r)^s
      g[7][d]=i;g[8][d]=j;g[13][d]=h(v,R^b)
     elif R==b:n=x^b;i=None;f=Q if n else ab;u(4*a4);c,j,y=(z(l,E,f),h(f,l),0)if n else(E if(N:=l^b)else ab,None,N^1);O,k,K=(y:=m^b,None,q(J,r)^s if y else h(r,b^1))if y else(0,h(c,m),q(z(m,J,c),r)^s);g[7][d]=h(0,n);g[8][d]=j if n else h(0,N);g[13][d]=v^s
     else:u(4*a4);f=z(x,Q,v);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(v,x),h(f,l),h(c,m);g[7][d]=i;g[8][d]=j;g[13][d]=v
     B,V,a1=(q(Z,y:=q(i,k)),q(_,y),q(S,w(A^s,i)))if i is not None else(L(h(Z,n),k,O),L(h(_,n),k,O),q(S,A^s)if n else S);U=lambda a:L(a,i,n);P=lambda a:L(a,j,N);y=lambda a:L(a,k,O);aa(b,d,am,al,K,B,U(ad),P(ae),y(M),U(e[15]),P(e[16]),y(e[20]),P(ag),V,P(ah),U(I),a1)
  def a9(v,j,u,p,t,m,f,h,d,k,l,n):c,i,o=(q(d,m),q(k,f),q(l,h))if n else(m,f,h);b=lambda a,r:q(a,r)if n else a;g[7][j]=c;g[8][j]=i;aa(v,j,u,p,t,b(q(e[11],c),l),q(e[13],c),q(e[14],i),q(e[19],o),b(e[15],d),b(e[16],k),b(e[20],l),F(H,m,i),b(F(e[17],f,o),d),b(q(e[18],h),k),b(I,d),q(G,w(A^s,c)))
  def ac(F,E,G):
   nonlocal t,o,p
   if G:r[40]+=4
   for a in 0,1:
    v=K(E if a else F);t,o,p=a8(v);d=w if a else j
    for b in 0,1:k=b<<1|a;i=h(e[5],v[7]^b);C,A,B,c,D=Y(i);l=b==a;g[13][k],u,(x,y,z)=(f:=q(e[10],c)^s,q(d(q(e[9],c),n:=d(q(e[8],B),m:=d(q(e[7],A),f))),i)^s,(h(f,a^1),h(m,a^1),h(n,a^1)))if l else(q(e[10],c),h(i,b^1),(0,0,0));a9(b,k,D,C,u,A,B,c,x,y,z,l)
  t=o=p=e=g=X=A=G=J=H=I=0
  for c in 0,1:
   if not(x:=Z[c]):continue
   am,V,ao=_[c],ar[c],W[c];a=K(am);r[0]+=2;u(30-4*(ao>2));ai,ak,aj=h(0,a[1]),h(0,a[2]),h(0,a[1]^a[2])
   for k in x:
    e=P[k];g=U[k];X=a4[k];g[2:5]=[[ai]*2,[ak]*2,[aj]*2];A=h(R[k],b:=a[0]);G=q(w(A,h(e[22],b)),h(e[23],b^a[1]));J=h(e[6],b);H=h(e[12],b);I=h(e[21],b)
    if ao<3:a6(a,*[(a[w_],V>>w_&1)for w_ in(4,5,6)],0,0,0,0,0)
    else:ac(am,V,1)
  def ax(m):
   nonlocal t,o,p,e,g,X,A,G,J,H,I;e=P[m];g=U[m];X=a4[m];_=M[m];N,a,b,c,i=U2[m];W=q(a,b)^s;a=s,N,a,b,w(W,N)^s,W,s,c,0,i,w(i^s,w(c,W)^s);u(2);C=s if E&3==3 else N if E&3 else 0
   for L in B(2,11):Z=E>>L&1;r[18]+=1;r[40]+=2*(6!=L!=8);C=(s if Z else C)if L==6 else(C if Z else 0)if L==8 else(C|a[L])if Z else C&a[L]
   f=C;y(20,2,7,2,41,2);ak=q(e[22],f)
   def S(b,g):u(2);r[0]+=1;a,d,i,j,k,c=(R[m]^s,ak^s,e[23],e[6]^s,e[12]^s,e[21]^s)if b else(R[m],ak,q(e[23],f),e[6],e[12],e[21]);return a,q(w(a,d),h(i,b^g)),j,k,c
   def a0(b,a,c,d):u(c);r[0]+=1;e=lambda y,v:h(f if y else 0,v);return e(c,b),e(d,a),e(c^d,b^a)
   def a1(a,b,f):c,e,d=a0(b,f,a,a&b);g[2:5]=[[c]*2,[e]*2,[d]*2];g[14]=[a^1,a^1]
   if _<4:
    a=_==3;d=K(v);A,G,J,H,I=S(d[0],d[1]);u(13);a1(d[0],d[1],d[2]);b=c=0
    if a:b=v^v+1&l;c=D^D+1&l;y(20,2,17,2,41,2)
    a6(d,*[(d[i],D>>i&1)for i in(4,5,6)],a,b,c,f,1)
   elif _==4:r[7]+=1;u(25);a=v&1;b=v>>1&1;A,G,J,H,I=S(a,b);a1(a,b,v>>2&1);ac(v,D,0)
   else:
    r[7]+=1;u();z=v,D;C=v^v+1&l,D^D+1&l;y(20,2,17,2)
    for n in 0,1:
     d=K(z[n]);k=K(C[n]);A,G,J,H,I=S(d[0],d[1]);g[2][n],g[3][n],g[4][n]=a0(d[1],d[2],k[1],k[2]);g[14][n]=not k[1]|k[2];t=lambda j,a,c:an(a,d[j],k[j],c,f);o=lambda j,a,c:T(a,d[j],k[j],c,f);p=lambda j,a:au(a,d[j],k[j],f);L=p(7,e[5])
     for x in 0,1:a=x<<1|n;b=h(0,x);c=L^b;N,i,j,O,Q=Y(c);u(2);V,b=(V:=h(q(e[10],O),d[3]^x),b if d[3]==x else V)if not k[3]else(h(b:=F(e[10],O,f),d[3]^x),a5(b,d[3],x,f));b,W=o(4,q(e[7],i),b);b,Z=o(5,q(e[8],j),b);b,_=o(6,q(e[9],O),b);g[13][a]=V;a9(x,a,Q,N,q(b,c)^s,i,j,O,W,Z,_,1)
  [ax(k)for k in B(C)if O[k]>1];return U,Q,U2
 y(39,28,38,28,41,30);n=0;a9=K and[a-b for a,b in zip(K,bm)]
 def ac(z,G,T,Z,ax,_,b,b1):
  nonlocal n;y(0,29,8,1,29,11,33,14);W=f.b_[b]
  if not(b:=aq(b,W,Z,_)):return 1
  an,U0,U2=b
  for a9 in B(W):
   h=an[a9];b=h[1];J1,J2=b[1]^b[2],b[3]^b[4]^b[5]^b[6];r[2]+=2;r[0]+=4;V=[(h[2][t]&1)<<1|h[3][t]&1 if h[14][t]else 4 for t in(0,1)]
   for l in B(4):
    o=l&1;S=l>>1;b3=h[0][l];s=V[o]
    for d in B(4):
     am=d<<6;K=b3>>am&e;U()
     if not K:continue
     r[20]+=1;a[20+(s>3)]+=1;r[34]+=18+4*(s>3);v=(h[5][l]^b[0])>>am&e;w=(b[7]^h[7][l]^h[9][S]^h[11][l])>>am&e;k=(J2^h[8][l]^h[10][S]^h[12][l])>>am&e;H=(h[6][l]^J1)>>am&e;I=h[13][l]>>am&e;j,d,p=(-(s>>1),-(s&1),-(s>>1^s&1))if s<4 else(h[2][o]>>am&e,h[3][o]>>am&e,h[4][o]>>am&e);x=(v^j)&w^k^p;C=(H^d)&k^I^d;K&=~(x|C)&e;U()
     while K:
      y(34,1,35,1,36,1);b0=(K&-K).bit_length()-1;K&=K-1;r[20]+=1;a[22]+=1;j=sum(((U0[a9][x]>>am&e)>>b0&1)<<x for x in B(11));d=sum(((U2[a9][k]>>am&e)>>b0&1)<<(1,2,3,7,9)[k]for k in B(5));p=_+(ap[o]<<11|di(d))&a2;y(1,1008,0,186,10,2,28,1);j=dg(j,Z,p,S);X=ax-R(j)&A;y(29,2,33,1,0,21,41,1)
      if not c3(X,0):U();continue
      d=f.ik(d>>1&7|d>>4&8|d>>5&16);r[0]+=67;q=j-Z&A;j=(X+q&A)>>30;d=f.a3f((o<<6|o<<5)+(d<<2|j));r[0]+=392;N=16 if d>>8 else 8;d&=g
      if i(23+(N>8)):return 1
      y(33,2,37,1,31,1,8,4+(N>8),41,2,0,21*(1+(N>8)));bc=f.a3t(d);bd=f.a3t(d+1&g)if N>8 else 0
      for d in B(N):
       u();m=(bc if d<8 else bd)>>((d&7)<<5)&A;L=m+ae&A;d=ao-F(O[1],O[0],m)&A;P=q+d&A;y(33,4,29,11,30,1,0,1,41,2)
       if(P^L)&a3 or F(O[0],m,q)-E(Q[0],L,P)&A!=b1:continue
       if i(25):return 1
       d=T+(O[1]-J(O[0])-F(O[0],m,q))&A;j=G+(O[0]-J(m)-F(m,q,T))&A;bf=Q[0]-O[0]-j-D(L)-E(L,P,d)-M[8]&A;y(33,11,29,15,0,21,41,1)
       if not c3(bf,1):continue
       if i(26):return 1
       y(33,420,29,596,30,35,0,14,41,28,42,2);Y,av=cv(z,G,T,q,m);c.gt1+=Y==1;c.gt2+=Y==2;c.vf+=Y<1
       if Y and be(z,av):c.m0=c.m0 or(c.mb,av);c.cf=1
       return 1
      U()
  return 0
 def ai(f,m,S,v,A,H,e,c,k):
  n=(e&7)-7;b=n<0;n&=7;a=[0]*15;W=e>>3&1;y(33,13,29,10,0,4,41,2);a[3]=h(z[0],W^b);j=s*b if W^b else z[0]
  for b in B(4,9):a[b],j=L(z[b-3],j,e>>b&1,1)
  l=j;Z=(e>>9&15)-7;t=Z-1;D=Z<0;G=t<0
  for b in B(9,13):a[b]=X(Z>>b-9&1,t>>b-9&1,l)
  j=X(D,G,l);a[13],j=L(z[6],j,e>>13&1,1);a[14],g=L(z[7],j,e>>14&1,1);U=n+(H&7);j=U&7;l=[0]*15;N=H>>3&1;u(2);l[3]=h(a[3],N^(U>=8));R=s*(U>7)if(U<8)^N else a[3]
  for b in B(4,15):l[b],R=L(a[b],R,H>>b&1)
  Y=R;af=q(g,Y);K=q(a[3],a[14]);M=q(a[4],g);_=q(a[5],g);a2=q(a[6],g);T=q(l[10],af);d=[q(l[b+6],l[b+11])for b in B(4)];at=q(a[13],d[0]);au=q(K,d[1]);av=q(M,d[2]);p=dk+A+1+(F(n,f,m)&7)+(E(j,S,v)&7)+(~n&7)&31;I=a[3]^s;o=a[4]^s
  for t,b,A,G in(3,8,a[3],l[3]),(4,16,a[4],l[4]):
   for D,Q,j in(f>>t&1,m>>t&1,A),(S>>t&1,v>>t&1,h(G,S>>t&1^1)):
    u(2)
    if D==Q:p=p+b*D&31
    elif b==8:I,o=C(I,o,j)
    else:o=q(o,j)
  if c&127>=8 and 8<=k&a0<=1022:
   r[0]+=4;u(8);b,f,m,j,l=(n>>2^c>>7)&1,c>>8&1,k>>10&1,k>>11&1,k>>12&1;b3,ax,b9,b0,b1,O=a4(h(at,b^m),h(au,f^j),h(a[13],b),h(K,f),h(d[1],j),p^(k>>14&1)<<4,I,o);r[0]+=3;u(4);b=(c>>9^(c-1&1)^1)&1;P=lambda v,f:(h(v,f),h(v,f^1));ba,bj,t=P(M,b),P(av,b^l),P(T,k&1);bd,D=h(d[2],l),h(d[3],k>>13&1);b6=O>>2&1;N,P,Q=zip(*(a5(b3,bj[m],ba[m],bd,ax,b9,b6,b0,b1)for m in(0,1)));b=O>>3&1;O=(O>>4^b)&1;f,j,R,V=c>>10&1,c>>11&1,c&127,[0]*8
   for G in B(4):m=G&1;A=R-G;v=A-1;y(8,1,0,3,41,4);l=h(a[5],(A>>1^f)&1)if A&1 else h(_,(f^1-(v>>1&1))&1);v,A=(a[6],(A>>2^j)&1)if A&3 else(a2,(j^1-(v>>2&1))&1);l,J=a1(l,D,v,t[m],P[m],Q[m]);J=h(J,O^A);l=w(N[m],h(l,b^1));V[G]=w(l,J);V[G+4]=w(l,J^s)
   return V
  def bk():
   Q=[]
   for U in B(8):
    y(41,3,8,1,9,1,20,5,17,6,0,2,7,2);c=(e>>15)-(65528|U)&x;k=c-1&x;F=not(c^k)&2;C=not(c^k)&4;z=c&127;f=c+(H>>15)&x;G=f+1&x;J=f-1&x;A=not(G^f|J^f)&31744;R=S=0;N=(n>>2^c>>7)&1;O=c>>8&1;P=(c>>9^k&1^1)&1;W=f>>10&1;Z=f>>11&1;l=f>>12&1;u(14 if z and A else 2+(8 if z else 6)+5*A);r[0]+=3*(z>0<A);i=(h(a[13],N),h(K,O),h(M,P),h(a[5]if F else _,((c>>1 if F else k>>1&1^1)^c>>10)&1),a[6]if C else a2)if z else((t:=[X(c>>b+7&1,k>>b+7&1,g)for b in B(5)])and(h(q(a[13],t[0]),n>>2&1),q(K,t[1]),q(h(M,k&1^1),t[2]),q(h(a[5],c>>1&1)if F else h(_,k>>1&1^1),t[3]),q(h(a[6],c>>2&1)if C else h(a2,k>>2&1^1),t[4])));R=z and(((c>>2 if C else k>>2&1^1)^c>>11)&1)<<4;c=h(T,f&1);j,S=([h(d[b],f>>10+b&1)for b in B(4)]+[c],(f>>14&1)<<4)if A else((j:=w(g^s,Y),k:=w(g,Y^s),[(u(3),q(d[b]if b<4 else c,h(0 if not((D:=(G^f)>>(E:=b+10)&1)|(L:=(J^f)>>E&1))else af if D&L else j if D else k,f>>E&1)))[1]for b in B(5)],u())[2],0);c,f,k=(h(at,N^W),h(au,O^Z),h(av,P^l))if z and A else(q(i[0],j[0]),q(i[1],j[1]),q(i[2],j[2]));l=p^R^S;m,v=a1(i[3],j[3],i[4],j[4],I,o);c,V,f,m,v,l=a4(c,f,i[0],i[1],j[1],l,m,v);c,m,v=a5(c,k,i[2],j[2],V,f,l>>2&1,m,v);u(2)
    if l>>3&1:m^=s;l^=16
    Q+=[w(c,w(m^s,h(v,l>>4&1)))]
   return Q
  return 0 if i(0)else bk()
 B0=[];g0=0;p0=0
 def _f():
  nonlocal n,g0,p0
  if i(1):return
  a=S(B0);q=((1<<a)-1)*_1;r[40]+=32*(a<16);d=[sum((B0[d][9]>>5+b&1)<<d for d in B(a))for b in B(25)];m=_r(_S(d),a8);r[11]+=653;r[40]+=_g16
  for p in B(32):
   s=m[p]&q;r[5]+=1;u()
   if not s:continue
   t=_1_ if p>>4 else _0;Y=p&15
   for d in 0,64,P,192:
    h=s>>d&e;r[34]+=1;r[4]+=1;u()
    if not h:continue
    while h:
     r[7]+=1;u()
     if not p0 and i(2):return
     p0=(p0 or 8)-1;r[8]+=1;o=h&-h;h^=o;o=d|o.bit_length()-1;f=o>>4;Q,l,T,K,M,N,O,L,U,j,W,cv_=B0[o&15];w=(j-(v[f]<<5)&a2)>>5;o=w|Y<<25;y(34,2,35,1,36,1,31,15,29,1,33,1);u()
     if i(5):return
     X=(j&a2)<(w<<5);k=t(o);z=R(k)>>5&ay;C=k>>5&ay;y(0,256,29,1,3,1,25,2,24,1);u()
     if(z-C&ay)==w:
      V=(j>>30)-(((k>>5^k>>16)&3)-(k>>30)-(z<C)&3)-X&3;u()
      if not(V^V>>1)&1:
       if i(6)or i(7):return
       y(19,3,0,2,41,1)
       if Z(20,21,22):return
       _=V<<30|9240596|(173+v[f]&g)<<5;G=j+l+k+W&A;o=N+G-K-M&A;H=-J(G)-F(G,l,L)-O-D(o)-E(o,T,U)&A;I=ab-k&A;b5=I-H&a2;c.mb=cv_
       if ac(Q,l,G,H,I,b5,f,_):
        g0=cv_;x=sum(_1<<d for d in B(a)if B0[d][11]is cv_);h&=~(x>>d&e);s&=~x
        for o in B(p+1,32):m[o]&=~x
        y(40,32,30,16,41,16)
     r[4]+=1;u()
  B0.clear()
 def ag(b):
  nonlocal n;y(41,2,22,1,21,4,0,2)
  if Z(1,4):return
  b=[b&A,W&A,W>>32&A,970735620,*pz(),W>>64&A]+[0]*7;Q=ak(b9,b);r[42]+=1;L,X,i,d,S,N,c,c=Q;e,c,f,w=ch(Q);U=d-e&A;k=f-Y&A;m=c+Y-w+az&A;o=N+M[2]&A;p=L^X;q=L&X;s=S^N;d=(w>>15)-65528&x;e=d+(U>>15)&x;y(29,14,33,18,20,2,15,3,41,3)
  if not(c:=ai(L,X,S,N,c,U,w,d,e)):return
  for d in B(8):
   y(21,1,19,1,0,1,41,1);t=c[d]
   for e in B(8):
    O=t>>(e<<5)&A;aa()
    while O:
     f,O=a7(O,32,33,29);f=((f:=e<<5|f)&63)<<3|f>>6<<13|d<<15;l=w-(az|f)&A;T=l+U&A;g=J(l);h=l&p|q;j=m+f+g+h+D(T)+(T&s^N)&A;y(29,8,27,3,33,4,12,1,41,1,22,1);a[4]+=1;B0.append((Q,l,T,g,h,i,o,L,S,j,k,b))
     if len(B0)==16:
      _f();u()
      if n or g0 is b:return
     aa()
 for al in B(at):
  if n or ag(al):break
 r[7]+=1;u()
 if not n and B0:_f()
 r[39]+=27;y(0,P,13,P,15,P,16,P,40,P,41,24);return c
def ch(k):d,l,i,n,e,m,g,j=k;f=J(d)+F(d,l,i)&A;h=-f-j-D(e)-E(e,m,g)-M[0]&A;b=g+M[1]&A;c=cr-db-cs-h+b&A;a=b-c&A;return f,c,a,cs-a&A
def c8(s=8,t=8,w=0):
 c,d,h=[],[],[]
 for i in B(20):
  b=1 if i<8 else 2
  if(b==1 and S(c)>=s)or b==2 and S(d)>=t:continue
  o=17178+i*16;u=sum((_AB0[o+j>>5]>>((o+j&31)<<3)&255)<<8*j for j in B(16));v,f,m,n,o=u&65535,u>>16&65535,u>>32&A,u>>64&A,u>>96&A;j,q=divmod(v,24576);u=cu(j);e=[q,j,0,970735620,*u]+[0]*8;g=ak(b9,e);k,k,k,p=ch(g);l=p-(az|(f&63)<<3|f>>6<<13)&A;r,a=cv(g,l,m,n,o);assert r==b;(c if b==1 else d).append((a[8],a[9],a[10],a[11]))
  if w:h+=[(b,e,a,ax(a))]
 return c,d,h
def a1(b,e):c=e^b;a=e&s;d=c>>1;return(-1,0)if(c&1)or(a^s)&(d^b)else(a,d&a)
_B4=[]
def cz(bj,a,b2,d0,d2,d3,cr,cs):
 C=[a-b&A for a,b in y(a5,U)];c,d=bg(a4,C);g,h=bg(a4,a5);a,b=0xCC19E60C,0xF9983C0F
 if not _B4:
  for V,d_,e_ in(a,an,cq),(b,ba,bb):
   x_=[];M=0
   while not(n(M,d_)==e_ and x_.append(M))and(M:=M-V&V):0
   _B4.append(x_)
 b4,b7=_B4;c5,c6,c7,c8=S(b4),S(b7),~a&A,~b&A;ay=lambda d,e,c,b:(a:=a1(b,c))[0]>=0 and not(a[1]^e)&a[0]&d;k=[0]*24;[f(k,a,j,l[16+j])for j in B(4)for a,l in((0,c),(2,d),(4,g),(6,h))];[f(k,8,j,C[j])or f(k,12,j,a5[j])for j in B(16)];w(k,16,L[234]);w(k,17,L[235]);b3={m:[0,0,.0,0]for m in b2};r=0,0,0
 def d1(P,v,L):
  h=[(b,a)for b in v if(a:=ck(b))]
  for a in b2:
   x=ah(f"{bj}|c{P}|m{a}");c=x.getrandbits;w=x.random;k=b3[a];k[3]+=1;n=0;y=8 if a<2 else 12 if a==5 else 32
   for b,(g,O,E)in h:
    for Q in B(y):
     if a in(1,5):i,d,e,f=(d3,d2)[a==1][Q]
     else:
      i=b4[al(w()*c5)]|c(32)&c7;e,f=C[10:12]if a==3 else(cs,cr)[a<4][c(4)]
      if a in(2,6):
       t=c(11);r,G,K,G=d0;N=c(19)
       for u in B(19):r^=K[u]*(N>>u&1)
       d=(az|(t&63)<<3|t>>6<<13)-r&A
      else:d=b7[al(w()*c6)]|c(32)&c8
     if cl(g,O,E,i,d,e,f):
      j=b[:];c9(j,i,d,e,f)
      if be(Z(j,16,4)[::-1]+Z(j,19,4)[::-1],Z(j,8,16)):n+=1
   k[0]+=n;k[2]+=n/(S(v)*y)*2.**L
 for a,(b,t,E,_,bz)in W(ac):
  N=lambda x,m:(x&s,(m^x)>>1&(x&s));ab=((*N(b,3<<30),b),)+(r,)*5;N=ad[:3],ad[3:6],(*N(t,bp),t),r,(*N(E,3<<30),E),(_,bz,0);E=24+200*(not a);bm=b==a3;b=ah(f"{bj}|c{a}");b9=b.getrandbits;t=[k[:]for _ in B(E)];b0=.0
  for c in B(18,24):
   a2=(H,768,768,32,P,16)[c-18];g=[];o=.0;h=c<23;I,X,T=N[c-18];bs,bv,cx=ab[c-18];z=c-12;bn,bu,bo=ab[c-17]if h else r;c0,c2,c1=N[c-17]if h else r;cj=D(T)
   for i,G in W(t):
    e=lambda b,i:K(G,b,i);c3,_,aw,m,cv,_=b6(G,c)
    if c>18 and(cv or m or c<22 and e(12,c-5)-e(8,c-5)+U[c-14]+R(e(12,c-13))-R(e(8,c-13))&A):continue
    if(v:=(vq:=a1(aw,T))[0])<0 or((Q:=vq[1])^X)&v&I:continue
    if c==18:bx,aq=e(2,5),e(0,5);Y=I|524320|v;a0=X|bx&524320|Q;ce,cg=a1(m,cx);ar=a3*bm;cf=bs|ce|83952640|ar;ch=bv|cg|aq&(83951616|ar)|(aq>>21&1)<<10
    else:Y,a0=I|v,X|Q
    b1=~Y&A;p=2.**-Y.bit_count();O,cw=(O_:=b5(G,c+1),e(6,z-3)-e(2,z-3)+O_&A)if h else(0,0)
    if c>18 and O:continue
    ai,aj,ap,bc,cy,ak,bw,bd=(e(q,z-j)for q in(4,0,6,2)for j in(1,2));cn,cp,cm,co,ca,cb=cy^ak,bw^bd,ai^aj,ap^bc,ai&aj,ap&bc
    for _ in B(a2):
     u=b9(32)&b1|a0
     if h:
      d=u+c3&A
      if c==18:
       if d&cf!=ch or not(d>>7^d>>19)&(d>>9^d>>18)&1:continue
       l=u+aw&A;q=d+m&A;av=D(l)-D(u)+J(q)-J(d)
      else:l=u^T;q=d;bl=D(u);av=(bl^cj)-bl
      if cw+av+(ak^l&cn)-(bd^u&cp)+(ca^q&cm)-(cb^d&co)&A or not(ay(bn,bu,bo,(F:=bt(G,z+1,d,u,q,l,O))[2]+F[3]-F[0]&A)and ay(c0,c2,c1,F[2])):continue
     g+=[(i,u,p)];o+=p
   if not g:break
   b0+=lg(o/(E*a2));mw=lambda i,u:(w(x_:=t[i][:],c,u),x_)[1]
   if h:
    x=[];bk=o/E;cu=b.random()*bk;au=.0;j=0
    for c4 in B(E):
     ct=cu+c4*bk
     while au+g[j][2]<ct and j+1<S(g):au+=g[j][2];j+=1
     x+=[mw(g[j][0],g[j][1])]
    t=x
   else:t=[mw(i,u)for i,u,_ in g]
  else:d1(a,t,b0)
 return b3
def _c9(m,n,u,d,v):
 p,y,c,s,p,p=h(m)
 for b in B(16):s(d,b,c(u,b))
 for b in B(16,39):s(d,b,c(d,b-16)+R(c(d,b-15))+c(d,b-7)+V(c(d,b-2))&A)
 e,g,i,o=a(m,n);f,j,k,l=a(m,n,4)
 for r in B(39):t=l+D(f)+E(f,j,k)+M[r]+c(d,r)&A;w=J(e)+F(e,g,i)&A;l,k,j,f,o,i,g,e=k,j,f,o+t&A,i,g,e,t+w&A
 q=0;b=0
 for x in e,g,i,o,f,j,k,l:q|=(x+c(n,b)&A)<<(b<<5);b+=1
 y(v,q)
def bs(m,n,o,q,d,b,i,p):
 f,f,c,g,f,f=h(m)
 for e in B(4):g(d,i+e,c(n,e));g(b,i+e,c(o,e))
 a=i+3
 while a>=4:l=c(d,a-1);j=c(b,a)-c(d,a)+J(l)+F(l,c(d,a-2),c(d,a-3))&A;g(d,a-4,j);k=c(b,a-1);g(b,a-4,c(b,a)-j-D(k)-E(k,c(b,a-2),c(b,a-3))-M[a-4+p]-c(q,a-4)&A);a-=1
b3=2,9,15,3,10,16;b4=13,26,19,14,27,20;ci=7,7,7,6,6,6;d0=H,1536,1536,32,P,16
def bk(a):
 b=0
 while a>>32:b+=32;a>>=32
 for c in 16,8,4,2,1:
  if a>>c:b+=c;a>>=c
 return b
def i(g):f=a7(g,31);b=f&e;c=f>>64&e;d=f>>P&e;a=f>>192&e;h=b+a&e;k=c<<17&e;d^=b;a^=c;c^=d;b^=a;d^=k;a=(a<<45|a>>19)&e;j(g,31,b|c<<64|d<<P|a<<192);return h>>32&A
def h(c):return lambda w:a7(c,w),lambda a,v:j(c,a,v),lambda b,i:K(c,b,i),lambda b,i,v:f(c,b,i,v),lambda b,i:bi(c,b,i),lambda b,i,v:c1(c,b,i,v)
def bt(n,a,g,j,d,f,o):c=lambda b,i:K(n,b,i);h=c(0,a-4);p=c(2,a-4);e=c(4,a-4);m=c(6,a-4);k=h+p+D(j)+E(j,c(2,a-2),c(2,a-3))&A;l=e+m+D(f)+E(f,c(6,a-2),c(6,a-3))&A;return-h+J(g)+F(g,c(0,a-2),c(0,a-3))&A,k,l-k+o&A,-e+J(d)+F(d,c(4,a-2),c(4,a-3))&A
def b5(b,a):return V(K(b,12,a-2))-V(K(b,8,a-2))+(K(b,12,a-7)-K(b,8,a-7))+U[a-16]+(R(K(b,12,a-15))-R(K(b,8,a-15)))&A
def b6(d,e):c=lambda b,i:K(d,b,i);a=e-12;g=b5(d,e);h,k,f,j=bt(d,a,c(0,a-1),c(2,a-1),c(4,a-1),c(6,a-1),g);return h,k+M[e]&A,f,f+j-h&A,g,j
def w(h,d,e):c=lambda b,i,v:f(h,b,i,v);k,m,n,p,o,l=b6(h,d);a=d-12;c(2,a,e);j=e-m&A;c(8,d,j);c(0,a,e+k&A);g=e+n&A;c(6,a,g);c(12,d,j+o&A);c(4,a,g+l&A)
def cj(b,c,d,e,a,f):return f-c-D(a)-E(a,e,d)-M[11]&A,a-b&A
def c4(a):
 b=0
 while a:a&=a-1;b+=1
 return b
def ck(f):c=lambda b,i:K(f,b,i);d=*a(f,0,8)[::-1],*a(f,2,8)[::-1];e=*a(f,4,8)[::-1],*a(f,6,8)[::-1];g=V(c(8,22))+c(8,17)&A;h=V(c(12,22))+c(12,17)&A;n=V(c(8,23))+c(8,18)&A;o=V(c(12,23))+c(12,18)&A;l=d[7]+D(d[4])+E(d[4],d[5],d[6])+M[24]&A;m=e[7]+D(e[4])+E(e[4],e[5],e[6])+M[24]&A;j=J(d[0])+F(d[0],d[1],d[2])&A;k=J(e[0])+F(e[0],e[1],e[2])&A;return 0 if(m+h+k+bb+an-l-g-j&A)else(d,e,(g,h,n,o,c(8,19),c(12,19),l,m,j,k))
def c9(a,g,h,c,d):
 for e,i in W((g,h,c,d)):f(a,8,8+e,i)
 for b in B(23,15,-1):f(a,8,b-16,K(a,8,b)-V(K(a,8,b-2))-K(a,8,b-7)-R(K(a,8,b-15))&A)
 bs(a,0,2,8,16,19,16,0)
def cl(a0,a1,y,t,h,e,k):
 B,H,K,N,l,o,P,z=a0;C,I,L,O,m,p,Q,z=a1;S,T,U,W,X,Y,a2,a3,Z,_=y;s=R(h);i=S+s+t&A;j=T+(s+bb&A)+(t+an&A)&A;a=a2+i&A;c=a3+j&A;b=a+Z&A
 if b!=c+_&A:return 0
 d=N+a&A;f=O+c&A;r=R(e);u=U+r+h&A;v=W+(r+cd&A)+(h+ba&A)&A;a=P+D(d)+E(d,l,o)+M[25]+u&A;c=Q+D(f)+E(f,m,p)+M[25]+v&A;q=F(b,B,H)
 if a+q&A!=c+F(b,C,I)&A:return 0
 G=a+J(b)+q&A;g=K+a&A;n=L+c&A;w=V(i)+X+R(k)+e&A;x=V(j)+Y+R(k+aa&A)+(e+bq&A)&A;a=o+D(g)+E(g,d,l)+M[26]+w&A
 if a!=p+D(n)+E(n,f,m)+M[26]+x&A:return 0
 return i,j,u,v,w,x,b,G,d,g,a
def c2(f,x,y,p,n,q,o):
 m,m,d,r,m,m=h(f);bs(f,0,2,x,p,n,4,12);bs(f,4,6,y,q,o,4,12);j,g,t,z=a(f,n);k,i,v,C=a(f,o)
 if(j>>30&1)or k!=j^a3 or i!=g-D(j)+D(k)+U[9]&A or c4(g^i)!=8:return-1,0
 w=v-t-(D(i)-D(g))-U[10]&A;l=(g^i)&A;e=0
 while 1:
  if E(i,k,e)-E(g,j,e)&A==w:
   for c,u in(p,n),(q,o):
    for b in B(3,-1,-1):r(c,b+4,d(c,b))
    for b in B(3,-1,-1):s=d(c,b+3);r(c,b,d(u,b)-d(c,b+4)+J(s)+F(s,d(c,b+2),d(c,b+1))&A)
   return e,l
  e=e-l&l
  if not e:return-1,0
def cm(d):
 e,e,c,g,e,e=h(d)
 for b in B(16):
  if b<8:g(8,b,0);g(12,b,0)
  else:g(12,b,c(8,b)+U[b]&A)
 if n(c(8,12),U[12])!=-aa&A:return 0
 for b in B(4):g(10,b,c(8,12+b));g(14,b,c(12,12+b))
 s,e=c2(d,10,14,16,18,20,22)
 if s<0:return 0
 f,m=c(16,4),c(20,4);p,q,i,r=a(d,18);t,u,j,k=a(d,22)
 if c(16,6)!=c(20,6)or c(16,7)!=c(20,7)or(f>>30&1)or m!=f^a3 or k-r&A!=D(j)-D(i)+E(j,u,t)-E(i,q,p)+U[11]&A or a(d,16)!=a(d,20):return 0
 w(d,16,c(C+1,6));w(d,17,c(C+1,7))
 if c(4,4)-c(0,4)&A!=bp or c(6,4)-c(2,4)&A!=256 or c(4,5)!=c(0,5)or c(6,5)-c(2,5)&A!=cc:return 0
 e,e,o,l,e,e=b6(d,18);return(not o)&(l==3<<30)
def k(b):a=aw[b+10];c=a&s;return c,(a^aw[b])>>1&c,a
def a9(h,j):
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
def d1(D,E,q,s,n,L,J,e):
 F,M,O=k(q)if e==3 else k(n)if n>=0 else(1<<28|H,aw[46],0)if n==-2 else(0,0,0);G,N,P=k(s)if e==3 else(0,0,0);j=1;C=0
 for c in B(32):
  a=lambda z:z>>c&1;f,g,l,m,K,y,x,I=a(D),a(E),a(q),a(s),a(L),a(F),a(G),a(J);p=A=0
  for b in 0,1:
   if not j>>b&1:continue
   for u in 0,1:
    if y and u:break
    d=a(M)if y else I^u;i=d^a(O)
    for v in(0,1)if e==3 else(0,):
     if e==3:
      if x and v:break
      r=a(N)if x else v;h=(i if g else r^a(P))-(d if f else r)-b
     elif e==0:h=(g&m|i&(g^m))-(f&l|d&(f^l))-b
     elif e==1:h=(m if g else i)-(l if f else d)-b
     else:h=(g if i else m)-(f if d else l)-b
     if h&1==K:
      o=1 if h<0 else 0
      if not p>>o&1:p|=1<<o;A|=(b<<1|d)<<(o<<1)
  j=p;C|=A<<(c<<2)
  if not j:return-1
 b=0 if(j&1)else 1;t=0;c=31
 while c>=0:w=C>>(c<<2)+(b<<1)&3;t|=(w&1)<<c;b=w>>1;c-=1
 return t
def cx(a,c,p,f,q):
 l=f&s;r=(f^p)>>1&l;j=J(f);m=j&s;t=(j^q)>>1&m
 for b in B(32):a[c+b]=0
 def k(b,h):
  while b:
   d=bk(b);e=a[c+d]
   if e:b^=e>>1;h^=e&1
   else:
    f=b<<1|h
    for g in B(32):
     if a[c+g]>>d+1&1:a[c+g]^=f
    a[c+d]=f;return
 for b in B(32):
  if l>>b&1:k(1<<b,r>>b&1)
  if m>>b&1:k(1<<(b+2&31)|1<<(b+13&31)|1<<(b+22&31),t>>b&1)
 n=e=0
 for d in B(32):
  h=a[c+d]
  if h:n|=(h&1)<<d
  else:
   i=1<<d
   for o in B(32):
    g=a[c+o]
    if g and g>>d+1&1:i|=1<<o
   a[c+34+e]=i;e+=1
 a[c+32]=n;a[c+33]=e
def bl(a,b):
 d=a[b+32];e=a[b+33];f=i(a)
 for c in B(e):
  if f>>c&1:d^=a[b+34+c]
 return d
def _0c(f,ap,an=1<<36,ah=1<<60):
 q=r=ac=K=0;j(f,31,ap&a8|1);o,o,o,G,o,o=h(f);e=aw
 def m(a):
  nonlocal q,K
  if K or q+a>ah:K=1;return 1
  q+=a
 def g(j,a,b,c,d,k,e=1,h=1):return-1 if m(bo)else d1(j,a,b,c,d,k,i(f)if h else 0,e)
 l=lambda fn_,x,d:fn_(x^d)-fn_(x)&A;P=lambda a,b,c,x,y,z:F(a^x,b^y,c^z)-F(a,b,c)&A;L=lambda a,b,c,d:a-J(b)-F(b,c,d)&A;T=lambda t,a,b,c,d,r:t-D(a)-E(a,b,c)-M[r]-d&A
 if m(N):return 0,0,q
 for X in 1,2,4:
  if m(ag):return 0,0,q
  cx(f,200+(X<<6),e[4+X],e[14+X],e[40+X])
 al,ar,_=k(28);am,at,o=k(29);aj,aq,Q=k(0);ak,ad,O=k(1);o,af,R=k(25);o,ae,Z=k(24)
 def ao(k,q,S,a2,t):
  a0,a1,a3=k^e[14],q^e[15],t^_;M=L(a2,S,q,k);a5=e[52]-l(D,t,_)&A
  def a4():
   a1=b^Z;ad=L(j,h,a,d);ab,t,X,Y=e[30:34]
   for K in B(u):
    if(k:=g(c,s,b,a1,23,x))<0:break
    S=k-ad&A
    if P(a,d,S,O,Q,0)!=w or not a9(Y|X|t,a8:=e[57]-l(D,k,Y)&A):continue
    a0=k^Y;ac=L(h,a,d,S)
    for K in B(32):
     if(q:=g(b,a1,k,a0,22,W))<0:break
     if(q-ac^S)>>30&1 or g(q,V:=q^X,21,20,0,a7:=e[58]-l(D,q,X)&A,3,0)<0:continue
     for K in B(H):
      if(r:=g(k,a0,q,V,21,a8))<0:break
      a2=r^t;a6=e[59]-l(D,r,t)&A
      if not a9(t,a6-((r>>30&1)<<30)&A):continue
      ae=T(y,k,q,r,0,12)
      for K in B(u):
       if(N:=g(q,V,r,a2,20,a7))<0:break
       if l(D,N,ab)!=e[60]:continue
       J=a5=0
       while 1:
        if m(64):return 0
        if E(a2,N^ab,J)-E(r,N,J)&A==a6:a5=1;break
        J=J-t&t
        if not J:break
       if not a5 or n(_:=ae-N&A,U[12])!=-aa&A:continue
       if m(I):return 0
       for R,a3,af in(0,b,_),(1,c,T(z,b,k,q,r,13)),(2,o,T(F,c,b,k,q,14)),(3,p,T(M,o,c,b,k,15)):G(2,R,a3);G(6,R,a3+e[24+R]&A);G(8,12+R,af)
       for K in B(v):
        if m(18432):return 0
        G(C+1,7,i(f)&(~am&A)|at)
        if cm(f):return 1
   return 0
  for r in B(v):
   if(j:=g(q,a1,k,a0,-1,e[50],0))<0:break
   p=j+M&A
   if p&(1<<28|H|R)!=e[45]or not a9(e[37]|R,X:=e[53]-l(D,p,e[37])&A):continue
   V=p^e[37];F=L(S,q,k,j)
   for r in B(Y):
    if(o:=g(af,af^R,ae,ae^Z,-2,e[54],2))<0:break
    h=o-F&A
    if E(a3,V,o)-E(t,p,o)&A!=a5 or P(k,j,h,e[14],0,0)!=e[51]or P(j,h,ad,0,0,O)!=e[61]:continue
    z=L(q,k,j,h)
    for r in B(I):
     if(c:=g(p,V,o,o,25,X))<0:break
     a=c-z&A
     if a&ak!=ad or not a9(O|Q,w:=e[62]-l(J,a,O)&A)or g(c,s:=c^R,24,23,0,x:=e[55]-l(D,c,R)&A,3,0)<0:continue
     y=L(k,j,h,a)
     for r in B(N):
      if(b:=g(c,s,24,23,0,x,3))<0:break
      d=b-y&A
      if d&aj!=aq or l(J,d,Q)!=e[63]or P(h,a,d,0,O,Q)!=e[64]:continue
      if m(N):return 0
      W=e[56]-l(D,b,Z)&A
      if not a9(Z|e[33]|e[32],W)or g(a,a^O,d,d^Q,-1,w,0,0)<0:continue
      if a4():return 1
      if K:return 0
  return 0
 while ac<an and not K:
  ac+=1
  if m(Y):break
  w=bl(f,264);a1=w^e[15];p=bl(f,328);a2=p^e[16];a3=lambda ix,tg,r=1:g(p,a2,w,a1,ix,tg,0,r)
  if a3(7,e[48],0)<0 or a3(4,e[49],0)<0:continue
  ai=~(p^w|a2^a1)&A
  def ab(e,h,b,c,d):
   g=ai&(~(b&s)&A)
   for j in B(16):
    if(k:=a3(e,h))<0:return-1
    for j in B(32):
     if m(H):return-1
     a=k^i(f)&g
     if l(J,a,b)==c and d(a)>=0:return a
   return-1
  if(S:=ab(7,e[48],e[17],e[43],lambda x:g(x,x^e[17],p,a2,8,e[47],0,0)))<0 or(t:=ab(4,e[49],e[14],e[40],lambda x:g(w,a1,x,x^e[14],-1,e[50],0,0)))<0:continue
  for o in B(Y):
   if m(N):break
   if P(a7:=bl(f,456),S,p,e[18],e[17],e[16])==e[47]and(V:=t+L(a7,S,p,w)&A)&al==ar and a9(_|e[37],e[52]-l(D,V,_)&A):break
  else:continue
  if K:continue
  r=1
  for a4,a6 in W((t,w,p,S)):G(0,a4,a6);G(4,a4,a6+e[4+a4]&A)
  G(C+1,6,V)
  if ao(t,w,p,S,V):return 1,r,q
 return 0,r,q
def _0a(d,bb,b3=1<<50,au=1<<65,aw=1<<68):
 u=r=x=a0=0;j(d,31,bb&a8|1);p,p,c,g,p,p=h(d)
 def l(a):
  nonlocal r,x
  if x or r+a>aw:x=1;return 1
  r+=a
 if l(Y):return 0,0,r
 b0,aj=c(C,12),c(C,13);bd,al=c(C,8),c(C,9);ay,bc=cj(c(C,6),c(C,7),*a(d,C,8))
 while a0<b3 and not x:
  if a0&63==0:
   for ab in 0,1:
    o=0
    while o<16 and not l(Y):
     s=i(d)
     if bz(s)if ab==0 else c0(s):g(36+(ab<<1),o,s);o+=1
   o=0
   while o<16 and not l(Y):
    Q=i(d)&(aj^A)|b0&aj;an=ay-Q&A
    if q(an):
     ax=bc-D(al)-E(al,bd,Q)-M[10]&A
     while not l(Y):
      am=ax-(i(d)&(1<<30^A)|Q&1<<30)&A
      if bf(am):g(40,o,am);g(42,o,an);o+=1;break
   if l(N):break
   for e in B(4):k=c(36+(e<<1),0);g(8,8+e,k);g(12,8+e,k+U[8+e]&A);g(12,12+e,c(8,12+e)+U[12+e]&A)
   w(d,16,c(C+1,6));w(d,17,c(C+1,7))
  b=0;H=1
  while b>=0 and not x:
   if H:
    if l(v):break
    f=18+b;m=f-12;ah=b+b+b;S,T,b1=ad[ah:ah+3];V,p,z,a2,aq,p=b6(d,f);G,O=a1(z,b1);aa=b5(d,f+1)if b<5 else 0;Z=G>=0 and not(O^T)&G&S and(b==0 or not(aq or a2 or aa or f<22 and c(12,f-5)-c(8,f-5)+U[f-14]+R(c(12,f-13))-R(c(8,f-13))&A))
    if Z and b==0:
     ai,b7=a1(a2,a3)
     if ai<0:Z=0
     else:az,a6=c(2,5),c(0,5);ac=S|524320|G;ae=T|az&524320|O;g(30,0,0x45010400|ai);g(30,1,a3|b7|a6&0x45010000|(a6>>21&1)<<10)
    else:ac,ae=S|G,T|O
    if not Z:b-=1;H=0;continue
    ar=c(4,m-3)+c(6,m-3)-c(0,m-3)-c(2,m-3)+aa&A if b<5 else 0;at=c(0,m-3)-c(4,m-3)&A if b<5 else 0
    for e,y in W((d0[b],~ac&A,ae,V,z,ar,at,a2)):g(24+b,e,y)
    H=0
   k=24+b
   if l(64):break
   if(ak:=c(k,0))<=0:b-=1;continue
   if l(v):break
   g(k,0,ak-1);f=18+b;m=f-12;t=i(d)&c(k,1)|c(k,2);V,z=c(k,3),c(k,4)
   if b<5:
    n=t+V&A
    if b==0 and(n&c(30,0)!=c(30,1)or not(n>>7^n>>19)&(n>>9^n>>18)&1):continue
    y=t+z&A;_=n+c(k,7)&A;K,L=m-1,m-2
    if c(k,5)+D(y)+E(y,c(6,K),c(6,L))-D(t)-E(t,c(2,K),c(2,L))+(J(_)-J(n)if b==0 else 0)+F(_,c(4,K),c(4,L))-F(n,c(0,K),c(0,L))+c(k,6)&A:continue
    b4,p,a9,b8=bt(d,m+1,n,t,_,y,b5(d,19)if b==0 else 0);X=b+b+b+3;b2,p=a1(a9+b8-b4&A,0);ag,be=a1(a9,ad[X+2])
    if b2<0 or ag<0 or(be^ad[X+1])&ag&ad[X]:continue
   if l(I):break
   w(d,f,t)
   if b<5:b+=1;H=1;continue
   if l(N):break
   if not(bg:=ck(d)):continue
   b9,ba,av=bg
   for bh in B(P):
    if l(I):break
    s=i(d);af=s&15;ao,ap,a4,a5=c(36,s>>4&15),c(38,s>>8&15),c(40,af),c(42,af)
    if not cl(b9,ba,av,ao,ap,a4,a5):continue
    if u+2>au or l(bo):return 0,u,r
    c9(d,ao,ap,a4,a5)
    for e in B(4):g(C+12,e,c(16,3-e));g(C+12,4+e,c(19,3-e))
    for e in B(16):g(12,e,c(8,e)+U[e]&A)
    _c9(d,C+12,8,C+5,C+10);_c9(d,C+12,12,C+5,C+11);u+=2
    if a7(d,C+10)==a7(d,C+11):return 1,u,r
  a0+=1
 return 0,u,r
def cn(e,d):
 c=0
 for b in B(32):a=d&bi(e,0,b)>>32;a^=a>>16;a^=a>>8;a^=a>>4;a^=a>>2;a^=a>>1;c|=(a&1)<<b
 return c
def _ab(r,L=1<<24):
 e=0;K,K,c,d,l,s=h(r)
 def o(a):
  nonlocal e
  if e+a>L:return 1
  e+=a;return 0
 if o(ag):return 0,0,e
 for a in B(32):
  k=1<<32+a
  for b in B(32):k|=(R(1<<b)>>a&1)<<b
  s(0,a,k)
 for g in B(32):
  if o(N):return 0,0,e
  for w in B(g,32):
   if l(0,w)>>g&1:break
  i=l(0,w);s(0,w,l(0,g));s(0,g,i)
  for a in B(32):
   if a!=g and l(0,a)>>g&1:s(0,a,l(0,a)^i)
 D=cn(r,1028);v=0
 for m in B(32):
  if 142874118>>m&1:continue
  if o(I):return 0,0,e
  z=1<<m|(4 if m==19 else I if m==31 else 2 if m==29 else 0);d(8,v,z);d(11,v,cn(r,z));v+=1
 if o(u):return 0,0,e
 for a in B(5):
  k=((1028^D)>>a&1)<<24
  for b in B(24):k|=((c(8,b)^c(11,b))>>a&1)<<b
  d(14,a,k)
 C=a=0
 for b in B(24):
  if a>=5:break
  for q in B(a,5):
   if c(14,q)>>b&1:break
  else:continue
  i=c(14,q);d(14,q,c(14,a));d(14,a,i)
  for f in B(5):
   if f!=a and c(14,f)>>b&1:d(14,f,c(14,f)^i)
  d(15,a,b);C|=1<<b;a+=1
 x,E=1028,D
 for j in B(5):
  p=c(15,j)
  if c(14,j)>>24&1:x^=c(8,p);E^=c(11,p)
 t=0
 for b in B(24):
  if C>>b&1:continue
  y,F=c(8,b),c(11,b)
  for j in B(5):
   if c(14,j)>>b&1:p=c(15,j);y^=c(8,p);F^=c(11,p)
  d(16,t,y);d(19,t,F);t+=1
 for n in B(19):
  if o(I):return 0,0,e
  H,J=c(16,n),c(19,n)
  for A in B(n):H^=c(16,A);J^=c(19,A)
  d(G+18,n,H);d(G+21,n,J)
 return x,E,e
def co(g,b,h,a,y,D,A,x,C):
 p,s,l,i,n,d=h&1,h>>1&1,h>>2&1,g-1,0,0;c=lambda z:z>>b&1;o=lambda j:ci[j]>>g&1
 for j in B(6):
  if o(j)and b3[j]<b<=b4[j]:n|=(h>>3+d&1)<<j;d+=1
 u,w,r,t=c(y),c(D),c(A),c(x);q=w^a^p;k=r|a if c(O[0])else r&a;m=t if c(Q[0])else q
 if not 1^k^m^s^c(C):return-1
 e=u^a^l
 for j in B(6):
  if o(j)and b4[j]==b:
   f=n>>j&1
   if e!=(1^f if j<2 else f if j==2 else f^i if j<5 else 1^f^i):return-1
 if b==30 and(e==(g!=0)or q!=t)or b==31 and g and e!=(i!=0):return-1
 v=a&p|(a|p)&w|((1^k)&m|(1^k^m)&s)<<1|(a&l|(a|l)&(1^u))<<2;d=0
 for j in B(6):
  if o(j)and b3[j]<b+1<=b4[j]:v|=(e if b3[j]==b else n>>j&1)<<3+d;d+=1
 return v
def _ak(a,am=16,al=2048,an=256,af=1<<40):
 C=i=b=0;at,ac,ad,ad,g,s=h(a);ap=V(a6[3])
 def c(a):
  nonlocal C,b
  if b or C+a>af:b=1;return 1
  C+=a
 for a4 in B(am):
  if b:break
  a5=9246132+(b1[a4]<<5)
  for ar in B(12288):
   if c(12):break
   ac(ar,0)
  for ah in B(al):
   if c(Y):break
   if not(ab:=q(bw-(u:=K(a,p,ah))&A)):continue
   M=u+ae&A;X=ao-F(O[1],O[0],u)&A;R=-(X-(bc-E(Q[1],Q[0],M)))-ap&A;ai=R&d;x=0
   while x<24 and g(G+12,x)!=ai:x+=1
   if x>23:continue
   for U in B(3):
    if c(Y):break
    v,T=12288,12416
    def a0(c):
     b=3
     for a in B(6):
      if(ci[a]>>U&1)and b3[a]<c<=b4[a]:b+=1
     return 1<<b
    for k in B(a0(32)):s(v,k,1)
    for j in B(31,10,-1):
     for k in B(a0(j)):
      if c(I):break
      Z=0
      for L in 0,1:
       y=co(U,j,k,L,R,X,u,M,a5)
       if y>=0:Z+=g(v,y)
      s(T,k,Z)
     if b:break
     v,T=T,v
    s(12544,0,0);z=1
    while z and not c(I):
     z-=1;W=g(12544,z);a1,k,j=W>>16,W>>4&o,W&15
     if j==11:
      l=g(v,k)
      if l:w=(x<<11)+a1;s(0,w,g(0,w)+((l<<6)+(l<<5)if ab==1 else(l<<5)+(l<<4))+(l<<2))
     else:
      for L in 0,1:
       y=co(U,j,k,L,R,X,u,M,a5)
       if y>=0:s(12544,z,(a1|L<<j)<<16|y<<4|j+1);z+=1
  if b:break
  D=i
  for ag in B(3):
   if i>=25 or c(H):break
   a3=0;e=t+(i<<4)
   for aq in B(16):ac(e+aq,a8)
   for ak in B(an):
    S,J=0,-1
    for w in B(49152):
     if c(32):break
     aa=g(0,w)
     if aa>S:S,J=aa,w
    if b or J<0 or c(P):break
    s(0,J,0);a3+=S;_(a,e,ak,J)
   if b or ag and a3<2200000000:break
   i+=1
  if not(b or c(P)):
   f(a,G+24,a4,i-D<<5|D);e=t+(D<<4);a2=lambda v_:(N,0)if v_==m else(-g(G+12,v_>>11)&d,v_&d)
   for a7 in B(1,i-D<<8):
    if c(P):break
    a9=r(a,e,a7);aj=a2(a9);n=a7
    while n and a2(r(a,e,n-1))>aj:
     if c(P):break
     _(a,e,n,r(a,e,n-1));n-=1
    _(a,e,n,a9)
 return i,C
def bu(r,b,i,k,q,l,M,n,R,u,S=0):
 G,U,V,o,m,H=h(r);c=(1<<i)-1;d=0
 def g(a):
  nonlocal u,d
  if d or u+a>R:d=1;return 1
  u+=a
 def L(x,e):
  nonlocal b,n;z,f=bk(x),bk(e);o(M,n,z<<4|f<<14);n+=1;H(l,b,m(l,z)^m(l,f));p=x|e;j=1<<b
  for a in B(i):
   if c>>a&1 and(f:=G(k+a))&p==p:U(k+a,f^p|j)
  b+=1
 for a in B(i):
  if g(v):break
  if not(s:=m(q,a)):c^=1<<a;continue
  for N in B(b):
   if m(l,N)==s:o(q+16,a,N);c^=1<<a;break
 while c and not d:
  j=0
  for a in B(i):
   if not c>>a&1:continue
   if g(I):break
   if not(x:=G(k+a)):c^=1<<a;continue
   f=x&-x;p=x^f
   if not p:o(q+16,a,bk(f));c^=1<<a;j=1
   elif not p&p-1:o(q+16,a,b);c^=1<<a;L(f,p);j=1
  if j or d:continue
  if g(Y):break
  t=E=J=0;K=1
  for a in B(i):t|=r[k+a]*(c>>a&1)
  while t and not g(Y):
   f=t&-t;t^=f;w=0
   for a in B(i):w|=(c>>a&1 and r[k+a]&f>0)<<a
   if E and not w&w-1:continue
   z=t
   while z and not g(I):
    D=z&-z;z^=D;F=sum(r[k+a]&D>0 for a in B(i)if w>>a&1)
    if F>E:E,J,K=F,f,D
  if not g(I):L(J,K)
 return b,n,u,not d
def dh(a,_,b,Y,s):
 T=lambda b,i,v:f(a,b,i,v);k=23;P=o=0;l=0xFBD64DB4B2015106;h=2200;q=2300;j=2330;K=2400
 def z(a):
  nonlocal s,o
  if o or s+a>Y:o=1;return 1
  s+=a
 def W(b):a[I+((b&b8)>>8)]|=1<<(b&g)
 def C(b,d):
  if a[I+((b&b8)>>8)]>>(b&g)&1:
   for c in B(d):
    if a[h+c]==b:return c
  return-1
 def O(e,d):
  for b in B(d):
   c=C(e^a[h+b],d)
   if c>b:return b,c
  return-1,-1
 for a2 in B(I,1088):
  if z(12):break
  a[a2]=0
 if not z(N):
  for i in B(23):v=1<<i;a[h+i]=v;W(v)
  for c in B(24):V=cp[c];a[q+c]=a[X+c]=V;a[j+c]=c4(V)-1
 while not o:
  U=0;A=-1
  for c in B(24):
   if(d:=a[j+c]):U+=1;A=c if d==1 and A<0 else A
  if not U:return P,s,1
  if z(u):break
  if A>=0:G,J=O(a[q+A],k)
  else:
   y=-1;L=-1000000;m=0
   for i in B(k):
    Z=a[h+i];a0=1<<i
    for D in B(i+1,k):
     if z(ag):break
     M=Z^a[h+D]
     if C(M,k)>=0:continue
     p=a0|1<<D;x=F=0
     for c in B(24):
      d=a[j+c]
      if d and(a[X+c]&p==p or(d==2 and C(a[q+c]^M,k)>=0)or d==3 and O(a[q+c]^M,k)[0]>=0):x+=1;F+=(d<<1)-1
     if x>y or x==y and F>L:y,L,m=x,F,1;a[K]=i<<8|D
     elif x==y and F==L and m<H:a[K+m]=i<<8|D;m+=1
    if o:break
   if o:break
   l^=l<<13&e;l^=l>>7;l^=l<<17&e;n=m;Q=l
   while n<=l>>1:n<<=1
   while n>=m:
    if Q>=n:Q-=n
    n>>=1
   S=a[K+Q];G,J=S>>8,S&g
  w=a[h+G]^a[h+J];t=k;k+=1;a[h+t]=w;W(w);T(_,P,G<<4|J<<14);P+=1;p=1<<G|1<<J;E=1<<t
  for c in B(24):
   d=a[j+c]
   if not d:continue
   R=a[q+c]
   if R==w:a[j+c]=0;T(b,c,t);a[X+c]=E
   elif a[X+c]&p==p:a[X+c]=a[X+c]^p|E;a[j+c]=d-1
   elif d==2 and(r:=C(R^w,t))>=0:a[X+c]=E|1<<r;a[j+c]=1
   elif d==3 and(r:=O(R^w,t))[0]>=0:a[X+c]=E|1<<r[0]|1<<r[1];a[j+c]=2
 return 0,s,0
def _as(D,E=1<<55):
 c=w=q=i=k=t=A=0;S,F,g,o,s,l=h(D)
 def p(a):
  nonlocal c,A
  if A or c+a>E:A=1;return 1
  c+=a
 if p(H):return 0,0,0,c
 for M in B(16):F(M,0)
 k,c,r=dh(D,260,280,E,c)
 if not r or p(I):return i,k,t,c
 for O in B(3):
  V,y,Y=((4,16,7),(4,16,7),(5,24,5))[O];b=1<<V;v=300+(O<<5);N=v+24;U=J=0
  if p(u):break
  for f in B(Y):
   n=0
   for j in B(y):
    P=b1[j]if not O else g(G+24,j)if O<2 else((K:=-s(G+12,j)&d)>>1&7|(K>>7&1)<<3|(K>>9&1)<<4)
    if P>>f&1:n|=1<<j
   for Q,R in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):n^=(n&R)<<Q
   if V==5:n^=(n&m)<<16
   n&=(1<<b)-1;J|=(n&1)<<f;T=n&~1;o(404,f,T);U|=T
  for e in B(b-1,0,-1):
   if(U>>e&1)and e&e-1:U|=1<<(e^e&-e)
  z,x=V,0
  for a in B(V):o(408,1<<a,a);l(48,a,1<<a)
  for e in B(1,b):
   if(U>>e&1)and e&e-1:L=e&-e;o(v,x,1|g(408,L)<<4|g(408,e^L)<<14);x+=1;o(408,e,z);l(48,z,1<<z);z+=1
  for f in B(Y):
   T=g(404,f);C=0
   for e in B(1,b):
    if T>>e&1:C|=1<<g(408,e)
   l(180,f,C);F(X+f,C);o(196,f,m)
  z,x,c,r=bu(D,z,Y,X,180,48,v,x,E,c,0)
  if not r:break
  for f in B(Y):o(N,f,g(196,f)<<1|J>>f&1)
  o(402,O,x);t+=x
 return i,k,t,c
def _0b(e,R,Q=2,P=4096,k=1<<50):
 if k<H:return 0,0,0,0
 f,f,g,d,f,f=h(e);c=256;l=r=s=0;j(e,31,R&a8|1)
 for L in B(Q):
  if c+u>k:break
  for b in B(4):G=g(8,12+b)if L==0 else i(e);d(9,b,G);d(10,b,G+U[12+b]&A)
  if n(g(9,0),U[12])!=-aa&A:c+=256;continue
  c+=12288;m,o=c2(e,9,10,11,13,15,17)
  if m<0:continue
  I,K,w,x=a(e,11);O,T,z,N=a(e,13);y=x-J(w)-F(w,K,I)&A;V=N-x-y-D(z)-E(z,T,O)-M[11]&A;p=o^A;S=0x9E3779B9&p|p&-p;v=t=0
  for f in B(P):
   if c+H>k:return r,s,l,c
   if q(V-((t|m)-y&A)&A):v+=1
   t=(t|o)+S&p;c+=256
  if c+H>k:break
  c+=256
  if v>l:
   l,r,s=v,m,o
   for b in B(4):d(C,b,g(9,b));d(C,4+b,g(11,b));d(C+1,b,g(13,b))
   d(C+1,4,m);d(C+1,5,o)
 return r,s,l,c
def _su(c,e,d=1000000):
 a=0
 for b in B(22):
  if a+64>d:return a
  j(c,C+b if b<16 else G-4+b,0 if b<16 else a7(e,G-4+b));a+=64
 return a
def _s3(a,b,u,E,F,I=1<<19,w=1,J=0,y=0,a9=1<<37):
 K,a3,L,N,z,O=h(a);j=A=i=c=0
 def l(a):
  nonlocal j,c
  if c or j+a>a9:c=1;return 1
  j+=a
 def a4(a,b):
  for c in B(a,b):
   if l(12):return 1
   a3(c,0)
  return 0
 D,f=b,u
 if w and not c and not a4(af,t):
  e,n=af,t
  for M in B(25):
   U,X=2047,0
   for o in B(H):
    if l(Y):break
    g=r(a,n,o)
    if g==m:continue
    p=g&d;k=-z(G+12,g>>11)&d;q=p+k;s=1<<o
    if k<U:U=k
    if k>X:X=k
    for v in B(11):
     if p>>v&1:a[e+v]|=s
     if q>>v&1:a[e+11+v]|=s
    if q>>11&1:a[e+22]|=s
    for C,x in W((1,2,3,7,9)):
     if k>>x&1:a[e+23+C]|=s
    a[e+28]|=s
   if c:break
   a[e+29]=X<<16|U;e+=32;n+=16
 if y and not c:
  c,b=_ss(a,_AB0,2,j,a9);j+=b
  if not c:i=1
 return A,i,j
def _s4(b,k,l=C+46,i=8000000):
 d=0
 if k==0:
  for m in B(C,C+32):
   if d+12>i:return d
   j(b,m,0);d+=12
  return d
 for a in B(27):
  if d+P>i:return d
  d+=128
  if k==1:
   g=K(b,l,a)
   if g>K(b,C,a):f(b,C,a,g)
   c1(b,C+4,a,bi(b,C+4,a)+g)
  else:
   e=c6(K(b,C,a),a)
   if e>c[a]:e=c[a]
   h=bn(e,bi(b,C+4,a))
   if h>aq[a]:h=aq[a]
   f(b,C+14,a,e);bj(b,C+18,a,h)
 return d
def _so(l,b,i,f=1024):
 a=0;d=C+32
 for g in B(4):
  for h in 0,8:
   if a+96>f:return a
   e=0
   for c in B(8):z=h+c;e|=((i if g&1 else b)[z]+(U[z]&-(g>2))&A)<<224-(c<<5)
   j(l,d,e);d+=1;a+=96
 return a
def _dd(n,p,g=0,r=196608,i=c,o=aq):
 b=n.M;g=g or 1239<<53;[bj(b,C,a,0)or bj(b,C+18,a,o[a])or f(b,C+14,a,i[a])for a in B(27)];e=h=k=0
 while e<g:
  if any(av(b,C,a)+K(b,C+14,a)>av(b,C+18,a)for a in B(27)):k=1;break
  l=_rw(n,e,r,i,(),lambda:[((d:=p())if not s else d)>>s&A for s in(0,32,64,96)])
  if l.cf:h=1;_so(b,l.m0[0],l.m0[1]);break
  for a in B(27):bj(b,C,a,av(b,C,a)+l.ev[a])
  e+=1
 return h,e,k
def b7(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def di(b):c,d,e,f,g=(b>>j&1 for j in(1,2,3,7,9));a=1^d^e;return 65|b&14|(1^a&c)<<4|a<<5|b&640|((1^g)&(1^f&a))<<10
def d3(cv):
 j=cg();D=j.M;J=[a-b&A for a,b in y(a5,U)];bk=be(a4,J)|0;a=sum(ac[a][:3]!=ac[b][:3]for a in B(7)for b in B(a+1,7));ao=sum(di(k)==k for k in j.n_);assert bk and a==21 and S(D)==aj and ao==24 and 0<j.su<=a3;bo=[];_P=lambda s:not(s&0x8841200 or(s>>1^s>>29|s>>2^s>>19^1|s>>10^s>>31^1)&1)
 for s in cv["trials"]:
  b4=s["trial"];b8=None
  if not b4:
   bf=ah(f"alg|{s['seed']}");Y=al=0;bb=bf.randrange;w_=j.B_[1]
   for s in B(16):
    U_=[((R(d)>>5)-(d>>5)&ay,d,d>>24&1|d>>25&2|d>>26&4|d>>28&8)for _ in B(16)for k in[bb(1<<19)]if[d:=w_,*(d:=d^K(D,G+21,b)*(k>>b&1)for b in B(19))]];ot=j._r(_S([sum(((n+b1[w]&ay)>>b&1)<<w for w,(n,_,_)in W(U_))for b in B(25)]),a8)
    for w,(n,d,g_)in W(U_):
     f0=0;s0=R(d)
     for s in B(32):g,q_=((j._p0,j._0),(j._p1,j._1_))[s>15];I=n|(r_:=s&15)<<25;o=q_(I);I=ot[s]>>w*17&1 and g(I);s=R(o);eq=(s>>5)-(o>>5)&ay==n;Y+=eq and(I>0)!=(_P(s)and not(s^o)&31);f0|=I and o==d and r_==g_
     al+=f0 and _P(s0)and not(s0^d)&31
   assert not Y and al==H;e=[0]*aj;_,q=h(e)[2:4];s=1<<28;[q(C+1,E,J[E])or q(C+3,E,a5[E])or E<8 and q(C,E,a4[E])for E in B(16)];I=_c9;I(e,C,C+1,C+5,C+10);I(e,C,C+3,C+5,C+11);bl=(e[C+10]==e[C+11])|0;at,df=bg(a4,J);bt,bx=bg(a4,a5)
   def a9():[q(8,12+a,J[12+a])or[q(b,a,c[16+a])for b,c in((0,at),(2,df),(4,bt),(6,bx))]for a in B(4)];q(C+1,6,L[234]);q(C+1,7,L[235])
   a9();bs=cm(e);I=bf.getrandbits;V,W2=I(H),I(H);e4=10**4;x,bz,bu=_0c(e,V,1<<20,s);au=bz==1 and 0<bu<=s and _(0,3)!=at[19]and _(C+1,6)!=L[234];x,I,bw=_0c(e,V,8,e4);a9();cr,ct,cu,x=_0b(e,V,2,N);b9=ct==z and cr&z==b0&z and Z(e,C,12)==bv(a6+O+Q)and cu>=1;u=(bs and au and not I and 0<bw<=e4)|0;ad=[]
   for I in V,W2:a9();ck,c5,x=_0a(e,I,X,e4,1<<36);I=Z(e,C+12,8);u&=ck and c5>=2 and _(C,0)==a6[0]and T(I)!=a4 and(am:=Z(e,8,16))!=(br:=Z(e,12,16))and be(I,am)and br==ax(am);ad+=[I]
   I,c4,d7=_0a(e,V,4,2,N);u&=ad[0]!=ad[1]and not(I|c4)and 0<d7<=N;b5=_rw(j,0,8,c);[f(D,C+46,k,b5.ev[k])for k in B(27)];I=_s4;ai=0<I(D,0)+I(D,1)+I(D,2)<=8*10**6 and 0<I(e,1,C+46,200)<=200 and all(K(D,C+14,k)==(bq:=min(c[k],c6(b6:=b5.ev[k],k)))and av(D,C+18,k)==min(aq[k],bn(bq,b6))for k in B(27));an,bp=j.B_[:2];I,dd,db=_ab(e);dc=I==an and dd==bp and db<=1<<24 and e[G+18:G+24]==D[G+18:G+24]
   def _z(a,b):e[a:a+b]=D[a:a+b]
   I=_su(e,D)==1408;_z(t,400);cs,d8,cq=_s3(e,an,bp,G+18,G+21,0,1,0xd83d38,64);I&=not cs and d8 and e[af:af+800]==D[af:af+800]and e[p:p+H]==D[p:p+H]and e[G:G+12]==D[G:G+12]and cq<=1<<37;_z(p,H);c9,c8=_ak(e,2,4,4,s);x,ca=_ak(e,1,1,H,N);cb={r(D,t,l)for l in B(H)};s=c9>=2 and _(G+24,0)*_(G+24,1)and 0<c8<=s and 0<ca<=N and all(r(e,t,l)in cb if l<4 else r(e,t,l)==m for l in B(H));_z(G+24,2);d0=_as(e,v)[3];cc,cd,ce,cz=j.p_;a2=[1<<i for i in B(23)];[a2.append(a2[da]^a2[de])for da,de in j.pg];ae=sum(S(b3)<=c1 and([a7:=[R_>>i&1 for i in B(ch)]]+[a7.append(cf(Y_&3,a7[Y_>>4&a0]^Y_>>2&1,a7[Y_>>14&a0]^Y_>>3&1))for Y_ in b3])and sum(1<<b for b,o in W(cl)if(o&1 if o>>1==m else a7[o>>1]^o&1))==(b1[R_]if not ag else j.b_[R_]<<5|j.s_[R_]if ag==1 else(k:=j.n_[R_])>>1&7|k>>4&8|k>>5&16)for ag,((b3,cl),(ch,ci,c1))in W(y(j.l_,((4,16,38),(4,16,29),(5,24,64))))for R_ in B(ci));s=dc and s and not cc and cd==63 and 0<ce<=123 and T(a2[i]for i in j.po)==cp and ae==56 and 0<cz<=1<<55 and 0<d0<=v;bh=_so(e,[0]*16,J);aa=1
   for P in B(N):
    for M in j.n_:F=(P|M if P&1 else M&P)>>1&1;[F:=g|F if b==6 else F&g if b==8 else F|M>>b&1 if g else F&M>>b&1 for b in B(2,11)for g in[P>>b&1]];aa&=F==P+M>>11
   assert bl&u&s&b9&I&ai&aa and bh<=1024;b8=dict(y("sfs_ok sfs_sram disjoint_21 mem_words nk5_ok_24 lut3_ok_56 rsl_262k_fails rsl_ok_256 csb_2048_ok p0_core_s1_ok p0a_live_ok adv_sram_ok p0b_ok p13_ok p4_exact_ok s13_aux".split(),(bk,bl,a,S(D),ao,ae,Y,al,aa,au|0,u|0,s|0,b9|0,I|0,ai|0,bh)))
  bo+=[b7(b4,b8)]
 return bo
def d4(p):
 n,n,e=c8(8,8,1);j=[]
 for r in p["trials"]:
  b=r["trial"];f=g=h=None
  if b<S(e):i,k,a,o=e[b];s=lambda z:''.join('%08x'%v for v in k+z);f,g=s(a),s(o);c,d,l,m=bz(a[8])|0,c0(a[9])|0,bf(a[10])|0,q(a[11]);assert c&d&l and m==i;h={"tier":i,"f8":c,"f9":d,"f10":l,"f11_tier":m}
  j+=[b7(b,h,f,g)]
 return j
def ca(D):
 f=cg();J=[];N=D["experiment_id"][-1]=="d";m=_rw
 def j(e,a):d=df(e,a.ev);return d,sum(a>b for a,b in y(a.c,d))
 for E in D["trials"]:
  w=E["trial"];l=None
  if not w:
   if not N:d=m(f,10000,Y,c);P,n=j(Y,d);a,u=(sum(abs(a-b)for a,b in y(x,z))for x,z in((d.c,L[149:]),(d.ev,L[122:])));assert not(n|a|u|d.vf|d.ca)and d.gt1==5 and d.gt2==5;l=dict(y("win_id n_cvs cdiff_l1 ediff_l1 thm41_viol verif_fail good_t1 good_t2 gates thm41_ub".split(),(10000,Y,a,u,n,d.vf,d.gt1,d.gt2,d.gates(),sum(a*b for a,b in y(P,L[274:])))))
   else:g=ah("nat|"+E["seed"]).getrandbits;o=g(48);A=[g(32)for _ in B(4)];d=m(f,o,Y,c,A);b,i=j(Y,d);assert not(i|d.vf|d.ca)and d.ok and d.gt1+d.gt2 and 25000<=(a:=d.ev)[4]<=42000 and 22000<=a[5]<=48000 and 2500<=a[7]<=6000;n=[max(bm[k]+1,e>>13)for k,e in W(c)];h=m(f,o,32,n,A);b,Q=j(32,h);q=all(a<=b for a,b in y(h.ev,n))|0;z=lambda:g(H);n=_dd;b,o,p=n(f,z,2,8,c,aq);F_=[e+100 for e in c];b,b,b=n(f,z,4,16,c,F_);v=all(av(f.M,C,k)<=F_[k]for k in B(27))|0;assert not(Q|h.vf|p)and h.ca&q&b&v and o==2;l=dict(y("nat_cvs nat_t1 nat_t2 nat_a0 nat_rsl_hit nat_claw nat_viol tight_abort tight_ok drv_wins drv_halt drv_ok".split(),(Y,d.gt1,d.gt2,a[4],a[5],a[7],i,h.ca,q,o,b,v)))
  J+=[b7(w,l)]
 return J
def d5(i):
 g=ah("w1011|"+i).getrandbits;l,j=cj(O[2],O[3],Q[0],Q[1],Q[2],Q[3]);a,b=[],[]
 while S(a)<16 or S(b)<16:
  c=g(32)&(~z&A)|b0&z;f=l-c&A;d=q(f)
  if(d==1 and S(a)<16)or d==2 and S(b)<16:
   k=j-D(Q[1])-E(Q[1],Q[0],c)-M[10]&A
   while not bf(e:=k-(g(32)&~(1<<30)|c&1<<30)&A):0
   (a if d==1 else b).append((e,f))
 return a,b
def d6(p):
 k=p["experiment_id"];j=[];f=[0]*aj;r,A,s=_ab(f);t=r,A,Z(f,16,19),Z(f,19,19);a={"1":(1,),"3":(0,2,3),"6":(4,6),"5":(5,)}[k[-1]];u,v,s=c8(8*(1 in a),12*(5 in a));m=-78-(a[0]>3);o=2+6*(S(a)<2)
 for i in p["trials"]:
  l=i["trial"];g=None
  if not l:
   q=k+"|"+i["seed"];y,z=d5(q);h={d:[0,0,.0,0]for d in a}
   for w in B(o):
    x=cz(f"{q}|r{w}",0,a,t,u,v,y,z)
    for d in a:c,e=h[d],x[d];h[d]=[c[0]+e[0],c[1]+e[1],c[2]+e[2]/o,max(c[3],e[3])]
   g={"disjoint_cars":7}
   for d in a:b=h[d];n=round(lg(b[2]),5)if b[2]else-999.;assert not b[1]and b[0]>1<b[3]and m<=n<=m+6;g|={f"m{d}_hits":b[0],f"m{d}_alive":b[3],f"m{d}_vf":b[1],f"m{d}_log2":n}
  j+=[b7(l,g)]
 return j
def main():import json,sys;a=json.load(sys.stdin);b=a["experiment_id"];c={"a":d3,"s":d4,"y":ca,"d":ca}.get(b[-1],d6)(a);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
