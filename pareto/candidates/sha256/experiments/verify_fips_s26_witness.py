import hashlib,json,struct,sys
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W6=0x9ED25B84;PD=(D,)+14*(0,)+(0x400,)
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
ML,MR,SL,SR=_u("f834226021955b932e98c415a7ef0a47a1004f89336e04dd463ad6c44f95310fa2ae75bf8b6c26306cc2c8cb1dbb434ef69f1c2d4ede3148ea045ba53f397eab"),_u("f834226021955b932e98c415a7ef0a4724041109336e04dd6c9ec2cbfed8efb07045574ecb6daa6f78c682631d9b734ef894ba59cbda6fc8f4065ba52e395eab"),_u("aa1f6ec0b77d36cb526bdcc130bf25dc29775b9e9435dee83aae236467f1158e"),_u("aa1f6ec0b77d36cb707fde81b0bf25dc29775b9e943dfce81aaa2164e7f1178e")
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def sf(s,w,r):a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;t2=(S0(a)+mj(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(s,w,r):a1,a,b,c,e1,e,f,g=s;t1=(a1-S0(a)-mj(a,b,c))&M;return(a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-ch(e,f,g)-K[r]-w)&M)
def ex(m):
 W=list(m)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c4(cv,bl):
 W=ex(bl);s=cv
 for r in range(40):s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def sm(x):x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return(x^(x>>31))&N
def rd(s6,mb,mw):
 st=s6^0x56364954454D3631;ts={}
 for i in range(4):
  st=sm(st);tg=((st&3)<<2)|i;sa=[]
  for _ in range(4):st=sm(st);sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15):st=sm(st);b0.append(st&M)
 st=sm(st);wb=st&M;s5=IV
 for r in range(15):s5=sf(s5,b0[r],r)
 mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w5=(wb+j)&M;W=ex(b0+[w5]);s=s5
  for r in range(15,40):s=sf(s,W[r],r)
  cv=tuple((IV[i]+s[i])&M for i in range(8));tg=cv[0]&15
  if tg in ts:
   ht+=1;a,b,c,d,e,f,g,h=cv;ws=[];sa=ts[tg]
   for r in range(4):t2=(S0(a)+mj(a,b,c))&M;t1=(sa[3-r]-t2)&M;ws.append((t1-h-S1(e)-ch(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL,bR=tuple(ws)+ML[4:],tuple(ws)+MR[4:]
   if ((c4(c4(cv,bL),PD)[7]^c4(c4(cv,bR),PD)[7])&mk)==0:return struct.pack(">32I",*b0,w5,*bL).hex(),struct.pack(">32I",*b0,w5,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":int((a,b,c,d)==sa),"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":0,"mask_hit_ok":0}
cp=lambda L,R:int(L[:4]==R[:4] and L[5]==R[5] and L[16]==W6 and ((R[16]-L[16])&M,(R[25]-L[25])&M)==(D,D) and L[17:25]==R[17:25])
def main():
 rq=json.loads(sys.stdin.read());ev=rq.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask":mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 W0=ex(ML);d0=(s1((W0[25]+D)&M)-s1(W0[25]))&M;ot=[]
 for it in rq.get("trials",[]):
  i=int(it["trial"])
  if i==0:
   WL=W0;WR=ex(MR);sk=int(cp(WL,WR) and WL[26:40]==WR[26:40]);L=sb(SL,WL[16],16);R=sb(SR,WR[16],16)
   s6=int(sf(L,WL[16],16)==SL and sf(R,WR[16],16)==SR);s8=s5=s2=0
   for r in range(16,40):
    if r==18:s8=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==25:s5=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==25:s2=int(L==R)
   ob={"fips_sched_dw_ok":sk,"s16_backsolve_ok":s6,"s18_r17_det_ok":s8,"s25_only_h_msb":s5,"s26_r25_cancel_eq":s2,"s40_quiet_tail_eq":int(L==R)}
  else:
   w1,w2,w3=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);ml[1]=mr[1]=w1;ml[2]=mr[2]=w2;ml[3]=mr[3]=w3;ml[0]=mr[0]=(W6-s1(ml[14])-ml[9]-s0(w1))&M
   WL=ex(ml);WR=ex(mr);pk=cp(WL,WR);tk=int(WL[26:40]==WR[26:40]);f2=int(((s1((WL[25]+D)&M)-s1(WL[25]))&M)==d0)
   ob={"prefix_dw_0_25_ok":pk,"in_f25":f2,"tail_26_39_ok":tk,"f25_iff_tail_ok":int(pk and tk==f2)}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  ma,mbh,ro=rd(s64,mb,1536 if i==0 else (384 if i<16 else 16));ob.update(ro)
  ot.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":main()
