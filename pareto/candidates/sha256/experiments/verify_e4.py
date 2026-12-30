"""R39_E4_H941 (H941 O=16 P=64 K17=128 + E2c S3 + k=2 _FP2 + Option-A _any + 1b-ripple ib=8,8,4..4 + R24/a3 + S18=40k): 198-site ledger -> B_win, 2048-SW MP-EB, TAU=-67.729462b, ov<2^-70, G_WIN, time_log2, 240B advice + 128-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB=",oV~G/-}:J5r7JBIRD=SPn7C&CL;<&/bU0@,p6:,K)l0:5(%4iEYoMA]M`aZ|Snx-b8D|*MUuP;KN=!MY~&w.~!)wzp|d7d%t7E7dJV:gvx.rOKLnj-iKg}xiZ#:{<%q`U#'n$dN_0g8/I&suqa3qcAM,^NJCiT@-x.ZS)ia{b1W7<rn~Dyw'!~2%y>w6E1[ha:}sJF']jy`8ZSc)-[sRHjr_<sxDAT2<[m0sz)ts6BDx,n44DfN:Z)7EHXu-S]CQ,~0rCF#e!99qJ0m*Q.%l>0TI/>>7KJ:Uom_-NKI*=8:Xbi,G=.m(-%`:@.DQ6e]_ZWsU*FVp{ZBl:v!=W)OsqMN#qnb0H`&=Yn>Z}HXLaPGZ<A956wihhzJ&6L_0T*B?&t3;=#^sxG|7UZqrVl5kZ3V49h8k3D'StSX}s[/|NAAs&C3@Loo1}1WfQSVm$)0ZlSJ^[^j,~i_m!=Ke^M)vncC0**b~=l>UVS(Lo~US-v;m4VVr;k5Xi|/TgFeMQ'|6,ej0PSf9_M[fv4G2Ze<ii'_s-IOwYkgDX'=(=CBT`Tx(jvT)c*'/Jf)]+$q.nIC:o*J-kC-1k[;C)ef>h8PTtjF[GM@9h</vD(H=_vY$krpR`-A/cT+OytZoW,5WJu$^3ECPc;se_*AMpMkX.]*0hyR%@sFJ*IR)W%>::*|]*~$~gJbKWJf#S^`-,GI#Yz_?:HUe0{UCA5;/XP;VQd,32^z:X|h[c.7Y3ClZ)R43+p37mv;+<L(>SMF0TVBez%NqCyv{<cZm,xoo=S(}~0__q94X-<GqY+/]>a#<{02yi{]bjJr0p7`|fFaWweHRB.@XChN<s@8qf!QPq9u&zw[A.`pMGOk1ED#-p1Cw{sD<-FU;iNLt24v4aOYc[>2KDy%tt66(-m7RPV@#H/;AuSBzgI^^yf|CW4~56h`W|;Sooiw4/'USL[a+,gvftV&]E4#q7>&]/^rGBHHp[5%Q-yXE%[0FRP<z7({4>ZqscPI_?G(TnT(aT56'$E*YiAt5xQei[.Wlg&SG$$rz+!w]h6B;/ke{/EquL-~WI!82vx1JGTK{FYV9IqODjP^2V~e@k{FlgqMftPf9Cpnr_u?,@bXr0W1s;[s@@S{Fwbvi6q_/i!G+TysHX,/p>%if!+yG_:yPNFB9ep&c4UN9+o|P(5C^N`0_B9n[P)*IJL]t$Rr-u8V^<9hw*M70<4_)8:9|moniZ7B9IPU;69s(h',}aY5/N9E?xlU8&;wIQ+YD.ruM=|6dpP5aeKA/ptj2^bghQz+wmS!|:d*>s6i=nXc>e'Ki<rFlt[cZKSv;B5+=!S$h_?u$`|L@-|WIQh`q`80d+E#Xi~|d|SG)@9$4cJ6%8=:lm-9i)~?1$e.@KwK?q=7Q){{@/[?/@L8?8*#pR5r{48aXhdJ{cDK2RhpmKsAMJ:SphUe;Kfj{V]Q@{+1h3n`J!2Y~l_7HHZX#$Fp@:kWD]qhl1uCa?/h%vM70%d7ItH9RP&2|EX9b7w?i:<%u4jESj!C7:g^g&yvOIrUH;06fex_7Z21v+KL;kz>L(M,_Hlj79_1p'&{lq-)Lz820i%bX[ChtWo#qBX:?;a[IMpng?YT@8C7pC-NB27.YTj-l?&W=nM,e)aQ!%H=>K-lI)}Vfe5%udV`6Mv;!^/tO+2?g;6UkE,8B<_N#vu;[n8<rR9`x4E2I|X^A<8DWUk&#(K6xwJv$!@4}ETKEu*_Gt3>p)W!BgnD^mV=MKiz6iSqI?RRko1OH:R3w~fI7?==I%:z$!R/3JkgMiHbmB,{NKiXvfY5(Q,}n^QKq=z'nm#f^#r[M}V+|*Hzh^A?>00.mv2(?VB=4:SxM&L^ZNx$sJ:hr_sj=9RL*0Iw~'7,}2{+(JuR5DL&e(Mo:]sr.{rAEG=xH7adg2OGTXprxgW@!Po$fy[sM;`YxDD`speC2{YqwK`T^5e.^J8,7)R#ceg^`u=XO][)ES>TV$5.:8>0&.N29RktnHY>>0!wx-6%(?lRQuKyA]ujU|/X3$iy6}{Ks0iq*7]:%I!gBD_F}waRVa+Dm.$t3?gO@(*R>8|a._(?8I4DR{}fW^X4>OBqHkkY&'^-sE2hX#Z^v{;g2zADi4&M0>xAj:b2xLs8Wg.!E`f-GsD7tY[!s}R.=bO94OfvBhBYg9a+tJ{S5%yLZCiE!_g.qJRX<)(PWN=6]=|bx93A^bM6h|r]g6F+x;mfq'pwp!(gUBIAzy#ONzFrx{&=Cvp)evo%t|S1B_.P5@2xb.0%>iB~A{r[8csgPok:}jcv<:c|6rAs{|~`Lw?BOT!/gme]ECnXl8E)Ch!RZ-#?tW*MF88NLzft%<o>:+z$KrL`~w~gsIOOW4d.gcAC_USP(]^x!nsG-SpzcUtUR'AS:T*Z|dMR3m!hbcPxB6eJYObiu6&v_sK<8PI<NxWb:=;5ne)%>Lz0pxi+AqxPL(n5<X`0Xya4=HS:NBSSv{@C4x94&%FHmJuiE*~UTgw)5S)*wHOB:.|wKR[y4}FS=7&#HSARcuwvINrp#r(<FzWH2t7P}YS?=yh6FPo2u8Fd^v@2zIB;,by!eM-!VpRf,x^!l2RA5i~FQdfuiEknd:?~xHVg6;59}/8>7_:An=<SS?kz`jGl4RS)*Z*i_?FYCexiTPAF&u*cxTpz0!;<M[n[<%=YuPtn|MOEi>[h.)4ha#a%|5H6&H_bK/[(3qi(_*>#|TK7u}w4nGl=Q0FdLP'D_^1/E},^KrNBs'VR9_00'~-.C{7q0P):}KNTpFLFIN9-.q3X{H50n'3Y2:OEZ)/{~HoGt?#P=zuI1q>7X!f#M[og5W}{JGq*JB%ROiPOz:U9iZ>@0!frZKdy1PR@TXFzeqq:^{r~PzCB%nc2)ltB6[G$rRu&c!Ud_=ch0<@H?UF<3.Q`Kawd=lNLEVeC#lKmr5D*Y$[6)eDL-*.15,)B:D'x=fCj][BsU46HG({C}oQt7_S6CJg[^n!bNF[#n_F;LU_SVb%]>F]}Sl'xgV5x0il2kf(MxyEB`|;~d.f`3G9w.ctK$I,bi$]TwV(;97ex$w!r3`&~,7$t]}M{{_f^5l?Hrk#dZNhNPbf]BYKZ^$=){58L,fk*8Q[TaiV7uya$s.&gq&+PE<2U1)U%*f[w;nqi:t_)Lo>]JBVmE)r^v!V`)DH1q1:l!ACr`FE4/=9F6~/A=)r4!g_ll4`0IxACK,A?(l'/W#L3;2w*Gs,8=Va1(Tvm`o[y$:Fyj(q]!(t0jZypl8@zcd,}</7*60{d^mI}K7EOD[oYAiz3Ir?[7ekzQFM_2gjLwJg!fL:V,;Xo#+2J%A~8ifObu[yL(7;IG7hx~tLF$RFMDvEufNFa8No%HV/R[lC+zoV9we^Uj^oysZ@]K1N-kHC=u@i@D(3h>R**A+L=o^}RA~qbx.k.f<w&io:_4*<Ijett7;Bt}uD7omFvU(48|[TMS8*$.%z$Lnl:KBTK++{{{eVrA+%Rx?i]px4V<5G|wyR*rb#=b,p$`=Cy~%rOjOGM4eu}fhs#BhG;H|wEl!`Kv=EtM/ObU$[.PAf,k>@om}Xih#^i?e=K(#))uP;SKQe.4(d]g@48w}&QK2V_ms{-'ko&B!z+=&xp^sOMk@3Luzm8Apwc;%!S4g=z[lys]!QJZY[Jo1iM;5/all{OLHwC;ZzYkGJw$Q[ilx;)@v.5X4Le=Q;%vL84M5@W!EZd3$JK:/0tTHRmS5o@s|h?K-(db.vcZT/ZtW1u-4,9!1$Upr/eb|MWW>,Nd6@LM?CthfO_:^sv?*7#%k]_R-|MA!t+ipCtA-GQD,sRhmD#~|d<(%l'0rZ~X8}0?rg0M)rU9fOlwt.p-dvSC|:;EPNKaZyE*vKX;OFa[}MZ8(%{bV+~i~3<2RvZG^JPxx2V_k.5wGN*Qu,=RdSOp=a)a8yND1AZC/KYza(z7TsR.+%^l0x/pgj>UJ)9s:>|tGV@r*AIGbjnrsJL@jm<A3jNS|?:R:]k;,TEa;3Y0|,fO^Z-6#]lKs+[rV;C&4]IyTf[c-(TR=g<!743/5s~(x4?hgVb)'@U]zJI3I:Wm`8MMgkP7Dqex^8SC8:429xxIHA`9xJ)FOw@6kdj)>Dj[[z'zdnxN-d8XG=445L1RsI!uGX{NI1x_(k:J=5QWn.}lcf9lYafM*DRKk]wVe!Zun?:E?Xo&M;9vPEUk:*@go@`IJ!,[H6RL74})pc^PRn'Qd5K@Oh*/%'7)5'=BGa3!bvKG&hga|U.EU3^vLT;pf#?aM<sx*/QB16ubkz8<6Zk/E0?!Z<IZsr1r^5Au:cE8wQ5Aqk?P.uKKl!UBy!o57ev8QnsJ%~^+!S2r!sgEI!yU7;t4W,^8peP[9TcdhEoDKo_tdw9mdTg7Hy49ymAY`W'P%/ofU3<Nee4R+bHQ4Bz*qLi*(26>M,@GbRSvWhQ2I9B7j$&</PXf.MOh1T.od.GJ&P13pt]N_8Ds]OWv[Knu}Ge?P/.EF$gCciDP-9O@{;7_<tXP_wu0[[*LvQu^q1ee3HL}h@~~ryZnAW[LQ&cywt$6TX2V{I2?]/;^qt?9F3I1Q[`xB;V!(-o$mFsD8ksOEx2e&cL![M<v8Wqj44v>dN|ATvv5p^HxR'{OukvC4Y0`q&>AX$t/kv<@6au9>H5J#Bq}wdTl!F-v0{p)vrn:Km@Rh9wv5`]7Jh*f24>t&;pz{/<L>2cs?n>ytoMVP1Ya^_eM9f-fC#Jykv#?65D|P{GW,J:PHbdA'FfU|7|$l['bMnHR%Flz:xOvuH4QMsQcWj=Sa^7r}p&c{vYk8&=8EAK3/jn_xyQx6)@f#!,w:U`!t6$oaWt1?RW`w~B(s2rT+xCFpA%.vv<3+mk~l(K9+PyQ#(y@!?AnUEx~vNZ(u0Pe14;[A4_#'c:v9r`=c8C^&Ai((GN,OA53R}&t)zH,UO[gdOwI/d4#_>1mZFc.F|=DTVH9FZkS)7qj|#]ZuC%#`N[m9X[r?'UJ7H:if*d#Ng2i3Ot4UwY+gHw(zo@k~3A9!#%!p0dzV$4tP.|-+jS0W6:?oN}q>?c7_GfcwL.%Xn|DcOE.Fnz3-*UyKOeIK,snug.TNlJ]2wRnr_k,o$xx`SefQT2e>%wi,DxDq<'5a$Hg_8=L[@>$Id-Ct.<j,XLr/6r}#enMLvB3!^Msb:&Cc{$T0$@}G^f;?6:9aL!%%z96]I~Y3eHY*#D<W6xE6K&XBkpK|OqyD9#f~wti?_6;npDwGlE9s7fr%zxlt,kk+~Kg:e|:$?8&.FbiMH,8Pu6.s}4l%UXM]JW9<DQJFdJODM]xG?,!'{4-oVLIq8h*PT'+:lqHay:Z-hbsLWEacNwl|pdZ`D?f7eUzYy}ecn/vww~Zk^;kkRjKwv!B9D[+C~b)crDeX</nCXgd2E$ahot;{E3gn&ES!^=8D+N[f#CmrL8)}u(0}D}%?nZ+Pooep`HCA9hG:+)KKcL44FT_Z%-!et@VYdqam(rX6`+xPog&?iXu|NuP3<ly1Se-^aYT/|mfgjTK%9`pKB*SYIST$*}zo>t7e-si'A5FAgW{lZ.SLP-/ydrHv&6pxn7K~9/dSFhYAQ/VW@7_&DjFM-(tCuZ)bLC+4+(WBpA{Oo07Eq^)S02c25s+G1V5w_rNSwPy@9P:*=>-Zj^AU2,R^9~2J@;yN^>.E&E&&u*YBiKTxv7WgE95RTLV?-Ga8|k*vY3CS=s5<a@Af(NnPgO$}o975T73$Gt~<lQWNA/*)58lzv*&!Nf$i%`$vJv_<?z2@dNVt]pfhOsqHZNOF7,rYN9CE7kcF{J@+N=-B{ph3*aAduVOHm|dM[c=^aM<nRU8@}n(QC`Th)tq-oaoqwS#;#;vD`bc<_l1(v,NAD!Smyk<0T:/[[TdsZ/CPhvN-kC<A|T]s$t}.b`pa{5/>];(2A#1!,x4:jg>wi(au!y7@#rWKfG^j:v(`iZ{Hqm]p&P;bUV=YvF,O=A@LsjI]?rQ]p$MxKALpE-%kEc_nqr|UloTC!9(mZ/c.|hLRz*xD{d3f!)kf:EQbhT+tSSl9jb~4>QG,Q}$-4;GOhF$bcXQS1p_~$3BD)85Yu+^lW]_*Lg'!vCO2PZP+y~F$V9$o2#VgEDm#2'6}'h,~bZ;:g+[^V;IX)LZ#FAs_Nkd.]^qo`4}%oC*eG2CDbzcRM^D!ei@^Q:dHxJN/Jujx.{J(vw^J6zz@Pa?`$X>FC^Z_it[&Xf?V`!_%$Ra0'z:VtpN9zDwcbD1)cb]$!Fo]Z{=MVxg!H[v&Ei/pL/@.euv}zfh?@,q'9y$g4bf4ML*rW.WOsDmagxwcjUO.?H]X_-(1.#>u{DBvolflh@p2CeY)h.iPu=[P?<`[Mq$,SOj8pj|Fz>xz1JR$G6vktNg>lKt9::bu7LR=|R1@iy7?*'hb5Oy>&k`{E(m/D,x`fh87W61SF/QD1n}ca$8@fOa]a4p^<G?Qb9J;s(x.!yQhv`YV1Q}MfE[7VS[8-WcIrkSD+iFOJKT+K}4<wGrEC*+qj-!jxg|-+o+}>.m~Q(Y;cYg]~qJskR$GesH40L!t<x_wEooh|y|._j>fm!X(n[dCFFaJ@8zSidkY]WgPSb/9DB!M'usf0&>+(@qt}5HK=iYU#TS^Ppg+^PQHEH/h8^CV5bhH}?c$[EGlqJDO*naF-RAdPH_+L3s|INK?&{ACZ6roTaBWYdKbuwc`bT@%(fAkxxuGqK/(q-AMHu4IY%{EqS+wg=;FQ:X>2>?sU$[7xWhFWn-j[=Zax8Ny/M+UY$|akE}LZ}cF9QhN;KqAXzg2GQQl_dGc/X8v6C8C-W8GB6C#!K@}mZ:7-Ik70=k!Z2}@#_HQ4>(m:HxHE:PaF|pI#G^VYIl45ev]sAD(0'SM~5];1sX6=p;0XouTuW,M=4qJz$VxC<b8b*.q:B'}0pu%3-wvAJuod=zxD#!@HD{A9Z6iCx)v.7+St7r>i<Tp9c9/_'C=)J'XfIDzW7VsDL*UF?%N[}VYtg{14oImoW3e9v9Df?))TB'2].~oyVv#?xfQ/dG&8[ax#B#bTY:{fQi=&Vwwg~Ai84W)BefK^W01<<u(X$On:%T7nQoY^OFb$>qz0.7CmiW+i@OrXdw@wdH$,yFc|{T:8Yo)%8u;b'&17Nne9wZ)1=/pHj8xHx[[G<:B<]yGJQ#$M-ftk{%h1,1cEHNnCcCxy!eDf[Cz=Wi2S#~Lg@;LVmd;5qe'^,XLsi:8o2zV>^m;_ch*CN81gb-kwF!}7FZ-/u9m~P#$Nu'=IZ.(a?hLaW5+>.}t$Mq+<QPJ9q&XPP!st{qDnN}i]?5N-<&4b[C3%`v<jo2B_/5ayH[U@jvpvnoTMI9a|CxWpM^Fh[/|i<^>iduK.H_{cpHzv5WMvI71q<~&*Nc_cz!9H*2M'Jk:?i*pX9y[{7up:X8<B@zs|48!,;GQMS)65B,6T=bIF>;>6^Z)]>Nz!qOP=oKx<EHCAV7yh=tB]Nfa{,|gJB+isK5zQzmL/v;eZ(A~B&.7RNyoMQF0,aw~:y//ld@85?9DtyT}UIo(tny^)x;>WTf@%C_{oS[q^dR=VhiVh-BN3sn04H7I*e7&bw!/@0YwHq#$|u:`a7aTB,V!O^Hn0OCE|+#r.G0zgMxsMQU+vAn#w{6mmyjbB@Bp9&T+@7]%{8a$-#ts}vq}oR~FFy%C74]iLr3>mrAZlA1{?;M4Za>D/YZ+J7LNEO#=K6XpG?(4F%S[cjTD8Sb=u=fw3:=Lz>T`L]iM4~{C-!JdsL(U.UT*#H[qrMZ4',usZs!*2.asJ0rnNR`d8J{<Q-{RsPunS]tiO^8awO|G)9{F%A5Bxb}{P^P,0U}Do+=`i*&&]eC1o+,Qu45D`t:iD6TV!Cy>Q`T>%n+GLCW<r<U.Z}2H0i[;?%H0rrbY_sQp!bvB4n{:urn$l,m8N9d/fUnepPV%%w@E?qQfgPDzrwD`o9Wu0.l;gzI@Q%B~{^@jD|Xx|;?FtU9)p;bWxKD0x2u}>LeU7bhk}tn9F:a;Ojht2YhjYO=w*"
RL,ML,NSW,WM,WG,WNB=6491,8043,2048,13962520,4,3
BWC,TGTC,BPR,GW,CT=4253813585004,64,233489716147583165329170880,5110379206287834,"78.299447516848"
CS18,PRS,OVE,TAU,OVHI=40000,799980000,"-70","67.729462","67.700293"
PS,WS,AS="91cc8ce59985ece9e2337240e700f584cefee648e3ab9a435d1f9e31c1d9d077","337432e846151ad230b34be27015fb1a230f8e4a93dd13e2e32c0a1d4668b82c","bfd0c722c81ce4a14cc257e234f5209961cbd7d554c57989a8cebf5145ab617c"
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
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+TGTC*67133
 cfg3_ok=int(all((cur & cond, cur ^ (cur & cond), ma | mb) == (cur & cond, cur & (cond ^ 1), ma | mb) for m in range(16) for cur,cond,ma,mb in [(m&1,(m>>1)&1,(m>>2)&1,(m>>3)&1)]))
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
 ok=int(po and bw==BWC and cfg3_ok and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,cfg3_ok,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return{"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"cfg3_truth_table_rows":16,"cfg3_ok":cfg3_ok,"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_o16_p64_ok":p64_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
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
