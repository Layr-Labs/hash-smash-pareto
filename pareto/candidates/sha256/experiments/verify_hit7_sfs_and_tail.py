"""Hit7_EL8SWAP 4-class 39R SFS + live P5a/E18 proof."""
from fractions import Fraction as Fr
import base64,hashlib,json,struct,sys
M=0xFFFFFFFF
DW=(0,0,0,0,0,0,0,0,0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000,0,0,0)
K=struct.unpack('>39I',bytes.fromhex('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e'))
AL15,AR15,AL16,AR16,A17,EL15,ER15,EL16,ER16,EL17,ER17=0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
EM,EV,DE19,K18,DE15,DA15,DE16,DE17,DA16=0x01186a41,0x00082040,0x00100040,0x124ac88b,0xe0040000,0x2013fe40,0xffffe200,0xfef7c801,0xf9fe0000
W12S='fe24c323992ddd74e0f43016538d83d9';S17L=(A17,AL16,AL15,0xfcccee0e,EL17,EL16,EL15,0x907c348b);S17R=(A17,AR16,AR15,0x7cccee4e,ER17,ER16,ER15,0x907c34a3)
R26=tuple((d^s,c)for d,c in((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304))for s in(0,0x80000000))
SFS=tuple((struct.unpack_from('>I',b,i)[0],b[i+4:i+36].hex(),b[i+36:i+84].hex(),b[i+84:i+116].hex())for b in(base64.b85decode('KmmNgo$djt+)_1C)VP%@yJXaai!SIW1L+E%*T)hE|3C&iqf5X@eX1!+_wTF_K*)+RDswL^kT!Xi$89ND-gDmk;Aej!D&orxcjS`c7A(P)GeP0*7ng&598C^nie9mm*AuAQ&t~jIoc*^_^oz)2KmLP3ByV*J)RWFsyNwa8Zj%i$y}WLCN0M1>Hlh2T_jLQvjga?zTd2b9M3Sey!>SPub0$6_!VS`s`1$Qy%bi83ciRGXZa~7gk_Yd^mF~ciOmS1jz2gc}St{#mJht0iOFuKYQW0iQUXXE8IHwo1KmmloG2aBH{q;n-LdNK5$2=FV*HkAxMMe(<*%K9AG}piJA9Gj(XsrZ7_XWAilLNeEk}eny;2ho$6!O&guG`c)F&o3V_XA+Kdwb1)7EZyFV<UGQ2935JW&4Z^NL4uK#g;|eQ<~6aUIs^*g%I`?KmCJ2#k?|a)$N5hfvP2t`QnzbO|D8^7iQA?CbRR3IbycP0Z~*-?3<1Va2usVT|b3F5=%912()B;?n|2rDMU{m0v$6n?lDIodsU@imBzt`1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U'),)for i in range(0,464,116))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
def st1(st,r,w):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def c39(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(cv);A=[];E=[]
 for r in range(39):s=st1(s,r,w[r]);A.append(s[0]);E.append(s[4])
 return A,E,w,''.join(f'{(cv[i]+s[i])&M:08x}'for i in range(8))
def mD(ds,pv,sh,dd,dx,rq):
 for i,(rd,xp)in enumerate(ds):
  bt=1<<(sh+i);rq|=bt if(xp&pv).bit_count()&1 else 0
  for b in range(32):
   if b and(rd>>b)&1:dd[b]|=bt
   if(xp>>b)&1:dx[b]|=bt
 return rq
def scb(d):
 o=[]
 def f(b,c,pm,pv,xe):
  if b==32:o.append((pm,pv,xe));return
  db=(d>>b)&1
  if c==db:f(b+1,c,pm,pv,xe)
  else:bt=1<<b;f(b+1,0,pm|bt,pv,xe|bt);f(b+1,1,pm|bt,pv|bt,xe|bt)
 f(0,0,0,0,0);return o
def gs1(M31,pm):
 fm=~pm&M;pv={};rk=0;dp=[]
 for j in range(31):
  if not(M31>>j)&1:continue
  rt=(1<<((j+6)%32))|(1<<((j+11)%32))|(1<<((j+25)%32));xf=rt&fm;xp=rt&pm;rd=1<<(j+1)
  while xf:
   lb=xf&-xf
   if lb in pv:a,b,c=pv[lb];xf^=a;rd^=b;xp^=c
   else:pv[lb]=(xf,rd,xp);rk+=1;break
  if not xf:dp.append((rd,xp))
 return rk,dp
def dsc(scs,tg,pb=None):
 t=0
 for pm,pv,xe in scs:
  if pb is not None:
   if(pm&0x80000000)and((pv>>31)&1)!=pb:continue
   pm|=0x80000000;pv=(pv|0x80000000)if pb else(pv&0x7fffffff)
  M1=s1(xe);Dv=(M1-tg)&M
  if Dv&1:continue
  r=Dv>>1;M31=M1&0x7fffffff
  if r&~M31:continue
  sp=s1(pv);pi={};ok=1
  for j in range(31):
   if not(M31>>j)&1:continue
   rt=(1<<((j+17)%32))|(1<<((j+19)%32))|((1<<(j+10))if j+10<32 else 0);xf=rt&~pm;rh=((r>>j)&1)^((sp>>j)&1)
   while xf:
    lb=xf&-xf
    if lb in pi:a,b=pi[lb];xf^=a;rh^=b
    else:pi[lb]=(xf,rh);break
   if not xf and rh:ok=0;break
  if ok:t+=1<<(32-pm.bit_count()-len(pi))
 return t
def m1a(pm_,pv_):
 pm=[0]*32
 for i,bs in enumerate(((11,22,31),(8,20,31),(10,19,31))):pm=[pm[j]|((1<<i)if j in bs else 0)for j in range(32)]
 t18=(DE19-DA15-DE15)&M;dt2=(DA15-DE19)&M;ac=[];tot=0
 for s in range(8):
  t19=(dt2-((-(1<<9)if s&1 else(1<<9))+(-(1<<18)if s&2 else(1<<18))+(-(1<<29)if s&4 else(1<<29))))&M;dp={32:1};trs=[]
  for b in range(32):
   df=((ER17>>b)&1)-((EL17>>b)&1);dg=((ER16>>b)&1)-((EL16>>b)&1);t18b=(t18>>b)&1;kb=(K18>>b)&1;t19b=(t19>>b)&1
   a7=(A17>>b)&1;l6=(AL16>>b)&1;r6=(AR16>>b)&1;p_m=pm[b];ms=int(b==31);eo=(((pv_>>b)&1),)if((pm_>>b)&1)else(0,1);nd={};tb={}
   for st,w in dp.items():
    br=(st>>5)-1;ca=(st>>4)&1;cm=(st>>3)&1;p=st&7
    for e in eo:
     v=(df if e else dg)-br
     if((v+4)&1)!=t18b:continue
     nb=(t18b-v)>>1
     if nb<-1 or nb>1:continue
     sa=e+kb+ca;a=sa&1;ar=a^ms;ml=(a&a7)^(a&l6)^(a7&l6);mr=(ar&a7)^(ar&r6)^(a7&r6);sm=ml+t19b+cm
     if(sm&1)!=mr:continue
     ns=(((nb+1)*2+(sa>>1))*2+(sm>>1))*8+(p^(p_m if a else 0));nd[ns]=nd.get(ns,0)+w;tb[(st,e)]=ns
   dp=nd;trs.append(tb)
   if not dp:break
  if len(trs)==32:
   sc=sum(w for st,w in dp.items()if(st&7)==s)
   if sc:tot+=sc;ac.append((trs,{st:0 for st in dp if(st&7)==s}))
 if not tot:return 0,[],[]
 cms=[a for _,a in ac];nx=[None]*32
 for b in range(31,-1,-1):
  sg={};nb=[];nc=[]
  for i,(trs,_)in enumerate(ac):
   cmn=cms[i];cmc={}
   for st in{x for x,_ in trs[b]}:
    a0=trs[b].get((st,0));c0=cmn[a0]if a0 in cmn else-1;a1=trs[b].get((st,1));c1=cmn[a1]if a1 in cmn else-1
    if c0<0 and c1<0:continue
    k=(c0,c1);fi=sg.get(k)
    if fi is None:fi=len(nb);sg[k]=fi;nb.append(k)
    cmc[st]=fi
   nc.append(cmc)
  cms=nc;nx[b]=nb
 st0=sorted({c[32]for c in cms if 32 in c});lv=set(st0);tr=[]
 for b in range(32):
  tb={};nl=set()
  for st in lv:
   c0,c1=nx[b][st];ed=[]
   if c0>=0:ed.append((c0,0));nl.add(c0)
   if c1>=0:ed.append((c1,1));nl.add(c1)
   if ed:tb[st]=ed
  tr.append(tb);lv=nl
 return tot,st0,tr
def p20(st0,tr,c19):
 pm,pv,xe=c19;M1=S1(xe);b17=(EL17^ER17)&~xe;pl=pm|b17;rk,d19=gs1(M1&0x7fffffff,pl)
 if len(d19)<=12:
  bc=(M1+DE16)&M;em=[0]*32;bm=[0]*32
  for b in range(32):
   if(xe>>b)&1:
    if not(pv>>b)&1:bc=(bc-(((EL17>>b)&1)<<b))&M;em[b]=1
    else:bc=(bc+((((ER17>>b)&1)-1)<<b))&M;em[b]=2
   elif(b17>>b)&1:
    d=((ER17>>b)&1)-((EL17>>b)&1)
    if d==1:bm[b]=2
    elif d==-1:bc=(bc-(1<<b))&M;bm[b]=1
  dd=[0]*32;dx=[0]*32;rq=0
  rq=mD(d19,pv,0,dd,dx,0)
  da=(M1&0x7fffffff)<<1;dp={(s,0,0):1 for s in st0}
  for b in range(32):
   cb=(bc>>b)&1;al=(da>>b)&1;d0,x0=dd[b],dx[b];e0,b0=em[b],bm[b];tb=tr[b];nd={}
   for(st,cd,p),w in dp.items():
    for ns,e in tb.get(st,()):
     ie=0 if e0==0 else(e if e0==1 else 1-e)
     for x in((0,1)if b0 else(0,)):
      sm=cb+ie+(0 if b0==0 else(x if b0==1 else 1-x))+cd;db=sm&1
      if db and not al:continue
      k=(ns,sm>>1,p^(d0 if db else 0)^(x0 if x else 0));nd[k]=nd.get(k,0)+w
   dp=nd
   if not dp:return 0
  return sum(w for(_,_,p),w in dp.items()if p==rq)<<(32-pl.bit_count()-rk)
 fb=[b for b in range(32)if not(pm>>b)&1];sb=0
 for ix in range(1<<len(fb)):
  el=pv
  for j,b in enumerate(fb):
   if(ix>>j)&1:el|=1<<b
  er=(el+DE19)&M;t20=(-(DE16+((S1(er)-S1(el))&M)))&M;dp={(s,0):1 for s in st0}
  for b in range(32):
   tb0=(t20>>b)&1;eb=(el>>b)&1;rb=(er>>b)&1;l7=(EL17>>b)&1;r7=(ER17>>b)&1;tb=tr[b];nd={}
   for(st,br),w in dp.items():
    for ns,e in tb.get(st,()):
     dc=(e if rb else r7)-(e if eb else l7)-br
     if(dc&1)!=tb0:continue
     nb=(tb0-dc)>>1
     if-1<=nb<=1:k=(ns,nb);nd[k]=nd.get(k,0)+w
   dp=nd
   if not dp:break
  sb+=sum(dp.values())
 return sb
def p20_21(st0,tr,c19,c20):
 m9,v9,x9=c19;m0,v0,x0=c20;M9,M0=S1(x9),S1(x0);b17=(EL17^ER17)&~x9
 bx=(b17|(x0&~x9))&~m9;by=(x9&~x0)&~m0;mj,nj=m9|bx,m0|by;r9,d9=gs1(M9&0x7fffffff,mj);r0,d0=gs1(M0&0x7fffffff,nj)
 b20,b21=(M9+DE16)&M,(M0+DE17)&M;e20=[0]*32;e21=[0]*32;xm0=[0]*32;xm1=[0]*32;ym1=[0]*32
 for b in range(32):
  bt=1<<b;i9,i0=(x9>>b)&1,(x0>>b)&1;p9,q9=(m9>>b)&1,(v9>>b)&1;p0,q0=(m0>>b)&1,(v0>>b)&1
  if i9:
   if not q9:b20=(b20-(((EL17>>b)&1)<<b))&M;e20[b]=1
   else:b20=(b20+((((ER17>>b)&1)-1)<<b))&M;e20[b]=2
  elif(b17>>b)&1:
   d=((ER17>>b)&1)-((EL17>>b)&1)
   if p9:
    if not q9:b20=(b20+(d<<b))&M
   else:
    if d==1:xm0[b]=2
    elif d==-1:b20=(b20-bt)&M;xm0[b]=1
  if i0 and i9:
   if not q0:b21=(b21+(((q9^1)-1)<<b))&M;e21[b]=2
   else:b21=(b21-(q9<<b))&M;e21[b]=1
  elif i0:
   if p9:
    if not q0:b21=(b21+((q9-1)<<b))&M;e21[b]=2
    else:b21=(b21-(q9<<b))&M;e21[b]=1
   else:b21=(b21-bt)&M;xm1[b],e21[b]=(1,2)if not q0 else(2,1)
  elif i9:
   if p0:b21=(b21+((q0 if not q9 else-q0)<<b))&M
   else:
    if not q9:ym1[b]=1
    else:b21=(b21-bt)&M;ym1[b]=2
 d20=[0]*32;d21=[0]*32;dx9=[0]*32;dx0=[0]*32;rq=0;sh=len(d9)
 rq=mD(d0,v0,sh,d21,dx0,mD(d9,v9,0,d20,dx9,0))
 a20,a21=(M9&0x7fffffff)<<1,(M0&0x7fffffff)<<1;dp={(s,0,0,0):1 for s in st0}
 for b in range(32):
  c20,c21=(b20>>b)&1,(b21>>b)&1;l20,l21=(a20>>b)&1,(a21>>b)&1;u0,u1,v1,w1=d20[b],d21[b],dx9[b],dx0[b]
  f0,f1,g0,g1,h1=e20[b],e21[b],xm0[b],xm1[b],ym1[b];xo=(0,1)if(bx>>b)&1 else(0,);yo=(0,1)if(by>>b)&1 else(0,);tb=tr[b];nd={}
  for(st,s0c,s1c,p),w in dp.items():
   for ns,e in tb.get(st,()):
    i0e=0 if not f0 else(e if f0==1 else 1-e);i1e=0 if not f1 else(e if f1==1 else 1-e)
    for x in xo:
     q0_=c20+i0e+(0 if not g0 else(x if g0==1 else 1-x))+s0c;db0=q0_&1
     if db0 and not l20:continue
     px=p^(u0 if db0 else 0)^(v1 if x else 0);ix1=0 if not g1 else(x if g1==1 else 1-x)
     for y in yo:
      q1_=c21+i1e+ix1+(0 if not h1 else(y if h1==1 else 1-y))+s1c;db1=q1_&1
      if db1 and not l21:continue
      k=(ns,q0_>>1,q1_>>1,px^(u1 if db1 else 0)^(w1 if y else 0));nd[k]=nd.get(k,0)+w
  dp=nd
  if not dp:return 0
 return sum(w for(_,_,_,p),w in dp.items()if p==rq)<<(64-mj.bit_count()-nj.bit_count()-r9-r0)
def r22(x9,x0,p0):
 if x9&x0:return 0
 nd=(-DE19)&M;pm=[0]*32
 for i,bs in enumerate(((12,17,31),(26,31,13),(31,4,18))):pm=[pm[j]|((1<<i)if j in bs else 0)for j in range(32)]
 a9=[(x9>>b)&1 for b in range(32)];a0=[(x0>>b)&1 for b in range(32)];l0=[(p0>>b)&1 for b in range(32)];tot=0
 for s in range(8):
  t23=(nd-(((-(1<<6)if s&1 else(1<<6))+(-(1<<20)if s&2 else(1<<20))+(-(1<<25)if s&4 else(1<<25)))&M))&M;dp=[0]*16;dp[0]=1
  for b in range(31):
   tb=(t23>>b)&1;m=pm[b];nq=[0]*16
   if not a9[b]and not a0[b]:
    for c in(0,1):
     sm=tb+c
     if sm&1:continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=dp[bi|p]<<1
      if v:nq[bo|p]+=v;nq[bo|(p^m)]+=v
   elif a9[b]:
    for c in(0,1):
     sm=tb+c
     if sm&1:continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=dp[bi|p]
      if v:nq[bo|p]+=v;nq[bo|(p^m)]+=v
   else:
    a,r2=l0[b],l0[b]^1
    for c in(0,1):
     bi=c<<3
     for e2 in(0,1):
      sm=(0 if e2 else a)+tb+c
      if(sm&1)!=(0 if e2 else r2):continue
      bo=(sm>>1)<<3;px=m if e2 else 0
      for p in range(8):
       v=dp[bi|p]
       if v:nq[bo|(p^px)]+=v
   dp=nq
  tb=(t23>>31)&1;m=pm[31];eo=(1,)if a9[31]else((0,)if a0[31]else(0,1));fo=(l0[31],)if a0[31]else(0,1);wt=2 if a0[31]else 1
  for c in(0,1):
   bi=c<<3
   for e1 in eo:
    for e0 in fo:
     for e2 in(0,1):
      sm=(e1 if e2 else e0)+tb+c
      if(sm&1)==(e1 if e2^1 else e0^a0[31]):tot+=dp[bi|(s^(m if e2 else 0))]*wt
 return tot
def t0():
 s4=0
 for ds,ch_,mh,eh in SFS:
  cv=[int(ch_[8*i:8*i+8],16)for i in range(8)];mL=[int((mh+W12S)[8*i:8*i+8],16)for i in range(16)];mR=[(mL[i]+DW[i])&M for i in range(16)]
  AL,EL,wL,hL=c39(cv,mL);AR,ER,wR,hR=c39(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
  s4+=int(mL!=mR and hL==hR==eh and((s0(mR[11])-s0(mL[11]))&M)==ds and EL[8]==0x8a4d80cb and AL[17]==AR[17]==A17 and EL[17]==EL17 and ER[17]==ER17 and((AR[18]-AL[18])&M)==0x80000000 and ER[18]==EL[18]and(EL[18]&EM)==EV and all(dw[i]==0 for i in range(18,24))and dw[24]==0x06020000 and dw[25]==0 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)))
 sc9,sc0,s24=scb(DE19),scb(DA16),scb(0x06020000)
 ma,sa,ta=m1a(0,0);me,se,te=m1a(EM,EV);n9=[(c,p20(se,te,c))for c in sc9];n9=[(c,v)for c,v in n9 if v>0]
 _,s6,t6=m1a(1<<6,0);_,s2,t2=m1a(1<<20,1<<20)
 ex=int(((EL17>>6)&1)==1 and((EL17>>20)&1)==0 and sum(p20(sa,ta,c)for c in sc9)==sum(v for _,v in n9)==558345748480 and sum(p20(s6,t6,c)for c in sc9)==0 and sum(p20(s2,t2,c)for c in sc9)==0)
 n21=np=nr=wr=n25=0
 for c9,_ in n9:
  for c0 in sc0:
   wt=p20_21(se,te,c9,c0);n21+=wt
   if wt:
    np+=1;n67=r22(c9[2],c0[2],c0[1]&c0[2])
    if n67:nr+=1;wr+=wt;n25+=wt*n67
 r26_ok=int(len(s24)==110 and all(dsc(s24,(-ds)&M)==cnt and dsc(s24,(-ds)&M,0)==dsc(s24,(-ds)&M,1)==cnt//2 for ds,cnt in R26))
 r28_ok=int(dsc(scb(0x80000000),0x00203000)==1<<29)
 mb=int(len(n9)==2 and np==32 and nr==21 and n21==81254398867275776 and wr==81239931417001984 and n25==674981706752757859719190650290176)
 p5=int(Fr(n25,1<<165)*Fr(9830400,1<<32)*Fr(1,8)==Fr(43908997970958825,1<<123))
 return{"sfs_4class_ok":s4,"m1a_unfilt":ma,"m1a_emask":me,"e18_b6_b20_excl_ok":ex,"m1b_live_nz_pairs":np,"m1b_live_nz_r22":nr,"m1b_live_exact_ok":mb,"r26_16cls_b31_ok":r26_ok,"r28_1of8_ok":r28_ok,"p5a_live_exact_ok":p5,"all_trial0_ok":int(s4==4 and ma==524288 and me==131072 and ex and mb and r26_ok and r28_ok and p5)}
def tn(sd):
 raw=hashlib.shake_256(bytes.fromhex(sd)).digest(512);dn=np=fn=b6=r28=0;rc=[0]*4
 tgs=((0xbffe833f,0x3ffe833f),(0xc0017cbf,0x40017cbf),(0xbffe7b3f,0x3ffe7b3f),(0xc0027cbf,0x40027cbf))
 for i in range(64):
  rv=int.from_bytes(raw[4*i:4*i+4],"big");w18=(((rv&~0x07086a01)|0x04082000)-0x7856f806)&M;w24=int.from_bytes(raw[256+4*i:260+4*i],"big")
  l8,r8=st1(S17L,18,w18),st1(S17R,18,w18);l9,r9=st1(l8,19,0),st1(r8,19,0);e=l8[4]
  if((r9[4]-l9[4])&M)==DE19 and r9[0]==l9[0]:
   dn+=1;np+=int((e&EM)==EV);l0,r0=st1(l9,20,0),st1(r9,20,0)
   if((r0[4]-l0[4])&M)==DA16 and r0[0]==l0[0]:fn+=int((e&EM)!=EV);b6+=int(((e>>6)&1)==1 and((e>>20)&1)==0)
  d=(s1((w24+0x06020000)&M)-s1(w24))&M
  for c in range(4):rc[c]+=int(d in tgs[c])
  r28+=int((s1((w24+0x80000000)&M)-s1(w24))&M==0x00203000)
 return{"r18_pass_denom":dn,"s18_emask_pass":np,"s18_fn_cnt":fn,"b6_b20_ok_cnt":b6,"r26_t1":rc[0],"r26_c1":rc[1],"r26_c2":rc[2],"r26_c0":rc[3],"r28_hit_cnt":r28}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
