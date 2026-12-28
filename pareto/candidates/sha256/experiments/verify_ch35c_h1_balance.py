import hashlib as H,json as J,math as M,struct as S,sys;_b=list;_a=range;_d=round;W=0xFFFFFFFF;P=[p for p in _a(2,175)if all(p%d for d in _a(2,p))];IV=[int((p**.5%1)*(1<<32))for p in P[:8]];K=[int((p**(1/3)%1)*(1<<32))for p in P[:40]];R=lambda x,n:((x>>n)|(x<<(32-n)))&W;L=lambda x,n:((x<<n)|(x>>(32-n)))&W;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);C=lambda e,f,g:(e&f)^((~e&W)&g);Q=lambda a,b,c:(a&(b|c))|(b&c);BR=lambda x:int(f"{x:032b}"[::-1],2);TP=lambda h,l,q:((l>>(31-(q&31)))|(h<<((q&31)+1)))&W
def cc(f,e):
 x=_b(S.unpack("<4I",b"expand 32-byte k"))+_b(f)+_b(e);s=_b(x)
 for _ in _a(10):
  for a,b,c,d in((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)):x[a]=(x[a]+x[b])&W;x[d]=L(x[d]^x[a],16);x[c]=(x[c]+x[d])&W;x[b]=L(x[b]^x[c],12);x[a]=(x[a]+x[b])&W;x[d]=L(x[d]^x[a],8);x[c]=(x[c]+x[d])&W;x[b]=L(x[b]^x[c],7)
 return[(x[i]+s[i])&W for i in _a(16)]
def ks(j):n,a,d,o,b,e,p,f,c,g,h,i=j;k,l,m=TP(a,d,65)^TP(a,d,92),TP(b,e,68)^TP(b,e,83),TP(f,c,65)^TP(c,g,110)^h[0];j[:]=[m^(TP(c,g,108)&TP(c,g,109))^TP(a,d,68),n,a,k^(TP(a,d,90)&TP(a,d,91))^TP(b,e,77)^i[0],o,b,l^(TP(b,e,81)&TP(b,e,82))^TP(f,c,86),p,f,c,h[1:]+h[:1],i[1:]+i[:1]];return k^l^m
def _e(k):
 V=_b(k)
 for t in _a(16,40):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
 a,b,c,d,e,f,g,h=IV
 for r in _a(40):j=(h+S1(e)+C(e,f,g)+K[r]+V[r])&W;l=(S0(a)+Q(a,b,c))&W;h,g,f,e,d,c,b,a=g,f,e,(d+j)&W,c,b,a,(j+l)&W
 return tuple((IV[i]+x)&W for i,x in enumerate((a,b,c,d,e,f,g,h)))
def _c(a,v):
 for b in _a(32):a[b]+=(v>>b)&1
def run(N,D):
 c=_b(S.unpack("<8I",N[:32]if len(N)>=32 else H.sha256(N).digest()));ns,sp,nw,sw=(16,256,64,64)if D==0 else(2,8,2,16);T=[0]*32;p1=[0]*32;l=set();A=g=0
 for si in _a(ns):
  o=cc(c,(si,0,0,D&(W>>1)));Y,vw=o[:4],o[4:8];I,d=[BR(w)for w in Y],[BR(w)for w in vw];O=[I[0],I[1],I[2]&(W-7),d[0],d[1],d[2]&(W-4095),((d[2]<<20)|(d[3]>>12))&W,((d[3]<<20)|1048575)&W,W,0xFFFC0000,_b(Y),_b(vw)]
  for _ in _a(36):ks(O)
  G=None
  for _ in _a(sp):
   v=ks(O);l.add((v,ks(O)));A+=1;_c(T,v)
   if G is not None:g+=1;_c(p1,v^G)
   G=v
 U=[0]*32;p2=[0]*32;n=set();z=256;a=None;e=f=B=h=0
 for wi in _a(nw):
  p,r,s,b=wi^c[0],c[1],c[2],((1<<31)|(D&65535))^c[3];w5=(-b)&W;w4=(-s-s0(w5))&W;w3=(-r-s0(w4))&W;w2=(-p-s0(w3))&W;w1=(-s0(w2))&W;w0=(-s1(b)-s0(w1))&W;V=[w0,w1,w2,w3,w4,w5,0,0,0,0,0,p,r,s,b,0];k={};m={};q=None
  for j in _a(sw):
   V[15]=(j<<26)&W;y=_e(V);n.add(y);v=(y[1]-IV[1])&W;B+=1;_c(U,v)
   if j==0:
    if a is not None:z=min(z,sum(bin(y[i]^a[i]).count("1")for i in _a(8)))
    a=y
   if q is not None:h+=1;_c(p2,v^q)
   q=v;u=v&65535;v2=v&(W>>8);t=k.get(u,0);e+=t;k[u]=t+1;t=m.get(v2,0);f+=t;m[v2]=t+1
 F=max(max(abs(x/A-.5)for x in T),max(abs(x/B-.5)for x in U));Z=max(max(abs(x/g-.5)for x in p1),max(abs(x/h-.5)for x in p2));E=_d(-M.log2(max(1e-9,1-2*max(F,Z))),4);rm=_d(0.1742-E,4);X=int(len(l)==A and len(n)==B);ok=int(X and z>0 and(E<=.16 and rm>.02 if D==0 else F<=.48));return{"n_p1":A,"n_p2":B,"ctr_distinct_ok":X,"cross_win_hd_min":z,"max_bit_dev":_d(F,5),"max_pair_dev":_d(Z,5),"col16":e,"col24":f,"bal_eps_b":E,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(t["seed"]),int(t["trial"]))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":"))+"\n")
