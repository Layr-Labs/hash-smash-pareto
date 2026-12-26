from decimal import Decimal,localcontext;from fractions import Fraction as Fr;import hashlib,json,lzma,math,struct as st,sys;g,v,S=range,st.unpack_from,st.unpack;a=0xFFFFFFFF;ax=[0]*8+[0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000,0,0,0];an=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in g(2,170)if all(n%d for d in g(2,n))][:39]);av='67.736240'
def aw(d,e):
 b=0
 for c in d:a=ord(c);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(e,"big")
h=lzma.decompress(aw("XA[l*daq>gbX-c@/*@H$We.f~JHu6I_{9bH'P7MU~PvKhc0#i8Bt_gHWR$JQn1OI`>N?x*2k~go(6'a3Ue~Qe4^vS-vhba:x-.TKD<Rcqj(IN0POM0La?xmc&78NH(:*QM6x!>QjS<0wt%XW{`MzG<4&kINY[ZN*0<mk35XpQ{o&rehacf6b.GALwsKF/36|vcy(p<&,O[BPC>QTD?'phNzvlx[k(j[u#;blo7u}G1OuJJ0s,'nv@a>hLI~O#n_r`w2iRN9?#WBGaP<4/3k)1o}<xg+'<{E9JT8`~@TsD1-{O'797,8B'Dfgm{>qdtF;z!D5+1X~_WUO:Nm1oN@gr&wW/+$3QEGIs7:Ni!ZqQeLxaFamLU-+4D:f0i#<|Jfx'r;6lcoD;<0E)P,*v2<Z'VOK%tEn2otZu[*V,Am0H%:@l[9ytWJb<o74uqu,wF>X3D`L.xb*|;q0~#>d<YwT`[HxC9ka76MXi8~xy,stYv':M7&zHb$3Y&RG;}:aLygwBNHeokz/j>kyoxef(hdJcRYR;%F29a#(QrC411d<eV!r>D:J<,'V#ZWC~}29U}'LA}7MzC@gL_HV$67n3[Fna_q66D!1GW<+dv<>j$k%NCP1~3/|Ur1b4@^)$<O1T_%q`rZI:*+Tne'b/!Gj^G%4.'M.f?x*XrzJiC*Ig;~lCZXKlvL?dd6KeEhTC$Y^%hxA!{;g)$$q`9Ojww7|`5/9OJt']u~wWGI13h[/IYV%I!sls!Cy{i&?`$0kTsZQ)/|PwxbCdb1}}_dJrjM<A)9}9sv}-32p32WTsa]_R<C0^I5tU07St<E_+0W0gX[{80KMkfUMgtoH:z@Dom?(4rbiE*<cyo?|2}UK4]f;u}}Am?}).]j-PG^X()1'EbBhkB/@To!b/0MglzL|loV(Saoq_P<8d8:&d)M6MhjY]*gUn)$(>jjji,hIMY>c5kgslunKw'6O;m&7('('[v]S0)--;~{6jL{mP9iJ##5Jf`QY/Q0}c7Y_M/}5Q20ea;n<#xFjxDuD><M]4xb;)<TS(AeYY1_0}'9}lmUwM*S^MFIMW]a4K6kWb![&'V<mDRFPSAYt,2Zk'8F'5'1mRz-7a?w<F}r{XGNi+j7yj}o^p:NH$.h76P>np,[7$yu*x8ocBmyFz$GQaT)/e1&?hi@8zZ(,RhDd>bhXF5Dmbe?YBQ8iavqc0->>SfC5}^n[Gc7TUxzM9iOvKc&ma9KE_hHvvu]bU0$}eh|/RI&J$S5SU&9nRSLT%0rNiJfsWthpG;:ngG)_`ys8htV;G>W%G:H30.UCdFe<Od6U[+o,ko]0C6R!Q+/1':}w{(;$x2P]S`|Oy26&tTDeVa'AfhY,u&0jJIN]5&44>8?1+A6:+ydEiyJu.<>yqGKXj*#X/+77GQ$j7ZD'Qnup6nlQ9sRDa)hpl9dK7HJo0<<s&^!+esJqllksdfg{|m$z&9T_j3FA~O+$67Lh,ONt@1;u%Q~G.^d.cdMtH*X:]E&ySm8@w@}$*K>a,h>(qD^~-]/p{rT6he^qS{:07v`uy9ukrnkw?Ay8[0H7:Kxqz?dT-.lVK~ZOP$iz9()+I#`jQFRJ||8?o}baCpziBr{)?Tys_`BOc<KbmpZ7EGU|/I8VyPP]zb5_L{{p:/U`SCmbg:7Ylx7(3W5/O0'RM1Y`5w-s`MmHU4a{R~X3^s0KR`Yo8~l_8&#zBZ'+/&#@HnEcUk_{LmTa#>Z91GET9jor3@(/P4+WRu",1417),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1687];a8,az,I,T,C,G,A,ap,aD,N,a6,B,L,E,R,ay,W,w,a5,Z,a9,ak,ao,aC,ar,aj,af,Y,aa,a4=v("<30I",h,1032);a2=v("<8I",h,1248);aB,ac,ai=h[1280:1312],h[1312:1344],h[1344:].decode().split();ab=v("<18I",h,0);at=h[72:88];Q=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&a for b in ab for k in g(4));D=tuple(x for d in Q for x in(d,(d-2097152)&a));U=tuple((d^s,c<<14)for i in g(16)for d,c in(v('<IH',h,1152+6*i),)for s in(0,0x80000000));aE=tuple((v('>I',h,88+i)[0],h[92+i:124+i],h[124+i:172+i],h[172+i:204+i])for i in g(0,464,116));aG=tuple((*v('>2I',h,552+i),h[560+i:592+i],h[592+i:640+i],h[640+i:672+i])for i in g(0,480,120));j=lambda x,n:((x>>n)|(x<<(32-n)))&a;K=lambda x:j(x,2)^j(x,13)^j(x,22);l=lambda x:j(x,6)^j(x,11)^j(x,25);H=lambda x:j(x,7)^j(x,18)^(x>>3);o=lambda x:j(x,17)^j(x,19)^(x>>10);u=lambda x,y,z:((x&y)^((~x&a)&z))&a;q=lambda x,y,z:((x&y)^(x&z)^(y&z))&a
a7=lambda s,bs:sum(-(1<<b)if s&(1<<i)else 1<<b for i,b in enumerate(bs));r=lambda f,e:0 if not f else(e if f==1 else 1-e)
def m(j,o,p):c,f,e,k,b,h,g,i=j;d=(i+l(b)+u(b,h,g)+an[o]+p)&a;n=(K(c)+q(c,f,e))&a;return[(d+n)&a,c,f,e,(k+d)&a,b,h,g]
def ae(e,j):
 c=list(j)+[0]*23
 for b in g(16,39):c[b]=(o(c[b-2])+c[b-7]+H(c[b-15])+c[b-16])&a
 d=list(e);f=[];i=[]
 for h in g(39):d=m(d,h,c[h]);f.append(d[0]);i.append(d[4])
 return f,i,c,st.pack('>8I',*((e[b]+d[b])&a for b in g(8)))
