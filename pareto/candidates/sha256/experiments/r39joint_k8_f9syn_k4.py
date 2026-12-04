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
def _c39_w(cv,w16):
 w=[0]*39;i=0
 while i<16:w[i]=w16[i];i+=1
 while i<39:u,v=w[i-15],w[i-2];w[i]=(w[i-16]+(((u>>7)|(u<<25))^((u>>18)|(u<<14))^(u>>3))+w[i-7]+(((v>>17)|(v<<15))^((v>>19)|(v<<13))^(v>>10)))&M;i+=1
 a,b,c,d,e,f,g,h=cv;r=0
 while r<39:t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g&M))+K[r]+w[r])&M;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;r+=1
 return[(a+cv[0])&M,(b+cv[1])&M,(c+cv[2])&M,(d+cv[3])&M,(e+cv[4])&M,(f+cv[5])&M,(g+cv[6])&M,(h+cv[7])&M]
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
 def xa(s,u,v,w):s.ob+=2;return(u&v)^w
 def ax(s,u,v,w):s.ob+=2;return u&(v^w)
 def mj(s,u,v,c):s.ob+=4;return((u^v)&(v^c))^v
 def mq(s,s_,d,u,v,c):s.ob+=11;z=s._z;p=v^(z&(u^v));q=d^(z&((s_^d)^ONES));t=p^q;return t^c,((t&(q^c))^q)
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
_CA=(2,9,15,3,10,16);_CB=(13,26,19,14,27,20);_CC=(7,7,7,6,6,6)
def _k4v_m(m,a3):
 L,a_,s_=m.ld,m.a3,m.s3;e1=a_(a3,K4_C11);t6=s_(K4_CA10,m.MJ(L(T124_A,1),L(T124_A,0),a3))
 c7=s_(s_(s_(s_(a_(S1_W3,L(T124_E,2)),L(T124_A,2)),m.S1(L(T124_E,1))),m.CH(L(T124_E,1),L(T124_E,0),e1)),L(K,10));return s_(t6,c7),a3,e1,t6,s_(s_(c7,S1_W3),t6)
def _k4st_m(m,i,sd,x,K_,T_,A7,E1,L_,fb,B_):
 a,r,X,A,B,L,S,z,N,T,E,I=m.a,m.r,m.x,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jeq,m.ic;vr,vl,fl,fr=m.vsr,m.vsl,m.fsl,m.fsr;on,op,cp,ps,bs,np,nb,vs=B_
 s=fr(sd,7);v=a(sd,127);cy=a(v,1);bw=a(fr(v,1),1);b0=a(fr(v,2),1);g=B(s,1);lo=A(fl(s,7),fl(i,2));li=A(fl(s,5),A(s,i));ln=L(_LN,li);no=A(lo,4);l2=L(_LN,I(li));k=0
 while T(k,ln):S(cp,L(_LA,A(lo,k)),a(vr(v,A(3,k)),1));k=I(k)
 mx=L_ if N(x)else 0;Y=X(T_,L_)if N(X(x,cy))else T_;mj=r(A7,mx)if N(a(vr(L(T124_A,0),i),1))else a(A7,mx);ch=E1 if N(a(vr(L(T124_E,0),i),1))else Y
 ok=X(X(L_,mj),X(ch,L_ if N(X(bw,a(vr(fb,i),1)))else 0));W=X(K_,L_)if N(X(x,b0))else K_;k=0
 while T(k,ln):
  j=L(_LA,A(lo,k))
  if E(L(_CB,j),i):c=L(cp,j);w1=X(1,c)if T(j,2)else(c if E(j,2)else(X(c,g)if T(j,5)else X(1,X(c,g))));ok=a(ok,W if N(w1)else X(L_,W))
  k=I(k)
 if E(i,30):ok=a(ok,a(X(L_,W)if N(s)else W,X(X(L_,Y),E1)))
 if E(i,31)and N(s):ok=a(ok,W if N(g)else X(L_,W))
 if z(ok):return 0
 v0=L_ if N(a(x,cy))else(T_ if N(r(x,cy))else 0);lm=X(L_,mj);v1=r(a(lm,ch),a(X(lm,ch),L_ if N(bw)else 0));v2=L_ if N(a(x,b0))else(X(L_,K_)if N(r(x,b0))else 0);nj=7;k=0
 while T(k,l2):
  j=L(_LA,A(no,k))
  if E(L(_CA,j),i):nj=j
  k=I(k)
 S(vs,0,v0);S(vs,1,v1);S(vs,2,v2);nv=3
 if T(nj,6):S(vs,3,W);nv=4
 S(ps,0,ok);S(bs,0,0);nn=1;t=0
 while T(t,nv):
  vt=L(vs,t);nt=X(L_,vt);c_=q=0;bt=vl(1,t)
  while T(q,nn):
   p_=L(ps,q);b_=L(bs,q);q1=a(p_,vt);q0=a(p_,nt)
   if N(q1):S(np,c_,q1);S(nb,c_,r(b_,bt));c_=I(c_)
   if N(q0):S(np,c_,q0);S(nb,c_,b_);c_=I(c_)
   q=I(q)
  ps,np=np,ps;bs,nb=nb,bs;nn=c_;t=I(t)
 q=0
 while T(q,nn):
  b_=L(bs,q)
  if T(nj,6):S(cp,nj,fr(b_,3))
  u=a(b_,7);k=0
  while T(k,l2):u=r(u,vl(L(cp,L(_LA,A(no,k))),A(3,k)));k=I(k)
  S(on,q,r(fl(s,7),u));S(op,q,L(ps,q));q=I(q)
 return nn
def _mk_pl(m,ua,o,ia,sh,nl,nb,pl):
 a,r,A,L,S,T,N,I,vl,vr,fl=m.a,m.r,m.ad,m.ld,m.st,m.jlt,m.jnz,m.ic,m.vsl,m.vsr,m.fsl;_zf(m,pl,fl(nb,2));l=0
 while T(l,nl):
  ix=A(o,l)if ia is None else L(ia,l);bl=vl(1,l);q=0
  while T(q,4):
   u=L(L(ua,q),ix);b=0
   while T(b,nb):
    if N(a(vr(u,A(sh,b)),1)):bo=A(fl(b,2),q);S(pl,bo,r(L(pl,bo),bl))
    b=I(b)
   q=I(q)
  l=I(l)
