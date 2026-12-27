import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0]
PW=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
RE=(0xe4e7f110,0x15593bd1,0x1fdd0f50,0xc47120a3,0xc7f4d1c7,0x368c033,0x9aaa2204,0x4e6cd4c3,0x466482d2,0x9aa9f07,0x5d7c214,0xa2028bd9,0xd19c12b5,0xb94e16de,0xe883d0cb,0x4e3c50a2)
QR=((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14))
def A(a,b):G[0]+=1;return a&b
def O(a,b):G[0]+=1;return a|b
def X(a,b):G[0]+=1;return a^b
def T(f,*a):G[0]=0;return f(*a),G[0]
BR=lambda i,x,u:X(i,A(x^1,X(u,i)));BK=lambda u,c,e,k:O(A(u,c),A(e^1,k));AD=lambda a,b,x,c:O(A(a,b),A(x,c));AK=lambda a,c,e,k:O(A(a,c),A(e,k))
rl=lambda x,n:(x<<n|x>>32-n)&M;rr=lambda x,n:(x>>n|x<<32-n)&M;pk=lambda a:sum(v<<i for i,v in enumerate(a))
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
SB=lambda x,a,b,c:sum(X(X(x>>(i+a&31)&1,x>>(i+b&31)&1),x>>(i+c&31)&1)<<i for i in range(32))
def INC(x,n):
 r,c=(x&1)^1,x&1
 for i in range(1,n-1):v=x>>i&1;r|=X(v,c)<<i;c=A(v,c)
 return r|X(x>>n-1&1,c)<<n-1
def A3(a,b):
 r,c=X(a&1,b&1),A(a&1,b&1)
 for i in range(1,31):u,v=a>>i&1,b>>i&1;x=X(u,v);r|=X(x,c)<<i;c=O(A(u,v),A(x,c))
 return r|X(X(a>>31&1,b>>31&1),c)<<31
X3=lambda a,b:sum(X(a>>i&1,b>>i&1)<<i for i in range(32))
def ql(a,b,c,d):
 for r1,r2 in((16,12),(8,7)):a=A3(a,b);d=rl(X3(d,a),r1);c=A3(c,d);b=rl(X3(b,c),r2)
 return a,b,c,d
def cc(k,v0,v1,v2,v3,ff=1):
 s=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(k)+[v0&M,v1&M,v2&M,v3&M];x=list(s)
 for _ in range(10):
  for a,b,c,d in QR:
   for r1,r2 in((16,12),(8,7)):x[a]=x[a]+x[b]&M;x[d]=rl(x[d]^x[a],r1);x[c]=x[c]+x[d]&M;x[b]=rl(x[b]^x[c],r2)
 return[x[i]+s[i]&M for i in range(16)]if ff else x[:4]+x[12:]
def C1(a,c7,mf,cx):
 b,ok=A((c7&1)^1,a&1),A(X(cx&1,a&1),mf&1)^1
 for i in range(1,30):u=X(a>>i&1,b);ok=A(ok,A(X(cx>>i&1,u),mf>>i&1)^1);b=O(A(a>>i&1,b),A(u,(c7>>i&1)^1))
 return A(ok,A(X(X(cx>>30&1,b),a>>30&1),mf>>30&1)^1)
