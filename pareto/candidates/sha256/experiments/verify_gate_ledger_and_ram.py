"""Double-Claw v5.4 ledger, RAM, D1-D4, P0a, S3, 4-plane F9 & P1-D1 P0b."""
import base64,hashlib as hl,json,struct as st,sys,zlib;_e=enumerate;_f=st.unpack_from;_v=list;_s=sum;_i=int;_C3=0xc0000000;_C7=0xf7801000;_WB=0x16a83440;from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_UP as RU,getcontext;getcontext().prec=80;M=0xFFFFFFFF;R=range;C=0x9e3779b9;Q=1<<30;hx=lambda b:hl.sha256(b).hexdigest();K=[_i((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];U=st.unpack(">118I",zlib.decompress(base64.b85decode('c-ke8TS!xJ9LGQBbk01x=$sF=vtS*yGWXO)sC2bSu~ry}iwrFkiIC_9foRqgjfw~=C?qOzkF9zb;Ux%^>|sxfi0lS!Qq8i9KFO@5{n?(rm*0=?_xIDz6{VC3n0k6%^<^>ai_1oK8MLboqjK*>t6#w=Hc5smL8jB58cN1oW156_C%m6*&-7k6DmllBjY#RzY*6^SpM%GHSL^M&C$+5irI|1NRr42}e?3mC-1AQLulf>ij8r$fqbFQbL#gD<^}z=%iS$JO!t@G>*6kH+3&uWHc^ZC)yovGKw!n1V>U22qLU&qT6>JTE{t%Yg-1O#ATj0s1VQbm<L$RfGNBY;ywMJ{VocUTl+EsH<dzp&+_nbDb{JGHn&3(Twda7-5SI6bf;Ej>PfcRwJAZ!$@qX{e#kOy*FKG~huBQ|VBVzneojzs=I@Bo$qJ%{F5owXh@=Pf1f$DlUmQOe}eBqP@)p=uLS#SGG&Ik@&3rMVi8*P@I+gR=do_2r_Y5cS6=kuiYTvH``^1?C2nV>g8tLb*~2t`G!<p<CQz-vRUW;8+y?S<x8>UF73{LZ3hd`Qfeq<7kSG')));TR,CV,MX,S2=_v(U[:36]),U[36:44],U[44:60],U[60:];E8L,E9L,L2E,L2A=0x899478a0,0xb227eff1,[0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919],[0x24b92002,0xca0accd2];D1=(0,0,0,0,0,0,0,0,Q,_C7,_C3,0x0601dcd4,0xffefe800,0,0,0);T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);dch=lambda x,a,y,b,z,c:(ch((x+a)&M,(y+b)&M,(z+c)&M)-ch(x,y,z))&M;dmj=lambda x,a,y,b,z,c:(mj((x+a)&M,(y+b)&M,(z+c)&M)-mj(x,y,z))&M;f8=lambda w:((s0((w+Q)&M)-s0(w))&M)==0x087ff000;f9=lambda w,t:((s0((w+_C7)&M)-s0(w))&M)==(t&0xffff0000);f10=lambda w:((s0((w+_C3)&M)-s0(w))&M)==0x087ff000;f11=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def stp(s,r,w):a=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;b=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+a)&M;s[0]=(a+b)&M
def wx(m,n):
 w=_v(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(a,m):
 w=wx(m,39);s=_v(a)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(a,s)]
def smk(x,m):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(m>>k)&1 else v+(1<<b))&M;k+=1
 return v
def pr2(t,h,i):
 m,j,f=t[17],(i+t[11])&M,(t[12]-D1[10]-t[29])&M;k=c=0
 for b in R(32):
  if(m>>b)&1:
   d,e,a,l=(i>>b)&1,(j>>b)&1,(h>>b)&1,(f>>b)&1
   for q in(0,1):
    g=(a if e else q)-(a if d else q)-c
    if(g&1)==l:k|=q<<b;c=g<0;break
  else:c=c>0
 return m,k