def _init_setup():
 m=Mach();a,r,X,A,B,L,S,z,N,T,G,E,I=m.a,m.r,m.x,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jge,m.jeq,m.ic;vl,vr,fl,fr,a_,s_=m.vsl,m.vsr,m.fsl,m.fsr,m.a3,m.s3;M22,M1,M2=0x3FFFFF,0x1FC00000,0xE0000000
 global C9_BASE,T124_C9,K4_C11,K4_CA10,K4_W11C,S1_W2,S1_W3,W9C,_LA,_LN,_SD,_SN,_SO,K4_Q_KAP,K4_Q_A3,K4_LW,K4_GI,K4_BO,K4_PL,K4_LM,MD1,TD2,FIB_EN,FIB_MASK,FMW,K4_QW,REACH_DIST,KEPT_HIS,RI,CL16,FS,TM,TH,VM,L3,K4_NG,K4_NC,K4_BLKS,K4_UPREF,K4_EPREF,_K4_BUILD_OPS
 RI=[0]*NB;j=0
 while T(j,8):
  w=l=0
  while T(l,256):
   if N(a(vr(l,j),1)):w=r(w,vl(1,l))
   l=I(l)
  S(RI,j,w);j=I(j)
 CL16=k=0
 while T(k,16):t=vl(1,k);s=B(t,fr(t,7));CL16=r(CL16,vl(k,a(A(s,fl(s,2)),255)));k=I(k)
 FS=[0]*128;i=v=0
 while T(i,128):S(FS,i,v);v=a(A(v,21),127);i=I(i)
 TM=TH=VM=k=h=0
 while T(k,6):TM=r(TM,vl(1023,A(h,31)));TH=r(TH,vl(1,A(h,41)));VM=r(VM,vl(1,A(h,40)));h=A(h,42);k=I(k)
 L3=r(r(fl(1,41),fl(1,83)),fl(1,125));a0,a1,a2,a3=L(T124_A,0),L(T124_A,1),L(T124_A,2),L(T124_A,3);e0,e1,e2,e3=L(T124_E,0),L(T124_E,1),L(T124_E,2),L(T124_E,3)
 t0=s_(a1,m.S0(a0));t1=s_(s_(s_(e1,a1),m.S1(e0)),L(K,9));C9_BASE=s_(t1,t0);T124_C9=a_(C9_BASE,FIB_CTR);K4_C11=s_(s_(a3,m.S0(a2)),m.MJ(a2,a1,a0));K4_CA10=s_(a2,m.S0(a1))
 K4_W11C=s_(s_(s_(s_(s_(e3,a3),K4_C11),m.S1(e2)),m.CH(e2,e1,e0)),L(K,11));S1_W2=m.s1(L(T124_W,2));S1_W3=m.s1(L(T124_W,3));W9C=[a0,t0,K4_CA10,K4_C11,a(a1,a0),X(a1,a0),t1,e0,X(e0,M)]
 _LA=[0]*396;_LN=[0]*99;s=0
 while T(s,3):
  i=0
  while T(i,33):
   c=j=0
   while T(j,6):
    if N(a(vr(L(_CC,j),s),1))and T(L(_CA,j),i)and G(L(_CB,j),i):S(_LA,A(fl(s,7),A(fl(i,2),c)),j);c=I(c)
    j=I(j)
   S(_LN,A(fl(s,5),A(s,i)),c);i=I(i)
  s=I(s)
 _SD=[0]*4096;_SN=[0]*33;_SO=[0]*33;o=i=0
 while T(i,33):
  S(_SO,i,o);c=s=0
  while T(s,3):
   u=vl(8,L(_LN,A(fl(s,5),A(s,i))));v=0
   while T(v,u):S(_SD,A(o,c),r(fl(s,7),v));c=I(c);v=I(v)
   s=I(s)
  S(_SN,i,c);o=A(o,c);i=I(i)
 fl_=[0]*4;nf=0;bk=[0]*2048;bn_=[0]*4;u=0
 while 1:
  v=s_(r(E11_BASE,u),K4_C11)
  if m.iF(s_(K4_W11C,v),D11,T11):kp,v3,_,_,_=_k4v_m(m,v);fi,nf=_ui(m,fl_,nf,a(kp,M22));c=L(bn_,fi);S(bk,A(fl(fi,9),c),r(fl(kp,32),v3));S(bn_,fi,I(c))
  u=a(B(u,K4_CUBE),K4_CUBE)
  if z(u):break
 of=[0]*4;k=0
 while T(k,4):S(of,k,r(fl(L(fl_,k),2),k));k=I(k)
 _isort(m,of,4);FL2=[0]*4;od=[0]*4;k=0
 while T(k,4):v=L(of,k);S(FL2,k,fr(v,2));S(od,k,a(v,3));k=I(k)
 ak=[0]*2048;aa=[0]*2048;ae=[0]*2048;at=[0]*2048;av=[0]*2048;ua=(av,at,aa,ae);tp=[0]*512;fm=[0]*4096;pl=[0]*88;Fc=[0]*384;Fn=[0]*384;eh=[0]*6912;ex=[0]*2048;es=[0]*2048;ep=[0]*2048
 on=[0]*16;op=[0]*16;B_=(on,op,[0]*6,[0]*16,[0]*16,[0]*16,[0]*16,[0]*4);sb=[0]*24;sf=[0]*24;sn=[0]*24;ss=[0]*5760;sm=[0]*5760;n0=[0]*768;l0=[0]*576;fi=0
 while T(fi,4):
  ba=fl(L(od,fi),9);j=0
  while T(j,512):S(tp,j,L(bk,A(ba,j)));j=I(j)
  _isort(m,tp,512);ob=fl(fi,9);j=0
  while T(j,512):kp,v3,v1,v6,v0=_k4v_m(m,a(L(tp,j),M));ix=A(ob,j);S(ak,ix,kp);S(aa,ix,v3);S(ae,ix,v1);S(at,ix,v6);S(av,ix,v0);j=I(j)
  hf=0
  while T(hf,2):
   _mk_pl(m,ua,A(ob,fl(hf,8)),None,0,256,22,pl);_zf(m,Fn,384);_zf(m,eh,6912);ec=1;o2=L(_SO,22);s2=L(_SN,22);q=0
   while T(q,s2):S(Fn,L(_SD,A(o2,q)),ONES);q=I(q)
   i=21
   while T(i,22):
    _zf(m,Fc,384);bo=fl(i,2);K_,T_,A7,E1=L(pl,bo),L(pl,I(bo)),L(pl,A(bo,2)),L(pl,A(bo,3));oi=L(_SO,i);ni=L(_SN,i);rc=T(i,18);q=0
    while T(q,ni):
     sd=L(_SD,A(oi,q));w=h0=h1=x_=0
     while T(x_,2):
      nc=_k4st_m(m,i,sd,x_,K_,T_,A7,E1,ONES,FIB_CTR,B_);t=0
      while T(t,nc):
       ns=L(on,t);qv=a(L(op,t),L(Fn,ns))
       if N(qv):
        w=r(w,qv)
        if rc:
         S(es,ec,ns);S(ep,ec,qv)
         if z(x_):S(ex,ec,h0);h0=ec
         else:S(ex,ec,h1);h1=ec
         ec=I(ec)
       t=I(t)
      x_=I(x_)
     if N(w):
      S(Fc,sd,w)
      if rc:S(eh,A(A(fl(i,8),fl(i,7)),sd),r(h0,fl(h1,16)))
     q=I(q)
    q=0
    while T(q,384):S(Fn,q,L(Fc,q));q=I(q)
    i=B(i,1)
   sc=s=0
   while T(s,3):
    sd=fl(s,7);v0=L(Fn,sd)
    if N(v0):S(ss,sc,sd);S(sm,sc,v0);sc=I(sc)
    s=I(s)
   sp=0;fo=fl(fi,10)
   if N(sc):S(sb,0,0);S(sf,0,0);S(sn,0,sc);sp=1
   c_=[0]*2
   while N(sp):
    sp=B(sp,1);bi=L(sb,sp);pf=L(sf,sp);cn=L(sn,sp)
    if E(bi,18):ix=A(fo,fr(pf,8));S(fm,ix,r(L(fm,ix),vl(1,a(pf,255))));continue
    so=A(fl(sp,8),fl(sp,5));eo=A(fl(bi,8),fl(bi,7));S(c_,0,0);S(c_,1,0);q=0
    while T(q,cn):
     sd=L(ss,A(so,q));mk=L(sm,A(so,q));e_=L(eh,A(eo,sd));b_=0
     while T(b_,2):
      pe=a(e_,65535)if z(b_)else fr(e_,16);n_o=A(fl(b_,8),fl(b_,7));l_o=A(fl(b_,8),fl(b_,5));cc=L(c_,b_)
      while N(pe):
       qv=a(mk,L(ep,pe))
       if N(qv):
        ns=L(es,pe);nx=A(n_o,ns);pv=L(n0,nx)
        if z(pv):S(l0,A(l_o,cc),ns);cc=I(cc)
        S(n0,nx,r(pv,qv))
       pe=L(ex,pe)
      S(c_,b_,cc);b_=I(b_)
     q=I(q)
    b_=1
    while T(b_,2):
     cc=L(c_,b_)
     if N(cc):
      do=A(fl(sp,8),fl(sp,5));n_o=A(fl(b_,8),fl(b_,7));l_o=A(fl(b_,8),fl(b_,5));q=0
      while T(q,cc):ns=L(l0,A(l_o,q));nx=A(n_o,ns);S(ss,A(do,q),ns);S(sm,A(do,q),L(n0,nx));S(n0,nx,0);q=I(q)
      S(sb,sp,I(bi));S(sf,sp,r(pf,vl(1,bi))if N(b_)else pf);S(sn,sp,cc);sp=I(sp)
     b_=B(b_,1)
   hf=I(hf)
  fi=I(fi)
 gk=[0]*64;ng=i=0
 while T(i,2048):_,ng=_ui(m,gk,ng,L(ak,i));i=A(i,32)
 _isort(m,gk,64);K4_Q_KAP=gk;K4_Q_A3=[0]*2048;K4_QW=[0]*256;MD1=[0]*4;TD2=[0]*4;nm=nt=gi=0
 while T(gi,64):kv=L(gk,gi);_,nm=_ui(m,MD1,nm,a(kv,M1));_,nt=_ui(m,TD2,nt,a(kv,M2));gi=I(gi)
 _isort(m,MD1,4);_isort(m,TD2,4);K4_GI=[0]*64;gb_=[0]*2048;gi=0
 while T(gi,64):
  kv=L(gk,gi);fi=d1=d2=k=0
  while T(k,4):
   if E(L(FL2,k),a(kv,M22)):fi=k
   if E(L(MD1,k),a(kv,M1)):d1=k
   if E(L(TD2,k),a(kv,M2)):d2=k
   k=I(k)
  dg=r(fl(d1,2),d2);S(K4_GI,A(fl(fi,4),dg),gi);c=i=0
  while T(i,2048):
   if E(L(ak,i),kv):v3=L(aa,i);S(K4_Q_A3,A(fl(gi,5),c),v3);S(gb_,i,dg);wi=r(fl(gi,2),fr(c,3));S(K4_QW,wi,r(L(K4_QW,wi),vl(v3,fl(a(c,7),5))));c=I(c)
   i=I(i)
  gi=I(gi)
 K4_LW=[a_(L(FL2,0),W17PUB),a_(L(FL2,2),W17PUB),a_(L(FL2,1),W17PUB),a_(L(FL2,3),W17PUB)]
 K4_BO=[0]*7;K4_PL=[0]*612;K4_LM=[0]*34;tm=(65535,0xFF00FF,0xF0F0F0F,0x33333333,0x55555555);ts=(16,8,4,2,1);vx=[0]*6144;W=[0]*32;bn=up=ep_=sg=pi=0
 while T(pi,2):
  oa=fl(pi,10);ob=fl(A(pi,2),10);tg=0
  while T(tg,3):
   nv=wi=0
   while T(wi,1024):
    wa=L(fm,A(oa,wi));wb=L(fm,A(ob,wi));w=a(wa,wb)if z(tg)else(a(wa,m.n(wb))if E(tg,1)else a(wb,m.n(wa)))
    while N(w):lo,bi=_flk(m,w,7);S(vx,nv,r(fl(wi,8),bi));nv=I(nv);w=X(w,lo)
    wi=I(wi)
   up=A(up,nv);ep_=A(ep_,fl(nv,1)if z(tg)else nv);ix=0
   while T(ix,nv):
    _zf(m,W,32);rm=B(nv,ix);nl=256 if G(rm,256)else rm;j=0
    while T(j,nl):wi=a(j,31);S(W,wi,r(L(W,wi),vl(L(vx,A(ix,j)),fl(fr(j,5),5))));j=I(j)
    ti=0
    while T(ti,5):
     s_=L(ts,ti);mk=_r256(m,L(tm,ti));q=0
     while T(q,16):s1=B(s_,1);rv=r(fl(a(q,m.n(s1)),1),a(q,s1));r2=A(rv,s_);a0_=L(W,rv);b0_=L(W,r2);t_=a(X(vr(a0_,s_),b0_),mk);S(W,r2,X(b0_,t_));S(W,rv,X(a0_,vl(t_,s_)));q=I(q)
     ti=I(ti)
    bo=A(fl(bn,4),fl(bn,1));j=0
    while T(j,18):S(K4_PL,A(bo,j),L(W,j));j=I(j)
    S(K4_LM,bn,ONES if E(nl,256)else B(vl(1,nl),1));bn=I(bn);ix=A(ix,256)
   sg=I(sg);S(K4_BO,sg,bn);tg=I(tg)
  pi=I(pi)
 lk_=[0]*32;hk_=[0]*64;ls=[0]*32;hs=[0]*64;nl=nh=i=0;li_=[0]*2048;hi_=[0]*2048;hb=[0]*64
 while T(i,2048):
  v0,v6,v3,v1=L(av,i),L(at,i),L(aa,i),L(ae,i)
  li,nl=_ui(m,lk_,nl,r(r(a(v0,M22),fl(a(v6,M22),22)),r(fl(a(v3,M22),44),fl(a(v1,M22),66))))
  hi,nh=_ui(m,hk_,nh,r(r(fr(v0,22),fl(fr(v6,22),10)),r(fl(fr(v3,22),20),fl(fr(v1,22),30))));S(ls,li,i);S(hs,hi,i);S(li_,i,li);S(hi_,i,hi);S(hb,hi,L(gb_,i));i=I(i)
 _mk_pl(m,ua,0,ls,0,nl,22,pl);ph=[0]*40;_mk_pl(m,ua,0,hs,22,nh,10,ph);Ll=B(vl(1,nl),1);Lh=B(vl(1,nh),1);fw=[0]*12288;nf_=[0]*12288;fa=[0]*384;na=[0]*384;s=0
 while T(s,3):
  sd=fl(s,7);S(fa,sd,1);bo=fl(sd,5);l=0
  while T(l,nl):S(fw,A(bo,l),1);l=I(l)
  s=I(s)
 i=0
 while T(i,22):
  _zf(m,na,384);bo=fl(i,2);K_,T_,A7,E1=L(pl,bo),L(pl,I(bo)),L(pl,A(bo,2)),L(pl,A(bo,3));oi=L(_SO,i);ni=L(_SN,i);q=0
  while T(q,ni):
   sd=L(_SD,A(oi,q))
   if z(L(fa,sd)):q=I(q);continue
   so=fl(sd,5);x_=0
   while T(x_,2):
    nc=_k4st_m(m,i,sd,x_,K_,T_,A7,E1,Ll,FIB_CTR,B_);t=0
    while T(t,nc):
     ns=L(on,t);pm=L(op,t);no=fl(ns,5)
     if z(L(na,ns)):
      S(na,ns,1);l=0
      while T(l,nl):S(nf_,A(no,l),0);l=I(l)
     while N(pm):lo,l=_flk(m,pm,4);S(nf_,A(no,l),A(L(nf_,A(no,l)),L(fw,A(so,l))));pm=X(pm,lo)
     t=I(t)
    x_=I(x_)
   q=I(q)
  q=0
  while T(q,384):
   ac=L(na,q);S(fa,q,ac)
   if N(ac):
    qo=fl(q,5);l=0
    while T(l,nl):S(fw,A(qo,l),L(nf_,A(qo,l)));l=I(l)
   q=I(q)
  i=I(i)
 fh=[0]*5120;o2=L(_SO,22);s2=L(_SN,22);q=0
 while T(q,s2):
  sd=L(_SD,A(o2,q))
  if N(L(fa,sd)):
   so=fl(sd,5);fo=fl(q,6);j=0
   while T(j,2048):hi=L(hi_,j);S(fh,A(fo,hi),A(L(fh,A(fo,hi)),L(fw,A(so,L(li_,j)))));j=I(j)
  q=I(q)
 REACH_DIST=[0]*1024;h0=fr(FIB_CTR,22);d0=d1=d2=d3=0
 while T(d0,3):
  p=1
  if E(d0,1):p=fl(p,1)
  if E(d1,1):p=fl(p,1)
  if E(d2,1):p=fl(p,1)
  if E(d3,1):p=fl(p,1)
  ix=a(A(A(h0,B(d0,1)),A(fl(B(d1,1),1),A(fl(B(d2,1),2),fl(B(d3,1),6)))),1023);S(REACH_DIST,ix,A(L(REACH_DIST,ix),p));d3=I(d3)
  if E(d3,3):
   d3=0;d2=I(d2)
   if E(d2,3):
    d2=0;d1=I(d1)
    if E(d1,3):d1=0;d0=I(d0)
 bm=[0]*4224;k=0
 while T(k,11):
  sk=L(_SO,A(22,k));nk=L(_SN,A(22,k));bo=A(fl(k,8),fl(k,7));q=0
  while T(q,nk):S(bm,A(bo,L(_SD,A(sk,q))),q);q=I(q)
  k=I(k)
 _zf(m,eh,1600);bs_=[0]*8192;bm_=[0]*32768;bx_=[0]*8192;bc=1;k=0
 while T(k,10):
  i=A(22,k);bo=fl(k,2);K_,T_,A7,E1=L(ph,bo),L(ph,I(bo)),L(ph,A(bo,2)),L(ph,A(bo,3));oi=L(_SO,i);ni=L(_SN,i);mo=A(fl(I(k),8),fl(I(k),7));f_=0
  while T(f_,2):
   fb=vl(f_,i);ho=A(fl(A(fl(k,1),f_),6),fl(A(fl(k,1),f_),4));q=0
   while T(q,ni):
    sd=L(_SD,A(oi,q));hd=x_=0
    while T(x_,2):
     nc=_k4st_m(m,i,sd,x_,K_,T_,A7,E1,Lh,fb,B_);t=0
     while T(t,nc):
      eo=fl(bc,2);S(bs_,bc,L(bm,A(mo,L(on,t))));S(bx_,bc,hd);pm=L(op,t)
      while N(pm):lo,l=_flk(m,pm,5);wi=A(eo,fr(l,4));S(bm_,wi,r(L(bm_,wi),vl(0xFFFF,fl(a(l,15),4))));pm=X(pm,lo)
      hd=bc;bc=I(bc);t=I(t)
     x_=I(x_)
    S(eh,A(ho,q),hd);q=I(q)
   f_=I(f_)
  k=I(k)
 W1=_r256(m,0x00010001);FIB_EN=[0]*1024;FIB_MASK=[0]*1024;bw=[0]*320;nb_=[0]*320;ba_=[0]*80;na_=[0]*80;hi=0
 while T(hi,1024):
  if z(L(REACH_DIST,hi)):hi=I(hi);continue
  _zf(m,ba_,80);s3=L(_SN,32);q=0
  while T(q,s3):
   S(ba_,q,1);qo=fl(q,2);w=0
   while T(w,4):S(bw,A(qo,w),W1);w=I(w)
   q=I(q)
  k=9
  while T(k,10):
   _zf(m,na_,80);ni=L(_SN,A(22,k));f_=a(vr(hi,k),1);ho=A(fl(A(fl(k,1),f_),6),fl(A(fl(k,1),f_),4));q=0
   while T(q,ni):
    ed=L(eh,A(ho,q));qo=fl(q,2)
    while N(ed):
     ni_=L(bs_,ed)
     if N(L(ba_,ni_)):
      if z(L(na_,q)):
       S(na_,q,1);w=0
       while T(w,4):S(nb_,A(qo,w),0);w=I(w)
      no=fl(ni_,2);eo=fl(ed,2);w=0
      while T(w,4):qw=A(qo,w);S(nb_,qw,A(L(nb_,qw),a(L(bw,A(no,w)),L(bm_,A(eo,w)))));w=I(w)
     ed=L(bx_,ed)
    q=I(q)
   q=0
   while T(q,80):
    ac=L(na_,q);S(ba_,q,ac)
    if N(ac):
     qo=fl(q,2);w=0
     while T(w,4):qw=A(qo,w);S(bw,qw,L(nb_,qw));w=I(w)
    q=I(q)
   k=B(k,1)
  tt=mk=q=0
  while T(q,s2):
   if N(L(fa,L(_SD,A(o2,q))))and N(L(ba_,q)):
    qo=fl(q,6);bq=fl(q,2);l=0
    while T(l,nh):
     fc=L(fh,A(qo,l));b_=a(vr(L(bw,A(bq,fr(l,4))),fl(a(l,15),4)),0xFFFF)
     if N(fc)and N(b_):tt=A(tt,_mul(m,fc,b_));mk=r(mk,vl(1,L(hb,l)))
     l=I(l)
   q=I(q)
  S(FIB_EN,hi,tt)
  if G(tt,EN_MIN):S(FIB_MASK,hi,mk)
  hi=I(hi)
 FMW=[0]*64;kp_=[0]*64;nk=hi=0
 while T(hi,1024):
  mk=L(FIB_MASK,hi);wi=fr(hi,4);S(FMW,wi,r(L(FMW,wi),vl(mk,fl(a(hi,15),4))))
  if N(mk):S(kp_,nk,r(fl(B(M,L(FIB_EN,hi)),10),hi));nk=I(nk)
  hi=I(hi)
 _isort(m,kp_,nk);KEPT_HIS=[0]*20;q=0
 while T(q,nk):S(KEPT_HIS,q,a(L(kp_,q),1023));q=I(q)
 K4_NG,K4_NC,K4_BLKS,K4_UPREF,K4_EPREF=64,2048,bn,up,ep_;_K4_BUILD_OPS=A(A(m.ob,m.oc),m.ov)
