import hashlib as H,json as J,struct as S,sys
M=0xFFFFFFFF;U=0xFFFFFFFFFFFFFFFF;EID=b"r43-v7-integrated-kat";R=range;Z=1<<63
RW18=0xB9266869;K6=0x40A11494;DW7=0xFFFF7CE0;ND15=(-0x20C810A2)&M;W7W=0xD92ED679;B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
K43=tuple(int((p**(1/3)%1)*(1<<32))for p in _P);K23=(K43[19],)+K43[21:43]
RC=(0x8000808b,Z|0x8b,Z|0x8089,Z|0x8003,Z|0x8002,Z|0x80,0x800a,Z|0x8000000a,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=((0,36,3,41,18),(1,44,10,45,2),(62,6,43,15,61),(28,55,25,21,56),(27,20,39,8,14))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;r6=lambda x,r:x if r==0 else((x<<r)|(x>>(64-r)))&U
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M;G=[0]
def A(a,b):G[0]+=1;return a&b
def O(a,b):G[0]+=1;return a|b
def X(a,b):G[0]+=1;return a^b
def N(a):return a^1
def FA(a,b,c):x=X(a,b);return X(x,c),O(A(a,b),A(x,c))
def INC(x,n):
 r=N(x&1);c=x&1
 for i in R(1,n-1):xi=(x>>i)&1;r|=X(xi,c)<<i;c=A(xi,c)
 return r|(X((x>>(n-1))&1,c)<<(n-1))
def ADDK(x,K):
 tz=0
 while((K>>tz)&1)==0:tz+=1
 r=x&((1<<tz)-1);c=(x>>tz)&1;r|=N(c)<<tz
 for i in R(tz+1,31):
  xi=(x>>i)&1
  if(K>>i)&1:r|=N(X(xi,c))<<i;c=O(xi,c)
  else:r|=X(xi,c)<<i;c=A(xi,c)
 s=X((x>>31)&1,c);return r|((N(s)if(K>>31)&1 else s)<<31)
def ADDU16(x,y):
 r=X(x&1,y&1);c=A(x&1,y&1)
 for i in R(1,16):si,c=FA((x>>i)&1,(y>>i)&1,c);r|=si<<i
 for i in R(16,31):xi=(x>>i)&1;r|=X(xi,c)<<i;c=A(xi,c)
 return r|(X((x>>31)&1,c)<<31)
def kp12(ls):
 Q=[[ls[x+5*y]&U for y in R(5)]for x in R(5)]
 for rc in RC:
  C=[Q[x][0]^Q[x][1]^Q[x][2]^Q[x][3]^Q[x][4]for x in R(5)];D=[C[(x-1)%5]^r6(C[(x+1)%5],1)for x in R(5)];B=[[0]*5 for _ in R(5)]
  for x in R(5):
   for y in R(5):B[y][(2*x+3*y)%5]=r6(Q[x][y]^D[x],RH[x][y])
  for x in R(5):
   for y in R(5):Q[x][y]=(B[x][y]^((~B[(x+1)%5][y]&U)&B[(x+2)%5][y]))&U
  Q[0][0]^=rc
 return[Q[x][y]for y in R(5)for x in R(5)]
def ts128(sd,c0,c1,dm):return[v for x in kp12([sd[0],sd[1],sd[2],sd[3],c0&U,c1&U,0,0,(dm&255)|0x1F00]+[0]*11+[Z]+[0]*4)[:21]for v in(x&M,(x>>32)&M)]
def v6c(o,cm,cx,w16,w17,b):
 u7=(w17>>b)&1;u6=(w16>>b)&1;g=lambda v,i:(v>>i)&1;br=lambda bi,x,u:X(bi,A(N(x),X(u,bi)));bk=lambda u,cs,eb,k:O(A(u,cs),A(N(eb),k));a3=lambda a,bb,x,c:O(A(a,bb),A(x,c));ak=lambda a,cs,e,k:O(A(a,cs),A(e,k))
 bs=[br(g(cm,i),g(cx,i),u7)for i in R(4)]+[br(g(cm,4),g(cx,4),g(cm,15)),br(g(cm,5),g(cx,5),g(cm,16)),bk(u6,g(cm,6),g(cm,17),g(cx,6)),bk(u6,g(cm,7),g(cm,18),g(cx,7)),ak(g(o[8],b),g(cm,8),g(cm,21),g(cx,8)),a3(g(cm,23),g(cm,19),g(cx,9),g(cm,9)),ak(g(o[9],b),g(cm,10),g(cm,22),g(cx,10)),a3(g(cm,24),g(cm,20),g(cx,11),g(cm,11))]
 c0,c1,c2,mR,mL,cR,cL=[g(cm,k)for k in(12,13,14,25,26,27,28)];x0=X(mR,cL);s_=X(x0,N(mL));c_=O(A(mR,cL),A(x0,N(mL)));nr=N(cR)
 ka=O(O(s_,nr),c0);kl=A(A(s_,nr),c0);km=X(ka,kl);u2=O(c2,kl);x1=X(c_,km);n0=X(x1,c1);kc1=O(A(c_,km),A(x1,c1))
 return sum(v<<i for i,v in enumerate(bs+[n0,X(u2,kc1),A(u2,kc1)]))
def lo11(w):
 c=w[:4];mb,mx,lb,lx,rb,re,cb,le,rh=w[4:13];p=[None]*8;g=lambda v,b:(v>>b)&1
 def qm(b,ds):return X(g(mb,b),A(g(mx,b),ds[0])),X(g(lb,b),A(g(lx,b),ds[1])),X(g(rb,b),A(g(re,b),ds[2])),X(g(cb,b),A(g(le,b),ds[3]))
 for id in(0,1):
  mR,mL,cR,cL=qm(0,[(v&1)if id else N(v&1)for v in c]);x0=X(mR,cL);s_=X(x0,N(mL));t=X(s_,N(cR));ok=X(t,N(rh&1))
  g0=O(A(mR,cL),A(x0,N(mL)));g1=O(A(s_,N(cR)),A(t,N(rh&1)));sc=N(X(g0,g1));kc2=O(g0,g1)
  p[id]=(ok,)+tuple(0 if id else N(v&1)for v in c)+(N(sc),X(sc,kc2),A(sc,kc2))
 def st(b,q,i1):
  ok,b0,b1,b2,b3,k0,k1,k2=q;cs=[g(v,b)for v in c];bv=(b0,b1,b2,b3);ds=[N(X(cs[i],bv[i]))if i1 else X(cs[i],bv[i])for i in R(4)]
  mR,mL,cR,cL=qm(b,ds);x0=X(mR,cL);s_=X(x0,N(mL));t=X(s_,N(cR));u=X(t,N(g(rh,b)));nok=A(ok,N(X(k0,u)))
  fn=O if i1 else A;nb=[fn(N(cs[i]),bv[i])for i in R(4)];g0=O(A(mR,cL),A(x0,N(mL)));g1=O(A(s_,N(cR)),A(t,N(g(rh,b))))
  x1=X(g0,g1);sc=X(x1,k0);kc2=O(A(g0,g1),A(x1,k0));n0=X(k1,sc);u2=O(k2,A(k1,sc));return(nok,nb[0],nb[1],nb[2],nb[3],n0,X(u2,kc2),A(u2,kc2))
 p[0]=st(1,p[0],0);p[1]=st(1,p[1],0);p[2]=st(2,p[0],1);p[3]=st(2,p[1],1);p[0]=st(2,p[0],0);p[1]=st(2,p[1],0)
 for b in(3,4,5,6):
  for i in R(4):p[i]=st(b,p[i],1)
 for i in R(4):p[4+i]=st(7,p[i],1);p[i]=st(7,p[i],0)
 for i in R(8):p[i]=st(8,p[i],0)
 for i in R(8):p[i]=st(9,p[i],1 if i in(2,3,6,7)else 0)
 e=[]
 for i in R(8):
  ok,b0,b1,b2,b3,k0,_,_=p[i];mR,mL,cR,cL=qm(10,[N(X(g(v,10),bv))for v,bv in zip(c,(b0,b1,b2,b3))])
  e.append(A(ok,N(X(k0,X(X(X(X(mR,cL),N(mL)),N(cR)),N(g(rh,10)))))))
 return O(O(O(e[0],e[1]),O(e[2],e[3])),O(O(e[4],e[5]),O(e[6],e[7])))
def f7(w):
 g=lambda i:(w>>i)&1;c6=g(5);c9=g(8);c10=A(g(9),c9);c11=O(g(10),c10);c16=g(15);k3=N(X(c6,c10))
 ok=A(A(A(A(A(A(A(A(O(c6,g(6)),O(g(11),c11)),O(c16,g(16))),g(4)),g(19)),g(30)),X(g(12),g(23))),N(X(g(22),g(26)))),N(X(g(25),g(29))))
 u={k:X(X(g(a),g(b)),g(c))for k,a,b,c in((2,9,20,5),(3,10,21,6),(4,11,22,7),(6,13,24,9),(7,14,25,10),(8,15,26,11),(9,16,27,12),(13,20,31,16),(20,27,6,23),(24,31,10,27),(25,0,11,28))}
 u[23]=N(X(g(9),g(26)));u[30]=X(g(5),g(16))
 for q in(N(X(O(u[2],c9),k3)),N(X(O(u[3],k3),c11)),O(u[4],c11),N(X(O(u[6],N(c9)),N(c10))),N(X(A(u[7],N(c10)),N(c11))),N(X(O(u[8],N(c11)),c16)),O(u[9],c16),O(u[13],c16),O(u[20],c6),N(X(A(u[23],c9),c10)),N(X(O(u[24],c10),c11)),O(u[25],c11),N(X(O(u[30],N(c16)),c6))):ok=A(ok,q)
 return ok
def run(sb,ti):
 sd=S.unpack("<4Q",sb[:32]if len(sb)>=32 else H.sha256(sb+EID).digest());bad=0
 ts_ok=int(b"".join(x.to_bytes(8,"little")for x in kp12([0x1F]+[0]*19+[Z]+[0]*4)[:4]).hex()=="1e415f1c5983aff2169217277d17bb538cd945a397ddec541f1ce41af2c1b74c")
 if not ts_ok:bad+=1
 blk=ts128(sd,0,ti&M,1)[:16];gc=gl=gi16=gi26=gi28=gu16=gk23=gf7=gp12=0
 for idx in R(4 if ti==0 else 1):
  w=ts128(sd,idx+1,ti&M,1)[:16];er=(w[0]&0xBFFFFDFF)|0x40000200;el=(er+0x7FFFFE00)&M
  if(er^0x80000200)!=el or(S1(er)^0x42110048)!=S1(el):bad+=1
  G[0]=0;rc=v6c(w,w[10]&0x1FFFFFFF,w[11]&0xFFF,w[12],w[13],4);gc=G[0];G[0]=0;r11=lo11(w);gl=G[0]
  if r11 not in(0,1)or rc>0x7FFF:bad+=1
  G[0]=0;y16=INC(w[0]&0xFFFF,16);gi16=G[0];G[0]=0;y26=INC(w[1]&0x3FFFFFF,26);gi26=G[0];G[0]=0;y28=INC(w[2]&0xFFFFFFF,28);gi28=G[0]
  if y16!=((w[0]+1)&0xFFFF)or y26!=((w[1]+1)&0x3FFFFFF)or y28!=((w[2]+1)&0xFFFFFFF):bad+=1
  G[0]=0;u16=ADDU16(w[3],w[4]&0xFFFF);gu16=G[0]
  if u16!=((w[3]+(w[4]&0xFFFF))&M):bad+=1
  G[0]=0
  for K in K23:
   if ADDK(w[5],K)!=((w[5]+K)&M):bad+=1
  gk23=G[0];wf=W7W if idx==0 else w[6];G[0]=0;fb=f7(wf);gf7=G[0]
  if fb!=int(((s0((wf+DW7)&M)-s0(wf))&M)==ND15):bad+=1
  G[0]=0;hm=ab=0;am=w[7]&0xFFF
  for i in R(12):bi=A((w[8]>>i)&1,(am>>i)&1);hm|=bi<<i;ab=bi if i==0 else O(ab,bi)
  ab=A(ab,1);gp12=G[0]
  if hm!=(w[8]&am)or ab!=int(hm!=0):bad+=1
 k6=sum(1 for j in R(64)for dw in[sum(B6[k]for k in R(6)if(j>>k)&1)^0]if(dw&~K6)==0 and(((dw>>4)^(dw>>23))&1)==0 and(((dw>>2)^(dw>>21))&1)==0 and(((dw>>2)^(dw>>30))&1)==0)
 if not(((s0((W7W+DW7)&M)-s0(W7W))&M)==ND15 and f7(W7W)==1):bad+=1
 return{"kat_bad":bad,"ts128_ok":ts_ok,"unpack_bits":9*sum(bin(m).count("1")for m in(0x0542E92A,0xDDEBFDBF,0xAF56C96B,0xDFFBFDFF,0xBFFFFDFF,M)),"ts_pop":sum(bin(x).count("1")for x in blk),"g_carry":gc,"g_lo11":gl,"g_i16":gi16,"g_i26":gi26,"g_i28":gi28,"g_u16":gu16,"g_k43_23":gk23,"g_f7":gf7,"g_p12":gp12,"k6_valid":k6}
pl=J.loads(sys.stdin.read())
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))}for t in pl.get("trials",[])]},separators=(",",":"))+"\n")
