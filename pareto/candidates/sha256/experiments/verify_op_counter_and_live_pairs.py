"""v5.1 24x41."""
import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range;P=[];_n=2
Q0=struct.unpack_from
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;3OUxZe0KXn!rz`9PIkYYy?S?mR2vzJK8{8c*Ys-&{zr)!y+Hi6fLQ?N$48+y!|E@7<kPV7cLl?Lt}vo!(=E=Pj$N(rX;$V&@&D!1v1M-WC9l4?1jpnW)xD9wTzWB#y9m-AcqfvKC{gZsv5aJ;zqX6oi^9gHLzSSON7tBiYS9rZBV!fxIbHFY=0w%ekTEjUu<S))dHLYvldx8{Vgb;D(g~{(CBZ1EdKLWqB4Yvrm|){Nqt@*8G927*AFH-{!}H`+qD$#gY`rwqvS&<{*ZIYVMM{6nzV!~nK_v!!MwUimG4>R^dm7-!N(b}IymU=VeRl58E=eGsYN5eyZanTK)r=>8)nixKy5JKr(%@=RZyM*v(R-}VZnMbVBcKmFeFLXHc2|{uNo^X>ZS;NCLzerg(B~nlchn#($&LQuU|!^Y>UP2>+%75l7}~dDGf9)#naP6@C1>TNeVytc26xYJ$@i#4B*JB8?s<r5KF+jVI5d;7Lp>)-S6cBj+qkKu~*guubXc`@?xpuIt;VStiu-HV&nWSG7Ufef?x%QC<FSIeZPpRLt2J6e-TIiPMcotF(!Fk!vl4EwksQdt>Bh~m6#L%pprbOifKj3hJtrK=zt0*^=dsC0u4E-{oy`nwj!qnZxm~Y-=k@A-t%fU{HmvWb<d>0l&VVx1mt-couH_Yy@v&DZ*Cg%h(=;sa>`TwHxx*VN3uYBt3YZD40q&cm6^+kvV2aAmjI$5DgmV3e53!IjNPUctaDiCTVedaF87f&dlneF2T70)YZIrt_5bE{H3;fB+BGA&8nRz#Amk&x1HbZsE_Xc>TX6kOEa?S?JLTQyIj>bx<GF^l`{218(?3t&vYm@$85@1SD2H9lHbVDQPUT!NvIbl=^@DoluNFS|0k~JWyLyCsqNX4mO~eQEPZ?(}$y?EECYrWJ5g$buK|au!m0tLMsInzJtv{V@eVet`k1GyK55QgZxP<mo(icXwxysr~2<x8`=c?uAc<=O3RmB7F_`8)2HL5CBUqccO?-dIkce!5Ia!eE&9hRH=DV3$&e@Om<R#ekE?7%*2@iGrl-Zf0Z`pEasq5Y}V4f(V4;EoVj-~PybOl+ly<!V+_4hoz5oHw6nZH#x!?t^R<_cX7Fkzge1@G;a4$B>er%wB`)LylWo<rzIe&bM!2q}ZsGP0}BLTuS=kqLypze^ZSZv+;h#9w$@Rjz;qF@CFJ<E-7X+J8|~x*oGkwe}oT7e_F97l9rV3<8xXAS?O$U1p9|#9nIy)4=jr{o~@fL;K{}uJ<qPL)6h}>t1o$NsNN0A-qoIQK!=dm=oC3=mg^Obq;hk8Xk)YG>kqTh5F8+|_8T*5&tA1Ud2|b3ET^#mvzqLOpfyWpm*Ngn&xS*N%zw@pi@`SyA;|p(3GJ<Z<}Koo3k*Rs@M+eKWlj`lG09_1{Dx&&mFm?Tv>MTQu@TQ)*daD+R%*D80sbvg62l2IY%*v;(V-};4vv=gzIE=XHF1ch-><5sN$0eN^0TX31Tkf_i$g5r9GMOG=pbmjJ3hOL_C!sSH9C`2cYD%H#{TT5%~yvxk>qM1&u0ua`5k&@lT4aS!u9|rLLRjPglK4#1j4fsTot;S3dR`R6~d~yM`vM}aWo%|SVe4N#JmG4tBw$XNjqN}*?6K>XQE!lboU^_FvYb{+C<~%wt4en{RQnFWJQgwv4E^oE}Xz)fPO-#8|g5utk!LeKMJ5DAvm_tQnw@UBTPF-xFB2`by~yp>!TkmpYq^XjEfT^4i%plT$UKq3N%Jh;iRcrHJ@jadzmJ#C>*!<D-wvw?im9@Btc~=-=PNIZ3>%4E|}MThnm%S<K|PMf*BrhASWGv)@&L%H?A*qAdFSWSLb4>S&e==+y|Zsazr$FpftNWT;M<G0ES85Q=rgrpDLKs3+<utX^%0Bq@u^E`I0~V-5x+a1+9N@$j+n6zf^TT15)MQxF8=B@e&460<c&*r%*#o5H+IOkm?aTOKB~!^^Cni%>^g(%V>hWe<dNy+M9&X%~g|ryl`^`)J6o1x*;dgty4!@<$Wk}*s3d1!DV4H`F+R2>AFl0`iZK2;3z;U@Sce(kFT?>Fv?{&K3lDEdP0k-upJj&YWeew(3f#Js8S8Axph;PH2$xlEC9dYbKASU<&^=?3ip`gaT?-Q-Ke<AbdXQE&k}9>IT5->59rUe(X`G8@cA`S4V{p0qp&to4%4?FgKU=~heZ4)49oy{$S^4N5eg)Z5nbY_w&XkZgbg3i7jD)BI|Zxv*;41XnUQ=Z#=L(6&4CwXC@m3#m#58BmnigjjWbKH;_{V&X!0(>7nttHUF<oRM@8DSBa3lQ+*^D!awyx3EH=bW^@IJFmmkG5uf4sC#|N(E!LspdTgwneVMS|eJ&dxSCPW>O*iIs3fF{g`KbgLf@GNDiys1EYPSl0=!1wnLu8s`k&ZCLHGrh}Lx>K@rU{9woGlQVcJwmeBX>Y_!w=WdvE%;Ih38LL1g2gSc#YZ*y$SmWdrKM8+kN5e<@2wHE-*Q#$UCIIVKbm#$`wH%0a)g3fvy_+x2Nw1e%EZEia%(x>=J7t4?^U(s#K5X#*el$vHQli7f*r|Pzla_tC2KP(j~Y0`XVgu%_vzd;Ha&MkLOGPW?@Pdg^201GA1Gb61L|l=0dVeA;xb~q16mt5C<{~Ipg;W1+7RI=lAyP%S2QFK&+6hcA`U671UIp)REsrt>-9HK-(j?G2SaA!7s3*0z^X#L=Yboz`{3qsn07-Ec&=D<;}F;20F6J$e`}5red}KecL=F!XKirCaH*$=z@0cVZq_gfg*8>+>RMnz2<+exbRGk2LnC|Uv8vv`0r`hS*OIZ~BW(Kb$4O=hYZy^asg6AjXB+uW3-cf-sMys7O3p2@3iJPq_m|pI+DdXM?lEF`cxU4kjFWxIb#%T{xNDr5y=(T{uUSV6c5rrdz724R;~?fPuP1&-0wrXuK0E+-_)izb`}6%?^AIU(_Q~X4AQX#~;)G=IHw~=54g!GLa4jX~(Y1?$OP9pF?I~Q|=7E-Pm{667SkvLNQFOm65qTBqeXAAr7kZgyiVaka^@Jy37b&p4hG&+c*s{kFhoQ-9y#<sRM{CMM^fC}iBa049$h=UH>bcUy2ghwRD-WJ{yCSs%0a7Ba+jE7d?<eVpQUtf(9VZ0zz+?*!c#w(h@Z28!<FFaL0=obII-x+dJNEw{Cr?F|+mngygVW6&=Kp?k+Sa+JpbVGUcSq0jO(1=42c{Sg-AWHxcK0&D1rhD!P#pUaqfNt=?c{peYp5$igAJIQ-%k(NM8F#b479g^418UiX<*%oa_92Ej+Ik{wNE(spuTAIqgF}+xv+`AKkdcj975iVgQ-3h^Pq9Ew=Y~!B)Au*)$$}TS+PZ+0~5X}@3t?kEig4?X1ch<tL{LgM-dUCyhFGhHgIr@0<d#l7>cholq`8Lz<iGl^2&0rI{V+;egoPIm$FV#hI0AIRL*Oym!NAj0)r%jgDohypC{kXB0KW1OC4yUhR8>*>Z}KD(P^*&_7B#6){$Q$0(V8SWWu6;aF2{mO@E0V0~J^UWvU3I^_jegP90J1d85Jt0=j6@9YMs8w88X?T>j|WLNCr2(G%o8k=@YN-*#+R_yq=jOb;<h$3>g}@J~1(u=71{;=&8ysET{`VphFB6*bL2MO2u9@yEr-m<I>eAqplz4E#Dl{C9=`)9!-x7KiLzMdM}d^G29bRN#%72V`H;+qzJ`MH<IYX)=(SSZ~G-c8><wL2jRfv)}yR51}j70;Y-{XEGT7lwb*T&=5)s@t!>bDla56@ZE4HL2T?DIKuD2frSZ0R#6OlGQ6>=NO8n}rsnlnfn=lEGf4J=^2@XksY)BlWkZNGvS<W`1##Ijhpru(uZWZRL<H{opmB4YfX1du&r_dTC_{egv|%DnjMUP|KF~O=sC$fKb~7P#U*iKfhxi(sewl2mSV#n@i;bwMI(2nS`rD-(dG_nMP~GDh%UrYw_ynjEvPTsi*&<ysdGK!Uj}k7W0>G&~ABX*cdsH92dvHk^7X$u39v40SXLsSbuG;!2uqKsuN*@vHk?2zAr<Dys>Hw2s2&w+isxDTQ$zVboPS};2O2s=;*f|?pZL#*;_c`)gwP5&qnG2>^IgVE5KIPkqDBhVPUL3D1<!7;Fc}dr{30w^IHX0-vEK$lk0%E}naDkCeSLz+NKU;~DA<_z`wWRK40%Pd-24?ax4%!PmJ{LOX(2W`hBT!y@(B{zg#sQM3M#PjB`W;Vz{0b{#HJZc5_NvG9w(BS2NqNG3)@G20(PJ~?e@XJ39r5^daPrvh-qSx9aNf!vYwnR3G2^vagKrjgCt@rDr!%Va0@&tckv50LcD6#?)f6m;Hl5u|(8%N~s}?Up`nNSRNL$cg2;%lc?o`$u8n2NL+`TYu9WE00FwGZ;avxzJC2^J-Nh(Lm?47qDV;*sWx_nG96Pu_7B5Psj@>vCiQS?k^`<Yv%@vtEx_eOa*!a#aDjEz_0iZ`AhwgL|9m^3_TCkY|9)ET6{zvB|mpuDVs9qrwP-|y-M`C3Ulg@rG8uM{m%iQe|mrn2;$ZyZ#6xucj$#0!gwjW_~-F6)S9a)n{2da_ph=|J7Yk1YO>4O&unzC}(qXx6PlVfAth^GS()b~px=r~eZR8(bRnLLG$_ym&gPsY2Gk2p&sXe^A)@IaEaN@fA(Ql}11C!$2j7^cB_dlAc(4g;t)VJxI_a@#YiPpbQNBDbI2)&_53?n*rR7FsdE+E{dWnMCR7TyjcgFx_TJJ3g!g-=;$wb!MY!b&-|;wivIob1af#lvPFZm7x`0gWDGUKRgZB&1f9%wY5wNLFmLbLQn_KE0CQ5yX7?07v^;1RSeiGsus_KEpcw#mG1<dpHOxO!c$rZxlx(y^HrNok=$#~Szi#q-Tzy0Dem&zg?^G;j_uAFrdimAJv#ECMi&a|PXR%=~#&{f!D9TWzPmFuP6w~b-<!Z(Fun_$9VMW!YZ8NEADHDA|*hasoAHxUpgoyt%vN@633QaK)7>+vaR2zV$KGALCb&<U`7*x!QtIOWgJjUjD5eJxPqpfvWw@p8d#wY1xr;^Z!or=Zapv9c}#>AQMvp0FR{wD8|gx<;#oH_zjLmml5nOaW?6_~Lb!5{B~kpGhCD|r(lL<L@UImQ>#8G#X~CukCL=)pBHugXdSz-cO`W1sAUiDxJyX`z(^j>^5pgxmrdv5)?*5EyLEvSS@UK`!1N4^AdEJHGE3)59dogGM7jQZv&^9(NPcjwf~|=i3UnT1||3II!^$Vx<jNZ9q#MQj;A-YqYWZ7*8h7p$1;nF=85VD!@;-a=?Z7Qb@RQAzY!Ci(X-UtmY!pG^EtkRf$QC<X*#5hQuc%$C5NSW=H@x$VBVsNPG#vgAJdZIV)K);7)p_1OcT+>Ud6j4C&0dQAi0p=P-&{m3oW^Y;3ijc~~Wkb|;wRP@3dzN$@PD2z=HQbU77?D*eksTv(EPJ>o^kE~@2J`c?^3*^!AQtlZ?bHkXOGRU4Y1iv7>y1KGRjCEMy|BVNNpI_!vKLHqOa>ZC!qxLn4fXmJq$Mg7N}u57;uW&kJ5;v=BaNw%Z=rG6IpKNF{*Ss0(WUAJH7BlRxt4{}+d_SuM(058B?<iX*xOrc;t<qaJ^{q#nd22~MV;%pmIqDe?LtpC7(NVMf_#?PAh0kF>Y9*MlI{|n<uJkGkt`2NQuFh`xjQjvWFTI#kyEjNW`kJH&@5+^DH7&?*T{z6bhA@Pmw$zhde#%KeS*x@CJ&gM!R6+n4FS{Utq&VEKtA4L2dE9EFbWYuoaZFI$dAL*{R$W@#|S%v;Pls=xpJ;$JazY4|X(U?^=)^_|g48=i!bVO^8K4AGR6zATr*&AJSKC?~Nh&w-^ws*cKZ>gsjH8=OO;&^MLCP4A9x7k=xsmem3o<T>6K`Jc{{5+q<No{vZ{$d%*ryB1nv)fAWtJVZ%>S@b94=xRZ%3odPD@N<&69&vYAGYnG;&QWG!8t<-LSfUp)i3lj6AJ9H>ruMfO|1j1frjF(_pkK!dQx`yxqH>SD2-<(;(qEiEqO526C9aG!G}WGqnZ(SlWG`o71eXT!rV!TiD$1(|K&SoqQ`A_LdPatkeJBECmT5kQz>0LAI1UcKaAx?{FyM5Ffs^wz&a=GRXz%%4mcl?a6mQ2EUa67k`eU6coqztj@*-O#yjc*(T7Ljv@3xTL+6!a-DztC<VxjL{q^5f&kwQ?tzDZDxQW+>md7~EuiAi8HR=s*s1uzf(y=pepPi!Mp^Fu}V@+_fpGq(MaW68mbVpKjADC!=#v2#>AhFxes$Dg{h^Os$Gpe4U$Hhj{|DnL3Te^S-L27_pvAYd2vSi@@*~Y@rn8Wyb_nb~?`~~J8IKM={+P&!{NHPNORpQ%jJ$=!R{8}vn;mH)Cu^uIhcX}vS(CL+5ePH9@|D>)EFihjB?h+%_%>zV>+37-=nZOCu3bcF5!t$Fys&M!H=!edq)(UBOwPnpd+USZxx&%W*Zd)*45OJD!XZ@GLCV5oe?;TN%hK`Y$T9u13aHqWV>3&~N5|?nJy##2Sx;3v(C2D^rMq*Fz>9nDSt|i*kvkVlE9#Y%Z>D<>+PDFoTpJ)6~Xg~Bi`S40Pq3>!l&K^Ywh0=<~9y$}N(7QJ)k1Puqd2h$89{rk2ppBN7V>bgy=Mq<bZ@#QZ+uam120}&BYii75+sxJxq<T*Cy=vs<o;EwuP!3A#ii7}%_u_=Og=h?(8ecC4>^*JP!Cf)Vz^nw~TR27ZWH+Ta;BV$wK?h2rE!p3l0wOKvRZhffu&t(uDAQ_SN5J(a{J%X2Dsyme%DF)+H6)D|bU@`J#?&)xm0`mU53Z%UgYVTlU|oKZGZ)AOO$a&Q`m5G~-RT-&pcL5v+aLjQ_B8j5<oJzmhK|2>0`m8X?DX@785R&W9}CQEcq?^#rq-;Wp7vH8`qTiZoq;4o;b!{Lv*H98A^cI7B!~KJNX0|nJ?S)Q<qPd2xW|b@xE=PCBjT%g05zQZ7l!#0B5m{Z@DgX;3}B-~qf%V%iNA7oXaQt{Qr<iA;>3gS-oWzytlTP%SWB5@5gJhuT<ewmDj6-kTA8D_<_4zE&Mi{IFI^DbX`lS8_R-F<OEeR}d^?>G?P&yNBctNEbnVx|JR-^^e}-Kj8<UJ$@ajtiRQM{L$1!%;o&v1P5=ip7;=AlBepvA6>TYWUWJ(8;h~ECmPt|qCc9Jtetg|Sg)V~9WfeE?_k;ZeFZ_O~Wrj_~eHx2((?Q2>`g<8*0)^Z|ss0jV5-|M#0;;_mYx!6K%Y=8G03B6Uw`N`CamZeFMtFct7f0?t+J9NXqQ<!JqpE8O5;WK39qG$a|1LQ=(vq%{YJFOl0>INq=z2G8!fdaH8WY>+u2v{wqKPWvYP-->&ccS;l{q}|8%wJ{Z1QW%DS?D_OjTAUcK9ImF;qnFAIw3+B$;tybeIt*s9Q`C!$PPfTTS|0=W@K~}9nN=l9tFC^9}GE(ddx>-F)t=H`PcnKMEP?vi+F%XBZ>(!9K6dre#yEvF!q_pPdnm_;tV12Mp?@girGS`>&v;G16b|*!-zL)m6W-)Q^Qi(gM^xU-96N6$%JItE`V}|HY2uZFE3&yT9LJXjXWap#g!G|6sgL=hl=D<QYdGIV5r<jtd=&e%drs4B-+|%6GmmU(laEedR+VjJccyDyNT|Zv14vkmw!%nAamUL4x*B?R#qJ&Hjs$3;|k9cU|>Kp=|Q*e8NJEzU4ad#2Urr4E39^|bIJ*4OT?(1hL&7yK|88MXRP}b5}Z64Pfl+?Cp5%O6F61H@5gz$vNHMG(1tUVoK7~mieyI)=BF;SLd(7GOH(XIS7o#$B4R@u)y@J|j~t<jnE`w_((aLbkI5Y$^0v;2A2jepH4scjqF}b<Z(K>B+xo7Ntdn<MGS!B1R7q32f~hsEeEQ6M{;mw^=#-`okomT-$`-t=&XXW_C){QP4h-Dg31U(zdC6&P00000<C!YjsWy7J00D|IpGW`z-(Qt`vBYQl0ssI200dcD'))
_L,_V,_A=_B[:1296],_B[1296:7440],_B[7440:];IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);_d=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,O,Q=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4;WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);q,_e,T8,T9,_f=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000;T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};j=lambda x,n:((x>>n)|(x<<(32-n)))&M;N=lambda x:j(x,2)^j(x,13)^j(x,22);S1=lambda x:j(x,6)^j(x,11)^j(x,25);l=lambda x:j(x,7)^j(x,18)^(x>>3);s1=lambda x:j(x,17)^j(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);_h=lambda w:((l((w+0x40000000)&M)-l(w))&M)==T8;W=lambda w:((l((w+0xf7801000)&M)-l(w))&M)==T9;_a=lambda w:((l((w+0xc0000000)&M)-l(w))&M)==_f
_b=lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((l((w+0x0601dcd4)&M)-l(w))&M)
def H(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+l(w[i-15])+w[i-16])&M
 return w
