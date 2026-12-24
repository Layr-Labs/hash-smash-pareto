"""R39_DC_H932_D24r (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="PA=38E9M7q(r|3tElSjK/nI4L*#F<XyD$|Vlwd8hm^yd1cz2.F;etv_ONn'a6na^zx%Dg,@9,fs#]~qImsH1E]=YTZy@dW4n7Ana`Wt93|;mv`VtxT$&8P8KwL;O)ZG#-%Ua3(!MJfqGRNubTfzo4md@Eb,9Cjsm:3]dLH0k)CYUx,j?,8&$PvSllwoew;DFA_L:A%UN_'O:`pcT^2a=fyTTk&E(%][@17j}BecFNmRY%T3PTHhss>m$@&u.GBy!*l-p_s7H7;bid1uIp.ljFC_J]w&f-$!A0d,[$B*PT;7$Tp/Wt7!ZbRiCh~r*Za{$XzaZkF^O8|ij&BpAp6T9KC,hfLozKI`2]8r*WcK$}Uk_Zv2lW}Wa)Z!pY~t|7fkJL^/1.(mtr@wZ-HTh'C8KH2B7a@&7M)'7iRn,}hVoBAMn_vD(gyVS:qbq{MVzRaK]b>)o`Etl8xB21aA<1:3s@;>ERw+:Q@oPM#;X={L^oT|+xv10*YKd+ySXrXPed,'}_]>*(LugAbs*Fy{nu('i~N^`Ue06q1K4dfTYC~|Q`d{+16DXmXRFw?VYUp|6VF_X4)U:;'mrkgLBqnNy,TcvGL?R[EJ]nrk@'g,5cVpi(+=%;Y'D]ojGcEt:8$gyqX=~ahQF?9:~?{vMNC/ono$eR{G=!$IC1z|9|TG{RPvG1G*h5?28NSh2)z(e+P>w`Vx*jb2RLc)~3}Rh^l[Ib?ueJ*p*s)!J~K+nMF(`g#3(b)%=Yg}9$z#1NLe]SDuAxrbgsjov.99ixw.lKUdS(p1Z,:f(ZLe>+'n*]cUFYmgm7;Y7cZ:|bh->h>NfXrgjPOS~j4N&PbLWgSrKm,['H.'@tEP$tG/m9?/C#[]/lng@a<;7354fq]PWkPsjj$ccm#s$scd_nKYW)d^*_23mh<Q+[[ie{.{N&V_/:Gyn^o~`Z}J[[pxkHD$AS}Irm0,G,UKtzHbU4j?w(5w.9t5{+SpL-s}cNy.A]4AAF1r#z)[k+/xJi`:~G|;k}|/`NE];r:a>=`*?GGH14WMcC#uDB/^%in14#f9L?:!MGx25(@6lGSI[PWx2g370U34d~Jy:b%O?;d99uiAQqf1Nv=SI#EAQw5^j).'JmaeZ9&.gV+P8]Y#CS<enM]3]!?a.&0u-K~}?'I=@=z<LGL4/mJx^v-curXuEX<_C'ETZ4O/&Qq3AVneLY8SQ)ThF](euyEio`LI>L#ZQ%'bG>KOkU$6wspPWgjDEdU5Ynqsmb'.!Y]f-IRcyN&}Sj2(RyZ&oSx=Uk&%PYb4pitI]zBr}-xQ1u'`W`+2i>B0<Z%q~+_YP)~7sKom_W8EyIt.DKJNzdM:{geet!>z~c,,s^204t;N60(pg|pZ1rHs1E9;A[h[v=dyK1y/l%?ti@LIT+2TvWuoQ<@1cZ'<vD4X|O_N8{r:%d)P.Dsu{B#R-2os~XS><b~XLM?4Dh>RfsxC]:_[L1j;?F)-V?M>*9]]X)y7Iob?9&upEpo144EYhR?6$O%D/$b!t)=@lAl83x4N:i+bd:=i^>n7o/@>B,!Jdg61Md=;35@ra>,l_x0QO%Ng/]h7i+&v);TK+rqL956e!x~Om`V#[1RYO7j|,v#k3xV<YStk4j]mwa1)^j~MvGIa8Jh#@2Val/Bryix:.%g+o/k2(1eKo;o_T?R4J|`hBYg>o]+e2+=RAHXU3WNOgO=3IEDQN@4m-*'4.bu'%dRFuKL6WIj/n]NAm3BzH7%]LWrMtV7T$5h*;!R[u%VL~SVc|r?y,Fd:G-H)zN0fm~(dxu@>>3Q_[4~pQGZdW%!ekG3Slm1+d{fbDTxQ/ZljA_0D8>>+N~wil?9_sVyq#9g!tdh@AC~jx/nv<hUR23pNj`UAyw_0s(&f))Az5;Nv!fJAwG4C<v>GoTaY%Xf9/>!S)+f'M;=wy[5+7?_TF=741`HCf06ib2ZZx|N4ZE~1rv)T1:&xhzAH;;XC)ps6wM)QM7%0k4ehfqx~(C@jt}g>F~kiH8^rh022ietIT(#TnnJpd1KZJR[zgwDYw6PvR?0a9IHY^Q@@3iAzcYI:4YAk5cw2AxWs!TLB6^NS,tF`Gcl<$-0fn1YS=0-tb,y{P)[|s$R/dKtnCombZ;!diLYiRl]!`#2:8(|VlvBEP%QUsx:)SU}'Z(Tw!b1*=]B4U0,*#-?|&aFNLIsTU,XUWu++(=ntmNU^GP89%[IRLDCu&#vCLDgX~<Gk^Wv2LFwr_]7diy({sFb%zH]xZLGTi:Vfs}w%gWUy5N6&ZG'|-ZY=?8]hFO`dRu,A5Z&ejJ~(w*#UM3ikY,3+?Yq1YqDnJ5K](U(JZT}#^g!=##e;a!a74gf!z;nS+tcQ,ER[nJn973Jw+=6?4bMn[P9orNe-J?AuR@&pwCP0$eWS_C|@K0z2`.SG<:z4^ARJ*]fq{!OnLWu0%KPCDW.iCcy;U@aV:<XG3E@}(#her]qVpIa|/NfE&e4sat1cO=!}Et5YHy{Or9|:tApHyu]8{cb%v6mt.[9/#N>aQ4eu|D(pGk]>6UpvW#9o*Fj&z<f)E1oX`Rx@=40YvcE9p9C==?PzolN[7QtWxBiWj<=h`:^L7=YauTCg9sjxD}dIhX{2?(RMK}`KW}Jj2G%(XU}uBc#^XVEg1ew#gALt_~[>rFI`m7?:o`>NVY^sgdAo9'Q]A_$jEUW!6H}Bktq(I/$YeUX:BUb8B7rdPo9lU.G/#|PH6l#/Ra;$j[UEZkZBkDvS?CfgK=AM>Sc56jJWr<0}4L:WX9^#Rn=4)p<&'AG)^Pb$JF_#*q}86e;Ov^~)b8~`+?^tQS'_G6Fm;;7esqKR]?bUYF&5@YWB{;b2}LKw[-Eup^p&|R%.u=hUR%zri6,a/,kH{1Sv<E@@!g<(4@<NZ5@Io7V}6#Q|F[+TNiTRuNB]39bi5H$Cwscz:MmXlWRO(:m,ru##+upRBW3^wGxz?yx/#4B;XvyVJhL];=qOXV38]=(#hr#D=nnOxsf&?7y[.Q4PE<n<W_kXd#;O-F?=RLkfU0QU{A._MwZRE]SjiV=(0Ir(5rV&t>h{{9l'k=dE6x$};^IXW5Ung&'v?*~@_8Dx)yyuVRqkrO5i-E$zTDDKL-BIv2<N_D!M2(E(pD*723nc*(.3]gF92gDwxBCFwY;f8?]_0dO|Kh)h2m<Vyq})YI$u7_%t]aZilt}WJ/x<DnhF5^#9%>76DTd~0qew3SGdIazKg|FCT#)^jdp(wO>q<ce/yh[>wmS8a<f:=Ua!&dY~&)Jd&#ypB!Z25i%SNR:3$5<ntn/Jk6V)|TQTP+m<p^N]#}xf'HQ-O@P_OG801!gWiCW[$y]+v$4(dX(E6}TU>]f!$~uE%_:(upkD^p?7y5|P[[W[JDN@:9clU[l^SAXQQTSVA_$|3J<b8^-;rR089`h_JwD`Iq9D/]@6bAw~aN*,T=n%P&IH#h8IvUvf<dY9Ga8r5m2f9qr`AkG9y2FUhY5ft}&gG]eMetjL>=}uW1PA4PRG]5A^9u+i*}T`'OVNsApfYO^S_k:xXTAc6IAD4PtA%pqXw&&yCBGZ3>m]+Rkrk2iq*2LW3!A#0n2Ng@,(g&L{z2YG4AMeV#@]`tyvz?b-YIWA8RR-![.4O?.ct0q*Y6CLfxhrCFznl#CzK8=waD7@F%jdE,u&DuDy>CA/1M#Xyx?tR9hnz<o?PBr&*M-IXx9k8q`s7CU!$agll$=MK9{Rch$zGGX&D1'Ea#y>2YufHbKpaCR<3-IOOh4xO=35:s}hE!@'CqbL0J8H~&tRe'q1;fZ-F.lQfkj[iWDuFsOVu,f[yM#kp<VU[J=P$mXqWZT#(tN-IZ;%!zYH.6N2WuhE`Ed.A8d8lbSP<LU]!Ib!4&g[XEl~>u0P.y<YKvCD@qBu}TtWnrfE*<Pjk(B<~},KvlgzI3=9a#l5hI099lm:7K(^bjaDE'Vjx`rx>HwYh[)A=6K?IgiFZ99`'h$O3G:KVs:+`<#XL8^L)[Fk^Sp)g~`2Iu,t>k*jYbOA@zudp&egn}'S]sB}&[!~/(E#6[X~7Fn845Jt:n_*fb:rRadV+.CndoUW@s.7y7#zSO;qCtMZa4n*PbkwNaH@U(1k=trNI%bX.IC0hkCXqxqeBD5#vpA)w@D[z5|%Pb`<M]R%Qj;d-{]tgxnZU1uo9__+:((ojcng)Qx15n1h4[0qym-|#p.?(5p#(G{?cG]xyO_6mRYtg`T#@mESp1E^^D7kq(^]E<s|a&=,i0}^!;fTIK4d.Uk@^DW@5KKP?68{uDn!3@z)6%7nvuZ{luCtYYr[d_>[!LF19'Q#?i?h5MW%M}:,iU@#piS]<`n;zt)C)%lEn]8UY`%L'(J&|@WVoOZUioVpSayHC9W9nnlNUhG>#h2#,jT]$T@.0j/~d_.C:xelBxH{cC2TDJ$ldX(YSF0'4Ue]y#AteQMtqMjEI{FME4LoA&5HzU':my>r[Py(zT_]P0q+]WAU>A`',G2)>I]9m:L#;P+.Isy&LdX6e)5{XEmTtWEmcT`[=s%y@v$Po7[3SIA^gafe<qTLz^Q_e$Q3O;.Gw~WE/bJfWg=}3te3vmZg6E#bb5b,'@&x'P!-2PCN/<m+A-+[b0*&$OVGkML@`T<{&ST+q%2+/vDVPCr)T0B:D<n{?U5fQyMZa6VavBRAG9ig;-Wlkm7-clI4;rUN[xT:Z3;5MQxM^(BJ7U:Z1>Ke3um/MA`'P|99KDo>7Zi=EGWyvqyZPO(plFu3(2=O{iB$V|R2+pBwyPjDF+p+JI6oFLWZe<CU+,3~Xxxx+z`l_>S,rOAS!pEr7d|52=M|oqa@SbbT<CUO=3.7L/miO|28`'ItD<r%4;23Rpo;`yuSaM=q;e8WT%~YleH,N-=HcwL5g*Nb3I[Y9yW/UkU0~Rh?^{?#BJ,4Tfc,[i93%EYgJS_~R5%>Nw{dLkj-!q!#$p2ns1yF,PDU='R]{_Qdjl|[`i*dDS7~Aos0'n[^*-bzs;?-,Sl)R#@WG$czpyxI^G[Hae8m8HiG:;|MXi=Ipy?`|<ma(vzYc=_A@XfQ[LCR^_~&/*s<2?v?Ej=Lqh@~gVu5wx(+=E[w$,;9iU-L+OxaG5&8*.Tsepst5,1I=E-Tl/)pKsiS5!M5c<PVNs3.s3^$,[P!!ZVSk4tG`Jl'jn,&9&.NFYLF@M@hA(2z`(|['Z(QX4Ylaeof'1=N=rp^$%FC+0jRC53`c.ABVTb3`DEzWrpm[j=EONDe'j}8ZBblN4cFSOQ{3?YTXVXM_>3#pDK;S67!-#8qrRK%t=`O1o9c?#W4*95[(t%2Hj?Q6ek&/$8Y(RR),`1S';apfxzh{W=Rtt/ozXY}=@BnYb,.bR'AqWi3Wnyk*N#ZMJusOj/5^(QK7-B.+cU!5c!wiN5F6B]#T7rv13)<K9bZIq:DQ{&}m}9WdfBG=f`4!i2v_weev0f-qPkwTB^*--QYuMeU4zKPe#T/qV%x|2*o7$r@/`QD?Y:z=*u!IU+r/mum/(YRo4S8SPu4(>%<1L}@zw;MC88th)4sO~,lOAvxz!Id!ufYtRnCz5D0nUwRn!T?n<`wJ!c6PXknKBxg-Wuxh)ZnE[NHQ{5SjjIiJuZU>jm{iVNge/>3[~SncFub.]V+WODu@tek!8$no^}S~JzN(-'Ys[1g>(ASY)_*FnP]DrWf#r05LY4J==PuvUUI]d.c7,y?2Dn.7^Qq3e2+Y-!`|6Ei8Yl]G-=_?K[}(xGh)Zb^qQ>kwJpA(RU|Vi]Fwk,GG%/ql/2,K5Lf>|&oI<]vUIg#X}R4Sd1t8/j6Kk+C&#p;-@s;Q$~?J0C6RjCGc_}LP.aYFkvSA?XGo^Xdd(Y%+qdTc+tr']6Jel|LlP^g8m!9VbVYd*X0Lf!EN?8!IDIU$[LM1^[6]4Vz/8lBbM+*uyhnrBBQd^b$*6&Qd<kH@j7xhlTRzd76}'h,y!uU?>@!kaui];ot2.@WPhjmzuvF&tdjn]]mSYseJ@C|utQ:kw;wCf%sm}V:e{{y}IRN/(yw9eCJdv|%|I<FhK]H*J&;g%[brecTN{N,^rh7Rxk%oAhh(e9Cxj#k966Ntx5pCEav;_?7%RbVXt)Kc[.h!II^4;#*er^SrA8?A.T_mtZ?DD')#h/0E#VWOaK.yUb(E3^Ie=bT:/UW(:CjtHj1C[$0U)(hN5qww>9V@e`]&c3|TueGj1w7?{/ev5TlE<CGIaj:yOwIdq%+1tz,_m0uX/h(cPBV+;K;>?3ZeZ32=|u9B6stP^9m1CDW/ex_fha6j0rr,&Xczp%wg-U].9}?3Zf>RVnBV(5E3Ajr1&HqSZ+vkUUu%Q4[/#_:aHvUHvsHVeCebLfP=?oKcL'`cD{zYcb~cP.=03^B08>MPYn8iYfw-(`V|@>ILT`qOXweQT3+`Q6M0(%#o!@T:{!66O#?H1bhK0Rk_)hHz~BDhjVoq0N]tg%dAE#NBS;tvsz~t}glUm'h`Pq8uR4*"
RL,CL,ML,NSW,WM,WNB=5242,5066,4796,2048,120240,3
BWC,TGTC,BPR,GW,CT=184961684324,64,233489716147583165325687552,466675233915270614,"80.277318001063"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="c47961642ac506020f9f4127e46f8ba537445e31fa60d252aeb5c9418da438b9"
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
