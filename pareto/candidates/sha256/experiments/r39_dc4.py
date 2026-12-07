import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
R=range;_E=enumerate;_T=tuple;_N=len;_I=int;_RR=random.Random;_ld=lzma.decompress;_up=struct.unpack;_uf=struct.unpack_from;_pk=struct.pack;F=0xFFFFFFFF;Z0=0x3FFFFFFF;Z1=0x1FFFFF;Z2=0x7FFFF;Z3=0x1FFFF;Z4=0xFFFF;Z5=0x3FFF;Z6=0xFFF;Z7=0x7FF;W=(1<<256)-1;_L=list
_B=_ld(_b85("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;68~F|6Kq~3(Z7jq(@=SQn_=3XCboRGKR9R(HQMXR9k?p>CZ_I=Uc`-GT71wcf6oH9F(f4o1J8+l#I}w>AR58aGA|y<>pXFmhUi5_EozyKZ??>RKY#e({TlXihMtdibH+wQM&}ul%EqV<7o6s>K>otNG|QA2hO@I2_Q&uixvr_FSs0NWm&DIgqh$c*+Z4vlH5kvwUah{aeABib^)K5o6l76tLRdAa)&>pehF@4y90NB>@|#S4?{h@r=hP8gUcFPU+GV3vk9RWBmjPf-<_J`#|z<+Fi6n?3B;b(fA4c`chep1<+&YDKC2v#y6%CC+zF82en+yDp$N#HXJeu_%Fej*UHPSuAXvFhO`?L}LOyPsi|En9FAa(AEX$8W5Ko>zJ2K-Hl=^tGs~s-coT&ag@Ymd2mc()c6vzk(pxvg}p1}6uYK~M<?(Ju=1z{GwQZ@d6f!*~bgup&+*=l8}<yEkF(+M_V0nV>*S2Y_}K&ztu)rv^hr~P^9B5i(p{arhAy5#d9L+P@|W7Ke7GwNuvTdvH@g7n&oAR}r3f#@_z_=@%8RF?7D)KEp+wS>~}c_kbxoI<TT>)8e<!nuTPzdqJ5>sE<1h7EDFM=V`Du@ekhERy}~?7n+fumEbb?u#TH*S>ZxLXJGG9)lVruG4OwwC-D3PhVN)qRo6c;g26`S#_cqRn>R}u#m19Rbz(+LV$}UR_&w&5M%RMg@$9KG~WAr6ncsT`y9SV`yl)SS?k5ABKO&3Bnb|>9p71^AOK<~W%6pWSGK#WX#Q0*0W<njL=+%Vt46++U_9{vJTu&|F3|*)z<+%=G+CNO#CUI{!U852^m6hXbA$6_ySf3YV7$_jwgOEP0*|jl|1_vNRV1-bS<OA-fJoq$_ccIujC6VB?2+L^zL#5IuT_LV0Yw+?+X%~@V=Rysa~I54iu`a|H}1F_ZP}<zv;>h)X5bzax^xHfwF-Fe1V$xQ&+r17%8aQFL_|@mvuSrQDYz}QuUv2rJ;7EcGd*0F)=y?zbL*^p?E%;3Ga1e{`|laqmq96Q7v5E$_vNvE3qEm{+pp@uJzl+W?(dASZ-_8MV;%iW#<<!bG`o-z;&c<6mkpgJLj!e7I})bZMt#Hyy+bW#%Xrm0Mw=PYF>B|xnk(&g&Pzc3Cb55Ee0E;j%NXw^ehj9LXkeCTqU5!5h(r_1@JO_z{0wa;0Sof`BI|!rJGlW7E}3-0rPWZnjiZ?Nj97o+rncFm7?jiTe5B48fET#|EGiZJ+&r$pb@KmCAU%exOei@iXy|hU*nD^2SjS3nFll-84kb8BFbb~jmVzD3{!3@It8!3X*yZynCtpsvyCr2jZjJp{BI+0f>9{*T9paK7cwbVSO~Ai@2Gm)}c`|>kHH~RHAIqax3yJyclt*s*mR%4C=~4x%uJh8;3mXbRY^8+14>J0CzP=_z1G$Coatk5hL3*Alr7ZDd%vv>L6Ra2)4^B>Z%iHdn^c=cgW=UC0#bX9Li@4JfaEfe;!th`wY#gUW?(=ZaZIT_vZSy?AS{V(9FBWp!$&$66tP_e~6o`{{e)9&+T;qCLi@C#2DMU^f`><vFnjmNBa1Hz~`!$C!6EWKY&!EIu?2ey8d(rjPn!>C0B-7uZy0K_ce^+4Pn4YBT#QRN%4J=SEry@`9mJCH!#bNoWq(MU)549~+Qp!>T8CrLgo`%Zf>B5j1LC#jgru<$(rxaDrcVyFUC2ElJceCSQvRO8MZ-9=WzEH@ZZoNPiBMOJ|guZe6W!l9U@G_q}KG%;LHF{muu?l(?t&lTgxrN0k&8BrVoiJVG!KM=57^jP&&xZO-{!S0Ri9EFzO$#7n#tq5c!(DBtou4-gOd<qBMGm&BV6!D=n#m$kgw$>Y_w{*NwpUoYlZdxHLC_!I!_CWv0BGeBMagOVBYT36y_eR;%n?3vuQGwakWyVqrN(ce9eIo1dEA!f#0l1)k(oNaaD@~X`lTsQaSPbM$h35ln{mLwi5J}KuwOQ2y+CthRF7_Xgr^NUaYdhb06@;>=wVppTu8*rhwU-W@$34aUs_p1^R3ugx?o4rOGn+e2P?zKqo%#d9?>s-hGL{~Gl?F->~c+a;@V!jcV$djQ~@_3G}4?~n>RKr*rE=V{lXh|pDVr^(cp+_iI-dO+m|?OQ8k6_LDGNzq<t#5dkef#*aLm{IGN(XQ?Y@MlX@k}@s}e6yfRDY3-*<f^QG$oUmb6FSsLE{3{7?lX~H0u5riu=8oeM5**5WRloG3>-Kvk`=o-lnj78=-{e?wI@%jZ{c32KY=HZTr1H=?*04)aw2ZAyJs=)AmhGHBx!GsZt<4I5F;;Zp!Eo!!{PZZq^5Jn$jC)d4+5-Wy}BDi_Iqbi004YC*}-S20Y%Fa-^7hv*zth@1Cf5cJ{5Tu@ijy6eEyAPc6^h^gJXPd%Y2y6fha?5RgJ9bn2e3rNZ*eVE0*V<uR3}PIiq6FPri~SbVz!HF?VMY(zcR^<vDw}9yA&Cvsq3|IIh#KRIB%l=8#s-2%!w4;iw&Kq&K_jU8v!;kI;pAc4&IVH1CdK7hcE_CQ@7M>@uAS*}|NP0?8$`frtZ4kv^i=jECH+syxD8z5%jSf!l%lxT$AN8Y-TcxhC`ELXz}{6+2#@a(n}3T2tsN@>8ZfujdLwt+yrLiz)B}NTr$%9bFLb~y6*kl4?i#;!nsug7qOGOfQvL^^xjyQT$Sw2j)7I>~!our(Wk@9p0a3`0G%JyLz6*yYhT@j!jZB5r;bn>2Pn{T93Buwiiq3Sb3)E-Paas`o9~O2@*T(7K^vrXbgAA_~g9ec$WQ}QPdlvx9La_ll2N`I}So$9CM>oFv(7|J__i%yb?{7DD5j@O#fGwO$Vww=4$_Yh6JNtiFSdft(@O69~`b+=2@E+{2R^nl%r((#X)jbJ;PAyMX1=BWoHSydgr%d#uhH7778@Ne9*Zb0Ojd4e|W#q~po*T-Hn_|iDAGDSZVhG8c4Re?GEC-&##B?lX@c)7ADtW;B9$~e9x{mTT{el~P(n91%q`I>MQC$MA-My;S@4=f^>mYU~zHvz(VF<QI#{@FG$+Tc-9mzzC3|5<uR&HRvh>9P0ImSHmT=#3N^2-u-z;`Xl?UEnD=d2UnE@G2%o8wXRJWTTJoB28pSZQ>-Xx##|p{cWPwwLKCUA5Gu=OcOUX`h+Yn_tdeFo+~2^Yyn=trhB^o8(;E8$Wn5=9(6T{dMbYps^kWKUC0^8pE1kC2OHJ0{^#wM00!I@EXTPfnCyT21(CSfSwXzh;zVn&s;UKRKAkpS@A_wYeqeKV4aeiKLEs4mn)hxWIEiF)TMRnOrl@zj123NQH%y46*7W6ug5nbm74VT9hyo)8t*d~f@agx(0Lx%E1Q(2Eb7#*<xTY9S>D356FHLHP1EvwyZ5}<D-g5TX2r^#-f3vkTtep`M1ZxBXCUIfstgH=CmdrImDpgwb^)=7I`9EF`nhJOCm>5{ikaNL)Pb|N>yUmwQ9<5)-q$qbA9K-avM5RY&Pp|)YY8TbV<(#JBArN@lTU!dPdgAmd~nS0Sua5nB?T=YKC&>#qLxwjA<!b2yQbklo$aXCo3P4f6~O31+jy%r{IK#9m|{I#U9*>*7RoYa{tttJ5U}B~$!yS_T>gZYEW<@ZkPP!Q1iQ@v{}xsyKurfpt#{`Hym4b={)irxDjI?KH-T9zXJsEnqqi1Lhz<3xe1uN)eHw(e#Av%@mXy)zd4>FQDoSlI`O?80;kNjSEDtJ#wpxngVvO<j5ewx?!v31(1>MYdbYZclH}NMIZjBm<_wc-L7jdB-{z8^&2l*!3VjjTL40(O>%4);%S77~d=6C!#x*(etnXaUhde|vJBST)X0f;$z90u3r3SjcI@2jrMXo0>tAPT0orDdf6C&s^<!P7fWNHBUVJ3`aGK)d^<-N{huoruD-95TLCtZyx1!DoX$j7=YwMU<+3F0zYJKiEQ#YfJV;7g^Tq&Xz@WBL+>65jwC}iX`}ZAX|;2*EC$#X1~JHxvU^%;uu6f!RWVznYZ{S%9h(YV9&tcS0iJ)9>b}ZtHuD$j2L29FPv;Ghn7k{Y)qIxKHoM!b#Q>E`sy%5{=6p=saa|_^2N-~pYw|wy;at*d7er!P@$W{^eOH!HF3XYds;oyHXenPv;_aSB(xwwPeVu21-Y7lAh*kvUY8rDfS!yz2Ls&pzvrV}AX>ayx`K*{B%_i*$B;6<@u-z6Fp!_%6^>S%uE08n$GBf;og+}ZW9!PJ+$OxPE_eiqcLQ|E5%(JJtW!<EcjVu%WYhLBwe3WV?9iCwkr)+y#-okKcx7##MHWI9LU}y@Ln856s#i#a`OqHE4s$%-cE$`>fRqE_>B23*x>%E4Tf9BCzIxKXtnjTj5~gKuRpCH1<Ew9z<HKY^)BJe3X5n?}L1bSHqzFR{h=2@*N~|V_WY+PxP?^9fxFc>T#?ad74zd0=6ef?X6XV-qvXLwE?6a3GXg3RB0>NFY9&D^8FdkpCBzzchI5OV4^RY@6cW4xvIl76`YP@>X(&d#3W$2#`xV`nE#w*9?xvbgK8x^%z>V7<m3R%Mq1j_0X#L;8g*hK&mS*u(m6EdxQu`6Ir(zwym@a~=OmldXhrUFkurD$b~C0kC@;X!V0ET=#>gYs9n#+aLnsR(i?xZ;|=Lu%-D_-DfnQ^t|o7!lEYg65gEst$GcvWm2qcJIN8HWd{Nj(u^nVuKN5<5{@>g4m<Jd6d>a!mRUrSvv7ywwpyC;xheJg~78jae~3zyk*g|0GiwRapMYxl(Keri@z`%?N9pYewRlqIv$85u`bFo(PW(Cji1?@Lm$jB(qOd#>~nf7dQ-jFOQ)JcA{wR&hfW54ftaC$;#lD`0OGOELQuUZw--)_i`BFvFMf14aa6$0uG6HYi^tIVlH}eNlsAB_PZ}$&jrzc=)4qSN`wBhAw`R+1Uj(%0P4EqU3<zK3VFR(<u0NgSq-*6qmN^0|kVe7xYKWE@KQZkmN~+=767`Cl_s-2pJ?<r#CMQF=Ft&{v<VB~ji@?KDYfg}m{~kexpf_o?Iw(3OF;4_5nlErxmYxEucSo==Cz-qXkAfkEbhQGeE|owNW>|*NbX?dvrNaQ%=lz1KzC<O_AZR>L-5=2)P4`oDDEADC)cRU2u5=L-udCxpFx?ZWjEKGKB{vLB??x)fG=BcR$76~1=O`Z=(FT|^2(9(z-jHlOHsN27i*=EGqu=ZS+q`q{H$uFfQZ2yc*7o!wAzOqv5f5X#RH(&@$jsB554PQ5a><D1uZ!xKATKhNg?)|ZbBBE`CY;A!-jS{;IXhl9Ui~i8qwf2BFFvPt$r8ujqw;C%m<GQ3dFIbY-CKcmCPc83+B>j@ezR0;IAGLk#^$~G#Q$`5WqvSA;%KXuxz)OLYU(JjUO-|Jve>oL&>r=@9|ejHQp5(j$($#q{%^R$$}8}VrZ>eyA<nHKew1;H^3GkwN=W@9d0q<Ji5!Q4=`hGuQGAMf9sXZ?x4CqxCMHKQT#^063Hy(^q8zHS7^lZX*LH1fN#>J9IN@7*1Nqo&2a0Z!e(Y>*T|*iRejG$ANzXl>l|*SecpgqLt)t=7&Ro-}?G%nx={xT(0v&i=(GGgElSF8_=jqvV9T^2VVeRh$7e_2|uz?~SUKqu6=EVOls6^WSS%PokR+q+A=L4J~ot=Hx#;bL%da)a7Cb@w!u3}tsbu)0WIFvi9lzUt|@4r&q2?eD2Z}WKbuO9L)F>ba?)*E%TxTvyWH(9h5-WuZy3b`a_W_2#u2@>}K_zSF^tU~R=%|#stdGFUaJ!0m5_uT5=7WpgnH^bl;nuH$<8}m5{WtYy93MV{Wf2DIj_Io?Q^;L61nPNvyjfw@G7SXvh*syo9HUE#|jJUJQuPgrj82|tPcclxKQOnH000EmMihTe8#TIy8vBYQl0ssI200dcD"))
K=_uf("<39I",_B,0);_tm=_uf("<408H",_B,156);_3=_B[972:1370];_C=_uf("<270I",_B,1370);_SS=_uf("<15Q",_B,2450);_K=_B[2570:15434];_L_=_B[15434:]
IV=_C[0:8];CP=_C[8:16];MP=_C[16:32];TE=_C[32:36];TA=_C[36:40];TW=_C[40:44];_D=_C[44:60];_P=_T(_C[60+5*i:65+5*i]for i in R(7));EW=_C[95:110];_V=_C[110:125];RE=_C[125:140];RO=_C[140:164];C0=_C[164:182];PT=_C[182:206];TP=_C[206:208]
D8,T8,D9,T9,D10,T10,D11,G6,W17,FC,TC,W2_,EB1,R2,KC1,KW1,KCA,C17=_C[208:226];HN_=_C[226:228];HK=_C[228:230];CO_=_C[230:246];OC=_C[246:270];CS_=_T(0x8D15B4+(o<<5)for o in CO_)
W_TOTAL=86<<60
GE=_T((((s+(s>>4)+(u<<5)+2048 if s<500000 else s+(s>>8)+(u<<5)+2048)*86)<<49)+u for u,s in zip(EW,_SS))
B1,B2,B3,UB,KB,AB,A3B,TB,Y,U=0,8192,12288,14336,30720,31445,31845,32101,32133,32165
def _ic39(a,b):return c39(a,b)==c39(a,[(b[z]+_D[z])&F for z in R(16)])
def l3(b,x):
 p=0
 for _ in R(b+1):h,a,k=_3[p],_3[p+1],_3[p+2];p+=3;c=_3[p:p+3*a];p+=3*a;d=_3[p:p+k];p+=k
 v=[(x>>i)&1 for i in R(h)]
 for i in R(0,3*a,3):e=c[i]|(c[i+1]<<8)|(c[i+2]<<16);j=e&3;f=v[(e>>4)&127]^((e>>2)&1);g=v[(e>>11)&127]^((e>>3)&1);v.append((f^g)if j==0 else((f&g)if j==1 else(f|g)))
 r=0
 for l,o in _E(d):r|=((o-254)if o>=254 else(v[o>>1]^(o&1)))<<l
 return r,a
