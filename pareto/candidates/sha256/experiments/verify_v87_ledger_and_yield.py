from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,lzma,math,struct,sys
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,3200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"select":24,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"unsigned_compare":61,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;17BO>s<gX;J{clv;*L<S&T%%5+$8$QY;2I0cs<4|G!TF6HX8+W8Y!D+Z9a^zcl?S?u7ioFV^cu9KNfMn(FW{=@AeNj980f#RF1rpS@-WqRP(i4!`0SFMb*h-rE3Wf$@YiGD^mgaCRx9-EF1U6B0ZM8!<pVoBvn>e8LKYn)(iYB>=>1lbl%<KqBpN;oNLQ_}c{F;1(qW%%b}zNjvHazv42#&DsvqYSbQ>bA(U-yGOz&Cfz<+;afXyH-=wjP|KqjpIJ=k!<GfzfwXh(R(9zpIciWlM=sx7mNu%NTf8|NTiWDYFa++xNZTxyrs_IE3F_84Y?YEZ1ambpkO}tkUKL1qdr9I(>rm$a27@n}<zN=d92ATwxq1q!TDP3$oHE8lEVEY@x+Yi0kSvB!V3mX%7P}IPG(FolHGXAF{G1%=y9QL@*Aor_=!`5-s?Sn;1f{5NvyOQNY*i}39A%q+T7Q>Q_iNY$hePq6nk(oUru5EI;V_j3`WD*wGs<=|<5PyqBS;7!jT|&#F!od0f*<mqM1yxZaa=)|%z##)fUA@6_PQYs1Cj8c<H+}ruy_D&(HYk&pUi0mUNJtsMNE<20HB7{Ry$_Zhm^>rUS)qx@a9%z`;Rx2%xS20^ozQjd@pq8iNRdFZ>UKcJ^Q8C`rF7Q8{Vbo#EK8upn3-6HVqM}V|EE(8Km?;>O!L=YoD6{=D5CI6JEEtLMUDj8Ra%V?$thVpm$`>)w3?krpUjJld!`<Hc8E2kMV+^@lhUHFK({Ana~xGguMpUW1-HX%3l~wWW>Uz_G(#$QnnYxi9tixMe&4`NU|^V37dH{zvEd+Bt-m+xc^Q|k(H$q@|3^f@q_ba!Phdu5!k}fv{(XV91W0foC{j!>$EnhYWAdi)a7(y$%Z=_M+$|0U<%>`P&PY!Fr@(3EtKdx?wC6~&l2EzZUrA=ksf(VvXpRxPiSpJy3X32fb!`4WHKv4mpc-Z7biU}o2$YEF?vTNk~*xreU0UD8CFa2iN3tQbyA>BJHi3Ku}#5m)Xzh{^ED*sRpXswg*7i<nDN5Gy%Ef5s)oP?FzXVP5IJ8Pwf53Im|FGY+ED@<FKKeHW{zlQH4^8F=?TqMA!LYm?`)>muMG>$!9LzgaUl%6@-?(cyL047^eudR(hld5n)=P892$Sfwy$6+$IMPj5)>A=w%02|5}b>cs2DwMp(EOp3zod`hKt<2F4hIq%<mF$yf)sAgxfQFm>ICzZeTcm3e4sBbrl|)x5o<;2Qq&bqC<-s<cM!Jupkjn3VBLQT>t<8(=eo?E-*Vi00D;x`yK!QprlW?vBYQl0ssI200dcD"
FM=[[2,768,256,16],[20,0,1,213022],[20,0,1,213022],[8,0,1,806022],[52,0,1,109522],[8,320,0,8],[8,96,0,64]]
PE={"1:select":3,"32:and":106987538,"32:ctz":1,"32:equal":2476941,"32:subtract":20370213,"32:xor":335910325,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":2166457477,"1:or":2390148851,"1:xor":5433643083,"8:add":3538944,"8:equal":294928,"8:unsigned_compare":98304,"16:add":3646608,"16:unsigned_compare":98688,"32:add":35135009,"32:or":30807320,"32:unsigned_compare":617203,"16:equal":184209,"16:subtract":184209,"8:select":12288,"32:select":6144,"8:and":146522706,"8:xor":443111904,"16:and":224954500,"16:or":288414008,"16:xor":784854500,"32:not_equal":12800,"8:subtract":4272274,"64:and":19007688,"64:or":2656920,"64:xor":44474408,"8:or":4530008}
BC,B_PRE_ROWS=74144700172,233489716147583165325687552
PT=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-82.9")
LAM=-Decimal("0.61").ln()
GW=3700403307310592189
CT="81.943028725605"
WB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6MKzQ(XWzv-}_f2Zx!{9W%aV-4Z^!tB5*u-0oWx@$sUqFfw;eh(5!5LDJFt;kx17d6RAOPP2A}1h=vB9n`{91J&}h-$g}~LkOcZ&oe9|rx~upRY=jx9k8Bsxp0~s8&IeaT5C6BRp`=BKbkPE%r^9lCeMU`fZpy>qUS=VqiPhGw-=?*_x&zgoEZDfVLSN(p#*u7BqHF2C!1tbZJlpKt6=?uH+#$`znHSY;D<#DocL*BSl9AdHtZ73AA|H5SctJoODroJ=A1aYq9`M@XI_qY=_7J%M`-ZOk7^5oDa~w2lkS?5)^ZfZ{N0>Z2&lJ>{^!uK`}8QVD^Q(nB)xA$RD6<uvF!{s{c(R%x0+y8XpN#ShJXbCy`VbjowTww-IW}ORQ}@k<OK=C0m$VPNA!L#rZb<II8lEYO)~D^(<E030^;cPPK8?`{9eDz@%a{J4Gi1vy*0@EHnNZ+Q$7f<4j5z7yaV|_gVgvp5i&;$riR1-PiSa-3kGzWiN*LqGiZ@4IsFJ&gK<bNe6a~8md5`&S~jcd+i3T^YCx`f;_B9`ImznFNSq8Gd^b13k_`Z75IDHxGIsZPI4l&fxHEl#EY=rPaS{IDS>qnW{C{^kS{&_@wt(<^1VfjCreuh!-y^2RNd@N9BL=|L2wwGpvE4aWoWDn<jkRPtt21OltDzmL-{Hc4uMG*P7Op0oGblrZEm*|WA6&Oxa^y+Uj5e48-C+nOnc`OCNI@$S{vvD^S?(mt)+t~sLF-Zowxvw0H&vB!8TG>yhQ<Ek)rd455-u5tikvv%T=E*-%kzKeU0*_Xvf1yp5627A7DT;EQST?LG=V1vTG%M%fhwEqsBJt%P+-0**jb{j!c|pO97>C^**$*3DjG~BKHZYx9oi>S2~8ed3n+2HO%n-W;KP?7Y6+Ft?*{}3%rr)lT;DhUa3j1cejK)irOZ<4$0cM*C*f-VpOjp6RPD@Fl$+9k=QB#mHNKKeBU!FP!CGk%tg4r1)uxtNJ9xdR&5z`woC-uCZ9)v-x3{#2`@|PfuojZyz?Iy^>r__`OjrS<cvpoYcK0wZ86UAx$bUzT(OJEVKDF0UB*s>z3@i3)g;culiTc3l(s%20jJ8)e6#|MQt?akaTVXjbZ?BwZPpd^*e?&n02+d!-cxIB+z1JgiKoPjDfC34i{7#kORv?qY?Bdxv(&3UN_5WvlLBP#CW(N3-DjI&MCcVs4zxKAwSqekue}~H&;|@LK?I7Yc2xsv0Y4|C!=t2qJ$0<jS&HSobHPDHMZD5L94SgsG{i_ygt>HJ$sV6%<Pll#in=r3^NkG(Qve<Xr#5x7^39lS=iMiDTq59g?y6~n4bLxa>T+ryEC7fb-k(WLmLSFy6M(alYDHK{7VGk=RnO7Rtzdv9`+Rs}waX(`j3eeKLzKX+)*H`wmsq2o450tt~^v4eE-+@iM{rJ~|3^op$8Bf7Y$xJ}?KRLH?XiHhu#&`iOF3A1s{zM5An@OX{42Sob22&2|p@0~YHLT`o=Ui~YXmPj)j?USs@WhthHig#yG9rR=bV0=lJq%urbR`xAs``(Xu*vIxBaZ%m+sf*KBzGH{QJb}(g!uUFTOug=wYCQ`%Fck`8|j<9Okt=N>gVh%-{n05dn}RjKwU3cMnP)rbrp&=8lIokVTwbPd6`WlnhN$|xaZ!B+WbB#o<*Cwq~tBcDI4cTmipzD-?hfb#^Q?YLIGbaHcbbkt(EpcHLArYk5;(P>04Af$d{z35nygH|8MSf%1f6pc!gyHa#zB)9zghdwOa-WmDLr3e%J*DNigzx&3f_4$xc3u?oGV*G`BY00&TMTfIy!ysEuAm;3`YgYL6$=4LRm50q|V+l*`3<5{wzIu+^umrENkxWR0j|rHI79Ww<ER=<>mrXi*?|n4{O}9GXw*dk|SAD>iC}Y4w7uIV1IW$Y^n0IjioCDDA<);m$wZY;uDtcvzYU`l7QKk~=x2zdTegB%Se+s#Bc#Vi$fQsWFc$ldmvIEcBj3K*^~`Ioo3$)Kv8GI)ZS3t^Kub<E=et@oW`l002Fs8q(i0IzYzIme&6*41){W0V({<6`U~j$sTUj*x%)=kwyYxJjDxmw&!;Ym)tC4sCk~VO2wvIRI(AK4N^+eW&yH*ejd9<T$Y76&-6-XJ62Og5f;0BYFOKffHmOMEw#5&gCXTT4d(YvmPh@H+E3h2MKxO@dQWyGh>{~4=SX;Dg<u+~*KheopT0mQGKL{{a2sI-8j6RN9T3T5P~u)e2P~)j`e5;x9m!odOCq#xLBU+*Pdeb_0F;pYFoa9^A$$rAcQ^^oimVG2zncWmRNj*IL2$&5HDSfK`BOW^zR^g5gtX1?TEahKK}1d_tpueDLe7{kXYme*rnO%8;MDn#9RNpc<3Yf}uPO|C6xCgadqWP<Q7=y%v-f5Dpu{ty<o?9O3QQ+%0_%oQveXy|S;``=?3;h!TX@t~#;o=`7*<jcDUj~qn<Pw=))LCkT{`A}GO96t_+Af7XQ1^(DAJ6fK%7JRgQ9>R2e};#VkZWRwhE|HpRG)p$#b4<@8hAygZpeca$sf(+iO=IYy4w*@%mF4Gl=uefk&l+UH*{72Pmm^@A(6(Jz-u9;EC+ST4JTT9BCS>U3>VRxBFhI&~T>nN`taGZfWVB3;>kLhR8VpQjd)iicLZF9|murLe&f({Jef~4jMP_>Y^*=AjM_>qr6xBVvj3he6T{>+z%Y}oQ?t_1@^vVCFMAv4QzWyUnp{Lik$kD9snlVB=wvQQ^cbUJY<TV{&(z_jgbeWJYJlZ54aubC!sWttjiot!W=}b&e`pgsG)lruhOXaP(ckgXACVhmsQ3q@E9!`6={G$lyj{R0P4^lm_A2qqFBeg9%~==2Kr_BH2^~f2RzsgtNfbaJ&gcejSQ3NyjM+F#27oohKV(V$3W(i{Wf0UadTTQ&Y0JtEztXd=#LnYyo{Nko@eZj@6H-zFRox?8ExD<3E#@Yu_kUx_}LD<YQlS{$HcxdG0v2_rky-9`C~7*(vHCwbJ>HOuM+$ve++#*9I4v&$*tfFhHF|Dq~MfXbXjEY^JAUImD~<VWdp2@appu^TAg}0M1UyvM<T%dJxDh)@b_$pBY7?s?hK<EcW47Y@J155vJcc`N3_9MCUBKbx}oG4D(S{ZT@>N<?|wCWX8Sn1jV-vfM7B73k7ZjeW|weN->X$t@J*?1D^OQS6X<6&X&_cF1;xa`rAEhX#=k8YaS-C#y=l%+ugHtOpD@_JFN|Qe8Pdw$R3UasacfxusfqVfN4UkOH7!xB%(m&nhBJgm+<UD8__`cf%j0rEQ*}{^3Dml~$9H^ytIt())uU9p{?M(UNqq;S>WPbnXo~K2@Qf%3kx_{&i9*JF?<NJ#vaIb?rCp4=5u(rEJdj=`kMknAShM_$)2egrDSd`Kotk91lBTK<(fe;8DvH%kh23h-xJNr0p1P{o!U{_;>6yxAqo%!mw3x%t#w$%=$|x@|ZY)*Ewwf;}hN@27_Tz9hi(X>_X#24)u!G`+7?fo#<vTDFi?y}O`T5DXxktT_vg<;|z#E?@?l_;NbS5x(P><O`0DH!zOQM1CECGLElN$MBu`K~t1m-q{8@e%z6~&+E{P4m|84rt`aA)JspRr0T!rAAc+kw}u%5J5Xw_a)Xpedsb?(+&2^j{fyX@N6e6nTXV#KBM42peKa*2WDsiZ0nJ)fGFIjGE}Aea57J7?`wW$y4_(InD;+r(&)0y-Y?Fu62Bl!=o0p?U02UGDdN~C7>|PtT^=QT%8J6mMu_Tpyo+li+Wal2`t^F{`{Cw$08)+y``5Y?!t_v$BcJ<xY-TKD_b@;exv4z1>W5tG3BBt#cQ5|V01iTAJ$I#e*01w60uldMV3fAk5FcCaS%f75#JQ|u#TXDZO!ZfH0I3`%UeP)a^~OcD(m^OeX3=Kz<NW|lSF`qd+h=1A6}KREGdKu%5Ip2po}K5$xKkkKyz4oZbw^+d*h_klQ<HC^rCbRH6FAtn4m71QN~|1Ckk^L{%01k7|DkXCbQ$#MnGvhN9G*KGSSkrDYZAZW?kuf?%e;2C7SF!&LDwAWBi?uAjGAmh1MQGmIxW(RR0Ok2H>@Jj@SQ;;%tspnnuYlGMDpgG@Xki&SVOZosVp4(>{c5f1{oV6g)r{Tn%`2*sb}#mv8688>YM}uAbM`aLaCL+o!vo^dg-)e+{7Xhs3uk;d4dSUxhrq+c=jcZ)K^GL?RiY>LM6U6#zBf;RGJ<IwYzV!2<=C0nf@#f!!)Z$55&yWGu5@ju?-bw+W85=+KSq1t7573QJbYc!t4miamRJe#5%_*=_)`xxNhg1BFH)Pj^km&p3B=7=Py_k%~PB_IQ-n5-k#NvLb{6h75W&63CLM0!AC2&b)}aOPmIHm|c6s-aWbWYNGX$&sx?VMC!ZVz{O}1nWuQ%TMwKqQcOIdL-`9yJuZ?!%Vo-bP{mV<u&H>a0I8`TIQ5?!mv;YRE%f1V{Kl->LCSDxSqG*$Wg5cNn-}e0msF28O>aEB*jlv0f#FvFbqn0hUBdt`-ny~lR42WN)fl-$(*!msAD?go5;3ERz|AwQx8fZ+S4OQwDS!R(O20=T&_QwM7h*=^GD^p_GFx;x$Aop3jYt(zb3WNU5N~4T`<ofS!>a6RBP*aX9wFr49CKijU?_3FV)dcV2_ID<49&<eCg1JKT8C+`iLJEPK?t)F)wa(dlw`IC-)Y6Ez%i<7%pvAC6s*?QsNyvxswYh`fIjOAbibT6(*%HM+sU>!d7?76pg|w5$V5Hmi3Ww~NGeEBzUnmZ!HCD%3xA0S4u}EkI_T`NZTZI$dGX=H!&Nw8kHxTSyB_KMZ+&WJ0pqHQCfWJ{Dz=FdJ+l|T5+btPd~}JfGEwQ_h8__-eumrsI44{`|0IYug)C2tYR9oq;^&c-{nm4FMredqHgIYz$pM=&{LL;l{i13eZh(^WFE-eH_3+`AvMgB(6nf}Dw#s|n+HieHF!zHIct8N00m6N}IoBGl;2d4k7BgF6$p^L-w`GX$C%b}<=s1%7md0ZWKoyQ~z3A3-KdOk-)2<mqGZq+=yHoc~2J<RQC6rG)azT1E-Y@-zN+vJ{HU8>u*iB<@e}4)(pZfG2WLNfCnZt)}=GfK(zA>_CAb)5ncd#%F5^2t;Y^W-{bmM?F=<uI}q{JV_?V9(X4jJ_|Pbu04rJ~b1pvKt+nvWs#LP08cdQxsL4xG#r2?BY7D>OBhkk5CM>IwfxdoFC9%$?6fd{aNM+;!lj4h{j#`Hg&Hynu8tz7`|g_{p(Y_#)|Qp;)I?8hE@5hzJ(;UMYZS6$MmY8|A?XjdboY3c2ybB$dOF<dLr}Iddu;g1$7>#k9-TDD!h$!|9AfSOedqsQrzz{2<k}XsciKG(7MEi3KiVeZ`QGFUL%MokQx2)SoQvSYN)E>W%WEbLZQRXV7;SOpAqZKvQ<5)n%nrtAy+tm(vep{0Iw+w^XUKu_RJC7p;C-FeMb1i5P1PWdc|x&#IhyW@$v11>+ba=Yfd0eK?IedXHv!+dj&%%ezZPu&UZIWx-4amD_1)DLL?_x#=q)yM{qyBM6NF8I?#FVQjk!ma*07kG-f(2>sep(G*g1@QDYt^Afg(K+SAY5IQ@a!~_A*GE_VDm%jCpT46Gl&SyU~h*0b!1~1W?ky01&bL5l!sNH-iXJiSjq&b}~B}=u}<(9j&B_p-R!k>bp24oio`vJDAHH0A17nlWAC2AjL1!e<sa_T$Do-^#r{P-MTZv_O;h|}7cV>F1GXq!ra<<Z7$IxCy4_W?E@M!r<@9`%328pV**-GeCpmGx#DTgx0NxNuKyUeGJ|riW*FUDuo-js?C11PeEA&|af+IC0xlw4QS8Sr-JCqgGva32y*A{72v0=Iv8P?m~2)nTw-%$JRS~{k~}U!jsIUIsA*Zjd@Q7;sAB!_px1GC1l~AuA$98OIk9=QbW`a`HceC%D{fb{Hs(k@n<PN!c9NzB6&0MVTR)63=+`&KMkX6`->C_mnJ{sKMOJ7D-V~+VQl}JX);bb=s-6rHK`sQzc#wCI`V93-?Ufx<uT;+cg4@(ZH^G?_SRb_7GYvho;2D|0~Y$wX4ohp{%TE)v@wO=rOIPr2`yvdr0dz6VLZ*44BiF#ncF}<^UTuyZ1HkNY#Cc4ow7kBzx5$!fZxSR&K-aP<MjY0R}5XKu1A^^Dj^C8^;ocUddm<FUdOM4U~XWpqqrHVQF2y~bmx)0_4nn5(gjK&!T7)}nmvTmzGPER@k8P%SVw(|xV%2cK8<xs8Q?Qg0m&$(w?_d4z9vY^8dL<hWV4BnxCtDOWGS!qzeeuOl1A{H^Je7Y9{>ofGC#tVbN{y9s&PSrY<m9gErS}#pbr65fRb<LBheX>22NS!13Ta|j5C-proW-GAsbc*r9y_5XXy$Y(>SCcd6S<QUjTy#l3-u2MQLgLnkn)~_Bs=)pF#MLI9Sj!d83}$0>$@So?fBz)m>{y6SC93))TN!gHR7LPII^-SPql+)#tS<7hXhD2H@&i00bXXsl8k)els=~Xx~}D+0QpoF?oGnl}M2;cqK|8Yp#G*o*&H={h~>aw&JrsW%WVScJBk(Of5Cz5=Aay^7o|{IHpFFP(LqPy#UdQW~De5RHDWm%NwkMBmb9hYoD<e{Uc|Or=4{&%Vy@5&|jC>KH{Z<yK9~(^mTJMA+@Xkj`URj^Mj(O!pNqUB3Hh<Vmp(^|M&1}H}Z;XAac@yTTCc94m+9_CO~(Fg~She537XJ^Yr>p31=$XJIWEk?y_!_3+Zuj<Gq%2m7$}SH|Wnm>AOfg#Nm#{&fiWC*`(_Rp3y=1^%_@xbaHw^BIbIy-n~6}cDhGdH#93^qW2BcQR2yrigx`#9OwFaWL|DGWI5svvH~hnUiff5E1+P#7Zokda9wVvJn7@#we^~g;m0^CBmsVG%Ayxo#vqHOK8P0^ceSAH*5n6L<-Hsn?g_lNgCDTs^35wgh$mpQ_6Kp@38llJ>w%2I1|9<YYw93s2}lfV@w)4=$+wCJ4xx<@LwzO}!hw=(z-8nV(M*!(YdsNyKqVkb*7_{18P*+CxMO|cbK-b!zCp`&0t9edM~GmWtxLrtH>f_kPICp<gb@e&6`f*D22k52H{}sZqxBR|M!RxF$%fXZc-sqq<@>DDaK5`JRg__?z`*gPid^1W2PajT7E7=%+pjR5LP2IK`H`-BYHE$Qr!hb`b6)I=-ayMND#HacMa>zU*ElhDuOs)Mfsi)eYpC~X@KW<^Z%aWKRGw8^-oUmKZWDx=N7oBuIF!9As!miNYQV}7v1@Z}B9PXK84UK%Q`SSdVQ>39{*oX6&*7VIrh;~gj)IF|P5fI!RTakS(k4QYyr#w?Vqu<f<OwQcCKaFb;o=V>kORtajMGSo{5T^5c_dlUoYV&dz@MJPfB=y7#{lV!;i*>~>cMEW3+IDqX);{@igRkBHskY3?JbdrN3N2EQ#Qs0dZ00&MD%fm>qH45g|O!l`7G#6B4AFupSnSID^Xq_;yfYi@loho-@PWJz4o#7bIVeg&4C>7WI#X_tI6^g&BN^ykyi6>?P!>)Es`-@&?tbY?}1IoJWW)RTuvRudp{#Exn9zsOsVt3C+2OcCAV{3_lW`>r<cJwH5naoLU`N&i!p{wsOzHN_LJ;m?B>6Wy8lE-KKk;CmxfJ<TQHn7d7W?erqk!1OjXlop}p`9Rt)HE5D|9snu|q)W_DK!ZTpBj7IdnwH+tUG_4z#;pS71#8aOSFz;-3ljpnOwQR~%u5*-+Dk!_vLvRcJBgNsSLar{a>6Lsb9HRi}x632ZVAM>)7<t(;<28-5jSAh~hsdQkrdo`D8P@thS2%ne%HF{=7YTz?+GM2P=N}y0C-L!e>PMDb08zWP)8cI)NxdR??O40v_vMMYAjJh|73AkAp5JsjLLJx(GyD93KD5@gkOUD<d&6nFxCix?8x`IE^SXzg{-eW&b$Ov156maX(bKZ&oFw$i7x2zFTXu>7i6>~d_8RwY1i$6i8fyzT_mQ9)f0HPVM%xf)&Ah{6iVAR2sn?8^FW#f6u{f8qv0paXWjdUjoHo7r$&@!b>;OrEgjW@*5VmH|1l!~;HP>-0#KV((Fg86j+{bsNWKE%XMv!WS6NDoP=du{sfw}_diPKMg>z(Jx=`<l4^_|DFAxvGL&VuW(pEmBw8{rVuWj1J4qryIAtPk$g3W_t71bYZ~$V}i>WD%?M;Or}eA!j1T8IzCP8+rQjH#v@ODseOwMdo1AYAjC(rJjO`vu5Vz_<588N@KMCrtF>UiySN^>Zf>@@@f(D|>HAIb{iP}BaUat@_**q|4()X{t@V3P%x=i21~#LO|0yRg#9hKMsI%wtIV>C-0$NFK_`2R<QzukHY>%5KP-^so0`ub~S#bS^Sd6{t`u=39ga!PH_N4v6`D)qQ=?7TLo&^s_F_U&_k7dLj6lZ6A?C_UhGOkq#uD4TPuD!mA^w6m{q~SJHuJYt-Z>kgrj0ScfVyW@oqslMPprv5QC2$Z!o=zEP*nIC*cBjDbwG3ncCQq1_mb&}n+NwYK>KZ9gGJiLx?`iqiK|-ReK{D)<aq)^K0HDH88->Ml?`u9f%ks;2Ri5YOsJ3+#pjoU__PYbxDB-+0h>6QW*G`A2+6tub@g2*YmbjyoA93IMXO!X5o)`eP?bQ~>CP+)M#@Ja?z!`!PqeXjHK_4B?Q>;}Q;Kp8zrqf=aO57O}MGFu4rKsFmDMW}I8jN18WDH^J$1s#>y?oPMnI~glk=FEvIx!jtIgqjGobi~1U9>g7@TGMJN9Z_Hm`6Clu!{%P3ke-{Kz8lt&fU6s>LuX`HHl<Hdr9`P>GqC7Z1V}VD8M2KR55+3oJ%5g`AP+_Jg}AOvEL!nwS~}C_U>dna0hO70Ed{EqQc-cPaPs;O`R-?{?%(4V^;rQUgn~4zLc#UkUtp5WAn)a>D`<AZZ8Y~ZTj(Q8X7y}B6Q;zYxR%I3{9vA`dA+|Uyzx|FSCVH^EN=LYGT1R`Y2}kA*;3@qs>Y!s5KxM_wi6BQu;_%E+bzq=Q_Z4d@zxe>N6P5H@Zm9iWsSi5ZQvx#g*T_ZrT=6;2MS?0L!4v@}kYF4{c!`UulcF?ELkuV#`AJhk4*10s<3;+Fcs-1EJm#EQ;*urh0Td9}MWU!^O0?us;dRLWSa}-DcRJ*fW`Mu(_q6;KYX+7m5$cI#pWTozK#xF~2ZrSdUZ<VXNJMwObm7Y_9)|lSxfmT-_r{lR4p>Vx74!`WTZ~0dm?KwOujPY5;`f|C$#qy<IS%t<T<j5Lqz7AP7FWx6kQqQY}%N67#Hr!|ueSj4x`TO^EBE0a=|M-wwK`B0<sSU{}7c8v@3hN0yu9r+l0i7cJp~pJgi71oI-7C+~E*R=(bHhXSlyzx#tuGliam(Xs@u4{xeXtVK-bdC50d+D&Zv>X@I@nI8r)rw$)t_>Y#Eoj7lw2`v1bpNP%rQ#3N3>+}9_^66!9LX_>AcZ|xER*WgwTxn>cyH{tY*2GI|)y^c9L(uQ@65dI$S~d!Z`zCq2Nn8|}0Lsq=6uy|Zov7&AEB7Y0_o271f+<~0+J685(k>TH)Q}NK00HkhfPeu2S3#lLvBYQl0ssI200dcD"
WS="a2a44795f8a63f38f6cfae3478af4c64f86ab23f202493335746dc289a694f2d"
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
 for A,T,L0,H0 in (([3557, 2816, 633, 642],[426, 339, 75, 81],[748240, 604698, 654201],[1347659, 1559865, 1639883]),([8280, 4791, 672, 690],[989, 584, 79, 90],[827218, 635956, 723920],[1256105, 1465054, 1591909])):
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
 cfg=3*tdec;we=3*twb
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
