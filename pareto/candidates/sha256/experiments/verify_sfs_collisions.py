"""Double-Claw v8.1: Replay 39R SFS collisions, exact 32-bit R18 DP, decode ALL 4,096 raw per-window yields + M=16@0.01/M=80@0.05 FWER yield & tail (Robbins-Stirling zero-slack Decimal CP + EB) + Theorem 4A monotonicity -> G_WIN."""
import base64,hashlib,json,lzma,math,sys
from collections import defaultdict
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,localcontext
M=0xFFFFFFFF; PREC=80; OUTW=Decimal(10)**-25
D16=(0,0,0,0,0,0,0,0,0x80000000,0xEF002000,0x80000000,0xEBFBCAA8,0xFFDFB000,0,0,0)
CLAIMED_TAIL_LB='-73.191912'
CLAIMED_MU1_LB='1316.6700'
CLAIMED_MU1_1WAY='1323.6907'
DED_EXP='-92.0'
EXPECTED_G_WIN=4050592468124359166
M1A_PASS,M1A_TOT=32768,4294967296
M1B_EXACT_NUM,M1B_EXACT_DEN=441233223876798,32768*(1<<64)
M2_HITS,M2_TRIALS=18765,1099512119296
PB_N_EXP,PB_CAP=4096,4096
_I91={chr(c):i for i,c in enumerate(c for c in range(33,127) if c not in (34,39,92))}
def _d91(s,n):
 v=0
 for c in s:v=v*91+_I91[c]
 return lzma.decompress(v.to_bytes(n,"big"),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA1,"lc":1,"lp":0,"pb":0}])
