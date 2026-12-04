import sys,json,math,random,struct,hashlib
M=0xFFFFFFFF;ONES=(1<<256)-1;M32_2=M|(M<<128);M20,M23,M28,M31,M41,ML=(1<<20)-1,(1<<23)-1,(1<<28)-1,(1<<31)-1,(1<<41)-1,2047<<20;NM20,M64=ONES^M20,(1<<64)-1
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
CV_PUB=(0xaa79ff87,0x65c5bb49,0xd0a84bfd,0x90ccc398,0xfac64fb6,0x4ff7998a,0xb1af5ec5,0xaa1ed4d5)
M_PUB=(0x8334d670,0x3813877e,0xf19d46d5,0x77556fc4,0x902f98c7,0x0500282c,0xa4235533,0x9100e365,0xe76f5fe2,0x5633326d,0x9d603088,0x06a64487,0xa94ae11e,0xb06304ad,0x43660038,0xd80d950f)
K4_DL=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
T124_E=(0x95dbb2a8,0x2c210e77,0x1e3b4ffd,0xff00d825);T124_A=(0x203c1b5a,0x58bd2ecb,0xf5a01075,0xcc8ef209);T124_W=(0x576d201f,0x306524bd,0xc3662028,0xd80db51f)
FIB_CTR,E11_BASE,K4_CUBE=0x2837f117,0x08226d10,0xf74400ca;FIB_LO22=FIB_CTR&0x3FFFFF;NB=28;EN_MIN=10000000
D8,D9,D10,D11=0x40000000,0xf7801000,0xc0000000,0x0601dcd4;T8,T9,T10,T11=0x087ff000,0x03010000,0x087ff000,0x1fff41a0;G16,W17PUB,R2_MASK=0xbca1c321,0x71e9ba98,0x08b81020
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6);_S_CW9=(8,19,23);_TM=(65535,0xFF00FF,0xF0F0F0F,0x33333333,0x55555555);_TS=(16,8,4,2,1)
def _c39_w(cv,w16):
 w=[*w16]+[0]*23
 for i in range(16,39):u,v=w[i-15],w[i-2];w[i]=(w[i-16]+(((u>>7)|(u<<25))^((u>>18)|(u<<14))^(u>>3))+w[i-7]+(((v>>17)|(v<<15))^((v>>19)|(v<<13))^(v>>10)))&M
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g&M))+K[r]+w[r])&M;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
class Mach:
 def __init__(s):s.ob=s.oc=s.ov=s.oh=s._z=0;s._k=None
 def clr(s):s.ob=s.oc=s.ov=s.oh=0
 def x(s,a,b):s.ob+=1;return a^b
 def a(s,a,b):s.ob+=1;return a&b
 def r(s,a,b):s.ob+=1;return a|b
 def n(s,a):return a^ONES
 def ad(s,a,b):s.oc+=1;return(a+b)&ONES
 def sb(s,a,b):s.oc+=1;return(a-b)&ONES
 def ic(s,a):s.oc+=1;return(a+1)&ONES
 def fsl(s,a,k):return(a<<k)&ONES
 def fsr(s,a,k):return a>>k
 def frl(s,a,k):return((a<<k)|(a>>(256-k)))&ONES
 def vsl(s,a,k):s.ov+=1;return(a<<k)&ONES
 def vsr(s,a,k):s.ov+=1;return a>>k
 def vrl(s,a,k):s.ov+=1;k&=255;return((a<<k)|(a>>(256-k)))&ONES
 def vrr(s,a,k):s.ov+=1;k&=255;return((a>>k)|(a<<(256-k)))&ONES
 def ne(s,a,b):s.oc+=1;return 1 if a!=b else 0
 def jz(s,a):s.oc+=2;return a==0
 def jnz(s,a):s.oc+=2;return a!=0
 def jeq(s,a,b):s.oc+=2;return a==b
 def jne(s,a,b):s.oc+=2;return a!=b
 def jge(s,a,b):s.oc+=2;return a>=b
 def jlt(s,a,b):s.oc+=2;return a<b
 def ld(s,arr,i):s.oc+=1;return arr[i]
 def st(s,arr,i,v):s.oc+=1;arr[i]=v
 def lk(s,i):s.oc+=1;return s._k[i]
 def rnd256(s,orc):s.ov+=1;return orc()
 def h(s,cv,w16):s.oh+=1;return _c39_w(cv,w16)
 def gates(s):return 256*s.ob+1532*s.oc+6375*s.ov+67133*s.oh
 def a3(s,a,b):s.oc+=1;s.ob+=1;return(a+b)&M
 def s3(s,a,b):s.oc+=1;s.ob+=1;return(a-b)&M
 def S0(s,v):s.ob+=3;d=v|(v<<32);return((d>>2)^(d>>13)^(d>>22))&ONES
 def S1(s,v):s.ob+=3;d=v|(v<<32);return((d>>6)^(d>>11)^(d>>25))&ONES
 def s0(s,v):s.ob+=3;d=v|((v<<32)&ONES);return((d>>7)^(d>>18)^(v>>3))&ONES
 def s1(s,v):s.ob+=3;d=v|((v<<32)&ONES);return((d>>17)^(d>>19)^(v>>10))&ONES
 def CH(s,e,f,g):s.ob+=4;return(e&f)^((e^M)&g)
 def MJ(s,a,b,c):s.ob+=4;return(a&b)^(c&(a^b))
 def iF(s,w,D,T):return s.jeq(s.s3(s.s0(s.a3(w,D)),s.s0(w)),T)
 def fa(s,u,v,c):s.ob+=5;t=u^v;return t^c,((t&(v^c))^v)
 def my(s,u,v):s.ob+=3;return v^(s._z&(u^v))
 def mz(s,u,v):s.ob+=3;return v^(s._z&((u^v)^ONES))
 def mc(s,i,e,j):s.ob+=2;s.oc+=2;return s._k[i]&(e^s._k[j])
 def mp(s,i,v):s.ob+=1;s.oc+=1;return s._k[i]&(v^ONES)
 def x3(s,u,v,w):s.ob+=2;return u^v^w
 def ax(s,u,v,w):s.ob+=2;return u&(v^w)
 def mj(s,u,v,c):s.ob+=4;return((u^v)&(v^c))^v
 def mq(s,s_,d,u,v,c):s.ob+=11;z=s._z;p=v^(z&(u^v));q=d^(z&((s_^d)^ONES));t=p^q;return t^c,((t&(q^c))^q)
 def ops(s):return s.a,s.r,s.x,s.ad,s.sb,s.ld,s.st,s.jz,s.jnz,s.jlt,s.jge,s.jeq,s.ic,s.vsl,s.vsr,s.fsl,s.fsr
 def za(s,n):a=[0]*n;_zf(s,a,n);return a
def _zf(m,a,n):
 j=0
 while m.jlt(j,n):m.st(a,j,0);j=m.ic(j)
def _ub(m,d,o,v,s0,n):
 q=0
 while m.jlt(q,n):m.st(d,m.ad(o,q),m.a(m.vsr(v,m.ad(s0,q)),1));q=m.ic(q)
def _pk8(m,s,q):
 w=t=0
 while m.jlt(t,8):w=m.r(w,m.vsl(m.ld(s,m.r(m.fsl(q,3),t)),m.fsl(t,5)));t=m.ic(t)
 return w
def _qw(m,g,k):return m.a(m.vsr(m.ld(K4_QW,m.r(g,m.fsr(k,3))),m.fsl(m.a(k,7),5)),M)
def _mul(m,a,b):
 r=0
 while m.jnz(b):
  if m.jnz(m.a(b,1)):r=m.ad(r,a)
  a=m.fsl(a,1);b=m.fsr(b,1)
 return r
def _flk(m,Z,tk):
 a,r,A,B,L=m.a,m.r,m.ad,m.sb,m.ld;f=a(Z,B(0,Z));l=0;k=tk
 while m.jge(k,4):b=m.ne(a(f,L(RI,k)),0);l=m.vsl(b,k)if m.jeq(k,tk)else r(l,m.vsl(b,k));k=B(k,1)
 x=m.vsr(f,l);y=B(x,m.fsr(x,7));return f,r(l,a(m.vrr(CL16,A(y,m.fsl(y,2))),15))
def _isort(m,arr,n):
 L,S,B,T,I=m.ld,m.st,m.sb,m.jlt,m.ic;i=1
 while T(i,n):
  v=L(arr,i);j=B(i,1)
  while T(j,n)and T(v,L(arr,j)):S(arr,I(j),L(arr,j));j=B(j,1)
  S(arr,I(j),v);i=I(i)
def _ui(m,arr,n,v):
 q=0
 while m.jlt(q,n):
  if m.jeq(m.ld(arr,q),v):return q,n
  q=m.ic(q)
 m.st(arr,n,v);return n,m.ic(n)
def _r256(m,v):v=m.r(v,m.fsl(v,32));v=m.r(v,m.fsl(v,64));return m.r(v,m.fsl(v,128))
def _k4v_m(m,a3):
 L,e,a=m.ld,m.a3,m.s3;c=e(a3,K4_C11);b=a(K4_CA10,m.MJ(L(T124_A,1),L(T124_A,0),a3))
 d=a(a(a(a(e(S1_W3,L(T124_E,2)),L(T124_A,2)),m.S1(L(T124_E,1))),m.CH(L(T124_E,1),L(T124_E,0),c)),L(K,10));return a(b,d),a3,c,b,a(a(d,S1_W3),b)
def _k4st_m(m,i,sd,x,K_,T_,A7,E1,L_,fb,B_,LA,LN):
 a,r,X,A,B,L,S,z,N,T,_,E,I,vl,p,w,y=m.ops();on,op,C,e,f,D,F,h=B_
 s=y(sd,7);v=a(sd,127);G=a(v,1);M=a(y(v,1),1);H=a(y(v,2),1);g=B(s,1);J=A(w(s,7),w(i,2));O=A(w(s,5),A(s,i));P=L(LN,O);Q=A(J,4);R=L(LN,I(O));k=0
 while T(k,P):S(C,L(LA,A(J,k)),a(p(v,A(3,k)),1));k=I(k)
 U=L_ if N(x)else 0;Y=X(T_,L_)if N(X(x,G))else T_;V=r(A7,U)if N(a(p(L(T124_A,0),i),1))else a(A7,U);K=E1 if N(a(p(L(T124_E,0),i),1))else Y
 d=X(X(L_,V),X(K,L_ if N(X(M,a(p(fb,i),1)))else 0));W=X(K_,L_)if N(X(x,H))else K_;k=0
 while T(k,P):
  j=L(LA,A(J,k))
  if E(L(_CB,j),i):c=L(C,j);w1=X(1,c)if T(j,2)else(c if E(j,2)else(X(c,g)if T(j,5)else X(1,X(c,g))));d=a(d,W if N(w1)else X(L_,W))
  k=I(k)
 if E(i,30):d=a(d,a(X(L_,W)if N(s)else W,X(X(L_,Y),E1)))
 if E(i,31)and N(s):d=a(d,W if N(g)else X(L_,W))
 if z(d):return 0
 v0=L_ if N(a(x,G))else(T_ if N(r(x,G))else 0);Z=X(L_,V);v1=r(a(Z,K),a(X(Z,K),L_ if N(M)else 0));v2=L_ if N(a(x,H))else(X(L_,K_)if N(r(x,H))else 0);n=7;k=0
 while T(k,R):
  j=L(LA,A(Q,k))
  if E(L(_CA,j),i):n=j
  k=I(k)
 S(h,0,v0);S(h,1,v1);S(h,2,v2);nv=3
 if T(n,6):S(h,3,W);nv=4
 S(e,0,d);S(f,0,0);o=1;t=0
 while T(t,nv):
  vt=L(h,t);nt=X(L_,vt);b=q=0;bt=vl(1,t)
  while T(q,o):
   p_=L(e,q);l=L(f,q);q1=a(p_,vt);q0=a(p_,nt)
   if N(q1):S(D,b,q1);S(F,b,r(l,bt));b=I(b)
   if N(q0):S(D,b,q0);S(F,b,l);b=I(b)
   q=I(q)
  e,D=D,e;f,F=F,f;o=b;t=I(t)
 q=0
 while T(q,o):
  l=L(f,q)
  if T(n,6):S(C,n,y(l,3))
  u=a(l,7);k=0
  while T(k,R):u=r(u,vl(L(C,L(LA,A(Q,k))),A(3,k)));k=I(k)
  S(on,q,r(w(s,7),u));S(op,q,L(e,q));q=I(q)
 return o
def _mk_pl(m,ua,sh,nl,nb,pl):
 a,r,_,A,_,L,S,_,N,T,_,_,I,vl,vr,fl,_=m.ops();_zf(m,pl,fl(nb,2));l=0
 while T(l,nl):
  bl=vl(1,l);q=0
  while T(q,4):
   u=L(L(ua,q),l);b=0
   while T(b,nb):
    if N(a(vr(u,A(sh,b)),1)):bo=A(fl(b,2),q);S(pl,bo,r(L(pl,bo),bl))
    b=I(b)
   q=I(q)
  l=I(l)
def _mk_B(Z):return Z(16),Z(16),Z(6),Z(16),Z(16),Z(16),Z(16),Z(4)
def _rch(m,h0):
 a,r,A,B,L,S,T,E,I,j,g,k=m.a,m.r,m.ad,m.sb,m.ld,m.st,m.jlt,m.jeq,m.ic,m.vsl,m.fsl,m.fsr;f=m.za(4);e=b=c=d=0
 while T(e,3):
  h=a(A(A(h0,B(e,1)),A(g(B(b,1),1),A(g(B(c,1),2),g(B(d,1),6)))),1023);i=k(h,8);S(f,i,r(L(f,i),j(1,a(h,255))));d=I(d)
  if E(d,3):
   d=0;c=I(c)
   if E(c,3):
    c=0;b=I(b)
    if E(b,3):b=0;e=I(e)
 return f
def _init_dfa(m):
 a,r,_,A,_,L,S,_,N,T,G,_,I,d,e,b,_=m.ops();Z=m.za;LA,LN,s=Z(396),Z(99),0
 while T(s,3):
  i=0
  while T(i,33):
   c=j=0
   while T(j,6):
    if N(a(e(L(_CC,j),s),1))and T(L(_CA,j),i)and G(L(_CB,j),i):S(LA,A(b(s,7),A(b(i,2),c)),j);c=I(c)
    j=I(j)
   S(LN,A(b(s,5),A(s,i)),c);i=I(i)
  s=I(s)
 SD,SN,SO,o,i=Z(3656),Z(33),Z(33),0,0
 while T(i,33):
  S(SO,i,o);c=s=0
  while T(s,3):
   u=d(8,L(LN,A(b(s,5),A(s,i))));v=0
   while T(v,u):S(SD,A(o,c),r(b(s,7),v));c=I(c);v=I(v)
   s=I(s)
  S(SN,i,c);o=A(o,c);i=I(i)
 return LA,LN,SD,SN,SO
