"""Pure-Python stdlib 43-round FIPS-180-4 quiet-tail witness (dW[7]=0xffff7ce0, 25b-CG) + R31 calibration + reduced-mask search (0 file reads)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF; N=0xFFFFFFFFFFFFFFFF; D=0x80000000
W16=0xDBDE86CD; W17=0xC5FFA67E; W18=0xFD0C39AD; W19=0x9F925B84
DW16=0x7EABBE80; DW17=0x09FE0000; DW18=0xEEFFE000; DW7=0xFFFF7CE0
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8])
PAD=(D,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
ML=(2539143440,308255405,4170809685,222244622,1197279938,1587104495,424316841,1074320976,449814612,1014308453,2921754231,2590703155,2612780083,2596426528,1188512308,3480780412)
MR=(2539143440,308255405,4170809685,222244622,1197279938,1587104495,424316841,1074287408,3323424259,2569073917,2459293880,3000687331,3686424692,2797997256,1186402868,4030762782)
SL=(2866769600,4145968108,1470698966,4272584955,708271006,1145363373,841290544,3878648045)
SR=(2866769600,4145968108,1975326614,2125101307,708271006,1145895341,304156976,1731164909)
R31_M0="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M1="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32 -n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M
S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M
 t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def sb(st,w,r):
 a1,b1,c1,d1,e1,f1,g1,h1=st; a,b,c,e,f,g=b1,c1,d1,f1,g1,h1
 t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M; t1=(a1 -t2)&M
 return (a,b,c,(e1 -t1)&M,e,f,g,(t1 -S1(e)-((e&f)^((~e&M)&g))-K[r]-w)&M)
def ex(m,nr=43):
 W=list(m)
 for t in range(16,nr):
  W.append((s1(W[t -2])+W[t -7]+s0(W[t -15])+W[t -16])&M)
 return W
def cr(cv,blk,nr=43):
 W=ex(blk,nr); s=cv
 for r in range(nr):s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def r31_ok():
 b0=bytes.fromhex(R31_M0); b1=bytes.fromhex(R31_M1)
 if b0==b1 or b0[:64]!=b1[:64]:return 0
 def dg(b):
  cv=cr(cr(cr(IV,struct.unpack(">16I",b[:64]),31),struct.unpack(">16I",b[64:]),31),PAD,31)
  return struct.pack(">8I",*cv).hex()
 return 1 if (dg(b0)==dg(b1)==R31_DIG) else 0
def sm(x):
 x=(x+0x9E3779B97F4A7C15)&N
 x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N
 x=((x^(x>>27))*0x94D049BB133111EB)&N
 return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^0x56364954454D3433; ts={}
 for i in range(4):
  st=sm(st); tg=((st&3)<<2)|i; sa=[]
  for _ in range(7):st=sm(st); sa.append(st&M)
  ts[tg]=tuple(sa)
 b0=[]
 for _ in range(15):st=sm(st); b0.append(st&M)
 st=sm(st); wb=st&M; s15=IV
 for r in range(15):s15=sf(s15,b0[r],r)
 mk=(1<<mb)-1; ht=dr=0
 for j in range(mw):
  dr+=1; w15=(wb+j)&M; W=ex(b0+[w15],43); s=s15
  for r in range(15,43):s=sf(s,W[r],r)
  cv1=tuple((IV[i]+s[i])&M for i in range(8)); tg=cv1[0]&15
  if tg in ts:
   ht+=1; a,b,c,d,e,f,g,h=cv1; ws=[]; sa=ts[tg]
   for r in range(7):
    t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
    t1=(sa[6 -r]-t2)&M
    ws.append((t1 -h -S1(e)-((e&f)^((~e&M)&g))-K[r])&M)
    a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
   bL=tuple(ws)+ML[7:]; bR=tuple(ws)+MR[7:]
   hL=cr(cr(cv1,bL,43),PAD,43); hR=cr(cr(cv1,bR,43),PAD,43)
   if ((hL[7]^hR[7])&mk)==0:
    b0f=b0+[w15]
    ok_s7=int((a,b,c,d)==sa[:4])
    return (struct.pack(">32I",*b0f,*bL).hex(),struct.pack(">32I",*b0f,*bR).hex(),
      {"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s7_ok":ok_s7,"mask_hit_ok":int(dr>0)})
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s7_ok":int(ht<0),"mask_hit_ok":int(ht<0)}
cp=lambda WL,WR:int([(WR[t]-WL[t])&M for t in range(7)]==[0,0,0,0,0,0,0]
      and ((WR[7]-WL[7])&M)==DW7
      and WL[16]==W16 and ((WR[16]-WL[16])&M)==DW16
      and WL[17]==W17 and ((WR[17]-WL[17])&M)==DW17
      and WL[18]==W18 and ((WR[18]-WL[18])&M)==DW18
      and ((WR[19]-WL[19])&M)==D and ((WR[28]-WL[28])&M)==D
      and all(WL[t]==WR[t] for t in range(20,28)))
ct=lambda WL,WR:int(all(WL[t]==WR[t] for t in range(29,43)))
def main():
 req=json.loads(sys.stdin.read()); ev=req.get("event",{}); mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask":
  mv=int(ev["mask_hex"],16); mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,43); dr0=(s1((WR0[28]+D)&M)-s1(WR0[28]))&M; r31k=r31_ok(); out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL=WR0; WR=ex(MR,43); sk=int(bool(cp(WL,WR) and ct(WL,WR)))
   L=sb(SL,WL[19],19); R=sb(SR,WR[19],19)
   s19=int(sf(L,WL[19],19)==SL and sf(R,WR[19],19)==SR); s21=s28=s29=0
   for r in range(19,43):
    if r==21:s21=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==28:s28=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    L=sf(L,WL[r],r); R=sf(R,WR[r],r)
    if r==28:s29=int(L==R)
   obs={"fips_sched_dw_ok":sk,"s19_backsolve_ok":s19,"s21_r20_det_ok":s21,
                   "s28_only_h_msb":s28,"s29_r28_cancel_eq":s29,"s43_quiet_tail_eq":int(L==R),"r31_cal_wit_ok":r31k}
  else:
   w4,w5,w6=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0)
   ml=list(ML); mr=list(MR); ml[4]=mr[4]=w4; ml[5]=mr[5]=w5; ml[6]=mr[6]=w6
   ml[3]=mr[3]=(W19 -s1(W17)-ml[12]-s0(w4))&M
   ml[2]=mr[2]=(W18 -s1(W16)-ml[11]-s0(ml[3]))&M
   ml[1]=mr[1]=(W17 -s1(ml[15])-ml[10]-s0(ml[2]))&M
   ml[0]=mr[0]=(W16 -s1(ml[14])-ml[9]-s0(ml[1]))&M
   WL=ex(ml,43); WR=ex(mr,43); pk=cp(WL,WR); tk=ct(WL,WR)
   f28=int(((s1((WL[28]+D)&M)-s1(WL[28]))&M)==dr0)
   obs={"prefix_dw_0_28_ok":pk,"in_f28":f28,"tail_29_42_ok":tk,"f28_iff_tail_ok":int(bool(pk and tk==f28))}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16))
  obs.update(ro)
  out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