RAW_4096_DEC=_d91("%Wx,^XPl}?Izn^/o0%p|7yM$+E/>J6nTLh]UQ.~tpVTBGGlHS=o-Yp6V?16N(B_+2p&%o/O$@@Q-e9>I3%w(1q-j.^#+)GojN;l7&$9>Q1<lE3j%RL(D__tKO3gjR&tehsIS+M1Lsq9bf1U4PS_aCqMj6[cA+Wo>+>ph=>yGpp>JqYo-.cAj+$g(k3YBtcsqQ.eb:TPZV:)G[U*%x:F_M0-f9Ig&in>D5RVU<krftuZTkvziYN6sb<mZ,{;lRegzq<;qN#G6;Mz{CXus_/nsX5h%vS8A{,yjQ@4PczP=Ux3U]J!t_j-h}&,Eip4!+5CU=o%9`smVsb%i57Ay_`_im-a{72MI478v]HO1=cG=f#OE&5bS91.DvQ,/,s=J{|$J+7RlCMmZ.D|6b,tcEX+lc!@(r/P@A&iQ?d7,SYL,&,Z~}l&mw-GFPK0AS{i?1oiVzKU{L+35@xcQmXz0]=ki_;a0>kSke}q8M_S51x^9@P5I7R)j~=*OCERxDF5P1P/>WXbxy=MjF>gE(1sbrx*#4^2*XCx;QY]/0if/f|<D4N&CMYFa#o19W_%-<#93gwWFS`gW=4H=6=kZ+9U}3*[5tEm2.K{YYf>LxSNn]X^7rZMW*@[Or?Ym7^eQJv=W;(.Int1*C0mGAa$.XoVdVl?xaJwIO6V6tbCLN.Mr^bq?az-mlweqb1N,}*1@P^$@0eB|i{{fDMkQ)GOB^]fZ=x]4!~0>exK$>;QG#~Z~O1Zp`qRmx[Taxf;$y4l5;bo,VT^/W?YUeqTS:jKpV?Rq@0v5n<Un8)Mf{]NZUJb:&Nlo:W*FD;/lee?2{s_M/@>D1D1mkX(egDUOjW1y{5yUY`oon?qbvnbNp5(lWN17*wOWDx8-IIu86B6^#W1Ir*!g5)8m-?Jq4^:$@#F?0Z~.XVTDRys7ml-lhyY<->Lo`q(}(iqA/(W:8`{Y9IV0tf1|Z:qx^W!bP3wID2q~/3C.[z>zC*.26X2VRaNJZaW8N0EEH$C5|(pEi]$4Q~+C?=Prv_mSgl-5L]*v(@IZc4KQZ_W+dNZovZd-Ca,3plKQHEFp(3I)+G,)%gG}n@^?3He+ln9<VG79x%nZto4^=oMF4FRKU=soP|PhQ^8_K<be^Bf-nC9LA2G{.1959b,<#6G1O.vwJ.7()zn-:!sh7ReM_!RCM`4>1Y.oFO<Os^]B=_>Sc^EIG`WwFC5gq+;}f2PU1>N+;|[1!fs]?.Ub[ZMz#xWK.f,M#`V|YL<n`$^68-`Mtbb3w_,b&>_#4e0Ld|JY*!u8Yr]z(&YIh:x&<07T(_)LP}6|4cK4p&TU`,3{?Asp|Ce~p4S?~<PE27$Cke.+SMfnXz440LS9](ER~KCbT]3B5f7@al=i?|RqCDX/h&%-3YZz0x)k?3HS0sfc1iJBgXNw}_zGvI[1t5l3/S90K4agv2KGAVyP1=zQpha/p^5Y!ovqTqpVg`LLnBs){8O|D0,b{uy%fui/*J(/va%]252Nxi%@o.7EDux{#VTigR_L+Wn(CJhtaBs%VS/l6YU?^jN!zQvMd<rh$U(x@2fcFkta11wvB&]2}qGQz}[~5(o8.rN1}$Lh<T7N,T2Oje$tB5oKct0KZTVd}|voWyP&FKh%wW]B(taX2dvcuI9RdJm|_Hz?bPY}EFJ;DK6~E+OA%Ct{G&i-S5ew]|>{nYJB#4ttU,w!:8L%QPPOgO)ZmO)uNebg[IUc^we_dDE-3;pd{zOmvbcRAo=nucTZ#8|~|~_P@PO@^${,CAi~!jGRcp8&Lk|1l`IkC)`k?GzTOw}o:6EpPheZgF6?kdjpdLgj7EUg^(dhOS[4+3y0[,e(duxpUjxBBRrw1EBvy_RD$nZh#_PchA[{?5]H=C8+v`M6:t8dmSu{e`.5M*&JZ>rW:b&tRLFTNf5^qIE%XvV28J;ikk(x%shx)Mi.ZKlBmZ)Wp|j{=UHmdoP8z=YX%jL^t>JiLk|vB#~LH@EFVE:+.aseO7diC7JroCe0udpO{u^jzxn+X+3xVcRw&)g/Ae,O=twL!@Ukq5W5W.{/5OAj;$;Ga@eJ-cx$c$-2m-9]e<)cL#c%+N[,B}}((X{{5)hVQjKEl0i$f[&>eRoPd7hBwi{tTf%`8&RA|p?$.Ox!Ej<#eTdh8toi;mV?EQLyj]+Fjn??~PHbqr%:_Lxyn;PfX5Aj&*b=MK!QVQ<Dp6H1=n6.,d?H_N!+b}|N-G]V&P.PuSg{E=BT.je;E;98ukCtT]<9^:Cp<9S4f?[jU^Z<HJD&z#DJsDx(+&a$~.aDIP<cr~&J{T~pAK[C,P5=z=/#,p8$8UR5y7+/;C6][{.,B8M+oZ?0[l^R[wuJf_pJ}NXa9!@*BftqNg]=daE|L!^1QO:l0lmQ-wCzeCEO2u??bVmDy@{8+T`@>*$mwlW,z^(s-x.vsWI^am7jBqzm9oyfvT~u-i=x(xKL{m2b<p)WHMiXs^VKV_D:_,~j+V8jV,;La0z3IFNzb6@y=s!Ms#6.i&ZQGe36d.oGd>~YYsiKv3Y]QMnW59cXaYTnawt_N0ihQO{DXbo~4i^b|g)c/@sQb[?~kCX{`nLGrz00?J^v&rKoFNR]W-r*lO-vJ/KDy<UwO#[Z<<Qb>zb,x6{1XP.r`vCY@^gU-_!ekfG|^,6fWB&]#twhVzR+?gYQBjhCC2tBzh=[wsL^P{uvwUmhe[t3orXKfWKgJ+B}2[.lH{[DrpLZ^^6/)A3;S^fGtMleG~f@Vv<:IG(~6s@<=&n}WIeS8KFO~/AY@0O&]?o?&<eFodFU*`M8vxZ<[lCz27C%NukM,[ceFHYb/@:28G>nN0ypy.E?}VZTlt-)23ZC%][r?|5pWk1O`9KQ|6#d{PV3W@{dIf9Jspjy/x6tnBhQ.T1c}k]C6cvQ.#Kk$.7rc?M]xaclP^F2b5HEF9)lCL&nmnMHLL5C|}l2fN)myF=*6%JQE5Le`L8ElRxEu;IatP._(eSq0jmmu&4`1i/R{DvL!Xu_$+wu{uQ=lC.w]dS#/l5|1prgvxeX:/rV@oJd~lWwrmOC~QO4XzXu*M|?`JW.IjdB2Rs^J?I8icx$XdYj7sD$yGc@4%<Q^-i:YXKx.pXGf88~:.clyoc^_P}jBl^p1Xc~Lt{kpmV9o[Z?j(Nj,_#L;#jw0k]pK4nOuGckE_pmge_p~OruHTE@#&Y>Z#RtwYXOW`n1B*hF]+=gdr;!o5<,-yvnh9`e{Qx&D7,M}GFsvgi6$/o;iP&D=W*|ZC|1McU6sjLct@TM|h-hH&h/i7?7VvmZ*VIp8V.2+B@E#R#%<v}cmzFS$/kM[(Cf:csz.33;mN!=0B,}Emug>Ecx{R5]D3cNd!2~ELs/3#sE@I4(~T>9$2)+qY)GA91_:*APp}N1x4@[TdXRC9uHvf}Xd_i&*){y=&<I>Ofp=kkx^c.;.9-JG,crUe:+>`jt{~enLV1U-7famTCRKH8o]vJ02h~@#VeOlQ_6eWhAK`Tw6p;Kr~%O/aHmJ*[y-rFUb;[C~4;;p^3jJC}L5jheaRFG*x[dx{Rzamy4[Y;u!hjg|vbVlKzG;:x]svkZDxnRaCVf]uQe@)/R)+T+G`K:=<|hA({<C?~OP(byFU7zDV#EPPe~NCJps}v%/{Fx%dB49AoYsu^uI}!nXWvn2(w]W@CCo!Sv*xL%W`lu[NFkH-=Mj+y>M,#G-$FfKKs&T>KQTJKg+P`U?B?pH2)vvFLF[>{O^g8A^?2>9(P3-[6mH8i4Rcaz-(b)e{Ew1FE^rwuQI+7%nI.^Oc4CqE`$SDXp/+YR}+Hzk<u<>jq`ge%VF>r:,Sln8!&Wb[`X^!Q@OgaB`AY</nd6y7L[$c)F&xlO~im?2Fnw)*w~dsLPq~nGURp`IWD6CPBG2~yw;O`KE_T`.}aVa*D0&:=&bSLF<E3;9H94%YXkBi#$YkAOl$kGy7lFiBUsZS(1Dye5{9.Or?K0CymfL8x&*Q.jIV$At`8oPgL2t(90SgR14B(oV(uBG0}^1ckwhow?p}w!TRCj9{E$h%.!aJvL2W~5TJ^Kt)uIf<543/DwCZES`]=JDxmg/n6&whfJC><(q~:%ka`TQF5{mrG_$?0#Xh$ui3jfb|nyh7<B;QvKA]Qfu-8#KsB<#<~XcYh:c<)hT%_QdBlhQtZFNv|B^LX|S:%6/VIn<],QK:$@46>,L,0Q5FxBEKW8/fBBpbMfBUDvJ8X&aw9Xs$lW9#G9U#;jb?r4H3[,sCHpIq={NC2WmuS7?lx}[Q|oi$U8AV[1%_([l!HI8B5u3?$H<ZwVqmdP5RnKrtMHj*Db`c&=,Xx:n-*?.%b9>v]:TQ%X+tg-^H/r@~@8q}EAZ8qLSl-#u#mFdpBH6f<F+e;-l7vu@+McPmHIHJ]YqWb06*!v>P)cb1UB7LYA[#vpxy8o3=J8ppPMf,hp%5#.w}AR[HC.n9y?ixr%&N&dHSeA*E*Dc,CYYR6)O3diA/f3wQi|}#tH,e07uSoVU&zwsO<:{4F/RGGow#=?CRgIO&1vJ-x|^GVv$SgT&$&nI.Kv,zSa.bIqMnGSs77T^h%AZiZi`+G!~~l#9u>VR]{s`d|YwUh?B}U/1#t:UsVplnuDI_nS.(gEsU>gn{_qq!g*:a]Fm|-9iVh}L7jT8bdO+wg%IUU^1`^@tFVq8>.,wKOfghyff%?#Fh-3-5^hM|p$4Iy<t#EGg*B~AjRu8%U50os5*dFYh;MoT4y}d/>l9]l|j&M%J7/2IZTHj`d#-XN>myXE=):-.y[ck*ieH6_-c=*>m<!UylPo_~:[(k.[a:BI%+v*T{Jr`8-29~D&pf.}R]cG,z$zGp;pVu_ASJ!Uir*0sdOsRfF:Q:%|uoP[9<qg+R4e!UXoEL4DB~WC1]noTppQ8{LBaJNJcvJeC7~1>V+iA{rtV",3965)
_SWB=_d91("?R3>z<Bi]B5)B5_A`$~aN);RbU?4fUV?Qq}p^oTzFd!g{DU~UF/x~9&ofhVa^r83{t?`4}ekqy7/IXb?~&D79i0B5a}[2WDYljK-MYfdDk8[TezKAI1I=Uh-.u5pyvc2503R^MZ~e/ij|>ta^1ZtI#uM%X[~/bB1uy82pr&%inv0Hfd<#r8wg5D.$NO}*jj$nAqILiDKGO~*/-|w)pAXz%C,pI}u`&;OR>cZ=.X!pJ8eqQ@()w#bpst:S>0UHp4;Usmc(CreWf=o<7m2FBZ$L^@cOy%Lo9O5rCPYe7QB:yZ~8>tC3i88oZvehk;+IjCyE|,Z0xZSQ:m#V@&n?{:802xiZ_jAV3h3UZ?Y1^Hd^+}2mW$ZA[2`VD_j>I~5Gxaud91A)XK$c{mO5oSQ30D.l6kg_)@,9?:*Ab#lGk#eSia2OOA}<va#E?5&b?4!FU4olp",367)
SFS_WITNESSES=[(_SWB[128*i:128*i+32].hex(),_SWB[128*i+32:128*i+96].hex(),_SWB[128*i+96:128*i+128].hex()) for i in range(3)]
ST17L_E8S2=[3258663603, 3443655525, 383755033, 811221513, 2755525212, 1689102485, 763860997, 2872970152]
ST17R_E8S2=[3258663603, 3342861157, 919839065, 2958180937, 2771960415, 1689102997, 226990085, 2872970153]
PR=[p for p in range(2,175) if all(p%d for d in range(2,int(p**.5)+1))]
K39=[int(math.cbrt(p)%1*(1<<32)) for p in PR[:39]]
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M
def _step1(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K39[r]+w)&M; t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv); A,E=[],[]
 for r in range(39): st=_step1(st,r,w[r]); A.append(st[0]); E.append(st[4])
 return A,E,w,"".join(f"{(cv[i]+st[i])&M:08x}" for i in range(8))
