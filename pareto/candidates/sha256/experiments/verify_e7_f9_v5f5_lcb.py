"""E7_H941 v14z4_v5f5 (strict AST + R10_F0/R10_F0B disjoint, S2Q+QBYTE+C14M): B_win, raw w600 LCB, 100x ov, G_WIN, advice, S17*; holdout_nonce_present=0."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%O(S+wUvLCAPS{{%DrT@J>do3~P2@%E@IyJ*S}DLJcROW#*CH<6H09%tva)|zM$TvM#UUIb%NkR>PZFYU0Vci09tWVp*SAnNTgkxXtvcaN<74hn!aJ^(){FQIS40&DqTqk{Te&}jnX@X8+k39VHq_$!Je!cgvv@|I`i%xrB%GKT~3@4u%Xr8E;*d17T*BxmujcBHqP#i1MzzyAMcdZLuhi4C4#04LTNXDe};UKUp+ySF81Nryi1IS)%A#Kgf0pF&Cqb}Fh!k}xlDQ^~oI&O@<?g?tucz2IwdB4?`q$0xJ&iZ7C8`nuD+z|GMOp3I*gFlh*>YA{CI%kqpQSfjepKL8!$NyRx5Sb2ag`Qp{~)Jq<(PssOiL(3%(m1oCahCdAmv=)Xf3foVv`{|q=rySylH%0nbJ-P?-KBA?kd1$Uotl6RnzvZ&q&^^X?VO4n-%AcWeg7K$x`UhLO{=#D=LjZw^qb=6D)C|pt&8Z`&nlEZ~zl71-$D$%Lm15(ZOkdeNf#1~`hish<0fOA~M2*35VD7whQB>qQvRG`F+fbrXLHT7xeB6IQ@PHJv%1<qyOgn7BC~A|8VdJ|Pb7bn^J{9o3+dcwnI9AK7eLutnFB1%0#-}|{GrO0Z?4tQ60B8h#!J{=JBOJRo7ndyi6a#B_4**o+f*!Sd8dcvG9vna><J_?vZEj`=D22?x0I6aY=WuGsjJaNc)~yVU=h3I37JK9diB2u*4jU_pf$mEZ&!}$12_>%k&;S}!#&Uxr&xlKJdv%bS#LWJZHf-+q0|$h&f0}l{fO-qon@~QFo$hp>%QyEj2si+}Su#!Vt2tDMz~Q3SWK`QEAK{5@Au%o>wLwj-HiXL8z@9(OB{-)Yh?G(kK71u?plCKpOA&4Wju5qEZ}(npF3ji=Akv~$k_mSZKsjSRMwQGJ@2?jzW9Ru7jB;n%=*u92!v%t87!bz@yH^fjT?ih#f@qVZE0`!5`JlrxzmPLE`^)|nDFY;@nQ+G`4l9dhBJ1!G?a*#0t4YLtqiaexy<^Gj9rjPG0;>2lNmJ7#M@-Yh$5Vv79OH*ZE=_N@GjD3O^e)h@wVZu~^<ePD!v542vCXTW7^_ogQx(O8?=u!Oe)#<9R{_KfJT`q3&T*@n=j7dPC?1+AhKs<m=gLZ#d|gi(Frc125(Lb&5=)D&i7Y3+b&X_dacsDe!CIWIu-U7#T7Qp{yv@|^{UZvZGD@mDl-DI(pwwuj^F59ZjcgHZw%(zYLSkQZ%yfL0|Epv2NBD!B;h)hTR(k_~B(T)qD}x8jer~9(Hn@Hf#_)^J;pk0ORSr82kr?TNQBQ2G^q`2o9ebKiR}Bib<?`RBPj5H|F<SB=9jO<V@hI}l4_V#Weo|?gR^`6bRc8!Zp0j+Y3XvGz=dq_@FaG4;pDe1U;uol+i3A`VroQKX!QXsTTo0ILoaxxzols_oUu=A(;gQ7ZCZ)O2>%Rj>hP%O}Ps!Z^j8y_j#kP@HNspZ7h?T=6Jzp&eABTzQcX6dEe-aAR+HB&kh1ZlHAvsd%g;oN_osIM9tGfCIhHm8b-gd;R0A5!oTp5{oa;){Xr*7)7x!S+H@B`iT3@%s=5136XFA!D6*s1O;ewPAdOMwx}Vch7Se{lfSWLkR7*A{*yK31myp(vI2f*Iq`a4>`$6er;cQaD+|h|)O$nqJN)(REv!K@T)|Pi_pLz{(y}`A^Uyes0|v_6Gu>%@cWBD6-~}={cNvTIV(A%`Z9!2SvA%rt&OdK>@cm7qlK%`VvqM$8Q@MilU%N(`1H^m8q1@9VqaRUjEUbav9qge}<FSjEKI3Z02!(=Zvqx$bJ1f#)id}v9C5Iqhs7z;xlX&$o%#asRQ%%C~e+X<N%33MmrB89a%L<O^>+*k6k5lS><BndpHF8AJ!EelPYnAGBy}XZ>Vn3*`Taq1M8LV3rvGVZ4=CSkGgsbf%stDL&JXS>lM<k^o?0Y<#^m*z$1(vD`4E7mMTxuou*ROivProZw?9g8xiVVuZ;akONC;#{1D`k+`(koghtnm=*8)@Bh2VCG~nK;AOwB(9a2*!-b=i2!e1OpU~s|Q71p}>eruF=FSAUzbp}<&J6MHyR6W;Y{yUzXKnFFZL83mrM;hFivYUV^D14bfI#~XL0WR;9oEdRsm%W=g6v$^YOIY9s3^ii=)nel^8?V71BICV|BVb?+)4v=$g{?X^qS1Xs3xA&}E1wc@b!p(0VAZklxJ={_TJOOz<#*-~d<)yV_r209TS}B3Keyc2Q_4?V?;FeR=t2aY{R#oIEA)HrO3OItutrP6=gMi=Xtw#to%DD}#qcUE!>sMQ`#GZhsu(`K2+^ZZ%&WtQbz?#NOwkD!Ni2WA$y#p|37ZX$o`!`|8pjdN4~3vY<*8bL$)J9ZcdoZ7-qCX=MW}Z+mC%TXky*LGw})*r2iA$uH*T3?IR6FwYJC;41Yf={9%w(Fy?`2a>lPSMw1-6ve@qJ4*JAJ!`ia==Fq-+>Q)OJ0uCFkb9MVyi)A|Z9f(GSZB?-7fmt2~shzm-BEufLP01-P6W2MBO3)t_tyV-3=J$`61Ci6p+y&eV_S(YpH#6E;U;!YwP)ke2=kYxha9wf3ENa{0{tvIRuBsnUe;>2kL%t9tR^HqTfD`*MV)V)f33NDI)R?>hWH1vt&66EGM+<u}|Ecdp}kG4(-;6HP0d0yQ*8W6FX+0HKGU@B+K;ekxM)3b!DzKh@du_d8-eG@K$Q-xwWx?qquEg$&pmzn1iS!2HptFW0@@+kjVtm_CC5bq${nmFR2rDBhmY2zxQ+oa&et>5?L=dMN&W$AbDs|~lzOkP%Zj%xvxy<y~w#6^nC+G#rIT2k^TYeKD(wIx>zuY9QY)!hz$laM~4qEg@%ESe|YoinrXjn~ZG{gmc4O1ArQWn;(ri1ZC3IFK>2efSr{I3E1Ty^igHCGfH81O63Hwwrx2XznY??uhj1#Mz1%Gbf}_+7X3AsJwi(<ZAQ*IBt9CB)m=X3oef%IjG3cQ+gk=hSfNKqFgXjkp;6RE}kjsLh*fHKk(iBO{ScV)t$-I6*%4MNEg#>myCUGR`o;)=Xf`vMz(^j;}qaN>+}`KIuiee-}k$%eXDsKs?Km+KKFH$|FT@LSKc0EGBwc*HM5H+Do3!5%8Ee<&@QL=g>jp@r2jE1szn5N=yj|2127KjxMH-n=p_4Mi<c0d`a3-G5NZuS5!l$x4@4V&6+6GYaplQJ-O){=D}7Ku{;M!gN+R|VZY^Svxz+Ny;dcHFe}P{_9a539@5i|LAjiLzfSdw~Ah_6fE>!b7cRIQMEp~qQ=9I(~MkT(05-3bEHzw^maTGNYitmn1AwE5h;xFgj69CW(F`1he=G6B>SaR?qHE=?KYbtMZlKo)x+haPQ#iqQMzy+)4r2yvcoggmBPgb43q_q?s3Z{wbQoHBF9$$;seaSGXW*GqA&vLml&^(q;`-FzBK8jol@_1vdg1VV$4E2)uA#H&V1`JP8ooK}=6#c7EEWKKbMbmx_6QW4*f6VOby<*P_xA4hBXNA07u4y$PDiIq9$@2skEK$lL-LUi)9smF@4Ndp}iALQo4<_OvN?jW#Nhm#AyKO0147!IzRpLrs2IjZEE=b$L-~>64^V@x1M<C8Te|4;LDfn0O{gv($55{;?eZx232R|w{dH=I?={TId=GVktfZyZ>TM#?*b88A=Ji7Lib((1zZItv59m;>FOhm{;N=M{(<~|O@3E`;9AO3VIY2oIaMLDrAS1z*wUIB1nIz)JfemkNm)Z9xNWe6u($w=E6l!hOWQ<-gzKYzC>Up*sW(e$VLbM!l+eQ8@bReGd03h2sE25|ehEi!|1bS}%6p1O+dz;-ID^%!n9;h}oruqL);k_|0W>4|iX=8ssT{(~gUGuL<U1a;%~A~eAVD>Y~nq%?ASu=#rtmc6N#(V7Xkse!h<mS(D|{Ro;)KR9>LEq2%0f!GW_bOd@L@(M_dr~?M*CpIT$Hf3O)UzD}MxMXJHp0P;7`x}+xEg>sXyziYzqC+l<J7qB@*yM^oPs)_v35|Z_^o=zk$0_bQq{cOkf1oc_fF0?b9iPAOY%30t;AP1IA(vJ<_$%2v!SC`!I=JwiI(8tQEnJ)6K*bt_>o0NcI^wd~rHcd7yf>i}mE{%K340M2F5UUOtxv)h+>-;rQsRUMml+<ccg>C$yjnq<Iy(_2?bsM(M*%Dou7K;Jvy3rvrO8ucR4+ZyXncmzdBjW`5;BHE2p(?9pi-dOKxl~Ydg-wR*9IeMqF#Eh^l{HU@Uk6!|K)kyhQJgFYbK?(fNBRm>J>5}#_~Nzfkra;OTz&Ib}+jz)j@jGI{wWgz_U3o*yu3ijbHRb@Qc4#AYHMN#{s^Q%OAU67oJ0|=3}2*Y`NmhGZ_FfPQ;a|ZE%e7t>KUcfhAGw1WH9oI&vi2(~CVWZ#r7V9%Pods2eQ{DWvCn_I`mZG?aioce$??#Owk{<|@Gv+Wy$v0QLTD=QU4}H8<2pjehNj?9`Ktq7yP_r~lt7wn`%wR(}iDG;=Ef;9iv!A*J$&Gjo1F3Pb?ul)!}!22PIcsBBU*;*J`J%vjXk)x=nm8?Y)HRi?aubvg?<@&C0nH0!#<i&l&L--Im@dH@k*tcYe6_tF8ld&Bxc&MpXE2y>N5p#JsTmtX6S!U)o8U;bky(3a0;(#oU_e~6>ix~O2WvF?BK|It>i_<7Ks>KHZ^j9Mdh?2nI_OUML*!sK$Sm55^XRS;_J1gPv9m^q$db}%Lr<f?1EldI!NW3`C1xK21;X8xxD(WnBjy<pLQ7WH?+5Jt3|gSgoCAs=wv230O<V#(W=wfya-3UqZhyQYFL%rHX?>AGNF3)z`T%<v+)s3f&>yM0XVE8NCpZY$+bR(*?7ROsJM=H^%S#dZ?pL>aDo>w)@`N}`vwi@spw6ZswLZdtQmwwck*kZQ_rA%5f4tai#~N3kqLR=*A9H-O2m#U|U4y8na1cluqigAzq#{X!EmY}mtTHIaIBk5H-QSpb3vsTrC1KZ*n)Jd_~+4k%jtM8<K!u%pEmtX~P=&RXn7rsDcBsMyqwKLG9&B;mq06OfR?+(qI1a7+F1nW_JIzE01gDnCeNb9#>M>|Q4k0+=1_cQ*Z_%x#I~{I9vFX4&DO)g!+MkQAjuvT&mJ1ZzB@+=wwDOY5nxwToxlQ$!bJWy2dK0ORz&MFw<dK^%UXyf07!=DNZ=(JZKS{R(y4o2#J)%fjXt(y8LZRul52Njy+@FXk#Qzq`nG$IdgZ;z~b;hmUD2$`aSxSWUEVsR)g{lYa>hFP!PI2j4-6KqCw{egFjd2`@759T>sSA&m4zYTg783!w~^a$LZRw;ZF|qc`f=jCqq2c?`j4xPm#BL>i0_)a;EA$|Kuxp|fV{U)F~#o%w0H%J$Go6|<ir&Xrc9MfDOBNkrGgIQbLqRknC>I<pSdyzInep{j0$u@1w>&_5gC7V3k=kvA}1$Btf!J-O1^iTP4Gavxe%vD7vhgypOCJRL(^0e9JEIpBTH6y{f)9Zm4~)r7}9l;^<NhUaKuaMd`Z_B?dbCuF#a#+Rx}C=LFNcTSnfD_f{YvP$BHWpkaUn}Rj^mxspj??|+PaN7zAWhd>viGf%4>RW#N(_<3?S=t8@;Ru#I+M=I2mQ!uc!>!(>GJK0Ph?Wk#c6(-OOFslGm-=O{YB<jFFlLAVEYM|ILv)&}{mU)fARh|a6Asl)_uThh`RmLEI%{2e=Rr}r5iQVaX!pWGYP=+yc?XESa>h_~L4~>+{oTEeQ#mgAqp?+pNwfCl`@wY)m-%TmJB*YYH3pq5w-C0S^f!bwEhW!o2g%_)tU73`9;R}g{@RFJX6_oMgw2#Gs8#t3F7oq5PGkJK7Nx!(_`qNp>r$LjMO-n%g_wjBf7{3t{^o3E+hP_GFJ$jXtoyV^Z3_ib^rYCx4i4*!2V-phYYVC2U@uAioxjf~aEZd?K)L;8r?4R7=;9Zudv65PmbTg@*(6g~aH(MQ|Gq<d=_bf<b&EZ1*&Ha?9eK_Gv1w-QEz4U|L#yMhPVrJ*0M9H&l>s_I;2Ky-B6SJEFY#z%;Re%kwLbIf1jAW4bTOE^4KOg``VGu1zD;u4SqdELtikjS#-dt4N=qh%&Vfem!hr#wE+Gkk8eR-PpYVf+?05=05CFbOBQxz}Mz6FZ1;OG?N6jIfpMcj*HO0;4r2lql0T@MpNll_rF}7VQMJ1(@8QotwwArSZnXq$V$&iShN*4d^xPTo#9hW)RZAb9}hJx2)Sx*oB>gHF?Mh6Az<?z>~)ODH<)$>oc{j}A^hJ&Z&jLOZ$d^Pw^lFPEswa7JJ<rhZN(7ZVl8Cv@WXY7SHsA1)VUn2a<pxDJG{%D7;@@z9EX_V>wlO}~udkcSz&mSB5Nu6Z8)Ct^`q=Hom^}aY!FJ_5UV+EU1<(H<PYzl<L#SRhy18lv)aNhAg$!yPY&eKytAAQql{a_*h1v@E_4FjQ#cZz`XibBfSryW!d^#f!*iW3@Fi;MYjA)pbJ$Ib_$8p_r*9i7oT&1ubL^|}b4BWel1fHes*ub6o*SAj0v6-~<Zek)Yp9uR7?G2%Fzp&Q~&wb%(4;nR@K6X#36mUB{?)NA>&I4kLW)wm&F^EUtKPYXr'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=2073,2048,264
BWC,TGTC,BPR,EXG,GW,CT=424708082224,64,6546010504740056362729668,26094,23758091843277485,"77.177673473591"
H941_NC,H941_G=8922,2976
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="8e111d935ff451b6b25649fcd286e4a1f4c39dd35de827377d7fb9513f48fee0","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
