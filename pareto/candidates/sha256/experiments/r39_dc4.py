import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
R=range;O=enumerate;E=tuple;G=len;B=int;M=random.Random;i=lzma.decompress;N=struct.unpack_from;c=struct.pack;F=0xFFFFFFFF;z=0x3FFFFFFF;Z1=2097151;r=524287;Z3=131071;h=65535;Z5=16383;t=4095;Z7=2047;g=(1<<64)-1;W=(1<<256)-1;I=list;Z8=1<<30
b=i(_b85(";6o=8Og{ij3(d}G48WSENE~Td?|0sZ#YTE9x*dg>w?Cr3@`G~_ycS#zCbu}teD<BV+xm!P>}9-H@d?11y%Bu07tNpQ90t#PyC{@&0(uL`Llyk!drEfZqW|{;Sj@ZUoQA-^5EsrU+}&7q%ry3t75shFTsZoadvKb+%DgbdKX=HApF-)$H^o3H(!toY6^n^#$d3UKm@Yx^?HIA4M8UTCwM^$~un3Fce=hhRV>DcgWg(6{_jPYdG~gZ77)662FRU9$hFm4rUwco^)Wnv>-nrvq>LFWk{_=m5M_wYHe{t&^?PuJ`tR|XYTop4BgAcV{2v*D@V2~!?09ULotez<Di$_K-M@r0lXc<NJvA8S8bBW{SAAn9+t78K%`w+flUop{go!JbsV)k}J^O3;*|6YGh9lpk8TyG)Y<YTxXMEh)tX240{ww(ZSto(62wIvHTt2t90yj#XJUbmZRVx7iwAoEb^#u|1^xQ}*+V6Qz8jI^)arh|REF8ofg^9pQz^Ut2@lJf`XZe&NJ4bL5%h;<0e1hlxJex$){OC=B05!?c(L+bgOMV}qC|GW&Wl57e1mMtzE;-V9qL3jmg<Jbdv${=C4kNb(7WIGfq0pH3(^(f(g8M{Xi*a+C>>rR<O)W^)r$ejOBVL>pVov3I@bLk_hb@<*kbvtPcy1_G`-1uih#8(ARsw3-rd3rrg0uDQuX%uR|n^4sxUHf`@2#<T)aFk}WSCm@Y9|n#3Nfn-3OqL76WpM$Hm}UG6kDaz_Q7FqK`Ud9!)9T<3sHaNdyokrBlTHy?M!blpyYLp40+M_eFeq#YeGQJoGHobnVd$LK8%ffBv48yf@K%(zv|Il)l~I#~?=l=c>Z5vAMsfEBKg)Rc6Q9K&PCNXV%1fp9CkMlq6U)4rX9E)5`2pcOA<gF5Z>T&2+%UtHW!oq706XOL<~bPc$LDr|J8o*}sn;8I&|g~3h&^Mpkj}YwocZK}C$yP`$UHo30GzXj4zs4%^u7^+m+JuM>3}oxL@m5qA_$p8$yvsKov#bcWL^5+qM_#jU(9qG-dDs<ar5xqx-Gdz)EOAnB%4eFqLIZBpg26@*oM<^xnNW=hlQ5FfSHED>J8@Iop-kI4HO_l4Pf3N2n_V~$hxGH0wcTGX$$QL&q`FFq8}EG*FYVaDKp?G2P+*46Vs3z-qKqxyA<Y?Hfik?Th$hNTzX^Pvo_scdV_kHu+;Pak~Pr@HinV)DIM`YsyAh?Xb63%ehS}fGp%2U58t6c3n&<&V1kKDZ(To-N<-{rh%Dti<vQ_)-^(?2h-Izi1{^oPcN(X1R2~>iZ+I!c{mZ3qThgub5#jIYf7GO-d>MEuuW&OPQ{N}JHrcHXoX!fsapo9iPwq!D3#j*&(q7WQTVo!pB#1T#-uQXXDw~6V0saMXW5vv=3M9MTyZ(3vyp5YGOH~ixb)28w9#O)9zb@N%YOVq6F@ep?j_PZ@C7Zo!>+&UON{@l?CDXkOzvmG&5ng2QaFm7v6yn7)wAdYi?D7YY1n?&{d$8;Ma%mU1x86-6X2Gf0sxAud&H)uSr3=M<1dJoB`~Bz-t8SmldSySSu^fscufV;@QqC>3Xkt((e=FtODL+8&`nOREG_PXtsW?xD94t2olZzBDLv+0)te!I%5@%kY7eFWt0k8h`*TK_`!VDvAl!UATcAi}>7*lg*hPR7}o|e0*xlI_{(hR3bNNED)h%bLmVm^7DWM>JR_V%&nCC&4-Wz3W6ky<Qt7R@`UjhJXr4JiIe_0Qw$>7nACfz{1@ZB{O@u54`dz{y=hU?S@pMNLA(qS#GjB4>m|7RjBl<Q(yZG=*cSS<5t4CKRttS|}jjBEWt^I1nkh$O=5XXh#PN<6&0vTKR7yZDACW7aCg8-I%U37z$ZlpDhXy#k)^z_uL(10v}{6z_>TYYtW~gz>j7e$^i?%H*K#kCCJh8sz8l*zA&)4saI*Jrt7gbQ%4Dz?$#}q&r^*7N6p}M4D}mcXt6t&i-T~c5_?k8c(uaIJl^<FvgtHRJ^;w71nOR{@jKSQ_%P-Ri#|qE?3n0@!$|ROtp{msBIaoo?8G%qyI4WzvTW!EphnxQX&lV>*qZ>hkaq<HyCg%~{n?+DLsJ~|3^*q;&Bwi)w_~c0`>MZ{bT4PuD`5!s7XG)EWm*f^r`v5-C)~1mi2RK#;kr19N1?|Jr@cv7|HwQ7{Nf$A)yy5x?v2IXIP6j^i~?wwgI^x5V-<A8DQI7rOqgD~A&&H}_(FLj(=9rkiU1Rtiw{bPm}cxytTf1T5>^RpQd2<U?6_}IKgq$kbNe26BpYj$$^0+F$nH8MOcQ#Taq+iHj<2{(JKtH>z(;x`cUOU`)Vlzh5M;1WSuW^C4zjI$9(xivL)V~Ju?SKs0`qd%jdPLnp}=7eX+I;*l!V&KrNK&$9sn66VEOSguLvQgY|VsX5PkrXodTzqf-2I{_(9MWT{F{R0hw9cg%xww5LG%<m~?jiZ6WNd-D7{pqYg9mr<$m94CBXU4n%~~G1s%TAI0*L-teVdF7kK~p#=QfZ;Xedw~p8p*pHNad~P(zoaAb@WAZ!|CPrCZ8h=#P3}|m5=};Y~Ry15nCEy-o3l<0^0St8>>mKo#2aJcHkEN$3JSApV;G!_tDu%Q5kHrTcL~veA^G5GS!jroa)DmULxF%=5|L!97C0_;orcvh{N-~<FNa>Kr;bQO2t%5f=x+Ag%UY+6K4o)`roaRRIzuQjwWGH{&Y=l?+T~j;IqSBO)9vx@;nY}ws^rR<h)F;<FBF?6Ps%LPG3{(ZEoz6rfR$jx5bCkA80uvF$3YWmAv0!-cQac~f`JzY;*g)Z6TmgC7YCUK_KqjYKEwGK_XdZ?&?q4C>DSc9TOJO4lRVtUBuT;(U6>?W_{q#hVA`9{2*6j3$jxkV|6@)i2k7_-1U_V@L|M<ALnfK2^fzz=!n3Ggwc;T*^E<j}c_h`1NNc;7P2G{S<4^(#}=2<H}zAt~uhAopyW2f>A8TX5qUQ|j5X-#4Vaq>@=W1{I^(!vpOLd0<n-=>)iHTI-3tG3=JT+f5Q;YS)wJ6rx8$z@PUP(bD>QLzCb&*NZMMDcrt+SpICf?RRxIR(I+D2mFPhQ1#IH9TlGfR=*fA1jHm43(F$+Ay&kBw0nC<IUjYBH;jt^9M9dnf2#T?9}l-_)p=Z0q;f^jfYzPmSz5iYm*dvLP5%x5Lpr|%Qtzw#P0o@w*(a$nr1P=rFgN`j&0Elr!BB)VK<wkz?Tz2`cRpauh~wL-b#&7W2<C8$JKu&P!4+WA=6V{;(ny6mZOoB$$kM_6Cv{gQpdk<{ZwAsj)LDI5Z_v?hOP$*`=#i3QXdf^E|dYrsZ@9|Omf>Dh=D6Re1U^7^oUom5EfL5=$uFB_l9PiQ;pW5@fETYc%A(6Q5e`#EL}Yi#FQ!|%Fg+Bf)&6(&x|cAy@>S(cmI*Z4}&9%t-~g-y!bzYX#Sb{tzy#pYO@9MO|Za@lZzWF>)8kev0~m5Oa8_RcJKRJ2ZCs;T5RrCJmX>{jl#k$Nx7j7#|KBHe-m8ZG>GsQc+{IIR*E<)2$S<NzA?(^Co*f4^d>@&6V8h!-O~Ydsb%B!Nny34@(m!XJ*@y>7@>|0t_MkDYfYJ|@BcRrxChO@hQt~$55rb7%d+wH$VJBh5dgTV#oNS-^tA<2un_MPU=WJ-`JLE7=&pGq)tVJLYrLDLuU6CcfBy$x#7b=aNVq)$Df^E!tZ*Mq?Ez?io)(JJnUD^PlNw#Eu(?U0E%?4;DVO7R5xOeQ=+`u!ay~Lc>09~pZX!mDIjz4r*vNs}Y6L9o&tXUI?JIY!dl(ZDml<iXty0nBoN_bJZ)KKu8n5Hbm#fJRU$<n&KxT^sNRq7>$im4;o>CDmeF?=slBe6`eSG5jAIaBaV?`hB8|;gpD`ytB&xAJgf|}TI5kzcei7oT1RsZ@xf@l^G>?m>7&6-pMwAG`~R6p|II6s7ZFkyWc$M=LiSz((+>i~ECAC`7;^D+tRQ?0<XhV^w@{}bbhE)KP-9_ajE5k>UL!CR_HIaWxO{}txB6DlbjFUy;EnPixr?qrfbnpo?=t9wg|?EGyNWLZHu-!M<V;~43(EVC<xA`6>T%Ep<_1&rTQVg%a)X7nr#jig|U&9lbX6sa+6oyw7r1<iutY^kK&g$6&Vy}=V_te>z0HBw)jl|kP}Yz>apvc_Y~K7fX?u{R}#)L?2t#}8`Ir#@|+c0O6>K%Ol>Fr-mGl7Z&RFAW70sR$c=APY@q<NpILLCG<aaS}Hs8#AeCY7Z1p)Iu(?NkQZdoQ>cj*F*<o9`p_qH@m%hY$&euyyop453hev4^_=<Xvzr6dzP&8R7&9?Ap&LG!C5O~yR(5z&JmyW4}Um_D`~_uXusWy5##(wyaYtH(mO4_TihbN#XgX_;3avc9FNvcnhiQo%P$!}n2Z8eICdu-PS6D=i_r@5O|r6S3aug%85lo=q^d%qKey$|_|;axGmCByw>2?cWEnA$mg+4}?3j=Y5<&{kK?HNph6<UD!v~v^A=H9TQ;}GmGWr0S=LqW-qQZgd$DB3sQ70+|(?m`>iTL~#V#iB<fqmsmKG5{zGG&G11Rt6mTaL-)>z28uEo!mY*|em)UgAt`XsLs8FMiGrPdUbZ89YOH{LpY6ry*ya`jb5$j`}f*o_rsd0^0n!aQ(`#{&D4Lm<;`r8Fb9vnpa7T<djEU1gQ42g7R_?K=iJ#SORhj(}ncwD(}ur<Wl%hV6f<to)xuNrsn@)kj4B>ulbLl5Y=x7BK7`X1pNvw7j>Ux9Q?r5kf4A}947TFmVENRs4$~(P4r1Z?suM-!Qh+<Ny^`AtzyPevoP-1_CDg`rP-k6hR#J7&QHNK-6=s5=H}B#=)ZE&=TK)$B!oUY-36*6mP214vSw<<Ppfq@*f_&r6y~GEu_H}BNkw0HyB}9cB*c;KpkKQOy5GqFj*TK>FEOjx@feznYm<#{&g+JVlPT3iAP+;2*GtW<%~f^p${l>5a(F;a4>M0t@wYFi!dO)qm~vR82sDaNP!y1Rr-5X#Cd$$+6P}>Hlwn(9w~L=%V#ad;-e%o!Yp)z{2YMTwFVYV|{nD?DsUnNh6Az6Y^Zth7K?JsGF6o)|U5@%*txzC3nN#y8;e)0)7-Wmrm$klq$Wxtc7-K7M1^i|F-5`1ewbhT27Mbs41e~JG`4_Pv!DSI;^c0ev7W^YoUWnd6k0a?QesH`DjPpUM&|=Zr=JgsxTk}!IMqzePD`|Hf4BZ8N+g-tGmpioi0<2zXxQyAxMHG_xQsQ0O>LL>@&?;mkhQ*<bOQ5ed9gP4>AeV9lVG<g@Lgcwv`b)Z<4R4P7VvrS+xt(?wP?kE*HX{nn5I0<i(w90uF*w|0R5IzWzF8t(Z4WN%UVW<zWJoA<4{-_A#CJMZ_iNbh)$g(Fh@sS=tNhq?yuH&(X~a;AinprvG8NJ&EcvdCNM9hu;vYHRO8%e#SfRyK#Q4KI`WGSi=9sZ^Mdap*{}A|oi(Wdaf$uk}>bAju26$>Tk(8t}f+ZSDagEDhgf~<Q)TZd@AxZvl(hPU<NV)AD&OgxwPFz>9*+%=l*6;cGrKbHIJ&O&=IX=+BNJ!Kjl;w43M4+vUdbZD8X3D|MpUKA8KE;l}=(l-4O$)85?yQx#9);x1l{sCVjS<|c2to0(M8_Qw<Ee?XEsB?AwR7?r465T~aVN~zBrK!m-;fQt9Vo4s{OLL5c)Vn2t+A<eaQBQTXo^vpMCE&-=Zmvu`(}y~Vrtu52fef!!~^y~y=?*QS`FQK)z9w1Qjw51Sr~lEI3*u0(AEK<(oA`B{69i?g&?x%|LOD0I(l}iucsQp=AQ%9B)a@J6{eE8*M}1Tf}mL8$q&`N_(C=iW#pNv)GeGaHXzPyz>HLmT<SEJ!E7Q;nX7fbZOZ(>Cv-X#trp-xO)4qou#`{$2#(W}IY3es=s)4o2+7Or2~5ohPV8_IOmecT$w%EdBOIy#"),3,None,[{"id":33,"lc":0,"lp":2,"pb":1}])
K=N("<39I",b,0);j=N("<760H",b,156);A=N("<307I",b,1676);p=N("<18Q",b,2904);_K=b[3048:15912];s=b[15912:];IV=A[0:8];f=A[8:16];n=A[16:32];TE=A[32:36];D=A[36:40];TW=A[40:44];C=A[44:60];_P=E(A[60+5*i:65+5*i]for i in R(7));EW=A[95:113];_V=A[113:131];RE=A[131:149];RO=A[149:187];k=A[187:205];PT=A[205:229];m=A[229:231];l,T8,D9,T9,Q,u,P,G6,W17,FC,TC,W2_,S,d,K1,y,K3,q=A[231:249];HN=A[249:251];HK=A[251:253];CO_=A[253:269];OC=A[269:307];CS_=E(9246132+(o<<5)for o in CO_);W_TOTAL=336<<58;GE=E((((s+(s>>4)+(u<<5)+2048 if s<500000 else s+(s>>8)+(u<<5)+2048)*336)<<47)+u for u,s in zip(EW,p));x,B1,B2,B3,KB,AB,A3,U,Y=0,16384,20480,24576,28672,29696,30208,30464,30496
def ic(a,b):return c39(a,b)==c39(a,[(b[z]+C[z])&F for z in R(16)])
def S0(x):return(x>>2^x<<30^x>>13^x<<19^x>>22^x<<10)&F
def Z(x):return(x>>6^x<<26^x>>11^x<<21^x>>25^x<<7)&F
def V(x):return(x>>7^x<<25^x>>18^x<<14^x>>3)&F
def s1(x):return(x>>17^x<<15^x>>19^x<<13^x>>10)&F
def H(e,f,g):return g^(e&(f^g))
def J(a,b,c):return(a&b)|(c&(a^b))
def cz(x):
 r=0
 if(x&h)==0:r+=16;x>>=16
 if(x&255)==0:r+=8;x>>=8
 if(x&15)==0:r+=4;x>>=4
 if(x&3)==0:r+=2;x>>=2
 return r+(0 if(x&1)else 1)
