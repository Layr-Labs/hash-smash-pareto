import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=0x8F387479;W17=0xE1DE8280;W18=0x956A1434;W19=0xFD0C39AD
DW16=0x20C810A2;DW17=0x7EABBE80;DW18=0x09FE0000;DW19=0xEEFFE000;DW8=0x69929B1F;W8W=0x0046CBE2;T9=0x17C1A661
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
ML=(3086677817,1858027294,1516962310,690752643,319380136,2185714076,1513260698,1963091347,4639714,3030130512,2217295640,102221318,1036702868,1076093107,259501196,2152533449)
MR=(3086677817,1858027294,1516962310,690752643,319380136,2185714076,1513260698,1963091347,1775855361,425606053,886367712,4070789195,1429909828,2252020,461071924,2150424009)
SL=(4080915277,3261688053,3824604363,1958975644,2422575050,3077556171,2170566108,1958609771)
SR=(4080915277,3766315701,1677120715,1958976156,2423107018,2540422603,23082972,818496231)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex(m,nr=44):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=44):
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
 st=s64^0x56364954454D3434;ts={}
 for i in range(4):
  st=sm(st);tg=((st&3)<<2)|i;sa=[]
  for _ in range(8): st=sm(st);sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15): st=sm(st);b0.append(st&M)
 st=sm(st);wb=st&M;s15=IV
 for r in range(15): s15=sf(s15,b0[r],r)
 mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w15=(wb+j)&M;W=ex(b0+[w15],44);s=s15
  for r in range(15,44): s=sf(s,W[r],r)
  cv1=tuple((IV[i]+s[i])&M for i in range(8));tg=cv1[0]&15
  if tg in ts:
   ht+=1;a,b,c,d,e,f,g,h=cv1;ws=[];sa=ts[tg]
   for r in range(8):
    t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[7-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[8:];bR=tuple(ws)+MR[8:];hL=cr(cr(cv1,bL,44),PAD,44);hR=cr(cr(cv1,bR,44),PAD,44)
   if ((hL[7]^hR[7])&mk)==0:
    b0f=b0+[w15]
    return struct.pack(">32I",*b0f,*bL).hex(),struct.pack(">32I",*b0f,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s8_ok":1 if (a,b,c,d)==sa[:4] else 0,"mask_hit_ok":1,"complete":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s8_ok":0,"mask_hit_ok":0,"complete":1}
cp=lambda WL,WR:1 if (all(WL[t]==WR[t] for t in range(8)) and WL[8]==W8W and ((WR[8]-WL[8])&M)==DW8 and ((s0(WR[9])-s0(WL[9]))&M)==T9 and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16 and WL[17]==W17 and ((WR[17]-WL[17])&M)==DW17 and WL[18]==W18 and ((WR[18]-WL[18])&M)==DW18 and WL[19]==W19 and ((WR[19]-WL[19])&M)==DW19 and ((WR[20]-WL[20])&M)==D and ((WR[29]-WL[29])&M)==D and all(WL[t]==WR[t] for t in range(21,29))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(30,44)) else 0
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,44);dr0=(s1((WR0[29]+D)&M)-s1(WR0[29]))&M;r31k=r31_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,44);sk=1 if (cp(WL,WR) and ct(WL,WR)) else 0;L=SL;R=SR
   s21=s22=s29=s30=0
   for r in range(20,44):
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==20: s21=1 if (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[3]^R[3])==D)) else 0
    if r==21: s22=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==28: s29=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    if r==29: s30=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s21_core_ok":s21,"s22_r21_det_ok":s22,"s29_only_h_msb":s29,"s30_r29_cancel_eq":s30,"s44_quiet_tail_eq":1 if L==R else 0,"r31_cal_wit_ok":r31k}
  else:
   w21,w22,w23=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);w20=WR0[20]
   w7=(w23-s1(w21)-W16-s0(ml[8]))&M;w6=(w22-s1(w20)-ml[15]-s0(w7))&M;w5=(w21-s1(W19)-ml[14]-s0(w6))&M
   w4=(w20-s1(W18)-ml[13]-s0(w5))&M;w3=(W19-s1(W17)-ml[12]-s0(w4))&M;w2=(W18-s1(W16)-ml[11]-s0(w3))&M
   w1=(W17-s1(ml[15])-ml[10]-s0(w2))&M;w0=(W16-s1(ml[14])-ml[9]-s0(w1))&M
   ml[:8]=[w0,w1,w2,w3,w4,w5,w6,w7];mr[:8]=[w0,w1,w2,w3,w4,w5,w6,w7]
   WL=ex(ml,44);WR=ex(mr,44);pk=cp(WL,WR);tk=ct(WL,WR);f29=1 if ((s1((WL[29]+D)&M)-s1(WL[29]))&M)==dr0 else 0
   obs={"prefix_dw_0_29_ok":pk,"in_f29":f29,"tail_30_43_ok":tk,"f29_iff_tail_ok":1 if (pk and tk==f29) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,8192 if i==0 else (1536 if i<20 else 16));obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r44_fips_s30_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
