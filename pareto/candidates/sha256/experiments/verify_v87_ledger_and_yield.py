from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8387,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="+{@4lWAo{QwSt&J70%RMd)^Gyp(e*Vl/m1TZyu[iNUS&w|US7=]SCh8e1IQ4tH.#7fjKS(j<9_{;/..bV8Lb.NO8CCwf|fj(g3qgYis:8mSc8%Wja?JMCTY~kPEK5Dz(M>oR(VUYQs6z%d5HRV$GMhgFgw:iR4{}6}|As.LDv~R6[wES!]wA1Hdu&_n=+jfOew7[o9J!IME7ilfVoL[|n*DxU0Zr,5Y7JY!<eZ[3T|90~,%ZqtG]<.b[gR(f{96.gO_5uLSKT[D]2qmk,R),f^DfbF|tzPLx&2smgJQXzC)8!k?bljRDQbs$.[Ro!xH:a.ne27j+DcW<2K)EhWXmBT`x/]:/fd0XUFL)8r7l|?Z4m087Nt48/c]WYc<T$0+d]vu}~S-$,WcsuZb@OR;_,JL:P{%)1ah+)Fu<_7~=@^,|%e6*%?=-#].h=vY?f];=vVRq1re7Cqc2ahYE-8EllTz66:/EZbVPmeTT4Q2,w4TZwFWS:$afD5tb:p7j%1NZKj0;CjBAk<DuR;yqc3;?Z|6,UOE38X76{G]i~*d?,ykjOLtHO-c5<#dB^w)[TA8Hj%kl3o;$Z$U,`2TIM0YjNab)LkqCjk3Oj.h:xv_J3WF8##(!lwjs.:}-|rP4dNW}kpwp{pSX^u^sF|>E6Y@Rn!v)>%:?6R@R(#hLBt;X,fL/w%^BFDw[iM8|iWl@]/Y_3w+`X;$M9;dA-?Ly&uP<yWaOuBs_O1k-f3*JuKXVW4kDN5[4,+!IY^-K/mA[_kaDE-T0*)kOL^y5]~8.n|>.BcL[m$(nDj5_A.t@.#(WA,MHX[OK}0b#S`./}&q&Tym|w7A6~<G{y3XS7Bs^=^z8P>!$4@@<bi3Y[n%<O+B}Lp]^<`,8/9Tl/kwxi?kkr;STj+[hB:N.Iba~?dp8X:i:XJKu*Uc|Q2WWS$@Oh0ghSewn*9(qect~p~k>*UNiF|5FU1S><Lm/BH;P]d3H3Xi^z+KWD@WIb:zUo$c7QXZ%6y:R-0O7[i}+kQo@c5U%PK5z~cBJHeT]#A3$_D[fY>&Jk84>_<+_T[?8wb&aX2;T-oAb+49R^n<P]9$p3ZG7d/TXY=M6whEWd~#:=:VO{?A>U3{}yD-})wT9zWu%qGtx-1Zhd6$@[H_}46$kyu77tu^AC?EOFI-9|9zjF6MiJc_eK@;phvt1[0p;9g]Z4<26Mf|8~)C)P6FX2aXn|GpCU+!f4NeVM]H89J/,WR(Gu*R;3h>g:mgB//6625AD^7IqxDA*`b]>`+iOk`pTo?e`S8a)bv|1hfM,FW0:VtkE=_9R$:k^]Zs};*.ozLmDBiD&28!#CWK#[E]7VX_KM&Y:Y_N?Ce/j^;n1dIRh*2[fj^7Qa@_vUE[>3:v7XRRbhiadrge7?E5xUX8R^1_P)o%jYd|46q&?O8S?AnIM%$M+6^M*{1(_g^gVfi62ME@wZ5[333v>M6HdY;MR`-9~MC{!p3`dDbI.wD1_1%5(}(:{dK,[FK9+bDj?-8K#@onZ$osj=nA2::7*KWSXKoSQymMG`L?*.5q]p@WJ$@Ckvwhl1B(|!x5li%hUkho2*1?hK#oYPrC)[gn+fs7?E>5V&<{fvBCYd;_-1}6dg,A-:Oa=Be5pE^*#%-oI&Z9PA~lN,?yD}e;gL}`Vxu-!fr*^|y,Scqgxjf0IqTny>1,`H)<r,}aiB1&{j$5]XBoirWD6JMKk+:i:jJl8h:jL0V~q(H0k6bMF$pbbN$C*)D{~SHY0UhI0T=F@C&%Nh@GddxF$irIu#NBPWsc,^S!1qpbSmWW*6HF>,e,mt5fd-:tf}h7^&V`*&!/aWwEOBCCeYys,wL=ST_0uE7Yfj_F{;7Q!X}JV_UMI^eTUA1:BY|k@g]G%%S!RqQ]7.G)WBZRD*j;PudW6.T8$qN}a<1<Be~i=/zD`*}hIs;3k9do.xc1OVpI;<Ktr@`2Wok!G!`9[?*{,pF5j_ua7Q)St2]c#|z1kCYgH]dm<84Y?p`PbG-qj(D$UQ}TG/#@ES[H.qt({NogclLTS@:3I(TnFi7=Fr4Q>B]:EV##p_eQNvhPm]$0g8D9F2%^`bRk>Kcpam|/^=DsB4pIH5C0t%&Ghq^sm3m3}*vd$ssn#/om/wc$a%rOT=N3J</z!MRe,]jmy2eqc(<yu;7EM<P(F5/GD[Qm~L(vzNUKGxC!Y1BxS8<_O^ae5w>L>R!j/NQg%8jKBT.V=n(ZMx]>@,hy,,>gTbOk:Ga5!8]d-LiHYUmXJp[cB~*NA|v$i=OfpyBZ-!>:4*+z-~jrEW}8]2Ftf0]pj)_M|&M?P<ESq`ncBL)f$^sw110P~y01P*|3qA<}Fk1)oOq&E<!]=KxM}9%kzPoSXA|agWVjxhj&>uQ&1J.c`{_-x}R~@:{x1ic9$!$wu6jxR}N&BEQ:`#v_p$H*>g}}.;K!#QC.DC*Tv#vzx,ctFs*_&f*;+hmdg!CK3@SsJ}FB5/Ia>iZ^Jq%|6dSwLuKndi&8H1.Y#1!A[onT[6Bum:eTOg-)b{iSSC[1`EWrirCGg>^h<K!2]Wq^/Pu!+u]g0a+2^.;V,9<bo.bdY5ox-OO!2D~)8@,da-~e^7MNYB}|R|(>M}2I:_m2ZeSMH*</<@M]BsHu2(e,cN(sTKjC>/Tm`JH&P,-6a$TTAn$_&.*9e_R/0^:F$e5;I3ew-Aj?#F%>owZ.7h{AkGR1!h_.T/GO2k_qv{T@!!3m1HI|bf4km-Wmt]7#=OCMojZ9H]cjCh#mBhio_8B]/run)Zn(SzO0qa?0f&B.BNM!YPw_>|z9(PGsD(@^qA>;@O!%]1P/v;@1NJP.u&~~{!nBmw%@p#tXl<KBwvN(j_Zx4aqmZ-uvG{Px,+EUY}>Z6-o38lJ6:kkqnA:mygibu6z4TP>GH%{ZgfQ+9R*B0=Ev3YX`:y[p75c]8bEc-DB0BPlu?!#lOA=TLm9c`r*~4BBo.`&)PjG[t517iMvM6@FuKcm-G;Vg1JBZ2fd(=cY}4O]gcxeBJ>qJm7,GIigWti=gwEkZ:Wz34v_JEAW#n*u;`9Um*|Fy?4].$%lad-3[v1PU]b{?|5=FhSit1AGJNa|~lP6hQg+u5tD;GzHqg3=CVaG~3`F,@-5n(N#*f8iNz}mD1$D:^}A7$lHE`jH}tg11rK)Gg!Hw{6i7/v7=~y|E~[;Q@cT=G}{[[oaq7p~(XO9%~.YhwF1|`DrdKF>Zpa^8(u&?TTb%(dy+de$~<?F+4nc^%/F-`13;%IA#H[F7_z8BisvtNzdb_8zJh]>WeQ]bC=*r)VAO)0vGH6NiPtF`ZLBm8sn{q3;#s}vG-N]KE<sSz*f<oBX#]Q}[cCD=m`+e+ne70B8-qef:~RXmAV_K;=SHss$Tf2A~5Yxjf5mXP(<)]okjD`t5zB8Z&Z.*2*jLZA@2j>zIwB0;da()^$*S=j7Y~9Rza:-~,<9I*0?3PbKk`c*3ny85dHVkIKbH:#Lmtrg:vdN8~;)`gXE)<,kll]+}R=g^5I()+8TN7rp*kX:s![V2RLRCZ8;yH04}2_,):I4UzU<>r:?77-_CxV7Ai~sj/;0{Mb2~LV|yOnRn,MaP>`Rj1;pAU=7sQXcTO?=oxh.1Si2_.n!lb1y(0%:uAun;;v[u0k4h:$cU7~-.jhgy9G7>p}0VNM)cpIZ~|,CtOzrel@N}e`m7I-Xr;B#p(,M<Zbjm!`9u{m]#>:]cK?PX5jkK>nEB/7m5)fAdk[sIB!1eh!75jV#uL88?LRwZoxT:k$LF,O-f^a(a+1}_N@1Vi!RTN!G$]7{^&=rGqEn&Ways%v.zsoMYn;g(l%%TYaCn?<rL?K9.F79yF%;QUL9PQ6kXgFi6xY7O7rbtV%@B[.f}.-Ujt)2wP2*NisF=yauqYm!}V[WfB]Z-_]PBbZ^e!B5Z7ETDW2R2~@623S{g0OJ,9Cg!X:nYp<?5`0o-koCr>ui1HWnu:Uu>~>26>.x@jaKU?zqiiQ8jO2CNz24N4~DUki^s0@C]I2hq$TFtJrmWaq:;a@Zz1*Eb|KP>kq&L<I4i$B@xM>g|`6Jy]2^fg=SU=(E4=sDc#o?%5I$0P6^2c-UFhx-5Rz&r(2%eY]S{DtC0p5a%`x*)9;g=U[s?dU)nyT@kN90,$t+&0SV6@H9:rd?7$5NVcC@Dq7OV(LJBvoS#8bA89dkwo#4P`Bn}78>kb>_S+s1d?q(#v_R[69J7WiSp:x^<C/]A$^F4S>9}52#]?]/m1mtjmY}x*EZaRkhZ!V5%{.,%<J6jzZKH[]Ln=mo~>drlqH)((qP4HF@&)xJ%KqK$^0(Cj:|,&)4/A>@]XvK#Cg0Xfbs:y1r<mo4~V%7Dm4q/Yy&D<}O//KQW.p$Rp:6]/cJ0w!o3W*sSkAMxX|GjXo1(rfU}UkRW=z|{M,?V/h4UiHO5]cQC++e7xgHZP<xz(_upAT1~7=$Fpb_f)K0KK|l4d?V`~kpnW0adE&v57>V3[%DhSPc81*ei0}XsPuTFK|~uf$Nvc?O|I7!~sxA$R:OaXO[OICtq;E0d}q]?}F0TY}#}.=ZT4b>by,%WPlMgq`rs|<w)^R=QkQZG45Inq[0/^B;eMkYgv%@#:[S0=UcrX&bG$Q_+K3O882`c|Tg{af$Ierhdr]hpXK@`,4ibMV|8ixonW_I%GIq(k0Pu-1iI[>~ik$BC;4hXbQ;fCrS5nk|6xs#(s}+s)Iq7sEio*N-ft8!-+FF>fn@|/_)iZHRoY<G}pyyu-r)MBx(!Hqj0tk>ZqUY&4A9&x?kovJQ,.i&8q@,gyoarJA)cxmm@-KPwxZ1x;{3{L<LIrI+l2l#^h?2A/TWw`k2+TkIQCjqzd9[-7LK=Q<qZ8TAZ>@}^jR%b}u_4G&,jN,42/TW_E,/Pj]G:iK:8yB+X%6,Q7Y~QEc%fB/bKU(XB?^,~nFaHcG?LNrW!f3^5cKw!m_E>*XLmXqCl+V;jxzhESc{p4?l^J?X{00C$cJ1^c(eoJ`$c4qR&j)7Dly:6ono]+VK-$us=9:C0CmX{r=V|Kf6zV:(/p(&shm*@/lk,hJ_`;,TR(P5j5tim=yf_pCIuLzp$M;rycXP2>B?(s|t0U+o%/&f?mkr5<6_KMAmz<g[.y,oO.07qb?*hmq8*fv/oi^1Ka%8xP*#^F$9lik^xbnpXzoJs}zeL_fl!$u:-dI9%sWN,+`RY!(&,2y4C|dXrLB#feNLl87Dyj0;8md^[:M!AQDMbj*ZRaX5pZpKNmZ4n>1iEq9tKU%FNhif)Wzl&:)PVl%<3R:<xQvw?&?nbl0sgXDhjZ@Iy^;-BBAcK1i@Hm88PfleYFG=ZVh8cpB$lOn;ae-.(2n5j&TV#A:=C|!2]M#@[|c,]bcU:4iMLNdOAv%1}NO*3:j_!OuP8U-l56/Yw8ceNRn1-isDQ<:04T@,Lt@?Fao]4U@j>GRnl*`ll,p}>IX9;p%eT+a6M!Rr<PuiEMvhbos-~0nK-Ex){Xp?<h,f]Pxr=!hEKGKzLw|K_`AsD4``y3w(ATpv`rxj[+tsj4m@|^p?{^C;;_8R~k4?yU({<.oAyg`;Y0+V,di8K3k@.|Rd*^j?}Rb>3Ia>Bq(F5N5jpJ$lsnrbfYgvu)o7}]!bKQKNX):42h.z3o8Is8]}h{Ab30RkcqZRdy7Ia28)#2L&5P}lZk3jF2^+sK<C&H(D3G7%9z2U(tC}})$mdK0NM*qp:LuhA7pb&x|lw{NrG[P{<djfo/b:_f`@FBY-s*,CY,fz(S3/=3](?4)g:Jvm&YYaz>!hl|?q<$E>|:B6oG5EyFQqbL_~A;/$C}r0:O;*j]$lcRkj$b]jFtO=Dsii<278Wvdk&Cwe/GSZ}t&9cz$,=P+K=hsd+r*^8s`Ta[WH1(d|nF0u>*oDvfS5qYUBY**~_wEV?K}F]Pwv`:ff{]0TL.T>a#7&wse)NSe3`b?=l}/1;J3IN7Z4b^_`mHgZ@~!_<i;glh}QU+/ydCl}5gsFshW_A~Ssx^ZU1h~JN+1s<E(j)/+]`,WEz{A>Ll[,j:*WSLi{w-H@gvV2CGd:EBsMhUGy~+|76d}!,#.itQg6DA;i-yP$vLMw_JqO5.[u];*EydkI,=dObt~U+(v8P&_Px`ou:V9:a`-lR5SD&MoVbS?phcU_n=5%D}7x<!#Q?Vvcc5_AMoBzI{DEB``[/d%`0~=>{!i@N6.[K0sgy><2&2HQO`.-}KSyvL(MJ^ks<cksOIFoiF4t~:J>r:5!r]9Sv!ie&}Q;yK]vRAlMFgF5XzoJSq9z#yW3}xej).4rE81of46dYzCMY^$8ns,eDQ5rxa_#E%W&,0.qy%j:dwl(tn[Nw+}.FWBpnX[}i9aQ+6tzf6%zat+JKXG~C3p&@/dC^_MRgd>/t(:kj<Ugf6g{0$!Oe-T8P//SHG#ErSz9X?HF2Z0KNYuO:~xUK8mYEBPUN[mHh&</T{&`jzS/D7BrT3y!>aPWCXLp#*`CS.ek&>35v;}x0|n8a?-7/n[Ik6LG[.IX%e+S-e.[3-w`dxKiCy%1nHxfQA4PZ?8B8IP@;PJVm|HaIz&w6@bJsupI=ZL<1?gS(*9:T2c0B%R3%vlyC{em<ZJE`$[o6StbG8PsFe~+dejPY57.v7WiE$R(I259y>3(*e70]G5A^pf(&f/{1_4L2/Q5cfDcPl+P;9fOH<c~%-+Ss1Vn[eY0^jA4b^wd_-P`4S>0{{m0/9(Zv9N73T_@IK0B5XQa^O@.k*^g0u*jt9uGH*r@^zQD;wd/p??NPR^F&?Sqch1<P]fivHF/}m$M#R=s>dlh+c>d?u:b(#lZmP6VQI)dBGjIL1#KIJLddi9Lu6DT/nZZ{TajG^@$]Y&;w*36!q+ROt#D]t]vVd[g(2*?NY>bY=Y1=jM|-c,t$^d4@(/SZUl--tas[SBkK0{*Z)%L$JK/IL[=Cnq9D(wL.A+L0zV9(B)po>+6~H]kJ3k)1/i/Yn~ZPfeD5U&42_b[>,4m`5+11(O45|Kvt5KbtagHH4bQH~id;eUj%<)1HXkUq^;*|vh?lIDv,Hm6,8QR:}QDT70[PjkIUv5bV)ad8+0}c8lAf3co.<V-7?(t9Z#2`Ac&WI~!|qi9%+jq/}Fm|iJzxS/D_s~lBvu>@FVFWTp<^rBcJd0ET-:axMQk8ZpJ(eC7+iAYPhtb,sw7u/SQP4j<goVAbrI<=NG4^|q/t^xl*J_ubbp]un_UE`90^2(le_Dn8QRS*FUD8@jv[/ft/hkf%_YO=u]iL5%lb<z%I.fy/949RO.uGOJ]c[g4vUVQy`=gbHQ<jBxX:n)&5LwRPl?K8Ad8wc0-3p_=-?#^)[nVcM*b2GQ}m;f*)*sm7.rTy<|1{~HDRl(3%MgcBsDX9M}fwY9mEMj,dLZ.f*:/F#b5P&6y.RN>7$/3wUW-?9~bP-nlG*r}bs?dNv!@ux>qd_kWM7aZ*JwU2=MBYt[4?#]$MO5XQZRLm(NMQjd;2D|ig,r=DijArZz(3RS^}j9VruP#9qpIIBA{pwr0X>`:Lx,+U^~UCX9aXQ78gsq?e+D3%;FyUu`e]`B&[N[8!lT7I/M*TmNKwA*-{@tUa`uibod]?oXgG5=bhO+2=8gT@s-]hez/.%qkCQGa@GxPh7ruf6?Fk7$5-os6]3sl:mnjp./la61_ZQa1u>Z3@[nbI.[~ng!,o6K.TJ@K*L$Iy4YOopx+4U}{1|w1XwY=Mk^pnjj7]mH;Okg2(W<d~=x#2:Z_KF%BjyURjEQy9b~1Yf4U32K&-!|PW:NRFT-:(E4%a(:*VZot6A3H]|ay#gb[T2,MgJ;eVqH_!E6.Q|jq0-5mf#|v&OFGjsw$NoEp2&}bP82,*cRjz/ZFNOp~/DbNU|g%sWDG%k%[^FlXUFdahf|=`w,DZ^.uF4P}SSb(n/H.ou_}cvrMV1g?.V$8a|(aYcli:FhKg~tGSHD1&v]al)8IP&Z(,EW|Pl![}+|N$/9QT;!rr^fkGOn<byLd(,m,dpTVI!!PGMYG:~#B]~Kdsn81@V4ocL=nl)2UIz$hpq~gbK59unzh>yRYnRE`,gk-5e`1PVDE}Z{X$)cR~bzlkzTeAxKrN8g$A_FF24^fI@GG$slL^<9ybt]K)pl&6RV[![qDj#.UPf/ct?1qW(am|w3+JI^7R}ZIn.qKaU!qS+.DE2%VuLLX(SEECqWwD5CvmB^ssvO2d#eJl-@cuWB||2p1HivMcon<<AU,S|o*52O4W%%yg!A!(55B6Q1Ii^G%/}:i|:zv{9!uVtkf0(&q<tL_TYBxsn2=g|fBU<IU%#Flyiyud%C!4h#{q/.K0G-^%I8YE+5;*1N`k]w>C4>-Zn`P/s`$:(cQ9U&KZcC^CJB43fY1caC)o#~+fd*9fLY8:YGHVUE&PK7^*x*CjD>)PktA>Xe_+)RO:yK.u6-aV~9T7=9+.6qawJ&6_rO-_?:,j)!(6mu=*Uo.;_wJzE_vdc()sa>5l<Y.b$hWqTLzBkqJ~Q!NTL]mKfy=z5s:7W-@|h-#-35shJF<7jX,20xQ6[fJ:XK%R.3B0vyt%{%j{4P~-T.Kk-!3w@T>2&l>hlbVMCc`Qb>ddbt_du[t,dJTT$w9-ud+[u7=u3%%^`#Oiv|J;++?pC_8ZU@tZkZ#Z!rIOHruOq,/CTwX5SF!@<#z*W8uW1VtI!#UMK0TP1~bg=VE%)}Fl/SjzFa3tN-CN>F5H8J`J]S:HZ:(g27#X4UPPdpIKQ[0ud~+`?}X:PX;wa$x!!wK*4OFeJ+IxD>qNWK)o$-Xu2U{Jabk~lV|K#`_eNn8ALd-KE.GI,N-dCF2WRdufT7XgmSVEmY7~;u~`1rpyL3=I[Ps<u:wXFmlQj{{;H]%Vm)|zs$)]v~Oo.LjHZP^`e#a^5fL=i#+6ZmC$u$QW1e::H?I5l4}*ejHkNR^131t=k:+iO[aMn*IMKM9<%TJfg{ybsn-k++yCbkB#k0>,zQ=Ds*!ErtfRQd&9YlVpO{f-%j[<iXHV%n.p~o;7+7!3>MO61_cc)*_r5[5eKnZMrb<`U2T>{x}BwDCv%z6l5;2KxJf6e~N?_]59m:<ydV|BAKm&=k|wO-rX,ZbHc>jlW9Rl8RNTW?pbv=YCkD75rMY9<j^_xaV1.55fmm+4|+]}s=sAZ6ftgZDvo>kR@j{M#aT1/{lafmrYpnL1#Bjap!vYaGab,9dUWw4OY{w7N:EO*ESzjijt/(Yn$jSxpN^8yi|F4{i1Y=*U?(/<}j!I0O{C:cR/^2<X1[2>Z,SSOc6gcpuJ;fNe|wcZ@qeFj2zJW~^yAUS<W:f[$RFV@#1XW|@nb2}vYJ]2$iCKqoKf}sqK[WmnfkL??#=Q8BtC*:;[I3`?h%hVQwQ0oEY%Tt%Djs&5mr{qmusCH$vWIhpi/+WM~uDU98,@3}.zMx:T/Y+/2`W2F$1.!8H,/JnV$MQC&zGkWZ8?$Q6R?,6S!*#p!93TPekudz)h,9](W]y37YV4bS;N{O&g=O!`okAGRObP8,-Q0ZCn>G(a-};(Z?`_oTJ-E}Upaf?ek%X5tqBR3uO_}n(I!%A3F.rQcJ/`nTA&B4%8hq&W3QD^,^G/95(~!%GYlF42esS}>]s(Say@%JM/D0j-rO7cxftgq>A@ghrj:*A>fCPJI!;CQM/!60Q7-=A!*?XtelA~0KP(HWCdik])stg-mp}!~d;,xrK<)O$VeEqcgtAp]7<*-cXU)@Yfm>CN~HtFhU{Mi.V{A.vDQ^Ou6EcEH[9|X_MMu?h]kw#vp:W+hIp7~4d}5B70mG}q`M[GQU+b!>.WGMrp]IK`{j:u0=.JA[sfqtEXL;qFblh.HVtIvK~=jMi4^u6jlu@]fJe`Xc#DM<z;1a@p[MZK{O/BVAe!O0G&+>1BNaq0d$AwKTt2+xE/YJR$D]gfHlW+*L&!Y_+k}<J^CkU!~JPD!{wn3P>o:-&tLZ#{kT1Rv`)C?ZH;95%Z1;/ss7(o#bBM?c*{Y8Fw&L<SENVF@cUy=^]OrtM-peCwwQ>Qk#5/Cd%C)eP<:5A=r-5t+;t*XZ#PQe!ClVjYz*),u8.Da@3pMXg!0oM095u&cH0[Y7Kq|*]&Woo]C3w5-^.+?noZv0N>u*h7exgi;/30!SHz[~)VID<ar|~tDF0i)5B/_L2oO)>$};zwZai2wv7L)o<VWm58EE(a<)H)px+?;#^1+[zzi+fepjs>Qu72|<=`j}HHHTLHB%tAM`Lg7!?CAT6w8?aaJ!FQkiR_hRmFbe6I{3jg*`9ryqJlzm)}8wlJbtMGm3|D~A%x_q{b[/gA8ZK)c9b:|8jH4s|~tL1_P=nmlbK`0Hp{(/H90u5Dl]5-c45F$]3eJCLCvcb4Q/Hf3KV;YhxqU2bF*sk>88~p/C98/;/ya@<+%6md`{H;,{KW*Tk5)"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="5e5d70d7646e571f8b622d345f145e144e5bd2e81ea142f445552906b75dade9"
BC,BPR,GW,CT=76261658584,233489716147583165325687552,3492048044469829322,"81.900071057602"
WS,AS='9d0013b1264d37bac339e0ef4ab34c6728648255cca252b782616673d26b205e','e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8'
PR=[p for p in range(2,175) if all(p%d for d in range(2,int(p**.5)+1))]
IV=[int(p**.5%1*(1<<32)) for p in PR[:8]]
K39=[int(math.cbrt(p)%1*(1<<32)) for p in PR[:39]]
TG=[{0xbffe8341,0xc0018341},{0xbffd8341,0xc0028341},{0xbffe8441,0xc0018441},{0xbffd8441,0xc0028441}]
I91={chr(c):i for i,c in enumerate(c for c in range(33,127) if c not in (34,39,92))}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def pb(b8,pr):u0,u1,u2,u3,u4,b5,b6,b7=[(b8>>k)&1 for k in range(8)];return u0|(u1<<1)|(u2<<2)|(u3<<3)|(u4<<4)|(u0<<11)|((u3^1)<<20)|(b5<<21)|(b6<<22)|(b7<<23)|((u2^pr)<<30)
def stp(st,r,w):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K39[r]+w)&M
 return [(t1+S0(a)+((a&b)^(a&c)^(b&c)))&M,a,b,c,(d+t1)&M,e,f,g]
