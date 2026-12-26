import hashlib,json,lzma,math,struct as st,sys;i,o,T,D,G=range,st.unpack_from,st.unpack,hashlib.shake_256,int.from_bytes;h,M,a6,a4,a5,q=0xFFFFFFFF,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,100794368,0x80000000;a3=[0]*8+[q,M,q,a6,a4,0,0,0];I=(0,q,0x40000000,0xC0000000);Y=(q,)+(0,)*14+(1024,);C=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));a2=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in i(2,170)if all(n%d for d in i(2,n))][:39])
def an(d,e):
 b=0
 for c in d:a=ord(c);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(e,"big")
E=lzma.decompress(an("#e/UlBQjz+d`C)td||#+%RC7,8IUE7iCL1V#133a5{p>tf89Q]e'QQsRlFuB*K@eS)Nrg'NMcXoDQx!;$:$qH9E)Y$#bcf<_OJH`<kQgFpMZv%BK3z-%m%%&DbBSmfucW$a1_i^Tk9JG@EDML9Q#Y+r{l9*9noI}hi~YtGna(Zr_xJminHOBWTy?h?Z/5cCF_n0vN?ep^TF>;$PVnv2_(Aymh&Yv!?[X2vM)~K1O|z2<D~M!p}(U~S|pimJ:qHlQsXLO{88l)s^W5B&OK!*qNMt&EMyjnDP<KP8AA[p{6N(o?M:n*T9t:Mso{-)}JY$kV)SVIpm4cuqdw1wtF{rYVP&s+:XMMAylcV)^_Q4_&NfHv#pNALU{&(QH;WHBZkD6Tro~hHG5)LFG3zygqZ2mfE7k6J{$CGCQK)|To3J?;d?KSf_!27)17dTx'll0o}SkTUbV1f<!)N2^x'Y}J#jAPnQ8;D~;{SU5s`lOzw*&K?`p^r$6li%:(oZ}3t-xw#o_h$T)Cm0QvFA__>wF:a%7nLu>-<1*vI(PU8sCT[Y:ymGYR'}PM:5x0#nHjI-m7WreY(>'5OGN#]!wY>:'T/I%)S`q#s]h1p^<-D:i^nCCKQ2P.b<!(+>Wi>j;~XZ3Mi~oxcjsn/bxW#l_#.z6RM/9AH%k3Ow|V:)0Ef}Sz_RbSnvV1X#VX:ib4R$9TR@Elj&qc^1-?I6_[Pymr}]O_3`)n_1!8{_Ai{P~!{Hd%YT/]a.2-ST)DfEpkpBUNGlChHwiaw}dUzdxH!)-Hy^kq)-P.4el5Qi1(:I*,a*#1knGDiPd/{j.NdZ^>7$D[&`IM$(y}kc6D<E*%Z32>6u~}it<8Z>gO!TK,qANGRF_[B+5G`ex{}^JcQP/>`:7>~s){j2HUTL<KnY`Am0<lYZ^Zc*{O[Us:I7;'K~QKm^]K{Npp)jKmU,)7*Tt1}qlW`<J0PEKoPlN<%R<m&ND-F}kjGYb3nu`:A>P/'QZu2&+%jKe*VhZ.:JVUgiAYRWY#,GP?lFajW2.}y;",838),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1113];F=o("<18I",E,0);y=E[72:648];ae,ag,ap,aj,L,ai,af,al,H,a8,ab,ah,N,R,V,Q,K,a1,W,X,O,B,J=o("<23I",E,648);Z=E[740:].decode().split();S=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&h for b in F for k in i(4));ak=o("<8I",y,0);aa=(o("<16I",y,32),o("<16I",y,96));m=lambda x,n:((x>>n)|(x<<(32-n)))&h;u=lambda x:m(x,2)^m(x,13)^m(x,22);j=lambda x:m(x,6)^m(x,11)^m(x,25);r=lambda x:m(x,7)^m(x,18)^(x>>3);ac=lambda x:m(x,17)^m(x,19)^(x>>10);v=lambda e,f,g:((e&f)^((~e&h)&g))&h;s=lambda a,b,c:(a&b)^(a&c)^(b&c);P=lambda w:((r((w+M)&h)-r(w))&h)==a5
def z(d,c=39):
 a=list(d)
 for b in i(16,c):a.append((ac(a[b-2])+a[b-7]+r(a[b-15])+a[b-16])&h)
 return a
def l(n,t,y=0):
 q=z(t);b,d,c,k,a,f,e,g=n;o={}
 for m in i(39):
  p=(g+j(a)+v(a,f,e)+a2[m]+q[m])&h;w=(u(b)+s(b,d,c))&h;b,d,c,k,a,f,e,g=(p+w)&h,b,d,c,(k+p)&h,a,f,e
  if m in(17,18,19,20,21,22,38):o[m]=(b,d,c,k,a,f,e,g)if y else(b,a)
 return o,[(n[r]+x)&h for r,x in enumerate((b,d,c,k,a,f,e,g))],q