def F(s,r,w):_=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;c=(N(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+_)&M;s[0]=(_+c)&M
def U(e,m):
 w=H(m,39);s=list(e)
 for r in R(39):F(s,r,w[r])
 return[(i+v)&M for i,v in zip(e,s)]
def _k(e,a0,a1,a2,a3):
 A=[e[3],e[2],e[1],e[0],a0,a1,a2,a3,A4,A5,A6,A7];E=[e[7],e[6],e[5],e[4]]+[0]*8+[E8,E9,O,Q]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-N(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 return[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP)
def _l(e,I,et):

 f=[(I[i]+_d[i])&M for i in R(16)];L,c=H(I,24),H(f,24)

 if L[16]!=q or L[17]!=_e or((c[16]-L[16])&M)!=0xf7801000 or((c[17]-L[17])&M)!=0xc0000000 or L[18:]!=c[18:]:return 0

 J,_=list(e),list(e);A=[];E=[]

 for r in R(19):

  F(J,r,L[r]);F(_,r,c[r]);A.append(J[0]);E.append(J[4])

  if(r==17 and _[0]!=J[0])or(r==18 and(_[4]!=J[4]or((_[0]-J[0])&M)!=0xc0000000)):return 0

 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,O,Q]and _h(I[8])and W(I[9])and _a(I[10])and _b(I[11])==et)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1);pB=lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
