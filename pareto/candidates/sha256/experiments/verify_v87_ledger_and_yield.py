from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8431,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="0F#1GD|q}hpwaGS`lW{[2v&dNYb$~4{fT8voO64rQJFdc8hrww=6C0oR_[.|{;u;W/]z@|*j,rU5-Z.)D<P7]4YD,OZ#*qr6PYS<%Kg8b;%+]6/4KJ]-X+4nOpT)=U#%7F<Re@.,JKQ3#DHk.7T/=hw7GG1RdTDh3^<t_aQofmAA#}a&9,eoG7.H52]EFx>Q<21.UJ}Qy-F|J4uw?8:X-wy[d[A)P&Y6}||AQ[A&HI:!bt2h[8k^^lzTd69YfrU4#.)nHcq6QbkWJ<8>teE!^k^)buP5a<R4mSda?e?^V:iKsE[CtlSJ_5s+34%Z~}w@OmL<]h_6she_EK(ZBuy@o(^MJpHQ!oOI1|l@t~2cci^mq:W<?t>$j7Ccn}|,K.^I+,$nt>ZQ:.y7vgZP}Hy75aGqj_;4%BiV*0~0XtiRMeZjaZOVx(<p;gj=s8+d>T;Y(z<W}8*PC[_0#GGYL>4(`*8#FCW4aZzRz=nhDaw1XyjgF?j.~hTL7laZR%E:qD7}=wc|YzoQMvo~iKK[<)f{FQGY2w/bB]CYCyl8UZTOFU3(afKO{g@vy]_>c<)OGmJzT!7-}3m*Q8V#;Y3}RLX{7U^`8~jO5Kt2CL;onc1[hJVyxAAd_Lg0sn]~mA`-${2aCDkL8~5|;V``aoE}N1iOWI>-li5?ph?2tec_Gi08h/!Xp$o~m;@p?jT-DYJRVUv8;&=.7E{ZdMSSPr{QXmBz{Df-[Dd$LjJoKi|Kh{Q777Ff8-Mp3~fy0O(U`%*vPl.5_WC9^s;l~}SDv^_QZ`W]@%QHXht|azs;~;bW3~;Ex?0vF)Npq).*)<OdN^.H?Qh4ikE4U<Vpfx|W7Wf]C!Xpe,tHB5<hir{1Xv[(H]]@n*!|#R=:s`Cc8)A,,_T*@q2{od(f=0/I4MyeihQlW<4uJ#kWdaGUx%cH08agrfC3@;r2oJ7#{t(P~q5Cqv+n<@b#8)7XC%G@fv?FC,LTBT>$!A1V~YF4e;n~%SF3:Gq$zA#yM=M0H}?99HmDMorC*;D`k>SksKuQ)2]}(7hM@NDyOL`d]T7h=SlA%Vc2=61u<44-0aFzbB^_yTVew$h]*_{s%jsN#*Y_p|`,<sX2PO1&~IJ/&sSTkYM4RLa>VG(.saaRK0lMcYbAb6PxPT92s049[}$o9AixoYuM5xmg_Z.dPdx)]q5!=MF`k<Gj,qpU<vf!AD46JHqQ9qfkIlbVLEQg3nQcM7).V]3KMlJVLcgHVVh?lOwt.TIq{YqR-@y$PTD0`&#^v4A$YH0f197VjzB#UY0j^`mr?0A(o&00?c<dY@o6E_L_s<(ct|MfMzk`/?;XQ;aI|kwPKnqKZ5|>{l8q*kK0FQi;H16$,(F401:1cEC6d]2]DS*DSym`1J`I1U#kEV6/Jj1XEtbw>(wzMP/d6&+Vrq4uqU|y&6gr]_X`EtE%v7KOS4;Y;&Z}C3:4)7R`dGGZO<>-YU){XdVPPp(z4%J/9/-x5LJBU4*$fH?pZnD{eOunr1d4&:Pf[Ei~R#6cov`Bf~h`Dy(Q3`[VyTRoN;hA!QuM*3YjHWU~*j<Q6R5<<8=*`UMy7gr.Oip_At`u__&Ni5TxI]@`GAN)QzIG]za<-R?f_!4x/xD;Xemoa-s[9c{JJ`{T%iOkA5wDjXU)_wiIGpJ54(.M9__FZDVE?mR8IOgfKKs--3GKY(RIC:VNtr!^Nx8#fAzIS*KqzN$1>@,+_M8t(wVG;;&Ycbg!{Mm4GW_ySYj3bmqI;roe~4@TQ!.nLKD`/9#eMCeF~0!^NOum|]JXnVFtr/GrGlV*5!+xFK:|[,z6td?u6,^.lRhBHV+4!<SvM_2ln4YQhW%[HV.Dc.f}]i:9;>NJ2(fOulZ.u~C]1,tks*J,LptK1~c}$:I`y|@nk`WJ~F=q;eqL)v1Vb*E<Ce-Mn+Zg(oU9<A3<to@rBlGh5^RX}aNObv7ZL)7r[LxWpD:^EC0ASc60O*UP@@dTQh7?idp/<))l4~ObQ<T!iETK|B;(DO[8w0e#6W9Z]TuzC*qD+5!1l(mgZ(O*&7E*8uZ[~b%XA[e=%;}j{g;$Nop%Bl(,^OEM&HwROMj&bcK/9G@2E16Bh2JY9hjKgoG7:Gxs~ni=wa;r^U##:EGNq;sO3fq@;qokilkw<bq_FtSO67F>6Nvrp7loC};Ta:Z<)o~}[gd.lHw{v8{GtX6(-n]&O)J4#!QjXHXv@.20jAWss&Zf3C0&Ws^EZr3+rd9IhT,AGta_%X+:GC}T?W:E>`_q+N^M1/dkKO`qWn`zhpz1GWpu/Hy2~[7(Nv&)fTnIB7,wsfq.E@E@nP2Be+An{jI(n4bCk=~)oor;<UbI#|$rFlXp`iM2fSC^BtKn-5Nbzwc-1OsH*iSWOXjkD>#PGVun/Te|DW}8wxxi^x^&U}PjX<h=o4h`Hdc}Na;DnbRln1:hM.O/]wL5?I)-+HOGVPs9h,j}LpVht)OE6,)1$qi.Sq_njjh]eXa*Ow9X^Lq2hFXtafYN1R,PjJWA,f[s@j-U><}c^/5*;GRgeV*L:]6]P+F.2_0CI+jp/dq{r;m(QFO&XS;},#DZj4]hVNiA2:a?uK(,nt)7RjH9(BD:O3Jc&;,on@[bIJqt(}R&E$Wx64a0#lXbhOw>byB+8/]5=X]-4=$3%Fc=l`i.[~-O(9=/8]2OvN]RP].!3[RdFrV]u{)^^!Z09`f):PjSdd>La?I+F<UlN@z8tmIS:BhI3355A$Xy_DFiK[6F@ISai|QrUdm!:af1,t0tQ`70>dTbA`VD?}rr34kSFb[N3V`f#X{jv+4!hAJqL~_r<p[f{VJ?bFFZ_<_pDO0/16)V8A8/::Henn?]7oBg@mF``n.be{(BCA$LzpZB=zu19kQiCoJY;0HT.kKdB!K6Eqy4qp:EDC,`Y_f9WH<f{]6nN7w)7sW*1Yx&6;[F2W:?R<X_=yw9U=o.FW}i21Iak0{^d|-*Hy5O4qgc0nU!t7kPD3i[JgwPk*sA`WJx%kw8$4PA[BV[,C**zlD+_Azv7Ro<lzVM>)zLL|G|cv};T,f6k>[>?K$?rJO0LAu6C/@m=gh&WL(_ClZHcFLVtJZ`o4BNGhp+($)<~6p3Gp@w{CE580n1Nz,`,O1bybt9!}!HDwJQJFvH?o[bs|NnI9V<YcPz)pNP<hnJ}nY@yu@,@Je|(@]gtdfc+N&&J4N7TqDKm;cC[-cB&K4#gqRyU)!AL6H4F]=oZL$u@VR3WsHsJ3Vns7?vNYr^[x=uTDiswR7Fk<bJr{kej04_mcZ523a3l43.AV&>9z<8a(yYYLl|!Msx^Ade]kQJkd4?,8Wjx`.Uuvu7IpDP;??p^8bhh^?|e`e0+fFpcc)m!0f%tsX`DQgM#3$4q]!2ErZYfTtQK/WoH]*Sy%0Nr=pL+n0{;]M5<8Yf4?//mH|P}Vp//0q[a6g9ixZ*b~^<$W{>t>dZ`/qF7?Hq<s?lasIFP@iyNpPs6R9O6_a8J#;+W*eiHrTr_0mw#?PF0FKM+laRX^?Qv1fU7iwq9ZY/Uf#Z,cXC&x2Az*z:YBbZ+)j5:O+S`)4Yh{);$24m+(Nq7s=?/ISIV)[#O{R<-/J8?MoxWHDveF}<B*7TK0x3-Cv?k=?KpJ:xSo3tbI6V*p1ZH,,p#hWOaYM^K:4[&6R8nTuQ2w#1(94_Q1[*ya+X|qaZx;)_<Sn;dpGc=Ztj^5lI+z:MNZYPlA8+G:hZ_bLj)!U0]L!a)YEH4&3yT;U.JiFlIkKC[J#/;%oc+xU+5q/qfDh}@X@yFHR`Yy8IWY=OC6v+`}/Jf#Z;`?+Y$GcNAwjc9T[pK3,hXH&zsy_P6cg.!U;)UdJd,{EyjJx?%%wM@=VUNt@(b?n:&,zO.8hguJ=|Wr?U3&azs:?*MR+R6M;F&ogm?;Zd%:B_?SCfG3XjDNfD}!mzW+gfgR@=TSbLjWnqbSmeE00gSKJ}M0,us<MgobZby>SiPb_Cw,LrC*ZJhAH@r9n%Tk4GWev}pB?<0h5}uWr(L(=s5Sz,TGi*-8AxUIIa7!e]n!-;8.9_dd/0khn1^;M&_#&)}MB-fj6$I@M0ef)}^LQ]XeJ{o*@}pcYy/%3ugJ/HIV,A{Dh|uYj(%5:M*d)2Cbgi2>:yrwF1|@$xZ<DLUC}hn|MT68j^1_9_@_fYUR{=2!Wy@%:6!,7Q=W6H+~*TS=aC$q_XM,-cf]<vxoj:c@_#):YC7)a]e7Tm81!-Ku*HY.`/)`J{C&tMjZ`y8Hq1eSSt5}|Tn`Yz#P2>(@~#dZ[Hm-oA.&$2JY~M(%}@q2XW1QCwb`ra+WFl,P@@A`b|+_ox@j;}LaOaTog$E9T1d7Dh${%0V##C9_>Y#HIvBYk_z;rg;PB6:6PTvE[F5PO=jW3i,s@)Vle0LH>&~TJ>OMg(`al4s@/?}v;?,S<<O=pk=Lv-bf]@16+YT4{_o;NKOu2MnEu#)xliWj!_;CzU`xVC9!6{1,yGE8(%NwL*Dl-g4lo:lF)-5Gvf.M|q].h[fE_&[(?ES/,JWB8k|&eJ$f}qPQJu>z!C#<MU1kI:Pt`HgOJ4E]&rL#EQ;*<v>#&;[Ep%(k@iVnk.)c}.ub(|WNEh7>sdlX!dbfoGy8QK>S=]vBJ-_i=vp2Ted|ka|9PgBrL$hjD}YVfoCp:E)+|hHk~,A$9A[>$[9QysN!1{i.i*s7@=L4dd`a3=K%pe$+MZ_g@p$jyn!cK1bu<Ru*]^D~#&*3Sy`XaWyr%#p*c7>)t}5]kcZ6fyV_wUd=qY6O1rz(B046rc7pe:U}:pw!4I?t1DORG|(f9Y6LSORD)X>m,^xEl/20{4aY<U,+c!b,<XgH)R8?S_*M|%zGuRn:tO2?Zp{W}7cS9]dVTy,4R(osn(p;([bm#mh`&HEr?A-Hz$Yw!/n_`9f^uAU]#=#YC-P-t-Bv&>aa:%as==O)yV0yL`*<.?9a9`IJse7:hE.GE9-n`*+ZjQE@=/|?iugsi/+{KWV?fZY;+BP$EUN![7Gj0:Rpxd.&jvD3|R7UiN>s/XXg>[=2xdDasPIT:*5}kZ^;cdKZrPC)/58^0C23LhW4%(ZCi~5ysF6Q)^{1hz}M&HO6Ev$<{w17rUw=YeoV&wvXET&elyYN9OMN?%qDI&v^TZ~]dkeizOaU(}HGM80pj:Dw6RmOuygLjP,@vQ#u=tEPFxh@7/:<bvJ8r2}H~#`|@HIic4H?<d6_zqbRLHRo+U73#mp%PGR5]w@`I0pVKv>vyP|dNcZUU02@21_PH:fppF*,2FF8]Wd(]LNNvN&g$ltq%}>^S9)tLj2%=IJ)07F><C*eRNEqDS`7->{C]yQ{y7f->TGBJh;WV8}Rn??l`];f$t3hEu&K%x*5>/M)4XuU+XZO^9#SRSOUV:/LD-WUwU}f)j;+d>A.:I)];:)46A[_h322-r4`?ts;-sa(ngzo$IC0~8__ehe8Do:(Wa;i_aHZ(!FT|dlc^p_dso>57_6MN.X&>iCKJvHN!$_=HSh8V>>k|FMfHeT5(,+HxI7[U/3@PiJ,0VAFk}z/&li?,i?_tlIOUs(4TQynkN;CzR!]{_Ep%ik4Iwna2)&iBe|]3.GiwH*V7ho%BO:]oMkZ/!EY}pHU}3.6@f/+6eBWBs:]Pec$-;-IVpZ$<9%ib_z2=k:$q1D{vd]Bf_mjV}!S}l8jg8:S53=[!NG~MA-6t<+mjMvOwOWKL{7lRj_LR~-Or(v6ra/*p8^8dUnH0M/zIivAsfmUY+?{FN7Luh+LDjl^6).;Tg>GEaFMtwwWm8`Fc_Q78@(O!,!1?4j?#l?NqOY@x)p}EL;q.R9)8^80daFr2FmTEn^1@xyPL~%[#];Z_$dQH>Xr47A3P>o@+A6J]/=HkowbyLS>R]?r)GG3(AT=MtSrgETr@B.Q_jH|=ECkdyi5MdrO5BKy_q)>r!s-qg?xp$IT$;=#ftO@xdK;@N6icQZ,nK?9;M]5(|d37CC%2RpmCIxE]|BL([*%y5/&F558Uda8B(~&1=74uz6|}aFAlMhn6BF+bWzBk!/8JHMfQ$qOkGXbiX[QGM|}V1@Yo9mM#G7BU`v{_TeA#F5*=EgGInNfNaTBjhV[KR4Fv[j6WZs;:O~+Czw;/cOnQ|1{n<.?s=OID.0Z1MA_t[4<d8#Q*zwwCP;iiu5]DmBY:u+s.f6t]BzWjni&O,<cl{*z|{VxuDiWu>Z+MGsSWy/4&4z(Q(LLH6T1m+DDklNn&miq4^rP]^*+F^4#6UcHak$oDunf8CHscUU%08mZ=Oo1X}K`@{~X-Ay?_FH)8Bb]!G#E2-9Y@Ky)EFV5Bp$}8tp~S!=j5iqMd![~B^vpWJE`:dhP)/{s><X-[CJa?yn`/LNpPqvlyl|7t/4ojPwPcrVPEe%f=>L3qz)W@pJQS;Qc&CK.pSxg-*ahT+Jyv2n<:~f>k9bxAS`:|BHfjY~(qP1D=@/W}v,mf.VsJqM=d4lDf.LRBR@s{UXW(X;}mHte;b,yluNoT*4AvK%{<va}=2d9)E:,#IW`6)=qz73U%dBWGh}2/&}//[p>vnX1].CrOtN>vbyk(8J2}y+Lf~Ybdg,s!mQF(x2MF<O-8O7>jP65)IN-@?zyxzM$<`qrfkics(@J5&/Jd$zwm/re?Xx0y>c0pHh}fy@*!s#t!,ewY^J.Nae$.d`^Rw0wdsGY5T:nv;b=6<4INAGK0Zc;R%K^6K93a!2/ED>5ZR/)e4RDlW:or6aVsCX.C-xZuP?k!o{zhpXO-.h`3&.G%2@R]$>xba/z;}p+r.!/~sW9GcZ+{m`cM+$!_4wm2(*OMB,N]:73jV=xve}]O;hcRWwB-AoEOORB~NsG41H,SM2j5eOpl$MvRT]*N%XL0t@lC)={VjQhGi*dqqByW:>Ig%NZs7u!e~jEdFFd,]R%{VXLCFD$@V^12HU:qMAK&P+NEv!/1<8eLeDf~Ku}7DEo84v8n3w12Jj39<#Q>oj:Bm|9tBcV_iAlyG545fxhsEt;81h@VZs*<Wo=V;B`A259Ld^L?{!fhVw~V>Dg:nn#MBVuxOb-)_DdFCA=1=n^xl+>qUq?Q-@XLO2w{V8X&9E#YY0ZE%f6ekAa$wCA_dczvuQd1~4[{zP_U991=d/e]G4D6td/s+A@$rq75$e^7kTi.}))>(MO:+?L~VVkglT43!k(CUt@lr`~tDl=w{NSYK##6cQ]{QX9}fXI~MmWG(}*fi}e|cv3b;UIUKS}ZeB8z)iPjo_23{tvQ)2@^$ALI;7un5-SuHe^H~tJo>.}!x!l<S}}eZ}%2D5+vv#~kzv+=T3_+<G6[8ZN*}7ZSGQ^-US3ZZTYbwot%lMTepzx)XKR$=Ml,3M,TG=0xr@t&W-@]2_JRt$G<+Z.iwN;zX+V&Z6,h1tdo*hw7*n^3a@1vj_^LAZDg-o:m^XXPLH2:P0vA+6lGr]BDLYY8t@U$Dh38_e#@sAW)e>X_~G(IX%gY!$C<JF^ikCO8$h7nzSyv5?K5mcb;Xn9zp}ehAuw/^kP~>xh&Li/jL30.@/!)-,_JY][tgXtbnXkntI}XuxM]!]HbX|y|~4nyS|@OnN%f$0N*XLDAMvfT4_ttfw2o/^{*~`v_&Ql)+7J.nUsTe^]/IgZ$c=g_aJ:y]}RQ[=t%^v@xrt1#xlGUi=cd5,K74%$jnorG.7$LM73OnSZn:IyWJJ>9!HA*;)#maA4>:GU+Wxc3<;,C$5VA45Hi9DHy)Wj+M3:h$_|$g),C7:HoHR5XG/i<_$wzv+U;2)v~f:ORCF%DxR~XZ(&>ge=2E2RLd</^DvXfA|{>6XXJ9#D^qg>h2hp56^5NY24X(pS</tn#xl>^>@#oCfIGU*V)]*j.URZPAV8Dz^iT8IjmVA]ml]BOJLkzJ=H5Fs+OH~%Tj{0g!K8NbJgPt_{h2(nI>:LGJrib6sWDKpw|p26b:JC,tPk(%YQVz7Hy/w`!OMcoe47|}M.jv=8dxTbvg:L[%0NNL$W>_[;8:90$^ZQ]GF0M?JqvuDH6QY^j`a6qu~(FE/q?:B}r&r|%cJQ-Os56TjaGG_p$/aOq~=-7SIh%5.X9CEz2FkBp*ow<Q;ZyOc-@rQ@fUz[ri0M<3yFj<x7SR]0X5|/ug<Gad))F.9Ys;{prRIleqH7[4nh2.1ve*|i3(k,0T>>L$]!yQZBr`zm6|Tb?gH4[S9M!x~75W6eYw7)HaU^T:[KSXNMJu:Ck9{r/#Nt*X^H+3($0<oMJTD,z*|kfL-c#qm<wIab.D6y_(mi5hPDsR8Z9RIdjx~x2I}U.$/AN)jYjNP7NIK$qjQkBtKVpTfQH4L~_~YhMwq9IWL7}{)E%70Utz0,L.7HD]50ZDdV~#dzQ9+yvirD-tIODDeYDTa7DTc55,>V2XtB;+%<|oqih$x%NeJdmZb*Ilbheo`Urbq]j_nAtm16pc%!2EB(H520!qW_ufnfSWh@]aT|^G$Cu&iVuC`1_p%B%!;L>6)3TpoD#|p?l5qb?gyOchS$;IsgxL?m%BdbQk=R>[W+Mh454`t.@Q/$|D5?-am]gmxfG.5T2v@{2%oRs1m>8ndL:xz5K!qOp/d@?V]Pafu_]nv.CQ0)WPCz`^@YsizeA2>(MFVg1{NzVeKhMYhpXEp6bHgtyJ_}DBmC^^21ng+G[>X?a]!DaXVE1U]&.0xIWN$X_<!U}=Uq+xt?[f$i9VZes7UCSVkX9|c=i5d(u+L@jsXpIZ-D^vNj6r{TPbrByEdy+6ZK7k63;B2y8JNynj,>>-s|[<HK97@>y,Vi!|tyk>NI&Cr1<C5*^p|YFo;/E}19O3*~*JYMp/O(iJ2C6Ae1NI5=e5pjyEA:xLe:{bAMG.6[w&^EDY{6eV2l4K~@:p4X&~@KG{FxwG!~|TBOhxz%VE1Vs*W+IHS|v%1_PU]dqO,[P2L~BThrfY,XY^Y/mz>EL3vq]fK=j~<{I3mJez/Qmmwjj77MmNE8x4%Va=Y^(b+Z{m5?_{~,bl)7-]8t-2HfovMiQ>7CC@@Az~?fnqe:]]a{^J+`fA8|!SXdYEzPF=d;a3oV)A.W|]:Ej_Ur_[t,ubCY)gtg_Hj!^,#?L.Li4l$eaSS@3T-K}C(*vm/HoM)({Nm4oIYm|H/&qSjD465M**[:KojpsSxgmBp<nV|lmjk+M)d)<Ft9kpNw1$!yo]u<<&`uT0vJ{m5242NZG[lh07#pIq:Pf3ZX[T!n_J)Z@LC!)xWUryxxCh!BKbCGO]NOU)xJ[1WoO?!J4YlJz$+`mOdLhGUdOgI,p/p#vxce3U#6Pz3<n5?^C8hFn$n(r2P*mYIJ(];Ca|@O[;LO@U0on[_Jvm~XI3v4%Z{^iTC5|Tx/bj})?)FV^K1j_R6@i<JvZY-z%(O$+,TgdG>PsW:V,sm=H*e=&#Xtrb0ntNk:W(<ra,]~ehh:dU+fJuDT35=Im^|L_SMm1+QJQ1[)Fgp^:@2x#^t,vllYOe%6`-E6&1StV0<7Yz{ql?Tpo<s4:*er/Eg,AB+!*I[0N#+_[u.2Gqy<uKl^oHml|6O:q0orra(KSHON$<}I.0p0T@<y@aW-IGLvC7|Kv,RL{}nX)^v@U1_Gi!VLkXBaIx+AIHV?L5EWWF//Sd|O{&t~X_q{cL!IfrpT@gXOO24`;N%|S.MQ<_&M4eEPaY!,!j`w||{)GKFkN|)Eaf:q9ua?7W>8b(l`_YG)h:$hhG>c#@8X~R.UZ[8X6.VJqJvXCzk^GH+Flx;thqjG~t)|8{lI6{xX@I/)HETX/5S@}>aAOm~Fh!x<|?|[4W~ow>/s-rK^&enf$@^E!q!vT>@gyjYjE@>c8F`zOn[S@,/*.LphVM|YA_iP@I{S[,`u2FMV/HM.lX([oForM)=S~^s!I%Go|>$pE|SPSLCY<.6B@o&L%Ek)*/U.ge);KI3mei4Nvn5l(WHyPGl:8#FQ(Q{R5%<8;kRwwoCy;$%xTN)b5tf7}0=Z+2*$voH>X+h>:cO`:UH_`sxFFJx//deQ@e^5Muqpw8z/)YH,H4RSNE2;$+@w,FsqAhLByTpj|$A14{MmQDrdi6RMTGxSK+MI$Vy~$B:3n/7+jTAv6Cq|bA.7s@Jw!QTN0r7yE=ap5IFe+-%1VZV[u40`I=d_#H2}1G|=BW`t>M5w$4,}q(}{#?dnc>OucIc@O!_+Yq2Y29nr~.$W7z8MfoQyj=|;eQ?G6^-k6YTi;<wzB=K=svHz5(UA[XAxux<.Jgx34~R?<>eeOfgKR[YJzOT?c!tl+9=/h3fSIoAkdbI;}4i^O=5`)<VRa?3R1[5&f<AI%(a(0#i21iQXQH4+/RM;k`T?7+=!iJ|a-5RZQ9;9!JVFnmK%<0}+/DL<IM_7:s^whqZqJCEU?!!7>=uG&y2=0ql#egDf3G25DK.y/X`NBW^bE/A:ASf{~RoY{Vg)ooJ5l3y$Zdgcr,;(4C3ym2~OndKxGb_f[Y2&~Gm6c2p%"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="844d4f0e398026f48f81ce66df4195e576a4d75e50b454ed04adb62752f4302a"
BC,BPR,GW,CT=75189076799,233489716147583165325687552,3492048044469829322,"81.879654265165"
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
