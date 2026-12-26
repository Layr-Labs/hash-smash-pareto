import hashlib,json,struct,sys
M=4294967295;F=65535;D=2147483648;D11,D10,D9,D4=(4292882432,201570712,1073841215,2198061440);K10,XC=(607225278,2654435769);EID=b'r40-h4-f10-live';NT=1792;DM=65536;C0=(71777214294589695,1085102592571150095,3689348814741910323,6148914691236517205)
C1=(18374966859414961920,17361641481138401520,14757395258967641292,12297829382473034410);rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3;ch=lambda e,f,g:e&f^(M^e)&g;mj=lambda a,b,c:a&(b|c)|b&c;d0=lambda w,d:s0(w+d&M)-s0(w)&M
f10=lambda w:d0(w,D10)+D9-D&M==0;f10x=lambda w:d0(w^XC,D10)+D9-D&M==0
def lm(d,X):
 f=[];c=0
 for b in range(32):
  a=d>>b&1;g=X>>b&1
  if a^c!=g:
   return None
  if b==31:
   break
  e=X>>b+1&1^d>>b+1&1
  if a==c:
   if e!=a:
    return None
  else:
   f.append((b,e))
  c=e
 return f
def bld():
 B=[0]*32
 for b in range(32):
  y=s0(1<<b)
  for r in range(32):
   if y>>r&1:
    B[r]|=1<<b
 T=-D10&M;xs=[]
 def dfs(b,c,x):
  if b==32:
   xs.append(x);return
  N=D11>>b&1;O=x|(N^c)<<b
  if N==c:
   dfs(b+1,N,O)
  else:
   dfs(b+1,0,O);dfs(b+1,1,O)
 dfs(0,0,0);A=[];l=0
 for X in xs:
  E=lm(D11,X)
  if E is None:
   continue
  G=lm(T,s0(X))
  if G is None:
   continue
  a={};I=True
  for m,v in [(1<<b,v) for b,v in E]+[(B[r],v) for r,v in G]:
   while m:
    p=31
    while not m>>p&1:
     p-=1
    if p in a:
     f,d=a[p];m^=f;v^=d
    else:
     a[p]=(m,v);break
   else:
    if v:
     I=False;break
  if not I:
   continue
  J=sorted(a)
  for i,p in enumerate(J):
   f,d=a[p]
   for q in J[i+1:]:
    K,L=a[q]
    if K>>p&1:
     a[q]=(K^f,L^d)
  e=sum((1<<p for p,(_,v) in a.items() if v));t=[1<<w|sum((1<<p for p,(f,_) in a.items() if f>>w&1)) for w in range(32) if w not in a];n=len(t);o=min(n,10);H=n-o;j=[0]*(1<<o);h=[0]*(1<<H)
  for k in range(o):
   u=t[k];g=1<<k
   for i in range(g):
    j[i|g]=j[i]^u
  for k in range(H):
   u=t[o+k];g=1<<k
   for i in range(g):
    h[i|g]=h[i]^u
  A.append((1<<n,e,j,h));l+=1<<n
 A.sort(key=lambda z:-z[0]);C=[];s=0
 for c,e,j,h in A:
  s+=c;C.append((s,s-c,e,j,h))
 return (l,C)
def sf11(f,i):
 for b,c,a,e,d in f:
  if i<b:
   o=i-c;return a^e[o&1023]^d[o>>10]
 return 0
def mks(K):
 R=((1<<33*K)-1)//((1<<33)-1);a=lambda c:R*(c&M);b={n:(a((1<<32-n)-1),a((1<<n)-1),32-n) for n in (2,6,7,11,13,18,22,25)}
 return (K,R,a(M),R<<32,a(F),a(4294901760),b,tuple((a(x&M) for x in C0)),tuple((a(x&M) for x in C1)),tuple((a(x) for x in (255,65280,3855,61680,13107,52428,21845,43690))),a(D11),a(D10),a(D9),a(D4),a(K10),a(536870911))
def pk(c):
 a=[]
 for i in range(0,len(c),8):
  v=0
  for x in reversed(c[i:i+8]):
   v=v<<33|x
  a.append(v)
 b=264
 while len(a)>1:
  a=[a[i]|a[i+1]<<b if i+1<len(a) else a[i] for i in range(0,len(a),2)];b<<=1
 return a[0]
