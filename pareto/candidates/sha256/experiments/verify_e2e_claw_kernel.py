import base64 as b6,hashlib as hl,json,lzma,math,struct as st,sys;M=0xFFFFFFFF;M6=(1<<64)-1;L=(1<<256)-1;R=range;Q0=st.unpack_from;Q1=st.unpack;Q2=hl.shake_256;Q3=enumerate;Q4=0x7ffff;Q5=0xc0000000;Q6=R(32);Q7=0x9e3779b97f4a7c15;Q8=0xf7801000;Q9=0x601dcd4;P=[p for p in R(2,312)if all(p%d for d in R(2,p))];K=[int((p**(1/3)%1)*(1<<32))for p in P];_B=lzma.decompress(b6.b85decode(';0lQZv<Uz+f@*MsKrs!;?%s5HjUa&<;xSj34+nN@bCHT6<dSO_`3XOH3mtm$;#@JdE~J^0N3D!f)*qx2=#-=Mpm=a}h_)Y<P3FS@0<;)Uu~B+C#7RljeFX*8u#H10YHmXqiWBhu#c<J`E9UF8s4}gI=`8xj5PH*rBsjiK!e!;w@2Lbw8D=?JHBV4TLv+V0%9WaaFGx`~^izuj`J97`-!!TAAKEv1RX*^Zk)g>ISj}XGfmA)s6*J`U7>vzHK_6CEjb1qo?ks6*@h2ve8&{v=PD;7vm~wUlTRp+U<H|HvrwwnoyB~j)^7PJ^{PV`;P*42!Pnr>Z4sxrtR)3;woW4|`&9>`947xq5cp%b<;tr4m|8%bzrkHKFz*pZl^@6+(QD!l&Bb?q^byh^8E(TkRmoJV51X~GLpq5qR132}f=>An|?BFhkEA;N$3jKV6(lTXbMi(H|T;&S)Dts>@?<$d;zmy?x<d9O-dw2LsSQL;L2&VA?H;7N_U_at6IsuN;w+jo@Ok%)*c`1py191;I=h(+Ar|nQQtLKvMZt9&kd?orP-O=kGkcK(#T|BqE$oqkMw+1$fx_4>*UMyKA!o+fYs9^tqC?(AdooeG-qF^I`YqgxUs;NY2mxvm{O?{eYiQG&yjIhb1PflH&WB&Vg$U+Zg$CVOQRe25ozK?|s#RcPvNz_P4%Zs+_KOsnU2?9M7tMqXSBMy@Rs<V;+bRN9b*mg0s?mxVfI*$80gi+5>>jC02-4SQM$(!@PT%4_8QHcS(Zl%i$KG@ZY4mD%B?zbv;>vXU`GiyU;-C%;LbY;NQ(uJR~CF2@$JenMCYyd5LyE{t}5-;ct<Hf|W{6g2hOhs()s6#SOX(0PUsef9;>uWZUQ?DSMp5V;uz{F`n?1$A}3fEK?xy?yDXz|(nXQDt3#}|bVHC@Yjq~J80ml3fh<Pl0YpsR0WDMMv#>Ub9wXbJzfRDzoZ7j%+e2y(!Fb%yjs6iACcKY{9z$cq<ZT)=$#TF<<J+&4q=1J$@b;hZ>d?c3!->N*(BG&E8$h?$k8`yB%B&PuxAMH7Yt5RPl_Lncs3fd4Fp==V|iOK&!1g>-Rw$@hQJWe8VL$-DL%JETV)SE?^*TkXBZJO;Y?@W4ia47Yv53xSj$*k-?)UZjOcE!)oA&#`xM83m!%YCH-DRd*f;t9l5I%!`%3C&tt>(H!f&c?bmed*x4+e`}N4>YQ~ben}Y(Li{b3uyrjcBBG^tvHEwka;)8(-0u0<+Cn5s+f!rUZhzr9`XBGAqSIFFU`4}Pk@C!vY+}Tw#A=SwfRGRULSP#?4NC8$M)hlJB=@2U@9=B*`(?o_^>XQ)frK;flf5R^a95IROTp_iMmyR^afLcM2$6vpLsWZ8rlfh1#?A!^AiiY?fkW;GE4+e{!Kqm=j{(hG81;;;xQ(=wik+BuvZ4edb?Z7e;s%E+Z7`yFHNjR*LP=-%EZW^|htat+dQ5MHibE<|$?xF)1bHc_bKH%z>n#*QaX7q$ln__K+jrUnTV7b5zL1-gh?HV^sHVXH'),3,None,[{'id':33,'lc':0,'lp':1,'pb':0}]);U=Q0(">90I",_B,0);B1,B2,CV,MX,CP,cM=[*U[:16]],[*U[16:32]],U[32:40],U[40:56],[*U[56:73]],U[73:90];_s=_B[360:];cN=Q0("<442H",_s,442);cO=Q0("<442H",_s,1326);G2=tuple((_s[i]>>2,(_s[i]>>1)&1,_s[i]&1,29+i-cN[i],29+i-cO[i])for i in R(442));bk=Q0("<64H",_s,2210);cm=tuple((x>>1,x&1)for x in bk[:32]);co=tuple((x>>1,x&1)for x in bk[32:]);cf=((283,0),(219,0),(228,1),(300,0),(236,0),(124,1),(177,0),(305,0));cj=((289,0),(222,0),(231,0),(302,0),(240,1),(165,0),(182,1),(307,0));cL=[sum((L<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];cF=(1<<4096)-1;IV=tuple(math.isqrt(p<<64)&M for p in P[:8]);_U=(0,)*8+((1<<30),Q8,Q5,Q9,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,_A,at=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4);WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);au,be,cH,cI=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000;T8,T9,cK=0x87ff000,0x3010000,0x87ff000;H0=H1=0;_D=();T1={0x2000be60,0xe000be60};bh={0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0};bj={0x20013e60,0xe0013e60};T2=bh|bj;b_=34817.0/32768.0;_h=347.6889326254/49152.;a9=26.747594368/math.sqrt(49152.);NF=[sum(1<<l for l in R(256)if(l>>k)&1)^L for k in R(8)];aw=[0x7ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13)for i in R(2048)];rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);bg,cJ=s1(WP[2]),s1(WP[3]);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;_C=(A7-S0(A6)-mj(A6,A5,A4))&M;ar=(A6-S0(A5))&M;CW=(at-A7-S1(_A)-ch(_A,E9,E8)-K[11])&M;cE=(CW-_C)&M
def a8(m,n):
 w=[*m]+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def aX(s,r,w):_=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;a=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+_)&M;s[0]=(_+a)&M
