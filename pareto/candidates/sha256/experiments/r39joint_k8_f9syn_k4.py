import sys,json,math,random,struct,hashlib
M=0xFFFFFFFF;O1=(1<<256)-1;M3_=M|(M<<128);J0,J3,J8,J1,J4,ML=(1<<20)-1,(1<<23)-1,(1<<28)-1,(1<<31)-1,(1<<41)-1,2047<<20;NJ0,J6=O1^J0,(1<<64)-1
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
CV_PUB=(0xaa79ff87,0x65c5bb49,0xd0a84bfd,0x90ccc398,0xfac64fb6,0x4ff7998a,0xb1af5ec5,0xaa1ed4d5)
M_PUB=(0x8334d670,0x3813877e,0xf19d46d5,0x77556fc4,0x902f98c7,0x0500282c,0xa4235533,0x9100e365,0xe76f5fe2,0x5633326d,0x9d603088,0x06a64487,0xa94ae11e,0xb06304ad,0x43660038,0xd80d950f)
KD=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
TE=(0x95dbb2a8,0x2c210e77,0x1e3b4ffd,0xff00d825);TA=(0x203c1b5a,0x58bd2ecb,0xf5a01075,0xcc8ef209);T124_W=(0x576d201f,0x306524bd,0xc3662028,0xd80db51f)
FC,E11B,K4CB=0x2837f117,0x08226d10,0xf74400ca;FL22=FC&0x3FFFFF;NB=28;EN_MIN=10000000
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_S_CW9=(8,19,23);_TM=(65535,0xFF00FF,0xF0F0F0F,0x33333333,0x55555555);_TS=(16,8,4,2,1)
def _h(cv,w16):
 w=[*w16]+[0]*23
 for i in range(16,39):u,v=w[i-15],w[i-2];w[i]=(w[i-16]+(((u>>7)|(u<<25))^((u>>18)|(u<<14))^(u>>3))+w[i-7]+(((v>>17)|(v<<15))^((v>>19)|(v<<13))^(v>>10)))&M
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g&M))+K[r]+w[r])&M;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
RM=[0]*32768;_SP=0
_0,_1,_2,_3,_4,_5,_6,_7,_8,_9,_S,_T,_U,_v,_w_,_y_=(0,39,47,63,79,83,87,91,97,103,109,112,117,122,146,170)
_E0=(0,0,M,0);_U0=(1<<30,1<<30,M,1<<30);_C1=_U0+_E0*5
_E1=(0x80839d01,0x20000,M,0,0x80020,0x80000,M,0x80020,0x3010000,0x3010000,M,0x3010000)+_E0+_U0+(1<<30,0,M,0)
_P1=(0x9776869e,0x771adf7e,0xCC19E60C,0xF9983C0F)
RM[0:174]=(*K,*IV,*KD,*M_PUB,*TA,*TE,*T124_W,*_CA,*_CB,*_CC,*_S_CW9,*_TM,*_TS,*_C1,*_E1,*_P1)
class Mach:
 def __init__(s,sp=None):s.ob=s.oc=s.ov=s.oh=s.z=s.b=s.k=0;s.p=_SP if sp is None else sp
 def clr(s):s.ob=s.oc=s.ov=s.oh=0
 def x(s,a,b):s.ob+=1;return a^b
 def a(s,a,b):s.ob+=1;return a&b
 def r(s,a,b):s.ob+=1;return a|b
 def n(s,a):return a^O1
 def ad(s,a,b):s.oc+=1;return(a+b)&O1
 def sb(s,a,b):s.oc+=1;return(a-b)&O1
 def ic(s,a):s.oc+=1;return(a+1)&O1
 def fsl(s,a,k):return(a<<k)&O1
 def fsr(s,a,k):return a>>k
 def frl(s,a,k):return((a<<k)|(a>>(256-k)))&O1
 def vsl(s,a,k):s.ov+=1;return(a<<k)&O1
 def vsr(s,a,k):s.ov+=1;return a>>k
 def vrl(s,a,k):s.ov+=1;k&=255;return((a<<k)|(a>>(256-k)))&O1
 def vrr(s,a,k):s.ov+=1;k&=255;return((a>>k)|(a<<(256-k)))&O1
 def ne(s,a,b):s.oc+=1;return 1 if a!=b else 0
 def jz(s,a):s.oc+=2;return a==0
 def jnz(s,a):s.oc+=2;return a!=0
 def jeq(s,a,b):s.oc+=2;return a==b
 def jne(s,a,b):s.oc+=2;return a!=b
 def jge(s,a,b):s.oc+=2;return a>=b
 def jlt(s,a,b):s.oc+=2;return a<b
 def ld(s,a,i,R=RM):s.oc+=3;return R[a+i]
 def st(s,a,i,v,R=RM):s.oc+=3;R[a+i]=v
 def lk(s,i,R=RM):s.oc+=3;return R[s.k+i]
 def rnd256(s,orc):s.ov+=1;return orc()
 def h(s,c,w):
  s.oh+=1;o=s.r(32752,s.b);s.b=s.x(s.b,8);L,S=s.ld,s.st
  a,b,d,e,f,g,h,j=_h((L(c,0),L(c,1),L(c,2),L(c,3),L(c,4),L(c,5),L(c,6),L(c,7)),(L(w,0),L(w,1),L(w,2),L(w,3),L(w,4),L(w,5),L(w,6),L(w,7),L(w,8),L(w,9),L(w,10),L(w,11),L(w,12),L(w,13),L(w,14),L(w,15)))
  S(o,0,a);S(o,1,b);S(o,2,d);S(o,3,e);S(o,4,f);S(o,5,g);S(o,6,h);S(o,7,j);return o
 def gates(s):return 256*s.ob+1532*s.oc+6375*s.ov+67133*s.oh
 def a3(s,a,b):s.oc+=1;s.ob+=1;return(a+b)&M
 def s3(s,a,b):s.oc+=1;s.ob+=1;return(a-b)&M
 def S0(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>2)^(d>>13)^(d>>22))&M
 def S1(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>6)^(d>>11)^(d>>25))&M
 def s0(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>7)^(d>>18)^(v>>3))&M3_
 def s1(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>17)^(d>>19)^(v>>10))&M
 def CH(s,e,f,g):s.ob+=4;return(e&f)^((e^M)&g)
 def MJ(s,a,b,c):s.ob+=4;return(a&b)^(c&(a^b))
 def iF(s,w,D,T):return s.jeq(s.s3(s.s0(s.a3(w,D)),s.s0(w)),T)
 def fa(s,u,v,c):s.ob+=5;t=u^v;return t^c,((t&(v^c))^v)
 def my(s,u,v):s.ob+=3;return v^(s.z&(u^v))
 def mz(s,u,v):s.ob+=3;return v^(s.z&((u^v)^O1))
 def mc(s,i,e,j,R=RM):s.ob+=2;s.oc+=6;return R[s.k+i]&(e^R[s.k+j])
 def mp(s,i,v,R=RM):s.ob+=1;s.oc+=3;return R[s.k+i]&(v^O1)
 def x3(s,u,v,w):s.ob+=2;return u^v^w
 def ax(s,u,v,w):s.ob+=2;return u&(v^w)
 def mj(s,u,v,c):s.ob+=4;return((u^v)&(v^c))^v
 def mq(s,s_,d,u,v,c):s.ob+=11;z=s.z;p=v^(z&(u^v));q=d^(z&((s_^d)^O1));t=p^q;return t^c,((t&(q^c))^q)
 def ops(s):return s.a,s.r,s.x,s.ad,s.sb,s.ld,s.st,s.jz,s.jnz,s.jlt,s.jge,s.jeq,s.ic,s.vsl,s.vsr,s.fsl,s.fsr
 def za(s,n):
  b=s.p;s.p=s.ad(s.p,n)
  if s.jlt(32000,s.p):raise MemoryError
  _z(s,b,n);return b
def _z(m,a,n):
 j=0
 while m.jlt(j,n):m.st(a,j,0);j=m.ic(j)
def _u(m,d,o,v,a,n):
 q=0
 while m.jlt(q,n):m.st(d,m.ad(o,q),m.a(m.vsr(v,m.ad(a,q)),1));q=m.ic(q)
def _p(m,s,q):
 w=t=0
 while m.jlt(t,8):w=m.r(w,m.vsl(m.ld(s,m.r(m.fsl(q,3),t)),m.fsl(t,5)));t=m.ic(t)
 return w
def _y(m,g,k):return m.a(m.vsr(m.ld(KQ,m.r(g,m.fsr(k,3))),m.fsl(m.a(k,7),5)),M)
def _m(m,a,b):
 r=0
 while m.jnz(b):
  if m.jnz(m.a(b,1)):r=m.ad(r,a)
  a=m.fsl(a,1);b=m.fsr(b,1)
 return r
def _fk(m,Z,c):
 a,r,A,B,L=m.a,m.r,m.ad,m.sb,m.ld;f=a(Z,B(0,Z));l=0;k=c
 while m.jge(k,4):b=m.ne(a(f,L(RI,k)),0);l=m.vsl(b,k)if m.jeq(k,c)else r(l,m.vsl(b,k));k=B(k,1)
 x=m.vsr(f,l);y=B(x,m.fsr(x,7));return f,r(l,a(m.vrr(CL16,A(y,m.fsl(y,2))),15))
def _is(m,a,n):
 L,S,B,T,I=m.ld,m.st,m.sb,m.jlt,m.ic;i=1
 while T(i,n):
  v=L(a,i);j=B(i,1)
  while T(j,n)and T(v,L(a,j)):S(a,I(j),L(a,j));j=B(j,1)
  S(a,I(j),v);i=I(i)
def _ui(m,a,n,v):
 q=0
 while m.jlt(q,n):
  if m.jeq(m.ld(a,q),v):return q,n
  q=m.ic(q)
 m.st(a,n,v);return n,m.ic(n)
def _r2(m,v):v=m.r(v,m.fsl(v,32));v=m.r(v,m.fsl(v,64));return m.r(v,m.fsl(v,128))
def _kv(m,f):
 L,e,a=m.ld,m.a3,m.s3;c=e(f,C11);b=a(CA10,m.MJ(L(_4,1),L(_4,0),f))
 d=a(a(a(a(e(W3_,L(_5,2)),L(_4,2)),m.S1(L(_5,1))),m.CH(L(_5,1),L(_5,0),c)),L(_0,10));return a(b,d),f,c,b,a(a(d,W3_),b)
def _ks(m,i,sd,x,K_,T_,A7,E1,L_,fb,B_,LA,LN):
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,C,D,F=m.ops();on,op,G,o,p,H,J,u=B_
 s=F(sd,7);v=a(sd,127);M=a(v,1);R=a(F(v,1),1);O=a(F(v,2),1);g=B(s,1);P=A(D(s,7),D(i,2));U=A(D(s,5),A(s,i));V=L(LN,U);h=A(P,4);l=L(LN,I(U));k=0
 while T(k,V):S(G,L(LA,A(P,k)),a(C(v,A(3,k)),1));k=I(k)
 W=L_ if N(x)else 0;Y=X(T_,L_)if N(X(x,M))else T_;Z=r(A7,W)if N(a(C(L(_4,0),i),1))else a(A7,W);Q=E1 if N(a(C(L(_5,0),i),1))else Y
 d=X(X(L_,Z),X(Q,L_ if N(X(R,a(C(fb,i),1)))else 0));e=X(K_,L_)if N(X(x,O))else K_;k=0
 while T(k,V):
  j=L(LA,A(P,k))
  if E(L(_8,j),i):K=L(G,j);w1=X(1,K)if T(j,2)else(K if E(j,2)else(X(K,g)if T(j,5)else X(1,X(K,g))));d=a(d,e if N(w1)else X(L_,e))
  k=I(k)
 if E(i,30):d=a(d,a(X(L_,e)if N(s)else e,X(X(L_,Y),E1)))
 if E(i,31)and N(s):d=a(d,e if N(g)else X(L_,e))
 if z(d):return 0
 v0=L_ if N(a(x,M))else(T_ if N(r(x,M))else 0);im=X(L_,Z);v1=r(a(im,Q),a(X(im,Q),L_ if N(R)else 0));v2=L_ if N(a(x,O))else(X(L_,K_)if N(r(x,O))else 0);w=7;k=0
 while T(k,l):
  j=L(LA,A(h,k))
  if E(L(_7,j),i):w=j
  k=I(k)
 S(u,0,v0);S(u,1,v1);S(u,2,v2);n=3
 if T(w,6):S(u,3,e);n=4
 S(o,0,d);S(p,0,0);y=1;t=0
 while T(t,n):
  vt=L(u,t);nt=X(L_,vt);c=q=0;bt=vl(1,t)
  while T(q,y):
   pm=L(o,q);b=L(p,q);m1=a(pm,vt);m0=a(pm,nt)
   if N(m1):S(H,c,m1);S(J,c,r(b,bt));c=I(c)
   if N(m0):S(H,c,m0);S(J,c,b);c=I(c)
   q=I(q)
  o,H=H,o;p,J=J,p;y=c;t=I(t)
 q=0
 while T(q,y):
  b=L(p,q)
  if T(w,6):S(G,w,F(b,3))
  f=a(b,7);k=0
  while T(k,l):f=r(f,vl(L(G,L(LA,A(h,k))),A(3,k)));k=I(k)
  S(on,q,r(D(s,7),f));S(op,q,L(o,q));q=I(q)
 return y
def _mp(m,j,k,n,f,c):
 a,r,_,A,_,L,S,_,N,T,_,_,I,g,h,d,_=m.ops();_z(m,c,d(f,2));l=0
 while T(l,n):
  i=g(1,l);q=0
  while T(q,4):
   u=L(L(j,q),l);b=0
   while T(b,f):
    if N(a(h(u,A(k,b)),1)):e=A(d(b,2),q);S(c,e,r(L(c,e),i))
    b=I(b)
   q=I(q)
  l=I(l)
def _B_(Z):return Z(16),Z(16),Z(6),Z(16),Z(16),Z(16),Z(16),Z(4)
def _c(m,l):
 a,r,A,B,L,S,T,E,I,j,g,k=m.a,m.r,m.ad,m.sb,m.ld,m.st,m.jlt,m.jeq,m.ic,m.vsl,m.fsl,m.fsr;f=m.za(4);e=b=c=d=0
 while T(e,3):
  h=a(A(A(l,B(e,1)),A(g(B(b,1),1),A(g(B(c,1),2),g(B(d,1),6)))),1023);i=k(h,8);S(f,i,r(L(f,i),j(1,a(h,255))));d=I(d)
  if E(d,3):
   d=0;c=I(c)
   if E(c,3):
    c=0;b=I(b)
    if E(b,3):b=0;e=I(e)
 return f
