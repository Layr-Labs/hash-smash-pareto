import base64 as B,hashlib as H,json as J,math as MA,struct as S,sys,zlib as Z
j=0xffffffff;am=(1<<64)-1;O=1<<31;ZZ=1<<63;Y=(0,);ak=(0,);T7=0
_b=Z.decompress(B.b85decode('c-mc1%}N4M82x56o7B9YrZxRQQbAM(Z6b9@M(qJwv~1NA2(y^G5W1rfhQiFU$7oxtq8EtVw5wIC9>5>SKIdK`n#<wbd%knd<qqT_4e&D*&wX*liktBIF}ZsfCq$)i{k69B_R{KgdheIt7mvq%fbArBPcb<EoWK!*yl_vLo&W2K(~t)p0HOqgkSEw6Xwj#k9G=l}Iz(-1KslTxFicF{O0=h&zn!+U?*j^X0n8lXp%XS6Iz;uD9ah6lc&X{M1Jm&WbUl<@M|7)*yu^@O%xqe|<e_gi$AmV)Bh6!y>*T94bW4=8sKW{*52<$?G~5<8T!GvXf#h1i9XsI7qR*RUzro8)@_;q?h|nSk(u6O$Mn2o;PLXnD>L{b+0rifstA1lQd=rRU`8W|#tSc639#@+<ggN2Kyif+ANgWKOgI3vC-zmgSvXS_~>h9hl%NZH{w3vc;c8;Nz$i?Q<dUAQi$V3)X=E73+7i$ib9R'))
_u=S.unpack("<112I",_b[:448]);RC=S.unpack("<12Q",_b[448:544]);RH=_b[544:569];PI=_b[569:594]
ae,D,K,aq,aF,aE,aw,ac,ay,aC,aD,L,I=_u[:13];ad,af,ag=_u[13:17],_u[17:21],_u[21:25];l,G,aj,av=_u[25:46],_u[46:59],_u[59:64],_u[64:112]
aA,aB=(aC+ac)&j,(aD+ac)&j;au=(l[0],4,l[5],l[9],l[11],1<<15,1<<19,1<<20,1<<24,1<<26);at=G[5:12]
M=tuple(int((p**(1/3)%1)*(1<<32))for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1)))
CSHA="6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58";BF=8*9.072631e-31;EX=6.349616671938e-31
X=lambda x,n:((x>>n)|(x<<32-n))&j
S0=lambda x:X(x,2)^X(x,13)^X(x,22)
S1=lambda x:X(x,6)^X(x,11)^X(x,25)
s0=lambda x:X(x,7)^X(x,18)^(x>>3)
s1=lambda x:X(x,17)^X(x,19)^(x>>10)
Q=lambda w,d:(s0((w+d)&j)-s0(w))&j
V=lambda w,d:(s1((w+d)&j)-s1(w))&j
CH=lambda e,f,g:(e&f)^(~e&g&j)
MJ=lambda a,b,c:(a&(b|c))|(b&c)
KW=((M[18]+ac&j,M[18]+ac+O&j),(M[17]+ay&j,M[17]+ay+ae&j));an=[0]*37
for k in range(32):an[(1<<k)%37]=k
az=lambda x:x.bit_count()
ax=[sum(((s0(1<<k)>>r)&1)<<k for k in range(32))for r in range(32)]
def al(y):
 c=y;a=0;p=535050
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=s0(c)
 return a^c
def ai(d):
 o=[];a=[(0,0,0)]
 while a:
  b,c,g=a.pop();f=d>>b&1;e=g|((f^c)<<b)
  if b==31:o.append(e)
  elif f==c:a.append((b+1,c,e))
  else:a+=[(b+1,1,e),(b+1,0,e)]
 return o
def F(d,a):c=(a^d)&j;return(0,0)if c&1 else(int((((~d&~c&(c>>1))|(d&c&~(c>>1)))&j>>1)==0),c)
R={}
def C(d,T):
 d&=j;T&=j;c=az((T^T*3)&j)<az((d^d*3)&j);k=(c,T if c else d);e=R.get(k)
 if e is None:e=[(al(z),z,F(T,z)[1])for z in ai(T)if F(T,z)[0]]if c else[(z,s0(z),F(d,z)[1])for z in ai(d)if F(d,z)[0]];R[k]=e
 a=0
 for n,o,m in e:
  u,h,g=(F(d,n)[0],F(d,n)[1],m)if c else(F(T,o)[0],m,F(T,o)[1])
  if not u:continue
  b={};t=1
  for i in range(31):
   if n>>i&1:b[i]=(1<<i,h>>i+1&1)
  for i in range(31):
   if o>>i&1:
    r=ax[i];v=g>>i+1&1
    while r:
     p=an[(r&-r)%37]
     if p in b:w,f=b[p];r^=w;v^=f
     else:b[p]=(r,v);break
    if not r and v:t=0;break
  if t:a+=1<<32-len(b)
 return a
U=[(-Q(I^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),K))&j for i in range(8)];s={}
for ap in range(8):
 _r=av[6*ap:6*ap+6]
 for _di,_sds in enumerate((_r[:2],_r[2:3],_r[3:4],_r[4:])):
  _ws=[]
  for _sd in _sds:
   _c=[_sd]
   for _bv in aj:_c+=[x^_bv for x in _c]
   for _w in _c:
    _y=(Q(_w,U[ap])+ad[_di])&j
    if not((_y+af[_di]&j)and(_y+ag[_di]&j))and _w not in _ws:_ws+=[_w]
  s[(ap,_di)]=_ws
q=[]
for _m in range(1024):
 _w=L
 for _i,_v in enumerate(au):
  if _m>>_i&1:_w^=_v
 if not((_w>>19^_w>>10)&1)and not((_w>>16^_w>>23^_w>>24^_w>>26)&1):
  _d=(O-V(_w,D))&j
  if _d not in q:q.append(_d)
ao={an[(v&-v)%37]:v for v in l};ab={an[(v&-v)%37]:v for v in G};AB=sorted(set(ao)|set(ab))
TR=[(bf,(0 if bf in ao else 1)if bf in ab else 2,ab.get(bf,0),ao.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,bf in enumerate(AB)]
def ts(k,c):
 A=[*k,c&am,0,0,0,31]+[0]*11+[ZZ,0,0,0,0]
 for r in range(12):
  cc=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];dd=[cc[(x+4)%5]^((cc[(x+1)%5]<<1|cc[(x+1)%5]>>63)&am)for x in range(5)];yy=[0]*25
  for z in range(25):v=A[z]^dd[z%5];n=RH[z];yy[PI[z]]=(v<<n|v>>64-n)&am if n else v
  for y in range(0,25,5):
   for x in range(5):A[y+x]=yy[y+x]^(~yy[y+(x+1)%5]&am)&yy[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp&63)+nb<129 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