def F8(w):return((V((w+l)&F)-V(w))&F)==T8
def F9(w):return((V((w+D9)&F)-V(w))&F)==T9
def F0(w):return((V((w+Q)&F)-V(w))&F)==u
def F1(w):
 d=(V((w+P)&F)-V(w))&F
 if d==536919648 or d==0xE000BE60:return 1
 if d in(536919520,0xE000BDE0,536952416,0xE0013E60,536952288,0xE0013DE0):return 2
 return 0
def c39(j,k):
 w=I(k)+[0]*23
 for i in R(16,39):w[i]=(w[i-16]+V(w[i-15])+w[i-7]+s1(w[i-2]))&F
 a,b,c,d,e,f,g,h=j
 for r in R(39):l=(h+Z(e)+H(e,f,g)+K[r]+w[r])&F;m=(S0(a)+J(a,b,c))&F;h,g,f,e,d,c,b,a=g,f,e,(d+l)&F,c,b,a,(l+m)&F
 return[(a+j[0])&F,(b+j[1])&F,(c+j[2])&F,(d+j[3])&F,(e+j[4])&F,(f+j[5])&F,(g+j[6])&F,(h+j[7])&F]
def dw(a):h=c39(IV,[0x44433452,a&F,a>>32&F,0x52484F57]+[0]*12);return(h[0],h[1],h[2],h[3])
def R1(b,m):
 a=[b[3],b[2],b[1],b[0]]+[0]*16;e=[b[7],b[6],b[5],b[4]]+[0]*16
 for r in R(16):c=(e[r]+Z(e[r+3])+H(e[r+3],e[r+2],e[r+1])+K[r]+m[r])&F;e[r+4]=(a[r]+c)&F;a[r+4]=(c+S0(a[r+3])+J(a[r+3],a[r+2],a[r+1]))&F
 return a,e
def ST(s,k,w):a=(s[7]+Z(s[4])+H(s[4],s[5],s[6])+k+w)&F;return[(a+S0(s[0])+J(s[0],s[1],s[2]))&F,s[0],s[1],s[2],(s[3]+a)&F,s[4],s[5],s[6]]
def vg(j,p,q,s,t):
 A=[j[3],j[2],j[1],j[0],p,q,s,t,*D,0,0,0,0];E=[j[7],j[6],j[5],j[4]]+[0]*8+I(TE);k=[0]*12+I(TW)
 for r in R(12):
  d,f,g,h,e=A[r],E[r],E[r+1],E[r+2],E[r+3]
  if r<8:b=A[r+3];o=(A[r+4]-S0(b)-J(b,A[r+2],A[r+1]))&F;E[r+4]=(d+o)&F
  else:o=(E[r+4]-d)&F
  k[r]=(o-f-Z(e)-H(e,h,g)-K[r])&F
 u=[(k[i]+C[i])&F for i in R(16)];l=I(k)+[0]*4;m=I(u)+[0]*4
 for i in R(16,20):l[i]=(l[i-16]+V(l[i-15])+l[i-7]+s1(l[i-2]))&F;m[i]=(m[i-16]+V(m[i-15])+m[i-7]+s1(m[i-2]))&F
 n=F1(k[11])
 if l[16]!=G6 or l[17]!=W17 or((m[16]-l[16])&F)!=0xF7801000 or((m[17]-l[17])&F)!=(3<<30) or not n or not(F8(k[8])and F9(k[9])and F0(k[10])):return 0,k
 a=I(j);c=I(j)
 for r in R(18):
  a=ST(a,K[r],l[r]);c=ST(c,K[r],m[r])
  if(r==7 and a[:4]!=I(D[::-1]))or(r==11 and a[4:]!=I(TE[::-1]))or(r==16 and(((c[0]-a[0])&F)!=0xFCFF0000 or((c[4]-a[4])&F)!=256))or(r==17 and(c[0]!=a[0]or((c[4]-a[4])&F)!=0x807D6401)):return 0,k
 return n,k
def rec_u5_bp(T,c,h):
 v=[(c>>(5+i))&1 for i in R(25)]+[h>>i&1 for i in R(5)]+[0]*G(T.g_)
 for k,g,a,j,b,l in T.g_:d=v[a]^j;f=v[b]^l;v[k]=(d^f)if g==0 else((d&f)if g==1 else(d|f))
 u=0
 for b,e in O(T.u_):u|=(v[e>>1]^e&1)<<b
 return u
def _b8b():a=[0]*30560;b,c,_=advice_b8b_sram(a);return b,c,[L(a,16,i)for i in R(19)],[L(a,19,i)for i in R(19)]
def b2(b,a):return((b>>8)+(a<<8|a))&t
def b3(b,a):return((b>>8)+(a<<7|a))&t
def u5_(d,c):b=d>>14^((c<<2)+c);a=(b>>5)+(b&31);return a-31 if a>=31 else a
class o:
 def __init__(S_):
  S_.M=[0]*30560;S_.lp=[sum(1<<l for l in R(256)if(l>>b)&1)for b in R(8)];M=S_.M;a=_K;t=I(N("<24H",a,0));S_.n_=[(-k)&Z7 for k in t];S_.b_=I(a[48:64]);S_.s_=[];Y=0
  for f in S_.b_:S_.s_.append(Y);Y+=f
  assert Y==25
  for u in R(24):w6(M,U+12,u,t[u])
  for c in R(16):w3(M,U+24,c,(S_.b_[c]<<5)|S_.s_[c])
  g=lambda b,i:L(M,b,i);n1,n2,n3,sa=advice_slp_sram(M);S_.p_=(n1,n2,n3,sa);S_.g_=E((30+i,e&3,e>>4&1023,e>>2&1,e>>14&1023,e>>3&1)for i in R(n1)for e in(g(200,i),));S_.u_=E(g(240,i)for i in R(32));S_.pg=E(((g(260,i)>>4)&1023,(g(260,i)>>14)&1023)for i in R(n2));S_.po=E(g(280,i)for i in R(24));S_.l_=E((E(g(300+(X<<5),i)for i in R(g(402,X))),E(g(324+(X<<5),i)for i in R((11,7,5)[X])))for X in R(3))
  for wa in R(2660):M[wa]=0
  v,w,_=advice_b8b_sram(M);S_.B_=(v,w,[g(16,i)for i in R(19)],[g(19,i)for i in R(19)]);a0=(G(a)-64)//2;pv=0
  for bi in R(25):
   o=bi*256;ab=AB+(bi<<4)
   for l in R(256):pv=(pv+((a[64+o+l]<<8)|a[64+a0+o+l]))&h;M[ab+(l>>4)]|=pv<<((l&15)*16)
  S_.pk_,_,_=stage123_sram(M,v,w,U+18,U+21,1<<19,1,0,0);a1=(K3-q)&F;n=s1(TW[3]);m=A3
  for ti in(0,1):
   for u in R(24):
    a2=(-(HK[ti]<<11|t[u])-n)&z;s_=[(0,0,0)]
    for i in R(32):
     K,P,Q,a4,kc,cb,kb,a5,T=(x>>i&1 for x in(D[1],D[0],TE[1],TE[0],K1,a1,a2,d,S));B=[]
     for p,ce,a6 in s_:
      for x in(0,1):
       se=x+kc+ce;r=se&1;a9=se>>1
       if a5 and r!=T:continue
       if i<30:
        mj=K&P^K&x^P&x;ch=Q&a4^((1-Q)&r);W=a6+cb+ch-mj-kb
        if W&1:continue
        s=W>>1
       else:s=0
       B.append((p|x<<i,a9,s))
     s_=B
    A=[[],[],[],[]]
    for p,_,_ in s_:
     if F1((y-p)&F):E_=(p+K1)&F;a7=(K3-J(D[1],D[0],p))&F;a8=(a7-(q-H(TE[1],TE[0],E_)))&F;K_=(-a8-n)&F;A[K_>>30].append(p)
    for h2 in R(4):
     C=sorted(A[h2],key=lambda x:(x+K1)&F);f=G(C);assert f in(8,16);mi=ti*96+u*4+h2;M[U+(mi>>4)]|=(f<<9|(m-A3))<<((mi&15)*16)
     for j,p in O(C):M[m+(j>>3)]|=p<<((j&7)*32)
     m+=f>>3
  assert m==A3+256
class _MT:
 __slots__=("c","ev","ok","gt1","gt2","vf","ca","cf")
 def __init__(S_):S_.c=[0]*38;S_.ev=[0]*18;S_.ok=1;S_.gt1=0;S_.gt2=0;S_.vf=0;S_.ca=0;S_.cf=0
 def gates(S_):return sum(S_.c[i]*OC[i]for i in R(38))
TM=E(j[i*38:(i+1)*38]for i in R(20))
def t41(c,f):
 a=(1,c)+E(f);e=[0]*38
 for g,b in O(a):
  d=TM[g]
  for k in R(38):e[k]+=b*d[k]
 return e
