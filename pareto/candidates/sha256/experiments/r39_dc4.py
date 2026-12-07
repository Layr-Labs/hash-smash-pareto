import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
R=range;S=enumerate;E=tuple;G=len;B=int;M=random.Random;p=lzma.decompress;Q=struct.unpack_from;j=struct.pack;F=0xFFFFFFFF;O=0x7FFFFFFF;Z0=0x3FFFFFFF;Z1=2097151;Z2=524287;Z3=131071;h=65535;Z5=16383;z=4095;t=2047;g=(1<<64)-1;W=(1<<256)-1;I=list;Z8=1<<30;N=0xFCFF0000;X=0x807D6401
i=p(_b85(";6r~BhDZQR3(d}GCdz>7f}l&XwRVMy1ooo<<5UuF;@;D+ZXF{0;M*FNT99NP<h8J#wce1#0K7cx?wkpgY?LJ@^<YGJ&1ADi^nL{nXH0;QJq<;d(*U31q%xG*2_uTyi>K*NEfG2}v;u&go|%O6Z>{jVX3H2)y7UI0i8GKCamc^raIx%y1~;e~UD*UK$<}oW0-jxuX0aI2grckk85&+zCw8H;=kE?<(yRS}Fb^?qva1+sk3^r*JflUz_~YJ|`UNs<wIMB{CE}J4w|19nb_mX&R>xLG<TnCyXOKFP431O~=v~(giduxJ=OtZ+$i!KoYM|SJZHAV9UjxtVJxX=(%n9tyr5fpGF7Hcqe20y+pJ-Qb&f(U!fSP!HxTs+w36=_y+^Zkoj_r53PX+VzB+QP)ajV8m`S-iAiK;UU0z7ylOfr%*pr&)j{JiAW-hL3KVdx0<&q07sE-HUc+M8iIRU|bpRd(|f5ich}ivq-?u*hu4K-Gzf60g2lMFv_BTK&v>dl0H%*%MZVW#|P`&2fsK-b4SZ=@1;fBke~Si35!Ib*6Q6lLvZ1%Z4Ltq5}-kmzzbv(bLm``m|Y3dwpa50cQFkl&_}m`WWykrwa<&%i?o4)@xHzG<bJa!4$d?CHhpji`@n7dKbD+u%5GOs}#-mW5<3GcBWta-D&IJjz{4rjuFsar`JhVEW$(as)=54(^ds=BkdOjXcGFh7*SI&w`$sF;p<~JNFK=Y)8{5G-dLZ5UM!rbZe6eSR?t98)5L0(RF(aGf(^;Nl|4J3@ek4FLJUIn0A%cxiFB5RDFbSo`3IvjB#K<^TaaLl4Jq3)3K{zYe;#_D)XDjez9#Gi2E)tLP`J^Cy;4kEaiD~b2M~K`W%53kWQIkPf%ge$fAA*|vQRgz_(7PVlEbSS6sqVu*MOx7t9;?@oaKDq1De`8)04I)u-2lvsi<qJ-g9=ddQBx?$_{_ruP`c;{=Uk=S;`0PrNKg+-3%6e{LC%I<Eip8v#e|(>C00yqK>`0T;CIr9XK#57a@~HF9r|}ELJfQjL=UV2!@Bu^Ej&ETuuJ|_q=)Vy&z8j1KyG}dFj*b&NV;Jm(w2~G1VJ+zY?8j^r47Tof#U~JJC3IZCp>4-~&AIvw>S6AY*~WRg-F0?DmSBsxYyXdGwI~)hw&7VAh@T82*68VNz*E%>Ck@vKw7nLoOy5c5BWtY{=n$5=iP5E`R}VkE4_NM`aC1b-W%QVf6BP<S$hz2^_NUF5CErUMo8Q;-VtUf#f3JmfX^lS=mwS-Nk#_;SEOWN!m@A^!|f|2?)Ouh<uIiC*<a#1g#TSiSTi>Vc6DHrOmqqpcB7tpn$UzX+(Q8hhU}wZ_<+T2MZu2K-3WE3QYa~aRkahYoS1E8U_L<S7tj@xGLqeI5)Jo(0Gjduu9zdj!SI1L983R{pk}k_hif2tJybC>OthLN5yMeckVqf;$siY0jmILoAU~ylEp9X(_TqKW=1^G_XpG-7@GZB@b->wshnbsEWFFhFk}v|h(#tTaRpEATyp_dy}uo|ZwS(EPGVt<pA5|mi)baxtPsN1kAae><05Qy0>30~rdxJJ6je-O%h&aF!Cb4ypG=ul9&}w66h21GES-tV@k8S^?i8}R5r4$^L+jdRyPW7BIO;N9Uk84T!SxYm%kRmWrtFQUWRX6`>sQpWJOx}(02^8)!pxzc1kx5jAGLwcEYSt?R40lgGUAe3Mf~dd_VHOsjC~LEe3!FZ9%k%Xo#ETLqb7w35T07>fj1uiGqkuPLwDl!mL$hFOutDD3p0!Ip;%C7c@oexFXL_nc$!H8yrigX<D%|#vx%U;D?x&;6&1UANVrJ1BpsE_K1As$*9NaWPgA&!4LAmKCHFVb&rJOPa?pJh`!*4n*C-}|w8yI>rK`V@wpPiy;`58Sdh3nstvEXd*I^hrk#5(`>>bum>C~N)E`n&;>HAl@b5W}6P)OfO8{OrbakATbbo!h8rwz6m)!#$luw$(}4@ZF)cNgV+&bjn*C%{690g@HMF`}0g%xNe6+l;SQd&}~%0M}1pqTcaTk9ZKRdAGqwrzcjJP$qP@4bm7QYYT_?Xb1Fq6hmdwXQN(2SUtV{9GZ6MO~%!))i&j-LxPl>z0d5jn`38#;xAp~S1!;kV{I9M|JmsnpD(f8ICFx(;mZ(zm)m!2Xm?g`YLhy5X^eYzYFOs==BEAKKhE)<X~J%$(>U!1B@W0!A*SXNZaJV}Wm}(;qps8bD@mmm5e#j)f}h7G)`qhdB8i(%lkTKtQfINwI0dga^R)v~L{JSgfERd|pf{MFlueZ#DJL_1yQ<lKqz%0qu<&w~q-aBPKBGYn`n930deqQG02S!yr*vH+%F%C+*yj}(crUgf>Lg}yJ4rKT0pGA6l;Cf@_Ql9`aTask#T8u_w{*FPO=sk*P2<1Ix!<khPZ794Fe#;K&8C$OTc(hmXQ4;+bkUdKS|_OP(ha?$Wa48n0w8|di(~55@bXiQ93LxCEy)Y)ZLUSFa_!dNbQopt9rJ{NhZqpJmfAJn{$fm)9h<*ucwHhTQrVMLfs}y<&!)6RK6Tn^C{A=|HBbr^g+|S7c^5~(J__k*8`Tyc`iuA@!^AYZ{$B>R@NPlvKWDMGQ$`p9X8zFZqID&4^AcNig0eFW&4lR4<E~XBy}Pc;mxsj((q>R2tMKM(y7qpVXi+W?m{I6vGC{Y9+Y?R+gAU?xf%cbA6xOCNQi0aS%@Q^0b>NFXPjq?MQ7Df7JXV<pPOUau478-J#$R_1woc0?du77&hl~TB@~Hajlo^rV5hKkE(6C3QrT-4go#WO?rXZS{X6=h4X0IDSp2IZdAMH<cJ~dNgR9(opl-;t5T0W0Xh7sBTX@w=u5ES~G@zb6LNw9}T>&zo|3Ufu&sS2L9cP0q&t=obm&DpBGx7lgz<&B|(*l;CHP&if$!Zh$XfpNrVSE6`yl<=V<ToM~mZ<fLa3<YfF(6`R`g(!+S`5T^QCY(S!r1-qrUPF=UzYz$?1Q|&2Eke4BA5A6r(^6z_=DiGl1zzl09{019@cR!@f8L33vR-=LSln)8XHmG&ayl8$vaD!<zM0Qt&54`2ipIXC;xSPm-_KK0TnCzf=yVH>>e(ZGbp<1p-u-agK)~{`Jy8qD!c{x^Ny!Oi*Cr8U*m?A)j{#T)R|(8ZH%nk8BQ%9xk5`ZV=e)LxknOgW&)JwLdD&QDo5l<&LTN#bVWWYb2LuOwqendogu($i$x8<_b++a|mOK(;i=Ceh+odq@O20v-yA~>2e((c731G16m+wi*sEn2ARyihgzry+OGSi?AMIlFI>T{o1=ShzFJEQ{6$sYMo;@C$<&33hM@f5^DSE&2@VJo+he|A_U+Ba}`7K!u_O`86|rcQUNtjZnASphkJ^Y5%Ieb;Zu(92WkLy@fsgI4;-z|oZEIIB_bV<MMF+R6z}qlZ?9fHi^JB`)XI%eUe6TW;vv!P7gm3~T}!3XMWrYD?h|;Hy$%b>jBbG(<Z;_!vO02fmyro7i#(UtQ*BVgNO~qKkCV>2>x$X<>YTSuP%svp_#^zvH!IU+mLT*(+pIb={lvHeR0j;0A7P39cXdTfcofx+n_}($$tauOVb4?{<io+fB2RYiO;~7*%0M8AxLs1Cb6q$y*6-5U!s{k}#e&jReI!Vf8TzH@s<MuK58vRq7YYro5h_-8f|22;oFKN%T#%sf1VZ{nn576u-@})la|I1!<Bc&KR8I_Bb3V7wIl)L}$9+;P?Be(d>drBz_TQ|DH(xY&-__0Kj+mHHS}{&L&85q_Ib0M^stzJw2`%h(?M_Fkj(S-=vo3&e~rfk`O_;{(@8##imy!HXOEwU_S+M6Now>FTgg-c*fCY8u+$@mhgl$ffFe=eq(}=2oAC5uG%(-aWA`ntUCol1Pyz+K&$;F*&6?#K8q%3iU$|^UjEGNmDh!R4@XJ!tRR00W-9hL<}VA+oH~f}12{?~FuNW~1ESlqR^$ApW-B}b0o}xLXW<5k#*Qy2k75q#kTnuVGu!;TO*cdznI|#80jbIOb(Kr7GPt@X!gxDCpCALH(Vf~#FPqc|VOZeua)m1wNy@vTI)-jejkn#UN>SVgcwNBu?rwFa=1M~Sx3Cuzeox$GE8fAgkQ&Z4X=qB&x14*v37$Jw!5&%3SyMp54V+FoaOcX|pfR<9*-LlI#7wecb;Dx0WNrl-mc=bMbs%zvU#Gi)r+TZ-h^@B4rWD7pGK&L+ev!-PF1|drJ4dwZ)}aMC9mh)L&R^C(S*KbaxogFeTF_o@tsc;)G`%y_=5aluHpjj%-dW~Kx6Z{_lnDg$lL|6n-q3FGCcUh)`pb&s;e$*&w9#@rQvgwKe*`Ab)(GZ`s`J*eSq{jfWiyki0T^a>3KfY<=hX(12(Q2zkTy$Ytm4%oXn3Z=0In?_wL349=}$Ysm1b?J8}RYqX(Y;%Cpm`IM6(^=Fw;JmR5j?L@_gTK)B_Y68YmCj-hB&4mzN)IdyH=~d>VgFaw=_*Oo}|YL)cg8t*v0NlL4`>{DDmS<XTL()x$q=Lny!78?~itge)blUxYAMY_dQ<0@Uhe2g3;%jK+2WV!hmVgPYeyOk7#8HWI&yFXa;bRs+pvqDPe#TJFgVwMW7riccuNgdkcZ{$J(1MZ82BKpU8__L^9C%DAZ=zcc69Uulj6-n-Y&;SV}MgvtT$Zk`G4oj8Dh1+B>EkZR4XU(bd@8Q!xPS$5w2Q-FD^7FdCYYV8MAjEj_KURC?wxaW{OR$sT%L>&m||CW&)?z+REM;@eCeMd$OL(&EII(V|8j$_V57-RgeByUMkKdRT26w6;NYz1c?Yf2RkN8e(*VJVrD{e+uUEWWMV^|2JJnhuJ(BGQda7-lRRPj!+bAk`ZhaDh#qe37*(t@Hl1ryC(uj4KD8ji`IY`-v8vgBEz!^X|bs53J28>MX9wj&*u{CRblgYFQ=cW{5YMApyB&?~?Ey33BiRJWshH8MMS=wpTsGxy~pT*34>rd9;@LeVfP|FEkgE5jVn_6Mx1#*>}w2-=jz5`KE2dN~GH^(`#?p#Dt1hd<?n4S3}1C5FK^|a%zUhlt(y5$G92CWYKPPrj35H{7pB8(_eQ_a4&4_CuWQlgcF0VU)3sHnb8R0(xgex0+6f`jNfXH^ld&W<GB9_-Cw*lh@WDJK7m0?C?dOO?6BU5`26($KrJ))tj_6y7>z4@@Wl6S$|>*Q+<z+HcfVr2108znV2P@8DcW839e{j;{zOaZnj1Q?b|piTAzi~MY`+t$_7z1S!GEE$<mkbX0S~WhS5hz~A9b3a5aLW}OcH>$CWm`Bl5`<wj=v0--_hM6=WyEX<fSPHv^S3K#H$&*T=T<-btf#01<;2(a0o^d)oYQ{r3F)D47wh5^WJ-X1&`j%PoxwODx}c?nAr8Qp#&P@u8YX6wCz8E8dEB(W{_^!3^d=axB%O<O^)#T)*BJ4o8#bmnal~oT*T$YLf6v(iVHXQ7ggxg9CD_fp+zgoJ5n3Oo9kkqtH<E+%Y{^yx9*kG&GKVNpm_N&@$wPuwChc<`SOyTpWK$!&r}`O)nU*YAgV&l+4D$k_$0e4`v8op&}(qe`2p~i>{@PlnmirRY{2}f8c}pq5eBYvlS^Ppa&60--^2g1Ni1ox>aaOJ<DtGCg4JfZrwVmf%P{8&<oK8D)@=*h`soJFe&plOWi-~0B~qY(et%t{7{i;EFz_}3em=W<2CPNY{KDxSQgD=pDmBR#-z|kR?KCgim4B&z`YSHOfSxSFP@@TNH!`0lH7#u_vh4i_H24Vc;a2d=d;zyJ5?U%shxNSbQ{J0iw~vK1Eoc7TeS$k}ZktU6=)455q^$sxdi=+~wM-oKR(mx7$p-AEyqZjMZe50{)z-MMf!2KvR(+EF0pC!jNa-yRlgqPeVhP8ICgnZ1qyaGe<X?NNRp;{tc+i@_oi7BOTl#30l2TuJ`&_v7e~R7%)rClcaqXhjBd~ZIs@`R`B$RqK4vBIj%af7OXPP4MC(*z2y~s}d@}t{%X=fGp1NMXI`|K;EO}u%h_9+F*3swvBz>27TH~;"),3,None,[{"id":33,"lc":0,"lp":3,"pb":1}])
K=Q("<39I",i,0);s=Q("<760H",i,156);A=Q("<329I",i,1676);u=Q("<18Q",i,2992);_K=i[3136:16000];v=i[16000:];IV=A[0:8];CP=A[8:16];MP=A[16:32];TE=A[32:36];D=A[36:40];TW=A[40:44];C=A[44:60];_P=E(A[60+5*i:65+5*i]for i in R(7));EW=A[95:113];_V=A[113:131];RE=A[131:149];RO=A[149:187];m=A[187:205];PT=A[205:229];c=A[229:231];e=A[307:329];l,T8,D9,T9,T,x,P,G6,a4,FC,TC,a7,f,n,K1,y,K3,q=A[231:249];HN=A[249:251];HK=A[251:253];r=A[253:269];OC=A[269:307];a0=E(9246132+(o<<5)for o in r);W_TOTAL=336<<58;GE=E(((s+(s>>4)+(u<<5)+2048 if s<500000 else s+(s>>8)+(u<<5)+2048)*336<<47)+u for u,s in zip(EW,u));UB,B1,B2,B3,KB,AB,A3,U,Y=0,16384,20480,24576,28672,29696,30208,30464,30496
def ic(a,b):return a9(a,b)==a9(a,[b[z]+C[z]&F for z in R(16)])
def S0(x):return(x>>2^x<<30^x>>13^x<<19^x>>22^x<<10)&F
def Z(x):return(x>>6^x<<26^x>>11^x<<21^x>>25^x<<7)&F
def V(x):return(x>>7^x<<25^x>>18^x<<14^x>>3)&F
def s1(x):return(x>>17^x<<15^x>>19^x<<13^x>>10)&F
def H(e,f,g):return g^e&(f^g)
def J(a,b,c):return a&b|c&(a^b)
def cz(x):
 r=0
 if x&h==0:r+=16;x>>=16
 if x&255==0:r+=8;x>>=8
 if x&15==0:r+=4;x>>=4
 if x&3==0:r+=2;x>>=2
 return r+(0 if(x&1)else 1)
