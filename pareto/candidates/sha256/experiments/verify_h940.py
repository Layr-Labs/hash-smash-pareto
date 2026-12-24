"""H940 Hit7_EL8SWAP Arm-C P=16 (K_17=32) + D10/D11 + D21/D24 lowering: 115-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=13200, reused from H939 376af958 by bit-exact equivalence), TAU=-67.703902 b, ov, G_WIN, time_log2, 240B advice + 32-target S17* checks, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="$LhUPk2}<L8*n3@WKvQjMSz9v*E7{{_*38<--YQVg/3CIq~~ebhN9{ck.7yo]81@V@mY@:@93'od:>sPH}wW+iuLkzc:J4U7X(_dco).VAip5J%l!l1Ff'/|QdX`%5%{J[uM_=dHl$S!~^WuKE_TF-B2PObTq.L(y+Z(<xvBwN79}Y@:HSq3*<0i[Sg[tl|=$&wVm#qEkP}Tg2KiHgTXn>RRAmbNMtCgOX7/y%>O5BJStddya=/<z^pi6(}&F[x,pYCSWh/oE=yfk3@ywSL@n^'5)fSG+Xk^X7K3zinshHRP>[HNn-yz,sXK[,+pNBY-]^7V}%8=5wB^<!Ovu{;t+J4X@G/qZ<U$OpKZIL3.[U;K07`M'x^T?E7C:Xa/J'+zxwcvbVb[j-!C=dTEx)wHB{V6=DDtZ2}{c0_sP|APG&0`{NZVtK,B8T^kO*72zd|]I0Z@j{Ck]yqn]:4@x10SI(ew2]4l`)~`JL5gvCguZ'|x^7tt=<Gk)]vr0&EQ8)c,~;r^*]k@QZRr7fx;T.O?;RtDTvgRkb1;J?[4I0<M&;WyPP#r`~U%u%[C'8_3!BeF2BIU?riz~q_fbPz-k#RH.YQk-8ZTW{HwNZ?MyiR'YweG}].&jDbDdqWC9p:7T3&O;]eH8o3DCv3?N`T;QusEeLT=mWbU4I2[!ArsN+R~*c0x+j3V#)VY5;LyJ>)sJ!a;/Om:-9}XL&ps:EiY5)'yPKV89aA8.?AnlO%}/K?%c:6ELQUm[(JL8v0FFP/:]h$+L5((eT)u2?Erd%3Q%|q!{6pf~E-W@qm6zx}A6X>CaF0G:%X[!ppWbSD(xW^wO)AWisaVrkNkang'M{H!0<^yH*IT{>{XRZ7sGr/)]>.b'F03|o1|]2ww!t,Nr>r~3wDb3f2e(/q(vF@7J[,4n;VwN*_M<iGLE~oiRNeY%SjV&C%a=:HpY#QUU,(yb^=4#4xGJIXG3nD|u^*XR[vHrXJeCL'A4dGW,i}i):FIQf$(WI^6&nEIF53i:rzX^pQ2[NWi8kn2uQu/;,LZOD8M-dPUnkl:S9_N]5M|H8h_o>M=tZ?b;a[GZ@G4v)VqH@C};69=;q:!)Q(*)5>,WxQ?ft'WoE}%ccouy:^:Ey1ZPocu{69:7hOnT)SjMK2zO]Xp)@|Hk3a}ANVm;2P%#q7@!qPLk2nU|+gRI*ixmHt=,X9{S2[Oj}bZLB7k6TEE1}K<i`U0kD}!5B&jf~Fto-l/fl*i-q-:{_Z`r)pH4S&yv6]O`'3VBE92k?r+qVi;cV_#1*ZN$p*>a99&EA-?K.Edlr;Y.|6,{{EV=FauYvU0wD,/uf,F0~PNp&-)yff[dTOLY>v[;V1&JV5^Qb?57K/v-{r2FZ,5%l,/o'%(>6~2JQ?;gZKbXB9e=NX*2O08({ijN-qiLg'O?H@.-`'&])omEFWFQ{-w@/!;oJ$Ni983_(Z*2Or~A0+A8D3r7-/%hK[#8lXLi_z_k%uW`{:8mw/sDayE_U7fu@_fA$56*[F&-'{AZ#W3_,e9B6J'9Oc#4g/P-bN2K$:`$=*DGd>^>KMGC$@q_dsP{{v0cWijrI@KJUf52ski<GXM7my;ITzja>>-T{$?8RL?]-*Y:fz[ym'ajhqG(8t-&*~{[[jk_QHO|q'mZyx.98*/nLg.4Ac<2|7+$b}Jd@`x'x<#%K?D7ly!^T!9lqF~4'C|i?;?SKz9fm}<:$v!5A|Pi/4ax]vO3aZ{`^?t[P1cgn?=Y%M,b<YHzJ+UQ_xx4S?MJu$qW{PcMx&pj!gJ%$Qq;(O>o,ZzMLwkRJ6-8<^,A]Wv%qkQJR^24jk&*K[)Lp<(aWT^rUAzokL-WOTF*$bA<Ic6,r$,;xV;7.IkzFwHu2w259nY|}TqvVoZg?=Q/5[^;?WUgyHE:g1n7rej;(i3!5nt3JiTaMwsx>+_nb|*59s?&W;M)bhGtOr3rDR:G@$;?R-2y!c<5#~rrSoWjMY$)L8SU.BvkC@h/0OZycY7M<u9p|o0K>3%}Yt-JJ1:;no;.W%|xOTVL8kt_Ek17u#SQE-@a}9T'pKz>2!Bd_W|/y7M!+x8a+!)d,n3@8>]|QrgT@:|?G;23yWKh;`z.%|j_hv2j02-t!/st$>6MaMU~GGRp'kL9M:dT}Ai&,L=J)'NA7]a_;[u~(eg89m12an-zqk)N:Cyy+DSG4'z;?P^hoGmh9V:p[iH9B:k$c7[XF=JEVlBuTx!pqAvjA^/7?a,gm%%O$+QM9[Vu1=;Bj!,QQ1HL>T`g/GLi<trNVblH~B_<;y;uWtILafXZU`_+o`ce8!qk79~GR~U9R2SiOD~iEi09}6NFNq!7[Eo=[%=*BHDe(xKK&?Y'BG_aMhGMpR'm4c;xUj^1X(8F^{7t%akGDvPUuu?c4ttCY8m5k,BScuVGfy;Oz;sb/NN[kw1,vnR5Z@,qKUrbemZ/[-16]7s;9T'j:{T%'Bw9CBPMstmqlh]f(2p=l!m@H9+-E%@v{R6lN&pI</CCn1N8ArE3loGoV-0^8n)Qk8ukLdSlL@[ex;!U>1u/SOg2BtPwIDyyGu`<A4`]+zN=IEoJY:Upn6GI,thz&RL;+Z>,c%JM~e!0&J,]?9w,tao8qA89*Op0LZ/X}<C}vbmIQ%&6+W1bieAL;U].m;xZCeLmuucRwb7Om=AfG'e{S7<P?+@eq-2n:TQWQ<7+D4k!'Tt{/cMsm[d]WR3StPW_BXcq.-9Klf;#UQhd;*[d[su'sY]qq7G>D#}&#(dL`rT?g<DW?^%-|M`/BB-]n#.5j5s]@t_t8pPpr/R{m3tij5va7L(PR?4:0[N0?tPC5%V<W&6V5GVvfCAy_#r1m_&Z5/w93bZcIINR@pcm^rh`C66r20)q[qY{Na}_|6k#t#'()#rQsqdk/}LRaHRr0o#{teMx%E*M3jkDT`((9d)]l`=xC`tv^4zYWFW$(`Fr34~V4(LAv]GL)9mjq'QAWsE>{!g.?v[`2nF6?n9NdZsJ_b8^Lm?fDE*K+LJ)$Y%a*3n;-u+7Q_w.2A>>GO;@/%ju{87H!/Ju=,i]^,^rX#@01cPW>4O.e$*%#MdG5M9X#+iv^`4h?;U8S`9@Qf.fBu}{0+1Le(iumnhhf=$yi}1'r*F-*G0|r}na?R#y.kWS.p[}b0r]NM+r7hBJqhu,jbl!__;K!sgnunFdU_jNlQ9EU-A<2d8r`}Yz%dhZ-wb+SXiJ`^QVYc#D:m]F8N}@HlbMFNZ8Z#[=o{K96+Aaez]Cy[5&~5GT734yy=@!Qm/S?->yTRZ&4shWNNz&CI+lXLs%Qe)w^yugX`syLYd]=j$'K2SD@_T0A.&Nt6hQ70VBo3/BUiOV,jB8<Ji^f/fjtLguY-P/pr(]5trX$|]mdO#vh$~;]Y9r+z?=fV=t00!.>R~K=m(NiXt6B,K4ilXSxKUmNV>fDuj_=/||n<x]mFvg+1~{AKA*3P*w%#SXa'?VbVDXHEYg`,k#},$mF3XVOljb]K_}5vUOtHD2Hu4+'9c1dU<O~gbMgLTVL7lno^bLR&XBbmjQ5nuiBSV)lgSBy/t|x`F!'n#gJ7r=E&cRh0.#3tgn-pj$iT(/K_Y:UYKY=I3(6qJ2sQD.2bD9yJ?t=av_H#~5TNZ!3JHB65~UiBWz6$3$[k%F9H<s)a7xU@fvxCb)E[r6?C7h|}-!>+=Gc+lX;7FQg9E;0n-mN1^Q.Xzx.?>.N@qlM^7Z3^iphMj5ypSll|Jm@&Qkmz8-.Z0CsS:=~%Ll;(RMveiXfAWHU/IN=i{ei]Shy8/XDsvHZ>}q0etQU-!;J:}l{kg2*3d{';y_pBt26*Uf:2NC4Yu_zxcA:PUG_AI&QIs9d]AR=i5rZKf8..&`=yy=qj2{_&FJQ9%jf)wKF0_^.aoN7j3RSAw1cb6RNADsi>jk+/DT<vYO#r>x@[E${mG{p/tYR_vFL5oJybV1lhd4$`rbNy><4gLbI>KYYU!o;?&#'RTX#<gZa^-:i'F-KDRDgr?ZlxwQ;Z*B?CflT;$d2C+/ggYMuQy:vfq>[z=jk<o|ZO@gh2y<QQ?VaCDdDHeV+N=BCNobWJ2W6&}-VLtTh]ha8X3K(@;ZHsBX0az][YcIwMI~+0akNB7<@M=!'~#Ep0Yt)i#_*<^EW142O4}m2pWClF!l`z!jh#t{;@CNwr|6sBdo?SNF&:X}k)k^_*/_fx]d#noq7Wi9~,|qfO0bwr{WUr2*-f3SJQq`/x_e*]8*_wr]th|]%qEzI!Aih'GqZC_[?]H-AH|9:CPm}45Qi3pcL1v.{$wR)6`I12hM{g6D'&NyaU@NZ?)2V_bw}RXyvJ3p5&73T+v|8aYe4/vXBTM'U.7>xtFO]X}^,c(3=}6BE$Pt<o4S1UY7eD~Kxy#nn97;!>PMJe%w']0+qDB-Zc?FowX.WTk7K=s|mw=payv<PSi|CqsWCu1@%}pt4'K9>E#C,(|6L'i&+pTQ=M_hmA{w/Zx)#8Gr5-^:dE|wwGPz]XB)/cGfb7wOs)mifyINV?B}pTHAue)dC-Tu@{M?5H2<{<'~@7RlP;Z^*<NBk%<wUM$=KS-^j%<fi-Tc~Gwlk@5nH)R+O)_kSslfeS0t${KYVq{`KJa|WpYt7`aH%=qZHO:>ke'uD(bKEd,FpLPq-&Om{9L]_}_b{s)cOv;'}zlpXlaxkE%`w]>$S.dg3=Hn7a`7+(&rp>*WBfs[z.P9s`}0[WR=12dB$PAowp:UrXJCBm7vo[4PiUN+fi4*+%u@kz?a'6zV5,^LA<&Sc,$=+FA%qQ0Ji{l%92ShW3jfzgaKfLI%|SK&Qm{w~#S|Iv<('.ZVHPN&wu+5{Bs*Sx#d`go'5vfD]7pc)p8Cv7>Dk/!Qv*?eM~A8mOhNU}VHfEV[D[3%$h-Ga;:ipJ;f@Q~N!BV&t)Ltdj!FABdm7W'IuBW.iew!-60BO+=s%XB&,[OB7LQR~)),{,N[8e:tLX44dBZlwz^I0lW$+xy?tv9`C~1</@T]3%*C[pwe4*NiF~X[Z=zA&G~OP_Gj{ND0tP$oWw$5vP/rBuc(@N$`&Y3dtf{w?Ce4}ievUaNLLW%2;qW3$jaZ)Eiv]twZ=VlfXgT.Ha+G.Z~8L6=Fe1`D@h0'd>KcrF+YV-Zw0XDX)@ej~I?}j|h<1FSN5~-z_Q:N<z#(!$5wvjHU2pV+M?!OKE'sFtJ27f1QZ*FxfZ=|h92G70]<bWv?;2VyR53-Kb/jCc(f+u|P<QSF.b{]ui/W,NP:J5%Ve{1zX9=d{ij1m}sQ3ZT(I48,]>CDNP2jo%(b,i.<_4}qmlf8:_Y=a5G_[}*VMOuyZMt#FA~%vf<F>t#eb/m0O/.A?}>l-4i&W{f.)|Z5{xN>Y_O]Ot^pY,)!vAT{cV],GY:*1Ec0O(QUIqRV##$PVY+K_GV+6_n+U!m+hi5HGJ}3b=&yIRk{f9Amx1LErAj%J_8ehJc@wXT1<PEPM}2TnDW#kC%';HA6bu&AlX7q|F@R3PEE&ANRCBh[t:IjjI/~Wg0<g~G5tX?-&MD<0w+oD`3FsaYGLK((60x;k{V`U{&v,XuPQ7E*st}0-2a~-La-7!/?E49~/-$R$^L5sK^`&RS${!dl%[2d^9P%UZYIb|>Vq?x93'Kb2&E#TfT0)@*1whK+hPi~Dh(3Zun|U4h*EeI^*n'H?~jm-DuVzBT>5E<Uf&;Jx/KI9AG[^3AyzdmI45@$me9>`5aSCr^@dt)!ptU(*^9TWIFQqyofdcD3B6I!,CacXqO,8pc4sTl?Lw{bHkPdU{+ub]yH&e|cERv%f%}rb{J5U0x<M<@vD`,D60fhceIsM<G3$2W?FHN8ms9xd@6dGa;sYyX4DDRp5z`8Tf<T.-zJkW%Z>PiJ@~k4,Q0M(,MRv|w_TNQoU!qs[HPano8rGB^qip8b_G]Rc/%,TQbSi_+]N8W[vbG&sWRBe)Om)wu,!SJ7{9{k.dw~yo{m4<*3,A/U:'8!%771w-g?_SfH~]1!0QxPi@{'_/UH/m81W?RTeZF?@ND}*F83)74!nL6Zk[~806<d3AUfcp|G:0Vw;EuZ?$9M+<&;,~wIe4(f`u4wR?d4yt&t-Ux(m&z7xG9mBd<a9tc(akGjMaV0E%wq&8ziVWj`xTwY|?p'=KP,,!-KW,m$b`{'Hl9Y@c-CJ4=OtvYNA/CUZtmietm!>d'f5n}*9PLpc$%Xl$HS<=J{g)-e~:Dt6+bp7f8Y9svN$^e(o<0y#BhxX;Xh$t;Dlg2ou@qzBBIY]4?]iAM>!k^TlEo(ww|X=}]%tane]>6<&g}nR}c/I&PAFHxe4>|iwzDVZT/,.z6TAgd^.3bPp%[]/}w5ND&Da.m|y%2yBSRgsYHL|Ch-b$u^2(]/5R&G(x[F)#e)#3$.6TQ_#6K}eDcrE}V~L%vlAHYDr}|EjU882T[b<}UVtxU}?WJw0r}r9jd8l_C-)Sp~X1~m5=8x5!3ou,XOg$?sxkW$<:w'+BsjJS^<WUPz6yw5BBFsst6?A(W/S3~'>s|`&|m45Wl|*ur-nDY&h+%!Eq*$c8FE}GVIn>>O%H4olMui)Lof$e~>gpN2C7KY2=11!~}*Vf-CSGqp]W.JVFPyp6fvj?O@-r%%t.*zj@Ls3H?V-UPCO=V3^.BoNqcx!rCV+th^*{ng+`_ork^ZRy|h[SQh+XsJYo--NFIp6|?]CirtcvG(_HU96VZPjmX).J9n6PJ|n1_XxR*[:d}`aWeFq@YHaxAHWxi}BO-L{{.}IKhedv8b;VKoO;I_D_w!fkK&sTMm|s4NXFfKU'L}BF`FtGADBG~6_`RMMh9y{f8rQ+.VxqTN=]3Wa+F|4K+g2#cYT*Tq{Kh*3P}VQu)3d1;L>(~Jd?FMgYECin3&?Fx>m}[g#db0k?EFyqN13{xCyEl',QKt})v[=SD[jRowmx/q>hY)]=ZVg7Z3:i;Te4AUAn@{56gwKIqX8Ufo:L{ut>[dZ4SQx$$=9O0OsIB^X:AcyJwr~>i86J$s+qkO|pw~)2D&qeAM4w=Z[^/K6pSk7`e^Y^L?%Y/1dPeUP<Z0!)zIw{uAwD}BRdH}UX)UDwqBtrdrevt2}_]!l|t}uv5oq|[~VX{.d:FD-=aO]o?rT|XyupLo7)3pf$PH,X3Z#Av}>MwpSKS)pT;H@GkR[a>U0z0,LpbNQra&tVU>Slm|m<IKb0^Jzm~#5`~rNc6|cNADwW0%2f6'XK1q$]z:z_K.l&Nh-m7Ckbx`J_JS({or`fB?K`_a~w,Q}9J=u~2xrVuqR4?~wJr*Ipbd8&tEa%J6R>=oeF>G~d;S353$Sx8,^DX|R''Y?.q20-4e#!8DJE|G}p)a9[Rc^P|s)0]@.ra)w~6*:|zQ9_I[#O~-zZlG5AqO,{@uaDzBw,w,H;%+ew6hB$wmEyd'rc5!Zo]@w,:z!Hq#CvRTg^]K|MQr`(]0Su^_tVl*|o@Kuj9m^u;`B8f|~hcXCk%;b;9OPU|`jo{NuQ`qEohym<z7IIR&sC~bK,QJ,CC(Q)8@<KV(>IIbR*|!Pk*Z_/5j/!$_#s<eTmv9tI8+^.%k6TUc~d&c`vZ')(t<OeNJHg#hh+](=yfl*:TSX&s)jRS17/HMl!Bg(B(FI)ed-}1O,p$Q&5kh5Ax3o*@i{U'T$4t3IP!a6+B~9@U38RMT*Qkm|/s'QW)&@(uHyY4vS(.qeOOcwi]on~1AHq*_8UaFzvuXnKJL:tCl?zgO1f~iaF+o@Ci#-:U=Ay,KQ)+i~?|dN~`ZR2@h%8_H_pQlftJo)X#(T,Uv/w6ZsvaBb2O)IFB>,^j+U{hh;Dm?:Zj<]/DeX3idIajS?F~ef]|wl{=K[.<`(l4w{z1}dc##8?2*d<~ixMHEd9n_n%"
RL,CL,ML,NSW,WM,WNB=6357,6117,5183,2048,3396212,3
BWC,TGTC,BPR,GW,CT=1412888504975,64,233489716147583165325687552,20196180429367767,"78.688262432833"
CS18,PRS,OVE=13200,87113400,"-73"
TAU,OVHI="67.703902","67.700293"
PS,WS,AS="51b00f390fb7a4b74668cdfdba3e2e90bebaeb1aae5cf6124d87f18acabd2959","ea058c879103a0cc544a527c03ced16affd1ac694f7535c47c8ee4e4ebc3460b","7ada456fc5aff346f74608cf0d27f19a80b9ff5fb78746bc48709a1b33d5435e"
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
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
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
