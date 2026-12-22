from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8431,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="0F#1GD|q}hpwaGS`lW{[2v&dNYb$~4{fT8voO64rQJFdc8hrww=6C0oR_[.|{;u;W/]z@|*j,rU5-Z.)D<P7]4YD,OZ#*qr6PYS<%Kg8b;%+]6/4KJ]-X+4nOpT)=U#%7F<Re@.,JKQ3#DHk.7T/=hw7GG1RdTDh3^<t_aQofmAA#}a&9,eoG7.H52]EFx>Q<21.UJ}Qy-F|J4uw?8:X-wy[d[A)B*~p8kc~#}1~UxxHNb1sJJx{6tW}P7s*6ovdV%Y.R|rZ#[O~]s}Kg@IV=)*?~,/NR8VkdUoYR2Z&i=79Bu2T7pPos>/.V}g:9Q:MG#Ydtt~[5ST!L=kx7F}l_P7MCgSmQ1(i51{ZS/IqvZlkMq:B(68a4gx)j@)9L2S;RL;wBgwIcPo`29i!Qx9u_+)wOv~$)>e<w62e`6Vja0BEk66@P06/Bx=0h+S(jPy.JZ-){67W*Fw}#fv/osm>Eb(`hFg*b+<pd2/z,@u$St<ysW:*];cn.imd8|P*{:~~_LEML[ihi!6#N(cy_dN{0g.BD7r7C~2TsOtodx@PC/<6/E.>aU,Dc`e9}[ud=7%HU2N9(=x.RQ9$+k(|V&u{!g_F-;amu_nBv.!B^gaFR7=(?r(GsJ!h]5iPIxAe`X<lpC7T-Pt,J`+mD]92)Sz2&e9,yqqI3<E/6yA:CqJX!o1r8+.iN{p6!<xu%d5YivdJZ~>mw;nzAj4=h8To6R8;$#^}q$WC)I@~N#_bGnzKBwx`,.#=8!AM.mN1&CQb8{6]xJS_X&hW)~WWLP)@),0-:;KIuW1?P_vop8<a}dtSx6F3ABq39kz]Ba][0ZD(mM%eol,yp]J/(Vh+`q[oqhxM>Dq-zzb-pLp|nO{`zJR$9gW>y>i5*MX]jv#)o>)t`a;:g5d{CN1rD+S+QfQzqbEY}1VsmOg@_n}l,?1r^H@kjcZRB]9N@/Aa|M+m`{j>u]6V4hbcc4gyEF4@sj#)^-H;.hK^?|B]oJiWfgg0YT|DnEJ!-*U(#?vXx8Jv2ItNz-59-9(?c[FVA5hjkdYSuN]8swh%O]B(otoG&7FdbiJ+bG3RL0Xoon{S8B.Aw./r0WwvAN&(&#~[o5N:@<{-({jh2wM7Gondq~6:*ZHugf8]a;MPIZRbyOp[M*5FmlU<3pAl,Hw+GI4O,t2-`3*vFK73INufp*5Q_:iT)%-M>W9W2~.n*av!Z2JT-I?9)CY<+.+,x$VD3(#e?fbGM6>]Op}cbFZ^yz=OC<3El1peMwGx:H#<PSn)O_VNNa`vtXXFeG)d~4fl.Up`!Z(PO:2KSbD(fXVJ$%zxOe(q{G2W%J_W:!r3{o)+/OiG!IGmzwH~tHoS,*0NG_l>DXP/$~}8Sf;<B|ES8bJ!y&SN[EaO0Hl]S3E@S(t(_YTy5OyX|;B5IkkI*HSK`#Ra3Hfp`Mmlr)pB;bQa6FT6cxLV-O4)D<[KA.`jV0g-BvM|x[L}0@(_wamw_xMIF42qR8rn|xYOG`LEoIrs;SkY)GJ@J=Q6t)~OG4N)oz0]dyj2sX1mQGt@x)F^$_$bt!=@>,^l&C9Ib0jPHJAtb?Wh!wo#deo]#W?3Ig`_~gP,W_nXJq/h.zE^dsca(4PMp:UVS.]_y3<)N7mnPfL0;D><{S8AzbS[b]R}/i1#cm%2t*jPxV3@kn1GATi2c.W3hfU5NGMMoCeC!7H)qu`_$6c5N[Q6-/6Kzj`9kk6Dj%ghk[~xH}_1qmZZvQ/7{t:Jk[|Tm:M/bF*(i%p^)mNbSG{Y38-%yD~?Ossd[DA5NLiKIH*I~/sU5>z8!iFV^B8&+5JU^BZi*&CfJW$F6+_7/jlmR*paoU~KzgQ41>OfLbPHxJTDW+_8@nH=Po8`p@3/kH0V@P,>>%GY2~)/MY@a#@`@pB&t~n5V?-NPl:*;y1WDW7T-5vlehM(6@R,ep[$-}$2?7B@@hm,<Zud{tsa/<IS*]{7jx|<:W}q!byRu$&e6`628N@oA9JV@.dqFN3/leD(/ZUGIimrpX)=]H}xN{Wnht.H25&+Ue5]>PUvs%I7aU{=(-u+Z<a#(c];=i&bvM[!+*]v^hKOLv7O$>4+5nI2Wm[`lt740Lzg+kRIgR9%V&1Fh<?Q`/&Z]f7MMYuOf/aD$vGYL8}-i=_aLP%v9kBz7gP!Jy)Dry->P3#zm_1Udf4K%{3ynh|BvvKNF{]G/Ty^m>&!t=[<__$`veZYU6a|KJU!7VY};d!CtWpM@shf1t~v[um(^*4faYLb`>6K}7xDW.{MAyfL5t~3vY4aayH!c1f722<8C,xLa8u!;ab48e6m9{Z`E6-/0%onULT2BrGqirnRd_}F88>9[|0-ri>s]Y6{]tgTlpOiq~yq%M78g=C6$Gb3d:yLsF(-^j{[g)VZ2J3Znv+DY>+#!kU/#?LO9oQCGNTFdoq]Gja$lOz?DkXP^bLv:IM9el6`VPwUOCl1d3g(#g+/qDyfedk}defN4>&FzPlmYI#S<eY7|b%TC>Y8n:cD-w.={]EaUb?^eT.BaInj?6.0[>0]G3-c>@DH0%2I&&&IgZ=cr`{:UP-J->g]K@EU-dBPOodi@+j7QI6~1j(EHd9,lFrEkM`sUS6>=m{+yD>PJs^&|2XSV(yD#_TX[PNb/)#3=RSF8Hx5T<^n<;YX`Xg%Ti#]w=Z9ALUPY?VZja%n0]OK_}V09ori^c0`.qJVV)gR8;D%(K|71Z}yic%hx9Q+xLFcsvA~x?]ALE@VyjSeW{4_X*I642!ebuRzC{ul$Hj<%1js/dZz1go,ejhl9Hp.fg.Ja1_J/g~Bc`BklW>Y!&8[oY|;Cl!WdOvFJ5UXCJ`d|xF/q8HUt]qcL{Zr<YD,9PqL]+ALHPZ;6g+L_eSk<Puyl3:=_*ZBA3oOOVX0#/U[1{5)uyO}e>ejnve#<Om&r@/I<O7;Nu/dtD9#4@%M#f24|pZjea[%/=2ecOegLp.QIh((,J.R#LxKEs*s91rNc0~(J7$.8huwieLOFcdL[ACohmrA7(TI}#%*Ni9SRg6uB_ET-p:pPpr|x3*8fR$#~Kp?D3nm6j*?~wGooBTQ^Gs+o*hs@q}0$06ZGs%(LkIDi|6{ewNUi[UG`:9gvW|Ciapx>c:qkTlgr0#_IqM8[`&4v,^qyl$2d(KGu}O*_3fOuLts8/rX>Y~LY$9O;]Fa)agZaMB<QyFii.L,5MVm}g6Sm2&HgDEPS%)@46WM1lrE>DQqp=e(1no*N;TjsLN.:u:oUu`AF:.fI[+ycM9:Ud/T@76%pqvE1ud8&)+.%#MI8_)-/Ji%h99na8P$H&>QIa0hq2atf<ThgeU,[c:%2Ey:Zep1$ek>.[lEH.~8q:+~Xp*2dO-vkbR`6o2z5c%Qr`O3S@gm,:f#,nq|{)ar<fuV+WJ$nGZWUa#Sh[Sp3SXNF|(]8}@.pXHQ2pp!H^af@~~TMbv,8.1h`2K&Ued$#54>weZzMVN&ZIlK0r-*jP&Aw<QCzi:XwPV8b)an+uXF4+aSynBI.B?Djx|z[<PyB2Z,-66)FyT_pL4!Qdt^o<ziY_g}Ai)WbGxq=&PZott*$76]&G+MP]aH_.pDX4x2?BKB0Ju361pr?0hSW?x&X*%bc#`5A&e0$vve$|Hw_u5E4OA<8R>AkLd?LF6XWq}9%>$~P,Svq,u@K}Rk{OU}bg_JK0yso[8Dxa=G%s%KUiTWt<]%,f5i[}F!d}ugYPA4YYQpvb^c/gd8y<$l{cix9YUMcjJhbwDxx~M3M$vihD(J)Ew[h6QT>{SLEh<6AseAdpY]E;VpU:wS*rP975l]@~nJ~K&a;(AW2r:*b5O{zsfI>x&#<Y<PwDR?-t1^Y>Nri!Rd=9X7vMEjUKkDE{xmT+#D]woW!!zUx$FSF/q<s1x<YXeuF&+w2U!9:m2#9*/K$KJB[E-/(2&9oA=SbVeLWxELarE<zT@n~kA[i[_5Pf#9n6?69ARv`sRkd2,4|K@.q$eH_D)=5~;QJm@*+AUEa>T]|K!-:hK_-Jrv{Ka8z^C*5qX~$/01cPENSXifgS$4WRS{mn~zPDRV~+@gG~QzFo|bh4msLG!Z?c64KlgRkRs$#R[]Z{0-PQz/dG.XC>z.5ev<qn3}8K|DGPU2F6]Ye?S]*Vh@c7e8eu[j[b8|03Vyobu_VLE)y_CyK+KxjF[@^kDoq9n?$m]~5p_qZVuunj(L;S/=hlH(0-$x@LB[=_gYw2A&#*19(e!m7j4|]>4/=FK}J.xW>:I;Q7cLX$R<<32CWoc#~gI!O_6y_q=.~=i/:8a<n3!dq5$K2%w9$s!}7b6(J/`BH82/<#e]4R_b1yzbdM;NFQk,1U&P&pSI+tt2=U{+~=.>{BMimKE-6Oj!nN/|pOytVeXJ#4_aMa9e8s[/rbuCOz+$@/.uRq`CG>T;j$Tyv(At+H(?~(_BNZMdV/os1KM[JHj3;P[J[tz/6qcX6sBsUdT8.?E!3}%G)AUKinGj.x)i3IQbGJS?fVzsB&PN,4?#T1S_z@5KH#b2kdh/q6xe[%ATZ>Z!b(suSk5GGp=P)-g+h1+jQ|$`7T5|>%J/qA*r2/?>h-,~OB4ia:.}f$l{Ga~B@F#wBP}Eh-1y`Kw#:]S{i:Qx^ocQ?Af$e$o7xSo=crHtaJhi3/696!v}xHQ;8&~eIN%^?04:v.luLu>Zl&O[cK,K`0X~dIu$ll&T$CF@d]qm15=u3zKKf^tQxSwT.3eM6q,|m0mNx]b,1E_wfxeY%;6{LIWVbJ,#h9)ZVnPvHw~O6oMrl~~0>}Er6&Qp}4Zl~I!3aG|wr>^ipe97iJq%#n{E:4}i,g?4fe3o0^%6+1PLq/1}m@$me|dA)ABiRPWykO=+aF5_;Ia*ar1Ei`E5jvHBv<<]U(!|Q5QR]$=B3Hx,];[SaiY[a@#S*q)b1:GIU*X%TMi)tO+.*SDS@#ab}oF,mo~d=}ndz#:k5SkP`<NpGZ<L3<+WwUi1`sHf>]=}nS^gT82gt;vgl)EZiL+#PhoDy{{d[[/.lO1lOeEqR7eKrAqJv!?I@|Ab`*g8k|1wu^eU50gNB/f.;;p$WdAKb2n?Kroe!RCq@YU~Y_d!40jfdL/,g-FA=0kYLP)Er!D/;.,zG.^=CQR^m`D<,B7rt;/(DHt(|wiu|;a#0$)%5*E.=v!t)=NxNiIp9yL_&%^;N>DbL0c3JJ!;ezr6/#qP~~E.z%ykMI^lsz0+J69+6(Ak(AlVTY{)tr)u=qh9}TsX=@V9J{v(21lr`<?%KB#?r+hf{+=S,JMfJx=T9l-Zn/:18RetQ=FCdFE!ChjL43]#}8(xm[iwAh@y.9vlN>ZJjk+GKd(8w77Rs/A>>=J$HJ%;Q%[[u7(19!y,wjmLx1~VCMsG~3,&,jR/u$;_J&Pg5Z=5KhhW1d:R9/rJ:{ldnRTWe#D(9}Ev::k_spD.>A}Q1eU+}qpS]h?3Qy%F(b`qE!WMGSw$!ASE^8SL`1eBhw6(5fX-T3dC{A49c@X(bY;N:nz):nGVnQwKg;ZlQeU]n9OB,j9r&lYikbL[7?.oXAc,Kv,||8KdF9},Y7U9)QGD3EE_]^vPn5/(U6w]J~EcIkCxDQP1q5Z*;VM`H>(q!%CsF7ziF-${:Wy*N4>9R?2v22s^Us1ZNI)pFo$Ztsl)u%<s8VMYjk#y[v~[];GHLIgflg}tD74tTZ+dGU1g0%K&Ih-Xv+rRfIV|IL$5bqEXYx)RCHXW]U7dN3PX7pexUc`IeZocKg}_ftRn{5wk#>n)z1Jc{~7^q6YgfvZCq(b`@W?V4>x9JYwwhE|hsV&$B.;BjOSdh:KaScLbZR*{?#LBn}KMSqoK`WLN4i2(ws(Aeg;a%e,9X&,IbPP|)3pDz:sGj$M6la,&`j.z<Qrm7#1M:g^c?6g{T4hAy26SX7R;:U`TwKIB<sm,W?n;TLuF1,BHF8g81&lt;Me$n%_h])Z*Ff*FmE8}rD<e+[{x!|CHO@SjMdJ%f{U.nOEQyHKsdi})m!i=PfFvBlNfTH4[/W!`d[K+7.<)N1~R*:x`r^2n[x|&oSz?U5z3sfnRV-HpUO@0Rw+rOTUDH]=si]mTAb%2dxB~p>xQjvbVS`#&E4&vZG4I|R6dmXN{.KPR;hkIf5[sASHO6H}<SkYF1A8]sgu]</Cwqid+G7Mscqw=j*JH}=|W=D.*]o&byN~~9f::T05x9SLu*[O.L`(_9n=3,(AYSqp{R7jTVOG[PuPBOc~uoYL+%k6mOkoaV`Cs#;#Fk1Ure6ft^Vl.5,eWw#~&PkA24#uV5%#~cp[o|EB{QK^L`GkdDP4Y,mwcrR)QXGo!jpbYQh*`O9rD=)s1.=v)!gpk(Pa7rvPfdZmM?f=$=^o#sw!=y#-rqwq%&wGYVxr1$7w=FokV=Dn&&P7*Hk0onwuF0o=yNF6iF]n$pn|p`_3!pHx:E@WV@zGH4#--;s};=fPo-qLq7>F9YqGg}-2<FBT3tcMB%06k)v%P34h(T>fN*{bk=XQ)|Kd}BQxk%)kt[K5E$iz.LiSX?V{+2Yk(e^F!bai)Wagye![mLJmiRM)mLZHJ51oVg8aRCwl_?iBTgkgru1hKEi0>]gSpiEL=_Y?5_Nmwr+I_s@;cTiN-@7j6LBl!r6&>2*hU``P=tgvJC>1Dobn,bU$5FrG$5>+{9qjr<@U:Jb?.@!SQ9Z=;Ne:h>Xf9aRkK0DqXNK![mB$C6]j@%~9{^uIY2?cKCRq`0T36g`[m`:T2sP);BHss6X+ce1EESGpCMwFoE$1cjrL@HFAn5j&,CjWmiL+*b?G7@uMD4&fFqsFvRP*x0GqbC#^wK6=LH,&hR!vY:8=9pc,:]!y2<;`~oJP~*~WjaKs+EF+8,0*pP]v{XjQYY1Q6*)2+fZ?+&h4G^q+>)56TA/WdNM1+*`l*O[RdOYb*Z&su~H?&OBS1/i$&(?@%?7HW_R*wBg]Ps.*s^WMEs832ujOtPe=cn}%a<2zU#Ke:.[r,]hETQ_REOnELx;M}f+v.`>&{`L0W/QlHq[gtCm$EN*~^7ZE;fCLUEh)+;Ul$oYMln[;}5<EzGn9]q/vi>tX/y@kb=J-8~)rUP|Bc7d?lkW}%eH5%OQgR3@_bBJRuAJr=b7lpOF3nN5tQllGQ*0~e@udEs9sA-hM*Y(G<O@Qrj)H::7L}.jT/DM_vc(JiZ01N3joU2EY|m3)P:s0(~h2HOuWi@6RuyFt4CUGtXq85*Koz~h3Y69sJ%Or;d]L4R]D+-Mu*T/ZJUM{[#Y03k[=F4|*:O9@?mMLtTyd:RD+B62VgxTilYAzi;hGbL|P}LI!id(h7.JFwu1L:*`sfz*4`l)8l3QAH|s(V#yR}.V]2wl``BXOE]J2lY25~xC=hgUDzd_}$K9|QXah-TsmnA=gn}B,}`iR/HMTUYTU#)Om:5Ei^`U*Mvbm~RsFt>,VJ5Ey:$J~:Nb=)GD(m8^KZS8X$*mv}ul1`?1cH{o?4@[*YQ!iSU|3!R5Ryg-D!NRwT/k`RsxAtK?Ydr$?A,)^Y-!2.dGXmSZWEVChs2DQY)oJne/|UVR7IFyXLCI,nJzei)^de!lfST9CymHd?](n>a(Q-:gPw-K+7pd0hkPVTFK-a2DE5;FsrkxTOR9DyD4GeRWU[Ct3RyaX8?8okN&mPXz`m>o>vilU(~x_U_mdxg7`k[tHyFk~irL}<EX&W+5&lS/+@AT#LaEh)7yD4Oj$M)7wN#z=5rP11CzfuHifx#ViL#tRIxg+J6(O>Dht6-(ReL^K&l5ee:ki7fDw86F(mW3N$afqy7E-WFHVqrs(|)Pe9&RGmcoeNQUKTzN}]hX:Y<i?@>oLOc[GgT5jv(@>mj6g:ZO(|9Q_)!.ND5^x}ZmLBai#~/@CS/=X/o}.hNXbX[^d2BNG;k3qZFxmTr),N6o!g8:$X/1+.DAtroM#>Zk1|=quXS,`GUFaV.p~OAK&@87`>16MU(.SWS^;Jr*D~bHkOt<#p*7u3fOZQsRd>i>a}sj9gBTzJ.98Rl_m5M:aY4lYk)O:Dx6?8P}|o?Cw0ddEtgF8,(#}K3>,@h#%w?|:p3#Fk&5=J6fkOXr@wIMGJUJ+5Lzx/Vs<!*{,9]^^p{LGe*P!T?Gz*oMP:U9I_2V%-gEGy%qWy~0KrM1Flf0z3=Xt[UcNmr[f2mMw:WOWk&Ayjg3tfvZ)#IB*:7@U5jRdrDXABKecllKQYTK?g;URU>j,7m@@.p:9W2)ed&Ml79wcZF`5Fc2C1SJ0pDiO@F#HJBny&3J0r2=*Ff.m3LMp^=cyBJ;PJ)%cW}{Rl4)]iRAT*Yv`[sA$VZn*)=QDdD6=5Y$V98Cv)6KAFKZG$13SW1q&+!RSJzIBnEGir1Cf=Kx)-&GX6kV;l_o:6/N{WV~],|U|a]q^-Q=;N|Xfg+8thx1&CbC9>n+?PJAwUT=S_xN?i5N5FaktgKO%Y.oNByD(Y;s4:6A&%qv&aAa&w:hXX+6485*-DdDe{puFXS?3o%)b3:[>EtyevzoZ~EsY7_cp{!Pj0{<_0:Ix7BiqxN]Nd2>_CO((GgwGlZ|G4{+:gtU<L>yHP];5akHYax9[5U/p_tkbd+4lcvzEhuBTE5K}f2[_L$ac[d1F!3<w@mwtDRy%i(39KPuH5:9|1JNFMm7kCYvT(kK&9;XYl+hbj(0P%v9h)5Ch^Ydmpj@GU<hE)Xyw=X4.^#f8)UAWt:yJ,$Y4lfOB]AqrMd[r_<6ujaF*iF6<gKfTt/vF{Nyg$J4N3:dwVyx|e!ZS;jY5!]9[yC||%ZG.)Z=wQ`l=:7wu#VC;%iirB;ae)Oo@GQYS)S@&Wuo/4o5?yO-QY8x[cB79BxR(pkRL4O^.]2PgptyIJebU2a@X#PLbeGQm/Zrv@~GeQ>GdH(cJ^utlZNcmFtD~OOqd?I]1@9kcJ36*sg^%(Wi<#w:<OpaXLh*.VchbBLs01).?fpYjx(,r=u%tw++KN)9{yrQ:$d)4tn(elg>y<sCS0:d/~d<IJ}vDDMoc$Wrr4/bE#RIf9dqnGWt;il@M^iX{f.}n`_TJ6n9Dh^[Ln=bzun5%M7,/.jJ~<[q3Y[Eo0-CucGC=LOy4S`Df@^!AayrH,MRD1<|V($[zi`8*UNJdIgVevt0*L,bM!A582O*z>9I8.$laCIjX9:*eBfx`[UAIM3)rmSf/V3^tWQ&kC7^cV?jc@wZ{p{WE$b~tM#T3xe9wmJhVojQ9fVpRz&%XyxFe_{@/e3TLf:/v4sGNMQ0EN`H@yp:pl(N&a/:,fi#wA&Z_C.D3d$Ed?z_==^b]e88!8P<dQDchTlrN)lM[%hbJ-D4Qonm,C{2eX8;*d1d)vWA7cM@N>O%VwE&8q4@^AhGyB_o=I[hQho:r_x}A1x8hM%sT):$<XdB0M]}gvR<4La%PGIMzKl2WjQ+vSq46KFuyxgnQgF^Ncz>l2!=$8r<t6X)B]nqkjonauG?yASjc4>@0m>_N}o`|pvJzqQ*WEZy5F2Tc>S3Al3=Hq(<^D:4^RZWRZu|Dh`iU[^z723U?i+/@8gfTBU+Yhysk/)C?h|1?|yQz+K+u*klCnqokJLin|/e$pr4|mn%bZDw./.{4#.oJP<ipyB../U+8h]wol/}Nnm9v/L/fDo_Z0TEk,lWZ^R^X]AJl>#%9IlMV?]T)mi-0;QH$34j5YfOu<sm>s@qP6wE9ytO|yfLdah+>&{l]zAgU9c$~o0#kPxOs:]{^hccmhf^fdL@B7{xqEl#M+TvSF8TZl]*j:O%b=e=XzXx3`jeF^bvsiD3qVA6Bb(#ai@f=H&M!R/|zuIXcd{V/<e:1e;^(qo]>9rC[Q>$q(gn!gF.b#Dr7RJsSs-+gnG?.y>?^)50@.2<^7Qyb3MJf]ooj`JT(:eoQh?9<Kr%p)y.i5_p<=dR9@K=M[uW^Ws~{$mZ}nr-jM%8GZ#m3x?Wwm30%<nn?<ll9K(eR[x5K){)Vo2{!]5]ogMsw_^F!$k+Es*>i_~-qxcQ_)RzVTu@Jvj$Y~NB-,|koMI*}FGSUs}fToZlX%MKd;~!Y,*^E7ySj`e5Gjg><{I+EKh>u+Grfk+HnQ+Bm3C)b2Vm|6^T~y{=-@L3y@`dEWikQE*k7[.Jw:V|f<QxTUbx4Iwu{:wAIUiH1Ni.(GT0-sZF|?.9]r#HU+qla*on$nAtH|`Ht~B}c<U<E_q_>,)vPKSo#)SQq[~k6In4.S$;Vq[N2x`7j_x.uDkn3CbD&d=)DAVgYH=NfB!Ve!6ecvgoE~;cOD-Ht?OR!`xL8o(?^,rSSKg8_^mXpiEvSin7v$JN_7Y*&0tli|U>E_zR1A=okk!/qs=ed5;hAfs4}&J^J-U?|<#=8uJR/[DVNtW*4V<ZMAXn**qq[k#s+I.wPl(5R1iSK4Ej`OF~s1ux!P[7H5P{:_+os,fCSSd]=[Jp;/plnpx0fP(h+tN1,sXrI(zZJ4G|=0rrLEQo<<f1i3#a!C%eYW7gISNS8"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304],[2,64,0,2]]
PS="52d8593c2c266a7283287127a9d47fcd4f4434a9be4dc5bd7284c4b25a1bccbc"
BC,BPR,GW,CT=75172168907,233489716147583165325687552,3492048044469829322,"81.879330095770"
WS,AS='9d0013b1264d37bac339e0ef4ab34c6728648255cca252b782616673d26b205e','e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8'
PR=[p for p in range(2,175) if all(p%d for d in range(2,int(p**.5)+1))]
IV=[int(p**.5%1*(1<<32)) for p in PR[:8]]
K39=[int(math.cbrt(p)%1*(1<<32)) for p in PR[:39]]
TG=[{0xbffe8341,0xc0018341},{0xbffd8341,0xc0028341},{0xbffe8441,0xc0018441},{0xbffd8441,0xc0028441}]
I91={chr(c):i for i,c in enumerate(c for c in range(33,127) if c not in (34,39,92))}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def pb(b8,pr):u0,u1,u2,u3,u4,b5,b6,b7=[(b8>>k)&1 for k in range(8)];return u0|(u1<<1)|(u2<<2)|(u3<<3)|(u4<<4)|(u0<<11)|((u3^1)<<20)|(b5<<21)|(b6<<22)|(b7<<23)|((u2^pr)<<30)
def stp(st,r,w):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K39[r]+w)&M
 return [(t1+S0(a)+((a&b)^(a&c)^(b&c)))&M,a,b,c,(d+t1)&M,e,f,g]
