"""R39_DC_H932_D13 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="#3->j~I/V;-)Wl%B~xoJ+y/2dCl{'hf|cakpIa(>4N}S@'O.QRR^l.m7`%/Og+L&C3gfe{7|sHA_P`0*7VnRW8pGY]#g>dFF-?vN?A_UU;F{2Ykk1P,7_d|P!Z@{p&uITJv%2arJwbYn^@;;7]H5zM_Rq}!o<n6]}Hm$2fO=Br}Ax~#TkyO>Ve-9RJS%YE=%T5BTO|&OekRh#-ke!SzXY~a(q.x*4&0-W$Nu1LBd$PbCWU/Xjiw*%G|`{L~io#?eZkOxEK@)hyu2$@n%pEzC.[tB[+3/V(diDC&OAd]yad`n5r!A-!^+`6@I(6vB?$}'{-CuM)I6@l%^MJs.>18go5w1#R4e=_G/dl<sS4J!7leY[%9@-OApBtrl#7.zrLL{LWur5OB]FfvJymbo:n?A9*?6ucJyav`]aHE.`f:?7P&W54<sTTS~6&`qHA~.{n+fqh{R.3][MfJFc'%.o4PE:$'YE3P64H~}kP-K7ILj2h'ZTotlAF;.QSH{6W`rPSE}mPLs|%aSC`tr%my1%!o3DF#bRo:E5&a'XF7rH{]^4)U<w#s);5zXlSp^8('GUFp`T>7o&_noJp6+-5@]pQ4zUn{{OwrGPEYENLE/s@$W*4mxG:mTrlwN:ux1;[1w+L+JWg;frVZqA6|I{4c$-9g.FzzveN!pD8QI*i6&||FZ1Z5hP*[C;k]tqt!)%05#g2YX&4P<'+&|y|:sPo[A5=?W-@O},ey`qu9,&>b|YaZA,`_y+xINvJv!?~@CO@^<DM_14`R;0>AzU@)I~LHL|!N-q`Fr]n:}ILe5U(TNPTp;<_<L_~5Rdz[!5SzQzLUD~$c^d]QWp,S9a@x/^owV%h7/t/Ea2iLBPsZvcZtfb6T;g!U8w'0bJGPr(T.Ld$u:^hy,2_ri&}mwMq8M.AJimA2O^:23AKLu-1qw};GsL)k;6o(=>pWdyqX<D,x46Du'/^#>+|a?XMhD$f/)kwA]8(x5Nk!ZzYSOL:6phll}y'ytJ[kGab{qRFb7Hk.au>>qzbRVm!OO'8U(0dK:Ngy0}mR'If7*8N&*+umL$N(-;XaLe~+|7+je{:3J<#b4;Hz?3I@#)dM]]lpCW0)%3U:/?~zzFJ?Pu6;*hipT-ojQAIU^*V1N_B'16n>@P9u~mIY)J7xvZYC`t-]gL/I}NRvA%k.IF8KF~O$'Kdgq/(o?m*TJtv<V6`j.:z6c.,mm13N(}qwLFe$fM~ryM*{?Yr4q,]w|KLvh5UN`~cqOEMG(t}7YMz#fx#imXuSr*z9jbx0eAqt*SKh%h!3>.vrIYeAe-gGCFOo3=@[sU@;mWx('%DA$C#fUUM'[d@HO/R`DnwZ7>H'L>2NVm,$5OVLpO79vV9oi:af5Fvb!V}YHJt(+aLB.R!5[s/?e([{3xye9XyH3qISnGSBL3SM$ll<Kc&.;KKJ|?r7S:ghAVHpfl0u[P'(uY]SE5V1R9U~&vN=<?0W37>HRu;k3@^);Bm[g5|ut[#sG2'zD*GM9<Mc!I-M0s#a'@4TT^_a1K}o=mW;QnL;A;kbNhFMTx0g5Fyol|b/sl|W&2np]n:Rf{r$aq[}rOPp[,1-Q,.KCmvd<Pl!Q^.}gV.KOG5UZD#K^_y4N<#f<~#z*)bj4L=(bw3U@&#S3vV'1]d@AJK(,n1Of4C?Fwl.Q8N+xS~`LVV}hImnBy?Dp/*F@R]m:pR;9VaYr!XrA#gl|wNIS-fo=3L1@wSdQLMqlpLr(V%Zd_~JAxcxwyiOG3Q2_F1JJDT+9autP^EwO;V+p[)u9y.C08k|1$nU{Uoo'}0R7d9tgK*T4~[omR#SzWr/2~y#c')gLYc#t-77Uf7`hS*'T3xX<e0,eCEH;](;CyTnXGgWk4sV'Q^0[/,}CL+Ps8We0TkZaN%QZRrhMW5Jqj%M]c(uMh$WrN8?a}tQyptM$Z/lU,3<n%mN3Pa9D;]tzNsp'](e+M@SFnvXK/|OMGw2D(LpOS+&w!o90xLk_4?evLjSUP]G}kQsC`pVN.rxd43>2@.b6OB^~7hcr[2pJJ$%(@?rrWR^O}L8|(bZd+2ckB$JOWV;n6E:BvTT_m-ctOkP_=N&Yx4lDIs;TRs&@|m@F*$zaxS<rrUJ<xBdd}B0/nziE=D={{=$VD0?*lP?a#>{_l-HW*f[]^Erl'E@JfeDJNYSW,+/*5^C:%8J5dV2bpQ%hoBX-Y4TilIDTs8'pCKbFz.cFPtLIsQn!SXipyj=;fSCmR-7>MrKsjCQ0tgih[]5'@K_aw;Aa7BCt0`.ng={ExSAL-^[_lU8_]rQa6}pNSz:^{!ZLxW|ucCoeG$?jS47uJ;>##<EMhr)eTkR),.<^N(5+lh+Xe!vH@h$M]Zl{BB0q(`iPGxKNPEFrQa2Z/]k]gG?W5e;ZF#@`A`h~mdhQ$)8k3fcVSCn_bO5*0redpMPL|yF!DI!_P'({22s>)e;-;H)wL]'JI=ojgKrGPIAb%9:@.}L]pG4zqOU:h/Q5/`A`tQXOpp0w_:Rhvc#{7zJN>W]Z7ve]O4~-ZI!ET?0,MshCswhj'_M!-2>'xm4z.]1UoiV,#a{J5NpV|nZx~.*6%;`o.z,b$XM)>qie(QnU%?XzHv'$n`58YVm7.f%k]}'3!}K;P<#u^<O&AtT0~vq)P38|s>=3A6S?<=qlp'x'=Kpp^Kk8m'CWPYdAw+<vFG1UsRdJjZ!5-w@A'P6.ChG`PGDa$Y9Oas16<YZ~>x%Yp][~-DA:2]N.F/7yx!/I_c[b>chyaTrV|.g)N2gL]bQ=&xnQ?RD':qPBdu/5-OxD('C^?7n9,J|(szDJKnp~@V'tlD[r*e9$5j?T',~U>jIiXO[vpkt`re+10z#Ma<2j1TVw`U)G{*X{5r|n_/3Ew/g`T7rX<y-aJLIU5uNgC3w`p6(HR,Br_H!|8Gl.VY]DwHa~S2vgpYj*aw'26a-^.AVD^'mXAB#jSh[3NWw}AAzx!2~T5}~}b:p}0336z6Um?CMN;vL<>7PP;H4wHs2gaQ+!uuB>EZ3BQC[N0jBOm!;ebZ!^HYR`7!k8O&]R<[r/hC%|)`ic6BAJSQr:MbOTM[5%2ig{X!ckAEM@;w#d&_QyXV+ey0Rcf~p(%Y?]}<FZ]L@|{c}+3+FvDT$8a@B{m6p==0WHgy!oy?B.tDo)O{s,i/m[4*c@1%ON~O=>*f4N%qFSF5=r9o)IrB2M]!.uv{p+/a3gi}M!%i6.,SAf{^7RZ<;WOt}S7A/:R,UP]5>m[w`<p-57ILQ0{|6K.403`5i-i4+q|`O`P-^_D$-Q)?uBap[yi&c+`tJ?]IBH~0;Ve&DDFc+&k0-dUvL9w=qw(0AS<A0YpEfKt&J=v-9E9)5SZ,5LYl-RL=tg2f^WYC]XQ3}w#<&ZKU}$Dq)@;7PwC2?|FPq.B+F?Pc3^f;AD):}>{(H0Jy};M;@7k1[S1_%9^'!#d3/KBz?N[t-J6M0<u36a/)K1A-1=-@MX5#w.vmy&L^m6Qvdhy3B@dl:(KTE2<9_48$Oi:}Gf!yu<K)rNyt|yl[iGy+ErgU!Tv}aY8fC`Xa!>]Na>**Ju,8^<`iEz)uY,^C<*=u[7kCdtP~F]p;25*%,@1zJZ~:s%?L(X<S1G[:SyhF!=zY?P%F//tXQ(Rr3^NVg-!D!R<$;nc8oq?hb>0OZ`pt1;jNaSU94M)Yuq+'gK4ZU`P&c:lvP@`ql7NH*j@~Ld?32sOzkUl]*e<`(LJ8uw|jVGDW&%VRmZQ1EW#z)8?5}N1,uDgdAe`{?vAfMd3/I)W`6!$N*s^ts{>MPue(2)h!gW3^6[Iu)!Je5pqGM'|}0@=xR>E,@+9JinL?CFc|orB;kL(>/%57Hvx79RyzQ0jZ:On9euV4cT]JvLd}6qICA=n/`Bqo{%]WP:_~Kz8J(C:'O_`*80;-[{]m2=E=Gd1r,].mdP8vHwq.'7f#,_`2r/zZ0f7D5[-jR!W3KqO|T2]J.2O4a;Fk,H'[tjw?)Q]T2hQ3^A[7x:,u6f(9;r3Sn_ppy$FK5wC%p!6w6YeycxnNDW14oo/!t~|*W%*.;|:Ll-y02}/3Vg5gvP):-0|,p*O:<9t|!,W~Thdf;y`Tld/bRlrc?V8tk]7d&{o!q2V&zI3ryD4XN,IE{Yis9`WEPBM(uxx6h_[wQ[o?,ofEM~n1't}BLB>S/`Q1YWy@ZlXW3P`=qLR{cxyNL]1+v0+/)j;]d6;lv2(u3g5~d>-mH2>G8vxqL>z/m>zQtc'yNmwGeL(..E,fhh1$5Lw`EL!6D1$!4nsHkcZsW+O~g=W1#Y^RQ/:l:ozE$i-p*/gc='2*|C?Y.C7bck9?fu.}i{P;X.$GuFylAi1(CLHT~TqF8neB|]w7w_Ya9uhsk<$Ur6#0ob?~#Izj0f8AkTaYi4_y,?6+{kn:}q6NUmmG]t!MmtByy**,~i2FyQFCus7n$iP-%XXqs{t=-z6ynN!|'n<l|1Jb9U#(uH_g(v$`f!`isfzp9WDSpeA%w8O'Eb~+W$v_K|fUCf9,>PZr0#|-)H..kf1OdS-):E;/*:zaU7)[3Tq1{X)N$db[J8,HSn0(u`.-']=oHVq[j?SpCpr;i,iI=,!KeBF&Iix:fXa3%cNMaZ;G-#}#9zr*S.e[~.QqIe`8G]kUj]qeT02^&$*i896>jwg]LJ^aI$5i%7mg0YsW;5x,+Cdo=JMvUlAfs4X{Wp2N-SP6q&XKkC.lhNuV-g=WXxxU%I616CeGZh,&qT{t53-UuW<%.&*G93&0M@SkWvGXiaX5J%f9$2geijLi,x'JK]6]}ZU;^_EKs_H<boAGw:xKB{p(9)-%K?^o#Z.BL_Lv2m|bY?$<kiXqKkNEz*lH)c9{f<caqx{tMXKEd.%-BV5]Ujv~[-btz((OQ}ooIX9_yw3d+x^PsJMC#G$5nu|9[%!s~rC%.<?l%lk!<KbgdOD09=OIBYL<F+G,&*Uhz2@6IS/}}]Z?~Dzw]jQoR3%Qk`<3Cez42@{QnC&}sF`x9<L!<B_(v`2xC+wAjY;hO3:FJ;a?}zQ+zB_Zah/h~=7tG8N#Ht8&YTTu:MqPaN:~/|T49F#2[F2i#&;2g4ev-5!K7%]]LKzn1k#Dhkmq<h7AY@%OT|KPzaV@%cF^SI6ie!b1)[BULKY;L8pm]Iy]n(S{J*G1a4|k#NO=&s5+0S!>EWH}uv)P~dFFUgVD!^5y{w1iOk(MJdGnTaU,0m'lFnHP!ej%xqR#$3h^Oli9MIZ]?$d|5rF7Oj4Osu4xQ/HO@1<|s7?fU#s$dd5{rj@rmD2YO2qj!xiil!1/-<b@Km-M:LTqpOh@B?`}m!:haligKUA&ypDfZuEc/?0yiE73DIE!*.'rcBY!uED|D;r)j6&_u=qI{}QgazV:9%?+{&1D$i8Xr1Ess0WKbPa%J=^!1AJRY(J_cAr5).XM)J;Y~;<'r|tR2l^vPYl;&caAratdhfD5z`a}wILpAn:,i*@x{`-!4a__'W-H3C>%J6[L@Y?]|(5lp4ZfO29~tDQwm<Ho(7[>,YT=A$C:lq0A,[P3*!+S&e5;}}H&[`<b_VBkIN:<Umv$7aZd!;feWE.EX%-a,hk151#4%w/'Gozu>eT(Il3Anq1o:Ve9eEDAk^}^R(/HT],xi47t6O#2-lQS;#|`1W;A1x(5_6$Yt+j^mbGg!:5(F&uCaBV4dgySr!gRaZcE>jSJfB:c#.v;?0$7cx&!&z'$:@}1]--RKPDY[++M'$q6p7FF*I#<{UC.7m`)W{HF;wg0A9?XG,z(hX3$zuz!+fAL6L9vd[Y-Q0A`)-:q1&!r/8`Y(TV>P<@>L,b'fY%H!oN}e3?=FnxxumKtFm3F*lnWmMKKNDkqZ!wAm(lf)md,(^/.gEbg4b/eE)@h~R*W&.P4qP]g*t?_[Th-NG4{oAw,o{u$a(V}`tPI3(v1[zIAk*xEALUnR)+v]!Lz'L!BqEHW9w$q73w=h~i#IuE8`?3&46kaxn(p;0AjnVv'f>U2RAh4<yL7O8'd`!]BB|Rhn9HY:XHijL$d>z+MNU?glr,=YK@uRkypzO}jnmX|x2fuHtjNj/K+.Gni~f.,rt_~j8bp87)cH_#kpI%~_Cc.U,w!f=gZf[T9b+wc>B:sxuYXQ%0=2p;/'H{P{7-0Jiw$9{0JPs/!#@|;f)v985p2&eMy2^6GuH?g``QlH?L4S[8&GTgi5>;(~^,;T[s&0HlVFp4'2>jZE~iLsWh$<Vl,3]YcHg6bW,8qZw)9G8yR^wBlTeY<?oU9x'pi0A.!v;Bk_?{sy{[c5~Oukf[=wHR`^JJGh@x2!dv`}=yAfk4hX~nC7=xFwia$>(Wxmc7r@izoMI*vVK&`5IV?XkSxsq&),L,O;wiAOR0Gm#odxvWec{J7A&DwJo(;C5Zr_4rc$WfidZqy7CfWFWt8<I#=Xm7e_,(683O<b[RmRR,|w4?q.~-$|fV4A'][N%-Z^.PxL$$?]$oBfGlV"
RL,CL,ML,NSW,WM,WNB=5234,5058,4799,2048,120240,3
BWC,TGTC,BPR,GW,CT=205484224016,64,233489716147583165325687552,466675233915270614,"80.428730434185"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="3a92c86da65fa09c004b02eda63c909ed9cae658b5c271246c8fcc36bcc9ef97"
WS="9c7a187a195ec923d228aa29c111c1460e7d6376e6593fccfc69bbf5085cc24e"
AS="c6641e451ca52ec811048acfa2f3800cd73a2defc7f9ad45a49e8371d5a4dd8c"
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
 assert len(rb)==NSW*WNB,len(rb)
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
 w64=struct.unpack("<22Q",adv)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 dT18=(0x00000018+S1(er17)-S1(el17)+ch(er17,er16,er15)-ch(el17,el16,el15))&M32
 dE18=(0x80000040+dT18)&M32;dA18=(dT18+maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 s18_ok=int(dE18==0 and dA18==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a=Fr(43908997970958825,1<<123);p5a_d=D(p5a.numerator)/D(p5a.denominator);l2p=p5a_d.ln()/ln2
 tok=int(str((-l2p).quantize(D("1e-6"),rounding=RC))==TAU)
 pt=(-D(TAU)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(p5a_d*p5a_d+D(2)**(-32)*p5a_d)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_exact_ok":tok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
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