def _id(m):
 a,r,_,A,_,L,S,_,N,T,G,_,I,k,l,b,_=m.ops();Z=m.za;e,d,s=Z(396),Z(99),0
 while T(s,3):
  i=0
  while T(i,33):
   c=j=0
   while T(j,6):
    if N(a(l(L(_9,j),s),1))and T(L(_7,j),i)and G(L(_8,j),i):S(e,A(b(s,7),A(b(i,2),c)),j);c=I(c)
    j=I(j)
   S(d,A(b(s,5),A(s,i)),c);i=I(i)
  s=I(s)
 f,g,h,o,i=Z(3656),Z(33),Z(33),0,0
 while T(i,33):
  S(h,i,o);c=s=0
  while T(s,3):
   n=k(8,L(d,A(b(s,5),A(s,i))));v=0
   while T(v,n):S(f,A(o,c),r(b(s,7),v));c=I(c);v=I(v)
   s=I(s)
  S(g,i,c);o=A(o,c);i=I(i)
 return e,d,f,g,h
def _init_setup():
 m=Mach(174);a,r,X,A,B,L,S,z,N,T,G,E,I,U,V,P,Q=m.ops();O,Y,Z=m.a3,m.s3,m.za;M22,M1,M2=0x3FFFFF,0x1FC00000,0xE0000000
 global _SP,D8,D9,D10,D11,T8,T9,T10,T11,G16,W7,R2M,CB,TC,C11,CA10,W11C,W2_,W3_,WC,RI,CL16,FS,TM,TH,VM,L3,KN,KC,_BO,_BH,MD1,TD2,KG,KQ,KL,KB,KP,KM,K_B,KU,KE,FM,K_K
 def z4(n):u=Z(4);S(u,0,Z(n));S(u,1,Z(n));S(u,2,Z(n));S(u,3,Z(n));return u
 def s1a():
  t,u,w,x,g=Z(4),Z(2048),Z(4),0,0
  while 1:
   y=Y(r(E11B,g),C11)
   if m.iF(Y(W11C,y),D11,T11):f,p,_,_,_=_kv(m,y);d,x=_ui(m,t,x,a(f,M22));c=L(w,d);S(u,A(P(d,9),c),r(P(f,32),p));S(w,d,I(c))
   g=a(B(g,K4CB),K4CB)
   if z(g):break
  l,b,C,k=Z(4),Z(4),Z(4),0
  while T(k,4):S(l,k,r(P(L(t,k),2),k));k=I(k)
  _is(m,l,4);k=0
  while T(k,4):v=L(l,k);S(b,k,Q(v,2));S(C,k,a(v,3));k=I(k)
  n,D,o,d=Z(2048),Z(2048),Z(512),0
  while T(d,4):
   N,j=P(L(C,d),9),0
   while T(j,512):S(o,j,L(u,A(N,j)));j=I(j)
   _is(m,o,512);R,j=P(d,9),0
   while T(j,512):v=L(o,j);J=A(R,j);S(n,J,Q(v,32));S(D,J,a(v,M));j=I(j)
   d=I(d)
  h,F,i=Z(64),0,0
  while T(i,2048):_,F=_ui(m,h,F,L(n,i));i=A(i,32)
  _is(m,h,64);q=s=e=0
  while T(e,64):f=L(h,e);_,q=_ui(m,MD1,q,a(f,M1));_,s=_ui(m,TD2,s,a(f,M2));e=I(e)
  _is(m,MD1,4);_is(m,TD2,4);e=0
  while T(e,64):
   f=L(h,e);d=G=H=k=0
   while T(k,4):
    if E(L(b,k),a(f,M22)):d=k
    if E(L(MD1,k),a(f,M1)):G=k
    if E(L(TD2,k),a(f,M2)):H=k
    k=I(k)
   S(KG,A(P(d,4),r(P(G,2),H)),e);c=i=0
   while T(i,2048):
    if E(L(n,i),f):K=r(P(e,2),Q(c,3));S(KQ,K,r(L(KQ,K),U(L(D,i),P(a(c,7),5))));c=I(c)
    i=I(i)
   e=I(e)
  S(KL,0,O(L(b,0),W7));S(KL,1,O(L(b,2),W7));S(KL,2,O(L(b,1),W7));S(KL,3,O(L(b,3),W7))
 def fpl(n,l,W,k):
  _z(m,W,32);j=0
  while T(j,l):e=a(j,31);S(W,e,r(L(W,e),U(L(n,j),P(Q(j,5),5))));j=I(j)
  b=0
  while T(b,5):
   c,i,q=L(_U,b),_r2(m,L(_T,b)),0
   while T(q,16):f=B(c,1);d=r(P(a(q,m.n(f)),1),a(q,f));g=A(d,c);u,v=L(W,d),L(W,g);t=a(X(V(u,c),v),i);S(W,g,X(v,t));S(W,d,X(u,U(t,c)));q=I(q)
   b=I(b)
  h,j=A(P(k,4),P(k,1)),0
  while T(j,18):S(KP,A(h,j),L(W,j));j=I(j)
  S(KM,k,O1 if E(l,256)else B(U(1,l),1));return I(k)
 def s1b(D):
  LA,LN,SD,SN,SO=D
  global K_B,KU,KE
  y=Z(2048);C=z4(256);av,at,aa,ae=L(C,0),L(C,1),L(C,2),L(C,3);F,Fc,G,eh,ex,ep=Z(88),Z(384),Z(384),Z(6912),Z(1536),Z(1536)
  B_=_B_(Z);on,op=B_[0],B_[1];sb,sf,sn,ss,sm,n0,l0,H,vx,W=Z(24),Z(24),Z(24),Z(160),Z(160),Z(768),Z(16),Z(2),Z(256),Z(32);o=up=j=sg=pi=0
  while T(pi,2):
   _z(m,y,2048);J=0
   while T(J,2):
    fi,fo,hf=A(pi,P(J,1)),P(J,10),0
    while T(hf,2):
     e,M=0,P(hf,3);de=A(M,8)
     while T(M,de):
      gb,c=P(L(KG,A(P(fi,4),M)),2),0
      while T(c,32):_,v3,v1,v6,v0=_kv(m,_y(m,gb,c));S(av,e,v0);S(at,e,v6);S(aa,e,v3);S(ae,e,v1);e=I(e);c=I(c)
      M=I(M)
     _mp(m,C,0,256,22,F);_z(m,G,384);_z(m,eh,6912);l,o2,s2,q=1,L(SO,22),L(SN,22),0
     while T(q,s2):S(G,L(SD,A(o2,q)),O1);q=I(q)
     i=21
     while T(i,22):
      _z(m,Fc,384);bo=P(i,2);K_,T_,A7,E1=L(F,bo),L(F,I(bo)),L(F,A(bo,2)),L(F,A(bo,3));oi,ni,rc,q=L(SO,i),L(SN,i),T(i,18),0
      while T(q,ni):
       g=L(SD,A(oi,q));w=h0=h1=O=0
       while T(O,2):
        nc,t=_ks(m,i,g,O,K_,T_,A7,E1,O1,FC,B_,LA,LN),0
        while T(t,nc):
         f=L(on,t);x=a(L(op,t),L(G,f))
         if N(x):
          w=r(w,x)
          if rc:
           S(ep,l,x)
           if z(O):S(ex,l,r(f,P(h0,16)));h0=l
           else:S(ex,l,r(f,P(h1,16)));h1=l
           l=I(l)
         t=I(t)
        O=I(O)
       if N(w):
        S(Fc,g,w)
        if rc:S(eh,A(A(P(i,8),P(i,7)),g),r(h0,P(h1,16)))
       q=I(q)
      q=0
      while T(q,384):S(G,q,L(Fc,q));q=I(q)
      i=B(i,1)
     v=s=0
     while T(s,3):
      g=P(s,7);v0=L(G,g)
      if N(v0):S(ss,v,g);S(sm,v,v0);v=I(v)
      s=I(s)
     d=0
     if N(v):S(sb,0,0);S(sf,0,0);S(sn,0,v);d=1
     while N(d):
      d=B(d,1);n,pf,cn=L(sb,d),L(sf,d),L(sn,d)
      if E(n,18):e=A(fo,Q(pf,8));S(y,e,r(L(y,e),U(1,a(pf,255))));continue
      so,eo=P(d,3),A(P(n,8),P(n,7));S(H,0,0);S(H,1,0);q=0
      while T(q,cn):
       g,mk=L(ss,A(so,q)),L(sm,A(so,q));e_=L(eh,A(eo,g));b=0
       while T(b,2):
        pe=a(e_,65535)if z(b)else Q(e_,16);no,R,h=A(P(b,8),P(b,7)),P(b,3),L(H,b)
        while N(pe):
         x,Y=a(mk,L(ep,pe)),L(ex,pe)
         if N(x):
          f=a(Y,65535);V=A(no,f);pv=L(n0,V)
          if z(pv):S(l0,A(R,h),f);h=I(h)
          S(n0,V,r(pv,x))
         pe=Q(Y,16)
        S(H,b,h);b=I(b)
       q=I(q)
      b=1
      while T(b,2):
       h=L(H,b)
       if N(h):
        do,no,R,q=P(d,3),A(P(b,8),P(b,7)),P(b,3),0
        while T(q,h):f=L(l0,A(R,q));V=A(no,f);S(ss,A(do,q),f);S(sm,A(do,q),L(n0,V));S(n0,V,0);q=I(q)
        S(sb,d,I(n));S(sf,d,r(pf,U(1,n))if N(b)else pf);S(sn,d,h);d=I(d)
       b=B(b,1)
     hf=I(hf)
    J=I(J)
   p=0
   while T(p,3):
    K=k=u=0
    while T(u,1024):
     wa,wb=L(y,u),L(y,A(1024,u));w=a(wa,wb)if z(p)else(a(wa,m.n(wb))if E(p,1)else a(wb,m.n(wa)))
     while N(w):
      R,n=_fk(m,w,7);S(vx,k,r(P(u,8),n));k=I(k);K=I(K);w=X(w,R)
      if E(k,256):o=fpl(vx,256,W,o);k=0
     u=I(u)
    if N(k):o=fpl(vx,k,W,o)
    up=A(up,K);j=A(j,P(K,1)if z(p)else K);sg=I(sg);S(KB,sg,o);p=I(p)
   pi=I(pi)
  K_B,KU,KE=o,up,j
 def s2a(D):
  LA,LN,SD,SN,SO=D;gd,E=Z(64),0
  while T(E,4):
   e=0
   while T(e,16):S(gd,L(KG,A(P(E,4),e)),e);e=I(e)
   E=I(E)
  lk,hk,k,n,hb,lh=Z(32),Z(64),z4(32),z4(64),Z(64),Z(2048);y=C=f=0
  while T(f,64):
   gb,e,c=P(f,2),L(gd,f),0
   while T(c,32):
    _,J,K,O,R=_kv(m,_y(m,gb,c))
    d,y=_ui(m,lk,y,r(r(a(R,M22),P(a(O,M22),22)),r(P(a(J,M22),44),P(a(K,M22),66))))
    h,C=_ui(m,hk,C,r(r(Q(R,22),P(Q(O,22),10)),r(P(Q(J,22),20),P(Q(K,22),30))))
    S(L(k,0),d,R);S(L(k,1),d,O);S(L(k,2),d,J);S(L(k,3),d,K);S(L(n,0),h,R);S(L(n,1),h,O);S(L(n,2),h,J);S(L(n,3),h,K);S(hb,h,e);S(lh,A(P(f,5),c),r(d,P(h,6)));c=I(c)
   f=I(f)
  o,ph=Z(88),Z(40);_mp(m,k,0,y,22,o);_mp(m,n,22,C,10,ph);Ll=B(U(1,y),1);B_=_B_(Z);on,op=B_[0],B_[1]
  F,G,p,H,W32,s=Z(1536),Z(1536),Z(384),Z(384),_r2(m,1),0
  while T(s,3):
   b=P(s,7);S(p,b,1);g,w=P(b,2),0
   while T(w,4):S(F,A(g,w),W32);w=I(w)
   s=I(s)
  i=0
  while T(i,22):
   _z(m,H,384);g=P(i,2);K_,T_,A7,E1=L(o,g),L(o,I(g)),L(o,A(g,2)),L(o,A(g,3));oi,ni,q=L(SO,i),L(SN,i),0
   while T(q,ni):
    b=L(SD,A(oi,q))
    if z(L(p,b)):q=I(q);continue
    so,W=P(b,2),0
    while T(W,2):
     nc,t=_ks(m,i,b,W,K_,T_,A7,E1,Ll,FC,B_,LA,LN),0
     while T(t,nc):
      ns,pm=L(on,t),L(op,t);no=P(ns,2)
      if z(L(H,ns)):
       S(H,ns,1);w=0
       while T(w,4):S(G,A(no,w),0);w=I(w)
      while N(pm):lo,l=_fk(m,pm,4);wi,Y=Q(l,3),P(a(l,7),5);v=a(V(L(F,A(so,wi)),Y),M);x=A(no,wi);S(G,x,A(L(G,x),U(v,Y)));pm=X(pm,lo)
      t=I(t)
     W=I(W)
    q=I(q)
   q=0
   while T(q,384):
    ac=L(H,q);S(p,q,ac)
    if N(ac):
     qo,w=P(q,2),0
     while T(w,4):S(F,A(qo,w),L(G,A(qo,w)));w=I(w)
    q=I(q)
   i=I(i)
  fh,o2,s2,q=Z(640),L(SO,22),L(SN,22),0
  while T(q,s2):
   b=L(SD,A(o2,q))
   if N(L(p,b)):
    so,fo,j=P(b,2),P(q,3),0
    while T(j,2048):u=L(lh,j);d,h=a(u,63),Q(u,6);v=a(V(L(F,A(so,Q(d,3))),P(a(d,7),5)),M);x,Y=A(fo,Q(h,3)),P(a(h,7),5);S(fh,x,A(L(fh,x),U(v,Y)));j=I(j)
   q=I(q)
  return fh,p,ph,hb,C
 def s2b(D,fh,fa,ph,hb,nh):
  LA,LN,H,f,J=D
  global K_K
  Lh=B(U(1,nh),1);E=_B_(Z);on,op=E[0],E[1];eh,bx,d,bm,g,k=Z(1600),Z(2200),Z(8800),Z(384),1,0
  while T(k,10):
   i=A(22,k);o1,s1,q=L(J,I(i)),L(f,I(i)),0
   while T(q,s1):S(bm,L(H,A(o1,q)),q);q=I(q)
   p=P(k,2);K_,T_,A7,E1=L(ph,p),L(ph,I(p)),L(ph,A(p,2)),L(ph,A(p,3));oi,R,c=L(J,i),L(f,i),0
   while T(c,2):
    fb,W,q=U(c,i),A(P(A(P(k,1),c),6),P(A(P(k,1),c),4)),0
    while T(q,R):
     sd=L(H,A(oi,q));Y=x=0
     while T(x,2):
      nc,t=_ks(m,i,sd,x,K_,T_,A7,E1,Lh,fb,E,LA,LN),0
      while T(t,nc):
       eo=P(g,2);S(bx,g,r(L(bm,L(on,t)),P(Y,8)));C=L(op,t)
       while N(C):lo,l=_fk(m,C,5);j=A(eo,Q(l,4));S(d,j,r(L(d,j),U(0xFFFF,P(a(l,15),4))));C=X(C,lo)
       Y=g;g=I(g);t=I(t)
      x=I(x)
     S(eh,A(W,q),Y);q=I(q)
    c=I(c)
   k=I(k)
  rc,W1,s,u,h,v=_c(m,Q(FC,22)),_r2(m,0x00010001),Z(320),Z(320),Z(80),Z(80);o2,s2,s3=L(J,22),L(f,22),L(f,32);F=b=0
  while T(b,1024):
   if z(a(V(L(rc,Q(b,8)),a(b,255)),1)):b=I(b);continue
   _z(m,h,80);q=0
   while T(q,s3):
    S(h,q,1);e,w=P(q,2),0
    while T(w,4):S(s,A(e,w),W1);w=I(w)
    q=I(q)
   k=9
   while T(k,10):
    _z(m,v,80);R,c=L(f,A(22,k)),a(V(b,k),1);W,q=A(P(A(P(k,1),c),6),P(A(P(k,1),c),4)),0
    while T(q,R):
     y,e=L(eh,A(W,q)),P(q,2)
     while N(y):
      ev=L(bx,y);n=a(ev,255)
      if N(L(h,n)):
       if z(L(v,q)):
        S(v,q,1);w=0
        while T(w,4):S(u,A(e,w),0);w=I(w)
       no,eo,w=P(n,2),P(y,2),0
       while T(w,4):o=A(e,w);S(u,o,A(L(u,o),a(L(s,A(no,w)),L(d,A(eo,w)))));w=I(w)
      y=Q(ev,8)
     q=I(q)
    q=0
    while T(q,80):
     ac=L(v,q);S(h,q,ac)
     if N(ac):
      e,w=P(q,2),0
      while T(w,4):o=A(e,w);S(s,o,L(u,o));w=I(w)
     q=I(q)
    k=B(k,1)
   K=O=q=0
   while T(q,s2):
    if N(L(fa,L(H,A(o2,q))))and N(L(h,q)):
     fo,bq,l=P(q,3),P(q,2),0
     while T(l,nh):
      fc,b_=a(V(L(fh,A(fo,Q(l,3))),P(a(l,7),5)),M),a(V(L(s,A(bq,Q(l,4))),P(a(l,15),4)),0xFFFF)
      if N(fc)and N(b_):K=A(K,_m(m,fc,b_));O=r(O,U(1,L(hb,l)))
      l=I(l)
    q=I(q)
   if G(K,EN_MIN):j=Q(b,4);S(FM,j,r(L(FM,j),U(O,P(a(b,15),4))));F=I(F)
   b=I(b)
  K_K=F
 D8,D9,D10,D11=L(_2,8),L(_2,9),L(_2,10),L(_2,11);d=_3;e=m.s0
 R,F,f,x=L(d,8),L(d,9),L(d,10),L(d,11);T8=Y(e(R),e(Y(R,D8)));T9=Y(e(F),e(Y(F,D9)));T10=Y(e(f),e(Y(f,D10)));T11=Y(e(x),e(Y(x,D11)))
 G16=O(O(O(L(d,0),e(L(d,1))),Y(F,D9)),m.s1(L(d,14)));W7=O(O(O(L(d,1),e(L(d,2))),Y(f,D10)),m.s1(L(d,15)))
 RI,j=Z(NB),0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(V(l,j),1)):w=r(w,U(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 CL16=k=0
 while T(k,16):t=U(1,k);s=B(t,Q(t,7));CL16=r(CL16,U(k,a(A(s,P(s,2)),255)));k=I(k)
 FS=Z(128);i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=VM=k=h=0
 while T(k,6):TM=r(TM,U(1023,A(h,31)));TH=r(TH,U(1,A(h,41)));VM=r(VM,U(1,A(h,40)));h=A(h,42);k=I(k)
 L3=r(r(P(1,41),P(1,83)),P(1,125));y,g,H,a3=L(_4,0),L(_4,1),L(_4,2),L(_4,3);o,C,e2,e3=L(_5,0),L(_5,1),L(_5,2),L(_5,3)
 R2M=a(X(C,O(O(Y(C,m.S1(o)),m.S1(X(o,D8))),D9)),M)
 J=Y(g,m.S0(y));K=Y(Y(Y(C,g),m.S1(o)),L(_0,9));CB=Y(K,J);TC=O(CB,FC);C11=Y(Y(a3,m.S0(H)),m.MJ(H,g,y));CA10=Y(H,m.S0(g))
 W11C=Y(Y(Y(Y(Y(e3,a3),C11),m.S1(e2)),m.CH(e2,C,o)),L(_0,11));W2_=m.s1(L(_6,2));W3_=m.s1(L(_6,3))
 WC=Z(9);S(WC,0,y);S(WC,1,J);S(WC,2,CA10);S(WC,3,C11);S(WC,4,a(g,y));S(WC,5,X(g,y));S(WC,6,K);S(WC,7,o);S(WC,8,X(o,M))
 KQ,MD1,TD2,KG,KL,KB,KP,KM,FM=Z(256),Z(4),Z(4),Z(64),Z(4),Z(7),Z(612),Z(34),Z(64);_SP=m.p
 D=_id(m);p=m.p;s1a();m.p=p;s1b(D);m.p=p;fh,fa,ph,hb,nh=s2a(D);s2b(D,fh,fa,ph,hb,nh);m.p=_SP
 KN,KC=64,2048;_BO=A(A(m.ob,m.oc),m.ov);_BH=m.oh
_init_setup()
def _j(m,f,g,w,d,c,e,h):
 L,S,A,B,I,b,a=m.ld,m.st,m.ad,m.sb,m.ic,m.a3,m.s3;i=0
 while m.jlt(i,4):S(d,A(i,e),L(f,i));S(c,A(i,e),L(g,i));i=I(i)
 r=A(e,3)
 while m.jge(r,4):
  q=L(d,B(r,1));x=b(b(a(L(c,r),L(d,r)),m.S0(q)),m.MJ(q,L(d,B(r,2)),L(d,B(r,3))));S(d,B(r,4),x)
  y=L(c,B(r,1));S(c,B(r,4),a(a(a(a(a(L(c,r),x),m.S1(y)),m.CH(y,L(c,B(r,2)),L(c,B(r,3)))),L(_0,A(B(r,4),h))),L(w,B(r,4))));r=B(r,1)
def _f(m,A,E,w,r,k):
 L,S,a,i=m.ld,m.st,m.a3,m.ad;q=L(E,i(r,3));p=L(A,i(r,3));t=a(a(a(a(L(E,r),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(_0,i(r,k))),L(w,r))
 S(E,i(r,4),a(L(A,r),t));S(A,i(r,4),a(t,a(m.S0(p),m.MJ(p,L(A,i(r,2)),L(A,i(r,1))))))
def _pin(m,A,E,w,r,k,v):
 L,a,i=m.ld,m.a3,m.ad;q=L(E,i(r,3));t=a(a(a(a(L(A,r),L(E,r)),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(_0,i(r,k)));m.st(w,r,m.s3(v,t))
def _mk(m,x,y,t,o):L,A=m.ld,m.ad;return m.jeq(m.a(x,L(t,o)),L(t,m.ic(o)))and m.jeq(m.a(m.x(x,y),L(t,A(o,2))),L(t,A(o,3)))
def stage1_sfs_search(m,P,Q,R):
 a,r,X,A,B,L,S,z,N,T,G,E,I,_,n,s,_=m.ops();d,b,Z=m.a3,m.s3,m.za;f,g,w,x,c,l,F,H,y=Z(20),Z(20),Z(20),Z(20),Z(24),Z(24),Z(20),Z(20),Z(8);e=0
 while T(e,Q):
  C,D=m.rnd256(P),m.rnd256(P);i=0
  while T(i,4):h=s(i,5);u=a(n(C,h),M);v=a(n(C,A(h,128)),M);S(f,i,u);S(w,i,u);S(g,i,v);S(x,i,v);i=I(i)
  i=0
  while T(i,8):v=a(n(D,s(i,5)),M);S(c,A(i,8),v);S(l,A(i,8),d(v,L(_2,A(i,8))));i=I(i)
  p=1
  if z(m.iF(L(c,8),D8,T8))or z(m.iF(L(c,9),D9,T9))or z(m.iF(L(c,10),D10,T10))or z(m.iF(L(c,11),D11,T11)):p=0
  j=0
  while T(j,10):
   if G(j,8):_pin(m,f,g,A(c,8),j,8,L(_y_,B(j,8)));S(l,A(j,8),L(c,A(j,8)))
   _f(m,f,g,A(c,8),j,8);_f(m,w,x,A(l,8),j,8);j=I(j)
  if N(p):break
  e=I(e)
 e=0
 while T(e,R):
  C,D=m.rnd256(P),m.rnd256(P);S(c,8,a(D,M));S(c,9,a(n(D,32),M));p=1
  if z(m.iF(L(c,8),D8,T8))or z(m.iF(L(c,9),D9,T9)):p=0
  j=0
  while T(j,6):
   k=A(10,j);o=s(j,2);q=A(k,4);v=r(a(n(C,s(j,5)),m.n(L(_w_,o))),L(_w_,I(o)))
   _pin(m,f,g,A(c,8),k,8,a(v,M));S(l,A(18,j),L(c,A(18,j)));_f(m,f,g,A(c,8),k,8);_f(m,w,x,A(l,8),k,8)
   if z(_mk(m,L(f,q),L(w,q),_v,o))or z(_mk(m,L(g,q),L(x,q),_w_,o)):p=0
   j=I(j)
  t=23
  while G(t,16):S(c,B(t,16),b(b(b(L(c,t),m.s1(L(c,B(t,2)))),L(c,B(t,7))),m.s0(L(c,B(t,15)))));t=B(t,1)
  _j(m,A(f,8),A(g,8),c,F,H,16,0);i=0
  while T(i,4):S(y,i,L(F,B(3,i)));S(y,A(i,4),L(H,B(3,i)));i=I(i)
  i=0
  while T(i,16):S(l,i,d(L(c,i),L(_2,i)));i=I(i)
  K,O,J,i=m.h(y,c),m.h(y,l),1,0
  while T(i,8):
   if m.jne(L(K,i),L(O,i)):J=0
   i=I(i)
  if N(J):return 1
  e=I(e)
 return 0
def stage2_t124_search(m,ba,be,ca,ce,w0,nt,ne,cl,nl):
 a,r,X,A,B,L,S,z,N,T,G,E,I,_,__,fl,fr=m.ops();d,b,Z,J,h,o,p=m.a3,m.s3,m.za,m.S0,m.S1,m.CH,m.MJ;c,f,pa,s,w1,w2,t=Z(12),Z(8),Z(8),Z(8),Z(4),Z(4),Z(1024);D=F=Y=H=n=0
 while T(n,nt):
  j=0
  while T(j,4):v=X(L(w0,0),n)if z(j)else L(w0,j);S(w1,j,v);S(w2,j,d(v,L(_2,A(12,j))));j=I(j)
  _j(m,ba,be,w1,c,f,4,12);_j(m,ca,ce,w2,pa,s,4,12);g,k,K,e3,O,w,f2=L(f,0),L(f,1),L(f,2),L(f,3),L(s,0),L(s,1),L(s,2)
  if z(a(fr(g,30),1))and E(O,X(g,D8))and E(w,d(d(b(k,h(g)),h(O)),D9)):
   P=a(X(k,w),M);tc=b(b(b(f2,K),b(h(w),h(k))),D10);fo=u=0
   while 1:
    if E(b(o(w,O,u),o(k,g,u)),tc):D=u;fo=1;break
    u=a(B(u,P),P)
    if z(u):break
   if N(fo):
    j=3
    while T(j,4):S(c,A(j,4),L(c,j));j=B(j,1)
    j=3
    while T(j,4):q=L(c,A(j,3));S(c,j,d(d(b(L(f,j),L(c,A(j,4))),J(q)),p(q,L(c,A(j,2)),L(c,A(j,1)))));j=B(j,1)
    R,U,V,a3=L(c,0),L(c,1),L(c,2),L(c,3);Q=b(b(a3,J(V)),p(V,U,R));wc=b(b(b(b(b(e3,a3),Q),h(K)),o(K,k,g)),L(_0,11));c0=b(V,J(U));nr=X(P,M);l=y=e=i=0
    while T(i,ne):
     x=b(r(a(e,nr),D),Q)
     if m.iF(b(wc,x),D11,T11):
      if z(l):y=x
      l=I(l)
     e=d(e,0x9e3779b9);i=I(i)
    if T(F,l):
     F=l;v1=d(y,Q);t6=b(c0,p(U,R,y));_z(m,t,1024);C=fl(cl,10);l1=A(C,1024);q=e=0
     while T(q,nl):
      W=a(b(p(R,y,e),o(g,v1,d(e,t6))),0x3FFFFF)
      if G(W,C)and T(W,l1):bi=B(W,C);S(t,bi,I(L(t,bi)))
      e=a(A(e,0x1a5a5d),0x3FFFFF);q=I(q)
     q=0
     while T(q,1024):
      nv=L(t,q)
      if T(H,nv):H=nv;Y=A(C,q)
      q=I(q)
  n=I(n)
 return D,F,Y,H
def step_syn_fixed(m,z,o,k):
 x,a,r,n,L,S,K,F,Y,Z,C,P,X,G,Q,W=m.x,m.a,m.r,m.n,m.ld,m.st,m.lk,m.fa,m.my,m.mz,m.mc,m.mp,m.x3,m.mj,m.mq,m.ax;m.k=k
 z0=L(z,0);b3=L(z,1);bs=L(z,2);cg=L(z,3);ch=L(z,4);c9=L(z,5);ca=L(z,6);cb=L(z,7);bk=L(z,8);bw=L(z,9);c0=L(z,10);c1=L(z,11);bp=L(z,12);bq=L(z,13);cd=L(z,14);br=L(z,15);c2=L(z,16);c3=L(z,17);c4=L(z,18);c5=L(z,19);c6=L(z,20);c7=L(z,21);ce=L(z,22);bt=L(z,23);c8=L(z,24);cf=L(z,25);bu=L(z,26);bv=L(z,27);m.z=z0
 er=K(0);es=K(1);f3=K(2);fe=K(3);fg=K(4);fh=K(5);fi=K(6);fj=K(7);fk=K(8);fl=K(9);et=K(10);eu=K(11);ev=K(12);ew=K(13);ex=K(14);ey=K(15);ez=K(16);f0=K(17);f1=K(18);f2=K(19);f4=K(20);f5=K(21);f6=K(22);f7=K(23);f8=K(24);f9=K(25);fa=K(26);fb=K(27);fc=K(28);fd=K(29);ff=K(30);dg=K(32);ek=K(33);dq=K(34);dz=K(35);e1=K(36);e2=K(37);e3=K(38);e4=K(39);e5=K(40);e6=K(41);dh=K(42);di=K(43);el=K(44);dj=K(45);dk=K(46);dl=K(47);dm=K(48);dn=K(49);do=K(50)
 dp=K(51);dr=K(52);ds=K(53);dt=K(54);em=K(55);du=K(56);dv=K(57);dw=K(58);en=K(59);dx=K(60);dy=K(61);e0=K(62);eo=K(75);ep=K(86);eq=K(90)
 cm=x(bk,K(160));cn=x(x(bs,bk),K(157));co=x(x(br,bk),K(158));cp=x(x(bw,bk),K(159));bl=x(b3,ek);b=a(b3,ek);h,c=F(bs,dq,b);i,b=F(cg,dz,c);j,c=F(ch,e1,b);bm,b=F(c9,e2,c);l,c=F(ca,e3,b);p,b=F(cb,e4,c);q,c=F(bk,e5,b);s,b=F(bw,e6,c);cq,c=F(c0,dh,b);t,b=F(c1,di,c);c=x(el,b);b=a(el,b);u,d=F(bq,dj,b);v,b=F(cd,dk,d);w,d=F(br,dl,b);y,b=F(c2,dm,d);A,d=F(c3,dn,b);B,b=F(c4,do,d);D,d=F(c5,dp,b);E,b=F(c6,dr,d);H,d=F(c7,ds,b);am,b=F(ce,dt,d);d=x(em,b);b=a(em,b);cr,e=F(c8,du,b);an,b=F(cf,dv,e);I,e=F(bu,dw,b);b=x(en,e);e=a(en,e);ap,ao=F(bp,dx,e);aq,e=F(b3,dy,ao);ao=x(bt,e0);bx=x(ao,e);ao=x(x(bv,K(63)),x(W(ao,e0,e),e0));e=X(bs,bq,ce);d4=x(cg,cd);d5=x(ch,br);d6=x(c9,c2);d7=x(ca,c3);f=x(cb,c4);d8=x(bk,c5);d9=x(bw,c6);da=x(c0,c7);db=x(c1,ce);dc=x(cd,cf);dd=x(ce,b3);de=x(c8,cg);df=x(cf,ch);ci=x(f,cg);g=X(l,t,an);ak=X(p,c,I);al=X(q,u,b);ar=X(s,v,ap);at=X(cq,w,aq);au=X(t,y,bx);av=X(c,A,ao);aw=X(u,B,dg);ax=X(v,D,bl);ay=X(w,E,h);J=X(y,H,i);az=X(A,am,j);b0=X(B,d,bm);b1=X(D,cr,l);b2=X(E,an,p);b4=X(H,I,q);b5=X(am,b,s);b6=X(d,ap,cq);b7=X(cr,aq,t);b8=X(an,bx,c);b9=X(I,ao,u);ba=X(b,dg,v);bb=X(ap,bl,w);bc=X(aq,h,y);bd=X(bx,i,A);be=X(ao,j,B);bf=X(dg,bm,D);bg=X(bl,l,E);bh=X(h,p,H);by=X(i,q,am);d3=X(j,s,d);bl=C(95,bl,126);h=C(96,h,127);i=C(97,i,128);j=C(98,j,129);bi=C(99,bm,130);l=C(100,l,131);p=C(101,p,132);q=C(102,q,133);s=C(103,s,134);bj=C(104,cq,135);t=C(105,t,136);c=C(106,c,137);u=C(107,u,138);v=C(108,v,139);w=C(109,w,140);y=C(110,y,141);A=C(111,A,142);B=C(112,B,143);D=C(113,D,144);E=C(114,E,145);H=C(115,H,146);am=C(116,am,147);d=C(117,d,148);bz=C(118,cr,149);an=C(119,an,150);I=C(120,I,151);b=C(121,b,152)
 ap=C(122,ap,153);aq=C(123,aq,154);bx=C(124,bx,155);bo=P(64,b3);cc=P(65,bs);cj=P(66,cg);ck=P(67,ch);cs=P(68,c9);ct=P(69,ca);cu=P(70,cb);cv=P(71,bk);cw=P(72,bw);cx=P(73,c0);cy=P(74,c1);cz=P(76,bq);d0=P(77,cd);d1=P(78,br);d2=P(79,c2);e7=P(80,c3);e8=P(81,c4);e9=P(82,c5);ea=P(83,c6);eb=P(84,c7);ec=P(85,ce);ed=P(87,c8);ee=P(88,cf);ef=P(89,bu);eg=P(91,bp);eh=P(92,b3);ei=P(93,bt);M=x(e,g);e=a(e,g);g=x(d4,ak);ak=x(W(g,ak,bl),ak);N=X(d5,c8,al);al=x(W(N,al,h),al);O=X(d6,cf,ar);ar=x(W(O,ar,i),ar);R=X(d7,bu,at);at=x(W(R,at,j),at);f=x(f,au);au=x(W(f,au,bi),au);T=X(d8,bp,av);av=x(W(T,av,l),av);U=X(d9,b3,aw);aw=x(W(U,aw,p),aw);V=X(da,bt,ax);ax=x(W(V,ax,q),ax);a0=X(db,bv,ay);ay=x(W(a0,ay,s),ay);bn=a(J,bj);a1=x(X(bq,c8,b3),az);az=x(W(a1,az,t),az);a2=X(dc,bs,b0);b0=x(W(a2,b0,c),b0);a3=x(X(br,bu,cg),b1);b1=x(W(a3,b1,u),b1);a4=X(c2,ch,b2);b2=x(W(a4,b2,v),b2);a5=x(X(c3,bp,c9),b4);b4=x(W(a5,b4,w),b4);a6=x(X(c4,b3,ca),b5);b5=x(W(a6,b5,y),b5);a7=x(X(c5,bt,cb),b6);b6=x(W(a7,b6,A),b6);a8=x(X(c6,bv,bk),b7);b7=x(W(a8,b7,B),b7);a9=X(c7,bw,b8);b8=x(W(a9,b8,D),b8);aa=X(dd,c0,b9);b9=x(W(aa,b9,E),b9);ab=X(bs,c1,ba);ba=x(W(ab,ba,H),ba);ac=x(de,bb);bb=x(W(ac,bb,am),bb);ad=X(df,bq,bc);bc=x(W(ad,bc,d),bc);ae=x(X(bu,c9,cd),bd);bd=x(W(ae,bd,bz),bd);af=X(ca,br,be);be=x(W(af,be,an),be);ag=x(X(bp,cb,c2),bf);bf=x(W(ag,bf,I),bf);ah=x(X(b3,bk,c3),bg);bg=x(W(ah,bg,b),bg);ai=x(X(bt,bw,c4),bh);bh=x(W(ai,bh,ap),bh);aj=x(X(bv,c0,c5),by);by=x(W(aj,by,aq),by);ej=X(c1,c6,d3);cl=x(M,er);M=a(M,er);g=X(g,bl,e);e=x(W(g,e,es),e);N=X(N,h,ak);ak=x(W(N,ak,f3),ak);O=X(O,i,al);al=x(W(O,al,fe),al);R=X(R,j,ar);ar=x(W(R,ar,fg),ar)
 f=X(f,bi,at);at=x(W(f,at,fh),at);T=X(T,l,au);au=x(W(T,au,fi),au);U=X(U,p,av);av=x(W(U,av,fj),av);V=X(V,q,aw);aw=x(W(V,aw,fk),aw);a0=X(a0,s,ax);ax=x(W(a0,ax,fl),ax);J=X(J,bj,ay);ay=x(W(J,ay,et),ay);a1=X(a1,t,bn);bn=x(W(a1,bn,eu),bn);a2=X(a2,c,az);az=x(W(a2,az,ev),az);a3=X(a3,u,b0);b0=x(W(a3,b0,ew),b0);a4=X(a4,v,b1);b1=x(W(a4,b1,ex),b1);a5=X(a5,w,b2);b2=x(W(a5,b2,ey),b2);a6=X(a6,y,b4);b4=x(W(a6,b4,ez),b4);a7=X(a7,A,b5);b5=x(W(a7,b5,f0),b5);a8=X(a8,B,b6);b6=x(W(a8,b6,f1),b6);a9=X(a9,D,b7);b7=x(W(a9,b7,f2),b7);aa=X(aa,E,b8);b8=x(W(aa,b8,f4),b8);ab=X(ab,H,b9);b9=x(W(ab,b9,f5),b9);ac=X(ac,am,ba);ba=x(W(ac,ba,f6),ba);ad=X(ad,d,bb);bb=x(W(ad,bb,f7),bb);ae=X(ae,bz,bc);bc=x(W(ae,bc,f8),bc);af=X(af,an,bd);bd=x(W(af,bd,f9),bd);ag=X(ag,I,be);be=x(W(ag,be,fa),be);ah=X(ah,b,bf);bf=x(W(ah,bf,fb),bf);ai=X(ai,ap,bg);bg=x(W(ai,bg,fc),bg);aj=X(aj,aq,bh);bh=x(W(aj,bh,fd),bh);bl=X(ej,bx,by);h,g=F(x(g,es),M,bo);i,N=F(x(N,f3),e,cc);j,O=F(x(O,fe),ak,cj);bi,R=F(x(R,fg),al,ck);l,f=F(x(f,fh),ar,cs);p,T=F(x(T,fi),at,ct);q,U=F(x(U,fj),au,cu);s,V=F(x(V,fk),av,cv);bj,a0=F(x(a0,fl),aw,cw);t,J=F(x(J,et),ax,cx);c,a1=F(x(a1,eu),ay,cy);u,a2=F(x(a2,ev),bn,eo);v,a3=F(x(a3,ew),az,cz);w,a4=F(x(a4,ex),b0,d0);y,a5=F(x(a5,ey),b1,d1);A,a6=F(x(a6,ez),b2,d2);B,a7=F(x(a7,f0),b4,e7);D,a8=F(x(a8,f1),b5,e8);E,a9=F(x(a9,f2),b6,e9);H,aa=F(x(aa,f4),b7,ea);am,ab=F(x(ab,f5),b8,eb);d,ac=F(x(ac,f6),b9,ec);bz,ad=F(x(ad,f7),ba,ep);an,ae=F(x(ae,f8),bb,ed);I,af=F(x(af,f9),bc,ee);b,ag=F(x(ag,fa),bd,ef);ap,ah=F(x(ah,fb),be,eq);aq,ai=F(x(ai,fc),bf,eg);M,aj=F(x(aj,fd),bg,eh);e,bo=F(x(bl,ff),bh,ei)
 bm=x(x(x(x(x(x(x(b3,c7),X(bm,cq,cr)),C(125,ao,156)),x(W(ej,d3,bx),d3)),K(31)),x(W(bl,by,ff),by)),P(94,bv));cl=Z(ci,cl);ci=a(z0,ci);cc=a(z0,n(b3));ak,h=F(Y(X(bk,co,ch),h),cc,ci);cj,i=Q(bs,g,x(d9,c9),i,h);al,j=Q(cg,N,x(da,ca),j,i);ck,bi=Q(ch,O,x(db,cb),bi,j);ar,l=Q(c9,R,X(bp,bt,bk),l,bi);cs,p=Q(ca,f,X(cn,c8,bw),p,l);at,q=Q(cb,T,x(dc,c0),q,p);ct,s=Q(bk,U,X(br,cp,c1),s,q);au,bj=Q(bw,V,X(c2,bv,bp),bj,s);cu,t=Q(c0,a0,X(c3,bq,cn),t,bj);av,c=Q(c1,J,X(c4,c5,cd),c,t);cv,u=Q(bp,a1,X(co,cm,br),u,c);aw,v=Q(cn,a2,X(c6,bu,c2),v,u);a3=Z(cd,a3);cw,w=F(Z(x(c7,c3),w),a3,v);ax,y=Q(br,a4,x(dd,c4),y,w);cx,A=Q(c2,a5,X(bt,bs,co),A,y);ay,B=Q(c3,a6,x(de,c6),B,A);cy,D=Q(c4,a7,x(df,c7),D,B);bn,E=Q(co,a8,X(cp,c9,ce),E,D);az,H=Q(c6,a9,X(bv,ca,bt),H,E);aa=Z(c7,aa);am=x(Y(X(bq,cb,c8),am),aa);cz=x(am,H);ab=Z(ce,ab);ac=Z(bt,ac);bz=G(Y(X(cm,bw,cp),bz),ac,x(a(x(Y(x(d8,cf),d),ab),x(ab,x(W(am,aa,H),aa))),ab));ad=Z(c8,ad);an=G(Y(X(bu,c0,bv),an),ad,bz);ae=Z(cf,ae);b0,I=F(Z(x(c1,bq),I),ae,an);d0,b=Q(cp,af,X(b3,bp,c5),b,I);ag=Z(bv,ag);ap=x(Y(X(bs,cn,cm),ap),ag);b1=x(ap,b);ah=Z(bq,ah);aq=G(Y(x(d4,bu),aq),ah,x(W(ap,ag,b),ag));d1,M=Q(c5,ai,d5,M,aq);aj=Z(cm,aj);e=x(Y(d6,e),aj);b2=x(e,M);bm=x(x(Y(d7,bm),Z(bu,bo)),x(W(e,aj,M),aj));d2=r(r(r(r(cl,ak),cj),al),ck)
 S(o,0,cl);S(o,1,ak);S(o,2,cj);S(o,3,al);S(o,4,ck);S(o,5,ar);S(o,6,cs);S(o,7,at);S(o,8,ct);S(o,9,au);S(o,10,cu);S(o,11,av);S(o,12,cv);S(o,13,aw);S(o,14,cw);S(o,15,ax);S(o,16,cx);S(o,17,ay);S(o,18,cy);S(o,19,bn);S(o,20,az);S(o,21,cz);S(o,22,b0);S(o,23,d0);S(o,24,b1);S(o,25,d1);S(o,26,b2);S(o,27,bm)
 return d2
def _cm(m,cv):
 L,a_,s_=m.ld,m.a3,m.s3;c0,c1,c2,c3,c4,c5,c6,c7=L(cv,0),L(cv,1),L(cv,2),L(cv,3),L(cv,4),L(cv,5),L(cv,6),L(cv,7);t2=a_(m.S0(c0),m.MJ(c0,c1,c2))
 eb=s_(c3,t2);k0=s_(s_(s_(s_(s_(0,t2),c7),m.S1(c4)),m.CH(c4,c5,c6)),L(_0,0));c6k=a_(c6,L(_0,1))
 cw=a_(s_(s_(s_(s_(G16,W2_),TC),k0),0),c6k);ca=s_(c6k,cw);return cw,eb,c0,c1,c4,c5,ca,s_(TC,ca)
def scr_cw9_m(m,w):
 if m.jz(m.a(w,1)):return 0
 i=0
 while m.jlt(i,3):
  n=m.a(m.vsr(w,m.ld(_S,i)),15)
  if m.jlt(n,6)or m.jge(n,10):return 0
  i=m.ic(i)
 return 1
def _f9t(m,w):
 a,r,x,fr,fl=m.a,m.r,m.x,m.fsr,m.fsl;t0=x(a(fr(w,12),1),1);t1=a(fr(w,23),1);t2=a(fr(w,27),1);t3=x(a(x(fr(w,1),fr(w,29)),1),1)
 c3=x(x(t0,t2),t3);c9=t3;c6=x(x(t0,t1),t3);c0=x(t0,t3);return c3,c9,c6,c0,r(r(fl(c3,13),fl(c9,19)),r(fl(c6,26),fl(c0,30)))
def kw_m(m,cv,a0,a1,a2,a3,A_,E_,W_):
 L,S,A,B,T,I,s_=m.ld,m.st,m.ad,m.sb,m.jlt,m.ic,m.s3;j=0
 while T(j,4):S(A_,j,L(cv,B(3,j)));S(E_,j,L(cv,B(7,j)));S(A_,A(j,8),L(_4,j));S(E_,A(j,12),L(_5,j));S(W_,A(j,12),L(_6,j));j=I(j)
 S(A_,4,a0);S(A_,5,a1);S(A_,6,a2);S(A_,7,a3);r=0
 while T(r,12):
  ar=L(A_,r);er=L(E_,r);e1=L(E_,I(r));e2=L(E_,A(r,2));e3=L(E_,A(r,3))
  if T(r,8):a3_=L(A_,A(r,3));t1=s_(s_(L(A_,A(r,4)),m.S0(a3_)),m.MJ(a3_,L(A_,A(r,2)),L(A_,I(r))));S(E_,A(r,4),m.a3(ar,t1))
  else:t1=s_(L(E_,A(r,4)),ar)
  S(W_,r,s_(s_(s_(s_(t1,er),m.S1(e3)),m.CH(e3,e2,e1)),L(_0,r)));r=I(r)
def _ew(m,W_):return m.a3(m.a3(m.a3(m.ld(W_,1),m.s0(m.ld(W_,2))),m.ld(W_,10)),m.s1(m.ld(W_,15)))
class P:WIN=1<<25
DPB,MS,CP,D_,QC,QF,WH,SC,CMP1,ME,GATE,DS=5,384,128,32768,640,384,512,1,6,24,3072,4096
TABLE_WORDS=18432
def _slot6(m,mk):
 if m.jnz(m.a(mk,L3)):return 0 if m.jnz(m.a(mk,1<<41))else(42 if m.jnz(m.a(mk,1<<83))else 84)
 return 126 if m.jnz(m.a(mk,1<<167))else(168 if m.jnz(m.a(mk,1<<209))else 210)
WMAX_CAP=(240000000,440000000,15000000,4000)
gw=(64,1536,64,2);gf=(1024,280000,512,0);g8=g1=g7=g9=(32000,80000,4000,0);g2=(60000,180000,12000,0)
g6=gc=(40000,400000,32000,0);g0=(32,256,32,0);gB=g3=g4=(60000,260000,8000,0);gF=(60000,260000,12000,4);gl=(0,256,0,0)
class CStop(Exception):pass
class GFStop(Exception):pass
def _bm(m,a,v,n,o):
 j=0
 while m.jlt(j,n):m.st(a,m.ad(o,j),m.sb(0,m.a(m.vsr(v,j),1)));j=m.ic(j)
class Attack:
 def __init__(s,win=P.WIN,oracle=None,check=0,k4=1,screen=None,wmax=None,dm=None):
  s.X_,s.p,s.n,s.N,s.K_,s.W,s.O=wmax,(SC if screen is None else screen),k4,win,check,TABLE_WORDS,oracle;m=s.m=Mach();Z=(dm if dm is not None else m).za
  s._o=(m.a,m.r,m.x,m.n,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jge,m.jeq,m.jne,m.ic);s._s=(m.fsl,m.fsr,m.vsl,m.vsr,m.vrl,m.vrr,m.frl)
  s.P,s.S,s.T,s.d,s.K=Z(NB),Z(NB),Z(NB),0,Z(161);s.Z,s.Q,s.L,s.H,s.b,s.fs=Z(s.W),Z(QC),Z(256),Z(WH),Z(128),Z(128)
  s.j,s.h,s.M,s.cv,s.wm,s.w2=Z(DS>>2),Z(DS>>8),Z(16),Z(8),Z(16),Z(16);s._A,s._E,s.ma,s.mb,s.y,s._b,s._1,s._2=Z(12),Z(16),Z(4),Z(4),Z(32),Z(18),Z(22),Z(4)
  s.D,s.R,s.X,s.B,s.U,s.Y,s.V,s.F=Z(4),Z(8),Z(8),Z(56),Z(32),Z(32),Z(96),Z(8);s.C9,s.st=TC|(1<<64),([0,0,0,0,0,0,0] if check else None)
  s.g,s.G,s.C,s.u,s.wo=None,(0,0,0,0),"",0,(0,0,0,0);s.f=s.J=0
 def reset_window(s,dm,wmax=None):
  if wmax is not None:s.X_=wmax
  _z(dm,s.F,6);s.m.clr();s.u=s.f=0;s.g=None
 def ws(s,cv=None):
  m=s.m;a,r,x,_,A,B,L,S,z,N,T,G,_,_,I=s._o;D,k,_,u,_,_,_=s._s;c=m.a3;l,d,b=s.M,s.cv,s.K;s.k=f=0;q=1 if cv is not None else 0
  while 1:
   s.cap(gw,"w")
   if z(q):
    E=m.rnd256(s.O);F=m.rnd256(s.O);j=0
    while T(j,8):h=D(j,5);S(l,j,a(u(E,h),M));S(l,A(j,8),a(u(F,h),M));j=I(j)
    v=m.h(_1,l)
   else:v=cv;q=0
   j=0
   while T(j,8):S(d,j,L(v,j));j=I(j)
   w,n,o,p,y,e,H,C=_cm(m,d)
   if N(s.p)and z(scr_cw9_m(m,C)):
    f=I(f)
    if G(f,D_):s.k=1;return
    continue
   break
  s.cap(gf,"f");s.w,s.e,s.v,s.l,s.t,s.z,s.C1=w,n,o,p,y,e,H;s.c6,s.c7,s.c8,s.c9,s.c=_f9t(m,C)
  t=x(o,p);g=x(y,e);i=c(c(c(c(w,a(o,p)),r(t,1)),1),a(e,x(g,M)))
  if N(a(g,1)):i=c(i,a(x(n,e),1))
  _bm(m,b,i,32,0);_bm(m,b,n,32,32);_bm(m,b,k(x(t,M),1),31,64);_bm(m,b,k(g,1),31,95);_bm(m,b,k(e,1),31,126)
  S(b,157,B(0,s.c6));S(b,158,B(0,s.c7));S(b,159,B(0,s.c8));S(b,160,B(0,s.c9));_z(m,s.Z,s.W);_z(m,s.Q,QC);_z(m,s.h,16);j=0
  while T(j,256):S(s.L,j,r(NJ0,j));j=I(j)
  j=0
  while T(j,NB):S(s.P,j,L(RI,j));j=I(j)
  s.r=s.i=s.q=s.x=s.A=s.E=s.I=s.J=0;s.a=CP;s._i=256
  if s.K_:s.wo=(m.ob,m.oc,m.ov,m.oh)
 def br(s,c):return s.P if s.m.jz(c)else s.S
 def il(s,c,lo,l,v,nb=20):
  a,_,x,n,_,_,L,S,z,_,T,_,_,_,I=s._o;_,_,_,_,d,e,_=s._s;R=s.br(c);Z=d(v,l)if l is not None else v;b=n(lo);j=0
  while T(j,nb):t=Z if z(j)else e(Z,j);p=L(R,j);S(R,j,x(p,a(x(p,t),lo)));j=I(j)
  while T(j,NB):S(R,j,a(L(R,j),b));j=I(j)
 def ex(s,c,d,a,b):
  m=s.m;R=s.br(c);Z=m.a(m.ld(R,a),b);j=a
  while m.jlt(d,j):j=m.sb(j,1);Z=m.r(m.frl(Z,1),m.a(m.ld(R,j),b))
  return Z
 def kd(s,m,u):
  a,r,x,n,_,_,L,S,z,_,T,_,E,_,I=s._o;i,d,e,j,_,_,_=s._s;p=r(i(m,32),u);h=d(x(m,u),20);c=0
  while 1:
   k=d(h,8);b=a(h,255);l=L(s.h,k);f=d(h,2);g=i(a(h,3),6)
   if z(a(j(l,b),1)):
    if T(s.J,GATE):S(s.j,f,r(a(L(s.j,f),n(e(J6,g))),e(p,g)));S(s.h,k,r(l,e(1,b)));s.J=I(s.J);c=1
    break
   if E(a(j(L(s.j,f),g),J6),p):c=0;break
   h=a(I(h),4095)
  return c
 def k4_eval(s,b,c,u,d,e):s.cap(gB);s.kq(b,c,u,d,e);a=s.m.jge(s.J,GATE);s.cap(gl if a else gc,"F");s.f=1 if a else 0
 def sb(s,y,i,b,k,u=1):
  m=s.m;a=m.ld(y,i)
  if m.jnz(b):
   v=m.x(m.n(a),k)
   if u:k=m.r(a,k)
  else:
   v=m.x(a,k)
   if u:k=m.a(a,k)
  return v,k
 def se(s,y,i,v,a=1):m=s.m;t=m.x(m.ld(y,m.a(m.ad(i,7),31)),m.ld(y,m.sb(i,14)));return m.x(v,m.x(t,m.ld(y,m.ad(i,3))))if a else m.x(v,t)
 def kf(s,m,k2,ac,LM,r0,nd,of,m6,go,a0,a1,w,w9):
  s.cap(gB,"2");a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;g,fr,vl,P,_,_,_=s._s;h,p=m.a3,m.s3;y,Y,Z,b1,r2,o2,b2,b,R=s.y,s.R,s.X,s.B,s.U,s.Y,s.V,s.wm,s.w2;f=0
  while T(f,nd):
   J=L(s.D,f);e=A(of,J);bo=B(g(e,3),e)
   if z(L(Z,e)):rv=h(r0,L(MD1,J));S(Y,e,rv);S(Z,e,1);_u(m,b1,bo,rv,22,7)
   U=k2;c=ac;al=1;i=22
   while T(i,29):
    v,U=s.sb(y,i,L(b1,A(bo,B(i,22))),U);c=r(c,s.se(y,i,v))
    if(E(i,25)or E(i,28))and z(a(n(c),LM)):al=0;break
    i=I(i)
   if z(al):f=I(f);continue
   dm=a(P(m6,g(J,2)),15);d=0
   while T(d,4):
    if z(a(P(dm,d),1)):d=I(d);continue
    l=r(g(e,2),d);t=A(g(l,1),l)
    if z(L(o2,l)):u=h(L(Y,e),L(TD2,d));S(r2,l,u);S(o2,l,1);_u(m,b2,t,u,29,3)
    kk=U;V=c;i=29
    while T(i,32):v,kk=s.sb(y,i,L(b2,A(t,B(i,29))),kk,T(i,31));V=r(V,s.se(y,i,v,0));i=I(i)
    K=a(n(V),LM)
    while N(K):
     s.cap(g3);lo,j=_fk(m,K,7);K=x(K,lo);C=D=0
     while T(D,32):
      if N(a(P(L(y,D),j),1)):C=r(C,vl(1,D))
      D=I(D)
     if s.K_:s.st[4]+=1;assert s0(C)==((C+RM[r2+l])&M)
     F=p(C,w);H=L(WC,0);pU=r(F,H);pV=a(F,H);p9=h(a1,L(WC,1));p0=h(F,L(WC,2))
     w3,w4,w5,w6,w7,w8=L(WC,3),L(WC,4),L(WC,5),L(WC,6),L(WC,7),L(WC,8);gb=g(L(KG,A(go,r(g(J,2),d))),2);k=0
     while T(k,32):
      s.cap(g4);O=_y(m,gb,k);e1=h(O,w3);e0=p(p0,x(w4,a(O,w5)));e9=p(p9,r(a(O,pU),pV))
      if Q(p(p(w6,e9),r(a(e1,w7),a(e0,w8))),w9):k=I(k);continue
      kw_m(m,s.cv,a0,a1,F,O,s._A,s._E,b)
      if Q(L(b,9),w9)or Q(_ew(m,b),W7)or z(m.iF(L(b,10),D10,T10)):k=I(k);continue
      if s.K_:s.st[5]+=1
      o=0
      while T(o,32):
       s.cap(gF,"5");kw_m(m,s.cv,a0,a1,F,_y(m,gb,o),s._A,s._E,b)
       if Q(L(b,9),w9)or Q(_ew(m,b),W7)or z(m.iF(L(b,8),D8,T8)):o=I(o);continue
       q=0
       while T(q,16):S(R,q,h(L(b,q),L(_2,q)));q=I(q)
       W=m.h(s.cv,b);X=m.h(s.cv,R)
       if s.K_:s.st[6]+=1
       eq=1;q=0
       while T(q,8):
        if Q(L(W,q),L(X,q)):eq=0;break
        q=I(q)
       if N(eq):
        q=0
        while T(q,2):H=_p(m,s.M,q);S(s.ma,q,H);S(s.mb,q,H);S(s.ma,A(q,2),_p(m,b,q));S(s.mb,A(q,2),_p(m,R,q));q=I(q)
        s.u=1
       o=I(o)
      break
    d=I(d)
   f=I(f)
 def k2(s,k,a,b,o):
  m=s.m;i=18
  while m.jlt(i,22):v,k=s.sb(s.y,i,m.ld(b,m.sb(i,o)),k);a=m.r(a,s.se(s.y,i,v));i=m.ic(i)
  return k,a
 def kq(s,a0,a1,u,w9,m6):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;g,_,vl,Z,_,_,_=s._s;b=m.s3;y,C,q,M=s.y,s._b,s._1,s._2
  if s.K_:s.st[3]+=KE
  O,c1,c2,c4,c5=L(s.cv,0),L(s.cv,1),L(s.cv,2),L(s.cv,4),L(s.cv,5);f=x(a0,O);J=a(a0,O)
  K=b(b(m.a3(c2,a1),m.S0(a0)),x(J,a(c1,f)));Y=m.a3(a0,s.e)
  w=b(b(b(b(b(b(0,m.S0(a1)),x(J,a(a1,f))),c5),m.S1(K)),m.CH(K,Y,c4)),L(_0,2));_u(m,C,0,w,0,18);l=o=0
  while T(o,4):
   if N(a(Z(m6,g(o,2)),15)):S(s.D,l,o);l=I(l)
   o=I(o)
  d=0
  while T(d,2):
   D=g(d,1);P=b(b(L(KL,D),u),w);R=b(b(L(KL,I(D)),u),w);gA=g(d,4);gB=g(A(d,2),4)
   _u(m,q,0,P,0,22);_u(m,M,0,R,18,4);_z(m,s.X,8);_z(m,s.Y,32);F=A(D,d);h=0
   while T(h,3):
    U=A(F,h);j=L(KB,U);be=L(KB,I(U))
    while T(j,be):
     V=A(g(j,4),g(j,1));t=L(KM,j);p=L(KP,V)
     if N(L(C,0)):S(y,0,n(p));c=p
     else:S(y,0,p);c=0
     i=1
     while T(i,18):
      p=L(KP,A(V,i))
      if N(L(C,i)):
       S(y,i,x(n(p),c))
       if T(i,17):c=r(p,c)
      else:
       S(y,i,x(p,c))
       if T(i,17):c=a(p,c)
      i=I(i)
     H=L(y,0)
     if N(L(q,0)):v=n(H);k=H
     else:v=H;k=0
     S(y,18,x(v,x(L(y,7),L(y,3))));i=1
     while T(i,18):
      v,k=s.sb(y,i,L(q,i),k)
      if T(i,14):S(y,A(i,18),x(v,x(L(y,A(i,7)),L(y,A(i,3)))))
      else:e=s.se(y,i,v);f=e if E(i,14)else r(f,e)
      i=I(i)
     if Q(h,2):
      ka,W=s.k2(k,f,q,0)
      if N(a(n(W),t)):s.kf(m,ka,W,t,P,l,0,m6,gA,a0,a1,w,w9)
     if Q(h,1):
      kb,X=s.k2(k,f,M,18)
      if N(a(n(X),t)):s.kf(m,kb,X,t,R,l,4,m6,gB,a0,a1,w,w9)
     j=I(j)
    h=I(h)
   d=I(d)
 def claw(s,J,K):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,_=s._o;c,h,_,I,_,_,_=s._s;l,i=m.a3,m.s3
  if N(a(J,1)):f,d=K,J
  else:f,d=J,K
  b=r(r(r(r(a(f,0x077FEFFF),c(a(f,1<<12),16)),c(a(f,1<<23),7)),c(a(f,1<<27),4)),c(a(f,2),28))
  F=r(r(r(a(d,0x0BF7DFFF),c(a(d,1<<13),15)),c(a(d,1<<19),10)),c(a(d,1<<26),5))
  u=x(x(x(F,s.c),a(B(0,a(h(d,8),1)),0x44082000)),r(r(c(a(d,1<<2),11),c(a(d,1<<15),4)),c(a(d,1<<9),17)))
  if s.K_:D=(s.w,s.e,s.v,s.l,s.t,s.z);assert b==_ma(f)and u==_mu(d,(s.c6,s.c7,s.c8,s.c9))and _d2(_fs(b,D))==_d2(_fs(u,D))and(b&1)==0 and(u&1)==1
  o=m.s0(u);p=A(A(o,b),s.C1);W9=B(s.C9,p);q=m.s0(a(r(W9,c(A(W9,D9),128)),M3_))
  if Q(i(h(q,128),q),T9):return 0
  if s.K_:s.st[0]+=1
  t=l(b,s.e);H=i(A(A(A(A(s.w,m.S0(b)),m.MJ(b,s.v,s.l)),m.S1(t)),m.CH(t,s.t,s.z)),b)
  v=i(H,i(o,u));k=l(FC,v);w=h(k,22);y=a(I(L(FM,h(w,4)),c(a(w,15),4)),65535)
  if z(y):return 0
  C=l(p,v);g=a(W9,M)
  if s.K_:
   e=_a1(RM[s.cv:s.cv+8],b,u);assert C==e and g==(((CB+k)&M)-e)&M and(k&0x3FFFFF)==FL22
   j=kw(RM[s.cv:s.cv+8],b,e,0,_y(_D,0,0));assert((j[0]+s0(j[1])+g+s1(j[14]))&M)==G16 and j[1]==u and inF(g,D9,T9);s.st[1]+=1
  if N(s.n)and N(s.kd(b,u)):
   s.k4_eval(b,C,u,g,y)
   if N(s.f):raise GFStop
  return 1 if N(s.u)else 0
 def hit(s,l,W):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;b,U,q,F,V,_,_=s._s;i,H=s.Z,s.L
  g=U(A(b(W,4),b(W,1)),13);o=r(a(W,511),512);w=L(i,g);v=L(H,l);c=A(v,s.ip)
  y=b(o,31);p=r(y,b(y,42));d=a(x(w,r(r(p,b(p,84)),b(p,168))),TM);C=a(n(A(d,TM)),TH)
  if N(C):
   J=_slot6(m,C);f=a(F(w,J),J1);K=a(c,NJ0)
   if G(f,K):O=r(b(B(f,K),20),a(v,J0))
   else:S(i,g,x(w,q(x(f,c),J)));O=r(b(B(c,a(f,NJ0)),20),a(f,J0))
   S(s.Q,s.q,O);s.q=I(s.q)
  else:
   M=a(n(w),VM)
   if N(M):S(i,g,r(w,q(r(c,b(o,31)),_slot6(m,b(M,1)))))
   elif G(a(c,ML),ME<<20):
    P=0;t=a(w,J4);u=a(t,ML);k=1;j=42
    while T(k,6):
     e=a(F(w,j),J4);R=a(e,ML)
     if G(u,R):P=j;t=e;u=R
     k=I(k);j=A(j,42)
    if G(a(c,ML),u):S(i,g,x(w,q(x(t,r(c,b(o,31))),P)))
  h=s._i
  if G(h,1<<20):s.o=0;return
  s._i=I(h);S(H,l,B(h,s.ip));D=V(h,l);s.ZI=r(s.ZI,D)if N(s.ZI)else D
 def hg(s,G_,g):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;_,e,_,_,_,c,f=s._s;R=s.br(s.r);s.ZI=0;Z=s.ex(s.r,DPB,NB-1,G_)
  while 1:
   d=G(g,256)
   if d:l=a(g,255);g=e(g,8)
   else:l=g
   s.hit(l,a(c(Z,l),J3))
   if z(d):break
  b=s.ZI;j=0
  while T(j,DPB):t=b if z(j)else c(b,j);S(R,j,r(L(R,j),a(t,G_)));j=I(j)
  Z=x(Z,f(b,251));j=DPB
  while T(j,20):t=Z if E(j,DPB)else c(Z,B(j,DPB));S(R,j,x(L(R,j),a(t,G_)));j=I(j)
 def cl(s,c,l,b,d):
  m=s.m
  if m.jge(m.ld(s.L,l),d):
   if m.jlt(s._i,1<<20):a=s._i;s._i=m.ic(a);m.st(s.L,l,m.r(a,b));s.il(c,m.vsl(1,l),l,a)
   else:s.o=0
 def cs(s):
  m=s.m;_,r,x,n,A,_,_,_,_,N,T,_,E,Q,I=s._o;b=1 if(E(s.i,s.a)and Q(s._i,1<<20))else 0
  if N(b):G_=n(r(s.A,r(s.E,s.I)))
  else:G_=O1;s.A=s.E=s.I=0
  s.I=s.E;s.E=s.A;s.A=0;s.a=A(s.i,CP)
  if T(s.i,MS):return
  a=x(NJ0,m.fsl(s.i,20));c=A(a,MS<<20)
  if N(b):
   while N(G_):d,l=_fk(m,G_,7);G_=x(G_,d);s.cl(s.r,l,a,c)
  else:
   l=0
   while T(l,256):s.cl(s.r,l,a,c);l=I(l)
 def bk(s,a,c):
  m=s.m;L,S=m.ld,m.st;R=s.br(c);j=0
  while m.jlt(j,NB):
   if m.jz(a):S(s.T,j,L(R,j))
   elif m.jeq(a,1):S(R,j,L(s.T,j))
   else:v=L(R,j);S(R,j,L(s.T,j));S(s.T,j,v)
   j=m.ic(j)
 def sw(s,c,d):
  m=s.m;a=s.br(c);b=s.br(d);j=0
  while m.jlt(j,NB):v=m.ld(a,j);m.st(b,j,m.ld(s.T,j));m.st(s.T,j,v);j=m.ic(j)
 def qi(s,c,d,l,v):
  m=s.m;a=m.vrl(J0,l);b=m.vrl(v,l)
  if m.jz(s.qg):s.QW,s.QZ,s.qg=a,b,d
  elif m.jz(m.a(a,s.QW)):s.QW=m.r(s.QW,a);s.QZ=m.r(s.QZ,b);s.qg=m.r(s.qg,d)
  elif m.jz(s.q2):s.w_,s.z_,s.q2=a,b,d
  elif m.jz(m.a(a,s.w_)):s.w_=m.r(s.w_,a);s.z_=m.r(s.z_,b);s.q2=m.r(s.q2,d)
  else:s.il(c,s.qg,None,s.QZ);s.QW,s.QZ,s.qg=s.w_,s.z_,s.q2;s.w_,s.z_,s.q2=a,b,d
 def _step(s,c):s.d=step_syn_fixed(s.m,s.P,s.S,s.K)if s.m.jz(c)else step_syn_fixed(s.m,s.S,s.P,s.K)
 def dr(s,d,EG,c):
  m=s.m;Z=s.ex(d,0,NB-1,EG)
  while 1:
   s.cap(g6);b=m.jge(c,256)
   if b:a=m.a(c,255);c=m.fsr(c,8)
   else:a=c
   if m.jnz(s.claw(m.a(m.vrr(Z,a),J8),m.a(m.vrr(Z,m.ad(a,128)),J8))):s.u=1
   if m.jz(b):break
 def pb(s,G_,W,HL,a,b,c,l):m=s.m;return(m.r(G_,b),m.r(W,c),m.r(HL,m.vsl(l,a)),m.ad(a,8))if m.jnz(G_)else(b,c,l,8)
 def cc(s,d,c,e):
  m=s.m;a=0;j=c
  while m.jlt(j,e):p=m.ld(d,j);b=m.x(p,m.frl(p,128));a=b if m.jeq(j,c)else m.r(a,b);j=m.ic(j)
  return a
 def s2(s,fn=0):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;J,U,Z,_,wl,_,rl=s._s;u,V,W,K=s.H,s.b,s.fs,s.cap;f=s.r
  if z(s.x):
   if Q(fn,2):s.bk(0,f)
   b=o=c=g=0;e=128;_z(m,u,WH);j=0
   while T(j,128):S(V,j,0);S(W,j,L(FS,j));j=I(j)
  else:
   b,o,c,g,e=s.s2s
   if Q(fn,2):
    if E(f,b):s.bk(2,f)
    else:s.sw(f,b)
   else:s.bk(1,b)
  H=h=0;qn=s.q;s.QW=s.QZ=s.qg=s.w_=s.z_=s.q2=0
  while 1:
   K(g1,"3");wi=a(o,WH-1);M=L(u,wi)
   if N(M):
    S(u,wi,0)
    while 1:
     K(g1,"4");q=B(M,1);v=L(V,q);M=U(v,20);p=Z(1,q);s.qi(b,J(p,128),A(q,128),a(v,J0));c=r(c,p)
     if z(M):break
   while 1:
    K(g1,"6")
    if z(h):
     if G(H,qn):break
     h=L(s.Q,H);H=I(H)
    if T(e,1):break
    iB=a(h,J0);iA=a(U(h,20),J0);d=U(h,40);e=B(e,1);q=L(W,e);p=Z(1,q);s.qi(b,p,q,iA)
    if z(d):s.qi(b,J(p,128),A(q,128),iB);c=r(c,p)
    else:lw=a(A(o,d),WH-1);S(V,q,r(iB,J(L(u,lw),20)));S(u,lw,I(q))
    g=I(g);h=0
   if N(s.qg):s.il(b,s.qg,None,s.QZ);s.qg=0
   if N(s.q2):s.il(b,s.q2,None,s.z_);s.q2=0
   if z(g)or(z(h)and z(fn)):break
   s._step(b);b=x(b,1);o=I(o);Rc=s.br(b);cd=a(n(s.cc(Rc,0,CMP1)),c)
   if N(cd):
    t=a(cd,n(s.cc(Rc,CMP1,NB)))
    if N(t):
     O=x(b,1);pp=L(s.br(O),0);op=a(t,x(pp,rl(pp,128)));i=P=w=X=k=y=C=R=0
     while N(t):
      D,l=_fk(m,t,6);t=x(t,D);c=x(c,D);g=B(g,1);S(W,e,l);e=I(e)
      if N(a(op,D)):
       wv=wl(J8,l);Y=r(D,J(D,128));F=r(wv,rl(wv,128))
       if z(i)or z(a(F,P)):i,P,w,X=s.pb(i,P,w,X,Y,F,l)
       elif z(k)or z(a(F,y)):k,y,C,R=s.pb(k,y,C,R,Y,F,l)
       else:s.dr(O,i,w);i,P,w,X=k,y,C,R;k,y,C,R=Y,F,l,8
     if N(i):s.dr(O,i,w)
     if N(k):s.dr(O,k,C)
  K(g7)
  if N(g):
   s.x=1;s.s2s=(b,o,c,g,e)
   if E(b,f):s.bk(2,f)
   else:s.sw(b,f)
  else:
   s.x=0
   if Q(fn,2):s.bk(1,f)
  s.q=0
 def i1(s):
  m=s.m;a,r,x,n,A,_,L,S,z,N,T,G,_,Q,I=s._o;f,w=s.cap,s.pb;s._step(s.r);s.r=x(s.r,1);s.i=I(s.i);F=s.d
  if Q(F,O1):
   i=n(F);s.A=r(s.A,i);s.i2=m.fsl(s.i,20);s.ip=A(s.i2,1<<20);g=y=k=E=c=o=p=B=d=q=t=C=e=u=v=D=0
   while 1:
    h,l=_fk(m,i,7);i=x(i,h);b=m.vrl(J3,l)
    if z(g)or z(a(b,y)):g,y,k,E=w(g,y,k,E,h,b,l)
    elif z(c)or z(a(b,o)):c,o,p,B=w(c,o,p,B,h,b,l)
    elif z(d)or z(a(b,q)):d,q,t,C=w(d,q,t,C,h,b,l)
    elif z(e)or z(a(b,u)):e,u,v,D=w(e,u,v,D,h,b,l)
    else:f(g1);s.hg(g,k);g,y,k,E=c,o,p,B;c,o,p,B=d,q,t,C;d,q,t,C=e,u,v,D;u,e,v,D=b,h,l,8
    if z(i):break
   f(g1);s.hg(g,k)
   if N(c):f(g1);s.hg(c,p)
   if N(d):f(g1);s.hg(d,t)
   if N(e):f(g1);s.hg(e,v)
   H=s.br(s.r);J=s.d;j=20
   while T(j,NB):S(H,j,a(L(H,j),J));j=I(j)
   if G(s.q,QF):s.s2()
  if z(a(s.i,CP-1)):f(g2);s.cs()
 def cap(s,R,k=""):
  m=s.m;w=s.X_
  if w is not None:
   if s.K_ and s.g is not None:
    a,b,c,d=m.ob-s.G[0],m.oc+13-s.G[1],m.ov-s.G[2],m.oh-s.G[3]
    assert a<=s.g[0]and b<=s.g[1]and c<=s.g[2]and d<=s.g[3],(s.C,k,(a,b,c,d),s.g)
   if m.jlt(w[0],m.ad(m.ob,R[0]))or m.jlt(w[2],m.ad(m.ov,R[2]))or m.jlt(w[3],m.ad(m.oh,R[3]))or m.jlt(w[1],m.ad(m.oc,m.ad(R[1],4))):raise CStop
   if s.K_:s.G=(m.ob,m.oc,m.ov,m.oh);s.g=R;s.C=k
 def run_window(s,cv=None,iters=None):
  m=s.m;z,N,T,G=m.jz,m.jnz,m.jlt,m.jge;s.u=0;s.g=None
  try:
   s.ws(cv)
   if N(s.k):return s.st
   s.o=iters if iters else m.fsr(s.N,8)
   while T(s.i,s.o):
    if z(m.a(s.i,15)):s.cap(g8)
    s.i1()
    if N(s.u):break
   if(N(s.q)or N(s.x))and z(s.u):s.cap(g9);s.s2(1)
   if G(s.N,(1<<21)+1)and z(s.u):
    s.o=m.ad(s.o,m.fsr(s.o,2))
    while T(s.i,s.o)and z(s.u):
     if z(m.a(s.i,15)):s.cap(g8)
     s.i1()
    if(N(s.q)or N(s.x))and z(s.u):s.cap(g9);s.s2(2)
   s.cap(g0)
  except(CStop,GFStop):pass
  if s.K_ and s.X_ is not None:assert m.ob<=s.X_[0]and m.oc<=s.X_[1]and m.ov<=s.X_[2]and m.oh<=s.X_[3]
  return s.st
K4_SETUP=_BO;K4_SP=120000000;K4_MEM=32*(TABLE_WORDS+4700+19*K_B)+250000
K4_DRV=80;K4_IP=150000;GB_B,GB_C,GB_V,GB_H=(3260175993348870702792914070055,6114025132567910757634919514947,200388712745055236562531156765,2387492009043389463919981);K4_BW=15206955459627129218933
def k4_drive(oracle,nw=0,win=P.WIN,wmax=None):
 nw=nw or K4_BW;f=WMAX_CAP if wmax is None else wmax;a=Mach();A=Attack(win=win,oracle=oracle,check=0,k4=1,screen=1,wmax=f,dm=a);b=c=d=e=i=0;g,h,j,k=f
 while a.jlt(i,nw):
  if a.jlt(GB_B,a.ad(b,g))or a.jlt(GB_C,a.ad(c,h))or a.jlt(GB_V,a.ad(d,j))or a.jlt(GB_H,a.ad(e,k)):break
  A.reset_window(a,f);A.run_window();m=A.m;b=a.ad(b,m.ob);c=a.ad(c,m.oc);d=a.ad(d,m.ov);e=a.ad(e,m.oh)
  if a.jnz(A.u):return 1,A.ma,A.mb,(b,c,d,e),a.oc
  i=a.ic(i)
 return 0,None,None,(b,c,d,e),a.oc
# KAT HARNESS
_P=CV_PUB
R_,R,en,ib,sp_=random.Random,range,enumerate,int.from_bytes,struct.pack;gb=lambda r,n=32:r.getrandbits(n);r8=lambda r:[gb(r)for _ in R(8)];_D=Mach();_X={};_B=(32000,32016,32032,32038,32054,32070,32086,32102);_q=lambda t:int(t["seed"][:16],16);_r=lambda r,n:r.randrange(n);_b=lambda x:x.bit_length()-1
class Sw:
 def __init__(w,L):w.L=L;w.o=((1<<(64*L))-1)//((1<<64)-1);w.m=M*w.o
 b=lambda w,c:(c&M)*w.o;r=lambda w,r:gb(r,64*w.L)&w.m;n=lambda w,z:((z&w.m)^w.m)+w.o;g=lambda w,x,i:(x>>(64*i))&M
 _r=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^((x>>c)|(x<<(32-c))))&w.m;_s=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^(x>>c))&w.m
 E=lambda w,e:w._r(e,6,11,25);A=lambda w,a:w._r(a,2,13,22);v=lambda w,u:w._s(u,17,19,10);u=lambda w,v:w._s(v,7,18,3)
 def z(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:l=f&-f;o+=[_b(l)>>6];f^=l
  return o
S0,S1,s0,s1,CH,MJ_=_D.S0,_D.S1,lambda x:_D.s0(x)&M,_D.s1,_D.CH,_D.MJ
inF=_D.iF;k2=lambda w:[(a+b)&M for a,b in zip(w,KD)]
def _w(o,v):RM[o:o+len(v)]=v;return o
cn_=lambda c:_cm(_D,_w(32696,c))[:6];kw=lambda c,a,b,d,e:(kw_m(_D,_w(32696,c),a,b,d,e,32704,32716,32732),RM[32732:32748])[1];S_=lambda i:_sd[_so[i]:_so[i]+_sn[i]];_ac=lambda m:[RM[KG+f*16+b]for f in R(4)for b in R(16)if(m>>b)&1]
def tj_(c,w,n=39):
 w=[*w]
 for i in R(16,n):w+=[(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M]
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in R(n):t=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M;A+=[(t+S0(A[r+3])+MJ_(A[r+3],A[r+2],A[r+1]))&M];E+=[(A[r]+t)&M]
 return A,E,w
_fs=lambda x,c:(s0(x)-x)&M if x&1 else(c[0]+S0(x)+MJ_(x,c[2],c[3])+S1((x+c[1])&M)+CH((x+c[1])&M,c[4],c[5])-x)&M;_d2=lambda v:(v&0x3FFFFF)|((v>>3)&0x1C00000)|((v>>4)&0xE000000)
_a1=lambda c,a,u:(lambda e:(u+S0(a)+MJ_(a,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1])&M)((c[3]+a-S0(c[0])-MJ_(c[0],c[1],c[2]))&M)
_h4=lambda a,b,f:(lambda _,__,e,t,v:(lambda q:int((e&R2M)==(E11B&R2M)and inF((W11C-b)&M,D11,T11)and not((q^e)>>30)&1 and((MJ_(TA[0],b,a)-CH(TE[0],e,q))&M)==f and inF((v-a)&M,D10,T10)))((a+t)&M))(*_kv(_D,b))
_ma=lambda z:(z&0x077FEFFF)|((z&(1<<12))<<16)|((z&(1<<23))<<7)|((z&(1<<27))<<4)|((z&2)<<28)
_mu=lambda z,u:(lambda a,b,c,d,q:(z&0x0BF7DFFF)|((z&(1<<13))<<15)|((z&(1<<19))<<10)|((z&(1<<26))<<5)|((((z>>2)&1)^q^a)<<13)|((((z>>15)&1)^q^b)<<19)|((((z>>9)&1)^q^c)<<26)|((q^d)<<30))(*u,(z>>8)&1)
PN={16:_P1[0],17:_P1[1]};M8,M9=_P1[2],_P1[3];_C={18+i:_C1[i*4:i*4+4]for i in R(6)};_E={18+i:_E1[i*4:i*4+4]for i in R(6)};_F={18:10,19:2,20:3,21:0,22:1,23:1}
_L=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0));_KR=0;_f6=lambda h:(RM[FM+(h>>4)]>>((h&15)<<4))&65535
def _ik():
 global _KR,_mx,BA,BE,CA,CE,DT,_la,_ln,_sd,_sn,_so,_a3,_kp,_rd,_kh
 if _KR:return
 _D.p=_SP;f=_id(_D);_la,_ln=_w(32110,RM[f[0]:f[0]+396]),_w(32510,RM[f[1]:f[1]+99]);_sd,_sn,_so=(RM[b:b+n]for b,n in zip(f[2:],(3656,33,33)));_D.p=_SP;_a3=[_y(_D,g<<2,c)for g in R(64)for c in R(32)];_kp=[_kv(_D,_a3[g*32])[0]for g in R(64)];_rd=[0]*1024;j=FC>>22
 for d in R(81):a,b,c,e=d%3,(d//3)%3,(d//9)%3,d//27;_rd[(j+a-1+((b-1)<<1)+((c-1)<<2)+((e-1)<<6))&1023]+=1<<((a==1)+(b==1)+(c==1)+(e==1))
 _kh=[h for h in R(1024)if _f6(h)];_mx=tuple((M_PUB[i]-KD[i])&M for i in R(16));BA,BE,_=tj_(_P,_mx);CA,CE,_=tj_(_P,M_PUB);DT=[(BA[t+4]^CA[t+4],BE[t+4]^CE[t+4])for t in R(39)];_KR=1
_ft=lambda c,w:(lambda x,y:next((t for t in R(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(tj_(c,w),tj_(c,k2(w)))
def _bv(a,b,w):_j(_D,_w(32620,a[16:20]),_w(32624,b[16:20]),_w(32628,w),32644,32664,16,0);return RM[32647:32643:-1]+RM[32667:32663:-1],RM[32648:32652]
def _xd(w):w=[*w];w[1]=(W7-s1(w[15])-w[10]-s0(w[2]))&M;w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M;c,_=_bv(BA,BE,w);a,e,_=tj_(c,w,21);b,f,_=tj_(c,k2(w),21);q=lambda t:(a[t]^b[t],e[t]^f[t])==DT[t-4];return int(q(22))*(1+int(q(23)))
def _mb(a,D,T,b=0):
 o,s=[],0
 while 1:
  if inF(s,D,T)and(not b or((s>>12)&1==0 and(s>>23)&1 and(s>>27)&1 and((s>>1)^(s>>29))&1==0)):o+=[s]
  s=(s-a)&a
  if s==0:return o
def _tr(ED,l,b):
 s,a=next(j<<7 for j in R(3)if b(0,j<<7)),0
 for i in R(32):
  for x,n,p in ED[i][s]:
   if(p>>l)&1 and b(i+1,n):a|=x<<i;s=n;break
 return a
def _dp(u,t):
 L=(1<<len(t))-1;V=[(e,d,b,c)for _,b,c,d,e in(_kv(_D,a)for a in t)];P=[[sum(((w[q]>>b)&1)<<l for l,w in en(V))for q in R(4)]for b in R(32)];F,E=[[0]*384 for _ in R(33)],[[()]*384 for _ in R(32)]
 for s in S_(32):F[32][s]=L
 for i in R(31,-1,-1):
  h,j,m,o,p,r=F[i+1],F[i],*P[i]
  for s in S_(i):
   f,g=0,[]
   for x in(0,1):
    for k in R(_ks(_D,i,s,x,m,o,p,r,L,u,_B,_la,_ln)):
     n=RM[32000+k];q=RM[32016+k]&h[n]
     if q:f|=q;g+=[(x,n,q)]
   j[s]=f;E[i][s]=g
 return F,E
_t1=lambda F,E,l:_tr(E,l,lambda r,s:(F[r][s]>>l)&1)
def _n(F,E,l):
 d=[[0]*384 for _ in R(33)]
 for s in S_(32):d[32][s]=(F[32][s]>>l)&1
 for i in R(31,-1,-1):
  for s in S_(i):
   if(F[i][s]>>l)&1:d[i][s]=sum(d[i+1][n]for _,n,p in E[i][s]if(p>>l)&1)
 return d,d[0][0]+d[0][128]+d[0][256]
def _gp(h,g,o=0):
 k=(h,g,o)
 if k in _X:return _X[k]
 b=(h<<22)|FL22
 if o and h==163:
  F,E=_dp(b,_a3);f=F[0][0]|F[0][128]|F[0][256]
  for q in R(64):
   e=q*32;a=(f>>e)&M
   if a:l=e+_b(a&-a);_X[(163,q,1)]=(_t1(F,E,l),_a3[l])
  return _X[k]
 cs=_a3[g*32:g*32+32];F,E=_dp(b,cs)
 if o:a=F[0][0]|F[0][128]|F[0][256];l=_b(a&-a);_X[k]=(_t1(F,E,l),cs[l])if a else None;return _X[k]
 cc,cd=[],[]
 for l in R(32):d,c=_n(F,E,l);cc+=[c];cd+=[d]
 tg=sum(cc)
 if not tg:_X[k]=(cs,0,None);return _X[k]
 def sp(r_):
  u,l=[_r(r_,tg)],0
  while u[0]>=cc[l]:u[0]-=cc[l];l+=1
  d=cd[l]
  def fn(r,s):
   c=d[r][s]
   if u[0]<c:return 1
   u[0]-=c;return 0
  return _tr(E,l,fn),cs[l]
 _X[k]=(cs,tg,sp);return _X[k]
class _T_:pass
def _cp(s):n=_T_();n.a,n.e,n.w,n.A,n.E,n.W=s.a[:],s.e[:],s.w[:],s.A[:],s.E[:],s.W[:];return n
_wd=lambda s,u:s1(s.W[u-2])-s1(s.w[u-2])+s.W[u-7]-s.w[u-7]+KD[u-16]+s0(s.W[u-15])-s0(s.w[u-15])
_rc=lambda s,i,ax,ex,ay,ey,d:(lambda rx,ry:(-s.a[i-4]+S0(ax)+MJ_(ax,s.a[i-2],s.a[i-3]),rx,ry-rx+d,-s.A[i-4]+S0(ay)+MJ_(ay,s.A[i-2],s.A[i-3])))(s.a[i-4]+s.e[i-4]+S1(ex)+CH(ex,s.e[i-2],s.e[i-3]),s.A[i-4]+s.E[i-4]+S1(ey)+CH(ey,s.E[i-2],s.E[i-3]))
def _sc(s,t):i=t+4;d=_wd(s,t);a,b,c,e=_rc(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return a&M,(b+K[t])&M,c&M,(c+e-a)&M,d&M,e&M
def _sr(s,t,x):a,b,c,_,d,e=_sc(s,t);i=t+4;s.e[i],s.w[t],s.a[i],s.E[i]=x,(x-b)&M,(x+a)&M,(x+c)&M;s.W[t],s.A[i]=(s.w[t]+d)&M,(s.E[i]+e)&M
def _dk(c,D):
 m,v,i,d=c;e=1
 for b in R(32):
  h,f=0,(D>>b)&1
  for a in(0,1):
   if(e>>a)&1:
    for g in(0,1):
     if((m>>b)&1 and g!=(v>>b)&1)or((i>>b)&1 and f^a!=(d>>b)&1):continue
     h|=1<<((g&f)|(g&a)|(f&a))
  e=h
  if not e:return 0
 return 1
_ck=lambda c,x,y:(x&c[0])==c[1]and((x^y)&c[2])==c[3]
def _rk(s,t,xw,ex,ax,yw,ye,ay):
 if not(_ck(_C[t],ax,ay)and _ck(_E[t],ex,ye)and _ck(_E0,xw,yw)):return 0
 if t!=18:return 1
 g=lambda k,r,b:((ax if k==0 else ex)if r==18 else(s.a if k==0 else s.e)[r+4])>>b;return all(((g(a,b,c)^g(d,e,f))&1)==df for a,b,c,d,e,f,df in _L)
_l1=lambda s,t,ex,ax,ye,ay:(lambda d:0 if d else(lambda cx,_,de,cy:_dk(_C[t+1],(de+cy-cx)&M)and _dk(_E[t+1],de&M))(*_rc(s,t+5,ax,ex,ay,ye,d)))(_wd(s,t+1)&M)
def _cd(s,t,nb,sw,r_):
 j,o,c,D,F,p=_sc(s,t)
 if F:return[]
 G,H,_,I=_C[t];J,K,_,L=_E[t];h=t<23;m,r,d,f=sw.m,sw.b,sw.A,sw.E;a,e,A,E=s.a,s.e,s.A,s.E;i=t+4;N,O,P,Q,S,T,U,V,W=map(r,(c,j,D,~J,K,L,G,H,I))
 if h:X,Y,Z,v,f1,w,x,y,z,B=map(r,(A[i-3]+E[i-3]-a[i-3]-e[i-3]+_wd(s,t+1),a[i-3]-A[i-3],e[i-1],e[i-2],E[i-1],E[i-2],a[i-1],a[i-2],A[i-1],A[i-2]))
 n=[]
 for _ in R(nb):
  b=(sw.r(r_)&Q)|S;k=(b+N)&m;g=(b+O)&m;l=(g+P)&m;u=(b^k^T)|((g&U)^V)|(g^l^W)
  if h:du=(X+f(k)+(w^(k&(f1^w)))+sw.n(f(b)+(v^(b&(Z^v)))))&m;u|=(du+d(l)+((l&(z|B))|(z&B))+sw.n(d(g)+((g&(x|y))|(x&y)))+Y)&m
  n+=[sw.g(b,q)for q in sw.z(u)]
 C=0 if t>=22 else(s.W[t-5]-s.w[t-5]+KD[t-14]+s0(s.W[t-13])-s0(s.w[t-13]))&M;return[b for b in n if not C and _rk(s,t,(b-o)&M,b,(b+j)&M,(b-o)&M,(b+c)&M,(b+c+p)&M)and(not h or _l1(s,t,b,(b+j)&M,(b+c)&M,(b+c+p)&M))]
def _s0(c=None):
 s=_T_();s.a,s.e,s.A,s.E=[[0]*43 for _ in R(4)];x=[*_mx]
 if c is not None:x[12:16]=[*c]
 s.w,s.W=x+[0]*23,[(a+b)&M for a,b in zip(x,KD)]+[0]*23;s.a[15:20],s.e[15:20],s.A[15:20],s.E[15:20]=BA[15:20],BE[15:20],CA[15:20],CE[15:20]
 for t in(16,17):_sr(s,t,PN[t])
 return s
_Z={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)}
def _smc(f,d=None,c=100):
 P,a,W=[_s0(d)]*c,0.0,{}
 for t in R(18,24):
  L,n=_Z[t];b=W.setdefault(L,Sw(L));p=[(i<<32)|x for i,q in en(P)for x in _cd(q,t,n,b,f)]
  if not p:return None,None
  a+=math.log2(len(p)/(c*n*L))-_F[t];Q=[]
  for _ in R(c):e=p[_r(f,len(p))];q=_cp(P[e>>32]);_sr(q,t,e&M);Q+=[q]
  P=Q
 return P,a
def _fin(s,E,F,G):
 m,b,n,o,p,r=E.m,E.b,E.A,E.E,E.u,E.v
 if not hasattr(E,"kp"):E.kp=(b(D8),b(D9),[*map(b,K)])
 z,A,B=E.kp;j,l=[*map(b,s.w[:24])]+[0]*15,[*map(b,s.W[:24])]+[0]*15;j[8],j[9],l[8],l[9]=F,G,(F+z)&m,(G+A)&m;u,v=[*map(b,s.a[27:23:-1]+s.e[27:23:-1])],[*map(b,s.A[27:23:-1]+s.E[27:23:-1])]
 for t in R(24,39):
  for w in(j,l):w[t]=(r(w[t-2])+w[t-7]+p(w[t-15])+w[t-16])&m
  k=B[t]
  for q,C in((u,j[t]),(v,l[t])):a,i,c,d,e,f,g,h=q;y=h+o(e)+(g^(e&(f^g)))+k+C;D=n(a)+((a&(i|c))|(i&c));q[:]=[(y+D)&m,a,i,c,(d+y)&m,e,f,g]
 x=0
 for a,i in zip(u,v):x|=a^i
 return E.z(x)
def _vs(s,a,b):
 x=s.w[:];x[8],x[9]=a,b
 for t in R(23,15,-1):x[t-16]=(x[t]-s1(x[t-2])-x[t-7]-s0(x[t-15]))&M
 w=x[:16];c,A=_bv(s.a,s.e,w);return _h(c,w)==_h(c,k2(w)),(A[0]&1)*2+(w[1]&1),c,w,tuple(A)
_orc=lambda sd:(lambda r:lambda:sum(gb(r)<<(32*k)for k in R(8)))(R_(sd))
def _pa(q,t,s=1):
 r=R_(t);A=Attack(1<<16,0,1,1,0);m=[(163,g)for g in R(64)]+([(h,RM[KG+_b(_f6(h)&-_f6(h))])for h in _kh]if s else[])
 for h,g in m:
  j=(h<<22)|FL22;c,i=_gp(h,g,1);assert _h4(c,i,j)==1
  a,b=gb(r)&~1,gb(r);n=kw(q,a,b,c,i);o=(a+cn_(q)[1])&M;k=(q[2]+b-S0(a)-MJ_(a,q[0],q[1]))&M
  p=(-S0(b)-MJ_(b,a,q[0])-q[5]-S1(k)-CH(k,o,q[4])-K[2])&M;e=(_kp[g]+W7+c-s0((c+p)&M))&M;d=[*q];d[6]=(q[6]+n[1]-e)&M;f=kw(d,a,b,c,i);l=(CB+j-b)&M
  assert f[1]==e and _ew(_D,_w(32732,f))==W7 and f[9]==l;A.st[5]=0;_w(A.cv,d);A.w,A.e,A.v,A.l,A.t,A.z=cn_(d);A.kq(a,b,e,l,_f6(h));assert A.st[5]
 return 64,20 if s else 0
_KN=(17938368,26907552,17938368,17938368,27548208,10250496,19483264,39729824,59634832,39984256,39642704,62955816,27731328,10277632,21318560,32017936,21572992,21231440,33904384,15657312);_G={}
def _pi(w,a):
 u,k=_r(a,sum(w)),0
 while u>=w[k]:u-=w[k];k+=1
 return k
def _dg(m):
 k=_pi([_rd[h]*e for h,e in zip(_kh,_KN)],m);h=_kh[k]
 if h not in _G:
  a=_ac(_f6(h));d=[_a3[g*32+c]for g in a for c in R(32)];F,E=_dp((h<<22)|FL22,d);f=F[0][0]|F[0][128]|F[0][256]
  b=[sum(_n(F,E,l)[1]for l in R(j*32,j*32+32)if(f>>l)&1)for j in R(len(a))];assert sum(b)==_KN[k];_G[h]=(a,b)
 a,b=_G[h];g=a[_pi(b,m)];d,_,i=_gp(h,g);return h,g,d,i
_rw=lambda i,o=None:{"trial":i,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o else{})}
_tk=lambda c,W:(lambda a,b:int(a[0][16:20]==BA[16:20]and a[1][16:20]==BE[16:20]and b[0][16:20]==CA[16:20]and b[1][16:20]==CE[16:20]))(tj_(c,W,16),tj_(c,k2(W),16))
def _rt(req):
 _ik();s=int(_h(_P,_mx)==_h(_P,M_PUB))
 b=Mach();stage1_sfs_search(b,_orc(7),1,2);d=b.ob+b.oc+b.ov
 e=Mach();z,y,E,A=stage2_t124_search(e,_w(32620,BA[16:20]),_w(32624,BE[16:20]),_w(32628,CA[16:20]),_w(32632,CE[16:20]),_w(32636,[T124_W[0]^1,*T124_W[1:]]),2,8192,FL22>>10,512);n=e.ob+e.oc+e.ov
 assert s==1 and b.oh==4 and d<=32768 and z==(E11B&R2M)and y>=1 and A>0 and e.oh==0 and _BH==0 and(KN,KC,K_B,KU,KE,K_K)==(64,2048,34,8320,12928,20)and K4_SETUP<=K4_SP and K4_MEM<=(1<<20)
 v=f=j=0;w=(163<<22)|FL22;a,u=0x12345678,0x9abcdef1;k=_a1(_P,a,u)
 for g in R(64):l,m=_gp(163,g,1);v+=_h4(l,m,w);W=kw(_P,a,k,l,m);f+=W[9]==((CB+w-k)&M);j+=_tk(_P,W)
 B,C=_pa(_P,7);x=[]
 for t in req["trials"]:
  i=t["trial"];r=R_(_q(t));o=None
  if i==0:o=dict(sfs_collision=s,stage1_ops=d,stage2_ops=n,stage2_cnt=y,groups=KN,classes=KC,blocks=K_B,unique_pref=KU,kept_fibs=K_K,k4_mem_bytes=K4_MEM,k4_setup=K4_SETUP,sample_valid=v,sample_w9_ok=f,sample_trail=j,planted_64=B,planted_20fib=C)
  elif i<12:
   h=_kh[_r(r,20)];g=r.choice(_ac(_f6(h)));l,m=_gp(h,g)[2](r);c=r8(r);a,u=gb(r)&~1,gb(r)|1;k=_a1(c,a,u);W=kw(c,a,k,l,m);q=cn_(c);p=(c[6]+K[1]-q[0])&M;D=(_fs(a,q)-_fs(u,q))&M
   o=dict(hi=h,group=g,transplant_ok=_tk(c,W),w1_ok=int(W[1]==u),w9_diff_cancel=int((((TC-p)-a-s0(u))&M)==(((CB+((FC+D)&M))-k)&M)))
  x+=[_rw(i,o)]
 return x
def _dc(A):d=set();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.c6,A.c7,A.c8,A.c9)))),o(a,b))[1];return d
_ct=lambda m:(m.ob,m.oc,m.ov,m.oh)
def _rw2(req):
 _ik();y=[]
 for t in req["trials"]:
  i=t["trial"];s=_q(t);o=None
  if i<=1:
   w=1<<(18+i);A=Attack(w,_orc(s),1,1,1,WMAX_CAP,Mach());S=[];D=_dc(A)
   if i:
    co,eo,rm=A.cap,A.k4_eval,[0]*4
    def cp(q,k=""):
     x=co(q,k);c=_ct(A.m)
     for j in R(4):rm[j]=max(rm[j],c[j]+q[j])
     return x
    A.cap=cp;A.k4_eval=lambda a0,a1,u,w9,m6:(lambda x:(S.append((a0,u,tuple(rm))),x)[1])(eo(a0,a1,u,w9,m6))
   A.run_window();b,m=A.st,A.m;o=dict(distinct_claws=len(D),passed_f9=b[0],kept_f9=b[1],k4_lanes=b[3],k4_surv=b[4],k4_w17=b[6],ob=m.ob,oc=m.oc,ov=m.ov,oh=m.oh,gates=m.gates())
   if i==0:
    f=RM[A.cv:A.cv+8];O=Attack(w,_orc(s),1,0,1,WMAX_CAP,Mach());B=_dc(O);O.run_window();assert(B,O.st[0],O.st[1])==(D,b[0],b[1])
    _,_,_,h,d=k4_drive(_orc(s),1,1<<14,WMAX_CAP);assert d<=K4_IP+2*K4_DRV and all(v>0 for v in h);z,_=_pa(f,s,0);assert z==64;o.update(off_j_ok=1,drive_ok=1,drive_oc=d,planted_64=z)
   else:
    W=tuple(max(S[len(S)//2][2][k]if S else 0,A.wo[k]+(400000 if k<3 else 10))for k in R(4));C=Attack(w,_orc(s),0,1,1,W,Mach());CL=[];co_=C.k4_eval
    C.k4_eval=lambda a0,a1,u,w9,m6,o=co_,q=CL:(q.append((a0,u)),o(a0,a1,u,w9,m6))[1];C.run_window()
    assert all(v<=W[k]for k,v in en(_ct(C.m)))and CL==[(a,u)for a,u,p in S if all(p[k]<=W[k]for k in R(4))];o.update(stamp_claws=len(S),stamp_kept=len(CL),stamp_ok=1)
  elif i==2:r=R_(s);o=dict(f8_n=256,f8_hits=sum(inF(kw(r8(r),gb(r)&~1,gb(r),*q(r))[8],D8,T8)for _ in R(2)for q in(_dg(r)[3],)for _ in R(128)))
  elif i==3:
   r=R_(s);_,g,_,q=_dg(r);E=_kp[g];F=gb(r);l,n,co=set(),set(),0
   while len(n)<512:
    e=q(r)[0]
    if e not in n:n.add(e);g=(s0((e+F)&M)-e-E)&M;co+=g in l;l.add(g)
   o=dict(eqg_n=512,eqg_uniq=len(l),eqg_co=co)
  y+=[_rw(i,o)]
 return y
def _rm(req):
 _ik();e=req["experiment_id"];p8,f,i=_mb(M8,D8,T8),_mb(M9,D9,T9,1),_mb(M9,D9,T9,0);sw=Sw(2048);n8,n9=sw.b(~M8),sw.b(~M9);pk=lambda v:ib(sp_("<2048Q",*v),"little")
 s0_=req["trials"][0]["seed"];Pk,l2=_smc(R_(f"{e}|smc|{s0_}"),T124_W);assert Pk is not None;s=R_(f"{e}|grp|{s0_}");w,D,cs,sp=_dg(s);E,F,_,j=_dg(s);fb=(w<<22)|FL22
 def arm(B,C,A):
  r=R_(f"{e}|{B}|{s0_}");k=m=n=o=p=0;q=hashlib.sha256();s=[]
  for b in R(100):
   a=_cp(Pk[b])
   if A:h,i=sp(r);v=kw([0]*8,0,0,h,i);a.w[10:12]=v[10:12];a.W[10:12]=[(v[10]+D10)&M,(v[11]+D11)&M]
   else:a.w[12:16]=_mx[12:16];a.W[12:16]=M_PUB[12:16]
   t=pk(r.choices(p8,k=2048))|(sw.r(r)&n8);u=pk(r.choices(C,k=2048))|(sw.r(r)&n9)
   for l in _fin(a,sw,t,u):
    y,z,c,f,g=_vs(a,sw.g(t,l),sw.g(u,l));assert y;k+=1;m+=z==1;q.update(sp_("<24I",*(c+f)))
    if A:
     assert g[2]==h and g[3]==i and kw(c,*g)==f and _ft(c,f)==39;s+=[c]
     for j in cs:
      if j!=i and _h4(h,j,fb):
       n+=1;w=kw(c,g[0],g[1],h,j)
       if inF(w[8],D8,T8):
        o+=1;d=_ft(c,w);assert d>=18
        if d>19:x=(j-i)&M;assert((s0((f[3]+x)&M)-s0(f[3])-x)&M)!=0;p+=1
  return k,m,n,o,p,ib(q.digest()[:6],"big"),s
 x,k,mt,m8,t9,m,hc=arm("k",f,1);a=[0]*4
 for n,cv in en(hc):
  for g in(0,1):
   r=R_(f"{e}|xc|{s0_}|{n}|{g}");G=r8(r)if g else cv
   for _ in R(32):q,b3=j(r);W9=r.choice(f)|(gb(r)&~M9);z=(kw(cv,0,0,q,b3)[9]-W9)&M;H=r.choice(p8)|(gb(r)&~M8);A=kw(cv,0,z,q,b3)[8];d=_xd(kw(G,(A-((H&~1)|(A&1)))&M,z,q,b3));a[g]+=d>0;a[g+2]+=d>1
 u=lambda h:{"log2_tail":round(l2+math.log2(h/204800),6)}if h else{};c=round(l2,6)
 B=dict(hi=w,group=D,hits=x,cls01=k,mates=mt,mates_f8=m8,through19=t9,xc_n=32*len(hc),xa18=a[0],xu18=a[1],xa20=a[2],xu20=a[3],l2=c,digest48=m,**u(x))
 y,o,_,_,_,p,_=arm("p",i,0);C=dict(xc_hi=E,xc_group=F,hits=y,cls01=o,l2=c,digest48=p,**u(y))
 return[_rw(t["trial"],B if t["trial"]==0 else C if t["trial"]==1 else None)for t in req["trials"]]
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"]
 rows=_rt(req)if eid=="r39-transplant-claw" else _rw2(req)if eid=="r39k4-window-small" else _rm(req)if eid[:9]=="r39-mate-"else None
 if rows is None:raise SystemExit(eid)
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()