def A(m,B,D,y,z,w=0):
 a,d,g,f,b,e,k,p=m;o=(B,D,y,z,ae,ag,ap,aj,L,ai,af,al);t=[]
 for c in i(12):q=(u(a)+s(a,d,g))&h;x=(o[c]+f-q)&h if c<8 else o[c];n=(x-f)&h;t.append((n-p-j(b)-v(b,e,k)-a2[c])&h);p,k,e,b,f,g,d,a=k,e,b,x,g,d,a,(n+q)&h
 r,_,C=l(m,t+[H,a8,ab,ah],w);return(r,C)if w else r
def a0(u,g,m,j):
 p=list(T("<16I",D(b"h7b:"+u).digest(64)));b=T(f"<{g*m*(1+2*j)}I",D(b"h7c:"+u).digest(4*g*m*(1+2*j)));a=0;c=[]
 for _ in i(g):
  p[15]=(p[15]+1)&h;k=l(C,p)[1]
  for _ in i(m):
   E=b[a];a+=1
   for _ in i(j):s=A(k,E,b[a],b[a+1],b[a]^b[a+1],1)[1][:16];a+=2;c.append((s[0],l(l(k,s)[1],Y)[1][7]^l(l(k,[(s[d]+a3[d])&h for d in i(16)])[1],Y)[1][7]))
 v=len(c);r=q=n=o=x=t=0;H=sum((G&255)==0 for _,G in c)
 for d in i(v):
  K,f=c[d];I,F,J,z=(f&15)==0,(f&255)==0,(f&1023)==0,(f&4095)==0
  for y in i(d+1,v):
   B,e=c[y]
   if K==B:r+=1;n+=I and(e&15)==0
   else:
    q+=1
    if F and(e&255)==0:o+=1;x+=J and(e&1023)==0;t+=z and(e&4095)==0
 w=q/65536.0;return H,r,n,round(n*256.0/r,4),q,o,round((o-w)/math.sqrt(w),4),x,t
def a7(a,b):i=len(a);h=sum(a)/i;g=sum(b)/i;f=sum((d-h)**2 for d in a);e=sum((c-g)**2 for c in b);return 0.0 if not f or not e else sum((d-h)*(c-g)for d,c in zip(a,b))/math.sqrt(f*e)
def a9(x,u):
 z=(j(J)-j(B))&h;w=(v(J,O,W)-v(B,X,a1))&h;y=(s(K,Q,R)-s(K,V,N))&h;d=set();b=int(len(F)==18 and len(S)==72 and x and u)
 for r in i(18):
  for t in i(r+1,18):
   a=(F[t]-F[r]+136316032)&h
   if not(a&~408948096)and((a>>7)&3)<3 and((a>>10)&3)<3 and((a>>21)&3)<3 and((a>>10)&3)==((a>>27)&3):b=0
 for e in S:
  p=(e-2097152)&h
  if(e&2097151)!=(p&2097151):b=0
  for c in(e,p):
   if c in d:b=0
   d.add(c);n,o,g=(B+c)&h,(J+c)&h,(K+c)&h;f=(j(o)-j(n))&h;k=(v(o,O,W)-v(n,X,a1))&h;m=(s(g,Q,R)-s(g,V,N))&h;l=24+f+k
   if f!=z or k!=w or m!=y or((0x80000040+l)&h)!=0 or((l+m)&h)!=q:b=0
 return int(b and len(d)==144)
def U(v,l,H):
 F=B=A=x=w=0;u=1;j=D(b"h931_t:"+v).digest(l*1024);E=D(b"h931_c:"+v).digest(l*1024);a=g=0
 for p in i(l):
  J=I[p&3];n=m=None
  for _ in i(H):
   if a+6>len(j):break
   k=G(j[a:a+2],"big")&511;M=G(j[a+2:a+6],"big");a+=6;c=((0x3ffe3c0f|(((k>>6)&7)<<4)|((k&7)<<7)|(((k>>3)&7)<<14)^J)-r(M))&h
   if P(c):n=c;break
  for _ in i(H):
   if g+4>len(E):break
   c=G(E[g:g+4],"big");g+=4
   if P(c):m=c;break
  if n is None or m is None:w+=1;continue
  s=aa[p&1]
  for e,C in((0,n),(1,m)):
   b=list(s);b[9]=C;b[0]=(b[0]-(C-s[9]))&h;y=[(b[d]+a3[d])&h for d in i(16)];L,N=z(b,27),z(y,27);f=[(N[d]-L[d])&h for d in i(27)];t=not any(f[18:24])and f[24]==a5 and f[25]==0
   if not t:u=0
   o=t and f[26]==q;K=o and z(b)[27:]==z(y)[27:]
   if o:B+=e;F+=1-e
   if K:x+=e;A+=1-e
 return F,B,A,x,w,u