def a3(b):return(((A+b)&a,C,I,a8,(E+b)&a,B,N,ap),((A+b)&a,G,T,az,(R+b)&a,L,a6,aD))
def F(b):c,d,e=(A+b)&a,(E+b)&a,(R+b)&a;g=(ak+(l(d)-l(E))+(u(d,B,N)-u(E,B,N)))&a;f=(K(c)+q(c,C,I)-a8)&a;return c,d,e,g,f
def ad(e,i):
 d,l,j,c,k=F(i);g=(c+e)&a;b=(c+k+e)&a;h=(a9+(u(g,j,L)-u(g,l,B)))&a
 if(Z+h)&a!=w:return 0
 f=(b+0x80000000)&a;m=((K(f)-K(b))+(q(f,d,G)-q(b,d,C)))&a;return int((h+m)&a==0)
def V(i,h,k,l,j,d):
 for e,(f,c)in enumerate(i):
  b=1<<(k+e);d|=b if(c&h).bit_count()&1 else 0
  for a in g(32):
   if a and(f>>a)&1:l[a]|=b
   if(c>>a)&1:j[a]|=b
 return d
def J(i):
 h=[]
 def e(a,g,d,c,f):
  if a==32:h.append((d,c,f));return
  j=(i>>a)&1
  if g==j:e(a+1,g,d,c,f)
  else:b=1<<a;e(a+1,0,d|b,c,f|b);e(a+1,1,d|b,c|b,f|b)
 e(0,0,0,0,0);return h