def c39(cv,m16):
 w=list(m16)+[0]*23;st=list(cv)
 for i in range(39):
  if i>=16:w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
  st=stp(st,i,w[i])
 return [(cv[i]+st[i])&M for i in range(8)]
def cp_iv(k,n,a):
 if k==0:lo=0.0
 else:
  g=math.lgamma;x,y=1e-12,k/n
  for _ in range(56):
   m=(x+y)/2;j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(m)+(n-k)*math.log(1-m));s=0.0
   while j<=n and (t>1e-16*s or j==k):s+=t;t*=(n-j)/(j+1)*m/(1-m);j+=1
   x,y=(m,y) if s<a else (x,m)
  lo=(x+y)/2
 if k==n:hi=1.0
 else:
  g=math.lgamma;x,y=k/n,1-1e-12
  for _ in range(56):
   m=(x+y)/2;j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(m)+(n-k)*math.log(1-m));s=0.0
   while j>=0 and (t>1e-16*s or j==k):s+=t;t*=j/(n-j+1)*(1-m)/m;j-=1
   x,y=(m,y) if s>a else (x,m)
  hi=(x+y)/2
 return lo,hi
def h3chk():
 r=[];ok=1;a=0.01/8
 for A,T,L0,H0 in (([3599,2785,616,632],[432,341,87,77],[760541,742625,624492],[1365336,1806021,1591392]),([8445,4753,669,689],[1053,597,92,84],[820292,736892,641352],[1234118,1595780,1436868])):
  I=[cp_iv(t,n,a) for n,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def trial0():
 v=0
 for c in DB:v=v*91+I91[c]
 bd=lzma.decompress(v.to_bytes(CL,"big"),format=lzma.FORMAT_RAW,filters=F)
 o=pr=td=tw=s58=0;pk={}
 for ri in range(101):
  mu,dc,wb,np=struct.unpack_from("<IIIB",bd,o);o+=13;td+=mu*dc;tw+=mu*wb
  for _ in range(np):
   w,oi,q=struct.unpack_from("<BBI",bd,o);o+=6;k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mu*q;pr+=CP[w][oi]*mu*q;s58|=int(ri==58 and (w,oi,q)==(64,9,4))
 whi,wlo,adv=bd[o:o+4096],bd[o+4096:o+8192],bd[o+8192:]
 po=int(hl.sha256(json.dumps(pk,separators=(",",":"),sort_keys=True).encode()).hexdigest()==PS and s58)
 bw=pr+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)+16*67133
 w75=tuple(WB0+(hi<<8)+lo for hi,lo in zip(whi,wlo));rw=struct.pack("<4096I",*w75)
 xs=[D(x)/D(75) for x in w75];wm=sum(xs)/D(4096);va=sum((x-wm)**2 for x in xs)/D(4095);L=(D(2)/(D("0.01")/16)).ln()
 mu=(wm-(D(2)*va*L/D(4096)).sqrt()-D(22400)*L/D(12285)).quantize(D("1e-6"),rounding=RF)
 g1=int((-D("0.61").ln()/(mu*(D(2)**D("-73.191912"))-D(2)**D("-82.9"))).to_integral_value(rounding=RC))
 t1=((D(g1*bw+4546+BPR)/D(59073)).ln()/D(2).ln()).quantize(D("1e-12"),rounding=RC)
 ao,wo=int(hl.sha256(adv).hexdigest()==AS),int(hl.sha256(rw).hexdigest()==WS and max(xs)<=D(3200))
 ok=int(po and bw==BC and g1==GW and str(t1)==CT and ao and wo and H3[0])
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BC),"n_sw":4096,"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":wo,"adv_sha_ok":ao,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def th(sd):
 raw=hl.shake_256(bytes.fromhex(sd)).digest(6240);ws=[int.from_bytes(raw[4*i:4*i+4],"big") for i in range(1560)]
 m15=ws[:15];s15=list(IV)
 for r in range(15):s15=stp(s15,r,m15[r])
 cvs=[];inc=sz=1;f9=w28=0;rc=[0]*4
 for sl in range(8):
  sz&=int((sl&248)==0);w15=(ws[15]+sl)&M;w=m15+[w15]+[0]*23;st=stp(s15,15,w15)
  for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M;st=stp(st,i,w[i])
  cv=[(IV[i]+st[i])&M for i in range(8)];cvs.append(tuple(cv));inc&=int(cv==c39(IV,m15+[w15]))
  pw=0xfff81c0f|sum((1<<b) for k,b in enumerate((4,5,6,7,8,9,14,15,16,17,18)) if (cv[0]>>k)&1)
  bq=((cv[0]&15)|((ws[16+sl]&15)<<4))
  for pl,pm in enumerate((0,0x80000000,0x40000000,0xC0000000)):
   w9=((pw^pm)-pb(bq^(pl<<4),pl>>1))&M;f9+=int(((s0((w9+0xEF002000)&M)-s0(w9))&M)==0x06020000)
 for j in range(1024):
  x=ws[24+j];d=(s1((x+0x06020000)&M)-s1(x))&M
  for c in range(4):rc[c]+=int(d in TG[c])
  if j<256:w28+=int(((s1((x+0x80000000)&M)-s1(x))&M)==0x205000)
 rt=sum(rc);rlo,rhi=cp_iv(rt,1536,0.01/1020);wlo,whi=cp_iv(w28,256,0.01/1020)
 fok=int(12<=f9<=32)
 rok=int(rt>=2 and rlo<=93/8192<=rhi and w28>=9 and wlo<=0.125<=whi)
 return {"m8_inc_b0_parity_ok":inc,"m8_cv_unique_ok":int(len(set(cvs))==8),"o28_slot_hi5_zero_ok":sz,"m8_f9_4plane_hits_of_32":f9,"f9_holdout_stat_ok":fok,"holdout_r26_t1":rc[0],"holdout_r26_c1":rc[1],"holdout_r26_c2":rc[2],"holdout_r26_c0":rc[3],"r26_4class_hits_of_1536":rt,"holdout_w28_hits_of_256":w28,"r26_holdout_stat_ok":rok,"holdout_trial_ok":int(inc and len(set(cvs))==8 and sz and fok and rok)}
def main():
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(t["trial"])==0 else th(t["seed"])} for t in req["trials"]]},separators=(",",":"),sort_keys=True))
if __name__=="__main__":main()