def J(B,m):
 w=a8(m,39);s=[*B]
 for r in R(39):aX(s,r,w[r])
 return[(i+v)&M for i,v in zip(B,s)]
def cT():
 e=[s0(1<<j)for j in Q6];a=[sum(1<<j for j in Q6 if(e[j]>>i)&1)|(1<<(32+i))for i in Q6]
 for c in Q6:
  p=next(r for r in R(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c]
  for r in Q6:
   if r!=c and((a[r]>>c)&1):a[r]^=a[c]
 return[sum(1<<i for i in Q6 if(a[i]>>(32+j))&1)for j in Q6]
IC=cT()
def bO(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pB=lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9);do=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1));bF=lambda w:((s0((w+(1<<30))&M)-s0(w))&M)==T8;dj=lambda w:((s0((w+Q8)&M)-s0(w))&M)==T9;ai=lambda w:((s0((w+Q5)&M)-s0(w))&M)==cK;_P=lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+Q9)&M)-s0(w))&M)
def c8(d):
 m=1
 for b in Q6:f,q,w=(0x80829d01>>b)&1,(0x20000>>b)&1,(d>>b)&1;n=0;[n:=n|(1<<(x+w+c>>1))for c in(0,1)if(m>>c)&1 for x in(0,1)if not(f and(x!=q or(x+w+c)&1!=q))];m=n
 return int(m>0)
def dI(B,X,e,Y,f):
 A=B[3::-1]+[X,e,Y,f,A4,A5,A6,A7];E=B[7:3:-1]+[0]*8+[E8,E9,_A,at]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 a=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP);return a,[(a[i]+_U[i])&M for i in R(16)]
def dR(B,g,h,m):
 if any(((h[i]-g[i])&M)!=_U[i]for i in R(16)):return 0
 a,f=a8(g,24),a8(h,24)
 if a[16]!=au or a[17]!=be or((f[16]-a[16])&M)!=Q8 or((f[17]-a[17])&M)!=Q5 or a[18:]!=f[18:]:return 0
 _,e=[*B],[*B];A=[];E=[]
 for r in R(19):
  aX(_,r,a[r]);aX(e,r,f[r]);A.append(_[0]);E.append(_[4])
  if(r==17 and e[0]!=_[0])or(r==18 and(e[4]!=_[4]or((e[0]-_[0])&M)!=Q5)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,_A,at]and bF(g[8])and dj(g[9])and ai(g[10])and _P(g[11])==m)
def __(r,s,T):
 n=[*r,*s]+[0]*442;k=29
 for g,o,m,a,b in G2:_=n[a]^T if o else n[a];e=n[b]^T if m else n[b];n[k]=(_^e)if g==0 else((_&e)if g==1 else(_|e));k+=1
 f=h=0
 for w,iv in cf:f|=(n[w]^T)if iv else n[w]
 for w,iv in cj:h|=(n[w]^T)if iv else n[w]
 q=lambda i,iv:(T if iv else 0)if i==511 else(n[i]^T if iv else n[i]);return((f^T)|(h^T)),n[317]^T,n[327]^T,tuple(q(i,iv)for i,iv in cm),tuple(q(i,iv)for i,iv in co)
