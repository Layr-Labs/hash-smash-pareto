import hashlib as H,json as J,math as M,struct as S,sys;_b=list;_a=range;_d=round;W=0xFFFFFFFF;Q=(1<<64)-1;P=[p for p in _a(2,205)if all(p%d for d in _a(2,p))];IV=[int((p**.5%1)*(1<<32))for p in P[:8]];K=[int((p**(1/3)%1)*(1<<32))for p in P[:46]];R=lambda x,n:((x>>n)|(x<<(32-n)))&W;L6=lambda x,n:((x<<n)|(x>>(64-n)))&Q;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);C=lambda e,f,g:(e&f)^((~e&W)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
RC=(0x000000008000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x000000000000800a,0x800000008000000a,0x8000000080008081,0x8000000000008080,0x0000000080000001,0x8000000080008008)
RO=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
def kp12(A):
 for rc in RC:
  c=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in _a(5)]
  for x in _a(5):
   d=c[(x+4)%5]^L6(c[(x+1)%5],1)
   for y in _a(0,25,5):A[x+y]^=d
  B=[0]*25
  for x in _a(5):
   for y in _a(5):B[y+5*((2*x+3*y)%5)]=L6(A[x+5*y],RO[x+5*y])
  for y in _a(0,25,5):
   for x in _a(5):A[x+y]=B[x+y]^((~B[(x+1)%5+y]&Q)&B[(x+2)%5+y])
  A[0]^=rc
 return A
def ts9(s,c0,c1,c2,c3,dm):
 A=[s[0],s[1],s[2],s[3],c0,c1,c2,c3,(dm&255)|(0x1F<<8)]+[0]*16;A[20]^=1<<63;o=kp12(A)[:21];x=0
 for i in _a(21):x|=o[i]<<(64*i)
 return x
def _e(k):
 V=_b(k)
 for t in _a(16,46):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
 a,b,c,d,e,f,g,h=IV
 for r in _a(46):j=(h+S1(e)+C(e,f,g)+K[r]+V[r])&W;l=(S0(a)+MJ(a,b,c))&W;h,g,f,e,d,c,b,a=g,f,e,(d+j)&W,c,b,a,(j+l)&W
 return tuple((IV[i]+x)&W for i,x in enumerate((a,b,c,d,e,f,g,h)))
def _c(a,v):
 for b in _a(32):a[b]+=(v>>b)&1
def run(N,D):
 k=N[:32]if len(N)>=32 else H.sha256(N).digest();s=S.unpack("<4Q",k);c=_b(S.unpack("<8I",k))
 ns,sp,nw,sw=(16,29,64,64)if D==0 else(2,2,2,16);T=[0]*32;p1=[0]*32;l=set();A=g=0
 for si in _a(ns):
  G=None
  for j in _a(sp):
   x=ts9(s,(si<<16)|j,D,0,0,1)
   for u in _a(9):
    ch=(x>>(148*u));v=ch&W;v2=(ch>>32)&W;l.add((v,v2));A+=1;_c(T,v)
    if G is not None:g+=1;_c(p1,v^G)
    G=v
 U=[0]*32;p2=[0]*32;n=set();z=256;a=None;e=f=B=h=0
 for wi in _a(nw):
  V=c+[wi,0,0,D,0,0,0,0];k0={};m0={};q=None
  for j in _a(sw):
   V[15]=j;y=_e(V);n.add(y);v=(y[1]-IV[1])&W;B+=1;_c(U,v)
   if j==0:
    if a is not None:z=min(z,sum(bin(y[i]^a[i]).count("1")for i in _a(8)))
    a=y
   if q is not None:h+=1;_c(p2,v^q)
   q=v;u=v&65535;v2=v&(W>>8);t=k0.get(u,0);e+=t;k0[u]=t+1;t=m0.get(v2,0);f+=t;m0[v2]=t+1
 F=max(max(abs(x/A-.5)for x in T),max(abs(x/B-.5)for x in U));Z=max(max(abs(x/g-.5)for x in p1),max(abs(x/h-.5)for x in p2));E=_d(-M.log2(max(1e-9,1-2*max(F,Z))),4);rm=_d(2.5000-E,4);X=int(len(l)==A and len(n)==B);ok=int(X and z>0 and(E<=.16 and rm>.50 if D==0 else F<=.48));return{"n_p1":A,"n_p2":B,"ctr_distinct_ok":X,"cross_win_hd_min":z,"max_bit_dev":_d(F,5),"max_pair_dev":_d(Z,5),"col16":e,"col24":f,"bal_eps_b":E,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(t["seed"]),int(t["trial"]))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":"))+"\n")