_init_setup()
def stage1_sfs_step(m,cv,w1,w2,mw):
 L,S,I=m.ld,m.st,m.ic;i=0
 while m.jlt(i,16):v=m.x(L(w1,i),L(mw,i));S(w1,i,v);S(w2,i,m.a3(v,L(K4_DL,i)));i=I(i)
 h1=m.h(cv,w1);h2=m.h(cv,w2);eq=1;i=0
 while m.jlt(i,8):
  if m.jne(L(h1,i),L(h2,i)):eq=0
  i=I(i)
 return eq
def stage2_t124_step(m,e11b,sub,w11c,c11):return 1 if m.iF(m.s3(w11c,m.s3(m.r(e11b,sub),c11)),D11,T11)else 0

def step_syn_fixed(m,z,o,k):
 x,a,r,n,L,S,K,F,Y,Z,C,P,X,G,Q,V,W=m.x,m.a,m.r,m.n,m.ld,m.st,m.lk,m.fa,m.my,m.mz,m.mc,m.mp,m.x3,m.mj,m.mq,m.xa,m.ax;m._k=k
 z0=L(z,0);b4=L(z,1);bt=L(z,2);ch=L(z,3);ci=L(z,4);ca=L(z,5);cb=L(z,6);cc=L(z,7);bl=L(z,8);bx=L(z,9);c1=L(z,10);c2=L(z,11);bq=L(z,12);br=L(z,13);ce=L(z,14);bs=L(z,15);c3=L(z,16);c4=L(z,17);c5=L(z,18);c6=L(z,19);c7=L(z,20);c8=L(z,21);cf=L(z,22);bu=L(z,23);c9=L(z,24);cg=L(z,25);bv=L(z,26);bw=L(z,27);m._z=z0
 es=K(0);et=K(1);f4=K(2);ff=K(3);fh=K(4);fi=K(5);fj=K(6);fk=K(7);fl=K(8);fm=K(9);eu=K(10);ev=K(11);ew=K(12);ex=K(13);ey=K(14);ez=K(15);f0=K(16);f1=K(17);f2=K(18);f3=K(19);f5=K(20);f6=K(21);f7=K(22);f8=K(23);f9=K(24);fa=K(25);fb=K(26);fc=K(27);fd=K(28);fe=K(29);fg=K(30);dh=K(32);el=K(33);dr=K(34);e0=K(35);e2=K(36);e3=K(37);e4=K(38);e5=K(39);e6=K(40);e7=K(41);di=K(42);dj=K(43);em=K(44);dk=K(45);dl=K(46);dm=K(47);dn=K(48);do=K(49);dp=K(50)
 dq=K(51);ds=K(52);dt=K(53);du=K(54);en=K(55);dv=K(56);dw=K(57);dx=K(58);eo=K(59);dy=K(60);dz=K(61);e1=K(62);ep=K(75);eq=K(86);er=K(90)
 cn=x(bl,K(160));co=x(x(bt,bl),K(157));cp=x(x(bs,bl),K(158));cq=x(x(bx,bl),K(159));bm=x(b4,el);b=a(b4,el);h,c=F(bt,dr,b);i,b=F(ch,e0,c);j,c=F(ci,e2,b);bn,b=F(ca,e3,c);l,c=F(cb,e4,b);p,b=F(cc,e5,c);q,c=F(bl,e6,b);s,b=F(bx,e7,c);cr,c=F(c1,di,b);t,b=F(c2,dj,c);c=x(em,b);b=a(em,b);u,d=F(br,dk,b);v,b=F(ce,dl,d);w,d=F(bs,dm,b);y,b=F(c3,dn,d);A,d=F(c4,do,b);B,b=F(c5,dp,d);D,d=F(c6,dq,b);E,b=F(c7,ds,d);H,d=F(c8,dt,b);an,b=F(cf,du,d);d=x(en,b);b=a(en,b);cs,e=F(c9,dv,b);ao,b=F(cg,dw,e);I,e=F(bv,dx,b);b=x(eo,e);e=a(eo,e);aq,ap=F(bq,dy,e);ar,e=F(b4,dz,ap);ap=x(bu,e1);by=x(ap,e);ap=x(x(bw,K(63)),x(W(ap,e1,e),e1));e=X(bt,br,cf);d5=x(ch,ce);d6=x(ci,bs);d7=x(ca,c3);d8=x(cb,c4);f=x(cc,c5);d9=x(bl,c6);da=x(bx,c7);db=x(c1,c8);dc=x(c2,cf);dd=x(ce,cg);de=x(cf,b4);df=x(c9,ch);dg=x(cg,ci);cj=x(f,ch);g=X(l,t,ao);al=X(p,c,I);am=X(q,u,b);at=X(s,v,aq);au=X(cr,w,ar);av=X(t,y,by);aw=X(c,A,ap);ax=X(u,B,dh);ay=X(v,D,bm);az=X(w,E,h);J=X(y,H,i);b0=X(A,an,j);b1=X(B,d,bn);b2=X(D,cs,l);b3=X(E,ao,p);b5=X(H,I,q);b6=X(an,b,s);b7=X(d,aq,cr);b8=X(cs,ar,t);b9=X(ao,by,c);ba=X(I,ap,u);bb=X(b,dh,v);bc=X(aq,bm,w);bd=X(ar,h,y);be=X(by,i,A);bf=X(ap,j,B);bg=X(dh,bn,D);bh=X(bm,l,E);bi=X(h,p,H);bz=X(i,q,an);d4=X(j,s,d);bm=C(95,bm,126);h=C(96,h,127);i=C(97,i,128);j=C(98,j,129);bj=C(99,bn,130);l=C(100,l,131);p=C(101,p,132);q=C(102,q,133);s=C(103,s,134);bk=C(104,cr,135);t=C(105,t,136);c=C(106,c,137);u=C(107,u,138);v=C(108,v,139);w=C(109,w,140);y=C(110,y,141);A=C(111,A,142);B=C(112,B,143);D=C(113,D,144);E=C(114,E,145);H=C(115,H,146);an=C(116,an,147);d=C(117,d,148);c0=C(118,cs,149);ao=C(119,ao,150);I=C(120,I,151);b=C(121,b,152)
 aq=C(122,aq,153);ar=C(123,ar,154);by=C(124,by,155);bp=P(64,b4);cd=P(65,bt);ck=P(66,ch);cl=P(67,ci);ct=P(68,ca);cu=P(69,cb);cv=P(70,cc);cw=P(71,bl);cx=P(72,bx);cy=P(73,c1);cz=P(74,c2);d0=P(76,br);d1=P(77,ce);d2=P(78,bs);d3=P(79,c3);e8=P(80,c4);e9=P(81,c5);ea=P(82,c6);eb=P(83,c7);ec=P(84,c8);ed=P(85,cf);ee=P(87,c9);ef=P(88,cg);eg=P(89,bv);eh=P(91,bq);ei=P(92,b4);ej=P(93,bu);M=x(e,g);e=a(e,g);g=x(d5,al);al=x(W(g,al,bm),al);N=X(d6,c9,am);am=x(W(N,am,h),am);O=X(d7,cg,at);at=x(W(O,at,i),at);R=X(d8,bv,au);au=x(W(R,au,j),au);f=x(f,av);av=x(W(f,av,bj),av);T=X(d9,bq,aw);aw=x(W(T,aw,l),aw);U=X(da,b4,ax);ax=x(W(U,ax,p),ax);a0=X(db,bu,ay);ay=x(W(a0,ay,q),ay);a1=X(dc,bw,az);az=x(W(a1,az,s),az);bo=a(J,bk);a2=x(X(br,c9,b4),b0);b0=x(W(a2,b0,t),b0);a3=X(dd,bt,b1);b1=x(W(a3,b1,c),b1);a4=x(X(bs,bv,ch),b2);b2=x(W(a4,b2,u),b2);a5=X(c3,ci,b3);b3=x(W(a5,b3,v),b3);a6=x(X(c4,bq,ca),b5);b5=x(W(a6,b5,w),b5);a7=x(X(c5,b4,cb),b6);b6=x(W(a7,b6,y),b6);a8=x(X(c6,bu,cc),b7);b7=x(W(a8,b7,A),b7);a9=x(X(c7,bw,bl),b8);b8=x(W(a9,b8,B),b8);aa=X(c8,bx,b9);b9=x(W(aa,b9,D),b9);ab=X(de,c1,ba);ba=x(W(ab,ba,E),ba);ac=X(bt,c2,bb);bb=x(W(ac,bb,H),bb);ad=x(df,bc);bc=x(W(ad,bc,an),bc);ae=X(dg,br,bd);bd=x(W(ae,bd,d),bd);af=x(X(bv,ca,ce),be);be=x(W(af,be,c0),be);ag=X(cb,bs,bf);bf=x(W(ag,bf,ao),bf);ah=x(X(bq,cc,c3),bg);bg=x(W(ah,bg,I),bg);ai=x(X(b4,bl,c4),bh);bh=x(W(ai,bh,b),bh);aj=x(X(bu,bx,c5),bi);bi=x(W(aj,bi,aq),bi);ak=x(X(bw,c1,c6),bz);bz=x(W(ak,bz,ar),bz);ek=X(c2,c7,d4);cm=x(M,es);M=a(M,es);g=X(g,bm,e);e=x(W(g,e,et),e);N=X(N,h,al);al=x(W(N,al,f4),al);O=X(O,i,am);am=x(W(O,am,ff),am);R=X(R,j,at);at=x(W(R,at,fh),at)
 f=X(f,bj,au);au=x(W(f,au,fi),au);T=X(T,l,av);av=x(W(T,av,fj),av);U=X(U,p,aw);aw=x(W(U,aw,fk),aw);a0=X(a0,q,ax);ax=x(W(a0,ax,fl),ax);a1=X(a1,s,ay);ay=x(W(a1,ay,fm),ay);J=X(J,bk,az);az=x(W(J,az,eu),az);a2=X(a2,t,bo);bo=x(W(a2,bo,ev),bo);a3=X(a3,c,b0);b0=x(W(a3,b0,ew),b0);a4=X(a4,u,b1);b1=x(W(a4,b1,ex),b1);a5=X(a5,v,b2);b2=x(W(a5,b2,ey),b2);a6=X(a6,w,b3);b3=x(W(a6,b3,ez),b3);a7=X(a7,y,b5);b5=x(W(a7,b5,f0),b5);a8=X(a8,A,b6);b6=x(W(a8,b6,f1),b6);a9=X(a9,B,b7);b7=x(W(a9,b7,f2),b7);aa=X(aa,D,b8);b8=x(W(aa,b8,f3),b8);ab=X(ab,E,b9);b9=x(W(ab,b9,f5),b9);ac=X(ac,H,ba);ba=x(W(ac,ba,f6),ba);ad=X(ad,an,bb);bb=x(W(ad,bb,f7),bb);ae=X(ae,d,bc);bc=x(W(ae,bc,f8),bc);af=X(af,c0,bd);bd=x(W(af,bd,f9),bd);ag=X(ag,ao,be);be=x(W(ag,be,fa),be);ah=X(ah,I,bf);bf=x(W(ah,bf,fb),bf);ai=X(ai,b,bg);bg=x(W(ai,bg,fc),bg);aj=X(aj,aq,bh);bh=x(W(aj,bh,fd),bh);ak=X(ak,ar,bi);bi=x(W(ak,bi,fe),bi);bm=X(ek,by,bz);h,g=F(x(g,et),M,bp);i,N=F(x(N,f4),e,cd);j,O=F(x(O,ff),al,ck);bj,R=F(x(R,fh),am,cl);l,f=F(x(f,fi),at,ct);p,T=F(x(T,fj),au,cu);q,U=F(x(U,fk),av,cv);s,a0=F(x(a0,fl),aw,cw);bk,a1=F(x(a1,fm),ax,cx);t,J=F(x(J,eu),ay,cy);c,a2=F(x(a2,ev),az,cz);u,a3=F(x(a3,ew),bo,ep);v,a4=F(x(a4,ex),b0,d0);w,a5=F(x(a5,ey),b1,d1);y,a6=F(x(a6,ez),b2,d2);A,a7=F(x(a7,f0),b3,d3);B,a8=F(x(a8,f1),b5,e8);D,a9=F(x(a9,f2),b6,e9);E,aa=F(x(aa,f3),b7,ea);H,ab=F(x(ab,f5),b8,eb);an,ac=F(x(ac,f6),b9,ec);d,ad=F(x(ad,f7),ba,ed);c0,ae=F(x(ae,f8),bb,eq);ao,af=F(x(af,f9),bc,ee);I,ag=F(x(ag,fa),bd,ef);b,ah=F(x(ah,fb),be,eg);aq,ai=F(x(ai,fc),bf,er);ar,aj=F(x(aj,fd),bg,eh);M,ak=F(x(ak,fe),bh,ei);e,bp=F(x(bm,fg),bi,ej)
 bn=x(x(x(x(x(x(x(b4,c8),X(bn,cr,cs)),C(125,ap,156)),x(W(ek,d4,by),d4)),K(31)),x(W(bm,bz,fg),bz)),P(94,bw));cm=Z(cj,cm);cj=a(z0,cj);cd=a(z0,n(b4));al,h=F(Y(X(bl,cp,ci),h),cd,cj);ck,i=Q(bt,g,x(da,ca),i,h);am,j=Q(ch,N,x(db,cb),j,i);cl,bj=Q(ci,O,x(dc,cc),bj,j);at,l=Q(ca,R,X(bq,bu,bl),l,bj);ct,p=Q(cb,f,X(co,c9,bx),p,l);au,q=Q(cc,T,x(dd,c1),q,p);cu,s=Q(bl,U,X(bs,cq,c2),s,q);av,bk=Q(bx,a0,X(c3,bw,bq),bk,s);cv,t=Q(c1,a1,X(c4,br,co),t,bk);aw,c=Q(c2,J,X(c5,c6,ce),c,t);cw,u=Q(bq,a2,X(cp,cn,bs),u,c);ax,v=Q(co,a3,X(c7,bv,c3),v,u);a4=Z(ce,a4);cx,w=F(Z(x(c8,c4),w),a4,v);ay,y=Q(bs,a5,x(de,c5),y,w);cy,A=Q(c3,a6,X(bu,bt,cp),A,y);az,B=Q(c4,a7,x(df,c7),B,A);cz,D=Q(c5,a8,x(dg,c8),D,B);bo,E=Q(cp,a9,X(cq,ca,cf),E,D);b0,H=Q(c7,aa,X(bw,cb,bu),H,E);ab=Z(c8,ab);an=x(Y(X(br,cc,c9),an),ab);d0=x(an,H);ac=Z(cf,ac);ad=Z(bu,ad);c0=G(Y(X(cn,bx,cq),c0),ad,x(a(x(Y(x(d9,cg),d),ac),x(ac,x(W(an,ab,H),ab))),ac));ae=Z(c9,ae);ao=G(Y(X(bv,c1,bw),ao),ae,c0);af=Z(cg,af);b1,I=F(Z(x(c2,br),I),af,ao);d1,b=Q(cq,ag,X(b4,bq,c6),b,I);ah=Z(bw,ah);aq=x(Y(X(bt,co,cn),aq),ah);b2=x(aq,b);ai=Z(br,ai);ar=G(Y(x(d5,bv),ar),ai,x(W(aq,ah,b),ah));d2,M=Q(c6,aj,d6,M,ar);ak=Z(cn,ak);e=x(Y(d7,e),ak);b3=x(e,M);bn=x(x(Y(d8,bn),Z(bv,bp)),x(W(e,ak,M),ak));d3=r(r(r(r(cm,al),ck),am),cl)
 S(o,0,cm);S(o,1,al);S(o,2,ck);S(o,3,am);S(o,4,cl);S(o,5,at);S(o,6,ct);S(o,7,au);S(o,8,cu);S(o,9,av);S(o,10,cv);S(o,11,aw);S(o,12,cw);S(o,13,ax);S(o,14,cx);S(o,15,ay);S(o,16,cy);S(o,17,az);S(o,18,cz);S(o,19,bo);S(o,20,b0);S(o,21,d0);S(o,22,b1);S(o,23,d1);S(o,24,b2);S(o,25,d2);S(o,26,b3);S(o,27,bn)
 return d3
