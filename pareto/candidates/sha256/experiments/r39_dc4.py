import json,lzma,math,random,struct,sys,zlib
from base64 import b85decode as _b85
_R=range;_E=enumerate;_RR=random.Random;_ld=lzma.decompress;_zd=zlib.decompress;_up=struct.unpack;_uf=struct.unpack_from;_pk=struct.pack;Z8=0xFFFFFFFF;Z0=0x3FFFFFFF;Z1=0x1FFFFF;Z2=0x7FFFF;Z3=0x1FFFF;Z4=0xFFFF;Z5=0x3FFF;Z6=0xFFF;Z7=0x7FF;Z9=(1<<256)-1;_L=list
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K39=_up("<39I",_b85("m@kS#kwiCf&-=i&rQ5aXTf$a3@e%P^q=G+^)m|K{n5qZZ0b7F-zJ)O)!+i`@bX~r3{;}SGrv}`cbn%<P!D*Z1hDW~d#+|_r%%Kb<Z!GC8s)Te(+^Mi!+KBmfQc*sbZN@RE$R`7^$A4MB^9$g{N0F!1QDe#mXDKNZg$lPPI3XJ@{B0~v6Ad_1RC5Yty9#P{F3G}y"))
CP=(958857272,0x48B1DB34,710078035,0x3CCEBF95,0x0C46E14C,468090574,0xC419180A,0xD107377E)
MP=(0xE3DA7E02,3300053,0xAC6246B3,0x86B50B22,0xE958B1FE,626885407,0xEF60AA41,863036707,0xF7793B56,5238984,4681481,485413692,0xE80E8582,0xAA6E62C3,0x43768778,0x4890B65C)
TE=(0x899478A0,0xB227EFF1,0x9E2B27ED,0xFF01B8E4);TA=(0xD491068F,0x5E52D03D,0x738FA869,0xCAEFBAC9)
TW=(0xE81E9D82,0xAA6E62C3,0x43768778,0x4890B65C)
KD=(0,0,0,0,0,0,0,0,0x40000000,0xF7801000,0xC0000000,0x0601DCD4,0xFFEFE800,0,0,0)
D8,T8=0x40000000,0x087FF000;D9,T9=0xF7801000,0x03010000;D10,T10=0xC0000000,0x087FF000;D11=0x0601DCD4
G6,W17=0xBCA1C321,0x71E9BA98;FC,TC,W2_=0x008D17B4,0x0CC1B37A,0x9343F474;EB1,R2=0x16082201,0x18B81020
KC1,KW1,KCA,C17=0x535266F3,0x99A2FA50,0xD650F489,0x29585FA2
HN_=(0x50D40,0x50D48);HK=(0x2F2BF,0x2F2B7)
CO_=(0,2,3,8,16,17,18,19,20,24,48,50,51,64,66,67);CM=0x8D15B4;CS2=67;CS_=tuple(CM+(o<<5)for o in CO_)
_bpg_r=_zd(_b85("c-jq&$xhoq06@o1GO-iK8L|P{aKe^A8w`}Ka2RI=T9A9}&Eg9TUoa+JNYqyDAB_41?xFWdLKcaFeD2BW7v$1I50#qhdruD&$gE(M1>aauw_u?PV}0R@6R&&F?7{1*c*TcI0BuXKZ$l0rzQJJtc*P1(F6eTi*AIi5qzoinixjO0!2yGVwifbkB~p{=KxVZlN1}-NjUGg8$s9yM9Vzz+*XQ1nIi1YC_X{`m7-A3&qK-d)q{US&{^vgO+n;bjfb^ip%hZR|dO{f{a3g69lcbUQMN$ec+HILN<{jeGImoo2+LoQ+JZLT`qXpbt{7z<SzVl)6rkU1(z?k3UAk~6;KSF&;I!d!<#v5foE31sNxRo<7?~#D5Nn{|?`;;@vkyf6L^Q^VxjhDWXoK13NL5WQi14G=%I<0~+DKHQ)xgf5J(?JXc^5nEgCq;I;>`j)z*@{ADPiXowSSYIEs@_>O#kDe-@s%HEYv06mmGGt(r2fnl7WBJ<+gYEACDbjcp|ajB1Lk9#NNWhd4ZFMHgf{=O@|2bTop1gQJu`9GB`MY`D^|pqWuvr#LuR-_wN*SR*$)*O-Xh~71pz$SvfDBDl{&psSx<GiZIe%;_7-@TbQ%k|^BhP!_NN_3+I6&D{IQ}AclFyCYG%;q7w#x;-ff$&_f(v)g=P1wqCW1Ci+%dI?@0$tJD?;>#(8wUVLu#z%R}Yq5CPw`ohA<z_2S5QIwF@ZT@F!yTt6+T-EBuccE21?<r8*sV)qm7&y)YQSk9a"))
_BPG=tuple((30+i//3,e&3,(e>>4)&1023,(e>>2)&1,(e>>14)&1023,(e>>3)&1)for i in _R(0,len(_bpg_r),3)for e in(int.from_bytes(_bpg_r[i:i+3],"little"),))
_BP5_U=(428,413,391,416,441,124,394,293,56,98,141,456,356,393,236,442,188,468,359,444,335,483,360,362,155,484,52,364,54,489,56,58,)
OP_CAP=(1,3,8,34,29,24,48,61,74,72,32,63,96,125,137,154,144,192,384,509,634,256,192,67133)
EV_WIN=(2238,1667173,438074,181,1073446,1160169,169984,218249,29600,19219,1044788,261546,18767,3314,286)
W_TOTAL=86<<60
GB_E=tuple((((s+(s>>4)+(u<<5)+2048 if s<500000 else s+(s>>8)+(u<<5)+2048)*86)<<49)+u for u,s in zip(EV_WIN,(3912339,3209755987,839934607,102324,2062207674,2226637388,324640749,415956685,55452679,35643848,1992549012,498166546,35008743,5500796,363315)))
B1=0;B2=8192;B3=12288;UB=14336;KB=30720;AB=31445;A3B=31845;TB=32101;SB=32133;AMB=32165
_K4_B85="{Wp48S^xk9=GL@E0stWa761SMbT8$j;4(i79$f$vfWd6q_o9)*iHmBFi<y=t9X)bySJj;p&<}(RVXzB|^B<tRIW|h8$J43;I`jwk#zvA)yTeY+9Mg?8T9n4&05X9UDnj?|^=WgW%>c;MR9?@VX?skuXNk940{<`;!z4xUHai|B(nHHjxt_X;*Qz5HyVC^XJHKny`^@l|=!qRQDKPVcx5jLz_meF3q%dq?<R|P;#iN3(!wB1P`8`vcVhsP&22aG%b(b8OwDB=x0QZp_r;-f_O$uZ9hfXVRBFign=`Mkr365H(D+XiL4H_t#X-l-T$mvbmjBd?oyR@xliuS8!lw^MIDkg>&z~Vj6=&$EFG7_NR{Rkg*x3_tmR({bKZnEjCnbCH!(``G!lGhe(Ges*M9WH5YZitAaoVHganq0s1ipn3V*1OyWnG!EDXDi*IgqNhrU`y`5+MDgw6L=dUE&7>HyUP|Z_#Im!YBs1ey>AfY4-3++raZh>%5#85tZ_BOkalqh<+>pn_VYCMW6PTB7TgBb-fXU?5ug28Vy^(Nt8Ao;r0RqoiO+^=kO$oMlwgEcxq(vwKi*7Sf@aQ4E9U6A?k+pXR8t~`PENJrqbHN@lXEv}P^ZN##48){P`BSrR#YZL1OeH5>qYpyb?YwWHwq6p&bK>=d7-w}@1hz8jWUehYrJ)8$W?K^S@HgCPK(dKuuVvjg!;Hlg}BZCf*se;bCfjbao4ATcNDq=^mmLrDeU-Oo$kAV;uz$2y2+FJcYpf+)V^xC|EfQ!I_Dc!P(@X4p_^GoL3^8L<pTL*vu*GZ=#id!-c#l@8FR%Tu6R(WUCOVarUaDCB`>HjWYS|O_y8`IqKz0%n;Ezf$DQ8O7g9~K199CWFnj~_meg9nt9kkWBHbw=3rVr}!<Lp=cuANMLuHPR*{IKLc++^)VjJzvqkUx(&o6;`D0C{$H-z{Qfu|=Fhi2hSd5WJ$7}erq*Ctm0W^qA%(T=G5hC)0g0a>1Z5_r`Y6E#TUt3poM<=K?k?OiM=SybkKgg+r-@=i5UqE5M&n|Bh1`?<t!lB0ufwb$-}89Hhnl}^41667slblGM<MG?Mxo3Zr2kauF+;0QDZCJHswC1Jed`0g5*&HBEVTNIKuAXJu$<JleBC-yQSltBr=Xq+cPhoZ?jrw|PI7=Qx7kvA&Y$=%3kJ=yTO(0GEL0TGkcfo|BTTH!s)ub1C*56UAKSu5tWZ1FI=bueXxs=P`0Vnnj-w#`gsbdLO1#S^1k3lz9QA&OaTohxt4ItN%;I6$xe=}ElA)q0i8is9KF?38@BGHl<Lg8PU11~_%)*6)s`a*DW#;@Af|!8@0CT&oz-Z+ZQtG6rB2X1KG$X$7`Y^54?RM>pM-*;U?MaqnsG?sA>Qe_<nEnPnGMXQZ-G+3^5?F`F)!JfD3qggqJQF+h<OSw<v0>{daNwn?h_pfQFY3W5xqyOr)rSOFKM)rN*Jy>yd;v(jao+YfKh1t@1XVc?hLI58F8kh=0@)3S$zRX)!Q%$Yj?okt*7nCT)vs)A!)l{LNl;57)-se3az)sP}dqvrttDVJ*40SAH!i*F`rjV7JKsKZJfGhnx*P!i#d&l`EK<)}R4gIcrvf|NhwjI<a11Ask*FZiP#ezJH%IbQEoNlPmKP+OUOt>-dh_Ama}L<h(?{tviY5@bsNmgf7E6Uz@49O8eiT{=fagKF{85ZN&;%$_=t;O;k&&yOW*;qTHev5;isVxdnOvTJD{3zexjB@b2I#p$M%iAXFLpx}Avb#IIj{qoJceO*+_PSyX_!WM8~=A@3C!Lbzu!!kUx!aDcqJP2D|u;+G8zk5er_Lu2Jgo>BkaCjuMn!My>g@qAlUz*nz5~}Impu7<N;VP}=lx(T<d?L##0IAMyc5!SL=d0v}lil#^JVZJi&;f+Ku!#?DqPq(wYb4Bw-aN{JDLZE!G+o-??stetyTEtFebF?fc^t=}LzE(@om=O7U&}DPj#G?!uz$v%+}7&=_wv_QZ!0dlPUg}sQ=(b!h9TZ@wPu%I1x+z??{1-C@f4IN(a@3^XLBE}f0hL*l*Vf0RsfpLcDPgvD!#M$v2`Gd()0dV7~iwR-%5q;i*{G|(La4R!HjpXyhc#9zXDdS+%sa{{P-~(Yo0iz6KN{AJV8?2bp|$^o{ja7a|ryU!MvBiAmMOYYVdB6kCUDubu-8?NG|GQJh!BBcA$?+fSv6qw63T`lt@AGB+E7Z3eJjE5|E;L@_Co9T?`@|OP4*z3N14{d?*hZoDuhHAb&L9x1~&nU;_tcOGM#9YcHQp6$}6J&J!`nSwdU!f$Mto#%hx0z$h5d#jr!X!{)NIjorS`20g;mWG*Y<pT)6slJnokMS}Ijf@Te`!mPzZ`gYEZ;OX#1Bvmj)@-QmZfe`ax<<A8KVA@%CGmqDQ>*|J5#!EG0VQNOZRVTA<e7wU+YlxPal`bssiOq#DWktN}r3OX5FpS&HY<pLL8@rSPfFKtm&^XviNiTW)PL84DjNLDlzM{{8cz>UWk@Vrcjci@G8RLC;Y-yGW5<$>KW0$V!{c1J{?xpClpa8Mmg+FoRgIWfia&5XQn5>Eb?i;J|=rZ*0vj9GA(GR9cHi`p{%w0+XzyUT)(+ZCq6^{sD`6$YYu-JM%a&%zQVoV0ZVg1xCE38OaYL1*h801tvXE6wS!az5B-^%rH2C3kM+Bk<$LcjMUjKnCJ&OR61tnnE7TP9`gfHvLOiE9TVSgXv|jWgwdgIkz&Mu<eK_*mD-EL1#wCv#RZNXR4NpH~$&!zt|R-`lL`2XsVaHbvd+d)6q8D5uAzGRWU_yA<12aQ0>p{}42s7DNYr#OLBOq+tk^hkTf3VJuqaQE<@})@wwj{-X+zGBKzU5}DMhgz;Waka>b}HI%eB=o^gcSqY}|O{dPDnN1E*A+K!4u7kQ%`En6lW@<#g#L4DDm`-N<0l%29bpE~T$^{U`WK<Zyjw}H9bgv12DM>`(<HFmR$v$cw#9{w+-`q3ft(myb{5o}LDJHr0{((r~&`i`ek-C*jrh+yqn1Y4Wl&KZMa<>-k)oQe5a`9P2IoH0Jt1sh@a&VwxJu-cQiEFaaB#0xK-MFc|UdviwE4Y}i)Lz_+XJ>0tMYaI61#Rg5ie?MadATOW>Dj5y|J`{f$JJM4@)u$QAj6|t4PM7QjQ=klna#`#b3cWeNYx2f@?OxMzMcxp@vYQ`D@s5H=sIv-pM#Owch@;h1mVmY1Bci6a)}sY#_RB|B^E%OsH?D9wWaR|jt4s4Ee=VlAD{s!uVLD#oNt@M>G%_302DzQ@}?Z9>9f-TGDlh&^m@_J*L$L000000p@8yYmR$E500Fubz+?abc3Ah+vBYQl0ssI200dcD"
L_B85="{Wp48S^xk9=GL@E0stWa761SMbT8$j;0SLAx?KQrA%8D8z_1ERW$g#!+kgHINL==!MRL)+VL5__)NuIrDAaEfv&5v^4i<Qb5+<vmWn^UYFJW4%g#HwKlbT}iTB)#0jS(JYHbUaB7wkIguZw4h%%SYvFM|D$<79ljUP0}ja7R$mH~C%M^;9VotU*MsNlpz1U23LFj}qCb4YVdno~RH%qg<G?qAAo>FRzS^FjHc7O?r>Wz>up_g@4&oH2-=;XcgVj8Gz82zQ?%tzt3DtzqVBR;)EkabKNub<Woqx{d^+dYTh^4yP^Bjo*#$#%efudT18}p<+$ysJx05Hj$U!8yKM|;>9niRY0w?Td?G^fPTmv)`>vhZcBWdYM)__B`)-yGQT5S+^JF^e5+q*rD!@?gmFLNiUCoqhSD=a?RBlz+p90TuJMJ4HQgb4E#K`jyGN43(u6?TUEk5T2PDt-k&am1D-y>*FmO&b*UAeKa4E?2uboVm)L5s0hq8Z2##|Ebtn8yeX?(D)b9Xvgjt2@BJXL${jR?kcTdQ@?l+thSpCNv3Up8QSOB{{djPLw_Prfa?8i4BS&LvN4)#QUAbb$1ops3~@UeA?ku`@k=HClnsISN(t@KW<CMmnHSg=kXUTer#9b0O`+~MLkj0YqTuifhu&we1OdeCrht49`bICNQm73o7dRB+dXWbd7&<bL1OkSvd6xRuG=fu3%mN~Ku-fO=~^pk&GO6+TbAzw(YP{{`N5K4_p!Q0<jVsTJ_`j!Dr&$IQ@dRc)6YW5U~N<j>_aFb)f$>pA71D{oeTiDh>dSFJ14D?sD|;2I=~-%0Nh^XocSR%`RvY}8g*78%S1Wgt1FZ2=k8h_qHK+ax&;H)zbgH^zb4R<2(Z~j+jKBrwLzAq$4r;}GxLL#+k!5~L?+JRV5-5-J71KK+4oOP=Jn^0K(;%|S!k)=$visEBR$WH(4edw;6L!h_Rulwa7GqgOEWVG@)8ojclLQz@=mES$2|thin3Gb>>wJG^7DylNy;^=6?10*<+MD1`dlhf10UBKjtsECqP{J8C_|ZoFeglL6)Q+BuCPzE?K8$RIx>s)NO6Z>-Ei47Q@EvV6ram7BHoqI9y0~_QD#6tMtLGp@xtl(%V$R@_e!si!Q~j$>gPy60A7O`lCj%Kuc#lkRveAgU#Z=?SZ{$OgsD1)h*GYc3af*O`7Ft}e^uf_x1O?L+e`xSUhDwbgN{y>-#L0)=&==!ou2dZ8$cryr^_r*To=htvM|30+}3Brznf@$RVn6?Hh#4t@&PkxtA1NlLA$4mUXBWcMnqGv>gIJiKZL991}4|7ze8l;Ylqekq&XV(sjxCLE`YD9<kT;z0<{SJp^CZ|JwSGGC;H@@t)29glXe>?2*^dHlhyTW%f>Y2^hEe;%c9_(aiJhfh5khOE+k(tm^iFO*(t>Q_w|BDM)d%BNZ8J+V+%<M(XjU)AdT+hS4)_weo#i<4579wIhwh*Tf-kM@IoL`*$AC2SF#fnVW{=+L;C#_?R$U-2i_?03sS%^(Id|2m=81-t--02j!WTwhkOnnZt+He6T%k6KBp+>>SD(gj)}5IpmrWM*mzJsFhD&N5dw*(K8RP3A33*rBkt(a1oP!Yf{`WRzI^}?YAtp*moHa|FTiGqOVk;ynxhi_>wC=-ag-WD!%ZVx&f1J#Dh<-v3o8HK`itMS2$rRxaBaGSl-@G03M~}fYiRd0Yu{~R4p8W+B<|Q8{R;2}>t(w8Ja6PZmwuQCFjjg^X&GsBNaIETJ*n#!@uy0R<v&%^cF6|kzY}5Qc$&p?O{52P0<}GjOZ<FWN-*6H2{Q4(zx|kKCH^6ZR8YEOG)Wx=SLupH0@I#-6yS4!e5u1}lH#lvbX|Ravil7_WhXD@rElQrc_teji2EkRgYAbOi1xpl64E-`2n^k&C!JJivHQX)^Oq7(H1vZr-jyz6F9{z=-9Rra%K?;|vxSSJ)vUi2*{-X8nzW|=dA>=Jw#7A6$0{cvj(JNU4s}gJ*3D^_JZ6Q8))N90Yrs10PGuZzxeRWLOiJD(xAL5=2Nt(761baMEK?=YPL1{UIGW5OPqB{&FAM7%1D9CZ4-=3fzYH1Uv4X%Foik!n{IPul^)kB23K8c3T>loKF{Iow_6g?QGoGMQJytJ70@QKRYSbW{G<SB9CgjddP{4K;1F~4z(7LcyCbQ35PTGLxM#*}>n)qTiwz5k;h3_0rTYp-RVlU`_$Nwy|Y@1Q#;m3}vM!3l~_Uw<z!nbKEUR38vv!o*RJ6Hsmvm~P<#QHGmYaa$QMn5~Fb#~?5a**KlQ{t)i5>M!zTP83?QH;itwbq4MO1(D_Df%I=>4*juXH&!5SF`Y?ThCZsX?woTH8Kz;$85p*rU1a?Q1iI`Wa3r-8L@e9K1qbaUUJ!IA^+ft<9`t$pzGu#5LEw#!>V}(9W@Bdt1Muxm6JNl>Yu&kM7VkbM5PpPT4|R&((v;BQv31SXwk5sAx+Srf$Gi8n+bJH)ew%~f3VrgXS4{`A!8g=W5Np?NX9T;V_yIU<kjp*>l=&cZ|>f{00000!)=MQ?E{t+00Gty@DKn1=?NkqvBYQl0ssI200dcD"
_L3R=_zd(_b85("c-j?@F-RL>7>1ws@aR<t+@+lS4$38<7@?4MN|BammrRn}<al>b(9JrC-AtyVlLiFq6tlV2OlCbOB#xPMQ>S(`Q=Qt&^6~O~@V(DBx9TjqtQeLIF;on89nVEg{Cq~lE}Moc@bgtl8$5%0Jj2jX@+cTKM-0yC+|z&L;F#o@!3ljSIcDl=VzkvDtmvt#@P_w0Y<&9M*lvaY=KNPhmv;ejupELKtval6)}-3tOEgoM>=PVeMO0F{Cs;rD)uY}cib#emRF{MKH|uuYUI{4WVrHiIG0zSB0DFf@fVYeG8N0KZR!S)+=h(g3*ZxoJ8|<8qkjwQQuN~sw#ADv(r=+i<kQ1Xg<<jWh<Fuw1!-pcLO<j&yEVH$)@`18%>bI4B*QBe#g`QpruT;L4HB>iKa;wfnVUz4Zoj)p0HT|owM#r%d*UF5wcc^yyA2Bdlp#"))
def _ev_l3(idx,x):
 p=0
 for _ in _R(idx+1):nin,ng,no=_L3R[p],_L3R[p+1],_L3R[p+2];p+=3;gs=_L3R[p:p+3*ng];p+=3*ng;os_=_L3R[p:p+no];p+=no
 v=[(x>>i)&1 for i in _R(nin)]
 for i in _R(0,3*ng,3):e=gs[i]|(gs[i+1]<<8)|(gs[i+2]<<16);op=e&3;va=v[(e>>4)&127]^((e>>2)&1);vb=v[(e>>11)&127]^((e>>3)&1);v.append((va^vb)if op==0 else((va&vb)if op==1 else(va|vb)))
 r=0
 for bi,o in _E(os_):r|=((o-254)if o>=254 else(v[o>>1]^(o&1)))<<bi
 return r,ng
def S0(x):return((x>>2)^(x<<30)^(x>>13)^(x<<19)^(x>>22)^(x<<10))&Z8
def S1(x):return((x>>6)^(x<<26)^(x>>11)^(x<<21)^(x>>25)^(x<<7))&Z8
def s0(x):return((x>>7)^(x<<25)^(x>>18)^(x<<14)^(x>>3))&Z8
def s1(x):return((x>>17)^(x<<15)^(x>>19)^(x<<13)^(x>>10))&Z8
def CH(e,f,g):return g^(e&(f^g))
def MAJ(a,b,c):return(a&b)|(c&(a^b))
def _ctz32(x):
 r=0
 if(x&Z4)==0:r+=16;x>>=16
 if(x&255)==0:r+=8;x>>=8
 if(x&15)==0:r+=4;x>>=4
 if(x&3)==0:r+=2;x>>=2
 return r+(0 if(x&1)else 1)
def inF8(w):return((s0((w+D8)&Z8)-s0(w))&Z8)==T8
def inF9(w):return((s0((w+D9)&Z8)-s0(w))&Z8)==T9
def inF10(w):return((s0((w+D10)&Z8)-s0(w))&Z8)==T10
def f11t(w):
 d=(s0((w+D11)&Z8)-s0(w))&Z8
 if d==0x2000BE60 or d==0xE000BE60:return 1
 if d in(0x2000BDE0,0xE000BDE0,0x20013E60,0xE0013E60,0x20013DE0,0xE0013DE0):return 2
 return 0
def comp39(cv,w16):
 w=_L(w16)+[0]*23
 for i in _R(16,39):w[i]=(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&Z8
 a,b,c,d,e,f,g,h=cv
 for r in _R(39):t1=(h+S1(e)+CH(e,f,g)+K39[r]+w[r])&Z8;t2=(S0(a)+MAJ(a,b,c))&Z8;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&Z8,c,b,a,(t1+t2)&Z8
 return[(a+cv[0])&Z8,(b+cv[1])&Z8,(c+cv[2])&Z8,(d+cv[3])&Z8,(e+cv[4])&Z8,(f+cv[5])&Z8,(g+cv[6])&Z8,(h+cv[7])&Z8]
def drw(wi):h=comp39(IV,[0x44433452,wi&Z8,(wi>>32)&Z8,0x52484F57]+[0]*12);return(h[0],h[1],h[2],h[3])
def _run16(cv,m):
 a=[cv[3],cv[2],cv[1],cv[0]]+[0]*16;e=[cv[7],cv[6],cv[5],cv[4]]+[0]*16
 for r in _R(16):t1=(e[r]+S1(e[r+3])+CH(e[r+3],e[r+2],e[r+1])+K39[r]+m[r])&Z8;e[r+4]=(a[r]+t1)&Z8;a[r+4]=(t1+S0(a[r+3])+MAJ(a[r+3],a[r+2],a[r+1]))&Z8
 return a,e
def _stp(s,k,w):t1=(s[7]+S1(s[4])+CH(s[4],s[5],s[6])+k+w)&Z8;return[(t1+S0(s[0])+MAJ(s[0],s[1],s[2]))&Z8,s[0],s[1],s[2],(s[3]+t1)&Z8,s[4],s[5],s[6]]
def vgpf(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,TA[0],TA[1],TA[2],TA[3],0,0,0,0];E=[cv[7],cv[6],cv[5],cv[4],0,0,0,0,0,0,0,0,TE[0],TE[1],TE[2],TE[3]];M0=[0]*12+_L(TW)
 for r in _R(12):
  d,f,g,h,e=A[r],E[r],E[r+1],E[r+2],E[r+3]
  if r<8:b=A[r+3];t1=(A[r+4]-S0(b)-MAJ(b,A[r+2],A[r+1]))&Z8;E[r+4]=(d+t1)&Z8
  else:t1=(E[r+4]-d)&Z8
  M0[r]=(t1-f-S1(e)-CH(e,h,g)-K39[r])&Z8
 M1=[(M0[i]+KD[i])&Z8 for i in _R(16)];w0=_L(M0)+[0]*4;w1=_L(M1)+[0]*4
 for i in _R(16,20):w0[i]=(w0[i-16]+s0(w0[i-15])+w0[i-7]+s1(w0[i-2]))&Z8;w1[i]=(w1[i-16]+s0(w1[i-15])+w1[i-7]+s1(w1[i-2]))&Z8
 if w0[16]!=G6 or w0[17]!=W17:return 0,M0
 if((w1[16]-w0[16])&Z8)!=0xF7801000 or((w1[17]-w0[17])&Z8)!=0xC0000000:return 0,M0
 tr_=f11t(M0[11])
 if not tr_ or not(inF8(M0[8])and inF9(M0[9])and inF10(M0[10])):return 0,M0
 s0s=_L(cv);s1s=_L(cv)
 for r in _R(18):
  s0s=_stp(s0s,K39[r],w0[r]);s1s=_stp(s1s,K39[r],w1[r])
  if r==7 and(s0s[0]!=TA[3]or s0s[1]!=TA[2]or s0s[2]!=TA[1]or s0s[3]!=TA[0]):return 0,M0
  if r==11 and(s0s[4]!=TE[3]or s0s[5]!=TE[2]or s0s[6]!=TE[1]or s0s[7]!=TE[0]):return 0,M0
  if r==16 and(((s1s[0]-s0s[0])&Z8)!=0xFCFF0000 or((s1s[4]-s0s[4])&Z8)!=0x00000100):return 0,M0
  if r==17 and(((s1s[0]-s0s[0])&Z8)!=0 or((s1s[4]-s0s[4])&Z8)!=0x807D6401):return 0,M0
 return tr_,M0
def rec_u5_bp(g30,u5):
 v=[(g30>>(5+i))&1 for i in _R(25)]+[(u5>>i)&1 for i in _R(5)]+[0]*215
 for k,op,a,na,b,nb in _BPG:va=v[a]^na;vb=v[b]^nb;v[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb))
 u=0
 for b,e in _E(_BP5_U):u|=(v[e>>1]^(e&1))<<b
 return u
def _b8b():
 rows=[1<<(32+r)for r in _R(32)]
 for c in _R(32):
  v=s0(1<<c)
  for r in _R(32):
   if(v>>r)&1:rows[r]|=1<<c
 for col in _R(32):
  piv=col
  while not((rows[piv]>>col)&1):piv+=1
  rows[col],rows[piv]=rows[piv],rows[col]
  for r in _R(32):
   if r!=col and((rows[r]>>col)&1):rows[r]^=rows[col]
 inv_r=[rows[r]>>32 for r in _R(32)]
 def s0_inv(B):
  u=0
  for r in _R(32):
   if(B&inv_r[r]).bit_count()&1:u|=1<<r
  return u
 fx=(1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27)|(1<<2)|(1<<10)|(1<<1);B0=(1<<2)|(1<<10);u0=s0_inv(B0);Bv=[];uv=[]
 for b in _R(32):
  if not((fx>>b)&1):
   bv=1<<b
   if b==19:bv|=1<<2
   if b==31:bv|=1<<10
   if b==29:bv|=1<<1
   Bv.append(bv);uv.append(s0_inv(bv))
 rhs0=(B0^u0)&31;mat=[]
 for r in _R(5):
  row=((rhs0>>r)&1)<<24
  for c in _R(24):
   if((Bv[c]^uv[c])>>r)&1:row|=1<<c
  mat.append(row)
 pivs=[];r=0
 for c in _R(24):
  if r>=5:break
  p=-1
  for rr in _R(r,5):
   if(mat[rr]>>c)&1:p=rr;break
  if p<0:continue
  mat[r],mat[p]=mat[p],mat[r]
  for rr in _R(5):
   if rr!=r and((mat[rr]>>c)&1):mat[rr]^=mat[r]
  pivs.append(c);r+=1
 _Bb=B0;_ub=u0
 for ri,pc in _E(pivs):
  if(mat[ri]>>24)&1:_Bb^=Bv[pc];_ub^=uv[pc]
 fB=[];fu=[]
 for c in _R(24):
  if c not in pivs:
   bb=Bv[c];uu=uv[c]
   for ri,pc in _E(pivs):
    if(mat[ri]>>c)&1:bb^=Bv[pc];uu^=uv[pc]
   fB.append(bb);fu.append(uu)
 return _Bb,_ub,fB,fu
def bw2(d6,hi4):return((d6>>8)+((hi4<<8)|hi4))&Z6
def bw3(d6,hi4):return((d6>>8)+((hi4<<7)|hi4))&Z7
def ut5(d6,hi4):tx_=(d6>>14)^(hi4*5);t31=(tx_>>5)+(tx_&31);return(t31-31 if t31>=31 else t31)+1
class _DT:
 def __init__(S_):
  S_.mem=[0]*32224;S_.lp=[0]*8
  for l in _R(256):
   for b in _R(8):
    if(l>>b)&1:S_.lp[b]|=1<<l
  S_.stm=0;S_.shm=0
  for s in _R(25):
   S_.shm|=1<<(5+10*s)
   for b in _R(5):S_.stm|=1<<(5+b+10*s)
  stage123_sram(S_.mem,0,0,0,0,0,0,0);_Bb,_ub,fB,fu=_b8b();S_.b8b=(_Bb,_ub,fB,fu);sn_=bytearray(16384);pk_=0;mem=S_.mem;B=_Bb;u=_ub;cB=[0]*19;cU=[0]*19
  for j in _R(19):
   vb=fB[j];vu=fu[j]
   for i in _R(j):vb^=fB[i];vu^=fu[i]
   cB[j]=vb;cU[j]=vu
  for m in _R(1<<19):
   if m:tz=_ctz32(m&-m);B^=cB[tz];u^=cU[tz]
   G=(B-u)&Z8;d6=(G>>5)&Z1;hi4=(G>>26)&15;bk=d6&Z5;sc=sn_[bk]
   if sc<25:sn_[bk]=sc+1;car=G^u^B;u5=((car>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4);tx_=(d6>>14)^(hi4*5);t31=(tx_>>5)+(tx_&31);tag=(t31-31 if t31>=31 else t31)+1;mem[UB+bk]|=((tag<<5)|u5)<<(sc*10);bp_=1<<(d6&255);d8=d6>>8;mem[B1+d8]|=bp_;mem[B2+((d8+((hi4<<8)|hi4))&Z6)]|=bp_;mem[B3+((d8+((hi4<<7)|hi4))&Z7)]|=bp_;pk_+=1
  S_.pk_=pk_;raw=_ld(_b85(_K4_B85));S_.k11=_L(_uf("<24H",raw,0));S_.nkv=[(-k)&Z7 for k in S_.k11];S_.cbc=_L(raw[48:64]);S_.cbs=[];st=0
  for cnt in S_.cbc:S_.cbs.append(st);st+=cnt
  assert st==25;S_.tb=25;n16=(len(raw)-64)//2
  for bi in _R(25):
   o=bi*256;ab=AB+bi*16
   for l in _R(256):v=(raw[64+o+l]<<8)|raw[64+n16+o+l];mem[ab+(l>>4)]|=v<<((l&15)*16)
  for ki in _R(24):_w6(mem,AMB+12,ki,S_.k11[ki])
  stage123_sram(mem,0,0,0,0,0,1,0,0);cb_=(KCA-C17)&Z8;_st3=s1(TW[3]);aw_=A3B
  for ti in _R(2):
   for ki in _R(24):
    _kt=(-((HK[ti]<<11)|S_.k11[ki])-_st3)&Z0;s_=[(0,0,0)]
    for i in _R(32):
     ta1=(TA[1]>>i)&1;ta0=(TA[0]>>i)&1;te1=(TE[1]>>i)&1;te0=(TE[0]>>i)&1;kc=(KC1>>i)&1;cb=(cb_>>i)&1;kb=(_kt>>i)&1;r2b=(R2>>i)&1;eb1b=(EB1>>i)&1;nx_=[]
     for a3,ce,ceq in s_:
      for x in(0,1):
       se=x+kc+ce;e11b=se&1;nce=se>>1
       if r2b and e11b!=eb1b:continue
       if i<30:
        mj=(ta1&ta0)^(ta1&x)^(ta0&x);ch=(te1&te0)^((1-te1)&e11b);val=ceq+cb+ch-mj-kb
        if val&1:continue
        nceq=val>>1
       else:nceq=0
       nx_.append((a3|(x<<i),nce,nceq))
     s_=nx_
    bks=[[],[],[],[]]
    for a3,_,_ in s_:
     if f11t((KW1-a3)&Z8):e11=(a3+KC1)&Z8;t16=(KCA-MAJ(TA[1],TA[0],a3))&Z8;kap=(t16-(C17-CH(TE[1],TE[0],e11)))&Z8;K_=(-kap-_st3)&Z8;bks[K_>>30].append(a3)
    for h2 in _R(4):
     lst=sorted(bks[h2],key=lambda x:(x+KC1)&Z8);cnt=len(lst);assert cnt in(8,16);mi=ti*96+ki*4+h2;mem[AMB+(mi>>4)]|=((cnt<<9)|(aw_-A3B))<<((mi&15)*16)
     for j,a3 in _E(lst):mem[aw_+(j>>3)]|=a3<<((j&7)*32)
     aw_+=cnt>>3
  assert aw_==TB
class _MT:
 __slots__=("c","ev","ok","gt1","gt2","vf","ca","cf")
 def __init__(S_):S_.c=[0]*24;S_.ev=[0]*15;S_.ok=1;S_.gt1=0;S_.gt2=0;S_.vf=0;S_.ca=0;S_.cf=0
 def gates(S_):return sum(S_.c[i]*OP_CAP[i]for i in _R(24))
_tm=_up("<408H",_zd(_b85("c-oaxu};G<5Pf%c$j}N@g-9&4MGUYJ39*;0BLf?Ar7rCKjs8FfB=&v|pTWYw#^rK}&Iys=ET8Om&(HEZ1H&N8WGi5Xh2(RY>x8+*O7aVy?9{>4cKpVK3}ZpvO-)QuNDg@5wi;wat<(?;HgSAb?ck7_pN;CX?kaqqwMZpnmGEbdzf|N_PX_gZbwF2*KmPU;-F-N{*2mECqw^H{w(=KeE>wvI)tZ0f_LrDzUzUp2eDC&#a{3Q{Po+S2f98MDt3cm9hlBQk?e|3IL)xqKU2OV!f`{IjX#G9n%2Xc{{reI9qWcS{3C;tgiD$kx{=5G`;s@gg<hT%+")));_PAAR=_b85("01g2U6Bq&z0}%!a2n-Sz1Q!Jf5)~905E&dH4HzIL2Nf0{1QHP<8zcZ73=|z74jL632M;kDG9D8rG$;roHYpPzI4Tq?3lcjNJRAZCJ_|n?KqNsd0trJ6L=i<OMlB;QCMp92N(xI2OcYHaPAm=*P#aMuD=!=`3=dTnRw*4GSR(}xS`%9yTrB");THM41_M=tuple(_tm[i*24:(i+1)*24]for i in _R(17))
def thm41_ub(wc_,ev):
 mults=(1,wc_)+tuple(ev);ub=[0]*24
 for ri,mult in _E(mults):
  row=THM41_M[ri]
  for k in _R(24):ub[k]+=mult*row[k]
 return ub
def run_window_py(tbl,wi,wc_,cp_=None,rho=None):
 m=_MT();C=m.c;Q=Z9;CO=CO_;HN=HN_;mem=tbl.mem;lp=tbl.lp;t5m=tbl.stm;shm=tbl.shm;_st3=s1(TW[3])
 if rho is None:rho=drw(wi)
 def br(n=1):C[22]+=n
 def ld(wa):C[7]+=1;C[0]+=1;C[6]+=1;ok=1 if wa<32224 else 0;m.ok&=ok;return mem[wa if ok else 0]
 def cev(ek):
  C[13]+=1;br()
  if cp_ is not None and m.ev[ek]>=cp_[ek]:m.ca+=1;return True
  C[15]+=1;m.ev[ek]+=1;return False
 def hac(a,c,bit):br();C[21]+=2;return((a^c)^Q,a|c)if bit else(a^c,a&c)
 def _sv(kbit,a,bw):br();C[21]+=2;return((a^bw)^Q,a&bw)if kbit else(a^bw,a|bw)
 def fa(a,b,c):C[21]+=5;t=a^b;return t^c,(a&b)|(t&c)
 def X(a,b):C[21]+=1;return a^b
 def N(a,b):C[21]+=1;return a&b
 def O(a,b):C[21]+=1;return a|b
 def mf(a,rk,c):br();C[21]+=1;return(a|c)if rk else(a&c)
 def mr(a,rk,c,cs_):
  br()
  if rk==0:C[21]+=1;return a&c
  br()
  if rk==1:C[21]+=1;return a|c
  br();rv=cs_ if rk==2 else(cs_^Q);C[21]+=4;return(a&c)|((a^c)&rv)
 def xrf(a,rk):br();return(a^Q)if rk else a
 def xu(a,rk,hc,c):return xrf(a,rk)if hc else xr(a,rk,c)
 def mu(a,rk,c,hc,s):return mf(a,rk,c)if hc else mr(a,rk,c,s)
 def xr(a,rk,cs_):
  br()
  if rk&2:a=X(a,cs_)
  br();return(a^Q)if(rk&1)else a
 def xrp(a,r0,rj,cs_,hc):
  if hc:x=X(a,cs_);C[0]+=1;br();return(x^Q)if((r0^rj)&1)else x
  d=r0^rj;C[0]+=2;br()
  if d&2:a=X(a,cs_)
  br();return(a^Q)if(d&1)else a
 def s1b(cv,blk,cw,eb,_ao):
  d,i_,e,j_=cv[0],cv[1],cv[4],cv[5];ab=0x7FFC0E07|(blk<<15);C[15]+=15;C[10]+=10;dl=(_ao&7)-7;a0c=dl&7;bw3=1 if dl<0 else 0;a0=[0]*27;k3=(_ao>>3)&1;C[22]+=2
  if bw3==0:a0[3]=(lp[0]^Q)if k3 else lp[0];bw=0 if k3 else lp[0]
  else:a0[3]=lp[0]if k3 else(lp[0]^Q);bw=lp[0]if k3 else Q
  for b in _R(4,9):a0[b],bw=_sv((_ao>>b)&1,lp[b-3],bw)
  bw9=bw;v90=((_ao>>9)&15)-7;v91=v90-1;b130=1 if v90<0 else 0;b131=1 if v91<0 else 0
  for b in _R(9,13):
   c0=(v90>>(b-9))&1;c1=(v91>>(b-9))&1;C[0]+=1;br()
   if c0==c1:a0[b]=Q if c0 else 0
   else:br();a0[b]=bw9 if c1 else(bw9^Q)
  C[0]+=1;br()
  if b130==b131:b13=Q if b130 else 0
  else:br();b13=bw9 if b131 else(bw9^Q)
  bw=b13;a0[13],bw=_sv((_ao>>13)&1,lp[6],bw);a0[14],bw=_sv((_ao>>14)&1,lp[7],bw);b15=bw;hi0=((_ao>>15)-(ab>>15))&Z3;hi1=(hi0-1)&Z3;br();a0[15]=b15 if(hi1&1)else(b15^Q);a6c=(((hi0^hi1)>>1)&1)==0;a7c=(((hi0^hi1)>>2)&1)==0;C[22]+=2
  if a6c:a0[16]=Q if((hi0>>1)&1)else 0
  else:br();a0[16]=b15 if((hi1>>1)&1)else(b15^Q)
  if a7c:a0[17]=Q if((hi0>>2)&1)else 0
  else:br();a0[17]=b15 if((hi1>>2)&1)else(b15^Q)
  ahc=(hi0&0x7F)!=0;C[11]+=1;br()
  if not ahc:
   for b in _R(22,27):
    sh=b-15;c0=(hi0>>sh)&1;c1=(hi1>>sh)&1;C[0]+=1;br()
    if c0==c1:a0[b]=Q if c0 else 0
    else:br();a0[b]=b15 if c1 else(b15^Q)
  e0l=a0c+(eb&7);e0c=e0l&7;e0=[0]*30;eb3=(eb>>3)&1;C[22]+=2
  if e0l<8:e0[3]=(a0[3]^Q)if eb3 else a0[3];cy=a0[3]if eb3 else 0
  else:e0[3]=a0[3]if eb3 else(a0[3]^Q);cy=Q if eb3 else a0[3]
  for b in _R(4,15):e0[b],cy=hac(a0[b],cy,(eb>>b)&1)
  c15=cy;C[15]+=3;e00=(hi0+(eb>>15))&Z3;e01=(e00+1)&Z3;e10=(e00-1)&Z3;fb=X(b15,c15);br();e0[15]=(fb^Q)if(e00&1)else fb;ehc=(((e01^e00)|(e10^e00))&0x7C00)==0;C[11]+=1;br()
  if not ehc:
   fp=N(b15^Q,c15);fm=N(b15,c15^Q)
   for b in _R(25,30):sh=b-15;b00=(e00>>sh)&1;f1=((e01^e00)>>sh)&1;f2=((e10^e00)>>sh)&1;C[22]+=3;fl=0 if(not f1 and not f2)else(fb if(f1 and f2)else(fp if f1 else fm));e0[b]=(fl^Q)if b00 else fl
  K5=(FC+cw+1+(MAJ(a0c,d,i_)&7)+(CH(e0c,e,j_)&7)+((~a0c)&7))&31;s0v=[0]*5;s1v=[0]*5
  if ahc:
   C[22]+=4;s0v[0]=(a0[13]^Q)if(((a0c>>2)^(hi0>>7))&1)else a0[13];t=X(a0[3],a0[14]);s0v[1]=(t^Q)if((hi0>>8)&1)else t;t=X(a0[4],a0[15]);s0v[2]=(t^Q)if((hi0>>9)&1)else t
   if a6c:s0v[3]=(a0[5]^Q)if(((hi0>>1)^(hi0>>10))&1)else a0[5]
   else:t=X(a0[5],a0[16]);s0v[3]=(t^Q)if((hi0>>10)&1)else t
   if a7c:
    s0v[4]=a0[6]
    if(((hi0>>2)^(hi0>>11))&1):K5^=16
   else:
    s0v[4]=X(a0[6],a0[17])
    if((hi0>>11)&1):K5^=16
  else:
   s0v[0]=X(a0[13],a0[22]);br()
   if(a0c>>2)&1:s0v[0]^=Q
   for b in _R(1,5):s0v[b]=X(X(a0[b+2],a0[b+13]),a0[b+22])
  if ehc:
   for b in _R(4):t=X(e0[b+6],e0[b+11]);br();s1v[b]=(t^Q)if((e00>>(10+b))&1)else t
   s1v[4]=X(e0[10],e0[15])
   if(e00>>14)&1:K5^=16
  else:
   for b in _R(5):s1v[b]=X(X(e0[b+6],e0[b+11]),e0[b+25])
  c3=[];c4=[];br()
  if(K5&1)==0:u0_=X(s0v[0],s1v[0]);c1=s0v[0]
  else:u0_=X(s0v[0],s1v[0])^Q;c1=Q
  C[22]+=2
  if(K5&1)==0:
   t1=X(X(s0v[1],s1v[1]),c1)
   if((K5>>1)&1)==0:u1_=t1;c2=O(s0v[1],s1v[1])
   else:u1_=t1^Q;ab1=N(s0v[1],s1v[1]);c2=ab1^Q;c3.append(ab1)
  else:
   ab1=X(s0v[1],s1v[1])
   if((K5>>1)&1)==0:u1_=ab1^Q;c2=Q
   else:u1_=ab1;c2=s0v[1]^Q;c3.append(s0v[1])
  C[22]+=2
  if(K5&3)==1:
   ab2=X(s0v[2],s1v[2])
   if((K5>>2)&1)==0:u2_=ab2^Q;c3.append(s0v[2])
   else:u2_=ab2;K5=(K5+8)&31
  else:
   t2=X(X(s0v[2],s1v[2]),c2)
   if((K5>>2)&1)==0:u2_=t2;c3.append(N(s0v[2],s1v[2]))
   else:u2_=t2^Q;c3.append(O(s0v[2],s1v[2]))
  hit=N(N(u0_^Q,u1_^Q),u2_);c3.extend((s0v[3],s1v[3],a0[3]^Q));c4.extend((s0v[4],s1v[4],a0[4]^Q))
  for b in(3,4):
   db=(d>>b)&1;ib=(i_>>b)&1;C[0]+=1;C[22]+=2
   if db==ib:
    if db:K5=(K5+(1<<b))&31
   else:(c3 if b==3 else c4).append(a0[b])
   eb_=(e>>b)&1;jb_=(j_>>b)&1;C[0]+=1;C[22]+=2
   if eb_==jb_:
    if eb_:K5=(K5+(1<<b))&31
   else:(c3 if b==3 else c4).append(e0[b]if eb_ else(e0[b]^Q))
  C[7]+=1;br()
  while len(c3)>=3:a_=c3.pop();b_=c3.pop();c_=c3.pop();s_,co_=fa(a_,b_,c_);c3.append(s_);c4.append(co_);C[7]+=1;br()
  C[7]+=1;C[22]+=2
  if len(c3)==2:
   if((K5>>3)&1)==0:u3_=X(c3[0],c3[1]);c4.append(c3[0])
   else:u3_=X(c3[0],c3[1])^Q;K5^=16
  else:
   if((K5>>3)&1)==0:u3_=c3[0]
   else:u3_=c3[0]^Q;K5^=16
  u4_=c4[0]
  for k_ in _R(1,len(c4)):C[8]+=1;C[7]+=1;br();u4_=X(u4_,c4[k_])
  br()
  if(K5>>4)&1:u4_^=Q
  return N(hit,N(u3_^Q,u4_))
 def s2b(bi,wo,Rb):
  bs_=KB+bi*29;a2p=[ld(bs_+i)for i in _R(11)];an=[ld(bs_+11+i)for i in _R(11)];ca_=ld(bs_+22);nk5=[ld(bs_+23+i)for i in _R(5)];vl2=ld(bs_+28);C[8]+=29;y=[0]*11;cy=0;br()
  if wo&1:y[0]=a2p[0]^Q;cy=a2p[0]
  else:y[0]=a2p[0]
  for b in _R(1,11):y[b],cy=hac(a2p[b],cy,(wo>>b)&1)
  cy_=cy;wrs=(wo&Z7)+(Rb&Z7);wrl=wrs&Z7;cw2=(wrs>>11)&1;C[8]+=1;S=[0]*11;cy=0;br()
  if wrl&1:S[0]=an[0]^Q;cy=an[0]
  else:S[0]=an[0]
  for b in _R(1,11):S[b],cy=hac(an[b],cy,(wrl>>b)&1)
  cS=cy;nk1,nk2,nk3,nk7,nk9=nk5;n5b=X(nk2,nk3)^Q;nk4b=N(n5b,nk1)^Q;nk10b=N(nk9^Q,N(nk7,n5b)^Q);nk=(Q,nk1,nk2,nk3,nk4b,n5b,Q,nk7,0,nk9,nk10b);rb0=Rb&1;br();cy=Q if rb0 else 0;ck=1 if rb0 else 0
  for b in _R(1,11):
   rb=(Rb>>b)&1;br()
   if b==6:
    if ck==0:br();ck=1 if rb else 0;cy=Q if rb else 0
    else:
     br()
     if ck==1:cy=Q
     else:
      br()
      if rb:ck=1;cy=Q
   elif b==8:
    if ck==0:cy=0
    else:
     br()
     if ck==1:br();ck=1 if rb else 0;cy=Q if rb else 0
     else:
      br()
      if not rb:ck=0;cy=0
   else:
    nb=nk[b]
    if ck==0:
     br()
     if rb:cy=nb;ck=2
    else:
     br()
     if ck==1:
      br()
      if not rb:cy=nb;ck=2
     else:br();cy=O(nb,cy)if rb else N(nb,cy)
  cs_=cy;c11=X(X(cS,ca_),X(cy_,cs_));br()
  if cw2:c11^=Q
  pv=S+y+[c11];C[21]+=71
  for pi_ in _R(0,142,2):pv.append(pv[_PAAR[pi_]]^pv[_PAAR[pi_+1]])
  y18,y19,y20,y21,z5,P18,P22,j5,j6,j7,P14,q5,q6,v2,v3,v6,v7,q7,q8,v4,v8,q9,v1,q2=(pv[30],pv[25],pv[34],pv[48],pv[39],pv[51],pv[53],pv[55],pv[57],pv[58],pv[61],pv[66],pv[71],pv[72],pv[73],pv[46],pv[38],pv[79],pv[82],pv[83],pv[84],pv[87],pv[89],pv[93]);rk_=[];hc_=[];C[15]+=4;C[10]+=4;C[11]+=2
  for ti in _R(2):r0=((Rb>>11)+HN[ti])&Z2;r1=(r0+1)&Z2;hc_.append(((r0^r1)&0x7FF80)==0);rk_.append([0 if(not((r0>>j)&1)and not((r1>>j)&1))else(1 if(((r0>>j)&1)and((r1>>j)&1))else(2 if((r1>>j)&1)else 3))for j in _R(19)])
  sh_=rk_[0][7:]==rk_[1][7:];C[11]+=1;br();sv_=[None,None];ou_=[[0,0],[0,0]]
  for ti in _R(2):
   rk=rk_[ti];hc=hc_[ti];br()
   for u14 in _R(2):
    if ti==1 and sh_:c18,c19,c20,c21,c22,y15,y16,y17,o2,u9,u0,u1=sv_[u14]
    else:
     c18=xu(P18,rk[7],hc,cs_)
     if u14:c18^=Q
     c19=mu(y18,rk[7],c18,hc,cs_);c20=mu(y19,rk[8],c19,hc,cs_);c21=mu(y20,rk[9],c20,hc,cs_);c22=mu(y21,rk[10],c21,hc,cs_);u9=xu(c19,rk[8],hc,cs_);u0=xu(c20,rk[9],hc,cs_);u1=xu(c21,rk[10],hc,cs_);h2=xrp(X(P22,c22),rk[0],rk[11],cs_,hc)^Q;y15=X(j5,u9);y16=X(j6,u0);y17=X(j7,u1);o2=N(vl2,h2)
     if ti==0:sv_[u14]=(c18,c19,c20,c21,c22,y15,y16,y17,o2,u9,u0,u1)
    f5=-1;br()
    if u14==0 and rk[3]==0:f5=0;c15=0
    else:
     br()
     if u14==1 and rk[3]==1:f5=1;c15=Q
     else:
      c14=xr(X(P14,u1),rk[3],cs_)
      if u14:c14^=Q
      br()
      if u14==0:
       if rk[3]==1:c15=c14
       else:br();c15=N(c14,cs_ if rk[3]==2 else(cs_^Q))
      else:
       if rk[3]==0:c15=c14
       else:br();c15=O(c14,cs_ if rk[3]==2 else(cs_^Q))
    f6=-1;br()
    if f5>=0 and rk[4]<=1:
     br()
     if f5==0:
      if rk[4]==0:c16=0;f6=0
      else:c16=y15
     else:
      if rk[4]==1:c16=Q;f6=1
      else:c16=y15
    else:c16=mr(y15,rk[4],c15,cs_)
    br()
    if f6>=0 and rk[5]<=1:br();c17=(y16 if rk[5]else 0)if f6==0 else(Q if rk[5]else y16)
    else:c17=mr(y16,rk[5],c16,cs_)
    c8c=mr(y17,rk[6],c17,cs_);ok=N(o2,X(c8c,c18)^Q);k5=(f5^rk[4])if(f5>=0 and rk[4]<=1)else -1;br()
    if k5>=0:br();u5=0;g5=(u9^Q)if k5 else u9
    else:u5=xr(c15,rk[4],cs_);g5=X(u5,u9)
    u6=xr(c16,rk[5],cs_);u7=xr(c17,rk[6],cs_);g6=X(u6,u0);g7=X(u7,u1);c5i=X(X(q5,g5),u7);c25=xu(c5i,rk[14],hc,cs_)
    if u14:c25^=Q
    y25=(z5^Q)if u14 else z5;c26=mu(y25,rk[14],c25,hc,cs_);h6=xrp(X(X(X(q6,g6),u9),c26),rk[0],rk[15],cs_,hc)
    if u14:h6^=Q
    ok=N(ok,h6^Q);y22=X(v2,g5);y23=X(v3,g6);c23=mu(y22,rk[11],c22,hc,cs_);c24=mu(y23,rk[12],c23,hc,cs_);u3=xu(c23,rk[12],hc,cs_);u4=xu(c24,rk[13],hc,cs_)
    if k5>=0:br();y26=(v6^Q)if k5 else v6
    else:y26=X(v6,u5)
    y27=X(v7,u6);c27=mu(y26,rk[15],c26,hc,cs_)
    if k5>=0:br();d7=(q7^Q)if k5 else q7
    else:d7=X(q7,u5)
    h7i=X(X(X(X(d7,g7),u0),u3),c27);h7=xu(h7i,rk[16],hc,cs_)^Q;ok=N(ok,h7);c28=mu(y27,rk[16],c27,hc,cs_);h8i=X(X(X(X(q8,u6),u1),u4),c28);h8=xu(h8i,rk[17],hc,cs_)
    if u14:h8^=Q
    ok=N(ok,h8^Q);y24=X(v4,g7);c25c=mu(y24,rk[13],c24,hc,cs_);ok=N(ok,X(c25c,c25)^Q);y28=X(v8,u7);c29m=mu(y28,rk[17],c28,hc,cs_)
    if k5>=0:br();d9=(q9^Q)if k5 else q9
    else:d9=X(q9,u5)
    c29s=xrp(d9,rk[0],rk[18],cs_,hc)
    if u14:c29s^=Q
    ok=N(ok,X(c29m,c29s)^Q);y11=X(v1,g5);c12m=mr(y11,rk[0],c11,cs_);c12s=xr(X(X(q2,g5),u3),rk[1],cs_);ou_[ti][u14]=N(ok,X(c12m,c12s)^Q)
  return ou_
 def sy(al,wo,Rt,u14):
  C[8]+=2;C[0]+=180;yl=(al+wo)&Z7;sl=yl+(Rt&Z7);S=[(sl>>i)&1 for i in _R(11)];y=[(yl>>i)&1 for i in _R(11)]+[0]*21;R=[(Rt>>i)&1 for i in _R(30)];c=[0]*31;c[11]=(sl>>11)&1;y[14]=u14;y[18]=S[0]^y[3]^y[7];y[19]=S[1]^y[4]^y[8];y[20]=S[2]^y[5]^y[9];y[21]=S[3]^y[6]^y[10];y[25]=S[7]^u14^y[10];c[18]=R[18]^S[0]^S[3]^S[7]^u14^y[3]^y[4]^y[6]^y[7];c[19]=(y[18]&R[18])|((y[18]^R[18])&c[18]);c[20]=(y[19]&R[19])|((y[19]^R[19])&c[19]);c[21]=(y[20]&R[20])|((y[20]^R[20])&c[20]);c[22]=(y[21]&R[21])|((y[21]^R[21])&c[21]);y[15]=R[19]^S[1]^S[4]^S[8]^c[19]^y[4]^y[5]^y[7]^y[8];y[16]=R[20]^S[2]^S[5]^S[9]^c[20]^y[5]^y[6]^y[8]^y[9];y[17]=R[21]^S[10]^S[3]^S[6]^c[21]^y[10]^y[6]^y[7]^y[9];c[14]=R[14]^R[21]^S[10]^S[6]^c[21]^u14^y[0]^y[7]^y[9]
  c[15]=(u14&R[14])|((u14^R[14])&c[14]);c[16]=(y[15]&R[15])|((y[15]^R[15])&c[15]);c[17]=(y[16]&R[16])|((y[16]^R[16])&c[16]);u5=R[15]^c[15];u6=R[16]^c[16];u7=R[17]^c[17];u9=R[19]^c[19];u0=R[20]^c[20];u1=R[21]^c[21];q0=S[0]^S[4]^S[8]^y[1]^y[3];q1=S[1]^S[5]^S[9]^y[2]^y[4];q2=S[10]^S[2]^S[6]^y[3]^y[5];y[26]=u5^q0;y[27]=u6^q1;y[28]=u7^q2;y[22]=y[26]^u9^S[1]^y[4]^y[5]^y[8];y[23]=y[27]^u0^S[2]^y[5]^y[6]^y[9];y[24]=y[28]^u1^S[3]^y[10]^y[6]^y[7];y[11]=y[22]^S[4]^y[7];y[12]=y[23]^S[5]^y[8];y[13]=y[24]^S[6]^y[9];y[29]=R[11]^u5^u9^S[1]^S[8]^c[11]^u14^y[1]^y[4]^y[5]^y[8];c[23]=(y[22]&R[22])|((y[22]^R[22])&c[22]);c[24]=(y[23]&R[23])|((y[23]^R[23])&c[23]);u3=R[23]^c[23];u4=R[24]^c[24];y[30]=y[26]^y[27]^u0^u3^S[2]^y[5]^y[6];y[31]=y[27]^y[28]^u1^u4^S[3]^y[6]^y[7];yf=0
  for i in _R(32):yf|=y[i]<<i
  C[10]+=2;C[15]+=1;C[11]+=1;br();return(yf,1)if(((s0(yf)-yf)&Z0)==Rt)else(0,0)
 C[20]+=15+1;C[19]+=15+1;C[22]+=15+3;ab=False
 for ci in _R(wc_):
  if ab:break
  br();C[15]+=1;C[13]+=1;b0=[ci&Z8,wi&Z8,(wi>>32)&Z8,0x39DC4004,rho[0],rho[1],rho[2],rho[3],(wi>>64)&Z8]+[0]*7;cv=comp39(IV,b0);C[23]+=1;d,i_,o,p,e,j_,k,q=cv;f=(S0(d)+MAJ(d,i_,o))&Z8;eb=(p-f)&Z8;n_=(-f-q-S1(e)-CH(e,j_,k)-K39[0])&Z8;b_=(k+K39[1])&Z8;cw=((G6-W2_-TC-n_)+b_)&Z8;CA1=(b_-cw)&Z8;A_off=(TC-CA1)&Z8;C[10]+=11;C[15]+=13;dc=False
  for blk in _R(8):
   if dc or ab:break
   br();C[8]+=1;C[7]+=1;hi0_c=((A_off>>15)-((0x7FFC0E07|(blk<<15))>>15))&Z3;eh00_c=(hi0_c+(eb>>15))&Z3
   if((hi0_c&0x7F)==0)or(((((eh00_c+1)^eh00_c)|((eh00_c-1)^eh00_c))&0x7C00)!=0):
    if cev(0):ab=True;break
   hm=s1b(cv,blk,cw,eb,A_off)
   for limb in _R(8):
    if dc or ab:break
    w32=(hm>>(limb*32))&Z8;C[11]+=1;br()
    while w32:
     lsb=w32&-w32;bp_=_ctz32(lsb);w32^=lsb;C[14]+=1;C[15]+=1;C[10]+=1
     if cev(1):ab=True;break
     lane=(limb<<5)|bp_;A=0x7FFC0E07|((lane&63)<<3)|(((lane>>6)&3)<<13)|(blk<<15);a0=(A_off-A)&Z8;e0=(a0+eb)&Z8;Fv=(cw+S0(a0)+MAJ(a0,d,i_)+S1(e0)+CH(e0,e,j_)-a0)&Z8;Xv=(Fv+FC)&Z8;C[10]+=11;C[15]+=8;Gm=(Xv-0x8D15B4)&Z8;dm=(Gm>>5)&Z1;hm4=(Gm>>26)&15;C[15]+=1;C[13]+=1;br();h16=0
     if dm>=67:
      w1=dm>>8;pos=dm&255;w2=bw2(dm,hm4);w3=bw3(dm,hm4);C[8]+=4;bm=N(N(ld(B1+w1),ld(B2+w2)),ld(B3+w3));C[4]+=1;br()
      if pos>=67:
       C[1]+=565
       for c in _R(16):
        if(bm>>(pos-CO[c]))&1:h16|=1<<c
      else:
       if cev(2):ab=True;break
       w1p=(w1-1)&0x1FFF;w2p=(w2-1)&Z6;w3p=(w3-1)&Z7;C[8]+=5;bmp=N(N(ld(B1+w1p),ld(B2+w2p)),ld(B3+w3p));C[1]+=376
       for c in _R(16):
        pc=pos-CO[c]
        if((bm>>pc)&1 if pc>=0 else(bmp>>(pc+256))&1):h16|=1<<c
     else:
      if cev(3):ab=True;break
      for c in _R(16):
       Gc=(Xv-CS_[c])&Z8;d6=(Gc>>5)&Z1;h4=(Gc>>26)&15;C[15]+=1;C[8]+=4;bm=N(N(ld(B1+(d6>>8)),ld(B2+bw2(d6,h4))),ld(B3+bw3(d6,h4)));C[1]+=255
       if(bm>>(d6&255))&1:h16|=1<<c
     C[11]+=1;br()
     while h16:
      l2_=h16&-h16;c=_ctz32(l2_);h16^=l2_;C[14]+=1;C[15]+=1;C[10]+=1
      if cev(4):ab=True;break
      Gc=(Xv-CS_[c])&Z8;d6=(Gc>>5)&Z1;hi4=(Gc>>26)&15;G30=Gc&Z0;bk=d6&Z5;t5=ut5(d6,hi4);C[0]+=38;C[15]+=1;C[2]+=2;C[3]+=3;C[4]+=1;C[5]+=1;C[8]+=2;uw=ld(UB+bk);tbc=ld(TB+t5);df_=N(X(uw,tbc),t5m);df_=O(df_,df_>>1);df_=O(df_,df_>>2);df_=O(df_,df_>>4);hms=N(df_^Q,shm);h32=0
      for s in _R(25):
       if(hms>>(5+10*s))&1:h32|=1<<s
      C[11]+=1;br()
      while h32:
       l3_=h32&-h32;sl=_ctz32(l3_);h32^=l3_;C[14]+=1;C[15]+=1;C[10]+=1
       if cev(5):ab=True;break
       C[17]+=1;C[16]+=1;C[9]+=1;C[6]+=1;C[5]+=1;u5=(uw>>(sl*10))&31;u=rec_u5_bp(G30,u5);C[0]+=215;Gu=(s0(u)-u)&Z8;C[10]+=2;C[15]+=1;C[11]+=1;br()
       if(Gu&Z0)!=G30:C[11]+=1;br();continue
       fc=(Xv-Gu)&Z8;hi2=fc>>30;C[15]+=1;C[0]+=1;br()
       if((hi2^(hi2>>1))&1)!=0:C[11]+=1;br();continue
       if cev(6):ab=True;break
       a1=(Fv+a0+u+CA1)&Z8;t10=(a0-S0(d)-MAJ(d,i_,o))&Z8;e0r=(p+t10)&Z8;t11=(a1-S0(a0)-MAJ(a0,d,i_))&Z8;e1r=(o+t11)&Z8;wo=(-S0(a1)-MAJ(a1,a0,d)-j_-S1(e1r)-CH(e1r,e0r,e)-K39[2])&Z8;Rc=(W17-u-wo)&Z8;Rb=(Rc-_st3)&Z0;r2_=((Rb>>11)+HN[0])&Z2;_sc=9 if((r2_&0x78)==0x78 or(r2_&0x7F)==0x77)else(8 if(r2_&7)==7 else 7);C[0]+=21;C[10]+=24;C[15]+=20;C[11]+=3;C[22]+=3;_bs=tbl.cbs[c];_bc=tbl.cbc[c]
       for bi_ in _R(_bc):
        if dc or ab:break
        if cev(_sc):ab=True;break
        bi=_bs+bi_;C[8]+=1;C[7]+=1;br();om=s2b(bi,wo,Rb)
        for ti in _R(2):
         if dc or ab:break
         for u14 in _R(2):
          if dc or ab:break
          mk_=om[ti][u14];C[10]+=7;C[11]+=1;br()
          if mk_==0:continue
          for lm in _R(8):
           if dc or ab:break
           mw=(mk_>>(lm*32))&Z8;C[11]+=1;br()
           while mw:
            l4_=mw&-mw;bp=_ctz32(l4_);mw^=l4_;C[14]+=1;C[15]+=1;C[10]+=1
            if cev(10):ab=True;break
            l2=(lm<<5)|bp;C[8]+=1;aw=ld(AB+bi*16+(l2>>4));C[18]+=1;C[17]+=1;C[12]+=1;C[6]+=1;p16=(aw>>((l2&15)*16))&Z4;al=p16&Z7;kx=p16>>11;Rt=(Rb+((HN[ti]<<11)|tbl.nkv[kx]))&Z0;C[0]+=68;C[15]+=1;yf,oky=sy(al,wo,Rt,u14)
            if not oky:C[11]+=1;br();continue
            if cev(11):ab=True;break
            _kc=((s0(yf)-yf)-Rc)&Z8;K_=(-_kc-_st3)&Z8;h2k=K_>>30;a2=(yf-wo)&Z8;w10=(K_-a2)&Z8;C[15]+=6;C[10]+=4;C[11]+=1;br()
            if not inF10(w10):C[11]+=1;br();continue
            if cev(12):ab=True;break
            mi=ti*96+kx*4+h2k;mw_=ld(AMB+(mi>>4));C[18]+=1;C[17]+=1;C[12]+=1;C[6]+=1;mp=(mw_>>((mi&15)*16))&Z4;na3=mp>>9;awa=A3B+(mp&511);w0_=ld(awa);w1_=ld(awa+1)if na3>8 else 0;C[8]+=4;br()
            if na3>8:C[8]+=1
            for ai in _R(na3):
             br();a3=((w0_ if ai<8 else w1_)>>((ai&7)*32))&Z8;E11=(a3+KC1)&Z8;t16=(KCA-MAJ(TA[1],TA[0],a3))&Z8;E10=(a2+t16)&Z8;C[15]+=4;C[10]+=11;C[11]+=2;C[22]+=2
             if((E10^E11)&(1<<30))!=0 or((MAJ(TA[0],a3,a2)-CH(TE[0],E11,E10))&Z8)!=fc:continue
             if cev(13):ab=True;break
             E9=(a1+(TA[1]-S0(TA[0])-MAJ(TA[0],a3,a2)))&Z8;E8=(a0+(TA[0]-S0(a3)-MAJ(a3,a2,a1)))&Z8;w8=((TE[0]-TA[0])-E8-S1(E11)-CH(E11,E10,E9)-K39[8])&Z8;C[15]+=13;C[10]+=19;C[11]+=1;br()
             if not inF8(w8):continue
             if cev(14):ab=True;break
             C[15]+=420;C[10]+=596;C[11]+=35;C[0]+=14;C[22]+=28;C[23]+=2;tr_,M0=vgpf(cv,a0,a1,a2,a3)
             if tr_==1:m.gt1+=1
             elif tr_==2:m.gt2+=1
             else:m.vf+=1
             if tr_ and comp39(cv,M0)==comp39(cv,[(M0[z]+KD[z])&Z8 for z in _R(16)]):m.cf=1
             dc=True;break
            if dc or ab:break
            C[11]+=1;br()
       if dc or ab:break
       C[11]+=1;br()
      if dc or ab:break
      C[11]+=1;br()
     if dc or ab:break
     C[11]+=1;br()
  if not ab:
   br()
   if not m.ok:m.ca+=1;ab=True
 C[20]+=15;return m
CSPC=((1<<30,0x3010000,1<<30,1<<30,0),(1<<30,0x3010000,3<<30,0,0),(3<<30,0x3010000,1<<30,1<<30,0),(1<<30,0x7010000,1<<30,1<<30,0),(3<<30,0x3010000,3<<30,0,0),(3<<30,0x7010000,1<<30,1<<30,0),(1<<30,0x7010000,3<<30,0,0))
def _rlv(n1=52,n2=68,wf_=0):
 raw=_ld(_b85(L_B85));t1,t2,fl_=[],[],[]
 for idx in _R(120):
  tr_=1 if idx<52 else 2
  if(tr_==1 and len(t1)>=n1)or(tr_==2 and len(t2)>=n2):continue
  wc,a0,a1,a2,a3=_up("<H4I",bytes(raw[o*120+idx]for o in _R(18)));wid=wc//24576;ci=wc-wid*24576;rho=drw(wid);b0=[ci,wid,0,0x39DC4004,rho[0],rho[1],rho[2],rho[3]]+[0]*8;cv=comp39(IV,b0);got,m0=vgpf(cv,a0,a1,a2,a3);assert got==tr_;(t1 if tr_==1 else t2).append((m0[8],m0[9],m0[10],m0[11]))
  if wf_:fl_.append((tr_,b0,m0,[(m0[z]+KD[z])&Z8 for z in _R(16)]))
 return t1,t2,fl_
def _am(D,ecd):
 c=ecd^D
 if c&1:return None
 m=v=0
 for b in _R(31):
  db=(D>>b)&1;cb=(c>>b)&1;cn=(c>>(b+1))&1
  if db==cb:
   if cn!=db:return None
  else:
   m|=1<<b
   if cn:v|=1<<b
 return m,v
def _s7c(seed_str,_np,ms_,_b8,_l1,_l2,t1_u,t2_u):
 M_=Z8;K_=K39;s0_=s0;s1_=s1;S0_=S0;S1_=S1;mx=[(MP[i]-KD[i])&M_ for i in _R(16)];ba,be=_run16(CP,mx);ca,ce=_run16(CP,MP);ba+=[0]*4;be+=[0]*4;ca+=[0]*4;ce+=[0]*4;M8=0xCC19E60C;M9=0xF9983C0F;p8=[];p9=[];s=0
 while True:
  if((s0_((s+D8)&M_)-s0_(s))&M_)==T8:p8.append(s)
  s=(s-M8)&M8
  if s==0:break
 s=0
 while True:
  if((s0_((s+D9)&M_)-s0_(s))&M_)==T9:p9.append(s)
  s=(s-M9)&M9
  if s==0:break
 lp8=len(p8);lp9=len(p9);m8c=(~M8)&M_;m9c=(~M9)&M_
 def wd(st,u):w,W=st[4],st[5];return((s1_(W[u-2])-s1_(w[u-2]))+(W[u-7]-w[u-7])+KD[u-16]+(s0_(W[u-15])-s0_(w[u-15])))&M_
 def r0(st,i,a,e,A,E,d):sa,se,sA,sE=st[0],st[1],st[2],st[3];x=(sa[i-4]+se[i-4]+S1_(e)+CH(e,se[i-2],se[i-3]))&M_;p=(-sa[i-4]+S0_(a)+MAJ(a,sa[i-2],sa[i-3]))&M_;y=(sA[i-4]+sE[i-4]+S1_(E)+CH(E,sE[i-2],sE[i-3]))&M_;r=(-sA[i-4]+S0_(A)+MAJ(A,sA[i-2],sA[i-3]))&M_;return p,x,(y-x+d)&M_,r
 def c2(st,t):i=t+4;dd=wd(st,t);p,x,c,r=r0(st,i,st[0][i-1],st[1][i-1],st[2][i-1],st[3][i-1],dd);return p,(x+K_[t])&M_,c,(c+r-p)&M_,dd,r
 def s2(st,t,x):p,rx,c,_,dd,r=c2(st,t);i=t+4;st[1][i]=x;w=(x-rx)&M_;st[4][t]=w;st[0][i]=(x+p)&M_;E=(x+c)&M_;st[3][i]=E;st[5][t]=(w+dd)&M_;st[2][i]=(E+r)&M_
 def dk(cm,cv,cd,D):
  res=_am(D,cd)
  if res is None:return False
  return((res[1]^cv)&res[0]&cm)==0
 def _vc(st,w8,w9,w10,w11):
  x=_L(st[4]);x[8]=w8;x[9]=w9;x[10]=w10;x[11]=w11
  for t in _R(23,15,-1):x[t-16]=(x[t]-s1_(x[t-2])-x[t-7]-s0_(x[t-15]))&M_
  A=[0]*20;E=[0]*20
  for j in _R(16,20):A[j]=st[0][j];E[j]=st[1][j]
  for r in _R(15,-1,-1):t=(A[r+4]-S0_(A[r+3])-MAJ(A[r+3],A[r+2],A[r+1]))&M_;A[r]=(E[r+4]-t)&M_;E[r]=(t-S1_(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K_[r]-x[r])&M_
  cv=[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]];return comp39(cv,x[:16])==comp39(cv,[(x[i]+KD[i])&M_ for i in _R(16)])
 bs_=[_L(ba)+[0]*4,_L(be)+[0]*4,_L(ca)+[0]*4,_L(ce)+[0]*4,_L(mx)+[0]*8,[(mx[i]+KD[i])&M_ for i in _R(16)]+[0]*8];s2(bs_,16,0x9776869E);s2(bs_,17,0x771ADF7E);sp_=(256,1536,1536,32,128,8);ou_={f"mode{m}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m in ms_};K24,K25,K26=K_[24],K_[25],K_[26]
 for si,sp in _E(CSPC):
  sg,sn,so,e23m,e23v=sp;O18=sg&0x7FFFFFFF;P18=((0xC0000000^sg)>>1)&O18;O20=sn&0x7FFFFFFF;P20=((0xFCFF0000^sn)>>1)&O20;O22=so&0x7FFFFFFF;P22=((0xC0000000^so)>>1)&O22;CC={18:(O18,P18,sg),19:(0,0,0),20:(0,0,0),21:(0,0,0),22:(0,0,0),23:(0,0,0)};EC={18:(0x80839D01,0x00020000,0),19:(0x00080020,0x00080000,0x00080020),20:(O20,P20,sn),21:(0,0,0),22:(O22,P22,so),23:(e23m,e23v,0)};ca17=(sg==0x40000000);rng=_RR(f"{seed_str}|c{si}");rrb=rng.getrandbits;cr_=[[_L(r)for r in bs_]for _ in _R(_np)];lw_=0.0;dd_=False
  for t in _R(18,24):
   ns=sp_[t-18];pl_=[];ws_=0.0;nx=(t<23);ecm,ecv,ecd=EC[t];ccm,ccv,ccd=CC[t]
   if t==18:
    st=bs_;g,_,dd,z,B,_=c2(st,t);e17=st[1][21];a17=st[0][21];dm,dv=_am(dd,ecd);fm=ecm|(1<<5)|(1<<19)|dm;fv=ecv|(e17&((1<<5)|(1<<19)))|dv;mf=(~fm)&M_;wt=2.0**(-fm.bit_count());pm,pv=_am(z,ccd);am=(1<<16)|(1<<24)|(1<<26)|(1<<10)|((1<<30)if ca17 else 0);av=(a17&((1<<16)|(1<<24)|(1<<26)|((1<<30)if ca17 else 0)))|(((a17>>21)&1)<<10);pcm=ccm|pm|am;pcv=ccv|pv|av;i=t+4;CD=(st[2][i-3]+st[3][i-3]-st[0][i-3]-st[1][i-3]+wd(st,t+1))&M_;CN=(st[0][i-3]-st[2][i-3])&M_;sA1,sA2,sa1,sa2=st[2][i-1],st[2][i-2],st[0][i-1],st[0][i-2];sE1,sE2,se1,se2=st[3][i-1],st[3][i-2],st[1][i-1],st[1][i-2];dd1=wd(st,t+1)
    for _ in _R(_np*ns):
     u=(rrb(32)&mf)|fv;p=(u+g)&M_
     if(p&pcm)!=pcv or(((p>>7)^(p>>19))&1)!=1 or(((p>>9)^(p>>18))&1)!=1:continue
     v=(u+dd)&M_;q=(p+z)&M_;du=(CD+S1_(v)+CH(v,sE1,sE2)-(S1_(u)+CH(u,se1,se2)))&M_
     if((du+S0_(q)+MAJ(q,sA1,sA2)-(S0_(p)+MAJ(p,sa1,sa2))+CN)&M_)!=0:continue
     p1,_,c1,r1=r0(st,t+5,p,u,q,v,dd1)
     if not dk(CC[t+1][0],CC[t+1][1],CC[t+1][2],(c1+r1-p1)&M_)or not dk(EC[t+1][0],EC[t+1][1],EC[t+1][2],c1):continue
     pl_.append((0,u,wt));ws_+=wt
   else:
    for pi,st in _E(cr_):
     g,_,dd,z,B,_=c2(st,t)
     if B or z or(t<22 and((st[5][t-5]-st[4][t-5]+KD[t-14]+s0_(st[5][t-13])-s0_(st[4][t-13]))&M_)):continue
     em=_am(dd,ecd)
     if em is None:continue
     dm,dv=em
     if((dv^ecv)&dm&ecm)!=0:continue
     fm=ecm|dm;fv=ecv|dv;mf=(~fm)&M_;wt=2.0**(-fm.bit_count());i=t+4;dd1=wd(st,t+1)if nx else 0
     if nx and dd1:continue
     CD=(st[2][i-3]+st[3][i-3]-st[0][i-3]-st[1][i-3])&M_ if nx else 0;CN=(st[0][i-3]-st[2][i-3])&M_ if nx else 0;sA1,sA2,sa1,sa2=st[2][i-1],st[2][i-2],st[0][i-1],st[0][i-2];sE1,sE2,se1,se2=st[3][i-1],st[3][i-2],st[1][i-1],st[1][i-2];sa_=(sA1==sa1 and sA2==sa2);c1c,c1v,c1d=CC[t+1]if nx else(0,0,0);e1c,e1v,e1d=EC[t+1]if nx else(0,0,0);mE=sE1^sE2;me=se1^se2;mA=sA1&sA2;xA=sA1^sA2;ma=sa1&sa2;xa=sa1^sa2
     for _ in _R(ns):
      u=(rrb(32)&mf)|fv
      if nx:
       v=(u+dd)&M_;du=(CD+(((v>>6)^(v<<26)^(v>>11)^(v<<21)^(v>>25)^(v<<7))&M_)+(sE2^(v&mE))-(((u>>6)^(u<<26)^(u>>11)^(u<<21)^(u>>25)^(u<<7))&M_)-(se2^(u&me)))&M_
       if sa_:
        if(du+CN)&M_:continue
        p=(u+g)&M_
       else:
        p=(u+g)&M_
        if(du+(mA|(p&xA))-(ma|(p&xa))+CN)&M_:continue
       p1,_,c1,r1=r0(st,t+5,p,u,p,v,0)
       if not dk(c1c,c1v,c1d,(c1+r1-p1)&M_)or not dk(e1c,e1v,e1d,c1):continue
      pl_.append((pi,u,wt));ws_+=wt
   if not pl_:dd_=True;break
   lw_+=math.log2(ws_/(_np*ns));nx_=[]
   if nx:
    step=ws_/_np;u0=rng.random()*step;cum=0.0;j=0
    for k in _R(_np):
     tgt=u0+k*step
     while cum+pl_[j][2]<tgt and j+1<len(pl_):cum+=pl_[j][2];j+=1
     pi,u,_=pl_[j];ns_=[_L(r)for r in cr_[pi]];s2(ns_,t,u);nx_.append(ns_)
   else:
    for pi,u,_ in pl_:ns_=[_L(r)for r in cr_[pi]];s2(ns_,t,u);nx_.append(ns_)
   cr_=nx_
  if dd_:continue
  for mode in ms_:
   mrng=_RR(f"{seed_str}|c{si}|m{mode}");mrb=mrng.getrandbits;mrr=mrng.randrange;rec=ou_[f"mode{mode}"];rec["alive"]+=1;ht_=0;mt=len(_l1)if mode==1 else(len(_l2)if mode==5 else(32 if mode<4 else 48));nc=len(cr_)
   for pi in _R(nc):
    st=cr_[pi];st4,st5=st[4],st[5];sa0,sb0,sc0,sd0=st[0][27],st[0][26],st[0][25],st[0][24];se0,sf0,sg0,sh0=st[1][27],st[1][26],st[1][25],st[1][24];sa1,sb1,sc1,sd1=st[2][27],st[2][26],st[2][25],st[2][24];se1,sf1,sg1,sh1=st[3][27],st[3][26],st[3][25],st[3][24];k40=(s1_(st4[22])+st4[17])&M_;k41=(s1_(st5[22])+st5[17])&M_;k50=(s1_(st4[23])+st4[18])&M_;k51=(s1_(st5[23])+st5[18])&M_;n90,n91=st4[19],st5[19];z40=(sh0+S1_(se0)+CH(se0,sf0,sg0)+K24)&M_;z41=(sh1+S1_(se1)+CH(se1,sf1,sg1)+K24)&M_;q40=(S0_(sa0)+MAJ(sa0,sb0,sc0))&M_;q41=(S0_(sa1)+MAJ(sa1,sb1,sc1))&M_
    if((z41+k41+q41+T9+D8-z40-k40-q40)&M_)!=0:continue
    for tr_i in _R(mt):
     if mode==1:w8,w9,w10,w11=_l1[tr_i]
     elif mode==5:w8,w9,w10,w11=_l2[tr_i]
     else:
      w8=p8[mrr(lp8)]|(mrb(32)&m8c)
      if mode==3:w10,w11=mx[10],mx[11]
      elif mode<4:w10,w11=t1_u[mrr(len(t1_u))]
      else:w10,w11=t2_u[mrr(len(t2_u))]
      if mode in(2,6):
       ai=mrb(11);A=0x7FFC0E07|((ai&63)<<3)|((ai>>6)<<13);B,_,fB,_=_b8;m19=mrb(19)
       for bi in _R(19):
        if(m19>>bi)&1:B^=fB[bi]
       w9=(A-B)&M_
      else:w9=p9[mrr(lp9)]|(mrb(32)&m9c)
     w8_1=(w8+D8)&M_;w9_1=(w9+D9)&M_;x40=(k40+s0_(w9)+w8)&M_;x41=(k41+s0_(w9_1)+w8_1)&M_;z0=(z40+x40)&M_;z1=(z41+x41)&M_;a40=(z0+q40)&M_;a41=(z1+q41)&M_
     if a40!=a41:continue
     e40=(sd0+z0)&M_;e41=(sd1+z1)&M_;w10_1=(w10+D10)&M_;x50=(k50+s0_(w10)+w9)&M_;x51=(k51+s0_(w10_1)+w9_1)&M_;z0=(sg0+S1_(e40)+CH(e40,se0,sf0)+K25+x50)&M_;z1=(sg1+S1_(e41)+CH(e41,se1,sf1)+K25+x51)&M_;a50=(z0+S0_(a40)+MAJ(a40,sa0,sb0))&M_;a51=(z1+S0_(a41)+MAJ(a41,sa1,sb1))&M_
     if a50!=a51:continue
     e50=(sc0+z0)&M_;e51=(sc1+z1)&M_;w11_1=(w11+D11)&M_;x60=(s1_(x40)+n90+s0_(w11)+w10)&M_;x61=(s1_(x41)+n91+s0_(w11_1)+w10_1)&M_;z0=(sf0+S1_(e50)+CH(e50,e40,se0)+K26+x60)&M_;z1=(sf1+S1_(e51)+CH(e51,e41,se1)+K26+x61)&M_
     if z0!=z1:continue
     jw=st4+[x40,x50,x60]+[0]*12;lw=st5+[x41,x51,x61]+[0]*12;jw[8],jw[9],jw[10],jw[11]=w8,w9,w10,w11;lw[8],lw[9],lw[10],lw[11]=w8_1,w9_1,w10_1,w11_1;a0,b0,c0,d0,e0,f0,g0,h0=(z0+S0_(a50)+MAJ(a50,a40,sa0))&M_,a50,a40,sa0,(sb0+z0)&M_,e50,e40,se0;a1,b1,c1,d1,e1,f1,g1,h1=a0,b0,c0,d0,e0,f0,g0,h0
     for tt in _R(27,39):w0=(s1_(jw[tt-2])+jw[tt-7]+s0_(jw[tt-15])+jw[tt-16])&M_;w1=(s1_(lw[tt-2])+lw[tt-7]+s0_(lw[tt-15])+lw[tt-16])&M_;jw[tt]=w0;lw[tt]=w1;kt=K_[tt];zz0=(h0+S1_(e0)+CH(e0,f0,g0)+kt+w0)&M_;qq0=(S0_(a0)+MAJ(a0,b0,c0))&M_;h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+zz0)&M_,c0,b0,a0,(zz0+qq0)&M_;zz1=(h1+S1_(e1)+CH(e1,f1,g1)+kt+w1)&M_;qq1=(S0_(a1)+MAJ(a1,b1,c1))&M_;h1,g1,f1,e1,d1,c1,b1,a1=g1,f1,e1,(d1+zz1)&M_,c1,b1,a1,(zz1+qq1)&M_
     if((a0^a1)|(b0^b1)|(c0^c1)|(d0^d1)|(e0^e1)|(f0^f1)|(g0^g1)|(h0^h1))==0:
      ht_+=1
      if not _vc(st,w8,w9,w10,w11):rec["vf"]+=1
   rec["hits"]+=ht_;rec["p"]+=(ht_/(nc*mt))*(2.0**lw_)
 return ou_
EVL=(1<<14,1<<22,1<<20,1<<12,1<<21,1<<22,1<<19,1<<19,1<<17,1<<16,1<<21,1<<19,1<<16,1<<14,1<<10)
HCP0=1<<75;ACP0=1<<78;ACP0B=1<<50;ACP13=1<<37;HCP4=55000000;ACP4=10000000000000;ACPS=1000000;ACPO=1024
_MA=(0x7FC3F1FF,0x7BCBDD1B,0x7DCF95FB,0xFFFFEFFF);_VA=(0x5801B0DB,0x3B4A1D13,0x3D4F1453,0x269F8F4F)
_ME=(0x44C20000,0x3A3C9B08,0x10000100,0x3ABCDF0A);_VE=(0x04420000,0x283C9908,0x10000100,0x1280CC02)
_TD=(19<<22,692683787,0x40040020,268828960,0x44C20000,708614920,0,1<<28,83951616,0,256,0x80829C01)
_T21_C=(1<<30,1<<30,Z8,1<<30,0,0,Z8,0,0,0,Z8,0,0,0,Z8,0,0,0,Z8,0,0,0,Z8,0)
_TE=(0x80839D01,131072,Z8,0,524320,524288,Z8,524320,50397184,50397184,Z8,50397184,0,0,Z8,0,1<<30,1<<30,Z8,1<<30,1<<30,0,Z8,0)
def _rd(mem,wa):return mem[wa if 0<=wa<32224 else 0]
def _wr(mem,wa,val):
 if 0<=wa<32224:mem[wa]=val&Z9
def _r(m,b,i,s,k):return(_rd(m,b+(i>>(8-s)))>>((i&((1<<(8-s))-1))<<s))&k
def _w(m,b,i,v,s,k):wa=b+(i>>(8-s));sh=(i&((1<<(8-s))-1))<<s;_wr(m,wa,(_rd(m,wa)&~(k<<sh))|((v&k)<<sh))
def _r3(m,b,i):return _r(m,b,i,5,Z8)
def _w3(m,b,i,v):_w(m,b,i,v,5,Z8)
def _r6(m,b,i):return _r(m,b,i,6,(1<<64)-1)
def _w6(m,b,i,v):_w(m,b,i,v,6,(1<<64)-1)
def _r8(m,b,i):return _r(m,b,i,7,(1<<128)-1)
def _w8(m,b,i,v):_w(m,b,i,v,7,(1<<128)-1)
def _comp39_sram(mem,cw_,mw_,ww_,ow_):
 for i in _R(16):_w3(mem,ww_,i,_r3(mem,mw_,i))
 for i in _R(16,39):_w3(mem,ww_,i,(_r3(mem,ww_,i-16)+s0(_r3(mem,ww_,i-15))+_r3(mem,ww_,i-7)+s1(_r3(mem,ww_,i-2)))&Z8)
 a=_r3(mem,cw_,0);b=_r3(mem,cw_,1);c=_r3(mem,cw_,2);d=_r3(mem,cw_,3);e=_r3(mem,cw_,4);f=_r3(mem,cw_,5);g=_r3(mem,cw_,6);h=_r3(mem,cw_,7)
 for r in _R(39):t1=(h+S1(e)+CH(e,f,g)+K39[r]+_r3(mem,ww_,r))&Z8;t2=(S0(a)+MAJ(a,b,c))&Z8;h=g;g=f;f=e;e=(d+t1)&Z8;d=c;c=b;b=a;a=(t1+t2)&Z8
 _wr(mem,ow_,((a+_r3(mem,cw_,0))&Z8)|(((b+_r3(mem,cw_,1))&Z8)<<32)|(((c+_r3(mem,cw_,2))&Z8)<<64)|(((d+_r3(mem,cw_,3))&Z8)<<96)|(((e+_r3(mem,cw_,4))&Z8)<<128)|(((f+_r3(mem,cw_,5))&Z8)<<160)|(((g+_r3(mem,cw_,6))&Z8)<<192)|(((h+_r3(mem,cw_,7))&Z8)<<224))
def _bwd_sram(mem,bab,beb,w_b,A_b,E_b,eo_,ko_):
 for i in _R(4):_w3(mem,A_b,eo_+i,_r3(mem,bab,i));_w3(mem,E_b,eo_+i,_r3(mem,beb,i))
 r=eo_+3
 while r>=4:q=_r3(mem,A_b,r-1);x=(_r3(mem,E_b,r)-_r3(mem,A_b,r)+S0(q)+MAJ(q,_r3(mem,A_b,r-2),_r3(mem,A_b,r-3)))&Z8;_w3(mem,A_b,r-4,x);y=_r3(mem,E_b,r-1);_w3(mem,E_b,r-4,(_r3(mem,E_b,r)-x-S1(y)-CH(y,_r3(mem,E_b,r-2),_r3(mem,E_b,r-3))-K39[r-4+ko_]-_r3(mem,w_b,r-4))&Z8);r-=1
def _fwd1_sram(mem,A_b,E_b,w_b,r,ko_):q=_r3(mem,E_b,r+3);p=_r3(mem,A_b,r+3);t1=(_r3(mem,E_b,r)+S1(q)+CH(q,_r3(mem,E_b,r+2),_r3(mem,E_b,r+1))+K39[r+ko_]+_r3(mem,w_b,r+ko_))&Z8;_w3(mem,E_b,r+4,(_r3(mem,A_b,r)+t1)&Z8);_w3(mem,A_b,r+4,(t1+S0(p)+MAJ(p,_r3(mem,A_b,r+2),_r3(mem,A_b,r+1)))&Z8)
def _fixe_sram(mem,A_b,E_b,w_b,r,ko_,v):q=_r3(mem,E_b,r+3);t=(_r3(mem,A_b,r)+_r3(mem,E_b,r)+S1(q)+CH(q,_r3(mem,E_b,r+2),_r3(mem,E_b,r+1))+K39[r+ko_])&Z8;_w3(mem,w_b,r+ko_,(v-t)&Z8)
def stage0a_sram(mem,oc,jl=1<<40,kl=1<<65,hc=HCP0,ac=ACP0,sk=0):
 hn=0;aux=0;o1a=1 if sk else 0;f=0
 while f<jl and not o1a:
  if aux+4096>ac:return 0,hn,aux
  x=oc.getrandbits(256);y=oc.getrandbits(256)
  for i in _R(4):sh=i<<5;u=(((x>>sh)&Z8)&(~_MA[i]&Z8))|_VA[i];v=(((x>>(sh+128))&Z8)&(~_ME[i]&Z8))|_VE[i];w=(y>>sh)&Z8;_w3(mem,0,i,u);_w3(mem,4,i,u^_TD[i]);_w3(mem,2,i,v);_w3(mem,6,i,v^_TD[4+i]);_w3(mem,8,12+i,w);_w3(mem,11,12+i,(w+KD[12+i])&Z8)
  for j in _R(2):v_p=0x9776869E if j==0 else 0x771ADF7E;_fixe_sram(mem,0,2,8,j,16,v_p);_w3(mem,11,16+j,(_r3(mem,8,16+j)+(D9 if j==0 else D10))&Z8);_fwd1_sram(mem,0,2,8,j,16);_fwd1_sram(mem,4,6,11,j,16)
  aux+=4096
  if(_r3(mem,0,4)^_r3(mem,4,4))==_TD[8]and(_r3(mem,0,5)^_r3(mem,4,5))==_TD[9]and(_r3(mem,2,4)^_r3(mem,6,4))==_TD[10]and(_r3(mem,2,5)^_r3(mem,6,5))==_TD[11]:o1a=1;break
  f+=1
 if not o1a:return 0,hn,aux
 for i in _R(4):
  while True:
   if aux+128>ac:return 0,hn,aux
   w=oc.getrandbits(32);aux+=128
   if(inF8(w)if i==0 else inF9(w)if i==1 else inF10(w)if i==2 else f11t(w)==1):_w3(mem,8,8+i,w);break
 f=0
 while f<kl:
  if aux+16384>ac or hn+2>hc:return 0,hn,aux
  x=oc.getrandbits(256);ok=1
  for j in _R(6):
   k=2+j;o=j<<2;q=k+4;v=((x>>(j<<5))&(~_TE[o]&Z8))|_TE[o+1];_fixe_sram(mem,0,2,8,k,16,v&Z8);_w3(mem,11,18+j,_r3(mem,8,18+j));_fwd1_sram(mem,0,2,8,k,16);_fwd1_sram(mem,4,6,11,k,16);ax=_r3(mem,0,q);ay=_r3(mem,4,q);ex=_r3(mem,2,q);ey=_r3(mem,6,q)
   if(ax&_T21_C[o])!=_T21_C[o+1]or((ax^ay)&_T21_C[o+2])!=_T21_C[o+3]or(ex&_TE[o])!=_TE[o+1]or((ex^ey)&_TE[o+2])!=_TE[o+3]:ok=0
  aux+=8192
  if ok:
   t=23
   while t>=16:_w3(mem,8,t-16,(_r3(mem,8,t)-s1(_r3(mem,8,t-2))-_r3(mem,8,t-7)-s0(_r3(mem,8,t-15)))&Z8);t-=1
   _bwd_sram(mem,0,2,8,14,17,16,0)
   for i in _R(4):_w3(mem,SB,i,_r3(mem,14,3-i));_w3(mem,SB,4+i,_r3(mem,17,3-i))
   for i in _R(16):mj=_r3(mem,8,i);_w3(mem,SB+1,i,mj);_w3(mem,SB+3,i,(mj+KD[i])&Z8)
   _comp39_sram(mem,SB,SB+1,SB+5,SB+10);_comp39_sram(mem,SB,SB+3,SB+5,SB+11);hn+=2;aux+=8192
   if _rd(mem,SB+10)==_rd(mem,SB+11):return 1,hn,aux
  f+=1
 return 0,hn,aux
def stage0b_sram(mem,oc,nt=2,ne=4096,ac=ACP0B):
 aux=256;bw=0;be=0;br2=0;d=0
 while d<nt:
  if aux+16384>ac:return be,br2,bw,aux
  r0=0 if d==0 else oc.getrandbits(128)
  for j in _R(4):v=_r3(mem,8,12+j)if d==0 else((r0>>(j<<5))&Z8);_w3(mem,9,j,v);_w3(mem,10,j,(v+KD[12+j])&Z8)
  _bwd_sram(mem,0,2,9,11,13,4,12);_bwd_sram(mem,4,6,10,15,17,4,12);l=_r3(mem,13,0);t=_r3(mem,13,1);e2=_r3(mem,13,2);e3=_r3(mem,13,3);f0=_r3(mem,17,0);J=_r3(mem,17,1);f2=_r3(mem,17,2);aux+=4096
  if((l>>30)&1)==0 and f0==(l^KD[8])and J==((t-S1(l)+S1(f0)+KD[9])&Z8):
   n=(t^J)&Z8;pc=0
   for k_ in _R(32):pc+=(n>>k_)&1
   if pc==8:
    tc=((f2-e2)-(S1(J)-S1(t))-KD[10])&Z8;fo=0;u=0;eb=0
    while True:
     if((CH(J,f0,u)-CH(t,l,u))&Z8)==tc:eb=u;fo=1;break
     u=(u-n)&n
     if u==0:break
    aux+=8192
    if fo:
     for j in _R(3,-1,-1):_w3(mem,11,j+4,_r3(mem,11,j))
     for j in _R(3,-1,-1):q=_r3(mem,11,j+3);_w3(mem,11,j,(_r3(mem,13,j)-_r3(mem,11,j+4)+S0(q)+MAJ(q,_r3(mem,11,j+2),_r3(mem,11,j+1)))&Z8)
     a0=_r3(mem,11,0);a1=_r3(mem,11,1);a2=_r3(mem,11,2);a3=_r3(mem,11,3);c1=(a3-S0(a2)-MAJ(a2,a1,a0))&Z8;wc=(e3-a3-c1-S1(e2)-CH(e2,t,l)-K39[11])&Z8;K_=n^Z8;st=(0x9E3779B9&K_)|(K_&(-K_));wc2=0;fv=0;i=0
     while i<ne:
      if aux+256>ac:return be,br2,bw,aux
      x=((fv|eb)-c1)&Z8
      if f11t((wc-x)&Z8):wc2+=1
      fv=((fv|n)+st)&K_;aux+=256;i+=1
     if wc2>bw:
      bw=wc2;be=eb;br2=n
      for j in _R(4):_w3(mem,SB,j,_r3(mem,9,j));_w3(mem,SB,4+j,_r3(mem,11,j));_w3(mem,SB+1,j,_r3(mem,13,j))
  d+=1
 return be,br2,bw,aux
def startup_sram(mem,src,nw=448,ac=ACPS):
 aux=0;wa=0
 while wa<nw:
  if aux+64>ac:break
  da=(AB+wa)if wa<400 else((AMB+12+wa-400)if wa<406 else(SB+(wa&7)));_wr(mem,da,_rd(src,da));wa+=1;aux+=64
 return aux
def stage123_sram(mem,B0,u0,fw_,uw_,p1=1<<19,dk4=1,ps=0,p2=0,ac=ACP13):
 aux=0
 for tg in _R(32):
  if aux+2048>ac:return 0,0,aux
  bc=0
  for ss in _R(25):
   for bb in _R(5):
    if(tg>>bb)&1:bc|=1<<(5+bb+(ss<<3)+(ss<<1))
  _wr(mem,TB+tg,bc);aux+=2048
 pk=0;B=B0;u=u0
 if p1:
  if aux+65536>ac:return 0,0,aux
  for wa in _R(KB):_wr(mem,wa,0)
  aux+=65536
 for m in _R(p1):
  if aux+512>ac:return pk,0,aux
  if m:tz=_ctz32(m&-m);B^=_r3(mem,fw_,tz);u^=_r3(mem,uw_,tz)
  G=(B-u)&Z8;d6=(G>>5)&Z1;hi4=(G>>26)&15;bk=d6&Z5;uw=_rd(mem,UB+bk);sc=0
  while sc<25 and((uw>>(((sc<<3)+(sc<<1))+5))&31)!=0:sc+=1
  if sc<25:
   car=G^u^B;u5=((car>>26)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>30)&1)<<3)|(((u>>31)&1)<<4);tm=(d6>>14)^((hi4<<2)+hi4);t31=(tm>>5)+(tm&31)
   if t31>=31:t31-=31
   _wr(mem,UB+bk,uw|((((t31+1)<<5)|u5)<<((sc<<3)+(sc<<1))));bp=1<<(d6&255);d8=d6>>8;a2=(d8+((hi4<<8)|hi4))&Z6;a3=(d8+((hi4<<7)|hi4))&Z7;_wr(mem,B1+d8,_rd(mem,B1+d8)|bp);_wr(mem,B2+a2,_rd(mem,B2+a2)|bp);_wr(mem,B3+a3,_rd(mem,B3+a3)|bp);pk+=1
  aux+=512
 if dk4:
  if aux+2048>ac:return pk,0,aux
  for wa in _R(KB,AB):_wr(mem,wa,0)
  aux+=2048;qb=KB;ab=AB
  for bi in _R(25):
   for l in _R(256):
    if aux+512>ac:return pk,0,aux
    v=(_rd(mem,ab+(l>>4))>>((l&15)<<4))&Z4
    if v!=Z4:
     al=v&Z7;ki=v>>11;nkv=(-_r6(mem,AMB+12,ki))&Z7;sm=al+nkv;bm=1<<l
     for bb in _R(11):
      if(al>>bb)&1:_wr(mem,qb+bb,_rd(mem,qb+bb)|bm)
      if(sm>>bb)&1:_wr(mem,qb+11+bb,_rd(mem,qb+11+bb)|bm)
     if(sm>>11)&1:_wr(mem,qb+22,_rd(mem,qb+22)|bm)
     fi=0
     for fb in(1,2,3,7,9):
      if(nkv>>fb)&1:_wr(mem,qb+23+fi,_rd(mem,qb+23+fi)|bm)
      fi+=1
     _wr(mem,qb+28,_rd(mem,qb+28)|bm)
    aux+=512
   qb+=29;ab+=16
 af_=0;s1w=s1(TW[3])
 if p2:
  if aux+128>ac:return pk,0,aux
  for mi in _R(12):_wr(mem,AMB+mi,0)
  aux+=128
  for pw in _R(2):
   if pw==1:
    wo=0
    for mi in _R(192):
     if aux+64>ac:return pk,af_,aux
     w_=_rd(mem,AMB+(mi>>4));sh=(mi&15)<<4;cnt=(w_>>(sh+9))&127;_wr(mem,AMB+(mi>>4),(w_&~(Z4<<sh))|(((cnt<<9)|wo)<<sh));wo+=(cnt+7)>>3;aux+=64
    if aux+64>ac:return pk,af_,aux
    for cw in _R(6):_wr(mem,SB+20+cw,0)
    aux+=64
   for mk in _R(ps,ps+p2):
    if aux+1024>ac:return pk,af_,aux
    e11=EB1&R2;fb=0
    for bi in _R(32):
     if not((R2>>bi)&1):
      if(mk>>fb)&1:e11|=1<<bi
      fb+=1
    a3=(e11-KC1)&Z8
    if f11t((KW1-a3)&Z8):
     t16=(KCA-MAJ(TA[1],TA[0],a3))&Z8;kap=(t16-(C17-CH(TE[1],TE[0],e11)))&Z8;K_=(-kap-s1w)&Z8;h2=K_>>30;k3=K_&Z0;h19=k3>>11;k1_=k3&Z7;ti=0 if h19==HK[0]else(1 if h19==HK[1]else 2)
     if ti<2:
      ki=0
      while ki<24 and _r6(mem,AMB+12,ki)!=k1_:ki+=1
      if ki<24:
       mi=((ti<<6)+(ti<<5)+(ki<<2))+h2;sh=(mi&15)<<4;mw_=_rd(mem,AMB+(mi>>4));mp=(mw_>>sh)&Z4
       if pw==0:cnt=(mp>>9)+1;_wr(mem,AMB+(mi>>4),(mw_&~(Z4<<sh))|((cnt<<9)<<sh));af_+=1
       else:wo=mp&511;cw=SB+20+(mi>>5);csh=(mi&31)<<3;v=_rd(mem,cw);j=(v>>csh)&255;_w3(mem,A3B+wo+(j>>3),j&7,a3);_wr(mem,cw,(v&~(255<<csh))|(((j+1)&255)<<csh))
    aux+=1024
 return pk,af_,aux
def stage4_sel_sram(tbl,ns_=2048,wc_=24576,hc=HCP4,ac=ACP4):
 mem=tbl.mem;hn=0;aux=128
 for wa in _R(SB,SB+32):_wr(mem,wa,0)
 w=0
 while w<ns_:
  if hn+wc_+(EVL[14]<<1)+1>hc or aux+5500000000>ac:break
  m=run_window_py(tbl,w,wc_,EVL);hn+=m.c[23]+1
  for k in _R(24):
   if k!=23:aux+=m.c[k]
  for k in _R(15):
   evk=m.ev[k]
   if evk>_r3(mem,SB,k):_w3(mem,SB,k,evk)
   _w6(mem,SB+2,k,_r6(mem,SB+2,k)+evk);aux+=64
  w+=1
 for k in _R(15):mx=_r3(mem,SB,k);sm=_r6(mem,SB+2,k);u=(mx+(mx>>1)+64)if mx<100 else((mx+(mx>>3)+16)if mx<500 else(mx+(mx>>4)+64));num=(sm+(sm>>4)+(u<<5)+2048)if sm<500000 else(sm+(sm>>8)+(u<<5)+2048);gb=(((num<<6)+(num<<4)+(num<<2)+(num<<1))<<49)+u;_w3(mem,SB+6,k,u);_w8(mem,SB+8,k,gb);aux+=64
 return hn,aux
def s13_out_sram(mem,b0,m0,m1,ac=ACPO):
 aux=0;wa=SB+24
 for blk in(b0,m0,b0,m1):
  for hf_ in(0,8):
   if aux+96>ac:return aux
   wd_=0
   for j in _R(8):wd_|=(blk[hf_+j]&Z8)<<(224-(j<<5))
   _wr(mem,wa,wd_);wa+=1;aux+=96
 return aux
def dc4_drive_sram(tbl,oc,nw=0,wc_=24576,ew_=EV_WIN,gb_=GB_E):
 mem=tbl.mem;nw=nw or W_TOTAL
 for k in _R(15):_w8(mem,SB+8,k,0);_w8(mem,SB+16,k,gb_[k]);_w3(mem,SB+6,k,ew_[k])
 w=0;cl_=0;ht=0
 while w<nw:
  ov_=0
  for k in _R(15):
   if _r8(mem,SB+8,k)+_r3(mem,SB+6,k)>_r8(mem,SB+16,k):ov_=1;break
  if ov_:ht=1;break
  rw=oc.getrandbits(128);_wr(mem,SB+30,rw);rho=(rw&Z8,(rw>>32)&Z8,(rw>>64)&Z8,(rw>>96)&Z8);m=run_window_py(tbl,w,wc_,ew_,rho=rho)
  if m.cf:cl_=1;break
  for k in _R(15):_w8(mem,SB+8,k,_r8(mem,SB+8,k)+m.ev[k])
  w+=1
 return cl_,w,ht
C_REF_EV=(74,65016,16990,1,41925,45200,6699,8538,1153,734,41088,10299,696,137,14)
C_REF_OPS=(22509995,33526445,83850,125775,106940,87125,761782,767073,928273,45200,1787754,793291,41784,304604,193229,1629903,45200,86984,41784,16,31,4710704,4025051,1052)
def _cu5(tbl):
 B0,u0,fB,fu=tbl.b8b;W=2048;M=(1<<W)-1;fails=0
 for blk in _R(256):
  g30_b=[0]*25;u5_b=[0]*5;_ue=[0]*32;_bm=blk<<11
  for l in _R(W):
   m=_bm+l;B=B0;u=u0
   for i in _R(19):
    if(m>>i)&1:B^=fB[i];u^=fu[i]
   G=(B-u)&Z8;car=G^u^B;bit=1<<l
   for i in _R(25):
    if(G>>(5+i))&1:g30_b[i]|=bit
   if(car>>26)&1:u5_b[0]|=bit
   if(u>>26)&1:u5_b[1]|=bit
   if(u>>28)&1:u5_b[2]|=bit
   if(u>>30)&1:u5_b[3]|=bit
   if(u>>31)&1:u5_b[4]|=bit
   for i in _R(32):
    if(u>>i)&1:_ue[i]|=bit
  v=g30_b+u5_b+[0]*215
  for k,op,a,na,b,nb in _BPG:va=v[a]^(M if na else 0);vb=v[b]^(M if nb else 0);v[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb))
  for b,e in _E(_BP5_U):
   got=v[e>>1]^(M if(e&1)else 0)
   if got!=_ue[b]:fails+=(got^_ue[b]).bit_count()
 return fails
