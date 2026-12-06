import sys,json,math,random,struct,hashlib;R,E_,Q=range,enumerate,None;M=0xFFFFFFFF;O1=(1<<256)-1;N1=(1<<16)-1;J0,J2,J3,J8,J1,J4=524287,(1<<22)-1,8388607,0xFFFFFFF,0x7FFFFFF,(1<<36)-1;J6=(1<<64)-1;N0=J6^J0;K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,961987163,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,310598401,607225278,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0xfc19dc6,604807628,770255983,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x6ca6351,338241895,666307205,773529912,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e);IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,528734635,0x5be0cd19);CV_PUB=(958857272,0x48b1db34,710078035,0x3ccebf95,0xc46e14c,468090574,0xc419180a,0xd107377e);M_PUB=(0xe3da7e02,3300053,0xac6246b3,0x86b50b22,0xe958b1fe,626885407,0xef60aa41,863036707,0xf7793b56,5238984,4681481,485413692,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c);_b=1<<30;KD=(0,)*8+(_b,0xf7801000,3<<30,0x601dcd4,0xffefe800,0,0,0);TA=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9);TE=(0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4);TW=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);FC,EB1,K4C,MV=9246644,369631745,0xe044c9da,440401920;F2=FC&J2;NB=28;EN_MIN=18000000;_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_S_CW9=(8,19,23);_TM=(N1,0xFF00FF,0xF0F0F0F,858993459,0x55555555);_TS=(16,8,4,2,1);_rq=lambda v,a,b,c,k=0:(lambda z:((z>>a)^(z>>b)^((v if k else z)>>c))&M)(v|(v<<32))
def _h(cv,w16):
 w=[*w16]+[0]*23
 for i in R(16,39):w[i]=(w[i-16]+_rq(w[i-15],7,18,3,1)+w[i-7]+_rq(w[i-2],17,19,10,1))&M
 a,b,c,d,e,f,g,h=cv
 for r in R(39):j=(h+_rq(e,6,11,25)+((e&f)^((~e)&g&M))+K[r]+w[r])&M;k=(_rq(a,2,13,22)+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+j)&M,c,b,a,(j+k)&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
RM=[0]*27500;_SP=0;_Z23=(0,)*27;_Z28=(0,)*28;_Z161=(0,)*161;_E0=(0,0,M,0);_U0=(_b,_b,M,_b);_C1=_U0+_E0*5;_E1=(0x80839d01,131072,M,0,524320,524288,M,524320,50397184,50397184,M,50397184)+_E0+_U0+(_b,0,M,0);_P1=(0x9776869e,0x771adf7e,0xCC19E60C,0xF9983C0F);_D1=(19<<22,692683787,0x40040020,268828960,0x44c20000,708614920,0,1<<28,83951616,0,256,0x80829c01);_T1=(0x87ff000,50397184,0x87ff000,0xe000be60,536919648);_ROM=(*K,*IV,*KD,*M_PUB,*TA,*TE,*TW,*_CA,*_CB,*_CC,*_S_CW9,*_TM,*_TS,*_C1,*_E1,*_P1,*_D1,*_T1)
class Mach:
 __slots__="z","b","p"
 def __init__(s,sp=Q):s.z=s.b=0;s.p=sp or _SP
 x=lambda s,a,b:a^b;a=lambda s,a,b:a&b;r=lambda s,a,b:a|b;n=lambda s,a:a^O1;A=lambda s,a,b:a+b&O1;B=lambda s,a,b:a-b&O1;I=lambda s,a:a+1&O1;L=lambda s,a,k:(a<<k)&O1;R=lambda s,a,k:a>>k;F=lambda s,a,k:(a<<k|a>>256-k)&O1;S=lambda s,c,t,f:t if c&1 else f;V=L;W=R
 def U(s,a,k):k&=255;return(a<<k|a>>256-k)&O1
 C=lambda s,a:(a&-a).bit_length()-1 if a else 256;z0=lambda s,a:not a;nz=lambda s,a:a;eq=lambda s,a,b:a==b;nq=lambda s,a,b:a!=b;ge=lambda s,a,b:a>=b;lt=lambda s,a,b:a<b;a1=lambda s,a,b:a+b&N1;b1=lambda s,a,b:a-b&N1;i1=lambda s,a:a+1&N1;l1=lambda s,a,b:a&N1<b&N1;g1=lambda s,a,b:a&N1>=b&N1;d=lambda s,a,i,R=RM:R[q if(q:=a+i&N1)<27499 else 27499]
 def t(s,a,i,v,R=RM):R[q if(q:=a+i&N1)<27499 else 27499]=v
 a3=lambda s,a,b:a+b&M;s3=lambda s,a,b:a-b&M;i3=lambda s,a:a+1&M;n3=lambda s,a,b:a&b&M;o3=lambda s,a,b:(a|b)&M;k3=lambda s,a,b:(a^b)&M;z3=lambda s,a:not a&M;j3=lambda s,a:a&M;e3=lambda s,a,b:a&M==b&M;q3=lambda s,a,b:a&M!=b&M;l3=lambda s,a,b:a&M<b&M;g3=lambda s,a,b:a&M>=b&M;o_=l3;a6=lambda s,a,b:a+b&J6;s6=lambda s,a,b:a-b&J6;u6=lambda s,a,k:((a&J6)<<(k&63))&J6;v6=lambda s,a,k:(a&J6)>>(k&63);Q=lambda s,o:o()
 def h(s,c,w):
  o=s.o3(27472,s.b);s.b=s.k3(s.b,8);L,S=s.d,s.t
  for i,v in E_(_h([L(c,j)for j in R(8)],[L(w,j)for j in R(16)])):S(o,i,v)
  return o
 _r=lambda s,v,a,b,c,k=0:_rq(v&M,a,b,c,k);S0=lambda s,v:s._r(v,2,13,22);S1=lambda s,v:s._r(v,6,11,25);s0=lambda s,v:s._r(v,7,18,3,1);s1=lambda s,v:s._r(v,17,19,10,1)
 def CH(s,e,f,g):e&=M;f&=M;g&=M;return g^e&(f^g)
 def MJ(s,a,b,c):a&=M;b&=M;c&=M;return a&b^c&(a^b)
 iF=lambda s,w,D,T:s.e3(s.s3(s.s0(s.a3(w,D)),s.s0(w)),T)
 def iF11(s,w):d=s.s3(s.s0(s.a3(w,D11)),s.s0(w));return s.e3(d,T11A)or s.e3(d,T11B)
 def fa(s,u,v,c):t=u^v;return t^c,t&(v^c)^v
 my=lambda s,u,v:v^s.z&(u^v);x3=lambda s,u,v,w:u^v^w;ax=lambda s,u,v,w:u&(v^w);mn=lambda s,u,v,w:u^(u^v^O1)&w;an=lambda s,u,v:(u^O1)&v;O=lambda s:(s.a,s.r,s.x,s.A,s.B,s.d,s.t,s.z0,s.nz,s.lt,s.ge,s.eq,s.I,s.V,s.W,s.L,s.R)
 def Z(s,n):
  b=s.p;s.p=s.a1(s.p,n)
  if s.l1(27400,s.p):raise MemoryError
  _z(s,b,n);return b
def _z(m,a,n):
 j=0
 while m.l1(j,n):m.t(a,j,0);j=m.i1(j)
def L6(m,v,l):S,F=m.S,m.F;x=m.u6(v,m.n3(l,31));x=S(m.R(l,5),F(x,32),x);x=S(m.R(l,6),F(x,64),x);return S(m.R(l,7),F(x,128),x)
def R6(m,Z,l):S,F=m.S,m.F;x=S(m.R(l,7),F(Z,128),Z);x=S(m.R(l,6),F(x,192),x);x=S(m.R(l,5),F(x,224),x);return m.v6(x,m.n3(l,31))
def Sl(m,v,k):S,F=m.S,m.L;x=S(k,F(v,36),v);x=S(m.R(k,1),F(x,72),x);return S(m.R(k,2),F(x,144),x)
def Sr(m,w,k):S,F=m.S,m.R;x=S(k,F(w,36),w);x=S(m.R(k,1),F(x,72),x);return S(m.R(k,2),F(x,144),x)
def _p(m,s,q):
 w=t=0
 while m.lt(t,8):w=m.r(w,m.V(m.d(s,m.r(m.L(q,3),t)),m.L(t,5)));t=m.I(t)
 return w
_y=lambda m,g,k:m.a(m.W(m.d(KQ,g),m.L(k,5)),M)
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
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,C,D,F=m.O();on,op,G,o,p,H,J,u=B_;s=F(sd,7);v=a(sd,127);M=a(v,1);V=a(F(v,1),1);O=a(F(v,2),1);g=B(s,1);P=A(D(s,7),D(i,2));W=A(D(s,5),A(s,i));Y=L(LN,W);h=A(P,4);l=L(LN,I(W));k=0
 while T(k,Y):S(G,L(LA,A(P,k)),a(C(v,A(3,k)),1));k=I(k)
 Z=L_ if N(x)else 0;eb=X(T_,L_)if N(X(x,M))else T_;mb=r(A7,Z)if N(a(C(L(79,0),i),1))else a(A7,Z);U=E1 if N(a(C(L(83,0),i),1))else eb;d=X(X(L_,mb),X(U,L_ if N(X(V,a(C(fb,i),1)))else 0));e=X(K_,L_)if N(X(x,O))else K_;k=0
 while T(k,Y):
  j=L(LA,A(P,k))
  if E(L(97,j),i):K=L(G,j);w1=X(1,K)if T(j,2)else(K if E(j,2)else(X(K,g)if T(j,5)else X(1,X(K,g))));d=a(d,e if N(w1)else X(L_,e))
  k=I(k)
 if E(i,30):d=a(d,a(X(L_,e)if N(s)else e,X(X(L_,eb),E1)))
 if E(i,31)and N(s):d=a(d,e if N(g)else X(L_,e))
 if z(d):return 0
 v0=L_ if N(a(x,M))else(T_ if N(r(x,M))else 0);im=X(L_,mb);v1=r(a(im,U),a(X(im,U),L_ if N(V)else 0));v2=L_ if N(a(x,O))else(X(L_,K_)if N(r(x,O))else 0);w=7;k=0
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
_B_=lambda Z:(Z(16),Z(16),Z(6),Z(16),Z(16),Z(16),Z(16),Z(4))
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
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,vr,F,fr=m.O();a_,s_,Z=m.a3,m.s3,m.Z;M1,M2=127<<22,7<<29;LA,LN,SD,SN,SO=D;l=lambda x,k,y:A(F(x,k),y);global K_B,KU,KE,KF_,KN,KC;uf,ut,ua,e=Z(48),Z(4),z4(m,96),Z(192);av,at,aa,ae=L(ua,0),L(ua,1),L(ua,2),L(ua,3);a2=m.p;ck,ca,P,nf,nt,n=Z(1536),Z(1536),0,0,0,0
 while 1:
  a3=s_(r(EB1,n),C11)
  if m.iF11(s_(WC1,a3)):
   K,a4,_,_,_=kv(m,a3)
   if E(a(K,M1),MV):S(ck,P,K);S(ca,P,a4);_,nf=ui(m,uf,nf,a(K,J2));_,nt=ui(m,ut,nt,a(K,M2));P=I(P)
  n=a(B(n,K4C),K4C)
  if z(n):break
 is_(m,uf,nf);is_(m,ut,nt);k=0
 while T(k,nt):S(KT,k,L(ut,k));k=I(k)
 lk=Z(96);C=Z(8);d=0
 while T(d,nf):
  g=L(uf,d);h=i=0
  while T(i,P):
   if E(a(L(ck,i),J2),g):
    _,v3,v1,v6,v0=kv(m,L(ca,i));a1=r(r(a(v0,J2),F(a(v6,J2),22)),r(F(a(v3,J2),44),F(a(v1,J2),66)));q=fo=0
    while T(q,h):
     if E(L(lk,l(d,1,q)),a1):fo=1;break
     q=I(q)
    if z(fo):u=l(d,1,h);S(lk,u,a1);S(av,u,v0);S(at,u,v6);S(aa,u,v3);S(ae,u,v1);h=I(h)
    if E(h,2):break
   i=I(i)
  j=0
  while T(j,4):
   td=L(KT,j);c2=i=0
   while T(i,P):
    K=L(ck,i)
    if E(a(K,J2),g)and E(a(K,M2),td):S(C,c2,L(ca,i));c2=I(c2)
    i=I(i)
   is_(m,C,8);pw=k=0
   while T(k,8):pw=r(pw,vl(L(C,k),F(k,5)));k=I(k)
   S(e,l(d,2,j),pw);j=I(j)
  d=I(d)
 m.p=a2;pl,Fc,H,eh,ep=Z(88),Z(384),Z(384),Z(6912),Z(4096);B_=_B_(Z);on,op=B_[0],B_[1];sb,sf,sn,ss,sm,n0,l0,c_,vx,W,fm=Z(24),Z(24),Z(24),Z(160),Z(160),Z(768),Z(16),Z(2),Z(256),Z(32),Z(1024);mp(m,ua,0,96,22,pl);Y=B(vl(1,96),1);U,o2,s2,q=1,L(SO,22),L(SN,22),0
 while T(q,s2):S(H,L(SD,A(o2,q)),Y);q=I(q)
 i=21
 while T(i,22):
  _z(m,Fc,384);bo=F(i,2);K_,T_,A7,E1=L(pl,bo),L(pl,I(bo)),L(pl,A(bo,2)),L(pl,A(bo,3));oi,ni,rc,q=L(SO,i),L(SN,i),T(i,18),0
  while T(q,ni):
   p=L(SD,A(oi,q));w=h0=h1=x_=0
   while T(x_,2):
    a5,t=ks(m,i,p,x_,K_,T_,A7,E1,Y,FC,B_,LA,LN),0
    while T(t,a5):
     o=L(on,t);O=a(L(op,t),L(H,o))
     if N(O):
      w=r(w,O)
      if rc:
       if z(x_):S(ep,U,r(F(O,32),r(o,F(h0,16))));h0=U
       else:S(ep,U,r(F(O,32),r(o,F(h1,16))));h1=U
       U=I(U)
     t=I(t)
    x_=I(x_)
   if N(w):
    S(Fc,p,w)
    if rc:S(eh,A(l(i,8,F(i,7)),p),r(h0,F(h1,16)))
   q=I(q)
  q=0
  while T(q,384):S(H,q,L(Fc,q));q=I(q)
  i=B(i,1)
 r0=r(L(H,0),r(L(H,128),L(H,256)));b=G=up=d=0
 while T(d,nf):
  a0=a(r0,vl(3,F(d,1)))
  if z(a0):d=I(d);continue
  g=L(uf,d);S(KF,b,g);S(KL,b,a_(a_(g,MV),W7));S(KB,b,G);j=0
  while T(j,4):S(KQ,l(b,2,j),L(e,l(d,2,j)));j=I(j)
  _z(m,fm,1024);V=s=0
  while T(s,3):
   p=F(s,7);v0=a(L(H,p),a0)
   if N(v0):S(ss,V,p);S(sm,V,v0);V=I(V)
   s=I(s)
  f=0
  if N(V):S(sb,0,0);S(sf,0,0);S(sn,0,V);f=1
  while N(f):
   f=B(f,1);M,pf,cn=L(sb,f),L(sf,f),L(sn,f)
   if E(M,18):u=fr(pf,8);S(fm,u,r(L(fm,u),vl(1,a(pf,255))));continue
   so,eo=F(f,3),l(M,8,F(M,7));S(c_,0,0);S(c_,1,0);q=0
   while T(q,cn):
    p,mk=L(ss,A(so,q)),L(sm,A(so,q));e_=L(eh,A(eo,p));c=0
    while T(c,2):
     pe=a(e_,N1)if z(c)else fr(e_,16);no,lo,v=l(c,8,F(c,7)),F(c,3),L(c_,c)
     while N(pe):
      ew=L(ep,pe);O=a(mk,fr(ew,32))
      if N(O):
       o=a(ew,N1);nx=A(no,o);pv=L(n0,nx)
       if z(pv):S(l0,A(lo,v),o);v=I(v)
       S(n0,nx,r(pv,O))
      pe=a(fr(ew,16),N1)
     S(c_,c,v);c=I(c)
    q=I(q)
   c=1
   while T(c,2):
    v=L(c_,c)
    if N(v):
     do,no,lo,q=F(f,3),l(c,8,F(c,7)),F(c,3),0
     while T(q,v):o=L(l0,A(lo,q));nx=A(no,o);S(ss,A(do,q),o);S(sm,A(do,q),L(n0,nx));S(n0,nx,0);q=I(q)
     S(sb,f,I(M));S(sf,f,r(pf,vl(1,M))if N(c)else pf);S(sn,f,v);f=I(f)
    c=B(c,1)
  J=wi=0
  while T(wi,1024):
   w=L(fm,wi)
   while N(w):
    M=m.C(w);lo=a(w,B(0,w));S(vx,J,r(F(wi,8),M));J=I(J);up=I(up);w=X(w,lo)
    if E(J,256):G=fp(m,vx,256,W,G);J=0
   wi=I(wi)
  if N(J):G=fp(m,vx,J,W,G)
  b=I(b);d=I(d)
 S(KB,b,G);KF_,KN,KC,K_B,KU,KE=b,F(b,2),F(b,5),G,up,up
