import hashlib,json,struct,sys
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=0x9ED25B84
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
K=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85)
ML=(0x3A5CC52F,0x8EBB197B,0x57DFA211,0x902E6754,0x028480F0,0x28364DA5,0xB92ED4E9,0xB238F533,0x399DC521,0xB3B1D1FE,0x35BDDB4F,0x3F2D39E3,0x60148469,0x1A684F55,0xC55E8033,0x1F3FF5E3)
MR=(0x3A5CC52F,0x8EBB197B,0x57DFA211,0x902E6754,0x8248C070,0x28364DA5,0x2405569D,0x2A16263F,0x278E4A55,0xF3B353BD,0x29B995A7,0x3F0D69E3,0x5F2C750B,0x9AA40FD5,0xCB5C8033,0x0E3FD5E3)
SL=(0xAA1F6EC0,0xBB1CDFEE,0xDEE1F0F2,0xC896CCC2,0x29775B9E,0x99E6564A,0x3C9DE74F,0x2138BC9F)
SR=(0xAA1F6EC0,0xBB1CDFEE,0xFCF5F2B2,0x4896CCC2,0x29775B9E,0x99EE744A,0x1C99E54F,0xA138BE9F)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(st,w,r):
 a1,b1,c1,d1,e1,f1,g1,h1=st;a,b,c,e,f,g=b1,c1,d1,f1,g1,h1;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(a1-t2)&M
 return (a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-((e&f)^((~e&M)&g))-K[r]-w)&M)
def ex(m):
 W=list(m)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c40(cv,blk):
 W=ex(blk);s=cv
 for r in range(40): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def sm(x):
 x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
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
   for r in range(4):
    t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[3-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[4:];bR=tuple(ws)+MR[4:];hL=c40(c40(cv1,bL),PAD);hR=c40(c40(cv1,bR),PAD)
   if ((hL[7]^hR[7])&mk)==0:
    b0f=b0+[w15]
    return struct.pack(">32I",*b0f,*bL).hex(),struct.pack(">32I",*b0f,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":1 if (a,b,c,d)==sa else 0,"mask_hit_ok":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s4_ok":0,"mask_hit_ok":0}
cp=lambda WL,WR:1 if ([(WR[t]-WL[t])&M for t in range(4)]==[0,0,0,0] and WL[5]==WR[5] and WL[16]==W16 and ((WR[16]-WL[16])&M)==D and ((WR[25]-WL[25])&M)==D and all(WL[t]==WR[t] for t in range(17,25))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(26,40)) else 0
def main():
 req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=mv.bit_count() if mv else 8
 WR0=ex(ML);dr0=(s1((WR0[25]+D)&M)-s1(WR0[25]))&M;out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR);sk=1 if (cp(WL,WR) and ct(WL,WR)) else 0;L=sb(SL,WL[16],16);R=sb(SR,WR[16],16)
   s16=1 if (sf(L,WL[16],16)==SL and sf(R,WR[16],16)==SR) else 0;s18=s25=s26=0
   for r in range(16,40):
    if r==18: s18=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==25: s25=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==25: s26=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s16_backsolve_ok":s16,"s18_r17_det_ok":s18,"s25_only_h_msb":s25,"s26_r25_cancel_eq":s26,"s40_quiet_tail_eq":1 if L==R else 0}
  else:
   w1,w2,w3=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);ml[1]=mr[1]=w1;ml[2]=mr[2]=w2;ml[3]=mr[3]=w3;ml[0]=mr[0]=(W16-s1(ml[14])-ml[9]-s0(w1))&M
   WL=ex(ml);WR=ex(mr);pk=cp(WL,WR);tk=ct(WL,WR);f25=1 if ((s1((WL[25]+D)&M)-s1(WL[25]))&M)==dr0 else 0
   obs={"prefix_dw_0_25_ok":pk,"in_f25":f25,"tail_26_39_ok":tk,"f25_iff_tail_ok":1 if (pk and tk==f25) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,16 if i>=24 else 1536);obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