def _tr(i,o=None,a=None,b=None):return{"trial":i,"message_a_hex":a,"message_b_hex":b}|({"observations":o}if o else{})
def _ral(req):
 tbl=_DT();_ms=[(MP[i]-KD[i])&Z8 for i in _R(16)];sk_=int(comp39(CP,_ms)==comp39(CP,MP));_dj=sum(1 for a in _R(7)for b in _R(a+1,7)if CSPC[a][:3]!=CSPC[b][:3]);nk_=0
 for nk in tbl.nkv:
  nk1,nk2,nk3,nk7,nk9=(nk>>1)&1,(nk>>2)&1,(nk>>3)&1,(nk>>7)&1,(nk>>9)&1;nk5=1^(nk2^nk3);nk4=1^(nk5&nk1);nk10=(1^nk9)&(1^(nk7&nk5));rec=1|(nk1<<1)|(nk2<<2)|(nk3<<3)|(nk4<<4)|(nk5<<5)|(1<<6)|(nk7<<7)|(nk9<<9)|(nk10<<10)
  if rec==nk:nk_+=1
 assert sk_==1 and _dj==21 and tbl.pk_==407627 and tbl.tb==25 and nk_==24;ts_=[]
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   rng=_RR(f"alg|{t['seed']}");_rf=_cu5(tbl);assert _rf==0;_so=0
   for _ in _R(1024):
    bk=rng.randrange(16384);tg=1+rng.randrange(31);uw=tbl.mem[UB+bk];tbc=tbl.mem[TB+tg];df_=(uw^tbc)&tbl.stm;df_|=df_>>1;df_|=df_>>2;df_|=df_>>4;hm=(df_^Z9)&tbl.shm;got=sum((1<<s)for s in _R(25)if(hm>>(5+10*s))&1);exp=sum((1<<s)for s in _R(25)if((uw>>(10*s+5))&31)==tg)
    if got==exp:_so+=1
   assert _so==1024;sb=[0]*32224
   for j in _R(8):_w3(sb,SB,j,CP[j])
   for j in _R(16):_w3(sb,SB+1,j,_ms[j]);_w3(sb,SB+3,j,MP[j])
   _comp39_sram(sb,SB,SB+1,SB+5,SB+10);_comp39_sram(sb,SB,SB+3,SB+5,SB+11);_sr=int(_rd(sb,SB+10)==_rd(sb,SB+11));_,ph_,pa_=stage0a_sram(sb,rng,64,2,HCP0,ACP0,0);ba,be=_run16(CP,_ms);ca,ce=_run16(CP,MP)
   for j in _R(4):_w3(sb,0,j,ba[16+j]);_w3(sb,2,j,be[16+j]);_w3(sb,4,j,ca[16+j]);_w3(sb,6,j,ce[16+j]);_w3(sb,8,12+j,_ms[12+j])
   pe_,pr_,pw_,px_=stage0b_sram(sb,rng,nt=2,ne=2048);po_=int(pr_==R2 and(pe_&R2)==(EB1&R2)and all(_r3(sb,SB,j)==TW[j]and _r3(sb,SB,4+j)==TA[j]and _r3(sb,SB+1,j)==TE[j]for j in _R(4))and pw_>=1);p4h,p4a=stage4_sel_sram(tbl,ns_=1,wc_=8);mr_=run_window_py(tbl,0,8,EVL);p4_=1
   for k in _R(15):
    mx=mr_.ev[k];_ue=(mx+(mx>>1)+64)if mx<100 else((mx+(mx>>3)+16)if mx<500 else(mx+(mx>>4)+64));ne_=(mx+(mx>>4)+(_ue<<5)+2048)if mx<500000 else(mx+(mx>>8)+(_ue<<5)+2048);ge_=((ne_*86)<<49)+_ue
    if _r3(tbl.mem,SB+6,k)!=_ue or _r8(tbl.mem,SB+8,k)!=ge_:p4_=0
   for ki in _R(24):_w6(tbl.mem,AMB+12,ki,tbl.k11[ki])
   stx=startup_sram(sb,tbl.mem,448);B0_,u0_,fB_,fu_=tbl.b8b
   for jj in _R(19):
    vb=fB_[jj];vu=fu_[jj]
    for ii in _R(jj):vb^=fB_[ii];vu^=fu_[ii]
    _w3(sb,SB,jj,vb);_w3(sb,SB+3,jj,vu)
   pp_,p3_,p1a=stage123_sram(sb,B0_,u0_,SB,SB+3,256,1,0xd83d38,64);p1_=int(pp_==256 and p3_>=8 and(sb[A3B]&Z8)==(tbl.mem[A3B]&Z8)and all(sb[TB+t]==tbl.mem[TB+t]for t in _R(32))and all(sb[KB+w_]==tbl.mem[KB+w_]for w_ in _R(725))and p1a<=ACP13 and stx<=ACPS);s1a=s13_out_sram(sb,[0]*16,_ms,_L(MP));assert _sr==1 and pa_>=20480 and po_==1 and p1_==1 and p4_==1 and p4h>=9 and s1a<=ACPO;l3_=0
   for c_ in _R(16):
    vh,ng0=_ev_l3(0,c_);vc,ng1=_ev_l3(1,c_)
    if ng0==38 and(0x8D0000|(vh<<5)|0x14)==CS_[c_]:l3_+=1
    if ng1==21 and(vc&31)==tbl.cbs[c_]and(vc>>5)==tbl.cbc[c_]:l3_+=1
   for k_ in _R(24):
    vn,ng2=_ev_l3(2,k_);n1,n2,n3,n7,n9=vn&1,(vn>>1)&1,(vn>>2)&1,(vn>>3)&1,(vn>>4)&1;n5=1^n2^n3;n4=1^(n5&n1);n10=(1^n9)&(1^(n7&n5))
    if ng2==64 and(1|(n1<<1)|(n2<<2)|(n3<<3)|(n4<<4)|(n5<<5)|(1<<6)|(n7<<7)|(n9<<9)|(n10<<10))==tbl.nkv[k_]:l3_+=1
   assert l3_==56;obs={"sfs_ok":sk_,"sfs_sram":_sr,"disjoint_21":_dj,"packed_utab":tbl.pk_,"mem_bytes":32224*32,"nk5_ok_24":nk_,"lut3_ok_56":l3_,"rec_u5_524k_fails":_rf,"swar_ok_1024":_so,"p0a_e2e_aux":pa_,"p0b_ok":po_,"p13_ok":p1_,"p4_exact_ok":p4_,"s13_aux":s1a}
  ts_.append(_tr(idx,obs))
 return ts_