def run_window_py(T,wi,g2,ef=None,rh=None):
 m=_MT();C=m.c;Q=W;CO=CO_;M=T.M;lp=T.lp;da=s1(TW[3])
 if rh is None:rh=dw(wi)
 def L(n=1):C[36]+=n
 def cc(*a):
  for i in R(0,G(a),2):C[a[i]]+=a[i+1]
 def n3():C[2]+=3;C[3]+=1;L()
 def n6():C[2]+=7;C[3]+=1;L()
 def ac(a):
  nonlocal ab;C[14]+=1;L()
  if ef is not None and m.ev[a]>=ef[a]:m.ca+=1;ab=1;return 1
  C[15]+=1;m.ev[a]+=1;return 0
 def ea(a,c,b):L();C[35]+=2;return((a^c)^Q,a|c)if b else(a^c,a&c)
 def di(c,a,b):L();C[35]+=2;return((a^b)^Q,a&b)if c else(a^b,a|b)
 def B(v,c):return(v^Q)if c else v
 def dk(a,b,w):C[0]+=1;L(2);return(Q if a else 0)if a==b else B(w,1-b)
 def cq(a,b,c):return N(N(M[B1|a&t],M[B2|b&t]),M[B3|c&t])
 def dl(x,a,b,c):C[a]+=1;C[b]+=1;C[c]+=1;l=x&-x;return cz(l),x^l
 def dn(x):C[30]+=1;C[31]+=1;C[29]+=1;l=x&-x;return(cz(l)if l&F else 32+cz(l>>32)),x^l
 def bx(a,v):
  o=[0]*11;c=0;L()
  if v&1:o[0]=a[0]^Q;c=a[0]
  else:o[0]=a[0]
  for b in R(1,11):o[b],c=ea(a[b],c,v>>b&1)
  return o,c
 def X(a,b):C[35]+=1;return a^b
 def N(a,b):C[35]+=1;return a&b
 def O(a,b):C[35]+=1;return a|b
 def at(a,b,v):return X(a,v),X(b,N(a,v))
 def d8(i,g,n,d,j,c,a,b):
  h=e=0;L(3)
  if(c&1)==0:
   k=i;l=X(g,n)
   if(c>>1)&1:f=l^Q;m=N(d,j);e=m^Q;a,b=at(a,b,m)
   else:f=l;e=O(d,j)
  else:
   k=i^Q
   if(c>>1)&1:f=g;e=d^Q;a,b=at(a,b,d)
   else:
    f=g^Q
    if(c>>2)&1:h=2;c=(c+8)&31
    else:h=1
  return N(k^Q,f^Q),e,h,a,b,c
 def d9(c,d,e,h,i,f,g,a,b):
  if f==0:j=X(d,i);k=(O if g else N)(e,h);return N(c,B(j,g)),*at(a,b,k)
  if f==1:return N(c,d^Q),*at(a,b,e)
  return N(c,d),a,b
 def mr(a,b,d,c,e):
  L(2)
  if d:f=B(e,b);C[35]+=4;return(a&c)|((a^c)&f)
  C[35]+=1;return(a|c)if b else(a&c)
 def cr(a,b,f,c,g):
  L(2)
  if f:d=B(g,b);e=X(c,d);C[35]+=3;return(((a^d)&e)^d),e
  C[35]+=1;return((a|c)if b else(a&c)),B(c,b)
 def xr(a,b,c,d):
  L()
  if c:a=X(a,d)
  L();return B(a,b)
 def fy(V,W,Y,Z):
  r,s,t,m,u,fb,v,w,x,y,z,A,cd,ce,bl,D,f4,E,bn=V;C[15]+=5;C[13]+=6;C[0]+=2;a=((Z>>15)-(65528|W))&Z3;f=(a-1)&Z3;F=(((a^f)>>1)&1)==0;n=(((a^f)>>2)&1)==0;k=(a&127)!=0;C[3]+=1;L();c=(a+(Y>>15))&Z3;G=(c+1)&Z3;H=(c-1)&Z3;l=(((G^c)|(H^c))&31744)==0;C[3]+=1;L();I=J=0;K=(E>>2^a>>7)&1;M=a>>8&1;P=(a>>9^(1-(f&1)))&1;dr=c>>10&1;d3=c>>11&1;c9=c>>12&1
  if k and l:L(14);C[0]+=3
  else:L(2+(8 if k else 6)+(5 if l else 0))
  if k:d=(B(t,K),B(v,M),B(w,P),B(r,(a>>1^a>>10)&1)if F else B(x,(a>>10^(1-(f>>1&1)))&1),s if n else y);I=((((a>>2)if n else(1-(f>>2&1)))^a>>11)&1)<<4
  else:i=[dk((a>>(b+7))&1,(f>>(b+7))&1,m)for b in R(5)];d=(B(X(t,i[0]),E>>2&1),X(v,i[1]),X(B(w,1-(f&1)),i[2]),X(B(r,a>>1&1)if F else B(x,1-(f>>1&1)),i[3]),X(B(s,a>>2&1)if n else B(y,1-(f>>2&1)),i[4]))
  if l:e=[B(z[b],(c>>(10+b))&1)for b in R(4)]+[B(A,c&1)];J=(c>>14&1)<<4
  else:
   fp=N(m^Q,u);fm=N(m,u^Q);o=[]
   for b in R(5):p=b+10;gz=c>>p&1;q=((G^c)>>p)&1;S=((H^c)>>p)&1;L(3);o.append(B(0 if(not q and not S)else(fb if(q and S)else(fp if q else fm)),gz))
   e=[X(z[b],o[b])for b in R(4)];L();e.append(X(B(A,c&1),o[4]))
  x0,x1,x2=(B(cd,K^dr),B(ce,M^d3),B(bl,P^c9))if k and l else(X(d[0],e[0]),X(d[1],e[1]),X(d[2],e[2]));g=bn^I^J;T=X(d[3],e[3]);h=X(T,D);g8=O(N(d[3],e[3]),N(T,D));j=X(X(d[4],e[4]),X(f4,g8));ax,c2,md,h,j,g=d8(x0,x1,d[0],d[1],e[1],g,h,j);go,h,j=d9(ax,x2,d[2],e[2],c2,md,g>>2&1,h,j);L(2)
  if(g>>3)&1:U=h^Q;g^=16
  else:U=h
  return N(go,N(U^Q,B(j,g>>4&1)))
 def fz(E,b,c):
  F,G,H,ak,aa,fb,I,k,J,K,g,l,M,P,m,S,T,U,d=E;C[0]+=4;L(8);n=(U>>2^b>>7)&1;o=b>>8&1;V=c>>10&1;p=c>>11&1;h=c>>12&1;W=B(H,n);Y=B(I,o);Z=B(g[1],p);dq=B(g[2],h);q=B(g[3],c>>13&1);x0=B(M,n^V);x1=B(P,o^p);d^=(c>>14&1)<<4;ax,c2,md,gp,gq,d=d8(x0,x1,W,Y,Z,d,S,T);C[0]+=3;L(4);e=(b>>9^(1-((b-1)&1)))&1;cu=(B(k,e),B(k,1-e));eo=(B(m,e^h),B(m,1-(e^h)));g9=(B(l,c&1),B(l,1-(c&1)));cx=d>>2&1;r,i,s=[],[],[]
  for a in(0,1):h_,a_,b_=d9(ax,eo[a],cu[a],dq,c2,md,cx,gp,gq);r.append(h_);i.append(a_);s.append(b_)
  t=d>>3&1;ga=(d>>4^t)&1;w=b>>10&1;x=b>>11&1;bg=b&127;j=[0]*8
  for f in R(4):a=f&1;u=bg-f;v=u-1;d2=(u&1)!=0;c4=(u&3)!=0;C[4]+=1;C[0]+=3;L(4);y=B(F,(u>>1^w)&1)if d2 else B(J,(w^(1-(v>>1&1)))&1);h2,ka=(G,(u>>2^x)&1)if c4 else(K,(x^(1-(v>>2&1)))&1);z=X(y,q);s3=X(z,i[a]);c3=O(N(y,q),N(z,i[a]));A=B(X(X(h2,g9[a]),X(s[a],c3)),ga^ka);D=N(r[a],B(s3,1-t));j[f]=N(D,A);j[f+4]=N(D,A^Q)
  return j
 def g0(bi,wo,V):
  cb=KB|bi<<5;ap=[M[cb|i]for i in R(11)];an=[M[cb|(11+i)]for i in R(11)];gb=M[cb|22];n1,n2,n3,n7,n9=(M[cb|(23+i)]for i in R(5));es=M[cb|28];y,gr=bx(ap,wo);ws=(wo&Z7)+(V&Z7);gc=ws>>11&1;C[12]+=1;S,cS=bx(an,ws&Z7);ds=X(n2,n3)^Q;nk=(Q,n1,n2,n3,N(ds,n1)^Q,ds,Q,n7,0,n9,N(n9^Q,N(n7,ds)^Q));gd=V&1;et=V>>1&1;L(2);cy=(Q if et else n1)if gd else(n1 if et else 0)
  for b in R(2,11):rb=V>>b&1;L();cy=(Q if rb else cy)if b==6 else((cy if rb else 0)if b==8 else(O if rb else N)(cy,nk[b]))
  h=cy;b8=X(X(cS,gb),gr);L()
  if gc:b8^=Q
  pv=S+y+[b8];C[35]+=G(T.pg)
  for a_,b_ in T.pg:pv.append(pv[a_]^pv[b_])
  fa,fd,fe,ff,fg,P8,P2,j5,j6,j7,P4,q5,q6,v2,v3,v6,v7,q7,q8,v4,v8,q9,v1,q2=(pv[o_]for o_ in T.po);p=((V>>11)+HN[0])&r;F=((V>>11)+HN[1])&r;bg=p&127;cc(15,2,3,2,36,2);dd=X(v1,h)
  def by(g,i):L();a,b,c,d,e,f=(b8^Q,dd^Q,q2,P2^Q,q6^Q,q9^Q)if g else(b8,dd,X(q2,h),P2,q6,q9);C[0]+=1;L();return a,X(N(a,b),B(c,g^i)),d,e,f
  def bz(a,v,b):return B(a,b)if v is None else X(a,v)
  def db(a,b,u):return(N(a^Q,h^Q)if b else N(a,h))if u==0 else(O(a,h^Q)if b else O(a^Q,h))
  def dc(c,u,i):A=lambda k,a,b:(O if c[k]else N)(a,b);d=B(P8,c[7]^u);e=A(7,fa,d);f=A(8,fd,e);P=B(e,c[8]);g=A(9,fe,f);Y=B(f,c[9]);h=A(10,ff,g);E=B(g,c[10]);return d,h,P,Y,E,N(es,B(X(i,h),1-c[11]))
  def do(c,u,l,m,o,n,p,q,r,s,t,v,w,x,y,z,C):A=lambda k,a,b:(O if c[k]else N)(a,b);o=N(o,l);d=A(11,p,m);e=B(n,c[14]^u);f=A(14,B(fg,u),e);g=A(15,s,f);o=N(o,B(X(w,f),1-(c[15]^u)));h=A(12,q,d);i=B(d,c[12]);D=B(h,c[13]);o=N(o,X(A(13,r,h),e)^Q);j=A(16,t,g);o=N(o,B(X(X(x,i),g),1-c[16]));E=A(17,v,j);o=N(o,B(X(X(y,D),j),1-(c[17]^u)));return N(N(o,B(X(E,z),1-(c[18]^u))),X(C,i)^Q)
  H=[[0,0],[0,0]]
  if not((bg&120)==120 or bg==119):
   e1=(bg&7)==7;r0=[p>>j&1 for j in R(19)];z,W,aj,Z,bq=by(r0[0],r0[1]);L(13)
   if e1:d0=p^((p+1)&r);d1=F^((F+1)&r);C[15]+=2;C[13]+=2;L(2)
   for u in(0,1):
    q=Q if u else 0;k8,j2,P,Y,E,am=dc(r0,u,aj);ck=X(j5,P);bs=X(j6,Y);bt=X(j7,E);fl=X(q5,P);fo=X(v2,P);e3=X(W,N(z^Q,P));h5=X(X(Z,P),Y);h6=X(v3,Y);fq=X(X(q7,Y),E);h7=X(v4,E);h8=X(q8,E);dh=X(X(P4,E),h)if e1 else(X(P4,E)^Q)
    for g in(0,1):
     cl=F if g else p;r3=r0[3]^g;r4=cl>>4&1;r5=cl>>5&1;r6=cl>>6&1;J=s6=s7=0
     def fr(I):c6=(O if r4 else N)(ck,I);c7=(O if r5 else N)(bs,c6);return X((O if r6 else N)(bt,c7),k8)^Q,B(I,r4),B(c6,r5),B(c7,r6)
     if e1:
      K=db(dh,r3,u)
      if not r3:L(3);o,m,t,n=fr(K)
      else:dt=d1 if g else d0;x,m=cr(ck,r4,dt>>4&1,K,h);s,t=cr(bs,r5,dt>>5&1,x,h);co,n=cr(bt,r6,dt>>6&1,s,h);o=X(co,k8)^Q
     elif r3==u:
      J=r4^u;L(3);m=None;x=ck if J else q
      if J:s=(O if r5 else N)(bs,x);t=B(x,r5);fx=0
      else:s6=r5^u;t=None;s=bs if s6 else q;fx=1-s6
      L()
      if fx:s7=r6^u;n=None;o=X(bt,k8)^Q if s7 else B(k8,1-u)
      else:o=X((O if r6 else N)(bt,s),k8)^Q;n=B(s,r6)
     else:L(4);o,m,t,n=fr(dh)
     if m is not None:ft=X(m,n);ba=X(fl,ft);bb=X(fq,ft);bc=X(e3,N(z^Q,m))
     else:ba=bz(B(fl,J),n,s7);bb=bz(B(fq,J),n,s7);bc=X(e3,z^Q)if J else e3
     X5=lambda a:bz(a,m,J);X6=lambda a:bz(a,t,s6);X7=lambda a:bz(a,n,s7);H[g][u]=do(r0,u,am,j2,o,ba,X5(fo),X6(h6),X7(h7),X5(v6),X6(v7),X7(v8),X6(h5),bb,X6(h8),X5(bq),bc)
   return H
  C[3]+=1;L()
  if(bg&7)!=7:
   z,W,aj,Z,bq=by(p&1,p>>1&1)
   for g in(0,1):
    cl=F if g else p;r0=[cl>>j&1 for j in R(19)];L(12);fn=O if g==0 else N
    for u in(0,1):
     k8,j2,P,Y,E,am=dc(r0,u,aj)
     if u!=g:H[g][u]=do(r0,u,am,j2,B(k8,1-u),X(q5,P),X(v2,P),X(v3,Y),X(v4,E),v6,v7,v8,X(X(Z,P),Y),X(X(q7,Y),E),X(q8,E),bq,X(W,N(z^Q,P)))
     else:K=X(P4,E)^Q;x=fn(X(j5,P),K);s=fn(X(j6,Y),x);co=fn(X(j7,E),s);m,t,n=B(K,1-g),B(x,1-g),B(s,1-g);U=X(m,P);g6=X(t,Y);g7=X(n,E);H[g][u]=do(r0,u,am,j2,X(co,k8)^Q,X(X(q5,U),n),X(v2,U),X(v3,g6),X(v4,g7),X(v6,m),X(v7,t),X(v8,n),X(X(Z,P),g6),X(X(X(q7,Y),g7),m),X(X(q8,E),t),X(bq,m),X(W,N(z^Q,U)))
   return H
  rv=(p,F);dv=(p^((p+1)&r),F^((F+1)&r));C[15]+=2;C[13]+=2
  def Xn(*a):
   v=a[0]
   for w in a[1:]:v=X(v,w)
   return v
  for g in(0,1):
   r0=[rv[g]>>j&1 for j in R(19)];df=[dv[g]>>j&1 for j in R(19)];z,W,aj,Z,bq=by(r0[0],r0[1]);fk=xr(P8,r0[7],df[7],h);M_=lambda a,j,c:mr(a,r0[j],df[j],c,h);D=lambda a,j,c:cr(a,r0[j],df[j],c,h);R_=lambda a,j:xr(a,r0[j],df[j],h)
   for u in(0,1):q=Q if u else 0;k8=fk^q;k9=M_(fa,7,k8);j0,P=D(fd,8,k9);j1,Y=D(fe,9,j0);j2,E=D(ff,10,j1);l=N(es,R_(X(aj,j2),11)^Q);ck=X(j5,P);bs=X(j6,Y);bt=X(j7,E);L(2);K=(q if r0[3]==u else(X(P4,E)^Q))if not df[3]else db(Xn(P4,E,h),r0[3],u);x,bd=D(ck,4,K);s,cn=D(bs,5,x);co,cp=D(bt,6,s);l=N(l,X(co,k8)^Q);U=X(bd,P);g6=X(cn,Y);g7=X(cp,E);cg=R_(Xn(q5,U,cp),14)^q;ch=M_(fg^q,14,cg);l=N(l,(R_(Xn(Z,g6,P,ch),15)^q)^Q);j3=M_(X(v2,U),11,j2);j4,u3=D(X(v3,g6),12,j3);ha,u4=D(X(v4,g7),13,j4);l=N(l,X(ha,cg)^Q);cj=M_(X(v6,bd),15,ch);l=N(l,R_(Xn(q7,bd,g7,Y,u3,cj),16)^Q);j8=M_(X(v7,cn),16,cj);l=N(l,(R_(Xn(q8,cn,E,u4,j8),17)^q)^Q);l=N(l,X(M_(X(v8,cp),17,j8),R_(X(bq,bd),18)^q)^Q);H[g][u]=N(l,X(X(W,N(z^Q,U)),u3)^Q)
  return H
 def sy(h,k,d,b):
  C[12]+=2;C[0]+=180;f=(h+k)&Z7;g=f+(d&Z7);S=[g>>i&1 for i in R(11)];y=[f>>i&1 for i in R(11)]+[0]*21;a=[d>>i&1 for i in R(30)];c=[0]*31;c[11]=g>>11&1;y[14]=b;y[25]=S[7]^b^y[10]
  for j in R(4):y[18+j]=S[j]^y[3+j]^y[7+j]
  c[18]=a[18]^S[0]^S[3]^S[7]^b^y[3]^y[4]^y[6]^y[7]
  for j in R(18,22):c[j+1]=J(y[j],a[j],c[j])
  for j in R(3):y[15+j]=a[19+j]^S[1+j]^S[4+j]^S[8+j]^c[19+j]^y[4+j]^y[5+j]^y[7+j]^y[8+j]
  c[14]=a[14]^a[21]^S[10]^S[6]^c[21]^b^y[0]^y[7]^y[9]
  for j in R(14,17):c[j+1]=J(y[j],a[j],c[j])
  u=[a[j]^c[j]for j in(15,16,17,19,20,21)]
  for j in R(3):y[26+j]=u[j]^S[j]^S[4+j]^S[8+j]^y[1+j]^y[3+j];y[22+j]=y[26+j]^u[3+j]^S[1+j]^y[4+j]^y[5+j]^y[8+j];y[11+j]=y[22+j]^S[4+j]^y[7+j]
  y[29]=a[11]^u[0]^u[3]^S[1]^S[8]^c[11]^b^y[1]^y[4]^y[5]^y[8];c[23]=J(y[22],a[22],c[22]);c[24]=J(y[23],a[23],c[23]);l=a[23]^c[23];m=a[24]^c[24];y[30]=y[26]^y[27]^u[4]^l^S[2]^y[5]^y[6];y[31]=y[27]^y[28]^u[5]^m^S[3]^y[6]^y[7];e=sum(y[i]<<i for i in R(32));C[21]+=2;C[23]+=1;C[22]+=1;L();return(e,1)if(((V(e)-e)&z)==d)else(0,0)
 C[34]+=18+1;C[33]+=18+1;L(18+3);ab=0
 def ed(a):
  b=a&127
  if b in(119,127):return 12
  if(b&120)==120:return 11
  if(b&7)==7:return 10
  e=(a+8)&r;f=a>>3&1;c=0
  for u in(0,1):d=e if(f^u)else a;g=d>>4&1^u;h=d>>5&1^u;i=d>>6&1^u;c+=13 if g else(7 if h else(1 if i else 0))
  return 7 if c<=14 else(8 if c<=20 else 9)
 def g1(q,s,e,f,O,i,c,P):
  Q=((i>>11)+HN[0])&r;S=ed(Q);cc(0,37,24,24,28,19,15,2,3,4,36,5);W=T.s_[c];X=T.b_[c]
  for Y in R(X):
   if ac(S):return 1
   t=W+Y;C[4]+=1;C[5]+=1;L();om=g0(t,f,i)
   for u in R(4):
    j=u>>1;v=u&1;h9=om[j][v]
    for w in R(4):
     k=(h9>>(w*64))&g;n6()
     while k:
      bp,k=dn(k)
      if ac(13):return 1
      x=w<<6|bp;aw=M[AB|t<<4|x>>4];cc(36,1,32,1,26,1,9,1);y=(aw>>((x&15)*16))&h;al=y&Z7;A=y>>11;Rt=(i+(HN[j]<<11|T.n_[A]))&z;C[0]+=68;C[23]+=1;l,hi=sy(al,f,Rt,v)
      if not hi:n6();continue
      if ac(14):return 1
      hb=((V(l)-l)-O)&F;B=(-hb-da)&F;hc=B>>30;b=(l-f)&F;hd=(B-b)&F;C[28]+=6;C[24]+=4;C[25]+=1;L()
      if not F0(hd):n6();continue
      if ac(15):return 1
      E=j*96+A*4+hc;he=M[U|E>>4];cc(36,1,32,1,26,1,9,1);G=(he>>((E&15)*16))&h;n=G>>9;I=G&255;hf=M[A3|I];hg=M[A3|((I+1)&255)]if n>8 else 0;C[4]+=4+(1 if n>8 else 0);L()
      for N in R(n):
       L();a=((hf if N<8 else hg)>>((N&7)*32))&F;d=(a+K1)&F;hj=(K3-J(D[1],D[0],a))&F;o=(b+hj)&F;cc(28,4,24,11,25,1,0,1,36,2)
       if((o^d)&Z8)!=0 or((J(D[0],a,b)-H(TE[0],d,o))&F)!=P:continue
       if ac(16):return 1
       E9=(e+(D[1]-S0(D[0])-J(D[0],a,b)))&F;E8=(s+(D[0]-S0(a)-J(a,b,e)))&F;w8=((TE[0]-D[0])-E8-Z(d)-H(d,o,E9)-K[8])&F;C[28]+=13;C[24]+=19;C[25]+=1;L()
       if not F8(w8):continue
       if ac(17):return 1
       cc(28,420,24,596,25,35,0,14,36,28,37,2);p,M0=vg(q,s,e,b,a)
       if p==1:m.gt1+=1
       elif p==2:m.gt2+=1
       else:m.vf+=1
       if p and ic(q,M0):m.cf=1
       return 1
      n6()
  return 0
 def ee(ci):
  nonlocal ab;L();C[12]+=1;C[11]+=1;b0=[ci&F,wi&F,wi>>32&F,970735620,*rh,wi>>64&F]+[0]*7;cv=c39(IV,b0);C[37]+=1;d,i,o,p,e,n,k,q=cv;f=(S0(d)+J(d,i,o))&F;r=(p-f)&F;n_=(-f-q-Z(e)-H(e,n,k)-K[0])&F;N=(k+K[1])&F;Y=((G6-W2_-TC-n_)+N)&F;eu=(N-Y)&F;h=(TC-eu)&F;ev=(Y+FC-9246132)&F;ew=(eu+9246132-FC)&F;gj=d^i;gk=d&i;gl=e^n;du=((h>>15)-65528)&Z3;de=(du+(r>>15))&Z3;cc(24,14,28,15,15,2,11,3,36,3);ey=(h&7)-7;O=ey&7;ez=1 if ey<0 else 0;a=[0]*15;k3=h>>3&1;cc(28,13,24,10,0,4,36,2);a[3]=B(lp[0],k3^ez);j=(0 if k3 else lp[0])if ez==0 else(lp[0]if k3 else Q)
  for b in R(4,9):a[b],j=di(h>>b&1,lp[b-3],j)
  b9=j;dx=(h>>9&15)-7;f0=dx-1;gm=1 if dx<0 else 0;gn=1 if f0<0 else 0
  for b in R(9,13):a[b]=dk((dx>>(b-9))&1,(f0>>(b-9))&1,b9)
  j=dk(gm,gn,b9);a[13],j=di(h>>13&1,lp[6],j);a[14],y=di(h>>14&1,lp[7],j);el=O+(r&7);ec=el&7;l=[0]*15;E3=r>>3&1;L(2);l[3]=B(a[3],E3^(el>=8));cy=(a[3]if E3 else 0)if el<8 else(Q if E3 else a[3])
  for b in R(4,15):l[b],cy=ea(a[b],cy,r>>b&1)
  aa=cy;fb=X(y,aa);b6=X(a[3],a[14]);au=X(a[4],y);bh=X(a[5],y);bj=X(a[6],y);b7=X(l[10],fb);P=[X(l[b+6],l[b+11])for b in R(4)];cd=X(a[13],P[0]);ce=X(b6,P[1]);bl=X(au,P[2]);S=(FC+Y+1+(J(O,d,i)&7)+(H(ec,e,n)&7)+((~O)&7))&31;f3=a[3]^Q;D=a[4]^Q
  for E,ad,v0,v1 in((3,8,a[3],l[3]),(4,16,a[4],l[4])):
   for a_,N,vv in((d>>E&1,i>>E&1,v0),(e>>E&1,n>>E&1,B(v1,1-(e>>E&1)))):
    L(2)
    if a_==N:S=(S+ad)&31 if a_ else S
    elif ad==8:f3,D=at(f3,D,vv)
    else:D=X(D,vv)
  f5=(a[5],a[6],a[13],y,aa,fb,b6,au,bh,bj,P,b7,cd,ce,bl,f3,D,O,S)
  if(du&127)>=8 and 8<=(de&1023)<=1022:e2=fz(f5,du,de)
  else:
   if ac(0):return
   e2=[]
   for U in R(8):L();C[4]+=1;C[5]+=1;e2.append(fy(f5,U,r,h))
  for U in R(8):
   L();C[4]+=1;C[5]+=1;hm=e2[U]
   for lb in R(8):
    W3=(hm>>(lb*32))&F;n3()
    while W3:
     hh,W3=dl(W3,27,28,24);ln=lb<<5|hh;A=0x7FFC0E07|((ln&63)<<3)|((ln>>6&3)<<13)|U<<15;g=(h-A)&F;e0=(g+r)&F;v=(ev+S0(g)+(g&gj|gk)+Z(e0)+(e0&gl^n)-g)&F;C[24]+=8;C[28]+=7;G=v>>5&Z1;fs=v>>26&15;C[14]+=1;L();w=0
     if G>=67:
      w1=G>>8&t;e5=G&255;w2=b2(G,fs);w3=b3(G,fs);C[5]+=1;L()
      if e5>=67:
       if ac(1):return
       C[12]+=2;I=cq(w1,w2,w3);C[0]+=1;L(4);C[1]+=132;w=sum(((I>>(e5-CO[c]))&1)<<c for c in R(16))
      else:
       if ac(2):return
       C[12]+=5;I=cq(w1,w2,w3);hk=cq(w1-1,w2-1,w3-1);L(3);C[1]+=132;w=sum(((I>>pc&1 if pc>=0 else(hk>>(pc+256))&1)<<c)for c in R(16)for pc in(e5-CO[c],))
     else:
      if ac(3):return
      for c in R(16):x=((v>>5)-CO[c])&0x7FFFFFF;m=x&Z1;h4=x>>21&15;C[20]+=1;C[12]+=2;I=cq(m>>8,b2(m,h4),b3(m,h4));C[1]+=255;w|=((I>>(m&255))&1)<<c
     C[8]+=1;L()
     while w:
      c,w=dl(w,10,12,7)
      if ac(4):return
      x=((v>>5)-CO[c])&0x7FFFFFF;m=x&Z1;H4=x>>21&15;G3=(x&33554431)<<5;bk=m&Z5;t5=1+u5_(m,H4);cc(0,263,20,1,2,2,4,4,5,1,6,1);uw=M[bk];e6=sum(1<<s for s in R(25)if((uw>>(10*s+5))&31)==t5);C[17]+=1;L()
      while e6:
       sl,e6=dl(e6,18,19,16)
       if ac(5):return
       C[1]+=120;u5=(uw>>(sl*10))&31;u=rec_u5_bp(T,G3,u5);C[0]+=215;Gu=(V(u)-u)&F;C[24]+=2;C[28]+=1;C[22]+=1;L()
       if(Gu&z)!=G3:C[17]+=1;L();continue
       e8=((v-Gu)&F)>>30;C[28]+=1;C[0]+=1;L()
       if((e8^e8>>1)&1)!=0:C[17]+=1;L();continue
       fc=e8<<30|CS_[c]
       if ac(6):return
       W=(v+g+u+ew)&F;hl=(g-S0(d)-J(d,i,o))&F;hn=(p+hl)&F;hp=(W-S0(g)-J(g,d,i))&F;fw=(o+hp)&F;wo=(-S0(W)-J(W,g,d)-n-Z(fw)-H(fw,hn,e)-K[2])&F;Rc=(W17-u-wo)&F;Rb=(Rc-da)&z
       if g1(cv,g,W,wo,Rc,Rb,c,fc):return
       C[17]+=1;L()
      C[8]+=1;L()
     n3()
 for ci in R(g2):
  if ab:break
  ee(ci)
  if not ab:
   L()
   if not m.ok:m.ca+=1;ab=1
 cc(34,18,0,128,9,128,11,128,12,128,35,128,36,24);return m
