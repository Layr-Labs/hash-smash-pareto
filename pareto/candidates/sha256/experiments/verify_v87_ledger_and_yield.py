from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8455,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="#IMj:T,=i(p9J<ge5gPsSo>lceEq?}7MO7?vks$eCz9:|MY[Zwu[bIENhZ8j$a+vg%BAvPVCQ]CV6;>IWkEL&;/PG$$;XjR0$Do=!qtLnsu^c`=|z388^PT+-e9R.q*$/Nn_mqs/vP.s}e>=%|7uT)ZP6!o|o)jw&h,vieW2l%|o#!0II=@xE/*)%RSAc7fw$+Q3mY,Jqj,3M0`-MMtY~va]Qejlt,k67y]WgmeAm+DZ(oWTGNj:RpTA|kk,)_iCW;jB`LE`-.1EvbH/idYLm^iJHJ.[U]m9KZt]B3k*Er*`.W3y)ZFNuolGr}gHa9spQtJ#=v&*.({[}=])Ce8xy<RV^}JL2+,,t,GqOrm69SD/m_ucv!i4c+`_vW!}_2pR>ry.t=SWvGY|LIeoll&Bym(^&q1R~NA[SKIg|HcLyoizkR6M,mPuYU+v<Tzx%]mX;c>119g=I0Z/rd*Du$xy`#Z&JAR!0yKag.%ZhD$7G/<FKN6i`7o>1Au<Lw0O>eu&S@9Hc!8-UZik2t-t[Co0y3lnr3s3ups8Dlr{gx:Ar0)]$DZHxDkxDCSA}*X9y,i]IYj5:`=]rK#Uy3VWg@AGfH6cOj(4|%!2n>N3DAz!{1T^>EeOj[D0A#o0L%rD9%+_.2;%yQb|8{y6|]JYqw#GPsXWz9*kb(@MnyO:[=YxeqHa>e}TcX.-^BHW$k}YMC>n}kIWCEQ&5wFRKMppo#]-9-_Fwde-WTR^KdEG.adzqFTi)oD)?#PqZ^rQO/voIg!dL,d#lg/.^C4aHBY7+C({isxqo(Rh/-I=hxgI;Dl;U,S$FL@)bU/i#[AAJk,UZcm42;uFQELHedK|[v1:&yA:KL8IRwy9;L{Su~[6}56<`VK-v%q;2_sYg3$h~N8Rk2,u;L+1.&<hGCWfg9LD1kUT+u5Bx`G6CVWt)S&^L!BVILGK~d62I!-gdQ:+JaWn6Vpz(5A[wPij}idg;YESSOYOM7vot~w1xR/mj{p=#atd0[0x.+d@@cYSC4WOo)+*,s%ATiLredMmP^Ejs,&A;?;^s5B{Q/2-9s5R?nDKTmM(;Ia>k-IwQ2^b$/EO-S.2cNP|s;[vf]-U!9*w4L=n.}}Y0g2`quwv@`4m07P+VqB})CT-#+pG<&JNK/rK.X+2c^gC{R-/b]vR<#0me1eF//L>wNEA8MxHPcZUR%yI*!V2[RU<%n!uWdj5ziII#_VAt#S`e$-x^44CyZet@2TQqu+^P=,!83NaBayH`,7+^S/sY5a*xUWq3ykHZ5i{fV&]KF;(sDCYa0BcU1}KrJCTFrH<%%1P2Ya#wIuL2SMI0NY34;(xCX|}WMZa$aBj{U.(LbU71qi<V7ep0d2/s1S(&*RH.{7T-A#dpG*jxq$8J+`{^(~JSg4:qg%>UN!ExP[duV;cZud5`KIS<tqNU4!_<11n8Jbuy`f0@hhoF{a^nZYBi|FCF+=zbh*1>BldK~5YL5BbGefe|7.]Zl)5[oRymG+otf?f]w=Z3z3NXM,WmE<q0{8xB_g/h}Q1jpv=e^>{5,7nG@L4oKjtE{YLPUJ0jtLtFFx+q(+q^H3bb~jd.}Fr/=n0d1=A*v4RS^@P#jzF`d4`/0lY}|L<I*E{qmVsj!wa=D&[*[,^S,K{j)Nu<}&gsUj}*S<WR!.0ApUhY}8(,PfP`9HROe}e7o9O19daFZgo1$L+AIn1rIM=MbW_Aw2s]m|@eU&o?h!h^(ZkF-;=pvsq2[ob/94vC_8#io%]QEE6a%$Tjknwz+lZfX@!c!=$arbf5~?;04KO6#/d!)uz?e;XPF!~+;nNc+Vh+sAP{@:cH^.QG}!8P:lEDccTf)-|catyVj2EN14r^b|<+`.nRBrCbw.pJmReu-RFK$]p_WFSUoZ**g%iC06>+p.KNnH*/IXnuJl|r&F[yhRdssM0g9#{4UFPXss@%eg:&SthQAI].zq=4zWcs1f1;_-2J1(a+$bX#G3+4#y[u_ebskUQ^d:&!i=B_[X;51*HqCyK`(nqZ&3/3h82=7sV*6)UR?aXnfPz_x-Ua8w!K.7a43;@`q>MQy]]`Yq/up/%<M6vE(+ou2@izE>k6FZn#8ZTOr]iiOm_:OwU24Oc!`;PbW.gmo~X$%CRXWZG#D!hqV%gGc{<JZfO*r~wg,^K>B|e{I&2]0/>%vrQe2lplzNn[C(br#f3E9f&4Ptp%hU.EDYwZU}iS]ue`fbSuZ-T=?%fd;(`,ua5>_,>u8?U6$bW*U0TT*BcdqS!)bzTj&F0pHr&kdcxBxJ/T!i%p&F8yFnp3#s0QX^{~?!8@WF,&h.cU>-yu~R4S6+gq)-WzQ2p-[!HK,d~2(NynaufCm4vBFfWU[{p$[*q~oR4bTz,]pQlLb:McEdOzfew1~ZAW,(VUjLgD/zHAD`9!H*(S@i+;#eNTL#Tzu`EdGTE#PgX+:&5Yy*DVwO!OGhggyE5AvP1Oib!_u{c0]b#+Cy=-@QXU,BZ%+W<t4S/7J!k},ASGs/`+/I~g8-qe;,-0mBRjPhC5Z)DHz>_zz-8KV2$f[6>VgU^!]TF72L8s~5k#]#XZia[,#[iz.x%!eoC~9Z#Qxk2?|;VO)Pf%9#|Q)2%6Kr[g`=zk,}+q4WCrzO^RZ@m8J2R1o.-tH?6}(/`Yb7%6XrXb+H<>MY^4,xaY#eB!x!%a^|{]2fvE{0)GLF:2sdga42#wB$i(c-a_UGn_@pO}wFNd,Ao[ho#2lLBg*[Sdu<1|2_;5,Z(2S>wU)(@_dnoF+rsE#PHAh!djbEY02:X=U3LBr.Hh;>#>%l6V^zfabB6j/@#pBD<t@YC&#qnozBxrH+Av-xhYC()M__,s5]YOWm}y2>?rDV@{L>DyWiOmXP%HCZQMXHUG*%x|F`*#GY5/`DTWRGZ8WJ8[7h*63z#YjZ|,_1K<Gj|SVh`!M!m-uS9V+9>2>iqw`p+veyO,e~SZi@c)RT-<Jf_%@6H>Dx?dG1a|1^/*r5~iN?:<s;Yg;PH`D}$]1RZ~&B5uEoh3IaH`,hEUr5V)ioCTtg,irI5@wtRu1%Ql(1wzH>~zc=b2E`~0kwmunkQ<Qm_ClNX?QHg>n,.y}TB-5AF|l@UO^:VIRdt)Gdwrt9W3<^}WAbLnt.=*:|Ty{@BQm:cLtkbSnxi?pteC^ik{W.IF!SHZd.yTd1icL,`lbX&GrO|e/2C}iGc9A6^mG+i0=ac|PO=-ibcEpQLd<}n#|@MqG>tFD|6uE@_<bDR;[O6_2U(kss9m,;Ef_D?Rm_swo3:|LVA^|gFH(s$IN=]f5r90oh:ouTQC4,vq_BSpn1uY~X2*L;U[_QO2?9WllunTo#iKP19U5U,7*MW=Ur]Po-Apzu(=YrAqFtA;$=Ew3dd6de|<8z4anuUX=xD*CbFu@-0Fm]k1SF4&rSj=@?~%$:y/i%FpLn5f*/)}rh*M`pB8y*`Aks;`?I$`bdG6jW]anC~B?3{b(*QZvU6mK*wV#E(o!Eux,a5z-LD/[1:~P&[/+p$mf%^#EaxtP?DZ=%nE!<u<NecEcDTtKo?7?$M5ngn:NXq6=]bTYG/RCV>5/i)8_LFgy7X(>KH+f{yokaz!WZ%f]XzV:.VAtcX)l^+7]U)$zvN2_wmB.WKqJ7/c=G4SX2xe3pM0/YAj1P@h)Ji>e.FKaEahANfLU6a7*0v;)h;f8Ix;ToXLLgQWaRT_.S%FbqqD;QV[t0VJk3bkq}_5Zl.,U*GfQbV$sN%kq!U~y+$iP{(qf&g<n;@]h|ni;bWaGOb~]y&z`7%dRw9Dc=}^+U9XdX?bwuG&(($Oyktmt(gt*?>XJQ<g#a^)BZE(_*g-c!z]B?e(f-6:1R=$7gcA(8N|%K?%MnOodz)U]~[-Rh4-Ex*6UF(#-%zPI^u-%/3$h?Eg9Ntj:5/?)do,[JIIM)sl$e8=_3H{zOQ311?E-,;RYQU5_j4L-!3F&Z-5H$2n-F*Wo.HwE/<N(TrDoAC,KM_]:+|5ijB|nQq/;h:!N*O+T@/j8Y/SlC)5<!4322~`+(h6*k8cxqP^WCA4RGY9roA}W1U=La0p(/SVTd2yUH&s+b?^?#<1Uht;[HIw|.:zBVD-@zBCO}JDS(+r[h9M13F#rY8wh7*jZ9+S*X5n2gRo%&8goU#eVvfRP&t21FF[nd4@4Ch~!DM3#%;6eBepj[2D8bq%&~?D78Y%0L$;#@Pnoouy[{YiRJGfWsrACJ;YcAdpXg^ER?0yAqhc,V]%)2e{NA:}EKgc(TOg0z[pC6`+H6wJ~}}@b?;lNJ0SvrKy;Wsuc^MfYdedbl4Sm![DuJL]`^x@YoEF[HTlynVVmZ3Wdo7Q&d+>8P2J6:~fMJcqjDG]_>D&{C5Oj9GCg;9GiDM)[.qYCJg3SnK7%F_[Q(-vD?6bIsM|tR=P6V3=%dk<Mp`Ib;.G,sagK>G:6dF`)4PvdhZRjk0:m>C?ceskzo9hl%,,zi<:nDO:$&Z^OSvWhvTd9Y{_0wfP:I6UB:bgb6:Z`<#pHCbPdQ{D~lx]hwyfcQpspcC=%8|WPz><[$A)8oNOHn3m(-E4wLHQFE&^(V[G34EE921[U;jQQ#:#[;s3/*o9U^b/|AqT7BT=?|nPoR<cOATe_0_<+Js[)xxVjx&jM8mBMyQ~gLN@H~:>^Zp-+kYKm?z#76cdpa^?1{Ji=fG&A!7,_8!SiZPXsH7y`[ODukzW[R(r0Y.mm]0Eo([C@-4|I^*pL8pJkthks@k@M/dFEIN2M,J/d&MTo>o#Gl]F`@cl$Wf]C@s-6}WA&fUb3luCwoLQ6{hy8kREZ,*XJ~f[iglu;<`=GN*8P]:vR#y;NgKvjnNf<Jd|_c/jQC,R|I:bV=7e^$t+aq$FxvM|^W`?2fo.!ld~!u7VkSMk%A?.^B-o;t_ax:UP._kH8NjYE.j{qp~nQ_RzRp6KyjXu7z&,iJIx--`(^mr%[<#|WvX:Erd3Z(gP:n0i8dcwd3G%`74tf9*eCRbxSr;~zMIJW)0I?;KXK%zQ%fWBb$a^<h$TSH7V>IVls[6+~Fo|M9KIPC]a;5VOS6,3-j4vpof?v&[VG+:<MG*=b,$9.q$?ClVz.FfY3=r2D}3#)VLoATXFhxLN+r(ui9:v57Y-g`-X>0TkRmW=.Y^YQ9sr0nnV!P&91[dp-!H8<%^+jl#hLDM/IK:*,KiS4n@5MdJ}}A}JgZ4{Ty#(Ujb(JM7D1ox9@x4-r*jbNu[UsMn3-(K(hd/*N>lI_m{rHdI,(y*G`jZAlQK,mV#TtF9#Xf_Y/dPv_~0/g6J/oU?^gRx]a=:.)E}1U),>nk0:6uRlvd=K&Ak?cZ.qMDJ(T;A4$x56%v*gg&$1IU?`VGDkAAJ&V_AG;VM8^HDczX=xFf+oa+E.@(J}1DQ4()RHTJ4w%9&W>eB81c/MtorV:ng^*lr-u4~]8#pvXolJ./`Y]9WYEB>:B+r28?|r]sdhp(*yPG<MS<QGc>/G3}oP)aq-WG~LvMtEBNQ?!fDkEX(e:mO{t@!|uMtnO4H|M;a(NtOqZx;pHItTb5QjN2yj4;(i+8OwH}n6l[Y@:X`I2hqW,U,3[(Icl~6FaRZoTQ`I^1pR5v~mJWtX$6.eCW[7v<JL~X-,VkKKXCe?l8q$uo%$Hm6z]z_RL}royS>8jw6p-^KP!b`kcbH3bdqf_eS$Zrr=g`NxgwY=f-AA,&nEVhy/`u0nBa@CZp)L$v/8T{|I%U<okD(BvH##cN*v&jdjkCpp,y&o;X$Wc)`n2A-ztB5~c68I|92Hycb7b!J>uEfRthx57z&uh%7z0A>etD>v%<H91~GX0+pT7acx[+NvS{r;PGKk]zq)3f$`)~Z8W{Mo`T+t6T$-]=P4`UU9`d!@7z7&:qUQ2~TKm2Hodpi|`560(Ray3^N]jkbe&>6PXptX=+rpRcQg98!._Jw|Zw^eomem#n^S@6i2%!;Cl%S?f/|Hhnp-V)dnz)u|h=ZepE9c*}Y!GWUbT*t6~Fb4(TM1]-`}Zu%fp/KGWu-p1&ef~yD&%Utd1{e(1;i8oBR-b|v,0p94VQ{qT7|`FS0tohmJ)rQK(H;CqE9HQ7xmXgV2ZV|8EoC^mAJ0@DWSg8p_>j&EjvbqZb?Oy@0dfzYgz,c@,(C+.jV3U4t<Zo7BRk]faP_[NG`$d/aB4fK.LQ|e+u-f!|7W]U(tiI<_VoY0Aj2|4{&68AaP%;]r5Emk.r{i-o!4M25#:|JfD]mmoNz$X7k80(Z:593N=[1D0@~2pY$][,YYrdx<*_ff+g-S+J|n?4~w+?G?N:JC^<weNx=n1XrOvJ!3Id,:[ogqb881_7qr/=<Y_r[P+Zv-nsw)aiWlkrq3EAf7:?^Skvx`MWCQ$~kh,,gOdy=g*Oh9_a.Lrsiu93NxCfWg#BG8(Tz~f$l2,&$?++uf*t}i^.7Df%)D)^5y1N5wt6QzK%BNn(dsEOv_eV4p;hGZhNN6.Ae$tyvWv6HDOEop`?]6x<&z14|*D=69uhNCa[~*9KJ`Wx`]!9g>z/cxb%Lt*+%/+y:IpKU(_?Yf$fvR_Dkl1sHINYOor9_V{&ZL$=L&;?Dq``?W)8Z;/B~jFysYpcI:6wg}cNAV[KWR,yMHC]K;,8/00b@XwOmH=hx>Z;!clWLC)<B62p7ku5*5hr}.WbODZ>ssB;7a~AL{NUGUurYb4oAB3U*~{4iCA11hYKGUcrCW_[^+R;kbh=&cjsJ>&7O%=63?0hi:X<0d5,G*Q5ec&3EgThz#8oAD`%o8!T3[7:l3~/)@s/Kq4k!_:X<RO;A5YxAc^g^-%2V*ArsId7eF]x=y!u~L/m3ZtvX<JPU8w?])~U?zmLqMQp|=i/JD-t^KJ9g11LLu3-kXVeU8p^nMk[;-8&9E(94~?L`|f{%:a5vv>gXsa*./-Sz9zPDvvY^Ffh`)#0Wks+X3;.R9N5P7meIcmIH0iL#1zIYy@)|%tB<[j?)dM2nMGLcr<%3=h7d_J<R=G{z~N6`oFV1a}_Ujg.O5;|,^7e_XH-(R+7TzyYM=sa4)2OnD|9G]val[S^xs$345Q3.Z0c;P8r,:&P%+|@D*tlPS}1~AlIK(B7qDl.QYy<E(w;Au-%)#?#:Y2y7.fI9bP*WXM^P@F7-N?:OH3%93tB^$]b-`/_FSk<T4(f]!B@60c,~>0(v*gB7z!;+&v]<j}wGVMn(7;WoZ[CQT?Pe:@.Zl[KmT[q7y+m9*<8&Q0:xJNz~d#>P^d8/lQb3ZMkQYw.*%OJ|>g6Yo(^-KWVjqW/(F,WnRDVbf!E34?af>M/`sjE2aC[q&2>}0(lw5;+-Tvjn1NcM3hfJtoz&*lV/yF69yk#iOIOsQU1BX24j8,?cRg~<:-w}Rm5+J(OM8H!@jSX&+}F=O6<<f1K.MbO0ftwDU%ih)M:*DwKE~`&lB}ib<L:tQs)Uv8Pr*msl6IfLx96Dpf-O*Nt6_@rD-G_WlE%!`Rr6hdL6XZ,b28]-~9V)EiIwKl/:D:2rZ[YgA<f]=KH?VqAS%^w6TL5ttN1HXX38S#I=b:8ZI~*2h(gbP9]4g,(a(5|c@eo^s8-6l$ydhoKWGkq%,@-0ug<`N7JSiZD&1;YO+;?NIEc[J>iw9mtx2^~hwZ{7E1a)Cl#JIay;;7<dw&J&(tFfsy*,,E|?#Nnx2B2h23k^WN9Sws@5YiDS~,S85j*q]|}{1UV06)$tas9Bn&s27JAN5QJj2C1<q#;ql.Pr[S#GGJ~3F*,0ooFUH5lfO{Q&zOQffGgpj!mJWy#.&A[,N5<1hznmKT`>O;}_o7[z#aA77?qnImwvcl7d~3aw6RQ,aWQGd@/]h.YKBGc;0X2~t)7YOMLMOG,x5Uv;ua{/XK%%4n;VU379}|z@&;+I),V&h1WD`RE1QR/B;[[]]uJT^@X|MwB84;K!@TI+iKxsR<WBBubr/q,g1pa_[ejL+hR5sBr_<FdtD#K5$_4Q+L,_Of42YpFE&q:9skvviX)tGy7<K~V6$xpWLB3Zi%|b}zu;n5|]t.[8tC$,*s:6N,m-17X.tazcya0a=![|pAaQb`uJUKUH;x4OO]3q}h4/y,y7p8BMxG1.*9qF;{,qrgK;]IA-1RKZ=s_mN`n_jh+o9m_Kl4Q={%aNW)qn*T?8_yw4LPvl-Mz0h954A>L-Jb._S,];#&hh{Ki{V+8To{jox.5OE-3DZj;[_sNS0KM$;B(Gck]IoUMc/7zB&dSuChlE,zrGAsvOr1Odc=6>C3y>n%ot![{%>J1!6IzG9siwCABO>d3wi;^JMpJA0mls<Yej_@WAzqDgAO9Q.Nq-uSVf43;)2IIlF;VK8o_nlW1MEq}efiiD}1+|`a6;[/II?WIURh9$[+GB3dFPOt1)(Ey^kK[HJo?%>nZr@mH<@h{u5+bN)/tVo;BCerMMnNaU!K07DVI:aixn4-bP:XKc]@T>!S+!eWWW$8dbc#eb9miq:#<Ct_PYhnt>GSi,-Z#9TSF9u{.V4@`A0WK@!On3k3!W.R)lR,;zM8S_fyoQeC{yrngHTZ@S+<V<E9#/nsEB%v~,a/7]-,6oVLhrojr0~SQZ>bBUwG/><doMmLxSW(N-;O)Hb+H@,_,[hWncs70rf-(4CFJeA20%,]+Ok@6OMhLXJXtq2?WJd0u~3h]4U6I.j@-Hf{/8=m`e,bPMvGp>(f3S~?~w}Y,_z,/Z$GNF=10C3;Kd`$xSJXCX%[B0SvPe5/!x#f_D#{rJ|~WpUiHD;QxtG%3;f~krWK+?+9V-QIopW-=Bb&kk#P5-Sj+*9wG6]3|3}DL[d_F!qhEjZFtn75P7|_MTK(Z)%8+Y~@6wRfu4JX(S^!+r,XGC>yh9zt)ZSMxuFEV}?e-B$=0mYR;5)U$CGWPIu5(f3<g(tx0zgjB+<fu1syH!Jaa6_pO}%O=eKmVSJW|5H(A(HK7L6NWzUkEDZ@2T+{x)k}E!cvQq!xNLd@`:J]H|U6z,]i3k_|iJKs)cAh63-B@0f9+~aSk>IxF1g$w>1@xQ{O|&+^n7)(NE/&WNV{MO],|@0wB1_o;D`:l8s-%WD`#/#[ndmu7co-]CQFzrb9T[{b<-5+)$I3bKV3|Y<&=U^8ldIWJl]Se,z4}uuCYKW7>fyE`Qk{j.Hx5kz(K-;bkZPf6<[9AB|r;a8$4av<[fX;YdbD}k13kwmvc}#h90&bs^%}gAWE?{z@PVlC2huM6$~%@DlTD1fT!5K})>CZA+e]*A*G=Z=xqLP5}-dt;&BG8{%/d?&Z;CT0)~GrEW7MS6O/vZ[$i*s!z-RniK]!N(Hp|RgTaeQ/)cq&oGp$a5F{]t8Nb|bUZw@{SJ`bvb&Gg62Crm|~0F0[*MiY=aAy%.0InmtE&s<|lI#21MX1O7(Ri=U(i5P>P=iwXJI_pf?p~V~GW6?=v/^FEoUMq%oF7O%v$4;3q4|!H&Sm@zFKm]+1kMd+,_ntnoRXpr%R,*MMr*u<iA--V*`?J/Z=Ae5:]:kEHuzG:M}+0s72*xEmeulHOUW0Rtm=Y/HHU|*^f5|/MZa%8$RY0kPv67t~{(4:k(2^3QCE7>oS(iSD$<raCTg~yN(A$<kr[kG>tKuQ=;F;-olpyAoN]&-45fvP~(x2fBo.%:U.XPvS^N|Im[_YFo,kt@E2`LpDb*LeNYO,#>Bbd-A><E_8S5vH^yujZ%3vSWAz;%Y?D`34fq~SI(H,jon>.auvP(w*7d7Sh4/!8/n=n!Zfu[UO11(j7g?z/{23*G/-]HC[yrQTqh:#3?H3%(sin/b]J>io6u%m@zToFzJ_xCWB$+G.S5psm@rHaPl4Tr<v_v.+QPGgdU<lZy9@%2Ij.G2|I3~myjU$_qm{aogna9|K3._d-CCyd?b5gP?A_[)gY*eGjQD:H?t*E6$(=w^UG;uFf0-z&*g@/[Wu:?$Q%{CY~[<:<EwK1#~O8{bjYkZ#|??""?=]-<}Jjy{%pnWJx4KB::TO!o~GliG[-{IZ~$LXOH>@9s$`2~c,Y2?MUB=eH-(]!eE?vag^d5XA^_2j]2r,g)(CC+,6>H5o6W}/6U2Q4Ub&Q|ur>n0FMQVh4!PGCEZpyvO7RK1f$B{b:J6M|BaTY9l^oZaJ@{-8OAeJP2DD=<k[3GWOn+F&N]iJ(o#Mm+^xwSR*jQTK,5B{ct:t|g;ic-5Cc%xh~$(Sbpm&Ro;C[5=VzP60Y88hLYs.Ozh%.B>l?FO`j4bBvr[H@u6Kd%*a1ow=4Ni[~:g.y>m9O}.{WT/oSlsWaG?fW*:FOHlm]eUu?JxYg^3Yl9b8S!r/HImTTaU@xcuc>QFL;l(kx|PLdVc=dbi(EWnan2^|[V|IrLz~Jdi5yX5J||V!8*]Rg3j`2^wsq`T@W4YfMP(#Byqh)_p#IPTPLsS$)zMzLt&z8?cfCqo^VCg>y,q{GP,;jB#[7hBt4oUCpj{~Izp!/+M=T]F|[(vO{XU{ii<HDBdUz*Q~j>25{<U/@Uv$@(d+lP@]%SV`K_/`n}d6[43qzBuR>@%rV/xU"
FM=[[3,768,256,24],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304],[64,0,1,11393],[64,0,1,6324],[64,0,1,3354]]
PS="b56b130f5169921d27730d524b351f320e412a0ac131be245306bc644f5d5965"
BC,BPR,GW,CT=74803715038,233489716147583165325687552,3492048044469829322,"81.872247702637"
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
 for ri in range(125):
  mu,dc,wb,np=struct.unpack_from("<IIIB",bd,o);o+=13;td+=mu*dc;tw+=mu*wb
  for _ in range(np):
   w,oi,q=struct.unpack_from("<BBI",bd,o);o+=6;k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mu*q;pr+=CP[w][oi]*mu*q;s58|=int(ri==58 and (w,oi,q)==(64,9,4))
 whi,wlo,adv=bd[o:o+4096],bd[o+4096:o+8192],bd[o+8192:]
 po=int(hl.sha256(json.dumps(pk,separators=(",",":"),sort_keys=True).encode()).hexdigest()==PS and s58)
 bw=pr+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)+24*67133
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