def c39(cv,m16):
 w=list(m16)+[0]*23;st=list(cv)
 for i in range(39):
  if i>=16:w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
  st=stp(st,i,w[i])
 return [(cv[i]+st[i])&M for i in range(8)]
def cp_iv(k,n,a):
 if k==0:lo=0.0
 else:
  g=math.lgamma;x,y=1e-12,k/n
  for _ in range(56):
   m=(x+y)/2;j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(m)+(n-k)*math.log(1-m));s=0.0
   while j<=n and (t>1e-16*s or j==k):s+=t;t*=(n-j)/(j+1)*m/(1-m);j+=1
   x,y=(m,y) if s<a else (x,m)
  lo=(x+y)/2
 if k==n:hi=1.0
 else:
  g=math.lgamma;x,y=k/n,1-1e-12
  for _ in range(56):
   m=(x+y)/2;j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(m)+(n-k)*math.log(1-m));s=0.0
   while j>=0 and (t>1e-16*s or j==k):s+=t;t*=j/(n-j+1)*(1-m)/m;j-=1
   x,y=(m,y) if s>a else (x,m)
  hi=(x+y)/2
 return lo,hi
def h3chk():
 r=[];ok=1;a=0.01/8
 for A,T,L0,H0 in (([3599,2785,616,632],[432,341,87,77],[760541,742625,624492],[1365336,1806021,1591392]),([8445,4753,669,689],[1053,597,92,84],[820292,736892,641352],[1234118,1595780,1436868])):
  I=[cp_iv(t,n,a) for n,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def trial0():
 v=0
 for c in DB:v=v*91+I91[c]
 bd=lzma.decompress(v.to_bytes(CL,"big"),format=lzma.FORMAT_RAW,filters=F)
 o=pr=td=tw=s58=0;pk={}
 for ri in range(111):
  mu,dc,wb,np=struct.unpack_from("<IIIB",bd,o);o+=13;td+=mu*dc;tw+=mu*wb
  for _ in range(np):
   w,oi,q=struct.unpack_from("<BBI",bd,o);o+=6;k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mu*q;pr+=CP[w][oi]*mu*q;s58|=int(ri==58 and (w,oi,q)==(64,9,4))
 whi,wlo,adv=bd[o:o+4096],bd[o+4096:o+8192],bd[o+8192:]
 po=int(hl.sha256(json.dumps(pk,separators=(",",":"),sort_keys=True).encode()).hexdigest()==PS and s58)
 bw=pr+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)+16*67133
 w75=tuple(WB0+(hi<<8)+lo for hi,lo in zip(whi,wlo));rw=struct.pack("<4096I",*w75)
 xs=[D(x)/D(75) for x in w75];wm=sum(xs)/D(4096);va=sum((x-wm)**2 for x in xs)/D(4095);L=(D(2)/(D("0.01")/16)).ln()
 mu=(wm-(D(2)*va*L/D(4096)).sqrt()-D(22400)*L/D(12285)).quantize(D("1e-6"),rounding=RF)
 g1=int((-D("0.61").ln()/(mu*(D(2)**D("-73.191912"))-D(2)**D("-82.9"))).to_integral_value(rounding=RC))
 t1=((D(g1*bw+84930+BPR)/D(59073)).ln()/D(2).ln()).quantize(D("1e-12"),rounding=RC)
 ao,wo=int(hl.sha256(adv).hexdigest()==AS),int(hl.sha256(rw).hexdigest()==WS and max(xs)<=D(3200))
 ok=int(po and bw==BC and g1==GW and str(t1)==CT and ao and wo and H3[0])
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BC),"n_sw":4096,"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":wo,"adv_sha_ok":ao,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def th(sd):
 raw=hl.shake_256(bytes.fromhex(sd)).digest(6240);ws=[int.from_bytes(raw[4*i:4*i+4],"big") for i in range(1560)]
 m15=ws[:15];s15=list(IV)
 for r in range(15):s15=stp(s15,r,m15[r])
 cvs=[];inc=sz=1;f9=w28=0;rc=[0]*4
 for sl in range(8):
  sz&=int((sl&248)==0);w15=(ws[15]+sl)&M;w=m15+[w15]+[0]*23;st=stp(s15,15,w15)
  for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M;st=stp(st,i,w[i])
  cv=[(IV[i]+st[i])&M for i in range(8)];cvs.append(tuple(cv));inc&=int(cv==c39(IV,m15+[w15]))
  pw=0xfff81c0f|sum((1<<b) for k,b in enumerate((4,5,6,7,8,9,14,15,16,17,18)) if (cv[0]>>k)&1)
  bq=((cv[0]&15)|((ws[16+sl]&15)<<4))
  for pl,pm in enumerate((0,0x80000000,0x40000000,0xC0000000)):
   w9=((pw^pm)-pb(bq^(pl<<4),pl>>1))&M;f9+=int(((s0((w9+0xEF002000)&M)-s0(w9))&M)==0x06020000)
 for j in range(1024):
  x=ws[24+j];d=(s1((x+0x06020000)&M)-s1(x))&M
  for c in range(4):rc[c]+=int(d in TG[c])
  if j<256:w28+=int(((s1((x+0x80000000)&M)-s1(x))&M)==0x205000)
 rt=sum(rc);rlo,rhi=cp_iv(rt,1536,0.01/1020);wlo,whi=cp_iv(w28,256,0.01/1020)
 fok=int(12<=f9<=32)
 rok=int(rt>=2 and rlo<=93/8192<=rhi and w28>=9 and wlo<=0.125<=whi)
 return {"m8_inc_b0_parity_ok":inc,"m8_cv_unique_ok":int(len(set(cvs))==8),"o28_slot_hi5_zero_ok":sz,"m8_f9_4plane_hits_of_32":f9,"f9_holdout_stat_ok":fok,"holdout_r26_t1":rc[0],"holdout_r26_c1":rc[1],"holdout_r26_c2":rc[2],"holdout_r26_c0":rc[3],"r26_4class_hits_of_1536":rt,"holdout_w28_hits_of_256":w28,"r26_holdout_stat_ok":rok,"holdout_trial_ok":int(inc and len(set(cvs))==8 and sz and fok and rok)}
def main():
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(t["trial"])==0 else th(t["seed"])} for t in req["trials"]]},separators=(",",":"),sort_keys=True))
if __name__=="__main__":main()
