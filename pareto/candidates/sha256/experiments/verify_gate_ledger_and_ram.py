"""Double-Claw v5.1 collision-gates-v3 ledger, RAM, advice-origin, P0a, alg-S3 & P0b verifier."""
import base64,hashlib,json,struct,sys,zlib
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_UP as RU,getcontext
getcontext().prec=80
M=0xFFFFFFFF;R=range;C=0x9e3779b9;_H=hashlib.sha256
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
U=struct.unpack(">108I",zlib.decompress(base64.b85decode('c-rHr;(NeyfPvxK&Kg$xKMV@|KmRNI`Om<>(Iu#$>Dj{Vz`~#)z{aS+%E-X*qk{jzg8Lh#c5pB<*w`^J+&rA|qoFp1QDTRH!a~J=uRMU_E{7Nxv}|T`G&Id&j90UN#_&P$t@UpPNru1m65LGnH&`9SpPUF^XcaBDDo5(tf(Q4X_s?4yf9~0V=5G&~85t5R)fp^2Hr_VT3VIi8b8i1s9=C@+($DJ79g&pay2x%`_xM&F6N6FI)ip_Oo7=W>E4_@^_)j&qS^j;(Do5jjr^?$at;0CZKRDswp3f=v=3B-Kxw%cN@{$fam$g@TOxPB~z`y|XiPt;^2B4=I%c2+<G!`;2Fii*ZnR2Tk{B1l820}okTucmLhRHt$h6!d2oWEx>2(bYbvY%%V(kKKP@B>1#?Pg%|ehO5#mw{2^Ap>KB0|P^ECId^c6$3-oQU;dmdl(puPBO5)`oh4#dXj<DN`rxg)fZ^KHUmp4&^@fd3@mM?3=GoR3=D2t85pYnFfj0QGcbGz0MbDBNEHL^TFAh(x*GtKbcde')))
TR,CV,MX,S2=list(U[:36]),U[36:44],U[44:60],U[60:]
E8L,E9L,L2E,L2A=0x899478a0,0xb227eff1,[0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919],[0x24b92002,0xca0accd2]
D1=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==0x087ff000
f9=lambda w,t:((s0((w+0xf7801000)&M)-s0(w))&M)==(t&0xffff0000)
f10=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==0x087ff000
f11=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=list(m)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def smk(x,m):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(m>>k)&1 else v+(1<<b))&M;k+=1
 return v
def p0r2(t,e8,e9):
 x9,ep,dc=t[17],(e9+t[11])&M,(t[12]-D1[10]-t[29])&M;rv=br=0
 for b in R(32):
  if(x9>>b)&1:
   c0,c1,e8b,tb=(e9>>b)&1,(ep>>b)&1,(e8>>b)&1,(dc>>b)&1
   for q in(0,1):
    df=(e8b if c1 else q)-(e8b if c0 else q)-br
    if(df&1)==tb:rv|=q<<b;br=df<0;break
  else:br=br>0
 return x9,rv