def ad(an):
 R=bytes.fromhex(an);a1={(0x76fa8983+(aj<<12)+(a8<<17)+(ah<<23)-(av<<25)-a5*0x70000000)&0x7fffffff for aj in(0,1,2)for a8 in(0,1)for ah in(0,1)for av in(0,1)for a5 in(0,1)};am=int(len(a1)==48 and all(ag&0x7fffffff in a1 for ag in ak));S=int(all(((0x76fa8983^c)+u(0x76fa8983^c))&31==(0x76fa8983+u(0x76fa8983))&31 and((0x76fa8983^c)+j(0x76fa8983^c))&31==(0x76fa8983+j(0x76fa8983))&31 for c in I));P=int(((j(L^q)-j(L))&h)==32505792 and((r((H+a4)&h)-r(H)+a6)&h)==0);a3=a9(S,P);n=16;E,W,az,ay,ai,ab=U(R,n,1024);at,ar=E/n,W/n;w=(E+W)/(2*n);ae=(2*w*(1-w)/n)**0.5 if 0<w<1 else 1.0;au=(at-ar)/ae;Y=y[160:160+4*52];s=len(Y)//52;x=[(A(list(a[:8]),a[8],a[9],a[10],a[11]),A(list(a[:8]),a[8],a[9],a[10],a[12]))for a in(o("<13I",Y,52*m)for m in i(s))];d={};e={}
 for b in(18,19,20,22,38):d[b]=round(sum(((g[b][0]^f[b][0]).bit_count()+(g[b][1]^f[b][1]).bit_count())for g,f in x)/s,3);e[b]=round(math.sqrt(sum(V*V for V in(a7([(g[b][k]>>c)&1 for g,f in x],[(f[b][k]>>c)&1 for g,f in x])for k in(0,1)for c in i(32)))/64),4)
 K=y[160+4*52:];v=len(K)//52;J=int(v==4);p={b:0 for b in(18,19,20,21,22,38)}
 for a in(o("<13I",K,52*m)for m in i(v)):
  F=a[12];X=(F-2097152)&h;N,M=A(list(a[:8]),a[8],a[9],a[10],a[11],1);O,G=A(list(a[:8]),a[8],a[9],a[10],(a[11]+2097152)&h,1)
  if M[16]!=0x7d7caace or G[16]!=0x7d7caace or M[17]!=((992490531+F)&h)or G[17]!=((992490531+X)&h)or N[17][4]!=((B+F)&h)or O[17][4]!=((B+X)&h):J=0
  for b in p:p[b]+=sum((N[b][k]^O[b][k]).bit_count()for k in i(8))
 Q={b:round(p[b]/v,3)for b in p};T=int(J and all(ac<Q[b]<al for b,ac,al in((18,18,44),(19,46,84),(20,76,114),(21,104,142),(22,108,148),(38,108,148))));a2=int(len({tuple(l(C,[m]+[0]*15)[1])for m in i(64)})<64);z=int(am and S and P and a3 and ab and ai==0);ao,t,ax,ap,D,af,aw,aq,_=a0(R,32,2,8);aa=int(z and s==4 and T and d[18]<28 and d[20]>28 and e[20]<e[18]*0.8 and a2==0 and t==1792 and D==129024);assert aa==1,(z,s,T,d,e,a2,t,D);return dict(zip(Z[:16],(z,E,round(au,4),d[18],d[20],e[18],e[20],Q[22],ao,t,ax,ap,D,af,aw,aq)))
def am(F):m=bytes.fromhex(F);J=D(m).digest(96);f=[G(J[4*b:4*b+4],"big")for b in i(24)];a=f[0];r=int(all(((a^e)+u(a^e))&31==(a+u(a))&31 and((a^e)+j(a^e))&31==(a+j(a))&31 for e in I));A,M,z,w,E,q=U(m,16,1024);c=f[:16];g=[l(C,c[:15]+[c[15]+k&h])[1]for k in i(8)];s=int(len({tuple(x)for x in g})<8);O=sum((g[b][p]^g[k][p]).bit_count()for b in i(8)for k in i(b+1,8)for p in i(8))/28.0;n=l(C,c[:15]+[f[16]])[0];o=l(C,c[:15]+[f[16]^256])[0];t=lambda d:(n[d][0]^o[d][0]).bit_count()+(n[d][1]^o[d][1]).bit_count();H,y,N,_,L,B,_,K,v=a0(m,4,2,4);assert r==1 and q==1 and s==0 and y==48 and L==448;return dict(zip(Z[16:],(r,q,E,A,M,z,w,s,round(O,2),t(18),t(38),H,N,B,K,v)))
ao=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":ad(t["seed"])if int(t["trial"])==0 else am(t["seed"])}for t in ao["trials"]]},separators=(",",":"),sort_keys=True))