def _rlp(req):
 _,_,fl_=_rlv(8,8,1);ts_=[]
 for t in req["trials"]:
  idx=t["trial"];ma=mb=None;obs=None
  if idx<len(fl_):tr_,b0,m0,m1=fl_[idx];ma=_pk(">32I",*(b0+m0)).hex();mb=_pk(">32I",*(b0+m1)).hex();obs={"tier":tr_,"f8":int(inF8(m0[8])),"f9":int(inF9(m0[9])),"f10":int(inF10(m0[10])),"f11_tier":f11t(m0[11])};assert obs["f8"]==1 and obs["f9"]==1 and obs["f10"]==1 and obs["f11_tier"]==tr_
  ts_.append(_tr(idx,obs,ma,mb))
 return ts_
def _rpy(req):
 tbl=_DT();ts_=[]
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:m=run_window_py(tbl,10000,1024,EV_WIN);ub=thm41_ub(1024,m.ev);vl_=sum(1 for k in _R(24)if m.c[k]>ub[k]);cd_=sum(abs(m.c[k]-C_REF_OPS[k])for k in _R(24));ed_=sum(abs(m.ev[k]-C_REF_EV[k])for k in _R(15));assert vl_==0 and cd_==0 and ed_==0 and m.vf==0 and m.ca==0 and m.gt1==9 and m.gt2==5;obs={"win_id":10000,"n_cvs":1024,"cdiff_l1":cd_,"ediff_l1":ed_,"thm41_viol":vl_,"verif_fail":m.vf,"good_t1":m.gt1,"good_t2":m.gt2,"gates":m.gates(),"thm41_ub":sum(ub[k]*OP_CAP[k]for k in _R(24))}
  elif idx==1:
   rng=_RR(f"nat|{t['seed']}");g=rng.getrandbits;wid=g(48);rho=(g(32),g(32),g(32),g(32));m=run_window_py(tbl,wid,1024,EV_WIN,rho=rho);ub=thm41_ub(1024,m.ev);v1=sum(1 for k in _R(24)if m.c[k]>ub[k]);assert v1==0 and m.vf==0 and m.ca==0 and m.ok==1 and m.gt1+m.gt2>=1;assert 55000<=m.ev[1]<=76000 and 35000<=m.ev[4]<=50000 and 38000<=m.ev[5]<=55000 and 5000<=m.ev[6]<=8600;tg_=(50,500,200,10,400,500,100,200,50,50,500,200,50,20,5);m2=run_window_py(tbl,wid,32,tg_,rho=rho);ub2=thm41_ub(32,m2.ev);v2=sum(1 for k in _R(24)if m2.c[k]>ub2[k]);co_=int(all(m2.ev[k]<=tg_[k]for k in _R(15)));_,dw1,dh1=dc4_drive_sram(tbl,rng,nw=2,wc_=8,ew_=EV_WIN,gb_=GB_E)
   tb_=tuple(EV_WIN[k]+100 for k in _R(15));_,dw2,dh2=dc4_drive_sram(tbl,rng,nw=4,wc_=16,ew_=EV_WIN,gb_=tb_);go_=int(all(_r8(tbl.mem,SB+8,k)<=tb_[k]for k in _R(15)));assert v2==0 and m2.vf==0 and m2.ca==1 and co_==1 and dw1==2 and dh1==0 and dh2==1 and go_==1;obs={"nat_cvs":1024,"nat_t1":m.gt1,"nat_t2":m.gt2,"nat_band":m.ev[1],"nat_bmh":m.ev[4],"nat_claw":m.ev[6],"nat_viol":v1,"tight_abort":m2.ca,"tight_ok":co_,"drv_wins":dw1,"drv_halt":dh2,"drv_ok":go_}
  ts_.append(_tr(idx,obs))
 return ts_