def consts_m(m,cv):
 L,a_,s_=m.ld,m.a3,m.s3;c0,c1,c2,c3,c4,c5,c6,c7=L(cv,0),L(cv,1),L(cv,2),L(cv,3),L(cv,4),L(cv,5),L(cv,6),L(cv,7);t2=a_(m.S0(c0),m.MJ(c0,c1,c2))
 eb=s_(c3,t2);k0=s_(s_(s_(s_(s_(0,t2),c7),m.S1(c4)),m.CH(c4,c5,c6)),L(K,0));c6k=a_(c6,L(K,1))
 cw=a_(s_(s_(s_(s_(G16,S1_W2),T124_C9),k0),0),c6k);ca=s_(c6k,cw);return cw,eb,c0,c1,c4,c5,ca,s_(T124_C9,ca)
def scr_cw9_m(m,w):
 if m.jz(m.a(w,1)):return 0
 s=(8,19,23);i=0
 while m.jlt(i,3):
  n=m.a(m.vsr(w,m.ld(s,i)),15)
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
TABLE_WORDS=19456;TABLE_BUCKETS=TABLE_WORDS*6;TABLE_RECORDS_PER_WORD=6
def table_words():return TABLE_WORDS
def _slot6(m,mk):
 if m.jnz(m.a(mk,L3)):return 0 if m.jnz(m.a(mk,1<<41))else(42 if m.jnz(m.a(mk,1<<83))else 84)
 return 126 if m.jnz(m.a(mk,1<<167))else(168 if m.jnz(m.a(mk,1<<209))else 210)
G_WS=(64,512,64,2);G_WS_FIN=(1024,130000,512,0);G_G10=(32,64,32,0);G_GF_LAST=(0,64,0,0)
G_G8=G_G1=G_G7=G_G9=(32000,28000,4000,0);G_G2=(60000,60000,12000,0);G_G6=G_GF_CONT=(40000,160000,32000,0);G_G11=G_G13=G_G14=(60000,90000,8000,0);G_G15=(60000,90000,12000,4)
WMAX_CAP=(235000000,275000000,15000000,4000)
class CapStop(Exception):pass
class GateFullStop(Exception):pass
def _bkm(m,km,v,n,o):
 j=0
 while m.jlt(j,n):m.st(km,m.ad(o,j),m.sb(0,m.a(m.vsr(v,j),1)));j=m.ic(j)
