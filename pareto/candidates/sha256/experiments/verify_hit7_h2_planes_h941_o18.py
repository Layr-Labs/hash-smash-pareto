import hashlib,json,lzma,math,struct as st,sys;i,q,a6,D,G=range,st.unpack_from,st.unpack,hashlib.shake_256,int.from_bytes;h,X,N,a2,M,o=0xFFFFFFFF,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,100794368,0x80000000;S=[0]*8+[o,X,o,N,a2,0,0,0];L=(0,o,0x40000000,0xC0000000);W=(o,)+(0,)*14+(1024,);y=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));T=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in i(2,170)if all(n%d for d in i(2,n))][:39])
def af(e,c):
 b=0
 for d in e:a=ord(d);b=b*91+(a-33)-(a>34)-(a>61)-(a>92)
 return b.to_bytes(c,"big")
E=lzma.decompress(af("#e/UlBQjz+d`C)td||#+%RC7,8IUE7iCL1V#133a5{p>tf89Q]e'QQsRlFuB*K@eS)Nrg'NMcXoDQx!;$:$qH9E)Y$#bcf<_OJH`<kQgFpMZv%BK3z-%m%%&DbBSmfucW$a1_i^Tk9JG@EDML9Q#Y+r{l9*9noI}hi~YtGna(Zr_xJminHOBWTy?h?Z/5cCF_n0vN?ep^TF>;$PVnv2_(Aymh&Yv!?[X2vM)~K1O|z2<D~M!p}(U~S|pimJ:qHlQsXLO{88l)s^W5B&OK!*qNMt&EMyjnDP<KP8AA[p{6N(o?M:n*T9t:Mso{-)}JY$kV)SVIpm4cuqdw1wtF{rYVP&s+:XMMAylcV)^_Q4_&NfHv#pNALU{&(QH;WHBZkD6Tro~hHG5)LFG3zygqZ2mfE7k6J{$CGCQK)|To3J?;d?KSf_!27)17dTx'll0o}SkTUbV1f<!)N2^x'Y}J#jAPnQ8;D~;{SU5s`lOzw*&K?`p^r$6li%:(oZ}3t-xw#o_h$T)Cm0QvFA__>wF:a%7nLu>-<1*vI(PU8sCT[Y:ymGYR'}PM:5x0#nHjI-m7WreY(>'5OGN#]!wY>:'T/I%)S`q#s]h1p^<-D:i^nCCKQ2P.b<!(+>Wi>j;~XZ3Mi~oxcjsn/bxW#l_#.z6RM/9AH%k3Ow|V:)0Ef}Sz_RbSnvV1X#VX:ib4R$9TR@Elj&qc^1-?I6_[Pymr}]O_3`)n_1!8{_Ai{P~!{Hd%YT/]a.2-ST)DfEpkpBUNGlChHwiaw}dUzdxH!)-Hy^kq)-P.4el5Qi1(:I*,a*#1knGDiPd/{j.NdZ^>7$D[&`IM$(y}kc6D<E*%Z32>6u~}it<8Z>gO!TK,qANGRF_[B+5G`ex{}^JcQP/>`:7>~s){j2HUTL<KnY`Am0<lYZ^Zc*{O[Us:I7;'K~QKm^]K{Npp)jKmU,)7*Tt1}qlW`<J0PEKoPlN<%R<m&ND-F}kjGYb3nu`:A>P/'QZu2&+%jKe*VhZ.:JVUgiAYRWY#,GP?lFajW2.}y;",838),3,None,[{"id":33,"lc":3,"dict_size":16384}])[:1113];F=q("<18I",E,0);B=E[72:648];a9,ai,a8,ac,I,al,ad,ag,H,ab,ae,ak,V,R,a1,a4,J,O,Z,a3,P,A,K=q("<23I",E,648);a5=E[740:].decode().split();Q=tuple((b+(128 if k&1 else 0)+(134218752 if k&2 else 0))&h for b in F for k in i(4));ao=q("<8I",B,0);ah=(q("<16I",B,32),q("<16I",B,96));l=lambda x,n:((x>>n)|(x<<(32-n)))&h;s=lambda x:l(x,2)^l(x,13)^l(x,22);j=lambda x:l(x,6)^l(x,11)^l(x,25);r=lambda x:l(x,7)^l(x,18)^(x>>3);aa=lambda x:l(x,17)^l(x,19)^(x>>10);v=lambda e,f,g:((e&f)^((~e&h)&g))&h;u=lambda a,b,c:(a&b)^(a&c)^(b&c);Y=lambda w:((r((w+X)&h)-r(w))&h)==M
def z(c,d=39):
 a=list(c)
 for b in i(16,d):a.append((aa(a[b-2])+a[b-7]+r(a[b-15])+a[b-16])&h)
 return a