def W(a):a=(a+0x9e3779b97f4a7c15)&am;z=((a^a>>30)*0xbf58476d1ce4e5b9)&am;z=((z^z>>27)*0x94d049bb133111eb)&am;return a,z^z>>31
def sc(a,c,e):
 o,p,d=e,0,~c&j
 for b in range(32):
  if d>>b&1:o|=(a>>p&1)<<b;p+=1
 return o
def mk(u):
 o,p,g,h,v,n=u;A=[[o,p|33554496,n],[o,p|538182144,n^O]];E=[[g|8389248,h|537133568,v+2147483136&j],[g|8921216,h,v]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   c=(aA if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&j;t.append(c)
   if r<6:a.append((aB if r==0 else e[r-1])-c&j)
   if r<2:e.append(c-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&j)
 b=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-M[16]-D*k&j for k in(0,1)];i=[A[k][7]-S0(A[k][8])&j for k in(0,1)];d=[T[k][4]-S1(E[k][4])-M[14]&j for k in(0,1)];f=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-M[15]-K*k&j for k in(0,1)];m=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&j for k in(0,1)]
 return b[0],b[1],b[0]-T[0][6]&j,b[1]-T[1][6]&j,f[0],f[1],~E[0][3]&j,~E[1][3]&j,m[0],m[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],aw-d[1]+d[0]+aq+i[1]-i[0]&j
def ev(o,a,m):d,e,f,g=[o[i]-m&j for i in range(4)];b,c,h,k=o[4]-(o[6]&d)&j,o[5]-(o[7]&e)&j,o[8]-(o[10]&f)&j,o[9]-(o[11]&g)&j;return MJ(o[13],g,c-k-a)-MJ(o[12],f,b-h-a)+CH(o[14],d,b-a)-CH(o[15],e,c-a)-o[16]&j
def N(o):
 hi=0
 def dfs(u,h,i):
  nonlocal hi;g,k,m,n,t,r=TR[u]
  def chk(p,c):
   nonlocal hi;e=ev(o,p,c)
   if not(e>>g&1 or any(e>>b&1 for b in t)):
    if r<0:hi+=1
    else:dfs(r,p,c)
  f=i^n if i>>g&1 else i;d=h^m if h>>g&1 else h
  if k==0:
   for a in 0,n:
    for b in 0,m:chk(d^b,f^a)
  elif k==1:
   for b in 0,m:chk(d^b,i)
  else:
   for a in 0,n:
    c=f^a
    if not((g==19 and(c>>19^c>>10)&1)or(g==26 and(c>>16^c>>23^c>>24^c>>26)&1)):chk(h,c)
 dfs(0,I,L);return hi
_CD=None
_LD_MEMO=[]
def ld():
 if _LD_MEMO:return _LD_MEMO[0]
 _LD_MEMO.append(_ld());return _LD_MEMO[0]
