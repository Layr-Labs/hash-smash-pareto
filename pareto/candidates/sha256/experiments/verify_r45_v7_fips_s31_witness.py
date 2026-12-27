import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=1513483012;W17=4046012389;W18=0x1D2A1F94;W19=0x00030115;W20=0x1108A00A
DW16=0xFFE03000;DW17=0x6883F008;DW18=0x7F33C580;DW19=0x09FE0000;DW20=0xEEFFE000;DW9=0x8DF74862;W9W=1480720430;T10=4074041886;DW14=0xBFFD7CC1;DW13=0xED2FDCDB
T16S1=(DW16-DW9)&M
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
ML=(509658057,4230463925,1588599312,1137096729,2846669115,769608199,1204686177,3185410925,2054258857,1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017)
MR=(509658057,4230463925,1588599312,1137096729,2846669115,769608199,1204686177,3185410925,2054258857,3862513808,563182605,3867185736,1452662822,787111760,4279700668,225454537)
SL=(2719750724,2736022336,195172825,2087301190,561252130,118489602,3039118187,4211327265)
SR=(2719750724,2736022336,699800473,4234784838,561252130,119021570,2501984619,2063844129)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+K[r]+w)&M;t2=(S0(a)+MJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex(m,nr=45):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=45):
 W=ex(blk,nr);s=cv
 for r in range(nr): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def rch4_wit_ok(WL,WR):
 sl=[None]*16;sr=[None]*16;sl[0]=IV;sr[0]=IV
 for r in range(15): sl[r+1]=sf(sl[r],WL[r],r);sr[r+1]=sf(sr[r],WR[r],r)
 if sl[9]!=sr[9]: return 0
 tl={r:(sl[r+1][0]-S0(sl[r][0])-MJ(sl[r][0],sl[r][1],sl[r][2]))&M for r in range(10,15)}
 tr={r:(sr[r+1][0]-S0(sr[r][0])-MJ(sr[r][0],sr[r][1],sr[r][2]))&M for r in range(10,15)}
 dw={r:(WR[r]-WL[r])&M for r in range(10,15)}
 yv={14:(-dw[13])&M,13:(D-dw[12])&M,12:(-DW20-dw[11])&M,11:(-DW19-dw[10])&M}
 ok=1
 for r in (14,13,12,11):
  el_a,el_b,er_a,er_b=sl[r-1][4],sl[r-2][4],sr[r-1][4],sr[r-2][4]
  cel=(tl[r]-S1(sl[r][4])-CH(sl[r][4],el_a,el_b)-K[r])&M;cer=(tr[r]-S1(sr[r][4])-CH(sr[r][4],er_a,er_b)-K[r])&M
  rh=((tr[r-1]-tl[r-1])-(S1(er_a)-S1(el_a))-dw[r-1]-(DW9 if r==14 else 0))&M
  w=WL[r];c1=(el_a&el_b)^((~el_a&M)&((cel-w)&M));c2=(er_a&er_b)^((~er_a&M)&((cer-dw[r]-w)&M))
  if ((c2-c1)&M)!=rh or ((s0((w+dw[r])&M)-s0(w))&M)!=yv[r]: ok=0
  if r==14 and ((s1((w+DW14)&M)-s1(w))&M)!=T16S1: ok=0
 return 1 if (ok and ((s0((WL[10]+dw[10])&M)-s0(WL[10]))&M)==T10 and dw[13]==DW13) else 0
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
 st=s64^6212232515058349109;sa=[]
 for _ in range(8): st=sm(st);sa.append(st&M)
 b0=[]
 for _ in range(16): st=sm(st);b0.append(st&M)
 cv1=cr(IV,b0,45);mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;a,b,c,d,e,f,g,h=sf(cv1,j,0);ws=[j]
  for r in range(1,9):
   t2=(S0(a)+MJ(a,b,c))&M;t1=(sa[8-r]-t2)&M;ws.append((t1-h-S1(e)-CH(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  bL=tuple(ws)+ML[9:];bR=tuple(ws)+MR[9:]
  w16=(s1(bL[14])+bL[9]+s0(bL[1])+bL[0])&M
  if (w16&3)==(W16&3):
   ht+=1;hL=cr(cr(cv1,bL,45),PAD,45);hR=cr(cr(cv1,bR,45),PAD,45)
   if ((hL[7]^hR[7])&mk)==0:
    return struct.pack(">32I",*b0,*bL).hex(),struct.pack(">32I",*b0,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s9_ok":1 if (a,b,c,d)==tuple(sa[:4]) else 0,"mask_hit_ok":1,"complete":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s9_ok":0,"mask_hit_ok":0,"complete":1}
cp=lambda WL,WR:1 if (all(WL[t]==WR[t] for t in range(9)) and WL[9]==W9W and ((WR[9]-WL[9])&M)==DW9 and ((s0(WR[10])-s0(WL[10]))&M)==T10 and WL[14]==0x3F198FFB and ((WR[16]-WL[16])&M)==DW16 and ((WR[17]-WL[17])&M)==DW17 and ((WR[18]-WL[18])&M)==DW18 and ((WR[19]-WL[19])&M)==DW19 and WL[20]==W20 and ((WR[20]-WL[20])&M)==DW20 and ((WR[21]-WL[21])&M)==D and ((WR[30]-WL[30])&M)==D and all(WL[t]==WR[t] for t in range(22,30))) else 0
ct=lambda WL,WR:1 if all(WL[t]==WR[t] for t in range(31,45)) else 0
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,45);dr0=(s1((WR0[30]+D)&M)-s1(WR0[30]))&M;r31k=r31_ok();out=[]
 r16,r17,r18,r19,r20,r21=WR0[16],WR0[17],WR0[18],WR0[19],WR0[20],WR0[21]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0;WR=ex(MR,45);sk=1 if (cp(WL,WR) and ct(WL,WR)) else 0;L=SL;R=SR
   s22=1 if (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[3]^R[3])==D)) else 0
   s23=s30=s31=0
   for r in range(22,45):
    L=sf(L,WL[r],r);R=sf(R,WR[r],r)
    if r==22: s23=1 if (((L[0]-R[0])&M)==D and L[4]==R[4]) else 0
    if r==29: s30=1 if tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D) else 0
    if r==30: s31=1 if L==R else 0
   obs={"fips_sched_dw_ok":sk,"s22_core_ok":s22,"s23_r22_det_ok":s23,"s30_only_h_msb":s30,"s31_r30_cancel_eq":s31,"s45_quiet_tail_eq":1 if L==R else 0,"r31_cal_wit_ok":r31k,"rch4_exact_wit_ok":rch4_wit_ok(WL,WR)}
  else:
   w22,w23,w24=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML);mr=list(MR)
   w8=(w24-s1(w22)-r17-s0(ml[9]))&M;w7=(w23-s1(r21)-r16-s0(w8))&M;w6=(w22-s1(r20)-ml[15]-s0(w7))&M
   w5=(r21-s1(r19)-ml[14]-s0(w6))&M;w4=(r20-s1(r18)-ml[13]-s0(w5))&M;w3=(r19-s1(r17)-ml[12]-s0(w4))&M
   w2=(r18-s1(r16)-ml[11]-s0(w3))&M;w1=(r17-s1(ml[15])-ml[10]-s0(w2))&M;w0=(r16-s1(ml[14])-ml[9]-s0(w1))&M
   ml[:9]=[w0,w1,w2,w3,w4,w5,w6,w7,w8];mr[:9]=[w0,w1,w2,w3,w4,w5,w6,w7,w8]
   WL=ex(ml,45);WR=ex(mr,45);pk=cp(WL,WR);tk=ct(WL,WR);f30=1 if ((s1((WL[30]+D)&M)-s1(WL[30]))&M)==dr0 else 0
   obs={"prefix_dw_0_30_ok":pk,"in_f30":f30,"tail_31_44_ok":tk,"f30_iff_tail_ok":1 if (pk and tk==f30) else 0}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16));obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v7_fips_s31_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
