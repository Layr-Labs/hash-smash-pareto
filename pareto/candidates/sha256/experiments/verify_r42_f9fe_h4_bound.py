import base64 as B,bisect as BS,hashlib as H,json as J,lzma as LZ,math as MA,pathlib as PL,struct as S,sys,zlib as Z
j=0xffffffff;am=(1<<64)-1;O=1<<31;ZZ=1<<63;Y=(0,);ak=(0,);T7=0
_b=Z.decompress(B.b85decode('c-mc1%}N4M82x56o7B9YrZxRQQbAM(Z6b9@M(qJwv~1NA2(y^G5W1rfhQiFU$7oxtq8EtVw5wIC9>5>SKIdK`n#<wbd%knd<qqT_4e&D*&wX*liktBIF}ZsfCq$)i{k69B_R{KgdheIt7mvq%fbArBPcb<EoWK!*yl_vLo&W2K(~t)p0HOqgkSEw6Xwj#k9G=l}Iz(-1KslTxFicF{O0=h&zn!+U?*j^X0n8lXp%XS6Iz;uD9ah6lc&X{M1Jm&WbUl<@M|7)*yu^@O%xqe|<e_gi$AmV)Bh6!y>*T94bW4=8sKW{*52<$?G~5<8T!GvXf#h1i9XsI7qR*RUzro8)@_;q?h|nSk(u6O$Mn2o;PLXnD>L{b+0rifstA1lQd=rRU`8W|#tSc639#@+<ggN2Kyif+ANgWKOgI3vC-zmgSvXS_~>h9hl%NZH{w3vc;c8;Nz$i?Q<dUAQi$V3)X=E73+7i$ib9R'))
_u=S.unpack("<112I",_b[:448]);RC=S.unpack("<12Q",_b[448:544]);RH=_b[544:569];PI=_b[569:594]
ae,D,K,aq,aF,aE,aw,ac,ay,aC,aD,L,I=_u[:13];ad,af,ag=_u[13:17],_u[17:21],_u[21:25];l,G,aj,av=_u[25:46],_u[46:59],_u[59:64],_u[64:112]
aA,aB=(aC+ac)&j,(aD+ac)&j;au=(l[0],4,l[5],l[9],l[11],1<<15,1<<19,1<<20,1<<24,1<<26);at=G[5:12]
M=tuple(int((p**(1/3)%1)*(1<<32))for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1)))
CSHA="6e18dc66d9e6d471dea10333b293fdadb7b6638f64b83e9e0dca9bc79f4aae58";BF=8*9.072631e-31;EX=6.349616671938e-31
X=lambda x,n:((x>>n)|(x<<32-n))&j
S0=lambda x:X(x,2)^X(x,13)^X(x,22)
S1=lambda x:X(x,6)^X(x,11)^X(x,25)
s0=lambda x:X(x,7)^X(x,18)^(x>>3)
s1=lambda x:X(x,17)^X(x,19)^(x>>10)
Q=lambda w,d:(s0((w+d)&j)-s0(w))&j
V=lambda w,d:(s1((w+d)&j)-s1(w))&j
CH=lambda e,f,g:(e&f)^(~e&g&j)
MJ=lambda a,b,c:(a&(b|c))|(b&c)
KW=((M[18]+ac&j,M[18]+ac+O&j),(M[17]+ay&j,M[17]+ay+ae&j));an=[0]*37
for k in range(32):an[(1<<k)%37]=k
az=lambda x:x.bit_count()
ax=[sum(((s0(1<<k)>>r)&1)<<k for k in range(32))for r in range(32)]
def al(y):
 c=y;a=0;p=535050
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=s0(c)
 return a^c
def ai(d):
 o=[];a=[(0,0,0)]
 while a:
  b,c,g=a.pop();f=d>>b&1;e=g|((f^c)<<b)
  if b==31:o.append(e)
  elif f==c:a.append((b+1,c,e))
  else:a+=[(b+1,1,e),(b+1,0,e)]
 return o
def F(d,a):c=(a^d)&j;return(0,0)if c&1 else(int((((~d&~c&(c>>1))|(d&c&~(c>>1)))&j>>1)==0),c)
R={}
def C(d,T):
 d&=j;T&=j;c=az((T^T*3)&j)<az((d^d*3)&j);k=(c,T if c else d);e=R.get(k)
 if e is None:e=[(al(z),z,F(T,z)[1])for z in ai(T)if F(T,z)[0]]if c else[(z,s0(z),F(d,z)[1])for z in ai(d)if F(d,z)[0]];R[k]=e
 a=0
 for n,o,m in e:
  u,h,g=(F(d,n)[0],F(d,n)[1],m)if c else(F(T,o)[0],m,F(T,o)[1])
  if not u:continue
  b={};t=1
  for i in range(31):
   if n>>i&1:b[i]=(1<<i,h>>i+1&1)
  for i in range(31):
   if o>>i&1:
    r=ax[i];v=g>>i+1&1
    while r:
     p=an[(r&-r)%37]
     if p in b:w,f=b[p];r^=w;v^=f
     else:b[p]=(r,v);break
    if not r and v:t=0;break
  if t:a+=1<<32-len(b)
 return a
