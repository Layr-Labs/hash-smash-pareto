import base64, hashlib, json, lzma, math, struct, sys

M_F88 = 36864; MAC_F88 = 204447659775650
M_NEW = 65536; MAC_NEW = 101064954608171
K_MAC = 1 << 45; WIN_P2 = 65536
BASE_HIT = (8192 * 202752 * 0.125) / (1 << 128)
BASE_HIT_NEW = (8768 * 202752 * 0.125) / (1 << 128)
FAC_F88 = MAC_F88 * K_MAC * WIN_P2 * BASE_HIT
FAC_NEW = MAC_NEW * K_MAC * WIN_P2 * BASE_HIT_NEW
LAM_F88 = 35959.5177; LAM_NEW = LAM_F88 * (M_NEW / M_F88)
DEN = float(1 << 39); C_RATIO = (MAC_NEW * 8768) / (MAC_F88 * 8192)
EXP_CSV_SHA = "46011a2054b817c8d763f8f5baf4b09e665c3f7d818c33abcffbdb4d79cc1a58"; CSV_B85 = ";9j~Z0ssIsi(hE)8({dx(RR%=%ZRLkS&8UE&Si0V!`KBFD2+HbSprX%{vz~#_eeohOT~7l@nDNoXTS|K(q*dlqQ)=a6sdqkGt^K}{p~BJ0l_=1Bcwg(E5^=5@FjXR8ZYk1fx`~kd-@4>W-;sM<<u}fu7aTj<u^4c9}+#oX=W5=AAoMIN$oSrZfbp6y=hQ}TPOC)cu%a5op4oUjgFWmfZx%yA>Z^jD80nZjsZ#bQvT1xA-q`JX?Ctv#)<nGhb;KU)1MPsch$c1Y%jvkg)0Mjh`_yAt-1JE8}}cLUlX&ArojK!<taoQ2U~IIuabr2`e%No%7{%N$!J#kujwOEnPrjy5OmYj$VmmhjHzXuB5Sb_saFgbh!LP^T~SOUnlG%=COo~EqL2>WdR`Oko62TCl5g!Q9grj6Ioq#ybpgb_9;ve!RCvXnWtrT4tX5Bm;u#xwfiWFU4UXVZP6ndjgXRy!aAY@{!|%D@Qkk2A!%e2i^d4-i`~8I=SJdEw!KFY2#%qmv#o8RPF5Z`h1V(`|Hb)!IF7U_j^23UBeO0V&D1tKy#|_BC%$@GQ1`EXnOmYtE(uvHMGOc=Q*`o0m>5y@10D$k$lC$Dh#jApuH8P;IjnzAj;IYOJnZw`1^aE>Bsbz<X%MO|&#GSpA(mo-;o5WAh)vTe|KI5Ww=*@w-5;mNc!^Jl>jG;>Z7$@tkX(h(QvNN?fc$Wmjb(Qlh+9HlS^g8Ex8D2NG5CRbuZoO(;tI7>C^S?{D42Q{^xZ}p*(G296u{Ja_8$DX}AZhIT(eA5#&u}cE8xp)!*R*03-zrbcXEplay}!V@LECvQO^A5mj79TCxxRg`nwjk&Hj65KJx=QARWQ{Xg4lhTSYB&+F;87c|1nl=tGhC`r)t|+=}Mq*n*_B%6<i}GspE>I4@X^CBZC$@vj%9{-Fq%N_y2r&Mne&rVdosNO0a-Skv6&n`4`VWei%Bqxm^D)`d%LMN7jU2%kJjW*|9DE463%*QDwJ88HKq;xfIA0@bGOlM<(6%-}DlLI-q`~N%-zX4f78MN8}gBGgfD0IC;-GB~O8X?##vuhLKd}dG@{-yhY}jBmqOqv&x^1IuNF0C4(lEuC#1`T4Bci#n59ehCM2z{W|$O2W9#RE$YL^ge^AZKFw4k_e6nr%5YoM_i}{bP2+$OY#_tjtXt-=B^H{m+ZD)hC6=L@;GR|js;N>ux@Ua=&d*VjBDOAV>j>rz(2(76h(f4og=Rr9^kDgSbO{`b;X;xtu9xF&17QKj3t_O(K9RE_lIfW`B9RkRBQ>j^*j0-5rjP*k9U1f^6D$WBw!bNpMEv2_KUC3abpWhudA{pf75^Vio8IZcq!WH0k#%MMg=FrbPm)%(S98oZUP4`D%ee49&U|K|`0e4x2Cd;y)ArbDSbN!`WR>;U^X)Y1DT;i%#N@?hP3U&cPCZa>zWLYNpRSCR)7g03rU#v=9C*uLPbyL|K5{etA8sr#E&xH1iydn0M(gZry36hc&)Zo4i<v5(K0iBwhj}6{j@MjUag;O2;)fsOKs4w0WFc&tRv59uOod3C%vy}wN#rSnH(AafgsY^!Ur6B`$lc;lE{eyCgwE;7=<DkZf_R_Bupmz@B<`E|_A;lKcIRB<h;_(w<8pib_Zj*DnpcNvMQI74NmtG1xsV^S*j$f-I|K{s$ssl2l4(sg72>*^Psi_!Dx0n-l6WJSM)KhDH~$-H=j{sJAfHAE(m<1Cm$T=fvtkS8cY9Xf^>i0t(;Es;PV5t6KD2O{tn?6nOLH4Z@8+OG$f2J+`sOG&57s}PS(GPtK;l`B2|RgO(x>bs9|4E$0ka%}b8P*iKx7R#MgeZv5_V|M?$O&STrrB-xDW9?>QPLH_MK-|0>F~QSTIL*xRM&8(2j(vOF~dm?#;Cs)Jv=heL&sbwyZ|rTU;5k>rEVm1h#cDdD>M(Dl#OFe60}}R2a@qxNkLk=IrJ!|9RgcTHfS=B(;BK;Bb82W2ap#?q>Bm;!Cj|OoeyU*lh`FqlGh8c@!y!oc)Fgy_I5pe!SS^kxU{%qjltXz@>#_G!s$WP&Q=}?7<&yK<Afe#3-rR6pTwKrkKjdEY}gz*_E-hxXs3tE?Yqm)T;*AqdnL6PC@|pLhpxKpBnon8`2M7dx{j)TwMyNN%dw{Y^hdHt*o12JH;_F6c!K%-yn>w8U&SgWj@Khy7dcHISlG2<TD!t!BEX+f(G&_Y&%)Z`9-Zi2KT)Lqmr;ojRU^Zz>VhN7LJ?KYB0AxzN?;_mnB%{y-QX<1~j1tR-ag(W1&eldT5|}Yup1JlzJLRgqGDnN}0ZM-cLEX?n5Yi6l%U4g0g9jnX@}#(;w@Nt+)4g+**OzJ@h4#Ilnq5i3Yc`NTSt;xd4Y|`PYg2X*qAnx9AqxOl<~>|9^=OOWHa$_UkFW_1Hr-z{vXrq^t?0SJM}LvfzVuEFXFn9$lPv2HB<ZO0k2e&nUI;9yheOcR<~}Y<Zy3ur3t$N`NF)7@O?Pwk{b{xW{iM9&({tjsh5*NCjbR#MizfQGPQ-SJ?m2788`hJq0M^Xe25sjxnw^6NmEned~&xS?;9pn+C)xlyl~l?no)1?KV#)1rcItDpATZyIhz5jQp)naY>Y;l6+$wTl^37snSVY$~np|t>>?xDOk936J=?iW_Qe(#;0Fr)=Z;hs3-^VhZ{dTa1B@_=+q+wS7PMTg4*bz1U_w&iKchLh~6Y9rCUWz2e!1G@smd#y+?Ie-&)-smhTOhHjY^$Bu*M7L?3#$lpuN+x-01P4u@Jg4)4IH&MKKUNBd1wzTatLUBolCDk;a>$Z<mUypMp{rubUoRr4q+(p{4e0V;fJC*J}OfO^>8x%=8HD0=}dyGhk8Vj)o^s=Zxv5&63hRffKA2Mb`HVFbjEj(9WZr(RaT_1@mT<GZD1lT9iygW)u!KQocCw8;fU=?2ldP$XFLKotd+E26+7ZTn($nUt7JN9F*Z+h$WmKGO}68^VbKk)X^*7TG>mBWGgkn%SG`-Q_C{l|aGE-Y;Jf7WtNnGAVj+m;m?Hq<=Z_pKa}{qJQs1FDq7#&Tvhl4Ll`yhXXj&qshU8{B`SIuKWC&?tI%4K<(t#3S`vG1}b_rV>-Fe!dz(<930lzYQ8R{&uSl6gY=0rML!dQ;=t7J+G=FM!YcEbaQ18uDRIDFEP3oX<cR5%iaD5}4!YZPfO3Ou!ewWcaynHT-E`lBxTYF3_pI4o=o==R*Ts7W@Z$Dl*6(HL`PHjrLD{S=!rmR2KBIx9nx})rX61IK{AuSu+!B!U@&^824pr5pvDStn3_Bb!<^Mw>Q18QHoH?gN4b{3H_CRk+?-9kAp|@$}2j-9~muhc*W_6QCeNW6VX;Lru;1R01P{~_2&HW`cfziaPOWFxNz{l;7BTH@DR-)cpqC`|Q@RV<x`si@Zpgq`g!8Ap1bxk7#$}dzI9Z^=QZ}#ksR^>_euFVtRiB5g{pb0V3);d;AiWYMEJZO<U<^r#gG{i0te!qsdKJfI^{kUVtab|7x$Kak%5|tZtF7^=M_7`DYond!uKqmCPZnUbwXg{JvK1PGLxk)3rIM}ThU7HjMJnae*6;5C^*ocPE!3VurR=x-12)eEql=j`IwI0A4ALdH7Ld^kZ?15(DwUOL|2i|#7!k-yHIJiJAYvE0lY4a9G*%6!SnkTK?nnt%?bnxI0X5$ZU1t?8jJ*5tpvmfH>4e_#jP2%fq#Kx(l-ceoxpXNE&1Fz1rzg5=F=avbOomUjaF1Y#@x{kPJ7Z%zzV$C!(CG^d0D2_&H^Pvs4OXfHhIeK~c>+Rq{HP5x#blXIkWif%pG*flth5ai_?nT5Y`o1aF2^O#GQI=M|sEh5MO6u&CT%VfFv5b2Kb&TlfonaxOTp5;qndxUpfupjNX^_%hdX2&q0lG)Uu8MFlVX|i|@z<vr?sQLUJkdZwGk!~HV<hwv4y_e~aZ{!%BQImATnA<AcX%O&Q5{;_Ko6l0s)n;lfZTt<Gmg+p)DTH}E%Jw@Z>G3hqcr$X2StLCB0%_1>z5C{Z+_6>Vm#LyO&LCLN3as~e*$z%)`jR~q4_pX7}m4S2x>?#k1|CWUMd;s;EI!gBGyB1pusrZckp<4!zie2=Q#bZXV9&Sxv@gGw%3Pr;TWtvkthmU$7(C|<C<u4)A~{EtA~1Z!(3kHFdg+M>vxGJSyS~_!EOgZ7v>yvPx+Mf(G~U{zhr4OH*(Ptq`MsvHUAb4U3LQ5Sjwf}KDw3z;tFRMDM$7cV^<EYK;nq#GUhyn0t&XY@s?Ov^EbkvsWy%~`DTP6OoV>ralpbV$ojh!AZ)SXWUMe=5zuF+=)a3`nFV)vh;{Xq6}h&=I{ESK7V@$qMv(k(zJB+Fzt*<2pGo0Z#kvC4&aQpbtAG##c>$fHaLT4&%rG!*!GB5anu2w;`C7-C6p6T$z!U6sAa0_%H#Srzwgp{B4=sD?fJGD?wJhPR;AR}U?e&Y8vqciDY-^+^<Yy&fF8e!YWl8~}6LP!rdFWYkDfcmx+vv`DVPCE~kLM6L|K^Ve*>Ol=#?TWzf1~Nwkdz|(T%b3nK14(!GzU{%-?6u?2u8jHtcY;|KiYo*FA=@2zq(v1`Ic+HTp{=lacs2#_-NP0AAJ?^Cxw<}@_RoWC8-S4McuhP@D3BnUI1Yj4oz%$9Zfsfzh+Maqnc@oTDI|pD(y=p$r@99;@v}UBrQ}&0))TYKpe-wu;Ir>@Y!~gE~C<r>nUEma)S%NkV~vbL^nC;>o(gHn+hYxs7UlACPIF;BH5rlj`xjtmSA=YRMunpU;j43OZxfWw(7cU<@HJFEMGVvS8NS+5BP2K+pQ&hs)073e({VYo#0?I=>jx(V3JnCm`>2yH3N>~#7Gxg&OAyE-nfB8Lr+{%<AaW}JS%h(SrEaJbgZZC7ys;1WvHDO>r67e2=+c+BJI{$Nt#zO=r{V0@~C&crw>nnJDQn$HXQ`jWqV}!_u=I+qxe6<IgoE)j>QlkOYpvY#8&VB3$gJhA1Q%(<K_^jTl73kEO7oI>DuHZ+s|2MkI8zlx1;BM!@1pPz6O9;x@uP8!9%{qMy^(UgzJ)=Y&>%K5lzOExlMDxQ2@XVEMgN5j{Yj^gwqe-0x8#=e*SmO_qD@b>I8~Z_sFQGPUT~pNu4rhIDL`#$!dWEXF-iA0e<c}BRj|qA4|LRF0Wk0ex-Uh6*DWVCv~(3+GlEMqvGNt*|F<ly~<z#W250t*$e@vGj2s^IphgUy7Qv%%PWa1u9POhJXV0b9Fslku6xAikt1PHNocpPf=Q?MIlEL1wYD9<G(_8oJLY7bgD@$5i#L@z$*b0(DAydyu%2R+#}Gt9?1EaI&0H*F$Nx$`p3CYg1;tC9o8|=7Y&M~Mi8hAf*gN$ZQq3w4+CK7PXFD~XyP>s+H~abv<FJXI*VV%cpWF*^`p82Rw*9|1*3&Nzoa4SWgO^`w$Dc;gEvEJnXe16$h|wqClC~RLfw*HY$`GtS$qw4}8cNpE0^xOGRo4n@CqlNfwPUUl^BeH@P35ps;30irR2Xt-v8p{vlqi8yf!8$2NUC}rhxJIYC0qfnifNlD+nUQ-*jpoKpgF}G!U0OQ4RWW#C=UPPl2>{;0U9@|rX!29XB`$eo1QY$)YSa^YjoLHh*CuJ;KA*3vrM)&ewl@BJm$S=A6#Z$`D<}myewdnkb8#phTsHZJLPk@7;hJwNH(*6ba+f%lk8y?wHC#<%UcQ!Wkler*VQcE{Q<1lBkM6eXyrs|SI48@d4XMolxySz(`1OS2zF9aAXtvpP3z~k9hW9_wmqwzvXlO?{Ag^$@Jr-0bxYFZ*}}d%0bYJ}pyFQ;nC)rw1CM-UO~MG%#gIjXV|uHAkTS_lKH2sCUbO1?$zg98uQ2?p^p2MyCU4gr#j{X%aUn=E6HJuQ0o7SP(Hty_d*IuPMEtseD^yLsazc0GIAlP3z~MAdS<>)4!hs2D>8^h9+|q&UX(I?gKUTrGT315besjm;*b09D+@T=Rv9bKF?aXoE-(kK3^F%FFV3Fu3ssLmgsj8@E3-r*)tVnU~Hg&2Ev{Rpb{_UVMjZIX24qtoNzJr53%OSm|$=uoW_ZB_3R^O=GhZbo>W1W!L!3_sy$j>x3I`NWa4MG@l26$&gxf^-&oK|7YW8AGlH4&7sJtHi0-B#WBspdJL-ex6!eueX;emC}S;|ChVwJy6wDkH5bkEgd{@A-q`*>HAk1I0L0%Ta3lYn0Esu&|JlFMwa5BW3$*@Yo80(GkwDl&9TMG0UB@`Q$g61a>(P7;jMSHzl71|IdC0IkxkBF!$D_AJpKHc9<+ri1IMGnfnGO+XXh0SPTm=eqH#cmLNE`E^=tUg}|6UY2HI&szDsQr-x!ALnQgbWpQ~YSYchy9g{8-5#$vX?fD6jqllF9hrrq&he&1y?`t%}pskF7Qq#S+tZd(RlFrSDe^^Rh*Z@*7$pLy(TQ;>31H%`x?-Q7KyYBgxx>U*>E7UpHs=+^D=S)mu`Dn6gzVm?L%RpKs=!kV70+vq;F^v&U$FdRhl`%RQqfu3pT1))O>wP3`;THa}Bz)38_f}!j3sOc^@#6z5xn-JMgrpaIdTbx@C!j3k?fo*U(+BC-`1koC62dCw@!bTa1_veS%D>si(*3QdjgBAH3E-VJT&LiBlI^ae42EU3ak~|?e;x}1#g1Sx=(p$f>izqJ4{pAOrDFE+<$!uJ_IbNrWI~`XhBMd^5wo>^j8b4rk9L24rX1POK6XlGSErXbV|l0DXhappqCW=I$waHX`@jMt98i}yM+GRZL2e4DBBd*JMHg(5ZINhlZ1OeWA26ogi7zfjbUd-ML-K@s%rGYiRaC(L*Cf2?7Wb*@mhdxn5!v<VZ-PhkT<hr1vHdFRwQ^%$IAPYWFFbUk-+CqqXnjZCx^AnQ`R|J>sXDcX!y*N2;yv}c^Y><Y#?ZS!)Emm57PZy%;-clS)4P@Pbgw}WfFDjT9RFffUDw+6!SgT&XOaUoL$b~`>U8Ih(V`d6L0$vo@EZ4!&zYts2_6f22RiHZiaGZe{oO&FDDW)@rKPK$=YQ-U`Mm~da@}E~?&&juuc>BXJckTT(o`3z#5raXX|`Agk_&Bh>&l&^76V=BNA+JcR(CKGWb`*6BOUpq3=b;<2;s5zcfxj3^0pPFsSU>3MF{e*u5d8dnC?6t^EJ+{WT|f5kp%H~2+2pQ|D|B(Q>*k1pXCWbnC0{WMuiUYQ0zw1ZALawOhy=d9rhj_WZ<Pj&C9nw1R38KBQ>yKkh?Ss4p<g@tv*c8*%yflJ_QIYc!pnFG_O<*E9+Bk?sr}$5_V?m42t{|=jK$Y=E!IGsu*<k&q#ynwqkMwg!=cVn<0Y|r^FC!p@+VKKyGeruqGUs#I`l#GLQjm!OI`q{~Rlmy;~w`o{knCZ2Cs%<1sAk?%<=-UNQcf-sNN5ex;#SNI)ve*w4lee3ZS+1mB5AK=)lKJr4LwP05@>px81#0s*$18k=9cfkcH$u+0V?5Kexm4RM`={VjMWQ+PMjZSu?i5+{YTaiiNCc*`dkNj3Q7tm*AcN7k2He$;f_{HulCcX|SJW@qjGya;<z@`9}ysNp@MEFSMWbE_iOIQPO^#)L{KS7NgQY;2&4G-Fw={T?8Qg1uoi0mHhUz2cS015BD=^xSCx@oBA(>V1>8fl+SUcf28|<L)M)vvcNdaIT0uy)SY@i#`8YDBooWO4vaz6sVo{$RX<_Fr18;pJ1zM-=2MG^k*-?(>rTSg3FfRDIMe-o{b10(f-O$#r;wMD7dz79F==_=g`XY63*<UuWEVis+37tzsw;dRr$sqTq~yZBZL`y!48X9lvU1cQBi*PU^y<ptzI-wUkCnEBC|}kFf5nlhyUtk2qQY+I-F0?c_kTFqt%KLJHN-V|0?(vMyF7<(b-ucc55~BQXQZfUTXGitxta(y#@<|mAnL}%OX5#dMX_fju3wuU0Yo8Bc0M?gYZI1YSq6s=a^eC6C8N?G`b9LA5O|MYQ9xxoxul+utt_9s;9xDLqx6mLqJZk@Gm9oWnVP?i#siH|JD<iy7~Q*s4Xo8_wL_LH@0lgVO7&|AQ|e-?d>q*tC(r>?EJH>Ox7HXb%W?#QIrBatjZXN?(oz2Q37@uK}!Xx95hmwP$E%l16OOQoIAUT-Fjyro%1&3`gey^o9S4Qp!prf4&pM?KU3O!_7t^pyQ2K@4}7VVmE%IFvd*m3n)APyZD-c%0sv(AXjLX)Y6lR@w4C;VhoSEkMVk3?c4uob*<BsT<3c28;?`P4ZJ<llc}|KeXki~5a9=bw=JJ)!h;;gj&fZ~iaIb)e+82<<I;~g&SkK`ko^melV!pR&MA_4Z<Ey>~AoN_rB?V!p*ex|jQ8fp7T&cWzY;UM-GTZ4dng3#>pDLAouOkC`!x>iL7l=QF9BBU=Yi1f=s<Q;UCndM;!_{fF>qG>kgyU{$n%sYj18pU*w+}oVbsKug_(z4`K0q!}8<H4*s3v~T$Ake)0B#P7bG7drw;{@K=6Q~Y3X)voH8l5zj$W0aS#{#jF+9@Dq7zw!OnkGafNrK?4Nn7-G9)>tV&Kc}VYu5TS6l~%vwvBR^AmCW@!^!Te_tn9JnR$5Qq6(o55SV~Pv17?H`9%m0F$#9d|jFZ<M2kVdBL>Y7RPZy%M^4V-p-82bX*WP5y}iNlUt-3KkPc2ap~Yjj;?9(8xdGDcb4bZn%$_`CVKIRNmS&m(lXQZQQzgrLe-x>L|!0)$uccT;FdX~Sk<twKF$J(W7kIH4-Uwr`$L|Da9)w6738PGXnr0a<5`NP28S;k`mz#}r9Q^sXwW#~&F@c+aJg|@lS^7mLBQ)*=|>@N=fddaHa29sdGQ5MFgkPDm>c<PWf;dRolTT2lZKddDQz~`zCQdJ=qS78yj#Jn819>MWnL?Bj)Epq3xB7<c?Yi(@gU*BB>9LMw*bRuD<hUf=r+`QFTbGqfgeU_Y9X-r5Vmv%pSrgijT%MTX(jxT?KiHz7g)){-1JyE3mmW2noa_7m9NKyuZ7?&P}ooXG`;_A^^GyDoP9Oyr|M}ahL;UufPrbbHc^@M9hgq-oA+8qM>Y9WgZ!;-K=CG|8X3t(T99^`Atg3dFQlKu@3ZaTU#jK)0szT`DGnVF-drwKgl^`5<t3;<2EX)Z&9~{vo-LKASC^pCdfx|{zXF3ro(r<;<=%YrI4~BwO#5y>L~G#0$>LYycjUQzzSM1aI#{&N%tV6R)E;Ijd3@1nPL=sxI|nPXdtdlr9T;cwsgXP{$(5EdvT$rQr6D;S^GUT6`ZTBAj9c%tT`akhFD!A&x3=|m9N~&sWCVkoj*bs)Ye7;np)>k*H!DDA+JmPg7*FWqLDH+CZ76150R3f+{P{=_SP~Vj=eD57`rW8$W-rVgxy4%mU!QScymM2lP48N-NLA7^7)x?`(;O89VH}#M_-2+n2p-e5NZ)Klnn9U)!3O-m8f43AdH^>;Ybwbe>XjE~6R6i4tVAc{y|sJS7OHG(XY+tjsWp!Jt3{Ws8f7pdkHwn^!`lQZnV?HO?}ib~@$Eu4=S$pKg(l=}t;sJ3+@SBP&0gQ&gFL{F-28O*EQhe{wxsHfO^OGgrnz1ecb3PrfRB!O8t)V$kq;D<h1vL;IoNY0+6u1;8TU=JpC$cuI_Ruuk*78`Tin{_M0;SF!}i!3pz<<D*W%uUNihSA1q{FTM6Lu`&3PG$8D|>*a%P8?PAyG}Yf~0QODtG&wFRX}F3VM=Y-7IyR8MB?;Fn3nQdY}fH6za2;FvY?cY*4OtuyNx+Ylo>7^m|;D=RV|wG8v`*olwcN6@gbvv4%UCd9-eO*j5QVI{K0I>%{U{@tp_<p%~)lJCmIBlk`z4S_+RGq#Ho$PAhuMz{P*nAH?|ak6_6KDgf6l~x0Jg;5P_zG}tFh4`ewV_89FcLu1z<luFV>lJ*A_Y{v$PueceWH9Lt#EzMk?p!F!g0ho6Kam(@O?(53`x9g`0ra=1jV*zPP^r`P!k8Gez?i2Wj2{|x2#1=dNjL=qE(|Otr(`=YPWQ&-gbbZ3IWa{5O6yb7PI&%dUaf-JLuHy~S7n*-ioyaH99d2grz3KcL7EoNqy|b6-2RB9@*4An8Aju+^NVLg$14w+65>Z*1Leg+QocCbg&Jc*zB(eSC!XE3or@Nip<c$y7g{Rn;|@{`_HVaVg#p>_yb{se3w;_H#tSo`93md_HpnaC!~OgYe+zu;0K{YZfW-yB;wfT=1O#Q!dhTZMn#Fb4>|!)oSDAVg?>gLP=>2y6rxrUYV$Ww5`>!PQcr``<{?mF%oT~JB6RP1%O1OL>pNbS3uVL3T=!>=LXCLZR+}3{R!l<%FY$WQ$*OfF70_KlY-_=b#jYw;!^8x}iuvGOBnDreI4cADY1lusI)5_`ks&F@+D-KHKC8uh<-wX^Gckh3Ebl=0UW8rY!d}lC0bu+=xN8*hXlxrPlbSW`!gxw{%&Lez<msClK9#~x?9O!o4n45sS)W-`t1jEaG1kg=@7VNh?t-sL6^UvLH<jozP7=6vYLjbvk<ovL7CxbwO78-7AeuesTi-A|!`sFMa)QW?a9NpJJM|zjqOpZI@O_4i#5E<XqCN3nS3PDyl%@7jDthz*Xm9%LV9Q{xAf-C^_BS4cbk&ZrAe(_c$&)4Hlx@Q|k3+36(oVe237}1@#*E%){Cugz80%39(nl{d_jLVHsTjPi4W9AAY7olq_{(SKs@94U%8|gg;e!+rn-Qj*IoBxS5O$V`e4K_vKX+fE4*0*U^`ec;gv0}0yWM=YU0Uc@Z78ZiNe}yA8Q6`S&Pc78hF42_3hkr2&^IG3_Lc{-HZTG(;d%eh~8+NAW08<o<tzg>N{)uGn*^NplZv5JXw&QzF925h<C0tCSOY80ymS7a4;LNXT?mSN^&VxPty7eFIR*UvJ+qlGnM!XIEedI)4n)J1B{&jld_o~K<0YlG6-CY^#OQ{1Rpo%sCf$5f_`3z7wO@TWB4o^C<#(qC!Zo}zuftsMKLjY+?s4$XZ;}t5FMB*mkDRyHsC2k>=kqHn|IA87pDBZ33p&sM&Q4v%%3?u90AU<$YOMZULZAo`LIcVkB;O~756|_Q#B;TX#9=z5r(@=p^fcl%#Tea<e@_F&_TlA;i%0He`+NKw#b@$_+FTN;{#tw^p1(ZzQ3(HW{y+uH6U<7_`-&5!4Qj5x@FZaJ)yg++qFN7wewoy<ZibIWB>{giofbtaZIR6%VG|rpE(Ar%V>6eiYKGJ92O5iW+KTShJ>wjMTWP_c})m>%HXt=cKxgHm1CFMvVL%a+#RmY0Wp#EL|1TXfu-e&lRmu#epY%e6U3ByOnKG?cz_*s7Q0+1$PM7<M-v*Hj~P?|RmEvuA~WdP+%fX{x11d&!{;L%O4+KW5(tq)<=QeYC%eBM~zY7=y0UM?XvvW-{e%S+pJYG}~5w$@Qoe87Gwqh;&wxN2|<hH@DYXZ-Dk_We%vQi>hS&PD_gj<=q2N}uO{Qstz+J{JvrVpHc?$i1@!JLvjUrRJ8_PHEXcT=@}o(r0x+g2Sh<7|jyoLxMavtgp^bE}$v_SQzpnmw0{X+Epx}hbCcajK7}k1FbZ&dfxioh*B~U)1|z0=VRBHd7psC)a3iE*O{TvDlgA4mWcHwCD_-{m50za*0@g>1x{Q$D+34D3V^OqWE$uS(T|0U7;pN9V$u^*)ksk=Y51Q6L1}1Q5i&J>GF9QA@PHajK3Tnam^ZAiNP|gGI#3AEe$N7QFhu!SXRc^Zo>usI{K!qH2HYRGHW1d&^@%Qf+%x<{EpP?m(r;aG*DE^5f7t2~QZ&WS@%!l!%SUZ38^~CpKMhom?Q6CC69e(X_;by@A!vN?vod1)Te@S@rkZd5{~hhp31mC$J@**TZ0*zP)89+VrUQJzHG71Q%Xe{vUSah?UJTWLE6?gUPRLF7FF>UuabRmn^z#-RNob(%jyaNcVz>kX%$I<*uFH+L^G7qZmmtVwdA*eAbm*B13L;@jfm73le4F>;_tv+7VB)ADNyq+~f2W}yv@rj?vYkzkA7x>=u<r;GRD7|?$YKmK&YON>#Dk*F?>pKf!lriK)GUXh4-;t^@bkIyMM{o$Pc~9w<}7rC3|J0>myfA5VU0FgLIHdkU~mx^QDlr#+Rt0tt+pCPw_sYb=H!uo+<WVV(sLGZw@qlzF@iX`2*cE;{|p3C5sl=ZSyJ9Xu<RV{dVsiuXiEa<vi}NdIw(C%c5@$s!F?a83s_tvGIvG#dSfcK>j=CV936*U3iQoU`Bgyc%0Wo=9X1tyY9dtB`{|3}l^671zx0OTCR2PkF;_7ciS~{hDglPt@OGv=apioiOH;>uuJ&sD<5z75BXU&Oc(UG{i|@M<jk7brSaxJZY!hHm+Sj6m_V27qUS(SynR1T?Oy8cH;NFhvw@4lUW>v?C@}od?v^UV^Gg$hydO36=h7T<XYbephy-!*%gF#;_|FGTz^|fhlo2X{;QPMn7_&E(33(FIrP~dTRT$u^w>{FY(%{_UvJo#pJ+_{8!ePth>#9)AJ-$7p&HjV8??oW30Q?!wBh@8v()mUH|VnvXD$5(hC3S%oYqd}Cn^M^3{uZP+gV58<?NnGm=+r!roI6RG3KDE{KrNyr-X0kl~&CQt^s%qUt*;TKB**qLONz#z!Oak>+M^}0lUpgJ!3C(aV&RW<20_d)U>rC^M2U*hgz#w6@!TnMM_a$QFohwS*5M8Gh=2^?hsgNzx+sysSiCwhPJ}RAwDsu^E<!V65I&>_Q<6vE~tKeMvE&r6Q+5XYFEGca%--~YVA+D)ItOO7mD6W70q2#zJ1tyCJVf2LG+vZV-3SG?5Pz&#?c$PbSuBDr(6C4!1ITe3eEERrjWuz$K0JeJt9{pQp7DzU)-3%<gSU_ygUcYi5q_f7q)kl&CvH~eFJ$%W%m}ou$k=ch#wvRGP?ur}dAALL-Uv1;Urg|wv)?QpsnW>&S8i}_udHaUmqh}m+7>IqxWXuc*K7$A25ZlWfb;?`UKX`{}(Bq7Vs!HDn$$Dmu5`QeHKH$0imXq{~<GqH!DMhN&d6x8vZ5PaG)5<Jv2R}8-g-2VVVhcGJWtt#Tk+<Y<1lE7N{RB;YC|4@9ey^~Z3V5kT$`W-uu=YDib_wMLjkUvAh_!a4I;DWyz%)=Uum|~6B+JP8VCRF<Y~v8Vt~>2kdOQaqJ=YGX#24bKOag$`%_Zlra;-{BX)G0mMslU~h0-G;>wg9E<zqXEQDhfCHshRfmr`ruzXsv2tDUIO*g9c$oK<)(4Hxu4!q4r&=2bJ7K{CPi^&P`OgDRJ|>9kyKf;$|3>BZQ?q9)zvE1{W%sR}md2xT2ERl61@<P(LtA19x3cQG-vO&~KtGQ%L4`nlv)z;F?0`S1JVf}nChm3AX)g#Ur7_W%"
K288 = [1, 3, 7, 14, 24, 38, 56, 78, 104, 132, 160, 188, 214, 238, 258, 272]
K96 = [1, 2, 4, 8, 14, 22, 32, 44, 56, 68, 78, 86]