def evc(S,ws,V):
 K,R,MK,G,L16,H16,RM,M0,M1,LM,L,j,ba,b9,U,sS3=S;az,b8,ay,b5,b3,b7,b4,b6=LM
 def rot(x,n):
  a,b,s=RM[n];return x>>n&a|(x&b)<<s
 r=lambda x:rot(x,2)^rot(x,13)^rot(x,22);t=lambda x:rot(x,6)^rot(x,11)^rot(x,25);a7=lambda x:rot(x,7)^rot(x,18)^x>>3&sS3;J=lambda a,b:a+b&MK;d=lambda a,b:(a|G)-b&MK;T=lambda a,b,c:a&(b|c)|b&c;Q=lambda e,f,g:e&f^(MK^e)&g
 W,X,w,y,h,N,P,o,p,a3,an,ao,a4,a5,a1=ws;m=J(h,b9);fe=J(d(a7(J(V,L)),a7(V)),j);ai=J(J(a1,d(a5,a4)),L);H=d(a1,V);I=d(ai,J(V,L));k=d(H,a4);l=d(I,a5);bf=int(fe!=0 or k!=l);b0=d(d(T(y,m,l),T(w,h,k)),d(Q(P,p,I),Q(N,o,H)))
 aj=d(J(J(J(a3,d(t(P),t(N))),j),d(d(X,W),d(r(y),r(w)))),b0);ak=d(W,J(r(w),T(w,h,k)));am=d(X,J(r(y),T(y,m,l)));Z=d(d(d(a3,t(N)),Q(N,o,H)),U);a0=d(d(d(aj,t(P)),Q(P,p,I)),U);a6=d(d(d(y,w),d(r(m),r(h))),d(d(d(ao,an),d(t(p),t(o))),ba))
 c1=d(d(a0,am),j);c2=d(Z,ak);d1=d(a0,j);d2=Z;bf+=int(c1!=c2);ap=m&l;aq=m^l;ar=h&k;at=h^k;au=p&I;av=MK^p;aw=o&H;ax=MK^o
 def stu(E,O,A,B,C,D_,bm,ms,u):
  p1=A^B;g1=A&B;p2=C^D_;g2=C&D_;bi=p1^p2;bc=p1&p2;k1=g1^g2^bc;k2=g1&g2|bc&(g1^g2);po=(bi^bm)&L16;gs=(L16^bi)&bm;t1=(k1^gs)&L16;t2=(k2^(L16^k1)&gs)&L16;p3=po|po<<16;bj=t1|t1<<16;bk=t2|t2<<16;iO=O&p3;ac=E&(MK^p3)|iO;u1=bj^iO;u2=bk^bj&iO;ad=ac&(MK^u2);bb=ac&u2
  bd=ad&(MK^u1);be=ad&u1;bg=bb&(MK^u1);bh=bb&u1;lo=bd&L16|bh>>16&L16|((be&L16)<<16|bd&H16);hi=bg&L16|be>>16&L16|((bh&L16)<<16|bg&H16)
  if u==0:
   for mk,sh,m0 in zip(ms,(8,4,2,1),M0):
    z=MK^mk;lo=lo&mk|(lo|lo>>sh&m0)&m0&z;hi=hi&mk|(hi|hi>>sh&m0)&m0&z
  else:
   for mk,sh,m0,m1 in zip(ms,(8,4,2,1),M0,M1):
    z=MK^mk;lo=lo&z|(lo|(lo&m0)<<sh)&m1&mk;hi=hi&z|(hi|(hi&m0)<<sh)&m1&mk
  return (lo,hi)
 q=lambda x,b:((x>>b&R)<<16)-(x>>b&R);E=R<<16;O=0
 for b in range(32):
  b1,b2,q1,q2,bm=(q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(a6,b));ms=(b1|b1<<16,b2|b2<<16,q1|q1<<16,q2|q2<<16);ae,ag,a9,ab,af,ah,a8,aa=(q(ap,b),q(aq,b),q(aw,b),q(ax,b),q(ar,b),q(at,b),q(au,b),q(av,b));A0=ae|(L16^ae)&ag&(b1&az|(L16^b1)&b8)
  B0=a9|(L16^a9)&ab&(q2&b4|(L16^q2)&b6);Y=L16^(af|(L16^af)&ah&(b2&ay|(L16^b2)&b5));a2=L16^(a8|(L16^a8)&aa&(q1&b3|(L16^q1)&b7));l0,h0=stu(E,O,A0,B0,Y,a2,bm,ms,0);l1,h1=stu(E,O,A0^ag,B0^ab,Y^ah,a2^aa,bm,ms,1);lo=l0|l1;hi=h0|h1;E=lo&L16|(hi&L16)<<16
  O=lo>>16&L16|hi&H16
 al=E|O
 if not al:
  return ([],bf)
 hs=[]
 def fl(li,ad,v):
  if ad-li==1:
   hs.append(li);return
  md=li+ad>>1;sh=(md-li)*33;lv=v&(1<<sh)-1;hv=v>>sh
  if lv:
   fl(li,md,lv)
  if hv:
   fl(md,ad,hv)
 fl(0,K,al);return ([(i,(m>>i*33&M,l>>i*33&M,h>>i*33&M,k>>i*33&M,p>>i*33&M,I>>i*33&M,o>>i*33&M,H>>i*33&M,c1>>i*33&M,c2>>i*33&M,d1>>i*33&M,d2>>i*33&M,a6>>i*33&M)) for i in hs],bf)
