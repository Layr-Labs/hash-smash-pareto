from decimal import Decimal,localcontext;from fractions import Fraction as Fr;import hashlib,json,lzma,math,struct as st,sys;g,D,a0=range,st.unpack_from,st.unpack;a=0xFFFFFFFF;az=[0]*8+[0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000,0,0,0];ay=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in g(2,170)if all(n%d for d in g(2,n))][:39]);ax='67.736240'
def aF(e,c):
 b=0
 for d in e:a=ord(d);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(c,"big")
h=lzma.decompress(aF("XA[l*daq>gbX-c@/*@H$We.f~JHu6I_{9bH'P7MU~PvKhc0#i8Bt_gHWR$JQn1OI`>N?x*2k~go(6'a3Ue~Qe4^vS-vhba:x-.TKD<Rcqj(IN0POM0La?xmc&78NH(:*QM6x!>QjS<0wt%XW{`MzG<4&kINY[ZN*0<mk35XpQ{o&rehacf6b.GALwsKF/36|vcy(p<&,O[BPC>QTD?'phNzvlx[k(j[u#;blo7u}G1OuJJ0s,'nv@a>hLI~O#n_r`w2iRN9?#WBGaP<4/3k)1o}<xg+'<{E9JT8`~@TsD1-{O'797,8B'Dfgm{>qdtF;z!D5+1X~_WUO:Nm1oN@gr&wW/+$3QEGIs7:Ni!ZqQeLxaFamLU-+4D:f0i#<|Jfx'r;6lcoD;<0E)P,*v2<Z'VOK%tEn2otZu[*V,Am0H%:@l[9ytWJb<o74uqu,wF>X3D`L.xb*|;q0~#>d<YwT`[HxC9ka76MXi8~xy,stYv':M7&zHb$3Y&RG;}:aLygwBNHeokz/j>kyoxef(hdJcRYR;%F29a#(QrC411d<eV!r>D:J<,'V#ZWC~}29U}'LA}7MzC@gL_HV$67n3[Fna_q66D!1GW<+dv<>j$k%NCP1~3/|Ur1b4@^)$<O1T_%q`rZI:*+Tne'b/!Gj^G%4.'M.f?x*XrzJiC*Ig;~lCZXKlvL?dd6KeEhTC$Y^%hxA!{;g)$$q`9Ojww7|`5/9OJt']u~wWGI13h[/IYV%I!sls!Cy{i&?`$0kTsZQ)/|PwxbCdb1}}_dJrjM<A)9}9sv}-32p32WTsa]_R<C0^I5tU07St<E_+0W0gX[{80KMkfUMgtoH:z@Dom?(4rbiE*<cyo?|2}UK4]f;u}}Am?}).]j-PG^X()1'EbBhkB/@To!b/0MglzL|loV(Saoq_P<8d8:&d)M6MhjY]*gUn)$(>jjji,hIMY>c5kgslunKw'6O;m&7('('[v]S0)--;~{6jL{mP9iJ##5Jf`QY/Q0}c7Y_M/}5Q20ea;n<#xFjxDuD><M]4xb;)<TS(AeYY1_0}'9}lmUwM*S^MFIMW]a4K6kWb![&'V<mDRFPSAYt,2Zk'8F'5'1mRz-7a?w<F}r{XGNi+j7yj}o^p:NH$.h76P>np,[7$yu*x8ocBmyFz$GQaT)/e1&?hi@8zZ(,RhDd>bhXF5Dmbe?YBQ8iavqc0->>SfC5}^n[Gc7TUxzM9iOvKc&ma9KE_hHvvu]bU0$}eh|/RI&J$S5SU&9nRSLT%0rNiJfsWthpG;:ngG)_`ys8htV;G>W%G:H30.UCdFe<Od6U[+o,ko]0C6R!Q+/1':}w{(;$x2P]S`|Oy26&tTDeVa'AfhY,u&0jJIN]5&44>8?1+A6:+ydEiyJu.<>yqGKXj*#X/+77GQ$j7ZD'Qnup6nlQ9sRDa)hpl9dK7HJo0<<s&^!+esJqllksdfg{|m$z&9T_j3FA~O+$67Lh,ONt@1;u%Q~G.^d.cdMtH*X:]E&ySm8@w@}$*K>a,h>(qD^~-]/p{rT6he^qS{:07v`uy9ukrnkw?Ay8[0H7:Kxqz?dT-.lVK~ZOP$iz9()+I#`jQFRJ||8?o}baCpziBr{)?Tys_`BOc<KbmpZ7EGU|/I8VyPP]zb5_L{{p:/U`SCmbg:7Ylx7(3W5/O0'RM1Y`5w-s`MmHU4a{R~X3^s0KR`Yo8~l_8&#zBZ'+/&#@HnEcUk_{LmTa#>Z91GET9jor3@(/P4+WRu",1417),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1687];ab,av,K,Z,v,H,B,al,aG,M,a3,A,I,G,P,ao,O,w,ai,Y,ag,ap,aB,aq,ak,aD,a5,S,a2,a9=D("<30I",h,1032);af=D("<8I",h,1248);an,ad,a6=h[1280:1312],h[1312:1344],h[1344:].decode().split();a8=D("<18I",h,0);aH=h[72:88];X=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&a for b in a8 for k in g(4));C=tuple(x for d in X for x in(d,(d-2097152)&a));Q=tuple((d^s,c<<14)for i in g(16)for d,c in(D('<IH',h,1152+6*i),)for s in(0,0x80000000));aw=tuple((D('>I',h,88+i)[0],h[92+i:124+i],h[124+i:172+i],h[172+i:204+i])for i in g(0,464,116));aC=tuple((*D('>2I',h,552+i),h[560+i:592+i],h[592+i:640+i],h[640+i:672+i])for i in g(0,480,120));j=lambda x,n:((x>>n)|(x<<(32-n)))&a;J=lambda x:j(x,2)^j(x,13)^j(x,22);m=lambda x:j(x,6)^j(x,11)^j(x,25);E=lambda x:j(x,7)^j(x,18)^(x>>3);o=lambda x:j(x,17)^j(x,19)^(x>>10);u=lambda x,y,z:((x&y)^((~x&a)&z))&a;q=lambda x,y,z:((x&y)^(x&z)^(y&z))&a
a4=lambda s,bs:sum(-(1<<b)if s&(1<<i)else 1<<b for i,b in enumerate(bs));r=lambda f,e:0 if not f else(e if f==1 else 1-e)
def l(k,n,j):b,e,f,i,c,g,h,o=k;d=(o+m(c)+u(c,g,h)+ay[n]+j)&a;p=(J(b)+q(b,e,f))&a;return[(d+p)&a,b,e,f,(i+d)&a,c,g,h]
def a7(h,j):
 c=list(j)+[0]*23
 for b in g(16,39):c[b]=(o(c[b-2])+c[b-7]+E(c[b-15])+c[b-16])&a
 d=list(h);i=[];f=[]
 for e in g(39):d=l(d,e,c[e]);i.append(d[0]);f.append(d[4])
 return i,f,c,st.pack('>8I',*((h[b]+d[b])&a for b in g(8)))