def F8(w):return V(w+l&F)-V(w)&F==T8
def F9(w):return V(w+D9&F)-V(w)&F==T9
def F0(w):return V(w+T&F)-V(w)&F==x
def F1(w):
 d=V(w+P&F)-V(w)&F
 if d==536919648 or d==0xE000BE60:return 1
 if d in(536919520,0xE000BDE0,536952416,0xE0013E60,536952288,0xE0013DE0):return 2
 return 0
def a9(j,k):
 w=I(k)+[0]*23
 for i in R(16,39):w[i]=w[i-16]+V(w[i-15])+w[i-7]+s1(w[i-2])&F
 a,b,c,d,e,f,g,h=j
 for r in R(39):l=h+Z(e)+H(e,f,g)+K[r]+w[r]&F;m=S0(a)+J(a,b,c)&F;h,g,f,e,d,c,b,a=g,f,e,d+l&F,c,b,a,l+m&F
 return[a+j[0]&F,b+j[1]&F,c+j[2]&F,d+j[3]&F,e+j[4]&F,f+j[5]&F,g+j[6]&F,h+j[7]&F]
def dw(a):h=a9(IV,[0x44433452,a&F,a>>32&F,0x52484F57]+[0]*12);return h[0],h[1],h[2],h[3]
def R1(b,m):
 a=[b[3],b[2],b[1],b[0]]+[0]*16;e=[b[7],b[6],b[5],b[4]]+[0]*16
 for r in R(16):c=e[r]+Z(e[r+3])+H(e[r+3],e[r+2],e[r+1])+K[r]+m[r]&F;e[r+4]=a[r]+c&F;a[r+4]=c+S0(a[r+3])+J(a[r+3],a[r+2],a[r+1])&F
 return a,e
def ST(s,k,w):a=s[7]+Z(s[4])+H(s[4],s[5],s[6])+k+w&F;return[a+S0(s[0])+J(s[0],s[1],s[2])&F,s[0],s[1],s[2],s[3]+a&F,s[4],s[5],s[6]]
def vg(j,p,q,s,t):
 A=[j[3],j[2],j[1],j[0],p,q,s,t,*D,0,0,0,0];E=[j[7],j[6],j[5],j[4]]+[0]*8+I(TE);k=[0]*12+I(TW)
 for r in R(12):
  d,f,g,h,e=A[r],E[r],E[r+1],E[r+2],E[r+3]
  if r<8:b=A[r+3];o=A[r+4]-S0(b)-J(b,A[r+2],A[r+1])&F;E[r+4]=d+o&F
  else:o=E[r+4]-d&F
  k[r]=o-f-Z(e)-H(e,h,g)-K[r]&F
 u=[k[i]+C[i]&F for i in R(16)];l=I(k)+[0]*4;m=I(u)+[0]*4
 for i in R(16,20):l[i]=l[i-16]+V(l[i-15])+l[i-7]+s1(l[i-2])&F;m[i]=m[i-16]+V(m[i-15])+m[i-7]+s1(m[i-2])&F
 n=F1(k[11])
 if l[16]!=G6 or l[17]!=a4 or m[16]-l[16]&F!=0xF7801000 or m[17]-l[17]&F!=3<<30 or not n or not(F8(k[8])and F9(k[9])and F0(k[10])):return 0,k
 a=I(j);c=I(j)
 for r in R(18):
  a=ST(a,K[r],l[r]);c=ST(c,K[r],m[r])
  if r==7 and a[:4]!=I(D[::-1])or r==11 and a[4:]!=I(TE[::-1])or r==16 and(c[0]-a[0]&F!=N or c[4]-a[4]&F!=256)or r==17 and(c[0]!=a[0]or c[4]-a[4]&F!=X):return 0,k
 return n,k
def rec_u5_bp(T,c,h):
 v=[c>>5+i&1 for i in R(25)]+[h>>i&1 for i in R(5)]+[0]*G(T.g_)
 for k,g,a,j,b,l in T.g_:d=v[a]^j;f=v[b]^l;v[k]=d^f if g==0 else d&f if g==1 else d|f
 u=0
 for b,e in S(T.u_):u|=(v[e>>1]^e&1)<<b
 return u
def az():a=[0]*30560;b,c,_=advice_b8b_sram(a);return b,c,[L(a,16,i)for i in R(19)],[L(a,19,i)for i in R(19)]
def b2(b,a):return(b>>8)+(a<<8|a)&z
def b3(b,a):return(b>>8)+(a<<7|a)&z
def bu(d,c):b=d>>14^(c<<2)+c;a=(b>>5)+(b&31);return a-31 if a>=31 else a
class o:
 def __init__(S_):
  S_.M=[0]*30560;S_.lp=[sum(1<<l for l in R(256)if l>>b&1)for b in R(8)];M=S_.M;a=_K;v=I(Q("<24H",a,0));S_.n_=[-k&t for k in v];S_.b_=I(a[48:64]);S_.s_=[];Y=0
  for d in S_.b_:S_.s_+=[Y];Y+=d
  assert Y==25
  for w in R(24):w6(M,U+12,w,v[w])
  for c in R(16):w3(M,U+24,c,S_.b_[c]<<5|S_.s_[c])
  g=lambda b,i:L(M,b,i);n1,n2,n3,sa=advice_slp_sram(M);S_.p_=n1,n2,n3,sa;S_.g_=E((30+i,e&3,e>>4&1023,e>>2&1,e>>14&1023,e>>3&1)for i in R(n1)for e in(g(200,i),));S_.u_=E(g(240,i)for i in R(32));S_.pg=E((g(260,i)>>4&1023,g(260,i)>>14&1023)for i in R(n2));S_.po=E(g(280,i)for i in R(24));S_.l_=E((E(g(300+(X<<5),i)for i in R(g(402,X))),E(g(324+(X<<5),i)for i in R((7,7,5)[X])))for X in R(3))
  for wa in R(2660):M[wa]=0
  z,A,_=advice_b8b_sram(M);S_.B_=z,A,[g(16,i)for i in R(19)],[g(19,i)for i in R(19)];a0=(G(a)-64)//2;pv=0
  for bi in R(25):
   o=bi*256;ab=AB+(bi<<4)
   for l in R(256):pv=pv+(a[64+o+l]<<8|a[64+a0+o+l])&h;M[ab+(l>>4)]|=pv<<(l&15)*16
  S_.pk_,_,_=stage123_sram(M,z,A,U+18,U+21,1<<19,1,0,0);a1=K3-q&F;p=s1(TW[3]);m=A3
  for ti in 0,1:
   for w in R(24):
    a2=-(HK[ti]<<11|v[w])-p&Z0;s_=[(0,0,0)]
    for i in R(32):
     N,O,P,a4,kc,cb,kb,a5,T=(x>>i&1 for x in(D[1],D[0],TE[1],TE[0],K1,a1,a2,n,f));C=[]
     for r,ce,a6 in s_:
      for x in 0,1:
       se=x+kc+ce;s=se&1;ad=se>>1
       if a5 and s!=T:continue
       if i<30:
        mj=N&O^N&x^O&x;ch=P&a4^1-P&s;W=a6+cb+ch-mj-kb
        if W&1:continue
        u=W>>1
       else:u=0
       C+=[(r|x<<i,ad,u)]
     s_=C
    B=[[],[],[],[]]
    for r,_,_ in s_:
     if F1(y-r&F):E_=r+K1&F;a7=K3-J(D[1],D[0],r)&F;ac=a7-(q-H(TE[1],TE[0],E_))&F;K_=-ac-p&F;B[K_>>30]+=[r]
    for h2 in R(4):
     K=sorted(B[h2],key=lambda x:x+K1&F);d=G(K);assert d in(8,16);mi=ti*96+w*4+h2;M[U+(mi>>4)]|=(d<<9|m-A3)<<(mi&15)*16
     for j,r in S(K):M[m+(j>>3)]|=r<<(j&7)*32
     m+=d>>3
  assert m==A3+256
class ac:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf"
 def __init__(S_):S_.c=[0]*38;S_.ev=[0]*18;S_.ok=1;S_.gt1=0;S_.gt2=0;S_.vf=0;S_.ca=0;S_.cf=0
 def gates(S_):return sum(S_.c[i]*OC[i]for i in R(38))
TM=E(s[i*38:(i+1)*38]for i in R(20))
def by(c,f):
 a=(1,c)+E(f);e=[0]*38
 for g,b in S(a):
  d=TM[g]
  for k in R(38):e[k]+=b*d[k]
 return e
