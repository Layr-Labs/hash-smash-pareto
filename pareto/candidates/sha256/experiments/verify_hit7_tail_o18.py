#!/usr/bin/env python3
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
import base64,hashlib as hq,json,math as mt,struct as St,sys
E,XE,HB,B8,UF=enumerate,0x1084801,1<<31,base64.b85decode,St.unpack_from
R,T,sh,K2,HM,L3,R2,Q6,Q1=range,tuple,hq.sha256,0x3FFFFF,0x7FFFFFFF,1<<32,range(32),0x06020000,0x14044AA8
getcontext().prec=100;M,AL_,AS=0xFFFFFFFF,248,"a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d"
_k=St.unpack("<83I",B8("m@kS#kwiCf&-=i&rQ5aXTf$a3@e%P^q=G+^)m|K{n5qZZ0b7F-zJ)O)!+i`@bX~r3{;}SGrv}`cbn%<P!D*Z1hDW~d#+|_r%%Kb<Z!GC8s)Te(+^Mi!+KBmfQc*sbZN@RE$R`7^$A4MB^9$g{N0F!1QDe#mXDKNZg$lPPI3XJ@{B0~v6Ad_1RC5Yty9#P{F3G}y#`cI)>I<D#@SruAV7V<`%YaRa@mZQjQCtwX0HIY|Bf}*AblokP7BKYS*@KN!&Z>NUBQz*G6&k0{M#@LVzRT;64(`nSaK+90Sa2&;r@?u!i!^+Y6&k0{M#@FN{>lHZPVUTnagD|LSW+ugr@?)YqcnVw0O0@bsLA{50MOt6000680001hTqVTdjjDwds6kuV6w{8yKwuDmKwuC`L24KQKp+SJKmZT`"));K9,AC=_k[:39],_k[39:83]
O8=(0,0x80,0x8000400,0x8000480,0xFFE00000,0xFFE00080,0x7E00400,0x7E00480);DW=(0,)*8+(HB,0xEEFFE000,HB,0xEBFBC9A8,0xFFDFD000,0,0,0)
M8=((0xE0677F21,0x2AE2CB0D,0x77E492E1,0x162CC195),(0x77DB0276,0x6E40C2B8,0x9207EFC4,0x95EEC091),(0x311BC3B9,0xF70360B8,0x7B7BCD7F,0x164EC193),(0x21D3334,0xEE314720,0x7B55A560,0x95C6C187))
_sb=B8("0Kt3#KmY&$0I31)ol-SY+$xp0)P&SzyC~=`i=PVV0|yev*E<G4|46_~qe>~NeGshg_cDseKrAnFDwcURkXb2h$Nb)N-ZMer?iZJXeH={=WQty~mDdxf+s|g~M4bJ%QuK?+V*x>f{yzW!000VgZzNRClhmydjk_@olWur!yuEE%l1HBVp*GO_boYGskd5rZs9U|Kl0*&>s>32aCUcY04Z>UP`S__toy$ydQ^vjH3Q}1r>uWr=+g(dPGr3X`W>8*`aZ)&^7qkMwgaJSR0001{1m7{aMD_h>=*B{>7d*#3Csfx24@N~@6%*O<zt=PaSaTmj1g&Vwxdr!SyaSUC7%q|z-W=fg)bbQM)Z4COBX=AIjkX?T`-}@nRXFIymPOlBn$Trl21l8N5cU-VL4*B200000Z!)~aH-+uhkR_^tv6kZbT}rM^`_g6?iu1E3#<pTPOH@$-2#%ZVL!}#VLWMtFZZ%61d}Oo;3Y$yr9#2Fm1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U0Kt3#K#U9k`1*w?F0hkl(3opoi8lBvw^A5AThO<H<)mh0Zxh$n^D#ti6!O`XYLe2+d+w<^HPCI!qQHbr#$7+)Q>$7zP7I{I8`3x1mB7f*(&58gBv^<Mzn*l{#y0se5$ZB4x&c9h{y&Ti;P(@wU*n-kNR`4pNB|Ir5&>;Nks(M8H(1N|+Ctr1F?GGRf2jS_q%bPAVm}wh=~IV<Z^Re(#y$-KN_U_atqe4Fp~qJJh@6w&^>HUmqH{dW)WX^d!QS=}gp^n$PoM(9gaJT|5C8zi>MRwT6V5t5QtGQv9{3xBUC)zDX5AW5eg`f2kHRG^7SKqlFQWwH15yh>74s2xqn~wEUP77{O&s_d?v2YMeAf^4lCBo>xd`+TfN+!wTUmUb4J314!UraL@r^+PL4*B2j1b`ex`ke4rg}E*A)kAV3jCrlAte6%7*Y8B2G79Yas~%K0-8H79E^Y47)%|7z{&QbtNdEL$Bx<S6C%Ua)BB-`k^83z!MSa=$HLq=&&yS&*R_5cDe+WV<1r!%z1d>U")
SF=T((_sb[o],*UF("<2I",_sb,o+1),UF("<8I",_sb,o+9),UF("<8I",_sb,o+41),_sb[o+73:o+105].hex())for o in R(0,len(_sb),105))
R0=(0x40017cc1,0xc0017cc1,0x3FFE8341,0xBFFE8341,0x400184C1,0xC00184C1,0x400284C1,0xC00284C1,0x40027CC1,0xC0027CC1,0x3FFD8341,0xBFFD8341,0x3FFE7B41,0xBFFE7B41,0x3FFD7B41,0xBFFD7B41);R1=T((-x)&M for x in R0);LN2=D(2).ln()
def rr(x,n):return(x>>n|x<<32-n)&M
def s0(x):return rr(x,7)^rr(x,18)^x>>3
def s1(x):return rr(x,17)^rr(x,19)^x>>10
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def ch(x,y,z):return x&y|~x&z
def mj(x,y,z):return x&y^x&z^y&z
fl2=lambda fr:(D(fr.numerator)/fr.denominator).ln()/LN2
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
KD=(0x202A8F,0x2A8F,0x202A8D,0x2A8D,0x202A6F,0x2A6F,0x202A6D,0x2A6D,0x202A91,0x2A91,0x202A71,0x2A71)
H1="1k!&4vJE$4oHnby1lkU{D(#Jxshc?38({z<lbN<pY?g!|>AriilX*i~^6|cs{Kk}X?ALJ7GXd-8000CY(pRQU3ga7@pw^;9HSoDQ0004yG6SCCqYDDI#Mg*;HW0Zw001Fxx6G`B;?UZ=$r<D&HaWRU0008u%)c{2xXBR&&~@l3HhH;B"
def s39(cv,blk):
 w=list(blk)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;AL_=[];EL_=[]
 for i in R(39):
  t1=(h+S1(e)+ch(e,f,g)+K9[i]+w[i])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;AL_+=[a];EL_+=[e]
 return T((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))),AL_,EL_,w
