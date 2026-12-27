import hashlib,json,sys
M=0xFFFFFFFF;F=0xFFFF;B,CA,CE,XA=0x80000000,0xB4D133C,0x8AA5001A,0xA2140240;H6=F<<16;DC,KR=8192,8192
M9,A1,A2,M0,E1,E2,N9,DE=0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200;WT,W1,W2,D1,D2,D3,D4_,DL=0x9ED25B84,0x3F397EAB,0xEA045BA5,0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0x8303C180
KT,K1,K2,K3,K4=0xE49B69C1,0xC19BF174,0x9BDC06A7,0x80DEB1FE,0x72BE5D74;U0,W0,U1,Z1_,U2,Z2=0x5045E80,0x1004E80,0x5047E80,0x1005E80,0x5043E80,0x1003E80
C0=tuple(((1<<64)-1)//((1<<s)+1)for s in(8,4,2,1));C1=tuple(x<<s for x,s in zip(C0,(8,4,2,1)))
def _s(A,c,C,D,d,m=F):h,a,i,b=A^c,A&c,C^D,C&D;j,e=h^i,h&i;f,k=a^b^e,(a&b)|(e&(a^b));g=(m^j)&d;return(j^d)&m,(f^g)&m,(k^((m^f)&g))&m
def _u(E,O,A,t,C,D,v,w,u):
 l,p,q=_s(A,t,C,D,v);k,n,x=l|l<<16,p|p<<16,q|q<<16;c=O&k;d=(E&(M^k))|c;b,r=n^c,x^(n&c)
 j,s=d&(M^r),d&r;e,g,h,i=j&(M^b),j&b,s&(M^b),s&b
 a=((e&F)|(i>>16)|((g&F)<<16)|(e&H6))|(((h&F)|(g>>16)|((i&F)<<16)|(h&H6))<<32)
 for f,o,m in zip(w,(8,4,2,1),C1 if u else C0):
  if f==u:a=(a|(a<<o if u else a>>o))&m
 return a
def _r(v,A,q,C,D,r,s,u):
 for f,p,m in zip(s[::-1],(1,2,4,8),(C1 if u else C0)[::-1]):
  if f==u:t=v&m;v=t|(t>>p if u else t<<p)
 h,a,b=_s(A,q,C,D,r);i,j,k,l=v&F,(v>>16)&F,(v>>32)&F,(v>>48)&F;c,d,e,g=(~b&~a)&F,(~b&a)&F,(b&~a)&F,(b&a)&F;o=~h&F;n=(j&c)|(k&d)|(l&e)|(i&g)
 return(o&((i&c)|(j&d)|(k&e)|(l&g)))|((h&n)<<16)|((o&n)<<32)|((h&((k&c)|(l&d)|(i&e)|(j&g)))<<48)
def _ab(w,b):
 h,q,i,s,o,t,p,u,k,l,m,n,r=w;a=((k>>b)&1,(l>>b)&1,(m>>b)&1,(n>>b)&1);g=lambda v:F if(v>>b)&1 else 0;j,c,d,e,f=g(r),g(q),g(u),g(s),g(t)
 return g(h)or(c&(0xFF if a[0]else 0xFF00)),g(p)or(d&(0x5555 if a[3]else 0xAAAA)),F^(g(i)or(e&(0xF0F if a[1]else 0xF0F0))),F^(g(o)or(f&(0x3333 if a[2]else 0xCCCC))),c,d,e,f,j,a
def _fw(c,a,b,d,e):
 if d:return e^1
 t={3:(30,1),5:(28,0),20:(13,1),21:(17,1),22:(11,1),23:(17,0),28:(4,0),29:(4,0)}.get(a)or({17:(15,1),30:(4,0)}if c==1 else({14:(19,1),16:(17,1),17:(15,1),25:(8,0),27:(6,0),30:(4,0)}if c==2 else{})).get(a)
 if t:return((b>>t[0])^t[1])&1
 if c<2:return(((b>>21)^1)&1)if a==27 else((((b>>2)^(b>>17))&1)if a==31 else 2)
 return 1 if a==31 else 2
def _sc(a,w,b,n,o):
 d,e,c,g,j,k,l,m,h,i=_ab(w,b);E,O=(a&F)|((a>>16)&H6),((a>>16)&F)|((a>>32)&H6);f=lambda u:_u(E,O,d^(j if u else 0),e^(k if u else 0),c^(l if u else 0),g^(m if u else 0),h,i,u)
 return f((o>>b)&1)if(n>>b)&1 else f(0)|f(1)
def _t3(a,w,c,d):
 for b in range(13,32):
  a=_sc(a,w,b,c,d)
  if not a:return 0
 return 1
def _df(w,y,U):
 q,t=((U0,W0),(U1,Z1_),(U2,Z2))[y];i=1<<32;j=[0]*33;l=[0]*33;j[0]=i
 for b in range(32):
  i=_sc(i,w,b,q,t);j[b+1]=i
  if not i:return 0
 m=j[32];l[32]=m
 for b in range(31,-1,-1):
  G,H,n,I,V,W,X,Y,L,T=_ab(w,b);f=lambda u:_r(m,G^(V if u else 0),H^(W if u else 0),n^(X if u else 0),I^(Y if u else 0),L,T,u)
  m=j[b]&(f((t>>b)&1)if(q>>b)&1 else f(0)|f(1));l[b]=m
 if not(l[0]&(1<<32)):return 0
 J,Z,K,x2,R,y1,S,y2,N,O,P,Q,r=w;e=h=o=0;k=[0]*33;k[0]=2
 while o<U and e>=0:
  o+=1
  if e==32:e-=1;h=(h<<1)&M;continue
  C=k[e];p=C>>6;f=_fw(y,e,h,(q>>e)&1,(t>>e)&1)
  if p>=(1 if f<2 else 2):
   e-=1
   if e>=0:h=(h<<1)&M
   continue
  s=C&63;k[e]=((p+1)<<6)|s;E=f if f<2 else p;u=E^1;g=lambda v:(v>>e)&1
  a,x,c,d=g(N)+u+((s>>5)&1),g(O)+u+((s>>4)&1),g(P)+u+((s>>3)&1),g(Q)+u+((s>>2)&1)
  D=6+(s&3)+(g(J)^(g(Z)&(a&1)))+(g(S)^(g(y2)&(d&1)))-(g(K)^(g(x2)&(x&1)))-(g(R)^(g(y1)&(c&1)))-g(r)
  if not(D&1):
   A=((D>>1)-2)&3;z=((a>>1)<<3)|((x>>1)<<2)|((c>>1)<<1)|(d>>1)
   if(l[e+1]>>((A<<4)|z))&1:e+=1;k[e]=(z<<2)|A;h=(h>>1)|(E<<31)
 return o
def _mk(K):
 R=((1<<(33*K))-1)//((1<<33)-1);a=lambda c:R*(c&M);b={n:(a((1<<(32-n))-1),a((1<<n)-1),32-n)for n in(2,6,11,13,22,25)}
 return(K,R,a(M),R<<32,a(F),a(H6),b,tuple(a(x&M)for x in C0),tuple(a(x&M)for x in C1),tuple(a(x)for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)),tuple(a(x)for x in(CA+WT,CE+WT,KT+WT,KT+WT+B,K1+W1,K1+W1+D1,K2+W2,K2+W2+D2,K3,K3+D3,K4,D4_,DL,B,DE,M^(XA|G0),XA|V0,M^M9,A1,A2,M^(M0|G2),E1|V2,E2|V2,M^N9,N9,G4)),(33*K+7)//8)
def _ev(S,u0,u1,u2,u3,u4,u5):
 K,R,k,G,j,t,RM,M0_,M1_,LM,P_,_=S;l0,l1,l2,l3,l4,l5,l6,l7=LM;aT,eT,kL,kR,w1,r1,w2,r2,k3,r3,k4,d4,dL,sB,dE,xM,xV,aM,a1,a2,eM,Z,e2,h9,h1,u4_=P_
 D=lambda x,n:((x>>n)&RM[n][0])|((x&RM[n][1])<<RM[n][2]);L=lambda x:D(x,2)^D(x,13)^D(x,22);S1=lambda x:D(x,6)^D(x,11)^D(x,25)
 h=lambda a,b:((a|G)-b)&k;l=lambda a,b:(a+b)&k;mj=lambda a,b,c:(a&(b|c))|(b&c);ch=lambda e,f,g:(e&f)^((k^e)&g)
 def rl_(A,E,ks):
  for i,kw in enumerate(ks):t1=h(A[i],l(L(A[i+1]),mj(*A[i+1:i+4])));A.append(h(E[i],t1));E.append(h(h(h(t1,S1(E[i+1])),ch(*E[i+1:i+4])),kw))
  for i in(4,5,6):
   t1=h(A[i],l(L(A[i+1]),mj(*A[i+1:i+4])));A.append(h(E[i],t1))
   if i==4:t4=t1
  return t4,h(A[7],l(L(A[8]),mj(*A[8:11])))
 H=(u0&xM)|xV;db=u1&aM;gb=u2&eM;hb=u3&h9;J=u4|u4_;m=[aT,H,db|a1,u5];p=[aT,H,db|a2,u5^sB];r=[eT,gb|Z,hb|h1,l(J,dE)];s=[eT,gb|e2,hb,J]
 T4L,T7L=rl_(m,r,(kL,w1,w2,k3));T4R,T7R=rl_(p,s,(kR,r1,r2,r3));CL=h(h(T4L,S1(r[5])),k4);CR=h(h(T4R,S1(s[5])),k4)
 rh=l(h(dL,h(h(CR,CL),d4)),h(h(p[8],L(p[9])),h(m[8],L(m[9]))));N,P,Q,T,U,V,W,X=p[9]&p[10],p[9]^p[10],m[9]&m[10],m[9]^m[10],s[5]&s[6],k^s[5],r[5]&r[6],k^r[5]
 c1,c2,d1,d2=l(h(s[7],T7R),R),l(h(r[7],T7L),R),l(s[7],R),l(r[7],R)
 def tu(E,O,A,B_,C,D_,bm,ms,u):
  po,t1,t2=_s(A,B_,C,D_,bm,j);p3,q1,q2=po|po<<16,t1|t1<<16,t2|t2<<16;iO=O&p3;ac=(E&(k^p3))|iO;u1,u2=q1^iO,q2^(q1&iO)
  n2,y2=ac&(k^u2),ac&u2;m0,m1,m2,m3=n2&(k^u1),n2&u1,y2&(k^u1),y2&u1
  lo,hi=(m0&j)|((m3>>16)&j)|((m1&j)<<16)|(m0&t),(m2&j)|((m1>>16)&j)|((m3&j)<<16)|(m2&t)
  for mk,sh,z0,z1 in zip(ms,(8,4,2,1),M0_,M1_):
   z=k^mk;fn=(lambda v:(v&z)|(((v|((v&z0)<<sh))&z1)&mk))if u else(lambda v:(v&mk)|(((v|((v>>sh)&z0))&z0)&z));lo,hi=fn(lo),fn(hi)
  return lo,hi
 q=lambda x,b:(((x>>b)&R)<<16)-((x>>b)&R);mx=lambda a,c,d,e,f:a|((j^a)&c&((d&e)|((j^d)&f)))
 def sb_(E,O,b,vm,vv):
  b1,b2,q1,q2,bm=q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rh,b);ms=(b1|b1<<16,b2|b2<<16,q1|q1<<16,q2|q2<<16)
  x1,y1,z2,w2_,x2,y2,z1,w1_=q(N,b),q(P,b),q(W,b),q(X,b),q(Q,b),q(T,b),q(U,b),q(V,b)
  A0,B0,C0_,D0=mx(x1,y1,b1,l0,l1),mx(z2,w2_,q2,l6,l7),j^mx(x2,y2,b2,l2,l3),j^mx(z1,w1_,q1,l4,l5)
  fn=lambda u:tu(E,O,A0^(y1 if u else 0),B0^(w2_ if u else 0),C0_^(y2 if u else 0),D0^(w1_ if u else 0),bm,ms,u)
  if(vm>>b)&1:lo,hi=fn((vv>>b)&1)
  else:l0_,h0_=fn(0);l1_,h1_=fn(1);lo,hi=l0_|l1_,h0_|h1_
  return(lo&j)|((hi&j)<<16),((lo>>16)&j)|(hi&t)
 E,O=R<<16,0
 for b in range(12):E,O=sb_(E,O,b,U0,W0)
 E0,O0=sb_(E,O,12,U0,W0);I,O2=sb_(E,O,12,U1,Z1_);al=(E0|O0)|(I|O2)
 if not al:return 0,0,0,0
 hs=[]
 def fl(lo,hi,v):
  if hi-lo==1:hs.append(lo);return
  md=(lo+hi)>>1;sh=(md-lo)*33;lv=v&((1<<sh)-1);hv=v>>sh
  if lv:fl(lo,md,lv)
  if hv:fl(md,hi,hv)
 fl(0,K,al);nz=sy=s2=my=0;Y=lambda e,o:(e&F)|((o&F)<<16)|((e>>16)<<32)|((o>>16)<<48)
 for ix in hs:
  sh=ix*33;w=tuple((x>>sh)&M for x in(N,P,Q,T,U,V,W,X,c1,c2,d1,d2,rh));y=0;e0,o0=(E0>>sh)&M,(O0>>sh)&M
  if e0|o0 and _t3(Y(e0,o0),w,U0,W0):y+=_df(w,0,DC-y)
  Z,o1=(I>>sh)&M,(O2>>sh)&M
  if(Z|o1)and y<DC:
   c_=Y(Z,o1)
   if _t3(c_,w,U1,Z1_):y+=_df(w,1,DC-y)
   if y<DC and _t3(c_,w,U2,Z2):y+=_df(w,2,DC-y)
  if y:nz+=1;sy+=y;s2+=y*y;my=y if y>my else my
 return nz,sy,s2,my
def main():
 l=json.load(sys.stdin).get("trials",[]);S=_mk(KR);d=S[2];a=S[-1];b=[]
 for c in l:
  k=int(c["trial"]);g=hashlib.shake_256(b"r40-v17-h8-cg25:"+bytes.fromhex(c["seed"])).digest(6*a)
  f,i,h,e=_ev(S,*(int.from_bytes(g[j*a:(j+1)*a],"little")&d for j in range(6)))
  b.append({"trial":k,"message_a_hex":None,"message_b_hex":None,"observations":{"n":S[0],"sum_Y":i,"sum_Y2":h,"max_Y":e,"nonzero_count":f}})
 json.dump({"schema_version":1,"trials":b},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
main()