def ae(b):return(((B+b)&a,v,K,ab,(G+b)&a,A,M,al),((B+b)&a,H,Z,av,(P+b)&a,I,a3,aG))
def F(b):c,d,f=(B+b)&a,(G+b)&a,(P+b)&a;e=(ap+(m(d)-m(G))+(u(d,A,M)-u(G,A,M)))&a;g=(J(c)+q(c,v,K)-ab)&a;return c,d,f,e,g
def aa(f,j):
 g,m,i,c,l=F(j);h=(c+f)&a;b=(c+l+f)&a;d=(ag+(u(h,i,I)-u(h,m,A)))&a
 if(Y+d)&a!=w:return 0
 e=(b+0x80000000)&a;k=((J(e)-J(b))+(q(e,g,H)-q(b,g,v)))&a;return int((d+k)&a==0)
def W(e,j,i,h,f,d):
 for k,(l,c)in enumerate(e):
  b=1<<(i+k);d|=b if(c&j).bit_count()&1 else 0
  for a in g(32):
   if a and(l>>a)&1:h[a]|=b
   if(c>>a)&1:f[a]|=b
 return d
def L(i):
 h=[]
 def c(a,g,e,d,f):
  if a==32:h.append((e,d,f));return
  j=(i>>a)&1
  if g==j:c(a+1,g,e,d,f)
  else:b=1<<a;c(a+1,0,e|b,d,f|b);c(a+1,1,e|b,d|b,f|b)
 c(0,0,0,0,0);return h
