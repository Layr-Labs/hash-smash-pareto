import hashlib as H,json as J,struct as S,sys
j=4294967295;M64=0xffffffffffffffff;U=2147483648
DW17,D,K,DW14,DW13,DW12,DW6=285220864,4194172928,2160870016,523767650,4292857856,201046424,2125184640
W18=3525450470;W17=2290909891;RCA=3965507724;RCE=3543513684;A18=(RCA+W18)&j;E18=(RCE+W18)&j
N,I=3430354585,1078214832
W14T=(2420339480,268007440,2403564568,284784400,272791408,2415426680,256014448,2432201592)
DW7_PS=(67108864,4227858432);W7_WS=(171873498,233766553);T7=8912640
l=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824)
G=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456)
B5_14=(133121,1074135556,128,8781824,4456448)
VS16=(l[0],4,l[5],l[9],l[11],32768,524288,1048576,16777216,67108864)
VS15=G[5:12]
IMG13=(4292857856,4292890624)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
O=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&j
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&j;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&j
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&j;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&j
Z=lambda w,d:(s0((w+d)&j)-s0(w))&j;aa=lambda w,d:(s1((w+d)&j)-s1(w))&j
CH=lambda e,f,g:((e&f)^((~e&j)&g))&j;MJ=lambda a,b,c:((a&(b|c))|(b&c))&j
KW=((O[18]+W18&j,O[18]+W18+U&j),(O[17]+W17&j,O[17]+W17+DW17&j))
P37=[0]*37
for _k in range(32):P37[(1<<_k)%37]=_k
def _ctz(v):return P37[(v&-v)%37]
def _pc(x):
 x-=(x>>1)&1431655765;x=(x&858993459)+((x>>2)&858993459);return(((x+(x>>4))&252645135)*16843009>>24)&63
RS0=[0]*32
for _j in range(32):
 _c=s0(1<<_j)
 for _r in range(32):
  if(_c>>_r)&1:RS0[_r]|=1<<_j
def s0inv(y):
 c=y;a=0;p=1070101>>1
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=s0(c)
 return a^c
def _exd(d):
 o=[];C=[(0,0,0)]
 while C:
  b,c,g=C.pop();tb=(d>>b)&1;ng=g|((tb^c)<<b)
  if b==31:o.append(ng)
  elif tb==c:C.append((b+1,c,ng))
  else:C.append((b+1,1,ng));C.append((b+1,0,ng))
 return o
def F(d,dx):
 c=(dx^d)&j
 return(0,0)if(c&1)else(int((((~d&~c&(c>>1))|(d&c&~(c>>1)))&2147483647)==0),c)
W={}
def B(d,T):
 d&=j;T&=j;bt=_pc((T^(T*3))&j)<_pc((d^(d*3))&j);k=(bt,T if bt else d)
 zs=W.get(k)
 if zs is None:
  zs=[(s0inv(z),z,F(T,z)[1])for z in _exd(T)if F(T,z)[0]]if bt else[(z,s0(z),F(d,z)[1])for z in _exd(d)if F(d,z)[0]]
  W[k]=zs
 tot=0
 for dx,g0,cx in zs:
  if bt:ok,cd=F(d,dx);c0=cx
  else:ok,c0=F(T,g0);cd=cx
  if not ok:continue
  pv={};gd=1
  for i in range(31):
   if(dx>>i)&1:pv[i]=(1<<i,(cd>>(i+1))&1)
  for i in range(31):
   if(g0>>i)&1:
    r=RS0[i];v=(c0>>(i+1))&1
    while r:
     p=P37[(r&-r)%37]
     if p in pv:pr,pv2=pv[p];r^=pr;v^=pv2
     else:pv[p]=(r,v);break
    if not r and v:gd=0;break
  if gd:tot+=1<<(32-len(pv))
 return tot
q=[]
for _m in range(1024):
 _w=N
 for _i,_v in enumerate(VS16):
  if(_m>>_i)&1:_w^=_v
 if not(((_w>>19)^(_w>>10))&1)and not(((_w>>16)^(_w>>23)^(_w>>24)^(_w>>26))&1):
  _d=(U-aa(_w,D))&j
  if _d not in q:q.append(_d)
