"""R39_DC_H932_D26r (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="cczsN?9n`3zV>zc;;!mPPjRN1{^v7'M|tj%5iZFTPtP[!8t63XJ*rHh7}Nb,rrk{(O[5BXgP1b#;WtJX%v<Y`mVAzEZ+N8sf:Q<Q^${LZp>c29Sl1:LdMJ>0<Q7`-ZeF]u7]#4?PQBXaw+7UIIa~j*92*ITm6(.We6HZvC(+N=~=qmY;on#PLP5s[ZaKy:6~dpP)qr[)s^FC/@lyb4ZfI.L]]vrmr?7Q#T(4X1%*Je[I`[DZo,Z8dT/+~v!XABRc=_LO8/bb}bJ#4,b=UZan8^GiN:RX(wdFOYy0.M4rZ^%sF:hrlam3t(e@f-EZ:>d0vFN5&.E%.aW9Ja:&@/XfXRudr5u5M/^Pm=E#9Sj+1)|:bTSANYEP]i>{;KA^S`2{3I;-D`:TVLP>{j'bq#~#!1%@ot;}s*cm*MJxYh]MwE~HQhHlaK(NDYPoQe~S)1XjthU0}8x^.v#9pUR9;ta9E|YtSS4?q?R|Fsj/;)M!$,5vY|G}COg,ep!MKO!9HP6^QespaJ>IaCV><Je9$hA1>9P}y5+jieu7/8kn]tt6DhYa2<rRa==k%e[~ZG+j@:VOvh_%]!C:,o[Vb{vv$+K[tK3uiGR3HZ#[)dvUXsS~~n`^Uhtacb(@U=)1r5EqtzcP{og;Mg#JhkoiD1[{1TBDHVM_a9T^Z$&@/H~h[HWf_|NdhsX3v1B?{p=iJ5.rr(baLD@)n;_8o?F2DP&{,V_H2Vk82@8qIfS66><OTf'&F(S_?*f7|Lru~KtFx)xA9zZfBHj?Z{F+RXz5r6BQ?1&L+z|&+19#n^f9YS9K*)bSY>Z^]i;]70e`km9l0!:THD?>#dAOXdzCuyz6lFb,UN-OoQ{8~3LF/Ai6~X:YT}t@J#87YV0|rZ>KS<51|9,)=Q]V`JE|3e3ZUItG0y%Tp^Jr5yAf|&|lb:XJw,u)S|k=Ogafa&@rfnv,Vj?%o-Y&$%9aEi@BRjq88pkNB`]1ZO#Q-vx{VB4ro@e/{U]R^^^%`7=opAcces:HnU2;j+tU]8<+eGxbWKN**N?!j0#L'-4N0A_@lM)>!~PzFL{X@'mX[xP0wi6n1pYX+_omlN<bW&W/w%fac@a/rL=']zIpYC8fdlKM]b(:tM?x)3f@hv{3orHXdifD2kJJv5CtfZ*a)ms{g|j^.y8DLZuyhRU/$GZsF~]}$vv(u>+L3iYia;-YtJ$X0tnpR0>_}1gcW`EnVq]&My=_j}E0OxJ:^/.e0+k^1X3Vk#o`TPX[lLF04<0e|HC_F`w*L[wlN-&]l}v25'`AmS-a5o1[moqe~J0?8Vg91NJ5$NQ/&@bx2f_;=}_Jvniw`7ZjG+w@61U:[qI-X9g$tt{V=)kS5EpaP(v0LtKaK20m[_<j9OGdb*W6H_hef%)uizP.,Ce97f8'B&B#8T]1I.?@#29e<*%Ph8UW`bNks?`uC91S9!RuJ8~w0[DvpS?]k!vQYw~+r5~dhxf$7wQ~^9cW)j~gyc2:u'/yjg$<K)CQA*j$0W]Mi[?&VMV?OSRJjg6f|LF.:#aq4G8zy[sijW1%uumJx-k@X1J>n8W8xi[)AfJm|C:HMyqGxia&VFr0.i^hFHMLG,aF]#jm6dBGsH~p<jV.]w6dhk4<]nHKV54M[D&2*9,G`xkUtMzyb1?^lun8>>S{Yx]0)!_]p2fTh'at',U2[T<9(zI`>wAZf|rI5fLkJ`e{ad@PggKx|..^m?8/t2H7@-lZFVS]2mRg&H|Nd0H?^kvMj^7!>IAq({WeDq.,![gOcV1_Qy?lqhC#9UFEo#q2iffx.=gEm5f.Ze9>HbKi2i|/k}]}a.@/8_+o?5E7u|@0Xke|]V/82okxuO;9P[xOZZn0yT!,Y+cs7[mIvD*}]Nr[44CBfDjK^S('cH~s;@fsHR*526{jSMu0Bs]47tP%mS7q.+EcVr+k{w<Mk`=vUbCOjE0!(`|9`7@jbXk68gr-cQ*]V@h+Jbqfx=P8n{66W'@Ly<[el/9`o%IZ=qqv3/W;,uj]9w26j/s;FE%?AKOu<mO`#$##HORqAR+)A[tt6=.o}`]Fw'Z%8{9l+o+`qXf-xkdG^fAC?y)(lk*Kj~Wng8rC.5`?8f;=C*7T:R`;Vp8*v_d_O<yzp|h(sld~=+R8lb/9,}|K+fuU%5nB=lQ2#zRdpdhmGPgvf|bZW<]rEpo(:AG]K<F[fIgStn|Te`mdte#xu)5U9}v-FoBkQ6g~.d=j}0N@6_CoWkM*Mnm(9wJ/|d@q9'a{Yk!8C:w~|)|3y?5z(m$1VL?Y$]S2&9J5`3RCOBS~4+EZ!Fdeh$8=D?Q*.>GRwaG8tyc`Ss;<&:<?qIs'..fHScO#~0Qt[It*(:f/#Gt+Ws:Qmpe}*~QFn,8^pvZ$omw6wM``l%5PaNO8+=P#=4nS*c{vMw8Tl^|]'~nF.Y}L_M)-n]uBg93WGX@#SU8vPF6TXR>Jw.hRNt!+=q@*FxcSI2e@GP)tCxUItk<c^L._3gkOm2IXOo!/Ii`1>&D$:=8}!;g11wpHjhW&`@S^ybNye|0gt6dnzfaimd';9_fHQFBH(X$F+:#BrtQL?_#ZGC|Y%yZylG;g1H&}{Z9J4w>WI`IR,UM]N3iwK4R1pU=!GW&4e?%Vz&,Zky}aiaT3D|/A<Gn`]jm?TnHv+Y]p.NKN<Owj@V/tMUDBCp28<u'!3V0!C~F_.h1%VFZOHreE/#+{lk}Y]q-^Nm?'MqVWS(yc3RSgj,QE~mECX<Z|%b.o+bDJ:B<LHk8p/PwY0n}<KW,~CS%z+[BPt5xo{Xz8-Mtt%X)@I`^gT8bb4!:O5__OTm]p'fIZ{O_],^8U`'bqyGIXJj{:;uMz~oWM^q#{Xh)8)w&=1+:jMg2x45ml`Ih_61}FYG-|dojD{hRvC1M<K(cB`ow?nPcJcz&W}?G'F<xX)`S^}R8,Ap+]clgx5:1D|nCoO17@j~!GT&Rn}'5K.6VT09GC_A|&b#'G'[vzSx:doWbS~.Mn8G&J)B]4hi_Pts!/m{i6#:/PiN_dZ.Wr}GN>Ji;k;g9O0$A2d?|94z%uqSp&oldq=!JuCjf1{DlWX|v~O3!>}ecR{DpX'BfCUB#27J0k5nXU:mrdC3-OhU~t6>xl{YMT+|0ZmZ}8HGz?&TVW;cbIW+]=(+NYla}b2QSK8qwY{qjP~},dT?nN+'g#X5A/Xvy/eL2m=9D`EX+79^Z9J^u6w`m^gQeuH$XdGK8W9A)ec|P;i?z,j,<v4h_;_1S=KQavw)sfxK@,xYaa:f2o4PB.M-+ShzQSR]itCUDUXEi-E(&@qLGB*-`z0Iw*J-Zp>balxB1ar'[.*QrSTW@9w1$;Uj5B>S-.ZmJoavPo-RlEz9-3JkSt).26p6-Q=eLeZ11HNl*zi+ZxN9fV<LRtL{s|~Kd|u^0^l/tf{;~x'9D)>Juzx|LEj+KENFXLZzE:=*d9|U;kQg8XDoG3!5mP4qtS`da$rI!HgOK~'GH;|{bI(^c4F..el8:=N4G5$`JJAq'iiE|]u2].'22=}yW<DqA>AW4ar-Z]_~}n!ntLJ^pDxu'sK|p2q2[J.7>(4?<E>=vsH=!@Cx?Ze>Q1,D8(@UNz)5?N+&H4nauv!RP-K/'etv!6~S5QJwI+yn$Rg#xGgPv@BK62T1DY8>E|6<6,%}`=E'rXlEYM(#Z6J`n{@yi~)>8z<>#VBRaqR*I%U2glo(>BhhjzGVe?/c_dC:sN3]fjyviQzP`;;1C)7,5xqukzGTGhz^%UX2*(&w(9HXG&3N%Ayw$G`z@UWb.Iazvnu=}NyktGgu!,yf'Yg[+VFQE*/eFjxtBM#'n@LW#0y#jO}o}:0p[)4Z]FU|[)1'S&/g*1VJP,M+U(>D&Akr.XsFM$-'4|/)LM{;6hSk`67e#Ki67nHZ'1[XXu^_.J=,]&l+rTE{Zn'T?{!Q:v[iPU;J19R8TQ/>~c?gGRlBI0d]J@o(v1GF^(@akSo60<-Kt:UQ7#1!hpI2@K]4.x&@J(,eq}:B=QE0JxSo?n2!2y*-bM%ix;f{@f;:b*=vH/L(9''h]g,j86$5I4$,b1K=_mbKE:+1|cc}5c)=_3<.b2lnAKXd6M.Hx]l*9=;!1aJSq7S4!;KyKDP^#whA~uBPb2kAs3zoy2IX2DZ~O0`eAa_L?1,;siJPAo}lya;#5utb?{6ozhOeVQz/[W6AdZ,AXlQE|yX-WPyVzn8>L1*fs?^%C*KekimNo~Et;FdAH5[?nG8<4kz&DhKp3Iq~qT0&In{oKy{(.#s*,:Y4|b|j*gzvND3J^}Via>-VTmZ,&r>jke+dC'P.:X'`,7C:,>S4&MQ@cto>.](aY_Ke,[Gpxvd<0,1)F=3-co?]+3_,ZWAa@I@15P.@/'nY|Cm<F^,Cg!ekcTnp#Ego:-z$!O/+}FhfhG<9qt;KAUa}M%|~|CrBf:;(X24V{lW'ng'_e:H.0M$m3/=$-_c}jH5zpovE7LB.;T}C^&Jsp&d|Gc/5e@GeW<W2kT'YzAp&5YIO,@f{W^;u@;$>^iQOWsR]L{WjU]C9dN9b,[>z=+%6`?mVrJ]3'd`nj/fLT0&)L@7u0c'?B`Cy{rFnLRz@?SG//08cnlIz.F`T*Qg3rs*u.5dWcAG9jX~V7{@@:/XY/Dwb41O)KA~E5#)E0mlnUb&B]lGUcx{)lU6<^[x#<~ou7}xxuBaha&=<Q9<=srwh>?8Olv&HIUbCEP@r2@c~cd{.g-OJ5d8Bb2U^(r|KE=V]wFpC-4R+Hg}b$[l[rX=&<D|B`O6O]g+k[vju0QqY^(`j,PWwr:f$[dGb}&!ruKDAQDWiuj?D-~y5)=yoWK>*E]h[p0w'r;Qf=Hm$Aa]}rDD>{XC~7o}K.;o-jC{}nJ'Mgjq6g@gakt{WuwN9!Tu;k~=XY-l'?!.GI,N]s^W7W'!ox|LQt?(%1Tom&ieP4F.6VU}7i{[D)s'1V=+*Ig[KfQNrn?kDce:zq(MP'fHwIyRGp^*sS+$6;<UyeN4XHZU|TQBugTNyKj0HPN#{^sMCZxAx26u>M#]8kV,2W6$!w8taB^vVSx#`R(L6x^=)I!ditCynMAc[>6s1JiC<&Byv~YwJp>JTB/3Uy-)!ZVT6n_:<WgjU52[3Rdj=+%6i1Ohq}bDS_yKeE]=Eq]!2.eIip@qZP6ifG|[i.MRum}d:c[TR&ews(vzN>nllI+CI@:Dp3=7VFl,~6|6-@h@>,Hbf/z5*?H8c'yzVs$Acv@BbKC2Yr2H~S>DyOljx<!V'OI<=%ot!u}$f:QgN&p:e9kF<,Fe*~7IkwwL)?[TXvQ12]fB=k+LJkf~lgnj&@%q@[~j^*idbqmV]1/M&BBCm7kqn._S,K<m9m4:+}>*BS]lDoS^XSo3(t{Zp0F}Kmnu&5Q>1D[TLSfc/8PK>B5A+%M|qQ],f2]B`n^1%CJKz>I>[IO=#$|wqoemD=[}?z^y}%ZSv+Vp9@Vu0hS5yWk7Q%eef+xjKhM;oMH}-29VEh8rG|P,lZS$v%m=N`]tR0Iy%}3^{y-*bK^$^5d(H)W5o|W]'g4JftCYHc>!:q-.5NIGUZM9DbF&~1?@NhhtTx6#vA>ZdOa#U?j~uz~<U$uV:Uw2PVm`|#&YZv|KDsid|JlsK%6Int7(GSA@a1}d$!~/wGPL7Q3Zv'-go3%L=#/Dr6s|n5Nh(6z0P@h&]Uh)b5y*~V^}z>tW!:3J;-y6@!a;w~f=dPeDI-@GeT&-/5Fy?R]cv9p+#u2n'oqYy7!'G6g-lMR<9V^q7G9w@DwK)03z%9)!Y^++q}L}rvIXm~_]r1Hb1$*~8Lx(o>I.f`T@gNe//AD>86a;]HKf__u8JkB**m[S8Vf=5nh_Qi}&tTPH;5NiK7>5h&;8zePdgb(^{R<5ca+%yB$ektfvVmc6~l=6GA7/p0lt;#_>2|@1LKF_g.j#!oo$pLC9;'stlyG]dj2Nk8:w>5&J-RfQ'Ufl~2LTLVAK(@n=r6W$I6u6nIE0Y~G1?Z7>}($=Di$:U&DL!6vUZv(^oN2zgaDeTND5!^/W=wyV(rS)CB>'a~!%PHLUNPMV!H&FLP;jrs%x.:SAOMCW!u/;uTJvEbiZYU1x+|UX{BLm/fiv1,)2XZ+IHlg!20#^.moYat?''MUTwd#@J*G=)qA:HY'*NNg(RPI(:GqBFEjJ0_i#+$G);giq2S'zNKu-(K}B'y_eb[Y{%>PQk}&}@vlxS'79/gPIs]~8UsI?1nJFHrEN[0!h^duvK&/>.h{:=3eFzn6E?(?/v5G`t]Q#k^w5-3Ku=:RG$cd{{g%[d.fH6Gt}p519i`D=482+hUt.s$e=wSM0?,Y6s,L:rVIF7.)$2~]Xn,[+O>{@|R5)RJP2BD2_v,6J3Fo+!O9wq~H;-h0eG&n^Kmh=@g!0%Uj^NtWPT!*b5*fi&+.q6G&dmDq/N,8x.|ZUZ#W,VrfO%SOo'~^rhoUxG)mOZ9aj5.tcN#NU]kx<b9(fgzK=ef=?B37XT.Y^-k<Wx8tk3PZc"
RL,CL,ML,NSW,WM,WNB=5260,5084,4828,2048,120240,3
BWC,TGTC,BPR,GW,CT=180466090100,64,233489716147583165325687552,466675233915270614,"80.241916288361"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="fa2c8f28d14e21ff18e7dba7ef359c972e40e4eecbd6fcd57d04760dfec46fad"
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