def q2(m,D):
 a,r,X,A,B,L,S,z,N,T,G,_,I,C,V,F,n=m.O();Z=m.Z;LA,LN,SD,J,SO=D;K=lambda q:A(F(q,2),A(F(q,1),q));O=lambda x,k,y:A(F(x,k),y);global K_K;W,Y,lk,hk,hb=z4(m,52),z4(m,16),Z(52),Z(16),Z(16);P=U=f=0
 while T(f,KF_):
  d2=0
  while T(d2,4):
   g=O(f,2,d2);c=0
   while T(c,8):_,v3,v1,v6,v0=kv(m,_y(m,g,c));li,P=ui(m,lk,P,r(r(a(v0,J2),F(a(v6,J2),22)),r(F(a(v3,J2),44),F(a(v1,J2),66))));h,U=ui(m,hk,U,r(r(n(v0,22),F(n(v6,22),10)),r(F(n(v3,22),20),F(n(v1,22),30))));S(L(W,0),li,v0);S(L(W,1),li,v6);S(L(W,2),li,v3);S(L(W,3),li,v1);S(L(Y,0),h,v0);S(L(Y,1),h,v6);S(L(Y,2),h,v3);S(L(Y,3),h,v1);S(hb,h,d2);c=I(c)
   d2=I(d2)
  f=I(f)
 pl,ph,Ll,Lh=Z(88),Z(40),B(C(1,P),1),B(C(1,U),1);mp(m,W,0,P,22,pl);mp(m,Y,22,U,10,ph);B_=_B_(Z);on,op=B_[0],B_[1];fw,nf,fa,o,a2,s=Z(2688),Z(2688),Z(384),Z(384),r2_(m,1),0
 while T(s,3):
  d=F(s,7);S(fa,d,1);e=K(d);w=0
  while T(w,7):S(fw,A(e,w),a2);w=I(w)
  s=I(s)
 i=0
 while T(i,22):
  _z(m,o,384);e=F(i,2);K_,T_,A7,E1=L(pl,e),L(pl,I(e)),L(pl,A(e,2)),L(pl,A(e,3));oi,ni,q=L(SO,i),L(J,i),0
  while T(q,ni):
   d=L(SD,A(oi,q))
   if z(L(fa,d)):q=I(q);continue
   so=K(d);p=0
   while T(p,2):
    nc,t=ks(m,i,d,p,K_,T_,A7,E1,Ll,FC,B_,LA,LN),0
    while T(t,nc):
     ns,b=L(on,t),L(op,t);no=K(ns)
     if z(L(o,ns)):
      S(o,ns,1);w=0
      while T(w,7):S(nf,A(no,w),0);w=I(w)
     while N(b):l=m.C(b);lo=a(b,B(0,b));wi,sh=n(l,3),F(a(l,7),5);v=a(V(L(fw,A(so,wi)),sh),M);ix=A(no,wi);S(nf,ix,A(L(nf,ix),C(v,sh)));b=X(b,lo)
     t=I(t)
    p=I(p)
   q=I(q)
  q=0
  while T(q,384):
   ac=L(o,q);S(fa,q,ac)
   if N(ac):
    qo=K(q);w=0
    while T(w,7):S(fw,A(qo,w),L(nf,A(qo,w)));w=I(w)
   q=I(q)
  i=I(i)
 o2,s2=L(SO,22),L(J,22);u=Z(80);q=0
 while T(q,s2):
  d=L(SD,A(o2,q))
  if N(L(fa,d)):
   so=K(d);E=l=0
   while T(l,P):E=A(E,a(V(L(fw,A(so,n(l,3))),F(a(l,7),5)),M));l=I(l)
   S(u,q,E)
  q=I(q)
 eh,bx,a0,bm,bc,k=Z(1600),Z(2200),Z(2200),Z(384),1,0
 while T(k,10):
  i=A(22,k);o1,s1,q=L(SO,I(i)),L(J,I(i)),0
  while T(q,s1):S(bm,L(SD,A(o1,q)),q);q=I(q)
  e=F(k,2);K_,T_,A7,E1=L(ph,e),L(ph,I(e)),L(ph,A(e,2)),L(ph,A(e,3));oi,ni,H=L(SO,i),L(J,i),0
  while T(H,2):
   kf=O(k,1,H);fb,ho,q=C(H,i),O(kf,6,F(kf,4)),0
   while T(q,ni):
    d=L(SD,A(oi,q));hd=p=0
    while T(p,2):
     nc,t=ks(m,i,d,p,K_,T_,A7,E1,Lh,fb,B_,LA,LN),0
     while T(t,nc):
      S(bx,bc,r(L(bm,L(on,t)),F(hd,8)));b=L(op,t);mw=0
      while N(b):l=m.C(b);lo=a(b,B(0,b));mw=r(mw,C(N1,F(l,4)));b=X(b,lo)
      S(a0,bc,mw);hd=bc;bc=I(bc);t=I(t)
     p=I(p)
    S(eh,A(ho,q),hd);q=I(q)
   H=I(H)
  k=I(k)
 rc,W1,bw,nb,ba,o=_c(m,n(FC,22)),r2_(m,65537),Z(80),Z(80),Z(80),Z(80);s3=L(J,32);nk=j=0
 while T(j,1024):
  if z(a(V(L(rc,n(j,8)),a(j,255)),1)):j=I(j);continue
  _z(m,ba,80);q=0
  while T(q,s3):S(ba,q,1);S(bw,q,W1);q=I(q)
  k=9
  while T(k,10):
   _z(m,o,80);ni,H=L(J,A(22,k)),a(V(j,k),1);kf=O(k,1,H);ho,q=O(kf,6,F(kf,4)),0
   while T(q,ni):
    ed=L(eh,A(ho,q))
    while N(ed):
     ev=L(bx,ed);a1=a(ev,255)
     if N(L(ba,a1)):
      if z(L(o,q)):S(o,q,1);S(nb,q,0)
      S(nb,q,A(L(nb,q),a(L(bw,a1),L(a0,ed))))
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
    while T(l,U):
     b_=a(V(bv,F(l,4)),N1)
     if N(b_):tt=A(tt,_m(m,fc,b_));mk=r(mk,C(1,L(hb,l)))
     l=I(l)
   q=I(q)
  if G(tt,EN_MIN):wi=n(j,6);S(FM,wi,r(L(FM,wi),C(mk,F(a(j,63),2))));nk=I(nk)
  j=I(j)
 K_K=nk