V16={_ctz(v):v for v in l};V15={_ctz(v):v for v in G};AB=sorted(set(V16)|set(V15))
TR=[(L,0 if(L in V15 and L in V16)else 1 if L in V15 else 2,V15.get(L,0),V16.get(L,0),tuple(range(L+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,L in enumerate(AB)]
def ab(C):
 C=(C+0x9e3779b97f4a7c15)&M64;z=((C^(C>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64
 return C,z^(z>>31)
def sc(raw,fm,fv):
 o,p,fr=fv,0,~fm&j
 for b in range(32):
  if fr>>b&1:o|=(raw>>p&1)<<b;p+=1
 return o
def mk(u):
 a7,db,g,h,e5,a5=u
 A=[[a7,db|33554496,a5],[a7,db|538182144,a5^U]];E=[[g|8389248,h|537133568,e5+2147483136&j],[g|8921216,h,e5]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   tr=(A18 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&j;t.append(tr)
   if r<6:a.append((E18 if r==0 else e[r-1])-tr&j)
   if r<2:e.append(tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&j)
 cE=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-O[16]-D*k&j for k in(0,1)]
 T2=[A[k][7]-S0(A[k][8])&j for k in(0,1)];C2=[T[k][4]-S1(E[k][4])-O[14]&j for k in(0,1)]
 E3=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-O[15]-K*k&j for k in(0,1)]
 T3=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&j for k in(0,1)]
 return cE[0],cE[1],cE[0]-T[0][6]&j,cE[1]-T[1][6]&j,E3[0],E3[1],~E[0][3]&j,~E[1][3]&j,T3[0],T3[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],DW6-C2[1]+C2[0]+DW14+T2[1]-T2[0]&j
def ev(o,V,w6):
 xL,xR,yL,yR=[o[i]-w6&j for i in range(4)];bL,bR,tL,tR=o[4]-(o[6]&xL)&j,o[5]-(o[7]&xR)&j,o[8]-(o[10]&yL)&j,o[9]-(o[11]&yR)&j
 return MJ(o[13],yR,bR-tR-V)-MJ(o[12],yL,bL-tL-V)+CH(o[14],xL,bL-V)-CH(o[15],xR,bR-V)-o[16]&j
def R(o):
 hits=0
 def go(c5,M,ex,nx):
  nonlocal hits;e=ev(o,c5,M)
  for b in ex:
   if e>>b&1:return
  if nx<0:hits+=1
  else:dfs(nx,c5,M)
 def dfs(ni,V,w6):
  L,k,v5,v6,ex,nx=TR[ni]
  if k==0:
   M=w6^v6 if(w6>>L&1)else w6;c50=V^v5 if(V>>L&1)else V
   for _ in 0,1:
    c5=c50
    for _ in 0,1:
     if(ev(o,c5,M)>>L&1)==0:go(c5,M,ex,nx)
     c5^=v5
    M^=v6
  elif k==1:
   c5=V^v5 if(V>>L&1)else V
   for _ in 0,1:
    if(ev(o,c5,w6)>>L&1)==0:go(c5,w6,ex,nx)
    c5^=v5
  else:
   M=w6^v6 if(w6>>L&1)else w6
   for _ in 0,1:
    pr=(L==19 and(((M>>19)^(M>>10))&1))or(L==26 and(((M>>16)^(M>>23)^(M>>24)^(M>>26))&1))
    if not pr and(ev(o,V,M)>>L&1)==0:go(V,M,ex,nx)
    M^=v6
 dfs(0,I,N);return hits
def rt(sb,ti):
 C=int.from_bytes(H.sha256(sb+b"H4-r42-t8"+S.pack(">I",ti)).digest()[:8],"big")
 nc=16;Y=0;s=1
 for _ in range(nc):
  C,z3=ab(C);P=z3&((1<<42)-1);fi=(P>>39)&7;ac,w15,w14=N,I,W14T[fi]
  wx=(578813952 if fi&4 else 0)^(2147485696 if fi&2 else 0)^(2751463424 if fi&1 else 0);w15^=wx
  for k in range(21):
   if(P>>k)&1:ac^=l[k]
  for k in range(13):
   if(P>>(21+k))&1:w15^=G[k]
  for k in range(5):
   if(P>>(34+k))&1:w14^=B5_14[k]
  d14=(-Z(I^wx,K))&j;d11=(U-aa(ac,D))&j
  ok=int(((Z(ac,D)+K)&j)==0 and((aa(ac,D)+d11)&j)==U and((Z(w15,K)+d14)&j)==0 and((-(Z(w14,d14)+DW13))&j)in IMG13)
  Y+=ok;s&=int(((aa(ac,D)+d11)&j)==U)
 s_un=0;n_un=0;s_op=0;n_op=0
 for si in 0,1:
  P=((ti<<1)|si)&511;bi=P>>7;m=P&127;db=((bi>>1)<<21)|((bi&1)<<25);d15=(K-db)&j;w=I^((bi>>1)<<20)^((bi&1)<<24)
  for i,v in enumerate(VS15):
   if(m>>i)&1:w^=v
  C,zd=ab(C);d11=q[zd&15];c=B(d11,(-(DW17-aa(w,d15)))&j);s_un+=c;n_un+=1
  b21=(((w>>12)^(w>>21)^1)&1)==(bi&1);gm=((w>>13)&1)|(((w>>16)&1)<<1)|(((w>>17)&1)<<2)|((((w>>27)^(w>>10))&1)<<3)
  if b21 and(((0x5cb5b55c5cf5b55c>>(bi<<4))>>gm)&1):s_op+=c;n_op+=1
 C,z0=ab(C);C,z1=ab(C);C,z2=ab(C)
 u=(sc(z0&j,4206696149,2996568768),sc((z0>>32)&j,571736640,0),sc(z1&j,1353266836,0),sc((z1>>32)&j,537133568,0),sc(z2&j,1073742336,1073742336),(z2>>32)&j)
 eh=R(mk(u));X=int(all(Z(w,d)==T7 for w,d in zip(W7_WS,DW7_PS)))
 Q=int(B(DW6,(-DW14)&j)==18112 and B(67108864,T7)==286343168)if ti==0 else 1
 return{"cube_tested":nc,"cube_valid":Y,"dw11_pr_classes":len(q),"dw11_dyn_ok":s,"w7_2p_valid":X,"f6_f7_exact_ok":Q,"f11_unpr_n":n_un,"f11_unpr_sum":s_un,"f11_opta_n":n_op,"f11_opta_sum":s_op,"b21_dfs_outers":1,"b21_eq17_hits":eh,"b21_nodes":len(TR),"h4_chain_ok":int(Y==nc and s and X and Q and len(q)==16 and len(TR)==26)}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
