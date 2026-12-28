import hashlib,json,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;D=0x80000000;W16=3529311013;W17=1607086995;W18=0x9D5A24E4;W19=0x0003B055;W20=0x1108A00A
DW16=0xFFE03000;DW17=0x9783F008;DW18=0x7ED3B980;DW19=0x09FE0000;DW20=0xEEFFE000;DW9=0x8FC54466;W9W=2962932950;T10=4050059802;DW14=0x3FFD7CC1;DW13=0xF0CFE4AB
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P);PAD=(D,)+14*(0,)+(0x400,)
ML=(323968653,3934207077,1804187828,3732715118,3040688230,33044210,3521531592,3078632107,2336485581,2962932950,675557094,606392269,738612004,461464904,3481897811,3129956215)
MR=ML[:9]+(1080035644,331622494,2230874461,3224187630,206653939,260507668,2928352735)
SL=(2719220288,2807464776,384449625,1849601855,2719220288,2919385672,931502726,1522786570)
SR=(2719220288,2807464776,889077273,3997085503,2719220288,2919917640,394369158,3670270730)
R31_P="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66"
R31_S="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
R31_M0=R31_P+"f487f04b447ea95bf25a629d5175806b6adb"+R31_S
R31_M1=R31_P+"e48df06bcc6ff94ba8548a9e6275806beadf"+R31_S
R31_DIG="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def sf(st,w,r):a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+K[r]+w)&M;return((t1+S0(a)+MJ(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g)
def ex(m,nr=45):
 W=list(m)
 for t in range(16,nr): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def cr(cv,blk,nr=45):
 W=ex(blk,nr);s=cv
 for r in range(nr): s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def rch4_ok(WL,WR):
 sl=[IV];sr=[IV]
 for r in range(15): sl.append(sf(sl[-1],WL[r],r));sr.append(sf(sr[-1],WR[r],r))
 if sl[9]!=sr[9]: return 0
 tl={r:(sl[r+1][0]-S0(sl[r][0])-MJ(sl[r][0],sl[r][1],sl[r][2]))&M for r in range(10,15)}
 tr={r:(sr[r+1][0]-S0(sr[r][0])-MJ(sr[r][0],sr[r][1],sr[r][2]))&M for r in range(10,15)}
 dw={r:(WR[r]-WL[r])&M for r in range(10,15)};yv={14:(-dw[13])&M,13:(D-dw[12])&M,12:(-DW20-dw[11])&M,11:(-DW19-dw[10])&M};ok=1
 for r in(14,13,12,11):
  ea,eb,ra,rb=sl[r-1][4],sl[r-2][4],sr[r-1][4],sr[r-2][4]
  cel=(tl[r]-S1(sl[r][4])-CH(sl[r][4],ea,eb)-K[r])&M;cer=(tr[r]-S1(sr[r][4])-CH(sr[r][4],ra,rb)-K[r])&M
  rh=((tr[r-1]-tl[r-1])-(S1(ra)-S1(ea))-dw[r-1]-(DW9 if r==14 else 0))&M;w=WL[r]
  if (((((ra&rb)^((~ra&M)&((cer-dw[r]-w)&M)))-((ea&eb)^((~ea&M)&((cel-w)&M))))&M)!=rh) or (((s0((w+dw[r])&M)-s0(w))&M)!=yv[r]): ok=0
  if r==14 and ((s1((w+DW14)&M)-s1(w))&M)!=((DW16-DW9)&M): ok=0
 return int(ok and ((s0((WL[10]+dw[10])&M)-s0(WL[10]))&M)==T10 and dw[13]==DW13)
def r31_ok():
 b0,b1=bytes.fromhex(R31_M0),bytes.fromhex(R31_M1)
 if b0==b1 or b0[:64]!=b1[:64]: return 0
 dg=lambda b:struct.pack(">8I",*cr(cr(cr(IV,struct.unpack(">16I",b[:64]),31),struct.unpack(">16I",b[64:]),31),PAD,31)).hex()
 return int(dg(b0)==dg(b1)==R31_DIG)
