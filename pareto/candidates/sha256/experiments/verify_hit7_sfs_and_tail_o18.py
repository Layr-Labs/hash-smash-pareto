from decimal import Decimal,localcontext
from fractions import Fraction as Fr
import base64,hashlib,json,math,struct,sys
M=0xFFFFFFFF
DW=[0]*8+[0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000,0,0,0]
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in [n for n in range(2,170) if all(n%d for d in range(2,n))][:39])
a6,bS,ak,aJ,N,Z,ad=0xfcccee0e,0x7cccee4e,0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15
bT,bU,am,a8,O,an,P,ao=0x907c348b,0x907c34a3,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
bV,aX,Q,ba,aK,bb=0x7d7caace,0x3b283423,0x00100040,0xf9fe0000,0x2013fe40,0xe0040000
bu,aL,aB,aC,aD,aM,aN=0x7856f806,0xffffffff,0x7fffffa9,0x00203000,0x11002000,0xfef7c801,0x01084801
ap,aq=0x01186a41,0x00082040
aG= '67.736238212045'
aA= '67.700293052094'
a5= 'fe24c323992ddd74e0f43016538d83d9'
aH=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c,)
B= '2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97'
ab=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in aH for k in range(4))
F=tuple(x for d in ab for x in (d,(d-0x00200000)&M))
bq=tuple((d^s,c) for d,c in ((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304),(0x3ffd8441,5586944),(0x3ffe8441,5586944),(0x3ffd7c41,5570560),(0x3ffe7c41,5570560),(0x40017bc1,4456448),(0x400183c1,4456448),(0x40027bc1,4456448),(0x400283c1,4456448),) for s in (0,0x80000000))
cq=tuple((struct.unpack_from('>I',b,i)[0],b[i+4:i+36].hex(),b[i+36:i+84].hex(),b[i+84:i+116].hex()) for b in (base64.b85decode('KmmNgo$djt+)_1C)VP%@yJXaai!SIW1L+E%*T)hE|3C&iqf5X@eX1!+_wTF_K*)+RDswL^kT!Xi$89ND-gDmk;Aej!D&orxcjS`c7A(P)GeP0*7ng&598C^nie9mm*AuAQ&t~jIoc*^_^oz)2KmLP3ByV*J)RWFsyNwa8Zj%i$y}WLCN0M1>Hlh2T_jLQvjga?zTd2b9M3Sey!>SPub0$6_!VS`s`1$Qy%bi83ciRGXZa~7gk_Yd^mF~ciOmS1jz2gc}St{#mJht0iOFuKYQW0iQUXXE8IHwo1KmmloG2aBH{q;n-LdNK5$2=FV*HkAxMMe(<*%K9AG}piJA9Gj(XsrZ7_XWAilLNeEk}eny;2ho$6!O&guG`c)F&o3V_XA+Kdwb1)7EZyFV<UGQ2935JW&4Z^NL4uK#g;|eQ<~6aUIs^*g%I`?KmCJ2#k?|a)$N5hfvP2t`QnzbO|D8^7iQA?CbRR3IbycP0Z~*-?3<1Va2usVT|b3F5=%912()B;?n|2rDMU{m0v$6n?lDIodsU@imBzt`1Tmgak7-7#g5r9++Q<3KxCK;}Xgyy9G&l6svkN2U'),) for i in range(0,464,116))
bO=tuple((struct.unpack_from('>I',b,i)[0],struct.unpack_from('>I',b,i+4)[0],b[i+8:i+40].hex(),b[i+40:i+88].hex(),b[i+88:i+120].hex()) for b in (base64.b85decode('_y7!yKmmNgE+~ci&}WmdiCt@$w=4KITRj+3<$|}+Z)9eq^VZiB6m3K?YL(gYd&|<2H9D#8qRMU1#!ZC4Q{X>cPB~hu;Aej!D&orxcjS`c7A(P)45Ymq(l^_cz{t?j;lo@cScnn7o^;d3Hu*6T>M|?3_uveSKmLP3<6ol_l}JgU07yN;0TPE0A(26CST_wwLfZDrbunArsDHM-Fr?G{KVr2iQ|ZSS#BYR$KF0SKcS-^c46PTSciRGXZa~7gk_Yd^mF~ciG<KoKR{e;aliu}lCrqMqJk8X?+6uwm_7Q}XSR_xN000n-Kmmlo6)ft;I?fZDtLjod8~7ejlh0j)8r^10EeC#4CBl#SNYEB61fwsi3sM8*5%U#5b)TblnnGSx_#90Z%Z=_DF&o3V_XA+Kdwb1)7EZyFBYf8n^^&d@^SKE05rA-%3R_uxo(&{(U&03_dhv}x|KJdeKmCJ2WnP84?KXO*jeDOVFrxel{Qe{%{rFKB;K0uYKL-YKFFTq7+kcE4g&j;7qxQ+byjuLL>)DRS)x#naiJ|+`0v$6n?lDIodsU@imBzt`k^83z!MSa=$HLq=&&yS&*R_5cDe+WV<1r!%z1d>U'),) for i in range(0,480,120))
R= lambda x,n:((x>>n)|(x<<(32-n)))&M
S0= lambda x:R(x,2)^R(x,13)^R(x,22)
S1= lambda x:R(x,6)^R(x,11)^R(x,25)
s0= lambda x:R(x,7)^R(x,18)^(x>>3)
s1= lambda x:R(x,17)^R(x,19)^(x>>10)
I= lambda x,y,z:((x&y)^((~x&M)&z))&M
C= lambda x,y,z:((x&y)^(x&z)^(y&z))&M
sg= lambda s,bs:sum(-(1<<b) if s&(1<<i) else 1<<b for i,b in enumerate(bs))
mp= lambda f,e:0 if not f else (e if f==1 else 1-e)
def aa(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+I(e,f,g)+K[r]+w)&M
 t2=(S0(a)+C(a,b,c))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def bJ(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):
  w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(cv);A=[];E=[]
 for r in range(39):
  s=aa(s,r,w[r]);A.append(s[0]);E.append(s[4])
 return A,E,w, ''.join(f'{(cv[i]+s[i])&M:08x}' for i in range(8))