def _init_setup(m=Q):
 m=Mach(191)if m is Q else m;a,r,X,A,_,L,S,_,N,T,_,_,I,o,B,_,_=m.O();c,b,Z=m.a3,m.s3,m.Z;_z(m,0,27500);g=0
 while T(g,191):S(0,g,_ROM[g]);g=I(g)
 global _SP,D8,D9,D10,D11,T8,T9,T10,T11A,T11B,G16,W7,R2,CB,TC,C11,C0_,WC1,W2_,W3_,WC,RI,FS,TM,TH,KT,KF,KQ,KL,KB,KP,KM,FM,V3,V0,V8,B1,S4;D8,D9,D10,D11=L(47,8),L(47,9),L(47,10),L(47,11);T8,T9,T10,T11A,T11B=L(186,0),L(186,1),L(186,2),L(186,3),L(186,4);d=63;t=m.s0;G16=c(c(c(L(d,0),t(L(d,1))),b(L(d,9),D9)),m.s1(L(d,14)));W7=c(c(c(L(d,1),t(L(d,2))),b(L(d,10),D10)),m.s1(L(d,15)));RI,j=Z(NB),0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(B(l,j),1)):w=r(w,o(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 FS=Z(128);i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=k=h=0
 while T(k,7):TM=r(TM,o(511,h));TH=r(TH,o(512,h));h=A(h,36);k=I(k)
 n,e,s,y=L(79,0),L(79,1),L(79,2),L(79,3);f,p,z,C=L(83,0),L(83,1),L(83,2),L(83,3);R2=a(X(p,c(c(b(p,m.S1(f)),m.S1(X(f,D8))),D9)),M);u=b(e,m.S0(n));x=b(b(b(p,e),m.S1(f)),L(0,9));CB=b(x,u);TC=c(CB,FC);C11=b(b(y,m.S0(s)),m.MJ(s,e,n));C0_=b(s,m.S0(e));WC1=b(b(b(b(b(C,y),C11),m.S1(z)),m.CH(z,p,f)),L(0,11));W2_=m.s1(L(87,2));W3_=m.s1(L(87,3));WC=Z(9);S(WC,0,n);S(WC,1,u);S(WC,2,C0_);S(WC,3,C11);S(WC,4,a(e,n));S(WC,5,X(e,n));S(WC,6,x);S(WC,7,f);S(WC,8,X(f,M));KQ,KT,KF,KL,KB,KP,KM,FM=Z(104),Z(4),Z(26),Z(26),Z(27),Z(2340),Z(130),Z(16);_SP=m.p;D=id_(m);q=m.p;q1(m,D);m.p=q;q2(m,D);m.p=_SP;V3,V0,V8,B1,S4=Z(256),Z(256),Z(256),Z(256),Z(8);l=0
 while T(l,256):S(V3,l,m.U(J3,l));S(V0,l,m.U(J0,l));S(V8,l,m.U(J8,l));S(B1,l,o(1,l));l=I(l)
 S(S4,0,0);S(S4,1,1);S(S4,2,2);S(S4,3,3);S(S4,4,4);S(S4,5,5);S(S4,6,0);S(S4,7,6);_SP=m.p;return m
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
def stage2_id351_search(m,ba,be,ca,ce,w0,a0,nt,ne,nl,mx=10000):
 a,r,X,A,B,L,S,z,_,T,G,E,I,_,vr,fl,fr=m.O();g,b,Z,W,o,p,s=m.a3,m.s3,m.Z,m.S0,m.S1,m.CH,m.MJ;c,h,pa,F,Y,w2,H,e=Z(12),Z(8),Z(8),Z(8),Z(4),Z(4),Z(1024),Z(16);C=P=U=D=V=d=0
 while T(d,nt):
  r0=0 if z(d)else m.Q(a0);j=0
  while T(j,4):v=L(w0,j)if z(d)else a(vr(r0,fl(j,5)),M);S(Y,j,v);S(w2,j,g(v,L(47,A(12,j))));j=I(j)
  _j(m,ba,be,Y,c,h,4,12);_j(m,ca,ce,w2,pa,F,4,12);l,t,e2,e3,f0,J,f2=L(h,0),L(h,1),L(h,2),L(h,3),L(F,0),L(F,1),L(F,2)
  if z(a(fr(l,30),1))and E(f0,X(l,L(47,8)))and E(J,g(g(b(t,o(l)),o(f0)),L(47,9))):
   n=a(X(t,J),M);pc=k=0
   while T(k,32):pc=A(pc,a(vr(n,k),1));k=I(k)
   if m.nq(pc,8):d=I(d);continue
   tc=b(b(b(f2,e2),b(o(J),o(t))),L(47,10));fo=u=0
   while 1:
    if E(b(p(J,f0,u),p(t,l,u)),tc):C=u;fo=1;break
    u=a(B(u,n),n)
    if z(u):break
   if z(fo):d=I(d);continue
   if G(V,mx):break
   V=I(V);j=3
   while T(j,4):S(c,A(j,4),L(c,j));j=B(j,1)
   j=3
   while T(j,4):q=L(c,A(j,3));S(c,j,g(g(b(L(h,j),L(c,A(j,4))),W(q)),s(q,L(c,A(j,2)),L(c,A(j,1)))));j=B(j,1)
   N,a1,a2,a3=L(c,0),L(c,1),L(c,2),L(c,3);c1=b(b(a3,W(a2)),s(a2,a1,N));wc=b(b(b(b(b(e3,a3),c1),o(e2)),p(e2,t,l)),L(0,11));c0=b(a2,W(a1));K=X(n,M);st=r(a(0x9e3779b9,K),a(K,B(0,K)));w=y=f=i=0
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
     if T(D,nv):D=nv;U=A(O,q)
     q=I(q)
    j=0
    while T(j,4):S(e,j,L(Y,j));S(e,A(j,4),L(c,j));S(e,A(j,8),L(h,j));j=I(j)
    S(e,12,C);S(e,13,n);S(e,14,U);S(e,15,D)
  d=I(d)
 return C,P,U,D,e
def step_syn_fixed(m,z,km):
 x,a,r,n,F,Y,X,W,Z,H=m.x,m.a,m.r,m.n,m.fa,m.my,m.x3,m.ax,m.mn,m.an;d6,aq,b4,av,b5,az,b0,b1,ar,au,b2,bd,bf,bi,b3,aw,b6,ax,ay,bj,b8,b9,ba,bc,be,bg,b7,bh=z;m.z=d6;e0,e1,e3,e4,e6,e7,e8,ea,ec,ed,db,eg,eh,ei,el,em,en,eo,ep,eq,er,es,et,ev,ew,ex,ey,ez,f0,fc,b,c,R,o,q,s,t,u,y,A,B,E,L,N,p,O,P,Q,S,T,U,V,a0,a1,a2,D,a3,a4,a5,M,a6,a7,a8,a9,d7,d8,d9,da,dc,dd,de,df,dg,dh,di,d,dj,dk,dl,dn,do,dq,dr,ds,dt,du,e,dv,dw,dx,f,dy,dz,g,h,an,ap,bk,bm,bo,bq,bs,bu,bw,by,c0,c2,c4,c6,c8,ca,cc,ce,cg,ci,ck,cm,co,cq,cs,cu,cw,d1,d4,i,j,ao,at,bl,bn,bp,br,bt,bv,bx,bz,c1,c3,c5,c7,c9,cb,cd,cf,ch,cj,cl,cn,cp,cr,ct,cv,cx,d2,d5,k,l,fe,dp,fa,ej=km;ff=x(b3,av);cy=x(ay,b1);d0=x(bd,b4);f5=x(be,av);ee=x(cy,av);fb=x(bd,bi);ek=x(aw,b5);fd=X(ar,au,fa);dm=X(b4,ar,fe);eu=x(bf,b6);f6=X(dp,ar,aw);f8=x(b2,bh);cz=x(aq,ay);f1=x(cz,ba);eb=x(b2,b9);f7=x(bj,ar);e5=x(f7,bf);f4=x(bi,be);f9=x(aq,ar);f3=x(bg,b5);e2=x(b8,au);e9=x(bj,bc);d3=x(bd,ba);ef=x(b3,bg);f2=x(fd,ba);C=x(o,aq);b=a(o,aq);v,c=F(b4,q,b);ak,b=F(av,s,c);G,c=F(b5,t,b);I,b=F(az,u,c);w,c=F(b0,y,b);y,b=F(b1,A,c);aj,c=F(ar,B,b);J,b=F(au,E,c);K,c=F(b2,L,b);A,b=F(bd,N,c);B=x(b,p);c=a(b,p);j,b=F(bi,O,c);k,c=F(b3,P,b);l,b=F(aw,Q,c);o,c=F(b6,S,b);p,b=F(ax,T,c);q,c=F(ay,U,b);s,b=F(bj,V,c);t,c=F(b8,a0,b);u,d=F(b9,a1,c);ai,b=F(ba,a2,d);E=x(b,D);c=a(b,D);D,b=F(be,a3,c);g,c=F(bg,a4,b);h,b=F(b7,a5,c);i=x(b,M);c=a(b,M);e,b=F(bf,a6,c);f,c=F(aq,a7,b);d,b=F(bc,a8,c);c=x(b,x(a9,bh));b=x(g,x(w,A));N=x(h,x(y,B));O=x(i,x(aj,j));P=x(e,x(J,k));Q=x(f,x(K,l));S=x(d,x(A,o));T=x(c,x(B,p));U=X(j,q,R);V=x(C,x(k,s));a0=x(v,x(l,t));bb=x(ak,x(o,u));a1=x(G,x(p,ai));a2=x(I,x(q,E));a3=x(w,x(s,D));a4=x(y,x(t,g));a5=x(aj,x(u,h));a6=x(J,x(ai,i));a7=x(K,x(E,e));a8=x(A,x(D,f));a9=x(B,x(g,d));aa=x(j,x(h,c));ab=x(k,x(i,R));ac=x(l,x(C,e));ad=x(o,x(v,f));ae=x(p,x(ak,d));af=x(q,x(G,c));ag=x(s,x(I,R));ah=x(t,x(C,w));al=x(u,x(v,y));am=W(an,C,ao);an=W(ap,v,at);ao=W(bk,ak,bl);ap=W(bm,G,bn);bk=W(bo,I,bp);bl=W(bq,w,br);bm=W(bs,y,bt);bn=W(bu,aj,bv);bo=W(bw,J,bx);bp=W(by,K,bz);bq=W(c0,A,c1);br=W(c2,B,c3);bs=W(c4,j,c5);bt=W(c6,k,c7);bu=W(c8,l,c9);bv=W(ca,o,cb);bw=W(cc,p,cd);bx=W(ce,q,cf);by=W(cg,s,ch);bz=W(ci,t,cj);c0=W(ck,u,cl);c1=W(cm,ai,cn);c2=W(co,E,cp);c3=W(cq,D,cr);c4=W(cs,g,ct);c5=W(cu,h,cv);c6=W(cw,i,cx);c7=W(d1,e,d2);c8=W(d4,f,d5);at=H(aq,d7);c9=H(b4,d8);ca=H(av,d9);cb=H(b5,da);cc=H(az,dc);cd=H(b0,dd);ce=H(b1,de);cf=H(ar,df);cg=H(au,dg);ch=H(b2,dh);ci=H(bd,di);cj=H(bi,dj);ck=H(b3,dk);cl=H(aw,dl);cm=H(b6,dn);cn=H(ax,do);co=H(ay,dq);cp=H(bj,dr);cq=H(b8,ds);cr=H(b9,dt);cs=H(ba,du);ct=H(be,dv);cu=H(bg,dw);cv=H(b7,dx);cx=H(bf,dy);d1=H(aq,dz);cw,L=F(X(d0,fb,ba),b,e0);c,M=F(ff,N,e1);d,N=F(x(ek,be),O,e3);e,O=F(X(b6,bg,az),P,e4);f,P=F(X(ax,b0,b7),Q,e6);g,Q=F(cy,S,e7);h,R=F(e5,T,e8);i,S=F(x(e2,aq),U,ea);j,T=F(x(eb,bc),V,ec);k,U=F(x(d3,bh),a0,ed);V=a(bb,db);l,a0=F(x(f4,aq),a1,eg);o,a1=F(x(ef,b4),a2,eh);p,a2=F(X(b7,av,aw),a3,ei);q,a3=F(x(b6,b5),a4,el);s,a4=F(X(bf,ax,az),a5,em);t,a5=F(x(cz,b0),a6,en);u,a6=F(x(e9,b1),a7,eo);v,a7=F(X(bh,ar,b8),a8,ep);w,a8=F(x(b9,au),a9,eq);y,a9=F(X(f1,b2,ay),aa,er);A,aa=F(d0,ab,es);B,ab=F(f5,ac,et);C,ac=F(x(f3,bi),ad,ev);D,ad=F(X(b3,az,b7),ae,ew);E,ae=F(x(aw,b0),af,ex);G,af=F(x(eu,b1),ag,ey);I,ag=F(x(f9,ax),ah,ez);J,ah=F(X(ay,au,bc),al,f0);K=x(x(f8,bj),x(ai,x(ak,aj)));b,ai=F(c,L,am);L,aj=F(d,M,an);M,ak=F(e,N,ao);N,al=F(f,O,ap);O,am=F(g,P,bk);P,an=F(h,Q,bl);Q,ao=F(i,R,bm);i,ap=F(j,S,bn);j,S=F(k,T,bo);k,T=F(x(bb,db),U,bp);R,d=F(l,V,bq);c,U=F(o,a0,br);l,V=F(p,a1,bs);o,a0=F(q,a2,bt);p,a1=F(s,a3,bu);q,a2=F(t,a4,bv);s,a3=F(u,a5,bw);t,a4=F(v,a6,bx);u,a5=F(w,a7,by);v,a6=F(y,a8,bz);w,a7=F(A,a9,c0);y,f=F(B,aa,c1);e,a8=F(C,ab,c2);A,a9=F(D,ac,c3);B,D=F(E,ad,c4);C,h=F(G,ae,c5);g,G=F(I,af,c6);E,br=F(J,ag,c7);bq=x(c8,x(ah,x(K,fc)));I=x(at,b);K=a(at,b);J,aa=F(L,ai,c9);L,ab=F(M,aj,ca);M,ac=F(N,ak,cb);N,ad=F(O,al,cc);O,ae=F(P,am,cd);P,af=F(Q,an,ce);Q,ag=F(i,ao,cf);i,ah=F(j,ap,cg)
 j,ai=F(k,S,ch);k,aj=F(R,T,ci);R=x(d,c);T=a(d,c);S,ak=F(l,U,cj);l,U=F(o,V,ck);o,V=F(p,a0,cl);p,a0=F(q,a1,cm);q,al=F(s,a2,cn);a1,am=F(t,a3,co);a2,an=F(u,a4,cp);a3,ao=F(v,a5,cq);a4,ap=F(w,a6,cr);a5,at=F(y,a7,cs);a6=x(f,e);a7=a(f,e);f,bb=F(A,a8,ct);a8,bk=F(B,a9,cu);a9,bn=F(C,D,cv);bl=x(h,g);bo=a(h,g);bm,bp=F(E,G,cx);G=Y(n(ee),cw);d=a(ee,d6);c=Y(x(ek,dp),I);b=H(aq,d6);D,e=F(c,b,d);c=Y(x(e2,az),J);b=Y(n(b4),K);B,d=F(c,b,e);c=Y(x(eb,b0),L);b=Y(n(av),aa);y,e=F(c,b,d);c=Y(x(d3,b1),M);b=Y(n(b5),ab);w,d=F(c,b,e);c=Y(x(e5,e9),N);b=Y(n(az),ac);M,e=F(c,b,d);c=Y(X(dm,au,be),O);b=Y(n(b0),ad);L,d=F(c,b,e);c=Y(x(ef,b2),P);b=Y(n(b1),ae);K,e=F(c,b,d);c=Y(X(d3,f2,aw),Q);b=Y(n(ar),af);J,d=F(c,b,e);c=Y(x(eu,bh),i);b=Y(n(au),ag);I,e=F(c,b,d);c=Y(X(dm,bi,ax),j);b=Y(n(b2),ah);E,d=F(c,b,e);c=Y(X(b3,bj,ay),k);b=Y(n(bd),ai);C,e=F(c,b,d);c=Y(x(dp,ej),R);b=Y(n(bf),aj);A,d=F(c,b,e);c=Y(X(b6,b7,b8),S);b=Y(n(dm),T);v,e=F(c,b,d);c=Y(n(x(ax,b9)),l);b=Y(n(b3),ak);u,d=F(c,b,e);c=Y(f1,o);b=Y(n(aw),U);t,e=F(c,b,d);c=Y(X(f6,bc,b4),p);b=Y(n(b6),V);s,d=F(c,b,e);c=Y(x(f5,b8),q);b=Y(n(ax),a0);q,e=F(c,b,d);c=Y(x(f3,b9),a1);b=Y(n(ay),al);p,d=F(c,b,e);c=Y(x(f2,az),a2);b=Y(n(f6),am);o,e=F(c,b,d);c=Y(X(bh,b0,bc),a3);b=Y(n(b8),an);l,d=F(c,b,e);c=Y(x(f4,b1),a4);b=Y(n(b9),ao);k,e=F(c,b,d);d=Y(x(f7,bg),a5);b=Y(n(ba),ap);c=a(x(d,b),x(e,b));d=x(b,c);c=Y(x(fa,ej),a6);b=Y(n(bc),at);j,e=F(c,b,d);c=Y(x(f8,b7),f);b=Y(n(be),a7);i,f=F(c,b,e);d=Y(n(fb),a8);b=Y(n(bg),bb);c=a(x(d,b),x(f,b));d=x(b,c);c=Y(x(e5,f9),a9);b=Y(n(fd),bk);h,e=F(c,b,d);c=Y(x(fe,ej),bl);b=Y(n(bh),bn);g,d=F(c,b,e);c=Y(x(ff,b7),bm);b=Y(n(bi),bo);e,f=F(c,b,d);b=x(bp,x(d1,x(br,bq)));c=Y(n(x(ek,bj)),b);b=r(y,r(B,r(G,D)));return(G,D,B,y,w,M,L,K,J,I,E,C,A,v,u,t,s,q,p,o,l,k,j,i,h,g,e,x(f,c)),r(w,b)
def e5(m,R,o):a,r,f=m.a,m.r,m.F;u=lambda Z,j:r(f(Z,1),a(R[j],o));return u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(u(a(R[27],o),26),25),24),23),22),21),20),19),18),17),16),15),14),13),12),11),10),9),8),7),6),5)
def e0(m,R,o):a,r,f=m.a,m.r,m.F;u=lambda Z,j:r(f(Z,1),a(R[j],o));return u(u(u(u(u(e5(m,R,o),4),3),2),1),0)
def il_(m,R,o,Z):a,x,f=m.a,m.x,m.F;q=m.n(o);u=lambda j:x(R[j],a(x(R[j],f(Z,256-j)if j else Z),o));v=lambda j:a(R[j],q);return(u(0),u(1),u(2),u(3),u(4),u(5),u(6),u(7),u(8),u(9),u(10),u(11),u(12),u(13),u(14),u(15),u(16),u(17),u(18),v(19),v(20),v(21),v(22),v(23),v(24),v(25),v(26),v(27))
def hu(m,R,G,I,Z):a,r,x,f=m.a,m.r,m.x,m.F;u=lambda j:r(R[j],a(f(I,256-j)if j else I,G));v=lambda j:x(R[j],a(f(Z,261-j)if j-5 else Z,G));return(u(0),u(1),u(2),u(3),u(4),v(5),v(6),v(7),v(8),v(9),v(10),v(11),v(12),v(13),v(14),v(15),v(16),v(17),v(18),*R[19:])
def ch_(m,R,d):a=m.a;u=lambda j:a(R[j],d);return(*R[:19],u(19),u(20),u(21),u(22),u(23),u(24),u(25),u(26),u(27))
def c0_(m,R):r,x,f=m.r,m.x,m.F;d=lambda j:x(R[j],f(R[j],128));w=lambda c,j:r(c,d(j));return w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(w(d(0),1),2),3),4),5),6),7),8),9),10),11),12),13),14),15),16),17),18),19),20),21),22),23),24),25),26),27)
def k4(m,w,LM,wm,V,s,rx,m4,fi,a0,a1,w_,wx):
 a,r,x,n,L,F,X=m.a,m.r,m.x,m.n,m.d,m.fa,m.x3;W,w1,w2,w3,w4,w5,w6,w7,w8,w9,wa,wb,wc,wd,we,wf,wg,wh=wm;Y,r1,r2,r3,r4,r5,r6,r7,r8,r9,ra,rb,rc,rd,re,rf,rg,rh,ri,rj,rk,rl,V,Z,ro,rp,rq,rr,rs=V;p=L(w,0);b=x(p,W);c=a(p,W);d,c=F(L(w,1),w1,c);e,c=F(L(w,2),w2,c);f,c=F(L(w,3),w3,c);g,c=F(L(w,4),w4,c);i,c=F(L(w,5),w5,c);j,c=F(L(w,6),w6,c);l,c=F(L(w,7),w7,c);o,c=F(L(w,8),w8,c);q,c=F(L(w,9),w9,c);t,c=F(L(w,10),wa,c);u,c=F(L(w,11),wb,c);z,c=F(L(w,12),wc,c);A,c=F(L(w,13),wd,c);B,c=F(L(w,14),we,c);C,c=F(L(w,15),wf,c);D,c=F(L(w,16),wg,c);E=X(L(w,17),wh,c);v=x(b,Y);k=a(b,Y);G=X(v,l,f);v,k=F(d,r1,k);H=X(v,o,g);v,k=F(e,r2,k);I=X(v,q,i);v,k=F(f,r3,k);J=X(v,t,j);v,k=F(g,r4,k);K=X(v,u,l);v,k=F(i,r5,k);M=X(v,z,o);v,k=F(j,r6,k);N=X(v,A,q);v,k=F(l,r7,k);O=X(v,B,t);v,k=F(o,r8,k);P=X(v,C,u);v,k=F(q,r9,k);Q=X(v,D,z);v,k=F(t,ra,k);R=X(v,E,A);v,k=F(u,rb,k);S=X(v,G,B);v,k=F(z,rc,k);T=X(v,H,C);v,k=F(A,rd,k);U=X(v,I,D);v,k=F(B,re,k);h=x(v,X(J,E,b));v,k=F(C,rf,k);h=r(h,x(v,X(K,G,d)));v,k=F(D,rg,k);h=r(h,x(v,X(M,H,e)));v,k=F(E,rh,k);h=r(h,x(v,X(N,I,f)));v,k=F(G,ri,k);h=r(h,x(v,X(O,J,g)));v,k=F(H,rj,k);h=r(h,x(v,X(P,K,i)));v,k=F(I,rk,k);h=r(h,x(v,X(Q,M,j)));v,k=F(J,rl,k);h=r(h,x(v,X(R,N,l)));v,k=F(K,V,k);h=r(h,x(v,X(S,O,o)));v=x(M,Z);h=r(h,x(x(v,k),X(T,P,q)));y=a(n(h),LM)
 if m.z0(y):return 0
 k=r(a(M,Z),a(k,v));v,k=F(N,ro,k);h=r(h,x(v,X(U,Q,t)));v,k=F(O,rp,k);h=r(h,x(v,X(b,R,u)));v,k=F(P,rq,k);h=r(h,x(v,X(d,S,z)));v,k=F(Q,rr,k);h=r(h,x(v,X(e,T,A)));v,k=F(R,rs,k);h=r(h,x(v,X(f,U,B)));y=a(n(h),LM)
 if m.z0(y):return 1
 s.kf(y,(b,d,e,f,g,i,j,l,o,q,t,u,z,A,B,C,D,E,G,H,I,J,K,M,N,O,P,Q,R,S,T,U),k,rx,m4,fi,a0,a1,w_,wx);return 1
