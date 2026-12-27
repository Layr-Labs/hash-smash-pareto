import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;P=[p for p in range(2,175)if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32))for p in P)
IM=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000);CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200;A6,E6=(CA+W6)&M,(CE+W6)&M
ES="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";XX=(0.,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MS=tuple(",".join([f"{v:08x}"]*4)for v in(0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
R0=((16,W6,(W6+D)&M),(15,W5,(W5+D5)&M),(14,W4_,(W4_+D4_)&M),(13,0,D3),*((r,0,0)for r in(12,11,10,9)))
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0q`SPh9{4BWq<;{4bwa>@w=;ohw9w8}_dlv$muvfZ527W$%DO$<UZg+&tC;pZxv@wBySm$RZJp&0O#&sfS%9LK?4Udt|d5a7v1BVI`{|C(_Ck?7+kK5%wgiPklwQyoHjNTnrKD2P%`cMj#VmiN|v5OrbciCd@ipsGa|^NdMV1$AcfU<7}%TY)l<UBicz5bi#cUjX)LcBT!)>fh=+?shnvPPv3e$uw7E0Xx8)~-eQf_c&6TB$LNyZ=0MudA0{+QNBoqaV$wLpUPu=v5iLlaGXUl^WWixYD#YADVZ#@X4kpQkdEW3DwU(QNp*Sc`2;(}RpiFgs+y|yv{~%?+zbv~~XMI-?y*fbypLvK1n}4n!(7#NOCeTW2td2ySM+m<{?jv!+=1b}pL(m!S)vpo<6|s@W--A55-ZQ}7rQn;9q?x!MSJY35rovq3LrNEy7A+#78j5XSq?+UZl@x<p_>guUkhS|QUuZMtRU|#VWg*n*25f^v8?g=V-*6H@v5elQU4X;ch%6P}5M(Xp)!V3i=ouNGMcksNcZuC?;nn*n0Fg@Ig?50suGe__u-2tTO55O_;RDf)eJTlH=k$a3iw(JWN!5Frn#vXo%5u^E(2NDbZMtcJ%r(^Rslm$uri$JGTJf{vXMpPlfFea41NZj1=Wr{7{uE$j$?0B=>0KUz^aJW`J~aZ?^2W&5-;7Sdu*GzB-{d#^`_W9>n|R<&v6Z|4Lg$%GQwv%YlK)_msPaPQ0Qvt8j&!&^V^26KFOzjjvc6ieE;Zb;FM$qg(YZ?=RH>1I;(!)FAgQKhA@E?T49?0n0@ikESAj%hVUQHC&&`LSv@w&-R57UrIYt)k<fWJnR`Up${ry&eW(4RngXOsAC42oZR1)@U2V0h-YcGof&{XguSXj4x6ahMockUMKdDB`6eT|!8-Nq2-qTCbK<nL`QZ~<j9&rK1@zM5sn4E##*tf6bSW9D=Oy`qy;od+nO)<2QSzwtRU+a;k|(r5p{xM)AH1atj{Zwy!hIT(ul3in$gSuY%d#IzEdUq|{qTID?EgC}lIZQuv4uL0(hXMW%4Z8bs^W6=q2<~<bd4qAJ6J8k~UKfUh*oc(>O5LX8e>}QIWkxN$IScxrvQ9F<W`-%Q+EUF(^6koj?h=&H~aXo{h7PU*-Ja@c(45ZtGJJxAXFC}WIujip1;AAi{d!mnj!(2crPtt~E4;nG|(mU%CI^EcvQ4MI!FX2~b^mSw=V?;^SKx>_#C%FD(-%U!=InYyGUs>v!?7&HsRj%NVNlmkW#nOc>bPb1tiKhx%P;UGS&{(t>T_K@}Hpd-1!i{(BNX^B{YOOSwmSQ9*T^<y(Z*eh{M&8H+v?D#?yBx|~wbq&314c^1)g$VaMk&MjFXdaMv&E34`1XG=kwLjJQP5!0fu(?bO9|=V(3-*LAOOW{06mN*{a}1k90A&`*?0m61nN{eKa&BB+H2k4G)K04SPANA=tGqZcj_`{y(A${VximN8s*}gnbsJ57fn-hxQ?z;c%HorPPw&$>=>P~u!FdYxZGr(2hDq-3n;Iqt%n-PY<7o$6j)KQZc1mJtn~=?-qU|SCkmSH{y7<Wf_HKvE9urszdmm@CDW>BS)VJ0An5Gwpf89F63XHFY{v$NX{j%Xc)ky_AjF*XHJZ3RrVB||VTM^oy<^S}CBo0Uw`MPn1#S3GukW;YcjqR|D14dZOySU|;>)8>{KP9#7_n%qLY`UE{OUXxuXnyM8Y4ujRTy4SqBhT+efx^VTf=ABb<H@eX^MnZ^TI=oXh!H7bS6F!^~~_qx0L?L18?I3msGfmQ8JiN7vHolSx$7PuEy!>q>lI0L=07hgt(qc%2tyTBnObPbOnViVw3@{V6Ei<NLnlUAWCA>)1Xw?K=$hP8|{aJF-o@$ZR)81HFOn)5xvb;V1_N``Iq#2<Yra&o4BX`-I4BG!iM3#Ice?Dm;@*^pxPOaeB8kf@K*vK**h}zry=005r^BOFZh|nRH7)6@JZJrrBZ=K+;;uF`(!|XQ?QG7Qm0r9eZ7T655KhX%h{9Qj&caMhR?!a=+Kg~o0^~iH8_XYmN_&+ep{Wbqfhqez<^p^un8fL)NKFo>}(q#&)>z)l7-AT-$d`pq#FVc%wA5pPivyOwDlCd-Lc^@ZwXf~b94bCX%!EZ<5EEFak>gR!E{_JnWxitr^*Jg*$M%Bt3I$<Q~!qZGuJEp$E)|Apd?|eOJW~Pk;Wpu7b2iGpTO6B3#Aty{G#nfu%&BPU~7voEX@~8M}g=SAKqGjqHUl%CA7hN@plYO{6Z4I!x$fAny8XYUZf6E5-gwexLZ(cr0;wn)euO=EN?^<C?R%zGc~yC&kgDV<WnqrEmCqUEkEjq$HA-%H1Qo5R-3Lwg2Zync|smltHFJ7r&yBvI6HkTT~aF{RXVRIjJfKl`jdcI@t>fyr&1a*t2l*$yQCuvl;h&S@Dx0@DP3+mSb|tg2v9k?Ay|auly%)}GM0k58Oa=O`)&ju-H^#?qxasm{DQn$U(&4UT(-AvP?jz{Sb!2}LVG&5rp6I?g~^Au{F9tu8ZQzcz)-HkJF7Y5Eeed?GbYe~RTdo7h9a5*?n(&1ju_I{35df!kTJ?zpAY!Ify8ak%dxli49@0+cy9x`=Ckz&u1rDCXa{hkQ<NsMP(XAtz;YtRTzLlvyaRcRH!U#hrjKB7yk+J~L)21->UNoN6Gy8S>3j+#zLo$0_^Gj~R?xn)00HX|sTKeLQz8EMvBYQl0ssI200dcD"));nw=_B[0];o=1;RW=(D9,D0,D1,D2,D3);H=hashlib.sha256;U=struct.unpack_from
PW=[(v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M))for v in(U("<19I",_B,o+76*i)for i in range(nw))];o+=76*nw
ns=_B[o];o+=1;SH=[];JD=lambda x:json.dumps(x,separators=(",",":"));R_=round;G_=0x9E3779B97F4A7C15
for _ in range(ns):
 row=[]
 for _ in range(20):
  v=sh=0
  while 1:
   b=_B[o];o+=1;v|=(b&127)<<sh
   if b<128:break
   sh+=7
  row.append(v)
 SH.append(tuple(row))
_D=json.loads(_B[o:].decode());XR,RS=_D["e"],_D["r"]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c);d0=lambda w,d:(s0((w+d)&M)-s0(w))&M
def sm(x):z=(x+G_)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return(z^(z>>31))&N
def st(s,w,k):a,b,c,d,e,f,g,h=s;i=(h+S1(e)+CH(e,f,g)+k+w)&M;j=(S0(a)+MJ(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def bk(A,E,w,k):t=(A[3]-S0(A[2])-MJ(A[2],A[1],A[0]))&M;A.insert(0,(E[3]-t)&M);E.insert(0,(t-S1(E[2])-CH(E[2],E[1],E[0])-k-w)&M);return t
def vw(e):
 b,a,c=e;L=R=b
 for r in range(4,16):L=st(L,a[r],K[r]);R=st(R,c[r],K[r])
 L=st(L,W6,K[16]);R=st(R,(W6+D)&M,K[16])
 if not((L[0],L[1],L[4])==(R[0],R[1],R[4])and(L[0]&XA)==XA and(L[1]&(XA|G0))==(XA|V0)and(L[4]&ME)==VE and(L[5]&G2)==V2 and(R[7]&G4)==G4 and(L[2]&M9)==A1 and(R[2]&M9)==A2 and(L[2]^R[2],L[3]^R[3],L[5]^R[5],L[6]^R[6],(L[7]-R[7])&M)==(M9,D,M0,N9,DE)and((L[0]-W6)&M,(L[4]-W6)&M)==(CA,CE)):return 0
 y=(d0(a[12],D2)+D1)&M;return int(((d0(a[13],D3)+D2)&0x7C)==0 and any(((y+d)&15)==0 for d in IM))
def er(S,e=32,L=64,mt=4096):
 r,t,w,x,z,O,A,Q,E,F,l,m,R=S;vs=(E,F,l,m,R,r&t,r^t,w&x,w^x,z&O,M^z,A&Q,M^A)
 j=[set()for _ in range(e+1)];j[0].add(2);q=[{}for _ in range(e)]
 for b in range(e):
  G,I,q1,q2,J,T,W,V,X,Y,k1,Z,k2=((v>>b)&1 for v in vs);tb=q[b];C=j[b+1]
  for s in j[b]:
   f=[]
   for u in(0,1):
    a,y,c,d=G+u+((s>>5)&1),I+u+((s>>4)&1),q1+u+((s>>3)&1),q2+u+((s>>2)&1);g=(T^(W&(a&1)))+(Z^(k2&(d&1)))-(V^(X&(y&1)))-(Y^(k1&(c&1)))-J+(s&3)-2
    if not(g&1):ns=((a>>1)<<5)|((y>>1)<<4)|((c>>1)<<3)|((d>>1)<<2)|(((g>>1)+2)&3);C.add(ns);f.append((u,ns))
   if f:tb[s]=f
  if not C:return[]
 h=[set()for _ in range(e+1)];h[e]=set(j[e])
 for b in range(e-1,-1,-1):h[b]={s for s,f in q[b].items()if any(ns in h[b+1]for _,ns in f)}
 if 2 not in h[0]:return[]
 p=[];k=[(0,2,0,0)];B=0;mk=(1<<e)-1
 while k and B<mt and len(p)<L:
  B+=1;b,s,i,n=k.pop()
  if b==e:p.append((-n)&mk);continue
  f=q[b].get(s,())
  if i<len(f):
   k.append((b,s,i+1,n));u,ns=f[i]
   if ns in h[b+1]:k.append((b+1,ns,0,n|(u<<b)))
 return p
def _d1(w):
 t,u,v=(sm((w+k)&N)for k in(1,2,3));n=(t&M&~(XA|G0))|(XA|V0);p=((t>>32)&M)&~M9;q=(u&M&~(M0|G2))|V2;s=((u>>32)&M)&~N9;d=(v&M)|G4;a=(v>>32)&M
 g=[a,p|A1,n,A6];h=[a^D,p|A2,n,A6];i=[(d+DE)&M,s|N9,q|E1,E6];j=[d,s,q|E2,E6];l={};m={}
 for r,wl,x in R0:l[r]=bk(g,i,wl,K[r]);m[r]=bk(h,j,x,K[r])
 e,f=(g[3]-S0(g[2]))&M,(h[3]-S0(h[2]))&M;b,c=(l[12]-S1(i[6])-K[12])&M,(m[12]-S1(j[6])-K[12])&M
 return g,h,i,j,l,m,e,f,b,c,(D4-(c-b-D2)+(f-e))&M
def lm(O,L=64):
 B=I=E=A=G=C=0;F=1
 for Q in range(L):
  c,d,a,b,r,s,p,q,m,n,l=_d1(O^((Q*0xD1B54A32D192ED03)&N))
  u=er((d[2],d[1],c[2],c[1],b[6],b[5],a[6],a[5],(b[4]-s[9])&M,(a[4]-r[9])&M,b[4],a[4],l))
  if u:
   B+=1;I+=len(u);t=((d[2]-c[2])-(S0(d[1])-S0(c[1]))-((s[11]-r[11])-(S1(b[5])-S1(a[5]))-D1))&M
   for z in u:
    e,f=(a[4]-z)&M,(b[4]-z)&M;g,h=(e-r[9])&M,(f-s[9])&M
    if((MJ(d[2],d[1],h)+CH(a[6],a[5],e)-MJ(c[2],c[1],g)-CH(b[6],b[5],f))&M)!=l:F=0
    E+=((d0(z,D3)+D2)&15)==0;v,w=(p-MJ(c[2],c[1],g))&M,(q-MJ(d[2],d[1],h))&M;j,k=(m-CH(a[6],a[5],e))&M,(n-CH(b[6],b[5],f))&M
    i=er((d[1],h,c[1],g,b[5],f,a[5],e,(k-w-D2)&M,(j-v)&M,(k-D2)&M,j,t),32,32,2048)
    if i:
     A+=1;G+=len(i)
     for x in i:y=(d0(x,D2)+D1)&M;C+=any(((y+J)&15)==0 for J in IM)
 return B,I,E,A,G,C,F
def rw4(s6,nt=384):
 E=C=B=A=0;rn=s6^0x7277346368333000
 def _rf(eq,fn,lm_=4):
  nonlocal rn;out=[]
  for w6 in er(eq,6,6,256):
   rn=(rn+G_)&N;w=w6|(sm(rn)&0xFFFFFFC0)
   if fn(w):out.append(w)
   if len(out)==lm_:break
  return out
 f3_=lambda w:((d0(w,D3)+D2)&1)==0;f2_=lambda w:any(((d0(w,D2)+D1+im)&1)==0 for im in IM);f1_=lambda w:((d0(w,D1)+D0)&1)==0;Z=lambda w:((d0(w,D0)+D9-D)&1)==0
 for td in range(nt):
  g,h,i,j,m,n,X,Y,V,W,rh3=_d1(s6^((td*0x94D049BB133111EB)&N))
  I=_rf((h[2],h[1],g[2],g[1],j[6],j[5],i[6],i[5],(j[4]-n[9])&M,(i[4]-m[9])&M,j[4],i[4],rh3),f3_)
  E+=len(I);rh2=((h[2]-g[2])-(S0(h[1])-S0(g[1]))-((n[11]-m[11])-(S1(j[5])-S1(i[5]))-D1))&M
  for T in I:
   c,d=(i[4]-T)&M,(j[4]-T)&M;a,b=(c-m[9])&M,(d-n[9])&M;O,Q=(X-MJ(g[2],g[1],a))&M,(Y-MJ(h[2],h[1],b))&M;r,s=(V-CH(i[6],i[5],c))&M,(W-CH(j[6],j[5],d))&M
   G=_rf((h[1],b,g[1],a,j[5],d,i[5],c,(s-Q-D2)&M,(r-O)&M,(s-D2)&M,r,rh2),f2_);C+=len(G)
   for S in G:
    e,f=(r-S)&M,(s-S-D2)&M;k,l=(e-O)&M,(f-Q)&M;J,L=(g[2]-S0(g[1])-MJ(g[1],a,k))&M,(h[2]-S0(h[1])-MJ(h[1],b,l))&M
    p,q=(m[11]-S1(i[5])-CH(i[5],c,e)-K[11])&M,(n[11]-S1(j[5])-CH(j[5],d,f)-K[11])&M;rh1=((h[1]-g[1])-(S0(b)-S0(a))-((n[10]-m[10])-(S1(d)-S1(c))-D0))&M
    F=_rf((b,l,a,k,d,f,c,e,(q-L-D1)&M,(p-J)&M,(q-D1)&M,p,rh1),f1_);B+=len(F)
    for R in F:
     t,u=(p-R)&M,(q-R-D1)&M;v,x=(t-J)&M,(u-L)&M;t6L,t6R=(g[1]-S0(a)-MJ(a,k,v))&M,(h[1]-S0(b)-MJ(b,l,x))&M
     y,z=(m[10]-S1(c)-CH(c,e,t)-K[10])&M,(n[10]-S1(d)-CH(d,f,u)-K[10])&M;rh0=((b-a)-(S0(l)-S0(k))-((n[9]-m[9])-(S1(f)-S1(e))-D9))&M
     A+=len(_rf((l,x,k,v,f,u,e,t,(z-t6R-D0)&M,(y-t6L)&M,(z-D0)&M,y,rh0),Z,8))
 return E,C,B,A
def l5(A,y=64):
 e=A^0x523546364C495645;r=m=n=p=0
 for u,j,k in PW:
  s,d,f,h,t=u[3:];q=(s+t+S1(d)+CH(d,f,h)+K[4])&M;b,c=(q+j[4])&M,(q+k[4])&M;w=(k[6]-j[6])&M;l=b^c;x=~l&M
  e=(e+G_)&N;a=sm(e)&M;z=(CH(c,d,a)-CH(b,d,a))&M;v=a&l
  for _ in range(y):
   e=(e+G_)&N;i=v|(sm(e)&x);m+=((CH(c,d,i)-CH(b,d,i))&M)!=z;g=(d0((f-i)&M,w)+D4_)&M;n+=(g&15)==0;p+=(g&255)==0;r+=1
 return r,m,n,p
def wl(i,l,g):d=lambda a,b:sum(x*y for x,y in zip(a,b));c=sum(g);h,j=d(g,i),d(g,l);e,f=d(g,[x*x for x in i]),d(g,[x*y for x,y in zip(i,l)]);k=c*e-h*h;return(e*j-h*f)/k,(c*f-h*j)/k
def vs():
 X=all(H(V.encode()).hexdigest()[:16]==S for V,S in RS);q=[];r=1;p=[[0]*4 for _ in range(7)]
 B="shard,rung,masks,seed,start_tid,end_tid,N,eq13,vis13,f13,eq12,vis12,f12,vis11,f11,eq10,vis10,f10,cores,dist_tids,sum_c2,completed_fixed_N,cap_fails".split(",")
 for a in SH:
  ri,si,f,b=a[:4];rg="A6_OPT"if ri==6 else f"A{ri}";W="0x"+(RS[12][1]if ri==6 else RS[5+si if ri==5 else ri][1])
  q.append(JD(dict(zip(B,(f"{rg}_s{si}",rg,MS[ri],W,f,f+b,*a[3:])))))
  if a[18]!=1 or a[19]!=0:r=0
  for j,v in enumerate((b,a[15],a[16],a[17])):p[ri][j]+=v
 L=H(("\n".join(q)+"\n").encode()).hexdigest()==ES;h=[];e=[];g=[];c=0.
 for ri in range(7):
  b,i,O,d=p[ri];T,m,Q,R,k,l=XR[ri]
  if(b,i,O,d)!=(Q,R,k,l):c=999.
  y=math.log2(b/i);A=math.sqrt(d)/(i*math.log(2.));c=max(c,abs(y-T),abs(A-m));g.append(XX[ri]);h.append(y);e.append(A)
 n=[1./(s*s)for s in e];F,I=wl(g,h,n);J=sum(w*(y-(F+I*x))**2 for w,x,y in zip(n,g,h))
 C,G=wl(g[:-1],h[:-1],n[:-1]);E=h[6]-(C+G*g[6])
 u=31665./40000.;Y=(893903.-31665.*u)/39999.;t=math.log(80.);z=-math.log2(u-(math.sqrt(2*Y*t/40000.)+7*64*t/119997.))
 return(len(SH)if(X and r and L and c<1e-8)else 0),R_(c,12),R_(E,4),R_(J,4),R_(z,6),R_(abs(z-0.501692),12)
def main():
 A=json.loads(sys.stdin.read());p=[]
 for l in A["trials"]:
  m=int(l["trial"]);c=int.from_bytes(H(bytes.fromhex(l["seed"])).digest()[:8],"big")
  j,z,k,s,y,t,q=lm(c,64);i,b,a,d=l5(c,64)
  if m==0:
   B,v,E,r,C,u=vs();x=sum(vw(w)for w in PW);h,g,f,e=rw4(c,1536)
   n={"mini_tids":64,"eq13_hits":j,"f13_k4_pass":k,"r5_live_bad":b,"f6_live_k4":a,"swar_dfs_parity_ok":q,"shards_verified":B,"max_rate_err":v,"h4_chi2_recomp":r,"s3_eb975_ucl_b":C,"s3_eb975_err":u,"partial_wits_ok":x,"rw_prod_f13":h,"rw_prod_f12":g,"rw_prod_f11":f,"rw_prod_f10":e}
  else:h,g,f,e=rw4(c,192);n={"mini_tids":64,"eq13_hits":j,"eq13_roots":z,"f13_k4_pass":k,"eq12_hits":s,"eq12_roots":y,"f12_k4_pass":t,"swar_dfs_parity_ok":q,"r5_live_roots":i,"r5_live_bad":b,"f6_live_k4":a,"f6_live_k8":d,"rw_prod_f13":h,"rw_prod_f12":g,"rw_prod_f11":f,"rw_prod_f10":e}
  p.append({"trial":m,"message_a_hex":None,"message_b_hex":None,"observations":n})
 sys.stdout.write(JD({"schema_version":1,"trials":p})+"\n")
main()