def run_window_py(T,wi,ga,en=None,rh=None):
 m=ac();C=m.c;Q=W;CO=r;M=T.M;lp=T.lp;dg=s1(TW[3])
 if rh is None:rh=dw(wi)
 def L(n=1):C[36]+=n
 def cc(*a):
  for i in R(0,G(a),2):C[a[i]]+=a[i+1]
 def n3():C[2]+=3;C[3]+=1;L()
 def n6():C[2]+=7;C[3]+=1;L()
 def aj(a):
  nonlocal ab;C[14]+=1;L()
  if en is not None and m.ev[a]>=en[a]:m.ca+=1;ab=1;return 1
  C[15]+=1;m.ev[a]+=1;return 0
 def ei(a,c,b):L();C[35]+=2;return(a^c^Q,a|c)if b else(a^c,a&c)
 def dp(c,a,b):L();C[35]+=2;return(a^b^Q,a&b)if c else(a^b,a|b)
 def B(v,c):return(v^Q)if c else v
 def dq(a,b,w):C[0]+=1;L(2);return(Q if a else 0)if a==b else B(w,1-b)
 def cx(a,b,c):return N(N(M[B1|a&z],M[B2|b&z]),M[B3|c&z])
 def dr(x,a,b,c):C[a]+=1;C[b]+=1;C[c]+=1;l=x&-x;return cz(l),x^l
 def ds(x):C[30]+=1;C[31]+=1;C[29]+=1;l=x&-x;return cz(l)if l&F else 32+cz(l>>32),x^l
 def c8(a,v):
  o=[0]*11;c=0;L()
  if v&1:o[0]=a[0]^Q;c=a[0]
  else:o[0]=a[0]
  for b in R(1,11):o[b],c=ei(a[b],c,v>>b&1)
  return o,c
 def X(a,b):C[35]+=1;return a^b
 def N(a,b):C[35]+=1;return a&b
 def O(a,b):C[35]+=1;return a|b
 def ay(a,b,v):return X(a,v),X(b,N(a,v))
 def dd(i,g,n,d,j,c,a,b):
  h=e=0;L(3)
  if c&1==0:
   k=i;l=X(g,n)
   if c>>1&1:f=l^Q;m=N(d,j);e=m^Q;a,b=ay(a,b,m)
   else:f=l;e=O(d,j)
  else:
   k=i^Q
   if c>>1&1:f=g;e=d^Q;a,b=ay(a,b,d)
   else:
    f=g^Q
    if c>>2&1:h=2;c=c+8&31
    else:h=1
  return N(k^Q,f^Q),e,h,a,b,c
 def de(c,d,e,h,i,f,g,a,b):
  if f==0:j=X(d,i);k=(O if g else N)(e,h);return N(c,B(j,g)),*ay(a,b,k)
  if f==1:return N(c,d^Q),*ay(a,b,e)
  return N(c,d),a,b
 def mr(a,b,d,c,e):
  L(2)
  if d:f=B(e,b);C[35]+=4;return a&c|(a^c)&f
  C[35]+=1;return(a|c)if b else a&c
 def d2(a,b,f,c,g):
  L(2)
  if f:d=B(g,b);e=X(c,d);C[35]+=3;return(a^d)&e^d,e
  C[35]+=1;return a|c if b else a&c,B(c,b)
 def xr(a,b,c,d):
  L()
  if c:a=X(a,d)
  L();return B(a,b)
 def g3(V,W,Y,Z):
  r,s,t,m,u,fb,v,w,x,y,z,A,cj,ck,bs,D,f4,E,bt=V;C[15]+=5;C[13]+=6;C[0]+=2;a=(Z>>15)-(65528|W)&Z3;f=a-1&Z3;F=(a^f)>>1&1==0;n=(a^f)>>2&1==0;k=a&127!=0;C[3]+=1;L();c=a+(Y>>15)&Z3;G=c+1&Z3;H=c-1&Z3;l=(G^c|H^c)&31744==0;C[3]+=1;L();I=J=0;K=(E>>2^a>>7)&1;M=a>>8&1;P=(a>>9^1-(f&1))&1;dz=c>>10&1;d9=c>>11&1;cf=c>>12&1
  if k and l:L(14);C[0]+=3
  else:L(2+(8 if k else 6)+(5 if l else 0))
  if k:d=B(t,K),B(v,M),B(w,P),B(r,(a>>1^a>>10)&1)if F else B(x,(a>>10^1-(f>>1&1))&1),s if n else y;I=(((a>>2 if n else 1-(f>>2&1))^a>>11)&1)<<4
  else:i=[dq(a>>b+7&1,f>>b+7&1,m)for b in R(5)];d=B(X(t,i[0]),E>>2&1),X(v,i[1]),X(B(w,1-(f&1)),i[2]),X(B(r,a>>1&1)if F else B(x,1-(f>>1&1)),i[3]),X(B(s,a>>2&1)if n else B(y,1-(f>>2&1)),i[4])
  if l:e=[B(z[b],c>>10+b&1)for b in R(4)]+[B(A,c&1)];J=(c>>14&1)<<4
  else:
   fp=N(m^Q,u);fm=N(m,u^Q);o=[]
   for b in R(5):p=b+10;h8=c>>p&1;q=(G^c)>>p&1;S=(H^c)>>p&1;L(3);o+=[B(0 if(not q and not S)else fb if(q and S)else fp if q else fm,h8)]
   e=[X(z[b],o[b])for b in R(4)];L();e+=[X(B(A,c&1),o[4])]
  x0,x1,x2=(B(cj,K^dz),B(ck,M^d9),B(bs,P^cf))if k and l else(X(d[0],e[0]),X(d[1],e[1]),X(d[2],e[2]));g=bt^I^J;T=X(d[3],e[3]);h=X(T,D);gd=O(N(d[3],e[3]),N(T,D));j=X(X(d[4],e[4]),X(f4,gd));b5,c2,md,h,j,g=dd(x0,x1,d[0],d[1],e[1],g,h,j);gt,h,j=de(b5,x2,d[2],e[2],c2,md,g>>2&1,h,j);L(2)
  if g>>3&1:U=h^Q;g^=16
  else:U=h
  return N(gt,N(U^Q,B(j,g>>4&1)))
 def g4(E,b,c):
  F,G,H,ar,ag,fb,I,k,J,K,g,l,M,P,m,S,T,U,d=E;C[0]+=4;L(8);n=(U>>2^b>>7)&1;o=b>>8&1;V=c>>10&1;p=c>>11&1;h=c>>12&1;W=B(H,n);Y=B(I,o);Z=B(g[1],p);dy=B(g[2],h);q=B(g[3],c>>13&1);x0=B(M,n^V);x1=B(P,o^p);d^=(c>>14&1)<<4;b5,c2,md,gu,gv,d=dd(x0,x1,W,Y,Z,d,S,T);C[0]+=3;L(4);e=(b>>9^1-(b-1&1))&1;d5=B(k,e),B(k,1-e);et=B(m,e^h),B(m,1-(e^h));ge=B(l,c&1),B(l,1-(c&1));d7=d>>2&1;r,i,s=[],[],[]
  for a in 0,1:h_,a_,b_=de(b5,et[a],d5[a],dy,c2,md,d7,gu,gv);r+=[h_];i+=[a_];s+=[b_]
  t=d>>3&1;gf=(d>>4^t)&1;w=b>>10&1;x=b>>11&1;bn=b&127;j=[0]*8
  for f in R(4):a=f&1;u=bn-f;v=u-1;d8=u&1!=0;cb=u&3!=0;C[4]+=1;C[0]+=3;L(4);y=B(F,(u>>1^w)&1)if d8 else B(J,(w^1-(v>>1&1))&1);h9,ka=(G,(u>>2^x)&1)if cb else(K,(x^1-(v>>2&1))&1);z=X(y,q);s3=X(z,i[a]);c3=O(N(y,q),N(z,i[a]));A=B(X(X(h9,ge[a]),X(s[a],c3)),gf^ka);D=N(r[a],B(s3,1-t));j[f]=N(D,A);j[f+4]=N(D,A^Q)
  return j
 def g8(bi,wo,V):
  ch=KB|bi<<5;ap=[M[ch|i]for i in R(11)];an=[M[ch|11+i]for i in R(11)];gg=M[ch|22];n1,n2,n3,n7,n9=(M[ch|23+i]for i in R(5));ey=M[ch|28];y,gw=c8(ap,wo);ws=(wo&t)+(V&t);gh=ws>>11&1;C[12]+=1;S,cS=c8(an,ws&t);e1=X(n2,n3)^Q;nk=Q,n1,n2,n3,N(e1,n1)^Q,e1,Q,n7,0,n9,N(n9^Q,N(n7,e1)^Q);gi=V&1;ez=V>>1&1;L(2);cy=(Q if ez else n1)if gi else n1 if ez else 0
  for b in R(2,11):rb=V>>b&1;L();cy=(Q if rb else cy)if b==6 else(cy if rb else 0)if b==8 else(O if rb else N)(cy,nk[b])
  h=cy;bd=X(X(cS,gg),gw);L()
  if gh:bd^=Q
  pv=S+y+[bd];C[35]+=G(T.pg)
  for a_,b_ in T.pg:pv+=[pv[a_]^pv[b_]]
  fh,fi,fj,fk,fl,P8,P2,j5,j6,j7,P4,q5,q6,v2,v3,v6,v7,q7,q8,v4,v8,q9,v1,q2=(pv[o_]for o_ in T.po);p=(V>>11)+HN[0]&Z2;F=(V>>11)+HN[1]&Z2;bn=p&127;cc(15,2,3,2,36,2);dk=X(v1,h)
  def c9(g,i):L();a,b,c,d,e,f=(bd^Q,dk^Q,q2,P2^Q,q6^Q,q9^Q)if g else(bd,dk,X(q2,h),P2,q6,q9);C[0]+=1;L();return a,X(N(a,b),B(c,g^i)),d,e,f
  def ca(a,v,b):return B(a,b)if v is None else X(a,v)
  def dh(a,b,u):return(N(a^Q,h^Q)if b else N(a,h))if u==0 else O(a,h^Q)if b else O(a^Q,h)
  def di(c,u,i):A=lambda k,a,b:(O if c[k]else N)(a,b);d=B(P8,c[7]^u);e=A(7,fh,d);f=A(8,fi,e);P=B(e,c[8]);g=A(9,fj,f);Y=B(f,c[9]);h=A(10,fk,g);E=B(g,c[10]);return d,h,P,Y,E,N(ey,B(X(i,h),1-c[11]))
  def du(c,u,l,m,o,n,p,q,r,s,t,v,w,x,y,z,C):A=lambda k,a,b:(O if c[k]else N)(a,b);o=N(o,l);d=A(11,p,m);e=B(n,c[14]^u);f=A(14,B(fl,u),e);g=A(15,s,f);o=N(o,B(X(w,f),1-(c[15]^u)));h=A(12,q,d);i=B(d,c[12]);D=B(h,c[13]);o=N(o,X(A(13,r,h),e)^Q);j=A(16,t,g);o=N(o,B(X(X(x,i),g),1-c[16]));E=A(17,v,j);o=N(o,B(X(X(y,D),j),1-(c[17]^u)));return N(N(o,B(X(E,z),1-(c[18]^u))),X(C,i)^Q)
  H=[[0,0],[0,0]]
  if not(bn&120==120 or bn==119):
   e6=bn&7==7;r0=[p>>j&1 for j in R(19)];z,W,aq,Z,bx=c9(r0[0],r0[1]);L(13)
   if e6:d0=p^p+1&Z2;d1=F^F+1&Z2;C[15]+=2;C[13]+=2;L(2)
   for u in 0,1:
    q=Q if u else 0;k8,j2,P,Y,E,at=di(r0,u,aq);cq=X(j5,P);by=X(j6,Y);bz=X(j7,E);ft=X(q5,P);fu=X(v2,P);e8=X(W,N(z^Q,P));ha=X(X(Z,P),Y);hb=X(v3,Y);fv=X(X(q7,Y),E);hc=X(v4,E);hd=X(q8,E);do=X(X(P4,E),h)if e6 else X(P4,E)^Q
    for g in 0,1:
     cr=F if g else p;r3=r0[3]^g;r4=cr>>4&1;r5=cr>>5&1;r6=cr>>6&1;J=s6=s7=0
     def fw(I):c6=(O if r4 else N)(cq,I);c7=(O if r5 else N)(by,c6);return X((O if r6 else N)(bz,c7),k8)^Q,B(I,r4),B(c6,r5),B(c7,r6)
     if e6:
      K=dh(do,r3,u)
      if not r3:L(3);o,m,s,n=fw(K)
      else:dt=d1 if g else d0;x,m=d2(cq,r4,dt>>4&1,K,h);r,s=d2(by,r5,dt>>5&1,x,h);ct,n=d2(bz,r6,dt>>6&1,r,h);o=X(ct,k8)^Q
     elif r3==u:
      J=r4^u;L(3);m=None;x=cq if J else q
      if J:r=(O if r5 else N)(by,x);s=B(x,r5);g2=0
      else:s6=r5^u;s=None;r=by if s6 else q;g2=1-s6
      L()
      if g2:s7=r6^u;n=None;o=X(bz,k8)^Q if s7 else B(k8,1-u)
      else:o=X((O if r6 else N)(bz,r),k8)^Q;n=B(r,r6)
     else:L(4);o,m,s,n=fw(do)
     if m is not None:fy=X(m,n);be=X(ft,fy);bf=X(fv,fy);bg=X(e8,N(z^Q,m))
     else:be=ca(B(ft,J),n,s7);bf=ca(B(fv,J),n,s7);bg=X(e8,z^Q)if J else e8
     X5=lambda a:ca(a,m,J);X6=lambda a:ca(a,s,s6);X7=lambda a:ca(a,n,s7);H[g][u]=du(r0,u,at,j2,o,be,X5(fu),X6(hb),X7(hc),X5(v6),X6(v7),X7(v8),X6(ha),bf,X6(hd),X5(bx),bg)
   return H
  C[3]+=1;L()
  if bn&7!=7:
   z,W,aq,Z,bx=c9(p&1,p>>1&1)
   for g in 0,1:
    cr=F if g else p;r0=[cr>>j&1 for j in R(19)];L(12);fn=O if g==0 else N
    for u in 0,1:
     k8,j2,P,Y,E,at=di(r0,u,aq)
     if u!=g:H[g][u]=du(r0,u,at,j2,B(k8,1-u),X(q5,P),X(v2,P),X(v3,Y),X(v4,E),v6,v7,v8,X(X(Z,P),Y),X(X(q7,Y),E),X(q8,E),bx,X(W,N(z^Q,P)))
     else:K=X(P4,E)^Q;x=fn(X(j5,P),K);r=fn(X(j6,Y),x);ct=fn(X(j7,E),r);m,s,n=B(K,1-g),B(x,1-g),B(r,1-g);U=X(m,P);g6=X(s,Y);g7=X(n,E);H[g][u]=du(r0,u,at,j2,X(ct,k8)^Q,X(X(q5,U),n),X(v2,U),X(v3,g6),X(v4,g7),X(v6,m),X(v7,s),X(v8,n),X(X(Z,P),g6),X(X(X(q7,Y),g7),m),X(X(q8,E),s),X(bx,m),X(W,N(z^Q,U)))
   return H
  rv=p,F;dv=p^p+1&Z2,F^F+1&Z2;C[15]+=2;C[13]+=2
  def Xn(*a):
   v=a[0]
   for w in a[1:]:v=X(v,w)
   return v
  for g in 0,1:
   r0=[rv[g]>>j&1 for j in R(19)];df=[dv[g]>>j&1 for j in R(19)];z,W,aq,Z,bx=c9(r0[0],r0[1]);fs=xr(P8,r0[7],df[7],h);M_=lambda a,j,c:mr(a,r0[j],df[j],c,h);D=lambda a,j,c:d2(a,r0[j],df[j],c,h);R_=lambda a,j:xr(a,r0[j],df[j],h)
   for u in 0,1:q=Q if u else 0;k8=fs^q;k9=M_(fh,7,k8);j0,P=D(fi,8,k9);j1,Y=D(fj,9,j0);j2,E=D(fk,10,j1);l=N(ey,R_(X(aq,j2),11)^Q);cq=X(j5,P);by=X(j6,Y);bz=X(j7,E);L(2);K=(q if r0[3]==u else X(P4,E)^Q)if not df[3]else dh(Xn(P4,E,h),r0[3],u);x,bh=D(cq,4,K);r,cs=D(by,5,x);ct,cu=D(bz,6,r);l=N(l,X(ct,k8)^Q);U=X(bh,P);g6=X(cs,Y);g7=X(cu,E);cn=R_(Xn(q5,U,cu),14)^q;co=M_(fl^q,14,cn);l=N(l,R_(Xn(Z,g6,P,co),15)^q^Q);j3=M_(X(v2,U),11,j2);j4,u3=D(X(v3,g6),12,j3);hf,u4=D(X(v4,g7),13,j4);l=N(l,X(hf,cn)^Q);cp=M_(X(v6,bh),15,co);l=N(l,R_(Xn(q7,bh,g7,Y,u3,cp),16)^Q);j8=M_(X(v7,cs),16,cp);l=N(l,R_(Xn(q8,cs,E,u4,j8),17)^q^Q);l=N(l,X(M_(X(v8,cu),17,j8),R_(X(bx,bh),18)^q)^Q);H[g][u]=N(l,X(X(W,N(z^Q,U)),u3)^Q)
  return H
 def sy(h,k,d,b):
  C[12]+=2;C[0]+=180;f=h+k&t;g=f+(d&t);S=[g>>i&1 for i in R(11)];y=[f>>i&1 for i in R(11)]+[0]*21;a=[d>>i&1 for i in R(30)];c=[0]*31;c[11]=g>>11&1;y[14]=b;y[25]=S[7]^b^y[10]
  for j in R(4):y[18+j]=S[j]^y[3+j]^y[7+j]
  c[18]=a[18]^S[0]^S[3]^S[7]^b^y[3]^y[4]^y[6]^y[7]
  for j in R(18,22):c[j+1]=J(y[j],a[j],c[j])
  for j in R(3):y[15+j]=a[19+j]^S[1+j]^S[4+j]^S[8+j]^c[19+j]^y[4+j]^y[5+j]^y[7+j]^y[8+j]
  c[14]=a[14]^a[21]^S[10]^S[6]^c[21]^b^y[0]^y[7]^y[9]
  for j in R(14,17):c[j+1]=J(y[j],a[j],c[j])
  u=[a[j]^c[j]for j in(15,16,17,19,20,21)]
  for j in R(3):y[26+j]=u[j]^S[j]^S[4+j]^S[8+j]^y[1+j]^y[3+j];y[22+j]=y[26+j]^u[3+j]^S[1+j]^y[4+j]^y[5+j]^y[8+j];y[11+j]=y[22+j]^S[4+j]^y[7+j]
  y[29]=a[11]^u[0]^u[3]^S[1]^S[8]^c[11]^b^y[1]^y[4]^y[5]^y[8];c[23]=J(y[22],a[22],c[22]);c[24]=J(y[23],a[23],c[23]);l=a[23]^c[23];m=a[24]^c[24];y[30]=y[26]^y[27]^u[4]^l^S[2]^y[5]^y[6];y[31]=y[27]^y[28]^u[5]^m^S[3]^y[6]^y[7];e=sum(y[i]<<i for i in R(32));C[21]+=2;C[23]+=1;C[22]+=1;L();return(e,1)if(V(e)-e&Z0==d)else(0,0)
 C[34]+=18+1;C[33]+=18+1;L(18+3);ab=0
 def ej(a):
  b=a&127
  if b in(119,127):return 12
  if b&120==120:return 11
  if b&7==7:return 10
  e=a+8&Z2;f=a>>3&1;c=0
  for u in 0,1:d=e if(f^u)else a;g=d>>4&1^u;h=d>>5&1^u;i=d>>6&1^u;c+=13 if g else 7 if h else 1 if i else 0
  return 7 if c<=14 else 8 if c<=20 else 9
 def g9(q,r,e,f,N,i,c,O):
  P=(i>>11)+HN[0]&Z2;Q=ej(P);cc(0,37,4,1,24,24,28,19,15,2,3,4,36,5);S=T.s_[c];W=T.b_[c]
  for X in R(W):
   if aj(Q):return 1
   s=S+X;C[4]+=1;C[5]+=1;L();Y=g8(s,f,i)
   for u in R(4):
    j=u>>1;v=u&1;he=Y[j][v]
    for w in R(4):
     k=he>>w*64&g;n6()
     while k:
      bp,k=ds(k)
      if aj(13):return 1
      x=w<<6|bp;aw=M[AB|s<<4|x>>4];cc(36,1,32,1,26,1,9,1);y=aw>>(x&15)*16&h;al=y&t;z=y>>11;Rt=i+(HN[j]<<11|T.n_[z])&Z0;C[0]+=68;C[23]+=1;l,hp=sy(al,f,Rt,v)
      if not hp:n6();continue
      if aj(14):return 1
      hg=V(l)-l-N&F;A=-hg-dg&F;hh=A>>30;b=l-f&F;hi=A-b&F;C[28]+=7;C[24]+=6;C[25]+=1;L()
      if not F0(hi):n6();continue
      if aj(15):return 1
      B=j*96+z*4+hh;hj=M[U|B>>4];cc(36,1,32,1,26,1,9,1);E=hj>>(B&15)*16&h;n=E>>9;G=E&255;hk=M[A3|G];hl=M[A3|G+1&255]if n>8 else 0;C[4]+=4+(1 if n>8 else 0);L()
      for I in R(n):
       L();a=(hk if I<8 else hl)>>(I&7)*32&F;d=a+K1&F;hq=K3-J(D[1],D[0],a)&F;o=b+hq&F;cc(28,4,24,11,25,1,0,1,36,2)
       if(o^d)&Z8!=0 or J(D[0],a,b)-H(TE[0],d,o)&F!=O:continue
       if aj(16):return 1
       E9=e+(D[1]-S0(D[0])-J(D[0],a,b))&F;E8=r+(D[0]-S0(a)-J(a,b,e))&F;w8=TE[0]-D[0]-E8-Z(d)-H(d,o,E9)-K[8]&F;C[28]+=13;C[24]+=19;C[25]+=1;L()
       if not F8(w8):continue
       if aj(17):return 1
       cc(28,420,24,596,25,35,0,14,36,28,37,2);p,M0=vg(q,r,e,b,a)
       if p==1:m.gt1+=1
       elif p==2:m.gt2+=1
       else:m.vf+=1
       if p and ic(q,M0):m.cf=1
       return 1
      n6()
  return 0
 def em(ci):
  nonlocal ab;L();C[12]+=1;C[11]+=1;b0=[ci&F,wi&F,wi>>32&F,970735620,*rh,wi>>64&F]+[0]*7;cv=a9(IV,b0);C[37]+=1;d,i,o,p,e,n,k,q=cv;f=S0(d)+J(d,i,o)&F;r=p-f&F;n_=-f-q-Z(e)-H(e,n,k)-K[0]&F;I=k+K[1]&F;W=G6-a7-TC-n_+I&F;f0=I-W&F;h=TC-f0&F;f5=W+FC-9246132&F;f6=f0+9246132-FC&F;go=d^i;gp=d&i;gq=e^n;Y=(h>>15)-65528&Z3;dl=Y+(r>>15)&Z3;cc(24,14,28,15,15,2,11,3,36,3);f7=(h&7)-7;N=f7&7;f8=1 if f7<0 else 0;a=[0]*15;k3=h>>3&1;cc(28,13,24,10,0,4,36,2);a[3]=B(lp[0],k3^f8);j=(0 if k3 else lp[0])if f8==0 else lp[0]if k3 else Q
  for b in R(4,9):a[b],j=dp(h>>b&1,lp[b-3],j)
  b9=j;e3=(h>>9&15)-7;f9=e3-1;gr=1 if e3<0 else 0;gs=1 if f9<0 else 0
  for b in R(9,13):a[b]=dq(e3>>b-9&1,f9>>b-9&1,b9)
  j=dq(gr,gs,b9);a[13],j=dp(h>>13&1,lp[6],j);a[14],x=dp(h>>14&1,lp[7],j);el=N+(r&7);ec=el&7;l=[0]*15;E3=r>>3&1;L(2);l[3]=B(a[3],E3^(el>=8));cy=(a[3]if E3 else 0)if el<8 else Q if E3 else a[3]
  for b in R(4,15):l[b],cy=ei(a[b],cy,r>>b&1)
  ag=cy;fb=X(x,ag);bb=X(a[3],a[14]);az=X(a[4],x);bo=X(a[5],x);bq=X(a[6],x);bc=X(l[10],fb);O=[X(l[b+6],l[b+11])for b in R(4)];cj=X(a[13],O[0]);ck=X(bb,O[1]);bs=X(az,O[2]);P=FC+W+1+(J(N,d,i)&7)+(H(ec,e,n)&7)+(~N&7)&31;f3=a[3]^Q;y=a[4]^Q
  for D,ad,v0,v1 in(3,8,a[3],l[3]),(4,16,a[4],l[4]):
   for a_,I,vv in(d>>D&1,i>>D&1,v0),(e>>D&1,n>>D&1,B(v1,1-(e>>D&1))):
    L(2)
    if a_==I:P=P+ad&31 if a_ else P
    elif ad==8:f3,y=ay(f3,y,vv)
    else:y=X(y,vv)
  fa=a[5],a[6],a[13],x,ag,fb,bb,az,bo,bq,O,bc,cj,ck,bs,f3,y,N,P
  if Y&127>=8 and 8<=dl&1023<=1022:e7=g4(fa,Y,dl)
  else:
   if aj(0):return
   e7=[]
   for S in R(8):L();C[4]+=1;C[5]+=1;e7+=[g3(fa,S,r,h)]
  for S in R(8):
   L();C[4]+=1;C[5]+=1;hm=e7[S]
   for lb in R(8):
    W3=hm>>lb*32&F;n3()
    while W3:
     hn,W3=dr(W3,27,28,24);ln=lb<<5|hn;A=0x7FFC0E07|(ln&63)<<3|(ln>>6&3)<<13|S<<15;g=h-A&F;e0=g+r&F;t=f5+S0(g)+(g&go|gp)+Z(e0)+(e0&gq^n)-g&F;C[24]+=8;C[28]+=7;E=t>>5&Z1;fx=t>>26&15;C[14]+=1;L();v=0
     if E>=67:
      w1=E>>8&z;ea=E&255;w2=b2(E,fx);w3=b3(E,fx);C[5]+=1;L()
      if ea>=67:
       if aj(1):return
       C[12]+=2;G=cx(w1,w2,w3);C[0]+=1;L(4);C[1]+=132;v=sum((G>>ea-CO[c]&1)<<c for c in R(16))
      else:
       if aj(2):return
       C[12]+=5;G=cx(w1,w2,w3);hr=cx(w1-1,w2-1,w3-1);L(3);C[1]+=132;v=sum((G>>pc&1 if pc>=0 else hr>>pc+256&1)<<c for c in R(16)for pc in(ea-CO[c],))
     else:
      if aj(3):return
      for c in R(16):w=(t>>5)-CO[c]&0x7FFFFFF;m=w&Z1;h4=w>>21&15;C[20]+=1;C[12]+=2;G=cx(m>>8,b2(m,h4),b3(m,h4));C[1]+=255;v|=(G>>(m&255)&1)<<c
     C[8]+=1;L()
     while v:
      c,v=dr(v,10,12,7)
      if aj(4):return
      w=(t>>5)-CO[c]&0x7FFFFFF;m=w&Z1;H4=w>>21&15;G3=(w&33554431)<<5;bk=m&Z5;t5=1+bu(m,H4);cc(0,263,20,1,2,2,4,4,5,1,6,1);uw=M[bk];ed=sum(1<<s for s in R(25)if uw>>10*s+5&31==t5);C[17]+=1;L()
      while ed:
       sl,ed=dr(ed,18,19,16)
       if aj(5):return
       C[1]+=120;u5=uw>>sl*10&31;u=rec_u5_bp(T,G3,u5);C[0]+=215;Gu=V(u)-u&F;C[24]+=2;C[28]+=1;C[22]+=1;L()
       if Gu&Z0!=G3:C[17]+=1;L();continue
       ef=(t-Gu&F)>>30;C[28]+=1;C[0]+=1;L()
       if(ef^ef>>1)&1!=0:C[17]+=1;L();continue
       fc=ef<<30|9240596|(173+CO[c]&255)<<5
       if aj(6):return
       U=t+g+u+f6&F;hs=g-S0(d)-J(d,i,o)&F;ht=p+hs&F;hu=U-S0(g)-J(g,d,i)&F;g1=o+hu&F;wo=-S0(U)-J(U,g,d)-n-Z(g1)-H(g1,ht,e)-K[2]&F;Rc=a4-u-wo&F;Rb=Rc-dg&Z0
       if g9(cv,g,U,wo,Rc,Rb,c,fc):return
       C[17]+=1;L()
      C[8]+=1;L()
     n3()
 for ci in R(ga):
  if ab:break
  em(ci)
  if not ab:
   L()
   if not m.ok:m.ca+=1;ab=1
 cc(34,18,0,128,9,128,11,128,12,128,35,128,36,24);return m