def _rlv(w=32,x=48,i=0):
 j,l,h=[],[],[]
 for g in R(80):
  a=1 if g<32 else 2
  if(a==1 and G(j)>=w)or(a==2 and G(l)>=x):continue
  v,m,L,M,O=N("<2H3I",s,g*16);b=v//24576;y=v-b*24576;A=dw(b);r=[y,b,0,970735620,*A]+[0]*8;t=c39(IV,r);d,P,o,p,e,Q,k,q=t;f=(S0(d)+J(d,P,o))&F;B=(-f-q-Z(e)-H(e,Q,k)-K[0])&F;u=(k+K[1])&F;D=((G6-W2_-TC-B)+u)&F;E=(TC-((u-D)&F))&F;I=(E-(0x7FFC0E07|((m&63)<<3)|((m>>6&3)<<13)|((m>>8)<<15)))&F;n,c=vg(t,I,L,M,O);assert n==a;(j if a==1 else l).append((c[8],c[9],c[10],c[11]))
  if i:h.append((a,r,c,[(c[z]+C[z])&F for z in R(16)]))
 return j,l,h
def _am(D,a):c=a^D;m=a&0x7FFFFFFF;b=c>>1;return(-1,0)if(c&1)or((m^0x7FFFFFFF)&(b^D))else(m,b&m)
def _s7c(an,X,ao,bh,ap,aq,a8,a9):
 mx=[(n[i]-C[i])&F for i in R(16)];ba,be=R1(f,mx);ca,ce=R1(f,n);M8=0xCC19E60C;M9=0xF9983C0F
 def al(a,Y,T):
  o=[];s=0
  while 1:
   if((V((s+Y)&F)-V(s))&F)==T:o.append(s)
   s=(s-a)&a
   if s==0:return o
 p8=al(M8,l,T8);p9=al(M9,D9,T9);bj=G(p8);bk=G(p9);bl=(~M8)&F;bm=(~M9)&F
 def wd(b,u):w,W=b[4],b[5];return((s1(W[u-2])-s1(w[u-2]))+(W[u-7]-w[u-7])+C[u-16]+(V(W[u-15])-V(w[u-15])))&F
 def r0(b,i,a,e,A,E,d):c,g,f,h=b[:4];x=(c[i-4]+g[i-4]+Z(e)+H(e,g[i-2],g[i-3]))&F;y=(f[i-4]+h[i-4]+Z(E)+H(E,h[i-2],h[i-3]))&F;return(-c[i-4]+S0(a)+J(a,c[i-2],c[i-3]))&F,x,(y-x+d)&F,(-f[i-4]+S0(A)+J(A,f[i-2],f[i-3]))&F
 def c2(b,t):i=t+4;Y=wd(b,t);p,x,c,r=r0(b,i,b[0][i-1],b[1][i-1],b[2][i-1],b[3][i-1],Y);return p,(x+K[t])&F,c,(c+r-p)&F,Y,r
 def s2(b,t,x):p,a,c,_,Y,r=c2(b,t);i=t+4;b[1][i]=x;w=(x-a)&F;b[4][t]=w;b[0][i]=(x+p)&F;E=(x+c)&F;b[3][i]=E;b[5][t]=(w+Y)&F;b[2][i]=(E+r)&F
 def dk(b,c,d,D):a,e=_am(D,d);return a>=0 and((e^c)&a&b)==0
 def bg(b,a,c,N,S):
  x=I(b[4]);x[8:12]=[a,c,N,S]
  for t in R(23,15,-1):x[t-16]=(x[t]-s1(x[t-2])-x[t-7]-V(x[t-15]))&F
  A=[0]*16+b[0][16:20];E=[0]*16+b[1][16:20]
  for r in R(15,-1,-1):t=(A[r+4]-S0(A[r+3])-J(A[r+3],A[r+2],A[r+1]))&F;A[r]=(E[r+4]-t)&F;E[r]=(t-Z(E[r+3])-H(E[r+3],E[r+2],E[r+1])-K[r]-x[r])&F
  return ic(A[3::-1]+E[3::-1],x[:16])
 ad=[ba+[0]*8,be+[0]*8,ca+[0]*8,ce+[0]*8,I(mx)+[0]*8,[(mx[i]+C[i])&F for i in R(16)]+[0]*8];s2(ad,16,0x9776869E);s2(ad,17,0x771ADF7E);bn=(256,1536,1536,32,128,8);ar={m:[0,0,0.0,0]for m in ao};at=K[24]
 for si,sp in O(_P):
  sg,sn,so,ay,az=sp;ae=lambda x,m:(x&0x7FFFFFFF,((m^x)>>1)&(x&0x7FFFFFFF));CC=((*ae(sg,3<<30),sg),)+((0,0,0),)*5;EC=((0x80839D01,131072,0),(524320,524288,524320),(*ae(sn,0xFCFF0000),sn),(0,0,0),(*ae(so,3<<30),so),(ay,az,0));aa=(sg==Z8);rg=M(an+"|c"+str(si));bo=rg.getrandbits;U=[[I(r)for r in ad]for _ in R(X)];au=0.0;aw=0
  for t in R(18,24):
   ns=bn[t-18];L=[];af=0.0;nx=(t<23);Em,ah,ed=EC[t-18];bp,bq,Cd=CC[t-18];i=t+4;br,bs,bt=CC[t-17]if nx else(0,0,0);bu,bv,bw=EC[t-17]if nx else(0,0,0)
   for pi,b in O(U):
    g,_,Y,z,B,_=c2(b,t)
    if t>18 and(B or z or(t<22 and((b[5][t-5]-b[4][t-5]+C[t-14]+V(b[5][t-13])-V(b[4][t-13]))&F))):continue
    dm,dv=_am(Y,ed)
    if dm<0 or((dv^ah)&dm&Em)!=0:continue
    if t==18:c7,bf=b[1][21],b[0][21];fm=Em|524320|dm;fv=ah|c7&524320|dv;pm,pv=_am(z,Cd);am=83952640|(Z8 if aa else 0);av=(bf&(83951616|(Z8 if aa else 0)))|((bf>>21&1)<<10);bx=bp|pm|am;by=bq|pv|av
    else:fm=Em|dm;fv=ah|dv
    mf=(~fm)&F;wt=2.0**(-fm.bit_count());aj=wd(b,t+1)if nx else 0
    if t>18 and nx and aj:continue
    CD=(b[2][i-3]+b[3][i-3]-b[0][i-3]-b[1][i-3]+aj)&F if nx else 0;CN=(b[0][i-3]-b[2][i-3])&F if nx else 0;bz,c3,a1,b8,c4,c5,e1,b9=(b[q][i-j]for q in(2,0,3,1)for j in(1,2))
    for _ in R(ns):
     u=(bo(32)&mf)|fv
     if nx:
      p=(u+g)&F
      if t==18 and((p&bx)!=by or((p>>7^p>>19)&1)!=1 or((p>>9^p>>18)&1)!=1):continue
      v=(u+Y)&F;q=(p+z)&F;du=(CD+Z(v)+H(v,c4,c5)-Z(u)-H(u,e1,b9))&F
      if((du+(S0(q)-S0(p)if t==18 else 0)+J(q,bz,c3)-J(p,a1,b8)+CN)&F)!=0:continue
      p1,_,c1,r1=r0(b,t+5,p,u,q,v,aj)
      if not dk(br,bs,bt,(c1+r1-p1)&F)or not dk(bu,bv,bw,c1):continue
     L.append((pi,u,wt));af+=wt
   if not L:aw=1;break
   au+=math.log2(af/(X*ns));b2=[]
   def ax(pi,u):b3=[I(r)for r in U[pi]];s2(b3,t,u);b2.append(b3)
   if nx:
    ac=af/X;u0=rg.random()*ac;b4=0.0;j=0
    for k in R(X):
     c6=u0+k*ac
     while b4+L[j][2]<c6 and j+1<G(L):b4+=L[j][2];j+=1
     ax(L[j][0],L[j][1])
   else:
    for pi,u,_ in L:ax(pi,u)
   U=b2
  if aw:continue
  for h in ao:
   ab=M(an+"|c"+str(si)+"|m"+str(h));a2=ab.getrandbits;a3=ab.randrange;a6=ar[h];a6[3]+=1;ag=0;mt=G(ap)if h==1 else(G(aq)if h==5 else(32 if h<4 else 48))
   for b in U:
    t4,bb=b[4],b[5];a0,b0,c0,d0,e0,f0,g0,h0,a1,b1,c1,d1,e1,f1,g1,h1=(b[q][j]for q in R(4)for j in R(27,23,-1));k0,bc,k5,bd=((s1(b[q][22+j])+b[q][17+j])&F for j in(0,1)for q in(4,5));n0,n1=t4[19],bb[19];b5=(h0+Z(e0)+H(e0,f0,g0)+at)&F;b6=(h1+Z(e1)+H(e1,f1,g1)+at)&F;q0=(S0(a0)+J(a0,b0,c0))&F;q1=(S0(a1)+J(a1,b1,c1))&F
    if((b6+bc+q1+T9+l-b5-k0-q0)&F)!=0:continue
    for b7 in R(mt):
     if h in(1,5):w8,w9,N,S=(ap if h==1 else aq)[b7]
     else:
      w8=p8[a3(bj)]|(a2(32)&bl);N,S=(mx[10],mx[11])if h==3 else(a8[a3(G(a8))]if h<4 else a9[a3(G(a9))])
      if h in(2,6):
       ai=a2(11);A=0x7FFC0E07|((ai&63)<<3)|((ai>>6)<<13);B,_,fB,_=bh;cf=a2(19)
       for bi in R(19):B^=fB[bi]if(cf>>bi)&1 else 0
       w9=(A-B)&F
      else:w9=p9[a3(bk)]|(a2(32)&bm)
     c8,x4,c9,x5,cb,x6,cc,a4,a5,e4,e5,z0=f26(a0,b0,c0,d0,e0,f0,g0,a1,b1,c1,d1,e1,f1,g1,k0,bc,k5,bd,n0,n1,b5,b6,q0,q1,w8,w9,N,S)
     if not c8:continue
     jw=t4+[x4,x5,x6]+[0]*12;lw=bb+[c9,cb,cc]+[0]*12;jw[8:12]=[w8,w9,N,S];lw[8:12]=[(w8+l)&F,(w9+D9)&F,(N+Q)&F,(S+P)&F];a7=[(z0+S0(a5)+J(a5,a4,a0))&F,a5,a4,a0,(b0+z0)&F,e5,e4,e0];ak=I(a7)
     for T in R(27,39):w0=(s1(jw[T-2])+jw[T-7]+V(jw[T-15])+jw[T-16])&F;w1=(s1(lw[T-2])+lw[T-7]+V(lw[T-15])+lw[T-16])&F;jw[T]=w0;lw[T]=w1;kt=K[T];a7=ST(a7,kt,w0);ak=ST(ak,kt,w1)
     if a7==ak:
      ag+=1
      if not bg(b,w8,w9,N,S):a6[1]+=1
   a6[0]+=ag;a6[2]+=(ag/(G(U)*mt))*(2.0**au)
 return ar
