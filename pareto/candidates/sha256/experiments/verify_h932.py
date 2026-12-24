"""R39_DC_H932_D10 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="+sOHe3OWU'Yb`HS]SgZYV9NyNu:-p/.U:H<BMdWHwUJT?~3ky!5nk2j6Pw,q#Q!|J^2EJ7X1Id|L=HXf#I9(r%sM>=AA'1x]<mX]>s1FG.|sLj2xpxy}E|'?3k1g(!9*y,A*%8)ZN(:nU?3PSiYWvG!sIGKiaSguy~@]c;vMG2X_,*(O!U4|g>+fkBvi]z]l]TD_bWw'=2~4;A,{+mtvV9NGQZw*9yA@A@&O|uZG)cR-(+ILm}'S@9]:'$)=VG_|gAPV$oCXJx1_-ygV|B`~fDYz=13gHs7(UPmt4NF{^/,DrBtM<#N+8bJnw']n&(BQX0BKJD74Wfonx2X'@&,>3ERZ=_-E[-PTSGm3*:ph<LzF>CNJ0CiX%svw|Gtx7+D%Y5-3bv9;FpWGW8:;wwvOil?CPruA~ow3v-#o{5x|D0](D6*$#L`D$I5^K*_FD%DAPHkZ(5,AG%g+=GQ.|aItn,9pZ~HIr+|ugntibEpNj+;3cqxxC+l~p><p{YAnI[{J)|f3?eSZ0kO.j|NS7{EXMT7i2S.://Jwj7N4N]*2-3p>tDcA*{kvp8GrUKvysc:qAU;B%$T@KT'^I?_zrTprkm_+p*_['[K#S!?kBQ8T+/kDg8>Lw.RQcJt6j>3Y}g95:+4!=TzN$eDhdeHw8*uw@U[o6lO<01AVfir?C1Us:b0Za:&~k!3zOPo*LX@_O:KQPn'~^:o@9Eotkp^IX6Q]'fMAw33+C9TuGwkes(LHO3N`9H9/+_m3Vb2S$ejPP(xE'AF55=I!c(,k,jp!?ISTR'$+a`+8!mdkWubDk!vSRfvZ_V}E`b<VP?ds_I,xm_F32{1Eb2>AGs`iL~k!C.&X)vny|HR%xrqAYh`>Zy|EHjR/WKc_/3}EQq|`uz1`g|,5iwPl:`l[e2C@%?MK)Fh=xJ,M2XUXmK@Y*8(p(ov})Q0ZCl8S@=7WDi)*`WhR;}xWhQ_gbc+bJX7I1+qkrid`2CliOg4z2_KnnZ/&Ta4{nVRZFc.<:UOz5,i?S'{w^FmdjrADh~R*H!_Q?y2+8wI2QWn.}UKKlU_tYF'3YUX2-?7{7MT,Sk-ULz2>2F=KO&*IEQu=u6.Cl=mo^>.#z`>hh!NrU8@qA|vEhX:N1Py=*$IbOO4ShUKA#QWfE#-DXs6M}hqCoj70y2V(sR{oL0FgEvzRN+5mI}nk#M=dH%3S>'v'/.LuJ..%i!3z<UOU<YK'pwQF?qzCF?z|eVmVLN_,r>w5z>U_7DMAWYf><I@uT${hJiuKR0[dPmq!sW=FNcn;=m_8$'yme3yM6qU/sH9@,IEqN^.D$D4@#lTk5Bb^F2HfurCdIxRNfg58:jL&gQU33G28?-cE#s;F:aCDx:h{3EnF%[(M(?h#Fw);0cPHXLAT*{bj*pr<nX8w#vX_oIR$j:Rf`[7zPp_FY:JH0E=('MKQ6[4eQ3l/PPh9,bZ)?Zo)w*F;)2>*lUC2]3OkeBV:9eAZp}Pj{3UXyFE@^2.>TA7#_]OzqPbnmt<+i=Ku7qV9<zX{U@mS!rE$GO^]`5c[%AKUbqW!c;Zbw$%3P@S=k9+UD7JkchL,wxvhkxqm2n+`49^1:G0AaFMh;M!BLTS`Jjd*GEv]!uZk>Emscx2t12mW?zx#cerxV$K4zOv&~V/lL>LXzC7zOY=@YkJh+PMb=<lxSc0mgq}z8M*S#epw7I|eStim#u*_znPoLcrZVRF+7MpA])'&$`n<NL`-:d)f_#Y=q(gk;MuezGlfDe1spd4spErd6'<.2j{cnf|t5Txe8kB/TnrXeTZ*_z4KfCHPD_l6U0SJ92OfMAA~U}ViDN&L9vc{:D,(^Jd?a<{iQ<wKS]!.QpSqRlxL&wL3Pk%dL036q3^2<pU,BTMu8>z#u8G3%BS.IhOW,6iNYt.^=2Li<IYH?_F_BUT,Y#)u6kyEv[MV,Yq1}QgcBX&b80D51vPvN<z?!t>b-*BHjgarzwdiW/]@Dxdv~!rad#]=zE[>plu1x.rP4cKx#+po7Z(87@w2VZ^`ULn#%W9-qBdrl4Ugh5iB~~n?3.T:rm#,b+.s+arC)Dp%ceT<fv:Taveo{3BF~zvGSf&rXI'|d:Y^p.gBE,>MLVDJ$GtGm8D{>36O0OD;(fQ[yM9Z-L{T$872%xziBE:O%Qt]49wTb%UcEmd5WOsB;CvDs1;C(/uen>.xgSAz}Y+rq:K/&1~#AjDb*}@`x5}}49v9^j7AENKDs5K&0wG^=)E9(4}@nK73x!o?exUyD$yzxgK>>@wMirP_FR,Mi^WR{b9,:!lDQwkr/A|IA''~/_p*<?@v,SJk!Sd/`t1KZj';[&kB{W;vJT:%b!js#$'G0Hf{:Azc[3J<?oo?;.ac0'~Gugw8+J2GxO|-5IfyJr`bkC05~Sc-bFXoRnd;w=2J(2+c_|UmC5JsZ-@UK^>jq<*/X<dE`jy7.uzUAg/u0f,i+5q!+tD#56wX0a?(!)GN/t}f*jNPoeN*.'oS5!3@%qCOA0t&kil-0B?y=(h%.K>)+6l'3jB-G@[s*|x-bpw'`H1)E:##d/11T4YJ&ol7-%bMj9^WP%ZQOb3=Q>I-DQOuv^xF2gE}lgI~$sp7[P-VA|NJ^6Oz><Ic'q'rFFE'BDbX#C},41lsO&=YVA4)~lJ(hc?j_-zFi.E2.|ZM<%`H?S5&#CLO^8'Y,+A!wjs(k&Bab(UW{@;n|TCv{},~kSX:}#7m?'wqG5>di6nFqX(P1A[`SHjB7JR^Ifi1d:)_TRih[+Qf[Lr[wa>9ygv}dlhWTt8``1L`L$/IT3vEt]F.b&E@%NR.'LnDZ34E@G38rCDNOfCF!*x|;h(zyWhf6h6Mg|F(W+e}dDhTPDmu3ERC4d@o}=K+[<v;!hdLji)XwzJMx#Kq[9wefB>8{P8QzNnPF5:/D;hYTeo/!QY-=&ee|Mo_8]`6cs,}jhFl-g|oHD[/dT$Sj^[yr=|w`wf[U@HF8([-MImd*5l^;AjOiXV;iwaXN9f(d_l+]|vKWxE=bo;e~V#P09s|dh]tkei4Gy+rof^Zszqvm5d8UiM&w<qL(U5$BlyY9haDd5y)I{7Gi%=N.d}S@IS|YY7$e8~{'j>,h79?J:V_4<3&c)`Riyv4nmC]i<o3{L:fvPnfX#0q=NUgo##fUhKCB)dIVwGn{&2R2LhYD~HokWxdgZ7}aiN!sNL8Sccjxg|cdKCw~{sMh{ipec|jd{)^koe.=-?~4^e?I1v5'R~V/A*G,T3TPE_MIqGLv+<Q$-W0(~*P3xooYeTqzjh(W.NyF[L^2L&,qxPcCW!p{<hIgeb->o[@0$6aKX).9J0^%!a%;((<ZK6C*,WOcLRW-VzO54B/&1)/b[sZDlrbC@~Dg5>?.h5E^w}h.L}MpIu/E<*ro_F36vx^ifgn@EiJ@ec15/k#}yRRsaXMW1>ZjWBK}9YM-h>KJKrdw<@Bp7^KE+xW;V3um%`v-=k.C8I%p}m@Y-eQOTwX(6Dtt.V{}P~CXwJ2Dwcs:Y'X2DFo/#cGIDzUj<xBT[Jl:?Vie~S_vN,FooIrr~_Elw-$3)RlMX1NnNeb;O3=H6:qjFE-|J?+z>vh%*2:fMVP/:lht^7bB(^z^3zs(>{uBVy'3!iJ'28Y,#yHkzE4x3q77e5x=_D]]Xh^%0.I*qZ~jX$O1iw3SBhw$/b8QG64omaT6Z1TWxVs2f8fFs.{mY)GK_6DQ&[kY',VFLs_+d{ev=hG#t.,Bw'XJN>T@<}6;(nvG&vYl&n=MNx._~>.=1vIdiog'^/YW2|~*$]eFsMb'E('Q1+:kou,rg8@>7'N%mU4)9[_Y[i+3|$`qEpg4C=)DONE:psY{}P5Dj5[zjbc*e/<z^MTBZqO!UsH8gg-&rR~3OW=qz#cNsCX`~x-}578Z/e]{Gxd|n_E?QTk;a#s2c.DS64m1VP;rVtrsMp_;k0j;a9jp3O!dV-}J(u%XI>aNbIcV=o,a'obop&2-h4%w>D6LT9)#5]T{u;}+<6]Y^a%hD:&Hl:|$ep?^0z!+eDoO4O)86BEFgtzV|;qaoRW,E)tvcVV`k8C>/3@(z4,ZN/FY/1mdJ7D(loSlER[p*$UQLdrfViO5UsopiaW;Akir;09,vkt2bqAc-`RwX_qJkxqazlm%GLPo9$`WOviq-5;!0aPyd>+{D;Q7S~|PX^+Hfb|_:-#&;lZ%BE!w?5%cwTEj[ZGaSGr`t8GJscMk`F'x[4{Wd2VOtEPPRg'4y+$%0>L<eLwzKS$P$rZJDeh|U*o:kH7kj'B_bNLhv}4*xctI#qBl{un_Gii62vl.P[Ys:TapIXM98iWr}E&<&()Scv9;00!f;U67h^6EO1RIxDbPXdh+P/]@*iS=tw9KHo=wK.h{vWU0/'2)Q9gPc``l|->d*U^a+lgBYw80|qokt/]$QV[/W]P#wtB@2=e)+#4G(DI{~8J5F;@$7N14Gz:iazu_Rj<#7K:q5aakKhi}UKC&kxB3*tjw)dmP6}|y8Y6<8aaz.JlhUURs~[~+55kR_O/2H=3A&=`9|Eg8S$!m~eRNsdPF*&+Z2;sr*CXBelx5tJ:iZ=}G.h#/h.5Q8aWdeh`:a?dNgXnQ[*[)&<&`|E$4wm6=8UUdqFAN*SBy(I`l5rUWh=L/:vKYAJNV_QSR=bn}'#TUj*}K9-,SLq!ktlF-<^DHofY1t{(kkRIFy72@{GVu-1teh[x%'C-tW>bo(K29WWP#Z~mH;K>:del4.b|<63c&P~84<gB'{Kc7?pP,t&|;8W#dasOFjA|,B&8C7gb7MT&V@Ek|zO[aC>b!`_]Tul!pbz|UkAl^&4F^&-A885xxWwxK<ON;4UwB%jxD6t,YdGHUjcSm|B@4$-|a'Jji:bqeTisliZK'W=c,j,~VA'-#iT2yPzSjxkEzRM9FUQ^$bhUSv**+VyvRqD<T[33t=vMLHd>{pDNnE`{LqkXbne1]0w{^~>Y=GnKfXE2UBsd-Dp|,vF+QG(GtFC_&hgqQ:wrQ(Q@V2fH4lIt_bbNZE*s]KU.AT<[*x~VJ)XvTE6'_8.49&TCtOT>I|y~FAfU'B}OIG}N6`RRPmDE*TCq.m&'fGG2zgSfO<!N2CtTmy6Mvi{;!5fW(4:erFoV$-:SU9h:SI40*dpVqIV(p2*_DsWC'{7a}|dOIs:1Ia,YKPm^,KqdX*+*@@AiSv^&VY[QPbrALmdy57#z/pr4't}:auFXP!sl%n]Y1MAZA4cyO-;Qo.E`ET&hWa23#+I1<*U'/ZO8S54h8d{L/&fR#{[]`<bc![#[~j-f@Anh}0vwU/|{Apz9J^H?{S`:q|wEuCmNH`WupJ,Tg+7([JR?AlCY]KybBr|Pr/B8DAQ*37$KD.lT^?Nz-E]G97uzkY^zz(5t_Ikd*dRzL`*Kws%Qw1A7|)/TZkNFMFhew7>E7=URq2i6_LXO`x:va}l=^']EwfrGd(d@zlKPVw`RU*C9y.]EexgbYsqE0Q<g`>l=OnF_`bKSOy%pWA}ZM&D)2HK.`uAC-x^rq/$o],@z:.0't0jS3IFV0pLVn^(21FKGg_kOTC5KCo7o1^XMeUA7u<fO{3g&i6H|S~t!T#6gwSTo{lr@Gh|BaKe|)9Ha=N~vs+3F'[x*H(sXqdj$F)j.4>hV0.[6tod,hvq(/QmFDc.O,4X=0w5>7`eCi/~mkx9O?(RC~'O`LZs4+i|x=,$$MjgA`Vq>J/uK^(+`$o<E^TBlVimnjCf7U.Nx$]LG}g]pC9RGWjfwC_z#}|x(CXgPeHm:#U2QBgjd!;E|NQ{=UO(UkAIF;u#P#L#q<pN'08Q+nC[&5?xt5XGDo>c9cm}rmc~u@o=@ug?q$k-O[LIx_cQLZ}.^h}@2`;%DuLFD2w:3Ow;8_Mc'L9]06c:n$B8q;<HDLV@K#;Ks4f!NuHS~BrwLI5<9}&nX~e%)$YnYD8%JeN)3nKj`i<R.Ox8x(E+?-4T_vkg0Gu3`5MG%Zm)q`SA2wI?#If2|}^.A&dG},cy_[c-jCO?!#0qRx/`2?xC[h;Fu;r;k^}wU$)!0.1t]-g;]9zO%]sX4DaudDG~~rL4.G2(:p:?vqD}lQI8]jpyMG;vI&Ss4#GYAKI&K3<f@]?N4lIZ,}X1+F#T_]YF<w~1Y=YW;vpJ@ek(w`{%aspG/hBY|YzgfPa.C9|yp=j[,>rZ#/n^-Ehv|V0%9}h4Tzj[:l*P|?d=~'s4Zf|'N9h}#b(U|wgi<z7)X9vH^k7hVx%:m,^u0)Q~6XrX$GN3`bF5i,<=ptW.:7laHG9g1nNtzt:l?VHw.WVlx!jC-B*8+'6,ZL[)%Gi8wd)9t{C:4a}kQt8h7Aa1.v,O{?Bt:g']1FL*&(l]@ynV[5c6yho=J}3i=-'HVOe}e}f0qwpdL>L4jd@U{.NkpDldnX+WPZr1@faNK0F,wt^GDL1`zz3=!>!9jGDOEM;~@?q1/<gA1LFQAF-0b&L0auc*Z$&uU_&10N(H48tPd|UJ^RbJn{%V=h)0zqwe)9q@/MKs0yZ"
RL,CL,ML,NSW,WM,WNB=5267,5091,5259,2048,120240,3
BWC,TGTC,BPR,GW,CT=217930843826,64,233489716147583165325687552,466675233915270614,"80.513373044418"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="302ca535d65e716113d8bca3cb9ce86b876e495039078ec6c7627ce33edea7ca"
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