def _cm(m,r):L,c,a=m.d,m.a3,m.s3;d,i,o,p,e,j,k,q=L(r,0),L(r,1),L(r,2),L(r,3),L(r,4),L(r,5),L(r,6),L(r,7);f=c(m.S0(d),m.MJ(d,i,o));l=a(p,f);n=a(a(a(a(a(0,f),q),m.S1(e)),m.CH(e,j,k)),L(0,0));b=c(k,L(0,1));g=c(a(a(a(a(G16,W2_),TC),n),0),b);h=a(b,g);return g,l,d,i,e,j,h,a(TC,h)
def scr_cw9_m(m,w):
 if m.z3(m.n3(w,1)):return 0
 i=0
 while m.l1(i,3):
  n=m.n3(m.v6(w,m.d(109,i)),15)
  if m.l3(n,6)or m.g3(n,10):return 0
  i=m.i1(i)
 return 1
def _f9t(m,w):a,r,x,b,d=m.n3,m.o3,m.k3,m.R,m.L;e=x(a(b(w,12),1),1);j=a(b(w,23),1);k=a(b(w,27),1);c=x(a(x(b(w,1),b(w,29)),1),1);f=x(x(e,k),c);g=c;h=x(x(e,j),c);i=x(e,c);return f,g,h,i,r(r(d(f,13),d(g,19)),r(d(h,26),d(i,30)))
def kw_m(m,l,o,p,q,s,i,k,n):
 L,S,A,B,T,I,a=m.d,m.t,m.a1,m.b1,m.l1,m.i1,m.s3;j=0
 while T(j,4):S(i,j,L(l,B(3,j)));S(k,j,L(l,B(7,j)));S(i,A(j,8),L(79,j));S(k,A(j,12),L(83,j));S(n,A(j,12),L(87,j));j=I(j)
 S(i,4,o);S(i,5,p);S(i,6,q);S(i,7,s);r=0
 while T(r,12):
  d=L(i,r);f=L(k,r);g=L(k,I(r));h=L(k,A(r,2));e=L(k,A(r,3))
  if T(r,8):b=L(i,A(r,3));c=a(a(L(i,A(r,4)),m.S0(b)),m.MJ(b,L(i,A(r,2)),L(i,I(r))));S(k,A(r,4),m.a3(d,c))
  else:c=a(L(k,A(r,4)),d)
  S(n,r,a(a(a(a(c,f),m.S1(e)),m.CH(e,h,g)),L(0,r)));r=I(r)
