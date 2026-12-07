import json,lzma,math,random,struct,sys
from base64 import b85decode as _b85
R=range;_E=enumerate;_T=tuple;_N=len;_I=int;_RR=random.Random;_ld=lzma.decompress;_up=struct.unpack;_uf=struct.unpack_from;_pk=struct.pack;F=0xFFFFFFFF;Z0=0x3FFFFFFF;Z1=2097151;Z2=524287;Z3=131071;Z4=65535;Z5=16383;Z6=4095;Z7=2047;W=(1<<256)-1;_L=list
_B=_ld(_b85(";6X_fGynih3(IaSqn=IWi-r(Ka29om>vbDM?FNWSNq5<91<~kX18mT}e3&h73JV1bY0J*wYz*06e_D~}uPtIV{=438<s9Mv_!HRA(pgQ%yH~_4q)XPBTaDK1^|O)94f_`DQNjLY{u{Max1m=6fqe+s<~N!JJyD$uX|h8ftq@cE*Uh?0D?tugD4Qm0dH!Kx@5>N8@-%^(2FH%hyuekq5810<$xfl{Qksfm&Kfj|m$Ek?1-7Tgatrf`j%Yfq>*4Gr^v&Gnihq?k-0^HTO_PcgR$Lzxj&{61^5CZ$i3E8O-s7-ppNBv%h9J_RplWNiKM?#c#&+cav^7*ZXHs;m@vikR8BQeBqX-&;e#XkAKd7|9qkVV~%j}XBl}FSuI3_5JP?n7snKcHONchhqm5CN~%CCz8V^2T$@(b@p6tE&fwv+u)^P-8uc;v~B?b!=z*@%Uidr)e=u2hXt-Hz0qlr<AysdfKsEHdhqX*AbZLKsgCe_|4Hf?D92OkhpBNW;U+obU^j-NJtv40%RxEmZ@8=Iz}VTWq;#!%Ri7lxa2({3VYuwLb}4I4btnQckSsWy!|Cb2d&EFlofaAK=~{trVWiDRaIZyNHNH<+kD8&(wnYvq?Ve$B|>F{)S_>ETt4XZK+r~)EnskxdmbA7qeA>!!Bp%7uDDEV7FS>X5xDS;JKU7;@{&_^HP}DXXF|cyXxIR8;WJ#{5=znozvQYCUD%^VxS}SQ0u(0i`OMOqCkg~wI=^Az!DtMX%m_46BY6tg$(OBCEJK3ci|x#*m?5XVf7g%$Rp`|1@C}Wo51^!BoyYTc!x`YO2cN*nD>`^gmSvZer!WpZ*Xa^@XhbwqgZrSVOF~+E8Sn<X|eOAk_7I@(xA4G!v_k(K`U%rSpKco@5KyH%;+q^y<(9Pn!`Tvkjj!+(JJAkOS@uzn~y!aq=5t)7lPwiWe~;vo1P)hkQ6`X51>7!nMqjV%FHDvdLvNs@ORX=zl`pIkO06eh-;ffCvM(WIfb|crYD|WR_2VQHJ@^~OKPn%F*wyDI>GDL0!I;haw~8+g)K<z?lI)|XFxh5-H7Dd?Lf|s=`8S*j-?O4e{C&*g|*vRDkPi6FiY8&ty?dL`77{V=x=KWD4=LD#pG$UMNgpD#cBT8G|h3Fy^4NWuQbiw*^GpW+csIFLQMY-)N{-|nyl&iUC`-;L!lF<t)O4><?FB5Kky^4%RlMI8SY*{p;zda;R*p1tmaY!%$0xXOPeCvz(*-+17zNaef0~nRy3Ug66FV8BfnX5o7Cgf#&N_6^wi=dXN4I-S0#8eXG91q+4w-z1giuIIW6i!j@X$DgoEn+pb^n6Zr!FUOl(<F!`NE~hE&Q3w|bb?+_`sQXf-)!9u63sQ`fQUa6OW?Wh359U=37t(pf@*Hja3);EUj9Y*X}3N_q|8H;^RBj%o~2gMUZF|IYOd04r-ufs*<Px@9So_6)|^DY;3#*^0fUcn9M~>V&_~-piyA%1K@fwWE=7yAvT4I@uT)+@4#2yRY|XW9|_Mi7uf`S?_X{{8NmHnM*mJ)`7}q!k0;GkJDDTQauPNNZoe<ewz7Qoj_k0#7l@L<pgsE-)~F72u*tl{=eI=`unCFEGNx%s5v$-ERB_$PEJ&aZJv>?z?{lep;zQtSou{r@AF+rBuUqakXP*4M!P4VsrnQsC}OW&4L}zEj?O!eugc+(EMW#!F5^r6otl9ILi`oOZ*0xmO%n6G#=Uum&%QxtFfdmouiz8jS?N+%SHv%`h^2LN**!+W5<2$qH22<Fg1hw8S~s5wx8^bHzp|g=Lv1A3gR0^v<TUcXxqJL_y?>klR-Bqkui0@LW`(d(>hIFvs|pG`z)Y2a@D(SG+4y7vTn)cuBx4<AX$-n~Jg#}?_w$wO0drHJ&X{%S?imELGHqEGb|P2ItqU=)8+eJ6iuLaxxd>6Vu6<?Rze1Z4TGIF;7uOdi{Pq_&v0Y!GGYOp@xPi!OGRQL2-$aH;Nc|i~jdL=TOJOB>K_EvYF>MUN#qF_Md7z7-Vzy?yP8;AYUAz^_T0?507lW9J#tg<b+;z@z?IKw%Z+kJa%!#rrAt7U!-HRzQ{wBK;Co5|0$VbZWLwC^I1rt2sYx#2k7y|AbP65d+P*IC{90G>Kvf%4yc+TI+r~BD=R@meRUZK@RQp4?z%gxZA#eUDd-CoJ~7&6LGmk>*c-}0jG%=n@$Uzpw&_>|n0#8n_K;Hql&ik@)}09o|0)u&*}9qys3dUo#e_G}wyZ}VkIM|DULoj@TAZ?@G0#r4g5{4?-m(#psb|J0$6UDvw+5!Vjw!LNQC|72EoKjfJ#8my0Jl5HN!_c^O36Eoew3*FDh;Hvk33*oE`Occv^+Lo-$+PgU?n9{<A%F&Fypj_KQE&y#a>g7u;AULGPY)xoZfMH21i~3YzA8=VRf@9Xo<%yf60|3->E$tP`C6)wGE+vxtDa#QS^YQRI<gV7%2#@Jf*4|wAt=NAk`XI7E<JfknMiUHXjK^YqXYI-dpD8>c(y9m;W8^$>agFtnFMPXxq*jQ%D#<#7vkRaW_>#u<C@P-ka$<UnQuT#kPxraqjeBc|WSzCZqK#RnWB>uq;@;y@c&}UZ4Qv`tRQ0TS-^)QB*Vt_H>l=-z(4?1Aw`59;aM}Nwx2ZP(D7_5366l{=WxuvIMzQd%w3ZLe-gjwV4|Ylnla@{xZ${>Qia`3S=7+5x2Y_UECE|v|2+PuEa5p}oz<0le2L9V1U{(51dIa^k8)Sf>9z>ZT9pB6=UTEs3JAEFoA=5i<v?mDGVyC|h_tjB^xT%0*4-upIFgrFX#D7n&thC)wKL1%gq%m9*b3tk@7PDZ4NG*WY&U7rX!;F0{?3V2lfLIp?(3;mzLBhBy+fGyV0;<%f<%hh)I+(;zVgPG;h`pillZn2yS3~e5D!<59P~GeF6706Sh1}IB32G4$-|4u3Bz?P&kG0;=DbWmxA&R;!i&Q7Tv7kD0qTV^fv?3bZ@q`zcq}}U9k5H6wBH|0FfW-Xj$a1{3z&KL-$^^ESKKJa$e@(M_7@x&A^?@22kWf`G*|S#+db)=uV{bGGelAGPqov4c7A@r%!6mY6;QzCf5ocp099^-!Ll~ycER(dpUFSi&K##KL)#TI4k4d39!^suf4nb@H0UG|4*L)&9cA*Q(JMYrhHga@HeG|1+Dt$QlXW2*9Mwl|#F~KAe`%+1>G=JUT5#?Vv0oR#mu{R+7dMXRJS~CxJN81Wb{(_?_h^Z#q(Q(Jg;<hi1mX831;*(~;gOqLN8XCW#3D>yDYuOz*9upDkvO^>GruZT2_*z;qtjK`|#%3hSBV6@{<cZ(u=cQ+F3cQz|+gqE%*XS!_f=0mQ0ct^-m7ivi5I}<_dZHKctuLLL319p<Qd?(An6J<)U$kO*8Om%n3&KL`ROFQpFfGSTdlFChl?Zsj`;Lsj6w+{6OTk>}7tvJ0$&FQL7)GXqIM`N|=;IR=oh|mr*S_!RtOtlY?t`m+AY(tVu@Y|a<YYo6boOJXQRJoKHyg!*<&r;;6>;ghhwg^qVK+1i==f-i$C@1U%hOv;`FN*G8Fr{c8_o5x1rX2vUsuUbjl88)tM~8-B0`ln0wJ~x^4nIe)n`9CPVp8mwaa*-Rt<dDsy--Zk2y*S16ko1QJxvy#KIJ_QD@7xH$zf@U>=^)&<{7}d1$kVdHllz@t<86x&nU3dwT4bP>_$;9x}<bmYGh8eJlHs?leMmm4M;)5?jZwl>Hj+_yZ4&mq@HjetwXWT%EC+=PTjjWi5&mC#}MKk+`f`AqrktQ|GTw<G@sG&vA+EB!4nG$P+nV-)do7_n9*aNRXkYbZ9zIA8@x72ZK?Al%)${SnfAZgek`Do@f`}>OGRCi1AK{tID|G(gl<ZIWCBYAUAjVGE3_<Y_U}1l&RtS-RGsd8r8EZcp3cy7v9n%7&CzG7rM<!;^>qTQBAbi2WU<v-kTFx^_tJT*+oz7mddo3?reUqo;2u*I`C$)<%D`*z&S@}WW=>ks~JlbDM0cMFDAJQSvKV*Hxi&@ehf4Q!=FMjj(SisMU;mL@nM|hl)`99Di_hx`>?zL9*mFk+4maPFe+{mv~2A*U1(L3c7l^vSa@2)T49?LMbMao@#EvvqfU@*pYS&@=$t=c5s+*yWW1(+df9y7<*(#K|8;CFX3}JHIoGbT3?h&Ek*F`Z9HWzx*F096QUz*#MSu<)McMoX_|VH&ne!Zx%;QmOp<eYzlhYAUw^Lj7DeeqwaF)O#X|zP-ogQ#PLwQ6ChUn0Io3mYrQ(l}6IW`fu*nptG748|`#aWu%g6HJm2s3)COm2HuI`{LDJ}0$T7wKYz`?6DL`;7ZEv6G7x^)OViWa{S*u<8xvYYcs%L@PgVc;Z|XNg!DXL%&(i>e}C^)sOh&1Sg?55*yC;!ttMoaZ7O5bJu4~oDgZ$`3dwj`jzV^qA=P*br|py=EksJhjZ}pm_y8=SjkvAT{LnJUFI4+eDIGyBtWyN7>A3nrB~=3;|I1QCalo#2=I5=UfF8tkWpbt+XrNDlKJ+)LQeyH$6?clp^{u%xnd9J0%5U*r;KVOKmt&%cMAU~i#h-D0C|LHLSSPYRl4G^x$Y_YXZ&_IZ{jiCuzS5?X5B0NL^7S8{*4h_s9H8Mf5oGsiUtJ1r&RFiWZJ<bD&sFP$_iVqrNc~&h>(L&2XGM{GOvFdDLuntORrmym9`nzdyEIW`jiE}<Gjff`G^%!KOVvQ7ap*n?$H5EN4R)ZbLu_VGGVI0$#K5TZJVE*)YuJQlaO&1L$SkZ0F)@ujb;F6?6rS!3GgT}(cxKdhzJkozKk9_=}Vn&)_mko&iKCjCP0+Y|Hz0bFkKG!KtFgIXHpP-b}t@@I-*t8rQX<M!upGYdAr0@Z;%NSF8*;Ty1JIiSQ_!bYV$44?*|gY*s%7gBh1fHSIS^=s$G?ak?zs6O91ufuR9Scux=r(skv{v>PVUp0j*QBL2<<u1h_9A{qP_+X1Gf>$;+2`yht3@fQd6c8NIx&?_tTR7={<2i1*0+3$*!AOQK+Wo(>7Y=?S8zV_?}Y@N81IN?8r!@$WRcG8nK4Hm&w!YY!Ip4!zicqi9HYOul7JYiBiY+%;f46iL1~|Ja-K6e9fZn;a@I`61N5-<x&ozOMdLeMc5y)ByluEsP9OMpF$`$SEo13r!szWVLZ%#4+r*y1c+lkdH$+n-}9i`0Ly}2Azjg3+vPV&;iW=*}v>JFzNwoz3ni&-qq`CYST>{?3>e%9S0YQ4(1(;LPm)dKdAD$5V302C(;Vj!h;`_S!-Wg-xF22&L1HYQ2U8d&c=z^Yc_|On_|J<qajfi`-v++(r-tS3;+I=!f6TKgYXP;xqSdV;+vW1vq+h)e76G3;*HI6m8wxj01=zv35g7jUeYe3^6xEPN*>@@JX<0YoL=3m0cs;~=s(FP#`QiYF7elKL6%Iu4F1`6W))Nw8;?2}iXSBaX^_@_`&N9IUIPz<IU`XKu%`REVjjgQ<i{bSnU7G(LkHBeZWypKMKWQ+-`G&H6cEcvViKy_cr`tciQl)a<&?l0FOvs=|2{UBe>S3VD5pJmx_7dYnaU5qa{q=JAV%F3rgBN8DMnb2Z9G4%&_KJTw{oSs-PziLU2<Mw=GB^+gSIeb&eL5S8hhRv0X5H)^$0v*Uu$0d!Op26pJ%GF<WSqJdQ61}L@5xH_b_cW=w4H|Izu|U4D<^iQC0C%i4)Wb&p66l6D#sK>rfs>9hKDZlt7~}Ig@K)OKO%irHDAC57U-m-sEu6vjL)p{s-@Vr`%UCA#s`;`LB7~syiU9sXdWA+L?10&M(fgtZHtZT;GywMX|h2G5Z59p0^mG4P~0W7cq~sSnk^TuH5-mR8$tCA{X@23srZ?eUq49vC<B(J<TU6`?viWBfSGuRNq$;q~mHvRC`Dl?&+~rc@OF@bA|V)$F|ppE$lEycz2}3J*Ih`1bqGW<>|L)n9?Bld$N&Vj9sRp(={EY_0u7~yMC_~pi*jIUG3uPo5S!`pbiDz8}n<J-Ib@JXDP>2I7LSISHDNfh$aUf{Fo$!;vnxu>+@}_S>@jcVHl2aSg<u_&yNOWwyS!i^}*g)flG6NWHhjz|MS6g30jS9?@MwO+Y&hWpl7IM^h{}5s!>b{{79^-<nu@z(-+udO&g1h!6d73>{DEs3_){5-svuPwtg_EHgKZyS^_!-i{SM7jx|>(e?Ib*H8AQ$6w@p;6SM?%R7#m{KIhn{d_wO10vXCV(jy?oaApqK>)Z&i5*O7BWsm>>"),3,None,[{"id":33,"lc":0,"lp":0,"pb":0}])
K=_uf("<39I",_B,0);_tm=_uf("<408H",_B,156);_3=_B[972:1370];_C=_uf("<270I",_B,1370);_SS=_uf("<15Q",_B,2450);_K=_B[2570:15434];_L_=_B[15434:];IV=_C[0:8];CP=_C[8:16];MP=_C[16:32];TE=_C[32:36];TA=_C[36:40];TW=_C[40:44];_D=_C[44:60];_P=_T(_C[60+5*i:65+5*i]for i in R(7));EW=_C[95:110];_V=_C[110:125];RE=_C[125:140];RO=_C[140:164];C0=_C[164:182];PT=_C[182:206];TP=_C[206:208];D8,T8,D9,T9,D10,T10,D11,G6,W17,FC,TC,W2_,EB1,R2,KC1,KW1,KCA,C17=_C[208:226];HN_=_C[226:228];HK=_C[228:230];CO_=_C[230:246];OC=_C[246:270];CS_=_T(9246132+(o<<5)for o in CO_);W_TOTAL=335<<58;GE=_T((((s+(s>>4)+(u<<5)+2048 if s<500000 else s+(s>>8)+(u<<5)+2048)*335)<<47)+u for u,s in zip(EW,_SS));B1,B2,B3,UB,KB,AB,A3B,TB,Y,U=0,8192,12288,14336,30720,31445,31845,32101,32133,32165
def ic(a,b):return c39(a,b)==c39(a,[(b[z]+_D[z])&F for z in R(16)])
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
 if d==536919648 or d==0xE000BE60:return 1
 if d in(536919520,0xE000BDE0,536952416,0xE0013E60,536952288,0xE0013DE0):return 2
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
  if r==16 and(((j[0]-a[0])&F)!=0xFCFF0000 or((j[4]-a[4])&F)!=256):return 0,c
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
  for q in R(24):w6(M,U+12,q,S_.k11[q])
  for c in R(16):w3(M,400,c,(S_.b_[c]<<5)|S_.s_[c])
  f=lambda b,i:r3(M,b,i);Y,Z,n3,sa=advice_slp_sram(M);S_.p_=(Y,Z,n3,sa);S_.g_=_T((30+i,e&3,(e>>4)&1023,(e>>2)&1,(e>>14)&1023,(e>>3)&1)for i in R(Y)for e in(f(200,i),));S_.u_=_T(f(240,i)for i in R(32));S_.pg=_T(((f(260,i)>>4)&1023,(f(260,i)>>14)&1023)for i in R(Z));S_.po=_T(f(280,i)for i in R(24));S_.l_=_T((_T(f(300+(v<<5),i)for i in R(f(402,v))),_T(f(324+(v<<5),i)for i in R(11 if v==0 else(7 if v==1 else 5))))for v in R(3))
  for wa in R(536):M[wa]=0
  r,t,_=advice_b8b_sram(M);S_.B_=(r,t,[f(16,i)for i in R(19)],[f(19,i)for i in R(19)]);G=(_N(a)-64)//2;I=0
  for W in R(25):
   o=W*256;ab=AB+W*16
   for l in R(256):I=(I+((a[64+o+l]<<8)|a[64+G+o+l]))&Z4;M[ab+(l>>4)]|=I<<((l&15)*16)
  S_.pk_,_,_=stage123_sram(M,r,t,U+18,U+21,1<<19,1,0,0);K=(KCA-C17)&F;h=s1(TW[3]);g=A3B
  for X in R(2):
   for q in R(24):
    L=(-((HK[X]<<11)|S_.k11[q])-h)&Z0;N=[(0,0,0)]
    for i in R(32):
     z,A,B,O,kc,cb,kb,P,C=((x>>i)&1 for x in(TA[1],TA[0],TE[1],TE[0],KC1,K,L,R2,EB1));w=[]
     for m,ce,Q in N:
      for x in(0,1):
       se=x+kc+ce;n=se&1;V=se>>1
       if P and n!=C:continue
       if i<30:
        mj=(z&A)^(z&x)^(A&x);ch=(B&O)^((1-B)&n);D=Q+cb+ch-mj-kb
        if D&1:continue
        p=D>>1
       else:p=0
       w.append((m|(x<<i),V,p))
     N=w
    u=[[],[],[],[]]
    for m,_,_ in N:
     if F1((KW1-m)&F):E_=(m+KC1)&F;S=(KCA-J(TA[1],TA[0],m))&F;T=(S-(C17-H(TE[1],TE[0],E_)))&F;K_=(-T-h)&F;u[K_>>30].append(m)
    for h2 in R(4):
     y=sorted(u[h2],key=lambda x:(x+KC1)&F);d=_N(y);assert d in(8,16);mi=X*96+q*4+h2;M[U+(mi>>4)]|=((d<<9)|(g-A3B))<<((mi&15)*16)
     for j,m in _E(y):M[g+(j>>3)]|=m<<((j&7)*32)
     g+=d>>3
  assert g==TB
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
def run_window_py(T,wi,wc_,bh=None,rh=None):
 m=_MT();C=m.c;Q=W;CO=CO_;HN=HN_;M=T.M;lp=T.lp;Tm=T.m_;cn=T.sm_;ax=s1(TW[3])
 if rh is None:rh=dw(wi)
 def g(n=1):C[22]+=n
 def cc(*a):
  for i in R(0,_N(a),2):C[a[i]]+=a[i+1]
 def P():C[11]+=1;g()
 def ld(wa):C[7]+=1;C[0]+=1;C[6]+=1;ok=1 if wa<32224 else 0;m.ok&=ok;return M[wa if ok else 0]
 def z(ek):
  nonlocal ab;C[13]+=1;g()
  if bh is not None and m.ev[ek]>=bh[ek]:m.ca+=1;ab=1;return 1
  C[15]+=1;m.ev[ek]+=1;return 0
 def bf(a,c,co):g();C[21]+=2;return((a^c)^Q,a|c)if co else(a^c,a&c)
 def ay(bl,a,bw):g();C[21]+=2;return((a^bw)^Q,a&bw)if bl else(a^bw,a|bw)
 def az(c0,c1,w):C[0]+=1;g(2);return(Q if c0 else 0)if c0==c1 else(w if c1 else(w^Q))
 def b1(w1,w2,w3):return N(N(ld(B1+w1),ld(B2+w2)),ld(B3+w3))
 def a5(x):C[14]+=1;C[15]+=1;C[10]+=1;l=x&-x;return cz(l),x^l
 def a9(a,v):
  o=[0]*11;E=0;g()
  if v&1:o[0]=a[0]^Q;E=a[0]
  else:o[0]=a[0]
  for b in R(1,11):o[b],E=bf(a[b],E,(v>>b)&1)
  return o,E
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
 def cj(a,b,c,rj,dj,r,hc):
  if hc:x=X(a,r);C[0]+=1;g();return(x^Q)if(b^rj)else x
  d=c^dj;e=b^rj;C[0]+=2;g()
  if d:a=X(a,r)
  g();return(a^Q)if e else a
 def cl(cv,ao,cw,eb,j):
  nonlocal ab;d,i_,e,j_=cv[0],cv[1],cv[4],cv[5];cq=0x7FFC0E07|(ao<<15);C[15]+=15;C[10]+=13;C[0]+=5;A=(j&7)-7;l=A&7;b3=1 if A<0 else 0;h=[0]*27;n=(j>>3)&1;g(2)
  if b3==0:h[3]=(lp[0]^Q)if n else lp[0];bw=0 if n else lp[0]
  else:h[3]=lp[0]if n else(lp[0]^Q);bw=lp[0]if n else Q
  for b in R(4,9):h[b],bw=ay((j>>b)&1,lp[b-3],bw)
  F=bw;s=((j>>9)&15)-7;K=s-1;cr=1 if s<0 else 0;cs=1 if K<0 else 0
  for b in R(9,13):h[b]=az((s>>(b-9))&1,(K>>(b-9))&1,F)
  ct=az(cr,cs,F);bw=ct;h[13],bw=ay((j>>13)&1,lp[6],bw);h[14],bw=ay((j>>14)&1,lp[7],bw);B=bw;Z=((j>>15)-(cq>>15))&Z3;i=(Z-1)&Z3;g();h[15]=B if(i&1)else(B^Q);L=(((Z^i)>>1)&1)==0;M=(((Z^i)>>2)&1)==0;ah=(Z&127)!=0;S=0;P();D=[0]*5;a=[0]*5;u=0;T=0
  if ah:
   g(6);D[0]=(h[13]^Q)if(((l>>2)^(Z>>7))&1)else h[13];t=X(h[3],h[14]);D[1]=(t^Q)if((Z>>8)&1)else t;t=X(h[4],h[15]);D[2]=(t^Q)if((Z>>9)&1)else t
   if L:D[3]=(h[5]^Q)if(((Z>>1)^(Z>>10))&1)else h[5]
   else:g();di=B if((i>>1)&1)else(B^Q);t=X(h[5],di);D[3]=(t^Q)if((Z>>10)&1)else t
   if M:D[4]=h[6];u=(((Z>>2)^(Z>>11))&1)<<4
   else:g();dk=B if((i>>2)&1)else(B^Q);D[4]=X(h[6],dk);u=((Z>>11)&1)<<4
  else:
   S=1
   if z(0):ab=1;return 0
   g(4)
   if L:h[16]=Q if(Z>>1)&1 else 0
   else:h[16]=B if(i>>1)&1 else B^Q
   if M:h[17]=Q if(Z>>2)&1 else 0
   else:h[17]=B if(i>>2)&1 else B^Q
   for b in R(22,27):f=b-15;h[b]=az((Z>>f)&1,(i>>f)&1,B)
   D[0]=X(h[13],h[22]);g()
   if(l>>2)&1:D[0]^=Q
   for b in R(1,5):D[b]=X(X(h[b+2],h[b+13]),h[b+22])
  U=l+(eb&7);ec=U&7;e0=[0]*30;o=(eb>>3)&1;g(2)
  if U<8:e0[3]=(h[3]^Q)if o else h[3];E=h[3]if o else 0
  else:e0[3]=h[3]if o else(h[3]^Q);E=Q if o else h[3]
  for b in R(4,15):e0[b],E=bf(h[b],E,(eb>>b)&1)
  G=E;C[15]+=3;I=(Z+(eb>>15))&Z3;V=(I+1)&Z3;W=(I-1)&Z3;w=X(B,G);g();e0[15]=(w^Q)if(I&1)else w;eh=(((V^I)|(W^I))&31744)==0;P()
  if eh:
   for b in R(4):t=X(e0[b+6],e0[b+11]);g();a[b]=(t^Q)if((I>>(10+b))&1)else t
   a[4]=X(e0[10],e0[15]);T=((I>>14)&1)<<4
  else:
   g()
   if not S:
    if z(0):ab=1;return 0
   fp=N(B^Q,G);fm=N(B,G^Q)
   for b in R(25,30):f=b-15;dn=(I>>f)&1;y=((V^I)>>f)&1;f2=((W^I)>>f)&1;g(3);fl=0 if(not y and not f2)else(w if(y and f2)else(fp if y else fm));e0[b]=(fl^Q)if dn else fl
   for b in R(5):a[b]=X(X(e0[b+6],e0[b+11]),e0[b+25])
  c=((FC+cw+1+(J(l,d,i_)&7)+(H(ec,e,j_)&7)+((~l)&7))&31)^u^T;bv=X(D[3],a[3]);s3=X(bv,h[3]^Q);cu=O(N(D[3],a[3]),N(bv,h[3]^Q));Y=X(X(D[4],a[4]),X(h[4]^Q,cu));g(3)
  def k(v):nonlocal s3,Y;Y=X(Y,N(s3,v));s3=X(s3,v)
  def bj(d5):t2=X(X(D[2],a[2]),d5);k2=N(D[2],a[2])if((c>>2)&1)==0 else O(D[2],a[2]);k(k2);return t2 if((c>>2)&1)==0 else(t2^Q)
  if(c&1)==0:
   c5=X(D[0],a[0]);t1=X(X(D[1],a[1]),D[0])
   if((c>>1)&1)==0:r=t1;c2=O(D[1],a[1])
   else:r=t1^Q;m=N(D[1],a[1]);c2=m^Q;k(m)
   p=bj(c2)
  else:
   c5=X(D[0],a[0])^Q;m=X(D[1],a[1])
   if((c>>1)&1)==0:
    r=m^Q;c7=X(D[2],a[2])
    if((c>>2)&1)==0:p=c7^Q;k(D[2])
    else:p=c7;c=(c+8)&31
   else:r=m;k(D[1]);p=bj(D[1]^Q)
  cx=N(N(c5^Q,r^Q),p)
  for f,q,v0,v1 in((3,8,h[3],e0[3]),(4,16,h[4],e0[4])):
   db=(d>>f)&1;ib=(i_>>f)&1;C[0]+=1;g(2)
   if db==ib:
    if db:c=(c+q)&31
   elif q==8:k(v0)
   else:Y=X(Y,v0)
   x=(e>>f)&1;J_=(j_>>f)&1;C[0]+=1;g(2)
   if x==J_:
    if x:c=(c+q)&31
   else:
    vv=v1 if x else(v1^Q)
    if q==8:k(vv)
    else:Y=X(Y,vv)
  g(2)
  if((c>>3)&1)==0:c6=s3
  else:c6=s3^Q;c^=16
  if(c>>4)&1:Y^=Q
  return N(cx,N(c6^Q,Y))
 def cm(bi,wo,Rb):
  d0=(bi<<4)-bi;p=KB+((d0<<1)-bi);C[8]+=31;ap=[ld(p+i)for i in R(11)];an=[ld(p+11+i)for i in R(11)];d1=ld(p+22);N5=[ld(p+23+i)for i in R(5)];d2=ld(p+28);y,d8=a9(ap,wo);ws=(wo&Z7)+(Rb&Z7);d3=(ws>>11)&1;C[8]+=1;S,cS=a9(an,ws&Z7);N1,N2,N3,N7,N9=N5;J=X(N2,N3)^Q;N4=N(J,N1)^Q;N0=N(N9^Q,N(N7,J)^Q);nk=(Q,N1,N2,N3,N4,J,Q,N7,0,N9,N0);bx=Rb&1;g();E=Q if bx else 0;e=1 if bx else 0
  for b in R(1,11):
   h=(Rb>>b)&1;g()
   if b==6:
    if e==0:g();e=h;E=Q if h else 0
    elif e==1:g();E=Q
    else:
     g(2)
     if h:e=1;E=Q
   elif b==8:
    if e==0:E=0
    elif e==1:g(2);e=h;E=Q if h else 0
    else:
     g(2)
     if not h:e=0;E=0
   else:
    x=nk[b]
    if e==0:
     g()
     if h:E=x;e=2
    elif e==1:
     g(2)
     if not h:E=x;e=2
    else:g(2);E=O(x,E)if h else N(x,E)
  r=E;K=X(X(cS,d1),X(d8,r));g()
  if d3:K^=Q
  u=S+y+[K];C[21]+=71
  for a_,b_ in T.pg:u.append(u[a_]^u[b_])
  da,dc,de,dg,dh,P8,P2,j5,j6,j7,P4,q5,q6,v2,v3,M,v7,U,q8,v4,v8,W,v1,q2=(u[o_]for o_ in T.po);v=[];w=[];by=[];C[15]+=4;C[10]+=4;C[11]+=2
  for ti in R(2):d=((Rb>>11)+HN[ti])&Z2;r1=(d+1)&Z2;d_=d^r1;by.append((d_&524160)==0);v.append([(d>>j)&1 for j in R(19)]);w.append([(d_>>j)&1 for j in R(19)])
  d4=(v[0][7:]==v[1][7:])and(w[0][7:]==w[1][7:]);P();bz=[None,None];c3=[[0,0],[0,0]]
  for ti in R(2):
   d=v[ti];k=w[ti];hc=by[ti];g()
   def m(a,j):return xu(a,d[j],k[j],hc,r)
   def f(a,j,c):return mu(a,d[j],k[j],c,hc,r)
   def q(a,j,c):return mr(a,d[j],k[j],c,r)
   def L(a,j):return xr(a,d[j],k[j],r)
   def b6(a,j):return cj(a,d[0],k[0],d[j],k[j],r,hc)
   for V in R(2):
    l=Q if V else 0
    if ti==1 and d4:z,A,B,D,F,s,t,Z,o2,u9,u0,u1=bz[V]
    else:
     z=m(P8,7)^l;A=f(da,7,z);B=f(dc,8,A);D=f(de,9,B);F=f(dg,10,D);u9=m(A,8);u0=m(B,9);u1=m(D,10);h2=b6(X(P2,F),11)^Q;s=X(j5,u9);t=X(j6,u0);Z=X(j7,u1);o2=N(d2,h2)
     if ti==0:bz[V]=(z,A,B,D,F,s,t,Z,o2,u9,u0,u1)
    f5=-1;g(2)
    if not k[3]:
     if d[3]==V:f5=V;G=l
     else:G=X(P4,u1)^Q
    else:
     H=X(X(P4,u1),r)
     if V==0:G=N(H^Q,r^Q)if d[3]else N(H,r)
     else:G=O(H,r^Q)if d[3]else O(H^Q,r)
    f6=-1;Y=-1;g()
    if f5>=0:
     g()
     if not k[4]:
      Y=(1-d[4])if V else d[4];g()
      if d[4]==V:n=l;f6=V
      else:n=s
     else:n=q(s,4,G)
    else:n=q(s,4,G)
    g()
    if f6>=0:
     g()
     if not k[5]:g();I=l if d[5]==V else t
     else:I=q(t,5,n)
    else:I=q(t,5,n)
    do=q(Z,6,I);ok=N(o2,X(do,z)^Q);g()
    if Y>=0:
     g()
     if Y:o=u9^Q;b8=M^Q;d7=U^Q;d9=W^Q
     else:o=u9;b8=M;d7=U;d9=W
    else:u5=L(G,4);o=X(u5,u9);b8=X(M,u5);d7=X(U,u5);d9=X(W,u5)
    u6=L(n,5);u7=L(I,6);g6=X(u6,u0);g7=X(u7,u1);c8=m(X(X(q5,o),u7),14)^l;c9=f(dh^l,14,c8);h6=b6(X(X(X(q6,g6),u9),c9),15)^l;ok=N(ok,h6^Q);j3=f(X(v2,o),11,F);j4=f(X(v3,g6),12,j3);u3=m(j3,12);u4=m(j4,13);ca=f(b8,15,c9);ok=N(ok,m(X(X(X(X(d7,g7),u0),u3),ca),16)^Q);j8=f(X(v7,u6),16,ca);h8=m(X(X(X(X(q8,u6),u1),u4),j8),17)^l;ok=N(ok,h8^Q);ok=N(ok,X(f(X(v4,g7),13,j4),c8)^Q);ds=b6(d9,18)^l;ok=N(ok,X(f(X(v8,u7),17,j8),ds)^Q);c3[ti][V]=N(ok,X(q(X(v1,o),0,K),L(X(X(q2,o),u3),1))^Q)
  return c3
 def sy(al,wo,Rt,V):
  C[8]+=2;C[0]+=180
  def e(a,b,c):return(a&b)|((a^b)&c)
  f=(al+wo)&Z7;sl=f+(Rt&Z7);S=[(sl>>i)&1 for i in R(11)];y=[(f>>i)&1 for i in R(11)]+[0]*21;d=[(Rt>>i)&1 for i in R(30)];c=[0]*31;c[11]=(sl>>11)&1;y[14]=V;y[25]=S[7]^V^y[10]
  for j in R(4):y[18+j]=S[j]^y[3+j]^y[7+j]
  c[18]=d[18]^S[0]^S[3]^S[7]^V^y[3]^y[4]^y[6]^y[7]
  for j in R(18,22):c[j+1]=e(y[j],d[j],c[j])
  for j in R(3):y[15+j]=d[19+j]^S[1+j]^S[4+j]^S[8+j]^c[19+j]^y[4+j]^y[5+j]^y[7+j]^y[8+j]
  c[14]=d[14]^d[21]^S[10]^S[6]^c[21]^V^y[0]^y[7]^y[9]
  for j in R(14,17):c[j+1]=e(y[j],d[j],c[j])
  u5,u6,u7,u9,u0,u1=(d[j]^c[j]for j in(15,16,17,19,20,21));y[26]=u5^S[0]^S[4]^S[8]^y[1]^y[3];y[27]=u6^S[1]^S[5]^S[9]^y[2]^y[4];y[28]=u7^S[10]^S[2]^S[6]^y[3]^y[5];y[22]=y[26]^u9^S[1]^y[4]^y[5]^y[8];y[23]=y[27]^u0^S[2]^y[5]^y[6]^y[9];y[24]=y[28]^u1^S[3]^y[10]^y[6]^y[7]
  for j in R(3):y[11+j]=y[22+j]^S[4+j]^y[7+j]
  y[29]=d[11]^u5^u9^S[1]^S[8]^c[11]^V^y[1]^y[4]^y[5]^y[8];c[23]=e(y[22],d[22],c[22]);c[24]=e(y[23],d[23],c[23]);u3=d[23]^c[23];u4=d[24]^c[24];y[30]=y[26]^y[27]^u0^u3^S[2]^y[5]^y[6];y[31]=y[27]^y[28]^u1^u4^S[3]^y[6]^y[7];yf=sum(y[i]<<i for i in R(32));C[10]+=2;C[15]+=1;P();return(yf,1)if(((s0(yf)-yf)&Z0)==Rt)else(0,0)
 C[20]+=15+1;C[19]+=15+1;C[22]+=15+3;ab=0
 def bg(ci):
  nonlocal ab;g();C[15]+=1;C[13]+=1;b0=[ci&F,wi&F,(wi>>32)&F,970735620,*rh,(wi>>64)&F]+[0]*7;cv=c39(IV,b0);C[23]+=1;d,i_,o,p,e,j_,k,q=cv;f=(S0(d)+J(d,i_,o))&F;eb=(p-f)&F;n_=(-f-q-S1(e)-H(e,j_,k)-K[0])&F;b_=(k+K[1])&F;cw=((G6-W2_-TC-n_)+b_)&F;W=(b_-cw)&F;Y=(TC-W)&F;C[10]+=11;C[15]+=13
  for ao in R(8):
   g();C[8]+=1;C[7]+=1;hm=cl(cv,ao,cw,eb,Y)
   if ab:return
   for Z in R(8):
    y=(hm>>(Z*32))&F;P()
    while y:
     dp,y=a5(y)
     if z(1):return
     ln=(Z<<5)|dp;A=0x7FFC0E07|((ln&63)<<3)|(((ln>>6)&3)<<13)|(ao<<15);h=(Y-A)&F;e0=(h+eb)&F;Fv=(cw+S0(h)+J(h,d,i_)+S1(e0)+H(e0,e,j_)-h)&F;t=(Fv+FC)&F;C[10]+=11;C[15]+=8;Gm=(t-9246132)&F;r=(Gm>>5)&Z1;cb=(Gm>>26)&15;C[15]+=1;C[13]+=1;g();i=0
     if r>=67:
      w1=r>>8;B=r&255;w2=b2(r,cb);w3=b3(r,cb);C[8]+=4;v=b1(w1,w2,w3);C[4]+=1;g()
      if B>=67:
       C[1]+=565
       for c in R(16):
        if(v>>(B-CO[c]))&1:i|=1<<c
      else:
       if z(2):return
       P1=(w1-1)&8191;du=(w2-1)&Z6;P3=(w3-1)&Z7;C[8]+=5;dv=b1(P1,du,P3);C[1]+=376
       for c in R(16):
        E=B-CO[c]
        if((v>>E)&1 if E>=0 else(dv>>(E+256))&1):i|=1<<c
     else:
      if z(3):return
      for c in R(16):
       j=(t-CS_[c])&F;a=(j>>5)&Z1;h4=(j>>26)&15;C[15]+=1;C[8]+=4;v=b1(a>>8,b2(a,h4),b3(a,h4));C[1]+=255
       if(v>>(a&255))&1:i|=1<<c
     P()
     while i:
      c,i=a5(i)
      if z(4):return
      j=(t-CS_[c])&F;a=(j>>5)&Z1;H4=(j>>26)&15;G3=j&Z0;bk=a&Z5;t5=u5_(a,H4);cc(0,38,15,1,2,2,3,3,4,1,5,1,8,2);uw=ld(UB+bk);dq=ld(TB+1+t5);L=N(X(uw,dq),Tm);L=O(L,L>>1);L=O(L,L>>2);L=O(L,L>>4);dt=N(L^Q,cn);w=0
      for s in R(25):
       if(dt>>(5+10*s))&1:w|=1<<s
      P()
      while w:
       sl,w=a5(w)
       if z(5):return
       cc(17,1,16,1,9,1,6,1,5,1);u5=(uw>>(sl*10))&31;u=rec_u5_bp(T,G3,u5);C[0]+=215;Gu=(s0(u)-u)&F;C[10]+=2;C[15]+=1;P()
       if(Gu&Z0)!=G3:P();continue
       fc=(t-Gu)&F;cd=fc>>30;C[15]+=1;C[0]+=1;g()
       if((cd^(cd>>1))&1)!=0:P();continue
       if z(6):return
       l=(Fv+h+u+W)&F;dx=(h-S0(d)-J(d,i_,o))&F;dy=(p+dx)&F;dz=(l-S0(h)-J(h,d,i_))&F;ce=(o+dz)&F;wo=(-S0(l)-J(l,h,d)-j_-S1(ce)-H(ce,dy,e)-K[2])&F;Rc=(W17-u-wo)&F;Rb=(Rc-ax)&Z0;D=((Rb>>11)+HN[0])&Z2;e1=9 if((D&120)==120 or(D&127)==119)else(8 if(D&7)==7 else 7);cc(0,21,10,24,15,20,11,3,22,3);e2=T.s_[c];e3=T.b_[c]
       for e4 in R(e3):
        if z(e1):return
        bi=e2+e4;C[8]+=1;C[7]+=1;g();om=cm(bi,wo,Rb)
        for te in R(4):
         ti=te>>1;V=te&1;cf=om[ti][V];C[10]+=7;P()
         if cf==0:continue
         for lm in R(8):
          G=(cf>>(lm*32))&F;P()
          while G:
           bp,G=a5(G)
           if z(10):return
           l2=(lm<<5)|bp;C[8]+=1;aw=ld(AB+bi*16+(l2>>4));cc(18,1,17,1,12,1,6,1);cg=(aw>>((l2&15)*16))&Z4;al=cg&Z7;kx=cg>>11;Rt=(Rb+((HN[ti]<<11)|T.n_[kx]))&Z0;C[0]+=68;C[15]+=1;yf,ed=sy(al,wo,Rt,V)
           if not ed:P();continue
           if z(11):return
           e5=((s0(yf)-yf)-Rc)&F;K_=(-e5-ax)&F;e6=K_>>30;n=(yf-wo)&F;e7=(K_-n)&F;C[15]+=6;C[10]+=4;P()
           if not F0(e7):P();continue
           if z(12):return
           mi=ti*96+kx*4+e6;e8=ld(U+(mi>>4));cc(18,1,17,1,12,1,6,1);mp=(e8>>((mi&15)*16))&Z4;I=mp>>9;ch=A3B+(mp&511);e9=ld(ch);ea=ld(ch+1)if I>8 else 0;C[8]+=4;g()
           if I>8:C[8]+=1
           for ai in R(I):
            g();b=((e9 if ai<8 else ea)>>((ai&7)*32))&F;x=(b+KC1)&F;ee=(KCA-J(TA[1],TA[0],b))&F;M=(n+ee)&F;cc(15,4,10,11,11,2,22,2)
            if((M^x)&(1<<30))!=0 or((J(TA[0],b,n)-H(TE[0],x,M))&F)!=fc:continue
            if z(13):return
            E9=(l+(TA[1]-S0(TA[0])-J(TA[0],b,n)))&F;E8=(h+(TA[0]-S0(b)-J(b,n,l)))&F;w8=((TE[0]-TA[0])-E8-S1(x)-H(x,M,E9)-K[8])&F;C[15]+=13;C[10]+=19;P()
            if not F8(w8):continue
            if z(14):return
            cc(15,420,10,596,11,35,0,14,22,28,23,2);S,M0=vg(cv,h,l,n,b)
            if S==1:m.gt1+=1
            elif S==2:m.gt2+=1
            else:m.vf+=1
            if S and ic(cv,M0):m.cf=1
            return
           P()
       P()
      P()
     P()
 for ci in R(wc_):
  if ab:break
  bg(ci)
  if not ab:
   g()
   if not m.ok:m.ca+=1;ab=1
 cc(20,15,0,128,6,128,7,128,8,128,21,128,22,20);return m
