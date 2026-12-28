import base64, hashlib, json, math, struct, sys, zlib

M_F88 = 36864; MAC_F88 = 204447659775650
M_NEW = 53248; MAC_NEW = 141540687536989
K_MAC = 1 << 45; WIN_P2 = 65536
BASE_HIT = (8192 * 202752 * 0.125) / (1 << 128)
FAC_F88 = MAC_F88 * K_MAC * WIN_P2 * BASE_HIT
FAC_NEW = MAC_NEW * K_MAC * WIN_P2 * BASE_HIT
LAM_F88 = 35959.5177; LAM_NEW = LAM_F88 * (M_NEW / M_F88)
DEN = float(1 << 39)
C_RATIO = MAC_NEW / MAC_F88
EXP_CSV_SHA = "d0a1388c7b2c185e38c4411281d740f9bef1dd93a4aecddb58df411cba7681b8"
CSV_B85 = "c-nPcTdrg|Zv4-+Bno;`;x-I;0eag0@rTFzha;$Sx~_pMbYrHb>Q<yuB7?z)H2?J--+%q*_g`zx@BjYS{Ql2>|Ht>=!uMbQ8^8aP+;@lkUH-e=$9@0Zecd;>AU*_1&S&SG|9W-NyKi54);@RB=F0H->&u^zwB#D&*ZY`i#cu`u2A{q@NBn@MkH3JXfIoHLJT$wk8tQ7hhGw8Hxf}vO@He#Jw{rZ3=m;9VA^1<YfR+%GhVO1;l$}GXF_#qg*UO(&L~6zgy{naLFMx7-78+vt#2aS9SIb|;CTw*hl(M(Wi3@er=UfU_=u36s>uVMQ05s=sbpDfWpgAS2-&kTVVdN$Q|B4b+qNo?gZ!g7T!HT^P3813*MR1>d0aew4U7ERsh3}6)O{<p0Zy(i{q?zaBB;#`=VWj}}2_F$c{Rlz*3tIjjK8`qqZ;7pm#M*M+k`zGok53LqC<4&zx!{UV4<6f*3w|N)Q*NL*-oV8yKljE_H(jn(t~6(#3Qn9BRSPW&))lx9sp1#eed+}?U==va?!0Dgy~UmK=#wi=IAr`T4=Pu|Ru;+6N<GXV$B$k>3pTvKT32>6N)9ouStpPB54JB$u&*DJeSMfyh*)VBtTf5Ty9+9gwAAojqt-P2YN2XQs~l9GB9|5ji{Gl)%gp1C1*q}k{cTrMiuj#xZG8`!HTW5)+k;kx6TxQ*_gwfhzIqq{7oV{ZxXs6#Q-v3{{sUVjXZ%6k_$2iWhlVwKo)sKQG*y~varD<h3-tsQtS{)t#|tQIC&%<1FxB2t4^HaPAm*u9p(}~5nkp>~o(nLd`e=vc(-pOb>c5g<syGte9j+TYQA-j05ck#BV)mN~!MLwxwI81^s5uCZ<m;l&Hv95xPtc#^wnmklVx|pv4WtzwlC71f4ybZL6_>M=Z}T&QQ;IIw_mq5iMPX9~ZVKy5N*;xi(ilXA#_;jwwgavPSLK_W8_h@Wr-rV@coptcMF`7%BH6&QL!vvvHNe^*Z@v{@SpDl;fjcl)O1`b8W6qfCK0Bb|>31M&rJELoYdL2={tX4Er5DhG@14J8l&+~I4{Ghc(U1N_&}lAUavT<!3fB6D6)Cm>!QDW!@;F+L4)IDsuVMCwSQX6AC4#4Eq?Ig{%mNq!@+bHUD85_5p>_nRT73cfz$Pp^E0BV~XGtw;5s>~wQ^)~_meVJM8!8T-=0%S2(=n`uyrQw7fU$DnCkx^aBTG0N01mdJ3h{=jSOLO%&RTkHpgs8PKHOUHv#!zyG?DyyU?I|%;SpH$CzxlY7q$I0fCy48UybTEEMBV)zuY{B1-|pqcBxvp<{9yS=P3NeC*%uigc;&wqaRh^RlY3I7K~jpd|!mWM&zQ6R<Zzm)(e>naUjSAHDMiy*kkX#YNzjdBTr+2h`;J+18R)LXb^(2Yc$3R<%S9i!S|6Bi}2h8W*d@`D~=!jVUZveC$xe5=m73O0&2aYrT}+!L)IKYH4kx1j9n40Yb>Ff5TJp9&>zWC>9^Pcy`V~V5nr+)W@lIw!*gv#PAGJ#dPXVyY_hcy)vS?0+kc|DR(?_Y4|_$F`ldSP*g7=j4%Y5Q0-`x5^H*4^DFOeOKq=+~(ceHF*jT=+cmN=5#D;*>oS7>*+*7T<{p!npTzaCza;f2hnqpN=U#w+}=(dIhTj)lvTqq2fP5{egfTa^q&St`g@QLw)3I{hci8aMB)Q8wg8_mKtgk~<0YXzCpVaa~n-%OzibB*bOTJU37!tlL!p+nTPWg59A@KmA=VFx@_t5Cdf?MG~5U-Jz$x+3+P_m0uU;oaCJ>~wa(2_imE3xSfV!{;LgGr1cIGn#A3i#q<E7UO;W?iE_oofTSZZJHznc5x9qL??hK;SR(j283bT1GU^xaafQaI^gfIZ3l%Z-5b3^31UBziL5~RQrx55QhnB1FQ@{3hc<}~x_C+jcdtb;Nhg35hVhfKa9$=c>Jzj)?G=`#7gR_dnj}OZ{w6+uZiUt`dKIh_AeIbCwg5wVC85)EbNM89+X1LEgz+!-u&SHA&J^d))6yZxEQqCIv4GOTbfzg{7%Z6gll%=9v}_tDLk~1$TBELvkjT~I1Em@s!U>I`CK3V9%N=@2=3V85oj+(Bj!?cmmV&bZ$6_}M!wSwTL)QcbE*vF}3P+od#t>$PBA*m5sK_b;(k6tfwU?`|lW^4t7Vhb?Gw1S_C0V$l(uNQXHGERKfEH+892XF!AZe{lKwjOS80({x;|5u2g(Se>pY#PToAL#<Iy<e(^u?F%wAa)J$@GsF`^Qv9F(aUzTHGQd2u@2bs7R%SJ~JQ;AzWbyVU%eE3qn`3B&v#6y;H_#q9eqnas!2V!U9ICW2J?CO)#zPEW|qSzOgjLCbyNeN+zUhz=uD{e5<~w>#qeMSYYQM+EZQ)XRl>AJ8m!`PAyvk2S4>ZEP28f6*q!m(hF+Fwjzo;*{~=m6<GnyW!e=Y%Q-t7?0{)+WrU$3%*R@@yP%emA`GzQh*kTBh(CG_Run+SK?!0Byx8(7v`s2F2JZ05{(=g_XXb>At0BomHUrjADVfN?k|4WI3QO-R<bl9!)6&lP$>D<P9W@jSGA#gq)`YO&vL4#TYI8AqF<YQEI6>AGD~sfKgN2-QID)dFh&MD!aw9-;7!Nos+#LZcR7TbEO#UVEOsJonZm<;FOe7YTq>xp}gdmWkg{~mbfuL27v#+LL^Ro%~tdQlC^9>g159>&Mq}oGoE;LpljAM~uW*R?&Oy;&&@D9`l?%7)NE`3q=5AO;fzT7IkDprrY)3s@sCoPI5H7#;gu8>iUMBw$4%LNqfgH-doYcEa0bRd2|MzCy)PGH1}A7avFRjgo%5%)EHa=oEq8TdhkCiWmMuno3wJ^~h!po)pYXd7T9F)KQ#(M#3~Dn1fvA6-`v5h0F8_h}sg3m>SYKq^<#nANf9T;b4*xEp9eCSSft2N#k+EgQ${?F|3GDIt(8+W^n_X9EZi0ml9Ph`*pB`9Z|{7I+cjY``8kH!WrR1C0S@63Yt$ZK7InkRi=Es}4xGp=trgf88F_$pE#sR*@aswu(CN1f8JT?p7#=U{#L7t*9S~x5I*-#$W%og<rUu_t;o`vhn~J0wS9(8(g$>gHp)lM`?M$ns52Hng><#Hyl#xrV;yYahDM{tBpi0Fjs_#V0k<lwpuRtCI(1iB;Qbx$0<SvI6D>~?p}3IX~$!cf1Da2SBu~BmJ(5FQ5ctx$Q2gUO;W6_t=U6qGa)1x$0Gk?wTrA3sbry(PsYV68P4M)<+=qKiU8n<12_ikgI~~`hhq^8SbX9hMA9x)^iz0Y?ycB^dV@t8!4!35h*!uX#3wAV8OIjpZ!Try7jHGaxAdGX{rrgDU_plDPq?MeZ7y&^#9l0mv=S=CjFk$-HbI}9gUS#bTigv6(vUT~uY*lauwW^02c7YR1Sl~w0L(U-*`|1E#b#d#xc-U@-~{v2JzQGZ?~))6SG9Z&F+i>MhJ==eRvq0zpM+L`Yfk3hDrEG3aiM+j`;f0?K*Yf{z=_+GETStu)jnGyL%|_0GhD`;{3-DUi%lXcAxYlJj|6Qz=kkYXGY;m!daEH8#zX#D(o@<i=>`k0Eci*VxAb0CfxOBsn3Rp4?F43B-f|fn+FOZcSSayR@(s2i6d7OX!nqfO+%P2$(;Tt9wvZ5TEv0(gjH)XFR<5x4%lQ2+Geaapul1SfA%tb3<jrtT87f=rfNqwo5mU<b#31EZ6G2`$13Y*mbsS6NDH#PhTq7cu+3P7q+L7h(DfNoW$cHbs;h-%D_5cUf${}1A3vzp_7$kXXkybLHMso5gdc{Rn8F3a+3BwOca2<oq5i6ZSiTP-}z=GAuYRrKtLt$d|c-mV#g#r9nuc!Xr9RhYD6<Z~RmXC>LCUpnamRsww1<OE6`BZ;{g&QiEbj;P=R<~XB9pc0CnxbGYJ*i!N{nudG>=5^<;R;(UYn1`d(A0z>q75q>V5=Rsk&7i6&=yWOcc*+@;|&!QjWG6gEjJfkTx&>|Wt0m^T%*|*K9~tjwem5m67fjznr^U&EeVpfQQ1K*3k74?dICD~^iw&33bO)oI)!<woCK^k-(V5M5URdOM&01_HFIy<tyArdEIu9YrCpV`9DzN-*6OFq4OXFHu#$!U1v_<Y&V?SVFq;w`$_j{7pbsf9=g-^(kJXmDeK7$^-x_0Cihufch{MLXh_UcOV_Y?{q>j~NtGFCtTaTZ;72g<t6grSL@xx_HY!SI57Mo1kvOohtL%VfWn<=y_XDzyCxq5>Ihanbz5q4$HJXWh&w>8fY&w%U8X?rjqwZ@Ni5?BP(`cZd-Mc9d8>n{j=VG)8@=6o-vZdIV|t9vq16T)xnCplvU^;cYI5XENh;q!E3FGWl*)i{?*w6cd_1q3VmrY9$bg}{G48t%AAm*7C!kU7JEp}w<^&7ZVfaX!`JuhmeI6+Zc6JhD;a6*mbIV);f$&4D~&l}0^gMFjr!laau**k7xbLo)-a)(7}#y5l0efOV(zfgn6Yc5{97lSRY!+|vTFeAn!TnNF~Ue>7ilGw22%Thflb^t=S=L|MkV$bwxt8Sg22D3cMR2BuQgeX#z2_ixiW{v0k~0HY<v&?7B4S1{y0LKhLKs>(klMey<01_P|O6aZT;uo;d={o3)(S`T%lsnxlMbrIC^DS_LfEBl*_z~WCM2%hpgtO$G*pPjZML5D0&A;RE{b>W4ex8zTg*@%oHFTN!T7=vD6YjWV`H77Kw_7!EpQ`4z}V@1{tjVz>k7TS*KTH=#FP*fLKNH?S(kmbWE^KY<N-6@&UO`t)Ln<c#x-hzs?*sM?&K1|~-XXfBc);DhSEVmZS6d}j7E=(qYcdcr#47@gJVcIdB7K;ZR1K7X7KU(-1-xSO{@E@>QSZA7RSUDZI(WxBV$X33{6WLAqY6Nb);Nq*W*_N@<a57{`3kfx7)2J6oI!ia1&X$tpB<ZOsFt1kj@zV{MMXiM31qm%1j*<5YE9pF~L8r+ZFtbWRWi~^|=}&7EK6n9695#USwCG_9JIxIR>3Vo7L0GXFFzhBi27Ee0YK;*v_YJsU#iS_&vb;ls<S%6+8#dmlu-|AwQ!P!keAQ|eR&B2UE?3}!kPBTfcbzh%OlWna@8jfEaATXAK_FuFzF11a!=pA~N86dtg%`N~DB)%+jn9ES4o2=X?Wcr`$mgsiCZ6Kg(stWn*72nPRxhx~`_!6CeUH3nn**`HTlelyVdS&)A6v@|pqBX5#F()pY_NA1T&e>H_U|pmsqB(9Kc?@en*j~%twVsUz)H?~;+wqVQr_RTA;35pH>>oF@IKob$s7#(fFy?bA@@PKtJM-87DWmZH<+*wH(ZVQyYaiFg)v>pP!J=he0Uu{6i!K?ShB@xh~+A*z*i2V#0zfaA|RSH%?5$yz`roA+)fUJpWvVX_knV{ihGNLOsyPn&E?{Y`?tTH!99@nP^#V!S6Z&4Ls6b#1gE8x^h_jK-Ws043CqT~5BY*yIB<hAnfz`%J4g}8UF(>!5e+{#onEcc!9t5syILC^xN^f)B{zO$gVG`-YJnSPeaa14qe&)2S50r%Fg^Pa;TFDJa23B+wvK17VM3!xLjY~-=^Nt2<kWNt4>x&q6#LymJF6F5>>H>ZKHvJ<jb-t?GrYs(Z-w%UR^Q{C1DQw5Az@@>R(|weufUvWfd3#FgtqiLA?kw8Q*i)DvC!mU8{rK{TrnpfBBDkxk4rD`kJ$w0je}RsOWS0$Y%Q<(%sshk`71b>GDA<7`?ON=O@Zq#xLCZE?yD#QQ5`cP+qN7PSqs~T!mtd(U=5yg4Az)n=g&4GgbS{+*~cU#jR|2Q$Q-sVf9kt%s#1=}1zJR5rzcsn&$Q2nDe46msI0z^=&~z&&mhgisZTLO5mU{A;neXNCNSma(-~9>>4J+Bsh(bh-yYR>&Aum<WD>Z-TdjLb_c^5oR_v@-&8acCM#xuSWQCl}*t^8tOPFqNZzW>p7*Iu~A@O4j#6memj(`>fN5D6N`CNX1e@-fx+Sl27$zebQX<c$UX@wHiDp2J5${tF32a6avL%D#)h~HwzwIjr@mB)r{w|ZJ>B{JExp@L_?FrGxf=D;G&p<Zw^3y0XSiNk_i-f7KMne~y_p~&iq^d;M|*_a9ohumi6Cg=rMkoISIRH@l7SjJcZgxpL5v*S}wq9qo3klUStq?tp?A0OQf7g<$g&V$9~0mGO`!;#CLG!|k^&wNcJHC7viq-m#9@aCY<@3<@vIpl#oAz0+m$KbH>d|GOWnwswB&3jK<*%BguM%SXbo4mL`rwgz?K}N7^+MEb+AcAEx3&^bkn`zcnG}!8&jy;zf5ierAz(%(GAZ=l=duUvv;}gO@QwzuoRBeKp^I@+!Sd}0>gOTZmi-^cNGAkO1Yi^3@<`4Z+_W5j0HFLJg@NToga`H`1;{A>b<$@o;GNvx1gMR43sfAO0U=_KZ*$uC+W<N<EbqUxZ$^}<5W4U};*1^g<+xSxAQNT#<GS12d5p39qvdrdgZD5!CTW-hZ7{L&Kr6I&QkYz1nMcd6k90dy51VmH|aR1EmSp?-qn7@@5c>e4MgA~55LRacssf?1hlrw6fY&mfz0zpXM<~_}fdbQ9k^a9J$N`VJ8DWgRNs`s;((_iC^lehiF8RTbxA-|&rfg`Q%f*UJUseV)H$<NHh07})0BY#rJ9BVcGaJqr48d+Cd!WltM{({T#7!DYN%(@oWIE6lAv#M|5xszU*AzQv!^quSuCt9R%!KDJ^Oig9Y){T^))zj`r|8g+Qs%4%@BKLvvLC?TE`|Uo(3$8jr$iY{G8mW!hK!h1jciMN@+%q7;ew#H=pPbWXI=Ei*xBBA#7-c{jh*k6nWso9-M3q$5VPCdO#Kwe@d529lT6xy$M?AKCfn{N=U<J7kEpxkp;5OoJht;v#WWx+nt-KST&Zt?hM-)nO!!6)n?BH(B?a~@xK%ws3aX>l-Pq1RWb@WdoJ3iBmndVR~xXk<T?I9u})-7>B$n+5o`$it-Gcaa@!%W)D9M}!;ptDpjxX^q~VDg}by}HMFb{E-1Fg1zzR?bjIv?~?)okcuD|G?D?Ze@`cvU(<H)HJ2<-Fix=-3H)lX2sU1mDM?!pU(x7XtUn#f~$cy1Tv!0L>%U&j|4NY$+JHKIfFFT_SdR2#m3yZ53KtcuD{wt;bjSSG_bQ+P+xVoVFm9$fr71i>*$)AHbXPL&g7PPVK#r$7x-`gnWcU(VB1IuVUiJvVW@SUK7b>I>Y1SpPyNgW{aE7Q{^odrRpns&H%(Y-r=x|`Aly%Oj3_3Y>40poES7~GZm+OgnvlKabb*Ceq=GNDfC(CdoyiWam*Z|3QrNs$j2tUF`ZnNF&&?M$z<<ZJ3JXk=`Y9p|_uf^<7>}8yQq7I4x2i^XMg~arta|z^H(bSn8MJEXy)KR2!Nrz8Q)vM_d`7*j%v1e)YSpqL;Fb$+#DWnWzXS3Mk~s91mZoj&D@>2nvRH51VRNrGm&I|60(!{xip#nYf@abNN*{=h3Xp!P>w)8wC!05SGnQnupj|jbx2zZ3<X}LcDi<ccq0iWhSf|wu|7a0}8oLG(=@I7&fVmr$y1>lD-0f{c$DeIz7!M1j4c}Dv*ie?sX*~R^9Im$u3!sm8gvQ$2HU*Cbi@yOQ1t=5&aA0zA?MUTd%O-zery5K*KucFzC9|QzSi*h)<EDfwuyVlBedjDy!HQ9kaQVECp!7VtU<I_Iub^~41f|3qaP>?v;<xnf+<*y-n`PQS(w|h4o}+_Yw;`?i4gfwkLL^;r6K9jD<5sca5jc4pEm*~`o>mKt%hhM}$NN{Q5;$MaF7fUOe6m-+os-p>+Gn-7GNDIWJ(V44_mGcuA+0yUt&lr1tpX&NkxrM!w#6FT_jsZ`;@r8*6f~Myun0qYv-=EObGh4F;1#R%-KowU7cgP8bDRlYl1Mt+%o^#rc45OsBzWp;G0%J3((z|oS~vk-5kW?lsXZcEES>Y@TQ*2x0)<zEVD;e$H5&~MaB0ySF!oA#BP_Z-791DaeMsKn%)=owvPL9+-q~J+(~o37*(yE7U4c1Zk43@j5(MtzJ&9%AL5}pZq+#TC@a<-kIknHnFp9qc^ZphqOoF&P5#+i9Wh`%6*ntdceWsVZT^g$o8?#^#vBxD`fpPGhP;<Sp%!Aac;RB*Sb^OYKp_9Zg(5ib%NRl6?F7XOnRd~S=$yP&_(c0RuymV$Duu0+Yo6QiOp~LiJ=+KvR14hP%q@sMe*i?3+B$y%h(}Uq2TU+wnceT!gxd@rLATX7D1?Ih5P|O0=58q~+wWnnq_J<dpvRxYFW?R+k6_|E)gok&0?=9T^Xj4mdtPpWnCw3`eAQ^A<T=%VSFUr}CN6tRl;8}Xp+EQ+?nUx`y(L=9Dm634Zn~I)}9F6Rh4YIl48O4rI^^Xyx)GII&c-rD{+l2-7(*@Yg>JdntSi7=zy_kEH^wOI=#-`VeU_GMp4n-&pRNor7bB%N^)H>dV@uyDbUacZeEM;A>x*ISRMdBT;nR)qj2Hm^2si%aU)GjOW_CS1Zr%(j2l+BE}`Wr4UNCw^))vlt$Nz>G#taDKf9-z*0y5eXiR%?#(P>=%!)o@3~R&dNX>R3Jx$C;BJoylSZXDFXD-4;zL^Ex5T#P)(=y2d+lf-J@gCiGC<MUmP;zxjHuK-ItXj+5qxXDpLSfQd&vp7++9e>SYyLC5!l$ed6V5w5GP2jgSPnPR~yKz6w2h9zmv<~><ltoa5EE{`mbfYKAx%4jUqlyqj%5Ct6b2XEQr(~*j2HAiDrxdBUrw1AiPz#F^`Fnu-abwXru@F?f!HrN}Qtksolx(C4J2CPVH`T5!L_FCQzxw7AKT66f3c+@7ZUD{ChnKei(!PEC@y#iMd1dd{D-?jtIz<agVXE;K@kJd!<&gv_iK4P|K%_Gug)$8FwG<nB67L)VJGqlJOxyl)>j^Jhsdd22JZ5qpNUfX3h@TR&eGSZqz=>Z;6h}aRrqH{lUz%{E?8T^@(IJY^OG4XHE{nTHPwFXM;?@-R5q})Pe%s!*Qa87mS+SzG5%X29pF-b2lWzL|4x8I(A_S+*bY9J&?VQ+PBd<dUnI3gK|V@&nj<FRWj#Iu?pqlv)cIE3;mFxJOAKsY00xX3|!ZEjRo)+rJrOT_P*W!U}x5+5!~uju3$%CE>3;*_&-{@W4@Vs^(BGH#zy33lo1%R|A1cd*0iqo-l_p`5!Q!&t$eI2=fqjjW{W&J%x<&Llf4uQu?cXI{}nh4p3Z_9T$yf~+_p-e67N<tSWM_N$dL!nxnZW}v<GAZL`@I&^PouyV=e226es?p)dQK!q&ae%E-Kb<uj*mNSTHdz+9p-I7jok@G0wZMvtQO?Tug!DI@|t<(Hx9K}K?%Qi?)Y+~Y6em$pBPM*%aV7Y=5DZc^>#AM(G_FiV_SlXzvojk*8!hg*Fj&5PnV6`Ia9`Jg$y8!d#6P+Y0vV}Cd@6*dD=bZ)wzjW?>t3B4CtSlT_R#UUA4*d>{@D`cF$aj}D{9=j4ceu9cWW>G<Q#)fcR$-yFk@?NycuCoX8#0bBTa6AGG^_wgL*p=PJ2PuJBXHSds1$3FyJtqpQm*`=8vh+Qf(e|^S|d--Bl>A~%XK4Wf$3H?iNTu56R^4KxmeTcL#YVl@FLeAlk@mb7AYscbO(0bJ&$=>b}TZ9KjlZepJY=bZ*>=T!P$@Bff18%*f4|QMguoAI7Oay885q3ScbNGUOBHJa2oKPxh(a=<M|z!S5O=u6Zk^L`LaXeP+?Bnc$q1xi)VhMkn4)I8uh6_^5(iLH)IYgkukn)#tH(RDp1Ru;IL5yuy!$C&h}=F)gVuYO)OwD7XFUR5!}M2$2WCoDtrSLuAt}aA{<CE*u)%rRxFmDAqQ*jM;lJz$j<M`kyrBz$1)ZK(He-?S=eT3&)xW>HW25}%`GdVTV0xk*{B~D`G6c><R4=LnT2wQoC=+V0Ns4*4ac+3#1iC>xBJG~?kSvkWV>aTY)+D~;&)&KAKrquF#s=f5Ad{0!^SN^a(tLW&XCo4E5@eRj6T)I*jUZ@9hvu|4}Ff5R@O2R@OGT#2<B`#Fp!;!&7!i{`}dxe`*2X>f^36S%E%gOo`{Al3w5pQRAnLUEtK$uhsRCq(nivA|K6t?aH$|>UVwG3&op4tenEJ&crNg8%H7@zsQ#a~4QyP8u_VifAM-mh5)b~%iyLdF0S8nc7MSjN;Q=c8^u<7U*86;7iQT#@L^cmhFLL{N6Cdk>CB?}$9N5%>isyI=7*d`I+GhaXuJifl28*3vxd1D|Tjj-~*(Guss=_#$E)&e;lVlg=A@_pKY3Jwih80o48NObC18b*(rE$on$2bMtu|nRbna2j9vtWWh&Oe9iIbqIM8N6PQ5jnw|!GtWd=LBu6Tw8EwoES?>+2o52ni(aXLbcenfDi5OcVzrkdI`?A!}$WsdMse9V0Y#`b560rYF0_!(bV#~3BpwH7v#*z1LjuW%x7Atp2wQn;u$Gs&(I#HU}e%hMR2i;5%n-=FbB*p@{iXPs^h#s{%#h$TOV#jdh;2msCr^G^pAZBYVq*CSCqNpc)|6&$yYc4rmj1<VXnO*VA-u04i!VN*bq}HCK65D+noz%WpI+|1sOyLVM_~ItHLI>Yh$`q^11k&Yk9&HSI%n!=T@GTNg!WBz5y3r?V)5xFx|DRS{oMDsx|gfWwF5?!%;gv69YEI6wc#K^u^ziIc$V%0@<GQ4C;rmL2f`EJcVV*s&d}$F=1hk02s@~GYvy4`5hUuh!-lMUvP-4^xU!NQSlSD845w<t(podVXcU_z(am&;R2cq=791d|9lLgfOQcXS{Zp~UPRuq*EoWiC0x6SQ;a^(jfV6L?k0r4pch=^8<h^I5Hfqp8Ve5ROPj{a>{DhFLay2el=E!G<9-3i(Or-OzpTwGfsPYSuksBOEc!gV;{?>IPnkXch<~R{i(QWXiVQC)ocTc(IFNh6cPFgd9b%6BO34Cid@f8d;p0^O^PW$*0b@<bEA2h07H8kxfh3S|&(qwBe9ovGFR@XRf1*@*mK?9hN|6tf>udI$J9LF~=~nROMYa4C1`rj)TMXA{xR&oFMf1P%BL95KARz*RdGhpOY*{Y$yljG!w-7vU)r6D2bC=^opZ2s5BX-OeU?2J4oIT%6A3$X_I>f4c-ie4T#aR0#W*g<DpydDqhXXj3$AZ@dSxNdVrhw1<2nz(7+T7)NjEC2mZ5l1}GRAq4%I@d5M>EHAK}G@-XmW_>rE478DxU}F^{Flg@R8MOi%n$FOrE<m`fPK(A>+h@B}p@H*M-k~%nf1GEtnMO&sd-52`O#aMzy+JJP%y(G=E2q!kR1+lrJ`vTRf`^EywPjS6O&3<E+^(a(e&VpkN2sApj=x!1^NpZG<DN3R#~Qc6QStdlv|#ab7+Pd<w?>m~1cpi6-IH@VPU;1GD%@aRO_Gz@<BKDlPTdPGLYG^wRTIoxGa)dFB97>qEQw9hoyLkd`pc1S--QbuXu*tbJZoO0M{Gi7(r9sDIxPku!_L!K4eaK%gOoa^E!_tbfNc5xuRrjzrC+sNSXugIMZqZTs@vppQ7flrG4Ly$Vhhd~1(W5&n=qtl><^asZn*!EMR*E>w6r_~+>p_({q)V1aA%8ZsglJ^-0;=?hjJ9&UEl)M0N~o<|?71w%42yO0}hP3*EkWsHL8l>FY1biJm-%oTiMqXEI6$qSoue@n~+E*IcR`D`;Yl2_bF{|Zv7n5@+DCvZgZguiq~o$5QHMpmMJN#=g~BL95-p?C)T@^y(<*feY%wL3A%%qP~EVcY1jm4e-4arUZ01v4kTAj4~s4RV^KL62;o2J}h{!}6OyoK1`8x>YhwV3%C&9<}PJzhrkoPWAvO8>PwBCWs{)ajKn%+x{qwu$&Q$YWGsvUp)i4b`c)_m;D7f^U`WToc>PMUsB(tG{}~A9-xfDhRSR--%8q6gR0LHoXlBsxFPci5#eo^GPY*khmjqc8>gJXa;`IEXWVaZ&{_+W8GMB?=XgUdiDI4<)+0DB26hYlm}dl8`N~T?SB{vgT3hN2jue~frJng6nPqW&Wxkt>v^0BA5k+TR{Tci({=B#$-rl&>e+KN>BI7>i8#3$vnT7;OzejKQ5|b|^88w64>Z$6mVwHYQ3RpPdKAQ`^&GGdA-Wtf9-2><DJh8^Sc-db4dF+=mfRCqHbTxJ4pW7fdD?o$J<qFOB8tg(Ca#?H!r*fsZ8IEuk3Fl2SmJr?Rh5C;FBM9btgHF)y#ja6A76B`SdFa^PxX(-{pQf;mnq6ly>Nu<Btcr3&^a_m>KJiJ~?{sDMP<!!vxP0FKg$(h}v@?U+b7>*v=TTwi@#5~#a7A8i`pW7Vs*H1zy#IQt8kP67ER(4AP@#JNbn7@8$5NX38#G(30+r;xZmiMrUZ73~U9gU>OYbF_WOuzvc`te8GgT8LT%kF4YYm*%5sG(55S*QNT<lgv<^?B9*+RBgIqbPk(_h&x74i+Y3p7l?aa6~Bljg20rtQGHC-s!366n@?5z!`zEr++6vuZbccmPCx>#RTL9F#Y0VbzP5onqiaa0uD`R5l#n*Qs{r*Z{45WLKoE7Xf7_`G#ye&3Iq)d0|UtZ)?s|+6Zi@+0!RRi|5wyDL|-oX879G1zD9B^v<9Gv%m>~fSq0MJ!wG#c<$TUBREN(-FTjJW;yqQ?D-y368yEnYBtVHM%pVs4+T4LUbO8HyP0%mC;zEH@ZHUNg+}nmOer`4;&$`!bZv5E)*tS<*k~6ECf3b;%9hr`<l~#7*E2+FT!n9{?$y8@qe)w7E_)CU(S?(JVoIsjw>%ZCD)}U_#oeIo;W?!;(J}Wz6j&|5?&2BJkaJ(yzFdmWEWef1>@@}0NAWjkiLfLVGQP3X8R8TzIwe2X_F_5?&*a#gJUxAsc;-JiZbIm{MEvumhNN(6DEg^<*9|!qA7eW=Z~m}KQO?^-k+W^jb7}f$QhVn#-jEUa;a#w%f@8{!uY5Y_-qOy96mXr@zG6P3;m>nnCLJBuoNmalRUQ+U(dSGw=d7vKGrbHMUDKJSG{ZYF_PJU{O<M8|Sfe<;uJG+~=d}1LSBpc=Yr=>R8mfElRE1|Ai0Pp{ejd4Gxgm3;KJmFbsF1)%qsGc>vFmtB#Jo&!1aGnXaQ?k`dEU1Hbh(}&=${jl<-5Udi49BGabIJdyR8Be_0L0B_Ut1QzWj{*k)}(%LbDJ^v~OM7dxw7~$bq)vDdt)Lu<@Yh@gzAuZjD`5wu@e^BP&guy{Iwalujj%+2uSj4EdpN&CV2)f1iZs0G)uQ>+!?4wEh43=fXyfen)q$Eo2m|nMC&#pfeWdADRwl=+8!kY)m2Zja`35hB6K8vwlSrUlJOEVAOUvmq~cF%-I-vvDb3yKVclfh|l=*&BY6JV7*p3SMT68E$|_<HbXz}4P&FBruggNoZa8DhmKwwj0lJ|-k=j3ZI$lS*d6R^3rGG-8t=ORlFsw<-kNRseRi1~poC6WXoW;Xf>R(vR#n8<#UZ!&ygbagz@ycz&3$GSOha008dhEN4H^_A>L}J1_6EF!7+#0&a&A@^jwznmO>=g!7{Fts3UTSf=a6sE{C`G3PMf}rS~#VSsE9aT`*~=L&)(D%UXptyll>nj_)}J@<qD1Djb#ojWYz7$g!YC0EaxR+1X;eQoX$JEcCYveFXtUM_xV3IO!FB"
K288 = [1, 3, 7, 14, 24, 38, 56, 78, 104, 132, 160, 188, 214, 238, 258, 272]
K96 = [1, 2, 4, 8, 14, 22, 32, 44, 56, 68, 78, 86]

