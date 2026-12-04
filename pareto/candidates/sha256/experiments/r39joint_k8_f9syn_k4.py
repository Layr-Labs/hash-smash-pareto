import sys,json,math,random,struct,hashlib
R,E_,_Q=range,enumerate,None
M=0xFFFFFFFF;O1=(1<<256)-1;N1=(1<<16)-1;J0,J2,J3,J8,J1,J4,ML=0xFFFFF,(1<<22)-1,8388607,0xFFFFFFF,0x7FFFFFFF,0x1FFFFFFFFFF,2047<<20;J6=(1<<64)-1;N0=J6^J0
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,961987163,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,310598401,607225278,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0xfc19dc6,604807628,770255983,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x6ca6351,338241895,666307205,773529912,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,528734635,0x5be0cd19)
CV_PUB=(958857272,0x48b1db34,710078035,0x3ccebf95,0xc46e14c,468090574,0xc419180a,0xd107377e)
M_PUB=(0xe3da7e02,3300053,0xac6246b3,0x86b50b22,0xe958b1fe,626885407,0xef60aa41,863036707,0xf7793b56,5238984,4681481,485413692,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c)
_b=1<<30;KD=(0,)*8+(_b,0xf7801000,3<<30,0x601dcd4,0xffefe800,0,0,0)
TA=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9);TE=(0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4);TW=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
FC,EB1,K4C,MV=9246644,369631745,0xe044c9da,440401920;F2=FC&J2;NB=28;EN_MIN=30000000
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_S_CW9=(8,19,23);_TM=(N1,0xFF00FF,0xF0F0F0F,858993459,0x55555555);_TS=(16,8,4,2,1)
_rq=lambda v,a,b,c,k=0:(((v|(v<<32))>>a)^((v|(v<<32))>>b)^((v if k else(v|(v<<32)))>>c))&M
def _h(cv,w16):
 w=[*w16]+[0]*23
 for i in R(16,39):w[i]=(w[i-16]+_rq(w[i-15],7,18,3,1)+w[i-7]+_rq(w[i-2],17,19,10,1))&M
 a,b,c,d,e,f,g,h=cv
 for r in R(39):j=(h+_rq(e,6,11,25)+((e&f)^((~e)&g&M))+K[r]+w[r])&M;k=(_rq(a,2,13,22)+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+j)&M,c,b,a,(j+k)&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
RM=[0]*23600;_SP=0;_Z18=(0,)*18;_Z28=(0,)*28;_Z161=(0,)*161
_E0=(0,0,M,0);_U0=(_b,_b,M,_b);_C1=_U0+_E0*5
_E1=(0x80839d01,131072,M,0,524320,524288,M,524320,50397184,50397184,M,50397184)+_E0+_U0+(_b,0,M,0)
_P1=(0x9776869e,0x771adf7e,0xCC19E60C,0xF9983C0F)
_D1=(19<<22,692683787,0x40040020,268828960,0x44c20000,708614920,0,1<<28,83951616,0,256,0x80829c01)
_T1=(0x87ff000,50397184,0x87ff000,0xe000be60,536919648)
_ROM=(*K,*IV,*KD,*M_PUB,*TA,*TE,*TW,*_CA,*_CB,*_CC,*_S_CW9,*_TM,*_TS,*_C1,*_E1,*_P1,*_D1,*_T1)
class Mach:
 __slots__="c0 c1 c2 c3 c4 c5 c6 c7 c8 c9 cA cB cC cD cE cF cG cH z b p".split()
 def __init__(s,sp=_Q):s.K();s.z=s.b=0;s.p=_SP if sp is _Q else sp
 def K(s):s.c0=s.c1=s.c2=s.c3=s.c4=s.c5=s.c6=s.c7=s.c8=s.c9=s.cA=s.cB=s.cC=s.cD=s.cE=s.cF=s.cG=s.cH=0
 def x(s,a,b):s.c9+=1;return a^b
 def a(s,a,b):s.c9+=1;return a&b
 def r(s,a,b):s.c9+=1;return a|b
 def n(s,a):return a^O1
 def A(s,a,b):s.cA+=1;return(a+b)&O1
 def B(s,a,b):s.cA+=1;return(a-b)&O1
 def I(s,a):s.cA+=1;return(a+1)&O1
 def L(s,a,k):return(a<<k)&O1
 def R(s,a,k):return a>>k
 def F(s,a,k):return((a<<k)|(a>>(256-k)))&O1
 def S(s,c,t,f):s.cD+=1;return t if(c&1)else f
 def V(s,a,k):s.cF+=1;return(a<<k)&O1
 def W(s,a,k):s.cF+=1;return a>>k
 def U(s,a,k):s.cF+=1;k&=255;return((a<<k)|(a>>(256-k)))&O1
 def C(s,a):s.cE+=1;return(a&-a).bit_length()-1 if a else 256
 def z0(s,a):s.cB+=1;s.cG+=1;return not a
 def nz(s,a):s.cB+=1;s.cG+=1;return a
 def eq(s,a,b):s.cB+=1;s.cG+=1;return a==b
 def nq(s,a,b):s.cB+=1;s.cG+=1;return a!=b
 def ge(s,a,b):s.cC+=1;s.cG+=1;return a>=b
 def lt(s,a,b):s.cC+=1;s.cG+=1;return a<b
 def a1(s,a,b):s.c0+=1;return(a+b)&N1
 def b1(s,a,b):s.c0+=1;return(a-b)&N1
 def i1(s,a):s.c0+=1;return(a+1)&N1
 def l1(s,a,b):s.c1+=1;s.cG+=1;return(a&N1)<(b&N1)
 def g1(s,a,b):s.c1+=1;s.cG+=1;return(a&N1)>=(b&N1)
 def d(s,a,i,R=RM):s.c0+=1;s.c1+=1;s.c2+=1;q=(a+i)&N1;return R[min(q,23599)]
 def t(s,a,i,v,R=RM):s.c0+=1;s.c1+=1;s.c2+=1;q=(a+i)&N1;R[min(q,23599)]=v
 def a3(s,a,b):s.c3+=1;return(a+b)&M
 def s3(s,a,b):s.c3+=1;return(a-b)&M
 def i3(s,a):s.c3+=1;return(a+1)&M
 def n3(s,a,b):s.c4+=1;return(a&b)&M
 def o3(s,a,b):s.c4+=1;return(a|b)&M
 def k3(s,a,b):s.c4+=1;return(a^b)&M
 def z3(s,a):s.c5+=1;s.cG+=1;return not a&M
 def j3(s,a):s.c5+=1;s.cG+=1;return a&M
 def e3(s,a,b):s.c5+=1;s.cG+=1;return(a&M)==(b&M)
 def q3(s,a,b):s.c5+=1;s.cG+=1;return(a&M)!=(b&M)
 def l3(s,a,b):s.c6+=1;s.cG+=1;return(a&M)<(b&M)
 def g3(s,a,b):s.c6+=1;s.cG+=1;return(a&M)>=(b&M)
 def o_(s,a,b):s.c6+=1;return(a&M)<(b&M)
 def a6(s,a,b):s.c7+=1;return(a+b)&J6
 def s6(s,a,b):s.c7+=1;return(a-b)&J6
 def u6(s,a,k):s.c8+=1;return((a&J6)<<(k&63))&J6
 def v6(s,a,k):s.c8+=1;return(a&J6)>>(k&63)
 def Q(s,orc):return orc()
 def h(s,c,w):
  s.cH+=1;o=s.o3(23584,s.b);s.b=s.k3(s.b,8);L,S=s.d,s.t
  for i,v in E_(_h([L(c,j)for j in R(8)],[L(w,j)for j in R(16)])):S(o,i,v)
  return o
 def G(s):return sum(x*y for x,y in zip(s.T(),(74,61,48,154,32,63,125,314,1163,256,1274,511,1021,768,1526,6144,1532,67133)))
 def T(s):return(s.c0,s.c1,s.c2,s.c3,s.c4,s.c5,s.c6,s.c7,s.c8,s.c9,s.cA,s.cB,s.cC,s.cD,s.cE,s.cF,s.cG,s.cH)
 def _r(s,v,a,b,c,k=0):s.c4+=2;return _rq(v&M,a,b,c,k)
 def S0(s,v):return s._r(v,2,13,22)
 def S1(s,v):return s._r(v,6,11,25)
 def s0(s,v):return s._r(v,7,18,3,1)
 def s1(s,v):return s._r(v,17,19,10,1)
 def CH(s,e,f,g):s.c4+=3;e&=M;f&=M;g&=M;return g^(e&(f^g))
 def MJ(s,a,b,c):s.c4+=4;a&=M;b&=M;c&=M;return(a&b)^(c&(a^b))
 def iF(s,w,D,T):return s.e3(s.s3(s.s0(s.a3(w,D)),s.s0(w)),T)
 def iF11(s,w):d=s.s3(s.s0(s.a3(w,D11)),s.s0(w));return s.e3(d,T11A)or s.e3(d,T11B)
 def fa(s,u,v,c):s.c9+=5;t=u^v;return t^c,((t&(v^c))^v)
 def my(s,u,v):s.c9+=3;return v^(s.z&(u^v))
 def x3(s,u,v,w):s.c9+=2;return u^v^w
 def ax(s,u,v,w):s.c9+=2;return u&(v^w)
 def mn(s,u,v,w):s.c9+=3;return u^(((u^v)^O1)&w)
 def an(s,u,v):s.c9+=1;return(u^O1)&v
 def O(s):return s.a,s.r,s.x,s.A,s.B,s.d,s.t,s.z0,s.nz,s.lt,s.ge,s.eq,s.I,s.V,s.W,s.L,s.R
 def Z(s,n):
  b=s.p;s.p=s.a1(s.p,n)
  if s.l1(23500,s.p):raise MemoryError
  _z(s,b,n);return b
def _z(m,a,n):
 j=0
 while m.l1(j,n):m.t(a,j,0);j=m.i1(j)
def L6(m,v,l):S,F=m.S,m.F;x=m.u6(v,m.n3(l,31));x=S(m.R(l,5),F(x,32),x);x=S(m.R(l,6),F(x,64),x);return S(m.R(l,7),F(x,128),x)
def R6(m,Z,l):S,F=m.S,m.F;x=S(m.R(l,7),F(Z,128),Z);x=S(m.R(l,6),F(x,192),x);x=S(m.R(l,5),F(x,224),x);return m.v6(x,m.n3(l,31))
def Sl(m,v,k):S,F=m.S,m.L;x=S(k,F(v,42),v);x=S(m.R(k,1),F(x,84),x);return S(m.R(k,2),F(x,168),x)
def Sr(m,w,k):S,F=m.S,m.R;x=S(k,F(w,42),w);x=S(m.R(k,1),F(x,84),x);return S(m.R(k,2),F(x,168),x)
def _p(m,s,q):
 w=t=0
 while m.lt(t,8):w=m.r(w,m.V(m.d(s,m.r(m.L(q,3),t)),m.L(t,5)));t=m.I(t)
 return w
def _y(m,g,k):return m.a(m.W(m.d(KQ,g),m.L(k,5)),M)
def _m(m,a,b):
 r=0
 while m.nz(b):
  if m.nz(m.a(b,1)):r=m.A(r,a)
  a=m.L(a,1);b=m.R(b,1)
 return r
def is_(m,a,n):
 L,S,B,T,I=m.d,m.t,m.B,m.lt,m.I;i=1
 while T(i,n):
  v=L(a,i);j=B(i,1)
  while T(j,n)and T(v,L(a,j)):S(a,I(j),L(a,j));j=B(j,1)
  S(a,I(j),v);i=I(i)
def ui(m,a,n,v):
 q=0
 while m.lt(q,n):
  if m.eq(m.d(a,q),v):return q,n
  q=m.I(q)
 m.t(a,n,v);return n,m.I(n)
def r2_(m,v):v=m.r(v,m.L(v,32));v=m.r(v,m.L(v,64));return m.r(v,m.L(v,128))
def kv(m,f):L,e,a=m.d,m.a3,m.s3;c=e(f,C11);b=a(C0_,m.MJ(L(79,1),L(79,0),f));d=a(a(a(a(e(W3_,L(83,2)),L(79,2)),m.S1(L(83,1))),m.CH(L(83,1),L(83,0),c)),L(0,10));return a(b,d),f,c,b,a(a(d,W3_),b)
def ks(m,i,sd,x,K_,T_,A7,E1,L_,fb,B_,LA,LN):
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,C,D,F=m.O();on,op,G,o,p,H,J,u=B_;s=F(sd,7);v=a(sd,127);M=a(v,1);U=a(F(v,1),1);O=a(F(v,2),1);g=B(s,1);P=A(D(s,7),D(i,2));V=A(D(s,5),A(s,i));W=L(LN,V);h=A(P,4);l=L(LN,I(V));k=0
 while T(k,W):S(G,L(LA,A(P,k)),a(C(v,A(3,k)),1));k=I(k)
 Y=L_ if N(x)else 0;Z=X(T_,L_)if N(X(x,M))else T_;mb=r(A7,Y)if N(a(C(L(79,0),i),1))else a(A7,Y);Q=E1 if N(a(C(L(83,0),i),1))else Z;d=X(X(L_,mb),X(Q,L_ if N(X(U,a(C(fb,i),1)))else 0));e=X(K_,L_)if N(X(x,O))else K_;k=0
 while T(k,W):
  j=L(LA,A(P,k))
  if E(L(97,j),i):K=L(G,j);w1=X(1,K)if T(j,2)else(K if E(j,2)else(X(K,g)if T(j,5)else X(1,X(K,g))));d=a(d,e if N(w1)else X(L_,e))
  k=I(k)
 if E(i,30):d=a(d,a(X(L_,e)if N(s)else e,X(X(L_,Z),E1)))
 if E(i,31)and N(s):d=a(d,e if N(g)else X(L_,e))
 if z(d):return 0
 v0=L_ if N(a(x,M))else(T_ if N(r(x,M))else 0);im=X(L_,mb);v1=r(a(im,Q),a(X(im,Q),L_ if N(U)else 0));v2=L_ if N(a(x,O))else(X(L_,K_)if N(r(x,O))else 0);w=7;k=0
 while T(k,l):
  j=L(LA,A(h,k))
  if E(L(91,j),i):w=j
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
def mp(m,j,k,n,i,h):
 a,r,_,A,_,L,S,_,N,T,_,_,I,e,f,c,_=m.O();_z(m,h,c(i,2));l=0
 while T(l,n):
  g=e(1,l);q=0
  while T(q,4):
   u=L(L(j,q),l);b=0
   while T(b,i):
    if N(a(f(u,A(k,b)),1)):d=A(c(b,2),q);S(h,d,r(L(h,d),g))
    b=I(b)
   q=I(q)
  l=I(l)
def _B_(Z):return Z(16),Z(16),Z(6),Z(16),Z(16),Z(16),Z(16),Z(4)
def _c(m,k):
 a,r,A,B,L,S,T,E,I,i,f,j=m.a,m.r,m.A,m.B,m.d,m.t,m.lt,m.eq,m.I,m.V,m.L,m.R;d=m.Z(4);e=b=c=0
 while T(e,3):
  h=a(A(A(k,B(e,1)),A(f(B(b,1),3),f(c,8))),1023);g=j(h,8);S(d,g,r(L(d,g),i(1,a(h,255))));c=I(c)
  if E(c,4):
   c=0;b=I(b)
   if E(b,3):b=0;e=I(e)
 return d