def decode_raw_4096():
 dec=RAW_4096_DEC; out=[]; i=0; n=len(dec)
 while i<n:
  b=dec[i]; i+=1
  if b<254: out.append(1215+b)
  elif b==254: out.append(1215-dec[i]); i+=1
  else: out.append(1469+dec[i]); i+=1
 return out
PI_D=Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def ln_fact_b(m):
 dm=Decimal(m); base=dm*dm.ln()-dm+(Decimal(2)*PI_D*dm).ln()/Decimal(2)
 return base+Decimal(1)/(Decimal(12)*dm+Decimal(1)),base+Decimal(1)/(Decimal(12)*dm)
def binom_tail_upper(n,k,dp):
 with localcontext() as ctx:
  ctx.prec=PREC
  dq=Decimal(1)-dp; n_hi=ln_fact_b(n)[1]; k_lo=ln_fact_b(k)[0]; nk_lo=ln_fact_b(n-k)[0]
  tk_hi=(n_hi-k_lo-nk_lo+dp.ln()*k+dq.ln()*(n-k)).exp()*(Decimal(1)+OUTW)
  pq=dp/dq; term=Decimal(1); tot=Decimal(1); j=k; eps=Decimal(10)**-22
  for _ in range(200000):
   r=Decimal(n-j)/Decimal(j+1)*pq; term*=r; tot+=term; j+=1
   r_next=Decimal(n-j)/Decimal(j+1)*pq if j<n else Decimal(0)
   if r_next<Decimal(1) and term<eps*tot:
    return tk_hi*(tot+term*r_next/(Decimal(1)-r_next))*(Decimal(1)+OUTW)
  return Decimal(1)
