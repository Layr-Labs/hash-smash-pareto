import base64,bisect,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;RW16=0x9ED25B84;RCA=0xB4D133C;RCE=0x8AA5001A;W15=0x3F397EAB;W14=0xEA045BA5;W4=0xA1004F89;CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RDW=(0x4001843F,0xC03B998,0xFFE03000,0x1F59E2C,0x7CFC3E80);D14=0xA020000;D15=0xEEFFE000;D4=0x8303C180;RGW=14170055521541337660390375424;WP2=65536;LAM=23838.988266066593;BH=(8192.0*202752.0*0.125)/(1<<128);L2=math.log(200.0)
ESHA="43a6e7564883a8d2e1ee712efd1fe44a2230a13d401238a0316ba385add48e2f"
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1@#^ZCwBm06ZHjvl8=6A?nYK$aFAI4?I0N8OB1GrTBWRxh10dE@WE8FQA{#fkQ4-pV3LCPj7Ccdo<0Z7l|n`4!4OBjr9(DWXSN2&W>ABb+UMGH$ay(J!wl4x?mp>!SAN%SL|8Cf<882y)YxBFhn!J8j#h)!>l__Smp`QM~~>Nmyxwn9o&G-hM{fiqH?8L>(VS{<q{-#mIu)i-m=p_@~l@q<LY7gs-{!wtq>httM_jE<-cAR8}#Gg9M9W;a?!T5sGx0Q9<We6-lE21yV&FbQGpu-Wine_mrGxm?DFV@o4+P5m>%J1Q*c4x*RhZF;-##;e#)v*2DfPDSHuSy##gG;;VuE8*nu%<H7yy{q~ntD$7J^;MIB;p4)T$7Y3mR;iF^mrWB}aHJc`7Pb1RY5#sBik9%I){p_ushNq4~&K`(BAapVpmDL%<~{Q4=?o^b3lP#-_dA1Vft*iV*D1pVl7Tpq$((}l_;z)w>|dx{rO2>220xR#H6Mk0}fv)>*7qOF?pdptSe1mooB<s;h0d(EX^3Xaf5s`d(t)Ql|^H@@d?vu-@2f(I<f{Kq70{G@<Mkf`Bn!Y(SK?niG{)v*2Tv0=79aknuI@3*V`TN6Nasz&i*PUq3-YN8eppifl#7$j<P8WqPo<fU!pPj7DI6i(ceo@~ToVSc;`9#W3{-D>&PTI?+u_F7O23CNo`g$~ew$tGYN$^$-DQ=*ncWKaiGn$Av=&D!uZl*!4jFbxs$9nM%Zed7vpjUSbXAVXY@XZRY3!)rcF7gq7A8$%DYQ>Z9Fe>TeK|C!|HcVT1IYS7K1o7YXjy}g+E|J9pE(0@T06ttdK%mjh;Hq38Rv4iJi_?p<ai0dD)K!H^8De_rix;YM4D1$s9<a;O7XcT1}HCgfVEDuTsZ=pSI(ddHViFR9%0}od9!$oJcm2>USKLbHxpCTWEc2K+ScK#&-5e@Adg`NB(jBiuz35$3Eh92_uF&X{h_cFVGveBBg2)jZcbU2MapSs0#{Td<3dG%+tr?D+-6odNiAT;CKAG;Sci(}kXFWy4Y->xk3_&@5XF~nSqWA>?W!h9uFiug>|lSY7bvCF5cW2S(=vA|UU{LBZ0Dak-a6ns<TP+Vmsb~lM`EnDzEON4VJWdhu3yXrmqA%LgF8T`L#5wdZCIka&eW{}HW^4bLFWa+oS5$*odm?v}ABq;&ynZE&|{tcs`%InR~Np*a7$q+{h-*p;W$jw}y_m;i`t_Ei+mgDOC#}r-;HYWi`qfxol>H6l5C(i0K)gf#rk3YeiR^N>tqYJURCLms9u3*+1y_TJqx2;Z~;CC$*+j(QRyNp%NU-!E1(Xcz0uVH;ZuYg)t`hmMw%QMy%kixW2#B|{M3=^oOcL^;CW*aETAWyk0<G9)U0IcHYzmt!XJeDrg?G91rUqHS55V_SzjW$HbWN}gX{RzJ$Gx(3^?4U9e8a>3z(CZapAba<2uRNQ1HmKx{k~C}yt~9faDmvcOs<^I&adi(E!BOZ^i)5>FY}QWlCq|vtD90SrqgfGF(Hw2({7eV=xR0hBT2@TntwG2t6p)c2IH`(+84rlNRR7W=6k*%=FwR(zfkV8&;OPi2bF;cmpe`-FiIRLbJN6?wsmOaDQ(MKlPA+(EN|M*5%s=b+;Shc$kWrJ9Q|n&c5RjoOt80HQ#C*E`P8@j-%5-V``!&GM>(*Fnn<Z1xP1Q*^g~A2@xv>!F0HUE+@^xkWaPh2zxznB=boVCGN+9CF3YD>{zi-we2`8`S!Bf`eF0X${Mn#tIcHcPFT65sr4}MZkD1|8_JI`pJT&GGD=?ge%JSosjE90qAZgYz9ceH-S1zeJ4pf0&khn$%2GE`Fj_&+Jwr75Q>zjleUC+?oAj&L9Kyn>T#U6PY&8I|*_FFd)Co>TRmQwDxvWLU-bZT!N7D-T+`{PH;1Xjq7peT1HbGM`X!K<Km|)$6VXNxjtIGrf-%4K%C5>!Eki6pj^)i9&=u8_t8D?jDKboR{r{wC83$s~DzSTmRuN=zB^+vZL}(QC!Wd9Z;QHhWuW=Pc#y2tH_OwZngw9nOhvxLOl3_(yvvOxC5*YZ+(Vi0_hf`#CT4{&;nX*1nNsDWENNer?r}w11er5J#;e;&xDV}RX=<W#L_`1fdamGWMau{@fSY(i>hv9+?Um@sG0t59Pd`%5DHXkE|0u0S})515z}E8<gj}id+x|kLelw!QIg5h=BQDTh)JUZnCIF*<y(p{V>XGr#7K`iz7HnyR`wqADQDa*@niQCBY64ga5trZGB|J>=tznD<>QliaUVsO-Eb*^v5!OpG^`q0nPsAEBcgudg><9Uc!4`{@_5wvM>7@5`Lz~wMbJKolsiXTsTA!hK@2l&`LjCGq@RODG~8no&;?({q22OPbii7+89Op)$GV$Vh?n)SvAv{OR(_E}t|nr?Tc24^GHMAUHu=mp=fD`QBMl_~11q#5hWi8>L)n#_e<n*^1ZHzJgRK2YIX(do2!4#2n5{LZ{IZ8$FPh1z6Z@to<L|0fQn*9f`O14Mcn61sQ6$fSiFP8U+4&wr-fPViDGZ(nR8a{;NBG~mq6)4dY8~#o0ta_$zEVayG&{T6)dT@h_&vqznmv~9HM3(RvqU)Y?+7-Hq>`-FD?y2%#io*&pcjcMm@&ToCTbatJ6lqwWhMcZ)h1(J2F{i;H;K<~efl!QOVu>5sYw(yG!u`1dg29dZIQPe;s~S?L*%u?@auX5#SNgOoyOmcA+h-3$xEuTY1@4m<F)1RhA18)YgLEom4%NckAK>EgL{bRD?xg7Y>02pkyH^n??Yk|3G<SCv=&fIju$;zrV=w6kKqNJSD-#vSrc}J#3ssF8$%dZegrOz3-<OBl*L013I~;e$gejiX&!l!$sf07dotHm*lg8YrPYE2?s0s7m&ed{=XH#fs-dW<74`VzPRty{W-4LjMs~b03ak`z>2VjG(^pWMvr4f_K9pu740Ggp?Dxk_qES?4`txyZ!v`^EjWdlJHr$qNAmoY~?NC0}Thl@z6GwQ78O|;bMNkibu?6odrCR{Rhg&TdkykeLUU9&uT-`rC|JV=W{u*@gQUM|{0L;pHJCsIuTlB5S{_cO+2W#n@)rbguOyG!PD|GYnxVanq;hq3vs0(d-?$8*Z;G3Ms-078&S8JTur})*SCY`eI<_Ozb?_3E{g1?XwYZ5G|(YQUYCf}{IaR6LdHNT2NQ?Q2KTc)&;%2OQ@wa>l<ZuNdkwI{Elz$PQjz^PD2d)YbUYO=a^;sgeP$+tIUeKb+$;xWMIWGeXVq45Fys{Szl4b@3-NB7t9e2oxH^(m4T-wrjqZ-dkq+^FupP(y&sKPhS5JA8s(m0lkuN?E_|>M29=*4X8H;g#=lB{Z%eaf{2EuUgM;`uAUc%yO*jq#SJ3`zJi&Fvh@beTS8+_nWgg%Zlm6V>uR+^jrPX7go0ZSMP0Z+o^-a5&RS`lFGXNrv1PD?_GV|X;HJPN`US|n<2cX&98%VvfreIb=v?K(r-6+AYNH*ABQa)CcKdIeY)(%M5C8IC}-0(+-}~V0xRO5D|1^uePOFtF?a8;P$7WS9mu6w&nHDUQPP(@rQyc_I?)GDQKOsSjFQ^wCdb6;?U=}nQ-Bwr*l3l!#9=Yto;YNsS)69x#GA7q$=?tNqibN$J18p0cyzkM^)#l{n1)(bEj*Q5YyH~T>oz{eq29zNg1bRbz2x(3j$a4l-KfZQTX~rA4N0OmPEiAh1=}k8?!)UDwC!Z@9-rayAJi*~&6smoYZp-<b5&1xaKDBx6CK85Nr%5k2k?uZt-+DInb=R3S&L-x!73ZOkRuiz9>dCW%mj%Elkz=Q_UwK)n?V-paw)a1VKN4SAHU-&VLr4t!gT!$W>(n9DA6;+6ie^!Jj5DgP8BF1B&<eT3ora{0O*+9Vl#C;JI&*9tjjEv_v7cChsHnH`X|K#V`hKOHkeR5&3SkbzZ!e&s62cwV4e(hX{D%DsG@81FYj)WKr~-5^d##*Eql(gNlP#sa0|uRVD$?06~PHb0^%hv@t~Cner^j>&j8PAv7!|sMaXPO3{zE~aVHwW<q`*1NHxBjEaZ(xD|@49_2P!S+AXfuEs659XgHg;wy-Ycaod*je08L_K}0IY;<!g&Mwc8Jh_o^4+-e9>n(5d+v{PQ>g7V36v8McTgX#~{f`AJ#;82CjR89+R61@z-v+(-0M2l#uGEr06W>OggNESx)7(xHIz~7#1k@@fcM7e0*vB>=ca@tW979Z8o2dzPD2%@QwN~JFdm6@_xK;QvUhLx)A1uK`H2y|6HzenyOa$-g@3r&3=*QR_p3;2_`k-B15KU)6GZ_g>TUy%udVJFlu%9NYeB*`xTcj#<MKc^x6P1u_YjE&50QV@hc#h7DOC~qc+Mn}rkA<f-?gz}}cZUoX>i;2)^uV-x8)j72`HU&2jDEKgQCi}5_RUc!0`{|W;xo3-)qO;<ZKIx2Z)a8!H;t88Zarqojpc-3chkkmQ24<C3H4F3GU|zSH*j-6SP&S(R+mjd+axm!^{IJ7e|2*mZ>db)cd%uLV8;3(cnLN#l9056m;k)PfXfMXGb(EBX0c&QyBQ85<+}_jo$6!ySOuFrC2K2S()FN<UH6Nrm>Iypo=3*@xK41M;{;Wtef{u-Wz`rg238~@A84`GF@%0&m6Bh{W0nV9CgX*$WSMal#9gDW1i4SbMXU9NzW|!$<8o47Fr*;2<ld{mTZYi4krO{*NgHJA0?NE40WN$)e7-&ltnh5t9_W&w6=55%2l}i*;FC27~^(<KnZO!fLS;M8byNM7Pe0FZQJzm_-5x~r82VeN!%{g09FcS#DcRATZt;5PFfop3}yHEN>f?~ny`o;<=+adAvzlz(ca<4(c^aOv%l)@OATuG^1+n^@Bk{mcI^-`YD$b4drvwmYIv=Nt91{1AxwINEai^dBek_Xp1VD6W6=VE>fwEIR+Z%LjjYa^-lGp(_jhaNO~#%f@FWvUa|Olq<_zP`C7*j$4Lan<X-cNxaBPf#6a$zG2IbC`E{PanndY{iF}GQ*bC?HDw}k&+fh4)q<xhT%*QEEbl9<$!oDd<^#(+u_pqoO}S6>P9G5Fv{(>vlQ%RM-}3_JT`?lN6021N)tn1yI9oUv=C4X6Y<nux6o;!mg4M-4GSd{Hd@;7Q4FZHWzK*<5S7*4C(NPC<{0p&3YQq>=h3JV4^4S3rv4WFnveiGl!JONET*}uOfiGU^yu4>Q+_|4i(RfeaD@nNa#)(JSGf*3!lz=U_UW(~SOi1%)#WU1(u7jVP!t6%`^uDNq@*yw^%uf8S1e)Q@+0jNJJT6jn%cL!?F)obcv(>@h%klB(~UmXJ^$s)0avs$ISLxgqBU15Znj30WTE<23%-L(Yp*a}g&erHOKDhNJkg-RxkV&?rr>@CLJnMB`2cm~r?i5B1xd={MP%B*Oyzjlrux@t+W8Fh1qn<jj!2-V>Hd6DHgY%ecQYj4lG^K<$tA=V-!kL=!U!!u1onOS$)WQ~tzfpjnogae@$lTX6t63ankd&6<d7>5unFz*MJblptRZsuDqEggESXvH2qE*-JIsT~tWxAPBvvAV7-y-JhJE<=AyW?(?<MQ~0?hy{k2@_YNO?=qyWA;IP@r;Ab6Ll%NS~Z4+bz;aEcVpTF>%1xJTQyTq^BzqFwFzRjW+xv35dnJB6xMrm9^{;i%7D%l3?Cj$|_R?fAYVO#V1UWKAUCbVa;}QLYGP*1-YAnH1MTwHFL67=_I)^nNV%ES4h&&eO%_Jv2!A*ccldpshLnPMteGNXI_>4NFdJ|joBfDMytW?I^eRwgab(b-ewcm9gT85&FIf1e_!Ohh#$iijGyx+BLx8g1(i$}ZZU;=qz}D7?C%Q+J)^(I&tVqdmQJjKEYfn-2j!N!d)RcG=toFgl?Gn&q|J7a{<&fW;Yl$B(ED?P=@if8N}WclEsbHz^i^ysLwt<#OFtcpfJXFO{T_eUiUYL*f_a;_Lr&1E@|i5#LeqLagQ>p?)KvRAX*hfS<5^-g)yszFe_tbrqa-XO?Z(Q>HniyZQ=EjmVU_QH*Wv|IiaIiS<n?2Kl0cx?qO53@X%&1XfKZq<@meJf339?{5z{J|Fv|Yxs@9=1W<QuF@#@&$vh%KnA%CGb@Hx0@+565=eeSXUd_fv`hN2M!v5F}@TV>mV!TTxq&Hrz0wJS29H8KvUcPATH@R!z!mNk*^@jG|0qeLgd^a8M`HhB9%6<y%@Apb8a-v$$h%K-5p<x|qR7nM-=*m>JMVAk0$)%NY6zd(V~i^gkcU13^Fqf|?yNBNbVQ%mRlZ^PZ&Z3~D=)+GF1MU6OEC9cpiqppWI00000eQZOdyrs`i00D_7#4Z2;VsQ6DvBYQl0ssI200dcD"));_np,=struct.unpack_from("<H",_B,0);_o=2;_pc=[]
for _cf in "BIIHHBHHB": _sz=_np*(1 if _cf=="B" else (2 if _cf=="H" else 4));_pc.append(struct.unpack_from(f"<{_np}{_cf}",_B,_o));_o+=_sz
PROWS=list(zip(*_pc));_nc,=struct.unpack_from("<H",_B,_o);_o+=2
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RDW[j])&M for j in range(5)]) for v in (struct.unpack_from("<20I",_B,_o+80*i) for i in range(_nc))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32): A[i]|=((y>>i)&1)<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cols=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)];T=[]
 for b in range(4):
  tb=[0]*256
  for k in range(8):
   c_=cols[b*8+k];st=1<<k
   for v in range(st): tb[v|st]=tb[v]^c_
  T.append(tuple(tb))
 return tuple(T)
