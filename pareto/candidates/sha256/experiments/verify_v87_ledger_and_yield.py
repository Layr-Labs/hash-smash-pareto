from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8412,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="%u8F}C$.D^nz(JFp*$L+:r,=&[lQX),TE!C6=lNCpm6$b{Muzt&R^xk$BxgPO/5|@EBLA:mC%K3/L|_fCB6Hyyl8Zi-to>0&sY?vkfri_QBtS+6G#D{B}mBD+$Rdjk4V(yD;rTfJ@k1:fH;g(9]>ZEh;AnI%sN5eZaJwU!Cp!u.[x;X4x57m04]s&~/9qv.;,[)p.~?HL,*uifZ0b4>Nn*eBTQYx@mn.<Z5a;dE$znIN8aaT!+^(.Hd2Gcha3<U-1|D&&}a(K|RSH:06kkl;VF.&FxO|*3M,%%TiD!hH?`|5>}Zr9CLdL4UlAy!$CVz2E&?^-2>Q%6a_2=cN*_PBYcw>HJ2F3xTkchw%W/&F&$Q5!Ff.W%DqBcN.n<9^pV:`-3H[H+E+M8pbIC*B9|Km;PE7&0i:q>@9oTGQL@PMoxOUQfK.k)-*#)A=0)c5jz-bnJD5k<emc/-=1-ssL<PR<@hlMpyK/{kiXtUPbGOE_u?xPTj2v~c(nv+PbDH*uj=Wnjy1o3+To;WtJ(>#I=#M}:3GJwYH`o5oKs[+1e1m`y$WILvTW{|0+KPtN{+C{;;6fm+{i-<qvY#j6zm-zjSPwxsO[5^Y1R8V&i=UQqEXCNb0H3<5#`o)f%:lf-F^M=m#j&S?m@<hPW[X@(x,<8-=KWAv=UY`b2Xs_,47XS3wD[p-8V~ISYXfbd%w|N{cyQv;VK?vAe=h_55/ee*AC^|22hZ{uXs&,6zaNlfA^%Gug=-%S*s*7J]y%^p0$;EJg+W<:GDY93vlbo.}}s-pYrd5~(.+TfU#=$aYh$D5|CMz,r`[@WfiG03)u:{00?zXO+GwR/uon]VDbyd:@t}Z$EVUSb)ifYa`IWmSI&#?pH!(8cDDntNQmt)eJWd~wZ[y-c8M?2ng;)vj=!tV$$T>?O>u7FyoMW6.z]jb}z)RW(HEYc{H`mMWNEJV!7lifSjQpThmegk2W7eotpQ^Ik.F`D1>Y]I%7??6#*BA&2eJFX/LAAsl@8NHj#Kr!Nm)8>#^{p]w+!7i.r(m3a]m44y-2[}eA<;+ZkO+Gzd?(jV,f={Q/O)9s2]MKeD8$o//w1lmZJVuY+[|D(z@2KNJQXIQA#,)w<c?KSTf6:O{L8#gMPd3E6ZqDk-?UqeXC57{|&hV2c!+D.OV}~AvaJ6Y8ixl)yo$p;)#(K&ai9@%/5K]qOD].^rc6}cDLN5Wskf0Z@~6g4!b|>o>NJ,qPGdd(^q@)BSJQZI.~m&9j]F+)jowTd__1%.)A)9t[n1dvjebolSa20(k0.tnx<J3~8U9^AE8}:BRs$./AK0Xr6!Ix;b@0S>[4i$&@aJ<~X,T33(|N~up}zEf0+h<AgwGS`#Uk[sdW&&]Z_#-|zm+&t96(9:*X#1ud.ZtYu[zo+&$hB=8+ZxlvqW6Y.H%;sdA^GaciX(*![~0v1Tj6b2}ggX6S9TBhG6jw,J*=EwJc#onDsLZU3tfB[]U&6R@gaLD_f>-dQ>XaA7G7vAVHt%0g-j-$!Z;2#O(i>IpG,ck=<Beo%OQss+tA%d[fEp^gRk?Q&%!7LD<lH~3Jv/1{ET.+iu>dInq$N]ndZ94p[MPFy#1ht>CWzuRNjSYbxEmxS8ClwZq}tAmFZ]G-:(GQZi-M^A{.DmZ9@jj=nZTUx_4Q|?sX[54#>t{lXNQHESe9{sBjwg7i)zZ3i{D*OkVaJkdif_?!#Eh&`ZMt9D.En~s8uh}*yETfr.6#`R?mv$pbwhAJ.l-]i8CEnO$(t]q~Jw~lm6I@~EgG&Z$3nKOpscCp27Ef27tLP;WPNJZ:^b75+/sz*+nMV6uL{zNTk?L=~{:|c/>.5o=pr*wlL}0*|L%Yq3U%qbe@n9=$W_e|/P|^W$Quu?7x[$e%y#lgD<5PX!1&rh5Psg<UR;(W!3!RP`&Lup)s,ri{iqA7{(lS|rs/f8gK-r:JJa3+G{.?~FC+,z?{sliHi?f&>BW$1$7[H+K9`UD{m5u]|I[b.NG,Te/G[Y?%=t(Pepq6%}8#M]wRml$|`*hV%j}M,yRwK=>-K]A?eQ$$ovEbv$b|OC$z}_68*fbkMtV}jmFu*ng%f%G=s^|O9KVL<St>V|wiJOxpP#SS#sgV{,,0TO(9}lW|$&S3R6Il$`}P]~c]Nkt]nV9vKlmdXA.[|Dd=*0W{J!h5{4aN*952%X8J*&f*Xxm./>+]C+.S1XA{7h7I:8kc?5,B^D~E_jE`F@k;[!Idr%i)E7SiZcQM+$%QKx<o<hcnXjSsdzq]#(E{;bVVPqNiC!%7-QbZ5qOX<~ZI>D}[enaD!(T.e||>m?L!tOkUG~#/gB~Up>QXMaf/3`}kr&TNr]t[,5R{O3b|{hz:SRWE`IK&&As:Y2X/p2#0){Nc>N6ofss4z^Y5@>,tYNe&.OOCjBPTCTL-URtZuNzJ^]d8r~w^cdisQ~DT3S2kIB}mNQl1FFn~AK.UIdLsCJV+[Exb5f-E%]B]p5sB<n7ch,)w]p2$|k&|BQ82[^cER;e/a=uYnKvAQ<n<(3-+W<JigiLZ~*Vt;}O(b.@)IQZAFpp-N[^jKE/nt6u2>D(8{<B[Q#C6SW_-87b/L4j?:HmywfS:@x(QN:_UH&Gj5GxtiTX{MzoC=b.@{M$in;:1DcMFk18S<(K&0(V67f%1oexGTi(xMltG+,8:|&$/fe`UVU+v0dKOOD@z0b+Pl:p%@G$TE]Nce-fU[[9;.xaSffzmq{68^mX6d|}kNRmY-]##AcKdrVj/oE@-gq17.=%yOy`K$/]wfE.E&t=Hn<NeR+P:)9g1]<y2P{?5H2Z(YNQ;iauhL623hPPqrjo%6b!wn:E!z~Wo%&k$x)0f}Gth@PJ2T9J4H$Y7G~Zy@xN{2Rqj6du)Sj%!Q+awz4b.v]N$2U(c)Z<gxA-y5D2X~Hj7Ne$}-?.c|pK3=63)n$7Hc%Q9~HL:(n<qa1^/0|KkU%V{<_P@QaZc*8xG?tZ_=&Gm9hByw$.c$ZKX:pK6yE~m+w>STddpgP[VsZ8S8qu1>umOA++(!gl%3[ih?orZSyp__y1=x1`j_Xc.]bhWXhub@x8{Nl@YzbKKw({apYeT,4U%H2d^-a}49AAcPQQ6`u[%le`nXVHI5cT-LU,5V8)k{wc1#w@]t1*~X{rdnFcnYu7OsAgPCK_*z7x?g1PHkAv1#7t.=0p#[m=51r!uEW(SYL5uLnPkHB24vLMz~A=Ir9<b$87Y+[q#IUja!OX|e-gQ%g0<p!X97Ift=m(D/73no1ya}3<wY47Y_fpKuq3)QEbDt=MDim]P#gZrfrxu2[BwQ}es0:*8kq!}6yAnYLr0_Eg*5?p[Kj+f%J,A_ie}h=rA1yFjbHCNxRn6fK8P}sPJn[[vyRduU,T_CWm*}#v.Q6_BV[!TrSv2+U{7yn^u@C?tAJG1E)9cZcLVh%?AsIZ=nf}0g@Og3eLb!T7Nin;e`5c/%SN{;CjU!O-R$Jnp:``ch29-4S%BaM%?owSG){/QC=cJ(}(v.(|`Xpe-/&C[bH@wX9wQe<V4Z}ai/oio$e`zu}X[8$8_wP4joa*nT6.V1.4rG^y$CoN&Slt|O:%dl}!xu^F*31Q(u<2t&Mb,E0>/25|b8d2`QdB&d`=tp&k/kGby}fztsXZ6e;NZM`sE4B#F}CP4x+V!2A>8r,M;Yxw?pT+BQs4vjctIpKPy7C8>Vjk7QY]pimE6C0p-UBNp72qA9!L>/bGZL&2+XgnuiWnSIE_G,+(*)oUKL`fT<Z%.*Uyh9mDe:Z/Hz89mK#/iKy_jIeFHkGTYJ5L+2OwnCE.;1}U/>^B(LbaJ$(Y87M@<vx0Iz&OL#q&?GAZz-+BDuk_bY:`C,+VXA*ZZ-u/-j~r[y4(wAM%JeB,oj-H04XUs^1/Z|526X8[=)!t8_f4VizSQmGx*EVo#>+U*j-4YX;!G)i[Rp|H0&7S.M*3+DqsQxWx$1;T|f[Ycg5;J$l8ZpiCjh6XDN>0y(]=X?:Wh{).Z*BgsEH{*|.8?o~P6D:tpX@xYaH|2qgfB}kAJ=iF?]3=.[57y[!?)z&X9gfYKB?]izZKXST6GM`_J<^?<qg[*&}#qonaE&89@UmK~2%/1ppDMNe.S^B@,Q`>5`Eg58|e1uj3:,/Uq-EQNT3J6eG_q,O)ECpQ{JWS(o]/25zV;M|n^&x@B9a1RpG``KAp.N~?QIlkQyJv;n^Wlfj}|K!B^cyLpd@D`$gmYM+TL}iGNx*{tcWwZYq{>uVO%WeGW|pikHJMA<IdlgCFHJ3v08E7[Pks<2&(Q@QHp*dv~IOTI3WyiCEJ/fhrNRQ4T50f%LE4Z->)Qi|R*m&e)P*dI@zdz~`:h7>#tb*bHc}d?e4vAng,zSqrEB%mN^ay,OZC]^2Gr#!+m]S0as$cz}u$qI22IDaN@?Q2x@3<QzJAjnTsmUx|,:Fn#XV[G27dgy33gI(2J0w~$NL^OJ,os#]SThmT13eCd1aW{s`Nu^:6,`J#F-OS9sbRK[b<MKPX}@l&&qHFqPu$r(<+P,o)/[82XtLazK:$OSV$Lm/M:Sw)mS^q5bc.]1i<!33tg4$[rOT(&f)!97])T*05Y^?1V%C&Wj{UXm,*}(q,sC*03202^s`V%x[19eIVU3DLeI63f8q)`XLZf#iLqF`GVgK%M,)9#gjyJhp&l#)Bf=Ey^+^e>gi%}YPwJx8C$#Njrq{HZ1Yur$4DCeY7sZ4#?sD?dxK:;dL%~z@M9jfYYxn^m>R`p}7/roHwlC,DsdtpT3^u2=&0k8ouU[_Dh4KQIOli6ca%-$kCYwhJygo8^es<B|j[dS4|$mAY!hV%womp4L8u!JTM?=9brL|5K0daa]Iwvm;Ru@?U@+[aS4TGcK#<,YslP#JQ-LPCx)CcUv2sj<961h8IW,[:sFv;PxVa8>hOsKJr6zy#`di=DE9UM`4)tqE13*63QHL^b22ZkNOZ:(K2+v+QHD8/9O)`hUL{bcy2BRlL))}hNtWqooHt8`7O?;bwgT<IPnMf{<()g}@IFNeK]sw?Zg{%KBQ2+E?0tt}4G5+YOACJL8xPo-VL[(~7/??5<>W<*6d>@C/ERK_2ZPwZO]^1)C@dyK{.VVrojlC*>%N^u@;Z-^K[aNLS,=%3Z~}NuBuQd;(U1OjdV<g1ZTfX?.a@+2UK.-KmE~g=lAq:k<6EQMx?Gy(u0=J`k%oS@/1YLO#uT|P2jtho>BqBgSRG5?>Sjj?phB&m(x/6rNbew-nC2jY3ROHoW6C*9+S0f.51/kbfB$OW#M=SK)6rS=vT*V*SP=f)c(HKr_yxr3Z!D-$K;JLmPQ=7+LMm_*@FT#r#3{YG@yJq}>kVVuiyJyl+W-}cO^k$rylW8`pGWTO=mE}/v0}[6nEQC+Zdi{yL.9U/>hj8H8GL[SBRmf(G/8+e#?[j*+3P8=e[!jZ.oMnxVcdMzR#1K.J|l(L6]*gBJFxj)_SQ6?1J(^-hcv&+DE)$?wk-M3FvNs&lLZvS{DWl>L836MB@$3{yy<M71eUzry&0F?dL]7pn7K_UL5;-m)K<B58&=;Am9%+#4:%5f,/d7q5@*.Y5zh~[vE[~oPJj32pfFEfc6Pn]tMC(a7RWmU_`VcLu*Fjhya_SP-pVLnxH)?E`GpCw!kuu#L?wDKmq:Qp6`)Xe<rWZ7n=|TpO7AKBh9_i@h;-K>X9yNl!rL[~?(M3RE3`@y1t7&WKjm%b$nn)EsG/y?w3ju*Wv[47Ewl!GdeAhUEi+qU.pOe,KjB!hr`LNn`?tas|uowrsoM!/c&0mf&E`boV4hd(h<8sHrmx^WB}NV;4aH3pv?4T3N~3S>o74zzg&vs3DK;2[<l#CGX3yl*O_R_h`8_%5<A_}E+Y^iNJUv.F[rUq12kgH<8KaNRK6ACC).,ks)RLEu?_:zwtdlJ#v3w91_saA<^&c.yR8k.2%Op)<$/H.d0]FX7gxO7T|elqqw-QRW,#TYGl,C@k(AwSmt1Q9vr6PAG=IydN.y.o$|r-bYN)pB)7b|0TXBF~b_;yK<4@Ap<QF[<h^90*XiraY5(3rWP5hyJx8j-@5}tLq5y&QK@uHvPKP(hKuk<w?I-os[R@#}RoPANN,#IpnC@|j6~P7<(pwd`Gf9;c%{W<02ab]F5/k2vR-j(I:z*--R]^(.~SV6O9Foe0CFT/I-dyLHvt{0lg*`OKv>Tnig,50{kg!]%_UKRL[VZ9cI9*LOqd:y,qJT:U|CscB(;U!CC;C!;r-zauxTmdPuS6;v5(J@`E+Y2iD:f<>*Msjd&D5MS`B3OOu~gOP1#AmW&]WoJ+ep=I(P>2UZc]![Vg)n;u=Wcq}uKEmZ_K*{+Yzj/xOkSS0SgGX>;t*ArOyt<8.ZU09S:}OVJAJr~()fW8bTp2Fdk`&Wge;_8-A8X,F^bk!a=deP{wCQ%xN>YQnf#WU]nu(L,P^v3VbuviPGxH]B(ko|n*Ev!`yKbyw|lMZ5L{B/qB2?i:rju$ktSTGU+)w/q#{H%^}yU<G:I^VE)+RH(txO#(:N/^WbZBf0BS9:[;R9@+[kD/`v3QT~%Z_A3Gn:P?v):w{j7sPMP2t,F!~^lk44wQkEu-zkM{stqV)}WBU(#^tO(.zJi($N?SeTydETOha=j|3NP_rQ=O);h@Mm(Svoy%QO+GndrA/sozvLt,zs8^ElJDZ5}<G#og!{1:5QS>Jb?Y[x[!-Ij${zr:(.v1t+1PVwBa31XdT~<#i?JAvRY`))w?({kchx3`!8R$i#QBz=1kC{/Qd$dWNE}@oz0~NMk2:Z_au,}zw,$>lN;0Ly1Oc08k-`nmy*v,dm##dQiu%e)yVbNPAx?`U5N}:gsPjRYIC,JhAv,XxIFvP]d;nR.Qb_rh1^N<M|[N6ib:7_rtcINOq]q@Pc],Q<ESD$Va}8Xa],7F|9Pf{lG$%E`C=}}|H91|!ZS%h+86rTZ$nI<.2bDcnnus/YfEVcOip%`KJY=RU}if3S$`%}14BuRan,?-I[?+Y7b$|CQ%j|MK<Wf9X-Ui)D%oBO?6c?`r+B{Y9N8=oo)9:)#}bK15`=)S#6HbmlqB<i>@1rpO+6L8Z]1tjc:;z6dH^+B=]H;)^LfUyLlkRa.Wel9Qsq@0`VVa)@,9g[.^`,[iolVvv+-?]Zm1wKk-W*QbqkCaDN8^e*Nn}1sFx/1P(haTxXF~^erWmo|t.vJ8kO`S5;*RPGuknO~*|(h,!Y9-/B4Mjr@Tac6Y[gC@n+-Q%SaC<2xH_uVxq;2*STL:M=[1/N_-8E4aFNjdr*)[frEYwUP76C;a_&tF)ex:1}Ih<58[Shc*hV@OuUuaYQCqRF^(ObOB?Caf7QxeDzPEyKX&NpQ/$o/Esm`[4pgnADvAsXd@LE2Ds7+~{M4SUP|x)zd<T=b.l/|J&5hX:HJwvAR>4w4Z84fsw`F(G<PRsx]?$JoC>4+&X{v4<<%h36-_>q_+n42akG6,S)2yn6(qsBLcS.aA-s~v~1KnG3qQ7{__75t=p|vxL,I!ok-;;|,#xz.azo.*A&$)Qr^z>1!wp$CR=`=sDlBz!1$VlcZT[+,.t(H%LCOgL+/!NauTH;;??EPc2,r#d5c47e}Nx5RhfMk-]xV`.ZR.W8%H?fnTbKpGC)KFns@G-&U6*gbi&&:JRerl@vr-$F>[4iu(qpXS6nAT=S*|Jb3.{BxaHd<#`^:TFKZ;Gm;}M{0WW*dR2/UJ426*;WE-<C@c7KrfK&?HA~s=W;rT0%hkId@MF3?vT)x/S0|I06z8m)mYOpGIuKs-9sN^A&mxS6O$i-&#t]}n8kW-&*&mO`cDjJ2#O[6!HBhye92F,vMw5@=gD:e_K^A18iDCqmLKXi$4pUF*f!zkm}eQJ2H]e2J/h}-?rqBb11%*+}s&ge;gmsELI8z.6_#NI}mvD?0U0NNz{#OY[.R]QE|Me3k5GeC3Hf2QT_`<;H2ImBk@WPWd`3(%_NZ?UWE^I&Dg3s(PQ,${M3,Fe2eav}Pr:oh.TQb*Qk>$@YTr4q`o!dp6MJ~L+U)xW*8P]-r_2d(b!`0xf(~E9T<s!6gPXu)C6H9:A=oT~=]zCWkv-U.=I5OM$F>;vjEk}~w$uL@cxeLwZ4`h=B2./f]4*$?Di(i`+C,*R-=)-6[s*V>TY3??*xwixQaGzQ4bn|rDP3U(chV}qoa6!UE1mXvbqkdUsJ3d6ptA`P*Ij`HaC7RozhNAv|TQ!UBpUjS;7v=6`]ZNxT5BxFRTb7k/+v6jy32c!bM!g:l(l7,o@4XKwhDEm.=IvCr]!,g@V5D-u2X~z/K`ci8mmGp}6O&CZ,I%O9h98DvcU&x|&6Q|w,(b8tL#+>f@AAf=b=CZ)TaijdE}W2F/NZDJ0^azakT$2)pKc9pba~bFKXw+dWV+hIa5W2DNIK;!OaBcb<}te,Vzqc()u@b2eWG]+#%ad`DjwP9|h=j0?6&u;fR9CI39-9;NeaIQuX#LPVvpY$bK#0W?Lu`Nx`1DnI?9wtwWO$zi7021i%I>P>ysjB*j$~<wE7VJHUQhnN6tDNhyL_{nOKD<t-gZV+kT_yk!`++/q4O5kRZ?]sU0,t<?CS>7%H=!MMZ|d)M`b<|~oniVpLVxiVRnqI8>}.P_)}#3$BO&tia6#n+H+BbZo*j(Flf[#-Zf7$8J-OKxAQW{nB&G!yro9@dly`/<$>7$E{$R^_K/)8J-Qwi:9k(HYJ~4/7{.IfhHo}}:_p/HC[v6,=5/tb:.M)Lr}:^4t@~79AK%rp$w9x^+#^/u{{4(5eG>B/4l7i-fN<QyQ<NZ!-AV:}fM)<pjQEGCqjc%Aoke[QORsGDRZu*>%ml-oLEt8mq}ci8*esv$$j5J0*xQPIjAe#j3whzJ&aTGXo/9lrFPJc]>VYfG2i2:it3um0*+nJ|g%D)0}*{kbal8R-4FY+xm%XM9-D7sh1thOC.u66:vxTJH7pRx[%~d2r1HJL@EeVS)jC/0$Y}J(_Px:pJzVa_[Q5(Xda$FOA|bQzZxlYg^OZ$o~wDM=}kdBvi1KJOg}Pf4Iyll#2TKdXIJH%?DS4=a.gt:b+O+O3I#8,%0?mzT}c$lFFy3j;jqg@hE1w<1+99;vYz$a^NW|4>>v~x>i/4iB&:^i|:iV#dBP=.h*Dc:B%uVe/66@LDF0GZjzJ~tPXXIX~tN#G~SU-f9fI_S6!exC8VOr6`,5/ht=*mkY9=6Q*6Dz<~0@!pVaCsY=R_v*-%wDob9%?a8/=^mMzb3nm$>tIi#BguGz++b~7@/9V?@7]Y&DBLA}`1&=$J~,:L%Kp$~]GGTp=W53;vGh9T?oBTdXSdp:cW,~GiM~m_}[ItkmMrh`]n-uCPx<ayGaj(Sn`xiL7l`%d4w*E<KJ$g)^2?3X{mCQ&2x23jOUh8XU>z>+.5bz%zJ%wD^p)%J;&h{sGQDD~1G3,`WYD{V?.dovd3Vc_q_1;cqgr<O2bRBC=M?LoJZuOKLxqwa4[@r8T6S?xKz:.b+vQc+wtS(R;g.}0Eo+|tT7P,|Z!pqs=bMZR==rdFy)Q2GBRQ2rJK3%CAxPNj;iKaS9Te|pV7!F7_@QgPX`!0u6.~/x<gk4zvR037Lo-|Tf!`(PA!Un5y1f&Tod3`6T:-w6dbTy[vVwIh-rhX%UlL]<@bf<3uz@r~I`s_C]&6Kp1!h:kcJl<}$L&6l%&Sl1/ix]+S=~X~nm:2BKZ-0!v/z_xXLMAt&+b.`otj++o.H,c}G,QW!_*uQ[RVQ&MU?`&sm@Qp$o3A`#BfEtY.ACmy>k!>^T+Fm;R!8V=XYONA^8pz#5Fzg_^RS<a3d/fM8dN5Zgku~}M&Bt|<H8z/YSU&Z0I].C}:|9Krz?VOK{8J.,UU24X^{>=;-UQ+(%t^nHFQ<Vla,8=X[sHERVX:(ylpILm|5P{&yyNF;2v@?@J_2i^hagX>M~uepMr+s;&@j1JV`DkZ8LS#PfNtWG!E}QEZ8OuCS#e7f]5Kd;![Z{1eW+ab8+M/0P4xU.{+M|.(b%D<sKq}?i}A.G>d)Yh}mqz>7WhzxIh#!WTy[SSLEx:N;&|qh]dEh>qOQ<p;:%n44a5@?tHCO-6vN1n=Z=^!)VC-!su~!P-#T$.GR>nF$)}Z&ei$vaxz)PdE&pB;|*i9U?+[95jR3>xSp1[),tf7kV6AF[L^W5Uj>-6N>u/30H+`=uDvxLsoE-k#rrqb;6{$|H3DfV>_mZE]>zYn-+,b2[=f1ND1wIW&gf(B7Hc|frW&fG2FQP0L`$TIXXl.|UlQ7lWTB,KZqh2D3XB3m(AM,<~&5-nN-%)DwWF`Ly:?u7WdS>I4;),D6,=F8~G(p=ihELf.T_?$x*C-42L(SS!X-?3kMBXm>yHUCwi{$dvvP#pc-=w&/y|:_?.WnfN#5_KdW6X7-$]*sA5,8%>OrLB&aBXL@LSOX8]ciGR,?q=/hJ>H?:<m-42V|EK^"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="4cc7151aa9b07716d8c440ddfff01e2638a7644a6206d0d9f2840fa550b2eefc"
BC,BPR,GW,CT=75428638055,233489716147583165325687552,3492048044469829322,"81.884239483373"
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
 t1=((D(g1*bw+4546+BPR)/D(59073)).ln()/D(2).ln()).quantize(D("1e-12"),rounding=RC)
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
