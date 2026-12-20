from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,lzma,math,struct,sys
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,3200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;168`*j)fE;J{clv;*L<S&T%%5+$8$QY;C7ROb>A4Qs7>(7!-?-I>cDw4FTL1>+3y>NHHU`6L=RBhnBr80p`jHqP9c))L;Z_y*bQC_3!;Mwp)Ofx#Bus8UP5gcih#74nG&79u#l*v^J<{-m+fekzDwsS%j54qrqAV_@o=U1%G8_Zm!gE<Dpp;XP#`&c#;@4!a=VUjRxQk-v<bjmhYt&;F-IuO$}CPWT6uMab_xp;o@cT~FoVMATYWeA<hnyh8r>n>$df>82r@*t1=zUQmHbFkE`Br(a&g8MB`7_WNS5^}784M?2^kO~Qw%%*zwg@n8>Z*O(hY=xAeb{ob_FKJ@ZpTvHQ5T;TP@&pP!6zahc4=Hy#Q`yQi{9dX&Mn7kBFg>ijMtyw3c`@>-`^dLVUxiiH+d0fo8ruE?0-!ofe9wvWg;u1*s*=^P_RRf&7oP$um;8V6PrO4(*xvvs`<>;5&U{;MJSg<i4mFEcf!Gdwj@!2Y=uI^A?4!(|;S@hnXLio|IGZ;i~D4ubNL(U*{{BG)X9~y>`WWNs5Q#X}A>?snzA(6b4&J>0&4Plc%f0v{#Z5z8yvq;?`JRdm&AX#5;UK?bL7%z;Z69-f&s3>}oV~e`i5@cCwKnaD|-`-sl1j!x)3l0-}qx%*w9?1-Nd2l^MnM%#T@0pSa1U`70Kg)mals}DnH!A<x)jWFdWD62+3Bh5Ysh&RDcoU*TxOrU8XvsS>_h`);uYnGpq+Nn62}e0!V$FrFYc6AdI@;s9qT){MNG<hD*)0;IFzfn_3};5lf)GUYU9B~a#kxGpQ9@iS7Cn`Zc-DXh^|Zg>AWn74V~q?fQ|H;+u5oyM4pEj%L3d^fW0BAo{IL|ZHqZFl4|L4x1m*`xwLAl!(_g%`S5CVi=_Eo)?B((te6GKVIvZ*&?4LT|G5%zU&_y3-6m1<{mK8N_Cj~p})>w7@mR0g0U5WKzLV4+m&^;HmiIm4VBL<&we@c8GqPC)>2=6A`kK{aMJA8@}N++B5=?mQGCeTp_Qy%=_)LBUT9#n(cn)TO@g4~bjO^+>g8l@?hP@#b~CUhDOmr3tWfaF-s(H=#2qNS2I$Tv`6`hJuWwTzsdjV(zc6>U7czv6s<JjURid^(zt{k9``*-~LNLc_}~4)Jm(gf&SI{^YWQ*&ek@LU2+v+=}cOJw&?@aAW8OoH?6wR5?1m{TrtKg=oo<8aVxT2)4y1OQL4zUF&@_!1;11kV}>UG4ZIaQC$_e*T3{JF_HiPFzW_iT9q};00Hy|-W~t|5)(x)vBYQl0ssI200dcD"
FM=[[2,768,256,16],[8,0,1,113522],[8,0,1,113522],[2,0,1,23],[14,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64]]
PE={"1:select":3,"32:ctz":1,"32:equal":2476941,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":2013157636,"1:or":2414514818,"1:xor":5288044303,"8:add":3637248,"8:equal":393232,"8:unsigned_compare":98304,"16:add":3548304,"32:add":35033929,"32:and":103951036,"32:subtract":20151212,"32:unsigned_compare":516123,"32:xor":355377432,"16:equal":184209,"16:subtract":184209,"64:select":73728,"8:and":146522706,"8:xor":443111904,"16:and":322974000,"16:or":350234008,"16:xor":1128473500,"32:or":36481016,"32:select":168,"32:not_equal":12800,"8:subtract":4272274,"64:and":19007688,"64:or":2656920,"64:xor":44474408,"8:or":4530008,"8:not_equal":1520000}
BC,B_PRE_ROWS=83674226156,233489716147583165325687552
PT=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-82.9")
LAM=-Decimal("0.61").ln()
GW=3700359608946980462
CT="82.117311716324"
WB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;6MKzR$Tx)ue=}x&oxL+dwFR^Av`j!yY&Gi2ZQz@tUjml?Fuikr}T5cFsNUv<i-cDRKvQ;%oMF&UttO^wwaf6J@?pkj#lfAXH@}#ew2j($C{g~UpE;~?V_@t1jPNa-^hs!cep4bfz!3sG-^Cchf_eP+c@Yp7EV=0E`5C3h(LMwq7FK0bk_Bj1FsyPd+^RvPLq1O%WQ}mhnM^|MQ#qU0=TIbRFZu@vY3;INx<4BKZpS`nm;Rd4<o9)e%GZ0|Le(&+J7`!o~4_(s|sxZi0>d8Q~D<BFg8v9@}P(q%$szq#cB`eX(KZ*uzd3+T>7|a0_!HCBV7610v>&xM^^Yk%#<>QDRShU20S&|mz;Tw#%I$Rby(9xjg5}f65iWXZaJUZZtwg2FP+?;tM7|cb?G1z!T`3N0`FhYh1QZqDqT4ZAE;F{l|{Se^G=kJ)JpW!xgsJ%h>yeI4CZ9+R)ZXSH6>&Fe5K=nNtaiJcC%gwi~&Dmxk%ob?*x2Lr(;qo|0~Iu03Lt{dej$I7<cghzT!mWF@I5#U^BK#!`F7-MmmW%n*+2-YnRz6ZRHo4ZWVkuqM@DVTIzw$)%Ez)={MOimm)a$i#dR+ooFV|Tm<J-8lW#z^Pj5s)QIJFBf^|jQ98L383d-0daD4Ik~157<Mwfdqzi<-LdW8BAw@bQ?#j6bd8Kr|tJ~{?lTeGX<S^o7q9G_C#wgXLWv4^>{-K1R{soDb%I>9HqI9wo9Nqm6%%a;%EGXvfS*fg<k1MEX|2|&?3Bid{+X695??p#y+;wLM@tFrTBk>ev>pS-zn{{ki3mu*>r56iZzA&$d9e&b(?iyHrjeUK+Plia{^soKpVi+)+Q;>fa%b4_J*i*6G=7+k*j)%pTb(u|@Q;_Ht-sj!JrP-u;)uwe4mq66J#dip4jj`rG{^H4kf>LG0tQvG_QexIMqj1W{8$)1wOpC#AfTk3pX~5u}w^czw{EYn@vU1Y!fhu<u-Gz)c#lkL()WvY}<WN9~M8%ylB>^c@=0p4=IF*l2y{P)>Ry4Iao~DBTJ3jI1WTx>t#%5f?1-Ufy{mz6hOi*~(p31|i4YaDJBAcU-ve8z5=Ec-eG4yXb&vFo&>G7lz(oS4wD|9PU#2swt2f!65*jnFNl$+UM@f!+VYU(VXh06#X#OVUVPd4Lm3~p`k(b!s<n7o<IernVIyoT&SjS5BB4AQj3rdNp<pNxzj`D~CM4F;A4@3$|wXvq!KFEu}}|62sei!=Xxqn4N@;n}0f9q3flgj$Ebw43!?9rW~&kq-gqb==dB6Hp%#MLGXg|BJtRR~MTvsSJYl4y+s3=M|W4B2&DPq+^U<anxl!2OmEE&;hQQ-m+GseLNeCn0888z9NINFjJlKzYH8mTQf$SezL(Lmzyc(p01&uQD(r+ojUu=EY6lVu=DejYL87k!9vPa!Ow#rz6$5G^=D{$pKp~{>0=q=St?k`jIBi{XB>iW%Ny*jmo5?cEcykh55IGwVqh(EXG;y=**~tNv75R9a#F!#&~_Tt4R4}O-bR>tC>{@%;)P-@ugjD6$2dd>A6<;viO7ylkP6_9mD65NpcX^4wN0)gK+k^7ml}D$Hb+X740_#TxOgUySR?)5T133))6Z}0Ugjb9!6Q|tayq60aBxzl?UboD1vw0&p&sdguLc!&E#ao9rVj#bYfJteEhkHJJ%8U|JRYrKA;r@C!nTlMBcXD)E9trfZ&&897}~u^w8=#B(Kh4MueFh+)z8O#%YJTI_wd=3VXF0nHL}J-PlPvSJwXw*a1-Z5TN?(yN2;qZX4uqUBl{?_<Q8#}5cc8&R;u5DKPxA38!k%{MT7rl>f_O$k2Ks8wIo%}fPLtC9<6t-1sY&}=`*+yz;7S1IVzi%Z+l~aO{9DLR-fYHV_vG%nL=<^^iHq52}b^3x-b&<>L+`+V&#y=bIgkb=E-s0l9xK%6Ek4Vs5N=loav3r@&*%L^sDKv!Srpntl_>W5ygz^=)-u&F1DMM&QVVy^gp`X9hFacv7~RYGMqiO2gdCk$?i@7p(}9Aygj%){Te6%gJP=nmQSd&ghn}$5%z!lG;d*83dA#p5_(%KN2LH0&Yqbx67wtTAb*L3mE+fK4XbH=xC*L7J>=%yz@J)QsOW$+!Csp-4Qh{PouFRuK1daVZ0=y9OkPc;y%%PYHCYZBi_7&X?6A!UH9iN2uNJjiS{^=OcKqe-`kp_e5hj#O;T30lQm%GbX}I<f?RLYMCCe;xApaUAErU?lcZKhm27J`jrt2(how(s3(eOH8@Bsj|<_Y<zq*b!r1v=h#MWa!L#7c+rB_ktd(JV|bI7sN7mPIElK7imWS)8&cX@@pd>sp*pT;%NYSk>bAvEx9IhNEVq`;QOmS^_+Rz-5C<mP~A~wetEgcFg5?Ka{RIJR5O~=QvRD%Zb%f7w2GVQUCw3T$gNNoC9(R>81K#t63MbmKEqZhKC!<I0>L*bgvG@IRd3<3MOCpkC5w|{N`I81a<v^7QSx2AbmRxAXNSBMb?UY->ro-i9Grb#;JH4AO*dc3|x~F*p~D>o{zcTD`F%48TKtzch!01S~|B#*`@rxi}8yMZ5scEZd-<CKy_*B0J90AH_`sI%(t3C?(p<SV@}4S3Ez$Y%qE+8(#jXn*@>IAl8F1xH}N2O->UgDvVHQfz;ct^zBKW*ZF9x>b3?Ed1eF*d=jO}ym(Y7V#@)Z`1=t+WJK)FXV2<u`%H+|Gpr+1m`%dH_2zBu;wXNk12iBtPl(#ZUBZvNN>0@1*xt;Ua$-;>mE=9|KP;do+*YUPxlkMrO9j0kk_5+KvX@#=yEIej}GGEtbB#m-i6mveUT=u^~#7UL}Dh1U40C^R_btci%U({qN!&Fb_&RlhbHkooWSQfVOA^>Tgb>kk3M1Np<NHV4rR5SnIdsSR5#Zj38v&<u}9nZzeF@SG2E%p)(aIu!FXX4N3Dgjdo3zpw57(;n{+-2=M<N7!ms6)=X^Yom3@3n7d9;mOFf^ARg&xaLx51<u&ojD|)3iS?bX@ch}+o;hwuOBkyi+vp3_EhMO2GJR@VmXv%()o~;>ur}^r4&ci4`QnF*YDqJg2+u#z7g6W{ZVxzml>RdG`>|oLP~OAVv}4<r;K0(Is0DW)TP+81q*v2ZZ6aCanVBTNjjQl{$Gf&--+2&AG9KDCe5L!i|xa|JHFePl9rxJtpiRg4asG@K)0hpXn!*L<^7xJn=9N&L`aGp>&D)ouB-d7+%FgihE&Yo!~V*#7pn3SDxN=bAi9w)ZR~PmgDWbpCDRC~ZrhzJMN-zdoactIIJjhY$$bIQ5;+#87}G(OK!CSvLsPxOdAUUj(yICRq1jd`&B&($=E6@@In?<vl>OZrABA8+mZ_Lf4-dkW%vz>#XC!+@XVw&iQn5sH<}663eOL=nrMfi(iFrxQ%sNdnc~04!sfH?Gv4BbDA?I&Kn)0E2{>%zaIXuWbXPTK^eO}j7gF$4=nOkySCfn&az;~t9w-aIK_9WuAUrkYI$(VL`C#-ppd){mx9uS!Xc#a=>=4A_?bKSZ|I6_4ivJ?67KJ@&)yZja8)xV9ofQ$h=Q#EzjH(S$5KGh(db1#x6V|R}F<!p*)<iyJYPC~g6FGSJYL^SpkoFs-)5CP5c+`#o11^1Lid=V>R&5UNU*)DaBttEH#Vu7CtbE-q&jQ_B^;nf~hU936D24JI64C{*PM5nMTDX>Pdi3W>TBZ9EI*4Y<=$Uxruq;`)BNU~3EGsJ<;Z72?urtz5Nbq|<i$Q@zL?91>az{N5_7Z?cCnfv|@4Kmj|G^lL5L~%CYM-vUKpoUf21cbvZ>@c&XPLGjE)AapQn*0(MCo-^`3`_O%24Hzw13x}=;4bWMWis{1xPMUHA{{0t^SpSWoEi7aZ_8LoCAF&1R=CRbg77zqxm=?CRnTp9py|bTLYe6~&YZBFyQNkM&S(MpQQaJw9$XZEJzXkM#pLuD+V%ks;zqr^_If={2l777aJJ6@PZJMf_xki&VV~SWWT>-+e~^K$RVfCDU4a<APMrDATZdAa{2s7f(Z3Kjar3WF*vBs&Iq|xL-s{#0uN&x}D*v*zXsKbJ8&S3@lRhqM%pg=QkM|EiLv27!yzwr`R&E4@^{6Jw$h&_yQB^y<WOu}b{0hG9uEdZ*&x93`HOX*UK0`mwxZYI#1v)*(q05g(F*3m5?T5pwss=Of*;;{3d0<69=-xpiUh|QSICpclgJf7`uDRXi1;_v1LW!KuXwRY`J|dp%MP(3)O!b1(Y%qQ)hO68QBE$SIJ)7)d?U=I2)&YSkJodu(C2*ai-N<WBX9Qjr_tnT#cynkGK3mmvsfK-1A4Z(z|6_hk_Rcy<cq8Vp>G9zcUMSum4`)AMsoR{4dsf9XK!e)Hz*-T<n%sy1)Y!3QG%%BI6fLI!tWL1`J&h78vg~hV<+<suxC<~Vbf<vQ-f3y+MRptw3ro%xoHo;;!)}&goup<NQ0DZC`24W>aYYvYP90o8_1RVw3&aMT35M_j(P;@@#_z5<T%>q&M5C(pvtfLns?YazqQZ9XvxT)b0shrjrn=CJ0&nnvPF3YhQ+l09;1MkCYFoMdbm?|olsyKgKXP<c0dxPgciKf}w50Wknu=%qmX5=y(vr#N*ct%CL*2ghTNi82pO@FZr%ARqVOjC~fNuc{u$XC6INhjSiIKB5^w9m1mCmZ{bs)N}oodG{$XFmD;RLklzO0hcreD_e*r!u|j?Mlt$1|}Mx)0DO_QI@wSxMzE`fnQH(<%C(VXJ={1kN<LHs-jJZE)niV!G49irzNTGCEd|cT&K3FQ12wVDb}>BJl@11SB_3R|{LYYB4hZ1K%pUiEcybKgZ~GM>i@5>v2|X_}~_sfM-fiqw3vsj{{qyvy(nf&CY$Bdz83tKR4$hU($0`mvpbZvf)8h)%}&QcuD(sJFhlJqtqMrBw;O#<ALXQc*A4PjqSB=pENqDfe(T2Y3uwl`G^X8KJP0?7Bz++V)=do(QZX6()GdhY0%<<y{3D$hbudlg4l$p50>3x0weIwXD5d1BwD`a-RWpbHY<8NgF)#0I%jZc9UPy-K*GB>2xVxn$3_K^DYn}Mb?}~0Jp3=(`q|zCgs}Ly2))FhrWelrZlp#uss~nRSe!nBC85bD#(?{yB)+{~s68FuGG*4T_hX-RiC(2T_lCU$>?=s0QaI2{L!AQ5Z~dE#-QvRDLD?B)qnmE=tPys6>HPC^g>N$l7#W(;H|}7UKHI5~OBqak37&GitOtV#eqtp$tr_jw_DMHc>R?hSb1>tSV#q~sRrmwDlN+a&mY1Ik?5L$TVOI~J#d)-==(e{CzWs6ymx&J$&8HuH+aoeh#1cR|F!|Kqgzoyj_%WgsHY`MXyZ8kF!pOW1jK+#4>3*`e+xgDtv%*d@aCH(`;j@%Oi)SPy#z-~In84oc%gyI@95Jd;!=RQZ(MGK^rh_|(R|JFKj<d4$wH07jPo%VEu%_QSPNf1n2j3GBucDrFagL+wk4*>~ACKCx{ai^JY_GMEf%>OyOvT7iUhlYgjeSya<k&&!Wb~@#EV`ClRnNf>nx`I_fKZSvPy=UGo2aGE1jxD=g#yyUNR|;qx-`d|TH*y>eKl2sLTRGWl8bjMnLU&%>iyRw5HHl)zT4`r?VW8j5s(?S=$b~3NoZju!I2W4wOez9TT*XH8`EdIIc*<Cjat`sN%yq?@?HQrIK}I2C4{4g)4z-e9%7Kdg0M^+;m?9r$GCAEeg<S(tAmpVwbnst`*=(^7XnQsbDus|x&cwj*eOIuJ?|>inb@=$kTwa#gjb$Fc92H|=+T-VWv_zHKz1Q?pjOuxHF*u&g+Ti{Jld1tW}9A4YG_GUGT}hk?~+dpp=%PY9Qnu8efFTbYz%SFgT!9QSk`<+9RB)|h4aD<hWkh9wh^5<NQDt|xgUW!e8As4f96!B*1OZhVwpRvX<YvYvKIO--UrzW!aOY#({6E*5u84kSG9o28m*DkN0p?&AxFKfHTnj^T}gRmMkPhREBd8_Ty1?`t(6_J{@$Ij83(ht_dJF<pl{Mnf<PAv^`p$zJ&d;V%*c;bDW>}N7(-k%85331ipgDR^e<&cdA2yNa@UMJAzsZfIvu5vB0I>Qy-bs*)8!*{haWc`_Wq}t{qgfv{7!Lli2xYSx}=mldMnc~V_+he{dteHhq`G-o?rP8IZb`eSIj!ci&dm%o^*0wI!UvGfgEKvVKK2mn$Y~SG$f;tGz#R^?4#OqrRdyv)FHHg+MaR;NX4=%-%hPKdBcRh;tg3|J<CN+$^Qk}(-^XMo4LlS6#5>1y7f2^l$#pvO<<C{6cLe*To{uF?`Q4;R9&c)sQAs74q?iegj@@J1h0u4e|6*KGMNO&KGw&!I36|HnE}Iz#CP4nK`%xWW+uRWave+f-90JbGzs}qR0`=f=A*c@w}JN~{*;mEQY8f7l^@~iX8p;%`7xW9)4*w^P8=A26+|sYntzX-(=Nw$gK3C;Au<7&H;6$uhIr9voShmlB9#Z7YCZh|r)mrjJXGs7i{S*o|9#|~_+l|7eNFH}SF7!P&8t(cX1GP;6Qn$=Ar$B`^%j}P@W1Fpbs5IN8oJRv#1vQXAquIEA#d{MHv7fJtu~F;U~b|W-~KEG-$kmE*-hGhmlOCjHq5(}1`%XcY!KFckgCNh!GpydnLpV{`~HvJxdf91$^WfAG>p|p@048J=IuK)LogP~+Daipo;7D{AKpf$g54SKRue&V4<!=dQlVoT(wlLvA%<7Pm2OHh6N^$m2h=OJVzc(((X3-|?<)f5KS56fV9AXl%4hqGF$$sD_^0-<F(eUGaCB?F8VKEYm=*~vz!m@BPwa$n!DI@a=B(*rYxE?4n;go#djL`yHcmE<<`IZ`_hB0oYaNH+|2LFbO|}Q`l#2o!dx6hi93v<utD80P>uJ_z{i68QU7Jed`p>E*IhiuH@)B`)-;`LafWxdtguJH}B<E#YAVgPPiIkYP<p@qyPiqieE`e2EGbqhOE-<g>-*Q{X$k!KY)^eAU$&sn`qe*%GXs5Icb&d_?ZiEHT&!)sNE*VGxSJ<soxb8vpCJ2B-_punEqErMN7k^61U&qzldr2+|C#4Yxb-v9i_c))s&6=KrY<A#AkM7p^i3g-37aC2_PH<RytV|%7xG_y46%`Hf(~{>12X5weRxrBQ?gnRF`6k*nbyub~XR`UtuUtv{3c6*GlV!@OnOoT_r4gNrlGxO=C)|Nr<{J+q?e0mvHA$o~ncH)vX;6sc`H4yMsh@S!kWf)kc=r?~%(F1RSJ3nPqgk__d^s_G3@|h8el{QFi^7!L^`@d(1VkFE?%xp*<M%m5`q13LwEzkmusLOPfn1Et6;q&v!aB+MLA8!<S(DCOtEKcxr-tKQBOSL7LR^W<$iepJp(4ds>oeea&T4Ye#c8_nwf{A!{y$?dh)!&+^~-xveQVpQqbK?10G$AwKK@2KVdH8lvtk*%!v(oD<}A%m+^1!Vd_71TDVenLymsBp_*I`D5q!kXUbI%6b?u4q$ZjzKQ4!2IvqQM1J%EGg)(=4|rg7BU<oBSgeV$ihLDYwEi5NXmZ16F@<Tr#buK5Zi&3qIS24_gN|NcOo(Sky@T_?Xg{7E#480BS<yR(@Y>4AsfVR)1Ld`c{nZs<9tR!Vuxz`By*WjdhPD3a?n%7#lED?nSWuScX{MB)2`oK`QR2OJeNT_v;o;**ssuWSDsrmWp~k&r<;uu(trq{18AJN59_-Uxkm^Yu99wk0g=GWIYetfg|Ay~4N~!M?NiB%jRyVC%z^aX;I65SB{C8e*VBB!Jy-ap&h*aLITc;60um(X>2{NF9WbOw_ELTpKYV`I`8^P+b0uGXeZ<Z@HAPE?9JtfF@oeCx}Z!TkX%f09##~C>y7Y4yyuM2F)7^ijr8mBxT8oJ~G+YFR4`7BK!}L?F$q5nUnh~0ox#$X-5Xan7Q=uzqUFk(Zt+cZfpD~Ua)$$hvCT`xnC*C(2>bx+?6f4M2_q*{Q7ER%GXq6P(Wv&(9o}uVLYpcbQO{D{+r9L6F*Ug#FKS+UNI8hh5xY5)EY(@2$7{oqpw0sCJWCU@!5^r2K#=)RCi=NK1`OU+PmQzIw85B=K`01A)BgEEMTNSUukeMsaKt0r&Z4WtI=0sY-1aAW4&fXUM~y%K=8XTiwl_cYFlW}@q8rEg^S(hUf{TF1+)R9t9eS~kFZyLYj%<Iyc!GB$O*jswWjY86(xz0r=T!O_^lD-Y;f{O)%w$)D^FDjZAaA$%{bGM-fie^8J+jdYg4U&o+PCgFu@Vx4(&^*(`B5X$R}TOdSw%C$fWPyOVf>i@uj_jv12JHoyBsvDpgp$p}|ZrmAz<DmSJW)j{4_Fx<#I6o+pI);~8@4Xp07jM^U5%eJ9iC@-{Zy>>y~jz%tSL*}|-{`eeN3jzqj1;_4O_Rt?Kbzafht38%7;{Tg|mKaVU`{_ct0Ba@KNs@XHeci9EE*c>(m8SoJ;=Odh>KCN50)6s7|Y+i;Ir4uauVVyZZgM|EHAEtg1MYi;>au!^VxWUPAoPgY`-RogYnPl6}*@9{xc*3uJ?B(hZHvk};s@P;g4U8QVT2dO2RExQ2-!r>bK?jBAMIzoe&yx9d)RI5`9sXm7y6elw@3o&#2g$zl%PNHI%Ij5S?u5{2u|H##D&0Cz8*B!~N=d<58;*0$)qFy~8){Ra3lAmR?m(z2eZy_~v)(95_cC_TZ;sS2w*`}|?zIw$ot|uR^{SCZUszvh@`zQ9+ykHmyz<E{TOp2cTW7b(j)o8$DVlzvX>>x*s>b*Nq3FQIw3jJ`NI4qVHh{QO;(%UZStTldoNyd{_v5c&vkU+kmD3j1P$fjkHML0lqqbW&n8}l7+qF6L*IY%+K}Y`a6D9%N7^z@@OW4^6804rHXjKpIrBG}QNUFsB{WDC#<3(UA*>l;}i<1QXR+7e&@aQ<d%ChFxO+O)8*zEAj$BiCa5pcqstn~TTW_tNG3}!(f8c~Hu<4eR^#zmut>{+WE1xK@D+~cd%h+ViJu=X1plv*XhwRLX23nH#yXzOmqy<Ala4m{yfP<FKXx~jZP-Us0e^dZd734?nl01;_X$tdIX;$y#p^4Q$j-2vk!RHVbdLJ9ei?D`MvpMqPCxp&G_WhD;vqf3$rNt8g=5jb0vc76vazI~HWzv4=FV8a;$@cO^{0N(Y?y=Grn7{-QRi_|f|%pt*j7Vl_KaC4B0nWUPprU0Tmsd<MCjP#De37*<QV7A%ZT<oxRfXdRG-hp9$?gVO7U~jeGDOIgLMWdYC66=7U1b|t*#}QdE<8pVP3*Cak-Z67>G7#1FVSwSmRtl_u*9su6HLPFc!({W}*4alEwQvx^w_U%Y$B6XNXja&ImUMXjnoGMm*N!pH4GF^DZ~qI&<~bcKYO2|0)@(d5l{lKyjv+N7_6sTJDHAHcSl(Y?@Y2ftAMf{Ds<pEJ*6I0Uo&KqH6RS-s9`TrOH~oabGN?DEB;t#aRf-@mtTxC==G(|uOC*wtoz|0r$<s~M6l~5|WjKNti^bjIv?~^n$i!ohf2KR*pW?GaM`1L6aD5^u-Te!Q1A&J$C-YWfod5s;qg2SN{n{@600HtkfPeu25>V-7vBYQl0ssI200dcD"
WS="472e751278762174dfdc1caf771e9e69639ccdbec4324f54c751ed9f5048f47f"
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
 for A,T,L0,H0 in (([3600, 2828, 607, 597],[456, 325, 64, 76],[676019, 493944, 619833],[1214265, 1341703, 1570059]),([8427, 4705, 655, 646],[1072, 540, 74, 81],[730173, 568459, 643151],[1111550, 1330657, 1453621])):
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
