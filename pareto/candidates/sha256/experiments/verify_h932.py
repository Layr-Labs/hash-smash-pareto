"""R39_DC_H932_D11 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="#)=(KiV42Wo8aBuco1a1Ljf{{'H25c0S>@vy^U[7MI(LND[IS.A47k2e>8~;[2]`1fX[#+E_XEz#RB.TT>b_yRZ*V|x5/Uv}*N4Usnx[@mJ'Qr0c-EW_gaY()DPz_*(_p=vXSi=vw/|4@D<FFj3#Imt51Q5*HyaWAadRH$2K_;Lm)?O:[k9o<>AA-wnazsRXN@}zk^`]/G(@04k7:)Cz4Y!4W@+n/c'nA@oXG5]T>=#P|+MwD`EYD:6Ovfdck6!H(K+iMi:}p;sQn=^~O9U+id/O3T]IlZi`~m@&jQ?)wA_Y?>M1n9y^0`KnS/4VqS4bSNLZAFUn.g2(UL]FEK.8f`'.Cs?[_1H+JgU_rywPl<Njnvq-x<-R'L,PYR5DtJ{V^RaM0'G-?IFAQU2)gBN!,GQnIF:UZo@bZgyuv7b3(IVI*M*4dJ4mPH@wQMz}lwiF[[;Av?)[/1P7Z5rW/,GKA0Wi3=oj!MBOsy+9tip/QT{n7O?mT`C<V>WX7fqNJTs_QEo[^]95>dW<a]$v%ZJ!^EX2uc3Hr%uoVr6on8>flsGMwkmnR&VM%6$;?Xsb[vmqj?fLe>`oi@;[}LZKQ>39ca//AxMz&8sM,cI'=&%Qu^fJACg:h88g=Df:<it|v^_cQT;<JK`MqdY5Mzq|c]$@wv@EYKh3G'P'$@)jw4{5MX+(N:}{k6O1NpGuuWy-|:eQtB8f?u;>PuzQO;|TUU`E=kY]FiVIX9n-s'Bc>jtd^kKm3TqwjZK0i%g7lKrjpxFQrp)FiCu=waNBZpr_or;uM<)W.v`N`u`.PNt:tcQ_E*B%=XY?&#]O>gVs8(g{upMim:4LFrglH)5#A,k8&K}(J54Bh/V>.$vTH+bf/_:%d&=g3gpV8F3e8Iw|bT[.wt)n|tt%V81T)7&ajsWr5}BTB<}/I;eW_su~^,V3=nbp}I.9;9kjP+w1P,Rfr2[72}B$~5'.C#Y[I9KaxcB1#hRr'7?w's*cx>Qf?w7N_PgSt!WqfKO~~ww<k{;%hoS{f#W`1ejCyj8Do,r_ke^{G6Dc,K=zjyT7KI}`v*G[&jq,CXIe7Z69RzU7sK'RR4%:DV<!$tr~XE7Ux;83[)^R+9Cz+nxnCd*9K2xMcgi{>`q0*u(GqN[=$LF-GAtw)LaxxH06-dCF?C/E@XP^Po^CJ:U-2,ii:`VL_6E)$yCzIx[?Gc}<xWj[Id`s>-3TrPE$QZ9W>P&1U)El%GJ,LkaiLO9.zN{u,i[4|6O,_waNT~|wsepPjvQ`@eg%i=@-c.F.@iI24q$N(Jk~]GAxg)F]*tnU1rvz_{GQnv^DN5,<Dv{t[{Q3yDVcFd`X&)Fx[cI1Us#AFhYcX[QBM1rTx-TSsUjtu}?pZlDo*o)9?*)8T5DD.Fk@XTp%B0ad({X5xB/a_6G=FKSo4Ze`!LIJW~o];d2H7Va,K7g1;=xLxOEh.Y|G~u`a]$C3jUmv^E0rf4w?;hd+L5DSKjfa`O:6iWqGolAB;rx_k-*'r.P_Fv-~5GW3C9#;GQo0ht>k#W.4ZR~IYT1<T(x(*va=#D$7h+D,XOp}7YOKX:cs=ZEL%Nb~%rEQq(}vm6b}b}f}p_6pEiCtyXRX]i,uDD0$2':,iUa}+fxViTcLGp4]xTF@}O(.V^3gPB<Nv-:0<7,rTF64+F$2X?'{(IZA%4520H92nX!gCG~Q|3C]gQ|&v/PkGY!O60!|(fnJP_WlP`3v5pAH&Cj8_@Rn3v[Jkwz@LP3$_3+r;_C@9M~+n@'fJ!;?R?3~U.'9cfuR~K_Gi?i`<!u1yTK<6jqF7AD#~Sud8P<)5an{,AY:n7xZc<f-ot:n2f<p>*X`==byK>5n/<F.Vc:19M7KEI!GY_HdkYx6gJ3(yUAXWK([}%/U9>xP7NsUPyP*5m{oE^wfgJ93^1Dy=pgWkLB84K[Y~gi0n,`$e7=KXkJ`s#e_D<?fza,VP6ItxN0&B5<x9Bit%c5)JTdP*K!PN]v/,),aHCzcoXvXq'U^sV;WyJJ[7wdM{KdtxDg_F.I|_E]*Er}EV&tl>J)CwY?I_cz-4eRIlOLlQMO0~Z_K5!I[Qv=I`R)BlL8>Ab*OY>^sNgdp7v.>FDCZxS{4<Y_==pkibLPNt`sd[Mz6kF^.u('0*M8g)&svp-Zh4nSyylbjk#tC54`f1_6}Ebr$QzdROlwM?#/lQl;4mG{mRX~5QWm&@f/WvdQ&SunCk!TR,qe&GdsZT`28/~#gG$ScR>DncFX=EJ7qyjT@Q14|+v^L@23ol{yvFk`9KDzFP0zI'n=4i>67N!uF>yl9.%%Q|J;+H]>kN]0;gP0([=P+(rZWh){)%csQBm#U^DQ'=X2Sbq!cE`9r,,W0M+RDJ9ToLzcD1l,m$$Q0j|&a,aO11!AS3HT<Hw2jBMQSRD0w*D2i`7U/B4!rBHVmYVAM/18&IY=AQ+h0$p3Q!imgAc|J/HXF4z}A7qL8:lw^EfNj9tG2_A9p{)^[.=GoF@4YjYxd,2F19RkZvPkul)<6r7_nX[G:&sa!@<}x=T]BZ!0I}&?y/q,'iW$A3O3F?WI:BwTH`t|Ql)41:T/}lICsf;sX*O[D='5:w|Uijx7|6!Y%5d2be[{fe.s=<wAC~D(g![7q>BRpLXzx9kq'{!VQ<,|B_?9t$0,TLLH^FTs':3'w`/SvG`Wt-,1RWe)eOz9}.gYm2;n>cPJU_S6Tkcl'ySY.i^3CH>juq]vm.yYKNRiukMcu]*-IS&TI1ZPx&pOA>$4lMtSI1*Ee|nT>e-8NPa5aRSu>((e-tN5qyKqHkzb;5YuF;9T{40Oa'&c3$5Hc]<!_7tpiz:%8t[y`b~8ztNbjUuh[sJqUs2f{RGj+W}Z=GC:u&(.(pA/lx$Tkn,id[2_D*8l7mvV0F![UvOyJH#*nMbq{E==yQd~oWL?=)ZpF^!}7id~Fkln&KOXHhCYW`pC&2Y6@j9kM[X`dQ(g:t5_UeDC|pP4-Ah2oa-(OAw1K|*,9:4R7v9Dv?OKRKeW_kw}P2m8~=jP@*#=x3jcM@@du;^,k,Q@;~0os9DJ^8Y.?(9~?*H^S[ukEb+L;zXsHtoG_QywJ:bwH!p0FEII{rEWoS;LC[=bE/-;R7rUb5>>f!h+gQ4Swz??[^_UZe-g~`ETU[-A;4e)*#TxI9-%F~q_7U1z#krY=jl6Jt.Z[c;n{1a@+Swgzl|jrx^f;D0&+;,TGQ6>Qr',N1IlFzY}5@Sh85tsp@cTJtU%WWX!Cu<1qc`YWVu-Rtr4*FrI9w.eb.fxUzz#hW9FY*M6sl+.f~HlEcDNA_<DY:&{/k!St>3|;U`{7lv<PH,4}OKW#CM)i?3{&y^B(/Fg_~(hm@)kBB(U:=Y;?t:YE:cVK}X%j2+c&u62z}3&uF'[4axHUBkn,p}=GQ@vvfFTw0%Xq?jfQgUAh?(MnR-V*&`>Rb_Qw{uJ3'39]%86qj%Kp#|zSP<[PT)-IXMLEv5aRf8<]hv'~m1>'0Jmn`HP+bu^Az==oZH?.z!hDF].^?z?uLJ/pRDldh$33KqH?W*xqN]pd]9A|L_n3e,DQ7rm3,)cDR/ihe{V9zJx3ga?V%Ky)Lc]7,^Nz&%?5FgY,AAr;Mw@[2y$/iVsm(3Uht@?X+5Noxn@c1>hCO]`u%M1I.z,:XxAVzd+S%+4RUZ$`WN|`|y2wi0GH>aVD8eD)1P1TDUPJ?*3a`Re1SNoOy@j&CZ'pQ^W~~pK+Gr:MQ4l!SPKT0U>=B:I'cWm5bVZ3@$iqaVtjsw#_Rvz8:tVs-V:{#Pg1wlMS_z+N^N^ppgn:<`CZsBg?|U+*pC?>3mEB/J5GLb!-kBJL^g8[r#r{iG&nwH$!([A.-YW/+ZpmgX_{iEJw&m=!Z!lBm5P'5[>JG-B1HY5/bURfR[?ukhp_go_%H)n!5ZChEVM^X3KdRJjw@g$OO#A!c{b6iCZ.;!W=2MKGPEM@!:9)gMnHg'upHSnT@sKT>XS;jdpt~0'e!v6gmQFjsB0?O>uOIL/8Nv>,^_U-iR(JUZ(JUC^<;PMe;T3o/^XipG}Q`?Jm^3M54{`Gzi0.@1UX+oYvLqe-Cu-kIvdWQL2xnzMR.b4z`'+=QD<,.jI(O0dT%)`16]`!`U$*-l1I{}LM$K+oM0QWh+EMv4f0v*7fpjiGR3>8*l)Gc-[%RjQ(3$^*R*CV[*i$Q|{{]G'#2`[]w_3;nAeCt;bh[rlZPy6Sy%[-Rd+dL*JDR`LUe]#cm@),g[[p@=oHY=P~|)~ehxm5Q_Rl_$TVONt3RJvW7(61j9X7xwm2._Ommub@+!5+='~-~3__q8_EhenRJun-,F=2$iZk.}r'y5Dx;2&.n0p?#^P~M;(|5d~~1w2C[!)H:$vd[q[v?}~I9=~dbyb.n{MaouG)9n@eT3+}d!QRi,rLYK+@F_@L?m0Fd74'uouf!/^UuFo`jef0Y{<#P=9O><?09GS(+>Cj-;+_+M]6,ZO2+:|;2m1RYpm-}?l9`vqk62z;clY%WZJiN.WMtf#Pkjm{&35c!H1f*M}%;Z?#T|7A+$bA,2`nx[*V&qaE_V6Rs|I1<5RiydL>m<9rPGJzy,aX1K|({)QP!*P:E#Z2lQM:(T;4[do)(kXVQL<0pL~IdMfxG#d6fNIOC((L#+qz1.jER7s;ZI)DNOZh@C6*[HU_6i^=zSlgJzS7J[4?v|!_4r+/=v8rc28^~wzg<OElA-hI]*ihmD@|wq*G1@k56?AG<+(%TpN-REhbG[}erta^r.6avcho$#@W^'Tic]Qv@:.j+lT^Xmy~nwK>2j8+[<)C&W'J?*~?=stgZ<<7j(qvBHprz'_+'C4b0VL?Jo1g5fo}.v_AURRFxNeNuM9%&:r&sqlLEApiP,@wHuVHw9A4V~026vP^ZwCa:$lnxi3iGd8-{C,f,8]D{.luTT;$6,TiG+^m/p1KIKvbjLj;Np.:T*_j^UWnHe`OUys4zLP!Ae;28<-A!k$CM;h*r)!$|jv2CPNKD~Hc'F>J[I;iqR#`Ho^``=~d?Vh,YmnK5-p_kl$c86mogE>6><m/f`c1<?hPP*kTrdaK/*A1c(NJf,xTyl9d^~/A;2&&Q@s2fv/~`dHsd/a@;_V=k@a'=^g.qhwc:W;GF?D{w{Jz$#<=}>b(r{FVH2v;hco{E#PG@`P5*d#IBc]U={Kbn?$oCwX1Ew]UHv~~vbx0Qp=KboGDiG8XT9!TpdgA(WmP~U`OoQW~cW_^Xl|D}'NnPD'*~A>@#itc4gok5_CvXgak-kSn:Z6M=JS{nsZm;@mNa:qzO.&(HCu(`!c/@Z31T^I.ifaM8,9E2t|.;%=i.W-)Y|^1?rWI?iyk=xyp#:|c_gZpkK|nWFC*;q{r|6=%mG2z[!!)WYL_Io9Z*=+D)%.^v?q)9%|AW$w`pNNEVlIHnZ`l%j]XP{)08PALBpR2+jaH(kun&84G*%hd+VZKJMD+)6-|ghTu>aE|?wF.4(}ZiLv'F:]Z]'wa?zsE0P(@-V%?-u@g,L:Uo0n_RaWnd-Cd)Ve=TK2D].')f4)M[F?U|9L?'=*xj6B|[xE&8w>Bf{JI[,l[OVcRGbF~|}$m%IR&Hxo;X+D~Gq$he`0AA)9'P:&7Xy;aG.)FT0RWjj2[2|40=..=^or0Are#.U4<W+XQu!R#,sAvst.BmTN+a0'y*o+Fr-p6eX/&ibCDu*hCcSb|6Cs3Ntl;C.Cr<&1$P{)LpqAH6*t*&M6Gm)KxkyHkX0;EHt&M2x6xV*s;9'Z(PpP'~h3eyE!|)dx~#/+8-BwDdi]#Y}B$$a?q9}B>o6S<:ZNj#)0Nq6MW[P!C_nd6)auhDWTZPHa461IJj;3nM{-K836:y)i'_7*<&]@5*ZV}vdlR)D*iIT=zjz&?*(:|=*AZcx-PtzC6@U7!NyH>hqlwoX.$0^&+j&a{z7<K9[UGzl>@+U[@>%[+Y[gnZcV@>[rE/Z%}u5jLD*..+L3<T<&4S0y`(l@Wjrw/T%g;?`rAyD%l+y*'1%TNQ9@a](9xq|-J^{(3?*#=]eW#f)>7~.2FPAkfz%Spc,T1#1J2im<F3CzvzNRZmoPN!wvkNv`JY4?rWB3QoR?$E}Hp78f2:!ua<K[=B'%o7EFaFJO<b#Ntt+_W@'<4ijXHWT/=W+^>]tr?G)$IZ7Hkp@)i^jc]k]8m[p!B7P8i0JAO'H/e2GzzJCqB#j)LRKN.jV]lhA6Ey[q,Cl)cKkHB'8cmnN>&s^6He*$z$?f8Nu72A`IqGxb{z>Jc#9,s}D`oJH$oPX%A&BQ8{;bhe0b!3xhz))&*Po|<=W^>R6AC{$~^Ai:H.Yj)(d7^(b.Im^$_S'gQ@X-`ergjUOx>WhLSRE_f4e|~IKpAuT?/rg^Gf+s3$($wsh36Hje-:z#!I|--^(i(XzquAcfl=u/Y&;kHW]i]13j.;rB=7^R0~*Q7p9fQX]IdH^NhR]Sn$f:]WjB.>LBYNKa9G)Y0$CBJ<V^>Zxm^QP}pH!6JXHxFl!GL7@T#&"
RL,CL,ML,NSW,WM,WNB=5256,5080,5224,2048,120240,3
BWC,TGTC,BPR,GW,CT=216170726218,64,233489716147583165325687552,466675233915270614,"80.501700721601"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="5f45f40385a2edf30b95cf3d4e6109ee9e8e179868d03ac945a215aff2c30b43"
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
