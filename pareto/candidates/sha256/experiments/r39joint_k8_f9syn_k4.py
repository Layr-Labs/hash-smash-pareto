import sys,json,math,random,struct,hashlib
M=0xFFFFFFFF;O1=(1<<256)-1;M3_=M|(M<<128);J0,J2,J3,J8,J1,J4,ML=0xFFFFF,(1<<22)-1,8388607,0xFFFFFFF,0x7FFFFFFF,0x1FFFFFFFFFF,2047<<20;NJ0,J6=O1^J0,(1<<64)-1
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,961987163,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,310598401,607225278,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0xfc19dc6,604807628,770255983,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x6ca6351,338241895,666307205,773529912,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,528734635,0x5be0cd19)
CV_PUB=(958857272,0x48b1db34,710078035,0x3ccebf95,205971788,468090574,0xc419180a,0xd107377e)
M_PUB=(0xe3da7e02,3300053,0xac6246b3,0x86b50b22,0xe958b1fe,626885407,0xef60aa41,863036707,0xf7793b56,5238984,4681481,485413692,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c)
_b=1<<30;KD=(0,)*8+(_b,0xf7801000,3<<30,0x601dcd4,0xffefe800,0,0,0)
TA=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9);TE=(0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4);TW=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
FC,E11B,K4CB,MV=9246644,369631745,0xe044c9da,440401920;FL22=FC&J2;NB=28;EN_MIN=30000000
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_S_CW9=(8,19,23);_TM=(65535,0xFF00FF,0xF0F0F0F,858993459,0x55555555);_TS=(16,8,4,2,1)
def _h(cv,w16):
 w=[*w16]+[0]*23
 for i in range(16,39):u,v=w[i-15],w[i-2];w[i]=(w[i-16]+(((u>>7)|(u<<25))^((u>>18)|(u<<14))^(u>>3))+w[i-7]+(((v>>17)|(v<<15))^((v>>19)|(v<<13))^(v>>10)))&M
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g&M))+K[r]+w[r])&M;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
RM=[0]*23600;_SP=0
_0,_1,_2,_3,_4,_5,_6,_7,_8,_9,_S,_T,_U,_v,_w_,_y_,_x_,_z_=(0,39,47,63,79,83,87,91,97,103,109,112,117,122,146,170,174,186)
_E0=(0,0,M,0);_U0=(_b,_b,M,_b);_C1=_U0+_E0*5
_E1=(0x80839d01,131072,M,0,524320,524288,M,524320,50397184,50397184,M,50397184)+_E0+_U0+(_b,0,M,0)
_P1=(0x9776869e,0x771adf7e,0xCC19E60C,0xF9983C0F)
_D1=(19<<22,692683787,0x40040020,268828960,0x44c20000,708614920,0,1<<28,83951616,0,256,0x80829c01)
_T1=(0x87ff000,50397184,0x87ff000,0xe000be60,536919648)
RM[0:191]=(*K,*IV,*KD,*M_PUB,*TA,*TE,*TW,*_CA,*_CB,*_CC,*_S_CW9,*_TM,*_TS,*_C1,*_E1,*_P1,*_D1,*_T1)
class Mach:
 __slots__="ob oe oo oa oz or_ ov oh z b p".split()
 def __init__(s,sp=None):s.ob=s.oe=s.oo=s.oa=s.oz=s.or_=s.ov=s.oh=s.z=s.b=0;s.p=_SP if sp is None else sp
 def clr(s):s.ob=s.oe=s.oo=s.oa=s.oz=s.or_=s.ov=s.oh=0
 def x(s,a,b):s.ob+=1;return a^b
 def a(s,a,b):s.ob+=1;return a&b
 def r(s,a,b):s.ob+=1;return a|b
 def n(s,a):return a^O1
 def ad(s,a,b):s.oa+=1;return(a+b)&O1
 def sb(s,a,b):s.oa+=1;return(a-b)&O1
 def ic(s,a):s.oa+=1;return(a+1)&O1
 def fsl(s,a,k):return(a<<k)&O1
 def fsr(s,a,k):return a>>k
 def frl(s,a,k):return((a<<k)|(a>>(256-k)))&O1
 def vsl(s,a,k):s.ov+=1;return(a<<k)&O1
 def vsr(s,a,k):s.ov+=1;return a>>k
 def vrl(s,a,k):s.ov+=1;k&=255;return((a<<k)|(a>>(256-k)))&O1
 def vrr(s,a,k):s.ov+=1;k&=255;return((a>>k)|(a<<(256-k)))&O1
 def ctz(s,a):s.oz+=1;return(a&-a).bit_length()-1 if a else 256
 def ne(s,a,b):s.oe+=1;return 1 if a!=b else 0
 def jz(s,a):s.oe+=1;s.or_+=1;return a==0
 def jnz(s,a):s.oe+=1;s.or_+=1;return a!=0
 def jeq(s,a,b):s.oe+=1;s.or_+=1;return a==b
 def jne(s,a,b):s.oe+=1;s.or_+=1;return a!=b
 def jge(s,a,b):s.oo+=1;s.or_+=1;return a>=b
 def jlt(s,a,b):s.oo+=1;s.or_+=1;return a<b
 def ld(s,a,i,R=RM):s.oa+=1;s.oo+=1;s.or_+=1;return R[a+i]
 def st(s,a,i,v,R=RM):s.oa+=1;s.oo+=1;s.or_+=1;R[a+i]=v
 def rnd256(s,orc):return orc()
 def h(s,c,w):
  s.oh+=1;o=s.r(23584,s.b);s.b=s.x(s.b,8);L,S=s.ld,s.st
  for i,v in enumerate(_h([L(c,j)for j in range(8)],[L(w,j)for j in range(16)])):S(o,i,v)
  return o
 def gates(s):return 256*s.ob+511*s.oe+1021*s.oo+1274*s.oa+1526*s.oz+1532*s.or_+6144*s.ov+67133*s.oh
 def tup(s):return(s.ob,s.oe,s.oo,s.oa,s.oz,s.or_,s.ov,s.oh)
 def a3(s,a,b):s.oa+=1;s.ob+=1;return(a+b)&M
 def s3(s,a,b):s.oa+=1;s.ob+=1;return(a-b)&M
 def S0(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>2)^(d>>13)^(d>>22))&M
 def S1(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>6)^(d>>11)^(d>>25))&M
 def s0(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>7)^(d>>18)^(v>>3))&M3_
 def s1(s,v):s.ob+=3;d=v|((v<<32)&O1);return((d>>17)^(d>>19)^(v>>10))&M
 def CH(s,e,f,g):s.ob+=4;return(e&f)^((e^M)&g)
 def MJ(s,a,b,c):s.ob+=4;return(a&b)^(c&(a^b))
 def iF(s,w,D,T):return s.jeq(s.s3(s.s0(s.a3(w,D)),s.s0(w)),T)
 def iF11(s,w):d=s.s3(s.s0(s.a3(w,D11)),s.s0(w));return s.jeq(d,T11A)or s.jeq(d,T11B)
 def fa(s,u,v,c):s.ob+=5;t=u^v;return t^c,((t&(v^c))^v)
 def my(s,u,v):s.ob+=3;return v^(s.z&(u^v))
 def x3(s,u,v,w):s.ob+=2;return u^v^w
 def ax(s,u,v,w):s.ob+=2;return u&(v^w)
 def ops(s):return s.a,s.r,s.x,s.ad,s.sb,s.ld,s.st,s.jz,s.jnz,s.jlt,s.jge,s.jeq,s.ic,s.vsl,s.vsr,s.fsl,s.fsr
 def za(s,n):
  b=s.p;s.p=s.ad(s.p,n)
  if s.jlt(23500,s.p):raise MemoryError
  _z(s,b,n);return b
def _z(m,a,n):
 j=0
 while m.jlt(j,n):m.st(a,j,0);j=m.ic(j)
def _p(m,s,q):
 w=t=0
 while m.jlt(t,8):w=m.r(w,m.vsl(m.ld(s,m.r(m.fsl(q,3),t)),m.fsl(t,5)));t=m.ic(t)
 return w
def _y(m,g,k):return m.a(m.vsr(m.ld(KQ,g),m.fsl(k,5)),M)
def _m(m,a,b):
 r=0
 while m.jnz(b):
  if m.jnz(m.a(b,1)):r=m.ad(r,a)
  a=m.fsl(a,1);b=m.fsr(b,1)
 return r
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
 L,e,a=m.ld,m.a3,m.s3;c=e(f,C11);b=a(CA10,m.MJ(L(_4,1),L(_4,0),f));d=a(a(a(a(e(W3_,L(_5,2)),L(_4,2)),m.S1(L(_5,1))),m.CH(L(_5,1),L(_5,0),c)),L(_0,10));return a(b,d),f,c,b,a(a(d,W3_),b)