def U(l,k):
 p=~k&a;d={};i=[]
 for c in g(31):
  if not l>>c&1:continue
  j=1<<(c+6)%32|1<<(c+11)%32|1<<(c+25)%32;b=j&p;h=j&k;e=1<<c+1
  while b:
   f=b&-b
   if f in d:o,m,n=d[f];b^=o;e^=m;h^=n
   else:d[f]=(b,e,h);break
  if not b:i.append((e,h))
 return len(d),i
def N(r,s,i=None):
 q=0
 for f,d,u in r:
  if i is not None:
   if f&0x80000000 and d>>31&1!=i:continue
   f|=0x80000000;d=d|0x80000000 if i else d&0x7fffffff
  l=o(u);n=(l-s)&a
  if n&1:continue
  p=n>>1;k=l&0x7fffffff
  if p&~k:continue
  w=o(d);e={};m=1
  for b in g(31):
   if not k>>b&1:continue
   c=(1<<(b+17)%32|1<<(b+19)%32|(1<<b+10 if b+10<32 else 0))&~f;j=p>>b&1^w>>b&1
   while c:
    h=c&-c
    if h in e:t,v=e[h];c^=t;j^=v
    else:e[h]=(c,j);break
   if not c and j:m=0;break
  if m:q+=1<<32-f.bit_count()-len(e)
 return q
def T(W,S,Z,aa,a1=0,ah=0):
 X=(w-Y-ag)&a;a8=(Y-w)&a;s=[];t=0
 for r in g(8):
  ai=(a8-a4(r,(9,18,29)))&a;k={32:1};i=[]
  for b in g(32):
   a9,af=((S>>b)&1)-((W>>b)&1),((I>>b)&1)-((A>>b)&1);y,a3,V=(X>>b)&1,(aa>>b)&1,(ai>>b)&1;l,R,C,a5,aj=(Z>>b)&1,(v>>b)&1,(H>>b)&1,an[b],b==31;a7=(((ah>>b)&1),)if(a1>>b)&1 else(0,1);q={};j={}
   for c,n in k.items():
    a6,ac,ae,a2=(c>>5)-1,(c>>4)&1,(c>>3)&1,c&7
    for f in a7:
     u=(a9 if f else af)-a6
     if(u+4)&1!=y:continue
     d=(y-u)>>1
     if d< -1 or d>1:continue
     E=f+a3+ac;h=E&1;x=h^aj;J=((h&l)^(h&R)^(l&R))+V+ae
     if J&1!=((x&l)^(x&C)^(l&C)):continue
     o=(((d+1)*2+(E>>1))*2+(J>>1))*8+(a2^(a5 if h else 0));q[o]=q.get(o,0)+n;j[(c,f)]=o
   k=q;i.append(j)
   if not k:break
  if len(i)==32:
   z=sum(n for c,n in k.items()if c&7==r)
   if z:t+=z;s.append((i,{c:0 for c in k if c&7==r}))
 if not t:return 0,[],[]
 m=[h for _,h in s];M=[None]*32
 for b in g(31,-1,-1):
  a0={};d=[];K=[]
  for ab,(i,_)in enumerate(s):
   ad=m[ab];O={}
   for c in{U for U,_ in i[b]}:
    P,D=(ad.get(i[b].get((c,f)),-1)for f in(0,1))
    if P<0 and D<0:continue
    N=(P,D);G=a0.setdefault(N,len(d))
    if G==len(d):d.append(N)
    O[c]=G
   K.append(O)
  m=K;M[b]=d
 F=sorted({e[32]for e in m if 32 in e});L=set(F);Q=[]
 for b in g(32):
  j={};B=set()
  for c in L:
   p=tuple((e,f)for f,e in enumerate(M[b][c])if e>=0)
   for e,_ in p:B.add(e)
   if p:j[c]=p
  Q.append(j);L=B
 return t,F,Q