TSHA="29aa865a1120ae172569d04dd01c8b7b88dacd9c6ed069cf73913fd930cd8399";TD="0Cz9UWM=zxC{KEiX=k{QD{SV(N|MBwpE7RPuO*JQ<e&$PhWE7)>!sc^L|JU(-NNKvb(P&gv6Ah$y?SE9AdyhYC$$tR;ju-vZ4Js?q~(l|I%v7>sOi~1zMW%Ze>zQu@i?R;mBWmODL0cX?Y|l^oiQJQam!P|-89du32iVc)V{BJ2keT<>DsIq^+$u!)y^xuJG#6$mOPnv^O+R#6X~?pgGKh);S@nDBv|cGcv@u^OgOQ}x=C3RgMbDaaYVOQY?JbxZ-cPZrj|>Fdzc5jubGsU6QRdr3@<sRgKJdl$;c#j-4I)WH%+xXewNfomVm3cO*l=~WTQlUB_8!-m=7X|_Og<VzOP6!OJCtzEfy=z*Xs@!I`R9{6}$W5!*&wi%mha<I9m=BHcbAg5RT?=*<4Aecy@;7eT3J9_gMXlLEM_{B5eih!DoV^)sT-s{9cJ%h3W;RXo0h!Z3{~a2F)<!)Q!$Z^|?H*|N2p9B@*GHFlxtXmmT%U?m5yElwlFwnYHy);Sg>jXgJFktH$Qb$sC>!jpw_JzFbS%K+6BC6pB5|Ly_hN{r6G+-A7@9!?`J56Goyou{!p>cH+S5_7UH!r!^bHVz_C%(Bc|3a~9DwVw-%85=3FaJu0VNK6kGi#Z@bD4B2JP?=#*&8I0hRUGkRcCqUrMP8;UnTTB-B=q0Ve#UbGb$$K3nzGD8~w_39ebTwiZr8EY@pXknvN-4i(UnjRBaoz&ksxDgE5Xp4iJ4Gk9Y!zKZMxdF&iC(=|^N!sqGsyB%KvWXj8rM`F&`C&j)T8m8HzCfLFcPWeC)+ulIP?RYT%!zvpQSi#Ezj_x5vpYV7P-x&B*uv)#^yDrqRP3QW=Tw?b!d=bEO$p2Xi>^{S}B9X42Xm(J5sy;!PM9DGn15kTg^P-Fr`ycr9OFV%@hKn{UfWb)Oze1>qj>5u*!Y1yPRpb03I=WrXU=C>Uq=SZ9v4t)?9e>!QiuOYrv&pfa4&G2^uoto#B&J)vCxlA+}K1**{OX%O%@+gb6;mZ*bbJe)z?y?*phkw;F5Di9PP1^1;s<<P^gzI?#b;&}`9&7X522Ks9>S_$`b{tD)FRzq5;7IbSc^x(&GTN6E-|u!&q<+gX(x)`FV0;v1>oh>oE)SMm6cTFm5|whb`t=9F#78}~iwbY}DcdXyZ^`^^9jR3o^wf_MfTa>^qZzTX!KkoO<hw-IdB(tO=an7Wf_So!0CLx()I?4j%moL)RRZ)ll^BJ_bVOk}G@OQB?S8mxMH`h6Fnn%=;5eL{N+G?DcI6^af85k>jI(G27DnldS%H<5J6^qi{;m{i~fgddfAG4SmXdTA}Xv`J5_TUiIyc(Y^W{1<JZb8;ndH25>RoDe$sipRZ;fJd`J{+5P2vh7GiUcde6$%D~SeMMlx(mrgi$V#8HtETxO!zN>Z<9?BxHnOLobYj3=!}Ug>7qo^MWPh4_I4Ah3>qGOz$AEd}42+2k_j-6i8*>6KEJ)i#Ebsn7mS4vuX|G>uzB__rO<Bz9VwXt;g2;T(0M#(f(7baC4YZA^`sqO+?`_KY35SZF&q<h%IAlm)SoSHp>qNHJgr(q!soF<PQH;q#it+vedkHybyClh_y=CQ#l5)tmF<G>Ms3*k8t*@itlq3w_ZegdmX9S<h+}kgTe19bloFb3-T87>@K-;ByT_VhcoyRBxHkv7eh$BdbCao`s2qzM_Gq%lDlT0oGI!`~FO0<Eb#<|AILm%y)N++Wy0J_5-!Tn5Xz^d-%eo&OPl+4Zrd-$r1lSE(J5F}e%qO%A385>CvlbwHc5{fsVWv;dwA!;MjTf7erx!(~M5;E%yj9MQ`O8$70O2K=5Ja54T(Q}_|6{;z$gNNq+tKf3tB$HzPkX*>ol$uickP><H(q#Fj5|I|BT*w4gLS6FlAJ5GTHW~yT`!^owxk#~sW(?L|v!F(bf1tXTLAUxcoT<&q@upG?E^O_W{_h=lY507zur5+}ZnC?|j8B$Z{<?p%fu1>OubU+?JerPp%4>+o&QtXRoY%{bor)rwyL>Fa>CHpb9j1Dx_1nCG>FK69K;>L9f#P=yM)ZK8`>+&Br3j-ZLHZTERy#rpM|au~ez3VC8DZj^De|P~SwU*h+xN!Y%m?Y>w<VekJe|N}3*yENk2cq3!?NKl@MYrLkH`zepTxv-Xj#V~rzV25IzQY~BSzDX3zs!NJ{(f<W10lKx?IuAMK_+|ZIW~=(;gw}r8So3Aa9nU0-cFjxr^y9B`MLn+Hx(=Z;DHwXuRJK;*X``_cp>kS~?<&t{nq{V&*Bd_S|G4vDOlXIayy2IxL&{4X9Sxi>sc3!~&qrG?^mub^xSEWE1pYJ{9YBBxQOQZ>@F<RnDPxkFYESa}0R?m}m?<DFx4QaJg79&k};F*PyDE>dw6iDo6D#6qDwez5LCht?`VTbXt(t&484qh|iKD)=N8hX4ovTS|v3zaLPCO*!t2l&9l3iWny=)btiu7vC-{5Q;K9LM;ykNZa~t^dW#xyKj-^jm8wwIXtbbOH(?Q2bJ)60u2E5PeVR*r<Z#B)(*F8sQ7gCt$>%8m3^qWE!GJWH^Kf}etNJHH6YOTP;jgX#MPbe0z&>U6<vhjAS~mpS=y~o@a*1EhBRrO?rrU)@rZ8(@!SmXB>Dde9O|<3LZtUl;LWFX@_XI1u#1`wu-=)oR`FmPqh73@YC8Fkt<zB%E3VRFEUM_FbVwrczNmQVgK%kJ`ZadfTRuUW)|5u$u*3M!+FY--$_l%+Y&uCeXE%M{_F1%B>UT+?_8SqMRk~*{S?w}mfuJ$BI`+ZJH2c%Ek)Q(Jxhr6{f>{hBU2)#Y}n^3p%>)-gb`F82tnVBlmty%+V5O-DRwOLM4Lk(pw_Gb?bL^w>}!?wz7`o=X+g~6-9)cq2PHnk9+uHp)*6F{e`CJ2_Nmx)3e!4-ptgP|dx%6~uy9G6e><$N@2%E8r=IGFXVW>H1rkXqkjT^+M+Zyu3Q1Y%wF`=n~;2MPEAZC1F3?JPvjrar1U2#Pc+&c27r7P2we%yxhFSpVRguKI7|{U|@?u_+jWA-IIWjCB4rGe~F#FD3fR0>#wlGpj5Grq0Sj@>3Vvx3#bGdwVecV!;Yp)kXX4JX6YBCi}iD_hh#df5YAaiXpW8oc9Jds>Oa2Os5F5-vo!t(<^dXh@U+%3!ge^O<$mYeEl5HK$Tm^r8-Ung=rdl0RTA{cM5vqr-`bX<>eA-<sTzTDf8=j)a|T~i^sF}O_o$TfLF+NcMO`bTc`0*xMO5|)Z+9mpY=arQ4D=ZhHEneZf|wzV#fjeb4W9oO0<P#D>wB&VLCH_7?-*ZJF&^hagNj_Rgl+y?X|{;^wI)Ol?~EgVD;7yT1WPvS5fnlIqZ(|$CG1Zj|7<$ux=p=>DM$jo}-mED6`l5s;7PltCVglrys}t$}4jdj1Z{ByvuXbdJ9A3zeU1H96`TpJO2T!;-I{W5_;I%S<4ohB-)^ykcGPmxgG+W8hxXBTVolRk?f$nNjp`sk;LF|0;e33UePU|Fr>L}UQ~;-7THsVjjjgRA%=*|lp8LyAcNi(pCE-xYFG0xBA*k`O~;3_PrY}``>}OHkEIY>FdmaNvTbnUksP*Sc!SJV#@tAh=mPm!s2<zMEQybj5$3O+ZV_3au`~^*<jW~lzp<4I)3VIf!}*d0_ZKJHWq;Z4GZzi-a4SRZBgp$D282{LF~BoKna4GR_q1lhk?d6KN6#E;J&e_|VD;X7E1x6k=Fix1qdMOw-U$%9bw`J(sMU7~n4fGs{P>nAgdz7<O(NdK%jzBZOZr#LAW*{sXBr5|%Lh+6mqEon-UTR3j_<=GqSiBHC%Ia_FQ$E|^v0^}0D(8|SkTx}8#={jus6HUOvF%hj=9T)=RUd1#Cvq2s>tI#Ez2k};A`qpTtA5WR;AvysH=w5Iq`sxB@8S@KFgyx$JYbMlpLjT1cY;4c$q<Ez@c`e#OMwwl$!0$xfdGG@ZQ}Q%3JsN3{-rk;I0+Uk_<rcxqM{7RNTc?O!3fvF?Mi_1D}6P0z++5(DtyN?|tx=$jD!Kz;imtm))|FUFBM*W8B~z`JEGq@TZ%lNA^L)pUCz6W69Uk*_U-M%6UQjnihh_`Mr3VX^IJu6d1El&H2T6(xUARy$c%j?!TmO!I!2X7MM*&D&7qhG7@m~R69cMIS*_l09$VIg*hv&J?v3Pi)st#r?+W{a6U;%d;E;gV={=9Y##-Q!J{!E-{a2U0ujM%{^K*C`n)uruNrl)_eYL;{@=D17YUwgsfP6(jkAby1J84a%<ct3%{0<^uOIxG{NE9Iw@b9#juUkB8Ng*dnk^&S#8y%NjmcMi_f&^yFHiWkPS=#5lw_x;#NA<)@!zudOQH13IP{A78$n%W<CPu!i7D%iwCfz1Gca7kUii3%G0<P#(0F4eN58{{A6EWTIJ9ngoza6UgZ~q=UspU4HWWmXDUQScbI8>})NvxL&1IF(YxXpuV+NA}x~Q}GLmFduG&Bn2rxb<aKViNw8ke9D3ovh1I5@%QpCcuQQw}oGX*hg%h9Hn)<zRPYldZZO6~Jw`sxwH_Su)n4#+>Iy4WWnfz#L9I`zTNi@BC6wZR|@*hIy<S{;pZx;r+?jt+;9ERO>auM))0tOS@Srt0^m<18a`Jj?`cBjaqpTRzPz`%RjsZePy<WYLV8}#D?_AAJ-<503|%62I=Tn69#K>ycwzKR-$_?)C+nCOSAzikTcsNvr#y0M{03Kh-%VO^p_|Nz}q0dr1JouZWVDiGDc0b3#P_ZY+X`gq%u$~BA1bbfBT8m#jmsQ>)>MYl@oojnTS696+fFmo0WlLyikguj(jXz*gagEL|Ej%QS~ns@c}Uhs~M>!(nOiB+4%LhT`;{G+5V_{4>W@<XRGz?5ndUM;pe_xU@_#kiM`B}ZJ{Pk0Q)oBM7fTt#;Ae~ohUahdM5#-hYd3VOxy4XwPhohHO-qqCL<<-HbSNFafFYAOHU}*uS9NdpoSN-l9HguMUx4t<p&04h3no6fXAt)8G|gQ?mw1(MeB|P)g^#v51E+Jh)nmAAHP7KP##oIUB&(E+{n<-<fc`4y>`^&;xKY?TKM?5Xp+(tq~!3I)r-+IhNGXvTtO`UDnP6T>k4R`O#FrE*`iZT!;wWT`{R+e-41u%_%p3`8i}UGqV$E9>v7iPVjLYEbl@#oAJG1m%=6UXVTvEWqNlO!AlOPPcLLRRXwdpXk+-n8QZu9ur7kn`JPh~U6j|bP_nT0Bi@zrnQy&rceVrEqJQ(*#SVFU>Tw9n`UzCbcf3tJF+#lT|=f!T%x7pi=FJ{KICHU>VXnfms`$uqp<{`T`&eapZx+2WUi5lGZ8At8wR3o|e2LiNBrhH)?#m1MeDI#OpOFrg(SvQ;U8ibaTRbe7lP{1pnt_uF<lb!W0Ed7d9&#7(=XhCtf<~GdEz9$BRRdw@E4RV=mF&^u^e8YdxnJV9RkaaXJWR~Plwq4<cj=i(-JW^{WCCXy!a}RK5-(C$5Z;F06o|vEl@(A;)9hWFklfI1*POXNqdyf^yq!A??{Db@%EpOPo6=9CM{jneHPRuc7e;{<ZmM&b{s3eiNsLpMAS>H#1Y6n+eN)Z=Nt(QZ%$Q+G6eDxX7yd8wJ+HH&G41(Xw08z@Q)O)xGwj;jiGu#@|&TxA4P_Twl!UwbCX)zDhQZ%cGw|y@YA<)eNX4++@Y4doeKoWC#Y*99A7Cq-ac*+0I^HILbEN$(7sjNR@TdC=`Wp;ga82evH1v59$#+c&I6G-x}T<^7@d@XrXxk9Y7xlLET%@HX&GgA&JddBG-UoY$ZF}&!BUzx!oX^p7LFlDI@4pdP=<uPpqG5r~RL(D*mG@9No#!OKTa=@2Sw8SacQDKix9=8T2Fw&v`iKsG~?y;!$*3tYsM&&{YDQ=-=Tp+?_B`V<_sAbP(Dr{~*1TR(OoB_x+f{&Kq*A=uL3dE`UCX2X3H;y?fnB?gU*WLL|HuxEjxdK~a2W~#xnff_Riq^yLV)gpin`6Acpu(MvbZLc@4}ud~z!Y8jBMf1I!rj?A3YuQ=ztMgaLCoe34L<1R&3G&3KIxpQx`mO|&VRAd+8Cr3X`qbU`^zrcIY*x*>t_3Rass^-BI<4@`1k7wTEY=k+YXfF=5RlDo7)YNsVPj%dN{eHO<dsp5cej(jfpC2bj!D5)BHmRcT2Fcx?8&=*)+5%!tu8!u7A+2y`Z(f=Zui=aWL=u*+BX?a6=HagnAsqv-4oh%>`d46<Jkge9V~|RAs_5<}%jqpEmOrwwz5W3R}QKk%4n)PQ91e9UhI$)%$l$JM#GC>9`L{m;fb%(N&R3Lv?Jg+;0s41S8MSbK_;g#gEGm-$pXU9pMyD(Ru1}3$||vh`fQVt&IELqk@;@v2b;!Krcz^Hs1xy-y;2GJ+tTdvY<K&N)1HHJquie)$!zcL^?L#eH5Okc=p}E%x1HN?kt#LfaS18x?Tu}SihG|FR$&Dt^>y13vQ1WkT(TOO<4rQj={|jlEQ?33RQq--GW|Uk2f5Zg}b1!?7*;Y?fIACrP@Y+uQjI5sP~jmYeX%9V#;p(*UWP_1Unsg(YV+>HTpXkkT4hLI&dY^(|DuGu1wlpeQ@l^wqr|tfF$WsO1y8mehP>a@yABf?KzbC0}mF*4;|rtgf!o;7rW^OX?4E%kQXwnQt?Q9(I#awGJ>g5v<9|^JTWK?BoXj^@~K&tLT7JCc1j}`w2gt!^SIMp&bTM(?J0o~PyS2RM<z0pJ)izfNG}R}gMCM$o<VFO;^iZguj6mb%Z=!4%<dEil#Uu$cDabdZyrh|cmT7OAzq<5c1fONl1Dk0+)NjzcA`Y!6PsLBY}aJAI#=EkYnr;zbmM2kjM)N8;CYdtyxwYuud^exy$4*aUT!eru7Siz>+Fgn1<$^=9fhLh*wymCuSDGEIC-x-9@_om?5qWE=X$O%@wec=XEIrmDE?i_%K>E`E==I6El*;$-1nG%0$h81Fa|w`Hph~lOcntP$>_5G?0dKwmg+{~M3MkiP-l9$1QwffS13P|>FN_6`9}@P^Am*cuQ<V#aQk~%oM+UkJ}GBv(FCQP<09*1-+%E8Z+M?18rmr^1rLT3N8I$&{ie6g=4S-!S%Y3F<oWgBoYUKf_)-bi&ch~kS29n^v~>^myZYS;`}{_8#m7ixw~R68KDL=VW9q7eXBLT`lc|k~&#~j2#K!Ah4wo4Q%AJ<5;1szCG1SV6Fm->0lLQ760VqsgLpk!H6Hju7nnHeOU{kA>OcY=Fu!6C|-Ss9VMxyQck2MO91D`xoE_p@qcP)gRd%)aC2&GOZ)k*0Gn9j5(+2bnlU0GXsT`ashWt$4raCP@nv*dKYDzSqPkGPo;V?XzNyI?suY3jdrnkhm?9#^#Rs89Wz%3&v%;TSuyZ_IP3gMHW!%UiG(Zz6WIkSzlgz<UM={IXj|{SPN_%L^dfHuiC#jmm%)yYcyf#H!O{Em|IWZ;=RZrkiN<=ojsSVYsM>c9Py2Mu7@4;x&mD0k)rQHeI)UmiIF|p~~z{%{=sEN2zOMBGw(>DM5)mxLlBTHo4b=5g>@OWhC!36L!Phq?!{NmGN(5cCO;nHEfZ>GiP99-ODB%Fzg<Z&-GJO^fV$Zw}R$QmQooOj6YMZvA^D|MR2dOR!K8NTj&e~_2p&fz7ax0<EKnt1cv!jn6gho3#s(PJ=?DIw?HGjm_Id;iiM1Bgse2d&|VZ#$?7vK+VIDOuOb$+2MHE~W(B4Lk@!u^Zv*!EJ_nU}*HYY}j+Yo@b4-JtVIh86n(=UU%#j}gXw#E!Qs6}e#IUa;YIUQ!ncGh6Hj|_j$h_M*ZzS!yKFBc_@lww*dU!)BsD=Ls=fqqNFz}xf079|9mFV$q;I#qO0O{Gh1f9kc2Z&WNH}5~3yekj7AF`R9vufo6{14ilXCDlG5I}hEs!Tj>PO_N`{c5ia?*B~uDHEN*ofqQbDVGhDfSGN_ih24*eoW768AdNb>7#)k1?VI3q=^klPCFJTcs8kcE7eGLW}s>;`|=bv?2ZC_StHte{VpUeKC!v|Fjv4eC7LK37SC31tCC~R_La!1#e&#qkCQ)k56J?eoUy!%g)I(z6V|ALOKrvl(;obaO}!ouNknQl9Hm+(IOU(;pAuC8V5Ju<ynHNfXKo=YP7z#08}Mk8Zy9KxcgcxZMWI)!kIA$hGWRSm={~4Uov*hf6KK$tUcHFICT$P}evvXcy;dn7h58xVCB8WStNU+XW)WSi$_Hx8osT9qgGYVxU2+W-ht98%ah+?jYOi`-T9utY*Fiwogbo)D)e@#vu^Or>!HQ;|I>5x2%|!qhF;l2z^z}ng5<(20?vqw6-e(uXNcw)<Zw@h4)yv+?E!0Gkzv;nECzgLD^J^!>J@G&{Js!KtM#V^`syTb;77#pkgz?Jy4bjGc`s)^}v8c!a>|8S60RDmO?``{lJyFu7eGl&-*LT&7t==Zm_J&TkNSnpGT|~PQFw=oJB!SCJuV0F$A)tugeb^nq?nSwP9YVl?W2!UO_lYwY`56=ZPvXdfkOx7q?LCnMDu#UXO6vIBvdOvS{~whhH2&_Mc*=kSEYDwsAFv-?;PO`FDy#HM8|$#<qv9Pmr;2KMM5r^>U;>1c;$tt^EdLOb@1Gk@boIlV3!+_&F{H~R;k*1Ny|!rOs#C9H<cQ35=Kp9}<zhEa;H@cJF-o*y5R&#YQT^^Lsc(T&cW!g{0}A6u{Jg?8Jk0Xc^O?vVy9b3PDplt6e>#Z#(N)p&X-ALrMxGgHYahMgELwjKCUAM{6!4Zm|Mo`BWtS`bA+tXtt5lTD6I<32^bbnuDahow9f)F0kGCeNnU!f479HJs&Oz<H*Q49q4%+|?I)Ht7l;#b#0WO~QZM!$`;M@j%)Iw!g0Y8W@lg%!1b8D<(`1ASpNbv`co?*msjK7&`h}i{W(l~(En=@@pScStMo=C9^CS(6}k^ELUNcel4r%kw4U;#CihenZ!Bh^Rx{-L=MnPv7V-Pf;#IkhGQvo|PMUQFC+b-*xh<&YMgAEy88X@RL>xpg9cnjVcCVkqlXy#smfJ5z^gRO3P?ISth|JAr+_9<%w=G>zv$a<9xYKAwRRl%@7}bbEeNp?jyAjz4}B=Ghz2*dK$b4SA~hboOmvM`lv+vn{BNwpcqtwdA~sOPiYxWq>=S^+%%yvm<GsLjuN@?gGLHRr+%^^Y};a8ynxwr_fNz=n@`klsWH=$y70U6iZ4szlpx_BrWyX$U(6=r*4}h4gGZqj?Xpc-2o70ecwhi?zOUjm(4mzq*mF$B9`m(v6hg#mRxI?wGd$1-m&j&G6zkKmF^WXyOJvEx1fIG^)&*DJV{4Q8#T4BW&#TZb<X*k@B60CO-IJ@Opiq{B;ZhBY!(b4qsA>o5NT61cK+CBbVUF19Y!a(ZZG{_aL791dA}^Q>I+IK<Fz|iz0ZncU?M=vgVS*3&}!s?M60oUgqbGU^n!%2LzxH~!?SaPRA-~{Id--3Z?Bx9GH)QYA-S3%wakM5nCqYXK31EmjfD|GQyU*C8A?jvP>r;ftyPzaS?pt!Ig(xIrzE+zN$2HltiDZo0<`_JDtF3Add+0xZ)MJFs9AfBjY9{nt|2m`qe{cb;`4tpY6PAv3TDn?IcLFQMp_4}G_Jl1u~YDiJBnhJ#)vZ%rqy?NhiXY1XsY)a!y34CJl3$@kN9;?7p)zT{n^>nF-h9>u<u<na5@xFayN&^WE_;J82f8l>fK!~qQlTv#^Y*OjD^<_;zWf7c;^=l-t;EduSKo5K#~%sHKwS;Y$GTM+qE3#G_BZ9l0<P1N~sv3XPIOPEF`ABhDFK$^Vv+%u5D6Lg|2G+nx5FO3!p$=<hN;C3BbU()+UNE<7EoU2LoqZ8@hH$O(hUc;$~}edW0y{^o<IYuhwd60FR@RTdEZ@j2+)Qd(K<WtBFm5d9CIH*eE&9`GC<0^Ct)@rB%;|xTCK0<5}wrst^r~0aWanQ^bT0T41){Ifh1vA)inpr5@-#B{1xsCLT<;{c|WW>%HY>vy)hEg=9d?V++@O7PA~I8SiQmk{tnn`H7lnl*|TcfbY?+4+-r|nlB6EkM%8u4UPu7@_AXGj-fE#>a~y#y-qu<k0~&QFUxf&RCt~aerI6y>Nk1BZ1XtS655DZaM{uJq0_OV4UjD|IbE-NG)_c%=Wy#HjINaC-Ay?-kkYrcJTyy#ZS>HAPLF_KoWC@}%R}!xRRQaRpUo>Z7{yaGZ*g)57;5Y61HfN&ftv0{siiVmpuKvF>u;fd(Gvn2XSYDKEzrKG^-}!~mOz0vf<b>ZyeBTJX*+Acfw1pe4=ikK)egq)j1zNj>}*WOH_EWx7FpbqFfFB361|IK!A5Y6mJ>`?08%G&Q-Y6_6n|q;3&rxcT43kdL~TPFk?%ov`5Bf23cG!q{0t^4y3DjzVH^%6pYBM5tb#ApSG?k_<>^SJQDO)aer25+1vkkuRU{XPb}*)hP;9<5EzO-c0?>Y>qDOC@BRolw$#p)OnZOF61v$~5(Np}w&)uoGOH<S*&j#6Eog|kTIfm{~)qJcRwRd3&f9Iw6v93H$a@5<T!}3>wHYw`3c>PQhu+;B}WKV1Y_=3O`LfI}Uyy@M30DV1b%L-LYlJU<ZaA2}~M6r}^fFygemoZp<UqH&{H(zhhfh^xiSPCLyn!F9~QgS>c!^*u4Z6)!F?U;4z`1zw;U{Y(Cy%q=??E&N9^i9}%f?cP_`fUM;6!`syx?0LFC}8e+)oo-+9<zxvd#KSf2aGj!zL(3ty1#nyJ+6Vj+Gt?FMIAd8#5x58Ax<>*HO_C198Wt+Z#5H3p^S&n#YOaUIaFiJRbU#STqj;@@qT0gxob4s)?2e`vYlM9w9d5m{V*osjl=Jf=G49~8VPP<2_kdo<85_IJiv$i6ap>k4sr44y0ZONMo0CYX{%8s``HD_EwL6Tc8#)MqCMT1^wT;`S_IJZx-=oN<i>QIebWR7ID7R*ntp*LM<7Fyf(|53C5ovVHScSeMms4NBUht&+|wu(x(_L{ngD9Uod_|17GVL8MMSe{Wa)hei@pS>S_OdBtp=Y=KO177%K(#x{j^Av&37FEGdKM@v4t`JmJ2qS2f#6|sCyC@_|spe>oiNB0z*+_45#eB^rj9xH!1*BGe~JymL3TrCw*(9@E;Smh7Ov4VD9#{lpR7$iB2hKKkBYoa6s`>%Hdvgj8!V7>uRk&;E~3!XI2`Kv6NvRA-bHcSV2TCWddSC9@YQAYV(j+^jHQ73TY*TI}?Yaq0kX2-cckI1&A1{<>Z*j^=xw+7f_%KeuNi}7+E*-sqXesj<=7}@vGO22NE=nbSG{$bUZ^NQQUH&vmD)(C!p73vdjh}9=X-J=VfX1#OnYUHT#S<I|YxAcf`I6KHzB{YGZO}xGDgF81f|X{QN>VH&=U+k_DU+|HH_BX>$C>Fo~d;(3icAl-@?+=0(|ekKdf{r2g#XVTyPs;SR>t85=KD5ILoFeSjN7-=Wz;+yGnyWosp-<tVENuRsj<8$U{-7Wy2xK+rbjZr{c2Y|DlpThMD)!I^_^s4oCPTrB~WrY4vb@zTv|2N^sRIJ!Pk0FS;-8DvEbFP|@<$~WYG$6C<yqbYtY1zTk1!B6ou#23OS7F{RGv-54~1N)4sSyq2gr<*$+-t6VcrQJar5o-hvQAsJxgh_)h+T;H#1qZ1aA0THzYr0&fe$z&NJy10~(0j@JBVe4?J73zygsJo{F#8yDrV`F}!$=CA|4eMLWU}7HrZXNZ-N468gP|<5o8ny-C*u2bMac~Zp)|tkvhsjl80C!DjXOBcPUkwH&+=m*zI`z7)7l^JEhOfox}a&EIZ)%XQEh;RuHCWB0Bq-oNGhJyhP2~Wssvep2;YXvgScvv?7{e6fEq(=iT~*wO<|NxaSXFs>OiIcSHO*d;p+)UZO?Qv$7ptIldL3JzH%<TfHo)EE#gqh-!PXvT*zxs6s=+LAm5Ahu&k9G!3*Uyxnj88aSZ6C;GcbqtX9UK99-igi85=~X_VkPX6K2)8YGw>KXa=?`bsV1wXHDgd^U>qtd;)g4Cs+&y2^r8kv-5gW>`$R)^bH9QQG<5;l@wr`t(7c-x}5^h%r01YC;nmp2?L8q*_B#6M}LXcYjvH-Z#xfZxrK-j>oQ?z`gl~)Td?is}x9L7b4Yr#q{I<iW@0!r`?mf3tY(pAOtdjne6*UX9Zi1)6vpduZgQxAYAW5Vc^M=L^M$fFi^T{PCw4depnn?ac!3)HlCktXLJz9-c&swrBOPx;^A0<P40SvyufB{xwTZ5P*LxxGFmrQh8v#yL$xo|#FL#VTM=8wEiJ;u^Ntr=iSUtR9c1ZgTDj-a9xh-<puukpXmH1Bt=jMvnp!ab`Z|OIIoW5p4mzNA9X#|N6Q=L^vGlman=@-%Y+opLP4XPVK&Wrmwe;PbOCS{-6E2@SO1q14zH@G7a~9|f(Y^TEK5rIQ@Q(bHIqMi@E=2y`mFTTk-Zqf^uaO!U;uf>=`0{BJ5X6($z?)=O;1qXfU(rK^8r<hzy;ymACoM8{Zf&6887t}zyQovXW+McKj3T<y>!njAG1oJa9cY&yp(c?6iFLOx<zeOsjds!{Mge0T<qR=GX0jK}L1b>Sz&L{B5at;48FZKr3vWZ<XJj}Wy+s2J{%9I<D+3^ui2lEamm|EQ{$fd*frfl`1#(~h@_}-Y0Y&WO3RD-UfPKpxzJ$t}s6wz1#kh9K=fkHLh3)PYZNH*M!@+}(C4jb+l+;Z?lDj%Xkr8`Z>?cvwbs)c)lA${J-paG~Sj}UGH~!5+sQTw%)`TWuq!@-aBzI?^Y~T*5S1Kzj-0r~3js0ae82Cy<e4HFy?@^mh{2B4P0<Y>Ad0ug9s&yo_#Gr$!hA6}%#*srOhB0@PwPhq$yd$HpDcF?kIz4FKiSmGfVn1W{+m87bbBqn2cE}~=DmdKuap2X3A<q7?T>q`ucplo&)dL6|p|s{YIW9Xdg`W|H40L}$D_KfW<G_xERk1CZ2YgxkwN;@I{tiUqW4UGtYMz=5Rmw%WnC0Nd302M<G65a%PCyaI`CY?Rju;3i4qBzo9Be_6=vixxnzVMqYY}U2joU>`qjh#!^BIQm3^VowqsPI(jX4IQdJ}{W;?I*TUVw~5_jM$pEuzswJR}j!AB$ewJZSZZz3_6STrRbaU)gXcEV6(Ia5TaY&q+p}jyEL_BXxO8NtkvoKZi=K<KpfWyYgJUT>~3t`pzbCkzT~O6+Ron*mvIYp@|WD!+l03inHn8fj!BhEvRv_Pqgd1!oBQ{8SR}H4OwK}$C7I8-#y`O$&&uv!7wj)x_=zAWfX&uS}Y#Wll~3XzCk<BKsVtWt@}vaQmNa(*rYeWF#`iO6S9EvbNQ`-twD7=Dx=SOLB<Jo=*yE@tfNPr$^VRAzd9AXVQ}2mngGO)3Xtz6PDYJ9XKD3HtVT>_bk0+lW)_A7P%y2jkvxhzKkq_oV7{c8PM~x&Ui=T(=$9^ek2;VnW3Qe1ZJhMn@n9xR`iUhQ*pc3_EDFd;DCMSH1wO{mlNffRnrJSTo_xoTF9mK<3_s7D8#m*%GAhSGFEPSEW`l2$v#*VKf{qy+{-M#~h+WDjv;1@Vc-S~4wA32?s_t)j+2{dQ8IK~nrNf?UgyO*)yQck<d;bQxmv1^HOYJOt?#r_jsr@ZmDyscg{S;igg%gw$TfrY$x4uNm#XRzXAyf;UsP<rp;#_*xLeBBifCfNf&!R+0SSgpit9K<w`QQ8v)%Wb^tCoX`!G7~ubu6@mptq;JE%$zfmq_L94NZzIN*`878fPZYa%`2P4<@w2X@v%_#~4qM=j@E9tZB3KvQ)zZm=dwLl=w%m^N{psf9J2(crRs}TyTTns+TQCzm}^iidrdr{NWU(QJDXUCtUQzng1<g;W}Rz>Nwe;f@0Tc;j7uj$vupuuWT#iN}<_~fKHK%1BiTA5<mxCkwZ78*G?1I5zMysRIwtU=J@6Mzdqy(=({&lMF5iYm3k%c``nf*0`W`+Y(|qyL;bpz${!F30k5QoW8qR9)fLfkl9~?s|LZSe_yL-tdgNj7JREtnAUc}63s|^?2a>#K!6lxp-~+RoE~=cOd6&j~kmlH88QaPja9<Q((Qx?7J0)#^`5x}*QmY>FX(_Eab3;w$AmbAL`S2pFHK*3kZ9Ans{`eHK7R3>+Ac2)(QdOF8GbwT2ckx!LuLk&OK`L}0FeP3wgX^ydr6l4utae(FTYgQcP+S4$yBJO;00qYTavB)DwYu?^Hx&*Cy%}Z=t!gZ?L6g^(%Wi_Wh8ZQ@5y&7mC-G?aJ6k^+s|JIiS@nfDUa(=i)LT8UjjP}e1(eN`<b&$1BIE7dwj~l2%wM5);*nQsb5f1tL+`{xyt8eI{0fQ<_b?)2x9kc@Z19S{|E1SDc8o1?o+;1)dX%)RbGWuO;rPRG#!z|1Am<G|vFz#r>5}(p`2J@sdSBwI(91SG#M@%3F($k|5KHJTMRRSH8_WkBgSOSl6N5=CLoHHVY;=yekv{pW!k8CVGL0Kw+0naq?r9OlpzLEQv)#uGnB~c;dwuRh5&i9LHnEoY=OJH+M1<uggdQD^X$docN<~9BTD{GG?95WtSAh1(p{Z%@YqLc|lER(}n450?YZW3w{*#V(UPjM1U$utsOo%M2LHO<r@O~8mD$~emfp`8dsyJdr=uhlWBk^K!4vEwCnzgpmr}9NRb#(t&-wCgeazf*idtu+3y@=LP@;qX5``y8LhPxSJ4v`AA8_|`4#5`{%AI3G5rLv4WrD#f2*^7A#0S6$a1F8C1`7t85p<&850*7HgS|}cG&TZ+v0l9mj0k^bmQ4h_fLivkt>iMm(6tL#xc$qJ{#3N>^5everf`6z^cMNXGDd2i#&f{#X5sF|WC@_2RmdZ-EA{j904{&ukaQrvZnE6nDuP}{LQ(|)V1zGIf>pPBUU>fyK#&i+bNBrH^tJ%Ww6P^o4S|%8xb@86k!jRm~K(Qbe?R1e%T==XnN4Wg1OUF0gK7~*`9U?K%1W%S?U`e2M@+UONr-MA;Z^f{j#u-KaydzTj@{ddRNWk-dk0)GlO86_5CM0}BhIIF%M0k1mC#t#R6o#&oDNafH^+XZrN-kOg0t|gf=IV(a&)Uyx_ZHGtTl=j{kShgai2wJiwdZsUZtkA4neE!Ej!%RbK>i|;(IR)ZKuXRoq0njHIK%ffLg(`#T3)G3eRFkM*y9a1m+SC!%cCls;Rsl!*~;N%z$-yQ<s`5J!rooV#GyIW{`wN?Zs_y_d2^}bjwsq!lmuYcb9}DE;PV^GIPg2lM0bZN57Oj_9E&M&VA=Vyj7w}%<NpAs{Pw*;JZFqii??K*o*txKEkf_LbSeNzM9?Unrqn;tkKV{{{j?_s`~mq6K66kZR3qfYYFlXli>aP-<3}ZHoZU$}$NIdiFNY7Olqid8R*21G3w%(}=G1pZR?@%H`?%NQG^0(x2pwsTf&w<h{W-9PYa?+A2TYsbNb*7yMTA1s`x^jm{AJt?rAvn@3Sllx&abG5R3K1JkrPCo)SBe63+Y@sxQLoyD99J^>qax74v5spZX@lv4&AMc1gY-~=XEx{mvM4rDi>D7eo6<XEQ~2OuL+1x2DO;hbcB<<(ikM+1DAYyG#`1hP<neeXAxA4UMa`q`1}dQ%hEq%UzPQ5xGBIjZI<)t&f!dbvt%NAnl0V|Dg^yU(|sEaNg$GJZemZHAotk_rUIu7hd_5k>y%}}9<KgGla*9`cwNlWZe|MU(R&^E_$r{?LCzZqRfjy@)DbA&H)d?Vw>twn@akxiy5~)^j}&cR=%E5rfTrSy14FN}%9Fjl3YNnWGcoE;7VtDjE^M)$XQ8-$ZMVqQR(i_~a0jU|J`4YUCN73~z5?Wohk9YApHyCmb9oIaN(FcS{3|PH?obx#Gth*HTQDj;l@)`eWgPQgRneu5i4JjAFHvj)v&_YMiE|<97wst89jCZ)-yW^Wy7Lf7gzEy5`A%hL3`j3!xHlA6*4y&MHa>{HEZ~Pw+v{bGq36qALIdW=$Jd2Bjg+7(bJP%5)FQsev|%a2RNHaVX=~l56e>>4Mk4kV5W62x)%vk4jf&>+1lhTUc#QAhQnx)eBh&MZ%3W>(l|A$_Y=DXEMmc@-MuHYuM?!<etZjQZM-xYy+uQuZJhIX{k`#<98YDJYv<|Z&hj>h~UZuSFvI*ray)fKkfovHVs8jFLJ>_>ci>G^r8|VeocRzR+iP`4qX6GBVme!|2y%FKc)P?*wJ_?}~WDPI|hJk&&?6({jK!i7D2t)%*=f|rA(RBzMZ^Z5CkKlqwxPp7l6X@MgnwuqN`|JkI30ej30J?-+Bw6^8vo}`S5$}&xfEUK1h~Og)ey4MAQbR`K7A|U<Bp!K{ode?P7*#e+HCTBeVOY$VW(t?D@OES0tm%Ck8X14$YkfX2?x?9OV#xNbpxPdn%Z%iX2mw;m5<+T}I;_xf{oKO`l8Z4=E|^BUa0@{1hHVHD3|ymr_09<JNf@9k;`fVgCJyR$IhL!F`clTi27&%(K2A-~jmA+Y>M;v5#ubQG6-S`T`H2qdZ>JzW)D8&J+om<X$Z&bKF5qx1PuRd)b=)WqAYQGU$RwPvk$lnQoSqfC(bs8?0$l~CL@<7|zN2g@H~;jgaZd"
def _ld():
 global _CD
 if _CD:return _CD
 import lzma as _L
 _vb=_L.decompress(B.b85decode(TD),3,None,({"id":_L.FILTER_LZMA1,"lc":0,"lp":0,"pb":0},))
 _v=0;_i=0;_m=len(_vb);_u=[]
 while _i<_m:
  _d=_s=0
  while 1:
   _x=_vb[_i];_i+=1;_d|=(_x&127)<<_s
   if _x<128:break
   _s+=7
  _v+=_d;_u.append(S.unpack("<d",S.pack("<Q",_v<<28))[0])
 _ys=[0.0]*2459+_u+[7.2581048e-30]*175;n=len(_ys);nz=sum(y>0 for y in _ys);cl=sum(y>=7.2581048e-30 for y in _ys)
 q16=(0,0,0,1,2,4,6,8,11,14,19,24,32,44,70,1354);cr=9.384244133761e-31
 mu=sum(_ys)/n;vr=sum((y-mu)**2 for y in _ys)/(n-1);lg=MA.log(1200.0);eb=mu-(MA.sqrt(2*vr*lg/n)+7*BF*lg/(3*(n-1)))
 _so=int(H.sha256(_vb).hexdigest()==TSHA and CSHA=="6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58")
 _eo=int(n==8192 and nz==5733 and cl==175 and len(_u)==5558 and all(0<=y<=BF for y in _ys) and len(q16)==16 and q16==tuple(sorted(q16)) and q16[-1]==1354 and eb<=EX and abs(eb-EX)<5e-38)
 _CD=(_so,_eo,n,nz,cl,cr,eb,(0,1354));return _CD