_ew=lambda m,W_:m.a3(m.a3(m.a3(m.d(W_,1),m.s0(m.d(W_,2))),m.d(W_,10)),m.s1(m.d(W_,15)));MS,CP,D_,QC,QF,WH,SC,ME,GATE,DS=192,64,32768,640,384,512,1,24,1856,4096;WIN=1<<24;EV_MAX=(1188,68227,64268,535,187573,545195,225626,197857,156227,58343,389445,142992,1134,68538,91502,7875,5427,1857,51931,1972,480,534,44,69854,119964,199519,65801);EV_SEL=(2000,150000,150000,3000,400000,1000000,800000,500000,500000,250000,800000,400000,50000,250000,250000,50000,50000,2500,150000,25000,25000,50000,500,400000,400000,500000,400000);gw=(1,)+(0,)*26;g8=(0,16,16,1)+(4096,)*6+(2600,2800,256,256,1024,1024,1856,1,130,1,1,0,0,4096,2600,4096,4096);gF=g8[:21]+(1,1)+g8[23:];g0=(0,)*27;b2=lambda m,v:(m.S(v,O1,0),m.S(m.R(v,1),O1,0));b4=lambda m,v:b2(m,v)+b2(m,m.R(v,2));b8=lambda m,v:b4(m,v)+b4(m,m.R(v,4));b6=lambda m,v:b8(m,v)+b8(m,m.R(v,8));m8=lambda m,v:b6(m,v)+b2(m,m.R(v,16));m9=lambda m,v:b6(m,v)+b8(m,m.R(v,16))+b4(m,m.R(v,24))+(m.S(m.R(v,28),O1,0),);b3_=lambda m,v:b6(m,v)+b6(m,m.R(v,16));b1_=lambda m,v:b6(m,v)+b8(m,m.R(v,16))+b4(m,m.R(v,24))+b2(m,m.R(v,28))+(m.S(m.R(v,30),O1,0),)
class Attack:
 def __init__(s,win=WIN,oracle=Q,check=0,k4=1,screen=Q,wmax=Q,dm=Q,m=Q):s.X,s.p,s.n,s.N,s.y,s.O=wmax,(SC if screen is Q else screen),k4,win,check,oracle;m=s.m=Mach()if m is Q else m;Z=(dm if dm is not Q else m).Z;s.P=s.S=s.T=_Z28;s.d=0;s.K=_Z161;s.Z,s.Q,s.L,s.H,s.b,s.fs=Z(20480),Z(QC),Z(256),Z(WH),Z(128),Z(128);s.j,s.h,s.M,s.V,s.U,s.Y=Z(DS>>2),Z(DS>>8),Z(16),Z(8),Z(16),Z(16);s._A,s._E,s.ma,s.mb,s.gb=Z(12),Z(16),Z(4),Z(4),Z(27);s.C9,s.D=TC,([0,0,0,0,0,0,0]if check else Q);s.g,s.G,s.u,s.wo=Q,_Z23,0,_Z23;s.f=s.J=s.W=0;s._ze()
 def _ze(s):s.e0=s.e1=s.e2=s.e3=s.e4=s.e5=s.e6=s.e7=s.e8=s.e9=s.eA=s.eB=s.eC=s.eD=s.eE=s.eF=s.eG=s.eH=s.eI=s.eJ=s.eK=s.eL=s.eM=s.eN=s.eO=s.eP=s.eQ=0
 ev=lambda s:(s.e0,s.e1,s.e2,s.e3,s.e4,s.e5,s.e6,s.e7,s.e8,s.e9,s.eA,s.eB,s.eC,s.eD,s.eE,s.eF,s.eG,s.eH,s.eI,s.eJ,s.eK,s.eL,s.eM,s.eN,s.eO,s.eP,s.eQ)
 def rw(s,d,w=Q):
  if w is not Q:s.X=w
  s._ze();s.u=s.f=s.W=0;s.g=Q
 def ws(s,cv=Q):
  m=s.m;L,S,F,p,y,d,G,q,I,g,z,A,a,r,b=m.d,m.t,m.L,m.R,m.W,m.a3,m.a1,m.l1,m.g1,m.i1,m.z3,m.j3,m.n3,m.o3,m.k3;t,e=s.M,s.V;s.k=i=0;x=1 if cv is not Q else 0
  while 1:
   if s.C(gw):return
   s.e0=d(s.e0,1)
   if z(x):
    J=m.Q(s.O);K=m.Q(s.O);j=0
    while q(j,8):h=F(j,5);S(t,j,a(y(J,h),M));S(t,G(j,8),a(y(K,h),M));j=g(j)
    B=m.h(39,t)
   else:B=cv;x=0
   j=0
   while q(j,8):S(e,j,L(B,j));j=g(j)
   C,u,v,w,D,f,N,E=_cm(m,e)
   if A(s.p)and z(scr_cw9_m(m,E)):
    i=g(i)
    if I(i,D_):s.k=1;return
    continue
   break
  s.w,s.e,s.v,s.l,s.t,s.z,s.C1=C,u,v,w,D,f,N;s.c6,s.c7,s.c8,s.c9,s.c=_f9t(m,E);l=b(v,w);n=b(D,f);o=d(d(d(d(d(C,a(v,w)),r(l,1)),1),a(f,b(n,M))),a(b(l,M),142610432))
  if A(a(n,1)):o=d(o,a(b(u,f),1))
  s.K=b3_(m,o)+b3_(m,u)+b1_(m,p(b(l,M),1))+b1_(m,p(n,1))+b1_(m,p(f,1))+(m.S(s.c6,O1,0),m.S(s.c7,O1,0),m.S(s.c8,O1,0),m.S(s.c9,O1,0));_z(m,s.Z,20480);_z(m,s.Q,QC);_z(m,s.h,16);j=0
  while q(j,256):S(s.L,j,m.r(N0,j));j=g(j)
  c=lambda k:(L(RI,k),L(RI,k+1),L(RI,k+2),L(RI,k+3));s.P=c(0)+c(4)+c(8)+c(12)+c(16)+c(20)+c(24);s.S=_Z28;s.T=_Z28;s.r=s.i=s.q=s.x=s.A=s.E=s.I=s.J=0;s.a=CP;s._i=256
  if s.y:s.wo=s.ev()
 def il(s,c,lo,l,v):
  s.eB=s.m.a3(s.eB,1);Z=L6(s.m,v,l)if l is not Q else v
  if s.m.z3(c):s.P=il_(s.m,s.P,lo,Z)
  else:s.S=il_(s.m,s.S,lo,Z)
 def kd(s,t,u):
  if s.C(g8):return 0
  m=s.m;a,r,n,L,S,i,e,j,k,l,c=m.a,m.r,m.n,m.d,m.t,m.L,m.R,m.V,m.W,m.i1,m.n3;p=r(i(t,32),u);h=e(m.k3(t,u),20);d=0
  while 1:
   s.eG=m.a3(s.eG,1);o=e(h,8);b=c(h,255);q=L(s.h,o);f=e(h,2);g=i(c(h,3),6)
   if m.z3(c(k(q,b),1)):
    if m.l1(s.J,GATE):S(s.j,f,r(a(L(s.j,f),n(j(J6,g))),j(p,g)));S(s.h,o,r(q,L(B1,b)));s.J=l(s.J);d=1
    break
   if m.eq(a(k(L(s.j,f),g),J6),p):d=0;break
   h=c(l(h),4095)
  return d
 def ke(s,b,c,u,d,e):
  if s.C(g8):return
  m=s.m;s.eH=m.a3(s.eH,1);s.kq(b,c,u,d,e)
  if m.j3(s.W):return
  a=m.g1(s.J,GATE);s.f=1 if a else 0
  if s.C(g0 if a else g8):return
  if m.j3(s.f):s.W=1
 def kf(s,h1,y,k1,a2,m4,fi,a0,a1,w,w9):
  m=s.m;u=s.C
  if m.j3(s.W)or u(g8):return
  s.eJ=m.a3(s.eJ,1);a,r,x,n,L,S,fl,Z,g,z,F,f,c,N,O,t,b,h,P=m.a,m.r,m.x,m.n,m.d,m.t,m.L,m.R,m.a3,m.s3,m.a1,m.l1,m.i1,m.z3,m.j3,m.q3,m.n3,m.o3,m.k3;d,T=s.U,s.Y;l=0
  while f(l,4):
   if N(b(m.v6(m4,l),1)):l=c(l);continue
   A=g(a2,L(KT,l));o=k1;U=0;i=29
   while f(i,32):
    I=y[i];p=b(m.v6(A,i),1)
    if O(p):v=x(n(I),o);o=r(I,o)if f(i,31)else o
    else:v=x(I,o);o=a(I,o)if f(i,31)else o
    e=x(v,x(y[b(F(i,7),31)],y[m.b1(i,14)]));U=e if m.e3(i,29)else r(U,e);i=c(i)
   G=a(n(U),h1)
   while m.nz(G):
    if u(g8):return
    s.eK=g(s.eK,1);j=m.C(G);lo=L(B1,j);G=x(G,lo);B=p=0
    while f(p,32):
     if O(b(m.W(y[p],j),1)):B=h(B,m.u6(1,p))
     p=c(p)
    if s.y:s.D[4]+=1;assert s0(B)==((B+A)&M)
    C=z(B,w);D=L(WC,0);pU=h(C,D);pV=b(C,D);p9=g(a1,L(WC,1));p0=g(C,L(WC,2));w3,w4,w5,w6,w7,w8=L(WC,3),L(WC,4),L(WC,5),L(WC,6),L(WC,7),L(WC,8);J=L(KQ,F(fl(fi,2),l));V=J;k=0
    while f(k,8):
     K=b(J,M);J=Z(J,32);e1=g(K,w3);e0=z(p0,P(w4,b(K,w5)));e9=z(p9,h(b(K,pU),pV))
     if t(z(z(w6,e9),h(b(e1,w7),b(e0,w8))),w9):k=c(k);continue
     if u(gF):return
     s.eL=g(s.eL,1);kw_m(m,s.V,a0,a1,C,K,s._A,s._E,d)
     if t(L(d,9),w9)or t(_ew(m,d),W7)or N(m.iF(L(d,10),D10,T10)):k=c(k);continue
     if s.y:s.D[5]+=1
     W=V;E=0
     while f(E,8):
      if u(gF):return
      s.eL=g(s.eL,1);kw_m(m,s.V,a0,a1,C,b(W,M),s._A,s._E,d);W=Z(W,32)
      if t(L(d,9),w9)or t(_ew(m,d),W7)or N(m.iF(L(d,8),D8,T8)):E=c(E);continue
      if u(gF):return
      s.eM=g(s.eM,1);q=0
      while f(q,16):S(T,q,g(L(d,q),L(47,q)));q=c(q)
      X=m.h(s.V,d);Y=m.h(s.V,T)
      if s.y:s.D[6]+=1
      eq=1;q=0
      while f(q,8):
       if t(L(X,q),L(Y,q)):eq=0;break
       q=c(q)
      if O(eq):
       q=0
       while f(q,2):D=_p(m,s.M,q);S(s.ma,q,D);S(s.mb,q,D);S(s.ma,F(q,2),_p(m,d,q));S(s.mb,F(q,2),_p(m,T,q));q=c(q)
       s.u=1
      E=c(E)
     break
   l=c(l)
 def kq(s,B,C,u,D,E):
  m=s.m;L,A,a,q,k,g,c,d=m.d,m.L,m.s3,m.a1,m.l1,m.i1,m.n3,m.k3
  if s.y:s.D[3]+=KE
  l,r,t,v,x=L(s.V,0),L(s.V,1),L(s.V,2),L(s.V,4),L(s.V,5);h=d(B,l);i=c(B,l);j=a(a(m.a3(t,C),m.S0(B)),d(i,c(r,h)));o=m.a3(B,s.e);w=a(a(a(a(a(a(0,m.S0(C)),d(i,c(C,h))),x),m.S1(j)),m.CH(j,o,v)),L(0,2));p=m8(m,w);f=KP;b=0
  while k(b,KF_):
   n=a(a(L(KL,b),u),w);y=m9(m,n);e=L(KB,b);z=L(KB,g(b))
   while k(e,z):s.eI=m.a3(s.eI,k4(m,f,L(KM,e),p,y,s,n,E,b,B,C,w,D));f=q(f,18);e=g(e)
   if m.j3(s.W):return
   b=g(b)
 def claw(s,I,J):
  m=s.m;L,f,r,b,i,y,o,x,G,j=m.d,m.L,m.R,m.a3,m.s3,m.n3,m.o3,m.k3,m.z3,m.j3;s.eE=b(s.eE,1)
  if j(y(I,1)):e,c=J,I
  else:e,c=I,J
  g=lambda v,k,q:f(y(v,1<<k),q);a=o(o(o(o(y(e,0x77FEFFF),g(e,12,16)),g(e,23,7)),g(e,27,4)),g(e,1,28));E=o(o(o(y(c,0xBF7DFFF),g(c,13,15)),g(c,19,10)),g(c,26,5));u=x(x(x(E,s.c),y(i(0,y(r(c,8),1)),0x44082000)),o(o(g(c,2,11),g(c,15,4)),g(c,9,17)))
  if s.y:D=(s.w,s.e,s.v,s.l,s.t,s.z);assert a==_ma(e)and u==_mu(c,(s.c6,s.c7,s.c8,s.c9))and d2_(_fs(a,D))==d2_(_fs(u,D))and(a&1)==0 and(u&1)==1
  p=m.s0(u);t=b(b(p,a),s.C1);h=i(s.C9,t)
  if m.q3(i(m.s0(b(h,D9)),m.s0(h)),T9):return 0
  s.eF=b(s.eF,1)
  if s.y:s.D[0]+=1
  w=b(a,s.e);F=i(b(b(b(b(s.w,m.S0(a)),m.MJ(a,s.v,s.l)),m.S1(w)),m.CH(w,s.t,s.z)),a);z=i(F,i(p,u));n=b(FC,z);A=r(n,22);B=y(m.W(L(FM,r(A,6)),f(y(A,63),2)),15)
  if G(B):return 0
  C=b(t,z)
  if s.y:d=_a1(RM[s.V:s.V+8],a,u);assert C==d and h==(((CB+n)&M)-d)&M and(n&J2)==F2;l=kw(RM[s.V:s.V+8],a,d,0,_y(H,0,0));assert((l[0]+s0(l[1])+h+s1(l[14]))&M)==G16 and l[1]==u and iF(h,D9,T9);s.D[1]+=1
  if j(s.n)and j(s.kd(a,u)):s.ke(a,C,u,h,B)
  return 1 if j(s.u)else 0
 def hit(s,l,U):
  m=s.m;a,r,x,n,L,S,N,F,f,b,G,B,P,Q=m.a,m.r,m.x,m.n,m.d,m.t,m.nz,m.L,m.R,m.n3,m.g3,m.s6,m.a3,m.s3;A,J=s.Z,s.L;s.e5=P(s.e5,1);y=f(U,12);u=P(y,F(y,2));q=f(Q(P(P(F(u,8),F(u,6)),F(u,3)),y),13);z=m.o3(F(Q(y,P(q,F(q,2))),12),b(U,4095));t=m.i3(q);w=L(A,z);E=L(J,l);i=m.a6(E,s.B);C=r(t,F(t,36));T=r(C,F(C,72));d=a(x(w,r(r(T,F(C,144)),F(t,216))),TM);I=a(n(m.A(d,TM)),TH)
  if N(I):
   s.e7=P(s.e7,1);k=L(S4,f(m.C(I),5));v=b(f(Sr(m,w,k),9),J1);K=b(i,N0)
   if G(v,K):O=r(F(B(v,K),19),b(E,J0))
   else:s.eQ=P(s.eQ,1);S(A,z,x(w,Sl(m,F(x(v,i),9),k)));O=r(F(B(i,b(v,N0)),19),b(v,J0))
   S(s.Q,s.q,O);s.q=m.i1(s.q)
  else:
   M=a(n(m.A(a(w,TM),TM)),TH)
   if N(M):s.e8=P(s.e8,1);k=L(S4,f(m.C(M),5));S(A,z,r(w,Sl(m,r(F(i,9),t),k)))
   else:
    s.eP=P(s.eP,1)
    if G(f(i,19),ME):
     s.e9=P(s.e9,1);o=0;g=lambda j:(q:=a(f(w,j),J4),f(q,28));p,h=g(0);e,c=g(36)
     if G(h,c):o,p,h=1,e,c
     e,c=g(72)
     if G(h,c):o,p,h=2,e,c
     e,c=g(108)
     if G(h,c):o,p,h=3,e,c
     e,c=g(144)
     if G(h,c):o,p,h=4,e,c
     e,c=g(180)
     if G(h,c):o,p,h=5,e,c
     e,c=g(216)
     if G(h,c):o,p,h=6,e,c
     if G(f(i,19),h):S(A,z,x(w,Sl(m,x(p,r(F(i,9),t)),o)))
  D=s._i;s._i=m.i3(D);S(J,l,B(D,s.B));s.ZI=r(s.ZI,L6(m,D,l))
 def hg(s,G_,e):
  m=s.m;d,c,a=m.R,m.z3,m.n3;s.e4=m.a3(s.e4,1);s.ZI=0;R=s.P if c(s.r)else s.S;Z=e5(m,R,G_)
  while 1:
   l=a(e,255);e=d(e,9);s.hit(l,a(R6(m,Z,l),J3))
   if m.z0(e):break
  if m.g3(s._i,(1<<19)-8):s.o=0
  b=s.ZI;Z=m.x(Z,m.F(b,251))
  if c(s.r):s.P=hu(m,s.P,G_,b,Z)
  else:s.S=hu(m,s.S,G_,b,Z)
 def cl(s,c,l,b,d):
  m=s.m;s.eC=m.a3(s.eC,1)
  if m.ge(m.d(s.L,l),d):
   if m.l3(s._i,1<<19):a=s._i;s._i=m.i3(a);m.t(s.L,l,m.r(a,b));s.il(c,m.d(B1,l),l,a)
   else:s.o=0
 def cs(s):
  m=s.m;r,x,d=m.r,m.x,m.j3;b=1 if(m.e3(s.i,s.a)and m.q3(s._i,1<<19))else 0
  if d(b):G_=m.n(r(s.A,r(s.E,s.I)))
  else:G_=O1;s.A=s.E=s.I=0
  s.I=s.E;s.E=s.A;s.A=0;s.a=m.a3(s.i,CP)
  if m.l3(s.i,MS):return
  a=x(N0,m.L(s.i,19));c=m.a6(a,MS<<19)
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
  m=s.m;s.eA=m.a3(s.eA,1);a,r,z=m.a,m.r,m.z0;b=m.d(V0,l);d=L6(m,v,l)
  if z(a(b,s.QW)):s.QW=r(s.QW,b);s.QZ=r(s.QZ,d);s.qg=r(s.qg,e)
  else:
   s.eO=m.a3(s.eO,1)
   if z(a(b,s.w_)):s.w_=r(s.w_,b);s.z_=r(s.z_,d);s.q2=r(s.q2,e)
   else:s.il(c,s.qg,Q,s.QZ);s.QW,s.QZ,s.qg=s.w_,s.z_,s.q2;s.w_,s.z_,s.q2=b,d,e
 def sp(s,c):
  if s.m.z3(c):s.S,s.d=step_syn_fixed(s.m,s.P,s.K)
  else:s.P,s.d=step_syn_fixed(s.m,s.S,s.K)
 def dr(s,g,h,f):
  if s.C(g8):return
  m=s.m;a,c,d=m.n3,m.R,m.a1;s.eD=m.a3(s.eD,1);Z=e0(m,s.P if m.z3(g)else s.S,h)
  while 1:
   b=a(f,255);f=c(f,9);e=s.claw(a(R6(m,Z,b),J8),a(R6(m,Z,d(b,128)),J8))
   if m.j3(e):s.u=1
   if m.j3(s.W):return
   if m.z0(f):break
 def pb(s,G_,W,a,b,c,l):m=s.m;return(m.r(G_,b),m.r(W,c),m.r(m.L(a,9),m.o3(l,256)))
 def R(s,fn=0):
  m=s.m;a,r,x,n,L,S,z,N,K,T,Z,A1,U,T1,A,c,B,h,p,E3,V=m.a,m.r,m.x,m.n,m.d,m.t,m.z0,m.nz,m.L,m.R,m.F,m.a1,m.b1,m.l1,m.i1,m.n3,m.k3,m.z3,m.j3,m.e3,m.q3;C,W,X,cp=s.H,s.b,s.fs,s.C;g=s.r;s.e3=m.a3(s.e3,1)
  if h(s.x):
   if V(fn,2):s.bk(0,g)
   b=o=f=i=0;e=128;_z(m,C,WH);j=0
   while T1(j,128):S(W,j,0);S(X,j,L(FS,j));j=A(j)
  else:
   b,o,f,i,e=s._s
   if V(fn,2):
    if E3(g,b):s.bk(2,g)
    else:s.sw(g,b)
   else:s.bk(1,b)
  J=k=0;qn=s.q;s.QW=s.QZ=s.qg=s.w_=s.z_=s.q2=0
  while 1:
   if h(c(o,15))and cp(g8):return
   s.e2=m.a3(s.e2,1);wi=c(o,WH-1);M=L(C,wi)
   if p(M):
    S(C,wi,0)
    while 1:
     q=U(M,1);v=L(W,q);M=T(v,19);u=L(B1,q);s.qi(b,K(u,128),A1(q,128),c(v,J0));f=r(f,u)
     if h(M):break
   while 1:
    if T1(e,1):break
    if z(k):
     if m.g1(J,qn):break
     k=L(s.Q,J);J=A(J)
    iB=c(k,J0);iA=c(T(k,19),J0);d=T(k,38);e=U(e,1);q=L(X,e);u=L(B1,q);s.qi(b,u,q,iA)
    if h(d):s.qi(b,K(u,128),A1(q,128),iB);f=r(f,u)
    else:lw=c(m.a3(o,d),WH-1);S(W,q,r(iB,K(L(C,lw),19)));S(C,lw,A(q))
    i=A(i);k=0
   if N(s.qg):
    s.il(b,s.qg,Q,s.QZ);s.qg=s.QW=s.QZ=0
    if N(s.q2):s.il(b,s.q2,Q,s.z_);s.q2=s.w_=s.z_=0
   if h(i)or(p(e)and z(k)and h(fn)):break
   s.sp(b);b=B(b,1);o=m.i3(o);Rc=s.P if h(b)else s.S;t=a(n(c0_(m,Rc)),f)
   if N(t):
    O=B(b,1);pp=(s.P if h(O)else s.S)[0];op=a(t,x(pp,Z(pp,128)));w=P=D=y=E=F=0
    while N(t):
     l=m.C(t);G=L(B1,l);t=x(t,G);f=x(f,G);i=U(i,1);S(X,e,l);e=A(e)
     if N(a(op,G)):
      wv=L(V8,l);Y=r(G,K(G,128));I=r(wv,Z(wv,128))
      if z(a(I,P)):w,P,D=s.pb(w,P,D,Y,I,l)
      elif z(a(I,E)):y,E,F=s.pb(y,E,F,Y,I,l)
      else:
       s.dr(O,w,D)
       if p(s.W):return
       w,P,D=y,E,F;y,E,F=Y,I,m.o3(l,256)
    if N(w):
     s.dr(O,w,D)
     if p(s.W):return
    if N(y):
     s.dr(O,y,F)
     if p(s.W):return
  if cp(g8):return
  if p(i):
   s.x=1;s._s=(b,o,f,i,e)
   if E3(b,g):s.bk(2,g)
   else:s.sw(b,g)
  else:
   s.x=0
   if V(fn,2):s.bk(1,g)
  s.q=0
 def i1(s):
  m=s.m;a,r,x,L,z,N,w=m.a,m.r,m.x,m.d,m.z0,m.nz,m.z3;y,t=s.C,s.pb;s.e1=m.a3(s.e1,1);s.sp(s.r);s.r=m.k3(s.r,1);s.i=m.i3(s.i);v=s.d
  if m.nq(v,O1):
   h=m.n(v);s.A=r(s.A,h);s.i2=m.L(s.i,19);s.B=m.a6(s.i2,1<<19);b=u=i=d=j=k=e=n=o=f=p=q=0
   while 1:
    l=m.C(h);g=L(B1,l);h=x(h,g);c=L(V3,l)
    if z(a(c,u)):b,u,i=t(b,u,i,g,c,l)
    else:
     s.e6=m.a3(s.e6,1)
     if z(a(c,j)):d,j,k=t(d,j,k,g,c,l)
     else:
      s.eN=m.a3(s.eN,1)
      if z(a(c,n)):e,n,o=t(e,n,o,g,c,l)
      elif z(a(c,p)):f,p,q=t(f,p,q,g,c,l)
      else:s.hg(b,i);b,u,i=d,j,k;d,j,k=e,n,o;e,n,o=f,p,q;p,f,q=c,g,m.o3(l,256)
    if z(h):break
   s.hg(b,i)
   if N(d):s.hg(d,k)
   if N(e):s.hg(e,o)
   if N(f):s.hg(f,q)
   if w(s.r):s.P=ch_(m,s.P,s.d)
   else:s.S=ch_(m,s.S,s.d)
   if m.g1(s.q,QF):
    if y(g8):return
    s.R()
    if m.j3(s.W):return
  if w(m.n3(s.i,CP-1)):
   if y(g8):return
   s.cs()
 def C(s,q):
  m=s.m;w=s.X
  if w is not Q:
   c=s.ev()
   if s.y and s.g is not Q:
    for j in R(27):assert c[j]-s.G[j]<=s.g[j],(j,c[j]-s.G[j],s.g[j])
   A,O,B=m.a3,m.o_,m.o3;f=O(w[0],A(c[0],q[0]))
   for i in R(1,27):f=B(f,O(w[i],A(c[i],q[i])))
   if m.j3(f):s.W=1;return 1
   if s.y:s.G=c;s.g=q
  return 0
 def run_window(s,cv=Q,iters=Q):
  m=s.m;a,b,c,e=m.z3,m.j3,m.l3,m.g3;s._ze();s.u=s.W=0;s.g=Q;s.ws(cv)
  if b(s.k)or b(s.W):return s.D
  s.o=iters if iters else m.R(s.N,8)
  while c(s.i,s.o):
   if a(m.n3(s.i,15))and s.C(g8):break
   s.i1()
   if b(s.u)or b(s.W):break
  if(b(s.q)or b(s.x))and a(s.u)and a(s.W):
   if not s.C(g8):s.R(1)
  if e(s.N,(1<<21)+1)and a(s.u)and a(s.W):
   s.o=m.a3(s.o,m.R(s.o,2))
   while c(s.i,s.o)and a(s.u)and a(s.W):
    if a(m.n3(s.i,15))and s.C(g8):break
    s.i1()
   if(b(s.q)or b(s.x))and a(s.u)and a(s.W):
    if not s.C(g8):s.R(2)
  if a(s.W):s.C(g0)
  if s.y and s.X is not Q:
   d=s.ev()
   for j in R(27):assert d[j]<=s.X[j],(j,d[j],s.X[j])
  return s.D
