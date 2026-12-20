from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,struct,sys,zlib
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,2200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SB="eJyFVkmS7TgIvBALBiHBWV7U/a/RwSDZrnrfvZMtxJgkfD4EDKwTPh+CCfIDH2EQoB/4zAEIWocBow4G9vPzAx+CZXPIgGWkPERTA8E0I7YUUBAXppkfDm6CocQAgX04cX7IJWVgR4om4PkQBgTyOTE0CwNdGoRhAcmarKFDuJWE48LgQGgkY6TXqRCWAKa7CtReKJSfs04ZobraQAjbFRtXKAqEHZPg9m4dx45PlwOpT8hpGoLCrHQrSF4ojeVAQPl7dvZppo7La0w/0hjjMTc6aAeWUkfMZuBQRihrGsa4Kzih4mMbiggUargd4h1XZYUq0tDGXj5FFvqoYCk/wcG4w8WdgBBsOLVgZqUPDssbSDz4LXjRaYgIHIAoLy1qG3Bd20tO0UCWd9QNOwVvlJW2hBXC54iHWWGYwCXAjAjjwsev+lYfZCQdnENBS9RxRLojl6eHGgkp4Poa6KDxLsAuOvzNhLKJ2ZtEF11S4vGDedQfp2VvbpAxz1cBF1yvAjrX0jc3iQe5zFeRoATFsXuCRlcm3pzWM3t0kDbSb/g4/CTUmJCobKUgDwusm0C6heIqhOYAhRG3cwQQuCG9HANlAaKU5tE0qnCEtQFnMpaNYOEVvoUD9ICsmCIihq+bZJN2imDb+YfonbOoeuVqbZu/Mow3IMSLbWQ8VG+2gOiP6o3qvuqRIs4/ZHiahU+3UFekUNbG1e3NeF4HSE9U48YAKXfxTx9ugLk454HPtk1zpulmVztMMTPeBGCyf5tqwsVNAMWwaainkwO131PxLay4DhsVll+Knp12HJVgwn/ra4Eov23+qolbkgHhHm6HKaiVO+Gr7roPagyeKERVW1BTbHbQg6e2bkLUrymO/wiEtEDnnkHivmdy7hGRAceeNArEhnvqMK4zgG8qX0wpTzDa2VG3iiHUbls0hxxjnhtHGhP3U/puN/qKnPiNYDwhRlsHhVJkQiDkx2ipz7ogZz5v6v2v6njPaPS/HZh1T3AmieUQPjN4nYaYc/NS09mBUi4/sRw+4VA2CxbfbdM+8B/GfixU97HVC1DDJVjs30BMjgMNJFbTXJWrvWDuXacgIsevvK5MdHbq+raFtAfD5msz1H0QPP3KziEJe066TbL8DTC5c/AZdd/4k8422WMjZsw3nPfouXTt+CJtUU+Sdnkv6fSsaNUvpt79ZaS711baL7o/byy8eoc+S+DaETjwY8nZzMActX5D2REL/rdfYmcR/+t7l/qxe22rRPLKo3mPcG2czxSNf4L/NhSOB/pnYVyPhXFDY46v2Jjj7Gv3ghpVBL8JImh6Yynua0HoQZA12gOhNnsNQBUF+Y1Lz+QsFC+2XGReRn8IrpVD4pbqPTbuTy8/n39//gPT/VdW"
FM=[[2,768,256,16],[4,0,1,100522],[4,0,1,100522],[4,0,1,31622],[4,97,1,598522],[64,0,1,81022],[8,320,0,8],[8,96,0,64]]
PE={"1:select":38160503,"32:equal":2855053,"64:add":5,"64:not_equal":4,"64:unsigned_compare":8,"1:and":1976117462,"1:or":3645495406,"1:xor":3950185380,"8:add":4373728,"8:equal":1228008,"8:unsigned_compare":98304,"16:add":2668304,"32:add":38653172,"32:and":90010177,"32:subtract":26100005,"32:unsigned_compare":475022,"32:xor":295778892,"8:or":70142877,"16:or":350786077,"16:equal":144836,"16:subtract":144836,"64:select":73728,"8:and":300358165,"8:xor":886267636,"16:and":335575500,"16:xor":852101000,"32:or":29940516,"32:select":168,"32:not_equal":8800,"8:subtract":2193933,"64:and":20409052,"64:or":4861816,"64:xor":51400020,"32:ctz":1595841,"8:not_equal":1113000}
BC,B_PRE_ROWS=83975944818,233489716147583165325687552
PT=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-84")
LAM=-Decimal("0.61").ln()
GW=4893500110568456560
CT="82.525437742850"
WB="c-j@01$z_+yN1y~(GrNQ+qk>z%(}!wg1ZNYQZ$7UB)Am|&;X@41c%}p+&<i)IECV*xSc(JV6K^W9=V@~#}BscIHkgi0n3K%+qfrx$d=Ld64x}j`s}E%s_xsD?4HunO2`kZZ>)%Km+aXTd3<~LACK~?yB5g%YW>4G21Cb>Z<zCy#a&%JH)oA6IvC98+TFk(OJ2BUuX7FFfAGXblbqkr>~4KA_;}KASCfa8x7U7h;@pjT*B{#Mb^Y9|EI4w^w2ADMW2U_6*%_y*MdlHkI=#L5WWv-cm$nSsF!I*XeaNuqiA~y6wOm-1@$b^v$FoP5=;d?#`i4a-`;{E$N2jlAcV2iUT)p1@P<o45LAGqogJC)E4rNU1ZD1yQ7vFDMvyZL$y!|s4VY(K4^SHF+Q@?a)`OA!jBZpQ${-)q^`TTx6e|xl{-_#!ryN~tDTxWaQcwFHCL)SWg27aqz+<HTPHfctoG`jiO2G+~zqr;Rs$u(~2FzC>lt@XhB`+7FLP<7d7S1TzouH8;{ley!B0fz_wzVylSj{o8Z-}L`7ucX<#DZe!?2@cT2gpJ`z|888CSw6Jp2pvstcGZc0>Y8!y)zOOGT$8cZ^=jnwTQ8({yLmrl-{3`Qv+sBwuiN~t;;joWT`uX>>DH!}Z4V7D(;l_|uOqdiURra<)tlJFI@P*XTY+ys`1gt3SF(TiAe9ei>J#P38@Vr|O?3wO-YmOwbZu^v-{Q-k#!c#XV}bozhq$X?Zth%ZxnUeWy?-am!dKnJk}by;Y%1SFa4!$v+<3t@z9Q9T<Cv4al4%c~fh8+@be+)rOUKU7%er@F4yN`tbO$%aCr=x9p<5NliBHe|{cU#j5=W6*TxI3%i>HeEk83k$UqA2Z_y<qdwtPK%?a5cYw>J73UuaN1%pJGm0!VM_nN{@V)vRVm{!VHz<MX`;-m}tNNSf_z@a;&r)5*5b^`tt@zs9}qqHM|eMI4&Lf4R}AQ$nGA>cvT`hwk~%I<$M~hCj{$XxWrG3p;xoUn;{JjBE6*zuxo5Q+s;WKKY`2G*)@?mtS)4)#5Bi*N;|v9&cE&%_7I}7aOKD;Hbwn-jDD7%HTX<L!0MzJHK`AuB<@!f(2W9AE;j8NZKNMs6tzG@r51tD{mThwQumXG&U!>U9EmukL#bEQQ}<jinFv4r%X0s&!0i9sC^Zu-b=4>_Rz!IV`n~n|KOhQd!$j)hSCd9_D|l6uPAF-GG|4e)s~$1X;gl=*FmE8I{#09RhpZ#;ja^whZq~Yc-P|5)t`Q<x@Z}g_~oCz*I)13wcGZy_VvK3Y7=LFx;vom(3f3`=cNp4OLU9=F}~G^k@rfTd!R0-M+rCT&$F){ef!Nn!Pz6g=Ji`tW9OB1oW1@+sb_xZWbuY|_bz{VQ>)tf@dp+=yXRMVz4=XGhxMygKfU<RV8I;dPQj8b2OjTDd~xKjtu;@_cW7>VIjzmNs`)8@D%-~n=*X=w9T^s1^~ZVt&CD%sa>`duPu`OLYuwU-6Mp*E{QO@#kae@F_T0MiO7S6fZTssz8-1KSC;orIZ|%-9=(mAg=FR$V%DGDA(|0w<i@!H)!P!F-hg`inwe<d&+HV)Weg0;_p!rid)9W!6&lt^%P9OMwcm6Mftd@#P3nGt>@&BZb8NQ{{*?DJ|<{kV^o3f+u@TFi}pIHYs@32JQ>@7Z1dh+h%7ssEB?Y$}e%e7$Inoe6^o!WA2&5co3AZ6F8tot7Vqc>dv&wW}m=J?yhE=A}!_m%s<HhuBv;30dP6TgqAh<cSxlg_Sq^hv%I-L&)2%ekL#mbz-o1<}UaYUS+O{qaSe`=6%8?Jb7?9MxU@ryOfmbpleD#I>gGRFSJdmpa_bKb3fPuY2-B9!#s)5nLKtDXeW#cK?^+X^kJQmOjqCJm=BiitRS;IAWQV`bU@18=mL72Pwy|Px*c{VJXvoYU{V9DarOGp&9Inx-TCWtc;eNesXK_PJicbiP_cXT)KInYLl@KN(yf^f){4avTT_*iJv~tTqB#xj^46OG5dP`c-=GM%^t`3`0y{$4_(ife!GA3Qp4c76Kr0vYh~#*_eYc6TXT}u<n_uKKI+FYUF%${Zn8NC_evY`u<Ojt&3w-e#vgl@GrjOm+qrejp5u$N(>^R4`_=fzg8%O2cWy|m*gdi!oO0Hl-+I&ZWu~nwE^R9=8=acp_+-wvqW05fza3oglMM)sy9>-|+0{o*t%*&k-MLz;(xThY$Ewu@dK<lY`?c~z-HI2z?{hb8+rX;Lu#<EC3v@hOd-+E5?tE*((W7ztr0+9{n)}~Y{@kk7%+uS(uAkXB`oH0Sl<qHFH5l0W+&r(<KI!`#dB(RX(|csPDm$y#>zLPF&mUMdv)Yr2bAMgjrN;6nKkn$4TX1X2F@J~RN~_*Hu6S#hrE-fFlLu-em2ot3_uY%6_e;A@DDYMMSsAi^QvHI)m2%Cs3ddC5;ONvH=*qiNCbU`idr2GPl@3dLUvrIpQhv4j?w*OC=^Ndd3K!p;^mhDby=79LUev{jM4#w1Q}OupQ6*Z@sfAfPmeub8hYe|=N;9j#i37VWoZ*by-*nr8q-MR2{qTL_uDPeO;<JmsJL(?{|J<hBDKj0v?mc($zfPGGb;`Y=B+yO%^pkDx5d2zwLn&6lwFnt-czFEC6*X4Zd{F#nOT)Zq#e`|)rlR;ytRwSLv-~eL+V=RbVEvfkS#1o_Ge3zR+u%d@Tr1IQq}k669`^8S&egirr_Dbw_F8`AYwypsEOmwBP_Sum^OxK4IoiRCi`VsS-D!RI8J~OfRjan(zE3{@Zp%Dc<Kv>1t<wIwv}*a8MwKk-vr5KQz7YZ{bcsN3i_f<`Lhrs!tX|osZdL!P@#}M&bouq^LFEOuzVkb4erAhD&)?0P9brB$e$+pw*<1vyn}4zN#$Ki*>tUD~+9;*(-DmTA53_}F`?BMiAIbmeV_T20<|lj;|6X=+P@f^uN}oQPXzSkxPQbN>uYUFFl;Oqp)&(wdS~Rb2&7Zv|yTqB^mF6wkm8b0*Remw4JWypto_sYhrrX2k!?h@pQt-LmJ7>|ns_$C<b#&r`sXunFam;q}-O}3&cD49?uILBjy|VH<d)?MWdq2#p)!AvOO0C^8+fg>OLc4pG-_CZJ{^8F3F^8_??#hU(D5*vj`0y&_@tZ9xlH)$^E5y;UwPsEGU9!ZVO$;6kCumiU_pL4u2k7zBLZ=+V4jt>%YvDiQ2Y+Vn!2dl<y`5jD9h7ovVV&px>wo0WEBv*C^zWgXVqAR5>4gnGkAJr2t_qd32<izxjjh(TZ|DD(o|iL+o%^lXoaU_x_MRV_X!%Gc^hr53?`ZG8D_mDHuj=#H3|u-ADa6=C+~U`_GsmDeyn~)Hd*k~3SYCGUe<@4g0l##9wtkJQT}^zu+VEu4+P67-i`qCo4EP^)`CICp7Va~%ht%xYvdx|!&OLa0|G<n^!j{bBPX(JpAG>v}Uv%=0Ws&LZi<k1VzcqW@v=O7<?cY1GK&UaEt#P}MRcS2s`OfmLLoK%VKkvK0XMcHO+SY;5HHJ@buRrK=xxwR3A4WV$x!vi#vncfN_wFosYh{9^0aoj_;pMdpmESYx?p!r3^uG^`{PgkM;tdbtm(`!~=K^2C-;>ac;e~~#?wty)dN%>tbZzd_w*w!>{hSETH(%Y3JD#T-&&|k7=rdsU#?#=EE;;tehBPf_)2w8aEj<-?cTo-hiC&urU0&RF+Z9`POY^F4&-d8&<jwdgEkX;g6fHh@q(!2eO8u~X?cL#rYunDg-py7<Cpp^>GY(Hr*&&tfe=>1%-!q3VZ=OB)=f+JJ>};5Oecs@j^<Nc_f4RQ)<nN_FYn2bQ82&WpGV(aBCRI>R?)duAAN1DeOZT3TA6IUS`J~(Vg`L}OJ+t^*&aRr(AAeo=XW#Qj^3)&a?4{%J!rNc3OAAkIE`oNH4%jnjtoz@AQ`^V&JcW!b9=^kH?^43fpL5SlY&mu0j`hV(vRs<mqvYlpWJj|$bM>2d7e2ka75L?N-j&bJ$9L)sT31%KdFj_c#e<d!o;y2>19gih52<UTuzQvMx?8wQ<hvbQofyA3JTdp{{r6|)#VhxgKe#Zr&!Y_wd*bfM#@`%;fq&UOCoi_E+TroV4V4qin(YvpGTk5KT}1QQt*3$;^43*s@#ylKmCSGLo;7dL`roQI2KH(wEc$%!#NZnDi0W0Ar$5igdiML0RbOWfukSm*b59QUXWzPN@hIy!Sp8|k@57FK$ZI>O&Lr_%!R;$6_V`yG9x?Y-w*ve^T=8h{-|FeglU{Oafp(|ooYi)y#m&iWrbo*Y>;Bj4!69Ml!2W%ca^BP!-t(QS=jz|*>?qk>rCrm<^#^pG(BZ#^?pF=_{O{_)7xPP7jC(Twa&e<iyW-0q6fbNu_44-0J=T6WF*1A6yxI-VHqW)Re{k~k{U7$d=+yt${crPL#a-FBZb`2er74rwew<kIl&f%XtuC|4soCcoU(s8Ab?3C{zU=O<{JO7CR@hmDb_AzC={`Qm`fSISSL%oRttLMj(f|Eq$EdO4jHccJ^vr&)dr61Z+;4gH%f6qsST3Bsd9i-k_U9YgH}8EM1->*tUFVvuQm5UuT5FNc<2SW`{dUR7M;&@r+74}PJ9OL0=QetH)}Awc<LOt+xB0sq#HT!epY+eQ`cr4d%f0q=+_>xQlXtByM5`9tCe(i#I+G@TxoYV>>_u8p>ngv^pSBb870+C?pxM*n{0R$tch32{bH}(jE6#T~RMVQCG|+o3Yx&)>ZvVc&uyrOd_Q69WD}QaE^jw?v$VYhO%Oxj!{BiN`9@{_r8rGcsux$6%x>?)$cj)-X-kV3d|Fo%M$^0wIv!|<`My5bTZ4PE$Xul6~&mJ(UY|xUvBOW|j7T<eA;SUQ=z7(5&y`NJwZSbrz$L{45*S~o41<lyA{mydJm!$*x=YPL%-L!Ga{*ikgU#f9*<K?&U!kh)Q2V~1zH_dqXysYt&-CuT(f4O2`pw9}E`O4wc_yGdA+}z!`o=sb`Xhr=uPp{;;FaPrJ*}3vYY0Er~ZV9VCPfGe4KlI_gq0pwzw=0+Y+L>P7DzEhMfk72az3LtM^}BteCXZWL^f7BeZ8CZFar9gC+32SCc0`xmB-X9@n6U&rGpuCbj={w3%TOQ1;AWEcO&BkC`ta*T_Fek32~&@pTDp3c{_yPZJs#89Q9r)^Q1AJWGs#Nl4^tl}RytO`Z}|73L4Q3ZLHE>Wi59Hyh8vfgKN-;D*K2`mY3jD7awO^0*iKV~@X+ojw~rp!Uph2+`ub5-H=DbAZVzqZ&dPt^kU1MV@bG=lv;_CSqp7!`UH3Z;wGBHy?~(!Beso>ar~kc?Z%mjP*j`7TdEq!v_|9F;yKw$r35RAye|_MZdM0kftC6oyB`i7Bq*_Pe+V!RTCdHRpgjcf+6M#i6k6mo=rEuWo$UoqS<;86}{nB~FE3w_$OUoyGvnK36aq_~D=Yx+={W)jg;y7cMuH&j#t5%`p{<;wrhSxPca%JM@a{p~>f4q2q_hsjs4MIGlhh){fR6V0Z4e98T{OgAgFL;SPez_wLDeFa~UubCRH{wl?q-Dk`U7f85=_y-w*0?pJ`iY=jqb(qc@H~ZvY&d~?Fu~=+5C?;6KF&(Ph|>qUAQq#IZU!epq?CzRNnB*CC`7VK6c9y@M0m<$mmE5eVLYNZTn<+9U?>w(lUadIb|_974yM})jwL|YWcP_-7gLiGaMDYOA}SkLUZg^(fdE)st!EcOj^ZVnb%2T&M{TJt%#FgfEWkp#5g#AYC;&IPth^smQAK5}RwsqvGVB&$f`w`&k~+nhNe1%Uf;vVbNes!6b~kQD%;A8TXyI|ujk%d@9}WAXuxgMogF=S|jh4Kk!|H*_APO*`PWV$piU^@xSP>P_=_f$dk1?Fv;gMAwNQ7Z~x=7;wY=VTd8J<P~Z;DSuA(l>Yz<ySc01k_wI-{Wp7zJ{QF<`R?St%rmDCL6)x>*DRc!wtY1iO>xX@GJf3J$q7$|vPCAhMGbdy?qp0NF(#m<_h;e71-7K%ju)G$RXu0*N{WQ+^W0WCp-hJEzl>6V7whv!L#@^mIt1X+_RtS=7ZKFe9=82YU%81wahLQiu!l#;(q4fYY7pVR#}T>Vshk6<9Zld&E@PZ52`(oso5vRGUX7iDyX?SIn&B!)OgR*HE0A3W;ozg|+!X#z|p32=GzCi!&~X)N#}cP>dAG^km=?P61pp?qnQ%a_pLdD%mw-s?1AX)q!xLrU|42W+_<*8<~=ATrQ(>b{~|?hh+s+6(J3<D-1z8Ni@wx+ZeAT%DU0V!Y<SgX*R+lCaOW1X3ezAu0pV?`h8wP_o7M$st{1JDZ~N}ghX*N6Qg7YhCrr9x)lmJn+jIN>c*`&j_NK0rZXZHdyhbT7KR8Cq{s+w_wX2m!;G8au&A3PXfG+TL5wy7VhB?_6dq`Xur44Cb*d<k7E_eWijoQT37CvI{q|r6YBpjV6c#lW1l@$FyA&4YI6Z{L?7*Xtn=}X-CDe7K<1x+iUJ8lQ7%8R8lJ18@n+0|8VVEaL2Bqwh*RB&jAfWJKB$<;*DnK(N4lr<l68#9Cm}6HtpBX1Syev0n0*ZwdN!k#hbS=m1pah$}f#Rh(nscXy>7Xu92q7wNmJvY}vBPdw)<{^hm_4)~aN6n`>>esW*=p&i7zRaE6hITLiVP(al59_O*co?33<!QY$><DbBB6Rwn3s5)oeEOCBLEQsfe;GsWH~P)n$f7tXjUo&6B5lSykBA=CPk6lB<&PcAx*+jx1e&YU=0zXJtj-1KmY=d#eT*QHrOqrX#&lIKFEn<F3Fp2_Cpkc5x9n6LDiaOkqFkOIAseT;t<*pg-J3@5{d~!!#RwKh0PozG;k<(nkCR&KEdb0aSBH;+$AGeBFks6vK|%C#**YiJ(3e~m`o7DTf87;#Rb~w;TVl(Gzt{KEW*ku8p1TGPXq2$k+B0D%hyjQko3GD%QG&OkRc^aqbv-Q4nTq*As_^km=L4;Ae?gWj7=k18_SAvvK;awtc7v9TqzW;i3n%nXaZGLpH~U7DI_B02wadxe2S9nb6Z>{GKFAJN7RKOs##G)M!*tNDFx%5DO?(8;y9;ER8k;QkmFc4&FVO)<FHK@eJ&voL|s<5A!y8WLkO&S8JY=$8b&~j=HXLQP@1Ck5Eo#bM%B*<bOTKGunt<Jf<~C9<HKr_pXEVX)~P^kH|V55owPc`5JzbZeUP65`~ePyBS8jIVtH>vU=)BHu?|Q^VTJ=tu!s8pYT$K()}(Z&V2=_aEeRG5cdH>8bE|Lwa<MoegM^)yVH=ag81M){CCZ6{fknk2>9NTS3L=Oki6rF*jW9;BeopYRk~K<!lpEGb(ktRrOvw!d4fRldm39*_2P14Pp5Xb|L0PAaF+QuFqT2;l6i_ISa$ph%y7)+A5f-xu&PULc64eApSh9*dE0}DUtOa!fVMT;xZ2~Hxy4~*rjcV-h5)=^CBpXS4SXQ&CY$`=4gwf7Q5)SjR2U|=S0wNsZ12ZJmYw&<L8<sdPl|rbLV2MC%*bhjc#-+;HAy7g55}s~i)QAJbd02w{8s=9m2;^{yHVi;8kxn%`F$IiBf=N{P5CZ`MCIkr(jTyimt2tb!bdVw`#YpoC&w>&ki+R<}M|G%0PE0(ai-vJL0O=~6s#6@RBZ||gU<yv@7$Oo8D;8FG#w=SXqXyVwS(l=ieKN|B0aimYL)k<CLUocRj4CQYIGqxJv;^J2X*gl$G_wjj84rXcBcK=v2`p*#@QqZF0`aI_!QCS2wDUB=C2<%Ta58WXDexZAO_DyvV}(?e6d8$%O0bJ!JXDff(v2Er3q=4%4B!l}3wBP3NFu=}q5%gADl(%A7)WNY-W0*fQYz<$WsVdTE97H|2t^qkv;?}Gq#V`=JR9K%+KgfGaIO;tlERQhCLHbnW3{vbcn*P5aY+qgXo5hC65W!eI8tXJuUCt;0YQ5d1!fe1l><H(ZOTaq!nwNJiy|<=$&}lnIt{SaAcMp05`)Py76lvt(9|jOZYvv7cog<P00TADB6d`BIvf%VfjrE+C`EEQG>-^zNKDO83}!UZ!^i#vDTQf4he4~$YY$XQX=w1`nA?(uf^^Kyf}cktUK<12T|t=;9Y#KsiSdCL(14H^NdxUMiE@6%!AKe>FeJme2+WOPtR&Rq?JQ|AO1jI#<0S6o-2oxMd3XS%QJCZfuU)Q);t|;mU~n*n2Jx`ybkTgo&yz`Bw~xdi#*j_pG|7szOqzXy98hfmv(pg+hFF>FLBj2iInNdo0++(ciBW%c6u>wFPK!CyEHWO>3&jwSaGP0*$Ze>R0)hfK1G^-J%CglI(&?Z}MI%Z8g+SHkqjmg8i`#|ra3hZ|Km~|ckm3>-3y%<nx<u3x^$VcF2RTX=lUO=J3Mj?UG|!^At`J_qF6sgVVl=KwloP|fY|xQnVyIXubF?HobSwrX5G)#m%ybfOMl`?(N%6)EZb8wI;!^=e^V?WKFogvuC`d#+?lXm8#w=DLnZz&+G6BkJOH(l(w&@@a*M(_6Mf$i130qLr8}dS+PxT9SFzkaQOn1i!F?P!sVwxmAjS{?GyN~uYun98Ai?G9Ob$JjQu1G0C95yCK8X-hBfaw50DoUb{u*3089V@Siq%DL=tU$#+fRch?B?M4H0!(>~e%8S;XodlHvP_CM8zcYUiCmC`Fe1`eQq;zYs4K$4sZPu#%LJ^#fS(L!SXGt?Vn{7KH7AJp?GTxYQVJO>UK_y*4nGy+TbVG}OoYJF8Vg7gLE#V-Kq(1w$!?CNDMPH-0~$@CF4PM_UR02yR)uClMhJ|0Wdp8oD3{{K>=|MNZbaK?fWfQ+)YR$6B!r95D63jY$pxTvwoi7NWh+i`K3EprX_Q9EUL!<uKw=(}i5hbQqDPbMykx~R&`aBGjE}MCc)*4drl{fq7^}w%VUjn+Mc1UwsKXQkPZta(ngebDfN+H8Y)CppP!7%I%(VFtSfOOjEILdu5Q<=4)su}&yg!W-ofOJZv>GC53m{}#Fp<TOMkawF1izL_L4q>|0<Mr9b|5}4fO=7z2MMXJpdyKYPR1-J+91eJ3Sk-cVpM`e7-PK>^m8m{q%e_ytR8_kI&=m?NgzZ7q6`5!>?9oFLj=o^HpyZ|K!?c7D8V~p4h!lUgyWJ4g<+9Z>d^7BP2`c(0L_xLjKh$Qvm__GQI(3)Eb8-;C@i_mwCv{`PMqL0%!R{<!|Bh|`G{gmR4pm>EC>U@q$q@;pdB&e3XjOJ7{&mLU87V<7bJ&~w9yRDr?N_nR2kJG`vQcf_!&Q^)Q@r~7F4`GL<mzZj~NU3W1K?4K}_QTEmb39iH$&RS;&+z9+xFY4&q9sO{(6QB|%k6L0y{73o|@PuttS-fdXZTqC^&KHh8Uis>$ID;3}aiG02LcyCpV&e1a5$U^@fH(i{-{b{0?5owUJ3d1*ot1wdj6T~(5_Sc8cMA|&HZ$wK?QQMXmZECy2c#2^e}nHcWtiq~z#@Ys-ZAW#Ctq9_yANQvUZmWa&gUQ&=q!KKEY#HmOSl?6?Su&m$A80~h&4Q1n2qdUMGBr%ocxJFSu7K47qMgb1H?qhX(JdDStt<2bT8A_5>f<k#nqV1~F2B5AqiuVh2Ozd8UV~mMTLxLE~QxL&C=?=+*X0ePntO<;f5|ywDI&dE&xkS<w<vgq#0a&vKu)-3e($-LrvZA<3@*c#inot>q04|ILe5p7@pb<HRh>ZXr=l3ffhf#<j9gFY+?M@SQlTY<Zv8ChSa7&E&(_I0O!GzdMOB0mXJZ6x(=@3OxIVu1VILJ_V!xZ%Y0Nth*E&"
WS="8fba2316886499ec731758823fb26e6c46ae16434c225b0c9805e602fc0bd0d4"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
AS="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def trial0():
 sm=json.loads(zlib.decompress(base64.b64decode(SB)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PE)
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=5*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FM)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 _b=zlib.decompress(base64.b85decode(WB));w75=tuple(75000+_b[i]+(_b[4096+i]<<8) for i in range(4096))
 raw_w=struct.pack("<4096I",*w75)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 mu=floor6(lcb_m16);ptail=Decimal(2)**PT
 def score(m):
  pw=m*ptail-P_OV
  g=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
  assert Decimal(g)*pw>=LAM
  b=g*bwin+EXIT_G+B_PRE_ROWS
  return g,ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 g1,t1=score(mu)
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==AS)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==WS and len(w75)==4096)
 ok=int(pk_ok==1 and bwin==BC and g1==GW and str(t1)==CT and adv_ok==1 and w75_ok==1 and H3[0]==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==BC),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"h3_ok":H3[0],"h3_c1_lcb_x1e6":int(H3[1][0]),"h3_c2_lcb_x1e6":int(H3[1][1]),"h3_c0_lcb_x1e6":int(H3[1][2]),"all_ok":ok}