def sm(x):x=(x+0x9E3779B97F4A7C15)&N;x=((x^(x>>30))*0xBF58476D1CE4E5B9)&N;x=((x^(x>>27))*0x94D049BB133111EB)&N;return (x^(x>>31))&N
def red(s64,mb,mw):
 st=s64^6212232515058349109;sa=[];b0=[]
 for _ in range(8): st=sm(st);sa.append(st&M)
 for _ in range(16): st=sm(st);b0.append(st&M)
 cv1=cr(IV,b0,45);mk=(1<<mb)-1;ht=dr=0
 for j in range(mw):
  dr+=1;a,b,c,d,e,f,g,h=sf(cv1,j,0);ws=[j]
  for r in range(1,9):
   t2=(S0(a)+MJ(a,b,c))&M;t1=(sa[8-r]-t2)&M;ws.append((t1-h-S1(e)-CH(e,f,g)-K[r])&M);a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  bL,bR=tuple(ws)+ML[9:],tuple(ws)+MR[9:]
  if (((s1(bL[14])+bL[9]+s0(bL[1])+bL[0])&3)==(W16&3)):
   ht+=1;hL=cr(cr(cv1,bL,45),PAD,45);hR=cr(cr(cv1,bR,45),PAD,45)
   if ((hL[7]^hR[7])&mk)==0:
    return struct.pack(">32I",*b0,*bL).hex(),struct.pack(">32I",*b0,*bR).hex(),{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s9_ok":int((a,b,c,d)==tuple(sa[:4])),"mask_hit_ok":1,"complete":1}
 return None,None,{"reduced_mask_bits":mb,"p2_draws":dr,"p2_prefix_hits":ht,"backsolve_s9_ok":0,"mask_hit_ok":0,"complete":1}
cp=lambda L,R:int(L[:9]==R[:9] and L[9]==W9W and ((R[9]-L[9])&M)==DW9 and ((s0(R[10])-s0(L[10]))&M)==T10 and L[14]==0xCF898B53 and ((R[16]-L[16])&M)==DW16 and ((R[17]-L[17])&M)==DW17 and ((R[18]-L[18])&M)==DW18 and ((R[19]-L[19])&M)==DW19 and L[20]==W20 and ((R[20]-L[20])&M)==DW20 and ((R[21]-L[21])&M)==D and ((R[30]-L[30])&M)==D and L[22:30]==R[22:30])
ct=lambda L,R:int(L[31:45]==R[31:45])
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());ev=req.get("event",{});mb=8
 if isinstance(ev,dict) and ev.get("kind")=="digest-xor-mask": mv=int(ev["mask_hex"],16);mb=bin(mv).count("1") if mv else 8
 WR0=ex(ML,45);dr0=(s1((WR0[30]+D)&M)-s1(WR0[30]))&M;r31k=r31_ok();out=[];r16,r17,r18,r19,r20,r21=WR0[16:22]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)))
  if i==0:
   WL,WR=WR0,ex(MR,45);sk=int(cp(WL,WR) and ct(WL,WR));L,R=SL,SR;s22=int(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and (L[3]^R[3])==D);s23=s30=s31=0
   for r in range(22,45):
    L,R=sf(L,WL[r],r),sf(R,WR[r],r)
    if r==22: s23=int(((L[0]-R[0])&M)==D and L[4]==R[4])
    if r==29: s30=int(tuple((L[j]-R[j])&M for j in range(8))==(0,0,0,0,0,0,0,D))
    if r==30: s31=int(L==R)
   obs={"fips_sched_dw_ok":sk,"s22_core_ok":s22,"s23_r22_det_ok":s23,"s30_only_h_msb":s30,"s31_r30_cancel_eq":s31,"s45_quiet_tail_eq":int(L==R),"r31_cal_wit_ok":r31k,"rch4_exact_wit_ok":rch4_ok(WL,WR)}
  else:
   w22,w23,w24=struct.unpack_from("<3I",hashlib.sha256(f"{it['seed']}:{i}".encode()).digest(),0);ml,mr=list(ML),list(MR)
   w8=(w24-s1(w22)-r17-s0(ml[9]))&M;w7=(w23-s1(r21)-r16-s0(w8))&M;w6=(w22-s1(r20)-ml[15]-s0(w7))&M;w5=(r21-s1(r19)-ml[14]-s0(w6))&M
   w4=(r20-s1(r18)-ml[13]-s0(w5))&M;w3=(r19-s1(r17)-ml[12]-s0(w4))&M;w2=(r18-s1(r16)-ml[11]-s0(w3))&M;w1=(r17-s1(ml[15])-ml[10]-s0(w2))&M;w0=(r16-s1(ml[14])-ml[9]-s0(w1))&M
   ml[:9]=mr[:9]=[w0,w1,w2,w3,w4,w5,w6,w7,w8];WL,WR=ex(ml,45),ex(mr,45);pk=cp(WL,WR);tk=ct(WL,WR);f30=int(((s1((WL[30]+D)&M)-s1(WL[30]))&M)==dr0)
   obs={"prefix_dw_0_30_ok":pk,"in_f30":f30,"tail_31_44_ok":tk,"f30_iff_tail_ok":int(pk and tk==f30)}
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(str(it["seed"]))).digest()[:8],"big")
  ma,mbh,ro=red(s64,mb,4096 if i==0 else (1536 if i<20 else 16));obs.update(ro);out.append({"trial":i,"message_a_hex":ma,"message_b_hex":mbh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_fips_s31_witness] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