def ai(d):
 return (((ad+d)&M,N,ak,a6,(P+d)&M,O,am,bT),((ad+d)&M,Z,aJ,bS,(ao+d)&M,an,a8,bU))
def l(d):
 al,el,er=(ad+d)&M,(P+d)&M,(ao+d)&M
 G=(bu+(S1(el)-S1(P))+(I(el,O,am)-I(P,O,am)))&M
 k18=(S0(al)+C(al,N,ak)-a6)&M
 return al,el,er,G,k18
def H(w18,d):
 al,el,er,G,k18=l(d)
 bW=(G+w18)&M;bv=(G+k18+w18)&M
 bX=(bb+(I(bW,er,an)-I(bW,el,O)))&M
 if (aK+bX)&M!=Q:
  return 0
 bd=(bv+0x80000000)&M
 bw=((S0(bd)-S0(bv))+(C(bd,al,Z)-C(bv,al,N)))&M
 return int((bX+bw)&M==0)
def mD(ds,pv,sh,dd,dx,rq):
 for i,(rd,xp) in enumerate(ds):
  bt=1<<(sh+i)
  rq|=bt if (xp&pv).bit_count()&1 else 0
  for b in range(32):
   if b and (rd>>b)&1:
    dd[b]|=bt
   if (xp>>b)&1:
    dx[b]|=bt
 return rq
def bK(d):
 o=[]
 def f(b,c,pm,pv,xe):
  if b==32:
   o.append((pm,pv,xe)); return
  db=(d>>b)&1
  if c==db:
   f(b+1,c,pm,pv,xe)
  else:
   bt=1<<b;f(b+1,0,pm|bt,pv,xe|bt);f(b+1,1,pm|bt,pv|bt,xe|bt)
 f(0,0,0,0,0); return o