def ab(o):
 q,h,f,e,g=__([sum(y<<(256*u)for u in R(16))for y in o],cL,cF);a=[(q>>(256*u))&L for u in R(16)];_=0
 for m in a:_|=m
 return a,_,h,f,e,g
def aa(w,_):x=(w>>8)&0xff if(_>>3)&1 else w&0xff;e,O,a=(_>>2)&1,(_>>1)&1,_&1;q=[((x>>(j+4))if e else(x>>j))&1 for j in R(4)];return(q[3]if a else q[2])if O else(q[1]if a else q[0])
fa=lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));I=lambda b:L if(b&1)else 0
def by(B,C,F,S):
 cV,dd,db=B[0]^B[1],B[0]&B[1],B[4]^B[5];p9=((F>>9)&(F>>10)&(F>>11))&1;p=(((F>>9)&0xf)+8)&0xf;y=int(p==15);g=p+((C>>9)&0xf);s=((F>>18)&(F>>19)&(F>>20)&(F>>21))&1;Sh=((F>>18)&0xfff)+((C>>18)&0xfff);u=Sh&0x7f;G=int(u>=126);V=(Sh>>7)&0x1f;aW=int(p9 or y or s or G);i=[]
 for k in R(8):
  E=(F&0x3f)+((~(7|(k<<3)))&0x3f)+1;d=E&0x3f;e=I(E>>6);Y=d+(C&0x3f);w=Y&0x3f;f=I(Y>>6);X=[I(d>>b)for b in R(6)]+[0]*24;c=[I(w>>b)for b in R(6)]+[0]*24
  for b in R(6,9):X[b],e=fa(NF[b-6],I(F>>b),e);c[b],f=fa(X[b],I(C>>b),f)
  m,q=e,f;cw=(I(F>>12)|m)if p9 else I(F>>12)
  if not y:Z=m^q;g9=m&q;W=I(g);c[9]=W^Z;k1=W&Z;dK=I(g>>1);c[10],x=fa(dK,g9,k1);z=I(g>>2);c[11]=z^x;l=z&x;A=I(g>>3);c[12]=A^l;H=I(g>>4)|(A&l)
  else:
   dw=m^L;t=q
   for b in R(9,13):c[b],t=fa(dw,I(C>>b),t)
   H=t
  e,f=cw,H
  for b in R(13,18):
   X[b],e=fa(NF[b-10],I(F>>b),e);sv,f=fa(X[b],I(C>>b),f)
   if b<=15:c[b]=sv
  v,n=e,f
  if not s:
   for b in R(22,27):X[b]=I(F>>b)
  else:
   Q=v
   for b in R(22,27):N=I(F>>b);X[b]=N^Q;Q&=N
  if not G:
   for j in R(5):c[25+j]=I(V>>j)
  else:
   O=(v|n)if(u&1)else(v&n)
   for j in R(5):T=I(V>>j);c[25+j]=T^O;O&=T
  h=([I(((d>>2)^(F>>22))>>b)^X[b+13]for b in R(4)]+[X[6]^X[17]^X[26]])if not s else[X[b+2]^X[b+13]^X[b+22]for b in R(5)];o=[c[b+6]^c[b+11]^c[b+25]for b in R(5)];r=(S+(dd^(d&cV))+(B[5]^(w&db))-d)&M;_=[h[0]^o[0]^I(r),0,0,0,0];a=[0,h[0]|o[0],0,0,0]
  for b in R(1,4):_[b],a[b+1]=fa(h[b],o[b],I(r>>b))
  _[4]=h[4]^o[4]^I(r>>4);x1=_[1]^a[1];x2=_[2]^a[2]^_[1];x3=_[3]^a[3]^(_[2]&a[2]);x4=_[4]^a[4]^(_[3]|a[3]);i.append((_[0]^L)&(x1^L)&x2&(x3^L)&x4)
 return i,aW
def cu(e):
 h=(e>>11)&Q4;_=(h-H0)&Q4;a=(h-H1)&Q4
 if(_&0x7f)==0 or(a&0x7f)==0:return 5
 if(_&7)==0 or(_&0x78)==0x78:return 4
 return(2 if(_&1)else 3)if(_&8)else(0 if(_&1)else 1)
