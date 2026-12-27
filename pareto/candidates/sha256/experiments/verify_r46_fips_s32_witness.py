import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W18=0xE75AA2F2;W19=0x0A7441E5;W20=0x16659A9B;W21=0xD1F7A842
DW16=0x040BBE58;DW17=0xFFDFD000;DW18=0x01F66194;DW19=0x7D5BC980;DW20=0x0A020000;DW21=0x11002000;DW10=0x54F956D5;W10W=0x23A3FCDD;T11=0x2DAADFAB;IMG31=0xFFE05000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024)
ML=(1826141609,525833440,4067525592,123702380,647434050,1806067585,340152137,3691386467,4057265093,1738164851,597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
MR=(1826141609,525833440,4067525592,123702380,647434050,1806067585,340152137,3691386467,4057265093,1738164851,2023576498,4290034392,1387199184,3231888064,1860163915,2146724025)
SL=(3795669710,3605610591,3590379693,825539710,48400169,2699897745,2617199794,844761952)
SR=(3795669710,4110238239,1442896045,1363721790,48932137,2162764177,469716658,3459565868)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex(m,nr=46):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=46):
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
def red(s64,mb,mw,w16_ref):
 st=s64^0x56364954454D3436;sa=[]
 for _ in range(8): st=sm(st);sa.append(st&M)
 b0=[]
 for _ in range(16): st=sm(st);b0.append(st&M)
 cv1=cr(IV,b0,46);mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w1=(j*2654435761)&M;a,b,c,d,e,f,g,h=sf(sf(cv1,j,0),w1,1);ws=[j,w1]
  for r in range(2,10):
   t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[9-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  bL=tuple(ws)+ML[10:];bR=tuple(ws)+MR[10:]
  w16=(s1(bL[14])+bL[9]+s0(bL[1])+bL[0])&M
  if (w16&3)==(w16_ref&3):
   ht+=1;hL=cr(cr(cv1,bL,46),PAD,46);hR=cr(cr(cv1,bR,46),PAD,46)
   if ((hL[7]^hR[7])&mk)==0:
    return struct.pack(">32I",*b0,*bL).hex(),struct.pack(">32I",*b0,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":1 if (a,b,c,d)==tuple(sa[:4]) else 0,"mask_hit_ok":1,"complete":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":0,"mask_hit_ok":0,"complete":1}
def cp(WL,WR,W16,W17):
 return 1 if (all(WL[t]==WR[t] for t in range(10)) and WL[10]==W10W and ((WR[10]-WL[10])&M)==DW10 and ((s0(WR[11])-s0(WL[11]))&M)==T11 and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16 and WL[17]==W17 and ((WR[17]-WL[17])&M)==DW17 and WL[18]==W18 and ((WR[18]-WL[18])&M)==DW18 and WL[19]==W19 and ((WR[19]-WL[19])&M)==DW19 and WL[20]==W20 and ((WR[20]-WL[20])&M)==DW20 and WL[21]==W21 and ((WR[21]-WL[21])&M)==DW21 and ((WR[22]-WL[22])&M)==D and ((WR[31]-WL[31])&M)==D and all(WL[t]==WR[t] for t in range(23,31))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(32,46)) else 0
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,46);W16,W17=WR0[16],WR0[17];r31k=r31_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,46);sk=1 if (cp(WL,WR,W16,W17) and ct(WL,WR)) else 0;L=SL;R=SR
   s23=s24=s31=s32=0
   for r in range(22,46):
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==22: s23=1 if (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[3]^R[3])==D)) else 0
    if r==23: s24=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==30: s31=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    if r==31: s32=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s23_core_ok":s23,"s24_r23_det_ok":s24,"s31_only_h_msb":s31,"s32_r31_cancel_eq":s32,"s46_quiet_tail_eq":1 if L==R else 0,"r31_cal_wit_ok":r31k}
  else:
   w23,w24,w25=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);w22=WR0[22]
   w9=(w25-s1(w23)-W18-s0(ml[10]))&M;w8=(w24-s1(w22)-W17-s0(w9))&M;w7=(w23-s1(W21)-W16-s0(w8))&M
   w6=(w22-s1(W20)-ml[15]-s0(w7))&M;w5=(W21-s1(W19)-ml[14]-s0(w6))&M;w4=(W20-s1(W18)-ml[13]-s0(w5))&M
   w3=(W19-s1(W17)-ml[12]-s0(w4))&M;w2=(W18-s1(W16)-ml[11]-s0(w3))&M;w1=(W17-s1(ml[15])-ml[10]-s0(w2))&M;w0=(W16-s1(ml[14])-w9-s0(w1))&M
   ml[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9];mr[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9]
   WL=ex(ml,46);WR=ex(mr,46);pk=cp(WL,WR,W16,W17);tk=ct(WL,WR);f31=1 if ((s1((WL[31]+D)&M)-s1(WL[31]))&M)==IMG31 else 0
   obs={"prefix_dw_0_31_ok":pk,"in_f31":f31,"tail_32_45_ok":tk,"f31_iff_tail_ok":1 if (pk and tk==f31) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16),W16);obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_fips_s32_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
