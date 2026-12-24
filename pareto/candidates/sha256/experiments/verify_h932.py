"""R39_DC_H932_D27 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="3vE><e/g)J&Z{ZzI7W.#)~M9Z~x{m(Fp!$8<@H}n[AJjfGk3!,xE2mV]I,rqwLy#$>|z`;_`ZfX`x`|^=PfN__Z!dor2,ZB/HSYuX*c-WC}$sCDJ:HO8~;#QTWhW0C8yB!?sla1lwy?b--I0%&mbs{4O]p%nHIuz{:}>T[yL4SLYImsbHZj~p$>W3HvoEEm^JM.o?Yry_r(<<o5guLnzibmiDN,ESCV1m2h,zU+}._t*G.<fHwfh$j==o-y49$<c03KQ6iWjs6!+U>]~)!@wDcIi&bdNOus#BgGqda*_F#+7~($(nv@@|_x}G1MvC}1RM=JY?O;7U[bN?'=b^qxsk%n{(.VM-g-3qbgTAU-05d#?ZJwP~`T&Nc`pQ$:%JU3WDlcBagf1:@#Qb~pU/A]4/_e-,p?1Ye6L,1F2K{hIU_%vRSfL;6W}d]%kf!:%29ZkX-a4,63X:Y-8p/7Rh1xd<~G:a]DsR:r+2xj@~HxqH93Lly(_~^5^{z2aK@E$(tc?EGg>HIIol81mHgF3@GKbib!p):[3Gs1Hj4/,];/*L_9%@tO8C!$G3b||_|u6Lqx(]SI0g#}Xev<UgXQ<g22~O?_T4bT:gw#0PK;Pzc0Jj7oOoST|0?2c=r%]QKQ5k=.w=w.m{N:V<JR|&IyQZTdwl9pADfsO6tqiU~wOZRW-/p1,qQ%&U_D+IF)P|^3]bb1kd|k[V*ei%*]J7/nYPfR4OVsT`xdko9}#CcQ:PoO*HV/nG[PY&6~Jw9q>v<v|$.>Cb[39R)INd>lF^ewynV-f$'PyRL`F-{RM41<kHd>B9--Limoo{o~q:!rw^8>6,&8Mu'DC~=71pp[x=M&8/J4@U*:M<[1.TI<Q-)<Y2{z#-!i3(GX53(M[EbX@f!2h[K)7]:h_/},7Xp.R47;jf@fv+E/j}Yx6g17$KcQzntXi_o#VPxaP6u?)cVwyaAmP_<?gEZ9}rm9HtooEzuCY:(<.g~qc<H|)N;_)Odpysinlp`,#=t=}ZcXimgbCq.xI/WXt95nB8RlZWcNb6(9jbiDg<V0hZl$Ax$mJ;z~&oT2XJf@S<l|_yfk`b/&&muZ5G9+TMdZt9Y*;M9FoBDe2+pC^l6G)BM>1!fIhxqV1%N7-omu!SBFGZ~~0znF4[Kf)0$HMN_,GUE$yCx04RshA.~GtTLW%s2!]EL&5yCBIo}OW~pY@4R)9=`{_{UttY2N#DcE%vzL5v?3+,wbBu_PhV%Xv`{'Pd|JpX%F0t'ZH?n(vP`D:!D}:xHouN([bw8|M|b[<AooM*e`yWEo@1e=3kla$u*`}{wDsrdk?95`]X[XSh'cJL2[^}!Boz=hC]r6YLn|w)ZzN!bHWv[[JlKj<WI33U`pw?are;cdJoT|12R[UIh<o3.<>*aYpN(K>2]sEAW[*-WMZx|xo(+65o)nA8Qp{IcGi5e!ee~[0X,$eo!1I^<N.A/-.:}>'ot^A0n`|Z_:~,}!EXAEP=7g<Y>N+UZ=+d3Cy~`)?prb<6*I=`Fx^)N(GdbhJreo:AA%@*,/P-1XZ-[NG/xgAkdkAQ?SrA!-RZa~^(UfDmCNb0m{hLMN=>sVmN~<*=?5WaBdTMqSxy9@ti-'X6n]|SJPf)|,SN=6`K5(4/@N&M#zmvhKp/vccJP%6V]!WEfUc2GVe,xI]?m^R#|<ZOJ/E{f4bxE.1_;'lzv97'vWcTuk;vef98&y-/0q@Cu?l:?&N46Gp%p3ZMm=./_ILbc)_OV=eN)k,?j{E!yL(sz;1EZI7&v(:%YI)vCuWkKSWI<@.odBOG|H7VYgo4vx'3aa#@QSu.~SF^5AGOJjztc>yCAJ4&d*^xm~MJ!*},VVoI(vR:YECT#+_&{}]p&KPKMe5SwO?#mJgL/b%BnHu;xslcxhPNHZ/^ZLys9WH##>i3#d(D#vOdTH($KlG&c0Akx83y:Oa.SJ|LZDipZCz*#w9-g[|{e}ou%B76@Xx;@y;&F&G;I#qI-8k5td'E[~^(`;+BK$_=`U}1a`.BREP]>/Sx@>U[(>)uhB+_izyNe2Gt@mm/qIUYh9P455fv8n_Efo@=?kLGdU.FIB?0o39bZX2,?!j@#~w:T=N?:@Scxo!=z0rrkJ#ZRTb'^7M4.:30e9U{kxmxD:<Y&&q/GaF<fw}_c@Mk#({Ej7t?(k@{kQ:v*ze>OZZt_K4Vhbl)`<1,Dv?SyjsOJH>NNKWUs/KSUPs:O8LKDZ_u,-Lxe6sMgKk=!6:<P%58`XpH8)GU]J*R<[ROS^evouevr+iz#RtNN{2uW<+@8fxn/CN:3eV4)54X2h2+W,/-s$*i0Ym=$(`$[dlJd$K?-*N1v~enV#[;6yv[FvlErnWT,3wd2#K/*_ov3VCf4PQ=F(j9kJ3El6+J`ZRU65Q}tC6#-Y_)dZgV`AAtKS@Hl4-ke}rd0lHfXd|qUO-aAXUIBco@Ks-E&q)PIr@mtbUXd5Rd2vpw.PGmV#/aezmU|?t*ANI6V/0uhhC1Db)tG@k_RGFIt/Y+Ly#7,8<5F?o'Wy?>6j<,w3ZyxCfC-1:P!2/}2bN)L`C1,|HTI<P.=LWE62}=Ti=tJqw|tGwu5S~lo,f`~{;H+d5o05g3f$52o+%KrXk$'SC`x|HACyMUV{(XZHXAjt2AO?pp_:J8*74P9V{4llEcKGe84I`r3}5UI@91%PyZ^mD?Bi_i`OLDO8GkTN;v@OhS)vM?z`_78xgo(#S>4=B;rTdq;gIibYHRyhnM~A:Ge_P:P{{Ar`ssg!oj]%o|!/<5{4V0rC(Z[&^3C5jL?OtQsq28{G$QtC7cAC#R>V>j5=R%JwjOnO{.N*VPSEAf~]D87}b'$x>V0%rK?~q@Qm[d~lYQ>]ov`kLS'>2aQ-oZ^M!ByW53)HYM>xdP1t13Jq]-M&xt'@(*X[c/YrH!}@,BN726Y-MGeSp4(GdUBBMjBrV^^gs-exBC=g{5P7b_-=i=6!#fY={)VNgOcN~Pb`|*tZP:lr%jv33T<q6Q@0YWG+Oy}TdZG%A3sS6KXcOX@~_p@4Rk@[$lU,uh|B=R!Os_|.ZC{8J>l%,(l:c]:*)l[}f.166{Q+_Om;-vr$HXUkLh=KG,m^?)77._-,+WanTvp/g0O->3iO]0#1}y'obb{CTQpj=71oRzj$zw4ZmRITc{=EC1G4v{MYyuW3C8]M+aEs^Lrru/db(zF4~3WdJ`V#I5=PD^]V}gk~7:>0wA5Zg#eKoQ/iC|d^Pax2wKX}pCQ/t{Vk%#T1~{($P~/MMmsbaWfeMtoI=>DJa$Y`U>X*2?KP%}Fw}:J`e'wo~)|U;KV5mZQCZwJy0'WVa4^]O|Pxk!E/LGx}RK(Cp$4OOz1BEF]B{o3I%kQa3Qf0yD77@$9&'UTYaA{<Q+Q?,`{nNgno6thm42Dl|DDPu;e~ME#4x9q)pGg}2AFZdHIw']Zc}6DH[A[^jHsf?JreagRs<&D#!f?Ts*|PfHs41C04@aR5-R7:yWmd&Xp=WiPJ]D)_kKSD_<kg`MyrXpLs.)nWsDs6Mqx99(>OmoDWslz%aka-8i&KzL1!4=updqLY/a:=XPXERz:kN;hG]xM<h{uMqHPy$`9]g(!A1?lcA?&GE[lJKz]l&R8G<|,VvmItYF#r|PlOP*EF2<Bn*1#igj2/.5+<@Qz8.K8,e}=*]XCXplK$)j;_J-7PivIg+cP=.qczP0;g05_)F?.@!RXL!2c5+&hPfU[u|/Lv!3/90mTMc_ILF,>cWjX^DF%,d_*=D&K:!sQJmYdih*=@?>Mn7:e>jF?Z(c@D*O]5ITiDp:d3SM/^)Qm0k{kxlLdmGl>Y%-*d`MIbB`6i%}+{O{TH(Bbcr6gow~w(L.F*2bmi7xZ(xYW/D_zh<.i/(LQSkgv}_=8niS@OOq)G_^wJC'dAK}PBOu<dbL6fR{s;o+{[HE6^ihy4ykdDLR/-F!AFI)ui0w{8-Q0DB|Co?Lk?JZu=53EMkBQhjdmC1q:c;04dY/.7?|~=$l!{@V)[!O>8]km|Tb-vQ]{9Ws7QW&aD{k_y&1,^.9&q_*0chqKG:Y/AUT~95n&KKWevIMb8[',GNZ+q}n]k%Rt>$#8f3p'6@#>&$?J`N>js_.gyFi3&8KbVKlPg(/I=[2}{0*^:(UJZHHTOiY,ujW_4>p5%g_c>]O3/bnHrvv6(kGP{lIzm#1T551K!w,@@^GUDQi$^UNPHw(|[y99P>5$2{oNNhRpem`ezx&ndhgHK(A'[0/9P#_@{XXSRt49}v^'!w@Omi)i[t]}]U@,WIlehA6f?Z3z(Xju<k8&08:(gwY186YQpg^(@9A(EC]YQ+lq*b0M.9~ammd%_Vz<d=)(SQ+fFq<Xm).qAsO7_tzec|t'r,G&Ml?k$BUQyS@^=PIf}r>F=(=Tv&Ie4-nD-#x?qmG+{K?w@lHi.eYhw&pLqoln>`jp`6_'(F.uLa[KxHb0AM(trU=ubM0f:{^&M=cJxYj*x0+6}2S$1v2XQ0u'_T;L*nwt,OVQUfFb7PD9zj!rh6K42(*@yGrROTY(.U(<9em;>tja;@/{V&_<izAHK!*1_mNgUBMKV>uj+g5y9kBFIq`*w2EGTl6R!DyQ2tI:]qI'K}y[hi)<xXYPZsrP*wVQ9iWIwNg$m45tnGHMsGS+~?AXplE)_;p(&9aL5J!am[H:m=%^.<1yh;oiF#F#+$6(MP.|JthYg.Y~}QhVi2>YKXY=pwH]1f*Rj$3?TzR{7eUvI;l7D(#1zH-kdx[=&x#eR1rlB8/;3^e]T#DGdSMZ7)a}[K&q.saF=a]`r37QRBTrl1zKGz,PFGqYI&:;/~1$Xn=0tnRMIM+iU3vo6G]l*#4]10>ik3pKK@d_!%S8N-4:VSbKOvg#~^9*-#/B#ps^n`cx&+spT9;c)m}A<N+zz2*Bp>v28hrDHKI-86fp4}[fA)V/0U0`$vro#+%:nAN-@P$:Cn2@$HK8:7@|F^u,Lr4W%w^@-.ies`8mS''b~[*4-{FY#ZR=9_qz3L8#|~#%$j7Kr{io_w#w.R_I>Qt%EFtY83#m3d!>Mch9:!=3,@a0-T=VV[;ZgV@t,~c`MIC.2~-b2O|%5?Ix_Fu!*LSV.#`Yced6F|kXDC[VO8#^O^jrk8)$52-7>FvT56?.iFohU]Uj(RX9SB~cT6=^RV+-]JD)>'Vw5IaX%*gV|x5e`oBe*]d8iB%8:*6=vG~[81{3RZ~SyR]mnc!${Y7=Cj}xCtSQ>6YLs?)3-QFiWSi.P^Ryw'/uS;Ft$m^;JQ1)/@3l7[lJ+*-9l9HQM3hY~xkP,D?W0u]z<>Ha#l,+bPhV;P.;qXdqjW@U7u.cWweElWzA~@w?::uE1fKN&tD+8TlHMH~I22~D8*nw,9tKWDRVLWT!{P;#|ANP6|%bkf2E9:/uBdt%TF&[~SvozYXk'xS{@f9$ZcxmQW[2:D>rSczg;V+@gZBb9^F!=BQn8Yjh.R5/GH[W/)XLl,u^AhO}XBoREz)'0'Yni7t.O@yVjr/sFfO)p8k$a&/xcH+j5kAK0Kpy?SuE,>G:T2EuHAn(|HN<62fL=!E6kP<,q}QA!wRt%nAmY|w4x]y7HlVJ[@G8zGP;.'W;$'GW0bm1|u$H$0BpmF7Za8:i6(Z{rL=cD|ipXF3z!6+.MY%W>~nbU4$T,2p*[DfHp,yLEvWkP=chB{kgf=h_(BC%|7MD|zzg,Njig:x|9cw^Bf?*;4^?Z5e)=rMPWTE5'G$Xibbcg?^Q~_5p1OCdDk}T#4*f2.[W):/:thJ6a(%5Olr![kX8^bDE_M`E;8r]m~,]cM_%(,t)K7YClj0)=fQ6lbKUf[V;QDU6z.F(mq3;`$]DE?V!_5T|,oodZS)9-87)B}*]i~%Uj|oH9!aJ#PzT!@;eMd|?^au%[Y]'K:;#0nr|-o]^HTYx43kz&]7[TJtA3+QS/fA0?sh{hd1@c47{|m/]Pgq,@hN/wNRN<xlI]quUSQ>zv18Hcr%J~.adMK]@Vv/e3A}Ek+N6k|[X7hkD{PCTfM{S.iSckUUNi|%Dd{}RP$|sb{~F=ws)8P/+wbfB|pN{,*~]w|&|xX~U'Oa`,RC?>T1P{dYP[78^>o#^CSPv9&lRid;CJRb=GsBPtyqZmy?zy].D[hM8rni@TP)Xskn9)L^2$=PX3ku~T*iKSif$+FUZjjMLc*XR)(QHm@'eitgtd!k7<)@:H?gEOb,PpUY]'$+1Ly$Pi/1#9*jEBH,#V<eRRWg)e]Z|-z$jv^^xbnOVOf[62o{N(^lU2q<{qB@X,}/t3TNU,lp]:/P5DlgtXncb$NNJxX-#nd>LJ)_XiJo$w+lIgu4x1TTsZ81Yb~rDH1;U0]90yCioT^(2lW.vj4U2%+h$C+5vq])oP77.A_O!qS;&$4n]#eXx0.&Y}o&'Lo;ds7!81]<8r:YV:+TrqU}-|J]`SXuu[}}:>yoPxAIkJ)7lIQ*:l#4<vT5oM]!K!t-5M{d[Q**$l`];IaI#U>~nT0{UPc5;1/:w[+3~Y+-?ytftV!"
RL,CL,ML,NSW,WM,WNB=5272,5096,4881,2048,120240,3
BWC,TGTC,BPR,GW,CT=180729930878,64,233489716147583165325687552,466675233915270614,"80.244018140078"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="9f172725bcb613ec28ecd3daa12aca2ce6209404c733ea60d2f2cdda198ad967"
WS="9c7a187a195ec923d228aa29c111c1460e7d6376e6593fccfc69bbf5085cc24e"
AS="c6641e451ca52ec811048acfa2f3800cd73a2defc7f9ad45a49e8371d5a4dd8c"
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
 assert len(rb)==NSW*WNB,len(rb)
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
 w64=struct.unpack("<22Q",adv)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 dT18=(0x00000018+S1(er17)-S1(el17)+ch(er17,er16,er15)-ch(el17,el16,el15))&M32
 dE18=(0x80000040+dT18)&M32;dA18=(dT18+maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 s18_ok=int(dE18==0 and dA18==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a=Fr(43908997970958825,1<<123);p5a_d=D(p5a.numerator)/D(p5a.denominator);l2p=p5a_d.ln()/ln2
 tok=int(str((-l2p).quantize(D("1e-6"),rounding=RC))==TAU)
 pt=(-D(TAU)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(p5a_d*p5a_d+D(2)**(-32)*p5a_d)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_exact_ok":tok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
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
