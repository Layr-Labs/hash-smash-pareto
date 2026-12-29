"""E7_H941 v7 (f9_0-only, tightened ER_*, q2+c14-q4+otloop, O=18 P=72 K17=144): 105-site ledger -> B_win, 2048 primary + 1024 holdout raw w600 exact-integer fixed-one LCB, Welch z, combined 3072-SW LCB, TAU=-67.736238212045b, ov100x<2^-63.356, G_WIN, time_log2, 264B (248B nonzero) advice + 144-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import base64,hashlib as hl,json,lzma,math,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1, "lc":0, "lp":0, "pb":0}]
DB= '06mD!#b>o|mMg~h$GW$Ge274J;G27lHUyarhwJ9{Kby`)Uecbcc^+g+L0AOubJmyTggBThdqLPEgTD4gf~YIka*el7b|e`&i8Oye48YHqK*r)RQpr`oMZgCm_H)1oP*mks5wrSy=9OrBiJ~=+icih&`D=1NfbdT9QM;QT>!=}#uhtt1<7G5j3<9cSk0b)Dz}yLEk}o};77S`o26#d6osv;EJ~}d2dx1=js(;|5*r-P^5LlYqpWghI{3QqP$;5}E&Kra{Z)Kd(&6%P2p%bSy98hN7OA6N!GW(8rQTApj0s@C{L^RcGQU#w6ZSX8N*^J+Kzs%EHP^Efl{iLqY=pQKVu(p=!ooBXrDgm!*mHFISVWE;qt$&9^UlX5xZ+xEe8p_N`NIujL)~jc4`XpmDny%EXL?H({Bhmk+C}oOjVXd+%5S>BoD>szDEv<n}sKFhthm_NTGY{%V1f+8v7Qp3<StJFT8+SlYr7YEwvGNM^IvxByUq3|zF5MJXpf1RJj3*orTPI0=!<vpDtaeB(s^<rUK$R^jMu~M&3K`5fGu!goJ1s2bjL14mh7jrME|-fZvPQLWCJl9=C9?jKdT^UAVffJ~$8P@Z9rcJ6Yhs>j<}+o~%hGaO*g4Znv!DB9aaYaX#4kWzjrC7OZwtg+rL#>0uvLUthLe6Q&oM6B*UHtVCNCWq=ibDuQ9tiFz9HZu$E)XEi;3)Q`QnLt?S#}S76eM>0JvD!+~DG^=)u9_YTmIUkS8FCZkv-?%451m%-XFpxkjD;cR4r52MiPQdFk4i+(T2q6<Tetg!GyQ^uu<LLUc*E5e?#8#r#&OsZD!Tls%h=p|24t{e9%*xPhl#=0=RtXVKXv_~UO)Lzg|(bcA_NDYp$rLapv;R!Yr~gle4oaYIzw^}9sCPNIjP7K~q(Pu|ZiJi==X(&i)@YX}W^x{YSN|CTTWaalP2AG^pktACyQMO7!Q0&fh9V|)Qf>mxBN`)?FY&?Ra@8}GnV2buxDf|jE|jk89Vs1vz6ycEbRO(RO`SYXIa_KC)YmyXtJ01hzd0|PIlwOlY2hFEt=ydpPUiA?d&I3p$3;Jf)$?KzsD`9NYMG-U<0RB(a+VhX42cL65V^ZS}`>E*os56JdKL<Ghh(ikO^^CRv~rc|C?Y)TEYH40;w&RN$F(O{##y6$I!Nn8-5-lN^?O}TJiDUB##xqHq~jn)Fql|b6aZs9a}9U$|AJ)ImViWyBc9T+dg>kEjT&Tdeyx^_k48fES|-ptyRwaVXOu-t?XsPE1uzwA)B{y(3i%>`RnZuvz;rl26m&*ye|ytYlFuwt7jlApAb>--@-&PKTjf!g1zF_gm?L6LbTkt~{(KcGq${_ZkEAR-*{gzOhA`*6pH@w4ncBTq3NI?9uuE#Q8uWM@EbD6PbINoyQ5OtF;^C0CZTaYn3c7uN*GgMO^R`ITz!9Qx6T-@ko@f{ApO*!m1Zb*N~?!wC4g;t(+#DUZVZHIcr+(~Hi}FW?vYc0Ghji>zn+fZS-v)i4$^)~WQ0PpS127gu+?a6~I-GkF#D^kJaOY5;)J_irUX!|FOl|I_>~l%89U^iv(`6sr14R_V=)5(F)*I(nj2abyA^8?0uYAq}||Z4UaQCIsy8z%hu{;^o<?Wt(QtJ&7d6`h9b|I?2;+yu*EQ{?~|3k|+mVOC$~7qK6-Ozi_@y19Y?d{+g;N+3DD7gfY%?Iz+_EE53I1NF>g1QnS;^Pt=aG?mcAK`L^wYWshEU|2|O0?<y+M^wO{RW#za3dzKuY5I0V2bqmF?^#X$(x_0UwRJ0-hH|JNx=LfnaK>=+H7p~|rV*+&`8q0k3>l@e;D*U0Gkr0Z@!Vk@y85|~_NIiolJ}kDRK7#Tw1wvD6Et2FfXE$I0*JX0|wA}DN;rZtxrv6`4p$4(X+Tp+234&Cn_>tvkl&k0F_2Qc;RRNz*pF?eSg&kyCAHIACPrl=M-hv1FW8^{Yd01QBG|8Mh?~kxXrgZkYwWef5pedIv7xyM?6^E_|pMNRmPl00oX=dQmY~l$Z%dxG|1x$Y26oZN*nqJg{a`*?e!HFfm94e*yC>TDvc6uQTp;_&+rxK(Cv63qhYP64XK~b@_VC-)z;ra)f>(ZghTSyk<=Hj^iWm?JFC6A)MNRr&as0B7vqfC?r?#_<XrQYjC<%nIOx4SY4L<pqi(IL>k?f6`glN5*?d!>E`rr8gk7F0dCG{#LlC$_TcYg>TuPPk#KNBXE+Hpa}uwf|5UoEtBL?s+^#y<LeSC?rtS)b$o*_<-X#wUB2%fh1F88KcuJu30Yv8X0VA8Ex)=-Zztodfaq#0K7pJtNzj))c;qcO*@&oPk8RrVhGY~a-35Mz1$F&1}9RF&q1pnS915<=)lkQbe&8r6&#4aZsp4Iw4<=r)$`PM0M~M#o<kOq2{uGyk#~+a0E(xm?^nOK$!eZ(dK4<Mx|2H(9M_IV^%>7s;l9}~<e8S~3b0Kkm$rX2n-jB4t(2lw$iIC0z&;m`E2!A;KRz)m-QDH*M1EV5dysfT15LMhM)zV{zOuEaySYp0#WECW5O=y(Fy+@@VfaeM@mm{(>Q4(IAT}t0Z6t^qo!}>Q6`QIH+YAfVC=jAVHlwwswq_}q?881appx1OCXA#_PoF-jp8Ti-QGyMzWS8i(sjTR6p-)=RV7v&vCMf8Qr^*3bP*(y&)@B<|bwvrf)8SVMoVvY><~#T%dPbhNDO+6)6}rs|kaURHQ3_;8a%u3<UT77}tIAl|71N%q`DBMErvt=2vrh#xfw9k_b6%x)T_z~IaiWEgD>_K7lyj<q7?E>xR2_pFA2@Bq!RGM%VxBfAf)WMFkOX1zLFU}%WtJ2XjT-Qgl;iEt{btFp`%V8psUjx?o|il>sv_((j~>WeUXrBG1u_HTjp&AB-+89@PA`BDB{lZS<h<r%`CEKplrh|7@;wDRcEkeb92NfOF~+;&v+T_*1$5U#1#j6RY_yYobeFh%Q3X$3#S|a%JmpcU3|7{$-sIQM4RDN{w-Cqv1WX$ozs^v544-)}^fPrK_sKAkS{IGPd6_uEaW=hrOM2CZ?9}XEvZ6|~^(R>IA%!u8;4+zLt5QYM(ery#R~hgnaO(WDbrW6w*k3q#ILN8fTTb@S(a?5-iQ$Bcb)5P~8MA%mCJI0N9Jh$<OG{zU+HC*T=T^i}#aHrPDZ>nphy!rh5jFI4)v5FV#v~#rPhFk+6}#B>j0sgx-4HerIjp-fq{FSnRlbgD3`<~1AnSJyB+hlhiR`2$F*@&BvEz>XH5#PDs=jxHBcsysh(gvPWn~OX>oEp8Lz@3w1khAhTW^|9e{P4Qn}a+xC<pK>qq+I<TCkKBNbdpAxGuQFak|TaIc8^Z-m|H5uO>r#%g5#J<Qdn~y@zgZy@zXR7m&%0XFjYYOx}WTFB<Rwo1Kmf$!0aae8rBE|DxGh<bVns9qIx)k)U#Ey7cJ*dr1@u>DO#_gy9opp8IF=RWJ=j-S#y<ZubtRQSg|h4t7?&S7L;8iCui_4M0yaD3JS5SNx9EvgaBGrq=>rZG!0Vbra7xpu=T4Z(PqAkL4#7elf0tL0NK!|I~!5rd?7pumOhVTKbf7vH<RdK0;aCa)(~38X%%I6z(~Cu_Op_gB+XlS?8hf%B}yKLeRT{(2ED~(s2BFI@h;hM*V6Gj!HjY6aFsSAuz&|tIVOaOHLp)$@<0N*9?)TvN^6rk}cBQd&P9e)!Wr+<@$-#i!(Qv0F;mR&nqhVaFh*CitOqyZb4)-g2tC3)|_s20tRE<<USP8Rd~#AdC{_MwvZOlm>EAN+<ChF9Rbft36DDgL4%Zmf{@eD-H%Rdt=W3@?G{7|LI13Ms1br7pAJ4?f`}fkl|IRUy*3x+%`T)DF@yvzYTu{+FOjpft^wQSUIsUr&T<cN^h@ud*H!0b4u8ql>J^QnSlLVIVjdt>NHv&Y6Tv2s8?b`_$QT1iO>?JpHONLjxz6<{6Vha0s@=9Eplq-9xq}EKZQS2BMVykyjr4Z#u47Y3>-TGR4A%p<LM`WqTOvM{Y_;!rI3Eu@9nnyP5zwk(7hxugt-*gEJqTXaNL}fRj41`A+fRAvb6jp1{Xmk|JrU;@42VcMybBe%jpqvomf=epV-w>TO+4M93euQY6wjHz=drd4Cqb!}jXuXoe&y)(VBDpF`;sHASpK$-z=gDbm1+=Tlp`&I%7wa>$*PX>hET)(jU&Rzcj1%}<r3qaf6TxH^L(;q+zt#^YQk`d8Yxv7LNvGdD>>baezV*=*`t{XcB>|d<BDQN7o79p*w^v5gK84Rdo(V84tA&hGMOIDAh?--GiJe!0Gp7fN!#J%(uVHGQF2%)sozgz*-2t4HPY17d7!YE;>i`BvnV(!p>LyM<kygUyL90JwW1W1tkaZzu)E~UM0hDb8c4*Bb00IECUljO*CT+TxK-=VQab_KkiGk}vrrm6OxX89XS`=Z)Ir)_tp+$Ue1m%u$2E}aUkCfMyL!Ku(pVbiVX9~t)wy#|l-RsCR$QhTxS=>N<$vPKeer*)n<I)eD{#X6Nq)O-Xdi~<Mvp27P)}^Yr3xTpG^rd`=;7B|P+=ya!#x0VaV1jh=1-@@U{ar4X_ouHr5c5p2aB(I+iRDCJyG^o9ysN2$ok*>Y;c*h=)Yy9ZnUY)<?8k^E&0|;E{v`AC~>EF=D7qVK$tW4bf2}BjEIP{NnzLw18LjjHw|Wyi|qk6OS^(Uq!_pq0`4-W_k7b2MFgQ*s|3Rhl&TsJo#t#t`Jn&n%l2h1oH3W2o26>avxmX&%HIq;&x^PFGv5)7ZlHW$!;=xv;iHFcY$Q$t6NL!HM|-4Eb#K7N5|ZD@*69Bhuus*o_eSW<afzG?;v_ac46w2|fB`q1ja+5buC-m)bb2&ll?mTpxx-~ZPM>EN70Hty;os;CrgWTt7w@r~1Z&XEiBjCXw4Twl_lRp){-SdSl$}uByXt)uYvYFF@@HrMe~FbU!Ud9g#dh+{JkX`DK*&AM9;f&`lGFT!1ix5Wi%#3J0pt8Z?WF8yY-KvfcS4i!Q0}=g@eEQK9u=-ML_F#{=fS`ssDDvEt6+_+IiaY0AT<f5h6;T8fnr;cJsalA#p?LFM}F52tWnyj%xZmNc2?(exB%-_YvG@`g8!l@I}hB|1um>iYd33V_gAOURU<)FEAy@Z^u`u)FDsTFdX>t5D0KKcWQSd6GBh6+fF}x_=lhlrBSZJF?xg>#9KyovNYTppHduUNM)n=sS4C5AVC}jofacUK%M#`UT4jYH0286v9ZHY|aBY^Y?W@Hvnify9*4L8~XJ_2B2w^Y;E2d$#0c4APwlrd#tW>5{1ICsPgFIR?;zT^krkzM-yGaYRPW9=$a!ET7ZjWczQjf$B9EYX=P*9YD>iJ(t>+E@sALCziZb~ijG}No*szp?+)qTR*2_iRW3_Dpl$9w$flfn~ByOT^$-;S;f6qj_F^wx!z7HuRsa?bNzMh;1yhrd~G3oJxm>+hMwg}sx_d-m`8CdJfo?>9#lyuN!rjw)q*n#PMeVZRV`A%G=%SrT0<z?D3*3%Wt4ZF98)v?DFm6+U^#=rp;Tol4D_dOPa^KTaFTbmhB?9crbT?8hicC*8>B=RyjL;kt|{Ou_|dK~?4%kR%vIm2hec7_rr57rUI6Q#F<A99x}Dj0Vg~2g#dVH$MljA9kPHaDyQyuPqA-VtyI-aneVar(r2?^dW>}jQv`oeqiwKytq(dkvI9iKAW|*AdtvLCJ1DLNlqxsxa=dqVG_U`&Xj!+h7$g=f&5Lt-G?>ZEWqut4sr4xn-Y>vq{Xjj$f6uup1iO_?ALNs&?^ci4Vg&P7{#)yVEFzROi}d<1%6`<18cWaINiN<bLG7NksRVjmBS&J$;|=og1d(+nS1ytP<2JW^CC*}2ik%GP`=+oMe~>4@gyI@(STS0K-atEKXsWy(;d)<TGTqOBQzJh(gAb4xsEs2u=&@>a1zLh8g|1%b!PA|P{6K>O2TXFQ!HHgm>AL^`JwobDtfpwshrhP#J82bY!^ZVp!9;T!P2vncSxMQ^8=LgrlhCFP)Glxgz?Nr36<(@IkDj5TcFY-rPQE89q=+4w~Tq{l?3R27<$$ZexVzSDFhIy^FsVh^Q>j$aN_Fbjr~>=my+0v0&4ma9_QY)>wo&T-i;?1oM5%|p0FvPes3qj?JG)>W+}F{DCH3Ph4Ck`KI=)l8t}2<R>SHuSz-wOL|zK9XatI66e9T!O6>S@&tnJ9CIBUenW6EAWCK6vtIVE&S5ka{rT!E6bOaj0wKlRg7ng!h;VsbIH6h&R^&SP`<SOskGj71ojs8M;OfIfG#mrPfc@ha$_OvQ|GHZe_%c&WbYJSk?(EUvef;d6i)+@hDPpA(+wIXF2OFsSY!;0ZyP9U$H4+eCg{6FpkSyWeF;m~od@&@__?OB-x4-p<z_<jk!%LehhFvYsjd`Oj|p1zZj4JSir=2XD0vFhJ_QDzApEL6$2g~>~SHB6Qr#^APrV}9lKuv75S_}v9y7(X?55&INIWEceaB7b2q?@26M-#jje4y*!1L|YY}CnY(s!QJnq*7mu+!}cI8N!X|9GQy3fB3Sw?HUU+S4H(*jO`FN3NSMDm>pyW}@~P5L`l1iqfIXTn!XVSE=JNAKsU9QJMsr*Wa`e=p=YZ%-$T^SiHOP1?z7O9qs^T6~&)uj3@I@a}?-}*^@E7PQ4&S_Wzzwp!>~@HR^Wb!wFUY#VQbOX8ECWrdTUF_bPFSSiK)b*sW&em3hD&*<-GA+N=uXTet>7lOB*F)iOqJy_PuQR~l8MMgYvrjl-e`wtErghU#x>tr8|X$!xC8}@mRYZQ9FFJSE?q#o)~8~H`q-DH{)PJ#NBvxeW&q1eDlpzMz&PIAB%4(1hM5w*$RZXu77Vvl*(Jb?daMO@p<Yz|2%YA6Md)O|x>oijMOf(Mw!U7J2-0RPSCDe^dpkXB{V<9S&7Lw2N?g?2x#m~M3dp2ASN>zRv#xf#*>lhfo<uI?%{>GwL<_B;Ekrj#<XuUtuKJDN3ixl%d;XPRZ|U!L1f;%chDxy}B^o&|6?=3Anx;)4z8A#}%o+x7s(Bw+-j~lDac-1q4nB>Iut;yuGbmhKX!@9b1|bM{9Bz(2&`n~557(FE7SHiW#m<h2;TXVX0iSqig{9*4UZJpH*aY6f??v?KkEe3oG;hy#Dr|e@5Jag;-<euXbmP2V>e};lQ-L#dcp9KJAcGPJ=Dq~LM)o4*T7q&IK_T*s&LvB8|Nh912)bnKfY?T2?al#6C!-=HSbRRx$2R+)7~7doS!hWP>V>Q5zJ+enKN~_AT;PU7$ers=|0+4i8MC%5f5}h$a4N)GIr(|*jRO)4yNa9<M+zB#nxtdZQGWghc^c(<M!*$Anj*k-K;|rGcmGd%g9{7fti=68G-fAGGCJ-Pg15V$_706>1MXuxj)vZ`mB~)ng-*ZT9wjc_6TT}L>ZWcgdfg70W<F?y(vU>YW5%bAx10pL`RmN}bVT9bN)BMWox$&9f|3anXD50ze{FD2!Tlr@f9lVyqHy28omXwp;lAK;#I>M#+U5vf{pa>rys)8r1pURzcpMo(T%M;Je7bvQpW>Vw>olY&FEq14YA74{34YIoTTN+ZY$Z@XT5i!=IH5GEZ-7VxCK|7I464FdCeLiTd$_|G)UlAprp-aS^|=Hn^<aQ~OU#{l!U@G=17wbH3gNUM?&$<XHpW8GsgD(ID=}Ic6%`e7+lun$VS(v!iyTY!u?_E-HbgueR&)XPod+iXM$Wj03T2eWxIsN(rTrRq;mumS6M10x86~+M@yDCCVgYcR4dKH2`iUaUHe($k_qSdttK&3NlmkOamx0nVdy7qi6H;qbLsCgePV+kcTA_`p*?~8s>rG6NL6x4WDoGRV@-g}-o*)oFGaBKNK90(&P*#Wi`uXt;gubnr#m-vPkmDq5p|>{^Ijs-?(5r0DMm(a%#k@2d5WW<x4Egin3UMO@Fy5w;ARON+Sf>Z$?|wa6;dg=AuxCpj0L|ApWHCn2Lh<eXDP2%N=c-R=CI?I@vo;n1sz8${WfjI`-78_Y?o%h|<x6nI*((Bde6r#tRqi)l;77xTlFRvXQN%=2EB)~x(?`T{pBFjNX#0HX;_n?nj^W#RXgdm=tCM{!QmV*qaBsv38P$<W6T_;XVc~L<j9h3I$oDw!V#$_+pdujF95P@Bm2roUiVr6VatGm=ks`QZ`|@scsi&A|(C0g2)GpTyQ<dwSLM8Q$!cn18=4)e>*4r54<wONK8HKipJMGIWN1$>X%eE*gSc(>c_ZyP)HA_@R;0hg&X$PUb5(nWa3D?8~=Kc-J8lnCOX4Y1W$r*CL&egNpZb#?bJNpc*|8Z94YWE8q!Mih_1Pr$u9g<l$X-NGfZij{e$BiZQvFf;P^r*RQtjRZA5A+1NfX*}2$g$0Nd4P!jA?u*#uMahCVEHV|fP*-{qD@MXnUnPRp3<agXY3J?2B*YdK4m}%dK80Zutfs(%A0LR-2ua4S_VVDo7o}LwMu(;^~jGWPy{JUrgok>+Z0G1m#z0scepVH%|%5|WQ2Cb8Uf9<Zye3t<!{vC^73;^zYGc4NgKZV)bhiR-FsM{HflxL&hj-(h#$$}6ET`ihh9()5<nWDu-<P1(h)WM0lxg2XbyKtf^xy{3B!rhUw`nBo#+5MfB*qTaTeG!wYF{|ch9;!HBp6uU<~<1)iMU9x%6XM-nshWJ-6oD1ufA-ywOSGj+%Gkibj6`EW{qxKgQ#`^6rK}#PUO%gNDgeFDcl%`jn;Qf08NIWj#I34@SUyZ3aw`uv_3HBym$V)YiZ<N5e6mWDgcS&U=kGh2Jxbem8lp#3K4lJJg)O;)x-ii815J2J^G-SYjwqAa<H!1{EBYJvQ^{Q3V5wVh1!;$BFzbXFQi|T7>JrW!eWbeim8^DJg5jeND49;1!78LU#7DgS_FIBd_Rl*ehzQaqE`;sbCQ'
HB= '02mH!ksYo03CG~A>E%z>mqqW$e9y`L|54B}L$T!Qmj8e=s@7&;vB#tycyN|2RGEt2kA1E&wwvurKZr~v-bjpJHjOcyZ7pre=Vij~lJ`IcYO0;TwPO?xsB)quN@BI#xZDq=W*>R*zZ{=nNG~Lo!?{6+TZ?dY6p1*h!jOZXaR97JT02G3Ci(`u0WcNR;+rDS^;wPlvnQxtE##mb!GymVJ*b@*zIp26=&<!%O^k4ifK`|vMkBm`mbm722HzAVx@ybtUA#UGu%G{18*LL<3HraoS%Tc;HPsoJ-7xUCSOip|NN0{-N_s21;%0DR-k2BkR-kSO!MPZ_q<mhKR#KZ!e1yo_c?IWk!i5H=w<bQr6l2)?;h3W2J_Y4)Rxo1Miz4YnPp^5}Qo<iIV5>IRZXfOCRm?|8S8Hg1<mwyq8p4KFF2CQ-ab=kpLYasy^{OS3?+AGpfUuEUDsHVEJEGhZ-a~J&($c}ONq_OePITZ=qL>!??#OQr@4S=r0$nx5Y#}1b48#)<lP14KWQfocj*KN%(=p7=eh>$Fs3e`N^j7B+!Jg!7JVWp(&NN$0FhJtj&9P)-heBSv>^*Ew9d~!?O#dhtRflYWTE7lwUq4{?T#Qb_9vY!TU4=S`+nUhfxq>|&<%E+jVFoE2N&J|7+?~ciTR~bp`%O;ZdOxXCf*4&2Pc~Mr_VeY%ko^nPQVTQv4XqX0>lGiTad4IT{LtAU!>SbMcFg`^M)*N`hY-nbTG5lB!|ZkhEfO6id|Q+Oif%h%zWtSf7)+mk$vZS>VS&){v|GX>v>O|cQs}2%dGKdF8$X@K&WNz}x3v4-KRxXnsnKQ<HO+{G;p|42+lvEFwRBu)fQ*tj)`T3I|ACPVrb8!&29_HT*rG0$Z$Pw&8oM}<tR_&+iSnTa@Pn%APPFwDqV$96KX-Sk-?G6yVdybK(4-bD>v?m|b)qy}4_=o-WwK|%qk#L^e(hF49(uv6!=^8}gf3d|4VJ=^Xz>|_`@rw5DB!mHD>xrYPO49LM$q(5!%oQauU3MIv-iC1+9g?G?+&%4dL8<it~pOYBGtm(-N0wAP&^}<=k>)G4gs162I|dEsP}u^B5)E6oG>gF9@8<^iJ)<?FQd()K9{#phj1Aj<D6T5(P#o)4jjkAIf|n*R2eY%7jD?k+S2Ex^WYFmGeGsMFWxU4YkZ3c#BRq0pQ{1SAvF}(>f2u;lkN995?FpatMlp8tSRdg7^3@Q8Umi7S2Ioq0>i6=<s94>hffxGR1!|?P+R29&tcnNeFY>2Q<p9)&VizS!%6l*qW?z2XF+n;`-M^(NRZ2w23CD^IE?kT$4j`vD3au3!S1V4-AtL35j8+Kly$aF_&y_Si%{H!_Rj6Bimc#(AtY{HRfrZo-mrLwVd7MUN33xRU)W#N)_it%ND2qV`czR>%rppFdy9bRUt@GisQ^bkJl?)$f_jcEz1s{^sD4GFPi4eGt@m)0f}fmWtMU-*pX6N2KSVGx6aG1Jl+1(2AxYnQ+byh-%g=hi9t`6j&bf<?F%S^K<jY6x>v<PKY+@T{NK)Rx0)b|<c7D=P2tSE~H~ib#`j~&Oy>(^*W$M9>SPtXMWo;N`=Lbb4MOQr5Ru>*tB;)O0u)$ltYuBCMWq>l1PrrT4fRx{<^B<jm$U}Ln{aZwDX2mne16QYpD7c{W*JQdS@4TcokB=j4naO`Lek=M{L{F-QA#L(i$U8O=g(8)~T22@SHYph#J5(>x#P^Xrb{HOAINSlfLoKp0h2)M0X)PuRu{q6(*#g~`qq=yrAorq(AFSLsu79o;irYUyM7-nA9%*Fyv3+Lg9Fj2hCYvy%9x#Kr>_gIu6u~p}&hTXYREcN_OkM9JdEvH`vj>#?obpH?l;CA&@c8`n@_?%IYfUl*bt#VW{JtPHb)1+pbY)Sv=Obun=Dz$@6)L!W_auGs2^epZI}pYoyjHrl-P-#3fW!W35mVp%A6G`I4zY$WUW496kvb!zA)~~BLZ=60v_dqpx9y%FIK%s!AU(NB!RDcqoL`Y&2;|j|ZZIAZ+%uzkcfaOYpi@j&HrqRg=o`6L20H<o>1w^mzGZ1w_d5ZGH=#Juv2p9NHpa|x_@6fsB+4Lm&^LJYL9|aQ`38HFs)gTEMdFN{eUP7A<L<6j3YSS`$^%>136jpnjtXw^Eb_f=HEZ85tv@i$jmV}1|C2DCt?e5~KbRsX!OL#9IlO@R6yfl316<c8+ZabJ<SkkESzt$e-%5l}FFXg}5xH`(iU4B!|3muOL;aMrvDgPxd07M_Qg6;nSt)-}m!gi;?Fgs@h;9>(ig;}jE288i+#Y3Qk-G`HXY>2RqDk^!bW}1<-n27+o9YkUFqE@hWT$sEGBWB#7;I~f_@96>io=Is*Wxi3dj=yDF2stMpCj&i%-V!=qHxf$G;nHvmJT5culN${gL{dbblR)ni^MIM!=lM)vV0~W#bFLNJIGc*!s;lZ|M_XXk1a)AYxC5pK!m2r2e18M2~d_^7m%fXfl2=ywQadR!T6PeH+_oPfdL6@ra=<EDcnU29?~jiNP4Z+o2|7Q$%IHGh-YJ~0k<tCU{7=Jx<nV;;`X;?`1vDFXanQ~p72cTo@9ReX#g|q17;`Jopj_I(TKcGg43u|jWZzFN3#PCk8vmn|MtP6XvF}RNoWnkg>PW(>UrpvJT@0Cs=w>Hath%mOfhf2FTJB2AFMm^bnl8|b-RHMJ^aQ32Aw9^0`^IO?lgm+q}o%fCrzf+;>XU-Pfkx7gtR(U_G`9hKQtJPO3-m<(C;8!FW|&52aocDZ9`u{ULi9}ifO}2C@f@$S~%8HuT*RO3b#*f+nRX7t-3>>G6>x@N$O5GsIx4a&RC@(NqeJo#J<|n8Qv|;=;oS=0ehiSaKRCY&N*U9U7}VaqvJN~O9&8R;fdyd^~(`v_A!B-3y@yPwCZRVCJe^%O2Q;N>oaxb=}}$=t_9k27410FHe}nREsN(q+8KX3*Yi9opu+sLIiz`$e6p@Z`%73zK@s+e*Y8qA)V4D7?pF}lz-Nqum#0~2|L^j;5_kiL`nL<Tf&2bydJBlmyUJe8z^*R|5*G@TA7mBt1}+!a`5DKRyrOoZLa_Q}-7@~&QY|?e$=1zC=y)DYNy;`|QYd{^S!|dlcqf4=k@ihZ;0a)__=NHF>qmFYZy@7<(7|Ld9^Qra^Kyt9``ja!;+xd3HUG828d%bsJ>OGGVZ}BZ6SKDKCOmv*#BX>jJz*3e5FK)8D-!v<SFE%q+ZW)sdikQ)V^2)WZ&&Sb5wY?>u7f6(XI~kv8<(}61~B=&vAPZQ%kqAgA(H&TTeTp7sR=~mRyl#6WXHF33kZF#=6Mp4D}!pwpQVM$<bZojf>on1gql2apG@FJ9HLmv0E7K!82(N|ZIX7f%r$rIY58t2_$*rl?huMv^N}-Eh?{rcx+n+aGXlPHA!mT))T#9Vllgo6HOHbWeI#FT9!rs}v-rXysQAWR|2Tsu00'
NH,HS=1024, "114bbba747c232fc394bea23ae05aca9e1d78f749f6ffd3c08f984886adc7500"
ML,NSW,ADV_LEN=4765,2048,264
BWC,TGTC,BPR,EXG,GW,CT=545222292519,64,48128066548198137983084182,26094,23758091843277485, "77.542461172441"
CS18,TAU,OVHI=40000, "67.736238212045", "67.700293052094"
PS,WS,OS,AS= "a9f315442263252650b47736c95dfa41761dfd9331f0708727865c3535910350", "bf9eb49bab5a3fcccc9a5ec63e2b5d77a722277052886ec63549317df6750292", "2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97", "2dac3f0a8390edc7e3b89f19c27063b8a30d3ad33178471cc23715b64adb0307"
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
def t0():
 dc=lzma.decompress(base64.b85decode(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:-ADV_LEN];adv=dc[-ADV_LEN:]
 assert len(rb)==NSW*4 and len(adv)==ADV_LEN
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"]
 pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:
   k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",", ":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+3*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
 wm=sum(w600)/(600.0*NSW)
 sd=math.sqrt(sum((v/600.0-wm)**2 for v in w600)/(NSW-1))
 lo_m,mu=fixed_one_lcb(w600,1600)
 _,mu256=fixed_one_lcb(w600,25600)
 _,mu65k=fixed_one_lcb(w600,6553600)
 hrb=lzma.decompress(base64.b85decode(HB),format=lzma.FORMAT_RAW,filters=F)
 wh=list(struct.unpack(f"<{NH}I",hrb))
 ho=int(hl.sha256(hrb).hexdigest()==HS and len(wh)==NH)
 hm=sum(wh)/(600.0*NH)
 hsd=math.sqrt(sum((v/600.0-hm)**2 for v in wh)/(NH-1))
 wz=(hm-wm)/math.sqrt(sd*sd/NSW+hsd*hsd/NH)
 _,muh=fixed_one_lcb(wh,1600)
 _,mub=fixed_one_lcb(w600+wh,1600)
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
 ao=int(hl.sha256(o18b).hexdigest()==OS and hl.sha256(adv).hexdigest()==AS and p144_ok and len(seen)==144 and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 ln2=D(2).ln();pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(100)*(D(-70)*ln2).exp();lm=-D("0.61").ln()
 prs=CS18*(CS18-1)//2
 ov_ex=D(prs)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC)); assert D(g)*pw>=lm
  return g,((D(g*bw+EXG+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t256=sc(mu256);_,t65k=sc(mu65k)
 ok=int(po and bw==BWC and wo and ho and ao and ook and g1==GW and str(t1)==CT and lo_m==3081279440187 and mub>mu and abs(wz)<2.5)
 assert ok==1,(po,bw,BWC,wo,ho,ao,ook,g1,GW,str(t1),CT,lo_m,mub,mu,wz)
 return { "n_sw":NSW, "n_holdout":NH, "w_hat_x1e6":int(round(wm*10**6)), "h_hat_x1e6":int(round(hm*10**6)), "welch_z_x1e3":int(round(wz*10**3)), "lcb_m16_x1e6":int(mu*10**6), "h_lcb_m16_x1e6":int(muh*10**6), "comb_3072_lcb_x1e6":int(mub*10**6), "time_m256_x1e9":int(t256*10**9), "time_m65k_x1e9":int(t65k*10**9), "ledger_ok":int(po and bw==BWC and g1==GW and str(t1)==CT), "s17_ov_ok":int(p144_ok and ook), "w600_shas_ok":int(wo and ho), "adv_sha_ok":ao, "lcb_m_exact":lo_m, "all_ok":ok, }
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
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8], "little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I= lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 h_iv=c39(IV,blk); assert h_iv!=list(IV)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m), "add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m), "uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)), "sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8), "select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
if __name__== "__main__":
 req=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1, "trials":[{"trial":int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",", ":"),sort_keys=True))
