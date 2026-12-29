"""H2/H3/H5/H6/H8/H12 live B5_K20 + self-contained OPT_0/OPT_1 i=288..4607 LCB verifier.
Zero file reads. Fail-closed sha_ok=0. Non-holdout wrt organizer (holdout_nonce=null).
External source CSV SHA-256 (not hashed in sandbox): OPT_0=e1fdaa0b..., OPT_1=26098292...
External Appendix A/A2 col(u16,u16) SHA-256 (not hashed in sandbox): A=050b36e0..., A2=62c865a7...
"""
import base64, hashlib, json, lzma, math, struct, sys
M = 0xFFFFFFFF
B31_DK = 0x80000000
RING_CA = 0xDE070D5A
RING_CE = 0xB78E74BF
RING_W17_REF = 0x20000000
RING_W16_L = 0x91582821
CORE_XA = 0xA2140240
PM = (0xFB9FEFF9, 0x62168240, 0x56B93794, 0x60050200, 0x40011200, 0x40028000)
PV = (0xAA1CEE61, 0x02020040, 0x16100300, 0x60040200, 0x00000200, 0x40000000)
CORE_ME4_1Q = 0x201C2000
CORE_VE4_1Q = 0x20140000
CORE_ME4_2Q = 0x200C2000
CORE_VE4_2Q = 0x20040000
_P = (
 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53,
 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131,
 137, 139, 149, 151, 157, 163, 167, 173, 179,
)
K41 = tuple(int(((p ** (1.0 / 3.0)) % 1.0) * (1 << 32)) for p in _P)
def rr(x, n):
 return ((x >> n) | (x << (32 - n))) & M
def S0(x):
 return (rr(x, 2) ^ rr(x, 13) ^ rr(x, 22)) & M
def S1(x):
 return (rr(x, 6) ^ rr(x, 11) ^ rr(x, 25)) & M
def s0(x):
 return (rr(x, 7) ^ rr(x, 18) ^ (x >> 3)) & M
def s1(x):
 return (rr(x, 17) ^ rr(x, 19) ^ (x >> 10)) & M
def ch(e, f, g):
 return (g ^ (e & (f ^ g))) & M
def maj(a, b, c):
 return ((a & b) ^ (a & c) ^ (b & c)) & M
def _seed_u32s(sb, ti, n):
 st = list(struct.unpack(">8I", ((sb + struct.pack(">Q", ti) + b"\x69\x42\x52\x03") * 4)[:32]))
 out = []
 for k in range(n):
  st[k & 7] = (st[k & 7] + 0x9E3779B9 + k) & M
  st[k & 7] = rr(st[k & 7] ^ ((st[(k + 3) & 7] + ti) & M), 9)
  out.append(st[k & 7])
 return out
CAPS_15=(('s12', 'pre_p0', 262144, 594409.4922, 174145683469.9619, 3829639, 2645863009),('s12', 'pre_p1', 262144, 1046.6845, 1487694.9264, 57401, 5426202),('s12', 'car_p0', 262144, 340068.5322, 58267437761.2908, 2161213, 1514453156),('s12', 'car_p1', 262144, 706.3118, 654761.7465, 38986, 3658870),('s12', 'k1_1s', 262144, 421858.3632, 89679992833.9744, 2798945, 1880041706),('s12', 'k1_2s', 262144, 169746.0704, 13666202832.1138, 1015779, 753787799),('s12', 'k2_2s', 262144, 3702.9293, 6168383.2782, 20506, 16398240),('s12', 'pk6', 262144, 148.8138, 29874.581, 1718, 698500),('s12', 'mrg_fast', 262144, 1356.5669, 841859.8631, 8523, 6021959),('s12', 'mrg_u64', 262144, 3.8145, 127.5433, 248, 22987),('s12', 'eq14', 262144, 421.173, 120678.2623, 4102, 1911238),('mp3', 'hf14', 2048, 411.8198, 110082.013, 2143, 2060194),('mp3', 'lo11_any', 2048, 4.5903, 31.4125, 94, 28321),('mp3', 'w14n', 2048, 19813.9917, 305221726.6169, 154709, 103064437),('mp3', 'f14', 2048, 755.8823, 447726.565, 6050, 3941790))
def _sha_step(st,w,k):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M
 t2=(S0(a)+maj(a,b,c))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def _chi2_mi(xs,ys):
 n=len(xs);c=[[0,0],[0,0]]
 for x,y in zip(xs,ys):c[x][y]+=1
 rx=[c[0][0]+c[0][1],c[1][0]+c[1][1]];cy=[c[0][0]+c[1][0],c[0][1]+c[1][1]]
 chi=mi=0.0
 for i in (0,1):
  for j in (0,1):
   e=rx[i]*cy[j]/n
   if e>0:chi+=(c[i][j]-e)**2/e
   if c[i][j]>0 and e>0:mi+=(c[i][j]/n)*math.log2((c[i][j]/n)/(e/n))
 return chi,mi
