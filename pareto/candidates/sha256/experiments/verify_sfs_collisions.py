"""Double-Claw v8.1"""
import base64,hashlib,json,lzma,math,sys
from collections import defaultdict
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,localcontext
M=0xFFFFFFFF; PREC=80; OUTW=Decimal(10)**-25
D16=(0,0,0,0,0,0,0,0,0x80000000,0xEF002000,0x80000000,0xEBFBCAA8,0xFFDFB000,0,0,0)
CLAIMED_TAIL_LB='-73.276010'
CLAIMED_MU1_LB='1334.2970'
CLAIMED_MU1_1WAY='1334.2970'
DED_EXP='-92.0'
EXPECTED_G_WIN=4237005251176126958
M1A_PASS,M1A_TOT=32768,4294967296
M1B_M,M1B_N19,M1B_N20,M1B_CAP=8192,524288,65536,384
M1B_MEAN,M1B_VAR='25.178711','146.051076'
M2_HITS,M2_TRIALS=18765,1099512119296
PB_N_EXP,PB_CAP=8192,2050
RAW_4096_B85='{Wp48S^xk9=GL@E0stWa761SMbT8$j;2<j=<6Qs_6&56yS#H>t(Izl_lYBTq4Fkv82+iLve`<VF8ua2l{}l(?#IJBR6|d>JtMCX>XM{_v4e!bBC`C0DCe0zW3?WmODSd1)tO)*W@LI8@TX!cTJ<9ckf7cvNF~mQYjL;-o5uxn*lka5}RQWCK@R@g;TA~lnYByvALHSHd({3ZOT~Ogp4m~YPa)S%q_MvqN$VjO^VDP}XV^Wv|WRP8!)9kV$34W1Mnf>ug=!H@J(@9Qz%QTp-pP`zk+<QKtG+_Ei<C(ixv)bPJBB9_CIh;`aBv^Pj^p0L?)dBZ)@A>h;kU9jN64F$7O$vv!b%Ss7PnrUS;=}rhrUG57Aq`twZxGhJyzQ!jy_)Q*`sub|<0$T<#z}QL!^i@pnhK0nKdkyoh-|CT8gTUt)wjxQ|5HpnUy1Wn99)RC(TC4Y)mlS)m3i&%es0zJOYsu9FfL`ihVLijl_7yHwiJf<RO*n7>#S0Bw)(gz|FeQ%Icfj)*J*A^+GFU5;$d3M!l)Yd3k_+E%HK{mi(&fNfo?BwG9d(va;>w8JX!66%L|iG&q*R<_oh;8bL?VRqQDuHH6l1osaC0{Jkmh~EvP$0<`sB-GPr0#DO-o@-z=4yi%3764;yD%vU#Xz-1?ZsqoT1ejRJ|KJSX&d-l(I`fHLLL2DjZ}_Se;dl10{k-iC%WjP!ME70|0hsIq&2uBwUl2x{DJ`}QYQnX$A8&3WlkA)?_;mxSC{G{pP)^rO--6Wx=f$)hT3mjG`xQ`!u?OFq_^rMY%<@=+h(ua@0>eA5iq&oLF5(eN~+73h+}$1R`utvXIHc4+MbDQ!U{cnVjquf#J|cOp6vf@AG%-=|x!(Wf}k6xs`P*41U=6~%90g(31Sn+zm~SyN{Llvl1mA(Yf${ule#IRL5-u+0=@M{Km^Yj4mOR731yku#<2y_b%CmB7aFkMuNaoN)k3nl)yxW_kPhs4r#LcFu4iD_hN$=d-%2SI>`w(#7!Rr?4Xd;8YvHojCRkh77csm?Rde8c<9}l=rdah@NFlsNHIrc*;6~>nM8G!3*tYI?9m4H1p^SC!_CBHxgE>bf?U3X@>}>yU6l~z9vZ_I926nGpxmtqYYf-A)q%Z&tnh#ETFsDv=>$z8rtLU?&-zwCKu`rJaCvjI;E@;?Hs@vEzJ}n?$t}mJRRW0b>M+z2=Lb5C{^RAlL9X-pr4==bxNV0{osb3oVr`)Hosab*`Dq^JZCG5<B^$wkmd8_<j?8}yj$ph`zKXUd=_3&=UAmx_D&XH3zA!Nq&)J?zEeTs7{m)14tM^M0cJn(_->HmICf3qdC;T6C+(OulLJ7Ctl!$Loh4BO-GJ^%&g9Xsma9o?V9Ccn9}P<l2WOL0Wy8de%@TpqRS8QX^xTG(0*}sEnRS**wd3u>tv}7yb(h1hl$dSul8Z<E=Kze>vCjJuCsg4J(`8@2)X_{yNg-KgJR+4-JA)C3rx*qidl{<~=F(AY{dVppU=+Q6Rk7ouD4{srS+DL%OX_N#oV|zKsSgsDiG=JF@I90#Z_(ptH!H*H`z=d2-2^OcG)p$YS?=a1PJXnY`y))FMiK=v(vyt+12pCBKFE$qI~B#(J5=gyaMH+dm#gvWIQ&iYb+FeU`Kh<YC^G@sx$%+lVLwyua2uX&Y@5O~g+c;qmlC9w(!7ms^9i#~rT^W`UmY$B6vMOdbEcrvVd+rXyyIn7KDdxnt44^=LLz<YI1jFE99P-k)@@yD24M=p{gS<LXB2n2`D>*sTd*N(fNt3h=)gM`gZb!DC)x|!VgayM@=!<iL=jA9HUeDfpE6NVtXKWE+_&W8ACRtx;t(9J*`PmZLpX&F$WWp>l<!tiXAj$|Mcf*{sMN8dq?~va$^2?}rfP@*`O@`PKTf|@f29hA?OwSQ5dtb8xu+dyiuHN}UZB{~)_iR?|8vn4D3L=Wf1y)ivdl2x%+rg>l=ZGW1e+lU(2@6&$bLZNzAK?fsgi8*pX`ROd?dVO9Q<Fk-gs1}ixmV6wpA;0cZT46OSN6}uEC93EC5%G=x4tPvvGkStaC~?Oz<pD;+Bs}<qeKL2au}N*eL?`rZ4Q(v><a)gPmM)C@0{CaCuHAnp<tcN;5L6Y1;=6(xf8R&%CtQBd|1%99=))`7N3(zF@W!7T8XZlOd{OuC0U6$>_%k&=|s7nCpCVg!q<{cY1)fKNcBBYyH_Y+9ZXAP_3B}VF&>rQC2$7Uo&RG;mwwlCn!U>{-Zox$Ot@o24>FoEu!G+PfB47r84Q<a<1NAQLi-!=sF7om3P2i7icH3<}t+bMvK6TuWeop(;~XQm>*5h+A8iK@s-_l+Sv0Z<8H#AOkqB>sd>zaNB8M9_XidIjA0%}ySB$EaXHi<!jPBZ+7NeR6$|SbL$}NBQ3GA0^T?rB2!{Kv3+mc^*GsRKBkg~k8Lf}!N@CnKW8lH$gnil>I!10RV+_(IGqL~r`*yHD&#r51xb-KTC=f`9c*<=c^_bpnjUP6)Z5QLjHIB2hWX&oji+cO%-eAV*t1ZzmJey8os3}V3$<rbipcPV2mafmfE=C%}%~>~-fxZX$jUXGO8y|taep=g!k4%*Jt-~GV^7MgZyE>h8Vfo|{v8PI#tG+LakTAs@D(`FUQV33uHDO8Ru4V^hA-g5q;2uNVAKJ_RgA~+)vp5G7JUe(mRYJy`fKt>rk4|w|rYEgx3F0FrkO&VqpF)t}4)FG>uQSYu^Y!C5^Dj(p)u$EY{4D8WPr7ku*zs@I*P($If#f7A4TGuBxQ>o1vML7}PU(0ek;dQMII2!LZgz3%oF|Dj727Mupw2cX7{4*^nD5cf%=4%Y=D`F`*MW7@9_LdrM0%GcUDTEOf8F(xgqRZn<(5PIhaA0g#i|;44@DV7Bf7y!7KYjBm*|(`IDAQq;C$Xkyu!uGWOFHdrt;%D!J7+>j_4hc<f?^N3{Z}FKgN_B_9qkDw6v_~j}Ca)-b;2NwbNok=V|I`2h0#RM%Fd1xa4hp-`|{-yOp9uIWYafSEOkb(%<Hj3Gis*r&QTP>$ZM0VnDJ#I0}!HfNA+n-Sa42sugtMiYkjtq`TK4E$%m72!`VtY#K{~Ik!EfP)iq?5ccoKWG(yZ5?En~cNO`x)nX$7VWDEOw|mAA8G{4QEiONkd8l}bmu*D+>@CI8em0Oi4SaaK$srltPs>YFHB<rmPWIktV0GuFZZERFCH9a6<u5Z48${{@MLR(KP(ng@=?^hE)rq#u(o(Z;&*GsQdLor_(;b3KmTbgc<jC?eSq3#28D|;D*HFNl+M*E9k2Sh6o?Ui@zwt%HtMBX-k?OmxV$WGixQqkAPjXpHTvInh0dW?_@CLgNdPaGfN>0Q|=%E?6Gx6pv!b6kXs=;QG*co1rBRCM!uj0iZ3i#mfBieuO8oJ51NeyM7ic+L48cX|dA>_EwIpuQ7d=+pG8ZtE8omh=x<`fGb*2jO<?7=~5ue1x#Yds^9=UsAk|Eia7Uu4kt!aAr*iVzHp*Nhw7HZg?&pl{)nmF-akfI0c!#$_#ER>OKVm!p5L^TwmE!&2g;DUbT;mlBVQFQ^wdJyZfpA1ow(RUp!~GTja~53TM6-a>$N19_PDQ?05bq0mp1!|{DnK21KS8w4FTdz59O6PKHE((r)j4&z~B)BlUHC-oF-CR={omC(OF27W^`cYY;_*W1&u=@$LV&?{~<WhZ;Z>*CQYEq0R!-Lus=g!KfGKiO>86A(62uni6cN-{U}LQAttUQFih?9gsG!Gbo_*D`I&(et9lvkv`kckgDp@a|wKqEzP;`Lr<1W$SROK_9Q2L#9)_eNdojO6*m;%7h)=M!9p3K;2hoiNS5?9e7k^Uy=^f_;%M+fTjWkvB;Y1ggv_!*LH`=UOf<H!czEAT2prG5KUD@Vu{EhOgE_&>r*YQ?8Z_mV>{AO!$9`fs%9Ye^=7$&OA80MkKKgg4n$PFcGoMiyjN&cE~wZSme8`MQzt*cjJK4FL-ab8q<Ov1x-JIsVL?<4Oa~OEdl0tV$7oo|D%b{A?tzdkl(^n4-qux`wDGvGYv*$wAbdofR-OjUN$7IfX`)3uG&bwwWSYK`6#)xd8njd1H7v9ZKe|31dKZem$N)^n#*j@yF$zQz$66)_F$}22qi+nl%mCb9*r_?22dL<F6;Iz8$R-DkY5X&C;U#d4uT<Jrn9wbnFHiJgNNarkjl5kRePwl0yh+B6x0n@RWi`|6VWl|PAxuplSN$>eJ;8R5j6Mu@pEq_Cgs5tq$5bRZPQMFvGsHgopTr8X)5JAVgEDFx*}wti@lM%Gx2ZgJsN(fjIP=GO#GX|dyK)Q$;<No}^M|3r+$GG}Z-+%`bHKU9bz4+3Bl924De_#}*y~HpRboGg%xf(!r67F!Wv}N+$>996VTGc~+_y=t+5C_TnXstg$IR>Vtl1eL%7iJfl$HJC{buzRhMnX})=cz9gb)m2PIOn&tYNx$S|fzWo%*!XoWemmr4!JOaT>l$j|C8fwYBKw4pWG`Kf5-zm}2pGk@hFq++8e99Vir21yFF3AN5&_+mxuj<^JG{5clQMi0}0+BNqo*6ox&Rs%B>@x_;7tib+nW%L@nP%f}vSXv98pR#p+rBh@Yc`r#G8{Kps?E`l?Tf2j@Q6%;l>@>QP`1aV2Fd#DY`{MlGNozK?6zJs<@sfW;RXp-+c0%f10x?<HfqG-O|F10RIZ-82r7enC7P%bjCs_2xv$Dy9g;^zuXoZ5ykZCbS(;wN%@te*QyBW&Yf|2cC&oxo^*hSt2=;~%MXMuzk4cmor!HZ3;M0yuFIb*T?||GX-MhY9dyQNnUGn;3_7n3WObrzz90r{yMp1HDRBE^-fNuoQtYr_3Q<m=00e*XR*TQn!Xkzgl&?LpUKYk`NkEKig+D^`vG_%sp113GIKPuw5mx5GY%c6KhlRYvrzD?h-VYuKp0U_Z#Vj?1~P{!%g<rth7U^jyLj#&2mu%^+G}aR_!T%{UA$jVMWld$X^4*8o6DHLi4b7ET{S>mQV^lBUJP633eL}q^<4spa2=|8(O2`|CU3{TrQ<2tfj`PwP93<SoQ(WPU4&wdEeDIyzSpbMHA02xvb?)L24;~)INCix20p2!4L?1A_uqV9{HaI>J_a{v&;ji??(WX8i8SN&`u5wkA)S_Jz-JQ4+qXPwO^xl8~vX``yN4qbDT)N3ECKD_f0DT+N)5^HkIyr`bEkt<{bl-+=2fT$!MbuAQmlR1rB}ZZYw(?>G2(@r(8SSKWFmp6W1UQNFBu5=<uBZ?b>I@vdFv14q4PMr!yJtYhx1((ImfR468Q9A3v{o>!q8AQbOwzgYm*aHwc6)e8AGcE13Ht0Le7(3bEy-I)l>7H1d7J9xvNIP|^}z3({Aj85A3B-@Bp!cgWsy&Gvo+k}KKO-z8Uu4^WA$Xt*6Z2(l4C8>r$|&Qd^@+s+KHH?ZmTGECAp4+%c9(zC1B8I!+arkfv9Wu?HTAHGuq6JjAJ42XDXHX-+v`v{$zbs~#d?Gfyx(xHdrPefr~6dnh?4N*#%KfAg;zdK&PBzB_Mvf=shHU&#dzj2ldHU4W|OZ@HiaOZqZ7UClj$bS#309B2eLuNkfQ2}2eyeqoP23=AqOgee4B@t_KPWmYzpG-u-?S0^qtl+=faSdviWxV~I$RB=N5uTCa8lQ$+quz)!vy>dalV)3n89jm;hAGPiHb)#MJ<*GdWyc&QOg2aAnM7eomYp&G5@+(KNA+S2J84L)BsA&xJ`J78b?$58M+%?}dsRy(;m{oeevJzHLzcIEyW`p+#IJ05Hec~sC^K=y93FfWC(wJ)NhdwiSSkf=Vsz$c;+-GBP@;;?kjZC@^%ZhHscxj_Ot!&-z3~dQESo-elx?Evmm<>4VQFeuOOi%eUcVq?zH~}9>#XW06F?<Q%<dUeU~58QX&;joj%Mc2?}*ukyxR8=@!P_}InhARZgc<zYC@PY@M>PW!W!J-1JlZiVg7qmtmKI~yFq5fR7q(&d<xb^&;g|&fSpSfk!G@r>F=TApCM_;FOoR>rgv_(basA_sJubN$i!6Hm5LF;7brdQY(>aTvhuLxaO{A?I&&46f^Oza*@Lc{=lDWCQFxm|f})ZK=Z2QTE6Vn)(XinYzL(mhH}6d}tn{QQ?#qQ6Z~1KyFp<p299K}2gmO}E03^Q4Gxg?Oei%MjSj|OU*HHxxb#Vee9n~-tXO3Wb{$bC$VbrpSNL^aP9SpdsQ|+%e{KrEAsTXe7Of@_gy51JSLn#BL2&d;xwaNt;7%-t|a|2J{dRMS8Xp9G!tU&9(h^N3}1B;*DAemZ8Cls)1T2KmI{C+FcE8)*J6rK&;Y*1VN=?zq;;$w{V5KG1|ZZ-hU_Mm^X2nRtB2LR7N_S`)vQqzj}1)vE~0qv+k<Nibcbu%WWB~GwS4Z`h!d%zlpz<MW+If||>*jZAytEJx^IjcZ#fe{f|PG*R`Y|2RyoeZ0mY#^mfq*1%5m#z5m5aakFhXd@#Qa<NJb5F~&C$&~RwfQ1bIggkOwB9-GP$>tFj05K$hhCy0X!^3963QQ!6XgYkSMBtt$KpQ6+<sFlLuOnwO~!Hg1<!-};2-NkvZFQK9mL7AE%D|=Z9Q&!cwM8I9a!b7yJo9Zi+ZdrXR+p$Gw%vwkK178O*Ob#5@=A&Us@vSZ&X|($MzArseB&VH+>Cm;Sf!^7rqcwFkbGS#{jbFbd_Nyt!O|j!ZqnP2*!}5as0UaZhzZn-GxJ$*XCa1(M>quGQt<1&-Hk}roOeWDM^AiDqM5SHT~0lFBL+_$}3sV_%~|2#pw*WzS-jsur8Yn(g;YRgdNDxr?U{Gvl#Lx`9tc^+#Wudkg%k+HHv3}xA`wTrekFshdqOTP}76*3=ORbX8>Wvb96KD)D_HXJ>JT9R?R~J<T){>cRVDcKQwg$a1*a##SB^(-ljw&g3Qh7!9cCDt>K3DwzS<^f@Cz@AkqgSJ`FJ`tl}<e4CvYmLPkiUb65F;o`rzg%-x3QJ0e7XgX0WkWAZv@={CyB>~!)L3Wmjm&<Hl%$Q5%Cd`kd{N>zEXFzLy=5~(n5yhlaPl5V9!(Oglgs7I{P$V`HpDWv|S^M?$TIzffy<eE6QY5@Y<xFO3b{pFP@$QYkbMjJb2!SNd`J12@0^`~cF$go|2|Cnx!d7Ij5+`va%r)pcY_^oMx#>kq02J%ibv7kotQEC|K%kyFTBCQv36~kJC$=>s;`sm?g%tnNyn?$vGtjS(y)*x5d#jh^dwrJaV72gZ#QnUnrI)TgA2WgL4v0$)a>aKUC{iH#Nyx;=IiXu(qfu}iWGIYa6u>y0Uw#-s>%!Sai7e`od2)<1EDIfeo6{__v5<q%ZNi#J5nV_{v{)urH+GxvG-0$NZ1q0JEDMspqY=0t#M*X<VL4xE9>=hUGxE*UR;V~nFx>M6yS6?=`=1Vt^n@L_XbwD)?%rb<&qQ46+>p?K(^gE+Fy2aLQV659p>TMTZ00(1B|N1Ab)6Z|-Ob`quQWcb5v&Kr1m?Q5mvOKj`HpYA<0PniA(%rm8;f*g#sEn!m^FgScY4QNFu+yOJ^R@p$MC2GdP~!6v_QtWF(ap^b*Xf-r;{`uj*q|%IU+_)|*_k<pN~|`>X?SN76s6cNYCmZ()<3{5A<5{(Bzc*ka^`O)S}0YtyuGgi!9tV{rHl;&$lOWxFvl<1&l$-?6^7GdTyL8od?;-RGV0?sR<&wRoll7K!2|e#E~nu-^eEHarI8}eRS}`pW&J;4EB&<@uh47kJOv<ztZ@-c7a9bMzwBw~Mu)b^h7b%@><1eaU%giBI@4zciFj-iYThy}wJe@ACGx(;qJhr21ivEDu}qCS$Qp!9YwJ`hiYblbI6v_o@?cSykedm-h4*(3Z;NNQ1GC6qdDei@P$}dwALw_x4lrekN?6JG?`?WJKy(@YEC>SM6GU&+Q!}JUKFS=+OAnejg9WkObqbj6BHbC@E4S%778O@&4CKbvV2lPbbBG}H1ldDsz%=cIcPnnn<}Ax!u}^dS+sFe(={-iiHxKR%37q7`q~DEOFdVSq0VaBO1GZ^MobLM3-i56@V!i{5Uk>EV5C<wSU`O!&PVC5Se*A+sV!IR$bRk>J1r9H&ty|*T-J~AaZO$LkWc{j4(#STVBv)bczxa|I#oKY%seTACKX<?2=^FJF6&6YAD9K8(N>CvUn4ZE5XxnWZ^a6}3U~XAHk!3{@Ht}$cnvSxg6VY~}q%P?hEy)mU!NixN<S#ci-EvK{|I0iW{dlGb_z=+=>!Z!C%mq%E=r23~l_KPmZAYdp@mkju);DxKs<QO1L#L8nC%iS6Wv51Of}PBA-u#rVj$!R<tvLBESsV<72FE??Iy=*Bt4a!dJ!F{C!}&UEXwrfGK0pp8{1j5ePp6T}b;x)@f$gkKfu(o-1Os#i#`JojCu$|?L3a07q|fv(=Lw>sZE7S1QE@+QrbBMfbHgcvSOxqT5NB3^)}KJE{etNck|kJ!ZmQnf%j9s@*}6Yvs4#J%+XQ4JsCP0r4Ch1fi(<FBEV#U|5LUHfsi&d{*tvy(*JBm{A`#;Wt>sk3486ra7-SQC_1*&(E9iMVrZ;aB!i{`<30Icr$&O=B!dTgctWpw#Vp9eyI2zv1$5JN|`L2p>!4||tOy=`CL;!JywEK1x5N+jfI(hn##}H#J>YdzX55^1T>hRKt06IB@l-Nyz=?&85T@5_&259S;=>OiDh;Fq75?xT}huMy~m-^wNzF*H&P|&<oA}@?9i$q2)(0GF9WoJU>+dHc46@qKdp>PwnOkPY~*rfeNQ4nAp-i18fo=*H1TyRE$5DX`!iqKg8krV)v#*u>^>l|GH2=d{N_50a-6~*!9SD$9vdHcowWdS0#3A4Cs<-N}?rtyFlRIR(JQjl8|-zSc~@HMRvyncGr<L`sxF4O6W%Zn8i0`E6ps4tq<4AB*1b_I50E*1gG?kyR5Mf7)d(?CNBP>5(oiffU_Zdj&+?wbEh;8r&@{@z(k3s+dq%w}YZ5v{fO;QZtUP^y&hnNm-#qXscDzTK~;X70RPlH#Pr`Ov~Cb$z+Wr8;Lk?%Dnw&@e$S20C!X#Rt`vsi<g9p~dWLXO}?qbirh{Ki1uX+J$1~Z-cr!2UVVMImQ?@56%bI7X)Ga(M+x(k?DJl2@gPK8{er-q1{(>AoKHtej0o1!iV!88}n22rDdM0w*1MG!ZUo(9#bp8_XY(d$C`JRiXC%%lE~*MvFeXO6xB1IqIe@>tyVG2+;N8ITf-!Ef4Y-r`%?vxq#nVf0}=7mku83RBP6n6VukF9BM($WkyetM?i(B7h2Q+Gs5GtPz4o^^^wk>CO^jSb^iYuSGjiKqAYJpl9yz=4!~)hHcT-e*TOS1!>qlL5;2qMYV0-XUQdcnr?pD%u-*8={-d%Y3j=OY_B-34Q!G9*o^!DxZ=0?r370(#e==)-e88CF{V59-Lvw44ON#mqyAb!>w(ZWj3%jj@jEm?d;FqvDY`9ObJ{9l$JhE{-ap0frS_(|tmtdeY<*mzGb)64v*s_`?ZG{&G`i7I)`(LXCs;wQ+-Ij4CfvwkH<>F|0!1N(W9zxyf^v_o%KfY{3P_#~ryQYfQr7Q|dcpVRASn&IIPPLpUwJ>v<+z_(~R-RYYN@5W6HZuie>C5`TZ-{i3~;vQ4uDcviBla{bJ1MK^(%Xqd(?kcfraeCvdwDe(X%h$}tN@VarY1cV=v?OVq_`^AS;*&%(&2?8#NF`W>0pWz5>}JH|iINmwQ01{fJ)KRxq|BR?#~-wAeT`fbj?t)JqwmN$e^Wq6`CLh8+NOTm8zpXB?$zup6w#_Yc{!|!4@9cbyFFi<7CRw#{Xu{(n5rUJkU$SJP|!c#2?DG&Zc7TIj^@t9jk5@o)bbXr%)<1D?c$mU1gBoZW;BK`lU7C<)+EOV#O2qOjiRN3uZ6XAG;!9Z00ZS`Rr!mf)=}m-XwQ8%Y40%pFt4e^UfDGP`3HY(kP)o(XCi43a>RF#B}gP9F0gT#ZB!1hInW5isNnW?-RaXbT#s2nr-Y2uu#_v`w%_Zt;Z}{V(Yr-H6|Eh+|6alPuZS=BYELT-I!8|&OIaHi7{>5Co{ttlCRDbm{3jtKR~`TWwv3F&x$8+c00I9!tUv$&TPOz!vBYQl0ssI200dcD'
ST17L_E8S2=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
ST17R_E8S2=[0xc23b42b3,0xc7400365,0x36d3a159,0xb0524249,0xa538c25f,0x64adaa95,0x0d879805,0xab3e0ba9]
K39=[int((p**(1/3)%1)*(1<<32))for p in range(2,168)if all(p%d for d in range(2,p))][:39]
SFS_WITNESSES=[('e43944155d7222c14988c1ad5196c493f87e995448f1b5f86e0c5663b47987ee','2fb6e54226ee38c9f5105efe66c9a9bbda0ea8d9a13c4017e684b404ae4f96c34ddc4d0aff5515e67212734f148c4400f2a6d7e0e425557cc9a01073a7212fdc','4ecd96dd64119d2f3772121e3846f0732620c9b4cca62e018b3cedd2243c5500'),('d2055d07f48edc2a773dfd0fda8ef5288372b32fba8823cf383b95a09959ce99','a7a6d2d4bbde498620968b4c1ec4f55bc54c57037b1e4c305fb6259974c4aea665cd18d117999fd39399045e148c4400f2a6d7e0e425557cc9a01073a7212fdc','5545f23ba6884a7a6699c05aacdb1bf7a7558df8eb25168caf7b7806e37a20f2'),('79008abad8e78b8d487c96be2284345f3af5779f6b059b6605062a80dc73ccb5','1431ea92dd4787a0021f6be21110ab8df4cf9a9cd6fdba3de91d793fa4f496210974dcac77821abf91f16772148c4400f2a6d7e0e425557cc9a01073a7212fdc','ee0e09a9b6f4e3f9b657cb35a3732b7637f8d49a754bc5385ae9e3225f493596')]
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M
def _step1(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K39[r]+w)&M; t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv); A,E=[],[]
 for r in range(39): st=_step1(st,r,w[r]); A.append(st[0]); E.append(st[4])
 return A,E,w,"".join(f"{(cv[i]+st[i])&M:08x}" for i in range(8))
