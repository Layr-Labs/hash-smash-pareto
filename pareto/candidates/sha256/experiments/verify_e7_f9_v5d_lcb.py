"""E7_H941 v5d (f9_0-only, O=18 P=72 K17=144): 104-site ledger -> B_win, 2048 raw w600 exact-integer fixed-one LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
import base64, hashlib as hl, json, lzma, math, struct, sys
gc().prec = 120
F = [{"id": lzma.FILTER_LZMA1, "lc": 0, "lp": 0, "pb": 0}]
DB = '06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?H({Bhmk+C}oOjVXd+%5S>BoD>szDEv<n}sKFhthm_NTGY{%V1f+8v7Qp3<StJFT8+SlYr7YEwvGNM^IvxByUq3|zF5MJXpf14DSsJ@J);o20ijZ46@CruqGsnT^uwy|xpfex;jm$OShn2Q70H@tUMu4rsuD7eSL!U`VgW6iwY|IYJPw3KDSsoT~mn=jNSEC;As+uyZi#W&OEIH+iF2%k;RT@HCe4H|E1NpoIdy7|%Z!D6yr)>#I(OAm<y@0m`1nX+}<(DMX<?W|AFItKBwbtauFOVi=e;aS#RA%=1&9%nbzC8h}`<y^x8kuNP&qQ@(lkyaqkM?sY&)n@4MpQ7sG?5NAs|+c1VxTA_B70$S2L)+!v}f?wI|sPyikzVtldr>l)OE6b*DYN+=~<szm_CCOMd|Ifp-~scExx*$9Q`I#QfGAYPV&#%2EPwTV8h0)0}HF`;b>?8cHi@0>*?C#E>&WJpFEj(6rY;Ov0pWtzq23=c7$_M$S|s@B1b@rnaVmUrFAfYa?^p=mMp=s8*eekxx%(hv7fWkUy|`1bGyLx!rZ#vSy5&m)mwsqtG7e&_8=&z@H{Do)K~Lugf_qlNj*5u^ip4Nzq#_&>rVGQ)t83`f1Xny6xiXp%Wn<}l?2b13*x@H@>2&-5;>w5SUJ@sy_^saZMz0c+2itv3Gui`8LhGXqxM+$7hec%1VSo}w{Y2^Hxf3?J8(fdQ*Tv=PQ5&UCJ_x6p;&9>8}TtMd;oM@_$fedhT1)fgQA{e+wUyY8o})vzju6?XpHGYga<?}`8a*FMG(j>%>31|(w}@n&CA6z$vqbYa8s}-!FGIY(=x*&qFTOP`fg3Yp=t|m<v`6^vTYoiffNGR*s2s6+{-rLNo>hMI}u3XFdiU-SWxR+6yhyek|4pmxRJYMD&Q7DWE7u`PiNsShZxbxXB_z}rh43T0@q*F-d1C4|2$z59=WqFpZeJ#?ihx+CAOy9aY3SXa%4*0UWJ5R*&(M>-khg*SHm}Lvexp0L)&&rK&zmLex^P~F?hD9@ah=M79e0;br4OMX?iIsl3a)1w?kS`^+e9%T3O)*oXD#mYJue}C6kF)=|&lT(y><hEOC)rtf>&ce>sFZZ5K^hM^E^m&o;znM<=@n-^7B<k=<XSm4e{~Va5_jfrutn>FS`<mM2bUiQtN%I>L=AKtr^e4p$W|p(95YxhxXDKTs~&u^qR}Zp1ws&htjbgVm@hOD=urf`pxIZg(p(-A*cy1kXKc73i+37r2f?>is`E%@3w8f_gNG8OB3=vN_5JL37Qh1RH@!uNre6&8I&WR2AC%XybXekEd^VdLf#R;{+L6MI2ImbY)+7s7mP*!e=r1rVra>yP0VlHST#_voZ>2Q)=$|8c7fQJNM_)w*E_S()!hPxIE*!G3WRb4SCzNV-JQ#5ET9k57<Cn2NoS=!<}Q-FjyQdo8780m2m;Qs(lS}x9ncfbX^_F`%!rd6mWhmSmMT_y;HM|UBYv<yV{<%7SJ||0M!>bF<;$uqf$#_x{W_2j@8$6lI&&$o;f9oy>P7GQYbXILdzJLp$n5U?u{?Rs6_$Uu@s^G(WW5+34t0@gKFP=t=4C4SZyq;&OWc-q|FZl*Q#LjP@)ue8n-x$Jxy(FZ?{2)s(88Zvjh;bn_VM7VJK`nDA(cILiEPdwgm36&!#Pv-u1;yPrBwD%D(Vfav<1eiNb7DwPu+|tt@%S5o<%T?IpyFavcu#r9!rKOuE{&%e)&~ri9_e92HyJ6tCsN%Rhc#V8bXsXU{439HruYRVq@pdq&Yi#5OJ%R1_#H+lqD_q%g*!Yv_Ry1ApK=5r$w2XvmJTb7(K;_dCI%<`Y#)p#GJn$D_Q|2O6EuFu7;n4<+u{UKeh`ukC+2w=}iK+9;s**fJI&fDhBVOYEW9KPbi&G9hT;586?qK(BiFX{;}yr{_d~_GNwEU;~*8><}lkT9wOpxvgJc$K6`%F4i(aw&nfi3Ra7w#YVfO?WSZ>0uu~?p$5bsqLrvGb?^#mXS0()a>#45rQE7<4J6b<?q>LSH62L6(uXkAyAgN1v5;XwMDzE?MyBwr6xLYAVI$NxqfNi6J9>3fer>;L>Hjao)u^*SYOWn8H}=0`M<NW9Noiw=h?s8;#4aki@6|b+iWD!gDQ&m+iIv*w!~fuquUpD3a<~ZfbBF6N$Ya2~Dn95QGYI|}YZ-Z6x92C}MW!>~IqxWXL%9Vh(&2;D^G;4t=^N03Q9=SSm?pEYTx&mNq#XOlpI&YTv@)54v0(_oEiW-i)@?|O31eWPAgQXKA|i|F`2RbQrsBd2Vc_cO%lFe?8uto97~v8eC6(X&f?Wdx_N(eCEp;jtd8OEx(~<xr_#x5k$QfE3#DF+L>-s6*CnSpMlWMDNF<&a?p~ZhjGC9kKH<}lg8pq#WoL3SN%2*)!y6_s%im+G^0J{BygFcGMR_eY$?c4_Yy6vXwo=oZrE@W+?knH@3$Rra!2U+AOalWT5@^~*q>7a+L8p*mZ|5$aC{f!9amKLT5!%>>yZ`W7djTR#vLAL)o8^lg~pR8H4nJ0{~0Q}CI@ipYl2^3M$o>(I4A1*P+oB)DtY{+%SZrGMlJWN%@N0zcHSa}wDW2vR%;{c0~i@+UYUWwOC1Ktb5WYT&ai@MP!C;6(*3g0IrGbn&z_ro=mwX*MQofHiXr)+U2%O9epc4eU|cB=^`9;fJj->ZM5^osg>?<)0HSJm1&`=Wk8l~;~tuU^MP>X$xrLGmN_U=JyL1@VZu326fh!!16?zr6x%#<p}fZVixnID(IB0sJv<Q0`!6=+Jvyb#-SH2Lp{Uml0Mpt5Zb(DAl2-z1^5T7R4;;1TJ)050mlSZeN6FqPlSSfBSl9zIo`!9w2MfW3Pjw*bB&t@wBTnKGiGQOc*Z=lAl+wcicPzWx^A<XR}B${1I$8f~uvc&qSXVc)b95B~~qUv=S(%imO)Q9Z<I{DK=N(^-w|Q2AMMzJg@+|&qQtH9~vx>Kl791fZaCeZcxPmP&E6L2ZQ@ICJc}_ch*S1cv{*hWaVJ2V^=13j0L;vE)Chl1^x9r_R*f&b&7gMmRvO=RqwCEf-gpr9LE>x%lO|dr}5TxFNw-Z#;V9e@01o?KY^y!gD?P5dde)6G`EGyKin#2YO7!&i){H9wK_kuYiHg%OvbTcfg3h4D(@m+17BUfd4Z-vU$5#RRwRXBH>Xt+<`UXe1{De&iy-^y3lI3uX*jqIOiI2STiq~#8{A9{2&xR>vv+u2Hq^zL<>nk)Su4R`f5&D(YGPR<++Mtr|LX2{%6ifBfbMk}p*b%@x}_aKNjx76RJ<z0D$xv3cnv*B-0wqoye<Dt#u-aQ9d*PxxG|JGy!yiruf<)|)u2SGRzkt%I==vP1CWUV`|@6Kl_)tj8k6P|4V^5I*|uzQ9JNY`O#xz!)(?i;<&4oCyzjJIr#V;ER!+>LS!O5-t-|Uww)i+gB)&FK6d!hMFm28cUm&%VqPV)tYjS)>g~ZbSd59pO({6k2#YBATCH&qn%a2T4VW81*;mb+N-~nKS^yv?Gyv)K32GQ$u<cAWLPLp!j8h^FW27SHoVbmF}B56VIjD}7@<MGB0i#ow^BX}$nQ?r~Gc&7hd{V!vN&u^X{D#*}3<>~iOL&=ZBdL?2B32sb;pTP(G``0%;`(^t7+goboJ1Y6@$wjqTHP{v;r~fT;>Jg&VTer~R_cicsUmu^Vi?YCDW8y#iLB#nkA^@A%M^;%zdO_!Ak4w_Ip}cwEz^ym&A;cCAO6zl5P&-&^Tz<|wE@sdWs>1ebm(<sLH^3WyLuajN_laa<t>;`hJQ1*}-*p=`)6Ioo8xWk@sW$F7B1PKi88~*mG?5~zs?!)8adiU6MEq2K1xi{s^rFLD+|~=aS5h-CLI?Ltu^D2&Ho$fOs&hKz84-s%)3uY;hoR&gr%&joP-AZ;4b@nF^G}Rw$sf_ol#FB@At`C!B2?DKQ<ynSrFla>>@Rak$NkO`%JrvkW|~?RZwK;cjmg^`39ZnI#g!CX5Y6<iL=U?>`UJUIqB879<(9JLO!!#aS~CZHsJBv5V^oI(dvNnsjD;KmfZ6JcboK)-`|CUvTKC2woH(e{XSX>0et8tQL40K2Rf{scHT^%fI2X4!3T`~C3(2LE1)oY}K_n9>#FU$2hM1yBIEYcs4V_qcOf!hzJ9#Tu#AUR*XtHfxDv3;JZHNiT-CUnY06u_uZu#nNP5w3^te(luU?Dy>rs?k%^8T2&($1l!rD`@zW^bUO-P6-*a38FaWQBt4{y+J(A?@hwE2{}X_3`xfj)lwDKc~NUewm6~UntT@XO-@=i9{3}H|PFZY)n83JR4}bSgS4uxAJJJCe^+mb!0!DOrx8dQ@Mm>c-|V+E<<}kkIL5>RJ*syqhER&h&^ssnl~}ed?(9<l1&SF0`u2_0fii-bn<c#d>irLf)+?{(|uTRIN~RC8q{2beN;=_kQ%iF@(1D!Q|(^ncn(8~dgZ%-Oaa}*ER;lGQYgefZaz6mrlY5HAouudq;sVwsctaHKV~1F(D`PovTFK77ccbEZocbXZl`x*XRd)wuM<gYBd>FsJ%9a1Q^Fnyp}Gz%Ow3Bf>sQ?zS-yv!YUD$8j25fEo#bHI3P;~p67n<vUTN(1Tm|}a#bq<^W2@KhRph{A_oH$^)utYYU;?Rrs5K7zE|-K2Dg;O?|E(%|o&oLz?sTszOE&2HhKBYK)5qE3%%w@U%)&kOy2$7ytnq~Vc&F8YZ{Fc`WCox9)u;~MhbV*`s<n;Vf-W)&7%`V?$7AMk15kbATPrv+>`TO&U$peGxi0e1Mr`O~-(a(A2d7gHt>RYW#wQi|JKyFjSTkgEzcS8zI}MkL_sRwpssiV?jxbyV3J^~tFYMB6iVbN~6OzyGIU9d{V5-?C&26SpAQgX+8FoLws_&~3!}7;CKCt1leGsZsxhwLYf8jplsRAN(8t?f+eHY;9_ZX#~{%lo0Npwi3NzP=GJU4ImI}6fidv&ov;RX*{j-Kweige9Rbg$~zy2cOQl@8)ubj5a}<p^Jd<=n4iL^Gm&ewUd01PVx2<BM>B4oi%jk9A2o17S*a^WF-h>N;^6?^wcw`_x(<Y5*AZBWXwJPa*UNi)lo(Ov!be1AO{PVjvvoHLp$N7pwjHLYLY4l%dSWJRKVSWu9UVS2B%<6#oJ2J%m^aObnV`)cb%Q^rzZ$1JXT_z`!$IupBwV_9jxWK^ldne<=pAOKY#Vo{e4r&H(D-j+nKW`c|-jT|lQ7;`d?nF7by){DGW2_?0%lP_g~3>!)(0SSJjk0=B6i#rp?~QD|bYY{71%0d6DD0kWxbMk=xx1xhXs&GhYz8Q__Qoc8-p#|Yeku(BztrBZI$p(%*F*^h5dnGzcu(b3NrU?(PfpkN;P@8uu5>w&Tf?PSl9ck9u8LoG3{kHQ6I841Jp;b>!8LLJv5Ve6>%u}i1G>tANxvw_BXr!-BgTa#l3BmMvFE!duVm1Xe3#>j6ahmnIBy~P8uam$26-vpG>>U{2p7HZeE1>V&X#RYcOOKy*5u5L^2pxnPOb2>j!Jsu)E3$eFVB*;JVR9LnZ{e}kE04&&4;656;=}B-RMi-T=0I-tfSJBMlVC_lt_EqKqOb8>t^sQX7tPTnd@5iU&1~g(W{H<js<WhEoTbIPp;G%Y|z)~kc-p%kLoyE1^)X6zEq;f~nHPd%YU_k5hDVL1x$1{M#WBsDEBE!tm%A(#SUybThq~tNNle<h7f)+*YZa&LOco}J);)S_)B_cmPunu#f$qoSg@GL3xi78elz;n+}H&bH6$QgIuT@G29q4zW6C@@Lu_v<T29KwzcdO>70g4$-RV*ck(9kQh0MUA@jnURqHK}+Hq_GIA5G<~&CfpI9g>!XZh$?yN1Fxm5Vh_%gnB%_<y!?Q}?$F44#=rz=0zt^oUd5^dO-c4{1K?$>QV`q_R31q1--QU~TM~uw;t}bZoZwIppaS6(X!Zh7ADCi^sw6<Z&to-nuyJiZwd(sTdl%F!>RsU4C<l{{BP4fFgtCI~sJC}{a-uG&y4w9?do{j<z>pClIZYA7l)-@~9FHw+Ti5Bk<Vti9RiS&qAsse%f4C71?^8o%T>J|Yb0xpl~Q7y|kjyu~l4Hl*P65XPXIDu{-j;VasUobB)f7<rODucgFf!3~PA=IJ%N7L=|BGNR3>WZW=$0;!0%cmfRogt~=so7lTO`XI{sSekKj&Fo21quhc+i~jaU5;wDtWQ@k7eG<K)@!Y?s4o+sS)yl4;*f%^11)WViIT@d_oeQ(BkEe52m>})kts*n)+h{f2aI}}bW!1!O6#yBaA6Me!EBb^;V&wY6W%Rb#!_asv(+`@_TCVEF2#5mZo&tXV;gpLW9z3T%6ypuLD_g#c{T||cfz9a`g>+{9RkxKU?Z_h&dI-Rxf6ooB5wPa3masSy%=!wCiQ`uh{}>wmjj^)!U+Bk-u2k$Vw>v4ihYDqQR`tfor+np05;>W2{Fth2l#00Xocj1${L7BV42fayrqtVY_Bo1LJ{(QV%9Zqp$ZKZ1HTpF?ZV9}rm_oqZN;#5^}$<0#^R9Y!fKH%LvvLPhsU8xoKexqB#J!J=S3<4&V(~})hnQgv*}bv(;;AjsSeLf2GpOZ2|7}rdm|8nzB@)CI9+{Ka@dGfz9y|I##G;)rZrkB1}xb3deAE5@Mj~|zq`YfX&m4xN^Ff1_=t5RL-~+WB+)5vRqlRl%9L*24qcCzfisSNwfK|<$cpe@!&7<{IOxa*-SqC&pdkqV_WBdLTJ|@}N5pd1+f8A~*ut<99U6o5+6}NP@9O>iTgx&Nj&K7He%VK$ND`9v=I5;9w(<dXtDH4W#eTtVnXp{Y1E2MX06O{xbD`*xA|r2v_G>6iZlzczAf6Lh4wEWwQFdNKaflY9T8ZR*bKKun%cd5MVh7=;qxZiq0N<Ku2PdTJaCB?wu3psDSQSQ*d06xi4ED8X^A}rPz+B{_C=&^Wddnv+T5k_N>c`{D_bv8qzBx*iy?P&9=lEWr2jDoid?ElQ3pz8@rdqeVg?cX&nA<R<$Jg=~_vIDDBPmtw(PEAUiet4U63rVLUUx<$y_a3=UFy`?-_x|^#1s2w?;)CR?}&hYV2I&QAjBU}bTFJB>s!c_+*DVLr4U$$m<|K<F>HQaMR9)#et5Kmx@@m65Zx;czHxulynp;2wXq{lTx^^Vh*cXMm3VHnjK8%jF+b|fxzXJAvZh_vX-Y^WpiRkqmPs0IrQ{qftjTJk=x`pIC-_L*$7-naZ}|%fz=MRae+FqW;lGWeYC`&rs^JPgu}~aPRg1qF{>{Pb7?Fvr64*g{4Z?Pu;vOOeyAw3Pn|I*amX^8ANUgTLm}~-a2IWc7;wCO}<wKA-NvsAF{CiH<3QTBG7~T#1t+<U%Q^BO}Tfkz0xU%9oWzK^lQ3edfzV4KZKctY-iCZ;pB+vG@*~Z)*KOh{`&aXIIP-OW~6pd=!u8NjK?;-c#hQ5kmRRh2gC&Gf4mYKB$Yssne1-lW@`<YDy!pN&9H6v$)k>{@VX3#pxW^~Xv4>HxfBRWOHwsH{#<8KZjhXMur;L)sWZgh44FveT*oAL)J%?X2}a7wbkn{oV5mA6ZtgWlX;{z}q(0|_ol;lCF5_QGrk0)wf-)!YDT@2bGHFdNNQp6KGX4Wi-{7@8qt?O*XqUpu460{E0y)$>mwTm0OJ{7M^`24>Xt1+WP8v|kzIP^;<hr89Y9*1NSnlBrx-4e=-CQ-$i{qfQzu(aw(Tq!A<4mKu*k#rB-@;~Xs@q6p*7QY%@WgH~9IFi=X3A^nV1(GUSM`jnb1NH}ta;wLwngO)FNHtb%?<{NF|C^z|!n`dfm?<sF_-Iuh!wzqH~5h9>Mlj#)hyfvntewz(yd+ZVf&)I`u`n#JyK`Zd2pZSc;%}};bR`5)YnLj-w*kU*ys)E1#jODy|mV$Rf&-97}j?D0ai_9zk2?U5xduV)j`H@eGAugNCk`|CO2U{Zs{hQX@ZRR&@lK5q0DQo>3Wlg&0y6f54?UJnEJIlf{$!io<a_~qAGByQudpmulX*${bBnv(jd(`+;Z&5)7KX78Tm+X<2B+}USb6heE$D>?^Oc>~r6*RkV)>GQTw})P!8(#$Ul7&dUDNc=#Aucj~ejqFmLF~Qb+RNX6$O<~!%XA|->2=JFNO!L+3>jiDm=RojP-U|}h&V1vI?%STigC`EX;|i%D=|cRZhtQdi+1u@^>AdA26jNR*56VN*G8}z6gwOgKWQPR$9Fkoc}i0=4nic#?pk+5X8P^p0HDI7hn&?G0OvRpzaL7yd&hfD*1Y}Y6yu!n<%GrOs(=BHUWZY-;KT~qw@~l?d%r$Gv1lkF;+SQ7>SH!8j5QWzJzV#kFBtvfVuQ{(7OYW$2jeKt;^<6FpSp5;kjGY$8*!8g@DWPdCA)Pq{}ecEU)pC`sarEG8`(0*J60f8Q!RklcvzW#3$5f5Vm|-;QqvL'
HB = '05Aax$B1rBC|l&oI^zUbI}grE`3_VY2O95<?FnLT3eU>O-Sj%M8JoeJN_H7XL+_@4{BNpVw?6B}wIV%H*=mijy<yhg5tketFi5bx0<#u)_?z8iLA&JGKt(w@ewlqsa3GvkgF>mG7HS29c#OS24WN$`8@@0wR}cMxl=ZX0t2%t0SZdM^vOsY2f=>6V;mn656e{yDtnK>}bKyI5w<d>Z(I-g^EKhd-9(PlDwGl$iETBY$t4I9%z%HK8ia;FuslDd;03PqmIdlN5aN!avrLw<A$Dy_9(9)?t6yR}3xLR&-P^<8MBDgM+t$|b6TB()O+HQ%7$B_Xf*bd5g=7ETiUJ1!!Fm$0Gv3u9WGCje}=8@#?6@7891SQG4FdUD>$tCON0tf)nFcEd9oinwrd2i0qKV^b7HnxMgDVDQ;kfkTpt_6!+f)91SQN}f0E1+VAsXU^jt3PYFYsjL2-q)fTpKQ02JC_b7HU{+-r(IAF{3o2V{vppoDHXAf9OX8+>|)b!KN(`h*@WDCM<)?$t8YeDxG$$~Z#Um-@xy!!?pc(Cwg^egfbV^fZl|M^8xxRXg8{MjQfO7Z-N&h@Yr2-w@j+ca{#wK}$)AQY)WFc~?!{fF8p?=^+2hiP5D9Hihc^f_G8cyu7}RjkS_rx4+f`u$Y*)9PXLy_RY6M-#*o|pz!gJ_J(xLO!pKe>BPi=c-%UJ@zEdYcG0@8iv)LRvmRdm*Npq)yTA(`915|X3+dq2re!Nr%J%00xz4HV@6-!FX`H_L~xy12M?#W4Uq&85^LGR)|?=L7U4u;eU3wlG2TlRGrN`^?#afbK2RL4!!^Z<*P%p8FKePU4gOMm&8Gsfes+O$yiE2Y)RbeS~K2AgBrNei5Q_%U`+$|F6vjqxprs?*#qrR|b%Pr-|@48}G&?<cnwAHVUp2VE+};JV<Uqgs{gD7;MJhfz1EV=;9Ho5$?k4HLmjb$<4x@C&T7x21gs{sttl9bjdk_cH;(T;=BZUH&E-yna2{K4(oVkPtvlCsAEdwv?BzVv9c}+$!|dFs7I5@D%WAPQBI=2hO|(esouIK_Frf=njn$pED18yenR+lY8)dyjs;=)CYcT`xPY3w#&`!mJYKfa-KuZNOF(}%|J<z&Zop<;ZKccO#n0(fnKk#>3`H1eqPQZzr2MRgfj1hknJn~#1w`W}sz30q_wmKkt{TKTNW`!M%%ZG-q{%PVJGB`dZ5to;1W+s1o$XRFc%y)oAF9aY6pGDw;3T9r%#);(<nVcavsUEO1_QNp*xkLT$_hqmEa^!gQAswLw^PdMebzD~S|GzY;1T1$DpZX2>5N6|ftcv<WZqQgmHW@}JTGP96y?-^U=Nhsq}*4==8Iw|1sYpI_d=HB1c!|PUA0(&C|~AzDF<6+ULG8@P|~QT;j0fE69=}DM9#{ZuU6zn8Dg&OA3~4hFBM*a5zAOH+Y)y7hrGo?4*!CCYQfgD<d9_lV>7)$J$@foj-$4%wQ!0JnM^E@$7*6TEyBVrQu5EF^UAYV;T;JWcwbqoDiYJ9DxBdQGApf<pWXd0zFc_CwNg){sGCWuK&Mt-_reR>hskS$`SZEJbhbS2^vGg$NH?*bw`x-bt(}!1fqjnRpb_|OyUjh-D0>t1TmiK9Mb}A4)8;fTt*T1jHbfuU@xkB$<;FYmb1Y)8`4Q*N_@Msl2A|e%W)PXk-6+oDwibKd-jNGW#vR<r0LsLXteLFEn#ed+dE-tx(F%)Om}Y<Jj9)LJ-f7rR4xwiy_2Bgtno4L{w>=d_#eri%@?WejqW>jU_ndB}7%}6tN4PPM+bZ5pc)t=_yOm~csHj${2KfxtjB-c%wrz^QAG#SAsm$|v^I|B2`v6rHv*<Fmh&!pffzyfuaM|<aD=l75_ge!zgFY9HiN}y09%$WUGw>zV^r9HB8&9|X)n1ZGOVfPr(cCI2WOkyL8lg#UrCc(1E*DvwVF)Z)#X!kR;J>(J`dPZ#h+C^A<&V|^lA%fV1PYM%#}CobL!OA^;xWM;ER*%nB>)#o`TC~%nRp`nu2G0kMw%#XgM2nlj^aK=;CL3vaVzOXq?`ho_TG?I;PjzJ2CIpz=y(9ZD~jF2@9@vAcSGfF{R^M2l`-Guv>AtHE@f)6`jLrT)*vZpAxa$O3f9qt^m2A1@p~FWK#XGEr_+u_bLEy9Ao+7OnJ(Rks!Y>+aKuTRb+ejgVBVX#Ve$z4%3{m#^I5f%JCb1!H`eGN;%X(>n3mMyZj;1W1fOO4_As}>-!@B2&<{a%g%lUi#|^N{;L<4`S}%-2|M!H=1szrw3lsY!D6h2_OKIvEQ&d(M$Q<>68_J;jji>}$6m}z&v_*#{rpL{gtU+prX;1U{xKv)8R3lO4EwEX-a6hF@;(yO#H2pKXERkjr`<qOZZq!7h=}Itx+U7<y?_=b_2ZP;#ACdE@_(9`t))zqD#3pKy$MH@eh{_Q&rcRxmWl6xcGczxafejNAFkF=OyXQ&?>og^1=uB2FgP^8ux>4xh@UIVMXc*U<ZHXZg>{OXG$)Cz|UMIR&QE3M#OraWV*xKMJ{e5vQs1RD?xpmSq&6NYLDn@wetzQMR7MI3xdr4uYxlvv>f>SPs;zo3CyA_rZ8il5h;^>#NK(BEj;k~3t`?d!o!^yQKL0VP&1T#{F&lOJO^mSL!kdSWiOUFt4T2{95D`Ee{Y6<XNHnfPLzkz`sD}O#_#q4$A7o|l({0$Se3_&yBdELEGMi@X5qa%T%tp{N(RM6z9I14^LAMC7J$t=jM$j47zpimpkwR}O&NjMLeL3S|lj)=T*UY}EB&=fh>Ltgiz!mIJBe(WL;?!1<Uo){jv2@R5)2`;y}gc^b6gQX>3DqGruR0+>A-*F&31R26I>TEwH)pUr^`!b8>{-ta5l(tx^iy}YD$~$RL_%(wJ{i9nQ*rWZNbFlyuQOUd_>7)|Buu<|KU2AEo&xc(~$x>suLP%ThdEwP8ABvpYDne47yuHj$?rtQcjs}iDvqg!MX2aE2kwoL{XyF-;g3_EB9r5PGg3;lFZ%ob(5@9-JZW{m^^O9oA7+JeUhrH;8a(a6=Xj0vT{eb&Bx-TD9BE93y*cgm`%y!t%9)3vh{D`-(%Y5$Smtr({r8PFIrMf}IDSbR7kMnRTKmS@1IR;rGhkx~I>D#EgnyFLwIL3(4lmcitbVyES1ef%c9VMG9lFdQ4l7|7$Oy@AKwtb6-$gv{)E|dK3DRW<yGE(%(--BsPt>+q*0=(aR6X>9ktlO_tO0l)mUpC3DJb^33(D4z%*X;8Iuxb=SxChyCp`mysB_b>t{d+9Owo)OUv-_8@!jM`(Th!M`^d;VF(1W(jE80d$NH^#Gg#Y20szqIAo9NjBC{zBEc`Qmv(?@G||9T4qf9i<elS<06{y@uYYAHgNQeyj;CAQn&h+%5M>3mZc4ttu<nGXLv2Fsus6OI@z5y;ocIPxhP)3kp{>KL)61M}6<sK+IbZ?s=QAnE5PiEGYsh=}dj4?Vy7MZ=f'
NH, HS = 1024, "d150f5641b6a993e1335c1136f25c63603415858a1a8001a0e541ce13053502c"
ML, NSW, ADV_LEN = 4688, 2048, 264
BWC, TGTC, BPR, EXG, GW, CT = 636363416667, 64, 48128066548198137983084182, 26094, 23772062132424552, "77.765547848462"
CS18, TAU, OVHI = 40000, "67.736238212045", "67.700293052094"
PS, WS, OS, AS = "2f6be674b7baf507a81d94ce62ad3c850dfd6616fb47d33cd05e4eaac6e2d0fd", "5a83d9a6e764d4711b2fc3df7acbfd7999a992ab271f68b0667458be6dedaf72", "2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97", "2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32, M64 = (1 << 32) - 1, (1 << 64) - 1
FK39 = tuple(int((p ** (1 / 3) % 1) * (1 << 32)) for p in [n for n in range(2, 170) if all(n % d for d in range(2, n))][:39])
rr = lambda x, n: ((x >> n) | (x << (32 - n))) & M32
s0 = lambda x: rr(x, 7) ^ rr(x, 18) ^ (x >> 3)
s1 = lambda x: rr(x, 17) ^ rr(x, 19) ^ (x >> 10)
S0 = lambda x: rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)
S1 = lambda x: rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)
ch = lambda e, f, g: ((e & f) ^ ((~e & M32) & g)) & M32
mj = lambda a, b, c: (a & b) ^ (a & c) ^ (b & c)
def fixed_one_lcb(w600, alpha_inv):
    n = len(w600); sc = 10 ** 6; rhs = 1
    for u in w600: rhs *= u
    rhs *= sc ** n
    lo, hi = 0, CS18 * 600 * sc
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if alpha_inv * (mid ** n) <= rhs: lo = mid
        else: hi = mid - 1
    assert alpha_inv * (lo ** n) <= rhs and alpha_inv * ((lo + 1) ** n) > rhs
    return lo, D(lo) / D(sc) / D(600)
def t0():
    dc = lzma.decompress(base64.b85decode(DB), format=lzma.FORMAT_RAW, filters=F)
    mb = json.loads(dc[:ML]); rb = dc[ML:-ADV_LEN]; adv = dc[-ADV_LEN:]
    assert len(rb) == NSW * 4 and len(adv) == ADV_LEN
    o, c, sm, fm = mb["o"], mb["c"], mb["s"], mb["f"]
    pk = {}; td = tw = 0
    for m, dv, wbt, pl in sm:
        td += m * dv; tw += m * wbt
        for w, oi, v in pl:
            k = f"{w}:{o[oi]}"; pk[k] = pk.get(k, 0) + m * v
    po = int(hl.sha256(json.dumps(pk, sort_keys=True, separators=(",", ":")).encode()).hexdigest() == PS)
    bw = sum(c[k.split(":")[0]][k.split(":")[1]] * v for k, v in pk.items()) + 3 * td + 3 * tw + sum(nc * (3 * (kf - 1) * wa + (kf - 1) * wr + 3 * kf) for kf, wa, wr, nc in fm) + TGTC * 67133
    w600 = list(struct.unpack(f"<{NSW}I", rb))
    wo = int(hl.sha256(rb).hexdigest() == WS and len(w600) == NSW)
    wm = sum(w600) / (600.0 * NSW)
    sd = math.sqrt(sum((v / 600.0 - wm) ** 2 for v in w600) / (NSW - 1))
    lo_m, mu = fixed_one_lcb(w600, 1600)
    _, mu256 = fixed_one_lcb(w600, 25600)
    _, mu65k = fixed_one_lcb(w600, 6553600)
    hrb = lzma.decompress(base64.b85decode(HB), format=lzma.FORMAT_RAW, filters=F)
    wh = list(struct.unpack(f"<{NH}I", hrb))
    ho = int(hl.sha256(hrb).hexdigest() == HS and len(wh) == NH)
    hm = sum(wh) / (600.0 * NH)
    hsd = math.sqrt(sum((v / 600.0 - hm) ** 2 for v in wh) / (NH - 1))
    wz = (hm - wm) / math.sqrt(sd * sd / NSW + hsd * hsd / NH)
    _, muh = fixed_one_lcb(wh, 1600)
    _, mub = fixed_one_lcb(w600 + wh, 1600)
    core, o18b = adv[:192], adv[192:]
    w64 = struct.unpack("<24Q", core); o18 = struct.unpack("<18I", o18b)
    assert w64[22] == 0 and w64[23] == 0
    de15, da15 = w64[0] >> 32, w64[0] & M32
    al15, ar15 = w64[8] >> 32, w64[8] & M32; al16, ar16 = w64[9] >> 32, w64[9] & M32
    a17, el15 = w64[10] >> 32, w64[10] & M32; er15, el16 = w64[11] >> 32, w64[11] & M32
    er16, el17 = w64[12] >> 32, w64[12] & M32; er17, e18b = w64[13] >> 32, w64[13] & M32
    ds10 = (S1(er17) - S1(el17)) & M32; dch0 = (ch(er17, er16, er15) - ch(el17, el16, el15)) & M32; dmj0 = (mj(a17, ar16, ar15) - mj(a17, al16, al15)) & M32
    seen = set(); p144_ok = 1
    for i in range(18):
        for j in range(i + 1, 18):
            u = (o18[j] - o18[i] + 0x08200480) & M32
            if not (u & ~0x18600d80) and ((u >> 7) & 3) < 3 and ((u >> 10) & 3) < 3 and ((u >> 21) & 3) < 3 and ((u >> 10) & 3) == ((u >> 27) & 3): p144_ok = 0
    for b in o18:
        for k in range(4):
            da = (b + (0x80 if k & 1 else 0) + (0x08000400 if k & 2 else 0)) & M32; db = (da - 0x00200000) & M32
            if (da & 0x001fffff) != (db & 0x001fffff): p144_ok = 0
            for d in (da, db):
                if d in seen: p144_ok = 0
                seen.add(d); el, er, al = (el17 + d) & M32, (er17 + d) & M32, (a17 + d) & M32
                ds1 = (S1(er) - S1(el)) & M32; dch = (ch(er, er16, er15) - ch(el, el16, el15)) & M32; dmj = (mj(al, ar16, ar15) - mj(al, al16, al15)) & M32; dt = 0x18 + ds1 + dch
                if ds1 != ds10 or dch != dch0 or dmj != dmj0 or ((0x80000040 + dt) & M32) != 0 or ((dt + dmj) & M32) != 0x80000000: p144_ok = 0
    ao = int(hl.sha256(o18b).hexdigest() == OS and hl.sha256(adv).hexdigest() == AS and p144_ok and len(seen) == 144 and ((er15 - el15) & M32) == de15 and ((ar15 - al15) & M32) == da15)
    ln2 = D(2).ln(); pt = (-D(TAU) * ln2).exp(); phi = (-D(OVHI) * ln2).exp(); ov = D(100) * (D(-70) * ln2).exp(); lm = -D("0.61").ln()
    prs = CS18 * (CS18 - 1) // 2
    ov_ex = D(prs) * (phi * phi + D(2) ** (-32) * phi) + D(4831789056) * D(2) ** (-256)
    ook = int(ov_ex < ov)
    def sc(m):
        pw = m * pt - ov; g = int((lm / pw).to_integral_value(rounding=RC)); assert D(g) * pw >= lm
        return g, ((D(g * bw + EXG + BPR) / 59073).ln() / ln2).quantize(D("1e-12"), rounding=RC)
    g1, t1 = sc(mu); _, t256 = sc(mu256); _, t65k = sc(mu65k)
    ok = int(po and bw == BWC and wo and ho and ao and ook and g1 == GW and str(t1) == CT and lo_m == 3079475986036 and mub > mu and abs(wz) < 2.0)
    assert ok == 1, (po, bw, BWC, wo, ho, ao, ook, g1, GW, str(t1), CT, lo_m, mub, mu, wz)
    return {
        "site_matrix_ok": po, "b_win_ok": int(bw == BWC), "n_sw": NSW, "n_holdout": NH,
        "w_hat_x1e6": int(round(wm * 10 ** 6)), "h_hat_x1e6": int(round(hm * 10 ** 6)),
        "welch_z_x1e3": int(round(wz * 10 ** 3)), "lcb_m16_x1e6": int(mu * 10 ** 6),
        "h_lcb_m16_x1e6": int(muh * 10 ** 6), "comb_3072_lcb_x1e6": int(mub * 10 ** 6),
        "s17_o18_p72_ok": p144_ok, "ov_bound_ok": ook, "g_win_ok": int(g1 == GW),
        "time_log2_ok": int(str(t1) == CT), "time_m256_x1e9": int(t256 * 10 ** 9),
        "time_m65k_x1e9": int(t65k * 10 ** 9), "w600_sha_ok": wo, "holdout_sha_ok": ho,
        "adv_sha_ok": ao, "all_ok": ok,
    }
def a256(a, b):
    w = []; c = 0
    for i in range(4): s = (a[i] + b[i]) & M64; c0 = int(s < a[i]); s2 = (s + c) & M64; w.append(s2); c = c0 | int(s2 < s)
    return w
def l256(a, b):
    r = int(a[0] < b[0])
    for i in (1, 2, 3): r = int(a[i] < b[i]) if a[i] != b[i] else r
    return r
def c39(iv, m):
    w = list(m)
    for i in range(16, 39): w.append((s1(w[i - 2]) + w[i - 7] + s0(w[i - 15]) + w[i - 16]) & M32)
    a, b, c, d, e, f, g, h = iv
    for i in range(39): t1 = (h + S1(e) + ch(e, f, g) + FK39[i] + w[i]) & M32; t2 = (S0(a) + mj(a, b, c)) & M32; h, g, f, e, d, c, b, a = g, f, e, (d + t1) & M32, c, b, a, (t1 + t2) & M32
    return [(iv[i] + x) & M32 for i, x in enumerate((a, b, c, d, e, f, g, h))]
def tn(sd):
    s = hl.shake_256(bytes.fromhex(sd)).digest(160); v = [int.from_bytes(s[8 * i:8 * i + 8], "little") for i in range(20)]
    a, b = v[0:4], v[4:8]; e = [(1 << 64) - 1 - x for x in a]; I = lambda u: sum(x << (64 * i) for i, x in enumerate(u)); ia, ib = I(a), I(b); m = (1 << 256) - 1
    iv = [(v[i] >> j) & M32 for i in range(4) for j in (0, 32)]; blk = [(v[4 + i] >> j) & M32 for i in range(8) for j in (0, 32)]
    h1 = c39(iv, blk); b2 = list(blk); b2[0] ^= 1; h2 = c39(iv, b2)
    obs = {"add256_ok": int(I(a256(a, b)) == (ia + ib) & m), "add256_carry_chain_ok": int(I(a256(a, e)) == (ia + I(e)) & m), "uorder256_lt_ok": int(l256(a, b) == int(ia < ib) and l256(a, a) == 0 and l256(b, a) == int(ib < ia)), "sha256_r39_avalanche_ok": int(h1 != h2 and len(h1) == 8), "select_ok": int(all(((v[9] ^ ((v[8] ^ v[9]) & (-c & M64))) & M64) == (v[8] if c else v[9]) for c in (0, 1)))}
    assert all(val == 1 for val in obs.values()), obs
    return obs
if __name__ == "__main__":
    req = json.loads(sys.stdin.read())
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": [{"trial": int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations": t0() if int(it["trial"]) == 0 else tn(it["seed"])} for it in req["trials"]]}, separators=(",", ":"), sort_keys=True))