def vi(W6,rm,os_):
 u=St.unpack(">35I",B8(H1));bp=u[:15];pd=b"\x80"+bytes(55)+St.pack(">Q",1024);sl,sr=W6[14:22],W6[22:30];cvs,ks,gr=set(),set(),set()
 for i in R(4):
  r=u[15+5*i:20+5*i];b0=bp+(r[0],);cv,_,_,_=s39(IV,b0);cvs.add(cv);a,b,c,d,e,f,g,h=cv;tg=r[1:]+W6[:8];ml=[]
  for j in R(12):
   t2=(S0(a)+mj(a,b,c))&M;ne=(tg[j]+d-t2)&M if j<8 else tg[j];t1=(ne-d)&M;ml.append((t1-h-S1(e)-ch(e,f,g)-K9[j])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
  ml=T(ml)+W6[8:12];mr=T((ml[j]+DW[j])&M for j in R(16));m0=St.pack(">32I",*(b0+ml))+pd;m1=St.pack(">32I",*(b0+mr))+pd;assert len(m0)==len(m1)==192 and m0[:64]==m1[:64]and m0!=m1 and m0[-64:]==m1[-64:];_,AL_,EL_,wL=s39(cv,ml);_,AR_,ER_,wR=s39(cv,mr);dw=[(wR[j]-wL[j])&M for j in R(39)];assert T(AL_[17:13:-1]+EL_[17:13:-1])==sl and T(AR_[17:13:-1]+ER_[17:13:-1])==sr;assert 0 in os_ and T(dw[:16])==DW and dw[16]==0xEEFFE000 and dw[17]==HB and not any(dw[18:24])and dw[24]==Q6 and dw[25]==dw[27]==0;assert((AR_[18]-AL_[18])&M)==HB and ER_[18]==EL_[18]and((ml[11]^((ml[11]+W6[31])&M))&M)==Q1;ds=(s0(mr[11])-s0(ml[11]))&M;ds1=(s1(wR[24])-s1(wL[24]))&M;assert ds in rm and dw[26]==((HB+ds+ds1)&M);gr.add(rm[ds]);e7=(W6[35]-ml[11])&M;k=(W6[38]-((W6[37]-mj(W6[1],W6[0],(e7-W6[36])&M))&M)-ch(W6[5],W6[4],e7))&K2;assert k in KD;ks.add(k)
 assert len(cvs)==len(ks)==4 and gr=={9830400,5636096,4194304};return 4,True
def tier(w):
 d=(s0((w+DW[11])&M)-s0(w))&HM
 return 1 if d==0x40017CC1 else 2 if d==0x3FFE8341 else 3 if d in(0x400184C1,0x400284C1)else 4 if d==0x40027CC1 else 5 if d in(0x3FFD8341,0x3FFE7B41,0x3FFD7B41)else 0
def sg(s,bs):return sum(-(1<<b)if s&(1<<i)else 1<<b for i,b in E(bs))
def sb(dv):
 out=[]
 def rec(b,c,pm,pv,xe):
  if b==32:out.append((pm,pv,xe));return
  db=(dv>>b)&1
  if c==db:rec(b+1,c,pm,pv,xe)
  else:bt=1<<b;rec(b+1,0,pm|bt,pv,xe|bt);rec(b+1,1,pm|bt,pv|bt,xe|bt)
 rec(0,0,0,0,0);return T(out)
def d_s(scs,tg,pb=None):
 tt=0
 for pm,pv,xe in scs:
  if pb!=None:
   if(pm&HB)and((pv>>31)&1)!=pb:continue
   pm|=HB;pv=(pv|HB)if pb else(pv&HM)
  M1=s1(xe);Dv=(M1-tg)&M
  if Dv&1:continue
  r=Dv>>1;M31=M1&HM
  if r&~M31:continue
  sp=s1(pv);pi={};ok=1
  for j in R(31):
   if not(M31>>j&1):continue
   xf=(1<<((j+17)%32)|1<<((j+19)%32)|(1<<(j+10)if j+10<32 else 0))&~pm;rh=((r>>j)&1)^((sp>>j)&1)
   while xf:
    lb=xf&-xf
    if lb in pi:a,b_=pi[lb];xf^=a;rh^=b_
    else:pi[lb]=(xf,rh);break
   if not xf and rh:ok=0;break
  if ok:tt+=1<<(32-pm.bit_count()-len(pi))
 return tt
def mp5(sl,sr,dE,dW4,dW6,rt1,r8):
 W7,Q6,Q5,Q4,e7,e6,e5,e4=sl;A7,V6,r5,r4,E7,E6,E5,E4=sr;assert A7==W7;d4,e4_=(r4-Q4)&M,(E4-e4)&M;d5,e5_,d6,e6_=(r5-Q5)&M,(E5-e5)&M,(V6-Q6)&M,(E6-e6)&M;d8=(e4_+((S1(E7)-S1(e7))&M)+((ch(E7,E6,E5)-ch(e7,e6,e5))&M))&M;t8=(mj(W7,V6,r5)-mj(W7,Q6,Q5))&M;assert((d8+t8)&M)==HB and((d4+d8)&M)==0 and((dE+d6)&M)==0xFA0E0040;X7=e7^E7;PT=T(sum(1<<i for i,bs in E(((11,22,31),(8,20,31),(10,19,31)))if j in bs)for j in R2);U8=(dE-d5-e5_)&M;D2=(d5-dE)&M;T9=T((D2-sg(s,(9,18,29)))&M for s in R(8));dg_=T(((E6>>b)&1)-((e6>>b)&1)for b in R2);l6_=T((Q6>>b)&1 for b in R2);r6_=T((V6>>b)&1 for b in R2);t8_=T((U8>>b)&1 for b in R2);s9,s0_=sb(dE),sb(d6);cL=T(c9 for c9 in s9 if any(not(c9[2]&c0[2])for c0 in s0_));g1_,r2_,p2_={},{},{}
 def gm(M31,pm):
  k=(M31,pm);v=g1_.get(k)
  if v!=None:return v
  fm=~pm&M;pv={};dp=[]
  for j in R(31):
   if not(M31>>j&1):continue
   rt=1<<((j+6)%32)|1<<((j+11)%32)|1<<((j+25)%32);xf,xp,rd=rt&fm,rt&pm,1<<(j+1)
   while xf:
    lb=xf&-xf
    if lb in pv:a,b_,c_=pv[lb];xf^=a;rd^=b_;xp^=c_
    else:pv[lb]=(xf,rd,xp);break
   if not xf:dp.append((rd,xp))
  v=(len(pv),T(dp));g1_[k]=v;return v
 def mD(ds,pv,sh,dd,dx,rq):
  for i,(rd,xp)in E(ds):
   bt=1<<(sh+i);rq|=bt if(xp&pv).bit_count()&1 else 0
   for b in R2:
    if b and(rd>>b)&1:dd[b]|=bt
    if(xp>>b)&1:dx[b]|=bt
  return rq
 def r22(x9,x0,p0):
  if x9&x0:return 0
  nd=(-dE)&M;pm=T(sum(1<<i for i,bs in E(((12,17,31),(26,31,13),(31,4,18)))if j in bs)for j in R2);a9,a0,l0=[[(v>>b)&1 for b in R2]for v in(x9,x0,p0)];tt=0
  for s in R(8):
   t3=(nd-(sg(s,(6,20,25))&M))&M;dp=[0]*16;dp[0]=1
   for b in R(31):
    tb,m_,nq=(t3>>b)&1,pm[b],[0]*16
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
   tb,m_=(t3>>31)&1,pm[31];eo=(1,)if a9[31]else((0,)if a0[31]else(0,1));fo=(l0[31],)if a0[31]else(0,1);wt=1+a0[31]
   for c in(0,1):
    bi=c<<3
    for e1 in eo:
     for e0 in fo:
      for e2 in(0,1):
       if((e1 if e2 else e0)+tb+c)&1==(e1 if e2^1 else e0^a0[31]):tt+=dp[bi|(s^(m_ if e2 else 0))]*wt
  return tt
 cm9=[]
 for c9 in cL:
  pm,pv,xe=c9;M1=S1(xe);B7=X7&~xe;p_=pm|B7;rk,d9=gm(M1&HM,p_);dd,dx=[0]*32,[0]*32;rq=mD(d9,pv,0,dd,dx,0);cm9.append((c9,M1,B7,T(dd),T(dx),rq,(M1&HM)<<1,len(d9)))
 cm9=T(cm9)
 def gp(c9,c0):
  k=(c9,c0);v=p2_.get(k)
  if v!=None:return v
  m9,v9,x9=c9;m0,v0,x0=c0
  if x9&x0:p2_[k]=0;return 0
  RK=(x9,x0,v0&x0);N6=r2_.get(RK)
  if N6==None:N6=r2_[RK]=r22(*RK)
  if not N6:p2_[k]=0;return 0
  M9,M0=S1(x9),S1(x0);B7=X7&~x9;bx=(B7|(x0&~x9))&~m9;by=x9&~x0&~m0;MJ,NJ=m9|bx,m0|by;r9,d9=gm(M9&HM,MJ);r0,d0=gm(M0&HM,NJ);D0,D1,X9,X0=[0]*32,[0]*32,[0]*32,[0]*32;rq=mD(d0,v0,len(d9),D1,X0,mD(d9,v9,0,D0,X9,0));P_=len(d9)+len(d0);sh=64-MJ.bit_count()-NJ.bit_count()-r9-r0;v=(c9,c0,N6,M9,M0,bx,by,rq,P_,sh,(M9&HM)<<1,(M0&HM)<<1,T(D0),T(D1),T(X9),T(X0));p2_[k]=v;return v
 def m1(ad,l7,r7,pm=0,pv=0):
  K18=(S0(ad)+mj(ad,Q6,Q5)-Q4)&M;df_=[((r7>>b)&1)-((l7>>b)&1)for b in R2];a7_=[(ad>>b)&1 for b in R2];kb=[(K18>>b)&1 for b in R2];ac=[];tt=0
  for s in R(8):
   t9=T9[s];dp={32:1};tr_=[]
   for b in R2:
    df,dg,u8,k_,u9=df_[b],dg_[b],t8_[b],kb[b],(t9>>b)&1;a7,l6,r6,p_m,ms=a7_[b],l6_[b],r6_[b],PT[b],b==31;nd={};tb={}
    for st,w in dp.items():
     br,ca,cm,p=(st>>5)-1,(st>>4)&1,(st>>3)&1,st&7
     for e in(0,1):
      if((pm>>b)&1)and e!=((pv>>b)&1):continue
      v=(df if e else dg)-br
      if(v+4)&1!=u8:continue
      nb=(u8-v)>>1
      if nb<-1 or nb>1:continue
      sa=e+k_+ca;a=sa&1;ar=a^ms;sm=((a&a7)^(a&l6)^(a7&l6))+u9+cm
      if sm&1!=((ar&a7)^(ar&r6)^(a7&r6)):continue
      ns=(((nb+1)*2+(sa>>1))*2+(sm>>1))*8+(p^(p_m if a else 0));nd[ns]=nd.get(ns,0)+w;tb[(st,e)]=ns
    dp=nd;tr_.append(tb)
    if not dp:break
   if len(tr_)==32:
    sc=sum(w for st,w in dp.items()if(st&7)==s)
    if sc:tt+=sc;ac.append((tr_,{st:0 for st in dp if(st&7)==s}))
  if not tt:return 0,(),()
  cm_=[a for _,a in ac];nx=[None]*32
  for b in R(31,-1,-1):
   s_0={};nb=[];nc=[]
   for i,(tr_,_)in E(ac):
    cn=cm_[i];cc={};tb=tr_[b]
    for st in sorted({x for x,_ in tb}):
     c0,c1=cn.get(tb.get((st,0)),-1),cn.get(tb.get((st,1)),-1)
     if c0<0 and c1<0:continue
     k=(c0,c1);fi=s_0.setdefault(k,len(nb))
     if fi==len(nb):nb.append(k)
     cc[st]=fi
    nc.append(cc)
   cm_=nc;nx[b]=nb
  S_=T(sorted({c[32]for c in cm_ if 32 in c}));lv=set(S_);tr=[]
  for b in R2:
   d={};nl=set();nx_=nx[b]
   for st in sorted(lv):
    ed=T((c,e)for e,c in E(nx_[st])if c>=0)
    for c,_ in ed:nl.add(c)
    if ed:d[st]=ed
   tr.append(d);lv=nl
  return tt,S_,T(tr)
 def p20(S_,tr,l7,r7,cm):
  (pm,pv,xe),M1,B7,dd,dx,rq,da,ld=cm
  if ld<=12:
   bc=(M1+e6_)&M;em,bm=[0]*32,[0]*32
   for b in R2:
    if(xe>>b)&1:
     if(pv>>b)&1:bc=(bc+(((r7>>b&1)-1)<<b))&M;em[b]=2
     else:bc=(bc-((l7>>b&1)<<b))&M;em[b]=1
    elif(B7>>b)&1:
     d_=(r7>>b&1)-(l7>>b&1);bm[b]=2 if d_==1 else(1 if d_==-1 else 0)
     if d_==-1:bc=(bc-(1<<b))&M
   dp={(s,0,0):1 for s in S_}
   for b in R2:
    cb,al,d0,x0,e0,b0,tb=bc>>b&1,da>>b&1,dd[b],dx[b],em[b],bm[b],tr[b];xo=(0,1)if b0 else(0,);nd={}
    for(st,cd,p),w in dp.items():
     ed=tb.get(st)
     if not ed:continue
     for ns,e in ed:
      ie=cb+cd+(0 if not e0 else(e if e0==1 else 1-e))
      for x in xo:
       sm=ie+(0 if not b0 else(x if b0==1 else 1-x));db=sm&1
       if db and not al:continue
       k=(ns,sm>>1,p^(d0 if db else 0)^(x0 if x else 0));nd[k]=nd.get(k,0)+w
    dp=nd
    if not dp:return 0
   return any(p==rq for(_,_,p)in dp)
  fb=[b for b in R2 if not(pm>>b&1)]
  for ix in R(1<<len(fb)):
   el=pv|sum(1<<b for j,b in E(fb)if(ix>>j)&1);er=(el+dE)&M;t0=(-(e6_+((S1(er)-S1(el))&M)))&M;dp={(s,0):1 for s in S_}
   for b in R2:
    tb0,eb,rb,l7,r7,tb=t0>>b&1,el>>b&1,er>>b&1,l7>>b&1,r7>>b&1,tr[b];nd={}
    for(st,br),w in dp.items():
     ed=tb.get(st)
     if not ed:continue
     for ns,e in ed:
      dc=(e if rb else r7)-(e if eb else l7)-br
      if(dc&1)!=tb0:continue
      nb=(tb0-dc)>>1
      if-1<=nb<=1:k=(ns,nb);nd[k]=nd.get(k,0)+w
    dp=nd
    if not dp:break
   if dp:return 1
  return 0
 def p21(St_,tr,l7,r7,mt):
  (m9,v9,x9),(m0,v0,x0),_,M9,M0,bx,by,rq,P_,sh,a20,a21,D0,D1,X9,X0=mt;Q0,Q1=(M9+e6_)&M,(M0+((r7-l7)&M))&M;F0,F1,G0,G1,Y1=[0]*32,[0]*32,[0]*32,[0]*32,[0]*32;B7=X7&~x9
  for b in R2:
   bt=1<<b;i9,i0,p9,q9,p0,q0=x9>>b&1,x0>>b&1,m9>>b&1,v9>>b&1,m0>>b&1,v0>>b&1
   if i9:
    if q9:Q0=(Q0+(((r7>>b&1)-1)<<b))&M;F0[b]=2
    else:Q0=(Q0-((l7>>b&1)<<b))&M;F0[b]=1
   elif(B7>>b)&1:
    d_=(r7>>b&1)-(l7>>b&1)
    if p9:Q0=(Q0+((0 if q9 else d_)<<b))&M
    else:G0[b]=2 if d_==1 else(1 if d_==-1 else 0);Q0=(Q0-(bt if d_==-1 else 0))&M
   if i0 and i9:Q1=(Q1+((-q9 if q0 else(q9^1)-1)<<b))&M;F1[b]=1 if q0 else 2
   elif i0:
    if p9:Q1=(Q1+((-q9 if q0 else q9-1)<<b))&M;F1[b]=1 if q0 else 2
    else:Q1=(Q1-bt)&M;G1[b],F1[b]=(2,1)if q0 else(1,2)
   elif i9:
    if p0:Q1=(Q1+((-q0 if q9 else q0)<<b))&M
    else:Y1[b]=2 if q9 else 1;Q1=(Q1-(bt if q9 else 0))&M
  pk=(1<<P_)-1;S_=P_;Z_=P_+2;U_=P_+4;dp={s<<U_:1 for s in St_}
  for b in R2:
   H0,H1_,L0,L1=Q0>>b&1,Q1>>b&1,a20>>b&1,a21>>b&1;u0,u1,v1,w1=D0[b],D1[b],X9[b],X0[b];f0,f1,g0,g1,h1=F0[b],F1[b],G0[b],G1[b],Y1[b];xo=(0,1)if(bx>>b)&1 else(0,);yo=(0,1)if(by>>b)&1 else(0,);tb=tr[b];nd={};gd=nd.get
   for k0,w in dp.items():
    ed=tb.get(k0>>U_)
    if not ed:continue
    c0_=(k0>>Z_)&3;c1_=(k0>>S_)&3;p=k0&pk
    for ns,e in ed:
     NB=ns<<U_;b0_=H0+c0_+(0 if not f0 else(e if f0==1 else 1-e));b1_=H1_+c1_+(0 if not f1 else(e if f1==1 else 1-e))
     for x in xo:
      q0_=b0_+(0 if not g0 else(x if g0==1 else 1-x));db0=q0_&1
      if db0 and not L0:continue
      px=p^(u0 if db0 else 0)^(v1 if x else 0);I1=b1_+(0 if not g1 else(x if g1==1 else 1-x));N0=NB|((q0_>>1)<<Z_)
      for y in yo:
       q1_=I1+(0 if not h1 else(y if h1==1 else 1-y));db1=q1_&1
       if db1 and not L1:continue
       nk=N0|((q1_>>1)<<S_)|(px^(u1 if db1 else 0)^(w1 if y else 0));nd[nk]=gd(nk,0)+w
   dp=nd
   if not dp:return 0
  return sum(w for k,w in dp.items()if k&pk==rq)<<sh
 mu=F(rt1,L3)*F(r8,L3)
 def ev(d):
  ad,l7,r7=(W7+d)&M,(e7+d)&M,(E7+d)&M;ma,S_,tr=m1(ad,l7,r7,AC[41],AC[42])
  if not ma:return F(0)
  nv=0
  for cm in cm9:
   if not p20(S_,tr,l7,r7,cm):continue
   c9=cm[0]
   for c0 in s0_:
    mt=gp(c9,c0)
    if not mt:continue
    wt=p21(S_,tr,l7,r7,mt)
    if wt:nv+=wt*mt[2]
  return F(nv,1<<165)*mu
 return ev,m1
def do(sl,sr):
 a7,a6,a5=sl[:3];e7,e6,e5=sl[4:7];r6,r5=sr[1:3];E7,E6,E5=sr[4:7];mb=a6>>31;assert not(e7&1)and(E7&1)and(XE&3)==1;lm,tt,mp={},0,M
 for o in R(0xf77ff000,0xf8001001,2):
  if((e7+o)&M)^((E7+o)&M)!=XE:continue
  ok=1
  for f in O8:
   d=(o+f)&M;l=(e7+d)&M;r=(E7+d)&M;a=(a7+d)&M;ds=(S1(r)-S1(l))&M;dc=(ch(r,E6,E5)-ch(l,e6,e5))&M;dm=(mj(a,r6,r5)-mj(a,a6,a5))&M
   if(l^r)!=XE or(a>>31)!=mb or ds!=0x7fffffa9 or dc!=M or dm!=0x40 or((ds+dc+dm)&M)!=0x7FFFFFE8:ok=0;break
  if ok:
   tt+=1;pg=o&0xFFFFF000;mp=min(mp,pg);lo,dp=o&0xFFF,pg-mp;lm[lo]=lm.get(lo,0)|(1 if dp==0 else 2 if dp==4096 else 4 if dp==(1<<23)else 8 if dp==0x801000 else 0)
 ul=sorted(lm);assert tt==324 and len(ul)==18 and all(lm[x]==15 for x in ul)
 return T(sorted(mp+x+(4096 if(((j&1)|((j>>1)&1))^((j>>2)&1))^1 else 0)+((1<<23)if(j&1)^1 else 0)for j,x in E(ul))),tt
def rb():
 sk,tb,ws,wm=[(0,0,0,0)],[0]*6,0,{1:9830400,4:5636096,5:4194304}
 while sk:
  w,b,ca,br=sk.pop()
  if b==32:
   t=tier(w)
   if not(w>>17&1)and not(w>>10&1):tb[t]+=1;ws+=wm.get(t,0)
   continue
  t1,c1,im=(DW[11]>>b)&1,(0xE0C4255C>>b)&1,(Q1>>b)&1
  for wb in(0,1):
   sa=wb+t1+ca;df=c1-wb-br
   if((sa&1)^wb)!=im or(((0x7F106040>>b)&1)and(df&1)!=((0x4A106040>>b)&1)):continue
   sk.append((w|(wb<<b),b+1,sa>>1,int(df<0)))
 assert tb[1]==tb[4]==1536 and tb[2]==tb[3]==0 and tb[5]==1024 and ws==28051505152;return ws
def lp(tr,O,rm):
 a4,a5,a6,a7,e8,e9=AC[:6];c1,eb,c6,cp,r2m,r2v=AC[35:41];cc_=(AC[12]-s1(AC[10]))&M;wb_=(e9-2*a5+S0(a4)-S1(e8)-K9[9])&M;fb,BZ,sm,sk=0x06FA8983,0x11002400,{},[(0,0,0,0)]
 while sk:
  b,ca,br,w=sk.pop()
  if b==32:
   if not(w>>17&1)and not(w>>10&1)and rm.get((s0((w+DW[11])&M)-s0(w))&M):e7=(c1-w)&M;a3=(e7-eb)&M;cc=(c6-mj(a5,a4,a3))&M;sm.setdefault((cp-cc-ch(e9,e8,e7))&M,[]).append((e7,a3,cc))
   continue
  for q in(0,1):
   sa=q+(DW[11]>>b&1)+ca;df=(c1>>b&1)-q-br
   if((sa&1)^q)!=(Q1>>b&1)or(r2m>>b&1 and(df&1)!=(r2v>>b&1)):continue
   sk+=[(b+1,sa>>1,df<0,w|q<<b)]
 hp={k:({p>>22 for p in sm if p&K2==k},{p>>22 for p in sm if p&K2==k&0x1FFFFF})for k in KD}
 ln={k:[(q*st+bs+l)|b<<8 for q in R(nq)for l in ls for b in(R(8)if k&0xF00==0xA00 else(1,5))]for k in KD for nq,st,bs,ls in(((2,32,32)if k&255 in(111,109,113)else(4,16,64))+(((4,5,8,9,14,15)if k&15==15 else(11,13,15)if k&15==13 else(4,5,8,9)),),)}
 sr=[1<<(b+7&31)|1<<(b+18&31)|(1<<b+3 if b<29 else 0)for b in R2];B0,R0=[0]*32,[0]*32
 def ad(B,Z,m,r):
  while m:
   h=m.bit_length()-1
   if B[h]:m^=B[h];r^=Z[h]
   else:B[h]=m;Z[h]=r;return 1
  return not r
 def ev(B,Z,m):
  r=0
  while m:
   h=m.bit_length()-1
   if B[h]:m^=B[h];r^=Z[h]
   else:return
  return r
 for m,r in[(sr[b],0)for b in R2 if BZ>>b&1]+[(sr[2]^sr[30],0),(sr[0]^sr[11],0),(sr[3]^sr[20],1)]+[(sr[b]^1<<b,0)for b in R(6)]:ad(B0,R0,m,r)
 def pr(y,bm,br,ck,cu,cv):
  cg=1
  while cg:
   cg=0
   for b in R(6,31):
    if~ck>>b&1:continue
    yb=y>>b-6&1
    if~cu>>b&1:
     cu|=1<<b;cg=1
     if not ad(bm,br,sr[b]^1<<b,yb^cv[b]):return
    if b<30 and not ck>>b+1&1:
     if BZ>>b&1:cv[b+1]=yb|cv[b];ck|=1<<b+1;cg=1
     elif(v:=ev(bm,br,1<<b))!=None:cv[b+1]=v&cv[b]|v&yb|cv[b]&yb;ck|=1<<b+1;cg=1
     elif(v:=ev(bm,br,sr[b]))!=None:u=v^yb^cv[b];cv[b+1]=u&cv[b]|u&yb|cv[b]&yb;ck|=1<<b+1;cg=1
   for b in R(7,31):
    if~ck>>b&1 and(v:=ev(bm,br,sr[b]^1<<b))!=None:cv[b]=v^(y>>b-6&1);ck|=1<<b;cu|=1<<b;cg=1
  return bm,br,ck,cu,cv
 def su(y):
  st=pr(y,B0[:],R0[:],64,0,[0]*32);o=[]
  if not st:return o
  for m5 in R2:
   bm,br,ck,cu,cv=st[0][:],st[1][:],st[2],st[3],st[4][:];ok=1
   for d,(ty,bt)in E(((1,27),(0,27),(0,29),(1,10),(1,24))):
    v=m5>>d&1
    if ty:
     if ck>>bt&1 and cv[bt]!=v:ok=0;break
     ck|=1<<bt;cv[bt]=v
    elif not ad(bm,br,1<<bt,v):ok=0;break
   q=pr(y,bm,br,ck,cu,cv)if ok else 0
   if not q:continue
   bm,br,ck,cu,cv=q
   for b in R(6,30):
    yb=y>>b-6&1;v=0 if BZ>>b&1 else ev(bm,br,1<<b)
    if v==None or((yb|cv[b])if BZ>>b&1 else v&cv[b]|v&yb|cv[b]&yb)!=cv[b+1]:ok=0;break
   if not ok:continue
   fb_=[b for b in R2 if not bm[b]]
   for fm in R(1<<len(fb_)):
    u,bt_,rt_=0,bm[:],br[:]
    for fi,b in E(fb_):bt_[b]=1<<b;rt_[b]=fm>>fi&1
    for h in R2:
     v=rt_[h]
     for h2 in R(h):v^=(u>>h2&1)&(bt_[h]>>h2&1)
     u|=v<<h
    if(s0(u)-u&HM)==(y<<6&HM)and u not in o:o+=[u]
  return o
 def r2(al,k2,cw,cn):
  r=cn-k2&K2;u=al+cw&0x7FF;z=u+(r&0x7FF);c1=z>>11;ub=[u>>i&1 for i in R(11)];zb=[z>>i&1 for i in R(11)];rb=[r>>i&1 for i in R(22)];o=[];G=lambda a,b,c:a&b|c&(a^b)
  for u4 in(0,1):
   b8,b9,b0,b1=[ub[3+i]^ub[7+i]^zb[i]for i in R(4)];b25=ub[10]^zb[7]^u4;c8=b25^ub[4]^b1^b8^rb[18];c9=G(b8,rb[18],c8);z9=b9^rb[19]^c9;c0=G(b9,rb[19],c9);z0=b0^rb[20]^c0;c1_=G(b0,rb[20],c0);z1=b1^rb[21]^c1_
   b5,b6,b7=[ub[5+i]^ub[7+i]^zb[4+i]^zb[8+i]^z_ for i,z_ in E((z9,z0,z1))];c4=b1^ub[0]^b7^u4^rb[14];c5=G(u4,rb[14],c4);z5=b5^rb[15]^c5;c6=G(b5,rb[15],c5);z6=b6^rb[16]^c6;c7=G(b6,rb[16],c6);z7=b7^rb[17]^c7
   if G(b7,rb[17],c7)!=c8:continue
   p2,p3,p4=[ub[1+i]^b_^z_ for i,b_,z_ in zip(R(3),(b8,b9,b0),(z5,z6,z7))];q1,q2,q3=[b_^ub[7+i]^zb[4+i]for i,b_ in E((p2,p3,p4))];z11=q1^rb[11]^c1;c2=G(q1,rb[11],c1);z12=q2^rb[12]^c2;c3=G(q2,rb[12],c2);z13=q3^rb[13]^c3
   if G(q3,rb[13],c3)!=c4:continue
   Y=u|q1<<11|q2<<12|q3<<13|u4<<14|b5<<15|b6<<16|b7<<17|b8<<18|b9<<19|b0<<20|b1<<21|p2<<22|p3<<23|p4<<24|b25<<25|(p2^ub[5]^z9)<<26|(p3^ub[6]^z0)<<27|(p4^ub[7]^z1)<<28|(b8^u4^z11)<<29|(b9^b5^z12)<<30|(b0^b6^z13)<<31
   if(s0(Y)-Y&K2)==r:o+=[Y]
  return o
 f8=lambda w:not((w>>20^w>>31^w>>16)&1|(w>>31^w>>10^w>>27)&1|(w>>3^w>>14^w>>31)&1)
 F48=[fb+(i&1)*128+(i//2%3)*4096+(i//6&1)*131072+(i//12&1)*(1<<23)+(i//24)*0x70000000&M for i in R(48)]
 ph=f9=s3h=g=0;nt=len(tr);fw=[]
 for ci in R(12):
  sd=bytes.fromhex(tr[ci%nt]['seed'])+bytes([ci]);cv=s39(IV,St.unpack('>16I',sh(sd).digest()+sh(sd+b'\1').digest()))[0]
  ce0=cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2])&M;cw0=ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K9[0]&M;ch0=cv[6]+K9[1]&M;c9=cc_-cw0&M;cx0=c9-wb_+ch0&M
  for ix in R(512):
   A=0x7FFC3C0B|ix>>7<<4|(ix&7)<<7|(ix>>3&15)<<14;a0=c9-A&M;e0=a0+ce0&M;sa,ma_,se,ce=S0(a0),mj(a0,cv[0],cv[1]),S1(e0),ch(e0,cv[4],cv[5]);x0_=cx0+sa+ma_+se+ce-a0&M
   if x0_-fb&63:continue
   for xv,AA,as_ in((x0_,A,a0),(x0_+(sa^0x20040200)-sa+(se^0x02100040)-se&M,A|HB,a0^HB)):
    ph+=1;es=as_+ce0&M;s2,m2,s1_,c2_=S0(as_),mj(as_,cv[0],cv[1]),S1(es),ch(es,cv[4],cv[5])
    for f0 in F48[:6]:
     for u in su((xv-f0)>>6&0x1FFFFFF):
      d3_=(s0(u)-u)-(xv-f0)&M
      if d3_&HM or(s0((AA-s0(u)&M)+0xEEFFE000&M)-s0(AA-s0(u)&M)&M)!=Q6:continue
      f9+=1;fb_=f0-d3_&M;a1=u+ch0+s2+m2+s1_+c2_&M;e1=cv[2]+a1-s2-m2&M;cw2=-S0(a1)-mj(a1,as_,cv[0])-cv[5]-S1(e1)-ch(e1,es,cv[4])-K9[2]&M;cb=AC[13]-s1(AC[11])-u-cw2&M
      for o_ in O[:4]:
       for of in O8[::2]:
        dt=o_+of&M;ck_=cb+dt&M
        for k22 in KD:
         ha,hb=hp[k22]
         for al in ln[k22]:
          for Y in r2(al,k22,cw2,ck_):
           kp=ck_-(s0(Y)-Y)&M
           if kp>>22 not in ha and kp>>22 not in hb:continue
           for kc,dtr in((kp,dt),(kp-0x200000&M,dt-0x200000&M)):
            w10=cb+dtr-s0(Y)&M
            if not f8(w10):continue
            if dtr==dt:fw+=[w10]
            cd_=sm.get(kc)
            if not cd_:continue
            s3h+=1;a2=Y-cw2&M
            for e7,a3,cc in cd_:
             e6=cc+a2&M
             if(e6^e7)>>31 or(mj(a4,a3,a2)-ch(e8,e7,e6)&M)!=fb_:continue
             if f8(e8-a4-(as_+a4-S0(a3)-mj(a3,a2,a1)&M)-S1(e7)-ch(e7,e6,a1+a5-S0(a4)-mj(a4,a3,a2)&M)-K9[8]&M):g+=1
 nf=len(fw);n6=[0]*16
 for w in fw:n6[w>>28]+=1
 return ph,f9,s3h,g,nf,round(sum((v-nf/16)**2/(nf/16)for v in n6),2)if nf else 0
def main():
 req=json.load(sys.stdin);O_,oh=do(AC[14:22],AC[22:30]);assert oh==324;rb();W6=AC+O_;bl=St.pack("<62I",*W6);assert sh(bl).hexdigest()==AS;a4,a5,a6,a7=W6[0:4];e8,e9,e10,e11=W6[4:8];w14,w15=W6[10],W6[11];sl,sr=W6[14:22],W6[22:30];d9,d11,d12,d24,d26=W6[30:35];c1,eb,c6,cp,rm,rv=W6[35:41];d9_=W6[43];assert s1(w14)==0x9E319168 and s1(w15)==0x718360D7 and((s0((0x1100200C+d9)&M)-s0(0x1100200C))&M)==d24 and rm==e9^0x388A39B1 and not rv&~rm;so=sc=0
 for idx,ds0,sft,cv,ml07,dg in SF:
  ml=ml07+M8[idx]+AC[8:12];mr=T((ml[i]+DW[i])&M for i in R(16));assert ml!=mr and((s0(mr[11])-s0(ml[11]))&M)==ds0;hL,_AL,_,wL=s39(cv,ml);hR,_AR,_,wR=s39(cv,mr);hl="".join(f"{x:08x}"for x in hL);hr="".join(f"{x:08x}"for x in hR);al17=_AL[17];ar17=_AR[17];dw=[(wR[j]-wL[j])&M for j in R(39)];assert dw[24]==Q6 and dw[26]==HB;assert hl==hr==dg and al17==ar17==((sl[0]+sft)&M);so+=1;sc+=int(sft!=0)
 assert so==8 and sc==4;s24,s26=sb(d24),sb(d26);rn=[]
 for ds0,ds1 in zip(R0,R1):
  assert((ds0+ds1)&M)==0;cnt=d_s(s24,(-ds0)&M);assert cnt==2*d_s(s24,(-ds0)&M,0);rn.append(cnt)
 rs=sum(rn);r8=d_s(s26,(-d12)&M);assert rs==95485952 and r8==1<<29;ev,m1_=mp5(sl,sr,d9_,d24,d26,rn[0],r8);assert m1_(sl[0],sl[4],sr[4],AC[41],AC[42])[0]==131072;p0=ev(0);sn,fr,uq=set(),[],set()
 for oi,ov in E(O_):
  for off in O8:
   dk=(ov+off)&M;assert dk not in sn;sn.add(dk);p=ev(dk);uq.add(p);fr.append((p,oi,dk))
 mn,_,mk_=min(fr,key=lambda x:x[0]);mx,_,xk_=max(fr,key=lambda x:x[0]);tl,p_=fl2(mn),fl2(mx);sn,s_0=vi(W6,dict(zip(R0,rn)),sn);assert(len(fr),len(uq),mk_,xk_)==(144,64,0xF7FFFBF0,0xF7E00C8C);tc={}
 for l12 in R(4096):
  if not(l12&0x40)or tier((c1-(0x4A166000|l12))&M)==0:continue
  for b15 in R(4):
   for b19 in R(2):
    for Q1 in R(2):
     for b22 in R(4):
      for b31 in R(2):
       t=tier((c1-(0x4A166000|l12|(b15<<15)|(b19<<19)|(Q1<<21)|(b22<<22)|(b31<<31)))&M);tc[t]=tc.get(t,0)+1
 assert tc=={1:1536,4:1536,5:1024}and F(mt.comb(41769,2),L3)*mx<F(1,1<<70)<=F(mt.comb(41770,2),L3)*mx;tr=req["trials"];assert tr;ph,fl,sl_,gl,nf,xl=lp(tr,O_,dict(zip(R0,rn)));assert 64<=ph<=320 and fl>=1 and sl_>=10 and nf>=20 and xl<120;obs0={"adv_b":len(bl),"o18_t":len(fr),"o18_uq":len(uq),"tau":float(tl),"pmax":float(p_),"d0_l2":float(fl2(p0)),"dk_ok":mk_==0xF7FFFBF0 and xk_==0xF7E00C8C,"t23_r28":tc.get(2,0)==tc.get(3,0)==0 and r8==(1<<29),"r26_s":rs,"w_ok":so==8 and sc==4 and sn==4 and s_0,"lp_g":gl,"lp_p":ph,"lp_f9":fl,"lp_s3":sl_,"lp_f10":nf,"h7_x2":xl};assert len(obs0)<17;json.dump({'schema_version':1,'trials':[{'trial':t['trial'],'message_a_hex':None,'message_b_hex':None,**({'observations':obs0}if not t['trial']else{})}for t in req['trials']]},sys.stdout,sort_keys=1,separators=(',',':'))

main()
