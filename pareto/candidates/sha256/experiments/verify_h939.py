"""H939 Hit7_EL8SWAP Arm-C P=16 (K_17=32): 115-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=13200), TAU=-67.703902 b, ov, G_WIN, time_log2, 240B advice + 32-target S17* checks, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="$vz@H#'>v@0DduuUUCz1jWJ5t7@vvtZ|dA1c[%qYV|Zu=2Ey]IPGe/(Y`b)`MLVVRLI{g'wY]aO/Hp'v]BmS%w_QCIRSpk;ns$wZ/#.Mi6?f$3lO%(lSfR98wMb*dlXf`F3@;5>r3Y$PDFE_kg&-72ApRL_<uSn`[=M_IUQQ'rrFRgxx@He1A[3d.]XFjK:r`/#[Sl&3v3nh22P}@?0@r8{QF=#+q`))D#`;,dz[hIrKyEV^3P;>K`[<B0',kFzu`_*Y`l^Z,cd_if>`aCgG5<62F&2}d,^Z]1r<qJ[0Kb:[9umNb(zXV1UwEK:<2Y-M7<AS)W9K5Lj?2=ZWfDQ+-;9p?y$XZpj$PO1c6DX5NaL4[|f@nuDa24+Cn%9Dl`bjG`82e>VxHQ?Lp`LiAa/)0<F@<K#'+J!~qrM_XOEIc!IaQWsgD,gi2sBJ^gYC1}Odd9AeoH}g~*i&|,t%2/KoM3?OHIo;fO~1LhklMDPDqsY,6d|2%.j,<r|k8q0:yXy9&n?{j_?6#14S:H6@#Gw@|GIT,lXqhJN}{KnZKCOh}voB%@.JD)<p|n){>V@TVUj)BBa;pYW`jF^O6m2K9DTeIS9%s1#`HE%OWk{Fb42sblXqRpd}<gy8cV-j5x$8fq7bzE`tO_E,$i#$y't|0LQ~nKu8GS#U$9ZpXn>&|!j[x''u]<8Dig_#}$tH55EKsZlgE%6|mpl;o-o-KfI`Bx3A#r#`d>%S~lFr^jm.q)MkUL}_`=4vX:ve<]MTX?~CNDl!#P~>bMA`J;P?[p{.`F|]&X~y~rS;XsQCa-e/Gz;]z~,wrl+)#XeON?}j0$II`i0gV>@Rmo5tzd4X_Gi7gth1j(w#`2XWVPFI!}T7~X%2?U#AX^hlGum+.R>s]_;1Ew5Ga,KI1a`x%n]13=%4vu^mFXH7gd]2r0w!pqj_q[`a]pH'F#I,+]L,yt@2hrOtO}zmxPGc=Z%^>PZOuT#F(]M9GdXd9A`<>UUmtw))+4K4&upNlf(uWr?yw$IxowV(sX&m_Fume?A7k#Lac!N(^TDTqZG09oIdIV8tHqO_J-%W?o-1OaE;C/D|_tv=72M>_*&[v+H%FEX-6%tO{9-YsY9HmizYNmV#^$Y[Mv<wYy(,ek0!w=NqO>QCH2#ES&b}/3&3y3B8SXbZsd_BsP&@chpGa=n!o{..Cu?M|;nl<coWS7%GekHT4JAz9|Xzd3>'Vg8qKl}XnR[Q4ft8`<BG,Jiv!l+}NMuUcKjD2.W8m8t0gR@J:xFH`#kNATCPs~!~O=wIe1!Z2r+}s]^w,4gOlMJ1GVZ(KXB>bPj,aERZdl1W1XXKTK5vWc~ZsDb:rCC5RY.j$EABsH>,nNbGtkG^Wqct#c<G[o~}O.NNt5@QR#aiHg/D('?u^')WSDMz[k?e/Lz]}ropaPgU]mUXJ?8-?6[*kj@m)u&fkrp[:>S3lWej11~!UAo*bEoB6`qHI-&*m]m.X5aeWLRz>72xbT;>ys1ZveIk(YBc83Hnh`dWvQ^MEk.1M=xje5*n,Wzv;t/c_.9Bx9]U#D:ATKThc3;t]bgeEa4I,{Y>cYG527,hekp:FYzuCsNt~*'/Q7Fvq,qj../?L8!3s[P,4VU7+0Shv.XD'~'I[KAZ97qg:@/g|XgRsM:kzT9D':Q0%]tu6^}}T_98I/U6:}(Gl*ci,:Sr>STfev@[JBo#{}g6{?_1`nGdt5ku1:b;|WYiM-pij%9u:bHbEuYw)}qkwRXE&&*9vi4eI9&A]&P52ssSZpf(!MfTM#@0+}K3{?3@acG6A_]Q'mfrNCVfMLA&ZZ_M`mFHK}D<,SY~Ej$Z[92)Ey[T%s+`hl;Zcy?]EvYXi,/S|71(C|5d/bAkf*=HYq2OLN+)}8x~%pz#h<w6XAR:6N7;PQ<}7d3eYHN'K3>o/t^8pm6~@$LEo>t55kD7>vK7[TT9OT0P}S~9:!g(/`5%u0;p#$.y';I-6^66#GpT!vak'Tb/5x%U#HY7uGM%ioTt.J:gd;`o'!oIvTiuN$1K~M)R7P/;AM+w_o%'_it+U/Lkf42xb/]uh8i3[`xN3{/*!B6NWE=[eFN*+9_tsgh%GrhN6Dd!=@,t-EG,.t2>&){q>p:(]j{RbxQP}k:!A12Ee<19GN3&R?#d~Ov;2:[K.D'sEQmjiWs;n&y%VgA,y{H)v@ZB}${y9c{?8Jo_g:X[2>aUhCp2PCP(NA]7)BV44%q{}{ttj8,l&F|N7,UOQV|N791Fa`7AEJYt$]<~8*t^zbs]mC_A(px2M)f!;fMsjqfl/,SjkHfVds;'5q}lB2~B.+f`XuyM@e5QlHzK8>7e#2RAY{)I<c?&HUSP@5+3R/j}TbnO1x6jC4_yEfdl=G,DJ|A@3C1EoG&.b[E3OY;YF./,>opF+Oc@(fPyh$>$Vaz@>(ul}g1L%1P@|Cb:{Iv-7!me{jC|5>[&B_G81-OC;5/uoc/g:se}kHAJk75G.TGMLG%])kf&i]acT&h>-vg8$=<q?U=t=]J#J]/}M0,n!-]/JC)KGAC(zT0+='btTaWAoH}9GA[,88>A.OwX#ui)*VQP_^zd?4NS1q.K9s{{Fugyb*&F|DY|1{U5$[_g[0kFd@ws`B1SK;s@-?rD^R'('um%6&5f6^-+G}JN!tulPQpoFfrD*E%-:{8={PMv+ikdTi|l/GJ*,t9wRxp,Ca{*L7J{eU?Pm&wFi:k5|GpG?khSW}bI$z9~/p.XvbxC#Mn0{}BU'[K9#H3QT]7{K&p9p~~YGC?NZ)Zf6%4{M3$Fvu:YGYy8m{y;Y49Ym&)z7%_:{!Oh!+p<2Y&A$m>=lo}#a$wW9d5H|if01$3.L26_%U>=aU&G8^?tSu/99*}Ocf_E1dP2Ey&[+?GxN!lyA.0Yrx.yI*kbV4FA[p9X2jM@+],QFQbb+W$7=ukt|%wts^`S:*!W?wQL;mM^k+k0(}UL9auu4^?H5%7=C,A&3DX}p(1:Ob3qi]#32=p4:<ZB^6Lk/#)YJ=dz!,(6KnwxFR^+cc;`dxS'[A/82OrM]2o!rUng{8A1zH@tvOGu#~/8$]5YWtaf&eYj}$J#IKXe+WS`&e$7J1E-~ec%h->g}|G4?nU8cXF.?_4N1j?QR)c@V'6J+U0^VP_a7h&o~br8^0s7]hp4*MfX#}7<yz'+%i2Wh5R9W+Ma4]_?<{x9,m,@-?@Ut9$%1M?Zdpdt[OWwhn&?Kd7rjFUz-rFol?+*UATITpXeP1%%B#NjmU0`>{Xa|8r0K`:b0Eusy5lhcq`=e@qDuFT[]b`<][Y@To|6bWP2fKSzxn3g<)2cnlh['Fv6kPe=hwk]?Zu3[<*,94fMY[,Qe=>}eDGLu6B>}l)Kg]hzX(x=83xfZ@jPPfq.Q~+ZR+RtJ`q8W;b(3.J7Ey|'r)S?<Gk<vu2h91~@%<gPfQLu{/OB9b'ink#:#>L9^+K|ZBZkJ9QS@BmsxudUD!M0hKS2l%%&8T<='//tv^5'$ld=,Qh9`NJc>EvAOH+6IDIxWH2jnhsv`9L|%6`,CJ+_8k]Q5EJ9|sY'XtylJ)i+]g#N1'r-JJ4Yu6f~U7E%,>,KEX0)8OKs/<7/lai?6]?ET>c=61/_A7f7p>*SDMUik6V'4xS`SV92##U_'PDBJ)B<++]D>SrlgAn:gBDPzz$E5UZ:`@N!Bfy59R'XYl~c=3w~,HTio|>PP6LU(7UZo>WK.O{jzshjA,e_ft{7eXuLuogrc3~Py'jK:]!x>zp-h;Y%35J97!E7I][yqS`r*AI(gnX$l@SK{/|a3[I/<Tln[/[E>!3#)<)8koPXkfD%3I`|Vd(;;2),9#*~x9<8J(-hl(VL+mn=Pi!MAGB=-YMY;vB.{EL.O$e0>80M(%M]Z+*O.}}r%OK:{#`J|j~asv}h`fA?h#egAo1Pi@:j*=9d~_iOvW*-RO=tbrVa'`s!z.9'dUe:Gfn-^Ga]=ZYU%s0kqX;YZx&kL%_Gpj3ai%3=[uvm_%t?VO{4`mm<xP%X#KfMSq88$%Ajfo,41KCl94K]!3bB}+D-R04b=YqEQGVvUcn-rHPO9G2wfWFWHam^nz%A7>FKMtZ]4Az3m'C${?1jp+wDHO239a`4+v'kp??y@[IvJv>e0O/o/Y{Y0hxh*nRN3.E][r^]D_Lrl6RvaKtuQbYIDR10^E?j@toq?d%IKg`~{0B6hArBGXvkUA}z+9jq@5F428iq#a)VKMt-BXX)JV{ma>Do&n)-+>k!NFdD1]AZg^XkzV,|vvzt6h2P,<-P%eMfw==%UnIBYxPPFygpha!}!WV'+`b_f-ka1'AxSmLEP|{AmM#xW^%(c=],Ot5|PbF?@Ot-Y8XuujM?%)Xv[(S$R4#E}[&<#,H5qg@)q5{|#%O+Rgd~p^a9_$S|33upv8Tyy7qxo*[X$vSwkWXDOJl:=u!+q|:>O^@zjPe<?-k8~i?-A+w@hdnp7gn{+K>.rgYE3_?uTy_tMKql5lVW-toP>6z,s{(I@rww0i^tggz,o.!jQJTSrn+}Df-{IQiE8U{q1!K]!Qx8x4OpnOj<0/-X!5e!-:qYS}0Fjwsaq(uBPQn}Jy#5oGmw^nrF/X;69K>??B=)N#kkH}lr3lO}:d=)olB]Ef8j#JhJ(WSgFw)X^%/BRs7cD[GLBz;'a[}xSWRuE+v|5L*J49&^ybCxfh({cad%b0#<_n6=kH6HjiH9p|Nt,%uzW}1VVZO@NT4EXOXA(d_BpL;l_Bcy1K#nnBk5C+j[sjj7=EQGRnPc,97$BF`K''.7g95RQl5`~'7^ro!o`Wtp9(K$(FBViKSKs$Q2g>,e6AEy5&pc0F>G(v$-($E97-Gtl=VN0+WD^%;/>Ax][<Ol8-w*gv^*9tv8h)bzDjA:I]7|-dy.DsfMqlme:zsFz(|Y-1+/Bso~PpS:jFfsr[,0%y6BUXRR5OzWUc5L4cMXXs]Rqn,O@}<C'n_eC,PZ]YPxlOt7!}?CuR1i?2H;8GW3K7`RCOKjO`lqbzS6<#$sbG&n'ZWMqL!c0W0AnmgT[Ycqf.<.RfSTa|10;+?tYQI&jm!cXeroIvkp{lu/wRUTRn@!6fi({os#N_L]@e9mJ]LQVNFh^q5fCyi-v$5RkXAYdgeI:2IWdLp%yl'J|9)QX5&ws)%?[;suAw}hs|)0v2#hD/|x*Wos-~}d!##c`g(x3[wHA%@l3J%1uRPhqhHJ`_Vw]4j3svsCaw[{1n{,{AER:ArZk4$%bk}Ic9h)d$<4!FnN64:$[kV21*jjz!Ye2H7DVxUk$sPo4>N!,iG4xcuOvCTG?KTH~[7AUEo^Au68Z.7|U{[Hb>UIk_iH=]|}xTuhu3YX5#Zi]Wl!==?HFlJ^L@Kd'ke}qXXA@<wcB@$s2E&3%+#l#g84Z*2lChdV)i<o0]EB4g=?cb^S$<KL,A0iNJ*GR>UZq^@&*(t?6R/vYGEAcws3=[`N*|--[Y@d'kWSjX%Z/.%ql9/!j84iy+(H4N}h`_iT7!OOqAC[SJ^Q7nJXTvoiY6|.AJX';+Or&]4?q3$'/W4CAJQ8|I]w682&tF,Vytd`9CdGSTsDmW8Jw&Gg?j._PV>1W2=R_#IlDLoj>'aV;`@:H[MsiG.i>Xok8C0wqO4E#4~)z~Vd;WZcOz@AFhW'F7Z)AQ?fC1ty7D}S0,TAeI'$D^un.~H.ve!QDN{Y+LUePs_>mc((by9!#z|G`-*R%3WXw^S9gP976iCW(Uxh4z!/Ik*^jL#%TQ^{r%p2W=ICmlK8v{OE1BQ80%[96&%>ux@i+Wr@z:I`=xyA&Vn`pC:j}dYuhjB6:`hc?E/r78oF6j;@;P5W.4H;S]=a9S.FFwa)ayfEw]a?|d5^5W?0js*^0K4@|mDikOQ'DN/zUV&3tk1yT|FoIQL$t{W_bM,$RCL4Rr!sgxlSb3khDl=mjjAi/Lf]px,A}nh]IEcB%3cgZP>.<;-`p6+(UT)1[K`GjLQC2j$1dkPX<2E8(@3Ql~w?;$8;9[tzp'kWKn%}2UV{>5$O&e*jC-VbDY7zMTBQFys1Io9GM[o)xAN+tk*PO+>[JUV^~!U<g,2<*hT53<'|j&>I]p5@;EecC2>vC+irPbS7aX!q}Rn6Nf7tGf]aKgsFuiTp~^Pd&ns'3|q1C%`-G|jdlU==!{~;zb_j!(p=36W`0'|!EB!kUO1aVLHeYN//BdL,e7Uii{ATwIoQnvmN7|^&SLD9QfSpTuVjz0aJvH}XWiEjyG7DSP12XC/*8lwy@Xv1L!e%V(QDD}0k7[0M]jqTl6570X(l8^pcNAHe/$<$'[C:*f'Mg8vCp~>fZ.reJn5XU(i>k'I+Y(g]E'>G:X=kT9o[!.vfa2gPtdLbb<&5<IVaR:p>+/^Og+Uh$,SWU!a.6/FhtYF:,mPA$uux=-,v4Qzj~3$Ix,:J^aLeRq8&3/D.&d2DyuZJ(1+&M*!-F#G99<ewx|ya$~yf-hEqh$72^5+`V26v{^cF:5+~BRsE)Z*RqfH#g&=:kxL@LfuY(>SnGnb5}8m#wz-h5@oS_e^|+E6V25yo(tY!Azjm)qC&^2C@QO*t=r>:)(6x-.`Pr]Q[J*KHasDvcEoFp_JECc`*!JyBq{o4%%h&-hmmTL@aq6JdmGaq9h%@HOW3ca#j9q|J}hH~5-B/Zc|A2lkm(f*P-5Jy*DZq/tv3q&<BlW@VK-Dwq][FEvnW[Aex&nYh'FHs2y~JY[TN%DMrWQ!;MIhe3'yV~gGk:?3ye&/tVe~dM(]d|#M.c%2df'&;/=?})N6@0NO#.RI/W[olH=ly].WJ?A`}hv?-kr:},t<@V;i]~?cYZ3&`c[)9~~Y(C}}X#o2Igs)SjL&+5;J6xq`8T;Qp|+:^E~4s<QQL'luxLM5tk}!Amh1@?_pdI;s~^:R0X%(:V46`<;eQiXWWm'4!<f`yM#x8HI9BE]O,JCC_9eoG6Z?L1yN~-,8N':j#xc5UK-.Z{OI:$v|.'P(`<_fK&qL$|dj*Yt7nVmu,=/lD~P'<:G^riKmH?ffhYK1`jqWJQ+,gf$zk&k<B:tB0zYd,pydw&C*Md*VLyWJ~1<{}zddCw&tWAXOH95B_7vAZY'eP<_'-!io~K=x~bqb%;j#gt*qdCsyY|WY@f)rGZZJN5+<_k5BYN=!kv()J?<h`-20U]wcfmM^A>P53-xl*d_hP>4O.{xa?A2f).dl%hVvpgt3f8bCR$!r5NVt&(Z=r3Jhuls)oFo>fuz3Fc7T>#x[WEZ??Gye~2|`P+F;NAv8wt0#3B@ox%[LfgPeP6&RXffe'>4}6.fj_E(dtB-y[,5*;FG-_<bMBJ&IbY3S}&@&4AL2xGC>bEci@dF`IY]uVY'eXCU-m'M`^_PB!o]T:0+a_-xb(z4^KQG*Y`gwGF'x2`(hh>*V8MCXqK'}Xx,iY+<x_6!cU0@Nj)5,dCS$mxpBqNik<-+/V`~s7^)Qu9/>>w$7wMkV9VKch+uQ$hZKK]U_Q(R00`Ah-Ofo2!CBl<:Y`u<*)P[f<g]b=4a;(^&[#FD*Q)4U#5L,5Bju-iB;(-DUjf]C@+oG_(+2jIJD#,0`$h}&xHQidJH_WbJuEqelme^o{/]eq/B7reliF/NV|7K@Ac$WBZ7mMeIgAC&s:pwufffQ~qdFI6Z3g[qc3e[z!i.k}hcwqVr,4@)[fL5%ND5@.rJ%gFlL*tl&DfqrhR+2Y_-M?kuG7c1q)b)QN01[r}%%=`5v,c[ReQIu$'E>%q4'Mdup{KGnp^j#A|c->?Hzs4L0~PJ6tFjxOh_7*z4]goozwO!D0BHjBHi3E'WHtX!phdBno^6yTjZE(Z&{36_Y'fS%+=<^gG^h/MUB|ch'T=ZLy7+T5&JzM%9V(1`ZK_|Go1,XeBFza)v"
RL,CL,ML,NSW,WM,WNB=6366,6126,5236,2048,3396212,3
BWC,TGTC,BPR,GW,CT=1518040617872,64,233489716147583165325687552,20196180429367767,"78.791013900683"
CS18,PRS,OVE=13200,87113400,"-73"
TAU,OVHI="67.703902","67.700293"
PS,WS,AS="967a83547e56f0c516b12f69fb2b1cf24b9d0c12a17f8efa42deb2c532c28b0c","ea058c879103a0cc544a527c03ced16affd1ac694f7535c47c8ee4e4ebc3460b","7ada456fc5aff346f74608cf0d27f19a80b9ff5fb78746bc48709a1b33d5435e"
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
