import hashlib as H,json as J,math as M,struct as S,sys;_a=range;_b=round;W=0xFFFFFFFF;P=[p for p in _a(2,175)if all(p%d for d in _a(2,p))];IV=[int((p**.5%1)*(1<<32))for p in P[:8]];K=[int((p**(1/3)%1)*(1<<32))for p in P[:40]];R=lambda x,n:((x>>n)|(x<<(32-n)))&W;L=lambda x,n:((x<<n)|(x>>(32-n)))&W;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);C=lambda e,f,g:(e&f)^((~e&W)&g);Q=lambda a,b,c:(a&(b|c))|(b&c);BR=lambda x:int(f"{x:032b}"[::-1],2)
def T(h,l,q):q&=31;return((l>>(31-q))|(h<<(q+1)))&W
def cc(f,e):
 x=[*S.unpack("<4I",b"expand 32-byte k"),*f,*e];s=list(x)
 for _ in _a(10):
  for i in _a(8):
   o=i//4;a,b,c,d=i&3,4+((i+o)&3),8+((i+2*o)&3),12+((i+3*o)&3)
   for u,v in((16,12),(8,7)):x[a]=(x[a]+x[b])&W;x[d]=L(x[d]^x[a],u);x[c]=(x[c]+x[d])&W;x[b]=L(x[b]^x[c],v)
 return[(x[i]+s[i])&W for i in _a(16)]
def ks(j):n,a,d,o,b,e,p,f,c,g,h,i=j;k,l,m=T(a,d,65)^T(a,d,92),T(b,e,68)^T(b,e,83),T(f,c,65)^T(c,g,110)^h[0];j[:]=[m^(T(c,g,108)&T(c,g,109))^T(a,d,68),n,a,k^(T(a,d,90)&T(a,d,91))^T(b,e,77)^i[0],o,b,l^(T(b,e,81)&T(b,e,82))^T(f,c,86),p,f,c,h[1:]+h[:1],i[1:]+i[:1]];return k^l^m
def _c(k):
 V=list(k)
 for t in _a(16,40):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
 a,b,c,d,e,f,g,h=IV
 for r in _a(40):j=(h+S1(e)+C(e,f,g)+K[r]+V[r])&W;l=(S0(a)+Q(a,b,c))&W;h,g,f,e,d,c,b,a=g,f,e,(d+j)&W,c,b,a,(j+l)&W
 return tuple((IV[i]+x)&W for i,x in enumerate((a,b,c,d,e,f,g,h)))
def F(a,v):
 for b in _a(32):a[b]+=(v>>b)&1
def run(O,D):
 c=S.unpack("<8I",O[:32]if len(O)>31 else H.sha256(O).digest());ns,sp,nw,sw=(16,256,64,64)if D==0 else(2,8,2,16);V=[0]*32;p1=[0]*32;l=set();A=g=0
 for si in _a(ns):
  o=cc(c,(si,0,0,D&(W>>1)));kw,vw=o[:4],o[4:8];N,d=[BR(w)for w in kw],[BR(w)for w in vw];U=[N[0],N[1],N[2]&(W-7),d[0],d[1],d[2]&(W-4095),((d[2]<<20)|(d[3]>>12))&W,((d[3]<<20)|1048575)&W,W,0xFFFC0000,list(kw),list(vw)]
  for _ in _a(36):ks(U)
  I=-1
  for _ in _a(sp):
   v=ks(U);l.add((v,ks(U)));A+=1;F(V,v)
   if I>=0:g+=1;F(p1,v^I)
   I=v
 X=[0]*32;p2=[0]*32;n=set();z=256;a=0;e=f=B=h=0
 for wi in _a(nw):
  p,r,s,b=wi^c[0],c[1],c[2],((1<<31)|(D&65535))^c[3];w5=(-b)&W;w4=(-s-s0(w5))&W;w3=(-r-s0(w4))&W;w2=(-p-s0(w3))&W;w1=(-s0(w2))&W;w0=(-s1(b)-s0(w1))&W;Y=[w0,w1,w2,w3,w4,w5,0,0,0,0,0,p,r,s,b,0];k={};m={};q=-1
  for j in _a(sw):
   Y[15]=(j<<26)&W;y=_c(Y);n.add(y);v=(y[1]-IV[1])&W;B+=1;F(X,v)
   if j==0:
    if a:z=min(z,sum(bin(y[i]^a[i]).count("1")for i in _a(8)))
    a=y
   if q>=0:h+=1;F(p2,v^q)
   q=v;u=v&65535;v2=v&(W>>8);t=k.get(u,0);e+=t;k[u]=t+1;t=m.get(v2,0);f+=t;m[v2]=t+1
 G=max(max(abs(x/A-.5)for x in V),max(abs(x/B-.5)for x in X));mp=max(max(abs(x/g-.5)for x in p1),max(abs(x/h-.5)for x in p2));E=_b(-M.log2(max(1e-9,1-2*max(G,mp))),4);rm=_b(0.1742-E,4);Z=int(len(l)==A and len(n)==B);ok=int(Z and z>0 and(E<=.16 and rm>.02 if D==0 else G<=.48));return{"n_p1":A,"n_p2":B,"ctr_distinct_ok":Z,"cross_win_hd_min":z,"max_bit_dev":_b(G,5),"max_pair_dev":_b(mp,5),"col16":e,"col24":f,"bal_eps_b":E,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(t["seed"]),int(t["trial"]))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":"))+"\n")
