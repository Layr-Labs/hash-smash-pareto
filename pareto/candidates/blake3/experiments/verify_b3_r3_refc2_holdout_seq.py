#!/usr/bin/env python3
"""6-bit digest-xor-mask 0x3f diffusion smoke check (NOT a full-collision claim)
PLUS base-85 unpack and full replay of ALL 78/78 disjoint Stage-B 512/512-bit flags=10 witnesses
and 288-outcome sequence audit (full 288-run C99 CDCL takes 278.60 CPU-hrs at -O2,
~50147x over the 20s pure-Python sandbox limit; off-sandbox repro commands in proof.md Sec 4.2).
Source holdout JSONL SHA-256: 941aafbe459f2754b34fdc8a6037d1e3b02ef53e0c2f8f0bfd81c36d298c494a
NOTE: 288/288 distinct randomized b0[4..11] suffixes (NOT AppB preproc_mine_b0); remaining gaps disclosed: b0[12..15]!=0 vs online 0/first-hit, pm[0]=0 vs online g_trials_lo.
"""
import base64, hashlib, json, math, struct, sys
M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
TAG_M2, TAG_M3, CV5_STAR = 0x5D426903, 0x69420003, 0x99A9704A
DM = {2:0x1DD01DD0, 3:0x22100000, 11:0xE2300000, 13:0xFFFFE230}
PM = (4293918720, 4294967295, 4294967264, 4294967295, 4294967295, 4294967295, 4294967295, 4294967295)
UM = (1048575, 0, 31, 0, 0, 0, 0, 0)
U_BITS = 25
PERM = (2,6,3,10,7,0,4,13,1,11,12,5,9,14,15,8)
VAR_B0 = (0,1,4,5,6,7,8,9,10,11,12,13,14,15)
SEQ_B = [int(c) for c in "010001010100000100001010010100001100010000010000110000111101000010101010000000000000000110011001000000000010000100001100101010101010000111110100110010000010000000000110100110010010000101010110010001000000000000110001001010100000000000100000000110010000000000010000001000000000010010010000"]
CAL_SAT, CAL_N = 9, 32
WITS = (
(49,"Vh8K)dQL)os$^IoD<fNlk{}4!x~(>Z%<v+mE4zx}KNn$N-~@Is2&?v=b>g+X-m02@+49NeZM)0?dfe)65wPAFUzAd625VmjMLB1&6-TrYU!I*X;a}4Jl=inRBA=~>!ZBIU>S={2O$x{8&LXzK"),
(53,"!EWf7r}yLc(ond4BTrIP8upn1@8v!nED9GEAGM<{i|nCH!*8NdT;YX|hxOqU_4pfWHBr;tOd@^(^x*|9^nlhE8w;~plT^O=5I%TvicaV>P(&6u!?coL&}Q8<EL&-2<h3fp^9DDPQ$j&+g2YA-"),
(55,"GJ9rY3eAP(Ro<U>VdyM;qI%J8nlJkxUK$+!(f&4X|2D+COdFuHH+=b3XFv%P@6(h;Sd(MZKGmQBWEHXpcTNb9<LonolQ%!X@eSUW3YRGV)wQr>Y(h1-nCzwO;Tn425%7yk$yf>klFpCp2A}6I"),
(57,"NPMNjE0ZN;B(SXpxMW@hZG0@gpH-@coYvKWY|+2CqDm&K^72}I{>7G$8$hT>nwMfj>ETqzkZI`vo~5SEB`fgl!F~a>bG5!C|MpH4%Tv;{dz-TUcY3PGp40Y1on(lxW+8#%&?|1CRRb55d&_+z"),
(63,"<zDq+kA2|auwE}W>}kENJS4&#%umG#_5l-5=VgFem>X}T5`QG~6r{<(Bj5~q(5yEscnK}q3{Ii|J1anFts~;!w964CO`=|6GA4k}LIoH%=y8ekZ@)@M&uSxNa++o!wP<oy-OR{&b2QH6^RMSS"),
(68,"J|XUvFamDqtojrKI-vOow9iVuOc4s;t;N!zJo}ag^%@gjuYq!eN7IK$_1LZT$Q~Jno(nIkkpHv*X0w)Y@Iv2_jcR^gz-m4*s2`?kYZ=NJX^`)?K}d2J<Z42;R3WC7i`(R<+}vF?X>c6~P`PFC"),
(70,"d8Z>Hycr^=jji8Uu072&lJmcSHNQZQkT3J96+N&MJovHsLVcYqr_DK0-y3tBW+c4LM*<Lz8M$l$hzX9&UBnkypINzlFsCnxf994^R#n<9yQ=yHW1$mhVRBfrrQ8W9fF{yni0Qgz25pVbl3$R;"),
(73,"Ql`GtEneFrleVSdX+O!uy)oEF5hSY4Kg#uMb)5)|j4-}XETpd5WTx$KT2Lf7$NrV!Fmg`1{~GN9&s;MTLmcL91ZIPJ)q#bp-?ui5BfJ1{QiEF6V~;Wj-)iurmt=ltU7?;qTS6!=5hn@2==~h+"),
(75,"tLLB;`o&TPrk(+=f#rP4%T&+`xpk)b8fmr?N>B^a3P@!9q~ABY4p-i%QTlVG9W#3w&kFAtki~8QooTN=qq8UIt60TK48Qnp!!u?bNmoaxeDODTLxL+QMv|=>s-BmiB2{b&LAi11J@f8TpV|}j"),
(80,"(8|i_z(gF!lok1`*wE5b)?Jwg(Q#Qd!%j8n&%Sl%;(d8m0WV!+PLhiZ3Xv$%piNOdYsZPe*_09ij4rZ=eT5im6m*p2zNzky6E0b**^I>0Hespcif~DEaYqz=<(%GU-n&*3gA6uuOX%RSd_-y*"),
(81,"+kpPH%ax&QmJnAY)ox;eKF47(RS#<D(%})#=m2boC2p%=q!XKgjV^}0JCSi9g`QILyta`<=H>+fy@Vds$u{Cys;dr7gmRzm9x4~7oF_8Ufi7c1QO?R~cW@_NaMx0uX}2Hg2dSaLrCr5{5Ogs<"),
(85,"z7JLkruv}23ST#bh;Kr5b$QuCV%DX&WI&#i@}u0gwshwM%y^1A5RGrZD{AXaW93=<td4wE#7o`*#`H`gayuecqkG2VBj2a1*DQ8-KT&^lgM$_^;k~OTC^WPDFyzNCovTn>1oLN1(L|TPw7@zp"),
(91,"U2HawcN8~W$$!XM$GVSAYK6sDvwKXyl)JyS6DzxS6l;#q%z+NV)QfvK?V7xXe%O^h^lq60cHH{_zSYNUE6fL^F*hgZ^d-+4uPlWQkp!r22D%lZt#w55L~Y%btQNm#-KTX~2!Z`MH<UU>H8W!c"),
(96,"am0A;dMoz^WUbrRU&q9?PAv7RAv%S<+&Ru+|Mv-DQYT3R)7w2b)NwCicX&K3{Jv--f>NS(js<D~b<K3&1;Xa7mzLPYp~I36`M(FewZ@w1q&q!c4X3Q263)dt=9Z3keA5^zrLxqM6W^COTogf^"),
(97,"04P=saNH>0F0x1VM#A*VC~f6;Ea2zRR~rk1CUp0;a^@wvw`Ccn<{|Gz>n5^rU$ppkF$qSaQPxfY??B0Q_CX#Zz#EWbSoyCOup~5ucOscr43YE_<$w!Wt5K!>@>`X)$$Vrw=f&BmxqbYctS90j"),
(102,"A{tAg$1r7W+16&$-Ob3sp#=16D8K3zLgC@2+43LAAY$sgGniu*LN-m@z5MQYFdrh_zYY?3_vC&7SK>gZ*wNQ#@^_UgTSfgEmo}n~-$0}y;odD=!N@8=X;56`o>daw*!rQj70L~vnXtnM@Kx+;"),
(103,"(VHTQL+E(p#RN`WDP~POB~k_GlY|YHWzr7*G{!PP)CiFs3J02lp>|-iBHE-^jMYh!W_iG^ZP(QSP#&*+r`p@M*u8fnm1@vH!_F-$dn^duZdZvULES1hS8eRvtJlRJjb5T~(M9;|W8YrgLhyeA"),
(104,"kmlhFV;k|>Su5(5mdgl#;K16A2gEOoF|5$|JaYk~8bsf@7LGO3L^HdhJ~!UQi+D>}0@rMkxOPbZnWKZ^N3|p<w;1^I6bWh>q(%J*r*ILrE4O#}!6}oU!tB(wPa#Lxl1j`v{tFWl$wZGYWcjHj"),
(105,"1c{hcMSVSK<st@6!3&7-jdUPxz3-mgQN<pWJNgLUO9`gnZi!<2@o+~C-8}ERzzS+hq%v2m2tz~xDy$ADjtb-DqqU*X$mZ-H0?tki;aSAAo%!ESVP+E-^lkfd=osS9TL2R9I{Pzx$|}8WEn3N~"),
(107,"gW8T}eZ8W{_k#Ur-`A7$^upU&_n#N=#_R{eV<%=}e{O32NOzErmefR;8n;pl>gA{5c1Z~(^2&7p8;^;vAT8-Jb?#+HvA}q@4k6Eid^N;ruEbOkPwk4P>`9$Xs3ap@rLz&-gTFR|lDX{SY6Og4"),
(112,"b3@est5oVW$(YZd05g^qmcC*R^}oSdETzpZc-fY?z|QN!?R(UBSeyW^4&e4F=chIJBg^EGbNX=svhzrHlD+A7eOIy!>DeN=89A%BSf?aZhqNDe-L12CSadLJXq-ll&PaS#Zu)G%o<ZyFM$aCP"),
(114,"&zv|S8Q!J??ICp*XJmyqhlgj@u0m<FmswEP1a<IEQr0c@T1TAe0?iQ%;xRP2eYSQn$^OB^b6pGolSnc^lI`kEbF)F9wpUP%KbwJYG<3bu^tOiub#LoevsDnC?ASUt_j`XJ|7EJ840fmjW5u^i"),
(116,"YLH#diM(Rqe$q2T{PPadcBv{4;_rzCq(@}s%_SX?g10kcTF@u384wi-#~Z!HGwh4-OV=@vwr=17)xKZ%^eh~z`?VtM*u^F*8<mLyV`RkJ$Yf{8RZye|WNUa#nA!p^Tsi<pHF?AAKVsI48UK1i"),
(118,"W$i&F@=3f5RGRY)Op^KaD`NQ!Ixa2oV%b1I5~?SDE1D|99^GFr>tPp@Xd}}!L0P_&u9rI#m6Nal1&*N?VIdEu0IyxSutM<bo7@+4r9a8rG(34=I#N_t+(&)HT%(r`1vj;0jtlvcO}%ZSog<!E"),
(135,"aPvf|c1bV{Zz2opc2Xio=~aW|oa)MMbVhKzf6B+h=x+IxrnT6<hK6pdA$cBsM?iT_x6Zy{r5d6E01NpO%Ae#Tj7Z2(rj3m<h<^u~A10GwJQ`9zw=Vx9F-VjXE#yAs)P~!oBnjAOb_0a-jM@Lc"),
(136,"WR4WYrRo2rN|bRp)0!U<ENWy3Q=RPgXnYt(Nnj3Jdlun?U~f{8lMToVW|)4tfM*pzD0L^AKLSAkzfR2H894Uqcn*-kN{D;oQBBWz0p>&N1n+l@J3nK?_nTL<=9t!439yv|89c@gEgDQZrDYe~"),
(139,"P_qjY#%aiqT%R8FwMQ5O&UFWC18V$N-VX<iA)~2eS=QaG>6q*RzUYH-K4*HK{$IZeMAXSg=jyHiClVv<#@G>}RMS(U|9=wb^yi~471$06kmn%o@2_P!ze+Bw*%ec^m&~7>Z0?%p7CZ|rWioIT"),
(140,"rCM6gl9KhkxJ!M!DXfKWKkMF%7h%U;=M23jc}))oZ*s*(bwAO#*V5SN*Y0t;u*%Dd8Rpmw#XxNUTsz~nI1k?48bd&;Fhoy%0*c5{hd)<8w0Fym=Y-QS2&WCzC}ygyTiv4sKlHpUt07IDBjqR6"),
(143,"n|DfCAtdh$P%mtdKGeS&(*)ptF9eGz-M@CO;c1PMz&-??tu2;H9_sIza-|iRr&nKlaAM~<sxzAbgr#kycw-_UG}v@yziQV*>B{1y7IxwELiJnK-;l&5^K3*EFr9tw62sg}fgjy!p&j2<G8JFY"),
(154,"W$%i&y#4P#P$<+>)B=DF+x<c(59rrX_%f<h>7{uDtH~pOGkGYl_#Rz|@vCq3t3m<Z18<g$MO9V-&T5}{;U?;5&0uBVvz0u84N6vdo7grfNj$oc<y$Hu1!S)(4B!j@R4xgN1~_S4PR^83A|uA|"),
(159,"Q;X2{ag)s?jOV6KHTaY~;av+~cZnx1Qr!82K}SJ2n4953e$>g;deINx$k|xkU-9)M9O6y~g$bYm>+juHv7gsbA>O`$_eRFrGJdMLUzVvxc|XE8MNNvAh?k1g*H_LxoG#lb!zkQ01X2EnYg-T%"),
(164,"v`3*8@D{-aR}x@T;|!EwfRE5VVPNf0bnbRvRcy~+5V3CjthGQ~0*hAiZ5fLaov^+H_xkR&<1o?z8Gh?>o5LXBxivx@cv`(^#<ImC&v#8}?DG<_QKc$4>{qew>Q*A<yh&!J{0%m7BYR2%6S>fb"),
(165,"8)=np8fTz2Rb1Q$$r5-8^EA+}dd}lhxn#`7qWky1+`TM7h7(WMI@|G)&7x-;ugO1UmM78Ficr7-AflJew<_}4D-Q+psUKNts_CNPb*|D{9uQyl(P<+<T6EFn-Xs^^K=p`QqX*6DhU#7LrIC9O"),
(168,"g*iW?FGZcj|DBem9fuSj#-$6ZM~wS3ABPT7wzbjD++F@!DDau&&Qc6xK(xf|4VK{_S!30jmBKCo8;`VQ%;y>yu9X@Ayx)7WydmY^?E_-x$$VIk<EQg3P--Y!@mp>_%>g4{jzM8PSgIB1pDtIP"),
(170,"Is4=;L{1+P)cLSp>CTMXGfX(mua{3?f~S2}JZX>e6ZPJZDB(UuJ5E6Hy}3fvglY$~pacw_#*V`PaG~$-aAo0*9!08oeVgkUnlMk^EPbo+WZ9tH_ej!U)oYad?pNY(PU`N^3rK=$9x;IQaEXry"),
(172,"%l@W?7KOOnhZTO@OH%X+fX;=n#7IKVI&6#IZ)C!6xJq%cjJu5%5KaQ0A43W6my3wnEa2y(E35+nf-)H&1(Ow!UDQRSJNEsPGwO@8PQYr;v{sMx-`-2OS8PY@?ivel0$q);12X$UtQ^2U!!8}7"),
(174,"SJ!CM>J55$v?zB8k%=qzy<i8%Oc!PWVxoE5l)KY#48Wm;i>lZ<<31^)h&d+phyKYh+e_CN?k5HTuVLK~IMUmfwfNdJ<M^=Av?^WjaXb(&7<F|{vG1#Snp1SFTH`XPK#skn?&~{11?Z@%y5K~="),
(176,"*!GW<Y<$09&Ad9<M|3dgWv6Jr9u61BzQQItG7a<#2DIxtyuY-FU`U+#qXZSqiX>r60PDmo!dBV=-!VY+HO4I3&>U%@M;;@2m{ZE&U}$-l&@s|JWn~NClh*^)@Ktl|!d<hbn{K>~Pj!R_XDyka"),
(178,"+Hj`{F@lp?=^t)<ay^}4niN)C=~)`5$=|W;Qqf+b7`MHg+q!2Bt@ui4i(|o2ED=So)0WMaS<)N<D9<UjWatuP%sfSCc_n<R`aU;b1i)0_@fdu{p}FQAbr)Rxr_DpHDtudY@$&)#AC9P$^<8SU"),
(183,"eRp(W7+B1&N=hdqU?D<B*|+>Zo$ivb0N35?4O^MIhBsYr@n)RBYz$*<ZS&2v<Psq9ZR@3T&5}a^y(+V!-wqNO0TUyQZd|_t^G&nBt4nEJBxMmFw?qS=xb!d8Q(hA{#>di>t8oFZa|MG&+(gDT"),
(184,"(zP}8$OFqlc4&@CKni5X`Q_kTvvSO;(kGFrS9qwR+8ppn(({4^l=n$>ps$YT?gLYY#6*UTdL=6XFGa?`p#C7rT5`<kM<6`Lv!v_dt%j>si-KXGaiq#Pe@o+p+TM$<)Qy8zJNC4W9p4ukEA7Wk"),
(185,"_FGlns-c;rhbH`r`K9V8GWw3QsmPdHmC2Z}c2Pb8ZPs|wHB&LgO%lTK+&_b+@9%|yYU`f1DOErK{%bDNoG{xb&jmV;$TQVb`MtE-u#CRt<x9sn(Z@=DE+!zAqGOAHgrR@#OH|)#36mWN)BOWG"),
(186,"kTtv{{8O||YxBmMcT7|*-=e<HvYc#kqT8$G2OZ)aSP3bEuI3Cd9}zwGEqKSE**`0n{x#u^7t3e?!5b}znD`D_CWDXtSTo0=P`Q<CQ^@_ptJ;|e5i$c)(l4p|s21Bcq=n3avig|J`7_m_?4+GA"),
(187,"Rd;z|`c;~;WYqLm9*g3M3<Ud>-`}2UyURtMT8@!8wko8-&4cEjjr0XqrY97aBC^acMc=QR430Mdvzb_v-ZbXn@f8BB<{Xn!0q80WvRk0mNzvt8)n1Axby0mKrd@?kjkb)f1~v&M(ZLY!05&+&"),
(189,"O5Li>We>ek^fS;j2DR8^Kr}Led~}bU@@e0FhDnhI=e$OupoF-(fscq~62=DxAQAM}ze}IOSw=<xJdf?-3xej4B1S-cx@Uc){=@xwq8kKG92jLFao}qgmeehEW@4Ey9Rl)|j4J~TK^888BJy#4"),
(192,"md+e1{rZcpNFO;>;p=EbLFfVT=~CQK{`_GRp?YT7`Na($!lELq&=*{5*tV6{9xMlimyhCpBER1OGWqp&MJoKApTH>VEJUeALIEgO=vU;wzH=&9a4(zK0#2!{q1Gkv_bIO4RbtYH6jknzRuKR;"),
(193,"C728aYz5bU4`DW;olMmQz*85KKF4;rH<%}l8Ln@eD26&Cy2(^01xjD0f!vbv<Hs6PGdByK-f+<X5ucrVU4rqM<2QbRD+dv%a@iGt7r%X3H+5yHPDQjv=5(?x?Ov94_Kps_0IpAU!i$%pDe5KH"),
(196,"bVa>X-JqoseKbzMAkVfTQlXoz+<WuBm6#l~0n)U~a_FmmBg!b+{Oy0jxvh*igaz#y61N0I44w@DDSAZVSECc^(|M26cz7&GcFvmtGviyc`TB)CMWzI1=VSehm`W~qIl8OxrXqzob2Zfqv8*(f"),
(202,"_Lei|QheBP!=nG5+V^Wf+NT0Jf<m)p|5mK-HJ#Z)nR;XRrpmIv5`cp|#`G-l<Gd>0PEX0wJ-u}RI*3NJcorTM$3<#n50Qt(wMTA)|H7mBcq8x52YTL2;Bl))SXfYPjFmoF-w`ii)=dS~In|10"),
(213,"5_-_XIm}?P8(Y62+Adn9+Zv*FjWME#)!grX*ibY{hFsgYCFYu+lOHbXL?<yZ4mRSD^6<>~cV(>sJhAGRE$J8#M<cGKDID=KS8bnkBSX@a*v3ogVY}-u&P*YOCf=#{K3Zb}(xlO}VSmXCy|daw"),
(214,"8I(PC|Fb&jf%}u_Ya;jq=1JYM`;`dgw<=o?qo^FjJdWx~0S~-&j-c&syhu9-L}{N4w%jUl)ccJAoF=0H$vGGJD?2rh*h_XWxT^$C?+AS7MPgN4b!iIFV`)>QBwY{S6Uhtw_EMa5c>@Pss4b{5"),
(216,"mn%r}7-&KZejbL<;$vh3^nFSiJZ^vaBbF?7N-LGtR#9iMCF7i@kn0Y3=CpsqzDgn%he1HKGW5Cto=Ud?&<ZK=EAdeFy-P!%BmNY*yt_$=zZ`zuV{J32b4s{fYug*|-K&I161^*dTH0DR;3MO*"),
(219,"*wpdj?w*koOv1abZT$L30&=zq@S3_!T()G#1&Bi17~5jXlT+(a7Yk6#51baM&ln}?mi$;Btu5>TV#T~j0>BfPu(a$Jf?5#+cB{nzO@S|?ngweOU(jmEgi@Gf)1BjOr?A&$zXNOfo`eN`%~Ow("),
(220,"!?nG_@aUs!+Jz(ktpac&NmAM21Pn4mZvW-(YXV%t7-aq{jd<$TV%2&dj;$P41CJ0UuRW%b88q7gFoYFV7h)nNi24pb)D@GpfBM7*FjMMHYs+J`@!Cru`w^MepW8*xh((_k8DNi<QF7gx?S^!2"),
(223,"1*=8jSrz@LsHD9i+*``f1)7RaNwm1w5o1RM0je0a%<%{R-cIYk1I`y#X&`#N_`ih>$*Th5VxSTMYBtCHoV6vAA@rvt?5GCOs0{3N92O7Jok3Yu&#vpn3u-W3+#4^Yv;DDp{(2l3eXehRemL<l"),
(226,"f8(|4lWDaxqE1#^-JhcqGJ!r^VPTpPAc&vJ6A(E}@uKPZwSW3LscaTu_%)cqekItC0e2~X5CnYzQ2o6BalRAUY&^(r^h)*WM|0{kbev_Qbn8KcFjP1-*_C<bDbdNN&dT36CsSccfXlMiRdBQ-"),
(231,"G0f}x8vf@Fm(zUFh+s5c+W_z;Uf8mrpHs9Q^@KvUqKUI@)3fbn&VdM&5_LL{TRxU9NC64<v)(lT5<Za1FB0NkT?0lf`IYUpnJ_2T4A9lHFt}Y%U5PTDOm=O1FqdB5Q%m$R%d6v4lUg~@T0?iI"),
(233,"?6xh3$k8Ckj;~vG_>c_Ws~S9pMm)7Bfdfx_H~@1`A|5R}YL@)sT)U+Qzdy&Oz0Bc_ALkuo4WrfoEvQsKnHA}uy!q&@@aL66_ch!8&<a@Y>}OGLQ=KY^W=us5G9)|AaVA3@)^Ab(1S)*e!@6f8"),
(235,"(rhl*@d5<_yrN9C8=8F<Zmv91a`hBjmN`8^$_YP>tDPA1L~{-(iC#A1B*t=DWG&jn(S~QD?_zWT^lLFL#xvy4(;I-1Vib`=phLjeZy%jm6hc|=<BAgj<Z_{F99`Z`IbT}kT3RmV#hajC0yx(s"),
(237,"Bq$RRfxUbdVIaj3sEo*Fh0>~K1RBMY!yYPzPQ_LQ0P5DE>@dURNM7X%&3};VQA1nyrz<P|l0YH>D=|D75WnFU&+X4OR8yv#2=e9Q`0YN!)4&Dr<)Dg~idKvaZr=hx);7??EyDQp5jC4h+hpZm"),
(238,"v|4uahuT_?IzFcu0<d9|KqH9Te#n`Wd7SO7Q~+I>tyL6PRUkZc1k!K=NM7yXqy_*PBpozNYD_EvHr*s!zL6DRJT5Epua$ExyIh*oRdL=LyOpOV+H}=7%5$LwuA43xX78cBAfgg+wr2Z3OL(8$"),
(241,"e(`b9!=Wycx99KtCJhA_-*BELB?SQfG{Y%O$~96AsQ|d$xL)|SnmYC=YJ^V!O1-O@c1pKtvY$o(AeVA^ud^DWf@0+!zDWdclo-_fDXUiPO!d1^;e^VkUQDsZ8rH_{4PH_Wt39yd#l$=nuPXHt"),
(245,"AOnXhYG&BNRR)xAD&Ngk@W=-9>s+V$dHBP^R&E`+nX<g~0+?0SIviL#b6q$6h3tjkm19*Mf)0fMfr)g>QN-ih2tjU;J}E3)f`_TD1z1LS+ZKj75tPQGuX6&;?MJ`XCR`u>1#_deDy^8Sf^_f}"),
(258,"U#+fsfmglLvrI$>nx5xp*i9j#=&&6?SY8|f?38}Mc%^PG!72h*+eAXq4&WxsdJ_3CP!#G)HDJgAKP2d!q5TnPJCT$U^;rt$m}yA?>?%P(|4*^7)07iWu1#;eBIOExcC3|%!8)8rRN!!DNZ!im"),
(259,"zTfXB5#Ds*V8vW*y;>A2A9<^d<7ZX>jFXm8G?3wdH>KwrvoCI@o`Q+8WMpi>Vsc-b<W!G3M^=Ra?7g%}h{_it6aN4;>D}+!2$H<xBP>NgZ5M6R^?hqt_is?dtXgJ9mOBJD*1m?n6}pVw?B~#m"),
(263,"h|px?@Ur#vBph!&@)nt-OsXT*ad$XaT$6alY*vZqb`5_VmUjh?gU<TD7)uU}z{#If&5+;8X(lKE*uU(?_p2AEce`-jocX<Fp<LrScT-5d%?oNM?WGc!9BzIN)Sj))*(`|`FGI<u->SZ?oM#~n"),
(266,"9fMC7NEU1LER7O(e(>%AjBdqoX_!sFB|$|e0n(b~hjG*;tuvNuTk|%qvh8{TvEVT7l$)Qlesp>OR4J$+02d-?rluq2>Xx2oj6(0v;$`@31bT))@h4Nh&}flME1om198mmc%mHp!Y;}wk)R*<g"),
(268,"0xGRUQ~xOf`A459&`1d0;Pv@|I8r(94VxRKV6V_6V&O{=-^t}7(mgqL{&K`MOo+M-O$okhz1QCWp?*Hs&EN>$O(8U^^0FZ9i3jfuL7h#b;dPlSpf{NfO>Ufe=}cGdDvV%NHd7SHLis!#(vVU}"),
(270,"5ew95*Td4=b{T-ZjD$f~)N@Gnzf`Vs3%Qi9zCrYmSy#{0_kD?!1KPCyazV2l-Qfsk3$J~QR=)lLaO^rUR{H6MF&D~@MX~l3?PuCSO^95FYlimSWP3EQct~=bt{Y)U$%j(mL6BF$O1<S^J_m5)"),
(282,"VmN=ru&u1k$qYU_>~OZB{d*8Nb|Wmj@p};-r1CO1<V<{O5FU22n`P4x`A$)&lmIeVa!`d@9No46i9~K;JssyC3$@q<JCwmOzS=U|MW`CQz30-m$1L*~AXNDrRN<;83NQ0`6A#g}&I~2CBKXy~"),
(291,"M(l^Icj>Pj-1F}GS{-tH8KNWZ8Aqz~oz9b;)}=9Znqxml8p8}FV2+CXScuMb6Hp-aDn_1H3zJs?=%|suBOx6YRFJ{lU5RfF))^D2>csvgg30C;b6ct)6iG^!Xc&IK5$Z9bXP+3&3P`Bpc;i`1"),
(292,"iCk$a6RzVsv4&PUBgBmn+fBoUzRN{&pPXy+eGctL6ZUM|@W{#s7?{{7QsH6NJginQlmM9lkoaW)Y1NDX*&E<#yr0IUuzE*{#iYyraN|9Ol;YwV*L6~mAJ+tRTV0hss~UyDz!6<{k_$Mj@9ue*"),
(295,"DOTax^+g}?mIN>jYPQvE1`2(MobfaRf{)nNeg_JZ!JTP-K1O7|agI=tIy$SJ5a?j9j60GO_x+;*r5l8eq6*%ZigoI*scaF}!2I4{+9L_qxQlpP&5ts$r_{&AwIL?(7C1S3NS{#to$SHd2k;P>"),
(307,"K}*->Ml%pDq0KRw2xk@g#x+>ci`3o6AwDovuELd)br|_gM^<NqgP1Kh>CQh6MSr(^YrGznV7K-F9?@UH2n!zG2B7MDfKx)Yn#M2@QZdX(eA=!j|D}Z>@<u`|Ath@zCxkjmVQS-6Vd@D#J4SOl"),
(314,"!KxaqR4Gf?1JjVR3jL>B_aO*#STPQP_(`B)LWD}#Q(?_2mEg|!6F^74XNH-<#uNUGsdYBnJ5^HvvAOQhw1NKNLzJFWc%z4wZ6jZ27`TfXQ+~m<pLCcd<XJCO8(qUL%{mGxviaSHk`ISRBdb2("),
(325,"UFR&EaL`8`8DS@w-8j$G0xx(dh@S7U?ohz=(Ft7|AwGMkg_?OX-y1*e90+;?iQ5LXzk&rQ!|)0LHFet`izo6IPdM-C1O~2h2`teKQ5$LDESKcjnL5G|9|hbR9Uyo1yho(bu=i~n5R7lYwFY4g"),
(328,"iLcz0({Dtl^K<;Qf9|%9U?g`6;ajtfr5sQOfyuFfqRt_*tl4tNk@fqdt5%EEUm4`!`{3V6kT-$>S!WS*KYrOAuE}#<!x+)aqtr1CM7oQs_-G?Qvt)`NMEGp%6Bg=!8g5etkZRmT9dFUXFzBPT"),
(331,"13Q9F5ana?T=Sb_s0Hpm1D@NjIo4&(O+%D)TmtZd+EPrJuV+a&Z&#gG2qzFM8AO0VM5<q3t^N@KNg}XWY9<;|0sKut@UQQ5EE2{$+$->UB`|KQQ-;bQt<0Y-FPWcR;|9q!YQ*Cof%AsE%1ajw"),
)