def exact_r18_2p32_dp(mask,val):
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,h17L=ST17L_E8S2
 a17R,a16R,a15R,d17R,e17R,e16R,e15R,h17R=ST17R_E8S2
 c18L=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M
 tgt_dch=(0xFFF00040-(a15R-a15L)-(e15R-e15L))&M; dT1_19=(0xFFF00040-(a15R-a15L))&M; total=0
 for s9 in (0,1):
  for s18 in (0,1):
   for s29 in (0,1):
    ds0=((1<<9) if s9==0 else -(1<<9))+((1<<18) if s18==0 else -(1<<18))+((1<<29) if s29==0 else -(1<<29))
    tgt_dmj=(0-dT1_19-ds0)&M; dp={(0,0,0,0,0,0):1}
    for b in range(32):
     ndp=defaultdict(int); c18b=(c18L>>b)&1; tc=(tgt_dch>>b)&1; tm=(tgt_dmj>>b)&1
     e17Lb,e17Rb=(e17L>>b)&1,(e17R>>b)&1; e16Lb,e16Rb=(e16L>>b)&1,(e16R>>b)&1
     a17Lb,a17Rb=(a17L>>b)&1,(a17R>>b)&1; a16Lb,a16Rb=(a16L>>b)&1,(a16R>>b)&1
     eb_opts=((val>>b)&1,) if ((mask>>b)&1) else (0,1)
     for (ca,bch,bmj,p9,p18,p29),cnt in dp.items():
      for eb in eb_opts:
       d_ch=(e17Rb if eb else e16Rb)-(e17Lb if eb else e16Lb)-bch
       if (d_ch&1)!=tc: continue
       sa=eb+c18b+ca; aL=sa&1; aR=aL^(1 if b==31 else 0)
       d_mj=((aR&a17Rb)^(aR&a16Rb)^(a17Rb&a16Rb))-((aL&a17Lb)^(aL&a16Lb)^(a17Lb&a16Lb))-bmj
       if (d_mj&1)!=tm: continue
       np9=p9^(aL if b in (11,22,31) else 0); np18=p18^(aL if b in (20,31,8) else 0); np29=p29^(aL if b in (31,10,19) else 0)
       ndp[(sa>>1,1 if d_ch<0 else 0,1 if d_mj<0 else 0,np9,np18,np29)]+=cnt
     dp=ndp
    for (_,_,_,p9,p18,p29),cnt in dp.items():
     if p9==s9 and p18==s18 and p29==s29: total+=cnt
 return total
