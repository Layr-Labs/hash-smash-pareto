import hashlib,json,sys
M=4294967295;F=65535;B31,CA,CE,APM=(2147483648,189600572,2326069274,2719220288);XA,MA19,A1,A2=(2719220288,571736640,33554496,538182144);ME20,E1,E2,ME19,DE18=(532992,512,532480,537133568,2147483136)
GM0,GV0,GM2,GV2,GV4=(1487475861,271127681,1352733844,270603392,1073742336);WT,WM1,WM2=(2664586116,1060732587,3926154149);DM1,DM2,DM3,DM4,DWL=(4009746432,167903232,2096905856,32874028,2198061440)
KT,KM1,KM2,KM3,KM4=(3835390401,3248222580,2614888103,2162078206,1925078388);VM0,VV0,VM1,VV1,VM2,VV2=(84172416,16797312,84180608,16801408,84164224,16793216);DC,KTR=(8192,8192)
C0=(71777214294589695,1085102592571150095,3689348814741910323,6148914691236517205);C1=(18374966859414961920,17361641481138401520,14757395258967641292,12297829382473034410)
def _st(A,B,C,D,i):
 f=A^B;b=A&B;g=C^D;c=C&D;h=f^g;a=f&g;e=b^c^a;j=b&c|a&(b^c);k=(h^i)&F;d=~h&i&F;return (k,(e^d)&F,(j^~e&d)&F)
def _bw_u(E,O,A,B,C,D,w,v,u):
 q,r,s=_st(A,B,C,D,w);p=q|q<<16;i=r|r<<16;n=s|s<<16;k=O&p;o=E&(M^p)|k;j=i^k;t=n^i&k;b=o&(M^t);c=o&t;d=b&(M^j);e=b&j;g=c&(M^j);h=c&j;a=d&F|h>>16|((e&F)<<16|d&4294901760)|(g&F|e>>16|((h&F)<<16|g&4294901760))<<32
 if u==0:
  for f,l,m in zip(v,(8,4,2,1),C0):
   if not f:
    a=(a|a>>l)&m
 else:
  for f,l,m in zip(v,(8,4,2,1),C1):
   if f:
    a=(a|a<<l)&m
 return a
def _bw_r(v,A,B,C,D,s,r,u):
 if u==0:
  for f,i,m in zip(r[::-1],(1,2,4,8),C0[::-1]):
   if not f:
    t=v&m;v=t|t<<i
 else:
  for f,i,m in zip(r[::-1],(1,2,4,8),C1[::-1]):
   if f:
    t=v&m;v=t|t>>i
 h,e,g=_st(A,B,C,D,s);j=v&F;k=v>>16&F;l=v>>32&F;n=v>>48&F;a=~g&~e&F;b=~g&e&F;c=g&~e&F;d=g&e&F;p=~h&F;q=p&(j&a|k&b|l&c|n&d);o=k&a|l&b|n&c|j&d;return q|(h&o)<<16|(p&o)<<32|(h&(l&a|n&b|j&c|k&d))<<48
def _ab(w,b):
 c,d,e,f,g,h,i,j,u,v,x,y,r=w;a=(u>>b&1,v>>b&1,x>>b&1,y>>b&1);t=F if r>>b&1 else 0;k=F if d>>b&1 else 0;o=F if c>>b&1 else k&(255 if a[0] else 65280);l=F if j>>b&1 else 0;p=F if i>>b&1 else l&(21845 if a[3] else 43690);m=F if f>>b&1 else 0
 q=F^(F if e>>b&1 else m&(3855 if a[1] else 61680));n=F if h>>b&1 else 0;s=F^(F if g>>b&1 else n&(13107 if a[2] else 52428));return (o,p,q,s,k,l,m,n,t,a)
def _fw(c,a,b,d,e):
 if d:
  return e^1
 t={3:(30,1),5:(28,0),20:(13,1),21:(17,1),22:(11,1),23:(17,0),28:(4,0),29:(4,0)}.get(a)
 if t:
  return (b>>t[0]^t[1])&1
 if c<2:
  if a==27:
   return (b>>21^1)&1
  if a==31:
   return (b>>2^b>>17)&1
  if c==1:
   if a==17:
    return (b>>15^1)&1
   if a==30:
    return b>>4&1
  return 2
 t={14:(19,1),16:(17,1),17:(15,1),25:(8,0),27:(6,0),30:(4,0)}.get(a);return (b>>t[0]^t[1])&1 if t else 1 if a==31 else 2