def aq(w=32,x=48,i=0):
 j,l,h=[],[],[]
 for g in R(80):
  a=1 if g<32 else 2
  if(a==1 and G(j)>=w)or a==2 and G(l)>=x:continue
  u,m,M,N,O=Q("<2H3I",v,g*16);b=u//24576;y=u-b*24576;A=dw(b);r=[y,b,0,970735620,*A]+[0]*8;s=a9(IV,r);d,P,o,p,e,S,k,q=s;f=S0(d)+J(d,P,o)&F;B=-f-q-Z(e)-H(e,S,k)-K[0]&F;t=k+K[1]&F;D=G6-a7-TC-B+t&F;E=TC-(t-D&F)&F;I=E-(0x7FFC0E07|(m&63)<<3|(m>>6&3)<<13|m>>8<<15)&F;n,c=vg(s,I,M,N,O);assert n==a;(j if a==1 else l).append((c[8],c[9],c[10],c[11]))
  if i:h+=[(a,r,c,[c[z]+C[z]&F for z in R(16)])]
 return j,l,h
def aa(D,a):c=a^D;m=a&O;b=c>>1;return(-1,0)if(c&1)or(m^O)&(b^D)else(m,b&m)
def b4(ss_,X,bc,cj,bk,bl,ab,ac):
 mx=[MP[i]-C[i]&F for i in R(16)];ba,be=R1(CP,mx);ca,ce=R1(CP,MP);M8=0xCC19E60C;M9=0xF9983C0F
 def bb(a,Y,h):
  o=[];s=0
  while 1:
   if V(s+Y&F)-V(s)&F==h:o+=[s]
   s=s-a&a
   if s==0:return o
 p8=bb(M8,l,T8);p9=bb(M9,D9,T9);ck=G(p8);cl=G(p9);cn=~M8&F;co=~M9&F
 def wd(b,u):w,W=b[4],b[5];return s1(W[u-2])-s1(w[u-2])+(W[u-7]-w[u-7])+C[u-16]+(V(W[u-15])-V(w[u-15]))&F
 def r0(b,i,a,e,A,E,d):c,g,f,h=b[:4];x=c[i-4]+g[i-4]+Z(e)+H(e,g[i-2],g[i-3])&F;y=f[i-4]+h[i-4]+Z(E)+H(E,h[i-2],h[i-3])&F;return-c[i-4]+S0(a)+J(a,c[i-2],c[i-3])&F,x,y-x+d&F,-f[i-4]+S0(A)+J(A,f[i-2],f[i-3])&F
 def c2(b,t):i=t+4;Y=wd(b,t);p,x,c,r=r0(b,i,b[0][i-1],b[1][i-1],b[2][i-1],b[3][i-1],Y);return p,x+K[t]&F,c,c+r-p&F,Y,r
 def s2(b,t,x):p,a,c,_,Y,r=c2(b,t);i=t+4;b[1][i]=x;w=x-a&F;b[4][t]=w;b[0][i]=x+p&F;E=x+c&F;b[3][i]=E;b[5][t]=w+Y&F;b[2][i]=E+r&F
 def dk(b,c,d,D):a,e=aa(D,d);return a>=0 and(e^c)&a&b==0
 def ci(b,a,c,n,Q):
  x=I(b[4]);x[8:12]=a,c,n,Q
  for t in R(23,15,-1):x[t-16]=x[t]-s1(x[t-2])-x[t-7]-V(x[t-15])&F
  A=[0]*16+b[0][16:20];E=[0]*16+b[1][16:20]
  for r in R(15,-1,-1):t=A[r+4]-S0(A[r+3])-J(A[r+3],A[r+2],A[r+1])&F;A[r]=E[r+4]-t&F;E[r]=t-Z(E[r+3])-H(E[r+3],E[r+2],E[r+1])-K[r]-x[r]&F
  return ic(A[3::-1]+E[3::-1],x[:16])
 al=[ba+[0]*8,be+[0]*8,ca+[0]*8,ce+[0]*8,I(mx)+[0]*8,[mx[i]+C[i]&F for i in R(16)]+[0]*8];s2(al,16,0x9776869E);s2(al,17,0x771ADF7E);cp=256,1536,1536,32,128,8;bm={m:[0,0,0.0,0]for m in bc};bp=K[24]
 for si,sp in S(_P):
  sg,sn,so,bw,bx=sp;an=lambda x,m:(x&O,(m^x)>>1&(x&O));CC=((*an(sg,3<<30),sg),)+((0,0,0),)*5;EC=(0x80839D01,131072,0),(524320,524288,524320),(*an(sn,N),sn),(0,0,0),(*an(so,3<<30),so),(bw,bx,0);ad=sg==Z8;rg=M(f"{ss_}|c{si}");cq=rg.getrandbits;U=[[I(r)for r in al]for _ in R(X)];br=0.0;bs=0
  for t in R(18,24):
   ns=cp[t-18];f=[];ap=0.0;nx=t<23;Em,ax,ed=EC[t-18];cr,cs,Cd=CC[t-18];i=t+4;ct,cu,cw=CC[t-17]if nx else(0,0,0);cx,cy,d2=EC[t-17]if nx else(0,0,0)
   for pi,b in S(U):
    g,_,Y,z,B,_=c2(b,t)
    if t>18 and(B or z or t<22 and b[5][t-5]-b[4][t-5]+C[t-14]+V(b[5][t-13])-V(b[4][t-13])&F):continue
    dm,dv=aa(Y,ed)
    if dm<0 or(dv^ax)&dm&Em!=0:continue
    if t==18:da,ch=b[1][21],b[0][21];fm=Em|524320|dm;fv=ax|da&524320|dv;pm,pv=aa(z,Cd);am=83952640|(Z8 if ad else 0);av=ch&(83951616|(Z8 if ad else 0))|(ch>>21&1)<<10;d3=cr|pm|am;d4=cs|pv|av
    else:fm=Em|dm;fv=ax|dv
    mf=~fm&F;wt=2.0**-fm.bit_count();b8=wd(b,t+1)if nx else 0
    if t>18 and nx and b8:continue
    CD=b[2][i-3]+b[3][i-3]-b[0][i-3]-b[1][i-3]+b8&F if nx else 0;CN=b[0][i-3]-b[2][i-3]&F if nx else 0;d5,d6,a1,c8,d7,d8,e1,c9=(b[q][i-j]for q in(2,0,3,1)for j in(1,2))
    for _ in R(ns):
     u=cq(32)&mf|fv
     if nx:
      p=u+g&F
      if t==18 and(p&d3!=d4 or(p>>7^p>>19)&1!=1 or(p>>9^p>>18)&1!=1):continue
      v=u+Y&F;q=p+z&F;du=CD+Z(v)+H(v,d7,d8)-Z(u)-H(u,e1,c9)&F
      if du+(S0(q)-S0(p)if t==18 else 0)+J(q,d5,d6)-J(p,a1,c8)+CN&F!=0:continue
      p1,_,c1,r1=r0(b,t+5,p,u,q,v,b8)
      if not dk(ct,cu,cw,c1+r1-p1&F)or not dk(cx,cy,d2,c1):continue
     f+=[(pi,u,wt)];ap+=wt
   if not f:bs=1;break
   br+=math.log2(ap/(X*ns));ar=[]
   def bv(pi,u):bz=[I(r)for r in U[pi]];s2(bz,t,u);return bz
   if nx:
    ah=ap/X;u0=rg.random()*ah;c3=0.0;j=0
    for k in R(X):
     d9=u0+k*ah
     while c3+f[j][2]<d9 and j+1<G(f):c3+=f[j][2];j+=1
     ar+=[bv(f[j][0],f[j][1])]
   else:
    for pi,u,_ in f:ar+=[bv(pi,u)]
   U=ar
  if bs:continue
  for mode in bc:
   af=M(f"{ss_}|c{si}|m{mode}");a2=af.getrandbits;a3=af.randrange;a6=bm[mode];a6[3]+=1;aw=0;mt=G(bk)if mode==1 else G(bl)if mode==5 else 32 if mode<4 else 48
   for b in U:
    t4,cb=b[4],b[5];a0,b0,c0,d0,e0,f0,g0,h0,a1,b1,c1,d1,e1,f1,g1,h1=(b[q][j]for q in R(4)for j in R(27,23,-1));k0,cc,k5,cf=(s1(b[q][22+j])+b[q][17+j]&F for j in(0,1)for q in(4,5));n0,n1=t4[19],cb[19];c5=h0+Z(e0)+H(e0,f0,g0)+bp&F;c6=h1+Z(e1)+H(e1,f1,g1)+bp&F;q0=S0(a0)+J(a0,b0,c0)&F;q1=S0(a1)+J(a1,b1,c1)&F
    if c6+cc+q1+T9+l-c5-k0-q0&F!=0:continue
    for c7 in R(mt):
     if mode in(1,5):w8,w9,n,Q=(bk if mode==1 else bl)[c7]
     else:
      w8=p8[a3(ck)]|a2(32)&cn;n,Q=(mx[10],mx[11])if mode==3 else ab[a3(G(ab))]if mode<4 else ac[a3(G(ac))]
      if mode in(2,6):
       ai=a2(11);B,_,fB,_=cj;df=a2(19)
       for bi in R(19):B^=fB[bi]if df>>bi&1 else 0
       w9=(0x7FFC0E07|(ai&63)<<3|ai>>6<<13)-B&F
      else:w9=p9[a3(cl)]|a2(32)&co
     cg=b7(a0,b0,c0,d0,e0,f0,g0,a1,b1,c1,d1,e1,f1,g1,k0,cc,k5,cf,n0,n1,c5,c6,q0,q1,w8,w9,n,Q)
     if not cg:continue
     x4,db,x5,dc,x6,de,a4,a5,e4,e5,z0=cg;jw=t4+[x4,x5,x6]+[0]*12;lw=cb+[db,dc,de]+[0]*12;jw[8:12]=w8,w9,n,Q;lw[8:12]=w8+l&F,w9+D9&F,n+T&F,Q+P&F;a7=[z0+S0(a5)+J(a5,a4,a0)&F,a5,a4,a0,b0+z0&F,e5,e4,e0];b9=I(a7)
     for h in R(27,39):jw[h]=s1(jw[h-2])+jw[h-7]+V(jw[h-15])+jw[h-16]&F;lw[h]=s1(lw[h-2])+lw[h-7]+V(lw[h-15])+lw[h-16]&F;a7=ST(a7,K[h],jw[h]);b9=ST(b9,K[h],lw[h])
     if a7==b9:aw+=1;a6[1]+=not ci(b,w8,w9,n,Q)
   a6[0]+=aw;a6[2]+=aw/(G(U)*mt)*2.0**br
 return bm