def id_(m):
 a,r,_,A,_,L,S,_,N,T,G,_,I,k,l,b,_=m.O();Z=m.Z;e,d,s=Z(396),Z(99),0
 while T(s,3):
  i=0
  while T(i,33):
   c=j=0
   while T(j,6):
    if N(a(l(L(103,j),s),1))and T(L(91,j),i)and G(L(97,j),i):S(e,A(b(s,7),A(b(i,2),c)),j);c=I(c)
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
def z4(m,n):Z,S=m.Z,m.t;u=Z(4);S(u,0,Z(n));S(u,1,Z(n));S(u,2,Z(n));S(u,3,Z(n));return u
def fp(m,w,s,W,p):
 a,r,X,A,B,L,S,_,_,T,_,E,I,e,k,c,l=m.O();_z(m,W,32);j=0
 while T(j,s):g=a(j,31);S(W,g,r(L(W,g),e(L(w,j),c(l(j,5),5))));j=I(j)
 b=0
 while T(b,5):
  d,o,q=L(117,b),r2_(m,L(112,b)),0
  while T(q,16):h=B(d,1);f=r(c(a(q,m.n(h)),1),a(q,h));i=A(f,d);u,v=L(W,f),L(W,i);t=a(X(k(u,d),v),o);S(W,i,X(v,t));S(W,f,X(u,e(t,d)));q=I(q)
  b=I(b)
 n,j=A(c(p,4),c(p,1)),0
 while T(j,18):S(KP,A(n,j),L(W,j));j=I(j)
 S(KM,p,O1 if E(s,256)else B(e(1,s),1));return I(p)
def q1(m,D):
 a,r,X,A,B,L,S,z,N,T,_,E,I,V,vr,fl,fr=m.O();a_,s_,Z=m.a3,m.s3,m.Z;M1,M2=127<<22,7<<29;LA,LN,SD,SN,SO=D;l=lambda x,k,y:A(fl(x,k),y);global K_B,KU,KE,KF_,KN,KC;uf,ut,Y,e=Z(48),Z(4),z4(m,96),Z(192);av,at,aa,ae=L(Y,0),L(Y,1),L(Y,2),L(Y,3);sp0=m.p;ck,ca,O,nf,nt,n=Z(1536),Z(1536),0,0,0,0
 while 1:
  a3=s_(r(EB1,n),C11)
  if m.iF11(s_(WC1,a3)):
   J,a3_,_,_,_=kv(m,a3)
   if E(a(J,M1),MV):S(ck,O,J);S(ca,O,a3_);_,nf=ui(m,uf,nf,a(J,J2));_,nt=ui(m,ut,nt,a(J,M2));O=I(O)
  n=a(B(n,K4C),K4C)
  if z(n):break
 is_(m,uf,nf);is_(m,ut,nt);k=0
 while T(k,nt):S(KT,k,L(ut,k));k=I(k)
 lk=Z(96);C=Z(8);d=0
 while T(d,nf):
  g=L(uf,d);h=i=0
  while T(i,O):
   if E(a(L(ck,i),J2),g):
    _,v3,v1,v6,v0=kv(m,L(ca,i));key=r(r(a(v0,J2),fl(a(v6,J2),22)),r(fl(a(v3,J2),44),fl(a(v1,J2),66)));q=fo=0
    while T(q,h):
     if E(L(lk,l(d,1,q)),key):fo=1;break
     q=I(q)
    if z(fo):u=l(d,1,h);S(lk,u,key);S(av,u,v0);S(at,u,v6);S(aa,u,v3);S(ae,u,v1);h=I(h)
    if E(h,2):break
   i=I(i)
  j=0
  while T(j,4):
   td=L(KT,j);c2=i=0
   while T(i,O):
    J=L(ck,i)
    if E(a(J,J2),g)and E(a(J,M2),td):S(C,c2,L(ca,i));c2=I(c2)
    i=I(i)
   is_(m,C,8);pw=k=0
   while T(k,8):pw=r(pw,V(L(C,k),fl(k,5)));k=I(k)
   S(e,l(d,2,j),pw);j=I(j)
  d=I(d)
 m.p=sp0;pl,Fc,G,eh,ep=Z(88),Z(384),Z(384),Z(6912),Z(4096);B_=_B_(Z);on,op=B_[0],B_[1];sb,sf,sn,ss,sm,n0,l0,c_,vx,W,fm=Z(24),Z(24),Z(24),Z(160),Z(160),Z(768),Z(16),Z(2),Z(256),Z(32),Z(1024);mp(m,Y,0,96,22,pl);U=B(V(1,96),1);P,o2,s2,q=1,L(SO,22),L(SN,22),0
 while T(q,s2):S(G,L(SD,A(o2,q)),U);q=I(q)
 i=21
 while T(i,22):
  _z(m,Fc,384);bo=fl(i,2);K_,T_,A7,E1=L(pl,bo),L(pl,I(bo)),L(pl,A(bo,2)),L(pl,A(bo,3));oi,ni,rc,q=L(SO,i),L(SN,i),T(i,18),0
  while T(q,ni):
   p=L(SD,A(oi,q));w=h0=h1=x_=0
   while T(x_,2):
    nc_,t=ks(m,i,p,x_,K_,T_,A7,E1,U,FC,B_,LA,LN),0
    while T(t,nc_):
     o=L(on,t);M=a(L(op,t),L(G,o))
     if N(M):
      w=r(w,M)
      if rc:
       if z(x_):S(ep,P,r(fl(M,32),r(o,fl(h0,16))));h0=P
       else:S(ep,P,r(fl(M,32),r(o,fl(h1,16))));h1=P
       P=I(P)
     t=I(t)
    x_=I(x_)
   if N(w):
    S(Fc,p,w)
    if rc:S(eh,A(l(i,8,fl(i,7)),p),r(h0,fl(h1,16)))
   q=I(q)
  q=0
  while T(q,384):S(G,q,L(Fc,q));q=I(q)
  i=B(i,1)
 r0=r(L(G,0),r(L(G,128),L(G,256)));b=F=up=d=0
 while T(d,nf):
  mkf=a(r0,V(3,fl(d,1)))
  if z(mkf):d=I(d);continue
  g=L(uf,d);S(KF,b,g);S(KL,b,a_(a_(g,MV),W7));S(KB,b,F);j=0
  while T(j,4):S(KQ,l(b,2,j),L(e,l(d,2,j)));j=I(j)
  _z(m,fm,1024);Q=s=0
  while T(s,3):
   p=fl(s,7);v0=a(L(G,p),mkf)
   if N(v0):S(ss,Q,p);S(sm,Q,v0);Q=I(Q)
   s=I(s)
  f=0
  if N(Q):S(sb,0,0);S(sf,0,0);S(sn,0,Q);f=1
  while N(f):
   f=B(f,1);K,pf,cn=L(sb,f),L(sf,f),L(sn,f)
   if E(K,18):u=fr(pf,8);S(fm,u,r(L(fm,u),V(1,a(pf,255))));continue
   so,eo=fl(f,3),l(K,8,fl(K,7));S(c_,0,0);S(c_,1,0);q=0
   while T(q,cn):
    p,mk=L(ss,A(so,q)),L(sm,A(so,q));e_=L(eh,A(eo,p));c=0
    while T(c,2):
     pe=a(e_,N1)if z(c)else fr(e_,16);no,lo,v=l(c,8,fl(c,7)),fl(c,3),L(c_,c)
     while N(pe):
      ew=L(ep,pe);M=a(mk,fr(ew,32))
      if N(M):
       o=a(ew,N1);nx=A(no,o);pv=L(n0,nx)
       if z(pv):S(l0,A(lo,v),o);v=I(v)
       S(n0,nx,r(pv,M))
      pe=a(fr(ew,16),N1)
     S(c_,c,v);c=I(c)
    q=I(q)
   c=1
   while T(c,2):
    v=L(c_,c)
    if N(v):
     do,no,lo,q=fl(f,3),l(c,8,fl(c,7)),fl(c,3),0
     while T(q,v):o=L(l0,A(lo,q));nx=A(no,o);S(ss,A(do,q),o);S(sm,A(do,q),L(n0,nx));S(n0,nx,0);q=I(q)
     S(sb,f,I(K));S(sf,f,r(pf,V(1,K))if N(c)else pf);S(sn,f,v);f=I(f)
    c=B(c,1)
  H=wi=0
  while T(wi,1024):
   w=L(fm,wi)
   while N(w):
    K=m.C(w);lo=a(w,B(0,w));S(vx,H,r(fl(wi,8),K));H=I(H);up=I(up);w=X(w,lo)
    if E(H,256):F=fp(m,vx,256,W,F);H=0
   wi=I(wi)
  if N(H):F=fp(m,vx,H,W,F)
  b=I(b);d=I(d)
 S(KB,b,F);KF_,KN,KC,K_B,KU,KE=b,fl(b,2),fl(b,5),F,up,up
def q2(m,D):
 a,r,X,A,B,L,S,z,N,T,G,_,I,C,Q,fl,n=m.O();Z=m.Z;LA,LN,SD,H,SO=D;J=lambda q:A(fl(q,2),A(fl(q,1),q));K=lambda x,k,y:A(fl(x,k),y);global K_K;U,V,lk,hk,hb=z4(m,52),z4(m,16),Z(52),Z(16),Z(16);O=P=f=0
 while T(f,KF_):
  W=0
  while T(W,4):
   g=K(f,2,W);c=0
   while T(c,8):_,v3,v1,v6,v0=kv(m,_y(m,g,c));li,O=ui(m,lk,O,r(r(a(v0,J2),fl(a(v6,J2),22)),r(fl(a(v3,J2),44),fl(a(v1,J2),66))));h,P=ui(m,hk,P,r(r(n(v0,22),fl(n(v6,22),10)),r(fl(n(v3,22),20),fl(n(v1,22),30))));S(L(U,0),li,v0);S(L(U,1),li,v6);S(L(U,2),li,v3);S(L(U,3),li,v1);S(L(V,0),h,v0);S(L(V,1),h,v6);S(L(V,2),h,v3);S(L(V,3),h,v1);S(hb,h,W);c=I(c)
   W=I(W)
  f=I(f)
 Y,ph,Ll,Lh=Z(88),Z(40),B(C(1,O),1),B(C(1,P),1);mp(m,U,0,O,22,Y);mp(m,V,22,P,10,ph);B_=_B_(Z);on,op=B_[0],B_[1];fw,nf,fa,o,W32,s=Z(2688),Z(2688),Z(384),Z(384),r2_(m,1),0
 while T(s,3):
  d=fl(s,7);S(fa,d,1);e=J(d);w=0
  while T(w,7):S(fw,A(e,w),W32);w=I(w)
  s=I(s)
 i=0
 while T(i,22):
  _z(m,o,384);e=fl(i,2);K_,T_,A7,E1=L(Y,e),L(Y,I(e)),L(Y,A(e,2)),L(Y,A(e,3));oi,ni,q=L(SO,i),L(H,i),0
  while T(q,ni):
   d=L(SD,A(oi,q))
   if z(L(fa,d)):q=I(q);continue
   so=J(d);p=0
   while T(p,2):
    nc,t=ks(m,i,d,p,K_,T_,A7,E1,Ll,FC,B_,LA,LN),0
    while T(t,nc):
     ns,b=L(on,t),L(op,t);no=J(ns)
     if z(L(o,ns)):
      S(o,ns,1);w=0
      while T(w,7):S(nf,A(no,w),0);w=I(w)
     while N(b):l=m.C(b);lo=a(b,B(0,b));wi,sh=n(l,3),fl(a(l,7),5);v=a(Q(L(fw,A(so,wi)),sh),M);ix=A(no,wi);S(nf,ix,A(L(nf,ix),C(v,sh)));b=X(b,lo)
     t=I(t)
    p=I(p)
   q=I(q)
  q=0
  while T(q,384):
   ac=L(o,q);S(fa,q,ac)
   if N(ac):
    qo=J(q);w=0
    while T(w,7):S(fw,A(qo,w),L(nf,A(qo,w)));w=I(w)
   q=I(q)
  i=I(i)
 o2,s2=L(SO,22),L(H,22);u=Z(80);q=0
 while T(q,s2):
  d=L(SD,A(o2,q))
  if N(L(fa,d)):
   so=J(d);E=l=0
   while T(l,O):E=A(E,a(Q(L(fw,A(so,n(l,3))),fl(a(l,7),5)),M));l=I(l)
   S(u,q,E)
  q=I(q)
 eh,bx,bm_,bm,bc,k=Z(1600),Z(2200),Z(2200),Z(384),1,0
 while T(k,10):
  i=A(22,k);o1,s1,q=L(SO,I(i)),L(H,I(i)),0
  while T(q,s1):S(bm,L(SD,A(o1,q)),q);q=I(q)
  e=fl(k,2);K_,T_,A7,E1=L(ph,e),L(ph,I(e)),L(ph,A(e,2)),L(ph,A(e,3));oi,ni,F=L(SO,i),L(H,i),0
  while T(F,2):
   kf=K(k,1,F);fb,ho,q=C(F,i),K(kf,6,fl(kf,4)),0
   while T(q,ni):
    d=L(SD,A(oi,q));hd=p=0
    while T(p,2):
     nc,t=ks(m,i,d,p,K_,T_,A7,E1,Lh,fb,B_,LA,LN),0
     while T(t,nc):
      S(bx,bc,r(L(bm,L(on,t)),fl(hd,8)));b=L(op,t);mw=0
      while N(b):l=m.C(b);lo=a(b,B(0,b));mw=r(mw,C(N1,fl(l,4)));b=X(b,lo)
      S(bm_,bc,mw);hd=bc;bc=I(bc);t=I(t)
     p=I(p)
    S(eh,A(ho,q),hd);q=I(q)
   F=I(F)
  k=I(k)
 rc,W1,bw,nb,ba,o=_c(m,n(FC,22)),r2_(m,65537),Z(80),Z(80),Z(80),Z(80);s3=L(H,32);nk=j=0
 while T(j,1024):
  if z(a(Q(L(rc,n(j,8)),a(j,255)),1)):j=I(j);continue
  _z(m,ba,80);q=0
  while T(q,s3):S(ba,q,1);S(bw,q,W1);q=I(q)
  k=9
  while T(k,10):
   _z(m,o,80);ni,F=L(H,A(22,k)),a(Q(j,k),1);kf=K(k,1,F);ho,q=K(kf,6,fl(kf,4)),0
   while T(q,ni):
    ed=L(eh,A(ho,q))
    while N(ed):
     ev=L(bx,ed);ni_=a(ev,255)
     if N(L(ba,ni_)):
      if z(L(o,q)):S(o,q,1);S(nb,q,0)
      S(nb,q,A(L(nb,q),a(L(bw,ni_),L(bm_,ed))))
     ed=n(ev,8)
    q=I(q)
   q=0
   while T(q,80):
    ac=L(o,q);S(ba,q,ac)
    if N(ac):S(bw,q,L(nb,q))
    q=I(q)
   k=B(k,1)
  tt=mk=q=0
  while T(q,s2):
   fc=L(u,q)
   if N(fc)and N(L(ba,q)):
    bv=L(bw,q);l=0
    while T(l,P):
     b_=a(Q(bv,fl(l,4)),N1)
     if N(b_):tt=A(tt,_m(m,fc,b_));mk=r(mk,C(1,L(hb,l)))
     l=I(l)
   q=I(q)
  if G(tt,EN_MIN):wi=n(j,6);S(FM,wi,r(L(FM,wi),C(mk,fl(a(j,63),2))));nk=I(nk)
  j=I(j)
 K_K=nk
