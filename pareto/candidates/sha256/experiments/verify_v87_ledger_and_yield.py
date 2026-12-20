from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,lzma,struct,sys
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,2200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;184o`&|Gn;J{clv;*L<S&T%%5+$8$QY;C7ROb>A4Qs7>(7!-?-I>cDw4FTL1>+3y>NHHU`6L=RBhnBr80p`jHqP9c))L;Z_y*bQC_3!;Mwp)Ofx#Bus8UP5gcih#74nG&79u#l*v^J<{-m+fekzDwsS%j54qrqAV_@o=U1%G8_Zm!gE<Dpp;XP#`&c#;@4!dTzX&J39(Kc-a6(i$+99s&5@6G6w0bza=ax0V<Uc5*RFl*kpT9eS975l+aSUajFr-dllif0o#^sg?1zK`hCoYD5k0L<*ePCxC|d_gLZYWuRRM86;+wH%8=h;6zXiPc)U#dWdg&ezj0w1Ij&sPf-Ye|>Pq`7b}$S;S~hkB9P$MhBGB;<kNzzjiwQI(Hq8Oxq^Qx`OtvE&+bP+CDZ2Npx&uuRO0stAyy8aK)7j$V<wcYBO#5xiAI|Txh1#4SPFR1Go@e!VH}or(PeNUYNaeFKE$IF+H*c+;9!}7pxDl|4j!<2iV@rs*kHYFA)>=yDfJ<^vi5E<HB)}2N<D^490UnGUwb5EcDG_ae>;ged52~4tXBc$uFeXRpjBGBa{Kbuje}C6?HzmXv%LB-wZqT@H`i)AnRcW#pn${D!n#Gi~7&upgnSY5&7-@`%SoU0%wJ`e0;hI<IabEvz_welFiiCGs(F1d$8NsIPl3`ZR3gxSP$Fq>q$mI5(fs7l7ntt39G|G=3z9ndJ}9-n9AOmyB<9%hbzm$dK*_Gu@SX){Ony})OKUxSW^^1ZFRXVW%&F!U`hm*2DOgtyO@hp-hr@rrqKNM-?5+*OkHFR=={upQ};ytLLl-LVMP~gkR<A`ebd_E{<T2KR}uPr$$o8xBc3q8osbWR5fpLh%sSqnPUTvfJsAVbaD_1=@+xAoQWmL%ap=_?>SFhyo68$DV_CaPGo2j%w|oQJ7OqEIq=&3tGc(g@{78m6nkFm^;dgK|^;Rx%@q${g^9CNeMqC3g6mJIZmvwm<P3>y#!)FMLoZoDwN_;*;CGAQY{nlv|)qjgFpGqUvvFz>N$Kl`{wgXqQpkFkWMzk{Hz`%+?&C*;c=cldzGcQAGb76lW4~CB{Y0<P`!x;W$wJc)n9Re_o7OxRDS=|qP_K1JCCOhnWI>d~No$tue*xhG_R&TVmGXxn2a;XN@CVq;HH;02tt{PzN^-=x|B|HPdZ-8hEFJze#W9|&|fIgp0{YMKvBD|9ctq0IZ2>R9@@K1am*0h+1gxsDJDF2<eL_6mw1XPYlxsPu7xyYK{FIE2n$S=wGq_MwJo`#t&tD!#<q^ps*$?fBVYTy6>MwSJww6(T500EZ>l^*~AJWQf)vBYQl0ssI200dcD"
FM=[[2,768,256,16],[4,0,1,100522],[4,0,1,100522],[4,0,1,31622],[24,0,1,598522],[64,0,1,81022],[8,320,0,8],[8,96,0,64]]
PE={"1:select":3,"32:ctz":1,"32:equal":1843932,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":1515436285,"1:or":2405336681,"1:xor":3979820723,"8:add":3739944,"8:equal":393232,"8:unsigned_compare":98304,"16:add":2668304,"32:add":37548852,"32:and":79802336,"32:subtract":16138003,"32:unsigned_compare":475022,"32:xor":273001532,"16:equal":150127,"16:subtract":150127,"64:select":73728,"8:and":196586606,"8:xor":599434636,"16:and":323982500,"16:or":342395508,"16:xor":830148500,"32:or":27095516,"32:select":168,"32:not_equal":8800,"8:subtract":3789774,"64:and":20409052,"64:or":4861816,"64:xor":51400020,"8:or":65401308,"8:not_equal":1113000}
BC,B_PRE_ROWS=72764578623,233489716147583165325687552
PT=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-84")
LAM=-Decimal("0.61").ln()
GW=4893500110568456560
CT="82.318824169759"
WB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;2-}S7+nBzvQ%ZX5rGb4u^p0~jtgLS7WXSak<7B$W}-AQqLQ-@#n$cAg^G-vmUcY6y*%wb_7Vc+Q9FQXLF{<6Y@GPhRJYtSV82Rc!K`h%0Bvgj_U>)grrLgAvq29@#B|j#I#j0q_?&?ysGSMlKL)w5ty7G&PE`FeWn5a}EM1O2B~=lI!TPKGR%?}t*sp0mopv2Z-A>@U$%?<F;K0iF`<m6Fb3d>rYhkPd-)w-qH3;W>kprxRD`-*67|;A+uC&HZo1SY+d-#zqM=lm1*oU#}pi3VKc@QO2U+M~Sy(Z(|1@@~;16FUzneMufg$IlzF@rwxaLvz(VAliDs+m@?^CZ?4U^I!0!Hq1(j_Z-%vE5JKGuXGd<sc1Hjr(}im?LQtZo^#4+3ETo^d?z)yP@w@`S@N<silxIT%D1Yfz-pg1w@pw?)QWfz3nNoU{&Ot(EvQ+SletHnL5d@y^|aMq$i9Q9IN?h_*uCN^B<ag*cC?4N$lRI4~|PE>Vc=NG2R@$mD)k3UO-xC^PkR{e2c|2Q>sMyznr`N>R8?w9mOPEnA!kXawv5gAUb8+>O5m+_ACQP)ybMzIh^97tH&@VmM2PFLin%j;v9IahvFCMAE$6y=D_Q>3qLr5$k{|2CZ&}jr+5;YE<|b0?(BEb71I1|F1-BB>&=uld5ZNSblad#XY{_anxN2eYw`I=6m6nCAPu|iQT1{BV>g3NG4P}e*A`-ijsd}}kGXrPe(d28yVXNr*ULoE=I10Iht^Qca$G$>#u+6U?6bH+g+BRiCO-lxtA6Od$5dNXsedBU^$p1~<(+#)Jqn4Qjc3{u6e(G~3UwpDF=m(f+{QAT1Q_)U?zAIl=)S{i<~?a6(Lg7^5943RGFhEhBUPK5-7W>pbk<|(PzVmFJFCGAYf;z%Nk7aSbi+o)aZ!k!)sNitEr(%+EgT&s&l~Cp^_MT5^~?T~e+x!SK{%|sLaWv#>`<AjK7#q~W{2B07*w!4<{m6WLeF)`gofoLccotVQYaM1{&kYXx#1JY1W4sZ=6J2*Ehn+hiuK`}l6)G#j&Q)XvJ|u1q#P~l6T2xAI#wD9;T)aWJ!j3cO;hFX;C~$Y32zP{V#AZH*R%3CkN#5xh7-EB9w)Ns_ce}e&WBdckKSAds=3veCHbu#r874MJDX9E&2GazujGN9_H-ukW!Zg4c){__ySCB<B$aR@&`)zr?SXjoL|pqUTnq{(Y^bdE(XcZ#y;d^YK)YQkmdoo;rtLr%A!kSf9FnSiC>1{<5P<_Gr)QbMe<9SP-CAz5JcY08kQDUbS^MxvnMH4iTF*m^X8Z6@J~}x02-bylvp%^JYX#@?q-x0Pf5!^GK_qkj^8FXcF_>Tq;;+HG^w<~O2Rl6{_}$UNW<f%d8RJx!NLAawIJb#ZKu<n4V6WI0yG$dgR_xbTrO~RVt`doRGH7PCyf_{}`)eZ5-{f|RaO1)mO#m%CbSca0WA$@JUV{p1@#R1`G@wW&N$3Kgx~?)y9+Bx`wZ_(Pw8W~SN!?hwPZjD94W5X@HS4^*mhVzZ88tW+_yThfN~hgJJ+trAp17yzt@}b*RG5}R#`H(Z>f|RKm?-vBaUbbbz$_+Fj#l+M3%rRI!_Afa%!iX<K15^SIw(b^^lsOMBR96N1HEsyw7YjbI7rp@M^a*C@tn1QH1Y9}Pi?1wKJO5PF({FEgeJ|P7B#zAtb_sld_CW~x5Ak$@K?u8vvxLPrXj)ZxX`_l|4%trS_h3hdAUej!uh%2Ejhr@nd!GHPVSosxLerG!;)jG{M)Go!`h;AtkTCuDYNZBPI~w;%=$@k6dwJ!NcQ9l<zEI)8w=sn5vHNCNx6_*D@WIb|0rsKDkr;{h6M)e(;jttJnSqi7Pb>~F+@_q_?12r;yNUN-HhOaxuM=%7$e#kNF}8|+ps4A2DEC6aWC-ng^17$f_EJSiqgWxZ<w0LWjJx^MK_b;@Mp1a-=wzf)jnvDPE3IjGZ4%;$t{w80+5(0&}v)co%LGJZ<BXp2@~Tu)LjXOFj>uqM#F-w>r0^qYY}6<Y%SVPVH3SEn}eIIzn+WvTJcT^XYZh*wHbozyJYp3E%)$Hi{AemI`CaV6JE|E>7+hhtUp=Mj%Hl@KCQQr;1{(C^CEKhc8~aqFys8|PZhIzbsNK1AYcnU&teR5@+o=Baj>yLtEm{Gs5I%Ni<z;}JpuwGkaK&QVM*urFHa1G;qwws)m3fm#v5ktbGJi_7@rluEtC!meXP{7e=?318<q=S<M$@-*83px&71@b(s5;kixbAJF<tByi^!`bYX)kqhT+br05jALe0eVFo3${;soxHsUKU=7=`AjYE)~?rl9EP{fZc0H^jB&wR+R^@Q8t%IR|l{aoUP|?tc<BOSqoqePa8@+*`1}QT;vk-fxT#>WAa&DLmdQqN*oa$4L0AbL`P*G9-I-&o{5D;wV~S+4aU0f>@2oNH)eGSSl1z-HL!CmTheG^;UaFEg4S!o&TsTI2bv7cZCBgI)JNCGM#}h|kW!JJF+Pfm&UbxEFHpDo<==8V!!it&8NJiWG)!;Qs2v<LP?2to-#me|p+!V4?Mv13_%GfdT>hD*kN|eTWnqHqrpSzn(KyzpLYiuNHDhLBKxJeCeX98^rk>@l{~th!jeQ}3fppbyoIG`Lvlz$-iDXTa7alh3S!TOi(T<9z@7M0NO=t_Lv=hjeECy^ghmk;2HhYF(?uUw+s8M$6??HV6%o(H~4%xaOjVddN(2&(^2`*PQQPw8N&#g^(P9ztmw#yihluN|Dg@aau(tq1iwM%GqOFME%k>b)7K5}@}7s_6<WM<GEsUir@Nmnsr7te;&&JDG4KuCtIC|-!Aj`*|=T;`(#2{<**FgiT5&PQDzn;8&H_L(^1Z~z1jmV`yOqcB7mlX&bs&X)wb373PgeErDUW;YVtQC=(`n;YU*{h6ZkGH56GOraLBDjDIiPj6Kq?#3?PmZ*YzUOo=sxv67>q`<2+9L)s%=&rzhA7tkVr7NGWPj_On6@u<bVM&<jTl#D<LdLAF_Ir^^(lK{rAd8-lESC;aj(ob+%f$*Pv9-HmH%0te>itN&dYSAS%*{$G4UvipDEKW}6P7oMHlP1}7z~AkB`P%?j*2eg+OJVLNChlO9m<d1`tJ|p^z|}7Pvf}B3rih^sn_>9!T=v}&xfyJQ7?w<dGijDxi@9V<LM$5=~*|vdB2xrBj-xk(y2<Hzy7J41h=!3Vv>wmKiU#_&X6_bQ2}3J+pS=iy!CCD3wwPze_*`!FddS~L<<@a-m80vEh_oj(<zv-&7Gagf}12$$hGXiOY9`_&+`MaotXxtdU^6%RdC^9isxnIE;$CHvD^*TPAronA^Smjjj7g(%q{g?w@gr?bNh4^=dyPRy3AG#tLVeGUsK^)Y20RSp9Pwy5&F(N>;f_qpS^q7p3)2+wzaEwD$G-6389Zc;Qt7ZmerPzY)z(5v@7E<?hx36a3J&~EET8u=Ukl_z0zVPYC`}Rk+Bz1V2;^B8^l7R?ut`Jtw6b!Zz8}h)q%7(7tZY5Y$+TtFbboB7q0r8HLRmifc+b)Av*pum}RtZmdR>+VNPg{=$VbNC?Zj&0$#L%%)S`5)_;N71j9QwP3aWUriKCp(#`4Xq3);q-R|9$zf&Upx*o7ZiD`GqB-jIMFnC{%G@eMrEIGu8Ca?j>1;y2{h4Fo>tN6>Y!!@|6dvW{=sQHi02d6(2Fz;wv=0Stf;FqZWr$`CBlG<Z;IW?Xsq3$;Z?E7OHrVi3?F1{;e50QOCIYu$^26{w#L8rjYuA)v}y7yYSq4LX-o&#7>INOA)SHA#*_x~eq!$_E1PJ?Zs@7QSfrj-;1ghU|}gl(NZ&vFnsWDu+o{>W5&9+cz+(klpzzI%1fy?VSG$_x2Ve$w8zi1m+6`6iimM}n55?R*JC_y}?+@qRmJ@Znq7@IY;Mp5xx4=Pof1EdmThb;UIbca!6nTpeR*8Y#466~KsLA}J~6hVKi}v)kU5(x^{Fj?`hE*bCkc558bFR3`|Gq}AIdnct7j=S8J=+$71RFawv<-vU;D)5#H?95xkke}9*EnhlEQeT#3yJDWF$($+R<rY4^E_dnYlg1e%g8+S}5A8(#nke7|nPzb1mlPe;)o;VE$jfu4>O#VcXoS$`vOKZ5d2Uoemg~R|NO(yb6R#jv;x^BcRLi35vhEty%>3svXK^qT>E)k?hj%D`(D!1ArAxTnN^EQtP*bo*%_TBCq9f4=g=|z`cwTAu?(%~MV@G%n4R$QmG8QV954o~_88Ts7B)<gT**AVZyZ&sf)T4nIep8oHVsc1?vnT3&NFd;YTRBrTnS<Rc|M0!ayx|1H;UNA^4wUHYI8#|LG#z^KqmD^CQlCj>)V(vFJ(T{`Gx7s-XWXEj9rC|AsHZ^DBfKmylvNNkau|6HT8bnLioOL=&aagi*Y=u-tI|a!1$B{Lo5A->3u<Tf!B4KpUM<{W9)ScfUm7EeS(xJ_8P^0WusvNNYr{S(C_5%`nk-Cy^DztjyhUGkW!r2ua|Fs~(=OKPaK2H+hm^H!sGsw5*L8|2vGf}=bjr^R{MIDFJoMN_DVLX%BT4nE%N1%s+`%%hDWBnS0Gc>=EP5f5IJvVHr{H6_{2};@&P&W&x{9$`*`^UNBVs4*TJK$jky=E~EVfpq~g)(`LGFCFkwHo%8?L0e10@xG5`Rn;hO1S8O-rc@E3fx7zV%`shf|aI<3HEk|3F8<g2CQRuTNqxraJXoTya1hF=+cW>m8o~q!c~P*$}H@R^zO>cTgVvhp&&nw<4epzPed_o!LfSg4^av=iWq6c^+C=)$t~bK4!d9&@9(FUhwBL=$&x1r*7sm8Ik06lf2U$o_ue7XTRHFQqg$IQ7)Fj3mqp>1j-S~&ax5+uxl!h&N^aw$1R_SZOFTsolh6j=`5Y_C5}a&boN^m?nAiclIRmB10K~H>_(kv*KPA5O&uxswd*cv8X)yA+tCI7Bq&=ZqhAtBEIqk)EB1}*xIccwd0cjc+s|fzk`t=vR$r6C)^zG?jhIBpppWNb>e+-Bk!j(-5jF2hl6)Lgbt8DxN$apD`z~xC(9KilYsNNj@b^b&nlosrHz+ge-sh6F~ge`aVsdrU#NLqQ=T*fMv2hp@5Ebcj54iR);QoJ7IZF{~LzkYMoSLUnpNvMQ9k@*Ay4%lqt0u4Ji+?k_vydgFxs$!KS?2R`|EK=4J|BgzxVUsYkoj8q3i1v0OHI-GwLtp4%vPRO!&Sds?i)km7uNBqBPJ)q&SsX_!SqkRg?-P_R@^GP0b(}%YVS-!1{$^Zl^SzI0r#)t+|HYML>sJoI3}A+^W}9bJs|ykS;c5`$g<2x9vLQ>Tym=<8nk9Y(2rnbd(cEv0%AIJjuV!yFq!N)3(xV_Dec^K$ZQR&?CDi>Z5|OvTE*wI7J>`YJrv%gnd9`#$_<^3Rnr=OZ`amu43i{ifY7z(uAR3^8G=t&u-S#_G{zmcg4H((a35_TOx^*BuqKqGy86qtDTwT9@MkJKXzj^jCRO4+GPBmuHY#e2Y;!GUbYYD=8vrW%Nxt76xOGE>uNH<+{GZaUB9md4udGVxnJz<_nnM&M|PErB*)cLld%x2)HEQQ&8Z-Xsq@#432(s24B=g1G)n>ThccPUXqLrniC)7VGhqu@A+K>~kY<~?-ynOQ5?49g>_6^xa38Wz7>F~Af!A<s6}bwaPv6si{%*0N0GpsL+!W}uQG9krabr%y-su0sWdMDd=P=AdNK4`H#g6A{l4g?y;0oiwv+0DVeN*;NL#6lPY_YDCHzF-YA=c(gm(fu{4PE)-v?oUk9ck@k1io{05WyWrnO06?z<3RP_id#61mFadHzIRZy^Q5+wf`J_aYi>y}(koMgIGtNvy-W9t~jk1gUYVuYLrpe;7GXIwgsNpPUzGV?$WQ(Dt9|$gV0m59|Hj7nyYdoKSpspB!nLDB+wll^wJwm-@erKE19|-5FkYk$is|`%(G;FiaBexAM+hDU}T=>UMXa_`j-)tTfl5UsJ%2H=%1g5n^0U$1b!w1i0$O$C&>ryagiS!F+Sd9vfX9p4LC31)7&?}5gUyr_kk?wXeNe^sFv#v&~`mZ3a(BEs8_;hjaQawfqHDPb)AKz820j1o@7%;E3KGtBl{C@JSIdFkX$wXiJpy$hgipx>bAF&4`e(R?J1Eb<<om_YWl^a)z*;J$8@@&<;^G~_ZIY01a?@cM_Gw@-uRm*z8+D5(X#iEr)sxepRm>XrSK%z0+5DIx#Qu|h=ahPLblI?h*xD=s#ukF1=>8owps93E3H0KZPw6}ke$oZ*N-w5?z0tS@*(~+&8#Mx8ZA1eu^H!pdSMts5XSy3J3j4KRD{;|zq51$w7x9^Tl#$yMJ!{DM?t{oE!ueEu}4o4bioBOwEi&?;(_dg6&q8#{h>@5a>*GrZz?4K-$+YY4AYT&tf4>Z$aKpKl2e{C^@s7uuoh0;G6Lv{E0w;|XUsQ7q5?jD5Gs&-sbcvtTRtbTD=3{9CM8~7^p*$6!=ve;diFwWK-<Fld~bT0U|qnK{bX$$QA$iC-_W)!YAgt^a`%9DU?(*xjXtY+k%0IGw{-87di(^|kjHE?xTuvCwolz0GEc)O9I+|99T(>f`t_EGbZ%Pv(NU<y^GcL1`tNerU+;n8NBc*@tz@=N=91h^%Sc(s01;^N%y=mFR+=cE3)QS!$`-I9gXg=P)WnB3}dr2L|!6Jl#6j68aHn8_}z`If!;dbv0WBM}LDs5ptUzs#DwFe=$PM*)vq?680^Ebi&UU}h%Hnd`$eoM1la<p-4SFi1qAc0ek|fR8%$+NK{rhy-5H0oe-IRSovEplO!8lRWP3x{8mE$K51eWD@<|W8Yz0Wu#K87(nIe<?t9MG818XT$;Jgk-^Ky&pt(B>o<6W*^#E+qL>*fM$PSOd=hoMAK#v<o?WzqlP5)*x`sc#I4%zSxTq+9r|r>z(o7K2970UE=wGOk{gJME@<bALw<S`-Xzo`=z}s3ivX|J{WwYJq8JpXh5nWIdz-X|9r*K5&8>+QXcycG2i8FVfx?e$^8y+faqVLl4{Dlp%?{2y9r`r2r+i+r%cEFZLndUI%)wsm1bffOR>mLhY16-f^Se7r?u03G`^nDNVF6mElPb6^WIhSo=M>U1m|08as^C!<xgnhQ_D0ghyuaY-|^_V*vzL&imYr#BZs6d{zw7#l9Pz&<-d(2g(=Q{9X;DOX(daY#WxW4ROd51jL(6(#&1?xfX&3lF=yLYSv3GubFtF7G&Jz?`H=1kEL>xh{T{MIgWC+R1>0vc(R%BQ~{PCue_WWvA_lQ1I9CX{I-2dMK63O^T#I8k9Ai`xp^ug=&j=pYwDC){h9>2Nn*Sx;;@!X6uZ@cDpjfo==#D6A8kJP$)RmZ&??j9T9K3Xz9Gm|mO>GzZL@CzP4!lwkDs-uDwF>mSApW^f<xao3kFx`Q404iR4K77%MH9<TTo*B~gjC8HaLE0jiMgAKiP5V-zxPBAk49@_-fSIW{FB?jky-e(J77(3!Lj7cTc)Q-Nl6F{~{5tIX@Rz4pZ8im*NMlUwyIw-ogroqzsCzQYblf2+Is1ijv>h`%oAR2mA2+4*;FkLm_Om8k?Ljy@$mmdCVLPG;zi6s{L$uAdzy~UHS?o>U@2HSXA0D9Jx3<TZE0+w9|28I~Z5YG*wT(P5JGe;JXFybY>FsK<SEFueI5Szz9${&;8Vbxqy<McMzA4=I&2r!u-L6IGo0r@ki!k6HQ1Iv41-^rNjXR1|6QxtfSb6q=&XJSh@B22A2Kcfk~qch_PPg?pv?zgJug4p4?i#=3xLj&|B0{$s`+pU)20uTwrEDb=07>60l-`Gv&b+Fk_k>@u1yFZ5Kd><t+*VmKgvNnW^H;!r!CZ+S=BxWX9_uT?l^D{JsM}_D_>MZu_$8MZ`2(sncxack0(tH0G#?is+4+y@g$M9bHZ$?C=ejxSDS30D<?8oqwYvOqlE@`eii+gj!ia|ZWRaI3O!+dxr0+(WY2M#fDDZC7!7R5}*ZjG)(o<&K3)T)CQ_8<92U+Zn29LFqks?TPqZL5KwHJ@yu{nOBrZa8a+7GC3y^N=ynhN&$Eph*iCOSe){=p_X!o1V9aw|<wL6Kz@1v`q~3Vpho(O_#xZ+E{A!gpJ#};0kVSsEOwMLL?E7G8=h+_q9ec;tb*DbCny-a8oy^tj#&@X$cdQnDaeBaRwm_E2fhSJQi1<GMnbDR@74(YVPrx@{9NtsF5Eb57Vp`iDqH|tpSZB#!@W8+n*v)8Q_H$4m4T1G2iexGi>xa7UmwCz%Z3t?XU#*(%=|Ov%@ahJ%fF+uQztA!VPsDo&^BhZ~ZT0vk-@jSj6fQSsIh<69j2^PZB><xp@`mCXd>4ZtnJD9~lK~x&6>Le4$@!Sv-?L&L%<tU9Qa1M#UWm<(u1J_^_ebeM=zSkbFrI0GMnw7PGcWO8|5v<&A`BbCi}Dc1qus7W5q#sndDW3kp)J*Ic2k7gI36Rqr{fzhBNg1KOl<RJkVl!e?o3!uzuKW*w5PT1a@9eHtu~McvKwG=v>qEu(;`bh7w4=d9Vc&xf>H(LD^t*q*66QW=}ZpKez}-%9g<^ziMt6V*<rm8^xAy|fBRHRl&N^Nf%Lx6aBY&WN~lZcr<IbLu6!NQr_AUs%k~#wJ52otIHc%x3e3s&^vwL<y5e%$$jyUrKn?BEOK>x_pO%wwuz`5A&EfB8W~&)s4YcA(C$$|I-agcGo_t8(6Vc`4wQj)TFz^3o-N1TYnq=Q6DyD;3dcYYZhpanUT<m={=I_4^fX%8IJmYDim9`vC;Fmz^H_xZ8*MdK+q#8yVOMvTJg#2*^V{lV=rR>1`vLQC9BW$tj_2@+|}oCj(_N-VK_?d{cnLbm^bX;cplp+Vz3M;6IRRK#MnE6#Qri{W*wy`GGNK`m;s_F6?Cur+e9bhGS@iyDbG#VefEvqhM&GhhDHh)-fh%&-`I`fjvJuqn8WCz7Vq}I(%6jm5b?B3>~VqV5pS)k(2wkr!KpUa$(XR!n}!ruKuLa8Qa~7N?Z$$&v2PtMR=crn7X@ilm%K#*ng-G>M)^XUC`yUwtP{9ZZeRaTjl~sLAEYQJrTfePamm0u5&pUSwzS&7>0kk&+1U_<cK-0S6?CAxh{YE&Jv+D>=8`S16i1-NF2;=jSPDU;E^|2Z00Fc(fIt8M0!^GwvBYQl0ssI200dcD"
WS="8fba2316886499ec731758823fb26e6c46ae16434c225b0c9805e602fc0bd0d4"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
AS="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def trial0():
 sm=json.loads(lzma.decompress(base64.b85decode(SB)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PE)
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=5*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 _b=lzma.decompress(base64.b85decode(WB));w75=tuple(75000+_b[i]+(_b[4096+i]<<8) for i in range(4096))
 raw_w=struct.pack("<4096I",*w75)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 mu=floor6(lcb_m16);ptail=Decimal(2)**PT
 def score(m):
  pw=m*ptail-P_OV
  g=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
  assert Decimal(g)*pw>=LAM
  b=g*bwin+EXIT_G+B_PRE_ROWS
  return g,ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 g1,t1=score(mu)
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==AS)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==WS and len(w75)==4096)
 ok=int(pk_ok==1 and bwin==BC and g1==GW and str(t1)==CT and adv_ok==1 and w75_ok==1 and H3[0]==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==BC),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def trial_n(seed): return {"null_trial":1}
import math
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
 for A,T,L0,H0 in (([3244,2291,426,441],[404,289,52,66],[741631,551896,717376],[1378900,1644035,1925423]),([6479,3387,452,466],[819,436,53,70],[803076,545961,747769],[1286754,1484783,1804320])):
  I=[cp99(t,a) for a,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