def rd(M,a):return M[a if 0<=a<30560 else 0]
def wr(M,b,a):
 if 0<=b<30560:M[b]=a&W
def _r(m,b,i,s,k):return rd(m,b+(i>>8-s))>>((i&(1<<8-s)-1)<<s)&k
def _w(m,b,i,v,s,k):a=b+(i>>8-s);c=(i&(1<<8-s)-1)<<s;wr(m,a,rd(m,a)&~(k<<c)|(v&k)<<c)
def L(m,b,i):return _r(m,b,i,5,F)
def w3(m,b,i,v):_w(m,b,i,v,5,F)
def r6(m,b,i):return _r(m,b,i,6,g)
def w6(m,b,i,v):_w(m,b,i,v,6,g)
def r8(m,b,i):return _r(m,b,i,7,(1<<128)-1)
def w8(m,b,i,v):_w(m,b,i,v,7,(1<<128)-1)
def _comp39_sram(M,j,l,k,m):
 for i in R(16):w3(M,k,i,L(M,l,i))
 for i in R(16,39):w3(M,k,i,L(M,k,i-16)+V(L(M,k,i-15))+L(M,k,i-7)+s1(L(M,k,i-2))&F)
 a,b,c,d,e,f,g,h=L(M,j,0),L(M,j,1),L(M,j,2),L(M,j,3),L(M,j,4),L(M,j,5),L(M,j,6),L(M,j,7)
 for r in R(39):n=h+Z(e)+H(e,f,g)+K[r]+L(M,k,r)&F;o=S0(a)+J(a,b,c)&F;h,g,f,e,d,c,b,a=g,f,e,d+n&F,c,b,a,n+o&F
 wr(M,m,a+L(M,j,0)&F|(b+L(M,j,1)&F)<<32|(c+L(M,j,2)&F)<<64|(d+L(M,j,3)&F)<<96|(e+L(M,j,4)&F)<<128|(f+L(M,j,5)&F)<<160|(g+L(M,j,6)&F)<<192|(h+L(M,j,7)&F)<<224)
def ak(M,d,e,f,b,a,c,g):
 for i in R(4):w3(M,b,c+i,L(M,d,i));w3(M,a,c+i,L(M,e,i))
 r=c+3
 while r>=4:q=L(M,b,r-1);x=L(M,a,r)-L(M,b,r)+S0(q)+J(q,L(M,b,r-2),L(M,b,r-3))&F;w3(M,b,r-4,x);y=L(M,a,r-1);w3(M,a,r-4,L(M,a,r)-x-Z(y)-H(y,L(M,a,r-2),L(M,a,r-3))-K[r-4+g]-L(M,f,r-4)&F);r-=1
a=2,9,15,3,10,16;b=13,26,19,14,27,20;d=7,7,7,6,6,6;k=256,1536,1536,32,128,16
def z2(x):
 r=0
 while x>>32:r+=32;x>>=32
 return r+cz(x)
def m2(x):
 r=0
 for s in 16,8,4,2,1:
  if x>>s:r+=s;x>>=s
 return r
def a8(M):x=rd(M,31);a=x&g;b=x>>64&g;c=x>>128&g;d=x>>192&g;r=a+d&g;t=b<<17&g;c^=a;d^=b;b^=c;a^=d;c^=t;d=(d<<45|d>>19)&g;wr(M,31,a|b<<64|c<<128|d<<192);return r>>32&F
def mh(m):return lambda w:rd(m,w),lambda a,v:wr(m,a,v),lambda b,i:L(m,b,i),lambda b,i,v:w3(m,b,i,v),lambda b,i:r6(m,b,i),lambda b,i,v:w6(m,b,i,v)
def b5(M,c,a,e,A,E,d):g=lambda b,i:L(M,b,i);f=g(0,c-4);j=g(2,c-4);h=g(4,c-4);k=g(6,c-4);x=f+j+Z(e)+H(e,g(2,c-2),g(2,c-3))&F;y=h+k+Z(E)+H(E,g(6,c-2),g(6,c-3))&F;return-f+S0(a)+J(a,g(0,c-2),g(0,c-3))&F,x,y-x+d&F,-h+S0(A)+J(A,g(4,c-2),g(4,c-3))&F
def au(M,u):g=lambda b,i:L(M,b,i);return s1(g(12,u-2))-s1(g(8,u-2))+(g(12,u-7)-g(8,u-7))+C[u-16]+(V(g(12,u-15))-V(g(8,u-15)))&F
def b6(M,t):g=lambda b,i:L(M,b,i);a=t-12;d=au(M,t);p,x,c,r=b5(M,a,g(0,a-1),g(2,a-1),g(4,a-1),g(6,a-1),d);return p,x+K[t]&F,c,c+r-p&F,d,r
def ae(M,t,x):q=lambda b,i,v:w3(M,b,i,v);p,d,c,_,e,r=b6(M,t);a=t-12;q(2,a,x);w=x-d&F;q(8,t,w);q(0,a,x+p&F);E=x+c&F;q(6,a,E);q(12,t,w+e&F);q(4,a,E+r&F)
def aj(b,c,d,e,a,f):return f-c-Z(a)-H(a,e,d)-K[11]&F,a-b&F
def ag(x):
 r=0
 while x:x&=x-1;r+=1
 return r
def b7(A,B,C,D,t,u,E,G,I,M,N,v,w,O,Q,o,R,f,S,U,p,q,W,X,w8,m,a,g):
 r=Q+V(m)+w8&F;c=o+V(m+D9&F)+(w8+l&F)&F;b=p+r&F;h=q+c&F;e=b+W&F
 if e!=h+X&F:return 0
 n=D+b&F;d=N+h&F;x=R+V(a)+m&F;i=f+V(a+T&F)+(m+D9&F)&F;b=E+Z(n)+H(n,t,u)+K[25]+x&F;h=O+Z(d)+H(d,v,w)+K[25]+i&F;y=b+S0(e)+J(e,A,B)&F
 if y!=h+S0(e)+J(e,G,I)&F:return 0
 s=C+b&F;j=M+h&F;z=s1(r)+S+V(g)+a&F;k=s1(c)+U+V(g+P&F)+(a+T&F)&F;b=u+Z(s)+H(s,n,t)+K[26]+z&F
 if b!=w+Z(j)+H(j,d,v)+K[26]+k&F:return 0
 return r,c,x,i,z,k,e,y,n,s,b
def bd(M):
 _,_,g,q,_,_=mh(M)
 for i in R(8,16):q(12,i,g(8,i)+C[i]&F)
 if V(g(12,12))-V(g(8,12))&F!=-P&F:return 0
 for i in R(4):q(10,i,g(8,12+i));q(14,i,g(12,12+i))
 ak(M,0,2,10,16,18,4,12);ak(M,4,6,14,20,22,4,12);l=g(18,0);t=g(18,1);a=g(22,0);b=g(22,1)
 if(l>>30&1)or a!=l^C[8]or b!=t-Z(l)+Z(a)+C[9]&F or ag(t^b)!=8:return 0
 ae(M,16,c[0]);ae(M,17,c[1]);return 1 if g(4,4)-g(0,4)&F==N and g(6,4)-g(2,4)&F==256 and g(4,5)==g(0,5)and g(6,5)-g(2,5)&F==X else 0
def at(a,w,b,y,m,v,x,z,A):
 j=1;p=0
 for i in R(32):
  q=a>>i&1;g=w>>i&1;r=b>>i&1;h=y>>i&1;B=z>>i&1;s=m>>i&1;C=A>>i&1;k=t=0
  for f in 0,1:
   if not j>>f&1:continue
   for d in 0,1:
    if s and d:break
    l=v>>i&1 if s else C^d;n=l^x>>i&1;u=(g&h|n&(g^h))-(q&r|l&(q^r))-f
    if u&1==B:
     o=1 if u<0 else 0
     if not k>>o&1:k|=1<<o;t|=(f<<1|l)<<(o<<1)
  j=k;p|=t<<(i<<2)
  if not j:return-1
 f=0 if(j&1)else 1;c=0;i=31
 while i>=0:e=p>>(i<<2)+(f<<1)&3;c|=(e&1)<<i;f=e>>1;i-=1
 return c
def stage0_core_sram(M,Y,k=1<<50,Hc=1<<50,ac=1<<70):
 b=a=Q=0;wr(M,31,Y&W|1);_,_,_,q,_,_=mh(M);T=e;w=c[0];l=w+256&F;y=-X+T[1]-T[19]&F;z=N-256+T[0]-T[18]&F
 def d(s):
  nonlocal a
  if a+s>ac:return 1
  a+=s;return 0
 def j(D,x):m=x&O;return a8(M)&(~m&F)|(x^D)>>1&m
 if d(512):return 0,b,a
 while Q<k:
  while 1:
   if d(64):return 0,b,a
   G=j(C[12],T[17])
   if V(G+C[12]&F)-V(G)&F==-P&F:break
  while 1:
   if d(256):return 0,b,a
   r=a8(M)&(~(1<<28|256|T[13])&F)|T[20];t=a8(M)&(~(1<<28|256)&F)|T[21];I=j(T[9],T[13]);f=r+T[11]&F;K=I+T[9]&F
   if T[0]+T[8]+Z(f)-Z(r)+H(f,t,K)-H(r,t,I)+C[9]&F==256 and T[1]+T[9]+Z(l)-Z(w)+H(l,f,t)-H(w,r,t)+C[10]&F==X:break
  while 1:
   if d(128):return 0,b,a
   u=j(N,T[16])
   if S0(u+N&F)-S0(u)&F==T[19]:break
  A=u+N&F;n=T[6]&O;B=(T[6]^T[2])>>1&n;o=T[5]&O;E=(T[5]^T[1])>>1&o;p=-1
  while p<0:
   if d(256):return 0,b,a
   g=j(T[3],T[7]);h=g+T[3]&F
   if S0(h)-S0(g)&F!=T[18]:continue
   for _ in R(16):
    if d(8192):return 0,b,a
    v=at(u,A,g,h,n,B,T[6],y,a8(M))
    if v<0:continue
    if d(8192):return 0,b,a
    p=at(g,h,v,v+T[2]&F,o,E,T[5],z,a8(M))
    if p>=0:break
  if b+1>Hc or d(8192):return 0,b,a
  a2=w+S0(g)+J(g,v,p)-u&F;e2=j(T[8],T[12])
  for i,S,U,w_ in(0,a2,e2,G),(1,p,I,a8(M)),(2,v,t,a8(M)),(3,g,r,a8(M)):q(0,i,S);q(2,i,U);q(4,i,S+T[i]&F);q(6,i,U+T[8+i]&F);q(8,12+i,w_)
  b+=1
  if bd(M):return 1,b,a
  Q+=1
 return 0,b,a