def _init_setup():
 m=Mach(191);a,r,X,A,_,L,S,_,N,T,_,_,I,n,B,_,_=m.O();c,b,Z=m.a3,m.s3,m.Z;_z(m,0,23600);g=0
 while T(g,191):S(0,g,_ROM[g]);g=I(g)
 global _SP,D8,D9,D10,D11,T8,T9,T10,T11A,T11B,G16,W7,R2,CB,TC,C11,C0_,WC1,W2_,W3_,WC,RI,FS,TM,TH,VM,_BT,_BH,KT,KF,KQ,KL,KB,KP,KM,FM,V3,V0,V8,B1,S4;D8,D9,D10,D11=L(47,8),L(47,9),L(47,10),L(47,11);T8,T9,T10,T11A,T11B=L(186,0),L(186,1),L(186,2),L(186,3),L(186,4);d=63;t=m.s0;G16=c(c(c(L(d,0),t(L(d,1))),b(L(d,9),D9)),m.s1(L(d,14)));W7=c(c(c(L(d,1),t(L(d,2))),b(L(d,10),D10)),m.s1(L(d,15)));RI,j=Z(NB),0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(B(l,j),1)):w=r(w,n(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 FS=Z(128);i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=VM=k=h=0
 while T(k,6):TM=r(TM,n(1023,A(h,31)));TH=r(TH,n(1,A(h,41)));VM=r(VM,n(1,A(h,40)));h=A(h,42);k=I(k)
 o,e,s,y=L(79,0),L(79,1),L(79,2),L(79,3);f,p,z,C=L(83,0),L(83,1),L(83,2),L(83,3);R2=a(X(p,c(c(b(p,m.S1(f)),m.S1(X(f,D8))),D9)),M);u=b(e,m.S0(o));x=b(b(b(p,e),m.S1(f)),L(0,9));CB=b(x,u);TC=c(CB,FC);C11=b(b(y,m.S0(s)),m.MJ(s,e,o));C0_=b(s,m.S0(e));WC1=b(b(b(b(b(C,y),C11),m.S1(z)),m.CH(z,p,f)),L(0,11));W2_=m.s1(L(87,2));W3_=m.s1(L(87,3));WC=Z(9);S(WC,0,o);S(WC,1,u);S(WC,2,C0_);S(WC,3,C11);S(WC,4,a(e,o));S(WC,5,X(e,o));S(WC,6,x);S(WC,7,f);S(WC,8,X(f,M));KQ,KT,KF,KL,KB,KP,KM,FM=Z(104),Z(4),Z(26),Z(26),Z(27),Z(2340),Z(130),Z(16);_SP=m.p;D=id_(m);q=m.p;q1(m,D);m.p=q;q2(m,D);m.p=_SP;V3,V0,V8,B1,S4=Z(256),Z(256),Z(256),Z(256),Z(8);l=0
 while T(l,256):S(V3,l,m.U(J3,l));S(V0,l,m.U(J0,l));S(V8,l,m.U(J8,l));S(B1,l,n(1,l));l=I(l)
 S(S4,0,0);S(S4,1,0);S(S4,2,1);S(S4,3,2);S(S4,4,0);S(S4,5,3);S(S4,6,4);S(S4,7,5);_SP=m.p;_BT=m.T();_BH=m.cH
_init_setup()
def _j(m,f,g,w,d,c,e,h):
 L,S,A,B,I,b,a=m.d,m.t,m.A,m.B,m.I,m.a3,m.s3;i=0
 while m.lt(i,4):S(d,A(i,e),L(f,i));S(c,A(i,e),L(g,i));i=I(i)
 r=A(e,3)
 while m.ge(r,4):q=L(d,B(r,1));x=b(b(a(L(c,r),L(d,r)),m.S0(q)),m.MJ(q,L(d,B(r,2)),L(d,B(r,3))));S(d,B(r,4),x);y=L(c,B(r,1));S(c,B(r,4),a(a(a(a(a(L(c,r),x),m.S1(y)),m.CH(y,L(c,B(r,2)),L(c,B(r,3)))),L(0,A(B(r,4),h))),L(w,B(r,4))));r=B(r,1)
def _f(m,A,E,w,r,k):L,S,a,i=m.d,m.t,m.a3,m.A;q=L(E,i(r,3));p=L(A,i(r,3));t=a(a(a(a(L(E,r),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(0,i(r,k))),L(w,r));S(E,i(r,4),a(L(A,r),t));S(A,i(r,4),a(t,a(m.S0(p),m.MJ(p,L(A,i(r,2)),L(A,i(r,1))))))
def _N(m,A,E,w,r,k,v):L,a,i=m.d,m.a3,m.A;q=L(E,i(r,3));t=a(a(a(a(L(A,r),L(E,r)),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(0,i(r,k)));m.t(w,r,m.s3(v,t))
def _mk(m,x,y,t,o):L,A=m.d,m.A;return m.eq(m.a(x,L(t,o)),L(t,m.I(o)))and m.eq(m.a(m.x(x,y),L(t,A(o,2))),L(t,A(o,3)))
def _V(m,l,n,f,h,j,k,g):
 d,b,L,S,A,B,T,G,I=m.a3,m.s3,m.d,m.t,m.A,m.B,m.lt,m.ge,m.I;t=23
 while G(t,16):S(f,B(t,16),b(b(b(L(f,t),m.s1(L(f,B(t,2)))),L(f,B(t,7))),m.s0(L(f,B(t,15)))));t=B(t,1)
 _j(m,l,n,f,j,k,16,0);i=0
 while T(i,4):S(g,i,L(j,B(3,i)));S(g,A(i,4),L(k,B(3,i)));i=I(i)
 i=0
 while T(i,16):S(h,i,d(L(f,i),L(47,i)));i=I(i)
 c,e,a,i=m.h(g,f),m.h(g,h),1,0
 while T(i,8):
  if m.nq(L(c,i),L(e,i)):a=0
  i=I(i)
 return a
def stage1_sfs_search(m,H,J,K):
 a,r,X,A,B,L,S,z,N,T,G,E,I,_,p,s,_=m.O();d,Z=m.a3,m.Z;c,e,l,n,b,g,D,F,C=Z(12),Z(12),Z(12),Z(12),Z(24),Z(24),Z(20),Z(20),Z(8);f=0
 while T(f,J):
  x,y=m.Q(H),m.Q(H);i=0
  while T(i,4):h=s(i,5);u=a(p(x,h),M);v=a(p(x,A(h,128)),M);w=a(p(y,h),M);S(c,i,u);S(l,i,X(u,L(174,i)));S(e,i,v);S(n,i,X(v,L(174,A(i,4))));S(b,A(i,12),w);S(g,A(i,12),d(w,L(47,A(i,12))));i=I(i)
  j=0
  while T(j,2):_N(m,c,e,A(b,16),j,16,L(170,j));S(g,A(j,16),L(b,A(j,16)));_f(m,c,e,A(b,16),j,16);_f(m,l,n,A(g,16),j,16);j=I(j)
  if E(X(L(c,4),L(l,4)),L(174,8))and E(X(L(c,5),L(l,5)),L(174,9))and E(X(L(e,4),L(n,4)),L(174,10))and E(X(L(e,5),L(n,5)),L(174,11)):break
  f=I(f)
 f=0
 while T(f,K):
  x,y=m.Q(H),m.Q(H);i=0
  while T(i,4):S(b,A(i,8),a(p(y,s(i,5)),M));i=I(i)
  t=1;i=0
  while T(i,3):
   if z(m.iF(L(b,A(8,i)),L(47,A(8,i)),L(186,i))):t=0
   i=I(i)
  if z(m.iF11(L(b,11))):t=0
  j=0
  while T(j,6):
   k=A(2,j);o=s(j,2);q=A(k,4);v=r(a(p(x,s(j,5)),m.n(L(146,o))),L(146,I(o)));_N(m,c,e,A(b,16),k,16,a(v,M));S(g,A(18,j),L(b,A(18,j)));_f(m,c,e,A(b,16),k,16);_f(m,l,n,A(g,16),k,16)
   if z(_mk(m,L(c,q),L(l,q),122,o))or z(_mk(m,L(e,q),L(n,q),146,o)):t=0
   j=I(j)
  if N(t)and N(_V(m,c,e,b,g,D,F,C)):return 1,C,b,g
  f=I(f)
 return 0,0,0,0
def stage2_id351_search(m,ba,be,ca,ce,w0,orc,nt,ne,nl,mx=10000):
 a,r,X,A,B,L,S,z,_,T,G,E,I,_,vr,fl,fr=m.O();g,b,Z,V,o,p,s=m.a3,m.s3,m.Z,m.S0,m.S1,m.CH,m.MJ;c,h,pa,F,W,w2,H,e=Z(12),Z(8),Z(8),Z(8),Z(4),Z(4),Z(1024),Z(16);C=P=Q=D=U=d=0
 while T(d,nt):
  r0=0 if z(d)else m.Q(orc);j=0
  while T(j,4):v=L(w0,j)if z(d)else a(vr(r0,fl(j,5)),M);S(W,j,v);S(w2,j,g(v,L(47,A(12,j))));j=I(j)
  _j(m,ba,be,W,c,h,4,12);_j(m,ca,ce,w2,pa,F,4,12);l,t,Y,e3,f0,J,f2=L(h,0),L(h,1),L(h,2),L(h,3),L(F,0),L(F,1),L(F,2)
  if z(a(fr(l,30),1))and E(f0,X(l,L(47,8)))and E(J,g(g(b(t,o(l)),o(f0)),L(47,9))):
   n=a(X(t,J),M);pc=k=0
   while T(k,32):pc=A(pc,a(vr(n,k),1));k=I(k)
   if m.nq(pc,8):d=I(d);continue
   tc=b(b(b(f2,Y),b(o(J),o(t))),L(47,10));fo=u=0
   while 1:
    if E(b(p(J,f0,u),p(t,l,u)),tc):C=u;fo=1;break
    u=a(B(u,n),n)
    if z(u):break
   if z(fo):d=I(d);continue
   if G(U,mx):break
   U=I(U);j=3
   while T(j,4):S(c,A(j,4),L(c,j));j=B(j,1)
   j=3
   while T(j,4):q=L(c,A(j,3));S(c,j,g(g(b(L(h,j),L(c,A(j,4))),V(q)),s(q,L(c,A(j,2)),L(c,A(j,1)))));j=B(j,1)
   N,a1,a2,a3=L(c,0),L(c,1),L(c,2),L(c,3);c1=b(b(a3,V(a2)),s(a2,a1,N));wc=b(b(b(b(b(e3,a3),c1),o(Y)),p(Y,t,l)),L(0,11));c0=b(a2,V(a1));K=X(n,M);st=r(a(0x9e3779b9,K),a(K,B(0,K)));w=y=f=i=0
   while T(i,ne):
    x=b(r(f,C),c1)
    if m.iF11(b(wc,x)):
     if z(w):y=x
     w=I(w)
    f=a(A(r(f,n),st),K);i=I(i)
   if T(P,w):
    P=w;v1=g(y,c1);t6=b(c0,s(a1,N,y));_z(m,H,1024);O=a(b(s(N,y,0),p(l,v1,t6)),4193280);l1=A(O,1024);q=f=0
    while T(q,nl):
     fv=a(b(s(N,y,f),p(l,v1,g(f,t6))),J2)
     if G(fv,O)and T(fv,l1):bi=B(fv,O);S(H,bi,I(L(H,bi)))
     f=a(A(f,1727069),J2);q=I(q)
    q=0
    while T(q,1024):
     nv=L(H,q)
     if T(D,nv):D=nv;Q=A(O,q)
     q=I(q)
    j=0
    while T(j,4):S(e,j,L(W,j));S(e,A(j,4),L(c,j));S(e,A(j,8),L(h,j));j=I(j)
    S(e,12,C);S(e,13,n);S(e,14,Q);S(e,15,D)
  d=I(d)
 return C,P,Q,D,e
def step_syn_fixed(m,z,km):
 x,a,r,n,F,Y,X,W,Z,H=m.x,m.a,m.r,m.n,m.fa,m.my,m.x3,m.ax,m.mn,m.an;b,c,h,I,J,v,w,y,d,i,j,A,e,f,B,g,k,l,o,p,C,D,E,q,s,G,t,u=z;m.z=b;o8,od,qa,ql,qs,s2,sb,sm,sx,t8,oe,op,p1,pa,pl,pw,q5,q7,q8,q9,qb,qc,qd,qe,qf,qg,qh,qi,qj,qk,k30,k31,ca,o9,qm,qn,qo,qp,qq,qr,qt,qu,qv,qw,oa,qx,qy,qz,s0,s1,s3,s4,s5,s6,s7,ob,s8,s9,sa,oc,sc,sd,se,sf,sg,sh,si,sj,sk,sl,sn,so,sp,sq,sr,ss,st,su,sv,sw,sy,sz,t0,t1,t2,t3,t4,t5,t6,t7,t9,ta,tb,k93,k94,tc,td,te,tf,tg,of,og,oh,oi,oj,ok,ol,om,on,oo,oq,os,ot,ou,ov,ow,ox,oy,oz,p0,p2,p3,p4,p5,k124,k125,p6,p7,p8,p9,pb,pc,pd,pe,pf,pg,ph,pi,pj,pk,pm,pn,po,pp,pq,pr,ps,pt,pu,pv,px,py,pz,q0,q1,k155,k156,q2,q3,q4,q6=km
 K=X(h,d,q2);U=X(g,d,q3);a2=X(d,i,q4);ao=x(q6,d);a7=x(o9,c);kj=a(o9,c);L,dw=F(h,qm,kj);T,e0=F(I,qn,dw);ak,ee=F(J,qo,e0);al,f1=F(v,qp,ee);V,fp=F(w,qq,f1);a0,gl=F(y,qr,fp);a1,h7=F(d,qt,gl);am,hs=F(i,qu,h7);an,ic=F(j,qv,hs);a3,b9=F(A,qw,ic);a4=x(b9,oa);j8=a(b9,oa);a5,jq=F(f,qx,j8);a6,k1=F(B,qy,jq);a8,kb=F(g,qz,k1);a9,kk=F(k,s0,kb);aa,kq=F(l,s1,kk);ab,l6=F(o,s3,kq);ac,lp=F(p,s4,l6);ad,cb=F(C,s5,lp);M,cu=F(D,s6,cb);N,ap=F(E,s7,cu);ag=x(ap,ob);dg=a(ap,ob);ah,dt=F(s,s8,dg);O,du=F(G,s9,dt);P,aq=F(t,sa,du);Q=x(aq,oc);dv=a(aq,oc);R,dx=F(e,sc,dv);S,dy=F(c,sd,dx);ai,dz=F(q,se,dy);aj=x(dz,x(sf,u));ar=X(f,h,E);at=x(B,I);au=x(g,J);av=x(o,y);aw=x(p,d);ax=x(C,i);ay=x(j,D);az=x(A,E);b0=x(B,G);b1=x(c,E);b2=x(s,I);b3=x(G,J);b4=x(O,x(V,a3));e1=x(P,x(a0,a4));e2=x(Q,x(a1,a5));e3=x(R,x(am,a6));e4=x(S,x(an,a8));e5=x(ai,x(a3,a9));e6=x(aj,x(a4,aa));e7=X(a5,ab,ca);e8=x(a7,x(a6,ac));e9=x(L,x(a8,ad));b5=x(T,x(a9,M));ea=x(ak,x(aa,N));eb=x(al,x(ab,ag));ec=x(V,x(ac,ah));ed=x(a0,x(ad,O));ef=x(a1,x(M,P));eg=x(am,x(N,Q));eh=x(an,x(ag,R));ei=x(a3,x(ah,S));ej=x(a4,x(O,ai));ek=x(a5,x(P,aj));el=x(a6,x(Q,ca));em=x(a8,x(a7,R));en=x(a9,x(L,S));eo=x(aa,x(T,ai));ep=x(ab,x(ak,aj));eq=x(ac,x(al,ca));er=x(ad,x(a7,V));es=x(M,x(L,a0));et=W(tc,a7,p6);eu=W(td,L,p7);ev=W(te,T,p8);ew=W(tf,ak,p9);ex=W(tg,al,pb);ey=W(of,V,pc);ez=W(og,a0,pd);f0=W(oh,a1,pe);f2=W(oi,am,pf);b6=W(oj,an,pg);f3=W(ok,a3,ph);f4=W(ol,a4,pi);f5=W(om,a5,pj);f6=W(on,a6,pk);f7=W(oo,a8,pm);f8=W(oq,a9,pn);f9=W(os,aa,po);fa=W(ot,ab,pp);fb=W(ou,ac,pq);fc=W(ov,ad,pr);fd=W(ow,M,ps);fe=W(ox,N,pt);ff=W(oy,ag,pu);fg=W(oz,ah,pv);fh=W(p0,O,px);fi=W(p2,P,py);fj=W(p3,Q,pz)
 fk=W(p4,R,q0);fl=H(c,sg);fm=H(h,sh);fn=H(I,si);fo=H(J,sj);fq=H(v,sk);fr=H(w,sl);fs=H(y,sn);ft=H(d,so);fu=H(i,sp);fv=H(j,sq);fw=H(A,sr);fx=H(f,st);fy=H(B,su);fz=H(g,sv);g0=H(k,sw);g1=H(l,sy);g2=H(o,sz);g3=H(p,t0);g4=H(C,t1);g5=H(D,t2);g6=H(E,t3);g7=H(s,t5);g8=H(G,t6);g9=H(t,t7);ga=H(e,ta);b7=x(ar,b4);gb=a(ar,b4);gc,gd=F(at,e1,et);ge,gf=F(x(au,s),e2,eu);gg,gh=F(X(k,v,G),e3,ev);gi,gj=F(X(l,w,t),e4,ew);gk,gm=F(av,e5,ex);gn,go=F(x(aw,e),e6,ey);gp,gq=F(x(ax,c),e7,ez);gr,gs=F(x(ay,q),e8,f0);gt,gu=F(x(az,u),e9,f2);gv=a(b5,b6);gw,gx=F(X(f,s,c),ea,f3);gy,gz=F(x(b0,h),eb,f4);h0,h1=F(X(g,t,I),ec,f5);h2,h3=F(x(k,J),ed,f6);h4,h5=F(X(e,l,v),ef,f7);h6,h8=F(X(c,o,w),eg,f8);h9,ha=F(X(p,q,y),eh,f9);hb,hc=F(X(C,u,d),ei,fa);hd,he=F(x(D,i),ej,fb);hf,hg=F(x(b1,j),ek,fc);hh,hi=F(x(A,h),el,fd);hj,hk=F(b2,em,fe);hl,hm=F(x(b3,f),en,ff);hn,ho=F(X(t,v,B),eo,fg);hp,hq=F(x(g,w),ep,fh);hr,ht=F(X(e,y,k),eq,fi);hu,hv=F(X(c,d,l),er,fj);hw,hx=F(X(q,i,o),es,fk);hy=x(W(p5,S,q1),x(X(j,u,p),x(N,x(T,a1))));b8=x(b7,o8);hz=a(b7,o8);i0,i1=F(gc,gb,od);i2,i3=F(ge,gd,qa);i4,i5=F(gg,gf,ql);i6,i7=F(gi,gh,qs);i8,i9=F(gk,gj,s2);ia,ib=F(gn,gm,sb);id,ie=F(gp,go,sm);ig,ih=F(gr,gq,sx);ii,ij=F(gt,gs,t8);ik,il=F(x(b5,b6),gu,oe);im,io=F(gw,gv,op);ip,iq=F(gy,gx,p1);ir,it=F(h0,gz,pa);iu,iv=F(h2,h1,pl);iw,ix=F(h4,h3,pw);iy,iz=F(h6,h5,q5);j0,j1=F(h9,h8,q7);j2,j3=F(hb,ha,q8);j4,j5=F(hd,hc,q9);j6,j7=F(hf,he,qb);j9,ja=F(hh,hg,qc);jb,jc=F(hj,hi,qd);jd,je=F(hl,hk,qe);jf,jg=F(hn,hm,qf);jh,ji=F(hp,ho,qg);jj,jk=F(hr,hq,qh);jl,jm=F(hu,ht,qi);jn,jo=F(hw,hv,qj);jp,ba=F(i0,hz,fl);jr,bb=F(i2,i1,fm);js,bc=F(i4,i3,fn);jt,bd=F(i6,i5,fo)
 ju,be=F(i8,i7,fq);jv,bf=F(ia,i9,fr);jw,bg=F(id,ib,fs);jx,bh=F(ig,ie,ft);jy,bi=F(ii,ih,fu);jz,bj=F(ik,ij,fv);k0,bk=F(im,il,fw);k2,bl=F(ip,io,ss);k3,bm=F(ir,iq,fx);bn,bo=F(iu,it,fy);k4,bp=F(iw,iv,fz);k5,bq=F(iy,ix,g0);k6,br=F(j0,iz,g1);k7,bs=F(j2,j1,g2);k8,bt=F(j4,j3,g3);k9,bu=F(j6,j5,g4);ka,bv=F(j9,j7,g5);kc,bw=F(jb,ja,g6);kd,bx=F(jd,jc,t4);ke,by=F(jf,je,g7);bz,c0=F(jh,jg,g8);kf,c1=F(jj,ji,g9);kg,c2=F(jl,jk,t9);kh,c3=F(jn,jm,ga);ki=x(H(c,tb),x(jo,X(hx,hy,qk)));c4=x(av,I);c5=Z(b8,c4,b);kl=a(c4,b);kn=Y(X(U,d,J),jp);ko=H(c,b);c6,kp=F(kn,ko,kl);kr=Y(x(ax,v),jr);ks=Z(ba,h,b);c7,kt=F(kr,ks,kp);ku=Y(x(ay,w),js);kv=Z(bb,I,b);c8,kw=F(ku,kv,kt);kx=Y(x(az,y),jt);ky=Z(bc,J,b);c9,kz=F(kx,ky,kw);l0=Y(X(e,q,d),ju);l1=Z(bd,v,b);l2,l3=F(l0,l1,kz);l4=Y(X(K,s,i),jv);l5=Z(be,w,b);l7,l8=F(l4,l5,l3);l9=Y(x(b0,j),jw);la=Z(bf,y,b);lb,lc=F(l9,la,l8);ld=Y(X(a2,g,A),jx);le=Z(bg,d,b);lf,lg=F(ld,le,lc);lh=Y(X(k,u,e),jy);li=Z(bh,i,b);lj,lk=F(lh,li,lg);ll=Y(x(K,x(f,l)),jz);lm=Z(bi,j,b);ln,lo=F(ll,lm,lk);lq=Y(X(o,p,B),k0);lr=Z(bj,A,b);ls,lt=F(lq,lr,lo);lu=Y(X(U,ao,g),k2);lv=Z(bk,e,b);lw,lx=F(lu,lv,lt);ly=Y(X(C,t,k),k3);lz=x(bl,a(n(x(K,bl)),b));o0,o1=F(ly,lz,lx);o2=Z(bm,B,b);o3,o4=F(x(bn,a(n(x(bn,x(l,D))),b)),o2,o1);o5=Y(x(b1,o),k4);o6=Z(bo,g,b);o7,cc=F(o5,o6,o4);cd=Y(x(U,x(h,q)),k5);ce=Z(bp,k,b);cf,cg=F(cd,ce,cc);ch=Y(x(b2,C),k6);ci=Z(bq,l,b);cj,ck=F(ch,ci,cg);cl=Y(x(b3,D),k7);cm=Z(br,o,b);cn,co=F(cl,cm,ck);cp=Y(X(a2,v,E),k8);cq=x(bs,a(n(x(U,bs)),b));cr,cs=F(cp,cq,co);ct=Y(X(u,w,q),k9);cv=Z(bt,C,b);cw,cx=F(ct,cv,cs);cy=Y(X(f,y,s),ka);cz=Z(bu,D,b);d0,d1=F(cy,cz,cx);d2=Y(x(aw,G),kc);ae=Z(bv,E,b)
 d3=x(ae,a(x(d2,ae),x(d1,ae)));d4=Y(x(a2,x(ao,i)),kd);d5=Z(bw,q,b);d6,d7=F(d4,d5,d3);d8=Y(X(j,t,u),ke);d9=Z(bx,s,b);da,db=F(d8,d9,d7);af=Z(by,G,b);dc=x(x(bz,a(n(x(bz,x(A,f))),b)),af);dd=x(af,W(dc,db,af));de=Y(X(c,e,p),kf);df=x(c0,a(n(x(a2,c0)),b));dh,di=F(de,df,dd);dj=Y(x(ao,x(K,h)),kg);dk=Z(c1,u,b);dl,dm=F(dj,dk,di);dn=Y(x(at,t),kh);do=Z(c2,f,b);dp,dq=F(dn,do,dm);dr=Y(au,ki);ds=x(dq,x(dr,Z(c3,p,b)));return(c5,c6,c7,c8,c9,l2,l7,lb,lf,lj,ln,ls,lw,o0,o3,o7,cf,cj,cn,cr,cw,d0,d6,da,dh,dl,dp,ds),r(c9,r(c8,r(c7,r(c5,c6))))
def e5(m,R,o):a,r,f=m.a,m.r,m.F;u=lambda Z,j:r(f(Z,1),a(R[j],o));return u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(a(R[27],o),26),25),24),23),22),21),20),19),18),17),16),15),14),13),12),11),10),9),8),7),6),5)
def e0(m,R,o):a,r,f=m.a,m.r,m.F;u=lambda Z,j:r(f(Z,1),a(R[j],o));return u(u(u(u(u(e5(m,R,o),4),3),2),1),0)
def il_(m,R,o,Z):a,x,f=m.a,m.x,m.F;q=m.n(o);u=lambda j:x(R[j],a(x(R[j],f(Z,256-j)if j else Z),o));v=lambda j:a(R[j],q);return(u(0),u(1),u(2),u(3),u(4),u(5),u(6),u(7),u(8),u(9),u(10),u(11),u(12),u(13),u(14),u(15),u(16),u(17),u(18),u(19),v(20),v(21),v(22),v(23),v(24),v(25),v(26),v(27))
def hu(m,R,G,I,Z):a,r,x,f=m.a,m.r,m.x,m.F;u=lambda j:r(R[j],a(f(I,256-j)if j else I,G));v=lambda j:x(R[j],a(f(Z,261-j)if j-5 else Z,G));return(u(0),u(1),u(2),u(3),u(4),v(5),v(6),v(7),v(8),v(9),v(10),v(11),v(12),v(13),v(14),v(15),v(16),v(17),v(18),v(19),R[20],R[21],R[22],R[23],R[24],R[25],R[26],R[27])
def ch_(m,R,d):a=m.a;u=lambda j:a(R[j],d);return(R[0],R[1],R[2],R[3],R[4],R[5],R[6],R[7],R[8],R[9],R[10],R[11],R[12],R[13],R[14],R[15],R[16],R[17],R[18],R[19],u(20),u(21),u(22),u(23),u(24),u(25),u(26),u(27))
def c0_(m,R):r,x,f=m.r,m.x,m.F;d=lambda j:x(R[j],f(R[j],128));w=lambda c,j:r(c,d(j));return w(w(w(w(w(d(0),1),2),3),4),5)
def c6_(m,R):r,x,f=m.r,m.x,m.F;d=lambda j:x(R[j],f(R[j],128));w=lambda c,j:r(c,d(j));return w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(d(6),7),8),9),10),11),12),13),14),15),16),17),18),19),20),21),22),23),24),25),26),27)
def k4(m,bp,LM,wm,rm):
 a,r,x,n,L,F,X=m.a,m.r,m.x,m.n,m.d,m.fa,m.x3;w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,wa,wb,wc,wd,we,wf,wg,wh=wm;r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,ra,rb,rc,rd,re,rf,rg,rh,ri,rj,rk,rl,rm,rn,ro,rp,rq,rr,rs=rm;p=L(bp,0);b=x(p,w0);c=a(p,w0);d,c=F(L(bp,1),w1,c);e,c=F(L(bp,2),w2,c);f,c=F(L(bp,3),w3,c);g,c=F(L(bp,4),w4,c);i,c=F(L(bp,5),w5,c);j,c=F(L(bp,6),w6,c);l,c=F(L(bp,7),w7,c);o,c=F(L(bp,8),w8,c);q,c=F(L(bp,9),w9,c);s,c=F(L(bp,10),wa,c);t,c=F(L(bp,11),wb,c);u,c=F(L(bp,12),wc,c);w,c=F(L(bp,13),wd,c);z,c=F(L(bp,14),we,c);A,c=F(L(bp,15),wf,c);B,c=F(L(bp,16),wg,c);C=X(L(bp,17),wh,c);v=x(b,r0);k=a(b,r0);D=X(v,l,f);v,k=F(d,r1,k);E=X(v,o,g);v,k=F(e,r2,k);G=X(v,q,i);v,k=F(f,r3,k);H=X(v,s,j);v,k=F(g,r4,k);I=X(v,t,l);v,k=F(i,r5,k);J=X(v,u,o);v,k=F(j,r6,k);K=X(v,w,q);v,k=F(l,r7,k);M=X(v,z,s);v,k=F(o,r8,k);N=X(v,A,t);v,k=F(q,r9,k);O=X(v,B,u);v,k=F(s,ra,k);P=X(v,C,w);v,k=F(t,rb,k);Q=X(v,D,z);v,k=F(u,rc,k);R=X(v,E,A);v,k=F(w,rd,k);S=X(v,G,B);v,k=F(z,re,k);ac=x(v,X(H,C,b));v,k=F(A,rf,k);ac=r(ac,x(v,X(I,D,d)));v,k=F(B,rg,k);ac=r(ac,x(v,X(J,E,e)));v,k=F(C,rh,k);ac=r(ac,x(v,X(K,G,f)));v,k=F(D,ri,k);ac=r(ac,x(v,X(M,H,g)));v,k=F(E,rj,k);ac=r(ac,x(v,X(N,I,i)));v,k=F(G,rk,k);ac=r(ac,x(v,X(O,J,j)));v,k=F(H,rl,k);ac=r(ac,x(v,X(P,K,l)));v,k=F(I,rm,k);ac=r(ac,x(v,X(Q,M,o)));v,k=F(J,rn,k);ac=r(ac,x(v,X(R,N,q)));hl=a(n(ac),LM)
 if m.z0(hl):return 0,0,_Q
 v,k=F(K,ro,k);ac=r(ac,x(v,X(S,O,s)));v,k=F(M,rp,k);ac=r(ac,x(v,X(b,P,t)));v,k=F(N,rq,k);ac=r(ac,x(v,X(d,Q,u)));v,k=F(O,rr,k);ac=r(ac,x(v,X(e,R,w)));v,k=F(P,rs,k);ac=r(ac,x(v,X(f,S,z)));hl=a(n(ac),LM)
 if m.z0(hl):return 0,0,_Q
 return hl,k,(b,d,e,f,g,i,j,l,o,q,s,t,u,w,z,A,B,C,D,E,G,H,I,J,K,M,N,O,P,Q,R,S)