def b7(M31,pm):
 fm=~pm&M;pv={};dp=[]
 for j in range(31):
  if not M31>>j&1: continue
  rt=1<<(j+6)%32|1<<(j+11)%32|1<<(j+25)%32;xf=rt&fm;xp=rt&pm;rd=1<<j+1
  while xf:
   lb=xf&-xf
   if lb in pv:
    a,b,c=pv[lb];xf^=a;rd^=b;xp^=c
   else:
    pv[lb]=(xf,rd,xp); break
  if not xf:dp.append((rd,xp))
 return len(pv),dp
def bM(scs,tg,pb=None):
 t=0
 for pm,pv,xe in scs:
  if pb is not None:
   if pm&0x80000000 and pv>>31&1!=pb: continue
   pm|=0x80000000;pv=pv|0x80000000 if pb else pv&0x7fffffff
  M1=s1(xe);Dv=(M1-tg)&M
  if Dv&1: continue
  r=Dv>>1;M31=M1&0x7fffffff
  if r&~M31: continue
  sp=s1(pv);pi={};ok=1
  for j in range(31):
   if not M31>>j&1: continue
   xf=(1<<(j+17)%32|1<<(j+19)%32|(1<<j+10 if j+10<32 else 0))&~pm
   rh=r>>j&1^sp>>j&1
   while xf:
    lb=xf&-xf
    if lb in pi:a,b=pi[lb];xf^=a;rh^=b
    else:pi[lb]=(xf,rh); break
   if not xf and rh:ok=0; break
  if ok:t+=1<<32-pm.bit_count()-len(pi)
 return t
cr=[sum(1<<i for i,bs in enumerate(((11,22,31),(8,20,31),(10,19,31))) if j in bs) for j in range(32)]
bP=[sum(1<<i for i,bs in enumerate(((12,17,31),(26,31,13),(31,4,18))) if j in bs) for j in range(32)]
def ce(el,er,a7,k18,pm_=0,pv_=0):
 cs=(Q-aK-bb)&M;bw=(aK-Q)&M;ac=[];ae=0
 for s in range(8):
  cw=(bw-sg(s,(9,18,29)))&M;dp={32:1};aE=[]
  for b in range(32):
   df,dg=((er>>b)&1)-((el>>b)&1),((an>>b)&1)-((O>>b)&1)
   bp,kb,ck=(cs>>b)&1,(k18>>b)&1,(cw>>b)&1
   av,l6,r6,pm,ms=(a7>>b)&1,(N>>b)&1,(Z>>b)&1,cr[b],b==31
   eo=(((pv_>>b)&1),) if (pm_>>b)&1 else (0,1);nd={};tb={}
   for st,w in dp.items():
    br,ca,cm,p=(st>>5)-1,(st>>4)&1,(st>>3)&1,st&7
    for e in eo:
     v=(df if e else dg)-br
     if (v+4)&1!=bp: continue
     nb=(bp-v)>>1
     if nb<-1 or nb>1: continue
     sa=e+kb+ca;a=sa&1;ar=a^ms;sm=((a&av)^(a&l6)^(av&l6))+ck+cm
     if sm&1!=((ar&av)^(ar&r6)^(av&r6)): continue
     ns=(((nb+1)*2+(sa>>1))*2+(sm>>1))*8+(p^(pm if a else 0))
     nd[ns]=nd.get(ns,0)+w;tb[(st,e)]=ns
   dp=nd;aE.append(tb)
   if not dp: break
  if len(aE)==32:
   sc=sum(w for st,w in dp.items() if st&7==s)
   if sc:ae+=sc;ac.append((aE,{st:0 for st in dp if st&7==s}))
 if not ae: return 0,[],[]
 bz=[a for _,a in ac];nx=[None]*32
 for b in range(31,-1,-1):
  cy={};nb=[];nc=[]
  for i,(aE,_) in enumerate(ac):
   cJ=bz[i];ci={}
   for st in {x for x,_ in aE[b]}:
    c0,c1=(cJ.get(aE[b].get((st,e)),-1) for e in (0,1))
    if c0<0 and c1<0: continue
    k=(c0,c1);fi=cy.setdefault(k,len(nb))
    if fi==len(nb):nb.append(k)
    ci[st]=fi
   nc.append(ci)
  bz=nc;nx[b]=nb
 st0=sorted({c[32] for c in bz if 32 in c});lv=set(st0);tr=[]
 for b in range(32):
  tb={};nl=set()
  for st in lv:
   ed=tuple((c,e) for e,c in enumerate(nx[b][st]) if c>=0)
   for c,_ in ed:nl.add(c)
   if ed:tb[st]=ed
  tr.append(tb);lv=nl
 return ae,st0,tr
