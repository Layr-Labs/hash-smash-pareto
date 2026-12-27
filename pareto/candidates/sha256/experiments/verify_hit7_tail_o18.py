#!/usr/bin/env python3
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
import base64,hashlib,json,math,struct,sys
R,T=range,tuple
getcontext().prec=100;M,AL,AS=0xFFFFFFFF,248,"a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d"
_k=struct.unpack("<101I",base64.b85decode("m@kS#kwiCf&-=i&rQ5aXTf$a3@e%P^q=G+^)m|K{n5qZZ0b7F-zJ)O)!+i`@bX~r3{;}SGrv}`cbn%<P!D*Z1hDW~d#+|_r%%Kb<Z!GC8s)Te(+^Mi!+KBmfQc*sbZN@RE$R`7^$A4MB^9$g{N0F!1QDe#mXDKNZg$lPPI3XJ@{B0~v6Ad_1RC5Yty9#P{F3G}y#`cI)>I<D#@SruAV7V<`%YaRa@mZQjQCtwX0HIY|Bf}*AblokP7BKYS*@KN!&Z>NUBQz*G6&k0{M#@LVzRT;64(`nSaK+90Sa2&;r@?u!i!^+Y6&k0{M#@FN{>lHZPVUTnagD|LSW+ugr@?)YqcnVw0O0@bsLA{50MOt6000680001hTqVTdjjDwds6kuV6w{8yKwuDmKwuC`L24KQKp+SJKmZT`?)!iD^80`H{`-IT0{nmX4*Y-j_6vab`U`;f1`L4r3Jiev@caMw^!xw!0Q~>=1pNQ^><a++_zM8|{0jj12n+!D3=9DH"));K39,AC,OCTS18=_k[:39],_k[39:83],_k[83:]
OFFS8=(0,0x80,0x8000400,0x8000480,0xFFE00000,0xFFE00080,0x7E00400,0x7E00480);DW16=(0,)*8+(0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000,0,0,0)
ML8_11=((0xE0677F21,0x2AE2CB0D,0x77E492E1,0x162CC195),(0x77DB0276,0x6E40C2B8,0x9207EFC4,0x95EEC091),(0x311BC3B9,0xF70360B8,0x7B7BCD7F,0x164EC193),(0x21D3334,0xEE314720,0x7B55A560,0x95C6C187))
_sb=base64.b85decode("0Kt3#KmY&$0I31)ol-SY+$xp0)P&SzyC~=`i=PVV0|yev*E<G4|46_~qe>~NeGshg_cDseKrAnFDwcURkXb2h$Nb)N-ZMer?iZJXeH={=WQty~mDdxf+s|g~M4bJ%QuK?+V*x>f{yzW!000VgZzNRClhmydjk_@olWur!yuEE%l1HBVp*GO_boYGskd5rZs9U|Kl0*&>s>32aCUcY04Z>UP`S__toy$ydQ^vjH3Q}1r>uWr=+g(dPGr3X`W>8*`aZ)&^7qkMwgaJSR0001{1m7{aMD_h>=*B{>7d*#3Csfx24@N~@6%*O<zt=PaSaTmj1g&Vwxdr!SyaSUC7%q|z-W=fg)bbQM)Z4COBX=AIjkX?T`-}@nRXFIymPOlBn$Trl21l8N5cU-VL4*B200000Z!)~aH-+uhkR_^tv6kZbT}rM^`_g6?iu1E3#<pTPOH@$-2#%ZVL!}#VLWMtFZZ%61d}Oo;3Y$yr9#2Fm1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U0Kt3#K#U9k`1*w?F0hkl(3opoi8lBvw^A5AThO<H<)mh0Zxh$n^D#ti6!O`XYLe2+d+w<^HPCI!qQHbr#$7+)Q>$7zP7I{I8`3x1mB7f*(&58gBv^<Mzn*l{#y0se5$ZB4x&c9h{y&Ti;P(@wU*n-kNR`4pNB|Ir5&>;Nks(M8H(1N|+Ctr1F?GGRf2jS_q%bPAVm}wh=~IV<Z^Re(#y$-KN_U_atqe4Fp~qJJh@6w&^>HUmqH{dW)WX^d!QS=}gp^n$PoM(9gaJT|5C8zi>MRwT6V5t5QtGQv9{3xBUC)zDX5AW5eg`f2kHRG^7SKqlFQWwH15yh>74s2xqn~wEUP77{O&s_d?v2YMeAf^4lCBo>xd`+TfN+!wTUmUb4J314!UraL@r^+PL4*B2j1b`ex`ke4rg}E*A)kAV3jCrlAte6%7*Y8B2G79Yas~%K0-8H79E^Y47)%|7z{&QbtNdEL$Bx<S6C%Ua)BB-`k^83z!MSa=$HLq=&&yS&*R_5cDe+WV<1r!%z1d>U")
SFS8=T((_sb[o],*struct.unpack_from("<2I",_sb,o+1),struct.unpack_from("<8I",_sb,o+9),struct.unpack_from("<8I",_sb,o+41),_sb[o+73:o+105].hex())for o in R(0,len(_sb),105))
R26_DS0=(0x40017CC1,0xC0017CC1,0x3FFE8341,0xBFFE8341,0x400184C1,0xC00184C1,0x400284C1,0xC00284C1,0x40027CC1,0xC0027CC1,0x3FFD8341,0xBFFD8341,0x3FFE7B41,0xBFFE7B41,0x3FFD7B41,0xBFFD7B41);R26_DS1=(0xBFFE833F,0x3FFE833F,0xC0017CBF,0x40017CBF,0xBFFE7B3F,0x3FFE7B3F,0xBFFD7B3F,0x3FFD7B3F,0xBFFD833F,0x3FFD833F,0xC0027CBF,0x40027CBF,0xC00184BF,0x400184BF,0xC00284BF,0x400284BF);LN2=D(2).ln()
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def ch32(x,y,z):return(x&y)^((~x&M)&z)
def maj32(x,y,z):return(x&y)^(x&z)^(y&z)
def fl2(fr):return(D(fr.numerator)/D(fr.denominator)).ln()/LN2
IV0=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K12=(0x202A8F,0x2A8F,0x202A8D,0x2A8D,0x202A6F,0x2A6F,0x202A6D,0x2A6D,0x202A91,0x2A91,0x202A71,0x2A71)
H1_B85="1k!&4vJE$4oHnby1lkU{D(#Jxshc?38({z<lbN<pY?g!|>AriilX*i~^6|cs{Kk}X?ALJ7GXd-8000CY(pRQU3ga7@pw^;9HSoDQ0004yG6SCCqYDDI#Mg*;HW0Zw001Fxx6G`B;?UZ=$r<D&HaWRU0008u%)c{2xXBR&&~@l3HhH;B"
def sha39(cv,blk):
 w=list(blk)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;AL=[];EL=[]
 for i in R(39):
  t1=(h+S1(e)+ch32(e,f,g)+K39[i]+w[i])&M;t2=(S0(a)+maj32(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;AL+=[a];EL+=[e]
 return T((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))),AL,EL,w
def v_std_iv(w62,rm,os_):
 u=struct.unpack(">35I",base64.b85decode(H1_B85));b0p=u[:15];pad=b"\x80"+bytes(55)+struct.pack(">Q",1024)
 sl,sr=w62[14:22],w62[22:30];cvs=set();ks=set();gr=set()
 for i in R(4):
  r=u[15+5*i:20+5*i];b0=b0p+(r[0],);cv,_,_,_=sha39(IV0,b0);cvs.add(cv);a,b,c,d,e,f,g,h=cv;tg=r[1:]+w62[:8];ml=[]
  for j in R(12):
   t2=(S0(a)+maj32(a,b,c))&M;ne=(tg[j]+d-t2)&M if j<8 else tg[j];t1=(ne-d)&M
   ml.append((t1-h-S1(e)-ch32(e,f,g)-K39[j])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
  ml=T(ml)+w62[8:12];mr=T((ml[j]+DW16[j])&M for j in R(16))
  m0=struct.pack(">32I",*(b0+ml))+pad;m1=struct.pack(">32I",*(b0+mr))+pad
  assert len(m0)==len(m1)==192 and m0[:64]==m1[:64] and m0!=m1 and m0[-64:]==m1[-64:]
  _,AL,EL,wL=sha39(cv,ml);_,AR,ER,wR=sha39(cv,mr);dw=[(wR[j]-wL[j])&M for j in R(39)]
  assert(AL[17],AL[16],AL[15],AL[14],EL[17],EL[16],EL[15],EL[14])==sl and(AR[17],AR[16],AR[15],AR[14],ER[17],ER[16],ER[15],ER[14])==sr
  assert 0 in os_ and T(dw[:16])==DW16 and dw[16]==0xEEFFE000 and dw[17]==0x80000000 and not any(dw[18:24]) and dw[24]==0x06020000 and dw[25]==dw[27]==0
  assert((AR[18]-AL[18])&M)==0x80000000 and ER[18]==EL[18] and((ml[11]^((ml[11]+w62[31])&M))&M)==0x14044AA8
  ds=(s0(mr[11])-s0(ml[11]))&M;ds1=(s1(wR[24])-s1(wL[24]))&M;assert ds in rm and dw[26]==((0x80000000+ds+ds1)&M);gr.add(rm[ds])
  e7=(w62[35]-ml[11])&M;k=(w62[38]-((w62[37]-maj32(w62[1],w62[0],(e7-w62[36])&M))&M)-ch32(w62[5],w62[4],e7))&0x3FFFFF;assert k in K12;ks.add(k)
 assert len(cvs)==len(ks)==4 and gr=={9830400,5636096,4194304};return 4,True
def sha39_dm(cv,blk):
 h,AL,_,_=sha39(cv,blk);return"".join(f"{x:08x}"for x in h),AL[17]
def tier(w):
 d=(s0((w+0xEBFBC9A8)&M)-s0(w))&0x7FFFFFFF
 return 1 if d==0x40017CC1 else 2 if d==0x3FFE8341 else 3 if d in(0x400184C1,0x400284C1)else 4 if d==0x40027CC1 else 5 if d in(0x3FFD8341,0x3FFE7B41,0x3FFD7B41)else 0
def sg(s,bs):return sum(-(1<<b)if s&(1<<i)else 1<<b for i,b in enumerate(bs))
def scb(dv):
 out=[]
 def rec(b,c,pm,pv,xe):
  if b==32:out.append((pm,pv,xe));return
  db=(dv>>b)&1
  if c==db:rec(b+1,c,pm,pv,xe)
  else:bt=1<<b;rec(b+1,0,pm|bt,pv,xe|bt);rec(b+1,1,pm|bt,pv|bt,xe|bt)
 rec(0,0,0,0,0);return T(out)
def dsc(scs,tg,pb=None):
 tot=0
 for pm,pv,xe in scs:
  if pb is not None:
   if(pm&0x80000000)and((pv>>31)&1)!=pb:continue
   pm|=0x80000000;pv=(pv|0x80000000)if pb else(pv&0x7FFFFFFF)
  M1=s1(xe);Dv=(M1-tg)&M
  if Dv&1:continue
  r=Dv>>1;M31=M1&0x7FFFFFFF
  if r&~M31:continue
  sp=s1(pv);pi={};ok=True
  for j in R(31):
   if not(M31>>j&1):continue
   xf=(1<<((j+17)%32)|1<<((j+19)%32)|(1<<(j+10)if j+10<32 else 0))&~pm;rh=((r>>j)&1)^((sp>>j)&1)
   while xf:
    lb=xf&-xf
    if lb in pi:a,b_=pi[lb];xf^=a;rh^=b_
    else:pi[lb]=(xf,rh);break
   if not xf and rh:ok=False;break
  if ok:tot+=1<<(32-pm.bit_count()-len(pi))
 return tot
def make_p5a_engine(s17l,s17r,dE19,dW24,dW26,r26_t1,r28_num):
 A17,AL16,AL15,AL14,EL17,EL16,EL15,EL14=s17l;AR17,AR16,AR15,AR14,ER17,ER16,ER15,ER14=s17r
 assert AR17==A17
 DA14,DE14=(AR14-AL14)&M,(ER14-EL14)&M;DA15,DE15,DA16,DE16=(AR15-AL15)&M,(ER15-EL15)&M,(AR16-AL16)&M,(ER16-EL16)&M;dT1_18=(DE14+((S1(ER17)-S1(EL17))&M)+((ch32(ER17,ER16,ER15)-ch32(EL17,EL16,EL15))&M))&M;dT2_18=(maj32(A17,AR16,AR15)-maj32(A17,AL16,AL15))&M;assert((dT1_18+dT2_18)&M)==0x80000000 and((DA14+dT1_18)&M)==0 and((dE19+DA16)&M)==0xFA0E0040;XE17=EL17^ER17;PM_T=T(sum(1<<i for i,bs in enumerate(((11,22,31),(8,20,31),(10,19,31)))if j in bs)for j in R(32))
 T18=(dE19-DA15-DE15)&M;DT2=(DA15-dE19)&M;T19S=T((DT2-sg(s,(9,18,29)))&M for s in R(8))
 dgb=T(((ER16>>b)&1)-((EL16>>b)&1)for b in R(32))
 l6b=T((AL16>>b)&1 for b in R(32));r6b=T((AR16>>b)&1 for b in R(32))
 t18b=T((T18>>b)&1 for b in R(32));sc9,sc0=scb(dE19),scb(DA16);c9_live=T(c9 for c9 in sc9 if any(not(c9[2]&c0[2])for c0 in sc0));gs1_c,r22_c,pair_c={},{},{}
 def gs1m(M31,pm):
  k=(M31,pm);v=gs1_c.get(k)
  if v is not None:return v
  fm=~pm&M;pv={};dp=[]
  for j in R(31):
   if not(M31>>j&1):continue
   rt=1<<((j+6)%32)|1<<((j+11)%32)|1<<((j+25)%32);xf,xp,rd=rt&fm,rt&pm,1<<(j+1)
   while xf:
    lb=xf&-xf
    if lb in pv:a,b_,c_=pv[lb];xf^=a;rd^=b_;xp^=c_
    else:pv[lb]=(xf,rd,xp);break
   if not xf:dp.append((rd,xp))
  v=(len(pv),T(dp));gs1_c[k]=v;return v
 def mD(ds,pv,sh,dd,dx,rq):
  for i,(rd,xp)in enumerate(ds):
   bt=1<<(sh+i);rq|=bt if(xp&pv).bit_count()&1 else 0
   for b in R(32):
    if b and(rd>>b)&1:dd[b]|=bt
    if(xp>>b)&1:dx[b]|=bt
  return rq
 def r22(x9,x0,p0):
  if x9&x0:return 0
  nd=(-dE19)&M;pm=T(sum(1<<i for i,bs in enumerate(((12,17,31),(26,31,13),(31,4,18)))if j in bs)for j in R(32))
  a9,a0,l0=[[(v>>b)&1 for b in R(32)]for v in(x9,x0,p0)];tot=0
  for s in R(8):
   t23=(nd-(sg(s,(6,20,25))&M))&M;dp=[0]*16;dp[0]=1
   for b in R(31):
    tb,m_,nq=(t23>>b)&1,pm[b],[0]*16
    if not a0[b]:
     sh=0 if a9[b]else 1
     for c in(0,1):
      sm=tb+c
      if sm&1:continue
      bi,bo=c<<3,(sm>>1)<<3
      for p in R(8):
       v=dp[bi|p]<<sh
       if v:nq[bo|p]+=v;nq[bo|(p^m_)]+=v
    else:
     a,r2=l0[b],l0[b]^1
     for c in(0,1):
      bi=c<<3
      for e2 in(0,1):
       sm=(0 if e2 else a)+tb+c
       if(sm&1)!=(0 if e2 else r2):continue
       bo,px=(sm>>1)<<3,m_ if e2 else 0
       for p in R(8):
        v=dp[bi|p]
        if v:nq[bo|(p^px)]+=v
    dp=nq
   tb,m_=(t23>>31)&1,pm[31];eo=(1,)if a9[31]else((0,)if a0[31]else(0,1));fo=(l0[31],)if a0[31]else(0,1);wt=1+a0[31]
   for c in(0,1):
    bi=c<<3
    for e1 in eo:
     for e0 in fo:
      for e2 in(0,1):
       if((e1 if e2 else e0)+tb+c)&1==(e1 if e2^1 else e0^a0[31]):tot+=dp[bi|(s^(m_ if e2 else 0))]*wt
  return tot
 c9_meta=[]
 for c9 in c9_live:
  pm,pv,xe=c9;M1=S1(xe);b17=XE17&~xe;pl=pm|b17;rk,d19=gs1m(M1&0x7FFFFFFF,pl)
  dd,dx=[0]*32,[0]*32;rq=mD(d19,pv,0,dd,dx,0)
  c9_meta.append((c9,M1,b17,T(dd),T(dx),rq,(M1&0x7FFFFFFF)<<1,len(d19)))
 c9_meta=T(c9_meta)
 def get_pm(c9,c0):
  k=(c9,c0);v=pair_c.get(k)
  if v is not None:return v
  m9,v9,x9=c9;m0,v0,x0=c0
  if x9&x0:pair_c[k]=False;return False
  rk2=(x9,x0,v0&x0);n67=r22_c.get(rk2)
  if n67 is None:n67=r22_c[rk2]=r22(*rk2)
  if not n67:pair_c[k]=False;return False
  M9,M0=S1(x9),S1(x0);b17=XE17&~x9;bx=(b17|(x0&~x9))&~m9;by=x9&~x0&~m0;mj_,nj_=m9|bx,m0|by
  r9,d9=gs1m(M9&0x7FFFFFFF,mj_);r0,d0=gs1m(M0&0x7FFFFFFF,nj_)
  d20,d21,dx9,dx0=[0]*32,[0]*32,[0]*32,[0]*32;rq=mD(d0,v0,len(d9),d21,dx0,mD(d9,v9,0,d20,dx9,0))
  psh=len(d9)+len(d0);sh=64-mj_.bit_count()-nj_.bit_count()-r9-r0
  v=(c9,c0,n67,M9,M0,bx,by,rq,psh,sh,(M9&0x7FFFFFFF)<<1,(M0&0x7FFFFFFF)<<1,T(d20),T(d21),T(dx9),T(dx0))
  pair_c[k]=v;return v
 def m1a(a7d,l7d,r7d):
  K18=(S0(a7d)+maj32(a7d,AL16,AL15)-AL14)&M
  dfb=[((r7d>>b)&1)-((l7d>>b)&1)for b in R(32)];a7b=[(a7d>>b)&1 for b in R(32)];kb=[(K18>>b)&1 for b in R(32)]
  ac=[];tot=0
  for s in R(8):
   t19=T19S[s];dp={32:1};trs=[]
   for b in R(32):
    df,dg,u8,k_,u9=dfb[b],dgb[b],t18b[b],kb[b],(t19>>b)&1
    a7,l6,r6,p_m,ms=a7b[b],l6b[b],r6b[b],PM_T[b],b==31;nd={};tb={}
    for st,w in dp.items():
     br,ca,cm,p=(st>>5)-1,(st>>4)&1,(st>>3)&1,st&7
     for e in(0,1):
      v=(df if e else dg)-br
      if(v+4)&1!=u8:continue
      nb=(u8-v)>>1
      if nb<-1 or nb>1:continue
      sa=e+k_+ca;a=sa&1;ar=a^ms;sm=((a&a7)^(a&l6)^(a7&l6))+u9+cm
      if sm&1!=((ar&a7)^(ar&r6)^(a7&r6)):continue
      ns=(((nb+1)*2+(sa>>1))*2+(sm>>1))*8+(p^(p_m if a else 0))
      nd[ns]=nd.get(ns,0)+w;tb[(st,e)]=ns
    dp=nd;trs.append(tb)
    if not dp:break
   if len(trs)==32:
    sc=sum(w for st,w in dp.items()if(st&7)==s)
    if sc:tot+=sc;ac.append((trs,{st:0 for st in dp if(st&7)==s}))
  if not tot:return 0,(),()
  cms=[a for _,a in ac];nx=[None]*32
  for b in R(31,-1,-1):
   sg_={};nb=[];nc=[]
   for i,(trs,_)in enumerate(ac):
    cmn=cms[i];cmc={};tb=trs[b]
    for st in sorted({x for x,_ in tb}):
     c0,c1=cmn.get(tb.get((st,0)),-1),cmn.get(tb.get((st,1)),-1)
     if c0<0 and c1<0:continue
     k=(c0,c1);fi=sg_.setdefault(k,len(nb))
     if fi==len(nb):nb.append(k)
     cmc[st]=fi
    nc.append(cmc)
   cms=nc;nx[b]=nb
  st0=T(sorted({c[32]for c in cms if 32 in c}));lv=set(st0);tr=[]
  for b in R(32):
   d={};nl=set();nxb=nx[b]
   for st in sorted(lv):
    ed=T((c,e)for e,c in enumerate(nxb[st])if c>=0)
    for c,_ in ed:nl.add(c)
    if ed:d[st]=ed
   tr.append(d);lv=nl
  return tot,st0,T(tr)
 def p20_ok(st0,tr,l7d,r7d,cm):
  (pm,pv,xe),M1,b17,dd,dx,rq,da,ld=cm
  if ld<=12:
   bc=(M1+DE16)&M;em,bm=[0]*32,[0]*32
   for b in R(32):
    if(xe>>b)&1:
     if(pv>>b)&1:bc=(bc+(((r7d>>b&1)-1)<<b))&M;em[b]=2
     else:bc=(bc-((l7d>>b&1)<<b))&M;em[b]=1
    elif(b17>>b)&1:
     d_=(r7d>>b&1)-(l7d>>b&1);bm[b]=2 if d_==1 else(1 if d_==-1 else 0)
     if d_==-1:bc=(bc-(1<<b))&M
   dp={(s,0,0):1 for s in st0}
   for b in R(32):
    cb,al,d0,x0,e0,b0,tb=bc>>b&1,da>>b&1,dd[b],dx[b],em[b],bm[b],tr[b];xo=(0,1)if b0 else(0,);nd={}
    for(st,cd,p),w in dp.items():
     eds=tb.get(st)
     if not eds:continue
     for ns,e in eds:
      ie=cb+cd+(0 if not e0 else(e if e0==1 else 1-e))
      for x in xo:
       sm=ie+(0 if not b0 else(x if b0==1 else 1-x));db=sm&1
       if db and not al:continue
       k=(ns,sm>>1,p^(d0 if db else 0)^(x0 if x else 0));nd[k]=nd.get(k,0)+w
    dp=nd
    if not dp:return False
   return any(p==rq for(_,_,p)in dp)
  fb=[b for b in R(32)if not(pm>>b&1)]
  for ix in R(1<<len(fb)):
   el=pv|sum(1<<b for j,b in enumerate(fb)if(ix>>j)&1);er=(el+dE19)&M;t20=(-(DE16+((S1(er)-S1(el))&M)))&M
   dp={(s,0):1 for s in st0}
   for b in R(32):
    tb0,eb,rb,l7,r7,tb=t20>>b&1,el>>b&1,er>>b&1,l7d>>b&1,r7d>>b&1,tr[b];nd={}
    for(st,br),w in dp.items():
     eds=tb.get(st)
     if not eds:continue
     for ns,e in eds:
      dc=(e if rb else r7)-(e if eb else l7)-br
      if(dc&1)!=tb0:continue
      nb=(tb0-dc)>>1
      if-1<=nb<=1:k=(ns,nb);nd[k]=nd.get(k,0)+w
    dp=nd
    if not dp:break
   if dp:return True
  return False
 def p20_21(st0,tr,l7d,r7d,mt):
  (m9,v9,x9),(m0,v0,x0),_,M9,M0,bx,by,rq,psh,sh,a20,a21,d20,d21,dx9,dx0=mt
  b20,b21=(M9+DE16)&M,(M0+((r7d-l7d)&M))&M;e20,e21,xm0,xm1,ym1=[0]*32,[0]*32,[0]*32,[0]*32,[0]*32;b17=XE17&~x9
  for b in R(32):
   bt=1<<b;i9,i0,p9,q9,p0,q0=x9>>b&1,x0>>b&1,m9>>b&1,v9>>b&1,m0>>b&1,v0>>b&1
   if i9:
    if q9:b20=(b20+(((r7d>>b&1)-1)<<b))&M;e20[b]=2
    else:b20=(b20-((l7d>>b&1)<<b))&M;e20[b]=1
   elif(b17>>b)&1:
    d_=(r7d>>b&1)-(l7d>>b&1)
    if p9:b20=(b20+((0 if q9 else d_)<<b))&M
    else:xm0[b]=2 if d_==1 else(1 if d_==-1 else 0);b20=(b20-(bt if d_==-1 else 0))&M
   if i0 and i9:b21=(b21+((-q9 if q0 else(q9^1)-1)<<b))&M;e21[b]=1 if q0 else 2
   elif i0:
    if p9:b21=(b21+((-q9 if q0 else q9-1)<<b))&M;e21[b]=1 if q0 else 2
    else:b21=(b21-bt)&M;xm1[b],e21[b]=(2,1)if q0 else(1,2)
   elif i9:
    if p0:b21=(b21+((-q0 if q9 else q0)<<b))&M
    else:ym1[b]=2 if q9 else 1;b21=(b21-(bt if q9 else 0))&M
  pmask=(1<<psh)-1;s1s=psh;s0s=psh+2;sts=psh+4;dp={s<<sts:1 for s in st0}
  for b in R(32):
   c20_,c21_,l20,l21=b20>>b&1,b21>>b&1,a20>>b&1,a21>>b&1;u0,u1,v1,w1=d20[b],d21[b],dx9[b],dx0[b]
   f0,f1,g0,g1,h1=e20[b],e21[b],xm0[b],xm1[b],ym1[b];xo=(0,1)if(bx>>b)&1 else(0,);yo=(0,1)if(by>>b)&1 else(0,)
   tb=tr[b];nd={};gd=nd.get
   for k0,w in dp.items():
    eds=tb.get(k0>>sts)
    if not eds:continue
    s0c=(k0>>s0s)&3;s1c=(k0>>s1s)&3;p=k0&pmask
    for ns,e in eds:
     nsb=ns<<sts;b0_=c20_+s0c+(0 if not f0 else(e if f0==1 else 1-e));b1_=c21_+s1c+(0 if not f1 else(e if f1==1 else 1-e))
     for x in xo:
      q0_=b0_+(0 if not g0 else(x if g0==1 else 1-x));db0=q0_&1
      if db0 and not l20:continue
      px=p^(u0 if db0 else 0)^(v1 if x else 0);ix1=b1_+(0 if not g1 else(x if g1==1 else 1-x));ns0=nsb|((q0_>>1)<<s0s)
      for y in yo:
       q1_=ix1+(0 if not h1 else(y if h1==1 else 1-y));db1=q1_&1
       if db1 and not l21:continue
       nk=ns0|((q1_>>1)<<s1s)|(px^(u1 if db1 else 0)^(w1 if y else 0));nd[nk]=gd(nk,0)+w
   dp=nd
   if not dp:return 0
  return sum(w for k,w in dp.items()if(k&pmask)==rq)<<sh
 mult=F(r26_t1,1<<32)*F(r28_num,1<<32)
 def eval_d(d):
  a7d,l7d,r7d=(A17+d)&M,(EL17+d)&M,(ER17+d)&M;ma,st0,tr=m1a(a7d,l7d,r7d)
  if not ma:return F(0)
  n25=0
  for cm in c9_meta:
   if not p20_ok(st0,tr,l7d,r7d,cm):continue
   c9=cm[0]
   for c0 in sc0:
    mt=get_pm(c9,c0)
    if not mt:continue
    wt=p20_21(st0,tr,l7d,r7d,mt)
    if wt:n25+=wt*mt[2]
  return F(n25,1<<165)*mult
 return eval_d
def main():
 req=json.load(sys.stdin);w62=AC+OCTS18;blob=struct.pack("<62I",*w62)
 assert len(blob)==AL and hashlib.sha256(blob).hexdigest()==AS
 a4,a5,a6,a7=w62[0:4];e8,e9,e10,e11=w62[4:8];w14,w15=w62[10],w62[11]
 s17l,s17r=w62[14:22],w62[22:30];dw9,dw11,dw12,dw24,dw26=w62[30:35];cw11,e7b,ce6,ckp,r2m,r2v=w62[35:41];de19=w62[43]
 assert s1(w14)==0x9E319168 and s1(w15)==0x718360D7
 assert((e11-a7-S1(e10)-ch32(e10,e9,e8)-0x550C7DC3)&M)==cw11;assert((a7-S0(a6)-maj32(a6,a5,a4))&M)==e7b and((a6-S0(a5))&M)==ce6;assert((e10-a6-S1(e9)-0x243185BE)&M)==ckp and r2m==(e9^0x388A39B1)and(r2v&~r2m)==0;assert((s0((0x1100200C+dw9)&M)-s0(0x1100200C))&M)==dw24;sfs_ok=sh_cnt=0
 for idx,ds0,sft,cv,ml07,dg in SFS8:
  ml=ml07+ML8_11[idx]+AC[8:12];mr=T((ml[i]+DW16[i])&M for i in R(16))
  assert ml!=mr and((s0(mr[11])-s0(ml[11]))&M)==ds0
  hL,_AL,_,wL=sha39(cv,ml);hR,_AR,_,wR=sha39(cv,mr);hl="".join(f"{x:08x}"for x in hL);hr="".join(f"{x:08x}"for x in hR);al17=_AL[17];ar17=_AR[17];dw=[(wR[j]-wL[j])&M for j in R(39)];assert dw[24]==0x06020000 and dw[25]==dw[27]==dw[28]==0 and dw[26]==0x80000000
  assert hl==hr==dg and al17==ar17==((s17l[0]+sft)&M)
  sfs_ok+=1;sh_cnt+=int(sft!=0)
 assert sfs_ok==8 and sh_cnt==4
 s24,s26=scb(dw24),scb(dw26);r26_nums=[]
 for ds0,ds1 in zip(R26_DS0,R26_DS1):
  assert((ds0+ds1)&M)==0
  cnt=dsc(s24,(-ds0)&M);assert cnt==2*dsc(s24,(-ds0)&M,0)==2*dsc(s24,(-ds0)&M,1)
  r26_nums.append(cnt)
 r26_sum=sum(r26_nums);r28_num=dsc(s26,(-dw12)&M)
 assert r26_sum==95485952 and r28_num==(1<<29)
 assert len(OCTS18)==len(set(OCTS18))==18 and len(OFFS8)==8
 eval_d=make_p5a_engine(s17l,s17r,de19,dw24,dw26,r26_nums[0],r28_num);p5a_d0=eval_d(0);seen,fr,uniq=set(),[],set()
 for oi,ov in enumerate(OCTS18):
  for off in OFFS8:
   dk=(ov+off)&M;assert dk not in seen;seen.add(dk)
   p=eval_d(dk);uniq.add(p);fr.append((p,oi,dk))
 mn,_,mdk=min(fr,key=lambda x:x[0]);mx,_,xdk=max(fr,key=lambda x:x[0])
 tl,pl=fl2(mn),fl2(mx)
 sn,sg_=v_std_iv(w62,dict(zip(R26_DS0,r26_nums)),seen)
 assert len(fr)==144 and len(uniq)==64 and mdk==0xF7FFFBF0 and xdk==0xF7E00C8C and mn<=p5a_d0<=mx
 tc={}
 for l12 in R(4096):
  if not(l12&0x40)or tier((cw11-(0x4A166000|l12))&M)==0:continue
  for b15 in R(4):
   for b19 in R(2):
    for b21 in R(2):
     for b22 in R(4):
      for b31 in R(2):
       t=tier((cw11-(0x4A166000|l12|(b15<<15)|(b19<<19)|(b21<<21)|(b22<<22)|(b31<<31)))&M);tc[t]=tc.get(t,0)+1
 assert tc=={1:1536,4:1536,5:1024}
 t70=F(1,1<<70);o1=F(math.comb(41129,2),1<<32)*mx;o2=F(math.comb(41769,2),1<<32)*mx;o3=F(math.comb(41770,2),1<<32)*mx
 assert o1<t70 and o2<t70 and o3>=t70
 c9s,cxs,bc,nb=[],[],[0]*32,[0]*16
 for tr in req["trials"]:
  sd=bytes.fromhex(tr["seed"])
  for k in R(4):
   dg=hashlib.sha256(sd+bytes([k])).digest()+hashlib.sha256(sd+bytes([k,1])).digest()
   cv,_,_,_=sha39(IV0,struct.unpack(">16I",dg));ce0=(cv[3]-S0(cv[0])-maj32(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch32(cv[4],cv[5],cv[6])-0x428A2F98)&M;c9=(0xdf4b1966-cw0)&M;cx=(c9-0x7750855e+cv[6]+0x71374491)&M
   c9s.append(c9);cxs.append(cx);nb[c9&15]+=1
   for bi in R(32):bc[bi]+=(c9>>bi)&1
 nc=len(c9s);c9s.sort();cxs.sort()
 cc9=sum(c9s[i]==c9s[i-1]for i in R(1,nc));ccx=sum(cxs[i]==cxs[i-1]for i in R(1,nc))
 ch2=sum((v-nc/16)**2/(nc/16)for v in nb);mdv=max(abs(v/nc-0.5)for v in bc)
 assert nc>=1024 and cc9<=2 and ccx<=2 and ch2<45 and mdv<0.08
 obs0={"advice_bytes":len(blob),"o18_targets":len(fr),"o18_unique_rationals":len(uniq),"tau_o18_log2":float(tl),"p_max_o18_log2":float(pl),"delta0_log2":float(fl2(p5a_d0)),"dk_bounds_ok":mdk==0xF7FFFBF0 and xdk==0xF7E00C8C,"t2_t3_zero_ok":tc.get(2,0)==0 and tc.get(3,0)==0,"r26_sum_num":r26_sum,"r28_is_one_eighth":r28_num==(1<<29),"sfs_8_of_8_ok":sfs_ok==8,"sfs_shifted_4_ok":sh_cnt==4,"std_iv_pairs_ok":sn,"std_iv_g145_ok":sg_,"ov_41129_log2":float(fl2(o1)),"ov_bounds_ok":o1<t70 and o2<t70 and o3>=t70}
 assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values())
 json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