def _sw1(seed_str):
 rng=_RR(f"w1011|{seed_str}");g=rng.getrandbits;ba=[0]*20;be=[0]*20
 for j in _R(4):ba[8+j]=TA[j];be[12+j]=TE[j]
 for j in _R(4):t1=(be[12+j]-ba[8+j])&Z8;ba[12+j]=(t1+S0(ba[11+j])+MAJ(ba[11+j],ba[10+j],ba[9+j]))&Z8
 t11=(ba[15]-S0(ba[14])-MAJ(ba[14],ba[13],ba[12]))&Z8;bw11=(t11-S1(be[14])-CH(be[14],be[13],be[12])-K39[11])&Z8;t10=(ba[14]-S0(ba[13])-MAJ(ba[13],ba[12],ba[11]))&Z8;t1u,t2u=[],[]
 while len(t1u)<16 or len(t2u)<16:
  e11=(rng.getrandbits(32)&(~R2&Z8))|(EB1&R2);w11=(bw11-e11)&Z8;tr=f11t(w11)
  if(tr==1 and len(t1u)<16)or(tr==2 and len(t2u)<16):
   bw10=(t10-S1(be[13])-CH(be[13],be[12],e11)-K39[10])&Z8
   while True:
    e10=(rng.getrandbits(32)&~(1<<30))|(e11&(1<<30));w10=(bw10-e10)&Z8
    if inF10(w10):(t1u if tr==1 else t2u).append((w10,w11));break
 return t1u,t2u