def slv(eq):
 c,d,e,f,g,q,i,r,k,l,m,n,x=eq;m1,x1,m2,x2,P,Q,R,S=(c&d,c^d,e&f,e^f,g&q,M^g,i&r,M^i);C={2:1};tr=[None]*32
 for b in range(32):
  K,L,N,O,br=(v>>b&1 for v in (k,l,m,n,x));G,I,H,J,X,Z,Y,a0=(v>>b&1 for v in (m1,x1,m2,x2,P,Q,R,S));E={};tb={}
  for s,wy in C.items():
   T,U,V,W,cq=(s>>5&1,s>>4&1,s>>3&1,s>>2&1,s&3);t=[]
   for u in (0,1):
    y,z,A,B=(K+u+T,L+u+U,N+u+V,O+u+W);sm=6+cq+(G^I&(y&1))+(Y^a0&(B&1))-(H^J&(z&1))-(X^Z&(A&1))-br
    if not sm&1:
     a=y>>1<<5|z>>1<<4|A>>1<<3|B>>1<<2|(sm>>1)-2&3;E[a]=E.get(a,0)+wy;t.append((u,a))
   if t:
    tb[s]=t
  if not E:
   return (0,0,0,0,1)
  C=E;tr[b]=tb
 p=sum(C.values())
 if p>DM:
  return (p,0,0,1,0)
 vd=set(C);vt=[None]*32
 for b in range(31,-1,-1):
  nv=set();vb={}
  for s,t in tr[b].items():
   ve=[(u,a) for u,a in t if a in vd]
   if ve:
    vb[s]=ve;nv.add(s)
  vt[b]=vb;vd=nv
 if 2 not in vd:
  return (p,0,0,0,1)
 h=hx=nc=o=0;j=[(0,2,0)]
 while j:
  b,s,ac=j.pop()
  if b==32:
   w=-ac&M;nc+=1
   if mj(c,d,k-w&M)-mj(e,f,l-w&M)-(ch(g,q,m-w&M)-ch(i,r,n-w&M))&M!=x:
    o+=1
   if f10(w):
    h+=1
   if f10x(w):
    hx+=1
   continue
  for u,a in vt[b][s]:
   j.append((b+1,a,ac>>1|u<<31))
 return (p,h,hx,0,o+int(nc!=p))
def run_tr(S,o,E,H,C):
 pfx=bytes.fromhex(H)+EID+struct.pack('>Q',C);jb=0;buf=bytearray();pos=0
 def nd(J):
  nonlocal jb,buf,pos
  if len(buf)-pos<J:
   if pos:
    buf=buf[pos:];pos=0
   I=(J-len(buf)+31)//32;buf.extend(b''.join((hashlib.sha256(pfx+struct.pack('>Q',jb+k)).digest() for k in range(I))));jb+=I
 r=(1<<64)-(1<<64)%o;K=S[0];nd(K*68);u=[[] for _ in range(15)];p=[]
 for _ in range(K):
  s=struct.unpack_from('<15I',buf,pos);pos+=60
  for t in range(15):
   u[t].append(s[t])
  while True:
   nd(8);l=struct.unpack_from('<Q',buf,pos)[0];pos+=8
   if l<r:
    break
  p.append(sf11(E,l%o))
 i,q=evc(S,[pk(c) for c in u],pk(p));v=w=f=m=d=g=n=e=x=j=0
 for _,A in i:
  G,h,B,z,y=slv(A);q+=y;j+=z;x+=B
  if h:
   v+=h;w+=1;a=h if h<32 else 32;b=h if h<64 else 64;f+=a;m+=a*a;d+=int(h>32);g+=b;n+=b*b;e+=int(h>64)
 return {'n_tid':K,'n_f11':K if q==0 else 0,'n_f10_root':v,'n_f10_tid':w,'n_f10_c32':f,'sum_f10_c32_sq':m,'n_clip32':d,'n_f10_c64':g,'sum_f10_c64_sq':n,'n_clip64':e,'n_eq10_ex':len(i),'n_f10_xor':x,'n_cap':j,'n_bridge_fail':q,'mask_bits':32,'complete':1}
def main():
 d=json.loads(sys.stdin.read());e,f=bld()
 if e!=2500480:
  raise SystemExit(e)
 S=mks(NT);a=[]
 for c in d.get('trials',[]):
  b=int(c.get('trial',c.get('trial_index',0)));a.append({'trial':b,'message_a_hex':None,'message_b_hex':None,'observations':run_tr(S,e,f,c['seed'],b)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':a},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