def S0(x):return((x>>2)^(x<<30)^(x>>13)^(x<<19)^(x>>22)^(x<<10))&F
def S1(x):return((x>>6)^(x<<26)^(x>>11)^(x<<21)^(x>>25)^(x<<7))&F
def s0(x):return((x>>7)^(x<<25)^(x>>18)^(x<<14)^(x>>3))&F
def s1(x):return((x>>17)^(x<<15)^(x>>19)^(x<<13)^(x>>10))&F
def H(e,f,g):return g^(e&(f^g))
def J(a,b,c):return(a&b)|(c&(a^b))
def cz(x):
 r=0
 if(x&Z4)==0:r+=16;x>>=16
 if(x&255)==0:r+=8;x>>=8
 if(x&15)==0:r+=4;x>>=4
 if(x&3)==0:r+=2;x>>=2
 return r+(0 if(x&1)else 1)
def F8(w):return((s0((w+D8)&F)-s0(w))&F)==T8
def F9(w):return((s0((w+D9)&F)-s0(w))&F)==T9
def F0(w):return((s0((w+D10)&F)-s0(w))&F)==T10
def F1(w):
 d=(s0((w+D11)&F)-s0(w))&F
 if d==0x2000BE60 or d==0xE000BE60:return 1
 if d in(0x2000BDE0,0xE000BDE0,0x20013E60,0xE0013E60,0x20013DE0,0xE0013DE0):return 2
 return 0
