import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v12-liveslot-bloom"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def h7(av):return (av&0x1FF,(av>>9)&0x1FF,(av>>18)&0x1FF,S0(av)&0x1FF,S1(av)&0x1FF,s0(av)&0x1FF,s1(av)&0x1FF)
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest()[:8],"big")
 K=104 if ti==0 else (1+(ti%207))
 cores=[];seen=set()
 while len(cores)<208:
  rng,z=r64(rng);v=z&M
  if v not in seen:seen.add(v);cores.append(v)
 bl=[[0]*512 for _ in range(7)];ht=[0]*512
 for ci in range(K):
  av=cores[ci];hs=h7(av)
  for j in range(7):bl[j][hs[j]]=1
  sl=hs[0]
  for _ in range(512):
   if ht[sl]==0:ht[sl]=ci+1;break
   sl=(sl+1)&0x1FF
 max_pop=max(sum(b) for b in bl)
 def probe(av):
  hs=h7(av)
  for j in range(7):
   if not bl[j][hs[j]]:return 0,j
  sl=hs[0]
  for _ in range(209):
   e=ht[sl]
   if e==0:return 0,7
   ci=e-1
   if ci<K and cores[ci]==av:return 1,7
   sl=(sl+1)&0x1FF
  return 0,7
 live_ok=sum(probe(cores[ci])[0] for ci in range(K))
 dum_hit=sum(probe(cores[ci])[0] for ci in range(K,208))
 ndr=1024 if ti==0 else 256;p0=p3=p6=rhit=0
 for _ in range(ndr):
  rng,z=r64(rng);av=z&M;h,st=probe(av)
  if st>=1:p0+=1
  if st>=4:p3+=1
  if st>=7:p6+=1
  if h:rhit+=1
 return {"k_live":K,"max_bl_pop":max_pop,"pop_ok":int(max_pop<=K),"live_recall_ok":int(live_ok==K),"dummy_slot_hits":dum_hit,"ndr":ndr,"pass_bl0":p0,"pass_bl3":p3,"pass_bl6":p6,"rand_exact_hits":rhit,"live_guard_ok":int(live_ok==K and dum_hit==0 and max_pop<=K)}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