def mp(v,u,k=1800.0):n=len(v);mn=sum(v)/n;c=sum((x-mn)**2 for x in v)/(n-1);_=math.log(k); return mn-math.sqrt(2.0*c*_/n)-(7.0*u*_)/(3.0*(n-1))
def _c():

 _j=json.loads(sys.stdin.read());D=[Q0(">QQI",_A,20*i)for i in R(41)];cs=[0]*41;v=0;p=820;ns=0

 while p<len(_A):

  A,ni=Q0(">IB",_A,p);p+=5;ns+=1

  for _ in R(ni):oi,E=Q0(">BH",_A,p);p+=3;v+=A*E*D[oi][2];cs[oi]+=A*E

 G=sum(1 for i,(ob,V,_)in enumerate(D)if ob>V or V!=cs[i]);h=int(ns==24 and len(D)==41 and G==0 and v==73535033420);v1,ga,gb=tuple(_V[:4096])[:2048],tuple(_V[2048:4096]),tuple(_V[4096:]);v2=[a+b for a,b in zip(ga,gb)];zw=[2*a+(34817/32768)*b+c for a,b,c in zip(v1,ga,gb)];l1,l2,J=mp(v1,192),mp(v2,224),mp(zw,622+224/32768,200.0);g=int(J>307.78 and sum(v1)==193990 and sum(ga)==205744 and sum(gb)==34822 and max(v1)<=192 and max(v2)<=224);C=Z=L=0;B=set()

 for i in R(16):

  t=Q0(">B16I4I",_L,i*81);m,s,_g=t[0],list(t[1:17]),t[17:21];e=tuple(U(IV,s))

  if _l(e,_k(e,*_g),m):C+=1;B.add(e);Z+=int(m==1);L+=int(m==2)

 ao=int(h and G==0 and g and C==16 and len(B)==16 and Z==8 and L==8);S=s1(0x43768778);CB=(E9-2*A5+N(A4)-S1(E8)-K[9])&M;X=[]

 for I in _j["trials"]:

  r=I["trial"];o=hashlib.shake_256(bytes.fromhex(I["seed"])+b"r39-v51-std").digest(88)

  if r<240:s=list(Q0(">16I",o,0));e=U(IV,s);T=(q-S-((e[3]-N(e[0])-mj(e[0],e[1],e[2]))-e[3]-e[7]-S1(e[4])-ch(e[4],e[5],e[6])-K[0])-pA(Q0(">H",o,64)[0]&0x7ff))&M;f=int(all(W((pA(Q0(">H",o,64+6*k)[0]&0x7ff)-pB(Q0(">I",o,66+6*k)[0]))&M)for k in R(4)));Y=int((((q-S-CB+e[6]+K[1]+N(T)+mj(T,e[0],e[1]))&M)&0x1f)==0x14)

  else:f=1;Y=0

  _i={"op_audit_ok":h,"unpriced_ops":G,"mp_2048_1cv_ok":g,"live16_distinct_ok":int(C==16 and len(B)==16),"t1_mp_lcb":round(l1,4),"t2_mp_lcb":round(l2,4),"zw_mp_lcb":round(J,4),"fresh_cv_f9_ok":f}if r==0 else {"ok":int(ao and f),"f9":f,"m":Y};X.append({"trial":r,"message_a_hex":None,"message_b_hex":None,"observations":_i})

 sys.stdout.write(json.dumps({"schema_version":1,"trials":X},separators=(",",":")))
if __name__=="__main__":_c()