def r6(s):s=s+0x9E3779B97F4A7C15&Q;z=(s^s>>30)*0xBF58476D1CE4E5B9&Q;z=(z^z>>27)*0x94D049BB133111EB&Q;return s,z^z>>31
def P6(o,cs,w,b,du=0):
 v=[y>>b&1 for y in o];x=[X(v[i],cs>>i&1)for i in range(6)];nL,nR,xL,xR,al,ar,el,er=v[6],v[7],v[10],v[11],v[12],v[13],v[14],v[15];xh=pk(x)<<24
 if not du:
  u=w>>b&1;eL,eR,aL,aR=[X(x[i],u)for i in range(4)];a0,a1=A(nL,eL),A(nR,eR)
  return pk([a0,a1,X(x[4],a0),X(x[5],a1),A(xL,aL),A(xR,aR),A(ar,aR),X(ar,aR),A(al,aL),X(al,aL),A(er,eR),A(el,eL)])|xh
 a0,a1=A(nL,x[0]),A(nR,x[1]);b0,b1=X(x[4],a0),X(x[5],a1);c0,c1=A(xL,x[2]),A(xR,x[3]);mR,mL=X(ar,x[3]),X(al,x[2])
 return pk([a0,a1,b0,b1,c0,c1,A(ar,x[3]),mR,A(al,x[2]),mL,A(er,x[1]),A(el,x[0])])|pk([X(a0,nL),X(a1,nR),X(b0,nL),X(b1,nR),X(c0,xL),X(c1,xR),A(ar,x[3]^1),mR^1,A(al,x[2]^1),mL^1,A(er,x[1]^1),A(el,x[0]^1)])<<12|xh
qc=lambda o,cs,pd,b:pk([X(o[8]>>b&1,cs>>8&1),X(o[9]>>b&1,cs>>10&1),X(cs>>12&1,o[16]>>b&1),X(X(pd>>7&1,pd>>9&1),X(o[15]>>b&1,o[14]>>b&1))])
pc=lambda o,cs,w,b:pk([X(cs>>6&1,w>>b&1),X(cs>>7&1,w>>b&1),X(o[8]>>b&1,cs>>8&1),X(o[9]>>b&1,cs>>10&1),X(cs>>12&1,o[16]>>b&1)])
def Q5(o,cs,p,ct,b,du=0):
 k6,k7,kL,kR,kr=(cs>>6&1,cs>>7&1,ct&1,ct>>1&1,ct>>2&1)if du else[ct>>i&1 for i in range(5)]
 eL,eR=X(p>>2&1,k6),X(p>>3&1,k7);tL=X(eL,kL);x9=X(tL,p>>4&1);aL=X(x9,cs>>9&1);tR=X(eR,kR);x1=X(tR,p>>5&1);aR=X(x1,cs>>11&1)
 mRx,mLx,er,el=p>>7&1,p>>9&1,o[15]>>b&1,o[14]>>b&1
 mR,mL,cR,cL=X(p>>6&1,A(mRx,aR)),X(p>>8&1,A(mLx,aL)),X(p>>10&1,A(er^1,eR)),X(p>>11&1,A(el^1,eL))
 bk=X(kr,X(X(X(mR,cL),mL^1),cR^1));q0=pk([eL,eR,tL,tR,mR,mL,cR,cL]);xh=pk([k6,k7,kL,x9,kR,x1])<<24
 return(q0|bk<<8|xh)if not du else(q0|pk([eL^1,eR^1,tL^1,tR^1,X(mR,mRx),X(mL,mLx),X(cR,er^1),X(cL,el^1)])<<8|bk<<16|X(bk,ct>>3&1)<<17|xh)
def CY(o,cm,cx,w5,w6,b):
 u6,u5=w6>>b&1,w5>>b&1;m=[cm>>i&1 for i in range(29)];x=[cx>>i&1 for i in range(12)]
 bs=[BR(m[i],x[i],u6)for i in range(4)]+[BR(m[4],x[4],m[15]),BR(m[5],x[5],m[16]),BK(u5,m[6],m[17],x[6]),BK(u5,m[7],m[18],x[7]),AK(o[8]>>b&1,m[8],m[21],x[8]),AD(m[23],m[19],x[9],m[9]),AK(o[9]>>b&1,m[10],m[22],x[10]),AD(m[24],m[20],x[11],m[11])]
 x0=X(m[25],m[28]);s0=X(x0,m[26]^1);c0=O(A(m[25],m[28]),A(x0,m[26]^1));nr=m[27]^1;ka=O(O(s0,nr),m[12]);kl=A(A(s0,nr),m[12]);km=X(ka,kl);u2=O(m[14],kl)
 x1=X(c0,km);nc=X(x1,m[13]);k1=O(A(c0,km),A(x1,m[13]));return pk(bs+[nc,X(u2,k1),A(u2,k1)])