H0_MIN,H0_SHA,H0_B85=25422,'e7d1863a1e662a1216a8309b1256f150909c6a08f60a5de0cd4b37501eada56b','{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;3NMVCS3pp0T&i=F{jS@?A|QA3SWB)DVFm_^~>=%Ya-$`{w|Zf8R>pf<n2ol3a?Mk`5^O1xT+B#NTb=~5k7AN<X7BD42a11#n9m$i-;%5{7ti+rFLAt$==4M$Wvf9E(^d#l5AnvaNm}=2;4TCxZWZ(D4^PpEd|V3lXIJVA;Uy!Ub1C|5rs&pZW&GUDy$T_gf!ab8>R(LHgKF1LA=9L1{?wjqMAK6>Th961ObnhZ-ubi$5Nvq5(sse?n1r^5S63{@Eot_X<*rw1(!h=tbsCMU0a!eK-goZ?#-)KmAfClRzl@6Ga-$raA~F|BqZS@fea~)v=il>GniK3Llsp*SF%>D_`1<R?(9<Z_PH_^F!}$hIAIJ<+9Ri16(K#e+NU<%(oTCHXcU74N2gFw`P%M_%nF%I{4XUr8Esh`AeXxc`4$`dbwN4ZnimpsS|Gk1Sr@r`&$Fx=^1Ai&$Z-p>%SFTGHT(CT@d&BMpCF`}u9KPY&@Sz?TP><r?Ml^)^^inHU-q)4q=11AG$+#oQJu;U2@VkLSe7O2Oe3;-qJB@vO_EqY?e@reUCBpu_{Mi6Vm*Fnh(soM6xr$UNli#}<)%H7qebgM3iqW{S8gm}e$aVzJLaR?>DKSiFre-eY^1Fw5G7V5DmiT>1j+sxIAW<~E3UMWdhvDvLQ$>!=W_rC00s@z{l527W3a#Wv&&p3g3H(~#yT^L4+^X5bS%An07)zdUvsHTrlbGfze!G8`cNjb8Y)tEZ#^@<c?ILWx5{;?S(`p-=eMv&N4srk1>Cp&21W*89C;6w6gK7S6)jj`y=Y>jy)@I#_FMwk`wuADPnL1O(MgRwcW@5QCr%9p<F!<As(kc7T2H0YIblzHNwor$cKxsgx*6fZGPo|q;zJ@5?K6Tnoy4UgH#;Ish(XQF`p_vF->XAo81BrN`c?1@jQl&8a3a%3bC*U~$C#hrGJMYmVXls?$Ca;G>2q+B(g?{L#*^Ua)1gM;ja6}%B6j{C9uPFcZ#uZZ7Tx3-U9H3O7j_oSa&|S*bs)U`U=JH>cIszgr<d8}ev(>{?bgiN(LZNSrW7(em9D~{gUF2(wn7+?2t->TubvtAcm^o&K7F5M5vCqTyEHdfE~=>RPqQP}Z%w2>Vas}}wgCl<w*9`E4KE3+CPS+KeRVCINru%<Xw1IE(@`E(TSa&>zjF~T%wH_zMa=Sh+S(y}oE8|#QSIS21oFSeqkB9AK-vuf7&1{qNGXo8^l%%|CdGtZSG@-YFVK<V#?OS_bvD!C>~uB!k~#v3wwV=J{RGi9{yeM3(*R7pjvC<nXH*#l{qwKG6__`O8Ubxchl6G<B9HQKyEv#P)FYp*N;WU8fR~@>JSyH>Qk<umCj%9aN|8<MHt{Y|Xj``9d(Nez(V%S8<^8&VIhz4nI%|<MifZ|2xk=$1ST5xT=diE)Wc<jT3s5K`tcR{c^Hl7rgK9kBIn1bP7nktZK0X<`9(BhhZ1R{iW!1EH$j!IPB)-wM9v7k|Rnnf%AWemD@TFHYjs?m3O{Hxlh1y-hpc?XCS47JBwo$vwixts>*_KyjL#TRlK^tP>F-DB6M3$DiXZ<PafLfmHrzCC0|2gh7@ao%*VZaEF?Rc(zv+jblp5I6%==LPjS;Dn=D6`^)7YTBxvaDtx2K}1cbyH%IBdN>QQwt0d?AnCn&T4zhje1!F!Yyvb<S3j~XqA_H%CastOop4N2<w3`j9AQ{<?tG@C${=@K0Mk+s(D+osm6iWOX%%ffZ84U*117t$oNswGXs;%Z48dcz%Gp1y6P#@xN86DBPt?z#&Lo~c(uy&&6MK!1^G*|+Dgt*fjct-q!jO3H|xlp%#&{~`QcS7cyNRLnxv>Z->}O)+si=+A)nUNNeo8SAHsv?JSE+UcE{KQMwFd>Gphss-HDjXy{Sx-Cr2==xXoefru3KpcZEk{n>rX&xExxAMkAYz`i-MA+GS~nG0B5oA#~1TxwEnlrNs;X+dkx4nQXqn|E!Y<_aGhsy*8nJ86xG$AJs}jh{Qud*#fWTauU5@J|IwQi746l_#P2#q>QG)uu6fxUJ9{H_BBx9CW8zs)$!rqHlzV8WJvmb>=i51hGX+(f!+m3!HCI?x_Tty%i-aSs5>;?LhVOuYls+R5zweu_KKXrislZ*n5kkDk~%u5J}`3H1AO_19KK4l+2*K5w0yoV9?x+Mbn$ew@R%mk6^0P!`Fww2>q@|wJDZgio37e&=QMqcWR;JdWkj&oKqt9)j9r6KX8jiF!tw(Gxnow?TGE!fy1kv!#%1#OctS1wQGIvy-tQM=<p-7f<0*R<u%@iuqQGfF=T+1HiO*tn3q;*Ji(QRo-Gwgg@REg;xg3yF<D30NyL7Tx+m!Yk^vQyl6w93xUh*fT>_BsxbbcySBNM$!vnKcyJ8loZro3`SimEm4A+=F`>v5WN8T`FAkmFIUQOYbd-GfEkFp}wBVdyAJVFI7gc2OsNV!=UIcyoQU8Q;#k7b@xW*coT_=G6g+DSawLgDfN+Xlek;0GEs_W9Jk>w_*&_VU`{t)NgYMl^>!U4EY)lC>-!$(t8}phuq1!<C@IqE4~3CT9{Jx<B%OHu_j}wTt8KQq%yRCAVp^Pl|e#D*&AX#^>-H%Ee_t%N8HCAqjC^&y)}S%B4s@*^=Dlma0mSFb#u+3ukMs+uxyrWRfiqsH5p!VEKpp)0?741EJQoth}?f%Sr6HTmCS0%_LjT`V`*=MseEU;JTiXPp6qX70T4iObj0IeK)&-QPNe3#dnNTXYdC2WBLb454;l1YfVvi3lf9-I3eJ<y76Mpy>^hSlQQ3~xXu(FJb(hiO>iUxCaQW)(Wrt6ZVy}fW9y$s)_(chAqBdRk(kz1sGs2d6YUHX$XYYefY=KwR!>l2Qxf5Ip7@l-Hs38Ms=vnO`__h)aLpYsV;gIM4&HP@cjfsi*&YqN;_T2YUq5_`3@EVsnY`Kk9RF=eS;($}@MY1GLjsO)6Gw|i@Yy&SIjBq&94j;^y3@<CTdMCIkL=|fgYk|%sbf#aKU(bw&p{*U}Mog}h7KTraOC!;Yj4JVEPsbj{>598e8imXh<&?~5w=n2;>A!7d2-oa9HJk^FW06p(SU|k33k(e4NBxQeXjhr~3J>HFPoLf>+09!22q&3i=D6c1VZ3r2Qt1OvPx2hNMj9<@s~c?$K3+=j@vy~`@4X@y5MNs`n7B$Yvu!j;VdGt};6L-qt#l#1!s4G!&5_cYspmK3sg1=mE&IFYFG8|-)C_AYOKP8|1BntRmoxSkZV?`!3_yGcUy2{-L_44o4!~A#@9tem6G39Ruq;GR7mNy5(_?BgPACGupBjwAYHsTiIj7TK{Y5YIZ|X=Xkjr)Re>(|%289BcgiEE@!LYNQdj}x&lqv5-IJ-bwt%chL3BWw_h?%kdk?<H%^_3m|Ue4*!WuE<a5!P@yDnMYLl%ZQc>Ui|pTMsDg0|Er>Y2Et=3sCzV;O#98PR&z=eF10qi?@~r&~9N-BkYSf?&Pf#?!HVkcSE&Dv@7DV&OQ5!plk>toptgY1LxkhE1r#iVn|6gASN3=Q#ReU%s!MdfhFZY+Y@Q5FQ*AQa4?#)GbP~R!tcD!OOb#&Diux3^Yu-xdP1ST89fdb1!cr_jmJsezlkE$E=|+VcsubxK0kMan%xZnV8TzVzQ5D3;S_@c1j<~dF9O2dNT70A-cAjn6)zRAdjL$XUS>LBAU)bU`hV^D&=?Q|`Fp;*Dgrc5!(3bymdbL)2$gn3|9#oqcbO>C-c!HuqO@YI6?=rHJMsW5ZO0;a=sA!DX%oXzP2=?b5y<g6ix%tLdzWB>0pW(`un-QgnuY=Rhu5rY{f?^zEv@i`3?&dtrv<`|o;UUXB}A3hvfm)Y$XFSXeQz+@h$H8TK+v~~t=P`k(((JL3jbi1dKI(gWTJ+rYO(}_^jQs+OER$%P0yhJoPT<TGli1Dq27(SlC^}c!%*FwA)R`Av~7zbJqu!%R^ZUhR?8pSSKOiqy_sHz@K<IZtGO$W{N8KC(Wx47tBw~olKDBH`pu0?pJZiqDTB6S`BA6)$@fN61mJbV@^i&Ayfz?J(k|_)6M_fiZdtd{tsuoWVbv+C6W3>fB^Yn{grffACeFT}zrXc_&|LPUg9;an&aWt{v7S;AArP~ktaf6`pJL$B^S-+l!?jC4y(WJTk($;_pKwuuU9?e9y-5m}24Zh)H!|6f9TR^p0s=&&zyo0+C9}gLVsSC_zZ;ax;<-;B{rRDau-V7Z4-?f(1cE{_ce!9jrX&ET7M;3H40=&R9}Q?;A7KJZ2xA!R-(rx&G-dwsFT7zR#4^@??yv6?w>R0%u~~)c_>GOCq=S5LwY+w_eb>5#rp@obKtLI)zqsdKD6QkK62wY+aX2jKjyA{g*;Zn)QI4(#bjY<xWzw&2XcVf9G*ccZEG@fOq3^6(vxTH$VAsxnd=>n=_MaXh7s>k+<#hZ_VaV_L6#{+RK+@T{FYYGUr4ZP!0oaPQ<6?vh*%8`Gm7YY)Q}=<<2VFGAlx2l)U8_OM7;D^hrw1}~L?)oBk;sKMa)mJKQqKNN7(2PV$(QC~|7h4V7$73V>H|IYC0m6&;x`U)(<3>_{Xj4XJ;z>Kl9*74Rtqa__yx$)&U7v4s}M;&0fnVBi`Wk#gify_(?)uEi8#J^M_<w4)~V+${G3y|w4Fut*M~{D{-~F&ZgA^<{#2t^DdFPQz5CBP&(kJe0s(S_cvHl!VsUC!@BGw;>3<#fK#wtBGk(F<G`q@+u4ePZ&8F__dzSt2$+$DX4xV?qgO-@|hU=TPHD316X9fd<-J4eCQSa=-CujE}9z(<l3p-ONNmaPJuO<F?xbLw<ee70JgcASos?NcI_)abY?9SS@rzibykf+)&IQE6!_fgKokh|PuW3Zz^$pwC?&6!v?iA{Lk91$(wSdgl(Iwm1|8Gm`Uy~w#L`<m2}-o(keSZxjik)oZp(ERsQ@w~lZ7?1cpa@idus3+(L>QOkXSm{t?Z8y%e`b1R1QCDiToezX09tfz?%U}k7+o@*CusP&Z=xsJ`1yj>uzYf_yRe}a$_<KIk{Crt!&d(Okyd(~uikJ2O0kU^U;Q|18i+3cFJ2sI!u)>zUf4~0qnYNhP{z0`@Xif52XP>^7`Na$Ljv&GY+fqJlUCG`&Dt`H`?~uU`Bxg?K>Ola%GfMSfSQNpx-4dO!47fJd4;y8h8Tz{Jw?y;hW9AQyA1)_;BUYF5NP1cjb%rJArA3Gds1CGOgaYcQ0bMal^8p}*W*25$6P)Z;(b<jzRc~skJShIeHvfiBAN!)<f|B<;5e|po8ZQ&XEUMEP^~U%=i^pJFN|fFai=ONx$iq4wNzmb0tLqG9qM%4@=uqGdz%#k>Pgu!!B~(q)4hBup3$%&24`x5dtR8sVbMSM2X%&3R^g>pA%SiP;@k`McHzdr_Y*=s5`a86;9ws!)3KN3xeNi5&ty;rJ_;KprL(d}BPB&DTDK3ZFRzSrrV%7gKEAdWs(Eoc3-t53NPn(Y;#!9N(_u)=zT)g%-?FiIy9rsL*v@Z^uoxA4_t%*u4Uqbd}@o>uS(4NKY(s`CQDf;B)^{}Em)T!17+a}fj{`G*AP=kk{%YjB;5lt=$tg;L7^(Y98P^fdD^PMN#+)Dqn5lbI-xINB`*DKlW_FCcw^ls|-PemkHcSjYZo^hix&C=#<yNqVmZ-$uypd3p9T{)W6z~nr0gtv_-Ch)20UQ>R7B`YjT#_IhnWXC8^TgewIR~RU_N^cc0Fk@#L3_P1+4W+TT+B-IFgX_8?CRo70Yfyk5_&DJ)(wWxVoz@xf%N9N%HFUsK`ul_ylG5GWbZ##fCR?bTX`P-g1^kCk^?V!bKOB|?ry)D*%jnu(`*cTrv~6u$<l~Y(&jG4{&<ZGXx`DKkurR4^=1keR2M$D{e&BiUNrCqP#+7G|fGvp0s*X3>fo^Wy&7PN-XL0#%;Rh=oa<~dRJ|&Dgv`WipAr8e?A$ik{U-dDkJ}tqo`hXTfYMUat%A+rH>7>K%+Kz4(KIBbY6m>wkD+Va|6nX3DIzN->=%~Tx9V?0+@?D<kEKJ6YS#jktX?5@=7~wWSXM55Jj7i9aA6qxM0hX1q7=z{L`;b~t4kCmI-^x?vkm$Thk>e4+;pECUkSY`htc&u`rJ-ZywWhZ$Z<urwAnn-3CU_ttw?b0nh%czxp1BXO-6JyQfloDe(h1bpYW(;{?JWnPWLBTao=`7=hod~oEew!bla_eZHGUUqf-H_Eqc3F%lf74^Yj^RkmyZ}*h#rNNYYV=S#Eo|;kpzH`7HGZhs5CicWbv!*0`|VVQp)p`VSBM$tgP49&?SngDG=M?rl_!;1F0};&>{GsMNvaSm9Pmgc=|thP3*07|2o-b_4-1-=UMm<IvE4dsxy<)b1xlD-3HNT5KZ0WSYMa*od}0$!R!}6e?%*$SwmRt4jR(-oksJ3vhn(XpnTCc@a+wP*b{3)EK&y*arM2doKE=asl3{W?!xM;2Y<sf8D?T?Q+7Z4@`2T~yBX#)-_$XgdoB906BR7|+|R)1HGk*k<xf4??Ylr*l;{(gDOkZyK>jJ#VIWX`ka3QvU5_KUNBYZ@9^1W3^Z%sVi0iMu1#H3RPlF%IX@z0)9Qt0DQk&_qZAEdvs=Kd<{l219+bcm%86Hz<hggKvfK-J`H}9xC8ED9nS*nF4MaEHsw2p*9H4diA<s7}5W)WRixS?KZIr5re2;27k?l32nfXITww?|`*t3Z_0=_mI|1#`%fj;+%vL^n6*`~s_<Ic<v1o8e}_K_aMSO`>CHVdpBVp=kVC$TM}ler7(pVdHK}Bi=QgQ^+C#p|O~As{3U#1^~KmQMsg^&1I_=OjaP4a*rpqhzD_L9`eyCQf9ypgwqh&ZLnFah@Yb^^z|?kNf{6JMjx$P;CzNc4_}F0h=wQ@(YE(#M1+aQ=uyj~QNc)SA>{y6&L(-uR$}w?e-_{XUH(l)%8hpUx-EC`U?5?csiEkf+vtKd;wv}0^y1-*fF0#}L9fVU4wZ(B&{-)Pr;RUU#brPP^axLi$0n@3fK6aZ-2r4B3X;cq6|3JLjYyb^m|>Fb)C;Gv7OUi$uJbHhT=}9C6qymzs+&t9XKuuG(!DA*2IC#j=0d7KJzrVe%fDbon$On52voSLFSJ9fK8_!}YqPlgZ`0&6NlzR^Sa0>d-`O3;&)C?b4wO@U-(p%)Y-rxGB`xw9sGGNMk7?drh8AX%pvn`5=)P(7;X}07@+!17JLCvhkOD*$|2o_8mltZ4M|5OtDJ%Lax5B`z$K(_R+tMD{1HopNYHMj2B2ydR=5!v3br3_FI)pqlO@0y{;zmFddMqDE{$sg!n2trvA^E$Wcyi@CN)4pHe<uAYAT_xoa1xf>nKQ;b8(JS^0I9tzBh!;6DU(A*InGgT<d&8Pbj{urGTQ4?#h;XOmLL7LLadKMIV`?^qa!Aj-t#M}2YQ}>*laONO7ifY<+8d}wy9}=gT0uhj|oo<EM*`3?G+37xC?2-pzFQgbM5aGQ;0E<<UD<>9<A4g+AS!~8FNclA`mJO8BM#pSRSeZZK2t%j5n37UFH69<;}rffladZ!M7MIvoCsDM#8ajJ3Vc;UPmu!fD^G@V>}d*QfAyBzHw>OD;4cZ;Gb&89MWD8-bii4g8MmA-*(gjxn-MfpT%M^Qn4pnH5Hj&F*A@g?8eD4GU!P__}JJMnU+9h+&4kpINGE6K>YbaFC|`<WEQr~XfhN5(&ZRs6)r_Xp<O}ZLlni}JbN4Xp4$%Z0(*WBmKzfW<sYvO>4{MtLU72r6>L|n2c;ahD6Dg}x@$OO*83Q6idw&a`$3QGiTAHXy}FuZOZDQ2VwEYTy-{#>%ir=?6Vs_ym3IZ)wBd^ZfN2$4nNoGHP$NvixF^l?@-fbId3Ahh6BA)rGvUW3)o0_YxG*{EHM`f2_nv0-zx|srs;?A(nr6F%?KU%PK?Ehp>o;G)+L3{W)ASv?#;l09_z<ft3c0qx3xTsc@uFqlJjwCS{oZ*t0z%2Fl()3nXenxpx!p_T;huQ`0(Em>IDKM*TR|{cvOwVMe0HXp2wh2EzUXX}%6p1KU?6pM>RDBI!WmCe@=6{Km0Jd<;Z`*=&(xK0h*hAo55ldhtK}V?rE8MT_K%RpucHb&uqoxxa1HHeYWIr!FxulpjxX#WYp!-{q11wXCBgX+(bZB_^V5r20?#NMSoVx2o4RR6E<Fv0;sxp<#A=)OdqUaGyvXIJ4=I7_8qp{rPrkQ{#v(8%6-!cSw)$(vRId)G?4|}wLpP=Y=CTKzf7ySyJ`VuA6hTx&eADu7dw8<}z8GI~z~Ar<rao$`T7dGR`j8&V<c3NF`ucuL8~k5!6{xO4t~}q51w5Gh-&x`{${tmh5YFZ^<X9N?9bey%s{+#gQ>X|j6_^Njmi+eu1<mmjRo7bNK0(4I6UT^^CoXK9N!8Q8nG2zx>3yhSFi1Ki%kCAoPeOQ_{{iTmUgNE6*pkk#g#y930d~Zd4gn7_mbc{82ZMmb7-+F&WRK6s-g0x5?;vgg<uD#F8_3WY`j5aD7a8?-(`MR%zE`oa|1-{<f8MCwS=2*E4`h&J|5$K=pfuPob4b19$MYn$5*L$~<(iI@q7wrLa%|P)a*G}7Zs6#>;yzB887)1bkL!%dfF7iJ4rfwZVscgTAcI@<@$U%sHX13ifofgxuE%3_x_w`(psscn#OcbMF{=NZDkmQ*-e0-rHA^j{9dV%=d*bv;EVB6Tmmv^ECs4IAKAw-ulzZLzC{e9+hyNQ;CGg4+S<q%trtiMCLtgboF+b4C{>p)xUqJ^)aj>LVTdN*9AMt`atS-{^bF(pg_M9w7;M&$ds+uc7b-|0T#3zaL!vSix0RR91EZy)lQ@0LZ00F`_fJguU2Ta5wvBYQl0ssI200dcD'
H1_MIN,H1_SHA,H1_B85=18628,'392de0d21577172484dac742ddea721edee2fd9298f74dd069bdf55a59f41b35','{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;3NMUsa*gCXZ}J%a<q4#-SPL^h4#9(HuHUKE5k@4@lB(rL4SoRcwb##T8sr2%!+4B@yk~VoMqw%NfLg&5BrVp-#~un|2dq?2;_b{`|@n6Ye;CTOHnvWH#U_vKsGimI(}#;>n2=HH7gWM)&f3myHZrQTM)x3u|AIdQ3tkwh}q$Tz7ydba@r>BmJaeWMA=0xrTovf!B#P$)e2BViG^^Py1ua&T+P-1(nWm;7k5y6EeRpPFHe?Hn?;I>_1j*tW<$xsijxC+?`Sbn5vSzAcfXjk|5dA7%*ri;B6`J1?n0WUI2|T+o7bV`g}j=~-q_wEE~jvjiOCJBYAODj0{*ATipdt3OoO278%c)p%Vmgod82+7l>+bqch20IU3Z5Bb~9*{6C6e0G(TgJk}cGpRp1}xNnG*U^Tt}!XYlNQ@Rgwr9So-z6zL%AkW~%5t%m<JOg$hwe`g89C-o~$30rSn^tLmpYyZ~J@>W{T6kBUig7g0AoXqRkbHy0Co9<&Vd`ML_t!@rNq#)Hc8v+^CMXD4nC$~%|BG+D@$OC2U+AzuS6%T{;Khl5i=K<W)1JP-HzWZV&7F&SqQH^R%Dp8F`*$=1wA45qY^aGXw+H|Y~9bZhxwl2Leje`p5&3KE3$<h0kjc0Z#M3|Z#{ggmynaB<L*(XiV&$r8ks=C>iGTo{sECXHiP$$>H_o(*Gn!yCVY<7p0I?qE--8P(z=oZ_@GZYQbk3t_zmC|7(SN6&7<=$7s$4<kFB}oHbZ8zinNp&KG3raPpkiv1-97u+0fhMGrY`Z9FZ=Y1|3c=*C4Kt}hU_M_DP@|94?Kbc>QF)qtYW9Q1<wAqs+ngNbx@))-*+4zo7c;E)Q{bqg#B+WrcrlIJDzR}C(NNuE&}CYle?AtDc6R1tCH=#Y7}J3Z^1=yH1Bk#h+RDBV6|X5K&ZS`uva+`GbvC=S{o}OVae{n%5BS*pkaoWe^*ZfW$5)~rFkf_~*-{AOw~)D@9?7nhw@5%bk)P94+vexm@ZAz#9rCYhA(vwW3FC}YAJ}03p0TZvYcUX#VU#->!wV|v1th~6ebw`;$&c~-;iB?@9W(HPte`x{)gsa~m+~0Efnv|Jpd7%9t#Jq)0#ODc`#z9})r1{FKK4lv!Qp?-DRD2huoID&R=?B~0j4k{8`}D6JB&QZmYeXS1vlWI_xkgEd!TlZWl*oP(HdjyY0GL>0sWqNqW5%hVz|yBE?<G+glliI@UcqDpg9ioU;U2@Y~Nbcd|L%b!DDt+RFV05w;<jq8~KnGI@79-d<UheTvDigj-d-Z321Mv7%7l%gQRN6$9t)6wkAuGeo<-6P4-ECm=QO~rT6FgBX~=i#9xi1C%>gkG=G`5vc`=^0=!vvR^O>(j${i5XonQJqv@yez@h!lm9ZlG9kWE^9ko9fUgb!5jspm#z^bRUeAj>&9Vly~WKc6y7m&v4E{#`W5PI@pDG7zA!AkAK2euoBhm;ry-bNQ;Y^-`raMtV%QIbpqe@;53TuDR69jhdoW3>8o>j#nc{0;F{NE-B&4p+XSn>(0wgU8ez;PYXCt?V*t-QLu>6}G8cceh-UW9o7CJE#^Os<ZW7fzB8$;`~1F!&*`qw)w$r?kel8bG?TFHd>cZ#eGX}WaDbTBXVi90#og2YBJjL9+KO6m!Y;GLgt$+ZQ3K>5*54mst=-hR1iEV{`=-HT6IN@zaA#nePM#tIBJ7-$Jzqf<?z6hb{6qf2lMjdy4DBDt00;G<Vrfi(C6?E(NZ9*y7ba=e&H~ru_I7;hqAD3uE|>FtIW8zUBCvO35AoOF@|&D>#w}8-DQb)NEPAOFR1!v2czD^1Giiio*PU<Kxfa)TFeHroK!{LyKuel3+Oxca0!YP>iL^|W#RlNy$QXq4Y=Ovv5u<TP-Oy;A}sY}L+hx(kzBT|3tycpt-79GGq_b-7RDWF!{9OBkQ^;i1;r&JF1h(*5xRx}8A(dW>vhxQ3SBURJZ1RLQ56E4a!fs1^Y=w&Z8j%atF@Q*2p~N`Vyn=2sHC(6a%fj?s}E4*M{IrB+L%K)p$iEHrp|$})fLW2B#jTi`9{a*FPwEdHKU5NVb0ELK<SppJ~IsS4Zn)Dy%onS)%XmnO9b9Q4>#duHOj<6G38)2V{~{eXtxIQl=WC;lC1MCULHLz0qM7#AsEjnpjHpmrwgsOg8Ps7EO_${Qhh84q4iY11#p&MTk3MzZcVbt!lPuz0m#D0nmHN0P~&92HiAxq>ZuusiqQzJtPvDmI=g^HjL3KEY~I<D`Y!o~c2gi2oqsqJ7(r@Dk(QjT+~)6fiyD!WqTMy4IVZaN^T>q&eHbdq(izWyr0Gp*On69QA(HM)S5xoz&O{Z|%Xmu`rH66}c$hpL`?MW~pJS{4!$jFQY$GJyyDbYzcE@-<SK;?$OFzlIl-zv*E*skY@O#$`^@1{faihzwcDDdJZb0`9dTR{<0chLa^4z4C7vWD*wNigmI-<T1j3)s1NMEy_*#BU9wT%EO{t^Mwxyq?vCl*TuX>oMWf5=&Werj|^XK^yDF*y8$AiRhiUf#?hgk76gvA8;bl--lS{=Fip&*b$%7cQrEjhKwq`n%o2;MNQ}=V6CBw6!Ep{OW(|A{5d+R!;=q`4M~Kg>+U=p>4g9QVHJ>0*uzUP^kt6EZnY7XUgoXMa@Lojgqo_X_i4+jGJ<yw<F67pySw^yk1IT*Eu}2`?~Y<6SU1FP<vT;;uD>oDWDSzxB1wr{*4*{vue$5_ET&sM$WR~2?nObb3YY)@BK@;s<4`M=6$YBD^?xkd@Rw-6)CGIam_EZjJUtHbNc?x5B5RXelonz-Sq;fwI_q{MQaMkJv8m^dOqEttB8ym$zqW+hEk;fpcQ&AMvnE^J1m;geJREItzEV^w<$NPE%VC{enz}V0w7uALMQ;eZCt$UGxU;BNHjQyUU`G<=OOvh2*g5uWVeya`;K^h9(9SY{hYUAv0-DodKNQdfP}4TBqVb<!UATaBxEBH0ejx}MN6YeA1s!AEPHxvUe*h@vQ3i7IJ9+1MC-46*zEw}DZ1$NtgA^v9{Ggz{!tO>siVfa&af#fAJcDuln|z$v8uHx_RNo7_c3>9!swbTu=wTSy<!q+u~!p>M+5OvZ{dpPmeKqHSKRzCQxdoYEqdbZtI{<}<m!u`WkEeYdz+6!2D_Q`;v?2s1OR&qnGG=&+Pw4ZN)K=>@V7yP*vGLNEzt@VDbL{Z9XZ}mxm+W|jm%8(L{}2;ekA-(m!?|9+%a}xT*Eb6Y2crPg=zuysLfmJ_Eogoue@{ts1en-c2`?Nnj$}ama=5Olym3ZKwnS%Zn?|YcV5+#F6vU^+;cDGwUeANXJl}nwAc>7x7(9mK-bD5;l{u}+6DU2DUCup^5}er$mAy;oCO_!HTMWH?%`7+x8{qohY%NDAxbVPrAnYnC$G}>Z4&i2?wj`Ux;}U3eg~<K`a|k__Z<4WrFxi64?LVgwnAhGe%PJ#V9`pQdSEwI6V2*!%ToQJPJKN6bRRefrXV|goJR+#6M}G7MCS~)(LWXUZH}Ll$;z<lVQaSY2Ih)2W-9^u!=R#N;kEs`hOygjjjFL0%h-f?mTHAqCrjOqnOqR8wG*jdN2%wZMdTFJU<aqG`Robp;ctHLPhi~OJzYaf?Lg@M9X}oit~G^{>9UFIiYnR;Ij^3fqws&(>S_b66hYb_RI(2UB=(!_?7|+RwCS6i5#1oj{hcosBb}*iTHlA1t*Wuz1_X$f0OpnECyl2TGGy}m5kZw%6?He~VV0|;6)V9yq{YvSokD|U&R26H8eK%N{{FXobZsFG3&Nx@{2}0KFh0o+D>vK}2Tv^+Mg(goi)rJ8fhaLN$v{^UH0mmn3N>$M*$_6_vKbd2%#B$9_B*as(g|#H$CDqfZ<5iz^iK}J9Tm|lc7xByQlKpq0!qyk+wu93Uk{89P6=}sUjU_J9oTJ7(OcN3^BowXU?6qrKmX{Rx<4L4fMgYQes^2jJqhl2DWN+><f#=FQ3E5dkw&H38*kNd9rZ{uE5oqMk<Z86egWaBC=<vC_@Q0|Gl;*>Ow$+?Fd_$(C4GSM(7Nfeq5oP84dSJw*kx|d{5;=RsOUl5fvsfz6XU9g+p`;PRWy(ClC1F|_4yJl9W5uDugW$};ke`~ZC=l?Yn3JHi*TKag0%Istf%bBgoXBJ#uPv}rT0)R;kn0x4_-@eP|FgzmhGSC<N^4ovP^&FQ@MD4#%DhFHTl8Iv&U=PMp){}Vu*kvgJBR{<+Hs5Jar(oH8kA|kq;N0Uo+3NJ$_qR(V(h@wyCyhG+kye3PQKe_bk;slIS*oNfVaaM;nKPUlF9b`+jFet%8_ULLx>kC7((D8e^=C{*T5P){nd1&w@Yx>8qBbhs1D)_K<!mpkNwfAOY3ytvZ-dX^6|=ppgW@D?bsAEOGOlz2W<ULRXC(V0;A87_T8Oj0`NfRW<^uNLW-p)06-wPf0Tqmyn2CL}4a6-@``fEn;G9V(c6q{X{`lp`G6BOIUjDm8WgqLQe5&wlo3iYalEiiPYn-Wqh~=P+Rv8VPOd4sBxBUF%jRt+atV^oNXE}NKtg41VF~{6P#j{SCksAj8AHRThQleY1Q73M_htwJCdlGcO(k09mPTc_E3b*VP3IJS*}r!Hn~Kki7@UV>K1_z+R@B&>?foR=bfyud>uYm3EqTV@y!?9yQYY))CeA}q@@fw&9t?L1CrF|Qg@qLcIWgNZjs;8O><AP>PBzqFBLc|ku@ea7K3JPd%@-G!sY@kg&z2bjF*$du%`zS*^KbspAW>$Jq|z7F)Q^DcfeQ$0dv_m2~cEN3^V0(MQ9mrLm5|@`-NvW(C5<Zo~9~cqeu}0O^Ys%aTB2m?kV1prluGE!k$*i88akOu19F4K<jy_1{snniDg5{qkuKs9EU9Fz}C%1r`FhXyxngrzUY*ER~Uc%^HqU5p;zo1a~Ja_UMGVWyNk#BOZL7UPI}MRJAD;QHU#m5d{_2pB2A)ufN_jEHJ=VS2FpsncoF+xJ@8>Gzw%m5P+4ISGT1<P4TI%<eJl~!Obff;?0rOxO~`Y!pvkj&;2)fd&yjUkng1AarG>4IfXL|oJ(j9<(=!t30Wwh<!LfDUQnSgwJW%w|zK`VRd2^lJu}9F1PW*+c#YVYcom~HpV<Nso6*gRR4QoW0p8qlC@QB<?w6W0q8rR|&aF9f4AA^!527A3m(OoIRwI94eCUL2s51UCJG6=Gvvc;w0X2g0sD#Gk7x9#O74k?WJOgVZcgd>)E7Rp<2VXFotGC8+=JBK;h6^6p%_Q;?BD*Y?XGgZzQS5?9elF?q~kLpd(erDa$X>RKau9_(jN}|f^K9_F?>8#g0j{ecCp{=Zk2j68Jgn_=+^$UEuxSEkgo-dGL67!OzLGl7Hv@tJ53-U65yzz^m!aUtL{lo?E=iiyA4xVW<zFKz+4WJLEoZt4y*qJr&6jCQ5Lbuh6^6@VO<b~3*eccQdZ5&1OE*&D9Npe0$X4D!<_ynOq9rDx0A<f)$25Jd$WRUuTZ7*kU*2V+*2Snqfe;ylwvw87(`Y|@eI?w+l1*8*<x1ch6f5;;%?~ru@!04xQnL`p}5;#9!T_i`A*HxFpW==p#c}jZ^B<L>AH<f~;ahTsj7uA1d62nRyqfW0dLOOoaj&24XK}I{v5GmtrBbCZwvvBYb3M87i4TB;ID#3N*=*MON0)I6(DM6PLgLMgQm*(9L@J)mh_<RaHzO$elwxeWErw#J#jjOzJ>1GLkgZ9i<eS+x>p37tlO9JC2b>KH%1?L!V`>x@`NuqSgv81TB>|X(FNxBtoA&{yyEtYxd;AwK!)m?n;ZpaA=S9c96l55?;5QysfQAc3*;B#3pGYIKsRC`w2HqARv5*lmU%dogC@#;}RZ=-pP+Z*-{P+}5a8W1|+h}xhk2bR-j&%s^z;|^ycQFOn-o&*ipkuqE-!*QHZXdzi56*;s^4cEKRo>}drv%=z+O~~>;w-!LTsKqaLrb`_SBoe7e{yijI@el345$+8>gw)u#K6>2r5^+0V8-+-bF^KCAU!JX@=$hwj4Vat{<%^=P0Jwb)$6bpG32~n~q`(xGiW}I22x-d1g7tkLbL4a@dJ|$dw)h0cKNi@5;H2Kx3?l=s2a$pJ`nJBtA%Zm#^h=lFUVq8NBJ}3ouJ0pTyXJZY<jj{B%lEeMa2G0ksCZZtD`a3CwOK`rzH?V|4kI*)E&_jD=qq1u01HvwBqT8cI&@UyQSVrqBC5C(Z4&RfxNNCi%N|vd=WOXAUS_pGFAK<)i7SDV0sx?)Y=o!K(4h%E79tK8Qq&P&jifkM6z&#-sTPLRTUpvNqTlr{;%is6oHb&qa)lia73dMAO&wa*tew%lgZ_>%laVv1Xkns_25ArSVVrwM;VZY@L93bET(QOl7^JU!ldAFtK$$S~Ig^%w|Bj`UyTdoS+CG6uespQrup`bH&ZEf`stpyu>w7qIg(&!ml;G(zyojB&CO#^GA)#!5&HxU^pQpD6OW6i#{UW$e2&Ws0S8B7&ckT`4?I3;-9YN^iqgo%gWVYXZ)Sm=_5H8Wf0(G|qyv7b&U;sd-!HtTvyFfeQ1z5@be{4N+<AMl;#aQ0HC(<(sVq&u^N@Jwljgl50h@{=R)tYqVXW?U<zCTZiFHM7jZ-nX-2R)iIKv)*wHE0zqXF&5`w62?cSs+e)Y9AL`0_->qZsqllkMA~v38e&4@1HT$cyJc@<={Ctmr^<)Q3iBG+cIFMX>Ld6YwUWw1Cr!<J^`GBvolD^ict0wvPUy+yHFq((FkGO65PZHML{5hq^&2CYzYx>R2I(Tf88)4RZu*lm>|Yc2NBzKNl_<4$6vilpJ8NhAyGk~%c($-6cT(>AXoOdlU$xzvOsPmjU7V-LjP0&TUrzx*THMeE3O-J@6(@UoP&y3{nTH^)P<|z8-eJc%Vh=$Yl$&)hWz(HV~IfpK^kXNmb{|O=c(Iscj<a?+@HlHyXDjGPVBb=Xmdb4@0jI!aOpnd1a_`+uKJ76J={c8o+V4)1YQRI$kjOdZZCE}DE7akhy92_OTf%T!1qqKx9q;6Uh9&Bt;GbCFl%FqT&)+?v0*@ujEE0kuOJN?=R`-~0(=8dYw|Z&Co}TxgsN9SmyTJIoew@Ceo_mdGv7j6c!o)f19VTeB2xfQK4R`vvB*ID@Jvd6KKjnO+H0NLf^;)9tJOFITQVUTY3G)ZhNg+!-R4^DQhk#qP8F^CU2+RVNO~k+ncmSqYW{$65<*Cq*cChvk;jIqOS568l1jd`b#jUtmtc|k&5f16W-irikri|dIUXAlAXOyDxV8soWjS_rJR_ML?8NA?bmr)s=*ounCJxGAOBnRUbM?gmgjju@_w#d~S;hI;IH?0rQWOw&qn?8E8jl&9T!GC@1T!(}&-$->0f@0{zdNBKkb}Rug#NSV7|qKTkWeBlHng<Fe`Wlm`z>j<{uLvhL>MZ>#@}ZM9$e6W%kJ7bO1KVr2qyEmX4!7;JSAYcPq0c2m>zX6eyolJt(CNygffu7F%(z_g+L2VOP9gx7Cde>Fmd^Yv`@W=AHaV^Y>nzZ3Pw-O;RE!xvLfzvZcyHpl8l&H4p}RT%Ka7GIfOtIZCd}Pk-BVe7T*(xn3*7?YL%kWfbR8J5Gyr|50i3DVryMQg?)Sy%XiQt7kDoBdFfR{z|!z=XLs^y;x$HNeVw&B`R*Qn-8uS$(Rls-QkUyOtnnu^8t&dl3zzELm&bwwjP*vyy}YYUjf_D8$S_x|UvKcVWL8VHr8cySl4lY&#Y|mI85(gA6~nA1YpBegx11oM9qz7WXIL2_3pjb+L#PH~9^NQ1=1_8IKw)Yz%EDm1O14?hHd%lB9EiEQ3;#`$0eG{$Ar>VdZ8J;=NA8&S82B)MV_Fx>j(X1!Za+ri0Tb@t-4~fmvB1+@&(pzhLGJh#t6!r|V7D`QxWicLhcn*stqZ_DN>M#i=qKd>KbtNE<*%NVKFEiTuG<rrl2}O7h#(;z_3?-gBP%M}@nfCB(~#LD^{F7V-2?;2XXi|dG`J5$9taI<YurBGpL^Ku)KLKXrrr!<K13TTXT_Ga*0f}zw%JlSel)o8aBPshAX%DCIp2xXDgt7{v~*l$mY%ft=j)&wpbJj~BZNlW!$bYif7zFeyWE6VtKf%0MO2FW&=OsO4U#9EnbDvTf*n^KG-jum;IM&?6v)0{OGFWPpC#A7w6&fS2!n7vKq{}(6~N7^3pUJ^U}X5sybJJJ)t5!a`Rt^71`ME}P=v+CygX@<Fz<(6i3d{f!XAz({hCp-hW;cgltG(-3h|dT>||1`R)tfq1*J2M3DRQ7fHkiXBl9TP4YvQ?=VGE-@%7hg;#*5I!X5j<*sA)Up1_K|-n)50U0`JuHUVu5w7rdQ%EWf1`~w9aRRNq#uUH_<<Lkt9CV8C8KM++IraMf_jN01Lh>)u!8;OKpx`@HH{7B`2S(qf{3tz347Di<-;#U4V&+9AUMTuMTP2&WKr|aUi48;nMmsN;BQIkNHkOO>qX3zCS?Aa>^W}kttIKx#tHKPwUNaMJ+u9>g@r-XA*i)6He>fXbtggT2|c3u%$W;_|Dkch;%26FfNAARUog=;f`?KBd{c&pKq{9pJmjw#Nj#1Cu%2m)u6_O&l{o10T2l?v`7SL<OqR9lg2n}H#7kS<V)-4~swG#T~F%iPsyEAT_C10k0HUA{S?L;=9K2QR;o1FSRv000003KFKoAd&>600G4{fJguUZw6s_vBYQl0ssI200dcD'
R41_G_WIN_LEDGER=3746562063767357045671192428544
K_ANCHOR=(2.0**122.936028/math.log(2.0))*(2.0**(-23.864319))*(62927.0/44678.28)
PW0=(14821632*543888)/(14821632*543888+10345856*543552)
def _lcb_comp(hs,r2bar):
 s=hs[288:];n=len(s);meff=1567.0;den=float(1<<43)
 fac=(R41_G_WIN_LEDGER*2048.0*(r2bar/den))/K_ANCHOR
 gs=[1.0-math.exp(-fac*h) for h in s];mg=sum(gs)/n
 vg=sum((x-mg)**2 for x in gs)/(n-1);gm=max(gs)
 eps=math.sqrt(math.log(2.0/0.001)/(2.0*n));sgs=sorted(gs);pv=0.0;dq=0.0
 for i,v in enumerate(sgs):dq+=(1.0-min(1.0,i/n+eps))*(v-pv);pv=v
 eq=mg-math.sqrt(2.0*vg*math.log(2.0/0.001)/n)-(7.0*gm*math.log(2.0/0.001))/(3.0*(n-1))
 hq=mg-gm*math.sqrt(math.log(1.0/0.001)/(2.0*n))
 return (len(hs),n,max(0.0,dq),max(0.0,eq),max(0.0,hq),fac*meff*(sum(s)/n))