def _sc(a,w,b,m,n):
 c,d,e,f,i,j,k,l,g,h=_ab(w,b);E=a&F|a>>16&4294901760;O=a>>16&F|a>>32&4294901760
 if m>>b&1:
  return _bw_u(E,O,c,d,e,f,g,h,0) if not n>>b&1 else _bw_u(E,O,c^i,d^j,e^k,f^l,g,h,1)
 return _bw_u(E,O,c,d,e,f,g,h,0)|_bw_u(E,O,c^i,d^j,e^k,f^l,g,h,1)
def _t13(a,w,c,d):
 for b in range(13,32):
  a=_sc(a,w,b,c,d)
  if not a:
   return 0
 return 1
def _dfs(w,K,a0):
 I,J=(VM0,VV0) if K==0 else (VM1,VV1) if K==1 else (VM2,VV2);c=1<<32;t=[0]*33;v=[0]*33;t[0]=c
 for b in range(32):
  c=_sc(c,w,b,I,J);t[b+1]=c
  if not c:
   return 0
 e=t[32];v[32]=e
 for b in range(31,-1,-1):
  l,m,n,o,S,T,U,V,p,q=_ab(w,b)
  if I>>b&1:
   P=_bw_r(e,l,m,n,o,p,q,0) if not J>>b&1 else _bw_r(e,l^S,m^T,n^U,o^V,p,q,1)
  else:
   P=_bw_r(e,l,m,n,o,p,q,0)|_bw_r(e,l^S,m^T,n^U,o^V,p,q,1)
  e=t[b]&P;v[b]=e
 if not v[0]&1<<32:
  return 0
 x,y,z,A,B,C,D,E,W,X,Y,Z,r=w;a=g=G=0;d=[0]*33;d[0]=2
 while G<a0 and a>=0:
  G+=1
  if a==32:
   a-=1;g=g<<1&M;continue
  O=d[a];H=O>>6;f=_fw(K,a,g,I>>a&1,J>>a&1)
  if H>=(1 if f<2 else 2):
   a-=1
   if a>=0:
    g=g<<1&M
   continue
  s=O&63;d[a]=H+1<<6|s;R=f if f<2 else H;u=R^1;h=(W>>a&1)+u+(s>>5&1);i=(X>>a&1)+u+(s>>4&1);j=(Y>>a&1)+u+(s>>3&1);k=(Z>>a&1)+u+(s>>2&1);Q=6+(s&3)+(x>>a&1^y>>a&1&(h&1))+(D>>a&1^E>>a&1&(k&1))-(z>>a&1^A>>a&1&(i&1))-(B>>a&1^C>>a&1&(j&1))-(r>>a&1)
  if not Q&1:
   N=(Q>>1)-2&3;L=h>>1<<3|i>>1<<2|j>>1<<1|k>>1
   if v[a+1]>>(N<<4|L)&1:
    a+=1;d[a]=L<<2|N;g=g>>1|R<<31
 return G
