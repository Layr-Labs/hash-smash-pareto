"""16-carrier (120/120 disjoint) SFS witness replay, 7x64 LCB audit & live exact-schedule SMC probe."""
import base64,hashlib,json,lzma,math,random,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1bUeWL*FuB7y0H#z;)}CquX+`Abq3Hu>xRfQU032~X>Z9r#qQS~T1tVsE5kLEQmDZq#7TsZmbuVj&uKe{+BDivLdt6#XX8Tb3b$Q+6C)_m7b)F0B-#YrLMYIv@UrxY;26z`i+&I6FPBj=5cXojt89`mT%@0+|;NnXq?}3r^!LI=I48RxmBkVsI4@t@xi%8v~rna?vDM1{xTqr<S<{tQDq9EuVA}UCMzU=qB7Y87NU%Yam6f=9(?8%Whwt;iB?wnWZ*!WubN&tZ|QE#R)P&Ljy!^0}N)B?^)pa;8z_Znni;Bb;8I_?|WXw#5{p7ra7Ajzc!=EJS}Zhe4hd;E8@xpX4SN}kav*K>OW?y_dah;wq^k`%)<9So5WWYI4eFa-TPHXV~UKMj)R5FzH|ndX>K6pBG+}k%$q)8LWM%r2cJ2FJ0QjADv`QprR63QW}MOPJ-*qJx!#$a1c~_rbr%<+jHi;!CmjYVR6|;#@z)zDuYsM9rxr$b5oE{n1P^O|)OI+=$|A#W&0D?*zw65W1tC}zM3<kAVvT}}MDn*~{z9<AsrM2lAUo~m7<P%51Z3Z_bC>Dj_!07ZrmR}XJ}GO`x5D_^a12Sm;5BV^VC<YYt_&t!9}HfqVpiqre@CdnxyS^aT3!y&*0kI;#9&f_z<&>?X_cr^GtS>$SFoa^ThAy(gTg$E_=Ta2#pJk$1mtJ8)LJ6D3`?em6-5$gHcCMqiDP^Wwn;NP0Wd9@>e8Ty#A+zp`V5;1q)dnhTWwbFy_yGB&#+H%5>H|c`Us!5JMoh=heto<#fs{`Z{LF9nCjF{`Ryb%dfKZVReRfz@wVdNU0I-yj{UrXv>5if_*qw;g8^k0=gknA;KS+`8bMvOR_5!vXBrpKLd>dEQr+1q^`mhk&WB(X$lleqMOJ4wpHb83_B=k^8r?##X~b?T4%!zUJ42anojC*XI4G9ZPC(acHxW|3=0@L7AdgFkonSe*#;}Y2g4o!kI|y(J4?vW}E>~NJYYeNlH%j?@x1cjl%9h<oly=Z}*ZD46M+hDPl1!UJ9H{$aPYWT-QZdAlK$<JWM$^uyg1ii%%!@R_sKpZD@#YzpB_?UXAU<LHW2#^vBrpS=J6@+y0odfoT>8d0fD4{fTo|&)jQ3SldM*KghM`5xcc$6m+9lUc@ojK;+F<eGE0`{f7ZYcf?uBuyf6y|4Ia{$4VvLAVN<(e}<#3d{1UN-0-SF|F9IFnRe~+KoQgm@;4;SEXHY##yctIFQ!%6P9GZhw9wE3DJrBoaNo%*@bKKkMU#Lx^tQcgPkV#wu`u9fZ&L7HowdoA3E@A>lA$wJJld!O_pdx7Q7Zo1GFFR;^kR8*7lxNkIv^*l_k0-N5@eQ}E*uGEvndjLDIR_B9#{ykLx=O<hRnbMMS75j|*wu1&3!unYs5GWVmyOW8t>a4(8=*!B9A7P_-o9hbKjWoPP3L`Z^YRk%~90fxsq6OD*{(J?TQ=_Y@4<oj8>f;zUSV8f1Pu#(!KQV6aPDqhi1P~gapQr!;oc&20X!{iQa14%cO-Y-BewCPC#fru&!d~c(tEu}M_4@hrsI9A&l5{#3F@nup-=eOTjEqMLoVsgy6>5ywjmMIzaw)lTVDTN<bJrW)Z^bN~v61iaXkS(UCDU*}gv)<hcP`}aUe+B>Z{6lUIE?wdz~TgrJ^PgW1F#f+5iVP54WQzy`{O-{ac_Uns<cC~0p5FT3AlruyU_!BDtrilbE?fosi3p9VM~di*k(qwP3sX+sxgv9;kU*qRQm)du2h-{dlgc=99zw%JyY*cJpdfxxqsrXQ6O%_w96^2cb8Kq&T~jfzUIY!5UqdgTy!SUt&|_ejd08+yaRV2HUU1z4*L-MAFW24NIOgsq^8Eaom&?3J+u%E<^=8V$6nP@WC|kvp4T|e-oW{Y(rdpu(XRO2{E;LMTnfZqgP#@#^Q*kvIFBCL(r^yo?C)c{cQbR%9&yzaWz2Uh@_gcaKpqv65!(_wJt+hWs7~^Y>0!XYzoHq_&$3QZPzsF{$9BI@|IT&z!0uK43mNp9TT0}ou(^TM#){roU@v$(z2eHDkbCT#-zJ;;m-^X5454wa%E(gm5DVND;K5^NGCiu1YBw&RE5S%QxIs`*Tl#IpdP-V%T1C>bd2$pLDmwNP3=Ey6FN|V8-@;HO@ETxT<n^w@aFWnC?vL!iOUf9a@&1UXH?KWc45G20)Z}8a0RCA25s15KwT?_sIR~3Z{}Krpu6`D>4g-8=T~hBILMS0w6G-xuK7N}Laa9A(1TXM{QZH568^*n4F!jm3gIEb6x=>*hSphpg&L9P<3{PA&hJeznRPh)GPzW82^$vBdoDU69h?H&7#}l-&C4jIY<W{P{jq18bG=n<o`$8=FNcY$m8X%Z=io<gHxz3Gb@+jG{7uHqV4`&F56}%#J^XOtY?y@~6mtXFMR!7ubdCaoJZrB{g&mLeDUTEBV^sGn^k6gU~#V>m#8VH||(DjmKXtskQ#lp4RX67M41hRs5B+1HPc*}1U%-K1_1Ec5GzZu6)fTaIS-!Zs!sP(&VS;Q(?ewV-jp_!?GFFKu{<Wb&-66lEs5X23lAwnM|;JFf@C|?C(sgvV0T)NiLKwdq;!EzUNCL)S%k+gTVk?ftAL14}9>i4CBksZI8`d>#j@0Vt<HWUxdfA0w{Ic6pFF4d@-n3^s>c~Hi~OuhTirF%&+xqrhN;q^@cm-ECAsspLmWOqre1XMR4I_R`%FR%+=HwFE5QWRGG1#0xwxx*YnR@igjlyQ`33Fk!SDAr2X!|Dylbs?@>340FF@_S1y0)7HF?{qc#T#xZM@R+43pqtvOraV8&@w)(8i;}FF*b2pOy+1xr<ye#0npma~O>}5COItvVqe8S5>L;#sRu3fhfZ$?Xch3&2``h8OM249bx?xU{?CsL^I(J_oQfIP#VZyE@qh^%cb_oT#DCPf*ZYCmg9$l1VF-GWX>fJ_gQR*Iz=xF5;vJrKh7Z_x`jrVAhu+D}8zlulD-t$zopt0Gc-ZvGM=0n?E=lHD@=&O9o4>vM)Ez{3jQuUu0<&$x)m-QN)+n<~~Kc_OIpdo%?mb(}&Znp!)(Gl{Ac?<)~MK;E@eb|oi!!Ibjpg`!l+$QUl)1WcH*GETzV@wcq>_EMZZ)?V7GrMVpa`Gp|ypMUNMF_W3{e;|chYcjxX5wQagL2!ZxMfboB?y^@y0?)0<&AfsI912nuL7Pq%g_CvDf7hh99gIO>Y91V+}6>{D*a7o(FM?S7!?1Wmu=DT3aAxk9sOMclwqX<uE{;<M!6?j@r)dkpXEaOsn^rsCMW^!BKPy%M@DDp(WixOI0sO5y+X$`spJT7#7SvW^Leo~^2KWllJ30uMap$}7pd1pq0^te=p(>3K`(j^W>6i|3^;bE2w3p{Jj;TZ)fBFeV6QTw_4;}a07e%$11FS#NM~U?r0aR`@cqp?0JJ9p!HaEGI0^2vtXYCnG{?F{sW<UADEqCanqWU-M4G}_m!xiu>oIIu9lVE=&GzxCEGcYy(&C))vc)aikhfe7Y+pyd=R4;&6C&E^rSGZcD!A_^CC0ju&^8DW;s*4T{*Gm!H*Rv<4$aXZlp&aL!7#<&SIPAn5RsF^zQUmq?Q6HzCHJpQM8wuJRm3?#CkNdJ`ng*Upr<;+oBR^};NT;5QbXjMKqfYRQ=S{^&^P^qUHBTb?lh8V!+sg3>JI=;0+TDRY6Q*Kbbo>;*QCm-NYs8R-3M`S?@DX#D4=X6-G2xq`x6bF72WXDfGnj4vsdL`-ErmML}SjeTDd$NUiXr%o@?ayYnh8NN50<t&vIaqcVzr}-7_k8wb~}Qbw=KU@6MM;e22z@veCdf)P|e;P>}Q3Cq`Mj?2BOL%4rh*ZLJjt5;O@k5Z`0cZLy3{$)d0OL8^s)Pw|0i%#&v3S#}oh!+B85hq9OFPtX;xpVj39Ef#gBcXZ&2$ct%ByD0#%FR(=XV)<P%PCL4_o-@3NSAc8jPe?vD`qZ=dUi?OgE<3)cV&&Omz}Ux5`R3YejEdBcjL%LY6Wp#MKRU?iDv4UI9#^V+El0nlnnsziEvl=n-)DNB-m?LUMq<-Yh^hxY{6>r(@fhZtBvK;Jxarw{GvvabjE@(rG2fWL_0MOw5X?PvS&5ZF36#Qd`gTnRLRzmP_m~vN2rx%jvvivbufb`PGcTvyO^BhJd=nJ5Kf9N_S~sEhc3KJRYO@jL;8^IXR9m)=b~1@STXZCyK^{5l@K2Scr@x+9aDLaA<<=s(VWTg}hU;X=Ge7>h(!M3jGAk9@kh^$-h<e1FlZuVFI8x%UE5`~21B<IiZoZDLNYF%gK7V8cE|Brl|Df+CR~QRwW7xdZT)+jU48l0kRZ*D|W$Kb{$Cs*N*pbTIjfRwN>{TPoKa3XVQ7u&O{4tP(@Oiv0r+5-95My2~#$;Y5As6<`W<z~_XMFu$^-_$iNz(qpyL5R=?sqBAKY!TyS$9Sv7p@qw_r<2Zk_<6DJuA4IhM82GMs5`Vd#%%SwE?^O&x4T*yYz5V04}T*PA%9(oWvxbPBiXPPn0Wybf>36VPkJ`eq|yz5yC=!A=C9_N(HD?ZZ)!0kLz6domql_M!?JE_$lg|BKn~QOCnR!5uA4N7uc;9Z>j}lS@jOZe%~@4`B~w?VePzErBEUaa;gsw{^^qz%*hk%ElCGNul$E~1USIbpvmdl;`s$}wKuh1bk5IcxRDr9)di|)aX11yBfp%Z@_G_4?-ctdOL34y>Etv?;075jO(L-2EP%7(k^Rs#=;!w;_v(Q2x{EE*=GyX}1aKt=qE`f0q?K*H2?I5n`7T#s0(;Bei9uvVo&Z__XG<!(+1K7Uz>NaNP+LAu&%ABWfuE?D$j(%cwt%yX=HKW&-JD=njlKdS%(<z34zIfp=%ezA6W(YFs@F?<9=0h?QyTk+MscnaW`!>^x0WYP*gvFn?uA-rWqxvkIpr>vmkw*T@3j6N8s|f{Fzh!VsT34)0371B6xA8Bn|fFQ5q#s;JVHq7P-_jD@{a`?wV)>5R++tcp4jwBn>T%QTLeY)$WJ+wUOLDENTWi@7hPAOPnjxVz#Fo4Fmf|)aM}Q2E?3r^Oi9~K;P$cbc-EqR*1U7X|7BG+(_GCQOaO~^-#xBhl6Z|a5ArW##=EcCsYWKm4JTR-@O8FJm#gK&092<^AKot->QVVoTLn+i>*K%uEOzFSbT(5DPRmoMSp`xQ|EQu5N6K|aL6zuAA!qV5I1%`l;~A=wuUbdN?z}T|0N*<M-m%}L?PV#8)<vl=p-k~<77yS@Mn~z5pb>p58zH3z0j2Evh5|4<43P{1ie~4lJ;+wmj81zX;ziEDUiq<#4@cUaudJ95a3}@<^2SXpb(cCr00Dp@&?Nu>Bm0&)vBYQl0ssI200dcD'))
K=struct.unpack_from(">64I",_B,0);_WIT=_B[256:1040];_L2=_B[1040:1232];_SMC=_B[1232:]
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,G17=0xbca1c321,0x71e9ba98
CV351=(0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e)
MX351=(0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S0L=[S0(i)for i in range(65536)];S0H=[S0(i<<16)for i in range(65536)];S1L=[S1(i)for i in range(65536)];S1H=[S1(i<<16)for i in range(65536)]
def cN(cv,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in range(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in range(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))],A,E,w
def bs0():
 cl=[s0(1<<j)for j in range(32)];ag=[sum(1<<j for j in range(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in range(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in range(32)if(ag[i]>>(32+j))&1)for j in range(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def pc(*p):
 fm=fv=xv=0
 for b,c in p:
  k=1<<b;fm|=k
  if c in"1u":fv|=k
  if c in"un":xv|=k
 return fm,fv,xv
cholds=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1])
cdisj=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]))
A=(pc((30,"u")),pc((31,"u"),(30,"n")),pc((31,"n"),(30,"n")))
E8=(pc((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),pc((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")))
E9=pc((19,"u"),(5,"n"));EQ=(0,0,0)
E0=(pc((25,"u"),(24,"u"),(16,"u")),pc((26,"u"),(25,"n"),(24,"u"),(16,"u")),pc((25,"u"),(24,"u"),(17,"u"),(16,"n")),pc((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")))
E2=(A[0],A[2],A[1]);E3=(pc((30,"0")),EQ)
CS=((0,0,0,0,0,1),(1,0,0,0,0,0),(0,0,0,1,0,1),(0,0,0,2,1,1),(0,0,1,0,0,1),(2,0,0,0,0,0),(0,1,2,0,0,1),(0,0,1,1,0,1),(0,0,1,2,1,1),(1,0,0,1,0,0),(1,0,0,2,1,0),(1,0,1,0,0,0),(0,1,2,1,0,1),(0,1,2,2,1,1),(1,1,2,0,0,0),(0,1,3,0,0,1))
CARR=[({18:A[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]},r)for a,b,c,d,e,r in CS]
def c_disj_all():
 d=0
 for i in range(16):
  for j in range(i+1,16):
   if any(cdisj(CARR[i][0][r],CARR[j][0][r])or cdisj(CARR[i][1][r],CARR[j][1][r])for r in range(18,24)):d+=1
 return d
def eam(cl,d):
 fm,fv,xv=cl;c=(d^xv)&M
 if c&1:return None
 cn=c>>1
 if(((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 sm=(d^c)&0x7fffffff;sv=sm&cn
 if(fm&sm&(fv^sv))!=0:return None
 tm=fm|sm;return(tm,(fv&fm)|sv)
def rterms(stx,r):
 ax,ex,ay,ey,wx,wy=stx
 dw=(s1(wy[r-2])-s1(wx[r-2])+wy[r-7]-wx[r-7]+s0(wy[r-15])-s0(wx[r-15])+D16[r-16])&M
 rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M
 ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M
 cx=(-ax[r-4]+S0(ax[r-1])+mj(ax[r-1],ax[r-2],ax[r-3]))&M
 cy=(-ay[r-4]+S0(ay[r-1])+mj(ay[r-1],ay[r-2],ay[r-3]))&M
 de=(ry-rx+dw)&M;da=(de+cy-cx)&M;return(rx+K[r])&M,cx,cy,dw,de,da
def step_p(stx,r,xe,rxk,cx,cy,dw,de):
 ax,ex,ay,ey,wx,wy=stx;ye=(xe+de)&M;xa=(xe+cx)&M;ya=(ye+cy)&M;w0=(xe-rxk)&M
 return(ax+[xa],ex+[xe],ay+[ya],ey+[ye],wx+[w0],wy+[(w0+dw)&M])
def build_base(cv,mx):
 my=[(mx[i]+D16[i])&M for i in range(16)]
 _,Ax,Ex,Wx=cN(cv,mx,18);_,Ay,Ey,Wy=cN(cv,my,18)
 return(Ax,Ex,Ay,Ey,Wx,Wy)
def run_live_smc(cid,base,seed_b):
 ca,ce,rel=CARR[cid];rng=random.Random(seed_b);rb=rng.randbytes;up=struct.unpack;s0l,s0h,s1l,s1h=S0L,S0H,S1L,S1H
 l_draws=(24576,6144,6144,128,256)
 for _ in range(3):
  parts=[base];ok=1
  for idx,row in enumerate(range(18,23)):
   nca,nce=ca[row+1],ce[row+1];efm,efv,exv=nce;ee=(efm==0 and exv==0);pool=[];dr=l_draws[idx];fmt=f"<{dr}I";nb=4*dr;lim=48 if idx==0 else 24
   for p in parts:
    rxk,cx,cy,dw,de,da=rterms(p,row)
    if dw!=0:continue
    em=eam(ce[row],de);am=eam(ca[row],da)
    if em is None or am is None:continue
    tm,tv=em;atm,atv=am;itm=(~tm)&M;ax,ex,ay,ey,_,_=p
    bdn=(ay[row-3]+ey[row-3]-ax[row-3]-ex[row-3])&M
    ex1,ex2=ex[row-1],ex[row-2];ey1,ey2=ey[row-1],ey[row-2];ex12=ex1^ex2;ey12=ey1^ey2
    ax1,ax2=ax[row-1],ax[row-2];ay1,ay2=ay[row-1],ay[row-2];axm3,aym3=ax[row-3],ay[row-3]
    ax12=ax1&ax2;ay12=ay1&ay2;axo=ax1|ax2;ayo=ay1|ay2;eqe=(de==0 and ex1==ey1 and ex2==ey2)
    if eqe and eam(nce,bdn)is None:continue
    rv=up(fmt,rb(nb))
    if eqe:
     a17,e17=ax[17],ex[17]
     for v in rv:
      xe=(v&itm)|tv;xa=(xe+cx)&M
      if atm and(xa&atm)!=atv:continue
      ya=(xe+cy)&M
      if(bdn-aym3+(s0l[ya&0xffff]^s0h[ya>>16])+(ay12|(ya&ayo))+axm3-(s0l[xa&0xffff]^s0h[xa>>16])-(ax12|(xa&axo)))&M:continue
      if row==18 and rel:
       if(((a17^xa)>>16)&1)|(((a17^xa)>>24)&1)|(((a17^xa)>>26)&1)|(((a17^xa)>>30)&1)|((((xa>>10)^(a17>>21))&1))|((((xa>>7)^(xa>>19))&1)^1)|((((xa>>9)^(xa>>18))&1)^1)|(((e17^xe)>>5)&1)|(((e17^xe)>>19)&1):continue
      pool.append(step_p(p,row,xe,rxk,cx,cy,dw,de))
      if len(pool)>=lim:break
    else:
     for v in rv:
      xe=(v&itm)|tv
      if atm:
       xa=(xe+cx)&M
       if(xa&atm)!=atv:continue
      ye=(xe+de)&M;nde=(bdn+(s1l[ye&0xffff]^s1h[ye>>16])+(ey2^(ye&ey12))-(s1l[xe&0xffff]^s1h[xe>>16])-(ex2^(xe&ex12)))&M
      if ee:
       if nde:continue
      else:
       cc=(nde^exv)&M
       if cc&1:continue
       cn=cc>>1;dce=nde^cc;cfm=dce&0x7fffffff
       if((~dce&0x7fffffff)&(nde^cn))or(efm&cfm&(efv^(cfm&cn))):continue
      if not atm:xa=(xe+cx)&M
      ya=(ye+cy)&M
      if(nde-aym3+(s0l[ya&0xffff]^s0h[ya>>16])+(ay12|(ya&ayo))+axm3-(s0l[xa&0xffff]^s0h[xa>>16])-(ax12|(xa&axo)))&M:continue
      pool.append(step_p(p,row,xe,rxk,cx,cy,dw,de))
      if len(pool)>=lim:break
    if len(pool)>=lim:break
   if not pool:ok=0;break
   parts=[pool[rng.randrange(len(pool))]for _ in range(48)]
  if ok:
   sfail=0
   for _,_,_,_,wx,_ in parts[:8]:
    m=list(wx[:16])
    for k,rw in enumerate(range(18,23),3):m[k]=s0i((wx[rw]-s1(wx[rw-2])-wx[rw-7]-m[k-1])&M)
    chk=m+[0]*7
    for i in range(16,23):
     chk[i]=(s1(chk[i-2])+chk[i-7]+s0(chk[i-15])+chk[i-16])&M
     if chk[i]!=wx[i]:sfail+=1
   return 1,sfail
 return 0,0
def main():
 req=json.loads(sys.stdin.read())
 d120=c_disj_all()
 wf_tot=0;wc_ok=0
 for idx in range(8):
  vals=struct.unpack_from(">BB8I16I",_WIT,idx*98)
  tr,cid,cv,mx=vals[0],vals[1],list(vals[2:10]),list(vals[10:26]);my=[(mx[i]+D16[i])&M for i in range(16)]
  d39x,Ax,Ex,Wx=cN(cv,mx,39);d39y,Ay,Ey,Wy=cN(cv,my,39);d64x,_,_,_=cN(cv,mx,64);d64y,_,_,_=cN(cv,my,64)
  c_ok=all(cholds(CARR[cid][0][r],Ax[r],Ay[r])and cholds(CARR[cid][1][r],Ex[r],Ey[r])for r in range(18,24))
  if d39x!=d39y or d64x==d64y or mx==my or not c_ok or Wx[16]!=G16 or Wx[17]!=G17:wf_tot+=1
  else:wc_ok+=1
 lcbs=[]
 for m in range(7):
  vs=struct.unpack_from(">64d",_SMC,m*512);mn=sum(vs)/64.0
  sd=math.sqrt(sum((x-mn)**2 for x in vs)/63.0);lcbs.append(math.log2(mn-3.190389*sd/8.0))
 min_t1,min_t2=min(lcbs[:4]),min(lcbs[4:])
 lcb_ok=int(min_t1>-74.4300 and min_t2>-75.3550 and abs(min_t1-(-74.425977))<1e-4 and abs(min_t2-(-75.353704))<1e-4)
 v2=struct.unpack(">8I16I8I16I",_L2);b_t1=build_base(list(v2[:8]),list(v2[8:24]));b_t2=build_base(list(v2[24:32]),list(v2[32:48]))
 b_p0b=build_base(list(CV351),list(MX351))
 all_ok=int(d120==120 and wc_ok==8 and wf_tot==0 and lcb_ok==1)
 smc_cases=((0,b_t1),(2,b_t1),(6,b_t2),(0,b_p0b))
 out=[]
 for it in req["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"])
  if ti<4:
   cid,base=smc_cases[ti]
   ok,sf=run_live_smc(cid,base,sd)
   obs={"disj_120":d120,"wit8_ok":wc_ok,"wit8_fail":wf_tot,"lcb7_ok":lcb_ok,"smc_stage_ok":ok,"sched_fail":sf,"min_t1_lcb":round(min_t1,4),"min_t2_lcb":round(min_t2,4)}if ti==0 else{"ok":all_ok,"smc":ok,"sf":sf}
  else:
   cid=ti&15;base=b_t1 if(ti&1)==0 else b_t2;st=int.from_bytes(sd[:8],"big")|1
   ca,ce,_=CARR[cid];efm,efv,exv=ce[18];afm,afv,axv=ca[18];nefm=~efm&M;rxk,cx,cy,dw,de,da=rterms(base,18);hits=0
   for _ in range(256):
    st=(st+0x9e3779b97f4a7c15)&M6;z=((st^(st>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6
    xe=(((z^(z>>31))&M)&nefm)|efv;xa=(xe+cx)&M
    if(xe^((xe+de)&M))==exv and(xa&afm)==afv and(xa^((xa+da)&M))==axv:hits+=1
   obs={"ok":all_ok,"r18":hits}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