bQ={};bR={};aI={}
def cB(c9):
 g=bQ.get(c9)
 if g is not None: return g
 pm,pv,xe=c9;M1=S1(xe);S=aN&~xe;pl=pm|S;rk,cz=b7(M1&0x7fffffff,pl)
 dd=[0]*32;dx=[0]*32;rq=mD(cz,pv,0,dd,dx,0)
 g=(M1,S,pl,rk,tuple(dd),tuple(dx),rq,M1&0x7fffffff,32-pl.bit_count()-rk,tuple(range(32)))
 bQ[c9]=g; return g
def cn(el,er,st0,tr,c9):
 pm,pv,xe=c9;M1,S,pl,rk,dd,dx,rq,cA,sh,_=cB(c9)
 bc=(M1+bj)&M;em=[0]*32;bm=[0]*32
 for b in range(32):
  if xe>>b&1:
   if pv>>b&1:bc=(bc+((er>>b&1)-1<<b))&M;em[b]=2
   else:bc=(bc-((el>>b&1)<<b))&M;em[b]=1
  elif S>>b&1:
   d=(er>>b&1)-(el>>b&1);bm[b]=2 if d==1 else 1 if d==-1 else 0
   if d==-1:bc=(bc-(1<<b))&M
 be=1<<rk;at=be<<2;dp={s*at:1 for s in st0};aO=be-1
 for b in range(32):
  cb,al,d0,x0,e0,b0,tb=bc>>b&1,cA>>(b-1)&1 if b else 0,dd[b],dx[b],em[b],bm[b],tr[b];nd={};ng=nd.get
  for ky,w in dp.items():
   st=ky//at;rm=ky%at;cd=rm>>rk;p=rm&aO
   ed=tb.get(st)
   if not ed: continue
   for ns,e in ed:
    ie=cb+mp(e0,e)+cd;q=ns*at
    if not b0:
     db=ie&1
     if db and not al: continue
     nk=q+((ie>>1)<<rk)+(p^(d0 if db else 0));nd[nk]=ng(nk,0)+w
    else:
     sm=ie+mp(b0,0);db=sm&1
     if not (db and not al):nk=q+((sm>>1)<<rk)+(p^(d0 if db else 0));nd[nk]=ng(nk,0)+w
     sm=ie+mp(b0,1);db=sm&1
     if not (db and not al):nk=q+((sm>>1)<<rk)+(p^(d0 if db else 0)^x0);nd[nk]=ng(nk,0)+w
  dp=nd
  if not dp: return 0
 return sum(w for ky,w in dp.items() if (ky&aO)==rq)<<sh