KS=40000000;K4_MEM=1043072;GB_E=(588295075<<51|1188,209733807855<<51|68227,48159898375<<53|64268,769237905<<52|535,282183827005<<52|187573,832323266385<<52|545195,681510118805<<51|225626,145489585875<<53|197857,501631003655<<51|156227,163827341515<<51|58343,145221494095<<54|389445,210369500035<<52|142992,2053659955<<51|1134,205347450985<<51|68538,136398543415<<52|91502,21024579395<<51|7875,5497059675<<52|5427,24215<<69|1,84442709155<<52|51931,5937841145<<51|1972,633562095<<52|480,1184516805<<51|534,39309295<<51|44,201788116525<<51|69854,352243366405<<51|119964,581785893455<<51|199519,188870180555<<51|65801);K4_BW=835<<63
def k4_drive(oracle,nw=0,win=WIN,wmax=EV_MAX,gbe=GB_E):
 nw=nw or K4_BW;a=Mach();D,T,L,S,b,c=a.A,a.lt,a.d,a.t,a.l1,a.i1;A=Attack(win=win,oracle=oracle,check=0,k4=1,screen=1,wmax=wmax,dm=a);y=A.gb;i=0
 while T(i,nw):
  j=d=0
  while b(j,27):
   if T(gbe[j],D(L(y,j),wmax[j])):d=1;break
   j=c(j)
  if a.j3(d):break
  A.rw(a,wmax);A.run_window();e=A.ev();j=0
  while b(j,27):S(y,j,D(L(y,j),e[j]));j=c(j)
  if a.j3(A.u):break
  i=a.I(i)
 A.dm=a;return A
def stage3_sel(oracle,nw=4096,win=WIN):
 a=Mach();L,S,d,f,T,b,D,F=a.d,a.t,a.l1,a.i1,a.lt,a.a3,a.A,a.L;A=Attack(win=win,oracle=oracle,check=0,k4=1,screen=1,wmax=EV_SEL,dm=a);y,z=A.gb,a.Z(27);i=0
 while T(i,nw):
  A.rw(a,EV_SEL);A.run_window();e=A.ev();j=0
  while d(j,27):
   v=e[j]
   if a.l3(L(y,j),v):S(y,j,v)
   S(z,j,D(L(z,j),v));j=f(j)
  i=a.I(i)
 j=0
 while d(j,27):
  if a.e3(j,17):S(y,j,1857);S(z,j,D(F(_m(a,GATE,835),63),1))
  else:u=L(y,j);u=b(b(b(u,a.R(u,4)),gF[j]),32);S(y,j,u);c=F(u,7)if a.z3(j)else D(F(u,6),F(u,5));S(z,j,D(F(_m(a,D(D(L(z,j),c),32768),835),51),u))
  j=f(j)
 A.gs=z;return A
# KAT HARNESS
_P,_M,_A,_W,J,U,_O,I,N,_u,_v,_e,Z,_l=CV_PUB,Mach,Attack,EV_MAX,len,int,M_PUB,dict,sum,tuple,list,set,zip,all
def _w1(k,f,w=1,b=0):
 def g(s,*a):c=s.c;c[k]+=w;c[16]+=b;return f(s,*a)
 return g
class AM_(Mach):
 __slots__=("c",);_,w=Mach,_w1;y=lambda k,*f:[_w1(k,u)for u in f];q=lambda k,*f:[_w1(k,u,1,1)for u in f]
 def __init__(s,sp=Q):s.z=s.b=0;s.p=sp or _SP;s.c=[0]*19
 def T(s):c=s.c;n=c[18];return(c[0]+n,c[1]+n,c[2]+n,*c[3:18])
 G=lambda s:N(x*y for x,y in Z(s.T(),(74,61,48,154,32,63,125,314,1163,256,1274,511,1021,768,1526,6144,1532,67133)))
 def d(s,a,i,R=RM):s.c[18]+=1;q=a+i&N1;return R[q if q<27499 else 27499]
 def t(s,a,i,q,R=RM):s.c[18]+=1;v=a+i&N1;R[v if v<27499 else 27499]=q
 def A(s,a,b):s.c[10]+=1;return a+b&O1
 def I(s,a):s.c[10]+=1;return a+1&O1
 def a(s,a,b):s.c[9]+=1;return a&b
 def r(s,a,b):s.c[9]+=1;return a|b
 def x(s,a,b):s.c[9]+=1;return a^b
 def eq(s,a,b):c=s.c;c[11]+=1;c[16]+=1;return a==b
 def lt(s,a,b):c=s.c;c[12]+=1;c[16]+=1;return a<b
 def nz(s,a):c=s.c;c[11]+=1;c[16]+=1;return a
 def z0(s,a):c=s.c;c[11]+=1;c[16]+=1;return not a
 an,fa,my,x3,ax,mn=w(9,_.an),w(9,_.fa,5),w(9,_.my,3),w(9,_.x3,2),w(9,_.ax,2),w(9,_.mn,3);B,S,C,o_,h=w(10,_.B),w(13,_.S),w(14,_.C),w(6,_.o_),w(17,_.h);V,W,U=y(15,_.V,_.W,_.U);a1,b1,i1=y(0,_.a1,_.b1,_.i1);nq,ge=w(11,_.nq,1,1),w(12,_.ge,1,1);l1,g1=q(1,_.l1,_.g1);z3,j3,e3,q3=q(5,_.z3,_.j3,_.e3,_.q3);l3,g3=q(6,_.l3,_.g3);a3,s3,i3=y(3,_.a3,_.s3,_.i3);a6,s6=y(7,_.a6,_.s6);u6,v6=y(8,_.u6,_.v6);n3,o3,k3=y(4,_.n3,_.o3,_.k3);_r,CH,MJ=w(4,_._r,2),w(4,_.CH,3),w(4,_.MJ,4)
R_,B_,P_=random.Random,int.from_bytes,struct.pack;Y=lambda r,n=32:r.getrandbits(n);r8=lambda r:[Y(r)for _ in R(8)];H=_M();_X={};_B=(26300,26316,26332,26338,26354,26370,26386,26402);_q=lambda t:U(t["seed"][:16],16);X=lambda r,n:r.randrange(n);bL=lambda x:x.bit_length()-1
class Sw:
 def __init__(w,L):w.k=64*L;w.o=(1<<w.k)//J6;w.m=M*w.o;w.kp=0
 b=lambda w,c:(c&M)*w.o;r=lambda w,r:Y(r,w.k)&w.m;n=lambda w,z:(z&w.m^w.m)+w.o;g=lambda w,x,i:x>>64*i&M
 def _r(w,x,a,b,c,k=0):q=lambda n:x>>n|x<<32-n;return(q(a)^q(b)^(x>>c if k else q(c)))&w.m
 E=lambda w,e:w._r(e,6,11,25);A=lambda w,a:w._r(a,2,13,22);v=lambda w,u:w._r(u,17,19,10,1);u=lambda w,v:w._r(v,7,18,3,1)
 def z(w,x):
  f=(x+w.m>>32&w.o)^w.o;o=[]
  while f:l=f&-f;o+=[bL(l)>>6];f^=l
  return o
