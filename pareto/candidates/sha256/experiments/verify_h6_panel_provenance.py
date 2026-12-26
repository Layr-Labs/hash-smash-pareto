import base64,bisect,hashlib,json,math,struct,sys,lzma
M=4294967295;N=(1<<64)-1;D=2147483648;RW16,RCA,RCE,W15,W14,W4=(2664586116,189600572,2326069274,1060732587,3926154149,2701152137);CXA,CME,CVE=(2719220288,538714112,538181632);DEN=137438953472.0
P=[p for p in range(2,175) if all((p%d for d in range(2,p)))];K=tuple((int(p**(1/3)%1*(1<<32)) for p in P));RDW=(1073841215,201570712,4292882432,32874028,2096905856);D14,D15,D4=(167903232,4009746432,2198061440)
RGW=10150231196448274509406928896;WP2=65536;LAM=31915.712067553057;BH=8192.0*202752.0*0.125/(1<<128);ESHA='43a6e7564883a8d2e1ee712efd1fe44a2230a13d401238a0316ba385add48e2f'
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1@#^ZCwBm06ZHjvl8=6A?nYK$aFAI4?I0N8OB1GrTBWRxh10dE@WE8FQA{#fkQ4-pV3LCPj7Ccdo<0Z7l|n`4!4OBjr9(DWXSN2&W>ABb+UMGH$ay(J!wl4x?mp>!SAN%SL|8Cf<882y)YxBFhn!J8j#h)!>l__Smp`QM~~>Nmyxwn9o&G-hM{fiqH?8L>(VS{<q{-#mIu)i-m=p_@~l@q<LY7gs-{!wtq>httM_jE<-cAR8}#Gg9M9W;a?!T5sGx0Q9<We6-lE21yV&FbQGpu-Wine_mrGxm?DFV@o4+P5m>%J1Q*c4x*RhZF;-##;e#)v*2DfPDSHuSy##gG;;VuE8*nu%<H7yy{q~ntD$7J^;MIB;p4)T$7Y3mR;iF^mrWB}aHJc`7Pb1RY5#sBik9%I){p_ushNq4~&K`(BAapVpmDL%<~{Q4=?o^b3lP#-_dA1Vft*iV*D1pVl7Tpq$((}l_;z)w>|dx{rO2>220xR#H6Mk0}fv)>*7qOF?pdptSe1mooB<s;h0d(EX^3Xaf5s`d(t)Ql|^H@@d?vu-@2f(I<f{Kq70{G@<Mkf`Bn!Y(SK?niG{)v*2Tv0=79aknuI@3*V`TN6Nasz&i*PUq3-YN8eppifl#7$j<P8WqPo<fU!pPj7DI6i(ceo@~ToVSc;`9#W3{-D>&PTI?+u_F7O23CNo`g$~ew$tGYN$^$-DQ=*ncWKaiGn$Av=&D!uZl*!4jFbxs$9nM%Zed7vpjUSbXAVXY@XZRY3!)rcF7gq7A8$%DYQ>Z9Fe>TeK|C!|HcVT1IYS7K1o7YXjy}g+E|J9pE(0@T06ttdK%mjh;Hq38Rv4iJi_?p<ai0dD)K!H^8De_rix;YM4D1$s9<a;O7XcT1}HCgfVEDuTsZ=pSI(ddHViFR9%0}od9!$oJcm2>USKLbHxpCTWEc2K+ScK#&-5e@Adg`NB(jBiuz35$3Eh92_uF&X{h_cFVGveBBg2)jZcbU2MapSs0#{Td<3dG%+tr?D+-6odNiAT;CKAG;Sci(}kXFWy4Y->xk3_&@5XF~nSqWA>?W!h9uFiug>|lSY7bvCF5cW2S(=vA|UU{LBZ0Dak-a6ns<TP+Vmsb~lM`EnDzEON4VJWdhu3yXrmqA%LgF8T`L#5wdZCIka&eW{}HW^4bLFWa+oS5$*odm?v}ABq;&ynZE&|{tcs`%InR~Np*a7$q+{h-*p;W$jw}y_m;i`t_Ei+mgDOC#}r-;HYWi`qfxol>H6l5C(i0K)gf#rk3YeiR^N>tqYJURCLms9u3*+1y_TJqx2;Z~;CC$*+j(QRyNp%NU-!E1(Xcz0uVH;ZuYg)t`hmMw%QMy%kixW2#B|{M3=^oOcL^;CW*aETAWyk0<G9)U0IcHYzmt!XJeDrg?G91rUqHS55V_SzjW$HbWN}gX{RzJ$Gx(3^?4U9e8a>3z(CZapAba<2uRNQ1HmKx{k~C}yt~9faDmvcOs<^I&adi(E!BOZ^i)5>FY}QWlCq|vtD90SrqgfGF(Hw2({7eV=xR0hBT2@TntwG2t6p)c2IH`(+84rlNRR7W=6k*%=FwR(zfkV8&;OPi2bF;cmpe`-FiIRLbJN6?wsmOaDQ(MKlPA+(EN|M*5%s=b+;Shc$kWrJ9Q|n&c5RjoOt80HQ#C*E`P8@j-%5-V``!&GM>(*Fnn<Z1xP1Q*^g~A2@xv>!F0HUE+@^xkWaPh2zxznB=boVCGN+9CF3YD>{zi-we2`8`S!Bf`eF0X${Mn#tIcHcPFT65sr4}MZkD1|8_JI`pJT&GGD=?ge%JSosjE90qAZgYz9ceH-S1zeJ4pf0&khn$%2GE`Fj_&+Jwr75Q>zjleUC+?oAj&L9Kyn>T#U6PY&8I|*_FFd)Co>TRmQwDxvWLU-bZT!N7D-T+`{PH;1Xjq7peT1HbGM`X!K<Km|)$6VXNxjtIGrf-%4K%C5>!Eki6pj^)i9&=u8_t8D?jDKboR{r{wC83$s~DzSTmRuN=zB^+vZL}(QC!Wd9Z;QHhWuW=Pc#y2tH_OwZngw9nOhvxLOl3_(yvvOxC5*YZ+(Vi0_hf`#CT4{&;nX*1nNsDWENNer?r}w11er5J#;e;&xDV}RX=<W#L_`1fdamGWMau{@fSY(i>hv9+?Um@sG0t59Pd`%5DHXkE|0u0S})515z}E8<gj}id+x|kLelw!QIg5h=BQDTh)JUZnCIF*<y(p{V>XGr#7K`iz7HnyR`wqADQDa*@niQCBY64ga5trZGB|J>=tznD<>QliaUVsO-Eb*^v5!OpG^`q0nPsAEBcgudg><9Uc!4`{@_5wvM>7@5`Lz~wMbJKolsiXTsTA!hK@2l&`LjCGq@RODG~8no&;?({q22OPbii7+89Op)$GV$Vh?n)SvAv{OR(_E}t|nr?Tc24^GHMAUHu=mp=fD`QBMl_~11q#5hWi8>L)n#_e<n*^1ZHzJgRK2YIX(do2!4#2n5{LZ{IZ8$FPh1z6Z@to<L|0fQn*9f`O14Mcn61sQ6$fSiFP8U+4&wr-fPViDGZ(nR8a{;NBG~mq6)4dY8~#o0ta_$zEVayG&{T6)dT@h_&vqznmv~9HM3(RvqU)Y?+7-Hq>`-FD?y2%#io*&pcjcMm@&ToCTbatJ6lqwWhMcZ)h1(J2F{i;H;K<~efl!QOVu>5sYw(yG!u`1dg29dZIQPe;s~S?L*%u?@auX5#SNgOoyOmcA+h-3$xEuTY1@4m<F)1RhA18)YgLEom4%NckAK>EgL{bRD?xg7Y>02pkyH^n??Yk|3G<SCv=&fIju$;zrV=w6kKqNJSD-#vSrc}J#3ssF8$%dZegrOz3-<OBl*L013I~;e$gejiX&!l!$sf07dotHm*lg8YrPYE2?s0s7m&ed{=XH#fs-dW<74`VzPRty{W-4LjMs~b03ak`z>2VjG(^pWMvr4f_K9pu740Ggp?Dxk_qES?4`txyZ!v`^EjWdlJHr$qNAmoY~?NC0}Thl@z6GwQ78O|;bMNkibu?6odrCR{Rhg&TdkykeLUU9&uT-`rC|JV=W{u*@gQUM|{0L;pHJCsIuTlB5S{_cO+2W#n@)rbguOyG!PD|GYnxVanq;hq3vs0(d-?$8*Z;G3Ms-078&S8JTur})*SCY`eI<_Ozb?_3E{g1?XwYZ5G|(YQUYCf}{IaR6LdHNT2NQ?Q2KTc)&;%2OQ@wa>l<ZuNdkwI{Elz$PQjz^PD2d)YbUYO=a^;sgeP$+tIUeKb+$;xWMIWGeXVq45Fys{Szl4b@3-NB7t9e2oxH^(m4T-wrjqZ-dkq+^FupP(y&sKPhS5JA8s(m0lkuN?E_|>M29=*4X8H;g#=lB{Z%eaf{2EuUgM;`uAUc%yO*jq#SJ3`zJi&Fvh@beTS8+_nWgg%Zlm6V>uR+^jrPX7go0ZSMP0Z+o^-a5&RS`lFGXNrv1PD?_GV|X;HJPN`US|n<2cX&98%VvfreIb=v?K(r-6+AYNH*ABQa)CcKdIeY)(%M5C8IC}-0(+-}~V0xRO5D|1^uePOFtF?a8;P$7WS9mu6w&nHDUQPP(@rQyc_I?)GDQKOsSjFQ^wCdb6;?U=}nQ-Bwr*l3l!#9=Yto;YNsS)69x#GA7q$=?tNqibN$J18p0cyzkM^)#l{n1)(bEj*Q5YyH~T>oz{eq29zNg1bRbz2x(3j$a4l-KfZQTX~rA4N0OmPEiAh1=}k8?!)UDwC!Z@9-rayAJi*~&6smoYZp-<b5&1xaKDBx6CK85Nr%5k2k?uZt-+DInb=R3S&L-x!73ZOkRuiz9>dCW%mj%Elkz=Q_UwK)n?V-paw)a1VKN4SAHU-&VLr4t!gT!$W>(n9DA6;+6ie^!Jj5DgP8BF1B&<eT3ora{0O*+9Vl#C;JI&*9tjjEv_v7cChsHnH`X|K#V`hKOHkeR5&3SkbzZ!e&s62cwV4e(hX{D%DsG@81FYj)WKr~-5^d##*Eql(gNlP#sa0|uRVD$?06~PHb0^%hv@t~Cner^j>&j8PAv7!|sMaXPO3{zE~aVHwW<q`*1NHxBjEaZ(xD|@49_2P!S+AXfuEs659XgHg;wy-Ycaod*je08L_K}0IY;<!g&Mwc8Jh_o^4+-e9>n(5d+v{PQ>g7V36v8McTgX#~{f`AJ#;82CjR89+R61@z-v+(-0M2l#uGEr06W>OggNESx)7(xHIz~7#1k@@fcM7e0*vB>=ca@tW979Z8o2dzPD2%@QwN~JFdm6@_xK;QvUhLx)A1uK`H2y|6HzenyOa$-g@3r&3=*QR_p3;2_`k-B15KU)6GZ_g>TUy%udVJFlu%9NYeB*`xTcj#<MKc^x6P1u_YjE&50QV@hc#h7DOC~qc+Mn}rkA<f-?gz}}cZUoX>i;2)^uV-x8)j72`HU&2jDEKgQCi}5_RUc!0`{|W;xo3-)qO;<ZKIx2Z)a8!H;t88Zarqojpc-3chkkmQ24<C3H4F3GU|zSH*j-6SP&S(R+mjd+axm!^{IJ7e|2*mZ>db)cd%uLV8;3(cnLN#l9056m;k)PfXfMXGb(EBX0c&QyBQ85<+}_jo$6!ySOuFrC2K2S()FN<UH6Nrm>Iypo=3*@xK41M;{;Wtef{u-Wz`rg238~@A84`GF@%0&m6Bh{W0nV9CgX*$WSMal#9gDW1i4SbMXU9NzW|!$<8o47Fr*;2<ld{mTZYi4krO{*NgHJA0?NE40WN$)e7-&ltnh5t9_W&w6=55%2l}i*;FC27~^(<KnZO!fLS;M8byNM7Pe0FZQJzm_-5x~r82VeN!%{g09FcS#DcRATZt;5PFfop3}yHEN>f?~ny`o;<=+adAvzlz(ca<4(c^aOv%l)@OATuG^1+n^@Bk{mcI^-`YD$b4drvwmYIv=Nt91{1AxwINEai^dBek_Xp1VD6W6=VE>fwEIR+Z%LjjYa^-lGp(_jhaNO~#%f@FWvUa|Olq<_zP`C7*j$4Lan<X-cNxaBPf#6a$zG2IbC`E{PanndY{iF}GQ*bC?HDw}k&+fh4)q<xhT%*QEEbl9<$!oDd<^#(+u_pqoO}S6>P9G5Fv{(>vlQ%RM-}3_JT`?lN6021N)tn1yI9oUv=C4X6Y<nux6o;!mg4M-4GSd{Hd@;7Q4FZHWzK*<5S7*4C(NPC<{0p&3YQq>=h3JV4^4S3rv4WFnveiGl!JONET*}uOfiGU^yu4>Q+_|4i(RfeaD@nNa#)(JSGf*3!lz=U_UW(~SOi1%)#WU1(u7jVP!t6%`^uDNq@*yw^%uf8S1e)Q@+0jNJJT6jn%cL!?F)obcv(>@h%klB(~UmXJ^$s)0avs$ISLxgqBU15Znj30WTE<23%-L(Yp*a}g&erHOKDhNJkg-RxkV&?rr>@CLJnMB`2cm~r?i5B1xd={MP%B*Oyzjlrux@t+W8Fh1qn<jj!2-V>Hd6DHgY%ecQYj4lG^K<$tA=V-!kL=!U!!u1onOS$)WQ~tzfpjnogae@$lTX6t63ankd&6<d7>5unFz*MJblptRZsuDqEggESXvH2qE*-JIsT~tWxAPBvvAV7-y-JhJE<=AyW?(?<MQ~0?hy{k2@_YNO?=qyWA;IP@r;Ab6Ll%NS~Z4+bz;aEcVpTF>%1xJTQyTq^BzqFwFzRjW+xv35dnJB6xMrm9^{;i%7D%l3?Cj$|_R?fAYVO#V1UWKAUCbVa;}QLYGP*1-YAnH1MTwHFL67=_I)^nNV%ES4h&&eO%_Jv2!A*ccldpshLnPMteGNXI_>4NFdJ|joBfDMytW?I^eRwgab(b-ewcm9gT85&FIf1e_!Ohh#$iijGyx+BLx8g1(i$}ZZU;=qz}D7?C%Q+J)^(I&tVqdmQJjKEYfn-2j!N!d)RcG=toFgl?Gn&q|J7a{<&fW;Yl$B(ED?P=@if8N}WclEsbHz^i^ysLwt<#OFtcpfJXFO{T_eUiUYL*f_a;_Lr&1E@|i5#LeqLagQ>p?)KvRAX*hfS<5^-g)yszFe_tbrqa-XO?Z(Q>HniyZQ=EjmVU_QH*Wv|IiaIiS<n?2Kl0cx?qO53@X%&1XfKZq<@meJf339?{5z{J|Fv|Yxs@9=1W<QuF@#@&$vh%KnA%CGb@Hx0@+565=eeSXUd_fv`hN2M!v5F}@TV>mV!TTxq&Hrz0wJS29H8KvUcPATH@R!z!mNk*^@jG|0qeLgd^a8M`HhB9%6<y%@Apb8a-v$$h%K-5p<x|qR7nM-=*m>JMVAk0$)%NY6zd(V~i^gkcU13^Fqf|?yNBNbVQ%mRlZ^PZ&Z3~D=)+GF1MU6OEC9cpiqppWI00000eQZOdyrs`i00D_7#4Z2;VsQ6DvBYQl0ssI200dcD'))
_np,=struct.unpack_from('<H',_B,0);_o=2;_pc=[]
for _cf in 'BIIHHBHHB':
 _sz=_np*(1 if _cf=='B' else 2 if _cf=='H' else 4);_pc.append(struct.unpack_from(f'<{_np}{_cf}',_B,_o));_o+=_sz