def _cm(m,cv):L,a_,s_=m.d,m.a3,m.s3;c0,c1,c2,c3,c4,c5,c6,c7=L(cv,0),L(cv,1),L(cv,2),L(cv,3),L(cv,4),L(cv,5),L(cv,6),L(cv,7);t2=a_(m.S0(c0),m.MJ(c0,c1,c2));eb=s_(c3,t2);k0=s_(s_(s_(s_(s_(0,t2),c7),m.S1(c4)),m.CH(c4,c5,c6)),L(0,0));c6k=a_(c6,L(0,1));cw=a_(s_(s_(s_(s_(G16,W2_),TC),k0),0),c6k);ca=s_(c6k,cw);return cw,eb,c0,c1,c4,c5,ca,s_(TC,ca)
def scr_cw9_m(m,w):
 if m.z3(m.n3(w,1)):return 0
 i=0
 while m.l1(i,3):
  n=m.n3(m.v6(w,m.d(109,i)),15)
  if m.l3(n,6)or m.g3(n,10):return 0
  i=m.i1(i)
 return 1
def _f9t(m,w):a,r,x,fr,fl=m.n3,m.o3,m.k3,m.R,m.L;t0=x(a(fr(w,12),1),1);t1=a(fr(w,23),1);t2=a(fr(w,27),1);t3=x(a(x(fr(w,1),fr(w,29)),1),1);c3=x(x(t0,t2),t3);c9=t3;c6=x(x(t0,t1),t3);c0=x(t0,t3);return c3,c9,c6,c0,r(r(fl(c3,13),fl(c9,19)),r(fl(c6,26),fl(c0,30)))
def kw_m(m,cv,a0,a1,a2,a3,A_,E_,W_):
 L,S,A,B,T,I,s_=m.d,m.t,m.a1,m.b1,m.l1,m.i1,m.s3;j=0
 while T(j,4):S(A_,j,L(cv,B(3,j)));S(E_,j,L(cv,B(7,j)));S(A_,A(j,8),L(79,j));S(E_,A(j,12),L(83,j));S(W_,A(j,12),L(87,j));j=I(j)
 S(A_,4,a0);S(A_,5,a1);S(A_,6,a2);S(A_,7,a3);r=0
 while T(r,12):
  ar=L(A_,r);er=L(E_,r);e1=L(E_,I(r));e2=L(E_,A(r,2));e3=L(E_,A(r,3))
  if T(r,8):a3_=L(A_,A(r,3));t1=s_(s_(L(A_,A(r,4)),m.S0(a3_)),m.MJ(a3_,L(A_,A(r,2)),L(A_,I(r))));S(E_,A(r,4),m.a3(ar,t1))
  else:t1=s_(L(E_,A(r,4)),ar)
  S(W_,r,s_(s_(s_(s_(t1,er),m.S1(e3)),m.CH(e3,e2,e1)),L(0,r)));r=I(r)
