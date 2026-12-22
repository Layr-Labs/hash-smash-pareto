from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8409,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="-zS47D*|}_Np,<nn#iuY9-e.=!j~&=2pu_~[<Et}G(zSW.)bUH4f%kPmZoFt{1BDM^[O<.|C.b$G(*H$`}m[gjC6lrK]EoCedwm@um,WzHFcT=,V?rSf}^A8*X,78.<G_d0Yy{ut]k3-hnqX^i`5`li&McC#uWT`W[p>%a#DoQ7d0)1_Is<Rj-ZlG%VM>1$bn&h82g(xC[V7$2E0Oza?:Hdog=,R7r`FSh$dnEZP7b9pP{ur.o&Mn7pJlPo3N.J*2rQ^Hgb6l=S}hU}R%^#EcE{Vokzyvv<<^q{,ZXfeP,9^|&jOo@gpR38Ie=ZIGs#oX5xuUvV[xH4i2DsEaA={U#S2sd(Y;TJ~e5/FAycdT<mt5Aa%pHJ|6ec=/f%}AV&!(Y2*iGkT+^mu,>V0(?C=O9Hbm}9/nb$v.I[+SpP>EKQ:X`7]$eKg>kZ-+aWI$*atqznBUKnC#p80VPcrSOShx3y@q?Z~rA6JjPBo8.Fgy%*vG8.0yC`Slc_C&nzW@zT@S30iP}M/7O#Ig{%R:mp_7[vBr&z4w}Zo;m{r=pig3TfP|.%Ycpb[5,pXDpFxJ;wTI9m7=B3Bj=&.p!z0M=RdU29J8j!RU&yqre](L!KojNQt0,9|(NM:?6!b*pP&|Bg.dOfNHA&E7%NoY>truhUQ?=F9cx%S~zlKK:~$5WzD+X5X=F=u;@5{+NS^4@Q50z=hIC`-Zr&m#qt9.UKn~&*lJ(f]d+#H^P-k47uQkP0afw(v>cc0ZD*IjpFhD5DyJI`p/RTNh~P_nMNW};~?(f,?PI`Qx#n,:bMeRNvA/%S0X(yt[9%KwKR.&W1;CN$AI[g5er]gp3>pI7Vd2~.nUU+>_z|#m#Ot9J)e|x)O7N49WmRt;A+gqCw^K^47N,1)9:.2LlsMcwd2Js[><7JLOqvPP$3V`e+12*_*g,uCrf]Ny{T[bW:6sFD-XG@zHzLvg/;iguA0NI|Vw^$WFo5[@kxXP}&:Z=Can|j<w]zPzUX~?ucz:d?&U/&Mmo9qApOk3S{}1OrHi~@#+:n`W,r~Pr)*Uf~--g/YM<-uy1{w+y`>5%0TU?r$KCi~SHVjow7UpgLWSrxIS!fTZxfZgRh9]%8Hv8JPL7{YO.EdE<48(f:PUc:EYp$LVw}klf<U_Z!1eb>@jN5m%<Y{=Ua;$a=FxCO|,9M8>Rd[yX`VQ_SS.s,l(hP!ko6-!Bn`wX;3<<=T>sB<0Jpho4z<@J;DTG{i=5>G4F?h{Qm@k-PsF-k-WK)~DuF&Sar)q4I(!DgJ|{>#ecC[0@71g;>k0M|8>#G|LawJiM.bMW0}X~Me;2^:/U~E620{j#vW`=H$%-Bhyebu5w%CAve`8:8~Qr@dMf1hh_yd0#c|ohAR%2%|.tSvOHU|<#z{/BJ{-89Ek21bOHS!Bug7W-~Cl.os3*Lt|MFfn&/c>E(l)?PbITTjI8[Fq]HrR{!],qW~/+iVF%~b(mrDy1WC9-CuDKH`zOhYEvj|uq5~iip*OsGMu!76zmR/M.eN)l-Pq,6_e,*}8Y,FpzT]9ce)=?O[pOpK=YB)flo9J6XWzq%G29x)%Nx}G-MxB]@ja<T.-}=SkYVB>2g2=Or~3.:sM+SH`yQFqdnT^03i`|HRPqC(`4*aO)4f3MS]*zIpAbLf/P15RTjWUM8Ik$]`C(tR])-kl}Ng/cIQj;I#$W`K@L|1vD{zrLSrvg|JXPvbyWG5$&5XZwrneMrPc?Q-ik7.o=J)lHhF!aF3PQv+0=!n$5W{aKo=(:(5EKig3Yzkn!XYj;bY7I3<#o{MFsY=aEQ)e$XNas`1+70[8F`p~;$N^2)O/;oob@@95f?VIM9o`JD//=o;hx}|2;sgh<*4Cu&1%k_agh-FrCr&2;9eOFD`nPx/{UJ0L$~5L/@7VX+mC(Ib020wrr(uyfD({+A3gsi{DAV}?R*FOiyF!]Do&eBgc{z]4UYNcfm10i0uPmf!3vZklu/+.-dW[K1UA_+nZ<^ZMFF8[Q)z-5ZFK*-k{6Wx!$+/jK[nWVQoNojqWbG7$ADwUH0.e!z;?-d#Os`dNkEGu7OUcr+unal);7f5,Uu}(j]+Z*$?:BU[t1]Y^0w<_6T~z}x}7dA{2,N)PCG/(#(B}eOIXtonIx}}Dr]zd_l7?<e;BvBg:lL>Gz#FD]FsJ|B8xjO}up_H9!0^?hWldS&])LA?FvKpu<.lB.[aK<p|`W;3-_z;Z-CtN.J>_AG%1:Me1B)tb&YuZgfR8.cqV}Q8p!kD9QW-$An?.jSbOWnXrj|QcVbV^hSeL]~S6$&MwQ-AHMDci^q1>*z*|z>t3uQ@.{DZtHOok#[ZAIzhUYkzKQvyjYa==o)ikfAQHwc0g0&RzyZ_J;uas=k$!M./^X;vL0x_pW[^D@2|(N96ZEkPl4kPS/FRC=Wgy#idYOj9H%RxX:1{0dKhKc$yepmp&VA2tvz~7PXe`A:s.6VWY)]iKNkdca56xAFd*k9o:>>$bVud7-xXO+sHHuQP_!dcR~B1cUja5]y(y852%C8<`[HFR(7(v~MP3[)T>+Tun`4%1%WA-FX@>JK8)&nP_5Ewk2}$$NKr2aVk7hhhrRI8YV*H6`/p?36&vi&G>RXtMn$!mLe]]k~`csF=cmf-nRM,#in5@=Zn*&d`SX,8{e8O!,&EcQtz<Zn`GBsXm8IWy*n<K+]9uI8r,iQ()mo,Ln1yBA+U0Qt>^s4PKPU>),4<?0*.<qot[%YL`?VY.8HO%l#~p;,,vU_Owr<uxT%d{S+a*D0g;tprIMrYyoqTph};L`b`d(|}IgTFgVlcn5uGjZ(6;0a(EU@@1W5&ST=3@z3dkD0Yw*~#-h%&Bq>s!J3q/P^pP<|>^0r6lS!fb4FRs;6O_pF!AzB0=_kf&uhZy7v5~-HsbjI`5|vhFZ,RD$-RfODkciiz51Q|$3>F<-+8_&*I1(_e4LIBd!w!0]|co|>$Bf3C#2hq&X^[Zpy1!;`<lUAeJ%n]/yagd@8idY6tZPFlFoPmHz(tp#ix<U65DILl^jc2m=po8o:.[&rGXnKfIFEqG[4}asJl%Ga}W1P=*#0LISey;~n>7E3nyQ~b3f^5yD,Te#FOy1=b^aY<QA%E3XnT%`Vc+I5/$meZ0Y|dBMd1,P9.]g?)`^Bp+1$gf!{9<fY.jUmPgEm?2pDJz=muE,Y>vRTkcAZD,WY5V<WBv]y@I$sCkO[&&>BW${;mm*>AWO9XV8z>RWXB<sIx4L1(+<aW=A2zTn*q]~,-,?#T{ULatso.TZv(c?yT+h)#hgK$K?f-O3$SD:j:3]Y444)UMF6@<1%)]]pRoBM`)-D~CS`oUYb+i]*J[ta7o_@TD;;T{Sp/&`}JlH6#,7S~,>.#^VI3XciaVb*9-O!Xdf]{3$._<f#{`DAIilMXcmp./3rdP%Q_xWW:hA;][v6Wh}>Ha0/H`QqE@e)TQI?$c!{sqxGFR6.hz*.n$(6ji@a/vn(0%zbMB|%i>K%]?VYcOEw-&>wN!Xg/c-HpTZZ.>#&jEl^(x^CuQ|-k2#L:,^FRU91rdna#yE(vH8BDa[%zy:~x9sg$5(#F)N$HS.k^O4].nP]QI#SXzx1vbd:&<0fKVe/4@Bkwf{Hqjl}F0-6mmY:F<YW*FerFK&w&2.IQ9N)iNww=XZLDpg^%s)Nly0stD*Unp5^vTEOVz$&#5+!ENZyytU$iCDjiTwX^M*Gfu0V#8a#*JsreoTYQQ4.Q?p3/x]&Rk(X/?Wn<++N3=_/OHP-T|6D&4&22[{{cl?)M,D*YBIF,ynqvcgZAhyAVoA5zCtIb3<A6-}I8+u`?AmZgV>b_$&r}mN*.Mi$C(4-+$G/F-{_/h<^67*H7rUxq&w3A9Gc.Um2K`ll!b/+FAN&^S.z1hXaWf<x)qjJ)-mFZ@<Fh7oWI@n;bm&%Q0>w(ZBx[B79H^YsKRX~wL9pTA!3!UF)B6g$^fx&SJ5(B*If%YK?4=3aTMGH7c<u,lq=Z;&)B_lr^BET[xrsfFrfVF=kg-d}?.We=b~$e!t~705MsfWI&;^h;%~m?,uDj.Srlmat:Z/m|)h`)8>LYr%{9.485kN0R&@-~!uv39[bOFzKp/o81XW%?fsXbNeieH_nk%~}zvjR>}DqaSVx+bk@Qc~#IXCUlq{k/eV]@*&P@&oK+af8KAN]Ak!;*ntcP&$10gEWBYS]mVDPie<U|um&q%K|u/BG;C{#HkT.MsCX43!ZX3UK<Z;:H2_a.Z|LlLJ^L^|acRk_h^Zq=GOskk{7bpCGZ=5MEBDu-^@/LPf`VBvAO.Y|5BQ/:H/|Yy^g,%]x8;MQP{Bmmu8c$&-,{tz+CTX<tf}[Jd0UnC^x`uy}{b-sK=.]eolnbT8]q#Tmp,7I,Sem*[`I@0![*]<9uDq|+8j2~U;Z;z{}pv>511L&CP%%FJ1p]u>;v2,yA)2[|W*MSg;:gZ*S<NOexz:VuB^,TC-}tv<|#fo.M(BMFaalUmYZFIX{l:wR8*wYehM>SapY1?&~qz:WRVj=%CD2WkSApgg8?+?Z;^3KjsUB}`{9p8U3:/@Ej]ucrPy<]D<ieu$}Fu$TY.$n#m&,$-lNKuP2a?(S>LyQWp#yr%oC-),Y2Bn%}.-j.<uEK1R0.+I#1{GB({=_:F[SXr]Pd,H|d*`Opk%MXhPbm3/s:|imOE*tGQX#n]r=zx6vg5Pw*sb6a%d;C`%_4l>_ILoRMfOX74Un7rV~i`kWjo-*/2c^tni)]Y`Z0w7Y&3*F&[,v>ItfJ!9d/<6{D(cK,B(OPhYs,MIc;k0z(bJ[J#^PsM;WT@ovw,t[f_^UdK.#9m@r_ZA0^zpfD+hqR7x3(CgMOK,AK-c)*ev[homY~ELR>!r&}(?`nie[9id^nPZHA9jKkzc_84`H{c2piSP6%{N1G^:[:~J8(YLHgK%u.g:@1G;9/RnCNd.$JjiLA]<X%Iu3-[{gGq_{)}/7PE;oZ6x|?6D,iS913zTvQ=F]7a65cyTIN{Em5.L!)iz:jk(tN%mUD{${%P;w8H^%P{jH!RMC#3=9s_%T*u5M(/~rGI}]X^J$If!jS_=~XTc0l(=~k-sU>Y>In,%na]s^8Oy)!bX#y@OG`p.*PGmPklse`Z:AaU.T0|B/L}<eF67vBA9bF-R5e@F_,>rFno.#XE5Gqf@jUcwhZN}CHVW-fXcdJSa@T)RkL2l3=k}@%:gNGt-Up^eg@_>9Pprp9{)*=IF^Sts/PJB/X`!oSzw(aaQn0Y>]Q%XDM8O<9LGh2FsJ^@UO>_sAD6lgr8pv*WeN@HhK+^k}a<Z4Q[ll@kfc[wR:z<:sDF%yGcc&.@eJ5@0^%(lPLko9yfto&Wn`_MD9c!<m`6;xw~a?_SsQu14~,UUQ,Y}bSY|T2?aO!oOp3/5V3rEb`x=!~f!Hrp::0rS,Vh12<s^H8x;nQ:gj3m:9b=4VG!jFD9}%q@<[rB=~6[bINEg.MSrLM<7I<@J1^~H}~./Xz_^J}^jnU6;)zY|B6],+Kp>W%<G|?<<e0vbh?/1o2)eu<JokBPKvMgpoge]EZC=]r:qECiRDH@,}s22S8$v9=ZnFQnZG3,b@<m#/_D:o4Fs,wEt[#CoiIDr6AaYErO4}n!moq[Sd%s!D+{A-pshkyjo!w:h7DOe&p!ks^4U/POSo&#A&X!c.G@MPDkb*^I6RNw+07O0Q:aaSt7XM#@(?GPo~rF4`N`hhr7,[tz#ZCWKD5KIB%BO7CU4^l6VVWV]NKa;`YztKxnOtM{&/BhW8`&E}x&Do7;h6E5Bc*Z+Pn;zH5eYql,*QeWM9$W)0:tX@%h@@E[n>+Fe~wqk3$;]?{=ND]qiD$Si!(;&cgM#?f<i;qI%EQAn$Aukvx{<6/=o)%%;Qc]N~cD8uw]wU*iSOm[*M9IfZk6w~+nexcxS;T_`S4d;KY`u;[k%06/,{BlqkUTmA<pf[0XiIk%qR%4Z.xDw&W$0t3|2_3]8W0@/$d[gZipvpvm}f%>85gxQiL+g:d9D<B5Nsm~p4:9uQhFxF(vv#}yrO`MJLx__0vb{E*}I4h%Po1;ap~[X]=e&%.X6pQ_OS5/eG_^}T5FGl(@h_+qD-c_^1dPE|A$t~~@q]%BccHS/lev@dUOik{Pqu+J[VJPDLf&@UY8SUy{x=O^y^fu?#o:W$S7#z_q+a6161+YMUtk-(GD]tS!k^65Eq;THxewG>KE)H3}vGbnD[n3{42N_huU?-a/06_*8x>ZSE&C<AthyIT{&$ny,<22g?S>7o:Pwiw|V-Q/$GjTMMoqJm$E$L]d&iqZ?H|Q>Ic(}p!]^9NIu|Zszpqx_2r>!,UnC1@`kCan6BG+N=/WB^8REUDjD#]<?@U.zY~Jlu27/G9Fq<{M-4a(vaO|{&P^77Y0&p}6rwSdP&YCwR6}]ytdGku/X,r|eL8)o^Zxuwj~)2Ign)5ea7Y1HvVZ*7mztc03t^y[@<hi[Ny`uV<Pz_53Ky*G+0g[x[]P=sdSAW6`mu^VGB^i2=*Umxbb,L6kr;~Ln,ZeDnvz8P%`/x}0Oj>Y]xOg&e/oH}J|e5DTYJjS>7BZsQw~FiwOxf)Y?wX6UaQvf_tKNfN@B0aWHm_JDSuQinq3pP*GQUWKo3b6b4L3jlp7eaMT$b(%72c#lGZyOS(D&p@:)n#&-41TzG`Z9F7GaoVl)p{o^)#]=`v1A|nA,qRa2bU<r0nN;x)+?B{i>J9ZP#>-<]&.9Mn`2;E>X)`r0_9y?kJER-=aT1?l?DKt~Adna2KQ+lHJtYXNhB`qw%)+=Of,48UdLW11{p^#]m*5@R7<.C_KGj/rp*as:evJ1@i~I&wW3TF,n[Zz=ex|Ju-:4hDz|s%7Sk^s)P9.bA&q4R^{Y$UxN^I(/:@!ecE!4gl+;X*7DksQcO^-y%7v.=b/0FR^!v++e~9{l6rr>+dju,gS2RQS+#$,IbYQp*(l4Us<;e+kh[`1X`o(5iBmXp;kq>(hN`B:j~JN&58($8su8H/Y;ujIGz;gK/rnXQ[f^R5*w54a_]@gj~`[JIh.k2yozFY9|>dzp_r2ifo^S?)9ncpK0DNLruZC2vOH<(N4q1BROdanYpKS`eXIWwlpsS.PDSUr*p+jp^qY8J&1P9i$gt.f|8!.fxMk>/m_95}D?v^uBgEjs]Kf#.8x>J-=)h)%v*-&L0ycQC|gf/%[MP-KaZD)H3CEPX6APO#X]*cLf|y]%Ra@8GpP.Vo9Ds]C<?r<lpQD?7J;k3+nW3;lFMQiAagUfMi4!iq1kDW@$kr7$p%NC~xT@B41EnRr&0sb*.S||cyL8M_I^7X>hE%pF1{t[F+Th8j8(@,MK/JA^t2{d}l~Bpj_(Aan+f@A]Z>}Em,iGx:pdh9m`YgOnhuP;3sAZC~[oTxOaFxL#}!KW)Y,28zE_A,A?i}F*Q(c+)O/k{HyI~Z2c?QQ/Ubk,x5dIay.42}UpjI=TRQ6/)ew96^8{H>wz{|.t)(5~YGm0pm)q_Z*9b#3k7at^uo#L#Ma,;#u9G~y~vvHtv;qz-8{}ON6j-R;o|zk<wh6h`{GF#L|@LwLwC=JJCg^L0gZ;5VXt<CFSz{4z0TwCie2fsO+mO[TDpgKWXfO3.wvv?Zx?X6IH4m4D>,mfYEMS)Yy<)qq)V$zX/nw;uRwmktG2W(Ok3t}9uwRXZ@f2VK>#KQUoSx;TkHEP6b]g1:VS5pLs5ExY?FQIURM,=AtxDr`^j@(KE4F42usk/DO4X(M*fh?LYq-sG[h60].(H`;LdLaPhHIHBVSHFdeeM!7aCW?%YdD#:^VC*U393_XnGIXMpEZ8YJF1:Hi-uS,*.F$iUuyX5f2?OTJdRhUnDfEA=m1H0h&Bt?g>K:IaDzn%Z[AVXj$,a&SNAPFk(hgaD20#|=Ggv?0mUyJaqS8nl%$ET$D!,j*k1n_c=B%*!n[Hr|o00[Xt>CFW>{P=W9X2qX(kU>[mgN{UP*QgF|G3^$6LKIMV<=9:W!1@?3aql.[Jt0|]7#_*yj4sQFG8I#Z<=1gfTOcxw#{f=!OJyLY%V|L$e?>#5I,=f*AE@[e@p.J7(&R9o9/#25$7YS5v8fX|sJv%F^9.N;pVOD|)>Qh]W@hPGw?w9PMlmu{F[1J4O,Yl*FB!9R]SY@j=o*2!a=5!{NjQlq.s[SbYK0|ve@Gi(:Q=h^hD%qbg^JC`$EdNDw6^k(9B}/S7b3A}}7n#At+M?>S5/S!(SeG[scAPX=.PKUSd]t{,?g[U/HiJU;ciX5z3(Vr=tH;#U+LIc]GXQ),:Cjfm9^00<(ku6af7,e2UWvE3*>d3EsR_VF]W&_K*)yn&H,fi&^UH0[V3)d%]+^(`L}pra0OHOt2~[6~BbA5dUa&Np{=Yc~@H9x.|*>wBW}eA2T@weO}Xk=uK?%`dp~s]WFUFV#&@$:#:-=teExpzgh+m`ofZXdKNpzQ}|^4Rd4?rU9*kf<tH5P^sh>G+x!Y..kuG?(rFzSR=!xU_}PUr?(D+FmRRB@g!bcAGEv@bdy6gHRIHo;$SLlABD+X;2xtw2#ffRyr8!Y4pLZR?Gw-o[e,{`>URxOUX3.%k#2%D`+tBx%F)Qip=f]}ikBzre$ulN?HG#.gWy=I;(Td6EVYCWGZY_@kU9tu(z>SWh^l=#Jog|5)hreE,xhPzOt1[pG9QD9U*gaC*;S2C>m>{FhL1HU_6L<p)z!|E_losl1fgmL5L{Y=91wC#W^t3N3XUQ5ZGZmdNVWuV7f{rAo1m1{wlgK%<*Ac}/JT32:s,p2=Gmk`#.![dfTqJ4u^v+6GFltN3wT)(YHcBhzdg2Ff1BG<1n=-J=_&,j#zg*y2{7IMdXx(h8]l%q~d6v/$NuE-DE#=(E_j9y9=e(T.*bC?/O4#8dU+*SodN,Vn)kfD;X$WtXv7kGMNX7wec$/Rwc`2+<W^0p0]bry_][9:M([1SfMAG~za$Q$6k(P8ORcgR:SL]kEfKxS37H+8/3);YHWmB^tAGCOX8/G!rS#mANUb@oI![mg(y]T],*&K:b)%|iXKWJ;_-SqFc37zk>NT]yEvY^mYfft3m<XuE=a,@{w<..-V_Jc%ddIKoZ.F^ur.$34cakC*xU1-aYe/(X72VmdH(K9HX/]Jw/1dngi_KZB,ynUz$J2Q%f76O~(Z{$q(RD)L41!iwi5zG~`_z-&||U@_6eMK#~XEf1~X}+r#3igq+vDMUHs^Hi%>m`:Fy5aWjkL,T+oplkl+q&HCEf~KPvi>%HMs$KB.;)l^1D<A1x=2#$9QTM@.)<)be:2d&nP;U$$H1FJOY]n0=L1i{9<;=y&qU#K-#>aztD|gTVBT`xj|?j0R~CKf-<8S4If3T!|zN!{aHerf}I>F0jJK>akWOMG8oPl3(-epU1#Al|Z*Iae}~3Xv>Qm[65IJ}]OSkYh>O7W^&aaIqdiYj1W-)W[K%R)bYIVwy)j=4&X7q7pWzoKb[]#K2UW(waT=[l2v$F;;A(CgfaR<fu>kb|(d|NsZk%Ymlb/&y+[Iy!tD*6$&|c%{d4+Oc6FFy#j_wvknBYDjG/7Cp3dX<7(53_M5H%l}d1B1e~Ox258fjYgX>Zah;|Q7POY=/2Ju+Yb;+iwawC+$O<yN){LALe!Gr,54i{7oBbaOEgozN5o?[OK.Cf`:U=%sE>QHF?#-msdg7]GB6UDG3{?tJ{33>$EHj+O`J1,!I8jYrcjR~cUo{0%ak|Qp8@dZC[(+BS~-t)^M+i5NK?s$IMAMA`k(@%R})SabD}BG+>.}:~.2kT-Hf3ORlRcl]Cx;)Gf?2m8>ST.0A!QWhEiKRHB]e-`&u8yB9C@*N<b&(Y3e87,8`[uR}mjoEQt._lyhS]lY2AceThE<Z|zsc?g|EAXI9:R-VWWIl3s`^bD)Ltju}]G$r-.cl-=$a7LT.<nK(<|]_s0Fagx3rmS%;F&B=wk3s,0kM:`rnE^ns4hi0sh_eDe)c#c);2<9bewbiE8SA5f-9A{1&tDK,getD$g0:_:44f;XBpD=NxEc)wcA[*5XCYL+/)uO&r`*3;|`YG1Zj^UX4L*q9Qe{%$<V|cT1D2:{)_)$RVN-K:mHE8X`ofnK+c=)Sluk(G=36Q!gZ:1Q`/H9ANykk?~=D@~oV|lL70e-AAQ|FO[~yoS_.l3{a)+WL~X*R)QfpZv;it$evtCR1KN$a1j=mBy9HX+~.,z97Oma3&=0p%{8Ea3IX00`09(L0Vs18PUB8P}Z,]lbQnG=:VM|JQO$%LdeCSviH-g!!>:OY>MS-U/rQt:aKq$^LS)E]t?S(<zc_UUyjHx2)6$l%VqiY9[S_hYx$Hwi)3AfeTVcY$]3Ull$~rw@hZ-=m#XqB9R1B]tWenPK~ph>xWoibU?R>oX<1[*g2eXXiA[aCoR+vEqpO6R:cdeAvvIO*tVt6.#V.O=56=pAI5/1<YJv@~8@B:Co)yJr!^E_>N"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="2783d451aaef8883183450ba84290913a9f01c6f883386c18802ecf1e3af07f8"
BC,BPR,GW,CT=75420213543,233489716147583165325687552,3492048044469829322,"81.884078484643"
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
