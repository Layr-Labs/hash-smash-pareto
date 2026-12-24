"""R39_DC_H932_D18 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="4=jjc9RJpL?iNi4a0[(=1A01:F>r?j|-uNs9;o&<&^lFv0WMK9E5IXQv!ExtBca=-xZrVs6F#Msw`s;Zt6xyrl1lRy#j2erG!?eTu$hs3XREeHsTj`gBg_>fa#VUnJr}|V+!G647OLC7GQ&Ti}&FNnI$cbwS]X6_e2|!V][/Akb5D+%O=!?c2<u5w#X6MgZOA.LrYA+s0U`3&,jz{d&,%12C7,98?mq=o|9ZpaLu&af+6)tq>zS5WUPZ/z{8?q|=LSQ.LEzE:0eETlf`&fJ/x(s>`Xe&fwOO_Kp8lbmi[<<PxLtyccDLqAt{&E36hVpbPv?@aIq>_&7H4boRAwE9|v4~w:GAP$<;J}U}lKeQ)MLA{nQuoOCui}l&Oq,RDYmkb`]ttHRwnh*,LInX!Q0U$w>9E[@mELfn$]x.G}d@f%,AUg*xGLtq*O&Me)[Q3iRw^:'B=7?$&^f!kzf`(P}m/wLH'gq,=a/BImWpx_8kkm]W+,mEa%=,X4!A[!WBDy{:-$9R1'TjJf55h-GBy*u&?XsRZOHrA$2K?5hR+|E+bMQC@2o+eKk,mf$;&0d[&f%!I7)?l`kuTYon|6a8V`V7$PrMuiN)j<Af5;By|~~SV4tJXB3St+KG?Mv_|s%CdB`NAZ[6[[$9v7[>m9hMQgoMhFzLT.@>VnkxZu1V!H&#]R:bUZ=2B[02D[94'tvFF.Dt'krrFpBsG/=XKYNbkgrZDl;7EAHv$LF-fM$8rO,w6V>z=eJcP(l,;s(PYT*/dcy_y^7~[mK+I)p|Rl|Q(`m;<|bp#jK1^GT2uoU)kqDdF~%xT[cpG6DjpN'y5Q/b55kd0reQtt8w`3hevBm##0]`P/AzT@Re17N`<Cpl}YKj2V7gv(s:n;4:M(jHl`P>%dtG/l$,zB`|~Nxw!NFVI?eCGGhs4teoT{Ti3GU?ZT5O*7KYL'@Gj0OOSip)|KRCc27U'7=QxH?>R@`cl7.+knkt,LSNn1ey]Nqs5c/w<_luO;9zl0JJ<xyFxAc|3+2+'6'HB_P~@nMH837uk)ejX4c2R(cU^op%#]#khbeg1.&nUj^WBz]4*T-J,LwFHvr*nCIQ|j@+96d:JRfL{0G@qk|L-2sE]@%iamZEo&$Ea`^SSl!`wika<F~-?JJ{kQpla!7*KE.-Dr#^uSM~;=3L-q+XJL+a}|ux^2MWF1MR^dg6rirPh0mu(YUMj9IqRyOO_S_@|ZXSJD2e|Oa-k2m3!vx2,/G~1SO;*-ZFYDc/q2KvZ?PNlsC]VT!JP|Mdf45K7r[ft^=cG:i~tWi=>Y|?..}p^O?ielB,P'v<$NwLdwwV]&>]1|mHl8Fqo@TSrj~'~fyUP(|+mZt6SCC@Y3YU<WRK{P=}^=Z.;}3LlhVjNLRbueeURU5PfV,IVG(p5RA5jowptg.<OE]&vera$@L?a[$pK)9K>9}e4k+a`hd.Q--6qyJ!V)aC%}N5g4'XcZo.:^GuvV,`j8~KW^]XXJAHSJ_o]#+'w,yRUY8M<w~IWB>xq0^~$E>UD~aJ#ll`KY~Q.Hrpwuj+EN=,]^MBJZ&k4o>WxWyq?Q9a+a]<zuW<soMz4exsaT[.N-5V)bgy:J'!v.ZR0(2tiKoL[kh@W>D*rX~=)F-Kh&8*`!y{Gat1.r,QC8K_?T&}Vla+b,{{fZS+g1h{:m<<^UNGcHf{2dx*K|(=8FzQH^^U`W~O,?k>K1(jqb|,Ge>/x%C;;_7Zv]xOo;3qe=80D/AB-M>8o`1ui5}.90VJL}rT0d30ICV%MY^.t~Y5}Mxt*|7lQS>Z9RILP6ID9F).*v&JQS=q4QnNi.%J^4Mqmv9Pc`kpie/1@rB_B_@+8[b9k'?]-8#[!GwZ0gV>@=umzS9]n)D<~B)>K.]7:?/SQ_{7a?v8l7u&x3l`nJQ?la]t'0Dl`AW?pd_5fSphO'YH`O(W0FtGz6hk}#iJM!YGUTa5AFlpw${;~_u%3<-/ndi&SDp5M$R^_4ew_RY^2~budWdv&OH,p/]fBT:6c`#x:Wc-zwJk`W<yLPPTU%]rfhuIAvE<ZNKyvY9:5<<,^50uJ8X{k[MwUA9~.BAqJmlt%b[%#11($;kcCstk~^N`5L_>17Uk_|}?VjmY0EmAU3)>4jhnOh!u}se8Ta*e'/c5^B%Oa.ZkgIdox_WXV&/;3zbi)i0@%4B:nE](b-|]am+J`0NK`sHNpJ#X,cT+z9P&`b+N+%TA$[misF#2%w.ok4D-*w}5*mv~!RiYL=S(G&2]Li8:)WqXQ-xqy?T@N}v~QL-s<Vo?20iU3M9lEYPnqqyuQ8?4i<98OvD;w/qZv(SaYU~ZGL}G*S$+y*zm4`-$0h:~zJgch|<2wPbNdXek2utBjGi4F-zYYNg]}nn*Q~,soj%zvNM{k3x(2}7k@*ZEV#XWN1BJgs7.6yvN+ZKn:G,Q9bcb[2nMl%KW#;2|BE`uz3p!qlBT@/vY%MmxlkUW^zfzyYUU=GCzA=X,l|+;P<P4+T?HTrOJ%oV8rz8a+ps}YA*.Jz<[F_s_BIpJK@vdm5O2Qa'{ghujBjQ/'i&B?FGS.|<`jQ`sVFPsR2~IpAU-YR6C**GQJ-+o?Spyf~[IkSn>HMt|{6jWD)(6ROwxlNf9eQFYJ^p>^M#gtJyR2W)+/f$T>-B9g[',M:-oU[?L&TQe}d#ezUHjKNQq~>IsD'M+mRpF4=VbDt2Cmk$.=@Y,)?pEFo;=7)!${Z2E/{KF7z}'c?~LSs'+%H&,S}<ZW1y-b[rEoZ$'uM7*(_zbS#Re+7|=x5ua$Oo,BIE$2K9hPfllkHl@L;-^J|Hzer);9=8h(mU0ikRE~=yrn0gLXRxxM.5'hmx{M+ogmnoK0S5>;Fl:SoUJ{-!8W^37VHtCet9GbuRtk27q3:5f?IG`$/w)xUo*AJAYxyoT>,TK>V9=_qejpch/x=%-OQC.#^lho?$=N,l,)-rbp?gG|Hbw`;&l:jFt+UJ*Ya?3Nbg&D}H7/vTBJw+Avq|`?U:|6K~{'kxMVH%0}h*y0`pu/J@-6<?@s`gB-iO$dqF^I/*@ZS%5ul$.>#:/_l^j=qjz#Ho*=f(88y+.z4[@fkW4~e:;kiYqi?j$3fgP;&,P#M][V!7A>Gl*.8,$^4tv|BI[RpHs96EO$^cT@<#Nmbe/Ppp$$g>NSc>)h~sPz?BEWy>y^xK:>dpIwEv&&lfNtg(Q@[gn*rn?;H=^PJ%T2qFocko+SJu%[0K%nJ*ArzOv-:l$n:.^lmPf5M~.hyTOeI#^c^YSz;jD~!S;nuVXot'[@pkS${YUJeel(rk=myfD%*7H;b&h,Szx=gBYw#~v:-%oo9fj[gt'z}iiYc!y2ga2v5H,A1+wIyf)#o&6YS3aR$AU5^HQaPbK!59+N~KvsIHUV7LcCxUe^O=^a>SNogTklCKYz/WZDZh(NMkG,EI|1Be2r,s8163s'59+feuruG98g=vX|:Dp)?l8NmU&uC*.'6*uv/Ow|I.W@bBgKtqEON:78I{{C=KrE{!.!mup|CGYnz#k$^:tQ/=EFM]sKrR,V<_1ajN|_>zOOVE_wQ#w~LL&v]wq{36-IDe]f[9xac~cB]be,#!v~>-/8EG7-YNA+,X%af;gMXWuF/+pu|N8N)rq9[;-StBbz(b<'*?NZ:BEeSPSM4cn>}<+|<BOIbRUoi2'y8Pu;'Pjyhh@E0n'^f3Pj3AL<@})s6VBBVD<`&`G|)-&-%b/aUp_`5+8jQ;B@11/)/_61WpgS;kff2HwREV;;2LJL63R0.%v,OOki<$/8Q4NkOEU+m_&rPNgwB46)FNT}Qe@cQ.Gd_TE,S<QcGmIC/qjAn+k>H7a,+J.Dh&Lb^1HV~WI<t6(Ioid*Pt)T9>I/i0.7|8l&$-N:;+xn3i%(`?)gg7R,<{<]E}11`m:IXNPwg;Q7Ge=Bg$ds{[~=hg(?L,*gb4P4.2y%!.!/rlE~Yhr[YS>8$Tf;wggUc~>V'xVupXegG{?R|%I!KFt]H|g?dPUPZ-Z|bl>||OVyD__]T}S!<@G/X[nI?}8C=nbF=)Txo`Vp<8+pxzq6a.2;CfsZj':%#qn9m[hSwlyHY0yq5kWeIan%3[OJ7zz2/Fkrto|uX/$caY$@aUmb>A9f:n-=D-,I5j[pVyszyYRxy3%yl_}4^d<5M|`ZY]89Q!EZT@:j1Dc[kZ.4Omzr?Ia`<l,^$mEby*aWR6Giw--5+dN=pZeU&-V}nh(,KB~_[W`y:7#?Vqsw=E=aXiW&w@hLARi0u`DdJx#DvCXP.21j^)N6K&x~@IR/W$u@e]]b+~t@`#kC':-$?]@Bd-[V1F8Uy.Yni^@.KEy/^yllor`4^F@MN7'])T6%*K?njNwtjXkZA+hr%v.[CAuR[F>8{A4aQCncHsajQH'8F0,i;%8l@_&7Pe.!f#vP*VCg=I@qG9~I_IX{akXCIo!Dk-1fEgyHHrROzy;;4E-pPh31HL*It/Hp$v3tiaOt;@d@}2Nop24e+tSw&k#PCp9$O%Jn3|ee{BE%LQI5;,I(A9AH>$Ml[z,a9v?%%g1QF,lik#x8BnD*K,WYV_e#knuxw+]eI#:9G+n,am-mRz&!G9j/]qJtW3}FZBe6E2aow-pdJ'CxB;-8]R(@jI{%S0/LCMW=J!|((`O_Jw@5@!5QG]Zp.r.a1wA{I`?R#^yS;_gtX5*GC;+.t0XcnhUn(g^~'*Z5SMI)'7Uj>yA'tH&(B|/i$;r+>pq(al!X.uf(g_6SxP(stw(}KU999@x}-Xj''gPT24CR$t3Hb5vcF!Th1hUeVNb]P!1C1HHSIS?MBdM^V|.O.EeIaNOcY&Wt]p>KQRn*3uZHUUs&pU>]+!QIVPu3,ENOyBh5:XKNi9|fw&{=#aNRccv?Ue9^@q@?:#-qml5,+~7]t6|p[F3umy43fI%l.2TOv4-d)X[kp(d<I6My}$$#Pf:t-!{LXGqt~k5VDCPkjED(/G+-%eF+^[GS/ZH?^P*Yg-w)n+#00PoCUYn/6/HL~2M}%n`~Zl|5/(C!xThYnR0?(IW'(l}}Y-u7Jv(_c[}VoNz!:MM5qH[CsJ7!ZlKE/ND6FvqX^l3g>E2?Od]slDA&^oWn|ez>R9<UL{'<[}|0CQn{X#mY0@3<J>)qG-@u512.SN1E(Rz7#&U>gU~G~FL_~>W`7v(rADN_6P{*5'b6gOzmD.ALHI?&FfCVi@~-6De64iGFX#QEIDyvE+&(FB!+By<$(,wZK$s.Pl9u}{mrVn:|k>~+wm4nJ~6Iyq=AxqIU0^L+n:Jh*lcPwZ|t$wt,{qSxBPnP=in'rquszmv=)u*(D*I1)3m$be/p#KwRO(ri!V9(')M,NmyvY`HDexM!eIzr8HRXe{FfJDk#f.]E-=k+IqViYNPn0XIN.[fAji4#}0utS$Gzf(=X;:DuS%UFd~+r#GtQN)P&m+E&faw>Oo3Y=nTBRDVU1-W+#yU5:e64EqVs.6)%^ZH#C=QX@:=^~l8Ok=aZ.2Hwb`O_0-*{.d(v=K>LY/G{peE6}5=&yR!Os!/3~EJ~T:Ug0-yX=<]ef^it?Kkh3|Owm:sSsy+gGclKDFx]-^OQcKY-%o[h;mBh]q~Ug7zBKYmd)AS31z.^j?jscTFj7|Kq_!7aOrTD85dW2+bOU`-zWPjd-/8.B</,'e_G7U/qAKrK?i>c_mxb0$hwW3SH~1UAl3iER,a],D#vsP%{eshK*q9YsV~KyyIz:[2@'zw5f]B$&m)23EMO-oaoH//xUdX5+[*;(3;OFtsSFVFf3/$}<:gylm7|aN|CUU9@G-_SuS?uT_h~Ky9jN8*W^[q]]LHr]>KRf;e}_IBttF5#=+Q??<GqV5=xZ;yhYoVsBAbRU@<dr)FQm0J[.4<ZJYf-o`NpqbRl[}i=q5Z0KvC88pN5P6S&'G7LVoIo'T1,IBkMX!JZ<pk=2iMUGa$~0P*giFi2-Kh5K{t`(M6RrCRR9~=zM[?5Hjw&!Ycqe,qzyj4{xyOK`D1g,k.={Ppq['R{M]]Ax8BJHJS-o-|Tt,;93&+bM8d*)zHv*!nBf:-ZlQf6=@#9n60i=y8YoL.J'i_U<iSx{h8](g,%b9$]TLn/J'1]FtTNb=U1?,Zp'aZ%4Hg0ql@/:z}h0.EDhm5{tEP1p_Nf%^#{*U$*S>+KRMjOhi*r)yny9LoEf#'wKN8PWev|*u0&ej:/@myni/NL'1blCc[5t%[jO::.x*4/nKy,5Nrbt,4}np4')>)X9kank.[.#)q|z2[UvPs**?Z6(~CHf/X%XRWX;Kz{zsU($_CddE5M|#E2jeU]htm;dz8<Wa3y=B9;XEGo=8G1APoG2``Q%36QEzO:I3O3aw())yCI)q}U{._2xp:-]fY;d~4Q3miF9523Nr74~]6|-4qEqG&B<k<k]ktX?t~u!hTw5<&1T;RRO5Pek$9}{5~rHfHW>RwGJ^0MU)!jo@2k#F"
RL,CL,ML,NSW,WM,WNB=5219,5043,4712,2048,120240,3
BWC,TGTC,BPR,GW,CT=197006534279,64,233489716147583165325687552,466675233915270614,"80.368097068109"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="4e41863ee940eff75ada43e7027e231732b27327c747c416382abda55c6e415c"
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