def dh(_Y,Cw,c2):
 _X,Db,vm=_Y;U=[0]*11;z=[0]*11;C=f=0
 for b in R(11):U[b],C=fa(_X[b],I(Cw>>b),C)
 T=(Cw&0x7ff)+(c2&0x7ff)
 for b in R(11):z[b],f=fa(Db[b],I(T>>b),f)
 Z=Db[11];m=C^L;l=Z&f;y=Z^f;p=(Z|f|m)if(T>>11)&1 else(l|(y&m));q=(l|(y&m))if(T>>11)&1 else(l&m);_=U[3]^U[7]^z[0];e=U[4]^U[8]^z[1];h=U[5]^U[9]^z[2];a=U[10]^U[6]^z[3];bV=U[7]^z[4];bW=U[8]^z[5];bX=U[9]^z[6];s=U[10]^z[7];du=s^L;dz=bV^U[5]^z[8];aN=bW^U[6]^z[9];dA=bX^U[7]^z[10];dB=U[1]^_;dC=e^U[2];dD=h^U[3];dE=_^a^U[4]^s;dF=U[0]^a;dy=_^L;dx=U[3]^L;bQ=U[8]^s;dt=bQ^L;d_=(c2>>11)&Q4;np=p^L;_J=[]
 for hi in(0,1):
  c=(d_-(H1 if hi else H0))&Q4;dg=c^((c-1)&Q4);W=[0]*11+[(p if(c>>j)&1 else np)if(j==0 or((dg>>j)&1))else I(c>>j)for j in R(19)];r,i,N,A=W[18]^_,W[19]^e,W[20]^h,W[21]^a;H=dE^W[18];F=(W[18]&_)|(H&r);u,c0=F^i,(W[19]&e)|(F&i);Q,c1=c0^N,(W[20]&h)|(c0&N);B,bq=c1^A,(W[21]&a)|(c1&A);E=r&i;o=E&N;cG=o&A;d0=(u,u^r);dS=(Q,Q^E);dZ=(B,B^o);da=(bq,bq^cG);dc=(H,H^L);b8=dz^u;c_=aN^Q;d=dA^B;bs=W[14]^(dF^d)
  for G in(0,1):
   v=((bs^o)^L)if G else bs;cZ=(W[14]|v)if G else(W[14]&v);t=b8^r if G else b8;n=c_^E if G else c_;b4=d^o if G else d;dW,c3=fa(W[15],t,cZ);dX,c5=fa(W[16],n,c3);dY,cr=fa(W[17],b4,c5);k,X,O=dB^dW,dC^dX,dD^dY;x,w,b3=k^bV,X^bW,O^bX;dN,dO,dP=k^U[5]^d0[G],X^U[6]^dS[G],O^U[7]^dZ[G];dT,cX=fa(W[11],x,q);dU,cY=fa(W[12],w,cX);dV,cq=fa(W[13],b3,cY);V,dQ,b6=(dy if G else _)^dT,t^e^dU,n^h^dV;g=U+[x,w,b3,L if G else 0,t,n,b4,_,e,h,a,k,X,O,du if G else s,dN,dO,dP,V,dQ,b6];S=(cr^dc[G])|(cq^v);Y=da[G]
   for b in R(22,29):zb,Y=fa(W[b],g[b],Y);S|=zb^((V^(dt if G else bQ))if b==22 else(((dx if G else U[3])^b6)if b==28 else(g[(b+7)&31]^g[(b+18)&31]^g[b+3])))
   S|=(Y^W[29]^V)^U[4]^t;rh=S^L;_J.append((rh&vm,g))
 return _J
