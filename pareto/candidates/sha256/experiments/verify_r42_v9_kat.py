import hashlib as H,json,struct as S,sys
M=0xFFFFFFFF;Q=(1<<64)-1;G=[0];Z=1<<63
PW=(1145,1144,1661,1660,1273,1272,1789,1788)
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
EK=(0xab3f6ec1,0x2a375b9f,0x2a375b9f,0x50ac06b6,0xd0ac06b6,0x13357ecb,0x24359ecb,0x1b64963f,0x1166963f,0x3e640e8c,0xbfb8500c,0x6423f959,0x6423f959,0xa21c5122)
def A(a,b):G[0]+=1;return a&b
def O(a,b):G[0]+=1;return a|b
def X(a,b):G[0]+=1;return a^b
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
def T(f,*a):G[0]=0;return f(*a),G[0]
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M;pk=lambda a:sum(v<<i for i,v in enumerate(a))
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
SB=lambda x,a,b,c:sum(X(X(x>>(i+a&31)&1,x>>(i+b&31)&1),x>>(i+c&31)&1)<<i for i in range(32))
def INC(x,n):
 r,c=(x&1)^1,x&1
 for i in range(1,n-1):v=x>>i&1;r|=X(v,c)<<i;c=A(v,c)
 return r|X(x>>n-1&1,c)<<n-1
def AS3(a,b,sb=0):
 b2=~b&M if sb else b;r,c=X(a&1,b&1),(O if sb else A)(a&1,b2&1)
 for i in range(1,31):u,v=a>>i&1,b2>>i&1;x=X(u,v);r|=X(x,c)<<i;c=O(A(u,v),A(x,c))
 return r|X(X(a>>31&1,b2>>31&1),c)<<31
def AK3(x,K):
 if K==0:return x
 tz=0
 while(K>>tz&1)==0:tz+=1
 if tz==31:return x^(1<<31)
 r=(x&((1<<tz)-1))|(((x>>tz&1)^1)<<tz);c=x>>tz&1
 for i in range(tz+1,31):u,v=x>>i&1,K>>i&1;r|=(X(u,c)^v)<<i;c=(O if v else A)(u,c)
 return r|((X(x>>31&1,c)^(K>>31&1))<<31)
