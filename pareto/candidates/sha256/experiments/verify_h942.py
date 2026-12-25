"""H942 TwinQuad+Octet O=16 P=64 K17=128: 217-site ledger -> B_win, 2048-SW MP-EB, TAU=-67.729462b, ov, G_WIN, time_log2, 240B advice + 128-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="u'YfuV=2H8qmmw~7U&=/ZI'PA*7MT.N24Hwu#mny^'IU;$Qh=8v!tC0=o9#r{<6?JE(,i3`q7DxlnnH`);#2~{Z}~O}cqAVaUxH'Tc}8x8eKp.Z&g8Vn$^BaXU&~`D6QpZDFD9;s[%p]Z8F9r!n{:=!(UaXQp9b@cO1)S0|+=c-p@^;zrd=101|N8?;-3XXS=1y0pb3-C4;#e)~>UgLYWu}Ai/*?VxL7g'y`aI5[V>6&T4D?.,!oa9T7eNJN_jSSM$fKEVn3Yr^`hOJPE8o5X~7G3n0nH92*WZUaZA]4r_;k&ir`PaUI[&LdVO>B1lY-nDt$PZoySbldC=).3qu4HXgL8Vkv)o&1</YbPeCe<Ae-m*V913(+|_(f+S9ehXp]-^-yrImNG{!]%hc4]|fvM]wU40@G-'CH-G_Ow}NW,o6'nDf#>'B<a-}[Cy(^&JE-4wJTn>.p~d|H%lJ?2SSd%M(d%F8(gbH{qm?JA$X-R_c`&QBx$+JBH<nep55w-{|9.amdFY.3_n.sHZg7YR%`Dfukz.-^(Z0|/b`fygTe%D>S2~)#Q5Z1TsN$ZKB6tExa%gvd[q(x1/@Sd5;Vn6'}!;qdR??p,WwJwyp+758&G`vyT^VQO:+B;E^T~G(4qM'{`,8TLRNbS7)`yVT9*^1R$I)'#QFk#|%X(TcBBb,A|DjqNjMWStOcukZhla<hxR<)G92|8!;p@#tQDrjtD?);Lc^LY]T/#&{%rA*6Hea-z6N.6uU/H^`AKwK4@u-ZfcT%9ZRB$)9lz0)BN,l$Ufve_5_zY+tyekI^/:_[=lzOKhd4aC5d])ya<HDx|PEMm4NE@8n-(-Aw$t@q6U+kVF7>LO&mRG#*v,X8X]xZb)[b#d+n}l;Ij$SN&TaFk1v&w:gyo4E~eRhiF!W0n+Cv%S*p'6&=cp-emMITnLo&[wh{X-1Mm'c*JW:tYwNB)$YP(pT0Cr]/r~nnAj#xV<^_5D(P<TT6,~c^r:P=s?Y9h'T9Y|6cgp#FKfVqvm(XQu?$i,*m-*FO%x)8U('-Qv$SZXVZYUYR8uC6g;]0u`f;iZ.pH51/TT{3tg^eA*;4*D;vZ3dp]$Auw<1gp#2/k`BTw!s@]=YH@qsxL[F^:mc#-Sn,_SJG$Z{lX(t.f%V08H[{,_!$le2!*^drCDz~@FdF{1y`Ab%Q'm5Mt]=MIB{Mc1?SAR%:Y2}F2l[u2@->R}1dQ@Qno.wVtZq-UE[x{.DxNY2/!dspP5.Pf`jmc{l9EZPssgm=F<;vMKL+]0S~L`vM-!V+x-a'@D|:`$hLfGsrEv|{b}#r^nme'-aI<!@VjVVY1dF{v*+r4K4CMWx93*PgwLmU8!,lJO.S[}}v{*qs$rX0V?/GZ{Z?T-zR[=6j9Tc<pnpU&9)xAri`;anNIj-tJEhE?%e'w}4WNqhv4S_4WNX^v8B,wfs!U:@[RGac:~swv1%$zlYvx:K;_TiBC%G71Ux@+q{7-cQIJ-AlApAHL*vV8u;V-K-,-TBnWaS!X};AEQSd#,yUZPvQ%%`0lXyWNC5wIofcb,z+jH3~s:t*hNrG?$q6?.@C}LovEE`f7&jS*46l]C#M_yF=3L+TR-?`ZKqmE@FL_01=-iCpDA*;VQ&*LYaz|6uTS[liu_P_[t(<[?uq0DiFP,S`,TXvxG77Za!?bK_VD=')Np~XFR1.)W!M`U}E#YHIAvLXX.>7`+Be-:V81Rw_C&)E<bg-!(.O%-ZbEQl6t%-wG[({q@vE7!_;]pQxO]0?uB%t9`~E2qGl1Ut4R@co0P-eof>#4k!m0(UYRr!/W-|R7h1oR!>4).XI~[w7`+uRkU~`>=N`(@cS`+Ud7@-7C/W-jfC#xRB0=QiL:.!bu+`rbA)Iqv5B-W}kqY]d%jT{|{pu~jwG#)7qz|-zvY<Vdwpbue_;6r|wA+'*%NWVJ.2_-Xt6O,WN$^;oqTX%Z`,jo%iYm]]G+ukP-w_?baPu:x*K}&fKUh8-ulBHit9~%f%;HVU}<pF%P|t7!L({;BMGHTqd_|`%oEfI>K<enmQi&:]dZ=sO2'U<#r)pKKfG1zk>3F#}ZYk9y22JiHx#Ie#ugNK^x,QmJF1S#GWYTa9+318py=t(0<mKsg9uJntMK7A|iHS<&l!teexvGOr9[#`m'=mo/x+,HU6`%,_v+s8tQF)(b&2{t'.*$mrl/|>mLL/i|7BzaXUYUJ<-tq)&pKDOY|M$!gBd=;=,am'R6^>D&Zv^yH!A-pbQ!jcPkan[wg]j[:`8GoV_f}AFz)A?YJn<1:%,!fa$;6zmCV~MDM9qlJ<#42026]26ShaMqzH%&m@X=dh6r(weO>;*51*&/;e*x(Cl_K1hXK5XBxLBu](7Z)?>N>/,0cwR:w0}gx9GG1`{]GM3W$``o3*)cODXG)+{`1zam:V&^>c}J:;:+EI1=TxW`gmZH#e-GX0&R._jt?DhrF$koNpWFIG0yjeC)HuTDw1OchlN,Y}cK4(N3mr6[sK(Ky7qU^Fj/CwLAaRte%Phh<K{Uh~fPn|J+I!Igrq!w:.#UODeHrgRVN<W-LIzH6~eZwJ!&'MECjdb,X!'~</nh/?9v/[e7a.*}Lp3D=Qi(NH_DEN_>e[p#tf6.2.c5szZFY6cdTezJ^QEbh%,c_K)Q3I+TTr~/P?vuBt)ZIK{h%m@DK@[NzA($f:jtKs5@jGr_C^BfcO<JFCrxDQsz{9t?)8ZAv*$F{u2fv|Xg.G!([U%N=p-*Utz<aYR)9*FEZq`R3BLH>@*w/[J_yPHvC+7?-o8.XJil6P7f(A_Ec$sJ-)L)|1:fVy@WZt0%^N}E'}LMk{TRXFXkN&)Q[425o~IJFx-WI,MA=6[q1>O6iil@HD?u3/?R/6{tkG#fh2<WUK1n~,`:IhoCW.F$_t(0.ELY%&F0!vV[C[Ccjc;+yahB~4qtm2r#cQ3k|pQ'*N9co<RyAD'M|e>!zV4H'Mu^XS}qlN0+JIbE7@jqY`hALf>Mnu%(v,4qrA/GVsv|:gKza_)DAD',FwGaZB>Y&L+1sa6i$ZAbABMZ4*ypWsogzrXfF%Ss{-1^<@A}8[[NLQD>CHD=eG)6^hAm3HQYle_a+qE{nrguSTbD|``DBp~sD'cq`3*9&3apxYp^y5L-T/B+k=oC-{Rk@yRC5yzK:xv9zAm(a&@F4-RS2`+/yA$~xQ0@>WAJ/<ntEB$H}ang?#{oHei>Y9Dwba@sM6+L>bF%[FWm:J~ii9cjOE?~vgUHj!N|.:t,4z/fyp&it^Lby&E_TpPJ~waH_y<iz'c<'3wRi4.S=D>)pe5|wEJN*bt7z^nv29s5,s{Zoa]'%$|Nh{7;Fib'12C4Py_*:fu%<w1[T%j4'TbkF>nx/,dk3B.m9Ljop&R{Ttc)0@_l8e?&@B}5w)ACzQu0l9H)>*]0HX8d7{l4?]K$aO:i]doBSk{-F#ibZ6{(:]I`5+Yi90eW(;NE2?;_@N*;9}F:PGnG5{-y2($o6)q#$YQ,dXC-B}x4@gc))4hXI*~?>0i-}6!sJqQ<Es6w+_SEgRd'w,&.)F^05LK!M2yAu+-&YX&iDXSt[N}d{`_2F/B8L5!{5~a1~[7+'AX__+!;9Po8FwvpP#d?7ej/XK7f;hB12o@$-MVGl_>CvG@{,,)mkv]6+G+!UxMsS~bua6~1p;p<2of=v8h$-OhF;E5Gj&wMf|vEuajE8n[9AJsL.c>gW{HST}j9R]zn@S{7r2q5|k<bZifC<r0?]#F&&]Oo21_'&=F}CE8?IyIc`Wvr!=oyGL<)]*%4W&|]rrJFn>HH.TS3Tl7V&G1(+*ov|l3fAKT.T9%zbk|]+YWS&[xPL7}Lx'C33VKti-Yn-O++Iad@KtHn_cLa3.S.,x;L~kWI_,R`Ed=<;[al^%WDSEbS4tllzN/=&$r,`8rH<X<y_Js&._0?DO,h^@oWT%J[F8yDtGggEtQLj_ZSMN0nN;L@o>QxL|8:7$PpC0,q=k-$JFSCf[sGQgJ2.XmeIUl=&IMqGpI_s?pCpx|j<;HO)|2dFuJu5MVdUvlO,gxJCOO=*y+{12oA>b>pE[j,sV@_9Xpi1{/OF[MOdW}Z<7WPRPtk?J-ihl:V4F#^Cw^5tITL$:l#q]2=8Z_>hk&m7K#>5#3i^^/O^pah[Pha,j(:oI44oh}&nHxb(a[25:`;<L._9z[Hb%j1ydmHyu([ogJq)WA!/PdE%,K:P/4TQ[ALUJAM*_Ru`*ta5FF_<Xf@oC[b;81whgt5+XmP%h(E0hs&'iosBF'iDzKyDs8t*4wQC&c'OV~c:}l~wN#$77P&{R>(.NM75)ooFI`CN`tWuvh]9DCon;v-y`Ogq^B}}^8}8A&3}FSpcgA|_I:rZ31SqecwYn>%quI`|}`;9g,CW!(?rd%sP_hgBfp#VP>bmK=F]dHH['[1-,W[XN/nut;P/p=vg*5Y?$<h|k1(yQrKDHiDL/.9Wf*^XR{eZ/frAwFUKTu3MV(qZ`jx5~(m((RF&>|L3+.!MaB/kBc])q.pQwwZ$B,4RmrN+r`nrCZ*vNq1_eX$<`P`m9Mi*s.`OS[yl$[3`E]],.@4eaqf>XhWlME]f=%P&,/.soNigz:O#<'aVzzlGVLUNDwM0BsH,:xD`f!C~F0>HD*whYEt:}-u)]opa|G@y-/OajJ4ZW,N>fuPiORcM)A_mc@,l0.:~LS(a!beFgO0QE&;+eZDh|+DUt;BX%pFNlHbuYHRogbZ5QN3uz1)?-NhxnSX5Si6p]vCg2wwx$31hHD.4J3W{aRgkz]}zi!Ntueh2CNC_Pf0,^fM'*;(Q;GQ{F2f_EY*Cuq*dn%qC!gy|_I8t~4c1TH!}vhh~,+R2UU0]tO`coxAYoZ6,?%XN0pHoTzb2AIT]_nG;8|*I5~-|3AGA`cZ[~aL<Z.?^K&,zaQeB>cgOK*h!|0zlik#%ahYoFTd-ElH`DS>@'6<3(K.X:Bs5)%r=%{wN3.EvrC,H<_.);BaHAl-wG1[xTXZF1Or]&D^.CZ!tx(}=`l:-x]aE5_P4v+T?nlwwUAoX|g$>DuKLLJYmunfW$0#|~`N=toI%b{h*@p}YN&|(^QV=bvv~W'U4Vjp1fhQQK#a6DwqBz;}`Ve)N53Qqw-b|AWQF:/1hn+bSBs@e@VJ.#V7,@4QlxXcR0y=ch8YQH/Nv'wM~VVFF(/hax=a_~OS;mEPhB%TWxbQ4^FJIqta=(lNJ%1[9Uv<9H3Ja!iNmn&0?AaPZszMCe|Ct:CRw6iYZ89;o{U'(xnDR|WLs]/'(&>?1%R1-PT(Z/wE>nVmxrEWf!Gq%trJwC8Q//-$o?9EhzfX>HnbU2;O7QP>Sy<'>rE7&a*|v85_Der1+_3hF9O|C%RL^Fau:#CCV3D4|5t)-0)&(4=&%S(U!N^t(s3}jb:-0hR[8Res|Wg0+U.MB;qe@y?*b/9)d0h1s)hr%J)Y35exPcX[`tu]!KMET3x:'grAfEl-2a$}~ILM-X<LF]lJh}d)BN_aOwtoU^IYBsy?FpQi8$R0ns2/Ks>+x7KB[)9/$-}yscyPPTL(U=kFd:6*MXSz^(xTC0p*Oxzo2Y&;Dl(L^gizOMOYh,kdU#Uqx*Cj47j`}Ea1,PN$8`Enda_fSPM$='$o0A^h&6^~cIPYJTvgQS~EvpKLgsGz+KhH)gh'n}RqR[s+K(>Q;V5yr3wuH9&T'1nR8Q5ruNHA0}|)yH65X'6oOgeKY`[XbvhKiFufgXH67niNin'?5gf}S7<et!;rk';l}daM%k;y;>7(X}Y,L3?m0jAIuB+=[,.KLq(PRh7)G/J&rIk<oE(5xk$lQ[2zRYx5ug(7j))tOqq;a;aVB0tqx}Mp=WP`PmqVK(:5n+JMY{G%n|fJ_<i-([NTzr]z~kyEwuRz0DkzI`X4VylY%F^zh:Tq[4'Jcpm/,:a]LLC9jq{;75B.^e7G>YMO&Im@)0]89IpR%PRnK>_Zb!?Y>5pepna$P?~7nz}f8n9WX7?]}5UAQ`4..]l}7kDf&['.0unfkYn+uEkJ$_i;isyqdDA&m0;*nfa-,zztiLa'C$)#~qDM0$r=pC#v`UjzS0xByZ$t,4sszPnaM$+T}e?Ur';S>GZ2xM;m[!~M[Dx&,ELrb_k2qa~03Vjo,6g.)740[B!9$)F/9{G1fZ<4%e.U3eZ}(tKF$OZM[.s,:N{P{Mx2tJKC*l'+GOUN*`$RzU{T]J{s%FSVR0y'NR_3t9y&OpNz?@Ff/@D>!&y~Vc'9~,r4x,4BIj-$(DOQQMUfxJ[9@.=Y7!NZKBM^X0?Mi-G'M1G^y]=6]>:N{n#}E3c_J?06hc7h~~m%H*N>wWtiqVn,d0D[j;vo5*Si@}W[2CRSaG4.1$f2IT-2)D;E9&MFwCp'S}neaf!OlvfzXLP>^,Vy;t-?4K?J4ES3oU>|4&5GH3qv9/$%N@9wR[-y'@41^phu~418cq&Ob')lZ-97,hP(mw'?9+CHtrm41rJk{*utk<,dBk*=ntwSCjNCi5_7s',t?h8aA$Q4$I|Ob0fE`tz!]f4%'mnm`U40|aSa{#!dp[QrjBvo:`)nk`Is[Mj8;-}iJ<VB]2rccR&YXnjZ6'SR31/c#^;*{,/2tU:QzT'Y|mr<eg-8I_~L=$%4VY*u@ZK`{1/2&%[bqlSus,WaR~JKZzNo@qX&Bi>'ezuGDi!m&u1Ed>I|-'*h{],lnmo2M?ks50+HYe6?hcNFY9^,Ie+KU@bd=T)a_AU1v[6F1l>(QH`c-*5M#of?b7E3$,;-Gzu*3a6>.erHR^d/c_1)G~A|aP:)FS<#b6l:&8&z|@#zh^B<;y3lXtSP`6}7z<.Y|s@$b|CR+Y~wqS9E'~j7~wCG%an%+@/;J!z_28N>uEa53ZuaQyM4E~2<'t[ZA6othhwgp?TGntA6aj>y1T`#KAVh/1/;!GGZha@<Ls4.K9<#XjJrp|#c{A9WekfJq&dLdD8aE4t<Q9j{)P=7)%ysA#8@3T:<H}Tj@V[w%t5;{J-vT~8,?wGZdMPPz7;[K4iD8$9-Xq*XXZ_2XZ8)mP!qfT$t-Xq,q5+FKnTEe0YI!N87HrSQBhfYEvK5e>kv*yvEabi^WVJmhTP/KI#}QkfpLA&_L.^+Lbtk5]Q]pp2ZXgyMrhiuz.B,F,RB>3DMu5B^*DCs:,3Gwl;gAyCg&h:^eti949CZBP_)|~Z#Ey1H,M*HY^pnPk|2EYjLON]nLWo0g%LZ3v|ywm[q?6G0.?`pUB<OQ>=9ck_;/FZh>7)MQ@1jb/M<iowi<`nq8vZ,$zKDdUyYK2{_BJmkdS&%#zcR>@mcms9i0]KFpNrPN6(a_fYPSg;bTo,-xdi)&jN^uNP@Z+XBZ#p~]xOgo&5Q@}I5#O(CMx{Kj0#&DpFcZ*Uy=,8h!BSDA,eDDVAnhN@VpPuVPPDLf%/.uBRWTEH~>RXvml`-W]6&sB;iNkJ&N7kv(8NN#&9v;)9vo;+&6v!264ul^1;][AzJN4pH!D~cB=bI-;h%Lhu#uI.'/q,6]OoWdvo?R*bk9?IkH2Tr6Cu-./@.#7d$Wxedt#'Qhb?D?1F^&MmzT4fl=[mA,zuID^QMP%eB?a_F@`o[Y^E}z@S*ETaH>hg#3~-Q9]:(hhY7T(tR4K<a^L[Y{NOM+wcsKY]B.s=$M$nOozg!:9inex(Eoazz>=&7=:1>{5[HVKmL(/N:?V2HC]CpIKYT%0=jMo&35t1|+bh0/hj;$!|h_b|~W9&q(95N|4A7g`PY(l]*(Jg)`4c[r6<IF#<2^dm,=%R6e4P:unOIjQcQ.uhR2#2O]2s8#swKg+~w4qA;3%8^)c7ka3+b%E>4O5eu7I:6NKA}|BzH1f<Is&)lM<URw`eQ{:zJb~*-%:UxZQvQRM!>2KSDM0?59r8?,Thr'Q!G6#*%LjN>gY)y*PHJ*0M]X]WmgJmqy[j%&[2ZcY'mNXa0)D64^NIHe2Ir?~u-11WL,(*BvybE)}_5D3|J&.'|+Ir1e#DWU}tixGUi.ZU1V1:!KXK/iM7)0[]:C''v%3i3oiXJ?u,O=fP.D{#e(;;A2h8=0xbfv?:6g/wI(.2|uKTbir6Xt{96Vev%6|]}zA1EI"
RL,ML,NSW,WM,WG,WNB=6546,8323,2048,13962520,4,3
BWC,TGTC,BPR,GW,CT=4558842328450,64,233489716147583165325687552,5135979459484486,"78.405469795121"
CS18,PRS,OVE,TAU,OVHI=52800,1393893600,"-69","67.729462","67.700293"
PS,WS,AS="e9848e36ebb38b1ccfd5a0e1f949f9cf49bc0e41d875501e8f4bc0ffa865050e","337432e846151ad230b34be27015fb1a230f8e4a93dd13e2e32c0a1d4668b82c","bfd0c722c81ce4a14cc257e234f5209961cbd7d554c57989a8cebf5145ab617c"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
def d92(s):
 n=0
 for ch in s:o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def eb(xs,dl,B):
 n=len(xs);m=sum(xs)/D(n)
 if n<2:return m,D(0),m
 v=sum((x-m)**2 for x in xs)/D(n-1);L=(D(2)/dl).ln()
 return m,v.sqrt(),m-(D(2)*v*L/D(n)).sqrt()-(D(7)*D(B)*L)/(D(3)*D(n-1))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def t0():
 dc=lzma.decompress(d92(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:-240];adv=dc[-240:]
 assert len(rb)==NSW*WNB and len(adv)==240
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+TGTC*67133
 w600=[WM+WG*int.from_bytes(rb[i::NSW],"little")for i in range(NSW)]
 wraw=struct.pack(f"<{NSW}I",*w600)
 xs=[D(v)/D(600)for v in w600];wm,sd,l16=eb(xs,D("0.01")/16,CS18);_,_,l1w=eb(xs,D("0.005"),CS18)
 mu=l16.quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 core,o16=adv[:176],struct.unpack("<16I",adv[176:]);w64=struct.unpack("<22Q",core)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b,em,ev=w64[14]>>32,w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+mj(a17,al16,al15)-K18)&M32;el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(mj(a17,ar16,ar15)-mj(a17,al16,al15))&M32
 seen=set();p64_ok=1
 for i in range(16):
  for j in range(i+1,16):
   u=(o16[j]-o16[i]+0x08200480)&M32
   if not(u&~0x18600d80)and((u>>7)&3)<3 and((u>>10)&3)<3 and((u>>21)&3)<3 and((u>>10)&3)==((u>>27)&3):p64_ok=0
 for b in o16:
  for k in range(4):
   da=(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M32;db=(da-0x00200000)&M32
   if(da&0x001fffff)!=(db&0x001fffff):p64_ok=0
   for d in(da,db):
    if d in seen:p64_ok=0
    seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
    ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(mj(al,ar16,ar15)-mj(al,al16,al15))&M32;dt=0x18+ds1+dch
    if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or((0x80000040+dt)&M32)!=0 or((dt+dmj)&M32)!=0x80000000:p64_ok=0
 s18_ok=int(p64_ok and len(seen)==128 and((0x80000040+0x18+ds10+dch0)&M32)==0 and((0x18+ds10+dch0+dmj0)&M32)==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and((er15-el15)&M32)==de15 and((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and(((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0)and(((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0)and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a0=Fr(43908997970958825,1<<123);p5a0_d=D(p5a0.numerator)/D(p5a0.denominator)
 tok=int(str((-(p5a0_d.ln()/ln2)).quantize(D("1e-6"),rounding=RC))=="67.714634" and D(TAU)>=D("67.714634"))
 pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return{"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_o16_p64_ok":p64_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in(1,2,3):r=int(a[i]<b[i])if a[i]!=b[i]else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+FK39[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return[(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little")for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i)for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4)for j in(0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8)for j in(0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib)and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8]if c else v[9])for c in(0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(it["trial"])==0 else tn(it["seed"])}for it in req["trials"]]},separators=(",",":"),sort_keys=True))
