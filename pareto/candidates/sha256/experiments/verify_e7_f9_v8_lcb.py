from fractions import Fraction as _Fr
"""E7_H941 v8.3 (f9_0-only, tightened ER_*, q2+c14-q4+otloop, O=18 P=72 K17=144): 106-site ledger -> B_win, 2048 primary + 1024 holdout raw w600 exact-integer fixed-one LCB, Welch z, combined 3072-SW LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_HALF_UP,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?H({Bhmk+C}oOjVXd+%5S>BoD>szDEv<n}sKFhthm_NTGY{%V1f+8v7Qp3<StJFT8+SlYr7YEwvGNM^IvxByUq3|zF5MJXpf1RJj3*orTPI0=!<vpDtaeB(s^<rUK$R^jMu~M&3K`5fGu!goJ1s2bjL14mh7jrME|-fZvPQLWCJl9=C9?jKdT^UAU%Cv6V08bnj79a-)-*<v3dcX?g`Ar4<}T3m+pW_%H(q+EGR@!stsqz8f;tRWo%BmLu>X%4;CM@M9Q1x{d|0`F8P@xCvhWee!FI^hZ`i+~ji(9(6i#7A_^uvOjUq!AK9|xat8YVj*?ldG#&*PiDB=w|x5m2cKH+RWzW;80yf8ZD#6Y%r?|?Ev?5ntqG_pRh)6tX2yjz`P&T?}O#?GSiQp~1!kCZq;i}(Tqv9o5<4k8I#ohZr*6s^g-waDT-r>CY3v3~p>pCy9chWyjaFw+Z$_nJYxJ|h>?*f{{n!ZU-AJ#pVa1$<a+hiT94!<t2V@llVxDw6aW8HL#@oAK#m>G<lR0CIC@_eu@rrc@tet|?M%?BWmpp_$0M%h}UwC)9H;Nl2Pzo(DzSbgxMY4FdMsDF?`98tY4m>Ymq<6wxP^2C|86NVXdIN)7puy40WHO|Bojotyk5a)iKNHdWMDn%n61Uq`rI6HFojb((-HPMdh^hvS8^DfYuUY)(LD9l>>mXU$X(6&p2Q0I`kdor$curN?ZsP9lE1_RhFxY#kjba}!G2?&GlF5F8D2IhJs_?<!C#W85DB)hXIoK(~_bx&jrgJnM!)KBF_%*;Kedr}nvF{DMOac^dpyMsSBTpXM-XpI~<&DA~K=R!Pyach`G!4JeoZi19f8(tlgbbcg*j`ew6G%9C)$^zrM_*Q&XuOdq;4YBhQ)P;xGu?OL~!B#C}pJ`}+xHF=^IlNeFdvbaB&B#tf5%&>WLn0#C)&544$iEqm)t~Wg24g{63#=q2TQ%$b|AFF{3y3DCn)(Kuns7aedv%+P&_gK)t6`oN7@WUQf7l_^^RrhzRR1HXrUzZ$&!H|sh>GHjAg@DqIXj__IZZc7>O<T7fyG4@!2I}!1JY8?s-=%aV)O<>YfH@b1364x!xFG;t@Kkds;6aoDDI$=%UoKs3fbE5icS=G?ZY;HQ^%7Sg)?>dgOUa0{nNq~_z|{w;d)E8`?z9117A10BLOB=t#S)S%WR|v3*c5{8JROG6!QvSQ^=lWGZ(0R)#bZN)Ua4!+v#GxYGU;q}g|}NDMdyemr-)Ye$}}2HJ?I@#(oQb}OA=~L1(4iye&ut697s*$81APZ)Ic6c<qZ;}P<>e`Ifr@sM%)fxW6pC$zm!%xf)-c0w}P?e7mG-Y16xq_KqnQzuxJy)@w9<ql=(+iWgFQY=*(A{on3A64DY7uG-X#2Jmc<Z+s_}jbcpZ!NAHw5`%BGU*L#qIly?lWoVB(@w5^0?g#H(J5Ih$*&`h6OUc3hluNJd5{05>SQD0tW0A2b&E_<gd#L@y--o6Mn-FuT2Uwn640k<0$=3`DvnLtz|wgx_^koU^Wtttk6dSjZ?p=K2GnN=vvhOgt!k(W=7r2t;@yr{>#dhcUSDi++}lIMQc;B*>=ZE020RbgHW71W9|y+KfA6NlCVqQhVRak(cRa4EvYqQ!;g<T6<w^E4#xDl<n&A-bPI&a89+V`0!vI!b4XQbFdBa@XY9jvGF}M~MP(l?WRq%qTnYx;3j`3SKLVJa>O>u3?GcPI9471)cO^m>jl<z<sCClU(r-gW9rK#NlSp+*Y{(spWT2fh}YWoSf{{FK@#|8UkCmMbFs1Sk7E;c3_`7H)TlhgVb0a0+TRHM$EBIbrzRBo!WN8{dbK9J<}sB_DV&)FYd!yr%|4ois`k3EINp{cg5-K!!GjP#j}z1gr~~mYJ3W+8R9~v-6QN2RS(=GJ-sn3DW+`|isIEJOYN?VC9CHnj0+%Ax#$jF12>L^VyF`}7O~#ZU({=Qu(dT_CZ7;BMKhkD<2(W=3`M2y10Ow2Ae7HEF2R%tT0z33P6d3OeYi9uigcM`nA-EGeQVg#OCicC>C=X$Y?BuhRSx-aM(AvD9IP6_K`gZW%jRxp#Pu-?!oOYx<hiikM0ntEc!;Qrl5pOr@_XmiYRtms4s*9-1oSMAIOwSza+H*ujw=}jQ0Pa?8W)F+C8x#!{NW>-5+8UD$61tUT|Kn)`vM`U&V6UJvAmh|V&^J0e;74v2SL-1^tV4J=yyW3cJ6q%x<3lFN`z1&fc_W8m6fEVIYcO+f~wA(x{c2vdR+Pl_80AooV*8NxoGo<^0-bH%VYJXulq~pED0K(;l>r>)(Wc<ncu#5ks=}&3`#*qO2tDo<&FLK7EL<v><&B%FFt~<URT=Gtdi{d@7TEu40(_v$KJ?V42aIMG;MmZil;o{#hwN)k<JvLb$eY){D7@v(}+@vF?a)Vo<&I@2QG=Dyf0^Nwr8I-wx!~b1}5=Ti%AVQg=`cmWY2&BK&W;G7m_qyMqH5-OdGP0y(uHN#OX(doom<uc+_{b>}w-oA8Pb+w%kc99bQPv5q{nhF8iFa!CNO|Tdt%mu#Ctq8XViRO3i9XrcH_*lR#B#C8-op2ylmQ`vcZx=FO;M*9_m`8Y1=adnNY(xLh3i`EIObG|M5_2BwX{jZDL7@X@?Fjw)VVS05lKqiukEvQV7Z_7-gl3Uy22a*cRN>L?V01UZpni!1aMBAOxPX9oyz^lY8LP#;s<11P%ql(w`X9nN71H(<0fb7)19JYi7npRww4vnh=tL}Z;d5z(B~`XdfReOaB}NPrC3_x&@v&a+-yFk+u%h81}d`fBQtGA!BU*Iw?z_RCySyF^dFeyK}yk#QYmz`O8c$^l8x2-`&co`NGnq&pS=*2CrID2q#8kI()0qphEW{jXp*Nv7;#G$<X5et@B9N;bZM3~9|MF!ZX57XV-xPBYEMRaS3tesw3jMtsfZd_`u~7)t)lt64b_CVCCnUO#_6^xu%_k+$)(?0HgvxbZ9`9?-RA>z$UrDLSH9E{V$~ww-osbyTdwao*GB?+0MoJPt(MwDhLLxw10RIx42pXxA<m?%c+I*CVocT+w$wu|_T#Wjf>t8%qBRX|yD=HLMin6s`hGE@!jg?7bBy=WDE+g1D1fgVc(oo?O@|BXqM-BB&RSMRhfCadzd3-;_jF2jS#9x=uc?Y$}YwzW5rJ7jlB)pj&uw2p7^A^EsBbB*VSaz(c`K6nN>PiSe^ii+j!E3|38fqUJ@^cDWxUN!I#d_^3yX`$Hk%QK%&@X~$dbABBWdAMb>IPS)^Y6(JaB>Lyfz88rkOV(K7exx$=4J%sN9l&m*JzyT&8kCteHrz6^X4-9@Q0<;?Rw)Lfys3=@3Xom17dv`6P9Bku_OVdwF83by2#+8dmF0Xt)aSD#w$*h6fzT7Jah=Itg88GX5Xg~B#*-A{=cRQ{ZoO@Or<UIeFY`~HFL)$;aX!o!cN7ry<i~!jssO$HnJt354XW4#@NI#tDIl5c@oS&UI{PZxBDvXG+U}qv`hkI+`vMCrdbPGrA9Jk(spKFlowVG}IKl9-=p&i(Jx{jNE9u?z(cH=x^JRE2VoeG;)qg8LilDZf!0~mDfnQsRvSU7;8nI+3~9VSB9H%tF=sw4bWAk-HWx}(`9&aWQ@3<@52*65%eXjHYiarfi0zgNVk1&YiNGgSQN%jh7tR-LCOe&08sA-$-8<Nc?>*=2S<iRB#O>J2%j7Q2wU9iZV0k%gGO$I?5Ls%2eOf`55UJwQKx#ug4a#C7Xbb34XEAq8<c>jl&nzC9b3V69G-DVLZuMoGJkNJ1uu`NBM|_kR<Hi23)8Hhv{tt+4%4oAe33iR3;`z(v4)%?PDGCp!31=`-@hJ={1Wr21egxpjzDGk6M3675P=z;;&~I;2?8iIj+-AmY|7x8ICzQezSV6N7#4i+Zt*PQ~EL`~*=`$j^!7%J0<46$j`W2Hd5BA^5ZDga+uw&Dkj(OM~xLXlW#NjIhG2oenmuzaA(uaEvX6elHJmi<;a(SSf6^%U%SBDA-+)A!{FH0Dc2zFM4eV#&5ZLXMU|VkZm{JvBo%MWC>c1GrP)kKBykE-FIOL!oF4&j|cAptekP#J$-p_yJhw|wQSACg{*8?kTMqc`UJD_*ClpP*Vcogj50j(lrqT;_hY;uQ6*yKC63peh%2BYqa^x_w$MM=!36LA<zWK@IqFTAyu8E03fk%hpO{YeO4%zmE{JNX?Bgdt1NMtW1KBS@W=7GtfdJrN6!i3hDDS6ulKm*A)or`hRbAqp!8e1eit>z3#3te*7f_gOT)%)_Y1T)_gM#s_==}La9n75XEuRF1K*Q?%eNZtDG3{Jv^h=V#P-Yu^O2TjGJ3_uFo7(6FBJ$cN&XzXB*##rOQrklZPzlaA*f5W_!LfELURv|o+prkJCb2yQAfiQXS-3WZCQHL9tZIA-g6NP82!_W&9N!CWrVbxl_XmS%y3nZmp#(ydVH#)?8h79~-rU0?COdgncAOuKQ9LZe00!I4HSK~mAltciFu2O!*<&y@^D-01GYi*L7I9LAhVi*Z5I0G~DA#Xhc1r01tpxe0F8vw8PWO1A4~#(h6wN_84JlZ)^D{a!>u|T`^AyoK3|pTz6`S4nBes@IuID}tF54mAB=aRwPkQs2_o=K71*Lvw$h|-#1hGr|jbTdLgl>ijbMNC>zG=sdjO?0}C_rxaa76L{q5bifJ8`Seem)cJhb?d%EJ$K=2Y^s~A{aAL^~jW8&T)NN)lst73?Eq+)xr@P*b3e=S1{q{9Kw=!TDMm&)~kw(OU)k3>ylT*rX`j#6X%-HRXF%Akty3CVti!pik_fIa!|QEIHcNF3xVUrh~wlH@ZK+AmJ?3~)EICkvkAJuepWo_lCvULFfW`yyi2G6Cla%@8-6xsNQJP@Te|1`IxOxRH442xb5}c}gY{KwqYe>h?edDg5+CHY5!hI*vyA+cQ7^sVZ(&kKObvB<{w;L~m&OpybA(+TCjN|&^5l3oiM=MHa3t~zu{d1Ni+~9%MvbK0v>QTS_&JDA>BI7Wkltwy2hef^t_=?H4WIwxi)gyV5<fd;1rRi$-7+Fx5JCDPsb<Jn#=l4Ytj!;=7tHPKnKiRqR|hLYS5cIIIsx0~u@JfZvsa{0Q986cAnggUCN_C+1cPnWn5}lzKIM!`0Xd}9)_&|(0^v$y-7eTzHzP5E?pN1Tg(`Kon1iyN7N5Tn=JCk!a%lA1;vzqtyNJ%cKm|Ie%D7W{5!O^g?j{gRVx<{AWP@{vL<<n@J_+6$B`7!1BDX5xYe^RfR>9|=tPzi%De*ByM6~{w4FkAV8hU37FC|c;<R?oZPJ%w_iL%p5^^{7l1DnhdNniAb`QtBM`PIZlCmc9G_^}tOZ=^$6=kZ~wJM#P?s)EL?D!n4?)ivGgpa96U-m*P~s^((cY;X=^8Z<;`2R9f?%3+$rQN$|Z0NQ|OBdJkAt#X_2QU-brcU5LOX9wM7sT$0P!a#|Ghj?sB61(iL+wHmk@N5X~=SEG)Y9mRNXjx5?#}4rS;^a02M*aThggfI*J6dy5wPpC9V+nJq4dPURV<Os9^xoli^SUWrNXRu{sCX^KLz2TK5W}e9UE=c4bgX4}RT}f~V$E$!hooPRvHk`X1X{oS$G!esIkX62scn=|2St&mt4sI<p&%7e&a#uE4Gqy0CTH&8(p;b{f}Y6;orwzq&UA))hxR5tA=+ia>eV=mRi~_oHar&HYB)=ALrL}j?GOzwm?B{bgoc)BI~zQQ6dB|vNH!K4$d`+RAfyI(e6a}le%(=&f>cyWlIdK2T$0gIc(AWC4yxPqTQVZcJM3lH<1X>9Q%u3%-J~JHVEosaj7sVymDiC)B$Pn!tt)<D;z0V@maw3}<9%XFH)<){pT9^1Cz~ej_*&P}hpK)PIPA8*f!z%Z^k7h)u-(2hU&cIQ5R2R>y@~fCRb53;N7adGSZKc6XvZL25(;JF$^Y=F8(qaMz`X)eikOI<hKMRMdMTd1e!8yvNI;&^sc!xt^-KT(1P~(yi%a*Jo^ia-q#{+H!s$1|IAprPb{TWszG0Ev7xZrH_2#~*?G;*fAn+Ne-9pL8o8i4ZWZVb{eq#9ILKk`X^>04Nc}IyC!aaMb8}m4~Q-YVGI;*qKEJyqnK$&>`gplz6*!h2O{HxvV__dh_<<(|~2pjoG*_7P>N07STA-@1r6R1qGm7(rhN^6gbt)Pz7*+QsR3p|{LHx5-NrOJ)kat4%*eX`lC;;N;j9Hf2wF(RD2P2!QX73g5kW>e=1F|;M~OKfv3@R#j{&o=i*(BGd;ZhXACsVX*Fj;Mnj7~@(r_&d(q*_;7Ryz<1dB@V@nJdU!%wE#Bw`<4{X19|ePrVuap#n!hA&9}a{=U9~b-Hso2J>d0u?ffr)K!A;h^Sk7`<Z)$dU7&D}3Cn_HAAy0?8cr@^rKL`ym#cbw2rbOIyDs`<dR5sA@FGWUNE!dr1#XzHy1PPuFU6|=4_oz~S4uuh^G6WqCk=9oBMS3kX22HnYW{g-zob`2U~jsIQ2>o-?N<;#b*V`IfmaqG792Sm;uF~hg|Wyjto6?;l2IH;+%aj3ZgNdT-X9}0k0wY)I0L_cDGLET)&O4@F{FkNRM>pCKPIJ9)U{r0MeE6Xm^?cwz0!o^M)Hn5j!jzHwt?=msNH_}P@>K-xYAoNcd5|r^{ih-rPXNI_laOgq5#8N{$>)5F+JRyVVW@eO`^60W4f{<)de3msn3Ks&$c20SU&I5fwpci_HQWS0y~hPtjE5@fJg|EPJd0s(^gadmGkrbQi?XPU?X+Ox!0z)9>SG;nR6o><B@sV4#MyTQZ@KGiU<jL2}#-C-cZZW0}vx0>+RP&@Xn*ycXVxd_Af=K?<f~d6WTBSmC!5igDyfNX=Rp=a>k`%&#|~aDFwuc7JxwLjH?0NzO7<jb6_|_b8%|>X=TYrj>vwqoKTczn^AcHu&%dpO{?o?-AZ#g8pUpw?Y#SWyDf#4Ek)mc+<F=I{AkMp+=@wF78}T+{*46G2V!A7aT*>PI_qFrp*}>Ut=mvB#+bSHm@>JHBs_0%Gmw(9GXwbAwB6zzSpcAlyg@Auw{V6-yuq95cU?0DG(maNo5@1v%Oa_eO5pKa|D0UpDZVjHz@e7`RSeOj)0s5op1(ed!6IrlN8B2{tK)4baug?nG#f8@@pr!=wNOKq^>adUFbd6RTNZQ8A8WbEgVL|%Y#uerK%XPGY22$wo8Z|a_bwx_ii}y28(`|}?M$a9X?2NASBYTdr{tg^kKyPN$+XW83Cx%wU%@B3;{_%q4LbJ`=*)>D8b7v2I|H8u@$`W71PWKAUckG;50k85l}dnE5E69z*-6^vB?D=C$iI0Qx{Q}X+&Fifqtajh)>G8j'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4829,2048,264
BWC,TGTC,BPR,EXG,GW,CT=491589966280,64,48128066548198137983084182,26094,23758091843277485,"77.393654614160"
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="498745323f608654da6aff8c4acb6a7a4653e9043a87fbf209af121db09074dc","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
S6B='06mD#WZO4I{*EJqQf|i284Mr9mA1IJlZUDIR%~Ds{Ee`_2j0BjCqjb|y9?d-($%HVQU8U{k|uaBH3th#9HOY=za>do94<5pq@N$;8i3sQ2oz}7yRE5}&D@DugreJv2dB6y+`MuMf*?-`I6vxUF?(z;8Y<Q=j`$!#rG5`!vz%uO!+x%oar&{R5!*yO2>a!i<RN{4u9C(4P$I4<e*qurDw(3u&w_;!Dv#Yur8Va!4-a<}9ys=9Kg`VV*i+I@l?Tx4H;lk%HN~BQyN_AoOEh(|(?!Iiig_pnna`dLXF(7-R+IXem`YgsPha$yhjnmr@<R61K;5vzznsP`_2kFHcRB&CEiH^$>XdBy>iP=1E2buHapZ<D>cp(k3IIvcG;!Q@ycwe_Mzs;R$c;Sb@FY`RvnARZ+*whq(@%1Ig8aMY%N|=e1o5&k>NAiG5z__Ff(bH4T+QTWo;@iTp8}lVtsjsAD49K(BS)vgoaATiDyJPok+{j@aQ$vCK$aqshZ0}NX4pf@np(UO)oubKQZ8~WO%?YTZfm5N&`nsT@27i5@}SB$$i|jOsJ!Bz!KV2)kAx@TT*Nj6PH98e52#6NDIpiwz7fpv@7J`om4-W?5>nmn@p(}**D@jk=E=#{FAOC|4egzQ0^-DB6wxm5nMZdLI~OvjiQ64nbn2W^yACjp(N7>w*RyY>I>yP2oypMXoY%@%L!m7YSz9aI!iz_8X7f@Qn1(ds_*b*t{baxi4}PLr?qcvN3i*_$%W`^ksl%07GO#x`2E*sy>X8;52bG*$1fa=+QR;B%6Fctx3oR=yhqk3;(RklCvlT;vHXC2d>^EMmTLUC;SWEb~1t4Y7f}RY$d(7!CQB9|~C5snL-MO?<64d^Qab1<)PTz(0AV0s`kA2&>7F>D`;c(X!*HQ{NA50xS(P`rvzEUZ(;V?b+%){3{cFZ*+%d$lj7tB@2Mm<m@_TSZ)^EW7cgPUdrs=#iNcAglQM}o+ex5vkgXm-%-#W?5Z&e6t-1a-rwrNdoQf^RW?VaVrdLie0$yOP_99?UOi`RV;Sx8N;F(8YztA>tNXM*#siq!y!StHT38)&W@C^)f#$6|s4^X$(S$txk=8mnWn3vX&MH2!osz5j`#&QYE`yW#!z~{iqz~JD=36s!FgQ&rxEDwI!cmME#}WJ84vDvpS8RALd=p0_tzk$+1{XmKsr+t0fX460++U8p*AROv@pf8>vT;EX?hiHot}>A##>`G-|>2=_FxP#L_NB-c?@(af|*@+gxMt#I+{3xgn6A#Y<SHJ_+lkZ9?eOhzkFHXEXOLu|bu`K6Xg|<uFQ2_dZNjo@8A7Z;~h1d505z_(~YG8(fWAQ+oWcW+4'
S6S='25c8816c9ae7982b67abeba75c5ac99da0b95042ec11fcb5f9a36a6d7659a1e7'
S6D='r39-v8-oci-holdout-v1:drand:6771943:33845029f11f5fbaa1e7c73850ad6a7614c720f7fc33b1a64ec2a7eb7c323040'
S6M='6b95b1afccd951c4c8e880fa25c89e3bd087dcc665832d061ac8421f96030ea8'
S6V='84c9f52bb5297f2ad0faa1863a409128131ed7b41899534224a22433727e1eb7'
S6C={"claws":1017600,"d19_hits":1075208,"f10_hits":84000,"f10_pre_hits":5613941,"f9_hits":1017600,"fin25_hits":1413457249,"fin29_hits":353364312,"fl_h7_0":154200,"fl_h7_1":77700,"fl_h7_2":77700,"g1_hits":32,"r10_hits":2306016,"r10b_hits":2302016,"r7_hits":152000,"r8_hits":1730016,"ru4_s2_checks":8518448,"s15_bm_checks":29500000,"s17_hits":40000,"s1_pushes":1638416,"s1_slow":19500,"s2y_lanes":44178114,"s3_kp_calls":2807001,"s3_lane_trips":11227820,"s3_mask_evals":39227168,"s3_mask_lo_evals":19368941}
u3=lambda b,n:b''.join(struct.pack('<I',(b[i]|b[n+i]<<8|b[2*n+i]<<16)<<2)for i in range(n))
rh6=lambda x:int((x*D(10**6)).to_integral_value(rounding=ROUND_HALF_UP))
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
def chk_s6():
 sb=lzma.decompress(base64.b85decode(S6B),format=lzma.FORMAT_RAW,filters=F)
 ms=hl.sha256(S6D.encode()).hexdigest()
 rows=[json.loads(l) for l in sb.decode().splitlines() if l.strip()]
 c_ok=int(hl.sha256(sb).hexdigest()==S6S and ms==S6M and len(rows)==6 and all(r['rc']==0 and r['cap_aborts']==0 and r['rng_calls']==2 and r['cvs_run']==98304 and r['seed_sha256']==hl.sha256((ms+':sw:'+str(r['sw'])).encode()).hexdigest() and all(int(r[k])<v for k,v in S6C.items()) for r in rows))
 return c_ok,len(rows),sum(int(r['s17_hits']) for r in rows),sum(int(r['g1_hits']) for r in rows)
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
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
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
 _,mub=fixed_one_lcb(w600+wh,1600)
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
 wb=list(w64);wb[10]^=1;cd=1<<50;vg=vrf13(w64);vn= not vrf13(wb);fc=dchg(cd-2,2)==(cd,1) and dchg(cd,1)==(cd,0) and dchg(cd-5,10)==(cd,0)
 ao=int(vg and vn and fc and hl.sha256(o18b).hexdigest()==OS and hl.sha256(adv).hexdigest()==AS and p144_ok and len(seen)==144 and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 s6ok,s6n,s6s17,s6g1=chk_s6()
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC)); assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t256=sc(mu256);_,t65k=sc(mu65k)
 wp=[x/600.0 for x in w600];whf=[x/600.0 for x in wh];wa=wp+whf
 gs=[wa[i*512:(i+1)*512] for i in range(6)];gms=[sum(g)/512.0 for g in gs];gm=sum(wa)/len(wa)
 af=(sum(512*(m-gm)**2 for m in gms)/5.0)/(sum((x-m)**2 for g,m in zip(gs,gms) for x in g)/3066.0)
 m1,m2=sum(wp)/len(wp),sum(whf)/len(whf);v1=sum((x-m1)**2 for x in wp)/(len(wp)-1);v2=sum((x-m2)**2 for x in whf)/(len(whf)-1)
 se_d=math.sqrt(v1/len(wp)+v2/len(whf));max90_pct=max(abs(m2-m1-1.644854*se_d),abs(m2-m1+1.644854*se_d))/m1
 r1=sum((wa[i]-gm)*(wa[i+1]-gm) for i in range(len(wa)-1))/sum((x-gm)**2 for x in wa)
 a_s,b_s=sorted(wp),sorted(whf);ii=jj=0;ks=0.0
 while ii<len(a_s) and jj<len(b_s):
  if a_s[ii]<=b_s[jj]:ii+=1
  else:jj+=1
  ks=max(ks,abs(ii/len(a_s)-jj/len(b_s)))
 med=sorted(wa)[len(wa)//2];sg=[1 if x>=med else 0 for x in wa];rn=1+sum(sg[i]!=sg[i-1] for i in range(1,len(sg)))
 n1=sum(sg);n0=len(sg)-n1;mr=1+2*n1*n0/len(wa);sr=math.sqrt(2*n1*n0*(2*n1*n0-len(wa))/(len(wa)**2*(len(wa)-1)))
 h_ok=int(af<2.217 and max90_pct<=0.005 and abs(r1)<0.06 and ks<1.358*math.sqrt(len(wa)/(len(wp)*len(whf))) and abs((rn-mr)/sr)<3.0)
 ok=int(po and bw==BWC and wo and ho and ao and s6ok and ook and h_ok and g1==GW and str(t1)==CT and lo_m==3081279440187 and mub>mu and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,h_ok,af,max90_pct,r1,ks,g1,GW,str(t1),CT,lo_m,mub,mu,wz)
 return{"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":rh6(mu),"h_lcb_m16_x1e6":rh6(muh),"comb_3072_lcb_x1e6":rh6(mub),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"supp6_non_holdout_ok":s6ok,"holdout_nonce_present":0,"lcb_m_exact":lo_m,"all_ok":ok}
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
PF8_EX=_Fr(1,8);C9_C=(0x7d7caace-s1(0xe0f43016)+0x428a2f98)&M32;FX10=0x3ffe3c0f;DW9C=0xeeffe000;F9T=0x06020000
O18C=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c)
def f8p(w):b=(w>>31)&1;return not(((w>>20)^(w>>16)^b)&1 or((w>>10)^(w>>27)^b)&1 or((w>>3)^(w>>14)^b)&1)
def f9p(w):return((s0((w+DW9C)&M32)-s0(w))&M32)==F9T
def ck18(d):
 wl=(0x3b283423+d)&M32;wr=wl^0x80000000
 if((s1(wr)-s1(wl))&M32)!=0x00203000 or((s0(wr)-s0(wl))&M32)!=0x11002000:return 0
 el=(0xfbcdc570+d)&M32;er=(0xfac58d71+d)&M32;al=(0xcfa71a15+d)&M32
 if(el^er)!=0x01084801 or((al>>31)&1)!=1:return 0
 d1=(0x18+(S1(er)-S1(el))+(ch(er,0x542b5258,0x907dc1a7)-ch(el,0x542b7058,0xb079c1a7)))&M32
 d2=(mj(al,0xc045ca46,0xafffc9fe)-mj(al,0xc647ca46,0x8febcbbe))&M32
 return int(d1==0x7fffffc0 and d2==0x40)
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(256);v=[int.from_bytes(s[8*i:8*i+8],'little')for i in range(32)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i)for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 m0=[(v[i]>>j)&M32 for i in range(8)for j in(0,32)];m1=list(m0);m1[15]=(m1[15]+1)&M32
 cv0=c39(IV,m0);cv1=c39(IV,m1);s1h=f9c=0
 for cv in(cv0,cv1):
  c9=(C9_C+cv[7]+S1(cv[4])+ch(cv[4],cv[5],cv[6])+S0(cv[0])+mj(cv[0],cv[1],cv[2]))&M32
  for ix in range(512):
   w=(c9-(FX10|(((ix>>6)&7)<<4)|((ix&7)<<7)|(((ix>>3)&7)<<14)))&M32
   if f8p(w):s1h+=1;f9c+=int(f9p(w))
 bw=v[8]&M32;f9h=sum(f9p((bw+i*0x9e3779b1)&M32)for i in range(256));oo=no=1
 for i in range(8):
  sl=(v[9+(i>>2)]>>(16*(i&3)))&0xffff;da=(O18C[sl%18]+(0x80 if sl&32 else 0)+(0x08000400 if sl&64 else 0))&M32
  dl=(da-0x00200000)&M32 if sl&128 else da;oo&=ck18(dl);no&=int(not ck18(dl^1))
 obs={'add256_ok':int(I(a256(a,b))==(ia+ib)&m),'add256_carry_chain_ok':int(I(a256(a,e))==(ia+I(e))&m),'uorder256_lt_ok':int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),'sha256_r39_avalanche_ok':int(cv0!=cv1 and cv0!=list(IV)),'select_ok':int(all(((v[12]^((v[11]^v[12])&(-c&M64)))&M64)==(v[11] if c else v[12])for c in(0,1))),'s1_f8_hits':s1h,'s1_f9_chain_hits':f9c,'f9_probe_hits':f9h,'o18_live_ok':oo,'o18_neg_ctrl_ok':no,'pf8_exact_num':PF8_EX.numerator,'pf8_exact_den':PF8_EX.denominator}
 assert all(obs[k]==1 for k in('add256_ok','add256_carry_chain_ok','uorder256_lt_ok','sha256_r39_avalanche_ok','select_ok','o18_live_ok','o18_neg_ctrl_ok')),obs
 return obs
if __name__=="__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