def _init_setup():
 m=Mach();a,r,X,A,B,L,S,z,N,T,G,E,I,vl,vr,fl,fr=m.ops();a_,s_,Z=m.a3,m.s3,m.za;M22,M1,M2=0x3FFFFF,0x1FC00000,0xE0000000
 global C9_BASE,T124_C9,K4_C11,K4_CA10,K4_W11C,S1_W2,S1_W3,W9C,RI,CL16,FS,TM,TH,VM,L3,K4_NG,K4_NC,_K4_BUILD_OPS,_K4_BUILD_OH,MD1,TD2,K4_GI,K4_QW,K4_LW,K4_BO,K4_PL,K4_LM,K4_BLKS,K4_UPREF,K4_EPREF,FMW,K4_KEPT
 def z4(n):return Z(n),Z(n),Z(n),Z(n)
 def s1a():
  global MD1,TD2,K4_GI,K4_QW,K4_LW
  f,p,g,q,u=Z(4),Z(2048),Z(4),0,0
  while 1:
   v=s_(r(E11_BASE,u),K4_C11)
   if m.iF(s_(K4_W11C,v),D11,T11):G,N,_,_,_=_k4v_m(m,v);b,q=_ui(m,f,q,a(G,M22));c=L(g,b);S(p,A(fl(b,9),c),r(fl(G,32),N));S(g,b,I(c))
   u=a(B(u,K4_CUBE),K4_CUBE)
   if z(u):break
  l,FL2,s,k=Z(4),Z(4),Z(4),0
  while T(k,4):S(l,k,r(fl(L(f,k),2),k));k=I(k)
  _isort(m,l,4);k=0
  while T(k,4):v=L(l,k);S(FL2,k,fr(v,2));S(s,k,a(v,3));k=I(k)
  n,t,o,b=Z(2048),Z(2048),Z(512),0
  while T(b,4):
   J,j=fl(L(s,b),9),0
   while T(j,512):S(o,j,L(p,A(J,j)));j=I(j)
   _isort(m,o,512);K,j=fl(b,9),0
   while T(j,512):v=L(o,j);F=A(K,j);S(n,F,fr(v,32));S(t,F,a(v,M));j=I(j)
   b=I(b)
  h,w,i=Z(64),0,0
  while T(i,2048):_,w=_ui(m,h,w,L(n,i));i=A(i,32)
  _isort(m,h,64);K4_QW,MD1,TD2,K4_GI,x,y,d=Z(256),Z(4),Z(4),Z(64),0,0,0
  while T(d,64):e=L(h,d);_,x=_ui(m,MD1,x,a(e,M1));_,y=_ui(m,TD2,y,a(e,M2));d=I(d)
  _isort(m,MD1,4);_isort(m,TD2,4);d=0
  while T(d,64):
   e=L(h,d);b=C=D=k=0
   while T(k,4):
    if E(L(FL2,k),a(e,M22)):b=k
    if E(L(MD1,k),a(e,M1)):C=k
    if E(L(TD2,k),a(e,M2)):D=k
    k=I(k)
   S(K4_GI,A(fl(b,4),r(fl(C,2),D)),d);c=i=0
   while T(i,2048):
    if E(L(n,i),e):H=r(fl(d,2),fr(c,3));S(K4_QW,H,r(L(K4_QW,H),vl(L(t,i),fl(a(c,7),5))));c=I(c)
    i=I(i)
   d=I(d)
  K4_LW=Z(4);S(K4_LW,0,a_(L(FL2,0),W17PUB));S(K4_LW,1,a_(L(FL2,2),W17PUB));S(K4_LW,2,a_(L(FL2,1),W17PUB));S(K4_LW,3,a_(L(FL2,3),W17PUB))
 def fpl(vx,nv,W,bn):
  _zf(m,W,32);j=0
  while T(j,nv):e=a(j,31);S(W,e,r(L(W,e),vl(L(vx,j),fl(fr(j,5),5))));j=I(j)
  b=0
  while T(b,5):
   c,i,q=L(_TS,b),_r256(m,L(_TM,b)),0
   while T(q,16):f=B(c,1);d=r(fl(a(q,m.n(f)),1),a(q,f));g=A(d,c);u,v=L(W,d),L(W,g);t=a(X(vr(u,c),v),i);S(W,g,X(v,t));S(W,d,X(u,vl(t,c)));q=I(q)
   b=I(b)
  h,j=A(fl(bn,4),fl(bn,1)),0
  while T(j,18):S(K4_PL,A(h,j),L(W,j));j=I(j)
  S(K4_LM,bn,ONES if E(nv,256)else B(vl(1,nv),1));return I(bn)
 def s1b(D):
  LA,LN,SD,SN,SO=D
  global K4_BO,K4_PL,K4_LM,K4_BLKS,K4_UPREF,K4_EPREF
  K4_BO,K4_PL,K4_LM,y=Z(7),Z(612),Z(34),Z(2048);ua=z4(256);av,at,aa,ae=ua;C,Fc,F,eh,ex,ep=Z(88),Z(384),Z(384),Z(6912),Z(1536),Z(1536)
  B_=_mk_B(Z);on,op=B_[0],B_[1];sb,sf,sn,ss,sm,U,l0,G,vx,W=Z(24),Z(24),Z(24),Z(160),Z(160),Z(768),Z(16),Z(2),Z(256),Z(32);o=up=j=sg=R=0
  while T(R,2):
   _zf(m,y,2048);H=0
   while T(H,2):
    fi,fo,V=A(R,fl(H,1)),fl(H,10),0
    while T(V,2):
     e,K=0,fl(V,3);de=A(K,8)
     while T(K,de):
      gb,c=fl(L(K4_GI,A(fl(fi,4),K)),2),0
      while T(c,32):_,v3,v1,v6,v0=_k4v_m(m,_qw(m,gb,c));S(av,e,v0);S(at,e,v6);S(aa,e,v3);S(ae,e,v1);e=I(e);c=I(c)
      K=I(K)
     _mk_pl(m,ua,0,256,22,C);_zf(m,F,384);_zf(m,eh,6912);l,o2,s2,q=1,L(SO,22),L(SN,22),0
     while T(q,s2):S(F,L(SD,A(o2,q)),ONES);q=I(q)
     i=21
     while T(i,22):
      _zf(m,Fc,384);Y=fl(i,2);K_,T_,A7,E1=L(C,Y),L(C,I(Y)),L(C,A(Y,2)),L(C,A(Y,3));oi,ni,rc,q=L(SO,i),L(SN,i),T(i,18),0
      while T(q,ni):
       g=L(SD,A(oi,q));w=h0=h1=M=0
       while T(M,2):
        nc,t=_k4st_m(m,i,g,M,K_,T_,A7,E1,ONES,FIB_CTR,B_,LA,LN),0
        while T(t,nc):
         f=L(on,t);x=a(L(op,t),L(F,f))
         if N(x):
          w=r(w,x)
          if rc:
           S(ep,l,x)
           if z(M):S(ex,l,r(f,fl(h0,16)));h0=l
           else:S(ex,l,r(f,fl(h1,16)));h1=l
           l=I(l)
         t=I(t)
        M=I(M)
       if N(w):
        S(Fc,g,w)
        if rc:S(eh,A(A(fl(i,8),fl(i,7)),g),r(h0,fl(h1,16)))
       q=I(q)
      q=0
      while T(q,384):S(F,q,L(Fc,q));q=I(q)
      i=B(i,1)
     v=s=0
     while T(s,3):
      g=fl(s,7);v0=L(F,g)
      if N(v0):S(ss,v,g);S(sm,v,v0);v=I(v)
      s=I(s)
     d=0
     if N(v):S(sb,0,0);S(sf,0,0);S(sn,0,v);d=1
     while N(d):
      d=B(d,1);n,pf,cn=L(sb,d),L(sf,d),L(sn,d)
      if E(n,18):e=A(fo,fr(pf,8));S(y,e,r(L(y,e),vl(1,a(pf,255))));continue
      so,eo=fl(d,3),A(fl(n,8),fl(n,7));S(G,0,0);S(G,1,0);q=0
      while T(q,cn):
       g,mk=L(ss,A(so,q)),L(sm,A(so,q));e_=L(eh,A(eo,g));b=0
       while T(b,2):
        pe=a(e_,65535)if z(b)else fr(e_,16);no,O,h=A(fl(b,8),fl(b,7)),fl(b,3),L(G,b)
        while N(pe):
         x,Q=a(mk,L(ep,pe)),L(ex,pe)
         if N(x):
          f=a(Q,65535);P=A(no,f);pv=L(U,P)
          if z(pv):S(l0,A(O,h),f);h=I(h)
          S(U,P,r(pv,x))
         pe=fr(Q,16)
        S(G,b,h);b=I(b)
       q=I(q)
      b=1
      while T(b,2):
       h=L(G,b)
       if N(h):
        do,no,O,q=fl(d,3),A(fl(b,8),fl(b,7)),fl(b,3),0
        while T(q,h):f=L(l0,A(O,q));P=A(no,f);S(ss,A(do,q),f);S(sm,A(do,q),L(U,P));S(U,P,0);q=I(q)
        S(sb,d,I(n));S(sf,d,r(pf,vl(1,n))if N(b)else pf);S(sn,d,h);d=I(d)
       b=B(b,1)
     V=I(V)
    H=I(H)
   p=0
   while T(p,3):
    J=k=u=0
    while T(u,1024):
     wa,wb=L(y,u),L(y,A(1024,u));w=a(wa,wb)if z(p)else(a(wa,m.n(wb))if E(p,1)else a(wb,m.n(wa)))
     while N(w):
      O,n=_flk(m,w,7);S(vx,k,r(fl(u,8),n));k=I(k);J=I(J);w=X(w,O)
      if E(k,256):o=fpl(vx,256,W,o);k=0
     u=I(u)
    if N(k):o=fpl(vx,k,W,o)
    up=A(up,J);j=A(j,fl(J,1)if z(p)else J);sg=I(sg);S(K4_BO,sg,o);p=I(p)
   R=I(R)
  K4_BLKS,K4_UPREF,K4_EPREF=o,up,j
 def s2a(D):
  LA,LN,SD,SN,SO=D;gd,E=Z(64),0
  while T(E,4):
   e=0
   while T(e,16):S(gd,L(K4_GI,A(fl(E,4),e)),e);e=I(e)
   E=I(E)
  lk,hk,k,n,hb,lh=Z(32),Z(64),z4(32),z4(64),Z(64),Z(2048);y=C=f=0
  while T(f,64):
   gb,e,c=fl(f,2),L(gd,f),0
   while T(c,32):
    _,J,K,O,P=_k4v_m(m,_qw(m,gb,c))
    d,y=_ui(m,lk,y,r(r(a(P,M22),fl(a(O,M22),22)),r(fl(a(J,M22),44),fl(a(K,M22),66))))
    h,C=_ui(m,hk,C,r(r(fr(P,22),fl(fr(O,22),10)),r(fl(fr(J,22),20),fl(fr(K,22),30))))
    S(k[0],d,P);S(k[1],d,O);S(k[2],d,J);S(k[3],d,K);S(n[0],h,P);S(n[1],h,O);S(n[2],h,J);S(n[3],h,K);S(hb,h,e);S(lh,A(fl(f,5),c),r(d,fl(h,6)));c=I(c)
   f=I(f)
  o,ph=Z(88),Z(40);_mk_pl(m,k,0,y,22,o);_mk_pl(m,n,22,C,10,ph);Ll=B(vl(1,y),1);B_=_mk_B(Z);on,op=B_[0],B_[1]
  F,G,p,H,W32,s=Z(1536),Z(1536),Z(384),Z(384),_r256(m,1),0
  while T(s,3):
   b=fl(s,7);S(p,b,1);g,w=fl(b,2),0
   while T(w,4):S(F,A(g,w),W32);w=I(w)
   s=I(s)
  i=0
  while T(i,22):
   _zf(m,H,384);g=fl(i,2);K_,T_,A7,E1=L(o,g),L(o,I(g)),L(o,A(g,2)),L(o,A(g,3));oi,ni,q=L(SO,i),L(SN,i),0
   while T(q,ni):
    b=L(SD,A(oi,q))
    if z(L(p,b)):q=I(q);continue
    W,Q=fl(b,2),0
    while T(Q,2):
     nc,t=_k4st_m(m,i,b,Q,K_,T_,A7,E1,Ll,FIB_CTR,B_,LA,LN),0
     while T(t,nc):
      Y,U=L(on,t),L(op,t);no=fl(Y,2)
      if z(L(H,Y)):
       S(H,Y,1);w=0
       while T(w,4):S(G,A(no,w),0);w=I(w)
      while N(U):lo,l=_flk(m,U,4);wi,R=fr(l,3),fl(a(l,7),5);v=a(vr(L(F,A(W,wi)),R),M);x=A(no,wi);S(G,x,A(L(G,x),vl(v,R)));U=X(U,lo)
      t=I(t)
     Q=I(Q)
    q=I(q)
   q=0
   while T(q,384):
    ac=L(H,q);S(p,q,ac)
    if N(ac):
     qo,w=fl(q,2),0
     while T(w,4):S(F,A(qo,w),L(G,A(qo,w)));w=I(w)
    q=I(q)
   i=I(i)
  V,o2,s2,q=Z(640),L(SO,22),L(SN,22),0
  while T(q,s2):
   b=L(SD,A(o2,q))
   if N(L(p,b)):
    W,fo,j=fl(b,2),fl(q,3),0
    while T(j,2048):u=L(lh,j);d,h=a(u,63),fr(u,6);v=a(vr(L(F,A(W,fr(d,3))),fl(a(d,7),5)),M);x,R=A(fo,fr(h,3)),fl(a(h,7),5);S(V,x,A(L(V,x),vl(v,R)));j=I(j)
   q=I(q)
  return V,p,ph,hb,C
 def s2b(D,fh,fa,ph,hb,nh):
  LA,LN,SD,SN,SO=D
  global FMW,K4_KEPT
  Lh=B(vl(1,nh),1);B_=_mk_B(Z);on,op=B_[0],B_[1];P,Q,d,R,f,k=Z(1600),Z(2200),Z(8800),Z(384),1,0
  while T(k,10):
   i=A(22,k);o1,s1,q=L(SO,I(i)),L(SN,I(i)),0
   while T(q,s1):S(R,L(SD,A(o1,q)),q);q=I(q)
   o=fl(k,2);K_,T_,A7,E1=L(ph,o),L(ph,I(o)),L(ph,A(o,2)),L(ph,A(o,3));oi,H,c=L(SO,i),L(SN,i),0
   while T(c,2):
    fb,J,q=vl(c,i),A(fl(A(fl(k,1),c),6),fl(A(fl(k,1),c),4)),0
    while T(q,H):
     sd=L(SD,A(oi,q));K=v=0
     while T(v,2):
      nc,t=_k4st_m(m,i,sd,v,K_,T_,A7,E1,Lh,fb,B_,LA,LN),0
      while T(t,nc):
       O=fl(f,2);S(Q,f,r(L(R,L(on,t)),fl(K,8)));y=L(op,t)
       while N(y):lo,l=_flk(m,y,5);h=A(O,fr(l,4));S(d,h,r(L(d,h),vl(0xFFFF,fl(a(l,15),4))));y=X(y,lo)
       K=f;f=I(f);t=I(t)
      v=I(v)
     S(P,A(J,q),K);q=I(q)
    c=I(c)
   k=I(k)
  rc,W1,FMW,p,s,g,u=_rch(m,fr(FIB_CTR,22)),_r256(m,0x00010001),Z(64),Z(320),Z(320),Z(80),Z(80);o2,s2,s3=L(SO,22),L(SN,22),L(SN,32);C=b=0
  while T(b,1024):
   if z(a(vr(L(rc,fr(b,8)),a(b,255)),1)):b=I(b);continue
   _zf(m,g,80);q=0
   while T(q,s3):
    S(g,q,1);e,w=fl(q,2),0
    while T(w,4):S(p,A(e,w),W1);w=I(w)
    q=I(q)
   k=9
   while T(k,10):
    _zf(m,u,80);H,c=L(SN,A(22,k)),a(vr(b,k),1);J,q=A(fl(A(fl(k,1),c),6),fl(A(fl(k,1),c),4)),0
    while T(q,H):
     x,e=L(P,A(J,q)),fl(q,2)
     while N(x):
      V=L(Q,x);j=a(V,255)
      if N(L(g,j)):
       if z(L(u,q)):
        S(u,q,1);w=0
        while T(w,4):S(s,A(e,w),0);w=I(w)
       no,O,w=fl(j,2),fl(x,2),0
       while T(w,4):n=A(e,w);S(s,n,A(L(s,n),a(L(p,A(no,w)),L(d,A(O,w)))));w=I(w)
      x=fr(V,8)
     q=I(q)
    q=0
    while T(q,80):
     U=L(u,q);S(g,q,U)
     if N(U):
      e,w=fl(q,2),0
      while T(w,4):n=A(e,w);S(p,n,L(s,n));w=I(w)
     q=I(q)
    k=B(k,1)
   E=F=q=0
   while T(q,s2):
    if N(L(fa,L(SD,A(o2,q))))and N(L(g,q)):
     fo,bq,l=fl(q,3),fl(q,2),0
     while T(l,nh):
      W,Y=a(vr(L(fh,A(fo,fr(l,3))),fl(a(l,7),5)),M),a(vr(L(p,A(bq,fr(l,4))),fl(a(l,15),4)),0xFFFF)
      if N(W)and N(Y):E=A(E,_mul(m,W,Y));F=r(F,vl(1,L(hb,l)))
      l=I(l)
    q=I(q)
   if G(E,EN_MIN):h=fr(b,4);S(FMW,h,r(L(FMW,h),vl(F,fl(a(b,15),4))));C=I(C)
   b=I(b)
  K4_KEPT=C
 RI,j=Z(NB),0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(vr(l,j),1)):w=r(w,vl(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 CL16=k=0
 while T(k,16):t=vl(1,k);s=B(t,fr(t,7));CL16=r(CL16,vl(k,a(A(s,fl(s,2)),255)));k=I(k)
 FS=Z(128);i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=VM=k=h=0
 while T(k,6):TM=r(TM,vl(1023,A(h,31)));TH=r(TH,vl(1,A(h,41)));VM=r(VM,vl(1,A(h,40)));h=A(h,42);k=I(k)
 L3=r(r(fl(1,41),fl(1,83)),fl(1,125));a0,a1,a2,a3=L(T124_A,0),L(T124_A,1),L(T124_A,2),L(T124_A,3);e0,e1,e2,e3=L(T124_E,0),L(T124_E,1),L(T124_E,2),L(T124_E,3)
 t0=s_(a1,m.S0(a0));t1=s_(s_(s_(e1,a1),m.S1(e0)),L(K,9));C9_BASE=s_(t1,t0);T124_C9=a_(C9_BASE,FIB_CTR);K4_C11=s_(s_(a3,m.S0(a2)),m.MJ(a2,a1,a0));K4_CA10=s_(a2,m.S0(a1))
 K4_W11C=s_(s_(s_(s_(s_(e3,a3),K4_C11),m.S1(e2)),m.CH(e2,e1,e0)),L(K,11));S1_W2=m.s1(L(T124_W,2));S1_W3=m.s1(L(T124_W,3))
 W9C=Z(9);S(W9C,0,a0);S(W9C,1,t0);S(W9C,2,K4_CA10);S(W9C,3,K4_C11);S(W9C,4,a(a1,a0));S(W9C,5,X(a1,a0));S(W9C,6,t1);S(W9C,7,e0);S(W9C,8,X(e0,M))
 D=_init_dfa(m);s1a();s1b(D);fh,fa,ph,hb,nh=s2a(D);s2b(D,fh,fa,ph,hb,nh)
 K4_NG,K4_NC=64,2048;_K4_BUILD_OPS=A(A(m.ob,m.oc),m.ov);_K4_BUILD_OH=m.oh
_init_setup()
def stage1_sfs_step(m,cv,w1,w2,mw):
 L,S,I=m.ld,m.st,m.ic;i=0
 while m.jlt(i,16):v=m.x(L(w1,i),L(mw,i));S(w1,i,v);S(w2,i,m.a3(v,L(K4_DL,i)));i=I(i)
 b,c,a,i=m.h(cv,w1),m.h(cv,w2),1,0
 while m.jlt(i,8):
  if m.jne(L(b,i),L(c,i)):a=0
  i=I(i)
 return a
def stage1_sfs_search(m,cv,w0,mw,n_lim):
 L,S,I,T=m.ld,m.st,m.ic,m.jlt;b,d,c,a=m.za(16),m.za(16),m.za(16),0
 while T(a,n_lim):
  i=0
  while T(i,16):S(b,i,L(w0,i));S(c,i,m.a(L(mw,i),m.sb(0,m.a(m.vsr(a,i),1))));i=I(i)
  if m.jnz(stage1_sfs_step(m,cv,b,d,c)):return 1
  a=I(a)
 return 0
def stage2_t124_step(m,e11b,sub,w11c,c11):return 1 if m.iF(m.s3(w11c,m.s3(m.r(e11b,sub),c11)),D11,T11)else 0
def stage2_t124_search(m,ta,te,tw,n_t,n_lo,n_hi):
 a,A,B,L,T,E,I,s,f=m.a,m.ad,m.sb,m.ld,m.jlt,m.jeq,m.ic,m.a3,m.s3;b=l=0
 while T(l,n_t):
  n,y,p,q=L(ta,0),L(ta,1),L(ta,2),L(ta,3);o,z,r,C=L(te,0),L(te,1),L(te,2),L(te,3)
  h=f(f(q,m.S0(p)),m.MJ(p,y,n));i=f(f(f(f(f(C,q),h),m.S1(r)),m.CH(r,z,o)),L(K,11));c=u=0
  while 1:
   c=A(c,stage2_t124_step(m,E11_BASE,u,i,h));u=a(B(u,K4_CUBE),K4_CUBE)
   if m.jz(u):break
  if T(b,c):b=c
  l=I(l)
 _,t,v,w,_=_k4v_m(m,_qw(m,0,0));n,o=L(ta,0),L(te,0);d=g=0
 while T(g,n_lo):
  if E(a(f(m.MJ(n,t,g),m.CH(o,v,s(g,w))),0x3FFFFF),FIB_LO22):d=I(d)
  g=I(g)
 e=k=0
 while T(k,n_hi):
  x=_rch(m,k);j=0
  while T(j,1024):
   if m.jnz(a(m.vsr(L(x,m.fsr(j,8)),a(j,255)),1))and m.jnz(a(m.vsr(L(FMW,m.fsr(j,4)),m.fsl(a(j,15),4)),65535)):e=I(e)
   j=I(j)
  k=I(k)
 return b

def step_syn_fixed(m,z,o,k):
 x,a,r,n,L,S,K,F,Y,Z,C,P,X,G,Q,W=m.x,m.a,m.r,m.n,m.ld,m.st,m.lk,m.fa,m.my,m.mz,m.mc,m.mp,m.x3,m.mj,m.mq,m.ax;m._k=k
 z0=L(z,0);b3=L(z,1);bs=L(z,2);cg=L(z,3);ch=L(z,4);c9=L(z,5);ca=L(z,6);cb=L(z,7);bk=L(z,8);bw=L(z,9);c0=L(z,10);c1=L(z,11);bp=L(z,12);bq=L(z,13);cd=L(z,14);br=L(z,15);c2=L(z,16);c3=L(z,17);c4=L(z,18);c5=L(z,19);c6=L(z,20);c7=L(z,21);ce=L(z,22);bt=L(z,23);c8=L(z,24);cf=L(z,25);bu=L(z,26);bv=L(z,27);m._z=z0
 er=K(0);es=K(1);f3=K(2);fe=K(3);fg=K(4);fh=K(5);fi=K(6);fj=K(7);fk=K(8);fl=K(9);et=K(10);eu=K(11);ev=K(12);ew=K(13);ex=K(14);ey=K(15);ez=K(16);f0=K(17);f1=K(18);f2=K(19);f4=K(20);f5=K(21);f6=K(22);f7=K(23);f8=K(24);f9=K(25);fa=K(26);fb=K(27);fc=K(28);fd=K(29);ff=K(30);dg=K(32);ek=K(33);dq=K(34);dz=K(35);e1=K(36);e2=K(37);e3=K(38);e4=K(39);e5=K(40);e6=K(41);dh=K(42);di=K(43);el=K(44);dj=K(45);dk=K(46);dl=K(47);dm=K(48);dn=K(49);do=K(50)
 dp=K(51);dr=K(52);ds=K(53);dt=K(54);em=K(55);du=K(56);dv=K(57);dw=K(58);en=K(59);dx=K(60);dy=K(61);e0=K(62);eo=K(75);ep=K(86);eq=K(90)
 cm=x(bk,K(160));cn=x(x(bs,bk),K(157));co=x(x(br,bk),K(158));cp=x(x(bw,bk),K(159));bl=x(b3,ek);b=a(b3,ek);h,c=F(bs,dq,b);i,b=F(cg,dz,c);j,c=F(ch,e1,b);bm,b=F(c9,e2,c);l,c=F(ca,e3,b);p,b=F(cb,e4,c);q,c=F(bk,e5,b);s,b=F(bw,e6,c);cq,c=F(c0,dh,b);t,b=F(c1,di,c);c=x(el,b);b=a(el,b);u,d=F(bq,dj,b);v,b=F(cd,dk,d);w,d=F(br,dl,b);y,b=F(c2,dm,d);A,d=F(c3,dn,b);B,b=F(c4,do,d);D,d=F(c5,dp,b);E,b=F(c6,dr,d);H,d=F(c7,ds,b);am,b=F(ce,dt,d);d=x(em,b);b=a(em,b);cr,e=F(c8,du,b);an,b=F(cf,dv,e);I,e=F(bu,dw,b);b=x(en,e);e=a(en,e);ap,ao=F(bp,dx,e);aq,e=F(b3,dy,ao);ao=x(bt,e0);bx=x(ao,e);ao=x(x(bv,K(63)),x(W(ao,e0,e),e0));e=X(bs,bq,ce);d4=x(cg,cd);d5=x(ch,br);d6=x(c9,c2);d7=x(ca,c3);f=x(cb,c4);d8=x(bk,c5);d9=x(bw,c6);da=x(c0,c7);db=x(c1,ce);dc=x(cd,cf);dd=x(ce,b3);de=x(c8,cg);df=x(cf,ch);ci=x(f,cg);g=X(l,t,an);ak=X(p,c,I);al=X(q,u,b);ar=X(s,v,ap);at=X(cq,w,aq);au=X(t,y,bx);av=X(c,A,ao);aw=X(u,B,dg);ax=X(v,D,bl);ay=X(w,E,h);J=X(y,H,i);az=X(A,am,j);b0=X(B,d,bm);b1=X(D,cr,l);b2=X(E,an,p);b4=X(H,I,q);b5=X(am,b,s);b6=X(d,ap,cq);b7=X(cr,aq,t);b8=X(an,bx,c);b9=X(I,ao,u);ba=X(b,dg,v);bb=X(ap,bl,w);bc=X(aq,h,y);bd=X(bx,i,A);be=X(ao,j,B);bf=X(dg,bm,D);bg=X(bl,l,E);bh=X(h,p,H);by=X(i,q,am);d3=X(j,s,d);bl=C(95,bl,126);h=C(96,h,127);i=C(97,i,128);j=C(98,j,129);bi=C(99,bm,130);l=C(100,l,131);p=C(101,p,132);q=C(102,q,133);s=C(103,s,134);bj=C(104,cq,135);t=C(105,t,136);c=C(106,c,137);u=C(107,u,138);v=C(108,v,139);w=C(109,w,140);y=C(110,y,141);A=C(111,A,142);B=C(112,B,143);D=C(113,D,144);E=C(114,E,145);H=C(115,H,146);am=C(116,am,147);d=C(117,d,148);bz=C(118,cr,149);an=C(119,an,150);I=C(120,I,151);b=C(121,b,152)
 ap=C(122,ap,153);aq=C(123,aq,154);bx=C(124,bx,155);bo=P(64,b3);cc=P(65,bs);cj=P(66,cg);ck=P(67,ch);cs=P(68,c9);ct=P(69,ca);cu=P(70,cb);cv=P(71,bk);cw=P(72,bw);cx=P(73,c0);cy=P(74,c1);cz=P(76,bq);d0=P(77,cd);d1=P(78,br);d2=P(79,c2);e7=P(80,c3);e8=P(81,c4);e9=P(82,c5);ea=P(83,c6);eb=P(84,c7);ec=P(85,ce);ed=P(87,c8);ee=P(88,cf);ef=P(89,bu);eg=P(91,bp);eh=P(92,b3);ei=P(93,bt);M=x(e,g);e=a(e,g);g=x(d4,ak);ak=x(W(g,ak,bl),ak);N=X(d5,c8,al);al=x(W(N,al,h),al);O=X(d6,cf,ar);ar=x(W(O,ar,i),ar);R=X(d7,bu,at);at=x(W(R,at,j),at);f=x(f,au);au=x(W(f,au,bi),au);T=X(d8,bp,av);av=x(W(T,av,l),av);U=X(d9,b3,aw);aw=x(W(U,aw,p),aw);V=X(da,bt,ax);ax=x(W(V,ax,q),ax);a0=X(db,bv,ay);ay=x(W(a0,ay,s),ay);bn=a(J,bj);a1=x(X(bq,c8,b3),az);az=x(W(a1,az,t),az);a2=X(dc,bs,b0);b0=x(W(a2,b0,c),b0);a3=x(X(br,bu,cg),b1);b1=x(W(a3,b1,u),b1);a4=X(c2,ch,b2);b2=x(W(a4,b2,v),b2);a5=x(X(c3,bp,c9),b4);b4=x(W(a5,b4,w),b4);a6=x(X(c4,b3,ca),b5);b5=x(W(a6,b5,y),b5);a7=x(X(c5,bt,cb),b6);b6=x(W(a7,b6,A),b6);a8=x(X(c6,bv,bk),b7);b7=x(W(a8,b7,B),b7);a9=X(c7,bw,b8);b8=x(W(a9,b8,D),b8);aa=X(dd,c0,b9);b9=x(W(aa,b9,E),b9);ab=X(bs,c1,ba);ba=x(W(ab,ba,H),ba);ac=x(de,bb);bb=x(W(ac,bb,am),bb);ad=X(df,bq,bc);bc=x(W(ad,bc,d),bc);ae=x(X(bu,c9,cd),bd);bd=x(W(ae,bd,bz),bd);af=X(ca,br,be);be=x(W(af,be,an),be);ag=x(X(bp,cb,c2),bf);bf=x(W(ag,bf,I),bf);ah=x(X(b3,bk,c3),bg);bg=x(W(ah,bg,b),bg);ai=x(X(bt,bw,c4),bh);bh=x(W(ai,bh,ap),bh);aj=x(X(bv,c0,c5),by);by=x(W(aj,by,aq),by);ej=X(c1,c6,d3);cl=x(M,er);M=a(M,er);g=X(g,bl,e);e=x(W(g,e,es),e);N=X(N,h,ak);ak=x(W(N,ak,f3),ak);O=X(O,i,al);al=x(W(O,al,fe),al);R=X(R,j,ar);ar=x(W(R,ar,fg),ar)
 f=X(f,bi,at);at=x(W(f,at,fh),at);T=X(T,l,au);au=x(W(T,au,fi),au);U=X(U,p,av);av=x(W(U,av,fj),av);V=X(V,q,aw);aw=x(W(V,aw,fk),aw);a0=X(a0,s,ax);ax=x(W(a0,ax,fl),ax);J=X(J,bj,ay);ay=x(W(J,ay,et),ay);a1=X(a1,t,bn);bn=x(W(a1,bn,eu),bn);a2=X(a2,c,az);az=x(W(a2,az,ev),az);a3=X(a3,u,b0);b0=x(W(a3,b0,ew),b0);a4=X(a4,v,b1);b1=x(W(a4,b1,ex),b1);a5=X(a5,w,b2);b2=x(W(a5,b2,ey),b2);a6=X(a6,y,b4);b4=x(W(a6,b4,ez),b4);a7=X(a7,A,b5);b5=x(W(a7,b5,f0),b5);a8=X(a8,B,b6);b6=x(W(a8,b6,f1),b6);a9=X(a9,D,b7);b7=x(W(a9,b7,f2),b7);aa=X(aa,E,b8);b8=x(W(aa,b8,f4),b8);ab=X(ab,H,b9);b9=x(W(ab,b9,f5),b9);ac=X(ac,am,ba);ba=x(W(ac,ba,f6),ba);ad=X(ad,d,bb);bb=x(W(ad,bb,f7),bb);ae=X(ae,bz,bc);bc=x(W(ae,bc,f8),bc);af=X(af,an,bd);bd=x(W(af,bd,f9),bd);ag=X(ag,I,be);be=x(W(ag,be,fa),be);ah=X(ah,b,bf);bf=x(W(ah,bf,fb),bf);ai=X(ai,ap,bg);bg=x(W(ai,bg,fc),bg);aj=X(aj,aq,bh);bh=x(W(aj,bh,fd),bh);bl=X(ej,bx,by);h,g=F(x(g,es),M,bo);i,N=F(x(N,f3),e,cc);j,O=F(x(O,fe),ak,cj);bi,R=F(x(R,fg),al,ck);l,f=F(x(f,fh),ar,cs);p,T=F(x(T,fi),at,ct);q,U=F(x(U,fj),au,cu);s,V=F(x(V,fk),av,cv);bj,a0=F(x(a0,fl),aw,cw);t,J=F(x(J,et),ax,cx);c,a1=F(x(a1,eu),ay,cy);u,a2=F(x(a2,ev),bn,eo);v,a3=F(x(a3,ew),az,cz);w,a4=F(x(a4,ex),b0,d0);y,a5=F(x(a5,ey),b1,d1);A,a6=F(x(a6,ez),b2,d2);B,a7=F(x(a7,f0),b4,e7);D,a8=F(x(a8,f1),b5,e8);E,a9=F(x(a9,f2),b6,e9);H,aa=F(x(aa,f4),b7,ea);am,ab=F(x(ab,f5),b8,eb);d,ac=F(x(ac,f6),b9,ec);bz,ad=F(x(ad,f7),ba,ep);an,ae=F(x(ae,f8),bb,ed);I,af=F(x(af,f9),bc,ee);b,ag=F(x(ag,fa),bd,ef);ap,ah=F(x(ah,fb),be,eq);aq,ai=F(x(ai,fc),bf,eg);M,aj=F(x(aj,fd),bg,eh);e,bo=F(x(bl,ff),bh,ei)
 bm=x(x(x(x(x(x(x(b3,c7),X(bm,cq,cr)),C(125,ao,156)),x(W(ej,d3,bx),d3)),K(31)),x(W(bl,by,ff),by)),P(94,bv));cl=Z(ci,cl);ci=a(z0,ci);cc=a(z0,n(b3));ak,h=F(Y(X(bk,co,ch),h),cc,ci);cj,i=Q(bs,g,x(d9,c9),i,h);al,j=Q(cg,N,x(da,ca),j,i);ck,bi=Q(ch,O,x(db,cb),bi,j);ar,l=Q(c9,R,X(bp,bt,bk),l,bi);cs,p=Q(ca,f,X(cn,c8,bw),p,l);at,q=Q(cb,T,x(dc,c0),q,p);ct,s=Q(bk,U,X(br,cp,c1),s,q);au,bj=Q(bw,V,X(c2,bv,bp),bj,s);cu,t=Q(c0,a0,X(c3,bq,cn),t,bj);av,c=Q(c1,J,X(c4,c5,cd),c,t);cv,u=Q(bp,a1,X(co,cm,br),u,c);aw,v=Q(cn,a2,X(c6,bu,c2),v,u);a3=Z(cd,a3);cw,w=F(Z(x(c7,c3),w),a3,v);ax,y=Q(br,a4,x(dd,c4),y,w);cx,A=Q(c2,a5,X(bt,bs,co),A,y);ay,B=Q(c3,a6,x(de,c6),B,A);cy,D=Q(c4,a7,x(df,c7),D,B);bn,E=Q(co,a8,X(cp,c9,ce),E,D);az,H=Q(c6,a9,X(bv,ca,bt),H,E);aa=Z(c7,aa);am=x(Y(X(bq,cb,c8),am),aa);cz=x(am,H);ab=Z(ce,ab);ac=Z(bt,ac);bz=G(Y(X(cm,bw,cp),bz),ac,x(a(x(Y(x(d8,cf),d),ab),x(ab,x(W(am,aa,H),aa))),ab));ad=Z(c8,ad);an=G(Y(X(bu,c0,bv),an),ad,bz);ae=Z(cf,ae);b0,I=F(Z(x(c1,bq),I),ae,an);d0,b=Q(cp,af,X(b3,bp,c5),b,I);ag=Z(bv,ag);ap=x(Y(X(bs,cn,cm),ap),ag);b1=x(ap,b);ah=Z(bq,ah);aq=G(Y(x(d4,bu),aq),ah,x(W(ap,ag,b),ag));d1,M=Q(c5,ai,d5,M,aq);aj=Z(cm,aj);e=x(Y(d6,e),aj);b2=x(e,M);bm=x(x(Y(d7,bm),Z(bu,bo)),x(W(e,aj,M),aj));d2=r(r(r(r(cl,ak),cj),al),ck)
 S(o,0,cl);S(o,1,ak);S(o,2,cj);S(o,3,al);S(o,4,ck);S(o,5,ar);S(o,6,cs);S(o,7,at);S(o,8,ct);S(o,9,au);S(o,10,cu);S(o,11,av);S(o,12,cv);S(o,13,aw);S(o,14,cw);S(o,15,ax);S(o,16,cx);S(o,17,ay);S(o,18,cy);S(o,19,bn);S(o,20,az);S(o,21,cz);S(o,22,b0);S(o,23,d0);S(o,24,b1);S(o,25,d1);S(o,26,b2);S(o,27,bm)
 return d2
def consts_m(m,cv):
 L,a_,s_=m.ld,m.a3,m.s3;c0,c1,c2,c3,c4,c5,c6,c7=L(cv,0),L(cv,1),L(cv,2),L(cv,3),L(cv,4),L(cv,5),L(cv,6),L(cv,7);t2=a_(m.S0(c0),m.MJ(c0,c1,c2))
 eb=s_(c3,t2);k0=s_(s_(s_(s_(s_(0,t2),c7),m.S1(c4)),m.CH(c4,c5,c6)),L(K,0));c6k=a_(c6,L(K,1))
 cw=a_(s_(s_(s_(s_(G16,S1_W2),T124_C9),k0),0),c6k);ca=s_(c6k,cw);return cw,eb,c0,c1,c4,c5,ca,s_(T124_C9,ca)
def scr_cw9_m(m,w):
 if m.jz(m.a(w,1)):return 0
 i=0
 while m.jlt(i,3):
  n=m.a(m.vsr(w,m.ld(_S_CW9,i)),15)
  if m.jlt(n,6)or m.jge(n,10):return 0
  i=m.ic(i)
 return 1
def f9_targets_m(m,w):
 a,r,x,fr,fl=m.a,m.r,m.x,m.fsr,m.fsl;t0=x(a(fr(w,12),1),1);t1=a(fr(w,23),1);t2=a(fr(w,27),1);t3=x(a(x(fr(w,1),fr(w,29)),1),1)
 c3=x(x(t0,t2),t3);c9=t3;c6=x(x(t0,t1),t3);c0=x(t0,t3);return c3,c9,c6,c0,r(r(fl(c3,13),fl(c9,19)),r(fl(c6,26),fl(c0,30)))
def kw_m(m,cv,a0,a1,a2,a3,A_,E_,W_):
 L,S,A,B,T,I,s_=m.ld,m.st,m.ad,m.sb,m.jlt,m.ic,m.s3;j=0
 while T(j,4):S(A_,j,L(cv,B(3,j)));S(E_,j,L(cv,B(7,j)));S(A_,A(j,8),L(T124_A,j));S(E_,A(j,12),L(T124_E,j));S(W_,A(j,12),L(T124_W,j));j=I(j)
 S(A_,4,a0);S(A_,5,a1);S(A_,6,a2);S(A_,7,a3);r=0
 while T(r,12):
  ar=L(A_,r);er=L(E_,r);e1=L(E_,I(r));e2=L(E_,A(r,2));e3=L(E_,A(r,3))
  if T(r,8):a3_=L(A_,A(r,3));t1=s_(s_(L(A_,A(r,4)),m.S0(a3_)),m.MJ(a3_,L(A_,A(r,2)),L(A_,I(r))));S(E_,A(r,4),m.a3(ar,t1))
  else:t1=s_(L(E_,A(r,4)),ar)
  S(W_,r,s_(s_(s_(s_(t1,er),m.S1(e3)),m.CH(e3,e2,e1)),L(K,r)));r=I(r)
def expand_w17_m(m,W_):return m.a3(m.a3(m.a3(m.ld(W_,1),m.s0(m.ld(W_,2))),m.ld(W_,10)),m.s1(m.ld(W_,15)))
class P:DPB,MAXS,CUTP,WIN,DTRY,QCAP,QFULL,WHEEL,SCREEN,CMP1,MIN_EL,GATE,DSLOTS=5,384,128,1<<25,32768,640,384,512,1,6,24,3072,4096
TABLE_WORDS=19456
def table_words():return TABLE_WORDS
def _slot6(m,mk):
 if m.jnz(m.a(mk,L3)):return 0 if m.jnz(m.a(mk,1<<41))else(42 if m.jnz(m.a(mk,1<<83))else 84)
 return 126 if m.jnz(m.a(mk,1<<167))else(168 if m.jnz(m.a(mk,1<<209))else 210)
WMAX_CAP=(235000000,275000000,15000000,4000)
G_WS=(64,512,64,2);G_WS_FIN=(1024,130000,512,0);G_G8=G_G1=G_G7=G_G9=(32000,28000,4000,0);G_G2=(60000,60000,12000,0)
G_G6=G_GF_CONT=(40000,160000,32000,0);G_G10=(32,64,32,0);G_G11=G_G13=G_G14=(60000,90000,8000,0);G_G15=(60000,90000,12000,4);G_GF_LAST=(0,64,0,0)
class CapStop(Exception):pass
class GateFullStop(Exception):pass
def _bkm(m,km,v,n,o):
 j=0
 while m.jlt(j,n):m.st(km,m.ad(o,j),m.sb(0,m.a(m.vsr(v,j),1)));j=m.ic(j)
class Attack:
 def __init__(s,win=P.WIN,oracle=None,check=False,k4=True,screen=None,wmax=None,dm=None):
  s.wmax,s.sc,s.k4,s.win,s.check,s.W,s.orc=wmax,(P.SCREEN if screen is None else screen),k4,win,check,table_words(),oracle;m=s.m=Mach();Z=(dm if dm is not None else m).za
  s._o=(m.a,m.r,m.x,m.n,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jge,m.jeq,m.jne,m.ic);s._s=(m.fsl,m.fsr,m.vsl,m.vsr,m.vrl,m.vrr,m.frl)
  s.R0,s.R1,s.sav,s.dp,s.km=Z(NB),Z(NB),Z(NB),0,Z(161);s.tab,s.qw,s.LA,s.wh,s.rec,s.fs=Z(s.W),Z(P.QCAP),Z(256),Z(P.WHEEL),Z(128),Z(128)
  s.kw_,s.bmp,s.m0,s.cv_w,s.wm,s.w2=Z(P.DSLOTS>>2),Z(P.DSLOTS>>8),Z(16),Z(8),Z(16),Z(16);s.kA,s.kE,s.msg_a,s.msg_b,s.y,s.wb,s.ba,s.bb=Z(12),Z(16),Z(4),Z(4),Z(32),Z(18),Z(22),Z(4)
  s.d1,s.r1,s.o1,s.b1,s.r2,s.o2,s.b2,s.rf=Z(4),Z(8),Z(8),Z(56),Z(32),Z(32),Z(96),Z(8);s.C9P,s.st=T124_C9|(1<<64),([0]*7 if check else None)
  s.gR,s.gl,s.gk,s.success,s.ws_ops=None,(0,0,0,0),"",0,(0,0,0,0);s.gf=s.kc=0
 def reset_window(s,dm,wmax=None):
  if wmax is not None:s.wmax=wmax
  _zf(dm,s.rf,6);s.m.clr();s.success=s.gf=0;s.gR=None
 def ws(s,cv=None):
  m=s.m;a,r,x,_,A,B,L,S,z,N,T,G,_,_,I=s._o;D,k,_,u,_,_,_=s._s;c=m.a3;l,d,b=s.m0,s.cv_w,s.km;s.sk=f=0;q=1 if cv is not None else 0
  while 1:
   s.cap(G_WS,"ws")
   if z(q):
    E=m.rnd256(s.orc);F=m.rnd256(s.orc);j=0
    while T(j,8):h=D(j,5);S(l,j,a(u(E,h),M));S(l,A(j,8),a(u(F,h),M));j=I(j)
    v=m.h(IV,l)
   else:v=cv;q=0
   j=0
   while T(j,8):S(d,j,L(v,j));j=I(j)
   w,n,o,p,y,e,H,C=consts_m(m,d)
   if N(s.sc)and z(scr_cw9_m(m,C)):
    f=I(f)
    if G(f,P.DTRY):s.sk=1;return
    continue
   break
  s.cap(G_WS_FIN,"ws_fin");s.cw,s.eb,s.c0,s.c1,s.c4,s.c5,s.CA1=w,n,o,p,y,e,H;s.cu0,s.cu1,s.cu2,s.cu3,s.cm=f9_targets_m(m,C)
  t=x(o,p);g=x(y,e);i=c(c(c(c(w,a(o,p)),r(t,1)),1),a(e,x(g,M)))
  if N(a(g,1)):i=c(i,a(x(n,e),1))
  _bkm(m,b,i,32,0);_bkm(m,b,n,32,32);_bkm(m,b,k(x(t,M),1),31,64);_bkm(m,b,k(g,1),31,95);_bkm(m,b,k(e,1),31,126)
  S(b,157,B(0,s.cu0));S(b,158,B(0,s.cu1));S(b,159,B(0,s.cu2));S(b,160,B(0,s.cu3));_zf(m,s.tab,s.W);_zf(m,s.qw,P.QCAP);_zf(m,s.bmp,16);j=0
  while T(j,256):S(s.LA,j,r(NM20,j));j=I(j)
  j=0
  while T(j,NB):S(s.R0,j,L(RI,j));j=I(j)
  s.cur=s.it=s.qn=s.s2a=s.u0=s.u1=s.u2=s.kc=0;s.ca=P.CUTP;s.idc=256
  if s.check:s.ws_ops=(m.ob,m.oc,m.ov,m.oh)
 def _br(s,c):return s.R0 if s.m.jz(c)else s.R1
 def il(s,c,lo,l,v,nb=20):
  a,_,x,n,_,_,L,S,z,_,T,_,_,_,I=s._o;_,_,_,_,d,e,_=s._s;R=s._br(c);Z=d(v,l)if l is not None else v;b=n(lo);j=0
  while T(j,nb):t=Z if z(j)else e(Z,j);p=L(R,j);S(R,j,x(p,a(x(p,t),lo)));j=I(j)
  while T(j,NB):S(R,j,a(L(R,j),b));j=I(j)
 def ex(s,c,j0,j1,lo):
  m=s.m;R=s._br(c);Z=m.a(m.ld(R,j1),lo);j=j1
  while m.jlt(j0,j):j=m.sb(j,1);Z=m.r(m.frl(Z,1),m.a(m.ld(R,j),lo))
  return Z
 def k4d(s,va,u):
  a,r,x,n,_,_,L,S,z,_,T,_,E,_,I=s._o;i,d,e,j,_,_,_=s._s;p=r(i(va,32),u);h=d(x(va,u),20);c=0
  while 1:
   k=d(h,8);b=a(h,255);l=L(s.bmp,k);f=d(h,2);g=i(a(h,3),6)
   if z(a(j(l,b),1)):
    if T(s.kc,P.GATE):S(s.kw_,f,r(a(L(s.kw_,f),n(e(M64,g))),e(p,g)));S(s.bmp,k,r(l,e(1,b)));s.kc=I(s.kc);c=1
    break
   if E(a(j(L(s.kw_,f),g),M64),p):c=0;break
   h=a(I(h),4095)
  return c
 def k4_eval(s,a0,a1,u,w9,m6):s.cap(G_G11,"g11");s.k4q(a0,a1,u,w9,m6);a=s.m.jge(s.kc,P.GATE);s.cap(G_GF_LAST if a else G_GF_CONT,"gate_full");s.gf=1 if a else 0
 def _s0b(s,y,i,b,k,u=1):
  m=s.m;a=m.ld(y,i)
  if m.jnz(b):
   v=m.x(m.n(a),k)
   if u:k=m.r(a,k)
  else:
   v=m.x(a,k)
   if u:k=m.a(a,k)
  return v,k
 def _s0e(s,y,i,v,t3=1):m=s.m;t=m.x(m.ld(y,m.a(m.ad(i,7),31)),m.ld(y,m.sb(i,14)));return m.x(v,m.x(t,m.ld(y,m.ad(i,3))))if t3 else m.x(v,t)
 def _k4f(s,m,k2,ac,LM,r0,nd,of,m6,go,a0,a1,w,w9):
  s.cap(G_G11,"g12");a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;g,fr,vl,P,_,_,_=s._s;h,p=m.a3,m.s3;y,Y,Z,b1,r2,o2,b2,b,R=s.y,s.r1,s.o1,s.b1,s.r2,s.o2,s.b2,s.wm,s.w2;f=0
  while T(f,nd):
   J=L(s.d1,f);e=A(of,J);bo=B(g(e,3),e)
   if z(L(Z,e)):rv=h(r0,L(MD1,J));S(Y,e,rv);S(Z,e,1);_ub(m,b1,bo,rv,22,7)
   U=k2;c=ac;al=1;i=22
   while T(i,29):
    v,U=s._s0b(y,i,L(b1,A(bo,B(i,22))),U);c=r(c,s._s0e(y,i,v))
    if(E(i,25)or E(i,28))and z(a(n(c),LM)):al=0;break
    i=I(i)
   if z(al):f=I(f);continue
   dm=a(P(m6,g(J,2)),15);d=0
   while T(d,4):
    if z(a(P(dm,d),1)):d=I(d);continue
    l=r(g(e,2),d);t=A(g(l,1),l)
    if z(L(o2,l)):u=h(L(Y,e),L(TD2,d));S(r2,l,u);S(o2,l,1);_ub(m,b2,t,u,29,3)
    kk=U;V=c;i=29
    while T(i,32):v,kk=s._s0b(y,i,L(b2,A(t,B(i,29))),kk,T(i,31));V=r(V,s._s0e(y,i,v,0));i=I(i)
    K=a(n(V),LM)
    while N(K):
     s.cap(G_G13,"g13");lo,j=_flk(m,K,7);K=x(K,lo);C=D=0
     while T(D,32):
      if N(a(P(L(y,D),j),1)):C=r(C,vl(1,D))
      D=I(D)
     if s.check:s.st[4]+=1;assert s0(C)==((C+r2[l])&M)
     F=p(C,w);H=L(W9C,0);pU=r(F,H);pV=a(F,H);p9=h(a1,L(W9C,1));p0=h(F,L(W9C,2))
     w3,w4,w5,w6,w7,w8=L(W9C,3),L(W9C,4),L(W9C,5),L(W9C,6),L(W9C,7),L(W9C,8);gb=g(L(K4_GI,A(go,r(g(J,2),d))),2);k=0
     while T(k,32):
      s.cap(G_G14,"g14");O=_qw(m,gb,k);e1=h(O,w3);e0=p(p0,x(w4,a(O,w5)));e9=p(p9,r(a(O,pU),pV))
      if Q(p(p(w6,e9),r(a(e1,w7),a(e0,w8))),w9):k=I(k);continue
      kw_m(m,s.cv_w,a0,a1,F,O,s.kA,s.kE,b)
      if Q(L(b,9),w9)or Q(expand_w17_m(m,b),W17PUB)or z(m.iF(L(b,10),D10,T10)):k=I(k);continue
      if s.check:s.st[5]+=1
      o=0
      while T(o,32):
       s.cap(G_G15,"g15");kw_m(m,s.cv_w,a0,a1,F,_qw(m,gb,o),s.kA,s.kE,b)
       if Q(L(b,9),w9)or Q(expand_w17_m(m,b),W17PUB)or z(m.iF(L(b,8),D8,T8)):o=I(o);continue
       q=0
       while T(q,16):S(R,q,h(L(b,q),L(K4_DL,q)));q=I(q)
       W=m.h(s.cv_w,b);X=m.h(s.cv_w,R)
       if s.check:s.st[6]+=1
       eq=1;q=0
       while T(q,8):
        if Q(L(W,q),L(X,q)):eq=0;break
        q=I(q)
       if N(eq):
        q=0
        while T(q,2):H=_pk8(m,s.m0,q);S(s.msg_a,q,H);S(s.msg_b,q,H);S(s.msg_a,A(q,2),_pk8(m,b,q));S(s.msg_b,A(q,2),_pk8(m,R,q));q=I(q)
        s.success=1
       o=I(o)
      break
    d=I(d)
   f=I(f)
 def _k22(s,k,ac,bs,o):
  m=s.m;i=18
  while m.jlt(i,22):v,k=s._s0b(s.y,i,m.ld(bs,m.sb(i,o)),k);ac=m.r(ac,s._s0e(s.y,i,v));i=m.ic(i)
  return k,ac
 def k4q(s,a0,a1,u,w9,m6):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;g,_,vl,Z,_,_,_=s._s;b=m.s3;y,t,q,M=s.y,s.wb,s.ba,s.bb
  if s.check:s.st[3]+=K4_EPREF
  O,c1,c2,c4,c5=L(s.cv_w,0),L(s.cv_w,1),L(s.cv_w,2),L(s.cv_w,4),L(s.cv_w,5);f=x(a0,O);H=a(a0,O)
  J=b(b(m.a3(c2,a1),m.S0(a0)),x(H,a(c1,f)));Y=m.a3(a0,s.eb)
  w=b(b(b(b(b(b(0,m.S0(a1)),x(H,a(a1,f))),c5),m.S1(J)),m.CH(J,Y,c4)),L(K,2));_ub(m,t,0,w,0,18);l=o=0
  while T(o,4):
   if N(a(Z(m6,g(o,2)),15)):S(s.d1,l,o);l=I(l)
   o=I(o)
  d=0
  while T(d,2):
   C=g(d,1);P=b(b(L(K4_LW,C),u),w);R=b(b(L(K4_LW,I(C)),u),w);gA=g(d,4);gB=g(A(d,2),4)
   _ub(m,q,0,P,0,22);_ub(m,M,0,R,18,4);_zf(m,s.o1,8);_zf(m,s.o2,32);D=A(C,d);h=0
   while T(h,3):
    U=A(D,h);j=L(K4_BO,U);be=L(K4_BO,I(U))
    while T(j,be):
     V=A(g(j,4),g(j,1));LM=L(K4_LM,j);p=L(K4_PL,V)
     if N(L(t,0)):S(y,0,n(p));c=p
     else:S(y,0,p);c=0
     i=1
     while T(i,18):
      p=L(K4_PL,A(V,i))
      if N(L(t,i)):
       S(y,i,x(n(p),c))
       if T(i,17):c=r(p,c)
      else:
       S(y,i,x(p,c))
       if T(i,17):c=a(p,c)
      i=I(i)
     F=L(y,0)
     if N(L(q,0)):v=n(F);k=F
     else:v=F;k=0
     S(y,18,x(v,x(L(y,7),L(y,3))));i=1
     while T(i,18):
      v,k=s._s0b(y,i,L(q,i),k)
      if T(i,14):S(y,A(i,18),x(v,x(L(y,A(i,7)),L(y,A(i,3)))))
      else:e=s._s0e(y,i,v);f=e if E(i,14)else r(f,e)
      i=I(i)
     if Q(h,2):
      ka,W=s._k22(k,f,q,0)
      if N(a(n(W),LM)):s._k4f(m,ka,W,LM,P,l,0,m6,gA,a0,a1,w,w9)
     if Q(h,1):
      kb,X=s._k22(k,f,M,18)
      if N(a(n(X),LM)):s._k4f(m,kb,X,LM,R,l,4,m6,gB,a0,a1,w,w9)
     j=I(j)
    h=I(h)
   d=I(d)
 def claw(s,va,vb):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,_=s._o;c,h,_,H,_,_,_=s._s;k,i=m.a3,m.s3
  if N(a(va,1)):f,d=vb,va
  else:f,d=va,vb
  b=r(r(r(r(a(f,0x077FEFFF),c(a(f,1<<12),16)),c(a(f,1<<23),7)),c(a(f,1<<27),4)),c(a(f,2),28))
  D=r(r(r(a(d,0x0BF7DFFF),c(a(d,1<<13),15)),c(a(d,1<<19),10)),c(a(d,1<<26),5))
  u=x(x(x(D,s.cm),a(B(0,a(h(d,8),1)),0x44082000)),r(r(c(a(d,1<<2),11),c(a(d,1<<15),4)),c(a(d,1<<9),17)))
  if s.check:C=(s.cw,s.eb,s.c0,s.c1,s.c4,s.c5);assert b==_ma(f)and u==_mu(d,(s.cu0,s.cu1,s.cu2,s.cu3))and _dcmp(_fs(b,C))==_dcmp(_fs(u,C))and(b&1)==0 and(u&1)==1
  l=m.s0(u);o=A(A(l,b),s.CA1);W9=B(s.C9P,o);p=m.s0(a(r(W9,c(A(W9,D9),128)),M32_2))
  if Q(i(h(p,128),p),T9):return 0
  if s.check:s.st[0]+=1
  q=k(b,s.eb);F=i(A(A(A(A(s.cw,m.S0(b)),m.MJ(b,s.c0,s.c1)),m.S1(q)),m.CH(q,s.c4,s.c5)),b)
  t=i(F,i(l,u));j=k(FIB_CTR,t);v=h(j,22);w=a(H(L(FMW,h(v,4)),c(a(v,15),4)),65535)
  if z(w):return 0
  y=k(o,t);g=a(W9,M)
  if s.check:
   e=_a1(s.cv_w,b,u);assert y==e and g==(((C9_BASE+j)&M)-e)&M and(j&0x3FFFFF)==FIB_LO22
   W0=kw(s.cv_w,b,e,0,_qw(_DM,0,0));assert((W0[0]+s0(W0[1])+g+s1(W0[14]))&M)==G16 and W0[1]==u and inF(g,D9,T9);s.st[1]+=1
  if N(s.k4)and N(s.k4d(b,u)):
   s.k4_eval(b,y,u,g,w)
   if N(s.gf):raise GateFullStop
  return 1 if N(s.success)else 0
 def hit(s,l,rv):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;b,U,q,F,V,_,_=s._s;i,LA=s.tab,s.LA
  g=U(A(A(b(rv,4),b(rv,1)),rv),13);o=r(a(rv,511),512);w=L(i,g);v=L(LA,l);c=A(v,s.ip)
  y=b(o,31);p=r(y,b(y,42));d=a(x(w,r(r(p,b(p,84)),b(p,168))),TM);C=a(n(A(d,TM)),TH)
  if N(C):
   H=_slot6(m,C);f=a(F(w,H),M31);J=a(c,NM20)
   if G(f,J):M=r(b(B(f,J),20),a(v,M20))
   else:S(i,g,x(w,q(x(f,c),H)));M=r(b(B(c,a(f,NM20)),20),a(f,M20))
   S(s.qw,s.qn,M);s.qn=I(s.qn)
  else:
   K=a(n(w),VM)
   if N(K):S(i,g,r(w,q(r(c,b(o,31)),_slot6(m,b(K,1)))))
   elif G(a(c,ML),P.MIN_EL<<20):
    O=0;t=a(w,M41);u=a(t,ML);k=1;j=42
    while T(k,6):
     e=a(F(w,j),M41);R=a(e,ML)
     if G(u,R):O=j;t=e;u=R
     k=I(k);j=A(j,42)
    if G(a(c,ML),u):S(i,g,x(w,q(x(t,r(c,b(o,31))),O)))
  h=s.idc
  if G(h,1<<20):s.lim=0;return
  s.idc=I(h);S(LA,l,B(h,s.ip));D=V(h,l);s.ZI=r(s.ZI,D)if N(s.ZI)else D
 def hg(s,G_,HL):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;_,d,_,_,_,b,e=s._s;R=s._br(s.cur);s.ZI=0;Z=s.ex(s.cur,P.DPB,NB-1,G_)
  while 1:
   c=G(HL,256)
   if c:l=a(HL,255);HL=d(HL,8)
   else:l=HL
   s.hit(l,a(b(Z,l),M23))
   if z(c):break
  ZI=s.ZI;j=0
  while T(j,P.DPB):t=ZI if z(j)else b(ZI,j);S(R,j,r(L(R,j),a(t,G_)));j=I(j)
  Z=x(Z,e(ZI,251));j=P.DPB
  while T(j,20):t=Z if E(j,P.DPB)else b(Z,B(j,P.DPB));S(R,j,x(L(R,j),a(t,G_)));j=I(j)
 def cl(s,c,l,i2,ct):
  m=s.m
  if m.jge(m.ld(s.LA,l),ct):
   if m.jlt(s.idc,1<<20):a=s.idc;s.idc=m.ic(a);m.st(s.LA,l,m.r(a,i2));s.il(c,m.vsl(1,l),l,a)
   else:s.lim=0
 def cutscan(s):
  _,r,x,n,A,_,_,_,_,N,T,_,E,Q,I=s._o;b=1 if(E(s.it,s.ca)and Q(s.idc,1<<20))else 0
  if N(b):G_=n(r(s.u0,r(s.u1,s.u2)))
  else:G_=ONES;s.u0=s.u1=s.u2=0
  s.u2=s.u1;s.u1=s.u0;s.u0=0;s.ca=A(s.it,P.CUTP)
  if T(s.it,P.MAXS):return
  a=x(NM20,s.m.fsl(s.it,20));c=A(a,P.MAXS<<20)
  if N(b):
   while N(G_):d,l=_flk(s.m,G_,7);G_=x(G_,d);s.cl(s.cur,l,a,c)
  else:
   l=0
   while T(l,256):s.cl(s.cur,l,a,c);l=I(l)
 def bank(s,mo,c):
  m=s.m;L,S=m.ld,m.st;R=s._br(c);j=0
  while m.jlt(j,NB):
   if m.jz(mo):S(s.sav,j,L(R,j))
   elif m.jeq(mo,1):S(R,j,L(s.sav,j))
   else:v=L(R,j);S(R,j,L(s.sav,j));S(s.sav,j,v)
   j=m.ic(j)
 def _swd(s,sc,dc):
  m=s.m;a=s._br(sc);b=s._br(dc);j=0
  while m.jlt(j,NB):v=m.ld(a,j);m.st(b,j,m.ld(s.sav,j));m.st(s.sav,j,v);j=m.ic(j)
 def qins(s,c,lo,l,v):
  m=s.m;a=m.vrl(M20,l);b=m.vrl(v,l)
  if m.jz(s.QG):s.QW,s.QZ,s.QG=a,b,lo
  elif m.jz(m.a(a,s.QW)):s.QW=m.r(s.QW,a);s.QZ=m.r(s.QZ,b);s.QG=m.r(s.QG,lo)
  elif m.jz(s.QG2):s.QW2,s.QZ2,s.QG2=a,b,lo
  elif m.jz(m.a(a,s.QW2)):s.QW2=m.r(s.QW2,a);s.QZ2=m.r(s.QZ2,b);s.QG2=m.r(s.QG2,lo)
  else:s.il(c,s.QG,None,s.QZ);s.QW,s.QZ,s.QG=s.QW2,s.QZ2,s.QG2;s.QW2,s.QZ2,s.QG2=a,b,lo
 def _step(s,c):s.dp=step_syn_fixed(s.m,s.R0,s.R1,s.km)if s.m.jz(c)else step_syn_fixed(s.m,s.R1,s.R0,s.km)
 def _dre(s,pc,EG,EH):
  m=s.m;Z=s.ex(pc,0,NB-1,EG)
  while 1:
   s.cap(G_G6,"g6");b=m.jge(EH,256)
   if b:a=m.a(EH,255);EH=m.fsr(EH,8)
   else:a=EH
   if m.jnz(s.claw(m.a(m.vrr(Z,a),M28),m.a(m.vrr(Z,m.ad(a,128)),M28))):s.success=1
   if m.jz(b):break
 def _pkb(s,G_,W,HL,nl,lo,wl,l):return(s.m.r(G_,lo),s.m.r(W,wl),s.m.r(HL,s.m.vsl(l,nl)),s.m.ad(nl,8))if s.m.jnz(G_)else(lo,wl,l,8)
 def _cacc(s,Rc,lo,hi):
  m=s.m;a=0;j=lo
  while m.jlt(j,hi):p=m.ld(Rc,j);b=m.x(p,m.frl(p,128));a=b if m.jeq(j,lo)else m.r(a,b);j=m.ic(j)
  return a
 def stage2(s,fn=0):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;w,H,R,_,wl,_,U=s._s;o,J,K,y=s.wh,s.rec,s.fs,s.cap;f=s.cur
  if z(s.s2a):
   if Q(fn,2):s.bank(0,f)
   b=i=c=g=0;e=128;_zf(s.m,o,P.WHEEL);j=0
   while T(j,128):S(J,j,0);S(K,j,L(FS,j));j=I(j)
  else:
   b,i,c,g,e=s.s2s
   if Q(fn,2):
    if E(f,b):s.bank(2,f)
    else:s._swd(f,b)
   else:s.bank(1,b)
  u=h=0;qn=s.qn;s.QW=s.QZ=s.QG=s.QW2=s.QZ2=s.QG2=0
  while 1:
   y(G_G1,"g3");V=a(i,P.WHEEL-1);C=L(o,V)
   if N(C):
    S(o,V,0)
    while 1:
     y(G_G1,"g4");q=B(C,1);v=L(J,q);C=H(v,20);k=R(1,q);s.qins(b,w(k,128),A(q,128),a(v,M20));c=r(c,k)
     if z(C):break
   while 1:
    y(G_G1,"g5")
    if z(h):
     if G(u,qn):break
     h=L(s.qw,u);u=I(u)
    if T(e,1):break
    Y=a(h,M20);iA=a(H(h,20),M20);d=H(h,40);e=B(e,1);q=L(K,e);k=R(1,q);s.qins(b,k,q,iA)
    if z(d):s.qins(b,w(k,128),A(q,128),Y);c=r(c,k)
    else:Z=a(A(i,d),P.WHEEL-1);S(J,q,r(Y,w(L(o,Z),20)));S(o,Z,I(q))
    g=I(g);h=0
   if N(s.QG):s.il(b,s.QG,None,s.QZ);s.QG=0
   if N(s.QG2):s.il(b,s.QG2,None,s.QZ2);s.QG2=0
   if z(g)or(z(h)and z(fn)):break
   s._step(b);b=x(b,1);i=I(i);W=s._br(b);X=a(n(s._cacc(W,0,P.CMP1)),c)
   if N(X):
    m=a(X,n(s._cacc(W,P.CMP1,NB)))
    if N(m):
     D=x(b,1);pp=L(s._br(D),0);op=a(m,x(pp,U(pp,128)));E1=W1=H1=M=E2=W2=H2=F=0
     while N(m):
      p,l=_flk(s.m,m,6);m=x(m,p);c=x(c,p);g=B(g,1);S(K,e,l);e=I(e)
      if N(a(op,p)):
       wv=wl(M28,l);O=r(p,w(p,128));t=r(wv,U(wv,128))
       if z(E1)or z(a(t,W1)):E1,W1,H1,M=s._pkb(E1,W1,H1,M,O,t,l)
       elif z(E2)or z(a(t,W2)):E2,W2,H2,F=s._pkb(E2,W2,H2,F,O,t,l)
       else:s._dre(D,E1,H1);E1,W1,H1,M=E2,W2,H2,F;E2,W2,H2,F=O,t,l,8
     if N(E1):s._dre(D,E1,H1)
     if N(E2):s._dre(D,E2,H2)
  y(G_G7,"g7")
  if N(g):
   s.s2a=1;s.s2s=(b,i,c,g,e)
   if E(b,f):s.bank(2,f)
   else:s._swd(b,f)
  else:
   s.s2a=0
   if Q(fn,2):s.bank(1,f)
  s.qn=0
 def iter1(s):
  a,r,x,n,A,_,L,S,z,N,T,G,_,Q,I=s._o;c,f=s.cap,s._pkb;s._step(s.cur);s.cur=x(s.cur,1);s.it=I(s.it);m=s.dp
  if Q(m,ONES):
   e=n(m);s.u0=r(s.u0,e);s.i2=s.m.fsl(s.it,20);s.ip=A(s.i2,1<<20);G1=W1=H1=k=G2=W2=H2=g=G3=W3=H3=h=G4=W4=H4=i=0
   while 1:
    d,l=_flk(s.m,e,7);e=x(e,d);b=s.m.vrl(M23,l)
    if z(G1)or z(a(b,W1)):G1,W1,H1,k=f(G1,W1,H1,k,d,b,l)
    elif z(G2)or z(a(b,W2)):G2,W2,H2,g=f(G2,W2,H2,g,d,b,l)
    elif z(G3)or z(a(b,W3)):G3,W3,H3,h=f(G3,W3,H3,h,d,b,l)
    elif z(G4)or z(a(b,W4)):G4,W4,H4,i=f(G4,W4,H4,i,d,b,l)
    else:c(G_G1,"g1");s.hg(G1,H1);G1,W1,H1,k=G2,W2,H2,g;G2,W2,H2,g=G3,W3,H3,h;G3,W3,H3,h=G4,W4,H4,i;W4,G4,H4,i=b,d,l,8
    if z(e):break
   c(G_G1,"g1");s.hg(G1,H1)
   if N(G2):c(G_G1,"g1");s.hg(G2,H2)
   if N(G3):c(G_G1,"g1");s.hg(G3,H3)
   if N(G4):c(G_G1,"g1");s.hg(G4,H4)
   o=s._br(s.cur);p=s.dp;j=20
   while T(j,NB):S(o,j,a(L(o,j),p));j=I(j)
   if G(s.qn,P.QFULL):s.stage2()
  if z(a(s.it,P.CUTP-1)):c(G_G2,"g2");s.cutscan()
 def cap(s,R,k=""):
  m=s.m;w=s.wmax
  if w is not None:
   if s.check and s.gR is not None:
    a,b,c,d=m.ob-s.gl[0],m.oc+13-s.gl[1],m.ov-s.gl[2],m.oh-s.gl[3]
    assert a<=s.gR[0]and b<=s.gR[1]and c<=s.gR[2]and d<=s.gR[3],(s.gk,k,(a,b,c,d),s.gR)
   if m.jlt(w[0],m.ad(m.ob,R[0]))or m.jlt(w[2],m.ad(m.ov,R[2]))or m.jlt(w[3],m.ad(m.oh,R[3]))or m.jlt(w[1],m.ad(m.oc,m.ad(R[1],4))):raise CapStop
   if s.check:s.gl=(m.ob,m.oc,m.ov,m.oh);s.gR=R;s.gk=k
 def run_window(s,cv=None,iters=None):
  m=s.m;z,N,T,G=m.jz,m.jnz,m.jlt,m.jge;s.success=0;s.gR=None
  try:
   s.ws(cv)
   if N(s.sk):return s.st
   s.lim=iters if iters else m.fsr(s.win,8)
   while T(s.it,s.lim):
    if z(m.a(s.it,15)):s.cap(G_G8,"g8")
    s.iter1()
    if N(s.success):break
   if(N(s.qn)or N(s.s2a))and z(s.success):s.cap(G_G9,"g9");s.stage2(1)
   if G(s.win,(1<<21)+1)and z(s.success):
    s.lim=m.ad(s.lim,m.fsr(s.lim,2))
    while T(s.it,s.lim)and z(s.success):
     if z(m.a(s.it,15)):s.cap(G_G8,"g8")
     s.iter1()
    if(N(s.qn)or N(s.s2a))and z(s.success):s.cap(G_G9,"g9");s.stage2(2)
   s.cap(G_G10,"g10")
  except(CapStop,GateFullStop):pass
  if s.check and s.wmax is not None:assert m.ob<=s.wmax[0]and m.oc<=s.wmax[1]and m.ov<=s.wmax[2]and m.oh<=s.wmax[3]
  return s.st

K4_SETUP=_K4_BUILD_OPS;K4_SETUP_PRICED=50000000
K4_MEM=32*(table_words()+P.QCAP+256+P.WHEEL+128+128+(P.DSLOTS>>2)+(P.DSLOTS>>8)+3*NB+161+92+32+288+18*K4_BLKS+K4_BLKS+64+7+4+64+256+28+128+9+39+8+8+16+16+12+18+13+4+4+39+4+192)+250000
K4_DRV=64;K4_INIT_PRICED=100000;GB_B,GB_C,GB_V,GB_H=(3196971445736872521503834811479,3754460907156454376329439734462,196463746270104661066645124173,2057708687472048722406499);K4_BW=15130210923491715409956
def k4_drive(oracle,nw=0,win=P.WIN,wmax=None):
 nw=nw or K4_BW;f=WMAX_CAP if wmax is None else wmax;a=Mach();A=Attack(win=win,oracle=oracle,check=False,k4=True,screen=1,wmax=f,dm=a);b=c=d=e=i=0;g,h,j,k=f
 while a.jlt(i,nw):
  if a.jlt(GB_B,a.ad(b,g))or a.jlt(GB_C,a.ad(c,h))or a.jlt(GB_V,a.ad(d,j))or a.jlt(GB_H,a.ad(e,k)):break
  A.reset_window(a,f);A.run_window();m=A.m;b=a.ad(b,m.ob);c=a.ad(c,m.oc);d=a.ad(d,m.ov);e=a.ad(e,m.oh)
  if a.jnz(A.success):return 1,A.msg_a,A.msg_b,(b,c,d,e),a.oc
  i=a.ic(i)
 return 0,None,None,(b,c,d,e),a.oc

# KAT HARNESS
R_,rg,en,ib,sp_=random.Random,range,enumerate,int.from_bytes,struct.pack;gb=lambda r,n=32:r.getrandbits(n);r8=lambda r:[gb(r)for _ in rg(8)];_DM=Mach();_SC={};_B=([0]*16,[0]*16,[0]*6,[0]*16,[0]*16,[0]*16,[0]*16,[0]*4)
class Sw:
 def __init__(w,L):w.L=L;w.o=((1<<(64*L))-1)//((1<<64)-1);w.m=M*w.o
 bc=lambda w,c:(c&M)*w.o;rnd=lambda w,r:gb(r,64*w.L)&w.m;neg=lambda w,z:((z&w.m)^w.m)+w.o;get=lambda w,x,i:(x>>(64*i))&M
 _r=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^((x>>c)|(x<<(32-c))))&w.m;_s=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^(x>>c))&w.m
 S1=lambda w,e:w._r(e,6,11,25);S0=lambda w,a:w._r(a,2,13,22);s1=lambda w,u:w._s(u,17,19,10);s0=lambda w,v:w._s(v,7,18,3)
 def zero(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:l=f&-f;o.append((l.bit_length()-1)>>6);f^=l
  return o
S0,S1,s0,s1,CH,MAJ=lambda x:_DM.S0(x)&M,lambda x:_DM.S1(x)&M,lambda x:_DM.s0(x)&M,lambda x:_DM.s1(x)&M,_DM.CH,_DM.MJ
inF=_DM.iF;k2=lambda w:[(a+b)&M for a,b in zip(w,K4_DL)];consts=lambda c:consts_m(_DM,c)[:6];kw=lambda c,a,b,d,e:(lambda w:(kw_m(_DM,c,a,b,d,e,[0]*12,[0]*16,w),w)[1])([0]*16);S_=lambda i:_KSD[_KSO[i]:_KSO[i]+_KSN[i]];_ac=lambda m:[K4_GI[f*16+b]for f in rg(4)for b in rg(16)if(m>>b)&1]
def traj(c,w,n=39):
 w=[*w]
 for i in rg(16,n):w.append((w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M)
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in rg(n):t=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M;A.append((t+S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1]))&M);E.append((A[r]+t)&M)
 return A,E,w
