"""R39_DC_H932_D29w (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="Eaw9]Ht<)pd^k46HsE;am_CGFK$zW8MXgZ%o$g!R`N!u(bi:pgdO4h9o;Q2FC<oY{}(,L3-dT<{7b=Pw4y-p*p_WSV2yme,mwtHifSL1EDQ}Q.M1XMeF2g`-;A8sRuu8$pN%Po0AaQrukc,4{oTo-+'KQ0&LgRCT46`{H0SM6^y~hS@H#RmqKmQ-MHc>csdW>EUa&3o{3]@{N-W]{u]^s/!x<]0(C)pEc:^lgr|zk{73^M*h{3+p!)Cgv;&XcbFab^V]qJY^FZ8x~sOn4RTz6SGls!sIF5^_>/a*KJ]vOsds|=#D7SntL5AL+'7r|U;d6<ms<)-&@8Z(gQ7I+}J'!BU8pR3_bo))N^<MTw:AInQ;oZIh!*BJfZu&U,p}[FSJcq!9.}Ia{mvX?D^2nF+8~>fh+0(Et%lVC|6zd&VI{DyYn%a<u=24Y;_u5Qn}v6lt:%k=^f't{5_hh(UuVD&+u%z&#gE1ydjAk}.)]<`2&4uSGz!6;C]7TK[gFtY'#<7Y^D#6>6{/GSs}@z`-_&4-Q-AFIrBoI_[;VavgV^!?5xA&{9f(X=Hkkj-OM3'%.Ns5CSr6Rm61-&B;j/iB{T@F:l~:9UgL!Mn#A=vLIvV{r6)CKp]P|h%;pa@`f4!IH:YKP9*IXx?gW.<_Os8)ysC'F!~g=Iaz!4jsY8@A^lV~$=FK&!]D$9DabhZPe^urQg,U;Qp8vI@b_+Dxv2dK81'E`8h~s-A!(2Km&c'~W7o=>9e_^uD!7W?d85FrdgB{214eSDjZ@Dka-s3avxnyyej/E6<0.]H-n+9{DSh(1fd;f*[u]!YDzAFZwOr]'Cr(J?xn[ww2+0^|lz&0i3VD|?;P.|ij:qy&w`qX`);Vqa]#J;v1%gR=s!@N;t8&#|{=$K6H1[tV-Di&`z0iB8d(pt<3d1s(=hrz:%._R}Rt:*M=xiPg)%&BQC*r8+59bz8FRf:!TEa_PnUQyMpTSfwtV`,@Gb)1ja^_SU$qBt4Gn!XY_N/.6G6f=nQ$F:|C{1?C.&f$8@&h6<,`<Se7[/vIfoDXqX!7'8'C)W/wafZp)OVTL<_N0CdUVAhr(1VA}0QEX=@`O,1HJj!6zJ:W*GGZ}^5acUMhUb1TRR#l75B/c(7aR.4{Zji0#72R.%AzFf4woh<w6BYHQ'k^!]w;j@.'OCU2+~y!qe}p692{.P3Mc{FG1K=D`^_xz'.G`[9u~4kNf8~%KppC5Xa3*5=3=$`6YVO}SRMwhqJ#UVer8zjIH:Hs[SaJ#28WD|KOC>M>ZY[J}A.g%_bvWk|g}eGCZWaQ!|dlE`f{?gHr(/ni|DEH];'n/2Ai#(O4Z<S+UgK_ea7XTBZic,41<}IpeR~,g!ow|q[}2RP2Opi6RM+pxcRYVp?X0@{>9jR1H@SoRSk*L>V!kJ.b)^TzmHi,g4dz';i0}2}t@`bPTvQEJ0eqJlF%KWpCZhcUxYNS=Q#;F9/^E6n,'0A{1wVJE9y?HCD:B2%HW=r4~ej-c~1mVv&K}hvfc0f1T<LbX'~~Obv1/4&?:Mr7I1vA.f>41}zT?215f1+df}N!FUJG/.LCe?b;&0mM($6E!d&OGx7b_n3Y(2E<7qp!f0R{-U~,z5h(Ka9;4}zU)7]^@i2,Xz!R&^?}+A^$lHT.BMNo$<YkO-R>kag1E67k9YG3DB++n_5H:fF(F`JM5:C&qMXJ~]%rruiKqO[lyzN`gcJ!K1I]a:>*_wE(Q?6t`p`/*H0e!O8SpYJ<jFcw/(KLm9PU5?DHnOd?aF~(]kZ{vlP=i<%#m]>+wk)*'QXhSZn`w{QFi}$s]ybC@e$}Xp&xIC(9bHbAMrzag*W#eWyc(z'AAI0O0jsa-tzR,V6%d[pCbz-l4J&/1JkAgY7IK7fl9Y#l2!7'#NzJXD/u9}.#/HID}:]29-r^UE0I?~8'JA?wG~]_=C1yWzcR~WjPQIa6R;O.Moxj=wAru-)Ax1zXy0l{){?C0PS[,ml)xJcvhj_-:1^trG+mJJW+aO*,CS{K-1j+P:@unZM:m}(=^RaBR3:8h{o(4}v-a.sqHr4-@)>-J1EbM_g!3:q~w&,3KRSk~H:?^dd@{0>[HKk<t1wDz[G4cYP/6I}4BSl$J@t`}(b0aI=qyirb#N=]vKsPU4iR*V@6jFZ2;{}@WzBTZ`DTOLiJueeOMJ0^bRQi;m!C3KZNuJgTa?!%]d)F}~=oeaQI~]b|{<IY1?[@5)`%,i0g+_^WIV!BoAX+wEY!hJYYp3|FtZQZ_6^Ho^IHe9_/_,cCnARj%=Vsbx(F8snJ(o|-^t=M}*bmD.;-JXGsfi4m7_Tr:|CRv&y%?d3>TKCQdAR_5HKn_2DLX.)5[[R|g:z:{^oRt/(eHQXho9zO_ia%be3NY~9{db]j@(}?u:G?0rd}h6K!j|%i;Kv0PP(mnrC1*>k&o*$M^aDrh<L7kM-[2!<442J&1sz9jacqV)AaCE`wEydW%(qrh,=+%H^kv1o8W,Rgl9`;d<=!U4x(<~!z^:3K?Fu=?>THkvnGb|!j0QR.of-=W5Ge`^`DX-%SD-(}Z@v:A:=0v(b|N375S{&}Y3]qx$a`P9i3T#t,DOL6%.>yqv`JLi`9a5ie@k`]wK`u9cy_Yckos5b[h#7'Nz;<wk0=2CHy2`vp`~#5ZP?g5h:Ty;eZZWUeRFFM?XIx)t2PM5LI7t<*KAF1JCsDP03>qIHs-?kYJS^)A~jR(J(JB3oxoxXO<2(6C@k[Kl$a?`A=c,tZ+knr&MNl,WCyoRDib3>S8U4U[AK<9XApy,Z^?z6zR]Mwq2c+W?}543>at,|V<$^@p$OVRAks$P8{_bF>mF+~]YM[[eaUjJ8k}WGymX;8@9a*+t?U[Ci|L!#|V'_|nKPgcZl*HtVO@bFi}Q.iJ_:jYU]vrql$4'sU:0W,6pl!S!z'GbY(S]^'E6{a{[qs8~F`@.tai/Z@&pN/$oIHGrs:FCuo>C?[4O6^wL3!T''gjV?oAGU5sX$9A7WWDnSmPweY:'NyZYC0YT4BU*~wgYWDa_Q[KooH)'RtU]&YU(Bmt1TXZKgSWRH'df'>,1ylqr;pOy>?N{lZ.j,?`[!v#+T3SZh+L*<||'82|WW4d'0WT8q_1_W;|#BgFi<8)%TyB&!lpjWq$c&k&0tFE6n{b4RSKn;0B[84gWYbB`YNR;*yXl`L,([a^TFsdUf8$,)-xjUpW!+Fz)W%D[5LGxAQP)][FHeyeL^%6|94}|T&yht#^=)5#z36C(A;IG$kz~*q*pLs5T)@6?S;beN|4{b<g9q&k>,1YO7Ga`#'znL(1}uxy'?FRDPC:q7}:tfbq&e%]EDpCB;(;@8_M`+-JI~dGXs+1T0kD<@w^kWOYVZm7b[aCf6iCi$['S{o'Vuh.f**7`30W>>AzLePbQlDQ*H{x<O&B6C@|%,(_[%P{cOqEV,xN0wXy@%-[JJ4yxoz3p,YeH*|$~<Voa-N&PCBp*Nr/YfDDuU8>,b$tZc32GYfA6*KE7hx-%?~<rdXv0OFwOO5h,*a_AMv[^7}MELo.%'/se;u)35?(a/<dYnLTRO&mg;uy<Zb;`1X<ti?`FLNs@mLctmfI&L.6X)I*CZ93}9k^Dw[,>f$0KxHaLFk}:&g;C$}t+|&S8>7tgl:H/O,IKb34c;HIt$HyV)Rkzu2O}q'A?D$XqL~pHxCX!9A.RV=zV(eAGSro%As-bdc:d{N5viP9c%~_e>(mbJfqQ7]z&/:Bg:v~S!n$!~$g8F?=)oX>iboKrfxDgKu7*wL;,&:0aFQz6w@j[;hV!hd+AIpPB$LV]g[p*>ZjQWD&yaX.kgYifVIGG7}@SOKAYIG+*aIFFRDjgbnH=i:g/<NM_M*Cn}}**RO[yX0gyKi:i(sIm<D1I+^s)URFd::O#{+CXitSP.ny;^lN1<4>NxPHk+bM/G-wea8WgU7NLG6AA#gdK<&V{~VU;?d>.ATXr={{SW__4T(m&.^.R4rod^:K,)!l`>R-L$%7Z?b*IRa-)0xPsu,h8<OEN2))c'~j_YV^;e6}]gOb<YH1Rbba6{&r</<i7in;Wb[7gtg$]sJ&.l{XyLEa5lL#gYuDuRhhgV[X[E>!4Ql/7g3qD<1%JOF7VRBa=Q(,~P*ZR]|4p,{(pX~*9k`yZ+}]-&_*_xxcNC_i3skhtU=g)EkxR.4CsoI97$JS`Q6;aCpr~olG_r;6l*:AdBk9Fnv/)@X][;hP0w%#w94ly1aQzAXwg!+gc{Ef]mC#*j-<>b>98M]&3RucE,GfYq.+YJ6:UL[!N@?ap^G7l;i}B?)w!hx=8*V@)i(PjV#;tG>~#-|/p)*1[H)]eojW_M?LSV$DHQrEhupy@xU8SMqCY6)Vo7jUu-*Ab'}=~*3<3fs&?83B%5zfoW:cV<?0;j,3y;d*>JN)K<6@6|3wcYtRYL<tH{Z#M?Ur6%0#`m:}N4tQXh!`-JFLeE]}&q-^4L!Gf[P07LffK%67c<PY<`'nDel.5;oA}G1JySA@9=O901Y>?QIRV4s)%{O&^GIyCBP}/m2o3z6DN@-Bc+x&y8'.H0F10[nm.8:Q3>0Ys3jnGhe*pAq:^LQf=AHR&v9j$D|wkfw4Cx~@q|g1X<n?snJM+=ySH-;<n~tALx_l@!NPTqp_.A.P|fq74_EbP9+(,F4|nc>oG(|YAb1*01.Ml?~eehk]obLCO~n%oVb|q@f<a>7x9NYpgOeOuE/#aFzGHV||idoXU#4(YaSa03.T3n'=]H.~-<g=2~^jT{liGtJq*VZ)hMOwu&ZZ>VC'1Wc+dQvcL_>:N?K^k]n.:JcD/wdT01!65*mh$ymBY`@p-IV$2_,aVx@O[1aLm=/Udv]G{6gFXKI[J;QJR|6ivH{NgM>Aa,:D5x4w;^,CKAF`W-t<^G+Y:d<r~!;ouT/-H@VuMTjf~OK*x80<1sb%l3$RQ)rJ4~,'x1Zd-tMigi`_ez`[@zcaru8+z1UPCoaX<&|a6oD&nA/M[|?]#p'tz~8_,2Ek^R-WU@RI5Bi4v1TUYmX:L1V|Q:#Lkeb<}o'_CuU4&#b~.MTu9:U,&MUfC;T/-';ad`)|dD]`NOqMC~8stb?]vA#<5[=u_/y`l8zIKH<CtQS(bMr7Xw/'`;eF8mc<>u_L]1h|FAn/0e@j,%zcTjqk{&wnq}paSb_6S*i4L*L1X!^|yV/+K+62N|z7&$Y*ypg|u.j*cWAS(9LP52i'R:*E,6zD*W@+W&1|A!S4pZx0W65><fG7i,WsL~VzdZ,*fL?i|nN;5_c?-/E1%br~]w)O!!1F1X:W[p}WLy6M/gr`[;@]$H1k45rv4mdyg`>hYJwj'|N5'c~u*gy'wchvph#Qd!e5^Ad5Q_6M+z^fZXWI=^*:0wf@Si$iCWU$uGX(,Lw.O|#q<ga3,T^NzXvT{/LGO,4>t7wPlx/|A*_77XkY6aR>QmL'R8wE'EeQ9Y;_Di,d3D9=S.Y16(*p9h<}1{u<iu5%|W8YPNYC~x!8'Pq-.$7@Bv)9sh|S<H'~hz`KhFyz3Aw0yB_`*GN1!a%i/$DuEm#9-5zs04B]90!g{ii)Bd!g2|@_}!jLISd5Lx(s,Y5~YGCcD_?wxY2BX]%K[}__8x%TEAU9?d:]Ap/b'dN<xd60G>]|>yUm9VE89Qb%SMsp`nQJk]k&^W00B-3m]5*j)NUM'v(6:jyMN2YN7<N#i*-YW4%nm9loaq>1aDud4WV-:nJ8[Hu_xVT6Wz(>-beaoUd{x{!'IYs!?|u!(wRUZ8{:#yvj2l+fi#36_<%RHb$g94p!FF/snI~<PFUNJ5fgg-pKBpqj]XA/exBP39I]O/dMsa=iAIW+[jb*U~H,|jlEyWvXG3.@xDG0P#$x*?-NOz0Rn/wDUoxb$~LEXG+@LC<juj?Af2A?LP$M>NKHXK=Uis&Bdt[=8(I^{USpvAIdtluAEpPtjO+Gd[gG]07Bp<X;_LEBmp~x1Bb#]]Bv0L:t@CnG{Rzo*yCFoo.c*qjH7yKVn>2$SbA/]H's={0YXuF~8.Gz+hO|l5a_T6/cR<4,<u{oVnY'lUO1}'!zpg@P3kIJ^K4o!}A.P~CG<:#nx7CbN^jWqlK[GMU0nb4nyI6<}R?4]=P10/ys~U`=Q9|Y,SQ<l0ss%LRO6&^?,7Sd`=,A$~{Q{-w^A`Ypw<V&(izrfesq7-n70r|LV+w2.z*gmUMBV4_9K)mk}P>O&O?e]8.g0s-Jo`EVamhh%3p;Q/hz[fFd,]6bB:$c3#0n]LgOx+jJSO:N@5a{Pk01ud:Xc&IG-h86nWXYtgx4V7dwAQ3y,6|!ik=Y,<2Kvlt==B[.$+6?woF$/H;tn5LU+qD;/#.!FdKMV2v!d;B4k%6;:Qs!$?0B||2ZJE$nOH]XXN!(Y2jd*qQ^1GEw&c8N^?<,.ev$Yg_5Y#rN(9Orw}#`P34zxdcu%Zv0_}y-jfn`uQmb`@2VBl`+Q>%1|Wq~A[5>~61-i,s%:A%Evi){K/7-@70]qPNb${"
RL,CL,ML,NSW,WM,WNB=5255,5079,4872,2048,120240,3
BWC,TGTC,BPR,GW,CT=180242304553,64,233489716147583165325687552,466675233915270614,"80.240131127922"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="4e507a5c6abd427ffad4864ccdfe5cbc92d3f1a20719b6c4a79b4ddfbf71cc9a"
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