def decode_raw_4096():
 dec=lzma.decompress(base64.b85decode(RAW_4096_B85)); out=[]; i=0; n=len(dec)
 while i<n:
  b=dec[i]; i+=1
  if b<254: out.append(1215+b)
  elif b==254: out.append(1215-dec[i]); i+=1
  else: out.append(1469+dec[i]); i+=1
 return out
PI_D=Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def ln_fact_b(m):
 dm=Decimal(m); base=dm*dm.ln()-dm+(Decimal(2)*PI_D*dm).ln()/Decimal(2)
 return base+Decimal(1)/(Decimal(12)*dm+Decimal(1)),base+Decimal(1)/(Decimal(12)*dm)
def binom_tail_upper(n,k,dp):
 with localcontext() as ctx:
  ctx.prec=PREC
  dq=Decimal(1)-dp; n_hi=ln_fact_b(n)[1]; k_lo=ln_fact_b(k)[0]; nk_lo=ln_fact_b(n-k)[0]
  tk_hi=(n_hi-k_lo-nk_lo+dp.ln()*k+dq.ln()*(n-k)).exp()*(Decimal(1)+OUTW)
  pq=dp/dq; term=Decimal(1); tot=Decimal(1); j=k; eps=Decimal(10)**-22
  for _ in range(200000):
   r=Decimal(n-j)/Decimal(j+1)*pq; term*=r; tot+=term; j+=1
   r_next=Decimal(n-j)/Decimal(j+1)*pq if j<n else Decimal(0)
   if r_next<Decimal(1) and term<eps*tot:
    return tk_hi*(tot+term*r_next/(Decimal(1)-r_next))*(Decimal(1)+OUTW)
  return Decimal(1)