def P(p,k):
 l=~k&a;d={};j=[]
 for c in g(31):
  if not p>>c&1:continue
  i=1<<(c+6)%32|1<<(c+11)%32|1<<(c+25)%32;b=i&l;f=i&k;e=1<<c+1
  while b:
   h=b&-b
   if h in d:o,n,m=d[h];b^=o;e^=n;f^=m
   else:d[h]=(b,e,f);break
  if not b:j.append((e,f))
 return len(d),j
def M(w,v,h=None):
 m=0
 for e,d,u in w:
  if h is not None:
   if e&0x80000000 and d>>31&1!=h:continue
   e|=0x80000000;d=d|0x80000000 if h else d&0x7fffffff
  q=o(u);n=(q-v)&a
  if n&1:continue
  k=n>>1;p=q&0x7fffffff
  if k&~p:continue
  t=o(d);f={};l=1
  for b in g(31):
   if not p>>b&1:continue
   c=(1<<(b+17)%32|1<<(b+19)%32|(1<<b+10 if b+10<32 else 0))&~e;i=k>>b&1^t>>b&1
   while c:
    j=c&-c
    if j in f:s,r=f[j];c^=s;i^=r
    else:f[j]=(c,i);break
   if not c and i:l=0;break
  if l:m+=1<<32-e.bit_count()-len(f)
 return m
def X(V,T,a2,aa,a1=0,a8=0):
 a6=(w-Z-a9)&a;ae=(Z-w)&a;r=[];n=0
 for s in g(8):
  a4=(ae-a7(s,(9,18,29)))&a;k={32:1};h=[]
  for b in g(32):
   W,a3=((T>>b)&1)-((V>>b)&1),((L>>b)&1)-((B>>b)&1);H,ai,ab=(a6>>b)&1,(aa>>b)&1,(a4>>b)&1;l,K,J,Y,ag=(a2>>b)&1,(C>>b)&1,(G>>b)&1,aB[b],b==31;af=(((a8>>b)&1),)if(a1>>b)&1 else(0,1);p={};j={}
   for c,t in k.items():
    ac,a0,U,ad=(c>>5)-1,(c>>4)&1,(c>>3)&1,c&7
    for f in af:
     M=(W if f else a3)-ac
     if(M+4)&1!=H:continue
     d=(H-M)>>1
     if d< -1 or d>1:continue
     A=f+ai+a0;i=A&1;Q=i^ag;P=((i&l)^(i&K)^(l&K))+ab+U
     if P&1!=((Q&l)^(Q&J)^(l&J)):continue
     m=(((d+1)*2+(A>>1))*2+(P>>1))*8+(ad^(Y if i else 0));p[m]=p.get(m,0)+t;j[(c,f)]=m
   k=p;h.append(j)
   if not k:break
  if len(h)==32:
   I=sum(t for c,t in k.items()if c&7==s)
   if I:n+=I;r.append((h,{c:0 for c in k if c&7==s}))
 if not n:return 0,[],[]
 o=[i for _,i in r];x=[None]*32
 for b in g(31,-1,-1):
  ah={};d=[];v=[]
  for aj,(h,_)in enumerate(r):
   a5=o[aj];R={}
   for c in{S for S,_ in h[b]}:
    u,O=(a5.get(h[b].get((c,f)),-1)for f in(0,1))
    if u<0 and O<0:continue
    z=(u,O);D=ah.setdefault(z,len(d))
    if D==len(d):d.append(z)
    R[c]=D
   v.append(R)
  o=v;x[b]=d
 y=sorted({e[32]for e in o if 32 in e});N=set(y);E=[]
 for b in g(32):
  j={};F=set()
  for c in N:
   q=tuple((e,f)for f,e in enumerate(x[b][c])if e>=0)
   for e,_ in q:F.add(e)
   if q:j[c]=q
  E.append(j);N=F
 return n,y,E