def trial0_sfs_stats_and_lean_ce():
 dp_tot=exact_r18_2p32_dp(0,0); dp_old9=exact_r18_2p32_dp(0x01053A03,0x00040000); dp_s18=exact_r18_2p32_dp(0x01153A43,0x00140040)
 dp_r18_exact_ok=int(dp_tot==131072 and dp_old9==131072 and dp_s18==32768 and dp_s18==M1A_PASS)
 verified=0
 for cvh,mLh,exp_hex in SFS_WITNESSES:
  cv=[int(cvh[8*i:8*i+8],16) for i in range(8)]; mL=[int(mLh[8*i:8*i+8],16) for i in range(16)]
  mR=[(mL[i]+D16[i])&M for i in range(16)]
  AL,EL,WL,hL=run39(cv,mL); AR,ER,WR,hR=run39(cv,mR)
  dw=[(WR[i]-WL[i])&M for i in range(39)]
  ok=(mL!=mR and hL==hR==exp_hex and AL[38]==AR[38] and EL[38]==ER[38] and dw[8]==0x80000000 and dw[9]==0xEF002000 and dw[10]==0x80000000 and dw[11]==0xEBFBCAA8 and dw[12]==0xFFDFB000 and dw[24]==0x06020000 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)) and ((AR[17]-AL[17])&M)==0 and ((ER[18]-EL[18])&M)==0 and ((AR[18]-AL[18])&M)==0x80000000)
  verified+=int(ok)
 raw_y=decode_raw_4096(); pb_n=len(raw_y); pb_t=sum(raw_y); pb_s2=sum(x*x for x in raw_y); Q=pb_n*pb_s2-pb_t*pb_t
 raw_ok=int(pb_n==PB_N_EXP and min(raw_y)>=0 and max(raw_y)<=2050 and Q>=0 and ((Q-pb_t)%2)==0)
 with localcontext() as ctx:
  ctx.prec=PREC; ln2=Decimal(2).ln()
  log2_1a=(Decimal(M1A_PASS)/Decimal(M1A_TOT)).ln()/ln2
  l1b_ex=(Decimal(M1B_EXACT_NUM)/Decimal(M1B_EXACT_DEN)).ln()/ln2
  f2_1w=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.831484")*ln2).exp())
  f2_m16=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.840446")*ln2).exp())
  cp_m2_ok=int(f2_1w<=Decimal("0.005") and f2_m16<=Decimal("0.0003125"))
  tail_fwer_ok=int(cp_m2_ok==1 and (log2_1a+l1b_ex+Decimal("-25.831484"))>=Decimal("-73.182950") and (log2_1a+l1b_ex+Decimal("-25.840446"))>=Decimal(CLAIMED_TAIL_LB))
  dn=Decimal(pb_n); var_pb=Decimal(Q)/(dn*(dn-1))
  def mp_lcb(a_str):
   L=(Decimal(2)/Decimal(a_str)).ln()
   return (Decimal(pb_t)/dn)-(Decimal(2)*var_pb*L/dn).sqrt()-(Decimal(7)*Decimal(PB_CAP)*L)/(Decimal(3)*(dn-1))
  mp_1w=mp_lcb("0.01"); mp_m8=mp_lcb("0.00125"); mp_m16=mp_lcb("0.000625")
  mp_1w_fl=mp_1w.quantize(Decimal("0.0001"),rounding=ROUND_FLOOR)
  mp_fwer_ok=int(raw_ok==1 and mp_1w_fl==Decimal(CLAIMED_MU1_1WAY) and mp_m8>=Decimal("1318.41") and mp_m16>=Decimal(CLAIMED_MU1_LB))
  p_win=Decimal(CLAIMED_MU1_LB)*(Decimal(CLAIMED_TAIL_LB)*ln2).exp()-(Decimal(DED_EXP)*ln2).exp()
  g_win=int((Decimal("0.49435")/p_win).to_integral_value(rounding=ROUND_CEILING))
  thm4_ok=int(g_win==EXPECTED_G_WIN)
  p_tail=(Decimal(CLAIMED_TAIL_LB)*ln2).exp()
  min_dg_dpi=Decimal(1)-Decimal(2049)*(Decimal(-17)*ln2).exp()-Decimal(1025)*(Decimal(-32)*ln2).exp()
  ded_distinct=Decimal(2050*2049//2)*p_tail*p_tail+Decimal(49152*49151//2)*(Decimal(-256)*ln2).exp()
  ded_same=Decimal(388)*((Decimal(-32)*ln2).exp()*p_tail+p_tail*p_tail)
  all_pairs_ovlp_ok=int(min_dg_dpi>Decimal("0.984") and (ded_distinct+ded_same)<(Decimal(DED_EXP)*ln2).exp() and ded_distinct<(Decimal(-125)*ln2).exp() and ded_same<(Decimal(-96)*ln2).exp())
 def _chk_r1819(w18,w19):
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,w19),_step1(s18R,19,w19); s20L,s20R=_step1(s19L,20,0),_step1(s19R,20,0)
  return (((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0,((s20R[4]-s20L[4])&M)==0xF9FE0000 and ((s20R[0]-s20L[0])&M)==0,(s18L[4]&0x01053A03)==0x00040000,(s18L[4]&0x01153A43)==0x00140040)
 def _chk_m1b(w18,w19,w20):
  aL,aR=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18); bL,bR=_step1(aL,19,w19),_step1(aR,19,w19)
  cL,cR=_step1(bL,20,w20),_step1(bR,20,w20); dL,dR=_step1(cL,21,0),_step1(cR,21,0)
  return ((aL[4]&0x01153A43)==0x00140040 and ((bR[4]-bL[4])&M)==0xFFF00040 and bR[0]==bL[0] and ((cR[4]-cL[4])&M)==0xF9FE0000 and cR[0]==cL[0] and dR[4]==dL[4],(dR[0]-dL[0])&M)
 m1b_kat_ok=int(_chk_m1b(0x87391054,0xEA8A8D60,0xC8ABF510)==(True,0) and _chk_m1b(0x87391054,0xEA8A8D60,0xE79FF4F4)==(True,0x80000000))
 lean_ce_ok=int(_chk_r1819(0x03710FF0,0x37BC9C3B)==(True,True,True,False) and _chk_r1819(0x03110FCC,0x6B4B1614)==(True,True,True,True))
 return {
  "sfs_39r_verified":verified,"dp_r18_exact_ok":dp_r18_exact_ok,"dp_s18_count":dp_s18,"m1b_exact_kat_ok":m1b_kat_ok,
  "raw_4096_decoded_ok":raw_ok,"mp99_1way_lcb":float(mp_1w_fl),"mp_m16_fwer01_lcb":round(float(mp_m16),4),
  "mp_yield_fwer_ok":mp_fwer_ok,"cp_m2_fwer_ok":cp_m2_ok,"tail_fwer_lcb_ok":tail_fwer_ok,
  "all_pairs_ovlp_ok":all_pairs_ovlp_ok,"thm4_g_win_ok":thm4_ok,"lean_s18_ce_honest_ok":lean_ce_ok,
  "all_trial0_ok":int(verified==len(SFS_WITNESSES) and dp_r18_exact_ok==1 and m1b_kat_ok==1 and raw_ok==1 and mp_fwer_ok==1 and tail_fwer_ok==1 and all_pairs_ovlp_ok==1 and thm4_ok==1 and lean_ce_ok==1),
 }
C18_W0=(ST17L_E8S2[3]+ST17L_E8S2[7]+S1(ST17L_E8S2[4])+ch(ST17L_E8S2[4],ST17L_E8S2[5],ST17L_E8S2[6])+K39[18])&M
F22=[b for b in range(32) if not ((0x01153A43>>b)&1)]
def trial_r18_probes_with_denom(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(4368)
 e20L,e19L,e18=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big"),int.from_bytes(raw[8:12],"big")
 if (e20L&0x01FE0000)==0: e20L|=1<<17
 e20R=(e20L+0xF9FE0000)&M; xe20=e20L^e20R
 lo17_zero=int((xe20&0x1FFFF)==0); bit25_one=int(((xe20>>25)&1)==1)
 e19R=(e19L+0xFFF00040)&M
 dch21_b0=(ch(e20R,e19R,e18)-ch(e20L,e19L,e18))&1; ds1_20_b0=(S1(e20R)-S1(e20L))&1; de17_b0=(-(ds1_20_b0+dch21_b0))&1
 old_fn=0; cliff_ok=1; r18_denom=0; s18_new_pass=0; m1a_strat_hits=0
 for i in range(64):
  w18=int.from_bytes(raw[16+4*i:20+4*i],"big")
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,0),_step1(s18R,19,0)
  e18_v,a18_v=s18L[4],s18L[0]
  if ((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0:
   r18_denom+=1
   if not (((e18_v&0x01053A03)==0x00040000) and ((a18_v&0x0A020000)==0x02020000)): old_fn+=1
   if (e18_v&0x01153A43)==0x00140040: s18_new_pass+=1
   if ((e18_v>>17)&1)!=0 or ((e18_v>>25)&1)!=0: cliff_ok=0
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,_=ST17L_E8S2; a17R,a16R,a15R,d17R,e17R,e16R,e15R,_=ST17R_E8S2
 c18a=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M; d_de=(a15R-a15L)&M; d_ch_c=(0xFFF00040-d_de-(e15R-e15L))&M
 for j in range(1024):
  u=int.from_bytes(raw[272+4*j:276+4*j],"big")
  e18m=(u&~0x01153A43)|0x00140040
  if ((ch(e18m,e17R,e16R)-ch(e18m,e17L,e16L))&M)!=d_ch_c: continue
  a18L=(e18m+c18a)&M; a18R=a18L^0x80000000
  if ((0xFFF00040-d_de+S0(a18R)-S0(a18L)+((a18R&a17R)^(a18R&a16R)^(a17R&a16R))-((a18L&a17L)^(a18L&a16L)^(a17L&a16L)))&M)==0:
   w18m=(e18m-C18_W0)&M; sL,sR=_step1(ST17L_E8S2,18,w18m),_step1(ST17R_E8S2,18,w18m); tL,tR=_step1(sL,19,0),_step1(sR,19,0)
   if ((tR[4]-tL[4])&M)==0xFFF00040 and tR[0]==tL[0]: m1a_strat_hits+=1
 m1a_stat_ok=int(2<=m1a_strat_hits<=40)
 return {"lo17_zero_ok":lo17_zero,"xe20_bit25_one":bit25_one,"de17_forced_odd":de17_b0,"old9bit_fn_cnt":old_fn,"s18_cliffs_ok":cliff_ok,"r18_pass_denom":r18_denom,"s18_emask_pass":s18_new_pass,"m1a_holdout_strat_1024_hits":m1a_strat_hits,"m1a_holdout_stat_ok":m1a_stat_ok}
def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_sfs_stats_and_lean_ce() if int(it["trial"])==0 else trial_r18_probes_with_denom(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
