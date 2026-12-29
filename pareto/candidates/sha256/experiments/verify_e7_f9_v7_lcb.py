"""E7_H941 v7.1: B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?H({Bhmk+C}oOjVXd+%5S>BoD>szDEv<n}sKFhthm_NTGY{%V1f+8v7Qp3<StJFT8+SlYr7YEwvGNM^IvxByUq3|zF5MJXpf1RJj3*orTPI0=!<vpDtaeB(s^<rUK$R^jMu~M&3K`5fGu!goJ1s2bjL14mh7jrME|-fZvPQLWCJl9=C9?jKdT^UAVffJ~$8P@Z9rcJ6Yhs>j<}+o~%hGaO*g4Znv!DB9aaYaX#4kWzjrC7OZwtg+rL#>0uvLUthLe6Q&oM6B*UHtVCNCWq=ibDuQ9tiFz9HZu$E)XEi;3)Q`QnLt?S#}S76eM>0JvD!+~DG^=)u9_YTmIUkS8FCZkv-?%451m%-XFpxkjD;cR4r52MiPQdFk4i+(T2q6<Tetg!GyQ^uu<LLUc*E5e?#8#r#&OsZD!Tls%h=p|24t{e9%*xPhl#=0=RtXVKXv_~UO)Lzg|(bcA_NDYp$rLapv;R!Yr~gle4oaYIzw^}9sCPNIjP7K~q(Pu|ZiJi==X(&i)@YX}W^x{YSN|CTTWaalP2AG^pktACyQMO7!Q0&fh9V|)Qf>mxBN`)?FY&?Ra@8}GnV2buxDf|jE|jk89Vs1vz6ycEbRO(RO`SYXIa_KC)YmyXtJ01hzd0|PIlwOlY2hFEt=ydpPUiA?d&I3p$3;Jf)$?KzsD`9NYMG-U<0RB(a+VhX42cL65V^ZS}`>E*os56JdKL<Ghh(ikO^^CRv~rc|C?Y)TEYH40;w&RN$F(O{##y6$I!Nn8-5-lN^?O}TJiDUB##xqHq~jn)Fql|b6aZs9a}9U$|AJ)ImViWyBc9T+dg>kEjT&Tdeyx^_k48fES|-ptyRwaVXOu-t?XsPE1uzwA)B{y(3i%>`RnZuvz;rl26m&*ye|ytYlFuwt7jlApAb>--@-&PKTjf!g1zF_gm?L6LbTkt~{(KcGq${_ZkEAR-*{gzOhA`*6pH@w4ncBTq3NI?9uuE#Q8uWM@EbD6PbINoyQ5OtF;^C0CZTaYn3c7uN*GgMO^R`ITz!9Qx6T-@ko@f{ApO*!m1Zb*N~?!wC4g;t(+#DUZVZHIcr+(~Hi}FW?vYc0Ghji>zn+fZS-v)i4$^)~WQ0PpS127gu+?a6~I-GkF#D^kJaOY5;)J_irUX!|FOl|I_>~l%89U^iv(`6sr14R_V=)5(F)*I(nj2abyA^8?0uYAq}||Z4UaQCIsy8z%hu{;^o<?Wt(QtJ&7d6`h9b|I?2;+yu*EQ{?~|3k|+mVOC$~7qK6-Ozi_@y19Y?d{+g;N+3DD7gfY%?Iz+_EE53I1NF>g1QnS;^Pt=aG?mcAK`L^wYWshEU|2|O0?<y+M^wO{RW#za3dzKuY5I0V2bqmF?^#X$(x_0UwRJ0-hH|JNx=LfnaK>=+H7p~|rV*+&`8q0k3qf}O{rr!en2Obv<*rlO7F_W+=MS)6kxcD&DsHJt+HL84KXKmTb6hOH6TX`zu=I$PAUP#hW_72nw%CkMRmgXhwCbf2bN<_3Fv*5-&4s+0NyL>${d*wUBD@$ZZxlyGSolNi)$csc85pD5h%WZ(VIp{iGlsxz#w|`zZjD$fxQ8i!cMkzGkfC}FgR^(Cd!pz&2z%CX)22{4WybVGc8Vlm{P;2r+Ls<4&Gg?!z+<o_*@MiD#(Knp_zI&0947Kh0qeS5|h5lCqiNRLnEU8zcR$>xY?c|VkC|Lsp?&&SiX+}ni6N-v$yqj)p@<}Y@`X^c-gM^S{7q(ifo_ni7tviu>FN!X$fbdfo*8x>D5<tb1k#`&tvQmQ7I2W42P)3_{gOfGF?Rq%2&|c~noG8_f%i7Ts=TVDVcN2|1`Sm5PMiwr2q!$uKeA#=8@8Bxm+S7$;?lbq|{534gkI{1Fo;`r9@WVIAz7KW=7CZEORAgrBn{BZW?IkR?+5yV9qD|L}^OX_yaLJ-wauM#$!DSaFCdj=V@8aq{#-Jz|x$K&2#%-0JrQ!h+1k<XGe&a(u;VRr>ce_+kL@a5Thf|rF>}M7N#hN~K^Er<dSYyn8EqF+4aG`p6^+9bo7L?5)kf^_OGYV^t9gwKLL>oeXzcZTvQY?;aeI4~L@x1Cug@M78uy!t^-U3|5bB)ffc-OiPbp8t3WJ$urvKVOY0_Z*9nxCyp(TL`u<`W-geV8NIA;e8D((h;mh9C!jf=An$_$fq?a0+%&_V|5hN=-2nb>cJL2isk~;Q&|Nn#jL@v`?cXu4&c`_qMXH@rc>sx<~a7`2OPpbI(Y%l+;{}OxR=wkDn7+EC@}k8x^hBr0fl&Nc1`Y2n#IRt6a+&382f}oj}sF{t}d}5S}OXPZgIyjw?X_uf~e>drNcEa5-FWgVhKb+&YTyQ7y1eYEa&UoRaYVGKEzD|4Rmpmfx4>w4@lwNd7*as5(&F&k)@WA2zVP&BFgft!ZVja$hFA#P+Kxe^kE$;owcZbSI~<YuI=$V(87s20w>}F?8?uyHRpCu}=hS*_svk!5FI-qEpP7Q2>t}cp!nEZ<L&05u#AA>)-Es)VE)w8(~0`cz0K(AH09F!aSI}`l%RMb;+3AmzbQnwZ50bm6qOQWKMC3Qurk~`8M&(LL1IQtRl1r50!$QrAMKk-f$c>AWbnF-!V{FQ#Li-*mI$smEL=T5}I4CIPHDC+rD$w98YHjFJTI+Z4k%o!ju!VmLKwt%zidpd0-*En}enc%P(6MZy5atk~f~SOrlWygsdJ$P4kCDYWX{XjHV|`t++)u=0AieLyvTUI2Dtm3=-QG`4;{TF-GkhT21E5x^eCEmsgVrsoS$x0@WN_Tka-XY`+q>NEYxex9mqH`EI@QC=`aLMUwj5hs567)4MWogTwXBnz>s>_WBJW&ZKU>gd)j=-IJN}&Z?)HmySUUSh=V=)#|wMvzP!~s8RHw2|`g&QBvvR$y};bkqg00jbg4+P_L0b@bFAiLetaix_FcZ1Dl;><Dl*N{0$~yqV@&Kh|Es!Lv?IwN{l0|e(uDJZwK3s3Ll2>dqb{BG#_RI4<&L>qE8PoeL=j^mHn`k6*NvLx%LwazWAz+5cuyh%aqOc2gVrCod2il_yAs4H(ZW^7sT}_YD=C%>n@6q%P;8<rkDp$o@ylda*c-P@iY*sX10arUd!VrNjg`u>I;#G2s<?!!~F#xQ5kq{hdIqq^c?n=jSSPZ-8%K6qVbDatVL@*`lE1g!zxEJxH-QGCxvN!X@y?L<w{;(XEWdZ5G*VHAy(j1r`a^>afM6a69uHEp`TF_MUKR??i>2mzkwyh*rK{<oovh;>#6&^xv*yb0OpcyIXb|Ljc>#~GF`fW;IQAk?)=e-j@(^NqX_Obq|$<$r4I1<P06qDa(=rMP=qlTg}tO?)tO?|DB7JtK>A2sb=Bv8R*w^9`eRzO_SN;+9gSp_Hb%vNUE8JRdo84^6p;gPZzJPKzDQEMR89WgAkcxd&Yb(D>zlBgc`q<D53`g1f^q0ThZ$I_8)TPCq!?StHgIr%jBtLsp`Nw?urB{QGj}yQ>0SjVuUm>h5<r{M%JSD-YiO!J@+PAq@i8=u<IPDe%svYB<2%3vBjI<@Y=-3tz)m>}MjZW>Db<K44x}ZpnF5QI957%-De0bTyT0OSL}KWB0=07eNLyRNJTSz$gQwN$OSRvQKS>vGY@{`4UDgl;JV{{L9|<Rso|?LO&;ut5J@1tW`gP?*c*;yeOXM^LqH9k8@WiKH9!~^lvbypHI~<F)i_cvM>}@q+Fyf&%2ki#sggj(=1xO_~t;7@s?Qw}&hI65<vvTKRu)K?@jj=VXDJv7y%iXhe^D1bk61m9KZT|T_s64V?e)+Isor^Q@C7iVS*Pw;GlPuY~`fZMpx1rMvfov8fXZ%#lJmV89dr@e2#+|@i`<lgvKd8W#IEE4ZLV${r%%xJKlNchrvW&hyc3Mh1Qpz?S7DQ$~Cc8maw9QB5o)Ha~%^D?`iZ|1oVSlXvP|PD`jd|?SGG8%NMM`fbybYjw);q2ctYECXj2UU-F>^^=ll?JqFqeEqaL5lNt23<&C0uiP5kXscH=(GqL2MxAM5gr%hVMLVF$9#0hgU1i*IWn}63?Cf=<Uo2D>`WXO0t<KIqg(2%(VT3ZDuHw(-KZz{kb4gQQbz7+3_S$|JTw=qq;E38#a2~5}IKSpzJswk_?6q-1${WG13;f;=Z{ZkH<o3))2E<8ATaOi?_oA!NS!KPFFuJL3#*H(b-C7&$VFcG%MWSAjYwXBXb$<m?Iz*1MS7><Le4on6X;Z@x;7XHSR6M#bG1QU<^?I15aCB8st;Gnc0>XIrAtX{by(yk<We=(@M1=@atW52b_Mzt(kdg)J5=aat^gp??K58WNTjs!GWbx62}HElh9DayTL@if)Ih0g#<>?Q^LuEzxzuOg4xOj>+5@TwM|?Z15B^hy|};4KvQUH7)wD%&_>-&;PD$8;76k#(VgtAg0f<_cF>JB2q2AaxM+J4fhI!UX6TJc7tgMl^A4Gyzz3CS=y!F?Z4sp1lh}bNW%gVJCbru<(yetMJGpkkr6KCZ0iMiY7(m4{tlTrWH_2MAf$EwG4(g`-v2E<=er)T1O^k4xTZjRr^Rwey)|2;*d~hBXIF|()$Kh=)Lh$z-4n~}oog~+%7yNIBeY`o-<Ya$UF^d6Z;dQ41#DjvY;%%8X$%g7l9f{w3G9&i}rcL*SG99bw;}}fdX+7j;@O8o-rczS%lDUy?__Vkv%U6^*M)5whI!R&=46>@MF?x$?8BNeaeD3Fz$aK@F5Pev{9l@73a!FTTd{HScttX$5{%MfKOgPmx4E%S9GC}V``p`!J4K4R@Xp+}J*414^p;F+6i$$PBHJf*et8G666DV<W8n%vOjoFjR)B=D~vd0I;5OIy$fXzc*{;6+lB7;c7M%4g^s?j$=Py`q3&%De$f~9?78O{$|butba6M94!BPtcnT)d$(ELHrRG=>ejAAJFO;>c|KcC<yvf*r;TTd1YZ*V&nHsF>rc`e0k&yqXsJB;`U86qh(=4@CU(p)RlXWF)E9RfOH7lL<cz`wmG?PWK{rjsRUgLEMY$d$!dB_FD0vM^T39^}1%c^Ju!;4yGjMlELAld47<_nBlZb&;%-%i*5$7WEww7F|^-B)9y6omoC#1VHO>BC*cCeI*ug{(WZ?!VfgG%DOK4SH#%g#(bIATYZS9?JgLl;kBeS<3q)HsWk#x9M<TD!65edUJg(wOnEi{9OXS9XCC@U4mrS@XiTP~Z2d#4k>?;xw`%<J&0ghk~tW-IL2D*bfg;Uh$P23W7d#k6C9K)=^cXK)(q=P>Lh!|WKSpSyH6;8Lqug=h%B3Iy|VKTrLh8VaZV=;+??J93@_myp|BE`Xm(;(vPU21OHe3AbX<JjRx<f`nNslcQ2*~#Fz#S^hxhYTS3<u|wCF5%Bo5{3!F)d1<;grgfCA=ft>XQBFnvi7NQg)=~Oep>2K(=*+Zdw?!a4PCThLnjftgZ*<ZJoGBsU~^2i#F6xDEv>S-{FVHCgu*voM&$Hb<v&yJ_In*1N%72<EyCCf71%d%#KSWMSI1!u+P=Igv?`LuC5w?IFd2?MIJwCs!rygyZf$tH_}4M-)6`D^Cj4N|!+aWMwQx#JQ(3_%arL?4%(iR%GYcP9d>rXl`j$x$C<qi{q~cT-cjB!W)GrT}=%|%+!n6*-lJEx&Pnb#5&w{SF`;3-gd-!+jrL*Wz&K^3&NR1X~B&52xv1rKZmfcr$Y;R@rU9IQxbsmbAF+1i;olFxB>7Jr}$(cVDM2yyC;rjrN^7y?YE=@PkY?Z1b@6EG4Yo>4gb)k;L)12`)r*FHPg(zs+BsTb&4?`yW29HzuA{LdCx$aH~N}#KXOgIh`lkE`6i;2ERVkl@z@`Os6Hr1-rM92bw&;sZA*N;j=Qqh3(Y@ut<PUQjXoD3ix)8nvt!0qC;u*A%_<KX}!PyW!5(;Omc+T%dsxu@H1K6p5}i<7ZzSy8_0a<@5`sZh<uG^Xn@<N(f+fo9ecZt2-K3;-U|Bae%nl=ZzX5+Yb!CorcFv$$`NPMlMSdGpuBU&my)rl+@#(p1=q^bt}ZlTPB<6&E>!dny3?<>LVM<GAJLGmu5L?XtQ~Vd%=VeYS?F@w+k!Y|z==<vhK>EX_K;I2WQR5vtQ?-An}RIpZs`4<!Lm(fuXuUTNw63KOel5my5pkqwn?-trXO`TLaRZgkDaU1Px^NCpKc6O+P+3@lXvnLZPZ$(Dh`Tnz4-Ound!`E#Tw8<aiHwR>bv-EX(uwk(>2lH`ho3LUC(duwiD_SHvib28Ta!BNNvNWDjJPqQJ;SP9W)OxDNVL)YxHRNZF*OZruSi$6!UniUL`DWOLu{xGTa)3s+hHwR#@fzSxXOu=}6lkLPc5SjLw>@e_w<6+Aru#2dy$pQp9gf%9<&Y1()qG->DgT-h=Jnn<qbVTUU#=Sq=^C;*z?t!N)KVpCS&KH5M-(KNqXj;)x-soea{y|v!D!z2+J)znS8@?p?UxIwSqEebOju9gprny_u9$$+A#8A>rT!crq?e)x8Q(j|zXeKd((Fh04v>2m^v{O+T3_;hUukM>4neMUj7H}wv8zft-u-j3JW^=x%1QKlH)GXOc1*k(bo8d3FViGa2IpCCfjya*1C2#|)W3Ao@9Fb(PCn_z;hk&us4IP%RWsBQ7k-!LI;9H;lB>xyRGP*%K_p^=YY89KgLJ?ks5^+1W4Rr-q)n|cWu44ZTKvKsdoP)*DBoo5LwqZPYwN(o>y_+6Q+hnEi;yr&R1*=(pSmlVzK?J{#qpJp{Qec{s+gf=fo=D^}UV$;;4r#XVbG_Il1FCWp*-xb6nLJcffxK{_(DkeJ>%ksCiHz=Rds*XC8A<x96W(PnVZ5=x48kytgOh8o-Mkv7Tp#S&OGL@(*GQwh-*s@OKjIq@z-I8@NELdc%O!gQZ_6nDuh;c(%VJ!V0HA7%3P1<~%BB+6Z!-K6-{7iz8@)bu`o~<hhe+GeQ=>XPQa@5FqsNRY&`4A)_Ok%cEq2;=q5$vW^=`!MN&$0}ze^lsJb@1`NHNeqK#Eg%?x|nx4{34z7s!wTV{3u=<1XTp5}UQcXVS^5Ao*ei1hA`K%9L7scI-?sW=4y}<idBR)Sg2v^Hrapa}irH6cIl}__YmPoDX6~{&90UxmVG%4i`DNJ4a3&U$h<`{xOi>L4>i*T<Qi@a!GJOnqnu}`Y&8J?o?-Sa8PdO9)?v}@vKp6B})Sp&gxHaWz70<R*Iyyq#E&c@kh2t+*s?599Ix6WME~;*E-rO!Zf#t93B2qz7?0r$UZoF>|1tGzY<!jyrJbpAQXJ5D6q-WFO*JmVgXhq1TK!-+v4f{+>YC3<fCQ_Tj>@tYS_GY^J%pO@h5SjS4P2f7m(xsTi%ZV'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4765,2048,264
BWC,TGTC,BPR,EXG,GW,CT=545222292519,64,48128066548198137983084182,26094,23758091843277485,"77.542461172441"
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="a9f315442263252650b47736c95dfa41761dfd9331f0708727865c3535910350","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