S0,S1,s0,s1,CH,MJ,iF,iF1=H.S0,H.S1,H.s0,H.s1,H.CH,H.MJ,H.iF,H.iF11;k2=lambda w:[a+b&M for a,b in Z(w,KD)]
def _w(o,v):RM[o:o+J(v)]=v;return o
kw=lambda c,a,b,d,e:(kw_m(H,_w(27400,c),a,b,d,e,27408,27420,27436),RM[27436:27452])[1];S_=lambda i:sd[so[i]:so[i]+sn[i]];z1=lambda m:[f*4+d for f in R(KF_)for d in R(4)if m>>d&1]
def tj(c,w,n=39):
 w=[*w]
 for i in R(16,n):w+=[w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2])&M]
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in R(n):t=E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r]&M;A+=[t+S0(A[r+3])+MJ(A[r+3],A[r+2],A[r+1])&M];E+=[A[r]+t&M]
 return A,E,w
_fs=lambda x,c:s0(x)-x&M if x&1 else c[0]+S0(x)+MJ(x,c[2],c[3])+S1(x+c[1]&M)+CH(x+c[1]&M,c[4],c[5])-x&M;d2_=lambda v:v&J2|v>>1&3<<22|v>>2&15<<24;_a1=lambda c,a,u:(lambda e:u+S0(a)+MJ(a,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1]&M)(c[3]+a-S0(c[0])-MJ(c[0],c[1],c[2])&M);_h4=lambda a,b,f:(lambda _,__,e,t,v:(lambda q:U(e&R2==EB1&R2 and iF1(WC1-b&M)and not(q^e)&_b and(MJ(TA[0],b,a)-CH(TE[0],e,q))&M==f and iF(v-a&M,D10,T10)))(a+t&M))(*kv(H,b));_ma=lambda z:z&0x77FEFFF|(z&4096)<<16|(z&1<<23)<<7|(z&1<<27)<<4|(z&2)<<28;_mu=lambda z,u:(lambda a,b,c,d,q:z&0xBF7DFFF|(z&8192)<<15|(z&1<<19)<<10|(z&1<<26)<<5|((z>>2^q^a)&1)<<13|((z>>15^q^b)&1)<<19|((z>>9^q^c)&1)<<26|(q^d)<<30)(*u,z>>8&1);PN=_P1;M8,M9=_P1[2],_P1[3];_C,_E=({18+i:v[i*4:i*4+4]for i in R(6)}for v in(_C1,_E1));_F=[0]*18+[10,2,3,0,1,1];_L=[(0,17,b,0,18,b,0)for b in(16,24,26,30)]+[(1,17,b,1,18,b,0)for b in(5,19)]+[(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1)];_KR=0;f4=lambda h:RM[FM+(h>>6)]>>(h&63)*4&15
def ik():
 global _KR,mx,BA,BE,CA,CE,DT,la,ln,sd,sn,so,y_,kp,rd,kh
 if _KR:return
 H.p=_SP;e=id_(H);la,ln,sd,sn,so=(RM[b:b+n]for b,n in Z(e,(396,99,3656,33,33)));H.p=_SP;y_=[_y(H,g,c)for g in R(KN)for c in R(8)];kp=[kv(H,y_[g*8])[0]for g in R(KN)];rd=[0]*1024;f=FC>>22
 for d in R(36):a,b,c=d%3,d//3%3,d//9;rd[f+a-1+8*b-8+256*c&1023]+=1<<(a==1)+(b==1)
 kh=[h for h in R(1024)if f4(h)];mx=_u(a-b&M for a,b in Z(_O,KD));BA,BE,_=tj(_P,mx);CA,CE,_=tj(_P,_O);DT=[(a^b,c^d)for a,b,c,d in Z(BA[4:],CA[4:],BE[4:],CE[4:])];_KR=1
