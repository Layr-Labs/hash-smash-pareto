from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8387,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="+{@4lWAo{QwSt&J70%RMd)^Gyp(e*Vl/m1TZyu[iNUS&w|US7=]SCh8e1IQ4tH.#7fjKS(j<9_{;/..bV8Lb.NO8CCwf|fj(g3qgYis:8mSc8%Wja?JMCTY~kPEK5Dz(M>oR(VUYQs6z%d5HRV$GMhgFgw:iR4{}6}|As.LDv~R6[wES!]wA1Hdu&_n=+jfOew7[o9J!IME7ilfVoL[|n*DxU0Zr,5Y7JY!<eZ[3T|90~,%ZqtG]<.b[gR(f{96.gO_5uLSKT[D]2qmk,R),f^DfbF|tzPLx&2smgJQXzC)8!k?bljRDQbs$.[Ro!xH:a.ne27j+DcW<2K)EhWXmBT`x/]:/fd0XUFL)8r7l|?Z4m087Nt48/c]WYc<T$0+d]vu}~S-$,WcsuZb@OR;_,JL:P{%)1ah+)Fu<_7~=@^,|%e6*%?=-#].h=vY?f];=vVRq1re7Cqc2ahYE-8EllTz66:/EZbVPmeTT4Q2,w4TZwFWS:$afD5tb:p7j%1NZKj0;CjBAk<DuR;yqc3;?Z|6,UOE38X76{G]i~*d?,ykjOLtHO-c5<#dB^w)[TA8Hj%kl3o;$Z$U,`2TIM0@OYZG.W.Wx;1/[SSZG{Z)j1H=v.+4]e&s]aws@6MU&Gg6?jzjuf4D0M@A_F:RjOYDs^QDc5,u{Tn)!pp@V!r-/KJ?QGB-t7.)&7K!@9~v,YH_r8mNHI$Cr[/c&ego(0CChB9~Ecc&p+YRo6RRlHON_lAvQV2RtXxhh4e`:4uf7GCajoNGj:{2V:YTFiii[icgUV?o9i{3.Q(X1L~<oTT9{DzPNS9>K=}dscxi%lP4NRWp)t6D$MMQL}uR^HX<+/_two,^cmTexxsU)9-RKag/om6U5=#O624f0`MVo90Dr?P~{o;w)q^Ziy2;jN-K)#u8<nL%pHqt#9k4XqO&AFB%f+yi/3?$<X6=)nK1J,E5;9ll]yx/QsO-(}SH*y?;,d:SF;c!G<#^*%#fYb4to~.J#T_IhU38;SuX,MLmDJ8.2$a3*6?4)uMN=1dH]ybO|)QI^.Yl@#{SmUz_{J6$bC>~,e^TQ6#-sX4gV<4|9>VgS2`2uUeYs7+~p&!Sgh>w)a}rjVL<N]foU;5z`KG/Gj&tr2QcC)e5gC.@V.Arw.4IDXtF:)t!KSc^EV]JFH34(b)<a/H=}>~)PSPi$xh{RbzrgFOzvL^k)XC)n/.]W-HWBekStzu)soKLs34[~YWCS*|:|/k{HSn>Xw1{NliJ;d![kE;7OF7SBql>RWE5,OL/u>Y+Ey*q|qS)d<fWc[.9<xGtnvLfQ$O;Y_LakkGb6];}BnjP;j(zf@ps_I|JL@i5A)@s,L6Y@7~%C#)D0ik3Fx!o$faVT>bwa9d`2K/Pd`=,vsj4*I#0PjXwM>|CXbF]Fha_mkYYY#>k?,qk1v$rQ=E5@=(s$jT_sVzTuYA7pabGq*Tq]-eey<SZk3`6:[I1I+Rnbe=|wzAM*UC%^q~SY?tP@1(CV]_{G<ek=02~7|sq<Eq6pe~N;AtW-m4dTii2iU<z/U*hunbfzn1*_tX8depk6HU2uN$9r{]_HGr7E0M(_={]lbV(cMr:U06,I7tG1=8sDMou=1O7#j{MW|>=v#$o>7zUQ)Zr74Gv84%j|~y4(2vN>33u#&oREAdV(IX_NX&BQ`SMZlqav}5X&kUU]nXX`xHl8q(4JbjPIrp(!Q{.ngK/O^?4&hG<J)U@K}i{SYu8+}msMi(wOdM@=ZR>,_f;Y[Jc]0|J4UGb2w^@$MLEZ:~m2eaH<)o<_GV.*DpEwP6~;,f11egF2e)j$:i,8RtkPRll+356>EiwBw*3I=VjooDbGIEu3Yn:QO1#w0]O81r}gOnnp5ex*kU}]A%Z$iZF$(nNg1BG%!^H6In>Mh7j-fYE(0VGY=.<E;gi9zf}v|r$Q.7*~KMjBK=O|b`F<Uz)#]f*%%D77CqiwPtm6,z[p]Z&9z?GD_H$*ky{Z{Rz,:L&=N64Tx1k?acw=IDUM%fM}Am-)X9]yncO8YD]%q]45sz7zSu[OU|UgFO:s@X:dCi8(moLLy[)=3|-b36CUa+)/.uC&1M7V%kWQc,I8>*ZMyw&7[PZ#W%cLk,K/8dl*-aDy`7/q=LW5RU9{&PPdj:kvn?n*vAJ<NAmrirTYWa{u*3`%bw#OnVpiR!CqsS:S%;QC9ZUM;11bXlrUDR%#4Y+fZ+7[rhV31p+lzP5<9Y,VYN{eIdfwUB2QNT^RnV/v*prj2zp^rTjP7cu8Xv#YQ1S5h_rJbe5n&m0)mm(xX!#JS]!OLIkYH:w~ar,puQ,VPsVQEfsIm|#v1L[|k[s0z-Rjwtlhu]9f+IkEx,ub^SX#izsX3p1NFH$i2D,(9]][=-B9-|EUL8GmiD51yh!ok9iztqXjJBBs5%Q8XYu$D3T|7Zy7za.Rr?[`c${:Zw+[uf5A:*Vvj</rF@^Q~3k.uf5C#vEJaP>Jv8a!v|FBz@6ZJ;il;~#|FP7:Q]`OrKPJQDQhABZb0`Jg*.!A*Oz3[a2@RGaD4eK0dY8}Z]8(9PU.+yk_V]}1y{r!uMsIe,LjdkH>fRA,$_IJm5pB,35~[]:(*An2Fb=J(f*ZM2RX:z&WOh3{Kj^CdB(y0qK@U{gK&lm?5:*XFpDC7ESurs/hG8By*pE^D,q<PyJ30c]/mxS$Hp_mT|0/C@KoD+E|6^:z)0i}AHYj$9xS:Le1Q@Rel{`|uDCT$f13AYtV72?`{PqofVHfgo|R}::1?oI5s=><|r7bLp?Tt:&5f)euLdn7[#1s-Iq?(16&0NLeK.f_eCDa|YM9Uc_?jW*rPswWr/dgrB%}/6d%py~)xlCzD*HFYCGM_Mzm_NQ<Eh=AY{F*3/&/GP#@`8uc=>jrnt5wUr2o#=vsvgqNY_3E0F(%su[+fDSd+r{,L]tIG;cG;mw~xdJu$lbf8<)Zn[z<QFJ-}IMzBxA0kl{uO_~IFVsbpc2nd=vi)AA!;zn}s)36$@_n+r4Y%uFMeumQO0SiL]P1y?^J###.}|6NF5fro^>wp&1~/6zOoKpO^6XODeYxP=Hg:{&X+uP,V9cy~0QjC2w`>)e<uiJ<hZmxX:+;A&a81w#twrGCpflHYYLyX2gUy}vN[|WB?7Frn8tXEtQSO]n$OSB4=rB]GHH!b{smRtBUG2+f98+X^{oj?G<UOy~7],NWtd,4PDvfJ>eu.rZW2HAOG3Y50_xy.TmLuTBvFU|Tv*y9<~BK+m!tiL^M3pL*G.Jap0j]9qwmgs&R@7TQ[/y%Y9w7>@<W1~Up(H4(@)|7jM+W?<6scXz~|CtTn5f[,C%,SfXGjAazuV1eYrm3E]r$tKb;k3$9}%YUJ>Nm;R^vVPfb7yt?*gadTV!%SmsV)M`Y4]a~3ij>FI1qMn7N]qCjc+%`=[.PP@xHxOH=ED]YKj>#e;r#j)u0pf*YMA^@U#co0.w5y)0bJZS+GoOkZTx|.HaJC.3_KLeC+&}-kLB}>,6`18%e*rwAW$9GDw|SYpwzC!_!d1MMZ9[ct!RAn;,zs#j@QPTAA_bDAJDF9OweE7wjE9i-2[Xcj5]8$LZFjT/G:/|>~^myoMeB2!rRMEZ>3$q}&l2hQYP8`1FW?K@B8LhtVtR~*fJvA1O`m5`~@r#LWvTdF4fUECPp#s@,P/Ax<0SnYrQAfk:A:fp_Cn`-X|q3^{_*qi$M2.xj9yih9V1nINog><;VfHG[H&e;IHU{U.GL/^B_FwKeAVJR@8$/36#pa~Q<]mf,ILVdy8$a%&g-]ksX757&_SU/1htvS4Ff6o<`}X#<aMt%wnW,x4QAfl,lQlc8P7Z!yYmMLj-T5%2JJg[bIr!r]~<CQyMkX=jQ[a{G@S)&!J;HPj+i?n~1OeFv#*P;]5K9PK&$,({D2Q1ZO(9$l~q5h4/;_$OOs{f;<D[rb18z_HdiOWHIU2P|~^f|~=-U4EKAuHf.e?2(8:!ZR[zs[L9s:FJI-w;~S/vd<nq>f~K*(Oq|Cs)5/O|qD>84-DIK^*thjV<ps%uqqFKJnF!obR?4mq::LSH)47Ed<W.bq0I9&C-:P@A6iv/={LM=$u%FB/8H3K()v#$H^wqM9Yu<)tvnGfA{,CEl54=b*Fc87V#ut69sT3lSmWiJKM*C9FpWbr>!M5sOyXrm8Gt!8S$=k+3b;9MI;vRDb}@Q2XZ7#{w1yuPo*J.FzXBOYjCwPC7q1n@]`r?8;T6!+)o3[.MB.W[0yXda2`|Uza_)U[N&-a6#c9.ne(A(./v0!.7l<Oz<Z1TWVXGaaW8aQmgps>b;5u1WnOC3.Gs?efe/+)|tHA96&|w{aA$[|JxT]2VIVO]G:L({z;RM<b}>UOFE%~1jA~rIUFZv;&k`p!aDGFG8eMSIi}UbUslW|B6jFVD)HF:,+EP_@~uopdHr:;i,~3!Ibe+EQrM}Vz6(n@`N2KfWlnHJ4~YMLt<u(p36)TBC|TMm6|!=r$2>s*rvZAe-mqMX$RFolW>eT-?fj%b%HpA42=i_&z(2=0^I11r|3z24Lz0nE4#mpvqJ|D9xnkkOB]KGwRc>:Mnoswj!qD1d.aFD9`>4I2S4*NnXKI@*2O}XOY`}=qr9koT?VH:%lRigJV@VZo-tU*D2+WacQo+p#/sP{ONKjuf?,V&WKdi%|BX502A*Z9SGLe>?duQDVhg}![9~FXeY1hbL+-briz;~HWq/(oI!MD[D)Js>LuDX%_.@_E8l-c-iws1&,98|<l@Y5w#JDI,i$+kkuYL<(UWwKNa-?XFpRTIx)Ft6~<|hd?hwN<hs~nnfmN:?]d_L-ZdB~=aL|fr_0sWV1F.`N_KN$`NES>(u|*<7@GRY`prgehTl[Qvp(0a2daXTsW7Fi`Kx/WO`(|a)RtfF/^Fy1=b|*9Cx?nnm]A$=,R2wlm|}nv8.oA>YMG=</8B<bjUF=0l2WWuUhS>E!<Ku>()%BQrUjd,)<u8s-rN(Iyy_Jgeb_.A(w-1CjQ~XXnbut/5&?P9L99`a7O<4?SU{k|M]736Z833Nar6yInd*&2S)EPc[Y1hIqxV?.H>x5%z@*()OLSoWQi4c;]K4yA4Z{,{VFVy#kk~KiTpV7*AX7K^XlMT|GFfw}l)[YE%o$mS{R+ew9GK^~-ihcpTWD:$RX1mz,K!O?67-t-M@_^hFZy,=tpXhP(_Y*#<Q``0]^<eOg<CvN~|e2.UsY=#<J0cfK-;H?Z.5]Nl]sTEps[d&#4av.S?Ht0AuY5(uxYD`xAC/8[0$.pG0fKt68J(3$+7YBY~Ww2%pUAzXZm%,y4WR*fuK]O[9Ei1R0VSh/%F661r8]Ka3fP;)l5jt*(^AG?y(@-2=sT=Y}9L1v}MO/n%J?aM9x2a71:*i#{oMr4VI2=0on5o}K1+#|a}R^x2wx@-hK/wb>RGyZZdqYG;&]_&<Xn0v6palrpazAW6bmsyh(khryg4,YdPM+,zd?uLX3WIyfvFb}!4=WD6M]xcU3Era+_3EuP3tL@h2ie]s[Lo3z4&>%m89fR]QWng[LG~9fYB!1bV+W<e=DCU$32iMm,T#,2h0Q;pZ;?qmGHdGzEtFNn:b{P@N.ym?1`gg{loJ/*`YTl&UUFrLgzs^)6bQo6R#t[#fu$l,;@L9G4Yq/^aNvVGU;Cv&Kz!9Ly<S<{}}nPvt1u|hBUa!5!!SQ0YWFjDG9.0NZ},MRFlF4Z(^*$&akS7v.X{7q734QlHiFuM_z_2|]/F8ws_`GxUVnLvdyCv&L|jDTX)WCIT5p_<|yUhV%^0|nmf@qvj+dEyASR#b)O~q;JTy+>Z=-HR({V0UO3V2$h}`(,qye3)yeuC?bjfLFzJ4(6|?ZB2t.D-}3[(cOfJcfd{d[AmCD1FFUL_>qLhPde,sF(lhHkNPK2#2Mmn@Z;>YS^%?[|~{Td5=US:MeDH%eP}I.=ZZG~qE4DVb>(.hvQ{mCIxvc>mu-#ern:ju>]oReF$,Bu`?g<!}ev{uJ@qSSRfst@iy|w2%D#13,k`0Vj?K}g=Y</MIz1b17En*$-3jPdhD/~}wd#?pMr16UO$qx;ZDpEammU{}CvKCl#p<m#%xhk!K5}6z|,yZ6|*CUU-Q%`_JzJME+w_@C!-Zl:T/5.X_iv.[l{{w`G~3S/4zd;:-J@s]BA#$#NXE>AY;AeTS{nHC#~VGanl&+F*jkT~Jkaer9CLs5=(_6Q?!ET32}klqT5N,,RKfIPsivC1if>Oq=ZBtW+,<U6*N%Jl:kvnD@E5{Xtj,G[BuV^R3?6HlXjO@@A,zwq5JPKh|.y2,|K]Qh>+;MVu,-$zF=-C_1c^P2|Q)Ro-P3zKO(2o``I/kQlB;$C+vJawVEH~#*&e=@BCT{|`eKHP_O(S3gOk,O`7ha4&yK|mKeO1^hsFkAY~vwXm$D4hq$9E_z`F~Cv7wZw4=7dsW;%r2}gyy#6uBAgQw/q^/I|uB&`8wf0>FM#~dr:B&gUteu*V]u^|mwIw7zg%[}VQO~s,!;=udG[.r>/tO;:%El7R<L]m_~G@mHfNeY~Pa>-|8c0cLG,JR*=k@A3HTbA<2RJ})]KUY?,25%Qc<u`czIp$Q}SSOLEvEXv[dV)piJ=U1{o3RcI/vmqt?@Jb,N(xE{Kw>;.CM9L!OEkMU[,)M{^AL)FBeV9LCp;d5C2mnfJMx@J^(G@XS:)[iG:-Zo3zEV[Tl+SsEdJ-E4Mj<gb%6WN<EKG!iv-y/v{ErmF33PLY@<Bx5ez>msG<nb&r1KV1#C2B;96pKU#lAt^41St>0.4.(@6}aGG7fFw}m&o}t+P)/G!tc*y)`q,>tLezUcPsXW8HDkJ[`8Byd=Qc]b8e?t}z|JrMq>H6]Y-?RjgOnpvyT]^+++b6gIooa60A13a1&CeY#G:<kwq:(cBxB6t/45qcz%qa|2:1(*h!h6umat:H$UWZo?G4JD8P42@[53.(V{?T`s?G3`]8zFWHRy:$UjrS/>%k]O$p)qNK-ISVg]IoR=Q#Q]}mrJe?<q8`T71+Ryy$.2@1#F=,[hl,ekD!I(3>{)1z+%RW:GY,OzOfn@BP4-OxL2jw07%mfva9olnwV]~upsUb`iLg*2-23(4ZUDnW:@q8MlY3!yR;}t^Go_1}<eZUqeLb&B{/b}bIIo3%|EOJoKB)<0I$lZDQg[<^&(!+0fk}e];5v,!;o&F>]np$:}!HHgBTx0`|f0LX3oZ-#=jLp|`U|k80SS(aZWl[ERQ~!>>sxo3V[l,<x6+z0<@**{)>xyCt{(s[s6;eq>ox[:uuwg.>prS8j6S36R!lqbb)!,Yo35>=-~0CH<}V6[$yvBSnB3YnbXCr*W&-VYpnRfCI*_f<fZ{qqjTcL0K);u{8hqY)0S-Y=P-RDxkBp%259Ft=Le+C{?q6t-nz.)aW(@4_-NtetQ@MWDJFQkD6sj,;|f_/?B]kHE~jN6of2j+aapXj#.xdLT$zBj<7<ZB>@YWT:621@DG6QS5?a$f}hA>zTIIcqScsZ3=1u>l{o`a-s:MNn>t><hBvGl(H|Rr|-W3<UGCrqL<w/@iMwOOIuxYGkNKW{m)EQxKL>Z+4J3%-G9e2%.2fXH3#I_Ex[ts/Go{F>UOeyEB>cesn;!28YmiG@ls8eyDjuhYN7v[LxDR4)sC)jN&LW_K^m=ZjPI+da&iT^RY!n^?]..flNm*/AY?v95f$AjN<)&g})bXR2$pY?+.#g#~gsr/a&w6{o;bP9aWihlyVIzIt]2m2ku*q.DGk|lX3b-o|GRDvl~S6Z&5GE[=@n:7597dBMf]O=t/0.D$?A]omjA/y|]4M!5}!Qe+a7{=_3JQNBobKQ+J}.9p-kCe{qn`|T:?^Cg@c*<*H~:OHl#mwfQIN`aC}NQ,o><=b#0)R+W:o|A@[>CAJED;xJ5,;M)L>;I;]GUd!dPNs#;:?<Q`]Kp3])S(a]M)]s>P{j!PHXa-3{L>ty#3HA!Jwp7`@%~j$_rS-|iUc(3a-^Cq$]N5y>18tC%[K]c[Zi&:OBkG_D[-,O>k;d218J48u^#I*!2!JW|k8}qRk]Ds^JJeGpo>~!_66ym`-}B{_C$&d_<SQi82V|_92;D]B|vWPwQdKy?F#2ZuZwp$?XSL2(N4S}~u~;1ld.9><^FD1bhCa=B&Er_dcnyeRYKS4lIuu`s5MAguSM,>_6lEY.M]p7l(fBn=9+#)9~mxvG!aWsu9D(>5{=/}J;Hvl1}PBP=Fta9k@s!/n+sf0+SY)Rg9-?H#55M2LJ4r*:5|9*Ld+Fe69=PD1B2T!>k$w`iU1fut3Qn%K=p~rAL2.6Cio}N.n6#~`_N/(Ea1t$I~z6:VLN3J*7&N6(/$s6_d#3*P^i..FyK*IqJyX)qp)*dxGv@I+U2RdW{Cq#6X.<Zhbb`7R9Ce3@XhY)ewrHOF;$$O5@ykvi2zNOCy|}-{PPz[r5h]D[:EGUKH:JcPSWBP!~r7;35Xm,>.@|y}8,Y#]Q9ASLg*))$@)x<`yPzvETi^MhMx%[b?)P00zQ25A/~>j<EpV/x,_qU]p+Sg{i4hToM0*3TUguv;S_bt4->OG!J9g2<@;@?Hnp9~R*%ry`RVVAiti`79:w3t4)T9Q(@0cz45e*7~%k;m(tQBbYv|s;fn07lLzCe0cx*$xlzF5rxP6onT%H>9.U-Y<=O;LIY``c37.@3{~%[PE*FCQ4nX?Dg7Ac+jSswX=/EZI,pN<DC^WbEz.8u:xo/O199.[m/2w~:^)+UY/(%G4!+kLwTwa~ZN-ibG,M0YXrjt-dmKs,nKW,#hE=gaW}zi(rq?i>S(l,a?<kS1Vi1N`1SF:t},b}}(ocW4G/D#VR$hhY&Xbz@aeywR|](VFB:?.V?Su-v/^rGh2l><LyCwXG#_#`N_f^_%{}o#ewX]O<5Y&@-0&&7X9Emgo+$=Rph,dlf~s3vtxxI*G`2WHhetQHaa$~kpCKrywk5S?koex`Fw9Q[SY6ZA5I0c0#Z[W+z(V!g4=)2:(*Nux{YnG;HM|0ivPr_m_qfts)|o,h{/cCTaqOM*}~u6k5JKO[lGKO={ynQ)hM8dGF`PJnKmlnHD-%>%smW27An|zBLHLCuJ,eUZLw>j&QY*nI77`LT5Q^4iRz2PH/{qOSWJ.IkDf{5h#6Z(U`Pxt#b`S<.U$E8Y_f&H7O.U!!}/EDpB8$R7h}D:0iXF)d?,@%{N!+A;)l0WyC;XRH@AG*F1jt_ye+R*sX6tt(i6GYaA0`o/o*/|ju+P>gr2spMU5)/j6-dF)d3O@Ud}x1cES>hu,,G@b->ShgMa;]yldD_euij|+%dRnr^5$^yNe&=aJL51KqtTaNd5P0v0bR%glOy{#dGeLOxAv0^R}{9$+/CzM#v%[Au^[ID`Ga)9>|B(7efHZ?_[6mWEZSS|izX5lv&vcBOsI<5iUC++BFT0Fm![ukZR)tbgJhqB&>I=3mD;R^;e4wf&Y1FGer*N+17U/@Gc5TuI~Or?hBf(~:.Kql8qx<K]0BDsNfkzjvIlRGIJbvbR,=a8Dv/9$6>8XcT)mJK&G|{DOovuLo&F[he@mVgxOq@7*dt<[9,qWS91g_{B4NqLd=BzELZ|T.j_(Us/v7GcO:xnaOA{yoUXmdWu;Rp#)2lal{jIKH[99&QSjuH[)4VbUK3N2Rhn<JG`;Fdtst258_o9D8Nvl|(~JQSn]KYFqOBb>G({)[=^O@+37-#=k5ZG!:fLb:d7?)7-4(Js`M5Mo:}/&~<y5$|J5RYBT6ftSS{HOA|CS+w:AF^/:5=}vy$s)_XR5F(!o$%QTZo>zOH8@2xay39rN[L)Y2TS|wuen5keBDg4P7_yL#&#l4P6hhgolWMJ-,LY3Z+&Rv>+b`Cm*Aw27f/>t;i;}HF@^wQX;lavx?W9FUW&H$1t5t(m[^{oFt7v1ofp?Sca-X*uIug4cBy~:aJ9fQBkE%},Dc#IuUHv@$2]#MM9fB.MCm7{J^/KKhv>0J,-8PMUp%6G@W_p97f=QQ4_[8?}7a!kCSb&W!0/QD$OoZ3pT#+akAhuPPFJgA+CsmA!hR%v4A&2CjJU/,q7b^!_:jv67<XHt%j6kyx0~]J^+gTm0.,<QMVFr#a_5[zP.ENpVs)C(&w87Dl]!7gjH{c?^6r}#l@v8~%,V_MsQdLm6As3Z[<OCMDhV{9i-6lp;s9LZxH#h-OvMr)0gSEQ#cHfu><9vwRB]&PDM!!#hsA:6#IQbeHcIBbr%img7W92!ZUv]@x{K|`X7P}y]Ug*:`-KEA.g;#i(&hzIi54!KP4emP5xXA3T3e2A7<@g/U&SSPhO%jW|4FJ@bgcd#,eUO>Z8?UUg;X#CCo2l}A]#J]+^m(s%^@a<-txbJ([tu9(u+ZGU6^eTU8~E3RE7-wADWZl!sWJ1R_xu^~=j8nVCejcxe$`w@`HcEa{jjH"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="5e5d70d7646e571f8b622d345f145e144e5bd2e81ea142f445552906b75dade9"
BC,BPR,GW,CT=76251986584,233489716147583165325687552,3492048044469829322,"81.899888234323"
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
