import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000
W16=0x44000944;W17=0x391C2CCA;W18=0x43EDB8CA;W19=0x77359563;W20=0xB2DE7693;W21=0x011B2504;W22=0xEA6D586F
DW16=0xC00283C1;DW17=0xCBF44658;DW18=0xB48FDFE5;DW19=0x1EED0FBE;DW20=0x812C3E80;DW21=0x09FE0000;DW22=0xEEFFE000
DW10=0xCADA62E5;W10W=0x40CCE525;W14W=0xA9915337;IMG23=0xFFE05000;IMG32=0x001FB000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
ML=(3826797673,1095315312,3599061009,1961454535,3144700410,1575211853,4293306011,1665334221,1998312961,949538635,1087169829,2370280354,2012465334,640460541,2844873527,3430029005)
MR=(3826797673,1095315312,3599061009,1961454535,3144700410,1575211853,4293306011,1665334221,1998312961,949538635,195512330,810550247,4074696420,2471058443,629012948,2768376141)
SL=(2722099038,4279564137,132846972,935942308,563600444,382933940,2062890644,3210338094)
SR=(2722099038,4279564137,637474620,3083425956,563600444,383465908,1525757076,1062854958)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex(m,nr=47):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=47):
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
 x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^0x56364954454D3437;sa=[]
 for _ in range(8): st=sm(st);sa.append(st&M)
 b0=[]
 for _ in range(16): st=sm(st);b0.append(st&M)
 cv1=cr(IV,b0,47);mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;w1=(j*0x9E3779B1)&M;s=sf(sf(cv1,j,0),w1,1);ws=[j,w1]
  a,b,c,d,e,f,g,h=s
  for r in range(2,10):
   t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;t1=(sa[9-r]-t2)&M;ws.append((t1-h-S1(e)-((e&f)^((~e&M)&g))-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  bL=tuple(ws)+ML[10:];bR=tuple(ws)+MR[10:]
  w16=(s1(bL[14])+bL[9]+s0(bL[1])+bL[0])&M
  if (w16&3)==(W16&3):
   ht+=1;hL=cr(cr(cv1,bL,47),PAD,47);hR=cr(cr(cv1,bR,47),PAD,47)
   if ((hL[7]^hR[7])&mk)==0:
    return struct.pack(">32I",*b0,*bL).hex(),struct.pack(">32I",*b0,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":int((a,b,c,d)==tuple(sa[:4])),"mask_hit_ok":int(((hL[7]^hR[7])&mk)==0),"complete":int(dr>0)}
 mf=int(dr==0)
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s10_ok":mf,"mask_hit_ok":mf,"complete":int(dr>0)}
cp=lambda WL,WR:int(all(WL[t]==WR[t] for t in range(10)) and WL[10]==W10W and ((WR[10]-WL[10])&M)==DW10 and WL[14]==W14W and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16 and WL[17]==W17 and ((WR[17]-WL[17])&M)==DW17 and WL[18]==W18 and ((WR[18]-WL[18])&M)==DW18 and WL[19]==W19 and ((WR[19]-WL[19])&M)==DW19 and WL[20]==W20 and ((WR[20]-WL[20])&M)==DW20 and WL[21]==W21 and ((WR[21]-WL[21])&M)==DW21 and WL[22]==W22 and ((WR[22]-WL[22])&M)==DW22 and ((WR[23]-WL[23])&M)==D and ((WR[32]-WL[32])&M)==D and all(WL[t]==WR[t] for t in range(24,32)))
ct=lambda WL,WR:int(all(WL[t]==WR[t] for t in range(33,47)))
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,47);r31k=r31_ok();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,47);sk=int(cp(WL,WR) and ct(WL,WR));L=SL;R=SR
   s24=int(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[3]^R[3])==D))
   s25=s32=s33=0
   for r in range(24,47):
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==24: s25=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==31: s32=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    if r==32: s33=int(L==R)
   obs={"fips_sched_dw_ok":sk,"s24_core_ok":s24,"s25_r24_det_ok":s25,"s32_only_h_msb":s32,"s33_r32_cancel_eq":s33,"s47_quiet_tail_eq":int(L==R),"r31_cal_wit_ok":r31k}
  else:
   w24,w25=struct.unpack_from("<2I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR);w23=WR0[23]
   w9=(w25-s1(w23)-W18-s0(ml[10]))&M;w8=(w24-s1(W22)-W17-s0(w9))&M;w7=(w23-s1(W21)-W16-s0(w8))&M
   w6=(W22-s1(W20)-ml[15]-s0(w7))&M;w5=(W21-s1(W19)-ml[14]-s0(w6))&M;w4=(W20-s1(W18)-ml[13]-s0(w5))&M
   w3=(W19-s1(W17)-ml[12]-s0(w4))&M;w2=(W18-s1(W16)-ml[11]-s0(w3))&M;w1=(W17-s1(ml[15])-ml[10]-s0(w2))&M
   w0=(W16-s1(ml[14])-w9-s0(w1))&M
   ml[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9];mr[:10]=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9]
   WL=ex(ml,47);WR=ex(mr,47);pk=cp(WL,WR);tk=ct(WL,WR);f32=int(((s1((WL[32]+D)&M)-s1(WL[32]))&M)==IMG32)
   obs={"prefix_dw_0_32_ok":pk,"in_f32":f32,"tail_33_46_ok":tk,"f32_iff_tail_ok":int(pk and tk==f32)}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16));obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_fips_s33_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