_fs=lambda x,c:(s0(x)-x)&M if x&1 else(c[0]+S0(x)+MAJ(x,c[2],c[3])+S1((x+c[1])&M)+CH((x+c[1])&M,c[4],c[5])-x)&M;_dcmp=lambda v:sum(((v>>j)&1)<<k for k,j in en(j for j in rg(32)if j not in(22,23,24,28)))
_a1=lambda c,a,u:(lambda e:(u+S0(a)+MAJ(a,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1])&M)((c[3]+a-S0(c[0])-MAJ(c[0],c[1],c[2]))&M)
_h4=lambda a,b,f:(lambda _,__,e,t,v:(lambda q:int((e&R2_MASK)==(E11_BASE&R2_MASK)and inF((K4_W11C-b)&M,D11,T11)and not((q^e)>>30)&1 and((MAJ(T124_A[0],b,a)-CH(T124_E[0],e,q))&M)==f and inF((v-a)&M,D10,T10)))((a+t)&M))(*_k4v_m(_DM,b))
_ma=lambda z:(z&0x077FEFFF)|((z&(1<<12))<<16)|((z&(1<<23))<<7)|((z&(1<<27))<<4)|((z&2)<<28)
_mu=lambda z,u:(lambda a,b,c,d,q:(z&0x0BF7DFFF)|((z&(1<<13))<<15)|((z&(1<<19))<<10)|((z&(1<<26))<<5)|((((z>>2)&1)^q^a)<<13)|((((z>>15)&1)^q^b)<<19)|((((z>>9)&1)^q^c)<<26)|((q^d)<<30))(*u,(z>>8)&1)
PIN={16:0x9776869e,17:0x771adf7e};M8,M9=0xCC19E60C,0xF9983C0F;_EQ=(0,0,M,0);_U0=(1<<30,1<<30,M,1<<30);_Cr={t:_U0 if t==18 else _EQ for t in rg(18,24)};_Er={18:(0x80839d01,0x20000,M,0),19:(0x80020,0x80000,M,0x80020),20:(0x3010000,0x3010000,M,0x3010000),21:_EQ,22:_U0,23:(1<<30,0,M,0)};_NF={18:10,19:2,20:3,21:0,22:1,23:1}
_LIN=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0));_KR=0;_fm6=lambda h:(FMW[h>>4]>>((h&15)<<4))&65535
def _ik():
 global _KR,_mx,BA,BE,CA,CE,DT,_KLA,_KLN,_KSD,_KSN,_KSO,_KA3,_KKP,_KRD,_KKH
 if _KR:return
 _KLA,_KLN,_KSD,_KSN,_KSO=_init_dfa(_DM);_KA3=[_qw(_DM,g<<2,c)for g in rg(64)for c in rg(32)];_KKP=[_k4v_m(_DM,_KA3[g*32])[0]for g in rg(64)];_KRD=[0]*1024;f=FIB_CTR>>22
 for d in rg(81):a,b,c,e=d%3,(d//3)%3,(d//9)%3,d//27;_KRD[(f+a-1+((b-1)<<1)+((c-1)<<2)+((e-1)<<6))&1023]+=1<<((a==1)+(b==1)+(c==1)+(e==1))
 _KKH=[h for h in rg(1024)if _fm6(h)];_mx=tuple((M_PUB[i]-K4_DL[i])&M for i in rg(16));BA,BE,_=traj(CV_PUB,_mx);CA,CE,_=traj(CV_PUB,M_PUB);DT=[(BA[t+4]^CA[t+4],BE[t+4]^CE[t+4])for t in rg(39)];_KR=1
_ft=lambda c,w:(lambda x,y:next((t for t in rg(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(traj(c,w),traj(c,k2(w)))
def _bv(xa,xe,w):
 A,E={r:xa[r+4]for r in rg(12,16)},{r:xe[r+4]for r in rg(12,16)}
 for i in rg(15,-1,-1):A[i-4]=(E[i]-A[i]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M;E[i-4]=(E[i]-A[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i]-w[i])&M
 return[A[-1],A[-2],A[-3],A[-4],E[-1],E[-2],E[-3],E[-4]],A
def _xd(w):w=[*w];w[1]=(W17PUB-s1(w[15])-w[10]-s0(w[2]))&M;w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M;c,_=_bv(BA,BE,w);a,e,_=traj(c,w,21);b,f,_=traj(c,k2(w),21);q=lambda t:(a[t]^b[t],e[t]^f[t])==DT[t-4];return int(q(22))*(1+int(q(23)))
def _mb(mk,D,T,dm=0):
 o,s=[],0
 while 1:
  if inF(s,D,T)and(not dm or((s>>12)&1==0 and(s>>23)&1 and(s>>27)&1 and((s>>1)^(s>>29))&1==0)):o.append(s)
  s=(s-mk)&mk
  if s==0:return o
def _tr(ED,l,fn):
 a,b=next(s<<7 for s in rg(3)if fn(0,s<<7)),0
 for i in rg(32):
  for x,c,d in ED[i][a]:
   if(d>>l)&1 and fn(i+1,c):b|=x<<i;a=c;break
 return b
def _dpb(fb,cs):
 L=(1<<len(cs))-1;V=[(n,m,h,j)for _,h,j,m,n in(_k4v_m(_DM,a)for a in cs)];PL=[[sum(((p[q]>>b)&1)<<l for l,p in en(V))for q in rg(4)]for b in rg(32)];F,ED=[[0]*384 for _ in rg(33)],[[()]*384 for _ in rg(32)]
 for c in S_(32):F[32][c]=L
 for i in rg(31,-1,-1):
  F1,g,K_,T_,A7,E1=F[i+1],F[i],*PL[i]
  for c in S_(i):
   e,f=0,[]
   for x in(0,1):
    for k in rg(_k4st_m(_DM,i,c,x,K_,T_,A7,E1,L,fb,_B,_KLA,_KLN)):
     o,d=_B[0][k],_B[1][k]&F1[_B[0][k]]
     if d:e|=d;f.append((x,o,d))
   g[c]=e;ED[i][c]=f
 return F,ED
_t1=lambda F,ED,l:_tr(ED,l,lambda r,st:(F[r][st]>>l)&1)
def _gp(h,g,one=0):
 k=(h,g,one)
 if k in _SC:return _SC[k]
 fb=(h<<22)|FIB_LO22
 if one and h==163:
  F,E=_dpb(fb,_KA3);f=F[0][0]|F[0][128]|F[0][256]
  for q in rg(64):
   sh=q*32;a=(f>>sh)&M
   if a:l=sh+(a&-a).bit_length()-1;_SC[(163,q,1)]=(_t1(F,E,l),_KA3[l])
  return _SC[k]
 cs=_KA3[g*32:g*32+32];F,E=_dpb(fb,cs)
 if one:a=F[0][0]|F[0][128]|F[0][256];l=(a&-a).bit_length()-1;_SC[k]=(_t1(F,E,l),cs[l])if a else None;return _SC[k]
 cc,cd=[],[]
 for l in rg(32):
  d=[[0]*384 for _ in rg(33)]
  for s in S_(32):d[32][s]=(F[32][s]>>l)&1
  for i in rg(31,-1,-1):
   for s in S_(i):
    if(F[i][s]>>l)&1:d[i][s]=sum(d[i+1][n]for _,n,p in E[i][s]if(p>>l)&1)
  cc.append(d[0][0]+d[0][128]+d[0][256]);cd.append(d)
 tg=sum(cc)
 if not tg:_SC[k]=(cs,0,None);return _SC[k]
 def sp(r_):
  u,l=[r_.randrange(tg)],0
  while u[0]>=cc[l]:u[0]-=cc[l];l+=1
  d=cd[l]
  def fn(r,s):
   c=d[r][s]
   if u[0]<c:return 1
   u[0]-=c;return 0
  return _tr(E,l,fn),cs[l]
 _SC[k]=(cs,tg,sp);return _SC[k]
class _St:pass
def _cp(s):n=_St();n.a,n.e,n.w,n.A,n.E,n.W=s.a[:],s.e[:],s.w[:],s.A[:],s.E[:],s.W[:];return n
_wd=lambda s,u:s1(s.W[u-2])-s1(s.w[u-2])+s.W[u-7]-s.w[u-7]+K4_DL[u-16]+s0(s.W[u-15])-s0(s.w[u-15])
_rc=lambda s,i,ax,ex,ay,ey,d:(lambda rx,ry:(-s.a[i-4]+S0(ax)+MAJ(ax,s.a[i-2],s.a[i-3]),rx,ry-rx+d,-s.A[i-4]+S0(ay)+MAJ(ay,s.A[i-2],s.A[i-3])))(s.a[i-4]+s.e[i-4]+S1(ex)+CH(ex,s.e[i-2],s.e[i-3]),s.A[i-4]+s.E[i-4]+S1(ey)+CH(ey,s.E[i-2],s.E[i-3]))
def _sc(s,t):i=t+4;d=_wd(s,t);a,e,b,c=_rc(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return a&M,(e+K[t])&M,b&M,(b+c-a)&M,d&M,c&M
def _sr(s,t,ex):a,b,c,_,d,e=_sc(s,t);i=t+4;s.e[i],s.w[t],s.a[i],s.E[i]=ex,(ex-b)&M,(ex+a)&M,(ex+c)&M;s.W[t],s.A[i]=(s.w[t]+d)&M,(s.E[i]+e)&M
def _dk(c,D):
 m,v,i,d=c;e=1
 for b in rg(32):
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
 if not(_ck(_Cr[t],ax,ay)and _ck(_Er[t],ex,ye)and _ck(_EQ,xw,yw)):return 0
 if t!=18:return 1
 g=lambda k,r,b:((ax if k==0 else ex)if r==18 else(s.a if k==0 else s.e)[r+4])>>b;return all(((g(a,b,c)^g(d,e,f))&1)==df for a,b,c,d,e,f,df in _LIN)
_l1=lambda s,t,ex,ax,ye,ay:(lambda d:0 if d else(lambda cx,_,de,cy:_dk(_Cr[t+1],(de+cy-cx)&M)and _dk(_Er[t+1],de&M))(*_rc(s,t+5,ax,ex,ay,ye,d)))(_wd(s,t+1)&M)
def _cd(s,t,nb,sw,r_):
 j,o,c,D,F,p=_sc(s,t)
 if F:return[]
 G,H,_,I=_Cr[t];J,K,_,L=_Er[t];h=t<23;m,r,d,f=sw.m,sw.bc,sw.S0,sw.S1;a,e,A,E=s.a,s.e,s.A,s.E;i=t+4;DE,CX,DA,NM,VE,N,MA,VA,O=map(r,(c,j,D,~J,K,L,G,H,I))
 if h:CD,CN,P,v,Q,w,x,y,z,B=map(r,(A[i-3]+E[i-3]-a[i-3]-e[i-3]+_wd(s,t+1),a[i-3]-A[i-3],e[i-1],e[i-2],E[i-1],E[i-2],a[i-1],a[i-2],A[i-1],A[i-2]))
 n=[]
 for _ in rg(nb):
  b=(sw.rnd(r_)&NM)|VE;k=(b+DE)&m;g=(b+CX)&m;l=(g+DA)&m;u=(b^k^N)|((g&MA)^VA)|(g^l^O)
  if h:R=(CD+f(k)+(w^(k&(Q^w)))+sw.neg(f(b)+(v^(b&(P^v)))))&m;u|=(R+d(l)+((l&(z|B))|(z&B))+sw.neg(d(g)+((g&(x|y))|(x&y)))+CN)&m
  n+=[sw.get(b,q)for q in sw.zero(u)]
 C=0 if t>=22 else(s.W[t-5]-s.w[t-5]+K4_DL[t-14]+s0(s.W[t-13])-s0(s.w[t-13]))&M;return[b for b in n if not C and _rk(s,t,(b-o)&M,b,(b+j)&M,(b-o)&M,(b+c)&M,(b+c+p)&M)and(not h or _l1(s,t,b,(b+j)&M,(b+c)&M,(b+c+p)&M))]
def _s0(w12=None):
 s=_St();s.a,s.e,s.A,s.E=[[0]*43 for _ in rg(4)];c=[*_mx]
 if w12 is not None:c[12:16]=[*w12]
 s.w,s.W=c+[0]*23,[(a+b)&M for a,b in zip(c,K4_DL)]+[0]*23;s.a[15:20],s.e[15:20],s.A[15:20],s.E[15:20]=BA[15:20],BE[15:20],CA[15:20],CE[15:20]
 for t in(16,17):_sr(s,t,PIN[t])
 return s
_SM={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)}
def _smc(r_,w12=None,np_=100):
 a,c,SW=[_s0(w12)]*np_,0.0,{}
 for t in rg(18,24):
  L,d=_SM[t];g=SW.setdefault(L,Sw(L));b=[(i<<32)|h for i,p in en(a)for h in _cd(p,t,d,g,r_)]
  if not b:return None,None
  c+=math.log2(len(b)/(np_*d*L))-_NF[t];P2=[]
  for _ in rg(np_):e=b[r_.randrange(len(b))];f=_cp(a[e>>32]);_sr(f,t,e&M);P2.append(f)
  a=P2
 return a,c
def _fin(s,sw,x8,x9):
 m,i,n,o,p,r=sw.m,sw.bc,sw.S0,sw.S1,sw.s0,sw.s1
 if not hasattr(sw,"kp"):sw.kp=(i(D8),i(D9),[*map(i,K)])
 z,A,B=sw.kp;j,l=[*map(i,s.w[:24])]+[0]*15,[*map(i,s.W[:24])]+[0]*15;j[8],j[9],l[8],l[9]=x8,x9,(x8+z)&m,(x9+A)&m;u,v=[*map(i,s.a[27:23:-1]+s.e[27:23:-1])],[*map(i,s.A[27:23:-1]+s.E[27:23:-1])]
 for t in rg(24,39):
  for w in(j,l):w[t]=(r(w[t-2])+w[t-7]+p(w[t-15])+w[t-16])&m
  k=B[t]
  for q,C in((u,j[t]),(v,l[t])):a,b,c,d,e,f,g,h=q;y=h+o(e)+(g^(e&(f^g)))+k+C;D=n(a)+((a&(b|c))|(b&c));q[:]=[(y+D)&m,a,b,c,(d+y)&m,e,f,g]
 x=0
 for a,b in zip(u,v):x|=a^b
 return sw.zero(x)
def _vs(s,w8,w9):
 a=s.w[:];a[8],a[9]=w8,w9
 for t in rg(23,15,-1):a[t-16]=(a[t]-s1(a[t-2])-a[t-7]-s0(a[t-15]))&M
 w=a[:16];b,A=_bv(s.a,s.e,w);return _c39_w(b,w)==_c39_w(b,k2(w)),(A[0]&1)*2+(w[1]&1),b,w,(A[0],A[1],A[2],A[3])
_orc=lambda sd:(lambda r:lambda:sum(gb(r)<<(32*k)for k in rg(8)))(R_(sd))
def _pa(cv,sd,a20=1):
 k=R_(sd);p=[(163,g)for g in rg(64)]+([(h,K4_GI[(_fm6(h)&-_fm6(h)).bit_length()-1])for h in _KKH]if a20 else[])
 for e,l in p:
  m=(e<<22)|FIB_LO22;c,j=_gp(e,l,1);assert _h4(c,j,m)==1
  a,b=gb(k)&~1,gb(k);W0=kw(cv,a,b,c,j);q=(a+consts(cv)[1])&M;n=(cv[2]+b-S0(a)-MAJ(a,cv[0],cv[1]))&M
  r=(-S0(b)-MAJ(b,a,cv[0])-cv[5]-S1(n)-CH(n,q,cv[4])-K[2])&M;f=(_KKP[l]+W17PUB+c-s0((c+r)&M))&M;d=[*cv];d[6]=(cv[6]+W0[1]-f)&M;i=kw(d,a,b,c,j);o=(C9_BASE+m-b)&M
  assert i[1]==f and expand_w17_m(_DM,i)==W17PUB and i[9]==o;A=Attack(1<<16,_orc(1),1,1,0);A.cv_w=d;A.cw,A.eb,A.c0,A.c1,A.c4,A.c5=consts(d);A.k4q(a,b,f,o,_fm6(e));assert A.st[5]>=1
 return 64,20 if a20 else 0
_KEN=(17938368,26907552,17938368,17938368,27548208,10250496,19483264,39729824,59634832,39984256,39642704,62955816,27731328,10277632,21318560,32017936,21572992,21231440,33904384,15657312);_GW={}
def _dfg(r_):
 m=[_KRD[h]*e for h,e in zip(_KKH,_KEN)];u=r_.randrange(sum(m));k=0
 while u>=m[k]:u-=m[k];k+=1
 a=_KKH[k]
 if a not in _GW:
  f=_ac(_fm6(a));o=[_KA3[g*32+c]for g in f for c in rg(32)];F,ED=_dpb((a<<22)|FIB_LO22,o);v=F[0][0]|F[0][128]|F[0][256];b=[]
  for j in rg(len(f)):
   r=0
   for l in rg(j*32,j*32+32):
    if(v>>l)&1:
     d=[0]*384
     for s in S_(32):d[s]=(F[32][s]>>l)&1
     for i in rg(31,-1,-1):
      t=[0]*384
      for s in S_(i):
       if(F[i][s]>>l)&1:t[s]=sum(d[n]for _,n,p in ED[i][s]if(p>>l)&1)
      d=t
     r+=d[0]+d[128]+d[256]
   b.append(r)
  assert sum(b)==_KEN[k];_GW[a]=(f,b)
 f,b=_GW[a];u=r_.randrange(_KEN[k]);j=0
 while u>=b[j]:u-=b[j];j+=1
 q=f[j];o,_,w=_gp(a,q);return a,q,o,w
_rw=lambda i,o=None:{"trial":i,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o else{})}
_tk=lambda cv,W:(lambda a,b:int(a[0][16:20]==BA[16:20]and a[1][16:20]==BE[16:20]and b[0][16:20]==CA[16:20]and b[1][16:20]==CE[16:20]))(traj(cv,W,16),traj(cv,k2(W),16))
def _run_tr(req):
 _ik();s=int(_c39_w(CV_PUB,_mx)==_c39_w(CV_PUB,M_PUB))
 e=Mach();y=stage1_sfs_search(e,CV_PUB,[*_mx],[0]*16,1);f=e.ob+e.oc+e.ov;g=Mach();v=stage2_t124_search(g,T124_A,T124_E,T124_W,1,1,1);p=g.ob+g.oc+g.ov
 assert s==y==1 and e.oh==2 and f<=1024 and v==2048 and g.oh==0 and _K4_BUILD_OH==0 and(K4_NG,K4_NC,K4_BLKS,K4_UPREF,K4_EPREF,K4_KEPT)==(64,2048,34,8320,12928,20)and K4_SETUP<=K4_SETUP_PRICED and K4_MEM<=(1<<20)
 w=h=j=0;x=(163<<22)|FIB_LO22;b,u=0x12345678,0x9abcdef1;k=_a1(CV_PUB,b,u)
 for m in rg(64):n,o=_gp(163,m,1);w+=_h4(n,o,x);W=kw(CV_PUB,b,k,n,o);h+=W[9]==((C9_BASE+x-k)&M);j+=_tk(CV_PUB,W)
 z,A=_pa(CV_PUB,7);a=[]
 for t in req["trials"]:
  i=t["trial"];d=R_(int(t["seed"][:16],16));c=None
  if i==0:c=dict(sfs_collision=s,stage1_ops=f,stage2_ops=p,stage2_cnt=v,groups=K4_NG,classes=K4_NC,blocks=K4_BLKS,unique_pref=K4_UPREF,kept_fibs=K4_KEPT,k4_mem_bytes=K4_MEM,k4_setup=K4_SETUP,sample_valid=w,sample_w9_ok=h,sample_trail=j,planted_64=z,planted_20fib=A)
  elif i<12:
   q=_KKH[d.randrange(20)];m=d.choice(_ac(_fm6(q)));n,o=_gp(q,m)[2](d);l=r8(d);b,u=gb(d)&~1,gb(d)|1;k=_a1(l,b,u);W=kw(l,b,k,n,o);r=consts(l);CA1=(l[6]+K[1]-r[0])&M;B=(_fs(b,r)-_fs(u,r))&M
   c=dict(hi=q,group=m,transplant_ok=_tk(l,W),w1_ok=int(W[1]==u),w9_diff_cancel=int((((T124_C9-CA1)-b-s0(u))&M)==(((C9_BASE+((FIB_CTR+B)&M))-k)&M)))
  a.append(_rw(i,c))
 return a
def _dc(A):d=set();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.cu0,A.cu1,A.cu2,A.cu3)))),o(a,b))[1];return d
_ct=lambda m:(m.ob,m.oc,m.ov,m.oh)
def _run_ws(req):
 _ik();B=(1<<50,)*4;rw=[]
 for t in req["trials"]:
  i=t["trial"];s=int(t["seed"][:16],16);o=None
  if i<=1:
   w=1<<(18+i);A=Attack(w,_orc(s),1,1,0,B,_DM);S=[];D=_dc(A)
   if i:
    co,eo,rm=A.cap,A.k4_eval,[0]*4
    def cp(R,k=""):
     x=co(R,k);c=_ct(A.m)
     for j in rg(4):rm[j]=max(rm[j],c[j]+R[j])
     return x
    A.cap=cp;A.k4_eval=lambda a0,a1,u,w9,m6:(lambda x:(S.append((a0,u,tuple(rm))),x)[1])(eo(a0,a1,u,w9,m6))
   A.run_window();st,m=A.st,A.m;o=dict(distinct_claws=len(D),passed_f9=st[0],kept_f9=st[1],k4_lanes=st[3],k4_surv=st[4],k4_w17=st[6],ob=m.ob,oc=m.oc,ov=m.ov,oh=m.oh,gates=m.gates())
   if i==0:
    O=Attack(w,_orc(s),1,0,0,B,_DM);DO=_dc(O);O.run_window();assert(DO,O.st[0],O.st[1])==(D,st[0],st[1])
    _,_,_,ct_,dv_=k4_drive(_orc(s),1,1<<14,B);assert dv_<=K4_INIT_PRICED+2*K4_DRV and all(v>0 for v in ct_);p6,_=_pa(A.cv_w,s,0);assert p6==64;o.update(off_inv_ok=1,drive_ok=1,drive_oc=dv_,planted_64=p6)
   else:
    W=tuple(max(S[len(S)//2][2][k]if S else 0,A.ws_ops[k]+(200000 if k<3 else 10))for k in rg(4));C=Attack(w,_orc(s),0,1,0,W,_DM);CL=[];co_=C.k4_eval
    C.k4_eval=lambda a0,a1,u,w9,m6,o=co_,q=CL:(q.append((a0,u)),o(a0,a1,u,w9,m6))[1];C.run_window()
    assert all(v<=W[k]for k,v in en(_ct(C.m)))and CL==[(a,u)for a,u,p in S if all(p[k]<=W[k]for k in rg(4))];o.update(stamp_claws=len(S),stamp_kept=len(CL),stamp_ok=1)
  elif i==2:r=R_(s);o=dict(f8_n=256,f8_hits=sum(inF(kw(r8(r),gb(r)&~1,gb(r),*q(r))[8],D8,T8)for _ in rg(2)for q in(_dfg(r)[3],)for _ in rg(128)))
  elif i==3:
   r=R_(s);_,g,_,q=_dfg(r);kp=_KKP[g];w0=gb(r);gs,sa,co=set(),set(),0
   while len(sa)<512:
    a2=q(r)[0]
    if a2 not in sa:sa.add(a2);g=(s0((a2+w0)&M)-a2-kp)&M;co+=g in gs;gs.add(g)
   o=dict(eqg_n=512,eqg_uniq=len(gs),eqg_co=co)
  rw.append(_rw(i,o))
 return rw
def _run_mate(req):
 _ik();e=req["experiment_id"];p8,p9d,p9a=_mb(M8,D8,T8),_mb(M9,D9,T9,1),_mb(M9,D9,T9,0);sw=Sw(2048);n8,n9=sw.bc(~M8),sw.bc(~M9);pk=lambda v:ib(sp_("<2048Q",*v),"little")
 s0_=req["trials"][0]["seed"];Pk,l2=_smc(R_(f"{e}|smc|{s0_}"),T124_W);assert Pk is not None;gr=R_(f"{e}|grp|{s0_}");hi,gi,cs,sp=_dfg(gr);h2,g2,_,sp2=_dfg(gr);fb=(hi<<22)|FIB_LO22
 def arm(tg,p9,km):
  r=R_(f"{e}|{tg}|{s0_}");j=k=m=n=o=0;p=hashlib.sha256();q=[]
  for b in rg(100):
   a=_cp(Pk[b])
   if km:g,h=sp(r);v=kw([0]*8,0,0,g,h);a.w[10:12]=v[10:12];a.W[10:12]=[(v[10]+D10)&M,(v[11]+D11)&M]
   else:a.w[12:16]=_mx[12:16];a.W[12:16]=M_PUB[12:16]
   s=pk(r.choices(p8,k=2048))|(sw.rnd(r)&n8);t=pk(r.choices(p9,k=2048))|(sw.rnd(r)&n9)
   for l in _fin(a,sw,s,t):
    x,y,c,f,A4=_vs(a,sw.get(s,l),sw.get(t,l));assert x;j+=1;k+=y==1;p.update(sp_("<24I",*(c+f)))
    if km:
     assert A4[2]==g and A4[3]==h and kw(c,*A4)==f and _ft(c,f)==39;q.append(c)
     for i in cs:
      if i!=h and _h4(g,i,fb):
       m+=1;u=kw(c,A4[0],A4[1],g,i)
       if inF(u[8],D8,T8):
        n+=1;d=_ft(c,u);assert d>=18
        if d>19:w=(i-h)&M;assert((s0((f[3]+w)&M)-s0(f[3])-w)&M)!=0;o+=1
  return j,k,m,n,o,ib(p.digest()[:6],"big"),q
 hk,c1k,mt,m8,t9,dgk,hc=arm("k",p9d,1);xc=[0]*4
 for hi_,cv in en(hc):
  for am in(0,1):
   r=R_(f"{e}|xc|{s0_}|{hi_}|{am}");uc=r8(r)if am else cv
   for _ in rg(32):b2,b3=sp2(r);W9=r.choice(p9d)|(gb(r)&~M9);a1=(kw(cv,0,0,b2,b3)[9]-W9)&M;W8=r.choice(p8)|(gb(r)&~M8);k8=kw(cv,0,a1,b2,b3)[8];d=_xd(kw(uc,(k8-((W8&~1)|(k8&1)))&M,a1,b2,b3));xc[am]+=d>0;xc[am+2]+=d>1
 lt=lambda h:{"log2_tail":round(l2+math.log2(h/204800),6)}if h else{};l2r=round(l2,6)
 o0=dict(hi=hi,group=gi,hits=hk,cls01=c1k,mates=mt,mates_f8=m8,through19=t9,xc_n=32*len(hc),xa18=xc[0],xu18=xc[1],xa20=xc[2],xu20=xc[3],l2=l2r,digest48=dgk,**lt(hk))
 hp,c1p,_,_,_,dgp,_=arm("p",p9a,0);o1=dict(xc_hi=h2,xc_group=g2,hits=hp,cls01=c1p,l2=l2r,digest48=dgp,**lt(hp))
 return[_rw(t["trial"],o0 if t["trial"]==0 else o1 if t["trial"]==1 else None)for t in req["trials"]]
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"]
 rows=_run_tr(req)if eid=="r39-transplant-claw" else _run_ws(req)if eid=="r39k4-window-small" else _run_mate(req)if eid.startswith("r39-mate-")else None
 if rows is None:raise SystemExit(f"unknown experiment id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
