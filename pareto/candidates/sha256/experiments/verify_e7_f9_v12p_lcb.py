"""E7_H941 v14 (charged cap-sel, strict raw-op/mux4_byte_8b, short _R1B, bl R12+late cp21..31+fused Dg(cp,ot)+bit27 FA, AppC ab=11 2x): B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*; holdout_nonce_present=0."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|q-b`S1o&0Sc4w#8J&8Q+S_ZG(pmZcPWXrT>#rA<nX9i&R5xtnwEl*{x-at@4)?$ZB<KT7n1T@1Qz#AaAj$t)7S%Rr5wny@>-&7Rp4|M^QtUxc^1a%b16&I<M1-eB|3c#HCzMO<39*hSj_7C>=|$lbD`lTufhxu2T)D&BUQgf7j|>9TAn;`=>j4ofKtkI?I<S|l8biGU#h`a^muO|O5Z}DlsW@qtoo`6b~z?q@*b0wdm=lOzsI3Eod@=yh3W;UZo3NA+##U4F7jW)xtGjF-7rYF2Qp6A-@`U(_qKAvRhhD?Z4})=bvKTT?1YjvAmB*8tgmY}Xeh9b;tKgXsK_2~Xx9udQ#Lth<iPnD6L9SOh^Tm(ro9o#9Ge3l&xiW6B<8oQ8Jf#-Xk~P4iY9qAY<h_kIlSJ<GHHK4-X}hcH-B{9f#b}O!$08bIWQM54tBtTIHhkS<4VfuOeTb5N+eTN*LF*CdUz7|o#%1L)7Mn?045K)=j=!{x%#dch;rPL@m_EuX6)5M?^_-c08~NqO~aGgM+7-HndGtfGm-corad+Io*zA3Ene>|852I!uicGTnM?fo^yG~$4-V%ju6MmYNrWoKIfv02b+>y}-2?`a6;qDH(Z7m4VYGsUQ%rs0vrx#IBF0MDTl~RIw-YSJvhGrcDLdx!x%90?47gH(Retl~Iw~hQ6sI;CJ%5E?;Gn_ns)qe6TG${e@F6m_s}{mc7O}V5%ucOz)2~g+Fh8<j?$k{Le(1bi!nG{oAw~RwkRE|s^TJ_(N#UCN!<59G<A4J|N5RDu6{V3tM!^O7FyA&k7iNK!C9O62RrmWu=gqd=<8A4jiaR=I_Okmr5zZCXpcO=iKTBrTUZehc(W|Ib{n#Q=rTO(|asqn!?XScZz);$(u)0V=Y~FPpf}nQ57Dc|kCFRtS%O=lES#@_<H(mE~UE>e%6i7EJ?r7NQvf~Wf;jjA~VXV=Zgf)nw!wNAPl0TDXQvqlnxI%Y}KugpGUqkAsjVL2q9{{m!9};~3w8A>VS%<Nfc$Rq*!$o%^vQHiPg8MTa+!2y0{hn_Gpu`I^@K}67QRDPrf;znB&j2sBbvNO1qq8y&-&cEy5fS_+{X`?9{BSaV>jUI*8;2H{F?>v=ED-twwobLx)_l&zx|-*K9-j7vSEi&Sg7Drne-6RvmpzSr%cNC{jF3s>a1epVLJD8*V0Mk$D6{3btlHZJ2vWMErNp(bHHF3BFB_#dvZNZ>Gyk*T5$ZHSGzg~pZ|wGFx-YO}CnlrCJ`-h%@EJZsU8T9Cqm$8M+^>CeL$;c)ANj073g0er5`Er@ZYJGWAUtuN!+v3eRx>7ooow@@L7=;FClkW@^hW?=f7z0;lWYbdqi{fW<df6^xG9kZhO~ujv@nhAig|CnEcXLH!mm#e1O{2p9cH$F!i@{QmEg%sy$q}nZ+9vaP;lB&Kq>_X_Bsza?9-@lX+sX`e`H0jSb7k5V-iKsY5<|}Vi=b2F94cYXLo_O%P7f@d|3XM4C>|YYdJ7t5gD%Og~p2quvq7j)Oz0m0LC6s4w>tZUj4|BA}~`}oA>WxyqY<?pQ)eWcov5(KfaX~_A}T}@d}Rro%I1S3|M#McX=Em!EhRp67rqLmU!Lj5)iB~^JJD$?q*rX$IDTLx9d*$$dVvjb+4+z34k-CdWnb&SZXti^jlq*J@Ctq*(Z>f)y~mH*J-%oK)!RxAf@Khe8s^xzIm>5+!{P4frj9=9`)7}Zm42C7$E2VB~=1bwr{SKIZM;$zg|UZ;y;YwzYJK_`Lezedp`l7*G=u7sP$GluA+Ml3&J?gh83<KmNEv)2jrJg3{Zu<7xhvVy$S;<wbg?)e#J}=iWQi&Pg(uPZSx3zZ9o;FhVg#%>y~Q*=T5_s^YJ0J%!yt$)GEC);Q?QQfw%}KjBc_x3O7-D5wQ*nJU0xjV$+YutfMWG4)`#@)TfTbWM*vk^7oNZV&6gMo^A$lFS}Uu{aRUh@iJ)cVC8*0mTade?9PeIX2ln1fLkxbeL<qW^x|lE(Q+dq`2kmX(w(H0W5NXw73^Rcxjs4ucG^~zy4Y{el?PwWQnlT?uGPxHGzGGIn1efw;D>2NqL6PU?ODdG{h;DE7>P~oYr1`${zi+`n-C-Ala}+6Fs>E_L}?=4h#vprDf>m*nLcD{l8VPW;Nr`EOf|z4KQA=c;;u;&JbzrNZxP{2Y2wxqd8!A>`nt)SY}YC=Y7SJWINpi{8Q(yM=$YG0H;f>hnDAuRd?dT%<sQb${u;Q$p#izgeYa4@=u<<_Q|6}N#FnMRxPiBM$FD1MEpF~yM$a@w{&tNHYu|#FKn17>jtuS<YYA+Zl)vcv;<)9+9@0iF&=6cvfJ8adW*d=iwZLagr`};(ZUEqWx?~X!kL4N6?cd*0iu=)JH`pYDgpg<~MF0Nfn&Y9Vvp7>g9ed3@^X_BzjiIp5S*A4>xo;ATmal5iC&GvmE$RD~o2*fVJr1tHp3n90iscikR+PN9jZTy4v}2qpCPdHT^wl<3(Rr($=uVJbIBZmu@RrJoqpZm9MUpr+B2au<<v_HNnpB1XF)USMZ+Eqvkfu(d9ZCdPt)1jh@G+tUa5@K*@~Ljh(M9$Hr}CAm_?E4jT_ZJ?6NPR)*B0*DtD*U$k&fJfqE>aH|3xbq7=^IlrBuBu_V+yVP8dMsZ5Scy`AIVV>jXkgXDXU?VLH~YuM~_aT<Rzq(yD~{B7-s=PTw2xuIiP}od||+WW3@!@GI|7!LL!9)H6fy@*%E<3N@LlPBqQHofCd;j7+S`y$3>4u*WI?&zNtZd8vw~HuNq6BX#)fP3J85IinS^m15r#rbbtawP6vU`%B+=mW~z1)Hov(^hDh1BVl@7E8f|3;3N^i_tV}IC_N@d@5}Sibm9tB-k?&&o!|>QQ34j<)&mB$MS{gU-RX(Y+64c0;++*#XBGVV0SgTQSa;`g-)i0S&Cq_3sV4A-QzosGn6#{ui@L}e7`T-#{I)cEy=h3&;wF5%vj3S+FMS&=)m?KaK}3I@{U%u%4pRBnwzp)6?<;`us_hY>ch4|$3%bfY_L_K(V(UuY!Iu2)bz0`4d^o|72cw&nB7n?67&{Y$Y4m9XnUY^MWb`-$W!tIilqG<7#Rf_di1tzquEBF$gPngxU5nREi5!C8PG+Deh^DHWjD|&D>Qz5H?}6NrdUdX>1JGSWDpd53fUVW3tr;^@-NX?}o?cUe5+R!{mbnVR{ALd#OvoqAjDYcy^)mKQk8TmnSUyQ!JDbb*8$5ZOnHr$6*2tau6V;Qxb5aU8pjp@hzA|^|8NijrT$s_&Y;M;Y!(V#5%Zg@Ju1H{P3?C=yBgn+u4~T7s`2;>ZvDU7j?|xx~30B;To#AiRlX?GeuR3O#g;0EG^C|ZllFqmSgcW=B#xc7@aUM-&2-LCR7c+xp&WgGM9So~pcKA&~ghyWk-CsK}W}%hyBzF1s7QlqQwgJW5)cIMbK~exujk@Lf0C=twq=$qYOQzn;?FqO&fg$r@k`4F)NgP@!*T*~+moLY$1WFw=p#|)JluuW?%V5iSZ!ad+piL&hg!?K&fq|G5vhfM-SSgxIuJNmF_S&4m=5`_I@`1{*znC2VrU;!d_CFFTDD4e?pmI@9NrJE~P3fzp77ObVx*<brzOJuLuwqfX{eOr=l%1C@0jrok$~4K>@uu%kb*|_lM7l=a`K0*%v6d=KZdAOl2B$Pt$--`VY&{YyF41W;Mql4fOSHn;%F>Re5L_@&_Y<_@(l*S_Yb>IV?k#;=%2GzUo`2J_<wikn+PKc*nI~+WPYRgbF&YkGX<>nt)%*-n5gnt>mYT=r1OR!GYx#Jkvx!@gZEKMdVdDpP#>~RP{KMjJ2`nWbUZU^ytLCCx^7m9OVLU<H<&;F}<UFZ<3=jQ)$MO=L6GIosWE}B;lkdZgmjFSrLfL65sg&%L1;%U72#U@X<JU{?;}>@=IaNh@1=Kd-AK5TAA%33Fojc2{W*>_^-tCp~dsN%tjfi>Gcs^^vOZ4=J=`7VNjD#gT;Xu+DoA(>gU+b2>PItbY4w1nQ`ALVA&K&@Ipfu{|fyMHUrxtO@`)C-yt~tmre$ia9ts#@C)x{@dI7@E%+R`dn%|aKNvcjX6L2MZRYx91mu@^617-ozbbIIpt72c?gTE7Y+COv|~ntdvDY$515^k$4z1~9LrW{zhZCDBzZgJFN|XWh)KhY3=}{%AD?c{&{vS$9e)#GurhV|w3KotuL#c{Fy&FJ>a7H^(U<hgH$arOtIlh!He3*St@6NauK4b^<^|dNK9Wr)p_kdB}d{BeQ@h9;eYSk2Y4M`*t8G<^e$RW;5<B&jhoUFK<3fPG4hVAf&-5GO9mg;kE|+lC2D^KFyEEe7XY!gnmB$)Q&+xaaOhBck6njDeO36?=>7<+jf3V8zw*?ccU<~a&YwubCq`w^VLyz9$J1f9d@vX?!GFIl9CdU^oKCHHIA7f6y~IDV+Pq2dZULqf3%X;UtW4f1ym^U8Qak2N3>EiKG6!BuDXvzzMC||M1lG&BZ3AOdjoGZx^Um<H3L$ly9E!VG_VfbS?%|7C0WqQ^h>Ch&hN*O+<be}?{te?Nrh8|(TfKc&jU<7Xp)xBd?=-{Ul?idn_1H^_-SiqeHbpKjGR;`YI37eEF|U?FtJ+@70q}msYTVgsyz<4a|9SK_3(Mom~AiL)KbMwxw8W8G^^vkkZI07O&)Mqx)7`~fGm}`6JlNKs6ODF|GvgVMq${uK%|YNBbD(FaLrnU_%?T~<)oeaPuY~`2b}YVFJAt!4TLnC{Y77nL60E&O3D0JW*5+MMn7E1KN`tngq%_N!W)u#{D5*VuEEpFxwI)aS~i{_(MjP)Z=O*nfvRYzDyhx*w9aTqD;XQhJ4|^+cv_B(oBVP!yAUeK(dl@`9B~rrb8f@qkB_W~e)blP@DNAdU~!k=y?{EAx1gSryK+sI&v&`5LFtbrx$BHKK3SZXuUMhcCXz3Zk9A#ZKbT|uHN3V}EFS^4#{*@#*+YUAQoE-_0(?!<K-90yCE>`mO!KlI*`ii{*-GiGG<jyeOVgAw()URS*6ige1+3qZYu5V-Mbw!ZB3JBU|13J-9a#pkgf!K-8&A}jRO2#+oiDC?-r{$T0HIF3qUKW>oyibdc())c5WmSabC*c3X7!C#U$<J24hYn&PJ)x^4aB=|Pm0Q?xU9C4ucp|!qb<=P+9}N9U&{OH2|H4rJ?XMmMQ_5wJY$Mv(Lz(IYSx&OZylGiecnK*%gl8!%eh(-U^7*oBgmU}8wepLaro{F<5fFx{-xN}C<mnS75=4|g4zJCMEM5E-lGNa&wkpUkx~l2q}>wYU+aT5OeqD0qul}ywKpm<+mnQ8i(&=0$HTLwv{eIfH1j@<DyN1RuBXg&NyyYz*EEI@G#uyeUVk7+V=6|DW3TVMrS7tZg+Xgp&KyXC_wO8o3lTN?Gdp@Rj+##pRp-GRHi4%fq|0+Z?Vig-<J05WfyGvLyjlraR6AS7v}A~ut)6Q#rTq2~Y*>0e@`D%HMSvC<+5uPX%;f`6!N477Q1?9rn6xfql?97S7(Fvsu-&q}lN{@fAglLX>Z@Sjd-)s*os2ySEJh7`+5K3o@XobQjCf;{0<g{{r)ZvBE<fD6aKJVZ5$kf9**hv>Ic0o>O{_5X9M8&2Z)h9o93Un6`vFdVvwqT_LlyQ>RTgAQNM~))%Xd8dLwsgjl>~VPGZ(ir@*l1KcvGB9TS#1CPS$Um_y4<PWu1^Gc|#1f?yY1-tkBg$q4A_}+@D;v(_WOmAP()LO7!U|>9i_1i@?B{PRvwQlEq`Nn|IrBnh*=8AlF21Ue{guxvyQIM%@7TWkl0X=B5rR#c7l_vTwDULf<t6iT!(l>w|~o4wuMbt;;KyrR>CPthscdG<4Q@CTsSi_w|L#ABL0E@9)KvE=(S1P~%$&Xw6jFO0+>o$Hao%+w^4Ew5LBJGA6`Wpv4-pExkxpAbpOePLB;~Hi6<fR>N*fOLtFwO`EaY%1DO+mZ}AbU&=WJzfVD!6avv<+CV40UA>)b7R&L7lZZM0W?kG;5G(sj;Xr*u7cK}&liYr~ffZtoSPl%;fI>dP425Bw`R+V2+4AHib({*8`kFe<1YNgcxHB?u-x9TH$kaLWg9Ic1?L)2`se`=#?P5RcC|H9#Q*o#Adf)xK9BvY495*O@NLPnV6SP-EHe{y=+q%b28|pwQn7xzdE9h<1`ehWx-q-}0tO~JGTF!wZd-WB-Kgv=LH3oWDKx?Zs+V{h09b{nt*R20k%Qv5#b;V2o%sa8RD~JVeodq}QN|<Id1p6MV45y}ZG0TKyNPyJe`ojPGp2A3t7;DmFN!yiC{TsjK&?&pxdx0X@TzO{VipQyDW|d8fEp31K`fG!4Gl0X;3ETf^(rv>p-^`Sae5q$=o_mTDLRtH-Y(a=NP@`haTocVaI<)m9@b&t23I}(acZ6>OwK%_?z%&9%GLEw@Y-Mza4B<*5ByN^N;P|EQg~VQ=|3r;-N1B4}js{~pX&cFwUJ0!X6?z<*55rDtVlE2)c0YzM<VssKPPNOw<Uj**8BihEPNNiF@lF6ol|}D8eoLV$R=YSwtO@OP+>#LiC{>o@1{8uoD*WRET*r2$d{J<S&FdLwdA8manC>cLc{3@eIho=sp2~;gm*LzOE^V{xmdKPG116{J2ve9acW(0s9;)ly+mm?n?+&>qE5BEqn4bL!u^=smrl#o;7!-O!3Dq!nD&yuL*vjfv?Z#y@1Ih@ocRUgz?nsIPsI=Hww%VagBsZ?xzn7@9W@CmuSnwjY#m?A<IemDi?x1xQGSqo`&@|F_j4^Yum=Wg%MFPqkcnG8d+G(N;H4r=Hvp9wzzJs#(BJ3AMx_#ymY(@`MS1@kNUCab8q_&<lB%n)3$nF1kRX72P*rve^RsZIEYuhQe9Lktlfn(5nK!BxOlrJIw-dgmlJw68N6hLaj!*4*ehxn)Diyn)o2B_CK?<+2b>|_YZ%hB!oxaILO1*-Wr;>+(T_k@ds+W2C^#BAMV^t4!U#J_h?_quSN$*RqT@XZPFyDXyfyJ1f9cOpe067fxSharC{+OqsN?y^3*s~Ie#fT+(yu79Kxzz4b+5kUhl4OeuWdWJpoPhb(FDgCzjYDk&X!m>s6UlW9hKFxAlqS9jE2q_sO(=*|^e!+TK6Y#Q)H*41*DIk61fN<I}=kV}OP<yU<f*Ckv?BXDSZmUe}G$lqVyP|qy4%X0e?kMH58CR^>=YRe=*=Z%anF+6cs7{1chBlSInQ=h2R$UeF48&$L-p2P}2}5F!oG!jlEDUM={};WecV#kr^o~>~iSDDFiU?W#P|>J?PCZW*unC1oN<`H7j5cB5MM%zT?hX?8M=;3Sa7IF^km+BD+ILI{y!omQcm{sf8M?R9Vhu<6j=x8Z+4_9g9t=gCn8UCPF>R4$NTD34OFg+61ZQgg6zyZ!%N)I@PRcNFc>WuNy+fgb=u6feLp++)5-jvqA7l)u{-aiH@m)f#V@PtsIbZ@6K$A{N2h0IAF8LUtDRx;!<ALMsNlYHJe8N2w{5Sbu!%9Ge#jtBftM(ajB*AHwj1m`6o{>WX6C}*`_yfpJ$b=Xney*2!nrxGZS<xgS7n<p2!|q^8zD5Lg$;a{}og!}!*>KpE^i~){yPVY3`NR)Y`%jSra~u!a03)3TZO7MSwWEBY(>!b5cU<@`Z5#jI7UJ0'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4901,2048,264
BWC,TGTC,BPR,EXG,GW,CT=481252632702,64,6546010504312343815289217,26094,23758091843277485,"77.357886442058"
H941_NC,H941_G=8922,2976
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="3ee930139318500e8eebfa456f03d005a33f94816f22e10b885a30eb5547404e","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"lcb_m_exact":lo_m,"adds_statistical_power":0,"holdout_nonce_present":0,"all_ok":ok}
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
