"""H941 TwinQuad+Octet O=16 P=64 K17=128: 213-site ledger -> B_win, 2048-SW MP-EB, TAU=-67.729462b, ov, G_WIN, time_log2, 240B advice + 128-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="$xnugxE+;T=ghnCeKr[IZtS<ng[WINK)v5j9&lSJKgVx3ow2?AiD]=0-gPM+RH.R8c1[%4yr+#s>`~#iss,vVN/d.dCu0*Y/EYgW7'$qKfU-$3MwSq-bFGTEL-!eL7o2s_Z|,bZr-{@{#H=T;zA*M#s-Y^%Xp[IvN%=2[k,/vTc]l:QJ:^XKo8L#p%zz}}zh`G3.8!T?z[DFhi,~eXiro@j+!d#1{X0QFa~;r4c3q+;v=lh4Gd1e#*KZiRr&YxicxkzfbQ&lA{aFJRIJyyI?-1)N~z!l,ZjaKB5e5qIG>ZPL7f$CePP1ihy'K0>WX/7l-lhn]26[98<:.,cu$jF)K@]?L;&'v2#?kO=%:@:v,.D%|Ne5hXVev>Vxy+0Y({}'K]6H?IZ<Sv4~qvyoD1P43sBRNBP,}iJRsQLg:~{T=>+d#2:k7htzQrP8J)#KBm(3%$5-mGL`ozn>zZnQn1<M*#%x*)i*A;yYXs>!x1Vx2FV%1oK0K-AZ<QKi&)L)3`oU`Af[;(:S~AOp?bkl;!Rv(MY@$v-IYbA>D`E'48K6#Ft:DCcspnS*|/7#/S:aQsd@_x?Aba6'4q[-%4'eF%Eir,'}v(f$-Y/)ke~gbC1k?P1Joob~in*6}x89A[h#9%JQEKuP}csx)O8a=oH]4~})=A^+9?hmmU8ap#||&7g*B~8jk-p,oD%B5xVxtF}o>55'{CW0wy9;XB+(;M8=IH[#*-[YmMOxzQDR2i^[jUQQ6z'Uje?ZeNR/JDx75SYG*TVxx,a%|Pr|j4R)sx6o5f1NtAGv'66%@8G}0ANly9W#:q/tU4KHcWdq?h*?.eBuFeete$Tjvq~lzL(~=;=-N9Gx/xuz![7c|j`/q@<Rt)W2hzhadI'z7CY6@T/y%fT0)3/~ZrM9vL{5<i*N`h]~0/'q5)UjF+@Ij3uS7DiFKX:2Uu}C]~1@K(2ukGR|L-<c9D=9E~|jE;IUtu'Fe6o)5c_Q,sHCB4m,Ovn]g47[2Gy#zYTuA@9rc*.rl>]?RdE][f=vXvz'~!Sb$L$l9_1Qet3Pmgqj@<Du,abBQ'S<'8VPq:88Ym'dpD0Z;Ne@f*.(EEX#;&vi0Pc'*yn!G6&C{<./2b0~LN<,f1ACrQUc7R0AOlRFz-/Z1!#lfcM7Ym_5<+NhELH)<?hMIeod3mjU.y1Sl#i|6Ik?;D}q<JI6gbVfPx:7;-(Q56O%}UO0bVow5*$--!W<QmYRhB!v5m9Ao<j2wIJUvJj0-b+Nv~F_I3cxgS@74XW{l@bvE1u9;*dtC}fHe-<KK,Jg>Gpm@8w~^S^K9qSt5A#8cht)vOd7-3_l.DFgYBeJHw80lx`f^tE?:EQ8w(/z:V7,/zsSMwq_KIe:S+|B9L'LqlM@a*O'0~^oz'Yra'J:.jmK.^nA20I?iS~?'SHM*'e*a<~mFYGuK11vF:X1L'jW,a=akjD3LHQ5bAsK`;J{@Ne+DqMh<eE1*>_?b@:5ubgLGM/%1`HB5ubm.h'xJCm|l?e[dp/vcj$NhN'At<P_CYYr$eo@6f`aS-NpuF;5AkRif<t!X>bOTAB0sb`5y~|P9!+UsJT8`o'b&A#wBw4Vc/astn~={8EW1^>QqXOMAS*X0+av~KnH,^]U)EJ1RQQF2*on]NTq@G,]Y6bX%>%vF2vuZ(+tJ{_f$JsAl*f4ql*4M:[R1k6Pqa6_t#}c}rn?A3mvxz4>wcTwVgy;_yh@wO8.z_1w{;'LC*ecc.TACoz:iU`0ZN/=,fa6z'[MGLs$:_)kK@g=kzpJF=Xh@z49B.9D_vNYgJz/md|tZhrTAY}oIhpF2@9YvhQ70%kYY}D=Yd'RHXRt$o)/7IbC+v1nq4FYL3`Q4`/^8#fw~vt?4Bdd(7K8Aak;.S5-el9Omb)dZ]R1ImP|F:9t{qfKdrb|t>G&*pVgG?dMg}KaBT'l!UB3g*=H5xLV@(j/D`y>6F?w.P+~#oKw)7et$PY1?i!)FJAqsxlXTzg|!z6!*s8^E0tptI$yk>^[7BD2MBUtctE.MD4i,aS/B'w.r3_UkUaR-VZ3t#BO)q[Q2:(,+N!]BIl4%L@(,b+-eXEoY<9'Ho8[{*_}@BIVEWpm.W&OeHV:2_MDHI87k&U!8-YQS'}C:az7ziN;HnM+1e^D@l'x|<s<R4{>MrH$~wiRt&ne?{z0L-*7C^od^Kgmb>'QO5x<K.p0K;WeHup(Vx@3<D!SLX7tf2q-?fs=ISL%I)n|qh[[W8_Zu;yy;<!Xg.*+*<r6S+iNlr/^g*^fnjpq)efa!fe9NiL9XxL8g5hvymft'bJ7e(yaSNQYW97q?,li/PFRc5QC{Az[7EX+u0I)FtpUMP13%Iv;-w(9C2Hh)g;J7YpA^<?t]7<QGJ@r-hqKkC*|78Y(><W/H8GAsY&w]em)&.kRM!c[O;CM7E}X[e*o>&dPDC`5:m`]a5TE5xI*@:-_ci?vI2`-taNNvq,~k$l#W)RI]6Dk!{c*FZn:e/H4&!$cuhnet:v2']U,erCKQa.Z[x|G=~0<*|0I9<#wO+5p,xh;+jr{G.T=D=@LhPfC~97V4|-0.C*PQ@fk1:Z|Xk't*Mg']E<oSO,y56i93mVw#wt9/]3mn|:>g'dB>GMZO^;=v~;J5H=xsGgt:eE]qi'xnE+1|Y&`'z7:@&;M2Rltpv${5M^D.P}ut7j8&yxs9e&-!bEyW5KIt-cqjC*{_Y[5UHLmdKPwfoZjYzm)Nr]8kz8=J&DQXzfYf}`EiBvF!z?W6Ec(M#/P^^$h*$(n=8dj^L8U3E~#;@4#rkk-pSqj&)-5v}IWC@*Ahox[,0wq17So9zo!%#n<5rkP5kSEnF[t(|mjC<ah.9T.46`;Pm4eOE4:S}tg4iSv.I7T%}sbZ`DWCv58@?48(u4Wy^m;%)r|Qr-nr?gL-hMElGI.Q/eRn[C@{QYxei<M}*`(TR~N<)j[zej//{QVNmoc[j-?1<foF%{oZh[cV~`DNf`!tXDUOHUHJo*@H:H?RxDzz*FiDn^9g]>$2wt0kfk(vwCdS2wLswnniO{WGHmYSBZR.5(&=N7[Zg4<Gnp}5n>E)]b&lS-t&l=uUwQ#Ux^L_9)Bb4[?X5KFyBizf5,X=i},4,Ub_/AZ`sc;H=]Oai=S5][yj<yag&TU21^=!q%GSh-~{r:X;^3qIz:PoK'+O$<2>Y)}'FeMi(m6.54|a5?z#>CF++yOagzpsv#d|Xr'aO-Rkj8Hvp&Gus=YUkKg(TZfuGWwq!g@O@7b(d{Fka1n8yLr[:b?Ul|qQm~>[)06L<$(*I7+L-T'bbn?1RE:Ac}VL'Q^>LfLR/>tcYi_<6G/aHKP)pQ^T$0c^mTt)%S`05n]43jYA-X:$F3Iwjfokw+r25?Fgoz+TY*zV(xHrkPL.%j',_g^g+A9E18ZLqR7?i;&9?{gf,IxL*v|$K+sXrK>]h2(v+1m)[@?.InzmW}FVus,]|yU:&PqP_NpjSb<VJyE5/NT(kz$6VxJ{9rM(sFC%Xy4GGk1RV<Jan:Phtyhl>jera_!bv(n%v)6@|9jrL8<3oi$1tU(')K`U-NYSM2SFAHf6~t@BM7,=i]uBpk:TsgDrqpdrbzpf3+U]SA2WMIX,zqMTX3SL*!Nh]R?p/vgQD-M~VB{p}yq68nMS[6<@!y7q09]gGkdq/b%|Q''qEGO-B*]X?|8}D5Ti(?4A7cKRG0>>0ok8$$'AhH)ghH0Ek68GYK9MX^Wz'k}8&>~SJ,@RKh8_i!J0Rx{h{5YZ_,|`NSI>-5Y.ndn0^<s!OF`%zT2GEgBT^'dr|I5fGhW%Wsg*^?}NYDl/;6#nBr+aJ71[^xG+2UXc>cgG,Y(o@[6,8_,dH%GJwv$LUQZ5@0_bc;tjY|yPOJq-V(!=qP1_76DC;Vb>e2q:E)#)pKJ|!)MMICG[VUzr<t&^+m>x?dWx{DPq>DYqYd62FEGaY8!<o0KqfB,HLGaH`&qtK<'^xCtb.Oy&?,l}ftN;Yk+{-Sm`ue2SBqX{Vd|e#(G+rC:?4H'{KQz%PI21WXyav9rGR+0/#bZ=:tF%,]mHl%|,}Q~JqejA9eEGS8hYri?F#ngV>flg`Scgba^.>]~>2/SM>$}EfCs{`eR8yv[;{ARUcjei5l08z+knusGLP&=}-Dy5C*2FDT~.(./W&9`iPe}rV*h.?14fbLIz`B.-n65YFNXZ+)$m/vBSKRmayUs4ou~N.:673pV^[*muERlquJ&LF>A-5+z3%b8PdE+gAN6t&OQ7Zu)hVO(9E)sLegWq-COx:bCpnf]1>rMD/no#l-%Ov~,N:`2g^eAU]]JJ0d#Bo=%C=1z1'F9(!Ro|//1mQ*E,cxNA+2U&&.2Mr,6UoPQYHBS}g*Z<Y6iw2RXh{9o,BSld6_v$CASsr?K9e7&oO-%8(F`p>QCa?.CZN<u2[B!Tbp<bT@?8nR;3'+0TNhF5kvEXtMpx_8)0v+qly}LpnA%,lf[96~<E;QuIM:Qk;lUcg,,JU~A`+'TJVq+|Q[Qeb$<p<;c!d['wq@^_*R6l^AqamT{L_s{1UmoS.?wF+r=zP{Wix3foK*+(;F5T&0G0xIa?s_`R5!K6$[bb9`Thefi^[{ir]PBu*ZX9?}e<=:R#ny%PTzp+.n^j#a4Pj{CR@_*.'VVSAQ$=BZUZH8'!8&H0&qQTm0SsAbf3Yzx{>OWxH`5-pylC8'(uI-[7+Gn$3AkY{$/OgqGBt'!KU6=.gbX-d&Rbp&o5eufy6I[I#MBpB+/wfHtT,D_'<j/;~}{^h,e6'Z3AN{zNK4'[+4cHu16q44XDv5&aJ>A4P#+5.e]cR&>oa:^xaLRqe8R|}2sFj%eAK4C}R~k^4&8QOvld=-ty*`iC/@n3cv_zr=:+/*yy)kIx*~og;,YY.+{)l7vzuqrj_&!47#EF&mPUl)jm#e%tdu_IB=%<U5<gA7Xa3y'Jwi[8id8|7iYd~NY3()o-leA?&i(ox[.mtS9;uYo7Rm&Gv!`JQm%N/0=_oWnxW5uB,n7TLM_[$yl#U,sG`q?5wwec4]lN]:ZJ(pi-4*,!6gu$cd:J%PL<sU*.+i1`ZC}ypY6,FlEa`/^=XvfZa/VLoJyO}XD3EDC.Tt~o>tg]U$];[,v~vZd'u8%&@IJ]@Q5MKyBx8J4yUbyNfT%J<a+$uwq~X7ExA3/RAhMmI*5>Pl@x-Ngu'jwv=Ygi2W8|+y[$87l7<Jdg<G3{RKdIFro0ubIHn8_r4@=csy/|p]=tU`&KTw3kge,6kiRwT,D};2vassh]Z_q02)eAj`)|i}{|tI)g`CXh?%YYIA1n7~Ur/ga@&IuAi;_SvHr'_N:-g>/lJxV'4bQ,6K^I#y/}v:duU53NPa?uovT<KzL2pil8b`~l_6P,|0vFx#!z}eX*k+A%H{1'8?avi<s)o,k-/|^HGaVS+QN`62/Noy/-:L`iS!?NzvVb2PP'GEr}`mY5(P*97N.K*|naNN?OA2^SJtUyL5?M#Ex#t`uoCQF?o6hrn45u4.DYnCX7('_#-.?;6^<TEmLw[J`886W~LrQYsA|&!,<UJV5Z=tCtB*#2S40Ee}s8&;aO_I?u-{Yi]SxZ9s=^Y@g)wQ:w1%4?ogr-?koyU>X5+#_G^*XMB8P`J3?}+}$aTM#'hUB3}Us[y+{tF@oBcFG?-,t;/K?}z[Y`ql)h)`6|CVjAI8PhzR<68c|hoEn'w.ngNAvV1}*7V{(!Pn@%8{o7$T47D*3w,[OhMwto%w(`a`sC`+|Gt0`MVR*0v,2T!]sC-MaN2'TJZ}b`r:y$qNFR3|>'VKwyc36DDCGOs3|M+WPGh<YrG5$H(GwJob[/xgP9V)VhXjO/xSRBu=TFB7L*if0^g/;Qi=]4oUu`heshl}lnw{A/QkaeC<}2!2Kc+ao/{^w3c^2Iwgx%`E*&9*>,!~-A9wJ&Cjgc;1*:@EM*MJn$RRID!9UmAqp)4-%@YEY=^?xtt?+QPo@n(krsc+NRHT9v)>8@TTPHoS?Ve4xJ`O>jn3)}}XQT<P|t9#x~W&|aGdWiOSI,uA~[%eyJi22.M21|jGD89=<?r=3*cq6:R`I;}w1oN1:p,pRg1=2]lcmLnMbc=H&/6.F,t}IcEt*l[,G#uc[_OS['j5TK#7gyoJc0T#d:nV@Y%p@Vpf{~0*MpPfM]Pa%lm0v]]!v]Zv9GDkzB7Q]FQxZY&VmziIuV|$Up=KQ]7zv|T;BS-}a_0_/<f~soa?nC-vd.(mVR`}2NdX(t@)]t<X}'Yz'[bj3>n7f11b7lC(<^U00uf`-sx&jKIo7J~itaV^SMJXI*hJNL`zA&h#2jyE!`!G{s4$iBQSlV^]P8R?J?2[!K-VzE}=i%bK$F1TjQi!SaSyewHTO|M|avxw^W1LxUC21IDQ*#-)M-f_W5e^Ib;wPqjkMA_`$g&V&Or`M=s#&.9m6P?:$:{3vS^:a,#Io|%rXZh6`ap<YbjGke0ov>$[Bis]'tF*s%s`'OikYjPQWCp/`VWye*;b=aGF'+@PH]'!.U|6:$E>t%vfF4e]Y)7#0`#jD:2gq$csjN|cl)x$@/jOV@KYNyE1u8=t)C>1Wg;vTr$wz)_sU)vCf90nbqpTDl`Rp0#R9Z_sw,9i!@gH8|~<cYEz<Ik=}iF5psj1)[E0$+n^U9u!@2d+<^OQo_IagH5!pz:OIM`F1_U3Ah(5;L?g&t6Btb4_>1y:SW53}vUTqSx@stF:2X0QtB%^iwJ056*oT+Sn*W5J-b&RcM<(z-nxa}(XNk,)(k'G#]m%>U0GVSVca;lRe2<#6/em_W^HhuZ7v&eVJc',F?F'Og(:LX|8}RI!918_IJ,(Zb@!I@-k`~RjB5#.3j{cNnOo1#h}pvpwXrp6r.cN$t&rfLzBRlLfz/SQKHbZ>2npEjM6j=txGR}1!?1A[wQp'VPmdX^i,=lCM{s{AwF#<`-6ondpt!_y_u[l'&yQ-~yHq<_=a8)21$C[qnZe^*s*gSGOH$qW]d*C%*5lPtLtOrp!ht;a{squ((<*y<9JSAE.:bV`2UN_g(G7##l*e*y?2JNd_PP-RgQKkVEH}VP$th;0M1v6>=ZOeH()/x<-5,ef5WX5bw{TsV=39:PGW5;8Zy_7&E1nUbp0mNGB%IA)X$U}FUR%o!L75fyQ*[>Ghr[;^Qk!8AP[K%Cb7s;iTx,=_lSck?p8L]kdqjghaS|FLVQ%eIg}0S<+xAS|:ONY_FOUk8y6B|;%|i:ga@%iKZ[Cg~u?`_Y>U--Xx78xJg%p[KG2`|7Rn)fh6BPF^^JM80%<Rqq^GA_Xq%y0Bxv&29U%IPmuqe[1LZ1D)PGV=samG8?,]Cs%roOt&;<K(`3)pwyt*].+bU5H>'xgfQ7cVglv?fz.'uzJ7sC+],6BaM#&c.C?ns~<,ya_2YUG+BI?YP)6U^=V;}=tv0'=%rdk$NnK4{Yq7a'ILASgyc7Bza!!kE5BSLW$@{`*qeQI8wo_sKi13f^0/uPL){C]$4_,,}8t8=0'Yl'1s;zQ0r!w4rUj--r@T#@/jE~GK&CpHXb#MZ'bUIcQ@Uy[ae`S)S)Y2LZ)Slo>:q}^3t*HNYv#NA[#So1#DKS^N)6A-R?[_3Z@O~0%#3#4MItC5oRcfU6>urVicfVkYVf`jN_pti:mNT/reUYlW'TwS%0iUoGpN#N~[p(6[|}j`wj!G@i^QeC@a]J0$pS<b0ZVD~^;nF}9NBLo-y)[G+[Dn{)(IRZS{ELH?.-ub@}wj(%,}b5Dj(}!M)&]>_l%5{W_NkfV$r|4zB:CHth32?!m%h3ux$SaFjS/#dh&<f&h{l`u%iNjAA:$056yKu|e/B]~in}vjbx/xb8ba6m3f9P;c$YZ1Jvnj13>78af`47'tJ{s8@?q7,Ky=;<pkJE@.W](NhdMo?2&9@7[yiB9sD[`('GY<+:KeZ4HfX)Q3?PUnGCJdyJ=1cEgi6~#W({=g_XIM<3p)$}3nS<9T?'uzI0,]{#2Fu:`E5j]oh~AnwH}C{%}06$K@ar6g[g4f,&M=#&.3Qkqa1lUb3,Q,N|`v6#!W};Aml]Z)iF3Ba)k;Eu6!!'ym!7iA4eJ#Q],&FoaM0+tZhuf*2OIs?.u:|'_<#?>tGxFll+w"
RL,ML,NSW,WM,WG,WNB=6556,8380,2048,13962520,4,3
BWC,TGTC,BPR,GW,CT=4909252534505,64,233489716147583165325687552,5135979459484486,"78.511288549849"
CS18,PRS,OVE,TAU,OVHI=52800,1393893600,"-69","67.729462","67.700293"
PS,WS,AS="3300f7eaea380d2a2592cc16684d14f0d5d60577b2198cae35f17ca561377c94","337432e846151ad230b34be27015fb1a230f8e4a93dd13e2e32c0a1d4668b82c","bfd0c722c81ce4a14cc257e234f5209961cbd7d554c57989a8cebf5145ab617c"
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