def _p():
 global H0,H1,_D;wf=[b for b in Q6 if(0xe044c2ab>>b)&1];ae=[];hc={}
 for i in R(8192):
  _O=0x16a83440|sum(1<<wf[k]for k in R(13)if(i>>k)&1);G=_P(_O)
  if not G:continue
  j=(CW-_O)&M
  if(j&cH)!=cI:continue
  p=(j-_C)&M;z=(ar-mj(A5,A4,p))&M;C=(_A-A6-z-S1(E9)-ch(E9,E8,j)-K[10])&M;A=(C>>11)&Q4;hc[A]=hc.get(A,0)+1;ae.append((A,C,G,j,p))
 H0,H1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024);ra=[[]for _ in R(256)];sk=[0]*256;st=[0]*256
 for A,C,G,j,p in ae:
  if A==H0 or A==H1:y=do(C);sk[y]=C;st[y]=G;ra[y].append((j,p))
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1)if(g>>2)&1 else(s6&1))-br
   if(d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 K6=[tuple(tuple(k6(g,s>>1,s&1))for s in R(4))for g in R(64)];BK=[[tuple((n<<1)|O for _,n,O in K6[g][s])for s in R(4)]for g in R(64)];FW=[[tuple(s for s in R(4)for _,n,O in K6[g][s]if((n<<1)|O)==t)for t in R(4)]for g in R(64)];_K=[[sum(1<<s for s in R(4)if any((nx>>((n<<1)|O))&1 for _,n,O in K6[g][s]))for nx in R(16)]for g in R(64)];am=[(sk[y]&0x7ff,2 if st[y]==1 else 1,a,(a+_C)&M,((a+_C)>>30)&1,(ar-mj(A5,A4,a))&M)for y,v in Q3(ra)if v for _,a in sorted(v)];r=lambda g,d:tuple(sum(d[x]for x in b)for b in BK[g]);fs=lambda g,f:tuple(sum(f[x]for x in b)for b in FW[g]);cx=lambda g,dp,cR:tuple(sum(dp[(n<<1)|O]for v,n,O in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==cR)for s in R(4));aI={}
 for _,B,p,j,Q,z in am:
  for t in R(64):
   Y=(t*0x9e3779b9)&M;e6=(Y+z)&M
   if((e6>>30)&1)!=Q:continue
   f0=(mj(A4,p,Y)-ch(E8,j,e6))&(M>>2)
   if(f0&0x1f)==0x14:aI[f0]=aI.get(f0,0)+B
 cS=max(aI,key=aI.get);w=[(cS+((k-67)*32))&(M>>2) for k in R(135)];W=w[0];ak=[];ap=[0]*135;bH=sorted({(f>>10)&0xf for f in w});hx={h:i for i,h in Q3(bH)};dk=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in w]
 for X,B,p,j,Q,z in am:
  m=[(((A4>>b)&1)<<5)|(((p>>b)&1)<<4)|(((z>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((j>>b)&1)<<1)for b in Q6];F=[];bU=[0,0,0,0]
  for fi in(0,1):
   dp=cx(m[30]|((W>>30)&1)|fi,r(m[31]|((W>>31)&1)|fi,(1,1,1,1)),Q)
   for b in R(29,13,-1):dp=r(m[b]|((W>>b)&1),dp)
   if any(dp):
    F.append(dp)
    for s in R(4):bU[s]+=dp[s]*B
  if not F:continue
  ak.append((X,B,m[:14],F));e=(1,0,0,0)
  for b in R(5):e=fs(m[b]|((0x14>>b)&1),e)
  lv=[e]
  for b in R(5,10):c=m[b];lv=[fs(c,v)for v in lv]+[fs(c|1,v)for v in lv]
  tt=tuple(bU);uh=[]
  for h in bH:
   d=tt
   for b in(13,12,11,10):d=r(m[b]|((h>>(b-10))&1),d)
   uh.append(d)
  for k,(cy,cA)in Q3(dk):u=uh[cy];l=lv[cA];ap[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 cD=sorted(R(135),key=lambda i:(-ap[i],w[i]));_D=(w[cD[0]],w[cD[1]],w[cD[2]]);k4=[];bB=0;vp=0
 for V in R(3):
  f0=_D[V];di=[(f0>>b)&1 for b in R(14)];wm={};ac=[]
  for X,B,cs,F in ak:
   E=[cs[b]|di[b]for b in R(14)]
   for de in F:
    bC=r(E[12],r(E[13],de));H=sum(1<<s for s in R(4)if bC[s])
    for b in R(11,-1,-1):
     H=_K[E[b]][H]
     if not H:break
    if not(H&1):continue
    Z=r(E[11],bC);e={(0,0):1}
    for b in R(11):
     kt=K6[E[b]];nf={}
     for(Y,T),aE in e.items():
      for v,n,O in kt[T]:s2=(Y|(v<<b),(n<<1)|O);nf[s2]=nf.get(s2,0)+aE
     e=nf
    for(Y,T),aE in e.items():
     bM=Z[T]
     if bM:pk=(X<<11)|Y;wm[pk]=wm.get(pk,0)+aE*bM*B
  sp=sorted(wm,key=lambda k:(-wm[k],k))
  for bi in R(4):
   q=bi*256;S=min(q+256,len(sp));_X=[0]*11;Db=[0]*12;vm=L if(V<2 or bi<3)else((1<<(S-q))-1)
   if V==2 and bi==3:vp=S-q
   for N in R(256):
    pk=sp[q+N]if q+N<S else sp[q];Y=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=Y+nk+1
    if(Dv&1)!=((Y&1)^1):bB+=1
    bp=1<<N
    for b in R(11):
     if(Y>>b)&1:_X[b]|=bp
    for b in R(12):
     if(Dv>>b)&1:Db[b]|=bp
   ac.append((_X,Db,vm))
  k4.append(ac)
 return k4,int(H0==0x2f2bf and H1==0x2f2b7 and _D==(0x8d17b4,0x8d1814,0x8d17f4)and bB==0 and vp==182)
def _c():
 p=pB(0);N=bO(p);n=[pB(1<<b)^p for b in Q6 if(0xf77be9f9>>b)&1];w=[bO(v)for v in n];dJ=(p^N)&0x1f;eq=[(n[i]^w[i])&0x1f for i in R(24)];d=[sum(1<<c for c in R(24)if(eq[c]>>r)&1)|(((dJ>>r)&1)<<24)for r in R(5)];x=[]
 for r in R(5):
  a=next(c for c in R(24)if(d[r]>>c)&1);x.append(a)
  for E in R(5):
   if E!=r and((d[E]>>a)&1):d[E]^=d[r]
 fc=[c for c in R(24)if c not in x];Y,S=p,N
 for r,a in Q3(x):
  if(d[r]>>24)&1:Y^=n[a];S^=w[a]
 A,C=[],[]
 for f in fc:
  Z,X=n[f],w[f]
  for r,a in Q3(x):
   if(d[r]>>f)&1:Z^=n[a];X^=w[a]
  A.append(Z);C.append(X)
 Q=(1<<4096)-1;V=[sum(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];z=[0]*32;Ul=[0]*32
 for k in R(12):
  for b in Q6:
   if(A[k]>>b)&1:z[b]^=V[k]
   if(C[k]>>b)&1:Ul[b]^=V[k]
 _r=H=0;cB,cU=Y,S
 for B in R(1,129):
  Bh=[z[b]^(Q if(cB>>b)&1 else 0)for b in Q6];e=[Ul[b]^(Q if(cU>>b)&1 else 0)for b in Q6];h=[0]*30;g=T=0
  for b in R(5,30):
   t=Bh[b]^e[b];h[b]=t^g;g=((Bh[b]^Q)&e[b])|((t^Q)&g)if b<29 else 0
   if b==25:T=g
  aU,o,m,q,F=__(h[5:30],(T,e[26],e[28],e[5]),Q)
  if aU!=Q:_r+=1
  G=o;W=m
  for b in Q6:G&=(q[b]^e[b])^Q;W&=(F[b]^e[b])^Q
  if(G|W)!=Q:H+=1
  if B<128:O=(B&-B).bit_length()-1;cB^=A[12+O];cU^=C[12+O]
 y=Q1(">4096I",Q2(b"r39-v51-fpchk").digest(16384));h=[sum((((y[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];Ub=[sum((((y[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)];_,o,m,q,F=__(h,Ub,Q);fp=0
 for l in R(4096):
  for ok,cb in((o,q),(m,F)):
   if(ok>>l)&1:
    u=sum(((cb[b]>>l)&1)<<b for b in Q6);s=s0(u)
    if(((s-u)&(M>>2))!=(y[l]&(M>>7))<<5)or pB(s)!=s:fp+=1
 return int(_r==0 and H==0 and fp==0)
def bz(e):B=J(IV,e);C=(B[3]-S0(B[0])-mj(B[0],B[1],B[2]))&M;a=(C-B[3]-B[7]-S1(B[4])-ch(B[4],B[5],B[6])-K[0])&M;_=(-B[6]-K[1])&M;F=(au-bg-a)&M;return B,C,_,F,(au-bg-a-CB-_)&M
def D(v,k4,cp):
 st=[0]*17;ps=[];vf=0;sl=[None]*8;_t=f=0;bx=[0]*25;ba=[0]*11;_E=[0]*3;bv=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 def s3(y,_H,_F,aH,H,a1,B,V):
  nonlocal vf;g(11);Y=(y-_H)&M;v=(_F-((s0(y)-y)&M))&M
  if not ai((v-Y)&M):return
  O,b2,E,W,b9,X=(v>>1)&1,(v>>2)&1,(v>>5)&1,(v>>7)&1,(v>>9)&1,(v>>14)&1;g(13 if O else 12);wb=0x16a83440|O|(E<<3)|(E<<5)|((E^W)<<7)|(((E|W)^b9^1)<<9)|(X<<14)|((X^1)<<15);T=(-(v&Q5))&M;t1=(T-(1<<29))&(7<<29)
  for w1 in((0,1)if O else(b2^1,)):
   for tv in(T,t1):
    for dm in(0,1):
     for dn in(0,1):
      Z=wb|(w1<<1)|tv|(dm<<18)|(dn<<22);A=(cE-Z)&M;G=(A+_C)&M;Q=(Y+ar-mj(A5,A4,A))&M
      if(((Q^G)>>30)&1)or((mj(A4,A,Y)-ch(E8,G,Q))&M)!=aH:continue
      g(14);e4=(H+A4-S0(A)-mj(A,Y,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,A,Y))&M
      if not bF((E8-A4-e4-S1(G)-ch(G,Q,e5)-K[8])&M):continue
      N=_P(Z)
      if N:
       g(15 if N==1 else 16);sl[V][5]=1;mx,my=dI(B,H,a1,Y,A)
       if not dR(B,mx,my,N):vf+=1
       else:ps.append((N,tuple(mx),sl[V][6]))
 def _l():
  nonlocal bx,ba,_E,bv;g(1);cP=_t-1
  for Z in R(3):
   N=_D[Z];Q=[0]*25;v=0
   for b in R(25):
    if(N>>(5+b))&1:Q[b]=(bx[b]^v)^L;v=(bx[b]^L)|v
    else:Q[b]=bx[b]^v;v=(bx[b]^L)&v
   ms,A,o0,o1,cW,c7=ab(Q);A&=bv
   while A:
    lb=A&-A;ln=lb.bit_length()-1;A^=lb;G=sum(((ms[j]>>ln)&1)<<j for j in R(16))
    while G:
     lu=G&-G;u4=lu.bit_length()-1;G^=lu;g(2);k=(u4<<8)|ln
     for ok,cb in((o0,cW),(o1,c7)):
      if(ok>>k)&1:
       g(3);u=sum(((cb[b]>>k)&1)<<b for b in Q6);V=cP-sum(((_E[j]>>ln)&1)<<j for j in R(3))
       if sl[V][5]:continue
       _W=sum(((ba[j]>>ln)&1)<<j for j in R(11));B,C,_u,F,S,_,_=sl[V];H=(F-aw[_W])&M;_v=(H+C)&M;T=S0(H);W=mj(H,B[0],B[1]);bP=S1(_v);bw=ch(_v,B[4],B[5]);df=(((s0(u)-u)&M)-(((S+T+W+bP+bw-H)-N)&M))&M
       if(df&(M^(1<<30)))!=0:continue
       g(4);aH=N|(Q5 if(df>>30)else 0);a1=(u-((_u-T-W-bP-bw)&M))&M;e1=(B[2]+a1-T-W)&M;_H=(-S0(a1)-mj(a1,H,B[0])-B[5]-S1(e1)-ch(e1,_v,B[4])-K[2])&M;_F=(be-cJ-u-_H)&M;X=cu(_F);g(5 if X in(0,2)else(6 if X in(1,3)else(7 if X==4 else 8)))
       for bi in R(4):
        if sl[V][5]:break
        for hm,ub in dh(k4[Z][bi],_H,_F):
         if not hm:continue
         g(9)
         for li in R(4):
          E=(hm>>(64*li))&M6
          if not E:continue
          g(10)
          while E:
           ll=E&-E;dq=64*li+ll.bit_length()-1;E^=ll;s3(sum(((ub[b]>>dq)&1)<<b for b in Q6),_H,_F,aH,H,a1,B,V)
           if sl[V][5]:break
          if sl[V][5]:break
         if sl[V][5]:break
  bx=[0]*25;ba=[0]*11;_E=[0]*3;bv=0
 try:
  for q,o in Q3(v):
   if _t==8:
    if bv&1:_l()
    _t=0
   f=_t;_t+=1;B,C,_u,F,S=bz(o);sl[1:8]=sl[:7];sl[0]=[B,C,_u,F,S,0,q];t,s=by(B,C,F,S)
   if s:g(0)
   for h in R(8):
    if sl[0][5]:break
    a=t[h];r=h<<8
    while a:
     lb=a&-a;ln=lb.bit_length()-1;a^=lb;_W=r|ln;H=(F-aw[_W])&M;_v=(H+C)&M;m=(S+S0(H)+mj(H,B[0],B[1])+S1(_v)+ch(_v,B[4],B[5])-H)&M
     for b in R(25):bx[b]=((bx[b]<<1)|((m>>(5+b))&1))&L
     for b in R(11):ba[b]=((ba[b]<<1)|((_W>>b)&1))&L
     for b in R(3):_E[b]=((_E[b]<<1)|((f>>b)&1))&L
     bv=((bv<<1)|1)&L
     if(bv>>255)&1:
      _l();f=0;_t=1
      if sl[0][5]:break
  if bv&1:_l()
 except ValueError as e:return e.args[0],st,ps,vf
 return 0,st,ps,vf
def sm(x):x=(x+Q7)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def dl(a):
 H=[]
 for _ in R(32):
  u=[]
  for _ in R(12):a,r=sm(a);u+=(r&M,r>>32)
  for k in R(8):H+=[u[16 if k>3 else 0:24 if k>3 else 8]+[0]*7+[u[8+k]]]
 return a,H
def _9(O,A):_=Q1(">16I",b"\x80"+b"\x00"*55+st.pack(">Q",1024));f=[(A[i]+_U[i])&M for i in R(16)];N=lambda s:b"".join(st.pack(">II",w&M,w>>32)for k in R(8)for w in(s[2*k]|(s[2*k+1]<<32),));g=N(O)+N(A);o=N(O)+N(f);e,a=[*Q1(">32I",g)],[*Q1(">32I",o)];r=len(g)==128 and g!=o and e==O+A and a==O+f and J(IV,e[:16])==J(IV,a[:16]);m=[(MX[i]+_U[i])&M for i in R(16)];q,h=N(MX),N(m);t=q!=h and J(J(CV,Q1(">16I",q)),_)==J(J(CV,Q1(">16I",h)),_);return int(r and t and J(J(J(IV,e[:16]),e[16:]),_)!=J(J(J(IV,a[:16]),a[16:]),_))
def cC():
 dH=json.loads(sys.stdin.read());e,T=_p();bT=_c();aN=int(all(aa(0x9e37,l)==((0x9e37>>l)&1)for l in R(16)));g,C,_,F,S=bz(B1);ax,_=by(g,C,F,S);s=1
 for k in R(8):
  for W in R(256):
   X=(F-aw[(k<<8)|W])&M;e0=(X+C)&M
   if((ax[k]>>W)&1)!=int(((S+S0(X)+mj(X,g[0],g[1])+S1(e0)+ch(e0,g[4],g[5])-X)&M)&0x1f==0x14):s=0
 r1,_,o,v1=D([B1],e,CP);r2,_,n,v2=D([B2],e,CP);bL=int(r1==0 and len(o)==1 and o[0][0]==1 and r2==0 and len(n)==2 and n[0][0]==n[1][0]==2 and not c8((a8(n[1][1],19)[18]-a8(n[0][1],19)[18])&M)and c8(0)and v1==v2==0);bJ=_9(B1,[*o[0][1]])if o else 0;rn,H=dl(0x52333956355A4D57^(10000*Q7))
 rw,dM,_,vw=D(H,e,CP);cd=int(rw==0 and tuple(dM)==cM and vw==0);t=0
 for i in R(17):
  Y=[*CP];Y[i]=0;dL=[B1]if i==15 else([B2]if i==16 else H)
  if D(dL,e,Y)[0]==-(i+1):t+=1
 ao=int(T and bT and aN and s and bL and bJ and cd and t==17);r=dH["trials"];b=len(r);h=8;O=[]
 for A in r:
  dG=Q2(bytes.fromhex(A["seed"])+b"r39-v51-drift").digest(96)
  for j in(0,48):
   for w in Q0("<4I",dG,j+32):O+=[[*Q0("<8I",dG,j)]+[0]*7+[w]]
 m=h*b;ng=2*b;n1=max(1,ng);_y=[c*max(1,b)for c in CP];dr,_,dp,dv=D(O,e,_y);B=[0]*b;v=[0]*b;E=[0]*b;f=[.0]*b;zg=[.0]*ng;V=0;sw=[[]for _ in R(ng)];lc=[-1]*ng
 for _,d,u in dp:
  gi=u//4
  if lc[gi]<0:lc[gi]=u
  elif lc[gi]!=u:continue
  w8=(s1(au)+d[11]+s0(d[3])+d[2])&M;p=sw[gi]
  if len(p)>=16 or any(c8((w8-pw)&M)for pw in p):continue
  p.append(w8);a=u//h;Z=(s0((d[11]+Q9)&M)-s0(d[11]))&M;w=2. if Z in T1 else(b_ if Z in bh else(1. if Z in bj else .0))
  if Z in T1:B[a]+=1
  elif Z in bh:v[a]+=1
  elif Z in bj:E[a]+=1
  else:V+=1
  f[a]+=w;zg[gi]+=w
 G=sum(f);y=G/n1;vc=sum((x-y)**2 for x in zg)/max(1,ng-1);L1=math.log(100);U1=12+8*b_;eu=(y+math.sqrt(2*vc*L1/n1)+7*U1*L1/(3*max(1,ng-1)))/4.;y/=4.;ec=int(max(zg or[0])<=U1 and eu>=_h);aq=(G-m*_h)/(math.sqrt(m)*a9)if m else .0;_z=int(not(dr or dv or V)and aq>=-2.326347874 and ec);_q=int(ao and _z);N=[]
 for q,A in Q3(r):
  a=A["trial"]
  if a==0:Q=dict(v51_p12_dyn_ok=T,s15_k8_ru4_exact_ok=bT,s1_bs_ok=s,plant_1cv_ok=bL,outbuf_2blk_ok=bJ,win10000_256_17exact=cd,cap_aborts_17=t,drift_cvs=m,drift_z_sum=round(G,4),drift_rate_cv=round(y,6),claim_rate_cv=round(_h,6),drift_z_1s=round(aq,4),eb_ucb_cv=round(eu,6),eb_cov_ok=ec,drift_pass=_q)
  else:Q=dict(ok=_q,cvs=h,g1=B[q],g2a=v[q],g2b=E[q],z_w=round(f[q],5))
  N.append(dict(trial=a,message_a_hex=None,message_b_hex=None,observations=Q))
 sys.stdout.write(json.dumps(dict(schema_version=1,trials=N),separators=(",",":")))
cC()