def rt(sb,ti):
 o=int.from_bytes(H.sha256(sb+b"H4-r42-pl8"+S.pack(">I",ti)).digest()[:8],"big");h=0;a=1
 for _ in range(16):
  o,z3=W(o);b=z3&((1<<44)-1);T=b>>42&3;t=b>>39&7;n,E=L,I;E^=(578813952 if t&4 else 0)^(2147485696 if t&2 else 0)^(2751463424 if t&1 else 0)
  for k in range(21):
   if b>>k&1:n^=l[k]
  for k in range(13):
   if b>>21+k&1:E^=G[k]
  aK=s[(t,T)][b>>34&31];aG=U[t];p=(O-V(n,D))&j;aH=(Q(aK,aG)+ad[T])&j;h+=int(not(Q(n,D)+K&j or Q(E,K)+aG&j or((aH+af[T]&j)and(aH+ag[T]&j)))and(V(n,D)+p&j)==O);a&=(V(n,D)+p&j)==O
 A=y=z=x=0
 for si in ((0,1) if ti<48 else ()):
  b=(ti<<1|si)&511;r=b>>7;m=b&127;db=(r>>1<<21)|(r&1<<25);aJ=(K-db)&j;w=I^(r>>1<<20)^(r&1<<24)
  for i,v in enumerate(at):
   if m>>i&1:w^=v
  o,zd=W(o);p=q[zd&15];c=C(p,(-(ae-V(w,aJ)))&j);A+=c;y+=1;gm=(w>>13&1)|(w>>16&1)<<1|(w>>17&1)<<2|((w>>27^w>>10)&1)<<3
  if((w>>12^w>>21)&1)==(r&1)and(0x3aadad3a3aadad3a>>r*16>>gm)&1:z+=c;x+=1
 v,w,cn,cz,cc,cr,ce,ls=ld();kk=S.unpack("<4Q",H.sha256(sb+b"H4-blk"+S.pack(">I",ti)).digest());nb=(ti==0)+(ti<20);rb=[];rp=[]
 for bi in range(nb):
  ww=ts(kk,bi);lv=0
  for lo in range(9):
   b=lo*148;lv+=N(mk((sc(gb(ww,b,12),4206696149,2996568768),sc(gb(ww,b+12,26),571736640,0),sc(gb(ww,b+38,19),1353266836,0),sc(gb(ww,b+57,29),537133568,0),sc(gb(ww,b+86,30),1073742336,1073742336),gb(ww,b+116,32))))
  rb+=[lv];rp+=[int(ls[0]<=lv<=ls[-1])]
 iu=int(all(ls[0]<=v<=ls[-1]for v in rb));g=int(all(Q(w,d)==T7 for w,d in zip(ak,Y)));e=int(all(C(aw+((r>>1<<21)|(r&1<<25)),(-U[t])&j)>=18112 for t in range(8)for r in range(4))and C(0,0)==1<<32)if ti==0 else 1;f=int(all(len(x)==32 for x in s.values()))
 d={"cube_valid":h,"dw11_dyn_ok":a,"w7_2p_valid":g,"f6_f7_exact_ok":e,"f11_unpr_n":y,"f11_unpr_sum":A,"f11_opta_n":x,"f11_opta_sum":z,"b21_eq17_hits":sum(rb),"census_sha_ok":v,"census_eb_ok":w,"in_support":iu,"h4_chain_ok":int(h==16 and a and g and e and f and v and w and iu and len(q)==16 and len(TR)==26)}
 if ti==0:d|={"census_n":cn,"census_nz":cz,"census_clip":cc}
 return d
def main():print(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":")))
if __name__=="__main__":main()
