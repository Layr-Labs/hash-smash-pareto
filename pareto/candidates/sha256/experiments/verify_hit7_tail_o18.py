#!/usr/bin/env python3
from decimal import Decimal,getcontext
from fractions import Fraction
import hashlib,json,math,struct,sys
getcontext().prec=100;M,AL,AS=0xFFFFFFFF,248,"a7794dcea04c9cca0031edc6dcb4f89ab5ce22e9f6dbd5379066a8be85024b7d";K39=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E);AC=(0x5388F6C6,0x569D0BEA,0x9835A0F0,0x5E2DB960,0x8A4D80CB,0x479A59F1,0xB8105C51,0x5B55A100,0xFE24C323,0x992DDD74,0xE0F43016,0x538D83D9,0x7D7CAACE,0x3B283423,0xCFA71A15,0xC647CA46,0x8FEBCBBE,0xFCCCEE0E,0xFBCDC570,0x542B7058,0xB079C1A7,0x907C348B,0xCFA71A15,0xC045CA46,0xAFFFC9FE,0x7CCCEE4E,0xFAC58D71,0x542B5258,0x907DC1A7,0x907C34A3,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,0x06020000,0x80000000,0xE0C4255C,0x1485AA8D,0xD95B41A8,0xC58ED314,0x7F106040,0x4A106040,0x01186A41,0x00082040,0x00100040);OCTS18=(0xF77FFBEE,0xF77FFBF2,0xF77FFBFE,0xF77FFC02,0xF77FFC0E,0xF7800BF6,0xF7800BFA,0xF7800C06,0xF7800C0A,0xF7FFFBF0,0xF7FFFBF4,0xF7FFFC00,0xF7FFFC04,0xF8000BEC,0xF8000BF8,0xF8000BFC,0xF8000C08,0xF8000C0C);OFFS8=(0x0,0x80,0x8000400,0x8000480,0xFFE00000,0xFFE00080,0x7E00400,0x7E00480);DW16=(0,0,0,0,0,0,0,0,0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000,0,0,0)
ML8_11=((0xE0677F21,0x2AE2CB0D,0x77E492E1,0x162CC195),(0x77DB0276,0x6E40C2B8,0x9207EFC4,0x95EEC091),(0x311BC3B9,0xF70360B8,0x7B7BCD7F,0x164EC193),(0x21D3334,0xEE314720,0x7B55A560,0x95C6C187))
SFS8=((0,0x40017CC1,0x0,(0x9DEE01A9,0xDC523552,0xD4B8952A,0xBB64D484,0x8B2EE828,0x3E90A9F,0xD7C71207,0xFF40063B),(0xA34BC048,0x7DAA294A,0xF7EFAC10,0x40C88A32,0x2A732F2C,0x90367996,0xC76D2959,0xDE73DEFC),"3341e1ee1797837d1c4d0e648a5eb195d713a8dbcf66ec449cfdb752f48bc863"),(1,0x3FFE8341,0x0,(0x246F750A,0xD493CE54,0xBB8D11AD,0x6E930D31,0xBDBC6E78,0x4792596D,0x36A1FB9E,0xF774FBD0),(0x8D90F77C,0x5BA8C2EC,0x4492A7BD,0xC3AA110E,0x73263E22,0xC20DD293,0xF8F9ED5B,0xCB9D45A9),"4c7153c6bde30a52592aeb6b3cb6db5d4b3f33b9521166505e90715238a717b4"),(2,0x400184C1,0x0,(0x31DF04A6,0xFDF544B9,0x42C6E868,0xC73C17AE,0xD754273D,0x45460F04,0xD913155D,0x34D7BFF1),(0x1F735803,0x68AD0442,0xF705B9CA,0x9303BC65,0x922E180E,0xE01CDE0F,0x14F2D4F8,0xAEDBD43A),"6323771c068db61e65fb8c0b485538e8c59645db539ad0655e0647998510f615"),(3,0x3FFD8341,0x0,(0xC5BC326F,0xD5ED8537,0x81AA2590,0xF9E296B1,0x4DAE4A5D,0x1766D2FB,0x26B3F38A,0x3962B6C6),(0x151544B,0xEC9B8E08,0x701BA543,0x5D3F8542,0x124B356E,0x8B4647C,0xEE4B9B0A,0x29444F1E),"04319e508f6946aa82e27abbdac7f9ccb8055496683d5f043437f4d5b30b23e6"),(0,0x40017CC1,0xF8000C8C,(0x2E2885FA,0xD06793B0,0x895D6B98,0xB72BF836,0x5B3D1852,0xE582B7D0,0x6F6466A4,0xF3D6D713),(0x146D4431,0x6A95D9F2,0x7BCBD292,0x353AA9EE,0xA2CA6DD0,0xC64D84C0,0x53E03F5D,0x4E395AAB),"0ca4bd1bd237db95c0c8d0d2e1c35c24588811bf9e74d3c636f93111ea322bba"),(1,0x3FFE8341,0xF7E00C8C,(0xE35FA313,0x954849A1,0x483DC2,0x1128710,0x2191416D,0x58370D48,0x42DAF6CB,0x75315BDD),(0xA87FB6BD,0x30A4D3FD,0x3F62B52A,0x53E9C717,0xC46F8487,0x3EC6F717,0x774A020D,0xCAD17A0),"3476a1c756fd889c93def571274ca2733ccdd4c2da0ac1def611849458244fa0"),(2,0x400184C1,0x108C,(0x152CEAC6,0x3ACE139B,0xABEA523E,0x1BF81E50,0x93CF5D83,0x1ADD664C,0x2D077E51,0x25C28FF9),(0x48D0162C,0x4A32FAA,0xB5203E4,0x11F31540,0x759FA376,0x9A425E55,0xF81C4D16,0xCB8DEE1A),"237cd70ff592ae16f3b908f4118070940a5b597c9e0d24735fc207267af18d41"),(3,0x3FFD8341,0xFFE0108C,(0x655E85BA,0xED367AA6,0x8D7B9F21,0x30A2FC0A,0xFCFE2421,0xFDF85118,0xE0C0CF06,0x3F070672),(0x2F3B9A02,0xDB7F8C1C,0x851D4C18,0xA3F6C9C0,0xBC5AFCAB,0xEBD98EC7,0xD5C32213,0x89A1FBD3),"91fba708c1b96db6c7c2dc38cfcb55a6d7b57e1a29f1545ae331220abdd962ce"))
R26_DS0=(0x40017CC1,0xC0017CC1,0x3FFE8341,0xBFFE8341,0x400184C1,0xC00184C1,0x400284C1,0xC00284C1,0x40027CC1,0xC0027CC1,0x3FFD8341,0xBFFD8341,0x3FFE7B41,0xBFFE7B41,0x3FFD7B41,0xBFFD7B41);R26_DS1=(0xBFFE833F,0x3FFE833F,0xC0017CBF,0x40017CBF,0xBFFE7B3F,0x3FFE7B3F,0xBFFD7B3F,0x3FFD7B3F,0xBFFD833F,0x3FFD833F,0xC0027CBF,0x40027CBF,0xC00184BF,0x400184BF,0xC00284BF,0x400284BF);LN2=Decimal(2).ln()
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def ch32(x,y,z):return(x&y)^((~x&M)&z)
def maj32(x,y,z):return(x&y)^(x&z)^(y&z)
def fl2(fr):return(Decimal(fr.numerator)/Decimal(fr.denominator)).ln()/LN2
def sha39_dm(cv,blk):
 w=list(blk)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;a17=0
 for i in range(39):
  t1=(h+S1(e)+ch32(e,f,g)+K39[i]+w[i])&M;t2=(S0(a)+maj32(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
  if i==17:a17=a
 return"".join(f"{(x+y)&M:08x}"for x,y in zip(cv,(a,b,c,d,e,f,g,h))),a17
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
 rec(0,0,0,0,0);return tuple(out)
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
  for j in range(31):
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
 DA14,DE14=(AR14-AL14)&M,(ER14-EL14)&M;DA15,DE15,DA16,DE16=(AR15-AL15)&M,(ER15-EL15)&M,(AR16-AL16)&M,(ER16-EL16)&M;dT1_18=(DE14+((S1(ER17)-S1(EL17))&M)+((ch32(ER17,ER16,ER15)-ch32(EL17,EL16,EL15))&M))&M;dT2_18=(maj32(A17,AR16,AR15)-maj32(A17,AL16,AL15))&M;assert((dT1_18+dT2_18)&M)==0x80000000 and((DA14+dT1_18)&M)==0 and((dE19+DA16)&M)==0xFA0E0040;XE17=EL17^ER17;PM_T=tuple(sum(1<<i for i,bs in enumerate(((11,22,31),(8,20,31),(10,19,31)))if j in bs)for j in range(32))
 T18=(dE19-DA15-DE15)&M;DT2=(DA15-dE19)&M;T19S=tuple((DT2-sg(s,(9,18,29)))&M for s in range(8))
 dgb=tuple(((ER16>>b)&1)-((EL16>>b)&1)for b in range(32))
 l6b=tuple((AL16>>b)&1 for b in range(32));r6b=tuple((AR16>>b)&1 for b in range(32))
 t18b=tuple((T18>>b)&1 for b in range(32));sc9,sc0=scb(dE19),scb(DA16);c9_live=tuple(c9 for c9 in sc9 if any(not(c9[2]&c0[2])for c0 in sc0));gs1_c,r22_c,pair_c={},{},{}
 def gs1m(M31,pm):
  k=(M31,pm);v=gs1_c.get(k)
  if v is not None:return v
  fm=~pm&M;pv={};dp=[]
  for j in range(31):
   if not(M31>>j&1):continue
   rt=1<<((j+6)%32)|1<<((j+11)%32)|1<<((j+25)%32);xf,xp,rd=rt&fm,rt&pm,1<<(j+1)
   while xf:
    lb=xf&-xf
    if lb in pv:a,b_,c_=pv[lb];xf^=a;rd^=b_;xp^=c_
    else:pv[lb]=(xf,rd,xp);break
   if not xf:dp.append((rd,xp))
  v=(len(pv),tuple(dp));gs1_c[k]=v;return v
 def mD(ds,pv,sh,dd,dx,rq):
  for i,(rd,xp)in enumerate(ds):
   bt=1<<(sh+i);rq|=bt if(xp&pv).bit_count()&1 else 0
   for b in range(32):
    if b and(rd>>b)&1:dd[b]|=bt
    if(xp>>b)&1:dx[b]|=bt
  return rq
 def r22(x9,x0,p0):
  if x9&x0:return 0
  nd=(-dE19)&M;pm=tuple(sum(1<<i for i,bs in enumerate(((12,17,31),(26,31,13),(31,4,18)))if j in bs)for j in range(32))
  a9,a0,l0=[[(v>>b)&1 for b in range(32)]for v in(x9,x0,p0)];tot=0
  for s in range(8):
   t23=(nd-(sg(s,(6,20,25))&M))&M;dp=[0]*16;dp[0]=1
   for b in range(31):
    tb,m_,nq=(t23>>b)&1,pm[b],[0]*16
    if not a0[b]:
     sh=0 if a9[b]else 1
     for c in(0,1):
      sm=tb+c
      if sm&1:continue
      bi,bo=c<<3,(sm>>1)<<3
      for p in range(8):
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
       for p in range(8):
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
  c9_meta.append((c9,M1,b17,tuple(dd),tuple(dx),rq,(M1&0x7FFFFFFF)<<1,len(d19)))
 c9_meta=tuple(c9_meta)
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
  v=(c9,c0,n67,M9,M0,bx,by,rq,psh,sh,(M9&0x7FFFFFFF)<<1,(M0&0x7FFFFFFF)<<1,tuple(d20),tuple(d21),tuple(dx9),tuple(dx0))
  pair_c[k]=v;return v
 def m1a(a7d,l7d,r7d):
  K18=(S0(a7d)+maj32(a7d,AL16,AL15)-AL14)&M
  dfb=[((r7d>>b)&1)-((l7d>>b)&1)for b in range(32)];a7b=[(a7d>>b)&1 for b in range(32)];kb=[(K18>>b)&1 for b in range(32)]
  ac=[];tot=0
  for s in range(8):
   t19=T19S[s];dp={32:1};trs=[]
   for b in range(32):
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
  for b in range(31,-1,-1):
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
  st0=tuple(sorted({c[32]for c in cms if 32 in c}));lv=set(st0);tr=[]
  for b in range(32):
   d={};nl=set();nxb=nx[b]
   for st in sorted(lv):
    ed=tuple((c,e)for e,c in enumerate(nxb[st])if c>=0)
    for c,_ in ed:nl.add(c)
    if ed:d[st]=ed
   tr.append(d);lv=nl
  return tot,st0,tuple(tr)
 def p20_ok(st0,tr,l7d,r7d,cm):
  (pm,pv,xe),M1,b17,dd,dx,rq,da,ld=cm
  if ld<=12:
   bc=(M1+DE16)&M;em,bm=[0]*32,[0]*32
   for b in range(32):
    if(xe>>b)&1:
     if(pv>>b)&1:bc=(bc+(((r7d>>b&1)-1)<<b))&M;em[b]=2
     else:bc=(bc-((l7d>>b&1)<<b))&M;em[b]=1
    elif(b17>>b)&1:
     d_=(r7d>>b&1)-(l7d>>b&1);bm[b]=2 if d_==1 else(1 if d_==-1 else 0)
     if d_==-1:bc=(bc-(1<<b))&M
   dp={(s,0,0):1 for s in st0}
   for b in range(32):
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
  fb=[b for b in range(32)if not(pm>>b&1)]
  for ix in range(1<<len(fb)):
   el=pv|sum(1<<b for j,b in enumerate(fb)if(ix>>j)&1);er=(el+dE19)&M;t20=(-(DE16+((S1(er)-S1(el))&M)))&M
   dp={(s,0):1 for s in st0}
   for b in range(32):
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
  for b in range(32):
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
  for b in range(32):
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
 mult=Fraction(r26_t1,1<<32)*Fraction(r28_num,1<<32)
 def eval_d(d):
  a7d,l7d,r7d=(A17+d)&M,(EL17+d)&M,(ER17+d)&M;ma,st0,tr=m1a(a7d,l7d,r7d)
  if not ma:return Fraction(0)
  n25=0
  for cm in c9_meta:
   if not p20_ok(st0,tr,l7d,r7d,cm):continue
   c9=cm[0]
   for c0 in sc0:
    mt=get_pm(c9,c0)
    if not mt:continue
    wt=p20_21(st0,tr,l7d,r7d,mt)
    if wt:n25+=wt*mt[2]
  return Fraction(n25,1<<165)*mult
 return eval_d
def main():
 req=json.load(sys.stdin);w62=AC+OCTS18;blob=struct.pack("<62I",*w62)
 assert len(blob)==AL and hashlib.sha256(blob).hexdigest()==AS
 a4,a5,a6,a7=w62[0:4];e8,e9,e10,e11=w62[4:8];w14,w15=w62[10],w62[11]
 s17l,s17r=w62[14:22],w62[22:30];dw9,dw11,dw12,dw24,dw26=w62[30:35];cw11,e7b,ce6,ckp,r2m,r2v=w62[35:41];de19=w62[43]
 assert s1(w14)==0x9E319168 and s1(w15)==0x718360D7
 assert((e11-a7-S1(e10)-ch32(e10,e9,e8)-0x550C7DC3)&M)==cw11;assert((a7-S0(a6)-maj32(a6,a5,a4))&M)==e7b and((a6-S0(a5))&M)==ce6;assert((e10-a6-S1(e9)-0x243185BE)&M)==ckp and r2m==(e9^0x388A39B1)and(r2v&~r2m)==0;assert((s0((0x1100200C+dw9)&M)-s0(0x1100200C))&M)==dw24;sfs_ok=sh_cnt=0
 for idx,ds0,sft,cv,ml07,dg in SFS8:
  ml=ml07+ML8_11[idx]+AC[8:12];mr=tuple((ml[i]+DW16[i])&M for i in range(16))
  assert ml!=mr and((s0(mr[11])-s0(ml[11]))&M)==ds0
  hl,al17=sha39_dm(cv,ml);hr,ar17=sha39_dm(cv,mr)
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
 assert len(fr)==144 and len(uniq)==64 and mdk==0xF7FFFBF0 and xdk==0xF7E00C8C and mn<=p5a_d0<=mx
 tc={}
 for l12 in range(4096):
  if not(l12&0x40)or tier((cw11-(0x4A166000|l12))&M)==0:continue
  for b15 in range(4):
   for b19 in range(2):
    for b21 in range(2):
     for b22 in range(4):
      for b31 in range(2):
       t=tier((cw11-(0x4A166000|l12|(b15<<15)|(b19<<19)|(b21<<21)|(b22<<22)|(b31<<31)))&M);tc[t]=tc.get(t,0)+1
 assert tc=={1:1536,4:1536,5:1024}
 t70=Fraction(1,1<<70);o1=Fraction(math.comb(41129,2),1<<32)*mx;o2=Fraction(math.comb(41769,2),1<<32)*mx;o3=Fraction(math.comb(41770,2),1<<32)*mx
 assert o1<t70 and o2<t70 and o3>=t70
 obs0={"advice_bytes":len(blob),"advice_sha256_ok":True,"o18_octets":len(OCTS18),"o18_targets":len(fr),"o18_unique_rationals":len(uniq),"tau_o18_log2":float(tl),"p_max_o18_log2":float(pl),"delta0_log2":float(fl2(p5a_d0)),"dk_bounds_ok":mdk==0xF7FFFBF0 and xdk==0xF7E00C8C,"t2_t3_zero_ok":tc.get(2,0)==0 and tc.get(3,0)==0,"r26_sum_num":r26_sum,"r28_is_one_eighth":r28_num==(1<<29),"sfs_8_of_8_ok":sfs_ok==8,"sfs_shifted_4_ok":sh_cnt==4,"ov_41129_log2":float(fl2(o1)),"ov_bounds_ok":o1<t70 and o2<t70 and o3>=t70}
 assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values())
 json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