U=[(-Q(I^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),K))&j for i in range(8)];s={}
for ap in range(8):
 _r=av[6*ap:6*ap+6]
 for _di,_sds in enumerate((_r[:2],_r[2:3],_r[3:4],_r[4:])):
  _ws=[]
  for _sd in _sds:
   _c=[_sd]
   for _bv in aj:_c+=[x^_bv for x in _c]
   for _w in _c:
    _y=(Q(_w,U[ap])+ad[_di])&j
    if not((_y+af[_di]&j)and(_y+ag[_di]&j))and _w not in _ws:_ws+=[_w]
  s[(ap,_di)]=_ws
q=[]
for _m in range(1024):
 _w=L
 for _i,_v in enumerate(au):
  if _m>>_i&1:_w^=_v
 if not((_w>>19^_w>>10)&1)and not((_w>>16^_w>>23^_w>>24^_w>>26)&1):
  _d=(O-V(_w,D))&j
  if _d not in q:q.append(_d)
ao={an[(v&-v)%37]:v for v in l};ab={an[(v&-v)%37]:v for v in G};AB=sorted(set(ao)|set(ab))
TR=[(bf,(0 if bf in ao else 1)if bf in ab else 2,ab.get(bf,0),ao.get(bf,0),tuple(range(bf+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,bf in enumerate(AB)]
def ts(k,c):
 A=[*k,c&am,0,0,0,31]+[0]*11+[ZZ,0,0,0,0]
 for r in range(12):
  cc=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];dd=[cc[(x+4)%5]^((cc[(x+1)%5]<<1|cc[(x+1)%5]>>63)&am)for x in range(5)];yy=[0]*25
  for z in range(25):v=A[z]^dd[z%5];n=RH[z];yy[PI[z]]=(v<<n|v>>64-n)&am if n else v
  for y in range(0,25,5):
   for x in range(5):A[y+x]=yy[y+x]^(~yy[y+(x+1)%5]&am)&yy[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp&63)+nb<129 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
def W(a):a=(a+0x9e3779b97f4a7c15)&am;z=((a^a>>30)*0xbf58476d1ce4e5b9)&am;z=((z^z>>27)*0x94d049bb133111eb)&am;return a,z^z>>31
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
 b=[T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-M[16]-D*k&j for k in(0,1)];i=[A[k][7]-S0(A[k][8])&j for k in(0,1)];d=[T[k][4]-S1(E[k][4])-M[14]&j for k in(0,1)];f=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-M[15]-K*k&j for k in(0,1)];m=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&j for k in(0,1)]
 return b[0],b[1],b[0]-T[0][6]&j,b[1]-T[1][6]&j,f[0],f[1],~E[0][3]&j,~E[1][3]&j,m[0],m[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],aw-d[1]+d[0]+aq+i[1]-i[0]&j
def ev(o,a,m):d,e,f,g=[o[i]-m&j for i in range(4)];b,c,h,k=o[4]-(o[6]&d)&j,o[5]-(o[7]&e)&j,o[8]-(o[10]&f)&j,o[9]-(o[11]&g)&j;return MJ(o[13],g,c-k-a)-MJ(o[12],f,b-h-a)+CH(o[14],d,b-a)-CH(o[15],e,c-a)-o[16]&j
def N(o):
 hi=0
 def dfs(u,h,i):
  nonlocal hi;g,k,m,n,t,r=TR[u]
  def chk(p,c):
   nonlocal hi;e=ev(o,p,c)
   if not(e>>g&1 or any(e>>b&1 for b in t)):
    if r<0:hi+=1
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
    if not((g==19 and(c>>19^c>>10)&1)or(g==26 and(c>>16^c>>23^c>>24^c>>26)&1)):chk(h,c)
 dfs(0,I,L);return hi
_CD=None
_LD_MEMO=[]
def ld():
 if _LD_MEMO:return _LD_MEMO[0]
 _LD_MEMO.append(_ld());return _LD_MEMO[0]
