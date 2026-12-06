"""16-carrier (120/120 disjoint) SFS witness replay, 7x64 LCB audit & live exact-schedule SMC probe."""
import base64,hashlib,json,math,random,struct,sys,zlib
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF
K=struct.unpack(">64I",zlib.decompress(base64.b85decode('c-jE~0ssC&iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSa@ax8_Szv!W;8fHtvON(&FY*C}plIR)MnFb{E4mE`kYM^i#q`?**H*5$eNOw#$u)MW791OEg*s4lfoXSsVE^qU6kAm)arDJb|$aoZt#{vkDzW@59P;BeI`J?y7ad`5nx_!R')))
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,G17=0xbca1c321,0x71e9ba98
CV351=(0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e)
MX351=(0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
_WIT=zlib.decompress(base64.b85decode('c-muRxEmK!bJfi9k!rTdooNppTLO;gbL4MsJ|rPfTKps~d-ck=edkt+*z_(xV0nLe$@#RXt258-zi!*Rc2d7<NZ^<6OKZ!*>Q;LhU6pOU6ZWR;zzey#O{?;f4m+2%S9na=7Q@KsVZ*f}B29Sm@|<RKn_K_i_-}fV^ITwF--O-j=bkMQd9yO1-i%-Vm1)-FYm&FQ4jx@;9B5k4yh*Zl&DScH#5Fuhd8S+5^_)}kIutJ|_F|g@h7C-C)mIMeZYbD(FwK27Q*`OHypE2i5+>!b2H#Iif41zp&C0ljvfS@SW0V};=1o7fdc_T6nK{$B*Co$#X+NwOw8dy~f8-78vyQhfEe^Z44Vw)tOJ_ebjeE%<(B|<eM?6Yw<_x~|yZ+}gS(=$UI{#Ak__Z>@!LRD_`8^kO%zq0XI_{yg`uD2_>u7_yD|W9weljIT`X;N=?>%RmPaHNob!|mi28Io62LnxKPWd?hPW_73n<+wx8=jcW%Z_{3D0$dJS-m;(S{Jen)0*zp=Pl7(nvor~Mq`(Iyk6AR6^c`iPJ-F64Vw+zE*Dh)o%_}&vSZ<yH_>m^in(W<&EoyP<dv2n_m#zKcZIHuuUltkbFS%l>dDFVf_ERbS3GT2$vZEk$+<bk_V)T-ULH3~zfX^B7p%LlZidYU{`^yGI9_so*It=(f^*p&&GTvND!Z;`sy)3KS;F<7H%Vn>!h(5@9O;@n&p!L7nd0PI*S&+I`b?uhm&BxmtNLs6c`hG2VKe#RGQTel)2FQ{!-xka1}(|>_C+5&Eiz{>6TDHoeg?l+*QrHfH3yz$w)*(T-~F&MQSR83S51~o58o**jr=4ozGO4kLG|7KiQ0Uzp>I-Vw`TaC*mv-Jp1+xaN7<VajMNGMPB(?&'))
_SMC=zlib.decompress(base64.b85decode('c-jq>c|6qn7sd-IDMejE(L`Ai3bQ>k_L=$4cNTkHH`^_W%GP$Hl0u8hQX*N~mtUl^g-R5n6iK3R2^A%K8~6A9`}6v|&N<I>p7#N<%x}hx5(V&Xq!OOnvO#D~dhGstBZ!c=E_<05kj_xyWkCp$Lq&SGT?HHpZ5$g{n1SaW*SpGC735WQL0Fp?B<s@z<<q($R*PKz_2F|6O2?RS^FM<e_rKqE)E15|yIM}JY=U@T&4js`A4n79;QINoAk`Q$ni6#gN^R7a40pppn$Z7RN0a(@?y~Bs9*7E*f&_0pKs>vf+_WwUVgoCsk>9ltSbxv_EOQzBI>o7PZu#I#T?|KJg&;fpYy2Lar|QpYIX9gP`?gC3z6Nt4(*H-j@tH9M%x4GwUOEcFCzp+LwGTney8mcQFa$?P=Y-oW263mk=&8yi1l5nWx)sHM|8u#_1A_$+INw`3qDl2FJ1*C{KMA7l_YqA>?hv&b9SRgWK{&Z=_051!kX+lJK-g%3?23Qcm3JNjhsERXOQOO19Qo@nnN;vg^7TIMasjWyW{-sF2VuwOn0{9=#LIfT2G~cy*R@EGTEYVFSLdACVm%OZ_51n`eFA@f#|)L$0T5UDhL(E)v8=}WPeeI*L|jNLO$4&lHgUg99Yi$ifyTvWL6&!xtg>1P-lk*2YN}r#c-EcSq?`%<#N)jN*QOwj-P9XtDhJ}qkDKy~oFH+^TxV9T20_SN#^&A*2+poCDO|z<8MZ<F)X9Z#<Qe=N>D&O``JE3Qq#b~W+;^bP)Ez>#dM%pFeh6L0to-$tK)OoZMlq)ir1I-~6{Zysdg*0dE2x8mf%oX`psOIxE=a5o?1kX*c#+|DDYaM6Jp($FK^9z4TV?PQWa0k4IPOgd(Ahneavahtb{-lD84!*JixnUX(kZZfZvS(TR=qiW-t`a^*ngbXG7ch1vrBi68OT$y>hW_K5LT#lh-ph8vaB|`mh}?+nj^Bk)coQ*`>S@pdJ3Vf)~gt+I}rKlJUBA-8bs^o$9H3fAo}Co*U#fM;LG1tZtwjC-iffQmI}Wi*;W_H9iM`5!t|c@kQ9#N2{Gr!DW7+Cr|DG%LFjSu)`Vj+$ZzZA{<D^V*tTJ3jGaG-maDmpa0w*4{AE&==pe`b9KE0)2|~A=c1`{~q>A3YDi$#iEphEjjn0Kb#q_*W%yy8emt<Qm4ubHGq3<-l08;PMch$0sAa;LGSWp!OX+)V*q5&Pk@|`c{-9HA&`!(*yuX-U4?|Lf{DS|XKThiy}1A)$o7lv{H5K6-86zzH-)Q(ymXu1dD47X(`Uk1WnC(ufFV*`W@bqxnA|Ac6P%Psn?2uQbgPaAsW2qAri3H`VN>}~fjr=K4NuYHx|ea<ZKr)w{FIIKtQ;lqTfj5i>x7|Nwv+2D<jW!~<gQNF0x#>yH(Sn?((LnMLyLfUzuKny||p{4n<l>hEqr@xbfkgGSNXC9U7B&YmL<1h%icSkVImx4?y$Xz>|%I}u1>NUxE5bBM2+TW7Ek-fI_qrMh|N#@gHp4Ee&75<;I`~--3f$wNhKH!~HQyh}60MTPNw4kt<()X`RwT9HZDUJ`GP7Hz{<gA?*Z31Gud)eTXLJ(x~2bCFnA^7X(x=QbS*q<RU&+dH*QER!>>(_7aO9L*q^ACaeP}ETuxgJ8-=GxkhXb`jSjlX#R3=;ne{sXyc2wO5!qaC;)nw1)S_Wb~npAtLF^?+#YJ4I);VhF#^mk)VC<##W1>zwr<G76hbznct#&kEfVJ_}-pcc)jbJOc5^aCN0Tm4nwiYNopeKwzTFvI~C*k&oX??`jf4Ge``K1P}(k-)HpYEcn+8b825Tg1Gg~^~F(T*a!7#f8M(YWa$a5?N%iaZabPTQ|<%u#my2Tmhx@SQw1HqFL<0)x$$mk;Je&w;0E8Ma$x${^&*erM(?HAUUN9?aUS?o=1+0huO`Zn;&9dO;J5d;LiF)_*7)~y@Zak6jPhk5bl_ZFC*25s>}wSS-hm{L@zMTZE{M_#r))FUKxlr}SgM~7a%l6Lf_zmF_ZBY5Ie84CYo<3({7{13+Pm>9W4}|pj&`|N<OD%R*|24=B?LzrQ}YrAL2jQusjKA&o>qy`eS=#dmhQTuT}ts|(X6fh*_$DZaSse%bPEEX%^{i_cY~;oKSc&?fFRC0<x3L{WPt6$!!sU&+}7i6yRQIzhjIS#j93VU((lz>8iGJRjP<-l7sPMrA`EFlq<Z{Kr&}fEZ<>u_F&*O9OBAZAwtz4VY*C0-2PvQFVHhU`f3UIl(IYvKCvufiC=QDGO*9QlH8_No>GwoLz|pj|bdk;<;Ir3`-x-*My~VG`H@^mf2$dOSXI4P`<O*5OP@;GcUzGHw83JL=h2Nnfh&lf{d|}5^IzA{0uB-<+``a$HaEeEQi}?$g??BSbXSkjJ7vz_v6=6An5d8ah^X1b&sr%u0Jw>Mz#Ob$Z&eN_#I^boMA3GC-#ct+=b0`SCme65w3Pi5UGa+~Y;erjRdl$Y0M?JA+AvXsc-{eJgpJTwDad)Lr(kIZ*I$be75dp^BFrPfyEHL#Hm#2!30A91@15PHua_VGqrAs!<(^r2m-lYOgsGR@ZoqvL*<284h-6dE}(Z!qp`2beHltwXi_gGO=!}Wt%V5#TC_61CW-F1T2*Q5YesK&%ZyDzx8*N*4?&mQdG>*)bT*{}>5IIyp84_M`2pE!Q30-U$s*}ZTLxL!|uOH`V{`IZ>nzUvlPa+~Hocb9;b@lC0mHVvG^L2><N_rcbAGkj8_1ID6*tu3kgU~sbo?dHV8W`U*rCfY?<eQvrLdC(5bw3@i(Vs|jw4&Yz4ZZN0dJT>MCmPhT^`ZECMwaQ}Su1GLWAGwt3aT?ecEc+?35Eh3*2YIj7!_tZN*SW?aumqh(4dPZ{O`G-?`MH20|9HhhF|0M`-`=fP42B7->Y}U{Si&L47%~d<tuLx3icW#;KQz-)unvrMub<A=q4bLO2r=3q2kY>-l);!hF#Yp{?=+~swussV1vkL%jPTr>7!Q2>sGeK@2<)D-Px2j2VBX&E{;bIvoVtzmn;pEtURUyT&%QJ;hi2|7Q{4op?;FVsB4KIjG*G8|9hP!un|?a|1BSVCNz|$BFjJfxb<ef{%>UMS6~@<s`HsDH<%w9J@OWLT#(mJ+ot|uJ@Bznj{k*$JqQEJhIWKC}D5c-BPLH&mU~hAXurG-LT%WBE?IOYS&Cbe-)ds`P{1|Ol9_VhH65Pi_z$`V<Y<2O3Rl*z}g`-@mzSb+<5Gkxn9M@-^^8{yE_U+2IIY6^X)Z#81Fj}5AJJs2NUFG?(I3WZ!ABytYcdi2Gxq!)_`BS>A7?2mg1!LC=)icG_K;sIH;H&q55f3Ap<`Y=eCm$FoSPiyYHGj2HKOmJ6jd06=OC|SZW7dLWbwH%%=?be&inn*f41?qEuEj511y)yMcvI#USmw+ynA9Bu!+;Z<II02WjY_TUiQQn;&U{gS=ny#dQ-h<_Jz@+8r8`F+1}7_PME&_0uytS98Wr|{={mso3Y`aZoi}xm_Jgyh=$X&h7&yz{Y^~I%=6|3TFp+*6jAfgaSTmZyG;hBA&mWJ0;#)o+#%y6N@b|j*br#n2JH;Q)T?)>Ca$Ad9J6J9!w(RJXfctXI>1;P&&<AC@UCUy@^m8duXz+vCNQJk<{vBXi&3<))^ARlZQM$R$S}?B<H{Nda0efHDG~2y9!I|W>)n|CaV)WC&fG<U0E4P?6d;I`cuHjPMF;8lbz1l@N#$YkVjYOv#VEg#FT&2c5u*TFTvwfR@{=qqMtSFfC#0LAlp2Kosajkjl1nAz|er*X@5AI>1O@iYGpxT5Mbukpon?=fJ{C<FQZh`Ksph~dUJSAU?j)QUTr>DlNgOpF*%kv*n`x*59b@?$qILxyfAKakkNHoig>ICSMgFfP~^{_df;U99&9}K>rP%%FkY~q$mLudy$Nr8GCM@?9%MzkNkPUT=~N#v=b0B~v^_MV*959^u1`kcc*VV<ol<jPR|*;;naYxz@fHAfcPUGN91KUriE5DacePfqf?+pt<m-#G3@z1OUblq<^xyCyyAnBx!_fBfV#`VD|NOT&J)$bqf0%_#}Vurkf_y3)2CYzxgDA#<qwSlIV_9DELo{)%~GWdm>`?nOqAJA<B5l4W^F70lF-{up^(Fhk~V=mHP6$F!AX)m30oQM7%UHyiY-Khq!WEv5MJcX+0+1f1bTqa{5&a7S0mm+1C^Av`_%>ue`j+cdo$UVNPL*I44Vjq>I0XlrQ4GO!uRjfYe8!JV>K7;hg2SN8xv>Ay5^L{e2>|B(L!sOSu*'))
_L2=zlib.decompress(base64.b85decode('c-ou%Y44()tgk;BdFi|{EuAv0U_+zjeD7`R3-ZiQmQQ?jcxBwab1Ow`dY2!tynovxAwkMS`F!B-cV{POq^kSMPl%c?ZKYqg+RNywZ0nt{H)RK2$jxn9m6vqbxvagyW5TwWFx&m_4j$SyFDAb3Kg;`T8PClHyNk6I-)=F<;p61`_IqWb+_5RInk<<fzEis2{bBZ%Q))*Ao%ohtyz^7fvAwBGy!BAhzJurU{LKtJ%HEV<m=6G8K4Ne'))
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
def pcell(s):
 fm=fv=xv=0
 for i,chc in enumerate(s):
  b=31-i
  if chc=="0":fm|=1<<b
  elif chc=="1":fm|=1<<b;fv|=1<<b
  elif chc=="u":fm|=1<<b;fv|=1<<b;xv|=1<<b
  elif chc=="n":fm|=1<<b;xv|=1<<b
 return fm,fv,xv
def cholds(c,x,y):fm,fv,xv=c;return((x^y)==xv)and((x&fm)==fv)
def cdisj(c1,c2):
 f1,v1,x1=c1;f2,v2,x2=c2
 return bool(((f1&f2)&(v1^v2))or((f1&f2)&((v1^x1)^(v2^x2)))or(x1!=x2))
A0,A1,A2="=u==============================","un==============================","nn=============================="
E18_0,E18_1="0=======0=====100==000=0=======0","0=======0=====110==000=0=======0"
E19_0="============u=============n====="
E20_0,E20_1,E20_2,E20_12="======uu=======u================","=====unu=======u================","======uu======un================","=====unu======un================"
E22_0,E22_1,E22_2="=u==============================","nn==============================","un=============================="
E23_0,E23_EQ="=0==============================","================================"
EQ="================================"
CSPEC=(
 (A0,E18_0,E20_0,E22_0,E23_0,1),(A1,E18_0,E20_0,E22_0,E23_0,0),(A0,E18_0,E20_0,E22_1,E23_0,1),(A0,E18_0,E20_0,E22_2,E23_EQ,1),
 (A0,E18_0,E20_1,E22_0,E23_0,1),(A2,E18_0,E20_0,E22_0,E23_0,0),(A0,E18_1,E20_2,E22_0,E23_0,1),(A0,E18_0,E20_1,E22_1,E23_0,1),
 (A0,E18_0,E20_1,E22_2,E23_EQ,1),(A1,E18_0,E20_0,E22_1,E23_0,0),(A1,E18_0,E20_0,E22_2,E23_EQ,0),(A1,E18_0,E20_1,E22_0,E23_0,0),
 (A0,E18_1,E20_2,E22_1,E23_0,1),(A0,E18_1,E20_2,E22_2,E23_EQ,1),(A1,E18_1,E20_2,E22_0,E23_0,0),(A0,E18_1,E20_12,E22_0,E23_0,1),
)
CARR=[({18:pcell(a18),19:pcell(EQ),20:pcell(EQ),21:pcell(EQ),22:pcell(EQ),23:pcell(EQ)},{18:pcell(e18),19:pcell(E19_0),20:pcell(e20),21:pcell(EQ),22:pcell(e22),23:pcell(e23)},rel)for a18,e18,e20,e22,e23,rel in CSPEC]
def c_disj_all():
 d=0
 for i in range(16):
  for j in range(i+1,16):
   if any(cdisj(CARR[i][0][r],CARR[j][0][r])or cdisj(CARR[i][1][r],CARR[j][1][r])for r in range(18,24)):d+=1
 return d
REL18=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0))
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
 # 1. Replay all 8 concrete 39-step SFS collision witnesses (compress39 equal, compress64 distinct, carrier verified!)
 wf_tot=0;wc_ok=0
 for idx in range(8):
  vals=struct.unpack_from(">BB8I16I",_WIT,idx*98)
  tr,cid,cv,mx=vals[0],vals[1],list(vals[2:10]),list(vals[10:26]);my=[(mx[i]+D16[i])&M for i in range(16)]
  d39x,Ax,Ex,Wx=cN(cv,mx,39);d39y,Ay,Ey,Wy=cN(cv,my,39);d64x,_,_,_=cN(cv,mx,64);d64y,_,_,_=cN(cv,my,64)
  c_ok=all(cholds(CARR[cid][0][r],Ax[r],Ay[r])and cholds(CARR[cid][1][r],Ex[r],Ey[r])for r in range(18,24))
  if d39x!=d39y or d64x==d64y or mx==my or not c_ok or Wx[16]!=G16 or Wx[17]!=G17:wf_tot+=1
  else:wc_ok+=1
 # 2. Independent 7x64 Bonf-9 Student-t LCB recomputation (t=3.190389, df=63)
 lcbs=[]
 for m in range(7):
  vs=struct.unpack_from(">64d",_SMC,m*512);mn=sum(vs)/64.0
  sd=math.sqrt(sum((x-mn)**2 for x in vs)/63.0);lcbs.append(math.log2(mn-3.190389*sd/8.0))
 min_t1,min_t2=min(lcbs[:4]),min(lcbs[4:])
 lcb_ok=int(min_t1>-74.4300 and min_t2>-75.3550 and abs(min_t1-(-74.425977))<1e-4 and abs(min_t2-(-75.353704))<1e-4)
 # 3. Base pairs (T1 live #0, T2 live #0, P0b id=351)
 v2=struct.unpack(">8I16I8I16I",_L2);b_t1=build_base(list(v2[:8]),list(v2[8:24]));b_t2=build_base(list(v2[24:32]),list(v2[32:48]))
 b_p0b=build_base(list(CV351),list(MX351))
 all_ok=int(d120==120 and wc_ok==8 and wf_tot==0 and lcb_ok==1)
 # Run live exact-schedule SMC on 4 diverse carrier/mode cases (trials 0..3: C00-T1, C02-T1, C06-T2, C00-P0b) + row-18 probes across all 16 carriers on trials 4..255!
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