def os_cdf(n, k, x):
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    lx, l1x = math.log(x), math.log1p(-x); lg = math.lgamma(n + 1)
    ts = [lg - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lx + (n - j) * l1x for j in range(k, n + 1)]
    mx = max(ts); return math.exp(mx) * sum(math.exp(t - mx) for t in ts)

def solve_qk(n, k, alpha):
    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if os_cdf(n, k, mid) < alpha: lo = mid
        else: hi = mid
    return lo

def beta_lcb(vals, knots, alpha):
    n = len(vals); vs = sorted(vals); prev = 0.0; q = 0.0
    for k in knots:
        u = 1.0 - solve_qk(n, n - k + 1, alpha / len(knots))
        q += (1.0 - u) * (vs[k - 1] - prev); prev = vs[k - 1]
    return q

def load_rows():
    raw = zlib.decompress(base64.b85decode(CSV_B85))
    dok = int(hashlib.sha256(raw).hexdigest() == EXP_CSV_SHA)
    lines = raw.decode("utf-8").splitlines()[1:]
    rows = []
    for l in lines:
        p = l.split(",")
        rows.append((float(p[6]), int(p[8]), int(p[9])))
    return dok, rows

def eval_panel():
    dok, rows = load_rows()
    R2s = [r[0] for r in rows]; ps = [r[1] / DEN for r in rows]
    gs_f = [1.0 - math.exp(-FAC_F88 * R2s[i] * ps[i]) for i in range(288)]
    gs_n = [1.0 - math.exp(-FAC_NEW * R2s[i] * ps[i]) for i in range(288)]
    cb = [[-math.log2(R2s[i] * ps[i]) for i in range(c*96, (c+1)*96)] for c in range(3)]
    ms = [sum(c)/96.0 for c in cb]; vs = [sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)]
    mg = sum(ms)/3.0
    af = (sum(96.0*(m-mg)**2 for m in ms)/2.0) / (sum(95.0*v for v in vs)/285.0)
    t90 = max(abs(ms[i]-ms[j]) + 1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1, 3))
    qb_10 = beta_lcb(gs_f, K288, 0.001)
    qb_99 = beta_lcb(gs_f, K288, 0.01)
    qs_99 = sum(beta_lcb(gs_f[c*96:(c+1)*96], K96, 0.01/3.0) for c in range(3)) / 3.0
    qu_99 = beta_lcb(gs_f[192:288], K96, 0.01)
    d10 = 1.0 - 0.001**(1.0/288.0)
    mr, mp = sum(R2s)/288.0, sum(ps)/288.0
    vr = sum((x-mr)**2 for x in R2s)/287.0; vp = sum((x-mp)**2 for x in ps)/287.0
    pr_cs = max(0.0, (mr - 2.593*math.sqrt(vr/288.0))*(mp - 2.593*math.sqrt(vp/288.0)) - 1.3225*math.sqrt(vr*vp))
    cs_1f = -math.expm1(-LAM_F88*(1.0 - math.exp(-FAC_F88*pr_cs))) - 5e-5
    r_pear = sum((R2s[i]-mr)*(ps[i]-mp) for i in range(288)) / math.sqrt(sum((x-mr)**2 for x in R2s)*sum((x-mp)**2 for x in ps))
    bonf_new_lb = -math.expm1(-LAM_NEW * C_RATIO * qb_10) - 5e-5
    bonf_new_dir = -math.expm1(-LAM_NEW * beta_lcb(gs_n, K288, 0.001)) - 5e-5
    return rows, {
        "prov_ok": 288 if dok else 0, "panel_digest_ok": dok,
        "anova_f": round(af, 4), "tost90_max_b": round(t90, 6),
        "bonf10_beta16_1f": round(-math.expm1(-LAM_F88*qb_10)-5e-5, 6),
        "beta16_99_1f": round(-math.expm1(-LAM_F88*qb_99)-5e-5, 6),
        "strat_beta_99_1f": round(-math.expm1(-LAM_F88*qs_99)-5e-5, 6),
        "u2_beta_99_1f": round(-math.expm1(-LAM_F88*qu_99)-5e-5, 6),
        "bonf10_os_1f": round(-math.expm1(-LAM_F88*(1.0-d10)*min(gs_f))-5e-5, 6),
        "cs_floor_1f": round(cs_1f, 6),
        "pearson_r": round(r_pear, 6),
        "mvt_c_ge_9_13": int(MAC_NEW*13 >= MAC_F88*9),
        "bonf10_new_mvt_lb": round(bonf_new_lb, 6),
        "bonf10_new_direct": round(bonf_new_dir, 6),
        "beats_039": int(bonf_new_lb > 0.39 and bonf_new_dir > 0.39),
        "complete": 1,
    }

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    rows, obs0 = eval_panel(); out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        if ti == 0:
            obs = obs0
        else:
            h = hashlib.sha256(sb + b"H6-MVT" + struct.pack(">Q", ti)).digest()
            idx0, idx1 = struct.unpack_from("<II", h, 0)
            i0, i1 = idx0 % 288, idx1 % 288
            ok_mvt = 0; min_rat = 1e9
            for ii in (i0, i1):
                pr = rows[ii][0] * (rows[ii][1] / DEN)
                gf = 1.0 - math.exp(-FAC_F88 * pr); gn = 1.0 - math.exp(-FAC_NEW * pr)
                rat = gn / gf
                if rat < min_rat: min_rat = rat
                if gn + 1e-18 >= C_RATIO * gf: ok_mvt += 1
            obs = {"core_a": i0, "core_b": i1, "mvt_ok": ok_mvt, "min_ratio": round(min_rat, 6),
                    "f25_a": rows[i0][2], "r40_a": rows[i0][1], "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
