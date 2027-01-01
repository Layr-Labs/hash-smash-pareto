"""E7_H941 v12 (lazy Cz10_21/C2BL, short _R1B, bl R12+late cp21..31+fused Dg(cp,ot)+bit27 FA, AppC ab=11 2x): B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*; holdout_nonce_present=0."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|q-b`S1o&0Sc4w#8J&8Q+S_ZG(pmZcPWXrT>#rA<nX9i&R5xtnwEl*{x-at@4)?$ZB<KT7n1T@1Qz#AaAj$t)7S%Rr5wny@>-&7Rp4|M^QUB@?jP!A=Dpbf5gtPI_<=A{uLOk+=dmjq1zMLMZAZx(1^}hAWZP_MdinHENZZ6dN3E8<s6L!qNg8MDvC*9opX0Uj$C?9~tI9yZ_+lXe4)h=WSZKs?`wKg{Y8a_0O+jqazQVPHcoLUfny_o5Vs^tif{mwcj^xHO+;4Q2sm(qrVA8+xo938U4I#a3wA9T&b!d<AbX34z^&Yq3h)i&H0<W8wAi}z(#;pA-$2|?j=s!8fSRP0;xp&KYt^ISKbN`IjbuO54WD!o|A+zJCbf8*_!-m2$AHP&dgzWhCctoHs5nJ@2KfFMxCJ>hJu?zLgafSXuZ~^=X+4ycn8!gRc?v!xY@%r<jhkpay7if%oiX1D%79Zaf3W1c#26)g_CSaenpyRfS7D0cQrxrNE|HOUrH|OB@q`RbA8;g)TfX_~!Bq#0$sEP`}T8pKCn(0V<Au3>x%)qr*<4~b%``p=N6n!SGWXIIbh_T&w^{Ttez9X#kEOg2EHxJa?KzD`cUXuIA10Zm3Wol_k$P5Sdm4AC!oKCg2;bT*Xt%sW$bJIg8e;wYaS>wIZ*Koasd*Z(bvp8B}8q5TeXf^<0LbUc(hDNmhti?A<ee5MI(g!fNZSa0KcvRW>Po7rm+;@wbYeRiC55vB|dxcgC@@}12=ITz0akDk0Tw8;w3%R>&XmPw<VqKB<ydA049@8{@&K|d9v@EnsJ?;kU4WRqRU=<KrU_z!Ch#Z|eD@O`vDB(>dF(gKu46bs2*>G8Zf2m7n(zv27wAZE3*j7}Jj>**2nynJjU77f|Q985}r?E<`XI)n+)fS$e$@%b!f`$aP{ZZB>qN;*PV43S9PY7QAZ?*7Q;7W$4y0xFMW6}!$9Z_B&D%cm4k>fur5WhP1RoGK(9(VjAsI!AfA#2=3*s$04J}{u~R<lNVE*|{QbCRnn4CPF@aDT!Y>Wr>6<jJWUS~dfHj*lW)_34P<r}$vYK1kj*qBA{hK~9V0x6}O->-;*@SXE#|d@DNSdje-W%iyo66PsNKm_?kilfKdjk&@0vb$#k4Isp@^8I3T#d5@v78t&NN@zMsi22!w{T02wuJsFl|As=W5Z>uU8oNnLB;}j0LkJj?t9K7>2rpRHo8cDZUmTBx-IOu+^3LVZnH#-Hu+tn-3D@zWae!(?W`5BO04h*UUi=>4KF2-d2{fC&%bK5%>$up#=zJ?GcUvc@7q3-A2Qc=SsXk|ge8ke5B)+dEUE8Cz{ah>HrA0yR)mW9!MW7GaY%~u--*BBl?=ANu3(%1x!UbQ7bVNy<w#Ls*c=8cba4AWs?s}&Q+D|QD~8#!scbtd!CO!(EAHzNvjhgqZ^e&=>k5K4t_^O_?mZ#5qACQZ;ymHdoQUg_{T9#hVM#XUz;fDn?}-Sv88bo?)3u7dgU`3t^PycaSL`RFh1jG&qnK8P;2P#!qIEiY94bs|>A0FKh}u3<p_bp3uI4>~1ePmZ|<4}asHe!E0ED}P&AHZc=iCysPU)#$I!D%bN@Cx=!czfbX+?><rkIUeS4!Bla$8HZ4UG!Pr$g!bL#E1z|6VHZ{@eskq@g%^5lbp73k58e4AfS!8*SxXzOJxRi#?2s_c$`t6`=D;9qA+`+e^%6g(hXv&BaU|7nB~}Z58nRjDdI$h0x_*W4ZIM~OKX}-`MF|l-bOYKRIxD@!gGCv<0b3#R@uzxyYG(8uk;teUFLB@tnx(#!;8DeWm3<NjL~@|jU8E&4K*>P|nE)3lAJw@$uTSpmtm9t_GjqFmNds58Cx6=uGfGp1Pz@H+vS^LokxM7D6kN1F7*2G*7{~L_w;gSCO~=>JV$ca<ULXf9&uz4vNg~LE8ro6$vz49P@PDCk?y6C|x#kq{Pu1fQ#y1!r!DeZ>hXsNkvm<Pse3AODGF6xhW^54b(uCY7T5z(Ygi^R+XM3@w8Y8;kZl?Giy9psYShl8YMpKFY6*N;nH^26jt|0-63HhM>K$`lIde*Mxph*9$4SuK`slS*~I3i>Bik~dn0l9B_^nZm&j$4vOAAFex{<#hzx8yF<0pdoCK7MRQnqQXMZClH|d9PCc(UE<DD7*fADP}i)w3a_LSGT%OV=GemQ_A#{(~>RL(qWg(Mm0ri!2G$iV=&N!tM^?{qk1t`O)r8v(P`Qp&12%hp?N)kwkAkE>OKUs@|+MFuNU?eA}BkI@DBr#G@Zj@T~Pvi6&s2G9Ku^4LeGc9S@`i~@{XWXOTkhVR>%w^)%dPUwx}Uy_j|-l=+dbc&X{lec*#kE3%LLm0UHa>$qTX@_i*<s6_8QZl}L_@Z&CGJosF-4?Y)zsuEYKWjTdY2y=t$-qawRupj1r&lXPYS!?)PzCZ`0a%@W<$8OH^eM2*xxT2v5&X<C6D?kia-cz0?10G(kXq6-(DZ0K~kKzPEqET=0=Ah5cZxe2V3&^{djc?~oq+ovp3<=TmT^5o$GvalTAIf58JT*=P8Z=6q@MzK#4|F8_c`xkpxPHM!ddrM_|!oyr8D|cu$fT>{tO1TZRO0ONHKoT5huVY5DSk$W*cyfY^T<t3;&3C^FOv$sOpD0%?P!c)kc23+UL$M^Slh0DLECZwP5}N3>jr5@d!h_W)Y$(e*2P9WM%EINE%EHMOT__2(>`rJd*A+X5@VY{Eqa7@amu+%P`%thRzm&4**-C`zGt41*p=K3uOS66P9mfsI^(X&}NzlfoSI+orDQ%xSr$eFv^1`wHInsfy!DVO!BTnE&npBjeIY=Jxj(c#*plZk*NmXkUYWbodY8#5o_2Mx*CZWf1oZLPSu0siG2`$WHj|-@hYD6(1?*f;FrERtiAbZMZ@=AdhIkv|CD}_EReA*^jNUP1OfJ-iEakFL4VT>hFD*f8Oh12=8^R51PW=2<yx(-^|MD4?}L9&$mU)FiD(nzTdW&xVS()dRHQgEuvW+M?lcNYwf2$4&6lJT7y70RDncKLjz-boinsg;>khYD?|$^k+tab8Y~RyycK#e$^U9Bj%)U)Zi#$5B{H8!rLW=Ri551V8--$Cq`HKsNy@4EZ^@AOQuMAP3m($Nbq1F7mwb1r|^r46Wt*vft@lOYvD~Ibz|^DUuDK=ZSry?EPKqCzmqTb1((Eh%<j{mNtQvO25S1<8a!V9xXc$x#$f(ws)&j8(oBdt5w^ZTI8q+wp!Ee*}i1r!O54kD_obl?KPYMi0u#A7VZL0r+GT))^TEhZ5w>sFz-Q$#Ye?W%gnD)=DWt*SD5|d+S?%vMzq7?^06uoN954Vl-iU;Z6s3TNJLM!gm6Q&dox#}wc)vmu-(GzCer>u=$Q|!Q`geCBM6;~rs3Ic)VMo_nL{Ix7vY+}Z*Nm}M58TS@=uD<oaeaS<R7OMez}rbPbDTQK47T;sy=DHn!S^rf!rIu)u;<6l{t^Xv0tIrL14gPv88hscX4@Ws~EsL+!WcN%-f>N2^*?B-Bb~lGKN-J;Bmwirr2$4*;Um*@24?$Ap=fOReWt>taLZHD>ib2p}EgIZtA%j%zYpP67VsWbvBN1$M~<UdK@AkZzeXL`u^O+<R<K{j7^-_gfIma#W0t3O88{~>dF}6pIS<i_tT6{tP<&`EGVp%GI`1B!U-0W7~4DX^*jMszl<lSYu<A5_XN5vOh7a+wBNxAPCEXv%g+>QCx4MYkF$d;d!Q5w!>S$kuv-lGfhVInv7-b=g=W#r921(7yao^Hq5!hoG(`Uo%{+5$bNJsS*u*7V=S#+C$9guZtHo8TuHrIhueBQtbRX)H{oRd29reb{qgHj0GoyYgEgwMm>)FXugfIR3b7Aj5m-k?ChXHjb=p^YVKsEv5VkgHoTBm5&q&yWrn#hkgg7E)70~0-SpAzTX(l%jm2)=hBtBRyp+xQCCW>XoGn81Uipt)lxi^8=9?`Y;p$<oR#Xz{yT94RiLCaA52deTYfhpVy&Y(F|!)Y302pHpnKd>3FJmH@dq)oM92H<!rG=@1cpK-e$S5PwoNeIYA3*vfya?xY2Mi;!q<JXja^3ROWzqjdb4sgU<c9i&-+7z{TSSc4+9m91}scN6i;gHR5E3Y4MtM1^4Nga)xXF7sJlt)aKy2*`=i`7+d;(2Me0_@!p<g6!GiOW)4C8Ts2_(0o?2Z&i}VQA0x0I;I|v<8WVV%m1)E=_rL80nz~%;1&ZjB6qk-;&CZ=1H9FfG>75O9(!~Q%u@O%1N7yQ8?(5H!E%#`iWHK|(!Ooy8@9|Id^2XU((FK_7){2svp92Q_<rtR*$Ljfw^kyOxO-75qDN|1GuFk`KUXDN6VWd^7Q21ohFtNyYelM&d!V|@o-l?BrKIwy#}^y7<+7X)84hye@3ukjB?@e3meRU;X0>0kYhg0}468oPKvR;1O&RXc@h;ynCCV9h8bfoDC_}X>ZO0lcbyuG6L2vg)h*Xt65sL{)Ue|3k#TV1MRQO9;#J;Z@h)mEn$ynxv+Zl*NYUA>tX`w!9kPuA?ccJt&D?B5`eDRy`eL=0p#Nvh|A)!R0oZ08&eZQ;eN;m?%>@blJ<otLdH^G{7F=ZLX-5_d!0eeyU=nuQIo4oo@G`lf!XAVk-#*Dn{#n`5F;8TUwQC`!zJV7P81nm{C8fk0aSEJnE709TBA3!oa?8!bp2DUi-(O>L4jip$p4>Eg6Yug_@kP@DzP?P&v&}GqG5~7O*W=ZFW#th)<;@DC+m(>8AC%&=DMP3wn=`$gc*TnN<4l$c|5v>_a{VWm0?N?{)XKse&q71k-8y5iMrjOf38TAVAJrzpu|0y|6G0JK&%Et}kLhRX#v=1OjBQBhGtgAM1<6GE35a3PDX32^rhxZAxVXcF#|4~3d0ERo+El&pE*Z*xWk0}zsox~G?`y6Yl%r|(h8l<v^^41Vj7BAr!Q@qJ-UD<+`&@`Mqz!?3|1A5Y%{a&;>9)&=X^+f{X+?Z-?;ZO193i1g>Ee;T}S<|P$TERm}j8#CsYl(Y~egLHm#9oP3!03tJWL8hYL}3V!j?$k8xt`~@sjpO~ewCGb#?9si+zFse2;r?cx?WTdn%g3Q+V7PiZr^uIv3qCo1?7*y$twhHyvh#WtA-z|Y%YRemNO6Jk&8ZsK$&;Rz|O&n9fKe}Pk#u4y+YcpBI;M^NmUt=mcI+qbkB942~N{C6W5o3Dm();BWld6a%UwVwh22HSVW-%P9Vxz^BRc&#GN<qv~}5GZ5Hd1loNHN$%-G;RktGHw8)m^NIY963j2k-u!^3iR=@S?r8q~xu(FOsEtDxF?wLe!`<^D?H)YR<WCUCwLZlV<v_uFijwNj+J^htCKvQ)<YQX|jnjV=3oEnDR36f~gNXkq)9AEd%J_eFCxGPn27ZHg6uOh7PX!Til)I*^tZ*w|Y6~5h^f*7K~S$i5Yai~m4_Aae}=3T|7jRn2nWTd4WzO>eYG?at-(@G0GhIr%4;-o;Tkgqut1Vc$k>F1b>46$8*G{M(?d6M$jr8T(00W!C^Yi~`#pKy-)z%*|zd@E@BlWh%G>Yu!ym3?}#`zdJQ)lj5e_MYW;asVkT$kUw=CD_;cZ%Pu2K=P**`zsE6$(Bk}&MRu;cao$j3LtA@Mky*oXKzf;PVx-WoolK%H#qJ&Q_iW89tdlyOp?hqa^OJI+}qg)p&7N|Sg?blp;-j+<rEE`Y@RBk7jE@W3TXyhlX);LfQfW%Qcv8om9gor|MhS7?{w$?wBm2*9Wi~R<dI1$&WAdcqlSQ%xqQfEr1WbgTY>+v53?;CKb<pq7j^weohiev4%K~bp?LC*P56=|HD(FIRq>v=`s>S**UB?*v&33s$6Xr~WHr6ON&`s!;{*m!B0&(wOWLn6P*YY#yE2CxYaGPP(`4tXxAPF<vJj<;X$;W{9s-Fq#CTA#6v&s+KghRbdF}f(Xc|6T0<vq`%0vtbxrcsEb}2})Yna~wiW$b<-}CMjm{8OGA`I|Rz=i(%_1E_)EP5wGFk3+nvyO{yjs5vs2}4{^-6DALi8h!US#)MaA{fx@lTB|&wKWl^y@5vHUq#SM)j6CC-6NfNH-wn-%}XEF*hj5lUfSlvGsPyH(Ni}qyj}l&JTATL2Ek@61&AL&i!E?Qhc&CemYkf9S;3t>!Bm~Ex~@(^0XAk*lPCU48S2;>mvnDQ8)}mNT+F@&?qn*{N8kFTEL><*e3)Y@_I)dXSJrzxCX7hOaz+S?vV>qC3)3NGOp0<_S%VyG3`R1Gq{#sQZ~MK2ii2i6V_nAq=P*n>ZjRq{;8pDjUPAS;*_c49WMS>h$t<F|Dwr25ZVB-CE$c`u*EY<+khanSdd_6+R>6jD_%wi)8dL-3+A|^~qclg1m^|g2S*tcuMeD-Ea!N!uDyp;p2gFh5FB*fh`L}--Ra~yjm~OO!Z28hiUe974^ysx@xBFV^KjAR!6a*Bz%$|5uoSr1u7SK>IUARHVPNV;W%m);om!r+P?fSickb>(;js8OTr&>JxuSMtR($U-u&*3?0SR)mo%gKbzF%gA7?lW(za7L+oe>-I?Raos!XR@K@?DpCB7w#?)T*)yq_PJOq0na_3Onu{mDm4J`>^xZk7OJr8E1UfC3|#okh9uz8I$Ty6h$6@L{Pze2(V)K+FG8f<kNSY=&1X+Z<3c()2}z3jR}n=;sDg1;#`9?mmICPF^QapGNSwGsovNwTHDs4Uf+bUEJrAE&fx&Q)vdj0#CSX<G``M(?-tU9PhNnt}wD8HGQgSC#n>?kXQyhekjpKQi%&yYq>f<6h-J3Ld#7Lg9I?h-JRTHrrUK5g{JHjfi^4=Re1J}pt2r8r!88{$DqZFy71$_k;Uoy><kgaPv`!p%}rrRRJirV3O$sXD3(tSAa`GUXzY!u9WyfR8W4&cBe>!_J`GOfZ9en+p$>2N*mDEhEan8<zr#-)&or3t3|4X@Rw&LF1prs6hc5l7F%vaxKL|F_@I3xo@2CnAhw>mi#(iRHfZrrDeH<=giEs@fpU7S=>%czQuPd*R2#{*=LD0FyEr5U3nhR9DG-T+pYr3A$m+iNH9$wPv(3r%utg`3`X;h21d#NlodNsD>F&?u^RhHoo2R^P+iPMI3AS^#jTDpkut|sn!-In~r<vs|j8(XT#cs{3QE_<7wnY_#X5Ay%g+@E$`)gDC3*te!LI;k^aj&;VioW#3<0;V0LY?nDL8>9L~i{yJKR64Si;ZMMRTOn;DzLT%mA5E&wpW56be6ChJ$55D}m1C;V;S{qOVa_Ojjo+u@lN*4q?0K;l&~+XCUr5>Ry82=sA?e#a1X8va%zN9o0XoPS{8Z|`*oPN8B=tN|_zjo|u{d~mcYPeJ@Ra|~WJ$PdyoEFKck@2Fh7WN0{^vgg`WD(#BNVe8=cbzafcl!dpmQ?o=n8Q^&h(!E9HErf;Rs2&QCl)>DRt;(2B7wLix0#JOXWkuq0EI$BhAXdVnJ`GQ9-IRaKdPuADhoL0%Clrm&R3QA+fo*<N74uh6=2hTR_?Z#R8>L&dadOF6eLPE#D3cPs^llf@RT4&Au{f*B{LDbh7>Z5WU$b{%m_ADT{BBH6HV?8ca8@%5sFZ1sk8o2H_Aw+@(PR6=4OVfD+ne!<FYz`=SYa(${WE<MC_JzY%=zhTYNkQfmjbf?+;QIhlVJscTqbNm3aK|tX8y;|9s'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=5251,2048,264
BWC,TGTC,BPR,EXG,GW,CT=465521056830,64,6546010504245876762146945,26094,23758091843277485,"77.309966331780"
H941_NC,H941_G=8922,2976
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="f63709c061b3e4e478486a647fced7ef4776f0824935777d6e66513cc3ed3d0e","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