def rd(M,a):return M[a if 0<=a<30560 else 0]
def wr(M,b,a):
 if 0<=b<30560:M[b]=a&W
def _r(m,b,i,s,k):return(rd(m,b+(i>>(8-s)))>>((i&((1<<(8-s))-1))<<s))&k
def _w(m,b,i,v,s,k):a=b+(i>>(8-s));c=(i&((1<<(8-s))-1))<<s;wr(m,a,(rd(m,a)&~(k<<c))|((v&k)<<c))
def L(m,b,i):return _r(m,b,i,5,F)
def w3(m,b,i,v):_w(m,b,i,v,5,F)
def r6(m,b,i):return _r(m,b,i,6,g)
def w6(m,b,i,v):_w(m,b,i,v,6,g)
def r8(m,b,i):return _r(m,b,i,7,(1<<128)-1)
def w8(m,b,i,v):_w(m,b,i,v,7,(1<<128)-1)
def _comp39_sram(M,j,l,k,m):
 for i in R(16):w3(M,k,i,L(M,l,i))
 for i in R(16,39):w3(M,k,i,(L(M,k,i-16)+V(L(M,k,i-15))+L(M,k,i-7)+s1(L(M,k,i-2)))&F)
 a,b,c,d,e,f,g,h=L(M,j,0),L(M,j,1),L(M,j,2),L(M,j,3),L(M,j,4),L(M,j,5),L(M,j,6),L(M,j,7)
 for r in R(39):n=(h+Z(e)+H(e,f,g)+K[r]+L(M,k,r))&F;o=(S0(a)+J(a,b,c))&F;h,g,f,e,d,c,b,a=g,f,e,(d+n)&F,c,b,a,(n+o)&F
 wr(M,m,((a+L(M,j,0))&F)|(((b+L(M,j,1))&F)<<32)|(((c+L(M,j,2))&F)<<64)|(((d+L(M,j,3))&F)<<96)|(((e+L(M,j,4))&F)<<128)|(((f+L(M,j,5))&F)<<160)|(((g+L(M,j,6))&F)<<192)|(((h+L(M,j,7))&F)<<224))
def bws(M,d,e,f,b,a,c,g):
 for i in R(4):w3(M,b,c+i,L(M,d,i));w3(M,a,c+i,L(M,e,i))
 r=c+3
 while r>=4:q=L(M,b,r-1);x=(L(M,a,r)-L(M,b,r)+S0(q)+J(q,L(M,b,r-2),L(M,b,r-3)))&F;w3(M,b,r-4,x);y=L(M,a,r-1);w3(M,a,r-4,(L(M,a,r)-x-Z(y)-H(y,L(M,a,r-2),L(M,a,r-3))-K[r-4+g]-L(M,f,r-4))&F);r-=1
T=(2,9,15,3,10,16);X=(13,26,19,14,27,20);a=(7,7,7,6,6,6);e=(256,1536,1536,32,128,16)
def z2(x):
 r=0
 while x>>32:r+=32;x>>=32
 return r+cz(x)
def m2(x):
 r=0
 for s in(16,8,4,2,1):
  if x>>s:r+=s;x>>=s
 return r
