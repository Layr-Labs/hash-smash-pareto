"""E7_H941 v14z4_v5f10 (14b erh, S2Q64, drain-loop, gross AST): B_win, w600 LCB, ov, G_WIN, adv, live H5 w11+S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64 as B,hashlib as H,json as J,lzma as Z,math,struct as S,sys
gc().prec=120
F=[{"id":Z.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%O(Rs~HPL-62;+yZt%>nTzMTmc)$G%?jNILmMrM$PXNuUexOiU<SX#Ear<I)ON9>MAZ^xXk@%>!^BfFo4{vF(KY`MwfM(tpEWDTPFCcv?D`qJ+sUrjKS@RVpDh?*-#xVBjsr6v)0BD`hH>&q;~1&5!(*PjS$5t=doZ)(DopZJ>s7R6sw8ez{d*q_(&-WJY&Z>-H#6vWa`Pt7I1sRnDTt{UY+6rjjv1;>4ybJj64NvXzJ!z1{kN+qsyd^{!A~{^S`^fZ4toDyJdu*2;U(tUy!S>qPQ=F_x!;W`dG9+!$_%TegE5-Vc)d%_bDz(SDE}HBJ#^ZR_koork)!miWc;!$suiyYZKzuWMkWosW-|-BMwHHgeaE(*TZdKUv~F2i0%*e>fgEi@LTGC?k<fKDMjH(ccM6}wx)_BDCpy%H?86ZLH|f{!#84tQcBF0ag~^YuWx(*zDL7u3zWp~#y5E>exzGeE-qSsdW2VUC&!nPQJPWf>SFtTO*hm##ymL_2Sy5MQ!N#sWA?0p+Yv>s{*sj(*B3f-DaabbYhiIT69P+P<Zk$&i7`OZ<CKqh8&JsTVkc^h$vEWQeHA)x3LGfBgy+EZ@luf^fdRzIfubY0*iCtiZ>H4?$pmo)ojjz9mxMPUcjYVbi;5;ns9BK2nE9B?4-@R^6&K3C*+w8zw0N9UHBEf9ft~w8;D<__{d_oQvNhk|i?=1!nnVHt<L7CqL36hcO)#x(UoLUC1RFk@XZ~C>O!Xo*+e~WbEzAMuU`E88`tc#I0(HXxJL#D3_}R~<i#<}ocq2K}8=fb5kh&!%S+!d5PYEi<#AGtV&&*b+tZ961<*)8{PM%)1T~^4WevVYE@gG<Qa<SwP?0hFQr7&(t2fYwux08>Mo+btk^GR{A5W%BhUe5@Mwey#vvh59#@@v3Z6LrbRNR$6Gg{lhG0hdUV1v_bhW}}0e<v}LP@}6n0%Ozfywl2uJ#@m=ID7z+&ye3_CIv5JEQ}OhK{AL9|`~NT>a(y!ZtgWkQ$*93LCW$|oR683mAjkq(Uc1sUasQ>=o{0'
RB='yiS#CwRWdjh$k2GAf%vseivd)V-|!p_aX0QX3sE81{HpU%BInxxICA@hDt7yJbv;?)GtXLY!F>cNYT9jXDmVkpmu>4xX+@==sEGn^1j0b%|F~_T^S+nE79V<PZZm)e{6w#<NkzRXbeGvP|wh_!uk)B*q>UwX}NTWi<l*X51Z;)&`W*Y!ZPg(L}hk)DgvHn+=4@D6~Z%%^Gq&xD-5Q8pB(9Qveh2m7x2GcZypd;!1;SWg1Sq74PDRwMISsr%#_*u)!&tugS||X59ZjgX!~WCD2o6R?xwvKXIcXuRm*vL)W`az^PrRRK38NI0Gg=IRY6=dfMQ!BPfl}*m3$yk4sx^o)U&0Ft8#2TikJ(?_1uu+?WF2k%~WCSjNJ>ngfUKuh0Ow*5qdBPUGW_W1vf+YXc$|{UQjWH_kfRMuX3JGfGUkk4B*8Sj!#bvi)p{k0BbmIo~pLNFrR}o+A9BZAo2YMrgVBzX-y$&>{ZSa-F5%0ha*w;8Uk{xta;Ekf@ImOq5Gngp_gohkAJ*{Ls$073jX{d53q)~a&SOZYeSq)bA?1-NYL~h_0sb`rVt-N&`O(te|Z-J<zQL5ONoUoup!6%3$;+VzB`G;DNdiTY)sw6wX9HTx=knRo!&y&xS;3u(3U~ZEx0JLp5cBN>dR)fv^*ko;pa~OX>ciXkpuJoXli0fEu7$P?@gE-y=#H%%$He0m>(fC4zwPb+;B?FBA)}zb{UZ5HoZQ2Apo`e>&9l_w%`6N-8BrG1T?Uk*^!ZlmlF<4ikddI6mEwB69y>WJ=42rm&~+UdcY18s7G?v1TAIF6@s4n3H*U)n;;xq0ZDa;j^ym63H**;r+SXkG?`VeDMX?8br3{RdKpG#Tz2Y=q^d8UBAhdvF2Zrs35T;tG^9<kuo9&3*AsA7f~2Vm_@?_+bTbvYjLPxV)5^-!Jo4rI*rmWJ4I@VRAwH`?7h$aSn4`<Y<yS~hs28<H4l8=oVEBtcr$GOgPH}3&%$T4WV`9MchUBVYp!r@4uYfUMTKmpz0zh=~EgH=kp%P%Sl(hjur0Rzd@J!}%7jjlglF@EV+#~G^ma_f0#D?gTB7}H-k_#5Q>()^j&2O@&-F4zh@Hb2C@-;YDM5a?$;O;p<=GEJqA;XBDBh!5LrP4C79mspp27$vodsE^*7T@`YioydQZ%dq9c-7vahXG#x_v;>4IxJ7*GhAIlMo~K-@Vhr-9m9lp9zZVVv~z6l9yirDsF{-kh^ro^%`eNqc>?+)@$Lr4hc9jlJBhCMR=%U3i|?o)??Ko*)4~VGtaea-(fdff^&rPT#3{vk9Krx{-FQ@oXewB#`7EXusLQ92uEmy9)=Rwj)R5LOTp>+~ov|jJXknB4=42SqrP8??U~lHOknZF9&5lSdYayEfsOxtq05c_-vUxHyAoy=l>5zOEbT%qo9*)qel3029Df0j;qg+|oDJ`1sGu>Ed64(Vegrhlf7{Es@T4!Wgw3?&9T1+8v{b!q7^}#izsXP4X({c|r9bIml2szrTmi&OXqrARFd;5E`P{G3YqbgLR-oL9^m&EuBOnrUi$ovx~Tubf+uSx{d86t}Jd!7=#^80t)p%?&u0Q{8?!i3=dyoaQje9%PU=Rj!{0<B9Kmz51vk5jYffC^W0V2kDOy78^KliuUPU;`>rSEyTXbq>1<46F)^MMX`3Od=|-m_%2N$z*7r+La*v>WwW&XX2Dh4lz5~tT7<2DQqtS{-s8FnujxxKK*qm7YBdY2u`LcC=<CG-Y^-q1`SbzJr{XA&r2ObE#Huw1)2V4LDOozXs7p`Lloe9Z3MsJ3cniR$}O}58Q0MTRiEn6b$>JX!SC%}9SQuQ1^E5kp{H6I|JWhH>0Fr5r(r;??|uvaUyzgRy62z`bi?7Oj?=0S%DWwG+D;aK(&xKcI=q`<<O^07eBUf_Hixh^ASLv>AYKk19D>`6NTAWsESI1|XJ?flXlphKmRA5xPVZD7(4@ajvcB+kU-WqPH;Mu5olCewiVb1z7V?X5($|@(Ya+%X-a@DbyeSm+V}wpN9JoZNO^b|qLT3-$3o8o|_?1XqB1ATTBw+!%<j$7IA6wAISx+>MF~2NiZQrZq8C!=o-9s?n&ie`8ou2ixBepH=7^s3+mygFsko2>xqXZx3K$D5Xgz1Jih6ft822W_^Z7N&eitFD`CLQNOPacSn@zF$n_hpOwB<SiKex%E2$)U?=sn%-h8(u|c!dJa$67RDV&gNFvHwiikv-(|&!@IdCSF;#bBgfsvH;YiroSPo#%?pN#fI+YH&udEe2_ub0dT)SkE`a-qVjXehpEYt3>=&!;-Yg(oxfm|B7dlYq`3L81N_Gew;E5c&Wxt8DgP{~N_&v1w!IV)=CB|i=RSAQv9#w)BddYp6V1vZ;$d!ys1k)v8UxKUPbimNVqaN5Wi<2X}w8cutZ>=1z0Zd5My=~njx?LP2eoyl*+Dkt?)L|}Sa=v2`i6%Ne!>%Z!!ox6s1Q2Il(7v?E4bO}2ZXswubz2ZmP~O&Kp?WcQC-5ArV&v}Omjp3jb7Hl4b-nl5G7L>r*FAL~%#*vnw3>OwMV3*V7covbMRn|$^`u-Y)Gr&LEe}Yk4X!tYwFkFeb7sqXt9FLMN`f&qvqm<MsDmcV?R?9WlXqNWmx?8>eMHNH?QLOqo&}{I8M~PGRdZerw)oW;XnKHR{F=mV>89MdeK~e|KwlrLw(lKKM-dv}0|oBJI=XfK<FnMaP%l_A4}>0_dEo)i`(7#a@y0C7YWO=tgT%|5Dk*|OSeAYM^Emn@>d&i+zD8?D9V1hCG5>$y69KbLb$vo*%$u8wh-{wAaQ7DuK@uO4@hFr-kQD#N^4**4+rLkTcyL9|QwaKi*E8s@C8}ABhm(B8*r6r?FO=1iig$2Z0p_<1W~-@6!lT+V^GlbvQC-aXW)0^nF4O+PM8uWOdz!u7-6N42cd>b*AbkApi?Qb4jr@e6v~<zPIyk#BDXc(uFsml^R(|*TCRtBuNUp|~(`h>jjCOu^Ipk|e$ow{?z^@T`<Y-E5$8`uA_#%}Uuz#pLJ@T9vs#q1xuagpgdQPtz-nch(=;@2e@V20+ECdKoNxf1>FwVZ)WL_XcFDt0c8&Fc>LeU$7xVrT2-)QJOm~>kN^Wx8y!p#(wAQOW>#^AFzX*roM`(0ztKQP(%zfxakQ2oE?;uOG8a%r5+`Tbd)H{+iTu9tpfd8K@CsX3fea9DS9G0LDWnYb!KmO9iWc@X?QgTNbH(kQdP_t|5sw%E{V|2ShAi$K%b>swG-xzf=$rpqCm@r9|mg5=3;S@Ie*q~F#j!x^s&vp&mgnCJxocs+wHm)g3qvPQiYkAt{p!d+G=1Lu+i;8p6G2*Tk6rB`XQ^K#$2*mBQN_HqSSK6lKwzbK&@xz1!*_PL~bz?MaWZ#uG_a;Y$|D@4~Q8U=eWS`R|~$DZ#@&Tf)zI{ehyC*RWmQynKvNr`<dPDUNFEpTO%>I+qy1j90pOgmQd;t$jMPYlz@)1fAS1fNEBv%xlZ{G`U}uak~%Xf<+dR6(|nE-xu7!%b;l5{EMFf<!P3KR312(~k(r?M*Tf)P<DQl{UFtJR7Mv)n!HI7uUDb1|Mt*O&?i{DzJ^Gyd>{*pCi#OJ5UeU!0SxT6cs&F(w8rVb-3sU{hw=mBd`7NP~obyBw@S1&feR<0dTq04GR$E@*&g6G!AQ1)Jx6TG%L-lpJEI8;}7nB)-+p>Fc%Tg$1i8`IsV~00m@j*9EIb>t2r*uDO7sXCuWe~YZE~bJ+hgC)o7Q}N~zO~z}*sv=6$%3+i)9K)7n5fk?CYK>hOH<4ljytL|ewd$OiOh-j1g71p}`pX$yPkSE~8E=O2cX?z%h=kfCnm4BVv^0FqLAyjUS-NyY4u`vEo59cGPlbe|XDxl%_&EJ;xa$7lsg45(Dy7c7bOtTPC*cNqZY@M;}nWtf?SSBJdzIOd^H<IF4ac4y+)ElhF^+uTBKLKc;K?UaOSv$2`aUxcIh$-4(*n>Grqx+pCB)-6;~9{5nL%Ho>}C{hQtYcCmyRZOjWb&8j3wet$nEp3jyu-2NGfc{0@qVcH}!mWbLSbk7bY!k;;$(e8!W?J28?MY|70pLcJ*qj9~L0#e&y+HD8*vMM1GE*)8c=P^+T4hshdc^LMC}VTg+Yy%%g|gfNfLIBZm|~f52<~Lkj2ksq!pjB?v?S_BM$MUeYby0hg5#aifF$2Oqst9Q#C6{)U*2n{7;8OtfV}}o_ra?@SH3EBP&PCi0F}vHhHuf1VT(_BA&o>Whq{t52bXx_x&%T;#l#iN``TZ(YGvL_Y#hwO{!@%TF+d8F8B+-SLXk7JCU?W-pPp5qo0C<UlgX1*Ef@o!&T^Qs&b%5?31U5|>5!k9lj)h_a&I-QJItne?wv&|ruU-(!bo@lIp<l`+f{Z%!SxSI8XrA}csMBXyfh~$cCtH_khd**JVM}CM3(D`i?ISq0>&-w@!C>Q9eQ#hWZ>ro-$0flS~Oyx=eQ}M8N@rcP6L^RT?ok+b4VO|(FB(7yo`#rsM0#Du&ec8XtBk(PT2QBo3uoR4hVQCp}7Y=D-P|g+yNQyH8Ew&=%Y}^C4mnt^qk!w8{U=jpvhy|Eh43X{oIf#3?d@EAhc-xB5rzohn{p#|2Vr_vwW5q5p;Xv6XT?1YH=^~3LkGgsVxfHZPR_|cnNHRjdgnWp<(Xvt9yiYNn%)z;MQMREwtWGLGtIW4=)C}_-HrUJoZ&Lekcq145!I9?FDlKigJPodoQ2&a2)|cL#76((P$N9aA9@pp*VcVQ8RZ)hZM*gC_xIeFBji(P&ga}N>YOv4NlW0xV%ezG9a5zy_^qcpqU+yS~+q`onGlun5AGUCbQr{<@b@v#;@^qU7J#>WRF}{|DONQ_|iVI2B9dlN0MC_+cv^)^tzw@erYjH=)}^D5U9|C`f8lUYi}O%=G)yo-3C|AU*H<Yc2io<9JFnO6ICK*_@x=x*V;p(_EX@>#@R6kPmK9dMy}#~BH0y+2?eUzbD=y`#eRvNy>XQW_?VNYq8JW!iVF#mj7uBO+rVa#Xet=aT*iUVyB=cw_H}#WY-uFn^#qNFe2|CCdxwW?t9$CiJene*HzKEG>KZ&u^OAXqfY%uzwJ^bh3snn-dpv2HXx(w=xg;5rhYbLUT8c8QGe}?qiMU7feGW%K>&c`WGP0lxV}mnnq6S~`w~fTcpT^w*wJJN@q8Ps=c>M37_h#en7e0<kQ{a(%C_&s37LH=li%e`bCm&Mw_6OxQzdCNivvnBQUN%HcHat(Cy73Kr0;pP|(c0LD6+ROx)cp~O(mF==@C2kk$h=_QL_gCAN^zi%D1;Y0>3~T1tvfFxvzC2zz0WJc^t@S0ZLtPpwn}Q1Dp@%ol#q36m?uL>HlGG4*|JlA4|cEHFbIg<R9$a$qD{<<aD%)$0^MTk@G_?!CXyV)o}jQ9hpu*k4kj8U%9o@3J)O-VGY}R^v5%zp6XwHm$mLHfIn~Wi9Cenxe_;WbUvLo7^HkVoz&K`lz_oBI&z(%}u0wjMRHmW=@0)Ovd)?GGR>jxs86KBh5yI=L=So&-uC0tZ@%d26n|9C(1JCx4!G(_Gnm~8vCe^Xu$$v}v-+FgFpmfPTpMi-4>ah1%Tou=MLCoMgyQ>crgnMqS?mQEMw~p3HBd3Uslgk$vXtmZd1{T;kH4QbCO7N^O$p6LXS5uX!4<}0ud*OiQBLz~7Tc((1kStXomAM)jfF0*A$!Kc$zg%*LwjEGWQMwSY@HVq&G-~W>CITp7BaJ^c#nAf_h<SJDEwcj)_gEwqRz{jB=SmJx9Os-BaSXs6r$B-yuz+RH{|Pg%mTCG)AK^iAt@O;XHE)7nIaAUsv-Hd@zdomJ*%bPAeMAC2M>83kEWE67vOys!xdPeoYb)K{Ph(4o^pJqiI+>PG83Y-{GVpTR8SIT?L|J4fr$hH`N7ym+&T=xg8>gJssAm&tIG;zA-tbbqeb^_-ya1x*W2UkHlSO}e5kRE{q`YD>d>J}#!XGP4oz4U_wB#sYPor57rk`jJz_>xO#P*B|wbV-b4#sFSg=T9*My4dJ*ttGsGyd4Ouwxd>D=$2!qsYG72l985+ub!m^NV=8CB}uF2A&j{xN6yU{l}?Yg6mTr_K(`mj0|w?;Avv}>akKiiu#E*Gq=V{Po5zrL5%a-h|zaJWw@qp>W5z{B~QAPWtn!f*vqDF1eqmGMpCXDtP#L1|D&icU^*VhRgdV>3kUBhEny&+293-dQ#%pj?}b^+03qI!u$nEd`t<G;I?@~2qG6{lk6%S0*FxDl#Bdp8gqdR`_5w@f?<xB6IdA2l(;}D}OUy7^(|jfEisc;r4%6lW7wW_3aFqF7KC=o=sIN(Hmr#xyfU;kvdfe5BY@M>{m^IB*oH)UcsO(ZeB5#PQ>T^l2$}q8=IyzG9v20@r$G3rmhF?T=;Ii(rLwG$+s-J4cWFBE{LLRA(TWWZA77TiuW8x!}VV4N}x86P5{@qi7aJChVUd4GAaaDiS0?p*tsoDkB3V}Lr(#$+Jq*g)>W%!AH!<r_cuEE1qgX|CrV8#o~2FP}yDvfuibj*eI?9;Oyo)|-6avcG7@~9m#Z7Nd`MC}la>q8_z&9*4=kg=Sne!BU-PQXhjo|5F|F=|Vev9opP$2^@hu{n3PGjqO#v23L#wg>L`_VCKR#rBc4as!dS8^=9{terYLk5k5X-d4E{ch;x`KTk!QKGNukpK)ZM54dG}mt!v%NlnN}=uQ4PBmsZ6xf%85Io8U*JS0L+sG(b2t2Jw95c&b+Ri&#Mx53g9R^w2{qO=}$i-Zh(D<r8%IFp`QX7*G;gm$tLImzM=3h`QQZ=i>AtVvVSHTD>$8;hF!(&W+x;4o*P<Pn@DKSTb*5`>W>js11gk-jl<5nGVkIiPH?v2HU?8oci8YH@#}RIs$#xhwc!1AxU*&oD>j2k+q}%;-1de_+ZKZqPr@{`u0(kP%<f`?(1G=1wCv#S!mgwE#S8Fq(*1Ds>r!fdG$5wwF7s#nK*%JkAAys1XT;21ki-MPe{Yghi>QkdGBu*nx$A!V6zMQ%9)&pas0=QP3^fh;z=N=Mt!gPr~4Qk<mA&gQ8a@wZX1|#yO^<r*UC4uun)Y3AdgnXqODxK(b&W{)}!N_YMQ6NfPDF8M`RQKAe4CZ8gM3toWHy2MHVMvtx443U32D`@tJw2V>ZgC&-R$2oAp7;{Ivl%NQMj5U)+<<)?Wo8^HdcK_Rh~M7HyRf99u!nF*T@=iH}zkulISKJBeD&45mVDPS(Y;+<xK<$E*xP{%hW<u9xWD;a+<K_zH?XbF|%s2zYY0ZiNqzBXlhX5m=w%Yc!9Du;3n%Nc`DaFBl=PDjYOh#kEo@+jR;!N-3xeATFfTU!n7ENVZ!UxZRP?tx!dC>9=_$>Yrcug`5ocHuUF>?3!kQEaV4!d)St00m1g`7>Sw1<^O|M1Xa&6;1#x0hx`E<X1F!Y0T1C$n`n`T6AdQ%T4CBHS8{7J!6^ETiO-#dTs3-6a?3k`TQ%fPl*Qkp<OwFR)CCRR}asHGv|RVrJaY=nCcdr5_B(2f+|)WN*hr!6s9-d-{JFY^}5reN@9+Fmb8BlbXT5SWY(?1Zvf8V{**?ju!6pn4Zzw=9IO8Dm<4dzfV(ZP*OYY!XB={30ZE&@_x%b<E{gtR?Al62Y09~lo2X_EIS<b{_iZC|gXz~i_$2PNW`|fk5`vpPEY|JEUkF)W7^{M8KLkbfz*3w{d&>4=r(>{<ofhYMhxty&qU4ALgF)g7hp%|<8D9BMIO*NEvIj2hlRn6CMfQabWmh*D#8K8$Tub>_(1S7P3>~Z8kr{ydFDkMbV6pd>%j_NG#8lh8q3iX00|^qz$*7R7H>Rx##IrA^b)<MGj9Fn4gHejZFYMq;$!Z*C+f9ybOV+kGS6W7YqAj;VXqN#'
ML,RL,NSW,NH,ADV_LEN=2308,4151,2048,1024,264
MUW,MUH=773292,773492
BWC,BPR,EXG,GW,RBA,CT=431476506533,6546010504740684398134212,26094,23758091843277485,390500000,"77.200469245924"
NC,GG,CS18,TAU,OVHI=8922,2976,40000,"67.736238212045","67.700293052094"
PS="de3fc0636d7a3632170cddfc2a45d3948c03fbd808d27f1dc07d689e90cb4eb3"
WS="bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292"
HS="114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
OS="2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97"
AS="2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32,M64=(1<<32)-1,(1<<64)-1
HI,H4,HD,H9,HE,HA=1<<31,0x18,0x80000040,0x100040,0x01186a41,0x06020000
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32))for p in range(2,170)if all(p%d for d in range(2,p)))[:39]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:((e&f)^((~e&M32)&g))&M32
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f11d=lambda d:{0x40017cc1:600,0x3ffe8341:512,0x400184c1:345,0x400284c1:345,0x40027cc1:344,0x3ffd8341:256,0x3ffe7b41:256,0x3ffd7b41:256}.get(d&0x7fffffff,0)
f11w=lambda w,dw:f11d((s0((w+dw)&M32)-s0(w))&M32)
def rd(b,n,mu):
 i=0;o=[]
 for _ in range(n):
  q=0
  while(b[i>>3]>>(i&7))&1:q+=1;i+=1
  i+=1;r=0
  for j in range(14):r|=((b[i>>3]>>(i&7))&1)<<j;i+=1
  z=(q<<14)|r;o.append((mu+(z>>1 if not z&1 else-((z+1)>>1)))<<2)
 return o
def lcb(w,ai):
 n=len(w);sc=10**6;rhs=sc**n
 for u in w:rhs*=u
 lo,hi=0,CS18*600*sc
 while lo<hi:
  m=(lo+hi+1)//2
  if ai*(m**n)<=rhs:lo=m
  else:hi=m-1
 assert ai*(lo**n)<=rhs and ai*((lo+1)**n)>rhs
 return lo,D(lo)/D(sc)/D(600)
dchg=lambda sp,c,cd=1<<50:(cd,0)if sp>cd or c>cd-sp else(sp+c,1)
def vrf13(w):
 v=[x for q in w[:22]for x in(q>>32,q&M32)]
 d1=(H4+S1(v[26])-S1(v[25])+ch(v[26],v[24],v[22])-ch(v[25],v[23],v[21]))&M32
 dm=(mj(v[20],v[19],v[17])-mj(v[20],v[18],v[16]))&M32
 m0=(S0(v[20])+mj(v[20],v[18],v[16]))&M32;al4=(m0-(v[28]-v[27]))&M32
 z=S1(v[25])+ch(v[25],v[23],v[21])+K[18];el4=(v[27]-al4-z)&M32
 tl,tr=(el4+z)&M32,(el4+H4+S1(v[26])+ch(v[26],v[24],v[22])+K[18])&M32
 if not((s0((v[10]+v[31])&M32)-s0(v[10])+v[30])&M32==(s1((v[14]+v[29])&M32)-s1(v[14])+v[30])&M32==(s1((v[15]+HI)&M32)-s1(v[15])+v[31])&M32==0 and((S1(v[6]^HI)-S1(v[6]))&M32)==0x01efffc0 and not v[33]&~v[32]and(v[32],v[34],v[35])==(HE,HA,H9)and((v[17]-v[16])&M32)==v[1]and((v[22]-v[21])&M32)==v[0]and v[25]^v[26]==0x01084801 and v[18]^v[19]==HA and v[23]^v[24]==0x2200 and not(v[20]^v[18])&HA and(HD+d1)&M32==0 and(d1+dm)&M32==HI and(al4+tl)&M32==v[27]and(tl+m0)&M32==v[28]and(al4+HD+tr)&M32==v[27]and(tr+S0(v[20])+mj(v[20],v[19],v[17])-v[28])&M32==HI and(v[1]+v[0]+ch(v[33],v[26],v[24])-ch(v[33],v[25],v[23]))&M32==v[35]and v[36]&0x8000003f==3 and v[37:44]==[0x3ffe3c0f,0x70c05,0x28f,0x71005,0x26f,0x70bc5,HA]and not(w[22]|w[23])):return 0
 A,E={14:al4,15:v[16],16:v[18],17:v[20]},{14:el4,15:v[21],16:v[23],17:v[25]}
 for r in range(17,11,-1):t=(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3]))&M32;A[r-4]=(E[r]-t)&M32;E[r-4]=(t-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K[r]-v[r-2])&M32
 if[E[i]for i in(8,9,10,11)]!=v[6:10]:return 0
 for r in range(11,7,-1):A[r-4]=(E[r]-(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3])))&M32
 return[A[i]for i in(4,5,6,7)]==v[2:6]
def h5d(w64,o18,cd=1<<50):
 dw=w64[15]>>32;sp=1;gw=None
 for i in range(1,1<<23):
  sp+=1
  if sp>cd:return 0,0,0
  w0=(i*0x9e3779b9)&M32
  if not f11w(w0,dw):continue
  wp=(w0+dw)&M32;s0w=s0(w0);d0=(s0(wp)-s0w)&M32;dx=wp^w0;wf=(dw^(dx^dw))&0x7fffffff;sx=s0(dx);sf=fm=0
  for b in range(32):
   sp+=1
   if(sx>>b)&1:
    sh=(2<<b)&M32
    if not f11d((d0+sh if(s0w>>b)&1 else d0-sh)&M32):sf|=1<<b
  for b in range(32):
   sp+=1
   if not(wf>>b)&1 and not s0(1<<b)&sf:fm|=1<<b
  if bin(fm).count("1")>=12:
   sfm=fm;bs=w0&~fm
   for _ in range(32):
    sp+=1
    if bin(sfm).count("1")>12:sfm&=sfm-1
   sb=0;ok=1
   while 1:
    sp+=1
    if sp>cd or not f11w(bs|sb,dw):ok=0;break
    sb=(sb-sfm)&sfm
    if not sb:break
   if ok:gw=(i,sp,bs,fm,sfm);break
 if gw!=(902,5095,0x17146080,0xe8eb9157,0xe8eb9000):return 0,0,0
 v=[x for q in w64[:22]for x in(q>>32,q&M32)]
 A5,a5,A6,a6,A7=v[16:21];E5,e5,E6,e6,E7,e7=v[21:27];W7=v[15]
 dq=(-HD)&M32;d2=(HI-dq)&M32;ds0=(S1(e7)-S1(E7))&M32;dcq=(dq-H4-ds0)&M32
 d1t=(s1(W7^HI)-s1(W7))&M32;d0t=(s0(W7^HI)-s0(W7))&M32
 s2=1;st={(0,0,0,0,0):[0]}
 for b in range(32):
  nx={};dd=(0xfef7c801>>b)&1;xx=(0x01084801>>b)&1;el0=(E7>>b)&1;a0=(A7>>b)&1
  l6,r6,l5,r5=(E6>>b)&1,(e6>>b)&1,(E5>>b)&1,(e5>>b)&1
  L6,R6,L5,R5=(A6>>b)&1,(a6>>b)&1,(A5>>b)&1,(a5>>b)&1
  tc,tm=(dcq>>b)&1,(d2>>b)&1
  for(ce,cr,ca,bc,bm),ps in st.items():
   if(cr^dd)!=xx:continue
   for db in(0,1):
    s2+=1
    if s2>cd:return 0,0,0
    se=el0+db+ce;eb=se&1;sr=eb+dd+cr;rb=sr&1;sa=a0+db+ca;ab=sa&1
    if b==31 and ab!=1:continue
    fc=(r6 if rb else r5)-(l6 if eb else l5)-bc
    if(fc&1)!=tc:continue
    fm=((ab&R6)^(ab&R5)^(R6&R5))-((ab&L6)^(ab&L5)^(L6&L5))-bm
    if(fm&1)!=tm:continue
    ls=nx.setdefault((se>>1,sr>>1,sa>>1,int(fc<0),int(fm<0)),[]);bv=db<<b
    for p in ps:ls.append(p|bv)
  st=nx
 sd=[d for ps in st.values()for d in ps if((S1((e7+d)&M32)-S1((E7+d)&M32))&M32)==ds0 and((s1(((W7+d)&M32)^HI)-s1((W7+d)&M32))&M32)==d1t and((s0(((W7+d)&M32)^HI)-s0((W7+d)&M32))&M32)==d0t]
 ss=set(sd);pa={d for d in sd if((d-0x200000)&M32)in ss and((d+0x200000)&M32)not in ss}
 oc=sorted(x for x in pa if all(((x+u)&M32)in pa for u in(0x80,0x8000400,0x8000480)))
 ok=(len(sd)==144 and len(pa)==72 and tuple(oc)==tuple(sorted(o18))and(1653*(cd+1)+13208,419*(cd+1)+3340,972*(cd+1)+7752+129*(1<<18),419*(cd+1)+3340+129*(1<<13)+256)==(1861112546010872333,471752060967063215,1094374709484855828,471752060968120239)and BPR==6092073026293264386639777+281575354796867+453937478165844656697568)
 return int(ok),sp,len(oc)
def t0():
 dc=Z.decompress(B.b85decode(DB),format=Z.FORMAT_RAW,filters=F)
 mb=J.loads(dc[:ML]);adv=dc[ML:];rbuf=B.b85decode(RB)
 w600=rd(rbuf[:RL],NSW,MUW);wh=rd(rbuf[RL:],NH,MUH)
 rb=b"".join(S.pack("<I",x)for x in w600);hrb=b"".join(S.pack("<I",x)for x in wh)
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(H.sha256(J.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+NC*GG+64*67133+RBA
 wo=int(H.sha256(rb).hexdigest()==WS);ho=int(H.sha256(hrb).hexdigest()==HS)
 wm=sum(w600)/(600.*NSW);sd=math.sqrt(sum((v/600.-wm)**2 for v in w600)/(NSW-1))
 lo_m,mu=lcb(w600,1600);_,mu256=lcb(w600,25600);_,mu65k=lcb(w600,6553600)
 hm=sum(wh)/(600.*NH);hsd=math.sqrt(sum((v/600.-hm)**2 for v in wh)/(NH-1))
 wz=(hm-wm)/math.sqrt(sd*sd/NSW+hsd*hsd/NH);_,muh=lcb(wh,1600)
 core,o18b=adv[:192],adv[192:];w64=S.unpack("<24Q",core);o18=S.unpack("<18I",o18b)
 p144=1
 for i in range(18):
  for j in range(i+1,18):
   u=(o18[j]-o18[i]+0x8200480)&M32
   if not u&~0x18600d80 and((u>>7)&3)<3 and((u>>10)&3)<3 and((u>>21)&3)<3 and((u>>10)&3)==((u>>27)&3):p144=0
 wb=list(w64);wb[10]^=1;cd=1<<50;vg=vrf13(w64);vn=not vrf13(wb);fc=dchg(cd-2,2)==(cd,1)and dchg(cd,1)==(cd,0)and dchg(cd-5,10)==(cd,0)
 h5ok,w11sp,noct=h5d(w64,o18)
 ao=int(vg and vn and fc and h5ok and H.sha256(o18b).hexdigest()==OS and H.sha256(adv).hexdigest()==AS and p144 and((w64[11]>>32)-(w64[10]&M32))&M32==w64[0]>>32 and((w64[8]&M32)-(w64[8]>>32))&M32==w64[0]&M32)
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 ook=int(D(CS18*(CS18-1)//2)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)<ov)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t256=sc(mu256);_,t65k=sc(mu65k)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,h5ok,w11sp,noct,ook,g1,GW,str(t1),CT,lo_m,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144 and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"disc_w11_sp":w11sp,"disc_s17_octets":noct,"adds_statistical_power":0,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in(1,2,3):r=int(a[i]<b[i])if a[i]!=b[i]else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return[(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=H.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little")for i in range(20)]
 a,b=v[:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i)for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4)for j in(0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8)for j in(0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2);assert c39(IV,blk)!=list(IV)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib)and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8]if c else v[9])for c in(0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
if __name__=="__main__":
 req=J.loads(sys.stdin.read())
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(it["trial"])==0 else tn(it["seed"])}for it in req["trials"]]},separators=(",",":"),sort_keys=True))
