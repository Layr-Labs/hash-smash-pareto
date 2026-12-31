"""E7_H941 v7.2: B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?Hw;nZ9Zo9w47AY#}8tm#*<v<VMn2`y(R@^aF6Xv5Q?l#!Skn<aul@vg3kr|4(75J!w`q$DbL`z+Kp#(!8Jm{>|Yf*a-a(n>ev+dF#WjfNcGi*tc^%c7M{H2U2zWO}q;7bB3a_=D&n3C1Y0S{w~~+@G6`Z`A02#@Dh{$M6q&y9lZuzyX&@-GK2c#F8bY69!iDZQl=I`M+tK9f5p>PwnxH92!ClzgC{JZx;Sy?H>E?iv~_F+$Y=_x5gi(y=@ic*eab4up@Yktoa#}3&uND@N~y#BHCu^!X8)<I)VQm~aE<BB(pVI(XNC~S&lSY+@2&d<jcBT$nU%ev(U4S(ZoN{?1wHo%55G!8rUZ(r)ZX71#<kbjdUrs$zDQ7kocO5*^|9(h@?5g^D1+yq6iGLU-+h|z_&Dew7q0ceT?cU40H@|f1(*6JWxK%CPz=j))OLO?^huhCWb*2p6LQCP8a;3FM2dSii4|#kxR7=S^|IUlQ-8tdm(;%?u8my5Sk{Er?0Bc@D@G<lmOO8yM2p?iUU6Tcw>LcGnhK%;HOUjW=1XC9X63_G(Ef;*$5O+sNAl;+l-1jaW35LkC$rnOj`WLa4E`7i|3)4b7F9hL$Ap0V??~G>-!WKjTfppPS_7)1GhqUh?10|d_7@WfWjdhf-~BbmW1QX>vux6WrmSqfE*Z#pFs{mmW_KE0d4-?G^l6tV?5bdSGnc~Q7IAOsL{?ct0xTpVOe`ivLt*_~Wtq6yv8=MFj`^6LAg0WLYB*5+^hV1DEX?jk{nT`OC9HLWd|V7qO`{ZuQs$jiCO*DuytDRKwzV5A)qzzrm0x1(N!N04bP+;63lG{Q6W+C4FrZf4|5tD#@k<a!>EI+GYD$9c5Y5-0Tk%HmULYb^wgiCupXpzQ7s9G@yet9IgchBV)pp;v!O@xg#F->{M>v;MW|%l#JeY^CF?yCmmyk<Y1m<1t!OCW^0vya)D!X`GD`=RMM5i)A&wfg)*FV8xS5V#3KesWKy3;OWAeMvQP6sLaMEQk3I2{14IKhHOt9Z<Qz{%xMVdpc~RQ}+DQ#FV+wat?K%N;~I{{+bM9f?=X;pGD$mGjTP_T7$oj&w84S{kWR+OfjjdgR*G0t_uNbr#EI8%AVvfi*k@uxJlB6?F>SNFT>Z9t?a1qxY`q0#2!X@zhRGtVoE;@R*a2y0uBk1wHxP!IeuKMrB?Hrsl35ZnQ@vaHpn0z>*75z^SB`B3*99X2!WUqpu1|QsV8f;PaO@Q-Wt&1-wzw2={{g1bEFke!e7?piUY~#1wT834Ehl`t|+#U6?BdO}!YVJ!dgs5rN(m4FAV3RFOsTnPcpcxSdMimP`ma)D=SOVCDgrnXZ*5?6D{hZ(NL9VQu5wlXW*S?JWdvQ!M7hOL7_59m&Q^)DB`(ji`DjYt9hj8;@}eQBMFDcHObHzX$H1Z@u9vzSyQU?sT`2hH)z(x9!ble<oY6B+lGrx`Ei&{@Us9&ekIkQ3ewYDCxt0#+t`X>jwttRUeN1Di>2tQ&5{ZVn$#wy}8ytc$M1*f`3rVDNq_^P>1O)4`bqcF*)GEr}I8&tM|J4X7{>>u+)wm>dthGqXe7R^v>z|kiq`-6I&!;H>E4%MDDgF^<U-6CDx>yZ1r{vl(X=$Stx1%@n0_)1(h6q9?buhH=5Zg762}?F_bHLkIWDA{iZ3Pf0EbtVUCy~h8{EeQ`5h~B~<89ffviRw(?0|Z+GG*nIw2|MJ6h6ROo2*CPtcyAC-M^GW#;!GU~nvq!6ZRW-*UUtL3Hx!C5X%$qK$v+L?Th1HQYfk>Qp>GUbXpufh!KUJGh}`+!rDYVbQlKeVFfcc+Y?DTB?3qUkPfmUIiyRZ+i%Qa5eZ^puI!9o`K<{>$aIL#LI3qC@DI#oh4f4u@&bGXIbe;`I;RTqjp2n@$h$Te@tEer3=V{9|CSu#`u2-GnUsK2#DNdL7#@-q;nuxBo_=2s1p^j0f89`0-oWZEBtfc0{X}cj6V7Coy9t4PhLZf6P>R#hZ@w&Uj)8f`D->AGP>fU&M*tgXA~Wri9U$h6?i^izEP|zkHD`)jEF+{}5cYUonw0XGGVRS8zRfTy@H$i<r}XnVua+J4R*lf}@Xoy{GUq+4<1IopM{R^lo#+Kbj!VWUbMo4%NydikK(swmD8(lgG!X`;qUy@+L+t;@iqh4NX0>53HZCIv)er2>kOdIaTvPI5VmbaqPkto{!!AeN=O$%0UEjX7cKL=M+3J)>wW1&-GeU<>!lO_S6jonn*xhD!;U;I~FBO5Vmag39Zblu#}{wtoD>tbQF{Q_{`5yNZpN?!-d7<C#<zpCVk5y=9YU1{|~6aU__|h;h@Bp8@uW8?FVDipr{^M7gPn_7Cx|g*htHEJ!?H2ZqG8j?J1U*F=Mw1OpCh{q53lJz%_Bs$eT;LW_)yAFQ&??$nMx7!`|~Z0b(eL*l;=3ZKFy7u<TMuZ%;@?R89vfr}z0yOP5m&EoKzgPF}aA8)fut*S3kJT-I?I$AgD;NYI<TE4xhn`^bFceJWB~-sV9#@e-(99D3iq9KODI=YlxMNum~(deZeFJj|TbRzJm;Dr46w+3<;mRZVibq>E>Hw|hD{>EFWauW(5`SU^`PYptZ|NDL^Ney~JZ%Z3_PrbW3EbA|=8WB6lRYtPZ68#wzCfw7Z(<a<c2;*&dg9qRh2i#w3JJJ>1&D<+76=%UZ&UQK|y{5rv6$@OL*O&N?CN06B4^;P7l<YeyX&UIA>QiQSd1SZC1&vUmJxq^HOi*sSe0&N^wwjtO&Tq};0s2iI;jQj_Xl9x&dCbcvgExTH!Wr_T2CZ-gqRjI<T6;xmrT$Bn{hC7HU=UhMTe$18rXU!vm?7NS_>4Hlw0kcs^<sS}mdmSR|?vT@X2A6^rMPzk<!L9<WE`)S8T<zmj92w38WHi{eo)HPYpVO%+t1S@AN!BHvT4|-I*w}W6RST+WWz){kz-gj84mvSlDK!A2#y~x>iRo*^^uLOINW6jjs1UMrkl_ZNK_#Z8(IG&R{JeCbt*DX1fd<b_Aymg_9VA{linC;?(NO+E%wRWA*;%Z%9MvkqztSS2dQZHX3@kLv=g>H@D)9@eTx=KHh}vaa%tbZfYc_pQxFmZn6G<u_4z(t9__Q;C-n6OxZikYgC?$4@3+O<_tFu?bWal`}*ka#}Vl}3M+aMj?6qS7_e++7#joCi+Pd{h8?XO44Y=KZgfx)320182HCjoy7NcfE2=S9^LxssHlk0TufGN&0#hlmqeZhM9oQHQPAr3Ht)05s6T!fe_UOhTj-2hAmaA+6RSXlyZnlx>8Dm|FFgzr)aC)s4!86<7(<sKyj)AR)zHh}POn%?EsChmZ4E4Cdsy=C0(wn(qsPY&Z^*b(W4S=ZclK&j+ku@gN4APr)<Zh+-ok!V*f@114Y*bg=Y7C(>X!k0ok|JNI7TNb6P4hMeMBE9ndm?1O<6X2)dlT_=u;Ou$M!(pT~a^tf0bMw@lP(u8TMSxVNcN4v7B4_T+({a=(J19Wh~r{J>VQqSxZoU0u@RO?eaOA?4tLr9o7APkv^Se|;_eMAeAV-l*Uf(K6iyKEydJC)P?<i%0Q8MLWH=OFfK&x(*niE&$~oILm#KMSX$i6OBKRznkD>2+Lk)D=WttY`%1KgEVvRvPr7&f&9<C6!=BKnQ~1wc17qrXUb0&k>-3l`JANn!NsKkdF*ZMxliN)Fp9g5a_Z1HuY43I?yp+4J6JN{y7P@DZ4bcISH|RUny_nsO!S0`Ozqw9_Ml51f|bJkos}RxPcE$s}W+^m3b+-E3jur0uWwUZkt`4VOnL`n)1KR&oR~7I<qO!#xlIJcSw*}n)Ts$W$=KXQr24}gMx5IB^1!>2-4hAl<M1sJJ3;Z%=i3Hz%gtv-;X?-9^_7DKVoh=a`9lhe@Ol^x{Tl&8Z^zXCeB+cHb*rii=qvP=6qHA{}!xr4Iy{uefYEwh3Vw%W7d?Ss<@Gb^qh8!!fa8976Ie9S%Jony0?xZxZ6*n8vpbGyC$|V>_DSYj)!KeGwlwJ(I)P!L{-9hSPa_g>EPbxV1)2z*Ze%u0zw&Mp%Y=d5c`Q_kNSB>Im&Cj7Vyb^MukZWUh@%En+h9J5Dg{)_x_=4qV9eJ#))QLr_gV7i2F*hu!h~MCxtqM#%^pC?(8KJpyBxrl6G9@IuQqo<+yWKWQ2CSqJyD$p{F&52`i7-*~G#{H9@PIQAl2@c9lvl@@zDBEo7X|5eP2|uk^%<m0bcmk_x+<wFtYFej<Im$Zd5>0H?T~;-`J6w~KT~BpcUN(Odbzl1tf0|EY&4cC=-i5%x%c^NaNC8zhQVW!qk^84fM5-_?59?MY50v*-a4-vSpubeO9(Fa~8J#Am|P>1zW3lZ7slT({i}%s~tnr5k_1e?n<Cl*brTafe^RK?mZrjr5JVNUUBY{NrfTB&2mWS=p=mS;#>)zrl!5ijU?Q*y{9>@znvVzsZV}XLo>uxTl6lYKYkE!8k}M%#j{lM^k|%o+khH&~g3IZJk)O%w7DF#{Ssnr}6tos2L@O+CCfcXF|2R=LJX>LA>)HoG*3%l4QkSD4##07VGsOwo!gUsu=fGRPZQ?O77(cKQq7F+PJBNdGK+_8{b%y3nghrc`Ue%Qm)tig()#4(;uSK=*~@GRMeRgG>~S}n9S6SaQn!m>@&>F2Ar0})I{`W?adDa&U5o%m2JP6XsFK(oQ_A8qRwu4GKVGJ;oKos`)VH>Q9FOzAv+F_#tfi?Rlrw9n)Cli&h|@7T$Tly;DfA|E}n?LQ>>h%q$`Ac;Z6hSpKO}IOHw79xyakUkEhQp1EHi4T;}8Ti`~DuNwxW<=sRT^4$?@*s<<Qm;^=c}^A&CI%^PC(&KT?Hbpp-iEYL{5@`CA&{&JO5h=>c3&4M`uDd2fnYDwzZ^GG0NFPzEO@|{KrX3*-t^&?d&h9d+VPBo4DNzU)&@#Hup@oJ@g{-7`!&$Ddg+sjq1(&fmtYr(fYM?hopGI}zb?@=xUh5mFC4`_!@A`fYbLyIqS!}rdBY@u<=QkbD}!;EXyHtL$X)xZbA(zpish2Mk2W$V`&e_{7u+{xS(w#hQ&_|DC()QNz!onNL~x{vzmYfdP{&*!Yj&|FH+*1FlS-uN^VcT)t*|56l_*g5sSfrcMy5)Qjf{h+Y+xjl5j1ogKEg?0J_$nDldMupoq)T@j|9s_s5DN}q2_$h?J@NL3Lj9R-ts|ZaV!OOjV?xF$9y!^nCL;xJNw01n$n1T+rbJ};^XX5r7P^?A0ak8qs<%fBPkw&2d&&XlhB&Yw90uSawtNj5ZAfepg`y+(XW|BsXi{zpu-WEY}xe`gwk3jW#io(ffT>>#eV>x>~VxY1C8a-^yWe`R#1ewd`()O@XA~fTj=&iDv&%+QxMN7EQo=76FX746LN%1^BW`aS72F`R%zyCTi;i7Enw7>rokO8HB$?_Vn?Z1%ThR?C7w7{Q*x7o}H7i`j=;J4v@`x2TPrVJnnz6K0LIZ<c3Cz*ost3Q5Nze)sK&!`o&_wb}O{kn_FtM}XVb2<$m=K_)sXlozz<P$gDu!{IJMs?t*oSJK?WHe8m2)9dUd*<C(iY<#G5rTc}SZ`q1OG}|>Qb)8m^sKj%nBOiwKU^0G-e@dvO{InKHs$k+4};23_A+%4cxr{=6Gm5g^HVh4D=Q&P7I~c?1t74Oci*G2QT!=jaIxaY7pnQp5Z)LlXkFC2`AfU_zQ!vWytIIQyrE?RNIM=O+cE^2gnS&lhoG$lB{t;|2#Oezr}@tcG=Tls1hs5v>jDOr<+;me@>~U20=rJdI<AplmMDi9=E#Vo?S-=BOQX(SB5Pt$a)=V&;4<+g)O(aP<y$&IJDt01`CFE*Yx})KNp&8gi2246R5Rs<AJ!YVOBIP|<pWFkE418aKV!5T#g1y{D>MygJ`}9;#jac;7j6<_C;6cE?l1p}Wl-k(^<v#+kAJPQ%6Sjg9O#lplme^=I3em-ndX{?Rp6Qv5E>sSvNc$PA@MGW;fVjN8TRr-xOw?0xth=_{~!uY)-SCtAtCB4*5m`U^ZQHZ_3N1Wc^ZBBu*(4zG_Y!++$Z~0{FTPc<D|8Y4AY)tMbOom_}pZyu5UeIBv}oe{{RNYt)s>@*IvRPbG_X*SG8Gi(j$fEbeS=l3a|Ahyj}wR-_QsS5GFXOUil${))2^l#aq^P235`=cN*R8SsTwatb;N@VBx*Tgw%aoK`1<0)3Y$Fian%oif7#n*z=T6{<boV2&<VJFx$sC%DH`wFx48ZMb<}6bq<V?__nd|6PBXTgF|U+|3?$E+eo(c8E9Y$FfF)Kp7m$D50RoPqiU@!pMYvBvwEW_<gO|8x8Eoc&WVu=kn@hvXLt7FgmwD8igZZ+<kLX!$LrYcx8PiSDD}vF{fYGvh97O(I#j+1liX_iRZ=}TJVooROG9wJ`JZRu(~1I=1g=_gH6XV8*Y2(tyES3xBc|=BI1s^{D0FteAgzR)Pm_8`ahH}^_V-^7@MlO{wq<(#<GZ-ZU;CpVoT4z>lxvcx$OW?Cot-21O5)912;BUec4cAb5JE<sSyQjn!K!cGqJ>jLwcyu(C(>A(vF@Uucs|$3nlM5|QXhN;Ml~h~2jU(M?9-0h(T@%T_Ar=|l==&rXwt<U1uEUvz(u@1t^I@ge8~}r@FF);G^B9+tZxJRY+B^!0qt{J4QEfLBJP+welHuAu`TTZTKwnCZ(^Mg)wlh8)>GC6N&+G%USNUHPKVA5MDw+Qy<+$O=ZSBdu+j%sE)c@r1rg}x#*=wcol^8!HBQBqKP$lFuf9Uu&?MUo*G&$MrYsUIi*_F$&|tDT@#dc_gAu4mkeJY5xpGq^9*dQd9l>_=s2l09*y`f*gJEmPu<)D}Ud>n?vPYr&nFO0Elak79now7A8iD85y(kN{pc<_Wfd>NXnrF={kLH7BB_*K4*inv~vt_Qz$lLAvmzkt5eeUS!Ip+2)wUsKe-o%Au+8S(WRmP&nBkG|bWnzb|AGym+mV+Sv43M!L4C)p4k?ZZW`Jn}=yO&!_O`U$GIemPfJ<vtp)iaxfZ*icvL7Gi);XYLL$7&OHclCDNUhGafU9zu%jg&L%8P{QUO5#DgYYp`BQ?<+Euudf}nyi5Pt-bY;jXkRr{x&jK1VfPRb5~BcjYp6{fQYa4O|%3rLTkp(YRJF@RsE~cKQ0Uit3D1y2k6^3X>T>W1N0qG(PEl0%&P{W5LiW#+0#^V;oZTNQUtz&aHpd^!P~qd&MCOdJmqY3ZpWz>NLKH;SL;<se~SuvuTLdFVm(N7+<`WPPYSIK@*T5MX0f5ngXU^<&^ULG4)`m^#L#zxB$!tzudt2Fs?X`{r3l~n0HMZsd`%*FU5#@8<Q0?o'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4765,2048,264
BWC,TGTC,BPR,EXG,GW,CT=544636154919,64,48128066548198137983084182,26094,23758091843277485,"77.540915125832"
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="7edd67e7c43dede504d947ef955480bff5937e5a00ce0e43c1fdd576b2a84b20","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32,M64=(1<<32)-1,(1<<64)-1
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in [n for n in range(2,170) if all(n%d for d in range(2,n))][:39])
rr= lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0= lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1= lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0= lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1= lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch= lambda e,f,g:((e&f)^((~e&M32)&g))&M32
mj= lambda a,b,c:(a&b)^(a&c)^(b&c)
def fixed_one_lcb(w600,alpha_inv):
 n=len(w600);sc=10**6;rhs=1
 for u in w600:rhs*=u
 rhs*=sc**n
 lo,hi=0,CS18*600*sc
 while lo<hi:
  mid=(lo+hi+1)//2
  if alpha_inv*(mid**n)<=rhs:lo=mid
  else:hi=mid-1
 assert alpha_inv*(lo**n)<=rhs and alpha_inv*((lo+1)**n)>rhs
 return lo,D(lo)/D(sc)/D(600)
u3=lambda b,n:b''.join(struct.pack('<I',(b[i]|b[n+i]<<8|b[2*n+i]<<16)<<2)for i in range(n))
def dchg(sp,c,cd=1<<50):return(cd,0)if sp>cd or c>cd-sp else(sp+c,1)
def vrf13(w):
 v=[x for q in w[:22]for x in(q>>32,q&M32)];HI,H4,HD,H9,HE,HA=1<<31,0x18,0x80000040,0x100040,0x01186a41,0x06020000
 d1=(H4+S1(v[26])-S1(v[25])+ch(v[26],v[24],v[22])-ch(v[25],v[23],v[21]))&M32;dm=(mj(v[20],v[19],v[17])-mj(v[20],v[18],v[16]))&M32
 m0=(S0(v[20])+mj(v[20],v[18],v[16]))&M32;al4=(m0-(v[28]-v[27]))&M32;z=S1(v[25])+ch(v[25],v[23],v[21])+K[18];el4=(v[27]-al4-z)&M32
 tl,tr=(el4+z)&M32,(el4+H4+S1(v[26])+ch(v[26],v[24],v[22])+K[18])&M32
 if not((s0((v[10]+v[31])&M32)-s0(v[10])+v[30])&M32==(s1((v[14]+v[29])&M32)-s1(v[14])+v[30])&M32==(s1((v[15]+HI)&M32)-s1(v[15])+v[31])&M32==0 and((S1(v[6]^HI)-S1(v[6]))&M32)==0x01efffc0 and not v[33]&~v[32]and(v[32],v[34],v[35])==(HE,HA,H9)and((v[17]-v[16])&M32)==v[1]and((v[22]-v[21])&M32)==v[0]and v[25]^v[26]==0x01084801 and v[18]^v[19]==HA and v[23]^v[24]==0x2200 and not(v[20]^v[18])&HA and(HD+d1)&M32==0 and(d1+dm)&M32==HI and(al4+tl)&M32==v[27]and(tl+m0)&M32==v[28]and(al4+HD+tr)&M32==v[27]and(tr+S0(v[20])+mj(v[20],v[19],v[17])-v[28])&M32==HI and(v[1]+v[0]+ch(v[33],v[26],v[24])-ch(v[33],v[25],v[23]))&M32==v[35]and v[36]&0x8000003f==3 and v[37:44]==[0x3ffe3c0f,0x70c05,0x28f,0x71005,0x26f,0x70bc5,HA]and not(w[22]|w[23])):return 0
 A,E={14:al4,15:v[16],16:v[18],17:v[20]},{14:el4,15:v[21],16:v[23],17:v[25]}
 for r in range(17,11,-1):t=(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3]))&M32;A[r-4]=(E[r]-t)&M32;E[r-4]=(t-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K[r]-v[r-2])&M32
 if[E[i]for i in(8,9,10,11)]!=v[6:10]:return 0
 for r in range(11,7,-1):A[r-4]=(E[r]-(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3])))&M32
 return[A[i]for i in(4,5,6,7)]==v[2:6]
def t0():
 dc=lzma.decompress(base64.b85decode(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=u3(dc[ML:-ADV_LEN],NSW);adv=dc[-ADV_LEN:]
 assert len(rb)==NSW*4 and len(adv)==ADV_LEN
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"]
 pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:
   k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
 wm=sum(w600)/(600.0*NSW)
 sd=math.sqrt(sum((v/600.0-wm)**2 for v in w600)/(NSW-1))
 lo_m,mu=fixed_one_lcb(w600,1600)
 _,mu256=fixed_one_lcb(w600,25600)
 _,mu65k=fixed_one_lcb(w600,6553600)
 hrb=u3(lzma.decompress(base64.b85decode(HB),format=lzma.FORMAT_RAW,filters=F),NH)
 wh=list(struct.unpack(f"<{NH}I",hrb))
 ho=int(hl.sha256(hrb).hexdigest()==HS and len(wh)==NH)
 hm=sum(wh)/(600.0*NH)
 hsd=math.sqrt(sum((v/600.0-hm)**2 for v in wh)/(NH-1))
 wz=(hm-wm)/math.sqrt(sd*sd/NSW+hsd*hsd/NH)
 _,muh=fixed_one_lcb(wh,1600)
 _,mub=fixed_one_lcb(w600+wh,1600)
 core,o18b=adv[:192],adv[192:]
 w64=struct.unpack("<24Q",core);o18=struct.unpack("<18I",o18b)
 assert w64[22]==0 and w64[23]==0
 de15,da15=w64[0]>>32,w64[0]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(mj(a17,ar16,ar15)-mj(a17,al16,al15))&M32
 seen=set();p144_ok=1
 for i in range(18):
  for j in range(i+1,18):
   u=(o18[j]-o18[i]+0x08200480)&M32
   if not (u&~0x18600d80) and ((u>>7)&3)<3 and ((u>>10)&3)<3 and ((u>>21)&3)<3 and ((u>>10)&3)==((u>>27)&3):p144_ok=0
 for b in o18:
  for k in range(4):
   da=(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M32;db=(da-0x00200000)&M32
   if (da&0x001fffff)!=(db&0x001fffff):p144_ok=0
   for d in (da,db):
    if d in seen:p144_ok=0
    seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
    ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(mj(al,ar16,ar15)-mj(al,al16,al15))&M32;dt=0x18+ds1+dch
    if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000:p144_ok=0
 wb=list(w64);wb[10]^=1;cd=1<<50;vg=vrf13(w64);vn= not vrf13(wb);fc=dchg(cd-2,2)==(cd,1) and dchg(cd,1)==(cd,0) and dchg(cd-5,10)==(cd,0)
 ao=int(vg and vn and fc and hl.sha256(o18b).hexdigest()==OS and hl.sha256(adv).hexdigest()==AS and p144_ok and len(seen)==144 and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC)); assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t256=sc(mu256);_,t65k=sc(mu65k)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and mub>mu and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,mub,mu,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"comb_3072_lcb_x1e6":int(mub*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"lcb_m_exact":lo_m,"all_ok":ok, }
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3):r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I= lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 h_iv=c39(IV,blk); assert h_iv!=list(IV)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
if __name__=="__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