def _nx(M):x=rd(M,31);a=x&g;b=x>>64&g;c=x>>128&g;d=x>>192&g;r=(a+d)&g;t=b<<17&g;c^=a;d^=b;b^=c;a^=d;c^=t;d=(d<<45|d>>19)&g;wr(M,31,a|b<<64|c<<128|d<<192);return(r>>32)&F
def mh(m):return(lambda w:rd(m,w)),(lambda a,v:wr(m,a,v)),(lambda b,i:L(m,b,i)),(lambda b,i,v:w3(m,b,i,v)),(lambda b,i:r6(m,b,i)),(lambda b,i,v:w6(m,b,i,v))
def r0s(M,c,a,e,A,E,d):g=lambda b,i:L(M,b,i);f=g(0,c-4);j=g(2,c-4);h=g(4,c-4);k=g(6,c-4);x=(f+j+Z(e)+H(e,g(2,c-2),g(2,c-3)))&F;y=(h+k+Z(E)+H(E,g(6,c-2),g(6,c-3)))&F;return(-f+S0(a)+J(a,g(0,c-2),g(0,c-3)))&F,x,(y-x+d)&F,(-h+S0(A)+J(A,g(4,c-2),g(4,c-3)))&F
def wds(M,u):g=lambda b,i:L(M,b,i);return((s1(g(12,u-2))-s1(g(8,u-2)))+(g(12,u-7)-g(8,u-7))+C[u-16]+(V(g(12,u-15))-V(g(8,u-15))))&F
def c2s(M,t):g=lambda b,i:L(M,b,i);a=t-12;d=wds(M,t);p,x,c,r=r0s(M,a,g(0,a-1),g(2,a-1),g(4,a-1),g(6,a-1),d);return p,(x+K[t])&F,c,(c+r-p)&F,d,r
def s2s(M,t,x):q=lambda b,i,v:w3(M,b,i,v);p,d,c,_,e,r=c2s(M,t);a=t-12;q(2,a,x);w=(x-d)&F;q(8,t,w);q(0,a,(x+p)&F);E=(x+c)&F;q(6,a,E);q(12,t,(w+e)&F);q(4,a,(E+r)&F)
def b10(b,c,d,e,a,f):return((f-c)-Z(a)-H(a,e,d)-K[11])&F,(a-b)&F
def f26(A,B,C,D,t,u,E,G,I,M,N,v,w,O,R,o,S,f,T,U,p,q,W,X,w8,m,a,g):
 r=(R+V(m)+w8)&F;c=(o+V((m+D9)&F)+((w8+l)&F))&F;b=(p+r)&F;h=(q+c)&F;e=(b+W)&F
 if e!=((h+X)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 n=(D+b)&F;d=(N+h)&F;x=(S+V(a)+m)&F;i=(f+V((a+Q)&F)+((m+D9)&F))&F;b=(E+Z(n)+H(n,t,u)+K[25]+x)&F;h=(O+Z(d)+H(d,v,w)+K[25]+i)&F;y=(b+S0(e)+J(e,A,B))&F
 if y!=((h+S0(e)+J(e,G,I))&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 s=(C+b)&F;j=(M+h)&F;z=(s1(r)+T+V(g)+a)&F;k=(s1(c)+U+V((g+P)&F)+((a+Q)&F))&F;b=(u+Z(s)+H(s,n,t)+K[26]+z)&F
 if b!=((w+Z(j)+H(j,d,v)+K[26]+k)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 return 1,r,c,x,i,z,k,e,y,n,s,b
def ccs(M):
 _,_,g,q,_,_=mh(M)
 for i in R(8,16):q(12,i,(g(8,i)+C[i])&F)
 if((V(g(12,12))-V(g(8,12)))&F)!=((-P)&F):return 0
 for i in R(4):q(10,i,g(8,12+i));q(14,i,g(12,12+i))
 bws(M,0,2,10,16,18,4,12);bws(M,4,6,14,20,22,4,12);l=g(18,0);t=g(18,1);a=g(22,0);b=g(22,1)
 if(l>>30&1)or a!=(l^C[8])or b!=((t-Z(l)+Z(a)+C[9])&F):return 0
 x=t^b;c=0
 for d in R(32):c+=x>>d&1
 if c!=8:return 0
 s2s(M,16,m[0]);s2s(M,17,m[1]);return 1 if((g(4,4)-g(0,4))&F)==0xFCFF0000 and((g(6,4)-g(2,4))&F)==256 and g(4,5)==g(0,5)and((g(6,5)-g(2,5))&F)==0x807D6401 else 0
def stage0_core_sram(M,g,b=1<<50,h=1<<50,j=1<<63):
 c=0;d=0;wr(M,31,g&W|1);f=0;k=(79691776,3602480133,1073479712,268042016);l=(1010696192,3653462264,0,4026531840)
 while f<b:
  if c+1>h or d+8192>j:return 0,c,d
  c+=1;d+=8192
  for i in R(4):a=_nx(M);e=_nx(M);w=_nx(M);w3(M,0,i,a);w3(M,2,i,e);w3(M,4,i,(a+k[i])&F);w3(M,6,i,(e+l[i])&F);w3(M,8,12+i,w)
  if ccs(M):return 1,c,d
  f+=1
 return 0,c,d
def stage0a_sram(M,sd,y=1<<50,Hc=1<<75,ac=1<<78):
 U=0;A=0;wr(M,31,sd&W|1);_,_,g,q,_,_=mh(M)
 def b():return 0,U,A
 def c(s):
  nonlocal A
  if A+s>ac:return 1
  A+=s;return 0
 if c(512):return b()
 a2,a3,D,n,a4,a5,a6,r2=(g(Y,j)for j in R(6,14));a8,a9=b10(a2,a3,D,n,a4,a5);tr=0
 while tr<y:
  if(tr&63)==0:
   for fi in(0,1):
    h=0
    while h<16:
     if c(512):return b()
     s=_nx(M)
     if(F8(s)if fi==0 else F9(s)):q(36+(fi<<1),h,s);h+=1
   h=0
   while h<16:
    if c(512):return b()
    s=_nx(M);r=(s&(r2^F))|a6&r2;w1=(a8-r)&F
    if F1(w1):
     b0=(a9-Z(n)-H(n,D,r)-K[10])&F
     while 1:
      if c(512):return b()
      s=_nx(M);P=(s&(Z8^F))|r&Z8;w0=(b0-P)&F
      if F0(w0):q(40,h,w0);q(42,h,w1);h+=1;break
   if c(2048):return b()
   for i in R(4):w=g(36+(i<<1),0);q(8,8+i,w);q(12,8+i,(w+C[8+i])&F);q(12,12+i,(g(8,12+i)+C[12+i])&F)
   s2s(M,16,m[0]);s2s(M,17,m[1])
  d=0;f=1
  while d>=0:
   if f:
    if c(4096):return b()
    t=18+d;a=t-12;o=d+d+d;em,ev,ed=k[o:o+3];gv,_,X,z,B,_=c2s(M,t);dm,dv=_am(X,ed);d1=wds(M,t+1)if d<5 else 0;ok=dm>=0 and((dv^ev)&dm&em)==0 and(d==0 or not(B or z or d1 or(t<22 and((g(12,t-5)-g(8,t-5)+C[t-14]+V(g(12,t-13))-V(g(8,t-13)))&F))))
    if ok and d==0:
     pm,pv=_am(z,Z8)
     if pm<0:ok=0
     else:e7,a7=g(2,5),g(0,5);fm=em|524320|dm;fv=ev|e7&524320|dv;q(30,0,0x45010400|pm);q(30,1,Z8|pv|a7&0x45010000|((a7>>21&1)<<10))
    else:fm=em|dm;fv=ev|dv
    if not ok:d-=1;f=0;continue
    CD=(g(4,a-3)+g(6,a-3)-g(0,a-3)-g(2,a-3)+d1)&F if d<5 else 0;CN=(g(0,a-3)-g(4,a-3))&F if d<5 else 0
    for i,v in O((e[d],(~fm)&F,fv,gv,X,CD,CN,z)):q(24+d,i,v)
    f=0
   w=24+d
   if c(64):return b()
   rm=g(w,0)
   if rm<=0:d-=1;continue
   if c(4096):return b()
   q(w,0,rm-1);t=18+d;a=t-12;u=(_nx(M)&g(w,1))|g(w,2);gv=g(w,3);X=g(w,4)
   if d<5:
    p=(u+gv)&F
    if d==0 and((p&g(30,0))!=g(30,1)or((p>>7^p>>19)&1)!=1 or((p>>9^p>>18)&1)!=1):continue
    v=(u+X)&F;qq=(p+g(w,7))&F;du=(g(w,5)+Z(v)+H(v,g(6,a-1),g(6,a-2))-Z(u)-H(u,g(2,a-1),g(2,a-2)))&F
    if((du+(S0(qq)-S0(p)if d==0 else 0)+J(qq,g(4,a-1),g(4,a-2))-J(p,g(0,a-1),g(0,a-2))+g(w,6))&F)!=0:continue
    p1,_,Q,r1=r0s(M,a+1,p,u,qq,v,wds(M,19)if d==0 else 0);o1=d+d+d+3;m1,_=_am((Q+r1-p1)&F,0);m2,v2=_am(Q,k[o1+2])
    if m1<0 or m2<0 or((v2^k[o1+1])&m2&k[o1]):continue
   if c(1024):return b()
   s2s(M,t,u)
   if d<5:d+=1;f=1;continue
   if c(2048):return b()
   a0,b0,c0,d0,P,f0,g0,h0,a1,b1,Q,d1,r,f1,g1,h1=(g(q_,j_)for q_ in(0,2,4,6)for j_ in(11,10,9,8));k0=(s1(g(8,22))+g(8,17))&F;E=(s1(g(12,22))+g(12,17))&F;k5=(s1(g(8,23))+g(8,18))&F;G=(s1(g(12,23))+g(12,18))&F;n0=g(8,19);n1=g(12,19);I=(h0+Z(P)+H(P,f0,g0)+K[24])&F;N=(h1+Z(r)+H(r,f1,g1)+K[24])&F;q0=(S0(a0)+J(a0,b0,c0))&F;q1=(S0(a1)+J(a1,b1,Q))&F
   if((N+E+q1+T9+l-I-k0-q0)&F)!=0:continue
   for mi in R(128):
    if c(1024):return b()
    s=_nx(M);i0=s&15;w8=g(36,s>>4&15);w9=g(38,s>>8&15);S=g(40,i0);T=g(42,i0)
    if not f26(a0,b0,c0,d0,P,f0,g0,a1,b1,Q,d1,r,f1,g1,k0,E,k5,G,n0,n1,I,N,q0,q1,w8,w9,S,T)[0]:continue
    if U+2>Hc or c(8192):return b()
    q(8,8,w8);q(8,9,w9);q(8,10,S);q(8,11,T);x=23
    while x>=16:q(8,x-16,(g(8,x)-s1(g(8,x-2))-g(8,x-7)-V(g(8,x-15)))&F);x-=1
    bws(M,0,2,8,16,19,16,0)
    for i in R(4):q(Y+12,i,g(16,3-i));q(Y+12,4+i,g(19,3-i))
    for i in R(16):q(12,i,(g(8,i)+C[i])&F)
    _comp39_sram(M,Y+12,8,Y+5,Y+10);_comp39_sram(M,Y+12,12,Y+5,Y+11);U+=2
    if rd(M,Y+10)==rd(M,Y+11):return 1,U,A
  tr+=1
 return b()
def i0s(M,B):
 u=0
 for r in R(32):
  x=B&(r6(M,0,r)>>32);x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1
  if x&1:u|=1<<r
 return u
def advice_b8b_sram(M,I=1<<24):
 a=0;_,_,g,p,G,P=mh(M)
 def n(s):
  nonlocal a
  if a+s>I:return 1
  a+=s;return 0
 if n(32768):return 0,0,a
 for r in R(32):P(0,r,1<<(32+r))
 for c in R(32):
  v=V(1<<c)
  for r in R(32):
   if(v>>r)&1:P(0,r,G(0,r)|1<<c)
 for f in R(32):
  if n(2048):return 0,0,a
  for d in R(f,32):
   if(G(0,d)>>f)&1:break
  k=G(0,d);P(0,d,G(0,f));P(0,f,k)
  for r in R(32):
   if r!=f and((G(0,r)>>f)&1):P(0,r,G(0,r)^k)
 K=142874118;o=1028;x=i0s(M,o);t=0
 for b in R(32):
  if(K>>b)&1:continue
  if n(1024):return 0,0,a
  z=1<<b|(4 if b==19 else(1024 if b==31 else(2 if b==29 else 0)));p(8,t,z);p(11,t,i0s(M,z));t+=1
 u=(o^x)&31
 for r in R(5):
  l=(u>>r&1)<<24
  for c in R(24):
   if((g(8,c)^g(11,c))>>r)&1:l|=1<<c
  p(14,r,l)
 y=r=0
 for c in R(24):
  if r>=5:break
  q=-1
  for e in R(r,5):
   if(g(14,e)>>c)&1:q=e;break
  if q<0:continue
  k=g(14,q);p(14,q,g(14,r));p(14,r,k)
  for e in R(5):
   if e!=r and((g(14,e)>>c)&1):p(14,e,g(14,e)^k)
  p(15,r,c);y|=1<<c;r+=1
 A,B=o,x
 for h in R(5):
  m=g(15,h)
  if(g(14,h)>>24)&1:A^=g(8,m);B^=g(11,m)
 w=0
 for c in R(24):
  if(y>>c)&1:continue
  C,D=g(8,c),g(11,c)
  for h in R(5):
   m=g(15,h)
   if(g(14,h)>>c)&1:C^=g(8,m);D^=g(11,m)
  p(16,w,C);p(19,w,D);w+=1
 for j in R(19):
  if n(1024):return 0,0,a
  E,F=g(16,j),g(19,j)
  for i in R(j):E^=g(16,i);F^=g(19,i)
  p(U+18,j,E);p(U+21,j,F)
 return A,B,a
def c1s(s,i,v,x,u,d,w,e,f):
 h=v&1;n=v>>1&1;b10=v>>2&1;g=s-1;b=0;k=0
 for j in R(6):
  if(a[j]>>s&1)and T[j]<i<=X[j]:b|=((v>>(3+k))&1)<<j;k+=1
 o=u>>i&1;p=d>>i&1;q=w>>i&1;r=e>>i&1;Y=p^x^h;l=(q|x)if(D[0]>>i&1)else(q&x);m=r if(TE[0]>>i&1)else Y
 if not(1^l^m^n^f>>i&1):return-1
 W=o^x^b10
 for j in R(6):
  if(a[j]>>s&1)and X[j]==i:
   c=b>>j&1;y=(1^c)if j<2 else(c if j==2 else((c^g)if j<5 else(1^c^g)))
   if W!=y:return-1
 if i==30 and(W!=(0 if s else 1)or(Y^r)!=0):return-1
 if i==31 and s and W!=(1 if g else 0):return-1
 t=(x&h|((x|h)&p))|((((1^l)&m)|((1^l^m)&n))<<1)|((x&b10|((x|b10)&(1^o)))<<2);k=0
 for j in R(6):
  if(a[j]>>s&1)and T[j]<i+1<=X[j]:t|=(W if T[j]==i else(b>>j&1))<<(3+k);k+=1
 return t
def advice_k4dp_sram(M,nc=16,O=2048,nl=256,ac=1<<40):
 e=0;d=0;r,w,_,_,G,P=mh(M);sw=s1(TW[3])
 def f(s):
  nonlocal e
  if e+s>ac:return 1
  e+=s;return 0
 for c in R(nc):
  m=CS_[c]
  for K in R(12288):
   if f(12):return d,e
   w(K,0)
  for j in R(O):
   if f(512):return d,e
   n=L(M,A3,j);tr=F1((y-n)&F)
   if not tr:continue
   Q=(n+K1)&F;g=(K3-J(D[1],D[0],n))&F;S=(g-(q-H(TE[1],TE[0],Q)))&F;Y=(-S-sw)&F;a0=Y&Z7;o=0
   while o<24 and G(U+12,o)!=a0:o+=1
   if o>=24:continue
   for s in R(3):
    if f(128):return d,e
    z=12288;nb=12416
    def p(i_):
     c_=3
     for jj in R(6):
      if(a[jj]>>s&1)and T[jj]<i_<=X[jj]:c_+=1
     return 1<<c_
    for v in R(p(32)):P(z,v,1)
    for i in R(31,10,-1):
     for v in R(p(i)):
      if f(1024):return d,e
      E=0
      for x in(0,1):
       I=c1s(s,i,v,x,Y,g,n,Q,m)
       if I>=0:E+=G(z,I)
      P(nb,v,E)
     z,nb=nb,z
    P(12544,0,0);A=1
    while A:
     if f(1024):return d,e
     A-=1;st=G(12544,A);C=st>>16;v=st>>4&t;i=st&15
     if i==11:
      b=G(z,v)
      if b:B=(o<<11)+C;P(0,B,G(0,B)+(((b<<6)+(b<<5)+(b<<2))if tr==1 else((b<<5)+(b<<4)+(b<<2))))
     else:
      for x in(0,1):
       I=c1s(s,i,v,x,Y,g,n,Q,m)
       if I>=0:P(12544,A,((C|x<<i)<<16)|I<<4|(i+1));A+=1
  bs=d
  for b_ in R(3):
   if d>=25:break
   u=0;ab=AB+(d<<4)
   if f(256):return d,e
   for w_ in R(16):w(ab+w_,W)
   for l in R(nl):
    k=0;N=-1
    for B in R(49152):
     if f(32):return d,e
     sc=G(0,B)
     if sc>k:k=sc;N=B
    if N<0:break
    if f(64):return d,e
    P(0,N,0);u+=k;K=ab+(l>>4);sh=(l&15)<<4;w(K,(r(K)&~(h<<sh))|N<<sh)
   if b_>0 and u<2200000000:break
   d+=1
  w3(M,U+24,c,((d-bs)<<5)|bs)
 return d,e
def sr(i):
 m=(1<<((i+7)&31))|(1<<((i+18)&31))
 if i<29:m|=1<<(i+3)
 return m
def prs(M,c,i,o,q,j,K,l,Y,u,d2=0):
 r,w,_,p,G,P=mh(M);d=(1<<i)-1
 def f():return c,l,u,0
 def h(s):
  nonlocal u
  if u+s>Y:return 1
  u+=s;return 0
 def I(e,a):
  nonlocal c,l;N=z2(e);O=z2(a);p(K,l,N<<4|O<<14);l+=1;P(j,c,G(j,N)^G(j,O));D=e|a;b=1<<c
  for E in R(i):
   if(d>>E)&1:
    U=r(o+E)
    if(U&D)==D:w(o+E,(U^D)|b)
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
   if not(d>>t&1):continue
   if h(1024):return f()
   y=r(o+t)
   if y==0:d&=~(1<<t);continue
   e=y&-y;z=y^e
   if z==0:p(q+16,t,z2(e));d&=~(1<<t);m=1
   else:
    b2=z&-z
    if(z^b2)==0:p(q+16,t,c);d&=~(1<<t);I(e,b2);m=1
  if m:continue
  if d2:
   for t in R(i):
    if not(d>>t&1):continue
    v=G(q,t)
    for a in R(c):
     if h(4096):return f()
     W=G(j,a)
     if not W:continue
     nd=v^W
     for b in R(a+1,c):
      if((M[j+(b>>2)]>>((b&3)<<6))&g)==nd:p(K,l,a<<4|b<<14);l+=1;P(j,c,v);p(q+16,t,c);d&=~(1<<t);c+=1;m=1;break
     if m:break
    if m:break
   if m:continue
  if h(512):return f()
  Q=0
  for t in R(i):
   if(d>>t)&1:Q|=M[o+t]
  n=S=0;T=1;x=Q
  while x:
   if h(256):return f()
   e=x&-x;x^=e;A=0
   for t in R(i):
    if(d>>t)&1 and M[o+t]&e:A|=1<<t
   if n>=1 and(A&A-1)==0:continue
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
def bps(M,gb,ob,ac,q):
 p=lambda b,i,v:w3(M,b,i,v);l=23;Q=0;m=0xFBD64DB4B2015106;B=2200;T=2300;D=2330;C=2400
 def O(s):
  nonlocal q
  if q+s>ac:return 1
  q+=s;return 0
 def X(v):h=v&Z5;M[1024+(h>>8)]|=1<<(h&255)
 def F(v,n):
  if(M[1024+((v&Z5)>>8)]>>(v&255))&1:
   for k in R(n):
    if M[B+k]==v:return k
  return-1
 def P(v,n):
  for a in R(n):
   b=F(v^M[B+a],n)
   if b>a:return a,b
  return-1,-1
 for wa in R(1024,1088):
  if O(12):return 0,q,0
  M[wa]=0
 for i in R(23):v=1<<i;M[B+i]=v;X(v)
 for t in R(24):
  S=PT[t];M[T+t]=S;M[500+t]=S;Y=0;U=S
  while U:U&=U-1;Y+=1
  M[D+t]=Y-1
 while 1:
  z=0;G=-1
  for t in R(24):
   d=M[D+t]
   if d:z+=1
   if d==1 and G<0:G=t
  if not z:return Q,q,1
  if O(4096):return 0,q,0
  if G>=0:I,K=P(M[T+G],l)
  else:
   f=-1;r=-1000000;x=0
   for i in R(l):
    bi=M[B+i];mi=1<<i
    for j in R(i+1,l):
     if O(512):return 0,q,0
     o=bi^M[B+j]
     if F(o,l)>=0:continue
     w=mi|1<<j;E=0;N=0
     for t in R(24):
      d=M[D+t]
      if not d:continue
      nd=M[T+t]^o
      if(M[500+t]&w)==w or(d==2 and F(nd,l)>=0)or(d==3 and P(nd,l)[0]>=0):E+=1;N+=(d<<1)-1
     if E>f or(E==f and N>r):f=E;r=N;x=1;M[C]=i<<8|j
     elif E==f and N==r and x<256:M[C+x]=i<<8|j;x+=1
   m^=m<<13&g;m^=m>>7;m^=m<<17&g;y=x
   while y<=m>>1:y<<=1
   W=m
   while y>=x:
    if W>=y:W-=y
    y>>=1
   e_=M[C+W];I=e_>>8;K=e_&255
  A=M[B+I]^M[B+K];c=l;l+=1;M[B+c]=A;X(A);p(gb,Q,I<<4|K<<14);Q+=1;w=1<<I|1<<K;e=1<<c
  for t in R(24):
   d=M[D+t]
   if not d:continue
   u=M[T+t]
   if u==A:M[D+t]=0;p(ob,t,c);M[500+t]=e
   elif(M[500+t]&w)==w:M[500+t]=(M[500+t]^w)|e;M[D+t]=d-1
   elif d==2:
    a=F(u^A,c)
    if a>=0:M[500+t]=e|1<<a;M[D+t]=1
   elif d==3:
    a,b=P(u^A,c)
    if a>=0:M[500+t]=e|1<<a|1<<b;M[D+t]=2
def advice_slp_sram(M,W=1<<55):
 b=0;_,w,g,p,G,P=mh(M);I=0;B=0;x=n2=n3=0
 def r():return x,n2,n3,b
 def n(s):
  nonlocal b
  if b+s>W:return 1
  b+=s;return 0
 if n(256):return r()
 for wa in R(16):w(wa,0)
 def o(u,N,A):
  for k in R(I):
   a=g(0,k);b=m2(a)
   if(u>>b)&1:u^=a;N^=G(4,k);A^=B>>k&1
  return u,N,A
 def d(u,N,A):
  nonlocal I,B;u,N,A=o(u,N,A)
  if u:
   c=I
   while c>0 and g(0,c-1)<u:p(0,c,g(0,c-1));P(4,c,G(4,c-1));B=(B&~(1<<c))|(((B>>(c-1))&1)<<c);c-=1
   p(0,c,u);P(4,c,N);B=(B&~(1<<c))|A<<c;I+=1
 if n(32768):return r()
 for i in(9,12,18,23,27):d(sr(i),0,0)
 d(sr(2)^sr(19),0,1);d(sr(10)^sr(31),0,1);d(sr(1)^sr(29),0,0)
 for j,ui in((0,26),(1,28),(2,30),(3,31)):d(1<<ui,1<<(26+j),0)
 X=63|1<<26;C=0;ed=0;Y=30;K=0;bz=142873088
 if n(1024):return r()
 for i in R(30):P(12,i,(1<<25)if i==26 else 0)
 cg=1
 while cg and I<32:
  cg=0
  for i in R(30):
   if I>=32:break
   if n(8192):return r()
   eq=sr(i)^1<<i;gs=0 if i<5 else(1<<(i-5))
   if not(X>>i&1):
    T,fs,fc=o(eq,0,0)
    if T==0:P(12,i,fs^gs);C=(C&~(1<<i))|fc<<i;X|=1<<i;ed|=1<<i;cg=1
   if(X>>i)&1:
    cs=G(12,i);cc=C>>i&1
    if not(ed>>i&1):d(eq,gs^cs,cc);ed|=1<<i;cg=1
    if i+1<30 and not((X>>(i+1))&1):
     if(bz>>i)&1:h_=2|Y<<2|cc<<9;v2=cs;v3=0;F=1
     else:
      T,a3,a4=o(1<<i,0,0)
      if T:
       T,aa,ab=o(sr(i),0,0)
       if T==0:a3=aa^gs^cs;a4=ab^cc
      F=1 if T==0 else 0
      if F:z0=1 if cs==0 and cc==0 else 0;h_=(1 if z0 else 3)|Y<<2|a4<<9|cc<<10;v2=a3;v3=0 if z0 else cs
     if F:P(20+K,0,h_);P(20+K,1,gs);P(20+K,2,v2);P(20+K,3,v3);K+=1;P(12,i+1,1<<Y);Y+=1;X|=1<<(i+1);cg=1
 t=30
 if n(1024):return r()
 for i in R(30):P(48,i,1<<i)
 def mk(O):
  Q=O&z
  for a in R(30,Y):
   if(O>>a)&1:Q|=1<<g(36,a)
  return Q
 def q(v,s=0):nonlocal t,x;p(200,x,v);P(48,t,s);x+=1;t+=1;return t-1
 for oi in R(K):
  if n(1024):return r()
  hd=G(20+oi,0);kd=hd&3;os=hd>>2&127;c1=hd>>9&1;c2=hd>>10&1;a0=G(20+oi,1);a1=G(20+oi,2);a5=G(20+oi,3);S=0
  for O in(a0,a1,a5):
   if O:P(180,S,O);w(500+S,mk(O));S+=1
  t,x,b,D=prs(M,t,S,500,180,48,200,x,W,b,1)
  if not D or n(4096):return 0,0,0,b
  w0=g(196,0);w1=g(196,1)
  if kd<3:p(36,os,q(kd|c1<<3|w0<<4|w1<<14,1<<os))
  else:
   w2=g(196,2);a7=q(1|c1<<3|w0<<4|w1<<14);sx=a0^a1;wx=-1
   for k in R(t):
    if G(48,k)==sx:wx=k;break
   if wx<0:wx=q(w0<<4|w1<<14,sx)
   a8=q(1|c1<<2|c2<<3|wx<<4|w2<<14);p(36,os,q(2|a7<<4|a8<<14,1<<os))
 uc=0
 for y in R(32):
  if n(2048):return 0,0,0,b
  _,us,A=o(1<<y,0,0);P(180,y,us);w(500+y,mk(us));uc|=A<<y
 t,x,b,D=prs(M,t,32,500,180,48,200,x,W,b,1)
 if not D or n(2048):return 0,0,0,b
 for y in R(32):p(240,y,(g(196,y)<<1)|uc>>y&1)
 n2,b,D=bps(M,260,280,W,b)
 if not D or n(1024):return r()
 for li in R(3):
  ni,S,no=((4,16,11),(4,16,7),(5,24,5))[li];sz=1<<ni;E=300+(li<<5);a6=E+24;nd=cm=0
  if n(16384):return r()
  for m in R(no):
   f=0
   for r_ in R(S):
    if li==0:vl=((CS_[r_]-9240596)>>5)&Z7
    elif li==1:vl=g(U+24,r_)
    else:nk=(-G(U+12,r_))&Z7;vl=nk>>1&1|((nk>>2&1)<<1)|((nk>>3&1)<<2)|((nk>>7&1)<<3)|((nk>>9&1)<<4)
    if(vl>>m)&1:f|=1<<r_
   f^=(f&0x55555555)<<1;f^=(f&858993459)<<2;f^=(f&252645135)<<4;f^=(f&16711935)<<8
   if ni==5:f^=(f&h)<<16
   f&=(1<<sz)-1;cm|=(f&1)<<m;mm=f&~1;p(404,m,mm);nd|=mm
  for a in R(sz-1,0,-1):
   if(nd>>a&1)and(a&(a-1)):nd|=1<<(a^(a&-a))
  e=ni;l=0
  for i in R(ni):p(408,1<<i,i);P(48,i,1<<i)
  for a in R(1,sz):
   if(nd>>a&1)and(a&(a-1)):a2=a&-a;p(E,l,1|(g(408,a2)<<4)|(g(408,a^a2)<<14));l+=1;p(408,a,e);P(48,e,1<<e);e+=1
  for m in R(no):
   mm=g(404,m);Q=0
   for a in R(1,sz):
    if(mm>>a)&1:Q|=1<<g(408,a)
   P(180,m,Q);w(500+m,Q);p(196,m,h)
  e,l,b,D=prs(M,e,no,500,180,48,E,l,W,b,0)
  if not D:return r()
  for m in R(no):a9=g(196,m);p(a6,m,a9<<1|cm>>m&1)
  p(402,li,l);n3+=l
 return r()
def stage0b_sram(M,D,E=2,G=4096,i=1<<50):
 if i<256:return 0,0,0,0
 _,_,a,e,_,_=mh(M);b=256;g=h=c=0;wr(M,31,D&W|1)
 for d in R(E):
  if b+16384>i:return h,c,g,b
  for j in R(4):v=a(8,12+j)if d==0 else _nx(M);e(9,j,v);e(10,j,(v+C[12+j])&F)
  w=a(9,0)
  if((V((w+C[12])&F)-V(w))&F)!=((-P)&F):b+=256;continue
  bws(M,0,2,9,11,13,4,12);bws(M,4,6,10,15,17,4,12);l,t,r,S=(a(13,j)for j in R(4));s,o,T=(a(17,j)for j in R(3));b+=4096
  if(l>>30&1)or s!=(l^C[8])or o!=((t-Z(l)+Z(s)+C[9])&F):continue
  n=(t^o)&F;x=0
  for I in R(32):x+=n>>I&1
  if x!=8:continue
  N=((T-r)-(Z(o)-Z(t))-C[10])&F;y=u=k=0
  while 1:
   if((H(o,s,u)-H(t,l,u))&F)==N:k=u;y=1;break
   u=(u-n)&n
   if u==0:break
  b+=8192
  if not y:continue
  for j in R(3,-1,-1):e(11,j+4,a(11,j))
  for j in R(3,-1,-1):q=a(11,j+3);e(11,j,(a(13,j)-a(11,j+4)+S0(q)+J(q,a(11,j+2),a(11,j+1)))&F)
  U,X,A,B=(a(11,j)for j in R(4));z=(B-S0(A)-J(A,X,U))&F;O=(S-B-z-Z(r)-H(r,t,l)-K[11])&F;m=n^F;Q=0x9E3779B9&m|(m&(-m));f=p=0
  for _ in R(G):
   if b+256>i:return h,c,g,b
   if F1((O-(((p|k)-z)&F))&F):f+=1
   p=((p|n)+Q)&m;b+=256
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
 r,w,g,p,G,_=mh(M);Q=pk=C=0
 def b():return pk,C,Q
 def c(s):
  nonlocal Q
  if Q+s>ac:return 1
  Q+=s;return 0
 B=B0;u=u0
 if p1:
  for E in R(KB):
   if c(12):return b()
   w(E,0)
 for m in R(p1):
  if c(512):return b()
  if m:tz=cz(m&-m);B^=g(a0,tz);u^=g(a1,tz)
  Gv=(B-u)&F;T=Gv>>5&Z1;o=Gv>>26&15;bk=T&Z5;uw=M[x|bk];e=0
  while e<25 and((uw>>(((e<<3)+(e<<1))+5))&31)!=0:e+=1
  if e<25:
   cr=Gv^u^B;u5=cr>>26&1|((u>>26&1)<<1)|((u>>28&1)<<2)|((u>>30&1)<<3)|((u>>31&1)<<4);tm=T>>14^((o<<2)+o);f=(tm>>5)+(tm&31)
   if f>=31:f-=31
   M[x|bk]=uw|((((f+1)<<5)|u5)<<((e<<3)+(e<<1)));bp=1<<(T&255);d8=T>>8;M[B1|d8&t]|=bp;M[B2|((d8+(o<<8|o))&t)]|=bp;M[B3|((d8+(o<<7|o))&t)]|=bp;pk+=1
 if a2:
  for E in R(KB,AB):
   if c(12):return b()
   w(E,0)
  A=KB;ab=AB
  for bi in R(25):
   for l in R(256):
    if c(512):return b()
    v=(r(ab+(l>>4))>>((l&15)<<4))&h
    if v==h:continue
    al=v&Z7;i=v>>11;n_=(-G(U+12,i))&Z7;sm=al+n_;I=1<<l
    for W in R(11):
     if(al>>W)&1:M[A+W]|=I
     if(sm>>W)&1:M[A+11+W]|=I
    if(sm>>11)&1:M[A+22]|=I
    for fi,fb in O((1,2,3,7,9)):
     if(n_>>fb)&1:M[A+23+fi]|=I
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
    X=0
    for a in R(192):
     if c(64):return b()
     w_=r(U+(a>>4));k=(a&15)<<4;P=(w_>>(k+9))&127;w(U+(a>>4),(w_&~(h<<k))|((P<<9|X)<<k));X+=(P+7)>>3
    if c(64):return b()
    for cw in R(6):w(Y+40+cw,0)
   for mk in R(ps,ps+p2):
    if c(1024):return b()
    E_=S&d;fb=0
    for bi in R(32):
     if not(d>>bi&1):
      if(mk>>fb)&1:E_|=1<<bi
      fb+=1
    a3=(E_-K1)&F
    if not F1((y-a3)&F):continue
    a5=(K3-J(D[1],D[0],a3))&F;a6=(a5-(q-H(TE[1],TE[0],E_)))&F;K_=(-a6-a4)&F;h2=K_>>30;k3=K_&z;K=k3>>11;a7=k3&Z7;ti=0 if K==HK[0]else(1 if K==HK[1]else 2)
    if ti>1:continue
    i=0
    while i<24 and G(U+12,i)!=a7:i+=1
    if i>23:continue
    a=((ti<<6)+(ti<<5)+(i<<2))+h2;k=(a&15)<<4;N=r(U+(a>>4));mp=N>>k&h
    if pw==0:w(U+(a>>4),(N&~(h<<k))|((((mp>>9)+1)<<9)<<k));C+=1
    else:X=mp&511;cw=Y+40+(a>>5);n=(a&31)<<3;v=r(cw);j=v>>n&255;p(A3+X+(j>>3),j&7,a3);w(cw,(v&~(255<<n))|(((j+1)&255)<<n))
 return b()
def stage4_sel_sram(M,b,f=Y+24,h=4000000):
 a=0
 if b==0:
  for j in R(Y,Y+24):
   if a+12>h:return a
   wr(M,j,0);a+=12
  return a
 if b==1:
  for k in R(18):
   if a+64>h:return a
   e=L(M,f,k)
   if e>L(M,Y,k):w3(M,Y,k,e)
   w6(M,Y+4,k,r6(M,Y+4,k)+e);a+=64
  return a
 for k in R(18):
  if a+64>h:return a
  c=L(M,Y,k);g=r6(M,Y+4,k);u=(c+(c>>1)+64)if c<100 else((c+(c>>3)+16)if c<500 else(c+(c>>4)+64))
  if u>EW[k]:u=EW[k]
  d=(g+(g>>4)+(u<<5)+2048)if g<500000 else(g+(g>>8)+(u<<5)+2048);i=(((d<<8)+(d<<6)+(d<<4))<<47)+u
  if i>GE[k]:i=GE[k]
  w3(M,Y+10,k,u);w8(M,Y+14,k,i);a+=64
 return a
def s13_out_sram(M,e,g,h,i=1024):
 b=0;f=Y+32
 for c in(e,g,e,h):
  for d in(0,8):
   if b+96>i:return b
   a=0
   for j in R(8):a|=(c[d+j]&F)<<(224-(j<<5))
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
  d=i.getrandbits(128);wr(M,Y+30,d);j=(d&F,d>>32&F,d>>64&F,d>>96&F);m=run_window_py(T,w,f,a,j)
  if m.cf:b=1;break
  for k in R(18):w8(M,Y,k,r8(M,Y,k)+m.ev[k])
  w+=1
 return b,w,h
def _cu5(T):
 u,w,_,_=T.B_;s=[L(T.M,U+18,j)for j in R(19)];t=[L(T.M,U+21,j)for j in R(19)];W=16384;d=(1<<W)-1;P=[d//((1<<(1<<j))+1)<<(1<<j)for j in R(14)];c=0
 for h in R(32):
  l=[d if(u>>i)&1 else 0 for i in R(32)];f=[d if(w>>i)&1 else 0 for i in R(32)]
  for j in R(19):
   o=P[j]if j<14 else(d if(h>>(j-14))&1 else 0)
   if o:
    z=s[j];A=t[j]
    for i in R(32):
     if(z>>i)&1:l[i]^=o
     if(A>>i)&1:f[i]^=o
  m=[0]*32;n=d
  for i in R(32):a=l[i];b=f[i]^d;m[i]=a^b^n;n=a&b|(n&(a^b))
  v=m[5:30]+[m[26]^f[26]^l[26],f[26],f[28],f[30],f[31]]+[0]*G(T.g_)
  for k,r,a,x,b,y in T.g_:p=v[a]^(d if x else 0);q=v[b]^(d if y else 0);v[k]=(p^q)if r==0 else((p&q)if r==1 else(p|q))
  for b,e in O(T.u_):
   g=v[e>>1]^(d if(e&1)else 0)
   if g!=f[b]:c+=(g^f[b]).bit_count()
 return c
def _tr(i,o=None,a=None,b=None):return{"trial":i,"message_a_hex":a,"message_b_hex":b}|({"observations":o}if o else{})
def n5(a):b,c,d,e,f=a>>1&1,a>>2&1,a>>3&1,a>>7&1,a>>9&1;n5=1^c^d;return 1|b<<1|c<<2|d<<3|((1^n5&b)<<4)|n5<<5|1<<6|e<<7|f<<9|(((1^f)&(1^e&n5))<<10)
def _ral(rq):
 T=o();p=[(n[i]-C[i])&F for i in R(16)];a6=B(ic(f,p));a7=sum(1 for a in R(7)for b in R(a+1,7)if _P[a][:3]!=_P[b][:3]);a8=sum(1 for nk in T.n_ if n5(nk)==nk);assert a6==1 and a7==21 and T.pk_==407627 and a8==24;a9=[]
 for t in rq["trials"]:
  aa=t["trial"];ob=None
  if aa==0:
   m=T.M;rg=M(f"alg|{t['seed']}");ab=_cu5(T);assert ab==0;g=0
   for _ in R(1024):
    bk=rg.randrange(16384);tg=1+rg.randrange(31);uw=m[x|bk];m1=sum(1<<s for s in R(25)if((uw>>(10*s+5))&31)==tg);m2=0
    for s in R(25):A=10*s+5;d_=(uw>>A^tg)&31;m2|=(0 if(d_|d_>>1|d_>>2|d_>>3|d_>>4)&1 else 1)<<s
    g+=m1==m2
   assert g==1024;c=[0]*30560
   for j in R(16):
    w3(c,Y+1,j,p[j]);w3(c,Y+3,j,n[j])
    if j<8:w3(c,Y,j,f[j])
   _comp39_sram(c,Y,Y+1,Y+5,Y+10);_comp39_sram(c,Y,Y+3,Y+5,Y+11);ac=B(rd(c,Y+10)==rd(c,Y+11));ba,be=R1(f,p);ca,ce=R1(f,n)
   def r():
    for j in R(4):
     for q,v in((0,ba),(2,be),(4,ca),(6,ce)):w3(c,q,j,v[16+j])
     w3(c,8,12+j,p[12+j])
   r();V=ccs(c);d1=rg.getrandbits(256);b2=rg.getrandbits(256);f0,fa,fb,f4,b7,b8,ak,b9=stage0_core_sram,stage0a_sram,stage0b_sram,stage4_sel_sram,stage123_sram,advice_b8b_sram,advice_k4dp_sram,advice_slp_sram;_,al,am=f0(c,d1,4,4,1<<20);_,an,ao=f0(c,d1,8,2,10000);r();bb,bc,bd,bv=fb(c,d1,2,2048);ad=B(bc==d and(bb&d)==(S&d)and all(L(c,Y,j)==v for j,v in O(TW+D+TE))and bd>=1);H=B(V and al==4 and am==32768 and an==1 and ao==8192);W=[]
   for bf,bg in((0,d1),(1,b2)):
    if bf:r()
    br,h_,_=fa(c,bg,500,10000,1<<36);Q=[L(c,Y+12,j)for j in R(8)];a2=[L(c,8,j)for j in R(16)];a3=[L(c,12,j)for j in R(16)];H&=B(br and h_>=2 and L(c,Y,0)==TW[0]and E(Q)!=f and a2!=a3 and c39(Q,a2)==c39(Q,a3)and all(((a2[z]+C[z])&F)==a3[z]for z in R(16)));W.append(Q)
   w,bh,bi=fa(c,d1,4,2,2048);H&=B(W[0]!=W[1]and(w|bh)==0 and 0<bi<=2048);ae=run_window_py(T,0,8,_V)
   for k in R(18):w3(m,Y+24,k,ae.ev[k])
   b3=f4(m,0)+f4(m,1)+f4(m,2);af=f4(c,1,Y+24,100);X=B(0<b3<=4000000 and 0<af<=100)
   for k in R(18):
    y=ae.ev[k];a4=min(EW[k],y+(y>>1 if y<100 else(y>>3 if y<500 else y>>4))+(16 if 100<=y<500 else 64));bj=min(GE[k],((y+(y>>4 if y<500000 else y>>8)+(a4<<5)+2048)*336<<47)+a4)
    if L(m,Y+10,k)!=a4 or r8(m,Y+14,k)!=bj:X=0
   ap,aq,bw,bx=T.B_;b4=startup_sram(c,m);ar,at,au=b8(c);b5=B(ar==ap and at==aq and au<=(1<<24)and c[U+18:U+24]==m[U+18:U+24]);c[AB:AB+400]=m[AB:AB+400];bl,bm,bn=b7(c,ap,aq,U+18,U+21,256,1,0xd83d38,64);b6=B(any(c[w_]for w_ in R(B1,B2))and all((c[w_]&m[w_])==c[w_]for w_ in R(B1,KB)));ag=B(bl==256 and bm==8 and b6==1 and(c[A3]&F)==(m[A3]&F)and c[KB:KB+800]==m[KB:KB+800]and bn<=(1<<37)and b4==1408);c[A3:A3+256]=m[A3:A3+256];av,aw=ak(c,2,4,4,1<<28);_,ax=ak(c,1,1,256,2048);Z=lambda a,l:(a[AB+(l>>4)]>>((l&15)<<4))&h;J={Z(m,l)for l in R(256)};a0=B(av>=2 and L(c,U+24,0)>0 and L(c,U+24,1)>0 and 0<aw<=1<<28 and 0<ax<=2048 and all(Z(c,l)in J for l in R(4))and all(Z(c,l)==h for l in R(4,256)))
   for c_ in R(16):w3(c,U+24,c_,(T.b_[c_]<<5)|T.s_[c_])
   _,_,_,ay=b9(c,4096);bo,bp,bq,az=T.p_;K=[1<<i for i in R(23)]
   for a_,A in T.pg:K.append(K[a_]^K[A])
   ah=sum(1 for t_ in R(24)if K[T.po[t_]]==PT[t_]);N=0
   for li,(b0,bs)in O(T.l_):
    bt,b1,bu=((4,16,38),(4,16,29),(5,24,64))[li]
    for x_ in R(b1):
     vs=[x_>>i&1 for i in R(bt)]
     for e in b0:op=e&3;va=vs[e>>4&1023]^e>>2&1;vb=vs[e>>14&1023]^e>>3&1;vs.append((va^vb)if op==0 else((va&vb)if op==1 else(va|vb)))
     gs=sum(1<<A for A,oe in O(bs)if(oe&1 if(oe>>1)==h else(vs[oe>>1]^oe&1)));ex=((CS_[x_]-9240596)>>5)&Z7 if li==0 else((T.b_[x_]<<5)|T.s_[x_]if li==1 else sum(((T.n_[x_]>>q)&1)<<i for i,q in O((1,2,3,7,9))));N+=G(b0)<=bu and gs==ex
   a1=B(0<bo<=215 and bp==63 and 0<bq<=123 and ah==24 and N==56 and 0<az<=(1<<55)and 0<ay<=4096);ai=b5&a0&a1;aj=s13_out_sram(c,[0]*16,p,I(n));P=1
   for u in R(2048):
    for n_ in T.n_:
     cy=(1 if(u>>1)&1 else(n_>>1)&1)if u&1 else((n_>>1&1)if(u>>1)&1 else 0)
     for A in R(2,11):a5=u>>A&1;cy=(1 if a5 else cy)if A==6 else((cy if a5 else 0)if A==8 else((cy|n_>>A&1)if a5 else(cy&(n_>>A&1))))
     if cy!=((u+n_)>>11):P=0;break
    if not P:break
   assert ac&H&ai&ad&ag&X&P and aj<=1024 and N==56;ob={"sfs_ok":a6,"sfs_sram":ac,"disjoint_21":a7,"packed_utab":T.pk_,"mem_bytes":30560*32,"nk5_ok_24":a8,"lut3_ok_56":N,"rec_u5_524k_fails":ab,"tag_ok_1024":g,"csb_2048_ok":P,"p0a_live_ok":H,"adv_sram_ok":ai,"p0b_ok":ad,"p13_ok":ag,"p4_exact_ok":X,"s13_aux":aj}
  a9.append(_tr(aa,ob))
 return a9
def _rlp(k):
 _,_,e=_rlv(8,8,1);d=[]
 for t in k["trials"]:
  a=t["trial"];h=i=None;b=None
  if a<G(e):f,j,g,l=e[a];h=c(">32I",*(j+g)).hex();i=c(">32I",*(j+l)).hex();b={"tier":f,"f8":B(F8(g[8])),"f9":B(F9(g[9])),"f10":B(F0(g[10])),"f11_tier":F1(g[11])};assert b["f8"]==1 and b["f9"]==1 and b["f10"]==1 and b["f11_tier"]==f
  d.append(_tr(a,b,h,i))
 return d
def _rpy(z):
 T=o();b=[];D=z["experiment_id"][-1]=="d"
 def a(n,m):u=t41(n,m.ev);return u,sum(1 for k in R(38)if m.c[k]>u[k])
 for t in z["trials"]:
  c=t["trial"];w=None
  if c==0:
   if not D:m=run_window_py(T,10000,1024,EW);F,r=a(1024,m);d=sum(abs(m.c[k]-RO[k])for k in R(38));e=sum(abs(m.ev[k]-RE[k])for k in R(18));assert(r|d|e|m.vf|m.ca)==0 and m.gt1==9 and m.gt2==5;w={"win_id":10000,"n_cvs":1024,"cdiff_l1":d,"ediff_l1":e,"thm41_viol":r,"verif_fail":m.vf,"good_t1":m.gt1,"good_t2":m.gt2,"gates":m.gates(),"thm41_ub":sum(F[k]*OC[k]for k in R(38))}
   else:x=M(f"nat|{t['seed']}");g=x.getrandbits;f=g(48);A=E(g(32)for _ in R(4));m=run_window_py(T,f,1024,EW,A);_,C=a(1024,m);h=m.ev[1]+m.ev[2];assert(C|m.vf|m.ca)==0 and m.ok and m.gt1+m.gt2>=1 and 55000<=h<=76000 and 45000<=m.ev[4]<=65000 and 45000<=m.ev[5]<=65000 and 5000<=m.ev[6]<=8600;i=(50,350,200,10,400,500,100,100,60,60,50,30,20,500,200,50,20,5);j=run_window_py(T,f,32,i,A);_,G=a(32,j);l=B(all(j.ev[k]<=i[k]for k in R(18)));_,s,y=dc4_drive_sram(T,x,2,8,EW,GE);p=E(EW[k]+100 for k in R(18));_,H,v=dc4_drive_sram(T,x,4,16,EW,p);q=B(all(r8(T.M,Y,k)<=p[k]for k in R(18)));assert(G|j.vf|y)==0 and j.ca&l&v&q and s==2;w={"nat_cvs":1024,"nat_t1":m.gt1,"nat_t2":m.gt2,"nat_band":h,"nat_bmh":m.ev[4],"nat_claw":m.ev[6],"nat_viol":C,"tight_abort":j.ca,"tight_ok":l,"drv_wins":s,"drv_halt":v,"drv_ok":q}
  b.append(_tr(c,w))
 return b
def _sw1(ss_):
 m=M(f"w1011|{ss_}");g=m.getrandbits;c,i=b10(D[2],D[3],TE[0],TE[1],TE[2],TE[3]);a,b=[],[]
 while G(a)<16 or G(b)<16:
  j=(g(32)&(~d&F))|S&d;e=(c-j)&F;k=F1(e)
  if(k==1 and G(a)<16)or(k==2 and G(b)<16):
   f=(i-Z(TE[1])-H(TE[1],TE[0],j)-K[10])&F
   while 1:
    l=(g(32)&~Z8)|j&Z8;h=(f-l)&F
    if F0(h):(a if k==1 else b).append((h,e));break
 return a,b
def _rsm(p):
 eid=p["experiment_id"];d=[];s=_b8b();b=(1,)if eid[-1]=="1" else((0,2,3)if eid[-1]=="3" else((4,6)if eid[-1]=="6" else(5,)));l,m,_=_rlv(32 if 1 in b else 0,48 if 5 in b else 0,0);e,f=(-86.0,-70.0)if b[0]<4 else(-87.0,-71.0);a=2 if G(b)==1 else 1;k=80 if a==2 else 112
 for t in p["trials"]:
  g=t["trial"];c=None
  if g==0:
   sd=f"{eid}|{t['seed']}";n,o=_sw1(sd);h={m_:[0,0,0.0,0]for m_ in b}
   for ri in R(a):
    u=_s7c(sd if a==1 else f"{sd}|r{ri}",k,b,s,l,m,n,o)
    for m_ in b:i=h[m_];j=u[m_];i[0]+=j[0];i[1]+=j[1];i[2]+=j[2]/a;i[3]=max(i[3],j[3])
   c={"disjoint_cars":7}
   for m_ in b:r=h[m_];q=round(math.log2(r[2]),5)if r[2]>0 else-999.0;assert r[1]==0 and r[0]>=2 and r[3]>=4 and e<=q<=f;c[f"m{m_}_hits"]=r[0];c[f"m{m_}_alive"]=r[3];c[f"m{m_}_vf"]=r[1];c[f"m{m_}_log2"]=q
  d.append(_tr(g,c))
 return d
def main():b=json.load(sys.stdin);e=b["experiment_id"];a=(_ral if e[-1]=="a" else(_rlp if e[-1]=="s" else(_rpy if e[-1]in("y","d")else _rsm)))(b);print(json.dumps({"schema_version":1,"trials":a},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
