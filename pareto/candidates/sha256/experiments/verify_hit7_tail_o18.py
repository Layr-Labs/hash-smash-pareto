#!/usr/bin/env python3
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
import base64,hashlib as hq,json,math as mt,struct as St,sys
E,XE,HB,B8,UF=enumerate,0x1084801,1<<31,base64.b85decode,St.unpack_from
R,T=range,tuple
getcontext().prec=100;M,AL,AS=0xFFFFFFFF,248,"a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d"
_k=St.unpack("<83I",B8("m@kS#kwiCf&-=i&rQ5aXTf$a3@e%P^q=G+^)m|K{n5qZZ0b7F-zJ)O)!+i`@bX~r3{;}SGrv}`cbn%<P!D*Z1hDW~d#+|_r%%Kb<Z!GC8s)Te(+^Mi!+KBmfQc*sbZN@RE$R`7^$A4MB^9$g{N0F!1QDe#mXDKNZg$lPPI3XJ@{B0~v6Ad_1RC5Yty9#P{F3G}y#`cI)>I<D#@SruAV7V<`%YaRa@mZQjQCtwX0HIY|Bf}*AblokP7BKYS*@KN!&Z>NUBQz*G6&k0{M#@LVzRT;64(`nSaK+90Sa2&;r@?u!i!^+Y6&k0{M#@FN{>lHZPVUTnagD|LSW+ugr@?)YqcnVw0O0@bsLA{50MOt6000680001hTqVTdjjDwds6kuV6w{8yKwuDmKwuC`L24KQKp+SJKmZT`"));K9,AC=_k[:39],_k[39:83]
OF8=(0,0x80,0x8000400,0x8000480,0xFFE00000,0xFFE00080,0x7E00400,0x7E00480);DW=(0,)*8+(HB,0xEEFFE000,HB,0xEBFBC9A8,0xFFDFD000,0,0,0)
M8=((0xE0677F21,0x2AE2CB0D,0x77E492E1,0x162CC195),(0x77DB0276,0x6E40C2B8,0x9207EFC4,0x95EEC091),(0x311BC3B9,0xF70360B8,0x7B7BCD7F,0x164EC193),(0x21D3334,0xEE314720,0x7B55A560,0x95C6C187))
_sb=B8("0Kt3#KmY&$0I31)ol-SY+$xp0)P&SzyC~=`i=PVV0|yev*E<G4|46_~qe>~NeGshg_cDseKrAnFDwcURkXb2h$Nb)N-ZMer?iZJXeH={=WQty~mDdxf+s|g~M4bJ%QuK?+V*x>f{yzW!000VgZzNRClhmydjk_@olWur!yuEE%l1HBVp*GO_boYGskd5rZs9U|Kl0*&>s>32aCUcY04Z>UP`S__toy$ydQ^vjH3Q}1r>uWr=+g(dPGr3X`W>8*`aZ)&^7qkMwgaJSR0001{1m7{aMD_h>=*B{>7d*#3Csfx24@N~@6%*O<zt=PaSaTmj1g&Vwxdr!SyaSUC7%q|z-W=fg)bbQM)Z4COBX=AIjkX?T`-}@nRXFIymPOlBn$Trl21l8N5cU-VL4*B200000Z!)~aH-+uhkR_^tv6kZbT}rM^`_g6?iu1E3#<pTPOH@$-2#%ZVL!}#VLWMtFZZ%61d}Oo;3Y$yr9#2Fm1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U0Kt3#K#U9k`1*w?F0hkl(3opoi8lBvw^A5AThO<H<)mh0Zxh$n^D#ti6!O`XYLe2+d+w<^HPCI!qQHbr#$7+)Q>$7zP7I{I8`3x1mB7f*(&58gBv^<Mzn*l{#y0se5$ZB4x&c9h{y&Ti;P(@wU*n-kNR`4pNB|Ir5&>;Nks(M8H(1N|+Ctr1F?GGRf2jS_q%bPAVm}wh=~IV<Z^Re(#y$-KN_U_atqe4Fp~qJJh@6w&^>HUmqH{dW)WX^d!QS=}gp^n$PoM(9gaJT|5C8zi>MRwT6V5t5QtGQv9{3xBUC)zDX5AW5eg`f2kHRG^7SKqlFQWwH15yh>74s2xqn~wEUP77{O&s_d?v2YMeAf^4lCBo>xd`+TfN+!wTUmUb4J314!UraL@r^+PL4*B2j1b`ex`ke4rg}E*A)kAV3jCrlAte6%7*Y8B2G79Yas~%K0-8H79E^Y47)%|7z{&QbtNdEL$Bx<S6C%Ua)BB-`k^83z!MSa=$HLq=&&yS&*R_5cDe+WV<1r!%z1d>U")
SF=T((_sb[o],*UF("<2I",_sb,o+1),UF("<8I",_sb,o+9),UF("<8I",_sb,o+41),_sb[o+73:o+105].hex())for o in R(0,len(_sb),105))
RD0=(0x40017cc1,0xc0017cc1,0x3FFE8341,0xBFFE8341,0x400184C1,0xC00184C1,0x400284C1,0xC00284C1,0x40027CC1,0xC0027CC1,0x3FFD8341,0xBFFD8341,0x3FFE7B41,0xBFFE7B41,0x3FFD7B41,0xBFFD7B41);RD1=T((-x)&M for x in RD0);LN2=D(2).ln()
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def ch(x,y,z):return(x&y)^((~x&M)&z)
def mj(x,y,z):return(x&y)^(x&z)^(y&z)
def fl2(fr):return(D(fr.numerator)/D(fr.denominator)).ln()/LN2
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
KD=(0x202A8F,0x2A8F,0x202A8D,0x2A8D,0x202A6F,0x2A6F,0x202A6D,0x2A6D,0x202A91,0x2A91,0x202A71,0x2A71)
H1="1k!&4vJE$4oHnby1lkU{D(#Jxshc?38({z<lbN<pY?g!|>AriilX*i~^6|cs{Kk}X?ALJ7GXd-8000CY(pRQU3ga7@pw^;9HSoDQ0004yG6SCCqYDDI#Mg*;HW0Zw001Fxx6G`B;?UZ=$r<D&HaWRU0008u%)c{2xXBR&&~@l3HhH;B"
def s39(cv,blk):
 w=list(blk)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;AL=[];EL=[]
 for i in R(39):
  t1=(h+S1(e)+ch(e,f,g)+K9[i]+w[i])&M;t2=(S0(a)+mj(a,b,c))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;AL+=[a];EL+=[e]
 return T((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))),AL,EL,w
