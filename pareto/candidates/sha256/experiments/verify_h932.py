"""H932 Hit7_EL8SWAP 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="7[_iq'@w%sWOL=aDW[jF=<%>z83,wT'h%l1'Txn%/3UC}2b9l%M/_,mWT(Upf*y]mYk#TYxf$+Q&q3[E7dX8y*UuO)`hZ8kiA6`UNkN7MGf$E,2!=&!wMux9L-R$(;bDvIt`Zx-LZ64,ZSd!-w-6[V]347k5Jy;gMfyt/FTInqK&7)8'@9;|3R5B3|oXE}IQmuLB^Aas4Dt5PRF*FlX3~#4aYy|Kher0>t#D/RKyB9}b+5_^mZ1`&k[1`*NgO7{8|}17W?Qj<W(:o>8{V!b;;_j<JH3>J@oU$pl888!3asmP+#P#5O:cnri}>@4Bbu4*{DP~HXY?|vo^nTk;+e?^h)5&*6&]?(k[W[l!]%eQ])r;4|PR#J|-+v5J>bmMF(GuhNJlax9I[Yz7?2&~SY$!Sa)Pj'{fE0hedocqg^N$+St&mcE_&].mNz`e].!ew!LS52a<W8o=Jxw,;8WIPmg($AsDa;6~Zvk'*DmlVe$F:98En1}5;/]QBd|1f3i5Q6w0*/@doeS1bE1t5Hp#5^dB9]D}hK%C-+qoaL]k<vq!zBk]Zme?4p3vg<V&9BwiG&NM(NY{31~I9$[yBkU%AJy4Hi.+r]oi42gb=J<vo<nJj[[cY;|eXTYm,C,fEs!UJCgO}xYekjD]88+w,1r</[P:Uf-Og:jDj;$x5eY!E+qW,y]?mh9TfwLrHxe_'4Qq<)JO[X0o{QjOo-Uf}WbK;Y)So:]v0Igp<+4MsXA}z3(KoyYws:1gP>M((RNfdq?ojw;i4H[?R*n8(L#ETYDS4uso_o+X|E/g`1(!.e*eauXfO.]W_oW;Uv+5jrdWut}_sy/'t=VgS9!d-^~L[&-Pq{2o(<Fl3;W{STVZSPt{7*?yM#OPC.sW{y.J;9w&o@STWUaSW(7|7#HDr?z^K5GRQM#GJf-tmHhR%&/S;4lkaust6qKG.Oqrlkut'sP)rAv-C80sKs*h,eP^,Joq1!^ir,5N`^9,E&a:=~>Z9D%@1]=/SNzZnWCPvp?hxxvI$ThK<Gj$X[<Ak=b0g5F+x|:KLzy8Did>pN/[eW@}UakXmIlF:.2_^-=pyR:9FF}xH_5''hx/I+YekjkK=|ppzgK=CuCgtz5mYK:K4-m41]ELt@iXs%55,|^ICK%1SL]TW~]4N^lJo@*8VU[Yh5fBXSc/|]rrC5R}H+,x'`XBQ|bW7-93c{6-Jhe(0.(p|wXk*<xLt#JSTnv1xGLL>:tFc,o02zIW(]>jXm,O7~lhRMgi]~kpgH?VTHks(qr>nQA+%275iQ:Z[*GJ<*ToIjT:0FsRLrp+&u)w)!Mrg@[(j$E3weX-+MV6OB+SV05-I,Vpy;3{;5gR)q$GL|kb?kb3E^9VX@UE+?$ic~CuuiRBFBw+,Cj9{oN]H!r3dq]C|]V9THNM5#Jw/rcWf#&j_7*&4A;8>U5!-jC!YO?Xrr2pAwQ@'ZHyC87dTQ0w[Jk7Tq6Z{T;]!4c'UI9GJZ<O0lhsg=ruHiCq,CVR'TY&`mTkUdQrpu8L3y:3w8RNfIm./l0mVcvI}4-y'yz{fYn4vqs6pi>B&R@<f+T?AU~TA38-orB3CF}VSk~HK=#e6WxTfB)*Anl3W<`.K0.*>aUbDPTH^fGUHh>y{+%ejDiGy{Mqqy:y`6BKX0{etC1imt4}ofZ4o{e#DJF>*PbMoT-$xZ?9*b)&GH,@idx)x&ToUaTB.A'KbN>wzE?6[<'[oO0i@[<Gh{Xg~`yz$Jw&6-Z+>BaW)WPPDnH?|M~~s6#vr8~[1QkW%m6Q>L|7(E3jyFd@}AX(IoE5x@RKK{AlaY&XjVa/'g/X`6Cl}$,BMx'}d5~eC/823=wD.LE3-`QNS&HELgP%7I3}SFFa2?X@7%:;DR9{Mw;C[xYx?8&(veq/=9@`pI%obF@f-7;!CRF`=g`hYt?^{i]fKSV}4~JUpTGQ%xzEo0sKySjOhV:XNi^x15m=BL}rys>uZB4`go^M=@F&rP{mll>nr>:b=~x28,`q7QmuG.ezlm,:IE7%1#jneZJa7v/!^}[.qLU~(?M@)oKm[8tn7`0!*[5'kfMaxyfB[1@,!ssW-g'i$O#oH0{FV;9v%nh(iIk/s0'eQq![-U|$)rz]bSzm%x>zb7?=39k$'KJ-WP5#Ja:.>:<A?CQM'cj#rMwhwKH&o>A+&?T)I$^_cMapHKc/7TS4l;5bW^?@xgFq*=Lr]vdH(Nw}9h:K(<m)=TtYnmPH4p172a<!|A-**v6tw>4Ze#EGqX)E5913H|)1u|df}BE<}!k;HDHA6=#1'!E3hXcOt@$0/z44Wxo9!Cd>`'UHQJnsvK,|&!Rm#<mu<3eG=ZOU8eI[d@O${RQ4K$v^C1H/wl1^mgh4y^&5gu=5Lc]pIU_xJ1KoM]83Y0=i+W^v6Zp<;r,,f`iAt~LeSM;rgA|hV.G#}*TBJpc0tnl,s'hCKlr_5`!~70N+O=eCfo+0]nHc>wqeuayx@l$xeJ/CjktHOL?kuJq^MkbQg<)JEmLi/):6+9XD,f(FcO8<R&M4'j3}Q8]Xv}6P:c9ItJB~r>cM8Ou/1gQQ2QP%+^v30BTqck~WP80z1-Ubunc]/r(!D)uba%cCMQ$-8!2b2s/KP}PpU|dS2'yYs6T7G/p3,imY_;6$Wi/6aH83W`k~Zu%?7tFiS,UfE89I)UM3kN0O9{Mu!HFR{m>|Pb)=Da0`iUQ2j&lC|2-p6mdRu%#E:piYiTJyL^0WYw51-=@9*5{$(kC*ucz]wy<$R>)zT0?QI6n.7f_bxulR(h#G;$T?zQih'i)4;ZM[z#P5]a<rP_:,u$7h=Ks#jw0rMSdfm.g^dgKniMtV,!-Mume'uC8mWcC!sLpF#%O;I!PyQx'qsy'IL(t,k(*+'.Aa%G~*dV77Q#*=So+Brk3bs[VSv-0F:t<PQ(q}%5l:dG5{&w|P*;<BXLQ2J_REoh=ThI/K/^V$be3}OhJo_8%[bavmg1wG9Ky:m%V~;*5]2|knZ:%]*Kxn6(+BhAp_45,_rRv/N9dY;5hn(1_vS$heAaFG{}*>hf:3AkpSx~@usgT^*z833Kc+f4j*}r/'2[2.xBPk:VK<#V-ZUibm~{^2'->{D#YtJ_%?b}u@/i#MjshrNBV6EX8p$R[>3TFwWFMs,@,<;sm2w|Ox8=C>w.-!jy/l@=64w'k7[N1aoXKv!TZM_HM}`qpaY~jsAWve/34WOJa*yiVZSXt9I:i'%d$Jx(*e?t9|~K%3<yu&3>$n'qBgj8m}`3Ar|$jGegT@'(#^GR.=?c_X{j5WRfsU1tE&~qvQ4ECg05a-Ph-ct=?G0nxLbOx>,yH5os1W4hSkx/z$9:dV!l_!.PF`@_`OLXd3&T+_hZGqi$uN4bhK|4$Wa:U_C)Tlp(T/FPCe?I494PznF*F`DV*}3ETLr0(z)wO)9@*/E,vd0vvy|BD7PSlX3lC),U4XQ<Yxmx^oL}wNN)>KTfX__*B(|ydAPuGyN&~S0cY~Jk2jE4*wML(EPT[jSv>:VT*CDnc*&vBCwQ'eYP}AW-{8rm%6GQ&B]W~OFe|vM(.$d,)'ZO^00PlPm]$N(LJf]u`nI9i1H>EYo^Qm|1yCxPP/./8x8'?>Mi`aj^YZUF)%o1#Xlf@oL6XTf-Yt[/E=c/o;Lk}JbQ!6$cLZy2yh:b`G*,ULW2^^R$&8[X4vT_HdnU#jcmh3IKdLLcDI|@4&n|rpt--tda@'4.F$1`Iuf@Q+DzO*_]K#_{KurR6*eAh`j=X,tERDdAsQ9$Wlnu]C&fh1^51t^LrWVT+R@7H<r@oG!@aOI_T2/'>2d5|_Hf`8$]KuYQT}m%nhkv_@78;lu(7hGT&4''>y@VRVXIY6aw=^O0|TkMWsut<}61/.5xtZrC2l<a@!:E&THb#yCwG[/4f&00`_F)]%gW;((_Dv``/LM|L<jZW.:Gx%L[@$j@QV}?%{j&X@LFe*Zs2Uz{|eCk_$1)sH2_I2/lj&J;!yu+k'(XMOpeubPh}c>dpwXtG$bW.)UAidBD-gNqQiCAK,];l~0MW~q]w4R/$Jmy9%BeXacD,<H~RQj?e?+}.qH[Wa2;_O,Ur&?+adG(y'@fM`_M@GkMG3AQY0O-DGngO&V/6lX&qyE1v4*_4tWt{mB)XOHf6oa~1x}[qOxE^]oGPPdDpi}Sk6B)O6vI&0~cIi*Ay?+]3ZB=Y+jTd*Q.WKYe0e~;qO6/R2i!m*!i/[2g&CLZ(en!b5)@<;!Pz;YR'Q[)'{Zo:5fMy@vLQ1o>=fo^-_q0JK3.L8lRmq5BqJ`F_<%[xn]~HCS?`DZ[I3ECws(GV1^z.c}`Cu~6Q0@M[7#~+/W4,p46(nAWpaBvL0gzhWfs<66X9/HjgVfAU|wTKo~4srSLFYAJk/iXX@Y9opu?i<)qhv4V<,+@XPQ~0[}%KjsGon%FL[nh9oH@b5]8SI%yohA;6%r!=B}9_hoNI1V::[G;#3VO{/jk}V-3/a`(#xU|cb{Y%;B1z0HaMZ<Gpx1Yd-RK<[};UJ?BP<uyM(/io_JJ4kf@iac]$g!jir*gMPq(=~[-r0/P$58g]TgDkX%k,H0[bfar0FC=4wcJk?9BD*u-kH`8~pNFw3ZD;~IDiAz!kcTThylybROnf5PD03dj@xgWY(o3:oM&EI6|0/,F167F`r*0Pd'082!Js`V@A76![(pRpBDjm2giaNS:?YAZ83^Xug]H$I9rFqAu'C|$|0BGTc`NAVln-[5{o9k7,LBY<.(NzVzS1ud~{TQa0ls7N%%~Gp)W5|lhx{p|wIqU8dn-B|[1']u0jydp4Vefg[a:`K=>erl-IVWJ9K@G`GX/Opr:Zfja/O&#qM_CegIg)A&g$bRFd(57|-K$b^SkAo$3~;_)n%RAH-/AOo:x|x:x_{`BHz:`*~Qx=_,Zxauo~4*%D!c.GmAxm%7/f}{Of@)kZ~IXP(Pe?}{%v{op!eEUAX89GIksT!l,UV?v0:xDhp/^&5[S1<zl_SY9f^9)mxI>17@|Qy[h#@''w}RD55uIQD5YoAc>T]2a>%;0MIa/]3Vx;Nd{6>xt_t+EBRNFAqWH]KgR3&0Dnn5+G++|XYCt9ZF!B^nRstEr*89HoU`3udptUK~eBb-)y=b+Ve'DBapIT`dz@'n~HfRs3p~u0:Oub_ov'xLi4k-$Hg^b6XNb{8y&X77o~S<Iw|h%a`>3dQuDZl&scqZQP}JV7Fi8+D=>kt`s:+C<6~J4zOAG:4uM=->GfiWfFdJG=lDRF=^$l4Wr08JGofEM&A9CkIo-bg>)!*TkNzYf/4`=YNQsDP0;1(t~,{UjFk/qBs^Cv<zo+MVOKzF`t?Bi#S9y^UVpPcYx>OF;s2Atdsj57p/U3ZV&-U{`4lI|]%:q.h|$w]K#$va%_8@yve%}Ax|b!BO0SVg~/;/TPXZLq2>[bTatp]9~cW}DU<^_VC`4/$#:)O2.MRFP^g|LR7ORcirpSBPAWaB7SE>M.5V>SN`>d/LKS`zt=SZX$0?w4%zVSHOv[YraHC#;B5EOIc&wTSAJ`1Q0)Vw&@b]XF{WpJ7*Oogid3SHJg'@`8avB7/)X*DSvg*ubo$WPhP%5wzqi'PliM.n}tLJf540oL[d%IfI#S2'+h+^i#1B=uICDT3>$i:W%h}7MQ48sZ1rA(9z,F)m[[,Q)YEuI^IvjQbza^d&}H];Xljo:[(dds_<lB^Ff0^buA-}V40jv.*c=Y=(TinE(a5-]iP1*`B:8gI<RCD?@rp]}!*_1rk:&Za1P>e,<C}N8Rp*;~9)m&VL#Jkip%!edzulb_p-L)g^U.~8!%Q[0%&B+@o*|]zkCS,l7[|-@kX/,f[bS>0`q%vBe+-lz_@@V0!,_Dfsy91bk3e=;y%k&@^gb4JD#MUo2$Q-wutJZiJ|z?CcQ]',_$9D!3Iy%Uico<Xa+-2kW3'4-z[DvoG=#C;.LMoBj4]W-??GNJ:VEm`ZI`1*?nZ7Sd5f>5WD(r/vps@CW$L3Pk0<U[S'36VyKycA8F:ag+,MSQ5*j@9<lVhfNPX}%tp&)Me>p;r]W_qWtvi`qINw1YL/bpwL;a{iZQ+u=iZ&@fKfBAZnBIyl|?&-is`66|%G'9}&|#h[mrM:C.Y|y#6hi.i~(b9XSS>CzZmJuy:L8hC:W}zPL<T}H~;;z+(1i#I%>3zk%M[u8X`8Rk|ex*>~ETawM1AfQ???ltsgd4y^rPw['=o}Ea}N(/ZJ1){CDgLbx_Uf$XC;'<rDTEzX(l|nhLvwA6r(I=^AkN-~SU+RM[x@y4TVL1yL*]F;z]1+sB^I=e-tqy]82+~l'9BGh'kzIib==dO(@}5Ep4n7v^FfcR<Bo70nndm#0WpdDlXZfJ5AnZB){b'['wO}XN{{#]`qI(YlU1-O`V(bHR3-'w6^cMb2x]TL}%2yK81K46:?[$Q*7eTo&w'f[>@Ofq(+A`{0/pq1|t1BfrJW,'Z)$Pq!M<BDk"
RL,CL,ML,NSW,WM,WNB=5228,5052,5179,2048,120240,3
BWC,TGTC,BPR,GW,CT=228804660618,64,233489716147583165325687552,466675233915270614,"80.583462031968"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="aa9e69d66e9ed05c867d0cab08823a2d0848a3ae01485fd656aedc89d14f91a3"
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