def m(p,w,r=0):
 o=z(w);a,c,d,g,b,e,f,l=p;q={}
 for k in i(39):
  n=(l+j(b)+v(b,e,f)+T[k]+o[k])&h;t=(s(a)+u(a,c,d))&h;a,c,d,g,b,e,f,l=(n+t)&h,a,c,d,(g+n)&h,b,e,f
  if k in(17,18,19,20,21,22,38):q[k]=(a,c,d,g,b,e,f,l)if r else(a,b)
 return q,[(p[x]+y)&h for x,y in enumerate((a,c,d,g,b,e,f,l))],o
def C(x,z,y,B,D,w=0):
 a,g,d,e,c,k,f,r=x;n=(z,y,B,D,a9,ai,a8,ac,I,al,ad,ag);l=[]
 for b in i(12):o=(s(a)+u(a,g,d))&h;q=(n[b]+e-o)&h if b<8 else n[b];p=(q-e)&h;l.append((p-r-j(c)-v(c,k,f)-T[b])&h);r,f,k,c,e,d,g,a=f,k,c,q,d,g,a,(p+o)&h
 t,_,A=m(x,l+[H,ab,ae,ak],w);return(t,A)if w else t
def U(x,r,n,o):
 j=list(a6("<16I",D(b"h7b:"+x).digest(64)));d=a6(f"<{r*n*(1+2*o)}I",D(b"h7c:"+x).digest(4*r*n*(1+2*o)));a=0;b=[]
 for _ in i(r):
  j[15]=(j[15]+1)&h;s=m(y,j)[1]
  for _ in i(n):
   E=d[a];a+=1
   for _ in i(o):l=C(s,E,d[a],d[a+1],d[a]^d[a+1],1)[1][:16];a+=2;b.append((l[0],m(m(s,l)[1],W)[1][7]^m(m(s,[(l[c]+S[c])&h for c in i(16)])[1],W)[1][7]))
 w=len(b);p=g=q=k=t=u=0;J=sum((H&255)==0 for _,H in b)
 for c in i(w):
  F,f=b[c];z,I,K,G=(f&15)==0,(f&255)==0,(f&1023)==0,(f&4095)==0
  for B in i(c+1,w):
   A,e=b[B]
   if F==A:p+=1;q+=z and(e&15)==0
   else:
    g+=1
    if I and(e&255)==0:k+=1;t+=K and(e&1023)==0;u+=G and(e&4095)==0
 v=g/65536.0;return J,p,q,round(q*256.0/p,4),g,k,round((k-v)/math.sqrt(v),4),t,u
def aj(a,b):f=len(a);g=sum(a)/f;h=sum(b)/f;i=sum((d-g)**2 for d in a);e=sum((c-h)**2 for c in b);return 0.0 if not i or not e else sum((d-g)*(c-h)for d,c in zip(a,b))/math.sqrt(i*e)
def am(y,t):
 z=(j(K)-j(A))&h;w=(v(K,P,Z)-v(A,a3,O))&h;x=(u(J,a4,R)-u(J,a1,V))&h;e=set();c=int(len(F)==18 and len(Q)==72 and y and t)
 for n in i(18):
  for s in i(n+1,18):
   a=(F[s]-F[n]+136316032)&h
   if not(a&~408948096)and((a>>7)&3)<3 and((a>>10)&3)<3 and((a>>21)&3)<3 and((a>>10)&3)==((a>>27)&3):c=0
 for d in Q:
  r=(d-2097152)&h
  if(d&2097151)!=(r&2097151):c=0
  for b in(d,r):
   if b in e:c=0
   e.add(b);l,p,g=(A+b)&h,(K+b)&h,(J+b)&h;q=(j(p)-j(l))&h;k=(v(p,P,Z)-v(l,a3,O))&h;m=(u(g,a4,R)-u(g,a1,V))&h;f=24+q+k
   if q!=z or k!=w or m!=x or((0x80000040+f)&h)!=0 or((f+m)&h)!=o:c=0
 return int(c and len(e)==144)
def a0(x,k,s):
 E=C=t=p=F=0;u=1;n=D(b"h931_t:"+x).digest(k*1024);y=D(b"h931_c:"+x).digest(k*1024);b=e=0
 for A in i(k):
  K=L[A&3];l=j=None
  for _ in i(s):
   if b+6>len(n):break
   m=G(n[b:b+2],"big")&511;N=G(n[b+2:b+6],"big");b+=6;c=((0x3ffe3c0f|(((m>>6)&7)<<4)|((m&7)<<7)|(((m>>3)&7)<<14)^K)-r(N))&h
   if Y(c):l=c;break
  for _ in i(s):
   if e+4>len(y):break
   c=G(y[e:e+4],"big");e+=4
   if Y(c):j=c;break
  if l is None or j is None:F+=1;continue
  w=ah[A&1]
  for g,v in((0,l),(1,j)):
   a=list(w);a[9]=v;a[0]=(a[0]-(v-w[9]))&h;q=[(a[d]+S[d])&h for d in i(16)];J,O=z(a,27),z(q,27);f=[(O[d]-J[d])&h for d in i(27)];B=not any(f[18:24])and f[24]==M and f[25]==0
   if not B:u=0
   H=B and f[26]==o;I=H and z(a)[27:]==z(q)[27:]
   if H:C+=g;E+=1-g
   if I:p+=g;t+=1-g
 return E,C,t,p,F,u
