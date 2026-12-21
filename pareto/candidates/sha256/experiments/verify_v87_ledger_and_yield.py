from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,lzma,math,struct,sys
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,3200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"select":24,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"unsigned_compare":61,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="{Wp48S^xk9=GL@E0stWa761SMbT8$j;19L~?p**a;J{clv;*L<S&T%%5+$8$QY;2I0cs<4|G!TF6HX8+W8Y!D+Z9a^zcl?T1$yAzRfp<qGnJ-#%bCy5MV{0yI$YP5!)K55o-wU_Fh>eD+Ppq-`>wR;H+U!T7=LXX#J>3M`>_P&hYJ_qUBPax{|v1+ibcNEgp^(cpjax8-g?NOKqvRUi)3uK9Q=Z!>U;z|>M_^^ExX@+#<!d1L}Jv;N{O%IL!#D8^gFh|<{KK4^SC%7wVMD{|Kl>%pa3+Pw4*(i(T9k*0u18^gZu;mnwkPHz!)Nyh(}T^{Zxnc(s%29K#bAcuUXos*3$99uiAqU&n<w-!NDnuA3N+S7qm{4Ul(q!wnWZ^S>tB`z(ipzsLOL8oxDlMK8VH=$+3H{R7e8~_%dIrL@zq{kER7!E_i09>SFP3KigkotLSb3dD%44wg(n(8D1T!Nhwo}D}l@a-D{0Q@VX?@=>5X@YqRjW(DOe&+caJ9GDKQ2=vQKUivVj_s$y|kF0PUKb!bT3bC@c@282_=aQSpV(!=?{`qe(CJo5mWS8=}e?9+SF<c}bK=;!#g=|#ad2BDu@A-RKS47mCNrcszCEKAe#7t=X~J@GT`RnSfI?j;Y+IS7I#9|&*nc(-RZ01<@aBGSR=@2oAjdui1xkZ;*3)cQm<&QEnV&v&dF@tCW_MoYbzrH|Mskq?S{j3e|vBjv(RwPGNW%(^sQ4{369w|jH75qNu5dGIKQa@GwhQ`QdQH`2PpY;iLW^Dcxi+nznyX(HlW9<fD#CS(@ZLX75ik8N$o(a1@LZwud&z}IcjY|uA&`D`D}#c|p7i!8U0n}q_>nG<;x_DK={b51~JqC^$wGF?#k%>OVDp7sIGcZZWb^|K|3E0WB&;CEQ6P4J+vqy=*M0CUD;c_qmU(Z!jjZSytEE+~xxG{LLm=&QW{hk6kx=6U*a)tpnRHOKvkb8)gr2j6Bh0*6HgD>!3L$ohrMp$abYI-ka9r0=3Mxp8Wp(~jMX`mHARYpLK~tWtGl#5;#o+F+hPtTn7Hbmhf_3GT<HjS8hnt*kjA10tMq-_n6)O_w#KM%J>f=XW7h-WK#MpaWi24fA3=rdehkerSF-f9uu~Dcz-U?T!YuYkLZBBJ(<+@ebm>)^*5JzY;3_$p~3#Sbw&Hc%@uI;jmazIdmqSx-Yvp%b*CxSR-!u(AcE9I|)%Fr~KW&ueYJeRLB&amd^jZn6s6-3f!^8(4x2>@-nmkZ{F!&&J-`(m&B4cNw@QKzMvMZt5va2zYN9_LQ1s=rXi4IaiO>wAOHXWD1bn?3kl=)00D{!w;uoi%sSEAvBYQl0ssI200dcD"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[52,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PE={"1:select":5642003,"32:and":131534034,"32:ctz":1,"32:equal":2532587,"32:subtract":20425859,"32:xor":323424629,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":2020592898,"1:or":2448464002,"1:xor":5373397083,"8:add":3538944,"8:equal":294928,"8:unsigned_compare":98304,"16:add":3548304,"32:add":35192913,"32:or":52199488,"32:select":196609,"32:unsigned_compare":675107,"16:equal":128563,"16:subtract":128563,"8:select":393216,"8:and":146522706,"8:xor":443111904,"16:and":239870500,"16:or":316382008,"16:xor":826159500,"32:not_equal":12800,"8:subtract":4272274,"64:and":19007688,"64:or":2656920,"64:xor":44474408,"8:or":4530008}
BC,B_PRE_ROWS=76705186636,233489716147583165325687552
PT=Decimal("-73.191912")
P_OV=Decimal(2)**Decimal("-82.9")
LAM=-Decimal("0.61").ln()
GW=3492048044469829322
CT="81.908429974931"
WB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6MKzI9&i!Has8&W9Yo&Y4KhNO!;d|y+iqq#ecB19P-W+E-@4zzmdX-O=-({tGEMW@9egk$3c=x$=zWZk&@g9n^H)e<VCOGdp~8$LW|_Se72_&0_VEfR%GJd{rGNE{m>E?H{uAQ-Dx=<^`ex=oVJhwt@lFw502ZkBL;M#UStF(5nL`pyUdcrUC3w(;(twVyRP<-zi8stzHrmagT!#3OA3)a_`C6c$g21$T5&eaO;}ohNxc?KFQ3tIIM>bAaOWPFE_urS<cLJApe&0`n@kSh&Th0$G0L<RK^P)iHsT{Gc_}5ZjHR89#Az=&&UP9d4^`pB^Pm-HDeW^XhrfMlvcK-*glNh&gL%>3W>Q(z?+e4=Td$0ilNt4h+$ji-A%SRm(~Hn5n?0^BnJmFI(I(t#9so%9183&nq?-d>8fa9^wXE0~yU+b+#I;{5D8AuPt(0e}qWm;SVnNA8>L)IFoY++<m=Ql+_9d_f6P9+$9<zayJ_<s_%sl4i7kwh^!5*+j3lQS1_j~+n4=CW7A^Fh#sQnx=l3KqQ!JR;%#C7hFxv?kFHT-E&1-S`U=OWcAOVgtWC(&%R@iP!#751X{7eAtEd<rb{!yvzaTJxNF8QnzeBwNPG^Z^$gdUo_hlTd-M^eb3DLz1l6BEk&JE8?O`eygi}DNHJJO7Qs1=*0b`iapvrVcTxr_=&xS--X%ZFJDI+?vg8O4afH-e~;TldFs@}xk*kY(@A0w&RkBe0KrzQ2<PIN$SshQ<p^HBcJOnzT0i1@5N^w$J@@_G2M<EV8v_<+<3`yDhfch%rWB6wzbI}7e1(&&D3N+G%~!pcDbhhBj7Cr)yVaC?oQ<F?b_Eo|9-D*68a3m3(&BQDUog!4s0#yl4QJH@B$J@2s&{h#aCid6v}sqvsEeoD)6NJmN@s~tK|m;NkFfb{U{Vf*4V?RwT2vc=y0dm4!Za|H)7eGKLz_;lxg(gsWyk(I`uA3a>m(}w7xqrs%q1Aum-k!D$I384hC3`z^zIk-FAC>%sA=xUAGL<hC2+<3Z!#_dm83ZbynbqL1a8%9+{2^CQv}oYx`{8isU5FjcyHM`pj29M+x2V6S6l!8mK`_Em=7ODIuZEM=jn2)-Z!wD_M`8uw>tnuLi>u6HK;I)Bd6=tu!6Cmv;oYSwrS&u>L6;a?>u<lYiCCWV$?W4q}UhIgXQpCx4#RBDKMP2cLasCq(~@Me*)tUBE_~ft<Rb=JVoKQ8)SsW+|<e72PLb;dE&JitkgjWmDdktL@fF+ICIn58t16q`9+Zq5$t;bf2?_ilFhYPMM_}gvc@O<)y{)dWW!E2MX2Tz4=w2yuwU0!b|}(yeD;>(@`Eg7p1+M9VO%1yd^UL%2kC1g!f7vE=1Qg2wAri;SO~kUX;56gTlwX^=a-A@5NJ^XZ^=-0tWB>Z`m{$=Xe?K~bq`8PNji|+*sO&6YPTp65~jAGil}FNhA%jCrZ4sOb1V#)!r8bs=-n!m@9FqreQT8N7vb@bTbnNS8`2-Dz;A8bRKh<yh@G>Ple-V+nhQEeuT{)eZfTsP%N4`WW=zM<&4stOP|*vvY_qo%C9#m||EryGpWVd;Xf2LZ3U&}u<cBo_w-y8>6Yr-E*JUE`b_n(+|0!mSoZ-7sEF^otDD1dyi|q9oLGzWw#?0q--Q{-|zne5w!}Bl=!bjP#Cc7;gk(nOQ#s`nyE?QY%(sQvx-5MOvmi~2VHKRRQS*}fSg)elYyLl@jw%`?)zjtt;!LoN~CBa3u@o)n>#XlcLg-B8i$bI^W_FsSvI_6;14!AxlvkNgVHZ$~ixW${K9AUV4r@SB_3my%a<BOX7D0y4<8h`XAr?j}(D-qzcUS}p%Z9N{{v}@s7wUXlC{+JX1XZ-XFOI94i28}B$J*u{aD_EfrMvr38SVh-!2SJ4yjkv_|cJlng`DOve9(XPQmp*>Jik3czjA^AUAEV=vuW*cim*EuH`pRCTylFd*QUpRwVV|r%M>7dQjv{LV@u$B@Fm$i3&|LV8^*1C9I@a+&mIJ53g#yUo2OXG^-R1!!O?vQw1&UgpU0+;gS8{24OT8VH1(L5806{tg-e6vNo%+qO>2Gj0|La*n7q+&XA1^;sV{l5^0}BduQ{yb-GptHo7#2{VS=YzhWa5SrDv25(a?}U#>lYGpM4s-g)Eeg2$T<kISm7vi8twaS3A837n3v)ZyU`YB!0KNxk3gwQ8~HpvXH<Bui?BlIV>Z|lptx%awM3<EEbBC#n>+~kBmPnF$<3Mnn+*Y-IpQrPy<R^jTH?p?d;Wn@nRtnzGl<NVCspx_CY)Z9S}vI{Wi9Q147xPZ6G*VyZ8zin`VFy?VIJ|FCAO|Vbt?$=Q$XoD{fW)ENT0>!S}oeQvj$??$Njdohgi2-(OeyO1>TCO9nCsnDtaLE8sdsGR(Hbb+y3XAg3jBAigPVU<Lw;%0Auri;cQ1kZ+q(MmMN!w#*rs9$cSBZ*N6M;0ew7S4a5slNA%zb9$WrIq|YG=+rcpc$~&O`oaMQUH=5CtD@yS0tHPO7)gBNyfo6tW_LH_i`8A#Dysz>O3^C0AoQC7iYDkD?T7BsT$X+Ju<aimnastuV4Xx|d93!*{c)B$26DGh#VJ5(4(rbnl6N1fVs{NwaULjTVsQeZPO+MwA%g=-h1uQrBUo^_D;;uDqXavJGrA#x<jVd0vm{HctABrZYztwr}y6tWJTy1uBKm2Zx1GSgQU?KeX;|JChlk9h-+ij8GH<s~nIAIB)u`os#!jfDSN>U7U2B)#acU;3MTMH;K%PDzJJ5&0|-+$j4u(!1*VGo9F3}b*2fAI?xz(_Zb^H8#Z7gDGVZR%~qwzQ(>w;1eV-QD>UUGv$KRHiuAOS(gu1|U6TJjS_&4CRaKMcz$ZGFhU8Hy(V}UQAsP^Z#c5NLn`W!i?e|F~R8gQqw?W6!{^=FRkJ5alJGGD$|7L2Gf%)&EBl3lZtSA{je&^l24=nQ8J&8O{%zCUy7C7k9Ky)ym;k%krvIC%VC147T{n&z4y1#jQ_oW^&=ke9>~#_<s3MTp~75Y(x;L&a>5V{M|>9O<gU*_%@L`*f)jFa2!L&@0+ABTzEH*QN^ZmtBKv_B+NnspT)^_mI?*eL)LQaL@u^eVgeX@c-=ljfM*VjAyP{5XI{r3Bh$9~~Dh@vKpaM+jGFklFar68Ct-JD2>Cve{i@j|_0hv!ByzNH-%>z+MM4vVfl3>cwlt?pCDuUNaGz4{M<53AGkaorg`kWO%IW!!<f7s`9itt0&A~SqY^MAyg{H3nqe|1Jh;*Kh(RDT)HxC~H8k_X0%QHUuE3l6&|9IRA%Ep95yOskc8vU6yk%(SmyQqO7dyQ<k>!F=xJ=R1j)<*PwN<)i9ZvdqN)9&e?MC-OP5J8IaqIndmd`JkZavl~7i(;qNkh&gbuO(vbm@f^I1ccu<nQWIz@5i3Z|Zn(~*XB`&ZTGlE;wfK4Fv1b)Ro1noE6;x^k*P#ISaxR&Qn|8C2`W!h>5{zJrRyt}H=E+R$J*E7yyfZJ6e}vgR3Z_okZ)gfDd{0rx5iDW2`?^ourTV;7r3M?7!`U5Yvi<)aTz1wX1Y@vg()Uyew|w=la~VE6*b1pvBmLG%y|;7=rcOSPB#a=m|CdBxjzr%e$=3(7B5w1fgOf84T~zWWHue+#&uEDD*vYNLusu>s+aqAMiQAHH351gRxW|zCKI*zrkI$9M=f|F={M`Pc9Wt~VfF>$oX&(hkF~n=}NnEpPfx*f}Dm-{C=Ka}m&jEAziRA(71y@6{9;!FW(6B>p@J|QrR8aw|Xv=Fpn8CWflbVrynUz{;)Thvb7|`oK0E>~)Kn-@-W50-A0)TrRP@;)bmz;CJTB6@iQAj22faI$%!q(z~Ik0m20_8|n6IMXfiUK?r=eWuRWlQ(+hpLdTI+G+X$W5c5SxqAyk*9fu<0tEKx|oQ$W?lY{;HLR+T+0AYIv;Sfl>7C6f-g(LGP#F3(Ctl84LMGV2~D%ge!YK;a#)~dc<jpV<hyvU$S+Yho1MIS22mGR+P`q@2io}JP}mB;9sdJ7)x+B3ODdQu!WLi<u01s9jbS;^X|y2+#LifgUM!F0oUUtOPb~_OQ@h!^&^aMma2d7od#n;%_*%8|T^&Nc)K3Q~%_`6_x?6WOCx<{Mr_#^k#qJ1D=jfW5!RUN58`mcaM5Pf4VyfBhUoow0Gv+k@7$#fbbMB>|U+hO#9r7qmkOF<jk8#;!%FM$?fe(_)Z6S8zzZs+j$+EJ;-Z^q`mQ|$Ae8zwT2!<jU!TcYG@FeK~Up(`L5N<Ui<m9`{Ua%^cMQ(tf8iF||DJ&&(Fsx54M)NzB-I>eK7<sX>2U{`|dFtq!k1;aT*|W<W8#09eno%Pb_so#EsQ89sdC_oO-};lp>2W)JP;`T@NTL?ysRV3E$q@vWT$GwtdMUX{EjINIGOHS8{u-LQJkVh*N$@@h*rqootx!jo4llD=rG?)K-O{R@>CA6SMrAsG7;4H36Vocd_6>!5MdcndKXf?GJ_{+l1#x;Kpp1SU+9uprd9D*QuPqHX4p;>mn_0QQsGS9}5+6{)hROv{N@w~P*<o0rH0TGpxV%zhbgs_%dr51O%>?4bE25qs4W_GwcCM9r(+1zJhvjo1-S=xaToAYl3PJo|W96EPIsKDG3{W2}(aYCh9!n1{EEM{K;{}h&YZX0N;({uy=7*ZspQM5P6yvdTPHyr7%BX7KY52lr-`1`-m$Vc3tv)V1z!c3EnPVNXa9ZouY?i4FEj1H4zxzB)r%>U@FsQOwE=~vN4lz+B;F2qd8GNxcDQH6*;*aNeX$xlFeG=F%C5B6(rSN)dEX9J9Q;ilSZ9jbeR3O1$akls+nM$~LLp27sM|g-yjbO-q{*9YPI;YePNT05u&qa^SV%ia}NJ*SckO`7nwNzMyH#Le<5L1K_3rD1d3(i4CjXYg`bEz7XS)7J+@X8~PDoND~_j3(+Jyf(Y<ds6BT0sgfjD!93=;Ylk_v<qGvkbkzL&uTP#KLogu>l;SFZ&flES<8HZey||%9ixXNw=zZpPu+kTQ>2oRF00{7eEkH^Fi(*fo%os_DC{(45qVvFL*n;7Le_N=_K~vP`%2-FRGFsfy2``*bb>B;J8t`(>48~L>tSfqtiMfdLkDm3K}cg<@4jwsR<oktCWeZSQD_3Nyv_2-90DC*7&%HMv^}61^LE>COf&SNiFaRq`gJNkE$g%rJMn1Lw(^ijk=|jx31e?H}<Z^HGr({8A{XUJgtTdEG3yGKO^%Ir$6JUCyG%W?))zcp;V<N03(^HWv~*dj&3;QoXDJX@~;ZF8?rJH?*2BN%Zvj&;qWkXAQl5D>$j?J$~XpAE@uwTr1tB0RMV&~RrGrvD4sX!m@4>$LzaZ0UwkZrHCqs#Dc_4&8JP`-pQ~;+i`L+Ay0wn)x$%P`X;H%GW7p?Sh&_b)(Y`>>cm~`&*J)Qdv%<eP)r^rtVd#QoCUfpiIg05yB{)>a&cobuHPenbSsrU*&F9OTb`s?e%D=JnE|)wS)_90fZaMk>&&mio3=0DL)QQnB;dt75eF@$VIy;$D_#Dyb$+3lX5pMUTt~-KIHHvPZ(D~NT?%8hX$nsUQo>=QIRxkI{wlr@j9lHF8xhObf8Re~^(<a9Lf08aSMLH2gOGQ7MeK+$dsv)jaLk+(s`4}F+Zr*_?HU)hag9*0u^mCmHx%^71)-)GoFV=DRfCc;oL@pJ4kqTEt7703fBzbtSBDGsMhU5tA2dbccCja{RS%qqQcGDO`eG_dNXskE68YI+GQY_1x4oIq0u~MFlJX2UsU&t=xLC~heE-YUEiS!>D7YsR+CBXVz$sPX6!HThLbZaZYR7x=&H!TJ<ykg9Yua?F}F{iV(rj|XtUxMz-m4t|@%l1Opy4)M&&4J`=i&Wt)s-8Hfb&H{IKFI+g_x`T`G2UtubQ)McUS7qq2=&Q@0LHL=)<3oyq208%m%XxRJ+9U<N2MF7uy@kjczUmRs@m!b;zq;Gpe!ygo9Mi|&bNzr9h;iY%wG;glUaq49c$s&@S4~~lSyEqoQ;J~QO0ky+3F8@qR8rqjOtT&5^>dlXw<zW&nA40)tq`9UAY8{srlN7WGzTR`FnubryRRT2fQ(916IkrAB97UZzRvnnvx(UAn)vpd$7EwEh5usTGxf5g^SLBlN=#6CUQ9JY<itGq(<Beb(l4G79en}6E9i^aI8U}x>aOh!+!>0Ec>upCFBE&(7)P_NYkdaW1{H!x7<Q#Y~STEx&dMv;=qv}pM~-dJ>)$*IcchoM@2w|P3sTXcg9Ly-i=X`*uX9dPew&=z(W~d&gOmxjwI_PbHieHfi<=|75p7vvn0z4K^&g4cGwMAFm{X}QvxOO<xly<f8nJmy$2}fUGj)?R=T{I>@`0Xs%Qvq7#IogS~Y|6*qLL@t)t|;h;7S$8y-LK*a%kfg(mwt=)~yk2HB$%NJ%EnQ^8{j{E*=oSof~xwyv`EjX*ng(4_=lAe515!mdm98kC8xp-(@higsWJQgjXVeMUh~jxm?UP7@J;Bt}9eAyI6&cY^&uVXe(Tr-S);VE@hnyGI&LG9ZP-;!%Y#LC%mRj=O<ap$fxcLLfO1p8|14bp0kf2SX6s@xEf1=t$*}WIwfZDQA4{cM{#>&To4S%LiovQd#<FHRBBZFk-xw%|s$u42-J;Z3HCwmCY0widYfVBL15IPcYdSn97eY<THx!y$?yFJF%zY3$(a|C+<-!hEms3oxc{Y0^AQz{c3Hr{V%XtP;{^kEqJ^mV@>5CXxI!+njbs0<YtPCKpspgA2jqoOUl*x(l4@F5mJ}iLR}8qfZc`u2vQ3s+7ths2h*bJZ1H{T`8q&$oTzNT7jOfnSC87DnohVTQ~+js=C(EZt+&4<%3@KXxMGm=E9#073B>m)`=eI1{--tHNZX00TQf*fG3TZ_m%d>dk6Nz{tmx?IFo~>50%Qv!o)a_8F%pSjSoX<b%X#GR(W8P+oQ%pO*fS`Vzg*Ck2XM=R->2?M?OdL?XumW;PC-$mbbxIu{n#KBWC6k)_>o((bCRglI!o6x2V6Mj@lb07BEv4Y#cOcf%}VX}<NupW*q$^M$f<WXTTSt;OSq{v|8n*XCiR+kG0<Y_K8APg=!mQ|X-L&ychKuWel`(McMYDwQnl&gqFb`O`1J{e$k8(UlC@srdo^lQb0{1SaGm*|Z2DL?ygt=&rt3(#FS@5gu)ap|a$F*a!eo7WvXRDRvomKMq7+-0X@MCb`>*m@sDB5Lh%a*s#zxjlQ>^vPq|Na=ZxZD5TgBv=WJ@oL{o*rA@y8|u*a`WCeNJB7Bjz;K{09Ifc^c-;wW`aFb3>?z;=kBt<j=Bncum}!ZcXKVPb#;Zb6t*{^)Z&ZXw|sp9w9}}Md&4Z7gPN>O0}io^{smZiwO^zg5dmt^TR5lWU%OS^!1ccG{PDf0cYz6Fv>=%oSn82%{}v$eD#CH-UsyyhXHw+;}*#jQhG{tV@JInU;K2!U28TJc6htXRxw))BZ}?z#go(7U1}2a1J>dL(rvGV{h;vj4ArAE6;cSvLQ*_JdH49OVN}?So(XlTvL7=mjSDH#(LbhSY7yjv|8Ke@j<@TGZl$zlxQX#3B*>Ewd&?=&%Z2-&;>s<20>i)jI;|+fb(wQjO7t~YD4S@<v@^}IW`B@-L}NR*&p<R>5$r9T>zqTi*l8lMnlhg&Gl!Nkx%gQI-*vHClwZZC_uja1yBVk`jB)-3V?!v&L7HOAdGyj$t(HHW_fdRSUh5J}bE9_5g`GuG`eYl+KzFBaSCNCARI&~%YdqTuaDlIxn~l;937m@U6cL~4IFV=V2dY~Xt>_xF>W5Wq-Z0+rZ}g;*--XRXdxxPiwWF_F?h|MR#qX|@$Z^tTe%!c;(41-q&TLyu0b$9ZQU}yvbcGej6{-)19^`m;m3?-nDpR9@6yQ-wONiGRT+o41K$a}dM(dn>s{%g@@#eru5yA0sT`i2fGiNja)GNa$un*Hc-7j;Ivx0_#dm3aERWw~{@OvZC=d$40)&Dt5*F9mQTkcp~s49f&AT?0bmVKcnP#H*mSCR8=j<I{)%j0DUZ`MT^Y~rrnY}q@7UooP!3aSWFw&LEaOG2u(;8a5~6oi4LCx!sqxALtZn6-;G^t6M-4C-OetK-HW$F_CZVbb=-NnI3QDbEH|ueFc)*lOKb1U$R~XYjSWv1DQg5&9NHE|eg-kEi#GOI-miTL<`g*}fefp@)>Y=+HNma>G1~2-KTj6~CB(40v+u9!_FKdD2%90d{pAU-aAqHRQl#NFY5*e-~GBqhUVt!4VuOPeHQ{lurVeW?Mg$M_Ci>UbFtYZP(^~gQ-GVe;;9)_Nc>qSwF+F+@R&rhC@jmbpHP@KG>?B{I#8CtH?$?Bq05K!A6I5eUviXE3pjHQ<kaFEM;g(TB_k$QbGpkQR>?mi@M9!6x=Y|0gE7~dnTBCYXCU^?fYEJ4Nh>fk~%sLgN6=3A)ogEW1J2o=+u&2>dSZdB(6(9)_kb8gCgeB(T}$VHdPU_kUUqe27(0RqWt<+O8a~grPB{FrFdlST`RvU0a1S!8b;C!i6JVM01r9rA%n>eq3ya~rp<P)1VYCdb($wo1W}7WzcMpM2mMs@9jf6lh_HKOqej)8`bEpXL<GckOk1u>&+ABBS|L-QX;!60Bp-Cl5YAu81@tT$x#6B${G`eJHtbpmI|dRfO1!}){DNlxXI>!8k{(a11;eCf+sx$`t1duQ>FP5AmfR+6Sx8?d!9Q^Wq_Jt5T=z*$3oWdy)GOgAehs%{fO3`20ru6;z;IQ=()LZ<rI=IJTDM?oI<0}TdO`sId0AU}DOpPzO}N^khj(-6vM1jVOiNfK0`GL67X+Qb<UZK8b0jR!*x=)lcQKzFR8k?-lYcYanujX+!OJK@?QGI{ahoVAoDL!<f!3@hu2Asdj>tr|hjW>aWRkkp(5>sTOhP{6!b0bVYO0TSqzgTMScTp`<5OehHF6>eNf-w6Sq0xSHduwHa!zFhFdSzxM%cM!?jGFh6FQ;ihi%>@3`Yu)N_rA7Vl4hoMo{PvHPfJo9TbybP7v@*PG`G|RT%rQUT^!+9`NLZZuZ=G^q-<mK8wn(iYesT{tx;BOSZ7e;0&?EcktOb)!dj7DT@1XJS1yQl$LwIn(L{|K`1B<E{F@)RT6s!Azlt8-Z_~!=&y@vbkh(d9mRGFQMgA4+2FAfp**S+PgT5vd-c^MhpZ|u#eK)bZQnyUzBCweJhL=P<|D>Js2Vmyf(*gQJJnh>7D*xgN!m3X5AK*!D<h3a2aK6@T8Xv2#7nZ8KEE{!m87caFm3@g!7%Z`VBPxyAT)*fGp&&5R3rro7V9!al4&L|g@gNNP{IKG)q+XaZk!+ZPsQTGi~O*Mpe4Tp&Y@voQ;ODIHUg6LJiXhzX!cOM5FDP!8DkO@TEan80v&U9wBm2#B$Dx(hp@IDn)NmD?(HRTU2=VGHh*1>I4Ji%i+;oDyh9Uv6_@NNNbR*2Iw?9|6bx<9lq;2nNpStr0no2NsiS%c9scbA;7-a0rKSCo00GoGfPeu2Ikp_MvBYQl0ssI200dcD"
WS="9d0013b1264d37bac339e0ef4ab34c6728648255cca252b782616673d26b205e"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
AS="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def cp99(k,n):
 g=math.lgamma;a=0.01/8
 def tl(p,u):
  j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(p)+(n-k)*math.log(1-p));s=0.0
  while 0<=j<=n and (t>1e-17*s or j==k):s+=t;t*=(n-j)/(j+1)*p/(1-p) if u else j/(n-j+1)*(1-p)/p;j+=1 if u else -1
  return s
 x,y=1e-12,k/n
 for _ in range(60):
  m=(x+y)/2
  if tl(m,1)<a:x=m
  else:y=m
 lo=(x+y)/2;x,y=k/n,1-1e-12
 for _ in range(60):
  m=(x+y)/2
  if tl(m,0)>a:x=m
  else:y=m
 return lo,(x+y)/2
def h3chk():
 r=[];ok=1
 for A,T,L0,H0 in (([3599, 2785, 616, 632],[432, 341, 87, 77],[760541, 742625, 624492],[1365336, 1806021, 1591392]),([8445, 4753, 669, 689],[1053, 597, 92, 84],[820292, 736892, 641352],[1234118, 1595780, 1436868])):
  I=[cp99(t,a) for a,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def trial0():
 sm=json.loads(lzma.decompress(base64.b85decode(SB)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PE and [64,9,4] in sm[58][3])
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=3*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 raw_w=lzma.decompress(base64.b85decode(WB))
 w75=struct.unpack("<4096I",raw_w)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 mu=floor6(lcb_m16);ptail=Decimal(2)**PT
 pw=mu*ptail-P_OV
 g1=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
 assert Decimal(g1)*pw>=LAM
 b=g1*bwin+EXIT_G+B_PRE_ROWS
 t1=ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==AS)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==WS and len(w75)==4096 and max(xs)<=Decimal(B_CAP))
 ok=int(pk_ok==1 and bwin==BC and g1==GW and str(t1)==CT and adv_ok==1 and w75_ok==1 and H3[0]==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==BC),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def trial_n(seed): return {"null_trial":1}
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
