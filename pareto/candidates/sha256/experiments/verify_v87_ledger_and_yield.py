from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,lzma,math,struct,sys
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,3200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"select":24,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"unsigned_compare":61,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;16sA@Ld2c;J{clv;*L<S&T%%5+$8$QY;C7ROb>A4Qs7>(7!-?-I>cDw4FTK>rmq>2ACJ11wy7m#O9nT;w61Ir-~};!?l@`gfr+Yy37Ufp8H%N!SRl6YPlHh@$I>TvJ7_gVRZf#uAKgvIOCvCs`~N!l#Wp`H}#Plf!w$85j7EL*z&Wis+8OqpJErDV<uu+nt?(NzmPiib7W(2)oe#+&RMi>6K3fLC0$nVcugTlaijNFDo(G<<W9h;1&)^A@JEiUkyJy(9_XyV9-w;-vIXB*4==CKMp#R6YJ(O4a`??T84FYWkI~HxJJGj2P>oerAMoIFLBXLkTXKmFa)7uGWhP_&$+)z#0y{9O5w-c~$+nn>cF>wC00%SiVVyqE8p)`1Pfm-{{_>oJ*GCbgy_#gR>ZZ9-##)2cexTky9}y9k61QJjS+t>tqmMqYQFBd@<)F)3$>3HFpn`H`EVP4)%;1UfJ`==RE|mDA@+tqcTHw(V&c*|KccU6iU^AQtY8TuGKxZZM-~p^ea>-cH&kDVJ7Rrq$N|rrwG3AWpxd#74UD-hT&_{}-8aY#QjO9$(qWUZl$(}$jxwz)h$Ye`k?vR6N3;4}@z9}+Q+pcMK?@jN7i9M$+-c~CAf$KjnwKKM|-H%iN@(9i)VGr6VR_)(2&nhDukg5Be;(EhHL^{)Xi+^ENsu;pSX3l7VU)O&&Y;?uENsuo5JP5+zVC`}7g4H^n6~Mvk(M92Y10k;Gjs)5aTf>5`?<kznh5=VJUy<2H8Ai%YAVVun^ZLMRPuE{2q6jw~zzZTWABs@Qx&HqTomgJw6ORZIX!%H}GPI~sYuuT=v%4W+RrBiXk`6Fo*m&0w^X4ww5-0P$Hadp5VBq90;g4mmZ&t#M1>iy?A^&uThM=S#y$3qT*19l~$~ai7Nj8nn0OG>tYSz4EaCn~@I)cAHmhGDe!KeGwN!7iz?fql|7kFU0b#XR|s!F@`HYh2X3b)gg9gRie91-4&gYxLTALD|yTDON&If(PwvPLegHO65-PCHwM15o?OyoYZ?cYN7cF$M@6)$|K?WFntl^zl9Kw8h|7M7b$)hKNCr+X60PdmK1i>C&o~AWR0L5uREq<kWS`W~jeQ08}^$CYGTj;lGeBqw7DJ*?WU5aX|(>S@Qhu!!AqwT`TXZy063KR_fBN2Jsa&U^Z)Z5MRsv%03wgg3EVwi(V8+GV54+N5@eAzMQ{fo+2I(?0QJ1)ysafa{T(wD{b8l)J2?(dLd(-t`$GpUNo2;Lgc(7*8vpKyQf%wNWvLOYd8P^$*IoZ&8Uqx00E2$?H&LCAYA&WvBYQl0ssI200dcD"
FM=[[2,768,256,16],[20,0,1,213022],[20,0,1,213022],[8,0,1,806022],[52,0,1,109522],[8,320,0,8],[8,96,0,64]]
PE={"1:select":3,"32:ctz":1,"32:equal":2476941,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":2166457477,"1:or":2407318851,"1:xor":5432173583,"8:add":3538944,"8:equal":294928,"8:unsigned_compare":98304,"16:add":3646608,"16:unsigned_compare":98688,"32:add":35135009,"32:and":103951036,"32:or":36579320,"32:subtract":20151212,"32:unsigned_compare":617203,"32:xor":355579432,"16:equal":184209,"16:subtract":184209,"8:select":12288,"32:select":6144,"8:and":146522706,"8:xor":443111904,"16:and":228489500,"16:or":289626008,"16:xor":798730500,"32:not_equal":12800,"8:subtract":4272274,"64:and":19007688,"64:or":2656920,"64:xor":44474408,"8:or":4530008,"8:not_equal":1520000}
BC,B_PRE_ROWS=77737700300,233489716147583165325687552
PT=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-82.9")
LAM=-Decimal("0.61").ln()
GW=3694058776064705948
CT="82.008769194395"
WB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6MKzW?cX!tUMqCAO4+U^a5v3$KPfri=$=|NZ#BH;^J)v42tj$214md`c2;5%#-e`KRcv?k8baZRQ28<O#u!qw?l(6DH9}=tswn;;<mzp9P<FgD!1cA`((YOnVUa8d|a^cTFUVXwLgynft(lh*>PX770*{XHHF%A5>CIXYdcwCU07nggdD?3&@UD5@pH}R^MlQ({%9i5fQgGs9*FBQS`*FYwiK0&dIx5hi2B@^?5^=<*;A^Pq?e2CQK=KCps`UKb(WH%F2s#K@durY$?wkj*N>kE(Cr|fzwFd3+?I$Ac*7e0hVAvXC`F{;CDk?D%h2uv5wwRx^cpVr^eJ`9QTpNiFDNm-X<mxvp&{5Y30-{sYstgzGimkke3tR1XGn4TgOH}FNG@A)+lZJ<#q~|lXT>tYXY|reD1WM=b<XOnETu4qpggF@Yzn2x(x^)_8Skx8>?gj#^JwXp%B20xPQTnyd!6*fX>Z#Yzcc!+c|Z_wAKq;IrjhXc@0DXi9kCIPKSVjI%d&k*Tcy~KOW_01B&3PGF!9CFd`77$dSPPrGerN^;<bProA>YbmYZ+E?=Zh29>gT+ar^Qy?!ye0(y}Gy(3}A>8N3DQdF;m?sQ8l2KZn`W-2K~hD+U9g1)BR34w@vFHrgk{E{??2rf^WkieLBe3?m$CEa2yn7~Oiw?m+^XEkaK#oA&kx_kJ$-_4w+Fu?@P{{Dft)4OZu$wzn2Rv<iZq@9(=(1@s4pKmo`8w)yLVXxf&OfAAUC(Yv9smNMLP55cjl4CEy_ABHAk89}+`Fpu?7_V_?Octn~z<rHP2TeYGW{qEimMWm{`bhCdIw#0}>`wbH(@|A-B`6C*lnpA?2BmRyu&tyX<ht0a_81^qqn!+|ytPXMfRR!?prCQvt{ravG006i;bJypCsL)2siqtd`(f*g_DzJz^&wRItaO~@E9;x2e2B#f#qmF4bAgJ<Jt5S;jp?DclWksRBmd1`eWzKRLxMNbzhQ;SvyTnc4Za|ti(=@YbucHw?6plp~)`A4u2Fzx%*S#T{Ii}4(bhC6xvJMn>CX;4P<{0$P1EKq;v|0N(g_8`*E|^-tFC&N_*Hdo@KF89=+b=OV29L;A6B#O2FdIZQ?w11_bGlMJF;?L(8l-0&#)eYjt1^$nv2IMwJ4KLM7e51xA!6A(5a*Z<eKLDMbTGBl)~*p4NQ;58OF8<KAPGCmbv>}h&+JENW;wn07u9*;;tQZUT2n;OwRskWqU0jv3y~ocCC}x3-OmXz6C%bmP%)!AJz{mUU;L<xBw}{nEMZI1mifl1zn;dMj|NG{9JE?Ndjez7hYMo*N%S3Ahzhc8_f#pe!$s%i&rfcb=MYVq*Ek6q1s(PAH#4Jw8Vr09cB+gI7MZ$UZM9Hy`reS_hdxEfLcc?hhjrtfxI1zGii<1`GkPN^WHFZd7*J2`K*y=_@SB+vNbM>+JuiD-sfwlc5hnhAhOL!W<=N}BSQ*%yL*K_~ya(}llt{ws%4p-*ixj6r^wL=2;-3t&0yQAQkr=gT-1LY$&50DnOlG%(_T}kQwYhlIPZ5u6&TYA5oFE{i-5e7$wX9+2gsz-lz5<#U%LH?tE*~^e*7J75@<QjkT`pU+5BZ8T4LooqAt|a+#N{UmAQ)dN9()z?jcU9A{f>*HZ>0%{a4G%Sz_xc5^+wszc*J`htL6S%P-N&Yj}k}&MYE2J;5HL*E_Io9aLgM&MidHuw9L}nnM{|4>xe*<=XxYOtkE7wOChy9Dsh~Ni0e9HP|*%kvZ{aty|fxfQxV!N)Ne?J(4kA@f;WJEgFh-UXhllbqo^|{H3{d|tO?ecg@Wg)jXX_;(1O(vVpVA>X%}NGE2*#WnSf$tN#@mkZ^ZCpQ-CR6!VgLRpmf>6IB8bJejB_Zk*w7#W8;01jji|&tA5c1<qIc~!<^zsDf3wrI-x$eVJ|xHd@)*(%N*Cks-+#WJu+r?loo85w0du(&=#Q|x)JEHD+FsK0@Jk5b0|I2gaztCIn+bWsM+p(Y~|(1dP^z@&?R%BvFNcBt;_Dr<~we4JZ{WhivojJ9Isuj*bj#Tl)6%Lf^z2s!F{Gn!y_xGGyZ9PtLbnZM|xttDZhPGB}1zVZ-MQH@LlxN9$MyRMx3Ch;;L!<2g`7#OJT9)g9i>rdv^<ikI>=}tYlKp!r{Q%jpyRcimADnEV3uyQ(Gcrdd3~<`(62HW#k*VIho#lf7WlNqU|~B%&EVk!Oe`U=}+&$lwrDKF?)jPI`^&P0*SL*u&NS>Xy&JEJ_8CBe%_=QGeV|IN~f0H{sv3#t<vUixnHVVZ^L6?W?k-{FzfJeGbw*L(z&~x`1*k1lE!_q`U>N@81jlQPj-_D#RCX26~uV%o-5^YsvE)!ffMCcefiR?f<o4)8}5_rS6I{N+h*zLrX^XQZJ7qQbjrJ|E#z-+YjTsYfS_!zK~A`ufVfxx0tn1v4~LGMqm6n>Sgx_Hr!Il&M!zYR$Rgej^pp|But^4VP8Ay1SW7&{_|i~TMTiMDB6fHJrqP+0qR678=-)uosA!fnu9az4HT-$?QO9I@G9DN@?Kn>4X)3s_Hpnl%mRqdr1HQ9$oy;Hlp1}L{dYIwIL|qByquNnwjOApXi_`3hSl7-meeth%iojl)aXsIB8Pzst1a^#suy4?J<HCu+s82Alx{Izq4PI=8F2eYt3T9;&0z!bZN<e%MiNNqicZ*%dB9O}o@pJ;oag8(4s3dCsKNc6!Xuumt{fx`GiIX%$WJ{B36yqgatK`Ww3`dL=`nwt|$g{s?0Ti<GnqM%}9{(X8R~OzR<gRNVlGYMW&Oialsd=lM1oe(#KQU+!qeR990FQUg_BrgToIrK0y;;zg3Wr=b-ZZ2qhf+f?Q-6<J5mu2hw0@|;`))&1!_JTuU*eH}?a8@+2}Qhea;^ArXee?Ml=Cq{C|O^5aJFP4K4T={5nN3D5|+afiw=ke`38fh??uQ}cA&N04J^5Wn*4$3O|;7P4Xac=+_agOloJcoNp;B`p~cI7s&onUm+|bR3AVs!n77EoFvnn52~Jm~z2ZGOYXud<Kmp}Q3a$PHVO$x()_ay%X`;X1VU^b8`|kLx=Fi!yx_cN(S3?51(Ub!ZSCzs6Bm)|Bs8sl+UBK-Pqf8Mbm<B5grBtwEo>+!o&1b85(1z{y)un98*W)W$pRU`koaYk94{u-y!PrrZD9Gr^moT`B#AQo{qpx&!5EUBT<z=i5+vd8HJe!-0R-1*khEd14y>Gb{B?Q)@j$WI|3^o4d2mwV$3!f`}3QXXpzv+lLQXQ3<eA<p%hIU5AF;omlhwz~mnL#H}Uza)N^>Z7rAl#3G0XR{A4vK3ptFr<5KNkFVoe>^neQ^Ynn+0$srU~k!;m~=MM0Au?Wzj5$LEgG7`c13)B9l_WG8bcM<fsTJ&kOT^_B3<iR^Xa0wAnmGJ3hEW!st#L(5SH*eH%P9X(HBRQgJRoU`_%6H@D>Ie0^!1WB>C;y)ahk-o${{=U~M1jW?Dt?YzUYA0Ct`nn}j*ef%7+`M^`f(~bEB1#H!l%lhcGtqr6Rj}N=Q&`;I(9-n`m!1{xWRw^|tnfZgg?j~CX)|I><fuc8>??*oO<5<amqaYV`kUjhhG1JtO-cw3rvMh#;GgDMtBJOZL+ep-WCwKIh`)fcVNc-)kTOw{cU-mP;wlC!$4e~@H*P9d_A>6l09_(bZ<uwm;TIK8#)=MHYR9Z3^IpEvkB8T+*QgbB$_Czy$p^x*>5qNZjGfFM4K$>0{#^@4QyPCNsvz&K&IS)Q>oPYKt_hp-cE~geM8;oITy3woPn7pg||9D$zVJ1IU7&!eQDQOrH6Sc`(B`SrMF*S&}%S(3HI-uzSE3S`+RE#WZTU10brhS&b4a$`|C;1F>^$7JsOc`M7xA0WOaSl<0VKtII4RP2zJiL&WEpB_wG5}j?vNR{CPxJTZdR^yrO?JrGC#xes<ML%bN#VGw3K|j>`h;Zsbofym^%ue=45eq5!jr}^gx&}N8aDzJVWP;Q0n0ElHKvC|iD|ibBZ}K#wn`L~FE;d$P=vxzPp-5f;IcqG{PuUR;Dw)$vw6p}dAsHOPQ+=RHk$6O{YS2=o<oU=nP)RoRYMV;K4KvsGbWF`wnEI<S*3^y`Lbi$TG>?N<=OCoL4OH7^F;jzPe_WkER6N;J(*JQKx_fSkovR-SNEEKr}c-C?(TulBWr+z^YczK$(L1!0PzSj<hZ*RrTIY;%ivS0oTItMX-a(G25J(KiO>8ps!I10=mqtun%q<k3_lFIR}ooMJcgd|*qqC-mI9_`26a;&IQbZAR8wd`Lo8dc1Kn}$a!wFb2<*sC)Fqfj?+B!5lOg{RZF%2}CrE|b2K7*@TVTX1+{EllJW9G5A-Y}tS`0*|afFz88Z%F80b!6f*4uiO!XqbAVe_+AMcec@*dCT5LCM2nD5q{+JGZ>LNP!%s6^~V`zk>Y6420uhqSB{}n%ml@r6W17(N3~kAmoE}AKst?(I^Aj|0bOTmO$jZ+}OFNh2Wt%IsRrh$SZpQY#1c7ln>$MR3W5R5@MAX?k&`~puT=}pw=1j?@jveqbBj61iyuyJqSl#!K+C55wv`e&wm}YutRovBwm`UJ~of@rG`kjozU*TKxk85_9(Z8jWVJFTt=L@;Tc&9D`zg&pDAt*NZGX}V%`1Nzj1TS?$Dzd-=EdAKX)`FRM&w9DQKk`A_?d4J#RHicwSR*&`={CtSUUq_Y8zsOob~#W!ZY_CDnI|ijiE-qykA6(AF!iIyU9N!E=6C0uPE^(~)AAJifz`Oh5L6DP1<|>HRKQVLmf924^``O~cy;oko6W2XMIee4VYm71K{>#cP6UH^tD)z6iR>F<_US*t&h&KeW{IFZqiPX`~UEZkEu+^Qtm^RD<vH8ndwc%)v+H5h77MeqBlmsOzJ&9|3wVT&(J*mk-d3=ul}-T5N~;RV=97U#OjDS6hn|NlFg8_uhE9)@$&}`R>gcG>-e{ne^qrFxyifZJkhgs6**#dSUXkW`95GxlA!2LI<<QP@*cqa{GV?<Y~|~n{UoQn0x8Yrgf0;QJDPXC62R?Jg9a0K0f!iwSv^N6UTMCm{giApV^WxCoQF=-Jt%R1kV_%dyax1Ive(C)}<bB>Rpk_K|b^?VhB~S7DyZspmc^!(D?5^AHUfO#2ih6bVPBPlQ3zHjo5fBfV<k&yG_oMEms=RV0;~BrE>jZPB)uQF%<mP0-kdu;7;Ao9Fzv)0N0y`LHmpVwYenXxT~-vWF_fS(=f?KG`rj1%zfJfS^4W9IWVf$h|YOCLO4oPxr@8_ic*WtuJu^-8o!oYI^h+NMyjGx!GEfNLb0omTrB{b$g-`c9ar||_|bIk&BsNe;(O=kHi5h@#(cjjyw`Z$hal3&yGc23_67u7I9E+NrLSFye>8CqvPb*I-R~}v@b#W2hWf=S4|Ft}sLQC+K${1zUw*ZPpE>Cb?jt>KC%iU$GFNkuO3kPhYEI)2MTf8r)9uIR<j~+lQqU3euKL;O6T?qv4&pdnyP)NW09aTg$_3aTZo#3`;scm3RG4bT1mI74sq-?rV66OQyvMDEKKDtM>b|Evn)KEa;vcqs(oot*%T8arQbJ1TFkK*hLRgzu`mOmehlpqggMx@Z(MaF6Y8f`ZH1FCQqLJ}<V{k&zhY%;&OOhE53%cF|VX5<b1P>X1p4=P(7n|wgbkV<tM4;=;LGmNLec`uops!xB2uwa6=^xGCgYy$NBPPESFLIEg1J&6VV9WUP)J8PdN$^Ev-|2dCCnoHtW~R7kHKKFranDdFU5>Y0EXQS5(6K<a2UYC9=U}iQV@5F-@SA*9-3VYcz6cC+Pp(9)>ye2DxH73F{ROj<!IFT#zNE{%|LK?vj1OstYZj9K=j1ormcm3t@wiS`4xs0CB9TQ(PqOq*7!U22lX#C;XYz%1Vmiq3A6>_V0;48*)A384ejzOLxLW^2*?4TqHWw3Aijv*Tg3js81Yw6Kk^LErEk%si8&!O)7-D{zLCh&gv2tQ(E}DM7@dm#F(7Q+qmubXCF^>&U9QC<5h@(71WTIBY<9{(fo2WfqXx7iTlQ;K$!88J%)G@`cjeY<LS62Y#1p6C5R89NxYb0$bb+qCo6O?qmsuY&-ip3>VQqjBS%QfZqMV%hOl-dck_@cPKLrIHpER#L>JQFXG*S?Kj`12m{?XhnZl~;zejP{eLg{?pT#6`=ceoR<78ad~x!q@4GR+($G*WBjti}q7hhQ(sQ7K04XGZfzt&9~NYIw&&LQ_)K&40^HzM*o63wclk_97hclmsz6<#qtGrsQ{+fEe@<E>k#jRtvd*0@W`{{!zrMav=+C~3SeC;HMS8V$hJ7qjlJLQn@ve$ufKV155$4_Ain!%qF)KnuHRe0u*rj2$-l8xiWj%~b5fqTW{ZR_g3YNFU!3^>6QYh7Tp`K4!6G8n%44>^UI>0U!6`8bdM7zr4mB50tm1l<6g1Z`-C8zjgLjsalBgbXZE`vsNXL=Xro<2si9G|dPa_rNVh>}+*<jO97RR}YV_dADv3>S_6fYnouL+{BiBV&SRFk--z^S{_5W`f3j8Wnz4hcAZ=s*}<lS*zet8z-ppteBJXUE7G1|xV?ya<7>zYMeN`RF{Ut!fJz4gi5Jf2{)+{?`d>2#3bzIqpI7W^N;B+!9kT=hqQ%veS3>Gb2sEW!mGSK42!pyi7nq1}dv}x7;HB_K8{=;(d1{v|1Q{!4o&fBY7a{M;KVRM`*CSdQo}u0plc9L)Q+nP{H1`I~DjRpk94v+*D(1DO8lf`5hZdqc{0ikBD>UlBV`PO2IDkYZm>aq?N(c26rXi<R&s-ZcPk#I#~Hlb7nnyJ_fN2!V~CNeCV3%n}E9+ynsjHg$Ok0KtLy=JvvEJbiBz8aR_N>idl`?-PwCfGrj8G79}k{`bd`@+i1Npg{TZ4w%8B=M$O>uvQ#id2I!4cgl8t~!MnC&dym=;6m8Ue3Gb~O`U^Jbb?#+5zcEYKLkpbeZlWrfFQHVVH|`O@__DCRz2J#Hj}XUTty}=}0J()ZPu(l(n?po_RS_P8x>Wy!2=V&_fu#w_qXFe1Bk~t+CjfO9GO~Ywb`bTd3DiNRHx7ZvWe-Z2G7_7%E3T(#UoI{|yQPQY(H4oV8E@SqDV^`;SMk+FXzP?&TwRZ^gW<Gwm3hij-GlXH`8@hhv(#ZT&GffA%}377+i9+u!|`eNuZa1oK6`8!%vzZC^z1fd$X84Y<kBAOfs`(=S1j?VdHIO{#GmCFUvqHi-G}*foqZy96%3D{zWbxh0qkFDMCo=rByHB|XPmJcV~N&Mi>(9A6aO;r?4{13=nmojzD?mA@QHRb24_YCh1Q^Q(>;4MNiEXqu`B(~4JON|BasPd$O=_Y4B(H+_9)r~a;J)oYb@q_%JLV%&M3#Qy^5o~;lb=zaPVs@sp;*vEna_|1z<rF`34&85TgMDKg7NO8fEm+mcI2=;a8*_lx1|3%UUCc*(|1IfN;$<^I;)>r^COD>=6=t`E@DutA-!xb~5`V*D)0A^p6RI`M_~)Ww1!cekJ9`B(^~=f#}1t2)RsP>FFB<DEXY03+fbfSB7z>RxdU(Iwv}+oGx@x*{~6q{uinN*~!AT_G^g+g_O4tRDL4mS#cTE(R9-HSXQ08hc~FmMbOL^*UZcTD~Jy@ZCce*5}rQ4u&sdrUrUO6M+6k?EoYwC?*uN~VN9MRe(CD+n;O)*`FkbFgi_%LhU}`wF9@BQ962w!^EmI!s>`-1=d#$Rtoa|zZ_QR6Ws(B5Ccb~qesfY@p@Dj{^U~{c%PQbCE|Rj0#&}CRp2m53)(ae3VuAV|Bq|48@6-}Y6&|LAg5{0NHMINJAxTZJAU~{qX#e1gNJX_6+XY|iZl$_=ZNM@S0GCiFNu1j&TLomQJ#hOd@&F_aQ{`p1B2N`N5>7H!*k;<uhfpcM@Ms`GOiXu3JNkZ#GR8%Ii(4)Qq-%F^u4mK3qSe`1ak#@WZyHH0=StcN#WtP(vYm6|8#o{D&`*&qOcjw+Y`&(U>PMUPN6h%uzYCe}#;M(JA@0V{v>zm>=<gEsM{>6aMy`sUW*uUjm|Ww&9-#}a*5Pa_-T|SRC)mz1GEJc$H||-e=VvjFWU`Ql3EC{vvUd>N)5iTQ;nLmk<hqZOSM1s}(#Ouf$BzhjZ9Eul`|D&9vNXTG<Rmq9ZcQw*mLC`Im(eFk8~31)qOCiyAfOZta(CTrhGJEEkUaCeiy&SzSxC1UNpe+C$Su&zvF9zXfvS~w+*$_+>bVN(gici~WkN}64xeuj#}o~^*ur^<ut{ghqB4=FhsCx~IS|gTBud5FJFwj2O{V`PmFoGWkomO)>yc^Qk<QK@P2Jv#%w7qI!;<w30^!dkS&Qg$n(MSrgz?|iSZ;#9X;!^jzFhMG|Mu#K^MV!A&tdyq#P1;B$PgB-vJQeTZ?T@f$OeRDfsne$MhR6tCRVhWhpGVaps{--pO8Rtw0!K+m+tf=R>m)StQ0DaFmwl@oEy9J4>{sO^kr|JI6`O%F3J5#gOPXLQEjdx<2NS{ykv(2#%GE^{8`)7a3GWJUh}=ZkOjKkNlF4)WM&bGKW&<(TEpn4WEY@KK+^Ut>~-$fo()qcHsh}pXnTd6dZ?CpDk8H05KC4WNu=yu=>?tZE8p{jocbzN>IW^ky}Z~s{UQAQ2Ro88fKg*no>LA+A)0tbN3>Q^pzCJB^+ap;^Wg0TQ>j{MYbdFV>TQvfEoAff`cO&|WAD?NfqKb1E7VMn^!Zs~lCJNU#m>2Lw8O>;;k)VxT|kro`8F&<tImG_llR<{VRc(~2aA!mP88=4X3>1|JdQDX(oZX>wTN{K*V4COr&r-##8GGQ;4>AM_O$~OK53oJuVLV~aIxhm$*@z_%wN<RcqhE3Q3~HZLNiNbt<{UW0Nx<OwA2#jTyNkn{oxp>{stW_@y7WCA~+Y|5^gQHqmj^0I+O9eiVgzi$3%tSKiZ|zaIwz_e2n1;;p7h`)hJa!xlATyJF8dR;PQZ2`VG3)GkIIsUWT5DX1w5okOx1LN0Pz9LoT`AZepX~Yi_`1E2NN5ZYR9!vc$5tl4L10yIX%&lK}S8&qXRe<vH^MA+i^!Youn1jm}70$N5Ovq*KrDmmXA%_R|j_mwnMJh%JTk_g>_z(W!`H;29DW&ahLb#V^>CyV0Q&;-8*z2tqgz5n7f`vxj$nT!I04*6r+FD5RKr>`Tv7*<ySGQ}2R|fLJ~!BVW`3JjFi|-EZ@@@9LR*mBe;6pp~}QJ6B8ZrLx2;@MNcTRMOxT&fRw>7gUB+Cz+?DQcR!79|{b;UiR_s8W50uD?D(Tbqvy#?E$Xc7?~tzJ#n2Y{wfN29siV6(mPodk*%8udrZ}Ni|{iJzQdYza+mwC+`mil4&dgyHN^|AS>HiO)Nt%S)3H}pwQx0^gs}w6Qd=u<Qs>*i_Xu11NrqEwz-JOfUG!KXX|KIftz#lF0X^R+>xT-@MwJYkZ}9l%-g<2U%|W0;k@zo=47N_3Und%D$)hX;(}XOGC@*wbgJ7J!rhHJ?zl|sQJi0r#EKV(sc>8pjQ8xoG^xL~dv;#1lwULO2E~*HcZFO*oN%O8!3GWANqW}N^^CG}i75Dg{00DwKfPeu2V|1%ivBYQl0ssI200dcD"
WS="231cb1b3784b27ba3bd8b78329a6f0ebf4604ff140c190258f7d1a906d6ee4dc"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
AS="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def cp99(k,n):
 g=math.lgamma;a=0.01/8
 def tl(p,u):
  j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(p)+(n-k)*math.log(1-p));s=0.0
  while 0<=j<=n and (t>1e-17*s or j==k):s+=t;t*=(n-j)/(j+1)*p/(1-p) if u else j/(n-j+1)*(1-p)/p;j+=1 if u else -1
  return s
 x,y=1e-12,k/n
 for _ in range(60):
  m=(x+y)/2
  if tl(m,1)<a:x=m
  else:y=m
 lo=(x+y)/2;x,y=k/n,1-1e-12
 for _ in range(60):
  m=(x+y)/2
  if tl(m,0)>a:x=m
  else:y=m
 return lo,(x+y)/2
def h3chk():
 r=[];ok=1
 for A,T,L0,H0 in (([3577, 2794, 645, 600],[424, 337, 64, 72],[756781, 493540, 613731],[1365419, 1359150, 1606201]),([8438, 4683, 686, 653],[1030, 560, 68, 80],[793377, 508820, 651788],[1206445, 1238938, 1486719])):
  I=[cp99(t,a) for a,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def trial0():
 sm=json.loads(lzma.decompress(base64.b85decode(SB)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PE and [64,9,4] in sm[58][3])
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=5*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 raw_w=lzma.decompress(base64.b85decode(WB))
 w75=struct.unpack("<4096I",raw_w)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 mu=floor6(lcb_m16);ptail=Decimal(2)**PT
 pw=mu*ptail-P_OV
 g1=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
 assert Decimal(g1)*pw>=LAM
 b=g1*bwin+EXIT_G+B_PRE_ROWS
 t1=ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==AS)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==WS and len(w75)==4096 and max(xs)<=Decimal(B_CAP))
 ok=int(pk_ok==1 and bwin==BC and g1==GW and str(t1)==CT and adv_ok==1 and w75_ok==1 and H3[0]==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==BC),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def trial_n(seed): return {"null_trial":1}
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