def _rlv(v=32,w=48,i=0):
 j,l,h=[],[],[]
 for g in R(80):
  a=1 if g<32 else 2
  if(a==1 and _N(j)>=v)or(a==2 and _N(l)>=w):continue
  u,m,D,E,G=_uf("<2H3I",_L_,g*16);b=u//24576;x=u-b*24576;rh=dw(b);r=[x,b,0,970735620,*rh]+[0]*8;s=c39(IV,r);d,I,o,p,e,L,k,q=s;f=(S0(d)+J(d,I,o))&F;y=(-f-q-S1(e)-H(e,L,k)-K[0])&F;t=(k+K[1])&F;A=((G6-W2_-TC-y)+t)&F;B=(TC-((t-A)&F))&F;C=(B-(0x7FFC0E07|((m&63)<<3)|(((m>>6)&3)<<13)|((m>>8)<<15)))&F;n,c=vg(s,C,D,E,G);assert n==a;(j if a==1 else l).append((c[8],c[9],c[10],c[11]))
  if i:h.append((a,r,c,[(c[z]+_D[z])&F for z in R(16)]))
 return j,l,h
def _am(D,a):c=a^D;m=a&0x7FFFFFFF;b=c>>1;return(-1,0)if(c&1)or((m^0x7FFFFFFF)&(b^D))else(m,b&m)
def _s7c(ss_,P,ak,bc,al,an,Y,Z):
 f=F;K_=K;n=s0;C=s1;G=S0;N=S1;mx=[(MP[i]-_D[i])&f for i in R(16)];ba,be=R1(CP,mx);ca,ce=R1(CP,MP);M8=0xCC19E60C;M9=0xF9983C0F
 def aj(a,Q,L):
  o=[];s=0
  while 1:
   if((n((s+Q)&f)-n(s))&f)==L:o.append(s)
   s=(s-a)&a
   if s==0:return o
 p8=aj(M8,D8,T8);p9=aj(M9,D9,T9);bd=_N(p8);bf=_N(p9);bg=(~M8)&f;bh=(~M9)&f
 def wd(b,u):w,W=b[4],b[5];return((C(W[u-2])-C(w[u-2]))+(W[u-7]-w[u-7])+_D[u-16]+(n(W[u-15])-n(w[u-15])))&f
 def r0(b,i,a,e,A,E,d):sa,se,sA,sE=b[0],b[1],b[2],b[3];x=(sa[i-4]+se[i-4]+N(e)+H(e,se[i-2],se[i-3]))&f;p=(-sa[i-4]+G(a)+J(a,sa[i-2],sa[i-3]))&f;y=(sA[i-4]+sE[i-4]+N(E)+H(E,sE[i-2],sE[i-3]))&f;r=(-sA[i-4]+G(A)+J(A,sA[i-2],sA[i-3]))&f;return p,x,(y-x+d)&f,r
 def c2(b,t):i=t+4;Q=wd(b,t);p,x,c,r=r0(b,i,b[0][i-1],b[1][i-1],b[2][i-1],b[3][i-1],Q);return p,(x+K_[t])&f,c,(c+r-p)&f,Q,r
 def s2(b,t,x):p,rx,c,_,Q,r=c2(b,t);i=t+4;b[1][i]=x;w=(x-rx)&f;b[4][t]=w;b[0][i]=(x+p)&f;E=(x+c)&f;b[3][i]=E;b[5][t]=(w+Q)&f;b[2][i]=(E+r)&f
 def dk(cm,cv,cd,D):
  rm,rv=_am(D,cd)
  if rm<0:return 0
  return((rv^cv)&rm&cm)==0
 def bb(b,w8,S,h,l):
  x=_L(b[4]);x[8]=w8;x[9]=S;x[10]=h;x[11]=l
  for t in R(23,15,-1):x[t-16]=(x[t]-C(x[t-2])-x[t-7]-n(x[t-15]))&f
  A=[0]*20;E=[0]*20;A[16:20]=b[0][16:20];E[16:20]=b[1][16:20]
  for r in R(15,-1,-1):t=(A[r+4]-G(A[r+3])-J(A[r+3],A[r+2],A[r+1]))&f;A[r]=(E[r+4]-t)&f;E[r]=(t-N(E[r+3])-H(E[r+3],E[r+2],E[r+1])-K_[r]-x[r])&f
  cv=[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]];return ic(cv,x[:16])
 aa=[ba+[0]*8,be+[0]*8,ca+[0]*8,ce+[0]*8,_L(mx)+[0]*8,[(mx[i]+_D[i])&f for i in R(16)]+[0]*8];s2(aa,16,0x9776869E);s2(aa,17,0x771ADF7E);bj=(256,1536,1536,32,128,8);ao={f"mode{m}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m in ak};ap=K_[24]
 for si,sp in _E(_P):
  sg,sn,so,au,aw=sp
  def ab(x,m):o=x&0x7FFFFFFF;return o,((m^x)>>1)&o
  bl,P8=ab(sg,0xC0000000);bm,bn=ab(sn,0xFCFF0000);bo,P2=ab(so,0xC0000000);CC=((bl,P8,sg),)+((0,0,0),)*5;EC=((0x80839D01,131072,0),(524320,524288,524320),(bm,bn,sn),(0,0,0),(bo,P2,so),(au,aw,0));a2=(sg==0x40000000);rg=_RR(f"{ss_}|c{si}");bk=rg.getrandbits;O=[[_L(r)for r in aa]for _ in R(P)];aq=0.0;ar=0
  for t in R(18,24):
   ns=bj[t-18];I=[];ad=0.0;nx=(t<23);Em,af,ed=EC[t-18];bp,bq,Cd=CC[t-18];i=t+4;br,bs,bt=CC[t-17]if nx else(0,0,0);bu,bv,bw=EC[t-17]if nx else(0,0,0)
   for pi,b in _E(O):
    g,_,Q,z,B,_=c2(b,t)
    if t>18 and(B or z or(t<22 and((b[5][t-5]-b[4][t-5]+_D[t-14]+n(b[5][t-13])-n(b[4][t-13]))&f))):continue
    dm,dv=_am(Q,ed)
    if dm<0 or((dv^af)&dm&Em)!=0:continue
    if t==18:c4,b9=b[1][21],b[0][21];fm=Em|524320|dm;fv=af|(c4&524320)|dv;pm,pv=_am(z,Cd);am=83952640|((1<<30)if a2 else 0);av=(b9&(83951616|((1<<30)if a2 else 0)))|(((b9>>21)&1)<<10);bx=bp|pm|am;by=bq|pv|av
    else:fm=Em|dm;fv=af|dv
    mf=(~fm)&f;wt=2.0**(-fm.bit_count());ag=wd(b,t+1)if nx else 0
    if t>18 and nx and ag:continue
    CD=(b[2][i-3]+b[3][i-3]-b[0][i-3]-b[1][i-3]+ag)&f if nx else 0;CN=(b[0][i-3]-b[2][i-3])&f if nx else 0;b6,b7,a1,a8,bz,b8,e1,a9=b[2][i-1],b[2][i-2],b[0][i-1],b[0][i-2],b[3][i-1],b[3][i-2],b[1][i-1],b[1][i-2];mE=bz^b8;me=e1^a9;mA=b6&b7;xA=b6^b7;ma=a1&a8;xa=a1^a8
    for _ in R(ns):
     u=(bk(32)&mf)|fv
     if nx:
      p=(u+g)&f
      if t==18 and((p&bx)!=by or(((p>>7)^(p>>19))&1)!=1 or(((p>>9)^(p>>18))&1)!=1):continue
      v=(u+Q)&f;q=(p+z)&f;du=(CD+(((v>>6|v<<26)^(v>>11|v<<21)^(v>>25|v<<7))&f)+(b8^(v&mE))-(((u>>6|u<<26)^(u>>11|u<<21)^(u>>25|u<<7))&f)-(a9^(u&me)))&f
      if((du+(G(q)-G(p)if t==18 else 0)+(mA|(q&xA))-(ma|(p&xa))+CN)&f)!=0:continue
      p1,_,c1,r1=r0(b,t+5,p,u,q,v,ag)
      if not dk(br,bs,bt,(c1+r1-p1)&f)or not dk(bu,bv,bw,c1):continue
     I.append((pi,u,wt));ad+=wt
   if not I:ar=1;break
   aq+=math.log2(ad/(P*ns));ax=[]
   def at(pi,u):ay=[_L(r)for r in O[pi]];s2(ay,t,u);ax.append(ay)
   if nx:
    a6=ad/P;u0=rg.random()*a6;az=0.0;j=0
    for k in R(P):
     c3=u0+k*a6
     while az+I[j][2]<c3 and j+1<_N(I):az+=I[j][2];j+=1
     at(I[j][0],I[j][1])
   else:
    for pi,u,_ in I:at(pi,u)
   O=ax
  if ar:continue
  for mode in ak:
   a3=_RR(f"{ss_}|c{si}|m{mode}");T=a3.getrandbits;U=a3.randrange;V=ao[f"mode{mode}"];V["alive"]+=1;ae=0;mt=_N(al)if mode==1 else(_N(an)if mode==5 else(32 if mode<4 else 48));nc=_N(O)
   for pi in R(nc):
    b=O[pi];t4,M=b[4],b[5];a0,b0,c0,d0,e0,f0,g0,h0,a1,b1,c1,d1,e1,f1,g1,h1=(b[q][j]for q in R(4)for j in R(27,23,-1));k0=(C(t4[22])+t4[17])&f;b2=(C(M[22])+M[17])&f;k5=(C(t4[23])+t4[18])&f;b3=(C(M[23])+M[18])&f;n0,n1=t4[19],M[19];b4=(h0+N(e0)+H(e0,f0,g0)+ap)&f;b5=(h1+N(e1)+H(e1,f1,g1)+ap)&f;q0=(G(a0)+J(a0,b0,c0))&f;q1=(G(a1)+J(a1,b1,c1))&f
    if((b5+b2+q1+T9+D8-b4-k0-q0)&f)!=0:continue
    for a7 in R(mt):
     if mode==1:w8,S,h,l=al[a7]
     elif mode==5:w8,S,h,l=an[a7]
     else:
      w8=p8[U(bd)]|(T(32)&bg)
      if mode==3:h,l=mx[10],mx[11]
      elif mode<4:h,l=Y[U(_N(Y))]
      else:h,l=Z[U(_N(Z))]
      if mode in(2,6):
       ai=T(11);A=0x7FFC0E07|((ai&63)<<3)|((ai>>6)<<13);B,_,fB,_=bc;c9=T(19)
       for bi in R(19):
        if(c9>>bi)&1:B^=fB[bi]
       S=(A-B)&f
      else:S=p9[U(bf)]|(T(32)&bh)
     c5,x4,c6,x5,c7,x6,c8,a4,a5,e4,e5,z0=f26(a0,b0,c0,d0,e0,f0,g0,a1,b1,c1,d1,e1,f1,g1,k0,b2,k5,b3,n0,n1,b4,b5,q0,q1,w8,S,h,l)
     if not c5:continue
     jw=t4+[x4,x5,x6]+[0]*12;lw=M+[c6,c7,c8]+[0]*12;jw[8:12]=[w8,S,h,l];lw[8:12]=[(w8+D8)&f,(S+D9)&f,(h+D10)&f,(l+D11)&f];X=[(z0+G(a5)+J(a5,a4,a0))&f,a5,a4,a0,(b0+z0)&f,e5,e4,e0];ah=_L(X)
     for L in R(27,39):w0=(C(jw[L-2])+jw[L-7]+n(jw[L-15])+jw[L-16])&f;w1=(C(lw[L-2])+lw[L-7]+n(lw[L-15])+lw[L-16])&f;jw[L]=w0;lw[L]=w1;kt=K_[L];X=ST(X,kt,w0);ah=ST(ah,kt,w1)
     if X==ah:
      ae+=1
      if not bb(b,w8,S,h,l):V["vf"]+=1
   V["hits"]+=ae;V["p"]+=(ae/(nc*mt))*(2.0**aq)
 return ao
HCp=1<<50;ACp=1<<54;H0p=1<<75;A0p=1<<78;ABp=1<<50;A8p=1<<24;A4p=1<<40;ALp=1<<55;A3p=1<<37;H4p=55000000;AP4=4000000;ASp=1000000;AOp=1024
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
def _xs32(x):x^=(x<<13)&F;x^=x>>17;return(x^(x<<5))&F
def mh(m):return(lambda w:rd(m,w)),(lambda a,v:wr(m,a,v)),(lambda b,i:r3(m,b,i)),(lambda b,i,v:w3(m,b,i,v)),(lambda b,i:r6(m,b,i)),(lambda b,i,v:w6(m,b,i,v))
def r0s(M,c,a,e,A,E,d):g=lambda b,i:r3(M,b,i);f=g(0,c-4);j=g(2,c-4);h=g(4,c-4);k=g(6,c-4);x=(f+j+S1(e)+H(e,g(2,c-2),g(2,c-3)))&F;y=(h+k+S1(E)+H(E,g(6,c-2),g(6,c-3)))&F;return(-f+S0(a)+J(a,g(0,c-2),g(0,c-3)))&F,x,(y-x+d)&F,(-h+S0(A)+J(A,g(4,c-2),g(4,c-3)))&F
def wds(M,u):g=lambda b,i:r3(M,b,i);return((s1(g(12,u-2))-s1(g(8,u-2)))+(g(12,u-7)-g(8,u-7))+_D[u-16]+(s0(g(12,u-15))-s0(g(8,u-15))))&F
def c2s(M,t):g=lambda b,i:r3(M,b,i);a=t-12;d=wds(M,t);p,x,c,r=r0s(M,a,g(0,a-1),g(2,a-1),g(4,a-1),g(6,a-1),d);return p,(x+K[t])&F,c,(c+r-p)&F,d,r
def s2s(M,t,x):q=lambda b,i,v:w3(M,b,i,v);p,d,c,_,e,r=c2s(M,t);a=t-12;q(2,a,x);w=(x-d)&F;q(8,t,w);q(0,a,(x+p)&F);E=(x+c)&F;q(6,a,E);q(12,t,(w+e)&F);q(4,a,(E+r)&F)
def b10(b,c,d,e,a,f):return((f-c)-S1(a)-H(a,e,d)-K[11])&F,(a-b)&F
def f26(A,B,C,D,s,t,E,G,I,L,M,u,v,N,O,n,P,f,Q,R,o,p,S,T,w,l,a,g):
 q=(O+s0(l)+w)&F;c=(n+s0((l+D9)&F)+((w+D8)&F))&F;b=(o+q)&F;h=(p+c)&F;e=(b+S)&F
 if e!=((h+T)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 m=(D+b)&F;d=(M+h)&F;x=(P+s0(a)+l)&F;i=(f+s0((a+D10)&F)+((l+D9)&F))&F;b=(E+S1(m)+H(m,s,t)+K[25]+x)&F;h=(N+S1(d)+H(d,u,v)+K[25]+i)&F;y=(b+S0(e)+J(e,A,B))&F
 if y!=((h+S0(e)+J(e,G,I))&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 r=(C+b)&F;j=(L+h)&F;z=(s1(q)+Q+s0(g)+a)&F;k=(s1(c)+R+s0((g+D11)&F)+((a+D10)&F))&F;b=(t+S1(r)+H(r,m,s)+K[26]+z)&F
 if b!=((v+S1(j)+H(j,d,u)+K[26]+k)&F):return 0,0,0,0,0,0,0,0,0,0,0,0
 return 1,q,c,x,i,z,k,e,y,m,r,b
def ccs(M):
 _,_,g,q,_,_=mh(M)
 for i in R(8,16):q(12,i,(g(8,i)+_D[i])&F)
 if((s0(g(12,12))-s0(g(8,12)))&F)!=((-D11)&F):return 0
 for i in R(4):q(10,i,g(8,12+i));q(14,i,g(12,12+i))
 _bwd_sram(M,0,2,10,16,18,4,12);_bwd_sram(M,4,6,14,20,22,4,12);l=g(18,0);t=g(18,1);a=g(22,0);b=g(22,1)
 if((l>>30)&1)or a!=(l^_D[8])or b!=((t-S1(l)+S1(a)+_D[9])&F):return 0
 x=t^b;c=0
 for d in R(32):c+=(x>>d)&1
 if c!=8:return 0
 s2s(M,16,TP[0]);s2s(M,17,TP[1]);return 1 if((g(4,4)-g(0,4))&F)==0xFCFF0000 and((g(6,4)-g(2,4))&F)==256 and g(4,5)==g(0,5)and((g(6,5)-g(2,5))&F)==0x807D6401 else 0
def stage0_core_sram(M,f,ntry=1<<50,Hc=HCp,ac=ACp):
 b=0;c=0;s=(f&F)|1;d=0;g=(79691776,0xd6b97c05,0x3ffc0020,268042016);h=(0x3c3e0000,0xd9c368f8,0,0xf0000000)
 while d<ntry:
  if b+1>Hc or c+8192>ac:return 0,b,c
  b+=1;c+=8192
  for i in R(4):s=_xs32(s);a=s;s=_xs32(s);e=s;s=_xs32(s);w3(M,0,i,a);w3(M,2,i,e);w3(M,4,i,(a+g[i])&F);w3(M,6,i,(e+h[i])&F);w3(M,8,12+i,s)
  if ccs(M):return 1,b,c
  d+=1
 return 0,b,c
def stage0a_sram(M,sd,ntry=1<<50,Hc=H0p,ac=A0p):
 O=0;r=0;s=(sd&F)|1;_,_,g,q,_,_=mh(M)
 def c():return 0,O,r
 def e(s):
  nonlocal r
  if r+s>ac:return 1
  r+=s;return 0
 if e(512):return c()
 U=g(Y,6);V=g(Y,7);x=g(Y+1,0);k=g(Y+1,1);W=g(Y+1,2);X=g(Y+1,3);Z=g(Y+1,4);r2=g(Y+1,5);a2,a3=b10(U,V,x,k,W,X)
 for fi in R(2):
  j=0
  while j<16:
   if e(512):return c()
   s=_xs32(s)
   if(F8(s)if fi==0 else F9(s)):q(36+(fi<<1),j,s);j+=1
 j=0
 while j<16:
  if e(512):return c()
  s=_xs32(s);l=(s&(r2^F))|(Z&r2);w1=(a2-l)&F
  if F1(w1):
   Q=(a3-S1(k)-H(k,x,l)-K[10])&F
   while 1:
    if e(512):return c()
    s=_xs32(s);E=(s&((1<<30)^F))|(l&(1<<30));w0=(Q-E)&F
    if F0(w0):q(40,j,w0);q(42,j,w1);j+=1;break
 if e(2048):return c()
 for i in R(4):w=g(36+(i<<1),0);q(8,8+i,w);q(12,8+i,(w+_D[8+i])&F);q(12,12+i,(g(8,12+i)+_D[12+i])&F)
 s2s(M,16,TP[0]);s2s(M,17,TP[1]);tr=0
 while tr<ntry:
  d=0;f=1
  while d>=0:
   if f:
    if e(4096):return c()
    t=18+d;a=t-12;o=d+d+d;em=C0[o];ev=C0[o+1];ed=C0[o+2];gv,_,S,z,B,_=c2s(M,t);h=1
    if d>0 and(B or z or(t<22 and((g(12,t-5)-g(8,t-5)+_D[t-14]+s0(g(12,t-13))-s0(g(8,t-13)))&F))):h=0
    if h:
     T,dv=_am(S,ed)
     if T<0 or((dv^ev)&T&em):h=0
    if h and d==0:
     pm,pv=_am(z,1<<30)
     if pm<0:h=0
     else:e7=g(2,5);a7=g(0,5);fm=em|524320|T;fv=ev|(e7&524320)|dv;q(30,0,0x45010400|pm);q(30,1,(1<<30)|pv|(a7&0x45010000)|(((a7>>21)&1)<<10))
    elif h:fm=em|T;fv=ev|dv
    if h and d<5:
     I=wds(M,t+1)
     if d>0 and I:h=0
    else:I=0
    if not h:d-=1;f=0;continue
    CD=(g(4,a-3)+g(6,a-3)-g(0,a-3)-g(2,a-3)+I)&F if d<5 else 0;CN=(g(0,a-3)-g(4,a-3))&F if d<5 else 0
    for i,v in _E((_C0L[d],(~fm)&F,fv,gv,S,CD,CN,z)):q(24+d,i,v)
    f=0
   if e(64):return c()
   rm=g(24+d,0)
   if rm<=0:d-=1;continue
   if e(4096):return c()
   q(24+d,0,rm-1);t=18+d;a=t-12;s=_xs32(s);u=(s&g(24+d,1))|g(24+d,2);gv=g(24+d,3);S=g(24+d,4);n=1
   if d<5:
    p=(u+gv)&F
    if d==0 and((p&g(30,0))!=g(30,1)or(((p>>7)^(p>>19))&1)!=1 or(((p>>9)^(p>>18))&1)!=1):n=0
    if n:
     v=(u+S)&F;zv=g(24+d,7);qq=(p+zv)&F;du=(g(24+d,5)+S1(v)+H(v,g(6,a-1),g(6,a-2))-S1(u)-H(u,g(2,a-1),g(2,a-2)))&F
     if((du+(S0(qq)-S0(p)if d==0 else 0)+J(qq,g(4,a-1),g(4,a-2))-J(p,g(0,a-1),g(0,a-2))+g(24+d,6))&F)!=0:n=0
     if n:
      p1,_,G,r1=r0s(M,a+1,p,u,qq,v,wds(M,19)if d==0 else 0);o1=d+d+d+3;m1,_=_am((G+r1-p1)&F,0);m2,v2=_am(G,C0[o1+2])
      if m1<0 or m2<0 or((v2^C0[o1+1])&m2&C0[o1]):n=0
   if not n:continue
   if e(1024):return c()
   s2s(M,t,u)
   if d<5:d+=1;f=1;continue
   if e(2048):return c()
   def P(b):return g(b,11),g(b,10),g(b,9),g(b,8)
   a0,Q,c0,d0=P(0);E,f0,g0,h0=P(2);a1,b1,G,I=P(4);l,f1,g1,h1=P(6);k0=(s1(g(8,22))+g(8,17))&F;y=(s1(g(12,22))+g(12,17))&F;k5=(s1(g(8,23))+g(8,18))&F;A=(s1(g(12,23))+g(12,18))&F;n0=g(8,19);n1=g(12,19);C=(h0+S1(E)+H(E,f0,g0)+K[24])&F;D=(h1+S1(l)+H(l,f1,g1)+K[24])&F;q0=(S0(a0)+J(a0,Q,c0))&F;q1=(S0(a1)+J(a1,b1,G))&F
   if((D+y+q1+T9+D8-C-k0-q0)&F)!=0:continue
   for mi in R(128):
    if e(1024):return c()
    s=_xs32(s);i0=s&15;w8=g(36,(s>>4)&15);w9=g(38,(s>>8)&15);L=g(40,i0);N=g(42,i0)
    if not f26(a0,Q,c0,d0,E,f0,g0,a1,b1,G,I,l,f1,g1,k0,y,k5,A,n0,n1,C,D,q0,q1,w8,w9,L,N)[0]:continue
    if O+2>Hc or e(8192):return c()
    q(8,8,w8);q(8,9,w9);q(8,10,L);q(8,11,N);m=23
    while m>=16:q(8,m-16,(g(8,m)-s1(g(8,m-2))-g(8,m-7)-s0(g(8,m-15)))&F);m-=1
    _bwd_sram(M,0,2,8,16,19,16,0)
    for i in R(4):q(Y,i,g(16,3-i));q(Y,4+i,g(19,3-i))
    for i in R(16):q(12,i,(g(8,i)+_D[i])&F)
    _comp39_sram(M,Y,8,Y+5,Y+10);_comp39_sram(M,Y,12,Y+5,Y+11);O+=2
    if rd(M,Y+10)==rd(M,Y+11):return 1,O,r
  tr+=1
 return c()
def i0s(M,B):
 u=0
 for r in R(32):
  x=B&(r6(M,0,r)>>32);x^=x>>16;x^=x>>8;x^=x>>4;x^=x>>2;x^=x>>1
  if x&1:u|=1<<r
 return u
def advice_b8b_sram(M,ac=A8p):
 k=0;_,_,g,p,G,P=mh(M)
 def d():return 0,0,k
 def e(s):
  nonlocal k
  if k+s>ac:return 1
  k+=s;return 0
 if e(2048):return d()
 for r in R(32):P(0,r,1<<(32+r))
 for c in R(32):
  if e(1024):return d()
  v=s0(1<<c)
  for r in R(32):
   if(v>>r)&1:P(0,r,G(0,r)|(1<<c))
 for h in R(32):
  if e(2048):return d()
  a=h
  while a<32 and not((G(0,a)>>h)&1):a+=1
  m=G(0,a);y=G(0,h);P(0,h,m);P(0,a,y)
  for r in R(32):
   if r!=h and((G(0,r)>>h)&1):P(0,r,G(0,r)^m)
 J=142874118;t=1028
 if e(1024):return d()
 z=i0s(M,t);u=0
 for b in R(32):
  if not((J>>b)&1):
   if e(1024):return d()
   F=(1<<b)|(4 if b==19 else(1024 if b==31 else(2 if b==29 else 0)));p(8,u,F);p(11,u,i0s(M,F));u+=1
 w=(t^z)&31
 for r in R(5):
  if e(1024):return d()
  n=((w>>r)&1)<<24
  for c in R(24):
   if((g(8,c)^g(11,c))>>r)&1:n|=1<<c
  p(14,r,n)
 A=0;r=0
 for c in R(24):
  if r>=5:break
  if e(512):return d()
  q=-1
  for f in R(r,5):
   if(g(14,f)>>c)&1:q=f;break
  if q>=0:
   m=g(14,q);y=g(14,r);p(14,r,m);p(14,q,y)
   for f in R(5):
    if f!=r and((g(14,f)>>c)&1):p(14,f,g(14,f)^m)
   p(15,r,c);A|=1<<c;r+=1
 B=t;C=z
 if e(640):return d()
 for l in R(5):
  o=g(15,l)
  if(g(14,l)>>24)&1:B^=g(8,o);C^=g(11,o)
 x=0
 for c in R(24):
  if not((A>>c)&1):
   if e(512):return d()
   H=g(8,c);I=g(11,c)
   for l in R(5):
    o=g(15,l)
    if(g(14,l)>>c)&1:H^=g(8,o);I^=g(11,o)
   p(16,x,H);p(19,x,I);x+=1
 for j in R(19):
  if e(1024):return d()
  D=g(16,j);E=g(19,j)
  for i in R(j):D^=g(16,i);E^=g(19,i)
  p(U+18,j,D);p(U+21,j,E)
 return B,C,k
def c1s(s,i,v,x,u,d,w,e,f):
 h=v&1;n=(v>>1)&1;a=(v>>2)&1;g=s-1;b=0;k=0
 for j in R(6):
  if((_CC[j]>>s)&1)and _CA[j]<i<=_CB[j]:b|=((v>>(3+k))&1)<<j;k+=1
 o=(u>>i)&1;p=(d>>i)&1;q=(w>>i)&1;r=(e>>i)&1;Y=p^x^h;l=(q|x)if((TA[0]>>i)&1)else(q&x);m=r if((TE[0]>>i)&1)else Y
 if not(1^l^m^n^((f>>i)&1)):return -1
 W=o^x^a
 for j in R(6):
  if((_CC[j]>>s)&1)and _CB[j]==i:
   c=(b>>j)&1;y=(1^c)if j<2 else(c if j==2 else((c^g)if j<5 else(1^c^g)))
   if W!=y:return -1
 if i==30 and(W!=(0 if s else 1)or(Y^r)!=0):return -1
 if i==31 and s and W!=(1 if g else 0):return -1
 t=((x&h)|((x|h)&p))|((((1^l)&m)|((1^l^m)&n))<<1)|(((x&a)|((x|a)&(1^o)))<<2);k=0
 for j in R(6):
  if((_CC[j]>>s)&1)and _CA[j]<i+1<=_CB[j]:t|=(W if _CA[j]==i else((b>>j)&1))<<(3+k);k+=1
 return t
def advice_k4dp_sram(M,nc=16,K=2048,nl=256,ac=A4p):
 d=0;a=0;r,w,_,_,G,P=mh(M);sw=s1(TW[3])
 def e(s):
  nonlocal d
  if d+s>ac:return 1
  d+=s;return 0
 for c in R(nc):
  g=CS_[c]
  for C in R(12288):
   if e(12):return a,d
   w(C,0)
  for j in R(K):
   if e(512):return a,d
   n=r3(M,A3B,j);V=F1((KW1-n)&F)
   if not V:continue
   D=(n+KC1)&F;f=(KCA-J(TA[1],TA[0],n))&F;L=(f-(C17-H(TE[1],TE[0],D)))&F;E=(-L-sw)&F;N=E&Z7;p=0
   while p<24 and G(U+12,p)!=N:p+=1
   if p>=24:continue
   for s in R(3):
    if e(128):return a,d
    o=12288;O=12416;t=0
    for h in R(6):
     if((_CC[h]>>s)&1)and _CA[h]<32<=_CB[h]:t+=1
    for v in R(1<<(3+t)):
     if e(32):return a,d
     P(o,v,1)
    i=31
    while i>=11:
     if e(128):return a,d
     t=0
     for h in R(6):
      if((_CC[h]>>s)&1)and _CA[h]<i<=_CB[h]:t+=1
     for v in R(1<<(3+t)):
      if e(1024):return a,d
      m=0;A=c1s(s,i,v,0,E,f,n,D,g);B=c1s(s,i,v,1,E,f,n,D,g)
      if A>=0:m+=G(o,A)
      if B>=0:m+=G(o,B)
      P(O,v,m)
     o,O=O,o;i-=1
    P(12544,0,0);u=1
    while u>0:
     if e(1024):return a,d
     u-=1;Q=G(12544,u);z=Q>>16;v=(Q>>4)&Z6;i=Q&15
     if i==11:
      b=G(o,v)
      if b:y=(p<<11)+z;S=((b<<6)+(b<<5)+(b<<2))if V==1 else((b<<5)+(b<<4)+(b<<2));P(0,y,G(0,y)+S)
     else:
      for x in(0,1):
       nv=c1s(s,i,v,x,E,f,n,D,g)
       if nv>=0:P(12544,u,((z|(x<<i))<<16)|(nv<<4)|(i+1));u+=1
  T=a
  for b_ in R(3):
   if a>=25:break
   q=0;X=AB+(a<<4)
   if e(256):return a,d
   for w_ in R(16):w(X+w_,W)
   for l in R(nl):
    k=0;I=-1
    for y in R(49152):
     if e(32):return a,d
     Z=G(0,y)
     if Z>k:k=Z;I=y
    if I<0:break
    if e(64):return a,d
    P(0,I,0);q+=k;C=X+(l>>4);Y=(l&15)<<4;w(C,(r(C)&~(Z4<<Y))|(I<<Y))
   if b_>0 and q<2200000000:break
   a+=1
  w3(M,400,c,((a-T)<<5)|T)
 return a,d
def s0r(i):
 m=(1<<((i+7)&31))|(1<<((i+18)&31))
 if i<29:m|=1<<(i+3)
 return m
def prs(M,nw,g,h,q,d,H,i,ac,u,U=0):
 r,w,_,p,G,P=mh(M);c=(1<<g)-1;I=(1<<64)-1
 def e():return nw,i,u,0
 def f(s):
  nonlocal u
  if u+s>ac:return 1
  u+=s;return 0
 for t in R(g):
  if f(4096):return e()
  v=G(q,t)
  if v==0:c&=~(1<<t);continue
  for k in R(nw):
   if G(d,k)==v:p(q+16,t,k);c&=~(1<<t);break
 while c:
  l=0
  for t in R(g):
   if not((c>>t)&1):continue
   if f(1024):return e()
   B=r(h+t)
   if B==0:c&=~(1<<t);continue
   j=B&(-B);C=B^j
   if C==0:p(q+16,t,cz2(j));c&=~(1<<t);l=1
   else:
    o=C&(-C)
    if(C^o)==0:
     y=cz2(j);z=cz2(o);p(H,i,(y<<4)|(z<<14));i+=1;P(d,nw,G(d,y)^G(d,z));p(q+16,t,nw);c&=~(1<<t);n=j|o;L=1<<nw
     for O in R(g):
      if(c>>O)&1:
       A=r(h+O)
       if(A&n)==n:w(h+O,(A^n)|L)
     nw+=1;l=1
  if l:continue
  if U:
   for t in R(g):
    if not((c>>t)&1):continue
    if f(64):return e()
    v=G(q,t)
    for a in R(nw):
     if f(4096):return e()
     S=G(d,a)
     if not S:continue
     V=v^S
     for b in R(a+1,nw):
      if((M[d+(b>>2)]>>((b&3)<<6))&I)==V:p(H,i,(a<<4)|(b<<14));i+=1;P(d,nw,v);p(q+16,t,nw);c&=~(1<<t);nw+=1;l=1;break
     if l:break
    if l:break
   if l:continue
  if f(512):return e()
  Q=0
  for t in R(g):
   if(c>>t)&1:Q|=M[h+t]
  m=0;J=0;K=1;x=Q
  while x:
   if f(256):return e()
   j=x&-x;x^=j;D=0
   for t in R(g):
    if(c>>t)&1 and M[h+t]&j:D|=1<<t
   if m>=1 and(D&D-1)==0:continue
   E=x
   while E:
    if f(1024):return e()
    o=E&-E;E^=o;N=0;F=D
    while F:
     T=F&-F;F^=T
     if M[h+cz2(T)]&o:N+=1
    if N>m:m=N;J=j;K=o
  if f(1024):return e()
  y=cz2(J);z=cz2(K);p(H,i,(y<<4)|(z<<14));i+=1;P(d,nw,G(d,y)^G(d,z));n=J|K;L=1<<nw
  for t in R(g):
   if(c>>t)&1:
    A=r(h+t)
    if(A&n)==n:w(h+t,(A^n)|L)
  nw+=1
 return nw,i,u,1
def advice_slp_sram(M,ac=ALp):
 b=0;_,w,g,p,G,P=mh(M);D=0;z=0;c=n2=n3=0
 def o():return c,n2,n3,b
 def d(s):
  nonlocal b
  if b+s>ac:return 1
  b+=s;return 0
 if d(256):return o()
 for wa in R(16):w(wa,0)
 def q(u,H,y):
  for k in R(D):
   a=g(0,k);b=m32(a)
   if(u>>b)&1:u^=a;H^=G(4,k);y^=(z>>k)&1
  return u,H,y
 def h(u,H,y):
  nonlocal D,z;u,H,y=q(u,H,y)
  if u:
   e=D
   while e>0 and g(0,e-1)<u:p(0,e,g(0,e-1));P(4,e,G(4,e-1));z=(z&~(1<<e))|(((z>>(e-1))&1)<<e);e-=1
   p(0,e,u);P(4,e,H);z=(z&~(1<<e))|(y<<e);D+=1
 if d(32768):return o()
 for i in(9,12,18,23,27):h(s0r(i),0,0)
 h(s0r(2)^s0r(19),0,1);h(s0r(10)^s0r(31),0,1);h(s0r(1)^s0r(29),0,0)
 for j,ui in((0,26),(1,28),(2,30),(3,31)):h(1<<ui,1<<(26+j),0)
 E=63|(1<<26);A=0;ed=0;B=30;r=0;bz=142873088
 if d(1024):return o()
 for i in R(30):P(12,i,(1<<25)if i==26 else 0)
 F=1
 while F and D<32:
  F=0
  for i in R(30):
   if D>=32:break
   if d(8192):return o()
   eq=s0r(i)^(1<<i);T=0 if i<5 else(1<<(i-5))
   if not((E>>i)&1):
    O,fs,fc=q(eq,0,0)
    if O==0:P(12,i,fs^T);A=(A&~(1<<i))|(fc<<i);E|=1<<i;ed|=1<<i;F=1
   if(E>>i)&1:
    L=G(12,i);N=(A>>i)&1
    if not((ed>>i)&1):h(eq,T^L,N);ed|=1<<i;F=1
    if i+1<30 and not((E>>(i+1))&1):
     if(bz>>i)&1:P(20+r,0,2|(B<<2)|(N<<9));P(20+r,1,T);P(20+r,2,L);P(20+r,3,0);r+=1;P(12,i+1,1<<B);B+=1;E|=1<<(i+1);F=1
     else:
      O,Y,Z=q(1<<i,0,0)
      if O:
       O,a3,a4=q(s0r(i),0,0)
       if O==0:Y=a3^T^L;Z=a4^N
      if O==0:P(20+r,0,(1 if L==0 and N==0 else 3)|(B<<2)|(Z<<9)|(N<<10));P(20+r,1,T);P(20+r,2,Y);P(20+r,3,0 if L==0 and N==0 else L);r+=1;P(12,i+1,1<<B);B+=1;E|=1<<(i+1);F=1
 nw=30
 if d(1024):return o()
 for i in R(30):P(48,i,1<<i)
 def mk(I):
  J=I&Z0
  for a in R(30,B):
   if(I>>a)&1:J|=1<<g(36,a)
  return J
 for oi in R(r):
  if d(1024):return o()
  hd=G(20+oi,0);kd=hd&3;os=(hd>>2)&127;c1=(hd>>9)&1;c2=(hd>>10)&1;Q=G(20+oi,1);S=G(20+oi,2);a0=G(20+oi,3);K=0
  for I in(Q,S,a0):
   if I:P(180,K,I);w(500+K,mk(I));K+=1
  nw,c,b,C=prs(M,nw,K,500,180,48,200,c,ac,b,1)
  if not C:return 0,0,0,b
  if d(4096):return 0,0,0,b
  w0=g(196,0);w1=g(196,1)
  if kd<3:p(200,c,kd|(c1<<3)|(w0<<4)|(w1<<14));c+=1;P(48,nw,1<<os);p(36,os,nw);nw+=1
  else:
   w2=g(196,2);p(200,c,1|(c1<<3)|(w0<<4)|(w1<<14));a2=nw;P(48,nw,0);c+=1;nw+=1;sx=Q^S;wx=-1
   for k in R(nw):
    if G(48,k)==sx:wx=k;break
   if wx<0:p(200,c,(w0<<4)|(w1<<14));wx=nw;P(48,nw,sx);c+=1;nw+=1
   p(200,c,1|(c1<<2)|(c2<<3)|(wx<<4)|(w2<<14));wc_=nw;P(48,nw,0);c+=1;nw+=1;p(200,c,2|(a2<<4)|(wc_<<14));P(48,nw,1<<os);p(36,os,nw);c+=1;nw+=1
 uc=0
 for v in R(32):
  if d(2048):return 0,0,0,b
  _,us,y=q(1<<v,0,0);P(180,v,us);w(500+v,mk(us));uc|=y<<v
 nw,c,b,C=prs(M,nw,32,500,180,48,200,c,ac,b,1)
 if not C or d(2048):return 0,0,0,b
 for v in R(32):p(240,v,(g(196,v)<<1)|((uc>>v)&1))
 for i in R(23):P(48,i,1<<i)
 for t in R(24):P(180,t,PT[t]);w(500+t,PT[t])
 _,n2,b,C=prs(M,23,24,500,180,48,260,0,ac,b,1)
 if not C or d(1024):return o()
 for t in R(24):p(280,t,g(196,t))
 for x in R(3):
  ni=5 if x==2 else 4;sz=1<<ni;K=24 if x==2 else 16;no=11 if x==0 else(7 if x==1 else 5);gb_=300+(x<<5);a1=gb_+24;nd=0;cm=0
  for l in R(no):
   if d(1024):return o()
   f=0
   for r_ in R(K):
    if x==0:vl=((CS_[r_]-9240596)>>5)&Z7
    elif x==1:vl=g(400,r_)
    else:X=(-G(U+12,r_))&Z7;vl=((X>>1)&1)|(((X>>2)&1)<<1)|(((X>>3)&1)<<2)|(((X>>7)&1)<<3)|(((X>>9)&1)<<4)
    if(vl>>l)&1:f|=1<<r_
   f^=(f&0x55555555)<<1;f^=(f&858993459)<<2;f^=(f&252645135)<<4;f^=(f&16711935)<<8
   if ni==5:f^=(f&Z4)<<16
   f&=(1<<sz)-1;cm|=(f&1)<<l;mm=f&~1;p(404,l,mm);nd|=mm
  if d(4096):return o()
  a=sz-1
  while a>0:
   if((nd>>a)&1)and(a&(a-1)):nd|=1<<(a^(a&(-a)))
   a-=1
  m=ni;n=0
  for i in R(ni):p(408,1<<i,i);P(48,i,1<<i)
  for a in R(1,sz):
   if((nd>>a)&1)and(a&(a-1)):W=a&(-a);p(gb_,n,1|(g(408,W)<<4)|(g(408,a^W)<<14));n+=1;p(408,a,m);P(48,m,1<<m);m+=1
  for l in R(no):
   if d(1024):return o()
   mm=g(404,l);J=0
   for a in R(1,sz):
    if(mm>>a)&1:J|=1<<g(408,a)
   P(180,l,J);w(500+l,J);p(196,l,Z4)
  m,n,b,C=prs(M,m,no,500,180,48,gb_,n,ac,b,0)
  if not C or d(512):return o()
  for l in R(no):V=g(196,l);p(a1,l,(Z4<<1)|((cm>>l)&1)if V==Z4 else((V<<1)|((cm>>l)&1)))
  p(402,x,n);n3+=n
 return o()
def stage0b_sram(M,E,nt=2,ne=4096,ac=ABp):
 if ac<256:return 0,0,0,0
 _,_,a,e,_,_=mh(M);b=256;g=0;h=0;c=0;d=0;s=(E&F)|1
 while d<nt:
  if b+16384>ac:return h,c,g,b
  for j in R(4):
   if d==0:v=a(8,12+j)
   else:s=_xs32(s);v=s
   e(9,j,v);e(10,j,(v+_D[12+j])&F)
  y=a(9,0)
  if((s0((y+_D[12])&F)-s0(y))&F)!=((-D11)&F):b+=256;d+=1;continue
  _bwd_sram(M,0,2,9,11,13,4,12);_bwd_sram(M,4,6,10,15,17,4,12);l=a(13,0);t=a(13,1);p=a(13,2);G=a(13,3);r=a(17,0);k=a(17,1);I=a(17,2);b+=4096
  if((l>>30)&1)==0 and r==(l^_D[8])and k==((t-S1(l)+S1(r)+_D[9])&F):
   n=(t^k)&F;z=0
   for L in R(32):z+=(n>>L)&1
   if z==8:
    N=((I-p)-(S1(k)-S1(t))-_D[10])&F;A=0;u=0;m=0
    while 1:
     if((H(k,r,u)-H(t,l,u))&F)==N:m=u;A=1;break
     u=(u-n)&n
     if u==0:break
    b+=8192
    if A:
     for j in R(3,-1,-1):e(11,j+4,a(11,j))
     for j in R(3,-1,-1):q=a(11,j+3);e(11,j,(a(13,j)-a(11,j+4)+S0(q)+J(q,a(11,j+2),a(11,j+1)))&F)
     O=a(11,0);P=a(11,1);B=a(11,2);C=a(11,3);D=(C-S0(B)-J(B,P,O))&F;Q=(G-C-D-S1(p)-H(p,t,l)-K[11])&F;o=n^F;S=(0x9E3779B9&o)|(o&(-o));f=0;w=0;i=0
     while i<ne:
      if b+256>ac:return h,c,g,b
      x=((w|m)-D)&F
      if F1((Q-x)&F):f+=1
      w=((w|n)+S)&o;b+=256;i+=1
     if b+256>ac:return h,c,g,b
     b+=256
     if f>g:
      g=f;h=m;c=n
      for j in R(4):e(Y,j,a(9,j));e(Y,4+j,a(11,j));e(Y+1,j,a(13,j))
      e(Y+1,4,m);e(Y+1,5,n)
  d+=1
 return h,c,g,b
def startup_sram(M,b,ac=ASp):
 a=0
 for j in R(16):
  if a+64>ac:return a
  wr(M,Y+j,0);a+=64
 for j in R(6):
  if a+64>ac:return a
  wr(M,U+12+j,rd(b,U+12+j));a+=64
 return a
def stage123_sram(M,B0,u0,L,N,p1=1<<19,O=1,ps=0,p2=0,ac=A3p):
 r,w,g,p,G,_=mh(M);C=pk=t=0
 def a():return pk,t,C
 def d(s):
  nonlocal C
  if C+s>ac:return 1
  C+=s;return 0
 for tg in R(32):
  if d(2048):return a()
  bc=0
  for ss in R(25):
   for e in R(5):
    if(tg>>e)&1:bc|=1<<(5+e+(ss<<3)+(ss<<1))
  w(TB+tg,bc)
 B=B0;u=u0
 if p1:
  for x in R(KB):
   if d(12):return a()
   w(x,0)
 for m in R(p1):
  if d(512):return a()
  if m:tz=cz(m&-m);B^=g(L,tz);u^=g(N,tz)
  Q=(B-u)&F;D=(Q>>5)&Z1;q=(Q>>26)&15;bk=D&Z5;uw=M[UB+bk];h=0
  while h<25 and((uw>>(((h<<3)+(h<<1))+5))&31)!=0:h+=1
  if h<25:
   cr=Q^u^B;u5=((cr>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4);tm=(D>>14)^((q<<2)+q);i=(tm>>5)+(tm&31)
   if i>=31:i-=31
   M[UB+bk]=uw|((((i+1)<<5)|u5)<<((h<<3)+(h<<1)));T=1<<(D&255);V=D>>8;M[B1+V]|=T;M[B2+((V+((q<<8)|q))&Z6)]|=T;M[B3+((V+((q<<7)|q))&Z7)]|=T;pk+=1
 if O:
  for x in R(KB,AB):
   if d(12):return a()
   w(x,0)
  b=KB;ab=AB
  for S in R(25):
   for l in R(256):
    if d(512):return a()
    v=(r(ab+(l>>4))>>((l&15)<<4))&Z4
    if v!=Z4:
     al=v&Z7;k=v>>11;n_=(-G(U+12,k))&Z7;sm=al+n_;y=1<<l
     for e in R(11):
      if(al>>e)&1:w(b+e,r(b+e)|y)
      if(sm>>e)&1:w(b+11+e,r(b+11+e)|y)
     if(sm>>11)&1:w(b+22,r(b+22)|y)
     Z=0
     for K in(1,2,3,7,9):
      if(n_>>K)&1:w(b+23+Z,r(b+23+Z)|y)
      Z+=1
     w(b+28,r(b+28)|y)
   b+=29;ab+=16
 P=s1(TW[3])
 if p2:
  for x in R(A3B,A3B+256):
   if d(12):return a()
   w(x,0)
  if d(128):return a()
  for c in R(12):w(U+c,0)
  for pw in R(2):
   if pw==1:
    E=0
    for c in R(192):
     if d(64):return a()
     w_=r(U+(c>>4));n=(c&15)<<4;f=(w_>>(n+9))&127;w(U+(c>>4),(w_&~(Z4<<n))|(((f<<9)|E)<<n));E+=(f+7)>>3
    if d(64):return a()
    for I in R(6):w(Y+20+I,0)
   for mk in R(ps,ps+p2):
    if d(1024):return a()
    W=EB1&R2;K=0
    for S in R(32):
     if not((R2>>S)&1):
      if(mk>>K)&1:W|=1<<S
      K+=1
    X=(W-KC1)&F
    if F1((KW1-X)&F):
     a0=(KCA-J(TA[1],TA[0],X))&F;a1=(a0-(C17-H(TE[1],TE[0],W)))&F;K_=(-a1-P)&F;h2=K_>>30;k3=K_&Z0;z=k3>>11;a2=k3&Z7;ti=0 if z==HK[0]else(1 if z==HK[1]else 2)
     if ti<2:
      k=0
      while k<24 and G(U+12,k)!=a2:k+=1
      if k<24:
       c=((ti<<6)+(ti<<5)+(k<<2))+h2;n=(c&15)<<4;A=r(U+(c>>4));mp=(A>>n)&Z4
       if pw==0:f=(mp>>9)+1;w(U+(c>>4),(A&~(Z4<<n))|((f<<9)<<n));t+=1
       else:E=mp&511;I=Y+20+(c>>5);o=(c&31)<<3;v=r(I);j=(v>>o)&255;p(A3B+E+(j>>3),j&7,X);w(I,(v&~(255<<o))|(((j+1)&255)<<o))
 return a()
def stage4_sel_sram(M,c,f=Y+16,ac=AP4):
 a=0
 if c==0:
  for h in R(Y,Y+16):
   if a+12>ac:return a
   wr(M,h,0);a+=12
  return a
 if c==1:
  for k in R(15):
   if a+64>ac:return a
   e=r3(M,f,k)
   if e>r3(M,Y,k):w3(M,Y,k,e)
   w6(M,Y+2,k,r6(M,Y+2,k)+e);a+=64
  return a
 for k in R(15):
  if a+64>ac:return a
  d=r3(M,Y,k);g=r6(M,Y+2,k);u=(d+(d>>1)+64)if d<100 else((d+(d>>3)+16)if d<500 else(d+(d>>4)+64));b=(g+(g>>4)+(u<<5)+2048)if g<500000 else(g+(g>>8)+(u<<5)+2048);i=(((b<<8)+(b<<6)+(b<<4)-b)<<47)+u;w3(M,Y+6,k,u);w8(M,Y+8,k,i);a+=64
 return a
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
 B,u,_,_=T.B_;x=[r3(T.M,U+18,j)for j in R(19)];y=[r3(T.M,U+21,j)for j in R(19)];W=4096;o=(1<<W)-1;c=0
 for p in R(128):
  g=[0]*25;h=[0]*5;f=[0]*32;q=p<<12;d=1
  for l in R(W):
   m=q+l
   if m:w=cz(m&-m);B^=x[w];u^=y[w]
   G=(B-u)&F;z=G^u^B
   for i in R(25):
    if(G>>(5+i))&1:g[i]|=d
   A=((z>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4)
   for i in R(5):
    if(A>>i)&1:h[i]|=d
   for i in R(32):
    if(u>>i)&1:f[i]|=d
   d<<=1
  v=g+h+[0]*_N(T.g_)
  for k,t,a,C,b,D in T.g_:r=v[a]^(o if C else 0);s=v[b]^(o if D else 0);v[k]=(r^s)if t==0 else((r&s)if t==1 else(r|s))
  for b,e in _E(T.u_):
   n=v[e>>1]^(o if(e&1)else 0)
   if n!=f[b]:c+=(n^f[b]).bit_count()
 return c
def _tr(i,o=None,a=None,b=None):return{"trial":i,"message_a_hex":a,"message_b_hex":b}|({"observations":o}if o else{})
def n5(a):b,c,d,e,f=(a>>1)&1,(a>>2)&1,(a>>3)&1,(a>>7)&1,(a>>9)&1;n5=1^c^d;return 1|(b<<1)|(c<<2)|(d<<3)|((1^(n5&b))<<4)|(n5<<5)|(1<<6)|(e<<7)|(f<<9)|(((1^f)&(1^(e&n5)))<<10)
def _ral(rq):
 T=_DT();p=[(MP[i]-_D[i])&F for i in R(16)];V=_I(ic(CP,p));X=sum(1 for a in R(7)for b in R(a+1,7)if _P[a][:3]!=_P[b][:3]);Z=sum(1 for nk in T.n_ if n5(nk)==nk);assert V==1 and X==21 and T.pk_==407627 and T.tb==25 and Z==24;a0=[]
 for t in rq["trials"]:
  a1=t["trial"];ob=None
  if a1==0:
   d=T.M;rg=_RR(f"alg|{t['seed']}");a2=_cu5(T);assert a2==0;I=0
   for _ in R(1024):
    bk=rg.randrange(16384);tg=1+rg.randrange(31);uw=d[UB+bk];b1=d[TB+tg];g=(uw^b1)&T.m_;g|=g>>1;g|=g>>2;g|=g>>4;hm=(g^W)&T.sm_;b2=sum((1<<s)for s in R(25)if(hm>>(5+10*s))&1);b3=sum((1<<s)for s in R(25)if((uw>>(10*s+5))&31)==tg)
    if b2==b3:I+=1
   assert I==1024;c=[0]*32224
   for j in R(16):
    w3(c,Y+1,j,p[j]);w3(c,Y+3,j,MP[j])
    if j<8:w3(c,Y,j,CP[j])
   _comp39_sram(c,Y,Y+1,Y+5,Y+10);_comp39_sram(c,Y,Y+3,Y+5,Y+11);a3=_I(rd(c,Y+10)==rd(c,Y+11));ba,be=R1(CP,p);ca,ce=R1(CP,MP)
   def E():
    for j in R(4):
     for q,v in((0,ba),(2,be),(4,ca),(6,ce)):w3(c,q,j,v[16+j])
     w3(c,8,12+j,p[12+j])
   E();J=ccs(c);f=rg.getrandbits(32);_,af,ag=stage0_core_sram(c,f,4,4,1<<20);_,ah,ai=stage0_core_sram(c,f,8,2,10000);E();b4,b5,b6,bq=stage0b_sram(c,f,nt=2,ne=2048);a4=_I(b5==R2 and(b4&R2)==(EB1&R2)and all(r3(c,Y,j)==TW[j]and r3(c,Y,4+j)==TA[j]and r3(c,Y+1,j)==TE[j]for j in R(4))and b6>=1);x,b7,br=stage0a_sram(c,f,ntry=500,Hc=10000,ac=1<<36);r=[r3(c,Y,j)for j in R(8)];u=[r3(c,8,j)for j in R(16)];w=[r3(c,12,j)for j in R(16)];y,b8,b9=stage0a_sram(c,f,ntry=4,Hc=2,ac=2048);a5=_I(J&x and af==4 and ag==32768 and ah==1 and ai==8192 and b7>=2 and _T(r)!=CP and u!=w and c39(r,u)==c39(r,w)and all(((u[z]+_D[z])&F)==w[z]for z in R(16))and(y|b8)==0 and 0<b9<=2048);a6=run_window_py(T,0,8,_V)
   for k in R(15):w3(d,Y+16,k,a6.ev[k])
   ax=stage4_sel_sram(d,0)+stage4_sel_sram(d,1)+stage4_sel_sram(d,2);a7=stage4_sel_sram(c,1,Y+16,100);K=_I(0<ax<=AP4 and 0<a7<=100)
   for k in R(15):
    h=a6.ev[k];D=(h+(h>>1)+64)if h<100 else((h+(h>>3)+16)if h<500 else(h+(h>>4)+64));bb=(h+(h>>4)+(D<<5)+2048)if h<500000 else(h+(h>>8)+(D<<5)+2048);bc=((bb*335)<<47)+D
    if r3(d,Y+6,k)!=D or r8(d,Y+8,k)!=bc:K=0
   aj,ak,bs,bt=T.B_;ay=startup_sram(c,d);al,am,an=advice_b8b_sram(c);az=_I(al==aj and am==ak and an<=A8p and c[U+18:U+24]==d[U+18:U+24]);c[AB:AB+400]=d[AB:AB+400];bd,bf,bg=stage123_sram(c,aj,ak,U+18,U+21,256,1,0xd83d38,64);b0=_I(any(c[w_]for w_ in R(B2))and all((c[w_]&d[w_])==c[w_]for w_ in R(UB)));a8=_I(bd==256 and bf==8 and b0==1 and(c[A3B]&F)==(d[A3B]&F)and c[TB:TB+32]==d[TB:TB+32]and c[KB:KB+725]==d[KB:KB+725]and bg<=A3p and ay==1408);c[A3B:A3B+256]=d[A3B:A3B+256];ao,ap=advice_k4dp_sram(c,1,4,4,1<<28);_,aq=advice_k4dp_sram(c,1,1,256,2048);L=lambda a,l:(a[AB+(l>>4)]>>((l&15)<<4))&Z4;B={L(d,l)for l in R(256)};M=_I(ao>=1 and 0<ap<=1<<28 and 0<aq<=2048 and all(L(c,l)in B for l in R(4))and all(L(c,l)==Z4 for l in R(4,256)))
   for c_ in R(16):w3(c,400,c_,(T.b_[c_]<<5)|T.s_[c_])
   _,_,_,ar=advice_slp_sram(c,4096);bh,bi,bj,at=T.p_;C=[1<<i for i in R(23)]
   for a_,S in T.pg:C.append(C[a_]^C[S])
   a9=sum(1 for t_ in R(24)if C[T.po[t_]]==PT[t_]);G=0;N=0
   def aw(H,o):return((CS_[o]-9240596)>>5)&Z7 if H==0 else((T.b_[o]<<5)|T.s_[o]if H==1 else(((T.n_[o]>>1)&1)|(((T.n_[o]>>2)&1)<<1)|(((T.n_[o]>>3)&1)<<2)|(((T.n_[o]>>7)&1)<<3)|(((T.n_[o]>>9)&1)<<4)))
   for H,(bn,bo)in _E(T.l_):
    bl=5 if H==2 else 4;au=24 if H==2 else 16;bm=(38,21,64)[H]
    for o in R(au):
     vs=[(o>>i)&1 for i in R(bl)]
     for e in bn:op=e&3;va=vs[(e>>4)&1023]^((e>>2)&1);vb=vs[(e>>14)&1023]^((e>>3)&1);vs.append((va^vb)if op==0 else((va&vb)if op==1 else(va|vb)))
     gs=sum((1<<S)for S,oe in _E(bo)if(oe&1 if(oe>>1)==Z4 else(vs[oe>>1]^(oe&1))));ex=aw(H,o);G+=gs==ex;vv,bp=l3(H,o);N+=bp==bm and vv==ex
   O=_I(0<bh<=215 and 0<bi<=71 and 0<bj<=123 and a9==24 and G==56 and 0<at<=ALp and 0<ar<=4096);aa=az&M&O;ab=s13_out_sram(c,[0]*16,p,_L(MP));P=Q=0
   for ad in R(2048):
    m=ad&1;av=0;A=1
    for S in R(1,11):
     n=(ad>>S)&1;A+=1
     if S==6:A+=1+(m==2);m=n if m==0 else(1 if m==1 or n else 2)
     elif S==8:A+=2*(m!=0);m=0 if m==0 else(n if m==1 else(2 if n else 0))
     else:A+=1+(m!=0);av+=m==2;m=(2 if n else 0)if m==0 else((1 if n else 2)if m==1 else 2)
    P=max(P,av);Q=max(Q,A)
   ae=_I(P==7 and Q==31);assert a3&a5&aa&a4&a8&K&ae and ab<=AOp and N==56;ob={"sfs_ok":V,"sfs_sram":a3,"disjoint_21":X,"packed_utab":T.pk_,"mem_bytes":32224*32,"nk5_ok_24":Z,"lut3_ok_56":N,"rec_u5_524k_fails":a2,"swar_ok_1024":I,"csb_2048_ok":ae,"p0a_live_ok":a5,"adv_sram_ok":aa,"p0b_ok":a4,"p13_ok":a8,"p4_exact_ok":K,"s13_aux":ab}
  a0.append(_tr(a1,ob))
 return a0
def _rlp(j):
 _,_,d=_rlv(8,8,1);c=[]
 for t in j["trials"]:
  a=t["trial"];g=h=None;b=None
  if a<_N(d):e,i,f,k=d[a];g=_pk(">32I",*(i+f)).hex();h=_pk(">32I",*(i+k)).hex();b={"tier":e,"f8":_I(F8(f[8])),"f9":_I(F9(f[9])),"f10":_I(F0(f[10])),"f11_tier":F1(f[11])};assert b["f8"]==1 and b["f9"]==1 and b["f10"]==1 and b["f11_tier"]==e
  c.append(_tr(a,b,g,h))
 return c
def _rpy(w):
 T=_DT();b=[];y=w["experiment_id"][-1]=="d"
 for t in w["trials"]:
  c=t["trial"];r=None
  if c==0:
   if not y:m=run_window_py(T,10000,1024,EW);q=t41(1024,m.ev);d=sum(1 for k in R(24)if m.c[k]>q[k]);e=sum(abs(m.c[k]-RO[k])for k in R(24));f=sum(abs(m.ev[k]-RE[k])for k in R(15));assert(d|e|f|m.vf|m.ca)==0 and m.gt1==9 and m.gt2==5;r={"win_id":10000,"n_cvs":1024,"cdiff_l1":e,"ediff_l1":f,"thm41_viol":d,"verif_fail":m.vf,"good_t1":m.gt1,"good_t2":m.gt2,"gates":m.gates(),"thm41_ub":sum(q[k]*OC[k]for k in R(24))}
   else:s=_RR(f"nat|{t['seed']}");g=s.getrandbits;h=g(48);rh=_T(g(32)for _ in R(4));m=run_window_py(T,h,1024,EW,rh=rh);q=t41(1024,m.ev);x=sum(1 for k in R(24)if m.c[k]>q[k]);assert(x|m.vf|m.ca)==0 and m.ok and m.gt1+m.gt2>=1;assert 55000<=m.ev[1]<=76000 and 35000<=m.ev[4]<=50000 and 38000<=m.ev[5]<=55000 and 5000<=m.ev[6]<=8600;i=(50,500,200,10,400,500,100,200,50,50,500,200,50,20,5);a=run_window_py(T,h,32,i,rh=rh);u=t41(32,a.ev);z=sum(1 for k in R(24)if a.c[k]>u[k]);j=_I(all(a.ev[k]<=i[k]for k in R(15)));_,o,v=dc4_drive_sram(T,s,nw=2,wc_=8,ew_=EW,gb_=GE);l=_T(EW[k]+100 for k in R(15));_,A,p=dc4_drive_sram(T,s,nw=4,wc_=16,ew_=EW,gb_=l);n=_I(all(r8(T.M,Y+8,k)<=l[k]for k in R(15)));assert(z|a.vf|v)==0 and a.ca&j&p&n and o==2;r={"nat_cvs":1024,"nat_t1":m.gt1,"nat_t2":m.gt2,"nat_band":m.ev[1],"nat_bmh":m.ev[4],"nat_claw":m.ev[6],"nat_viol":x,"tight_abort":a.ca,"tight_ok":j,"drv_wins":o,"drv_halt":p,"drv_ok":n}
  b.append(_tr(c,r))
 return b
def _sw1(ss_):
 l=_RR(f"w1011|{ss_}");g=l.getrandbits;c,h=b10(TA[2],TA[3],TE[0],TE[1],TE[2],TE[3]);a,b=[],[]
 while _N(a)<16 or _N(b)<16:
  i=(g(32)&(~R2&F))|(EB1&R2);d=(c-i)&F;j=F1(d)
  if(j==1 and _N(a)<16)or(j==2 and _N(b)<16):
   e=(h-S1(TE[1])-H(TE[1],TE[0],i)-K[10])&F
   while 1:
    k=(g(32)&~(1<<30))|(i&(1<<30));f=(e-k)&F
    if F0(f):(a if j==1 else b).append((f,d));break
 return a,b
def _rsm(p):
 eid=p["experiment_id"];d=[];s=_b8b();b=(1,)if eid[-1]=="1" else((0,2,3)if eid[-1]=="3" else((4,6)if eid[-1]=="6" else(5,)));l,m,_=_rlv(32 if 1 in b else 0,48 if 5 in b else 0,0);e,f=(-86.0,-70.0)if b[0]<4 else(-87.0,-71.0);a=2 if _N(b)==1 else 1;k=96 if a==2 else 112
 for t in p["trials"]:
  g=t["trial"];c=None
  if g==0:
   sd=f"{eid}|{t['seed']}";n,o=_sw1(sd);h={f"mode{m_}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m_ in b}
   for ri in R(a):
    u=_s7c(sd if a==1 else f"{sd}|r{ri}",k,b,s,l,m,n,o)
    for m_ in b:i=h[f"mode{m_}"];j=u[f"mode{m_}"];i["hits"]+=j["hits"];i["vf"]+=j["vf"];i["p"]+=j["p"]/a;i["alive"]=max(i["alive"],j["alive"])
   c={"disjoint_cars":7}
   for m_ in b:r=h[f"mode{m_}"];q=round(math.log2(r["p"]),5)if r["p"]>0 else -999.0;assert r["vf"]==0 and r["hits"]>=2 and r["alive"]>=4 and e<=q<=f;c[f"m{m_}_hits"]=r["hits"];c[f"m{m_}_alive"]=r["alive"];c[f"m{m_}_vf"]=r["vf"];c[f"m{m_}_log2"]=q
  d.append(_tr(g,c))
 return d
def main():b=json.load(sys.stdin);e=b["experiment_id"];a=(_ral if e[-1]=="a" else(_rlp if e[-1]=="s" else(_rpy if e[-1]in("y","d")else _rsm)))(b);print(json.dumps({"schema_version":1,"trials":a},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
