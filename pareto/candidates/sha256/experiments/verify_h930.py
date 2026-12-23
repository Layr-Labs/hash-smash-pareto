"""H930 Hit7_EL8SWAP verifier: site matrix -> B_win, held-out w600/600 5*SE LCB, Step-18 closure (dA18=0x80000000, dE18=0), coupled 96-state M1a DP (524288 / 131072), 78 R22..25 subcube DPs -> exact Fraction P5a (-67.714634 b) + 16 R26 classes + b31 split + R28 0x00203000=1/8, ov, G_WIN, time_log2, 176B advice SHA-256, SHA-256/256b trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="O3Oi`#A_V5u-1Qu^3/}n;bkcm3]hK)BX*/JGOv#]u/UX-{j8FUQvN3|f:imGbL8hJc&G.y]},W2d.^bfcF7H-_T#oO2U.;%S>1?cbR#5H2k0N6/:&.Uo20l@kXMn6Jg:@N2N1w[sTlCPo)w|)7c#T)hfvTd0J]mK!y1q!bW3/X:@fi,(c6-Wc0T6slK.hB!mJ7%*|i&h{bvKOg5XX7Um`uoGnL1d-70uuE&^]>9MJ~aid)VJZ!!STSeCXXKTCT(Mjk)#S']|}f+Pcd.j73ccJB5iSiNYtmi$E6A&Q-C.yY_Hj#icDXJe#YS)D|6tz`u8LU$|P%+(TKlN-1qjz^ESuG{OJ}P4K#qWKUgEo,Lt~G.!1oub{vQ[|T*?}`Fy|bHRh7y{)<'+mJ=_L.T3-:enPqjLpA?&g3&0rg22d$bu|/G>dh-;%p?QkSkb8xmnE1gN8!5&{<K;;U=fuuDgcnza]>!{d.to<l.0d_h}J^0_c~n;`mhRyM!>|.Q+E^4q+z}aCujwKI]T&rMBYKDy6;h]Dx#O}Ep[`o3CVv~}k]W:`-U4*N&q>XdKN&;uX|{'f%iqNi7&US&Q|QVOOL~dk_DE>tU{*bf/)f`5k/n'gKt0?d%#~-}me]>>}<*0Vo)+px<(TC)zR@(15nk`)&-??&wf}w#Nk}r2K01)?,%ncyTiK'zaW9OM5w:jJ}<a)dBh,esSVZY.Z}ANv-,8}.v=WzsAjFf.g8*k:60MG.c!_#H^U8^!'0LncVXWgYlv=tn9z(3-&JszCN9-h/&>F))e[@z;;A+VaZsdWK^7`p+;[eB?7Y[j(FAf(pGj:a7lijzzwOfG?_wOQe<&}1$7rw4`L;+(RPjp4Oc~L.*jTw$g^;KgHef<Gs#SXkDw!U;1x&k<GaZiw?Xet&4<ax6jEyUPK12]RUW~j[M+-J/MV}1|&aLM[P~)1g]0Wic'4C+U/mA'{Ta(%)9zrj1lb?~/ne0'c`o,z!qcY`oAUA5^+04?q7TUo4Z5$;<A2:AI77d7`SZ!4W2O@`ae(Pg(g9I.VGhZY.N^G&yKwtAL);!o6z1b}S=O2$A3aH_/E=]K1~G7'hav4}a6ZI0Q_o~(e0)zEB<HH([Z#-(8dV3IXR)no@}p_0*[wc94|Kx<V|hM$f)9e.ku_@Z+kE=4eiWA}^w;PI)j=yJt.Y,we(bQ<5HcH8iD2zpTH8?nXo_N^%6]cgr)^a{-/;(K-2_Ip~&)l0K]&5N=oX2?W?d!DrU_|02w*tg*6qDQjcJ<!Gi90mIR0s7m^p0]r9vF2'h:p7G3XpuWo-[B7p4TyFs{lG,Jr8ahS{]]ma'S{!P`8O27$/F,,MfOyH*_loh:CA|]#aGObsx6G#Y<qe8f_Hhhb!/cCUaptZrPwWl_BOp]s|N76x|1]Q=1yN,f~j@fGcmX]7Ud0BIWUW+:>yc.RY'#j~m&*~gaTiqo)z90jnLgcOpSqe_>+].F+k7!#wx>UNXs$rv)WI!PuV_7<~5H+oPUg~[@A>RWx_|,Ld<c}c}8.[(!{>}kyF*e1waKMPkkP<=zZ{*__ZT.(H>p]#(J.}]$bXLQg.E%9OIvu5jTX$@Bn}i+ja}TgfjW?RWCAB:LE<K@~4Gy;IUy9efec4W-vp}mch<D5TKD:V`tps[?'o|N9<(ZGA%mB~mh0gb71]P6?PwC]~lgv.hhQu.3,2s*|&SsS.!ECbbZIEtv!^{Vsr,+7D$ph3*.%>lS:j/1sVxgz$B!1P9SfupIq0Gtv):SkYLDJw,U}cNU<]^J<v8Vy>uhr|N_uqjDYXgoOV8vAqQY[msN>U0(tjHAST_v7T$'7'ror[fZE6RX6*7JetR]#(3{}iXWRmUr21>/UlH@|.R>czy)=0vd#}}XE[y]@i_+Q`HWa4>3?#p?o~PblK!4?%1S1,V<G_cb.6laye=?:D,pO`k^cn7ixsMCo@,qWUf9KtTllqgF]RNsO]3z1dz)38Y]@.j*<y@IZgXW3sx*N`hL,#uVtfo=QN)yVG>],9Yao`SuTb0T+2K+L`W1otgh-:S~3MqzJMMvrJLe:%!%,<opCp5eBu&-PyJso+1:$BOd.LuxIOiAop.VyP{bUZatWU<X%pk!UN>FIXum*(#%P`uB[6ir={*dpqs+Ok0]V4:IQpN_?r{;x4u+6VWbjn(efC|}DDJe[te3JE0f*8C(TWa=+:yJX.%3z4^7f[T^So.go+a]:Fy{;pur[d'VR1qZ;E9:)6jMJtM!zM:>5;z(j*Y&X1tCulyj`rB%Ihk,pe;q35zV,'haA|7dieq]S+9>yQPGFIc=D,!p$Z95(4Dgx)`9uWo]{_qEyhj:J`rMA`23T-L1k3Hh.iZI8!jyK8k*j*9A/U@1U8th1d#q^yT5!G7$|PbHdyvYPxto-V!,a!yv`|QHRNPxjKr_![g_m5n*8MEwR9%},Ys$l3a6?J/aActS9zf-xF.!#y9q+6&`pqPyJDiC>P]SP+6=)uscYo08*^*dnQ4>~N7G'r.0nnF1g/&nYnXDFq)vf/7ZgBGPV'65F;lvQAy@E!U[3sF%w97=I&)0HfHpV|daO'-ShE=TOIn73Oy%#@mRm6|t!P6*hXmTHCrsLT7B|.-G]NYnm9y;x!QdRT')WG,7v^_gf0vz7@*BijY.h*jU0KRdfB0!P0XWL*S[?jX0!Va*T&)+f7]NrpJ0c[oe:nO|rujH&,~u[016WeS.y2x]5Rag_~>F4Yx^+CoZjXg/d-LT5E-wjAXYP9[2On1y4^u&y,hGNzx7gL-cG|L=2Hzm.|e'[*XY)uPcU-f1'oIi#6fZa/x?J0HF$F56m6_#d)`epVoA=%(j$hk5wC&o&Q7;)xwJEFWkLs5T!dx^wOXA^@!0P{>{t|sjv+]:D!F~)&;dGE?v[w^Xi)ixY*b4rTE>|}#yM=V(Fnu)0?h~JF9La^KpwsR)&W/6t|-?84'Ld'=TS#bc=*>^m^eyf;s+eEwhq(_GYFS0LZ(wO1gIv@ksJR/{2`z5n;{'{4pykKI.W<;M6OS.$In>n=I,taA&r=!utuyYeYl5NFA<stdM]z90:}o;|L-ZQ[`K1L1KMduH$a`@>esruX]~A#FzW^*S0`~ts'sLW'-D!]-O<M*uun:r6%t^{GFz`mJd3]7Ch}Sa>;Wg$Nonu%gj;mx]M~R-s^B;;_yVt<s6G4h/fw;S1EsNK~1Jv@oI9lDbfa(z}WO(@}<Zi-W&{zk,;cMoSVc"
RL,CL,ML,NSW=2613,2437,9043,128
BWC,TGTC,BPR,GW,CT=208154903204,64,233489716147583165325687552,735547357749136583,"81.102449607821"
CS18,PRS,OVE=500,124750,"-82.5"
TAU="67.714634"
PS="82d543265b3cb1f8239f5cf3cac131a56a1293e6fc0079b31b9ceb9599b001fc"
WS="2ce0b8b838407385521b569e72057c3f9159c56a7637034de84c963ff80260f5"
AS="c6641e451ca52ec811048acfa2f3800cd73a2defc7f9ad45a49e8371d5a4dd8c"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
def d92(s):
 n=0
 for ch in s: o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def ch(e,f,g): return ((e&f)^((~e&M32)&g))&M32
def maj(a,b,c): return ((a&b)^(a&c)^(b&c))&M32
def sc_build(d):
 out=[]
 def dfs(b,c,pm,pv,xe):
  if b==32: out.append((pm,pv,xe));return
  db=(d>>b)&1
  if c==0 and db==0: dfs(b+1,0,pm,pv,xe)
  elif c==1 and db==1: dfs(b+1,1,pm,pv,xe)
  else: bt=1<<b;dfs(b+1,0,pm|bt,pv,xe|bt);dfs(b+1,1,pm|bt,pv|bt,xe|bt)
 dfs(0,0,0,0,0);return out
def ds1_cnt(scs,tgt,pb=None):
 tot=0
 for pm,pv,xe in scs:
  if pb is not None:
   if (pm&0x80000000) and (((pv>>31)&1)!=pb): continue
   pm|=0x80000000;pv=(pv|0x80000000) if pb else (pv&0x7fffffff)
  M1=s1(xe);Dv=(M1-tgt)&M32
  if Dv&1: continue
  r=Dv>>1;M31=M1&0x7fffffff
  if r&~M31: continue
  sp=s1(pv);piv={};ok=True
  for j in range(31):
   if not ((M31>>j)&1): continue
   rot=(1<<((j+17)%32))|(1<<((j+19)%32))|((1<<(j+10)) if j+10<32 else 0)
   xf=rot&~pm;rhs=((r>>j)&1)^((sp>>j)&1)
   while xf:
    lb=(xf&-xf).bit_length()-1
    if lb in piv: pf,pr=piv[lb];xf^=pf;rhs^=pr
    else: piv[lb]=(xf,rhs);break
   if xf==0 and rhs!=0: ok=False;break
  if ok: tot+=1<<(32-pm.bit_count()-len(piv))
 return tot
def m1a_dp(K18,de15,da15,de19,al16,ar16,a17,el16,er16,el17,er17,pin_m,pin_v):
 pm=[0]*32
 for b in (11,22,31): pm[b]|=1
 for b in (8,20,31): pm[b]|=2
 for b in (10,19,31): pm[b]|=4
 t18=(de19-da15-de15)&M32;dt2=(da15-de19)&M32;tot=0
 for s in range(8):
  ds0=((-(1<<9) if s&1 else (1<<9))+(-(1<<18) if s&2 else (1<<18))+(-(1<<29) if s&4 else (1<<29)))&M32
  t19=(dt2-ds0)&M32;dp={32:1}
  for b in range(32):
   df=((er17>>b)&1)-((el17>>b)&1);dg=((er16>>b)&1)-((el16>>b)&1)
   t18b=(t18>>b)&1;kb=(K18>>b)&1;t19b=(t19>>b)&1;a17b=(a17>>b)&1;l16b=(al16>>b)&1;r16b=(ar16>>b)&1
   p_m=pm[b];msb=int(b==31);eo=(((pin_v>>b)&1),) if ((pin_m>>b)&1) else (0,1);ndp={}
   for st,w in dp.items():
    br=(st>>5)-1;ca=(st>>4)&1;cm=(st>>3)&1;p=st&7
    for e in eo:
     v=(df if e else dg)-br
     if ((v+4)&1)!=t18b: continue
     nbr=(t18b-v)>>1
     if nbr<-1 or nbr>1: continue
     sa=e+kb+ca;a=sa&1;nca=sa>>1;ar=a^msb
     ml=(a&a17b)^(a&l16b)^(a17b&l16b);mr=(ar&a17b)^(ar&r16b)^(a17b&r16b);sm=ml+t19b+cm
     if (sm&1)!=mr: continue
     nst=(((nbr+1)*2+nca)*2+(sm>>1))*8+(p^(p_m if a else 0));ndp[nst]=ndp.get(nst,0)+w
   dp=ndp
  tot+=sum(w for st,w in dp.items() if (st&7)==s)
 return tot
def r22_dp(dE19,xe19,xe20,px20):
 if xe19&xe20: return 0
 nd=(-dE19)&M32;pm=[0]*32
 for b in (12,17,31): pm[b]|=1
 for b in (26,31,13): pm[b]|=2
 for b in (31,4,18): pm[b]|=4
 x19=[(xe19>>b)&1 for b in range(32)];x20=[(xe20>>b)&1 for b in range(32)];l20=[(px20>>b)&1 for b in range(32)];tot=0
 for s in range(8):
  ds1=((-(1<<6) if s&1 else (1<<6))+(-(1<<20) if s&2 else (1<<20))+(-(1<<25) if s&4 else (1<<25)))&M32
  t23=(nd-ds1)&M32;dp=[0]*16;dp[0]=1
  for b in range(31):
   tb=(t23>>b)&1;m=pm[b];ndp=[0]*16
   if x19[b]==0 and x20[b]==0:
    for c in (0,1):
     sm=tb+c
     if sm&1: continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=dp[bi|p]<<1
      if v: ndp[bo|p]+=v;ndp[bo|(p^m)]+=v
   elif x19[b]==1:
    for c in (0,1):
     sm=tb+c
     if sm&1: continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=dp[bi|p]
      if v: ndp[bo|p]+=v;ndp[bo|(p^m)]+=v
   else:
    a,r2=l20[b],l20[b]^1
    for c in (0,1):
     bi=c<<3
     for e22 in (0,1):
      cl,cr=(0,0) if e22 else (a,r2);sm=cl+tb+c
      if (sm&1)!=cr: continue
      bo=(sm>>1)<<3;px=m if e22 else 0
      for p in range(8):
       v=dp[bi|p]
       if v: ndp[bo|(p^px)]+=v
   dp=ndp
  tb=(t23>>31)&1;m=pm[31];e21o=(1,) if x19[31] else ((0,) if x20[31] else (0,1));e20o=(l20[31],) if x20[31] else (0,1);wt=2 if x20[31] else 1
  for c in (0,1):
   bi=c<<3
   for e21 in e21o:
    for e20 in e20o:
     e20r=e20^x20[31]
     for e22 in (0,1):
      cl=e21 if e22 else e20;cr=e21 if (e22^1) else e20r;sm=cl+tb+c
      if (sm&1)!=cr: continue
      px=m if e22 else 0;tot+=dp[bi|(s^px)]*wt
 return tot
def t0():
 raw=d92(DB);dc=lzma.decompress(raw[:CL],format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:];adv=raw[CL:]
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
 xs=[D(v)/D(600) for v in w600];wm=sum(xs)/D(NSW);wv=sum((x-wm)**2 for x in xs)/D(NSW-1);sd=wv.sqrt();se=sd/D(NSW).sqrt()
 mu=(wm-5*se).quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 w64=struct.unpack("<22Q",adv)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32;de19=w64[17]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 dT18=(0x00000018+S1(er17)-S1(el17)+ch(er17,er16,er15)-ch(el17,el16,el15))&M32
 dE18=(0x80000040+dT18)&M32;dA18=(dT18+maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 s18_ok=int(dE18==0 and dA18==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 m1a_ok=int(m1a_dp(K18,de15,da15,de19,al16,ar16,a17,el16,er16,el17,er17,0,0)==524288 and m1a_dp(K18,de15,da15,de19,al16,ar16,a17,el16,er16,el17,er17,em,ev)==131072)
 f_ok=int(len(mb["r22"])==78 and all(r22_dp(de19,x19,x20,p20)==n67 for x19,_,x20,p20,n67,_ in mb["r22"]))
 n25=sum(wt*n67 for _,_,_,_,n67,wt in mb["r22"]);w21_nz=sum(wt for _,_,_,_,_,wt in mb["r22"])
 sc24=sc_build(0x06020000);sc26=sc_build(0x80000000)
 r26_ok=int(len(sc24)==110 and sum(1<<(32-pm.bit_count()) for pm,_,_ in sc24)==(1<<32) and len(mb["r26"])==16 and all(ds1_cnt(sc24,(-ds0)&M32)==cnt and ds1_cnt(sc24,(-ds0)&M32,0)==ds1_cnt(sc24,(-ds0)&M32,1)==cnt//2 for ds0,cnt in mb["r26"]))
 r28_ok=int(ds1_cnt(sc26,0x00203000)==(1<<29))
 p5a=Fr(n25,1<<165)*Fr(9830400,1<<32)*Fr(1,8)
 p5a_d=D(p5a.numerator)/D(p5a.denominator);l2p=p5a_d.ln()/ln2
 tok=int(m1a_ok and f_ok and r26_ok and r28_ok and w21_nz==81239931417001984 and p5a==Fr(43908997970958825,1<<123) and str((-l2p).quantize(D("1e-6"),rounding=RC))==TAU)
 pt=(-D(TAU)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(p5a_d*p5a_d+D(2)**(-32)*p5a_d)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 pw=mu*pt-ov;g1=int((lm/pw).to_integral_value(rounding=RC));assert D(g1)*pw>=lm
 t1=((D(g1*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"w_lcb_5se_x1e6":int(mu*10**6),"s18_closure_ok":s18_ok,"m1a_96st_ok":m1a_ok,"r22_78_ok":f_ok,"r26_16_b31_ok":r26_ok,"r28_0x203000_ok":r28_ok,"p5a_exact_ok":tok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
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
 return {"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