ag={};ah={};a0={}
def aH(b):
 a=ag.get(b)
 if a is not None:return a
 n,k,j=b;d=l(j);f=Y&~j;c=n|f;e,o=P(d&0x7fffffff,c);i=[0]*32;h=[0]*32;m=V(o,k,0,i,h,0);a=(d,f,c,e,tuple(i),tuple(h),m,d&0x7fffffff,32-c.bit_count()-e,tuple(g(32)));ag[b]=a;return a
def O(q,o,E,K,u):
 a2,B,P=u;a0,J,a3,m,N,F,Y,R,Z,_=aH(u);c=(a0+a1)&a;i=[0]*32;p=[0]*32
 for b in g(32):
  if P>>b&1:
   if B>>b&1:c=(c+((o>>b&1)-1<<b))&a;i[b]=2
   else:c=(c-((q>>b&1)<<b))&a;i[b]=1
  elif J>>b&1:
   k=(o>>b&1)-(q>>b&1);p[b]=2 if k==1 else 1 if k==-1 else 0
   if k==-1:c=(c-(1<<b))&a
 y=1<<m;d=y<<2;h={S*d:1 for S in E};w=y-1
 for b in g(32):
  A,D,Q,T,G,e,U=c>>b&1,R>>(b-1)&1 if b else 0,N[b],F[b],i[b],p[b],K[b];j={};C=j.get
  for f,l in h.items():
   I=f//d;z=f%d;M=z>>m;W=z&w;t=U.get(I)
   if not t:continue
   for H,X in t:
    L=A+r(G,X)+M;V=H*d
    for n in((0,1)if e else(0,)):
     x=L+(r(e,n)if e else 0);v=x&1
     if not(v and not D):s=V+((x>>1)<<m)+(W^(Q if v else 0)^(T if e and n else 0));j[s]=C(s,0)+l
  h=j
  if not h:return 0
 return sum(l for f,l in h.items()if(f&w)==Y)<<Z
def am(F,r):
 H=(F,r);f=ah.get(H)
 if f is not None:return f
 q,v,h=F;k,C,j=r;I,p=l(h),l(j);w=Y&~h;m=(w|j&~h)&~q;o=h&~j&~k;A,s=q|m,k|o;M,n=P(I&0x7fffffff,A);L,D=P(p&0x7fffffff,s);c=(p+af)&a;i=[0]*32;G=[0]*32;J=[0]*32
 for b in g(32):
  t=1<<b;z,y,S,e,K,d=h>>b&1,j>>b&1,q>>b&1,v>>b&1,k>>b&1,C>>b&1
  if y and z:c=(c+((-e if d else(e^1)-1)<<b))&a;i[b]=1 if d else 2
  elif y:
   if S:c=(c+((-e if d else e-1)<<b))&a;i[b]=1 if d else 2
   else:c=(c-t)&a;G[b],i[b]=(2,1)if d else(1,2)
  elif z:
   if K:c=(c+((-d if e else d)<<b))&a
   else:J[b]=2 if e else 1;c=(c-(t if e else 0))&a
 u=[0]*32;E=[0]*32;B=[0]*32;x=[0]*32;R=V(D,C,len(n),E,x,V(n,v,0,u,B,0));Q=len(n)+len(D);N,O=I&0x7fffffff,p&0x7fffffff;f=(w,m,o,Q,R,64-A.bit_count()-s.bit_count()-M-L,tuple((c>>b&1,N>>(b-1)&1 if b else 0,O>>(b-1)&1 if b else 0,u[b],E[b],B[b],x[b],i[b],G[b],J[b],m>>b&1,o>>b&1)for b in g(32)));ah[H]=f;return f