class Attack:
 def __init__(s,win=P.WIN,oracle=None,check=False,k4=True,screen=None,wmax=None):
  s.wmax,s.sc,s.k4,s.win,s.check,s.W,s.orc=wmax,(P.SCREEN if screen is None else screen),k4,win,check,table_words(),oracle;m=s.m=Mach()
  s._o=(m.a,m.r,m.x,m.n,m.ad,m.sb,m.ld,m.st,m.jz,m.jnz,m.jlt,m.jge,m.jeq,m.jne,m.ic);s._s=(m.fsl,m.fsr,m.vsl,m.vsr,m.vrl,m.vrr,m.frl)
  s.R0,s.R1,s.sav,s.dp,s.km=[0]*NB,[0]*NB,[0]*NB,0,[0]*161;s.tab,s.qw,s.LA,s.wh,s.rec,s.fs=[0]*s.W,[0]*P.QCAP,[0]*256,[0]*P.WHEEL,[0]*128,[0]*128
  s.kw_,s.bmp,s.m0,s.cv_w,s.wm,s.w2=[0]*(P.DSLOTS>>2),[0]*(P.DSLOTS>>8),[0]*16,[0]*8,[0]*16,[0]*16;s.kA,s.kE,s.msg_a,s.msg_b,s.y,s.wb,s.ba,s.bb=[0]*12,[0]*16,[0]*4,[0]*4,[0]*32,[0]*18,[0]*22,[0]*4
  s.d1,s.r1,s.o1,s.b1,s.r2,s.o2,s.b2,s.rf=[0]*4,[0]*8,[0]*8,[0]*56,[0]*32,[0]*32,[0]*96,[0]*8;s.C9P,s.st=T124_C9|(1<<64),([0]*7 if check else None)
  s.gR,s.gl,s.gk,s.success,s.ws_ops=None,(0,0,0,0),"",0,(0,0,0,0);s.gf=s.kc=0
 def reset_window(s,dm,wmax=None):
  if wmax is not None:s.wmax=wmax
  _zf(dm,s.rf,6);s.m.clr();s.success=s.gf=0;s.gR=None
 def ws(s,cv=None):
  m=s.m;a,r,x,_,A,B,L,S,z,N,T,G,_,_,I=s._o;fl,fr,_,vr,_,_,_=s._s;a_=m.a3;m0,cw_,km=s.m0,s.cv_w,s.km;s.sk=dr=0;ci=1 if cv is not None else 0
  while 1:
   s.cap(G_WS,"ws")
   if z(ci):
    w0=m.rnd256(s.orc);w1=m.rnd256(s.orc);j=0
    while T(j,8):h=fl(j,5);S(m0,j,a(vr(w0,h),M));S(m0,A(j,8),a(vr(w1,h),M));j=I(j)
    sr=m.h(IV,m0)
   else:sr=cv;ci=0
   j=0
   while T(j,8):S(cw_,j,L(sr,j));j=I(j)
   cw,eb,c0,c1,c4,c5,ca,w9=consts_m(m,cw_)
   if N(s.sc)and z(scr_cw9_m(m,w9)):
    dr=I(dr)
    if G(dr,P.DTRY):s.sk=1;return
    continue
   break
  s.cap(G_WS_FIN,"ws_fin");s.cw,s.eb,s.c0,s.c1,s.c4,s.c5,s.CA1=cw,eb,c0,c1,c4,c5,ca;s.cu0,s.cu1,s.cu2,s.cu3,s.cm=f9_targets_m(m,w9)
  Pv=x(c0,c1);Rv=x(c4,c5);ce=a_(a_(a_(a_(cw,a(c0,c1)),r(Pv,1)),1),a(c5,x(Rv,M)))
  if N(a(Rv,1)):ce=a_(ce,a(x(eb,c5),1))
  _bkm(m,km,ce,32,0);_bkm(m,km,eb,32,32);_bkm(m,km,fr(x(Pv,M),1),31,64);_bkm(m,km,fr(Rv,1),31,95);_bkm(m,km,fr(c5,1),31,126)
  S(km,157,B(0,s.cu0));S(km,158,B(0,s.cu1));S(km,159,B(0,s.cu2));S(km,160,B(0,s.cu3));_zf(m,s.tab,s.W);_zf(m,s.qw,P.QCAP);_zf(m,s.bmp,16);j=0
  while T(j,256):S(s.LA,j,r(NM20,j));j=I(j)
  j=0
  while T(j,NB):S(s.R0,j,L(RI,j));j=I(j)
  s.cur=s.it=s.qn=s.s2a=s.u0=s.u1=s.u2=s.kc=0;s.ca=P.CUTP;s.idc=256
  if s.check:s.ws_ops=(m.ob,m.oc,m.ov,m.oh)
 def _br(s,c):return s.R0 if s.m.jz(c)else s.R1
 def il(s,c,lo,l,v,nb=20):
  a,_,x,n,_,_,L,S,z,_,T,_,_,_,I=s._o;_,_,_,_,wl,wr,_=s._s;R=s._br(c);Z=wl(v,l)if l is not None else v;nl=n(lo);j=0
  while T(j,nb):t=Z if z(j)else wr(Z,j);p=L(R,j);S(R,j,x(p,a(x(p,t),lo)));j=I(j)
  while T(j,NB):S(R,j,a(L(R,j),nl));j=I(j)
 def ex(s,c,j0,j1,lo):
  m=s.m;R=s._br(c);Z=m.a(m.ld(R,j1),lo);j=j1
  while m.jlt(j0,j):j=m.sb(j,1);Z=m.r(m.frl(Z,1),m.a(m.ld(R,j),lo))
  return Z
 def k4d(s,va,u):
  a,r,x,n,_,_,L,S,z,_,T,_,E,_,I=s._o;fl,fr,vl,vr,_,_,_=s._s;p=r(fl(va,32),u);h=fr(x(va,u),20);nv=0
  while 1:
   zi=fr(h,8);b=a(h,255);bw=L(s.bmp,zi);wi=fr(h,2);sh=fl(a(h,3),6)
   if z(a(vr(bw,b),1)):
    if T(s.kc,P.GATE):S(s.kw_,wi,r(a(L(s.kw_,wi),n(vl(M64,sh))),vl(p,sh)));S(s.bmp,zi,r(bw,vl(1,b)));s.kc=I(s.kc);nv=1
    break
   if E(a(vr(L(s.kw_,wi),sh),M64),p):nv=0;break
   h=a(I(h),4095)
  return nv
 def k4_eval(s,a0,a1,u,w9,m6):s.cap(G_G11,"g11");s.k4q(a0,a1,u,w9,m6);la=s.m.jge(s.kc,P.GATE);s.cap(G_GF_LAST if la else G_GF_CONT,"gate_full");s.gf=1 if la else 0
 def _s0b(s,y,i,b,k,u=1):
  m=s.m;yi=m.ld(y,i)
  if m.jnz(b):
   v=m.x(m.n(yi),k)
   if u:k=m.r(yi,k)
  else:
   v=m.x(yi,k)
   if u:k=m.a(yi,k)
  return v,k
 def _s0e(s,y,i,v,t3=1):m=s.m;t=m.x(m.ld(y,m.a(m.ad(i,7),31)),m.ld(y,m.sb(i,14)));return m.x(v,m.x(t,m.ld(y,m.ad(i,3))))if t3 else m.x(v,t)
 def _k4f(s,m,k2,ac,LM,r0,nd,of,m6,go,a0,a1,w,w9):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;fl,fr,vl,vr,_,_,_=s._s;a_,s_=m.a3,m.s3;y,r1,o1,b1,r2,o2,b2,wm,w2=s.y,s.r1,s.o1,s.b1,s.r2,s.o2,s.b2,s.wm,s.w2;di=0
  while T(di,nd):
   d1=L(s.d1,di);s1=A(of,d1);bo=B(fl(s1,3),s1)
   if z(L(o1,s1)):rv=a_(r0,L(MD1,d1));S(r1,s1,rv);S(o1,s1,1);_ub(m,b1,bo,rv,22,7)
   k1=k2;ac1=ac;al=1;i=22
   while T(i,29):
    v,k1=s._s0b(y,i,L(b1,A(bo,B(i,22))),k1);ac1=r(ac1,s._s0e(y,i,v))
    if(E(i,25)or E(i,28))and z(a(n(ac1),LM)):al=0;break
    i=I(i)
   if z(al):di=I(di);continue
   dm=a(vr(m6,fl(d1,2)),15);d2=0
   while T(d2,4):
    if z(a(vr(dm,d2),1)):d2=I(d2);continue
    s2=r(fl(s1,2),d2);bo2=A(fl(s2,1),s2)
    if z(L(o2,s2)):rv2=a_(L(r1,s1),L(TD2,d2));S(r2,s2,rv2);S(o2,s2,1);_ub(m,b2,bo2,rv2,29,3)
    kk=k1;aa=ac1;i=29
    while T(i,32):v,kk=s._s0b(y,i,L(b2,A(bo2,B(i,29))),kk,T(i,31));aa=r(aa,s._s0e(y,i,v,0));i=I(i)
    h2=a(n(aa),LM)
    while N(h2):
     s.cap(G_G13,"g13");lo,j=_flk(m,h2,7);h2=x(h2,lo);xv=b_=0
     while T(b_,32):
      if N(a(vr(L(y,b_),j),1)):xv=r(xv,vl(1,b_))
      b_=I(b_)
     if s.check:s.st[4]+=1;assert s0(xv)==((xv+r2[s2])&M)
     a2=s_(xv,w);w0=L(W9C,0);pU=r(a2,w0);pV=a(a2,w0);p9=a_(a1,L(W9C,1));p0=a_(a2,L(W9C,2))
     w3,w4,w5,w6,w7,w8=L(W9C,3),L(W9C,4),L(W9C,5),L(W9C,6),L(W9C,7),L(W9C,8);gb=fl(L(K4_GI,A(go,r(fl(d1,2),d2))),2);k=0
     while T(k,32):
      s.cap(G_G14,"g14");a3=_qw(m,gb,k);e1=a_(a3,w3);e0=s_(p0,x(w4,a(a3,w5)));e9=s_(p9,r(a(a3,pU),pV))
      if Q(s_(s_(w6,e9),r(a(e1,w7),a(e0,w8))),w9):k=I(k);continue
      kw_m(m,s.cv_w,a0,a1,a2,a3,s.kA,s.kE,wm)
      if Q(L(wm,9),w9)or Q(expand_w17_m(m,wm),W17PUB)or z(m.iF(L(wm,10),D10,T10)):k=I(k);continue
      if s.check:s.st[5]+=1
      kb=0
      while T(kb,32):
       s.cap(G_G15,"g15");kw_m(m,s.cv_w,a0,a1,a2,_qw(m,gb,kb),s.kA,s.kE,wm)
       if Q(L(wm,9),w9)or Q(expand_w17_m(m,wm),W17PUB)or z(m.iF(L(wm,8),D8,T8)):kb=I(kb);continue
       q=0
       while T(q,16):S(w2,q,a_(L(wm,q),L(K4_DL,q)));q=I(q)
       h1_=m.h(s.cv_w,wm);h2_=m.h(s.cv_w,w2)
       if s.check:s.st[6]+=1
       eq=1;q=0
       while T(q,8):
        if Q(L(h1_,q),L(h2_,q)):eq=0;break
        q=I(q)
       if N(eq):
        q=0
        while T(q,2):w0=_pk8(m,s.m0,q);S(s.msg_a,q,w0);S(s.msg_b,q,w0);S(s.msg_a,A(q,2),_pk8(m,wm,q));S(s.msg_b,A(q,2),_pk8(m,w2,q));q=I(q)
        s.success=1
       kb=I(kb)
      break
    d2=I(d2)
   di=I(di)
 def _k22(s,k,ac,bs,o):
  m=s.m;i=18
  while m.jlt(i,22):v,k=s._s0b(s.y,i,m.ld(bs,m.sb(i,o)),k);ac=m.r(ac,s._s0e(s.y,i,v));i=m.ic(i)
  return k,ac
 def k4q(s,a0,a1,u,w9,m6):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;fl,_,vl,vr,_,_,_=s._s;s_=m.s3;y,wb,ba,bb=s.y,s.wb,s.ba,s.bb
  if s.check:s.st[3]+=K4_EPREF
  c0,c1,c2,c4,c5=L(s.cv_w,0),L(s.cv_w,1),L(s.cv_w,2),L(s.cv_w,4),L(s.cv_w,5);ac=x(a0,c0);zv=a(a0,c0)
  e1=s_(s_(m.a3(c2,a1),m.S0(a0)),x(zv,a(c1,ac)));e0=m.a3(a0,s.eb)
  w=s_(s_(s_(s_(s_(s_(0,m.S0(a1)),x(zv,a(a1,ac))),c5),m.S1(e1)),m.CH(e1,e0,c4)),L(K,2));_ub(m,wb,0,w,0,18);nd=d1=0
  while T(d1,4):
   if N(a(vr(m6,fl(d1,2)),15)):S(s.d1,nd,d1);nd=I(nd)
   d1=I(d1)
  fi=0
  while T(fi,2):
   f2=fl(fi,1);rA=s_(s_(L(K4_LW,f2),u),w);rB=s_(s_(L(K4_LW,I(f2)),u),w);gA=fl(fi,4);gB=fl(A(fi,2),4)
   _ub(m,ba,0,rA,0,22);_ub(m,bb,0,rB,18,4);_zf(m,s.o1,8);_zf(m,s.o2,32);s0_=A(f2,fi);tg=0
   while T(tg,3):
    sg=A(s0_,tg);bi=L(K4_BO,sg);be=L(K4_BO,I(sg))
    while T(bi,be):
     po=A(fl(bi,4),fl(bi,1));LM=L(K4_LM,bi);p=L(K4_PL,po)
     if N(L(wb,0)):S(y,0,n(p));c=p
     else:S(y,0,p);c=0
     i=1
     while T(i,18):
      p=L(K4_PL,A(po,i))
      if N(L(wb,i)):
       S(y,i,x(n(p),c))
       if T(i,17):c=r(p,c)
      else:
       S(y,i,x(p,c))
       if T(i,17):c=a(p,c)
      i=I(i)
     y0=L(y,0)
     if N(L(ba,0)):v=n(y0);k=y0
     else:v=y0;k=0
     S(y,18,x(v,x(L(y,7),L(y,3))));i=1
     while T(i,18):
      v,k=s._s0b(y,i,L(ba,i),k)
      if T(i,14):S(y,A(i,18),x(v,x(L(y,A(i,7)),L(y,A(i,3)))))
      else:e=s._s0e(y,i,v);ac=e if E(i,14)else r(ac,e)
      i=I(i)
     if Q(tg,2):
      ka,aa=s._k22(k,ac,ba,0)
      if N(a(n(aa),LM)):s._k4f(m,ka,aa,LM,rA,nd,0,m6,gA,a0,a1,w,w9)
     if Q(tg,1):
      kb,ab=s._k22(k,ac,bb,18)
      if N(a(n(ab),LM)):s._k4f(m,kb,ab,LM,rB,nd,4,m6,gB,a0,a1,w,w9)
     bi=I(bi)
    tg=I(tg)
   fi=I(fi)
 def claw(s,va,vb):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,_=s._o;fl,fr,_,vr,_,_,_=s._s;a_,s_=m.a3,m.s3
  if N(a(va,1)):ze,zo=vb,va
  else:ze,zo=va,vb
  a0=r(r(r(r(a(ze,0x077FEFFF),fl(a(ze,1<<12),16)),fl(a(ze,1<<23),7)),fl(a(ze,1<<27),4)),fl(a(ze,2),28))
  u0=r(r(r(a(zo,0x0BF7DFFF),fl(a(zo,1<<13),15)),fl(a(zo,1<<19),10)),fl(a(zo,1<<26),5))
  u=x(x(x(u0,s.cm),a(B(0,a(fr(zo,8),1)),0x44082000)),r(r(fl(a(zo,1<<2),11),fl(a(zo,1<<15),4)),fl(a(zo,1<<9),17)))
  if s.check:c_=(s.cw,s.eb,s.c0,s.c1,s.c4,s.c5);assert a0==_ma(ze)and u==_mu(zo,(s.cu0,s.cu1,s.cu2,s.cu3))and _dcmp(_fs(a0,c_))==_dcmp(_fs(u,c_))and(a0&1)==0 and(u&1)==1
  su=m.s0(u);au=A(A(su,a0),s.CA1);W9=B(s.C9P,au);z9=m.s0(a(r(W9,fl(A(W9,D9),128)),M32_2))
  if Q(s_(fr(z9,128),z9),T9):return 0
  if s.check:s.st[0]+=1
  e0=a_(a0,s.eb);fe=s_(A(A(A(A(s.cw,m.S0(a0)),m.MJ(a0,s.c0,s.c1)),m.S1(e0)),m.CH(e0,s.c4,s.c5)),a0)
  df=s_(fe,s_(su,u));fa=a_(FIB_CTR,df);hi=fr(fa,22);m6=a(vr(L(FMW,fr(hi,4)),fl(a(hi,15),4)),65535)
  if z(m6):return 0
  a1=a_(au,df);w9=a(W9,M)
  if s.check:
   a1c=_a1(s.cv_w,a0,u);assert a1==a1c and m6==FIB_MASK[hi]and w9==(((C9_BASE+fa)&M)-a1c)&M and(fa&0x3FFFFF)==FIB_LO22
   W0=kw(s.cv_w,a0,a1c,0,K4_Q_A3[0]);assert((W0[0]+s0(W0[1])+w9+s1(W0[14]))&M)==G16 and W0[1]==u and inF(w9,D9,T9);s.st[1]+=1
  if N(s.k4)and N(s.k4d(a0,u)):
   s.k4_eval(a0,a1,u,w9,m6)
   if N(s.gf):raise GateFullStop
  return 1 if N(s.success)else 0
 def hit(s,l,rv):
  m=s.m;a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;fl,fr,vl,vr,wl,_,_=s._s;tb,LA=s.tab,s.LA
  wd=fr(A(A(fl(rv,4),fl(rv,1)),rv),13);ck=r(a(rv,511),512);w=L(tb,wd);lw=L(LA,l);e0=A(lw,s.ip)
  x1=fl(ck,31);x2=r(x1,fl(x1,42));d=a(x(w,r(r(x2,fl(x2,84)),fl(x2,168))),TM);qv=a(n(A(d,TM)),TH)
  if N(qv):
   ms=_slot6(m,qv);u0=a(vr(w,ms),M31);ln=a(e0,NM20)
   if G(u0,ln):pk=r(fl(B(u0,ln),20),a(lw,M20))
   else:S(tb,wd,x(w,vl(x(u0,e0),ms)));pk=r(fl(B(e0,a(u0,NM20)),20),a(u0,M20))
   S(s.qw,s.qn,pk);s.qn=I(s.qn)
  else:
   em=a(n(w),VM)
   if N(em):S(tb,wd,r(w,vl(r(e0,fl(ck,31)),_slot6(m,fl(em,1)))))
   elif G(a(e0,ML),P.MIN_EL<<20):
    ts=0;et=a(w,M41);bl=a(et,ML);k=1;sh=42
    while T(k,6):
     e=a(vr(w,sh),M41);el=a(e,ML)
     if G(bl,el):ts=sh;et=e;bl=el
     k=I(k);sh=A(sh,42)
    if G(a(e0,ML),bl):S(tb,wd,x(w,vl(x(et,r(e0,fl(ck,31))),ts)))
  nv=s.idc
  if G(nv,1<<20):s.lim=0;return
  s.idc=I(nv);S(LA,l,B(nv,s.ip));zv=wl(nv,l);s.ZI=r(s.ZI,zv)if N(s.ZI)else zv
 def hg(s,G_,HL):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;_,fr,_,_,_,wr,rl=s._s;R=s._br(s.cur);s.ZI=0;Z=s.ex(s.cur,P.DPB,NB-1,G_)
  while 1:
   mr=G(HL,256)
   if mr:l=a(HL,255);HL=fr(HL,8)
   else:l=HL
   s.hit(l,a(wr(Z,l),M23))
   if z(mr):break
  ZI=s.ZI;j=0
  while T(j,P.DPB):t=ZI if z(j)else wr(ZI,j);S(R,j,r(L(R,j),a(t,G_)));j=I(j)
  Z=x(Z,rl(ZI,251));j=P.DPB
  while T(j,20):t=Z if E(j,P.DPB)else wr(Z,B(j,P.DPB));S(R,j,x(L(R,j),a(t,G_)));j=I(j)
 def cl(s,c,l,i2,ct):
  m=s.m
  if m.jge(m.ld(s.LA,l),ct):
   if m.jlt(s.idc,1<<20):ni=s.idc;s.idc=m.ic(ni);m.st(s.LA,l,m.r(ni,i2));s.il(c,m.vsl(1,l),l,ni)
   else:s.lim=0
 def cutscan(s):
  _,r,x,n,A,_,_,_,_,N,T,_,E,Q,I=s._o;rg=1 if(E(s.it,s.ca)and Q(s.idc,1<<20))else 0
  if N(rg):G_=n(r(s.u0,r(s.u1,s.u2)))
  else:G_=ONES;s.u0=s.u1=s.u2=0
  s.u2=s.u1;s.u1=s.u0;s.u0=0;s.ca=A(s.it,P.CUTP)
  if T(s.it,P.MAXS):return
  i2=x(NM20,s.m.fsl(s.it,20));ct=A(i2,P.MAXS<<20)
  if N(rg):
   while N(G_):lo,l=_flk(s.m,G_,7);G_=x(G_,lo);s.cl(s.cur,l,i2,ct)
  else:
   l=0
   while T(l,256):s.cl(s.cur,l,i2,ct);l=I(l)
 def bank(s,mo,c):
  m=s.m;L,S=m.ld,m.st;R=s._br(c);j=0
  while m.jlt(j,NB):
   if m.jz(mo):S(s.sav,j,L(R,j))
   elif m.jeq(mo,1):S(R,j,L(s.sav,j))
   else:v=L(R,j);S(R,j,L(s.sav,j));S(s.sav,j,v)
   j=m.ic(j)
 def _swd(s,sc,dc):
  m=s.m;Rs=s._br(sc);Rd=s._br(dc);j=0
  while m.jlt(j,NB):v=m.ld(Rs,j);m.st(Rd,j,m.ld(s.sav,j));m.st(s.sav,j,v);j=m.ic(j)
 def qins(s,c,lo,l,v):
  m=s.m;wl=m.vrl(M20,l);zv=m.vrl(v,l)
  if m.jz(s.QG):s.QW,s.QZ,s.QG=wl,zv,lo
  elif m.jz(m.a(wl,s.QW)):s.QW=m.r(s.QW,wl);s.QZ=m.r(s.QZ,zv);s.QG=m.r(s.QG,lo)
  elif m.jz(s.QG2):s.QW2,s.QZ2,s.QG2=wl,zv,lo
  elif m.jz(m.a(wl,s.QW2)):s.QW2=m.r(s.QW2,wl);s.QZ2=m.r(s.QZ2,zv);s.QG2=m.r(s.QG2,lo)
  else:s.il(c,s.QG,None,s.QZ);s.QW,s.QZ,s.QG=s.QW2,s.QZ2,s.QG2;s.QW2,s.QZ2,s.QG2=wl,zv,lo
 def _step(s,c):s.dp=step_syn_fixed(s.m,s.R0,s.R1,s.km)if s.m.jz(c)else step_syn_fixed(s.m,s.R1,s.R0,s.km)
 def _dre(s,pc,EG,EH):
  m=s.m;Z=s.ex(pc,0,NB-1,EG)
  while 1:
   s.cap(G_G6,"g6");mr=m.jge(EH,256)
   if mr:ll=m.a(EH,255);EH=m.fsr(EH,8)
   else:ll=EH
   if m.jnz(s.claw(m.a(m.vrr(Z,ll),M28),m.a(m.vrr(Z,m.ad(ll,128)),M28))):s.success=1
   if m.jz(mr):break
 def _pkb(s,G_,W,HL,nl,lo,wl,l):return(s.m.r(G_,lo),s.m.r(W,wl),s.m.r(HL,s.m.vsl(l,nl)),s.m.ad(nl,8))if s.m.jnz(G_)else(lo,wl,l,8)
 def _cacc(s,Rc,lo,hi):
  m=s.m;ac=0;j=lo
  while m.jlt(j,hi):p=m.ld(Rc,j);dj=m.x(p,m.frl(p,128));ac=dj if m.jeq(j,lo)else m.r(ac,dj);j=m.ic(j)
  return ac
 def stage2(s,fn=0):
  a,r,x,n,A,B,L,S,z,N,T,G,E,Q,I=s._o;fl,fr,vl,_,wl,_,rl=s._s;wh,rc,fs,cp=s.wh,s.rec,s.fs,s.cap;sv=s.cur
  if z(s.s2a):
   if Q(fn,2):s.bank(0,sv)
   cu=i2=ba=lv=0;nf=128;_zf(s.m,wh,P.WHEEL);j=0
   while T(j,128):S(rc,j,0);S(fs,j,L(FS,j));j=I(j)
  else:
   cu,i2,ba,lv,nf=s.s2s
   if Q(fn,2):
    if E(sv,cu):s.bank(2,sv)
    else:s._swd(sv,cu)
   else:s.bank(1,cu)
  qi=pw=0;qn=s.qn;s.QW=s.QZ=s.QG=s.QW2=s.QZ2=s.QG2=0
  while 1:
   cp(G_G1,"g3");wi=a(i2,P.WHEEL-1);hd=L(wh,wi)
   if N(hd):
    S(wh,wi,0)
    while 1:
     cp(G_G1,"g4");q=B(hd,1);v=L(rc,q);hd=fr(v,20);lq=vl(1,q);s.qins(cu,fl(lq,128),A(q,128),a(v,M20));ba=r(ba,lq)
     if z(hd):break
   while 1:
    cp(G_G1,"g5")
    if z(pw):
     if G(qi,qn):break
     pw=L(s.qw,qi);qi=I(qi)
    if T(nf,1):break
    iB=a(pw,M20);iA=a(fr(pw,20),M20);d=fr(pw,40);nf=B(nf,1);q=L(fs,nf);lq=vl(1,q);s.qins(cu,lq,q,iA)
    if z(d):s.qins(cu,fl(lq,128),A(q,128),iB);ba=r(ba,lq)
    else:lw=a(A(i2,d),P.WHEEL-1);S(rc,q,r(iB,fl(L(wh,lw),20)));S(wh,lw,I(q))
    lv=I(lv);pw=0
   if N(s.QG):s.il(cu,s.QG,None,s.QZ);s.QG=0
   if N(s.QG2):s.il(cu,s.QG2,None,s.QZ2);s.QG2=0
   if z(lv)or(z(pw)and z(fn)):break
   s._step(cu);cu=x(cu,1);i2=I(i2);Rc=s._br(cu);cd=a(n(s._cacc(Rc,0,P.CMP1)),ba)
   if N(cd):
    fu=a(cd,n(s._cacc(Rc,P.CMP1,NB)))
    if N(fu):
     pc=x(cu,1);pp=L(s._br(pc),0);op=a(fu,x(pp,rl(pp,128)));E1=W1=H1=n1=E2=W2=H2=n2=0
     while N(fu):
      lo,l=_flk(s.m,fu,6);fu=x(fu,lo);ba=x(ba,lo);lv=B(lv,1);S(fs,nf,l);nf=I(nf)
      if N(a(op,lo)):
       wv=wl(M28,l);l2=r(lo,fl(lo,128));w2=r(wv,rl(wv,128))
       if z(E1)or z(a(w2,W1)):E1,W1,H1,n1=s._pkb(E1,W1,H1,n1,l2,w2,l)
       elif z(E2)or z(a(w2,W2)):E2,W2,H2,n2=s._pkb(E2,W2,H2,n2,l2,w2,l)
       else:s._dre(pc,E1,H1);E1,W1,H1,n1=E2,W2,H2,n2;E2,W2,H2,n2=l2,w2,l,8
     if N(E1):s._dre(pc,E1,H1)
     if N(E2):s._dre(pc,E2,H2)
  cp(G_G7,"g7")
  if N(lv):
   s.s2a=1;s.s2s=(cu,i2,ba,lv,nf)
   if E(cu,sv):s.bank(2,sv)
   else:s._swd(cu,sv)
  else:
   s.s2a=0
   if Q(fn,2):s.bank(1,sv)
  s.qn=0
 def iter1(s):
  a,r,x,n,A,_,L,S,z,N,T,G,_,Q,I=s._o;cp,pk=s.cap,s._pkb;s._step(s.cur);s.cur=x(s.cur,1);s.it=I(s.it);n0=s.dp
  if Q(n0,ONES):
   ht=n(n0);s.u0=r(s.u0,ht);s.i2=s.m.fsl(s.it,20);s.ip=A(s.i2,1<<20);G1=W1=H1=n1=G2=W2=H2=n2=G3=W3=H3=n3=G4=W4=H4=n4=0
   while 1:
    lo,l=_flk(s.m,ht,7);ht=x(ht,lo);wl=s.m.vrl(M23,l)
    if z(G1)or z(a(wl,W1)):G1,W1,H1,n1=pk(G1,W1,H1,n1,lo,wl,l)
    elif z(G2)or z(a(wl,W2)):G2,W2,H2,n2=pk(G2,W2,H2,n2,lo,wl,l)
    elif z(G3)or z(a(wl,W3)):G3,W3,H3,n3=pk(G3,W3,H3,n3,lo,wl,l)
    elif z(G4)or z(a(wl,W4)):G4,W4,H4,n4=pk(G4,W4,H4,n4,lo,wl,l)
    else:cp(G_G1,"g1");s.hg(G1,H1);G1,W1,H1,n1=G2,W2,H2,n2;G2,W2,H2,n2=G3,W3,H3,n3;G3,W3,H3,n3=G4,W4,H4,n4;W4,G4,H4,n4=wl,lo,l,8
    if z(ht):break
   cp(G_G1,"g1");s.hg(G1,H1)
   if N(G2):cp(G_G1,"g1");s.hg(G2,H2)
   if N(G3):cp(G_G1,"g1");s.hg(G3,H3)
   if N(G4):cp(G_G1,"g1");s.hg(G4,H4)
   Rc=s._br(s.cur);nd=s.dp;j=20
   while T(j,NB):S(Rc,j,a(L(Rc,j),nd));j=I(j)
   if G(s.qn,P.QFULL):s.stage2()
  if z(a(s.it,P.CUTP-1)):cp(G_G2,"g2");s.cutscan()
 def cap(s,R,k=""):
  m=s.m;w=s.wmax
  if w is not None:
   if s.check and s.gR is not None:
    db,dc,dv,dh=m.ob-s.gl[0],m.oc+13-s.gl[1],m.ov-s.gl[2],m.oh-s.gl[3]
    assert db<=s.gR[0]and dc<=s.gR[1]and dv<=s.gR[2]and dh<=s.gR[3],(s.gk,k,(db,dc,dv,dh),s.gR)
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

