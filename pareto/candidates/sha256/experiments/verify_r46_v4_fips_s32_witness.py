import hashlib,json,struct,sys,time
M=(1<<32)-1;N=(1<<64)-1;D=0x80000000
W10=0x0019252d;W14=0xf90fd86e;W19=0x30f8f143;W21R=0x514a38ad;K6S=0x40a11494
DW16=0x0c043558;DW17=0x001fd000;DW18=0xe15e20c6;DW19=0x812c3e80;DW20=0x09fe0000;DW21=0xeeffe000
DW10=0x64175964;IMG22=0xffe03000;IMG31=0x001fb000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024)
ML=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805)
MR=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1680899729,1182655134,2628721229,1066102454,476074672,3991719380)
SL=(3891678784,3082576752,2669796475,3865201912,2996181891,133333778,3785119741,1715833871)
SR=(3891678784,3082576752,3174424123,1717718264,2996181891,133865746,3247986173,3863318031)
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
 return int(dg(b0)==dg(b1)==R31_DIG)
def sm(x):
 x=(x+11400714819323198485)&N;x=((x^(x>>30))*13787848793156543929)&N;x=((x^(x>>27))*10723151780598845931)&N;return (x^(x>>31))&N
def red(s64,mb,mw,w16c):
 st=s64^6211108556442711094;sa=[]
 for _ in range(8): st=sm(st);sa.append(st&M)
 b0=[]
 for _ in range(16): st=sm(st);b0.append(st&M)
 cv1=cr(IV,b0,46);mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w1=(j*2654435761)&M;s=sf(sf(cv1,j,0),w1,1);ws=[j,w1]
  a,b,c,d,e,f,g,h=s
  for r in range(2,10):
   t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[9-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  bL=tuple(ws)+ML[10:];bR=tuple(ws)+MR[10:]
  w16=(s1(bL[14])+bL[9]+s0(bL[1])+bL[0])&M
  if (w16&3)==(w16c&3):
   ht+=1;hL=cr(cr(cv1,bL,46),PAD,46);hR=cr(cr(cv1,bR,46),PAD,46)
   if ((hL[7]^hR[7])&mk)==0:
    return struct.pack(">32I",*b0,*bL).hex(),struct.pack(">32I",*b0,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":int((a,b,c,d)==tuple(sa[:4])),"mask_hit_ok":int(((hL[7]^hR[7])&mk)==0),"complete":int(dr>0)}
 mf=int(dr==0)
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":mf,"mask_hit_ok":mf,"complete":int(dr>0)}
def cp(WL,WR):
 dw21=WL[21]^W21R
 k6ok=((dw21&(~K6S&M))==0 and ((dw21>>2)&1)==((dw21>>21)&1) and ((dw21>>2)&1)==((dw21>>30)&1) and ((dw21>>4)&1)==((dw21>>23)&1))
 return int(all(WL[t]==WR[t] for t in range(10)) and WL[10]==W10 and ((WR[10]-WL[10])&M)==DW10 and WL[14]==W14 and ((WR[16]-WL[16])&M)==DW16 and ((WR[17]-WL[17])&M)==DW17 and ((WR[18]-WL[18])&M)==DW18 and WL[19]==W19 and ((WR[19]-WL[19])&M)==DW19 and ((WR[20]-WL[20])&M)==DW20 and k6ok and ((WR[21]-WL[21])&M)==DW21 and ((WR[22]-WL[22])&M)==D and ((WR[31]-WL[31])&M)==D and all(WL[t]==WR[t] for t in range(23,31)))
ct=lambda WL,WR:int(all(WL[t]==WR[t] for t in range(32,46)))
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,46);r31k=r31_ok();out=[]
 W16,W17,W18,W20,W21,W22=WR0[16],WR0[17],WR0[18],WR0[20],WR0[21],WR0[22]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,46);sk=int(cp(WL,WR) and ct(WL,WR));L=SL;R=SR
   s23=int(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[3]^R[3])==D))
   s24=s31=s32=0
   for r in range(23,46):
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==23: s24=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==30: s31=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    if r==31: s32=int(L==R)
   obs={"fips_sched_dw_ok":sk,"s23_core_ok":s23,"s24_r23_det_ok":s24,"s31_only_h_msb":s31,"s32_r31_cancel_eq":s32,"s46_quiet_tail_eq":int(L==R),"r31_cal_wit_ok":r31k}
  else:
   w23,w24,w25=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR)
   w9=(w25-s1(w23)-W18-s0(ml[10]))&M;w8=(w24-s1(W22)-W17-s0(w9))&M;w7=(w23-s1(W21)-W16-s0(w8))&M
   w6=(W22-s1(W20)-ml[15]-s0(w7))&M;w5=(W21-s1(W19)-ml[14]-s0(w6))&M;w4=(W20-s1(W18)-ml[13]-s0(w5))&M
   w3=(W19-s1(W17)-ml[12]-s0(w4))&M;w2=(W18-s1(W16)-ml[11]-s0(w3))&M;w1=(W17-s1(ml[15])-ml[10]-s0(w2))&M
   w0=(W16-s1(ml[14])-w9-s0(w1))&M
   ml[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9];mr[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9]
   WL=ex(ml,46);WR=ex(mr,46);pk=cp(WL,WR);tk=ct(WL,WR);f31=int(((s1((WL[31]+D)&M)-s1(WL[31]))&M)==IMG31)
   obs={"prefix_dw_0_31_ok":pk,"in_f31":f31,"tail_32_45_ok":tk,"f31_iff_tail_ok":int(pk and tk==f31)}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16),W16);obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v4_fips_s32_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