def an(ah):
 X=bytes.fromhex(ah);R={(0x76fa8983+(at<<12)+(ae<<17)+(ac<<23)-(aq<<25)-a7*0x70000000)&0x7fffffff for at in(0,1,2)for ae in(0,1)for ac in(0,1)for aq in(0,1)for a7 in(0,1)};au=int(len(R)==48 and all(ai&0x7fffffff in R for ai in ao));J=int(all(((0x76fa8983^c)+s(0x76fa8983^c))&31==(0x76fa8983+s(0x76fa8983))&31 and((0x76fa8983^c)+j(0x76fa8983^c))&31==(0x76fa8983+j(0x76fa8983))&31 for c in L));Q=int(((j(I^o)-j(I))&h)==32505792 and((r((H+a2)&h)-r(H)+N)&h)==0);a6=am(J,Q);g=16;D,Y,az,ay,aw,aa=a0(X,g,1024);av,af=D/g,Y/g;z=(D+Y)/(2*g);ab=(2*z*(1-z)/g)**0.5 if 0<z<1 else 1.0;ag=(av-af)/ab;M=B[160:160+4*52];p=len(M)//52;x=[(C(list(a[:8]),a[8],a[9],a[10],a[11]),C(list(a[:8]),a[8],a[9],a[10],a[12]))for a in(q("<13I",M,52*l)for l in i(p))];e={};d={}
 for b in(18,19,20,22,38):e[b]=round(sum(((f[b][0]^k[b][0]).bit_count()+(f[b][1]^k[b][1]).bit_count())for f,k in x)/p,3);d[b]=round(math.sqrt(sum(K*K for K in(aj([(f[b][n]>>c)&1 for f,k in x],[(k[b][n]>>c)&1 for f,k in x])for n in(0,1)for c in i(32)))/64),4)
 T=B[160+4*52:];w=len(T)//52;G=int(w==4);t={b:0 for b in(18,19,20,21,22,38)}
 for a in(q("<13I",T,52*l)for l in i(w)):
  v=a[12];a3=(v-2097152)&h;V,S=C(list(a[:8]),a[8],a[9],a[10],a[11],1);Z,a1=C(list(a[:8]),a[8],a[9],a[10],(a[11]+2097152)&h,1)
  if S[16]!=0x7d7caace or a1[16]!=0x7d7caace or S[17]!=((992490531+v)&h)or a1[17]!=((992490531+a3)&h)or V[17][4]!=((A+v)&h)or Z[17][4]!=((A+a3)&h):G=0
  for b in t:t[b]+=sum((V[b][n]^Z[b][n]).bit_count()for n in i(8))
 O={b:round(t[b]/w,3)for b in t};P=int(G and all(ax<O[b]<ap for b,ax,ap in((18,18,44),(19,46,84),(20,76,114),(21,104,142),(22,108,148),(38,108,148))));W=int(len({tuple(m(y,[l]+[0]*15)[1])for l in i(64)})<64);F=int(au and J and Q and a6 and aa and aw==0);al,u,ak,ar,E,a8,ad,a4,_=U(X,32,2,8);a9=int(F and p==4 and P and e[18]<28 and e[20]>28 and d[20]<d[18]*0.8 and W==0 and u==1792 and E==129024);assert a9==1,(F,p,P,e,d,W,u,E);return dict(zip(a5[:16],(F,D,round(ag,4),e[18],e[20],d[18],d[20],O[22],al,u,ak,ar,E,a8,ad,a4)))
def ap(F):l=bytes.fromhex(F);N=D(l).digest(96);f=[G(N[4*b:4*b+4],"big")for b in i(24)];a=f[0];n=int(all(((a^d)+s(a^d))&31==(a+s(a))&31 and((a^d)+j(a^d))&31==(a+j(a))&31 for d in L));A,E,x,J,K,o=a0(l,16,1024);c=f[:16];k=[m(y,c[:15]+[c[15]+g&h])[1]for g in i(8)];r=int(len({tuple(O)for O in k})<8);B=sum((k[b][u]^k[g][u]).bit_count()for b in i(8)for g in i(b+1,8)for u in i(8))/28.0;q=m(y,c[:15]+[f[16]])[0];t=m(y,c[:15]+[f[16]^256])[0];p=lambda e:(q[e][0]^t[e][0]).bit_count()+(q[e][1]^t[e][1]).bit_count();I,z,H,_,M,w,_,v,C=U(l,4,2,4);assert n==1 and o==1 and r==0 and z==48 and M==448;return dict(zip(a5[16:],(n,o,K,A,E,x,J,r,round(B,2),p(18),p(38),I,H,w,v,C)))
a7=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":an(t["seed"])if int(t["trial"])==0 else ap(t["seed"])}for t in a7["trials"]]},separators=(",",":"),sort_keys=True))