def _ks(m,i,sd,x,K_,T_,A7,E1,L_,fb,B_,LA,LN):
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,C,D,F=m.ops();on,op,G,o,p,H,J,u=B_;s=F(sd,7);v=a(sd,127);M=a(v,1);R=a(F(v,1),1);O=a(F(v,2),1);g=B(s,1);P=A(D(s,7),D(i,2));U=A(D(s,5),A(s,i));V=L(LN,U);h=A(P,4);l=L(LN,I(U));k=0
 while T(k,V):S(G,L(LA,A(P,k)),a(C(v,A(3,k)),1));k=I(k)
 W=L_ if N(x)else 0;Y=X(T_,L_)if N(X(x,M))else T_;Z=r(A7,W)if N(a(C(L(_4,0),i),1))else a(A7,W);Q=E1 if N(a(C(L(_5,0),i),1))else Y;d=X(X(L_,Z),X(Q,L_ if N(X(R,a(C(fb,i),1)))else 0));e=X(K_,L_)if N(X(x,O))else K_;k=0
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
def _c(m,k):
 a,r,A,B,L,S,T,E,I,i,f,j=m.a,m.r,m.ad,m.sb,m.ld,m.st,m.jlt,m.jeq,m.ic,m.vsl,m.fsl,m.fsr;d=m.za(4);e=b=c=0
 while T(e,3):
  h=a(A(A(k,B(e,1)),A(f(B(b,1),3),f(c,8))),1023);g=j(h,8);S(d,g,r(L(d,g),i(1,a(h,255))));c=I(c)
  if E(c,4):
   c=0;b=I(b)
   if E(b,3):b=0;e=I(e)
 return d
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
 m=Mach(191);a,r,X,A,B,L,S,z,N,T,G,E,I,U,V,P,Q=m.ops();O,Y,Z=m.a3,m.s3,m.za;M22,M1,M2=J2,127<<22,7<<29;global _SP,D8,D9,D10,D11,T8,T9,T10,T11A,T11B,G16,W7,R2M,CB,TC,C11,CA10,W11C,W2_,W3_,WC,RI,FS,TM,TH,VM,KN,KC,_BT,_BH,KT,KF,KQ,KL,KB,KP,KM,K_B,KU,KE,FM,K_K,KF_
 def z4(n):u=Z(4);S(u,0,Z(n));S(u,1,Z(n));S(u,2,Z(n));S(u,3,Z(n));return u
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
 def s1ab(D):
  LA,LN,SD,SN,SO=D;global K_B,KU,KE,KF_,KN,KC;uf,ut,V,e=Z(48),Z(4),z4(96),Z(192);av,at,aa,ae=L(V,0),L(V,1),L(V,2),L(V,3);sp0=m.p;ck,ca,J,nf,nt,l=Z(1536),Z(1536),0,0,0,0
  while 1:
   a3=Y(r(E11B,l),C11)
   if m.iF11(Y(W11C,a3)):
    F,a3_,_,_,_=_kv(m,a3)
    if E(a(F,M1),MV):S(ck,J,F);S(ca,J,a3_);_,nf=_ui(m,uf,nf,a(F,M22));_,nt=_ui(m,ut,nt,a(F,M2));J=I(J)
   l=a(B(l,K4CB),K4CB)
   if z(l):break
  _is(m,uf,nf);_is(m,ut,nt);k=0
  while T(k,nt):S(KT,k,L(ut,k));k=I(k)
  lk=Z(96);v=Z(8);d=0
  while T(d,nf):
   g=L(uf,d);h=i=0
   while T(i,J):
    if E(a(L(ck,i),M22),g):
     _,v3,v1,v6,v0=_kv(m,L(ca,i));key=r(r(a(v0,M22),P(a(v6,M22),22)),r(P(a(v3,M22),44),P(a(v1,M22),66)));q=fo=0
     while T(q,h):
      if E(L(lk,A(P(d,1),q)),key):fo=1;break
      q=I(q)
     if z(fo):p=A(P(d,1),h);S(lk,p,key);S(av,p,v0);S(at,p,v6);S(aa,p,v3);S(ae,p,v1);h=I(h)
     if E(h,2):break
    i=I(i)
   j=0
   while T(j,4):
    td=L(KT,j);c2=i=0
    while T(i,J):
     F=L(ck,i)
     if E(a(F,M22),g)and E(a(F,M2),td):S(v,c2,L(ca,i));c2=I(c2)
     i=I(i)
    _is(m,v,8);pw=k=0
    while T(k,8):pw=r(pw,U(L(v,k),P(k,5)));k=I(k)
    S(e,A(P(d,2),j),pw);j=I(j)
   d=I(d)
  m.p=sp0;pl,Fc,y,eh,ep=Z(88),Z(384),Z(384),Z(6912),Z(4096);B_=_B_(Z);on,op=B_[0],B_[1];sb,sf,sn,ss,sm,n0,l0,c_,vx,W,fm=Z(24),Z(24),Z(24),Z(160),Z(160),Z(768),Z(16),Z(2),Z(256),Z(32),Z(1024);_mp(m,V,0,96,22,pl);R=B(U(1,96),1);K,o2,s2,q=1,L(SO,22),L(SN,22),0
  while T(q,s2):S(y,L(SD,A(o2,q)),R);q=I(q)
  i=21
  while T(i,22):
   _z(m,Fc,384);bo=P(i,2);K_,T_,A7,E1=L(pl,bo),L(pl,I(bo)),L(pl,A(bo,2)),L(pl,A(bo,3));oi,ni,rc,q=L(SO,i),L(SN,i),T(i,18),0
   while T(q,ni):
    o=L(SD,A(oi,q));w=h0=h1=x_=0
    while T(x_,2):
     nc_,t=_ks(m,i,o,x_,K_,T_,A7,E1,R,FC,B_,LA,LN),0
     while T(t,nc_):
      n=L(on,t);H=a(L(op,t),L(y,n))
      if N(H):
       w=r(w,H)
       if rc:
        if z(x_):S(ep,K,r(P(H,32),r(n,P(h0,16))));h0=K
        else:S(ep,K,r(P(H,32),r(n,P(h1,16))));h1=K
        K=I(K)
      t=I(t)
     x_=I(x_)
    if N(w):
     S(Fc,o,w)
     if rc:S(eh,A(A(P(i,8),P(i,7)),o),r(h0,P(h1,16)))
    q=I(q)
   q=0
   while T(q,384):S(y,q,L(Fc,q));q=I(q)
   i=B(i,1)
  r0=r(L(y,0),r(L(y,128),L(y,256)));b=x=up=d=0
  while T(d,nf):
   mkf=a(r0,U(3,P(d,1)))
   if z(mkf):d=I(d);continue
   g=L(uf,d);S(KF,b,g);S(KL,b,O(O(g,MV),W7));S(KB,b,x);j=0
   while T(j,4):S(KQ,A(P(b,2),j),L(e,A(P(d,2),j)));j=I(j)
   _z(m,fm,1024);M=s=0
   while T(s,3):
    o=P(s,7);v0=a(L(y,o),mkf)
    if N(v0):S(ss,M,o);S(sm,M,v0);M=I(M)
    s=I(s)
   f=0
   if N(M):S(sb,0,0);S(sf,0,0);S(sn,0,M);f=1
   while N(f):
    f=B(f,1);G,pf,cn=L(sb,f),L(sf,f),L(sn,f)
    if E(G,18):p=Q(pf,8);S(fm,p,r(L(fm,p),U(1,a(pf,255))));continue
    so,eo=P(f,3),A(P(G,8),P(G,7));S(c_,0,0);S(c_,1,0);q=0
    while T(q,cn):
     o,mk=L(ss,A(so,q)),L(sm,A(so,q));e_=L(eh,A(eo,o));c=0
     while T(c,2):
      pe=a(e_,65535)if z(c)else Q(e_,16);no,lo,u=A(P(c,8),P(c,7)),P(c,3),L(c_,c)
      while N(pe):
       ew=L(ep,pe);H=a(mk,Q(ew,32))
       if N(H):
        n=a(ew,65535);nx=A(no,n);pv=L(n0,nx)
        if z(pv):S(l0,A(lo,u),n);u=I(u)
        S(n0,nx,r(pv,H))
       pe=a(Q(ew,16),65535)
      S(c_,c,u);c=I(c)
     q=I(q)
    c=1
    while T(c,2):
     u=L(c_,c)
     if N(u):
      do,no,lo,q=P(f,3),A(P(c,8),P(c,7)),P(c,3),0
      while T(q,u):n=L(l0,A(lo,q));nx=A(no,n);S(ss,A(do,q),n);S(sm,A(do,q),L(n0,nx));S(n0,nx,0);q=I(q)
      S(sb,f,I(G));S(sf,f,r(pf,U(1,G))if N(c)else pf);S(sn,f,u);f=I(f)
     c=B(c,1)
   C=wi=0
   while T(wi,1024):
    w=L(fm,wi)
    while N(w):
     G=m.ctz(w);lo=a(w,B(0,w));S(vx,C,r(P(wi,8),G));C=I(C);up=I(up);w=X(w,lo)
     if E(C,256):x=fpl(vx,256,W,x);C=0
    wi=I(wi)
   if N(C):x=fpl(vx,C,W,x)
   b=I(b);d=I(d)
  S(KB,b,x);KF_,KN,KC,K_B,KU,KE=b,P(b,2),P(b,5),x,up,up
 def s2ab(D):
  LA,LN,SD,y,SO=D;global K_K;F,H,lk,hk,hb=z4(52),z4(16),Z(52),Z(16),Z(16);C=E=f=0
  while T(f,KF_):
   J=0
   while T(J,4):
    g=A(P(f,2),J);c=0
    while T(c,8):
     _,v3,v1,v6,v0=_kv(m,_y(m,g,c));li,C=_ui(m,lk,C,r(r(a(v0,M22),P(a(v6,M22),22)),r(P(a(v3,M22),44),P(a(v1,M22),66))));h,E=_ui(m,hk,E,r(r(Q(v0,22),P(Q(v6,22),10)),r(P(Q(v3,22),20),P(Q(v1,22),30))))
     S(L(F,0),li,v0);S(L(F,1),li,v6);S(L(F,2),li,v3);S(L(F,3),li,v1);S(L(H,0),h,v0);S(L(H,1),h,v6);S(L(H,2),h,v3);S(L(H,3),h,v1);S(hb,h,J);c=I(c)
    J=I(J)
   f=I(f)
  K,O,Ll,Lh=Z(88),Z(40),B(U(1,C),1),B(U(1,E),1);_mp(m,F,0,C,22,K);_mp(m,H,22,E,10,O);B_=_B_(Z);on,op=B_[0],B_[1];fw,nf,fa,n,W32,s=Z(2688),Z(2688),Z(384),Z(384),_r2(m,1),0
  while T(s,3):
   b=P(s,7);S(fa,b,1);e=A(P(b,2),A(P(b,1),b));w=0
   while T(w,7):S(fw,A(e,w),W32);w=I(w)
   s=I(s)
  i=0
  while T(i,22):
   _z(m,n,384);e=P(i,2);K_,T_,A7,E1=L(K,e),L(K,I(e)),L(K,A(e,2)),L(K,A(e,3));oi,ni,q=L(SO,i),L(y,i),0
   while T(q,ni):
    b=L(SD,A(oi,q))
    if z(L(fa,b)):q=I(q);continue
    so=A(P(b,2),A(P(b,1),b));o=0
    while T(o,2):
     nc,t=_ks(m,i,b,o,K_,T_,A7,E1,Ll,FC,B_,LA,LN),0
     while T(t,nc):
      ns,d=L(on,t),L(op,t);no=A(P(ns,2),A(P(ns,1),ns))
      if z(L(n,ns)):
       S(n,ns,1);w=0
       while T(w,7):S(nf,A(no,w),0);w=I(w)
      while N(d):l=m.ctz(d);lo=a(d,B(0,d));wi,sh=Q(l,3),P(a(l,7),5);v=a(V(L(fw,A(so,wi)),sh),M);ix=A(no,wi);S(nf,ix,A(L(nf,ix),U(v,sh)));d=X(d,lo)
      t=I(t)
     o=I(o)
    q=I(q)
   q=0
   while T(q,384):
    ac=L(n,q);S(fa,q,ac)
    if N(ac):
     qo=A(P(q,2),A(P(q,1),q));w=0
     while T(w,7):S(fw,A(qo,w),L(nf,A(qo,w)));w=I(w)
    q=I(q)
   i=I(i)
  o2,s2=L(SO,22),L(y,22);u=Z(80);q=0
  while T(q,s2):
   b=L(SD,A(o2,q))
   if N(L(fa,b)):
    so=A(P(b,2),A(P(b,1),b));x=l=0
    while T(l,C):x=A(x,a(V(L(fw,A(so,Q(l,3))),P(a(l,7),5)),M));l=I(l)
    S(u,q,x)
   q=I(q)
  eh,bx,R,bm,W,k=Z(1600),Z(2200),Z(2200),Z(384),1,0
  while T(k,10):
   i=A(22,k);o1,s1,q=L(SO,I(i)),L(y,I(i)),0
   while T(q,s1):S(bm,L(SD,A(o1,q)),q);q=I(q)
   e=P(k,2);K_,T_,A7,E1=L(O,e),L(O,I(e)),L(O,A(e,2)),L(O,A(e,3));oi,ni,p=L(SO,i),L(y,i),0
   while T(p,2):
    fb,ho,q=U(p,i),A(P(A(P(k,1),p),6),P(A(P(k,1),p),4)),0
    while T(q,ni):
     b=L(SD,A(oi,q));hd=o=0
     while T(o,2):
      nc,t=_ks(m,i,b,o,K_,T_,A7,E1,Lh,fb,B_,LA,LN),0
      while T(t,nc):
       S(bx,W,r(L(bm,L(on,t)),P(hd,8)));d=L(op,t);mw=0
       while N(d):l=m.ctz(d);lo=a(d,B(0,d));mw=r(mw,U(65535,P(l,4)));d=X(d,lo)
       S(R,W,mw);hd=W;W=I(W);t=I(t)
      o=I(o)
     S(eh,A(ho,q),hd);q=I(q)
    p=I(p)
   k=I(k)
  rc,W1,bw,nb,Y,n=_c(m,Q(FC,22)),_r2(m,65537),Z(80),Z(80),Z(80),Z(80);s3=L(y,32);nk=j=0
  while T(j,1024):
   if z(a(V(L(rc,Q(j,8)),a(j,255)),1)):j=I(j);continue
   _z(m,Y,80);q=0
   while T(q,s3):S(Y,q,1);S(bw,q,W1);q=I(q)
   k=9
   while T(k,10):
    _z(m,n,80);ni,p=L(y,A(22,k)),a(V(j,k),1);ho,q=A(P(A(P(k,1),p),6),P(A(P(k,1),p),4)),0
    while T(q,ni):
     ed=L(eh,A(ho,q))
     while N(ed):
      ev=L(bx,ed);ni_=a(ev,255)
      if N(L(Y,ni_)):
       if z(L(n,q)):S(n,q,1);S(nb,q,0)
       S(nb,q,A(L(nb,q),a(L(bw,ni_),L(R,ed))))
      ed=Q(ev,8)
     q=I(q)
    q=0
    while T(q,80):
     ac=L(n,q);S(Y,q,ac)
     if N(ac):S(bw,q,L(nb,q))
     q=I(q)
    k=B(k,1)
   tt=mk=q=0
   while T(q,s2):
    fc=L(u,q)
    if N(fc)and N(L(Y,q)):
     bv=L(bw,q);l=0
     while T(l,E):
      b_=a(V(bv,P(l,4)),65535)
      if N(b_):tt=A(tt,_m(m,fc,b_));mk=r(mk,U(1,L(hb,l)))
      l=I(l)
    q=I(q)
   if G(tt,EN_MIN):wi=Q(j,6);S(FM,wi,r(L(FM,wi),U(mk,P(a(j,63),2))));nk=I(nk)
   j=I(j)
  K_K=nk
 D8,D9,D10,D11=L(_2,8),L(_2,9),L(_2,10),L(_2,11);T8,T9,T10,T11A,T11B=L(_z_,0),L(_z_,1),L(_z_,2),L(_z_,3),L(_z_,4);d=_3;F=m.s0;G16=O(O(O(L(d,0),F(L(d,1))),Y(L(d,9),D9)),m.s1(L(d,14)));W7=O(O(O(L(d,1),F(L(d,2))),Y(L(d,10),D10)),m.s1(L(d,15)));RI,j=Z(NB),0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(V(l,j),1)):w=r(w,U(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 FS=Z(128);i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=VM=k=h=0
 while T(k,6):TM=r(TM,U(1023,A(h,31)));TH=r(TH,U(1,A(h,41)));VM=r(VM,U(1,A(h,40)));h=A(h,42);k=I(k)
 p,e,C,a3=L(_4,0),L(_4,1),L(_4,2),L(_4,3);o,x,K,R=L(_5,0),L(_5,1),L(_5,2),L(_5,3);R2M=a(X(x,O(O(Y(x,m.S1(o)),m.S1(X(o,D8))),D9)),M);H=Y(e,m.S0(p));J=Y(Y(Y(x,e),m.S1(o)),L(_0,9));CB=Y(J,H);TC=O(CB,FC);C11=Y(Y(a3,m.S0(C)),m.MJ(C,e,p));CA10=Y(C,m.S0(e))
 W11C=Y(Y(Y(Y(Y(R,a3),C11),m.S1(K)),m.CH(K,x,o)),L(_0,11));W2_=m.s1(L(_6,2));W3_=m.s1(L(_6,3));WC=Z(9);S(WC,0,p);S(WC,1,H);S(WC,2,CA10);S(WC,3,C11);S(WC,4,a(e,p));S(WC,5,X(e,p));S(WC,6,J);S(WC,7,o);S(WC,8,X(o,M));KQ,KT,KF,KL,KB,KP,KM,FM=Z(104),Z(4),Z(26),Z(26),Z(27),Z(2340),Z(130),Z(16);_SP=m.p
 D=_id(m);y=m.p;s1ab(D);m.p=y;s2ab(D);m.p=_SP;_BT=m.tup();_BH=m.oh
_init_setup()
def _j(m,f,g,w,d,c,e,h):
 L,S,A,B,I,b,a=m.ld,m.st,m.ad,m.sb,m.ic,m.a3,m.s3;i=0
 while m.jlt(i,4):S(d,A(i,e),L(f,i));S(c,A(i,e),L(g,i));i=I(i)
 r=A(e,3)
 while m.jge(r,4):q=L(d,B(r,1));x=b(b(a(L(c,r),L(d,r)),m.S0(q)),m.MJ(q,L(d,B(r,2)),L(d,B(r,3))));S(d,B(r,4),x);y=L(c,B(r,1));S(c,B(r,4),a(a(a(a(a(L(c,r),x),m.S1(y)),m.CH(y,L(c,B(r,2)),L(c,B(r,3)))),L(_0,A(B(r,4),h))),L(w,B(r,4))));r=B(r,1)
def _f(m,A,E,w,r,k):
 L,S,a,i=m.ld,m.st,m.a3,m.ad;q=L(E,i(r,3));p=L(A,i(r,3));t=a(a(a(a(L(E,r),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(_0,i(r,k))),L(w,r));S(E,i(r,4),a(L(A,r),t));S(A,i(r,4),a(t,a(m.S0(p),m.MJ(p,L(A,i(r,2)),L(A,i(r,1))))))
def _N(m,A,E,w,r,k,v):
 L,a,i=m.ld,m.a3,m.ad;q=L(E,i(r,3));t=a(a(a(a(L(A,r),L(E,r)),m.S1(q)),m.CH(q,L(E,i(r,2)),L(E,i(r,1)))),L(_0,i(r,k)));m.st(w,r,m.s3(v,t))
def _mk(m,x,y,t,o):L,A=m.ld,m.ad;return m.jeq(m.a(x,L(t,o)),L(t,m.ic(o)))and m.jeq(m.a(m.x(x,y),L(t,A(o,2))),L(t,A(o,3)))
def _V(m,l,n,f,h,j,k,g):
 d,b,L,S,A,B,T,G,I=m.a3,m.s3,m.ld,m.st,m.ad,m.sb,m.jlt,m.jge,m.ic;t=23
 while G(t,16):S(f,B(t,16),b(b(b(L(f,t),m.s1(L(f,B(t,2)))),L(f,B(t,7))),m.s0(L(f,B(t,15)))));t=B(t,1)
 _j(m,l,n,f,j,k,16,0);i=0
 while T(i,4):S(g,i,L(j,B(3,i)));S(g,A(i,4),L(k,B(3,i)));i=I(i)
 i=0
 while T(i,16):S(h,i,d(L(f,i),L(_2,i)));i=I(i)
 c,e,a,i=m.h(g,f),m.h(g,h),1,0
 while T(i,8):
  if m.jne(L(c,i),L(e,i)):a=0
  i=I(i)
 return a
def stage1_sfs_search(m,H,J,K):
 a,r,X,A,B,L,S,z,N,T,G,E,I,_,p,s,_=m.ops();d,Z=m.a3,m.za;c,e,l,n,b,g,D,F,C=Z(12),Z(12),Z(12),Z(12),Z(24),Z(24),Z(20),Z(20),Z(8);f=0
 while T(f,J):
  x,y=m.rnd256(H),m.rnd256(H);i=0
  while T(i,4):h=s(i,5);u=a(p(x,h),M);v=a(p(x,A(h,128)),M);w=a(p(y,h),M);S(c,i,u);S(l,i,X(u,L(_x_,i)));S(e,i,v);S(n,i,X(v,L(_x_,A(i,4))));S(b,A(i,12),w);S(g,A(i,12),d(w,L(_2,A(i,12))));i=I(i)
  j=0
  while T(j,2):_N(m,c,e,A(b,16),j,16,L(_y_,j));S(g,A(j,16),L(b,A(j,16)));_f(m,c,e,A(b,16),j,16);_f(m,l,n,A(g,16),j,16);j=I(j)
  if E(X(L(c,4),L(l,4)),L(_x_,8))and E(X(L(c,5),L(l,5)),L(_x_,9))and E(X(L(e,4),L(n,4)),L(_x_,10))and E(X(L(e,5),L(n,5)),L(_x_,11)):break
  f=I(f)
 f=0
 while T(f,K):
  x,y=m.rnd256(H),m.rnd256(H);i=0
  while T(i,4):S(b,A(i,8),a(p(y,s(i,5)),M));i=I(i)
  t=1;i=0
  while T(i,3):
   if z(m.iF(L(b,A(8,i)),L(_2,A(8,i)),L(_z_,i))):t=0
   i=I(i)
  if z(m.iF11(L(b,11))):t=0
  j=0
  while T(j,6):
   k=A(2,j);o=s(j,2);q=A(k,4);v=r(a(p(x,s(j,5)),m.n(L(_w_,o))),L(_w_,I(o)));_N(m,c,e,A(b,16),k,16,a(v,M));S(g,A(18,j),L(b,A(18,j)));_f(m,c,e,A(b,16),k,16);_f(m,l,n,A(g,16),k,16)
   if z(_mk(m,L(c,q),L(l,q),_v,o))or z(_mk(m,L(e,q),L(n,q),_w_,o)):t=0
   j=I(j)
  if N(t)and N(_V(m,c,e,b,g,D,F,C)):return 1,C,b,g
  f=I(f)
 return 0,0,0,0
def stage2_id351_search(m,ba,be,ca,ce,w0,orc,nt,ne,nl,mx=10000):
 a,r,X,A,B,L,S,z,_,T,G,E,I,_,vr,fl,fr=m.ops();g,b,Z,U,o,p,s=m.a3,m.s3,m.za,m.S0,m.S1,m.CH,m.MJ;c,h,pa,F,V,w2,H,e=Z(12),Z(8),Z(8),Z(8),Z(4),Z(4),Z(1024),Z(16);C=P=Q=D=R=d=0
 while T(d,nt):
  r0=0 if z(d)else m.rnd256(orc);j=0
  while T(j,4):v=L(w0,j)if z(d)else a(vr(r0,fl(j,5)),M);S(V,j,v);S(w2,j,g(v,L(_2,A(12,j))));j=I(j)
  _j(m,ba,be,V,c,h,4,12);_j(m,ca,ce,w2,pa,F,4,12);l,t,W,e3,Y,J,f2=L(h,0),L(h,1),L(h,2),L(h,3),L(F,0),L(F,1),L(F,2)
  if z(a(fr(l,30),1))and E(Y,X(l,L(_2,8)))and E(J,g(g(b(t,o(l)),o(Y)),L(_2,9))):
   n=a(X(t,J),M);pc=k=0
   while T(k,32):pc=A(pc,a(vr(n,k),1));k=I(k)
   if m.jne(pc,8):d=I(d);continue
   tc=b(b(b(f2,W),b(o(J),o(t))),L(_2,10));fo=u=0
   while 1:
    if E(b(p(J,Y,u),p(t,l,u)),tc):C=u;fo=1;break
    u=a(B(u,n),n)
    if z(u):break
   if z(fo):d=I(d);continue
   if G(R,mx):break
   R=I(R);j=3
   while T(j,4):S(c,A(j,4),L(c,j));j=B(j,1)
   j=3
   while T(j,4):q=L(c,A(j,3));S(c,j,g(g(b(L(h,j),L(c,A(j,4))),U(q)),s(q,L(c,A(j,2)),L(c,A(j,1)))));j=B(j,1)
   N,a1,a2,a3=L(c,0),L(c,1),L(c,2),L(c,3);c1=b(b(a3,U(a2)),s(a2,a1,N));wc=b(b(b(b(b(e3,a3),c1),o(W)),p(W,t,l)),L(_0,11));c0=b(a2,U(a1));K=X(n,M);st=r(a(0x9e3779b9,K),a(K,B(0,K)));w=y=f=i=0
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
    while T(j,4):S(e,j,L(V,j));S(e,A(j,4),L(c,j));S(e,A(j,8),L(h,j));j=I(j)
    S(e,12,C);S(e,13,n);S(e,14,Q);S(e,15,D)
  d=I(d)
 return C,P,Q,D,e
def step_syn_fixed(m,z,km):
 x,a,r,n,F,Y,X,W=m.x,m.a,m.r,m.n,m.fa,m.my,m.x3,m.ax;b,c,h,J,K,w,y,A,d,i,j,B,e,f,C,g,l,o,p,q,D,E,H,s,t,I,u,v=z;m.z=b
 pa,pf,sb,sm,st,t3,tc,tn,ty,u9,pg,pr,q2,qb,qm,qx,s6,s8,s9,sa,sc,sd,se,sf,sg,sh,si,sj,sk,sl,k30,k31,cc,pb,sn,so,sp,sq,sr,ss,su,sv,sw,sx,pc,sy,sz,t0,t1,t2,t4,t5,t6,t7,t8,pd,t9,ta,tb,pe,td,te,tf,tg,th,ti,tj,tk,tl,tm,to,tp,tq,tr,ts,tt,tu,tv,tw,tx,tz,u0,u1,u2,u3,u4,u5,u6,u7,u8,ua,ub,uc,k93,k94,ud,ue,uf,ug,uh,ph,pi,pj,pk,pl,pm,pn,po,pp,pq,ps,pt,pu,pv,pw,px,py,pz,q0,q1,q3,q4,q5,q6,k124,k125,q7,q8,q9,qa,qc,qd,qe,qf,qg,qh,qi,qj,qk,ql,qn,qo,qp,qq,qr,qs,qt,qu,qv,qw,qy,qz,s0,s1,s2,k155,k156,s3,s4,s5,s7=km
 L=X(h,d,s3);a0=X(g,d,s4);a4=X(d,i,s5);aq=x(s7,d);a9=x(pb,c);ll=a(pb,c);M,dy=F(h,sn,ll);V,e2=F(J,so,dy);am,eg=F(K,sp,e2);an,f3=F(w,sq,eg);a1,fr=F(y,sr,f3);a2,gn=F(A,ss,fr);a3,h9=F(d,su,gn);ao,hu=F(i,sv,h9);ap,ie=F(j,sw,hu);a5,bb=F(B,sx,ie);a6=x(bb,pc);ja=a(bb,pc);a7,js=F(f,sy,ja);a8,l3=F(C,sz,js);aa,ld=F(g,t0,l3);ab,lm=F(l,t1,ld);ac,lr=F(o,t2,lm);ad,o7=F(p,t4,lr);ae,oq=F(q,t5,o7);af,cd=F(D,t6,oq);N,cw=F(E,t7,cd);O,ar=F(H,t8,cw);ai=x(ar,pd);di=a(ar,pd);aj,dv=F(t,t9,di);P,dw=F(I,ta,dv);R,at=F(u,tb,dw);S=x(at,pe);dx=a(at,pe);T,dz=F(e,td,dx);U,e0=F(c,te,dz);ak,e1=F(s,tf,e0);al=x(e1,x(tg,v));au=X(f,h,H);av=x(C,J);aw=x(g,K);ax=x(p,A);ay=x(q,d);az=x(D,i);b0=x(j,E);b1=x(B,H);b2=x(C,I);b3=x(c,H);b4=x(t,J);b5=x(I,K);b6=x(P,x(a1,a5));e3=x(R,x(a2,a6));e4=x(S,x(a3,a7));e5=x(T,x(ao,a8));e6=x(U,x(ap,aa));e7=x(ak,x(a5,ab));e8=x(al,x(a6,ac));e9=X(a7,ad,cc);ea=x(a9,x(a8,ae));eb=x(M,x(aa,af));b7=x(V,x(ab,N));ec=x(am,x(ac,O));ed=x(an,x(ad,ai));ee=x(a1,x(ae,aj));ef=x(a2,x(af,P));eh=x(a3,x(N,R));ei=x(ao,x(O,S));ej=x(ap,x(ai,T));ek=x(a5,x(aj,U));el=x(a6,x(P,ak));em=x(a7,x(R,al));en=x(a8,x(S,cc));eo=x(aa,x(a9,T));ep=x(ab,x(M,U));eq=x(ac,x(V,ak));er=x(ad,x(am,al));es=x(ae,x(an,cc));et=x(af,x(a9,a1));eu=x(N,x(M,a2));ev=a(x(a9,q7),ud);ew=a(x(M,q8),ue);ex=a(x(V,q9),uf);ey=a(x(am,qa),ug);ez=a(x(an,qc),uh);f0=a(x(a1,qd),ph);f1=a(x(a2,qe),pi);f2=a(x(a3,qf),pj);f4=a(x(ao,qg),pk);b8=a(x(ap,qh),pl);f5=a(x(a5,qi),pm);f6=a(x(a6,qj),pn);f7=a(x(a7,qk),po);f8=a(x(a8,ql),pp);f9=a(x(aa,qn),pq);fa=a(x(ab,qo),ps);fb=a(x(ac,qp),pt);fc=a(x(ad,qq),pu);fd=a(x(ae,qr),pv);fe=a(x(af,qs),pw);ff=a(x(N,qt),px);fg=a(x(O,qu),py)
 fh=a(x(ai,qv),pz);fi=a(x(aj,qw),q0);fj=a(x(P,qy),q1);fk=a(x(R,qz),q3);fl=a(x(S,s0),q4);fm=a(x(T,s1),q5);fn=a(n(c),th);fo=a(n(h),ti);fp=a(n(J),tj);fq=a(n(K),tk);fs=a(n(w),tl);ft=a(n(y),tm);fu=a(n(A),to);fv=a(n(d),tp);fw=a(n(i),tq);fx=a(n(j),tr);fy=a(n(B),ts);fz=a(n(f),tu);g0=a(n(C),tv);g1=a(n(g),tw);g2=a(n(l),tx);g3=a(n(o),tz);g4=a(n(p),u0);g5=a(n(q),u1);g6=a(n(D),u2);g7=a(n(E),u3);g8=a(n(H),u4);g9=a(n(t),u6);ga=a(n(I),u7);gb=a(n(u),u8);gc=a(n(e),ub);b9=x(au,b6);gd=a(au,b6);ge,gf=F(av,e3,ev);gg,gh=F(x(aw,t),e4,ew);gi,gj=F(X(l,w,I),e5,ex);gk,gl=F(X(o,y,u),e6,ey);gm,go=F(ax,e7,ez);gp,gq=F(x(ay,e),e8,f0);gr,gs=F(x(az,c),e9,f1);gt,gu=F(x(b0,s),ea,f2);gv,gw=F(x(b1,v),eb,f4);gx=a(b7,b8);gy,gz=F(X(f,t,c),ec,f5);h0,h1=F(x(b2,h),ed,f6);h2,h3=F(X(g,u,J),ee,f7);h4,h5=F(x(l,K),ef,f8);h6,h7=F(X(e,o,w),eh,f9);h8,ha=F(X(c,p,y),ei,fa);hb,hc=F(X(q,s,A),ej,fb);hd,he=F(X(D,v,d),ek,fc);hf,hg=F(x(E,i),el,fd);hh,hi=F(x(b3,j),em,fe);hj,hk=F(x(B,h),en,ff);hl,hm=F(b4,eo,fg);hn,ho=F(x(b5,f),ep,fh);hp,hq=F(X(u,w,C),eq,fi);hr,hs=F(x(g,y),er,fj);ht,hv=F(X(e,A,l),es,fk);hw,hx=F(X(c,d,o),et,fl);hy,hz=F(X(s,i,p),eu,fm);i0=x(a(x(U,s2),q6),x(X(j,v,q),x(O,x(V,a3))));ba=x(b9,pa);i1=a(b9,pa);i2,i3=F(ge,gd,pf);i4,i5=F(gg,gf,sb);i6,i7=F(gi,gh,sm);i8,i9=F(gk,gj,st);ia,ib=F(gm,gl,t3);ic,id=F(gp,go,tc);ig,ih=F(gr,gq,tn);ii,ij=F(gt,gs,ty);ik,il=F(gv,gu,u9);im,io=F(x(b7,b8),gw,pg);ip,iq=F(gy,gx,pr);ir,it=F(h0,gz,q2);iu,iv=F(h2,h1,qb);iw,ix=F(h4,h3,qm);iy,iz=F(h6,h5,qx);j0,j1=F(h8,h7,s6);j2,j3=F(hb,ha,s8);j4,j5=F(hd,hc,s9);j6,j7=F(hf,he,sa);j8,j9=F(hh,hg,sc);jb,jc=F(hj,hi,sd);jd,je=F(hl,hk,se);jf,jg=F(hn,hm,sf)
 jh,ji=F(hp,ho,sg);jj,jk=F(hr,hq,sh);jl,jm=F(ht,hs,si);jn,jo=F(hw,hv,sj);jp,jq=F(hy,hx,sk);jr,bc=F(i2,i1,fn);jt,bd=F(i4,i3,fo);ju,be=F(i6,i5,fp);jv,bf=F(i8,i7,fq);jw,bg=F(ia,i9,fs);jx,bh=F(ic,ib,ft);jy,bi=F(ig,id,fu);jz,bj=F(ii,ih,fv);l0,bk=F(ik,ij,fw);l1,bl=F(im,il,fx);l2,bm=F(ip,io,fy);l4,bn=F(ir,iq,tt);l5,bo=F(iu,it,fz);bp,bq=F(iw,iv,g0);l6,br=F(iy,ix,g1);l7,bs=F(j0,iz,g2);l8,bt=F(j2,j1,g3);l9,bu=F(j4,j3,g4);la,bv=F(j6,j5,g5);lb,bw=F(j8,j7,g6);lc,bx=F(jb,j9,g7);le,by=F(jd,jc,g8);lf,bz=F(jf,je,u5);lg,c0=F(jh,jg,g9);c1,c2=F(jj,ji,ga);lh,c3=F(jl,jk,gb);li,c4=F(jn,jm,ua);lj,c5=F(jp,jo,gc);lk=x(a(n(c),uc),x(jq,X(hz,i0,sl)));c6=x(ax,J);c7=x(ba,a(n(x(ba,c6)),b));ln=a(c6,b);lo=Y(X(a0,d,K),jr);lp=a(n(c),b);c8,lq=F(lo,lp,ln);ls=Y(x(az,w),jt);lt=x(bc,a(n(x(bc,h)),b));c9,lu=F(ls,lt,lq);lv=Y(x(b0,y),ju);lw=x(bd,a(n(x(bd,J)),b));ca,lx=F(lv,lw,lu);ly=Y(x(b1,A),jv);lz=x(be,a(n(x(be,K)),b));cb,o0=F(ly,lz,lx);o1=Y(X(e,s,d),jw);o2=x(bf,a(n(x(bf,w)),b));o3,o4=F(o1,o2,o0);o5=Y(X(L,t,i),jx);o6=x(bg,a(n(x(bg,y)),b));o8,o9=F(o5,o6,o4);oa=Y(x(b2,j),jy);ob=x(bh,a(n(x(bh,A)),b));oc,od=F(oa,ob,o9);oe=Y(X(a4,g,B),jz);of=x(bi,a(n(x(bi,d)),b));og,oh=F(oe,of,od);oi=Y(X(l,v,e),l0);oj=x(bj,a(n(x(bj,i)),b));ok,ol=F(oi,oj,oh);om=Y(x(L,x(f,o)),l1);on=x(bk,a(n(x(bk,j)),b));oo,op=F(om,on,ol);os=Y(X(p,q,C),l2);ot=x(bl,a(n(x(bl,B)),b));ou,ov=F(os,ot,op);ow=Y(X(a0,aq,g),l4);ox=x(bm,a(n(x(bm,e)),b));oy,oz=F(ow,ox,ov);p0=Y(X(D,u,l),l5);p1=x(bn,a(n(x(L,bn)),b));p2,p3=F(p0,p1,oz);p4=x(bo,a(n(x(bo,C)),b));p5,p6=F(x(bp,a(n(x(bp,x(o,E))),b)),p4,p3);p7=Y(x(b3,p),l6);p8=x(bq,a(n(x(bq,g)),b));p9,ce=F(p7,p8,p6)
 cf=Y(x(a0,x(h,s)),l7);cg=x(br,a(n(x(br,l)),b));ch,ci=F(cf,cg,ce);cj=Y(x(b4,D),l8);ck=x(bs,a(n(x(bs,o)),b));cl,cm=F(cj,ck,ci);cn=Y(x(b5,E),l9);co=x(bt,a(n(x(bt,p)),b));cp,cq=F(cn,co,cm);cr=Y(X(a4,w,H),la);cs=x(bu,a(n(x(a0,bu)),b));ct,cu=F(cr,cs,cq);cv=Y(X(v,y,s),lb);cx=x(bv,a(n(x(bv,D)),b));cy,cz=F(cv,cx,cu);d0=Y(X(f,A,t),lc);d1=x(bw,a(n(x(bw,E)),b));d2,d3=F(d0,d1,cz);d4=Y(x(ay,I),le);ag=x(bx,a(n(x(bx,H)),b));d5=x(ag,a(x(d4,ag),x(d3,ag)));d6=Y(x(a4,x(aq,i)),lf);d7=x(by,a(n(x(by,s)),b));d8,d9=F(d6,d7,d5);da=Y(X(j,u,v),lg);db=x(bz,a(n(x(bz,t)),b));dc,dd=F(da,db,d9);ah=x(c0,a(n(x(c0,I)),b));de=x(x(c1,a(n(x(c1,x(B,f))),b)),ah);df=x(ah,W(de,dd,ah));dg=Y(X(c,e,q),lh);dh=x(c2,a(n(x(a4,c2)),b));dj,dk=F(dg,dh,df);dl=Y(x(aq,x(L,h)),li);dm=x(c3,a(n(x(c3,v)),b));dn,do=F(dl,dm,dk);dp=Y(x(av,u),lj);dq=x(c4,a(n(x(c4,f)),b));dr,ds=F(dp,dq,do);dt=Y(aw,lk);du=x(ds,x(dt,x(c5,a(n(x(c5,q)),b))))
 return (c7,c8,c9,ca,cb,o3,o8,oc,og,ok,oo,ou,oy,p2,p5,p9,ch,cl,cp,ct,cy,d2,d8,dc,dj,dn,dr,du),r(cb,r(ca,r(c9,r(c7,c8))))
def _ex5(m,R,o):
 a,r,f=m.a,m.r,m.frl;Z=a(R[27],o);u=lambda q:r(f(Z,1),a(q,o))
 Z=u(R[26]);Z=u(R[25]);Z=u(R[24]);Z=u(R[23]);Z=u(R[22]);Z=u(R[21]);Z=u(R[20]);Z=u(R[19]);Z=u(R[18]);Z=u(R[17]);Z=u(R[16]);Z=u(R[15]);Z=u(R[14]);Z=u(R[13]);Z=u(R[12]);Z=u(R[11]);Z=u(R[10]);Z=u(R[9]);Z=u(R[8]);Z=u(R[7]);Z=u(R[6]);Z=u(R[5]);return Z
def _ex0(m,R,o):
 a,r,f=m.a,m.r,m.frl;Z=a(R[27],o);u=lambda q:r(f(Z,1),a(q,o))
 Z=u(R[26]);Z=u(R[25]);Z=u(R[24]);Z=u(R[23]);Z=u(R[22]);Z=u(R[21]);Z=u(R[20]);Z=u(R[19]);Z=u(R[18]);Z=u(R[17]);Z=u(R[16]);Z=u(R[15]);Z=u(R[14]);Z=u(R[13]);Z=u(R[12]);Z=u(R[11]);Z=u(R[10]);Z=u(R[9]);Z=u(R[8]);Z=u(R[7]);Z=u(R[6]);Z=u(R[5]);Z=u(R[4]);Z=u(R[3]);Z=u(R[2]);Z=u(R[1]);Z=u(R[0]);return Z
def _il20(m,R,o,Z):
 a,x,f=m.a,m.x,m.frl;q=m.n(o);u=lambda p,t:x(p,a(x(p,t),o))
 return(u(R[0],Z),u(R[1],f(Z,255)),u(R[2],f(Z,254)),u(R[3],f(Z,253)),u(R[4],f(Z,252)),u(R[5],f(Z,251)),u(R[6],f(Z,250)),u(R[7],f(Z,249)),u(R[8],f(Z,248)),u(R[9],f(Z,247)),u(R[10],f(Z,246)),u(R[11],f(Z,245)),u(R[12],f(Z,244)),u(R[13],f(Z,243)),u(R[14],f(Z,242)),u(R[15],f(Z,241)),u(R[16],f(Z,240)),u(R[17],f(Z,239)),u(R[18],f(Z,238)),u(R[19],f(Z,237)),a(R[20],q),a(R[21],q),a(R[22],q),a(R[23],q),a(R[24],q),a(R[25],q),a(R[26],q),a(R[27],q))
def _hgu(m,R,G,I,Z):
 a,r,x,f=m.a,m.r,m.x,m.frl;u=lambda p,t:r(p,a(t,G));v=lambda p,t:x(p,a(t,G))
 return(u(R[0],I),u(R[1],f(I,255)),u(R[2],f(I,254)),u(R[3],f(I,253)),u(R[4],f(I,252)),v(R[5],Z),v(R[6],f(Z,255)),v(R[7],f(Z,254)),v(R[8],f(Z,253)),v(R[9],f(Z,252)),v(R[10],f(Z,251)),v(R[11],f(Z,250)),v(R[12],f(Z,249)),v(R[13],f(Z,248)),v(R[14],f(Z,247)),v(R[15],f(Z,246)),v(R[16],f(Z,245)),v(R[17],f(Z,244)),v(R[18],f(Z,243)),v(R[19],f(Z,242)),R[20],R[21],R[22],R[23],R[24],R[25],R[26],R[27])
def _clrhi(m,R,d):
 a=m.a;return(R[0],R[1],R[2],R[3],R[4],R[5],R[6],R[7],R[8],R[9],R[10],R[11],R[12],R[13],R[14],R[15],R[16],R[17],R[18],R[19],a(R[20],d),a(R[21],d),a(R[22],d),a(R[23],d),a(R[24],d),a(R[25],d),a(R[26],d),a(R[27],d))
def _ca0(m,R):
 r,x,f=m.r,m.x,m.frl;d=lambda p:x(p,f(p,128));c=d(R[0]);c=r(c,d(R[1]));c=r(c,d(R[2]));c=r(c,d(R[3]));c=r(c,d(R[4]));c=r(c,d(R[5]));return c
def _ca6(m,R):
 r,x,f=m.r,m.x,m.frl;d=lambda p:x(p,f(p,128));c=d(R[6]);c=r(c,d(R[7]));c=r(c,d(R[8]));c=r(c,d(R[9]));c=r(c,d(R[10]));c=r(c,d(R[11]));c=r(c,d(R[12]));c=r(c,d(R[13]));c=r(c,d(R[14]));c=r(c,d(R[15]));c=r(c,d(R[16]));c=r(c,d(R[17]));c=r(c,d(R[18]));c=r(c,d(R[19]));c=r(c,d(R[20]));c=r(c,d(R[21]));c=r(c,d(R[22]));c=r(c,d(R[23]));c=r(c,d(R[24]));c=r(c,d(R[25]));c=r(c,d(R[26]));c=r(c,d(R[27]));return c
def _k4b(m,bp,LM,wm,rm):
 a,r,x,n,L,F,X=m.a,m.r,m.x,m.n,m.ld,m.fa,m.x3;w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,w15,w16,w17=wm;r0,r1,r2,r3,r4,r5,r6,r7,r8,r9,r10,r11,r12,r13,r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28=rm
 p=L(bp,0);y0=x(p,w0);c=a(p,w0);y1,c=F(L(bp,1),w1,c);y2,c=F(L(bp,2),w2,c);y3,c=F(L(bp,3),w3,c);y4,c=F(L(bp,4),w4,c);y5,c=F(L(bp,5),w5,c);y6,c=F(L(bp,6),w6,c);y7,c=F(L(bp,7),w7,c);y8,c=F(L(bp,8),w8,c);y9,c=F(L(bp,9),w9,c);y10,c=F(L(bp,10),w10,c);y11,c=F(L(bp,11),w11,c);y12,c=F(L(bp,12),w12,c);y13,c=F(L(bp,13),w13,c);y14,c=F(L(bp,14),w14,c);y15,c=F(L(bp,15),w15,c);y16,c=F(L(bp,16),w16,c);y17=X(L(bp,17),w17,c);v=x(y0,r0);k=a(y0,r0);y18=X(v,y7,y3);v,k=F(y1,r1,k);y19=X(v,y8,y4);v,k=F(y2,r2,k);y20=X(v,y9,y5);v,k=F(y3,r3,k);y21=X(v,y10,y6);v,k=F(y4,r4,k);y22=X(v,y11,y7);v,k=F(y5,r5,k);y23=X(v,y12,y8);v,k=F(y6,r6,k);y24=X(v,y13,y9);v,k=F(y7,r7,k);y25=X(v,y14,y10);v,k=F(y8,r8,k);y26=X(v,y15,y11);v,k=F(y9,r9,k);y27=X(v,y16,y12);v,k=F(y10,r10,k);y28=X(v,y17,y13);v,k=F(y11,r11,k);y29=X(v,y18,y14);v,k=F(y12,r12,k);y30=X(v,y19,y15);v,k=F(y13,r13,k);y31=X(v,y20,y16);v,k=F(y14,r14,k);ac=x(v,X(y21,y17,y0));v,k=F(y15,r15,k);ac=r(ac,x(v,X(y22,y18,y1)));v,k=F(y16,r16,k);ac=r(ac,x(v,X(y23,y19,y2)));v,k=F(y17,r17,k);ac=r(ac,x(v,X(y24,y20,y3)));v,k=F(y18,r18,k);ac=r(ac,x(v,X(y25,y21,y4)));v,k=F(y19,r19,k);ac=r(ac,x(v,X(y26,y22,y5)));v,k=F(y20,r20,k);ac=r(ac,x(v,X(y27,y23,y6)));v,k=F(y21,r21,k);ac=r(ac,x(v,X(y28,y24,y7)));v,k=F(y22,r22,k);ac=r(ac,x(v,X(y29,y25,y8)));v,k=F(y23,r23,k);ac=r(ac,x(v,X(y30,y26,y9)));v,k=F(y24,r24,k);ac=r(ac,x(v,X(y31,y27,y10)));v,k=F(y25,r25,k);ac=r(ac,x(v,X(y0,y28,y11)));v,k=F(y26,r26,k);ac=r(ac,x(v,X(y1,y29,y12)));v,k=F(y27,r27,k);ac=r(ac,x(v,X(y2,y30,y13)))
 v,k=F(y28,r28,k);ac=r(ac,x(v,X(y3,y31,y14)));hl=a(n(ac),LM)
 if m.jz(hl):return 0,0,None
 return hl,k,(y0,y1,y2,y3,y4,y5,y6,y7,y8,y9,y10,y11,y12,y13,y14,y15,y16,y17,y18,y19,y20,y21,y22,y23,y24,y25,y26,y27,y28,y29,y30,y31)
def _cm(m,cv):
 L,a_,s_=m.ld,m.a3,m.s3;c0,c1,c2,c3,c4,c5,c6,c7=L(cv,0),L(cv,1),L(cv,2),L(cv,3),L(cv,4),L(cv,5),L(cv,6),L(cv,7);t2=a_(m.S0(c0),m.MJ(c0,c1,c2));eb=s_(c3,t2);k0=s_(s_(s_(s_(s_(0,t2),c7),m.S1(c4)),m.CH(c4,c5,c6)),L(_0,0));c6k=a_(c6,L(_0,1))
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
 a,r,x,fr,fl=m.a,m.r,m.x,m.fsr,m.fsl;t0=x(a(fr(w,12),1),1);t1=a(fr(w,23),1);t2=a(fr(w,27),1);t3=x(a(x(fr(w,1),fr(w,29)),1),1);c3=x(x(t0,t2),t3);c9=t3;c6=x(x(t0,t1),t3);c0=x(t0,t3);return c3,c9,c6,c0,r(r(fl(c3,13),fl(c9,19)),r(fl(c6,26),fl(c0,30)))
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
class P:WIN=1<<24
DPB,MS,CP,D_,QC,QF,WH,SC,CMP1,ME,GATE,DS=5,384,128,32768,640,384,512,1,6,24,896,4096
TABLE_WORDS=16384
WMAX_CAP=(180000000,6800000,7500000,11500000,760000,14200000,2750000,3000)
gw=(128,128,256,256,0,512,32,2)
gf=(4096,4096,44000,44000,0,48000,512,0)
g8=g1=g7=g9=(80000,12000,20000,28000,2000,32000,8000,0)
g2=(100000,16000,32000,48000,2000,48000,8000,0)
g6=gc=(80000,12000,32000,40000,2000,44000,8000,0)
g0=(64,64,64,64,0,128,32,0)
gB=g3=g4=(120000,8000,24000,32000,512,32000,4000,0)
gF=(120000,8000,24000,32000,512,32000,4000,4)
gl=(0,32,32,32,0,64,0,0)
class CStop(Exception):pass
class GFStop(Exception):pass
def _mkb18(m,v):a,b,f=m.a,m.sb,m.fsr;u=lambda k:b(0,a(f(v,k),1));return(b(0,a(v,1)),u(1),u(2),u(3),u(4),u(5),u(6),u(7),u(8),u(9),u(10),u(11),u(12),u(13),u(14),u(15),u(16),u(17))
def _mkb29(m,v):a,b,f=m.a,m.sb,m.fsr;u=lambda k:b(0,a(f(v,k),1));return _mkb18(m,v)+(u(18),u(19),u(20),u(21),u(22),u(23),u(24),u(25),u(26),u(27),u(28))
def _mkb(m,v,n):
 a=[];j=0
 while m.jlt(j,n):a.append(m.sb(0,m.a(v,1)));v=m.fsr(v,1);j=m.ic(j)
 return tuple(a)
class Attack:
 def __init__(s,win=P.WIN,oracle=None,check=0,k4=1,screen=None,wmax=None,dm=None):
  s.X_,s.p,s.n,s.N,s.K_,s.W,s.O=wmax,(SC if screen is None else screen),k4,win,check,TABLE_WORDS,oracle;m=s.m=Mach();Z=(dm if dm is not None else m).za;s._o=(m.a,m.r,m.x,m.n,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jge,m.jeq,m.jne,m.ic);s._s=(m.fsl,m.fsr,m.vsl,m.vsr,m.vrl,m.vrr,m.frl)
  s.P=s.S=s.T=(0,)*NB;s.d=0;s.K=(0,)*161;s.Z,s.Q,s.L,s.H,s.b,s.fs=Z(s.W),Z(QC),Z(256),Z(WH),Z(128),Z(128);s.j,s.h,s.M,s.cv,s.wm,s.w2=Z(DS>>2),Z(DS>>8),Z(16),Z(8),Z(16),Z(16);s._A,s._E,s.ma,s.mb,s.F=Z(12),Z(16),Z(4),Z(4),Z(8);s.C9,s.st=TC|(1<<64),([0,0,0,0,0,0,0] if check else None)
  s.g,s.G,s.u,s.wo=None,(0,)*8,0,(0,)*8;s.f=s.J=0
 def reset_window(s,d,w=None):
  if w is not None:s.X_=w
  _z(d,s.F,6);s.m.clr();s.u=s.f=0;s.g=None
 def ws(s,cv=None):
  m=s.m;a,r,x,_,A,B,L,S,z,N,T,G,_,_,I=s._o;D,i,_,u,_,_,_=s._s;b=m.a3;k,c=s.M,s.cv;s.k=e=0;p=1 if cv is not None else 0
  while 1:
   s.cap(gw)
   if z(p):
    E=m.rnd256(s.O);F=m.rnd256(s.O);j=0
    while T(j,8):h=D(j,5);S(k,j,a(u(E,h),M));S(k,A(j,8),a(u(F,h),M));j=I(j)
    v=m.h(_1,k)
   else:v=cv;p=0
   j=0
   while T(j,8):S(c,j,L(v,j));j=I(j)
   w,l,n,o,y,d,H,C=_cm(m,c)
   if N(s.p)and z(scr_cw9_m(m,C)):
    e=I(e)
    if G(e,D_):s.k=1;return
    continue
   break
  s.cap(gf);s.w,s.e,s.v,s.l,s.t,s.z,s.C1=w,l,n,o,y,d,H;s.c6,s.c7,s.c8,s.c9,s.c=_f9t(m,C);q=x(n,o);f=x(y,d);g=b(b(b(b(w,a(n,o)),r(q,1)),1),a(d,x(f,M)))
  if N(a(f,1)):g=b(g,a(x(l,d),1))
  s.K=_mkb(m,g,32)+_mkb(m,l,32)+_mkb(m,i(x(q,M),1),31)+_mkb(m,i(f,1),31)+_mkb(m,i(d,1),31)+(B(0,s.c6),B(0,s.c7),B(0,s.c8),B(0,s.c9));_z(m,s.Z,s.W);_z(m,s.Q,QC);_z(m,s.h,16);j=0
  while T(j,256):S(s.L,j,r(NJ0,j));j=I(j)
  t=[];j=0
  while T(j,NB):t.append(L(RI,j));j=I(j)
  s.P=tuple(t);s.S=(0,)*NB;s.T=(0,)*NB;s.r=s.i=s.q=s.x=s.A=s.E=s.I=s.J=0;s.a=CP;s._i=256
  if s.K_:s.wo=m.tup()
 def il(s,c,lo,l,v):
  Z=s.m.vrl(v,l)if l is not None else v
  if s.m.jz(c):s.P=_il20(s.m,s.P,lo,Z)
  else:s.S=_il20(s.m,s.S,lo,Z)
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
 def k4_eval(s,b,c,u,d,e):s.cap(gB);s.kq(b,c,u,d,e);a=s.m.jge(s.J,GATE);s.cap(gl if a else gc);s.f=1 if a else 0
 def kf(s,h1,y,k1,rv1,m4,fi,a0,a1,w,w9):
  m=s.m;D=s.cap;D(gB);a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;Z,X,vl,K,_,_,_=s._s;h,l=m.a3,m.s3;b,O=s.wm,s.w2;c=0
  while T(c,4):
   if z(a(K(m4,c),1)):c=I(c);continue
   o=h(rv1,L(KT,c));d=k1;P=0;i=29
   while T(i,32):
    F=y[i];f=a(K(o,i),1)
    if N(f):v=x(n(F),d);d=r(F,d)if T(i,31)else d
    else:v=x(F,d);d=a(F,d)if T(i,31)else d
    e=x(v,x(y[a(A(i,7),31)],y[B(i,14)]));P=e if E(i,29)else r(P,e);i=I(i)
   g=a(n(P),h1)
   while N(g):
    D(g3);j=m.ctz(g);lo=a(g,B(0,g));g=x(g,lo);p=f=0
    while T(f,32):
     if N(a(K(y[f],j),1)):p=r(p,vl(1,f))
     f=I(f)
    if s.K_:s.st[4]+=1;assert s0(p)==((p+o)&M)
    t=l(p,w);u=L(WC,0);pU=r(t,u);pV=a(t,u);p9=h(a1,L(WC,1));p0=h(t,L(WC,2));w3,w4,w5,w6,w7,w8=L(WC,3),L(WC,4),L(WC,5),L(WC,6),L(WC,7),L(WC,8);H=L(KQ,A(Z(fi,2),c));R=H;k=0
    while T(k,8):
     D(g4);J=a(H,M);H=X(H,32);e1=h(J,w3);e0=l(p0,x(w4,a(J,w5)));e9=l(p9,r(a(J,pU),pV))
     if Q(l(l(w6,e9),r(a(e1,w7),a(e0,w8))),w9):k=I(k);continue
     kw_m(m,s.cv,a0,a1,t,J,s._A,s._E,b)
     if Q(L(b,9),w9)or Q(_ew(m,b),W7)or z(m.iF(L(b,10),D10,T10)):k=I(k);continue
     if s.K_:s.st[5]+=1
     U=R;C=0
     while T(C,8):
      D(gF);kw_m(m,s.cv,a0,a1,t,a(U,M),s._A,s._E,b);U=X(U,32)
      if Q(L(b,9),w9)or Q(_ew(m,b),W7)or z(m.iF(L(b,8),D8,T8)):C=I(C);continue
      q=0
      while T(q,16):S(O,q,h(L(b,q),L(_2,q)));q=I(q)
      V=m.h(s.cv,b);W=m.h(s.cv,O)
      if s.K_:s.st[6]+=1
      Y=1;q=0
      while T(q,8):
       if Q(L(V,q),L(W,q)):Y=0;break
       q=I(q)
      if N(Y):
       q=0
       while T(q,2):u=_p(m,s.M,q);S(s.ma,q,u);S(s.mb,q,u);S(s.ma,A(q,2),_p(m,b,q));S(s.mb,A(q,2),_p(m,O,q));q=I(q)
       s.u=1
      C=I(C)
     break
   c=I(c)
 def kq(s,J,K,u,M,O):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;i,_,_,_,_,_,_=s._s;b=m.s3
  if s.K_:s.st[3]+=KE
  j,q,t,v,C=L(s.cv,0),L(s.cv,1),L(s.cv,2),L(s.cv,4),L(s.cv,5);f=x(J,j);g=a(J,j);h=b(b(m.a3(t,K),m.S0(J)),x(g,a(q,f)));o=m.a3(J,s.e);w=b(b(b(b(b(b(0,m.S0(K)),x(g,a(K,f))),C),m.S1(h)),m.CH(h,o,v)),L(_0,2));p=_mkb18(m,w);c=0
  while T(c,KF_):
   k=b(b(L(KL,c),u),w);D=_mkb29(m,k);d=L(KB,c);F=L(KB,I(c))
   while T(d,F):
    H=A(KP,A(i(d,4),i(d,1)));l,e,y=_k4b(m,H,L(KM,d),p,D)
    if N(l):s.kf(l,y,e,k,O,c,J,K,w,M)
    d=I(d)
   c=I(c)
 def claw(s,J,K):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,_=s._o;c,h,_,I,_,_,_=s._s;l,i=m.a3,m.s3
  if N(a(J,1)):f,d=K,J
  else:f,d=J,K
  b=r(r(r(r(a(f,0x77FEFFF),c(a(f,1<<12),16)),c(a(f,1<<23),7)),c(a(f,1<<27),4)),c(a(f,2),28));F=r(r(r(a(d,0xBF7DFFF),c(a(d,1<<13),15)),c(a(d,1<<19),10)),c(a(d,1<<26),5));u=x(x(x(F,s.c),a(B(0,a(h(d,8),1)),0x44082000)),r(r(c(a(d,1<<2),11),c(a(d,1<<15),4)),c(a(d,1<<9),17)))
  if s.K_:D=(s.w,s.e,s.v,s.l,s.t,s.z);assert b==_ma(f)and u==_mu(d,(s.c6,s.c7,s.c8,s.c9))and _d2(_fs(b,D))==_d2(_fs(u,D))and(b&1)==0 and(u&1)==1
  o=m.s0(u);p=A(A(o,b),s.C1);W9=B(s.C9,p);q=m.s0(a(r(W9,c(A(W9,D9),128)),M3_))
  if Q(i(h(q,128),q),T9):return 0
  if s.K_:s.st[0]+=1
  t=l(b,s.e);H=i(A(A(A(A(s.w,m.S0(b)),m.MJ(b,s.v,s.l)),m.S1(t)),m.CH(t,s.t,s.z)),b);v=i(H,i(o,u));k=l(FC,v);w=h(k,22);y=a(I(L(FM,h(w,6)),c(a(w,63),2)),15)
  if z(y):return 0
  C=l(p,v);g=a(W9,M)
  if s.K_:
   e=_a1(RM[s.cv:s.cv+8],b,u);assert C==e and g==(((CB+k)&M)-e)&M and(k&J2)==FL22
   j=kw(RM[s.cv:s.cv+8],b,e,0,_y(_D,0,0));assert((j[0]+s0(j[1])+g+s1(j[14]))&M)==G16 and j[1]==u and iF(g,D9,T9);s.st[1]+=1
  if N(s.n)and N(s.kd(b,u)):
   s.k4_eval(b,C,u,g,y)
   if N(s.f):raise GFStop
  return 1 if N(s.u)else 0
 def hit(s,l,U):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;f,i,v,P,R,_,_=s._s;q,H=s.Z,s.L;o=i(U,9);t=r(a(U,511),512);w=L(q,o);y=L(H,l);g=A(y,s.ip);C=f(t,31);u=r(C,f(C,42));d=a(x(w,r(r(u,f(u,84)),f(u,168))),TM);D=a(n(A(d,TM)),TH)
  if N(D):
   J=B(m.ctz(D),41);k=a(P(w,J),J1);K=a(g,NJ0)
   if G(k,K):O=r(f(B(k,K),20),a(y,J0))
   else:S(q,o,x(w,v(x(k,g),J)));O=r(f(B(g,a(k,NJ0)),20),a(k,J0))
   S(s.Q,s.q,O);s.q=I(s.q)
  else:
   M=a(n(w),VM)
   if N(M):S(q,o,r(w,v(r(g,f(t,31)),B(m.ctz(M),40))))
   elif G(a(g,ML),ME<<20):
    j=0;h=a(w,J4);c=a(h,ML);e=a(i(w,42),J4);b=a(e,ML)
    if G(c,b):j=42;h=e;c=b
    e=a(i(w,84),J4);b=a(e,ML)
    if G(c,b):j=84;h=e;c=b
    e=a(i(w,126),J4);b=a(e,ML)
    if G(c,b):j=126;h=e;c=b
    e=a(i(w,168),J4);b=a(e,ML)
    if G(c,b):j=168;h=e;c=b
    e=a(i(w,210),J4);b=a(e,ML)
    if G(c,b):j=210;h=e;c=b
    if G(a(g,ML),c):S(q,o,x(w,v(x(h,r(g,f(t,31))),j)))
  p=s._i
  if G(p,1<<20):s.o=0;return
  s._i=I(p);S(H,l,B(p,s.ip));F=R(p,l);s.ZI=r(s.ZI,F)if N(s.ZI)else F
 def hg(s,G_,g):
  m=s.m;a,_,x,_,_,_,_,_,z,_,_,G,_,_,_=s._o;_,d,_,_,_,e,f=s._s;s.ZI=0;R=s.P if z(s.r)else s.S;Z=_ex5(m,R,G_)
  while 1:
   c=G(g,256)
   if c:l=a(g,255);g=d(g,8)
   else:l=g
   s.hit(l,a(e(Z,l),J3))
   if z(c):break
  b=s.ZI;Z=x(Z,f(b,251))
  if z(s.r):s.P=_hgu(m,s.P,G_,b,Z)
  else:s.S=_hgu(m,s.S,G_,b,Z)
 def cl(s,c,l,b,d):
  m=s.m
  if m.jge(m.ld(s.L,l),d):
   if m.jlt(s._i,1<<20):a=s._i;s._i=m.ic(a);m.st(s.L,l,m.r(a,b));s.il(c,m.vsl(1,l),l,a)
   else:s.o=0
 def cs(s):
  m=s.m;a,r,x,n,A,B,_,_,_,N,T,_,E,Q,I=s._o;c=1 if(E(s.i,s.a)and Q(s._i,1<<20))else 0
  if N(c):G_=n(r(s.A,r(s.E,s.I)))
  else:G_=O1;s.A=s.E=s.I=0
  s.I=s.E;s.E=s.A;s.A=0;s.a=A(s.i,CP)
  if T(s.i,MS):return
  b=x(NJ0,m.fsl(s.i,20));d=A(b,MS<<20)
  if N(c):
   while N(G_):l=m.ctz(G_);e=a(G_,B(0,G_));G_=x(G_,e);s.cl(s.r,l,b,d)
  else:
   l=0
   while T(l,256):s.cl(s.r,l,b,d);l=I(l)
 def bk(s,a,c):
  m=s.m
  if m.jz(c):
   if m.jz(a):s.T=s.P
   elif m.jeq(a,1):s.P=s.T
   else:s.P,s.T=s.T,s.P
  else:
   if m.jz(a):s.T=s.S
   elif m.jeq(a,1):s.S=s.T
   else:s.S,s.T=s.T,s.S
 def sw(s,a,b):
  if s.m.jz(a):v=s.P;s.S,s.T=s.T,v
  else:v=s.S;s.P,s.T=s.T,v
 def qi(s,c,e,l,v):
  m=s.m;a,r,z=m.a,m.r,m.jz;b=m.vrl(J0,l);d=m.vrl(v,l)
  if z(s.qg):s.QW,s.QZ,s.qg=b,d,e
  elif z(a(b,s.QW)):s.QW=r(s.QW,b);s.QZ=r(s.QZ,d);s.qg=r(s.qg,e)
  elif z(s.q2):s.w_,s.z_,s.q2=b,d,e
  elif z(a(b,s.w_)):s.w_=r(s.w_,b);s.z_=r(s.z_,d);s.q2=r(s.q2,e)
  else:s.il(c,s.qg,None,s.QZ);s.QW,s.QZ,s.qg=s.w_,s.z_,s.q2;s.w_,s.z_,s.q2=b,d,e
 def _step(s,c):
  if s.m.jz(c):s.S,s.d=step_syn_fixed(s.m,s.P,s.K)
  else:s.P,s.d=step_syn_fixed(s.m,s.S,s.K)
 def dr(s,e,f,d):
  m=s.m;a,v=m.a,m.vrr;s.cap(g6);Z=_ex0(m,s.P if m.jz(e)else s.S,f)
  while 1:
   c=m.jge(d,256)
   if c:b=a(d,255);d=m.fsr(d,8)
   else:b=d
   if m.jnz(s.claw(a(v(Z,b),J8),a(v(Z,m.ad(b,128)),J8))):s.u=1
   if m.jz(c):break
 def pb(s,G_,W,d,a,b,c,l):m=s.m;return(m.r(G_,b),m.r(W,c),m.r(d,m.vsl(l,a)),m.ad(a,8))if m.jnz(G_)else(b,c,l,8)
 def s2(s,fn=0):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;J,R,Y,_,wl,_,Z=s._s;u,U,V,cp=s.H,s.b,s.fs,s.cap;f=s.r
  if z(s.x):
   if Q(fn,2):s.bk(0,f)
   b=k=c=g=0;e=128;_z(m,u,WH);j=0
   while T(j,128):S(U,j,0);S(V,j,L(FS,j));j=I(j)
  else:
   b,k,c,g,e=s.s2s
   if Q(fn,2):
    if E(f,b):s.bk(2,f)
    else:s.sw(f,b)
   else:s.bk(1,b)
  H=i=0;qn=s.q;s.QW=s.QZ=s.qg=s.w_=s.z_=s.q2=0
  while 1:
   if z(a(k,7)):cp(g1)
   wi=a(k,WH-1);K=L(u,wi)
   if N(K):
    S(u,wi,0)
    while 1:
     q=B(K,1);v=L(U,q);K=R(v,20);t=Y(1,q);s.qi(b,J(t,128),A(q,128),a(v,J0));c=r(c,t)
     if z(K):break
   while 1:
    if z(i):
     if G(H,qn):break
     i=L(s.Q,H);H=I(H)
    if T(e,1):break
    iB=a(i,J0);iA=a(R(i,20),J0);d=R(i,40);e=B(e,1);q=L(V,e);t=Y(1,q);s.qi(b,t,q,iA)
    if z(d):s.qi(b,J(t,128),A(q,128),iB);c=r(c,t)
    else:lw=a(A(k,d),WH-1);S(U,q,r(iB,J(L(u,lw),20)));S(u,lw,I(q))
    g=I(g);i=0
   if N(s.qg):s.il(b,s.qg,None,s.QZ);s.qg=0
   if N(s.q2):s.il(b,s.q2,None,s.z_);s.q2=0
   if z(g)or(z(i)and z(fn)):break
   s._step(b);b=x(b,1);k=I(k);Rc=s.P if z(b)else s.S;cd=a(n(_ca0(m,Rc)),c)
   if N(cd):
    h=a(cd,n(_ca6(m,Rc)))
    if N(h):
     M=x(b,1);pp=(s.P if z(M)else s.S)[0];op=a(h,x(pp,Z(pp,128)));o=O=w=W=p=y=C=P=0
     while N(h):
      l=m.ctz(h);D=a(h,B(0,h));h=x(h,D);c=x(c,D);g=B(g,1);S(V,e,l);e=I(e)
      if N(a(op,D)):
       wv=wl(J8,l);X=r(D,J(D,128));F=r(wv,Z(wv,128))
       if z(o)or z(a(F,O)):o,O,w,W=s.pb(o,O,w,W,X,F,l)
       elif z(p)or z(a(F,y)):p,y,C,P=s.pb(p,y,C,P,X,F,l)
       else:s.dr(M,o,w);o,O,w,W=p,y,C,P;p,y,C,P=X,F,l,8
     if N(o):s.dr(M,o,w)
     if N(p):s.dr(M,p,C)
  cp(g7)
  if N(g):
   s.x=1;s.s2s=(b,k,c,g,e)
   if E(b,f):s.bk(2,f)
   else:s.sw(b,f)
  else:
   s.x=0
   if Q(fn,2):s.bk(1,f)
  s.q=0
 def i1(s):
  m=s.m;a,r,x,n,A,B,_,_,z,N,T,G,_,Q,I=s._o;F,u=s.cap,s.pb;s._step(s.r);s.r=x(s.r,1);s.i=I(s.i);E=s.d
  if Q(E,O1):
   c=n(E);s.A=r(s.A,c);s.i2=m.fsl(s.i,20);s.ip=A(s.i2,1<<20);g=v=i=D=d=j=k=w=e=o=p=y=f=q=t=C=0
   while 1:
    l=m.ctz(c);h=a(c,B(0,c));c=x(c,h);b=m.vrl(J3,l)
    if z(g)or z(a(b,v)):g,v,i,D=u(g,v,i,D,h,b,l)
    elif z(d)or z(a(b,j)):d,j,k,w=u(d,j,k,w,h,b,l)
    elif z(e)or z(a(b,o)):e,o,p,y=u(e,o,p,y,h,b,l)
    elif z(f)or z(a(b,q)):f,q,t,C=u(f,q,t,C,h,b,l)
    else:s.hg(g,i);g,v,i,D=d,j,k,w;d,j,k,w=e,o,p,y;e,o,p,y=f,q,t,C;q,f,t,C=b,h,l,8
    if z(c):break
   s.hg(g,i)
   if N(d):s.hg(d,k)
   if N(e):s.hg(e,p)
   if N(f):s.hg(f,t)
   if z(s.r):s.P=_clrhi(m,s.P,s.d)
   else:s.S=_clrhi(m,s.S,s.d)
   if G(s.q,QF):F(g1);s.s2()
  if z(a(s.i,CP-1)):F(g2);s.cs()
 def cap(s,R):
  m=s.m;w=s.X_;T,A=m.jlt,m.ad
  if w is not None:
   if s.K_ and s.g is not None:
    a=m.tup()
    for j in range(8):
     b=16 if j in(2,3,5)else 0
     assert a[j]+b-s.G[j]<=s.g[j],(j,a[j]-s.G[j],s.g[j])
   if T(w[0],A(m.ob,R[0]))or T(w[1],A(m.oe,R[1]))or T(w[4],A(m.oz,R[4]))or T(w[6],A(m.ov,R[6]))or T(w[7],A(m.oh,R[7]))or T(w[2],A(m.oo,A(R[2],8)))or T(w[3],A(m.oa,A(R[3],8)))or T(w[5],A(m.or_,A(R[5],8))):raise CStop
   if s.K_:s.G=m.tup();s.g=R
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
  if s.K_ and s.X_ is not None:
   a=m.tup()
   for j in range(8):assert a[j]<=s.X_[j],(j,a[j],s.X_[j])
  return s.st
K4_SETUP=sum(_BT[:7]);KS=40000000;K4_MEM=32*23600+250000+32*1000
K4_DRV=160;KI=120000;GB_C=(3186391243044911467598776028397,115356537761183386398027978814,136412214705674667701575603913,206415185688885919713198025718,13076084233932632411516458830,251748146305520198776051155225,46675480673302715340773525208,3501561908450287563740874);K4_BW=21221587313716257136734
def k4_drive(oracle,nw=0,win=P.WIN,wmax=None):
 nw=nw or K4_BW;c=WMAX_CAP if wmax is None else wmax;a=Mach();A=Attack(win=win,oracle=oracle,check=0,k4=1,screen=1,wmax=c,dm=a);b=[0]*8;i=0
 while a.jlt(i,nw):
  d=0;j=0
  while a.jlt(j,8):
   if a.jlt(GB_C[j],a.ad(b[j],c[j])):d=1
   j=a.ic(j)
  if a.jnz(d):break
  A.reset_window(a,c);A.run_window();e=A.m.tup();j=0
  while a.jlt(j,8):b[j]=a.ad(b[j],e[j]);j=a.ic(j)
  if a.jnz(A.u):return 1,A.ma,A.mb,tuple(b),a.tup()
  i=a.ic(i)
 return 0,None,None,tuple(b),a.tup()
# KAT HARNESS
_P,_M,_A,_W,_K,_J,_O,_d=CV_PUB,Mach,Attack,WMAX_CAP,len,int,M_PUB,dict
R_,R,en,ib,sp_=random.Random,range,enumerate,int.from_bytes,struct.pack;gb=lambda r,n=32:r.getrandbits(n);r8=lambda r:[gb(r)for _ in R(8)];_D=_M();_X={};_B=(22400,22416,22432,22438,22454,22470,22486,22502);_q=lambda t:_J(t["seed"][:16],16);_r=lambda r,n:r.randrange(n);_b=lambda x:x.bit_length()-1
class Sw:
 def __init__(w,L):w.L=L;w.o=((1<<(64*L))-1)//((1<<64)-1);w.m=M*w.o
 b=lambda w,c:(c&M)*w.o;r=lambda w,r:gb(r,64*w.L)&w.m;n=lambda w,z:((z&w.m)^w.m)+w.o;g=lambda w,x,i:(x>>(64*i))&M
 _r=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^((x>>c)|(x<<(32-c))))&w.m;_s=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^(x>>c))&w.m
 E=lambda w,e:w._r(e,6,11,25);A=lambda w,a:w._r(a,2,13,22);v=lambda w,u:w._s(u,17,19,10);u=lambda w,v:w._s(v,7,18,3)
 def z(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:l=f&-f;o+=[_b(l)>>6];f^=l
  return o
S0,S1,s0,s1,CH,MJ=_D.S0,_D.S1,lambda x:_D.s0(x)&M,_D.s1,_D.CH,_D.MJ
iF=_D.iF;iF1=_D.iF11;k2=lambda w:[(a+b)&M for a,b in zip(w,KD)]
def _w(o,v):RM[o:o+_K(v)]=v;return o
cn=lambda c:_cm(_D,_w(23200,c))[:6];kw=lambda c,a,b,d,e:(kw_m(_D,_w(23200,c),a,b,d,e,23208,23220,23236),RM[23236:23252])[1];S_=lambda i:_sd[_so[i]:_so[i]+_sn[i]];_ac=lambda m:[f*4+d for f in R(KF_)for d in R(4)if(m>>d)&1]
def tj(c,w,n=39):
 w=[*w]
 for i in R(16,n):w+=[(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M]
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in R(n):t=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M;A+=[(t+S0(A[r+3])+MJ(A[r+3],A[r+2],A[r+1]))&M];E+=[(A[r]+t)&M]
 return A,E,w
_fs=lambda x,c:(s0(x)-x)&M if x&1 else(c[0]+S0(x)+MJ(x,c[2],c[3])+S1((x+c[1])&M)+CH((x+c[1])&M,c[4],c[5])-x)&M;_d2=lambda v:(v&J2)|((v>>1)&0xC00000)|((v>>2)&0xF000000)
_a1=lambda c,a,u:(lambda e:(u+S0(a)+MJ(a,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1])&M)((c[3]+a-S0(c[0])-MJ(c[0],c[1],c[2]))&M)
_h4=lambda a,b,f:(lambda _,__,e,t,v:(lambda q:_J((e&R2M)==(E11B&R2M)and iF1((W11C-b)&M)and not((q^e)>>30)&1 and((MJ(TA[0],b,a)-CH(TE[0],e,q))&M)==f and iF((v-a)&M,D10,T10)))((a+t)&M))(*_kv(_D,b))
_ma=lambda z:(z&0x77FEFFF)|((z&(1<<12))<<16)|((z&(1<<23))<<7)|((z&(1<<27))<<4)|((z&2)<<28)
_mu=lambda z,u:(lambda a,b,c,d,q:(z&0xBF7DFFF)|((z&(1<<13))<<15)|((z&(1<<19))<<10)|((z&(1<<26))<<5)|((((z>>2)&1)^q^a)<<13)|((((z>>15)&1)^q^b)<<19)|((((z>>9)&1)^q^c)<<26)|((q^d)<<30))(*u,(z>>8)&1)
PN={16:_P1[0],17:_P1[1]};M8,M9=_P1[2],_P1[3];_C={18+i:_C1[i*4:i*4+4]for i in R(6)};_E={18+i:_E1[i*4:i*4+4]for i in R(6)};_F={18:10,19:2,20:3,21:0,22:1,23:1}
_L=[(0,17,b,0,18,b,0)for b in(16,24,26,30)]+[(1,17,b,1,18,b,0)for b in(5,19)]+[(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1)];_KR=0;_f4=lambda h:(RM[FM+(h>>6)]>>((h&63)<<2))&15
def _ik():
 global _KR,_mx,BA,BE,CA,CE,DT,_la,_ln,_sd,_sn,_so,_a3,_kp,_rd,_kh
 if _KR:return
 _D.p=_SP;e=_id(_D);_la,_ln=_w(22510,RM[e[0]:e[0]+396]),_w(22910,RM[e[1]:e[1]+99]);_sd,_sn,_so=(RM[b:b+n]for b,n in zip(e[2:],(3656,33,33)));_D.p=_SP;_a3=[_y(_D,g,c)for g in R(KN)for c in R(8)];_kp=[_kv(_D,_a3[g*8])[0]for g in R(KN)];_rd=[0]*1024;f=FC>>22
 for d in R(36):a,b,c=d%3,d//3%3,d//9;_rd[(f+(a-1)+8*(b-1)+256*c)&1023]+=(1<<(a==1))*(1<<(b==1))
 _kh=[h for h in R(1024)if _f4(h)];_mx=tuple((_O[i]-KD[i])&M for i in R(16));BA,BE,_=tj(_P,_mx);CA,CE,_=tj(_P,_O);DT=[(BA[t+4]^CA[t+4],BE[t+4]^CE[t+4])for t in R(39)];_KR=1
_ft=lambda c,w:(lambda x,y:next((t for t in R(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(tj(c,w),tj(c,k2(w)))
def _bv(a,b,w):_j(_D,_w(23100,a[16:20]),_w(23104,b[16:20]),_w(23108,w),23124,23144,16,0);return RM[23127:23123:-1]+RM[23147:23143:-1],RM[23128:23132]
def _xd(w):w=[*w];w[1]=(W7-s1(w[15])-w[10]-s0(w[2]))&M;w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M;c,_=_bv(BA,BE,w);a,e,_=tj(c,w,21);b,f,_=tj(c,k2(w),21);q=lambda t:(a[t]^b[t],e[t]^f[t])==DT[t-4];return _J(q(22))*(1+_J(q(23)))
def _mb(a,D,T,b=0):
 o,s=[],0
 while 1:
  if iF(s,D,T)and(not b or((s>>12)&1==0 and(s>>23)&1 and(s>>27)&1 and((s>>1)^(s>>29))&1==0)):o+=[s]
  s=(s-a)&a
  if s==0:return o
def _tr(c,l,b):
 s,a=next(j<<7 for j in R(3)if b(0,j<<7)),0
 for i in R(32):
  for x,n,p in c[i][s]:
   if(p>>l)&1 and b(i+1,n):a|=x<<i;s=n;break
 return a
def _dp(u,t):
 L=(1<<_K(t))-1;V=[(e,d,b,c)for _,b,c,d,e in(_kv(_D,a)for a in t)];P=[[sum(((w[q]>>b)&1)<<l for l,w in en(V))for q in R(4)]for b in R(32)];F,E=[[0]*384 for _ in R(33)],[[()]*384 for _ in R(32)]
 for s in S_(32):F[32][s]=L
 for i in R(31,-1,-1):
  h,j,m,o,p,r=F[i+1],F[i],*P[i]
  for s in S_(i):
   f,g=0,[]
   for x in(0,1):
    for k in R(_ks(_D,i,s,x,m,o,p,r,L,u,_B,_la,_ln)):
     n=RM[22400+k];q=RM[22416+k]&h[n]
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
 b=(h<<22)|FL22;cs=_a3[g*8:g*8+8];F,E=_dp(b,cs)
 if o:a=F[0][0]|F[0][128]|F[0][256];l=_b(a&-a);_X[k]=(_t1(F,E,l),cs[l])if a else None;return _X[k]
 cd,cc=zip(*(_n(F,E,l)for l in R(8)));tg=sum(cc)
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
_rc=lambda s,i,ax,ex,ay,ey,d:(lambda rx,ry:(-s.a[i-4]+S0(ax)+MJ(ax,s.a[i-2],s.a[i-3]),rx,ry-rx+d,-s.A[i-4]+S0(ay)+MJ(ay,s.A[i-2],s.A[i-3])))(s.a[i-4]+s.e[i-4]+S1(ex)+CH(ex,s.e[i-2],s.e[i-3]),s.A[i-4]+s.E[i-4]+S1(ey)+CH(ey,s.E[i-2],s.E[i-3]))
def _sc(s,t):i=t+4;d=_wd(s,t);a,b,c,e=_rc(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return a&M,(b+K[t])&M,c&M,(c+e-a)&M,d&M,e&M
def _sr(s,t,x):a,b,c,_,d,e=_sc(s,t);i=t+4;s.e[i],s.w[t],s.a[i],s.E[i]=x,(x-b)&M,(x+a)&M,(x+c)&M;s.W[t],s.A[i]=(s.w[t]+d)&M,(s.E[i]+e)&M
def _dk(c,D):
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
  a+=math.log2(_K(p)/(c*n*L))-_F[t];Q=[]
  for _ in R(c):e=p[_r(f,_K(p))];q=_cp(P[e>>32]);_sr(q,t,e&M);Q+=[q]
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
_o=lambda sd:(lambda r:lambda:gb(r,256))(R_(sd))
def _pa(s,v,u=1,t=0):
 r=R_(v);A=_A(1<<16,0,1,1,0);d=_ac(_f4(2));n=[(2,g)for g in(d[:t]if t else d)]+([(h,_ac(_f4(h))[0])for h in _kh]if u else[])
 for h,g in n:
  k=(h<<22)|FL22;c,j=_gp(h,g,1);assert _h4(c,j,k)==1
  a,b=gb(r)&~1,gb(r);o=kw(s,a,b,c,j);p=(a+cn(s)[1])&M;l=(s[2]+b-S0(a)-MJ(a,s[0],s[1]))&M;q=(-S0(b)-MJ(b,a,s[0])-s[5]-S1(l)-CH(l,p,s[4])-K[2])&M;f=(_kp[g]+W7+c-s0((c+q)&M))&M;e=[*s];e[6]=(s[6]+o[1]-f)&M;i=kw(e,a,b,c,j);m=(CB+k-b)&M
  assert i[1]==f and _ew(_D,_w(23236,i))==W7 and i[9]==m;A.st[5]=0;_w(A.cv,e);A.w,A.e,A.v,A.l,A.t,A.z=cn(e);A.kq(a,b,f,m,_f4(h));assert A.st[5]
 return _K(d[:t]if t else d),_K(_kh)if u else 0
_KN=(30920328,102942520,34374408,34193704,30868248,102761816);_G={}
def _pi(w,a):
 u,k=_r(a,sum(w)),0
 while u>=w[k]:u-=w[k];k+=1
 return k
def _dg(o):
 k=_pi([_rd[h]*e for h,e in zip(_kh,_KN)],o);h=_kh[k]
 if h not in _G:
  b=_ac(_f4(h));a=[]
  for f in R(0,_K(b),32):i=b[f:f+32];d=[_a3[g*8+c]for g in i for c in R(8)];F,E=_dp((h<<22)|FL22,d);n=F[0][0]|F[0][128]|F[0][256];a+=[sum(_n(F,E,l)[1]for l in R(j*8,j*8+8)if(n>>l)&1)for j in R(_K(i))]
  assert sum(a)==_KN[k],(h,sum(a),_KN[k]);_G[h]=(b,a)
 b,a=_G[h];g=b[_pi(a,o)];d,_,m=_gp(h,g);return h,g,d,m
_rw=lambda i,o=None:{"trial":i,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o else{})}
_tk=lambda c,W:(lambda a,b:_J(a[0][16:20]==BA[16:20]and a[1][16:20]==BE[16:20]and b[0][16:20]==CA[16:20]and b[1][16:20]==CE[16:20]))(tj(c,W,16),tj(c,k2(W),16))
def _rt(K):
 _ik();s=_J(_h(_P,_mx)==_h(_P,_O));e=_M();f=stage1_sfs_search(e,_o(7),1,2);a=e.p
 for _ in R(2):G=_V(e,a-144,a-132,a-96,a-72,a-48,a-28,a-8)
 b=sum(e.tup()[:7]);m=lambda o,x:_w(o,x[16:20])
 v=_M();y,z,J,A,B=stage2_id351_search(v,m(23100,BA),m(23104,BE),m(23108,CA),m(23112,CE),_w(23116,_mx[12:16]),_o(9),2,9216,512);w=sum(v.tup()[:7])
 assert s and f[0]in(0,1)and G in(0,1)and e.oh==4 and b<=65536 and y==(E11B&R2M)and z and A and RM[B+12]==y and RM[B+13]==R2M and RM[B+15]==A and not v.oh and not _BH and(KF_,KN,KC,K_B,K_K)==(26,104,832,130,6)and K4_SETUP<=KS and K4_MEM<=(1<<20),(s,f[0],G,e.oh,b,hex(y),hex(E11B&R2M),z,A)
 D=j=k=0;E=(2<<22)|FL22;d,u=305419896,0x9abcdef1;l=_a1(_P,d,u)
 for g in _ac(_f4(2))[:16]:n,p=_gp(2,g,1);D+=_h4(n,p,E);W=kw(_P,d,l,n,p);j+=W[9]==((CB+E-l)&M);k+=_tk(_P,W)
 C,H=_pa(_P,7,1,16);F=[]
 for t in K["trials"]:
  i=t["trial"];r=R_(_q(t));o=None
  if i==0:o=_d(sfs_collision=s,stage1_ops=b,stage2_ops=w,stage2_cnt=z,groups=KN,classes=KC,blocks=K_B,unique_pref=KU,kept_fibs=K_K,k4_mem_bytes=K4_MEM,k4_setup=K4_SETUP,sample_valid=D,sample_w9_ok=j,sample_trail=k,planted_16=C,planted_6fib=H)
  elif i<12:h=_kh[_r(r,_K(_kh))];g=_ac(_f4(h))[_r(r,2)];n,p=_gp(h,g)[2](r);c=r8(r);d,u=gb(r)&~1,gb(r)|1;l=_a1(c,d,u);W=kw(c,d,l,n,p);q=_cm(_D,_w(23200,c));I=(_fs(d,q)-_fs(u,q))&M;o=_d(hi=h,group=g,transplant_ok=_tk(c,W),w1_ok=_J(W[1]==u),w9_diff_cancel=_J((((TC-q[6])-d-s0(u))&M)==(((CB+((FC+I)&M))-l)&M)))
  F+=[_rw(i,o)]
 return F
def _dc(A):d=set();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.c6,A.c7,A.c8,A.c9)))),o(a,b))[1];return d
def _rw2(G):
 _ik();y=[]
 for t in G["trials"]:
  i=t["trial"];s=_q(t);o=None
  if i<=1:
   w=1<<(17+i);A=_A(w,_o(s),1,1,1,_W,_M());S=[];D=_dc(A)
   if i:
    co,eo,rm=A.cap,A.k4_eval,[0]*8
    def cp(q):
     c=A.m.tup()
     for j in R(8):rm[j]=max(rm[j],c[j]+q[j]+(0,0,13,15,0,15,0,0)[j])
     return co(q)
    A.cap=cp;A.k4_eval=lambda*z:(eo(*z),S.append((z[0],z[2],tuple(rm))))[0]
   A.run_window();b,m=A.st,A.m;o=_d(distinct_claws=_K(D),passed_f9=b[0],kept_f9=b[1],k4_lanes=b[3],k4_w17=b[6],ob=m.ob,oa=m.oa,oo=m.oo,or_=m.or_,ov=m.ov,oh=m.oh,gates=m.gates())
   if i==0:
    h=RM[A.cv:A.cv+8];O=_A(w,_o(s),1,0,1,_W,_M());B=_dc(O);O.run_window();assert(B,O.st[0],O.st[1])==(D,b[0],b[1])
    d,l=k4_drive(_o(s),1,1<<14,_W)[3:];assert sum(l[:7])<=KI+2*K4_DRV and d[0]>0 and d[7]>0;e,_=_pa(h,s,0,16);assert e==16;o.update(off_inv_ok=1,drive_ok=1,planted_16=e)
   else:
    W=tuple(max(S[_K(S)//2][2][k]if S else 0,A.wo[k]+(200000 if k<7 else 10))for k in R(8));C=_A(w,_o(s),0,1,1,W,_M());CL=[];co_=C.k4_eval
    C.k4_eval=lambda*z,o=co_,q=CL:(o(*z),q.append((z[0],z[2])))[0];C.run_window()
    assert all(v<=W[k]for k,v in en(C.m.tup()))and CL==[(a,u)for a,u,p in S if all(p[k]<=W[k]for k in R(8))];o.update(stamp_claws=_K(S),stamp_kept=_K(CL),stamp_ok=1)
  elif i==2:r=R_(s);o=_d(f8_n=256,f8_hits=sum(iF(kw(r8(r),gb(r)&~1,gb(r),*q(r))[8],D8,T8)for _ in R(2)for q in(_dg(r)[3],)for _ in R(128)))
  elif i==3:
   r=R_(s);_,g,_,q=_dg(r);E=_kp[g];F=gb(r);n,x,co=set(),set(),0
   while _K(x)<512:
    f=q(r)[0]
    if f not in x:x.add(f);g=(s0((f+F)&M)-f-E)&M;co+=g in n;n.add(g)
   o=_d(eqg_n=512,eqg_uniq=_K(n),eqg_co=co)
  y+=[_rw(i,o)]
 return y
def _rm(I):
 _ik();e=I["experiment_id"];p8,f,i=_mb(M8,D8,T8),_mb(M9,D9,T9,1),_mb(M9,D9,T9,0);sw=Sw(2048);n8,n9=sw.b(~M8),sw.b(~M9);pk=lambda v:ib(sp_("<2048Q",*v),"little")
 s0_=I["trials"][0]["seed"];rs=lambda t:R_(f"{e}|{t}|{s0_}");Pk,l2=_smc(rs("smc"),TW);assert Pk is not None;s=rs("grp");w,D,cs,sp=_dg(s);E,F,_,j=_dg(s);fb=(w<<22)|FL22
 def arm(A,B,z):
  r=rs(A);j=k=m=n=o=0;p=hashlib.sha256();q=[]
  for b in R(100):
   a=_cp(Pk[b])
   if z:g,h=sp(r);v=kw([0]*8,0,0,g,h);a.w[10:12]=v[10:12];a.W[10:12]=k2(v)[10:12]
   else:a.w[12:16]=_mx[12:16];a.W[12:16]=_O[12:16]
   s=pk(r.choices(p8,k=2048))|(sw.r(r)&n8);t=pk(r.choices(B,k=2048))|(sw.r(r)&n9)
   for l in _fin(a,sw,s,t):
    x,y,c,e,f=_vs(a,sw.g(s,l),sw.g(t,l));assert x;j+=1;k+=y==1;p.update(sp_("<24I",*(c+e)))
    if z:
     assert f[2]==g and f[3]==h and kw(c,*f)==e and _ft(c,e)==39;q+=[c]
     for i in cs:
      if i!=h and _h4(g,i,fb):
       m+=1;u=kw(c,f[0],f[1],g,i)
       if iF(u[8],D8,T8):
        n+=1;d=_ft(c,u);assert d>=18
        if d>19:w=(i-h)&M;assert((s0((e[3]+w)&M)-s0(e[3])-w)&M)!=0;o+=1
  return j,k,m,n,o,ib(p.digest()[:6],"big"),q
 x,k,N,O,P,m,L=arm("k",f,1);a=[0]*4
 for n,J in en(L):
  for g in(0,1):
   r=R_(f"{e}|xc|{s0_}|{n}|{g}");G=r8(r)if g else J
   for _ in R(32):q,K=j(r);W9=r.choice(f)|(gb(r)&~M9);z=(kw(J,0,0,q,K)[9]-W9)&M;H=r.choice(p8)|(gb(r)&~M8);A=kw(J,0,z,q,K)[8];d=_xd(kw(G,(A-((H&~1)|(A&1)))&M,z,q,K));a[g]+=d>0;a[g+2]+=d>1
 u=lambda h:{"log2_tail":round(l2+math.log2(h/204800),6)}if h else{};c=round(l2,6)
 B=_d(hi=w,group=D,hits=x,cls01=k,mates=N,mates_f8=O,through19=P,xc_n=32*_K(L),xa18=a[0],xu18=a[1],xa20=a[2],xu20=a[3],l2=c,digest48=m,**u(x));y,o,_,_,_,p,_=arm("p",i,0);C=_d(xc_hi=E,xc_group=F,hits=y,cls01=o,l2=c,digest48=p,**u(y))
 return[_rw(t["trial"],B if t["trial"]==0 else C if t["trial"]==1 else None)for t in I["trials"]]
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"];rows=_rt(req)if eid=="r39-transplant-claw" else _rw2(req)if eid=="r39k4-window-small" else _rm(req)if eid[:9]=="r39-mate-" else None
 assert rows is not None,eid
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()