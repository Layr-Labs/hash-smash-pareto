import hashlib as H,json as J,math as M,struct as S,sys
W=0xFFFFFFFF;U=0xFFFFFFFFFFFFFFFF;R=range
P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**.5%1)*(1<<32))for p in P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in P)
Z=1<<63;RC=(0x8000808b,Z|0x8b,Z|0x8089,Z|0x8003,Z|0x8002,Z|0x80,0x800a,Z|0x8000000a,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=((0,36,3,41,18),(1,44,10,45,2),(62,6,43,15,61),(28,55,25,21,56),(27,20,39,8,14))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&W;r6=lambda x,r:x if r==0 else((x<<r)|(x>>(64-r)))&U
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&W;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&W
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&W;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&W
def st(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+((e&f)^((~e&W)&g))+k+w)&W;t2=(S0(a)+((a&(b|c))|(b&c)))&W;return((t1+t2)&W,a,b,c,(d+t1)&W,e,f,g)
def ts128(s,c0,c1,dm):
 A=[[0]*5 for _ in R(5)];A[0][0],A[1][0],A[2][0],A[3][0]=s;A[4][0]=c0&U;A[0][1]=c1&U;A[3][1]=(dm&255)|0x1F00;A[0][4]=Z
 for rc in RC:
  C=[A[x][0]^A[x][1]^A[x][2]^A[x][3]^A[x][4]for x in R(5)];D=[C[(x-1)%5]^r6(C[(x+1)%5],1)for x in R(5)];B=[[0]*5 for _ in R(5)]
  for x in R(5):
   for y in R(5):B[y][(2*x+3*y)%5]=r6(A[x][y]^D[x],RH[x][y])
  for x in R(5):
   for y in R(5):A[x][y]=(B[x][y]^((~B[(x+1)%5][y]&U)&B[(x+2)%5][y]))&U
  A[0][0]^=rc
 return[v for y in R(5)for x in R(5)for v in(A[x][y]&W,(A[x][y]>>32)&W)][:42]
def pc(v):v=(v&0x55555555)+((v>>1)&0x55555555);v=(v&0x33333333)+((v>>2)&0x33333333);return(((v+(v>>4))&0x0F0F0F0F)*0x01010101&W)>>24
def run(sb,ti):
 nh=H.sha256(sb+b"holdout-nonce-r43-v8b").digest();sd=S.unpack("<4Q",nh)
 hd=int(nh!=H.sha256(b"holdout-nonce-r43-v8b").digest());hu=int.from_bytes(nh[:4],"big");nw,sw=(64,64)if ti==0 else(2,16)
 bc=[0]*32;qc=[0]*32;scv=set();sin=set();c16=c24=np=nd=0;hm=256;pw=None
 for wi in R(nw):
  bk=ts128(sd,wi,ti&W,3)[:16];pf=bk[:15];wh=bk[15]&0xFFFF0000;h=IV
  for r in R(15):h=st(*h,pf[r],K[r])
  s16={};s24={};p0=None
  for j in R(sw):
   sin.add((wi,j));V=pf+[wh|j]
   for t in R(16,43):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
   z=h
   for r in R(15,43):z=st(*z,V[r],K[r])
   cv=tuple((IV[i]+z[i])&W for i in R(8));scv.add(cv);v0=cv[0];nd+=1
   if j==0:
    if pw is not None:hm=min(hm,sum(pc(cv[i]^pw[i])for i in R(8)))
    pw=cv
   for b in R(32):bc[b]+=(v0>>b)&1
   if p0 is not None:
    df=v0^p0;np+=1
    for b in R(32):qc[b]+=(df>>b)&1
   p0=v0;k1=v0&65535;k2=v0&16777215;c16+=s16.get(k1,0);s16[k1]=s16.get(k1,0)+1;c24+=s24.get(k2,0);s24[k2]=s24.get(k2,0)+1
 mb=max(abs(x/nd-.5)for x in bc);mp=max(abs(x/np-.5)for x in qc);ep=round(-M.log2(max(1e-9,1-2*max(mb,mp))),4)
 bm=64;lg=M.log(2*bm/.01);bu=round(min(.5,max(mb+M.sqrt(lg/(2*nd)),mp+M.sqrt(lg/(2*np)))),5)
 cd=int(len(sin)==nd and len(scv)==nd);ok=int(cd and hm>0 and(bu<=.08 if ti==0 else mb<=.48))
 return{"n_draws":nd,"n_win":nw,"ctr_distinct_ok":cd,"cross_win_hd_min":hm,"max_bit_dev":round(mb,5),"max_pair_dev":round(mp,5),"col16":c16,"col24":c24,"holdout_nonce_u32":hu,"holdout_nonce_derived_from_seed":hd,"bonferroni_m":bm,"bonf99_ub":bu,"bal_eps_b":ep,"adds_statistical_power":0,"diag_ok":ok}
pl=J.loads(sys.stdin.read())
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))}for t in pl.get("trials",[])]},separators=(",",":"))+"\n")
