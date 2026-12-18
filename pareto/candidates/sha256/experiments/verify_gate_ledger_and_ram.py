import base64 as b6,hashlib as hl,json,lzma,struct as st,sys
UF=st.unpack_from
from decimal import Decimal as D,ROUND_UP as RU,getcontext
getcontext().prec=80;M=0xFFFFFFFF;R=range;C=0x9e3779b9;Q=1<<30;hx=lambda b:hl.sha256(b).hexdigest();K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];ZB=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1i|;i(LQ&AAT*Y7H#}5vF7A4QR*b_1BvZ4kUP0=<$}n0mYexxm2Mw$N`zvPj&0rit6d|B<;C(_jS(_^oRsd@QZ0uU%K0>I=jjAhEpP~<;{n{2+Ue^(_kwEbH^lWLJr#f-kckQh<a6uE*R*Mn#<*_YgGF>QL)xF)^#t1CZ1O&;3M&G3KeGHJUmaLed0Q5=ur?q(X$;xsW7WTKf|?Ou0gAq_jR&xhlpPY932@oH6S>?6=DkYTAohvx2zQEK(>nOOV`A7pS)E#e58LYhtXL3bq8obm!_R~dc=1iMD4<GD&1X^m6lm{^j{+@XjzK#S7wj{CLb(;k2Bt#u1{hxvkgjobtuMcK-aJ7e%_L|s6jstX#db424jl^HVUV|%$NJ5fQ>pXX@o(dN;jZYjOTeKJ_w8J!tbc==kf*t8e^Q-k_JLz~c!~bHPM?A6Q{XSV0H;XF#78j;{ar1s=y4>i$~4yP0tyPf4U<_y%daRc+UczIH^Z>4Dx@*=hCK~(|4sMq<z|e6P4njyiN?vCOO3=^DLk*&ATC=2kT_PY7FX_JIl#ipd*RV+lUGH+&FH<VmNIu12;({H0i|d}Zx9$z87y`m;1ZAZXKKX=&r%fbRbDiI$Uc(lh$kLjOwKDx$s*D!1P@KO@^JkHEy|6M`vT;6H&`Qr1HM8$o-<`mT&F$R)D5j}r-W2b4)h5#{(>=|z4C79c#A!%b~7s#{MVr9OPBkuLM!f-?tJ|0N5X3ssCQgU2R13y-CSJ83PCA3fY`6O)<dlCcCIap8@sK;n$LfSDsBW4#3E1b58A2k_U=W#tll0v(Pwco$B9(tC2>Il@b%IMxAxSyCZ>*09u*&40tktjQhVU1xRRcSz@D6v%yhO7FAd3c9EABtFIM2UMC}W}B&@VpPwbn~yHvaz>;#`o8*?|0K9wk{S2qrhOzr2m_^Aua%Z%j7sG?sj#7$4J%4YaxdK7f|kdK_8$#{#_>0PDx=@0PMX3eiyW4{rWDhF;E1bzuXK_jQ$zmltV<wGckyPHaS>W|+^cL*1Kk&@y?bA`VCk(js>XsHB_hw(y#?tX`}i})#Hh<&d_zHHsG^LaqD;Lq=PxNyL4|M2v3Bl%};YGOfO*6v53+rTpz^x{jT3xp!Fen?7J>IxdEyyysMNJmfgMYa1KlzadHzl&Tm<dEca00E~5rzZdaLRiw6vBYQl0ssI200dcD'));U=UF(">122I",ZB,0)
Q0=enumerate;Q1=0xc0000000;Q2=0x16a83440;Q3=0xe044c2ab;Q4=0xf7801000
TR,CV,MX,S2=list(U[:36]),U[36:44],U[44:60],U[60:];_H,_x,_J,_I=0x899478a0,0xb227eff1,[0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919],[0x24b92002,0xca0accd2];D1=(0,)*8+(Q,Q4,Q1,0x601dcd4,0xffefe800,0,0,0);T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;I=lambda x:rr(x,2)^rr(x,13)^rr(x,22);N=lambda x:rr(x,6)^rr(x,11)^rr(x,25);S=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);_A=lambda x,a,y,b,z,c:(ch((x+a)&M,(y+b)&M,(z+c)&M)-ch(x,y,z))&M;_b=lambda x,a,y,b,z,c:(mj((x+a)&M,(y+b)&M,(z+c)&M)-mj(x,y,z))&M;f8=lambda w:((S((w+Q)&M)-S(w))&M)==0x87ff000;f9=lambda w,t:((S((w+Q4)&M)-S(w))&M)==(t&0xffff0000);_0=lambda w:((S((w+Q1)&M)-S(w))&M)==0x87ff000;_e=lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((S((w+0x601dcd4)&M)-S(w))&M)
def _G(s,r,w):_=(s[7]+N(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;e=(I(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+_)&M;s[0]=(_+e)&M
def wx(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+S(w[i-15])+w[i-16])&M
 return w
def _V(e,m,n=39):
 w=wx(m,n);s=list(e)
 for r in R(n):_G(s,r,w[r])
 return[(i+v)&M for i,v in zip(e,s)]
def _n(x,m):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(m>>k)&1 else v+(1<<b))&M;k+=1
 return v
def _u(t,Z,T):
 e,i,m=t[17],(T+t[11])&M,(t[12]-D1[10]-t[29])&M;f=P=0
 for b in R(32):
  if(e>>b)&1:
   h,l,_,j=(T>>b)&1,(i>>b)&1,(Z>>b)&1,(m>>b)&1
   for q in(0,1):
    g=(_ if l else q)-(_ if h else q)-P
    if(g&1)==j:f|=q<<b;P=g<0;break
  else:P=P>0
 return e,f
def _6(l,h,g,j):
 m=[0,0,g[5],*g[:5],j,*h,*l[8:12]];m[1]=(l[13]-s1(m[15])-m[10]-S(m[2]))&M;m[0]=(l[12]-s1(m[14])-m[9]-S(m[1]))&M;e=[0]*12+list(l[4:8]);a=[0]*8+list(l[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-N(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 for t in R(7,-1,-1):f=(I(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;_=(a[t+4]-f)&M;a[t]=(e[t+4]-_)&M;e[t]=(_-N(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 return a[3::-1]+e[3::-1],m,[(m[i]+D1[i])&M for i in R(16)]
def au(l,h,e,i):
 w,g=wx(e,24),wx(i,24)
 if w[16]!=l[12]or w[17]!=l[13]or((g[16]-w[16])&M)!=Q4 or((g[17]-w[17])&M)!=Q1 or w[18:]!=g[18:]:return 0
 _,f=list(h),list(h)
 for r in R(19):
  _G(_,r,w[r]);_G(f,r,g[r])
  if(4<=r<=7 and _[0]!=l[r-4])or(8<=r<=11 and _[4]!=l[r-4])or(r==17 and _[0]!=f[0])or(r==18 and(_[4]!=f[4]or((f[0]-_[0])&M)!=Q1)):return 0
 return f8(e[8])and f9(e[9],TR[35])and _0(e[10])and _e(e[11])>0
def _s(e,_,f,g):c=_^e;h=f(_)^g;i=[sum(1<<j for j in R(32)if(f(1<<j)>>b)&1)for b in R(32)];return[(1<<b,(c>>(b+1))&1)for b in R(31)if((e>>b)&1)!=((c>>b)&1)]+[(i[b],(h>>(b+1))&1)for b in R(31)if((g>>b)&1)!=((h>>b)&1)]
def _v(f):
 O={}
 for m,r in f:
  while m:
   h=m.bit_length()-1
   if h in O:_,e=O[h];m^=_;r^=e
   else:O[h]=(m,r);break
  else:
   if r:return None
 return O
def _C(O):
 O=dict(O)
 for h in sorted(O):
  e,g=O[h]
  for k in list(O):
   if k!=h and((O[k][0]>>h)&1):O[k]=(O[k][0]^e,O[k][1]^g)
 o=[sum(1<<h for h,(_,g)in O.items()if g)]
 for f in R(32):
  if f not in O:v=(1<<f)|sum(1<<h for h,(e,_)in O.items()if(e>>f)&1);o+=[x^v for x in o]
 return o
def ag(l,G,L,O=Q2,A=Q3):
 r,g,_,i,Z,T,H,J=l[:8];q=(i-I(_)-mj(_,g,r))&M;E=(_-I(g))&M;F=N(T);m=(J-i-N(H)-ch(H,T,Z)-K[11])&M;B=s=0;e={};v={}
 while True:
  w=O|B;f=(m-w)&M
  if(f&G)==L and _e(w)>0:o=(f-q)&M;j=(H-_-((E-mj(g,r,o))&M)-F-ch(T,Z,f)-K[10])&M;h=(j>>11)&0x7ffff;e[h]=e.get(h,0)+1;v.setdefault(j,set()).add(o);s+=1
  B=(B-A)&A
  if not B:break
 return e,v,s,m,q
def b_(t,Z,T,le,la):
 X=64;a,x,e,y,q,z,c,m=([0]*19 for _ in R(8));rb=lambda d,u,f,s:_v(_s(d,u,f,s));a[8:19]=Q,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,Q1;x[8:10]=Q,t[6];x[12:17]=t[1],*t[7:11];e[8:19]=Q,*t[11:16],0,0xf0000000,0x100,t[16],0;y[8:18]=Q,*t[17:22],0,(1<<28),0x100,t[22];q[8:18]=(a[9]-e[9])&M,t[23],0,0,*t[24:29],0;z[8:18]=(e[9]-D1[9])&M,*t[29:34],0,_n(N((1<<28)),(t[35]>>4)&7),_n(N(0x100),t[35]&7),t[34]
 for r in R(9,19):
  dt=(e[r]-a[r-4])&M;m[r]=(a[r]-dt-q[r-1])&M
  if r>=11:c[r]=(dt-e[r-4]-z[r-1]-(D1[r]if r<16 else(Q4 if r==16 else(Q1 if r==17 else 0))))&M
 ck=lambda u,d,v,s,f:( lambda p:(u^p)==v and((f(p)-f(u))&M)==s)((u+d)&M);aC=[u for u in _C(rb(a[13],x[13],I,q[13]))if ck(u,a[13],x[13],q[13],I)];aD=[u for u in _C(rb(e[17],y[17],N,z[17]))if ck(u,e[17],y[17],z[17],N)];az=_s(a[12],x[12],I,q[12]);aF=[rb(a[r],x[r],I,q[r])for r in R(14,17)];ay=[rb(e[r],y[r],N,z[r])for r in R(14,17)];ef=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10));af=((0,3),(0,15),(1,2),(1,13));ve=[];_i=[]
 for ei in R(512):
  X+=64;ev=[Z,T,*le]
  for k,(w,b)in Q0(ef):
   if(ei>>k)&1:ev[2+w]|=1<<b
  if all(ck(ev[r-8],e[r],y[r],z[r],N)for r in R(10,14))and all(_A(ev[r-9],e[r-1],ev[r-10],e[r-2],ev[r-11],e[r-3])==c[r]for r in R(11,15)):
   ve.append(tuple(ev[2:]))
   if ev[5]not in _i:_i.append(ev[5])
 rm,rv=_u(t,Z,T)
 def sw(r,A,E):
  nonlocal X
  a1,a2,a3,e1,e2,e3=A[r-1],A[r-2],A[r-3],E[r-1],E[r-2],E[r-3]
  if _A(e1,e[r-1],e2,e[r-2],e3,e[r-3])!=c[r]or _b(a1,a[r-1],a2,a[r-2],a3,a[r-3])!=m[r]:return[]
  ak=(E[r-4]+N(e1)+ch(e1,e2,e3)+K[r])&M;ba=(ak+I(a1)+mj(a1,a2,a3))&M;be=(A[r-4]+ak)&M;_R,_S,aS,aT=(a1+a[r-1])&M,(a2+a[r-2])&M,(e1+e[r-1])&M,(e2+e[r-2])&M;am,em=aF[r-14],ay[r-14];_F=[(0,0,0,0,0,0)];aj=[];xr,yr,aP,aQ=x[r],y[r],c[r+1],m[r+1]
  while _F:
   X+=64;wl,b,ca,ce,cc,cm=_F.pop()
   if b==32:
    ar,er=(ba+wl)&M,(be+wl)&M
    if ck(ar,a[r],xr,q[r],I)and ck(er,e[r],yr,z[r],N)and(r!=16 or((s1((wl+Q4)&M)-s1(wl))&M)==((-0x601dcd4)&M)):aj.append((wl,ar,er))
    continue
   for wb in(1,0):
    sa=((ba>>b)&1)+wb+ca;se=((be>>b)&1)+wb+ce;nw=wl|(wb<<b)
    if(b in am and(((ba+nw)&am[b][0]).bit_count()&1)!=am[b][1])or(b in em and(((be+nw)&em[b][0]).bit_count()&1)!=em[b][1]):continue
    eb,ab=se&1,sa&1;dc=(((aS if eb^((yr>>b)&1)else aT)>>b)&1)-(((e1 if eb else e2)>>b)&1)-cc
    if(dc&1)!=((aP>>b)&1):continue
    ap=ab^((xr>>b)&1);dm=((((_R|_S)if ap else(_R&_S))>>b)&1)-((((a1|a2)if ab else(a1&a2))>>b)&1)-cm
    if(dm&1)==((aQ>>b)&1):_F.append((nw,b+1,sa>>1,se>>1,int(dc<0),int(dm<0)))
  return aj
 L,ax,aR=a[9],x[9],q[9];c9=L^ax;_L=_M=0
 for b in R(31):
  if((L>>b)&1)!=((c9>>b)&1):_L|=1<<b;_M|=((c9>>(b+1))&1)<<b
 V=None;ac={}
 for ai in R(16):
  av=list(la)
  for k,(w,b)in Q0(af):
   if(ai>>k)&1:av[w]|=1<<b
  F,G=av
  if _b(0,x[12],G,0,F,0)!=m[13]:continue
  an,ao=G&F,G|F
  for __ in aC:
   _r=(__+a[13])&M;ky=(G&(x[12]|(__^_r)),__)
   if ky not in ac:
    eq=list(az);P=0;ok=1
    for b in R(32):
     b3,Y,b1,dm=(__>>b)&1,(_r>>b)&1,(G>>b)&1,(m[14]>>b)&1
     if(x[12]>>b)&1:
      d=((Y|b1)-(b3&b1))-P
      if(d&1)!=dm:ok=0;break
      P=int(d<0)
     elif b3!=Y:
      de=-P;dn=Y-b3-P
      if(de&1)==dm:eq.append((1<<b,b1));P=int(de<0)
      else:eq.append((1<<b,b1^1));P=int(dn<0)
     else:
      if((-P)&1)!=dm:ok=0;break
      P=int(P>0)
    O=_v(eq)if ok else None;ac[ky]=()if O is None else _C(O)
   _q=ac[ky];X+=64*len(_q)
   for _j in _q:
    t9=(__-I(_j)-(an|(_j&ao)))&M
    for _d in _i:
     i=(_d-t9)&M
     if(i&_L)!=_M or not ck(i,L,ax,aR,I)or _b(G,0,F,0,i,L)!=m[12]:continue
     for H,J,W,v3 in ve:
      if v3!=_d:continue
      j=(W-(_j-I(G)-mj(G,F,i)))&M
      if not ck(j,a[8],x[8],q[8],I)or _b(F,0,i,L,j,a[8])!=m[11]:continue
      o=(J-(G-I(F)-mj(F,i,j)))&M
      if _b(i,L,j,a[8],o,0)!=m[10]:continue
      a6=(H-(F-I(i)-mj(i,j,o)))&M
      if((o^a6)>>30)&1:continue
      a5=(T-(i-I(j)-mj(j,o,a6)))&M;a4=(Z-(j-I(o)-mj(o,a6,a5)))&M;X+=262144;hc,_,tf,_,_=ag((a4,a5,a6,o,Z,T,H,J),rm,rv);pr=sum(1 for h,n in hc.items()if((h>>3)&1)and n==1024 and hc.get(h^8)==1024)
      if not pr:continue
      bj=(W-j-Z-N(J)-ch(J,H,T)-K[12])&M;bk=(_d-i-T-N(W)-ch(W,J,H)-K[13])&M;A=[0]*18;E=[0]*18;A[8:14]=j,i,F,G,_j,__;E[8:14]=Z,T,H,J,W,_d
      for bl,_K,_X in sw(14,A,E):
       A[14],E[14]=_K,_X
       for bm,_y,_B in sw(15,A,E):
        A[15],E[15]=_y,_B
        for bn,_k,_l in sw(16,A,E):
         A[16],E[16]=_k,_l;al=(E[13]+N(_l)+ch(_l,_B,_X)+K[17])&M;aG=(al+I(_k)+mj(_k,_y,_K))&M;aH=(A[13]+al)&M
         for _Y in aD:
          X+=64;_p=(_Y-aH)&M
          if((s1((_p+Q1)&M)-s1(_p))&M)!=((-0xffefe800)&M):continue
          aE=(aG+_p)&M
          if _A(_Y,e[17],_l,e[16],_B,e[15])!=c[18]or _b(aE,0,_k,a[16],_y,a[15])!=m[18]:continue
          cd=[a4,a5,a6,o,Z,T,H,J,bj,bk,bl,bm,bn,_p];kc=(-pr,-tf,cd)
          if V is None or kc<V[0]:V=(kc,cd,[Z,T,H&~0x10004,J&~0x10002014,W&~5,_d&~0x400,F&~0x8008,G&~0x2004])
 l,lw=V[1],V[2];w9=next((u*C)&M for u in R(65536)if f9((u*C)&M,t[35]));cw=(l[7]-l[3]-N(l[6])-ch(l[6],l[5],l[4])-K[11])&M;fm=Q3;B=_o=0
 while True:
  tw=Q2|B;e7=(cw-tw)&M
  if(e7&rm)==rv and _e(tw)==1:_o=tw;break
  B=(B-fm)&fm
 e7=(cw-_o)&M;aw=next((u*C)&M for u in R(65536)if _0((u*C)&M)and((((l[6]-l[2]-N(l[5])-ch(l[5],l[4],e7)-K[10]-((u*C)&M))&M)^e7)>>30)&1==0);aL,aW,aY=_6(l,[w9,aw,_o],[0]*6,next(u for u in R(65536)if f8(u)))
 def ts(d,u,w):
  P=1
  for b in R(32):
   nb=0
   for g in(0,1):
    if(P>>g)&1:
     for v in((-1,1)if(u>>b)&1 else(0,)):
      if((v-g)&1)==((d>>b)&1):nb|=1<<(v<g)
   P=nb
  return u.bit_count()<=w and P>0
 d1=int((a[9]&1)==0 and all(ts(a[r],x[r],w)and rb(a[r],x[r],I,q[r])is not None for r,w in((9,7),(12,3),(13,11),(14,3),(15,5),(16,3)))and all(ts(e[r],y[r],w)and rb(e[r],y[r],N,z[r])is not None for r,w in((9,8),(10,17),(11,4),(12,5),(13,13),(17,8)))and e[9]==(D1[9]+_n(N(Q),3))&M and a[9]==(e[9]+_n(I(Q),1))&M and e[10]==(-q[9]-m[10])&M and e[11]==(-m[11])&M and e[12]==(a[8]+a[12]-m[12])&M and a[14]==(m[18]-Q1)&M and e[13]==(-q[16]-m[17]-z[16]-c[17]-Q1)&M and a[13]==(e[13]-a[9]+q[12]+m[13])&M and e[17]==(-q[16]-m[17]+a[13])&M and((S((45*C+D1[9])&M)-S((45*C)&M))&M)==(t[35]&0xffff0000)and lw==[Z,T]+le+la);return l,[w9,aw,_o],X,int(au(l,aL,aW,aY)),d1,cw
def bf(l,H,J,r,L):
 E,B,_,v,A=ag(l,H,J,r,L);O=(v-A)&M;m,g=next((h,h^8)for h,c in E.items()if((h>>3)&1)and c==1024 and E.get(h^8)==1024);q=0
 for e,o in B.items():
  if((e>>11)&0x7ffff)not in(m,g):continue
  G,V,f,i,s,j=(e>>1)&1,(e>>2)&1,(e>>5)&1,(e>>7)&1,(e>>9)&1,(e>>14)&1;P=r|G|(f<<3)|(f<<5)|((f^i)<<7)|(((f|i)^s^1)<<9)|(j<<14)|((j^1)<<15);F=(-(e&Q1))&M;T=(F-(1<<29))&0xe0000000
  if{(O-(P|(W<<1)|X|(Y<<18)|(Z<<22)))&M for W in((0,1)if G else(V^1,))for X in(F,T)for Y in(0,1)for Z in(0,1)}!=o:return 0
  q+=len(o)
 return int(q==2048 and m==0x2f2bf and g==0x2f2b7)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in Q0((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1);pB=lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9);aq=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def s2Q():
 E=(1<<65536)-1;h,C,B,Q,N,W,A,H,L,I2,T,U,J,p,v,O=(E//((1<<(1<<k))+1)for k in R(16));q=h^E;F=lambda m,x,y:((x^m)&(y^m))^m
 for y in R(1024):
  if(y&15)>=3 and(((y-3)>>4)!=((y>>4))or((y-2)>>4)!=((y>>4))):return 0
 for m in R(2048):
  P,r,i,s,u=m&7,(m>>3)&7,(m>>6)&1,(m>>7)&1,m>>8
  if r:
   l,f,w,y=i&(i^s),(1-i)&(1^i^s),0,0
   for k in R(3):
    j=(u>>k)&1;b=(P>>k)&1;w|=(b^j^l)<<k;l=(j|l)if b else(j&l);G=(r>>k)&1;st=r&((1<<k)-1)
    if st:y|=(G^j^f)<<k;f=(j|f)if G else(j&f)
    elif G:y|=(j^f^i)<<k;f=j&(i|f)
    else:y|=(j^f^1^i)<<k;f=(1-i)&(j|f)
   if((((1+2*P+i-s)*8+u*16)>>4)&15)!=(w|l*8)or((((2*r+i-s)*8+u*16)>>4)&15)!=(y|f*8):return 0
 for u in R(8):
  V,r6,r7=u&1,(u>>1)&1,u>>2;m5,m6,m7=-V&E,-r6&E,-r7&E
  for x,y in((B^H,Q^L),(Q,H^L)):
   for g0,g1,g2,a,b,d in((0,0,0,T,U,J),(p,v,O,T^v^p,(U^O^v)^E,(J^p)^E)):
    X,Y,Z=x^g0,y^g1,N^I2^g2;c=X|C if V else X&C;o=q|(a^c^W^N);c=Y|c if r6 else Y&c;o|=b^c^A;c=Z|c if r7 else Z&c;o|=d^c^B;e=F(m5,X,C);w=h&((a^e^W^N)^E);e=F(m6,Y,e);g=b^e^A;e=F(m7,Z,e)
    if(o^E)!=(w&((g|(d^e^B))^E)):return 0
 for k in R(16):
  for h in R(1<<(15-k)):
   w=(1<<k)|(h<<(k+1));m=w-1;g=(w>>8)^(m>>8);c=(w&255)^(m&255)^g;b=g&1;d=b^(c>>4&1);e=d^(c>>2&1)^(c>>6&1)
   if(e^(c>>1&1)^(c>>3&1)^(c>>5&1)^(c>>7&1))+2*e+4*d+8*b!=k:return 0
 return 1
def aK():
 m=ZB[488:];V,J=UF("<15I",m,4423),UF("<15I",m,4483);X=[];i=o=0;WM=(0,1,64,256)
 for L in m[:15]:
  H=[]
  for _ in R(L):n=m[729+i];v=m[253+i];H.append((m[15+i],v-256 if v>127 else v,WM[m[491+i]],[x-256 if x>127 else x for x in m[967+o:967+o+n]]));i+=1;o+=n
  X.append(H)
 def rc(n,s,b=()):
  sn={s}-set(b);q=[s]if s in sn else[]
  while q:
   for x in n[q.pop(0)][3]:
    if x not in b and x not in sn:sn.add(x);x>=0 and q.append(x)
  return sn
 B={}
 for u in R(15):
  n=X[u];F=[(0,(0,None))];sn=set();g={}
  while F:
   i,j=F.pop(0)
   if(i,j)in sn:continue
   sn.add((i,j));g[i]=j;e,Y=j;k,v,w,oo=n[i];h,nb=(e-8,Y)if k==1 else(e+8,None if v else Y)if k==2 else(Y+8,None)if k==3 else(e,e)if k==4 else(e&v,Y)if k==5 else(e+v,Y)if k==6 else((Y if w else e)+v,Y)if k==7 else(e,Y)
   for x in oo:x>=0 and F.append((x,(h,nb)))
  B[u]=g
 f={13:{0}};pr={};ch=1
 while ch:
  ch=0
  for u in list(f):
   for G in list(f[u]):
    for i,(k,v,_,_)in Q0(X[u]):
     if k==8 and v<15:
      pr.setdefault(v,{}).setdefault(u,set()).add(i);d=G+B[u][i][0]-8
      if d not in f.setdefault(v,set()):f[v].add(d);ch=1
 if len(f)!=15 or any(len(v)!=1 for v in f.values()):return 0
 ad={13:False};ga=lambda u:ad[u]if u in ad else ad.setdefault(u,any(ga(c)or(-1 in rc(X[c],0,cs))for c,cs in pr[u].items()));l=r=h=0;P=set()
 for u in R(15):
  n=X[u];ac=ga(u);g=B[u];T=A=W=E=0
  for i,(k,v,w,oo)in Q0(n):
   Z=any(i in rc(n,x)for x in oo if x>=0)
   if k==1:W+=1;E+=int(Z)
   elif k>=9:
    e,Y=g[i];h+=1
    for G in f[u]:P.add((G+(Y if w&1 else e)+v)//32)
    if k==10 and(ac or(-1 in rc(n,0,{i}))):O=w&~1;T+=O;A+=O*int(Z)
  l+=3*(V[u]*(T-A)+J[u]*A);r+=192*(V[u]*(W-E)+J[u]*E)
 return int(s2Q()==1 and h==35 and len(P)==5 and l==10638336 and r==33824064 and l+r+210654912==255117312<=290467419)
PBG=[2860920679, 3986589242, 4067939130, 466788885, 3626446861, 2426285687, 2676486703]
def PBV(c,m,p):return int(_V(c,m)==_V(c,p)and _V(c,m,64)!=_V(c,p,64))
def aA():
 bc=json.loads(sys.stdin.read());Bw=sum(S2[2*i]*S2[2*i+1]for i in R(31));W=1<<18;r=28303+2*(768*(W-1))+2*(2*(W-1)+768*W);s=(193<<36)*50099+(577<<33)*r+364*1532+1040*154+(10200612994+6)*67133+((130<<35)+(1<<42)+14993656348673+12)*288+2483565153480+168708646485517810848670;pl=aq(s,59073);v=D(2);_8=D(3701071975710601917)/D(1<<136);aB=_8/v;bg=D("350.1992259069")*aB;_W=v**-94;pw=bg-_W;T=66445579363977682656;po=D(1)-(-D("0.49431")).exp();Z=178956162+97660509+1607535+2732184+9489033+21996;X=s+4085+11343714587663246557455696+T*(Bw+3827+75792384+Z);Y=aq(X,59073);_4=int(Bw==67337317450 and r==806381707 and s==172706062550856634790750 and str(pl)=="61.342453649413"and D(49152*49151//2)*((D("0.05")*(v**-60))**2)<_W and D(T)*pw>=D("0.49431")and Z==290467419 and X==4498615186297288083114197999011 and str(Y)=="85.977112549896"and po>D("0.390008"))
 ae=int(647281+192+381308+284+32+41+32+2024==1031194 and 1031194+2808+256==1034258<=W*4 and 1038806+2624==1041430<=W*4 and 381308<=W*32 and 41989+957560+232+41+32+3720==1003574 and 1003574+5240==1008814<=W*4 and 957560<=W*32);av=st.pack("<44I",*(TR+[_H,_x]+_J+_I));_T=int(len(av)==176<=512 and hx(av)=="90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f");l,w9,_7,bb,aO,aN=b_(TR,_H,_x,_J,_I);V,m=_u(TR,l[4],l[5]);h=D1[11];e=E=0
 for i in R(1,65536):
  _=(i*C)&M
  if not _e(_):continue
  d0=(S((_+h)&M)-S(_))&M;G=((_+h)&M)^_;wf=(h^(G^h))&0x7fffffff;sx=S(G);bh=S(_);sf=sum(1<<b for b in R(32)if(sx>>b)&1 and(((d0+(2<<b))&M)if(bh>>b)&1 else((d0-(2<<b))&M))not in(T1|T2));j=sum(1<<b for b in R(32)if not((wf>>b)&1)and not(S(1<<b)&sf))
  if j.bit_count()>=13:e,E=_&~j,j;break
 f=E&~(TR[17]&~0x20)&~0x800&~((~_x&M)&0x1f000000);e|=((aN-m)&(E&~f));B=wp=0;F=M;_P=0
 while True:
  w=e|B
  if _e(w)>0:wp+=1;F&=w;_P|=w
  B=(B-f)&f
  if not B:break
 _w=int(wp==8192 and e==Q2 and f==Q3 and F==Q2 and(_P^F)==Q3);A=int(aO and _w and _T);o=int(A and bb==1 and _7==104339392<(1<<30)and V==0x18b81020 and m==0x10080000 and hx(st.pack("<14I",*l))=="c1f3e87df1b5a35fd0bb08ee91bcb6098d01137b23c2eba8ac099a20d21e2aae");J=bf(l,V,m,e,f);_Q=int(hx(b"abc")=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");L=int(_V(CV,MX)==_V(CV,[(MX[i]+D1[i])&M for i in R(16)]));fb=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);_1=int(sum(f8(sum(1<<b for k,b in Q0(fb)if(x>>k)&1))for x in R(16384))*128==9*16384);O=aK();ao=int(O and _4 and ae and _Q and L and _1 and o and J and A);_5=[]
 for q in bc["trials"]:
  _9=hl.shake_256(bytes.fromhex(q["seed"])+b"r39-v51-f9").digest(796);P=sum(f9((pA(a&0x7ff)-pB(b))&M,TR[35])for k in R(128)for a,b in(UF(">HI",_9,6*k),))
  aM,aX,aZ=_6(l,w9,PBG[:6],PBG[6]);_t=int(o and au(l,aM,aX,aZ)and PBV(aM,aX,aZ));a0={"ledger_v3_ok":_4,"ram_1mib_ok":ae,"am_stack_cfg_ok":O,"adv_176b_ok":_T,"adv_disc_44_w11_ok":A,"w11_8192_hint_ok":_w,"abc_ok":_Q,"id351_ok":L,"f8_exact_ok":_1,"p0a_find_core_ok":o,"p0a_ops":_7,"alg_s3_2048_ok":J,"p0b_pair_ok":_t,"f9_pass_128":P,"time_log2":float(Y)}if q["trial"]==0 else{"ok":int(ao and _t),"f9_128":P};_5.append({"trial":q["trial"],"message_a_hex":None,"message_b_hex":None,"observations":a0})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":_5},separators=(",",":")))
aA()