def f4(a):
 T0=[[0]*8 for _ in range(8)]
 for b in range(11):
  np=2 if b<2 else 4 if b<7 else 8;N=[[0]*8 for _ in range(8)];v=[y>>b&1 for y in a]
  for p in range(np):
   q=p&1 if b==2 else p&3 if b==7 else p;u=PW[p]>>b&1;d=[v[i]^u if b==0 else X(v[i],T0[i+1][q])^u for i in range(4)]
   mR,mL,cR,cL=X(v[4],A(v[5],d[0])),X(v[6],A(v[7],d[1])),X(v[8],A(v[9],d[2])),X(v[10],A(v[11],d[3]))
   xx=X(mR,cL);s0=X(xx,mL^1);t=X(s0,cR^1);uu=X(t,v[12]^1);N[0][p]=uu if b==0 else A(T0[0][q],X(T0[5][q],uu)^1)
   if b<10:
    op=O if u else A
    for i in range(4):N[i+1][p]=(v[i]^1 if u else 0)if b==0 else op(v[i]^1,T0[i+1][q])
    g0,g1=O(A(mR,cL),A(xx,mL^1)),O(A(s0,cR^1),A(t,v[12]^1))
    if b==0:sc=X(g0,g1)^1;k2=O(g0,g1);N[5][p],N[6][p],N[7][p]=sc^1,X(sc,k2),A(sc,k2)
    else:x1=X(g0,g1);sc=X(x1,T0[5][q]);k2=O(A(g0,g1),A(x1,T0[5][q]));N[5][p],h1=X(T0[6][q],sc),A(T0[6][q],sc);u2=O(T0[7][q],h1);N[6][p],N[7][p]=X(u2,k2),A(u2,k2)
  T0=N
 k=T0[0];return O(O(O(k[0],k[1]),O(k[2],k[3])),O(O(k[4],k[5]),O(k[6],k[7])))
def eq(o,w5,w6):
 xL,xR,yL,yR=[o[i]-w6&M for i in range(4)];eL,eR=o[4]-(o[6]&xL)-w5&M,o[5]-(o[7]&xR)-w5&M;aL,aR=eL+o[8]+(o[10]&yL)&M,eR+o[9]+(o[11]&yR)&M
 return(o[13]&yR^(o[13]^yR)&aR)-(o[12]&yL^(o[12]^yL)&aL)+(o[14]&xL^(~o[14]&M)&eL)-(o[15]&xR^(~o[15]&M)&eR)-o[16]&M
