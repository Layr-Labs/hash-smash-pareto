"""Double-Claw v5.4 ledger, RAM, D1-D4, P0a, S3, 4-plane F9 & P1-D1 P0b."""
import base64,hashlib as hl,json,struct as st,sys,zlib
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_UP as RU,getcontext
getcontext().prec=80
M=0xFFFFFFFF;R=range;C=0x9e3779b9;Q=1<<30;hx=lambda b:hl.sha256(b).hexdigest()
K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))]
U=st.unpack(">118I",zlib.decompress(base64.b85decode('c-ke8TS!xJ9LGQBbk01x=$sF=vtS*yGWXO)sC2bSu~ry}iwrFkiIC_9foRqgjfw~=C?qOzkF9zb;Ux%^>|sxfi0lS!Qq8i9KFO@5{n?(rm*0=?_xIDz6{VC3n0k6%^<^>ai_1oK8MLboqjK*>t6#w=Hc5smL8jB58cN1oW156_C%m6*&-7k6DmllBjY#RzY*6^SpM%GHSL^M&C$+5irI|1NRr42}e?3mC-1AQLulf>ij8r$fqbFQbL#gD<^}z=%iS$JO!t@G>*6kH+3&uWHc^ZC)yovGKw!n1V>U22qLU&qT6>JTE{t%Yg-1O#ATj0s1VQbm<L$RfGNBY;ywMJ{VocUTl+EsH<dzp&+_nbDb{JGHn&3(Twda7-5SI6bf;Ej>PfcRwJAZ!$@qX{e#kOy*FKG~huBQ|VBVzneojzs=I@Bo$qJ%{F5owXh@=Pf1f$DlUmQOe}eBqP@)p=uLS#SGG&Ik@&3rMVi8*P@I+gR=do_2r_Y5cS6=kuiYTvH``^1?C2nV>g8tLb*~2t`G!<p<CQz-vRUW;8+y?S<x8>UF73{LZ3hd`Qfeq<7kSG')))
TR,CV,MX,S2=list(U[:36]),U[36:44],U[44:60],U[60:]
E8L,E9L,L2E,L2A=0x899478a0,0xb227eff1,[0x9e2a27e9,0xef0198e0,0xbc4a3990,0xa87db919],[0x24b92002,0xca0accd2]
D1=(0,0,0,0,0,0,0,0,Q,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
dch=lambda x,a,y,b,z,c:(ch((x+a)&M,(y+b)&M,(z+c)&M)-ch(x,y,z))&M;dmj=lambda x,a,y,b,z,c:(mj((x+a)&M,(y+b)&M,(z+c)&M)-mj(x,y,z))&M
f8=lambda w:((s0((w+Q)&M)-s0(w))&M)==0x087ff000;f9=lambda w,t:((s0((w+0xf7801000)&M)-s0(w))&M)==(t&0xffff0000);f10=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==0x087ff000
f11=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def wx(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(cv,m):
 w=wx(m,39);s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def smk(x,m):
 v=k=0
 for b in R(32):
  if(x>>b)&1:v=(v-(1<<b)if(m>>k)&1 else v+(1<<b))&M;k+=1
 return v
def p0r2(t,e8,e9):
 x9,ep,dc=t[17],(e9+t[11])&M,(t[12]-D1[10]-t[29])&M;rv=br=0
 for b in R(32):
  if(x9>>b)&1:
   c0,c1,e8b,tb=(e9>>b)&1,(ep>>b)&1,(e8>>b)&1,(dc>>b)&1
   for q in(0,1):
    df=(e8b if c1 else q)-(e8b if c0 else q)-br
    if(df&1)==tb:rv|=q<<b;br=df<0;break
  else:br=br>0
 return x9,rv
def p0b(co,w9,r6,w8):
 m=[0,0,r6[5],*r6[:5],w8,*w9,*co[8:12]];m[1]=(co[13]-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(co[12]-s1(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+list(co[4:8]);a=[0]*8+list(co[:4])
 for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
 return[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]],m,[(m[i]+D1[i])&M for i in R(16)]
def v20(co,cv,mx,my,e18t=None):
 w,wy=wx(mx,24),wx(my,24)
 if w[16]!=co[12]or w[17]!=co[13]or((wy[16]-w[16])&M)!=0xf7801000 or((wy[17]-w[17])&M)!=0xc0000000 or w[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv);nr=20 if e18t is not None else 19
 for r in R(nr):
  stp(sx,r,w[r]);stp(sy,r,wy[r])
  if(4<=r<=7 and sx[0]!=co[r-4])or(8<=r<=11 and sx[4]!=co[r-4])or(r==17 and sx[0]!=sy[0])or(r==18 and(sx[4]!=sy[4]or((sy[0]-sx[0])&M)!=0xc0000000 or(e18t is not None and sx[4]!=e18t)))or(r==19 and(sx[0]!=sy[0]or((sy[4]-sx[4])&M)!=0xfff80020)):return 0
 return int(f8(mx[8])and f9(mx[9],TR[35])and f10(mx[10])and f11(mx[11])>0)
def beqs(dx,xx,fn,dl):
 c=xx^dx;cy=fn(xx)^dl;rw=[sum(1<<j for j in R(32)if(fn(1<<j)>>b)&1)for b in R(32)]
 return[(1<<b,(c>>(b+1))&1)for b in R(31)if((dx>>b)&1)!=((c>>b)&1)]+[(rw[b],(cy>>(b+1))&1)for b in R(31)if((dl>>b)&1)!=((cy>>b)&1)]
def rref(eq):
 pv={}
 for m,r in eq:
  while m:
   h=m.bit_length()-1
   if h in pv:pm,pr=pv[h];m^=pm;r^=pr
   else:pv[h]=(m,r);break
  else:
   if r:return None
 return pv
def epv(pv):
 pv=dict(pv)
 for h in sorted(pv):
  pm,pr=pv[h]
  for k in list(pv):
   if k!=h and((pv[k][0]>>h)&1):pv[k]=(pv[k][0]^pm,pv[k][1]^pr)
 o=[sum(1<<h for h,(_,pr)in pv.items()if pr)]
 for f in R(32):
  if f not in pv:v=(1<<f)|sum(1<<h for h,(pm,_)in pv.items()if(pm>>f)&1);o+=[x^v for x in o]
 return o
def s3e(co,rm,rv,wb=0x16a83440,fm=0xe044c2ab):
 a4,a5,a6,a7,e8,e9,e10,e11=co[:8];e7b=(a7-S0(a6)-mj(a6,a5,a4))&M;c6b=(a6-S0(a5))&M;s19=S1(e9);cw=(e11-a7-S1(e10)-ch(e10,e9,e8)-K[11])&M;sub=tot=0;hc={};mp={}
 while True:
  w=wb|sub;e7=(cw-w)&M
  if(e7&rm)==rv and f11(w)>0:a3=(e7-e7b)&M;kp=(e10-a6-((c6b-mj(a5,a4,a3))&M)-s19-ch(e9,e8,e7)-K[10])&M;h=(kp>>11)&0x7ffff;hc[h]=hc.get(h,0)+1;mp.setdefault(kp,set()).add(a3);tot+=1
  sub=(sub-fm)&fm
  if not sub:break
 return hc,mp,tot,cw,e7b
def p0a(t,e8,e9,le,la):
 ops=64;a,x,e,y,q,z,c,m=([0]*19 for _ in R(8));rb=lambda d,u,f,s:rref(beqs(d,u,f,s))
 a[8:19]=Q,t[0],0,0,t[1],t[2],t[3],t[4],t[5],0,0xc0000000;x[8],x[9],x[12],x[13],x[14],x[15],x[16]=Q,t[6],t[1],t[7],t[8],t[9],t[10]
 e[8:19]=Q,t[11],t[12],t[13],t[14],t[15],0,0xf0000000,0x100,t[16],0;y[8:18]=Q,t[17],t[18],t[19],t[20],t[21],0,0x10000000,0x100,t[22]
 q[8:18]=(a[9]-e[9])&M,t[23],0,0,t[24],t[25],t[26],t[27],t[28],0;z[8:18]=(e[9]-D1[9])&M,t[29],t[30],t[31],t[32],t[33],0,smk(S1(0x10000000),(t[35]>>4)&7),smk(S1(0x100),t[35]&7),t[34]
 for r in R(9,19):
  dt=(e[r]-a[r-4])&M;m[r]=(a[r]-dt-q[r-1])&M
  if r>=11:c[r]=(dt-e[r-4]-z[r-1]-(D1[r]if r<16 else(0xf7801000 if r==16 else(0xc0000000 if r==17 else 0))))&M
 ck=lambda u,d,v,s,f:(lambda p:(u^p)==v and((f(p)-f(u))&M)==s)((u+d)&M)
 A13=[u for u in epv(rb(a[13],x[13],S0,q[13]))if ck(u,a[13],x[13],q[13],S0)]
 E17=[u for u in epv(rb(e[17],y[17],S1,z[17]))if ck(u,e[17],y[17],z[17],S1)]
 eq12=beqs(a[12],x[12],S0,q[12]);apv=[rb(a[r],x[r],S0,q[r])for r in R(14,17)];epv3=[rb(e[r],y[r],S1,z[r])for r in R(14,17)]
 ef=((0,2),(0,16),(1,2),(1,4),(1,13),(1,28),(2,0),(2,2),(3,10));af=((0,3),(0,15),(1,2),(1,13));ve=[];e13s=[]
 for ei in R(512):
  ops+=64;ev=[e8,e9,*le]
  for k,(w,b)in enumerate(ef):
   if(ei>>k)&1:ev[2+w]|=1<<b
  if all(ck(ev[r-8],e[r],y[r],z[r],S1)for r in R(10,14))and all(dch(ev[r-9],e[r-1],ev[r-10],e[r-2],ev[r-11],e[r-3])==c[r]for r in R(11,15)):
   ve.append(tuple(ev[2:]))
   if ev[5]not in e13s:e13s.append(ev[5])
 rm,rv=p0r2(t,e8,e9)
 def sw(r,A,E):
  nonlocal ops
  a1,a2,a3,e1,e2,e3=A[r-1],A[r-2],A[r-3],E[r-1],E[r-2],E[r-3]
  if dch(e1,e[r-1],e2,e[r-2],e3,e[r-3])!=c[r]or dmj(a1,a[r-1],a2,a[r-2],a3,a[r-3])!=m[r]:return[]
  t10=(E[r-4]+S1(e1)+ch(e1,e2,e3)+K[r])&M;ba=(t10+S0(a1)+mj(a1,a2,a3))&M;be=(A[r-4]+t10)&M;ap1,ap2,ep1,ep2=(a1+a[r-1])&M,(a2+a[r-2])&M,(e1+e[r-1])&M,(e2+e[r-2])&M;am,em=apv[r-14],epv3[r-14];stk=[(0,0,0,0,0,0)];sol=[];xr,yr,dc1,dm1=x[r],y[r],c[r+1],m[r+1]
  while stk:
   ops+=64;wl,b,ca,ce,cc,cm=stk.pop()
   if b==32:
    ar,er=(ba+wl)&M,(be+wl)&M
    if ck(ar,a[r],xr,q[r],S0)and ck(er,e[r],yr,z[r],S1)and(r!=16 or((s1((wl+0xf7801000)&M)-s1(wl))&M)==((-0x0601dcd4)&M)):sol.append((wl,ar,er))
    continue
   for wb in(1,0):
    sa=((ba>>b)&1)+wb+ca;se=((be>>b)&1)+wb+ce;nw=wl|(wb<<b)
    if(b in am and(((ba+nw)&am[b][0]).bit_count()&1)!=am[b][1])or(b in em and(((be+nw)&em[b][0]).bit_count()&1)!=em[b][1]):continue
    eb,ab=se&1,sa&1;dc=(((ep1 if eb^((yr>>b)&1)else ep2)>>b)&1)-(((e1 if eb else e2)>>b)&1)-cc
    if(dc&1)!=((dc1>>b)&1):continue
    ap=ab^((xr>>b)&1);dm=((((ap1|ap2)if ap else(ap1&ap2))>>b)&1)-((((a1|a2)if ab else(a1&a2))>>b)&1)-cm
    if(dm&1)==((dm1>>b)&1):stk.append((nw,b+1,sa>>1,se>>1,int(dc<0),int(dm<0)))
  return sol
 da9,xa9,ds9=a[9],x[9],q[9];c9=da9^xa9;a9m=a9v=0
 for b in R(31):
  if((da9>>b)&1)!=((c9>>b)&1):a9m|=1<<b;a9v|=((c9>>(b+1))&1)<<b
 best=None;ac={}
 for ai in R(16):
  av=list(la)
  for k,(w,b)in enumerate(af):
   if(ai>>k)&1:av[w]|=1<<b
  a10,a11=av
  if dmj(0,x[12],a11,0,a10,0)!=m[13]:continue
  an,ao=a11&a10,a11|a10
  for a13 in A13:
   a13p=(a13+a[13])&M;ky=(a11&(x[12]|(a13^a13p)),a13)
   if ky not in ac:
    eq=list(eq12);br=0;ok=1
    for b in R(32):
     b3,bp,b1,dm=(a13>>b)&1,(a13p>>b)&1,(a11>>b)&1,(m[14]>>b)&1
     if(x[12]>>b)&1:
      d=((bp|b1)-(b3&b1))-br
      if(d&1)!=dm:ok=0;break
      br=int(d<0)
     elif b3!=bp:
      de=-br;dn=bp-b3-br
      if(de&1)==dm:eq.append((1<<b,b1));br=int(de<0)
      else:eq.append((1<<b,b1^1));br=int(dn<0)
     else:
      if((-br)&1)!=dm:ok=0;break
      br=int(br>0)
    pv=rref(eq)if ok else None;ac[ky]=()if pv is None else epv(pv)
   a12s=ac[ky];ops+=64*len(a12s)
   for a12 in a12s:
    t9=(a13-S0(a12)-(an|(a12&ao)))&M
    for e13 in e13s:
     a9=(e13-t9)&M
     if(a9&a9m)!=a9v or not ck(a9,da9,xa9,ds9,S0)or dmj(a11,0,a10,0,a9,da9)!=m[12]:continue
     for e10,e11,e12,v3 in ve:
      if v3!=e13:continue
      a8=(e12-(a12-S0(a11)-mj(a11,a10,a9)))&M
      if not ck(a8,a[8],x[8],q[8],S0)or dmj(a10,0,a9,da9,a8,a[8])!=m[11]:continue
      a7=(e11-(a11-S0(a10)-mj(a10,a9,a8)))&M
      if dmj(a9,da9,a8,a[8],a7,0)!=m[10]:continue
      a6=(e10-(a10-S0(a9)-mj(a9,a8,a7)))&M
      if((a7^a6)>>30)&1:continue
      a5=(e9-(a9-S0(a8)-mj(a8,a7,a6)))&M;a4=(e8-(a8-S0(a7)-mj(a7,a6,a5)))&M;ops+=262144;hc,_,tf,_,_=s3e((a4,a5,a6,a7,e8,e9,e10,e11),rm,rv);pr=sum(1 for h,n in hc.items()if((h>>3)&1)and n==1024 and hc.get(h^8)==1024)
      if not pr:continue
      w12=(e12-a8-e8-S1(e11)-ch(e11,e10,e9)-K[12])&M;w13=(e13-a9-e9-S1(e12)-ch(e12,e11,e10)-K[13])&M;A=[0]*18;E=[0]*18;A[8:14]=a8,a9,a10,a11,a12,a13;E[8:14]=e8,e9,e10,e11,e12,e13
      for w14,a14,e14 in sw(14,A,E):
       A[14],E[14]=a14,e14
       for w15,a15,e15 in sw(15,A,E):
        A[15],E[15]=a15,e15
        for w16,a16,e16 in sw(16,A,E):
         A[16],E[16]=a16,e16;t17=(E[13]+S1(e16)+ch(e16,e15,e14)+K[17])&M;ba7=(t17+S0(a16)+mj(a16,a15,a14))&M;be7=(A[13]+t17)&M
         for e17 in E17:
          ops+=64;w17=(e17-be7)&M
          if((s1((w17+0xc0000000)&M)-s1(w17))&M)!=((-0xffefe800)&M):continue
          a17=(ba7+w17)&M
          if dch(e17,e[17],e16,e[16],e15,e[15])!=c[18]or dmj(a17,0,a16,a[16],a15,a[15])!=m[18]:continue
          cd=[a4,a5,a6,a7,e8,e9,e10,e11,w12,w13,w14,w15,w16,w17];kc=(-pr,-tf,cd)
          if best is None or kc<best[0]:best=(kc,cd,[e8,e9,e10&~0x00010004,e11&~0x10002014,e12&~5,e13&~0x400,a10&~0x8008,a11&~0x2004],(a14,a15,a16,a17,e14,e15,e16,e17))
 co,lw,ae=best[1],best[2],best[3];w9=next((u*C)&M for u in R(65536)if f9((u*C)&M,t[35]));cw=(co[7]-co[3]-S1(co[6])-ch(co[6],co[5],co[4])-K[11])&M;fm=0xe044c2ab;sub=w11=0
 while True:
  tw=0x16a83440|sub;e7=(cw-tw)&M
  if(e7&rm)==rv and f11(tw)==1:w11=tw;break
  sub=(sub-fm)&fm
 e7=(cw-w11)&M;w10=next((u*C)&M for u in R(65536)if f10((u*C)&M)and((((co[6]-co[2]-S1(co[5])-ch(co[5],co[4],e7)-K[10]-((u*C)&M))&M)^e7)>>30)&1==0)
 cv0,mx0,my0=p0b(co,[w9,w10,w11],[0]*6,next(u for u in R(65536)if f8(u)))
 def ts(d,u,w):
  br=1
  for b in R(32):
   nb=0
   for g in(0,1):
    if(br>>g)&1:
     for v in((-1,1)if(u>>b)&1 else(0,)):
      if((v-g)&1)==((d>>b)&1):nb|=1<<(v<g)
   br=nb
  return u.bit_count()<=w and br>0
 d1=int((a[9]&1)==0 and all(ts(a[r],x[r],w)and rb(a[r],x[r],S0,q[r])is not None for r,w in((9,7),(12,3),(13,11),(14,3),(15,5),(16,3)))and all(ts(e[r],y[r],w)and rb(e[r],y[r],S1,z[r])is not None for r,w in((9,8),(10,17),(11,4),(12,5),(13,13),(17,8)))and e[9]==(D1[9]+smk(S1(Q),3))&M and a[9]==(e[9]+smk(S0(Q),1))&M and e[10]==(-q[9]-m[10])&M and e[11]==(-m[11])&M and e[12]==(a[8]+a[12]-m[12])&M and a[14]==(m[18]-0xc0000000)&M and e[13]==(-q[16]-m[17]-z[16]-c[17]-0xc0000000)&M and a[13]==(e[13]-a[9]+q[12]+m[13])&M and e[17]==(-q[16]-m[17]+a[13])&M and((s0((45*C+D1[9])&M)-s0((45*C)&M))&M)==(t[35]&0xffff0000)and lw==[e8,e9]+le+la)
 a14,a15,a16,a17,e14,e15,e16,e17=ae;t18=(e14+S1(e17)+ch(e17,e16,e15)+K[18])&M
 p18=((a14+t18)&M,(t18+S0(a17)+mj(a17,a16,a15))&M,a16,(a16+a[16])&M,a17,e16,(e16+e[16])&M,e17,(e17+e[17])&M,a[15],e[15])
 return co,[w9,w10,w11],ops,int(v20(co,cv0,mx0,my0)),d1,cw,p18
def s3k(co,rm,rv,wb,fm):
 hc,mp,_,cw,e7b=s3e(co,rm,rv,wb,fm);ca3=(cw-e7b)&M;h0,h1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024);tot=0
 for kp,ref in mp.items():
  if((kp>>11)&0x7ffff)not in(h0,h1):continue
  b1,b2,b5,b7,b9,b14=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;w0=wb|b1|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(b14<<14)|((b14^1)<<15);t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000
  if{(ca3-(w0|(w1<<1)|tv|(i18<<18)|(i22<<22)))&M for w1 in((0,1)if b1 else(b2^1,))for tv in(t0,t1)for i18 in(0,1)for i22 in(0,1)}!=ref:return 0
  tot+=len(ref)
 return int(tot==2048 and h0==0x2f2bf and h1==0x2f2b7)
pAp=lambda a,pl:(pl<<30)|0x3ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9)
ul2=lambda n,d:((D(n)/D(d)).ln()/D(2).ln()).quantize(D("0.000000000001"),rounding=RU)
def main():
 req=json.loads(sys.stdin.read());Bw=sum(S2[2*i]*S2[2*i+1]for i in R(29));W=1<<15;om=28303+2*(768*(W-1))+2*(2*(W-1)+768*W)
 Bp=((1<<44)+(1<<42)+(1<<40)+(1<<20))*(50099+om)+((1<<42)+1)*(1024*50099+256*om)+((12<<71)+(192<<63))*1532+((64<<71)+(400<<63))*154+((1<<64)+2)*67133
 tw=D(2);p2=lambda x:(D(x)*tw.ln()).exp();pt1,pt2=p2("-74.3550"),p2("-75.2920");ded=tw**-78
 ov=D(12288*12287//2)*((D("0.20")*(tw**-60))**2)+D(128)*(tw**-86);GW=int((D("0.500")/(D("107.93")*pt1+D("133.75")*pt2-ded)).to_integral_value(rounding=RC))
 pf=(-D(1<<63)*(pt1/D(73216)*D(1<<32))).exp();po=D(1)-(-D("0.500")).exp();Bt=Bp+4085+GW*(Bw+3827);tl=ul2(Bt,59073)
 lok=int(Bw==74279437463 and om==100821131 and ov<ded and GW==67974069221580472774 and Bt==5049147199415271467376938162731 and str(tl)=="86.143671323883"and pf<D("1e-6")and((D(1)-pf)*po)>D("0.39")and(po-D("0.001"))>D("0.39"))
 rok=int(575938+192+238252+416+64+46+32+3072==818012 and 416+328+112+32+16520+96==17504 and 818012+17504+256==835772<=1048576 and 238252<=W*32 and 25454+0+819040+200+46+32+3456==848228 and 848228+6536==854764<=1048576 and 819040<=W*32)
 av=st.pack("<44I",*(TR+[E8L,E9L]+L2E+L2A));avk=int(len(av)==176<=512 and hx(av)=="90158f18e3735b443bdcda78f712a3756d4b20476217ae0c7d09fa6bdd748f8f")
 co,w9,p0n,p0v,d1k,cw3,p18=p0a(TR,E8L,E9L,L2E,L2A);rm,rv=p0r2(TR,co[4],co[5]);dw=D1[11];wb3=fm3=0
 for i in R(1,65536):
  w0=(i*C)&M
  if not f11(w0):continue
  d0=(s0((w0+dw)&M)-s0(w0))&M;dx=((w0+dw)&M)^w0;wf=(dw^(dx^dw))&0x7fffffff;sx=s0(dx);sw0=s0(w0);sf=sum(1<<b for b in R(32)if(sx>>b)&1 and(((d0+(2<<b))&M)if(sw0>>b)&1 else((d0-(2<<b))&M))not in(T1|T2));fm=sum(1<<b for b in R(32)if not((wf>>b)&1)and not(s0(1<<b)&sf))
  if fm.bit_count()>=13:wb3,fm3=w0&~fm,fm;break
 ws3=fm3&~(TR[17]&~0x20)&~0x800&~((~E9L&M)&0x1f000000);wb3|=((cw3-rv)&(fm3&~ws3));sub=wp=0;aa=M;ao2=0
 while True:
  w=wb3|sub
  if f11(w)>0:wp+=1;aa&=w;ao2|=w
  sub=(sub-ws3)&ws3
  if not sub:break
 w11k=int(wp==8192 and wb3==0x16a83440 and ws3==0xe044c2ab and aa==0x16a83440 and(ao2^aa)==0xe044c2ab);d44=int(d1k and w11k and avk)
 p0o=int(d44 and p0v==1 and p0n==104339392<(1<<30)and rm==0x18b81020 and rv==0x10080000 and hx(st.pack("<14I",*co))=="c1f3e87df1b5a35fd0bb08ee91bcb6098d01137b23c2eba8ac099a20d21e2aae")
 s3o=s3k(co,rm,rv,wb3,ws3);aok=int(hx(b"abc")=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");iok=int(c39(CV,MX)==c39(CV,[(MX[i]+D1[i])&M for i in R(16)]))
 fb=(2,3,9,10,13,14,15,16,19,20,26,27,30,31);f8o=int(sum(f8(sum(1<<b for k,b in enumerate(fb)if(x>>k)&1))for x in R(16384))*128==9*16384)
 e18b,a18b,a16,a16p,a17,e16,e16p,e17,e17p,da15,de15=p18;cx18=(a18b-e18b)&M;w18s=(e18b+s1(co[12])+w9[2])&M;ao=int(lok and rok and aok and iok and f8o and p0o and s3o and d44);out=[]
 for it in req["trials"]:
  raw=hl.shake_256(bytes.fromhex(it["seed"])+b"r39-v54-f9").digest(796);f9p=sum(f9((pAp(a&0x7ff,k&3)-pBp(b,k&3))&M,TR[35])for k in R(128)for a,b in(st.unpack_from(">HI",raw,6*k),));r7=st.unpack_from(">7I",raw,768);w8=r7[0]&0xbfffffff
  while True:
   sw=s0(w8);w8^=(((sw>>27)&1)<<2)|(((sw>>23)&1)<<9)|((((sw>>12)^1)&1)<<19)
   if f8(w8):break
   w8=(w8+C)&0xbfffffff
  u=r7[6];e18t=0
  for _ in R(4096):
   u=(u+C)&M;et=(u&0x7f7d62fe)|0x00020000;dt1=(de15+ch(et,e17p,e16p)-ch(et,e17,e16))&M
   if((da15+dt1)&M)!=0xfff80020:continue
   at=(et+cx18)&M;ap=(at+0xc0000000)&M;dt2=(S0(ap)-S0(at)+mj(ap,a17,a16p)-mj(at,a17,a16))&M
   if((dt1+dt2)&M)==0:e18t=et;break
  m2=(e18t-w18s-s0(r7[1]))&M;cvp,mxp,myp=p0b(co,w9,(r7[1],r7[2],r7[3],r7[4],r7[5],m2),w8);p0b0=int(p0o and e18t!=0 and v20(co,cvp,mxp,myp,e18t))
  obs={"ledger_v3_ok":lok,"ram_1mib_ok":rok,"adv_176b_ok":avk,"adv_disc_44_w11_ok":d44,"w11_8192_hint_ok":w11k,"abc_ok":aok,"id351_ok":iok,"f8_exact_ok":f8o,"p0a_find_core_ok":p0o,"p0a_ops":p0n,"alg_s3_2048_ok":s3o,"p0b_p1d1_ok":p0b0,"f9_4plane_128":f9p,"time_log2":float(tl)}if it["trial"]==0 else{"ok":int(ao and p0b0),"f9_128":f9p}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