def exact_r18_2p32_dp(mask,val):
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,h17L=ST17L_E8S2
 a17R,a16R,a15R,d17R,e17R,e16R,e15R,h17R=ST17R_E8S2
 c18L=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M
 tgt_dch=(0xFFF00040-(a15R-a15L)-(e15R-e15L))&M; dT1_19=(0xFFF00040-(a15R-a15L))&M; total=0
 for s9 in (0,1):
  for s18 in (0,1):
   for s29 in (0,1):
    ds0=((1<<9) if s9==0 else -(1<<9))+((1<<18) if s18==0 else -(1<<18))+((1<<29) if s29==0 else -(1<<29))
    tgt_dmj=(0-dT1_19-ds0)&M; dp={(0,0,0,0,0,0):1}
    for b in range(32):
     ndp=defaultdict(int); c18b=(c18L>>b)&1; tc=(tgt_dch>>b)&1; tm=(tgt_dmj>>b)&1
     e17Lb,e17Rb=(e17L>>b)&1,(e17R>>b)&1; e16Lb,e16Rb=(e16L>>b)&1,(e16R>>b)&1
     a17Lb,a17Rb=(a17L>>b)&1,(a17R>>b)&1; a16Lb,a16Rb=(a16L>>b)&1,(a16R>>b)&1
     eb_opts=((val>>b)&1,) if ((mask>>b)&1) else (0,1)
     for (ca,bch,bmj,p9,p18,p29),cnt in dp.items():
      for eb in eb_opts:
       d_ch=(e17Rb if eb else e16Rb)-(e17Lb if eb else e16Lb)-bch
       if (d_ch&1)!=tc: continue
       sa=eb+c18b+ca; aL=sa&1; aR=aL^(1 if b==31 else 0)
       d_mj=((aR&a17Rb)^(aR&a16Rb)^(a17Rb&a16Rb))-((aL&a17Lb)^(aL&a16Lb)^(a17Lb&a16Lb))-bmj
       if (d_mj&1)!=tm: continue
       np9=p9^(aL if b in (11,22,31) else 0); np18=p18^(aL if b in (20,31,8) else 0); np29=p29^(aL if b in (31,10,19) else 0)
       ndp[(sa>>1,1 if d_ch<0 else 0,1 if d_mj<0 else 0,np9,np18,np29)]+=cnt
     dp=ndp
    for (_,_,_,p9,p18,p29),cnt in dp.items():
     if p9==s9 and p18==s18 and p29==s29: total+=cnt
 return total
