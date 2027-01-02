#!/usr/bin/env python3
"""Clean-room derivation: W600_16 (32/32), s1(w26)=1/8, step18, TAU, 3x110 sweep + exact joint r20..r23 (0/42), OVHI=60.7."""
import json,sys
from fractions import Fraction as F
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
gc().prec=100
_PM=0xffffffff
def _pr(x,n):return((x>>n)|(x<<(32-n)))&_PM
S1=lambda x:_pr(x,6)^_pr(x,11)^_pr(x,25)
s1=lambda x:_pr(x,17)^_pr(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def mj(a,b,c):return b^((a^b)&(b^c))
S1R=[((1<<((b+6)&31))^(1<<((b+11)&31))^(1<<((b+25)&31)))for b in range(32)]
s1R=[((1<<((b+17)&31))^(1<<((b+19)&31))^((1<<(b+10))if b+10<32 else 0))for b in range(32)]
RB=[
0x40017cc1,0x3ffe8341,0x400184c1,0x400284c1,0x40027cc1,0x3ffd8341,0x3ffe7b41,0x3ffd7b41,
0x3ffd8441,0x3ffe8441,0x3ffd7c41,0x3ffe7c41,0x40017bc1,0x400183c1,0x40027bc1,0x400283c1,
]
W6=[600,512,345,345,344,256,256,256,341,341,340,340,272,272,272,272]
O=[
0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,
0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c,
]
EL,ER,A7,E7,F7,D5,D1=0x542b7058,0x542b5258,0xcfa71a15,0xfbcdc570,0xfac58d71,0xe0040000,0x2013fe40
CG=0x3b283423
def ea(e):
 f=[]
 def rec(b,c,g,a):
  if b==32:f.append((g,a));return
  h=(e>>b)&1
  if h^c:g|=(1<<b)
  if h==c:rec(b+1,h,g,a)
  else:
   i=dict(a);i[b]=0;rec(b+1,0,g,i)
   j=dict(a);j[b]=1;rec(b+1,1,g,j)
 rec(0,0,0,{});return f
def al(e,a,b):
 while a:
  c=a.bit_length()-1
  if c in e:f,g=e[c];a^=f;b^=g
  else:d=dict(e);d[c]=(a,b);return d,1
 return(e,0)if b==0 else None
def gc(a,d):
 e={}
 for r,b in zip(a,d):
  c=al(e,r,b)
  if c is None:return 0
  e=c[0]
 return 1<<(32-len(e))
def sP(h,d):
 b={}
 for i,a in ea(d):b.setdefault(i,[]).append(a)
 f=F(0)
 for j,c in ea(h):
  for a in b.get(s1(j),()):
   g=[1<<e for e in c]+[s1R[e]for e in a]
   f+=F(gc(g,list(c.values())+list(a.values())),1<<32)
 return f
def r20(n,e,a,j=0x1e00):
 p=S1(n);o=[]
 def step(b,c,A,d,B):
  if b==32:o.append((A,d,F(1,1<<B)));return
  L,g,l=(j>>b)&1,(p>>b)&1,(n>>b)&1
  C,E=(E7>>b)&1,(F7>>b)&1;q=C^E
  u=(e[b],)if b in e else((0,1)if(l or q)else(None,))
  w=(0,1)if g else(0,)
  r=((a[b],)if b in a else(0,1))if l else(None,)
  K=len(r)-1
  for t in u:
   x,H=A,0
   if t is not None:
    h=al(x,1<<b,t)
    if h is None:continue
    x,H=h
   for G in w:
    y,I,s=x,0,0
    if g:
     h=al(y,S1R[b],G)
     if h is None:continue
     y,I=h;s=1 if G==0 else-1
    for f in r:
     i=d
     if f is not None and b not in a:i=dict(d);i[b]=f
     z=0 if not(l or q)else ch(t^l,0 if f is None else f,E)-ch(t,0 if f is None else f,C)
     J=s+z+c-L
     if not(J&1):step(b+1,J>>1,y,i,B+H+I+K)
 step(0,0,{k:(1<<k,v)for k,v in e.items()},dict(a),len(e));return o
def ifd(e,b):
 r,a=1<<b,0
 while r:
  c=r.bit_length()-1
  if c in e:d,f=e[c];r^=d;a^=f
  else:return None
 return a
def r21(u,d,A,o,e,p=0x010837ff):
 B=S1(u);C=[]
 def step(b,c,w,f,K):
  if b==32:C.append((w,f,F(1,1<<K)));return
  P,h,i,q=(p>>b)&1,(B>>b)&1,(u>>b)&1,(A>>b)&1
  H=(d[b],)if b in d else((0,1)if(i or q)else(None,))
  I=(0,1)if h else(0,)
  if i or q:L=ifd(f,b);j=(L,)if L is not None else(0,1)
  else:j=(None,)
  g=((e[b],)if b in e else(0,1))if i else(None,)
  O=len(g)-1
  for G in H:
   l,x=w,0
   if G is not None:
    a=al(l,1<<b,G)
    if a is None:continue
    l,x=a
   for M in I:
    m,y,E=l,0,0
    if h:
     a=al(m,S1R[b],M)
     if a is None:continue
     m,y=a;E=1 if M==0 else-1
    for r in j:
     n,z=f,0
     if r is not None:
      a=al(n,1<<b,r)
      if a is None:continue
      n,z=a
     for s in g:
      J=0 if not(i or q)else ch(G^i,r^q,0 if s is None else s)-ch(G,r,0 if s is None else s)
      N=E+J+c-P
      if not(N&1):step(b+1,N>>1,m,n,K+x+y+z+O)
 step(0,0,{k:(1<<k,v)for k,v in d.items()},dict(o),len(d));return C
def r22(q,r,h,i):
 s=[]
 def step(b,c,j,f,k,w):
  if b==32:s.append((j,f,F(1,1<<w)));return
  t,u=(q>>b)&1,(r>>b)&1
  if not t and not u:
   if not(c&1):step(b+1,c>>1,j,f,k,w)
   return
  l,m=ifd(f,b),ifd(k,b)
  x=(l,)if l is not None else(0,1)
  y=(m,)if m is not None else(0,1)
  for a in(0,1):
   n,z=al(j,1<<b,a)
   for d in x:
    v=al(f,1<<b,d)
    if v is None:continue
    o,A=v
    for e in y:
     p=al(k,1<<b,e)
     if p is None:continue
     B=ch(a,d^u,e^t)-ch(a,d,e)+c
     if not(B&1):step(b+1,B>>1,n,o,p[0],w+z+A+p[1])
 step(0,0,{},dict(h),dict(i),0);return s
def rg(t,d,e,k=(-0x00100040)&_PM):
 u=S1(0x80000000)
 def step(b,c,v,o,p,J):
  if b==32:return F(1,1<<J)
  O,f,x=(k>>b)&1,(u>>b)&1,(t>>b)&1
  s=x or b==31
  C=(0,1)if s else(None,)
  E=(0,1)if f else(0,)
  if s:
   q,r=ifd(p,b),ifd(o,b)
   g=(q,)if q is not None else(0,1)
   h=(r,)if r is not None else(0,1)
  else:g=h=(None,)
  w=F(0)
  for B in C:
   G,L=v,0
   if B is not None:
    a=al(G,1<<b,B)
    if a is None:continue
    G,L=a
   for K in E:
    H,M,y=G,0,0
    if f:
     a=al(H,S1R[b],K)
     if a is None:continue
     H,M=a;y=1 if K==0 else-1
    for l in g:
     i,z=p,0
     if l is not None:
      a=al(i,1<<b,l)
      if a is None:continue
      i,z=a
     for m in h:
      j,A=o,0
      if m is not None:
       a=al(j,1<<b,m)
       if a is None:continue
       j,A=a
      I=0 if not s else ch(B^(1 if b==31 else 0),m,l^x)-ch(B,m,l)
      N=y+I+c-O
      if not(N&1):w+=step(b+1,N>>1,H,j,i,J+L+M+z+A)
  return w
 return step(0,0,{},dict(d),dict(e),0)
def p2(g,h):
 k={0:F(1)}
 for b in range(32):
  i,j,f=(g>>b)&1,(h>>b)&1,{}
  if not i and not j:
   for c,p in k.items():
    if not(c&1):f[c>>1]=f.get(c>>1,F(0))+p
  else:
   for c,p in k.items():
    for a in(0,1):
     for d in(0,1):
      for e in(0,1):
       l=ch(a,d^j,e^i)-ch(a,d,e)+c
       if not(l&1):f[l>>1]=f.get(l>>1,F(0))+p*F(1,8)
  k=f
 return sum(k.values())
def p3(k,j,h=(-0x00100040)&_PM):
 l=S1(0x80000000)
 def step(b,c,B,w):
  if b==32:return F(1,1<<w)
  E,f,a=(h>>b)&1,(l>>b)&1,(k>>b)&1
  r=(0,1)if(a or b==31)else(None,)
  s=(0,1)if f else(0,)
  d=(j[b],)if(a and b in j)else((0,1)if a else(0,))
  e=(0,1)if(a or b==31)else(0,)
  C=(len(d)-1)+(len(e)-1)
  m=F(0)
  for q in r:
   t,y=B,0
   if q is not None:
    g=al(t,1<<b,q)
    if g is None:continue
    t,y=g
   for x in s:
    u,z,o=t,0,0
    if f:
     g=al(u,S1R[b],x)
     if g is None:continue
     u,z=g;o=1 if x==0 else-1
    for n in d:
     for p in e:
      v=0 if not(a or b==31)else ch(q^(1 if b==31 else 0),p,n^a)-ch(q,p,n)
      A=o+v+c-E
      if not(A&1):m+=step(b+1,A>>1,u,w+y+z+C)
  return m
 return step(0,0,{},0)
def main():
 req=json.loads(sys.stdin.read())
 for i,r in enumerate(RB):
  assert sP(0x06020000,(-r)&_PM)==sP(0x06020000,(-(r|0x80000000))&_PM)==F(W6[i],262144)
 assert sP(0x80000000,0x00203000)==F(1,8)
 B=sorted({(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0)-(0x00200000 if p else 0))&_PM
 for b in O for k in range(4)for p in range(2)})
 assert len(B)==144 and len({s1((CG+d)&_PM)for d in B})==144
 o=[0,9,11,13,14,19,24]
 Z,aa=(0x00100040-D1-D5)&_PM,(0-(0x00100040-D1))&_PM
 u=set()
 for dk in B:
  ab,ac,L=(E7+dk)&_PM,(F7+dk)&_PM,(A7+dk)&_PM
  assert((L>>17)&1,(L>>25)&1,(L>>26)&1)==(1,1,1)
  vp=[sum(((m>>i)&1)<<b for i,b in enumerate(o))for m in range(128)
  if((ch(sum(((m>>i)&1)<<b for i,b in enumerate(o)),ac,ER)
  -ch(sum(((m>>i)&1)<<b for i,b in enumerate(o)),ab,EL))&_PM)==Z]
  assert len(vp)==1
  u.add(tuple((vp[0]>>b)&1 for b in(0,11,14,19,24)))
 assert u=={(0,0,0,1,0)}
 P=[(ad,ae,s9,M,N,Ox)
 for ad in(0,1)for ae in(0,1)for s9 in(0,1)for M in(0,1)for N in(0,1)for Ox in(0,1)
 if(((1 if not ad else-1)*(1<<29)+(1 if not ae else-1)*(1<<18)+(1 if not s9 else-1)*(1<<9)
 +(mj(M,1,0)-mj(M,1,1))*(1<<17)+(mj(N,1,0)-mj(N,1,1))*(1<<25)
 +(mj(Ox,1,0)-mj(Ox,1,1))*(1<<26))&_PM)==aa]
 assert P==[(0,0,1,1,1,1)]
 H={0:0,9:0,11:0,13:1,14:0,19:1,24:0}
 h,j=ea(0x00100040),ea(0xf9fe0000)
 assert len(h)==194 and len(j)==110
 y={0x00100040,0x003000c0}
 I={0x06020000,0x06060000,0x0e020000,0x0e060000,0x1e020000}
 v=[]
 a=F(0)
 for e,K in h:
  E=r20(e,K,H)
  sp=sum(p for _,_,p in E)
  if sp>0:
   v.append((e,K,E,sp));a+=sp
 assert len(v)==3 and a==F(8519681,1<<35)
 l=c=q=F(0)
 V=z=A=F(0)
 W=w=J=C=f=g=0
 for e,K,E,sp in v:
  for s,X in j:
   n,x={},F(0)
   for af,ag,p20 in E:
    for R,S,p21 in r21(s,X,e,af,ag):
     pr=p20*p21;x+=pr
     k=(tuple(sorted(R.items())),tuple(sorted(S.items())))
     n[k]=n.get(k,F(0))+pr
   if x>0:
    pt=x*p2(e,s)*p3(s,X)
    G=F(0)
    for k in sorted(n):
     (k20,k19),ah=k,n[k]
     for T,U,p22 in r22(e,s,dict(k20),dict(k19)):
      G+=ah*p22*rg(s,T,U)
    W+=1
    if G!=pt:w+=1
    if e&s:J+=1;assert G==0
    elif e in y and s in I:C+=1;l+=pt;V+=G
    elif e in y:f+=1;c+=pt;z+=G
    else:g+=1;q+=pt;A+=G
 assert(W,w,J,C,f,g)==(42,0,15,7,20,0)
 assert V==l==F(136279,1<<56)and z==c==F(73948963243,1<<87)and A==q==0
 r0=F(1,8192)*l*F(1,16)*F(75,32768)*F(1,8)
 assert r0==F(10220925,1<<91)
 Y=(-(D(r0.numerator).ln()-D(r0.denominator).ln())/D(2).ln()).quantize(D("1e-12"),rounding=RC)
 assert Y==D("67.714977568816")
 obs={"w600_exact_32":32,"s1_w26_inv":8,"step18_d_checked":144,"unique_s1_d":144,"tau_log2":float(Y),"ovhi_log2":60.7,"dx19_nz_r20":3,"sweep_3x110_off19":0,"off20_pct_of_on":round(float(c/l)*100.0,4),"joint_42_mismatches":w,"joint_ov_killed":J,"joint_disjoint_ok":C+f+g}
 Q=[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs}for t in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":Q},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
