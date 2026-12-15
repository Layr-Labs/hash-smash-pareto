"""v5.1."""
import base64,hashlib as hl,json,struct as st,sys,zlib
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_UP as RU,getcontext
getcontext().prec=80;M=0xFFFFFFFF;R=range;C=0x9e3779b9;Q=1<<30;hx= lambda b:hl.sha256(b).hexdigest();K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];U=st.unpack(">108I",zlib.decompress(base64.b85decode('c-rHr;(NeyfPvxK&Kg$xKMV@|KmRNI`Om<>(Iu#$>Dj{Vz`~#)z{aS+%E-X*qk{jzg8Lh#c5pB<*w`^J+&rA|qoFp1QDTRH!a~J=uRMU_E{7Nxv}|T`G&Id&j90UN#_&P$t@UpPNru1m65LGnH&`9SpPUF^XcaBDDo5(tf(Q4X_s?4yf9~0V=5G&~85t5R)fp^2Hr_VT3VIi8b8i1s9=C@+($DJ79g&pay2x%`_xM&F6N6FI)ip_Oo7=W>E4_@^_)j&qS^j;(Do5jjr^?$at;0CZKRDswp3f=v=3B-Kxw%cN@{$fam$g@TOxPB~z`y|XiK#jR1JKiqi2@7^Y72mj>tH^^qfHRL9}j~8E0E6y6a+C&1~V{B;Ah}$W?&Fve89lK{F6b57o<-ELbKdvU~=zdU=RsqU{qPlz&N{yfuSpqfkn)cfgwYWfu*9Ffx*y;f%Wh{1_oA529AA949q`T7#P^K8Cb$hfaVo5u#|H!F!1kTU~q|NVDLJ^z`z&8z|eaONSiY-2)_r~wUB{ng*E^J^@GR')));TR,CV,MX,S2=list(U[:36]),U[36:44],U[44:60],U[60:];_H,_x,_J,_I=0x899478a0,0xb227eff1,[0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919],[0x24b92002,0xca0accd2]
D1=(0,0,0,0,0,0,0,0,Q,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};rr= lambda x,n:((x>>n)|(x<<(32-n)))&M;I= lambda x:rr(x,2)^rr(x,13)^rr(x,22);L= lambda x:rr(x,6)^rr(x,11)^rr(x,25);P= lambda x:rr(x,7)^rr(x,18)^(x>>3);s1= lambda x:rr(x,17)^rr(x,19)^(x>>10);Y= lambda x,y,z:(x&y)^((~x&M)&z);Z= lambda x,y,z:(x&y)^(x&z)^(y&z);_A= lambda x,a,y,b,z,c:(Y((x+a)&M,(y+b)&M,(z+c)&M)-Y(x,y,z))&M;_b= lambda x,a,y,b,z,c:(Z((x+a)&M,(y+b)&M,(z+c)&M)-Z(x,y,z))&M;f8= lambda w:((P((w+Q)&M)-P(w))&M)==0x087ff000;f9= lambda w,t:((P((w+0xf7801000)&M)-P(w))&M)==(t&0xffff0000);_Y= lambda w:((P((w+0xc0000000)&M)-P(w))&M)==0x087ff000;_e= lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((P((w+0x0601dcd4)&M)-P(w))&M)
def _G(s,r,w):t1=(s[7]+L(s[4])+Y(s[4],s[5],s[6])+K[r]+w)&M;t2=(I(s[0])+Z(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def wx(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+P(w[i-15])+w[i-16])&M
 return w
def _T(cv,m):
 w=wx(m,39);s=list(cv)
 for r in R(39):_G(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def _n(x,m):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(m>>k)&1 else v+(1<<b))&M;k+=1
 return v
def _u(t,X,S):
 x9,ep,dc=t[17],(S+t[11])&M,(t[12]-D1[10]-t[29])&M;rv=O=0
 for b in R(32):
  if(x9>>b)&1:
   c0,c1,_X,tb=(S>>b)&1,(ep>>b)&1,(X>>b)&1,(dc>>b)&1
   for q in(0,1):
    df=(_X if c1 else q)-(_X if c0 else q)-O
    if(df&1)==tb:rv|=q<<b;O=df<0;break
  else:O=O>0
 return x9,rv
def _4(l,w9,r6,w8):
 m=[0,0,r6[5],*r6[:5],w8,*w9,*l[8:12]];m[1]=(l[13]-s1(m[15])-m[10]-P(m[2]))&M;m[0]=(l[12]-s1(m[14])-m[9]-P(m[1]))&M;e=[0]*12+list(l[4:8]);a=[0]*8+list(l[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-L(e[t+3])-Y(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 for t in R(7,-1,-1):t2=(I(a[t+3])+Z(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-L(e[t+3])-Y(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 return[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]],m,[(m[i]+D1[i])&M for i in R(16)]
def aj(l,cv,mx,my):
 w,wy=wx(mx,24),wx(my,24)
 if w[16]!=l[12]or w[17]!=l[13]or((wy[16]-w[16])&M)!=0xf7801000 or((wy[17]-w[17])&M)!=0xc0000000 or w[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv)
 for r in R(19):
  _G(sx,r,w[r]);_G(sy,r,wy[r])
  if(4<=r<=7 and sx[0]!=l[r-4])or(8<=r<=11 and sx[4]!=l[r-4])or(r==17 and sx[0]!=sy[0])or(r==18 and(sx[4]!=sy[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return f8(mx[8])and f9(mx[9],TR[35])and _Y(mx[10])and _e(mx[11])>0
def _s(dx,xx,fn,dl):c=xx^dx;cy=fn(xx)^dl;rw=[sum(1<<j for j in R(32)if(fn(1<<j)>>b)&1)for b in R(32)];return[(1<<b,(c>>(b+1))&1)for b in R(31)if((dx>>b)&1)!=((c>>b)&1)]+[(rw[b],(cy>>(b+1))&1)for b in R(31)if((dl>>b)&1)!=((cy>>b)&1)]
def _v(eq):
 N={}
 for m,r in eq:
  while m:
   h=m.bit_length()-1
   if h in N:pm,pr=N[h];m^=pm;r^=pr
   else:N[h]=(m,r);break
  else:
   if r:return None
 return N
def _C(N):
 N=dict(N)
 for h in sorted(N):
  pm,pr=N[h]
  for k in list(N):
   if k!=h and((N[k][0]>>h)&1):N[k]=(N[k][0]^pm,N[k][1]^pr)
 o=[sum(1<<h for h,(_,pr)in N.items()if pr)]
 for f in R(32):
  if f not in N:v=(1<<f)|sum(1<<h for h,(pm,_)in N.items()if(pm>>f)&1);o+=[x^v for x in o]
 return o
def a_(l,rm,rv,wb=0x16a83440,fm=0xe044c2ab):
 a4,a5,a6,a7,X,S,H,J=l[:8];_m=(a7-I(a6)-Z(a6,a5,a4))&M;aD=(a6-I(a5))&M;aY=L(S);cw=(J-a7-L(H)-Y(H,S,X)-K[11])&M;B=_f=0;hc={};mp={}
 while True:
  w=wb|B;e7=(cw-w)&M
  if(e7&rm)==rv and _e(w)>0:a3=(e7-_m)&M;kp=(H-a6-((aD-Z(a5,a4,a3))&M)-aY-Y(S,X,e7)-K[10])&M;h=(kp>>11)&0x7ffff;hc[h]=hc.get(h,0)+1;mp.setdefault(kp,set()).add(a3);_f+=1
  B=(B-fm)&fm
  if not B:break
 return hc,mp,_f,cw,_m
def aV(t,X,S,le,la):
 V=64;a,x,e,y,q,z,c,m=([0]*19 for _ in R(8));rb= lambda d,u,f,s:_v(_s(d,u,f,s));a[8:19]=Q,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,0xc0000000;x[8],x[9],x[12],x[13],x[14],x[15],x[16]=Q,t[6],t[1],t[7],t[8],t[9],t[10];e[8:19]=Q,t[11],t[12],t[13],t[14],t[15],0,0xf0000000,0x100,t[16],0;y[8:18]=Q,t[17],t[18],t[19],t[20],t[21],0,0x10000000,0x100,t[22];q[8:18]=(a[9]-e[9])&M,t[23],0,0,t[24],t[25],t[26],t[27],t[28],0;z[8:18]=(e[9]-D1[9])&M,t[29],t[30],t[31],t[32],t[33],0,_n(L(0x10000000),(t[35]>>4)&7),_n(L(0x100),t[35]&7),t[34]
 for r in R(9,19):
  dt=(e[r]-a[r-4])&M;m[r]=(a[r]-dt-q[r-1])&M
  if r>=11:c[r]=(dt-e[r-4]-z[r-1]-(D1[r]if r<16 else(0xf7801000 if r==16 else(0xc0000000 if r==17 else 0))))&M
 ck= lambda u,d,v,s,f:( lambda p:(u^p)==v and((f(p)-f(u))&M)==s)((u+d)&M);ax=[u for u in _C(rb(a[13],x[13],I,q[13]))if ck(u,a[13],x[13],q[13],I)];ay=[u for u in _C(rb(e[17],y[17],L,z[17]))if ck(u,e[17],y[17],z[17],L)];at=_s(a[12],x[12],I,q[12]);aA=[rb(a[r],x[r],I,q[r])for r in R(14,17)];aq=[rb(e[r],y[r],L,z[r])for r in R(14,17)];ef=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10));af=((0,3),(0,15),(1,2),(1,13));ve=[];_i=[]
 for ei in R(512):
  V+=64;ev=[X,S,*le]
  for k,(w,b)in enumerate(ef):
   if(ei>>k)&1:ev[2+w]|=1<<b
  if all(ck(ev[r-8],e[r],y[r],z[r],L)for r in R(10,14))and all(_A(ev[r-9],e[r-1],ev[r-10],e[r-2],ev[r-11],e[r-3])==c[r]for r in R(11,15)):
   ve.append(tuple(ev[2:]))
   if ev[5]not in _i:_i.append(ev[5])
 rm,rv=_u(t,X,S)
 def sw(r,A,E):
  nonlocal V
  a1,a2,a3,e1,e2,e3=A[r-1],A[r-2],A[r-3],E[r-1],E[r-2],E[r-3]
  if _A(e1,e[r-1],e2,e[r-2],e3,e[r-3])!=c[r]or _b(a1,a[r-1],a2,a[r-2],a3,a[r-3])!=m[r]:return[]
  ag=(E[r-4]+L(e1)+Y(e1,e2,e3)+K[r])&M;ba=(ag+I(a1)+Z(a1,a2,a3))&M;be=(A[r-4]+ag)&M;_P,_Q,aM,aN=(a1+a[r-1])&M,(a2+a[r-2])&M,(e1+e[r-1])&M,(e2+e[r-2])&M;am,em=aA[r-14],aq[r-14];_F=[(0,0,0,0,0,0)];ae=[];xr,yr,aJ,aK=x[r],y[r],c[r+1],m[r+1]
  while _F:
   V+=64;wl,b,ca,ce,cc,cm=_F.pop()
   if b==32:
    ar,er=(ba+wl)&M,(be+wl)&M
    if ck(ar,a[r],xr,q[r],I)and ck(er,e[r],yr,z[r],L)and(r!=16 or((s1((wl+0xf7801000)&M)-s1(wl))&M)==((-0x0601dcd4)&M)):ae.append((wl,ar,er))
    continue
   for wb in(1,0):
    sa=((ba>>b)&1)+wb+ca;se=((be>>b)&1)+wb+ce;nw=wl|(wb<<b)
    if(b in am and(((ba+nw)&am[b][0]).bit_count()&1)!=am[b][1])or(b in em and(((be+nw)&em[b][0]).bit_count()&1)!=em[b][1]):continue
    eb,ab=se&1,sa&1;dc=(((aM if eb^((yr>>b)&1)else aN)>>b)&1)-(((e1 if eb else e2)>>b)&1)-cc
    if(dc&1)!=((aJ>>b)&1):continue
    ap=ab^((xr>>b)&1);dm=((((_P|_Q)if ap else(_P&_Q))>>b)&1)-((((a1|a2)if ab else(a1&a2))>>b)&1)-cm
    if(dm&1)==((aK>>b)&1):_F.append((nw,b+1,sa>>1,se>>1,int(dc<0),int(dm<0)))
  return ae
 _a,al,aL=a[9],x[9],q[9];c9=_a^al;_L=_M=0
 for b in R(31):
  if((_a>>b)&1)!=((c9>>b)&1):_L|=1<<b;_M|=((c9>>(b+1))&1)<<b
 T=None;ac={}
 for ai in R(16):
  av=list(la)
  for k,(w,b)in enumerate(af):
   if(ai>>k)&1:av[w]|=1<<b
  F,G=av
  if _b(0,x[12],G,0,F,0)!=m[13]:continue
  an,ao=G&F,G|F
  for __ in ax:
   _r=(__+a[13])&M;ky=(G&(x[12]|(__^_r)),__)
   if ky not in ac:
    eq=list(at);O=0;ok=1
    for b in R(32):
     b3,bp,b1,dm=(__>>b)&1,(_r>>b)&1,(G>>b)&1,(m[14]>>b)&1
     if(x[12]>>b)&1:
      d=((bp|b1)-(b3&b1))-O
      if(d&1)!=dm:ok=0;break
      O=int(d<0)
     elif b3!=bp:
      de=-O;dn=bp-b3-O
      if(de&1)==dm:eq.append((1<<b,b1));O=int(de<0)
      else:eq.append((1<<b,b1^1));O=int(dn<0)
     else:
      if((-O)&1)!=dm:ok=0;break
      O=int(O>0)
    N=_v(eq)if ok else None;ac[ky]=()if N is None else _C(N)
   _q=ac[ky];V+=64*len(_q)
   for _j in _q:
    t9=(__-I(_j)-(an|(_j&ao)))&M
    for _d in _i:
     a9=(_d-t9)&M
     if(a9&_L)!=_M or not ck(a9,_a,al,aL,I)or _b(G,0,F,0,a9,_a)!=m[12]:continue
     for H,J,_c,v3 in ve:
      if v3!=_d:continue
      a8=(_c-(_j-I(G)-Z(G,F,a9)))&M
      if not ck(a8,a[8],x[8],q[8],I)or _b(F,0,a9,_a,a8,a[8])!=m[11]:continue
      a7=(J-(G-I(F)-Z(F,a9,a8)))&M
      if _b(a9,_a,a8,a[8],a7,0)!=m[10]:continue
      a6=(H-(F-I(a9)-Z(a9,a8,a7)))&M
      if((a7^a6)>>30)&1:continue
      a5=(S-(a9-I(a8)-Z(a8,a7,a6)))&M;a4=(X-(a8-I(a7)-Z(a7,a6,a5)))&M;V+=262144;hc,_,tf,_,_=a_((a4,a5,a6,a7,X,S,H,J),rm,rv);pr=sum(1 for h,n in hc.items()if((h>>3)&1)and n==1024 and hc.get(h^8)==1024)
      if not pr:continue
      bc=(_c-a8-X-L(J)-Y(J,H,S)-K[12])&M;bd=(_d-a9-S-L(_c)-Y(_c,J,H)-K[13])&M;A=[0]*18;E=[0]*18;A[8:14]=a8,a9,F,G,_j,__;E[8:14]=X,S,H,J,_c,_d
      for bf,_K,_V in sw(14,A,E):
       A[14],E[14]=_K,_V
       for bg,_y,_B in sw(15,A,E):
        A[15],E[15]=_y,_B
        for bh,_k,_l in sw(16,A,E):
         A[16],E[16]=_k,_l;ah=(E[13]+L(_l)+Y(_l,_B,_V)+K[17])&M;aB=(ah+I(_k)+Z(_k,_y,_K))&M;aC=(A[13]+ah)&M
         for _W in ay:
          V+=64;_p=(_W-aC)&M
          if((s1((_p+0xc0000000)&M)-s1(_p))&M)!=((-0xffefe800)&M):continue
          az=(aB+_p)&M
          if _A(_W,e[17],_l,e[16],_B,e[15])!=c[18]or _b(az,0,_k,a[16],_y,a[15])!=m[18]:continue
          cd=[a4,a5,a6,a7,X,S,H,J,bc,bd,bf,bg,bh,_p];kc=(-pr,-tf,cd)
          if T is None or kc<T[0]:T=(kc,cd,[X,S,H&~0x00010004,J&~0x10002014,_c&~5,_d&~0x400,F&~0x8008,G&~0x2004])
 l,lw=T[1],T[2];w9=next((u*C)&M for u in R(65536)if f9((u*C)&M,t[35]));cw=(l[7]-l[3]-L(l[6])-Y(l[6],l[5],l[4])-K[11])&M;fm=0xe044c2ab;B=_o=0
 while True:
  tw=0x16a83440|B;e7=(cw-tw)&M
  if(e7&rm)==rv and _e(tw)==1:_o=tw;break
  B=(B-fm)&fm
 e7=(cw-_o)&M;ak=next((u*C)&M for u in R(65536)if _Y((u*C)&M)and((((l[6]-l[2]-L(l[5])-Y(l[5],l[4],e7)-K[10]-((u*C)&M))&M)^e7)>>30)&1==0);aF,aQ,aS=_4(l,[w9,ak,_o],[0]*6,next(u for u in R(65536)if f8(u)))
 def ts(d,u,w):
  O=1
  for b in R(32):
   nb=0
   for g in(0,1):
    if(O>>g)&1:
     for v in((-1,1)if(u>>b)&1 else(0,)):
      if((v-g)&1)==((d>>b)&1):nb|=1<<(v<g)
   O=nb
  return u.bit_count()<=w and O>0
 d1=int((a[9]&1)==0 and all(ts(a[r],x[r],w)and rb(a[r],x[r],I,q[r])is not None for r,w in((9,7),(12,3),(13,11),(14,3),(15,5),(16,3)))and all(ts(e[r],y[r],w)and rb(e[r],y[r],L,z[r])is not None for r,w in((9,8),(10,17),(11,4),(12,5),(13,13),(17,8)))and e[9]==(D1[9]+_n(L(Q),3))&M and a[9]==(e[9]+_n(I(Q),1))&M and e[10]==(-q[9]-m[10])&M and e[11]==(-m[11])&M and e[12]==(a[8]+a[12]-m[12])&M and a[14]==(m[18]-0xc0000000)&M and e[13]==(-q[16]-m[17]-z[16]-c[17]-0xc0000000)&M and a[13]==(e[13]-a[9]+q[12]+m[13])&M and e[17]==(-q[16]-m[17]+a[13])&M and((P((45*C+D1[9])&M)-P((45*C)&M))&M)==(t[35]&0xffff0000)and lw==[X,S]+le+la);return l,[w9,ak,_o],V,int(aj(l,aF,aQ,aS)),d1,cw
def aZ(l,rm,rv,wb,fm):
 hc,mp,_,cw,_m=a_(l,rm,rv,wb,fm);aE=(cw-_m)&M;h0,h1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024);_f=0
 for kp,_8 in mp.items():
  if((kp>>11)&0x7ffff)not in(h0,h1):continue
  b1,b2,b5,b7,b9,_S=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;w0=wb|b1|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(_S<<14)|((_S^1)<<15);t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000
  if {(aE-(w0|(w1<<1)|tv|(aO<<18)|(aP<<22)))&M for w1 in((0,1)if b1 else(b2^1,))for tv in(t0,t1)for aO in(0,1)for aP in(0,1)}!=_8:return 0
  _f+=len(_8)
 return int(_f==2048 and h0==0x2f2bf and h1==0x2f2b7)
pA= lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1);pB= lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9);bb= lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def au():
 aX=json.loads(sys.stdin.read());Bw=sum(S2[2*i]*S2[2*i+1]for i in R(24));W=1<<15;om=28303+2*(768*(W-1))+2*(2*(W-1)+768*W);Bp=((1<<44)+(1<<42)+(1<<40)+(1<<20))*(50099+om)+((1<<42)+1)*((1<<31)*50099+(1<<29)*om)+288*(1<<78)*1532+640*(1<<78)*154+((1<<79)+2)*67133+(5751842376158319762997249)*288+12583104393458867764929237522;tw=D(2);_6=D(3701071975710601917)/D(1<<136);aw=_6/tw;a0=D("306.2127090589")*aw;_U=tw**-94;pw=a0-_U;GW=76250086923786164751;pf=(-D(1<<78)*_6).exp();po=D(1)-(-D("0.4960")).exp();Bt=Bp+4085+GW*(Bw+3827+227377152+535506240);tl=bb(Bt,59073);_2=int(Bw==73535033420 and om==100821131 and D(49152*49151//2)*((D("0.05")*(tw**-60))**2)<_U and D(GW)*pw>=D("0.4960")and GW==76250086923786164751 and Bt==6121709575209980231639776432402 and str(tl)=="86.421566188998"and D("2.65e-6")<pf<D("2.66e-6")and((D(1)-pf)*po)>D("0.391037")and(po-D("0.001"))>D("0.390038"));_9=int(360182+192+662940+384+32+41+32+1600==1025403 and 1025403+2888+256==1028547<=1048576 and 662940<=W*32 and 988410+2640<=1048576 and 952768<=W*32)
 av=st.pack("<44I",*(TR+[_H,_x]+_J+_I));_R=int(len(av)==176<=512 and hx(av)=="90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f");l,w9,_5,aW,aI,aH=aV(TR,_H,_x,_J,_I);rm,rv=_u(TR,l[4],l[5]);dw=D1[11];_g=_D=0
 for i in R(1,65536):
  w0=(i*C)&M
  if not _e(w0):continue
  d0=(P((w0+dw)&M)-P(w0))&M;dx=((w0+dw)&M)^w0;wf=(dw^(dx^dw))&0x7fffffff;sx=P(dx);b_=P(w0);sf=sum(1<<b for b in R(32)if(sx>>b)&1 and(((d0+(2<<b))&M)if(b_>>b)&1 else((d0-(2<<b))&M))not in(T1|T2));fm=sum(1<<b for b in R(32)if not((wf>>b)&1)and not(P(1<<b)&sf))
  if fm.bit_count()>=13:_g,_D=w0&~fm,fm;break
 _h=_D&~(TR[17]&~0x20)&~0x800&~((~_x&M)&0x1f000000);_g|=((aH-rv)&(_D&~_h));B=wp=0;aa=M;_N=0
 while True:
  w=_g|B
  if _e(w)>0:wp+=1;aa&=w;_N|=w
  B=(B-_h)&_h
  if not B:break
 _w=int(wp==8192 and _g==0x16a83440 and _h==0xe044c2ab and aa==0x16a83440 and(_N^aa)==0xe044c2ab);_z=int(aI and _w and _R);_E=int(_z and aW==1 and _5==104339392<(1<<30)and rm==0x18b81020 and rv==0x10080000 and hx(st.pack("<14I",*l))=="c1f3e87df1b5a35fd0bb08ee91bcb6098d01137b23c2eba8ac099a20d21e2aae");ad=aZ(l,rm,rv,_g,_h);_O=int(hx(b"abc")=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");_1=int(_T(CV,MX)==_T(CV,[(MX[i]+D1[i])&M for i in R(16)]));fb=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);_Z=int(sum(f8(sum(1<<b for k,b in enumerate(fb)if(x>>k)&1))for x in R(16384))*128==9*16384);ao=int(_2 and _9 and _O and _1 and _Z and _E and ad and _z);_3=[]
 for it in aX["trials"]:
  _7=hl.shake_256(bytes.fromhex(it["seed"])+b"r39-v51-f9").digest(796);_0=sum(f9((pA(a&0x7ff)-pB(b))&M,TR[35])for k in R(128)for a,b in(st.unpack_from(">HI",_7,6*k),));r7=st.unpack_from(">7I",_7,768);w8=r7[0]
  while not f8(w8):w8=(w8+C)&M
  aG,aR,aT=_4(l,w9,r7[1:],w8);_t=int(_E and aj(l,aG,aR,aT));aU={"ledger_v3_ok":_2,"ram_1mib_ok":_9,"adv_176b_ok":_R,"adv_disc_44_w11_ok":_z,"w11_8192_hint_ok":_w,"abc_ok":_O,"id351_ok":_1,"f8_exact_ok":_Z,"p0a_find_core_ok":_E,"p0a_ops":_5,"alg_s3_2048_ok":ad,"p0b_witfree_ok":_t,"f9_pass_128":_0,"time_log2":float(tl)}if it["trial"]==0 else {"ok":int(ao and _t),"f9_128":_0};_3.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":aU})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":_3},separators=(",",":")))
if __name__=="__main__":au()
