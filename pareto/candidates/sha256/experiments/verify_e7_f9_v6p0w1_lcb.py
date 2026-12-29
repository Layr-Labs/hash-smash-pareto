"""E7_H941 v6+p0w1 (f9_0-only, tightened ER_*, q2+c14-q4+otloop, O=18 P=72 K17=144): 108-site ledger -> B_win, 2048 primary + 1024 holdout raw w600 exact-integer fixed-one LCB, Welch z, combined 3072-SW LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
import base64, hashlib as hl, json, lzma, math, struct, sys
gc().prec = 120
F = [{"id": lzma.FILTER_LZMA1, "lc": 0, "lp": 0, "pb": 0}]
DB = '06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?H({Bhmk+C}oOjVXd+%5S>BoD>szDEv<n}sKFhthm_NTGY{%V1f+8v7Qp3<StJFT8+SlYr7YEwvGNM^IvxByUq3|zF5MJXpf1RJj3*orTPI0=!<vpDtaeB(s^<rUK$R^jMu~M&3K`5fGu!goJ1s2bjL14mh7jrME|-fZvPQLWCJl9=C9?jKdT^T@R#>jZNMWA-Hm)6XIOCyE@(6V3x2SycT{z(uA)R*6OGz0eh`aqMk^L;>-m1wY5FOZ+T&t|NPH33u^WKo$&d1H|`T(eG-{E7Yoe}^3+7ngJDHO#EjT~`sz<_|VF0O;f`Y$<gr1h|A;g}UTRrdVUo??hMVZU!h&a#1VG#N>NV%82xLX+qyN1cE&f2*O=CL*;QAJ&knoqEww|FHI4yQtu_ykA=$9~A6e;=hNA278W`EPShh6a4VhUm@;>?N(6>z(8pxrZ)C{%o%mf>L10BJrY}bcJvD!S>PzQ^5B_Osd{mt0Vmj}MXJJqlmC+H$aPqiGF>KA%K8lXA73aneep7XliW?P;0<7#$JxNhPIp`lbduSHq59q;NIUtuV^cg4ua?_pDfiqU>C?bHIoLWpI;&{nHKNB;Y9r696oc2b_QlddvU!pLQ#-y)u8O+p3BVTT24z1Ix7P!^#6Q8>t;pIjJUS7E^#q>zMF^vp>yxiu2M;SND7l^K#9fo^K5Y>GNA=cuQC0plkE6r##*4n;j$*t@_=&LuhB*I#2yx{U7vYtZY92PvU6@>E1Fztu;c-mXUA0Hj=^UDYvCv-SHF7havLl*hnZWeZ_<|H8k$p~l-1R8UQ(_{bu_Hr6zsd+q-VIDrv?cDFA@j#Ns)A(uS#a0B=bRQ%=}7}byHFNtE(x<)S0Mi2jS27{x92Ea<Gmyu!4h81<070h1Cf+dwgs<6ivk-)P(YjjiQ-FuVNa4#&z{s;J<B(-mtYixR56yn8M4SNh!mPWNqisC>DIu?X!kUfIQk$y2c5lS$Y@K(AO08D#eZv7_cZ-}n&&A|_jOLq4tPb%Ieb!p+s2gFOeYNRtf-~gg0iybsWHF|B-zdtLP8PzE}0J-nLY`;78EoNxUfsbEhqRA-Z`$7$ZdhjTzPIKap@iP${P`Wtn(QWapMg!uZ2`Slb(LX$nWMivMa+F${&MSK|MIE^kx*<g8h>^Unu-eRg9*QbcyLM80|4}7FtsK_C0b1kFa}6-RG!MK9BW!HI8GyDiqp~O!Fb^SZ+^FJG7XlqW7HGb-v%QLLX(w$K-mg+C}?cLCFG|ibzN6%s39ky#@%cfxA0}A{9cp@$K~NAHisxC7gd;)5#m5W=wI~O_|{4h7<H`VQm1v)F*QjcjaP%Rq%L=@`pfqvF_uw|G)Y*MN0<p4?s(O>qqC0vis2eZ0|>>Aada@*0f^vaJc)#9v|u07xLGuU{bis;U7@#b2LT)_fYjseIiG_L<q*{<gd}6&KJ-PGr^zZN^O*ZDTDgiq%;KgH|D%Sh^I$`%S^Yv9#A_L2>@6{w}EYj>^SDb%OI5i;%I<v(z^~bgRafLWBxv}g2EB%V6+R1k{aNW_R%jKK4z6A1HsQp+2waxBTU6?5oqt_JeBl^zVNJlthTvpr0sO$0IEN{6gXNTSV~L|&{iuL<0y$gC=aQs;A3FFz>GDvmo62ISMHWZA{{QQoivMTEO2LdNqQ{DwQO*!UnQ*PR?J_%#4rVQ<+}&<pbtt0;!~Fyn0;ntyCy=3i<OZ#^I#K%Ah^iLAEfctGbGFBwEU6{Q<;fX2LLbGwA78BuYh$bFka-FoRt+q7fRpZ{yB&6;UqeI5=BK7$_eU*$lvy0)>|55t}fo{KB33myE2p$1g=%4sRWue^-6g{?%CuqC5$ifDc6)Y45gpUwXbFifu$lip{bx4r&VVBXwF=b0h+5#J0)5L^HB|-U0QTk%aW>8`r%H(|2Ew&0hO1$*j|;!Y<mkmSoEn-y>zc*PeoDbh(8v$+~0PgUC|qLpD4TyusUC~7fz6ROA&6lznaX-3Fm+iv>ys{io-{1-Ro)+p;6NPu<Wa-6+-=|22JP6CELDv++{OIGba6^1;;;IdQ(ka@bMs<xZLthBd*S>(yS<PT%TF-gaIq#a_w$R+lbXr(T@GAOP+xPclRh(&Tk5C-F|U<lxelEL`-IqR3@;PKH-fiSH8p=+K7CgCmG>-Jw<eO>zoMGnMu*3PtS6yLb#w8D}ShfRjer0Jq;HcS^`c-vF3pQdhEw?{RyfDSI@YHon<^Q72}Ew$HGo)D%uuH!(YV<sW-U&ZnnfJswuz!1a95kymEfUpwLn+@3--@^9bYIIj~Tlu+UKc1;s}ssRJU@f)+6Avk(q4cBcaILg=j!I6ST3lqly+xvGlwD&tbEdHqY~d6l_9C<ElNq$JFBq|Vrf1(GY6lyXxeGC!Ku!azx=j6QTrU5Ht}RHbVR?1`YMwHu{Ozc!{s^`BIeM4b9BGq0qMxWO5oLu)S`2qzd#>g2KFXw<J&R&CfDEJV}_tG7Z+m0_!kFjD}%8W#9hedq;2Byp2Cj;}43lBj<-^sN&D{1Vmc5A0bYK$TPihG${wzMarOO!cl!wGsG5>>hBUrJcLfU~lmk4T&aG{h3O>{|jbVu6EQ+D9e9gbB`c_Pom1Ok<2<QWP6jMU8mVqgziI3%^5m#OmU+)vg4ua;@dw{yAHd+^pI0;N9f(NPH=!c`x!RU3nr)-`7s-cqSAxphUhl9bh8?+`jV&}e=AsU9-3cq>2!coAIBpL7PgjMGin7P^Jr>R8+<3ZI815o-Bw$R*Fj|n@RKcw>w|XrGCKzcuA3*K{j%ZW+BhU+whiwuV|Tc?9Fz1e8vFD7?MXOZHY(`@hxKlM5y%3Im|^F6G%M6r<|QN67s8g1Q%!g$%UNx~tn4SQ1E!}PuD+!~SfmEcNT#q@yRCy6qIi%FX;5qIDc*N&i^dX#aC1!bDQhmhx)ur8)Bv*3#Q!^hSp^i_c0vfuf7YFM1mI}@UUu>|e~WAG@l;UNN?0E<O{##??!{GmMHWvkg&`jB=qmMHBexHW?K5(Wa|?<Cv`r$QRRy2ptUZ}TRa#Cuwa>V~y;1#EVL<q(Z7F0mM=qzLa@5^@H*3#*OWA133Vb-#wRFsb@o*3&TX*%Ul$vF`$CXQ)5Obv0pHoxJRgy#y_m<r%M2}<PF<d(g6AnVgSLyF|y(Eqm+8u7J$>_dBw?p`=gM2Ggp6unEah~+@+)6k0=zW!bae+*5vX*Q@mA;!kh&zXl`Y)_)ce;Q69#j$`*1kD*-KMFC5KTYm?V0_Wjeinmx37H)CVN-I_?fCwwB^(dqD=2OFYeMJ&=R_H#X@=1dtUs$s0J+J1;Z?vZ$<A-6*(|-*xb=2_tNe=3ojXld=dap^6FO}Me#;;&~rEzrw87q5u9NLFkm7->3zfU(rg`3io1^KR)dE79jrttWlRl6LP}l7#o!>u?qtlb1emxGiNI-oZU{|1^tDlAQ<$nmv94sI4G&R-afWmr+XNgnC`60P+s5M~6E3HklN#B^k@lws3zEAAPK832UgU-DA14?OV_()zVw}ZR^5{>D?bh_EOM|p5X<}HjT^SZ4P)Q|%@T?W1Ff1&ipZBh4J>-TsTru!uVtLuw_u%=f&qUeXniN|xyT*70u6eckXvm)t{PmOh%))!H|B~1Vkxo7x7H_S%%cfjHLVi{hkvYrV*ty4LrDQF@<Z%-hsi;wZTV+qJ(fds^c;WFJ*P;@iE=NlM023mX3cEvl_c!bCY(%%W7eFMkbIE2^tdtJ>>Je9%38>%XwiJgox{BGqI@1=?{}J0;Fsw|5G_O+ie%4>|Bwk&f`dygQ9ewGL`hbhCcNFwTOJ*D*>6ViRL_qqnqjie|zeZa3-t54{o_x<g$uyAB!8+cO&2dkU$$;A_S4QZ(2{-l)c0?M2-)pzt&{8~wR(>Jnk`}nHuA<b=jLRIBG9RHB4cvB*;Ps2G9%;Hz=|$&mI2PwJar62?p273VU!~GObyc+$f7a{2<b_!zToXFHlgSFQDXOeLSxl<UVeMj6pQK>mG7~Pqb7p!Mn%t+^@Is0dT9y4KwLJe&a5D_F&3YkzzspF%#({}}4FW{&$9Y~1#Ibh=12R+jwEwLV1mU|Faap%o7^4Wo;l9c`WL@`AQ<??Xue0`SmmD;>;(Ekq8#4PsY2skC8^7OcZm`ta5rI-%)Elnx4wmsdpfMTADJqV!DW|47Cfi#5y1Mkg&Ta15rx@ZNWjHa&P!d{U7=EOfM(f3v4<o!G<(eJkind^{Wikq9QrF#7NTt4aQ3p+Ayq5l1*M;-ECz1oxizd2}MJEadgGX<Oxx!@%7TWMoz)qv-sLCvO5^J<<B}$Tc)R(YFB+rs6x*p&}*XnYV@E1Y?f;W;bv8KBK4JIuGU{fxz1O!obAP;hIc?69buK+npJ|^_k_Xn~B8?en7tnE&KedQ&HXYdv+ROHTs1z$$foQV5q>%V?^g|pS&RNriY0!Qh@!uM*+Gh`i8;5l{i7&gxy;Yh}_QG{|qx>{5jq<=54CsKJRND?vZn4wQNwy>>T*Ayi`Xy4pZ?RUzuWURKp1Yn?)c}9X*gP76QNiD7OnVvA$kP31s`kSgsh9Gob|0)P@^OU{8Ii2cRR1VtB{<MbKj_u8aGx08Db*#y(-fa9IlM}Dq$NNO+ByNBe8E)j=<-xrtWW3m#b{9Vw+Khw1*kfL%0)`tcMzn91)}T?(Gs-Xm0a+}5gdpw~NnjJ7RQ0QxSsS6qr`9q%>e78`bv;E)o&rK2&EKzTfW*Q4|B|oMW!J;;V#z~5b;*VRSF_gOUyRUB1EhPb4vdYhwAZ<#wex319Yz;1{(^Xl&N|8+genq3$qs!|#%N}<<MCl(W+nBF(^DuTV!BCr6J{ss-;;j`>W5y5pp1!jI|IaMk<hgZ?^?XTqtwZ$T#)_sZgimI@&V(>v?yTNEE?K{YY2z_g0Y`sHZ8$6mtI{n9m7muQhw9c;5Y{G#B0(k*|~WD@+P2HDVptBLSb*4Mxj~43dFOC%!dfARp@fX%meq7eelC3zW(anaGObgy*fScz9&m8fcVScHNR;3a%SP&IQmau2sAokV&RM_Ma`9$4~%mWZ84i8vH94v;$OAq_>!Ryp>b^BB!TY-dd(}?cBKCwriD-xtDi_Ade)A&>}ExouLr|Q444BKKbuSB5_BB=5N4HbQEw#;39JiXD|BX}jXLtf_L8vqQJfH82$fwJYd-bMU3@b<8Gj~w%SJj=c}{5VcWrJ8Npp%3*0bWUn>9(N81D!tHd;}jhc@nnDr)B#Z7af0ollrtlUGqgHI3r6!yX;8nFx=k2Ysb`LU!?}8u^XN(aRgc4jy8>7cj5s=dv^mLGXg<GaVmz5(rR91YR@YSg9HlULCcotDw-CeUW6;75NLT*b3TLWXEt7M?!&u$`ZB71zcXkQ77`?qKoY~EOwN-e@pa5i|z*xjvVn7L=mH~q)BR8`NU~6znK7DBVs29@>i_;K6`%F`ARuTx-ikF;N)>bd+Svwo&pDfvc;NjkqJw$b(f(a-RR?nLpne!`??1}mjQ=2X!%4#+P};ZRB_fSbu+?l%ZuQz)F22(tamjU;mTy)afj)4x?chtrSv@>C08AU2$mv`M@3J?!pqhciE6@_38&6~CFaEK9aT-Fq*dbH5y0mFDZM25)WbojG{>Lck;y0wSJ|6q*WvSFf#jzX<a%}KPIt`<LaK!R&wIl8(s|}|tB7X^VKkFhokn|iw+HA6v}5b7`E>3pfJALGoTOs6l+}l66-~p*HX)CqsnqiBv^pke-{`#ev{s+`$aoUBiZ2=$z{AyZo__PDu(hre#t{EmH=ce%D9Q+wNT?@~JsJ!6OzqFbDUQEHs=mWEn`rLzhWb<0O8{|R>l##N<Osfc9nmL!)Ht5g61O`eK;g#mqSj&QD<677zvteM@1}|IcjZ%8zwIN9b#GhUeE!c{DRcu=!69mpOj~)`e77p`(6J?UqN;loE=Bw7OjOv<C?_^5OucDoqKGqVE0d@bWAkA0mS4?g)gTZLewC+@D-{ecLGo^eQ<D@uY-wE?kNybI1P<J-qCqzUDa-oryw^o<*EmhrO5e91_nm{s8~Tc)u3LVb*OJt973S`iv6cJ@r)DBvGnkh*Znp~{Zyq<=NW=kR31X<V#}68xq{!Q?sWgzXi;$r6?k7u26fT6=pXJ@KPv6Q)<gvc{muir$>uOF*D>xt1hzM+lt`QU9R-H=0;H2a;IvY5QM6%sBm$CGxnAc9TcKzZsTrUDbO&vST+g0o!uL44VsVVaFge$C#H?hYP1!id3a_c2aQQ~YE4j91VU*F3L;8Qba{?C>N0u{0#Z5IFp!K&NVAh@i73JmMU+fgZD-Ph6Qk82Ch0My%=|Hfbk#Zk4JYWdLBDl@UaDk7b(VtJ})f(9x>gC&run(ijqnv{E=A6xZz*a%(&N{QU9rhv9LLz+hA0-8Z?(9{IHxer{m@p`^gT1k+AG!%HINbpe7gc}c{0_NiHDgY~)7um5}pe@J+rc1L@tMZhyCR3kTX(xNHYcw-peS?vZ^11SWHwW{PUz}vSfob$p$J#h!_gW7WIBc7IiPKLO`3(YdYn*1Z{`vN~R2m3RgU=J)tanAmFXl4<<FILlTpWDv13B&btJljaSXBv5g?Pq&usCbA;?Hk6&->yqi^(P@Q$ufW^}p!r;CY(0MO10^L^`6nr|~pv?gIko9N<IF{*(}Mu1;z%Em9e}#2yftdxlazk*I32_DgMt&zBCmtA7sYqbxm=&<FnYGP&wzDL;D#EI>vL@Yj*g_w9R!zdwL^gpbH%nBa=wg}fy%O0R#vv@LpMDjTh+7B;Cb_LYuS%RSZbkf3tutf##b06WxXXCka|Pn0>LXk}LGfB|STBE35fY_J9A+bP-OLK6lXbkaqfVu}i=kG=;*qVJm)s*lY)$l76O=H$2jTw#)I=c|$vwyg4JKK`DGP2=OASNfGffq7qryVE;#v1rHaKWyVXvSjvu%SVe9xe=^7WQ>y(i{_=RO>qVfpr@g{g$s6rz=9eYVjTtC)W-yvM(EkCWy<9u(BbEZSbnITafCt&m=P1>#ZG|#p@xS?UH>z$WFUMHa0|eVS1yeI2J^9D<pd?<Xw{J^ztO_yD~6;>jN*{T?rf|xnt-ma!S$w*+ncLxHY;k#Z$~*_kS9irQ2*BcDF13JO|TPHhMzF#_E@yb0$|^|xC!GSmKu<5xPK^10~}5iUp91^{P@h}Yap`9z9Sb@L3Sr=L?Wol)+-p6e<m<;nVu^Ipa%@JcQ$(M0ZhNzMe<CHXc8kuTF_w_+SQb_9%}B<G62g$&jS&rX<4}&Cm-hBBgU(FRUZO#Z?!{z-7Sue<XQ3o%qD@JanV#pq(T_95B>QB){3!kqEtg!@oF=+8Wkr%5&_c05AePWNLizfYNU<W;WR-3!>X&teg~ip_RY>WDJ4F~CauA#?CP`VapW~NF=Cpkl0>^JNp3_BuCA;pzZV;njrV(a%4xB==#gKJ^fXC=@}Smuyw5gMYB3Uj-+5d%TiyCls>+o$ikYm<9zkzL#Y;$NB6~r^XGft3lCSC2HZ`4)X@GZ%Te1*9>vX5|AY(6A(~!VWA%E;+v<I+HQ-@jI_?d0$6sCQ}lcIxAV-+(0N#^FG)ijaKchd$Uksb`D_wwR4wD#kCR8>8t^S)&NS~)iTFt19yA*kT!OT-b}<yQ1z)JWMpTZl(zy#of|`TBg3CugAw1W6BY{ILlsKf$Q^p$U%f-b<3HJZQ;lr5J-fvW-XP={S`+k4pKt=>W_?WOj#9haN(vp&Yo^mh^GJT8(nhT6Pp*Qq0}j##txQ%+_WZ+RGtMd8V)nEo13Uee2iY5Tg{-AbG7gqng^%u;4QxadyLk;OwdI6RGwr9Yll939fd9*bVfX6q7mQy!(mq$D;8iEW%&=NFD?ZgFhXm!@VhvwUN;`xa#Rs!X|CS>&dlHm6y46YqczqRk><U^FV+6a^7!)FsVKQK!hwuhDivgY`Tq}aV(%it3v)F`NX`h7j0_aIuOh;SVfr!#US4$OY-VK@JT%*3D=rL`fhLgJzHA&wC-bWyHtkJ7pC##fuith#CG>+58JcwqmJ5m&EDS&{_i>{!V8V`M9uSx)nWz)$VQ&R0cQGXIQd1{HNb9#1)?JaLfTe~bjtbfQAsM;stA}kPqH}YVC1L3FftNzm}Mx%bp6~9uzZ-?FKYZ|T!I9&b>#4SsU;^@#d_*0F4DMeSk<ei!YlM*5oW%3+ea4=75*2_mw#0nM417v>VvUM=M<|0ARRa7)O@3Cl0(LL>~f2<Mo$t}p$LS?P#hBgTj7=VtSbeX$L2DbGv@=-AD`-X)E$!ddg}Kow0qoEHPefq6vj!o&-~G>Pg>c6OP3P_SK+`6S3OWr;wBWDEvJDI9daY5?IM`0bO;rzM^X{P^f-$i!-9dXJj_P(s9om$b+8LwXx3br)(xK6)*cNpO98I1`RpT`>~pF9G~(7;PNt7V)f+rH<mCjbzPL!DOuV$fwZVm_xkSt!Fa0IdxVp4BSwEfxex8$H+<GTN4*={agVwaj$1};@No9d-|I#mcQ)iqX#uK-<bog1OAYQWHy`2YRa8oy;|Ic4hT>'
HB = '02mH!ksYo03CG~A>E%z>mqqW$e9y`L|54B}L$T!Qmj8e=s@7&;vB#tycyN|2RGEt2kA1E&wwvurKZr~v-bjpJHjOcyZ7pre=Vij~lJ`IcYO0;TwPO?xsB)quN@BI#xZDq=W*>R*zZ{=nNG~Lo!?{6+TZ?dY6p1*h!jOZXaR97JT02G3Ci(`u0WcNR;+rDS^;wPlvnQxtE##mb!GymVJ*b@*zIp26=&<!%O^k4ifK`|vMkBm`mbm722HzAVx@ybtUA#UGu%G{18*LL<3HraoS%Tc;HPsoJ-7xUCSOip|NN0{-N_s21;%0DR-k2BkR-kSO!MPZ_q<mhKR#KZ!e1yo_c?IWk!i5H=w<bQr6l2)?;h3W2J_Y4)Rxo1Miz4YnPp^5}Qo<iIV5>IRZXfOCRm?|8S8Hg1<mwyq8p4KFF2CQ-ab=kpLYasy^{OS3?+AGpfUuEUDsHVEJEGhZ-a~J&($c}ONq_OePITZ=qL>!??#OQr@4S=r0$nx5Y#}1b48#)<lP14KWQfocj*KN%(=p7=eh>$Fs3e`N^j7B+!Jg!7JVWp(&NN$0FhJtj&9P)-heBSv>^*Ew9d~!?O#dhtRflYWTE7lwUq4{?T#Qb_9vY!TU4=S`+nUhfxq>|&<%E+jVFoE2N&J|7+?~ciTR~bp`%O;ZdOxXCf*4&2Pc~Mr_VeY%ko^nPQVTQv4XqX0>lGiTad4IT{LtAU!>SbMcFg`^M)*N`hY-nbTG5lB!|ZkhEfO6id|Q+Oif%h%zWtSf7)+mk$vZS>VS&){v|GX>v>O|cQs}2%dGKdF8$X@K&WNz}x3v4-KRxXnsnKQ<HO+{G;p|42+lvEFwRBu)fQ*tj)`T3I|ACPVrb8!&29_HT*rG0$Z$Pw&8oM}<tR_&+iSnTa@Pn%APPFwDqV$96KX-Sk-?G6yVdybK(4-bD>v?m|b)qy}4_=o-WwK|%qk#L^e(hF49(uv6!=^8}gf3d|4VJ=^Xz>|_`@rw5DB!mHD>xrYPO49LM$q(5!%oQauU3MIv-iC1+9g?G?+&%4dL8<it~pOYBGtm(-N0wAP&^}<=k>)G4gs162I|dEsP}u^B5)E6oG>gF9@8<^iJ)<?FQd()K9{#phj1Aj<D6T5(P#o)4jjkAIf|n*R2eY%7jD?k+S2Ex^WYFmGeGsMFWxU4YkZ3c#BRq0pQ{1SAvF}(>f2u;lkN995?FpatMlp8tSRdg7^3@Q8Umi7S2Ioq0>i6=<s94>hffxGR1!|?P+R29&tcnNeFY>2Q<p9)&VizS!%6l*qW?z2XF+n;`-M^(NRZ2w23CD^IE?kT$4j`vD3au3!S1V4-AtL35j8+Kly$aF_&y_Si%{H!_Rj6Bimc#(AtY{HRfrZo-mrLwVd7MUN33xRU)W#N)_it%ND2qV`czR>%rppFdy9bRUt@GisQ^bkJl?)$f_jcEz1s{^sD4GFPi4eGt@m)0f}fmWtMU-*pX6N2KSVGx6aG1Jl+1(2AxYnQ+byh-%g=hi9t`6j&bf<?F%S^K<jY6x>v<PKY+@T{NK)Rx0)b|<c7D=P2tSE~H~ib#`j~&Oy>(^*W$M9>SPtXMWo;N`=Lbb4MOQr5Ru>*tB;)O0u)$ltYuBCMWq>l1PrrT4fRx{<^B<jm$U}Ln{aZwDX2mne16QYpD7c{W*JQdS@4TcokB=j4naO`Lek=M{L{F-QA#L(i$U8O=g(8)~T22@SHYph#J5(>x#P^Xrb{HOAINSlfLoKp0h2)M0X)PuRu{q6(*#g~`qq=yrAorq(AFSLsu79o;irYUyM7-nA9%*Fyv3+Lg9Fj2hCYvy%9x#Kr>_gIu6u~p}&hTXYREcN_OkM9JdEvH`vj>#?obpH?l;CA&@c8`n@_?%IYfUl*bt#VW{JtPHb)1+pbY)Sv=Obun=Dz$@6)L!W_auGs2^epZI}pYoyjHrl-P-#3fW!W35mVp%A6G`I4zY$WUW496kvb!zA)~~BLZ=60v_dqpx9y%FIK%s!AU(NB!RDcqoL`Y&2;|j|ZZIAZ+%uzkcfaOYpi@j&HrqRg=o`6L20H<o>1w^mzGZ1w_d5ZGH=#Juv2p9NHpa|x_@6fsB+4Lm&^LJYL9|aQ`38HFs)gTEMdFN{eUP7A<L<6j3YSS`$^%>136jpnjtXw^Eb_f=HEZ85tv@i$jmV}1|C2DCt?e5~KbRsX!OL#9IlO@R6yfl316<c8+ZabJ<SkkESzt$e-%5l}FFXg}5xH`(iU4B!|3muOL;aMrvDgPxd07M_Qg6;nSt)-}m!gi;?Fgs@h;9>(ig;}jE288i+#Y3Qk-G`HXY>2RqDk^!bW}1<-n27+o9YkUFqE@hWT$sEGBWB#7;I~f_@96>io=Is*Wxi3dj=yDF2stMpCj&i%-V!=qHxf$G;nHvmJT5culN${gL{dbblR)ni^MIM!=lM)vV0~W#bFLNJIGc*!s;lZ|M_XXk1a)AYxC5pK!m2r2e18M2~d_^7m%fXfl2=ywQadR!T6PeH+_oPfdL6@ra=<EDcnU29?~jiNP4Z+o2|7Q$%IHGh-YJ~0k<tCU{7=Jx<nV;;`X;?`1vDFXanQ~p72cTo@9ReX#g|q17;`Jopj_I(TKcGg43u|jWZzFN3#PCk8vmn|MtP6XvF}RNoWnkg>PW(>UrpvJT@0Cs=w>Hath%mOfhf2FTJB2AFMm^bnl8|b-RHMJ^aQ32Aw9^0`^IO?lgm+q}o%fCrzf+;>XU-Pfkx7gtR(U_G`9hKQtJPO3-m<(C;8!FW|&52aocDZ9`u{ULi9}ifO}2C@f@$S~%8HuT*RO3b#*f+nRX7t-3>>G6>x@N$O5GsIx4a&RC@(NqeJo#J<|n8Qv|;=;oS=0ehiSaKRCY&N*U9U7}VaqvJN~O9&8R;fdyd^~(`v_A!B-3y@yPwCZRVCJe^%O2Q;N>oaxb=}}$=t_9k27410FHe}nREsN(q+8KX3*Yi9opu+sLIiz`$e6p@Z`%73zK@s+e*Y8qA)V4D7?pF}lz-Nqum#0~2|L^j;5_kiL`nL<Tf&2bydJBlmyUJe8z^*R|5*G@TA7mBt1}+!a`5DKRyrOoZLa_Q}-7@~&QY|?e$=1zC=y)DYNy;`|QYd{^S!|dlcqf4=k@ihZ;0a)__=NHF>qmFYZy@7<(7|Ld9^Qra^Kyt9``ja!;+xd3HUG828d%bsJ>OGGVZ}BZ6SKDKCOmv*#BX>jJz*3e5FK)8D-!v<SFE%q+ZW)sdikQ)V^2)WZ&&Sb5wY?>u7f6(XI~kv8<(}61~B=&vAPZQ%kqAgA(H&TTeTp7sR=~mRyl#6WXHF33kZF#=6Mp4D}!pwpQVM$<bZojf>on1gql2apG@FJ9HLmv0E7K!82(N|ZIX7f%r$rIY58t2_$*rl?huMv^N}-Eh?{rcx+n+aGXlPHA!mT))T#9Vllgo6HOHbWeI#FT9!rs}v-rXysQAWR|2Tsu00'
NH, HS = 1024, "114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML, NSW, ADV_LEN = 4789, 2048, 264
BWC, TGTC, BPR, EXG, GW, CT = 572017130686, 64, 48128066548198137983084182, 26094, 23758091843277485, "77.611424792348"
CS18, TAU, OVHI = 40000, "67.736238212045", "67.700293052094"
PS, WS, OS, AS = "3167504a4eb1bd5043a8eb50dbe00fa542678f69cff381310b88814e299cba6a", "bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292", "2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97", "2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32, M64 = (1 << 32) - 1, (1 << 64) - 1
IV = (0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19)
K = tuple(int((p ** (1 / 3) % 1) * (1 << 32)) for p in [n for n in range(2, 170) if all(n % d for d in range(2, n))][:39])
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M32
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
ch = lambda e, f, g: ((e & f) ^ ((~e & M32) & g)) & M32
mj = lambda a, b, c: (a & b) ^ (a & c) ^ (b & c)
def fixed_one_lcb(w600, alpha_inv):
    n = len(w600); sc = 10 ** 6; rhs = 1
    for u in w600: rhs *= u
    rhs *= sc ** n
    lo, hi = 0, CS18 * 600 * sc
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if alpha_inv * (mid ** n) <= rhs: lo = mid
        else: hi = mid - 1
    assert alpha_inv * (lo ** n) <= rhs and alpha_inv * ((lo + 1) ** n) > rhs
    return lo, D(lo) / D(sc) / D(600)
def t0():
    dc = lzma.decompress(base64.b85decode(DB), format=lzma.FORMAT_RAW, filters=F)
    mb = json.loads(dc[:ML]); rb = dc[ML:-ADV_LEN]; adv = dc[-ADV_LEN:]
    assert len(rb) == NSW * 4 and len(adv) == ADV_LEN
    o, c, sm, fm = mb["o"], mb["c"], mb["s"], mb["f"]
    pk = {}; td = tw = 0
    for m, dv, wbt, pl in sm:
        td += m * dv; tw += m * wbt
        for w, oi, v in pl:
            k = f"{w}:{o[oi]}"; pk[k] = pk.get(k, 0) + m * v
    po = int(hl.sha256(json.dumps(pk, sort_keys=True, separators=(",", ":")).encode()).hexdigest() == PS)
    bw = sum(c[k.split(":")[0]][k.split(":")[1]] * v for k, v in pk.items()) + 3 * td + 3 * tw + sum(nc * (3 * (kf - 1) * wa + (kf - 1) * wr + 3 * kf) for kf, wa, wr, nc in fm) + TGTC * 67133
    w600 = list(struct.unpack(f"<{NSW}I", rb))
    wo = int(hl.sha256(rb).hexdigest() == WS and len(w600) == NSW)
    wm = sum(w600) / (600.0 * NSW)
    sd = math.sqrt(sum((v / 600.0 - wm) ** 2 for v in w600) / (NSW - 1))
    lo_m, mu = fixed_one_lcb(w600, 1600)
    _, mu256 = fixed_one_lcb(w600, 25600)
    _, mu65k = fixed_one_lcb(w600, 6553600)
    hrb = lzma.decompress(base64.b85decode(HB), format=lzma.FORMAT_RAW, filters=F)
    wh = list(struct.unpack(f"<{NH}I", hrb))
    ho = int(hl.sha256(hrb).hexdigest() == HS and len(wh) == NH)
    hm = sum(wh) / (600.0 * NH)
    hsd = math.sqrt(sum((v / 600.0 - hm) ** 2 for v in wh) / (NH - 1))
    wz = (hm - wm) / math.sqrt(sd * sd / NSW + hsd * hsd / NH)
    _, muh = fixed_one_lcb(wh, 1600)
    _, mub = fixed_one_lcb(w600 + wh, 1600)
    core, o18b = adv[:192], adv[192:]
    w64 = struct.unpack("<24Q", core); o18 = struct.unpack("<18I", o18b)
    assert w64[22] == 0 and w64[23] == 0
    de15, da15 = w64[0] >> 32, w64[0] & M32
    al15, ar15 = w64[8] >> 32, w64[8] & M32; al16, ar16 = w64[9] >> 32, w64[9] & M32
    a17, el15 = w64[10] >> 32, w64[10] & M32; er15, el16 = w64[11] >> 32, w64[11] & M32
    er16, el17 = w64[12] >> 32, w64[12] & M32; er17, e18b = w64[13] >> 32, w64[13] & M32
    ds10 = (S1(er17) - S1(el17)) & M32; dch0 = (ch(er17, er16, er15) - ch(el17, el16, el15)) & M32; dmj0 = (mj(a17, ar16, ar15) - mj(a17, al16, al15)) & M32
    seen = set(); p144_ok = 1
    for i in range(18):
        for j in range(i + 1, 18):
            u = (o18[j] - o18[i] + 0x08200480) & M32
            if not (u & ~0x18600d80) and ((u >> 7) & 3) < 3 and ((u >> 10) & 3) < 3 and ((u >> 21) & 3) < 3 and ((u >> 10) & 3) == ((u >> 27) & 3): p144_ok = 0
    for b in o18:
        for k in range(4):
            da = (b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0)) & M32; db = (da - 0x00200000) & M32
            if (da & 0x001fffff) != (db & 0x001fffff): p144_ok = 0
            for d in (da, db):
                if d in seen: p144_ok = 0
                seen.add(d); el, er, al = (el17 + d) & M32, (er17 + d) & M32, (a17 + d) & M32
                ds1 = (S1(er) - S1(el)) & M32; dch = (ch(er, er16, er15) - ch(el, el16, el15)) & M32; dmj = (mj(al, ar16, ar15) - mj(al, al16, al15)) & M32; dt = 0x18 + ds1 + dch
                if ds1 != ds10 or dch != dch0 or dmj != dmj0 or ((0x80000040 + dt) & M32) != 0 or ((dt + dmj) & M32) != 0x80000000: p144_ok = 0
    ao = int(hl.sha256(o18b).hexdigest() == OS and hl.sha256(adv).hexdigest() == AS and p144_ok and len(seen) == 144 and ((er15 - el15) & M32) == de15 and ((ar15 - al15) & M32) == da15)
    ln2 = D(2).ln(); pt = (-D(TAU) * ln2).exp(); phi = (-D(OVHI) * ln2).exp(); ov = D(100) * (D(-70) * ln2).exp(); lm = -D("0.61").ln()
    prs = CS18 * (CS18 - 1) // 2
    ov_ex = D(prs) * (phi * phi + D(2) ** (-32) * phi) + D(4831789056) * D(2) ** (-256)
    ook = int(ov_ex < ov)
    def sc(m):
        pw = m * pt - ov; g = int((lm / pw).to_integral_value(rounding=RC)); assert D(g) * pw >= lm
        return g, ((D(g * bw + EXG + BPR) / 59073).ln() / ln2).quantize(D("1e-12"), rounding=RC)
    g1, t1 = sc(mu); _, t256 = sc(mu256); _, t65k = sc(mu65k)
    ok = int(po and bw == BWC and wo and ho and ao and ook and g1 == GW and str(t1) == CT and lo_m == 3081279440187 and mub > mu and abs(wz) < 2.5)
    assert ok == 1, (po, bw, BWC, wo, ho, ao, ook, g1, GW, str(t1), CT, lo_m, mub, mu, wz)
    return {
        "n_sw": NSW, "n_holdout": NH,
        "w_hat_x1e6": int(round(wm * 10 ** 6)), "h_hat_x1e6": int(round(hm * 10 ** 6)),
        "welch_z_x1e3": int(round(wz * 10 ** 3)), "lcb_m16_x1e6": int(mu * 10 ** 6),
        "h_lcb_m16_x1e6": int(muh * 10 ** 6), "comb_3072_lcb_x1e6": int(mub * 10 ** 6),
        "time_m256_x1e9": int(t256 * 10 ** 9), "time_m65k_x1e9": int(t65k * 10 ** 9),
        "ledger_ok": int(po and bw == BWC and g1 == GW and str(t1) == CT),
        "s17_ov_ok": int(p144_ok and ook), "w600_shas_ok": int(wo and ho),
        "adv_sha_ok": ao, "lcb_m_exact": lo_m, "all_ok": ok,
    }
def a256(a, b):
    w = []; c = 0
    for i in range(4): s = (a[i] + b[i]) & M64; c0 = int(s < a[i]); s2 = (s + c) & M64; w.append(s2); c = c0 | int(s2 < s)
    return w
def l256(a, b):
    r = int(a[0] < b[0])
    for i in (1, 2, 3): r = int(a[i] < b[i]) if a[i] != b[i] else r
    return r
def c39(iv, m):
    w = list(m)
    for i in range(16, 39): w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    a, b, c, d, e, f, g, h = iv
    for i in range(39): t1 = (h + S1(e) + ch(e, f, g) + K[i] + w[i]) & M32; t2 = (S0(a) + mj(a, b, c)) & M32; h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(iv[i] + x) & M32 for i, x in enumerate((a, b, c, d, e, f, g, h))]
def tn(sd):
    s = hl.shake_256(bytes.fromhex(sd)).digest(160); v = [int.from_bytes(s[8 * i:8 * i + 8], "little") for i in range(20)]
    a, b = v[0:4], v[4:8]; e = [(1 << 64) - 1 - x for x in a]; I = lambda u: sum(x << (64 * i) for i, x in enumerate(u)); ia, ib = I(a), I(b); m = (1 << 256) - 1
    iv = [(v[i] >> j) & M32 for i in range(4) for j in (0, 32)]; blk = [(v[4 + i] >> j) & M32 for i in range(8) for j in (0, 32)]
    h1 = c39(iv, blk); b2 = list(blk); b2[0] ^= 1; h2 = c39(iv, b2)
    h_iv = c39(IV, blk); assert h_iv != list(IV)
    obs = {"add256_ok": int(I(a256(a, b)) == (ia + ib) & m), "add256_carry_chain_ok": int(I(a256(a, e)) == (ia + I(e)) & m), "uorder256_lt_ok": int(l256(a, b) == int(ia < ib) and l256(a, a) == 0 and l256(b, a) == int(ib < ia)), "sha256_r39_avalanche_ok": int(h1 != h2 and len(h1) == 8), "select_ok": int(all(((v[9] ^ ((v[8] ^ v[9]) & (-c & M64))) & M64) == (v[8] if c else v[9]) for c in (0, 1)))}
    assert all(val == 1 for val in obs.values()), obs
    return obs
if __name__ == "__main__":
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": [{"trial": int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": t0() if int(it["trial"]) == 0 else tn(it["seed"])} for it in req["trials"]]}, separators=(",", ":"), sort_keys=True))