def cE(c9,c0):
 ky=(c9,c0);g=bR.get(ky)
 if g is not None: return g
 m9,v9,x9=c9;m0,v0,x0=c0;M9,M0=S1(x9),S1(x0);S=aN&~x9
 bx=(S|x0&~x9)&~m9;by=x9&~x0&~m0;mj,nj=m9|bx,m0|by
 r9,d9=b7(M9&0x7fffffff,mj);r0,d0=b7(M0&0x7fffffff,nj)
 J=(M0+aM)&M;aY=[0]*32;bY=[0]*32;bZ=[0]*32
 for b in range(32):
  bt=1<<b;i9,i0,p9,q9,p0,q0=x9>>b&1,x0>>b&1,m9>>b&1,v9>>b&1,m0>>b&1,v0>>b&1
  if i0 and i9:J=(J+((-q9 if q0 else (q9^1)-1)<<b))&M;aY[b]=1 if q0 else 2
  elif i0:
   if p9:J=(J+((-q9 if q0 else q9-1)<<b))&M;aY[b]=1 if q0 else 2
   else:J=(J-bt)&M;bY[b],aY[b]=(2,1) if q0 else (1,2)
  elif i9:
   if p0:J=(J+((-q0 if q9 else q0)<<b))&M
   else:bZ[b]=2 if q9 else 1;J=(J-(bt if q9 else 0))&M
 bf=[0]*32;bg=[0]*32;b1=[0]*32;b2=[0]*32
 rq=mD(d0,v0,len(d9),bg,b2,mD(d9,v9,0,bf,b1,0));rk=len(d9)+len(d0)
 cC,cD=M9&0x7fffffff,M0&0x7fffffff
 g=(S,bx,by,rk,rq,64-mj.bit_count()-nj.bit_count()-r9-r0,tuple((J>>b&1,cC>>(b-1)&1 if b else 0,cD>>(b-1)&1 if b else 0,bf[b],bg[b],b1[b],b2[b],aY[b],bY[b],bZ[b],bx>>b&1,by>>b&1) for b in range(32)))
 bR[ky]=g; return g
def cp(el,er,st0,tr,c9,c0):
 m9,v9,x9=c9;S,bx,by,rk,rq,sh,bs=cE(c9,c0);M9=S1(x9);T=(M9+bj)&M;bA=[0]*32;b3=[0]*32
 for b in range(32):
  i9,p9,q9=x9>>b&1,m9>>b&1,v9>>b&1
  if i9:
   if q9:T=(T+((er>>b&1)-1<<b))&M;bA[b]=2
   else:T=(T-((el>>b&1)<<b))&M;bA[b]=1
  elif S>>b&1:
   d=(er>>b&1)-(el>>b&1)
   if p9:T=(T+((0 if q9 else d)<<b))&M
   else:b3[b]=2 if d==1 else 1 if d==-1 else 0;T=(T-(1<<b if d==-1 else 0))&M
 bB=rk+2;bC=rk+4;bh=(1<<rk)-1;dp={s<<bC:1 for s in st0}
 for b in range(32):
  tb=tr[b];cK,cj,aF,u0,u1,v1,w1,f1,g1,h1,xb,yb=bs[b];cL,f0,g0=T>>b&1,bA[b],b3[b]
  nd={};ng=nd.get
  for ky,w in dp.items():
   st=ky>>bC;ed=tb.get(st)
   if not ed: continue
   cM=(ky>>bB)&3;cN=(ky>>rk)&3;p=ky&bh
   for ns,e in ed:
    bL=cL+mp(f0,e)+cM;aV=cK+mp(f1,e)+cN;q=ns<<bC
    if not xb:
     aW=bL&1
     if aW and not cj: continue
     aj=(bL>>1)<<bB;px=p^(u0 if aW else 0)
     if not yb:
      D=aV&1
      if D and not aF: continue
      nk=q|aj|((aV>>1)<<rk)|(px^(u1 if D else 0));nd[nk]=ng(nk,0)+w
     else:
      L=aV+mp(h1,0);D=L&1
      if not (D and not aF):nk=q|aj|((L>>1)<<rk)|(px^(u1 if D else 0));nd[nk]=ng(nk,0)+w
      L=aV+mp(h1,1);D=L&1
      if not (D and not aF):nk=q|aj|((L>>1)<<rk)|(px^(u1 if D else 0)^w1);nd[nk]=ng(nk,0)+w
    else:
     for x in (0,1):
      co=bL+mp(g0,x);aW=co&1
      if aW and not cj: continue
      aj=(co>>1)<<bB;px=p^(u0 if aW else 0)^(v1 if x else 0);a4=aV+mp(g1,x)
      if not yb:
       D=a4&1
       if D and not aF: continue
       nk=q|aj|((a4>>1)<<rk)|(px^(u1 if D else 0));nd[nk]=ng(nk,0)+w
      else:
       L=a4+mp(h1,0);D=L&1
       if not (D and not aF):nk=q|aj|((L>>1)<<rk)|(px^(u1 if D else 0));nd[nk]=ng(nk,0)+w
       L=a4+mp(h1,1);D=L&1
       if not (D and not aF):nk=q|aj|((L>>1)<<rk)|(px^(u1 if D else 0)^w1);nd[nk]=ng(nk,0)+w
  dp=nd
  if not dp: return 0
 return sum(w for ky,w in dp.items() if (ky&bh)==rq)<<sh
