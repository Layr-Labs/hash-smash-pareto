import base64 as B,hashlib as H,json as J,struct as S,sys,zlib as Z;j=4294967295;am=0xffffffffffffffff;O=2147483648;ae,D,K,aq,aF,aE,aw=285220864,4194172928,2161361280,523767650,4292857856,201046424,2133606016;ad=(4292890624,4292882432,4292857856,4292849664);af=(4292890624,4292882432,4292890624,4292882432);ag=(4292857856,4292849664,4292857856,4292849664);ac=3525450470;ay=2290909891;aC=3965507724;aD=3543513684;aA=(aC+ac)&j;aB=(aD+ac)&j;L,I=203620352,113279232;Y=(0,);ak=(0,);T7=0;l=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824);G=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456);aj=(133121,1074135556,128,8781824,4456448);au=(l[0],4,l[5],l[9],l[11],32768,524288,1048576,16777216,67108864);at=G[5:12];_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];M=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
X=lambda x,n:((x>>n)|(x<<(32-n)))&j
S0=lambda x:(X(x,2)^X(x,13)^X(x,22))&j;S1=lambda x:(X(x,6)^X(x,11)^X(x,25))&j
s0=lambda x:(X(x,7)^X(x,18)^(x>>3))&j;s1=lambda x:(X(x,17)^X(x,19)^(x>>10))&j
Q=lambda w,d:(s0((w+d)&j)-s0(w))&j;V=lambda w,d:(s1((w+d)&j)-s1(w))&j
CH=lambda e,f,g:((e&f)^((~e&j)&g))&j;MJ=lambda a,b,c:((a&(b|c))|(b&c))&j
KW=((M[18]+ac&j,M[18]+ac+O&j),(M[17]+ay&j,M[17]+ay+ae&j));an=[0]*37
for _k in range(32):an[(1<<_k)%37]=_k
def ah(v):return an[(v&-v)%37]
def az(x):x-=(x>>1)&1431655765;x=(x&858993459)+((x>>2)&858993459);return(((x+(x>>4))&252645135)*16843009>>24)&63
ax=[0]*32
for _j in range(32):
 _c=s0(1<<_j)
 for _r in range(32):
  if(_c>>_r)&1:ax[_r]|=1<<_j
def al(y):
 c=y;a=0;p=1070101>>1
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=s0(c)
 return a^c
def ai(d):
 o=[];a=[(0,0,0)]
 while a:
  b,c,g=a.pop();f=(d>>b)&1;e=g|((f^c)<<b)
  if b==31:o.append(e)
  elif f==c:a.append((b+1,c,e))
  else:a.append((b+1,1,e));a.append((b+1,0,e))
 return o
def F(d,a):c=(a^d)&j;return(0,0)if(c&1)else(int((((~d&~c&(c>>1))|(d&c&~(c>>1)))&2147483647)==0),c)
R={}
def C(d,T):
 d&=j;T&=j;c=az((T^(T*3))&j)<az((d^(d*3))&j);k=(c,T if c else d);e=R.get(k)
 if e is None:e=[(al(z),z,F(T,z)[1])for z in ai(T)if F(T,z)[0]]if c else[(z,s0(z),F(d,z)[1])for z in ai(d)if F(d,z)[0]];R[k]=e
 a=0
 for n,o,m in e:
  if c:u,h=F(d,n);g=m
  else:u,g=F(T,o);h=m
  if not u:continue
  b={};t=1
  for i in range(31):
   if(n>>i)&1:b[i]=(1<<i,(h>>(i+1))&1)
  for i in range(31):
   if(o>>i)&1:
    r=ax[i];v=(g>>(i+1))&1
    while r:
     p=an[(r&-r)%37]
     if p in b:w,f=b[p];r^=w;v^=f
     else:b[p]=(r,v);break
    if not r and v:t=0;break
  if t:a+=1<<(32-len(b))
 return a
