"""R39_E4_H941 (H941 O=16 P=64 K17=128 + E2c S3 + k=2 _FP2 + Option-A _any + 1b-ripple ib=8,8,4..4 + R24/a3 + S18=40k): 198-site ledger -> B_win, 2048-SW MP-EB, TAU=-67.729462b, ov<2^-70, G_WIN, time_log2, 240B advice + 128-target S17* & SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="P9H,>E_wb{=v+|5_}hK(2rLs=kzZpxBU:EqGHd;_;2txQUwY&4]>SoL4XQ82f#R./bDQi*}Mt89m%$n3w:r*?_vq#l[|sxolK/[,CV8riDlG0-u99f;J0L)5M65Q'C6qbN*SChSS~2[gtKmz2aFp#H<P@9A?I=}097d<H4j<a4}<)']DbOy@2&-]*w7fd=;EGNvf])F_UW-QrVBa/>JU&0VFEwkowzXtF{s~:1ZmfX'R1[hAE%ow9nJ1a42m0]%vC0s<K]]=|cnQt^n%,?<]zw_0>js4%*O,:?PizYZ[z:eRQ~5}:Ji~P!3t*Q)Fu31GH'iKmum*q8vR&g5&W>oJ=!D<_cMwn';8e:#Sq`'aOQ5)V!g7dt`0c`k,}9h*pH^1^SX>Fuy`h>czZ:uE-%=~7>mX^PVok21b0&Dix{b+YfFiIfZfRYXL8,M;YakZ.VlkD=YA)6Vwz0hIU5*}ob,V+iVM<;f.>5MK:7P^2x6c{h(|YdBQ6*g2@GO-g3x>Y&7'{a;'k$-yW90T;C!+ZDgtPTGsxy^V|p_g=D}MB2[sq_k]=Bg_L+s,AVKjiF6ci*1H%$hq>LK*Z%5b7Ulfx/G'uGhb+;wfsj21+v?:lD{N?W%*2h:IZLR?RJK[}M[OR*q4}'o,ESLHT(8V#w@CZNJ$=C0XULX{%wkZ&amD'U|t#kH&zyM747wo9'}U,(_PIYBiI!ysRgi^eQOADHQUG[fTCbk,41@};8]M;SP))5R/y;'|Mpaeg>*6Y{_~@_oJ_?At;y`X9.97:py0i~:iM%'Su3<2@qEFV}eP=a6T'*C<pN=s:pFwq@P-}*,3;]y<1T|U0]SRofW#vpLUgyeUk^X8_&'w%'/&K8s+Y6~lGBbzaCjr-qYOO2G+kgx!c?/D~L?/:?Xx)oy*bf#0Q+!W#D%8#&[GSO|-&t!'v_-Mr]jG&Xo5g7RAPn[!;Hh%G9@1Z'x5otdr8[a9#hD?Cv7^__gp@$.|Zy_.3-fBH>8siL&Z,3LvMeooZ[?Tw:#PC)+;=o)tdHbx_`!<kdOhjW'nN$r]Y2|e5CFYtmSm)Q2lCKKv,_Y&h%9=Ug~4S&T2mJZkQiAm`amy$(mtC;0lX*MPbkU%Ub^,{K/*]ykbG%`WG6sr@JObL^FMb?5Dfu{etz2S9<<(pPPh7C`:]1_OhC;7$Ytcs4|T&j:=sy5o!L$1jT/[<xoFVd70+-btK]y0$5j-Ylc&H%>}vIyjv@9Bm1`DTu|)]6K=3}zToDesYWXM(_c%@W/Y{'jXaXZ}l[.pE#=2n5;p0m|mzJzukObmKG%77tFY'SAS!p+Lrjy*UMDt3j>&b$UARv2nb^o?<rB_?~U'})][5jX!cM$B,P>./YmWsLdCZ95LQpaN%3VaoPl:,E^&m`V:lc<>2+9@`?'wwQkxDCj&}YD>zWM9(7t,HCPRZS]'TypBpSxW@)O@2rf73R5/WUnKFy:9!Q}UwK|6YG_suGq.?]]Qc]E8;v-GT{-ThnZX2Fg*`-?'H%L7-05{ZER(P%`v25$dtH*A+~#kaO@uN'wvG0toa]p']=J49dm]o{j]b,LHDIvn7Ycq(^EYS1F<zP}#Rau0Q6EFnG.<`8NsnP!oB}tvK%ZwWDS3B].nK{A?0Xw+@eFh,8}%]C|3;iA^RRK9h]WM8+74tivW9Z<v3>[7([^u(TdtOXubM~,LHay)8YhDyWp%ig_cFms]+73x-xcQE=^O14<)aPXxjC{Xr-v7e9`nS|f-Ys^BeQqx~vYQfGxz[B2tF1=w+SJC2oIh3Y;3=!/IHNiuQqa8dRg?&-W!zrzv'Br0cj#?3/v@,;a==egJ^;tT;]|:G1ag/GL2y(-Rd';Ep.%/-.l_9|)XGUsbch!;=*Dfj}U)46b@tOt9dL8eZK<<|q|$JA8()!^P>z5L&Bx=rA{8R(k`lc&9mPmoHXa{E8gqe*?Tq[6Al*d*S1<!h{b6q}S/:fgJT51D20N-2qr7EO.4J)t]?1tmfk.X_L9bP}UVKDe;u/aBbgV5@:Tv<ie$MF29Yc7K9'o=-^dw]ih$zHP$PUvZws}Q@1aNuEksWAzvDoF)&?<[~1@**];$sHo$i=pyUt&w#wF{CG[xDbXF-m-pr8GsR`xtR[_71`B@6#TI!HyE*6~[$d[m~GR<I+td6=it^[]y9hsfS8Xg`G,m;AM&q9M!{$MIq4Ls7n43I2K$Wm<q]#61fiL%`MwC*61A}:3#li.N4h>Ana9IM[}Wn2to3Hqu?c)o!S4.gjkEp-!fn3rf:-^*kgF^ecw&#g?94H{$hI)PJ}E6VDH?d@iLqmV#lA2x;?W@VxGo_%)Q%*G;Y,>_|gMr)fpNY?7-Ba|inf:gKp-}m(6t4UDeXY5_wVgIG(DY^LT*;gxg`:)6-:tyS,VJHK,u3~kQZ*#uE>uK,KxXBu}6sV/d9&MS.9]j1uk,#<6!kHd#lQ@8|Z#e1,n@RDq~AaO,}erZ=rTrBcA{F5w$g2qu>$W^{ut%>rBr#VIK~D9@gg`Q!S:+#Ys7_nJM#-<,itVk]Qa8^Zf[yi`::uzW$<0'3[%,j&kIQ*kvwQ%V>eyO>}JAA@pUT58&O(rraf7Cb+&xgd<Hh;ebg;9!ZY~4{'*bym/*QwKgU|~_D)R|?*{=;_xL?C2E96Z(b5aBB8#`T+QDQa5GCfrkVFIV}60{rpUh!*2Bd:)<Lyk4YU3wsW9qIb3[`RlDrj7Ek&67Sc][FD?ma!7Z|]P<0$bB`|HOwq89p,&y*X_SjZI(t?+{V<r)s?]inUnMfbrM8dlzR%oFML8`&5q0W;L.+z,*nOt8yKH$4=EuPH8n#Hb0Zmu9PaHQ=Hqg+l#yuF@U(*pm)-UKd!]Q5^%~$ppY$}./,?@:%xu}($e(>J(Q{-T]x:a56o7@D/s$#dd+=0|%uVY=yOd9xtztYxqpaF4HsJREwkYkT:]+hi@6[jr150'WpJ]+{l{t`)|}$L/Qk}DH'331@.6k1;]W]/.ID&og2EZcetE-*;@w=pMmohQEKSwv99S3Bq/$QBPd&#,in}jW0jc/Ua>jJ@!:NKT>3!kb/b>5>>tM|dza.C2#9mYYU'Ibe~7l2:sM>Avy..[Lir3<Nj(_JuJ-w/O$xyaY?eFKc9s|nHBi`Lu8TFo$c$?w8V>r^ZO(jX[_;;HQ;K|f6`NOsi)N@77<)N}@4Bx0ouXd~vvmZpl:mBRK9D]gNiRs|K{UwgJX$XNx>NMw~#K[+[Z^;;&%KM-]W!`6XwH]qU{Zl!2yn-WM{TQ>1O'bKF[LSrUEj+y)1X*S;VGhNH1?%*nS4)KD?4ra}2c@uUoL#(A*^fC@U_;(Hg@|eMzuD=7iLli@H'U;921Xax^xi=CuvTc:+0vsCGKK=?a}}Q{hIQKTzF.eIEe;~Bt,'G^cj/Us3Hq+H8;rm]_U|1$(*a}T`I5cLw'+fslU]3+C[3=m>v'2Y[21Kg5A>,+T>&F=ew`U}cyo)VKi't>nR[EZx=/G~_vI!KfJn<*CR{8PVZu$=pp3bAFDllh$]h#cCQq?J}:rcXYeiklu~%$QM_/_4zCM&C(yBaqxfeMkkT6A1P6.%0s@'l|~z@0,roTz9?[Th*.nd]gSwf)nhQz!y=2@iX;e<:9TF)9fSf{y|%E~[urJtdrM{rU4KCV@eSHv~%`^))sb/de`i)Sb<GoIWg]z|0rDy[:J8MgDo;RD&?+R&0~~Ru^#G1'`m8CkH3B)*G3C|]~=4Sra>=r}3+$Wx#b3j^eCCrK>>7oA0*W98cy)Y|kS%K.w_FgsAS&z4h0.O,?5pA:>#2bNx~)&=+YTtC`Y]S#^ppIiILs}>4Gg2i)T+8$=wo&}JWC1oq3kF/|[=Aky[rw2Y#Bdr8FEh~5hCB5?{[0p%ioH1s'GfCB#`h9lOQJw<l>x,%ZsQ60fv4H6D-JTX'pivRirbf3v=gkrkIJwPeBK`P3g7rSv4Ts7bz'7~r'[&:POjLKjw6ap`q^0KkZwPodAge9{P3k{G~X'1[3(`|}P=D{gL_Qz/Bvu`ln<qaXJT>~lIUn]IOH4_p>U%!kJaj*t$DvJ.Bp<4[8}v1V-cia`r]SnBNW<]`G?{A9ALzsnYOkPn`r6nVvS%p')B%+fcrkv@$J;ON??|(d')iw![hN5sz_Sm:{1xqUwTFCklEjh?Bv&<J7nAB3UWlk'~i}4m|bQI'8yCnM]rxQG((DZli!7HmL!lJ~cl<-oZ[6xCyN=?wyQBgZwBhV4(YX2?%mXYos2l-L{p{-b:T(p%e9vu-Y4Tn!Y9wFM7FqLDa6tZw2u+'pSc4U-:*)$d>?8l%5gmnU8VS@#G4L4+f5s=FTT1A)~3dh>7*T@I+/nPVAO@TaXftq3.#'[Q(#[A)`,~H/,kFUA`uGoE&%E[MSZ{G(+`b&a|:`?Vr@zsI2D<0^fa$0H@r<.dlOn*huTwn83A}4$vU[:h@`E~GOj]QfD?],)_`J7`IyTPoT66@1F0=iw3~h5YV'5KlpC0t.d#!c~RwMx<iAY7m0A(XZ!K.Y_)R>X3}0T+;@J!#CZc2pkbnAt<AUsI%-?pQ1|::_E!-wdWt,|%L'QVJ[gqEE1d_IP6_xmFah:v:45Mp(7z}9|z_R7=BANSsn&4H?_4Q,GrgVr9Nf=P<V,[t?M0l?[6}_w,W/1S+~`20J/acyFU?odyU7VV&B[~2s@{=gb|Y`?/|7Rdd_b=SQ9K6Al'dR97&a&aL$NH3A1iMp;rn5~#l~EL8R7W:98(=suu~>=M@:uVD,I@wQg(T{)g,A/j)ErN~piRb1_lo&AtTte(|sLKszyl7sIhJ@[,;od$#zQWXC']1lu.;1p]8R~4j~*1!,'e+zbe88B@d`RZ3irnp88PXxYcI-nhhR0}Q@%[2!OEa+?b_(f6r3}1.m1]'1y]}jc1!SvJu-sHt1J[#g+&?i(K%K_WFP1uMP~+H^mSY[@}>>xA~#zd!dhPH0v7^45O)uant8'S<hdF8&uE`7e.Y@*3';|u[6Pqp0Z<$CfvtF:yH2xk22km6wCyM#5GB<WM4ydp+GDCO@'Y5gdiDb1ezkL|by%bPg'-j/@gP79I,uv0+eE,1kNSnrofjpB:rNNtC&,DF05h4aaRz?i!}C*Q#a`1^*@ltOz<LO*,inN-^R.{lY]MzT?,<#6'_UpsSJ/x-Grj8}E^cH|Ure/fJ*42lD.71<@?@VS(,:+s!0:&v$wtl:)hX'pH%C+_1xI]3ZO([;baU90}6vF>d<=;{k$Ig7q!!%&tElf_q6VYKw4.aczl0,mPUO*fyz,;h.>31!0zEj2?X2@O4ZTeLsGN2U1|Hz7hYB4u~)tjL}/WJ3jgxdRm'E)^38id'YePOU?Km^hW!H+pD&8jLP!8~]xrPWV,TNRDW9c#2'(6)X)D6dh.oA4H3}&b?A+|]?O2&d#4ju752Qj_LNR(=kyLoH3%>v<-~nHG?Eso0;HGNhN/m!V^%sy/1<*GI;IFm>J$6>6O*6~3NT&&/IyZ1noLNK>lgz+Al<j0vwtm0#;JV{y`)k!YPL;=85E56NKHvjt=_%DH5Czrb~gD(*XKV<5HFAmB=tL3}C~5!:YH&,0Q*b4=guYgPR&X>_~2&K&re=|/!bI<^}?F4m3K[Sunw>R|_mi%g9CK~>5g)F-Pm%c!B->B3Yw7Jrd5%3-,K>}X6TBmW:gy;aA)p~2P?Wiu?rpV].zZyg;>|$/Ers2nXa_V9=6iHL_O/m5*'6oUJRAJg'qT(e+qQiVd'5<F}#g.9@8&;bri<LOB!^^~1~'cTYwb/02`gf#cbsCJRM4G>]F^QEdsa%3<A{FxE2Y|:^h+-%=Xm>zRNDN]M:T+6nV=7nlAbWwB[3FMok]I>o[DA[a#.(DD}'^6E^_rb5E!Km>5Hv:*gFC#+7B$]QtA=RXCqL#|P8Hl^Xto4Bl>5#a6I:@Y5wK$Ajza;D#2rKR4<q.C*{ToPD!b*rE:6mc@$SUujd:,6^!?z4/;!2-CarXx6]1b~b>=+6($q{mV?h?)a5p(N<48gT|W%^DWxb/&Zrc+4ILL/%>/|fjeS0Btc<33jtS5z:#pw`A}E!g!=-60K[>[3_kqJB8h~*n~NlUwM$j[5bkK:%gm$Gr?(NA?$=1.?(8!j#!'v8)<?Q!qQNAhGd|TrX.,xG[>YOa'3tY}>J=#Upm#..<JYoE9G&(tfM<g-.ZW{v7F+yTa6g&R2Js+q}*x/Ia?4M<Wr#?I$1f.as65C,Hz-HhiJ,'$}}t,RO3z8IiHI{FF7jv?>nF?/gWvt2{%E~4,p$P8&3lT32P)<2:;8*nwC*5xtQ)Ce@PhfwcssUB.U~ru#l7_Pj>(Qp6#Vn3~7rMl#P-UvY(`b9&$e~yAZM?YY>t>*^yM}|-ezc{V-jf6cN/P@,2;W~UnS4H$-#N]loSvmRW8t}uF`<*yXjk;}4u&q~VUHNS=!8)3sEFJ/z_2*$G(0?1Wx5'_M,hw-Se9gE4zAdX_]-c5jF>_Diwig<QuE-N+>F.#QqsmyYJ3qjSIh9G;Zy6(}?8ppqgjxg#dLxa=$iyoz>=U/`-,L9]uM6G0AsxW:TR(l7I`iT_U`=P2I|;U#jI8ZQh??g%-Rrax<fs7R7wlEA-yqJi)b15+9v;B:(B'Pl8P&})9c!'qtbamNdyv.j!-l0R7vc6Y)M='KHdL^Gie.0+QI-b?Y^3ZTm.@'U1`o?hE4+@7}vy6YV1d]{^J,gFkvwi1.b8[[x9M2e^NapZgA|r$5B=S1C5nm$![{O($vZ3su=;n|,lH;^e[eijFNn=EGc}c1,eEH3vNmJhGfNK(|6!&?2M<;a9Z,-gLq-k2p{ICx8ouoMW{kt.tq9=kszu*]l%Cw#[d|Z';Mdv$[V&K~Cv%gh8g#sH7=;kn%&j}QyYX')gXf14'CjLoY2_t<ylUJ+R[`(]4}'vfAT>7o&oGBR{$d5:rL)yI;u)e2=mv?GeSKE&K|*^T2=Q6V%%mwv%<OmxxY,0Ezk_640Q-H')Iu|>9.6oPu'%pbZ#:KOa?AZDS^TF@d/{(Re$2>2n.NOu^~D%unA+O1(.2C$iFrn)o1d'h__s]q~cEQ$9jK'XG~a(<g)%=wB*K.)..AY-(wN(]{,`R@@pY3,`cR6TtJ`@S9A3rr1q)(#wd!uJ1!q:3sXn|V[b3mK}.52P~KKRtSHk,-7Fv<_vR^&|=5U,izR6PZ[}(!sFt1_WwPCz'`W95;]EUkBTFWZQD46IwL&&W(xHEJPY[&B|)aIH]^JOho4$*cBtF4j;9^vpZTZd61*)'/#1A}WEB/3F!@,lXf,%Y},'gKFHb3sEq(IE}YC{iMA._nvtBSH=eLQPvQp8rzXkyXos.:Rk3@mMW)n3M!J})Jj],K^.DdNE)0|$RfibF>Wyj>u'!HrE*`{'2payDx}G{kG_X,F[`*5:CH^JC5@:B7M/4eC2#Zf~H#Xyw9^2}pyyS:Tr/&,xtFn`'3'%0_KU[['N(;dIa7):H`'=g'n2(qu,[KYO;vff7,4kqU;W4p'H/$$8_Jg8z$fg`-qMoL7FII~4]o6zcm^cKU(MEMTy,!,%`$XnZ>oamv*(in3{n`uX4c)$6'n#MR[xM'=^Hc|U|gt~|Cg*utAodxug!QK;0e7/PB:qAq$uVH|=Sq-=o3s6M~`>i#Q9)&)A^^<|^tCn~lIaC8}iAfep.^Ij|Kn!%4CPtU1~=EQ[{G-W(&9RNHu)+f=H..{699-'{HClpo_'qHBhFXZp-wrV-1p/!4O'*&vZgo1s6#%w=E3CtsCI|^j!VaZEN^pExD?QE!120`/fkK:ZGUp#xd.DHT`xf#TYF6#[JuWV5+^_r7,x}wNlDOlS6P|_Uxu:w3xnsm3OL<2]ve5o*Ltdyme%1o_*EiBQ1fC]GDp^eirM[f5H!K9TMuNR]D@aDrD>T]ry=v]!2{YX7J/v^I~!<e2yZ/HaEU^:QD(!ii.Q|o!1$K`lE1U.l#zHxCG<d>#l%^i!J24l)ARu%>f)aE6kPy13Yz&2m4EotGGtxr$qQ*x$f(24MssV,,%Cd(lRvwoLRho7cW'Sf!Q"
RL,ML,NSW,WM,WG,WNB=6488,8042,2048,13962520,4,3
BWC,TGTC,BPR,GW,CT=4555900562858,64,233489716147583165329170880,5110379206287834,"78.397410056358"
CS18,PRS,OVE,TAU,OVHI=40000,799980000,"-70","67.729462","67.700293"
PS,WS,AS="9e226d8d941c9238a290587eaa798f9adbb2e38afe7a6089d64ec4c5a8bc0da2","337432e846151ad230b34be27015fb1a230f8e4a93dd13e2e32c0a1d4668b82c","bfd0c722c81ce4a14cc257e234f5209961cbd7d554c57989a8cebf5145ab617c"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
def d92(s):
 n=0
 for ch in s:o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def eb(xs,dl,B):
 n=len(xs);m=sum(xs)/D(n)
 if n<2:return m,D(0),m
 v=sum((x-m)**2 for x in xs)/D(n-1);L=(D(2)/dl).ln()
 return m,v.sqrt(),m-(D(2)*v*L/D(n)).sqrt()-(D(7)*D(B)*L)/(D(3)*D(n-1))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def t0():
 dc=lzma.decompress(d92(DB),format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:-240];adv=dc[-240:]
 assert len(rb)==NSW*WNB and len(adv)==240
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+TGTC*67133
 w600=[WM+WG*int.from_bytes(rb[i::NSW],"little")for i in range(NSW)]
 wraw=struct.pack(f"<{NSW}I",*w600)
 xs=[D(v)/D(600)for v in w600];wm,sd,l16=eb(xs,D("0.01")/16,CS18);_,_,l1w=eb(xs,D("0.005"),CS18)
 mu=l16.quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 core,o16=adv[:176],struct.unpack("<16I",adv[176:]);w64=struct.unpack("<22Q",core)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b,em,ev=w64[14]>>32,w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+mj(a17,al16,al15)-K18)&M32;el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 ds10=(S1(er17)-S1(el17))&M32;dch0=(ch(er17,er16,er15)-ch(el17,el16,el15))&M32;dmj0=(mj(a17,ar16,ar15)-mj(a17,al16,al15))&M32
 seen=set();p64_ok=1
 for i in range(16):
  for j in range(i+1,16):
   u=(o16[j]-o16[i]+0x08200480)&M32
   if not(u&~0x18600d80)and((u>>7)&3)<3 and((u>>10)&3)<3 and((u>>21)&3)<3 and((u>>10)&3)==((u>>27)&3):p64_ok=0
 for b in o16:
  for k in range(4):
   da=(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M32;db=(da-0x00200000)&M32
   if(da&0x001fffff)!=(db&0x001fffff):p64_ok=0
   for d in(da,db):
    if d in seen:p64_ok=0
    seen.add(d);el,er,al=(el17+d)&M32,(er17+d)&M32,(a17+d)&M32
    ds1=(S1(er)-S1(el))&M32;dch=(ch(er,er16,er15)-ch(el,el16,el15))&M32;dmj=(mj(al,ar16,ar15)-mj(al,al16,al15))&M32;dt=0x18+ds1+dch
    if ds1!=ds10 or dch!=dch0 or dmj!=dmj0 or((0x80000040+dt)&M32)!=0 or((dt+dmj)&M32)!=0x80000000:p64_ok=0
 s18_ok=int(p64_ok and len(seen)==128 and((0x80000040+0x18+ds10+dch0)&M32)==0 and((0x18+ds10+dch0+dmj0)&M32)==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and((er15-el15)&M32)==de15 and((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and(((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0)and(((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0)and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a0=Fr(43908997970958825,1<<123);p5a0_d=D(p5a0.numerator)/D(p5a0.denominator)
 tok=int(str((-(p5a0_d.ln()/ln2)).quantize(D("1e-6"),rounding=RC))=="67.714634" and D(TAU)>=D("67.714634"))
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
 return{"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_base_ok":tok,"s17_o16_p64_ok":p64_ok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in(1,2,3):r=int(a[i]<b[i])if a[i]!=b[i]else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+FK39[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return[(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little")for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i)for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4)for j in(0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8)for j in(0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib)and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8]if c else v[9])for c in(0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(it["trial"])==0 else tn(it["seed"])}for it in req["trials"]]},separators=(",",":"),sort_keys=True))
