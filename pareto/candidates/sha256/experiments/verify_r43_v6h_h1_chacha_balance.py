import hashlib as H,json as J,math as M,struct as S,sys
W=0xFFFFFFFF;E=b"r43-v6h-h1-chacha-balance"
P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**.5%1)*(1<<32))for p in P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in P)
CC=(0x61707865,0x3320646e,0x79622d32,0x6b206574)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&W;rl=lambda x,n:((x<<n)|(x>>(32-n)))&W
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&W;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&W
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&W;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&W
def st(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+((e&f)^((~e&W)&g))+k+w)&W;t2=(S0(a)+((a&(b|c))|(b&c)))&W
 return((t1+t2)&W,a,b,c,(d+t1)&W,e,f,g)
def cc(s,ff):
 x=list(s)
 for _ in range(10):
  for a,b,c,d in((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)):
   x[a]=(x[a]+x[b])&W;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&W;x[b]=rl(x[b]^x[c],12)
   x[a]=(x[a]+x[b])&W;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&W;x[b]=rl(x[b]^x[c],7)
 return[(x[i]+s[i])&W for i in range(16)]if ff else x[:4]+x[12:]
def pc(v):
 v=(v&0x55555555)+((v>>1)&0x55555555);v=(v&0x33333333)+((v>>2)&0x33333333)
 return(((v+(v>>4))&0x0F0F0F0F)*0x01010101&W)>>24
def run(sb,ti):
 c=list(S.unpack("<8I",sb[:32]if len(sb)>=32 else H.sha256(sb+E).digest()))
 sub=cc(list(CC)+c+[ti&W,0,0,0],0);nw,sw=(64,64)if ti==0 else(2,16)
 bc=[0]*32;qc=[0]*32;scv=set();sin=set();c16=c24=np=nd=0;hm=256;pw=None
 for wi in range(nw):
  bk=cc(list(CC)+sub+[wi,ti&W,0,0],1);pf=bk[:15];wh=bk[15]&0xFFFF0000;h=IV
  for r in range(15):h=st(*h,pf[r],K[r])
  s16={};s24={};p0=None
  for j in range(sw):
   sin.add((wi,j));V=pf+[wh|j]
   for t in range(16,43):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
   z=h
   for r in range(15,43):z=st(*z,V[r],K[r])
   cv=tuple((IV[i]+z[i])&W for i in range(8));scv.add(cv);v0=cv[0];nd+=1
   if j==0:
    if pw is not None:hm=min(hm,sum(pc(cv[i]^pw[i])for i in range(8)))
    pw=cv
   for b in range(32):bc[b]+=(v0>>b)&1
   if p0 is not None:
    df=v0^p0;np+=1
    for b in range(32):qc[b]+=(df>>b)&1
   p0=v0;k1=v0&65535;k2=v0&16777215
   c16+=s16.get(k1,0);s16[k1]=s16.get(k1,0)+1;c24+=s24.get(k2,0);s24[k2]=s24.get(k2,0)+1
 mb=max(abs(x/nd-.5)for x in bc);mp=max(abs(x/np-.5)for x in qc)
 ep=round(-M.log2(max(1e-9,1-2*max(mb,mp))),4);rm=round(2.425-ep,4)
 cd=int(len(sin)==nd and len(scv)==nd);ok=int(cd and hm>0 and(ep<=.25 and rm>2 if ti==0 else mb<=.48))
 return{"n_draws":nd,"n_win":nw,"ctr_distinct_ok":cd,"cross_win_hd_min":hm,"max_bit_dev":round(mb,5),"max_pair_dev":round(mp,5),"col16":c16,"col24":c24,"bal_eps_b":ep,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
pl=J.loads(sys.stdin.read())
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))}for t in pl.get("trials",[])]},separators=(",",":"))+"\n")