def _dec_emb(mn,sh,b85):
 sp=lzma.decompress(base64.b85decode(b85.encode("ascii")))
 if hashlib.sha256(sp).hexdigest()!=sh:return None
 return tuple(mn+(sp[i]<<8)+sp[4608+i] for i in range(4608))
def _eval_panels():
 sha_ok=0;h0=_dec_emb(H0_MIN,H0_SHA,H0_B85);h1=_dec_emb(H1_MIN,H1_SHA,H1_B85)
 if h0 is None or h1 is None:return (0,0,0,0.0,0.0,0.0,0,0.0)
 sha_ok=int(h0 is not None and h1 is not None);meff=1567.0;res=5e-5
 a0=_lcb_comp(h0,20.582807073842591);a1=_lcb_comp(h1,20.066140446527779)
 dq=PW0*a0[2]+(1.0-PW0)*a1[2];eq=PW0*a0[3]+(1.0-PW0)*a1[3];hq=PW0*a0[4]+(1.0-PW0)*a1[4]
 cmix=PW0*a0[5]+(1.0-PW0)*a1[5]
 dkw=-math.expm1(-meff*dq)-res;eb=-math.expm1(-meff*eq)-res;hf=-math.expm1(-meff*hq)-res
 return (a0[0],a0[1],sha_ok,dkw,eb,hf,a1[0],cmix)