def _ew(m,W_):return m.a3(m.a3(m.a3(m.d(W_,1),m.s0(m.d(W_,2))),m.d(W_,10)),m.s1(m.d(W_,15)))
MS,CP,D_,QC,QF,WH,SC,ME,GATE,DS=384,128,32768,640,384,512,1,24,896,4096
WIN=1<<24;TABLE_WORDS=16384
WMAX_CAP=(8200000,7200000,6600000,2200000,8400000,1500000,1950000,1050000,1250000,172000000,450000,3900000,2000,5300000,800000,60000,6800000,3000)
gw=(256,)*7+(64,64,256,64,128,64,128,0,64,256,2)
gf=(80000,)*3+(4096,4096,2048,4096,1024,1024,4096,1024,2048,512,4096,0,512,80000,0)
g8=(60000,)*3+(20000,100000,20000,50000,20000,20000,600000,10000,50000,500,70000,15000,4000,100000,0)
gF=g8[:17]+(4,)
g0=(128,)*7+(64,64,128,64,128,64,128,0,64,128,0)
class CS_(Exception):pass
class GFS(Exception):pass
def b2(m,v):return(m.S(v,O1,0),m.S(m.R(v,1),O1,0))
def b4(m,v):return b2(m,v)+b2(m,m.R(v,2))
def b8(m,v):return b4(m,v)+b4(m,m.R(v,4))
def b6(m,v):return b8(m,v)+b8(m,m.R(v,8))
def m8(m,v):return b6(m,v)+b2(m,m.R(v,16))
def m9(m,v):return b6(m,v)+b8(m,m.R(v,16))+b4(m,m.R(v,24))+(m.S(m.R(v,28),O1,0),)
def b3_(m,v):return b6(m,v)+b6(m,m.R(v,16))
def b1_(m,v):return b6(m,v)+b8(m,m.R(v,16))+b4(m,m.R(v,24))+b2(m,m.R(v,28))+(m.S(m.R(v,30),O1,0),)
class Attack:
 def __init__(s,win=WIN,oracle=_Q,check=0,k4=1,screen=_Q,wmax=_Q,dm=_Q):s.X,s.p,s.n,s.N,s.y,s.W,s.O=wmax,(SC if screen is _Q else screen),k4,win,check,TABLE_WORDS,oracle;m=s.m=Mach();Z=(dm if dm is not _Q else m).Z;s.P=s.S=s.T=_Z28;s.d=0;s.K=_Z161;s.Z,s.Q,s.L,s.H,s.b,s.fs=Z(s.W),Z(QC),Z(256),Z(WH),Z(128),Z(128);s.j,s.h,s.M,s.V,s.U,s.Y=Z(DS>>2),Z(DS>>8),Z(16),Z(8),Z(16),Z(16);s._A,s._E,s.ma,s.mb,s.gb=Z(12),Z(16),Z(4),Z(4),Z(18);s.C9,s.D=TC,([0,0,0,0,0,0,0]if check else _Q);s.g,s.G,s.u,s.wo=_Q,_Z18,0,_Z18;s.f=s.J=0
 def rw(s,d,w=_Q):
  if w is not _Q:s.X=w
  s.m.K();s.u=s.f=0;s.g=_Q
 def ws(s,cv=_Q):
  m=s.m;L,S,F,o,y,d,G,p,H,g,z,A,a,q,b=m.d,m.t,m.L,m.R,m.W,m.a3,m.a1,m.l1,m.g1,m.i1,m.z3,m.j3,m.n3,m.o3,m.k3;r,e=s.M,s.V;s.k=i=0;w=1 if cv is not _Q else 0
  while 1:
   s.C(gw)
   if z(w):
    I=m.Q(s.O);J=m.Q(s.O);j=0
    while p(j,8):h=F(j,5);S(r,j,a(y(I,h),M));S(r,G(j,8),a(y(J,h),M));j=g(j)
    B=m.h(39,r)
   else:B=cv;w=0
   j=0
   while p(j,8):S(e,j,L(B,j));j=g(j)
   C,t,u,v,D,f,K,E=_cm(m,e)
   if A(s.p)and z(scr_cw9_m(m,E)):
    i=g(i)
    if H(i,D_):s.k=1;return
    continue
   break
  s.C(gf);s.w,s.e,s.v,s.l,s.t,s.z,s.C1=C,t,u,v,D,f,K;s.c6,s.c7,s.c8,s.c9,s.c=_f9t(m,E);x=b(u,v);l=b(D,f);n=d(d(d(d(C,a(u,v)),q(x,1)),1),a(f,b(l,M)))
  if A(a(l,1)):n=d(n,a(b(t,f),1))
  s.K=b3_(m,n)+b3_(m,t)+b1_(m,o(b(x,M),1))+b1_(m,o(l,1))+b1_(m,o(f,1))+(m.S(s.c6,O1,0),m.S(s.c7,O1,0),m.S(s.c8,O1,0),m.S(s.c9,O1,0));_z(m,s.Z,s.W);_z(m,s.Q,QC);_z(m,s.h,16);j=0
  while p(j,256):S(s.L,j,m.r(N0,j));j=g(j)
  c=lambda k:(L(RI,k),L(RI,k+1),L(RI,k+2),L(RI,k+3));s.P=c(0)+c(4)+c(8)+c(12)+c(16)+c(20)+c(24);s.S=_Z28;s.T=_Z28;s.r=s.i=s.q=s.x=s.A=s.E=s.I=s.J=0;s.a=CP;s._i=256
  if s.y:s.wo=m.T()
 def il(s,c,lo,l,v):
  Z=L6(s.m,v,l)if l is not _Q else v
  if s.m.z3(c):s.P=il_(s.m,s.P,lo,Z)
  else:s.S=il_(s.m,s.S,lo,Z)
 def kd(s,t,u):
  s.C(g8);m=s.m;a,r,n,L,S,i,e,j,k,l,c=m.a,m.r,m.n,m.d,m.t,m.L,m.R,m.V,m.W,m.i1,m.n3;p=r(i(t,32),u);h=e(m.k3(t,u),20);d=0
  while 1:
   o=e(h,8);b=c(h,255);q=L(s.h,o);f=e(h,2);g=i(c(h,3),6)
   if m.z3(c(k(q,b),1)):
    if m.l1(s.J,GATE):S(s.j,f,r(a(L(s.j,f),n(j(J6,g))),j(p,g)));S(s.h,o,r(q,L(B1,b)));s.J=l(s.J);d=1
    break
   if m.eq(a(k(L(s.j,f),g),J6),p):d=0;break
   h=c(l(h),4095)
  return d
 def ke(s,b,c,u,d,e):s.C(g8);s.kq(b,c,u,d,e);a=s.m.g1(s.J,GATE);s.C(g0 if a else g8);s.f=1 if a else 0
 def kf(s,h1,y,k1,rv1,m4,fi,a0,a1,w,w9):
  m=s.m;E=s.C;E(g8);a,r,x,n,L,S,Z,X,t,u,F,f,c,K,N,p,b,g,O=m.a,m.r,m.x,m.n,m.d,m.t,m.L,m.R,m.a3,m.s3,m.a1,m.l1,m.i1,m.z3,m.j3,m.q3,m.n3,m.o3,m.k3;d,P=s.U,s.Y;h=0
  while f(h,4):
   if K(b(m.v6(m4,h),1)):h=c(h);continue
   z=t(rv1,L(KT,h));l=k1;Q=0;i=29
   while f(i,32):
    H=y[i];o=b(m.v6(z,i),1)
    if N(o):v=x(n(H),l);l=r(H,l)if f(i,31)else l
    else:v=x(H,l);l=a(H,l)if f(i,31)else l
    e=x(v,x(y[b(F(i,7),31)],y[m.b1(i,14)]));Q=e if m.e3(i,29)else r(Q,e);i=c(i)
   G=a(n(Q),h1)
   while m.nz(G):
    E(g8);j=m.C(G);lo=L(B1,j);G=x(G,lo);A=o=0
    while f(o,32):
     if N(b(m.W(y[o],j),1)):A=g(A,m.u6(1,o))
     o=c(o)
    if s.y:s.D[4]+=1;assert s0(A)==((A+z)&M)
    B=u(A,w);C=L(WC,0);pU=g(B,C);pV=b(B,C);p9=t(a1,L(WC,1));p0=t(B,L(WC,2));w3,w4,w5,w6,w7,w8=L(WC,3),L(WC,4),L(WC,5),L(WC,6),L(WC,7),L(WC,8);I=L(KQ,F(Z(fi,2),h));T=I;k=0
    while f(k,8):
     E(g8);J=b(I,M);I=X(I,32);e1=t(J,w3);e0=u(p0,O(w4,b(J,w5)));e9=u(p9,g(b(J,pU),pV))
     if p(u(u(w6,e9),g(b(e1,w7),b(e0,w8))),w9):k=c(k);continue
     kw_m(m,s.V,a0,a1,B,J,s._A,s._E,d)
     if p(L(d,9),w9)or p(_ew(m,d),W7)or K(m.iF(L(d,10),D10,T10)):k=c(k);continue
     if s.y:s.D[5]+=1
     U=T;D=0
     while f(D,8):
      E(gF);kw_m(m,s.V,a0,a1,B,b(U,M),s._A,s._E,d);U=X(U,32)
      if p(L(d,9),w9)or p(_ew(m,d),W7)or K(m.iF(L(d,8),D8,T8)):D=c(D);continue
      q=0
      while f(q,16):S(P,q,t(L(d,q),L(47,q)));q=c(q)
      V=m.h(s.V,d);W=m.h(s.V,P)
      if s.y:s.D[6]+=1
      Y=1;q=0
      while f(q,8):
       if p(L(V,q),L(W,q)):Y=0;break
       q=c(q)
      if N(Y):
       q=0
       while f(q,2):C=_p(m,s.M,q);S(s.ma,q,C);S(s.mb,q,C);S(s.ma,F(q,2),_p(m,d,q));S(s.mb,F(q,2),_p(m,P,q));q=c(q)
       s.u=1
      D=c(D)
     break
   h=c(h)
 def kq(s,E,F,u,G,H):
  m=s.m;L,k,a,l,n,f,c,d=m.d,m.L,m.s3,m.a1,m.l1,m.i1,m.n3,m.k3
  if s.y:s.D[3]+=KE
  o,v,x,z,A=L(s.V,0),L(s.V,1),L(s.V,2),L(s.V,4),L(s.V,5);h=d(E,o);i=c(E,o);j=a(a(m.a3(x,F),m.S0(E)),d(i,c(v,h)));r=m.a3(E,s.e);w=a(a(a(a(a(a(0,m.S0(F)),d(i,c(F,h))),A),m.S1(j)),m.CH(j,r,z)),L(0,2));t=m8(m,w);b=0
  while n(b,KF_):
   p=a(a(L(KL,b),u),w);B=m9(m,p);e=L(KB,b);C=L(KB,f(b))
   while n(e,C):
    D=l(KP,l(k(e,4),k(e,1)));q,g,y=k4(m,D,L(KM,e),t,B)
    if m.nz(q):s.kf(q,y,g,p,H,b,E,F,w,G)
    e=f(e)
   b=f(b)
 def claw(s,F,G):
  m=s.m;L,fl,p,c,j,a3_,a,e,E,l=m.d,m.L,m.R,m.a3,m.s3,m.n3,m.o3,m.k3,m.z3,m.j3
  if l(a3_(F,1)):h,d=G,F
  else:h,d=F,G
  g=lambda v,k,q:fl(a3_(v,1<<k),q);b=a(a(a(a(a3_(h,0x77FEFFF),g(h,12,16)),g(h,23,7)),g(h,27,4)),g(h,1,28));C=a(a(a(a3_(d,0xBF7DFFF),g(d,13,15)),g(d,19,10)),g(d,26,5));u=e(e(e(C,s.c),a3_(j(0,a3_(p(d,8),1)),0x44082000)),a(a(g(d,2,11),g(d,15,4)),g(d,9,17)))
  if s.y:B=(s.w,s.e,s.v,s.l,s.t,s.z);assert b==_ma(h)and u==_mu(d,(s.c6,s.c7,s.c8,s.c9))and d2_(_fs(b,B))==d2_(_fs(u,B))and(b&1)==0 and(u&1)==1
  r=m.s0(u);t=c(c(r,b),s.C1);i=j(s.C9,t)
  if m.q3(j(m.s0(c(i,D9)),m.s0(i)),T9):return 0
  if s.y:s.D[0]+=1
  w=c(b,s.e);D=j(c(c(c(c(s.w,m.S0(b)),m.MJ(b,s.v,s.l)),m.S1(w)),m.CH(w,s.t,s.z)),b);x=j(D,j(r,u));o=c(FC,x);y=p(o,22);z=a3_(m.W(L(FM,p(y,6)),fl(a3_(y,63),2)),15)
  if E(z):return 0
  A=c(t,x)
  if s.y:f=_a1(RM[s.V:s.V+8],b,u);assert A==f and i==(((CB+o)&M)-f)&M and(o&J2)==F2;n=kw(RM[s.V:s.V+8],b,f,0,_y(_D,0,0));assert((n[0]+s0(n[1])+i+s1(n[14]))&M)==G16 and n[1]==u and iF(i,D9,T9);s.D[1]+=1
  if l(s.n)and l(s.kd(b,u)):
   s.ke(b,A,u,i,z)
   if l(s.f):raise GFS
  return 1 if l(s.u)else 0
 def hit(s,l,J):
  m=s.m;a,r,x,n,L,S,N,h,fr,b,i,B=m.a,m.r,m.x,m.n,m.d,m.t,m.nz,m.L,m.R,m.n3,m.g3,m.s6;v,F=s.Z,s.L;u=fr(J,9);y=m.o3(b(J,511),512);w=L(v,u);C=L(F,l);o=m.a6(C,s.B);D=h(y,31);z=r(D,h(D,42));d=a(x(w,r(r(z,h(z,84)),h(z,168))),TM);E=a(n(m.A(d,TM)),TH)
  if N(E):
   k=L(S4,fr(m.C(E),5));t=b(Sr(m,w,k),J1);G=b(o,N0)
   if i(t,G):I=r(h(B(t,G),20),b(C,J0))
   else:S(v,u,x(w,Sl(m,x(t,o),k)));I=r(h(B(o,b(t,N0)),20),b(t,J0))
   S(s.Q,s.q,I);s.q=m.i1(s.q)
  else:
   H=a(n(w),VM)
   if N(H):k=L(S4,fr(m.C(H),5));S(v,u,r(w,Sl(m,r(o,h(y,31)),k)))
   elif i(b(o,ML),ME<<20):
    q=0;p=a(w,J4);f=b(p,ML);g=lambda j:a(fr(w,j),J4);e=g(42);c=b(e,ML)
    if i(f,c):q,p,f=1,e,c
    e=g(84);c=b(e,ML)
    if i(f,c):q,p,f=2,e,c
    e=g(126);c=b(e,ML)
    if i(f,c):q,p,f=3,e,c
    e=g(168);c=b(e,ML)
    if i(f,c):q,p,f=4,e,c
    e=g(210);c=b(e,ML)
    if i(f,c):q,p,f=5,e,c
    if i(b(o,ML),f):S(v,u,x(w,Sl(m,x(p,r(o,h(y,31))),q)))
  A=s._i;s._i=m.i3(A);S(F,l,B(A,s.B));s.ZI=r(s.ZI,L6(m,A,l))
 def hg(s,G_,e):
  m=s.m;d,c,a=m.R,m.z3,m.n3;s.ZI=0;R=s.P if c(s.r)else s.S;Z=e5(m,R,G_)
  while 1:
   l=a(e,255);e=d(e,9);s.hit(l,a(R6(m,Z,l),J3))
   if m.z0(e):break
  if m.g3(s._i,(1<<20)-8):s.o=0
  b=s.ZI;Z=m.x(Z,m.F(b,251))
  if c(s.r):s.P=hu(m,s.P,G_,b,Z)
  else:s.S=hu(m,s.S,G_,b,Z)
 def cl(s,c,l,b,d):
  m=s.m
  if m.ge(m.d(s.L,l),d):
   if m.l3(s._i,1<<20):a=s._i;s._i=m.i3(a);m.t(s.L,l,m.r(a,b));s.il(c,m.d(B1,l),l,a)
   else:s.o=0
 def cs(s):
  m=s.m;r,x,d=m.r,m.x,m.j3;b=1 if(m.e3(s.i,s.a)and m.q3(s._i,1<<20))else 0
  if d(b):G_=m.n(r(s.A,r(s.E,s.I)))
  else:G_=O1;s.A=s.E=s.I=0
  s.I=s.E;s.E=s.A;s.A=0;s.a=m.a3(s.i,CP)
  if m.l3(s.i,MS):return
  a=x(N0,m.L(s.i,20));c=m.a6(a,MS<<20)
  if d(b):
   while m.nz(G_):l=m.C(G_);e=m.d(B1,l);G_=x(G_,e);s.cl(s.r,l,a,c)
  else:
   l=0
   while m.l1(l,256):s.cl(s.r,l,a,c);l=m.i1(l)
 def bk(s,a,c):
  m=s.m
  if m.z3(c):
   if m.z3(a):s.T=s.P
   elif m.e3(a,1):s.P=s.T
   else:s.P,s.T=s.T,s.P
  else:
   if m.z3(a):s.T=s.S
   elif m.e3(a,1):s.S=s.T
   else:s.S,s.T=s.T,s.S
 def sw(s,a,b):
  if s.m.z3(a):v=s.P;s.S,s.T=s.T,v
  else:v=s.S;s.P,s.T=s.T,v
 def qi(s,c,e,l,v):
  m=s.m;a,r,z=m.a,m.r,m.z0;b=m.d(V0,l);d=L6(m,v,l)
  if z(a(b,s.QW)):s.QW=r(s.QW,b);s.QZ=r(s.QZ,d);s.qg=r(s.qg,e)
  elif z(a(b,s.w_)):s.w_=r(s.w_,b);s.z_=r(s.z_,d);s.q2=r(s.q2,e)
  else:s.il(c,s.qg,_Q,s.QZ);s.QW,s.QZ,s.qg=s.w_,s.z_,s.q2;s.w_,s.z_,s.q2=b,d,e
 def sp(s,c):
  if s.m.z3(c):s.S,s.d=step_syn_fixed(s.m,s.P,s.K)
  else:s.P,s.d=step_syn_fixed(s.m,s.S,s.K)
 def dr(s,g,h,f):
  m=s.m;a,c,d=m.n3,m.R,m.a1;s.C(g8);Z=e0(m,s.P if m.z3(g)else s.S,h)
  while 1:
   b=a(f,255);f=c(f,9);e=s.claw(a(R6(m,Z,b),J8),a(R6(m,Z,d(b,128)),J8))
   if m.j3(e):s.u=1
   if m.z0(f):break
 def pb(s,G_,W,a,b,c,l):m=s.m;return(m.r(G_,b),m.r(W,c),m.r(m.L(a,9),m.o3(l,256)))
 def R(s,fn=0):
  m=s.m;a,r,x,n,L,S,z,N,I,O,W,X,P,Y,y,c,A,h,Z,E3,Q=m.a,m.r,m.x,m.n,m.d,m.t,m.z0,m.nz,m.L,m.R,m.F,m.a1,m.b1,m.l1,m.i1,m.n3,m.k3,m.z3,m.j3,m.e3,m.q3;B,T,U,cp=s.H,s.b,s.fs,s.C;g=s.r
  if h(s.x):
   if Q(fn,2):s.bk(0,g)
   b=o=e=i=0;f=128;_z(m,B,WH);j=0
   while Y(j,128):S(T,j,0);S(U,j,L(FS,j));j=y(j)
  else:
   b,o,e,i,f=s._s
   if Q(fn,2):
    if E3(g,b):s.bk(2,g)
    else:s.sw(g,b)
   else:s.bk(1,b)
  H=k=0;qn=s.q;s.QW=s.QZ=s.qg=s.w_=s.z_=s.q2=0
  while 1:
   if h(c(o,7)):cp(g8)
   wi=c(o,WH-1);J=L(B,wi)
   if Z(J):
    S(B,wi,0)
    while 1:
     q=P(J,1);v=L(T,q);J=O(v,20);p=L(B1,q);s.qi(b,I(p,128),X(q,128),c(v,J0));e=r(e,p)
     if h(J):break
   while 1:
    if z(k):
     if m.g1(H,qn):break
     k=L(s.Q,H);H=y(H)
    if Y(f,1):break
    iB=c(k,J0);iA=c(O(k,20),J0);d=O(k,40);f=P(f,1);q=L(U,f);p=L(B1,q);s.qi(b,p,q,iA)
    if h(d):s.qi(b,I(p,128),X(q,128),iB);e=r(e,p)
    else:lw=c(m.a3(o,d),WH-1);S(T,q,r(iB,I(L(B,lw),20)));S(B,lw,y(q))
    i=y(i);k=0
   if N(s.qg):s.il(b,s.qg,_Q,s.QZ);s.qg=s.QW=s.QZ=0
   if N(s.q2):s.il(b,s.q2,_Q,s.z_);s.q2=s.w_=s.z_=0
   if h(i)or(z(k)and h(fn)):break
   s.sp(b);b=A(b,1);o=m.i3(o);Rc=s.P if h(b)else s.S;cd=a(n(c0_(m,Rc)),e)
   if N(cd):
    t=a(cd,n(c6_(m,Rc)))
    if N(t):
     K=A(b,1);pp=(s.P if h(K)else s.S)[0];op=a(t,x(pp,W(pp,128)));u=M=C=w=D=E=0
     while N(t):
      l=m.C(t);F=L(B1,l);t=x(t,F);e=x(e,F);i=P(i,1);S(U,f,l);f=y(f)
      if N(a(op,F)):
       wv=L(V8,l);V=r(F,I(F,128));G=r(wv,W(wv,128))
       if z(a(G,M)):u,M,C=s.pb(u,M,C,V,G,l)
       elif z(a(G,D)):w,D,E=s.pb(w,D,E,V,G,l)
       else:s.dr(K,u,C);u,M,C=w,D,E;w,D,E=V,G,m.o3(l,256)
     if N(u):s.dr(K,u,C)
     if N(w):s.dr(K,w,E)
  cp(g8)
  if Z(i):
   s.x=1;s._s=(b,o,e,i,f)
   if E3(b,g):s.bk(2,g)
   else:s.sw(b,g)
  else:
   s.x=0
   if Q(fn,2):s.bk(1,g)
  s.q=0
 def i1(s):
  m=s.m;a,r,x,L,z,N,w=m.a,m.r,m.x,m.d,m.z0,m.nz,m.z3;y,t=s.C,s.pb;s.sp(s.r);s.r=m.k3(s.r,1);s.i=m.i3(s.i);v=s.d
  if m.nq(v,O1):
   h=m.n(v);s.A=r(s.A,h);s.i2=m.L(s.i,20);s.B=m.a6(s.i2,1<<20);b=u=i=d=j=k=e=n=o=f=p=q=0
   while 1:
    l=m.C(h);g=L(B1,l);h=x(h,g);c=L(V3,l)
    if z(a(c,u)):b,u,i=t(b,u,i,g,c,l)
    elif z(a(c,j)):d,j,k=t(d,j,k,g,c,l)
    elif z(a(c,n)):e,n,o=t(e,n,o,g,c,l)
    elif z(a(c,p)):f,p,q=t(f,p,q,g,c,l)
    else:s.hg(b,i);b,u,i=d,j,k;d,j,k=e,n,o;e,n,o=f,p,q;p,f,q=c,g,m.o3(l,256)
    if z(h):break
   s.hg(b,i)
   if N(d):s.hg(d,k)
   if N(e):s.hg(e,o)
   if N(f):s.hg(f,q)
   if w(s.r):s.P=ch_(m,s.P,s.d)
   else:s.S=ch_(m,s.S,s.d)
   if m.g1(s.q,QF):y(g8);s.R()
  if w(m.n3(s.i,CP-1)):y(g8);s.cs()
 def C(s,q):
  m=s.m;w=s.X
  if w is not _Q:
   c=m.T()
   if s.y and s.g is not _Q:
    for j in R(18):assert c[j]+_EX[j]-s.G[j]<=s.g[j],(j,c[j]-s.G[j],s.g[j])
   A,O,B=m.a3,m.o_,m.o3;u=lambda f,i:B(f,O(w[i],A(c[i],q[i])));f=u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(O(w[0],A(c[0],q[0])),1),2),3),4),5),6),7),8),9),10),11),12),13),14),15),16),17)
   if m.j3(f):raise CS_
   if s.y:s.G=m.T();s.g=q
 def run_window(s,cv=_Q,iters=_Q):
  m=s.m;a,b,c,e=m.z3,m.j3,m.l3,m.g3;s.u=0;s.g=_Q
  try:
   s.ws(cv)
   if b(s.k):return s.D
   s.o=iters if iters else m.R(s.N,8)
   while c(s.i,s.o):
    if a(m.n3(s.i,15)):s.C(g8)
    s.i1()
    if b(s.u):break
   if(b(s.q)or b(s.x))and a(s.u):s.C(g8);s.R(1)
   if e(s.N,(1<<21)+1)and a(s.u):
    s.o=m.a3(s.o,m.R(s.o,2))
    while c(s.i,s.o)and a(s.u):
     if a(m.n3(s.i,15)):s.C(g8)
     s.i1()
    if(b(s.q)or b(s.x))and a(s.u):s.C(g8);s.R(2)
   s.C(g0)
  except(CS_,GFS):pass
  if s.y and s.X is not _Q:
   d=m.T()
   for j in R(18):assert d[j]<=s.X[j],(j,d[j],s.X[j])
  return s.D