_ft=lambda c,w:(lambda x,y:next((t for t in R(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(tj(c,w),tj(c,k2(w)))
def bv(a,b,w):
 A,E=[0]*16+a[16:20],[0]*16+b[16:20]
 for r in R(15,-1,-1):t=A[r+4]-S0(A[r+3])-MJ(A[r+3],A[r+2],A[r+1])&M;A[r]=E[r+4]-t&M;E[r]=t-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]-w[r]&M
 return A[3::-1]+E[3::-1],A[4:8]
def xd(w):w=[*w];w[1]=W7-s1(w[15])-w[10]-s0(w[2])&M;w[0]=G16-s1(w[14])-w[9]-s0(w[1])&M;c,_=bv(BA,BE,w);a,e,_=tj(c,w,21);b,f,_=tj(c,k2(w),21);q=lambda t:(a[t]^b[t],e[t]^f[t])==DT[t-4];return q(22)*(1+q(23))
def m2(a,D,T,b=0):
 o,s=[],0
 while 1:
  if iF(s,D,T)and(not b or s&0x8801000==0x8800000 and not(s>>1^s>>29)&1):o+=[s]
  s=(s-a)&a
  if not s:return o
def tr(c,l,b):
 s,a=next(j<<7 for j in R(3)if b(0,j<<7)),0
 for i in R(32):
  for x,n,p in c[i][s]:
   if p>>l&1 and b(i+1,n):a|=x<<i;s=n;break
 return a
def d1(u,t):
 _w(26410,la);_w(26810,ln);L=(1<<J(t))-1;V=[(e,d,b,c)for _,b,c,d,e in(kv(H,a)for a in t)];P=[[N((w[q]>>b&1)<<l for l,w in E_(V))for q in R(4)]for b in R(32)];F,E=[[0]*384 for _ in R(33)],[[()]*384 for _ in R(32)]
 for s in S_(32):F[32][s]=L
 for i in R(31,-1,-1):
  h,j,m,o,p,r=F[i+1],F[i],*P[i]
  for s in S_(i):
   f,g=0,[]
   for x in(0,1):
    for k in R(ks(H,i,s,x,m,o,p,r,L,u,_B,26410,26810)):
     n=RM[26300+k];q=RM[26316+k]&h[n]
     if q:f|=q;g+=[(x,n,q)]
   j[s]=f;E[i][s]=g
 return F,E
t2=lambda F,E,l:tr(E,l,lambda r,s:F[r][s]>>l&1)
def _n(F,E,l):
 d=[[0]*384 for _ in R(33)]
 for s in S_(32):d[32][s]=F[32][s]>>l&1
 for i in R(31,-1,-1):
  for s in S_(i):
   if F[i][s]>>l&1:d[i][s]=N(d[i+1][n]for _,n,p in E[i][s]if p>>l&1)
 return d,N(d[0][::128])
def gp(h,g,o=0):
 k=(h,g,o)
 if k not in _X:
  q=y_[g*8:g*8+8]
  if(h,g)not in _X:_X[(h,g)]=d1(h<<22|F2,q)
  F,E=_X[(h,g)]
  if o:a=F[0][0]|F[0][128]|F[0][256];l=bL(a&-a);r=(t2(F,E,l),q[l])if a else Q
  else:
   j,c=Z(*(_n(F,E,l)for l in R(8)));t=N(c)
   def sp(a):
    u,l=[X(a,t)],0
    while u[0]>=c[l]:u[0]-=c[l];l+=1
    d=j[l]
    def fn(r,s):
     v=d[r][s]
     if u[0]<v:return 1
     u[0]-=v;return 0
    return tr(E,l,fn),q[l]
   r=(q,t,sp)if t else(q,0,Q)
  _X[k]=r
 return _X[k]
class T_:0
def _cp(s):n=T_();n.a,n.e,n.w,n.A,n.E,n.W=map(list,(s.a,s.e,s.w,s.A,s.E,s.W));return n
_wd=lambda s,u:s1(s.W[u-2])-s1(s.w[u-2])+s.W[u-7]-s.w[u-7]+KD[u-16]+s0(s.W[u-15])-s0(s.w[u-15])
def r0(s,i,a,e,A,E,d):q=lambda u,v,x,y:(u[i-4]+v[i-4]+S1(y)+CH(y,v[i-2],v[i-3]),-u[i-4]+S0(x)+MJ(x,u[i-2],u[i-3]));x,p=q(s.a,s.e,a,e);y,r=q(s.A,s.E,A,E);return p,x,y-x+d,r
def c2(s,t):i=t+4;d=_wd(s,t);a,b,c,e=r0(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return a&M,b+K[t]&M,c&M,c+e-a&M,d&M,e&M
def s2(s,t,x):a,b,c,_,d,e=c2(s,t);i=t+4;s.e[i],s.w[t],s.a[i],s.E[i]=x,x-b&M,x+a&M,x+c&M;s.W[t],s.A[i]=s.w[t]+d&M,s.E[i]+e&M
def dk(c,D):
 m,v,i,d=c;e=1
 for b in R(32):
  h,f=0,D>>b&1
  for a in(0,1):
   if e>>a&1 and(not i>>b&1 or f^a==(d>>b&1)):
    for g in(0,1):
     if not m>>b&1 or g==(v>>b&1):h|=1<<(g&f|g&a|f&a)
  e=h
  if not e:return 0
 return 1
ck=lambda c,x,y:x&c[0]==c[1]and(x^y)&c[2]==c[3]
def rk(s,t,x,e,a,y,u,b):
 if not(ck(_C[t],a,b)and ck(_E[t],e,u)and ck(_E0,x,y)):return 0
 if t-18:return 1
 g=lambda k,r,q:((e if k else a)if r==18 else(s.e if k else s.a)[r+4])>>q;return _l((g(i,j,k)^g(d,p,f))&1==v for i,j,k,d,p,f,v in _L)
l0=lambda s,t,e,a,u,b:(lambda d:0 if d else(lambda c,_,v,q:dk(_C[t+1],(v+q-c)&M)and dk(_E[t+1],v&M))(*r0(s,t+5,a,e,b,u,d)))(_wd(s,t+1)&M)
def c1(s,t,nb,sw,r_):
 g,rx,d,z,B,C=c2(s,t);y=t<22 and s.W[t-5]-s.w[t-5]+KD[t-14]+s0(s.W[t-13])-s0(s.w[t-13])&M
 if B or y:return[]
 D,F,_,G=_C[t];K,L,_,O=_E[t];nx=t<23;m,h,b,c=sw.m,sw.b,sw.A,sw.E;a,e,A,E=s.a,s.e,s.A,s.E;i=t+4;P,S,T,V,W,Dc,MA,VA,Ac=map(h,(d,g,z,~K,L,O,D,F,G))
 if nx:CD,CN,e1,l,f1,n,o,r,w,x=map(h,(A[i-3]+E[i-3]-a[i-3]-e[i-3]+_wd(s,t+1),a[i-3]-A[i-3],e[i-1],e[i-2],E[i-1],E[i-2],a[i-1],a[i-2],A[i-1],A[i-2]))
 f=[]
 for _ in R(nb):
  u=sw.r(r_)&V|W;v=u+P&m;p=u+S&m;q=p+T&m;j=(u^v^Dc)|(p&MA^VA)|(p^q^Ac)
  if nx:du=CD+c(v)+(n^v&(f1^n))+sw.n(c(u)+(l^u&(e1^l)))&m;j|=du+b(q)+(q&(w|x)|w&x)+sw.n(b(p)+(p&(o|r)|o&r))+CN&m
  f+=[sw.g(u,k)for k in sw.z(j)]
 return[u for u in f if(lambda p,v,q:rk(s,t,u-rx&M,u,p,u-rx&M,v,q)and(not nx or l0(s,t,u,p,v,q)))(u+g&M,u+d&M,u+d+C&M)]
def s3(c=Q):
 s=T_();s.a,s.e,s.A,s.E=[[0]*15+v[15:20]+[0]*23 for v in(BA,BE,CA,CE)];x=[*mx]
 if c:x[12:16]=[*c]
 s.w,s.W=x+[0]*23,[a+b&M for a,b in Z(x,KD)]+[0]*23
 for t in(16,17):s2(s,t,PN[t-16])
 return s
_Z=((512,8),(2048,8),(2048,8),(128,4),(256,6),(4,1))
def m1(g,f=Q,d=100):
 P,a,W=[s3(f)]*d,0.0,{}
 for t in R(18,24):
  L,n=_Z[t-18];c=W.setdefault(L,Sw(L));p=[i<<32|x for i,q in E_(P)for x in c1(q,t,n,c,g)]
  if not p:return Q,Q
  a+=math.log2(J(p)/(d*n*L))-_F[t];b=[]
  for _ in R(d):e=p[X(g,J(p))];q=_cp(P[e>>32]);s2(q,t,e&M);b+=[q]
  P=b
 return P,a
def f1(s,F,G,L):
 m,b,n,o,p,r=F.m,F.b,F.A,F.E,F.u,F.v
 if not F.kp:F.kp=(b(D8),b(D9),[*map(b,K)])
 A,B,C=F.kp;mb=lambda q:[*map(b,q)];j,l=mb(s.w[:24])+[0]*15,mb(s.W[:24])+[0]*15;j[8],j[9],l[8],l[9]=G,L,G+A&m,L+B&m;y=lambda a,e:mb(a[27:23:-1]+e[27:23:-1]);u,v=y(s.a,s.e),y(s.A,s.E)
 for t in R(24,39):
  for w in(j,l):w[t]=r(w[t-2])+w[t-7]+p(w[t-15])+w[t-16]&m
  k=C[t]
  for q,D in((u,j[t]),(v,l[t])):a,i,c,d,e,f,g,h=q;z=h+o(e)+(g^e&(f^g))+k+D;E=n(a)+(a&(i|c)|i&c);q[:]=[z+E&m,a,i,c,d+z&m,e,f,g]
 x=0
 for a,i in Z(u,v):x|=a^i
 return F.z(x)
def vs(s,a,b):
 x=s.w[:];x[8],x[9]=a,b
 for t in R(23,15,-1):x[t-16]=x[t]-s1(x[t-2])-x[t-7]-s0(x[t-15])&M
 w=x[:16];c,A=bv(s.a,s.e,w);return _h(c,w)==_h(c,k2(w)),(A[0]&1)*2+(w[1]&1),c,w,_u(A)
_o=lambda sd:(lambda r:lambda:Y(r,256))(R_(sd))
def pa(B,G,D=1,C=0):
 r=R_(G);f=z1(f4(2))[:C or Q]
 if(2,f[0],1)not in _X:
  d=[y_[g*8+c]for g in f for c in R(8)];F,E=d1(2<<22|F2,d);x=F[0][0]|F[0][128]|F[0][256]
  for j,g in E_(f):a=x>>j*8&255;l=j*8+bL(a&-a);_X[(2,g,1)]=(t2(F,E,l),d[l])
 u=[(2,g)for g in f]+([(h,z1(f4(h))[0])for h in kh]if D else[]);v=[(h,g,gp(h,g,1))for h,g in u];w=RM[26300:27170];A=_A(1<<16,0,1,1,0)
 for h,g,(i,o)in v:p=h<<22|F2;assert _h4(i,o,p);q=lambda c:_cm(H,_w(27100,c));b,e=Y(r)&~1,Y(r);y=b+q(B)[1]&M;s=B[2]+e-S0(b)-MJ(b,B[0],B[1])&M;z=-S0(e)-MJ(e,b,B[0])-B[5]-S1(s)-CH(s,y,B[4])-K[2]&M;m=kp[g]+W7+i-s0(i+z&M)&M;k=[*B];k[6]=B[6]+kw(B,b,e,i,o)[1]-m&M;n=kw(k,b,e,i,o);t=CB+p-e&M;assert(n[1],_ew(H,_w(27136,n)),n[9])==(m,W7,t);A.D[5]=0;_w(A.V,k);A.w,A.e,A.v,A.l,A.t,A.z=q(k)[:6];A.kq(b,e,m,t,f4(h));assert A.D[5]
 RM[26300:27170]=w;return J(f),J(kh)*D
_KN=(30920328,102942520,18482704,34374408,34193704,30868248,102761816,18429536);_G={}
def _pi(w,a):
 u,k=X(a,N(w)),0
 while u>=w[k]:u-=w[k];k+=1
 return k
def d3(o):
 k=_pi([rd[h]*e for h,e in Z(kh,_KN)],o);h=kh[k]
 if h not in _G:
  b=z1(f4(h));a=[]
  for f in R(0,J(b),32):i=b[f:f+32];d=[y_[g*8+c]for g in i for c in R(8)];F,E=d1(h<<22|F2,d);n=F[0][0]|F[0][128]|F[0][256];a+=[N(_n(F,E,l)[1]for l in R(j*8,j*8+8)if n>>l&1)for j in R(J(i))]
  assert N(a)==_KN[k],(h,N(a),_KN[k]);_G[h]=(b,a)
 b,a=_G[h];g=b[_pi(a,o)];d,_,m=gp(h,g);return h,g,d,m
w1=lambda i,o=Q:I(trial=i,message_a_hex=Q,message_b_hex=Q)|({"observations":o}if o else{});tk=lambda c,W:(lambda a,b,s:U((a[0][s],a[1][s],b[0][s],b[1][s])==(BA[s],BE[s],CA[s],CE[s])))(tj(c,W,16),tj(c,k2(W),16),slice(16,20))
def _rt(T):
 ik();A=U(_h(_P,mx)==_h(_P,_O));S=lambda x:N(x.T()[:17]);a=AM_(191);_init_setup(a);e=S(a);f=AM_();s=stage1_sfs_search(f,_o(7),1,2);b=f.p
 for _ in R(2):K=_V(f,b-144,b-132,b-96,b-72,b-48,b-28,b-8)
 j=S(f);v=AM_();E,F,P,G,y=stage2_id351_search(v,*[_w(27000+4*i,x[16:20])for i,x in E_((BA,BE,CA,CE))],_w(27016,mx[12:16]),_o(9),2,9216,512);w=S(v);assert A and{s[0],K}<={0,1}and f.c[17]==4 and j<=65536 and E==EB1&R2 and F and G and(RM[y+12],RM[y+13],RM[y+15])==(E,R2,G)and not(v.c[17]|a.c[17])and(KF_,KN,KC,K_B,K_K)==(26,104,832,130,8)and e<=KS and K4_MEM<=1<<20;z,L=pa(_P,7,1,16);B=k=l=0;C=2<<22|F2;d,u=305419896,0x9abcdef1;m=_a1(_P,d,u)
 for g in z1(f4(2))[:16]:n,p=gp(2,g,1);B+=_h4(n,p,C);W=kw(_P,d,m,n,p);k+=W[9]==CB+C-m&M;l+=tk(_P,W)
 D=[]
 for t in T["trials"]:
  i=t["trial"];r=R_(_q(t));o=Q
  if not i:o=I(sfs_collision=A,stage1_ops=j,stage2_ops=w,stage2_cnt=F,groups=KN,classes=KC,blocks=K_B,unique_pref=KU,kept_fibs=K_K,k4_mem_bytes=K4_MEM,k4_setup=e,sample_valid=B,sample_w9_ok=k,sample_trail=l,planted_16=z,planted_6fib=L)
  elif i<12:h=kh[X(r,J(kh))];g=z1(f4(h))[X(r,2)];n,p=gp(h,g)[2](r);c=r8(r);d,u=Y(r)&~1,Y(r)|1;m=_a1(c,d,u);W=kw(c,d,m,n,p);q=_cm(H,_w(27100,c));O=_fs(d,q)-_fs(u,q)&M;o=I(hi=h,group=g,transplant_ok=tk(c,W),w1_ok=U(W[1]==u),w9_diff_cancel=U(TC-q[6]-d-s0(u)&M==CB+FC+O-m&M))
  D+=[w1(i,o)]
 return D
def d4(A):d=_e();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.c6,A.c7,A.c8,A.c9)))),o(a,b))[1];return d
def _rw2(L):
 ik();B=[]
 for t in L["trials"]:
  i=t["trial"];s=_q(t);o=Q
  if i<=1:
   w=1<<(17+i);A=_A(w,_o(s),1,1,1,_W,AM_(),AM_());S=[];D=d4(A)
   if i:
    f,g,r=A.C,A.ke,[0]*27
    def _cc(q):r[:]=[max(r[j],c+q[j])for j,c in E_(A.ev())];return f(q)
    A.C=_cc;A.ke=lambda*z:(g(*z),S.append((z[0],z[2],_u(r))))[0]
   A.run_window();d,m=A.D,A.m;c=m.T();o=I(distinct_claws=J(D),passed_f9=d[0],kept_f9=d[1],k4_lanes=d[3],k4_w17=d[6],b256=c[9],br=c[16],s256=c[13],v256=c[15],a16=c[0],oh=c[17],gates=m.G())
   if not i:n=RM[A.V:A.V+8];O=_A(w,_o(s),1,0,1,_W,_M());F=d4(O);O.run_window();assert(F,O.D[0],O.D[1])==(D,d[0],d[1]);k=stage3_sel(_o(s),1,1<<14);p,q=k.gb,k.gs;assert _l((RM[p+j],RM[q+j])==((1857,835*GATE<<63|1)if j==17 else((u:=v+(v>>4)+gF[j]+32),(835*(v+u*(96+32*(j<1))+32768)<<51)+u))for j,v in E_(k.ev()));e=k4_drive(_o(s),1,1<<14,RM[p:p+27],RM[q:q+27]);b=RM[e.gb:e.gb+27];assert b[0]*b[1]*b[5];h,_=pa(n,s,0,16);assert h==16;o|=I(off_inv_ok=1,drive_ok=1,planted_16=h)
   else:W=_u(max(S[J(S)//2][2][k]if S else 0,A.wo[k]+(32,5000,1500,200)[3<k<12 or(11<k<17)*2 or(k==18)*3])for k in R(27));C=_A(w,_o(s),0,1,1,W,_M());q=[];g=C.ke;C.ke=lambda*z:(g(*z),q.append((z[0],z[2])))[0];C.run_window();assert _l(v<=W[k]for k,v in E_(C.ev()))and q==[(a,u)for a,u,p in S if _l(p[k]<=W[k]for k in R(27))];o|=I(stamp_claws=J(S),stamp_kept=J(q),stamp_ok=1)
  elif i==2:r=R_(s);o=I(f8_n=256,f8_hits=N(iF(kw(r8(r),Y(r)&~1,Y(r),*q(r))[8],D8,T8)for _ in R(2)for q in(d3(r)[3],)for _ in R(128)))
  elif i==3:
   r=R_(s);_,g,_,q=d3(r);G=kp[g];K=Y(r);x,y,E=_e(),_e(),0
   while J(y)<512:
    l=q(r)[0]
    if l not in y:y.add(l);g=s0(l+K&M)-l-G&M;E+=g in x;x.add(g)
   o=I(eqg_n=512,eqg_uniq=J(x),eqg_co=E)
  B+=[w1(i,o)]
 return B
iv=lambda d,x:(x&J1,(d^x)>>1&x&J1);_CS=((_b,T9,_b,1,64),(_b,T9,3<<30,0,32),(_b,0x7010000,_b,1,32),(3<<30,T9,_b,1,32))
def r_(ci,tg,p9,km,rs,sp,cs,fb,p8,sw,n8,n9,pk,oL):
 g,n,o,y,a=_CS[ci];a=a if km else 32;O,P=iv(3<<30,g);z,S=iv(0xfcff0000,n);A,T=iv(3<<30,o);_C[18]=(O,P,M,g);_E[20]=(z,S,M,n);_E[22]=(A,T,M,o);_E[23]=(_b*y,0,M,0);_F[20],_F[22],_F[23]=z.bit_count(),A.bit_count(),y;_L[:]=[x for x in oL if g==_b or x[:3]!=(0,17,30)];B,C=m1(rs(f"smc{ci}"if ci else"smc"),TW,a)
 if not B:return 0,0,0,0,0,0,[],0,0
 r=rs(tg);p=m=q=s=t=0;u=hashlib.sha256();w=[]
 for b in R(a):
  f=_cp(B[b])
  if km:h,i=sp(r);v=kw([0]*8,0,0,h,i);f.w[10:12]=v[10:12];f.W[10:12]=k2(v)[10:12]
  else:f.w[12:16]=mx[12:16];f.W[12:16]=_O[12:16]
  D=pk(r.choices(p8,k=2048))|sw.r(r)&n8;E=pk(r.choices(p9,k=2048))|sw.r(r)&n9
  for l in f1(f,sw,D,E):
   V,W,c,e,j=vs(f,sw.g(D,l),sw.g(E,l));assert V;p+=1;m+=W==1;u.update(P_("<24I",*(c+e)))
   if km:
    assert j[2:]==(h,i)and kw(c,*j)==e
    if not ci:
     assert _ft(c,e)==39;w+=[c]
     for k in cs:
      if k-i and _h4(h,k,fb):
       q+=1;K=kw(c,j[0],j[1],h,k)
       if iF(K[8],D8,T8):
        s+=1;d=_ft(c,K);assert d>=18
        if d>19:L=k-i&M;assert s0(e[3]+L&M)-s0(e[3])-L&M;t+=1
    else:ta,F,_=tj(c,e,23);tb,G,_=tj(c,k2(e),23);assert(ta[22]^tb[22],F[24]^G[24],F[26]^G[26])==(g,n,o)
 return p,m,q,s,t,B_(u.digest()[:6],"big"),w,m/512/a*2.0**C,C
def _rm(a0):
 ik();e=a0["experiment_id"];w,a,j=m2(M8,D8,T8),m2(M9,D9,T9,1),m2(M9,D9,T9,0);h=Sw(2048);S,T=h.b(~M8),h.b(~M9);G=lambda v:B_(P_("<2048Q",*v),"little");s3=a0["trials"][0]["seed"];o=lambda t:R_(f"{e}|{t}|{s3}");assert J({c[:3]for c in _CS})==4;p=o("grp");x,V,W,sp=d3(p);y,g2,_,l=d3(p);K=x<<22|F2;L=_v(_L);i=(o,sp,W,K,w,h,S,T,G,L);hk,f,mt,m8,t9,m,z,A,l2=r_(0,"k",a,1,*i);s=0
 for u in(1,2,3):q=r_(u,f"k{u}",a,1,*i);s+=q[0];f+=q[1];A+=q[7]
 b=[0]*4
 for n,B in E_(z):
  for g in(0,1):
   r=R_(f"{e}|xc|{s3}|{n}|{g}");uc=r8(r)if g else B
   for _ in R(24):E,F=l(r);W9=r.choice(a)|Y(r)&~M9;C=CB+(y<<22|F2)-W9&M;W8=r.choice(w)|Y(r)&~M8;D=kw(B,0,C,E,F)[8];d=xd(kw(uc,D-(W8&~1|D&1)&M,C,E,F));b[g]+=d>0;b[g+2]+=d>1
 O=I(hi=x,group=V,hits=hk,c123_hits=s,cls01=f,disjoint_ok=1,mates=mt,mates_f8=m8,through19=t9,xc_n=24*J(z),xa18=b[0],xu18=b[1],xa20=b[2],xu20=b[3],digest48=m,**lg(A));q=r_(0,"p",j,0,*i);P=I(xc_hi=y,xc_group=g2,hits=q[0],cls01=q[1],l2=round(q[8],6),digest48=q[5],**lg(q[7]));return[w1(k,(O,P)[k]if k<2 else Q)for t in a0["trials"]for k in(t["trial"],)]
lg=lambda p:I(log2_tail=round(math.log2(p),6))if p>0 else{}
def main():a=json.load(sys.stdin);b=a["experiment_id"];f=_rt if b[4]=="t"else _rw2 if b[3]=="k"else _rm;print(json.dumps(I(schema_version=1,trials=f(a)),sort_keys=1,separators=(",",":")))
if __name__=="__main__":main()