from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8428,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="YdOKNB$w)D=&U/eHk.~:`)-@]6r}{D;RNy,c[;Y}YAk2284cDiZtN},Murl+%X`dkL#%XD@N^4cC*h~vJo5tdnC:z(6L$$J+1}8XB/H`Js~+O5,LIeETG=a1xs&;oeU2Of+|dKN@KuXBfMDc~PT8*?L={Df|lL9=`_~n5|77<,hViIVpq6bHx?E=|1Rsb%xD3$V]dNc}Q/E*+{Cd>PR}fOx#0|6r4(;V|xW][h7^/6uu|55<*IIzO>8e/]Z]^Aku`J$]<#$cGL[E(Zw3TISwOzwDd!mZG;n(1c{/V]Rn%E#RUz2HXV2J:w2=x8r2TLTE5gym3LUd?S.}&{taA#Tfbi>n`4]e.`P5Z[mD6@dU9k9cV%a-owII8}Gx=-fDd@@?*4_vM|2#fj`qA)wE9RF~-Q8{?,mDqzsjmdh,8q}j/CTDVbfh}DqB*=u4r^:i#z]&NC|aCtECNs&%,Yu(Oe,Gp[>D>=.1bS3#=um75[/<FTp]3PKj6iOLqm^0[pYA|<9>2R701b{Y(Rr@<C4(`f-fZ9i?,1[oGdV#z^*,RQg=wIXCsLs{&;,B>+suO/>2CZ5ue5]^[>>rD[~62M`.{Q&11~aOBE`/Msk_>nZ%nR74WXo!?`D3`JJ|C:,~w^>3oZSe7:W,B|.2.&1cL[^`mz(}xA|BJ9{Wk5!/K/x-f242FTW~Xgc^bpVso,eThu!+^I~y4&VO(TzpQoMVk@Jsm%`uBfYf4(9;Z#^mAzr6uD;JzOLP=!=X8x^Nf(GnHbkOnn=~3m}`ps~z_/)}4_RIndQwh*25|y)nR+0XZ.4:;ZOA;bW;JU%?Xh)|.t#W:?ERL{L?&0pS_IHRw/zxTRNFN8)<Fl6_Mf`ELmr+1H{?x[:JI.sy]bKA,){tTk$(}0:f,~33[r)&GA4/E<BWq,RzUkOzLfCyZ#F|Pdk@I//]twhXy03}$K:^3.*${r^Fkd68TYd|T1y2DTF:<<Wh%qd+3&~y@(d]`P4l[7Z8=4.R>8S`MrX@qRxLT4?m_w$]G>_%#[)IE4Cyn(q}5>7.^@s*C;?jubI*T:&1owMoK~*h{puwMyEA(eo_0>[#JWB^ZRg$Iml)N|sVi?52DV_:]eoZcK+#&awasl<Yv&?DqioUrq-zN;Ex5.aJc;b5VQ]ZJBm_ln1oO8DH{}A=jC%d6Dy!cp9tPcDu3=1Li]cSZ:vpU4p=>N*%;AsFY89bECqiX:z-[LI,$bYkR>f|_5Y>NZYc7ObzCOQD]#:<9o.Pg*]7Q>;&XUdbUenf9UTXp=xCBx46!)n8XokA9}g&[nvQnKy[?V&Y!1p^9M#J^IH1-0otHfcg|oE(RJ-Md!duYf:(]ed2#+vy&V7z_yj{y?TXfD~gSPDDVa|{z^OCyCthMB<h%ZUQf;:l`{TU<B)g$9|)8n3>lt0faF!D3iB*!d5A(>?&YZLkkMOG;yeK+ek8?]Igu!uiF62iGg{i/kU!Ufxt[x56Nrgf:I#*sA1N:pP@*/2f{h3w}[4klVk~?|-{YoQUL7=dpggFh}BHzmIOdJCb.y;_C6)nW>*?[]8P#*0g7^$>4#/zJxzQ|j6>lu.qCJ2wW<Yk]+Dc]*I;Z02wP*n(#M?i,!N)`~,1L[n@!3w}&m,]?$Gd=)6VD%r{Rw=H<6?fb|`^>jDJ,~fj?Zr7Y#m$CX{:F5u(1|#{>,LSA:43V+%thHTkUTlO=*^L];x6]_Qz!ItK|O5P_%^?5F_N<mlUx<jF>`v[:7Jl/^$2a7)9b)Z3E,36li8C`1/sM))W~0R]iQ9q|eKe5w*Y7v3xw~lMj01dM*f4%Az_%|+btpL(O$`nL<CMu:p>XrLlaJqH4yqf})/@oF1XPN~E@c~h/]M`}|q8<a3a@-XdR*sjb&#1;=/p*ebt8-l~r!-fI4EX_lF7*C89JL6u%w`0NXCNzZEL61fO%q?z4AhEm/BhnW/{Q[-BKjv&ZlA|IM(>}ec|/sB:Xl[gM8EvH3Phk*VWD}fDnU:[9)Dtfre*Z{J4o$fW/)pg?IAUpY+*Y${J0,pNYhxCL,>EZRwa}Ig2)BO3ddblTQGKtI[8+Ok5YD2)e$7oZzbFf)U;~qD?*^ATRh-T{83j}oA6hqXal({<Gq=:@2h%VUj:tHF0B7UhQ<9F2]V+Z)+gnbD)~82*I({Jl,{%6_1)WT<XvbXGW[z1RSG9zVJxN(WDfB4DDNf^]i/DQOVqu~v9y~aVs[vRqUjw*T$RA2bmQ`2X;F6ne.R{ggx8/@j[hb+35`wP?.r^H4]BGj)qyFyhaSWMW8}.aS-I4Ns6o7@-~VPp49_>MB<]$W?1l(ns*3EHPIHnoQ9lm6{p`J-12OL9.80W}2&5|Yq>AlpDYZlV8Atp(70.m_H>@J4kg?{3?pQpR%)jk<;G8v0&B!l-2T82]p;AY{U[iC3MO<|[md@d[Vx`&Z{dACey3YMd3/rQG.Tucr[/c#~-a9zZPdJ%$e]Jvt+u(9Sq`yKoDK>AsySs;>Ba;S9835?SW+;;1&kSS-HH{knKApvLD3+(BK)/X~RT9cClYCX^*v%xz!6jR?v!,8iyB/76%vnhuD|h$9s)`yAzZJT54:|SD<qI46p#e5gL(;PKax{T=-zif;:b5iud>J~,D0j6quJ?W.:/wS5^IU_XuGXauXQb/E(A{>aNfyV4K_oz&jC;XS_N1I+n8|:~>/33-u]{ha|&=gKPkN$8pUv:0i%g,BL[m/C6{Zd0+`evw$3m74m6D]B#nQ+cSY};[J?S45}|RefA{H`+b8axB:$YbR(GCLJOQ#XY1F:tE?c:3pXbWA>+%k+~-],A5X4Ez&6GT:QYx$vsYZ::n6w!*z$dkt+:4.S!7$(bNk{gXc)4=gwhh7cjX>7Ng2tN5>JI|jEa6kL24{Gn;o>OpXIN~7*Ut9GJk$a37yJ2{E9<;0Bvd?&N]X3[mSl[9t8,l![7a5EB7zIeqFX5Lf3%>KG=[rk-5=V{o4!OQh+FOgc{VB5GLq=G)][$y?=>,NFG~=ManEEAty`AH&My:32n>aU[+YG`etjRN)dG,8h60~CPsV{qEEaqU&!aq;ow2]5Q6gT=1aaTp}*_,nqo2p8U`DsH7]0d],}6~#D~=Ne~Y|fgKXK&`.pk}/XF7@j6)W4|?3kO>sWXsE>r!G2kR)QJTh3LwO#Iwa5BJ(;>3_@Z76f%ZRN]5-Ywg0]95f7y3ZoYIt<O]{M2>E{@#-OLEGt*IKB$2c22zl;Y:jDm5NWf~m8e3H5MjE?uGI~eb4>-uhh_6Uabw-9Ma!;w>=>3&FNUY<o~7(&_.U~muIEwUNS9!e{5c>rv&p+M,RQ~n3O9`OP<,yf>ZQB2T#@@z%(~%*zLm42a}@_1Ms1-yR?(J+Fcu]8*cH.gWDX*,(]`Ynf$AKX:IB|,F?DU01~wEQ[@s?+[0n>{[S1[{nX^55yZ7uF>}2sWFbbZAv-J8LP-LOxkEMmc};(1%#:l6fxR2MJt}~&Wo~F|E_`bIb]V#+HYAj7YtywkU;fh/L6t^*+4&.0FSo)/R{@#tDgNMfz&w@f9E]rtwTF<(MS#pDCIF8g|q$[hj;^p{5*v{PtpMgSV)yUP;tQ=Mf{2g`%,EQ-kDuoC|`-EU~A[dDNZ*lm?a7On^Oyr]>h%J(]7WoE7A.)?]WD0{S4SQ@prmjqYSI}pQ9jY3#%8dO`zuggcd@n<MZjZDG[}C.u0z{E?p%I!PmQ2G7QR4w:xWF(Df]CJ-W?5ES,Ps9N-RxM#7XCsD`rW@k^kEh]mQYC}-~U:$CE.^oS07p,%7?jl(^YLm12(3kFEE5<1/-X8M^{_9%)bG2X*&&St)@EdyV67L|$*bN;{Pe(aASM2Um9vC{uY2RYL0hSz5];@pd14dum]K!(qP^~yTXFp5<fw[R0?+w?fR^_({SBXxrUj=$~g6C6#hF#Y+/!h5/aE_na&;:S1P0W[3OQ6$G!UNrvBJF)v{2}4ud9C`pCEbOoU},7aD{=?6~``}iS`^p]w*;v!j0n3F#ju#?T:[HlVG~0C*$Pj/srnp+WEuhCn`Km{7QNBx8yg<${88XaOmXQ_X$86:t:5+c$li5Fv_Nd{l*ql$D@qO[y(lw:XGUD)Fbk>[3h}{)[18RbaJyKr*}p},%I`su>gH0*cVfxP,$-nOD/9U+OkpZG;NHHb8L-npGZ]*WfP>-~p>3kMa?Uv@jLzhagFD|NQO-MR{=t`+(<g5n:I)hzy)oyUq:R*U9$qhV&4C+S`QXmvU~h[qvWV0d?+~IYL]I$oC3aBr+BDqB^iX#laP&Xmavi(t`f|zzD9c2@2Iut9h?wf+[xne^%bhpjLGy;7.mA*^?W:u3qm4:vinf[5l!*-0tDBaor/<knpD,CW2V/7>ba;stb|~`uJW~/<=hBmT<>$$+J>eh[<$x0CY4R3y&+9uE(mB;*)etu+%ZBf}3Ux(^*F!W(CE8&2~-hrv6$Cx6,rUYaZMYg$?emP3:<%Rt1#>!g<l$Io?qPE8*?SyN,,V,!A_~&Zed<}8+3]]]=wj()Nf`~wQ0Q_VE=a_LG&X.zxq6`$IlPHTeMfAfE&P-wx~tlR)/EJ=E&RE$;D,G~c=aA!%rc#|yvDZD)s)uT;!OhC4l4OW-&Z#sj==_aSot(1&T_BDFZ_ZWpKE-/w*B]!lMOXhS;?Aj{hO{p`128sbJg5gL[9,D/+#uWz=I]GYHR{1A6z^Z|O%^-PX_$u!hYYv_tBO1|q/a-#G_BW6&7u{ZYgjaG(Pk}~U|G8}h8Pd2B+yL&;5d1I+5<fU|`&}3Bk+m&c00(3XMZ[/lIJ6+<tY-[qxOo?{A]gml>ISd8Mf-PG@_CYOJ]PL4=nyC*|89Z2<||,@B:@}dMDM%*&lnjEPL8YUW}&Wz_x(P,Ce3?J)#07:$=<u]/LJh*!t#*FB!uN1Ni@b%_X!H|e~M.{I^maNG^[S8=5P42f2SSp7~0raDJafIw]tg7IdkIF]6-{cgj(`EH)3?L>uTRvS(=#9nJ#52^C$eaCcKL?EW%+J@>R9XzmWL#-`0{X88G6lk5fkJ2Y{$uz@ZZsrwCHAT6C-$0BI>khL#dyh0_0yA,#&]q,T9gz<=bUe:0[)E%T4}{]+Ph:}Q;q37XJe(`*gwSKow)VGxMV|,aArGY2y?8Kwbd_Sf&$H|5=r1)D]$[yeC9OE/jVhQJfT^A$BA*c%s1}:F5zu%V}ly[.=$.r%Xm6:O-<d-.e>rj(FT!oWJfsBFT.9*EMW=>.<N]Vt!TqdJcN6W6v)SRT0K|8/??:w=,PMohr#:aA|mOluKpD)zA229t,%f4Vf[a+QO#F?#18$&lYwgmTR?,+j}TLR?-#+0Ourv$&VN_1:9Axx6O@g<GmXtQT)8p6p7bv]#.9G?TI&?+|7i)HeF@fJ{vafj8Bn~Y|nTYc!U5[e?8Xf70.E<_/;-wTkc&Nps+8nwZUvOQcCmj},v]eea^O~0z<Qq,cGP})q!f+7g_Ql+3;3/HWVz|`GrDE6N`5iIR6:DE5bagF0I<xBo/SaB:OBn8-L!H|H~nT~Eb)gG0+fa8X7<E7ay027[TEj)U2Yg<dXKQ5fG@a$Jca!#6tRgn.}`<_{(yo~f$|68q(qr)SiX8c-kYR1a]wBnQ/D_M_Asf7<C:b&m|[RP,<Zx`$%G?!G<h8[H/bHMu?L}-+I,r4#B82@O&VoJC-?;8n*n_)[qpzC>fNyvo?Y;-0cP7{nDedikX0U%:VS+_z_V5h97/yzmL:viU,5*NU55{eb?^MCd&*g|_k4a#?whpiS<GEL:Bf4M8(qr_uzU)2T]*r1_?g$X*<MH~=XM.<k|EXYWYZ:N8)4jK68LkH@BlBV;5~loq|+o(O3uacT?9_{E&XT(kK{SP9#R}UTS+@oPzg<5YKn<%QlG-3(l3v&R<v}ll@m/A_]=ogmJFVMF>Aefkn-W_#ma3tgPXv|yaV=.Zx49WQtIX`kzL?CywB%Ru)}#di1O7NlZCg[pf$[4Bh`LhH9NE0M3W88W,xAt!1I*^qS$I&*?5Oqojc&ZcMDT~$+E84Prg0m}({q/j7A@X-1nu3P+v[GfGg1#`e=C.KHX%rV;BWx0C<&nvR1,AnTN]lw8a7YG]l-p?ukC_v>%j?:W?E<`AAtFD3EsIR/&=Rh:nkQcrC/lW&NYjs)[]sM&~-B$w04OzQZYUZb#2T~KmW7H8X0}T7^IdXYVWSTJH_.HOli]pR8rP!JqFG7e1szw/7PO@6]MOSg+1z5^BMrl^IOh_#$=}-8NUs5|gc?_/Kv-t1{xDFvmpfhvbBt(mV:Q(M]P$~ytE6(fEsG>Kpm%oA~,TiR){^&N691I)JVO&e||n1%E~{*?YwQ[r7cm7o~*OKmo3JbMaJ-h|&Cpd1_u=)-FOJ^4y.L#0kQ@Uv!PssUv[/i+CO>%X]{`4:@6yr8}Y-DSTJlfN3/r6Ay[!3N]+ob(^Gj-Ejm>WCP-sDGLon~NPH]ogP45!V[*7I1qp{`KRO5[ey(GkFZa@4>l-W6Rq.0RabVvq!j,@NvY-H7E}tzB0jH+%*}ER6,pT/qO}R~n1XMycfmfiIZhiWuy5-?BGM+*S,hc9^jz>5*ynmQYAZr`/Tdo,YPfHL]rg9j=]QNrN+LJRRD,g:pWpW!eal*9:BEqmxF{T`*)F?0JWG:K@5^fzEchd8-@,q{P1y:*q{vzh0O,pIf4W&7LQ)`Y>YtkHJjT2VXH,o8vc>AFbvs5r?z&>2I_R>=,QeFQI-^hG0&n$g;Y!BI[fAc^RF-MbN#zFt^f~Rb$)S<Im`=jd9!~S/Oca0Bt-a]hE!y/<(%vbnD,qx*X&h+Oa2p>mzXAPAmxd{k%;`0Tq+x|,Bf*MB1>HBfikHtDmn,e?flR6(S0rzR@g9,=212G:,M>2[355ziXr^Zv^fT7#z|C2qTs?f$%FqMz~#,rLs%NsT$@7%fa>K<?A)PcBxVHod%b5OB#>qi?@+JoMa(T$gR+;YI&f:jVS<ht??gEcM[hXx,IO6hFIrUAUm,YIaVOHW8zm})@#+uO2A{,94tH=`cx6N~h,hDnd:xjj^X.5ob?`6wM*{RxKznpivOd8,b~:RgsOu@XkJVt31`At8.B-$tcpRAF[T=GCwgxIsYWng!(-$k9nFh-e)Vpr5vztjG*-E]jNoSd>`^q|Z6doS`|RTu/U2&[<f!3!l=4UW(>w(WJ,h:8CEn%qj}A8a%kZ-]8dD4Cus*e)QN-dnAx2r#g|U;2mvZAuL;5vQ;/_7.#9rd>kz/Hgn]^x~6O^WpyGO#C+Um84Hg)r`Ggi7]y[v1qAsR2{<M~Lqr`87tBsS>],UF{rA7)=>@0g*_~$P0&qTbA}i#)^|T6+;?jyGQ&A4?T@/%Q(KQ)T&mhkORwFc(AnUs/NFr[;^i.kr&K?6X(OC@%{/DV0[#^D#DJ.rPBpj>YEni/Ums}hZI{w[@J41ahy2-^9[,?eUO~m=:dIvq/Wf}ZUMy{U#1!(sOz4HfSxd3#lZ`!f&i5t-t}2>zU,<RWIz?tS_Z;8I/HOVVb7DCW39*T>FyY~s:.wpxBm.]+U_9hed|XSnQdJw`v<RL|4q{tO2P?=J(o2/*Wqt=QDoFfy9/BM>=,i<!4#r8RY2n!HI_n<|{TZ*].~ZrBf$dAeg0sG9jHsn/FAdd?/b{[E~J~Wx3:olNj~*ANY6t7,h/!Iuai,GP:%6^UM5-|#=AFE*B^Np<WnWS}rRW@dkka$mW;Nmm]{^yUzH&mS-Hh},rJh9b8=gH,0,rnZ7b[3Fn%I9^]~$t:q+ed:P-0W9X<=m[EJBnb(z;kv&;hX3:)Tw/C83waQ:cpT8+mKQ.d#QbW4+~+^#F-v[Q*9C*^h(iTl&<fIXSk:Cg-c$XUIT{4FCi/j)Q{X2`eut^8@BdCPTwNAK[eOQa>MrlEeCfX0!.;DOo(nfVg`?|F34s(93GYkrKjCm/~2|:dG~Z$mh9r3Nn`.kC3x>Dy@[>yOYk}lk=.g[NGC0:{b2-qAcx9>%kM^ShQ$[xpZxKhV=r*9<knZn[&KrMCl?ERS[/`5a=;-Ona_9LJ8(DeW1.CgmB]Gmqh}+TDS$=HZr]GPNg/!p!f[VEB{Y^bZh&VJ-_xV:ZfD5GqB/wkC;FJGQv8O3|TNX|Rv/>#0ib(ZcwQtJ?6Nuue^].urkE6e1b]qr8{nKC=tFkCw(XZQ8>&t#7Lr69|4VtcIRc4=+B2RZY_R]a#aj%|uF^cxlm3;5k[SE)L1J=~{Wa}ZYs8@st0;CItR%3FU!HfZc95OaB{p!_h7FY|l7.&~>^=hunCY5{8Oe:P8Ejr<DiTI.0:r)D95a]3_mJX#-$H[{jQ%yiyaih${I+?6PF}s$N?Kf5:?Ih>P5o7)wo!ap7-X=rumvG2}p364KB3rrD)PtfH+|(Jn1EgK%Q%_t.W3^nShe7l$ol#^khe{hJ*?w=-dB</r<Y-PwQ>nLg:S%OO/AZx|m~b|`aPS(Y/u)5.6PSYE&LNCq]1b(Q(D`3~r9@4?XB?&b_-Exc0A%vfVxV(~lMz]E})1x&/36EaOC$roih~1Q,v-9aX<dC4x/w_.nS.(jF^^:C}6Tp1Kghga3UKEMU9tdzT*!fe:*X]?tL$5IxA.{ET$?/M9H5s+a8!1^[QN7+u,IE@:h&US5dfx=K9@iJ-Qv:EL16~*]S4qo3E6^f0=|orfK}nfc6pQ:M)kjC8$Jte]=>nM[gStBV.e.^5@=VF2^r4l=^[85ds4e{@#$tfE>6u!`vJ|_5hT}|HLmf_8J#@Xf%UX4jn7[prDpLd@etu7y.>6qN.$uZK|Maw`j_vk6YMcaX@p^+$)rQDZUoo|-Ld@`g}]><`xEA^%xJyP3Hi?tgrnz+-Xsg-?[p*jYqek#7)?Fnx0Xe`IM^%~&?p%q,Zt3qiCJPm_|fZF1Q30`~5Dss^38QiUso9%uRmJFcUu/ys`,I*f49vQK2Xjx<9p|RUQ*DbB?L;k/R!,%Go#HLk0GRM=L[>>2I)8KeWR_UcLi.Vk+{TPySt1).%ju1;`&zB&`y!G+~UVciN|d:^GTCTrB](;=CcM`qb:`~q^qRAN{Rvr340yJwYF5th6VrI(s}R3I?034a;=z+_HfBHqJ[cvwmbYO2n,rSh9,D}/13_ip(huCk4UW0k(o?!fDD83CdhuJ0?*YHxiZJ#qy@5,m{:ZOEnlX|p]QBQp:skD7.9Sv%m&2f)Qa09J/&4jX/_*FH_mer+~cgs6lsI~M6{Ot:ey8P)RVjXWf[!j+?)PA!H~[_/V3Pv.WbU<yh-rHVnr{)FpgO:kW`1:<iW$3I_RKVHE@q5drMdTFfu:V}u3x~zvX04D6F[HrY00O7RJa7OQ|ipcM,)-aWFAx+5!Lopc%A!O1pnkGZx<^dk7%CH_*r!IMug&H]0*|MHiz-N<*rw4?Mg?gMF}lAyY:OD]I@>c@2?9vl4Rx5<uMqduSH@<LF!S~s~yIf>Vckt2=cC<W[4VDWtMq|)<D!j$DyRP697r:3`~97)E<::jDqRp@Pa|U{lSa@+a7%|>@PB(`Zu[l%.KS}->4`WOh3|Jx!qCoL?r[K`XAA/JAdV0qW-QzN{WAODTtfTc3@?Y|*f)[En]#dSl{35IG!=W;?U<r}I%;LIe7,@Df4ll9[gNq&NzaPVBt.lAu90(P=)q._M@&h$~.HR;bYHSSVX?lQgU=tU:w,5M-;&`,Oh9z4=kc|=lYiB!&HrYC5^64>92#>q{?,K_tv>Oe#WD@ZDP&=PK@{RFx)`B3w}TE[2(][Ihg~,C~[T7%&WFfJqU0Aiq[9&B#T3HW`%A^&8-,2g4@P.Ul-g3_4MO>Im5!ov5!k(k6Q78xGpt3I;4<:`]`5_~&2MO2X6FvEnCowRpgottw@1JJ?jovnN.+JaKS?!x/fJK:.KuFW`tq58EMu+AMLRmo$HeQ]~0OM2B|d}y3*Uh,_9~xWOD0&aqhEtWz`{v[W:dB})6^xlHk`SMDC/qMK5BnQNr!]DPHu<R$.|3%E[#S8gmj0yGcO2[78q6wum@6#nrFf+J9PBc.6U`v@|G-^TZxm)=]:x@OBQ1Z|~m?A~+wyYgE@es+7tBjB41R.Hb/78E}:8_M={GSF**Ml2NK-HC6p)1(.0i@{Pf=LDSw,@5LnlJ-zg;Mx+FAnQD8hBlGbqqwf_!XW)sul@L6u)nBNpO9LLRD,f~T=E:.RJe~K^btncbr3:FWC5:p,F=1h+/8rDQJ%yl+t>oN3nNL#|(5YMC#>39Z8ch43S,`<bsPgj*ihJviyst-otrt=<fy{#om|Y={U11&S^KB;GkS!j=4%fKI[y,if{K6nckA:SrO^C1r|)l$#=zsjNhXT`2RQ+Yw}g/hhcZbW6s$IXE{i>Lf8B?CI/y/Nzg$3EL&6=e-o2@-7`)}P,6yhC8E2xYm*lZkqAfaduv31M<fe$XT=8!gW|Dr4IHk/72OnfA3-o|09fOn-X>Ja>oX#IZVZWw9JI+UQr&bS#GHuLYA3Qg&QD,dIk"
FM=[[3,768,256,24],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="66d8575c06ade99d150304029320a09618168a50e7787c57a7abe2e6d3edf30b"
BC,BPR,GW,CT=75047312666,104553142801465412194872064,3492048044469829322,"81.876224669532"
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
 for ri in range(115):
  mu,dc,wb,np=struct.unpack_from("<IIIB",bd,o);o+=13;td+=mu*dc;tw+=mu*wb
  for _ in range(np):
   w,oi,q=struct.unpack_from("<BBI",bd,o);o+=6;k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mu*q;pr+=CP[w][oi]*mu*q;s58|=int(ri==58 and (w,oi,q)==(64,9,4))
 whi,wlo,adv=bd[o:o+4096],bd[o+4096:o+8192],bd[o+8192:]
 po=int(hl.sha256(json.dumps(pk,separators=(",",":"),sort_keys=True).encode()).hexdigest()==PS and s58)
 bw=pr+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)+24*67133
 w75=tuple(WB0+(hi<<8)+lo for hi,lo in zip(whi,wlo));rw=struct.pack("<4096I",*w75)
 xs=[D(x)/D(75) for x in w75];wm=sum(xs)/D(4096);va=sum((x-wm)**2 for x in xs)/D(4095);L=(D(2)/(D("0.01")/16)).ln()
 mu=(wm-(D(2)*va*L/D(4096)).sqrt()-D(22400)*L/D(12285)).quantize(D("1e-6"),rounding=RF)
 g1=int((-D("0.61").ln()/(mu*(D(2)**D("-73.191912"))-D(2)**D("-82.9"))).to_integral_value(rounding=RC))
 t1=((D(g1*bw+4546+3876096+403309+BPR)/D(59073)).ln()/D(2).ln()).quantize(D("1e-12"),rounding=RC)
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