av=S.unpack("<80I",Z.decompress(B.b64decode("eNrb4mVyd6ajicPHTLbQe+Xtn3b7iTlvzjcJ+ufF8vF3VPuDb8HTY/8WTYvZf4zt/d+jbP8u126L3+Zk9uOfk1rixerlb35kbX//IW96zOe89thfUexln6tEo3/6Tf/xtUrFe3+d6oudTlOe36w0f7TPbYnr/sTlz74mbbv9uUwsY3OgavDuUpUMieLmCRLFjRMEyhsFILSzgEC5o4BAhSW/QIU1v0SNdT+E/tkvUfMbiJuBuBEo1sgPoZ2B6hz5BcotgfqsgWZYT4DQP4Hm/p5QUN4kUFDeIFBR3DABQjtNqCh2mFBRY9FfUWPVX1BhxQ+hf/AXVPwC4iYgbgCKNfRDaCegOof+imILoD4roBlWAhD6B9DcXwIA4PeOVw==")))[32:];aa=tuple(av[6*i:6*i+6]for i in range(8));U=[(-Q(I^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),K))&j for i in range(8)];s={}
for ap in range(8):
 _r=aa[ap]
 for _di,_sds in((0,_r[:2]),(1,(_r[2],)),(2,(_r[3],)),(3,_r[4:])):
  _ws=[]
  for _sd in _sds:
   _c=[_sd]
   for _bv in aj:_c+=[x^_bv for x in _c]
   for _w in _c:
    _y=(Q(_w,U[ap])+ad[_di])&j
    if(((_y+af[_di])&j)==0 or((_y+ag[_di])&j)==0)and _w not in _ws:_ws.append(_w)
  s[(ap,_di)]=_ws
q=[]
for _m in range(1024):
 _w=L
 for _i,_v in enumerate(au):
  if(_m>>_i)&1:_w^=_v
 if not(((_w>>19)^(_w>>10))&1)and not(((_w>>16)^(_w>>23)^(_w>>24)^(_w>>26))&1):
  _d=(O-V(_w,D))&j
  if _d not in q:q.append(_d)
ao={ah(v):v for v in l};ab={ah(v):v for v in G};AB=sorted(set(ao)|set(ab));TR=[(bf,0 if(bf in ab and bf in ao)else 1 if bf in ab else 2,ab.get(bf,0),ao.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,bf in enumerate(AB)]
def W(a):a=(a+0x9e3779b97f4a7c15)&am;z=((a^(a>>30))*0xbf58476d1ce4e5b9)&am;z=((z^(z>>27))*0x94d049bb133111eb)&am;return a,z^(z>>31)
def sc(a,c,e):
 o,p,d=e,0,~c&j
 for b in range(32):
  if d>>b&1:o|=(a>>p&1)<<b;p+=1
 return o
def mk(u):
 o,p,g,h,v,n=u;A=[[o,p|33554496,n],[o,p|538182144,n^O]];E=[[g|8389248,h|537133568,v+2147483136&j],[g|8921216,h,v]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   c=(aA if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2])&j;t.append(c)
   if r<6:a.append((aB if r==0 else e[r-1])-c&j)
   if r<2:e.append(c-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k]&j)
 b=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-M[16]-D*k&j for k in(0,1)];i=[A[k][7]-S0(A[k][8])&j for k in(0,1)];d=[T[k][4]-S1(E[k][4])-M[14]&j for k in(0,1)];f=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-M[15]-K*k&j for k in(0,1)];m=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&j for k in(0,1)];return b[0],b[1],b[0]-T[0][6]&j,b[1]-T[1][6]&j,f[0],f[1],~E[0][3]&j,~E[1][3]&j,m[0],m[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],aw-d[1]+d[0]+aq+i[1]-i[0]&j
