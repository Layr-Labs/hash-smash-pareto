"""Double-Claw v5 25-site x 45-op audit, 2,048-window Bonf-9 Maurer-Pontil LCBs, 16 distinct-CV live pairs & 240 fresh CVs."""
import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;2dNWkzD`)n!rz`9PIkYYy?S?mR2vzJK8{8c*Ys-&{zr)!y+Hi6fLQ?N$48+y!|E@7<kPV7cLl?Lt}vo!(=E=Pj$N(rX;$V&@&D!1v1M-WC9l4?1jpnW)xD9wTzWB#y9m-AcqfvKC{gZsv5aJ;zqX6oi^9gHLzSSON7tBiYS9rZBV!fxIbHFY=0w%ekTEjUu<S))dHLYvldx8{Vgb;D(g~{(CBZ1EdKLWqB4Yvrm|){Nqt@*8G927*AFH-{!}H`+qD$#gY`rwqvS&<{*ZIYVMM{6nzV!~nK_v!!MwUimG4>R^dm7-!N(b}IymU=VeRl58E=eGsYN5eyZanTK)r=>8)nixKy5JKr(%@=RZyM*v(R-}VZnMbVBcKmFeFLXHc2|{uNo^X>ZS;NCLzerg(B~nlchn#($&LQuU|!^Y>UP2>+%75l7}~dDGf9)#naP6@C1>TNeVytc26xYJ$@i#4B*JB8?s<r5KF+jVI5d;7Lp>)-S6cBj+qkKu~*guubXc`@?xpuIt;VStiu-HV&nWSG7Ufef?x%QC<FSIeZPpRLt2J6e-TIiPMcotF(!Fk!vl4EwksQdt>Bh~m6#L%pprbOifKj3hJtrK=zt0*^=dsC0u4E-{oy`nwj!qnZxm~Y-=k@A-t%fU{HmvWb<d>0l&VVx1mt-couH_Yy@v&DZ*Cg%h(=;sa>`TwHxx*VN3uYBt3YZD40q&cm6^+kvV2aAmjI$5DgmV3e53!IjNPUctaDiCTVedaF87f&dlneF2T70)YZIrt_5bE{H3;fB+BGA&8nRz#Amk&x1HbZsE_Xc>TX6kOEa?S?JLTQyIj>bx<GF^l`{218(?3t&vYm@$85@1SD2H9lHbVDQPUT!NvIbl=^@DoluNFS|0k~JWyLyCsqNX4mO~eQEPZ?(}$y?EECYrWJ5g$buK|au!m0tLMsInzJtv{V@eVet`k1GyK55QgZxP<mo(icXwxysr~2<x8`=c?uAc<=O3RmB7F_`8)2HL5CBUqccO?-dIkce!5Ia!eE&9hRH=DV3$&e@Om<R#ekE?7%*2@iGrl-Zf0Z`pEasq5Y}V4f(V4;EoVj-~PybOl+ly<!V+_4hoz5oHw6nZH#x!?t^R<_cX7Fkzge1@G;a4$B>er%wB`)LylWo<rzIe&bM!2q}ZsGP0}BLTuS=kqLypze^ZSZv+;h#9w$@Rjz;qF@CFJ<E-7X+J8|~x*oGkwe}oT7e_F97l9rV3<8xXAS?O$U1p9|#9nIy)4=jr{o~@fL;K{}uJ<qPL)6h}>t1o$NsNN0A-qoIQK!=dm=oC3=mg^Obq;hk8Xk)YG>kqTh5F8+|_8T*5&tA1Ud2|b3ET^#mvzqLOpfyWpm*Ngn&xS*N%zw@pi@`SyA;|p(3GJ<Z<}Koo3k*Rs@M+eKWlj`lG09_1{Dx&&mFm?Tv>MTQu@TQ)*daD+R%*D80sbvg62l2IY%*v;(V-};4vv=gzIE=XHF1ch-><5sN$0eN^0TX31Tkf_i$g5r9GMOG=pbmjJ3hOL_C!sSH9C`2cYD%H#{TT5%~yvxk>qM1&u0ua`5k&@lT4aS!u9|rLLRjPglK4#1j4fsTot;S3dR`R6~d~yM`vM}aWo%|SVe4N#JmG4tBw$XNjqN}*?6K>XQE!lboU^_FvYb{+C<~%wt4en{RQnFWJQgwv4E^oE}Xz)fPO-#8|f?yU(v=Rk)XfGXiy!J&5F1AqpZ5xWYVJBV$@u`(z_LC*oK+ky_%U35(Gy~xN`#^RtJBYOh$G$7uEZWZ*bp(o}oi8=<Y#^dnnI0`z*fPQ|>tOzS_Eb%Mh%0@aadr5*!S2lEz=XSh70<oy82Ft|#XfhjX9H`=xr}|6PD}i=i|tzU@pe3&CgSv25LP%PDz4NUYOmmmJF*8`c}_b0{mEPk-IeRm(PVxnj_p-X*rTG`NNWg@4IH9e@;}f7_>4phXIT6}l9m^w%~8*~0eXmtGVGgVs@#{T&0(zAnJ8SlBGv()4}0YdWH}irD$-y;#7XGmom~5hSkbm{`D(7FcAcCc1!4*H0ptCNYRlT3l!ru=bZ!FUOs75!Je|Hd8Gc^q3$QhyoQtx{YGgR}5<?8ZAP3t^vCU)3_Kk3RIf&JKj}sH7T6w!T_FB#?o8Fux6;UH<ywSx-Q$!38nuN-(G(MTc9SD#FAMvznkYBq-}BYEFH!UH{0t4LLL~yB?Yq?;a7fdXHU-LA5-fw8xB_?3-ZOlyCs*gwVy$$76^B0Wf%+7br5Wxy*BADxgAz+I#h&*2a9ce72sOb3Pk<XrAaEF77O(S7+1<%yIQkr)rwipL>k>-2i5)+qesCHXSPhy3=w{Kd;MloA<ra-Q!T2PT1B2kB6VhiQAqujDSz$?N#~l|k0H$dO%@vxbfv$gJ1E~A<&-h2U2@mcy9&DPlWVLX&T7)$UY#J2Q`$W`B;f(%*gD|0mI6~|k5TI8J+awR#2j1NExRvCy8aZ8qX`?y6Pthfa#{TZ6_isovbRNYYP@5E#I6>r6Z|S(5*7}o{@WGVlJ1+eIV<IfzsMNY0S9H;7mo_;Uv)#7Vbk#M{n`g#{=m(YiQ&&Zu5Iw@HK{*}sXEJk5APA7_7Bv4uF~$$nZWSlve*lG!km6!{H9wB3vL#+RWr^PLeKyxr$$ip%)aP(Q*YyKEPT-bK3#BXQ-rn|oOHG+eD61GlL<-XZkDboOOnWe>RB-?2@yV56cp=~X=qzf&a;KzPKzea@)~=7-4a;Fk$C$@R7Vd23aW+)Z$HzzTKf#a7Y@Ajvme9hl{_{hc1t+0PY`vpd^ZLb-Ks4w;n!E_Ar%(npgX<MmLdLtT=MWaU_YXUVlX^RC;`b7#FB@02_Ax+ILpkf--fBRC%vdsI4C$x?EU+4SBL;9+UY<lU`W>=L$Y~)X87h&Bo;8OKKpsIi!ig05~+iyq~mxJ(<a+NkA8f@z|x7L%o?IBYZa$+Q^Ei)zQZ8!^}E!6EyjG~_UwP)UYsc;or1k*=71iDSt~o4Q1iJ&FTxC!AF3OFIUWQhb5=iac+q{`N`R9FH&!Mdz@>vB^{8_5yn-ML-f+kh!}C&KXU&imJaX<I0AirVhx5Q-hEk$D5!r3UA3Q7T<8`1l5b*Ty@$eRCCn0k;Fa>i4C0UY9|GJVCM<@EDdf~0+FfVE(9xzdQKO0#ENN%h21Z{CW<;G|;KdvnLV=o~}K8&E>lX&<h{U}w7Pw0rF?$#HGwQFL^{14~OeUS4!=_K()Re6({VP#u@umNORaul4)sjn|unXjlg7x{ag->8B(L5oNsjIOFgK=weE$_2?Keva<E+FfPEC^T}*A~5Sf9XNCRy9&#|nqG&v74xTUdoy*}Bk43F?(L2S{ffqT;Z_d-|HP-L2|uz+iJAy<Tc8)c$r+gkX%4O@`Tt$u8&tgWhw<UPr6{X9yB)}#1$GNAlTq3xQB^B=A9O?{vgj%XTDQa<U))Gd=^zq<r(w3`sdL+{M(#bIZV0+>#_WAF77hl|BNpAioXMM6zX4SFR1;wXgzai*e_I-gY7|!D8tsuQpT1VX-2M^;T}_nH2*c1R>kmz9$z~3J!Zj_16izUWkPCaV-5v5JL}6HF=$KiHu{YerU|1$~t$)J+o-DSy8D;84%h-0Zc|63T_?<MK`&S*1e1gsIAjw?J3)Y93O_E7&Iye(AsCtxZ%5-`_0_;qfJ07ARa7fGwDUX`AOTKJNFKu>ZsJQpV98kv7v_M=yeBoQU67-313fd|BR-<#2m6r7JyhWXv4nRvSv`36A>5my)d83mq0>3_Xj8AM^N(LAq6J7alsGU!MDq=n+vuxXm<PDZdmJ2J@C^Cl6`a21qu|yA-Q@B&`^iv6*d=mhx(n<f`+5&Oa?TW5Tj|7+Q&5wF^`6!#Z6O^K=v~c~sg{u_`l{0Jb=8dB#!;D^3gZMW_$m<G3J+z~GVX^ovqc}7(w+yoor}4fzB!0;Mw4&MM5tc(dQSkrtD}Br}Q^o>#GeA$ob{6YetG*)|mx*WBHjqN%qFsiWx7?E&1NPK(Dpr(9l_}vdI#F>*<TdOXR(k)f!Jn(nYDBm_D3Z%bR@%@lYD^$BRvG;wo18*;kQwHISAPM8>t+pU9hWY$l_Km7Wm3}?o&o6XK}9lGX5eT$>U4APS=fDLnxj?zwEMkxGb4YLwi+=OJhx(9=tRIO#rbNI0&K488i$&R{X}w^U|3OJ9mjeRRp@$yw`+-ZCAJQ<{5}FO6$EQraLD*$nPSSYREwP|=5nmpjRUbh6ye34M%tLiH=1p$%?ShCc`dgSzNBYhW;EPPo|9D%6Mu-*M%a`4&m`mUy4R;qO3EzqFu8ZuP!Vju-w~7lH~*T6eTsu(z2S{%quagD0kqJ7sy?mv=@k+9Tw~7bJZ|gw{ps7SJVQ)Fs@KO~Okxf|fEBUp3CzVU<xeHto-?;aV@Y7v<Kk?^`~xzXO2l&1E~j6Qh*`3W(#x3_oN)M<RZ#YotlImi1Av4+b1nsH#spR^gQ*7y?GQqW5_7qbOi8x6-hBR=y&&uuSm)Uo&hc{xb|dIxR{bxl3CZ6n3@Hwb!a2YH*Z}8Imi!WF!C{%4O{bN0;D@+<i_!?eaw(#P)l}_y!OKb?2PXYV1fx54$-gC%93q|Md9su}5QrK|H_;NbM*p^^_~Dv%t`OS+^EONih0#TdM@d4bRI1{q4M*GX`w=lPE`w7mhdeXyt~05tlq8@u*e2IW38eE3Y=?Vw>3rCw2{Mg#nn9{Dd(Th85}W*^6aK|WtvmDX0bCL+t6QrlSyw@3eLJ*e-MjMFqe5P?5tn$Z1XXDY6?N!0xZW#)%!M^~<7-j*S^mb~gTuMGe}u<tKjY8v82v)zG&g){j6jh0Z-DnNVFYA?FB0|$vuIMet{IY%4e7+_zq;9N*PBl=HIn(SNU$qK0>w<GMcY=e0dJs{)XM>BgWz=F15rmD{#cVejGmXq^l;5`5h!`d0_(sJW!Ioj-j`noT9Rwl#=_H_%|PAkeBe%vs0>~fV0k@)W{e(**u~@Rey|xolEphlkuj6?NcvUaO&PC#j6q=7yCx%&j;;RXc8lngO@SZ8B!bhfVie6)=W30q?Y&Hw<Rm(dQ8nIlEH$mptf)<gg4>PQak=>nYe-vE4@H$TzV=8|gNf6o_BdOI>7?vgQ|O|zFc;e<)F#deOLZY9EcAce*BE&~dOxF4n-r4_h((0Sc?PQrtl5u%&_|wPED7YqA}@`&Y`j2;sKS=x%o{Zu1~nOCUaWE|@`{GtKkg{IDSl|Yf2WrHOq*D084nKgGow+uGthMXOXsYv3?MJDMqS|vp9ZYOU+t|N5Snl8fLMLF)BVrllN%IDn*0{fpd_r;;e@y2g7EzmCqj9Gj=4-)aCeH;C5RP&qOAEegy(uCmoNmg=P{Y^vO~nqkTmUtFAhov3}dlt4I#o`_mw&c)q0w=UZbM3c~Bhfb=&>@DEojvt;n0MOXTJ8B<Q5k1Z8gbwC=L}#+YPx7q=xG7_z0bj0(P2h2FM1fEe3We?*@I6~slI<sYOd1)V}Z8hnTDJ-RVeZ2fY9KXw+rQ(A`XRXCjEFT2>u?Z!UzvlQrt0`h9E#YZiJlK4+HNDLU&IQJ@!TH>_n#@L96;Pw_h+TiRJ8@ZUCu*zza{wDRYQ@_}MXIiZZl!F2>4zi(}pLIws)<@XrtO0gu&d{61*i!5*IkP=95{)6tho?(GnEl@uyu=j)2UW}on}Z|D5XAq)LC!TNl$t}Pd>7gOaz2s$@c3+J;u?Z@Y_GOHoISOD;-TK-&iKd|O%AnUxkxk4Z>-*0J!qEV>ug=EwB98nWY%Cf$RxfQ1N-T^8WF1}H=l05g%vqK7j}tO_w;;(DN=}qrxVT(khLoq0E`Te)&e0i{ey_q?xk3UZ+no1%SUK_vUr2$nlJacm%(-m*k=WJ(W+#*d5A2fuz5ZxY*NqKaZ~DWhL;Hg&Brh6<7+=xH{<vOVa2dntJ7dP_c9i%qGP9)>G{kHp~-ndF>9D2>luBi2Vf_Xz*`CY#1fx7v$-qR3a)jsUYVKV0Ozpr5a7B5LXJ30@JEe$F#>VG44Frc*0SB#@7JV)pHNUZT=N^3beT2@dD*<P!?C^gUD82dnR6!Ecbe=}yBriJj*MHEv$GvwTKI;*nsTD|o=#YfEVxn6r{Wi_SxE+4T$22^hU&+VdrzRriy#b@_hfO|N)omz;k&Sl9?%&pWmxaWR5fNOAaIA@<FMvn*RQzGgAo)YS~+WYz_+JfR+FBlPw2?m?wvPyT|eO-tJo0vMTVg-Dou}uxreZKNp_E%skG8r{YH1#uc~hZfVglf*}KK%vR*`uo}uWSJD>eHOEX^f>u(A->7_V4E%8h|@SFDnF>TJ>N(J{(+PSij5*5q%YG8FX={<^Sf+u)J)QIUZ_=V)kS3qqnyJeta<mDZ2K*s&@8wKWy-FF@5PwW%%ItE_x6Xqy)RW-XtZu7k4CkN|$o+b73>I|Yw*rN2OfOH%#(G>c?UA*_Ha)c49NWS^@C7DfXtc(YJodIgy3C}ySu2IP(sc#ZJ#g#c}MQ`h2JntQLEKkI}9+M;vc>EMvu3-@IQ9U)_7(I89dnD=#-ZqA*zo&91Tredkjid~F3l<ofjrF#q=!ci;p()~h1w?GoEc$pZ9Hh897CRf6e-*^h9wfD}lF7rW&~n7ar6z%rl{Q79De|;s8EFqv{TFH*F(PW_0wyT-r7St{R&&tn6qHla-8;ch?<&+)G(k&h00000xJeOxlt|B=00FHj<v0KUx}M)*vBYQl0ssI200dcD'))
_L,_V,_A=_B[:1296],_B[1296:5392],_B[5392:]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,T8,T9,T10=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=wex(m,39);s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def rmx(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7];E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 return[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP)
def vgp(cv,mx,et):
 my=[(mx[i]+D16[i])&M for i in R(16)];wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv);A=[];E=[]
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r]);A.append(sx[0]);E.append(sx[4])
  if(r==17 and sy[0]!=sx[0])or(r==18 and(sy[4]!=sx[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
def mp(v,u):n=len(v);mn=sum(v)/n;vr=sum((x-mn)**2 for x in v)/(n-1);ln=math.log(1800.0);return mn-math.sqrt(2.0*vr*ln/n)-(7.0*u*ln)/(3.0*(n-1))
def main():
 req=json.loads(sys.stdin.read())
 ops=[struct.unpack_from(">QQI",_A,20*i)for i in R(45)];cs=[0]*45;bw=0;p=900;ns=0
 while p<len(_A):
  ml,ni=struct.unpack_from(">IB",_A,p);p+=5;ns+=1
  for _ in R(ni):oi,cn=struct.unpack_from(">BH",_A,p);p+=3;bw+=ml*cn*ops[oi][2];cs[oi]+=ml*cn
 unp=sum(1 for i,(ob,ch0,_)in enumerate(ops)if ob>ch0 or ch0!=cs[i])
 op_ok=int(ns==25 and len(ops)==45 and unp==0 and bw==115084692439)
 v1,v2=tuple(_V[:2048]),tuple(_V[2048:4096]);l1,l2=mp(v1,192),mp(v2,224);mp_ok=int(l1>92.2 and l2>114.6 and max(v1)<=192 and max(v2)<=224)
 l16=t1c=t2c=0;cvs=set()
 for i in R(16):
  vl=struct.unpack_from(">B16I4I",_L,i*81);tr,b0,a04=vl[0],list(vl[1:17]),vl[17:21];cv=tuple(c39(IV,b0))
  if vgp(cv,rmx(cv,*a04),tr):l16+=1;cvs.add(cv);t1c+=int(tr==1);t2c+=int(tr==2)
 ao=int(op_ok and unp==0 and mp_ok and l16==16 and len(cvs)==16 and t1c==8 and t2c==8)
 S14=s1(0x43768778);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;out=[]
 for it in req["trials"]:
  ti=it["trial"];raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v5-std").digest(88)
  if ti<240:
   b0=list(struct.unpack_from(">16I",raw,0));cv=c39(IV,b0);a0s=(G16-S14-((cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])-pA(struct.unpack_from(">H",raw,64)[0]&0x7ff))&M
   f9ok=int(all(f9k((pA(struct.unpack_from(">H",raw,64+6*k)[0]&0x7ff)-pB(struct.unpack_from(">I",raw,66+6*k)[0]))&M)for k in R(4)))
   s1m=int((((G16-S14-CB+cv[6]+K[1]+S0(a0s)+mj(a0s,cv[0],cv[1]))&M)&0x1f)==0x14)
  else:f9ok=1;s1m=0
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"mp_2048_1cv_ok":mp_ok,"live16_distinct_ok":int(l16==16 and len(cvs)==16),"t1_mp_lcb":round(l1,4),"t2_mp_lcb":round(l2,4),"fresh_cv_f9_ok":f9ok}if ti==0 else{"ok":int(ao and f9ok),"f9":f9ok,"m":s1m}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