def ts(k,ct,cnt=0):
 s=[*k,*ct,31]+[0]*11+[Z,0,0,0,0];gs=[]
 xf=X6 if cnt else int.__xor__;af=A6 if cnt else int.__and__
 for r in range(2 if cnt else 12):
  G[0]=0
  C=[xf(s[0],s[5])^s[20],xf(s[1],s[6]),xf(s[2],s[7]),s[3]^s[8],s[4]]if r==0 else[xf(xf(xf(xf(s[x],s[x+5]),s[x+10]),s[x+15]),s[x+20])for x in range(5)]
  D=[xf(C[(x+4)%5],rl(C[(x+1)%5],1))for x in range(5)];B=[0]*25
  for i in range(25):B[PI[i]]=rl(xf(s[i],D[i%5])if(r>0 or i<8)else s[i]^D[i%5],RH[i])
  for y in range(0,25,5):
   for x in range(5):s[y+x]=xf(B[y+x],af(~B[y+(x+1)%5]&Q,B[y+(x+2)%5]))
  s[0]^=RC[r];gs.append(G[0])
 return gs if cnt else s[:21]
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
 BR=lambda i,x,u:X(i,A(x^1,X(u,i)));BK=lambda u,c,e,k:O(A(u,c),A(e^1,k))
 bs=[BR(m[i],x[i],u6)for i in range(4)]+[BR(m[4],x[4],m[15]),BR(m[5],x[5],m[16]),BK(u5,m[6],m[17],x[6]),BK(u5,m[7],m[18],x[7]),O(A(o[8]>>b&1,m[8]),A(m[21],x[8])),O(A(m[23],m[19]),A(x[9],m[9])),O(A(o[9]>>b&1,m[10]),A(m[22],x[10])),O(A(m[24],m[20]),A(x[11],m[11]))]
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
 r=int.from_bytes(H.sha256(sb+b"r42-v9-kat"+S.pack(">QQ",ti,0)).digest()[:8],"big");bad=0
 ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);bad+=1-ro
 rk=S.unpack("<4Q",H.sha256(sb).digest());g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1;bad+=(gts!=74624 or ts(rk,(ti,0,0,0))==ts(rk,(ti+1,0,0,0)))
 r,z0=r6(r);r,z1=r6(r);u0,u1=z0&M,z1&M;s3,ga=T(AS3,u0,u1,0);d3,gs=T(AS3,u0,u1,1);bad+=(s3!=(u0+u1&M))+(d3!=(u0-u1&M))+(ga!=154)+(gs!=154);gck=0
 for K in EK:v3,gk=T(AK3,u0,K);bad+=v3!=(u0+K&M);gck+=gk
 gev=22*64+65*ga+gck+63*32
 for k in 0,1:
  o=[]
  for _ in range(17):r,z=r6(r);o.append(z&M)
  r,z=r6(r);w5,w6=z&M,z>>32&M;cs=12288;ok=1
  if k==0:o[16]=o[16]+eq(o,w5,w6)&M
  pd,gpd=T(P6,o,cs,0,0,1);q1,gqc=T(qc,o,cs,pd,0);_,gdq=T(Q5,o,cs,pd&4095,q1,0,1);p1,gpc=T(pc,o,cs,w5,0);_,gp6=T(Q5,o,cs,pd&4095,p1,0,0)
  for b in range(32):
   pr,gp1=T(P6,o,cs,w6,b);qb=Q5(o,cs,pr,pc(o,cs,w5,b),b,0)
   if not(qb>>8&1):ok=0;break
   if b<31:cs,gcy=T(CY,o,cs&32767|(pr&63)<<15|(qb&255)<<21,pr>>24&63|(qb>>24&63)<<6,w5,w6,b)
  bad+=ok!=(eq(o,w5,w6)==0)
 r,z=r6(r);u=z&M;er=u|0x40000200;bad+=(er+0x7ffffe00&M)!=(er^0x80000200)or S1(er+0x7ffffe00&M)!=(S1(er)^0x42110048)
 for n,eg in((17,31),(26,49),(27,51),(29,55)):r,z=r6(r);mk=(1<<n)-1;bad+=T(INC,z&mk,n)!=((z+1)&mk,eg)
 bad+=T(SB,u,2,13,22)!=(S0(u),64)or T(SB,u,6,11,25)!=(S1(u),64)
 for pf in 0,1:
  v=[]
  for _ in range(13):r,z=r6(r);v.append(z&M)
  if pf:
   w=0x8f387479
   for j,g in enumerate((128,0x20801,0x440000,0x840801,0x40800204)):
    if ti>>j&1:w^=g
   v[12]=(v[4]^(v[5]&(v[0]-w&M)))+(v[10]^(v[11]&(v[3]-w&M)))-(v[6]^(v[7]&(v[1]-w&M)))-(v[8]^(v[9]&(v[2]-w&M)))&M
  hl,gf=T(f4,v);bad+=hl!=int(any((v[4]^(v[5]&(v[0]-w&M)))+(v[10]^(v[11]&(v[3]-w&M)))-(v[6]^(v[7]&(v[1]-w&M)))-(v[8]^(v[9]&(v[2]-w&M)))-v[12]&2047==0 for w in PW))
 r,z=r6(r);a4,gt=z&M,z>>32&1;G[0]=0;ab=hb=hr=0
 for ci in range(128):
  r,zc=r6(r);c7,mf=zc&M,zc>>32&0x7FFFFFFF;r,zv=r6(r);vf=(c7-a4&M)&mf if ci==(ti&127)else zv&mf
  h=C1(a4,c7,mf,c7^vf);hb|=h<<ci;ab=h if ci==0 else O(ab,h);hr|=((c7-a4&M)&mf==vf)<<ci
 ab=A(ab,gt);g12=G[0];bad+=hb!=hr or ab!=bool(hr and gt)
 return{"kat_bad":bad,"g_ts128":gts,"g_eval_outer":gev,"g_pre16_chk":gp1,"g_pre16_dual":gpd,"g_qctx":gqc,"g_dual_q":gdq,"g_p16ctx":gpc,"g_chk1_p16":gp6,"g_carry":gcy,"g_f14_lo11":gf,"g_chk128_cx":g12,"turboshake128_rfc_ok":ro}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in pl.get("trials",[])]},separators=(",",":")))
