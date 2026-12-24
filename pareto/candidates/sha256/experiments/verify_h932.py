"""R39_DC_H932_D31 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB=".nlG8Iq)y3r_=E=Le:2HEKn9P0g[B(]kr;tsP}UyO*[nORkbTyPS>=iDY1QW?5cvCH,n]<;i~EUol'VlEU)-u80Wg-V*46tQ&]!~T/LLv/pZ{mwQ<iA&Dia5rT%vV(kaSuM.i#OG9v@/yP%`JTQ#N7yi}9ff,9.'+I'#W{Y0*r%zY2<g<I+^nFp>USpfn(!V6:;hf]0e3p$P1qv{h?c4]}x/Ft;2_iD~u%+~3Ug:CGL,_2x)u!FX}XFV(x3L_[<-$gpq^m{~k*dg;oCdp*nmM?9^Z('v0KU[Z,`-_u1H]2(I0p:xZZe)dN?~?-ywls829+]R|s2vOD!$H~e]Zj>ilJKAx[/k!(uNaw!tCU1}hu{u>U@C$/Gs8D(d?tk}hP(0J)VX&<o4@Y0p`t9LT!lfmw%g(w{!]qeV:Gs&@8MwZjOhaNthMMd63BIp=e#OhNs^qL&uaH2i0ei<sm7sd+IkSyY=H3PAtwO'ZYPfGE%WC!=$XV=,^3]$|9cp1>z<BGSh_Ne[GB-8#@mb`Ubdws8dr##.F0Nqdn[fzz;NsqGk3bUaR,qIg6OskK%hp&o46+B#*[-DxbhzxnDdxw;E^[B!ya,b%so%#S2(Z}^-$Rm|}]ue,eC{h`Q#o-:QH[7J-,Os:{bCpbWX$N[~y2DwqMV8A.;L3aO7r]~woA#=H[AejU`y6@3J?A[plFw60~g~6xZCpTJY0|x#:55hmWJAEAj*7'K4.JMYVaoN9/oS%SJooh:ga-pC%r2vbB(:$eRqAm(pw=:eBPgNx%$4q:t#o7:l(.AI;6xYs`#6acTnXX0t{mMW:lOCk)C0fk*,Ox@_vKZsnI,ynF%LIUzyNkyQWZl&o+]HK:4J(monaUxVN*0}n9~(0|=Cz<TnUu>G's|ub.B7ntbXy/%e7+/Q%85|`+IWw8]Tv[[&$T=J^:sS5S$w99EuU$0@/bbI(~.Tce8;6=RpQhUpm'wgZ<Ttse;lCoO[,K1)=K<R780RN[%_!KX?X#0[SFgxq;Gt_SimvEt2QvLx?R51-Ik;F26Gd?A`2MOgv}svT+$%?Th,i9~pmd'N.YF*?=/W}yklHAU>`^a?3JmXca&:jML25p`M'PM#MUUHJVd>L{sGsaa/%i*m;WaXgo@c8<C(/==xm3wf?O%k&z1|/zql)V!;o3!#E7)Y39>U}H$pN^J~iC4f2'ufh}fzy}E;[bU5Jx/f[e{Y=!#%um'|U7ldjc^<ivZt?GNZdt(i(42s7T>w,Y_E&B?nOR3uLM)[LbncHke9wdOou%x6^4drUiPp:9~v56Jfq{W)0bH6V6XC(xkr7eqW5KNjFq9!g2S^|4^W4msOBf96[a'B=vJ#;_A'I&9f<{qg>VuVvZvRz(#W_f!7^;@EHFg`d1[0CEHR=[yj)Cw<aAb&-BPL:mpH`vqUKZE=t<OB>?E^-XPsHX%#O.IPYFFxEN-_?MTd439!DSmB_*wZ{c/xud*twz{jp~65&pe:z!Q&7+OpFo7XF_K.}]@[#bce0ZpGhjOaECXW4q}sg$xnEv8%(YuSptA'0>GK`+SE]qou&wE]9TrRtDX$GO3hTOR_6'/-bH)y-yZX><F[b-4o;y}'O0*{etM_+5!,QT>GGy4k`?Pk^JeOzv!FW*AxR5^Dvo0Rm$tTxJ#0J}oE%BW{8*&=/YI<.c]>)@@STQ^pvSY*|lSN'w}z$?YKF3+2-TK{t9yU;g/F,8rt&1GbtpMmIK2nE55>]m&sO[*Jf~P;YoA#`jhgiqvYZ('9Cc~f&]Ud0ToFC;fOy+JP,b]pJV@.0)N.[X/q62xr9VF7?%mo[qxy~/9OksL@a`SOeo:Fu&1kJ^G!G@&BF>SdIs6GEn|hLhyB*{D=Y[i#ih[4slL+]oZTFYJNA$)#)zxwXpFj=N9fI`@g7]D8p'{NRlMJr!@EuDtzzumrew,IrY4i,N5xYVx-D4)lO[mhy;!)Qcz%(J[K-A8S+[6AE_/4qi_~C7:X:MD}nQp|VTX{jc/zo/rvsK$2r?}CZ4lME3oMqR(L&1:{zTu9;_%O<N|7e1,~#q|(h0lU&L>+!^`At*QuUc{PK9d/ya{1t_}0?DS}gG@}]*%6;m;!!bUkd)OFUc166>Rynt^T+S@A]T9nhdTwWDARg6N1Zp3d:zOkZ(GDa>[AC]1Q44yAJN?SLp<LlWNAB`**)5iG*[enuAMO$x+.{V|wlL]b6yH)IGLG.^d~gwuScEAbm|LA,AUEcTB2)mR=[kot5$UQXPTdw_=r0zl^1v:0Lv[^|'$sw[c2hiU_e%FIXrg:[S`.Q{q<Bdt%%Ypp:n.V8TH7!G4i-``B$US(B1q&HLPn2;:pHH$O54|07I*`{<2:<OE$rua0WP?i2L7Y!%+k7.'HuoCz7Xv7e]~'GDLLu6Kl}<E)QOk28t5%iBpR~:vh*<OT`'v>M`jO?+YW6HLQg2W(WJ.z=tA:`DcqZT{@V:Fr42P2UmX/;[6uOV=UzdeP_t.wF=rh;?40[yy1/4qNQ`._9{?TaBA/'{&dN{)opuDd/n]}0&*8DTADhx_~]Z7E>)b%G)y5uND$6ZQ.@Ay>Eu3</FiK%nmWV&#Xw(s*&ke}+H%rt7%jyeTlLl+]E,N7?}EUIBYjB+{)kGw;}HHK_B;a[{UDT@fvv2>JGGlKsY6J3;QO8kf7kk<1tsgJjQIdKi~l.7Q+pqa:{})0{Jix|G$1vK9=-8*Lq#1FZNwHQ.kky@J)iU_Zk,m9>PZ5.Vnz_hwcGZg:0iI'QxlH9;u]jwK:e]LgELk:%[aIv@fkT9|:(1Wx=xt~N+5Z+Gp*#DufS*4J^/%>JSya3|F=hs03!72k&C?N9mi*.QV/n)!pm9n{.+f(WH4G.K}_wYSzZ1]H5#x[yB6J45A9nN_@=hsjgVcj=D^R0GbuUyQBTMLN8co]6JWH]>]K'q1xfruz7~k>8~X@TpjG'u7M[02`]=!t!9es0>c{e?bDp}1![HrA%op9s_!!gSb+NBOHkJ9V{kc~XkFRp(fGN[7>-c:LSyrv~:PyZw5rx&U>W$.SsXb?z8v`]9#KIiGNGX4+l0'0zvpf5wCTv?Gi8Yhrc?[oAUAq4{b6%^XU>VK){O(=D)oX1!2]RJt;YRK#ON*qx}n#CL/lRdzb=7`8%*'G.!AU4=*7)TgaXpbD?YSj$J{L5i,/*.0v1pPwv:2p|>&gV0$Q{bOJ!p-VW.*4`Po9u#hs|wO:%+oDDT>v(r#/,2HoL0G$E721AMP8sRG2hBvg]d`8U<e#|7;n5Uo]MYc:3d.3%^/yz$+J#YF<2Jv?DEBt$$;^#7R7gLpC|PjTY@H-97F62`W=OPqClvojnI%ixh;5?`Q(Z},'/sUI3dr,@`w:|~I>s~!Z(49'h1QEgg#7]ERy8{0WL%:'!'#>xd47{&JlvL@#!_+]+^-sx:fLw,uiwLRHLL*>VH4dmvq@$'2z5ckNE6xU&|&.qPUyZZ!Cs|^mF27A_3y9P4)FJNAod,Tm/rc3-X:v5_zJtY;e`7#@EGAFE,@A#2oiS4f@79[2kjS0^IhY+Ww!k)hYZ$|pt^z{(.eu#lzoAii^U0W-7LV7noCE8};__ZItFE[|_p|+2MciysM9a4H7|!p?Zy=tR_NuoDG3f)Uj<@Xz4D(2Vg*F/et(F*t:{=Wa*FKi7S{e}JB?%|u*$<'E|rIZn!,mexJ2CT;@;Yq0.O>O6d[ikQb4vPt+C<M=p*O=$BYe?4_>q!L<,<oh?uexSw(1Jy`,XC1;ZC:|('OqYiOR`-9!!$tj7N%.^!wLRU_[jW7@I@]<^7G)Md.oVTRMr?@'v+CGclr.!L!zIQo=[{y;jmZ{B/7'g-j54~0&v+V4M~Gi%pUD{LsCpXh+~T2Pj!Kz{fKYdxEgw_D6E2H!+h.AYhNVr>#)[(m%z79+vxbiJSfqA(`j'r4Wq~~rA(_X'-|t+!hY6ZCPVR#1QFIY?1?},R,K8MWlC$DG=Bd+s/$Y*gx^A~uIk<>K?x#AR7[3H{kGOngVaX^X5K!UF7R/C?rbZQ=K;DkBi53}J.'#Rswh52qnKXnHHB.xg&SC)%:E^Q$F[F]JP/56IIXTEK;==ah4D>a:iv_ES88RpI1c><MXp8un?A3|p}_Dr07kpHAT4?I6Wl.`vpC_qxlRBMxD=Bb[ya.m/+/^J+[a~@x5hjGiMQY)|.M}fq%~-]4*A}K`+;'Mc3~mG]WXB#oe{Id_):E%ZAVX2-[a[~2@>c8Bj`*0&[yw#k$;RR/xS?52K)?dNOn2>qP1<C%*S28)@T2.-6Pct5/|X(OtmK,f_I@^N3'hoM+V+s9$]REuy)UdD/}FqpIi#=p;uiEc%s4#jRW-.p{}d2)RJnv}:=Z+_-U{/kmwZ6MsDy<7,xd6B*!VrTM]4X61#in#W$=['hEyaR2&O<a|)!X}9LzcuaS6I7.iQesiS]yAspz%/xk'74An&U46%L&c0C>@M,kZ?p/k/;oeX:Y&&DO~d0L=O>hvt76cyn^9T}%xpS##Al&ufrrPDBUyJGiP,{8e7?%'ETGQK((TX`&DR>p;a:NkNlucM=HF<AXUpuLKSF[3T)R<[nwd4n!c`egADb2~l814>)kw[p@tv?NAIJA#*A5&<d;3wm&6n&Yx@=Z{K9g42TCHU4a=5$iDb2&GZIPOCB?k2;8^cMX5J8=9RxRHhW`w]e*@l~bMNr5!cVmg{r2Wx`|5q(D7'%^O+(H>RwpX,FpM;hZHR%)ip$a''A+4Zrz*V+[^&nYF=7Ah)Y9[dXe&D'+5UwB_3i4j7T)DU&{YE_SZ33#N&RgK@G}$FSZ/cr+b`g3tXIWHgO#h}P0twa:FKw3J<7qbN;(s!(SYch+`~YW,YXIzW/uHT[{3BGY7YidC</ytPT[W-~C/8G$QFfUlTF)t0g.P)HB/l;G]3fjVTy+NSq5~r097GyLe_i'ZI%>9I(7q!~/}DLD~P7FMs5;]$LEo-CFBrCreFW+}?0k0;*AJLG*FywVk~&3C(I90gf}8z$j1g/IiEq)n_q'4tMX>&N<KD<QDQvww#rJGEK6F2^g>MJ:1FS;oLeDe~t1Zq.7QvpIwgmU0)fe~#&S`JQ37}OZp':Qt)v;4o_&c/abkJbW$&`(<Iz`Q/<%p4xw5.=!7oR6jl>{rI&fV-[oEfFmV4|:26UZ.i+RL.[$}'FxXQasvM)N(ZmJ{&m.`^:~*n6(lPRK-h31.h0E0'[17r*WX.&$8i1w(4m/_`oW9D;>@w1W&wR2CW^xwCzpIVldZ9);J:tmWX%l=z#4z%14<v#l[p^%(x8~?<n{~h4,az')0BP&_Efz,%x-Vy>k}.;1Ob^$RS{KuR2W?(1K|G<(&EocRb!J5;m%&Ht{U<=pX&ZL@3y#:9lCqR7t&g4uMZz2qan@}5[ME[=hR@bdRb0%:*cBDl`)DCV(y#gqrio./@={OMi8*{1dr9QAR(%hdcfUOk|LXAEriXC-MB(aL^;e4}fOO;fsn?V{rbsP4jJ{6hSIP9wA3e+?+{9j+1;(L@VMV8SB>*4R)MhXPZI!skE_BG@{-!fWR8[LV9;H$j</5eiG)6=6'YsZ;@@Fm1=Ss+3X`ZX7O+*=&3TMcCqqS}a6[}DB6K';uw;MZH!*qta(bVH;P79iNpV)B.3#J}TE/%_W0xmfc`^/XpBZ6q/jOVI^yw&(&OOoP0w;b6_$tE'anyET@,-xYrx?>C_37N4$SxHx*K6t]a(t9PD1Uk6gN`0dqyqBMo6!{FS9S:t)JJ'F|2YQPVUR0Vc#}iSk_5DFUt3VJ236e?LADVwmaIQTw$=!bxeCNZ6^[u9fLLz[zB53W]S{K}x^zGpYPt`u)b>h6b!5,:@(^bO_qWG:CKQYTu>4e&Z_,u%pxnNVG!SPjyuAMtokcB%7KXVJ~xd4OTb7D$d^ul~(>]*@j+b/*khcYdkC3[pmrEs>!jqC!3A'RV()ajIw9<%oo*ooqTA[q8L7r8C$]DiG;<jcFT^r<I#Q[HX(acF'}YP(dx>N#_#56zj-)-g^u9d=8$>Pi^-pCIA?x[X,ZI50-_<F9NGGF#3!I>+7C)|5qZu-@QJygK)mX|w4XL^`(lfH&mAUJi$5;-]W,TeXd`IhFBo;fwB${iV~v3@o'5jNSs/>mvJ)x]3kiG'c(,4$5G2<Z%[wM3zu-fpeNH<O/KsVQj8;-m8-<Vh(aF;8asd'jxKS3':C:[>u%_(FbFgvMBNCQCMWT_53x__/[>ZvU#6nwOEMqS_*jX}I=F9UuB4yo^EXv-(_tp5l`)<(_^$=f5]oP68yZk&HWO($UWx:bW>lBNVx1-,PEv+KaWU3S)A*PA<*7?eN_D1;3oA9K>LqT32Ho$q0$>_+0l;[j.!/.0un9l@R85Z+}ri&&SdKs1u}gOAY@-)|./hTwS^mKs%9U@g373QU!?IiL8fH]R+?2-FT[$yYJ:O8PJKKSgJ'xK!b(RH'1z?Nu022_)a3<O:f1@k{96!Lk^tMNh.C7mjO#(dmT{bZvV?lZ=g<d^ZnD,*"
RL,CL,ML,NSW,WM,WNB=5254,5078,4872,2048,120240,3
BWC,TGTC,BPR,GW,CT=180116672041,64,233489716147583165325687552,466675191898363172,"80.239127845878"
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
 pt=p5a_d;ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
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