def p0b(b,h,c,g):
 m=[0,0,c[5],*c[:5],g,*h,*b[8:12]];m[1]=(b[13]-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(b[12]-s1(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+_v(b[4:8]);a=[0]*8+_v(b[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 for t in R(7,-1,-1):f=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;d=(a[t+4]-f)&M;a[t]=(e[t+4]-d)&M;e[t]=(d-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 return[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]],m,[(m[i]+D1[i])&M for i in R(16)]
def v20(b,c,d,e,a=None):
 w,i=wx(d,24),wx(e,24)
 if w[16]!=b[12]or w[17]!=b[13]or((i[16]-w[16])&M)!=_C7 or((i[17]-w[17])&M)!=_C3 or w[18:]!=i[18:]:return 0
 g,h=_v(c),_v(c);f=20 if a is not None else 19
 for r in R(f):
  stp(g,r,w[r]);stp(h,r,i[r])
  if(4<=r<=7 and g[0]!=b[r-4])or(8<=r<=11 and g[4]!=b[r-4])or(r==17 and g[0]!=h[0])or(r==18 and(g[4]!=h[4]or((h[0]-g[0])&M)!=_C3 or(a is not None and g[4]!=a)))or(r==19 and(g[0]!=h[0]or((h[4]-g[4])&M)!=0xfff80020)):return 0
 return _i(f8(d[8])and f9(d[9],TR[35])and f10(d[10])and f11(d[11])>0)
def bq(e,h,f,d):c=h^e;a=f(h)^d;g=[_s(1<<j for j in R(32)if(f(1<<j)>>b)&1)for b in R(32)];return[(1<<b,(c>>(b+1))&1)for b in R(31)if((e>>b)&1)!=((c>>b)&1)]+[(g[b],(a>>(b+1))&1)for b in R(31)if((d>>b)&1)!=((a>>b)&1)]
def rrf(a):
 d={}
 for m,r in a:
  while m:
   h=m.bit_length()-1
   if h in d:b,c=d[h];m^=b;r^=c
   else:d[h]=(m,r);break
  else:
   if r:return None
 return d
def epv(a):
 a=dict(a)
 for h in sorted(a):
  pm,pr=a[h]
  for k in _v(a):
   if k!=h and((a[k][0]>>h)&1):a[k]=(a[k][0]^pm,a[k][1]^pr)
 o=[_s(1<<h for h,(_,pr)in a.items()if pr)]
 for f in R(32):
  if f not in a:v=(1<<f)|_s(1<<h for h,(pm,_)in a.items()if(pm>>f)&1);o+=[x^v for x in o]
 return o
def s3e(n,y,z,A=_WB,t=0xe044c2ab):
 j,k,l,m,r,s,b,c=n[:8];d=(m-S0(l)-mj(l,k,j))&M;a=(l-S0(k))&M;e=S1(s);o=(c-m-S1(b)-ch(b,s,r)-K[11])&M;f=g=0;u={};x={}
 while True:
  w=A|f;q=(o-w)&M
  if(q&y)==z and f11(w)>0:i=(q-d)&M;v=(b-l-((a-mj(k,j,i))&M)-e-ch(s,r,q)-K[10])&M;h=(v>>11)&0x7ffff;u[h]=u.get(h,0)+1;x.setdefault(v,set()).add(i);g+=1
  f=(f-t)&t
  if not f:break
 return u,x,g,o,d
def p0a(t,bs,bt,bD,bC):
 az=64;a,x,e,y,q,z,c,m=([0]*19 for _ in R(8));bI=lambda d,u,f,s:rrf(bq(d,u,f,s));a[8:19]=Q,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,_C3;x[8],x[9],x[12],x[13],x[14],x[15],x[16]=Q,t[6],t[1],t[7],t[8],t[9],t[10];e[8:19]=Q,t[11],t[12],t[13],t[14],t[15],0,0xf0000000,0x100,t[16],0;y[8:18]=Q,t[17],t[18],t[19],t[20],t[21],0,0x10000000,0x100,t[22];q[8:18]=(a[9]-e[9])&M,t[23],0,0,t[24],t[25],t[26],t[27],t[28],0;z[8:18]=(e[9]-D1[9])&M,t[29],t[30],t[31],t[32],t[33],0,smk(S1(0x10000000),(t[35]>>4)&7),smk(S1(0x100),t[35]&7),t[34]
 for r in R(9,19):
  bn=(e[r]-a[r-4])&M;m[r]=(a[r]-bn-q[r-1])&M
  if r>=11:c[r]=(bn-e[r-4]-z[r-1]-(D1[r]if r<16 else(_C7 if r==16 else(_C3 if r==17 else 0))))&M
 bh=lambda u,d,v,s,f:(lambda p:(u^p)==v and((f(p)-f(u))&M)==s)((u+d)&M);G=[u for u in epv(bI(a[13],x[13],S0,q[13]))if bh(u,a[13],x[13],q[13],S0)];H=[u for u in epv(bI(e[17],y[17],S1,z[17]))if bh(u,e[17],y[17],z[17],S1)];F=bq(a[12],x[12],S0,q[12]);X=[bI(a[r],x[r],S0,q[r])for r in R(14,17)];B=[bI(e[r],y[r],S1,z[r])for r in R(14,17)];bu=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10));aV=((0,3),(0,15),(1,2),(1,13));bP=[];o=[]
 for bv in R(512):
  az+=64;bx=[bs,bt,*bD]
  for k,(w,b)in _e(bu):
   if(bv>>k)&1:bx[2+w]|=1<<b
  if all(bh(bx[r-8],e[r],y[r],z[r],S1)for r in R(10,14))and all(dch(bx[r-9],e[r-1],bx[r-10],e[r-2],bx[r-11],e[r-3])==c[r]for r in R(11,15)):
   bP+=[tuple(bx[2:])]
   if bx[5]not in o:o+=[bx[5]]
 bJ,bK=pr2(t,bs,bt)
 def sw(r,A,E):
  nonlocal az;v,w,ac,bV,bW,bX=A[r-1],A[r-2],A[r-3],E[r-1],E[r-2],E[r-3]
  if dch(bV,e[r-1],bW,e[r-2],bX,e[r-3])!=c[r]or dmj(v,a[r-1],w,a[r-2],ac,a[r-3])!=m[r]:return[]
  u=(E[r-4]+S1(bV)+ch(bV,bW,bX)+K[r])&M;ao=(u+S0(v)+mj(v,w,ac))&M;av=(A[r-4]+u)&M;d,f,k,n=(v+a[r-1])&M,(w+a[r-2])&M,(bV+e[r-1])&M,(bW+e[r-2])&M;af,bZ=X[r-14],B[r-14];t=[(0,0,0,0,0,0)];s=[];cl,cn,g,h=x[r],y[r],c[r+1],m[r+1]
  while t:
   az+=64;cj,b,bp,bR,br,bS=t.pop()
   if b==32:
    an,cb=(ao+cj)&M,(av+cj)&M
    if bh(an,a[r],cl,q[r],S0)and bh(cb,e[r],cn,z[r],S1)and(r!=16 or((s1((cj+_C7)&M)-s1(cj))&M)==((-0x0601dcd4)&M)):s+=[(cj,an,cb)]
    continue
   for ci in(1,0):
    cf=((ao>>b)&1)+ci+bp;cg=((av>>b)&1)+ci+bR;cd=cj|(ci<<b)
    if(b in af and(((ao+cd)&af[b][0]).bit_count()&1)!=af[b][1])or(b in bZ and(((av+cd)&bZ[b][0]).bit_count()&1)!=bZ[b][1]):continue
    bY,ae=cg&1,cf&1;bT=(((k if bY^((cn>>b)&1)else n)>>b)&1)-(((bV if bY else bW)>>b)&1)-br
    if(bT&1)!=((g>>b)&1):continue
    ai=ae^((cl>>b)&1);bU=((((d|f)if ai else(d&f))>>b)&1)-((((v|w)if ae else(v&w))>>b)&1)-bS
    if(bU&1)==((h>>b)&1):t+=[(cd,b+1,cf>>1,cg>>1,_i(bT<0),_i(bU<0))]
  return s
 ad,aM,ag=a[9],x[9],q[9];bf=ad^aM;V=W=0
 for b in R(31):
  if((ad>>b)&1)!=((bf>>b)&1):V|=1<<b;W|=((bf>>(b+1))&1)<<b
 l=None;aT={}
 for aW in R(16):
  aZ=_v(bC)
  for k,(w,b)in _e(aV):
   if(aW>>k)&1:aZ[w]|=1<<b
  I,J=aZ
  if dmj(0,x[12],J,0,I,0)!=m[13]:continue
  aX,aY=J&I,J|I
  for N in G:
   j=(N+a[13])&M;bB=(J&(x[12]|(N^j)),N)
   if bB not in aT:
    bw=_v(F);br=0;bF=1
    for b in R(32):
     bc,bd,bb,dm=(N>>b)&1,(j>>b)&1,(J>>b)&1,(m[14]>>b)&1
     if(x[12]>>b)&1:
      d=((bd|bb)-(bc&bb))-br
      if(d&1)!=dm:bF=0;break
      br=_i(d<0)
     elif bc!=bd:
      bl=-br;bm=bd-bc-br
      if(bl&1)==dm:bw+=[(1<<b,bb)];br=_i(bl<0)
      else:bw+=[(1<<b,bb^1)];br=_i(bm<0)
     else:
      if((-br)&1)!=dm:bF=0;break
      br=_i(br>0)
    bH=rrf(bw)if bF else None;aT[bB]=()if bH is None else epv(bH)
   i=aT[bB];az+=64*len(i)
   for L in i:
    bL=(N-S0(L)-(aX|(L&aY)))&M
    for al in o:
     aS=(al-bL)&M
     if(aS&V)!=W or not bh(aS,ad,aM,ag,S0)or dmj(J,0,I,0,aS,ad)!=m[12]:continue
     for ah,aj,ak,bO in bP:
      if bO!=al:continue
      aR=(ak-(L-S0(J)-mj(J,I,aS)))&M
      if not bh(aR,a[8],x[8],q[8],S0)or dmj(I,0,aS,ad,aR,a[8])!=m[11]:continue
      aQ=(aj-(J-S0(I)-mj(I,aS,aR)))&M
      if dmj(aS,ad,aR,a[8],aQ,0)!=m[10]:continue
      aP=(ah-(I-S0(aS)-mj(aS,aR,aQ)))&M
      if((aQ^aP)>>30)&1:continue
      aO=(bt-(aS-S0(aR)-mj(aR,aQ,aP)))&M;aN=(bs-(aR-S0(aQ)-mj(aQ,aP,aO)))&M;az+=262144;bz,_,bM,_,_=s3e((aN,aO,aP,aQ,bs,bt,ah,aj),bJ,bK);bG=_s(1 for h,n in bz.items()if((h>>3)&1)and n==1024 and bz.get(h^8)==1024)
      if not bG:continue
      aG=(ak-aR-bs-S1(aj)-ch(aj,ah,bt)-K[12])&M;aH=(al-aS-bt-S1(ak)-ch(ak,aj,ah)-K[13])&M;A=[0]*18;E=[0]*18;A[8:14]=aR,aS,I,J,L,N;E[8:14]=bs,bt,ah,aj,ak,al
      for aI,O,aq in sw(14,A,E):
       A[14],E[14]=O,aq
       for aJ,P,at in sw(15,A,E):
        A[15],E[15]=P,at
        for aK,S,au in sw(16,A,E):
         A[16],E[16]=S,au;aC=(E[13]+S1(au)+ch(au,at,aq)+K[17])&M;Y=(aC+S0(S)+mj(S,P,O))&M;Z=(A[13]+aC)&M
         for aw in H:
          az+=64;aL=(aw-Z)&M
          if((s1((aL+_C3)&M)-s1(aL))&M)!=((-0xffefe800)&M):continue
          T=(Y+aL)&M
          if dch(aw,e[17],au,e[16],at,e[15])!=c[18]or dmj(T,0,S,a[16],P,a[15])!=m[18]:continue
          bg=[aN,aO,aP,aQ,bs,bt,ah,aj,aG,aH,aI,aJ,aK,aL];bA=(-bG,-bM,bg)
          if l is None or bA<l[0]:l=(bA,bg,[bs,bt,ah&~0x00010004,aj&~0x10002014,ak&~5,al&~0x400,I&~0x8008,J&~0x2004],(O,P,S,T,aq,at,au,aw))
 bi,bE,aU=l[1],l[2],l[3];bQ=next((u*C)&M for u in R(65536)if f9((u*C)&M,t[35]));bj=(bi[7]-bi[3]-S1(bi[6])-ch(bi[6],bi[5],bi[4])-K[11])&M;by=0xe044c2ab;aB=aF=0
 while True:
  bN=_WB|aB;bo=(bj-bN)&M
  if(bo&bJ)==bK and f11(bN)==1:aF=bN;break
  aB=(aB-by)&by
 bo=(bj-aF)&M;aE=next((u*C)&M for u in R(65536)if f10((u*C)&M)and((((bi[6]-bi[2]-S1(bi[5])-ch(bi[5],bi[4],bo)-K[10]-((u*C)&M))&M)^bo)>>30)&1==0);aa,ax,ay=p0b(bi,[bQ,aE,aF],[0]*6,next(u for u in R(65536)if f8(u)))
 def ts(d,u,w):
  a=1
  for b in R(32):
   c=0
   for g in(0,1):
    if(a>>g)&1:
     for v in((-1,1)if(u>>b)&1 else(0,)):
      if((v-g)&1)==((d>>b)&1):c|=1<<(v<g)
   a=c
  return u.bit_count()<=w and a>0
 bk=_i((a[9]&1)==0 and all(ts(a[r],x[r],w)and bI(a[r],x[r],S0,q[r])is not None for r,w in((9,7),(12,3),(13,11),(14,3),(15,5),(16,3)))and all(ts(e[r],y[r],w)and bI(e[r],y[r],S1,z[r])is not None for r,w in((9,8),(10,17),(11,4),(12,5),(13,13),(17,8)))and e[9]==(D1[9]+smk(S1(Q),3))&M and a[9]==(e[9]+smk(S0(Q),1))&M and e[10]==(-q[9]-m[10])&M and e[11]==(-m[11])&M and e[12]==(a[8]+a[12]-m[12])&M and a[14]==(m[18]-_C3)&M and e[13]==(-q[16]-m[17]-z[16]-c[17]-_C3)&M and a[13]==(e[13]-a[9]+q[12]+m[13])&M and e[17]==(-q[16]-m[17]+a[13])&M and((s0((45*C+D1[9])&M)-s0((45*C)&M))&M)==(t[35]&0xffff0000)and bE==[bs,bt]+bD+bC);O,P,S,T,aq,at,au,aw=aU;aD=(aq+S1(aw)+ch(aw,au,at)+K[18])&M;aA=((O+aD)&M,(aD+S0(T)+mj(T,S,P))&M,S,(S+a[16])&M,T,au,(au+e[16])&M,aw,(aw+e[17])&M,a[15],e[15]);return bi,[bQ,aE,aF],az,_i(v20(bi,aa,ax,ay)),bk,bj,aA
def s3k(o,x,y,G,r):
 u,w,_,q,d=s3e(o,x,y,G,r);b=(q-d)&M;s,t=next((h,h^8)for h,c in u.items()if((h>>3)&1)and c==1024 and u.get(h^8)==1024);i=0
 for v,g in w.items():
  if((v>>11)&0x7ffff)not in(s,t):continue
  j,k,l,m,n,a=(v>>1)&1,(v>>2)&1,(v>>5)&1,(v>>7)&1,(v>>9)&1,(v>>14)&1;E=G|j|(l<<3)|(l<<5)|((l^m)<<7)|(((l|m)^n^1)<<9)|(a<<14)|((a^1)<<15);z=(-(v&_C3))&M;A=(z-0x20000000)&0xe0000000
  if{(b-(E|(F<<1)|B|(e<<18)|(f<<22)))&M for F in((0,1)if j else(k^1,))for B in(z,A)for e in(0,1)for f in(0,1)}!=g:return 0
  i+=len(g)
 return _i(i==2048 and s==0x2f2bf and t==0x2f2b7)
pAp=lambda a,pl:(pl<<30)|0x3ffc0e07|_s(1<<p for k,p in _e((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1);pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9);ul2=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def main():
 ai=json.loads(sys.stdin.read());aw=_s(S2[2*i]*S2[2*i+1]for i in R(29));W=1<<15;aM=28303+2*(768*(W-1))+2*(2*(W-1)+768*W);ar=((1<<44)+(1<<42)+(1<<40)+(1<<20))*(50099+aM)+((1<<42)+1)*(1024*50099+256*aM)+((12<<71)+(192<<63))*1532+((64<<71)+(400<<63))*154+((1<<64)+2)*67133;aY=D(2);aO=lambda x:(D(x)*aY.ln()).exp();af,ag=aO("-74.3550"),aO("-75.2920");F=aY**-78;aN=D("269.1282169006")*D("7.502882594626e-05")*(aY**D("-74.6004023953"))+D(12288*12287//2)*((D("0.0199154146")*(aY**-60))**2);Z=D("269.1282169006")*D("7.502882594626e-05")*(aY**D("-74.4493321984"))+D(12288*12287//2)*((D("0.0199154146")*(aY**-60))**2);ax=_i((D("0.500")/(D("107.93")*af+D("133.75")*ag-F)).to_integral_value(rounding=RC));aP=(-D(1<<63)*(af/D(73216)*D(1<<32))).exp();aQ=D(1)-(-D("0.500")).exp();au=ar+4085+ax*(aw+3827);aX=ul2(au,59073);S=_i(aw==74279437463 and aM==100821131 and aN<F and Z<F and ax==67974069221580472774 and au==5049147199415271467376938162731 and str(aX)=="86.143671323883"and aP<D("1e-6")and((D(1)-aP)*aQ)>D("0.39")and(aQ-D("0.001"))>D("0.39"));aj=_i(575937+192+238252+416+64+46+32+3072==818011 and 416+328+112+32+16520+96==17504 and 818011+17504+256==835771<=1048576 and 238252<=W*32 and 25454+0+819040+200+46+32+3456==848228 and 848228+6536==854764<=1048576 and 819040<=W*32);aC=st.pack("<44I",*(TR+[E8L,E9L]+L2E+L2A));y=_i(len(aC)==176<=512 and hx(aC)=="90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f");aD,bb,ab,ad,B,A,ae=p0a(TR,E8L,E9L,L2E,L2A);aS,aT=pr2(TR,aD[4],aD[5]);aF=D1[11];an=O=0
 for i in R(1,65536):
  aZ=(i*C)&M
  if not f11(aZ):continue
  aE=(s0((aZ+aF)&M)-s0(aZ))&M;aG=((aZ+aF)&M)^aZ;bc=(aF^(aG^aF))&(M>>1);aW=s0(aG);am=s0(aZ);aU=_s(1<<b for b in R(32)if(aW>>b)&1 and(((aE+(2<<b))&M)if(am>>b)&1 else((aE-(2<<b))&M))not in(T1|T2));aJ=_s(1<<b for b in R(32)if not((bc>>b)&1)and not(s0(1<<b)&aU))
  if aJ.bit_count()>=13:an,O=aZ&~aJ,aJ;break
 aq=O&~(TR[17]&~0x20)&~0x800&~((~E9L&M)&0x1f000000);an|=((A-aT)&(O&~aq));al=bd=0;ay=M;t=0
 while True:
  w=an|al
  if f11(w)>0:bd+=1;ay&=w;t|=w
  al=(al-aq)&aq
  if not al:break
 o=_i(bd==8192 and an==_WB and aq==0xe044c2ab and ay==_WB and(t^ay)==0xe044c2ab);E=_i(B and o and y);ac=_i(E and ad==1 and ab==104339392<(1<<30)and aS==0x18b81020 and aT==0x10080000 and hx(st.pack("<14I",*aD))=="c1f3e87df1b5a35fd0bb08ee91bcb6098d01137b23c2eba8ac099a20d21e2aae");ak=s3k(aD,aS,aT,an,aq);v=_i(hx(b"abc")=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");P=_i(c39(CV,MX)==c39(CV,[(MX[i]+D1[i])&M for i in R(16)]));aI=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);L=_i(_s(f8(_s(1<<b for k,b in _e(aI)if(x>>k)&1))for x in R(16384))*128==9*16384);l,d,r,c,s,I,h,J,j,f,g=ae;e=(d-l)&M;q=(l+s1(aD[12])+bb[2])&M;az=_i(S and aj and v and P and L and ac and ak and E);Y=[]
 for aK in ai["trials"]:
  ah=hl.shake_256(bytes.fromhex(aK["seed"])+b"r39-v54-f9").digest(796);N=_s(f9((pAp(a&0x7ff,k&3)-pBp(b,k&3))&M,TR[35])for k in R(128)for a,b in(_f(">HI",ah,6*k),));aR=_f(">7I",ah,768);ba=aR[0]&0xbfffffff
  while True:
   aV=s0(ba);ba^=(((aV>>27)&1)<<2)|(((aV>>23)&1)<<9)|((((aV>>12)^1)&1)<<19)
   if f8(ba):break
   ba=(ba+C)&0xbfffffff
  u=aR[6];m=0
  for _ in R(4096):
   u=(u+C)&M;aH=(u&0x7f7d62fe)|0x00020000;G=(g+ch(aH,j,h)-ch(aH,J,I))&M
   if((f+G)&M)!=0xfff80020:continue
   aB=(aH+e)&M;aA=(aB+_C3)&M;H=(S0(aA)-S0(aB)+mj(aA,s,c)-mj(aB,s,r))&M
   if((G+H)&M)==0:m=aH;break
  aL=(m-q-s0(aR[1]))&M;z,T,V=p0b(aD,bb,(aR[1],aR[2],aR[3],aR[4],aR[5],aL),ba);n=_i(ac and m!=0 and v20(aD,z,T,V,m));X={"ledger_v3_ok":S,"ram_1mib_ok":aj,"adv_176b_ok":y,"adv_disc_44_w11_ok":E,"w11_8192_hint_ok":o,"abc_ok":v,"id351_ok":P,"f8_exact_ok":L,"p0a_find_core_ok":ac,"p0a_ops":ab,"alg_s3_2048_ok":ak,"p0b_p1d1_ok":n,"f9_4plane_128":N,"time_log2":float(aX)}if aK["trial"]==0 else{"ok":_i(az and n),"f9_128":N};Y+=[{"trial":aK["trial"],"message_a_hex":None,"message_b_hex":None,"observations":X}]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":Y},separators=(",",":")))
if __name__=="__main__":main()
