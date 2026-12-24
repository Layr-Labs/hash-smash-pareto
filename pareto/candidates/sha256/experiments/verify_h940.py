"""H940 Hit7_EL8SWAP Arm-C P=16 (K_17=32) + D10/D11 + D21/D24 lowering: 115-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=13200, reused from H939 376af958 by bit-exact equivalence), TAU=-67.703902 b, ov, G_WIN, time_log2, 240B advice + 32-target S17* checks, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="Kl5P^NefBY.HtY]Yw#9eBbKHi$U19s[sE_+],^t])U7~v;79'Gg6Qn0_LpI:pqIlR29;C}^z4HW>RcLc;)d|v!V)zzkr{QxGF/@7:NR{NRjE%0*z2Z+uH-5iDZY;KOjMYOi?8bL6o}=@AU.w1)gU_IaJ?+jF6-6<$4vP.FF+rlVAjGp0<26i-88=p.$Pn}Uc7|tPId_S)bKaMykMNJCQbc@R4m=-i<;(VDf-Ws4'+H{f]!ML9.#5(Bg,cBP&7{b7[5dS12(MbPS9w1v.v$9pSs-T0UV8Ha1wX3J]G^e<MuXl*J,)H9:;$?Ny9K-L=}/?3d>KsX3d;f,(!0?LTD{*@BMGnOHJN6};FSSZCUnbB7j3wf7{ZBx%'&.9e`eH^iFz0Lp!mi=5RllD6yxv/w/z|CyzucKUCXrbs_[h2Jiwr}>!kc9*2FyRZtkB!RQrk3*TPizwMbpUfqkTu<HrA+@{a{E~,?!<CodOhmR#U9%{AZCq4d/N$@IJvpvL%~B0,2;=-#yWkf=`pdiGx=:wZIq1G&W>.@-tTb/xOq8`sP_dS*v3R3F.I`x;]H`Jn80W~cd0PlPFSowb,4Qbuuq~_FcuA{p'[}9%wZP%V-%56O4u2H_(Y2gYQnXK9GpHZW6#@%tS,9k3[x{=k-~6b7@rOn1YmG.<78G-*2(+-!RV/!RxIn$!'l6_ki2xh~`TEoNv6.hZ&-M/t8U{]kXWb_#(QDKWy|(iY@Xy2R?Fq*jx{ce|pR!'4lW*CZ_ce'VaI{IuW,z]~o_/Jmyf]QbY9]sC=KvfzaiCq{:g{Q'4->Ea_Y/KU|mfxHo*.o9O}t@&q!e@KqC:`HSj*LX;HZ(s#An@vHnOnq8Y#lb6na@v@S$R@myu|,>{%HtJ@:9#7p8'}uPto.B#gTidl,:H!>CVS*[d`j&{>=g3'mMl0nkrpzByvsVZ_RDz'*AEn.U-@&v+V1$.b>5X'YM.7ss*]mS;@,p:0ohP`HAjZ?jAKp*rl=9ZeSu7aW]FAlE4nj/I-MPd)/%[aMW9Oubg,9}d2EuM6GlI{b'N8(G;?Fdg$`i2GY3Re0B.*1H]&}.:Buj2#gk4F@vhWAjHD?X_V^>p}VierOZ3{]PuDaA3bT(BUy+h'J|*R(Q#Q8OW:<`s|,iH?HL1kP]k7zKK9,Am%o?tr2do{@Ed'.&GGzmp}~&'4_+}[6uqt|_$Y8zKahpt`t`#M`>JTis]>gCFkvaz0^P|K;I)_E:z(1~[9_6JNw{$OCK-'B6%L4wQ}:k@2bW~'bT^gi{y4{^URZn2v*d8('[G+b6%9CV#j$iU`}3])6YH<.OOuVw&=^e{=iNNu^k]9&8YYP4CqS'h01S2Vm0Q:&s8I8@9T|P{5fs;`qKtkq*bQ`QIXJnZH,1uaG[*:NrQ!f@&K22oNh6*2tC7#kG>/TKW5Bwq@h?-OQ$e{gc?W]Zd`y9hh@28X!B62a;7U=c9E'i<_(]0v8]GUlb@WVid$Twli6^a1>@@gn$3cpj:;^)JzNb#8*BZU_'EIo;K%:I%F-09(482B)$_5d.(QT>?.uek}8G0q|AKzj@AhC3-&xZYX~4R`&T<Nuz)tFnCPd/O9UPL%#%7f%MDG54d]`L7fS5GzbCm&`)*_j|`pBrBG6?zpum$[BH>eNT3Z2K8mb]}DasHiN6Aa5k1)l<kakP0L0Z05nJ<67oqipEf1'h8aR,|dT=P*+8s)i5nE^r{)tee0O>;o2iJo_A%7rBca_l$zg;]@4vG%KixT1+Bdd`~%T9)5@I@Um.CW}Gk;Gy@.63E7]KQdispT:sxP)*^YFGOO`(7>O?eISeBM8X@@g<<eP2ri1q`@(i3<RXIXb/Ic,VMi'A+kxX_4!BN1R{$':*230nAj{d:T6lTy%ee5,1}wT:@69[Q&w!w?BV%$#}[U%:lZc7|x;uIWNBeG#kXbcr!mL;>4A6I{|$Ie@8o`</HhB5[XRXMrHC@u{x.GF4(6$$VFQr7Cqx=wvb!XYo<!vuKEoTx)RNjAKbKYh9>37b<sKN|s`cvIWqr6X%[1P}N{4l+[!0v5r~;o{~$`c0QD*U{oEmXmfDoxz6$b>LG2q/vftUl,KdY!;~99(0x*n:9x0jpUlE!*+<Wc#|+Dw?iiLqKSNc'PYIoxITYN#o+Jp9pOhuH]7^Sa@H)qDe)_$:*J_UOeK/!=U(?$9X!s6Yd=]%1S8`zYSyanwf|p|<-W(HCK,I}nh)>kw4kgqNn,z'LLE:+^aQc0xfa3m[R#5Z+3~)B^txB43qDE`@lU$X]cBELNrH_X1XR*mNuN^;K6LFJ1l$n43UUggP}k+C^wjD)JpO.r?M,5c*^+^s+HvE*q'2gt1y5xX3=TeBTf^aw?p.g=4u#L2`%p`[GK}1T|a!J>My!X^e?:c,uC#tQ!QgrWm.z6PJnG4b?r^awfYR_@~AoH34Nn4jRAu<1+xOj+K?;wJ2x)WP~DE+dJ;o#{;T]wb|&.=Tc0M?3wkyY?7/Dt/a{Z*UpUo|:u7U+VAa2!Z,<GR!w+|S`-zm?zk<0,Dbcq1wDQ:_$=F@Go))Y'54R)iUtsj.v'*IdI1h,<QxpZ&amT2WW4JEkLDfUnP:,MKv$^5xxc3;lHg?m_D^*!,7U^/A3jlI/P;/R|z]x~f=t>;?;@)^isX0h@HoNDuju(t:U+skMXS[[uEUGMrzKGg@OXm'F&@Edz>)Tgh0w/}*?$faY!&,yjF:OpekbAaF++O`*!5dh*x$atUIr'8DT@@Tx]0#J0ZsB|pqC=YyLX#48N)dlj=Ol[}Ge]}>_{CE@UA6TDakrLTvcRLs4{dlC%H+TS]|S:d{R7w}*>&2.qR^sDEHOYM,Oj9-HRzkYw4/q>u$ia^sr-5#RN1.^~NmXW.N{a[9_`Ld8%'BA82e@[HHV?4ZkLEu>anRtyIWe;l)E1{@4T?4Ghen^mih1g?blOL&op&Z^+Ftxvea3NqIMv94)AS-pqp%4[%swv'r{]:qA{iba/EMDjL*L->d[5h/R)`f1:qiv!cfY++TNUh,UITJ5It)at6684zF^Mv)4%%XIWB<Iwa5eXp'A>q]`gVgM(#^aRN1!GWdBxiW8?n@+K,{T=L5L.j`lksHo}2FS@DGA;4MZ7M7Sk<|pQu1GKyhMamG+EW6?G1XH>1[=Qlh:YButrjT.#t!Q/gtX!J;<m&J$@=%w|['y}tGe!8g]|gPogST|_Y4?D`/Exd9X'*QR%.9C6m#'RneHWY4O8'g+R2{:Hex@VaEa-.E%hC~:]Sap52i8Il;T$?OT,X[[;$tF)a_i`t$0_(Uo^6iF`:8WQ7COmA-Q|&7Q'O}rL8t'Em`eFgC-7+aZ=Zd%Pm,3kPRn76WcxNQV~}I[(#MOyG8zF<(IL>TZ9nsmJ,J_Uz,T1HM.#S{P(10]<ZKRt!$p:!Zw]~AmHqPh|y%[J.Hg*D)iunGrL&FOOb07kJ@Yw_<uqVG:^[%J9JiW3he^xFFbn{DlH[_TVIQ6sLD}00gl~[!wn9X=$VwukEva3,#<C9pEppKV:po1y4;j,A2e6I&eogTU%pP'U3:7a<zU;hh^o)Z-i5m7}0`RB5qn-smQ*Y)EOjs6W}f^Bk:snXPF%eAd8!y>s%~~'-)^j$L>GqmAx;SS-<{x/{Q4+XI,]q<#xfY+'sZ*:;dgS$DOQwD7x*xL<-X(TAPt{zg&gfD.Hv)Gf0*Myz9)P__GP2L0n'toEfI!e<Y8$[SHFieuV/*05>SkS?wy<+2*#,s$W+h7va||``n&C/C:a<:@|lG#FguT{n:Y)=]*xoVxBh@'cbDb:H$Gnu?c?ygXRUpb]lGNdLoa!2c(sF*{g%*#cU>F^[Jq;O{X1%zV7F2Or@}rH>cw3lU#FF]ABP=^zQd.xrpE?~$@%)tQlNT%/@8/cUul:WxP`~@A:>*;o:}iVYPI(/8|gX?R@sJ|<lyuQ5JMNO.(F-?Ry`O`I'j*g0S~y<vL5]'-1CfONUZ]=J_>^8,k0/spUsy$HVt]wz%;@jG{wSvU'iJ^JA[aQEif9,NpJ8}WeruqKC##14|5W)|}[PpI2-Qd5DT]FkA/lPABbP>*:xrR?}~TwiD%!'+qDUJUS.U4e'3p5^Z-ws^-:H-mMOJGYr'Lc%!d_.ieF97RYO7@ljDWE%{!z=sp3@t5e0yl1;}6iG9p(O]Xt2/@L6:R}C[=A@hsF&_Q$f{1bj|ug5>mb%yq>ZLGxo7;)c9{;PGS9AtE}PNy+ekO='H3_q9m)z~7`->RW5!vx3B2U@k&@5e>7[:eSEJ=+N}!YwBb~(M;6~LazM{=JLAN/j}{K*f=UfQ@vex^KF*8OBls)(^[-U{ZYmx6GNEV}oc*ji<(2tsF+89ZEW(N:_zoX#pe3mgB?A_A615B_kL1)oF]a?UK,rJ@$C~.r^>M/nB_pw4MksSrP1LPndu/I|bN?[=6zW4;8M9bL!,lyAj-B{@T!EgV+c2|M/~|sqea=yl,'`:N?m|n`1^5_:+FV4o-0~A$,=!2WO_ls~2nL3wq#YXk-coggQ[O{@:M1tm@rpJ0.uk/+~hxeD#.hIfC]$gVK|J2LvK8.v+$4F^iv=4`7)^+p$u+OmbliR''F4-c4Q;![V<[a<ceH@wB`$J2_=8oQL:$g:texj?SL&Bo2{mBj*xEs2~Q:Xv9=LuqdsM630O5R%sjKf!NjBZ2f:ttZRDL=tA?3lLWZ+c{1]VJu.PCCeS1^Roz0[g,:T&)}VTSN8hNtR5HC)y#iq$xU48wuDw5aP7W},WsIi^s}].A{y_@x/u8MGWHfwLMB>9RWd}$R~2K/W(C!H+9He*#eDE(zUfT'z!JQHmZd@Z`:6t,S%Z'y]W`4::@4JmRf-s^wHFP:uUTv$>?}IfE8}qxJ_yel;/?e{(1x0){Yh@qbx_xmc99=Y;*EhLKl,%:ur24:O82@&5izt*Qv~[FE!HSKE$u3kk'hm6qqE}~#bL|wx~{nEk@LfSP}Kg[C!*,'w(CSrhMD#{0>u~e1NJS]bh_}-%W)C=HmDACI#Ue?4>u@2q4E2d>&%o+>JB|l`{#9^++2IVoyuV%5rP3BSjVL!4yqM3##FEa/7)pHqi`l`f,dCcPj]C4PxNmPuI9vCGMdp7s[xq&VH^I&}p.cZUJ)v@h;e&1T{L@^9I&/#V~b3$l~;q:eS=.=P@;?/iiiY%uF'9bKs%;OInIWqgB6f-8b`'t&9+&fh18*(KrDocFkL:M#zu@>Q_xfvX8u0SJAwZ)}i75[ij>QEYhoF.&#RrRqRn45N0O5q?lQ#4[@dn*2]4z1D+XW=l+CInzm6~CG[xBBc5WFn[k17aaG)>gB:BXe:4R;G:DY!1t4~E6gHo<vpxD~D:Y}4dFQ8AB$-{+THWnA7KUAHr;HRfzDCxcZl^Y^4IRb.Y(IDl$hC>x6s+mp[Rol`Z_cJ}Iy.H6rZFO|#.wq_&Ax!~-EZ,q;A]WTiWgW&bh6oh;nN.D[%EK|pf1t[F6A:PzL*^b_l%f@^GT)8kGqAPto$@?cZM.OOd/?A^z/t=[;q(E_2T4bJB0I0[^^%*vNT7|*d8mAyQZF[RhG,qCK|=TGDAZcV]8~}hD>?r5G!t!|<E:7^w<=Hl:ZZjkS9p@[Mzg/GjYU,aQuxz<#7Rd-N))cdmn1RcPFvDoj)I%?e[ufhKjMgcsX:fjL!!u]zdzU:}olZEJ4EV_kqc)T68D4yT;PGSz0UX=|aT']J3yW^}Xu=l=8bS-,ZXCrJ5E/FJ`(#YFBc9.Ds%up4A4{K}s_Q`3/6)O^p$>#*LXo7gZAHBuV|<=gBxrJ!H5may+a*.()U=71$q+LAenN,wiVFMco#Tv&(~Xfy1L~W]y@yDabUyHm,XfUiiu]s~uGu+gD6y4IP{)B~YqsQO;:N&6#|.L`8C7@XdRx$&Lb:w;An*ObX4n-pG0W~xM}V^8Uv4~<|3}S{KY{z]ym&{hdWQuBSn5|X0KkV;C7P=h|{K4!N`O$UOD{}g5l65#f}UCOl7y`LZysWK3W7V(7/oiWBN+O5r>x^W>=K:/{9!O7;W:B@,eL+e>kwa(aLuOY.No%BS0U3M,WYxCL4)kc=q&U;ozI77SZb8SDk&}oTU70-K~'TqlE3`E`'4t0WO@O`!DN/g@cP[R8zMWbgFlKMicwI?2M0xI,y0snOE@jrE;8$x7j2L;*aa]5N#HfaCO?B4p}_<0+C|mefm#R5+kEN[0WG4hMr0andNeUp$E:c,BUZ#-yZA^tm'hfbEBwc/q!Sz_47VfjQ|!$W4+0eV&0RCvjNX2ygnO:ccS|[)fntU=,^VosvuOEeO;=k@C`I1$Ze9XX~k4A+&-RFU,GvI#^F(o1BTpp%m{Rz+X,D+7$lU!W[@eX_2|*b,%s)Q=bg&}hu6!:=J!KUuL4iY;&y%+enLwHTDu*XE*X*RUhz1m$d/LvC4Ty_x2Z}/FWOcMHX@ynXftw=2>^VRS7Wzv2>p/j!*d_AMq.=SEt`g_TE})LNVhD-D7B3h,kx;7`},)W?31V*b[dEKauK!kOZ7BBv2DNgE]}':kZ^;@Th'(j1/]/>1KZP/P6LXP^.z%Sf^UWyx#%CIzo(>ZD[?KsGVLs0tNym(Gzy'nzxn#OkQ{&%sN{+~VTAP)QK=B&%*2OTHX;L1i=m?MH+!pT5.0Yy;B*Y.q|On]`7n89p8T'h%)*7EgbY3@r~q!`[<-Sz1U^dlD{'[`M#EmoT2pZ.&&7bK'ir^d}}Wd`^CWPK#eO#_+E<V6TC~OYmg{VNmP0|$t`wArgBft}#bb5TPnJz%Po]F>aG3Z.#)?/,?5}Y34n?MeTY18sc:;8(c_EE+?&Rd{qy|Gp!KjD|~LzQ/lS=0E?Ha$Vk.`L/B{/C%+Oi}C9%2:aBnwI3$E!@1iDw>RgUzY6B27Il/@kk}=_B[N<{<}uUKi25AqZjCFuTFi@`LNZv#WBcu}8<jo=6<WmML2stZ$){O1s]Q2y(;F8,}?.H[Hn%~<e$P!:2M{<W?Wlt%z/$Eg<ekQm?~('Pc`(R8e4upidld0QO:Qw#6]|`!3>bwIn!O:`}I|bLB/V62vRjtkzE)6|8Y8^[J(q~6~MJZ,.W!yx.w~|+[u#.gxW-/TCa,Sf*#y_O`$KbvZ^~iO^rVRW^]NO~*FTVUj0#w9PbZk`5rTKd)xwFZM,D)4VldA}R4Nj0GO=r{3:1d8N.@G2pTfAwr]BU2dH<&C.]POvuQue,j!*tB;Nvl9C*[87_kL.go-3k_;gIXOh]cXA)ZSIVWHhN|,AqU=RF%gTUse2qAWKL2|3/_{Yr)41mu_pYBz>c;sOa1L[J[>3q=m&TK.#j<k*>>&M)?GxO#w3cH+PN99*@JucH<Xumt'rq,MQ6a$qHL5-^|`fu/|,fam8J,#2)P73E`a[FE.{)cV<Mazfd#v`(ET{}-[?2ih2Q*G^YJ-m)WCa5V,^rkp#<>~NJOwmbAgRZiwN3TA`N(xkqaohlntbxvBv<;nb{61'l),D*=FV:'FXV[BvBReL1,[0WEc%nl3honi8*[2U'9/^4UMJ{O)%O0)G$d=0e}/n>f!eu)eaY3G{i]o?/(rYycg*j-hx7Yjm+uwLx%*`5WDv1/3XgZ&<U4FG9Ou?l$Bn$fE7(%0Yx,~>q.I5!*8#hVJx~vr*0~j'CsZI=kNH~%YXQpM`ApwB,U##n~;,DIs_>!f@SS4(86YFINkMwSET42=MGm}6?mAbq&~wr{i'$HZ:jw/TgiSS+ZUK1!UpL'-_6Z%txMO[^o[p`yg!o1tJC@<v5O:,]O]#LUY.u&qO?l^/zr1VU}8r>7cUq`(6#qxFR4]$c=$><>C|}{hRJD&/JUMo^[#T&J;:'1ZI"
RL,CL,ML,NSW,WM,WNB=6320,6080,5110,2048,3396212,3
BWC,TGTC,BPR,GW,CT=1412731443599,64,233489716147583165325687552,20196180429367767,"78.688103350923"
CS18,PRS,OVE=13200,87113400,"-73"
TAU,OVHI="67.703902","67.700293"
PS,WS,AS="19cfc56402423e72fb11362ff32514fc98e125cb7c3f6e83ef5346081013c718","ea058c879103a0cc544a527c03ced16affd1ac694f7535c47c8ee4e4ebc3460b","7ada456fc5aff346f74608cf0d27f19a80b9ff5fb78746bc48709a1b33d5435e"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
def d92(s):
 n=0
 for ch in s: o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def eb(xs,dl,B):
 n=len(xs);m=sum(xs)/D(n);v=sum((x-m)**2 for x in xs)/D(n-1);L=(D(2)/dl).ln()
 return m,v.sqrt(),m-(D(2)*v*L/D(n)).sqrt()-(D(7)*D(B)*L)/(D(3)*D(n-1))
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def ch(e,f,g): return ((e&f)^((~e&M32)&g))&M32
def maj(a,b,c): return ((a&b)^(a&c)^(b&c))&M32
def t0():
 raw=d92(DB);dc=lzma.decompress(raw[:CL],format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:];adv=raw[CL:]
 assert len(rb)==NSW*WNB and len(adv)==240
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=[WM+int.from_bytes(rb[i::NSW],"little") for i in range(NSW)]
 wraw=struct.pack(f"<{NSW}I",*w600)
 xs=[D(v)/D(600) for v in w600];wm,sd,l16=eb(xs,D("0.01")/16,CS18);_,_,l1w=eb(xs,D("0.005"),CS18)
 mu=l16.quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 core,da16=adv[:176],struct.unpack("<16I",adv[176:])
 w64=struct.unpack("<22Q",core)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 seen=set();p16_ok=1
 for da in da16:
  db=(da-0x00200000)&M32
  if (da&0x001fffff)!=(db&0x001fffff): p16_ok=0
  for d in (da,db):
   if d in seen: p16_ok=0
   seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
   ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(maj(al,ar16,ar15)-maj(al,al16,al15))&M32;dt=0x18+ds1+dch
   if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000: p16_ok=0
 s18_ok=int(p16_ok and len(seen)==32 and ((0x80000040+0x18+ds10+dch0)&M32)==0 and ((0x18+ds10+dch0+dmj0)&M32)==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a0=Fr(43908997970958825,1<<123);p5a0_d=D(p5a0.numerator)/D(p5a0.denominator)
 tok=int(str((-(p5a0_d.ln()/ln2)).quantize(D("1e-6"),rounding=RC))=="67.714634" and D(TAU)<=D("67.714634"))
 pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+3483328+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_p16_ok":p16_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4): s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3): r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39): w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):
  t1=(h+S1(e)+((e&f)^((~e&M32)&g))+FK39[i]+w[i])&M32;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);blk2=list(blk);blk2[0]^=1;h2=c39(iv,blk2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