def stage0a_sram(M,sd,y=1<<50,Hc=1<<75,ac=1<<78):
 U=0;A=0;wr(M,31,sd&W|1);_,_,g,q,_,_=mh(M)
 def b():return 0,U,A
 def e(s):
  nonlocal A
  if A+s>ac:return 1
  A+=s;return 0
 if e(512):return b()
 a2,a3,D,n,a4,a5,a6,r2=(g(Y,j)for j in R(6,14));ab,ad=aj(a2,a3,D,n,a4,a5);tr=0
 while tr<y:
  if tr&63==0:
   for fi in 0,1:
    h=0
    while h<16:
     if e(512):return b()
     s=a8(M)
     if F8(s)if fi==0 else F9(s):q(36+(fi<<1),h,s);h+=1
   h=0
   while h<16:
    if e(512):return b()
    s=a8(M);r=s&(r2^F)|a6&r2;w1=ab-r&F
    if F1(w1):
     b0=ad-Z(n)-H(n,D,r)-K[10]&F
     while 1:
      if e(512):return b()
      s=a8(M);O=s&(Z8^F)|r&Z8;w0=b0-O&F
      if F0(w0):q(40,h,w0);q(42,h,w1);h+=1;break
   if e(2048):return b()
   for i in R(4):w=g(36+(i<<1),0);q(8,8+i,w);q(12,8+i,w+C[8+i]&F);q(12,12+i,g(8,12+i)+C[12+i]&F)
   ae(M,16,c[0]);ae(M,17,c[1])
  d=0;f=1
  while d>=0:
   if f:
    if e(4096):return b()
    t=18+d;a=t-12;o=d+d+d;em,ev,ed=m[o:o+3];gv,_,X,z,B,_=b6(M,t);dm,dv=aa(X,ed);d1=au(M,t+1)if d<5 else 0;ok=dm>=0 and(dv^ev)&dm&em==0 and(d==0 or not(B or z or d1 or t<22 and g(12,t-5)-g(8,t-5)+C[t-14]+V(g(12,t-13))-V(g(8,t-13))&F))
    if ok and d==0:
     pm,pv=aa(z,Z8)
     if pm<0:ok=0
     else:e7,a7=g(2,5),g(0,5);fm=em|524320|dm;fv=ev|e7&524320|dv;q(30,0,0x45010400|pm);q(30,1,Z8|pv|a7&0x45010000|(a7>>21&1)<<10)
    else:fm=em|dm;fv=ev|dv
    if not ok:d-=1;f=0;continue
    CD=g(4,a-3)+g(6,a-3)-g(0,a-3)-g(2,a-3)+d1&F if d<5 else 0;CN=g(0,a-3)-g(4,a-3)&F if d<5 else 0
    for i,v in S((k[d],~fm&F,fv,gv,X,CD,CN,z)):q(24+d,i,v)
    f=0
   w=24+d
   if e(64):return b()
   rm=g(w,0)
   if rm<=0:d-=1;continue
   if e(4096):return b()
   q(w,0,rm-1);t=18+d;a=t-12;u=a8(M)&g(w,1)|g(w,2);gv=g(w,3);X=g(w,4)
   if d<5:
    p=u+gv&F
    if d==0 and(p&g(30,0)!=g(30,1)or(p>>7^p>>19)&1!=1 or(p>>9^p>>18)&1!=1):continue
    v=u+X&F;qq=p+g(w,7)&F;du=g(w,5)+Z(v)+H(v,g(6,a-1),g(6,a-2))-Z(u)-H(u,g(2,a-1),g(2,a-2))&F
    if du+(S0(qq)-S0(p)if d==0 else 0)+J(qq,g(4,a-1),g(4,a-2))-J(p,g(0,a-1),g(0,a-2))+g(w,6)&F!=0:continue
    p1,_,P,r1=b5(M,a+1,p,u,qq,v,au(M,19)if d==0 else 0);o1=d+d+d+3;m1,_=aa(P+r1-p1&F,0);m2,v2=aa(P,m[o1+2])
    if m1<0 or m2<0 or(v2^m[o1+1])&m2&m[o1]:continue
   if e(1024):return b()
   ae(M,t,u)
   if d<5:d+=1;f=1;continue
   if e(2048):return b()
   a0,b0,c0,d0,O,f0,g0,h0,a1,b1,P,d1,r,f1,g1,h1=(g(q_,j_)for q_ in(0,2,4,6)for j_ in(11,10,9,8));k0=s1(g(8,22))+g(8,17)&F;E=s1(g(12,22))+g(12,17)&F;k5=s1(g(8,23))+g(8,18)&F;G=s1(g(12,23))+g(12,18)&F;n0=g(8,19);n1=g(12,19);I=h0+Z(O)+H(O,f0,g0)+K[24]&F;N=h1+Z(r)+H(r,f1,g1)+K[24]&F;q0=S0(a0)+J(a0,b0,c0)&F;q1=S0(a1)+J(a1,b1,P)&F
   if N+E+q1+T9+l-I-k0-q0&F!=0:continue
   for mi in R(128):
    if e(1024):return b()
    s=a8(M);i0=s&15;w8=g(36,s>>4&15);w9=g(38,s>>8&15);Q=g(40,i0);T=g(42,i0)
    if not b7(a0,b0,c0,d0,O,f0,g0,a1,b1,P,d1,r,f1,g1,k0,E,k5,G,n0,n1,I,N,q0,q1,w8,w9,Q,T):continue
    if U+2>Hc or e(8192):return b()
    q(8,8,w8);q(8,9,w9);q(8,10,Q);q(8,11,T);x=23
    while x>=16:q(8,x-16,g(8,x)-s1(g(8,x-2))-g(8,x-7)-V(g(8,x-15))&F);x-=1
    ak(M,0,2,8,16,19,16,0)
    for i in R(4):q(Y+12,i,g(16,3-i));q(Y+12,4+i,g(19,3-i))
    for i in R(16):q(12,i,g(8,i)+C[i]&F)
    _comp39_sram(M,Y+12,8,Y+5,Y+10);_comp39_sram(M,Y+12,12,Y+5,Y+11);U+=2
    if rd(M,Y+10)==rd(M,Y+11):return 1,U,A
  tr+=1
 return b()
def bf(M,B):
 u=0
 for r in R(32):x=B&r6(M,0,r)>>32;x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1;u|=(x&1)<<r
 return u
def advice_b8b_sram(M,I=1<<24):
 a=0;_,_,g,p,G,P=mh(M)
 def h(s):
  nonlocal a
  if a+s>I:return 1
  a+=s;return 0
 if h(32768):return 0,0,a
 for r in R(32):P(0,r,1<<32+r)
 for c in R(32):
  v=V(1<<c)
  for r in R(32):
   if v>>r&1:P(0,r,G(0,r)|1<<c)
 for f in R(32):
  if h(2048):return 0,0,a
  for d in R(f,32):
   if G(0,d)>>f&1:break
  l=G(0,d);P(0,d,G(0,f));P(0,f,l)
  for r in R(32):
   if r!=f and G(0,r)>>f&1:P(0,r,G(0,r)^l)
 K=142874118;o=1028;x=bf(M,o);t=0
 for b in R(32):
  if K>>b&1:continue
  if h(1024):return 0,0,a
  z=1<<b|(4 if b==19 else 1024 if b==31 else 2 if b==29 else 0);p(8,t,z);p(11,t,bf(M,z));t+=1
 if h(8192):return 0,0,a
 u=(o^x)&31
 for r in R(5):
  m=(u>>r&1)<<24
  for c in R(24):
   if(g(8,c)^g(11,c))>>r&1:m|=1<<c
  p(14,r,m)
 y=r=0
 for c in R(24):
  if r>=5:break
  q=-1
  for e in R(r,5):
   if g(14,e)>>c&1:q=e;break
  if q<0:continue
  l=g(14,q);p(14,q,g(14,r));p(14,r,l)
  for e in R(5):
   if e!=r and g(14,e)>>c&1:p(14,e,g(14,e)^l)
  p(15,r,c);y|=1<<c;r+=1
 A,B=o,x
 for k in R(5):
  n=g(15,k)
  if g(14,k)>>24&1:A^=g(8,n);B^=g(11,n)
 w=0
 for c in R(24):
  if y>>c&1:continue
  C,D=g(8,c),g(11,c)
  for k in R(5):
   n=g(15,k)
   if g(14,k)>>c&1:C^=g(8,n);D^=g(11,n)
  p(16,w,C);p(19,w,D);w+=1
 for j in R(19):
  if h(1024):return 0,0,a
  E,F=g(16,j),g(19,j)
  for i in R(j):E^=g(16,i);F^=g(19,i)
  p(U+18,j,E);p(U+21,j,F)
 return A,B,a
def bg(s,i,v,x,z,h,A,l,m):
 n=v&1;q=v>>1&1;c=v>>2&1;g=s-1;e=0;k=0
 for j in R(6):
  if(d[j]>>s&1)and a[j]<i<=b[j]:e|=(v>>3+k&1)<<j;k+=1
 r=z>>i&1;t=h>>i&1;u=A>>i&1;w=l>>i&1;Y=t^x^n;o=u|x if(D[0]>>i&1)else u&x;p=w if(TE[0]>>i&1)else Y
 if not 1^o^p^q^m>>i&1:return-1
 W=r^x^c
 for j in R(6):
  if(d[j]>>s&1)and b[j]==i:
   f=e>>j&1;B=1^f if j<2 else f if j==2 else f^g if j<5 else 1^f^g
   if W!=B:return-1
 if i==30 and(W!=(0 if s else 1)or Y^w!=0):return-1
 if i==31 and s and W!=(1 if g else 0):return-1
 y=x&n|(x|n)&t|((1^o)&p|(1^o^p)&q)<<1|(x&c|(x|c)&(1^r))<<2;k=0
 for j in R(6):
  if(d[j]>>s&1)and a[j]<i+1<=b[j]:y|=(W if a[j]==i else e>>j&1)<<3+k;k+=1
 return y
def advice_k4dp_sram(M,nc=16,T=2048,nl=256,ac=1<<40):
 g=0;f=0;r,w,_,_,G,P=mh(M);sw=s1(TW[3])
 def k(s):
  nonlocal g
  if g+s>ac:return 1
  g+=s;return 0
 for c in R(nc):
  o=a0[c]
  for Q in R(12288):
   if k(12):return f,g
   w(Q,0)
  for j in R(T):
   if k(512):return f,g
   p=L(M,A3,j);tr=F1(y-p&F)
   if not tr:continue
   X=p+K1&F;m=K3-J(D[1],D[0],p)&F;Y=m-(q-H(TE[1],TE[0],X))&F;K_=-Y-sw&F;a1=K_&t;u=0
   while u<24 and G(U+12,u)!=a1:u+=1
   if u>=24:continue
   for s in R(3):
    if k(512):return f,g
    C=12288;nb=12416
    def A(i_):
     c_=3
     for jj in R(6):
      if(d[jj]>>s&1)and a[jj]<i_<=b[jj]:c_+=1
     return 1<<c_
    for v in R(A(32)):P(C,v,1)
    for i in R(31,10,-1):
     for v in R(A(i)):
      if k(1024):return f,g
      N=0
      for x in 0,1:
       O=bg(s,i,v,x,K_,m,p,X,o)
       if O>=0:N+=G(C,O)
      P(nb,v,N)
     C,nb=nb,C
    P(12544,0,0);E=1
    while E:
     if k(1024):return f,g
     E-=1;st=G(12544,E);K=st>>16;v=st>>4&z;i=st&15
     if i==11:
      e=G(C,v)
      if e:I=(u<<11)+K;P(0,I,G(0,I)+((e<<6)+(e<<5)+(e<<2)if tr==1 else(e<<5)+(e<<4)+(e<<2)))
     else:
      for x in 0,1:
       O=bg(s,i,v,x,K_,m,p,X,o)
       if O>=0:P(12544,E,(K|x<<i)<<16|O<<4|i+1);E+=1
  bs=f
  for b_ in R(3):
   if f>=25:break
   B=0;ab=AB+(f<<4)
   if k(256):return f,g
   for w_ in R(16):w(ab+w_,W)
   for l in R(nl):
    n=0;S=-1
    for I in R(49152):
     if k(32):return f,g
     sc=G(0,I)
     if sc>n:n=sc;S=I
    if S<0:break
    if k(64):return f,g
    P(0,S,0);B+=n;Q=ab+(l>>4);sh=(l&15)<<4;w(Q,r(Q)&~(h<<sh)|S<<sh)
   if b_>0 and B<2200000000:break
   f+=1
  w3(M,U+24,c,f-bs<<5|bs)
 return f,g
def sr(i):
 m=1<<(i+7&31)|1<<(i+18&31)
 if i<29:m|=1<<i+3
 return m
def ay(M,c,i,o,q,j,K,l,Y,u,d2=0):
 r,w,_,p,G,P=mh(M);d=(1<<i)-1
 def f():return c,l,u,0
 def h(s):
  nonlocal u
  if u+s>Y:return 1
  u+=s;return 0
 def I(e,a):
  nonlocal c,l;N=z2(e);O=z2(a);p(K,l,N<<4|O<<14);l+=1;P(j,c,G(j,N)^G(j,O));D=e|a;b=1<<c
  for E in R(i):
   if d>>E&1:
    U=r(o+E)
    if U&D==D:w(o+E,U^D|b)
  c+=1
 for t in R(i):
  if h(4096):return f()
  v=G(q,t)
  if v==0:d&=~(1<<t);continue
  for k in R(c):
   if G(j,k)==v:p(q+16,t,k);d&=~(1<<t);break
 while d:
  m=0
  for t in R(i):
   if not d>>t&1:continue
   if h(1024):return f()
   y=r(o+t)
   if y==0:d&=~(1<<t);continue
   e=y&-y;z=y^e
   if z==0:p(q+16,t,z2(e));d&=~(1<<t);m=1
   else:
    b2=z&-z
    if z^b2==0:p(q+16,t,c);d&=~(1<<t);I(e,b2);m=1
  if m:continue
  if d2:
   for t in R(i):
    if not d>>t&1:continue
    v=G(q,t)
    for a in R(c):
     if h(4096):return f()
     W=G(j,a)
     if not W:continue
     nd=v^W
     for b in R(a+1,c):
      if M[j+(b>>2)]>>((b&3)<<6)&g==nd:p(K,l,a<<4|b<<14);l+=1;P(j,c,v);p(q+16,t,c);d&=~(1<<t);c+=1;m=1;break
     if m:break
    if m:break
   if m:continue
  if h(512):return f()
  Q=0
  for t in R(i):
   if d>>t&1:Q|=M[o+t]
  n=S=0;T=1;x=Q
  while x:
   if h(512):return f()
   e=x&-x;x^=e;A=0
   for t in R(i):
    if d>>t&1 and M[o+t]&e:A|=1<<t
   if n>=1 and A&A-1==0:continue
   B=x
   while B:
    if h(1024):return f()
    b2=B&-B;B^=b2;F=0;C=A
    while C:
     X=C&-C;C^=X
     if M[o+z2(X)]&b2:F+=1
    if F>n:n=F;S=e;T=b2
  if h(1024):return f()
  I(S,T)
 return c,l,u,1
def c4(M,gb,ob,ac,l):
 p=lambda b,i,v:w3(M,b,i,v);m=23;Q=0;o=0xFBD64DB4B2015106;B=2200;T=2300;D=2330;C=2400
 def F(s):
  nonlocal l
  if l+s>ac:return 1
  l+=s;return 0
 def W(v):h=v&Z5;M[1024+(h>>8)]|=1<<(h&255)
 def G(v,n):
  if M[1024+((v&Z5)>>8)]>>(v&255)&1:
   for k in R(n):
    if M[B+k]==v:return k
  return-1
 def P(v,n):
  for a in R(n):
   b=G(v^M[B+a],n)
   if b>a:return a,b
  return-1,-1
 for wa in R(1024,1088):
  if F(12):return 0,l,0
  M[wa]=0
 if F(2048):return 0,l,0
 for i in R(23):v=1<<i;M[B+i]=v;W(v)
 for t in R(24):S=PT[t];M[T+t]=S;M[500+t]=S;M[D+t]=ag(S)-1
 while 1:
  z=0;I=-1
  for t in R(24):
   d=M[D+t]
   if d:z+=1
   if d==1 and I<0:I=t
  if not z:return Q,l,1
  if F(16384):return 0,l,0
  if I>=0:K,N=P(M[T+I],m)
  else:
   f=-1;r=-1000000;x=0
   for i in R(m):
    bi=M[B+i];mi=1<<i
    for j in R(i+1,m):
     if F(32768):return 0,l,0
     q=bi^M[B+j]
     if G(q,m)>=0:continue
     w=mi|1<<j;E=0;O=0
     for t in R(24):
      d=M[D+t]
      if not d:continue
      Y=M[T+t]^q
      if M[500+t]&w==w or(d==2 and G(Y,m)>=0)or d==3 and P(Y,m)[0]>=0:E+=1;O+=(d<<1)-1
     if E>f or E==f and O>r:f=E;r=O;x=1;M[C]=i<<8|j
     elif E==f and O==r and x<256:M[C+x]=i<<8|j;x+=1
   o^=o<<13&g;o^=o>>7;o^=o<<17&g;y=x
   while y<=o>>1:y<<=1
   U=o
   while y>=x:
    if U>=y:U-=y
    y>>=1
   X=M[C+U];K=X>>8;N=X&255
  A=M[B+K]^M[B+N];c=m;m+=1;M[B+c]=A;W(A);p(gb,Q,K<<4|N<<14);Q+=1;w=1<<K|1<<N;e=1<<c
  for t in R(24):
   d=M[D+t]
   if not d:continue
   u=M[T+t]
   if u==A:M[D+t]=0;p(ob,t,c);M[500+t]=e
   elif M[500+t]&w==w:M[500+t]=M[500+t]^w|e;M[D+t]=d-1
   elif d==2:
    a=G(u^A,c)
    if a>=0:M[500+t]=e|1<<a;M[D+t]=1
   elif d==3:
    a,b=P(u^A,c)
    if a>=0:M[500+t]=e|1<<a|1<<b;M[D+t]=2