bj,aM=0xffffe200,0xfef7c801
def cO(x9,x0,p0):
 ky=(x9,x0,p0);v=aI.get(ky)
 if v is not None: return v
 if x9&x0:aI[ky]=0; return 0
 nd=(-Q)&M;a9,a0,l0=[[(u>>b)&1 for b in range(32)] for u in (x9,x0,p0)];ae=0
 for s in range(8):
  b8=(nd-(sg(s,(6,20,25))&M))&M;dp=[0]*16;dp[0]=1
  for b in range(31):
   tb,m,nq=(b8>>b)&1,bP[b],[0]*16
   if not a0[b]:
    sh=0 if a9[b] else 1
    for c in (0,1):
     sm=tb+c
     if sm&1: continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=dp[bi|p]<<sh
      if v:nq[bo|p]+=v;nq[bo|(p^m)]+=v
   else:
    a,r2=l0[b],l0[b]^1
    for c in (0,1):
     bi=c<<3
     for e2 in (0,1):
      sm=(0 if e2 else a)+tb+c
      if sm&1!=(0 if e2 else r2): continue
      bo,px=(sm>>1)<<3,m if e2 else 0
      for p in range(8):
       v=dp[bi|p]
       if v:nq[bo|(p^px)]+=v
   dp=nq
  tb,m=(b8>>31)&1,bP[31];eo=(1,) if a9[31] else ((0,) if a0[31] else (0,1));fo=(l0[31],) if a0[31] else (0,1);wt=1+a0[31]
  for c in (0,1):
   bi=c<<3
   for e1 in eo:
    for e0 in fo:
     for e2 in (0,1):
      if ((e1 if e2 else e0)+tb+c)&1==(e1 if e2^1 else e0^a0[31]):ae+=dp[bi|(s^(m if e2 else 0))]*wt
 aI[ky]=ae; return ae