def al(t,q,L,X,y,H):
 ae,P,A=y;T,an,ao,e,ad,aj,Q=am(y,H);ac=l(A);c=(ac+a1)&a;n=[0]*32;G=[0]*32
 for b in g(32):
  Z,ag,x=A>>b&1,ae>>b&1,P>>b&1
  if Z:
   if x:c=(c+((q>>b&1)-1<<b))&a;n[b]=2
   else:c=(c-((t>>b&1)<<b))&a;n[b]=1
  elif T>>b&1:
   f=(q>>b&1)-(t>>b&1)
   if ag:c=(c+((0 if x else f)<<b))&a
   else:G[b]=2 if f==1 else 1 if f==-1 else 0;c=(c-(1<<b if f==-1 else 0))&a
 E=e+2;k=e+4;v=(1<<e)-1;i={a7<<k:1 for a7 in L}
 for b in g(32):
  a6=X[b];K,a3,a2,V,ab,S,aa,W,M,ah,h,p=Q[b];a4,N,a5=c>>b&1,n[b],G[b];m={};J=m.get
  for d,o in i.items():
   R=d>>k;w=a6.get(R)
   if not w:continue
   I=(d>>E)&3;ak=(d>>e)&3;a9=d&v
   for O,C in w:
    ai=a4+r(N,C)+I;Y=K+r(W,C)+ak;a8=O<<k
    for j in((0,1)if h else(0,)):
     s=ai+(r(a5,j)if h else 0);z=s&1
     if z and not a3:continue
     af=(s>>1)<<E;U=a9^(V if z else 0)^(S if h and j else 0);a0=Y+(r(M,j)if h else 0)
     for B in((0,1)if p else(0,)):
      F=a0+(r(ah,B)if p else 0);D=F&1
      if not(D and not a2):u=a8|af|((F>>1)<<e)|(U^(ab if D else 0)^(aa if p and B else 0));m[u]=J(u,0)+o
  i=m
  if not i:return 0
 return sum(o for d,o in i.items()if(d&v)==ad)<<aj
a1=0xffffe200
def aA(r,q,u):
 s=(r,q,u);b=a0.get(s)
 if b is not None:return b
 if r&q:a0[s]=0;return 0
 F=(-w)&a;y,h,t=[[(H>>c)&1 for c in g(32)]for H in(r,q,u)];p=0
 for z in g(8):
  A=(F-(a7(z,(6,20,25))&a))&a;k=[0]*16;k[0]=1
  for c in g(31):
   n,l,m=(A>>c)&1,ac[c],[0]*16
   if not h[c]:
    J=0 if y[c]else 1
    for d in(0,1):
     j=n+d
     if j&1:continue
     i,o=d<<3,(j>>1)<<3
     for f in g(8):
      b=k[i|f]<<J
      if b:m[o|f]+=b;m[o|(f^l)]+=b
   else:
    C,B=t[c],t[c]^1
    for d in(0,1):
     i=d<<3
     for e in(0,1):
      j=(0 if e else C)+n+d
      if j&1!=(0 if e else B):continue
      o,E=(j>>1)<<3,l if e else 0
      for f in g(8):
       b=k[i|f]
       if b:m[o|(f^E)]+=b
   k=m
  n,l=(A>>31)&1,ac[31];G=(1,)if y[31]else((0,)if h[31]else(0,1));I=(t[31],)if h[31]else(0,1);D=1+h[31]
  for d in(0,1):
   i=d<<3
   for x in G:
    for v in I:
     for e in(0,1):
      if((x if e else v)+n+d)&1==(x if e^1 else v^h[31]):p+=k[i|(z^(l if e else 0))]*D
 a0[s]=p;return p
