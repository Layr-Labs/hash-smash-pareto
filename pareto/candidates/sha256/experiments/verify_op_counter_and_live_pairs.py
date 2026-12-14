"""v5.1 24x41."""
import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('000010RR90|NsC0{{R4+mZruTeArr0>wQaqTh*dywwMR*59B1@kXp_5s&~t6u_bI1@rm?0N`R;r*F}0^#|GVP`vLP{#_Fnhl1LBS$|wvb43z&}bs|@o%Pt3kIf@%*pN&CjG5Uj-c3xC$Acn}WYHyGHzQJ%te`~9C6Hvj3I_kQ^cOSkzhwA<RFEP)7X4_VjR*me|iX=fga{Mj3v!7c6McjF?ho%+T&1QYiY)qJYik4>tdtCKR9Ge|8;@*n*31rxVl-s7GR|YrxQdVYQ!iic>=ok3Inf3gtH+ko+SPxp%Z6{w(Q!^Q;{*%vGvHr_SsO+Vw1MafO1%Rfzv7WxO!s(V9>2&wFE{ELXj`dj~a{HBAF8$_=Psb8eosYVW`I~%V;0dt#Y?mWN>I;QS=Mql6hm~HC@$Q?=MHmfbpxJq4b2&NBAS3(wT4Ifro!vo>Fs_ONZ*EE2Zg_7(QhK;02bLHkPiqdyZw<I1ee-h-(mp?l8LJo2u}NL$5;9ITLQF54ZWd$0L4oVSgylYR6mkPy&e{z6N(PIvRe?o*rt5RPo_UTe+jT4JjC@X?JvGpx-_&!}rdOPpw%L`RWG#O!PuW^t{5Hs0bhk24%-61&p98flr~s{78mRi$w(j0)S<0RS<6-1Jh&O)wu^I+seP$q)!_riOj<#N}CQV4%B!ebeh?;kXYES{w^>C9#^_OF0F9G+~^OilPE>-dF*g3jI{&@uxgh|5T{H3#<u+~(Rk`mh7gM$+J9sP>H8o*04siL99Gzpx0$I606=!F_@gZR09pHtjU%s`Fy)o@=F;NP{Y9LBh~qz|&H0_kN^WHvQ*9eEIl1hsQe_Q|53T*vokX;6cq5p{d7Wb1f@#d0=G8FweZ@2qLGlHxAazaVs@q}aJ@8hRyXeX;sScKfHlOSC>Xyc2+7oCV<&c&MlBhJ=<l4ZWZTc;TnioRHL4Bf*N=&8)0!Iszn~ZRXfIzsVEsW78LPbTnwp*oornPxglqvRZ^%&E;1W>)B8qz$uM_&1N5u(7dKs4hm~I{Wp2<IF@+ZnPd?MZp>P{nE0uc<F>71qRY3>+kETwi;-v?x=K_fiJn`B{x*79eTM9P*2PRLQTxS9!@Wl~c4X+9Zj6_}6ZVn_Qj-hY9B=1;>8HTYBf}{GuB8q^kdg1LmtV=duyFVupR7Eh3xTW6aP<0ekONFIbwqT%p>k#C5iP_f+WQqpKo>I$XZ&G3R{OO?vzGsZAGk<)2vFnRX+|#hC7P1+FuxJK!duF`&p@{(cLAq|LLXr57~NVLp~JSLng|K7l`EOXT2+2@7LcZ2vtb->n>41Oqt3r4`lP2#rOc{qWGC-qlx46ajVWMKoYyR=ct3XPmPXwceDa!dR9Z0h6y$V><*hZLO*GeOQPy3Ki}U!!Y~=p`|4V%Ug`f@0hrJis6q{<9unZHLlk7=-W%#FW-~Y)OW!6WAF}y*+19>l}yz_`=GC9n73t(^qmfRo2@)leVK(yYUaxlkU05h+mj>PwM$O7Nw#|#3aUHJ8mCByW<9<GwrmGhIC6<(?~hpyFpG(EW~Hq`U*?`X^m&H)>#!^8SZRS!PJ<bQVT5Mo|iYgDZP7O#e7z8p>WOxvS>@QKUU0Ii2-Ca|^Ix&EP~5Dz4W)pjtud{;(~0m3Yvd*df+vm?cgPuuNLQ~xpRly<XNNNRo&%(Z9;17(z>)Nb6wS6h?4))QOACcllM%HeO{Kd-%RfW6n|7Tr^V{hl|-1CvaATv^Sn`7t>2r`^>`I;;Cb)~`V{VOO5Ih?$4(47dk6X|MxjRw)za;H!N)z#f&V@ae@!`V=S-XrkDePPf`olq3kA?0A2rN48#Xt1mp39c8A4Y&OD4N5(TF4fh00wx<66oV12zi5tfr4b6jCrR>9r=b|KtWU5En-MygoUs#dE>Q7~A?iy7;ciD(*KM8zQpGrkzY2O#L-12Qcs1T5^bwe4<J)1+jxnq>=JS+fHrb$JOLI{fZ1|p&>BqDRplH>2ks^GA~T^z;dSa!Gg`*ZXz2`1JM;5t=v{k%A<?ZD{$Zex?18h@G}Cv_e{)peYJ?_hc$(;L{**_s`PODZT8lA<W%@$;mw|7ijbq6$ZmvX{FrmyI%vAwl*bIi^A3|9bmqxb5i?H6~b*LC9tD+%#~~Vn_&2cS(7A)t{mYTesGkK5x^K=0BkaZLp0*`Z{aF=H*EUVqVH^eVnA0@AH2+yD@co->St5mjH(`%!@Z^1bfS!i<*<!Pd-`fiBRN{I|j#FJ@$P4a>N~MM=n;nE)rYAVIXYdx@N8;B1woSi%D8bvJj^g@ArT@n3<_FehrD09li&h_`ptwOkYq!*n$mwT9P0`9VxdzpRXiNuE$Z2RudZ_k$>~m)xcIbXMW1uONiWlA{|pV+^m9@D89Vh>lBjmI@+s;U&(Sb?4)0=$KG;fDU-IrC52kCdkrO5uHiig_s{c5Uy-U4cT+Lykz6NQE%^~@-%176q+~99X27g`-OHev#hU6+y}fxcjQHuAhFC>mT!MBlc3_aq&qFLq0<{0aEwsF8paZ6(pTJvt?Ig$K^^|FPm_998+h-`Io#}(v@$<O*2uaf(I^xH%?s|0NnC49|O8?#%Ko>Qey50&DNDU?daG9a4#UtY~BDQSrKa{Q6MX&F|t@{?HG|wdx5rw$4sH-b##m0g5LePKM8DjN(i$F^!oBucoasxOd+&a%?>4U1g2_VJEAb6rV>?UB>$^Pe`LlOeJ0(8nt9KEUcWiY)r*9!M)n|wz0Z}(*yCM&P%&;LI2rF#jQ@i41yeYPZP#{W_M++ghOLI|q!{KfSC$S6qE0GyTJ-nk&j6Zh<wY&Z|=4Z~n-Nwja+gh3_4BN~)joUUvf*D&y@jJ;z7t)1{0Wa=1xS@o9Vut{Eehm4m=i#yDO62S()CwWo8Ou3GWA)mx03;=U7F7b8WbARmJ0@f21r*j1&_*SJe0hkXiHhiR#tr@7~NY=ZgC|%KT&7$hQVIL!Zs6ey^HI{=x%_frDkg01tt_SzE76k*)o(VB@`z@A4gVgzEhg|?L@V8(CDHN=j>F7F*+7^TGM`6)uoxjt02kN4yXkt#T-4_|_Y}T1{`4&vh<*Y|o*d}xDWTdc6rLw~Yt|LEgFiIK1SZ#>ay<z=D1Piv+htqv>l;>rqG+*|B`YGdSXcq-o&OiH!e2XicnZ+M-{^z8Ki>_Y~5woTwqiz`rU*AM6{IC~hzjyKuebuw@&1Ui~Bs-Pvz1XlXSzu9gdxQ4Vfk3d43^NYRd_Sjlb0KEh(UD?r1cL*vLOnC1{?f*8X@a=QY@gPHDZ!z$j@L<rumQm#-x>6NP}oRk9qUdK(_cc3<<%P?xSss4Bp3LuJ2YdK6y$bC-Z)KJj^yn@<ezykP*hj*30Tduu27z9;d_Q>z0vO!`9u<dc6@M`!NO;DI_IMSGHX|c9{UbI2Xjd@s>kl8H3}P6;q@1@AP}u1=AmJZmL;h|bsB?_yKIl%&>U>=o3Fz@phPenbMOk}r|v$52OBpn<M<ZGe-sB?XIyJ;P3fOV**!Y|!AXb9`g)q1Hj2*Vwjvkja2OXgzAnJ=Q+^+Qa2`}s({t1s*DJ>tAeW(4+qBW%G{%)lK(t#!7R`O}u2boF;Kjr{tuIDrmuZBP+`UF_DAMw!4$cY_@thsep<ZnrXTyO+p=y$_{}F4dQ`50=(3Yt5`(6%hsB%KiG@k25$FTl86>z(u=Q}blcx+53oB*n5#Ztt>1AN@?i?|{Cp*wUZ{8cm><{<>wv|Bg?+9`#M#Q;@JH@g-1p8b=pbM2)G>jXG;Y8jb;9NPkb52v4$4j(Ph_b?*H974<kLf4*kS+?w58%F*uF3C0OpqNDGOeEkrk2e-_PWdaMb{1Hc{S3r@E_@?Pqp{*{T9gH41!o!alwbj&y-elo-cR908C;8L`p1eJagWtLT`{w&%Kt?BJM(yS-$)0JBt}I5g?<euuZ~A24k=N9mA85Nbf3Qdrj8WG@~@E+#~ax*Izn?HY5=a(?%XfBxNo>n+GZ_;Nq-_vNt=bb9<Va>{pdMZxlG5dhRQ1cfhBOO@(3tn1Kh5{aY*0{MpF(<97GF)dshAh7Eq!MU4NS5!EI%+mOp!0G+X4H3n|cnW!ft|=K&Q)42Ly7stn6?;3wtM`|(K_wv&k|IO)wCYxNT4`|9DxghX$dMMi{V8FE~V#UxFN0v`MDdLM9;a0?JR1B}<{Q^i*|_`o}hEcsju!2hCkI+U2!$U}w(m-lN~Y_&)OK2RrwZpz|QxI+dP`3yM_z%F1XsSa@$DMB&%#f4S9a9dE}eiQF5dmeZ_p-uVQ?k=0SNxT&*B|J)@&`<1`RqJ%&E<0^c1rh(@5HbP_rh_!`@jBdN4v!ny?IC4E9uSGj1j>cOq>7I~Zz`K7hz-g0-cEpt2xJ2tpSfUOAHVwhxopnzD+nRSz8oYYYWm+CnI|^ty@Ip+$%xM@(~g0sO*Y5+(&dNZKf4oY6zNfZ{p&>`-$M;x=vC*JABX<KAys@ZBa`azAHqM16?QiJ7}}`MWg$p0tGXa7>v3Ur#(iG!0+#2_27+gzP&dtP9?+v>R48@sgT-)wS3K|=0>-pajmifjh;l38WjQ{G)Ssv*sN1^#$eK;<Of2mT0v6~Xe1qmmUy|8xKI)4EsLm?c!vaqA5r^7l5|5P%0>P~CKRS;|rd(N#Fbuyd<@kYmgSfPG2)iw5=Pl<*XlpT-<3Z2KO2>fR(oS5_(^Xd@0J0D&mZC!_v{=ITxPDS(GDVE}ujo?+SVsEe@?0($H@K6t*S)vFWeJ5knYc8tA~Jtklmqd`l=!&bXL5Y#tHxqFJz_oH>?&@;q_{O^kkPR#$6Q`dS!V8eD&V;owZn~N_j{mk)ary6HwO5H-u9QCh83CD7UXjF12oPdgF7mf!!f>R1qVK|&(H!PBeyz?pd`ZPkqki<{lf)t5WOAfX$=_sz|qpy>zOBGBN%qWL08=PXGULO14;}BGpz0d@O^#^<XLF2;(L{sba`F%YUf+N4Zchs^YAh|!KtC-113_0q}B8EuSqzN3BgFvPjQw6%VZ;zS5+N<4i;LlpDHW<d1#^xr5X=%h{Bc5tCd-PF;k7HGFiW5YUUnms%l!VMo0lLSVl*11d-vO#&7ZzX^TE}g3ljFK-~oulA-3N)5Ii92lcVwurua!vg|(FvHsf9gORw^p^qWL_hNXjT2)V2Np;}_HtnzDERC5l1EuD$d)A0+x0IC(uSxY5_+kuCHxT2Ya(oh8o|pq@C{O4(!(KY{DVFoxRks}SIC+!M=(F>8Dj!$_ms?dPjVup`hVH@@vfbTZ)<_S21I>N2+g-}<%ji5~bvM>?6X)2I5JdCZ_$=1-X%5sNYAyR;612O&E_lROQKs?x`0v^JCGr~>$9@lr*3XwTyJ5qdop$AChdlpt`_6g9)U(cMi+D2uv*jj}R4%;&WbCoCTi-BBRk3{_47qp9k^$?7W;_uo7HX>^MFd9va>6!?GqpGL;X%bAy#<1kvL^~4pQhH;CKiZ$4Yh5DX(bH8!T5eI^o&hG)Bh7Uyj!5%Rg*$LYPH~dFbKSZEi!J>3EOpPtdixAmr<bcm;5|lK8z1hT>T$wWcL2pF#cYnARu|JPhHGr2FQI&FXcCPnyZUsQ5yv;6gb{!kJ4OCmSa4=R;c%D_8)hhkPMckb;#k?Lvgnoza%4Al;Tp!Rky}xVcg_{{d3$jpx7!P>lex#@8`ankE=`s-eTO#j#8ZGA%fFC69>I5A3*O6!*8z31Kj-OC>nOikTwwqQRSmy1$2?Bsut1|{Mz+|C~k&d8x9Fz9!$gdD@HJRqHZ3wKPi$_=&^9bSiZ|zzNfi!y@;JufGrg;CboU${*k-f;%|@|=J)a}_YHPH9$ETPV$|3BFn4^bC*;mJEEOPxo#YZNBY0x+nOmxrad;t%dY|DykLn=_pa9bK;2Uh^P*SzzS#5Y}bJTWC2T4Tv;9`zNWT95rqYx!1fmph2mk|RZ58BwKKEXUNLmAX%^0F>G@v`ZM-zKn9uuP*g`rxGge#tJ5pvzEstyaK|%n2DH(eiYEE>Xh8Wj&X%TO0SQ00`Vp@jbpRP{jf%y=|*kN+a!_Xg*4ZE4EUWYM`keyA7GiP4r?~9->bCIs^g#(Lr6xf7uQ63r&qh&cp+20Rq4@qQ)OWo<f>_bBlR~B7W7hcz=BB8GHp8md>N#l_}?vh7v8$==PS=1KUXj213qSXbuo{$o`1Cc#ZFV58(NwAKZW)A_}k^Sa(iB#;P8j>Xbu7z(eT^)-^Msxr+dus^T433GpnH-aBKJkH(&$xChkQfF3+XPJ^WAD@3c;n^Y(PQSky*ph|VRf3H_A<19IOAbUR|Zp^<PTFweQq+T^$K3z;r?s$vMnchnIls1L+@<}<<<z2QHPwboxH7zx{*>&jjFJY$Y#=dt<Kbp2XC}exm{;^_IwoZ6jxWH_dVK7OWY*P_7t-OV)_Xia#jqSoO^`^T7F84gAW{&>h_&y+UT5^;bV8nPb1$@dXWFOTIYF<g_XrvwR^TKOVx-Rrw?F3h$`zpQM^4{|pIlk~BN%aqqzWf=b5#NhCmh8=_DeaQns#Yca_hd!}sLo^&1$KS_m8(s(a7hG0AJ?3T?=ZqHy?{_F#)E><yL7#IpbKL&5jr>dON`k4^9;h8^Fl9dwBuLLTS2@)3y9dEh^Ig?e-}BA$8LyBnPiS%rcvJH0MB35<R~fgJIg!aTX8BOfQg|~>*D-WISU+1?`5mt+U%r!MVauJQqB5qRz6SUQF$=%t-2woukqP4Ry;haiNXo3sQS*slaR&ch)Uh1a5}#al1}<&62=iDV(ebct-nzHZ7!odzg54j0!`Tfx0$wTAWF$-2<(BzzMV7TPXu%aizSKtO7Ib3uLmL80s7mU9z49*L2i)1%Fg&-%+I1Z%89#Xe8#C3$-_EXOkJy_HM+S;5LyxGQz=f4XIDFRXeI7AMp0A&@Y;%yi0WsbiC4b_m67ND>%cP&5cFwg#a8p6UnP*c-v(wp42}_V?{J37Qp<P$&lRv)?oZbq%pXvPKd&)UUcyE#&$2`^YziT@kiZu&JfS+*O=}!9Ur5zN(_T(T7j{rfk%&Havm#TyizJ6cM>a?~Llf9!vwfFuvYf~(p@^7xU(|4uUrqfD`Co{~L#fbG7a}(nxrPH{TnnhwSESCSw+R;Rok~Yi<q1n_EG{k~uj#!shOh~7Ezdezn}NZ10Pn|tjN;PwTQE65*8MV?zVU?T23L!NDZGPu?Bm?rQxn1O537Am@o=7frN_+5(m!Y8cX~MgOIJ}Nn5ezoIq+-M*?<EUZ!8{(Wkjw^8*F_9Dd~fz^BXL7gS6c*_Z-JSj)>v*I4-Onu4>T2TP{bxiCa&JJOCDHOP*ek8+%#RCo#_&Pj~`d<c6m3?Sz5rjf+<Fc=T(iz&378>t{h(j~yoML;Be$Uv#_C^!lGGX`QUGA+FZed1a^YAhYbR!vN&Fw68DqzLvw9W=@#H#dslMkcdx^d9`Qxrb{d6sh$jl2U5ACE-Qbt-DH(?I{i;xu-bmVUAygQO_-aKXk^`vE^qD>3Mt_LL|F_HO88?`fQ-x(koaJ|*hnOwycA``Q)VqWO)w`L&FuH_f@QR!6lzkH;ahONtWe^34!SMl4x&oO#>`X#I(p;^bs{;f4OGd;IB{6yoRtCbLT}d~K0Cp?!Kva1x_tCGGjh(SPN<9s(A{QE;Q)nmrF+>7qc7XiQ;<a@Oau^xUvj)&!zkCxDkRWMiO;S5NO!^~m|r=P>{S@>(F^fGMRb5El)^sE+%C3Yh_R;{&&lb%Ihl%ZdS_!FU2cv6NMhe9S5g93Z@7sp4f67vB+dy02z`Aj%eQ-00n?+c=e0XZ$=GYW`8si*aW0O2WL-ew^?CiB^eQ91bB9+n0X8!ce)LXRxJ4YOzUcbK6WfT1ry>^CDhtu)LqOYG>J<wxo@yIaD)gDt?d@Cm2Fs1IAK9d-hl&5;snjn'))
_L,_V,_A=_B[:1296],_B[1296:7440],_B[7440:]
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
def mp(v,u):n=len(v);mn=sum(v)/n;vr=sum((x-mn)**2 for x in v)/(n-1);ln=math.log(200.0);return mn-math.sqrt(2.0*vr*ln/n)-(7.0*u*ln)/(3.0*(n-1))
def main():
 req=json.loads(sys.stdin.read())
 ops=[struct.unpack_from(">QQI",_A,20*i)for i in R(41)];cs=[0]*41;bw=0;p=820;ns=0
 while p<len(_A):
  ml,ni=struct.unpack_from(">IB",_A,p);p+=5;ns+=1
  for _ in R(ni):oi,cn=struct.unpack_from(">BH",_A,p);p+=3;bw+=ml*cn*ops[oi][2];cs[oi]+=ml*cn
 unp=sum(1 for i,(ob,ch0,_)in enumerate(ops)if ob>ch0 or ch0!=cs[i])
 op_ok=int(ns==24 and len(ops)==41 and unp==0 and bw==73877114796)
 v1,v2a,v2b=tuple(_V[:2048]),tuple(_V[2048:4096]),tuple(_V[4096:6144]);w2a=34817.0/32768.0;zv=[2.0*v1[i]+w2a*v2a[i]+v2b[i]for i in R(2048)];uz=384.0+w2a*224.0;lz=mp(zv,uz);mp_ok=int(lz>307.78 and max(v1)<=192 and max(v2a[i]+v2b[i]for i in R(2048))<=224 and max(zv)<=uz);from fractions import Fraction as F;n=32768;S=(3099242,3292839,552513,296260914,334168381,9867391,311431293,52261673,55524941);w=F(34817,32768);s=2*S[0]+w*S[1]+S[2];q=4*S[3]+w*w*S[4]+S[5]+4*w*S[6]+4*S[7]+2*w*S[8];Lg=F(52983174,10**7);m=s/n;x=m-F("312.15")-7*(384+224*w)*Lg/(3*(n-1));ex=int(math.log(200.0)<5.2983174 and x>0 and x*x>2*(q-n*m*m)/(n-1)*Lg/n)
 l16=t1c=t2c=0;cvs=set()
 for i in R(16):
  vl=struct.unpack_from(">B16I4I",_L,i*81);tr,b0,a04=vl[0],list(vl[1:17]),vl[17:21];cv=tuple(c39(IV,b0))
  if vgp(cv,rmx(cv,*a04),tr):l16+=1;cvs.add(cv);t1c+=int(tr==1);t2c+=int(tr==2)
 ao=int(op_ok and unp==0 and mp_ok and ex and l16==16 and len(cvs)==16 and t1c==8 and t2c==8)
 S14=s1(0x43768778);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;out=[]
 for it in req["trials"]:
  ti=it["trial"];raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v51-std").digest(88)
  if ti<240:
   b0=list(struct.unpack_from(">16I",raw,0));cv=c39(IV,b0);a0s=(G16-S14-((cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])-pA(struct.unpack_from(">H",raw,64)[0]&0x7ff))&M
   f9ok=int(all(f9k((pA(struct.unpack_from(">H",raw,64+6*k)[0]&0x7ff)-pB(struct.unpack_from(">I",raw,66+6*k)[0]))&M)for k in R(4)))
   s1m=int((((G16-S14-CB+cv[6]+K[1]+S0(a0s)+mj(a0s,cv[0],cv[1]))&M)&0x1f)==0x14)
  else:f9ok=1;s1m=0
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"mp_2048_1cv_ok":mp_ok,"mp_32768_exact_ok":ex,"live16_distinct_ok":int(l16==16 and len(cvs)==16),"z_mp_lcb":round(lz,4),"z_mean":round(sum(zv)/2048.0,4),"fresh_cv_f9_ok":f9ok}if ti==0 else{"ok":int(ao and f9ok),"f9":f9ok,"m":s1m}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