K4_SETUP=_K4_BUILD_OPS+96000;K4_SETUP_PRICED=50000000
K4_MEM=32*(table_words()+P.QCAP+256+P.WHEEL+128+128+(P.DSLOTS>>2)+(P.DSLOTS>>8)+3*NB+161+92+32+288+18*K4_BLKS+K4_BLKS+64+7+4+64+256+28+128+9+39+8+8+16+4+4+4+4+4+32)+250000
K4_DRV=64;GB_B,GB_C,GB_V,GB_H=(3547291317976919329104630912840,4145530847543045509336603681686,217991508472432461072457658298,2283397485293373818703330);K4_BW=16789687377323030759815
def k4_drive(oracle,nw=0,win=P.WIN,wmax=None):
 nw=nw or K4_BW;wm=WMAX_CAP if wmax is None else wmax;A=Attack(win=win,oracle=oracle,check=False,k4=True,screen=1,wmax=wm);dm=Mach();sb=sc=sv=sh=i=0;wb,wc,wv,wh=wm
 while dm.jlt(i,nw):
  if dm.jlt(GB_B,dm.ad(sb,wb))or dm.jlt(GB_C,dm.ad(sc,wc))or dm.jlt(GB_V,dm.ad(sv,wv))or dm.jlt(GB_H,dm.ad(sh,wh)):break
  A.reset_window(dm,wm);A.run_window();m=A.m;sb=dm.ad(sb,m.ob);sc=dm.ad(sc,m.oc);sv=dm.ad(sv,m.ov);sh=dm.ad(sh,m.oh)
  if dm.jnz(A.success):return 1,A.msg_a,A.msg_b,(sb,sc,sv,sh),dm.oc
  i=dm.ic(i)
 return 0,None,None,(sb,sc,sv,sh),dm.oc

# KAT HARNESS
R_,rg,en,ib,sp_=random.Random,range,enumerate,int.from_bytes,struct.pack;gb=lambda r,n=32:r.getrandbits(n);r8=lambda r:[gb(r)for _ in rg(8)];_DM=Mach();_SC={};_B=([0]*16,[0]*16,[0]*6,[0]*16,[0]*16,[0]*16,[0]*16,[0]*4)
class Sw:
 def __init__(w,L):w.L=L;w.o=((1<<(64*L))-1)//((1<<64)-1);w.m=M*w.o
 bc=lambda w,c:(c&M)*w.o;rnd=lambda w,r:gb(r,64*w.L)&w.m;neg=lambda w,z:((z&w.m)^w.m)+w.o;get=lambda w,x,i:(x>>(64*i))&M
 _r=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^((x>>c)|(x<<(32-c))))&w.m;_s=lambda w,x,a,b,c:(((x>>a)|(x<<(32-a)))^((x>>b)|(x<<(32-b)))^(x>>c))&w.m
 S1=lambda w,e:w._r(e,6,11,25);S0=lambda w,a:w._r(a,2,13,22);s1=lambda w,u:w._s(u,17,19,10);s0=lambda w,v:w._s(v,7,18,3)
 def zero(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;o=[]
  while f:lo=f&-f;o.append((lo.bit_length()-1)>>6);f^=lo
  return o
_rr=lambda x,k:((x>>k)|(x<<(32-k)))&M;S0=lambda x:_rr(x,2)^_rr(x,13)^_rr(x,22);S1=lambda x:_rr(x,6)^_rr(x,11)^_rr(x,25);s0=lambda x:_rr(x,7)^_rr(x,18)^(x>>3);s1=lambda x:_rr(x,17)^_rr(x,19)^(x>>10);CH=lambda e,f,g:(e&f)^((~e)&g&M);MAJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
inF=_DM.iF;k2=lambda w:[(a+b)&M for a,b in zip(w,K4_DL)];consts=lambda c:consts_m(_DM,c)[:6]
kw=lambda c,a0,a1,a2,a3:(lambda w:(kw_m(_DM,c,a0,a1,a2,a3,[0]*12,[0]*16,w),w)[1])([0]*16);S_=lambda i:_SD[_SO[i]:_SO[i]+_SN[i]];_ac=lambda m:[K4_GI[f*16+b]for f in rg(4)for b in rg(16)if(m>>b)&1]
def traj(c,w16,n=39):
 w=[*w16]
 for i in rg(16,n):w.append((w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M)
 A,E=[*c[3::-1]],[*c[7:3:-1]]
 for r in rg(n):t=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M;A.append((t+S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1]))&M);E.append((A[r]+t)&M)
 return A,E,w