def os_cdf(n, k, x):
    if x <= 0.0: return 0.0
    if x >= 1.0: return 1.0
    lx, l1x = math.log(x), math.log1p(-x); lg = math.lgamma(n + 1)
    ts = [lg - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * lx + (n - j) * l1x for j in range(k, n + 1)]
    mx = max(ts); return math.exp(mx) * sum(math.exp(t - mx) for t in ts)

def solve_qk(n, k, alpha):
    lo, hi = 0.0, 1.0
    for _ in range(70):
        mid = 0.5 * (lo + hi)
        if os_cdf(n, k, mid) < alpha: lo = mid
        else: hi = mid
    return lo

def beta_lcb(vals, knots, alpha):
    n = len(vals); vs = sorted(vals); prev = 0.0; q = 0.0
    for k in knots:
        u = 1.0 - solve_qk(n, n - k + 1, alpha / len(knots))
        q += (1.0 - u) * (vs[k - 1] - prev); prev = vs[k - 1]
    return q

def load_rows():
    raw = lzma.decompress(base64.b85decode(CSV_B85), 3, None, [{"id": 33}])
    dok = int(hashlib.sha256(raw).hexdigest() == EXP_CSV_SHA)
    rows = [(float(p[6]), int(p[8]), int(p[9])) for p in (l.split(",") for l in raw.decode("utf-8").splitlines()[1:])]
    return dok, rows

