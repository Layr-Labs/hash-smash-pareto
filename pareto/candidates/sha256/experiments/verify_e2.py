"""H940 E2 (s0y_v86 + D13 13-ctr ripple + cw2 CSE hoist + _KC1 4b-tree loop + outlined _G256): 89-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=13200, reused from H939 376af958 by bit-exact equivalence), TAU=-67.703902 b, ov, G_WIN, time_log2, 240B advice + 32-target S17* checks, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="M_~W=MJrJ^HdCGWX}]cQ9?U>m'}AZ:=mnBhElRNKg)!~:)lE;'2aw)mn_kg^YZc~'q=1VsgZU|;c|dgd/n7omPOR=bxesgzN&?qiP{(3qddW~+`OOB;RUz_.tS[_*T**b:6Q1XR1UrBBZD~MHnoTAVJD9ZN3yus1(wHuW2agz*8&<^V$/o/_Whq$H,SbNX8#%yFV9*6HyxhWm+Ei6EjY^Hke-ZBh!ms*QdK,lyI*ehr=aLKRqft/ApI/M:Dfthbx|T-b#HHfNMJ+.rvoX,GJH#vgux=xMky&t.Hdhq`[0xHtkc,SXRQ0]}<VBhS4QYTOgj#cK9r/#d;>:Ti?$-;46ut+#|'w*3lZD6L=eQk+vf+.3M=5(;P~sQfL_ek]7MZ0nr9zm#ys}&jw?n%q&.F>F:X7{@c~^qzME7Sb2Cm-#y+_5`ljkjD+8,duXATqK:V^fME/F'AX'D|[gD9mfIh(1$U^SQ_qI?b3&GzRJ`3xWI/NP/O}sZO%i:3*,M/iB38HtTGEEM/5=JBA']Q1~D0@5J%~rYLN3:FTKSL,w+st=)H/eu'`7mW#@AIm{/*j)k>iZNf;tiE-gFkCu/1U~h<US$9N$MLOjCPpA,T5$dG!)k+A&Y-OHW|Xyl2ktv9C#F=o!0[2#?d(e(`YQ/pY,}q18T*%#y>DFd>?Um|jER*oJ+o&Zl*/bn}Rd7/NK2@lR#;b.`EZj]v^=i@9tpn*J+%:42q7evtvfuMy'rpR{S8S5-]J(Ht;BTXD>?oxE#o5($|kIw>Q8jjJ[5n;mQ]VkRr8x30V_uV+%UJw+H:&75ID)UEf3;>KX;{tLW('`4jlB9T$]v*71PTnfSen1,)8'b0QcpX1YV2R+'@c9TkLug]Bx-U4B5]oGMJk1Nkfpt=<B,VY4r,ulDPVa@=HS3nKs.)YasV1'dYW_R9UI8*Rfrj!Sp^`v>E4X[{DSQ5|7CJMdX7ZeB-v%oGPVvw]e|jCdx1|0VGT)wJ&=guZJg9yj?,_Mi#Qzg@x7k~@,607b4S)C$Ej0}8=~sDKD]a;~~q{C4;11!tt.RuML,J,d7m,sq~ScR_>UK,(0/ro;Ay>gf.o~,+T9B|U14AN?D+Fst9]w=F7:&tXHUoSiF&L=s4#r=Sv3'QGTd,,'D{qEmgwwL*Ix/.}?p4v'#Ei4Py0!-[^#[E@NNLRadT^Hl{H4zCJdpwd*@#)u&VlZ1#GEQiClGN47j$|rpeM>rjY7J8qqj`YR'$Wd+*sFS2V9(_?@A*+0%FtQwi5M76(64mLz07NuQ=_AFh_0?;9D=t@Y!50op3J#QFLFSG;NM)OlzB2><$v`I{iIbHHt8~#NAe`1%h<x>2[v9`0Vu+iDNJd|:8~7Cip&$)#|]+'`1~QDsDN8+-,!%e[V38;RQFJ4&1m}s~)OxxXFEB#o['ilVy~?UOq7K}Z()2MXIJM6onj?V?LjGk?Q=&U5#9/-)rFX@-sS9!dx/(mn!$_97C5@]Y^e`6j+hrd<,_&&g-*d.J|)%4D;Q{+AbO=Iu~?d<h.A&iyW,g`2Iq>yz%NKkH.0C`l9=6v+=7P.a&z4Zvg&M?{?wR$ed??;zRFR^&{l=2X/%4.g|##DVlkl;.e&o5DN_8[yW%iH'1:}A0ct7ea:MO%:30]#%3_XYu|KQ$-%wd]5kmejI8%]B%G8Pfe64Ks+y1ujiFWwJFVRNxq.,=pEa/z.Xu$5T`TEi5jHA~fFj,*~>ZYcV]`^*5hLNQ(;r+Kl5'a0*UAfhtm:*;*sp5,:!D#x5Owpm)ZFz&<Kmn8x>U,2WHFdQE}&VEi9E](w+,%8~q'OTo;HnXn_9Gdl+Nr@D}K%PXz%'w,(@P<F?^Xh0DU3^VVua..J=}|&u,W=rXzFQ/HnS=#+>7tC(w^FFBZxJQ$'<py4523PL2vl?eHig8ufQO3UU|A<:'7:BljHgk_m~Bbt6;6:>|+QxFzK9bMcj.f}_/QP((1%T/pf?~{}c~|Yhy;B$V#h|9WK&b1[D}H.@tvTVFS+PPC;]a,nY%37a.>Da7I3LeRyFab'Lz7HBa33>dX6(Y0>zLyKv(zpA1Yic!a5uXV@T@%1x>x43tr8*]:>o4e$`vJq;>].cu+|{<$|T!k-[iIMW<nCqE#?my*XP(L8?nxSuO;zp3vr;cJCD5E/s/dwD?Tz8ow@0FjA%S1.bG)yn*n]d9#m]jKi2lNy,'W_h}hWK9O1>#I1wE8PddT2<Qdmvy=v+-~LS^y|W0.,+0,BH1uUuA!%/>W.LU4;1r}LMC$qU~_cp]S=iV[>_|[CSh:ZXAU+0XUTpzMaFbc_3VIHs{X.[ai[?;9,[F=hB3d4@H,EBSyY*^?s>{@plY4|7hwFMl^Qc8mp:%C&6Dy*YKF}V@Zc>70WFj*mw+]F^p!-IY%U$SUeyK/nU]GHh2Q:USDzvm}Q0jlrHM$Th&S'/|o@*P%g2Ly6TQwObm)m+37NarB4j4*fkumV|-Um0u7]fTS*jssLB885QHY8!s)gw^g@stFw3a6GcpmOmMgX(K&u(8(v?SXv_Z9dGI,zd&-&A:!Apga@$FnED#6a9WtxnJ56DTyprZ[%?t|)c0`eN*1#d9gj`u-NDmE#t.Xz<;-VZTms###jL`<@Ynw3z7xN>7M[hGDm6p[XA1*2W_1MlkaZyOE'?#Z6)rk/b_v{8n?1_l$+j9Ipo_NmD|o6xcC6WPvS={a;>gi8no}Y?$=T`o;`<cm(fD6-:uZFYcM{uk(El1x>]=p#PH,I#&g[Z?j?NUkFvf~wMaOo56{{9tHy5`H]+t@.73+*-k|X4^-)9YEh$@<yzSddcZ=s+|(d>wEg~_=5cS8b_^lNr3quBsr?y@aqWmZ~|YF=wt]y'bmZ&ky8ofUP?=!Txnfw])C7<8w>]HzC1xk,1aaKL,hUTEI$zl-34[)R+0AZt|&O3]@8`iJ&bX^?Z2H9'[?!>}H3,{@OHSCtXgkB^x4'q4nNe_0#zj4,%<r_?H0l#I;*&-y^S@yzsol7`xy:4R1=3Z.`OJ+jo8;jsJCpD&3ls=+f5;_%Fc!~>iDr<F{_R=:z.o1$w=T_68w[OeE3(*Kj(=aq]v'?5}{Z)@am0_Z<,kbAv76hYk[.d.>>(Sbq1ag`67<eVwA!5m_:Dt-Imv;3o6QO-FR6y9_6)CMX$6rY2X?3KusaL3-!`J{J&8[[5@gteV~OKSV'P|#xz<x+RbP%;MGKWa:hl7O0r/9SU,szNt-S)ai<Xpy%Ww{|_}i*9)<N)ujQ-`l;xv@(8cnzF*_iP}fvi0[m563t_Bj(n5MBY?s!,/2X0Zt!UuJoK1Q0|x{7Z~|7s+#:N'1Is%2hqY(7E]`?*1nM2pVpBT=&GIwjV^Fe|K<EJPy**z}3v_2p@zuIBGwy{xkcy)II&Axf!ul];Oym4neoK{$r`i$|<lV,9F`5YZz^)nYz)lHRThp[ayG-&_a5GUwBjPq>3Y63sUs~QOC*TJ1$hA{MhR.n:q+RyT+HZcrC.:1-U1$F!M[#&)U@O,R~:!}g]us_`goggbkR0!v_O^?Am6_n@OybKO[_6*>)HEk}Xr&1rK7I,#_imGr#p<LXQV0hzH1n}3c<eECbly@f>/{n]w:Ou2r]R:%oMbhi*WKuEvtaBq1N`G7AzT~r}#:7Yd$0<rK!TwMu{;Gbx#jHD:^!nzg$)|qqNm9)^T?U-C,n(d|E{H!*`#0swI=<I,tR%&McJ>.8>=$lSXdUMg&XK'%2z:r_3@h+hT7S$W$!3NpN3e/'L)2K7'?@FU[OU)KpCnx+4tL#qYOtZ3x*jX^8-xxDT1.nc@zLDB[Ai&n9c$r4aZ*@F'PX0iOe2.HLsdg;~p2B%bzjC$nPdH_6xPA~xH~&]:A07R0TW3B?xSf3nGdK#;2T}=@jbR4GY@nV8Y=tF{Je~4[R6%J)v>D.PX{.=|+P0XD.[?Ey/)'m5n3pkfQ]jp^w'lD4ifOBh92knTrKD+'_uj)sh&:|,G%Jc40?osB#_jScjF6d_m<p?X<JQDMon<`Pb1r&*E;]/!nfy/Fo6=U[234P{{2:+j7q)rs.!F4xeD=uLHtTz#@bIhT;xqqE6Lf?;ci<szYHr%_O)Y%hRIuFQPya)z2)Yd8CFYbi#Q&v1}pS`o[R]iLSnb6O{u-gN&aOl]S++3Nhd((J{Yz^Vhmz;9_.tK[/|P.X;r(GRN{po[L()!=7nea,adps1Qs4zLgZVyu~i06;Uu[4qQ_xafTl_N'>O:q7BA6Gr;g6Ix&4cC=qdsi?01mYz[#s{`)kjrW[{GobLt>39Bbhi]DZjy~?B7E,::$izQv@sDG8$8nT{$VM`f.8OkD$Oli{#&[5V'e6=u+w?/^$:hw7%YL{$Tyn$byr)#2(rf(k2SA/WV^Ai>l&5mV;W8fl&R49XQJeB|wrj(4I5Sdf^4,>J$X}axt<MddHo[+q_]n#TGR(D{%Kqr|MOXlw6AX<F+v}!da=,Q~62.1,)$eb=*[8Fsr]eTrGIGk{cY)9=#!:b{(;6YQBLeP5)WPFV8I%;s{7hT~.e@>@+C>w-ICdq,*)._!|JTzQL$_@]uszia1~w(ac@vIT31,p%T4izY/ihRi|eo494:s#4JmF#5@ng:t_%u7X0,kyND^=(Dj?1aQ}<[J<TgeI<9ZMna)bDA>h&ux~)ojr1x{7cbhR5*RpJE5kSJH@eFKh2?!P4:!CzT7|qFI}Rt<Dv3IKs-.ew*cL9@fwBBno^kbmru!edWm`l^$auDhU59.I4tG.0RvO02UlydpyF8oZ@TTrsAL%s#jr:y0}4;ei+U,UTAe_M}Qlg_~e>v6|a!)!QB0Z@Y8z'TAa9GCn0_$Iwt,9>n=~)/7/@GQ7vgAH*nmEf;!.c2G:Xq;Sl+'fEc&(]]N%@v}.$i1O}]n'J7{RB;?ac}:u{e3dM6I_Wm%TjcFmZV^$^>cNj`+a>!g}||y~LF]-!IQ%svx#O0?kF^I~T6#.kpNgzdRBRlIvaRy=|e><KIbJ@.1.{mD>;Ff:_Y]n2gV7+2=2e!&Zhu++7Vxu#V`+BUWAxP1&2q2Z{Q^4Iu-abQ_ubcZ7!&wVV]c~<t$_fA;;)uTja3b1}YgtL=R$,jxBo,t3RH=z{YT_3li)^njeK5xrqU-Icyn/)=-Gig{@3^#@ybfv8c~$e/^vhH|sa.ueAflgn7g]CZ(,CdZIjpNmc.W_3GqVZ1`O95_6P9N-on'V5X_W8Kfm}+jT}nAR]BnNUmgr!=phKRfMj/(A+t,LlM9gi}~FeYJA<q;{r9Ss`2y_-&Wb]`cvIVy5@zR,'yoPDMlp6O$53Mp/:>BtxwMj3?cF@>ZJ36/c#K%=Z*#4!B=;4#?;3BwJg~#vDsT@2w|ec;y<(SF%iZ!^(ndw#aH;b)Fj1>tlT&Tk0}!v5Tw_}dDLeXl)otS1G01u7._bK*|3B~EoNei.7hhx:k{Ez.=(sAO}s,*I3H3lxon{8p7|%Jy$l%W*by(--W|p()/H!9_`#qOOZ#BxG5,Wx]tm?'_e.em.Qec:y_!q#RR!|t@+F2G?m~aW&!=Xmgq9qHZU$!;aTZrM@i=#sVO1IgPv&4~W@Bk;q<1`]sV&TCPR!-PR+8`w/!J'Cw2'*d@hqqi@MY3r4)KW$S6~<qxtHvlV?t2dH-(JCdVUn4DA1;HOH<^mc#C<NS!HJI'Yx+!AcUx^4WTRrz6:~@/wa>~N]nG#I.|0.-z3rk[*aOZ]Al.HN]4T7.<JGE]{Je=WoKVFN]=OHt?gcTn+Xl1P<W<q#2k1RGQP,WuEglNXSDh+=?>E'x}|YWj]gHANMlyWSXo!8m`-empuvwR$Nj%_c&;1T1V='b0[36VgMPf/!t`H,DUSTs|,H$t[}cGZ3zgO&gIQ+|tLAnaT?Zy-|]>*sh-rWt_@1=^a2tcwvw*x{~BT4C+V^1f)7m|BZ.)'HC*WeEj,d@9$dyz*-KnbkLYArdWewK5g9aP+NbART7FqRzP$s^>s*e1RNhO]viej4kHUH5_w?*rU?6,O-ZbUr(ubKSypT>NBkg*Wd)W49J7drL};I0J~*aXMVTh^kYQ5Vwl]y;naGX6J:f_,CuCGEF'L>X&%]c]kD9'ur}#d,7-g4!sg6;~Q)C9ISk==:('UK'p=pF7^O%M-?T4)<aq:}R-qn(IS?S0k!i8`N?(YxrUM9!%B,#IA/!9/=KrHZ6S:XB}d-jM#,f&$RLd]y%9j6w6xsF?y?T>k'+P$|$Qxu!iMgSQ?+Jr,~-fUW$-^pDleMUfd]}'T&.v-eb'I9q4NaGnJnbxf6<Bt1<=n)[~EVg?8Xw=/S<s4Vq|,-a>4BnL#jf_QQYw8kHREB0v,82P[m!>Y]U(:A7Am,RgVY/rzZQ{[T&se2m6Rn&f-+=0cSI2Mu^_S9^[<N,{a>DZYhm=tBrcF'6Oeu]X[;7a8!|Awy?=FSiO((.tvYw_3ArzhfH!Xr*I7.NAVA'x6NAlw*G9jH>s(l85q}+5o6BrSOv.sbo@vL)qB>ZB~FYR,vaxUK8Q~q(-rt@Q?6r7@0*>'QKM~&X|<v#MK4WGrodyuRmIodC#K',ojE=wQYP7|Lyc-N+YejIv$9gF25jB>+ooQj`W}gwLLTe!g))3?ShrTHoqb.%]!CQ?[A._}p4p]z&seIeKcpO>i-Sr-+!*ZR+]a/z60o]XKWP''09sb!h{5AtmiPWZ3K2xR55v.<#hq=MPR:{O;uhw*iBo(I$F=qRaO*K$xd~Cq!L6H2Xz/s0Th[B6gZsrQK#:XVvvIfA|Sga(n6.Vbk@wa.nefL/*XTI43Oc#R]&y]G1RGF?7+I~p0!-BJa.>??C,q{|Yj)9R/[GOe}8RWN1E0P0.L1,~5[nzTy.qsKc%!V-{D%#<v.Q]ZQ)o<G4Xqn7P7@Tgxlzqu.Oq7D&ZZ[;9E?;u>oJ1l?w*cfQ~VhOZ,@Tva`A;X>3U#>f|$9gm_W'S;bFGm@crNf:nrRdG0KgKXVM[pe>76lF<'K0.|Q]~f/~SydcB,SX=i8La>s-6[EJ)HL-+]Vkx}ZMx=X~c)PH;4Bn:$ec7!I|quT`zC0DEcL?6e>olnngBkualvY6A`m*aPwi9;N6]m'-rExd`^##CS#BStfV0!8g&J`<F1<oEpDf_CU(#*nTR~iwTY9(e|y*FxE^Xi$Y![0,Q19k/M.$r|528AhM+~)x)g#o>h^ZFj`^~PV?C(Js/XI6PrV<nb{OQv6^/<H|xxEW|76(o,cFThVnP&91O9^*X$?[vv!qIKqL0;%nhAfH$%FnV}$`+l<q>w#<P<9>^1*JK7lh_A@q7Wy#o=MO;C~{S,[*Is>qY~GK7.W^>`6rwDI/F9jq(N`2eLu=rTU(3LpO=Mr|l@eyy*46,AFyqo-)7PxuJ0njy{0^-g;}xIZb_~dckVX=WYfRHL7av)*4t0sTDB,,U?_Po)H1iX!Bn2(mwIg6OqFAYW-I{9Qd!{=m!?IH|L`xs-l+5@WWh_Wy1:bb,mb~dNkc=fFV%rklko5<fCfy*@VUm_Z*w|{Y~~CcgIRC0n<5;6d0dcQWFY2-*j7$~bW~D7b4)CII:$$}![&=6to>^7XRRR#[#%#Bol*~a!:bj%ZovN4a$Iu2`YaSJ(y8U#*by|-YSP>[&?q,fN`4hlI=D1f2Q7F/:?;Tau)Ub>1L;w#uauH0zp<Jj6~GY@_:5HfuX$MzUXb.Y)s3C!A@7>aG5Yh?Xs@MlCA%"
RL,CL,ML,NSW,WM,WNB=6214,5974,4631,2048,3396212,3
BWC,TGTC,BPR,GW,CT=1395255537696,64,233489716147583165325687552,20196180429367767,"78.670292152763"
CS18,PRS,OVE=13200,87113400,"-73"
TAU,OVHI="67.703902","67.700293"
PS,WS,AS="2b15488887b2f491ae3495f15fd6103adc5dce438c5bd8b3fdaf01fdc68928f0","ea058c879103a0cc544a527c03ced16affd1ac694f7535c47c8ee4e4ebc3460b","7ada456fc5aff346f74608cf0d27f19a80b9ff5fb78746bc48709a1b33d5435e"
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
 assert len(rb)==NSW*WNB and len(adv)==240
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
 core,da16=adv[:176],struct.unpack("<16I",adv[176:])
 w64=struct.unpack("<22Q",core)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 seen=set();p16_ok=1
 for da in da16:
  db=(da-0x00200000)&M32
  if (da&0x001fffff)!=(db&0x001fffff): p16_ok=0
  for d in (da,db):
   if d in seen: p16_ok=0
   seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
   ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(maj(al,ar16,ar15)-maj(al,al16,al15))&M32;dt=0x18+ds1+dch
   if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000: p16_ok=0
 s18_ok=int(p16_ok and len(seen)==32 and ((0x80000040+0x18+ds10+dch0)&M32)==0 and ((0x18+ds10+dch0+dmj0)&M32)==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a0=Fr(43908997970958825,1<<123);p5a0_d=D(p5a0.numerator)/D(p5a0.denominator)
 tok=int(str((-(p5a0_d.ln()/ln2)).quantize(D("1e-6"),rounding=RC))=="67.714634" and D(TAU)<=D("67.714634"))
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
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_p16_ok":p16_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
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