_fs=lambda x,c:(s0(x)-x)&M if x&1 else(c[0]+S0(x)+MAJ(x,c[2],c[3])+S1((x+c[1])&M)+CH((x+c[1])&M,c[4],c[5])-x)&M
_dcmp=lambda v:sum(((v>>j)&1)<<k for k,j in en(j for j in rg(32)if j not in(22,23,24,28)))
def _a1(c,a0,u):e=(c[3]+a0-S0(c[0])-MAJ(c[0],c[1],c[2]))&M;return(u+S0(a0)+MAJ(a0,c[0],c[1])+S1(e)+CH(e,c[4],c[5])+c[6]+K[1])&M
def _h4(a2,a3,fb):_,_,e1,t6,v0=_k4v_m(_DM,a3);e0=(a2+t6)&M;return int((e1&R2_MASK)==(E11_BASE&R2_MASK)and inF((K4_W11C-a3)&M,D11,T11)and not((e0^e1)>>30)&1 and((MAJ(T124_A[0],a3,a2)-CH(T124_E[0],e1,e0))&M)==fb and inF((v0-a2)&M,D10,T10))
_ma=lambda z:(z&0x077FEFFF)|((z&(1<<12))<<16)|((z&(1<<23))<<7)|((z&(1<<27))<<4)|((z&2)<<28)
def _mu(z,u_):a,b,c,d=u_;q=(z>>8)&1;return(z&0x0BF7DFFF)|((z&(1<<13))<<15)|((z&(1<<19))<<10)|((z&(1<<26))<<5)|((((z>>2)&1)^q^a)<<13)|((((z>>15)&1)^q^b)<<19)|((((z>>9)&1)^q^c)<<26)|((q^d)<<30)
PIN={16:0x9776869e,17:0x771adf7e};M8,M9=0xCC19E60C,0xF9983C0F;_CAT={18:"=u"+"="*30};_CET={18:"0=======0=====100==000=0=======0",19:"============u=============n=====",20:"======uu=======u================",22:"=u"+"="*30,23:"=0"+"="*30}
_LIN=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0));_KR=0
_cl=lambda s:(lambda f:(f("01un"),f("1u"),M,f("un")))(lambda p:sum((1<<(31-i))*(c in p)for i,c in en(s)))
def _ik():
 global _KR,_mx,BA,BE,CA,CE,DT,_EQ,_Cr,_Er,_NF
 if _KR:return
 _mx=tuple((M_PUB[i]-K4_DL[i])&M for i in rg(16));BA,BE,_=traj(CV_PUB,_mx);CA,CE,_=traj(CV_PUB,M_PUB);DT=[(BA[t+4]^CA[t+4],BE[t+4]^CE[t+4])for t in rg(39)]
 _EQ=_cl("="*32);_Cr={t:_cl(_CAT.get(t,"="*32))for t in rg(18,24)};_Er={t:_cl(_CET.get(t,"="*32))for t in rg(18,24)};_NF={t:bin(_Er[t][0]).count("1")for t in _Er};_KR=1
_ft=lambda cv,w:(lambda x,y:next((t for t in rg(16,39)if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DT[t]),39))(traj(cv,w,39),traj(cv,k2(w),39))
def _bv(xa,xe,w):
 A={r:xa[r+4]for r in rg(12,16)};E={r:xe[r+4]for r in rg(12,16)}
 for i in rg(15,-1,-1):A[i-4]=(E[i]-A[i]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M;E[i-4]=(E[i]-A[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i]-w[i])&M
 return[A[-1],A[-2],A[-3],A[-4],E[-1],E[-2],E[-3],E[-4]],A
def _xd(w):
 w=[*w];w[1]=(W17PUB-s1(w[15])-w[10]-s0(w[2]))&M;w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M;cv,_=_bv(BA,BE,w);At,Et,_=traj(cv,w,21);Bt,Ft,_=traj(cv,k2(w),21)
 f=lambda t:(At[t]^Bt[t],Et[t]^Ft[t])==DT[t-4];return int(f(22))*(1+int(f(23)))
def _mb(mk,D,T,dm=0):
 o=[];s=0
 while 1:
  if inF(s,D,T)and(not dm or((s>>12)&1==0 and(s>>23)&1 and(s>>27)&1 and((s>>1)^(s>>29))&1==0)):o.append(s)
  s=(s-mk)&mk
  if s==0:return o
def _tr(ED,l,fn):
 sd=next(s<<7 for s in rg(3)if fn(0,s<<7));a2=0
 for i in rg(32):
  for x,ns,pm in ED[i][sd]:
   if(pm>>l)&1 and fn(i+1,ns):a2|=x<<i;sd=ns;break
 return a2
def _dpb(fb,cs):
 L=(1<<len(cs))-1;V=[(v0,t6,a3,e1)for _,a3,e1,t6,v0 in(_k4v_m(_DM,a)for a in cs)]
 PL=[[sum(((rw[q]>>b)&1)<<l for l,rw in en(V))for q in rg(4)]for b in rg(32)];F=[[0]*384 for _ in rg(33)];ED=[[()]*384 for _ in rg(32)]
 for sd in S_(32):F[32][sd]=L
 for i in rg(31,-1,-1):
  F1,Fi,K_,T_,A7,E1=F[i+1],F[i],*PL[i]
  for sd in S_(i):
   ac=0;el=[]
   for x in(0,1):
    for k in rg(_k4st_m(_DM,i,sd,x,K_,T_,A7,E1,L,fb,_B)):
     ns,qv=_B[0][k],_B[1][k]&F1[_B[0][k]]
     if qv:ac|=qv;el.append((x,ns,qv))
   Fi[sd]=ac;ED[i][sd]=el
 return F,ED
_t1=lambda F,ED,l:_tr(ED,l,lambda r,st:(F[r][st]>>l)&1)
def _gp(hi,gi,one=0):
 key=(hi,gi,one)
 if key in _SC:return _SC[key]
 fb=(hi<<22)|FIB_LO22
 if one and hi==163:
  F,ED=_dpb(fb,K4_Q_A3);f0=F[0][0]|F[0][128]|F[0][256]
  for g in rg(64):
   sh=g*32;ac=(f0>>sh)&M
   if ac:l=sh+(ac&-ac).bit_length()-1;_SC[(163,g,1)]=(_t1(F,ED,l),K4_Q_A3[l])
  return _SC[key]
 cs=K4_Q_A3[gi*32:gi*32+32];F,ED=_dpb(fb,cs)
 if one:ac=F[0][0]|F[0][128]|F[0][256];l=(ac&-ac).bit_length()-1;_SC[key]=(_t1(F,ED,l),cs[l])if ac else None;return _SC[key]
 cc,cd=[],[]
 for l in rg(32):
  dp=[[0]*384 for _ in rg(33)]
  for sd in S_(32):dp[32][sd]=(F[32][sd]>>l)&1
  for i in rg(31,-1,-1):
   for sd in S_(i):
    if(F[i][sd]>>l)&1:dp[i][sd]=sum(dp[i+1][ns]for _,ns,pm in ED[i][sd]if(pm>>l)&1)
  cc.append(dp[0][0]+dp[0][128]+dp[0][256]);cd.append(dp)
 tg=sum(cc)
 if not tg:_SC[key]=(cs,0,None);return _SC[key]
 def sp(r_):
  u=[r_.randrange(tg)];l=0
  while u[0]>=cc[l]:u[0]-=cc[l];l+=1
  dp=cd[l]
  def fn(r,st):
   c=dp[r][st]
   if u[0]<c:return 1
   u[0]-=c;return 0
  return _tr(ED,l,fn),cs[l]
 _SC[key]=(cs,tg,sp);return _SC[key]
class _St:pass
def _cp(s):n=_St();n.a,n.e,n.w,n.A,n.E,n.W=s.a[:],s.e[:],s.w[:],s.A[:],s.E[:],s.W[:];return n
_wd=lambda s,u:s1(s.W[u-2])-s1(s.w[u-2])+s.W[u-7]-s.w[u-7]+K4_DL[u-16]+s0(s.W[u-15])-s0(s.w[u-15])
def _rc(s,i,ax,ex,ay,ey,d):a,e,A,E=s.a,s.e,s.A,s.E;rx=a[i-4]+e[i-4]+S1(ex)+CH(ex,e[i-2],e[i-3]);ry=A[i-4]+E[i-4]+S1(ey)+CH(ey,E[i-2],E[i-3]);return-a[i-4]+S0(ax)+MAJ(ax,a[i-2],a[i-3]),rx,ry-rx+d,-A[i-4]+S0(ay)+MAJ(ay,A[i-2],A[i-3])
def _sc(s,t):i=t+4;d=_wd(s,t);cx,rx,de,cy=_rc(s,i,s.a[i-1],s.e[i-1],s.A[i-1],s.E[i-1],d);return cx&M,(rx+K[t])&M,de&M,(de+cy-cx)&M,d&M,cy&M
def _sr(s,t,ex):cx,rx,de,_,d,cy=_sc(s,t);i=t+4;s.e[i]=ex;s.w[t]=(ex-rx)&M;s.a[i]=(ex+cx)&M;s.E[i]=(ex+de)&M;s.W[t]=(s.w[t]+d)&M;s.A[i]=(s.E[i]+cy)&M
def _dk(c,D):
 m,v,dm,d=c;cs=1
 for b in rg(32):
  ns=0;db=(D>>b)&1
  for ci in(0,1):
   if(cs>>ci)&1:
    for xb in(0,1):
     if((m>>b)&1 and xb!=(v>>b)&1)or((dm>>b)&1 and db^ci!=(d>>b)&1):continue
     ns|=1<<((xb&db)|(xb&ci)|(db&ci))
  cs=ns
  if not cs:return 0
 return 1
_ck=lambda c,x,y:(x&c[0])==c[1]and((x^y)&c[2])==c[3]
def _rk(s,t,xw,ex,ax,yw,ye,ay):
 if not(_ck(_Cr[t],ax,ay)and _ck(_Er[t],ex,ye)and _ck(_EQ,xw,yw)):return 0
 if t!=18:return 1
 g=lambda k,r,b:((ax if k==0 else ex)if r==18 else(s.a if k==0 else s.e)[r+4])>>b;return all(((g(a,b,c)^g(d,e,f))&1)==df for a,b,c,d,e,f,df in _LIN)
_l1=lambda s,t,ex,ax,ye,ay:(lambda d:0 if d else(lambda cx,_,de,cy:_dk(_Cr[t+1],(de+cy-cx)&M)and _dk(_Er[t+1],de&M))(*_rc(s,t+5,ax,ex,ay,ye,d)))(_wd(s,t+1)&M)
def _cd(s,t,nb,sw,r_):
 cx,rx,de,da,dw,cy=_sc(s,t)
 if dw:return[]
 mA,vA,_,dA=_Cr[t];mE,vE,_,dE=_Er[t];nx=t<23;m,bc,S0v,S1v=sw.m,sw.bc,sw.S0,sw.S1;a,e,A,E=s.a,s.e,s.A,s.E;i=t+4;DE,CX,DA,NM,VE,Dc,MA,VA,Ac=map(bc,(de,cx,da,~mE,vE,dE,mA,vA,dA))
 if nx:CD,CN,e1,e2,f1,f2,a1,a2,b1,b2=map(bc,(A[i-3]+E[i-3]-a[i-3]-e[i-3]+_wd(s,t+1),a[i-3]-A[i-3],e[i-1],e[i-2],E[i-1],E[i-2],a[i-1],a[i-2],A[i-1],A[i-2]))
 gd,o=[],[]
 for _ in rg(nb):
  ex=(sw.rnd(r_)&NM)|VE;ey=(ex+DE)&m;ax=(ex+CX)&m;ay=(ax+DA)&m;bd=(ex^ey^Dc)|((ax&MA)^VA)|(ax^ay^Ac)
  if nx:du=(CD+S1v(ey)+(f2^(ey&(f1^f2)))+sw.neg(S1v(ex)+(e2^(ex&(e1^e2)))))&m;bd|=(du+S0v(ay)+((ay&(b1|b2))|(b1&b2))+sw.neg(S0v(ax)+((ax&(a1|a2))|(a1&a2)))+CN)&m
  gd+=[sw.get(ex,q)for q in sw.zero(bd)]
 w2=0 if t>=22 else(s.W[t-5]-s.w[t-5]+K4_DL[t-14]+s0(s.W[t-13])-s0(s.w[t-13]))&M
 for ex in gd:
  xw,ax,ey=(ex-rx)&M,(ex+cx)&M,(ex+de)&M;ay=(ey+cy)&M
  if not w2 and _rk(s,t,xw,ex,ax,xw,ey,ay)and(not nx or _l1(s,t,ex,ax,ey,ay)):o.append(ex)
 return o
def _s0(w12=None):
 s=_St();s.a,s.e,s.A,s.E=[[0]*43 for _ in rg(4)];mx=[*_mx]
 if w12 is not None:mx[12:16]=[*w12]
 s.w=mx+[0]*23;s.W=[(a+b)&M for a,b in zip(mx,K4_DL)]+[0]*23;s.a[15:20],s.e[15:20],s.A[15:20],s.E[15:20]=BA[15:20],BE[15:20],CA[15:20],CE[15:20]
 for t in(16,17):_sr(s,t,PIN[t])
 return s
_SM={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)}
def _smc(r_,w12=None,np_=100):
 Pt=[_s0(w12)]*np_;l2=0.0;SW={}
 for t in rg(18,24):
  L,nb=_SM[t];sw=SW.setdefault(L,Sw(L));pl=[(pi<<32)|ex for pi,p in en(Pt)for ex in _cd(p,t,nb,sw,r_)]
  if not pl:return None,None
  l2+=math.log2(len(pl)/(np_*nb*L))-_NF[t];P2=[]
  for _ in rg(np_):e=pl[r_.randrange(len(pl))];s2=_cp(Pt[e>>32]);_sr(s2,t,e&M);P2.append(s2)
  Pt=P2
 return Pt,l2