def eval_panel():
    dok, rows = load_rows()
    R2s = [r[0] for r in rows]; ps = [r[1] / DEN for r in rows]
    gs_f = [1.0 - math.exp(-FAC_F88 * R2s[i] * ps[i]) for i in range(288)]
    gs_n = [1.0 - math.exp(-FAC_NEW * R2s[i] * ps[i]) for i in range(288)]
    cb = [[-math.log2(R2s[i] * ps[i]) for i in range(c*96, (c+1)*96)] for c in range(3)]
    ms = [sum(c)/96.0 for c in cb]; vs = [sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)]; mg = sum(ms)/3.0
    af = (sum(96.0*(m-mg)**2 for m in ms)/2.0) / (sum(95.0*v for v in vs)/285.0)
    t90 = max(abs(ms[i]-ms[j]) + 1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1, 3))
    qb_10 = beta_lcb(gs_f, K288, 0.001); qb_99 = beta_lcb(gs_f, K288, 0.01)
    qs_99 = sum(beta_lcb(gs_f[c*96:(c+1)*96], K96, 0.01/3.0) for c in range(3)) / 3.0
    qu_99 = beta_lcb(gs_f[192:288], K96, 0.01)
    d10 = 1.0 - 0.001**(1.0/288.0)
    mr, mp = sum(R2s)/288.0, sum(ps)/288.0
    vr = sum((x-mr)**2 for x in R2s)/287.0; vp = sum((x-mp)**2 for x in ps)/287.0
    pr_cs = max(0.0, (mr - 2.593*math.sqrt(vr/288.0))*(mp - 2.593*math.sqrt(vp/288.0)) - 1.3225*math.sqrt(vr*vp))
    cs_1f = -math.expm1(-LAM_F88*(1.0 - math.exp(-FAC_F88*pr_cs))) - 5e-5
    r_pear = sum((R2s[i]-mr)*(ps[i]-mp) for i in range(288)) / math.sqrt(sum((x-mr)**2 for x in R2s)*sum((x-mp)**2 for x in ps))
    bonf_new_lb = -math.expm1(-LAM_NEW * C_RATIO * qb_10) - 5e-5
    bonf_new_dir = -math.expm1(-LAM_NEW * beta_lcb(gs_n, K288, 0.001)) - 5e-5
    return rows, {
        "prov_ok": 288 if dok else 0, "panel_digest_ok": dok, "anova_f": round(af, 4), "tost90_max_b": round(t90, 6),
        "bonf10_beta16_1f": round(-math.expm1(-LAM_F88*qb_10)-5e-5, 6), "beta16_99_1f": round(-math.expm1(-LAM_F88*qb_99)-5e-5, 6),
        "strat_beta_99_1f": round(-math.expm1(-LAM_F88*qs_99)-5e-5, 6), "u2_beta_99_1f": round(-math.expm1(-LAM_F88*qu_99)-5e-5, 6),
        "bonf10_os_1f": round(-math.expm1(-LAM_F88*(1.0-d10)*min(gs_f))-5e-5, 6), "cs_floor_1f": round(cs_1f, 6),
        "pearson_r": round(r_pear, 6), "mvt_c_in_unit": int(0.0 < C_RATIO <= 1.0),
        "bonf10_new_mvt_lb": round(bonf_new_lb, 6), "bonf10_new_direct": round(bonf_new_dir, 6),
        "beats_039": int(bonf_new_lb > 0.39 and bonf_new_dir > 0.39), "complete": 1,
    }

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    rows, obs0 = eval_panel(); out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        if ti == 0: obs = obs0
        else:
            h = hashlib.sha256(sb + b"H6-MVT" + struct.pack(">Q", ti)).digest()
            i0, i1 = (v % 288 for v in struct.unpack_from("<II", h, 0))
            ok_mvt = 0; min_rat = 1e9
            for ii in (i0, i1):
                pr = rows[ii][0] * (rows[ii][1] / DEN)
                gf = 1.0 - math.exp(-FAC_F88 * pr); gn = 1.0 - math.exp(-FAC_NEW * pr)
                min_rat = min(min_rat, gn / gf)
                if gn + 1e-18 >= C_RATIO * gf: ok_mvt += 1
            obs = {"core_a": i0, "core_b": i1, "mvt_ok": ok_mvt, "min_ratio": round(min_rat, 6),
                    "f25_a": rows[i0][2], "r40_a": rows[i0][1], "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
