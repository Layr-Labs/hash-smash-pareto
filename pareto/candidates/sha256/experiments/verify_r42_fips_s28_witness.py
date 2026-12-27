import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=0x956A1434;W17=0xFD0C39AD;W18=0x9F925B84;DW16=0x09FE0000;DW17=0xEEFFE000;DW6=0x81544080;T7=0x00000100
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181);IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8])
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
ML=(1735388871,528445727,1621609693,1834983542,3898395152,4161965866,772293264,821664900,1556834122,1523762304,478256770,1073920004,67192962,421334209,2407431288,3781005952)
MR=(1735388871,528445727,1621609693,1834983542,3898395152,4161965866,2942075664,1866512805,3581329061,3210686151,66157586,78917,268763690,419224769,2957413658,1611223296)
SL=(4263373523,3137105643,2657225179,759803167,2104874929,1008836554,858023628,2041022619)
SR=(4263373523,3137105643,3161852827,2907286815,2104874929,1009368522,320890060,4188506779)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(st,w,r):
 a1,b1,c1,d1,e1,f1,g1,h1=st;a,b,c,e,f,g=b1,c1,d1,f1,g1,h1;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(a1-t2)&M
 return (a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-((e&f)^((~e&M)&g))-K[r]-w)&M)
def ex(m,nr=42):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=42):
 W=ex(blk,nr);s=cv
 for r in range(nr): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def r31_ok():
 b0=bytes.fromhex(R31_M0);b1=bytes.fromhex(R31_M1)
 if b0==b1 or b0[:64]!=b1[:64]: return 0
 def dg(b):
  cv=cr(cr(cr(IV,struct.unpack(">16I",b[:64]),31),struct.unpack(">16I",b[64:]),31),PAD,31)
  return struct.pack(">8I",*cv).hex()
 return 1 if (dg(b0)==dg(b1)==R31_DIG) else 0
def sm(x):
 x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^0x56364954454D3432;ts={}
 for i in range(4):
  st=sm(st);tg=((st&3)<<2)|i;sa=[]
  for _ in range(6): st=sm(st);sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15): st=sm(st);b0.append(st&M)
 st=sm(st);wb=st&M;s15=IV
 for r in range(15): s15=sf(s15,b0[r],r)
 mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w15=(wb+j)&M;W=ex(b0+[w15],42);s=s15
  for r in range(15,42): s=sf(s,W[r],r)
  cv1=tuple((IV[i]+s[i])&M for i in range(8));tg=cv1[0]&15
  if tg in ts:
   ht+=1;a,b,c,d,e,f,g,h=cv1;ws=[];sa=ts[tg]
   for r in range(6):
    t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[5-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[6:];bR=tuple(ws)+MR[6:];hL=cr(cr(cv1,bL,42),PAD,42);hR=cr(cr(cv1,bR,42),PAD,42)
   if ((hL[7]^hR[7])&mk)==0:
    b0f=b0+[w15]
    return struct.pack(">32I",*b0f,*bL).hex(),struct.pack(">32I",*b0f,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s6_ok":1 if (a,b,c,d)==sa[:4] else 0,"mask_hit_ok":1,"complete":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s6_ok":0,"mask_hit_ok":0,"complete":1}
cp=lambda WL,WR:1 if ([(WR[t]-WL[t])&M for t in range(6)]==[0,0,0,0,0,0] and ((WR[6]-WL[6])&M)==DW6 and WL[7]!=WR[7] and ((s0(WR[7])-s0(WL[7]))&M)==T7 and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16 and WL[17]==W17 and ((WR[17]-WL[17])&M)==DW17 and ((WR[18]-WL[18])&M)==D and ((WR[27]-WL[27])&M)==D and all(WL[t]==WR[t] for t in range(19,27))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(28,42)) else 0
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,42);dr0=(s1((WR0[27]+D)&M)-s1(WR0[27]))&M;r31k=r31_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,42);sk=1 if (cp(WL,WR) and ct(WL,WR)) else 0;L=sb(SL,WL[18],18);R=sb(SR,WR[18],18)
   s18=1 if (sf(L,WL[18],18)==SL and sf(R,WR[18],18)==SR) else 0;s20=s27=s28=0
   for r in range(18,42):
    if r==20: s20=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==27: s27=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==27: s28=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s18_backsolve_ok":s18,"s20_r19_det_ok":s20,"s27_only_h_msb":s27,"s28_r27_cancel_eq":s28,"s42_quiet_tail_eq":1 if L==R else 0,"r31_cal_wit_ok":r31k}
  else:
   w3,w4,w5=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);ml[3]=mr[3]=w3;ml[4]=mr[4]=w4;ml[5]=mr[5]=w5
   ml[2]=mr[2]=(W18-s1(W16)-ml[11]-s0(w3))&M;ml[1]=mr[1]=(W17-s1(ml[15])-ml[10]-s0(ml[2]))&M;ml[0]=mr[0]=(W16-s1(ml[14])-ml[9]-s0(ml[1]))&M
   WL=ex(ml,42);WR=ex(mr,42);pk=cp(WL,WR);tk=ct(WL,WR);f27=1 if ((s1((WL[27]+D)&M)-s1(WL[27]))&M)==dr0 else 0
   obs={"prefix_dw_0_27_ok":pk,"in_f27":f27,"tail_28_41_ok":tk,"f27_iff_tail_ok":1 if (pk and tk==f27) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16));obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_fips_s28_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
