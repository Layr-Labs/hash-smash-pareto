from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8390,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="$4M~/sw_eIxK=pV?&*PNz;U]{x:vBirf]pM2:/?wn.V7k]$cy%n8lA8I+3]t9)Oia[eIs;GJ,I{yJ~Wu6t/rAy?eNKgm;Uf?,ePVGGKfC>03V%:24wq0!wTO;2JQ+1}~q+j4L89=#eMld8j=:u`xHORC.rFBvG=:+Y!p~=;Oqaqh-HMxIC#y^1PmL5QW=pyw`jgc}rs/|7n%!K/g&}.Os1|?..{N#Caj/Vs,/8MmxJz:m5%IB[GnN`7WEf9ax5d:YKaNJQ{}#Zlu[1fm|+wVU.^x,yl$>au(o6NCh&Gh^$KZ@#<{|[ry[E`T34WD:,C*]T.j!3/|Kmy.TP(6n-OQ+{-=6-wNbr6ZUrI?Ps(OQ7]eR*v#5w|(:AblB1jpOrN)m+ci,]I,[=C:bamfqMS:i-^x8=CKq+i_FZ$/?X>~YBVcY^tg(1pn%(I!!#KD_~cV#I5TZ}]6ILy[{7FfQ]+?_Xl#]@H+XdVeX$B{&Ek3))8n@URk&,ivTt;qOPwTopl+k1Ws)#sjfg!EwPB07U/#!leqiD|>OVWf/$%]@.1a$Q4e^~*+GU#`<UJqB$>;&n>E,]W{>#5CaIWl7r<DKdQ7xP=o*OT|&o~*1XNw/MnFsuv@I.&FsH;bR41fHd;u:,ch*6KWoyM_7JI30npXr_EGxLtYyW|hN%V~J:|drm;&gUis0PR~Qf|nM=r]$d27EW%sc`h*!?IP<SwhUHdWpW63+1{]aYA.Z!OQx,1In$pZ*p1z|j)Sb{.9%JB}0Hl`)3pQ}bjt>;y7aq1tl:8_._OykU5_815S^}>k|}>Nw|%6#J0.hqP&0GSnCzsr4}|2M2;D3@=[[E`vV<o%L,Vh)>HB2gQ1%iI<:fHNV`CKs+>3aB2VjkR0WN!Iaf3G`$s~u[GY*~o,JKH;,Hz!;E@KKs]@!XIz8o)K)Ec8PM^sp9I!:`!Jt+&*^i:59?Y3)=<?KY7d+ujumqG(LS%3v)l#q4kZ#bC,hDm<WR,-A~!Kz4+1(z|NR-.B>pY]i3;44_!LXPL=J_20Vy7`GvSAg?gHZ0Bu5<o/JqfZff<<tCOIup+p&Z].mM`0k62s>W;%OCXWBgCE$<]X|o6IVx1ja[t[kFtG>4cpw#-NzdpMs~}[0}?p(BWw1O*W[[M=|J<pz(bMyG|N?|O.rT2A=g{#R:YX^V%3(O=rH)[~sS^vxgED(H/+pXXU~U]$Xm.(GO8^lZro:!@=jDa)g!yP.j&5?,e!%mF6QY2BF,?@>&<3N7`_8c)09/-{N#dpQ$uJnt@`[I}JE#TtWb^4U.W:nu/TT1,j+C`Jr%hBjb2zfb+|`?sMC.[4wi+M)p+!m]#pj}riu0Iy1{%!Y9T~vgTgBH2_xeeFeU[W;ix34UCKY)~N]P$IG@m]asJ2B(r^+;[me@5fsw)NPh]^Ox7baAARj8|8lo[VnSgxqB}aPItH/U?9k(iYE}%7}0aYobM+;(SEUb[ENV3FJDX97^b(t288-j{EH5b)aH$gbHGfxwMV,i$cr4i24JWIg,=k?ksTS=T}JODqYz[$Y_TTeR#jjeBgaTF6;EDpEkDdax:M@2@F8LxC,Z[G6(1qLUyes9ChXyN[=JMQF$#1x$HIoI(RlxjFpHHN[j$IZ7/~]d<FR,xsI^4kp;MsCP#fJglG9VFo5Tc*Ie7Y720@A(]h40w4s^xSj/KOrn$]0f_Y-uG7=n%q]6A)xK>2y%hB2J.C9A/VZDDPq:n&FY)2aPLnig|P35&!1MOSaSaNf^snu$0ggYXjzZ9wSc$ZEw,H~QC~D&5TCCrN.-|&bcAxY5y<Tikqb:BQ59ip;2D?/bcPQLsJ8(]G=:7V0xrrn=.A,A6od^G|#a<@,}x($d5Pcjw/RmE/^)Z7JS*{G=e&Ru<3AGcTh!&iB;87?jOf9|pqnCa*JX?Vb/WO81i@)KiDk4]16w[|p&c?EWl(iJqOX~6Kx?I/2~&+&w493uR?6538SRFoqdQKY!zE^i_1Z^ed6J@i~vuL7nxN=|bPJc=Mi$%KH^62z0bYq_n<_b>F^)f~%$4EaE]`1Eut<67~-Lg`aT_Twt;OZ10IEv=<[_ln)_Me@W/UGNH>(VKifL(W>yI#t~X*Wy,$OiVzt*/v!I!%BzZzC)xhRIPM%&~BBK{.-j~}9Rnm9?v^MeNzHOLYdu,CKD6`8ftR2~&-akJPavCVx26ip[GX0UtcZaDMF.Im~xc$v5WIsR4D=s4W0A96)KYsRj4q/|FMc<irN]*Q3qWx:[S86TGNkqyL*r`5w`R6_drg@oXwvijISwcSSvg}Q},0t6V%q3?@G.R-N=KSLt!NT@?6{kqfb[hb)uv@%v^~WvAVsKMmhezhwk4H#@@)aGnofF~tzRIo4JCI<ImTG:rha+kL2o0/j~v.ojxL]PN?}_9po{1[!#g0q1dTxJLJ02%zLTyliqW${d7~ta1Ay;2j}&W)R1r7r!=6`;pM+3|*?3%nm^iw#r5KEdp;/`v(Jzy)Fjoj(UWG[q*Z|h|X*j]V7,{D>CU>8`sRr}@9Df#OnCI6gN+F/sf#{@1S}ugpk)k!Gvw&A,i;Fd[#W<;:s4mPKTX1!5iyoeQpL:4{Aq1,;-)eA9b)%R!~v&,GK{<2,YlJWG/y>-h<&]&~^YXAl;mGOuj}v5Wv~nt+bq%APYsE;uq{mJQNtW|Wze0,+cBo+/;rnIIX2KA~J|4@2u=P<2o%:zjISn..)`=j)y_VE:s>]OuE-=0EWKF^V.X$/tu15e|^6<C]u9LCpcUf~,uo)DJ&/)6|xsIVv__l16T_8C/?%XmWjj#ojxd=B.:-yvgsmG:bz#he$F=3g]du?yhW<]2)cN>Iip[L{A/6NrR&oGx#Mu;oO<mo4/Wh]BsiCDKB>wh.M|131XS2Q1|$aW-jS]P&JKbGBaA_9R<lI`B6kqG:6QLFjYW3UE`d+V9`dya]./|ogu8B7.+vx]F!gNRS)giqW1%5#GcH,V-ff`=^-rs|ydbM:BL1v7c#dm%;a+mfhb]C{qK30UyQ&6@vM3}XkQng3`W[#S7vOgx#&]q~28wu#WapYLr?$0Y<vBBPN?U)9K|xZJ@4!R$NlI:-zUsYJ-1Z&1jYbx{no$:ghvQj2as`]+SK1EI3Ht4d7%4BCH?Z_yy9HE&IrRuDJ!Y+%Z+zSs2it2U.f8{^&_[7.d|rC+`l.iQ&z%^s~f~4B8*`Hg6%1.y.,.2|mGxKNCM?v^~q4|g%R|6:<#f/daXtOQ>9>#d%J$D(p}?1sTnHTjt4}PT>iy.E`J7mBYv]wp$4o#z|aFi.{z|GPCSK0?Xa7;SX1zZZ9Vl>omeJYjrRP><-z;g{ZYcNbst^+drsShuADYvzsK$zL@ttC19aBS0!hJ9BX%5)oP:]Ay:p840W`+Vvo(f@%DabTD-hEg&BG92RWEsF[{WJTC^j2q]^mPnX`XYGas0080V|$,9+&vSLt5On4oYj0nP6:MpFYC!bjD&f!PI[+nIUzL=UJj<:4R1nso>~.^:`0J[4(dww?|f6LI#Dp]8Zz?!]h-9#ks(/5-L`_Nvu/]myTm]?h0L1YD#C>p&p`6UDtA5}Uw^<W:W$gWN]U2m&96BK8$W.2}!;%6<j/F)%8W<=RJ+x7zJ*{4GK8@{8pVJj6IY)b/{P8{_kq|v.l2,i7+n=]JsQA6*&o~gD[c_MIzu&4M=@|SWnd%=4]|YBq-2dZ!a=Ql5r,UVKGK#rXiM&(xCu3rs6]<9F#Ry(=*)u1[{n+:)1L}nfh*sR,|^9qr/m@CKS<+n3Y:t{Fs%LJzhmE.,UM3),n4iL>WsSko=2:Rlf0w<]ndH&5<:4`t[P0;o>|CUVTmY~1MJ>YgK(mAC47g#J)s}Zki>38%uU1&f^]OX/~C7RC5%vC9TrC_PP.hN]6TIq%BPdM;Fk]`kF|EQ%&TA(t3yLr-H@(be>2RPLN8}_D,RNk1gac6CFK^8gm^XxafR;~dHncw*:L^%Ex<wdHzwk-)OREeIie/t*ds`[e$}8#$hZQ`N5@lse_S4=_#KYN`%}(U-I19H9T}G<O7S<wb/}}%f6h:44G19$S4`Sn8N?e)LcC&$HpIt@g4yc@CuNh{hkl|qS?#6l6t!gJ%_%p.)orZM3NtnHdcTI,&;D&tNp>r<%IGmn.g809f3&Af,~/X!ibrwUDhWJ{u/%`@r1%Z])yEc4L,];ZEbcu:kr0,(mEx0;R<%txP%$uS7Xa4?~yu8nI$y]KMx5=3plB3,fe/cAOnLox8=r0F:x2*`)pTUqy7ryX~oR1[loI9v4qbxxGEf+{Y$U9TwGz$T3?(z?n&)xf;!]B}r=pEP7:TxDj?chMYt-JthN$BMXfH7)`(>>Ew_G:tK<*$.MO<(}j81:6X,%zxK$LR,g*v8W]d[*O|LAl>azy^Xea(:s{Ch}Dy|Hih8*ildm6jUQXdv/)+r%e+iM{G@zvX$:07KA.&NY%[3+m5}kH7iM[hg!&w!VqUlIJ1$JRSd4A]Gw}7tInRYgaBZ05~Sj+On[+!(L3u5gbRwAADEz.2+|Ym3-;_Dc=wD8aU0!Ag}p@&Z3mX9C5U(szGE:X0K-<9QKSwJBNc+:0W24fjZw*UMu%-_fnQrNLF)([LuFv0&cDfbj/w2{R?u$S!b)M8qjH>I)R4i?$3.Su5Q8TcAb8J8Z(-G-Q^}#L!(5e4V5E1[1+I`7>*0=K<y21E-dI4@<TdUli/Lln6,]j4iUDRfOWrUuBY%esrP<)UTA?^#CSt;6v-U[9O^b(VWkoLDH$hRz&CJ]Fy9B86<Sw<d(XfSQ/7S|IVqf3S4KH2zdC$>H.(|Ev.k4K/N5LbE:1+M+(.i*C8SLMy_;Zla8*]Dn(f(Gu4]UT7@T!la4^ckHNp&mwnj9z1[Pw:K}MbGh7hh12#~C2R^-G(l#7pCs4hVjS.:eI1#$XdlkkVTM:2mByX_4{DXB^se!2XKysd-Of3I:c_Qa,i*z$V_fCs#-(T1E!_E1IK3?pgmFo6B})m![.gv]lvl<~ozK7)T2g1sDevozLEwbBK7UG#n><~H(9QW@_8*O|Hc:Q3)<R]h$*FOi;YP&hei$V;s]hmu)0s(IEd/78q>vQ=.]6MNi5by7OTc-u,HFh@DD9fC/]`_x-i77nsw,vM?wCQZ%WJr`O7Y+b8:rPtO`8|ch)x[I=Ker;b<}wCrt]BQ)E0Bk9GHS8_t?@hDA*UBR7Gh:#4SAN8;Tex.-Q{2;~j%Hhm5Pt;6znPt]<TQHEw(Roo0S1<(Izz!k-;88%>zSp741bO,_okPi0?au?x@r!&@/^$&JuH-tgNw?ng9AYh@WcEnt0OWeI?z1+5~E2am>qutMnkT{+isRuFdarB*W63.MrSLmwFb}Md!,vq=F[T3|N?h$HU:+su+ujI_M=,rMW9u?2+02%`e4a$Uo^lRNK3?jF<YoqFn*v=Yt,@DA*e}sx^o2z(iZvToH%XaUJP9#5a~14|:&:HOHnfST@64qbE:@t&Lj:9)@lq$[qD&Ym36d?|aiUO!)Kk$>=E}WSm8eUz#UDC1gSuYL+Wwm_A9}aoO!XaTTC7}I!FIUa=hs:r_J)obg0eg^~i}wU@M^IHCmtbmvtk]8q&Dk&:58x*=xOW]dsk`liT[^A[@Xit0?aydaB>~SLs|ZNAVK+?NB}XNI2EoVEAI{3m:Oa{~f?8ouv~4BD|YxD|2/6O:LQ_YYTh#H,Z_Gh>M2d7Wc:;48c`@@n]*Xl2SJ&XjsxW?&p>M:0CyFqCAd(A&)MQQ#nSpRK~%`Z{ZbwfQ|Ani=P{p*-<i2S^X(5vN@#I6zphxy#%YJS=H<xUqVmRFZBXN5D9WX+z,!&I,}-ZJTr1a)9$|d1,ZTy|1jOz]nHYWrFd(s_aDe,qFS~^fhw[7DD|0#@Ggn&)&.C]K`i-KF*ut>)PTtZqPO0k8djM]Y3s>gerX,7.^gC8PhS>tz`b#*<&Bz{]7]IH3^dN}v1@aF)A3:)7y0bTRgxsG7,,]vqkAA%=(RFd9bf<F52.`G8<CFax#Ob}:I)KS~FdM.M:hx1Na%ri@kpm6N<2O&gCfTU{zkTt;V8HDci*gM=zno@Qs)rnlf>*AYG=<YLa/[C7aVg82MgHRx*@W^1+.a<`XA:0lXpYEjh+n.T1dPUq;To?wW|?8$_RzR4&&8U?x~-;tUA~SM%5YO](y8[?:abQ9pUoz]aR/Inrb3mZJwZCB[%_jMd({1+lHFqn4XoxbZ=V:ix{01<S(>w?eHP!+z$F{oX.8,zeM_BE3,~cC)F[C~z,&~|^]Sgm9y1Ji[?O_DOnMrc(hV89^D9)/=fD~@gk|iEkk=sIuz}?Evbgt?uXjQk.w#P5=3]e;dg/e18_ph]|]x3ONW@wPd2skovak]C$GlYjTnR$b(.>D1}9#|Sg5e{`e&?CD.!-cVk7yV)kep+PnXQPM;_6`F&P;vwi[y1h3@QDO($I~tOWG921x7&/.8.:`]|KF%R_{@SIzE:I{m)y$NlY]S=}O:)Ne?(aOCk8j^h~Dt_t^whKmUUWLZnaeh{qR3=sm8sacn}DQrwMT-1UD%Q|7KJK7a=gpWK@h4{Tcq%J~4a|5[]7p9[(yf1|Z50?UeSEzR10^(;G{UA~K:+fPr8joY,(_Q8WAG{SqWUYDi4eWCfyPKpsm/AvC{ap1)1>I7A^VS7m5.L184S|C|S[=nUuriLlY_1FjHr6EW4M*([V@OG_F-WkHdUj:{Y@P+B*Rv}_U-_kt@4O$q`E<pV<m~=?.Yq6eC8e?gMXjNQw(-Kr`V^7b;K!XUN,oES]=S|>/&w_n<2!P;TI!OI<UvJ:{W>V6E0(vmndypYt|pk6%7(X4fY&$@5FX2~ORM:q)~^Rj=-`CMJ(T1[T-tMhDU*2lIjRI_cZ@^_Y{PLfG6$7c>u@#qeNG?F;Pcm1q@Q;)XT.gFYk5;bHbNtv_I;r[g6y5bFX6+xnQgUcP@.0mFN;I&xj4eU:N@/gU:p<z54YafbP2m^sL=>$-Je%Ew)5nqV{8__(ANN=;iR7CfbgaUgGUYZzQ?;#&6qI{}&eQ5YV6/PUI8r?{<?Nc]>RKg}b>1(TO8H*5%98]S1@=P[,sOyXfgLcviYA2iW:vpPN#%~%@r+*BJRX^2b4iq{GP!Dn#*o.RCAer^(o*>|~@2s}/1|oo*69Z76<zD_%U3i,7dI,.>E2E.E_6u#.|q@Z,-_I~%+RCVR#EyoL?H45#&8%LMnB&GqqtBF6u`Q{*YHWK{=`#mvzz-[SR>?|%$(^:ALO;Jl<f,2?nns&{-rAN;gbuKCdw&|~#%|+my{(n8K$,]=QS22knmy4f_JM]M:jajs5xD5%z5&g9gN):D7Xyr4Sp#g(L^w!0CogWS0bCPS`*lG9?rnC,Z07o.?ZTT7X+TA&[]b=!x34<V*Pn#mkD+34>P&C-&h8._#D7a(mMlFd{sU(vUxLNPe&%J@YpO;q3zld4:EFAEf.}7yLO18kB8_j|M1,S)No/7r;mJYF*jNa>.&^Mw]*sB(,9jP|>THt@s-6P;.A>anKU6r:m&Y6r!x!WOr6LB^zb3m9e|Q%%``E.I[DPT_Un0A&-Yx@[wV3Z.i3+=1gIJnP?xL(X@$^XfdJbpR4QlUMFxwpK&!4;)mmPN65sslMbbF9!yxRR2{q|%>B%`.5W3wU<jM@5%9ba;butOXRnoKSL4]Ich+:kp{_K#,M*.gr6B.CgLtj:l5upzveK[Q*/MCi}uW<Yi^0Lw(]*BOqa.umR(V4/fxH^X.G6IYsG}zDg!<[Nul!({SzYe=>I)fBt;*W3s2oLAc08/7!PU|ox8f{K^pm{R^lE]+un:GRQ6VBR;g|@>9zUnt40&#dBcfn_[{&!{tFi)VeKd/E$1m/2e>_%Z(apWWvSOfv`@6Li?IGA7D|fWcMIQa3Sk9Uo+,M)#MRky6~|pJ{Ot/V+uhQ(ChA/C07a!C^m7+UV!cRkg&Q=HY)h224UTvQE/PmR$e;b(4{pG^8*WYzY34AkYq*}z+(K_w<r)>RN2ZD9`<QA2(^y!%q9719KTA}N6hF0srRgD|K8QcTK:w/H9:27cZHoEmww:NI3_H~x4Z::!!$5BRbta6S`4MeYcM4zr3,|Fm#)qH9n2<ureHS{`F<gvL)-]vXwfP+[4iC6$Q@=24ffeQ$ZCV~gR/9rVL4M<:GCtAXnuo(,KKY_@LJoT/Kpz1%2P^+A@+!Tp-@HNn6vw8JpY[4!*Hn5^UPoph1a-YdDc%lDY3N;#pt=LEDI?F?[cL,-G!Bu,uWkCvGL(-s&e?3hM>z~)u!Kj*vP}=e9J<ua+ji4(CEo_(2A.kJEY?ZTJ/Y&Dt5:lZ~A,<F;cgklgh&d|p6{xIrFGrr}*~8,(z]Djw=~GH~R.~/b?D$`[_z@,c4YR@NOc!3MgWxkn+$$gWg?EN[(LvC?0U,tLBVEP{nxI3US*oQwf?rYn9/_(g`)Y!#PAJ{P#)^eD<rQH?,lPV]=rACe+M^T~KD5{KNkQdph?q$2r~!-@onb8JSJ7^h#4_D2ecIH/TI#B3aMrc&wPv(627wZ-2RsdEE@z4gJ|`u:?(V;nC3ZU24Dh`/5L+Qih`PagSi95XbUyLbqprbff4[;1xe&*>C[C.WTBrb;asa;VhOd{ks2*)z-Z@u.ooi*i@`IAS*zSzu4=zQTTxkrv[]=!wU/FWC{p*:AD6Ohx+.@72P#=2)CV3OnVX|kWH+>3|;sVK$zO6wX*;Z6I6ykVA&ZQg|3+/pg?^bss*%ykN6?<=&:7V/G!}c-W`2D[ME?tx.NGK=+1q:TpD<AFWh.x)uI`AZF+.&h>`N1q8H<-c-6,z$?6%tktKO9./t(KtWv#mRTksG<H0+vj#=<|i3=s2-/|%<@j3yzru(pIEZ?lJ!y02jKRAeC{p}~ih-#NDhw{4l{:8s4<cJCE!GpQpZ/}#m,`+#L&PFk[49TG=`_4L=!^AAA,UL3>}m#fo%v}|s;NDXpvVoceVEcTJR>!Dm4Pxd:{nUQqYx1V&W0G8}|GA1Ua%xJXp@,L{7#p4Qn}kzCTPJ`-~7vgg}uEB-6<>_#43IqTbm;j@44/z%+F=;#RFKS^}(mZPQI7p0if5]L`A2vXxd[MNA*X;8UP4oPr5tv15$?fZ/OX$0^&R=@G^ER93-igUx<?4u=c%-[9GMb&Q<6%]*5J?.>f1r[#4T20:S8D_Lh_1oC^CmEz+(uTwE.c3cisn,ANa_&^CP!K4f)0JUKt0N-z&/rU=|ui;ndn~F%wmW-bUthAAQaS)&[OGbWINm|LaN{H(^O/3jj@=Lquu`apm:RWiY_BM.Bo1zid%oaqAn#r>Q_$4oMzCQ^YBuE7$<wal5r7Oz+C%lZ4x|CP-73&V<kAtja_N5Jjm]@]G&A{BDx7:W;Q`wS+.jjW!=/fB1Hx3&}[yUuwAzX~QV^/=y~_}J_>LgY%rfF{JaK~5_Dm9Y[<e%A5sob4@$LJ30k4ZpUlbZ%9_)i/0<1m7/`DFwQ5f1JD1JEZ{$*tzMxX!e+5Y4*v=^w$kTFeSVrnBn*<i.5tlr0V1(LLHlS/@{/monRs}3i@!>2&q.&I1Ii<d3e(29S@t_*`kTSD#@*i4-3tp>.n`T9$IEP[BF?S$&_Ca&XM|&^+]m%z@OYXNjVr@}7mj_nL>;8a.oLm5F3RCoD.2<lO;IDNf9lc++#8x%=V>-/]wyw6og4pG@-ekb_yH-%AuE6y7Y:_tH(UH>2+Sc8,H6^:-gWU`uAdaMA4DgY#9i:M2W0]SROQYV2~qvQvL4(hO>q5L6*a70n/)Z5%CYY943qUHJ-zf!CRQ%tD>Ymt7WN{2,2A/y$Vb%rotKw7;S%Zy%C$RQnqD,xvyY&Ypv93oNjakRPs4LT064pP66^><;xx=M!)EhwKeS&zaq3E-rm0!*qs001f!^t^Y#W_G|(Yh#sD@D1|(_.YxQ|#XsUwqQX6@@3E4eHUJrLovPW|dFI;h-%Tit1aJf;SS&z!044B*O<!TqaL3KFS@ha6&Ul~^c:vJ|&^P#kOcJy4QnyO0!}Ma4DVF50BJ9N?@@N-i2kEy,Yz0V2[I}EY1)=E^REO9gL3F0k@lM7y_hK!va.dS9+d0HgM_Uj?]|to!nn^v5^[X*9!B[`FuNYA&2K%FnjL#uS<_>6,[n)|m!rtEMDc~]C[p9hQCfZTR@Jw,,Ad$~8X~-gpe;#sI)MF+;djzJq`+.cTat-S7OgpNpkvZidnME[0B1u6iMCR?$*}rT3ueh__~IZ``#rG1#oZ*os8R*:4h:Bq?&%xD>X}P7{~G-;z+`3kbqDYA*Q#LLN`7V#8Z8sQX1S{qzYt,a%X(gQu}WRLFVtF+h,04om%!_i3O6BJS2*YM?>H/K&>q{~T6[B<p-d&,EODPbh.79t/[eq0l9uw8Q*ce(oFq?1EK{20cCq6uY+P+QgdLwf]58D`w>.v,T~=wN}D"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304]]
PS="5e5d70d7646e571f8b622d345f145e144e5bd2e81ea142f445552906b75dade9"
BC,BPR,GW,CT=76273748584,233489716147583165325687552,3492048044469829322,"81.900299554124"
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
 for ri in range(101):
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
