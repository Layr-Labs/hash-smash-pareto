"""E7_H941 v14g (_s26/q26, _s2y_pre_oi, s2y CSE, Ff/FB dead-op trim, 4x_P2N, m3 fusion, 106-site ledger): B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|q-b`S1o&0Sc4w#8J&8Q+S_ZG(pmZcPWXrT>#rA<nX9i&R5xtnwEl*{x-at@4)?$ZB<KT7n1T@1Qz#AaAj$t)7S%Rr5wny@>-&7Rp4|M^QUB@?jP!A=Dpbf5gtPI_<=A{uLOk+=dmjq1zMLMZAZx(1^}hAWZP_MdinHENZZ6dN3E8<s6L!qNg8MDvC*9opX0Uj$C?9~tI9yZ_+lXe4)h=WSZKs?`wKg{Y8a_0O+jqazQVPHcoLUfny_o5Vs^tif{mwcj^xHO+;4Q2sm(qrVA8+xo938U4I#a3wA9T&b!d<AbX34z^&Yq3h)i&H0<W8wAi}z(#;pA-$2|?j=s!8fSRP0;xp&KYt^ISKbN`IjbuO54WD!o|A+zJCbf8*_!-m2$AHP&dgzWhCctoHs5nJ@2KfFMxCJ>hJu?zLgafSXuZ~^=X+4ycn8!gRc?v!xY@%r<jhkpay7i@K&5p?$*v+^B$1B6;oM~?N4^huu6lD~p02-QTX$k!YC?Ybr{ZU#`#T~LM0wp)&<<?yc^m}fua0`4ReM~%0MsMr@Hrq<t3U34-k{FRNQAT!|$mPeo-&pI~V*pR$Okc)M!Xid-^0*o-ShSww&&~b}EMgBYSw=bZ7Ofv@jGFLuzc9^m_-Q+fywlgOJH7^zwz&*txPK!0aiuhtFIk|n(-Lfcwbl1IgvmehdHZyIC0UYEcorh*GVI=(_cEcjx4SV)7MNJ^=Yg%>;@ZkmZ|Jf>RiqkikDU<XAQTvPw%-cOUiV?SYE}{-L6D@*2+rnRL;6&=Thw+8Cb3YolPY<3;UICjha5o|K$c3LftLTvEGg91i!Jyst+DY9gxv>)!S6&QC4~v7*n`*gYf$EqgY8=pbCIivfEy+D!*}>)UyL+bBVNG+S?P8%v&PmZM7P<Mmo_2EKslJtL?9KES=T+O}%fa|*4@m{o)}x}SgyG(c+n?+cR$YSC9uk@_)z$8!=`FJr2+FzoaZuZl5rt(!YIh?f$?Fc6G+Zabd~)v8Pc|3QpALj>;)fIs)87&f3>RGl$CR%owVYlwk5lqw^#Rh^tU==CLU7o$R}_T5rlv8*0!7@*XPvq=#Ozq<7K44)6HDM3L&E3~&r)uWLL#xK5U@K0nho&qSP*-wud>np*lmEj37xaI@_+QWuUXAZ;#evNTg#y9O;XV`=uQhRYjv8U&0mnFgqK)tQQESru`uImX_(t>`R*<5|KsxgA3x^iTk0Eft!PMJ5+s8IzMLo;F~mx=eF+JSzDDD<Hak|k0~qAEnW7hVH{rYv@GuTKHu3nk%<LYNlVY<H6^F-}0oqdRWxpx5v5HO%3gRjSFsZ_^A9<oy5d=VFt61*oE@^OBj%8DnZdoZAusKa+3oOD8^(W$-85~(vRZ0dy3(hU06`UAG!z2)DCTIHM80ba2&`;&0tC=s?;eB&BAHyWjOGn0g9(5_+GI6O(vZcIu5^$)|;e&Kvqmdi2J`2xAQ#zLDb~ka|$*{4p;^U1rZ^C7Kr8sqSOX}y2hXmMP7B@Sf4wYFg>}V*?9+4g+a(#;_uHDzHuRn`kC|ic8`nkdA-EDsZBkSE^+1Lf_RzGJn?Q{l;=Vs{}UOO)pwMmMR!Z15+>c-s`Mpy>kUxPwq?cF`y)3#NaKK349@nWkGn#cf>h9k8vX!RBoshx$)K{mUBXX8|QNx1@KQAnct1opr;5$x;!&38zm=u{oRldeDr5ywWJfrZ**qIg{!(tbRmt2rl7o(d2G9`n5(5q@LMYIt#bUyFVBC+pb|aARKC|F-q>A6{Wn9YH1ufT4%K-%Ge3X(O!kLv11k=VL^uDG(sBjW^AL@=j<&EmUV<v~cf3XU}Hs>p3D=6|>zdkCN$}_0&q?X-G-pWF=sR?##I&)ZSC1%i-C;QE1#uh#Ydaot@}hy|m0@ta8n`8z@qhND^#7%s>=*>5v(2cn#sREZjZeYU<VLt&o#C7Vy-Nm-KcQ0o#03skG9(#{?6zjPY-_8KIxo3!2UMY}97+VJ&gzYYQ~Gw5l=8oNQNWcS<~1lkg=EWKkMUJQF=*SX;RT!vTGS9b6)Dw_f<K;mvTpiMM!7GKI)&<br*yKqfPtSlikl2CY9{v~O=S)aL=Vj4-Y2dXNR>jAxOm?6X+Tm)%P_pOvqq?e0mYA@(mdbF9s$8+9?xS2o|yD%@^WUQK#I01dBow|0)K<RPuDv*L!}Y)ean`g{uHZC0a^q9Gx#!onPu<T(;lpj|LTv)i(~5NRfW;D)B_nJ2u=^W?fktutzglRACMg~^=Bko^5~>awL6hFXo>R8Kb=O3HcTefppj;H*)RM|xo)THbnnlgpF@zhiZyoVN<T|7@QcR;{)sDRJGl8Wnv@<m95mN7ft|2?Xgid8u>|7lq=e$|vgV>FVZaz|^F)OR%`S$PobF&t6IHo8845C|3VGW@E|j!;piUvffcFF<9(R5q66@<i9B>?+@rgqlsKQ4A>$9#BbTkF%4VILSKJ;o=m|wWVZt^;xr$CX?mff8K!n9GsRI5H0a$aSH&2&*P$nHzd4+l2(nZ!>>LlEhfO$P|1^>zDgLT6e(bUFtXfvSul9*Slk7+N%yqW*m<Jf71OgD!O#<pFoWFC3rDc{=qrw&quMt=6MO}RGK(u+mJ^&?L7oTTzx{C!;!5J-2xG$$h6$5rt1drW~F67Nf>k|%1iuxzqN`#3M^~eF5jK<5Jz{l}VHG*BT#>>li5F+6{!HQL;1MT~O*YY%&)@W>SVY|XF{Mi9=a93@ekOMaYe&8e6pD(MM811#EQn&e0?cT=_>rB%@grqE<c;?h9x3o4~<+Tug$4D0Z!S`U&cG7n)zwTS?9?~VL=vh;)i|{;eIS;}~*z1*#Z8lUA5Lw@ITFe|6kc%0!(RUp6j(eMlSM7l9_pA4rooW}U*LtpvitJwEWffPfx?#oQjNgP67%`|XoxNV8!u_PxIgMs+f!A?~mksxLpFdCK#8ip7@iUIe)V^YT<!Ro^JGj5Oj=}WSyxZarU7h{-dHSVFbE;Th8oHGT9X%+N1y$g@r!XN;BKgW0@=$Oar%AN&Rx;?^nZQ^wl5LJ8<Rb_MdbVoeJm;v)jnMkLTE}FpqD#I3rlipfF~u}Xhb%oLTpG;c=V-S+BbCD~D9D=_Lo4Pe(mb1rhV|SSuOqlySTy5i>#qb0xwZaR`I;Epu}Pe6Q&%|xB_%k}6|RAzg5XId#S>JJE)rm*@t8lIT2CK>yd<iwA6fXhgC@wsZrO0#)i)#?Ml~t49DctA?m#&Y%I{&&G}tidJ@LTJ?O!=Op#ufDXp!Wj+yXCiqY!{Cq=6WHG1R}OJ}@D$CD#2tP>7pQBY#_d3y+BSgLa)|m=xEl8Kr^I7w;y85MX;%tu2NC?mqE>?gSOHc5BuVy?t-y?##+y_`F%Z&{HFr4p);G6bzLEg?hN-*527I{)e93H#?U!TORak&8V&%E>^Mq1XJF$emF>-=egfF45*EVm9*(Drzf55nxixd{WUi?z4%;%cb!%ext^VE8daJ`DS=%*WU7f&fii^zqCA9*>Q-uiBDjqw6iQv5ZEbW*5)#w~L4Tu^%+S&j{;tCudMu=F+O%B}7~hfWv}L0?DZsd?Yog9Gup+J9-h9w$nD}1oV8#JZ=|=NGZkz!QW3WME(uY|T%7xnsy$_6B6Jnrwvg^c)q@vb1)-fOgV`Z2wO?VBRA5l&OFNU^>)q55vQBd_QE`31d#Z%QCh?sBcQx{a$ks0evgkw~OIwYFu1s^c@H#DMWF!BLk4qkbSCl65S*2I&Lm$G|MNE<#W#Bg1qKJs_Tu1I{=v(hLNz<nY|{4C0i+ye7tP!KX$WjGBC6dUhxneu!zYtLM@EPJ=2NZdSBIzwM3g-SbK7}z-_sy(XI_t#ES2#MX+SKrvDSHr=#v|#yv4EaaSS(I%KQb`N`oZZ{jlLB}l%=_mY{O*KS8v#LCVG0n{94t<Vnf!JOzYm)nyx#rvmQN-tQb^jIfl!?{WaHEPqmC*GVAfMg!3^*13O?kiZ^wnTmlaoSVZyl9dQ%gSHw!YdID2wJaGy3hjM>!bJapBISonmj4)x5lLlX)0(2h91M=%6#CwVgI8d&0<6&?4>L5GOi1Y(JxerR^KnAifY=iQiIc)P^iL(aTruL*}O9Y&1ZhMIYPk7qwV6q6RcoiBl7{5~@Q0bq^qO=SF&vnEZ7khj5_j1hs*->cDV&%zcZLwZ2xP@pJ^$KNA?g>&ON<8a{9?mU!R<uI7Sd^$z(=Oo9Fs5NnA5v9wJ%Y4QuRCic&TK8bGbsepn!lJb@WxAk(d?@?3b+|JvKR|E9K|u9SmQ5XAY)pnpw_w*p8&ghEn0T!5qfaaw*;wM-oo+@SUcwfSOdrZO40?{HOZz0KhNQm?#7vnM5SxmFbUj=EU^w<|Qa3moPRQ5<EF%0M%lU5idx6-zE7QCy`+_y*Ck8uK)d5NuxRXpG>3-`Q&2@eM;UR(UIz%rYIsKJiBy_3x&hj1m!2T~lAMciM-1k4-K=_=Qwo&pOz9?q4UPtbM)$1m|v7UCeE{Zy~k9{!QSG}m2E^kw~$`pIt$(^)|cA^NYwnw@IN$FraN?ali2OzK%zVv)5dbh(aa!-%I9j5>n^jmPr=yD^94^Rxd=z$a_b7k7{s_MpZ6h9PCTzA#B$FRpn@)w|7Qwb4BltKwU^zM2!neK+kUcad;dQ;JafR2N_mJQX%a;>PE%K@fB0<B6*(!$XYP&1xs-e2YmOWt;eN8i%zXR1moY0HfR$|7|7sy3XH^V7W#@8(2V&L(eEnK0_r5ez4O5XtIwE3tQ<VnY$VJ@uY<hdYM<n>s!qqFYAw{U!fBa4^!dGE}X+i&`OUqwrErx_rs7OptYn0_M_Z1sANS^I~Q;gr|oadK0A3RkwaGLA@$GTN+%boo+a@lJhwLb=`{)3%_&4c())P!jUUp1w9>1Smd_#b`{CZt?2XVR@f}#UY_XKJ%?w|Mo$veoI|!6!v-UsrlqLaUgkQiPm~FrMexf#r#;HVC`H9_4`lhXVxx`nBZ`o6eT0r^cAGJE8A5M2<{r2C+k*)gaXf};=}0SK7>TlTi+E#b69gs=L&gVN*!Cp_h(2)B7^TQ6sb!~d-O`Hqjp+#{3mApea{0E2!0iv^pu6?SWJwu3=}n1|NYtwHdGSQS`3N_C*u=4Ri<RTZ2MnPLuclRWA1@KhVl1(xpDDUOA>IUf%|899?7{j*Zq*RiwhN8@G=&=_h%<kj@q%C$yi43nE5J`KeWk>|^SrND*y+{Q*NnKP?#k7m-E86piKL1=>4I)26MmZ@;P0T14ixnx=ScSft6RJ1?DaL;ad`HALF2F0frAipZurMkTIuO{pHRJf)`7c>%(_EdqMq#S2>G|v8&sa`4EKXCe+Xy{yBY>f5i86r!hosL`V9c<4Mryh>R_C&6y2yN-cHqC9@t57-5!Mw;~74lWEoIJ9u2JO;PTiA=W$ptcfdwtiCm^Ty9XWf9jfcBI<0T^iOODc$Ma#91GZQ&#n=ll?~q`46&(0YFU#Gq%dd`<DQp=)?X74j<Q0Sr9n-L$S}6aQ_jG<z&QHwT=-Vp&$er9fu70-bVBM*(jl|oL2x9TN0<}=1R@smgG4D+6v>MOt{yt#l4rY8PtEVQ#T=xBo=ut%LiUC-##HqU>@<6Ij$v*!v$4N~uMW`+HPGf2gm|Uj6^!0q!K>PSc%@$EV0yE_Ke?(DG*;#pY)*s02?eX$ggb7drg8>)18)YNN-}rz;QpJXDP(V=h^Y2zW>+t_j_Vr=_Q_!!V1hxbYqz9~R^*Qp!4Fhk`q*&zNPtY!{C{b(I(X^`hZLj(9o@_uHQCiocb~h(C2CUaCSeorXcO_R;)OxEy)Z4B}Wr-=X?bdljFI4q(4fH?$gkikR=hS)pk2NEKSOF2agy1OD#BW7tkxc{rO@YWj0$d4hzu7M>eH#ry6Px|33dhK#Hd(HrC$g<Lxv_m}?817$jF+sND+=WH3Ey&w$j%1S!vw%SkNK|b5%%n4Leh{HN;hNX3xv$(0V1W6EA{D7uU$u$pHM=uc4@3hD?y6sIs`!~i@9^L;l{xeH960TQ{gor6pNh^Kb+!%`9zOets>eay6#~hsNLr8up&mNNQa8`_25ss!_gKAIv%K)hsF<jUiB5|q<o~YLaIMf_~^jfwmWCYz*40>uw~C@VzC&yEVRU%ZXhx(QvexS6T)IMF}Kvk;}BMJwJ}duUzMOEmqO?+YhVojGc=eLWCJ0eEAo2!T6^C_R6jPRn<@5qPU=7Hj+Cswktk>df87JGzC34DDf^;zRY>yJus?GK1mF+|snT=?W%c~`@GF876+-{wqHNLOsgON|US)>}Lvp}QhIkg{5r?oA2@QG9!$KQEgj2fEeyv-3`s(>J2id#}lq*J%$59LgxZxW0w3yOC5Y;0CzgIgmK&6PiP{d&-iK~OB)*bQLX3i+=ki6YlNG>9@`<bqFV`PJ5XO&z^@+dX+Hd4erHGh=UW!;Kn$L4DP=UytHe>~#>!Eeh=P4)^PGW{`ZFX?Vts3zkkOkX2NHiO*Qu(j-P=CE9<@H<E<BA?)zZ!fEu!SwGt=HYS=xI!@Y3dY!vyhk1cMa6uwW8?|ZxG8wzBa;X7%V-<)z0fD70K}ARL@bHW9MLA8?PWc_B76{9Ha{G7SXkyUmON^_i`?KAEBW-El9x>y+e70PgzQ-$aC;vQB7*xhk1t(3)?Gr~5CW92)@wRsR-*V=2f}{iA*lg%<JHYtdcyQRM)@oM6f)oqp%R$Lev*Qpo2BSA#GK(!V5B;FJb`_o2R|MhXSCc5%@B2ipSLX^1&xucNH%yi6OT)e6`KJMsVuKrCmOD<{+&q4VvslNoAzHpp%<aCI^p(kGcx*E>)^85wPO@u2^Trg7oKHP+T+3qK0<F*R(`e2KzqG%Q!FbE{jP~x<ud=1`35kyup3T#T_DxgW3BuBany+|$QahpKh%`ha<eN{Lm|OpTBhRzQ`9r=xiKc5#buTVGm7ANW|@b8HaNK^Vw9$+tmz8K8HMZ+@!g%7syE;*08j5&*hMm?WZZV=CKekW-S9OR>^K@oN3Fbpu6qX0g1-kddm_ICzW%G<;}EEzXTSv7T*C$;cXvvMDWLZq@i{l5$Tr!AAr!5^qvHs&n$NFTD7eR`Z^HoiP_?c>V@5c~DxtXJc2p*R`0&j6c??v@T0uT6df_{~-4h>0nk*Rfw^GY^Y?NWBG`=J{t-3@TQj!!A&S*8%HrO)%2W_K`yaP%+eCNtXGQx5n%Kn#bNUeomi=Ty&0h<q<wO!l5X!(^hN1RcjC6_oKX?c^j>9K}TzWht(fot=4Z5#q6X6XK0xJP&6XCBC<*v$E6UFdbWj;Du92LPQ{TK}~5l{;1%V)%@hPD}bNz+W4rqpk>O<evj))iv)H_-0l<=mb|E+`Ka%>KP-z(JUHzID!^}!ZH(Y<b=4`R6V}w+3lzED0@&>pQyxwY8FHVrhA9M$qX`##<)p1PgphSSQ@S<Xe#-$5>m`a#9UhW8D=W24~w3>t#UxQ>2hLYHQ`E{!qHo@F0uy?=-f!G<`|4pyn_X_ZwgxIw6bXNN$3?0P;xJKtZvDsHG=ewg`l_hCK`Xo!9?rJI=ClB#YeY&E{0XG1KGhr{!lMlp=j>^50zCc;*%#N&1(VPr5oko8l|Qh6JG84e7trUrfFvYN;4u9>r<fdVS|b3`9NSd8d@$pFM01IN89lW9|@o24dtSL{KDWg2J9Rd=lngJ*#'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=5283,2048,264
BWC,TGTC,BPR,EXG,GW,CT=469694734833,64,95702168325257012209596545,26094,23758091843277485,"77.334309768614"
H941_NC,H941_G=8922,2976
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="e5011d66cc6946c65b4f74adade93a4cc8a7185e1d8d1f12e3a3923cba703759","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32,M64=(1<<32)-1,(1<<64)-1
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in [n for n in range(2,170) if all(n%d for d in range(2,n))][:39])
rr= lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0= lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1= lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0= lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1= lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch= lambda e,f,g:((e&f)^((~e&M32)&g))&M32
mj= lambda a,b,c:(a&b)^(a&c)^(b&c)
def fixed_one_lcb(w600,alpha_inv):
 n=len(w600);sc=10**6;rhs=1
 for u in w600:rhs*=u
 rhs*=sc**n
 lo,hi=0,CS18*600*sc
 while lo<hi:
  mid=(lo+hi+1)//2
  if alpha_inv*(mid**n)<=rhs:lo=mid
  else:hi=mid-1
 assert alpha_inv*(lo**n)<=rhs and alpha_inv*((lo+1)**n)>rhs
 return lo,D(lo)/D(sc)/D(600)
u3=lambda b,n:b''.join(struct.pack('<I',(b[i]|b[n+i]<<8|b[2*n+i]<<16)<<2)for i in range(n))
def dchg(sp,c,cd=1<<50):return(cd,0)if sp>cd or c>cd-sp else(sp+c,1)
def vrf13(w):
 v=[x for q in w[:22]for x in(q>>32,q&M32)];HI,H4,HD,H9,HE,HA=1<<31,0x18,0x80000040,0x100040,0x01186a41,0x06020000
 d1=(H4+S1(v[26])-S1(v[25])+ch(v[26],v[24],v[22])-ch(v[25],v[23],v[21]))&M32;dm=(mj(v[20],v[19],v[17])-mj(v[20],v[18],v[16]))&M32
 m0=(S0(v[20])+mj(v[20],v[18],v[16]))&M32;al4=(m0-(v[28]-v[27]))&M32;z=S1(v[25])+ch(v[25],v[23],v[21])+K[18];el4=(v[27]-al4-z)&M32
 tl,tr=(el4+z)&M32,(el4+H4+S1(v[26])+ch(v[26],v[24],v[22])+K[18])&M32
 if not((s0((v[10]+v[31])&M32)-s0(v[10])+v[30])&M32==(s1((v[14]+v[29])&M32)-s1(v[14])+v[30])&M32==(s1((v[15]+HI)&M32)-s1(v[15])+v[31])&M32==0 and((S1(v[6]^HI)-S1(v[6]))&M32)==0x01efffc0 and not v[33]&~v[32]and(v[32],v[34],v[35])==(HE,HA,H9)and((v[17]-v[16])&M32)==v[1]and((v[22]-v[21])&M32)==v[0]and v[25]^v[26]==0x01084801 and v[18]^v[19]==HA and v[23]^v[24]==0x2200 and not(v[20]^v[18])&HA and(HD+d1)&M32==0 and(d1+dm)&M32==HI and(al4+tl)&M32==v[27]and(tl+m0)&M32==v[28]and(al4+HD+tr)&M32==v[27]and(tr+S0(v[20])+mj(v[20],v[19],v[17])-v[28])&M32==HI and(v[1]+v[0]+ch(v[33],v[26],v[24])-ch(v[33],v[25],v[23]))&M32==v[35]and v[36]&0x8000003f==3 and v[37:44]==[0x3ffe3c0f,0x70c05,0x28f,0x71005,0x26f,0x70bc5,HA]and not(w[22]|w[23])):return 0
 A,E={14:al4,15:v[16],16:v[18],17:v[20]},{14:el4,15:v[21],16:v[23],17:v[25]}
 for r in range(17,11,-1):t=(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3]))&M32;A[r-4]=(E[r]-t)&M32;E[r-4]=(t-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K[r]-v[r-2])&M32
 if[E[i]for i in(8,9,10,11)]!=v[6:10]:return 0
 for r in range(11,7,-1):A[r-4]=(E[r]-(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3])))&M32
 return[A[i]for i in(4,5,6,7)]==v[2:6]
def t0():
 dc=lzma.decompress(base64.b85decode(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=u3(dc[ML:-ADV_LEN],NSW);adv=dc[-ADV_LEN:]
 assert len(rb)==NSW*4 and len(adv)==ADV_LEN
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"]
 pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:
   k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+H941_NC*H941_G+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
 wm=sum(w600)/(600.0*NSW)
 sd=math.sqrt(sum((v/600.0-wm)**2 for v in w600)/(NSW-1))
 lo_m,mu=fixed_one_lcb(w600,1600)
 _,mu256=fixed_one_lcb(w600,25600)
 _,mu65k=fixed_one_lcb(w600,6553600)
 hrb=u3(lzma.decompress(base64.b85decode(HB),format=lzma.FORMAT_RAW,filters=F),NH)
 wh=list(struct.unpack(f"<{NH}I",hrb))
 ho=int(hl.sha256(hrb).hexdigest()==HS and len(wh)==NH)
 hm=sum(wh)/(600.0*NH)
 hsd=math.sqrt(sum((v/600.0-hm)**2 for v in wh)/(NH-1))
 wz=(hm-wm)/math.sqrt(sd*sd/NSW+hsd*hsd/NH)
 _,muh=fixed_one_lcb(wh,1600)
 core,o18b=adv[:192],adv[192:]
 w64=struct.unpack("<24Q",core);o18=struct.unpack("<18I",o18b)
 assert w64[22]==0 and w64[23]==0
 de15,da15=w64[0]>>32,w64[0]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(mj(a17,ar16,ar15)-mj(a17,al16,al15))&M32
 seen=set();p144_ok=1
 for i in range(18):
  for j in range(i+1,18):
   u=(o18[j]-o18[i]+0x08200480)&M32
   if not (u&~0x18600d80) and ((u>>7)&3)<3 and ((u>>10)&3)<3 and ((u>>21)&3)<3 and ((u>>10)&3)==((u>>27)&3):p144_ok=0
 for b in o18:
  for k in range(4):
   da=(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M32;db=(da-0x00200000)&M32
   if (da&0x001fffff)!=(db&0x001fffff):p144_ok=0
   for d in (da,db):
    if d in seen:p144_ok=0
    seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
    ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(mj(al,ar16,ar15)-mj(al,al16,al15))&M32;dt=0x18+ds1+dch
    if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000:p144_ok=0
 wb=list(w64);wb[10]^=1;cd=1<<50;vg=vrf13(w64);vn=not vrf13(wb);fc=dchg(cd-2,2)==(cd,1) and dchg(cd,1)==(cd,0) and dchg(cd-5,10)==(cd,0)
 ao=int(vg and vn and fc and hl.sha256(o18b).hexdigest()==OS and hl.sha256(adv).hexdigest()==AS and p144_ok and len(seen)==144 and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m,om=100):
  ovm=D(om)*(D(-70)*ln2).exp();pw=m*pt-ovm;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu,100);_,t256=sc(mu256,100);_,t65k=sc(mu65k,100);_,tcomb=sc(mu65k,1000)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"time_m65k_1000x_x1e9":int(tcomb*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"lcb_m_exact":lo_m,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3):r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I= lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 h_iv=c39(IV,blk); assert h_iv!=list(IV)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
if __name__=="__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