K4_SETUP=sum(_BT[:17]);KS=40000000;K4_MEM=32*23600+250000+32*1000
K4_DRV=240;KI=150000;GB_C=(121645787766061704731769484622,106648168050730171594012056976,98460703723435808799463537122,29363020311319360758211609569,112216268409686862228928978148,19344190089459762538601672612,25649436188848383639048602176,13767906988686950853208630863,16336128818669379616286732410,2437614319992988282166310348549,5719787942155096563106931220,53078380143499949654557416542,715989943779639364025800,74237826353709984071097887116,10649873072166332750787691496,258847411714070416046480450,91926613600776285533994528738,3409475919396357150909555);K4_BW=17047379589247431422415
def k4_drive(oracle,nw=0,win=WIN,wmax=_Q):
 nw=nw or K4_BW;wm=WMAX_CAP if wmax is _Q else wmax;w=Mach();D,T,S=w.A,w.lt,w.t;A=Attack(win=win,oracle=oracle,check=0,k4=1,screen=1,wmax=wm,dm=w);a=b=c=d=e=f=g=h=j=k=l=n=o=p=q=r=s=t=i=0;z=lambda u,v:T(GB_C[u],D(v,wm[u]))
 while T(i,nw):
  if z(0,a)or z(1,b)or z(2,c)or z(3,d)or z(4,e)or z(5,f)or z(6,g)or z(7,h)or z(8,j)or z(9,k)or z(10,l)or z(11,n)or z(12,o)or z(13,p)or z(14,q)or z(15,r)or z(16,s)or z(17,t):break
  A.rw(w,wm);A.run_window();m=A.m;a,b,c,d,e,f,g,h,j,k,l,n,o,p,q,r,s,t=D(a,m.c0),D(b,m.c1),D(c,m.c2),D(d,m.c3),D(e,m.c4),D(f,m.c5),D(g,m.c6),D(h,m.c7),D(j,m.c8),D(k,m.c9),D(l,m.cA),D(n,m.cB),D(o,m.cC),D(p,m.cD),D(q,m.cE),D(r,m.cF),D(s,m.cG),D(t,m.cH)
  if w.j3(A.u):break
  i=w.I(i)
 y=A.gb;S(y,0,a);S(y,1,b);S(y,2,c);S(y,3,d);S(y,4,e);S(y,5,f);S(y,6,g);S(y,7,h);S(y,8,j);S(y,9,k);S(y,10,l);S(y,11,n);S(y,12,o);S(y,13,p);S(y,14,q);S(y,15,r);S(y,16,s);S(y,17,t);A.dm=w;return A
