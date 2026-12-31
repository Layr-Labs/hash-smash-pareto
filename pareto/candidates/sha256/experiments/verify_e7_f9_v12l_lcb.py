"""E7_H941 v12l (_MS/_M0/_M1 m3 fusion, honest 4x_P2N, branchless r_b0+off[oi], h941 read, 105-site ledger): B_win, raw w600 LCB, 100x ov, G_WIN, advice, live vrf_g/d_chg_test, S17*."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB='06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|q-b`S1o&0Sc4w#8J&8Q+S_ZG(pmZcPWXrT>#rA<nX9i&R5xtnwEl*{x-at@4)?$ZB<KT7n1T@1Qz#AaAj$t)7S%Rr5wny@>-&7Rp4|M^QUB@?jP!A=Dpbf5gtPI_<=A{uLOk+=dmjq1zMLMZAZx(1^}hAWZP_MdinHENZZ6dN3E8<s6L!qNg8MDvC*9opX0Uj$C?9~tI9yZ_+lXe4)h=WSZKs?`wKg{Y8a_0O+jqazQVPHcoLUfny_o5Vs^tif{mwcj^xHO+;4Q2sm(qrVA8+xo938U4I#a3wA9T&b!d<AbX34z^&Yq3h)i&H0<W8wAi}z(#;pA-$2|?j=s!8fSRP0;xp&KYt^ISKbN`IjbuO54WD!o|A+zJCbf8*_!-m2$AHP&dgzWhCctoHs5nJ@2KfFMxCJ>hJu?zLgafSXuZ~^=X+4ycn8!gRc?v!xY@%r<jhkpay7i@K&5p?$*v+^B$1B6;oM~?N4^huu6lD~p02-QTX$k!YC?Ybr{ZU#`#T~LM0wp)&xHgVu3Qio7W?J*I);qPOFLu5h@gNmMk?f4srqD4`$2Y_3?&&{=;>&1lwY~xMPz$Qoz9rc2>X0D}?=4DYn4*V_>&w*sny`YuS8NR`ee819RqtyTlw3e@Vn^uJx>n7ahdCz(K0hW!0nBw5Iox%1n^3F~KxUDtyA%p)k%y+ImwA0)<+a(Y~$s}=eq}4du;*%l4==q=+clcF3|A^L^-O9b4RhwGdQ_|qIX;^S)3EPWV<Pj%WzCi%&98tJ8mWn8qV`KV*^rd=2FTTT;FPT4(!^%^>>NKm|=URy_#QwclBJs@6v?=TqlrGmt8E6lhmkO?7(I26oCXMs;3#2zs6hcOcBN1?Mjyk%tz#qS4vh{n9|8GE0jJVKvMC7Fk^iSi}<a6X9-@BDM3C;OLV4O2S6`Ats0>P~?Z?jc=N=vowC(`;@F9=9D=081-sOMt{*kYq3FcwYG$v@wCWJ(3debbIRscQm;YJL8xaQdo4gShU_yA(;2nnk~D`R|wKi#_Z~d!jK4eG8lX1x7&!iyu+W;(}5xKuAEbrWZaFLq#uI(T=sc(#c&6Ygbj{d<`a(ujQlvP)Nu%tp)>&GxRU3V3zA^DD?qAd9oW7f;O=Izcvu6(EJxM`*7G`4g#djzl0axf>{5cg0{ORi%F^*Q78-#J_fa%l+|se#}7jFtv!4)EW>UX=pndo&|4LKni|3zJpZ2uryXFp24aXrbd(hz3%v^C==?jcI!($i9q?#;-aYPD%d&Z`=(!h=BO@#c1%uvho#Ad<u7Rv5#T2O&Wj99ic|5r)=;;R%7u_1L(Yp^M2S)7C7W`b1%bEW;B?X@`ZXH}7^gN8Q;C&D*^b`;5_cINP!HVSNAQyUX*l_q;RWkqLzM3<+fyON6ykK8dqMyBPPX)r!hoJVvZm+v?gGQ5rk1K+ZR*jUpl|N?yCnQBbOf9i!3HtlzGyTs~8`K}#4kqYW{~R}X^zogeR~mcrg#S(t(m`L{zp?pIEV=K1bO;LN1+av!^`41`QlPqp=<5f0xovCX3kO5_&yd!j4WyGWGG-@X+Yz{Ti%eDdhRGK3E{p<#ckEcB*s8qQa=`xLev8{L3Uy{4l0IyW`OC86rZuY!>fwO!*&!Td39m00?%H)!601Awerz8ueBfZ4KMzSLg#?dm72g$Pv_!c5o3Z|qlCQL8@Zz!8jl?xkhBlj&g2d-`qH&&*D7g$aaDQT{d@ix#rs?+nh&)%N=nI#viBOcA(atT{bnT8hPZa~AAZa@Qj7&1>KM}AbtaWAxTx^bdEeZWPEXi%TE9W3^()GE&k!aQA?#95c0KO8OTN~&ojF{LF|DK99`bL)nh{5Fz-#p#wWbez5ptUBwa%L1<ftC9l>xwP)?sLlXm!iYag&229v68<<Cun{coCU!Jl?;XwEcFD+;ax<sO@FN2E`FZ?KNOrM^`CyKV(u_QUyD4w%wCSf`+-~6j)<T-vYC=Q9n%uXpOnr-%_WWrA$GDmYcP>m9pQwOr@%B=iY)Yfr)+QXZv6nQbXEDZYc1VU3S2SIsx!J6{Y6W8SBLzFFP|aWf<;dH`eXbd-8F4BX37dxkx6R|JtLk}vdbx;G?k@9vV0z%u^_ZePV1-D?~`aaWAu&!F{9Lrp_?DPsum-%v~We1Ex@og_fzpdr-yI+KMZADz{#mYxwnXoE%zpcmO$3Rvxljk+;5~+TOd3WCyBmW;^G0_o2$q>IG5Xt-yhj<2Kx~K=+u?Eg0iQGUu2Y{;2KIr1OCPOj98m0T0gqYw6J3HDchSMI%Eq}F%OTMQeryl0`$F6g126)$qhpErmG@dMQ;lS-kyC~ZlyBJPpOhk*{x6%zk_XaFb7&nJ3TR?gbR{-z7Wsxg8G>1vd2s$&Y-Y~Rx!Xq)`e&^0(g2lAky()o$`t=GNBPhoFbVxwNbH8gI=?&W5H)h(!kHI`$K)5I|Dk<#A(`Vl$#f)+@-&D>5<Z7o1h3VRqm*n8EP~9w+6#puwzcfYLRG>x0JV}2^B&$M~NP(jEeaVp6h3VOWJov*dt;JCBtN_mKx2)2R)M1H`Df5i{_phCP5%rm3*}o%)|);P}>`Kbsygb#Ythvia}j-CY&Z4!nM!|E{G4y4h}PJ7p(Ra$|lT%p)sFNgR5zs+NQa`E)<g{UO6_NrVm2svxHSzLbW1**oX?j{qq6a9qe~wML<{+hK}k~egD4`12_`&#*Cd_PFG13Ckj#onxDI#*r`M)_e7lQPcZYY^Lfrb3zo}-7XnLP6Z&O6C9yZNFHQ0b@c+{Q<aDXq?R%!hj+BYXO04n`Kkgpg`A)YkYT^&r44Ou)`AIHQNIyL5{?&rv@Rh0-0m$1L&03^#lYF3(bJi|)B`k3m;?CPCjhSORp!BeFz5nz?xT>><`?rg_6@#vz)gc?YH;7+so6#cjo&#B1JAH68z{2-lD9))8FwDF;9&4S4;{BRazW0}L|9hdP@Mi)Qb(tEZODw0rd-cSs@L&C51J}(ND-%%&5Qkh-FGfOi%J70_;(cI>6lyy<%8C1jwr;75_5%^~Y|`N;|BM?n0%1JDST_WfM3n}f<ER@YUhpS5auXgW?Xo=vo?ONbILbERxmkO%>^PC+ecl3_=RYksyA%X7TM9<oDxeH>gV_?0FVnCGtjsR*ZJQ8AgWKr;Y|LZ9hm_aiX}|FKknlxmkK<SWbHBHFECiLh-mktPhLB%@+DV0ne9<8Dp(|GMSoCERD}(hK38MYHLKQv>t4-(vxvr;9IKt41IASB<*5r=*hiT7D&<vHl`@SHV$D9CATTt`UX*p<1i=Eg$B-a&a*W_PC`FV3Y_Y`<JDnLEZB2;|Rs|79&FX<br5gk}R<Dx~~{}1TrED4Fz9=3K7xcJ7$TsOojx;(mqOusy!nRSGHK%-e|F7QzybV)%O+Z0hStvY15dse7{Bxp3#D%3c!bz1DU{X%NIR@X0GWfn9zsv>>T0V%R)M-)D!m&f6teYC#LPvQ*GOulcmoM2Nw^1JASp_t#5vM)p7Iz2RP+d9c8Z=E#>MpnuaUr}-5?0NfD<GB<aZ`0U-(#K|XM<7<h9P`tuI42DW+gJ1p{FGhw3BA2l6l3^ifjc3}p*(>D!mwzg)=lr=O-9AaF%|G2{W;e&Or37Z7L9~362Ziym+YEoVrE?g=b-j=<4YR<Jjz!SfpD%Em~{G$y1<CCnu-x$KmnPRwc>oH-84a8P@`ZurW1}_8EhP->iEG4#n8vTh|%blXJsHiUjVvBi73fe(ck|wl^kV2FyKRGxjf$#bvgLEadOR$-AJsBw+i-IaVNdCPWCq?6jm42gBpDi#7DgIRpbf!;0jfKu=yU|(FRl*Rd+dgXhCXl3>EuZ%U*>RO6=Cu3D>5SbYg&20z3xzwe^n)vipCrzyfo^If!_0b3FHcd9e0He1vVO8yekgMagwo4hZF2#khE7%JQ64HnuZ(+6F$Gk1cnFz>tNbS|L_*w!YL=H*hy^_**jy+JaJw*eo<_dvWh|8)^+MRLez^yYA>8oj0jnKy)6Ymw|VkY`@jO;<CL$nQB2o$~HZpVKdRj>24xd3qW=?$$5#=8%ue0G(l;{eg?H%Apq9?pQsh!TxG)XFY5<eL=f#+U6#koJ}!|ar#Cq5-{;mo1mjZ5-{>D8Jkg~;PrH?`oVc6396j;6#o46KO=O4<5YAWIClE$=NVGLc6W{Nah!Q<e;B?#|Cd}QtP;cOSdU3|H6smX>O`TI~G#~8dE7?<_0Av>8YTZ$H5uZ}a@7L^=hnq9S?e_FDE7j3&eOqAGByG8>z@Xiee$3Jx4&dKkR~y1eZtilnEgY5=h@shcALUXgaAhNpRWNcS>A<u6OUPA9!4FfC_ZXT(csRHGSC1TlDQcWwIc-(w*XK+h9ztNC5UM*(R^EYS4|yHix6;N;CA>tC#;P(Fkt=vB9vgI$i3S&OJL=~%tEK8af;>;42wxK0$-HT9gdEO#>^ftCD`LPoBo_S<b6W~kUT!!8r54%5Vb91yBGdxA1uFMo&qmnGT|s~sqY&jq6xM-7K;j2O^5t>Nq*`0;5Egp!VD5)~WF^(BNJp86k4@5uY(>hCiAFT^HjPRc0Ax>P%_|;ab47g7GFO(9tdeD}tav+wkkTC!VPnvpTuMmfCFV~?b;UWO?`Zg3V22YV=+=il!7PV&%BikIGdu;t!Ib{(#>M>1c7`bK3W>1HYp}I5GNo7=<}bch5esnueRY-5Fr-9A)ISg-fOG>TmMX>YHb74j=b)`+G!Sj*2wcMRwFeLj88;nsm0m1Npa{3*8kLogVdFzQ%aiTa$XpmQiET2DviokO7UTR=EeJ~46ARSjC+<(J9tO}koE%ZkNhdaN%=yYm!PBwb`D^{nbmJJ8Zn>fb<f5XXu23+b5aqR48d3eaJ%;=EwtM)|VS?!#p+xQScsHk{4sfZiFp(YyicrFN1^=Ci7X;d9dNZg-`olB_WzE!cXd7P)q8iM~cNl|;65INNOChwwJ1KbhHCYVw_7u-hVl{`yB?Htlq|V7}3s;a4>Jfb*OUM+)6Clm{Lxa{msQC9?`adyEoxibkg+8(NiwiK~lA;cdfFkLY<7%zM>q26JLXdnwD`8NsOO0q*_a+&lVMxGM28FoQ^7t%2;SB&!;arSw#mbCpoqiYSUEGgz82eUMPB`kSI9FPP6D2&lKV)dP*(7AYg$15$Xd0MJQyCI$W0{3r3<sVW7>GWEh|u8<%G-wte6F<HmAS624U}F|44VQV;WFjh?)CZdH}w2}yCUm$*P?0>g|~zxL&Tya*)}!smSZd8#jK$7jL>G+nn^cIFZOW!WbKcGceIuZrBnh*^6H2*DYn%eLEbC>>lf2^kXUXZyv7Ql)p<jo%;#46klx%&_AsvEobecaEt_1Q4~jf=qVTS}-!aar{x-#Fz}h$05{b~=yM^wET1rT2hRG-NrPLY0L@~8YkpiP%3uaR0J1m~HuB?UoLKV3yqjYB(fljShc=zt4h%AU<Ia`s7aZxn>y%O`mRqN`jX$9E?(?e=ndNiB*?|O?$Iqo0;=ew&gBZZ#LISR`W_U1}^jXeCs$p#Cn!k-~Ri4q-Nb&(#Hnp{nEU>cR_&s`J%T$MeXxJ}b_s($P%H526Ea!{eI+?udwnPymJ)q(l6+ZfOVf-X7pRAEUK=B6E%>^vp27zCa0mCG_N&Ock)RwUC7hy}|F&>z4q5qTYqMJCn$e`q#S`PPBFD_cy>T@-$CFVWd<{|$~HQLn6GY{M$~EYmN{{1XI7?r&OjB}i|Y2^LMxOVjo}>rct~rs6Jz<gn?zVXafJF;;CPgKpTG9p{)v$2)t2BbC79x@9qE5b|s9iT5izpp(JV!ae>?QRfmWT=4_{R_r|}V8zd)Ug!wD2;_z~IM>b`CYaCV5XXS_6WlMG&*rNeD+%sDB?WAz3aSUj9CC}}0zAcOm#T2`)!@!Wn1ipq*QYj)eqSb>L_m(z3hkjxJ{zxH0i3y*yV{S+?bZ|566_YyjurTClfW`PPxrC_s#-AMCHL|8iF?mLzWxhm$ubn1u%$#OP>-VfR#ns^m1r-wQ7{ls7T57Kq%fXanPTFf#n$$%JW;%l^u>d*yG(bT|GfdJb?c-fgr;w=0P;ASCnI{Dvap2Uj`8Bm`Z2|}3nU}a+l6uan!h!OSsOGBskZ4R&SSjxBm}w~gIHo6`mznuYe8}ImgnHvrWm9B9F%X!uVfU!({v%HR;gzI2)4HHA@c?XO6qRROz%3DJbD~x1!9mwAwMb3D~~t&ejvK6WVkzx-@y^)8(b;|tZp7z_Na_HJ<@nz$sJ@&1=TfKKe`{xqx^*yw7EB@Iui;QAO5vxz>BH4ZKCn(G_oUSEpEwt>>T>=4=kk95ZxrQM?^iu0&+FU;wQ55e^=b#o_s<l7CEW;L*+X4eM<Wv=skhdXr>(srY{3QIg@$0#w}NN{zU<NzuyEMxvD%D%FzDa1NeAk?Tp%@a=tW5Fq_>U%GD?q&+a=lW46bc4t3LER03z?v@ltmrb%!&a}~p8eQ>7UC(@o(F1rwO-e|WlCieA{(8O*B>RU{wP)`#f3IjZ>5pmsQ9J?1$-7~QOtG(8+vlR(mG8peHZMUI#T!EtNJ_HnfoKP&a&p~7D5}4vk?vDpyvx3KkH67`iD0J!Ey+{A<z!LH^eYs|1ElDb`Om6^hQgi)V+jly}YT!Sh8)a2RCZ;AMi+S&4j$OSMU5w?i{|qjo#F%;w-H2dur#`vNNSZZ0hehVybjd5iK3~x>P_ucAkEiZVL9kdd(zrwn2?9m#(!P?LFI~nks&9qI_kvWt`%$zB<Nj%tVm~A6($o+bj-voG$6~^cmLdZt*7-#k#wIszE+;h$gd51uM>c`U|6y@>q(d<;!~Hc9HB+mY>;PYQ)tUXTAlQNjCA<m&2YQk2mYFM}VcTzo@QD?+^$u<96_n{chS6j;lCL5frbe^f<YoH{YMxf)Q@J8kF#j39Aq|{*!g#Cyc?}s)pW#FO4u9yZs7uw*;y+QF=Saj37f-WapU5vEUzl4fe5m6$^8)e;n_OE}G8GXJP9tB5GA=n1C6zY-v^7NAR5<l@{kt@yNs%0}%EKE?THSJSNhb(o_4$N(8ONk<ISM#5x#LP^*yH@HtAjXz-uc0Oiz#nZ-QWBf8seiE6$v42SmxZbVywaZH{w=p(gL%DUG#K%H6RM@2T7De2xXbqO<d2#nv#17w$g7Z+4zrD;1?I8%5NA8qJ4w;Ddnm=-V!Rmu#7uN6jC<~s6SV*FA@T~l;W5evPqWg@AO?96*c8ST_6Len!)A05dXT{eZ24{C3oSQ<Z@yo$i+H6JD|+MlYE8z17IoGU~9m_oFa@5Aa(KDp`n3=N%u*yqE2&DcGuq@il54%o(5}j7VjgE=*aeUA|3~PjX~CQ^)TeN@PlK_ornutDk&Te{(p(x&ocx&!55Tfn=%Y0CWmhoM#;)aO}0~@Dfi5#;Qi;N_W5qKV!CCdl@Y=^$(FH*CIKn9`#4+oKFA>vA$7%BK!Bq*H|B~uQndO7Y)y{?6wg0giuQRvQA_q;IVkSWvp?`^04pI27O|L8m{I^p&Ti<X=4#>@gzhv;@W~8L^W?FZ)~3m_OK~~ir%vDQm@iK-4hD1BS5W)Z*vy=jE}iXBln_{gRhzxOcRoOWO{KCaB^|*r?90usl?3J)_hK|8EE>l!jo>YqxRa46;G(b~sHDSMW`G_*6NeXjjLJS5@PA$XF7*B'
HB='046j*-L3nSN<KEmha*cZT$aTS!Vinuxru*E%+fSWKgJ8>{JlU|*Bxpu%@%oTuXK%Fnh7p`{XO}wq_?}E`guX@!b^dC{|&yH9izc-@jn|{`cBYMf}q))JYz@)gWmfzrnnsx<Gt}(!6UFnMQ-*eeF3cd1@3&6fe<1nR68$F$L*XQ$PPfeM={x;nhS#8+EpS~i!G=U4N`-97rU7!Q?#UpgeCq#AjNPCGA^Xizw$F6y*voLl_|b38-*0LF+ZWW+xHX9MMudvp$l1=Wc?TE?HI-z9n*cR%_{LXCrP+gsOBi*$hT&j=%~>1-qdaAUAqse(*<qvR|KQXrbahqHI;if)MHJ>Rw`{=T-j?gI3d(QU>Dsj1SCf0YM}%hN9tW$06J}HE#3=2X@Ha>;bHvwH}LPX%{*dh`<ZdA^_K?Hm5DHcZ8iNa67sa*VOc}B(nD9J-kTCD!*+D|iY0a|VQ)TY#OQ{TN*Jm19h=Dc#JsK&uqBiw2hn3KANS*Qria89pP$fZwE~I|^%)#i0v|FI3x;2CE%RU1D-GX5?GMruKH;MM$Bc}_757${OQ>;X<bw1zXoz4w^EE#^r5j4+c?&9kIBu91l`d(wci+oapZw5}x`N8XsHDqlf>7jdhPm;=v5}+?dya7My;EFWi=pD(YIa9Bs?9Z1?cj#6EY@}NhasaNQMVeirle)iXFO+KvpLa(KvO)b^D-Gdh>2H2wYx%k`M7#yX!8)%tt0;QOC}^F3c!;_g%O#G=jx`ut2)z)^YuiAQ*)uQAOJ(6v0^vHYFY7ky(J3#rhut`|K?Pp{9@2%eX9Coy!j%zKncD^2a|I@`cdy*{_eWZePWQ7xJ&==Y*5c2(1$;Be!==5(s{(QLeo{6C5aI+tp0rnNT!^{AVA!F=2U@I5z9qb4s(046Mi~f8<3a)!b-=jpxwN66?NElqW5S3=XTB7Z1&76EQ+2u&QfivaHuah6MHk~R*0mZ)ekwNX@xjSdk`b{j+0s(f4ZF#V3q8E-gQl_^~;;LvTPK)>ywnVEeS0B1a5{e9iB}3d=3j1IE9fas_)bhljjN9+%Mz9`*CjD!3KLNPnjG04E7zQjZFeN1Js;b)q+$zrMRb_(N|_F*)qR>_Dk!S*|dxPCWYWZnOMrH*nP6(T)|A)1ESxKfk<XFmu|2*Pyo4jp5=qtqg0;o;6VvidDslkFfuM-GOUx0-a%L>2s@pONAKDgNDD{t%G+Z`>HX;WJU}pXVw4Xgn<sha_8AVBB0>w58oq9n<u3dtss^ldg%e@%<lIaLv@j{7a>ic){Z0+`jK?*v0^2`ZX~x8Yve90o)y)gSnm;{C7b~%aWD)y8ic{=A>KuQGUVFa>K#73PC_I}1>e~VZ21!&{{2kUJzxUWoeeq`8lI0QO04gxI;xQGJ&t7pfnk?A}0M|<zaHUD5;nCZCV6;cqp$0Z|7{m<eMd7fubVF$1?QnEkMtd|+>=@PK#_IeCzm&;pi@-B`XykleW1@#83B&92_6+}zm*nC-pcP0UZ~3vj<f^Bve|sP*K`CPH{0vTcwpufD;3aQroH)~VJb`OS1_&cb{Rr2kmlS#z)4f$q(Gwg_5%IW^A*r0WV_)b0p3HWXsV3r8GDQ;vEElR^R}9?`2oHO!;cO@>xC`;@WWJy{Vt}rg3L79G`$U%g!5Mj7q``|6q((eo`Qq6#mC@X41zfS_9oFfVIkYoSoP4eiH<&L%7y1j1oH1LVC9)D}$~O|at6EtKsROe|XMrxf(KI+QyocZBI_<}~eeTt?b%@`8Cu473oA12N8}VthLB0s>om0$x8SC6k^N2?KJ@gT30S-!I9;a156rMl0<|8+n9bVH<gdF5QYb<$aD<;rUO}{4J^=gD0aie(RtSk`Uz18HYcc4iPS3zAi>baT8Y=8{yi)%%%Df;L?#+Bkd%n&6m^d5#a-4+2kT9)eQ;lc`l9M<A!^>CiO(^?&8&B-wp_R#_Qn~Bs;FpYhl_amiS4`hY9kGZN4Tb7xvCFSGuQ(2!QnxbFFhcje)BrAD?w&<`C2+>4+X?N)xsuhfkMb=7@GDDM*MfQroFt!Wo2u3P>rxw|lK{>FY3BgSK05Xh7>fKY&&3bdo98YrI4o!szQBy$;%o^ecbefm+xcYL|gkl}OK92SrV)~KHJkuH%%<2yVk28eAASHUa8(W0_#K<JZ&hQgU#KrohU-m-R#kNy->Q=E)n=JE!jfUeE`r^ujdC0Vq%6*t6bMQ4boa(maT@Ou<QkeSSG=JUCoj$KNYmm=}V`0SJX%A)R#{3tH6;x~@@3LUQMEvaq>FFTM#anS$EjDJtD^ue-jn>Brfe0AYBLK2jHioLBBwdTH@%xIvhHLy>8~2y<(F!b7GZ@3}(p4rE@R)hxQz9FAY?2ySp+?{vipMm%!`QzUPo>^JIkH0EyZkl!-M=AcB~`9HtXfxuXdB3`(6|~W%5RyJtA-iiPsYqt=OsJT$`2McOdmqCfSZTC4jrOMJ0Vx`!CW}4pC)XeR2FfDfaf!h8ERB6Z%tT3WLQDY=eFA)hD>Y6_@VZ5pzbNWBX_lmryvo8_)PmeKb8ug0^o*xA{{2j;)Ruk(fFdbWtemk8|ob2t5k1ql9e<8l%%#ludw2863HB;3R_7oA-6Yc=8(Q7FQQKy`$&AbrBPVXIQ=s~gYNW}>UFtL(<o+xemcE`?6xhj?wAjRYI{>a`7}j+Gn(ALAaBo*^>-9}GI!+YWbGHPF=#dpZZQG|LRtRYbPm~D5VKL06Y%^t)RU%1nI1n0LSEK0j~sAEmSF!ds3|Xxjt3>3u6;n+I^R)SaJI#uN0LOxEnnQi(3mvysl(6TZ{gR0+3Gj+C688-koixk5a!6yGCd9OKL6~!1OW'
NH,HS=1024,"114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=5235,2048,264
BWC,TGTC,BPR,EXG,GW,CT=471147324762,64,95702168325257012209596545,26094,23758091843277485,"77.338726776431"
H941_NC,H941_G=8922,2976
CS18,TAU,OVHI=40000,"67.736238212045","67.700293052094"
PS,WS,OS,AS="b6df1956de7f912275a091e77d7caec51fadb8b09fae1ba6ce2c17191a3e8d58","bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292","2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97","2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
M32,M64=(1<<32)-1,(1<<64)-1
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in [n for n in range(2,170) if all(n%d for d in range(2,n))][:39])
rr= lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0= lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1= lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0= lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1= lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch= lambda e,f,g:((e&f)^((~e&M32)&g))&M32
mj= lambda a,b,c:(a&b)^(a&c)^(b&c)
def fixed_one_lcb(w600,alpha_inv):
 n=len(w600);sc=10**6;rhs=1
 for u in w600:rhs*=u
 rhs*=sc**n
 lo,hi=0,CS18*600*sc
 while lo<hi:
  mid=(lo+hi+1)//2
  if alpha_inv*(mid**n)<=rhs:lo=mid
  else:hi=mid-1
 assert alpha_inv*(lo**n)<=rhs and alpha_inv*((lo+1)**n)>rhs
 return lo,D(lo)/D(sc)/D(600)
u3=lambda b,n:b''.join(struct.pack('<I',(b[i]|b[n+i]<<8|b[2*n+i]<<16)<<2)for i in range(n))
def dchg(sp,c,cd=1<<50):return(cd,0)if sp>cd or c>cd-sp else(sp+c,1)
def vrf13(w):
 v=[x for q in w[:22]for x in(q>>32,q&M32)];HI,H4,HD,H9,HE,HA=1<<31,0x18,0x80000040,0x100040,0x01186a41,0x06020000
 d1=(H4+S1(v[26])-S1(v[25])+ch(v[26],v[24],v[22])-ch(v[25],v[23],v[21]))&M32;dm=(mj(v[20],v[19],v[17])-mj(v[20],v[18],v[16]))&M32
 m0=(S0(v[20])+mj(v[20],v[18],v[16]))&M32;al4=(m0-(v[28]-v[27]))&M32;z=S1(v[25])+ch(v[25],v[23],v[21])+K[18];el4=(v[27]-al4-z)&M32
 tl,tr=(el4+z)&M32,(el4+H4+S1(v[26])+ch(v[26],v[24],v[22])+K[18])&M32
 if not((s0((v[10]+v[31])&M32)-s0(v[10])+v[30])&M32==(s1((v[14]+v[29])&M32)-s1(v[14])+v[30])&M32==(s1((v[15]+HI)&M32)-s1(v[15])+v[31])&M32==0 and((S1(v[6]^HI)-S1(v[6]))&M32)==0x01efffc0 and not v[33]&~v[32]and(v[32],v[34],v[35])==(HE,HA,H9)and((v[17]-v[16])&M32)==v[1]and((v[22]-v[21])&M32)==v[0]and v[25]^v[26]==0x01084801 and v[18]^v[19]==HA and v[23]^v[24]==0x2200 and not(v[20]^v[18])&HA and(HD+d1)&M32==0 and(d1+dm)&M32==HI and(al4+tl)&M32==v[27]and(tl+m0)&M32==v[28]and(al4+HD+tr)&M32==v[27]and(tr+S0(v[20])+mj(v[20],v[19],v[17])-v[28])&M32==HI and(v[1]+v[0]+ch(v[33],v[26],v[24])-ch(v[33],v[25],v[23]))&M32==v[35]and v[36]&0x8000003f==3 and v[37:44]==[0x3ffe3c0f,0x70c05,0x28f,0x71005,0x26f,0x70bc5,HA]and not(w[22]|w[23])):return 0
 A,E={14:al4,15:v[16],16:v[18],17:v[20]},{14:el4,15:v[21],16:v[23],17:v[25]}
 for r in range(17,11,-1):t=(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3]))&M32;A[r-4]=(E[r]-t)&M32;E[r-4]=(t-S1(E[r-1])-ch(E[r-1],E[r-2],E[r-3])-K[r]-v[r-2])&M32
 if[E[i]for i in(8,9,10,11)]!=v[6:10]:return 0
 for r in range(11,7,-1):A[r-4]=(E[r]-(A[r]-S0(A[r-1])-mj(A[r-1],A[r-2],A[r-3])))&M32
 return[A[i]for i in(4,5,6,7)]==v[2:6]
def t0():
 dc=lzma.decompress(base64.b85decode(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=u3(dc[ML:-ADV_LEN],NSW);adv=dc[-ADV_LEN:]
 assert len(rb)==NSW*4 and len(adv)==ADV_LEN
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"]
 pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:
   k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+H941_NC*H941_G+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
 wm=sum(w600)/(600.0*NSW)
 sd=math.sqrt(sum((v/600.0-wm)**2 for v in w600)/(NSW-1))
 lo_m,mu=fixed_one_lcb(w600,1600)
 _,mu256=fixed_one_lcb(w600,25600)
 _,mu65k=fixed_one_lcb(w600,6553600)
 hrb=u3(lzma.decompress(base64.b85decode(HB),format=lzma.FORMAT_RAW,filters=F),NH)
 wh=list(struct.unpack(f"<{NH}I",hrb))
 ho=int(hl.sha256(hrb).hexdigest()==HS and len(wh)==NH)
 hm=sum(wh)/(600.0*NH)
 hsd=math.sqrt(sum((v/600.0-hm)**2 for v in wh)/(NH-1))
 wz=(hm-wm)/math.sqrt(sd*sd/NSW+hsd*hsd/NH)
 _,muh=fixed_one_lcb(wh,1600)
 core,o18b=adv[:192],adv[192:]
 w64=struct.unpack("<24Q",core);o18=struct.unpack("<18I",o18b)
 assert w64[22]==0 and w64[23]==0
 de15,da15=w64[0]>>32,w64[0]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(mj(a17,ar16,ar15)-mj(a17,al16,al15))&M32
 seen=set();p144_ok=1
 for i in range(18):
  for j in range(i+1,18):
   u=(o18[j]-o18[i]+0x08200480)&M32
   if not (u&~0x18600d80) and ((u>>7)&3)<3 and ((u>>10)&3)<3 and ((u>>21)&3)<3 and ((u>>10)&3)==((u>>27)&3):p144_ok=0
 for b in o18:
  for k in range(4):
   da=(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M32;db=(da-0x00200000)&M32
   if (da&0x001fffff)!=(db&0x001fffff):p144_ok=0
   for d in (da,db):
    if d in seen:p144_ok=0
    seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
    ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(mj(al,ar16,ar15)-mj(al,al16,al15))&M32;dt=0x18+ds1+dch
    if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000:p144_ok=0
 wb=list(w64);wb[10]^=1;cd=1<<50;vg=vrf13(w64);vn=not vrf13(wb);fc=dchg(cd-2,2)==(cd,1) and dchg(cd,1)==(cd,0) and dchg(cd-5,10)==(cd,0)
 ao=int(vg and vn and fc and hl.sha256(o18b).hexdigest()==OS and hl.sha256(adv).hexdigest()==AS and p144_ok and len(seen)==144 and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m,om=100):
  ovm=D(om)*(D(-70)*ln2).exp();pw=m*pt-ovm;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu,100);_,t256=sc(mu256,100);_,t65k=sc(mu65k,100);_,tcomb=sc(mu65k,1000)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,wz)
 return{"n_sw":NSW,"n_holdout":NH,"w_hat_x1e6":int(round(wm*10**6)),"h_hat_x1e6":int(round(hm*10**6)),"welch_z_x1e3":int(round(wz*10**3)),"lcb_m16_x1e6":int(mu*10**6),"h_lcb_m16_x1e6":int(muh*10**6),"time_m256_x1e9":int(t256*10**9),"time_m65k_x1e9":int(t65k*10**9),"time_m65k_1000x_x1e9":int(tcomb*10**9),"ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT),"s17_ov_ok":int(p144_ok and ook),"w600_shas_ok":int(wo and ho),"adv_sha_vrf_fuel_ok":ao,"lcb_m_exact":lo_m,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3):r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I= lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 h_iv=c39(IV,blk); assert h_iv!=list(IV)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
if __name__=="__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
