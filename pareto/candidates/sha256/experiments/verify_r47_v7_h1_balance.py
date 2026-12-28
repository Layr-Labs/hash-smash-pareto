import hashlib as H,json as J,math as M,struct as S,sys;_b=list;_a=range;_d=round;W=0xFFFFFFFF;P=[p for p in _a(2,312)if all(p%d for d in _a(2,p))];IV=[int((p**.5%1)*(1<<32))for p in P[:8]];K64=[int((p**(1/3)%1)*(1<<32))for p in P[:64]];R=lambda x,n:((x>>n)|(x<<(32-n)))&W;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);C=lambda e,f,g:(e&f)^((~e&W)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def _e(k,nr):
 V=_b(k)
 for t in _a(16,nr):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
 a,b,c,d,e,f,g,h=IV
 for r in _a(nr):j=(h+S1(e)+C(e,f,g)+K64[r]+V[r])&W;l=(S0(a)+MJ(a,b,c))&W;h,g,f,e,d,c,b,a=g,f,e,(d+j)&W,c,b,a,(j+l)&W
 return tuple((IV[i]+x)&W for i,x in enumerate((a,b,c,d,e,f,g,h)))
def _c(a,v):
 for b in _a(32):a[b]+=(v>>b)&1
def run(N,D):
 k=N[:32]if len(N)>=32 else H.sha256(N).digest();c=_b(S.unpack("<8I",k))
 ns,sp,nw,sw=(16,64,64,64)if D==0 else(2,8,2,16);T=[0]*32;p1=[0]*32;l=set();A=g=0
 for si in _a(ns):
  G=None
  for j in _a(sp):
   y=_e(c+[((si<<16)|j)+1,0,D,0,0,0,0,0],64);v=y[0];l.add((y[0],y[1]));A+=1;_c(T,v)
   if G is not None:g+=1;_c(p1,v^G)
   G=v
 U=[0]*32;p2=[0]*32;n=set();z=256;a=None;e=f=B=h=0
 for wi in _a(nw):
  V=c+[wi,0,0,D,0,0,0,0];k0={};m0={};q=None
  for j in _a(sw):
   V[15]=j;y=_e(V,47);n.add(y);v=(y[1]-IV[1])&W;B+=1;_c(U,v)
   if j==0:
    if a is not None:z=min(z,sum(bin(y[i]^a[i]).count("1")for i in _a(8)))
    a=y
   if q is not None:h+=1;_c(p2,v^q)
   q=v;u=v&65535;v2=v&(W>>8);t=k0.get(u,0);e+=t;k0[u]=t+1;t=m0.get(v2,0);f+=t;m0[v2]=t+1
 F=max(max(abs(x/A-.5)for x in T),max(abs(x/B-.5)for x in U));Z=max(max(abs(x/g-.5)for x in p1),max(abs(x/h-.5)for x in p2));E=_d(-M.log2(max(1e-9,1-2*max(F,Z))),4);rm=_d(2.5000-E,4);X=int(len(l)==A and len(n)==B);ok=int(X and z>0 and(E<=.16 and rm>.50 if D==0 else F<=.48));return{"n_p1":A,"n_p2":B,"ctr_distinct_ok":X,"cross_win_hd_min":z,"max_bit_dev":_d(F,5),"max_pair_dev":_d(Z,5),"col16":e,"col24":f,"bal_eps_b":E,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(t["seed"]),int(t["trial"]))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":"))+"\n")