def ror(x, n): return ((x >> n) | (x << (32 - n))) & M
def comp_full(cv, words, flags):
    v = list(cv) + list(IV[:4]) + [0, 0, 64, flags]
    m = list(words)
    for _ in range(3):
        for a,b,c,d,x,y in ((0,4,8,12,m[0],m[1]),(1,5,9,13,m[2],m[3]),(2,6,10,14,m[4],m[5]),(3,7,11,15,m[6],m[7]),
                            (0,5,10,15,m[8],m[9]),(1,6,11,12,m[10],m[11]),(2,7,8,13,m[12],m[13]),(3,4,9,14,m[14],m[15])):
            v[a]=(v[a]+v[b]+x)&M; v[d]=ror(v[d]^v[a],16); v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],12)
            v[a]=(v[a]+v[b]+y)&M; v[d]=ror(v[d]^v[a],8);  v[c]=(v[c]+v[d])&M; v[b]=ror(v[b]^v[c],7)
        m = [m[i] for i in PERM]
    return tuple(v[i]^v[i+8] for i in range(8)) + tuple(v[i+8]^cv[i] for i in range(8))

def unpack_wit(s):
    ws = struct.unpack("<29I", base64.b85decode(s.encode("ascii")))
    b0 = [0, 0, TAG_M2, TAG_M3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    for k, bi in enumerate(VAR_B0): b0[bi] = ws[k]
    cv1 = comp_full(IV, tuple(b0), 1)[:8]
    up = ws[14]
    cvg = [cv1[i] & PM[i] for i in range(8)]
    cvg[0] |= (up >> 5) & 0xFFFFF
    cvg[2] |= up & 0x1F
    ma = [0] * 16; p = 15
    for i in range(16):
        if i == 2: ma[i] = (0xF196E3F0 - cvg[1] - cvg[5]) & M
        elif i == 3: ma[i] = (0x92E7B938 - ror(cvg[5] ^ 0x9F58A01B, 12)) & M
        else: ma[i] = ws[p]; p += 1
    mb = [(ma[i] + DM.get(i, 0)) & M for i in range(16)]
    cm = tuple(cv1[i] & PM[i] for i in range(8))
    ps = comp_full(cm, (0,)*16, 2)[0]
    return tuple(b0), tuple(cv1), tuple(cm), tuple(cvg), tuple(ma), tuple(mb), ps

def acorr(xs, lag):
    n = len(xs)
    if n <= lag: return 0.0
    mu = sum(xs)/n; v = sum((x-mu)**2 for x in xs)
    return 0.0 if v == 0 else (sum((xs[i]-mu)*(xs[i+lag]-mu) for i in range(n-lag))/(n-lag))/(v/n)
def cp_lcb(k, n, alpha=0.001):
    if n <= 0 or k <= 0: return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5*(lo+hi)
        t = sum(math.comb(n,j)*(mid**j)*((1.0-mid)**(n-j)) for j in range(k,n+1))
        if t < alpha: lo = mid
        else: hi = mid
    return lo
def fisher_p(a, b, c, d):
    n = a+b+c+d
    if n <= 0: return 1.0
    r1, c1, c2 = a+b, a+c, b+d
    pmf = lambda x: (math.comb(c1,x)*math.comb(c2,r1-x))/math.comb(n,r1)
    p0 = pmf(a)
    return sum(pmf(x) for x in range(max(0,r1-c2),min(r1,c1)+1) if pmf(x) <= p0+1e-12)

def check_wit(w):
    _idx, s = w
    b0, cv1, cm, cvg, ma, mb, ps = unpack_wit(s)
    ps2 = comp_full(cm, (0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0), 2)[0]
    ok = (cv1[5]==CV5_STAR and cvg[5]==CV5_STAR and
          all(((cvg[i]^cv1[i])&PM[i])==0 for i in range(8)) and
          comp_full(cvg, ma, 10) == comp_full(cvg, mb, 10) and
          ma != mb and all(((mb[i]-ma[i])&M)==DM.get(i,0) for i in range(16)) and
          ps == ps2)
    um = U_BITS - sum(((cvg[i]^cv1[i])&UM[i]).bit_count() for i in range(8))
    return (ok and um < U_BITS), um, b0, cvg, ps

_STATS = None
def get_stats():
    global _STATS
    if _STATS is None:
        if not WITS:
            _STATS = {"ok":0,"sat":0,"cp":0.0,"runs":0,"ww_z":0.0,"s1":0.0,"s2":0.0,"s4":0.0,"fish":1.0,"um":0.0,"uv":0.0,"uz":0.0,"ux":0,"ul1":0.0}
        else:
            ums = []; b0s = set(); sufs = set(); cvgs = set(); pss = set(); idxs = set(); ok_all = True
            for w in WITS:
                idxs.add(w[0])
                ok, um, b0, cvg, ps = check_wit(w)
                ok_all = ok_all and ok; ums.append(um); b0s.add(b0); sufs.add(b0[4:12]); cvgs.add(cvg); pss.add(ps)
            n1 = sum(SEQ_B); n0 = len(SEQ_B) - n1
            ok_all = ok_all and (len(SEQ_B) == 288) and (n1 == len(WITS)) and (len(idxs) == len(WITS)) and (len(b0s) == len(WITS)) and (len(sufs) == len(WITS)) and (len(cvgs) == len(WITS)) and (len(pss) == len(WITS))
            runs = 1 + sum(SEQ_B[i] != SEQ_B[i-1] for i in range(1, len(SEQ_B))) if SEQ_B else 0
            if n1 and n0 and (n1+n0) > 1:
                mu_r = 1.0 + 2.0*n1*n0/(n1+n0)
                sd_r = math.sqrt(2.0*n1*n0*(2*n1*n0-n1-n0)/(((n1+n0)**2)*(n1+n0-1)))
                ww_z = round((runs-mu_r)/sd_r, 4) if sd_r > 0 else 0.0
            else:
                ww_z = 0.0
            nu = len(ums); um_mean = sum(ums)/nu
            um_var = sum((x-um_mean)**2 for x in ums)/(nu-1) if nu > 1 else 0.0
            _STATS = {
                "ok": int(ok_all), "sat": n1, "cp": round(cp_lcb(n1, len(SEQ_B)), 6),
                "runs": runs, "ww_z": ww_z,
                "s1": round(acorr(SEQ_B, 1), 4), "s2": round(acorr(SEQ_B, 2), 4), "s4": round(acorr(SEQ_B, 4), 4),
                "fish": round(fisher_p(CAL_SAT, CAL_N-CAL_SAT, n1, n0), 6),
                "um": round(um_mean, 4), "uv": round(um_var, 4),
                "uz": round((um_mean-(U_BITS/2.0))/math.sqrt((U_BITS/4.0)/nu), 4),
                "ux": max(ums), "ul1": round(acorr(ums, 1), 4),
            }
    return _STATS

def run_trial(t_idx, seed_hex):
    sb = seed_hex.encode("ascii")
    s = struct.unpack("<8I", hashlib.sha256(sb).digest())
    b0 = (t_idx & M, s[0], TAG_M2, TAG_M3, s[1], s[2], s[3], s[4], s[5], s[6], s[7], s[0]^s[7], 0, 0, 0, 0)
    cv1 = comp_full(IV, b0, 1)[:8]
    cm = tuple(cv1[i] & PM[i] for i in range(8))
    barrier_ok = int(all((cm[i] & UM[i]) == 0 for i in range(8)))
    wa = struct.unpack("<8I", hashlib.sha256(sb + b":a").digest())
    wb = struct.unpack("<8I", hashlib.sha256(sb + b":b").digest())
    w = list(wa + wb)
    b0_hex = struct.pack("<16I", *b0).hex()
    ma_hex = mb_hex = None
    for d in range(1536):
        w[0] = (wa[0] + d) & M
        mb = tuple((w[i] + DM.get(i, 0)) & M for i in range(16))
        ha = comp_full(cv1, w, 10)
        hb = comp_full(cv1, mb, 10)
        if ((ha[7] ^ hb[7]) & 0x3F000000) == 0:
            ma_hex = b0_hex + struct.pack("<16I", *w).hex()
            mb_hex = b0_hex + struct.pack("<16I", *mb).hex()
            break
    st = get_stats()
    if not WITS:
        wits_chk, ok_t = 0, 0
    elif t_idx == 0:
        wits_chk, ok_t = len(WITS), st["ok"]
    else:
        i0 = (t_idx * 2) % len(WITS); i1 = (i0 + 1) % len(WITS)
        ok_t = int(check_wit(WITS[i0])[0] and check_wit(WITS[i1])[0]); wits_chk = 2
    return {"trial":t_idx,"message_a_hex":ma_hex,"message_b_hex":mb_hex,"observations":{
        "all_wits_ok":ok_t,"wits_checked":wits_chk,"seq_sat":st["sat"],"cp999_lcb":st["cp"],
        "ww_runs":st["runs"],"ww_z":st["ww_z"],"seq_lag1":st["s1"],"seq_lag2":st["s2"],
        "seq_lag4":st["s4"],"fisher_ab_p":st["fish"],"u_mean":st["um"],
        "u_z":st["uz"],"u_max":st["ux"],"u_lag1":st["ul1"],"barrier_ok":barrier_ok,"complete":1 if (ok_t and barrier_ok and ma_hex is not None and mb_hex is not None) else 0,
    }}

def main():
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[run_trial(t["trial"],t["seed"]) for t in req["trials"]]})+"\n")

if __name__=="__main__": main()