ac={};ah={};R={}
def aj(d):
 a=ac.get(d)
 if a is not None:return a
 n,k,e=d;c=m(e);h=S&~e;b=n|h;j,l=U(c&0x7fffffff,b);i=[0]*32;f=[0]*32;o=W(l,k,0,i,f,0);a=(c,h,b,j,tuple(i),tuple(f),o,c&0x7fffffff,32-b.bit_count()-j,tuple(g(32)));ac[d]=a;return a
def V(q,n,Q,Z,u):
 a3,X,L=u;C,A,a2,m,Y,P,S,I,J,_=aj(u);c=(C+a1)&a;i=[0]*32;p=[0]*32
 for b in g(32):
  if L>>b&1:
   if X>>b&1:c=(c+((n>>b&1)-1<<b))&a;i[b]=2
   else:c=(c-((q>>b&1)<<b))&a;i[b]=1
  elif A>>b&1:
   j=(n>>b&1)-(q>>b&1);p[b]=2 if j==1 else 1 if j==-1 else 0
   if j==-1:c=(c-(1<<b))&a
 z=1<<m;e=z<<2;h={T*e:1 for T in Q};x=z-1
 for b in g(32):
  W,B,N,M,a0,d,G=c>>b&1,I>>(b-1)&1 if b else 0,Y[b],P[b],i[b],p[b],Z[b];l={};E=l.get
  for f,k in h.items():
   R=f//e;s=f%e;K=s>>m;F=s&x;t=G.get(R)
   if not t:continue
   for H,U in t:
    O=W+r(a0,U)+K;D=H*e
    for o in((0,1)if d else(0,)):
     w=O+(r(d,o)if d else 0);y=w&1
     if not(y and not B):v=D+((w>>1)<<m)+(F^(N if y else 0)^(M if d and o else 0));l[v]=E(v,0)+k
  h=l
  if not h:return 0
 return sum(k for f,k in h.items()if(f&x)==S)<<J
def aE(y,I):
 G=(y,I);h=ah.get(G)
 if h is not None:return h
 q,z,f=y;n,w,j=I;s,l=m(f),m(j);v=S&~f;k=(v|j&~f)&~q;o=f&~j&~n;J,t=q|k,n|o;L,p=U(s&0x7fffffff,J);P,A=U(l&0x7fffffff,t);c=(l+a5)&a;i=[0]*32;r=[0]*32;E=[0]*32
 for b in g(32):
  B=1<<b;H,D,Q,e,N,d=f>>b&1,j>>b&1,q>>b&1,z>>b&1,n>>b&1,w>>b&1
  if D and H:c=(c+((-e if d else(e^1)-1)<<b))&a;i[b]=1 if d else 2
  elif D:
   if Q:c=(c+((-e if d else e-1)<<b))&a;i[b]=1 if d else 2
   else:c=(c-B)&a;r[b],i[b]=(2,1)if d else(1,2)
  elif H:
   if N:c=(c+((-d if e else d)<<b))&a
   else:E[b]=2 if e else 1;c=(c-(B if e else 0))&a
 C=[0]*32;F=[0]*32;u=[0]*32;x=[0]*32;O=W(A,w,len(p),F,x,W(p,z,0,C,u,0));R=len(p)+len(A);K,M=s&0x7fffffff,l&0x7fffffff;h=(v,k,o,R,O,64-J.bit_count()-t.bit_count()-L-P,tuple((c>>b&1,K>>(b-1)&1 if b else 0,M>>(b-1)&1 if b else 0,C[b],F[b],u[b],x[b],i[b],r[b],E[b],k>>b&1,o>>b&1)for b in g(32)));ah[G]=h;return h
