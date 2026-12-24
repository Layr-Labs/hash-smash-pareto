"""R39_DC_H932_D20r (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="I5sjs=!Uq$T1#mQl<S$w(Qr?85E{?DO2'?&o(OF!u<kBCY%'WDfN|H2GgbkP%F`yaJQA9)uZ5Rh2iqDWh=//EQyo'%P,?9.}?J'rT3KRZV*bM&Xb(Plv]56ppg[lbV[A((p@IpI/3+~s9n5.*',&-DbUE6HwE_Yc-(Mv]hLu8~GBA:~V*)_WK#1^*n-BpD05N@EF^>xImyQle&VM?KSmgt8W{#o9fZo%8L!ja_[r{_/PUJngwHp]eokWBcY]yegP<'!Olk[H(k_EA4AV8}@Xq=lS:rMb;H!qMP2=5;ORG|jXVo>Iu1O0mrxw2.clat8:N@rzBqjp(j5``w3/U<fv}rZ=J]JWFdfq`ITnljhZvD|X^eN6AJuIpVbdxqd6H[Q^uqO|dGjA5GrQcV:<?dE(ZL0WuVr7(M8608=~9usL!3bkoV.gXJ'kUA,}cnU!g[_6}vMkOR;,23WW<Wb/;XVlNtpEiG7[CS}Z9:wo,~2n.8mx215Mt<HRkS;4hs09v>C'c)i[8IV`m]ndk:,gdG=egUd#o`}LA)fm+#3r,(k1#cCV#RH5yq_E{&eUT?4WU(8K=RVJ?0(?$4qq;#$^zWyFzx5?=rf[dX.g*2H:N]}~/D=Y}x+AW}?}xI,U:q,.R|aCVx}@lu_Ev;e_<`M.U6xowA]H,:7:Q.4q?x0XqZ1%80DNq}e.H7wF3Fv33O?|`=REv|j:i};u!OWC6T6XQa).>%sn!mh0`Xry`xEaKrn~=@&Jor@_k;t1G+6.(W'i8@d03*#dcNRUYUw9:EGfc3jV4MSp6R6iw/z_n,=T`Uq^lu'9SGdK#?&)2$ZS>&EFip%bYDxsUjmh|;I3UP*BYTeV;@F7';g8e8.3k=g-|fl@Qd6$Cd&D6rzJ6,h#~q9.@OR(h<bJN;%rK-7IeNS_Ju@zr3wQpiwS~?gtSq~}^@25Au=VF~XTe{Lay2QyqI|f,X]D-a|Jv_'B&<FOL*_v-hRk?4hO<Jz#LqxnAH#+oM*$>~PME@w;x4p9$S%K7D_<;rZkIM?s8L/_h:L~ZLTg>SncNL#5hP&G+(oP[xk-fB{NEn:<vLr,6`,#N$=,qOM/*'c&fj+x4!@.|'G72U9P9UQyo~KiZR<?rEz~,!5LN*4c*-4;YTOHbXjxI@0=7<*7@N@p!OuLK6<A}'rB:XiUGiS1zG;&XcW[P=>4_l;-XxWwq~ddxG8tta4#77XG+8N~m3sBYUySGW/:YYNc!vf|^_~p!`2,wLfdnLhcjbQsqvXcUt07}bhdX)m:aEo+:Y'{>KSi+N:n>k30D[f,76=Z*!X<4oL;i}cO[C(=i`OMs=Kd7>GJ|_!p7];g}Txi9$_Rqh5fX}aZU#REt?tF=_SgT3f;}(iGG81'mEzqs]mOJBJp3_<$Smmj':C0A!5qi7TqZz1$]^Gtx>{{d0$x_:MJw-2P3}Fbb^/3.P(5BGQU5'#(J5%cu1H*4+5!@F]XK[dIh(z41Qa`4r)FlY*y.?lap2}/zZp:[^4lZ[UZI!nbz^(j-/c@?{ct;P1sX8y$>B0^3MMuk)O[d|s$|jnu!sh(>*RFEEg>pFK:XM`^]YlIR2i%ddA(gpZL{ek$v',ELyK1lzFi7n&GRT14'Y*Vw4Py=<J.~;6d328(=qxjn?KY+J{Vwk(SVg8kk[8EQv:uzTyCa$~X&[(z['w39Kcd:0g4RXzGQ$vY:'/QvNJ=M|uE~Lq:&Qi0/Nlzu6iV)bKN|5OWG#X!VZ@'@_Z?m5>F'~&=$1nP(A-N;LK6LF1&)_^SDCJF]Kd5A6svlk:<H)azwjpgz>1D7OWGv(EHFQY8]HVtWHgz^@^0xys}:#)sn?@mA=Amm,-4B]CKr.0;mWMAo~Xff]l!#N=Mx=YQz&/wa#@(^j+Y?u_MuV>}Z'J`f;|JV>vc5kaVJHa$#w7>hLV>=ySIH-mlH&mu5=>v_<RolH&kmmT=^yy}8*eY3F;z><E;#OC}O;SDo.:z9Eb5%?_2_P.@XDXA}(Oc|dJ*)0S$L[lS%=&XI5'{/+0|SMMK$'a@_Lo'/)H;rkAl1O-.QX&_Q]ckrR_&7Y>!++q^6+`0wAfiuOFiC^/zy(V;R4'rIi}dU^}{V:~>;g?'m{kOzoMr{N)fCRH{nYOb0&M%JGM%'bUf*c$(}iq'J[T:;}G%W86YT5*DvvxG'-{(LtUW)1nzn]95V!Q[=A*0bT_5.O9>n5C5Qf-7wShBhgpqe2l6T?DffrN0IKxtOSR_Dw/)[Gx|HbqbD9]tY'<S6;#YRaRIJ&sl-B`.i#qa9'd-x,;?x+k'=G<v{,MjdxN@~I*6bfLm0z]K!-y0Kc$Jr1txS=;i3)A^c$:;WR*SDHX'E(Wy&D9&w8{U&cxHmPu:u{V[%[|G>t[rlA|ui^sWicq~N[9u[gH0o(F#_hw<o@>TJ19MzG~]Tfp3X?@!H-YM/tw)f#mx1_lGAk=gzE]IgB&AVov[&ZM)V}~$yW`rK?YI7P'Hbt2N7Tc4-Ld7(/oI@y3Oc0n&nvp7oI,EsQg#Dy-HhI<(<QX?O?0g?6ejzv55#_lY0mw0E|<[}X'SuF%JMQQ`((BYi,f^>S3N@1al@11=|J[$0*Y}@ar?;.Mqk8smv^_-IinonyhZzU9|0}qHM2;o!3>@<FfL@e%_I=Jq_0A'hvE=JH*cyZxy.&iyw}s3k4bf|Of*J,58Wq+^Ih@ew$V=72qhlgx(D@kwK|6+yz4|E<FQ*n+&v=j|b$*)[!qR]3r[m$riS#}87t>cBlJZ`@3mIo@sI_?I7R,56:v8:Et,SFEX/FZ?NzIukO~Jvm2Q~bNmY!s>24}x723,WPyWVWTu_kS;+s_!b$(9F,i3/U[lxRtGkhY5zz~1cmlEJM)QxLk|oLG_:I*)mHQ<ysJ|}&lw@s[9shrrVYWpf6/}7AoZC-NpB/hNCu90{Zr/nc=Hj|rJciGGICxlN5'BkZTVslX,K'QsD`LX1e8$ebX)[9*6cVa@FKzj2tEcMg[:m+D/M7BDWm{0,O{)[=O$oa3mRkx|5%EwI@QMCi,/+Ye(y^#?<=Q2^zd$#]w,oDVaj9I2rf^X]K_O#uK*S+V5$[a5Ra9g{$ZH8'@BRHF}i]o4&C|HUWB0#LN;W.cD%O2kC*ywbbU/lxNz#N}%DX|6_[_FaHQs63]:MXw?AfZR`f]TcJ&Q;Kx=X&8-U$,Ex[VPERWoyU.3ZDflWH:&cG*#{c0bxw~5D73MXbkq>]JV(=:>3><XKGcjB`gz]~-]v8at-yrT^#$JOnF]9Hl384g?60W%jt!K8GFkw&RC4Te~r2{=bNLU9)~LW<K-IQe&y&xA?iwC+,(&u)F3=K#YNF_oAbR]{t%OvaSW_*=4aw;-^:!/7|rayC:]vmrn96~)nWz)i~v.UQ<ZlX7FFn>oy#r6_q?v+~nN@QgPMXs15=Q2'REt~%[wtG1|i5rM}emL|[;;}u]/DmH$pHQhDkIm7?>:rBw)O;faelVKnn:;_8O>JBMy^5FGsgIrVe7(wut^Lpy+~[baccTi<PYY|8X=;.Y5AwM-=,IcLZA(st>|lf)GsICH{tBr.z!@o_KLrW?>:|d4/O^]ldq)1,F&UOOl8#v:02ODKF4+]*6zJN@~!+}6k;[tvH>e'UBfe0*ehY]5c6yyw`m.8-&(CL-k_%U^;u}Xc>V8o7.E?,AC|fvXylz=U/:NH]lVtWK8dmnBY@5Qz{L&)`mLwC5'0xgv2/`X>eg.%U&%zks>Aqv+9=6L<.4T?|,hJ2q^!W-|c~%TZo`FoyL!#v,1}5OlY:w?l?Ze-fi/srrP?.!e@E'ow8h!w^QNLq+wOd!TGYCO[B^cA4JaI;z]E/}qi*jPZKEn%,=NH5+(=(g!Pn,_=Gv*sbp}sT/IQ>{`OCh;K0l=@M2:P]BA)_kvNGAXsxgp#r3#pn!5:T[;gm?^otY@vWApq<Uy3o-`_BZ]x$U9.z*pJ1d^>8D_i;oHOYZh0)rfi<[G4BYwO{rWl95pNf;epN1jLge65r.<y|xnZ_-b_Cdpt~sz;#,gck(ADRmj6orym>UIW.TzoF;((=b[c*^mi)Ad.u)O^)RE07ydqo7~f!!#}`!L`7ZYIpU=sKd&R/R<w_'b++Q6D~t~Yg:SKXH{m1Sh^E~^98%sb}%GA5#K/c#zkf04ToipxUf&=R@TR6oOhiw+jsx=(Sm&oU]Ww2ZrK@fVyh@}=|,EQfV+fiM]^Y.4~a_,MREEgphfF%R,LDg**CX-/Yd;{/zvP<Wc1>xqTi^[mYZ+9HwmRL?hyX>;lP.,;>HEL{JdMuO`wyK8<Y7$v#R$*L6jt[S4T_yc*C:>eXpe/j0m9_@tc&-^}E;<fn@n`[_7b/MJmr))io7sxS~8?cWZ2}&<-#R%R1ayLO`N<vc}F+{Ud%H<#d-RF4u(Mtu)c4v5=a%sV0V!m{Eodq!!/#PBIFLatPWbi7'TL9Ys}n:rX6zqhAZ!%DJ,{pNXfp_{*#A^(q%Z$V8xV7-)yZl!M2;9XMOwFU6P&iY(cv$wOX0P/`?}I<sF!R7gY:}iKW]bfDL#8NuW9`7,T[{/JQN1a5f(tgW]37}pe(:V:}G)tBuvpnh8/p6}4pGN0>~F|7M^xg!O3/Uh1Nk;@Xs-&[G8@_QqyW8=C3PfZ46w[+DTq(V/5>k)L?{J]52^i9^=.)[[Pyve48mU!$|kO~P)ood)/bkpb}VLO^4sX&iC41Ygd]qc-ZU?#6hXG6Gug`3iQiq$21sH=:MV}l{|@>f*^siUZKdUx:Qr^@Q);t3h_;)CKa+ho|'rp>skdHWARk5bUT/cpe8Qv(K+?>*jRJFT$CF-X{86hhZed.+H{CI[|=k3!fOw|P:|;$w<}742NQu4PG!F.]q7.QWcUrz|!X3,;?<^Ja}-_BJ1hClNV*P9_tX.*x+GJ4N)+Ug+#q?8]DK.b#AI8S7eoIEt}Q_7!IX;:x&Tm`*S^;7(Es#AJ_996*CU'JWu4s1iPVczs3?7G^,ir{{tRw/ggXV$rV3ZMfG6''c74fMg2C%2%AZTS?(}e<v:t|A1enn(Y'2W|oNRxJoJOW3R?=Aq.MAc28_}:$3I/iQ1c'#![Gp39W8NExxSCeUG1h,~O63{.K4Knm%N?]3oT'!x]n-%>a>g-|+`0xlpIXl4?LzG_brwgx^8gc=Aq7t)}~~-5)Aj;qZk_]o.~MR^8{A'V0C'z2DBB6F0);R;%z>C8]w#(M,'e(lzD8HF1NKheCA5x|![4-j-HM.G4Rd.`LM49)lRMpXr4*dW[8/7NEvy([y;0W07)%msTobyQ$F7Be4p:y&><L|:~P%7DWkiCE8PH;/W,BNF!Q:kL*%mRoXpO7q=8^=8C}<<=9f5-T-isW_7*vU6ZI[,BOr<lh)Q9kyLl<{stW1W6`/=4{SO6,@fB/0HeKK;z7}r_FT61DK`@z`X=IshREN+,rq~~7j]26oD#3.n`e3}b>k[?:noZ!_N,b5>9&kOlkR)A/p{6wm8m.c)y<1ep}mE)StEI2&t5bC8Gm(qZ'RK&-X'yR['FZDrZE9zy)D2%9(8|mO2Hn@xC@q]/nC0xCfZ5!?qcq~Sx^Xc;^35uz:>#T<G>!pp#/Y]h6+=*88bI@uIv]J{M|sHu.qGqdG82Is/H+gVCtSvxu:MZ/$!5qX3K?4yZ1BjIWGwGmuyY:P,z66Tn|d6o%0Fl|Ajd`JvX04kRq%}}7C=39gA;g)u%9^3/2vVi79Lb)/@#9#CH#2&{<<8bN00Qml!wr!6a5IZi,cP'{0R@&EWHaT=hqEZV|8pL/RA!f<h8W'_COonY5)12h[9>n=^aM+3.2YJ`Azy|8gy,XTZkn6.Q!Yp?0827X$V`O}8XXf)0|I?&/M*V:T`PBFi|3S#DO_u.CTx!kf*{)tIP_gwE!|F67ciLP+W;C0ZE&CE&ar~J0nWo`Q:V{*KP}S2DaI#7_'ek|n7t~sxH&I!0WuTs!cQdB0(fm?X%I?>O8Ge?0opfKGAN%#XC;OhK&]!tztV_f:(jg5Nif;;W_&Am,+l,MxAtb1iFrdW6ebZ+.vU=ig*Os!iHD8[T9w.^(3g4'fwX141Q:/BH|k?3jBs%PjbhnplA>PQc:d(v4ox<L15&-Rk8dLhU0/d-9f0$kWIqp!1;e{?S!&1kP`TJNTqsr'}03&ZSmB0;:_oRtD2j=n4kY`D>Lw;=z24f:jBM,j^uniPpq:rELP&*1?O75M{ysj6JLwwxR!%yz>AY~+C~-0m=l_yHW'sD9D$:WgJ?U2D-cS>`MP!;Eu`RM.V$*[aHN0<M`Cmb.xA,NpJ%/9!/:~'e[V/&l;`wRBzV'E'kfQbh={^pjYi*!v`N.H:V.aauBheOPawP<UPuh,pWbV@#iJceX{$?%-6gN(YIc#(gr7'x{G5va']|Qvb#LQs[{0>wxKSA4Ak8BV(]cR2RR$?e.rbBbCAC6M~7,~|YTgR8b=g8+5/YC|C?$@[,Odd<~+JvMDZld|#D/&`GvQN"
RL,CL,ML,NSW,WM,WNB=5233,5057,4712,2048,120240,3
BWC,TGTC,BPR,GW,CT=192014702299,64,233489716147583165325687552,466675233915270614,"80.331165374106"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="3881e04d8ddf0b8bc1dc66873767fb837b1dcd7019019286cf4a51e65b629dd9"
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
