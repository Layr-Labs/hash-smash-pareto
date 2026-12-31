from fractions import Fraction as _Fr
"""E7_H941 v8.7 (f9_0-only, tightened ER_*, q2+c14-q4+otloop, O=18 P=72 K17=144): 101-site ledger -> B_win, 2048 primary + 1024 holdout raw w600 exact-integer fixed-one LCB, Welch z, combined 3072-SW LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_HALF_UP,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^JQ;sl6iXnTTk$%~Sbg0gx-%?DG@}g<<-z3gTL+*{?5rkSnv1v}GmL^FOi8!VlJ^`PUfi3m~4n>k2zDek(&xm4yq#3gY@4Oy%-diQoYf03sgfpw{J&hEJaIO&5!h1-XC)<{)G}CsJbb?)51o#3d~+-lb+mZ_Rd%Ig|#99mZKyNT1glUD?M_%VL{(LMDv*6&~XvPD|fzM!>A~nLY*;bV{UvZ@+)O{;M?EzpXxYu3H2X=8M5(R9Qd3NV9VRPI_>3Jgej1R-Zns(r%WAYmF!t)47HmrKs{;4{Jy^s7IXMchHm1{(o<vZxBG%9mwqY)kiX4Z)RMbQ=52wAYt2atTW*s!2qwz$XI4lQmMlDLv+M^6StNotvBMyWT5pkwP#8|+wp2t?rtpUXFMbC4hcXFr(`iucRT5@zn2`JkiNOJ7noi9_#YDWcWkCV>M+39*(+=}PSica6!5mj`E)ZHy89N6bo>vT9$!5_b;c;w0Rx9^wvzC423%KMe4r+w{B{?BGI|`$Kfx0N>;<Z%XB)0m?<BH1Ulo<G=o01jeIo|Q`i`oIxYO*PUJ9Ag8E`ZC*hQ<fC_-caa-jCt&b#On{ThH1BA!@{{x^M&kRofy38+Mvd;*6y$3+2S%Lh%!%@TzhHa@ovvsw1PkD!o_NIih+n3#}AfNA<GprEAiPuU7hwCzuXpC&FgOfTy4+indmtdcD(a7n!>2V(Q^D_hJ7p=qKBmGI#k?#N9%&=sNR(&(e8S1|vo)g2Wu(<zZ>oB6Q1_~6kn6KSCUnsA2WkqVjz>}eL2)!o=MzaFnS!Zv~){U%DTx<sJ70bsrm4dUyoh34O32f@emU$;j7(TQ*Im;ULdCX*l~#*GquvOq0p0c~+M>yMbmDL=&9(Yqb`P{m0PNX}1L9!tvHt`J1-1d{vD0DCV!*axrTQWz+*3aOdK=7FSu+U`#d_hwbRD$odhuy}4^gYtnfYxLX@6E3g5B$YBw3%~BJT3y|B?lZE^#ybfkL3b1&SV+=2x)^t-bf!H8HEDWYCm3<=q?X}!sz+T=D{==35xQ3DF5*8uxxJ@iFCkeX4F;^XuZ$3dxzGfHIUaLnXaZ~NQLfsNXLy=s@61Qq=$dVRKGKisiQG6@8@dFw8b^3<@Y1INM9-i*ww@oT5wPbCM|_6X%x$!Ow?WE?WTN@iV&R@gCbnf2h~ILCr}g1%UIVz@t#%BC7Y)R+P)sK{8=mb%FY5-pSKA^su?t`%d67l3e6t!`{bSxS16VB}S^M7mWM`h>HB>APCaE{{I!#CB7eoUWKBZ!IYPG?OL^Whue)lzh!mPL4oDyTN69e{h%1&H(7Mz>H<`I^ku-qsTqPrG1dAH1|a$&%)RLmkLpo}eIXt2&QD4qFe;61UPj9>GbIZ9@25=eix%dlqYEubJ1KV7Pd?o-aGCa+|rOHK*Od^ZHE!!jhk`<R(r&}3xSP8jywcU%fH29w>`6YOQLH5U_Bcdm7cU5v-xFSLeS1Y_H&eXKMJ|H<9#uXJL!uf|+;ojo*t1*}*@4NLKvD&ay!$zj`fVt~+U1`&v*#I>T{z&!mYuyVgDicFMF;uR<(NJLbR6#$9oz)m_blRnvhE7ic=U9K!6v~YbrKA?d_n-M&O{NK@8gG80SfUh&_^H3{5J63QQy{q8PD<B|oR<lacRu{b%sM~lBD9g_NvG7nLOAKTHasm|WkP`t6#;b=bZ(u<Ao4(|VL+IJ)A-wGFSau(14ym{SYJsawzo6O2xY(GSH_q4DXH^AQmmEabg{JqhNHPU2%qg(qqb-R@p?fHnn7>%)yb3S50oIR%*eD<C5Y9}$C{=wOB+HDd?VTs|Ux-RQEzj#czG2JXYScP}@g*U)>DbllnCN;jM<;In6Bo9Y^D9Yb!v@!FHQj=h#m+-3d*^RXQ<$o^fm?3Zou5V(6iz1y&|?i;$GD#`rK^%i1+MoG6tiVWAP(_l&cPECQLn5fNIV%;8E?^QVD$?J24#+-e_qpp)vuD(I@${CXn5T>rVn^DS^^6ra8G%<x;=3)rE64*UuDUMF`0z`J027>xFj?nG4Sf*g{hcre>~Xr+i;^#Sj%8a88Zz%=7CbWPrQ(G*+(m*8#^nqh`e_|s4arri^GGa;Oujwv2)<8R~5E{K>Ebrr0@_Xi%aKo7+{Ow|3Tx=6(qIhB<yYSnFpHB$@{|iULNI}sJne81Nm`0z8c4CX@-17p**a-RCOn#S-$3GdB@VhbHR4w5H&Jtu50jS++GMinZ$QD*6phy1Tk02WJhi#{e>9eNalUr*#dVqmlNGRNUuA=>s(8o>{nJkOmH!I4Srrgx)>}|-j^9*OQW&U$S{ka6OH=R`f1rMd7>m5gGwKPyh$|?!hKD~xA>V7BF62Tvr`|P%ORX{1)TcTZhh5_tzM;B_Q{ac%0xFD*kfDoKGeu#t;*o#-*_h$Rq3u+A{hLA#uk<=#()|f28g|kXxCxh^dAv4ZP2lrp|a)Q$~#+JySsW8vGTmP%JG2OuKxsQ(`!K%NXSbHAm0@SnFE9@&J4f+0TeE-|BV?}u>#!^`X62meAq$;EgRt|5G8K{CsYj~-tF}zN>IKqMO1Fdm_6cCkY0DWd!u1V`v`CVu-?a1K8oM(XAf=75nBA+=0V>LWTMbo?Kk22j3a+rJzEQuZNe;DMmi&hXyy1Jb{HVG?UU`-IwgNds3o^|l0C=U9pkI@{ak-&1gWCkLz{yoH(4UGRE}ak8qfDwB#BF`j2S??<*#y{T;<Z_W|v*_)DH*ys$3XofneA8;Xq(0<|6}0ix<cVv=H;tD;Z!*My5x@7FFk2>&Qljb_G%AcyMmJk{t-osFkCi&4fNXGjF}+^$}21X_q{~=N!2icrGa}TzT(PI>yDGE8AB;=ahk(p`cG-KuziC9=UiR$bZcB`1%4)*fG%g)*)6wJ?}?{%5krEzMlWeSf1SSs05x<y62LzypFgdXaId?t_#iZhcnQFANCu`_3qhe+vG%4qC{?J`CPih=RmT&V<s;}d<-`4#GP4&-wc^yW1Du><+~S6TVo{yoZYkB%BhsHWU8q%cUX3Y)<%y4LZ8?3TL1@|9^()6&$B}3*PA01lZaQcz9>?#kC(}dXhvC`;=nw=A*7Cs$Io^jh7SZdsrlP@j~Ki*5*{*V*xC+TX~~q1iz)72lcBjxSGOsjE67EN1{@z{T*n41F8q|t`IRe0{-i6D?83SK!?PyJ4|@HjHhLL<(ZLM57q0NPh9bSMST2fLy&?9=I4&OO5!iQOXN@CWtW)|KNpEn*$>V3*@>4EyzdYAzHr4fM`>ZL%P7vK$N-NmC7<Tl_HJ5ZWx<A^cR;*wC$vV`7!*RDN-PW~?fF-Q%%7GviaWYF_bO8s@MWn^LPKPF>5IPS+Bz84DyW^5NAK#g|J^gXwO-=*8U7S7?rHT`s2NS_Ml(U2Nq#~l@zXQo;sQf3p^p=t6(+K??_fj%#;a~+<w=|jbb;SOMqv@&}b7*${xqQ+Mt6Z-4F)<7Ny%O3Zh#DrQY(}{CEX^@J=L-oaWS}TjbgTWYUq^B=(b-3tsD20g!Qud>Tk(Rh;EOnR9l<%qEW+Mf5hl=Z$em79a(tRH7?%^Y$c5Q3=(HPTqUuq>@Ww8sq{JM}H$U5-2OPi}^g9j178VZaV&hMlU9w+=<}CoJrXejDL#ZwN{{+vAQn!^6E%DNGW0AN}0+`A!#=xB8vEr9;qIG(x`)NE7S+A4G`pXAS4jqhj6Dq<G>o>#Tfh~N-(n#Du^{yZ@L+O+(JBLaEKaG|3d~fY#`E$DUqeWUY>RS@SH&=G8Oah1fdKFSXXjHNcjTwWcAdx9AMZ=@v0yE%?YHVw-ZpP{avN%Sc%sOH$Wu!EARQANxfy7RNi}?Y+km6@j<!2Xv+Z8M$8ifKQvX-IQZTkCI@owGn#|=&iYp~c9&)eHcE39066Y#l0vgtn(hDJ@?rNJNogXfG>THJ!dFPG|KAqj&&HT#_|T(I+?{;lC<Ql-DY3EH2YaO-)#=Zak|!UH)7uww&UK;Q=%e2qID*GGLBpj1;0qKMTNhO)ET1oMxzjJ$g^g^^^re{BJxi_8N+nT5222-4^hrKb;~AoSzPQ3OG=bX+o>bsdK`t&{g)@Hg>~xqZ3fh>4$fxz0mDh58-!s<DK2ZmGqE>+hL||32LhcxZ~O#WQj%Xx1fx@Q~YfVWfZ&OvN4fS6#*{aDZ})cD(Xt(@Zw}2^44xiJ*x|mX@LY_9S+<mv=Q&?U!W);*<~U;Ng|U5esYQJy%d(bdBGliLz|;Kf8z}hT4wiC~xxN`OHH?g1+iKOdvK|Gcfh~2uB3XtNMvHECEa#FXQ$}20^d3D(pu)g(&Vfjm9_SfBoM=2y!<~`369(e!h%>%QERaK{_bd3dlB~Y(qU2)^Fn=HcAS#H{H4M+7?eDTT_M!xw+Vje;K&bG~4DaPy5C+uCX2=D1HQnobdC(Y_$yOU}KTf(X1)^Q9TA2ZfOtgw2~6Wd?Aos)MjU6q1y!lxY@<Fq~b8$MkFpLYbtI(L#vJ_M&;=^KcO8x_0fTI>c6K3umS9c;N5mJyK_jRDto_9^QPC1S2eyEqrZH3AF?ArH+8S3+Ds||7TxJ4MJPjD$`ct?!34kfvxjR<$2j}pd-El1J%TMZj!MaBAKeRXxhsL9jS&2Aia3?<LuNEKuOKo1uO`F!B4MIoImt{HzB{#~#Cwpak`SYMYC!Q@kgJpA-#+G49Yd9p9}RBW3u2p`PTb>*S2`A|Y(8r<KfzlTocne}()ou^vuYqU8&`2VW=eIrviGS2#62E3GT39&ubG64uO;CaAYQu5k*W|D!6X0`b_#UWYKmxtX}K$6K?4>d?vE}$m!+)C8DD=PXeSVXjWBWJ$soB~yqv^vqe{l&bMqkXoPGz!8w3p^G^|o;b4cwdxpvNNA8_4!om?QekHdlA=wb!Di<@=asH&$w@(VX0T58Ge#@;BMfBA+II+`1|tT~z_RcNzw@h&<$$!}G6qUt-;e%Qioat;b(|5(HRO&Cm#Fq<Q5VIigKTQ0Z!W~t!ZYsql>dmm35oO5AW*!3~g3pG;6rj@`EZ%Uf0;Fr)Pl>&kdi}ULuWqbC(WMNCEidd;1@@zmo^0?!BEE~^B4h|K!%BLMrj#SPos%ZlGQP;sp%xp=->=*%xi<M@D&<7^l9*Re$c$l)=Z3Ws1an3%<fph8nJlw*I+gBkJx=b9*feJ1(79eZ(V_a$kt5<d$ME`tpZm+kn$?Kgl@aB|fZx05>`sv-h$`WbtJ`gaH^6-a%4a=ldOfDKZ(jC!1{iYUovq0-uJiQ@k^_O8QFVYC?sao#lWW{}V+ff<b$fw(v9;UkmvoogUCz?Iozq0Pds`MrCg}WTmL0)V_iUpGU^F$ICEo;XY{LU^wY8Y&L1Ls22NPK;TI|%6<<F$s>hnR!9$S;`=PZzUUr-?21_XqG`{fv-bq^rbr61rV2Om4$AYR)6EVTiQzN_R$NZ1myzHU7@q#|uAc_Kdi31>t=Vo#9L5iRB0t<KKNjr{R$UWn_;WDNR0RC(d2QJN`e<$0j`y_Nt}Qn~qtz1)Vlc&`0$o75<Ghj;BKk{WWCmj)j>_D1_L>51|E?pSzCH#&5eYJ1|&8V3Soq`I8U_e0S_g3dfRM&m+rTYmW)JSI{y8^F@_gMwj&XQ&EOBE`HL81ILuQwk#3~$O3%pkpP_42ge2VV3Fk`d!uiM*b*_CXwPck3$-e~C^BLVo`AC^RX{pLq=a0ZSWx3NeED#`8L5S7@+%eeBuH9k04N+wOhRkEN^vcBaTdVY-4H|&TXQdYcqi4tK9JwubO-;b%Zqxby_x%AN95HgY{eJ)@HIcik$1dl@(NG3l7Q{SB{V91k&}PQwunmQO7A?I>8(?vY?GaQE7J%xN|^fKXYEnRAZ}Jr)JlovCsTtj0{%LA9L!jg)k=~lMe-aU7v6d4=j=n5Xs;1@l)IVsz#R6)tn1VEP$G2Hs=!4oh8!&ia`y9Us}K4}esG@m>P?^2M@_ZB*rk3A-OYLGq=3`R>4?Lby~zvPU~xzB=_oC|x*I?1McR1S1*1fnBLrTn-S7_X?O=2a`@9#9QCek6gYbAm4aBGIJ5`bhfdv7UQ+ugCs_)~J_RoJkw@dfmUlZDr$A>B|5p%c+0;iA`#=qJ*-><45hk!pcB5lW*BJ*ZMqDiHK`l}F^%h4*SeniO=ks-%O_Y(dVM~0qOZ$Se)`K<rbP~LwfCo*>E)@-2~?m$%L>$`vdhJj(<*%*g>OlQ&RC35yA+RM5;J5O%d)5O_O@@ykj+{LC$680Vrs=mTIKLa(ze}6-7;jsBYs;?jD0GSILN4-9&DFG)ayE^OR{KCG%D(_4PB1wAB$g)$K7=m(5FgrjAp<mbQ^sPvg;aju%eX27%38luV9vx&bd44m7VIWPtL%Q%pqJqrZXe$aoGIT<@*;2=2NS4<&b2651drw{VT{Up(Ff46#wTP~_52eCy4=jlsINJhv(BNxDStgndiF_xd5DYk9wfe^S!%8GkBl|xnzeHORrUdcvjMbEzJqFUvlklCN6II+>R0x|}1_#0&&Re>q==;q!;Kf380s?H$D{!HaW=@EIZ39azC4ZOdlpac{sa2hQbz4TI#7yN_GrFwls=5gMET+yWtIw7rj^3xo?P7I3y|{v0e8LeL&g3cn^oezjM<r)s1XE@5;eLJmTFahc2p6O1Tkhzq%iZ7cjfpymZ9pQVeLp}}8d6e6J08jk)Ap2WU7?;ub2_~t=>EVls$!BMiSv>{w{14_iEyTgXeOTn0Vcd%OKA1BOtSf^U#3-#_e~+{bdBPb<gTiL8pcW+!}73RQCZ%p##uW}-|w$~EWY;9FyN&7bY)2Y!aZUhljcETI=#HN?k5A(eADyW2gzY1k;1nAL`l}(?!)J2kB25w;3k;Bj&C8g{|I_wp<guZnOdHWcs^wjqW8$i*WiX98bU-Uu~6ZvjW4P-EO?F89CC!+QZ1f6>Dx;UwRtI6J113dShR_nMtc||WetU|Qx~U{;DdpitlVF)_|c7LQ&j8#F8Nw0{bSu8JX@=n?%Tlhqy6<%RRNaheyEAKUlxWpBm4^`_BIx#)Kc#grzogECsNSeq3%@VHJVQUzsfx!vtCzB$t3C)4>x3zM@_(5b=B)U4<V$;U$+KnmUIGfe_kEKeO(b{sBBY(vSWVSM7m0*da!kAASbf@Z3ZewH^d5zaz|v|#{PEEc3bq*-)K+=&(9&3A@ZhmGf~Z?a|-QfYB2H5Ye1c}Nx#4?F~GsJ6eoC4@SRCk3B-EK>g4M)xXHtV5gFYO2Qot{(L6jBVD+O60a~Up2An-q=(?1A41dBqsdC0aCu+)kUrORzOXgFo1?7aUSSneKl;fDF>CgbZ3yXz8h*@rtj5*NDFz!uCmpo<!Q(<b$#e<C1wgb5tg@cQW;Ia%O32^ZMqVL(w9>(WOZJwCV-z$35u~up@)0leqX%uAcz7V-=hpYZW_9zCkxVLS=ym-4$QGfbCNB@wUMN|'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4744,2048,264
BWC,TGTC,BPR,EXG,GW,CT=495045352959,64,3533238552519995347036230,26094,23758091843277485,"77.398260309952"
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="f04cc0d2bd7fe8fb93520b19df47d1630d31a0811c3282db6b5deafa67279051","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
 ok=int(po and bw==BWC and wo and ho and ao and s6ok and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and mub>mu and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,mub,mu,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":rh6(mu),"h_lcb_m16_x1e6":rh6(muh),"comb_3072_lcb_x1e6":rh6(mub),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"supp6_non_holdout_ok":s6ok,"supp6_n":s6n,"supp6_s17_sum":s6s17,"supp6_g1_sum":s6g1,"supp6_adds_power":0,"holdout_nonce_present":0,"lcb_m_exact":lo_m,"all_ok":ok,"complete":ok, }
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
 ok=int(I(a256(a,b))==(ia+ib)&m and I(a256(a,e))==(ia+I(e))&m and l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia) and cv0!=cv1 and cv0!=list(IV) and all(((v[12]^((v[11]^v[12])&(-c&M64)))&M64)==(v[11] if c else v[12])for c in(0,1)) and oo and no)
 assert ok==1
 return{'add256_ok':1,'add256_carry_chain_ok':1,'uorder256_lt_ok':1,'sha256_r39_avalanche_ok':1,'select_ok':1,'s1_f8_hits':s1h,'s1_f9_chain_hits':f9c,'f9_probe_hits':f9h,'o18_live_ok':oo,'o18_neg_ctrl_ok':no,'pf8_exact_num':PF8_EX.numerator,'pf8_exact_den':PF8_EX.denominator,'complete':ok}
if __name__=="__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