def aA(s,q,a3,ah,y,ag):
 aj,Z,t=y;M,al,am,e,a8,X,K=aE(y,ag);J=m(t);c=(J+a1)&a;n=[0]*32;u=[0]*32
 for b in g(32):
  ae,ad,G=t>>b&1,aj>>b&1,Z>>b&1
  if ae:
   if G:c=(c+((q>>b&1)-1<<b))&a;n[b]=2
   else:c=(c-((s>>b&1)<<b))&a;n[b]=1
  elif M>>b&1:
   h=(q>>b&1)-(s>>b&1)
   if ad:c=(c+((0 if G else h)<<b))&a
   else:u[b]=2 if h==1 else 1 if h==-1 else 0;c=(c-(1<<b if h==-1 else 0))&a
 C=e+2;p=e+4;B=(1<<e)-1;i={a9<<p:1 for a9 in a3}
 for b in g(32):
  T=ah[b];a4,W,a5,a7,H,aa,I,R,ac,a0,f,l=K[b];Y,L,ai=c>>b&1,n[b],u[b];o={};O=o.get
  for d,k in i.items():
   a2=d>>p;x=T.get(a2)
   if not x:continue
   ab=(d>>C)&3;af=(d>>e)&3;S=d&B
   for V,F in x:
    P=Y+r(L,F)+ab;ak=a4+r(R,F)+af;N=V<<p
    for j in((0,1)if f else(0,)):
     D=P+(r(ai,j)if f else 0);w=D&1
     if w and not W:continue
     Q=(D>>1)<<C;U=S^(a7 if w else 0)^(aa if f and j else 0);a6=ak+(r(ac,j)if f else 0)
     for A in((0,1)if l else(0,)):
      E=a6+(r(a0,A)if l else 0);v=E&1
      if not(v and not a5):z=N|Q|((E>>1)<<e)|(U^(H if v else 0)^(I if l and A else 0));o[z]=O(z,0)+k
  i=o
  if not i:return 0
 return sum(k for d,k in i.items()if(d&B)==a8)<<X
a1=0xffffe200
def am(p,r,y):
 s=(p,r,y);b=R.get(s)
 if b is not None:return b
 if p&r:R[s]=0;return 0
 I=(-w)&a;v,h,q=[[(G>>d)&1 for d in g(32)]for G in(p,r,y)];t=0
 for z in g(8):
  x=(I-(a4(z,(6,20,25))&a))&a;j=[0]*16;j[0]=1
  for d in g(31):
   n,o,l=(x>>d)&1,ad[d],[0]*16
   if not h[d]:
    E=0 if v[d]else 1
    for c in(0,1):
     i=n+c
     if i&1:continue
     k,m=c<<3,(i>>1)<<3
     for f in g(8):
      b=j[k|f]<<E
      if b:l[m|f]+=b;l[m|(f^o)]+=b
   else:
    F,J=q[d],q[d]^1
    for c in(0,1):
     k=c<<3
     for e in(0,1):
      i=(0 if e else F)+n+c
      if i&1!=(0 if e else J):continue
      m,D=(i>>1)<<3,o if e else 0
      for f in g(8):
       b=j[k|f]
       if b:l[m|(f^D)]+=b
   j=l
  n,o=(x>>31)&1,ad[31];H=(1,)if v[31]else((0,)if h[31]else(0,1));B=(q[31],)if h[31]else(0,1);C=1+h[31]
  for c in(0,1):
   k=c<<3
   for u in H:
    for A in B:
     for e in(0,1):
      if((u if e else A)+n+c)&1==(u if e^1 else A^h[31]):t+=j[k|(z^(o if e else 0))]*C
 R[s]=t;return t