def t0():
 af=hashlib.sha256(struct.pack('<18I',*aH)).hexdigest()
 dj=int(len(aH)==18 and af==B and len(ab)==72 and len(set(F))==144 and all(d in set(F) for d in ab))
 iv=0
 for d in F:
  al,el,er,G,k18=l(d)
  sl,sr=ai(d);l8,r8=aa(sl,18,0),aa(sr,18,0)
  bl,bn=(aX+d)&M,(aX+d+0x80000000)&M
  iv+=(al>>31&1 and (er-el)&M==aM and el^er==aN and (S1(er)-S1(el))&M==aB and (I(er,an,a8)-I(el,O,am))&M==aL and (C(al,Z,aJ)-C(al,N,ak))&M==((C(ad,Z,aJ)-C(ad,N,ak))&M) and l8[4]==G and l8[0]==(G+k18)&M and r8[4]==l8[4] and (r8[0]-l8[0])&M==0x80000000 and (s1(bn)-s1(bl))&M==aC and (s0(bn)-s0(bl))&M==aD)
 iv=int(iv==144)
 sb=0
 for ds,bF,mh,eh in cq:
  cv,mL=struct.unpack('>8I',bytes.fromhex(bF)),struct.unpack('>16I',bytes.fromhex(mh+a5));mR=[(mL[i]+DW[i])&M for i in range(16)]
  AL,EL,wL,hL=bJ(cv,mL);AR,ER,wR,hR=bJ(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
  sb+=mL!=mR and hL==hR==eh and (s0(mR[11])-s0(mL[11]))&M==ds and EL[8]==0x8a4d80cb and AL[17]==AR[17]==ad and EL[17]==P and ER[17]==ao and wL[16]==bV and wL[17]==aX and H(wL[18],0) and not any(dw[18:24]) and dw[24]==0x06020000 and dw[25]==0 and dw[26]==0x80000000 and not any(dw[27:])
 ss=0
 for d,ds,bF,mh,eh in bO:
  cv,mL=struct.unpack('>8I',bytes.fromhex(bF)),struct.unpack('>16I',bytes.fromhex(mh+a5));mR=[(mL[i]+DW[i])&M for i in range(16)]
  AL,EL,wL,hL=bJ(cv,mL);AR,ER,wR,hR=bJ(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
  ss+=d!=0 and d in F and mL!=mR and hL==hR==eh and (s0(mR[11])-s0(mL[11]))&M==ds and EL[8]==0x8a4d80cb and AL[17]==AR[17]==(ad+d)&M and EL[17]==(P+d)&M and ER[17]==(ao+d)&M and wL[16]==bV and wL[17]==(aX+d)&M and (AR[18]-AL[18])&M==0x80000000 and ER[18]==EL[18] and H(wL[18],d) and not any(dw[18:24]) and dw[24]==0x06020000 and dw[25]==0 and dw[26]==0x80000000 and not any(dw[27:])
 bG,cF,a2=bK(Q),bK(ba),bK(0x06020000)
 U=int(len(a2)==110 and len(bq)==32 and len({ds for ds,_ in bq})==32 and all(bN%16384==0 and bM(a2,-ds&M)==bN and bM(a2,-ds&M,0)==bM(a2,-ds&M,1)==bN//2 for ds,bN in bq))
 V=int(bM(bK(0x80000000),0x00203000)==1<<29)
 W=1;aP=[];bD=674981706752757859719190650290176
 for d in F:
  al,el,er,_,k18=l(d);ma,sa,ta=ce(el,er,al,k18,0,0)
  if ma!=524288:W=0
  n9=[(c,v) for c in bG if (v:=cn(el,er,sa,ta,c))]
  bH=0
  for c9,_ in n9:
   for c0 in cF:
    cl=cO(c9[2],c0[2],c0[1]&c0[2])
    if cl:
     wt=cp(el,er,sa,ta,c9,c0)
     if wt:bH+=wt*cl
  aP.append((d,bH,Fr(bH,1<<165)*Fr(9830400,1<<32)*Fr(1,8)))
 bk,aw,ax,_,aR=l(0xf7e00c8c)
 _,b9,cc=ce(aw,ax,bk,aR,0,0);aZ=sum(cn(aw,ax,b9,cc,c) for c in bG)
 _,cf,cg=ce(aw,ax,bk,aR,ap,aq);bE=sum(cn(aw,ax,cf,cg,c) for c in bG)
 au=int(0<bE<aZ)
 with localcontext() as cx:
  cx.prec=60
  ub=Fr(Decimal(2)**(-Decimal(aG)))
  hb=Fr(Decimal(2)**(-Decimal(aA)))
  ag=min(p for _,_,p in aP);X=max(p for _,_,p in aP)
  Y=int(ag>=ub and X<=hb)
  ay=-float((Decimal(ag.denominator)/Decimal(ag.numerator)).ln()/Decimal(2).ln())
  az=-float((Decimal(X.denominator)/Decimal(X.numerator)).ln()/Decimal(2).ln())
  cG=Decimal(2).ln()
  cH=40000*39999//2
  bI=X
  ah=Fr(cH)*(bI*bI+Fr(1,1<<32)*bI)+Fr(4831789056,1<<256)
  aS=int(ah<Fr(1,1<<70))
  aT=float((Decimal(ah.denominator)/Decimal(ah.numerator)).ln()/cG)
 a1=sum(float(Fr(n,bD)) for _,n,_ in aP)/144.0
 aQ=int(W and Y and aS and all(p>0 for _,_,p in aP) and au)
 a0=int(dj and iv and sb==4 and ss==4 and U and V and aQ and af==B)
 assert a0,(dj,iv,sb,ss,U,V,W,Y,aS,round(ay,12),round(az,12),round(aT,6),au,af==B)
 return { "all_trial0_ok":a0, "octets_cnt":18, "pairs_cnt":72, "targets_cnt":144, "s17star_invar_ok":iv, "disjoint_144_ok":dj, "sfs_total_ok":sb+ss, "m1a_all144_524288":W, "r26_32cls_b31_ok":U, "r28_1of8_ok":V, "tau_67_736238212045_ok":Y, "min_p5a_log2":round(ay,12), "max_p5a_log2":round(az,12), "mean_p5a_ratio":round(a1,12), "ov_neg_log2":round(aT,6), "p5a_all144_exact_ok":aQ,"complete":a0,}
def tn(tr,sd):
 b4=hashlib.shake_256(bytes.fromhex(sd)).digest(512);dn=np=fn=b5=b6=0;rc=[0]*4
 ct=((0xbffe833f,0x3ffe833f),(0xc0017cbf,0x40017cbf),(0xbffe7b3f,0x3ffe7b3f),(0xc0027cbf,0x40027cbf))
 for ch,(rv,a3) in enumerate(zip(struct.unpack('>64I',b4[:256]),struct.unpack('>64I',b4[256:]))):
  d=F[(tr*64+ch)%144];sl,sr=ai(d);_,_,_,G,_=l(d)
  w18=rv if ch&1 else ((rv&~0x07086a01|0x04082000)-G)&M
  l8,r8=aa(sl,18,w18),aa(sr,18,w18);l9,r9=aa(l8,19,0),aa(r8,19,0);e=l8[4]
  aU=H(w18,d);cI=(r9[4]-l9[4])&M==Q and r9[0]==l9[0]
  if cI:
   dn+=1;np+=aU;fn+=int(not aU)
   l0,r0=aa(l9,20,0),aa(r9,20,0)
   if (r0[4]-l0[4])&M==ba and r0[0]==l0[0]:b5+=int(e&ap!=aq)
  else:fn+=int(bool(aU))
  dw=(s1((a3+0x06020000)&M)-s1(a3))&M
  for c in range(4):rc[c]+=dw in ct[c]
  b6+=(s1((a3+0x80000000)&M)-s1(a3))&M==0x00203000
 assert not fn
 return {"probes_cnt":64, "r18_pass_denom":dn, "s18_exact_pass_cnt":np, "s18_fn_cnt":fn, "s18_old_emask_fn":b5, "r26_t1":rc[0], "r26_c1":rc[1], "r26_c2":rc[2], "r26_c0":rc[3], "r28_hit_cnt":b6,"complete":int(not fn)}
if __name__== '__main__':
 cu=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1, "trials":[{"trial":int(t["trial"]), "message_a_hex": None, "message_b_hex": None, "observations":t0() if int(t["trial"])==0 else tn(int(t["trial"]),t["seed"])} for t in cu["trials"]]},separators=(",", ":"),sort_keys=True))