def p0b(co,w9,r6,w8):
 m=[0,0,r6[5],*r6[:5],w8,*w9,*co[8:12]]
 m[1]=(co[13]-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(co[12]-s1(m[14])-m[9]-s0(m[1]))&M
 e=[0]*12+list(co[4:8]);a=[0]*8+list(co[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 return[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]],m,[(m[i]+D1[i])&M for i in R(16)]
def v19(co,cv,mx,my):
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in R(16,24):wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M
 if wx[16]!=co[12]or wx[17]!=co[13]or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv)
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r])
  if(4<=r<=7 and sx[0]!=co[r-4])or(8<=r<=11 and sx[4]!=co[r-4])or(r==17 and sx[0]!=sy[0])or(r==18 and(sx[4]!=sy[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return f8(mx[8])and f9(mx[9],TR[35])and f10(mx[10])and f11(mx[11])>0
def beqs(dx,xx,fn,dl):
 eq=[];c=xx^dx;xy=fn(xx);cy=xy^dl;rw=[0]*32
 for b in R(31):
  if((dx>>b)&1)!=((c>>b)&1):eq.append((1<<b,(c>>(b+1))&1))
 for j in R(32):
  v=fn(1<<j)
  for b in R(32):
   if(v>>b)&1:rw[b]|=1<<j
 for b in R(31):
  if((dl>>b)&1)!=((cy>>b)&1):eq.append((rw[b],(cy>>(b+1))&1))
 return eq
def rref(eq):
 pv={}
 for m,r in eq:
  while m:
   h=m.bit_length()-1
   if h in pv:pm,pr=pv[h];m^=pm;r^=pr
   else:pv[h]=(m,r);break
  else:
   if r:return None
 return pv
def epv(pv):
 pv=dict(pv)
 for h in sorted(pv):
  pm,pr=pv[h]
  for k in list(pv):
   if k!=h and((pv[k][0]>>h)&1):pv[k]=(pv[k][0]^pm,pv[k][1]^pr)
 o=[sum(1<<h for h,(_,pr)in pv.items()if pr)]
 for f in R(32):
  if f in pv:continue
  v=(1<<f)|sum(1<<h for h,(pm,_)in pv.items()if(pm>>f)&1);o+=[x^v for x in o]
 return o
def p0a_find(t,e8l,e9l,l2e,l2a):
 ops=64;dA=[0]*19;xA=[0]*19;dE=[0]*19;xE=[0]*19;dS0=[0]*19;dS1=[0]*19;dC=[0]*19;dM=[0]*19
 dA[8:19]=0x40000000,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,0xc0000000
 xA[8],xA[9],xA[12],xA[13],xA[14],xA[15],xA[16]=0x40000000,t[6],t[1],t[7],t[8],t[9],t[10]
 dE[8:19]=0x40000000,t[11],t[12],t[13],t[14],t[15],0,0xf0000000,0x100,t[16],0
 xE[8:18]=0x40000000,t[17],t[18],t[19],t[20],t[21],0,0x10000000,0x100,t[22]
 dS0[8:18]=(dA[9]-dE[9])&M,t[23],0,0,t[24],t[25],t[26],t[27],t[28],0
 dS1[8:18]=(dE[9]-D1[9])&M,t[29],t[30],t[31],t[32],t[33],0,smk(S1(0x10000000),(t[35]>>4)&7),smk(S1(0x100),t[35]&7),t[34]
 for r in R(9,19):
  dw=D1[r]if r<16 else(0xf7801000 if r==16 else(0xc0000000 if r==17 else 0))
  dt=(dE[r]-dA[r-4])&M;dM[r]=(dA[r]-dt-dS0[r-1])&M
  if r>=11:dC[r]=(dt-dE[r-4]-dS1[r-1]-dw)&M
 ck=lambda x,d,xv,ds,fn:(lambda p:(x^p)==xv and((fn(p)-fn(x))&M)==ds)((x+d)&M)
 A13=[x for x in epv(rref(beqs(dA[13],xA[13],S0,dS0[13])))if ck(x,dA[13],xA[13],dS0[13],S0)]
 E17=[x for x in epv(rref(beqs(dE[17],xE[17],S1,dS1[17])))if ck(x,dE[17],xE[17],dS1[17],S1)]
 eq12=beqs(dA[12],xA[12],S0,dS0[12]);apv=[rref(beqs(dA[r],xA[r],S0,dS0[r]))for r in R(14,17)];epv3=[rref(beqs(dE[r],xE[r],S1,dS1[r]))for r in R(14,17)]
 ef=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10));af=((0,3),(0,15),(1,2),(1,13));ve=[];e13s=[]
 for ei in R(512):
  ops+=64;ev=[e8l,e9l,*l2e]
  for k,(w,b)in enumerate(ef):
   if(ei>>k)&1:ev[2+w]|=1<<b
  if all(ck(ev[r-8],dE[r],xE[r],dS1[r],S1)for r in R(10,14))and all(((ch((ev[r-9]+dE[r-1])&M,(ev[r-10]+dE[r-2])&M,(ev[r-11]+dE[r-3])&M)-ch(ev[r-9],ev[r-10],ev[r-11]))&M)==dC[r]for r in R(11,15)):
   ve.append(tuple(ev[2:]))
   if ev[5]not in e13s:e13s.append(ev[5])
 r2m,r2v=p0r2(t,e8l,e9l)
 def sw(r,A,E):
  nonlocal ops
  a1,a2,a3,e1,e2,e3=A[r-1],A[r-2],A[r-3],E[r-1],E[r-2],E[r-3]
  if((ch((e1+dE[r-1])&M,(e2+dE[r-2])&M,(e3+dE[r-3])&M)-ch(e1,e2,e3))&M)!=dC[r]or((mj((a1+dA[r-1])&M,(a2+dA[r-2])&M,(a3+dA[r-3])&M)-mj(a1,a2,a3))&M)!=dM[r]:return[]
  t10=(E[r-4]+S1(e1)+ch(e1,e2,e3)+K[r])&M;ba=(t10+S0(a1)+mj(a1,a2,a3))&M;be=(A[r-4]+t10)&M
  ap1,ap2,ep1,ep2=(a1+dA[r-1])&M,(a2+dA[r-2])&M,(e1+dE[r-1])&M,(e2+dE[r-2])&M
  am,em=apv[r-14],epv3[r-14];stk=[(0,0,0,0,0,0)];sol=[];xr,yr,dc1,dm1=xA[r],xE[r],dC[r+1],dM[r+1]
  while stk:
   ops+=64;wl,b,ca,ce,cc,cm=stk.pop()
   if b==32:
    ar,er=(ba+wl)&M,(be+wl)&M
    if ck(ar,dA[r],xr,dS0[r],S0)and ck(er,dE[r],yr,dS1[r],S1)and(r!=16 or((s1((wl+0xf7801000)&M)-s1(wl))&M)==((-0x0601dcd4)&M)):sol.append((wl,ar,er))
    continue
   for wb in(1,0):
    sa=((ba>>b)&1)+wb+ca;se=((be>>b)&1)+wb+ce;nw=wl|(wb<<b)
    if(b in am and(((ba+nw)&am[b][0]).bit_count()&1)!=am[b][1])or(b in em and(((be+nw)&em[b][0]).bit_count()&1)!=em[b][1]):continue
    eb,ab=se&1,sa&1;ep,ap=eb^((yr>>b)&1),ab^((xr>>b)&1)
    dc=(((ep1 if ep else ep2)>>b)&1)-(((e1 if eb else e2)>>b)&1)-cc
    if(dc&1)!=((dc1>>b)&1):continue
    dm=((((ap1|ap2)if ap else(ap1&ap2))>>b)&1)-((((a1|a2)if ab else(a1&a2))>>b)&1)-cm
    if(dm&1)!=((dm1>>b)&1):continue
    stk.append((nw,b+1,sa>>1,se>>1,int(dc<0),int(dm<0)))
  return sol
 def sc19(a4,a5,a6,a7,e10,e11):
  nonlocal ops
  e7b=(a7-S0(a6)-mj(a6,a5,a4))&M;c6b=(a6-S0(a5))&M;s1e9=S1(e9l);cw=(e11-a7-S1(e10)-ch(e10,e9l,e8l)-K[11])&M;cnt={};tot=0;fm=0xe044c2ab;sub=0
  while True:
   ops+=32;w11=0x16a83440|sub;e7=(cw-w11)&M
   if(e7&r2m)==r2v and f11(w11)>0:
    a3=(e7-e7b)&M;c6=(c6b-mj(a5,a4,a3))&M;h=((e10-a6-c6-s1e9-ch(e9l,e8l,e7)-K[10])>>11)&0x7ffff;cnt[h]=cnt.get(h,0)+1;tot+=1
   sub=(sub-fm)&fm
   if sub==0:break
  return sum(1 for h,c in cnt.items()if((h>>3)&1)and c==1024 and cnt.get(h^8)==1024),tot
 SL=[S0(i)for i in R(65536)];SH=[S0(i<<16)for i in R(65536)]
 da9,xa9,ds9=dA[9],xA[9],dS0[9];c9=da9^xa9;a9m=a9v=0
 for b in R(31):
  if((da9>>b)&1)!=((c9>>b)&1):a9m|=1<<b;a9v|=((c9>>(b+1))&1)<<b
 best=None;ac={}
 for ai in R(16):
  av=list(l2a)
  for k,(w,b)in enumerate(af):
   if(ai>>k)&1:av[w]|=1<<b
  a10,a11=av
  if((mj(xA[12],a11,a10)-mj(0,a11,a10))&M)!=dM[13]:continue
  an,ao=a11&a10,a11|a10
  for a13 in A13:
   a13p=(a13+dA[13])&M;ky=(a11&(xA[12]|(a13^a13p)),a13)
   if ky not in ac:
    eq=list(eq12);br=0;ok=1
    for b in R(32):
     b3,bp,b1,dm=(a13>>b)&1,(a13p>>b)&1,(a11>>b)&1,(dM[14]>>b)&1
     if(xA[12]>>b)&1:
      d=((bp|b1)-(b3&b1))-br
      if(d&1)!=dm:ok=0;break
      br=int(d<0)
     elif b3!=bp:
      de=-br;dn=bp-b3-br
      if(de&1)==dm:eq.append((1<<b,b1));br=int(de<0)
      else:eq.append((1<<b,b1^1));br=int(dn<0)
     else:
      d=-br
      if(d&1)!=dm:ok=0;break
      br=int(d<0)
    pv=rref(eq)if ok else None;ac[ky]=epv(pv)if pv is not None else()
   a12s=ac[ky];ops+=64*len(a12s)
   for a12 in a12s:
    t9=(a13-(SL[a12&0xffff]^SH[a12>>16])-(an|(a12&ao)))&M
    for e13 in e13s:
     a9=(e13-t9)&M
     if(a9&a9m)!=a9v:continue
     a9p=(a9+da9)&M
     if(a9^a9p)!=xa9 or((S0(a9p)-S0(a9))&M)!=ds9 or((mj(a11,a10,a9p)-mj(a11,a10,a9))&M)!=dM[12]:continue
     for e10,e11,e12,ve3 in ve:
      if ve3!=e13:continue
      a8=(e12-(a12-S0(a11)-mj(a11,a10,a9)))&M
      if not ck(a8,dA[8],xA[8],dS0[8],S0)or((mj(a10,a9p,(a8+dA[8])&M)-mj(a10,a9,a8))&M)!=dM[11]:continue
      a7=(e11-(a11-S0(a10)-mj(a10,a9,a8)))&M
      if((mj(a9p,(a8+dA[8])&M,a7)-mj(a9,a8,a7))&M)!=dM[10]:continue
      a6=(e10-(a10-S0(a9)-mj(a9,a8,a7)))&M
      if((a7^a6)>>30)&1:continue
      a5=(e9l-(a9-S0(a8)-mj(a8,a7,a6)))&M;a4=(e8l-(a8-S0(a7)-mj(a7,a6,a5)))&M;pr,tf=sc19(a4,a5,a6,a7,e10,e11)
      if pr==0:continue
      w12=(e12-a8-e8l-S1(e11)-ch(e11,e10,e9l)-K[12])&M;w13=(e13-a9-e9l-S1(e12)-ch(e12,e11,e10)-K[13])&M
      A=[0]*18;E=[0]*18;A[8:14]=a8,a9,a10,a11,a12,a13;E[8:14]=e8l,e9l,e10,e11,e12,e13
      for w14,a14,e14 in sw(14,A,E):
       A[14],E[14]=a14,e14
       for w15,a15,e15 in sw(15,A,E):
        A[15],E[15]=a15,e15
        for w16,a16,e16 in sw(16,A,E):
         A[16],E[16]=a16,e16;t17=(E[13]+S1(e16)+ch(e16,e15,e14)+K[17])&M;ba7=(t17+S0(a16)+mj(a16,a15,a14))&M;be7=(A[13]+t17)&M
         for e17 in E17:
          ops+=64;w17=(e17-be7)&M
          if((s1((w17+0xc0000000)&M)-s1(w17))&M)!=((-0xffefe800)&M):continue
          a17=(ba7+w17)&M
          if((ch((e17+dE[17])&M,(e16+dE[16])&M,(e15+dE[15])&M)-ch(e17,e16,e15))&M)!=dC[18]or((mj(a17,(a16+dA[16])&M,(a15+dA[15])&M)-mj(a17,a16,a15))&M)!=dM[18]:continue
          cd=[a4,a5,a6,a7,e8l,e9l,e10,e11,w12,w13,w14,w15,w16,w17];kc=(-pr,-tf,cd)
          if best is None or kc<best[0]:best=(kc,cd)
 co=best[1];w9=next((x*C)&M for x in R(65536)if f9((x*C)&M,t[35]))
 cw=(co[7]-co[3]-S1(co[6])-ch(co[6],co[5],co[4])-K[11])&M;fm=0xe044c2ab;sub=w11=0
 while True:
  tw=0x16a83440|sub;e7=(cw-tw)&M
  if(e7&r2m)==r2v and f11(tw)==1:w11=tw;break
  sub=(sub-fm)&fm
 e7=(cw-w11)&M;w10=next((x*C)&M for x in R(65536)if f10((x*C)&M)and((((co[6]-co[2]-S1(co[5])-ch(co[5],co[4],e7)-K[10]-((x*C)&M))&M)^e7)>>30)&1==0)
 cv0,mx0,my0=p0b(co,[w9,w10,w11],[0]*6,next(x for x in R(65536)if f8(x)))
 return co,[w9,w10,w11],ops,int(v19(co,cv0,mx0,my0))
def alg_s3_ok(co,r2m,r2v):
 a4,a5,a6,a7,e8,e9,e10,e11=co[:8];e7b=(a7-S0(a6)-mj(a6,a5,a4))&M;c6b=(a6-S0(a5))&M;cw=(e11-a7-S1(e10)-ch(e10,e9,e8)-K[11])&M;ca3=(cw-e7b)&M
 fm=0xe044c2ab;sub=0;mp={};hc={}
 while True:
  w11=0x16a83440|sub;e7=(cw-w11)&M
  if(e7&r2m)==r2v and f11(w11)>0:
   a3=(e7-e7b)&M;c6=(c6b-mj(a5,a4,a3))&M;kp=(e10-a6-c6-S1(e9)-ch(e9,e8,e7)-K[10])&M;h=(kp>>11)&0x7ffff
   hc[h]=hc.get(h,0)+1;mp.setdefault(kp,set()).add(a3)
  sub=(sub-fm)&fm
  if sub==0:break
 h0,h1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024)
 tot=0
 for kp,ref in mp.items():
  if((kp>>11)&0x7ffff)not in(h0,h1):continue
  b1,b2,b5,b7,b9,b14=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1
  wb=0x16a83440|b1|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(b14<<14)|((b14^1)<<15)
  t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000;w1s=(0,1)if b1 else(b2^1,)
  gen={(ca3-(wb|(w1<<1)|tv|(i18<<18)|(i22<<22)))&M for w1 in w1s for tv in(t0,t1)for i18 in(0,1)for i22 in(0,1)}
  if gen!=ref:return 0
  tot+=len(ref)
 return int(tot==2048 and h0==0x2f2bf and h1==0x2f2b7)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
