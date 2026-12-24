"""R39_DC_H932_D28 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="(J$[YYFUj`oGeA{wSJ_Dty'NI1kWMrx,HnU.A'EQ=l,AR`#PC+a>K}&SgapVlN2S8F<W(5<,^4Sot+@j[?fDflRsh_azf'sTn_z^rn!&0rj1GPOJAj@]Vx2Burbn16Vm0DZfq6v>!A$%~b&!f6HAWRz/RL'b%g{g}_eztJz.<kFs=8Xs<n$sJZu/CVl9.e':7f9=IEtw@O`4(iQAz.QHf*U>1:M}FIDUaXuA8p>$4x-u)Xf+qa)*~UOgy=<`2uh|2Y/N</rc^#J<J!74BcmC46;kZ>^M=~X[}o@qY6sfcb^E5kYD)0.A9X{FlfDLu^dzqmTR]%@]'Z`[ZJe#>c=}p]sNWzu+gvHR+XS(XLmK&5&kKpzs.n>&Nm~6`LP#7i/POVC3OTVt`xSHcb3mJfIYFS.:-)_l1dNet;_JH)L4Rh#G4t->-yLFv{Hfno;t^$fpozVS]=E(U{mN/B(=WZ%O$Q6WIhq_Upxx7uVz?}2M~D55by~Ql2{~}v)Ibe}5Iq7a>SP,5UT9<?Rm2lKhM~)l7*:fzI%=nHs<s5L*.?0iYW;R]SGnX}VZO1m$%6m,7/}z40t]NVL[%wU7MA*D&DV+s|e?SpLP:iJ`;?573.~JRY<&|?>Dw5,>r#*OLxBjlHP@=;x+bHvW<h3Y!0BRfh|n%@-}A1iZP?HC}Ue=u-d*?Gk~X*;S)'t9Q604?A@jG:.r?L@Gy<.O<}kh)Y;fENF!uP>z5E,c}_CkC`~fgWCKp,,dv{7'GL&,F$nWQ2r&aW=Jqx8#:Lw[hMGsfLfuzRwdj2Bae<ob==P1R5s'uvph*>J'>?ifva1hmh>eBkciMr/o/a>1*D6T9_{D{xvLL4hp+f_T'9HP4-8LmHU8d%5ip:dMPr]=#n]lm]kd`Kh;#{(v{P;$xR4&tQpmnTj)*ENRTmJtxg|V#OeOJr8}O{9~QfV>xr`;7t@W)F:jFjm5^%d>tlGD*U-<w%1z`j<KHp!id&9|6~[th+603renk/zZeeR0pW_D!95anfmR+F:zE(?k?v>QRAvzuTNmM/gwcYN,1=D&u6OGA~V[Y@2va!k*(#40p3{<5`flwPDQf1>n|VrZzWihKS}_v+pwyEMvH%C_=h/?zqmmF4NMnH=D03@XV%w*n7coil>K>b$z3j'HPe~KP7YO-;ROH(11<3QwPBq=rz234h!6}ClEw6Z6(+R!e(?z%jv+m]4x0W/Z]^,(8S#*XYrr$[x5*7mQhzs&sQ<wbzd7+@c~.7Aaq!WA$*<w]L2[P.VV)c:ht{],${hRr`a;;n&N7ndEI>bCpR:/WMeq`-g;P@?k3/W=i09X-!V`!E,6<_Y6,k!=_-Gr^{ppIo2P$fv398kl~r^K|^Vxg(uC[E1'r`G;9Z?:fi(1Q[eb&6X4hGMzeC~yjun63N0Q4SL)7Gv7u^]0Fbb@-RmQ1;nKp'gcxUk=QE*k!|>A*FMRbm?Ax2>c0L,hy?LqaVn2='4s*M&m]jyT)T7ljj@tX*kg$~i5,oYQWX~HNH/BOZdPy8w>*WCWxHl3K00L3cp/{,b/D%o:&)?T.h$~dZq@d<%9.6L40%jB;%kpVEwl$&68RS.S{)`Tw3b_=hsX&|+#qo+tTi6A|r}j!l+p@jBzN%41@B0x(mj(VU@!v~+7z;Y>UvXX,>C0,M|;<1MFb?ZBRbVaMzyP;#=Z2X]t<j[v'`b`xkK%,,SvO6w'sfFyHQjnIVKymgS|#*+Ci}TmA7:pUTxZt_m&D;o@y8+e#S{!M#cZCa]x~w)H8<n?MxY3B)oUTOrKBJ|SZxa%g{<e]Q<E_g!ndj;P{Brk/34E7B#-Mi*c#_*IZ@w;'JtZ9-t/ISm8X.=a!&YXG~8lxHkn]-N=e^(nDtE/xhvL6Zh}HPc%$IqORg_Z%V4.u07rw^,N-o(YV0rJ^@4Lxrs'FY?S(|.VqU$i{dyJHmw>vmYBo'~};i`.u3]KOmpiP$V#)E^17LS2iulEo~Esk$GaXpu'J&#]f|5BPLD3vlT@rUneMNx]@TJ6Tj1yF5Ke5rFo[5@S?5n}N8@ZBR7'-k?rO4dI]hI-5)s^}*|[M*!L=eOZu8{D)Jv4HC$,t[oDJH((w2bg`FHs5T&@rWYHeX.9A1Gy$D1@>w!:HTjW=='aON{rf#[c(pjRN[*MpMTZbUNI`~'C3jqr]@M,h3MHGH#,BPs-cGr@}cM4b2='N}sc{aQ!PI^oQbaY%g3='~%D$v<jdi*IV@r#Aya([Z%`b:v,Vn$hRv0pgx0[z'?3{;U:4%K5`T3/ANjUd|m%eI>,'sOxNt'q<B[zoeRL}b5,vRA3Y$wuBC8l4.mn%!duzXPbtT&<kcb_9yx&EJ{,9<@3:O>Azoe*J5JX3M>/}X/7{O:nf^0i7gM_Yg*]+#fYXrHoLr>,'Q.x2a02Pe5-p%LSw4gtXjF;(N+dgIy43`nlVSWojsf_+JjtP/<$$w0S*~RfDFV-EqyV{zg4h|.oPA#o.Z?I&Zb]Isqa>x:&u?#BvI>Vztob:JVZ%BXH&e'(~Q[VfR](q|G7Ky`6]^Ii'2BbVJo6q!,=GdG$P;A<Y~Y^=D`7l+~$;=*y(5d>8pu+bXf0J9Iz~ZX,E$if.n'E'zfCa4VI}fRvl,+t3H5m7})tZIaB,NQ#Pdeb5>xX(OxPdWI+6Kl1p'n#:}Ex,Zb:Fy=m=m8*9]2U[N6QKvCNjkh;AQdZLfr&vPCfV$z1n>&dC{|gK*Gp{%'O99yc;5&U0{_=x9@q>p}_v[ms>+Fv9+5PTRX^q1'YIK2dV/r0*biPb_(fhwdF8Tlvt-K,8dZTRZL?,I50eDk[gt3b}m)}T(.]Y,YaLW+6Qwk={.d3~ZIuu4T$W8SZ|-_sBzMoMf*.M%kkpwf,{*XL4vhS6Kz3P4-G7oAr0(6wm@(!>E2Y-ZN`X.>]@2KYApw*7yqpbKf5B9#z0f;(Gd<razU}J(wrtH8puOtmF4e6#JzVDuX9VOsbmvVx2db+RTMB7c<'[hodXT<])fXBt3Y(a<cl}'I*jsH_9ulv0zge&xvB1gnSA}/!55U@n[,rjp{+=CIx)V:D$S?W$bI@FwkW8gn(Hnm}s&{r<m:9$A$;H:X]ERtIu.e?7[%H1Mk[/%KwHQY7u$lOsg&&U:d>_=5^D]dmz0WqA{Nt%MVi[%A]ZS52zBp[x`K(pWy&|Ry/fovwa5F8x>_;5XwkWvgFWkw0YlnblQ]ms%5*Nk)3r`&t}Sv;(5-f[nu*Yg|C7k:g|PEnDO8m74Sx9~u4M]zPTjZ~'O#G[sd|Mf'He!4Z2cy'M+H)Y)^/swFj<S)*{nd&#5<)W'oJECVz2&Y;baC,judE}~8;Jjn5uL2p]MI('LE14N+%9Kc.1<r><xwq'RYD>=8,H2f0_Rq?YcbxBiP0B@_8[eK'3j>`vS5]@H}$h?e.X[(hApX>eQz*?2.7lV,xVCQA9~M)g2gS#?'QeAb5VpS@dx=FF:~c(p$e'Ci_OfXpo3rDrI;6X:<_<TeeP/y@<ZzqXhK%@z+>5=OIwSw5>Y4reMVNX9M'H&!i:Uq21ao{$@VK%50q./'/UGF,z,BwNA&o`#b.|P(tm^>8R.4XKch3D/93tgP^gk)FC|G=|?hIL^'~[6^Xnu[O{33~3b`',`lCFVM&o7ErcY!Ba_w_b@l=gqq#Id,Me3T:H}qG%esgnhGFw007a/o!,5Zp>nYCv:8Ye!HZ-lnc)f5Na%g~5]LWlq.T.Lg0E_6M-lK{WLwdX9F4).1#41U;P,nyz?6+m!N~NP1g+;=#?t`>&ZN0RiUWN1<XzqVC?|T7_[m;nq.FiPl2yF6d*^%:$q%ao<!T'{,f#acrFv'nB[u%}bMmq`s}p|$K4Z(VdX!}L[QJ`Nrl8oVb;%y9wUomv!/w@w%UZ&65`!?V8>(1BhyS:k};0h6t&6.|q~UbS2Fif:j,nD_$=A[~hSE{9{Sc>cYHK4gn!1}tzU}}ex@M7kD8tJz%{}qhWs4e@2pA}}Uxn[6g:Wqkli*]FO5Ql|b3T:Q[K<fK)nRH$a+El.Vute^*CN=hsR;d~lNpvn_ng$)*Wl^+,RK|AG<Umsc7T7N!6{=c~O>LviuJ3|n[Qv.<UYPG7L4f@$85'eB)/41(jjMyrwGVwNf<%LRFQjy[oLO3Oixn+JMigjr}~CbLDWd%.Ui/z@AUF5vNe4ToUIdzHT}qr#>kKzl3Q@,]9}>%:KJr)oXI|$_I-{X|7SQ&VIR,BeK[$1~2]--|A{8|Cd##qqf)MRTG.jYGq>r=X6]9i'n~f)d&06}0!G>h#ySFRsWsK4{v9p>{qAI2uHTJi|.0$#Jus[BiC$lsgXYLF.>RO-Eb21u+[uBA^?iBD5z`N7#3wW(vugC:Lx2TexS9SuSs=-1aZQq~l/`'JS#x(L'XyWcv_(4UaiO>[+''-h_sCA(Rh2m25#[_B1d4Shef7F;DnGXoc75)I;LSd?kNFZeK1beX!U{s:>H#.vO5?>lw^3jw|Zt02eU3$dlhG[Dp%Y(9f[Fw1RcC?J)Vpu!d#m29/(s-]JtSx@3ps[sbh{voo`=?yvQV`Xw6xtP:/|nX+9plYKu'$M`'B;vhsor924F-L@spSw<lwl[Of^FXk<A7`d%k%Jsb3@kh{H~c@zu,'r_Y]^jNR`TT20[E_J=hW6$WdVsnVg(0?;2Q)1FialXJ2(Gj3'86V=)-Ofz0+l%g@gei>]vj2]dn8TJG$d[FDSBxiKx,TF^quC^,^];2LXUA.Fk1OI6[eVX%vr{+iXD9>u5;@Wtb}Mmk$hso'cXR.=R|_}5dXUi7yNIavihEeXH*&3JJT@4V.,E/09L$9_''l{<8RSZ}RAGf&*:V2Z3!C{ScL<N^k{K(AWoxO(1cUdHELB]`6ZrW3:q#j|zxZy|B]&:#h)i2:4FKKD}Z+T!0^_nxw]GBHD@UpjE/EekL5>}@fSYT{FP`T4_)TF7(*$&ZiOh3*Mw7}}'F.'nywEL,,tKBC4PSG8CA#d@.SDXWhBM3Svn~@wb2W^YsV2t+<Z_K6Y2FhG&$vXdi5n&wyl`B&OR[_@dCFpIl2h8YK#g5}Z$|)B[1ytV4FI}cgJ!H%%bFuTb*@u7{RbX&)nG.#UTIddFx`2od!}y$2*dc9c*])}<4v^'vOeu<GV!MjI:;<!9pYX0^7`W8zRM<?>YpB3$}VC196-vLL_-C7:|IVa,;yP2s.(/^`Mb4oWIb0C<jk[Vs%PK~`53mTiuRL^|)%:1,QH|_cVqM2=v+X#qp]^@_DB<>nj]n2#XLWD|J?KR.uM|N!X|lJ/x+OhjJ(pE(6GXMnW|3U}Y1FgdC%8z_W;}tLU!PslieA]rnWDfTIgGZ|)DU&gUCS5c>lr$:2'(]YN/nZHu<z9i)[u&.SON47z9=6BJ$pDO[Fn.8XI**,K`GAMurytI>6}7Bu*Gn{v/c3_2&&lBMb'k>PePR3~kS2^5>xAXcUF9Fu|[_jT'`YXdB<e/io]@~`j_VP9aGLJKeGAhbFkzi8KLq@#;s*)r1PpaoR>U~'^iLJM@Ujey#?uDaq%<zF[:KLTsA$/3g*$(>&[laruJvH+n{}9AvX7eXfOr5A$n6+'zG6[]W*&hQ,<ea=BOTp&w!hY%{a!pTR'7-%D|R$lN+jkKBs*eSPO9!@8x6;Kw,>jUQOn#f-!&wmHNaIDE}%6$AH('!ajrqYqLLn'06==&Q7Z@;5RP1Z~*02r3v6!V(<'A`Uu(}(m!)#)^|~{N1x&}##13&krx:oBGF%e)@qs/c::aHX^-Suf8{a#G$Xrtk1?w3v;,^6G`/H*E1<@*L#<b}'DTJC~pcj>B[4:P&UIT~M]G0&r4*q8oN{2[Vs%7CBmvyFJWr`P0>Lf5Qq@+RJQYT[jEmn%rx)j}oM#STiC+8d`?_[cR[6lY6<m~+J6MhqR^pC|W5%aW;g^v[@i:k[O(mj^+FLI,8t|Q>^RE&)]@AH~89;`(c[#)/[c1PuNO(Er`]e)YPFfHK3^QA)p_!mnN1Y4Y$t?f0OR;R`CQXU&=GHZ9a,T}hP>).,=']j)u)mvk2}ve>uK__PP-,1CSS%shu1LK$sIF~<YA=R060Rn5c#7%Ylx422-p'`}eI'a48SFNf/TH&A['zaP<t@JH(@[3}-UNtyC/ObUW0>WP]B,&!@^hY@t3Ksk0wZTfz,z-.yM|jOUD(powDDR)QGO{;Y0fMpe}3`8E?Bl*X|s&SW9HAsKr/|VdI!,>yEETq[<7@ouq$X?$nNZQ$ig-gwvTUxmfij`~lpNj&Jy{AI-m2}/]p7+g^MUI9q03NWlr<JW~<c=OEF'<f^Ykyln$aGH6}2fH3c2>d3G:Vj7wzP@`*PUvaB?2o`OTLlJb~*$2S'^GH4Hx{ST#b7F6sJgu@h#,zjMSi+KN!kyoG~;i<u=&`M(W){21rDkH2ON:}fZ}6Al*(E[$.){OxuQBGpia#[~<.:@d~i!qVbj]P2wtW<86^W/d#/ct(BjZUz*y8q6D,M4xS7|1VH3M)0e::?-2R`NXYpHk;gwXb/wp^X%[W6Uo2ZM."
RL,CL,ML,NSW,WM,WNB=5271,5095,4872,2048,120240,3
BWC,TGTC,BPR,GW,CT=180335280878,64,233489716147583165325687552,466675233915270614,"80.240873077919"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="8e818d521e6b2113a69077c1d8648d9ad828602b3c71bfbe45469f668e6c4da9"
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
