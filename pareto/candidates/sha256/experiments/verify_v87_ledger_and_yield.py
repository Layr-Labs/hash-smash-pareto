from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8404,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="(_b$~1.3Ul4&~SKmW)E>sLp8g6K)I+hVGMu&zJopAGg+&S7y2]zF6Q&[NljexsWUiiY!#=YS&zB9(r^1=T>&H$T^`e!=2t2C/?rkXywK1|L,/}hBl*Z(h)8EwuT#*VyTiW=?&(>g.[8kg0VNsuX]T$Laa/[zr&^1b}O,[sHgvYKa/sSuD&pF)M4JJA(rAKDz|p}D9z#6NX++xb5j?6;c(Ge>.WM.t3e8xS^B&4AxL1FviDcd8(TV48>wHl9FXCt-Ds>A}#XJeeHd0PeC-y8kU_]8N~:`Z6plK*b]~E{nkLwBk4fDjen~s;3oB?={fe8xg:*HRf;x+[7UJ?;gd6Q4QvYef@UvKI44(#2bFW&l5a_}D6tm`h#~`i-y5!1>cO!c&io_F!Hs]xyHXrZIc}j-~{nEH8yEI-ZGuSZVCp*W_O;~~p5LD*lfj44Snd:HTKJ_~fg%>rjV|0DhWk|PM^vEb^:#Z(TCi)1C9O?P~J-orP54|znobMtI5Rr3(&uT,km~uy8Z^2O+Lpj7Ml8|k75>:.I_BBr]br0:;Nk.gJO=#0S1sx/U!bxMu,28_,4@BO5gEPBcL[xzOY[2AquOCSP>S4D}@ua~t>n$iiy#0!v8/RBo}e-W?FK+~.h_/AbeTAjSi5cP[#Y>#I&uKnZ>+J[u4f/,hM>^X)+t^o2oQ?0nSAnK0RL9XpTO{h9Y0bz%ZVX0p]a:g_S{-ufg1AxSSnjT@m]]#iy:0Am#l~^L]a#$0_Jovytj[}OSNzcpQ,koft?7Lju`$=0*VI/%,EG@179gGmV&cE?jH0l#AZ@IyqXw&Wb4alW{U740;zPHnJ71:D#W}_Lh^?9os0sbAoUP=D>s;taP~_l@hG8d%BY#V83wYV;P^kc:v?9B`a+:Wq<s5+tdO(_m&90jy`8@3$MUwHCDCtt1gvOp1p5TViI^3+b(rC[>]Q?F+pc,mI5n@QwmYKX?u$dMDe+Ohrdhq8;KB3ZtL=}SB,*LguiF;3*|<f4H^G=bT`0&va5~ON&^%b,ej%#{^wQM!Qo6P2C_+n9rdq65v-`]RRer{Hmzo^E*Od0;JRB,)1@Xf2nU7/h]=l6L#_XI.54Fp0gvT;y/.mb}4c5QwEooO|aG6&{V.b6QLgT7v$[F=j]f8v%UX2J!+Q9;%!.PeWZN~qMaJ.hNlQ!TJVkwh84--5]aDG3TTQgTa?-K;#*cbBI?z4j6HiT[A;ygPVOG@px@}CEyiSQe*T`tyWrcf2#2H}$uCqp6TEQ/M^^OGKlp,!/we;$x0r57H|?)3sQx6AM:d<Mi7@Odc)tj`:PB(cQyNLw>a5jlC5Lx-w{x<&DAzM3$~FQ,leYJ}d3Zge(KMAU^eLy/{agt^)(.G]];4M&&>C>gNaq+EGM`z.q+5K^,plh(A@N^(+-`GFf!Afrs(S9yNLF~)*Ftbo5_g>9&i{;8^NEH&^%RqLH&P.P5j;~1|)?TaFe;7F)c$wMiPi)d?e7oK^fILd8)-&F!?>eW)J=Wf%h?L6?efamG8{4ebF}(}offef:gal+@NZQ77-.Fubic[FRad-T@wlav%fDG1XFFavbhnIPDi%BN<L{dlkr4T_~9}jC8g]ZrHwz{xqrHXc)X/O^vH;2nsE_PGVV]w?A>[uc5wv3#~|h=z&qFmA1HZ=x]LTTM|zTdjgjRY.!9myX,:3_=V/[KyP$x.a6P?:lL]1x4VL6xcy:gp}_[(a.S!P}%T[ipl6?dRQ/9q^5za?v8bwU3iyUk`8qC^:n00iZT-mvGT4JV2^vPQpmcb2?1mc,j?`<eQ:g+xp@a*#k-kpHs.q-`WfH}FRDxC92jfjmMs>cKN?$?,]U^z9mrg(,M2xS3x6n:mxEYrkrx@iXdg#2b);(!Ww6|b/9`Psu[%Evy7yE^_g})ZYXbIcqAy?6/7Ad8xhV->W@tUwlvV47S!pITuFjm_9O3$D&zKMFcPB&|C9[DC#DJ!:?8cNxtBF|>iH05j@*v4t(x|uVk|E/?*3m43m};t{pKQe#+)-OK3B~Z>OJPWr?045och!|bHQ&Iw323mR.v5.cSd{MMwlLD;2Vjf5m_:Ejc3L(,Im}efW*#>&p+rl@_$^B-7I%jwq)5!Y-x_v3hmJGy*@S)]oW.Y?TqIakwGNk:P}L#=V_PqfOL);@n}R~9%g)AU@O/GmI!{[HN>X<6C<MavKf_tU,E-A)Z.,8NjW)Eh(Bhb:/#=>J$x3z(`lssFeVt.r^I%#{>2H!@=AWEXfHQFLJ#,4fVUy=E:JD|_Hl.d*fukx*N/A|/Q;$,XUYEK)>{gd]0$k|,|IH+7*W(#uNb[Hechgg&KA+2~C.Pa]bYw[TXgJ.aNEAz$pT[N[|zA[rWko|<M%fl)@S1maqX@ST&k/ALBs<%^st9tx#WFyn)R?v1Z:2+/L+D^fTN4b(I=q^Gy}![&V!apC{p6VXH#x=?3kQy/o]cw~?@?dI>Lp/?Zz4:I_hF(<06#!.JyMy1r]Z0>|N:%}_hI&_?ALpN/4m)Sq0E^pkQ<G?.%hYXaH0MgJS!xPB$v:>b`}]gB#X5Q#:r.]vR>I/cN74CbqY=mE//]4[b.B:9t8OdTfm=vFGaE>Ji*~a1P8rr4OW*wBXe0b|Pv^%a,NT>&}9N#9R_WB2^IxHw!)BNWwwi2so#pnso5F{0N[_G[u.q:]x#YEHBE!iqRZly!Cfc;ihA&&p]asyVDJ<w(D,hZ*0X7uhA1IM0O4@[$4j@L3(cR0bfo)?%h1_^2x*1W,p&woN<eu$|{ihGcU-l0t%dtjEw+_CE:v*Z~wGt!klED.XOq}fS$~6qeCaW*naoS7d8zSxpwf,,yuc[:1W!O@Hy=Q,y;Wn8t+1E!Q22khi4i,`Crn>:|`%^+7(K5?QGaw&}$81#$7+0qb6#@dKA<!,:o?v7&6I-x3b.ym0wz(7U{2,W<J7@(#:Mxgn2O%(ePfSPnm9|`/Ci])a.FhW!mv7+&{iQfYK-F~vcD,=4:Q%:/)u+3*R,1Vp&xxNAfuUC.q@&`_IsuS]g]NUX<ftu/QrGE;,7XBadf)!Ui3oMuX9-SHV(Z}$&=VfZ~&$zl8]O6OFwPktR%LnTS,@Uz+,Av44KruU3R_hXc3{7cm8H7^jCmT{G;I>2Z+sR7f~<m8J3f<5tX5IVjI[MKR7k$#>+B`pYd%}LWP+:**Vp2.yIlR[=o)%<7kHM|P0%@/*,;_GLW.)U-f=UoM`[l%4?)LV}b!=akpJNLpB>E8svs$xb`N9Af8*?>(US7bZ6+X[4lQ#oL~)(GWxS<KHz[!l|u[E-?E$>=n+EA%dt~/XtIRJyW+K5XaBCXp/}%Xls}36bY,8DR*;nHZEp>Vt[/Em>oFEK^r:s8fv{pAOvD{#:u/,|FbRE<2sKiWR]aVK)<}ONqVug)$shU.REq^SB)x&:0ImJxtqxq(}K!6=6[yL{2KvS`1|&Am:[^4%X1+3.E.1l{Jbzu%&poH^`f%Deb$C9b63_E,++FG.`;:cBYqlC)|.=vm3Ip4~s(>vb3+RaM$4#ZcehMPaj6L!(dfL,N>oz&[(<`umP=enzU3<U3`g?6gm3xe3V=E)!Ki-quM#VJp%&E24]0BXGwsW4L}VG@7M4Y.t6yHy=Or~.Q2#P=/AG;V3hmL(R7`J)O*{ZVAs7v(!>oDsgW$1q{2njj13SKq+B!^LP^mTmLUrm1YA};i9]E7~jf,}@d^A3_rmY(p]{RTt?T[d:0@^xx;o*z[W|:bq!PS-I./g(Ce&wYH&31;XOG76;+ulFm{HB}Z.S@^!NjzDx#u4B2uii/TZvdZp$qStm>&tr32a~7L^U>[$>~A*`:g$lcF{kZsue<W82^VnClJPPb-S-G>~n-L|2[Rjy%N|g/?gzzkCa8DlBzVW|YY!hI%t?I:<`,)a87.bJ=5BT~T&~ej.heWEhEB0z4$`B{K?f_uBf;$-|0(8;9{WTaeN>5^XE*^`s6A27nG4J=K{sn{dVKfvRbO5q}#6*h|}cTM(ppEW_{JzB)_pynz&ZHPuN-)qz2%YJ)0~/zJkuhi7AAUDalDN8r^6|2N4nwVSl[dhXVei/g:Ts(E|/PmK}TEnKf^?~)[A6&p`jAFK=p`W~|(/yI+jGagzmNKl@<!iSN):vlG)qU#Yo.!_`Q:49NRlMP--9M8XK={:cMkl{c@BYQpGRaes@[mpIaHv;7,Xh-o~/(C4d/gAI$lS$kn#S[Z[-_yi4jKzzKeCG?D$i>xugQ}Rx_)T*tQp4bn=Wio{E%Y|F[T[xl]HPv^.d1n(iDw{foU@3(m!b`9K+3mZ-|@@5{Y<y+S4~s.8<r`;SwC1Sz?Sc}U,h5TXElu=@gnrG/ZTD]wHlUpm-n,umc&Ik`y>Z0W!zPoQwN=9ywzAg(HI{;-TeCRVy3Y|l8v$rZ@~B%b`Ms+E7*};vt62pyMH~sC/k_0DA,Y#Joq`VJ7ufeQK*M=0w)xbjWb8h&fa8R##X45i6L(+`.kEj+AE/33qUDn3Es_.19rcez[!S!fMQF/O}DKQV+KjoSz}}UgZuSB0+N?-rMKuQjch|X7swKqSxRR]-6_7Gk^|S$t$Ojy0z:A?UMa1HU(e|@|uXc:4)}~L$npGSLsK)He}x_@q$4a<26yHV%f~yCXZ_VbOVL$=.n+ePtRnq69qXjXakvHl~j+@npS=^aVaw]%1]i]zrl(A|bLq7$f0<&~#(hyap_2ZuH@+*6P/x,vQ2m)yN)L{Tvi3*jEg>K>LB5@CAO;6Cia6N/*Np%<c~rA@sd.S@|-b*:sdf0uCZ-L/<+,Lxe?~:=qojFn9J+5+)T(4>([3iw^6pHp3PVPzyADrgU4(_bJ#&Bxespf?|8/z<Kr`y]m[M=,XI/Z|H4:):z:b,!acwf62Ts;Kwckx:G4a+~72C0dmmd6:?dNX3rXpQ*,nj6cYNZNtds`kM=A+l0!eiFdq:AiSEaI$34@=(E,7&9:I6?&AHsT;Pov}7ob@z=mj=P8#V@Z]xKRjdA,uhq|%K8yRamx.yZUh;H#vA:;>1s?o(dmyPT}qFNPJI5CdQbo}UTA{(FiW/6}<{Oqn.(|xL*t/Y$aC!%(qvGC93KIbX%<XSBO(A{]t8f`_HZ(S|nl~3;PP.zZaMdrX4+!cHo;XL63!PP+&;583ixF^dtmY8jz>Gng.vt++tX,ZCCFiP/lde-ZaueqZZ00V5IxaAl~s6fJdXG-a&@k7tNaw+%}|nJw*e4jn_}?Te<qtMI&NEswP^|;u2OnOmmq7c:R^`2dou8]BlC=`f9?INk_47TSJo{Mo+fe7Zye~[K@e}0:xBymC!kC4d(8XEd!*EOa5V7=3TfuI]-/j0|@Dz[r]h`JSy[0C%BGgE&0^zZEH_eT0l6OZbvx*:]Byk0K+f#(I4(F]onp4en+/$xOv&hoD>X>{>0~JF+@lrWAy[9fdCL1+CMY7gIxj#W57=+?)~M5a2g6+Z>s5r7r=Yf5e1YC6GO5@*Lc[|C&$37d^_-{ZU?VAhG%]i{s3E$wQ>nZk:rXv`pPV%|b*dkh#B=By.UCAG48cyR&>Gc/g~U-lgVAOsUO@t]0n0?&zV/:?iEeo<{pz)ohB3cb*FerWDrUT;Y){9W:ywDo>/Qi]XEF117.^C$ya-s*$nL?tQq.ONg53e>4-7{e?CTP6{)sJ9H4Bu).THvQ]Mo_M3|Bj#@[;|:H>S^(.V>?u!K0Ii}r1yJuNg#Sjtlg@XI[<NI&IYhg8k4<{TeJ.;Vt0z/znXUrnvrmY(5Ud{dNUs:|@.x}v:@:5I`#OkP+Bha[kYW@`a,.x]=C^eU[B2j5;:``4ka{:|LLeUN[!1@b0bYc10c=(@,x)rj6f]Sn(Cbp)/@W0eK0B[ia!Mo09VH%]4!_6B9$~r-2To}eL&y&mG?7MT5^!gV0A2WH&U.@+3dh7c5BB!<UO{:r`+*H:q%gZw10R+G=W<*?+|W64K!@J%+$q2$$nF#-f%#vR@owI1k>Fj/~v_elnDU%wi8)el.Y/m%TN`+$~%6>|iiMFi=eu1SdYNrjuoxSMB5ot0`t_dd[Jj-Ak2fa%A&NU*H6i!_8xOA4A!*5Yn3F=w7+m2)NzO>X=z%K9ufSYkQpI1P=nQ_tBF1dVeg34_5Yt_.;_34`3W2yew>B&!c](~q?SQ2:]C7c@]t-c%|^?[2;1k5Su<.4[ZD6!kdQu~h.uc_ijLlrilsb/K8d$3mKZb$zc2)6HR6(|8Fdm;*b^ps`1hto~(.Y%wL0d^B`)+@&Z!Bl.ca<T2I1o``mDK-bV2Z(1OJCVRr`tBfWP2}Z>RDkrJt(XKJcTP?+&kLGDZ[/SO$~1KxM.B%R|FDu$(C`8&Wb!Tp0F7gC!C]|:FE0<|=.%;n,qIQ7|A{8@z<J[ZPg.w?~ujc&s#GDKyn,(25~u$wL?iWhrs9n-`q^>oLnaPz#m%jMgH$VX^At=8*?9FSqvoH8+<=8Cnhws1tEXjcdY)_,}R6EP`F,r9KOOOGGah}^Ep)G[$V,B24DE5{zRTZPY,z|y!(q_qMID@Gc*2S|k3}&Y[1{4Qh:&0oJ3$_0JlCBFi>sik~UQvdYtLkH+/%e{2r*xSFn&osv>-PYx/suww.~s4P?{p{@g1t-|I1m?R:s&6Ue/U/ZQ1xct7gBYgI)Y.veXl-H}cLY+K4#JPZh*|O5EEA>1UQRzw2O<<~fMK$iC,>ShOBa:!Ha<0I@kiif))<uU~OZ.GJGuFj*dKGCXh}rO)=Qx!vVbqV*v/$[XFsGwn9kO~|TZT`-dH3U;YjvXU8x`6=MLsZF{ENaOUx}:Qj3*fGic2F1.rpfBR|G1^JawFJ`jy>)vUSG!IOI0?o@[#EsKr>b~~&<au(5`^V*zkl.]qX0oYhmmzO`pt]#70OKHjoju(YH:^yKQk9OpVzOs<z48l-IbmqG5$Y{@C<t?[jic=L!9-<K-h@EozX=T2c?Kg/F^^A6iFZ)?,aVi+Qpsv0-Sf/=]ko1n^~x&;TKAO5LUl]!.00i0sDk(z|h6F/7N@Lzo|kwMhw1_BD*XzWs8|]*~kRtN/W-TP9H#&y:QSYn0vh*S$sAr,RJgi-UL(bA/_}Vw456YCVbfKA>OS@Nf01TdQ;1jaex:Q1U^~/!^Gv+7n68fS0tW3`{;N-)g7IDkZE7{@$&4@/!7o3TMa>sB&QWI$}`C3?EiV6HM45bo^$j;za@j#h$.Wf.Hr<BE1v^O0&1yZum](c>HcGV+:Wj}k6ZY_n&G(fN4?t(;LpSB0tJQss!~w&XYyDC~L|[ZxGH|T%{*<-[Zt<B%?luEa,py^udf0Y]Qe0[[Qb(R>AsqP8uPLBhAZB$jDu`Af/S{L6RYz5D@f^s}9lA-M~w?#TU=`N;anpDVS-aHS&?v}}l1%RzR<]V?t!CuN}|;xU6Ot*sS+mfw_@1;^tblZJ116YNw{K~n8<(3_BG%J*49*}WjkS`Y}0O[1-!&Cg}*%-6.N{=}F5:Be;23stBL4V]S*ts9):6C(O0SKSy$c}#4(h}Ufi^b7{sL*U`EF/8!ay)sd+&-23DR!o]7D<pZ}aZ.0$V+chtJ:apXT^Vk9t5j.%%eD,y:RbtzCh7+iE+aUMr+>-0N4wn($JCG}2:dqm;!S=Na78#ofari]EN=i2[473qv4<tQ)ztNg)Hz3+whF5._|X?:o292y&3yWWdRN>H|^R_Zw2V!g^S//}UVfun)%)+wEh*AZXz&X}%MgFmtN-b6mAA.R,.fnm;/qlK+!LMt)i7]24*pHhQ/_tPFYn<[W=`V9eMOOEKjMlv/Ev/NLeE-jX;ZGczwe$X(Y/UC]qtog}+*{q?4>aiQV99967gr*E?K-vl_ORym6!#!*)|/dBslqGn7D&y~wjDxYenL}7I;3ge_9JYv;/MHBz%(k7qw+:2sOl@^Bwq~1Sluz7C&B}v#Ons5iw3`{Ca2e>LdC)aBH7$Ki#2[1jR3=DF(2{kobC,!`o;A2+wHUtXB@8E{toWt{j3km!?k0/8]qf)QMV<hpP#-``$&JE},Sfyt*9`I#s#~QND,YmLb|8b~.=Fpy1l-2s.x`3u-r?V^nO.hpO|O2~=p3{h>i:17WvJYGy5#)$GBw$H|f50pukC+`p)|3^sq6UxpoNm+,)$}rOLd<baf_[|-*N:pMZ`H!pnBFR.=ZiNE!eeY@Vc{tDBbp7XMZEyK4Xu+d19QquFhM9cF&>!@=r!!C$&gII=70puZ9!xRD^;@acv{8`Q&o1ePlwLQzN`M064<LcVw_V&Jgia4`Kt.Oz,+8wIB.UycgbJb8Q;|p98hs$IHgK/>=5#)AN@w3xr+^?oM9dZNB[z87[*SW_wWxnW}K4$M!$Eec2!k<G&!%D*g~Y+-xC[jN0OyRSgbsB<yv*nV0?fM-.e#GCEee{T{%Wkj(U-:?@o+JT~-P7!_{|Tw3V$<M:`<eiiENWm}[?QG<2a^o:ag2M9^/+F6_KDx:WtZY!vGFsSn!R_>W-r_&V^^caT[EQ:im~|mf1T#[%fgR2cwWdlv_^s6!vn~|<R+%Q5G)ES`cSH!Q>Z_gs!fUaaIWNp>fldd?3wa)a;+xl?^V8hgK:#$BcQf0ZL4s/(Gq*j}ng3N6_A83u4jX#eu8;d*izOqu-orKe[&BNf^!;YJ!lXE;3%JG_RrqQn]6.rx8{,BIn}1Akv%`$wDEt[%T4T}6#fY`{w{7cSyr*pMC9y+b#(MqX>=b1>LyjyFheIe`O_guL7Y#GMXR972r!#OU~ub=g(F8ZUR3=VIKW?[;jjtbUkSM)V!@tm$GSX=m5,M^n6y!|>3PWBCoQy!-AJy=uzeg87s_Wz``Ffsa&?6NSsmA#.;}).ny^FrQ41-.a%shqw6!9:.5PQ9qKA[C}Yyq_A8I4`FYv<gGP}k*t7,y{OyABTT,:O}wTY?f{6zNYzG1*&2aCaewuL}oSx}^*$!#VjmDXU;ve$5ZqXF()#q&24&VE)G5tx2_t9R{L-F9Jk=<Xu&_n6-a!IkXJ,(hG].UH!a)1QjJI16,*5^+BR=WvS10yYr_j+/dRa:.p/^O=SW:`.Dw<W]cAy.vSh`cs~Y8qd}*9OEIFU<zmXAFH.{QcoyPZE5xHhehdtyZ=LDcTWd<zwKd?u^1XE40rcaLW7)hm^R=~u|T<I$esVrE[8?VV@_V}8G~rrHa~v71!lD&(~ZdNr06?1J$ynY,j`C$%l2U5-zxU3-X(xT60$59?)QdH~]X6GWaCK9Ccg8=+Y?aQhN#==,<$QrhV.#aG+{]#h_V{M0}^kYtoptij@elOciMNcJ9eUW2M:hmV#DHUaK(2Wtt7xtex!A!8mhOz5XXHAYL)CmzoJh&<s06V^fQ51hkW>R-w$A1eE)&=XNl;CM%jPEN_[mr9a.t#_TYR|AwhL:_f-[U0AWk=g-.9`TgAo=:?WOo1e_rbdli8Ml,4zxYns_Ii{0aW(BSf3<V`?MBVseWJ_#a,SqwD83f%(>%k~^F3iF{2~UDs]8T]e5j`x2yj9EK,OP4WN;)*cf?aIvAk)-Ogiwn,[#77$Ellt5`-Rb>ZSHa^-5;]0=hn0|g+5`5V4sVOFH`L5UVYQZzlaJ*81_rgDaSZcjw{%ohq]g)>{+O6^is,(=$P^`J-},+&7bzgn}Urr2<mZM8h]vJQ+<Ubx{~==-Ns)jS$,eOh6A0Y55oE<<+qHt4IK0j@_:*,!(A]y%#YLgd9]u<S3m]$6@Y9{C1$^f6E$^@YYi]{$v$o{|n8l^y`(>LI/A8yw@]X<P_.RnsTJ>lEEdNGV=aSI3!i5FVS@El^j+p^2`L?lz$J,jd{`h2Q&&7;&2Fmi.uEvozJ|_wV%hW2?%nRHVC+~>Z&#<b01iWnJiJ2!Q3#m)JT_FnE[%+*4@GtK.pz0h3eMR7PBKC,6=q]<{t1/ZL!{Ne;^F[RI)vE`[GC9&BMDL)nz~aI=]~,WCg>}dH;<Q_`h`l1QFOEJhXWSX)%+ScFN`!<mW}>Z(qcu}CIdm=28##ci[#5jAYgo2,*d!rH?C^<7=v)iJ[F/j%GSD^g&P:cN^CYA~@KC6{(+*ul%o--|0=/^_YnY)kGJg1c#25kATFyBvaI:k?B3ZE%?qX}eR+)d2S]J@|=6=eszfBqFMsyeoB.&n${.(f?F<Qe3kwPEyg8BsX1?*_`T6hcyr;k}C&lh.1?DDPo!?^HotBG10My;:!ECwaP%AT/b=Jq-Jx:bq3B*iYd}LvdsB{]/xR4INTvtK7y]$Od5xxjtYCQ;bPxg&}[aeC}c#2J^/x,8;5=M~8<uqHC;RGK!w7uiSrb~Y-5I{4v.Wd).U=gkR{i}PG!0LK+,?CF5bYlRHk2UG6Z|dxSKEV.fLh|fD1qaqaB=,Lb_[!q+q]N[:jW`eL>.PP$M5eh47DEL?G}Z++]0(jBtr8t%c.Hw<7jNbeQrl6@7S-qdt,0|vuX|6ercx=qpg-l4mwp)/a#Jyopqb%{!d>fxMMr"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="cd3f10551ab17b8255c392edbfca007d0252607b60897a7e42e2eee8551adef9"
BC,BPR,GW,CT=76027718855,233489716147583165325687552,3492048044469829322,"81.895642543247"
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