ul2=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def main():
 req=json.loads(sys.stdin.read())
 Bw=sum(S2[2*i]*S2[2*i+1]for i in R(24));W15=1<<15
 omc=28303+2*(3*256*(W15-1))+2*(2*(W15-1)+3*256*W15)
 det=(1<<44)+(1<<42)+(1<<40)+(1<<20);ds=(1<<42)+1;Bp=det*(50099+omc)+ds*(1024*50099+256*omc)+288*(1<<78)*1532+640*(1<<78)*154+((1<<79)+2)*67133
 tw=D(2);p2=lambda x:(D(x)*tw.ln()).exp();pt1,pt2=p2("-74.4300"),p2("-75.3550")
 S1v=D("92.2")*pt1+D("114.6")*pt2;GW=int((D("0.500")/(S1v-(tw**-94))).to_integral_value(rounding=RC))
 pf=(-D(1<<78)*pt1).exp();po=D(1)-(-D("0.500")).exp();Bt=Bp+4085+GW*(Bw+3827);tl=ul2(Bt,59073)
 lok=int(Bw==89997042508 and omc==100821131 and D(49152*49151//2)*((D("0.05")*(tw**-60))**2)<(tw**-94)and GW==83406284166598180923 and Bt==7710036031166903157749319796724 and str(tl)=="86.754369188804"and D("6.95e-6")<pf<D("6.96e-6")and((D(1)-pf)*po)>D("0.39")and(po-D("0.001"))>D("0.39"))
 elf=327802+192+651932+416+64+46+32+2264;stk=416+328+10400+896+15688+96;totm=elf+stk+256
 rok=int(elf==982748 and stk==27824 and totm==1010828<=1048576 and 651932<=32768*32)
 av=struct.pack("<44I",*(TR+[E8L,E9L]+L2E+L2A));avok=int(len(av)==176<=512 and _H(av).hexdigest()=="90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f")
 fm=0xe044c2ab;sub=w11p=0;aa=M;ao2=0
 while True:
  w=0x16a83440|sub
  if f11(w)>0:w11p+=1;aa&=w;ao2|=w
  sub=(sub-fm)&fm
  if sub==0:break
 w11k=int(w11p==8192 and aa==0x16a83440 and(ao2^aa)==0xe044c2ab)
 co,w9,p0_ops,p0_v=p0a_find(TR,E8L,E9L,L2E,L2A);r2m,r2v=p0r2(TR,co[4],co[5])
 p0o=int(avok and w11k and p0_v==1 and p0_ops==104339392<(1<<30)and r2m==0x18b81020 and r2v==0x10080000 and _H(struct.pack("<14I",*co)).hexdigest()=="c1f3e87df1b5a35fd0bb08ee91bcb6098d01137b23c2eba8ac099a20d21e2aae")
 s3o=alg_s3_ok(co,r2m,r2v)
 aok=int(_H(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
 iok=int(c39(CV,MX)==c39(CV,[(MX[i]+D1[i])&M for i in R(16)]))
 fb=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);f8o=int(sum(f8(sum(1<<b for k,b in enumerate(fb)if(x>>k)&1))for x in R(16384))*128==9*16384)
 ao=int(lok and rok and aok and iok and f8o and p0o and s3o and w11k);out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v51-f9").digest(796);f9p=0
  for k in R(128):a,b=struct.unpack_from(">HI",raw,6*k);f9p+=f9((pA(a&0x7ff)-pB(b))&M,TR[35])
  r7=struct.unpack_from(">7I",raw,768);w8=r7[0]
  while not f8(w8):w8=(w8+C)&M
  cvp,mxp,myp=p0b(co,w9,r7[1:],w8);p0b0=int(p0o and v19(co,cvp,mxp,myp))
  obs={"ledger_v3_ok":lok,"ram_1mib_ok":rok,"adv_176b_ok":avok,"w11_8192_hint_ok":w11k,"abc_ok":aok,"id351_ok":iok,"f8_exact_ok":f8o,"p0a_find_core_ok":p0o,"p0a_ops":p0_ops,"alg_s3_2048_ok":s3o,"p0b_witfree_ok":p0b0,"f9_pass_128":f9p,"time_log2":float(tl)}if it["trial"]==0 else{"ok":int(ao and p0b0),"f9_128":f9p}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