def aF():
 aq=int(len(ab)==18 and len(Q)==72 and len(set(D))==144 and all(b in set(D)for b in Q));j=0
 for b in D:n,c,d,aw,Z=F(b);bf,bg=a3(b);v,ap=m(bf,18,0),m(bg,18,0);aN,ak=(W+b)&a,(W+b+0x80000000)&a;j+=(n>>31&1 and(d-c)&a==af and c^d==Y and(l(d)-l(c))&a==aC and(u(d,L,a6)-u(c,B,N))&a==ao and(q(n,G,T)-q(n,C,I))&a==((q(A,G,T)-q(A,C,I))&a)and v[4]==aw and v[0]==(aw+Z)&a and ap[4]==v[4]and(ap[0]-v[0])&a==0x80000000 and(o(ak)-o(aN))&a==ar and(H(ak)-H(aN))&a==aj)
 j=int(j==144);a9=ac=0
 for aL,b,e,aX,bd,bh in[(0,0,*a7)for a7 in aE]+[(1,*a7)for a7 in aG]:
  aH,y=S('>8I',aX),S('>16I',bd+at);a8=[(y[h]+ax[h])&a for h in g(16)];aB,a0,z,b8=ae(aH,y);au,ah,aZ,b2=ae(aH,a8);p=[(aZ[h]-z[h])&a for h in g(39)];am=(not aL or(b!=0 and b in D))and y!=a8 and b8==b2==bh and(H(a8[11])-H(y[11]))&a==e and a0[8]==0x8a4d80cb and aB[17]==au[17]==(A+b)&a and a0[17]==(E+b)&a and ah[17]==(R+b)&a and z[16]==ay and z[17]==(W+b)&a and(au[18]-aB[18])&a==0x80000000 and ah[18]==a0[18]and ad(z[18],b)and not any(p[18:24])and p[24]==100794368 and p[25]==0 and p[26]==0x80000000 and not any(p[27:])
  if aL:ac+=am
  else:a9+=am
 x,ba,P=J(w),J(a5),J(100794368);aO=int(len(P)==110 and len(U)==32 and len({e for e,_ in U})==32 and all(a2%16384==0 and M(P,-e&a)==a2 and M(P,-e&a,0)==M(P,-e&a,1)==a2//2 for e,a2 in U));an=int(M(J(0x80000000),2109440)==1<<29);V=1;r=[];b1=0x21477785a761b000000000000000;aP={aS:[(f,a1)for f in ba if(a1:=aA(aS,f[2],f[1]&f[2]))]for aS in{i[2]for i in x}}
 for b in D:
  n,c,d,_,Z=F(b);b7,aD,aK=X(c,d,n,Z,0,0)
  if b7!=524288:V=0
  aR=sum(al(c,d,aD,aK,K,f)*a1 for K in x if aP[K[2]]and O(c,d,aD,aK,K)for f,a1 in aP[K[2]]);r.append((b,aR,Fr(aR,1<<165)*Fr(9830400,1<<32)*Fr(1,8)))
 az,s,t,_,aJ=F(0xf7e00c8c);_,b3,b0=X(s,t,az,aJ,0,0);aV=sum(O(s,t,b3,b0,i)for i in x);_,b4,bc=X(s,t,az,aJ,aa,a4);b6=sum(O(s,t,b4,bc,i)for i in x);aM=int(0<b6<aV)
 with localcontext()as b9:b9.prec=50;aY=Fr(Decimal(2)**(-Decimal(av)))+Fr(1,10**45);aW=Fr(Decimal(2)**(-Decimal('67.700293')))-Fr(1,10**45)
 aT=min(k for _,_,k in r);aQ=max(k for _,_,k in r);aU=int(aT>=aY and aQ<=aW);b5=math.log2(float(aT));be=sum(float(Fr(bb,b1))for _,bb,_ in r)/144.0;ag=int(V and aU and all(k>0 for _,_,k in r)and aM);aI=int(aq and j and a9==4 and ac==4 and aO and an and ag);assert aI;return dict(zip(ai[:16],(aI,18,72,144,j,aq,a9+ac,V,aO,an,aU,round(b5,12),round(math.log2(float(aQ)),12),round(be,12),aM,ag)))
def aq(z,E):
 B=hashlib.shake_256(bytes.fromhex(E)).digest(512);v=u=b=l=p=0;n=[0]*4;H=tuple((a2[2*x],a2[2*x+1])for x in g(4))
 t=S('>128I',B)
 for c in g(64):
  q,d=t[c],t[c+64];
  f=D[(z*64+c)%144];K,L=a3(f);_,_,_,A,_=F(f);h=q if c&1 else((q&~117991937|67641344)-A)&a;k,I=m(K,18,h),m(L,18,h);j,i=m(k,19,0),m(I,19,0);J=k[4];e=ad(h,f);G=(i[4]-j[4])&a==w and i[0]==j[0]
  if G:
   v+=1;u+=e;b+=int(not e);y,s=m(j,20,0),m(i,20,0)
   if(s[4]-y[4])&a==a5 and s[0]==y[0]:l+=int(J&aa!=a4)
  else:b+=int(bool(e))
  C=(o((d+100794368)&a)-o(d))&a
  for r in g(4):n[r]+=C in H[r]
  p+=(o((d+0x80000000)&a)-o(d))&a==2109440
 assert not b;return dict(zip(ai[16:],(64,v,u,b,l,*n,p)))
au=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":aF()if int(t["trial"])==0 else aq(int(t["trial"]),t["seed"])}for t in au["trials"]]},separators=(",",":"),sort_keys=True))