def vi(w62,rm,os_):
 u=St.unpack(">35I",B8(H1));b0p=u[:15];pad=b"\x80"+bytes(55)+St.pack(">Q",1024);sl,sr=w62[14:22],w62[22:30];cvs,ks,gr=set(),set(),set()
 for i in R(4):
  r=u[15+5*i:20+5*i];b0=b0p+(r[0],);cv,_,_,_=s39(IV,b0);cvs.add(cv);a,b,c,d,e,f,g,h=cv;tg=r[1:]+w62[:8];ml=[]
  for j in R(12):
   t2=(S0(a)+mj(a,b,c))&M;ne=(tg[j]+d-t2)&M if j<8 else tg[j];t1=(ne-d)&M;ml.append((t1-h-S1(e)-ch(e,f,g)-K9[j])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
  ml=T(ml)+w62[8:12];mr=T((ml[j]+DW[j])&M for j in R(16));m0=St.pack(">32I",*(b0+ml))+pad;m1=St.pack(">32I",*(b0+mr))+pad;assert len(m0)==len(m1)==192 and m0[:64]==m1[:64] and m0!=m1 and m0[-64:]==m1[-64:];_,AL,EL,wL=s39(cv,ml);_,AR,ER,wR=s39(cv,mr);dw=[(wR[j]-wL[j])&M for j in R(39)];assert(AL[17],AL[16],AL[15],AL[14],EL[17],EL[16],EL[15],EL[14])==sl and(AR[17],AR[16],AR[15],AR[14],ER[17],ER[16],ER[15],ER[14])==sr;assert 0 in os_ and T(dw[:16])==DW and dw[16]==0xEEFFE000 and dw[17]==HB and not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0;assert((AR[18]-AL[18])&M)==HB and ER[18]==EL[18] and((ml[11]^((ml[11]+w62[31])&M))&M)==0x14044AA8;ds=(s0(mr[11])-s0(ml[11]))&M;ds1=(s1(wR[24])-s1(wL[24]))&M;assert ds in rm and dw[26]==((HB+ds+ds1)&M);gr.add(rm[ds]);e7=(w62[35]-ml[11])&M;k=(w62[38]-((w62[37]-mj(w62[1],w62[0],(e7-w62[36])&M))&M)-ch(w62[5],w62[4],e7))&0x3FFFFF;assert k in KD;ks.add(k)
 assert len(cvs)==len(ks)==4 and gr=={9830400,5636096,4194304};return 4,True
def tier(w):
 d=(s0((w+0xEBFBC9A8)&M)-s0(w))&0x7FFFFFFF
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
 tot=0
 for pm,pv,xe in scs:
  if pb is not None:
   if(pm&HB)and((pv>>31)&1)!=pb:continue
   pm|=HB;pv=(pv|HB)if pb else(pv&0x7FFFFFFF)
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
def mp5(sl,sr,dE,dW4,dW6,rt1,r28n):
 W7,Q6,Q5,Q4,e7,e6,e5,e4=sl;A7,V6,r5,r4,E7,E6,E5,E4=sr;assert A7==W7;da4,de4=(r4-Q4)&M,(E4-e4)&M;da5,de5,da6,de6=(r5-Q5)&M,(E5-e5)&M,(V6-Q6)&M,(E6-e6)&M;d18=(de4+((S1(E7)-S1(e7))&M)+((ch(E7,E6,E5)-ch(e7,e6,e5))&M))&M;t18=(mj(W7,V6,r5)-mj(W7,Q6,Q5))&M;assert((d18+t18)&M)==HB and((da4+d18)&M)==0 and((dE+da6)&M)==0xFA0E0040;X7=e7^E7;PT=T(sum(1<<i for i,bs in E(((11,22,31),(8,20,31),(10,19,31)))if j in bs)for j in R(32));T18=(dE-da5-de5)&M;DT2=(da5-dE)&M;T9=T((DT2-sg(s,(9,18,29)))&M for s in R(8));dg_=T(((E6>>b)&1)-((e6>>b)&1)for b in R(32));l6_=T((Q6>>b)&1 for b in R(32));r6_=T((V6>>b)&1 for b in R(32));t8_=T((T18>>b)&1 for b in R(32));sc9,sc0=sb(dE),sb(da6);c9l=T(c9 for c9 in sc9 if any(not(c9[2]&c0[2])for c0 in sc0));gc1,rc2,pc2={},{},{}
 def gm(M31,pm):
  k=(M31,pm);v=gc1.get(k)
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
  v=(len(pv),T(dp));gc1[k]=v;return v
 def mD(ds,pv,sh,dd,dx,rq):
  for i,(rd,xp)in E(ds):
   bt=1<<(sh+i);rq|=bt if(xp&pv).bit_count()&1 else 0
   for b in R(32):
    if b and(rd>>b)&1:dd[b]|=bt
    if(xp>>b)&1:dx[b]|=bt
  return rq
 def r22(x9,x0,p0):
  if x9&x0:return 0
  nd=(-dE)&M;pm=T(sum(1<<i for i,bs in E(((12,17,31),(26,31,13),(31,4,18)))if j in bs)for j in R(32));a9,a0,l0=[[(v>>b)&1 for b in R(32)]for v in(x9,x0,p0)];tot=0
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
 c9m=[]
 for c9 in c9l:
  pm,pv,xe=c9;M1=S1(xe);B7=X7&~xe;pl=pm|B7;rk,d19=gm(M1&0x7FFFFFFF,pl);dd,dx=[0]*32,[0]*32;rq=mD(d19,pv,0,dd,dx,0);c9m.append((c9,M1,B7,T(dd),T(dx),rq,(M1&0x7FFFFFFF)<<1,len(d19)))
 c9m=T(c9m)
 def gpm(c9,c0):
  k=(c9,c0);v=pc2.get(k)
  if v is not None:return v
  m9,v9,x9=c9;m0,v0,x0=c0
  if x9&x0:pc2[k]=False;return False
  RK=(x9,x0,v0&x0);N6=rc2.get(RK)
  if N6 is None:N6=rc2[RK]=r22(*RK)
  if not N6:pc2[k]=False;return False
  M9,M0=S1(x9),S1(x0);B7=X7&~x9;bx=(B7|(x0&~x9))&~m9;by=x9&~x0&~m0;MJ,NJ=m9|bx,m0|by;r9,d9=gm(M9&0x7FFFFFFF,MJ);r0,d0=gm(M0&0x7FFFFFFF,NJ);D0,D1,X9,X0=[0]*32,[0]*32,[0]*32,[0]*32;rq=mD(d0,v0,len(d9),D1,X0,mD(d9,v9,0,D0,X9,0));P_=len(d9)+len(d0);sh=64-MJ.bit_count()-NJ.bit_count()-r9-r0;v=(c9,c0,N6,M9,M0,bx,by,rq,P_,sh,(M9&0x7FFFFFFF)<<1,(M0&0x7FFFFFFF)<<1,T(D0),T(D1),T(X9),T(X0));pc2[k]=v;return v
 def m1(ad,l7,r7,pm=0,pv=0):
  K18=(S0(ad)+mj(ad,Q6,Q5)-Q4)&M;df_=[((r7>>b)&1)-((l7>>b)&1)for b in R(32)];a7_=[(ad>>b)&1 for b in R(32)];kb=[(K18>>b)&1 for b in R(32)];ac=[];tot=0
  for s in R(8):
   t19=T9[s];dp={32:1};tr_=[]
   for b in R(32):
    df,dg,u8,k_,u9=df_[b],dg_[b],t8_[b],kb[b],(t19>>b)&1;a7,l6,r6,p_m,ms=a7_[b],l6_[b],r6_[b],PT[b],b==31;nd={};tb={}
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
    if sc:tot+=sc;ac.append((tr_,{st:0 for st in dp if(st&7)==s}))
  if not tot:return 0,(),()
  cm_=[a for _,a in ac];nx=[None]*32
  for b in R(31,-1,-1):
   sg0={};nb=[];nc=[]
   for i,(tr_,_)in E(ac):
    cmn=cm_[i];cc={};tb=tr_[b]
    for st in sorted({x for x,_ in tb}):
     c0,c1=cmn.get(tb.get((st,0)),-1),cmn.get(tb.get((st,1)),-1)
     if c0<0 and c1<0:continue
     k=(c0,c1);fi=sg0.setdefault(k,len(nb))
     if fi==len(nb):nb.append(k)
     cc[st]=fi
    nc.append(cc)
   cm_=nc;nx[b]=nb
  st0=T(sorted({c[32]for c in cm_ if 32 in c}));lv=set(st0);tr=[]
  for b in R(32):
   d={};nl=set();nx_=nx[b]
   for st in sorted(lv):
    ed=T((c,e)for e,c in E(nx_[st])if c>=0)
    for c,_ in ed:nl.add(c)
    if ed:d[st]=ed
   tr.append(d);lv=nl
  return tot,st0,T(tr)
 def p20(st0,tr,l7,r7,cm):
  (pm,pv,xe),M1,B7,dd,dx,rq,da,ld=cm
  if ld<=12:
   bc=(M1+de6)&M;em,bm=[0]*32,[0]*32
   for b in R(32):
    if(xe>>b)&1:
     if(pv>>b)&1:bc=(bc+(((r7>>b&1)-1)<<b))&M;em[b]=2
     else:bc=(bc-((l7>>b&1)<<b))&M;em[b]=1
    elif(B7>>b)&1:
     d_=(r7>>b&1)-(l7>>b&1);bm[b]=2 if d_==1 else(1 if d_==-1 else 0)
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
   el=pv|sum(1<<b for j,b in E(fb)if(ix>>j)&1);er=(el+dE)&M;t20=(-(de6+((S1(er)-S1(el))&M)))&M;dp={(s,0):1 for s in st0}
   for b in R(32):
    tb0,eb,rb,l7,r7,tb=t20>>b&1,el>>b&1,er>>b&1,l7>>b&1,r7>>b&1,tr[b];nd={}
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
 def p21(st0,tr,l7,r7,mt):
  (m9,v9,x9),(m0,v0,x0),_,M9,M0,bx,by,rq,P_,sh,a20,a21,D0,D1,X9,X0=mt;Q0,Q1=(M9+de6)&M,(M0+((r7-l7)&M))&M;F0,F1,G0,G1,Y1=[0]*32,[0]*32,[0]*32,[0]*32,[0]*32;B7=X7&~x9
  for b in R(32):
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
  pmk=(1<<P_)-1;S_=P_;Z_=P_+2;U_=P_+4;dp={s<<U_:1 for s in st0}
  for b in R(32):
   H0,H1_,L0,L1=Q0>>b&1,Q1>>b&1,a20>>b&1,a21>>b&1;u0,u1,v1,w1=D0[b],D1[b],X9[b],X0[b];f0,f1,g0,g1,h1=F0[b],F1[b],G0[b],G1[b],Y1[b];xo=(0,1)if(bx>>b)&1 else(0,);yo=(0,1)if(by>>b)&1 else(0,);tb=tr[b];nd={};gd=nd.get
   for k0,w in dp.items():
    eds=tb.get(k0>>U_)
    if not eds:continue
    s0c=(k0>>Z_)&3;s1c=(k0>>S_)&3;p=k0&pmk
    for ns,e in eds:
     NB=ns<<U_;b0_=H0+s0c+(0 if not f0 else(e if f0==1 else 1-e));b1_=H1_+s1c+(0 if not f1 else(e if f1==1 else 1-e))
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
  return sum(w for k,w in dp.items()if(k&pmk)==rq)<<sh
 mult=F(rt1,1<<32)*F(r28n,1<<32)
 def evd(d):
  ad,l7,r7=(W7+d)&M,(e7+d)&M,(E7+d)&M;ma,st0,tr=m1(ad,l7,r7)
  if not ma:return F(0)
  nv=0
  for cm in c9m:
   if not p20(st0,tr,l7,r7,cm):continue
   c9=cm[0]
   for c0 in sc0:
    mt=gpm(c9,c0)
    if not mt:continue
    wt=p21(st0,tr,l7,r7,mt)
    if wt:nv+=wt*mt[2]
  return F(nv,1<<165)*mult
 return evd,m1
def do(sl,sr):
 a7,a6,a5=sl[:3];e7,e6,e5=sl[4:7];r6,r5=sr[1:3];E7,E6,E5=sr[4:7];mb=a6>>31;assert not(e7&1)and(E7&1)and(XE&3)==1;lm,tot,mp={},0,M
 for o in R(0xf77ff000,0xf8001001,2):
  if((e7+o)&M)^((E7+o)&M)!=XE:continue
  ok=1
  for f in OF8:
   d=(o+f)&M;l=(e7+d)&M;r=(E7+d)&M;a=(a7+d)&M;ds=(S1(r)-S1(l))&M;dc=(ch(r,E6,E5)-ch(l,e6,e5))&M;dm=(mj(a,r6,r5)-mj(a,a6,a5))&M
   if(l^r)!=XE or(a>>31)!=mb or ds!=0x7fffffa9 or dc!=M or dm!=0x40 or((ds+dc+dm)&M)!=0x7FFFFFE8:ok=0;break
  if ok:
   tot+=1;pg=o&0xFFFFF000;mp=min(mp,pg);lo,dp=o&0xFFF,pg-mp;lm[lo]=lm.get(lo,0)|(1 if dp==0 else 2 if dp==4096 else 4 if dp==(1<<23) else 8 if dp==0x801000 else 0)
 ul=sorted(lm);assert tot==324 and len(ul)==18 and all(lm[x]==15 for x in ul)
 return T(sorted(mp+x+(4096 if(((j&1)|((j>>1)&1))^((j>>2)&1))^1 else 0)+((1<<23) if(j&1)^1 else 0)for j,x in E(ul))),tot
def rb():
 sk,tb,ws,wm=[(0,0,0,0)],[0]*6,0,{1:9830400,4:5636096,5:4194304}
 while sk:
  w,b,ca,br=sk.pop()
  if b==32:
   t=tier(w)
   if not(w>>17&1)and not(w>>10&1):tb[t]+=1;ws+=wm.get(t,0)
   continue
  t1,c1,im=(0xEBFBC9A8>>b)&1,(0xE0C4255C>>b)&1,(0x14044AA8>>b)&1
  for wb in(0,1):
   sa=wb+t1+ca;df=c1-wb-br
   if((sa&1)^wb)!=im or(((0x7F106040>>b)&1)and(df&1)!=((0x4A106040>>b)&1)):continue
   sk.append((w|(wb<<b),b+1,sa>>1,int(df<0)))
 assert tb[1]==1536 and tb[2]==tb[3]==0 and tb[4]==1536 and tb[5]==1024 and ws==28051505152;return ws
def main():
 req=json.load(sys.stdin);O18,oh=do(AC[14:22],AC[22:30]);assert oh==324 and rb()==28051505152 and 1+144+10296+48+16==10505;w62=AC+O18;blob=St.pack("<62I",*w62);assert len(blob)==AL and hq.sha256(blob).hexdigest()==AS;a4,a5,a6,a7=w62[0:4];e8,e9,e10,e11=w62[4:8];w14,w15=w62[10],w62[11];sl,sr=w62[14:22],w62[22:30];d9,d11,d12,d24,d26=w62[30:35];c1,eb,c6,cp,rm,rv=w62[35:41];d19=w62[43];assert s1(w14)==0x9E319168 and s1(w15)==0x718360D7;assert((e11-a7-S1(e10)-ch(e10,e9,e8)-0x550C7DC3)&M)==c1;assert((a7-S0(a6)-mj(a6,a5,a4))&M)==eb and((a6-S0(a5))&M)==c6;assert((e10-a6-S1(e9)-0x243185BE)&M)==cp and rm==(e9^0x388A39B1)and(rv&~rm)==0;assert((s0((0x1100200C+d9)&M)-s0(0x1100200C))&M)==d24;sfo=shc=0
 for idx,ds0,sft,cv,ml07,dg in SF:
  ml=ml07+M8[idx]+AC[8:12];mr=T((ml[i]+DW[i])&M for i in R(16));assert ml!=mr and((s0(mr[11])-s0(ml[11]))&M)==ds0;hL,_AL,_,wL=s39(cv,ml);hR,_AR,_,wR=s39(cv,mr);hl="".join(f"{x:08x}"for x in hL);hr="".join(f"{x:08x}"for x in hR);al17=_AL[17];ar17=_AR[17];dw=[(wR[j]-wL[j])&M for j in R(39)];assert dw[24]==0x06020000 and dw[25]==dw[27]==dw[28]==0 and dw[26]==HB;assert hl==hr==dg and al17==ar17==((sl[0]+sft)&M);sfo+=1;shc+=int(sft!=0)
 assert sfo==8 and shc==4;s24,s26=sb(d24),sb(d26);r26n=[]
 for ds0,ds1 in zip(RD0,RD1):
  assert((ds0+ds1)&M)==0;cnt=d_s(s24,(-ds0)&M);assert cnt==2*d_s(s24,(-ds0)&M,0)==2*d_s(s24,(-ds0)&M,1);r26n.append(cnt)
 r26s=sum(r26n);r28n=d_s(s26,(-d12)&M);assert r26s==95485952 and r28n==(1<<29);assert len(O18)==len(set(O18))==18 and len(OF8)==8;evd,m1_=mp5(sl,sr,d19,d24,d26,r26n[0],r28n);assert m1_(sl[0],sl[4],sr[4])[0]==524288 and m1_(sl[0],sl[4],sr[4],AC[41],AC[42])[0]==131072;pd0=evd(0);sn,fr,uq=set(),[],set()
 for oi,ov in E(O18):
  for off in OF8:
   dk=(ov+off)&M;assert dk not in sn;sn.add(dk);p=evd(dk);uq.add(p);fr.append((p,oi,dk))
 mn,_,mk=min(fr,key=lambda x:x[0]);mx,_,xk=max(fr,key=lambda x:x[0]);tl,pl=fl2(mn),fl2(mx);sn,sg0=vi(w62,dict(zip(RD0,r26n)),sn);assert len(fr)==144 and len(uq)==64 and mk==0xF7FFFBF0 and xk==0xF7E00C8C and mn<=pd0<=mx;tc={}
 for l12 in R(4096):
  if not(l12&0x40)or tier((c1-(0x4A166000|l12))&M)==0:continue
  for b15 in R(4):
   for b19 in R(2):
    for Q1 in R(2):
     for b22 in R(4):
      for b31 in R(2):
       t=tier((c1-(0x4A166000|l12|(b15<<15)|(b19<<19)|(Q1<<21)|(b22<<22)|(b31<<31)))&M);tc[t]=tc.get(t,0)+1
 assert tc=={1:1536,4:1536,5:1024};t70=F(1,1<<70);o1,o2,o3=(F(mt.comb(k,2),1<<32)*mx for k in(41129,41769,41770));assert o1<t70 and o2<t70 and o3>=t70;tr=req["trials"];nt=len(tr);assert nt>=1;nc=4096;c9s=[];cxs=[];n9=[0]*16;nx=[0]*16;jt=[0]*256;s9=sx=q9=qx=p9x=xp=0
 for j in R(nc):
  sd=bytes.fromhex(tr[j%nt]["seed"]);jb=St.pack("<H",j//nt);dg=hq.sha256(sd+jb).digest()+hq.sha256(sd+jb+b"\1").digest();cv,_,_,_=s39(IV,St.unpack(">16I",dg));ce0=cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2])&M;cw0=ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-0x428A2F98&M;c9=0xdf4b1966-cw0&M;cx=c9-0x7750855e+cv[6]+0x71374491&M;c9s+=[c9];cxs+=[cx];n9[c9&15]+=1;nx[cx&15]+=1;jt[(c9>>28)<<4|cx>>28]+=1;xp+=(c9^cx).bit_count();u,v=c9/2**32,cx/2**32;s9+=u;sx+=v;q9+=u*u;qx+=v*v;p9x+=u*v
 cl=lambda a:sum(x==y for x,y in zip(sorted(a),sorted(a)[1:]));c9h,c9l,cxh,cxl=cl([x>>16 for x in c9s]),cl([x&65535 for x in c9s]),cl([x>>16 for x in cxs]),cl([x&65535 for x in cxs]);e16=nc*(nc-1)/131072;sd16=e16**.5;X2=lambda b,k:sum((v-nc/k)**2/(nc/k)for v in b);jc=X2(jt,256);x9,xx=X2(n9,16),X2(nx,16);cr=(p9x-s9*sx/nc)/((q9-s9*s9/nc)*(qx-sx*sx/nc))**.5;mxp=xp/nc;assert max(abs(c-e16)/sd16 for c in(c9h,c9l,cxh,cxl))<4.5 and max(x9,xx)<45 and jc<360 and abs(cr)<0.08 and 15.5<mxp<16.5;obs0={"adv_b":len(blob),"o18_t":len(fr),"o18_uq":len(uq),"tau":float(tl),"pmax":float(pl),"d0_l2":float(fl2(pd0)),"dk_ok":mk==0xF7FFFBF0 and xk==0xF7E00C8C,"t23_0":tc.get(2,0)==tc.get(3,0)==0,"r26_s":r26s,"r28_8":r28n==(1<<29),"sfs_ok":sfo==8 and shc==4,"siv_dk0":sn==4 and sg0,"h7_nc":nc,"h7_c9c":c9h,"h7_jchi":round(jc,2),"h7_corr":round(cr,5)};assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values());json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())