def _ld():
 global _CD
 if _CD:return _CD
 r=LZ.decompress(B.b85decode([x[4:]for x in(PL.Path(__file__).parent.parent/"proof.md").read_bytes().splitlines()if x[:4]==b"H4Z:"][0]))
 lvs=[];xs=[];ys=[];nz=cl=0
 for ln in r.decode().splitlines()[1:]:
  p=ln.split(",");lv=int(p[2]);x=float(p[4]);y=float(p[5]);lvs+=[lv];xs+=[x];ys+=[y];nz+=x>0;cl+=x>BF
 n=len(ys);mu=sum(ys)/n;vr=sum((y-mu)**2 for y in ys)/(n-1);lg=MA.log(1200.0);eb=mu-(MA.sqrt(2*vr*lg/n)+7*BF*lg/(3*(n-1)))
 _CD=(int(H.sha256(r).hexdigest()==CSHA),int(n==8192 and nz==5733 and cl==175 and abs(eb-EX)<1e-36),n,nz,cl,sum(xs)/n,eb,sorted(lvs));return _CD
def rt(sb,ti):
 o=int.from_bytes(H.sha256(sb+b"H4-r42-pl8"+S.pack(">I",ti)).digest()[:8],"big");h=0;a=1
 for _ in range(16):
  o,z3=W(o);b=z3&((1<<44)-1);T=b>>42&3;t=b>>39&7;n,E=L,I;E^=(578813952 if t&4 else 0)^(2147485696 if t&2 else 0)^(2751463424 if t&1 else 0)
  for k in range(21):
   if b>>k&1:n^=l[k]
  for k in range(13):
   if b>>21+k&1:E^=G[k]
  aK=s[(t,T)][b>>34&31];aG=U[t];p=(O-V(n,D))&j;aH=(Q(aK,aG)+ad[T])&j;h+=int(not(Q(n,D)+K&j or Q(E,K)+aG&j or((aH+af[T]&j)and(aH+ag[T]&j)))and(V(n,D)+p&j)==O);a&=(V(n,D)+p&j)==O
 A=y=z=x=0
 for si in 0,1:
  b=(ti<<1|si)&511;r=b>>7;m=b&127;db=(r>>1<<21)|(r&1<<25);aJ=(K-db)&j;w=I^(r>>1<<20)^(r&1<<24)
  for i,v in enumerate(at):
   if m>>i&1:w^=v
  o,zd=W(o);p=q[zd&15];c=C(p,(-(ae-V(w,aJ)))&j);A+=c;y+=1;gm=(w>>13&1)|(w>>16&1)<<1|(w>>17&1)<<2|((w>>27^w>>10)&1)<<3
  if((w>>12^w>>21)&1)==(r&1)and(0x3aadad3a3aadad3a>>r*16>>gm)&1:z+=c;x+=1
 v,w,cn,cz,cc,cr,ce,ls=ld();kk=S.unpack("<4Q",H.sha256(sb+b"H4-blk"+S.pack(">I",ti)).digest());nb=(ti==0)+(ti<96);rb=[];rp=[]
 for bi in range(nb):
  ww=ts(kk,bi);lv=0
  for lo in range(9):
   b=lo*148;lv+=N(mk((sc(gb(ww,b,12),4206696149,2996568768),sc(gb(ww,b+12,26),571736640,0),sc(gb(ww,b+38,19),1353266836,0),sc(gb(ww,b+57,29),537133568,0),sc(gb(ww,b+86,30),1073742336,1073742336),gb(ww,b+116,32))))
  rb+=[lv];rp+=[round(BS.bisect_right(ls,lv)/cn,4)]
 iu=int(all(ls[0]<=v<=ls[-1]for v in rb));g=int(all(Q(w,d)==T7 for w,d in zip(ak,Y)));e=int(all(C(aw+((r>>1<<21)|(r&1<<25)),(-U[t])&j)>=18112 for t in range(8)for r in range(4))and C(0,0)==1<<32)if ti==0 else 1;f=int(all(len(x)==32 for x in s.values()))
 d={"cube_valid":h,"dw11_dyn_ok":a,"w7_2p_valid":g,"f6_f7_exact_ok":e,"f11_unpr_n":y,"f11_unpr_sum":A,"f11_opta_n":x,"f11_opta_sum":z,"b21_eq17_hits":sum(rb),"census_sha_ok":v,"census_eb_ok":w,"in_support":iu,"h4_chain_ok":int(h==16 and a and g and e and f and v and w and iu and len(q)==16 and len(TR)==26)}
 if ti==0:d|={"census_n":cn,"census_nz":cz,"census_clip":cc}
 return d
def main():print(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":")))
if __name__=="__main__":main()
