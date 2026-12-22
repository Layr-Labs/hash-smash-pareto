from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext
import hashlib as hl,json,lzma,math,struct,sys
getcontext().prec=100
F=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}]
M,CL,WB0=0xFFFFFFFF,8409,104561
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CP={1:[0,1,0,0,0,1,3,0,0,1],8:[34,8,0,15,15,8,24,34,29,8],16:[74,16,0,31,0,16,0,74,61,16],32:[154,32,137,63,63,32,96,154,125,32],64:[314,64,0,0,127,64,192,0,253,64]}
DB="-zS47D*|}_Np,<nn#iuY9-e.=!j~&=2pu_~[<Et}G(zSW.)bUH4f%kPmZoFt{1BDM^[O<.|C.b$G(*H$`}m[gjC6lrK]EoCedwm@um,WzHFcT=,V?rSf}^A8*X,78.<G_d0Yy{ut]k3-hnqX^i`5`li&McC#uWT`W[p>%a#DoQ7d0)1_Is<Rj-ZlG%VM>1$bn&h82g(xC[V7$2E0Oza?:Hdog=,R7r_Rg%J(h?Q8-2+|1d.DB9M0HB<PbrWd!+9/y;546kk%yoxD>+/%@_EhkJrbVj7PM]`VfPE_X-E427p*PQHeL/_BKkR)]iWNvw2*:]o)J4{$^/ldrz!D+;9Cp:}Uz27<S`0dm--eZ(r0uM%]zL6M)<V*=0zr+6wA<:[FEXIg*#_(%mo4tqE$?CvD^Y8QX)-rn#3RLrUb^.cC;NeGrSo)CJ{:Ws7VK}#?fHvZ*}3HD!(/>*MW/!&i})Wkep{o|p#q#9]g<XykV~Vt7+>GOq0yH&a^V_l9!fZ;)y!QEhHQCl0l/`(+B`q4oM`L($bG~$SuA6usa7fc}$z6GE>&zD!oX8R>s4^mtCQ4kX|4Q5%V3$9W;>RKVz~CrrVKY;T(pc}~qFoQt2,JUTK4J.0$}s.<|y:DNx:AUL+s^Xf8]Yuzsfg2tNrq0efUzIeb}gD}I(s=l&|nAB-rd^dk3(C^oe*,n#53lF.CQ}Wf5UlW&Ro.l4fPF&cJM4Qa(96[S{zlxvZs4>KoKAYAm8t}8$&>7a*rJ,-N4B;{%U?5t-X++_t?Dmo6PUL.qJ~jZjWLwpHAtwFg6@HoULD3q%fHl]:GssSq:JV>=UDe1`APJ%~r_@Ok>#Lt3j0kh&?IR[rV:dhrAaEbQu;R@<,#OP9y*;Te(9WU>Um81~Aka*l}(bIx<&%F]/d?rSm5LJ4Y,XGps02$Ca!/WCWZ2Yw#=aM:K6ufx)03LY*6;(v`$s{zmn`Af}>=)FtR&;_:>eh]8=X$=<,&N7/Sv/L[S}^TW2s=;[c[RGf0aDBA{ZuB1zQQ%5zqEt2>O=z!B6H`}EnXYw/ZQO6U;nZSaEmcOhUl^Ct.:%,E+gqQBrU*TY/+8pqAL!g},nN[^r-~>-[R[<12A/@YeS|NfgAN<&@ipyVX8&2z%Y):_rt1MRe4pdvrcy$nl6=[RY[C900Go8k[(gSXft*Me#Ga0m{FO|eSIzQbXtyfc4?1d/-W$f_CG=p=l~O9l`TeHXl}>(I-!G$KTGa2msIvNv4hFNV?}gz*8@Pv:,FgpSL3.nA#h@z^LY$36rWDlG./1_h7tg$<ludlQI>WuEW7zCX34)|Jp&#:deX#E|gu%jJR,;8;N8wIvDSXSaE6xQ5hTLW>9n.]fqwuz2QrEHjplZ#3^X(=]%61K6pFSxVMky>{X#muWVPUBdK&4o9_$4>c7o^kM&Y-_V6Xpz@|S$pWWD)KP9EWBWG/U]}4^V{}1+d}0i(bLfx-FT7?{fKx6iFh=Ca.Bj=W0l)t|*C,w]FdluEsURs!|z-J?XcwLlt[;>^o9$@vrNj/cJ~^B2qe|TmBtpv)e5#uh3Qn#FRR-!a8+qqdv!CJwFVGIDK_sooG~&]o}rHmKx1:7Lp;znF*S5]t%_I*!nRemR3tC0!Gu-6^1W?0|+d&Z#V|L(aGVdn9&2b1@-.,{Ro(^$>D>~L8^D@bwgH27PfR1f?ma^{:#m>Y2V7]vt6uoS:veB2@z>qA]dE^z4J[O1Xo-FZ*3.^Ex5s5,/VfQ7^l0{n:;X?I*BK#),M_F9@a*`N(d/19P;`|/TfhP/,dip`e&)=^Egj{YZCrCe8nMhAax^OO=T2X6<V7qS_q#r;n`H(JA0~a=Laq8f/O5G6(7O&@tNF7twCk5a;_u`xole8vd~<V//ETR=@!.<LIw&7@r{-::!~ec4.P.7N=_X3v&9X!Sg%!K(t1.a3z&:ET7qge,~Nc_J638[U%M+%d)Jz>~i-P>/.s0]_g1Wm2N:Q9E|?o:h9c[Xnp<#(Y>UC%zq*3Mr{}|?>$sD#rd8+c8TAq[_&tno=WLKW|C?4rIJZ:tNxFTosEbpu-?}HvaIGAM#g_l302pPAZ_KnTxH,J5!Hb2fd>&06Z9J*5(T1_Um7.)[_{oarDF?FGcl0CT`~S=%lQq22vgP9*?M{(_93jDhmDKU7;obJdSjW43mX]`+wqN_nRk[z3yJp.+G*?1Fz;AHL{Pnbs7Y1_8ICfBopvrzwxCs&V?4v&|mMN9TE/|z{oE5+MNI]P*A}w?ak}OCw51v|1B{NLO8EVFOfP0g~jZh)Ju`datVqvZ=]I=gb%F&89w&7EtLIwmG7)$D^&(N]QIZ)_u1Y|AVjZ[Gpn/2fEP9S?uebeKw4uz!5_LISzUC}blmO[5UA?Utz8xk`]d`$Anl&Vgf2iqHJysbX/D/ceZvb:@v02AWa=/mz}0I!C*@xoa3yiFwzC3r{SU4y`+/2.]E3NqJxL~z|4o{Wy#Mh:f^pgef89mbc(;em[P)Q|m|-U/fm:*I()h]kik$h=|+0%8HUFaGvbK~AT(OV^{SiU3FaXn7a8u)Q,8pr{No6Pg8lSHENiUBbt9hoiBEcE|uG?MOr(h6J7,{0FzEiT&;USHE[XV2>]/wwf*4fk4)G`NVpYrzrMWf3#O6z<X1PbHC3tE3]GXlwB6|V_*fV@^!L#uy]NyT~i.tr3@0^ckpXRmiiy;zw=vTg.fvp1V{_;Bm{Y.JJ-5Qc7|<>.Kap&30fvpnUX]eC(MiVLfD9r;=t/edeS01Bs-/FGKj8<fm}F{9VR5.96s@fUQ5zNj+>S[p_thCO&{fD%4?SZvm.?OMo,a{Om|hh_,Rf({c6Y&Fg0>`p?1`c/_e<f,z.@GnyR|>*EUU=EO{L<Tlmih&`G|EW3:8Rtvy6fns3yB207*:3`Tjr8guIgKIilan1mLvHSRr4Y]-UB^6R^,kwkB<H6(zXnL#B[u?1#&h2Q%}XI0kq^KZ>$qOlsz~#i;|B<pxO$#kehu}wg=,_b&=96_adnmgF^e^kWaq{5d@4+[CB3n30I9<Vm83*RF+L72SHgF`R[z%;;E8[g:>duZrFYMmVw-^G]k)?t_VU`F5o<6ekO}m#{d1B-@wM#*XzeWZ&b/wv$cN*^cx4d7X9]qC8J*`4!Wam,:D#CaAaa/$,RsQ5W#p~*tn}4oF4]?W0w|^,tzA>&uEj^ELe9x%/v$WgDjfe%?_<,TO%;$/cL!^84g}+1=yNam5|N%hIX3c@Nld.{mpVodQ74PmFB=d4>Hj:!?H(Ye8ge2.^1St[4KrCRa@}av(H=UcY@r%3Ag:K[vFC1f2W9e3s?e8#[>jzBM|.fuP$56FN$i$WgC>LY,6J3Xj9U>dx=-v9x~tnnd?0-#r!c/elFpH):Y@P:.EgJ#%}sl$ty&VM<9GwrH(pJoY;6vOZD.-~S&Iv|)asnCYL8!du^:3t1:b!,14di~2b2kqvY&v.&sP_.yhxGhFgb&O$$915YF%0]zz[BjKj6D*n=yju7|q5Q-rI=MTC94rk7Yrt/PVS:SDE}[Y[{MUeOUd?*T8DMp~.05|2}Md2]H#[8sC2~`]pbK-&mPXrfIN/{]}IT~@Q@f32Od.0h7}oU8>TjLGQ`YGY4]|ZF1Z97T)=QGSq?#mWzFW8Wt]bW2js&jBw0*HLfIzj%yBv-L!Rz;;mJTksst|3T!DNs&td!H1FknYTN^2J(2__{-F~&?b^^54|S@KLd-s3bR-=!+l_p:F?n|Sj`y%:0uMED%3KUnf2vhy+uzIo{y/Uu[S.Ka{J.ZT^ls,`G,dv5Nk9CHA(g2}zie},U_Mjh+?iC+wM[Z}6]~*{$$,F3^ekyBPaF?HbV7qbpCaDMZfjaccQ)Q|?DbpG}396O2KEWql)|zHDsiU%vNxkr@i>sBG0&v5hHZhViw}N(C@@z|a:(OSx5kckjuiyYg}+0m}BOfG?zg*sODzT[AP`:;K!$XZV@yqex/oz#Hp?>2AW{qGKN?%Wt`k}~e=Cb2S{S@2qqy$xOC;dXX]q5Oq8`TIh2B{E>^t.JKRLI+oy!.H(&Rd|VN?zf!*cL8ApXZF;#.L+5^3eods[;?&vs?[W#gi/]}ApKk<&IS.`,0DM(sS_ey|g[IOX}jtBiv={ueer-%%{Sxb);KGr@s`cpak-`Z?Sudfby8Ag~n#nA)T[4WzC~<?KzNrL0}e05Sf)0YV-)fe*HVnn-ETq6OOQQPkSg/aOwn7I8-SG|laNLf~zeM@-`-/^i3*E5i:]j]`M]$U7(c4Iy0RPTSuKW!PP1Upa:|YLLIFuAA}!oY*0_85W&{xvp,1PpZQc.oD~t7Z]rd3QV7tbLUum(Ip{;qGtgtvA%q^+~$oXxG*,DEM5Au)o{Krkj6.c3!?o_MYy0&cX{)wX2ofv+Iyh(;v%76J~0C[4fOyE^ZH1N/*dc=rK$<5W:E..}:D9+j5|.p4wx6}2W&J^*v0]F4j&&H!Q_y*Nv%D=&N*X&C7K*^D=?uJl#,+tr2a6n&nm726Hir+N_nR6PLj-[%sa15hNn:XV)VTS@e|<-lLjWIQ<QAh6HKhzMvv+-UsebBam(Whx1q._`y,h$]5oV:F3Y8rni_[LlAA.jzNSEW5o$m~V_mD-Xn[eOdu>VEE/f`DeAd<V(oM^A^4}I+abVVm?&@$7NE-#KqWq6~jZ4b38SSJ%L-/JBHXm=%HfSfx~(Z8y&rX>s<yF8Qfzr)(`4=o//k>qtS-`u/r&PSvpg+wCJBB%{}<yft_ua=0ZOHv.8RkrZ}MI|/s,L8$1D6r8buAcZ`u0|06Y94pu^,db6SS@aqc+pbXN.i$~yc^aRy9e!3ld(#TuPv8_{f=QV)WBDi_I@GNqk._V7}^QDzIW|`chL>mVgf`*p`5FEZh:fBm-9`qxXPh{A>0LLKmKMmCA<#@6H(V(+^ZhjBYL$i;8uZN0E$J9/|gQp<9o$O{j@oyEbOKzRMDh^FfQampPeaR#G?:YMIyf@x(!?}RsL.wcIm>fYnEb1+d?r+q6{qcG!`68|CwjFTT%(|nAx:LJK9@Upp{B_KmiB]K`DO~:`$Wb-0j`@#M#4yA{<J&z|qP8WRzv>0t;1UU,(aJ(FsG:d@wZ-/M<Z-%c3sK39P&p?;SVl7r6=~q1m$&0%e(k37&/Sm(?JSlMY)p6dKjf|WD#k;9vp2Xw2R6%{,AH?}+;IW^kQ-}`[6&u3y<AShfc%DFi:KPA{MpnW6Lg,1%{Ip{_iVqm95IfM$VJoV&]17H/#5K59ceL]Hu2CG<6TF}2Nppv{:M:XT+B<Q*G&ndn#,~{aK@4-}q_=?jyEU_|4{>!r?[a#eu#_EiC?6RU@({_|J:@}GorUDCSg2<g}+edfoLw2?0;6TlZKigGm=O^nA8~M<b+?HpBUF|6J~_]|m5kG=rVLdIA$hUhYGPb9ZR*FK;Kjw={#iI.)$mU+f4aCQ*+tv}uZ}#@QGbfmwa^ZkI(|IO`)w9R]2RhY{J|HCWq+jdeK0>^6z=CL/gHPKC9M-:~?/_Z`eS&864FYa.6q<3v4WBk(8rFM?[lMA+i0&qOmPn)sn@4gk2+.;}{$0C6JB|lUcSRiNGn@zDBam1G<]&dzht2#3A]/z%y)E{-+2XKmL>{u9sBoWhlfJ3Jg8c_4._cQhpB5Vn&vbzWl9t;$,JlKk3YkRdy~7dygH37E]]xMK[AuxpY^})cqovR9onxa9^H$2x}q&:g9q$_c0~[N)t}yi4uQOh+D1IGqW{n>MFD!iHl*/|@O%a4c.;M</UMs7o}]N>~!->=W$?-DKGu|~9pXUPX-P]#c%7K4vGvj_?-+Hk%C6P8qBP%G/b#q8jI(zjUtd~8z;WrO/!/HDETa>01L0=)x2Q_dF}<_]f_K>gtg`KA~v^PmUbgqKcjbR>`hde/y1lm}_2`01FM=u<_<Fm9A/%,q*4IIF1~0^!>S//-4D,d:V,<:,Sh.GVCVKxlM9(yHB]fELQ8HYcS/4[d4-HJ>Ij-wo%O_(?@T5&tv`;SjT{Dj[[=Du@idB{/%B5?B7&c<129|8p/6VPoIM(36YtaA~sc;>gqj!Dnx;K:V?DZ9<>QzTJy>,E;n@~M!sO..9.B.fjl+id3{@zQLCxQC[y/s=4}b9u-q4nQd?x,X^TV&]uhL|g2Yz!?0+NN`ZaQfkJN[/4ImU!+]lF1C0IMYT$@{#5F6Oq-8uvQ|nBty=UUihfhN3OCa=H!]=P=m5V&;Xx-#=5<:uKPjtT[)7xJjLa|GmqV;t-Uh>J_/}}]{(S9vu00mL$:LD%c7=Ml*jU-w&z;c?Zy4}UvXNgj#<?H2aYjAK/Io+mk>@:_{RKX[w}cn>|5fM78xY-ien0x$DV2])sKxav}m6>xo%W>bpeHtOa3S80Nmcd{EwapjWjP|P[!Cpjo(^U=~u*)Ux-hirnKF&LVH0eC2-ts+{T-tx*pk{W0xSO$12A2%djJ]Np];tr@a|F}1#xc(t%+-V`EO9~k?}$mMiioLn_6qkX[8~JMl2qfJ8Jy&OvPp.oPc*!GIjDQa%fM#CuFm,z@mFe9SXrp1]dn&^]@ZQ*#d:M?|<Qi&nIn;VyRhoa.)-z{2%fGR~cAqD:E<=!C)g,1LJRf^KdWc$s/]Cg].D7QV[S#7}jj^[<{YDnokvaPtj=Aw4~XJTS}^Ju&|.17!bxAIImUF8hRw>HvISiJBN$q4M:WzG;c^oTRS8UHyA<oEGr#9|2^!|namre,vTqM;%@9kczdi/.nxkF_>mg=*nfSr7?bEo@`yFMLp;VF}nk;+Kxc!KJbaX-9JNz2/ht%9,Hse>7fqXHbSC!WkYcH&LS}t-.!A90k6H/z,JtzU)5*p}3TqOT1JyY.(wN9k,aE[;0#B]rYpbZyGCm@KsaGx5ev.<~/Y{qkWC{gtP#>$)*(w)dN%ak[2{Fx(cw4I8e/a9cn@LENc9/.T:nOH#t}^%I$x%{}*k-2pTu!^*+u,:w|Ea@i$2aR5j&[NY>2yr]}F~U$gcf$VOgof2%wKUGSJ7rVTn^]**(+W)yKZC.M#M_$21kbJ.)USGg5/0/c#u]4N@J0fn3dsDbQ,,Zu0BAfGs%W*&hu:1^[)H?|vD{6l.L<BYiN{v7q{x]7=<*8rph(_&Q;BtwQhv0lA4V%{kmxz3ftPXLw:;[]GfoeFeeWFbcQjY},0zRn+Z+VX@T!ya,TkuQCWh#Q}m-jz]R#<3S`5swAg`XzlZP5M.YB+G6}s>C[4RQeant~>Tt`92KBO!9IMbtk8@E<3cYb0k)IPehkn-?-C&w:q+nd$.A+]/Xwd7zBQ=)F[D^>yI,b!DBGTO`r8?nF-)bv,{7r>tC+U-O,mS(mq`3.?8Jd^n[>1}8*:^[z?nQ)7fwyG|>Xxf*4ceU59$/v4b$eEjCJjjhC?=,x/j|;ZhBs|=>~}>12a*`I6TK<Q6<mXxJ)?Y%}^id@}G@r=:@qdipPVZXfD-w5b;juDT;V;8#4.=?&FNT07O6HyOEs3NjMMK6(LX2Tr!t6-eSPKEhT_Y:|v<;TFaH}L*^HfPIKz{1~6jF:_hel}QJva;CAGu]SNl)5sZ_1{%(*Q|{>6=OO4sGz&-;f{_}I%m>2tP}Z].02MyhLVU*KBVks}IQ:xEr?sYz.tIaIX(OoqW,4r[%RY&1@ECL).?dP~,7O73PeYiQXuHcl_*[:Y{JX$^+q|/V~7p^&e-f]u^MeW}$_f`KyoneKuzI&Q$iw9$Nj.$|Pu[gg-zhxAfI%wMl*f?cU6KuIHij~=Gu[a4PoWK%@f>6dDEsYCr4r=p95IFdK,2|iT04|PPFU&BgiUjaNQTAGEC+0*i.F:AE5gV*M_^+OOHqaym%&3K2Z5MlRxe|<r{g@t}k|V7MzRbNzT(-)UeEJtr[lrdPVgNa}`e8eN)V;vN?@ab}Kbr4V_cUfP9s,Y#d@<bxe]9eRAZ0L]&~dE0$nb,Le>qVE[F~Ef(<}J:dZ7[m.jCg=h5Upa#gd5.ryE8DL0lW[wW|T(YNvtVyXIb_J`e%j!2{mbTko8)+~z=vr9-1rf~-aT31K18S_A@|u*v4|@|.<&)_h6#<7x4:+R@0KfWpBFoYz(~;*hV&N>dJ`-)kcR`]!%JD4yoGpcLkU8baSxq`>k`vUjZlZF)M;^_e0a&vx7=<bF}1xAn-CxvCp_K/<}i(Z54np~iz%jiZGfMhW8rw5u&TsGNB;la?+_jF3YjAGay_eo4YCGsjK}K@zonD~7J1g;&Ym}B~0OyM*w=[$I3f5Tunc%$*QWIQ:BvBt!]%#yh$N$_@3mM7?9DBX(QD1_M)lN#(GWhA,8xD<iFoJVRTQ]r>tS|fkbgihraZ1MgTM/!&,`4@5tW=Mb]:=HWaUd!`oVe2n&J.sS/DSD+]KMR4ntY5.7)hRF=0s{ZgE;XJ)}Q@i#w36sLM3yGH~z~BNlg:]N%9D5Q^j+A!5H#7M4~qf~nj6j!febQ&``6U(en|R&{Wt>mj_DdA,bElP4zp!i+=cJiY<uw4,$Z9IQ>(FATk8F8&viv06xsDv@rK/X8Obd38m1!;Gv,nD*u@UDe-:8{7l-rZm]![eR/SZ?z~za9Uv@N@B[)pGkD1b@~mvHvS]=)C_CCrf+:;997:{g/D^eA_Xy{&6n%IC##iY<Ph(M7t}1E,64I<ZdtuVIPM`KwA#eZcK=8|Ckn%_~9>]Q,^!2xqB2!1B@?.N[+tJB@}O(;9p%9Yqbvoh}])TO=X1)v`9L56Pk~!ijy!(m)^96H*,_JU:L?ld)EM0mZmKI?D}}9o4UjLi-7cOmylZ7=f:`=#L,Cpr_8M`j_.LXWH|zF$UG=&/djNmZM/Z#Q,H&C^@HSR;]%WJ/mUFbF>x9T|`QJw,rJExy5S9l#,IW?Wnw39<$.Lh${GAe}M*!!E<W!6^MH]39k`4phZdzE4|MC`11ezG,rCqeCGNw9Rr(*OUC?{q&<%=/MBfW#vA0INDx/:Qrw[CLmSX5(g>j(9Owhpnf9Z=8>CAo+Gu4S.xk-EwDxB.QU@!J~l7xn-=*+pW.}@.L8`juOiGa|$cIjJpwV:$?Jz||2y},NZ1w(s/.lAARY@MS!ju[fj%+[?wn+4(*hwLM7Xxo/>roo>lXUvOub&K09U_1]JtcCVt5fLZ^UW6T9Rlw~o1MA(-.=VThDc~-529bGL1tB,yUi+A-YRI1<Dc/uwS8sN}[$6yE9h&/]`3|q(WNR*qDd;|(aq;Pw)hA8~-M0H=rB;zE8[(n%Iyx]mYmSIL48{^,npuL):V~lx+~pmfr?-MQs[]%HUBr`8UAW(Mm7zL@Yf[C[^tg}Gr]7B;pOjzuUw^xA*Ky4cuQ_nF091t}K?%y`%aiN!$Lh9Up?Fr1m#o*tW]GydXMfL*7}_blSzfH(Q@x!&D_kCfuvE10{|1Ta|t5Lt15sh.UzU*hNP1G~C3t.~^U,2mG/g>1y9Qhg=6Ir~uOD5y(uP0TWkearn+>He-uXhHoKwGF[i%S3s:ZEmaW)2U!T>8d0H!p{gRw#{-mLbj$tgRKOdgkWFg:L@UHvrm=wJ)cGJzL;OYC_%cB+>b$CQ?_TXM^>(W_2G])|gV.^uk[qpyedsCxy3T~*0]9X2vL[ENrbS{9t%:dF_lHt/&H.F;r=H3>rKyB_]UAIs`&^RoW83f*`v;=T1Gm~9bRhV_q$n9TbZ~SCIY;qD]2gmOPh!q>%`p[zY>~o*ZvtNAvop6+0qC?V~^RUx9gJz3#kF]L8!Jjr0wRZ]^WZMX|c[:`|p@]5m+G/A%q>7+&K)2j[+9CBwID(ncVR?{r[EQQ9li5=30~G/c]wC1.=P-~][+OR6WY2Jt)LT}kbz~-ZrO.l+-^Yk.E5Iq2p!=MX3}la0keviQ<<5m}01aBQY07weN`DEq]ff|l(RHZz`RI2A7!gD7!*.e+NnOWf-or@0J-M/gh-:m|lB)6e`;eEH]J2]O`!oe9(^nW3JaYd8t6|}2,9a9}9AuGc+p*Lx%bov$,L8/1{hUZ=oX=;X@x*}gtHH&P1S=Ys`M=%q@6Q7t+/IjlD~JfX<C2;|:LnV2-o4]-i{Y6/#*/7~KAn>tfy@#*ASs${.+svyBVAI+v~e)n[HwIWiAC&~)JdU&~h/aLV.;IW>pKty7CX@/-GAjGAcYvB|)K/4_${CtU!<[?Jkq?J%.]2X}v4a@^d4[4o5mm-r!vVA9TK)v}qAKO:?K{W}JPqvUIwR2.Q&,0x.w<N]+tUX$@ikl0V9$kHejKLn}Oww2ix.-}#,2o`HG2cW^@RxPl(#Lmr6{q5pz^>T~sX@R,TvdqR^X2(ZL|YM1>aM,3V@v[>e.^m9Prq>:=vG]k]fmc7VxivJ^fc}zL%2_T#rujT2A4oK:j3!Cvr=FyVy&6ra^9^QciZn.RtLE^i-Gn6wM=97}cz*nwj+`(abAuS^*R=KZ{|d/<8m6!zC+{}NqOsu4CHoAJVT~O5uj>j])`}qf)45,ysiEzG1;"
FM=[[2,768,256,16],[20,0,1,236022],[20,0,1,236022],[8,0,1,806022],[64,0,1,109522],[8,320,0,8],[8,96,0,64],[8,0,0,98304],[8,0,1,98304],[2,64,0,2]]
PS="ff0b9b55a4d576de2d1783dda1561d000a411af4d8711a02e912b92a7eabc5f8"
BC,BPR,GW,CT=75403305651,233489716147583165325687552,3492048044469829322,"81.883755307946"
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
