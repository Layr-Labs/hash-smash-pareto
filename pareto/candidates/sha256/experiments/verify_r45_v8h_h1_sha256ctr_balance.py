import hashlib as H,json as J,math as M,struct as S,sys
W=0xFFFFFFFF;P=[p for p in range(2,315)if all(p%d for d in range(2,p))]
IV=[int((p**.5%1)*(1<<32))for p in P[:8]];K=[int((p**(1/3)%1)*(1<<32))for p in P]
R=lambda x,n:((x>>n)|(x<<(32-n)))&W;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
C=lambda e,f,g:(e&f)^((~e&W)&g);Q=lambda a,b,c:(a&(b|c))|(b&c)
def cm(bk,nr):
 V=list(bk)
 for t in range(16,nr):V.append((s1(V[t-2])+V[t-7]+s0(V[t-15])+V[t-16])&W)
 a,b,c,d,e,f,g,h=IV
 for r in range(nr):t1=(h+S1(e)+C(e,f,g)+K[r]+V[r])&W;t2=(S0(a)+Q(a,b,c))&W;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&W,c,b,a,(t1+t2)&W
 return tuple((IV[i]+x)&W for i,x in enumerate((a,b,c,d,e,f,g,h)))
def pc(v):v=(v&0x55555555)+((v>>1)&0x55555555);v=(v&0x33333333)+((v>>2)&0x33333333);return(((v+(v>>4))&0x0F0F0F0F)*0x01010101&W)>>24
def cnt(a,v):
 for b in range(32):a[b]+=(v>>b)&1
def run(sb,ti):
 c=list(S.unpack("<8I",sb[:32]if len(sb)>=32 else H.sha256(sb+b"r45-v8h-h1-sha256ctr-balance").digest()));n1,nw,sw=(4096,64,64)if ti==0 else(16,2,16)
 b1=[0]*32;p1=[0]*32;s1o=set();pv=None
 for i in range(n1):
  o=cm(c+[i,ti&W,0,0,0,0,0,0],64);s1o.add(o);v=o[0];cnt(b1,v)
  if pv is not None:cnt(p1,v^pv)
  pv=v
 b2=[0]*32;p2=[0]*32;scv=set();hm=256;pcv=None;c16=c24=n2=np=0
 for wi in range(nw):
  s16={};s24={};q=None
  for j in range(sw):
   cv=cm(c+[wi,0,0,0,0,0x02343558,ti&W,j],45);scv.add(cv);v=cv[0];n2+=1;cnt(b2,v)
   if j==0:
    if pcv is not None:hm=min(hm,sum(pc(cv[i]^pcv[i])for i in range(8)))
    pcv=cv
   if q is not None:np+=1;cnt(p2,v^q)
   q=v;u=v&65535;v2=v&16777215;c16+=s16.get(u,0);s16[u]=s16.get(u,0)+1;c24+=s24.get(v2,0);s24[v2]=s24.get(v2,0)+1
 mb=max(max(abs(x/n1-.5)for x in b1),max(abs(x/n2-.5)for x in b2));mp=max(max(abs(x/(n1-1)-.5)for x in p1),max(abs(x/np-.5)for x in p2))
 ep=round(-M.log2(max(1e-9,1-2*max(mb,mp))),4);rm=round(0.2052-ep,4);cd=int(len(s1o)==n1 and len(scv)==n2);ok=int(cd and hm>0 and(ep<=.18 and rm>.12 if ti==0 else mb<=.48))
 return{"n_p1":n1,"n_p2":n2,"ctr_distinct_ok":cd,"cross_win_hd_min":hm,"max_bit_dev":round(mb,5),"max_pair_dev":round(mp,5),"col16":c16,"col24":c24,"bal_eps_b":ep,"bal_margin_rem_b":rm,"bal_bound_ok":ok}
sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))}for t in J.loads(sys.stdin.read()).get("trials",[])]},separators=(",",":"))+"\n")
