from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8412,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="$amC%td[NI/<=OA]KHDztRex$`^5j#9aS/Dag^Q-rkr)uRpPAfa7kTh[/4^hnq{>1zG#Ij_f6Lc1lFi9F.2pnS)7::?xR|7%)P#pCjf$IUC.?c!C3c/gP`TKHcyEnx3,`z.znoM^)>Lwd*>rD@Ys;f*I1T=$aVT~(fPRZm:avofg=CLf>|x>p/n%s?3k14_R%Y#[sbt3FmHs*r]Q.7%ATF_a9yy<Eb,]tCWL2l>K!c[6(ek?#S>Yp#4]DHYv,Kk2FIQtft4-rhz;-~{@2rL-1+m)yHjfgSips[D:*sPlL%0/[b|}B?Avu2;kByM.@f#>=^liO+IY$i4lx2ae-M~6[6uM)yrTitu%5l$(@r]&m37mKds~26=6r:eAg`Z?%<Y`aBBTn4ma3j;o7KY6V+>2}qLnDHy!7<dIm#a#Aq$9wQ!.#x|4VA_l^Ok:Z#iHSD57NP)F57]B![3!u]?3H8M-!FDn_$1sTHmP&oW`KTyviMrgr-c$~$wH{JX1|>,y%!`f-I}cRL(%VKXe`rNP)eudA1Fy@Njhr:?@XJRw3Apj>v3=*)Jma148W]gd7U/u]fjj8G_C2itu@6SJCn**[k`TJDL7kN{0UiUhoEv{y/zn5Pnc|I[;+~eu>GBzo6H[r%F%#NTs;LLDT3;rk?sMqKQb73CRuukp_7*Re`56j^byR^[2^o$+2i]DK1OP(]5p^wbp-:W2ufA<_uHSUloZv+=h[%x/r@Dj&,e.$9q+7%=G;p}./1[}F@eZF[Qb6]>44xE)XvJF&Ts9k^k#i&]~m$p6b*FMPZjF)GT?4XQzpgWYrD.#;u~r{=-a[WYe<v*~n#Uz7]lHe,!ML-Yfs%Milc@j:3Ymv;r.6&H|Ix!@<oiL}f(xWFT?rf9sW%05@;e,^((%{I)62&gd^gEm*P^2*NmOJ4lzJX`Q2g.{(2{wJU/S`.^fM~f1`0Jl>|vTix_tL=V>[$otq@#SOL.cd<[:@Y/SbLFFDZ5kaww8L.oU>2F$5qL6sMZkNqNhlMn%VjBGN!@5Rl3p].k.Lydyu)2iySMi&s6lJF{>U2a?4M~;U-!Rd1+6KqV]Qy[|iMV4,A8;u6GEH9x4Qwe:H.6/,BC)j]*alK_lZc[Wj{j<Mqq?d&R?c8+N;JPovEsjay%.-9wor~U?o(m1<n+R7]@XUwJBd{8ZX,Q7&$lTUsQm%T9B)BWHZ4[Jtbqy(v>Eo[i;u#-f^onmD@ZFp]+J,PIqyu.bi9n3Qpb|]np8?M2Z+CuqJT1-8]X/!nY*2z2WKP=*:2+XK6HiA43yLtL::s]FgOli?KDRxGm_hC;*q[Y4S7HysaEeh{+Z5>K+6CmhA@Ge,s~Ce<3jFN=OCfRS,LFs!]^|bp>g&2ay_}H.ga+,(e(8H<J)HG.q?EjIIJO8q0F`6&?v4YzjHW$[e7aB?l]D;&6XvFHR[GZM{/w5c=k$71vY@Wb=RaQ}h`;%oK%x42wh1`xO,+t[rs@WyKQo~SaB(1b{,oh5S?yWK<&`ZUu*La&:8I^f^_:|IC~h<EZTO5tW#F9577R%+^_l3vvID&Ht~.8z4jcX%!N=Ev4y:6=&z.e@{#Lk:sUqfDzfaX_!t-[D`m*XB(_N;U6Pt`}^e!^jLw8NkOi&cLpx!$J<7)KP=1tpOB06oMCXsSf~]8qsJF%e&JiV_k`d-gj,Z+Q23uU[HE6hUMJzu?EU#[y@c#<+t<eufP>I&,id[D3SsL1duL+x[1v_tmK/(W/u8EIpSR5;&!c@YAC^j$q+(84tyQkz:qn=K@A{q_xmkK%2F3=D9w{/Lm`0^}Dc&JE/w[fcPvM^`aVyJYiK[$xG62mxfA{%htz,YW?C$Z3lZsS9-<3g6FL%h%%[@z^ti~G)P-T1<|py#YAXD|.(Rc6qxO>3r$Gi}_Yd$?7/pwC//zO>{)b{SIiruWO2)#$jwY$&,mQ7LXRax3).M+fNM+5<MphFne,P|j,>W,~ss6qWT`jbBuM:0=e78s_D}AE!n?5]%~8~FhSM*nGD~?@C0=p0UeYj;_chL}oKv%?7{{^cf{?G0i7nKA?6Aj-zc%+w5z:4Ja#2rW}/*^e;sI8AA/dmH.A$)0iJ8<bH*KK)g!ko]s3CS}?a}erJ+q[ezgj_Fc&F?KLWnfwC`wpin-umk^}_UINHC@+hXzw6PzeV2fNnX{tj**&{*5A;CZG&_i<j5Pc:j!JbIRB4M,&#0XY!T_`{j@F3<>rf_?9gr3m]<]I}r7wOi{#w8`K(^-O,S}2{m-Hn/d;~rB4k@M}E*!>$m^=<:>GUVe[_v$$=pcUKxX(PmP$K01Nz1QFB$Wr:ZDb%-.pDt8GNJ-I7OaC_rDcX6uURAh.}cP}$Nz?-_owOuO>D*e`eCAdpIMyJl4L=@kRQtGmLB}?]VXiUaA5wD#20Q7<sfwI9t$`b~Za<(TT-tqRSAq92I$G9.&(=@a]x,xt?Y`E~BJx#8S5M7`Rl3NNbC;:V$Vo!l,w2-DfI2,#0hg#p=PrYJ+hE&WpNnEG{wGfetyo!ffm[oVFJUSmf!aGHRQ_/*Sv~hol.lp]8#cFf++Sq^U;xBq1T1eZ{`;R0lp%yF-jN_O`8L]sF,$o%xE3mzmOo&I^oyX?!v4FfK7#02wT}r(6qWWBY$htvNQU_RSD@=IqT{$jkFvo}%8y!x2+i&|+MV%*u;p!9G7UD+Lu@GWg{$M%)}x_GPxFiqa=8A,H+^}%i<L4+JbcQsD=YfJJ8<W~Q]v,$}@,OOGH=mzqT7^6x3.z`N&9bu2A>M<`WFi4WP.9)q}j?rM_7AC-:UvY%&4})xlnPNxh{%Z<p3x!:W_IQ^rswv46g6esJ^mh,ACv*5>0cAk}etXl^vDsbhLWh;~&t`?z!x<TmU1]&M_o`4Zphi5^U}>RaluM{gwiY{freh=P!vWE;ws0x~MRGNY!DE|{QcU6GgAN=u([</6jpM5Lij!f*We8TPRHNk$&NPI8X]}gK&,!F:X|5XX&K2/p;-p|b9ZBoZ9ODT8+N*jdcB_dlPG[6lx$PC}6Joi(Ufs,{p_8r8:+G|IDCW+tnRlZ_C,c?Q=>84/I{YJC7*A3Z*BOpwuu(Jg=cbQc[Q.YN~mIb(d(pNlZlvagpS~+g@[Q4Nb#e%b~0?EW60I}zvT<+Ymr3IL{jV7_g?<+l>^&6+@hrOQ{65HIoG!$1{he+JA-5Gu|uA)js:Jl@os}mr,4Xt%N;oOa!5P[AVXviOW{6a!C[`kniJxY~>9L/uUJH4kbYHD(zgM(oS>3I@[LI#;8LRQ~>?.iqq,;IKUnQk)]WU&C98>gt<pJ`-~>sRGzK}+2ZN>R/3+:]hWd:y-,Ei4vLc|6M[@+8&7C}fS-{niMI>d>GmQ`q3Q#RsNUYENX5GkwX/8$(~F+vFA%^$?16SB..d]l0lA<@,LHJ:iFPi(:Dmac}u:1C~R|=<~[*4jcAOo~%Zo7JYDC~.*iQ+i#!}Xd*`$9f;i,bk}nObx]:i[xudH,gj+(Ps}4]FECcwa1bYkH<u2~`Ss.%qS9{?iI5&TTTwC.%9%P)0v]5|<yoy.g7zBEtZ<@w&q#sOKM:f=^vS/6o3=o2TB8^UcoJ(BmzP(8x~ayx8#}UFK#iuy;OJIA/Iuc|o.;@Lp{|TXF~yX-^1rXA~wIzSQF|W76Sp0PTlZ<ar1Oh55;DD7etmDC;GGX5Vgq?${p7O.yI@d}~se@A7.Gx@z*?mY]P;_KIKc_5/3dLq!N#7dR04K.m!h(ctU*M#dpNO.?@seEDrte|v06pC|^A!5H{p_v7&a6R)FB?=cE~kh{1`;I]RV3>j#u7URqJ3E`V|H=XgD#{vn>[[yX>tcpg7eud;>$+yEZIPYP]igK[,yD&DEuR<V`3BeUW;jE9YC|Vii3!7`K2Pkr=;S4{&mYKFAu~e%mbzF}P|q|YdH]GPgFeVG6pxN#m8M2GrLEs-(7fB;=EntRHLwzUFLg~;<-,j>swuUcm&=]XeMLhhG9]Kz,H->+<k~c0]yUhyd]&u?:3A=N{5g#JmraDMwe,XHM{A4>D;a;p]vL&gn5x8v{q#TlgC,ycRNt2&tc(#WRiXOgS?NfI7EY7ciuC^>d_0-cj5r~stDc$b<!6Nd]<.wt9>NNHAM9kR8Z4)+wDB~bpJf14F(<KRnxtDDXN:k&2Ft0mPND6#JGEyG|&w%!l-3>ZCG~e]d87>1-%4mdHCg)<2/Wz8W1w4ZAY/K%0CO</{b]w1u[.y7>ZA+C05=.(m&%g<z.3Pw;;]C{a5Ix[:v$dl4pe~gk0AXi$bY)}ovlx)yaw4ZZ@xXN0,hLtuU*?J8cfD?ZU5{/HF%~3D.bxd,$VV#huBU~tqsHVs|$q:&llwA@+~$e!CSS5vT*apo6)8Rl,qwgf#-?BgRKEX$kDfc8~nL94Qd;nVnN;#u0vsz|?XWewm.|o~aA<UrZ<A%>[{1H0mXCJIq8PiVZWO=or%x_-KTYrS?TqLkLk!,]`9uk]Jb-V#+$hW4`qE3CiCI/,m:5i~6$<|)5-MuQ5j/A}UQw$,#yu)$%kNM]zM)Sfa$#(bjY:YBX0LkxRPj!j}xqB4dg^_c~D;m/R3Fv,NTVHIyeH9{3bj]2*=6&M[F=Almyo[A/,o|2r>q(Nw??&#ZGQJ<_m1;sf%E1Xcjm~Rp-[~7Wm&pf}yJEa})<9BOjluxp/:|,ydC6#sFjy,5|[lBo.ls7m(5WU@1<4Z/WWiEuG|[2@6<8+v$$jx?T`En1zH8FPWUcl+cj1Dj$2wlcw2]xe~=Ev9/3`?[CUn/#yZ8Bo-lX]C[cE0T;/s4WG.jm-5#6(W?[u(#,O$APD.)CiP%]Nz|wP]2w0ySt?_0#C4:4Rlei&^KCV35<[X<Zym%rsUTNM.PGHSFB>n&V;>egCHEt>lLDB5`S|aj4l<CtrzbF++=T@/H:MU^QO,i1N.8t%.jyT[/`<;UzZ4ul573%$>NDof2L^}N+{2rgX(Od^|q8Ig~]!n:mA#[HG)q9opP*O,(K6L>Pew>0MCVqVskp%EZ0wP3=a1t{EJvOcc,Eoc*+*G<ZL2NQ=RPDWa^mW#VojUNb5QC]F%}8PN^ldM=dVg{fChek4KN3mRkYn:|hrmWiuZ`tZRwAD=QK|V~4cwJ]U]Vfx,7aIda,x./DA=eq)j//.NGQuAsPW^c|a!fgb-,^S~(o+g!;4L`N|$>4T{wOVkDQzCK/r+fu%eA+Q!ih<h@>Iz1vHOB@^9pMMNZ@Awibv0):EHu[cY;m.8z0x{p,[t|EodaMkolV*kgES}G?wxTC*hnF@bM|VYv_~8fc`C{Xi6In6+<wP44zeNZT$f;)c0KK22@~N#B+2$4.fU1i<q@NO<_)Ar:RB6M{q/tObAQ98GS3^mq=D]K_>fsZey3k/i0j,wx`x05hT6?xo#(ii.p:~V6NDdPv5R4SYE+6XGlX]@_kbaR8cIm0L%s%Z?ggq@e2Y?-aCtc_.Dk.P-xnj=l.]:&Lw%AzR95aD.^ai3,+>DLB%3-ScoUQ.6No&*!Z_gk(fFWyjW1D5bzHZ7(UrFw.}w1&FwS^s;Pcoctn<68+F<eafm|Q;;#HDl}_HlBqnWm7o{IvwcTrM![(i-j,J~iF}(P0CpVeOd/;jAKnpj3!:+BiTYbm+2$skoNDS!BLNO`JvU%-i2CkvwP|%k#]F9$d6pTZG`t3^)5?qyGA@.d}jcfI,793-Rw_?u3lpyZ$CHU)3.Q;-(Bi)TpzlM!M34Rz;|#@+.<D>*9z`}1HJqXW+&t!(`Cib*0hQ6k=q1OkWIVrY)JpUpETIs}3yiFwR:a}SQz,!I`/zhL9/z!LV[~r/_<!@MA9Hg]/Q~@{Bf^y`IYW@x^iG[`+sdKsTF=H_wFl@/!^=e<s`U5&dM{9{fK./r8If_/Fl-EQ$J6dt[h#PQgi8GI<3mVh[w_,`,$iz%V2Ya{-d@:/SG.A4]Zvgoff/q]2vgvC.xP^}2gG0X<^8gghc-KIgRBQ]%5G<)&(dex=b[Or51P@zX#}Y.*j2D.*tXcw)p=R7ET}F2,!~oU^L%7#m0V3(sL:cR*wr<4.sG{fqET%:~.Zvmr+3z&-R&Qnf(A>2d_7c0uP1ave.D5b}0V]KPGBa?>)oP#({WFBzMRix-|Z(gkil!Rh@3Xg^L,?FYti<ku_(k7tr{_G=o&tUbZ(kz?Gj!|e6tXL5$x^:*176CP@pzs.d+4BXThQo$r(ZER#R~YK:,k(U>{2,zUgY(C?;$R@E(R-21]`c(h/{v0eNGY>$&)Qiq;d|xY7d8=CNulcVgUp!pF3WLM?.m$Rm1hP7^;|NVV@$.UkV7m.f$o5m-)|pz0IEJ/^eiIX20MuLU``za!Z3m%GM34E;uRgvnqPA#t2E$(dmShU(D%#7cr{K|bZbw/is=w:?7?u=JEV>~?93fuS2)^BF{h]Kb=;-h!<^C-f>L-OUQ8i>>!.S$1_q0%C]6)~aC#^E?O8nO!^be^D[i#VsZO+Se5QM:fE.@w#-4Nl[1o@eppJUU3l1sKwmo-k;JAe*e$JkGQT>9U>oYjIwsjU1yP>N,wkn[n31Wu-)F(_KqED,A>^I%8|m?cR[;g_sq,CVJh(yz7LPjq7anMl+8h^U+c30-}-Y%S)2s_}qC;VrGhD.?s6[$f2AOjb.p,x`(n&i*PyM-/(IBIiO7GE0<0[g!Y77eFaid?U_B?bMo99H<0$g.7BkI^`,C6d.`;&aR-onek5rz,p]h4fd|GVP>R|!hTj1kO&RR$opubi@m9Z&FkEG1k)7,zjKlD!N*GVwk^:)ux~Q)i+|l`j]-i`1|G#x@#dY%~B(rmC`je^2`P:]n_SUM+ohN{Efa1t$m.hGFA):Zxut`G,M-8|L)&q&2A%nz[]ln@ba4+AfepdjWn|*hyZUQ}8gM4jyiLcD:>FgE*E6s0:]v=~`L<)!o>>Kuh/RH#ly0618Y.?`lNoU:(Y+Qv8|`C/)Q+NQG.4]8>D~!9}9b1[;FtLJx!b?!GFOi!5usl|mZov#7hW3)3gX7j?9jXX%J*hx+,CNb_qlAg|h#7&b/aQvkN,/W+(_uIFVuR07{b>:A5ngu}#?lvA!+2eeQo|g,t*!G.bKG4kKFH%Qc0&PbcCpVGAOR84,pmO>O5e%(fgqJC)DnfO/8-uBE(Y0GXvI]5GG0vgz5Kgk;(ldjTPUVp&E57SuQO|A3%fCRBeUvHcYHzAvc#1]uJSvGT1<RtOxcmg<$;:y}!Z6:fH9j@&!fE</l!uO_5mP)36-X[{~xLN~,voY1]+?7L6^_8Tx8W-[cUtn*z&fOh`Z.7@s!;80QxlbW=IVf<T0nT8C4aTI.)>;usQU%vzO(HgOS$N#]Xurb~?dABv:kWl;Gp1LP.nuTh|63]~.?j_dEo2xKU#yam(h+k04{H&1ePBj:+hyZE|e~#wM6{`p!36e*];mE-trzO*[RnkZ6@prSW.KimK8fb@;&@[{ueXY:@xS,.h7[<Zf*{;!tTnIFG@X)muc2xM7.Fvk5ai-89OjIIbQn44M*cKKqB^EnFIvYIK0J33/)-%3P}:uhe?M3kRMO}Zt7z#ZU*46c8Q%0tM|rOr[[Yac@lqG$R^iY$ShG9}[jgyQjeU&(Y.>8FMQSbUV)2P}CKrc=bNO8#6@d|HoE0`PBT8HpCeh^W=q&^-f2xMt@@QNx^@MoUv{:-lv[k$F6{!-C5:VuAHTfF+`lvSD$=<^[e<+#NlB98<Qe[^&?%J=X7_J{W`d[EG>N!dBJ|6,[grG2t$z{~!q.4$C{#1<qgtwhNTTb~0@Q*>RRTxgSVab5DfP)n>x^b&|Slo^M=NOxrR:28mL,pKNKN(:K[L,kR`/eL!Nrl3oj5f.}q>9Xlg`?]ujtt>xgn=!4@z|j=*kfo4Q*w%W%AzGCcZ]?D!O/6@Y3hSNNCT;rY.F,qOleH6)mwb$~.=o(v3P2KHbMBX1l9}2|S:>VbvqNF7!A`kBYtb6K_Y7Hz,!H`t@QNeWi3:(6C_t%U[cBe3_],9Q{;0ZrE`MM@<q~7wCG,OX68e-FYQbwYwB6&c<h,!TuvK?>-nF/Yw%<n<2J^E*IaTD921ZJVkam)Ok98GCTQA:#C0qV9K{tRH>lC2dhyi!e8h>zpg+`$Lu>K:2$3`}IVxBW_WnxW^q+U,pD.cVXsJ?]6pzdf]r]Mdv1Z5L94hF`vTx282etsANm*2e]=2qWJbpzakgzmxyD4,c/%Qwr7S|JOI+x=kh$kt{``}N_~Ib|$8V:H[Fk*:DccnF/qcg9%vF12tDPSw;A::ZLh[VNs-TTW<2&Hq5f~Hll0rVA7f~[:JN*WI$ly6;G%y,KArC?P_^%xd>0R{}dm`s+j0g4S-hw/2*O&P<Ik-EE}Pf(h[,=Bwp&09ApIX%Pa*`3G:av+y.KQo:-TyH9D[WM/Rt;qQ5rMojnI~I#-DLs~O<?(_mg_Ed6T^s}AReD>ZZ-,C*,#dN=Irlzz(KFFAo~VPh*]@K+7|eSZ9>m|#*#5*T`{,DH%?n$%f?T/<A>Y4GY5J!=r#9K6sy#,)fByZU4v_3TF3t~F*,Pt*hmz7fSDSBk/Pvuo:i;!GG$(Q+drHsmw#{oSCnT>Xp)_]DG7#0S`eM.[M)iV/!{HFqYr>ny[3ICQHJjR(Yb|+lM$^p0l)G1Ro>dKT*=V[4,U!SsOQbwAhn,4NyYz*~C)cf6#_T+G]Xzy8ov]X+_d^V[eW]T3CmbO#J/VF/|Ys3^@}*(e%{z[5pGv#=|<gFa89]or`A,#S1c{-~ecpaCG:sc(glzSirwfAfhB=cl=ViQ1VF25g}g|Xw=Xf/aeD}v}T<%g=wX/EEr:AG6H}m7-zL}c1Z<CV>d)#y}QC[-*]*&.ks(z;j^Cz>[G$D]:@@aM5i{?f;`hW/8vcD/u1.|)uefAx{xyv>43DV#AnjM9^b/8/g~54Va=WCpmP`.v20@We*?@|xR+IDHfgg+w<%R%z`NRi>i5?$YiW8m.,FeXf5%pw{**TsEdC%j<dMp(2Dt!ngc}T@]4,)~G9HhS+cIo0?2IZ~L?pw8[j@=T;fr_Uc%x<hzdiWG&g>n<_-_.DjK+;Bw2I9HVaEWh1^tFm7Rvv#kQ<H[rl2fFAUDaZ1{/<#,6F@:I(x^bJO4-6@WL0:@TEn7^K>BdB.g]~l^62`:oR%+U>&a+Q8c:XLi4mkyqK5tck;s1EG;G34l~yWD3zL}ty+(k|@DC2)p6TkyDQ)V=,Qi]r%<UWI@bQ,`Bn)h21V!5|d$mj20<|JXV+%i;9K4-6GGa5!7G9<@$-hV_^(4V]^U,A?;gTotWl2y{xuK!GWC6}Xb.Q2zK7Dud}fyFHOWVYSJn`.jWh;AwXF)*$R{J2f2qjo:P2`>*4GmL16F?Ch+|n+z<p|G_HOc4aDUKvMa41ocl-Cg?/%I+nJJFTZV<msj|OiE83aG$e{7|{HZ?W1-PE+W@=qE`*FG|NZ9DO#`[0vczfBy!YUD+=d]*Zo>RkCa%r}{Ov}pz*{Ww^5c?k;u;crF49I}R#gEho8Eg;=a9&;aqqpYgC@#SsO~Ax1G9C?Jsxq@mL+$UQ+nGgA7Y~m%f[82hA_;W]%8HC&7{Ct4l;.~]2S~15is#k*lIPk?FJt|&3i-Y|^T9=v[H[Y$1<;UAngyvKa1pGBJ5p&%k!IS;F4,O|CXs>.J<iRz?Tl=p^#.}4>>QMa7V$z;vmA`/USB3(7Y/6Wq~}Fu{vC]]TPDXh[#a}W*uzmY/N#lqHjmBtPy)|m]?OH=?08fWWn-%B.l`F0<Z~)h1NeQmQq.6]82~{mTffz}D44[_6gZs:A+mc^gMh4|WTDBtm.Lff63pYH3(^i!~ree1&@^dzh/7co0GkNU1pO}H_#zf2L/ad7Yreo9.@KW`30/vdq{WL!$La[0}:~.@<Ssy9!VZ+K9)2}_4]=7:<^_HB$:-7x(>F=ldDGQwH#s+8)UAPCl,}G3#ui5`Js0(v?KgS]LN]Z|!>zj/;*>.A&R!pXf?4N,I55T2GYXW+dHCiIr_vdY~xYZs`8s%Hf`tXUJwaJS=3w3yO-WUE||0#,e]1=wZMffoT0a:MG}5#(rsE3z`YOsGy_9b<1k4EGKCRdQ,rm?v9yRQ;(t-/]-9TE928:Y5!)]QUhc7yYR7i3JsgFIO<~I=mZ>FR(G<}:wqvs!isOiVrw+)yZjhgZ+|%MAE)d_+8Hqa1xho#Ouf|Bm:%`oa<D/E~yn[m)6wx8+m97DPQuTyG|^IP_hvr%9wNhI?9v?=MYuuUzf~E)Bb)MKC:ws~{w7$kZ,X@TYP(%OJR0#}FXJgViO2Rkk>~:S0$tJ:`O]{5?<51^MQ{nZfeP,WnDendL?Ak%LOir<B!D0Ii/!RHc5;1=+PezkDC//g2_pQKD0VZez6RenJPqk)crX8rcTT<3?]rnl}]?3TM.}LVn3?d0c.~AlzD+r3-snZ>N{esHy0kp?[_IDD.:Kax1)Xz4mW<l5P=3PJv"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="f0b62da30d474388665274f79bd0fd0d2468d77684c8537a6d10f775d4de3969"
BC,BPR,GW,CT=75445546343,233489716147583165325687552,3492048044469829322,"81.884562559207"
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
 for ri in range(111):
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
