"""E7_H941 v8: B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?Hw;nZ9Zo9w47AY#}8tm#*<v<VMn2`y(R@^aF6Xv5Q?l#!Skn<aul@vg3kr|4(75J!w`q$DbL`z+Kp#(!8Jm{>|Yf*a-a(n>ev+dF#WjfNcGi*tc^%c7M{H2U2zWO}q;7bB3a_=D&n3C1Y0S{w~~+@G6`Z`A02#@Dh{$M6q&y9lZuzyX&@-GK2c#F8Y?D<_kzDyYPV|?j<hZB;PBQNQ;gAI_L2@dduN;U`N$ONg~HCH=6OjNN_V3@d0G*F%{tG!?$vJ)L34Nx5Rp0TbGFC%D*1TDz!ix$YHtzu2VaUVLp4EeH%^Y0ToIKNKO0f41WSLVwUJu4-Xl{JRAel-j+C03QDcX3(<F=1=>6~ZXPz%N*blmBHP_=2pij45};!wd0B!K{soN2oJn101FE<#zNB5G-2EYQhj{3#xte?`Dyk1Cu|qZ3Za82GAd$vNdC`UnfgEG(!Ny@y2m-E_m!{&4l21l=IEOt+yYm<cNa_=Z>tO*$nGJgl$-1_9A3?B>jAJXOh~3xH9Cqpf`|Md2TqU%6IGqW0jdTYp2Oj5H<oZ;R(A%64QP~i;5o4;l_0s&B1@77sM`zCoLdmPA%M{7~!<wx7v0$Yfw9Y9}Rtxlv9$b(a#d_<~>JxOIQ|Z#RvgjM$%0L@}ppJ{9ux?f>V%QU5VhB`odb(fR8=~WWb=C9JSi>tB%z_PV8Y|j$+Ka|^NK7UB&Bgg-C+h!fy=}gXBi*(l9J@Kge}&X*d)xWlO$@^Ql}zP8TJ&ysdS`f4-R%9@$SyY0yPKEj!5gDZ1sOjjs~_mtbS-GG?0wOeP$CzMMo1}&nuZTZB0$DBcGC1M+^C`KEvR&Z5G9@um0W(n@;l6S%}$HUw<r8Jhd6Qlp^S*WJ+J74syZV;OZpVebH|ux(~Gjk>0nJIZodzju2ccGFaUIgAHcX`_|g5ipU4kj+siB~rFl^$u+9mCa*m341-01J*lJEq137`|mv-QI!8y?u9U<Ygaagx|v&$TaCu@-Yl6(s{Rhr04Hz_|0=FX;<NliksVb2G9rIlRA^ouWh)YQBb{xTg0CmLAYG+Bx=lCwHLYAf_$VH@v@+a0i7{3|!&V?RhX*I2NjRA;K^5~ycm2^L2$#7$C3EIdUa<j$_$yiW@JYEKVo6hdtkrxwu(*C7SMokCup3C?Q@jyn4TkbCAMHx_t|-qjJT|7zRgbyVB+_2@k++yng9d=PDnJoOi<2dJ^j5~?LY7*|K{g1OBKP@2)oe7?Rs_8wVzl>x+J?UXP;6?!jZ@##kCUicQUvPD<bB$nD1w|WmynUDhzB4o@f)GWbG;>Mbc*)FNffUDF&?5Dfp?qUd#a0<w{qygy8bpJi&rSD18mmy>B4UR-nCdvBBAz^(&TAj~pOrk*qjA<!*LFypTp5!En5w%<cfy9Io)4NV)1`ho0d>hv^i-z@;a%Cce8+*(M>?y=5wdxy;G4R=Sy2xrK&r4X+x<WIYFDqSposR(+TsN?*psO>}z|uE<8{;OyS7046j>{QgFsm2WYHb^>d|OmBf!DaR<MH`aVbnb2KbJ2g{6M6-Y!ehT_O1O8=?0Tt3vi|8Csturtc{uG#kLym`_Kdd+486@rzdpo%xFYJJz}7QniYB2zkFTgplefWxRw8S;E85n7$^o7tWG<VZDrx@b*_Bghi;MjyigODa{u<0&bDU&aF4wEC)2DTc>CR~M2P)(_sx(xbD);91cND2S_r~@3&gm!S2CKav(?Xi*sfWa6m$4Li_lX%_@sDpL=d4vM;I#;Qk@5)QO$}6A(!6on@*CakXOPng~|#^r~_;X8LFd_qf6!}<QG3x2|S^8Av-ooB<o}@T_92kyB;d>Qcwj{A}`;4ZR%tGYT_j_l#=n7bkOyFt}>iwesZmP7^c-AC^wzQgMp8K=8L!0O!x`&1*^9XDtxY|>|CsceuBPHB*&@VZ={m*|9EYTR(qX<f~Ahz$!JMDpO>WKH$%D$BG@(gX#rp$Zc+Q8J{pHWwgT<iYa8F11O&}v{Pb&oG#HL;yQP`%am!>gM96)g-fl|u_DpbPt63Q1J+q`K=L#-(QK0;BuWqEf_9!Ue<={d@n)^GiPd@{X+xLGuKAbiPkZ>G(xMWuBzuC*VxrSG}fakzd2dbGTZR7WxAh1X;#dm;ohg24SRbx|t;e5fK;R~Y)B3_zo|CbIFwX!}{a^%xMI663Zz>&JWpOANE7wO#)3ydY8Og>SVqeqLuLQ2V1g9*YOby$`(SDZM?!4U_8Uv=BEWTi^N5?7_Al9lVGkTu>xnG3vR*XCZK4@%bO#(@vk12V+Y?GS?%6)6MNcRwN7yzOUa8?`ychw@ft<ZAdcb{vWy=uQ#Cs@CuDihUt^Gl99=f~w~Uspk8o<8k(}OIENVzcQ@1_kg@I%BEckIXJud2PXA;kJLpdo-Kpo8DqzNR69z&z33hGa#<1!J;hLu@*|Qz7@3@`Y!jP_fbajLU58WlzMuA6ZD2AQG2J_A0K3)eEuG7|9(M-J(G`zMYC+ISgO|+;sbT`K6fgRGcd(~<Y!i?|o-(;>4qTy3_0Gzt!}_PcntOT=gRAeU?QB;vwhd@CJVe-rmoNEWDO5?b&}K>HP9>_ykW|FJq}XfH$HAV)@&9LGaL+jcdP~v=k3iNSS#4h@Fu<3&M{vN|gHkJ$Q~xOoj-Bx#Zm_k+art|dYa@|pW&qcKvOvLwW7Q|w<$85pEtmlam)0Ivp=zM`e9VlE8hyyJ#|+!NrBkb|*4wzs)%t!nHNy6a+1LA6)@(Z<Jy^wd<sbY{dbM4K4kaad8Y=KH6yc>hY3MI`Ju0Z%gQu}De12II)2k~Z?mM-L31@V7<YgFPb$fQn-j7yoRz5Jo9J0E=da`wbOpjm@0RHEPIY2KtP?1U`1r+hlbDb^f5{^vBKAwskc^B&PYL$9(Da}t@tF2nD!dw;V?1`hJ|4PHmP`YNGpELE6a(NeJgG0uJ=mEBuRDL7mm`sDS$3v+-0NE=H{siMx+prQ4Bf$TdDLXnURQJDlKgB&a4--wXDtCxCMlY?BV5WyA%-Mz^`}QIq?=sD`<%@_1K+&zSRHROu0FJ1H?ClKp;JDRJ4ayH-h(~Jve?C~l&k)r1s23d6?&Fe&`<xWzSy<viYXP^-%(1m^rFW#$+f=FA!r84g%ky?mMjkF;t+LB-6)ms*GwyFgK1q-1T%tja>Xx|$qK@5uY>tSWLP*1@BY34;?Y2q@Vcxg)-WlBDRjB^n(0(r*uG0L5DnzgxZDJM`^mYGYi+!tp@18w+91@1y#q8)t<~xkk_Z9`G9q`%KuFF*>i~FKv^#j(PNOVe6y+=W}`Yl%1(?k%UeJq8?<~t_mH6QHHDR<gsJXPu2nV4_#tT=^}N*5F7asMevn%60W&zS3`48I;snqz&2@KzJK0Kd|)WZrcgYJ{hQ+^b-s!o!o7OS^7PJC~5FEXvi&ugbhMSCW|Qd?qvnL#Wh(RXv^>@7Z;Y)q)8=+<D{(%RIsYA&Mc8zo)JPMBEAMiI95IT~-cr-5Mbs=-O1J2lCyypam*5!iHz#+qo;!wTA6{wq_VENw46<mV8fzQRtSxlM}SQ{wjgW>ZMZxNY=FH-KlU&hLI}#`H0}_UsMmU7adu%qR#LhPvyyY!M6dvIFnQKr-CbD%_qY5=6lNtT4^v0#h9kR#WsmdJTV{HAbhlWkITBAz3>#>Xb541Qmh!05<MuK1|<#A;r!1Ptx^@|9KO)7n6xRN{Tf&H)d`L(u>z8xmWg;-JL9hP4aCnP?jW|6D+j2FYeHA^6C&uGi`xyynN6+h`E2wOF5<vWT8N_&9*GF%a7Czdrl;BsMn~(w2Tqus6p4fqDxPE`pR=@giUc?KSzd74166kK|07WP(9b{y&hXJJU(8!rsZh@eDaMMnQ_j>fR4)-p_LXMqcAnTzPdovzSZ)ZziWtc->%zK(Hsxop0M^p6C|}n7Yo6J>Tu)nBMfKJH^-eO6bQm$0u^VL6Jw%8{s@j7tR*apG#UZU%$>V=hRQg_1zFO%JF636RK|1x^JVlFcj~67w1+8ev9wnokK#&<riq6AkyB$$VJd+KRCOp3duiHuKW<Vkb>FTg)DYtO*8PP3yc1I!^XbQsf)x;XLdV)%1Ks8SV=B7o2Zfc5dT<MegIc9;T#)P~l;rssj{w9R-o`&8}d+XUTO<ODJh8XqLQ~DmYr<iBh4YKv+O<CXx)2e}|uJ$ad0L<zR^_?HbK~<MPAIxd<gyPR1^L#B?DE}zw*n9x5e6rSOg8$&m6!UT6q)UEYg)+(eXDrbGJAxlHQ&4A?Dd;+z7mx24j!FJ6hn8+rIvSp;h2yC`r5ia|wH%g*sEHJ0;ePfDPkQzwjvp~Tfm~|S_@6)g&SHYMKUDj(0voL9ipAOw8*EKJ328W0aDbV*wudxF=kzShgVqw)!qV3%ilI=#J2{awxoTHV5%0I=VNb$ueZmTZ)@gJ#cd398#At-VGp}JBd3eZn6JOj4&I$)Mm_s%p>+<EdU=vTQZ1AA9N;(3KZDwC+RKg#^=K>8QFZ0@D!sMbp^C-&u?1@2cQUY^Z_UMp{_wfiyv*4^Qd<-@;p-n8*@Of7h)cw(JxTZ3fSRMo@b9)<@EhOgP1alT+RTan;2y#0~{xy{GtZ+SLmQX!l@KD&{9Rp)(cWz=cGH;n=@$*5?S09-uv*`*XUSL_y3Up`FGm<!vz=mz5o+$^5JY|8>EI{vtq~_~iEA%V0!_Wp9J<wZ~BLAP;>7&rIW3HrC11$JB$Hm?wBdI1mxDz{&Zqjh-#0^s*36!wTsWi-$k!T7vfau60Gm)EhjfCzux1mNi1wgFaNkb5%Xl@+zQP5;BS@|31kgLN`sG&Jdi1i561iZ`o6~X0(BA3nSj$+=C>Oa2+r%rTfRaxXHDDA*ff^j%8ZGFnS!}gI=q#?6SH8L1g6I%=r2+H+qX&hm}mwe4ly&Gnm-RnPd&LHmSOXEAkF|QllL-HlID2n8<FS3v}1_`hBG&aX&xW;r4761g=UfuOVc)h?N0ZMNzN~jAXaB^wyCe2NAhFv`P1kZ89Pr+V`TE^;R-^{RL^tL&jKkrn8Ghk^FN?E!imDio4Ys>b2H*)^BEy33ffSCs$fO){sfo8w^vH?ROs)~<R##FvA{2V0J9T6zg`PI(Dq>rcqS_RT)K?ae#tV8xEX^F60Q4;H@cZ_rJ;pXjUDJ%DANxGuxRlI%)d;FCwIi1uu$-0FzzFtw0WKNw5hT-D;(c>-+8~*D?Q>LV||4yEubWZT2>9UUl<C5}HB}ppgu@eeer9IFNqft>&xj8zQJmh)fHrV`4mT63snz|ck%R+L|h<J&!lxia4AKSIN**k;$k8!yuZK{}?SX0I$Q+yTQXtB3QI3+OF$`cbPlQ2489Af3E1)2qg?$Z7qLst8#*6V?x__>N`D-QGsWNZ!vwu<ybUAI$EG0hS9x4gZx<GEd+=g}s<Z7}jB>+-Ga|B#Dq%#kp}>D@D$eNs=4Wj_&YPNR{A>78HqiMaeYq<+h9J*`s~d?1)7`8<t8m7Jnwc|;j!P_FIObD&)NRSautAr42Xi6d{x>CZI5C<QXGo0wn%S!tRPL?2le6Eu(sO^MR<nZ2qTM$s*G&-9GAYK^oNz+cbVie{vC>(kbrJx8lpVk@D9AJ9+|$Ao}=bo2t{gcE;<Zs-o?&o@)GTksN;GdbFRw?0VW-Nz-@<cxC>DZAHj+^QZ*5lz|R_yq6OK8AAHt+aoDv?oSkpd#%=gsI8`tWV|h1fqI)0yfU<p9dMifJ8(N?gL#KFxeiP;A^Qvtk$~^I~ue#0B93&67Qp8u=Uk|2y6$VI1p@`d+z9DZ2==&;|vvqtq+diuhrZ#UM>fvQv0sF5&SSBL<vsUEl05afnYpSNT+y*PA8;-l=oz5Dl?Etj`cE}_8E!cIlsP%PG1S@GeE`<XnVtlnE)NB70xsU>V9TdmQ|9?u0mhMz~VqU%5W;f`TyZYqr9Qf(qpvClxS1S>#_{kl3S21<X;>hjwH-#rEjx!daxoVmM<rveqiIr>`p37Vs>5e*)Byk{wN`>I@=e8Gi5_GCpFf6S*$A;Q|%}dX7!}~YC=ODx<>hI7kFjmgD<9(xz1Kwr8IX)h0ZzeeZO1vl6NyBHH7FkRpP=`3P9J}e2y!0T-c#jvnMT&`aV)kXs*iST%rXWFV=Bub)d+_6vH1KkD7aL^z0$!WjK4R=`dPN#$ZXmH{pPvNZ+l%hK}RkHZiT1t#RuJN`kC=!}7i~nlXw}JBq_hYBMO78FFT#PJ^XF01S)7Gi2aDxl>zYmt197s(Ka2SU*x=h0Lf8k&~lVDcprh_JAT~?=`0gFor^|Q;=*10Ud#ph?~^!&D8MP)ING)s3LixQSvWe`t1>msV$)IOpc2r?hQQ~F3Pu_3QZHTs9CD8bOr@|)CZt7XRmK#O#_#OJG^zsawr<DLRf?c-_-ff&r#_?n7$$x^1rf-zpC((y_QHeFLE(H<wecmHr1p!+pi;sQ4tH(x4!>SvriVdXn|dPciD#-R$Dw~5gnC9!r_?bMy;~8X&3u{ku`br`9J|E@X1f5X2J#rGP%4L93;wkScjIGH%TVi*uF>0xTHOGlLADPiQBJ@p%@>9#+aaW{?{7Gw)Vd}TVeqKm>T?+<_TN`6^5}KB>XV;8l}MCo|N!}&<!Vxp;3m4{1d%YxGbcAJNb@!pdc5^owV*)f_19n8o~d4txQt)RP6CnEK~?1L_+chN%VD7c0%D6H>pf-zV@yLqbVFr?9an+oICN#>6|$NSZ+nS1cf$e^JW$}L3I;=o?}lv-PYJas`d{`KF&1QQ**<j%i_YBC+$k>Iat(@Li2;_fW~N=#|`%G$1gSn&mO!nlI`DeWt<MYbbP;5J<jQMf)L6*7!hD8U=~*M207Q=emYq5r|YOn^WK@33S>-gvG>Z4a>m#rDwrerOHkW$0M0QkOZtIm@u{+sjS6ZLc)!Io`KL%ahLzTGlUT6sC4bDA!||HYF6kT*On=!tPa7-U(rr3Clzis4yr`<vN_A}8{@A+LE*P`wOK0oZ7AU1ixiktsYZvV6CjY<`@ixVTKdqXgZ%sd1cZuPZFd{Lzz;!QFEBSpGjhN>jT>5Y3)9qF=SWhDo7lim^@?_eN<|9Px5-%*JWi>K0`4r1`=t<Qmtugf!D_T2uCy;W<)Y)Up=S7?|FId)E^w78Zgh|l^UPXe$s=#&>iU5Zu6AWGAJ&v(mOx+>80Maev&J<rM*s#0?Xr?=puA@SCIsfJvr*WyVrPTG*MQ0V6LagH^rq_&`GyfHw<YiA)y}2y|rHteK!ZfCq3yRcSbxBaId|5a=k%oF0F3+LNR-r?Yu|JaLy0DteWAvOR{HG3)=MA<P*vz0g3ZozoJ$RfIn9qhk|G}2u{X_{w'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4765,2048,264
BWC,TGTC,BPR,EXG,GW,CT=507832138244,64,48128066548198137983084182,26094,23758091843277485,"77.440361467758"
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="f0db32bad5e43a60af5d0ad3861649d9685291be6b408e1ac0fe64e96be81aae","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC)); assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t256=sc(mu256);_,t65k=sc(mu65k)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and mub>mu and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,mub,mu,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"comb_3072_lcb_x1e6":int(mub*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"lcb_m_exact":lo_m,"all_ok":ok, }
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
