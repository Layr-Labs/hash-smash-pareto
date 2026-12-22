from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8412,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="$amC%td[NI/<=OA]KHDztRex$`^5j#9aS/Dag^Q-rkr)uRpPAfa7kTh[/4^hnq{>1zG#Ij_f6Lc1lFi9F.2pnS)7::?xR|7%)P#pCjf$IUC.?c!C3c/gP`TKHcyEnx3,`z.znoM^)>Lwd*>rD@Ys;f*I1T=$aVT~(fPRZm:avofg=CLf>|x>p/n%s?3k14_R%Y#[sbt3FmHs*r]Q.7%ATF_a9yy<Eb,IZ!^/F^<!foZ;[sQMQxJ/LBf0p?C<53u7ssJ}]FX*-lfRH8a.4!;jMb,Q7XmY4pvt?bZ3ja9)]z8vnD|yi>YzV^C/a}PN@n)0fE>6|}JHn~CBCSc[#`b)`-lPQToS>K?x1<22EZAUQSt605-:#4j<MCdG,G,q&M&E51em>}tJffvYK)uEzMV1vw$uFmZf=H0h,Wb:Du0OI3mpA`>hjh#tzl~|5MVVG9#:EZ5-mK;+#6|-tpd[V6u]z=/em<LeT1n>y+:T)rz$.G/uj.[_k9{urpxF@O;mMN0_--)qOYfgJ0!un|3o:jP>_U8_1sW.%Z|d_?;c!j=/EY-a/yK#$meCZOeTdv@?KmPzL[Rj&,2}42w9G8)w<+:RoB]rf5:+U%#xo3!<<WA]yuSS@Nc,Lg8zoK:YNu:>|pj5X@VzR!C]>$j7{aB)D9JIOjM(mJq@Z@OywubaL:.}D$w$;Kr-pEF3OX-GNvQ;6:J%U`Pn?9??M1vmqXFB-m7hz-IT(+15JHS%GDU83l*`&DMwOni)o~uVxv2{#{w&bKWffk(P6NWVI5lgN>+4Jo35Xa9vLsaUqmCR?9h~LuA||a]&lG]oEv-eh@^D|6c9^r7Yz#Jor4lI3c6S1o:du/]}!M*CUP51BKrT`bA(p&K;pd@8S,dRpR/bC05y2xEj,BXxTPaV@k{m5H<r2!4|HC]adG<;Wes@Vu-yV1N3Vh.E)1TDS*sZ7k7L&Dx~f*)+}=)d8C|tS$PN><;4/5!}|SI=q(J<r*a)kjE_i;a/AI)8hnW2WJItsT|;1c1:KZ-A13-twJxD+PJ>?v&4p|Q-n(vnKabOqeB0PFZgo>f34]Qpby`S}z$OpdD.?Ar@QM_I~lV}u%;`D[7xG*,7MK_YGv~*u}WSKmgB!6ukQWWZe15Bcig(1TArMPKWzC0(qJ%W-Qo9L{=|Ei@b4tg3fwkQ)j<G>Wik2{4_J6<8ug{g1fllWf*{i.`vJiF=/~h)nkO?L`J!YPTT)~@lCC{YQ5!(s)][V~WO:8NJA/s[BLF#dE8jd8my.CD29B2:mfh)Ed37lJJ>:;bteMsPV:)Tfdi`DC$S|kqtw^xlviTDF[WwLjj&[R`AM9<k|yWCd@$_.n`O6:JRX8kijQNc3&rfdlnK`|w2Tpw<-G|(TCGP}9-<LIc>0&N2_T|`t?m5oGiz>|ch`j>6.?cxMK9Zs0(Cx{HY}L=p(8wLJ=rm2U&1MZ,Xl}wik?}&cuHEs(z}TuJ+aXs&%yzzP{xw%:ju,/Sx>~~<`H,#oQ[a63}LJjC0B6qQ/k~5t?iRlU_S+N}AcA/)![7EctLhl#s)sG$]_`xS7.+.bwjaf{UDNY{N&K^kt[!Kfh^NDrB=7.@#O,FF5!H(~@[s~@d]0zk/Mylr{f?.w![H-5x+QuO;G#`<pY^f#H>jGpX)zZ;JE;wA>7UO(mbnbE@F%N9~=`dOGbB^Fk=c{(@$HPmiw=tbn,]h*p/17U[fL)3?#Y72`kO29Je6Yp1*?R}KN[@!sLDm7TFF;V-70KPO~3uLZt<fAsYjp;ywSR+MNmr$wp7pOM+hV&|>hfsh}y>6ECcVdGD:J(rv*t.H_?(kng1GHa}czZIJm!qlkgxjLAn_ozM}tL#5;ZUhIWm*<e!=!8P*bA4<Rm:,*A>1?+Y@kmAhc$uQ7Z-H3ud.Gs;)|*>pq?@OkhD%WJFF5#i(WXjZ1VJ2W?V{y=ED&_p0v/=,ngw7Q+:TMGRZ}+dZ>}`~@P$[D6;sa&U?1&Zu#q//MK]jDs.PnJhWAf+%$mVq{->z_33&@I}21WvjgZE?Mz1Y};y,82Gk$$TzCGYP0..}[Bj-Vp`bi|id:WD?m#BYF8+Bi~,m=tlcg|!?o)f{i{=gW5`j@yA/+@W_)eF@qrNjyKqt9QIP5WBnCW4PE|f+hh<gj-@i<sER=tqP6?%*bO.R9Z,7e%FrW]*%P+&~`mjDT0k|^;7,ob1Zku17k/0<EP}>IU$-e~z!yCR-BE.Gdcd0O,:82zKm1IH[HcggU1[g;P[{[@x4Yg(K3xG{BVNg;*`DJA4WIdo_0Ht+u<*<j?j.8w;3-?Ep]riWIBh@Qj$a+hrc>6kNce69te,)V8Rb(6Li#zndzFKikp-Yry2iE6cY[`n(7Zy=x3NKX1_HNW<6(cpj1q#k.[fcgj|2[sW-,eE?V&dts/E,{0-([C87XF/&w)kug^)9E6NVT>;87N[9jOhR2-d]%d^F5g)6!x$d!d78T(N_l%L#_2&q*2CQ*Le>Ya)<Fuke}ZuM)|d]E=vNm/m}$&Z1^!q{+i$/oa~WHH|]>__VBj8m||/T`AplgcJbadoQSk?^.z`*~9g{(~`4S9}wezLR&hR%U=xdr`>T10/qB1xe9wv~`sZ+Cj7h0]`7Y9WTiU-.p7a>*lcq!=WcN/)0;6-e;973ZR0zW:|IXk{Qj^fXQQR*F#NJhE%nqqV-oS[YTXd}=,#z);.q8;mZ8/![JB)}|eLq7%r(8[[/z!ej?7EL<RXWXJo4k+<x1vN&M[SW;-w?pGv~t:&j-2{E!^<r|GC#LDhu*QbJ652-xe9.HY#=9K9^3,+w&^.-N!S#9nqp/S}RsR#Cta[-k$+n&J:%Qt@rwps]s[&uA~ROGiu?#luF=b|_56O[RQR4;?j{.9b@s3X,X`hJ_<qIL9|n!=}UfuBny.50tUfwt.(#tSmUJ3_P?{y*^Wh(+!8;JFi#Q?8M*KUo;)yQ(.7Kr%m}SugPx?DM(HCkQORGD?h@/3:>A{W`J.JQJDpV4A!>Xs_pIqK?;!!dr2@l,LdvUI0n^|-WpFo4ak/RTwZL&n*3-Q-[Vg%$z%,mp#`X``j.}`y3>m6}bYz36jZv%=xqhE&MccSgs81;pn<lGTzS8bqSAc]1xkoJwXq[^vdEVK`xtB@*GX~HB80kbbV@e6/-ZBC=6N%4/Gj}hS)0KUU]/y?wz+5$/K4{_Ez/pubym$%=isZM@SBS^&,e7>WB63e{Gr;Hng53x6o3gFhs;XB(t/R3N%j*)tLxugB;9;+_P3+GzSSSA(kxQ7/0$Sv:9~!+JZ9A$L7[^;eVvU`v7X!UopX8]bY=.>*skhIk(QE.kK0scpv=R?`.w9G2iEqo+qxF9dzts^Y;>ylgF|Kt>~U3@sw^gKSx.-|1n6s?{WC5DU$QU1RD/Q38@zB@,|(AA7=MKPnRqZ?Pu0jLsKViK}Dm]E_6hG}4v&&P[%Mk_swpZFh0bCFo>~4e%1P{+LQI@z*6Kp{QrOE0BIbjYa8nkw)v%k<_l>14[u2?-iA^Uo,>1m2aBxtgG1;lxUGm|Xn/Wn$>?fHmEpyTC?Rnm+(X:zd~:[1[i%/2!V_dukM;NZzt?sFa>`#)Db1,J[rOb,py(6B@wEru6)gi]`Zc-4|Af6Yg@Q~O[:fbG{4:k2i.t)oLL>gf,l46&#WZjE!`RI1#go)5Iy:~-(DbcB+X7q+1<o&4D~TdNJk,h6dowaC;WahIGfM`W69MNVB:{,W1+K44$ba#)p^CEXizq@E00[oU0xrF{gfps60iTioB=~sn:6)0;-2ex6;3s;L`eeB|}6Ha{6?S{R@y8?Me{?t%f<MuJ-U&HS/[0!E^2VZe?mU_4#r*KPVUi{!+;MX2r))-)Gn&?[My;0cm+xW-e^tJK`){)6>D&FdDj]`w}2<,Jbh.!6a)zBwPu|)4P7COVa-d>bQJEq71DQ}^cHXH`j?lO.POf3W$Oe0%cE<8G4wgpti=b0Ie#r_W$L<2Bb4u9vFD7YX@u![@yhOB[HL)v!<=G%QBl3]M+4?`S0VqW8(=ULf~|A<|{+VUmb`f!3$pBx6dUZwk1@i632_~SvACmi[g4V*8%u![-R7e~jl-0u8nSw#Y9/><+&YvC~<fSoh0[3iMZM^xa3kD{L%>(yvAz4nf4u}pc|E9[7&okVqFj|5aEKBIx0zv)>USgBc`]@@1/./SuDHo;j`iS^rjiX.r`G|]]~jkeO@dk}a*WeT$#:i(K.v%m/>G_Lz++ZO%KYI2zC{[Fu[!gd3O1_K=$58.`8Y=Hyk1f;5gv*G~/nhf}s[5KjradOet<Kfq7e|SC@Y/Q+W)x>VI)MGTt0Rt2^y-K-NS~CXzVvtSunQ$hIyH`rB!oW>0Tw6^Dg)S>=i!w!]E4Nr:UZciAm|>i,<mFegZWEf?wl?IYvMVhT6P$#{{8+t]opQ^F-Flk7)d??-F0y<?aHYb*_B=^yj^e)/|m8jL(4s+mu?eANlwt65DC(#s3=s.@>H#w}cJp@57&dXJ<u^T>xJ*>)r}mF!S)75H<V?(anLDpu`9y%!.uGxG)lYAuREih!6MR4@^@bjVJhrVfCcns*I=YQw*]3B/wN])qtEZV.~8LEIV=$yD,/KrUBNj-(3b.XW6@Bear>)ZF4IP)|[@R%yi|Vb/!yplSSLt^roU*rPej0km/;bAou/?Vlex8llTzHPJnkyZ,Eb;{fa-d+U^nk5F}<ykDxt.J-tZW33!cQ<9SsW3l3EZN(HAofB>k=k4[IJvFRY-#:2@7l<c$TCl3%.(.B.Wow3o0tfkXVTc;7A[MQT4@PbSSm^ii1v>mP>`|hQz_pSnh:`4[ft?4k2}hnjaI6RW)p$.@aH:F.`F=Ix^hj|hTf~js+R<*&6Kth3{1_]t9T3;^L^oEivej#.%TYQwd1YK!$__[V=|ths$k<:>Ay)p}WJE3Pw{*?e7uxe>}&ArKhnRh;wU+u$#L0/F0btDwVFm)v,8<v/!F&idIzi<7VVRd}b0kUan}#EmT+P1yq6;d*4EF&&0XpF-)]V|ftUb{=q0r/;?l^{SwFi)@4/d0otBWFpdpXK7Ja&jAm!OSQv[Fj@z7|qZSbVRA@0W^*%e}G2fDMS|p5db>N0[XF!cOP1m4*%=Gamww:d.AjsNXO(5~?dv+8Z+C=x6HO{%L@))b,6kiIwoOnTK?Yb_1:L-eggw^O]$*7{l@D0#AdC.&D:6ZJ/J%iDVi,{L0<&q?6/8YWW)@VlWp/*}ImJj9:fosHklwB4igmBMy/^MF`s9vaNe>oEBhen52%1&uZ~+a:9klu]6Mck;.sT9)N4Wnensh@J:6b4N#s]43]opD$6z@1SIQ7lTT{C5~o?ks#?4N7tYazv%OQpZSX?|:W^<a1OV-TIb|5N,5]4`?J)~&wKwp?{?8=`vQ|B7;m=nXPp0CuH~:Rm#sG$Q/<pLocbLa.T]i%4bwjy!l|@IC6K7l|K.;]cXm5XYX.f5Q98;+R~{6jlu?fc+=!aT6OLR8+d;I|1]8t^ls0({gTebVdUz4p8bdzuE$Fu?kA`}(>&_f(max:,W7}3xjRGq)!oX]YP<ay4PQF3ovBKNQ3[~)lQPqjqmDAOFNz^u%gb^*BCRt~W;!/W8SUwZI76-QivmJE1%u6cv=dWlb(YZFRK+0|abDv[4z%@CGb8He+>^ieW7eJ3u,ls4<BTl)9mX~QJO!OK:U}*BokZ83oITP-Fzr6.7T$op$P!&K)D2O_X_CWo.el|{LwEI$uP{D#`jP]Cp2L#0DMdJV=mE83:`x]#6qwYzQpKe;7vx*&YOA;tR,{)gt$6m{pGI/Sy1/GG;23OsG{r{J`O!NgQ0F/_pV.*4Q(^0U/2Ya/Y9)p>%zMt.C4W3~-3Kum8|QQHk1zxW$r:I;^!~&}kL{OkdlS|Mmo6r3}qP?sj5ra]H[aniW|Bm4Yk|%O!;w1B:IKVX9.P~e.*@lt-nMgQ*q1oZ[G|$iJ[o.PZnRH<1.7{Q_F[GR_>Z5*(ehm|wgj9=v{S5`^y)]vh1j5z.=Y[A!t6tj^v-,Myfm0s+j=J3e0)qa<&CWB_p0R%D3=2/~QG>*!t<9fV$gG=@BE`H?5f}.;(7;zipzUkn-;9ra}v#)xK(XJOa-[O@z+`55}s<g)yJEV(lJKfuXzWa)Vs%1i*x?os?[6DQ}5sVivo{a/HRJ7BEuq54kJ5keF<^QMTxQ[@Vz;#e$$t)LozB!th*cz=rS08>x]P~j:l3g^C1ni4uxe2odw&;C%RFp7DLG-;n*Mc;Qg.kwl|1Ft%Eav/6j@N8B8j.nzhfaa*TGYcP-b&o):2.69U[hNQ.9K-OYfX(!n#2:`e{R6&f;b5kd+}5_tEZFCA4NJ3.iAA~W`Q6qtjV5Ae2pF6&u*_dnnp~Mzk2}tXVc#[@C7{H&p%[;ib[ULBX}to$lF%o{N0/o6mPxz5fR{F2{HECPy7Y/|vbaI${!J<cD<mWuwhJDv)nXjFf&cAk%~LM=7})?63J}nIowmY>B`XT[t<j5}MuvTR`Pvy{~0^tvI|bXC~9a0=irx>+1KAsW-&>Md?%j%8bh,:byoA3v(Xm(cl?CKe0<+jrARXC[S6r(v0rb^q|Kx<1-x%>J]D#&Mg~$}~#rGyx_X}}rbz.({}[-8WNio4,H{:FB)>|WXRKT8SUli_pyDEn:>Qx`RVE%SS0aC--p%E<u4kUX:W9{?P@b+nxm#z6b7|W7pDq^IkJ<(X<daBF;I7y}2|~^>Zj1,xCF[]kA~{WpbP&|!*T5~9HzLu/>K%OmxVubReT-;r:O7jA%m9C^Tw(^,&n[]:M-g:tSm6p3lc?FIh2,NQ~.l$U_GnGK6)[U$]^SR7(c18TNU[7BWeNL?f7NDxmo3SHItlRO#qQf=l02hf>Bu/%/wyB2_$[_~RSE?;c/@?B%7s76WfUlwF7<7ndbJ]w;(+GbxlX7+=n3:VIFyD*,l~lw==*^:GZ7-$4mx1d|{yrV$-,/:,Tx.GsvlX1$NyZVGrZ-`~IG9@Y!6U@F#BqA?()eQbRRI7}m=-]x?BH94nT%V9lYk<)J&8~,,aT@i6Z~;Z@AS=h5ncoc3xGD7<SKl<YK9Lp*-86z8`x[jhD0Ras!rD68)2D5j8LXcWJ)c.86~hDLM9=nKPm<NF`Pd:k?7Bfmf./Mqp0-58~aRnq8m`y)I~C#r-{mQ&g1.JBegJ;pPqMuV{aNd%6uqdr=^:u(yP,VVp`I={L(u>ha}k}3]oj*g&3*KOgiiJIuUjlQ3Nw+er6vjDF0?j4]CR]kyDAOtqK1$E0CfzU(yf&o~j7t(vNX~T3C#W!xO*t*LuviWJ3XV0&UY{}>t&LjwC(E8FmNL4W]d?sFpz=Ns>y$[vxhnLX=[v-}zrrP<.1$sr8MTb/QX5wRPqEZ8uh4*kEBZt%sA=:Z:mXpdvG/R|eqpSnC|YIsvKY%=~Ik{Z8:_4:wJM6k=d&WP=vW[!,hC&ii7=KhHDbdvcSHGuz/_%5y%iV+tZ~BA9H(AR8y0rnMQ.x|M2o#uf}Ze>s[%@+x^e1+Fp>8XrY:n20oMC%S^o~JCL/>PY91#lI5Syh[LHGR[@<~skN/d&?A.0]|yUaz+bZ%tzlH6@oTcvMJQL@^M%.;V{}#x8R|-XahLZ#/!oQ51J?^nL$k%=f%*MQJD0P!wC*>07VS(~<OCy]r!NF+7Jv`95fS+5:hGM-o/k@MRG(1BFT4@wwT_I1#{B+5I5At3C-{Kp>*`cx>@BQ#K.!n,sYG2i(Eq?Z,GFa9/eg^/M:RZ$Sn`4Ty]CN9FF0;|4jl_En]>U?aOdsZ=7%#U@+eejjuViq+UrsD94DJB_sAa:O`%d(I:M=#!>XCRGkOP::Cnc2R;Qt)mnNCzeZnrPU[e)6si/R0m*wi4~X|RI33B]Zz?WQ4]@/$ZeVFp_EY15+5t`h$_5{eRRDKNC-MNfTQiloD4G0j2nVFdSi@N+p1vXNm=!WHrJ44<1x0fI{{b3zgkxlU..0XaCr<.!G*+C&>cEBpqt(7gGBugF8xT5,J+f`p-hiI!dgGsf%IbcOxM6O,}p}#hplT~[}fYC_%fDGx[$b&HVV5z*4[+`SXm&e=*BL1`L7Pt]QKq3P{X?MIo,;_WUv+9hs]rK}ne9p6(ExC(w})*Qpb@,]a:Hqpbm%?2I#|IGR,/v&h,h,o#[.DcQ2$9dNDEMh:YlbA$aO/QUwc8PiE4JiGf=v]0IfrHno3+x3tP/jg^9FiizXTM3a$f)wI$bDdZ1kRmC-<k}YTq>a~>OOXEvez)&JO3CkFD%ms2P}CV8ELeL;]fk(0}<3NkL3R>F&.bUSoy6Q`MNc@~12fNKl2[H+Xv}TX`^n`F-:d-qg(u{HnF7e&95`Lh6-~NU$N<TWNtG]yd?E7U)o]&o&;*`mNZl!=+49d{}8jAk<;^XE]IPl$2Z]kR2;{n>*0C/Qghbt)#+I=n6iR%?g}(7#aG@:iJ?xW7.3.PL1C2Bb{cAaNo<w@<}hz+X<s<[#Gdyz2b#m!|,UMNzb;@B#vr[QV#<bLfQN_/!dW=q`hR.z=QA:K(7S,eIZiYb3;vI5?nhJVe%zXT$~!~z^%lM7Rl.K&WsKm]|72n`~*l}i|,^9ZdLccBRx7ul-^_wQR#SN{=X4mIw.(&CTkU,ZHrQ,%H}cP}cGB.c(TS%r_.^?63+p1b6M4bQkFXLM#&2`!,t%pis|rm:sMTrWRD<5&1zJGQJKda|u*vKmc8NN*jX+<W|FtY2Kg+h`nk5gjKy$`9|wfsZ;3h~wQ+F06r35C9<?dY6f-*#.?3SEHkY09Y:Ji6uS}tp>eIBGYG0<*qfOQv,Y)$Cp|pGNVU;%A%uF)K1w{.Hj,1u~KpJjW?3tA}d`07L!hR,6>^`G&=n:|gRaRjRr=tlbhgKA5+l9BkP5:SI$)U2c5kIPa+R$$&I|ABT]/!qw#TLm}Bt+A4ON+A6cElutVrp?wUJA]9P<}/qSp[fN&6Y7}zW7J9^jO~4yeVm&@zr4_Lm8X#YB.k32>t)*6oL<v}FWU-D*.dXhqm~V>Gj:P$W_|l~6[:#>/K*?oDUicw)={eWi`M(Mh~QoD8](?7Mp`,#WgNzk4H-$BWZ1>NI^J1#R>d4$8h~II&2j7?o6:?ghcdf:WZaGCl?50t_RaFTf,vSUD+i$AV[U{`eT=dbWX+2Dp36T.(B2^PFn<z},KGb93.1ibDL`Ge>>}IQJIQ,]*Z,fm0i2VIhv!Ifzh-mIktX&J(fPEpX5Mw]Z5OIDxNN3CZxpjx[#A1L=lR#X~aEwn^j`^]=|y&?eNr=v//+L?S@7GfNiLuMh9x1OzZ;Qq3g)`zv_7A5ip[gN2v(cQ=e.U)OO51JeH2fT:7hMHw2yztRc|_9%Kz16qy,2(e4oy?&#-/iU:D[<U!i>ii;[}[je}G{KNY=D1GaMh8(l$sm4-Yb{AGwzu1pxCdP<Xwxe#jFBJXc2ZcubNl2xI`K=Nx$ihW[9P7hQkK^]%o#1A|7c4]tbzW2mB:S`18G+Zgg`,r7A<6d_}Z{@LzoTA=a~H:a(/qCY%%.#mD}tOo.FpzFCyx9^uN-`Noc^P_DK!EkS=78:-o1Kd0-d#w`7>{3kD<m{HS/UiWORqv][N]vv?[K#a`de.q$oD]+5ye*T3.f@Gj><J]ziRnjM!wA!k?j6{N_}a*6&QEwAl&ff0Tt37)Lz465pS}w%>b<FJFC,?Rp12C84PL6.|,&5a.:%`g`LoW7Yhfm0Qp@)3g~Dk;%Z=ZFzY,|}u%clY<,>uzhV*n^FV#)Oxjb?&e6U6V*jVJ2T-),_%iq-=!zS6fr3+]cH%EXlx.}[|:/%06,TLt%&.1RTJ^IBoJ@u7?4a!|jX/zV4Btc~FZO52Ge|j1dI7TXaE/!CCm=[46vo(U=7dcKPNLu/68LxRecPMV;]ILKE@:t/5pmCg<c.pLE,-%_3yv:P--gfJyfxk/.z=bJ8C=Mfk|_,_/Zr*!`If^N9%yl?qJ]38&+A3MmCtQv5Gqj+b}o$wKSzuJdsv:Otz.,hl,o%v!KP{%Obbf>Fd#:0![!<B&{_oHP:B[oqZ-GQY#(2GNFg@]&LV2_8N)2Ba|Z`mcjmyZ#`#7rxyXR6Lt43!a}8-KxJr!l,-E^4/tU1x-^q=iywCYg]]m9Y@|DzR^xTC4.p/nioDE>2t|.u]EN|7H^:Ys]^}#qc`(B7{ysb]@@@y9h[]hppFQU~A*!6-hZApN{.qe|)I(sVnkbgXfWm5k43WCW-cynyV#(Gj]t88+7$bjQ@ki]ux(2E4@iMgd(0hR)%71O(NuWBaJD*1Dim*Sp.({HQI#d;h.0wBO42&Akf?>UcskBy]GHAy/Fs/P*);rjMBaQ0$SMhr!Mu7R/qr!vo<R6mfj;T+<+A&tpeufQ?hRtPTluvp;V)2CSj|<W&TXE=BogO4}DRpUePNZ>]s!f2AH2;t4m5Im!Zj*Ro|u!!5R,=8fnRq_1r(zk4{,N"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="4cc7151aa9b07716d8c440ddfff01e2638a7644a6206d0d9f2840fa550b2eefc"
BC,BPR,GW,CT=75428638055,233489716147583165325687552,3492048044469829322,"81.884239483373"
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
