"""H940 E3c (72p = 36 twins, exact E2c basis, 2048/2048 panel) (s0y_v86 + D13 13-ctr ripple + cw2 CSE hoist + _KC1 4b-tree loop + outlined _G256): 89-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=13200, reused from H939 376af958 by bit-exact equivalence), TAU=-67.703902 b, ov, G_WIN, time_log2, 240B advice + 32-target S17* checks, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="Ad8s)>!wzEYWI)H:icBI(F~O8#@$OV&)_~(G1KhixApcX/2Vf{kl+H^vPp5W#76q`<KH@aj%DU6uXTThkW/wSm5O^q.&dF^A$A@FJ>z8qWfn#aiTnwPvMlH4-:*3-_Y/$k8T!Ae6].tMbY4|/]o+r7hC'^]s$H&s7a0OYRW~im(dg|tjQY(no`-W8}X_U5mAPnwd#0O7IWk#9qP6tb8E+oL>]ErUBhouaPwCC1h_0$;[Z,!fRwE0xC-ak{k&uMyvNzYJ+Ey`|r0ei(9-!rEb+u=+>3hjHMnpVhD-g(=UR2;w{sB3g,:bnG<W_)C:?BtFQkRZ}1Y%~]FfE2vObW2]m3lUq~$@3G9SP=,~>*vu<nU3:[EpTH|3rQQeI;(cG%;!I:^j},dUVM'X:BS3;mRQbNO^.tSZz3vWFl0aas:SFDe`M}i{(#v9Z2oWXK,o9|sT)I0(0|CrMx7kD5yty{ijF+-KnKD^:o2z9.MFw:*jp.3:'+/LY[$Fl}ct9{WXR+ybjd@9vy@'S!Y=XyqiC/dq3bGM3bC;=Hmh32ciw37?UQ,mR6iv%'fO7_LHI%3T@>M.yFtnPPy.ZC*#,7DfA8h>.YDJZ|ui8_[*]=?AnqB7Q-b|_$m&YT:z_cYZ>%Bieq<(~kT1*vPa]5Hun4w@@G?Bqd|}:Gfn5ize3>:>jj*8;[r8c,g%))[&JtcN'-?!sI6t6j-vi{5f[f*8+<kFhj};d}QOOQt{'c.~A3ITEVgmEe)oH'uRj$4X'x+tXD(07@AdIc|Pj*/C-*vo!W&!1/f6p8'^Afu9Klw]E9TeYGjm8]_-J6~#~r(I>8TqU.m<Q4JY]p.^GV4.n;O9-rcW><BRJrvz:H{;_RF}'6e<^u&&0>+6m1$>OE3`b78RvEJcRRX1E.+0H^&f}pPf7GWWB@rU>@U(T`3T]Sxv2t*IKF=D!R<h{@7.c=OS{?w7KHkD]6Wry4!qar:fw9w8[:mwf^cmn?>UrDWw@-wS|5wSm-lG9K|fCWd4gqzATh$(7lq!a/G]]9/J98xKR-Wh>LKbrK!fbC'KkR=;AlYy:r:J,')w;s)a0D|o=g/}97cmf@]DeHNFnm;[oqX~r%c`&ggsyzd<V}5SYB<B52A5ldNMOwI7+!*YTBBJ(KgGmkL`r9'WN;8?a|A~?SiAizA)`HOfi9v2mUY3P(BkH0,Lc@SBJA*ry&gvT9y:1>|]*W-_o^>'Z'ER:vehP.S$,<+GtF-B&#%g:wA;Z;O_pbL<15wZC$-v'<qU#wN+[3l~)^jW]V,P(5w=sQ(U7`Ti4EGKeEOE{6Ry<;[4r>,%3%V3:Cz5JS[Y!{.@1Vi@WIrs$,arycLzGr{nk(Wb-SP>oPhQQ*~BW29f@5mss}1:d!i]ibO*R]yRhmpvW7*C(F$)G>n'dS?~T>*8/'J2uAP{xv,C7%kLco]R6<E}-W%8rDx8H-eM1r/*cXr&eTc*=z5RoGjyuJB,o2~P|uP<_Iz?>,PraRT=*(3I9}mR~b*T+(,JTyDN~RMBud!Wzcw>h*w}ETjvgg;We'+BCFCTFQutNnN|b,DSs</X+!iR=)b]XjIQ;'yA9cjIk6B_Q{Go%e,yE-UU!#|ppp:~~e'H~{>=$'YRc~CD.pX<e=!rV2R$Xu.sK*UN5QVSt191*<BWB8}_VT@5lfQ&EuCkAk3~1be:WMPRT1R-`>*n?jD%f(|C??]1xnc1h_rN$`|V2Eoyv*{Y'i%&jco#lfN?7@mD5C,W#hzxG#k)*SbYJ6L-<8o0yO[P]M-Cg}C}YM#*sf*4{Z5Ocpr:~s&ajK1/'{_FNnT0l%u%xM+H'=bu@]}d;<gwmllv?nAX~AM3jADHOK5Tlnv>_HkO/lP3y;yL:e^!X.{3s&33-}#/XsILvZ@'DBL?94iY3D^s^mW&|b/Ag(G!L8Z`2-vX(q[`[l_.p5e<a7R1h.&?Ka(h#g~My~,s@0o+XLm1[lhPKFS`(>9xc~]`+UI5$/jgK~?%n{,p,M;e.-vN!`Y9OO'IgA{;``SiUir%+1a$ow6X,,J*n5u=sev?I!}HU[,EsrxiZVA8*KoTSDQ0VG%Y.zDCh`S%,B=PXbYn,@rlz@^((n`hoWHq]NRhRQ[=>M(t=;GZ>+<L0cM[afH{hIo$zM[IP8RSkniGK}|SFvh[gx{Xf%NTv~e8=i>)|9!q*o<:u@.6^)%rh?o#LY^^Z]GStU']w7aU}uEqNDw/JA2!Q)bH711|nU!J?[dY;Euvub8-+pMC|T~aoto;1?);y{e23Y/#E)d.Z1[[^/7IUlrPQ:4MP~e}a|9%~Fw?>&g(ilA0+=LhJfowE)RNZGIi[PNsi}Y-Eos)&4v}dV?W:+i*c#P:x9d'X^k<dhg+'~6[1$w9h{Hh?i=2apfo2Hh`~n`S%NgE$-ZB+yCSxr6m<+3&JsBn3Un4oodk%ZP%,^fNTMg-Eld-G}DAwzqxz9w{dnh$3Pg5?O#n4/&wtM,Q{*g?ad3^}h7CnITWbRz'N&jDXv>A{oh{B9x4IlZ&z!_TLN8;eDL%<(<JG+aGcVw'jIKS{i.]cicjH-}'C#YIOF.-HO^!PcZ7_C$G@d>#c=[_Ds}^&#GB1%oEk{~.h2@%:fQ*N}[cjisHm>2m]]Dthb#CZva$}8c*0nW9F^*6L.,b3r3yX*HA_8W:p4:HeAH3Q+$j`yD80;[OcXM85owN_Rw'v)kbKa9y;!G/^aG`qYBXV%^kBAS8[Z0UhJ*F~@yuG-0NM~x/6;V.6?_8)ZGLOM)Plt-%PzcJUH>8&oQ@ko{{uK#3'NE}&|h/6rHx[j(>$9b@]Q9,{$=+w|9wB_PM)?P`=l;1IW<[$HV0?CdKa2/!l:_6=Z',_5]7u:3Kw%Na2.oQMcV)s*QMT~r+=^u@59OjGX4^s&.1,;avi;Sd^}YoCoF]O7<,Zx>Z)`SW$gB`,~O.|C>:+?z]LD=7-uj1N$>,)a9ude1pR9a^WE`,QI|Zt*T6/DaI3$j,@)`3uQDG%TN0)#?Ls]KU}#&XVc>d[^NeoO]JW^LfhwOoKYUUwvLTQD>,($vg'}EXrXS@CRTc]Ae|M{%#53[,f,4%]O/%/33b4^;#;2N_Y_%ra#<)ly.vhc)O5y3:BbobdjDS[p_jhqg>J2l`Px*T6{eXZJD?my7ySn'RN{X|~V?-7g;&]j,3784d:<B|@RgPBP>W)Gk_c6-BREH+njF)M+tQ7'4#jDjHhcLx|FtjpZ<8r6+w++3%<wG[,IJ#]xDiAm4ZcsvoL*8Lm]I][0K9o5Qjl);)r^5={'_l7o%YdT(QM6F*3GN]R:plQz@LwI{ih&=N)9HjK@Gyvz^D7=NiEGH%MZx%BlFadb-b}jVCB0Ad;d}`8>m~1L9Qib&S[vsOFvrs(#QSsFb+bk&pb(LXom@<ml=&@fVa(S|o-=KkR?{^Xkf483k@i(rZ<[Q|xd>58}5`[?o*j-VRU->Gs`Rq,esGr~M`]osx17{]?JX}g)Bmn`GX!|$2|[KbkD<CnJBUdL8<_h!5jBB>=Yt~'bXwL/b*.CdAHpF%fZ;5fY]*Hn!HG@AlZPYrsUB`OPE{ZkLD}8dfL|i$ue;U<JFZI`$Jj5}TEr`(N49n,ayb|jb%+i}O`_Y=ve|H4),oyMDi%i4y=v4FB)QZMU#N7fyG_If#(;E!8a)D$XF-JY-?O$#j,(ih2}<~?UeyI>uOUeL@gKsX+^!{N41`w$MG,'H$tLgxP!~*Mq56=]Eha7oHYXTUJs<X,_^8]}3x(zA}^*+<0sW`B5ZQDRbve2;~)Dj)1c.s='sa~r8ABvwzDoEJp+W&3-(>Xfdi/MrWaCqR#'#i~F<JUaGf&Sy,#$@aQn]#o^,Z_QhDX6tl-W=;Ne<(DH6yB;Li]kGEAGSKbu<&qQ`QLn(io;N<xZ'v%?KNeXy`t<>Y),Xa}n&6yDjS<^}|1uqd5s)s#M:$%yQzhdI+vODR^j_!hMREg-Zmv1$)$r1r-W#SO_(H:I2CHjCXvaUu2K{.(2N>*!(K]Fc+_AyFQAznLm$-p:.5dY$<3ta46UOw9Z.2DX`Cj9jR6IQ<m?Upci=q9ncb}oi&$mxW5_VcRAWQs/SK^lQ%1]dVNPGh#53dLJML^9X+>;}21xbe!#U;1u'+^LU7{FkRm:#gi/L:{];Adih[m9eG#MO*Ih:ce2Z6xptX{Q8xr7Pz0fP?0gZ&V(`>8L`Ayy}B+`~[B}XepC:Fk#$MB'Vz#FN->E?*J#[9)BEY+Y(fLbdkub~tlB'PQq0!=Z`h|l4dq_0b1LF#1qtJ]ld*.&W4kfhK^A*Y5fnp'+bi(p;[4H8{&{XVb'e;T0l;3E]VuzRH^G]Y&F@TP`[61iiEc/<tn[~.=LR=nkYhemP*RDaos!wyi2.i?@/.v~xn|X|7NDGfQTKjP7802<k!-:y&qIcY8,j)Pvx&iEMQKeZK51*6TWDBG+pe?##fc=i2(j]1^UU]{(/51L4Z06r*1bME?2Q61?F@qS_Xiz-MeYAJE%<6RX'Fc/X!B[--f/Pw^Py>:,d(bffTf[zbHNqQv0$MR5m,g~or%gicT@>vM_p,-'i}0-kx)r5UlF.(4yT5c[0}DrCkRZ,EM7[@uCxx]&cnrIN{8el/^qS14x8VOzP{`9c3jlpr}BG`0r:.wwY+E9fOlN9}_3sdh)fk.x*Pz$X^zCle<^CjTzjA<2nBK}VwkpI7QH!=xqOVteDY-P9/o+f9e*VlN~6~h4?9q'~^Qem*|6aK{W8PFh(d7(k@11%k%ho]l#1yoD~5dO`s=3:`*Ld9VClycou+U`)Z7!`Q7fK)s2]}mlS$Ap(Sk:`cmM)PW?OSq>!2)#FW1R0#FC-rjm66/^}z|S@^ysE6J##P^Cpk'Q_m(wcWSb|j]!&K)]z9QqwXTz8qagUFvPmukXLp'_6h!Z-.){9WwuCY,D~<7I#j!(nF`lcmiPe^#!LXRkDyix`>^A*Ho):)mKG,Wmkr@]{:jd:0gNGH0{(Av=T`3';|RdrBe@GZWnM7.6Tb58+us/I>J$Ki9nln0T;%s;jMm=$xlb9K-&Ln&9rpV+-2:JfwzS_O9GtvVRd7kUa3B$0E@J@U/RmVYu/Z:N0ac0?;t&0_|}9oQ_!`<iK:+J5R@>4,o?VTysLmNBA0{Iwp8KVStSlF8#3?[eY^Z.EBo.BfcUjj'euVzxK:R.}|3R3WI-#i+L=CnPH>ocE|IZsay7!ul/agOW&hb~E0;>Z@rHo$[8J48zz%%^Kp`vik1<=ez$K{K>4!MR;Th48QoS~Ky$6w=3+,qy~-mEcQ[4,R3I#!~J?(<vzjFHiDbSN1L{C<dB>;lB7j1x<1=CWs,D*/~wXjbb$sZ__mWLKH8o@[U2N|c-|)%beZGDwhXcGzV:!h.&qEDMR8gCZ;)Z~pnLy[{[wsi779lDoB3LadgF6X_%3v5YKreP]?g&|i4EWo4S^|D_|4&Tv}6R~dHU+Nv0w=uMa3$dSq<1Pjpq_xv&b[#g4Gh4kab_%>z4:!#7K0~V=,:MONc-ukJ-}U:zK%*cy!^iZQ-p#IDLS4$oV>$:vQmU:8ia]2<={!=_CX)[}>S#(E<r%d~;ip&92#6[CQ|&*rzpJz*G$=ydv%kT5W/qM)W(2Hh;y*,xdC2}y``^+b/T`oU'0lp-]sC*OF0fSQY^*0e+sfbw]Lgi'xVpe,2e4m&P?!_&hV/mH5y@v2*nv`y*]E22|x__0,{*]*nUP7A&Xlbr<G,efnK`%&CH&.Eo(P#q8y8v^_9VF$P?zra6#FBSt`?im%/pg3VIy],C7b8)H.fo8A4`3kEGUCJ5DMHJT1_Ib;AU+OL8?(^^Z(a%-WoS/vhadD^do~6D+E#2)JcJnP%G:waQ{oF=>6bfEUnm$43:l4t0)p@QjM^rIju~32-dg3G3`*/=J~D>BI~#C6!x19zR$0r18GA+}t7`5C|59sP)Qk*M6vcK(S{*bLf#$;E|]>c+D=AQ12r#*#c|CM*=zGF5@/F=.!U[~A440RVG@aoZZ()rC$A9dd8faELI^W@!AM:Qe)n;K%p-%X{5@Z:bPf5`Irp6G_!qrMr2N{+IWYW`<m!L~ti'5'^D2EfiVoIm#SP0gBvTQw9X91J0rmKc8f%eq{k<Kg>q/44``_>_k>6Qk>@#c%XW&zU!SDZ*Okl.XrklRbiV>0Cezuq?y`_|McQqsHCv9X`N&zd.Rx;r>Y)Z{}L>DSxr7/Z+$BdDlUHr%G}0p1U40x^.e&S>EhodxtFK=)v!F;aVXTA+cC@H/-UP{s6mx`v~?xK:>Qwz5p3qr{Ac'kY[6&H:%su-~WWp3&-f;<_:*kip?-b+F$-Pi,RP?|muFigZB=>prjq]NqV-|(:i~{o|lHADrXO#l3];A'hks6C@tgG1:?IH;Xeu6uqN.^7XG'u(Q<ZJD7Qcn6.'q~sJJAl'9=.2f}:}A&t]@~BIGm9n@*hRy7*11x'gFh,J]O-=@VJaLB+,iOl5b$yV(A#Ux.GT14f{Lw3~LkqJ8'AAZ+;}tvAT2N!o+7-#_+ws::'J$7x*~AsH4]HgwCs|^}iBB`:!0~lN`IA)}DyYGg;sQ8&RUNAE!JwU!pN/MSW{8hCTfXNheb.ymvLBU[%bU!V)Wka]e84_hYoO>x=9|7&V5+>@,S7$WF(6~9~QRve{+@x:|8z1qFi@36IKT4yLG]DQV5/6+ey.l//9XCE1QXF`7z@^#DYg[5(dH1P,C!`+VD<tC'?#67=mo5DhAraB<'Oi#aR,eb}rUc;bljqin~nwZx/(Rcy4#n<,;E*Km&}=Z.$25o<P[0U}ya7B%5(.gN,AP#w6Yc~HrsiVju#hbgRLcO-_Dg9y[x[=>zhkwBG[|]=<1IV9SBT@dk2d,e?XYtu%YVh5%L8=-O$.7oDj=KQKFfOqBoX5VfR(BB-0!nu:>~Z2D@guXRoLuHnWzT@Y/nUVryT_a$YbB{fJ4F{N4:&_4(dRef9agj?Ba8bWH*(iDrj.xVrdOF7[WHYF.e1R}}a%M^2cQ6[V)4Mw?xN@rQYmRf@&7A:,i'yU!fAPFH,KjI*7PjS#z3W0[o2/k81Q[gt{{a/L8^>SF^rM=q//TRamvXaruvO=OV4oh9ueSZ1umI%pKSW8K1h(mDucqIK9U#QKnnykopZHK&Co9zl[oO']pKof]$A?mqE=Q!sS]Ky;QT!qqZg?ofRf^NP!hzr:NDq3qXIC(2A@s0&sQImhdTo|PexA&pg0TCOjxN(*a{x*di$=uOzg~JR)sem/_Z)G8!!55$Gr?ubAtTx+NnGJ[7%iXUG(gMvO9Hq-$k=+#F+.xdNziOEcHO[}9d~p-n[/*/s.$~O]:Vc9o6%rEo(e(a'(pphMLGmb{.94:~ZW^u`SOn>])B>6^e?)Jpu>(~YamWLmK>fbWY{2c}@ft3K(4'ZnF?tysc!w|f3%K7sm>-sWYz5zW|W&l3hZbd^,C.x02l=!uTWA[CiLnE[i6c(X_>G=C-29Pn~^2ssGx!kKWI;sR2:5A2fJ/*1%>qIR!H4.&*Jf:%0W;)btr}Mh-[KI>O2S`6ghToGhbm1pkEFmBSI^E>B`Q%ek`{IymhZ&yO,VE_YW'^L}(q28$pi/J[[;Z{N1Ow}yFc?}lNlUCB*>G2*|g9zG<Qdfv4uwtH!M]!p7@~!nAhR_b~2P|.7T!rroXY}nf<s<3T9]y:'D_SO9$Rt[|'UYu'R?/9V>RCDr%5z>sHpX|6/8(O<%b]`G,e/B^L6]#q`LFKa*6!JZh`<Yq9DNw'N^}7EKDolix?8NqV@>adeE<(=[iSB<7r5Jql9Mm<]!_26a[)}SI-%nn}{a#R,;!=o/Ox.0Q$qke_GyS`{Q>@w$ZGbN%Ft|TD(AiG6na*vNpzxi|?'SH,<8$1Mfn(IreY|>)R29[KHkL1ho#4hi5~;lgoF!?h}F~bX@ib0W&`RlVK9WW$RV@4@/0hFc,>Bz,[V]Vs(i$U;o{XNVLgYt]V%4z}7*f7`!HPP?V9<MeOU9u.XYkUk*~Dmnc5a?OKT/s^DA6$FVfn33N2+=0j{u0+<^`kcu_KTUB@TULH:w(2>G[>DNL-&H%EznjTO=xhh|(O/g/2^}YM-|RwK=OUSP>VGjy$/Cu:S^_!l5/&JR[L-x5lgyz'Iw@{=|&(8H9t'5GvuMF"
RL,CL,ML,NSW,WM,WNB=6576,6256,5127,2048,15814096,3
BWC,TGTC,BPR,GW,CT=5867125050485,256,233489716147583165325687552,4484366060019727,"78.572151739869"
CS18,PRS,OVE=59400,1764150300,"-68"
TAU,OVHI="67.703902","67.700293"
PS,WS,AS="242709fbbb5f0620493b45c633edba18dd1a400cd082430d0e47bfd59b024475","3a11a53d70979a0448a724b90bdd39d6c88516f3f6c9cfe16b41b8ba5b4f26a9","af3406d663ed0927211bfc78bb66cd67baac7324733279d85490380d8974c974"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
def d92(s):
 n=0
 for ch in s: o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def eb(xs,dl,B):
 n=len(xs);m=sum(xs)/D(n);v=sum((x-m)**2 for x in xs)/D(n-1);L=(D(2)/dl).ln()
 return m,v.sqrt(),m-(D(2)*v*L/D(n)).sqrt()-(D(7)*D(B)*L)/(D(3)*D(n-1))
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def ch(e,f,g): return ((e&f)^((~e&M32)&g))&M32
def maj(a,b,c): return ((a&b)^(a&c)^(b&c))&M32
def t0():
 raw=d92(DB);dc=lzma.decompress(raw[:CL],format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:];adv=raw[CL:]
 assert len(rb)==NSW*WNB and len(adv)==320
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=[WM+int.from_bytes(rb[i::NSW],"little") for i in range(NSW)]
 wraw=struct.pack(f"<{NSW}I",*w600)
 xs=[D(v)/D(600) for v in w600];wm,sd,l16=eb(xs,D("0.01")/16,CS18);_,_,l1w=eb(xs,D("0.005"),CS18)
 mu=l16.quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 core,da36=adv[:176],struct.unpack("<36I",adv[176:])
 w64=struct.unpack("<22Q",core)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 seen=set();p16_ok=1
 for da in da36:
  da2=(da+0x08000400)&M32;db=(da-0x00200000)&M32;db2=(da2-0x00200000)&M32
  if (da&0x001fffff)!=(db&0x001fffff) or (da2&0x001fffff)!=(db2&0x001fffff): p16_ok=0
  for d in (da,db,da2,db2):
   if d in seen: p16_ok=0
   seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
   ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(maj(al,ar16,ar15)-maj(al,al16,al15))&M32;dt=0x18+ds1+dch
   if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or ((0x80000040+dt)&M32)!=0 or ((dt+dmj)&M32)!=0x80000000: p16_ok=0
 s18_ok=int(p16_ok and len(seen)==144 and ((0x80000040+0x18+ds10+dch0)&M32)==0 and ((0x18+ds10+dch0+dmj0)&M32)==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a0=Fr(43908997970958825,1<<123);p5a0_d=D(p5a0.numerator)/D(p5a0.denominator)
 tok=int(str((-(p5a0_d.ln()/ln2)).quantize(D("1e-6"),rounding=RC))=="67.714634" and D(TAU)<=D("67.714634"))
 pt=(-D(TAU)*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_p16_ok":p16_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4): s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3): r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39): w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):
  t1=(h+S1(e)+((e&f)^((~e&M32)&g))+FK39[i]+w[i])&M32;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);blk2=list(blk);blk2[0]^=1;h2=c39(iv,blk2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
