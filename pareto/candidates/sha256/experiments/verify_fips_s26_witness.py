import hashlib,json,struct,sys
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W16=0x9ED25B84;PAD=(D,)+14*(0,)+(0x400,)
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
ML=_u("da7eab2902203fe28184f20bee97eba6028480f035091c2baab5af7c6eb044ab09a1cd5b27905eec91a33cd897329e1d20108e6cdc4bcb758df482e93b67f581")
MR=_u("da7eab2902203fe28184f20bee97eba68248c07035091c2b538bbc32e3f0ffc8a0b3919fe78de32b85a776709712ce1d1f287f0e5c878bf593f682e92a67d581")
SL=_u("aa1f6ec0b23d56e99aa8dcf0cafebabe29775b9e34619ee033579bdf7eedf8ce")
SR=_u("aa1f6ec0b23d56e9b8bcdeb04afebabe29775b9e3469bce0135399dffeedface")
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def sf(st,w,r): a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(st,w,r): a1,a,b,c,e1,e,f,g=st;t1=(a1-S0(a)-mj(a,b,c))&M;return (a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-ch(e,f,g)-K[r]-w)&M)
def ex(m):
 W=list(m)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c40(cv,blk):
 W=ex(blk);s=cv
 for r in range(40): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def sm(x): x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^0x56364954454D3631;ts={}
 for i in range(4):
  st=sm(st);tg=((st&3)<<2)|i;sa=[]
  for _ in range(4): st=sm(st);sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15): st=sm(st);b0.append(st&M)
 st=sm(st);wb=st&M;s15=IV
 for r in range(15): s15=sf(s15,b0[r],r)
 mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w15=(wb+j)&M;W=ex(b0+[w15]);s=s15
  for r in range(15,40): s=sf(s,W[r],r)
  cv1=tuple((IV[i]+s[i])&M for i in range(8));tg=cv1[0]&15
  if tg in ts:
   ht+=1;a,b,c,d,e,f,g,h=cv1;ws=[];sa=ts[tg]
   for r in range(4): t2=(S0(a)+mj(a,b,c))&M;t1=(sa[3-r]-t2)&M;ws.append((t1-h-S1(e)-ch(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[4:];bR=tuple(ws)+MR[4:];hL=c40(c40(cv1,bL),PAD);hR=c40(c40(cv1,bR),PAD)
   if ((hL[7]^hR[7])&mk)==0: return struct.pack(">32I",*(b0+[w15]),*bL).hex(),struct.pack(">32I",*(b0+[w15]),*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":int((a,b,c,d)==sa),"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":0,"mask_hit_ok":0}
cp=lambda WL,WR:int(WL[:4]==WR[:4] and WL[5]==WR[5] and WL[16]==W16 and ((WR[16]-WL[16])&M)==D and ((WR[25]-WL[25])&M)==D and WL[17:25]==WR[17:25])
def main():
 req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML);dr0=(s1((WR0[25]+D)&M)-s1(WR0[25]))&M;out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR);sk=int(cp(WL,WR) and WL[26:40]==WR[26:40]);L=sb(SL,WL[16],16);R=sb(SR,WR[16],16)
   s16=int(sf(L,WL[16],16)==SL and sf(R,WR[16],16)==SR);s18=s25=s26=0
   for r in range(16,40):
    if r==18: s18=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==25: s25=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==25: s26=int(L==R)
   obs={"fips_sched_dw_ok":sk,"s16_backsolve_ok":s16,"s18_r17_det_ok":s18,"s25_only_h_msb":s25,"s26_r25_cancel_eq":s26,"s40_quiet_tail_eq":int(L==R)}
  else:
   w1,w2,w3=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);ml[1]=mr[1]=w1;ml[2]=mr[2]=w2;ml[3]=mr[3]=w3;ml[0]=mr[0]=(W16-s1(ml[14])-ml[9]-s0(w1))&M
   WL=ex(ml);WR=ex(mr);pk=cp(WL,WR);tk=int(WL[26:40]==WR[26:40]);f25=int(((s1((WL[25]+D)&M)-s1(WL[25]))&M)==dr0)
   obs={"prefix_dw_0_25_ok":pk,"in_f25":f25,"tail_26_39_ok":tk,"f25_iff_tail_ok":int(pk and tk==f25)}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,1536 if i==0 else (384 if i<16 else 16));obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