def _mk(K):
 R=((1<<33*K)-1)//((1<<33)-1);a=lambda c:R*(c&M);b={n:(a((1<<32-n)-1),a((1<<n)-1),32-n) for n in (2,6,11,13,22,25)}
 return (K,R,a(M),R<<32,a(F),a(4294901760),b,tuple((a(x&M) for x in C0)),tuple((a(x&M) for x in C1)),tuple((a(x) for x in (255,65280,3855,61680,13107,52428,21845,43690))),a(CA+WT),a(CE+WT),a(KT+WT),a(KT+WT+B31),a(KM1+WM1),a(KM1+WM1+DM1),a(KM2+WM2),a(KM2+WM2+DM2),a(KM3),a(KM3+DM3),a(KM4),a(DM4),a(DWL),a(B31),a(DE18),a(M^(XA|GM0)),a(APM|GV0),a(M^MA19),a(A1),a(A2),a(M^(ME20|GM2)),a(E1|GV2),a(E2|GV2),a(M^ME19),a(ME19),a(GV4),(33*K+7)//8)
def _eval(S,u0,u1,u2,u3,u4,u5):
 K,R,MK,G,L16,H16,RM,M0,M1,LM,be,aw,bn,bo,ax,ay,az,b0,bl,b3,b4,au,av,at,bf,bq,br,bd,bb,bc,bi,bg,bh,bk,bj,bp,_=S;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 def rot(x,n):
  a,b,s=RM[n];return x>>n&a|(x&b)<<s
 S0=lambda x:rot(x,2)^rot(x,13)^rot(x,22);S1=lambda x:rot(x,6)^rot(x,11)^rot(x,25);sub=lambda a,b:(a|G)-b&MK;add=lambda a,b:a+b&MK;maj=lambda a,b,c:a&(b|c)|b&c;ch=lambda e,f,g:e&f^(MK^e)&g
 def stp(an,a0,a1,a2,e0,e1,e2,e3,kw):
  t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return (t1,sub(e0,t1),sub(sub(sub(t1,S1(e1)),ch(e1,e2,e3)),kw))
 def stA(an,a0,a1,a2,e0):
  t1=sub(an,add(S0(a0),maj(a0,a1,a2)));return (t1,sub(e0,t1))
 i=u0&bq|br;db=u1&bd;a5=db|bb;a6=db|bc;gb=u2&bi;a7=gb|bg;aa=gb|bh;hb=u3&bk;a8=hb|bj;ab=hb;H=u4|bp;W=add(H,bf);k=u5;P=k^at;aq=sub(be,S0(i));ao=sub(aq,maj(i,a5,k));ap=sub(aq,maj(i,a6,P));I=sub(aw,ao);Q=sub(aw,ap);X=sub(sub(sub(ao,S1(a7)),ch(a7,a8,W)),bn)
 Y=sub(sub(sub(ap,S1(aa)),ch(aa,ab,H)),bo);_,J,d=stp(i,a5,k,I,a7,a8,W,X,ax);_,T,h=stp(i,a6,P,Q,aa,ab,H,Y,ay);_,L,a9=stp(a5,k,I,J,a8,W,X,d,az);_,U,ad=stp(a6,P,Q,T,ab,H,Y,h,b0);_,N,a3=stp(k,I,J,L,W,X,d,a9,bl);_,V,a4=stp(P,Q,T,U,H,Y,h,ad,b3)
 b6,l=stA(I,J,L,N,X);b7,p=stA(Q,T,U,V,Y);_,m=stA(J,L,N,l,d);_,r=stA(T,U,V,p,h);_,j=stA(L,N,l,m,a9);_,o=stA(U,V,p,r,ad);b8=sub(N,add(S0(l),maj(l,m,j)));b9=sub(V,add(S0(p),maj(p,r,o)));ai=sub(sub(b6,S1(d)),b4);aj=sub(sub(b7,S1(h)),b4)
 rhs=add(sub(av,sub(sub(aj,ai),au)),sub(sub(p,S0(r)),sub(l,S0(m))));a1m=r&o;a1x=r^o;a2m=m&j;a2x=m^j;e1c=h&ad;e1e=MK^h;e2c=d&a9;e2e=MK^d;c1=add(sub(a4,b9),R);c2=add(sub(a3,b8),R);d1=add(a4,R);d2=add(a3,R)
 def stu(E,O,A,B,C,D,bm,ms,u):
  p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0=p1^p2;bu=p1&p2;k1=g1^g2^bu;k2=g1&g2|bu&(g1^g2);po=(s0^bm)&L16;gs=(L16^s0)&bm;t1=(k1^gs)&L16;t2=(k2^(L16^k1)&gs)&L16;p3=po|po<<16;bz=t1|t1<<16;c0=t2|t2<<16;iO=O&p3;ac=E&(MK^p3)|iO;u1=bz^iO;u2=c0^bz&iO;bs=ac&(MK^u2);bt=ac&u2
  bv=bs&(MK^u1);bw=bs&u1;bx=bt&(MK^u1);by=bt&u1;lo=bv&L16|by>>16&L16|((bw&L16)<<16|bv&H16);hi=bx&L16|bw>>16&L16|((by&L16)<<16|bx&H16)
  if u==0:
   for mk,sh,m0 in zip(ms,(8,4,2,1),M0):
    z=MK^mk;lo=lo&mk|(lo|lo>>sh&m0)&m0&z;hi=hi&mk|(hi|hi>>sh&m0)&m0&z
  else:
   for mk,sh,m0,m1 in zip(ms,(8,4,2,1),M0,M1):
    z=MK^mk;lo=lo&z|(lo|(lo&m0)<<sh)&m1&mk;hi=hi&z|(hi|(hi&m0)<<sh)&m1&mk
  return (lo,hi)
 def q(x,b):
  t=x>>b&R;return (t<<16)-t
 def sb(E,O,b,vm,vv):
  b1,b2,q1,q2,bm=(q(c1,b),q(c2,b),q(d1,b),q(d2,b),q(rhs,b));ms=(b1|b1<<16,b2|b2<<16,q1|q1<<16,q2|q2<<16);by,bu,bx,bt,bz,bv,bw,bs=(q(a1m,b),q(a1x,b),q(e2c,b),q(e2e,b),q(a2m,b),q(a2x,b),q(e1c,b),q(e1e,b));A0=by|(L16^by)&bu&(b1&l0f|(L16^b1)&lf0)
  B0=bx|(L16^bx)&bt&(q2&l55|(L16^q2)&laa);C0=L16^(bz|(L16^bz)&bv&(b2&l09|(L16^b2)&l90));D0=L16^(bw|(L16^bw)&bs&(q1&l33|(L16^q1)&lcc))
  if vm>>b&1:
   lo,hi=stu(E,O,A0,B0,C0,D0,bm,ms,0) if not vv>>b&1 else stu(E,O,A0^bu,B0^bt,C0^bv,D0^bs,bm,ms,1)
  else:
   l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^bu,B0^bt,C0^bv,D0^bs,bm,ms,1);lo=l0|l1;hi=h0|h1
  return (lo&L16|(hi&L16)<<16,lo>>16&L16|hi&H16)
 E=R<<16;O=0
 for b in range(12):
  E,O=sb(E,O,b,VM0,VV0)
 E0,O0=sb(E,O,12,VM0,VV0);ak,am=sb(E,O,12,VM1,VV1);al=E0|O0|(ak|am)
 if not al:
  return (0,0,0,0)
 hits=[]
 def fl(bs,bt,v):
  if bt-bs==1:
   hits.append(bs);return
  md=bs+bt>>1;sh=(md-bs)*33;lv=v&(1<<sh)-1;hv=v>>sh
  if lv:
   fl(bs,md,lv)
  if hv:
   fl(md,bt,hv)
 fl(0,K,al);ar=sy=b5=my=0
 for ba in hits:
  sh=ba*33;w=(a1m>>sh&M,a1x>>sh&M,a2m>>sh&M,a2x>>sh&M,e1c>>sh&M,e1e>>sh&M,e2c>>sh&M,e2e>>sh&M,c1>>sh&M,c2>>sh&M,d1>>sh&M,d2>>sh&M,rhs>>sh&M);y=0;ae=E0>>sh&M;ag=O0>>sh&M
  if ae|ag:
   Z=ae&F|(ag&F)<<16|ae>>16<<32|ag>>16<<48
   if _t13(Z,w,VM0,VV0):
    y+=_dfs(w,0,DC-y)
  af=ak>>sh&M;ah=am>>sh&M
  if af|ah and y<DC:
   Z=af&F|(ah&F)<<16|af>>16<<32|ah>>16<<48
   if _t13(Z,w,VM1,VV1):
    y+=_dfs(w,1,DC-y)
   if y<DC and _t13(Z,w,VM2,VV2):
    y+=_dfs(w,2,DC-y)
  if y>0:
   ar+=1;sy+=y;b5+=y*y
   if y>my:
    my=y
 return (ar,sy,b5,my)
def main():
 f=json.load(sys.stdin).get('trials',[]);S=_mk(KTR);h=S[2];b=S[-1];a=[]
 for g in f:
  e=int(g['trial']);c=hashlib.shake_256(b'r40-v18-h8-cg25:'+bytes.fromhex(g['seed'])).digest(6*b);u=[int.from_bytes(c[j*b:(j+1)*b],'little')&h for j in range(6)];k,l,d,i=_eval(S,*u)
  a.append({'trial':e,'message_a_hex':None,'message_b_hex':None,'observations':{'n':KTR,'sum_Y':l,'sum_Y2':d,'max_Y':i,'nonzero_count':k}})
 json.dump({'schema_version':1,'trials':a},sys.stdout,separators=(',',':'));sys.stdout.write('\n')
if __name__=='__main__':
 main()