def advice_slp_sram(M,X=1<<55):
 b=0;_,w,g,p,G,P=mh(M);K=0;C=0;z=n2=n3=0
 def u():return z,n2,n3,b
 def n(s):
  nonlocal b
  if b+s>X:return 1
  b+=s;return 0
 if n(256):return u()
 for wa in R(16):w(wa,0)
 def o(y,O,B):
  for k in R(K):
   a=g(0,k);b=m2(a)
   if y>>b&1:y^=a;O^=G(4,k);B^=C>>k&1
  return y,O,B
 def d(y,O,B):
  nonlocal K,C;y,O,B=o(y,O,B)
  if y:
   c=K
   while c>0 and g(0,c-1)<y:p(0,c,g(0,c-1));P(4,c,G(4,c-1));C=C&~(1<<c)|(C>>c-1&1)<<c;c-=1
   p(0,c,y);P(4,c,O);C=C&~(1<<c)|B<<c;K+=1
 if n(32768):return u()
 for i in 9,12,18,23,27:d(sr(i),0,0)
 d(sr(2)^sr(19),0,1);d(sr(10)^sr(31),0,1);d(sr(1)^sr(29),0,0)
 for j,ui in(0,26),(1,28),(2,30),(3,31):d(1<<ui,1<<26+j,0)
 Y=63|1<<26;D=0;ed=0;ns=30;N=0;bz=142873088
 if n(1024):return u()
 for i in R(30):P(12,i,1<<25 if i==26 else 0)
 cg=1
 while cg and K<32:
  cg=0
  for i in R(30):
   if K>=32:break
   if n(8192):return u()
   eq=sr(i)^1<<i;gs=0 if i<5 else 1<<i-5
   if not Y>>i&1:
    W,fs,fc=o(eq,0,0)
    if W==0:P(12,i,fs^gs);D=D&~(1<<i)|fc<<i;Y|=1<<i;ed|=1<<i;cg=1
   if Y>>i&1:
    cs=G(12,i);cc=D>>i&1
    if not ed>>i&1:d(eq,gs^cs,cc);ed|=1<<i;cg=1
    if i+1<30 and not Y>>i+1&1:
     if bz>>i&1:h_=2|ns<<2|cc<<9;v2=cs;v3=0;I=1
     else:
      W,a3,a4=o(1<<i,0,0)
      if W:
       W,ad,af=o(sr(i),0,0)
       if W==0:a3=ad^gs^cs;a4=af^cc
      I=1 if W==0 else 0
      if I:z0=1 if cs==0 and cc==0 else 0;h_=(1 if z0 else 3)|ns<<2|a4<<9|cc<<10;v2=a3;v3=0 if z0 else cs
     if I:P(20+N,0,h_);P(20+N,1,gs);P(20+N,2,v2);P(20+N,3,v3);N+=1;P(12,i+1,1<<ns);ns+=1;Y|=1<<i+1;cg=1
 x=30
 if n(1024):return u()
 for i in R(30):P(48,i,1<<i)
 def mk(Q):
  S=Q&Z0
  for a in R(30,ns):
   if Q>>a&1:S|=1<<g(36,a)
  return S
 def q(v,s=0):nonlocal x,z;p(200,z,v);P(48,x,s);z+=1;x+=1;return x-1
 for oi in R(N):
  if n(1024):return u()
  hd=G(20+oi,0);kd=hd&3;os=hd>>2&127;c1=hd>>9&1;c2=hd>>10&1;a0=G(20+oi,1);a1=G(20+oi,2);a5=G(20+oi,3);T=0
  for Q in a0,a1,a5:
   if Q:P(180,T,Q);w(500+T,mk(Q));T+=1
  x,z,b,E=ay(M,x,T,500,180,48,200,z,X,b,1)
  if not E or n(4096):return 0,0,0,b
  w0=g(196,0);w1=g(196,1)
  if kd<3:p(36,os,q(kd|c1<<3|w0<<4|w1<<14,1<<os))
  else:
   w2=g(196,2);a7=q(1|c1<<3|w0<<4|w1<<14);sx=a0^a1;wx=-1
   for k in R(x):
    if G(48,k)==sx:wx=k;break
   if wx<0:wx=q(w0<<4|w1<<14,sx)
   ab=q(1|c1<<2|c2<<3|wx<<4|w2<<14);p(36,os,q(2|a7<<4|ab<<14,1<<os))
 uc=0
 for A in R(32):
  if n(2048):return 0,0,0,b
  _,us,B=o(1<<A,0,0);P(180,A,us);w(500+A,mk(us));uc|=B<<A
 x,z,b,E=ay(M,x,32,500,180,48,200,z,X,b,1)
 if not E or n(2048):return 0,0,0,b
 for A in R(32):p(240,A,g(196,A)<<1|uc>>A&1)
 n2,b,E=c4(M,260,280,X,b)
 if not E or n(1024):return u()
 for li in R(3):
  ni,T,no=((4,16,7),(4,16,7),(5,24,5))[li];sz=1<<ni;F=300+(li<<5);a6=F+24;nd=cm=0
  if n(16384):return u()
  for m in R(no):
   f=0
   for r_ in R(T):
    if li==0:vl=r[r_]
    elif li==1:vl=g(U+24,r_)
    else:nk=-G(U+12,r_)&t;vl=nk>>1&1|(nk>>2&1)<<1|(nk>>3&1)<<2|(nk>>7&1)<<3|(nk>>9&1)<<4
    if vl>>m&1:f|=1<<r_
   for sh,mk in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):f^=(f&mk)<<sh
   if ni==5:f^=(f&h)<<16
   f&=(1<<sz)-1;cm|=(f&1)<<m;mm=f&~1;p(404,m,mm);nd|=mm
  for a in R(sz-1,0,-1):
   if(nd>>a&1)and a&a-1:nd|=1<<(a^a&-a)
  e=ni;l=0
  for i in R(ni):p(408,1<<i,i);P(48,i,1<<i)
  for a in R(1,sz):
   if(nd>>a&1)and a&a-1:a2=a&-a;p(F,l,1|g(408,a2)<<4|g(408,a^a2)<<14);l+=1;p(408,a,e);P(48,e,1<<e);e+=1
  for m in R(no):
   mm=g(404,m);S=0
   for a in R(1,sz):
    if mm>>a&1:S|=1<<g(408,a)
   P(180,m,S);w(500+m,S);p(196,m,h)
  e,l,b,E=ay(M,e,no,500,180,48,F,l,X,b,0)
  if not E:return u()
  for m in R(no):p(a6,m,g(196,m)<<1|cm>>m&1)
  p(402,li,l);n3+=l
 return u()
def stage0b_sram(M,B,D=2,E=4096,i=1<<50):
 if i<256:return 0,0,0,0
 _,_,a,e,_,_=mh(M);b=256;g=h=c=0;wr(M,31,B&W|1)
 for d in R(D):
  if b+16384>i:return h,c,g,b
  for j in R(4):v=a(8,12+j)if d==0 else a8(M);e(9,j,v);e(10,j,v+C[12+j]&F)
  w=a(9,0)
  if V(w+C[12]&F)-V(w)&F!=-P&F:b+=256;continue
  ak(M,0,2,9,11,13,4,12);ak(M,4,6,10,15,17,4,12);l,t,r,O=(a(13,j)for j in R(4));s,o,Q=(a(17,j)for j in R(3));b+=4096
  if(l>>30&1)or s!=l^C[8]or o!=t-Z(l)+Z(s)+C[9]&F:continue
  n=(t^o)&F
  if ag(n)!=8:continue
  G=Q-r-(Z(o)-Z(t))-C[10]&F;x=u=k=0
  while 1:
   if H(o,s,u)-H(t,l,u)&F==G:k=u;x=1;break
   u=u-n&n
   if u==0:break
  b+=8192
  if not x:continue
  for j in R(3,-1,-1):e(11,j+4,a(11,j))
  for j in R(3,-1,-1):q=a(11,j+3);e(11,j,a(13,j)-a(11,j+4)+S0(q)+J(q,a(11,j+2),a(11,j+1))&F)
  S,T,z,A=(a(11,j)for j in R(4));y=A-S0(z)-J(z,T,S)&F;I=O-A-y-Z(r)-H(r,t,l)-K[11]&F;m=n^F;N=0x9E3779B9&m|m&-m;f=p=0
  for _ in R(E):
   if b+256>i:return h,c,g,b
   if F1(I-((p|k)-y&F)&F):f+=1
   p=(p|n)+N&m;b+=256
  if b+256>i:return h,c,g,b
  b+=256
  if f>g:
   g=f;h=k;c=n
   for j in R(4):e(Y,j,a(9,j));e(Y,4+j,a(11,j));e(Y+1,j,a(13,j))
   e(Y+1,4,k);e(Y+1,5,n)
 return h,c,g,b
def startup_sram(M,b,c=1000000):
 a=0
 for j in R(16):
  if a+64>c:return a
  wr(M,Y+j,0);a+=64
 for j in R(6):
  if a+64>c:return a
  wr(M,U+12+j,rd(b,U+12+j));a+=64
 return a
def stage123_sram(M,B0,u0,a0,a1,p1=1<<19,a2=1,ps=0,p2=0,ac=1<<37):
 r,w,g,p,G,_=mh(M);P=pk=C=0
 def b():return pk,C,P
 def c(s):
  nonlocal P
  if P+s>ac:return 1
  P+=s;return 0
 B=B0;u=u0
 if p1:
  for E in R(KB):
   if c(12):return b()
   w(E,0)
 for m in R(p1):
  if c(512):return b()
  if m:tz=cz(m&-m);B^=g(a0,tz);u^=g(a1,tz)
  Gv=B-u&F;Q=Gv>>5&Z1;x=Gv>>26&15;bk=Q&Z5;uw=M[UB|bk];d=0
  while d<25 and uw>>(d<<3)+(d<<1)+5&31!=0:d+=1
  if d<25:
   cr=Gv^u^B;u5=cr>>26&1|(u>>26&1)<<1|(u>>28&1)<<2|(u>>30&1)<<3|(u>>31&1)<<4;tm=Q>>14^(x<<2)+x;e=(tm>>5)+(tm&31)
   if e>=31:e-=31
   M[UB|bk]=uw|(e+1<<5|u5)<<(d<<3)+(d<<1);bp=1<<(Q&255);d8=Q>>8;M[B1|d8&z]|=bp;M[B2|d8+(x<<8|x)&z]|=bp;M[B3|d8+(x<<7|x)&z]|=bp;pk+=1
 if a2:
  for E in R(KB,AB):
   if c(12):return b()
   w(E,0)
  A=KB;ab=AB
  for bi in R(25):
   for l in R(256):
    if c(512):return b()
    v=r(ab+(l>>4))>>((l&15)<<4)&h
    if v==h:continue
    al=v&t;i=v>>11;n_=-G(U+12,i)&t;sm=al+n_;I=1<<l
    for T in R(11):
     if al>>T&1:M[A+T]|=I
     if sm>>T&1:M[A+11+T]|=I
    if sm>>11&1:M[A+22]|=I
    for fi,fb in S((1,2,3,7,9)):
     if n_>>fb&1:M[A+23+fi]|=I
    M[A+28]|=I
   A+=32;ab+=16
 a4=s1(TW[3])
 if p2:
  for E in R(A3,A3+256):
   if c(12):return b()
   w(E,0)
  if c(128):return b()
  for a in R(12):w(U+a,0)
  for pw in R(2):
   if pw==1:
    W=0
    for a in R(192):
     if c(64):return b()
     w_=r(U+(a>>4));k=(a&15)<<4;O=w_>>k+9&127;w(U+(a>>4),w_&~(h<<k)|(O<<9|W)<<k);W+=O+7>>3
    if c(64):return b()
    for X in R(6):w(Y+40+X,0)
   for mk in R(ps,ps+p2):
    if c(1024):return b()
    E_=f&n;fb=0
    for bi in R(32):
     if not n>>bi&1:
      if mk>>fb&1:E_|=1<<bi
      fb+=1
    a3=E_-K1&F
    if not F1(y-a3&F):continue
    a5=K3-J(D[1],D[0],a3)&F;a6=a5-(q-H(TE[1],TE[0],E_))&F;K_=-a6-a4&F;h2=K_>>30;k3=K_&Z0;K=k3>>11;a7=k3&t;ti=0 if K==HK[0]else 1 if K==HK[1]else 2
    if ti>1:continue
    i=0
    while i<24 and G(U+12,i)!=a7:i+=1
    if i>23:continue
    a=(ti<<6)+(ti<<5)+(i<<2)+h2;k=(a&15)<<4;N=r(U+(a>>4));mp=N>>k&h
    if pw==0:w(U+(a>>4),N&~(h<<k)|(mp>>9)+1<<9<<k);C+=1
    else:W=mp&511;X=Y+40+(a>>5);o=(a&31)<<3;v=r(X);j=v>>o&255;p(A3+W+(j>>3),j&7,a3);w(X,v&~(255<<o)|(j+1&255)<<o)
 return b()
def stage4_sel_sram(M,b,f=Y+24,h=8000000):
 a=0
 if b==0:
  for j in R(Y,Y+24):
   if a+12>h:return a
   wr(M,j,0);a+=12
  return a
 if b==1:
  for k in R(18):
   if a+128>h:return a
   e=L(M,f,k)
   if e>L(M,Y,k):w3(M,Y,k,e)
   w6(M,Y+4,k,r6(M,Y+4,k)+e);a+=128
  return a
 for k in R(18):
  if a+128>h:return a
  c=L(M,Y,k);g=r6(M,Y+4,k);u=c+(c>>1)+64 if c<100 else c+(c>>3)+16 if c<500 else c+(c>>4)+64
  if u>EW[k]:u=EW[k]
  d=g+(g>>4)+(u<<5)+2048 if g<500000 else g+(g>>8)+(u<<5)+2048;i=((d<<8)+(d<<6)+(d<<4)<<47)+u
  if i>GE[k]:i=GE[k]
  w3(M,Y+10,k,u);w8(M,Y+14,k,i);a+=128
 return a
def s13_out_sram(M,e,g,h,i=1024):
 b=0;f=Y+32
 for c in e,g,e,h:
  for d in 0,8:
   if b+96>i:return b
   a=0
   for j in R(8):a|=(c[d+j]&F)<<224-(j<<5)
   wr(M,f,a);f+=1;b+=96
 return b
