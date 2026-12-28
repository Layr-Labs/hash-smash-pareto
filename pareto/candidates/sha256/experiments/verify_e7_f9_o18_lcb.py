"""E7_H941 v2 (f:9 ALL, O=18 P=72 K17=144): 122-site ledger -> B_win, 2048 raw w600 exact-integer fixed-one LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D, ROUND_CEILING as RC, getcontext as gc
import base64, hashlib as hl, json, lzma, math, struct, sys
gc().prec = 120
F = [{"id": lzma.FILTER_LZMA1, "lc": 0, "lp": 0, "pb": 0}]
DB = '06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|h__(2YAZ?UvQuWdNfIV4O7=0>nDc^GIzLiVwa*|FE1Q>$%2CuExzca-7oE2NalUZ|5VMJN8a>K0-YfAEMn|uFt}ijdHXx9YTGNi7aL5f8q+eiq!zkWtIG?aJwGP8O}(lr^fRYN}k?)%(eFH2#1~4BRm5N`Y$E(DP<t(Z@V-4?(oH#GFXn`A_IL+<vcZoJ={slKx0G5TPiczGtk4%?5`)<pq^<d8PL8pZ%TKZzH>k$rv$uSJ`x8z^0;N)pm8Qpq)s~#aI~#41_Gc`x+31EmYT#xD=gzyC3PbnL#vbddetw40;3>g!k9J?vTdLz{%E=5a@Ke}rf%3@nE-9ae6rGJbyu-rASK;P%du{kcaKYTMQJUfxLiP`LM#w#rz=Ohs_$A_)@AvQFD~7uxR3CB1M1uQ)dS`=TFG>kXQZ<)6qmqGmR@dD<G%`5u{A3y|8EBIy^8_7#g_Q~kAy8qEfRkMuKgV_UowIkQ^ijK`xLF9S4d%mFfk<`i=304H(@*8xM~@~551}5aL`(UW)d@@m~7&{bnJjjT&GdJgm7P0agGPKK1y^~h{sI^=)zY5NV1#k=!9n@IZ72S3XvOeto!mGs_JBGVy7Fn(qBP3neLZby*WEwx$I4ob0qkj?i^Iutek4WN@#A)Mz$B`x0bsS<diH&4^JmO48&IKR`Zo`ITi*!@tnQmHbEl->ddO2QANIycQrP8;iJ2C?@_}+!tRsAy6&NpS<eYaeGN}{{omN@sql#h?^bhsELJZNe1Bo)1f-IF-gP_Wd*Ic7A}6)(UP<Nl&Lg84&f$WDMU_m!+&Y$AW&jP6xi~%X*3a7tO8P=z7t`DsK`Mal_-I|#%CbB*rB48&uV1=;9Nw5WM#x5ZPgsPojvc1s3+vat8Q2jqyxGeWe#WQ5uB6=Z&9C+VCHe?ICQ|rytjm(;`@eFRJnj?$+Y=ASS%R*SgF+Tc=1Qh76h0iQ+N(iT)OJ#U9=Tm`dym<~s4W^}TfN}aj#JRIIx>V2{sfG*0p{$)?4-K}=oG}ZGD9S#DrMOIuL;-TLE9+(V<ez=B|1axfxadVo69?-LzCf`sxK}BP6CJt8etMNzcJ(F1fF2V1z=^y(8Q2la-zuM`=Vx*ROOWN|I%aSAaje4f+^$8$9~@-SBNLIPtbs)4>5J=i0u=ZYyWK?nY`Z^uR^^Wg#&#&fR)5X02LyuI5b#^ulAf&El9ZUMUqD(X(q+%(qoa%bKIm<v-R?*$bDSW9OZV}5~DG5Yid#`GinM!mk8dz8pA-#G2M3q<N?@e4>JUSh}<7Ks7y85m&n}wTj+r=rY$w26kkAeyU)U=tWjC8Z8WiUQE*wSUR7Ow&_}$m!18`&7bIUADKHoaZ@-dUs=;sMTGSTca~yK-_L49S!la?Us2{aG4eq`Oj@-tzkyyp#uxum&Sc(|Fqcr`#mcRJ<pm;412vN`gZ=Uwz1OvDcWD5d7a`#0>?avT{1d2xx+gp!8DzB=(ebT9lrBuuOUSi`A0RQGb$!3p=;KWYkeVp_lZ?TRPWzD-R=<fKt?so&OJ@D|HfDyl{do~*NxYcj3_1D$NEAH0QEr2<64tREdeg92<9rW|f_A_4UjED>~1n<x{<AzIgH=0B@gNoOHBA=x{ns6385y)vhnj37<Mn_#g(nk&7B9oH<*W9~~){*S^#|nY?Xkm=lOhJa}I`OTtyA;8WzxXQ{fA6m8ek3TTHyI;2v<p<B#a_nK0{+@T#$;GWH(yB`tq!yRyKex|D7sq6hh}xbdmnc~GF?)Tegn20NtP416xj-W13zlJvIx5E^dfTo?EcHaum>~qDi-WO7ZnV|sD_Ju-lUjHs&p5Y>m<`Mi^h!c>CyCncCTLV;ZbdmxMw&*7WGJmZ<Ms71;BRQ1xhZxY+JJiQIl2AH0~k2G}^2kGaB;)ZJgaX_zF}_a)phnMXc0GHYU~G4z7Mzxl?@WJeiscewFx0=g?`NK9*Z+82RBA<KB~r5aQGH3`y=PW?Yptycd^-H2}3OvAWK@iW1E-wyL49kM%#rXYvJsrr9(eZ`7yeMIord9q<w8!PLP4sMZIlWjkD~3}rwB6LVrdym1qDJ!SBz+39)W(n@Datfp(j6{d!cYF;Qw2H}M4GO#UBPhWYaIW|RWBl427NEv^3LvGy`sF6JO(jo^69b=zn4V70T8qZ=FwdG+|w0L!15Q1U4LhZz?^&~_GpX1e~bl1ff5mj4`^AQxnk~6D`wnHg;fadUd#rS!+FezGSor`O>;lOTuOTd^-bZ-F?&nX!32G9+Hc)UN1Ct0v4zOE>QikpkX*83ng0qvq|H1oi~gDe70P22f=6l|QG<m&#QlhC#yulpJKV>0Mg@z2IXuZS`}H!bANwruzY;UxE2qx$_mn%YoKQ*S`xQ=&8Ky8?4p_vrf+LNMCZx~6}iRxvCrhiWUJ_dvLTqCQflBzCsMj`wNtjq5ykv<KP--rw6BM``W14nWvDCFCXn7zGmI(JOXjxe0>hnDCers~HT=kT0?AJTYoXq+Bk>RFPJXBl^6W1R>yUOVwOT9fWb!;92qH<J4lZeYM4TW5KL(ONSq-K*mEW`%h!8DJKrSM!eR$aKWWK+`F%$P*&$3{45F#n~XaPcAiS7VvuOJ^u{o2o&W2o-zew2NagGO)74SDF>^*U`_1|g#+auY&A-}1B1nkJf*kK_3LRIl%mUqeyKTuD_h7MwLAjh{3ZHQ00nlejKsZvN7t95wF|G!xnLlX(fjemV#BF{;Q;@S6e{w3JoHU0+DP+0dReUgvoe$ND;U6|VqdA5M@vs$+@GY*Q{eX0i_)!3^jC)@-D82<MPv{rU*!#3~0>6RM(7MA`UK54rpYDvKHJfk{zZ{}(dSOfY10F|p7J6b!+0nd?R0jCl2n_F_WCTXP?eE?`b25>JlQ37wpuqS1^tUOJ0|mK$7<MP?GFjC$1oD!oSk7~&H~#Nk$Zc4i^Hsn~CFA6dZJgB9>)Z}G;=e0HLd0J-hU-8bf2aPy))+YFr;_2*n<{=K?E5N@j`*uJViKu6s`k?{Fmvr_fHqoTpT`CaB7|T90tAiNNE~jfLcg3)E6s*RGy#7qkyAuhN{n_ePDKfXq<_#w52d)LJ<K<;7Z03j+_F>Ls2c!|t#ICRLH4!hLl~YJkNjU@Oa={T{X2vQ+g<m_uzOO!_{K&63LHH9U^+e@7Bw4nUmP&A4YM-vN?M6?TX+#H5{Vvb(Z+`hs%!$pN;KS=DObC9IJAg%ezAw?ve>fH5=3#BBl`%zR1j;p+pXN8QH7w>N+QDCzhY5Su<5y542_!|P!-U#4>FY`6KRN2a?Csr^8`+Q)#}+nr*b3DOsW%@+`5}Mb*u@ld&K0u^8u<5!6TNpxo;q{0GHYFHT(n;6i@)R%qbNP$4Z5;?!II8DrL01C{wzqy4?+5#7BsPL;(;#ddR$6;E718(yU&H9k_P&u9dUgep(HYL&BHacHuT<Nh|PL*=^KjUrVM3!b6mnS~CVOh%Z1Eq)Ahne9nv=35-uUZtA=bnOA`JAL>kjwSp&9b;6Kx1qZHrM<7q6E{2=0IJA~aKi$>v!yYO<%C_b)1Su1;St9vDW)xqaHc?Wl{nyo|4J8p%$ifyIX+C23@{w9~#UfC?ZqqKZb81Ur;>CDJOJDpHUo+GjwMcbpbP`L{ShAXP<htWMNXldI%<0-P>B-<sLh;E<tDjb2?K-~fN|bEH^$SKx(~jWSk2o!8M?9$Vp7CLuwOS<fVQC|L$FHIx2M}SGD=IdQxlF}79>R4!@$?pqE&%D_;`4Bpe(*Lo9D3t)MIUvy_Y`MQ1e7CgrT(E5>jI%!s!WxEUYHTXOrb5_Eoe}o!+em>aBtD%o$)31K{Kzry-9>U4=xmA$6>2*AQR2Wz&{RpK>pQT35P#mw}WOGK5?j|)+d?gc%$H*XF3e$on)LTpW!c$+F=ctIMFDSRb{OsJ*=}J1;Ox<k&|_FnqoU#aRrb?kEfO^gmS6YeWweBa6J6Uwwmqfm4eHHH8F5kx%}mQQA#X{E8qo~OG#ZaMtS#4R-21d>b&F58^}I_qaXvccEA<ikWMB%^b>hlrXopP*q{mMYBf!*JBY9r-lkG)PWMdLfpQEsEaflqP{p)Q)E&`gjc>w|+rB~E4rke{@k~c~w^PAWu~0UpT3);i+>q8B^Yms^w@Kea>yvsrKr^{Kb)b8u%z5ZQ0<hvF;>yWZ3f#I*{RZIzahd-Tme)~^=*1FFMHY5?bem!=(hzdgHMEqBrz~7zhGXzb_To<kpVVRv3G$Ylh}b0!{+e5_;bxQrRxU+E!8_Ld>I@2VD?2@Ba=-|*9)DM%{H{_2M<5|4wO*pHRXl+V3{Nx4S1tM-bgDt>AP06{K76S+KGVp5q!>EWjyKy8H+<uy%GEYRc?~MWl5u-Wu_Gibd)og-1jbTtr-#ossLsBgziNAbqjp@KA#O)GZ@jWiSxl3`W-Z|F3iyID&Jdt$br17t(#Ep94$<KYMqGVG$^1>K>aN!6>Oo4~1Vz=@E!Jvem(~k$02YHdham$e1kuJU5Ta{>-en|Bo3+ek=;h?wmwl%p&_5MwK!<GHoOB}PFmo~<({tvCfdb7%B2ZPwrZR90dRi$gwJ)R*uB>Qh%fKn(PW#f=<oR)V8Cd;^a$&bn5Q*>3NTOEq8}Gycz=iLdv5C@l@~$QKQO_z68zhq*(vx1=vU^7e<v*9nN906k>ia7r4&SJ7q37q>L_#|YPr*ON_PqHPexa#)#b{V!q-f?&CU;v8jL(>KPHth4M((F`PG?=`eQPZmnV8*L{xk^d)w&AzY==kb%XNz%q6v+dSZ>fPc-hyEvK*&7_4=yud%rvR?IO*yc-UJvh6-#57)l!uy{en2&7c6>r{~znql31cW_3zcgc3X$*?3$oR~1zM(k3^j+?eeN5ZL3B(4(hkmjwokYk5rZ2uK76DCiPc_KY2R@ghG-NS%(L?V)_WM-1X#nJA6*9(|F&l}KL5t+mLOugo7<YOr(DJYiT&^eZEuHm$lobk-Nl<4m3<LD0*6l6{~H`>gdki)lXiZ#pa7p5T<;+SZq9ANOWdfr;2?<IwID@<V`2V>@U=fHhE$I!4PV^+@-@dJ3*{F4?`czZ#=_7}5_hdB4`X9ww3L+P?bxOTqh^yUd2G1`cLp95T*ALFZf+!oa0dlzTSajW@5N{QLA~ub(IcivVKYagHD2;M}+naV8=e@)YHH?*Su4%QWmsiN~MT<TbQurpHVpsH{SjA$9&eMh0))OOIlc1j)QN?!l=K!hP5@BjWw2ke^%4@lG{muaq?D#n|%8@r6HkYUein@r1i-@VoTw1UEg=&dF@rvAfl6s<BkZIZ!=iYrEy77X%x|@afdU5p^X-JY9Xt-R6oa(~Ez8E0OP%&?q|P>r<GO-=3+=NYAn~PIxuT=e@~en>+u*vh~3&5|4<7J0|3!d!44n!yp`eRI_lG2~+?i_Rk<TRl?1ei$c6dV=X|VSw!8nwuWq--#!V}apb;NcaG_$`H2iwBs&3Wu;Xql9oyFG9wnvp@dRQ7`Cae*Na^EBV}K#zAL1Sag`|m=-a9RrA-EAg-ZI$r_Fj4HKubg*-4>yY$P(pd0z&5H1Irtg{9?-O@Lt8JQ=xKHil{t5JOO^hnRHiW6Hf4SvsHr)*rpt6gC6mmRoRO2*)+al*sR0`6Q3>^k?FXX@xKg&+mrSb>9m<N!31laMYJcwJ*eCqu5ep1cij3qVM})WDNn24HkGOOJ*E#^MqNat+TQ0`63|aKmvCXgg&T*amk>qt^@-55ejEB+RJT)A!RA1w0Cwrs+L;RvxtXrlWxFq*jsejRNm{bT@Ja0`pc{fL1|T*z@X-VlbttRsVa9iQFU+&e`2u*V+M#5fWuZUC$?3fHjZqtvR2uFVB!8;?9*To7G+{bExWtk5OTNtDbA(dmM?fg~{3vBOo)5e$_t?Ob&M2;+w&DFsU5KPfr52^mUXqu_?_>ur0Irr0C9bfk{2j3K;sGc?w}oNDs^8mR$K1t4Hl<`;{?&Xok6}_g*QC^*S`2h`%s9GB3Mn|@K2Xi*rU84-YMyBPa~ST!5|22$q&CKTZ@#Hb3q*B{YO|D8@e=f9fWvj~sTK-8)c91uno?2K1R~}LUcE)cf#MX<+^2%~c5)|MloBq!u&{=I(Yz4-o|v~;i|RBp*l}8^t9>iJE83B<Cf1FEm5wb>(&4Pc5Ef*=%`uq1g+@B8?Aj)%Wja!)YzEA>c$x=f=PS;PojMjPT!MKSc^5;_4jPphZWF3|i_|WVn;(Ekd4Ot@R(m!~y0T?4eqF4<=c))rh4=k21ynJ`WPD2k*?CJW-_AB_k${TkNN~K|Mvv^UtMY%Izo^|a%O`W6ELHLc@D_H$*9}QmJhO}v)+zmj1)^6o;8p~KF?<4!=vzW<X6`#%{k@1?a$TeQ9mWC91I~}?#qi?cPr!ynMTg!XSe=|NJM6jRkM0IZ6)1uPLk%P(UO`D%4m=cUr?_Zu9;8eRfj-L5eNB^@Xg~(KU#d~X52^abDwdS|`CJGsS~auYHrdu#HJ#vI6>o{KDkdihsZ)}a8Fd;XoH1Iw%8P3ab!UsSy`*oya)R^y>^5L)#Q2pa<q#4WP(_TP&mFKvc=1ip@P|PkH>|!kD5>lSXcLT=2?Ts6VLoj1e^_o87^UE8qk0z<tOPgV^4XWF<)#x}mptwG5~6iR%CU?@3)Qf^4wkUt6g^fXe;L-c=XnD0e;J8>fxZwq^fZMFX*vhQ=KCB=7L7-ipoYyya1;sssekHKxkSpzLp{B00EL#Ndc#++qRb9st8MRTaI>C$Ca-#-k-N$6)9O-b!Q@f7R3qkIsa55y@~eq^2n_m`x}T<cfvrRD!?H71B)|8et&@?Xn{IK|8axY14PQQ{g0(Hhu}qndfoZ{QEkLn$PZz*#K$1T42L?@u*NwUA@DFY0&^|uNe>2V_v(}Iw`<cdhdwfw{-H!o@cVDY_5JH7_tO<|C1fJGPCPtmQYX7=1mDuSEZjh$REJ@5OZsw;om`zn)HIJo}!PxVg#G>?h%l2Mgr=s`9wGqw<TmvL+uVH=jGi1rC#zk24LQrO4vbqe1PO{P3N;C0h9kEbwD&gsXoiA57(DMUTqqTZVnZ$1R)AEzloM|dz4cIGfO2y+FGI2hCY@aMDWx{4^jWqz^i?3cjZ6pF1dN!naDbeD?r-eqU$@izRaVOGk4M70rfXKB+O_V1hdvYv>hHS+}hp<8?A+|1!Vs0#I)Xm${h6g9Ch2`{KRH6Y-z`6@>qm66Up)B(1;G>x;?B)n)@rLk2<4^dLXy&=+dfmOaDAoEtSC~fR(RIUz?P(TB1|7}NjN*SV<dv~PR99>SEBb}R>xw|7tN36tnr+VCs`n+}Z8JA@SjLZ&398wREu28=o6^$E+d*LI(4`rbFAV2!qyd}RM4_+%LRY4-%3!1RCW_nSlcfOs5p|r4H1`s1F2P>wMq$tFfUd6LQS(Ok=rXyFmZe0x6CBosxu>M0sNAKThCd*NWrQ6WlOih_m+Y!~F3j&x@I~C)51AK85jo0&CXxU-ZG#@RQPKBul|$7`bM-~3riwBX9QF2F#S%jy0GHvZwH+~V3117U5C&+d;)Q*uRf&3f1d50H28V5r|6l;MFYJAdJ~7Kq6Ygwm8Gm7&ccpwqIt}0*nTkKBQVHe#8_3i?y`D(1V+N>YS_uVVzM&Cna%u3g0Xh%Qn&2Gv>HXkLmzkO?`90KU-`ck)Q@5+gp7Se?yr9^{*M17<)=B3n?UV#ea(6^sTQsW)pd`W-ve8x8VeEW1#buUqi75dL3~xMrU<d{YvdBfUJ0K05Ys;73?>CIqF;6<)++I}FGjW^Tx81In!6$X3Zzjx@q1FUin;R!T<FxDHH*(BZfPy%bAUjmq^t8|rJH;_BXp{*KqZegNXh^{FmG=)u6VWey!&?4&Li)>y)^HUl7BjdzC*u=61;j67wbx2uXU%(<CIn+z2eGtahAeqeMe|EF)<yzxINYTa@}EaoJ4y@)IS=K3B2mI*22?#mtU)<0pPdWpAGOMMjFP85Y|U^52JCx6SmAtX(3iV$4OYy_BCpJZ$H7<mHvf{*%;;ovk}A6#U-Zsq9%Va`#CS;Ncz*)QdBtg<OssJ%JBut$y9;N9z41piV#{+8Bc5Q{O?>ocZ!`~YNh7VG%{O*?Ci<Mm=yJk@F<_kzA@~5q_@F91n=0#=JCMa*n7_j_g+^)v6co;>pM!vt_lESi)1=o=^-{%}==o^Ksy^7EJT*yz7vEXpopbav;`wpwFU?-LzA0doO&Sj?<A?v|?mIPVd7P=EXI$pM=q;<ABVXFye%z~!JAyJG5-^_&MDBBMOynFHPcC`NEx~?UIH8fjc>=o61n(K|7_gNbP@XW<`=~JvQXq%NWX}XRFRA8<V|RN`KZBb6W%q&F8UUp$BL{WwjdCwaG%KlqQN2!AQA3qLRIB>{)tdMuRJHq(HjTO#OhIdPnw<RG63;{TAOGZ7Of0TQiP}f=yV-z$Re11Eiaa5u8SWR1P$uD-nzmJg4kK|Nro%eVC;3R}I-6IBEt9(%sy>s{Ii^<(Q?g8*4HVeCQUy3D0Bmi3#8qSp&<U-d{o};`nU~)eg|4GTMU1dEs!+75Mdf^a%7w~JwvtQuc(+{Wdo)q+E0!dAys2j$W!@CrW56m$o)?45jH~}GteA-CYHY26qEQ-`OxIKo>Mkiu{11ptem{hiMn_f7tzU!%i+54JhFo3f>WhZPZ~?c|kR;`0Mrgtck{skFFp8{Apd*w`%oelINeZy_e*>c?)ZSZW@n)!=3cUt+4;(bsG_>WG8#W~*vnEHB3G^uSSt){RVWK9hI<T!2fIY$LP+yN9L#nQTV-)v0id9oxzW@HiAcg'
ML, NSW, ADV_LEN = 5215, 2048, 264
BWC, TGTC, BPR, EXG, GW, CT = 1013732514909, 64, 233489716147583165329170880, 18013, 15825512739883742, "77.866550526803"
CS18, TAU, OVHI = 40000, "67.736238212045", "67.700293052094"
PS, WS, OS, AS = "b270b1d052d12fc1fd9553cd913db08a42c206c847193c4b2e43571d7e91b859", "23be4df2ace1d2187fa16f7d8b46e609ad2dec70c77fc6ba6eb7bf08ee76298c", "2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97", "2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
    sc = 10 ** 6; rhs = 1
    for u in w600: rhs *= u
    rhs *= sc ** NSW
    lo, hi = 0, CS18 * 600 * sc
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if alpha_inv * (mid ** NSW) <= rhs: lo = mid
        else: hi = mid - 1
    assert alpha_inv * (lo ** NSW) <= rhs and alpha_inv * ((lo + 1) ** NSW) > rhs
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
    g1, t1 = sc(mu); _, t256 = sc(mu256)
    ok = int(po and bw == BWC and wo and ao and ook and g1 == GW and str(t1) == CT and lo_m == 4619516212736)
    assert ok == 1, (po, bw, BWC, wo, ao, ook, g1, GW, str(t1), CT, lo_m)
    return {
        "site_matrix_ok": po, "b_win": bw, "b_win_ok": int(bw == BWC), "n_sw": NSW,
        "w_hat_x1e6": int(round(wm * 10 ** 6)), "w_sd_x1e6": int(round(sd * 10 ** 6)),
        "lcb_m16_x1e6": int(mu * 10 ** 6), "lcb_m_exact": lo_m,
        "s17_o18_p72_ok": p144_ok, "ov_bound_ok": ook, "g_win_ok": int(g1 == GW),
        "time_log2_ok": int(str(t1) == CT), "time_m256_x1e9": int(t256 * 10 ** 9),
        "w600_sha_ok": wo, "adv_sha_ok": ao, "all_ok": ok,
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