# KAT HARNESS
_P,_M,_A,_W,_K,_J,_O,_d,_S,_u,_v,_e,_z_=CV_PUB,Mach,Attack,WMAX_CAP,len,int,M_PUB,dict,sum,tuple,list,set,zip
R_,B_,P_=random.Random,int.from_bytes,struct.pack;G_=lambda r,n=32:r.getrandbits(n);r8=lambda r:[G_(r)for _ in R(8)];_D=_M();_X={};_B=(22400,22416,22432,22438,22454,22470,22486,22502);_q=lambda t:_J(t["seed"][:16],16);_r=lambda r,n:r.randrange(n);bL=lambda x:x.bit_length()-1
class Sw:
 def __init__(w,L):w.L=L;w.o=((1<<(64*L))-1)//((1<<64)-1);w.m=M*w.o
 b=lambda w,c:(c&M)*w.o;r=lambda w,r:G_(r,64*w.L)&w.m;n=lambda w,z:((z&w.m)^w.m)+w.o;g=lambda w,x,i:(x>>(64*i))&M;_r=lambda w,x,a,b,c,k=0:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^(x>>c if k else(x>>c)|(x<<(32-c))))&w.m;E=lambda w,e:w._r(e,6,11,25);A=lambda w,a:w._r(a,2,13,22);v=lambda w,u:w._r(u,17,19,10,1);u=lambda w,v:w._r(v,7,18,3,1)
 def z(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:l=f&-f;o+=[bL(l)>>6];f^=l
  return o
S0,S1,s0,s1,CH,MJ=_D.S0,_D.S1,lambda x:_D.s0(x)&M,_D.s1,_D.CH,_D.MJ
iF=_D.iF;iF1=_D.iF11;k2=lambda w:[(a+b)&M for a,b in _z_(w,KD)]
def _w(o,v):RM[o:o+_K(v)]=v;return o
kw=lambda c,a,b,d,e:(kw_m(_D,_w(23200,c),a,b,d,e,23208,23220,23236),RM[23236:23252])[1];S_=lambda i:sd[so[i]:so[i]+sn[i]];ac_=lambda m:[f*4+d for f in R(KF_)for d in R(4)if(m>>d)&1]
def tj(c,w,n=39):
 w=[*w]
 for i in R(16,n):w+=[(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M]
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in R(n):t=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M;A+=[(t+S0(A[r+3])+MJ(A[r+3],A[r+2],A[r+1]))&M];E+=[(A[r]+t)&M]
 return A,E,w
_fs=lambda x,c:(s0(x)-x)&M if x&1 else(c[0]+S0(x)+MJ(x,c[2],c[3])+S1((x+c[1])&M)+CH((x+c[1])&M,c[4],c[5])-x)&M;d2_=lambda v:(v&J2)|((v>>1)&0xC00000)|((v>>2)&0xF000000)
_a1=lambda c,a,u:(lambda e:(u+S0(a)+MJ(a,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1])&M)((c[3]+a-S0(c[0])-MJ(c[0],c[1],c[2]))&M)
_h4=lambda a,b,f:(lambda _,__,e,t,v:(lambda q:_J((e&R2)==(EB1&R2)and iF1((WC1-b)&M)and not((q^e)>>30)&1 and((MJ(TA[0],b,a)-CH(TE[0],e,q))&M)==f and iF((v-a)&M,D10,T10)))((a+t)&M))(*kv(_D,b))
_ma=lambda z:(z&0x77FEFFF)|((z&(1<<12))<<16)|((z&(1<<23))<<7)|((z&(1<<27))<<4)|((z&2)<<28)
_mu=lambda z,u:(lambda a,b,c,d,q:(z&0xBF7DFFF)|((z&(1<<13))<<15)|((z&(1<<19))<<10)|((z&(1<<26))<<5)|((((z>>2)&1)^q^a)<<13)|((((z>>15)&1)^q^b)<<19)|((((z>>9)&1)^q^c)<<26)|((q^d)<<30))(*u,(z>>8)&1)
PN={16:_P1[0],17:_P1[1]};M8,M9=_P1[2],_P1[3];_C={18+i:_C1[i*4:i*4+4]for i in R(6)};_E={18+i:_E1[i*4:i*4+4]for i in R(6)};_F={18:10,19:2,20:3,21:0,22:1,23:1}
_L=[(0,17,b,0,18,b,0)for b in(16,24,26,30)]+[(1,17,b,1,18,b,0)for b in(5,19)]+[(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1)];_KR=0;f4=lambda h:(RM[FM+(h>>6)]>>((h&63)<<2))&15
def ik():
 global _KR,mx,BA,BE,CA,CE,DT,la,ln,sd,sn,so,a3_,kp,rd,kh
 if _KR:return
 _D.p=_SP;e=id_(_D);la,ln=RM[e[0]:e[0]+396],RM[e[1]:e[1]+99];sd,sn,so=(RM[b:b+n]for b,n in _z_(e[2:],(3656,33,33)));_D.p=_SP;a3_=[_y(_D,g,c)for g in R(KN)for c in R(8)];kp=[kv(_D,a3_[g*8])[0]for g in R(KN)];rd=[0]*1024;f=FC>>22
 for d in R(36):a,b,c=d%3,d//3%3,d//9;rd[(f+(a-1)+8*(b-1)+256*c)&1023]+=(1<<(a==1))*(1<<(b==1))
 kh=[h for h in R(1024)if f4(h)];mx=_u((_O[i]-KD[i])&M for i in R(16));BA,BE,_=tj(_P,mx);CA,CE,_=tj(_P,_O);DT=[(BA[t+4]^CA[t+4],BE[t+4]^CE[t+4])for t in R(39)];_KR=1
_ft=lambda c,w:(lambda x,y:next((t for t in R(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(tj(c,w),tj(c,k2(w)))
def bv(a,b,w):
 A,E=[0]*16+a[16:20],[0]*16+b[16:20]
 for r in R(15,-1,-1):t=(A[r+4]-S0(A[r+3])-MJ(A[r+3],A[r+2],A[r+1]))&M;A[r]=(E[r+4]-t)&M;E[r]=(t-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]-w[r])&M
 return A[3::-1]+E[3::-1],A[4:8]
def xd(w):w=[*w];w[1]=(W7-s1(w[15])-w[10]-s0(w[2]))&M;w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M;c,_=bv(BA,BE,w);a,e,_=tj(c,w,21);b,f,_=tj(c,k2(w),21);q=lambda t:(a[t]^b[t],e[t]^f[t])==DT[t-4];return _J(q(22))*(1+_J(q(23)))
def mb_(a,D,T,b=0):
 o,s=[],0
 while 1:
  if iF(s,D,T)and(not b or((s>>12)&1==0 and(s>>23)&1 and(s>>27)&1 and((s>>1)^(s>>29))&1==0)):o+=[s]
  s=(s-a)&a
  if s==0:return o
def tr(c,l,b):
 s,a=next(j<<7 for j in R(3)if b(0,j<<7)),0
 for i in R(32):
  for x,n,p in c[i][s]:
   if(p>>l)&1 and b(i+1,n):a|=x<<i;s=n;break
 return a
def dp_(u,t):
 _w(22510,la);_w(22910,ln);L=(1<<_K(t))-1;V=[(e,d,b,c)for _,b,c,d,e in(kv(_D,a)for a in t)];P=[[_S(((w[q]>>b)&1)<<l for l,w in E_(V))for q in R(4)]for b in R(32)];F,E=[[0]*384 for _ in R(33)],[[()]*384 for _ in R(32)]
 for s in S_(32):F[32][s]=L
 for i in R(31,-1,-1):
  h,j,m,o,p,r=F[i+1],F[i],*P[i]
  for s in S_(i):
   f,g=0,[]
   for x in(0,1):
    for k in R(ks(_D,i,s,x,m,o,p,r,L,u,_B,22510,22910)):
     n=RM[22400+k];q=RM[22416+k]&h[n]
     if q:f|=q;g+=[(x,n,q)]
   j[s]=f;E[i][s]=g
 return F,E
t1_=lambda F,E,l:tr(E,l,lambda r,s:(F[r][s]>>l)&1)
def _n(F,E,l):
 d=[[0]*384 for _ in R(33)]
 for s in S_(32):d[32][s]=(F[32][s]>>l)&1
 for i in R(31,-1,-1):
  for s in S_(i):
   if(F[i][s]>>l)&1:d[i][s]=_S(d[i+1][n]for _,n,p in E[i][s]if(p>>l)&1)
 return d,d[0][0]+d[0][128]+d[0][256]
def gp(h,g,o=0):
 k=(h,g,o)
 if k in _X:return _X[k]
 b=(h<<22)|F2;cs=a3_[g*8:g*8+8];F,E=dp_(b,cs)
 if o:a=F[0][0]|F[0][128]|F[0][256];l=bL(a&-a);_X[k]=(t1_(F,E,l),cs[l])if a else _Q;return _X[k]
 cd,cc=_z_(*(_n(F,E,l)for l in R(8)));tg=_S(cc)
 if not tg:_X[k]=(cs,0,_Q);return _X[k]
 def sp(a):
  u,l=[_r(a,tg)],0
  while u[0]>=cc[l]:u[0]-=cc[l];l+=1
  d=cd[l]
  def fn(r,s):
   c=d[r][s]
   if u[0]<c:return 1
   u[0]-=c;return 0
  return tr(E,l,fn),cs[l]
 _X[k]=(cs,tg,sp);return _X[k]
class T_:pass
def _cp(s):n=T_();n.a,n.e,n.w,n.A,n.E,n.W=[x[:]for x in(s.a,s.e,s.w,s.A,s.E,s.W)];return n
_wd=lambda s,u:s1(s.W[u-2])-s1(s.w[u-2])+s.W[u-7]-s.w[u-7]+KD[u-16]+s0(s.W[u-15])-s0(s.w[u-15])
rc_=lambda s,i,ax,ex,ay,ey,d:(lambda rx,ry:(-s.a[i-4]+S0(ax)+MJ(ax,s.a[i-2],s.a[i-3]),rx,ry-rx+d,-s.A[i-4]+S0(ay)+MJ(ay,s.A[i-2],s.A[i-3])))(s.a[i-4]+s.e[i-4]+S1(ex)+CH(ex,s.e[i-2],s.e[i-3]),s.A[i-4]+s.E[i-4]+S1(ey)+CH(ey,s.E[i-2],s.E[i-3]))
def sc_(s,t):i=t+4;d=_wd(s,t);a,b,c,e=rc_(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return a&M,(b+K[t])&M,c&M,(c+e-a)&M,d&M,e&M
def sr_(s,t,x):a,b,c,_,d,e=sc_(s,t);i=t+4;s.e[i],s.w[t],s.a[i],s.E[i]=x,(x-b)&M,(x+a)&M,(x+c)&M;s.W[t],s.A[i]=(s.w[t]+d)&M,(s.E[i]+e)&M
def dk(c,D):
 m,v,i,d=c;e=1
 for b in R(32):
  h,f=0,(D>>b)&1
  for a in(0,1):
   if(e>>a)&1 and(not(i>>b)&1 or(f^a)==(d>>b)&1):
    for g in(0,1):
     if not(m>>b)&1 or g==(v>>b)&1:h|=1<<((g&f)|(g&a)|(f&a))
  e=h
  if not e:return 0
 return 1
ck=lambda c,x,y:(x&c[0])==c[1]and((x^y)&c[2])==c[3]
def rk(s,t,xw,ex,ax,yw,ye,ay):
 if not(ck(_C[t],ax,ay)and ck(_E[t],ex,ye)and ck(_E0,xw,yw)):return 0
 if t!=18:return 1
 g=lambda k,r,b:((ax if k==0 else ex)if r==18 else(s.a if k==0 else s.e)[r+4])>>b;return all(((g(a,b,c)^g(d,e,f))&1)==df for a,b,c,d,e,f,df in _L)
l1_=lambda s,t,ex,ax,ye,ay:(lambda d:0 if d else(lambda cx,_,de,cy:dk(_C[t+1],(de+cy-cx)&M)and dk(_E[t+1],de&M))(*rc_(s,t+5,ax,ex,ay,ye,d)))(_wd(s,t+1)&M)
def cd_(s,t,nb,sw,r_):
 j,o,c,D,F,p=sc_(s,t)
 if F:return[]
 G,H,_,I=_C[t];J,K,_,L=_E[t];h=t<23;m,r,d,f=sw.m,sw.b,sw.A,sw.E;a,e,A,E=s.a,s.e,s.A,s.E;i=t+4;N,O,P,Q,S,T,U,V,W=map(r,(c,j,D,~J,K,L,G,H,I))
 if h:X,Y,Z,v,f1,w,x,y,z,B=map(r,(A[i-3]+E[i-3]-a[i-3]-e[i-3]+_wd(s,t+1),a[i-3]-A[i-3],e[i-1],e[i-2],E[i-1],E[i-2],a[i-1],a[i-2],A[i-1],A[i-2]))
 n=[]
 for _ in R(nb):
  b=(sw.r(r_)&Q)|S;k=(b+N)&m;g=(b+O)&m;l=(g+P)&m;u=(b^k^T)|((g&U)^V)|(g^l^W)
  if h:du=(X+f(k)+(w^(k&(f1^w)))+sw.n(f(b)+(v^(b&(Z^v)))))&m;u|=(du+d(l)+((l&(z|B))|(z&B))+sw.n(d(g)+((g&(x|y))|(x&y)))+Y)&m
  n+=[sw.g(b,q)for q in sw.z(u)]
 C=0 if t>=22 else(s.W[t-5]-s.w[t-5]+KD[t-14]+s0(s.W[t-13])-s0(s.w[t-13]))&M;return[b for b in n if not C and rk(s,t,(b-o)&M,b,(b+j)&M,(b-o)&M,(b+c)&M,(b+c+p)&M)and(not h or l1_(s,t,b,(b+j)&M,(b+c)&M,(b+c+p)&M))]
def s0_(c=_Q):
 s=T_();s.a,s.e,s.A,s.E=[[0]*15+v[15:20]+[0]*23 for v in(BA,BE,CA,CE)];x=[*mx]
 if c is not _Q:x[12:16]=[*c]
 s.w,s.W=x+[0]*23,[(a+b)&M for a,b in _z_(x,KD)]+[0]*23
 for t in(16,17):sr_(s,t,PN[t])
 return s
_Z={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)}
def sm_(f,d=_Q,c=100):
 P,a,W=[s0_(d)]*c,0.0,{}
 for t in R(18,24):
  L,n=_Z[t];b=W.setdefault(L,Sw(L));p=[(i<<32)|x for i,q in E_(P)for x in cd_(q,t,n,b,f)]
  if not p:return _Q,_Q
  a+=math.log2(_K(p)/(c*n*L))-_F[t];Q=[]
  for _ in R(c):e=p[_r(f,_K(p))];q=_cp(P[e>>32]);sr_(q,t,e&M);Q+=[q]
  P=Q
 return P,a
def fn_(s,F,G,H):
 m,b,o,p,r,y=F.m,F.b,F.A,F.E,F.u,F.v
 if not hasattr(F,"kp"):F.kp=(b(D8),b(D9),[*map(b,K)])
 A,B,C=F.kp;j=lambda q:[*map(b,q)];l,n=j(s.w[:24])+[0]*15,j(s.W[:24])+[0]*15;l[8],l[9],n[8],n[9]=G,H,(G+A)&m,(H+B)&m;u,v=j(s.a[27:23:-1]+s.e[27:23:-1]),j(s.A[27:23:-1]+s.E[27:23:-1])
 for t in R(24,39):
  for w in(l,n):w[t]=(y(w[t-2])+w[t-7]+r(w[t-15])+w[t-16])&m
  k=C[t]
  for q,D in((u,l[t]),(v,n[t])):a,i,c,d,e,f,g,h=q;z=h+p(e)+(g^(e&(f^g)))+k+D;E=o(a)+((a&(i|c))|(i&c));q[:]=[(z+E)&m,a,i,c,(d+z)&m,e,f,g]
 x=0
 for a,i in _z_(u,v):x|=a^i
 return F.z(x)
def vs(s,a,b):
 x=s.w[:];x[8],x[9]=a,b
 for t in R(23,15,-1):x[t-16]=(x[t]-s1(x[t-2])-x[t-7]-s0(x[t-15]))&M
 w=x[:16];c,A=bv(s.a,s.e,w);return _h(c,w)==_h(c,k2(w)),(A[0]&1)*2+(w[1]&1),c,w,_u(A)
_o=lambda sd:(lambda r:lambda:G_(r,256))(R_(sd))
def pa(v,y,x=1,w=0):
 r=R_(y);c=ac_(f4(2));c=c[:w]if w else c;n=[(2,g)for g in c]+([(h,ac_(f4(h))[0])for h in kh]if x else[]);o=[(h,g,gp(h,g,1))for h,g in n];p=RM[22400:23270];A=_A(1<<16,0,1,1,0)
 for h,g,(d,j)in o:k=(h<<22)|F2;assert _h4(d,j,k)==1;a,b=G_(r)&~1,G_(r);q=kw(v,a,b,d,j);s=_cm(_D,_w(23200,v));t=(a+s[1])&M;l=(v[2]+b-S0(a)-MJ(a,v[0],v[1]))&M;u=(-S0(b)-MJ(b,a,v[0])-v[5]-S1(l)-CH(l,t,v[4])-K[2])&M;f=(kp[g]+W7+d-s0((d+u)&M))&M;e=[*v];e[6]=(v[6]+q[1]-f)&M;i=kw(e,a,b,d,j);m=(CB+k-b)&M;assert i[1]==f and _ew(_D,_w(23236,i))==W7 and i[9]==m;A.D[5]=0;_w(A.V,e);A.w,A.e,A.v,A.l,A.t,A.z=_cm(_D,_w(23200,e))[:6];A.kq(a,b,f,m,f4(h));assert A.D[5]
 RM[22400:23270]=p;return _K(c),_K(kh)if x else 0
_KN=(30920328,102942520,34374408,34193704,30868248,102761816);_G={}
def _pi(w,a):
 u,k=_r(a,_S(w)),0
 while u>=w[k]:u-=w[k];k+=1
 return k
def dg_(o):
 k=_pi([rd[h]*e for h,e in _z_(kh,_KN)],o);h=kh[k]
 if h not in _G:
  b=ac_(f4(h));a=[]
  for f in R(0,_K(b),32):i=b[f:f+32];d=[a3_[g*8+c]for g in i for c in R(8)];F,E=dp_((h<<22)|F2,d);n=F[0][0]|F[0][128]|F[0][256];a+=[_S(_n(F,E,l)[1]for l in R(j*8,j*8+8)if(n>>l)&1)for j in R(_K(i))]
  assert _S(a)==_KN[k],(h,_S(a),_KN[k]);_G[h]=(b,a)
 b,a=_G[h];g=b[_pi(a,o)];d,_,m=gp(h,g);return h,g,d,m
rw_=lambda i,o=_Q:{"trial":i,"message_a_hex":_Q,"message_b_hex":_Q,**({"observations":o}if o else{})}
tk=lambda c,W:(lambda a,b:_J(a[0][16:20]==BA[16:20]and a[1][16:20]==BE[16:20]and b[0][16:20]==CA[16:20]and b[1][16:20]==CE[16:20]))(tj(c,W,16),tj(c,k2(W),16))
_EX=(0,)*3+(18,17,1,18)+(0,)*9+(1,0)
def _rt(K):
 ik();z=_J(_h(_P,mx)==_h(_P,_O));d=_M();p=stage1_sfs_search(d,_o(7),1,2);a=d.p
 for _ in R(2):G=_V(d,a-144,a-132,a-96,a-72,a-48,a-28,a-8)
 e=_S(d.T()[:17]);l=lambda o,x:_w(o,x[16:20]);s=_M();D,E,J,F,w=stage2_id351_search(s,l(23100,BA),l(23104,BE),l(23108,CA),l(23112,CE),_w(23116,mx[12:16]),_o(9),2,9216,512);v=_S(s.T()[:17]);assert z and{p[0],G}<={0,1}and d.cH==4 and e<=65536 and D==(EB1&R2)and E and F and RM[w+12]==D and RM[w+13]==R2 and RM[w+15]==F and not(s.cH|_BH)and(KF_,KN,KC,K_B,K_K)==(26,104,832,130,6)and K4_SETUP<=KS and K4_MEM<=(1<<20);A=f=j=0;B=(2<<22)|F2;b,u=305419896,0x9abcdef1;k=_a1(_P,b,u)
 for g in ac_(f4(2))[:16]:m,n=gp(2,g,1);A+=_h4(m,n,B);W=kw(_P,b,k,m,n);f+=W[9]==((CB+B-k)&M);j+=tk(_P,W)
 y,H=pa(_P,7,1,16);C=[]
 for t in K["trials"]:
  i=t["trial"];r=R_(_q(t));o=_Q
  if i==0:o=_d(sfs_collision=z,stage1_ops=e,stage2_ops=v,stage2_cnt=E,groups=KN,classes=KC,blocks=K_B,unique_pref=KU,kept_fibs=K_K,k4_mem_bytes=K4_MEM,k4_setup=K4_SETUP,sample_valid=A,sample_w9_ok=f,sample_trail=j,planted_16=y,planted_6fib=H)
  elif i<12:h=kh[_r(r,_K(kh))];g=ac_(f4(h))[_r(r,2)];m,n=gp(h,g)[2](r);c=r8(r);b,u=G_(r)&~1,G_(r)|1;k=_a1(c,b,u);W=kw(c,b,k,m,n);q=_cm(_D,_w(23200,c));I=(_fs(b,q)-_fs(u,q))&M;o=_d(hi=h,group=g,transplant_ok=tk(c,W),w1_ok=_J(W[1]==u),w9_diff_cancel=_J((((TC-q[6])-b-s0(u))&M)==(((CB+((FC+I)&M))-k)&M)))
  C+=[rw_(i,o)]
 return C
def dc_(A):d=_e();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.c6,A.c7,A.c8,A.c9)))),o(a,b))[1];return d
def _rw2(H):
 ik();B=[]
 for t in H["trials"]:
  i=t["trial"];s=_q(t);o=_Q
  if i<=1:
   w=1<<(17+i);A=_A(w,_o(s),1,1,1,_W,_M());S=[];D=dc_(A)
   if i:co,eo,rm=A.C,A.ke,[0]*18;A.C=lambda q:(rm.__setitem__(slice(_Q),[max(rm[j],c+_EX[j]+q[j])for j,c in E_(A.m.T())]),co(q))[1];A.ke=lambda*z:(eo(*z),S.append((z[0],z[2],_u(rm))))[0]
   A.run_window();d,m=A.D,A.m;o=_d(distinct_claws=_K(D),passed_f9=d[0],kept_f9=d[1],k4_lanes=d[3],k4_w17=d[6],b256=m.c9,br=m.cG,s256=m.cD,v256=m.cF,a16=m.c0,oh=m.cH,gates=m.G())
   if i==0:l=RM[A.V:A.V+8];O=_A(w,_o(s),1,0,1,_W,_M());E=dc_(O);O.run_window();assert(E,O.D[0],O.D[1])==(D,d[0],d[1]);b=k4_drive(_o(s),1,1<<14,_W);n=b.dm.T();e=RM[b.gb:b.gb+18];assert _S(n[:17])<=KI+2*K4_DRV and e[9]>0 and e[17]>0;f,_=pa(l,s,0,16);assert f==16;o.update(off_inv_ok=1,drive_ok=1,planted_16=f)
   else:W=_u(max(S[_K(S)//2][2][k]if S else 0,A.wo[k]+(200000 if k<17 else 10))for k in R(18));C=_A(w,_o(s),0,1,1,W,_M());CL=[];co_=C.ke;C.ke=lambda*z,o=co_,q=CL:(o(*z),q.append((z[0],z[2])))[0];C.run_window();assert all(v<=W[k]for k,v in E_(C.m.T()))and CL==[(a,u)for a,u,p in S if all(p[k]<=W[k]for k in R(18))];o.update(stamp_claws=_K(S),stamp_kept=_K(CL),stamp_ok=1)
  elif i==2:r=R_(s);o=_d(f8_n=256,f8_hits=_S(iF(kw(r8(r),G_(r)&~1,G_(r),*q(r))[8],D8,T8)for _ in R(2)for q in(dg_(r)[3],)for _ in R(128)))
  elif i==3:
   r=R_(s);_,g,_,q=dg_(r);F=kp[g];G=G_(r);x,y,co=_e(),_e(),0
   while _K(y)<512:
    h=q(r)[0]
    if h not in y:y.add(h);g=(s0((h+G)&M)-h-F)&M;co+=g in x;x.add(g)
   o=_d(eqg_n=512,eqg_uniq=_K(x),eqg_co=co)
  B+=[rw_(i,o)]
 return B
iv=lambda d,x:(x&J1,((d^x)>>1)&x&J1)
_CS=((_b,50397184,_b,1,64),(_b,50397184,3<<30,0,32),(_b,0x7010000,_b,1,32),(3<<30,50397184,_b,1,32))
def r_(U,Y,Z,V,W,sp,cs,fb,p8,T,n8,n9,X,oL):
 h,n,o,y,a=_CS[U];a=a if V else 32;J,K=iv(3<<30,h);z,L=iv(0xfcff0000,n);A,N=iv(3<<30,o);_C[18]=(J,K,M,h);_E[20]=(z,L,M,n);_E[22]=(A,N,M,o);_E[23]=(_b if y else 0,0,M,0);_F[20],_F[22],_F[23]=z.bit_count(),A.bit_count(),y;_L[:]=[x for x in oL if h==_b or x[:3]!=(0,17,30)];B,C=sm_(W(f"smc{U}"if U else"smc"),TW,a)
 if B is _Q:return 0,0,0,0,0,0,[],0.0,0.0
 r=W(Y);p=m=q=s=t=0;u=hashlib.sha256();w=[]
 for b in R(a):
  f=_cp(B[b])
  if V:i,j=sp(r);v=kw([0]*8,0,0,i,j);f.w[10:12]=v[10:12];f.W[10:12]=k2(v)[10:12]
  else:f.w[12:16]=mx[12:16];f.W[12:16]=_O[12:16]
  D=X(r.choices(p8,k=2048))|(T.r(r)&n8);E=X(r.choices(Z,k=2048))|(T.r(r)&n9)
  for l in fn_(f,T,D,E):
   O,P,c,e,g=vs(f,T.g(D,l),T.g(E,l));assert O;p+=1;m+=P==1;u.update(P_("<24I",*(c+e)))
   if V:
    assert g[2]==i and g[3]==j and kw(c,*g)==e
    if U==0:
     assert _ft(c,e)==39;w+=[c]
     for k in cs:
      if k!=j and _h4(i,k,fb):
       q+=1;H=kw(c,g[0],g[1],i,k)
       if iF(H[8],D8,T8):
        s+=1;d=_ft(c,H);assert d>=18
        if d>19:I=(k-j)&M;assert((s0((e[3]+I)&M)-s0(e[3])-I)&M)!=0;t+=1
    else:Q,F,_=tj(c,e,23);S,G,_=tj(c,k2(e),23);assert(Q[22]^S[22],F[24]^G[24],F[26]^G[26])==(h,n,o)
 return p,m,q,s,t,B_(u.digest()[:6],"big"),w,(4*m/(2048*a))*(2.0**C),C
def _rm(Z):
 ik();e=Z["experiment_id"];u,a,j=mb_(M8,D8,T8),mb_(M9,D9,T9,1),mb_(M9,D9,T9,0);h=Sw(2048);K,L=h.b(~M8),h.b(~M9);F=lambda v:B_(P_("<2048Q",*v),"little");s0_=Z["trials"][0]["seed"];n=lambda t:R_(f"{e}|{t}|{s0_}");assert _K({c[:3]for c in _CS})==4;o=n("grp");w,N,O,P=dg_(o);x,Q,_,k=dg_(o);G=(w<<22)|F2;H=_v(_L);i=(n,P,O,G,u,h,K,L,F,H);S,f,T,U,V,l,y,z,Y=r_(0,"k",a,1,*i);p=0
 for s in(1,2,3):q=r_(s,f"k{s}",a,1,*i);p+=q[0];f+=q[1];z+=q[7]
 b=[0]*4
 for m,A in E_(y):
  for g in(0,1):
   r=R_(f"{e}|xc|{s0_}|{m}|{g}");W=r8(r)if g else A
   for _ in R(24):D,E=k(r);W9=r.choice(a)|(G_(r)&~M9);B=(CB+((x<<22)|F2)-W9)&M;X=r.choice(u)|(G_(r)&~M8);C=kw(A,0,B,D,E)[8];d=xd(kw(W,(C-((X&~1)|(C&1)))&M,B,D,E));b[g]+=d>0;b[g+2]+=d>1
 I=_d(hi=w,group=N,hits=S,c123_hits=p,cls01=f,disjoint_ok=1,mates=T,mates_f8=U,through19=V,xc_n=24*_K(y),xa18=b[0],xu18=b[1],xa20=b[2],xu20=b[3],digest48=l,**lg(z));q=r_(0,"p",j,0,*i);J=_d(xc_hi=x,xc_group=Q,hits=q[0],cls01=q[1],l2=round(q[8],6),digest48=q[5],**lg(q[7]));return[rw_(t["trial"],(I,J)[t["trial"]]if t["trial"]<2 else _Q)for t in Z["trials"]]
lg=lambda p:{"log2_tail":round(math.log2(p),6)}if p>0 else{}
def main():req=json.load(sys.stdin);eid=req["experiment_id"];f=_rt if eid=="r39-transplant-claw"else _rw2 if eid=="r39k4-window-small"else _rm;print(json.dumps({"schema_version":1,"trials":f(req)},sort_keys=1,separators=(",",":")))
if __name__=="__main__":main()