def c39(j,k):
 w=_L(k)+[0]*23
 for i in R(16,39):w[i]=(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&F
 a,b,c,d,e,f,g,h=j
 for r in R(39):l=(h+S1(e)+H(e,f,g)+K[r]+w[r])&F;m=(S0(a)+J(a,b,c))&F;h,g,f,e,d,c,b,a=g,f,e,(d+l)&F,c,b,a,(l+m)&F
 return[(a+j[0])&F,(b+j[1])&F,(c+j[2])&F,(d+j[3])&F,(e+j[4])&F,(f+j[5])&F,(g+j[6])&F,(h+j[7])&F]
def dw(a):h=c39(IV,[0x44433452,a&F,(a>>32)&F,0x52484F57]+[0]*12);return(h[0],h[1],h[2],h[3])
def R1(b,m):
 a=[b[3],b[2],b[1],b[0]]+[0]*16;e=[b[7],b[6],b[5],b[4]]+[0]*16
 for r in R(16):c=(e[r]+S1(e[r+3])+H(e[r+3],e[r+2],e[r+1])+K[r]+m[r])&F;e[r+4]=(a[r]+c)&F;a[r+4]=(c+S0(a[r+3])+J(a[r+3],a[r+2],a[r+1]))&F
 return a,e
def ST(s,k,w):a=(s[7]+S1(s[4])+H(s[4],s[5],s[6])+k+w)&F;return[(a+S0(s[0])+J(s[0],s[1],s[2]))&F,s[0],s[1],s[2],(s[3]+a)&F,s[4],s[5],s[6]]
def vg(k,p,q,s,t):
 A=[k[3],k[2],k[1],k[0],p,q,s,t,TA[0],TA[1],TA[2],TA[3],0,0,0,0];E=[k[7],k[6],k[5],k[4],0,0,0,0,0,0,0,0,TE[0],TE[1],TE[2],TE[3]];c=[0]*12+_L(TW)
 for r in R(12):
  d,f,g,h,e=A[r],E[r],E[r+1],E[r+2],E[r+3]
  if r<8:b=A[r+3];o=(A[r+4]-S0(b)-J(b,A[r+2],A[r+1]))&F;E[r+4]=(d+o)&F
  else:o=(E[r+4]-d)&F
  c[r]=(o-f-S1(e)-H(e,h,g)-K[r])&F
 u=[(c[i]+_D[i])&F for i in R(16)];l=_L(c)+[0]*4;m=_L(u)+[0]*4
 for i in R(16,20):l[i]=(l[i-16]+s0(l[i-15])+l[i-7]+s1(l[i-2]))&F;m[i]=(m[i-16]+s0(m[i-15])+m[i-7]+s1(m[i-2]))&F
 if l[16]!=G6 or l[17]!=W17:return 0,c
 if((m[16]-l[16])&F)!=0xF7801000 or((m[17]-l[17])&F)!=0xC0000000:return 0,c
 n=F1(c[11])
 if not n or not(F8(c[8])and F9(c[9])and F0(c[10])):return 0,c
 a=_L(k);j=_L(k)
 for r in R(18):
  a=ST(a,K[r],l[r]);j=ST(j,K[r],m[r])
  if r==7 and a[:4]!=_L(TA[::-1]):return 0,c
  if r==11 and a[4:]!=_L(TE[::-1]):return 0,c
  if r==16 and(((j[0]-a[0])&F)!=0xFCFF0000 or((j[4]-a[4])&F)!=0x00000100):return 0,c
  if r==17 and(((j[0]-a[0])&F)!=0 or((j[4]-a[4])&F)!=0x807D6401):return 0,c
 return n,c
def rec_u5_bp(T,c,h):
 v=[(c>>(5+i))&1 for i in R(25)]+[(h>>i)&1 for i in R(5)]+[0]*_N(T.g_)
 for k,g,a,j,b,l in T.g_:d=v[a]^j;f=v[b]^l;v[k]=(d^f)if g==0 else((d&f)if g==1 else(d|f))
 u=0
 for b,e in _E(T.u_):u|=(v[e>>1]^(e&1))<<b
 return u
def _b8b():a=[0]*32224;b,c,_=advice_b8b_sram(a);return b,c,[r3(a,16,i)for i in R(19)],[r3(a,19,i)for i in R(19)]
def b2(b,a):return((b>>8)+((a<<8)|a))&Z6
def b3(b,a):return((b>>8)+((a<<7)|a))&Z7
def u5_(d,c):b=(d>>14)^((c<<2)+c);a=(b>>5)+(b&31);return a-31 if a>=31 else a
class _DT:
 def __init__(S_):
  S_.M=[0]*32224;S_.lp=[0]*8
  for l in R(256):
   for b in R(8):
    if(l>>b)&1:S_.lp[b]|=1<<l
  S_.m_=0;S_.sm_=0
  for s in R(25):
   S_.sm_|=1<<(5+10*s)
   for b in R(5):S_.m_|=1<<(5+b+10*s)
  M=S_.M;a=_K;S_.k11=_L(_uf("<24H",a,0));S_.n_=[(-k)&Z7 for k in S_.k11];S_.b_=_L(a[48:64]);S_.s_=[];E=0
  for d in S_.b_:S_.s_.append(E);E+=d
  assert E==25;S_.tb=25
  for p in R(24):w6(M,U+12,p,S_.k11[p])
  for c in R(16):w3(M,400,c,(S_.b_[c]<<5)|S_.s_[c])
  n1,n2,n3,sa=advice_slp_sram(M);S_.p_=(n1,n2,n3,sa);S_.g_=_T((30+i,e&3,(e>>4)&1023,(e>>2)&1,(e>>14)&1023,(e>>3)&1)for i in R(n1)for e in(r3(M,200,i),));S_.u_=_T(r3(M,240,i)for i in R(32));S_.pg=_T(((r3(M,260,i)>>4)&1023,(r3(M,260,i)>>14)&1023)for i in R(n2));S_.po=_T(r3(M,280,i)for i in R(24));S_.l_=_T((_T(r3(M,300+(u<<5),i)for i in R(r3(M,402,u))),_T(r3(M,324+(u<<5),i)for i in R(11 if u==0 else(7 if u==1 else 5))))for u in R(3))
  for wa in R(536):M[wa]=0
  q,r,_=advice_b8b_sram(M);S_.B_=(q,r,[r3(M,16,i)for i in R(19)],[r3(M,19,i)for i in R(19)]);G=(_N(a)-64)//2
  for X in R(25):
   o=X*256;ab=AB+X*16
   for l in R(256):v=(a[64+o+l]<<8)|a[64+G+o+l];M[ab+(l>>4)]|=v<<((l&15)*16)
  S_.pk_,_,_=stage123_sram(M,q,r,U+18,U+21,1<<19,1,0,0);I=(KCA-C17)&F;g=s1(TW[3]);f=A3B
  for Z in R(2):
   for p in R(24):
    L=(-((HK[Z]<<11)|S_.k11[p])-g)&Z0;N=[(0,0,0)]
    for i in R(32):
     w=(TA[1]>>i)&1;y=(TA[0]>>i)&1;z=(TE[1]>>i)&1;O=(TE[0]>>i)&1;kc=(KC1>>i)&1;cb=(I>>i)&1;kb=(L>>i)&1;P=(R2>>i)&1;A=(EB1>>i)&1;B=[]
     for h,ce,Q in N:
      for x in(0,1):
       se=x+kc+ce;m=se&1;V=se>>1
       if P and m!=A:continue
       if i<30:
        mj=(w&y)^(w&x)^(y&x);ch=(z&O)^((1-z)&m);D=Q+cb+ch-mj-kb
        if D&1:continue
        n=D>>1
       else:n=0
       B.append((h|(x<<i),V,n))
     N=B
    t=[[],[],[],[]]
    for h,_,_ in N:
     if F1((KW1-h)&F):E_=(h+KC1)&F;S=(KCA-J(TA[1],TA[0],h))&F;T=(S-(C17-H(TE[1],TE[0],E_)))&F;K_=(-T-g)&F;t[K_>>30].append(h)
    for h2 in R(4):
     C=sorted(t[h2],key=lambda x:(x+KC1)&F);d=_N(C);assert d in(8,16);mi=Z*96+p*4+h2;M[U+(mi>>4)]|=((d<<9)|(f-A3B))<<((mi&15)*16)
     for j,h in _E(C):M[f+(j>>3)]|=h<<((j&7)*32)
     f+=d>>3
  assert f==TB
class _MT:
 __slots__=("c","ev","ok","gt1","gt2","vf","ca","cf")
 def __init__(S_):S_.c=[0]*24;S_.ev=[0]*15;S_.ok=1;S_.gt1=0;S_.gt2=0;S_.vf=0;S_.ca=0;S_.cf=0
 def gates(S_):return sum(S_.c[i]*OC[i]for i in R(24))
TM=_T(_tm[i*24:(i+1)*24]for i in R(17))
def t41(wc_,e):
 a=(1,wc_)+_T(e);d=[0]*24
 for f,b in _E(a):
  c=TM[f]
  for k in R(24):d[k]+=b*c[k]
 return d
def run_window_py(T,wi,wc_,bj=None,rh=None):
 m=_MT();C=m.c;Q=W;CO=CO_;HN=HN_;M=T.M;lp=T.lp;Tm=T.m_;cn=T.sm_;ay=s1(TW[3])
 if rh is None:rh=dw(wi)
 def g(n=1):C[22]+=n
 def Z():C[11]+=1;g()
 def ld(wa):C[7]+=1;C[0]+=1;C[6]+=1;ok=1 if wa<32224 else 0;m.ok&=ok;return M[wa if ok else 0]
 def z(ek):
  C[13]+=1;g()
  if bj is not None and m.ev[ek]>=bj[ek]:m.ca+=1;return 1
  C[15]+=1;m.ev[ek]+=1;return 0
 def bh(a,c,co):g();C[21]+=2;return((a^c)^Q,a|c)if co else(a^c,a&c)
 def az(bn,a,bw):g();C[21]+=2;return((a^bw)^Q,a&bw)if bn else(a^bw,a|bw)
 def b1(c0,c1,w):C[0]+=1;g(2);return(Q if c0 else 0)if c0==c1 else(w if c1 else(w^Q))
 def b4(w1,w2,w3):return N(N(ld(B1+w1),ld(B2+w2)),ld(B3+w3))
 def a6(x):C[14]+=1;C[15]+=1;C[10]+=1;l=x&-x;return cz(l),x^l
 def aa(ao,v):
  o=[0]*11;I=0;g()
  if v&1:o[0]=ao[0]^Q;I=ao[0]
  else:o[0]=ao[0]
  for b in R(1,11):o[b],I=bh(ao[b],I,(v>>b)&1)
  return o,I
 def X(a,b):C[21]+=1;return a^b
 def N(a,b):C[21]+=1;return a&b
 def O(a,b):C[21]+=1;return a|b
 def mr(a,rj,dj,c,r):
  g(2)
  if dj:rv=(r^Q)if rj else r;C[21]+=4;return(a&c)|((a^c)&rv)
  C[21]+=1;return(a|c)if rj else(a&c)
 def xr(a,rj,dj,r):
  g()
  if dj:a=X(a,r)
  g();return(a^Q)if rj else a
 def xu(a,rj,dj,hc,c):
  if hc:g();return(a^Q)if rj else a
  return xr(a,rj,dj,c)
 def mu(a,rj,dj,c,hc,s):
  if hc:g();C[21]+=1;return(a|c)if rj else(a&c)
  return mr(a,rj,dj,c,s)
 def cj(a,bo,cp,rj,dj,r,hc):
  if hc:x=X(a,r);C[0]+=1;g();return(x^Q)if(bo^rj)else x
  dd=cp^dj;dr=bo^rj;C[0]+=2;g()
  if dd:a=X(a,r)
  g();return(a^Q)if dr else a
 def cl(cv,aq,cw,eb,k):
  nonlocal B;d,i_,e,j_=cv[0],cv[1],cv[4],cv[5];cq=0x7FFC0E07|(aq<<15);C[15]+=15;C[10]+=13;C[0]+=5;E=(k&7)-7;m=E&7;b3=1 if E<0 else 0;h=[0]*27;o=(k>>3)&1;g(2)
  if b3==0:h[3]=(lp[0]^Q)if o else lp[0];bw=0 if o else lp[0]
  else:h[3]=lp[0]if o else(lp[0]^Q);bw=lp[0]if o else Q
  for b in R(4,9):h[b],bw=az((k>>b)&1,lp[b-3],bw)
  M=bw;u=((k>>9)&15)-7;S=u-1;cr=1 if u<0 else 0;cs=1 if S<0 else 0
  for b in R(9,13):h[b]=b1((u>>(b-9))&1,(S>>(b-9))&1,M)
  ct=b1(cr,cs,M);bw=ct;h[13],bw=az((k>>13)&1,lp[6],bw);h[14],bw=az((k>>14)&1,lp[7],bw);D=bw;a=((k>>15)-(cq>>15))&Z3;j=(a-1)&Z3;g();h[15]=D if(j&1)else(D^Q);T=(((a^j)>>1)&1)==0;V=(((a^j)>>2)&1)==0;ah=(a&0x7F)!=0;sw=0;Z();G=[0]*5;c=[0]*5;w=0;ke=0
  if ah:
   g(6);G[0]=(h[13]^Q)if(((m>>2)^(a>>7))&1)else h[13];t=X(h[3],h[14]);G[1]=(t^Q)if((a>>8)&1)else t;t=X(h[4],h[15]);G[2]=(t^Q)if((a>>9)&1)else t
   if T:G[3]=(h[5]^Q)if(((a>>1)^(a>>10))&1)else h[5]
   else:g();di=D if((j>>1)&1)else(D^Q);t=X(h[5],di);G[3]=(t^Q)if((a>>10)&1)else t
   if V:G[4]=h[6];w=(((a>>2)^(a>>11))&1)<<4
   else:g();dk=D if((j>>2)&1)else(D^Q);G[4]=X(h[6],dk);w=((a>>11)&1)<<4
  else:
   sw=1
   if z(0):B=1;return 0
   g(4)
   if T:h[16]=Q if(a>>1)&1 else 0
   else:h[16]=D if(j>>1)&1 else D^Q
   if V:h[17]=Q if(a>>2)&1 else 0
   else:h[17]=D if(j>>2)&1 else D^Q
   for b in R(22,27):i=b-15;h[b]=b1((a>>i)&1,(j>>i)&1,D)
   G[0]=X(h[13],h[22]);g()
   if(m>>2)&1:G[0]^=Q
   for b in R(1,5):G[b]=X(X(h[b+2],h[b+13]),h[b+22])
  el=m+(eb&7);ec=el&7;e0=[0]*30;p=(eb>>3)&1;g(2)
  if el<8:e0[3]=(h[3]^Q)if p else h[3];I=h[3]if p else 0
  else:e0[3]=h[3]if p else(h[3]^Q);I=Q if p else h[3]
  for b in R(4,15):e0[b],I=bh(h[b],I,(eb>>b)&1)
  L=I;C[15]+=3;P=(a+(eb>>15))&Z3;bu=(P+1)&Z3;bv=(P-1)&Z3;x=X(D,L);g();e0[15]=(x^Q)if(P&1)else x;eh=(((bu^P)|(bv^P))&0x7C00)==0;Z()
  if eh:
   for b in R(4):t=X(e0[b+6],e0[b+11]);g();c[b]=(t^Q)if((P>>(10+b))&1)else t
   c[4]=X(e0[10],e0[15]);ke=((P>>14)&1)<<4
  else:
   g()
   if not sw:
    if z(0):B=1;return 0
   fp=N(D^Q,L);fm=N(D,L^Q)
   for b in R(25,30):i=b-15;dn=(P>>i)&1;A=((bu^P)>>i)&1;f2=((bv^P)>>i)&1;g(3);fl=0 if(not A and not f2)else(x if(A and f2)else(fp if A else fm));e0[b]=(fl^Q)if dn else fl
   for b in R(5):c[b]=X(X(e0[b+6],e0[b+11]),e0[b+25])
  f=((FC+cw+1+(J(m,d,i_)&7)+(H(ec,e,j_)&7)+((~m)&7))&31)^w^ke;bx=X(G[3],c[3]);s3=X(bx,h[3]^Q);cu=O(N(G[3],c[3]),N(bx,h[3]^Q));a4=X(X(G[4],c[4]),X(h[4]^Q,cu));g(3)
  def l(v):nonlocal s3,a4;a4=X(a4,N(s3,v));s3=X(s3,v)
  def bl(d5):t2=X(X(G[2],c[2]),d5);k2=N(G[2],c[2])if((f>>2)&1)==0 else O(G[2],c[2]);l(k2);return t2 if((f>>2)&1)==0 else(t2^Q)
  if(f&1)==0:
   c6=X(G[0],c[0]);t1=X(X(G[1],c[1]),G[0])
   if((f>>1)&1)==0:s=t1;c2=O(G[1],c[1])
   else:s=t1^Q;n=N(G[1],c[1]);c2=n^Q;l(n)
   q=bl(c2)
  else:
   c6=X(G[0],c[0])^Q;n=X(G[1],c[1])
   if((f>>1)&1)==0:
    s=n^Q;c9=X(G[2],c[2])
    if((f>>2)&1)==0:q=c9^Q;l(G[2])
    else:q=c9;f=(f+8)&31
   else:s=n;l(G[1]);q=bl(G[1]^Q)
  cx=N(N(c6^Q,s^Q),q)
  for i,r,v0,v1 in((3,8,h[3],e0[3]),(4,16,h[4],e0[4])):
   db=(d>>i)&1;ib=(i_>>i)&1;C[0]+=1;g(2)
   if db==ib:
    if db:f=(f+r)&31
   elif r==8:l(v0)
   else:a4=X(a4,v0)
   y=(e>>i)&1;J_=(j_>>i)&1;C[0]+=1;g(2)
   if y==J_:
    if y:f=(f+r)&31
   else:
    vv=v1 if y else(v1^Q)
    if r==8:l(vv)
    else:a4=X(a4,vv)
  g(2)
  if((f>>3)&1)==0:c7=s3
  else:c7=s3^Q;f^=16
  if(f>>4)&1:a4^=Q
  return N(cx,N(c7^Q,a4))
 def cm(bi,wo,Rb):
  d0=(bi<<4)-bi;o=KB+((d0<<1)-bi);C[8]+=2;ap=[ld(o+i)for i in R(11)];an=[ld(o+11+i)for i in R(11)];d1=ld(o+22);N5=[ld(o+23+i)for i in R(5)];d2=ld(o+28);C[8]+=29;y,d8=aa(ap,wo);ws=(wo&Z7)+(Rb&Z7);d3=(ws>>11)&1;C[8]+=1;S,cS=aa(an,ws&Z7);N1,N2,N3,N7,N9=N5;P=X(N2,N3)^Q;N4=N(P,N1)^Q;N0=N(N9^Q,N(N7,P)^Q);nk=(Q,N1,N2,N3,N4,P,Q,N7,0,N9,N0);by=Rb&1;g();I=Q if by else 0;e=1 if by else 0
  for b in R(1,11):
   h=(Rb>>b)&1;g()
   if b==6:
    if e==0:g();e=h;I=Q if h else 0
    elif e==1:g();I=Q
    else:
     g(2)
     if h:e=1;I=Q
   elif b==8:
    if e==0:I=0
    elif e==1:g(2);e=h;I=Q if h else 0
    else:
     g(2)
     if not h:e=0;I=0
   else:
    x=nk[b]
    if e==0:
     g()
     if h:I=x;e=2
    elif e==1:
     g(2)
     if not h:I=x;e=2
    else:g(2);I=O(x,I)if h else N(x,I)
  r=I;V=X(X(cS,d1),X(d8,r));g()
  if d3:V^=Q
  u=S+y+[V];C[21]+=71
  for a_,b_ in T.pg:u.append(u[a_]^u[b_])
  da,de,dg,dh,c8,P8,P2,j5,j6,j7,P4,q5,q6,v2,v3,v6,v7,q7,q8,v4,v8,q9,v1,q2=(u[o_]for o_ in T.po);v=[];w=[];bz=[];C[15]+=4;C[10]+=4;C[11]+=2
  for ti in R(2):d=((Rb>>11)+HN[ti])&Z2;r1=(d+1)&Z2;d_=d^r1;bz.append((d_&0x7FF80)==0);v.append([(d>>j)&1 for j in R(19)]);w.append([(d_>>j)&1 for j in R(19)])
  d4=(v[0][7:]==v[1][7:])and(w[0][7:]==w[1][7:]);Z();c3=[None,None];c4=[[0,0],[0,0]]
  for ti in R(2):
   d=v[ti];k=w[ti];hc=bz[ti];g()
   def l(a,j):return xu(a,d[j],k[j],hc,r)
   def f(a,j,c):return mu(a,d[j],k[j],c,hc,r)
   def p(a,j,c):return mr(a,d[j],k[j],c,r)
   def ar(a,j):return xr(a,d[j],k[j],r)
   def b7(a,j):return cj(a,d[0],k[0],d[j],k[j],r,hc)
   for E in R(2):
    if ti==1 and d4:q,z,A,B,D,s,t,ba,o2,u9,u0,u1=c3[E]
    else:
     q=l(P8,7)
     if E:q^=Q
     z=f(da,7,q);A=f(de,8,z);B=f(dg,9,A);D=f(dh,10,B);u9=l(z,8);u0=l(A,9);u1=l(B,10);h2=b7(X(P2,D),11)^Q;s=X(j5,u9);t=X(j6,u0);ba=X(j7,u1);o2=N(d2,h2)
     if ti==0:c3[E]=(q,z,A,B,D,s,t,ba,o2,u9,u0,u1)
    f5=-1;g(2)
    if not k[3]:
     if d[3]==E:f5=E;L=Q if E else 0
     else:L=X(P4,u1)^Q
    else:
     G=X(X(P4,u1),r)
     if E==0:L=N(G^Q,r^Q)if d[3]else N(G,r)
     else:L=O(G,r^Q)if d[3]else O(G^Q,r)
    f6=-1;k5=-1;g()
    if f5>=0:
     g()
     if not k[4]:
      k5=(1-d[4])if E else d[4];g()
      if d[4]==E:m=Q if E else 0;f6=E
      else:m=s
     else:m=p(s,4,L)
    else:m=p(s,4,L)
    g()
    if f6>=0:
     g()
     if not k[5]:g();M=(Q if E else 0)if d[5]==E else t
     else:M=p(t,5,m)
    else:M=p(t,5,m)
    do=p(ba,6,M);ok=N(o2,X(do,q)^Q);g()
    if k5>=0:
     g()
     if k5:n=u9^Q;bb=v6^Q;d7=q7^Q;d9=q9^Q
     else:n=u9;bb=v6;d7=q7;d9=q9
    else:u5=ar(L,4);n=X(u5,u9);bb=X(v6,u5);d7=X(q7,u5);d9=X(q9,u5)
    u6=ar(m,5);u7=ar(M,6);g6=X(u6,u0);g7=X(u7,u1);b8=l(X(X(q5,n),u7),14)
    if E:b8^=Q
    ca=f((c8^Q)if E else c8,14,b8);h6=b7(X(X(X(q6,g6),u9),ca),15)
    if E:h6^=Q
    ok=N(ok,h6^Q);j3=f(X(v2,n),11,D);j4=f(X(v3,g6),12,j3);u3=l(j3,12);u4=l(j4,13);cb=f(bb,15,ca);ok=N(ok,l(X(X(X(X(d7,g7),u0),u3),cb),16)^Q);j8=f(X(v7,u6),16,cb);h8=l(X(X(X(X(q8,u6),u1),u4),j8),17)
    if E:h8^=Q
    ok=N(ok,h8^Q);ok=N(ok,X(f(X(v4,g7),13,j4),b8)^Q);ds=b7(d9,18)
    if E:ds^=Q
    ok=N(ok,X(f(X(v8,u7),17,j8),ds)^Q);c4[ti][E]=N(ok,X(p(X(v1,n),0,V),ar(X(X(q2,n),u3),1))^Q)
  return c4
 def sy(al,wo,Rt,E):
  C[8]+=2;C[0]+=180
  def e(a,b,c):return(a&b)|((a^b)&c)
  f=(al+wo)&Z7;sl=f+(Rt&Z7);S=[(sl>>i)&1 for i in R(11)];y=[(f>>i)&1 for i in R(11)]+[0]*21;d=[(Rt>>i)&1 for i in R(30)];c=[0]*31;c[11]=(sl>>11)&1;y[14]=E;y[25]=S[7]^E^y[10]
  for j in R(4):y[18+j]=S[j]^y[3+j]^y[7+j]
  c[18]=d[18]^S[0]^S[3]^S[7]^E^y[3]^y[4]^y[6]^y[7]
  for j in R(18,22):c[j+1]=e(y[j],d[j],c[j])
  for j in R(3):y[15+j]=d[19+j]^S[1+j]^S[4+j]^S[8+j]^c[19+j]^y[4+j]^y[5+j]^y[7+j]^y[8+j]
  c[14]=d[14]^d[21]^S[10]^S[6]^c[21]^E^y[0]^y[7]^y[9]
  for j in R(14,17):c[j+1]=e(y[j],d[j],c[j])
  u5,u6,u7,u9,u0,u1=d[15]^c[15],d[16]^c[16],d[17]^c[17],d[19]^c[19],d[20]^c[20],d[21]^c[21];y[26]=u5^S[0]^S[4]^S[8]^y[1]^y[3];y[27]=u6^S[1]^S[5]^S[9]^y[2]^y[4];y[28]=u7^S[10]^S[2]^S[6]^y[3]^y[5];y[22]=y[26]^u9^S[1]^y[4]^y[5]^y[8];y[23]=y[27]^u0^S[2]^y[5]^y[6]^y[9];y[24]=y[28]^u1^S[3]^y[10]^y[6]^y[7]
  for j in R(3):y[11+j]=y[22+j]^S[4+j]^y[7+j]
  y[29]=d[11]^u5^u9^S[1]^S[8]^c[11]^E^y[1]^y[4]^y[5]^y[8];c[23]=e(y[22],d[22],c[22]);c[24]=e(y[23],d[23],c[23]);u3=d[23]^c[23];u4=d[24]^c[24];y[30]=y[26]^y[27]^u0^u3^S[2]^y[5]^y[6];y[31]=y[27]^y[28]^u1^u4^S[3]^y[6]^y[7];yf=sum(y[i]<<i for i in R(32));C[10]+=2;C[15]+=1;Z();return(yf,1)if(((s0(yf)-yf)&Z0)==Rt)else(0,0)
 C[20]+=15+1;C[19]+=15+1;C[22]+=15+3;B=0
 for ci in R(wc_):
  if B:break
  g();C[15]+=1;C[13]+=1;b0=[ci&F,wi&F,(wi>>32)&F,0x39DC4004,rh[0],rh[1],rh[2],rh[3],(wi>>64)&F]+[0]*7;cv=c39(IV,b0);C[23]+=1;d,i_,o,p,e,j_,k,q=cv;f=(S0(d)+J(d,i_,o))&F;eb=(p-f)&F;n_=(-f-q-S1(e)-H(e,j_,k)-K[0])&F;b_=(k+K[1])&F;cw=((G6-W2_-TC-n_)+b_)&F;c5=(b_-cw)&F;ag=(TC-c5)&F;C[10]+=11;C[15]+=13;dc=0
  for aq in R(8):
   if dc|B:break
   g();C[8]+=1;C[7]+=1;hm=cl(cv,aq,cw,eb,ag)
   if B:break
   for lb in R(8):
    if dc|B:break
    W3=(hm>>(lb*32))&F;Z()
    while W3:
     dp,W3=a6(W3)
     if z(1):B=1;break
     ln=(lb<<5)|dp;A=0x7FFC0E07|((ln&63)<<3)|(((ln>>6)&3)<<13)|(aq<<15);h=(ag-A)&F;e0=(h+eb)&F;Fv=(cw+S0(h)+J(h,d,i_)+S1(e0)+H(e0,e,j_)-h)&F;Xv=(Fv+FC)&F;C[10]+=11;C[15]+=8;Gm=(Xv-0x8D15B4)&F;dm=(Gm>>5)&Z1;cc=(Gm>>26)&15;C[15]+=1;C[13]+=1;g();a9=0
     if dm>=67:
      w1=dm>>8;bc=dm&255;w2=b2(dm,cc);w3=b3(dm,cc);C[8]+=4;bm=b4(w1,w2,w3);C[4]+=1;g()
      if bc>=67:
       C[1]+=565
       for c in R(16):
        if(bm>>(bc-CO[c]))&1:a9|=1<<c
      else:
       if z(2):B=1;break
       P1=(w1-1)&0x1FFF;du=(w2-1)&Z6;P3=(w3-1)&Z7;C[8]+=5;dv=b4(P1,du,P3);C[1]+=376
       for c in R(16):
        pc=bc-CO[c]
        if((bm>>pc)&1 if pc>=0 else(dv>>(pc+256))&1):a9|=1<<c
     else:
      if z(3):B=1;break
      for c in R(16):
       Gc=(Xv-CS_[c])&F;d6=(Gc>>5)&Z1;h4=(Gc>>26)&15;C[15]+=1;C[8]+=4;bm=b4(d6>>8,b2(d6,h4),b3(d6,h4));C[1]+=255
       if(bm>>(d6&255))&1:a9|=1<<c
     Z()
     while a9:
      c,a9=a6(a9)
      if z(4):B=1;break
      Gc=(Xv-CS_[c])&F;d6=(Gc>>5)&Z1;H4=(Gc>>26)&15;G3=Gc&Z0;bk=d6&Z5;t5=u5_(d6,H4);C[0]+=38;C[15]+=1;C[2]+=2;C[3]+=3;C[4]+=1;C[5]+=1;C[8]+=2;uw=ld(UB+bk);dq=ld(TB+1+t5);V=N(X(uw,dq),Tm);V=O(V,V>>1);V=O(V,V>>2);V=O(V,V>>4);dt=N(V^Q,cn);av=0
      for s in R(25):
       if(dt>>(5+10*s))&1:av|=1<<s
      Z()
      while av:
       sl,av=a6(av)
       if z(5):B=1;break
       C[17]+=1;C[16]+=1;C[9]+=1;C[6]+=1;C[5]+=1;u5=(uw>>(sl*10))&31;u=rec_u5_bp(T,G3,u5);C[0]+=215;Gu=(s0(u)-u)&F;C[10]+=2;C[15]+=1;Z()
       if(Gu&Z0)!=G3:Z();continue
       fc=(Xv-Gu)&F;cd=fc>>30;C[15]+=1;C[0]+=1;g()
       if((cd^(cd>>1))&1)!=0:Z();continue
       if z(6):B=1;break
       a1=(Fv+h+u+c5)&F;dx=(h-S0(d)-J(d,i_,o))&F;dy=(p+dx)&F;dz=(a1-S0(h)-J(h,d,i_))&F;ce=(o+dz)&F;wo=(-S0(a1)-J(a1,h,d)-j_-S1(ce)-H(ce,dy,e)-K[2])&F;Rc=(W17-u-wo)&F;Rb=(Rc-ay)&Z0;bd=((Rb>>11)+HN[0])&Z2;e1=9 if((bd&0x78)==0x78 or(bd&0x7F)==0x77)else(8 if(bd&7)==7 else 7);C[0]+=21;C[10]+=24;C[15]+=20;C[11]+=3;g(3);e2=T.s_[c];e3=T.b_[c]
       for e4 in R(e3):
        if dc|B:break
        if z(e1):B=1;break
        bi=e2+e4;C[8]+=1;C[7]+=1;g();om=cm(bi,wo,Rb)
        for ti in R(2):
         if dc|B:break
         for E in R(2):
          if dc|B:break
          cf=om[ti][E];C[10]+=7;Z()
          if cf==0:continue
          for lm in R(8):
           if dc|B:break
           mw=(cf>>(lm*32))&F;Z()
           while mw:
            bp,mw=a6(mw)
            if z(10):B=1;break
            l2=(lm<<5)|bp;C[8]+=1;aw=ld(AB+bi*16+(l2>>4));C[18]+=1;C[17]+=1;C[12]+=1;C[6]+=1;cg=(aw>>((l2&15)*16))&Z4;al=cg&Z7;kx=cg>>11;Rt=(Rb+((HN[ti]<<11)|T.n_[kx]))&Z0;C[0]+=68;C[15]+=1;yf,ed=sy(al,wo,Rt,E)
            if not ed:Z();continue
            if z(11):B=1;break
            e5=((s0(yf)-yf)-Rc)&F;K_=(-e5-ay)&F;e6=K_>>30;a2=(yf-wo)&F;e7=(K_-a2)&F;C[15]+=6;C[10]+=4;Z()
            if not F0(e7):Z();continue
            if z(12):B=1;break
            mi=ti*96+kx*4+e6;e8=ld(U+(mi>>4));C[18]+=1;C[17]+=1;C[12]+=1;C[6]+=1;mp=(e8>>((mi&15)*16))&Z4;be=mp>>9;ch=A3B+(mp&511);e9=ld(ch);ea=ld(ch+1)if be>8 else 0;C[8]+=4;g()
            if be>8:C[8]+=1
            for ai in R(be):
             g();a3=((e9 if ai<8 else ea)>>((ai&7)*32))&F;ax=(a3+KC1)&F;ee=(KCA-J(TA[1],TA[0],a3))&F;bf=(a2+ee)&F;C[15]+=4;C[10]+=11;C[11]+=2;g(2)
             if((bf^ax)&(1<<30))!=0 or((J(TA[0],a3,a2)-H(TE[0],ax,bf))&F)!=fc:continue
             if z(13):B=1;break
             E9=(a1+(TA[1]-S0(TA[0])-J(TA[0],a3,a2)))&F;E8=(h+(TA[0]-S0(a3)-J(a3,a2,a1)))&F;w8=((TE[0]-TA[0])-E8-S1(ax)-H(ax,bf,E9)-K[8])&F;C[15]+=13;C[10]+=19;Z()
             if not F8(w8):continue
             if z(14):B=1;break
             C[15]+=420;C[10]+=596;C[11]+=35;C[0]+=14;g(28);C[23]+=2;bg,M0=vg(cv,h,a1,a2,a3)
             if bg==1:m.gt1+=1
             elif bg==2:m.gt2+=1
             else:m.vf+=1
             if bg and _ic39(cv,M0):m.cf=1
             dc=1;break
            if dc|B:break
            Z()
       if dc|B:break
       Z()
      if dc|B:break
      Z()
     if dc|B:break
     Z()
  if not B:
   g()
   if not m.ok:m.ca+=1;B=1
 C[20]+=15;C[0]+=128;C[6]+=128;C[7]+=128;C[8]+=128;C[21]+=128;g(20);return m
def _rlv(l=16,m=16,f=0):
 g,h,e=[],[],[]
 for d in R(32):
  a=1 if d<16 else 2
  if(a==1 and _N(g)>=l)or(a==2 and _N(h)>=m):continue
  k,p,q,r,s=_uf("<H4I",_L_,d*18);b=k//24576;n=k-b*24576;rh=dw(b);j=[n,b,0,0x39DC4004,rh[0],rh[1],rh[2],rh[3]]+[0]*8;o=c39(IV,j);i,c=vg(o,p,q,r,s);assert i==a;(g if a==1 else h).append((c[8],c[9],c[10],c[11]))
  if f:e.append((a,j,c,[(c[z]+_D[z])&F for z in R(16)]))
 return g,h,e
def _am(D,e):
 c=e^D
 if c&1:return -1,0
 m=0;v=0
 for b in R(31):
  a=(D>>b)&1;f=(c>>b)&1;d=(c>>(b+1))&1
  if a==f:
   if d!=a:return -1,0
  else:
   m|=1<<b
   if d:v|=1<<b
 return m,v
def _s7c(ss_,P,ao,bj,ap,aq,a3,a6):
 f=F;K_=K;n=s0;C=s1;G=S0;I=S1;mx=[(MP[i]-_D[i])&f for i in R(16)];ba,be=R1(CP,mx);ca,ce=R1(CP,MP);ba+=[0]*4;be+=[0]*4;ca+=[0]*4;ce+=[0]*4;M8=0xCC19E60C;M9=0xF9983C0F
 def an(mm,Q,M):
  o=[];s=0
  while 1:
   if((n((s+Q)&f)-n(s))&f)==M:o.append(s)
   s=(s-mm)&mm
   if s==0:return o
 p8=an(M8,D8,T8);p9=an(M9,D9,T9);bk=_N(p8);bl=_N(p9);bm=(~M8)&f;bn=(~M9)&f
 def wd(b,u):w,W=b[4],b[5];return((C(W[u-2])-C(w[u-2]))+(W[u-7]-w[u-7])+_D[u-16]+(n(W[u-15])-n(w[u-15])))&f
 def r0(b,i,a,e,A,E,d):sa,se,sA,sE=b[0],b[1],b[2],b[3];x=(sa[i-4]+se[i-4]+I(e)+H(e,se[i-2],se[i-3]))&f;p=(-sa[i-4]+G(a)+J(a,sa[i-2],sa[i-3]))&f;y=(sA[i-4]+sE[i-4]+I(E)+H(E,sE[i-2],sE[i-3]))&f;r=(-sA[i-4]+G(A)+J(A,sA[i-2],sA[i-3]))&f;return p,x,(y-x+d)&f,r
 def c2(b,t):i=t+4;Q=wd(b,t);p,x,c,r=r0(b,i,b[0][i-1],b[1][i-1],b[2][i-1],b[3][i-1],Q);return p,(x+K_[t])&f,c,(c+r-p)&f,Q,r
 def s2(b,t,x):p,rx,c,_,Q,r=c2(b,t);i=t+4;b[1][i]=x;w=(x-rx)&f;b[4][t]=w;b[0][i]=(x+p)&f;E=(x+c)&f;b[3][i]=E;b[5][t]=(w+Q)&f;b[2][i]=(E+r)&f
 def dk(cm,cv,cd,D):
  rm,rv=_am(D,cd)
  if rm<0:return 0
  return((rv^cv)&rm&cm)==0
 def bh(b,w8,S,h,l):
  x=_L(b[4]);x[8]=w8;x[9]=S;x[10]=h;x[11]=l
  for t in R(23,15,-1):x[t-16]=(x[t]-C(x[t-2])-x[t-7]-n(x[t-15]))&f
  A=[0]*20;E=[0]*20
  for j in R(16,20):A[j]=b[0][j];E[j]=b[1][j]
  for r in R(15,-1,-1):t=(A[r+4]-G(A[r+3])-J(A[r+3],A[r+2],A[r+1]))&f;A[r]=(E[r+4]-t)&f;E[r]=(t-I(E[r+3])-H(E[r+3],E[r+2],E[r+1])-K_[r]-x[r])&f
  cv=[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]];return _ic39(cv,x[:16])
 ae=[_L(ba)+[0]*4,_L(be)+[0]*4,_L(ca)+[0]*4,_L(ce)+[0]*4,_L(mx)+[0]*8,[(mx[i]+_D[i])&f for i in R(16)]+[0]*8];s2(ae,16,0x9776869E);s2(ae,17,0x771ADF7E);bo=(256,1536,1536,32,128,8);ar={f"mode{m}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m in ao};at,cg,ch=K_[24],K_[25],K_[26]
 for si,sp in _E(_P):
  sg,sn,so,b4,b5=sp;H1=0x7FFFFFFF;HC=0xC0000000;au=sg&H1;P8=((HC^sg)>>1)&au;aw=sn&H1;bq=((0xFCFF0000^sn)>>1)&aw;ax=so&H1;P2=((HC^so)>>1)&ax
  def bp(b,i):return b[2][i-1],b[2][i-2],b[0][i-1],b[0][i-2],b[3][i-1],b[3][i-2],b[1][i-1],b[1][i-2]
  CC=((au,P8,sg),)+((0,0,0),)*5;EC=((0x80839D01,0x00020000,0),(0x00080020,0x00080000,0x00080020),(aw,bq,sn),(0,0,0),(ax,P2,so),(b4,b5,0));a7=(sg==0x40000000);rg=_RR(f"{ss_}|c{si}");br=rg.getrandbits;N=[[_L(r)for r in ae]for _ in R(P)];ay=0.0;az=0
  for t in R(18,24):
   ns=bo[t-18];L=[];af=0.0;nx=(t<23);Em,aj,ed=EC[t-18];bs,bt,Cd=CC[t-18];i=t+4;bu,bv,bw=CC[t-17]if nx else(0,0,0);bx,by,bz=EC[t-17]if nx else(0,0,0)
   for pi,b in _E(N):
    g,_,Q,z,B,_=c2(b,t)
    if t>18 and(B or z or(t<22 and((b[5][t-5]-b[4][t-5]+_D[t-14]+n(b[5][t-13])-n(b[4][t-13]))&f))):continue
    dm,dv=_am(Q,ed)
    if dm<0 or((dv^aj)&dm&Em)!=0:continue
    if t==18:c7,bg=b[1][21],b[0][21];fm=Em|0x80020|dm;fv=aj|(c7&0x80020)|dv;pm,pv=_am(z,Cd);am=0x5010400|((1<<30)if a7 else 0);av=(bg&(0x5010000|((1<<30)if a7 else 0)))|(((bg>>21)&1)<<10);c3=bs|pm|am;c4=bt|pv|av
    else:fm=Em|dm;fv=aj|dv
    mf=(~fm)&f;wt=2.0**(-fm.bit_count());ak=wd(b,t+1)if nx else 0
    if t>18 and nx and ak:continue
    CD=(b[2][i-3]+b[3][i-3]-b[0][i-3]-b[1][i-3]+ak)&f if nx else 0;CN=(b[0][i-3]-b[2][i-3])&f if nx else 0;bc,bd,a1,ab,c5,bf,e1,ad=bp(b,i);mE=c5^bf;me=e1^ad;mA=bc&bd;xA=bc^bd;ma=a1&ab;xa=a1^ab
    for _ in R(ns):
     u=(br(32)&mf)|fv
     if nx:
      p=(u+g)&f
      if t==18 and((p&c3)!=c4 or(((p>>7)^(p>>19))&1)!=1 or(((p>>9)^(p>>18))&1)!=1):continue
      v=(u+Q)&f;q=(p+z)&f;du=(CD+I(v)+(bf^(v&mE))-I(u)-(ad^(u&me)))&f
      if((du+(G(q)-G(p)if t==18 else 0)+(mA|(q&xA))-(ma|(p&xa))+CN)&f)!=0:continue
      p1,_,c1,r1=r0(b,t+5,p,u,q,v,ak)
      if not dk(bu,bv,bw,(c1+r1-p1)&f)or not dk(bx,by,bz,c1):continue
     L.append((pi,u,wt));af+=wt
   if not L:az=1;break
   ay+=math.log2(af/(P*ns));ag=[]
   if nx:
    a9=af/P;u0=rg.random()*a9;b6=0.0;j=0
    for k in R(P):
     c6=u0+k*a9
     while b6+L[j][2]<c6 and j+1<_N(L):b6+=L[j][2];j+=1
     pi,u,_=L[j];ns_=[_L(r)for r in N[pi]];s2(ns_,t,u);ag.append(ns_)
   else:
    for pi,u,_ in L:ns_=[_L(r)for r in N[pi]];s2(ns_,t,u);ag.append(ns_)
   N=ag
  if az:continue
  for mode in ao:
   a8=_RR(f"{ss_}|c{si}|m{mode}");T=a8.getrandbits;V=a8.randrange;X=ar[f"mode{mode}"];X["alive"]+=1;ah=0;mt=_N(ap)if mode==1 else(_N(aq)if mode==5 else(32 if mode<4 else 48));nc=_N(N)
   for pi in R(nc):
    b=N[pi];t4,O=b[4],b[5];a0,b0,c0,d0=b[0][27],b[0][26],b[0][25],b[0][24];e0,f0,g0,h0=b[1][27],b[1][26],b[1][25],b[1][24];a1,b1,c1,d1=b[2][27],b[2][26],b[2][25],b[2][24];e1,f1,g1,h1=b[3][27],b[3][26],b[3][25],b[3][24];k0=(C(t4[22])+t4[17])&f;b7=(C(O[22])+O[17])&f;k5=(C(t4[23])+t4[18])&f;b8=(C(O[23])+O[18])&f;n0,n1=t4[19],O[19];b9=(h0+I(e0)+H(e0,f0,g0)+at)&f;bb=(h1+I(e1)+H(e1,f1,g1)+at)&f;q0=(G(a0)+J(a0,b0,c0))&f;q1=(G(a1)+J(a1,b1,c1))&f
    if((bb+b7+q1+T9+D8-b9-k0-q0)&f)!=0:continue
    for aa in R(mt):
     if mode==1:w8,S,h,l=ap[aa]
     elif mode==5:w8,S,h,l=aq[aa]
     else:
      w8=p8[V(bk)]|(T(32)&bm)
      if mode==3:h,l=mx[10],mx[11]
      elif mode<4:h,l=a3[V(_N(a3))]
      else:h,l=a6[V(_N(a6))]
      if mode in(2,6):
       ai=T(11);A=0x7FFC0E07|((ai&63)<<3)|((ai>>6)<<13);B,_,fB,_=bj;cf=T(19)
       for bi in R(19):
        if(cf>>bi)&1:B^=fB[bi]
       S=(A-B)&f
      else:S=p9[V(bl)]|(T(32)&bn)
     c8,x4,c9,x5,cb,x6,cc,a4,a5,e4,e5,z0=f26(a0,b0,c0,d0,e0,f0,g0,a1,b1,c1,d1,e1,f1,g1,k0,b7,k5,b8,n0,n1,b9,bb,q0,q1,w8,S,h,l)
     if not c8:continue
     Z=t4+[x4,x5,x6]+[0]*12;lw=O+[c9,cb,cc]+[0]*12;Z[8],Z[9],Z[10],Z[11]=w8,S,h,l;lw[8],lw[9],lw[10],lw[11]=(w8+D8)&f,(S+D9)&f,(h+D10)&f,(l+D11)&f;a2=[(z0+G(a5)+J(a5,a4,a0))&f,a5,a4,a0,(b0+z0)&f,e5,e4,e0];al=_L(a2)
     for M in R(27,39):w0=(C(Z[M-2])+Z[M-7]+n(Z[M-15])+Z[M-16])&f;w1=(C(lw[M-2])+lw[M-7]+n(lw[M-15])+lw[M-16])&f;Z[M]=w0;lw[M]=w1;kt=K_[M];a2=ST(a2,kt,w0);al=ST(al,kt,w1)
     if a2==al:
      ah+=1
      if not bh(b,w8,S,h,l):X["vf"]+=1
   X["hits"]+=ah;X["p"]+=(ah/(nc*mt))*(2.0**ay)
 return ar
H0p=1<<75;A0p=1<<78;ABp=1<<50;A8p=1<<24;A4p=1<<40;ALp=1<<55;A3p=1<<37;H4p=55000000;AP4=12000000000000;ASp=1000000;AOp=1024
def rd(M,a):return M[a if 0<=a<32224 else 0]
def wr(M,b,a):
 if 0<=b<32224:M[b]=a&W
def _r(m,b,i,s,k):return(rd(m,b+(i>>(8-s)))>>((i&((1<<(8-s))-1))<<s))&k
def _w(m,b,i,v,s,k):a=b+(i>>(8-s));c=(i&((1<<(8-s))-1))<<s;wr(m,a,(rd(m,a)&~(k<<c))|((v&k)<<c))
def r3(m,b,i):return _r(m,b,i,5,F)
def w3(m,b,i,v):_w(m,b,i,v,5,F)
def r6(m,b,i):return _r(m,b,i,6,(1<<64)-1)
def w6(m,b,i,v):_w(m,b,i,v,6,(1<<64)-1)
def r8(m,b,i):return _r(m,b,i,7,(1<<128)-1)
def w8(m,b,i,v):_w(m,b,i,v,7,(1<<128)-1)
def _comp39_sram(M,j,l,k,m):
 for i in R(16):w3(M,k,i,r3(M,l,i))
 for i in R(16,39):w3(M,k,i,(r3(M,k,i-16)+s0(r3(M,k,i-15))+r3(M,k,i-7)+s1(r3(M,k,i-2)))&F)
 a,b,c,d,e,f,g,h=r3(M,j,0),r3(M,j,1),r3(M,j,2),r3(M,j,3),r3(M,j,4),r3(M,j,5),r3(M,j,6),r3(M,j,7)
 for r in R(39):n=(h+S1(e)+H(e,f,g)+K[r]+r3(M,k,r))&F;o=(S0(a)+J(a,b,c))&F;h,g,f,e,d,c,b,a=g,f,e,(d+n)&F,c,b,a,(n+o)&F
 wr(M,m,((a+r3(M,j,0))&F)|(((b+r3(M,j,1))&F)<<32)|(((c+r3(M,j,2))&F)<<64)|(((d+r3(M,j,3))&F)<<96)|(((e+r3(M,j,4))&F)<<128)|(((f+r3(M,j,5))&F)<<160)|(((g+r3(M,j,6))&F)<<192)|(((h+r3(M,j,7))&F)<<224))
def _bwd_sram(M,d,e,f,b,a,c,g):
 for i in R(4):w3(M,b,c+i,r3(M,d,i));w3(M,a,c+i,r3(M,e,i))
 r=c+3
 while r>=4:q=r3(M,b,r-1);x=(r3(M,a,r)-r3(M,b,r)+S0(q)+J(q,r3(M,b,r-2),r3(M,b,r-3)))&F;w3(M,b,r-4,x);y=r3(M,a,r-1);w3(M,a,r-4,(r3(M,a,r)-x-S1(y)-H(y,r3(M,a,r-2),r3(M,a,r-3))-K[r-4+g]-r3(M,f,r-4))&F);r-=1
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_C0L=(256,1536,1536,32,128,16)
def cz2(x):
 r=0
 while x>>32:r+=32;x>>=32
 return r+cz(x)
def m32(x):
 r=0
 for s in(16,8,4,2,1):
  if x>>s:r+=s;x>>=s
 return r
def mh(m):return(lambda w:rd(m,w)),(lambda a,v:wr(m,a,v)),(lambda b,i:r3(m,b,i)),(lambda b,i,v:w3(m,b,i,v)),(lambda b,i:r6(m,b,i)),(lambda b,i,v:w6(m,b,i,v))
def r0s(M,c,a,e,A,E,d):g=lambda b,i:r3(M,b,i);f=g(0,c-4);j=g(2,c-4);h=g(4,c-4);k=g(6,c-4);x=(f+j+S1(e)+H(e,g(2,c-2),g(2,c-3)))&F;y=(h+k+S1(E)+H(E,g(6,c-2),g(6,c-3)))&F;return(-f+S0(a)+J(a,g(0,c-2),g(0,c-3)))&F,x,(y-x+d)&F,(-h+S0(A)+J(A,g(4,c-2),g(4,c-3)))&F
def wds(M,u):g=lambda b,i:r3(M,b,i);return((s1(g(12,u-2))-s1(g(8,u-2)))+(g(12,u-7)-g(8,u-7))+_D[u-16]+(s0(g(12,u-15))-s0(g(8,u-15))))&F
def c2s(M,t):g=lambda b,i:r3(M,b,i);a=t-12;d=wds(M,t);p,x,c,r=r0s(M,a,g(0,a-1),g(2,a-1),g(4,a-1),g(6,a-1),d);return p,(x+K[t])&F,c,(c+r-p)&F,d,r
def s2s(M,t,x):q=lambda b,i,v:w3(M,b,i,v);p,d,c,_,e,r=c2s(M,t);a=t-12;q(2,a,x);w=(x-d)&F;q(8,t,w);q(0,a,(x+p)&F);E=(x+c)&F;q(6,a,E);q(12,t,(w+e)&F);q(4,a,(E+r)&F)
def b10():b2=((TE[0]-TA[0])+S0(TA[3])+J(TA[3],TA[2],TA[1]))&F;b3=((TE[1]-TA[1])+S0(b2)+J(b2,TA[3],TA[2]))&F;a=((TE[2]-TA[2])+S0(b3)+J(b3,b2,TA[3]))&F;b=((TE[3]-TA[3])+S0(a)+J(a,b3,b2))&F;return(b-S0(a)-J(a,b3,b2)-S1(TE[2])-H(TE[2],TE[1],TE[0])-K[11])&F,(a-S0(b3)-J(b3,b2,TA[3]))&F
def f26(z,A,B,C,s,t,D,E,G,I,L,u,v,M,N,n,O,f,P,Q,o,p,S,T,w8,l,a,g):
 q=(N+s0(l)+w8)&F;c=(n+s0((l+D9)&F)+((w8+D8)&F))&F;b=(o+q)&F;h=(p+c)&F;e=(b+S)&F
 if e!=((h+T)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 m=(C+b)&F;d=(L+h)&F;w=(O+s0(a)+l)&F;i=(f+s0((a+D10)&F)+((l+D9)&F))&F;b=(D+S1(m)+H(m,s,t)+K[25]+w)&F;h=(M+S1(d)+H(d,u,v)+K[25]+i)&F;x=(b+S0(e)+J(e,z,A))&F
 if x!=((h+S0(e)+J(e,E,G))&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 r=(B+b)&F;j=(I+h)&F;y=(s1(q)+P+s0(g)+a)&F;k=(s1(c)+Q+s0((g+D11)&F)+((a+D10)&F))&F;b=(t+S1(r)+H(r,m,s)+K[26]+y)&F
 if b!=((v+S1(j)+H(j,d,u)+K[26]+k)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 return 1,q,c,w,i,y,k,e,x,m,r,b
def stage0a_sram(M,oc,ntry=1<<50,Hc=H0p,ac=A0p):
 b=0;a=0;k=oc.getrandbits;_,_,g,q,_,_=mh(M)
 def e(s):
  nonlocal a
  if a+s>ac:return 1
  a+=s;return 0
 if e(512):return 0,b,a
 P,Q=b10()
 for fi in R(2):
  j=0
  while j<16:
   if e(512):return 0,b,a
   w=k(32)
   if(F8(w)if fi==0 else F9(w)):q(36+(fi<<1),j,w);j+=1
 j=0
 while j<16:
  if e(512):return 0,b,a
  l=(k(32)&(R2^F))|(EB1&R2);w1=(P-l)&F
  if F1(w1):
   L=(Q-S1(TE[1])-H(TE[1],TE[0],l)-K[10])&F
   while 1:
    if e(512):return 0,b,a
    C=(k(32)&((1<<30)^F))|(l&(1<<30));w0=(L-C)&F
    if F0(w0):q(40,j,w0);q(42,j,w1);j+=1;break
 if e(2048):return 0,b,a
 for i in R(4):w=g(36+(i<<1),0);q(8,8+i,w);q(12,8+i,(w+_D[8+i])&F);q(12,12+i,(g(8,12+i)+_D[12+i])&F)
 s2s(M,16,TP[0]);s2s(M,17,TP[1]);tr=0
 while tr<ntry:
  d=0;f=1
  while d>=0:
   if f:
    if e(4096):return 0,b,a
    t=18+d;c=t-12;o=d+d+d;T=C0[o];V=C0[o+1];ed=C0[o+2];S,_,N,z,B,_=c2s(M,t);h=1
    if d>0 and(B or z or(t<22 and((g(12,t-5)-g(8,t-5)+_D[t-14]+s0(g(12,t-13))-s0(g(8,t-13)))&F))):h=0
    if h:
     O,dv=_am(N,ed)
     if O<0 or((dv^V)&O&T):h=0
    if h and d==0:
     pm,pv=_am(z,1<<30)
     if pm<0:h=0
     else:e7=g(2,5);a7=g(0,5);fm=T|0x80020|O;fv=V|(e7&0x80020)|dv;q(30,0,0x45010400|pm);q(30,1,(1<<30)|pv|(a7&0x45010000)|(((a7>>21)&1)<<10))
    elif h:fm=T|O;fv=V|dv
    if h and d<5:
     E=wds(M,t+1)
     if d>0 and E:h=0
    else:E=0
    if not h:d-=1;f=0;continue
    CD=(g(4,c-3)+g(6,c-3)-g(0,c-3)-g(2,c-3)+E)&F if d<5 else 0;CN=(g(0,c-3)-g(4,c-3))&F if d<5 else 0;q(24+d,0,_C0L[d]);q(24+d,1,(~fm)&F);q(24+d,2,fv);q(24+d,3,S);q(24+d,4,N);q(24+d,5,CD);q(24+d,6,CN);q(24+d,7,z);f=0
   if e(64):return 0,b,a
   rm=g(24+d,0)
   if rm<=0:d-=1;continue
   if e(4096):return 0,b,a
   q(24+d,0,rm-1);t=18+d;c=t-12;u=(k(32)&g(24+d,1))|g(24+d,2);S=g(24+d,3);N=g(24+d,4);n=1
   if d<5:
    p=(u+S)&F
    if d==0 and((p&g(30,0))!=g(30,1)or(((p>>7)^(p>>19))&1)!=1 or(((p>>9)^(p>>18))&1)!=1):n=0
    if n:
     v=(u+N)&F;zv=g(24+d,7);qq=(p+zv)&F;du=(g(24+d,5)+S1(v)+H(v,g(6,c-1),g(6,c-2))-S1(u)-H(u,g(2,c-1),g(2,c-2)))&F
     if((du+(S0(qq)-S0(p)if d==0 else 0)+J(qq,g(4,c-1),g(4,c-2))-J(p,g(0,c-1),g(0,c-2))+g(24+d,6))&F)!=0:n=0
     if n:
      p1,_,D,r1=r0s(M,c+1,p,u,qq,v,wds(M,19)if d==0 else 0);o1=d+d+d+3;m1,_=_am((D+r1-p1)&F,0);m2,v2=_am(D,C0[o1+2])
      if m1<0 or m2<0 or((v2^C0[o1+1])&m2&C0[o1]):n=0
   if not n:continue
   if e(1024):return 0,b,a
   s2s(M,t,u)
   if d<5:d+=1;f=1;continue
   if e(2048):return 0,b,a
   X,L,c0,d0=g(0,11),g(0,10),g(0,9),g(0,8);C,f0,g0,h0=g(2,11),g(2,10),g(2,9),g(2,8);Z,b1,D,E=g(4,11),g(4,10),g(4,9),g(4,8);l,f1,g1,h1=g(6,11),g(6,10),g(6,9),g(6,8);k0=(s1(g(8,22))+g(8,17))&F;r=(s1(g(12,22))+g(12,17))&F;k5=(s1(g(8,23))+g(8,18))&F;x=(s1(g(12,23))+g(12,18))&F;n0=g(8,19);n1=g(12,19);y=(h0+S1(C)+H(C,f0,g0)+K[24])&F;A=(h1+S1(l)+H(l,f1,g1)+K[24])&F;q0=(S0(X)+J(X,L,c0))&F;q1=(S0(Z)+J(Z,b1,D))&F
   if((A+r+q1+T9+D8-y-k0-q0)&F)!=0:continue
   for mi in R(128):
    if e(1024):return 0,b,a
    i0=k(4);w8=g(36,k(4));w9=g(38,k(4));G=g(40,i0);I=g(42,i0)
    if not f26(X,L,c0,d0,C,f0,g0,Z,b1,D,E,l,f1,g1,k0,r,k5,x,n0,n1,y,A,q0,q1,w8,w9,G,I)[0]:continue
    if b+2>Hc or e(8192):return 0,b,a
    q(8,8,w8);q(8,9,w9);q(8,10,G);q(8,11,I);m=23
    while m>=16:q(8,m-16,(g(8,m)-s1(g(8,m-2))-g(8,m-7)-s0(g(8,m-15)))&F);m-=1
    _bwd_sram(M,0,2,8,16,19,16,0)
    for i in R(4):q(Y,i,g(16,3-i));q(Y,4+i,g(19,3-i))
    for i in R(16):q(12,i,(g(8,i)+_D[i])&F)
    _comp39_sram(M,Y,8,Y+5,Y+10);_comp39_sram(M,Y,12,Y+5,Y+11);b+=2
    if rd(M,Y+10)==rd(M,Y+11):return 1,b,a
  tr+=1
 return 0,b,a
def i0s(M,B):
 u=0
 for r in R(32):
  x=B&(r6(M,0,r)>>32);x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1
  if x&1:u|=1<<r
 return u
def advice_b8b_sram(M,ac=A8p):
 a=0;_,_,g,p,G,P=mh(M)
 def e(s):
  nonlocal a
  if a+s>ac:return 1
  a+=s;return 0
 if e(2048):return 0,0,a
 for r in R(32):P(0,r,1<<(32+r))
 for c in R(32):
  if e(1024):return 0,0,a
  v=s0(1<<c)
  for r in R(32):
   if(v>>r)&1:P(0,r,G(0,r)|(1<<c))
 for h in R(32):
  if e(2048):return 0,0,a
  d=h
  while d<32 and not((G(0,d)>>h)&1):d+=1
  l=G(0,d);x=G(0,h);P(0,h,l);P(0,d,x)
  for r in R(32):
   if r!=h and((G(0,r)>>h)&1):P(0,r,G(0,r)^l)
 N=0x08841606;o=1028
 if e(1024):return 0,0,a
 y=i0s(M,o);t=0
 for b in R(32):
  if not((N>>b)&1):
   if e(1024):return 0,0,a
   E=(1<<b)|(4 if b==19 else(1024 if b==31 else(2 if b==29 else 0)));p(8,t,E);p(11,t,i0s(M,E));t+=1
 u=(o^y)&31
 for r in R(5):
  if e(1024):return 0,0,a
  m=((u>>r)&1)<<24
  for c in R(24):
   if((g(8,c)^g(11,c))>>r)&1:m|=1<<c
  p(14,r,m)
 z=0;r=0
 for c in R(24):
  if r>=5:break
  if e(512):return 0,0,a
  q=-1
  for f in R(r,5):
   if(g(14,f)>>c)&1:q=f;break
  if q>=0:
   l=g(14,q);x=g(14,r);p(14,r,l);p(14,q,x)
   for f in R(5):
    if f!=r and((g(14,f)>>c)&1):p(14,f,g(14,f)^l)
   p(15,r,c);z|=1<<c;r+=1
 A=o;B=y
 if e(640):return 0,0,a
 for k in R(5):
  n=g(15,k)
  if(g(14,k)>>24)&1:A^=g(8,n);B^=g(11,n)
 w=0
 for c in R(24):
  if not((z>>c)&1):
   if e(512):return 0,0,a
   I=g(8,c);L=g(11,c)
   for k in R(5):
    n=g(15,k)
    if(g(14,k)>>c)&1:I^=g(8,n);L^=g(11,n)
   p(16,w,I);p(19,w,L);w+=1
 for j in R(19):
  if e(1024):return 0,0,a
  C=g(16,j);D=g(19,j)
  for i in R(j):C^=g(16,i);D^=g(19,i)
  p(U+18,j,C);p(U+21,j,D)
 return A,B,a
def c1s(s,i,v,x,t,c,u,d,e):
 f=v&1;m=(v>>1)&1;b10=(v>>2)&1;g=s-1;a=0;k=0
 for j in R(6):
  if((_CC[j]>>s)&1)and _CA[j]<i<=_CB[j]:a|=((v>>(3+k))&1)<<j;k+=1
 n=(t>>i)&1;o=(c>>i)&1;p=(u>>i)&1;q=(d>>i)&1;Y=o^x^f;h=(p|x)if((TA[0]>>i)&1)else(p&x);l=q if((TE[0]>>i)&1)else Y
 if not(1^h^l^m^((e>>i)&1)):return -1
 W=n^x^b10
 for j in R(6):
  if((_CC[j]>>s)&1)and _CB[j]==i:
   b=(a>>j)&1;w=(1^b)if j<2 else(b if j==2 else((b^g)if j<5 else(1^b^g)))
   if W!=w:return -1
 if i==30 and(W!=(0 if s else 1)or(Y^q)!=0):return -1
 if i==31 and s and W!=(1 if g else 0):return -1
 r=((x&f)|((x|f)&o))|((((1^h)&l)|((1^h^l)&m))<<1)|(((x&b10)|((x|b10)&(1^n)))<<2);k=0
 for j in R(6):
  if((_CC[j]>>s)&1)and _CA[j]<i+1<=_CB[j]:r|=(W if _CA[j]==i else((a>>j)&1))<<(3+k);k+=1
 return r
def advice_k4dp_sram(M,nc=16,L=2048,nl=256,ac=A4p):
 b=0;d=0;r,w,_,_,G,P=mh(M);sw=s1(TW[3])
 def e(s):
  nonlocal b
  if b+s>ac:return 1
  b+=s;return 0
 for c in R(nc):
  g=CS_[c]
  for C in R(12288):
   if e(12):return d,b
   w(C,0)
  for j in R(L):
   if e(512):return d,b
   n=r3(M,A3B,j);V=F1((KW1-n)&F)
   if not V:continue
   D=(n+KC1)&F;f=(KCA-J(TA[1],TA[0],n))&F;N=(f-(C17-H(TE[1],TE[0],D)))&F;E=(-N-sw)&F;O=E&Z7;p=0
   while p<24 and G(U+12,p)!=O:p+=1
   if p>=24:continue
   for s in R(3):
    if e(128):return d,b
    o=12288;Q=12416;t=0
    for h in R(6):
     if((_CC[h]>>s)&1)and _CA[h]<32<=_CB[h]:t+=1
    for v in R(1<<(3+t)):
     if e(32):return d,b
     P(o,v,1)
    i=31
    while i>=11:
     if e(128):return d,b
     t=0
     for h in R(6):
      if((_CC[h]>>s)&1)and _CA[h]<i<=_CB[h]:t+=1
     for v in R(1<<(3+t)):
      if e(1024):return d,b
      m=0;A=c1s(s,i,v,0,E,f,n,D,g);B=c1s(s,i,v,1,E,f,n,D,g)
      if A>=0:m+=G(o,A)
      if B>=0:m+=G(o,B)
      P(Q,v,m)
     o,Q=Q,o;i-=1
    P(12544,0,0);u=1
    while u>0:
     if e(1024):return d,b
     u-=1;S=G(12544,u);z=S>>16;v=(S>>4)&Z6;i=S&15
     if i==11:
      a=G(o,v)
      if a:y=(p<<11)+z;T=((a<<6)+(a<<5)+(a<<2))if V==1 else((a<<5)+(a<<4)+(a<<2));P(0,y,G(0,y)+T)
     else:
      for x in(0,1):
       nv=c1s(s,i,v,x,E,f,n,D,g)
       if nv>=0:P(12544,u,((z|(x<<i))<<16)|(nv<<4)|(i+1));u+=1
  for b_ in R(3):
   if d>=25:break
   q=0;X=AB+(d<<4)
   if e(256):return d,b
   for w_ in R(16):w(X+w_,W)
   for l in R(nl):
    k=0;I=-1
    for y in R(49152):
     if e(32):return d,b
     sc=G(0,y)
     if sc>k:k=sc;I=y
    if I<0:break
    if e(64):return d,b
    P(0,I,0);q+=k;C=X+(l>>4);Z=(l&15)<<4;w(C,(r(C)&~(Z4<<Z))|(I<<Z))
   if b_>0 and q<2200000000:break
   d+=1
 return d,b
def s0r(i):
 m=(1<<((i+7)&31))|(1<<((i+18)&31))
 if i<29:m|=1<<(i+3)
 return m
def prs(M,nw,i,l,m,f,C,c,ac,e,T=0):
 r,w,_,p,G,P=mh(M);d=(1<<i)-1
 def h(s):
  nonlocal e
  if e+s>ac:return 1
  e+=s;return 0
 for t in R(i):
  if h(4096):return nw,c,e,0
  o=G(m,t)
  if o==0:d&=~(1<<t);continue
  for k in R(nw):
   if G(f,k)==o:p(m+16,t,k);d&=~(1<<t);break
 while d:
  n=0
  for t in R(i):
   if not((d>>t)&1):continue
   if h(1024):return nw,c,e,0
   z=r(l+t)
   if z==0:d&=~(1<<t);continue
   j=z&(-z);A=z^j
   if A==0:p(m+16,t,cz2(j));d&=~(1<<t);n=1
   else:
    b2=A&(-A)
    if(A^b2)==0:
     v=cz2(j);x=cz2(b2);p(C,c,(v<<4)|(x<<14));c+=1;P(f,nw,G(f,v)^G(f,x));p(m+16,t,nw);d&=~(1<<t);g=j|b2;I=1<<nw
     for N in R(i):
      if(d>>N)&1:
       y=r(l+N)
       if(y&g)==g:w(l+N,(y^g)|I)
     nw+=1;n=1
  if n:continue
  if T:
   for t in R(i):
    if not((d>>t)&1):continue
    if h(64):return nw,c,e,0
    o=G(m,t);Q=0
    for a in R(nw):
     if h(4096):return nw,c,e,0
     S=G(f,a)
     if not S:continue
     V=o^S
     for b in R(a+1,nw):
      if G(f,b)==V:p(C,c,(a<<4)|(b<<14));c+=1;P(f,nw,o);p(m+16,t,nw);d&=~(1<<t);nw+=1;Q=1;n=1;break
     if Q:break
    if n:break
   if n:continue
  if h(512):return nw,c,e,0
  O=0
  for t in R(i):
   if(d>>t)&1:O|=r(l+t)
  q=0;D=0;E=1;u=O
  while u:
   if h(64):return nw,c,e,0
   j=u&(-u);u^=j;B=u
   while B:
    if h(512):return nw,c,e,0
    b2=B&(-B);B^=b2;g=j|b2;L=0
    for t in R(i):
     if((d>>t)&1)and((r(l+t)&g)==g):L+=1
    if L>q:q=L;D=j;E=b2
  if h(1024):return nw,c,e,0
  v=cz2(D);x=cz2(E);p(C,c,(v<<4)|(x<<14));c+=1;P(f,nw,G(f,v)^G(f,x));g=D|E;I=1<<nw
  for t in R(i):
   if(d>>t)&1:
    y=r(l+t)
    if(y&g)==g:w(l+t,(y^g)|I)
  nw+=1
 return nw,c,e,1
def advice_slp_sram(M,ac=ALp):
 a=0;_,w,g,p,G,P=mh(M);D=0;A=0
 def d(s):
  nonlocal a
  if a+s>ac:return 1
  a+=s;return 0
 if d(256):return 0,0,0,a
 for wa in R(16):w(wa,0)
 def o(r,N,z):
  for k in R(D):
   bm=g(0,k);hb=m32(bm)
   if(r>>hb)&1:r^=bm;N^=G(4,k);z^=(A>>k)&1
  return r,N,z
 def h(r,N,z):
  nonlocal D,A;r,N,z=o(r,N,z)
  if r:
   e=D
   while e>0 and g(0,e-1)<r:p(0,e,g(0,e-1));P(4,e,G(4,e-1));A=(A&~(1<<e))|(((A>>(e-1))&1)<<e);e-=1
   p(0,e,r);P(4,e,N);A=(A&~(1<<e))|(z<<e);D+=1
 if d(32768):return 0,0,0,a
 for i in(9,12,18,23,27):h(s0r(i),0,0)
 h(s0r(2)^s0r(19),0,1);h(s0r(10)^s0r(31),0,1);h(s0r(1)^s0r(29),0,0)
 for j,ui in((0,26),(1,28),(2,30),(3,31)):h(1<<ui,1<<(26+j),0)
 E=63|(1<<26);B=0;ed=0;v=30;q=0;bz=0x08841200
 if d(1024):return 0,0,0,a
 for i in R(30):P(12,i,(1<<25)if i==26 else 0)
 I=1
 while I and D<32:
  I=0
  for i in R(30):
   if D>=32:break
   if d(8192):return 0,0,0,a
   eq=s0r(i)^(1<<i);gs=0 if i<5 else(1<<(i-5))
   if not((E>>i)&1):
    T,fs,fc=o(eq,0,0)
    if T==0:P(12,i,fs^gs);B=(B&~(1<<i))|(fc<<i);E|=1<<i;ed|=1<<i;I=1
   if(E>>i)&1:
    Q=G(12,i);S=(B>>i)&1
    if not((ed>>i)&1):h(eq,gs^Q,S);ed|=1<<i;I=1
    if i+1<30 and not((E>>(i+1))&1):
     if(bz>>i)&1:P(20+q,0,2|(v<<2)|(S<<9));P(20+q,1,gs);P(20+q,2,Q);P(20+q,3,0);q+=1;P(12,i+1,1<<v);v+=1;E|=1<<(i+1);I=1
     else:
      T,a2,a3=o(1<<i,0,0)
      if T:
       T,a7,a8=o(s0r(i),0,0)
       if T==0:a2=a7^gs^Q;a3=a8^S
      if T==0:P(20+q,0,(1 if Q==0 and S==0 else 3)|(v<<2)|(a3<<9)|(S<<10));P(20+q,1,gs);P(20+q,2,a2);P(20+q,3,0 if Q==0 and S==0 else Q);q+=1;P(12,i+1,1<<v);v+=1;E|=1<<(i+1);I=1
 nw=30;b=0
 if d(1024):return 0,0,0,a
 for i in R(30):P(48,i,1<<i)
 for oi in R(q):
  if d(1024):return 0,0,0,a
  hd=G(20+oi,0);kd=hd&3;os=(hd>>2)&127;c1=(hd>>9)&1;c2=(hd>>10)&1;V=G(20+oi,1);X=G(20+oi,2);a4=G(20+oi,3);O=0
  for ar in(V,X,a4):
   if ar:
    u=ar&Z0
    for Z in R(30,v):
     if(ar>>Z)&1:u|=1<<g(36,Z)
    P(180,O,ar);w(500+O,u);O+=1
  nw,b,a,C=prs(M,nw,O,500,180,48,200,b,ac,a,1)
  if not C:return 0,0,0,a
  if d(4096):return 0,0,0,a
  w0=g(196,0);w1=g(196,1)
  if kd<3:p(200,b,kd|(c1<<3)|(w0<<4)|(w1<<14));b+=1;P(48,nw,1<<os);p(36,os,nw);nw+=1
  else:
   w2=g(196,2);p(200,b,1|(c1<<3)|(w0<<4)|(w1<<14));a6=nw;P(48,nw,0);b+=1;nw+=1;sx=V^X;wx=-1
   for k in R(nw):
    if G(48,k)==sx:wx=k;break
   if wx<0:p(200,b,(w0<<4)|(w1<<14));wx=nw;P(48,nw,sx);b+=1;nw+=1
   p(200,b,1|(c1<<2)|(c2<<3)|(wx<<4)|(w2<<14));wc_=nw;P(48,nw,0);b+=1;nw+=1;p(200,b,2|(a6<<4)|(wc_<<14));P(48,nw,1<<os);p(36,os,nw);b+=1;nw+=1
 uc=0
 for x in R(32):
  if d(2048):return 0,0,0,a
  _,us,z=o(1<<x,0,0);u=us&Z0
  for Z in R(30,v):
   if(us>>Z)&1:u|=1<<g(36,Z)
  P(180,x,us);w(500+x,u);uc|=z<<x
 nw,b,a,C=prs(M,nw,32,500,180,48,200,b,ac,a,1)
 if not C or d(2048):return 0,0,0,a
 for x in R(32):p(240,x,(g(196,x)<<1)|((uc>>x)&1))
 for i in R(23):P(48,i,1<<i)
 for t in R(24):P(180,t,PT[t]);w(500+t,PT[t])
 _,n2,a,C=prs(M,23,24,500,180,48,260,0,ac,a,1)
 if not C or d(1024):return b,0,0,a
 for t in R(24):p(280,t,g(196,t))
 L=0
 for y in R(3):
  ni=5 if y==2 else 4;sz=1<<ni;O=24 if y==2 else 16;no=11 if y==0 else(7 if y==1 else 5);gb_=300+(y<<5);a5=gb_+24;nd=0;cm=0
  for l in R(no):
   if d(1024):return b,n2,L,a
   f=0
   for r_ in R(O):
    if y==0:vl=((CS_[r_]-0x8D0014)>>5)&Z7
    elif y==1:vl=g(400,r_)
    else:nk=(-G(U+12,r_))&Z7;vl=((nk>>1)&1)|(((nk>>2)&1)<<1)|(((nk>>3)&1)<<2)|(((nk>>7)&1)<<3)|(((nk>>9)&1)<<4)
    if(vl>>l)&1:f|=1<<r_
   f^=(f&0x55555555)<<1;f^=(f&0x33333333)<<2;f^=(f&0x0F0F0F0F)<<4;f^=(f&0x00FF00FF)<<8
   if ni==5:f^=(f&Z4)<<16
   f&=(1<<sz)-1;cm|=(f&1)<<l;mm=f&~1;p(404,l,mm);nd|=mm
  if d(4096):return b,n2,L,a
  c=sz-1
  while c>0:
   if((nd>>c)&1)and(c&(c-1)):nd|=1<<(c^(c&(-c)))
   c-=1
  m=ni;n=0
  for i in R(ni):p(408,1<<i,i);P(48,i,1<<i)
  for c in R(1,sz):
   if((nd>>c)&1)and(c&(c-1)):a1=c&(-c);p(gb_,n,1|(g(408,a1)<<4)|(g(408,c^a1)<<14));n+=1;p(408,c,m);P(48,m,1<<m);m+=1
  for l in R(no):
   if d(1024):return b,n2,L,a
   mm=g(404,l);u=0
   for c in R(1,sz):
    if(mm>>c)&1:u|=1<<g(408,c)
   P(180,l,u);w(500+l,u);p(196,l,Z4)
  m,n,a,C=prs(M,m,no,500,180,48,gb_,n,ac,a,0)
  if not C or d(512):return b,n2,L,a
  for l in R(no):a0=g(196,l);p(a5,l,(Z4<<1)|((cm>>l)&1)if a0==Z4 else((a0<<1)|((cm>>l)&1)))
  p(402,y,n);L+=n
 return b,n2,L,a
def stage0b_sram(M,D,nt=2,ne=4096,ac=ABp):
 if ac<256:return 0,0,0,0
 _,_,a,e,_,_=mh(M);b=256;g=0;h=0;c=0;d=0
 while d<nt:
  if b+16384>ac:return h,c,g,b
  E=0 if d==0 else D.getrandbits(128)
  for j in R(4):v=a(8,12+j)if d==0 else((E>>(j<<5))&F);e(9,j,v);e(10,j,(v+_D[12+j])&F)
  w=a(9,0)
  if((s0((w+_D[12])&F)-s0(w))&F)!=((-D11)&F):b+=256;d+=1;continue
  _bwd_sram(M,0,2,9,11,13,4,12);_bwd_sram(M,4,6,10,15,17,4,12);l=a(13,0);t=a(13,1);o=a(13,2);G=a(13,3);p=a(17,0);k=a(17,1);I=a(17,2);b+=4096
  if((l>>30)&1)==0 and p==(l^_D[8])and k==((t-S1(l)+S1(p)+_D[9])&F):
   n=(t^k)&F;y=0
   for L in R(32):y+=(n>>L)&1
   if y==8:
    N=((I-o)-(S1(k)-S1(t))-_D[10])&F;z=0;u=0;r=0
    while 1:
     if((H(k,p,u)-H(t,l,u))&F)==N:r=u;z=1;break
     u=(u-n)&n
     if u==0:break
    b+=8192
    if z:
     for j in R(3,-1,-1):e(11,j+4,a(11,j))
     for j in R(3,-1,-1):q=a(11,j+3);e(11,j,(a(13,j)-a(11,j+4)+S0(q)+J(q,a(11,j+2),a(11,j+1)))&F)
     O=a(11,0);P=a(11,1);A=a(11,2);B=a(11,3);C=(B-S0(A)-J(A,P,O))&F;Q=(G-B-C-S1(o)-H(o,t,l)-K[11])&F;m=n^F;S=(0x9E3779B9&m)|(m&(-m));f=0;s=0;i=0
     while i<ne:
      if b+256>ac:return h,c,g,b
      x=((s|r)-C)&F
      if F1((Q-x)&F):f+=1
      s=((s|n)+S)&m;b+=256;i+=1
     if b+256>ac:return h,c,g,b
     b+=256
     if f>g:
      g=f;h=r;c=n
      for j in R(4):e(Y,j,a(9,j));e(Y,4+j,a(11,j));e(Y+1,j,a(13,j))
  d+=1
 return h,c,g,b
def startup_sram(M,b,nw=419,ac=ASp):
 c=0;a=0
 while a<nw:
  if c+64>ac:break
  d=(AB+a)if a<400 else(U+12+a-400);wr(M,d,rd(b,d));a+=1;c+=64
 return c
def stage123_sram(M,B0,u0,P,Q,p1=1<<19,S=1,ps=0,p2=0,ac=A3p):
 r,w,g,p,G,_=mh(M);a=0
 def e(s):
  nonlocal a
  if a+s>ac:return 1
  a+=s;return 0
 for tg in R(32):
  if e(2048):return 0,0,a
  bc=0
  for ss in R(25):
   for h in R(5):
    if(tg>>h)&1:bc|=1<<(5+h+(ss<<3)+(ss<<1))
  w(TB+tg,bc)
 f=0;B=B0;u=u0
 if p1:
  for z in R(KB):
   if e(12):return 0,0,a
   w(z,0)
 for m in R(p1):
  if e(512):return f,0,a
  if m:tz=cz(m&-m);B^=g(P,tz);u^=g(Q,tz)
  V=(B-u)&F;E=(V>>5)&Z1;x=(V>>26)&15;bk=E&Z5;uw=r(UB+bk);k=0
  while k<25 and((uw>>(((k<<3)+(k<<1))+5))&31)!=0:k+=1
  if k<25:
   cr=V^u^B;u5=((cr>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4);tm=(E>>14)^((x<<2)+x);n=(tm>>5)+(tm&31)
   if n>=31:n-=31
   w(UB+bk,uw|((((n+1)<<5)|u5)<<((k<<3)+(k<<1))));Z=1<<(E&255);I=E>>8;a2=(I+((x<<8)|x))&Z6;y=(I+((x<<7)|x))&Z7;w(B1+I,r(B1+I)|Z);w(B2+a2,r(B2+a2)|Z);w(B3+y,r(B3+y)|Z);f+=1
 if S:
  for z in R(KB,AB):
   if e(12):return f,0,a
   w(z,0)
  c=KB;ab=AB
  for X in R(25):
   for l in R(256):
    if e(512):return f,0,a
    v=(r(ab+(l>>4))>>((l&15)<<4))&Z4
    if v!=Z4:
     al=v&Z7;o=v>>11;n_=(-G(U+12,o))&Z7;sm=al+n_;A=1<<l
     for h in R(11):
      if(al>>h)&1:w(c+h,r(c+h)|A)
      if(sm>>h)&1:w(c+11+h,r(c+11+h)|A)
     if(sm>>11)&1:w(c+22,r(c+22)|A)
     fi=0
     for O in(1,2,3,7,9):
      if(n_>>O)&1:w(c+23+fi,r(c+23+fi)|A)
      fi+=1
     w(c+28,r(c+28)|A)
   c+=29;ab+=16
 b=0;T=s1(TW[3])
 if p2:
  for z in R(A3B,A3B+256):
   if e(12):return f,0,a
   w(z,0)
  if e(128):return f,0,a
  for d in R(12):w(U+d,0)
  for pw in R(2):
   if pw==1:
    L=0
    for d in R(192):
     if e(64):return f,b,a
     w_=r(U+(d>>4));q=(d&15)<<4;i=(w_>>(q+9))&127;w(U+(d>>4),(w_&~(Z4<<q))|(((i<<9)|L)<<q));L+=(i+7)>>3
    if e(64):return f,b,a
    for N in R(6):w(Y+20+N,0)
   for mk in R(ps,ps+p2):
    if e(1024):return f,b,a
    E_=EB1&R2;O=0
    for X in R(32):
     if not((R2>>X)&1):
      if(mk>>O)&1:E_|=1<<X
      O+=1
    y=(E_-KC1)&F
    if F1((KW1-y)&F):
     a0=(KCA-J(TA[1],TA[0],y))&F;a1=(a0-(C17-H(TE[1],TE[0],E_)))&F;K_=(-a1-T)&F;h2=K_>>30;k3=K_&Z0;C=k3>>11;a4=k3&Z7;ti=0 if C==HK[0]else(1 if C==HK[1]else 2)
     if ti<2:
      o=0
      while o<24 and G(U+12,o)!=a4:o+=1
      if o<24:
       d=((ti<<6)+(ti<<5)+(o<<2))+h2;q=(d&15)<<4;D=r(U+(d>>4));mp=(D>>q)&Z4
       if pw==0:i=(mp>>9)+1;w(U+(d>>4),(D&~(Z4<<q))|((i<<9)<<q));b+=1
       else:L=mp&511;N=Y+20+(d>>5);t=(d&31)<<3;v=r(N);j=(v>>t)&255;p(A3B+L+(j>>3),j&7,y);w(N,(v&~(255<<t))|(((j+1)&255)<<t))
 return f,b,a
def stage4_sel_sram(T,ns_=2048,wc_=24576,g=H4p,ac=AP4):
 M=T.M;e=0;a=0
 for h in R(Y,Y+32):
  if a+12>ac:return e,a
  wr(M,h,0);a+=12
 w=0
 while w<ns_:
  if e+wc_+(_V[14]<<1)+1>g or a+5500000000>ac:break
  m=run_window_py(T,w,wc_,_V);e+=m.c[23]+1
  for k in R(24):
   if k!=23:a+=m.c[k]
  for k in R(15):
   d=m.ev[k]
   if d>r3(M,Y,k):w3(M,Y,k,d)
   w6(M,Y+2,k,r6(M,Y+2,k)+d);a+=64
  w+=1
 for k in R(15):
  if a+64>ac:return e,a
  c=r3(M,Y,k);f=r6(M,Y+2,k);u=(c+(c>>1)+64)if c<100 else((c+(c>>3)+16)if c<500 else(c+(c>>4)+64));b=(f+(f>>4)+(u<<5)+2048)if f<500000 else(f+(f>>8)+(u<<5)+2048);i=(((b<<6)+(b<<4)+(b<<2)+(b<<1))<<49)+u;w3(M,Y+6,k,u);w8(M,Y+8,k,i);a+=64
 return e,a
def s13_out_sram(M,e,g,h,ac=AOp):
 b=0;f=Y+24
 for c in(e,g,e,h):
  for d in(0,8):
   if b+96>ac:return b
   a=0
   for j in R(8):a|=(c[d+j]&F)<<(224-(j<<5))
   wr(M,f,a);f+=1;b+=96
 return b
def dc4_drive_sram(T,e,nw=0,wc_=24576,ew_=EW,gb_=GE):
 M=T.M;nw=nw or W_TOTAL
 for k in R(15):w8(M,Y+8,k,0);w8(M,Y+16,k,gb_[k]);w3(M,Y+6,k,ew_[k])
 w=0;a=0;d=0
 while w<nw:
  b=0
  for k in R(15):
   if r8(M,Y+8,k)+r3(M,Y+6,k)>r8(M,Y+16,k):b=1;break
  if b:d=1;break
  c=e.getrandbits(128);wr(M,Y+30,c);rh=(c&F,(c>>32)&F,(c>>64)&F,(c>>96)&F);m=run_window_py(T,w,wc_,ew_,rh=rh)
  if m.cf:a=1;break
  for k in R(15):w8(M,Y+8,k,r8(M,Y+8,k)+m.ev[k])
  w+=1
 return a,w,d
def _cu5(T):
 B,u,_,_=T.B_;x=[r3(T.M,U+18,j)for j in R(19)];y=[r3(T.M,U+21,j)for j in R(19)];W=2048;o=(1<<W)-1;c=0
 for p in R(256):
  g=[0]*25;h=[0]*5;d=[0]*32;q=p<<11
  for l in R(W):
   m=q+l
   if m:w=cz(m&-m);B^=x[w];u^=y[w]
   G=(B-u)&F;z=G^u^B;f=1<<l
   for i in R(25):
    if(G>>(5+i))&1:g[i]|=f
   A=((z>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4)
   for i in R(5):
    if(A>>i)&1:h[i]|=f
   for i in R(32):
    if(u>>i)&1:d[i]|=f
  v=g+h+[0]*_N(T.g_)
  for k,t,a,C,b,D in T.g_:r=v[a]^(o if C else 0);s=v[b]^(o if D else 0);v[k]=(r^s)if t==0 else((r&s)if t==1 else(r|s))
  for b,e in _E(T.u_):
   n=v[e>>1]^(o if(e&1)else 0)
   if n!=d[b]:c+=(n^d[b]).bit_count()
 return c
def _tr(i,o=None,a=None,b=None):return{"trial":i,"message_a_hex":a,"message_b_hex":b}|({"observations":o}if o else{})
def n5(a):b,c,d,e,f=(a>>1)&1,(a>>2)&1,(a>>3)&1,(a>>7)&1,(a>>9)&1;n5=1^c^d;return 1|(b<<1)|(c<<2)|(d<<3)|((1^(n5&b))<<4)|(n5<<5)|(1<<6)|(e<<7)|(f<<9)|(((1^f)&(1^(e&n5)))<<10)
def _ral(rq):
 T=_DT();m=[(MP[i]-_D[i])&F for i in R(16)];X=_I(_ic39(CP,m));Z=sum(1 for a in R(7)for b in R(a+1,7)if _P[a][:3]!=_P[b][:3]);a0=sum(1 for nk in T.n_ if n5(nk)==nk);assert X==1 and Z==21 and T.pk_==407627 and T.tb==25 and a0==24;a1=[]
 for t in rq["trials"]:
  a2=t["trial"];ob=None
  if a2==0:
   rg=_RR(f"alg|{t['seed']}");a3=_cu5(T);assert a3==0;I=0
   for _ in R(1024):
    bk=rg.randrange(16384);tg=1+rg.randrange(31);uw=T.M[UB+bk];aw=T.M[TB+tg];d=(uw^aw)&T.m_;d|=d>>1;d|=d>>2;d|=d>>4;hm=(d^W)&T.sm_;ax=sum((1<<s)for s in R(25)if(hm>>(5+10*s))&1);ay=sum((1<<s)for s in R(25)if((uw>>(10*s+5))&31)==tg)
    if ax==ay:I+=1
   assert I==1024;c=[0]*32224
   for j in R(8):w3(c,Y,j,CP[j])
   for j in R(16):w3(c,Y+1,j,m[j]);w3(c,Y+3,j,MP[j])
   _comp39_sram(c,Y,Y+1,Y+5,Y+10);_comp39_sram(c,Y,Y+3,Y+5,Y+11);a4=_I(rd(c,Y+10)==rd(c,Y+11));ba,be=R1(CP,m);ca,ce=R1(CP,MP)
   def C():
    for j in R(4):w3(c,0,j,ba[16+j]);w3(c,2,j,be[16+j]);w3(c,4,j,ca[16+j]);w3(c,6,j,ce[16+j]);w3(c,8,12+j,m[12+j])
   C();az,b0,b1,bm=stage0b_sram(c,rg,nt=2,ne=2048);a5=_I(b0==R2 and(az&R2)==(EB1&R2)and all(r3(c,Y,j)==TW[j]and r3(c,Y,4+j)==TA[j]and r3(c,Y+1,j)==TE[j]for j in R(4))and b1>=1);b4,bn=stage4_sel_sram(T,ns_=1,wc_=8);aq=run_window_py(T,0,8,_V);L=1
   for k in R(15):
    f=aq.ev[k];A=(f+(f>>1)+64)if f<100 else((f+(f>>3)+16)if f<500 else(f+(f>>4)+64));b5=(f+(f>>4)+(A<<5)+2048)if f<500000 else(f+(f>>8)+(A<<5)+2048);b6=((b5*86)<<49)+A
    if r3(T.M,Y+6,k)!=A or r8(T.M,Y+8,k)!=b6:L=0
   ae,af,bo,bp=T.B_
   for z_,b7 in _E(CP+MP+TW+TA+TE+HN_+HK+(G6,W17,FC,TC,W2_,EB1,R2,KC1,KW1,KCA,C17)):w3(T.M,U+24,z_,b7)
   ar=startup_sram(c,T.M,419);b8,b9,bb=stage123_sram(c,ae,af,U+18,U+21,256,1,0xd83d38,64);at=_I(any(c[G]for G in R(B2))and all((c[G]&T.M[G])==c[G]for G in R(UB)));au=_I(all(c[U+24+z]==T.M[U+24+z]for z in R(7)));a6=_I(b8==256 and b9==8 and at==1 and au==1 and(c[A3B]&F)==(T.M[A3B]&F)and all(c[TB+t]==T.M[TB+t]for t in R(32))and all(c[KB+G]==T.M[KB+G]for G in R(725))and bb<=A3p and ar==26816);C();r,bc,bq=stage0a_sram(c,rg,ntry=500,Hc=10000,ac=1<<36);n=[r3(c,Y,j)for j in R(8)];o=[r3(c,8,j)for j in R(16)];p=[r3(c,12,j)for j in R(16)];u,bd,bf=stage0a_sram(c,rg,ntry=4,Hc=2,ac=2048);a7=_I(r==1 and bc>=2 and _T(n)!=CP and o!=p and c39(n,o)==c39(n,p)and all(((o[z]+_D[z])&F)==p[z]for z in R(16))and u==0 and bd==0 and 0<bf<=2048);ag,ah,ai=advice_b8b_sram(c);av=_I(ag==ae and ah==af and ai<=A8p and all(c[U+18+z]==T.M[U+18+z]for z in R(6)))
   for wa in R(A3B,A3B+256):c[wa]=T.M[wa]
   aj,ak=advice_k4dp_sram(c,1,4,4,1<<28);_,al=advice_k4dp_sram(c,1,1,256,2048);D=[(c[AB+(l>>4)]>>((l&15)<<4))&Z4 for l in R(256)];w=set((T.M[AB+(l>>4)]>>((l&15)<<4))&Z4 for l in R(256));M=_I(aj>=1 and 0<ak<=1<<28 and 0<al<=2048 and all(D[l]in w for l in R(4))and all(D[l]==Z4 for l in R(4,256)))
   for x in R(16):w3(c,400,x,(T.b_[x]<<5)|T.s_[x])
   _,_,_,am=advice_slp_sram(c,4096);Q,S,bg,an=T.p_;y=[1<<i for i in R(23)]
   for a_,V in T.pg:y.append(y[a_]^y[V])
   a8=sum(1 for t_ in R(24)if y[T.po[t_]]==PT[t_]);E=0
   for li,(bi,bj)in _E(T.l_):
    bh=5 if li==2 else 4;ao=24 if li==2 else 16
    for B in R(ao):
     vs=[(B>>i)&1 for i in R(bh)]
     for e in bi:op=e&3;va=vs[(e>>4)&1023]^((e>>2)&1);vb=vs[(e>>14)&1023]^((e>>3)&1);vs.append((va^vb)if op==0 else((va&vb)if op==1 else(va|vb)))
     gs=0
     for V,oe in _E(bj):
      ow=oe>>1
      if(oe&1 if ow==Z4 else(vs[ow]^(oe&1))):gs|=1<<V
     ex=((CS_[B]-0x8D0014)>>5)&Z7 if li==0 else((T.b_[B]<<5)|T.s_[B]if li==1 else(((T.n_[B]>>1)&1)|(((T.n_[B]>>2)&1)<<1)|(((T.n_[B]>>3)&1)<<2)|(((T.n_[B]>>7)&1)<<3)|(((T.n_[B]>>9)&1)<<4)))
     if gs==ex:E+=1
   N=_I(0<Q<=215 and 0<S<=71 and 0<bg<=123 and a8==24 and E==56 and 0<an<=ALp and 0<am<=4096);a9=_I(av==1 and M==1 and N==1);aa=s13_out_sram(c,[0]*16,m,_L(MP));O=P=0
   for ab in R(2048):
    g=ab&1;ap=0;v=1
    for V in R(1,11):
     h=(ab>>V)&1;v+=1
     if V==6:v+=1+(g==2);g=h if g==0 else(1 if g==1 or h else 2)
     elif V==8:v+=2*(g!=0);g=0 if g==0 else(h if g==1 else(2 if h else 0))
     else:v+=1+(g!=0);ap+=g==2;g=(2 if h else 0)if g==0 else((1 if h else 2)if g==1 else 2)
    O=max(O,ap);P=max(P,v)
   ad=_I(O==7 and P==31);assert a4==1 and a7==1 and a9==1 and a5==1 and a6==1 and L==1 and b4>=9 and aa<=AOp and ad==1;q=0
   for x in R(16):
    vh,bl=l3(0,x);vc,Q=l3(1,x)
    if bl==38 and(0x8D0000|(vh<<5)|0x14)==CS_[x]:q+=1
    if Q==21 and(vc&31)==T.s_[x]and(vc>>5)==T.b_[x]:q+=1
   for k_ in R(24):
    vn,S=l3(2,k_);n1,n2,n3,n7,n9=vn&1,(vn>>1)&1,(vn>>2)&1,(vn>>3)&1,(vn>>4)&1
    if S==64 and n5((n1<<1)|(n2<<2)|(n3<<3)|(n7<<7)|(n9<<9))==T.n_[k_]:q+=1
   assert q==56;ob={"sfs_ok":X,"sfs_sram":a4,"disjoint_21":Z,"packed_utab":T.pk_,"mem_bytes":32224*32,"nk5_ok_24":a0,"lut3_ok_56":q,"rec_u5_524k_fails":a3,"swar_ok_1024":I,"csb_2048_ok":ad,"p0a_live_ok":a7,"adv_sram_ok":a9,"p0b_ok":a5,"p13_ok":a6,"p4_exact_ok":L,"s13_aux":aa}
  a1.append(_tr(a2,ob))
 return a1
def _rlp(j):
 _,_,d=_rlv(8,8,1);c=[]
 for t in j["trials"]:
  a=t["trial"];g=h=None;b=None
  if a<_N(d):e,i,f,k=d[a];g=_pk(">32I",*(i+f)).hex();h=_pk(">32I",*(i+k)).hex();b={"tier":e,"f8":_I(F8(f[8])),"f9":_I(F9(f[9])),"f10":_I(F0(f[10])),"f11_tier":F1(f[11])};assert b["f8"]==1 and b["f9"]==1 and b["f10"]==1 and b["f11_tier"]==e
  c.append(_tr(a,b,g,h))
 return c
def _rpy(x):
 T=_DT();c=[]
 for t in x["trials"]:
  a=t["trial"];r=None
  if a==0:m=run_window_py(T,10000,1024,EW);q=t41(1024,m.ev);d=sum(1 for k in R(24)if m.c[k]>q[k]);e=sum(abs(m.c[k]-RO[k])for k in R(24));f=sum(abs(m.ev[k]-RE[k])for k in R(15));assert d==0 and e==0 and f==0 and m.vf==0 and m.ca==0 and m.gt1==9 and m.gt2==5;r={"win_id":10000,"n_cvs":1024,"cdiff_l1":e,"ediff_l1":f,"thm41_viol":d,"verif_fail":m.vf,"good_t1":m.gt1,"good_t2":m.gt2,"gates":m.gates(),"thm41_ub":sum(q[k]*OC[k]for k in R(24))}
  elif a==1:s=_RR(f"nat|{t['seed']}");g=s.getrandbits;h=g(48);rh=(g(32),g(32),g(32),g(32));m=run_window_py(T,h,1024,EW,rh=rh);q=t41(1024,m.ev);w=sum(1 for k in R(24)if m.c[k]>q[k]);assert w==0 and m.vf==0 and m.ca==0 and m.ok==1 and m.gt1+m.gt2>=1;assert 55000<=m.ev[1]<=76000 and 35000<=m.ev[4]<=50000 and 38000<=m.ev[5]<=55000 and 5000<=m.ev[6]<=8600;i=(50,500,200,10,400,500,100,200,50,50,500,200,50,20,5);b=run_window_py(T,h,32,i,rh=rh);u=t41(32,b.ev);y=sum(1 for k in R(24)if b.c[k]>u[k]);j=_I(all(b.ev[k]<=i[k]for k in R(15)));_,o,v=dc4_drive_sram(T,s,nw=2,wc_=8,ew_=EW,gb_=GE);l=_T(EW[k]+100 for k in R(15));_,z,p=dc4_drive_sram(T,s,nw=4,wc_=16,ew_=EW,gb_=l);n=_I(all(r8(T.M,Y+8,k)<=l[k]for k in R(15)));assert y==0 and b.vf==0 and b.ca==1 and j==1 and o==2 and v==0 and p==1 and n==1;r={"nat_cvs":1024,"nat_t1":m.gt1,"nat_t2":m.gt2,"nat_band":m.ev[1],"nat_bmh":m.ev[4],"nat_claw":m.ev[6],"nat_viol":w,"tight_abort":b.ca,"tight_ok":j,"drv_wins":o,"drv_halt":p,"drv_ok":n}
  c.append(_tr(a,r))
 return c
def _sw1(ss_):
 l=_RR(f"w1011|{ss_}");g=l.getrandbits;c,h=b10();a,b=[],[]
 while _N(a)<16 or _N(b)<16:
  i=(g(32)&(~R2&F))|(EB1&R2);d=(c-i)&F;j=F1(d)
  if(j==1 and _N(a)<16)or(j==2 and _N(b)<16):
   e=(h-S1(TE[1])-H(TE[1],TE[0],i)-K[10])&F
   while 1:
    k=(g(32)&~(1<<30))|(i&(1<<30));f=(e-k)&F
    if F0(f):(a if j==1 else b).append((f,d));break
 return a,b
def _rsm(p):
 eid=p["experiment_id"];d=[];s=_b8b();a=(0,1)if eid[-1]=="1" else((2,3)if eid[-1]=="3" else((4,6)if eid[-1]=="6" else(5,)));l,m,_=_rlv(16 if 1 in a else 0,16 if 5 in a else 0,0);e,f=(-86.0,-70.0)if a[0]<4 else(-87.0,-71.0);b=5 if a==(5,)else(4 if a==(0,1)else 1);k=112 if a==(5,)else(96 if b>1 else 112)
 for t in p["trials"]:
  g=t["trial"];c=None
  if g==0:
   sd=f"{eid}|{t['seed']}";n,o=_sw1(sd);h={f"mode{m_}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m_ in a}
   for ri in R(b):
    u=_s7c(sd if b==1 else f"{sd}|r{ri}",k,a,s,l,m,n,o)
    for m_ in a:i=h[f"mode{m_}"];j=u[f"mode{m_}"];i["hits"]+=j["hits"];i["vf"]+=j["vf"];i["p"]+=j["p"]/b;i["alive"]=max(i["alive"],j["alive"])
   c={"disjoint_cars":7}
   for m_ in a:r=h[f"mode{m_}"];q=round(math.log2(r["p"]),5)if r["p"]>0 else -999.0;assert r["vf"]==0 and r["hits"]>=2 and r["alive"]>=4 and e<=q<=f;c[f"m{m_}_hits"]=r["hits"];c[f"m{m_}_alive"]=r["alive"];c[f"m{m_}_vf"]=r["vf"];c[f"m{m_}_log2"]=q
  d.append(_tr(g,c))
 return d
def main():b=json.load(sys.stdin);e=b["experiment_id"];a=(_ral if e[-1]=="a" else(_rlp if e[-1]=="s" else(_rpy if e[-1]=="d" else _rsm)))(b);print(json.dumps({"schema_version":1,"trials":a},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