I0,I1,I2,I3=_mki()
s0i=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k): t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 lt1=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;rt1=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M
 return ((L[3]+lt1-R[3]-rt1)&M)==te and ((lt1+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt1+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def r64(st): st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca0,ce0,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=ca0+u+(s>>1);se=ce0+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch_=[]
 for k in range(4):
  sh=8*k;cab,ceb,mab,meb,veb=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if (sa&mab)==mab and (se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch_.append(tuple(ck))
 return tuple(ch_)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000: return st,w
def rline(ci,row):
 cs,tid,rc8,ps3,pr40,pf25,fs3,fr40,ff25=row;coh,sh=cs>>4,cs&15;rc=round(12.0+rc8/1e8,8);l=ci%96;b=l>=48
 rpi=((0xBD920437BE3047E5 if b else 0xBE5D8BE0244A7C15)+(coh*48+l-48*b)*0x9E3779B97F4A7C15)&N
 sd=f"0x{0x2026122640150001+coh*0x10000000000+sh*0x100000000:016x}";rp=f"0x{rpi:016x}"
 return json.dumps({"i":ci,"c":f"U{coh}","sh":sh,"seed":sd,"tid":tid,"rng":rp,"R":rc,"ps3":ps3,"pr40":pr40,"pf25":pf25,"fs3":fs3,"fr40":fr40,"ff25":ff25},separators=(",",":")),round(pr40/DEN,16),round(fr40/DEN,16),rc,coh,sh,tid,rp
def evp():
 sn=set();sr=set();pv=(-1,-1);ok=1;gp=[[],[],[]];gf=[[],[],[]];ap=[];af=[];ar=[];cl=[]
 for ci,row in enumerate(PROWS):
  c,pp,fp,rc,coh,sh,tid,rp=rline(ci,row);cl.append(c)
  if (coh,sh)<pv or (coh,sh,tid) in sn or rp in sr: ok=0
  pv=(coh,sh);sn.add((coh,sh,tid));sr.add(rp);ap.append(pp);af.append(fp);ar.append(rc);gp[coh].append(pp);gf[coh].append(fp)
 if [len(g) for g in gf]!=[96,96,96]: ok=0
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);pok=len(PROWS) if pdok else 0
 bs=[[round(-math.log2(p),6) for p in g] for g in gf];ab=bs[0]+bs[1]+bs[2];gm=sum(ab)/len(ab)
 aF=(sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)/2.0)/(sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)/(len(ab)-3))
 m0,m2=sum(bs[0])/96,sum(bs[2])/96;v0=sum((x-m0)**2 for x in bs[0])/95;v2=sum((x-m2)**2 for x in bs[2])/95;d_=1.652913*math.sqrt(v0/96+v2/96)
 tost90=max(abs(m2-m0-d_),abs(m2-m0+d_));pdiff=sum(math.log2(p/f) for f,p in zip(af,ap))/len(ap)
 nc=len(ap);fac=RGW*WP2*BH;gs=[1-math.exp(-fac*r*f) for r,f in zip(ar,af)]
 q1=(0.01**(1/nc))*min(gs);bg=math.ceil(min(1.0,max(gs)*1.12)*1e7)/1e7;mg=sum(gs)/nc;vg=sum((g-mg)**2 for g in gs)/(nc-1)
 q1eb=mg-(math.sqrt(2*vg*L2/nc)+7*bg*L2/(3*(nc-1)));os1f=1-math.exp(-LAM*q1)-5e-5;eb1f=1-math.exp(-LAM*q1eb)-5e-5
 gu2=gs[192:];u21f=1-math.exp(-LAM*(0.01**(1/len(gu2)))*min(gu2))-5e-5
 mr=sum(ar)/nc;mp=sum(af)/nc;sr_=math.sqrt(sum((x-mr)**2 for x in ar)/(nc-1));sp_=math.sqrt(sum((x-mp)**2 for x in af)/(nc-1))
 return pok,pdok,ok,round(pdiff,6),round(aF,4),round(tost90,6),round(os1f,6),round(eb1f,6),round(u21f,6),round(1-math.exp(-LAM*(1-math.exp(-fac*(mr*mp-sr_*sp_))))-5e-5,6),gs,ar