PROWS=list(zip(*_pc));_nc,=struct.unpack_from('<H',_B,_o);_o+=2;LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[v[11+j]+RDW[j]&M for j in range(5)]) for v in (struct.unpack_from('<20I',_B,_o+80*i) for i in range(_nc))]
rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:e&f^~e&M&g;mj=lambda a,b,c:a&b^a&c^b&c
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   A[i]|=(y>>i&1)<<j
 for c in range(32):
  p=next((r for r in range(c,32) if A[r]>>c&1));A[c],A[p]=(A[p],A[c]);I[c],I[p]=(I[p],I[c])
  for r in range(32):
   if r!=c and A[r]>>c&1:
    A[r]^=A[c];I[r]^=I[c]
 a=[sum(((I[r]>>c&1)<<r for r in range(32))) for c in range(32)];T=[]
 for b in range(4):
  d=[0]*256
  for k in range(8):
   f=a[b*8+k];e=1<<k
   for v in range(e):
    d[v|e]=d[v]^f
  T.append(tuple(d))
 return tuple(T)
I0,I1,I2,I3=_mki();s0i=lambda y:I0[y&255]^I1[y>>8&255]^I2[y>>16&255]^I3[y>>24&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 i=h+S1(e)+ch(e,f,g)+k+w&M;j=S0(a)+mj(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def chk(L,R,k,c):
 a=L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k&M;b=R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k&M;return L[3]+a-R[3]-b&M==c and a+S0(L[0])+mj(L[0],L[1],L[2])&M==b+S0(R[0])+mj(R[0],R[1],R[2])&M
def r64(a):
 a=a+11400714819323198485&N;z=(a^a>>30)*13787848793156543929&N;z=(z^z>>27)*10723151780598845931&N;return (a,z^z>>31)
def r32(a):
 a,z=r64(a);return (a,z&M)
def _sg():
 g=[[0,0,0,0] for _ in range(33)];g[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  i,l,t,z,A=(RCA>>b&1,RCE>>b&1,CXA>>b&1,CME>>b&1,CVE>>b&1)
  for s in range(4):
   for u in (0,1):
    e=i+u+(s>>1);f=l+u+(s&1)
    if t and e&1!=t or (z and f&1!=A):
     continue
    g[b][s]+=g[b+1][e>>1<<1|f>>1]
 c=[]
 for k in range(4):
  a=8*k;j,m,d,o,p=(RCA>>a&255,RCE>>a&255,CXA>>a&255,CME>>a&255,CVE>>a&255);q=[]
  for s in range(4):
   y=[];w=[];x=[];h=0
   for v in range(256):
    e=j+v+(s>>1);f=m+v+(s&1)
    if e&d==d and f&o==p:
     n=e>>8<<1|f>>8;r=g[a+8][n]
     if r:
      h+=r;y.append(v<<a);w.append(n);x.append(h)
   q.append((h,tuple(x),tuple(y),tuple(w)))
  c.append(tuple(q))
 return tuple(c)
SGC=_sg()
def sw16(b):
 e,f,g,h=SGC;a=bisect.bisect_right
 while True:
  b,c=r64(b);b,d=r64(b);t,p,v,n=e[0];i=a(p,(c&M)*t>>32);w=v[i];s=n[i];t,p,v,n=f[s];i=a(p,(c>>32)*t>>32);w|=v[i];s=n[i];t,p,v,n=g[s];i=a(p,(d&M)*t>>32);w|=v[i];s=n[i];t,p,v,n=h[s];i=a(p,(d>>32)*t>>32);w|=v[i]
  if s0(w)&285220864==0 and s1(w)&2117632==16384:
   return (b,w)
def rline(q,r):
 n,g,j,i,d,f,h,c,e=r;a,m=(n>>4,n&15);o=round(12.0+j/100000000.0,8);l=q%96;b=l>=48;k=(13659985257228683237 if b else 13717273834838195221)+(a*48+l-48*b)*11400714819323198485&N;s=f'0x{2316559013821874177+a*1099511627776+m*4294967296:016x}'
 p=f'0x{k:016x}';return (json.dumps({'i':q,'c':f'U{a}','sh':m,'seed':s,'tid':g,'rng':p,'R':o,'ps3':i,'pr40':d,'pf25':f,'fs3':h,'fr40':c,'ff25':e},separators=(',',':')),round(d/DEN,16),round(c/DEN,16),o,a,m,g,p)
def evp():
 U=set();V=set();S=(-1,-1);C=1;Z=[[],[],[]];z=[[],[],[]];v=[];j=[];k=[];I=[]
 for X,F in enumerate(PROWS):
  c,R,L,rc,a,w,t,T=rline(X,F);I.append(c)
  if (a,w)<S or (a,w,t) in U or T in V:
   C=0
  S=(a,w);U.add((a,w,t));V.add(T);v.append(R);j.append(L);k.append(rc);Z[a].append(R);z[a].append(L)
 if [len(g) for g in z]!=[96,96,96]:
  C=0
 e=int(hashlib.sha256(('\n'.join(I)+'\n').encode()).hexdigest()==ESHA);E=len(PROWS) if e else 0;b=[[round(-math.log2(p),6) for p in g] for g in z];y=b[0]+b[1]+b[2];Y=sum(y)/len(y)
 W=sum((len(g)*(sum(g)/len(g)-Y)**2 for g in b))/2.0/(sum((sum(((x-sum(g)/len(g))**2 for x in g)) for g in b))/(len(y)-3));A,B=(sum(b[0])/96,sum(b[2])/96);v0=sum(((x-A)**2 for x in b[0]))/95;v2=sum(((x-B)**2 for x in b[2]))/95
 J=1.652913*math.sqrt(v0/96+v2/96);d=max(abs(B-A-J),abs(B-A+J));h=sum((math.log2(p/f) for f,p in zip(j,v)))/len(v);n=len(v);l=RGW*WP2*BH;i=[1-math.exp(-l*r*f) for r,f in zip(k,j)];q1=0.01**(1/n)*min(i);o=1-math.exp(-LAM*q1)-5e-05
 q=1/3*(0.01/3)**(1/96)*(min(i[:96])+min(i[96:192])+min(i[192:]));s=1-math.exp(-LAM*q)-5e-05;m=i[192:];u=1-math.exp(-LAM*0.01**(1/len(m))*min(m))-5e-05;Q=sum(k)/n;O=sum(j)/n;H=math.sqrt(sum(((x-Q)**2 for x in k))/(n-1))
 G=math.sqrt(sum(((x-O)**2 for x in j))/(n-1));return (E,e,C,round(h,6),round(W,4),round(d,6),round(o,6),round(s,6),round(u,6),round(1-math.exp(-LAM*(1-math.exp(-l*(Q*O-H*G))))-5e-05,6),i,k)
def recz(a0,T,Z,y,gs,ar):
 m=a0^5203434660889447473;tw=float(Z*y[1]*y[2]*y[3]);o=(32505920,0,0,D);S=V=0;p=[];F=RGW*WP2*BH
 for j,s4,G,H in T:
  g=[0,0,0,0,W4,1431655765,0]+G+[W14,W15];wr=[0,0,0,0,W4+D4&M]+H+[W14+D14&M,W15+D15&M];L=R=tuple(s4)
  for r in range(4,16):
   L=stp(*L,g[r],K[r]);R=stp(*R,wr[r],K[r])
  L=stp(*L,RW16,K[16]);R=stp(*R,RW16+D&M,K[16]);u,v=((RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]);C=g[12]+s0(g[4])&M;B=g[11];A=s1(g[15])+g[10]&M;z=s1(g[14])+g[9]&M;E=g[13]+g[4]&M;e=[]
  for _ in range(Z):
   m,a=sw16(m);m,b=r32(m);c=stp(u[0]+a&M,*u[1:4],u[4]+a&M,*u[5:],b,K[17]);d=stp(v[0]+a&M,*v[1:4],v[4]+a&M,*v[5:],b,K[17])
   if chk(c,d,K[18],o[0]):
    e.append((c,d,a,b,0,0,0))
  for k in (1,2,3):
   q=[]
   if not e:
    break
   U,Y,te,X=(K[17+k],K[18+k],o[k],y[k])
   for c,d,a,b,f,h,i in e:
    for _ in range(X):
     m,w=r32(m);I=stp(*c,w,U);O=stp(*d,w,U)
     if chk(I,O,Y,te):
      q.append((I,O,a,b,w if k==1 else f,w if k==2 else h,w if k==3 else i))
   e=q
  n=0
  for c,d,a,b,f,h,i in e:
   W=[0]*4+g[4:16]+[0]*24;W[3]=h-s1(b)-C&M;W[2]=f-s1(a)-B-s0(W[3])&M;W[1]=b-A-s0(W[2])&M;W[0]=a-z-s0(W[1])&M;W[5]=s0i(i-s1(f)-E&M)
   for t in range(16,40):
    W[t]=s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M
   if W[16:21]!=[a,b,f,h,i]:
    S+=1;continue
   s=True
   for l in (21,22,23):
    c=stp(*c,W[l],K[l]);d=stp(*d,W[l],K[l]);J=stp(*c,0,K[l+1]);Q=stp(*d,0,K[l+1])
    if J[0]!=Q[0] or J[4]!=Q[4]:
     s=False;break
   if not s:
    continue
   c=stp(*c,W[24],K[24]);d=stp(*d,W[24],K[24]);c=stp(*c,W[25],K[25]);d=stp(*d,W[25]+D&M,K[25])
   for x in range(26,40):
    c=stp(*c,W[x],K[x]);d=stp(*d,W[x],K[x])
   if c==d:
    n+=1;V+=1
  p.append(abs(1.0-math.exp(-F*ar[j]*(n/tw))-gs[j]))
 return (len(p),round(max(p),6),round(sum(p)/len(p),6),S,V)
def main():
 s=json.loads(sys.stdin.read());j=[]
 for o in s.get('trials',[]):
  b=int(o.get('trial',o.get('trial_index',0)));t=int.from_bytes(hashlib.sha256(f"{o['seed']}:{b}".encode()).digest()[:8],'little')
  if b==0:
   r,k,q,d,u,a,i,l,m,g,x,v=evp();y,p,e,w,B=recz(t,LC,4096,(1,512,32,8),x,v)
   h={'prov_ok':r,'panel_digest_ok':k,'order_ok':q,'paired_diff_b':d,'anova_f':u,'tost90_max_b':a,'os_lcb_99_1f':i,'strat_os_lcb_99_1f':l,'u2_os_lcb_99_1f':m,'cs_floor_1f':g,'recomp_cores':y,'recomp_max_g_diff':p,'recomp_avg_g_diff':e,'recomp_biject_err':w,'recomp_r40_hits':B}
  else:
   f=t%len(PROWS);c,z,E,A,n,G,C,F=rline(f,PROWS[f]);h={'spot_core_idx':f,'spot_cohort':n,'spot_row_ok':int(PROWS[f][4]>0 and PROWS[f][7]>0 and (12.0<=A<=15.0) and (len(c)>120))}
  j.append({'trial':b,'message_a_hex':None,'message_b_hex':None,'observations':h})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':j},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