def _fin(s,sw,x8,x9):
 m,bc,S0v,S1v,s0v,s1v=sw.m,sw.bc,sw.S0,sw.S1,sw.s0,sw.s1
 if not hasattr(sw,"kp"):sw.kp=(bc(D8),bc(D9),[*map(bc,K)])
 k8,k9,kb=sw.kp;xw=[*map(bc,s.w[:24])]+[0]*15;yw=[*map(bc,s.W[:24])]+[0]*15;xw[8],xw[9]=x8,x9;yw[8],yw[9]=(x8+k8)&m,(x9+k9)&m
 u=[*map(bc,s.a[27:23:-1]+s.e[27:23:-1])];v=[*map(bc,s.A[27:23:-1]+s.E[27:23:-1])]
 for t in rg(24,39):
  for w in(xw,yw):w[t]=(s1v(w[t-2])+w[t-7]+s0v(w[t-15])+w[t-16])&m
  k=kb[t]
  for q,wt in((u,xw[t]),(v,yw[t])):a,b,c,d,e,f,g,h=q;t1=h+S1v(e)+(g^(e&(f^g)))+k+wt;t2=S0v(a)+((a&(b|c))|(b&c));q[:]=[(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g]
 x=0
 for a,b in zip(u,v):x|=a^b
 return sw.zero(x)
def _vs(s,w8,w9):
 xw=s.w[:];xw[8],xw[9]=w8,w9
 for t in rg(23,15,-1):xw[t-16]=(xw[t]-s1(xw[t-2])-xw[t-7]-s0(xw[t-15]))&M
 w=xw[:16];cv,A=_bv(s.a,s.e,w);return _c39_w(cv,w)==_c39_w(cv,k2(w)),(A[0]&1)*2+(w[1]&1),cv,w,(A[0],A[1],A[2],A[3])
_orc=lambda sd:(lambda r:lambda:sum(gb(r)<<(32*k)for k in rg(8)))(R_(sd))
def _pa(cv,sd):
 r_=R_(sd)
 for hi,gi in[(163,g)for g in rg(64)]+[(h,K4_GI[(FIB_MASK[h]&-FIB_MASK[h]).bit_length()-1])for h in KEPT_HIS]:
  fb=(hi<<22)|FIB_LO22;a2,a3=_gp(hi,gi,1);assert _h4(a2,a3,fb)==1
  a0,a1=gb(r_)&~1,gb(r_);W0=kw(cv,a0,a1,a2,a3);e0=(a0+consts(cv)[1])&M;e1=(cv[2]+a1-S0(a0)-MAJ(a0,cv[0],cv[1]))&M
  wb=(-S0(a1)-MAJ(a1,a0,cv[0])-cv[5]-S1(e1)-CH(e1,e0,cv[4])-K[2])&M;ut=(K4_Q_KAP[gi]+W17PUB+a2-s0((a2+wb)&M))&M;cp=[*cv];cp[6]=(cv[6]+W0[1]-ut)&M;Wp=kw(cp,a0,a1,a2,a3);wt=(C9_BASE+fb-a1)&M
  assert Wp[1]==ut and expand_w17_m(_DM,Wp)==W17PUB and Wp[9]==wt;A=Attack(1<<16,_orc(1),1,1,0);A.cv_w=cp;A.cw,A.eb,A.c0,A.c1,A.c4,A.c5=consts(cp);A.k4q(a0,a1,ut,wt,FIB_MASK[hi]);assert A.st[5]>=1
 return 64,20
def _dfg(r_):
 wt=[REACH_DIST[h]*FIB_EN[h]for h in KEPT_HIS];u=r_.randrange(sum(wt));k=0
 while u>=wt[k]:u-=wt[k];k+=1
 hi=KEPT_HIS[k];ac=_ac(FIB_MASK[hi])
 while 1:
  gi=r_.choice(ac);cs,tt,sp=_gp(hi,gi)
  if tt:return hi,gi,cs,sp
_rw=lambda i,o=None:{"trial":i,"message_a_hex":None,"message_b_hex":None,**({"observations":o}if o else{})}
_tk=lambda cv,W:(lambda a,b:int(a[0][16:20]==BA[16:20]and a[1][16:20]==BE[16:20]and b[0][16:20]==CA[16:20]and b[1][16:20]==CE[16:20]))(traj(cv,W,16),traj(cv,k2(W),16))
def _run_tr(req):
 _ik();sf=int(_c39_w(CV_PUB,_mx)==_c39_w(CV_PUB,M_PUB))
 m1=Mach();q1=stage1_sfs_step(m1,CV_PUB,[*_mx],[0]*16,[0]*16);s1o=m1.ob+m1.oc+m1.ov;m2=Mach();stage2_t124_step(m2,E11_BASE,0,K4_W11C,K4_C11);s2o=m2.ob+m2.oc+m2.ov
 assert sf==q1==1 and m1.oh==2 and s1o<=2812 and s2o<=256 and(K4_NG,K4_NC,K4_BLKS,K4_UPREF,K4_EPREF)==(64,2048,34,8320,12928)and len(KEPT_HIS)==20 and FIB_EN[162]==62955816 and K4_SETUP<=K4_SETUP_PRICED and K4_MEM<=(1<<20)
 sv=sw9=st_=0;f3=(163<<22)|FIB_LO22;a0,u=0x12345678,0x9abcdef1;a1=_a1(CV_PUB,a0,u)
 for gi in rg(64):a2,a3=_gp(163,gi,1);sv+=_h4(a2,a3,f3);W=kw(CV_PUB,a0,a1,a2,a3);sw9+=W[9]==((C9_BASE+f3-a1)&M);st_+=_tk(CV_PUB,W)
 p6,p2=_pa(CV_PUB,7);rows=[]
 for t in req["trials"]:
  i=t["trial"];r_=R_(int(t["seed"][:16],16));obs=None
  if i==0:obs=dict(sfs_collision=sf,stage1_ops=s1o,stage1_oh=m1.oh,stage2_ops=s2o,groups=K4_NG,classes=K4_NC,blocks=K4_BLKS,unique_pref=K4_UPREF,kept_fibs=20,k4_mem_bytes=K4_MEM,k4_setup=K4_SETUP,sample_valid=sv,sample_w9_ok=sw9,sample_trail=st_,planted_64=p6,planted_20fib=p2)
  elif i<12:
   hi=KEPT_HIS[r_.randrange(20)];gi=r_.choice(_ac(FIB_MASK[hi]));a2,a3=_gp(hi,gi)[2](r_);cv=r8(r_);a0,u=gb(r_)&~1,gb(r_)|1;a1=_a1(cv,a0,u);W=kw(cv,a0,a1,a2,a3);c_=consts(cv);CA1=(cv[6]+K[1]-c_[0])&M;df=(_fs(a0,c_)-_fs(u,c_))&M
   obs=dict(hi=hi,group=gi,transplant_ok=_tk(cv,W),w1_ok=int(W[1]==u),w9_diff_cancel=int((((T124_C9-CA1)-a0-s0(u))&M)==(((C9_BASE+((FIB_CTR+df)&M))-a1)&M)))
  rows.append(_rw(i,obs))
 return rows
def _dc(A):d=set();o=A.claw;A.claw=lambda a,b:(d.add((_ma(b if a&1 else a),_mu(a if a&1 else b,(A.cu0,A.cu1,A.cu2,A.cu3)))),o(a,b))[1];return d
_ct=lambda m:(m.ob,m.oc,m.ov,m.oh)
def _run_ws(req):
 BIG=(1<<50,)*4;rows=[]
 for t in req["trials"]:
  i=t["trial"];sd=int(t["seed"][:16],16);obs=None
  if i<=1:
   wn=1<<(18+i);A=Attack(wn,_orc(sd),1,1,0,BIG);SL=[];DA=_dc(A)
   if i:
    co,eo,rm=A.cap,A.k4_eval,[0]*4
    def cp(R,k=""):
     x=co(R,k);c=_ct(A.m)
     for j in rg(4):rm[j]=max(rm[j],c[j]+R[j])
     return x
    A.cap=cp;A.k4_eval=lambda a0,a1,u,w9,m6:(lambda x:(SL.append((a0,u,tuple(rm))),x)[1])(eo(a0,a1,u,w9,m6))
   A.run_window();st,m=A.st,A.m;obs=dict(distinct_claws=len(DA),passed_f9=st[0],kept_f9=st[1],k4_lanes=st[3],k4_surv=st[4],k4_w17=st[6],ob=m.ob,oc=m.oc,ov=m.ov,oh=m.oh,gates=m.gates())
   if i==0:
    O=Attack(wn,_orc(sd),1,0,0,BIG);DO=_dc(O);O.run_window();assert(DO,O.st[0],O.st[1])==(DA,st[0],st[1])
    _,_,_,ct_,dv_=k4_drive(_orc(sd),1,1<<14,BIG);assert dv_<=K4_DRV and all(v>0 for v in ct_);p6,p2=_pa(A.cv_w,sd);assert(p6,p2)==(64,20);obs.update(off_inv_ok=1,drive_ok=1,drive_oc=dv_,planted_64=p6,planted_20fib=p2)
   else:
    W=tuple(max(SL[len(SL)//2][2][k]if SL else 0,A.ws_ops[k]+(200000 if k<3 else 10))for k in rg(4));C=Attack(wn,_orc(sd),0,1,0,W);CL=[];co_=C.k4_eval
    C.k4_eval=lambda a0,a1,u,w9,m6,o=co_,q=CL:(q.append((a0,u)),o(a0,a1,u,w9,m6))[1];C.run_window()
    assert all(v<=W[k]for k,v in en(_ct(C.m)))and CL==[(a,u)for a,u,stp in SL if all(stp[k]<=W[k]for k in rg(4))];obs.update(stamp_claws=len(SL),stamp_kept=len(CL),stamp_ok=1)
  elif i==2:r_=R_(sd);obs=dict(f8_n=256,f8_hits=sum(inF(kw(r8(r_),gb(r_)&~1,gb(r_),*sp_(r_))[8],D8,T8)for _ in rg(16)for sp_ in(_dfg(r_)[3],)for _ in rg(16)))
  elif i==3:
   r_=R_(sd);_,gi_,_,sp_=_dfg(r_);kp=K4_Q_KAP[gi_];w0=gb(r_);gs,sa,co=set(),set(),0
   while len(sa)<512:
    a2_=sp_(r_)[0]
    if a2_ not in sa:sa.add(a2_);g=(s0((a2_+w0)&M)-a2_-kp)&M;co+=g in gs;gs.add(g)
   obs=dict(eqg_n=512,eqg_uniq=len(gs),eqg_co=co)
  rows.append(_rw(i,obs))
 return rows
def _run_mate(req):
 _ik();eid=req["experiment_id"];p8,p9d,p9a=_mb(M8,D8,T8),_mb(M9,D9,T9,1),_mb(M9,D9,T9,0);sw=Sw(2048);n8,n9=sw.bc(~M8),sw.bc(~M9);pk=lambda v:ib(sp_("<2048Q",*v),"little")
 s0_=req["trials"][0]["seed"];Pk,l2=_smc(R_(f"{eid}|smc|{s0_}"),T124_W);assert Pk is not None;gr=R_(f"{eid}|grp|{s0_}");hi,gi,cs,sp=_dfg(gr);h2,g2,_,sp2=_dfg(gr);fb=(hi<<22)|FIB_LO22
 def arm(tag,p9,k4m):
  r_=R_(f"{eid}|{tag}|{s0_}");ht=c1=mt=mf8=t19=0;hd=hashlib.sha256();hc=[]
  for b in rg(100):
   s2=_cp(Pk[b])
   if k4m:a2,a3=sp(r_);v=kw([0]*8,0,0,a2,a3);s2.w[10:12]=v[10:12];s2.W[10:12]=[(v[10]+D10)&M,(v[11]+D11)&M]
   else:s2.w[12:16]=_mx[12:16];s2.W[12:16]=M_PUB[12:16]
   x8=pk(r_.choices(p8,k=2048))|(sw.rnd(r_)&n8);x9=pk(r_.choices(p9,k=2048))|(sw.rnd(r_)&n9)
   for l in _fin(s2,sw,x8,x9):
    ok,cl,cv,mw,A4=_vs(s2,sw.get(x8,l),sw.get(x9,l));assert ok;ht+=1;c1+=cl==1;hd.update(sp_("<24I",*(cv+mw)))
    if k4m:
     assert A4[2]==a2 and A4[3]==a3 and kw(cv,*A4)==mw and _ft(cv,mw)==39;hc.append(cv)
     for b3 in cs:
      if b3!=a3 and _h4(a2,b3,fb):
       mt+=1;um=kw(cv,A4[0],A4[1],a2,b3)
       if inF(um[8],D8,T8):
        mf8+=1;d=_ft(cv,um);assert d>=18
        if d>19:dd=(b3-a3)&M;assert((s0((mw[3]+dd)&M)-s0(mw[3])-dd)&M)!=0;t19+=1
  return ht,c1,mt,mf8,t19,ib(hd.digest()[:6],"big"),hc
 hk,c1k,mt,mf8,t19,dgk,hc=arm("k",p9d,1);xc=[0]*4
 for hi_,cv in en(hc):
  for am in(0,1):
   r=R_(f"{eid}|xc|{s0_}|{hi_}|{am}");uc=r8(r)if am else cv
   for _ in rg(32):b2,b3=sp2(r);W9=r.choice(p9d)|(gb(r)&~M9);a1=(kw(cv,0,0,b2,b3)[9]-W9)&M;W8=r.choice(p8)|(gb(r)&~M8);k8=kw(cv,0,a1,b2,b3)[8];d=_xd(kw(uc,(k8-((W8&~1)|(k8&1)))&M,a1,b2,b3));xc[am]+=d>0;xc[am+2]+=d>1
 lt=lambda h:{"log2_tail":round(l2+math.log2(h/204800),6)}if h else{};l2r=round(l2,6)
 o0=dict(hi=hi,group=gi,hits=hk,cls01=c1k,mates=mt,mates_f8=mf8,through19=t19,xc_n=32*len(hc),xa18=xc[0],xu18=xc[1],xa20=xc[2],xu20=xc[3],l2=l2r,digest48=dgk,**lt(hk))
 hp,c1p,_,_,_,dgp,_=arm("p",p9a,0);o1=dict(xc_hi=h2,xc_group=g2,hits=hp,cls01=c1p,l2=l2r,digest48=dgp,**lt(hp))
 return[_rw(t["trial"],o0 if t["trial"]==0 else o1 if t["trial"]==1 else None)for t in req["trials"]]
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"]
 rows=_run_tr(req)if eid=="r39-transplant-claw" else _run_ws(req)if eid=="r39k4-window-small" else _run_mate(req)if eid.startswith("r39-mate-")else None
 if rows is None:raise SystemExit(f"unknown experiment id: {eid}")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