def recz(s64,csub,n0,bf,gs,ar):
 st=s64^0x483650414E454C31;tw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x1F00040,0,0,D);be=rh=0;ds=[];fac=RGW*WP2*BH
 for pidx,s4,wl7,wr9 in csub:
  wl=[0,0,0,0,W4,1431655765,0]+wl7+[W14,W15];wr=[0,0,0,0,(W4+D4)&M]+wr9+[(W14+D14)&M,(W15+D15)&M];L=R=tuple(s4)
  for r in range(4,16): L=stp(*L,wl[r],K[r]);R=stp(*R,wr[r],K[r])
  L=stp(*L,RW16,K[16]);R=stp(*R,(RW16+D)&M,K[16]);bL,bR=(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]
  cw3=(wl[12]+s0(wl[4]))&M;cw2=wl[11];cw1=(s1(wl[15])+wl[10])&M;cw0=(s1(wl[14])+wl[9])&M;cw5=(wl[13]+wl[4])&M;cur=[]
  for _ in range(n0):
   st,w16=sw16(st);st,w17=r32(st);L2=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R2=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   if chk(L2,R2,K[18],dEt[0]): cur.append((L2,R2,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw,kc,te,bi=K[17+si],K[18+si],dEt[si],bf[si]
   for L2,R2,w16,w17,w18,w19,w20 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te): nxt.append((L3,R3,w16,w17,w if si==1 else w18,w if si==2 else w19,w if si==3 else w20))
   cur=nxt
  ch_=0
  for L2,R2,w16,w17,w18,w19,w20 in cur:
   W=[0]*4+wl[4:16]+[0]*24;W[3]=(w19-s1(w17)-cw3)&M;W[2]=(w18-s1(w16)-cw2-s0(W[3]))&M;W[1]=(w17-cw1-s0(W[2]))&M;W[0]=(w16-cw0-s0(W[1]))&M;W[5]=s0i((w20-s1(w18)-cw5)&M)
   for t in range(16,40): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w16,w17,w18,w19,w20]: be+=1;continue
   okt=True
   for rs in (21,22,23):
    L2=stp(*L2,W[rs],K[rs]);R2=stp(*R2,W[rs],K[rs]);Lc=stp(*L2,0,K[rs+1]);Rc=stp(*R2,0,K[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[24],K[24]);R2=stp(*R2,W[24],K[24]);L2=stp(*L2,W[25],K[25]);R2=stp(*R2,(W[25]+D)&M,K[25])
   for rq in range(26,40): L2=stp(*L2,W[rq],K[rq]);R2=stp(*R2,W[rq],K[rq])
   if L2==R2: ch_+=1;rh+=1
  ds.append(abs((1.0-math.exp(-fac*ar[pidx]*(ch_/tw)))-gs[pidx]))
 return len(ds),round(max(ds),6),round(sum(ds)/len(ds),6),be,rh
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req.get("trials",[]):
  idx=int(it.get("trial",it.get("trial_index",0)));sd=int.from_bytes(hashlib.sha256(f"{it['seed']}:{idx}".encode()).digest()[:8],"little")
  if idx==0:
   pok,pdok,ook,pdiff,af,tost90,os1f,eb1f,u21f,cs_p,gs,ar=evp();nr,mzd,avzd,be,rh=recz(sd,LC,4096,(1,512,32,8),gs,ar)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"paired_diff_b":pdiff,"anova_f":af,"tost90_max_b":tost90,"os_lcb_99_1f":os1f,"eb_lcb_99_1f":eb1f,"u2_os_lcb_99_1f":u21f,"cs_floor_1f":cs_p,"recomp_cores":nr,"recomp_max_g_diff":mzd,"recomp_avg_g_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh}
  else:
   ci=sd%len(PROWS);c,pp_,fp,rc,coh,sh,tid,rp=rline(ci,PROWS[ci])
   obs={"spot_core_idx":ci,"spot_cohort":coh,"spot_row_ok":int(PROWS[ci][4]>0 and PROWS[ci][7]>0 and 12.0<=rc<=15.0 and len(c)>120)}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