def trial0_sfs_stats_and_lean_ce():
 dp_tot=exact_r18_2p32_dp(0,0); dp_old9=exact_r18_2p32_dp(0x01053A03,0x00040000); dp_s18=exact_r18_2p32_dp(0x01153A43,0x00140040)
 dp_r18_exact_ok=int(dp_tot==131072 and dp_old9==131072 and dp_s18==32768 and dp_s18==M1A_PASS)
 verified=0
 for cvh,mLh,exp_hex in SFS_WITNESSES:
  cv=[int(cvh[8*i:8*i+8],16) for i in range(8)]; mL=[int(mLh[8*i:8*i+8],16) for i in range(16)]
  mR=[(mL[i]+D16[i])&M for i in range(16)]
  AL,EL,WL,hL=run39(cv,mL); AR,ER,WR,hR=run39(cv,mR)
  dw=[(WR[i]-WL[i])&M for i in range(39)]
  ok=(mL!=mR and hL==hR==exp_hex and AL[38]==AR[38] and EL[38]==ER[38] and dw[8]==0x80000000 and dw[9]==0xEF002000 and dw[10]==0x80000000 and dw[11]==0xEBFBCAA8 and dw[12]==0xFFDFB000 and dw[24]==0x06020000 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)) and ((AR[17]-AL[17])&M)==0 and ((ER[18]-EL[18])&M)==0 and ((AR[18]-AL[18])&M)==0x80000000)
  verified+=int(ok)
 raw_y=decode_raw_4096(); pb_n=len(raw_y); pb_t=sum(raw_y); pb_s2=sum(x*x for x in raw_y); Q=pb_n*pb_s2-pb_t*pb_t
 raw_ok=int(sum(raw_y[:4096])==5482000 and sum(raw_y[4096:])==5487384 and pb_n==PB_N_EXP and min(raw_y)>=0 and max(raw_y)<=2050 and Q>=0 and ((Q-pb_t)%2)==0)
 with localcontext() as ctx:
  ctx.prec=PREC; ln2=Decimal(2).ln()
  log2_1a=(Decimal(M1A_PASS)/Decimal(M1A_TOT)).ln()/ln2
  def eb1b(a_sub):
   L=(Decimal(2)/Decimal(a_sub)).ln()
   pen=(Decimal(2)*Decimal(M1B_VAR)*L/Decimal(M1B_M)).sqrt()+(Decimal(7)*Decimal(M1B_CAP)*L)/(Decimal(3)*Decimal(M1B_M-1))
   return ((Decimal(M1B_MEAN)-pen)/Decimal(M1B_N19*M1B_N20)).ln()/ln2
  l1b_1w=eb1b("0.005"); l1b_m16=eb1b("0.0003125")
  f2_1w=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.831484")*ln2).exp())
  f2_m16=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.840446")*ln2).exp())
  cp_m2_ok=int(f2_1w<=Decimal("0.005") and f2_m16<=Decimal("0.0003125"))
  tail_fwer_ok=int(cp_m2_ok==1 and (log2_1a+l1b_1w+Decimal("-25.831484"))>=Decimal("-73.242864") and (log2_1a+l1b_m16+Decimal("-25.840446"))>=Decimal(CLAIMED_TAIL_LB))
  dn=Decimal(pb_n); var_pb=Decimal(Q)/(dn*(dn-1))
  def mp_lcb(a_str):
   L=(Decimal(2)/Decimal(a_str)).ln()
   return (Decimal(pb_t)/dn)-(Decimal(2)*var_pb*L/dn).sqrt()-(Decimal(7)*Decimal(PB_CAP)*L)/(Decimal(3)*(dn-1))
  mp_1w=mp_lcb("0.01"); mp_m8=mp_lcb("0.00125"); mp_m16=mp_lcb("0.000625")
  mp_1w_fl=mp_1w.quantize(Decimal("0.0001"),rounding=ROUND_FLOOR)
  mp_fwer_ok=int(raw_ok==1 and mp_1w_fl==Decimal(CLAIMED_MU1_1WAY) and mp_m8>=Decimal("1332.7865") and mp_1w_fl>=Decimal(CLAIMED_MU1_LB))
  p_win=Decimal(CLAIMED_MU1_LB)*(Decimal(CLAIMED_TAIL_LB)*ln2).exp()-(Decimal(DED_EXP)*ln2).exp()
  g_win=int((Decimal("0.49435")/p_win).to_integral_value(rounding=ROUND_CEILING))
  thm4_ok=int(g_win==EXPECTED_G_WIN)
  p_tail=(Decimal(CLAIMED_TAIL_LB)*ln2).exp()
  min_dg_dpi=Decimal(1)-Decimal(2049)*(Decimal(-17)*ln2).exp()-Decimal(1025)*(Decimal(-32)*ln2).exp()
  ded_distinct=Decimal(2050*2049//2)*p_tail*p_tail+Decimal(49152*49151//2)*(Decimal(-256)*ln2).exp()
  ded_same=Decimal(388)*((Decimal(-32)*ln2).exp()*p_tail+p_tail*p_tail)
  all_pairs_ovlp_ok=int(min_dg_dpi>Decimal("0.984") and (ded_distinct+ded_same)<(Decimal(DED_EXP)*ln2).exp() and ded_distinct<(Decimal(-125)*ln2).exp() and ded_same<(Decimal(-96)*ln2).exp())
 def _chk_r1819(w18,w19):
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,w19),_step1(s18R,19,w19); s20L,s20R=_step1(s19L,20,0),_step1(s19R,20,0)
  return (((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0,((s20R[4]-s20L[4])&M)==0xF9FE0000 and ((s20R[0]-s20L[0])&M)==0,(s18L[4]&0x01053A03)==0x00040000,(s18L[4]&0x01153A43)==0x00140040)
 lean_ce_ok=int(_chk_r1819(0x03710FF0,0x37BC9C3B)==(True,True,True,False) and _chk_r1819(0x03110FCC,0x6B4B1614)==(True,True,True,True))
 return {
  "sfs_39r_verified":verified,"dp_r18_exact_ok":dp_r18_exact_ok,"dp_s18_count":dp_s18,
  "raw_4096_decoded_ok":raw_ok,"mp99_1way_lcb":float(mp_1w_fl),"mp_m16_fwer01_lcb":round(float(mp_m16),4),
  "mp_yield_fwer_ok":mp_fwer_ok,"cp_m2_fwer_ok":cp_m2_ok,"tail_fwer_lcb_ok":tail_fwer_ok,
  "all_pairs_ovlp_ok":all_pairs_ovlp_ok,"thm4_g_win_ok":thm4_ok,"lean_s18_ce_honest_ok":lean_ce_ok,
  "all_trial0_ok":int(verified==len(SFS_WITNESSES) and dp_r18_exact_ok==1 and raw_ok==1 and mp_fwer_ok==1 and tail_fwer_ok==1 and all_pairs_ovlp_ok==1 and thm4_ok==1 and lean_ce_ok==1),
 }
def trial_r18_probes_with_denom(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(272)
 e20L,e19L,e18=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big"),int.from_bytes(raw[8:12],"big")
 if (e20L&0x01FE0000)==0: e20L|=1<<17
 e20R=(e20L+0xF9FE0000)&M; xe20=e20L^e20R
 lo17_zero=int((xe20&0x1FFFF)==0); bit25_one=int(((xe20>>25)&1)==1)
 e19R=(e19L+0xFFF00040)&M
 dch21_b0=(ch(e20R,e19R,e18)-ch(e20L,e19L,e18))&1; ds1_20_b0=(S1(e20R)-S1(e20L))&1; de17_b0=(-(ds1_20_b0+dch21_b0))&1
 old_fn=0; cliff_ok=1; r18_denom=0; s18_new_pass=0
 for i in range(64):
  w18=int.from_bytes(raw[16+4*i:20+4*i],"big")
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,0),_step1(s18R,19,0)
  e18_v,a18_v=s18L[4],s18L[0]
  if ((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0:
   r18_denom+=1
   if not (((e18_v&0x01053A03)==0x00040000) and ((a18_v&0x0A020000)==0x02020000)): old_fn+=1
   if (e18_v&0x01153A43)==0x00140040: s18_new_pass+=1
   if ((e18_v>>17)&1)!=0 or ((e18_v>>25)&1)!=0: cliff_ok=0
 return {"lo17_zero_ok":lo17_zero,"xe20_bit25_one":bit25_one,"de17_forced_odd":de17_b0,"old9bit_fn_cnt":old_fn,"s18_cliffs_ok":cliff_ok,"r18_pass_denom":r18_denom,"s18_emask_pass":s18_new_pass}
def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_sfs_stats_and_lean_ce() if int(it["trial"])==0 else trial_r18_probes_with_denom(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