def dc4_drive_sram(T,i,e=0,f=24576,a=EW,g=GE):
 M=T.M;e=e or W_TOTAL
 for k in R(18):w8(M,Y,k,0);w8(M,Y+14,k,g[k]);w3(M,Y+10,k,a[k])
 w=0;b=0;h=0
 while w<e:
  c=0
  for k in R(18):
   if r8(M,Y,k)+L(M,Y+10,k)>r8(M,Y+14,k):c=1;break
  if c:h=1;break
  d=i.getrandbits(128);wr(M,Y+30,d);j=d&F,d>>32&F,d>>64&F,d>>96&F;m=run_window_py(T,w,f,a,j)
  if m.cf:b=1;break
  for k in R(18):w8(M,Y,k,r8(M,Y,k)+m.ev[k])
  w+=1
 return b,w,h
def bh(T):
 u,w,_,_=T.B_;s=[L(T.M,U+18,j)for j in R(19)];t=[L(T.M,U+21,j)for j in R(19)];W=16384;d=(1<<W)-1;P=[d//((1<<(1<<j))+1)<<(1<<j)for j in R(14)];c=0
 for h in R(32):
  l=[d if u>>i&1 else 0 for i in R(32)];f=[d if w>>i&1 else 0 for i in R(32)]
  for j in R(19):
   o=P[j]if j<14 else d if h>>j-14&1 else 0
   if o:
    z=s[j];A=t[j]
    for i in R(32):
     if z>>i&1:l[i]^=o
     if A>>i&1:f[i]^=o
  m=[0]*32;n=d
  for i in R(32):a=l[i];b=f[i]^d;m[i]=a^b^n;n=a&b|n&(a^b)
  v=m[5:30]+[m[26]^f[26]^l[26],f[26],f[28],f[30],f[31]]+[0]*G(T.g_)
  for k,r,a,x,b,y in T.g_:p=v[a]^(d if x else 0);q=v[b]^(d if y else 0);v[k]=p^q if r==0 else p&q if r==1 else p|q
  for b,e in S(T.u_):
   g=v[e>>1]^(d if(e&1)else 0)
   if g!=f[b]:c+=(g^f[b]).bit_count()
 return c
def ao(i,o=None,a=None,b=None):return{"trial":i,"message_a_hex":a,"message_b_hex":b}|({"observations":o}if o else{})
def n5(a):b,c,d,e,f=a>>1&1,a>>2&1,a>>3&1,a>>7&1,a>>9&1;n5=1^c^d;return 1|b<<1|c<<2|d<<3|(1^n5&b)<<4|n5<<5|1<<6|e<<7|f<<9|((1^f)&(1^e&n5))<<10
def bj(rq):
 T=o();w=[MP[i]-C[i]&F for i in R(16)];al=B(ic(CP,w));am=sum(1 for a in R(7)for b in R(a+1,7)if _P[a][:3]!=_P[b][:3]);an=sum(1 for nk in T.n_ if n5(nk)==nk);assert al==1 and am==21 and T.pk_==407627 and an==24;ap=[]
 for t in rq["trials"]:
  ar=t["trial"];ob=None
  if ar==0:
   u=T.M;rg=M(f"alg|{t['seed']}");av=bh(T);assert av==0;p=0
   for _ in R(1024):uw=u[UB|rg.randrange(16384)];tg=1+rg.randrange(31);p+=sum(1<<s for s in R(25)if uw>>10*s+5&31==tg)==sum((0 if(d|d>>1|d>>2|d>>3|d>>4)&1 else 1)<<s for s in R(25)for d in((uw>>10*s+5^tg)&31,))
   assert p==1024;m=[0]*30560;_,_,g,q,_,_=mh(m)
   for j in R(16):
    q(Y+1,j,w[j]);q(Y+3,j,MP[j])
    if j<8:q(Y,j,CP[j])
   _comp39_sram(m,Y,Y+1,Y+5,Y+10);_comp39_sram(m,Y,Y+3,Y+5,Y+11);aw=B(m[Y+10]==m[Y+11]);ba,be=R1(CP,w);ca,ce=R1(CP,MP)
   def x():
    for j in R(4):
     for o_,v in(0,ba),(2,be),(4,ca),(6,ce):q(o_,j,v[16+j])
     q(8,12+j,w[12+j])
   x();a2=bd(m);d1=rg.getrandbits(256);c7=rg.getrandbits(256);f0,fa,fb,f4,cc,cd,bi,cf=stage0_core_sram,stage0a_sram,stage0b_sram,stage4_sel_sram,stage123_sram,advice_b8b_sram,advice_k4dp_sram,advice_slp_sram;_,bk,bl=f0(m,d1,1,1,Z8);ae(m,16,c[0]);ae(m,17,c[1]);a3=B(bk==1 and 0<bl<=Z8 and g(0,3)!=ba[19]and V(g(8,12)+C[12]&F)-V(g(8,12))&F==-P&F and g(4,4)-g(0,4)&F==N and g(6,4)-g(2,4)&F==256 and g(4,5)==g(0,5)and g(6,5)-g(2,5)&F==X);_,bm,bp=f0(m,d1,8,2,10000);x();cg,ch,ci,cx=fb(m,d1,2,2048);ax=B(ch==n and cg&n==f&n and all(g(Y,j)==v for j,v in S(TW+D+TE))and ci>=1);O=B(a2 and a3 and bm==0 and 0<bp<=10000);a4=[]
   for cj,ck in(0,d1),(1,c7):
    if cj:x()
    ct,h_,_=fa(m,ck,500,10000,1<<36);a1=[g(Y+12,j)for j in R(8)];ad=[g(8,j)for j in R(16)];af=[g(12,j)for j in R(16)];O&=B(ct and h_>=2 and g(Y,0)==TW[0]and E(a1)!=CP and ad!=af and a9(a1,ad)==a9(a1,af)and all(ad[z]+C[z]&F==af[z]for z in R(16)));a4+=[a1]
   A,cl,cm=fa(m,d1,4,2,2048);O&=B(a4[0]!=a4[1]and A|cl==0 and 0<cm<=2048);b0=run_window_py(T,0,8,_V)
   for k in R(18):w3(u,Y+24,k,b0.ev[k])
   c8=f4(u,0)+f4(u,1)+f4(u,2);b1=f4(m,1,Y+24,200);a5=B(0<c8<=8000000 and 0<b1<=200)
   for k in R(18):K=b0.ev[k];ah=min(EW[k],K+(K>>1 if K<100 else K>>3 if K<500 else K>>4)+(16 if 100<=K<500 else 64));a5&=L(u,Y+10,k)==ah and r8(u,Y+14,k)==min(GE[k],((K+(K>>4 if K<500000 else K>>8)+(ah<<5)+2048)*336<<47)+ah)
   br,bs,d0,d2=T.B_;c9=startup_sram(m,u);bv,bw,bx=cd(m);cb=B(bv==br and bw==bs and bx<=1<<24 and m[U+18:U+24]==u[U+18:U+24]);m[AB:AB+400]=u[AB:AB+400];cn,co,cp=cc(m,br,bs,U+18,U+21,256,1,0xd83d38,64);b8=B(cn==256 and co==8 and any(m[B1:B2])and all(m[w_]&u[w_]==m[w_]for w_ in R(B1,KB))and m[A3]&F==u[A3]&F and m[KB:KB+800]==u[KB:KB+800]and cp<=1<<37 and c9==1408);m[A3:A3+256]=u[A3:A3+256];bz,c0=bi(m,2,4,4,1<<28);_,c1=bi(m,1,1,256,2048);a6=lambda a,l:a[AB+(l>>4)]>>((l&15)<<4)&h;Q={a6(u,l)for l in R(256)};a7=B(bz>=2 and g(U+24,0)>0 and g(U+24,1)>0 and 0<c0<=1<<28 and 0<c1<=2048 and all(a6(m,l)in Q for l in R(4))and all(a6(m,l)==h for l in R(4,256)))
   for c_ in R(16):q(U+24,c_,T.b_[c_]<<5|T.s_[c_])
   _,_,_,c2=cf(m,4096);cq,cr,cs,c3=T.p_;W=[1<<i for i in R(23)]
   for a_,b_ in T.pg:W+=[W[a_]^W[b_]]
   b9=sum(1 for t_ in R(24)if W[T.po[t_]]==PT[t_]);a0=0
   for li,(c5,cu)in S(T.l_):
    cv,c6,cw=((4,16,38),(4,16,29),(5,24,64))[li]
    for x_ in R(c6):
     vs=[x_>>i&1 for i in R(cv)]
     for e in c5:op=e&3;va=vs[e>>4&1023]^e>>2&1;vb=vs[e>>14&1023]^e>>3&1;vs+=[va^vb if op==0 else va&vb if op==1 else va|vb]
     gs=sum(1<<b_ for b_,oe in S(cu)if(oe&1 if oe>>1==h else vs[oe>>1]^oe&1));ex=r[x_]if li==0 else T.b_[x_]<<5|T.s_[x_]if li==1 else sum((T.n_[x_]>>q_&1)<<i for i,q_ in S((1,2,3,7,9)));a0+=G(c5)<=cw and gs==ex
   ab=B(0<cq<=215 and cr==63 and 0<cs<=123 and b9==24 and a0==56 and 0<c3<=1<<55 and 0<c2<=4096);bb=cb&a7&ab;bc=s13_out_sram(m,[0]*16,w,I(MP));ac=1
   for y in R(2048):
    for n_ in T.n_:
     cy=(1 if y&2 else n_>>1&1)if y&1 else(n_&y)>>1&1
     for b_ in R(2,11):ai=y>>b_&1;cy=(1 if ai else cy)if b_==6 else cy&ai if b_==8 else cy|n_>>b_&1 if ai else cy&(n_>>b_&1)
     ac&=cy==y+n_>>11
   assert aw&O&bb&ax&b8&a5&ac and bc<=1024 and a0==56;ob={"sfs_ok":al,"sfs_sram":aw,"disjoint_21":am,"packed_utab":T.pk_,"mem_bytes":30560*32,"nk5_ok_24":an,"lut3_ok_56":a0,"rec_u5_524k_fails":av,"tag_ok_1024":p,"csb_2048_ok":ac,"p0a_live_ok":O,"adv_sram_ok":bb,"p0b_ok":ax,"p13_ok":b8,"p4_exact_ok":a5,"s13_aux":bc}
  ap+=[ao(ar,ob)]
 return ap
def bn(k):
 _,_,d=aq(8,8,1);c=[]
 for t in k["trials"]:
  a=t["trial"];g=h=None;b=None
  if a<G(d):e,i,f,l=d[a];g=j(">32I",*i+f).hex();h=j(">32I",*i+l).hex();b={"tier":e,"f8":B(F8(f[8])),"f9":B(F9(f[9])),"f10":B(F0(f[10])),"f11_tier":F1(f[11])};assert b["f8"]==1 and b["f9"]==1 and b["f10"]==1 and b["f11_tier"]==e
  c+=[ao(a,b,g,h)]
 return c
def bo(z):
 T=o();b=[];D=z["experiment_id"][-1]=="d"
 def a(n,m):u=by(n,m.ev);return u,sum(1 for k in R(38)if m.c[k]>u[k])
 for t in z["trials"]:
  c=t["trial"];w=None
  if c==0:
   if not D:m=run_window_py(T,10000,1024,EW);F,r=a(1024,m);d=sum(abs(m.c[k]-RO[k])for k in R(38));f=sum(abs(m.ev[k]-RE[k])for k in R(18));assert r|d|f|m.vf|m.ca==0 and m.gt1==9 and m.gt2==5;w={"win_id":10000,"n_cvs":1024,"cdiff_l1":d,"ediff_l1":f,"thm41_viol":r,"verif_fail":m.vf,"good_t1":m.gt1,"good_t2":m.gt2,"gates":m.gates(),"thm41_ub":sum(F[k]*OC[k]for k in R(38))}
   else:x=M(f"nat|{t['seed']}");g=x.getrandbits;h=g(48);A=E(g(32)for _ in R(4));m=run_window_py(T,h,1024,EW,A);_,C=a(1024,m);i=m.ev[1]+m.ev[2];assert C|m.vf|m.ca==0 and m.ok and m.gt1+m.gt2>=1 and 55000<=i<=76000 and 45000<=m.ev[4]<=65000 and 45000<=m.ev[5]<=65000 and 5000<=m.ev[6]<=8600;j=50,350,200,10,400,500,100,100,60,60,50,30,20,500,200,50,20,5;m2=run_window_py(T,h,32,j,A);_,G=a(32,m2);l=B(all(m2.ev[k]<=j[k]for k in R(18)));_,s,y=dc4_drive_sram(T,x,2,8,EW,GE);p=E(e+100 for e in EW);_,I,v=dc4_drive_sram(T,x,4,16,EW,p);q=B(all(r8(T.M,Y,k)<=p[k]for k in R(18)));assert G|m2.vf|y==0 and m2.ca&l&v&q and s==2;w={"nat_cvs":1024,"nat_t1":m.gt1,"nat_t2":m.gt2,"nat_band":i,"nat_bmh":m.ev[4],"nat_claw":m.ev[6],"nat_viol":C,"tight_abort":m2.ca,"tight_ok":l,"drv_wins":s,"drv_halt":v,"drv_ok":q}
  b+=[ao(c,w)]
 return b
def bq(ss_):
 m=M(f"w1011|{ss_}");g=m.getrandbits;e,i=aj(D[2],D[3],TE[0],TE[1],TE[2],TE[3]);a,b=[],[]
 while G(a)<16 or G(b)<16:
  j=g(32)&(~n&F)|f&n;c=e-j&F;k=F1(c)
  if(k==1 and G(a)<16)or k==2 and G(b)<16:
   h=i-Z(TE[1])-H(TE[1],TE[0],j)-K[10]&F
   while 1:
    l=g(32)&~Z8|j&Z8;d=h-l&F
    if F0(d):
     if k==1:a+=[(d,c)]
     else:b+=[(d,c)]
     break
 return a,b
def bt(p):
 eid=p["experiment_id"];d=[];s=az();b=(1,)if eid[-1]=="1" else(0,2,3)if eid[-1]=="3" else(4,6)if eid[-1]=="6" else(5,);l,m,_=aq(32 if 1 in b else 0,48 if 5 in b else 0,0);e,f=(-86.0,-70.0)if b[0]<4 else(-87.0,-71.0);a=2 if G(b)==1 else 1;k=80 if a==2 else 112
 for t in p["trials"]:
  g=t["trial"];c=None
  if g==0:
   sd=f"{eid}|{t['seed']}";n,o=bq(sd);h={m_:[0,0,0.0,0]for m_ in b}
   for ri in R(a):
    u=b4(sd if a==1 else f"{sd}|r{ri}",k,b,s,l,m,n,o)
    for m_ in b:i=h[m_];j=u[m_];i[0]+=j[0];i[1]+=j[1];i[2]+=j[2]/a;i[3]=max(i[3],j[3])
   c={"disjoint_cars":7}
   for m_ in b:r=h[m_];q=round(math.log2(r[2]),5)if r[2]>0 else-999.0;assert r[1]==0 and r[0]>=2 and r[3]>=4 and e<=q<=f;c[f"m{m_}_hits"]=r[0];c[f"m{m_}_alive"]=r[3];c[f"m{m_}_vf"]=r[1];c[f"m{m_}_log2"]=q
  d+=[ao(g,c)]
 return d
def main():b=json.load(sys.stdin);e=b["experiment_id"];a=(bj if e[-1]=="a" else bn if e[-1]=="s" else bo if e[-1]in("y","d")else bt)(b);print(json.dumps({"schema_version":1,"trials":a},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