def _rsm(req):
 eid=req["experiment_id"];ts_=[];b8=_b8b();md=(0,1)if eid.endswith("m01")else((2,3)if eid.endswith("m23")else((4,6)if eid.endswith("m46")else(5,)));lt1,lt2,_=_rlv(52 if 1 in md else 0,68 if 5 in md else 0,0);lo_b,hi_b=(-86.0,-70.0)if md[0]<4 else(-87.0,-71.0);nr_=4 if md==(5,)else(3 if md==(0,1)else 1);np_=44 if nr_==4 else(52 if nr_==3 else 112)
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   sd=f"{eid}|{t['seed']}";t1u,t2u=_sw1(sd);res={f"mode{m_}":{"hits":0,"vf":0,"p":0.0,"alive":0}for m_ in md}
   for ri in _R(nr_):
    rr=_s7c(sd if nr_==1 else f"{sd}|r{ri}",np_,md,b8,lt1,lt2,t1u,t2u)
    for m_ in md:d_=res[f"mode{m_}"];s_=rr[f"mode{m_}"];d_["hits"]+=s_["hits"];d_["vf"]+=s_["vf"];d_["p"]+=s_["p"]/nr_;d_["alive"]=max(d_["alive"],s_["alive"])
   obs={"disjoint_cars":7}
   for m_ in md:r=res[f"mode{m_}"];lt=round(math.log2(r["p"]),5)if r["p"]>0 else -999.0;assert r["vf"]==0 and r["hits"]>=2 and r["alive"]>=4 and lo_b<=lt<=hi_b;obs[f"m{m_}_hits"]=r["hits"];obs[f"m{m_}_alive"]=r["alive"];obs[f"m{m_}_vf"]=r["vf"];obs[f"m{m_}_log2"]=lt
  ts_.append(_tr(idx,obs))
 return ts_
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"]
 if eid.endswith("algebra"):ts_=_ral(req)
 elif eid.endswith("pairs"):ts_=_rlp(req)
 elif eid.endswith("yield"):ts_=_rpy(req)
 else:ts_=_rsm(req)
 print(json.dumps({"schema_version":1,"trials":ts_},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