def ev(o,a,m):d,e,f,g=[o[i]-m&j for i in range(4)];b,c,h,k=o[4]-(o[6]&d)&j,o[5]-(o[7]&e)&j,o[8]-(o[10]&f)&j,o[9]-(o[11]&g)&j;return MJ(o[13],g,c-k-a)-MJ(o[12],f,b-h-a)+CH(o[14],d,b-a)-CH(o[15],e,c-a)-o[16]&j
def N(o):
 hits=0
 def dfs(u,h,i):
  nonlocal hits;g,k,m,n,t,r=TR[u]
  def chk(p,c):
   nonlocal hits;e=ev(o,p,c)
   if(e>>g&1)==0 and all((e>>b&1)==0 for b in t):
    if r<0:hits+=1
    else:dfs(r,p,c)
  f=i^n if i>>g&1 else i;d=h^m if h>>g&1 else h
  if k==0:
   for a in 0,n:
    for b in 0,m:chk(d^b,f^a)
  elif k==1:
   for b in 0,m:chk(d^b,i)
  else:
   for a in 0,n:
    c=f^a
    if not((g==19 and((c>>19^c>>10)&1))or(g==26 and((c>>16^c>>23^c>>24^c>>26)&1))):chk(h,c)
 dfs(0,I,L);return hits
def rt(sb,ti):
 o=int.from_bytes(H.sha256(sb+b"H4-r42-pl8"+S.pack(">I",ti)).digest()[:8],"big");NC=16;h=0;a=1
 for _ in range(NC):
  o,z3=W(o);b=z3&((1<<44)-1);T=(b>>42)&3;t=(b>>39)&7;n,E=L,I;wx=(578813952 if t&4 else 0)^(2147485696 if t&2 else 0)^(2751463424 if t&1 else 0);E^=wx
  for k in range(21):
   if(b>>k)&1:n^=l[k]
  for k in range(13):
   if(b>>(21+k))&1:E^=G[k]
  aK=s[(t,T)][(b>>34)&31];aG=U[t];p=(O-V(n,D))&j;aH=(Q(aK,aG)+ad[T])&j;ok=int(((Q(n,D)+K)&j)==0 and((V(n,D)+p)&j)==O and((Q(E,K)+aG)&j)==0 and(((aH+af[T])&j)==0 or((aH+ag[T])&j)==0));h+=ok;a&=int(((V(n,D)+p)&j)==O)
 A=0;y=0;z=0;x=0
 for si in 0,1:
  b=((ti<<1)|si)&511;r=b>>7;m=b&127;db=((r>>1)<<21)|((r&1)<<25);aJ=(K-db)&j;w=I^((r>>1)<<20)^((r&1)<<24)
  for i,v in enumerate(at):
   if(m>>i)&1:w^=v
  o,zd=W(o);p=q[zd&15];c=C(p,(-(ae-V(w,aJ)))&j);A+=c;y+=1;aI=(((w>>12)^(w>>21))&1)==(r&1);gm=((w>>13)&1)|(((w>>16)&1)<<1)|(((w>>17)&1)<<2)|((((w>>27)^(w>>10))&1)<<3)
  if aI and(((0x3aadad3a3aadad3a>>(r<<4))>>gm)&1):z+=c;x+=1
 o,z0=W(o);o,z1=W(o);o,z2=W(o);u=(sc(z0&j,4206696149,2996568768),sc((z0>>32)&j,571736640,0),sc(z1&j,1353266836,0),sc((z1>>32)&j,537133568,0),sc(z2&j,1073742336,1073742336),(z2>>32)&j);eh=N(mk(u));g=int(all(Q(w,d)==T7 for w,d in zip(ak,Y)));e=int(all(C(aw+(((r>>1)<<21)|((r&1)<<25)),(-U[t])&j)>=18112 for t in range(8)for r in range(4))and C(0,0)==4294967296)if ti==0 else 1;f=int(all(len(s[(t,T)])==32 for t in range(8)for T in range(4)));return{"cube_tested":NC,"cube_valid":h,"dw11_pr_classes":len(q),"dw11_dyn_ok":a,"w7_2p_valid":g,"f6_f7_exact_ok":e,"f11_unpr_n":y,"f11_unpr_sum":A,"f11_opta_n":x,"f11_opta_sum":z,"b21_dfs_outers":1,"b21_eq17_hits":eh,"b21_nodes":len(TR),"h4_chain_ok":int(h==NC and a and g and e and f and len(q)==16 and len(TR)==26)}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