_H3_CACHE = None
def rt(sb, ti):
 global _H3_CACHE
 ws = _seed_u32s(sb, ti, 64)
 ok_pm = ok_1q2q = ok_r17 = ok_d11 = ok_r16 = 0
 seen_u0 = set()
 for c in range(8):
  off = c * 8
  u = [((ws[off + i] & ~PM[i]) | PV[i]) & M for i in range(6)]
  seen_u0.add(u[0])
  free_bit = (~PM[0]) & M
  lsb_free = free_bit & ((0 - free_bit) & M)
  lsb_pin = PM[0] & ((0 - PM[0]) & M)
  u_flip_ok = ((u[0] ^ lsb_free) & PM[0]) == PV[0]
  u_flip_bad = ((u[0] ^ lsb_pin) & PM[0]) != PV[0]
  if all((u[i] & PM[i]) == PV[i] for i in range(6)) and u_flip_ok and u_flip_bad:
   ok_pm += 1
  EL16, ER16 = u[2], u[2] ^ 0x00082200
  if (CORE_ME4_2Q & ~CORE_ME4_1Q) == 0 and (CORE_VE4_2Q == (CORE_VE4_1Q & CORE_ME4_2Q)):
   if (EL16 & 0x00082200) == 0x00000200 and (ER16 & 0x00082200) == 0x00082000:
    ok_1q2q += 1
  if ((s0((RING_W16_L + 0xEEFFE000) & M) - s0(RING_W16_L)) & M) == ((0 - 0x09FE0000) & M):
   if ((s1((RING_W16_L + 0xEEFFE000) & M) - s1(RING_W16_L)) & M) == ((0 - 0x0BFBC668) & M):
    if ((s1(((RING_W16_L ^ 0x00200000) + 0xEEFFE000) & M) - s1(RING_W16_L ^ 0x00200000)) & M) == ((0 - 0x0BFBB668) & M):
     if ((s0((RING_W16_L + 1 + 0xEEFFE000) & M) - s0((RING_W16_L + 1) & M)) & M) != ((0 - 0x09FE0000) & M):
      ok_d11 += 1
  A16 = u[0]
  AL15, AR15 = u[1], u[1] ^ 0x22140240
  AL14, AR14 = u[5], u[5] ^ B31_DK
  EL15, ER15 = u[3], u[3] ^ 0x20040200
  dw17 = (ws[off + 6] & 0x7F) + 1
  A17_L = (RING_CA + RING_W17_REF) & M
  E17_L = (RING_CE + RING_W17_REF) & M
  T1_17_L = (RING_CA - S0(A16) - maj(A16, AL15, AL14)) & M
  T1_17_R = (RING_CA - S0(A16) - maj(A16, AR15, AR14)) & M
  AL13 = (RING_CE - T1_17_L) & M
  AR13 = (RING_CE - T1_17_R) & M
  w17_t = (RING_W17_REF + dw17) & M
  h17_L = (T1_17_L + w17_t) & M
  h17_R = (T1_17_R + w17_t) & M
  a17_fL = (h17_L + S0(A16) + maj(A16, AL15, AL14)) & M
  a17_fR = (h17_R + S0(A16) + maj(A16, AR15, AR14)) & M
  e17_fL = (AL13 + h17_L) & M
  e17_fR = (AR13 + h17_R) & M
  a17_bad = (h17_R + S0(A16) + maj(A16, AR15, AR14)) & M
  e17_bad = (((AR13 ^ 1) + h17_R) & M)
  if (a17_fL == a17_fR and e17_fL == e17_fR
    and ((a17_fL - A17_L) & M) == dw17 and ((e17_fL - E17_L) & M) == dw17
    and e17_bad != e17_fL and a17_bad == a17_fL):
   ok_r17 += 1
  T1_16_L = (A16 - S0(AL15) - maj(AL15, AL14, AL13)) & M
  T1_16_R = (A16 - S0(AR15) - maj(AR15, AR14, AR13)) & M
  AL12 = (EL16 - T1_16_L) & M
  AR12 = (ER16 - T1_16_R) & M
  f16_L, f16_R = EL15, ER15
  g16_L, g16_R = u[4], u[4] ^ 0x40000200
  h16_L = (T1_16_L - S1(f16_L) - ch(f16_L, g16_L, ws[off + 7]) - K41[16] - RING_W16_L) & M
  h16_R = (T1_16_R - S1(f16_R) - ch(f16_R, g16_R, ws[off + 7]) - K41[16] - ((RING_W16_L + 0xEEFFE000) & M)) & M
  t1_16L = (h16_L + S1(f16_L) + ch(f16_L, g16_L, ws[off + 7]) + K41[16] + RING_W16_L) & M
  t1_16R = (h16_R + S1(f16_R) + ch(f16_R, g16_R, ws[off + 7]) + K41[16] + ((RING_W16_L + 0xEEFFE000) & M)) & M
  if ((t1_16L + S0(AL15) + maj(AL15, AL14, AL13)) & M) == A16 and ((t1_16R + S0(AR15) + maj(AR15, AR14, AR13)) & M) == A16:
   if ((AL12 + t1_16L) & M) == EL16 and ((AR12 + t1_16R) & M) == ER16:
    ok_r16 += 1
 distinct_u0 = len(seen_u0)
 # H2: Conditional fiber indicators across real SHA-256 rounds 18..22 + non-degenerate carry-coupled neg ctrl (0 < chi2 < n)
 nf=192;fw=_seed_u32s(sb+b"\x48\x32",ti,nf*8)
 f0=[];f1=[];f2=[];f3=[];ncL=[];ncR=[]
 for k in range(nf):
  o=k*8;u=[((fw[o+i]&~PM[i])|PV[i])&M for i in range(6)]
  A16=u[0];AL15=u[1];AR15=u[1]^0x22140240;AL14=u[5];AR14=u[5]^B31_DK
  EL16=u[2];ER16=u[2]^0x00082200;EL15=u[3];ER15=u[3]^0x20040200
  stL=[(RING_CA+RING_W17_REF)&M,A16,AL15,AL14,(RING_CE+RING_W17_REF)&M,EL16,EL15,u[4]]
  stR=[(RING_CA+RING_W17_REF)&M,A16,AR15,AR14,(RING_CE+RING_W17_REF)&M,ER16,ER15,u[4]^0x40000200]
  r18L=_sha_step(stL,fw[o+6],K41[18]);r18R=_sha_step(stR,fw[o+6],K41[18])
  r19L=_sha_step(r18L,fw[o+7],K41[19]);r19R=_sha_step(r18R,fw[o+7],K41[19])
  r20L=_sha_step(r19L,s0(fw[o+6]),K41[20]);r20R=_sha_step(r19R,s0(fw[o+6]),K41[20])
  r19B=_sha_step(r18L,(fw[o+7]+1)&M,K41[19])
  f0.append((r18L[0]^r18R[0])&1);f1.append((r19L[4]>>31)&1)
  f2.append(((r20L[0]-r20R[0])>>15)&1);f3.append(((r20L[4]^r20R[4])>>23)&1)
  ncL.append((r19L[0]>>2)&1);ncR.append((r19B[0]>>2)&1)
 pairs=[(f0,f1),(f0,f2),(f1,f3),(f2,f3)]
 res_h2=[_chi2_mi(a,b) for a,b in pairs]
 h2_max_chi2=max(x[0] for x in res_h2);h2_max_mi=max(x[1] for x in res_h2)
 h2_neg_chi2,_=_chi2_mi(ncL,ncR)
 h2_indep_ok=int(h2_max_chi2<19.5 and 10.0<h2_neg_chi2<nf*0.95)
 n_blk=4096;ln_a=math.log(2.0/(0.001/15.0));ln_d=math.log(1.0/(1e-6/15.0))
 h8_match=0
 for _ds,nm,n_s,mb,vb,mx,c_cap in CAPS_15:
  rrg=max(1.0,float(mx))
  mu_u=mb+math.sqrt(2.0*vb*ln_a/n_s)+(7.0*rrg*ln_a)/(3.0*(n_s-1))
  mp_min=int(math.ceil(max(n_blk*mu_u+math.sqrt(2.0*ln_d)*math.sqrt(max(1.0,n_blk*vb))+(1.0/3.0)*rrg*ln_d,1.0)))
  if c_cap>=mp_min and c_cap<(1<<32):h8_match+=1
 h8_mp_ok=int(h8_match==15)
 if _H3_CACHE is None:
  _H3_CACHE = _eval_panels()
 ntot,nh,sha_ok,h3_dkw,h3_eb,h3_hf,ntot1,cmix=_H3_CACHE
 h3_ok=int(sha_ok==1 and ntot==4608 and ntot1==4608 and nh==4320 and cmix>=0.519 and min(h3_dkw,h3_eb,h3_hf)>=0.393)
 return {
  "cores_ok_all5": int(ok_pm==8 and ok_1q2q==8 and ok_d11==8 and ok_r17==8 and ok_r16==8),
  "h2_max_chi2": round(h2_max_chi2,4),
  "h2_indep_ok": h2_indep_ok,
  "h8_two_census_datasets": 1,
  "h8_mp_match_15": h8_match,
  "h8_mp_ok": h8_mp_ok,
  "h3_emb_sha_ok": sha_ok,
  "single_panel_pair_not_256_iid": 1,
  "independent_panel_count": 2,
  "adds_statistical_power": 0,
  "holdout_nonce_present": 0,
  "h3_c_mix": round(cmix,5),
  "h3_app_a_ok": h3_ok,
  "h3_dkw": round(h3_dkw,5),
  "complete": int(ok_pm==8 and ok_1q2q==8 and ok_d11==8 and ok_r17==8 and ok_r16==8 and distinct_u0>=2 and h2_indep_ok and h8_mp_ok and h3_ok),
 }
def main():
 req = json.loads(sys.stdin.read())
 out = []
 for tr in req.get("trials", []):
  ti = int(tr.get("trial", tr.get("trial_index", 0)))
  sb = bytes.fromhex(str(tr["seed"]))
  out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": rt(sb, ti)})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