def rt(sb,ti):
 r=int.from_bytes(H.sha256(sb+b"r42-v8-kat"+S.pack(">QQ",ti,0)).digest()[:8],"big");bad=0
 rk=(0x3020100,0x7060504,0xb0a0908,0xf0e0d0c,0x13121110,0x17161514,0x1b1a1918,0x1f1e1d1c)
 ro=int(tuple(cc(rk,1,0x9000000,0x4a000000,0,1))==RE);bad+=1-ro
 r0=S.unpack("<8I",H.sha256(sb).digest());s0=cc(r0,0,0,0,0,0);okc=int(ro and s0!=cc(r0,1,0,0,0,0)and cc(s0,0,0,0,0,1)!=cc(s0,1,0,0,0,1))
 for k in(0,1):
  o=[]
  for _ in range(17):r,z=r6(r);o.append(z&M)
  r,z=r6(r);w5,w6=z&M,z>>32&M;cs=0x3000;ok=1
  if k==0:o[16]=o[16]+eq(o,w5,w6)&M
  pd,gpd=T(P6,o,cs,0,0,1);q1,gqc=T(qc,o,cs,pd,0);_,gdq=T(Q5,o,cs,pd&4095,q1,0,1);p1,gpc=T(pc,o,cs,w5,0);_,gp6=T(Q5,o,cs,pd&4095,p1,0,0)
  for b in range(32):
   pr,gp1=T(P6,o,cs,w6,b);qb=Q5(o,cs,pr,pc(o,cs,w5,b),b,0)
   if not(qb>>8&1):ok=0;break
   if b<31:cs,gcy=T(CY,o,cs&0x7FFF|(pr&63)<<15|(qb&255)<<21,pr>>24&63|(qb>>24&63)<<6,w5,w6,b)
  bad+=ok!=(eq(o,w5,w6)==0)
 r,z=r6(r);u=z&M;er=u|0x40000200;bad+=(er+0x7ffffe00&M)!=(er^0x80000200)or S1(er+0x7ffffe00&M)!=(S1(er)^0x42110048)
 for n,eg in((14,25),(23,43),(24,45),(26,49)):r,z=r6(r);mk=(1<<n)-1;bad+=T(INC,z&mk,n)!=((z+1)&mk,eg)
 bad+=T(SB,u,2,13,22)!=(S0(u),64)or T(SB,u,6,11,25)!=(S1(u),64)
 for pf in(0,1):
  v=[]
  for _ in range(13):r,z=r6(r);v.append(z&M)
  if pf:
   w=0x8f387479
   for j,g in enumerate((0x80,0x20801,0x440000,0x840801,0x40800204)):
    if ti>>j&1:w^=g
   v[12]=(v[4]^(v[5]&(v[0]-w&M)))+(v[10]^(v[11]&(v[3]-w&M)))-(v[6]^(v[7]&(v[1]-w&M)))-(v[8]^(v[9]&(v[2]-w&M)))&M
  hl,gf=T(f4,v);bad+=hl!=int(any((v[4]^(v[5]&(v[0]-w&M)))+(v[10]^(v[11]&(v[3]-w&M)))-(v[6]^(v[7]&(v[1]-w&M)))-(v[8]^(v[9]&(v[2]-w&M)))-v[12]&0x7FF==0 for w in PW))
 r,z=r6(r);a4,gt=z&M,z>>32&1;G[0]=0;ab=hb=hr=0
 for ci in range(128):
  r,zc=r6(r);c7,mf=zc&M,zc>>32&0x7FFFFFFF;r,zv=r6(r);vf=(c7-a4&M)&mf if ci==(ti&127)else zv&mf
  h=C1(a4,c7,mf,c7^vf);hb|=h<<ci;ab=h if ci==0 else O(ab,h);hr|=((c7-a4&M)&mf==vf)<<ci
 ab=A(ab,gt);g12=G[0];bad+=hb!=hr or ab!=bool(hr and gt)
 r,z0=r6(r);r,z1=r6(r);qa,qb,qc2,qd2=z0&M,z0>>32&M,z1&M,z1>>32&M;ra,gqr=T(ql,qa,qb,qc2,qd2);qx=[qa,qb,qc2,qd2]
 for r1,r2 in((16,12),(8,7)):qx[0]=qx[0]+qx[1]&M;qx[3]=rl(qx[3]^qx[0],r1);qx[2]=qx[2]+qx[3]&M;qx[1]=rl(qx[1]^qx[2],r2)
 s3,ga=T(A3,qa,qb);bad+=(ra!=tuple(qx))+(s3!=(qa+qb&M))
 return{"kat_bad":bad,"g_cc20":80*gqr+16*ga,"g_pre16_chk":gp1,"g_pre16_dual":gpd,"g_qctx":gqc,"g_dual_q":gdq,"g_p16ctx":gpc,"g_chk1_p16":gp6,"g_carry":gcy,"g_f14_lo11":gf,"g_chk128_cx":g12,"chacha20_rfc_ok":okc}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