def ar():
 aF=int(len(a8)==18 and len(X)==72 and len(set(C))==144 and all(b in set(C)for b in X));k=0
 for b in C:n,d,c,aE,af=F(b);bb,be=ae(b);y,aI=l(bb,18,0),l(be,18,0);aJ,aN=(O+b)&a,(O+b+0x80000000)&a;k+=(n>>31&1 and(c-d)&a==a5 and d^c==S and(m(c)-m(d))&a==aq and(u(c,I,a3)-u(d,A,M))&a==aB and(q(n,H,Z)-q(n,v,K))&a==((q(B,H,Z)-q(B,v,K))&a)and y[4]==aE and y[0]==(aE+af)&a and aI[4]==y[4]and(aI[0]-y[0])&a==0x80000000 and(o(aN)-o(aJ))&a==ak and(E(aN)-E(aJ))&a==aD)
 k=int(k==144);a4=a1=0
 for aM,b,e,aW,aV,bg in[(0,0,*ad)for ad in aw]+[(1,*ad)for ad in aC]:
  aK,t=a0('>8I',aW),a0('>16I',aV+aH);ab=[(t[r]+az[r])&a for r in g(16)];ap,ac,s,b4=a7(aK,t);aP,aQ,bd,ba=a7(aK,ab);j=[(bd[r]-s[r])&a for r in g(39)];aU=(not aM or(b!=0 and b in C))and t!=ab and b4==ba==bg and(E(ab[11])-E(t[11]))&a==e and ac[8]==0x8a4d80cb and ap[17]==aP[17]==(B+b)&a and ac[17]==(G+b)&a and aQ[17]==(P+b)&a and s[16]==ao and s[17]==(O+b)&a and(aP[18]-ap[18])&a==0x80000000 and aQ[18]==ac[18]and aa(s[18],b)and not any(j[18:24])and j[24]==100794368 and j[25]==0 and j[26]==0x80000000 and not any(j[27:])
  if aM:a1+=aU
  else:a4+=aU
 x,aX,R=L(w),L(ai),L(100794368);aj=int(len(R)==110 and len(Q)==32 and len({e for e,_ in Q})==32 and all(W%16384==0 and N(R,-e&a)==W and N(R,-e&a,0)==N(R,-e&a,1)==W//2 for e,W in Q));ah=int(N(L(0x80000000),2109440)==1<<29);U=1;h=[];b3=0x21477785a761b000000000000000;aR={aT:[(f,Y)for f in aX if(Y:=am(aT,f[2],f[1]&f[2]))]for aT in{i[2]for i in x}}
 for b in C:
  n,d,c,_,af=F(b);bf,al,ag=T(d,c,n,af,0,0)
  if bf!=524288:U=0
  aL=sum(aA(d,c,al,ag,D,f)*Y for D in x if aR[D[2]]and V(d,c,al,ag,D)for f,Y in aR[D[2]]);h.append((b,aL,Fr(aL,1<<165)*Fr(9830400,1<<32)*Fr(1,8)))
 ay,z,J,_,av=F(0xf7e00c8c);_,b7,b2=T(z,J,ay,av,0,0);bh=sum(V(z,J,b7,b2,i)for i in x);_,b8,b6=T(z,J,ay,av,a2,a9);b5=sum(V(z,J,b8,b6,i)for i in x);an=int(0<b5<bh)
 with localcontext()as bc:bc.prec=50;aZ=Fr(Decimal(2)**(-Decimal(ax)))+Fr(1,10**45);b9=Fr(Decimal(2)**(-Decimal('67.700293')))-Fr(1,10**45)
 aG=min(p for _,_,p in h);at=max(p for _,_,p in h);aS=int(aG>=aZ and at<=b9);b1=math.log2(float(aG));aY=sum(float(Fr(b0,b3))for _,b0,_ in h)/144.0;aO=int(U and aS and all(p>0 for _,_,p in h)and an);au=int(aF and k and a4==4 and a1==4 and aj and ah and aO);assert au;return dict(zip(a6[:16],(au,18,72,144,k,aF,a4+a1,U,aj,ah,aS,round(b1,12),round(math.log2(float(at)),12),round(aY,12),an,aO)))
def at(K,G):
 E=hashlib.shake_256(bytes.fromhex(G)).digest(512);p=q=d=n=x=0;y=[0]*4;J=tuple((af[2*s],af[2*s+1])for s in g(4))
 r=a0('>128I',E)
 for c in g(64):
  v,b=r[c],r[c+64];
  h=C[(K*64+c)%144];H,A=ae(h);_,_,_,B,_=F(h);e=v if c&1 else((v&~117991937|67641344)-B)&a;u,D=l(H,18,e),l(A,18,e);j,f=l(u,19,0),l(D,19,0);I=u[4];i=aa(e,h);L=(f[4]-j[4])&a==w and f[0]==j[0]
  if L:
   p+=1;q+=i;d+=int(not i);m,t=l(j,20,0),l(f,20,0)
   if(t[4]-m[4])&a==ai and t[0]==m[0]:n+=int(I&a2!=a9)
  else:d+=int(bool(i))
  z=(o((b+100794368)&a)-o(b))&a
  for k in g(4):y[k]+=z in J[k]
  x+=(o((b+0x80000000)&a)-o(b))&a==2109440
 assert not d;return dict(zip(a6[16:],(64,p,q,d,n,*y,x)))
au=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":ar()if int(t["trial"])==0 else at(int(t["trial"]),t["seed"])}for t in au["trials"]]},separators=(",",":"),sort_keys=True))