def trial_n(seed): return {"null_trial":1}
import math
def cp99(k,n):
 g=math.lgamma;a=0.01/8
 def tl(p,u):
  j=k;t=math.exp(g(n+1)-g(k+1)-g(n-k+1)+k*math.log(p)+(n-k)*math.log(1-p));s=0.0
  while 0<=j<=n and (t>1e-17*s or j==k):s+=t;t*=(n-j)/(j+1)*p/(1-p) if u else j/(n-j+1)*(1-p)/p;j+=1 if u else -1
  return s
 x,y=1e-12,k/n
 for _ in range(60):
  m=(x+y)/2
  if tl(m,1)<a:x=m
  else:y=m
 lo=(x+y)/2;x,y=k/n,1-1e-12
 for _ in range(60):
  m=(x+y)/2
  if tl(m,0)>a:x=m
  else:y=m
 return lo,(x+y)/2
def h3chk():
 r=[];ok=1
 for A,T,L0,H0 in (([3244,2291,426,441],[404,289,52,66],[741631,551896,717376],[1378900,1644035,1925423]),([6479,3387,452,466],[819,436,53,70],[803076,545961,747769],[1286754,1484783,1804320])):
  I=[cp99(t,a) for a,t in zip(A,T)];lo=[round(I[c][0]/I[0][1]*1e6) for c in (1,2,3)];hi=[round(I[c][1]/I[0][0]*1e6) for c in (1,2,3)]
  ok&=int(lo==L0 and hi==H0 and max(lo)<1e6<min(hi));r+=lo+hi
 return ok,r
H3=h3chk()
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
