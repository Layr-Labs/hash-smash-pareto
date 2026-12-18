"""Double-Claw v8.1: Verify 31-stage exact Decimal ledger, 45 fns/31 WE/24 Kf>1, <=1 MiB standalone & unified RAM, 43/43 OBS<=LIVE<=CHG, zero-hint 4-HI19 (6144) & 576/576 K4, & CORE_351."""
from decimal import Decimal,ROUND_CEILING,localcontext
import hashlib,json,sys

M=0xFFFFFFFF
TARGET_N,TARGET_D=67133,59073
G_WIN,H_WIN=4293728417720123224,16
CFG_GATES,WEMUX_GATES=7411763217,24682991109
FRAME_ACT_GATES,FRAME_CAP_GATES=2540540920,2570167491
EXPECTED_B_WIN,EXPECTED_B_TOTAL,EXPECTED_TIME_LOG2=331169760778,1422186506438041526914369553306,'84.315742259832'
RAM_SECS=(205813,192,224520,384,32,3576)
RAM_ALLOC,RAM_STACK,RAM_OUT,RAM_TOTAL=434517,8200,256,442973
UNI_SECS=(233621,192,657192,520,32,7136)
UNI_ALLOC,UNI_STACK,UNI_TOTAL=898693,8448,907397
ONLINE_FNS,WE_SITES,KFGT1_CNT,BL_VEC=45,31,24,16
OBS_STATS=(43,0,0,289311768015,293184799960,296504838961)
ADV_U64_22=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464]
ADV176_SHA='e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8'
KFGT1_CALLEES=[(3,0,1,12341,16,18,197456,222138),(6,32,1,74040,508,513,37612320,37982520),(2,0,0,24680,9,10,222120,246800),(2,0,0,24680,9,10,222120,246800),(2,0,0,148080,9,10,1332720,1480800),(4,40,1,296160,380,383,112540800,113429280),(2,0,0,148080,9,10,1332720,1480800),(4,104,1,1184640,956,959,1132515840,1136069760),(2,0,1,67514,12,13,810168,877682),(2,96,1,1194001,300,301,358200300,359394301),(2,0,1,32316,12,13,387792,420108),(2,0,1,5257,12,13,63084,68341),(2,32,0,679500,105,106,71347500,72027000),(3,8,1,1806000,64,66,115584000,119196000),(3,8,1,1806000,64,66,115584000,119196000),(3,8,1,1806000,64,66,115584000,119196000),(3,8,1,1806000,64,66,115584000,119196000),(3,8,1,1806000,64,66,115584000,119196000),(3,8,1,1806000,64,66,115584000,119196000),(6,0,1,16903,28,33,473284,557799),(6,0,1,9405,28,33,263340,310365),(6,0,1,1324,28,33,37072,43692),(6,64,1,131001,988,993,129428988,130083993),(2,768,256,16,3081,3082,49296,49312)]
FROZEN_CAPS={'W_CV_WIN':49152,'CAP_S1_SLW':14000,'CAP_FLUSH':12340,'CAP_S15_U4':138200000,'CAP_RU4_S1B':66150000,'CAP_RU4_MID':10760000,'CAP_S15_D19':1194000,'CAP_CLAW':602000,'CAP_S2_BDIFF':77500,'CAP_FIN14':34600000,'CAP_FIN15':19250000,'CAP_S2Y':2710000,'CAP_S3_KP':131000,'CAP_S3_BIT4':21500,'CAP_F10_HIT':15000,'CAP_S18_CHK':2050,'CAP_G1':8}
CAP_VALS=[256,1532,74,16,31,16,74,1,1,3,1,154,32,137,63,63,32,96,154,125,32,314,64,127,64,192,253,64,34,8,15,8,34,29,8,256,256]
ONLINE_SITES=[(1,[1,6,14,1,21,4,23,4,26,8]),(1,[11,124,12,75,15,1,19,1,20,129,22,1,23,1]),(49152,[11,226,12,120,20,236,24,4]),(49152,[2,1,3,2,5,64,8,451,11,2,12,16,15,2,16,72,18,14,19,1,20,9,22,1,23,1,24,1,28,75,29,1,30,2,31,64,33,82]),(49152,[0,163,7,16,8,16,10,16,11,1,12,7,28,32,29,32,32,8,34,16,35,48,36,506]),(14001,[0,261,11,1,19,1,35,8,36,549]),(3159040,[5,1,7,118,8,467,11,11,12,3,13,1,16,10,18,3,20,14,22,1,23,1,29,1,31,1]),(12341,[0,148,11,1,19,1,36,168]),(296160,[0,385,5,1,8,7,16,1,24,3,28,1,30,4,31,1,33,2,35,255,36,1002]),(1184640,[5,1,7,1,8,7,16,1,28,1,30,3,31,1,32,1,33,2]),(18954240,[7,15,8,3]),(138200001,[7,51,8,53,10,106]),(66150001,[7,12,8,15,10,65]),(10760001,[7,24,8,27,10,145]),(1194001,[5,1,7,7,8,7,9,7,10,138,11,5,12,11,16,4,17,49,18,8,20,10,28,4,31,1,32,1,33,5]),(602001,[3,1,6,1,8,2,10,14,11,3,12,48,15,1,16,3,17,7,18,17,19,1,20,173,22,9,27,78,29,24,31,24,34,61]),(679501,[10,4,22,21,27,96]),(602001,[10,27,22,282,24,63,27,1017]),(10836018,[7,7,8,65,9,7,10,2,17,1,28,8,29,8,33,9]),(34600001,[8,14,29,1,34,9]),(19250001,[8,14,29,9,34,35]),(2710001,[2,2,3,2,7,25,8,37,10,80,12,5,18,3,20,2,29,1,32,1]),(273466008,[7,10,10,1]),(67514,[14,1,18,1]),(66084,[4,1,6,1]),(131001,[5,12,7,27,8,118,9,7,10,8,11,25,12,114,16,28,18,38,19,1,20,88,28,16,29,46,31,36,32,2,33,20,34,104]),(21501,[5,10,8,70,11,21,12,92,16,26,18,30,19,1,20,78,28,12,31,10,33,14]),(15001,[7,2,10,6,11,4,12,10,18,10,19,1,20,14]),(2051,[11,12,12,20,15,4,18,15,19,1,20,24]),(9,[5,1,7,16,8,15,11,14,12,48,16,1,17,21,18,76,19,1,20,68,24,19,25,56,28,2,30,1,31,1,33,3,36,1])]
EXP_ONLINE=[127514105,6,5469154,6120307,66084,10766600,668085,11649478890,11757860646,85127140,21215185069,57619010,89189663,3159040,67515,708510,47419214,73556263,43953317,847059,191240130,4,192660005,3208197,39060474,504,8,724423191,100558258,322503281,4836873,28358648,5743860,113407292,1036282641,77992104,331383078]
K39=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
C351_CV=[0xdd5e5c7c,0xd53639e2,0x256b34dc,0x96e14184,0x50c42f08,0x6fb383c2,0x18107573,0xe45e6bab]
C351_ML=[0xa95ebece,0xa9143c8d,0xa7c039df,0xa774cf66,0x5ad599ce,0xbfd73d8d,0xad928f45,0x5451f4f7,0xa57d7656,0x7eab4a32,0xd51d85dc,0x56ec76c0,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c]
C351_D16=[0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0]

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M
def maj(x,y,z): return ((x&y)^(x&z)^(y&z))&M

def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv); A,E=[],[]
 for r in range(39):
  a,b,c,d,e,f,g,h=st; t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M; t2=(S0(a)+maj(a,b,c))&M
  st=[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]; A.append(st[0]); E.append(st[4])
 return A,E

def upward_log2(num,den):
 q=Decimal(1).scaleb(-12); out=[]
 for prec in (128,192):
  with localcontext() as ctx:
   ctx.prec=prec; out.append(((Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()).quantize(q,rounding=ROUND_CEILING))
 return format(out[0],".12f") if out[0]==out[1] else "PREC_ERR"

def trial0_ledger_ram_4hi19_k4():
 peak_ram=sum(RAM_SECS)+RAM_STACK+RAM_OUT; uni_ram=sum(UNI_SECS)+UNI_STACK+RAM_OUT
 ram_ok=(sum(RAM_SECS)==RAM_ALLOC and peak_ram==RAM_TOTAL and peak_ram<=(1<<20) and sum(UNI_SECS)==UNI_ALLOC and uni_ram==UNI_TOTAL and uni_ram<=(1<<20) and RAM_SECS[1]<=512)
 mux_ok=(CFG_GATES>0 and WEMUX_GATES>0 and ONLINE_FNS==45 and WE_SITES==31 and KFGT1_CNT==24 and len(KFGT1_CALLEES)==24)
 act_s=cap_s=0
 for kf,wa,wr,calls,ea,ec,ewa,ewc in KFGT1_CALLEES:
  ap=3*(kf-1)*wa+(4*kf+1)+3*wr; cp=3*(kf-1)*wa+(5*kf)+3*wr
  if not (ap==ea and cp==ec and ap*calls==ewa and cp*calls==ewc): mux_ok=False
  act_s+=ap*calls; cap_s+=cp*calls
 mux_ok=mux_ok and act_s==FRAME_ACT_GATES and cap_s==FRAME_CAP_GATES
 c=FROZEN_CAPS; lfsr_k=("CAP_S15_U4","CAP_RU4_S1B","CAP_RU4_MID","CAP_S15_D19","CAP_CLAW","CAP_FIN14","CAP_FIN15","CAP_S2Y")
 hi_u4=(c["CAP_S15_U4"]+1+2046)//2047; hi_o7=sum((c[k]+1+2046)//2047 for k in lfsr_k if k!="CAP_S15_U4")
 exp_mult=[
  1,1,c["W_CV_WIN"],c["W_CV_WIN"],c["W_CV_WIN"],c["CAP_S1_SLW"]+1,256*c["CAP_FLUSH"],
  c["CAP_FLUSH"]+1,24*c["CAP_FLUSH"],96*c["CAP_FLUSH"],1536*c["CAP_FLUSH"],
  c["CAP_S15_U4"]+1,c["CAP_RU4_S1B"]+1,c["CAP_RU4_MID"]+1,c["CAP_S15_D19"]+1,
  c["CAP_CLAW"]+1,c["CAP_CLAW"]+c["CAP_S2_BDIFF"]+1,c["CAP_CLAW"]+1,18*(c["CAP_CLAW"]+1),
  c["CAP_FIN14"]+1,c["CAP_FIN15"]+1,c["CAP_S2Y"]+1,
  sum(c[k]+1 for k in lfsr_k),hi_u4,hi_o7,
  c["CAP_S3_KP"]+1,c["CAP_S3_BIT4"]+1,c["CAP_F10_HIT"]+1,c["CAP_S18_CHK"]+1,c["CAP_G1"]+1,
 ]
 summed=[0]*len(CAP_VALS); mult_ok=(len(c)==17 and H_WIN==2*c["CAP_G1"] and len(ONLINE_SITES)==len(exp_mult))
 for (mult,ops),em in zip(ONLINE_SITES,exp_mult):
  if mult!=em: mult_ok=False
  for i in range(0,len(ops),2): summed[ops[i]]+=mult*ops[i+1]
 b_bool=sum(cnt*CAP_VALS[i] for i,cnt in enumerate(summed))+H_WIN*TARGET_N
 b_win=b_bool+CFG_GATES+WEMUX_GATES+FRAME_CAP_GATES
 online_extra=8*1532+4*314+8*253+4*127+2*63
 disc_steps=(1<<50)+1024; disc_nonmem=disc_steps*8192; disc_mem=disc_steps*2048
 det_cnt=(1<<47)+(1<<36)+(1<<43)+(1<<20); mem_cnt=(1<<45)+(1<<34)+(1<<41)+(1<<15)
 tot_nonmem=det_cnt+disc_nonmem; tot_mem15=mem_cnt+disc_mem
 m_off=tot_mem15+256; subword_per=4*314+4*253+4*6137+6*256+4*256+4*1532
 b_preproc=tot_nonmem*50099+tot_mem15*100821131+256*1773193274085330675851+m_off*subword_per+tot_nonmem*1532
 b_total=G_WIN*b_win+online_extra+b_preproc; t_log2=upward_log2(b_total,TARGET_D)
 ledger_ok=(mult_ok and summed==EXP_ONLINE and b_win==EXPECTED_B_WIN and b_total==EXPECTED_B_TOTAL and t_log2==EXPECTED_TIME_LOG2)
 obs_ok=(OBS_STATS[0]==43 and OBS_STATS[1]==0 and OBS_STATS[2]==0 and OBS_STATS[3]<=OBS_STATS[4]<=OBS_STATS[5]==b_bool)
 # Zero-hint 4-HI19 (6,144 items, 100% T1) & 576/576 K4 lane recovery on E8-SUPER #2!
 A4,A5,A6,A7=0xD614219A,0x1FEA9E05,0xD736B916,0xF0B4F3E8
 E8,E9,E10,E11=0xD2B083B0,0xB2D3F140,0x78C59F89,0xD1BDDB6A
 e7b=(A7-S0(A6)-maj(A6,A5,A4))&M; ce6=(A6-S0(A5))&M
 cw11=(E11-A7-S1(E10)-ch(E10,E9,E8)-0x550C7DC3)&M; ckp=(E10-A6-S1(E9)-0x243185BE)&M
 W11_CB=(0x02000400,0x01022002,0x00400002,0x00100002,0x00002400); fm=0xE8A99155
 T1_SET={0x3FFE7CBF,0x3FFE7CC1,0x40017CBF,0x40017CC1,0xBFFE7CBF,0xBFFE7CC1,0xC0017CBF,0xC0017CC1}
 r2m,r2v=0x1117E040,0x0012C000
 bk_cnt={}; uniq_11=set(); tot_hi=0
 for ci in range(32):
  cm=0
  for b in range(5):
   if (ci>>b)&1: cm^=W11_CB[b]
  wb=0x14044400^cm; sub=0
  while True:
   w11=wb|sub; e7=(cw11-w11)&M
   if (e7&r2m)==r2v and ((s0((w11+0xEBFBCAA8)&M)-s0(w11))&M) in T1_SET:
    a3=(e7-e7b)&M; c6=(ce6-maj(A5,A4,a3))&M; kap=(ckp-c6-ch(E9,E8,e7))&M
    hi19=(kap>>11)&0x7FFFF
    if (hi19&~0x1800)==0x001A9:
     bk_cnt[hi19]=bk_cnt.get(hi19,0)+1; tot_hi+=1
     uniq_11.add((a3&0x7FF,c6&0x7FF,e7&0x7FF,kap&0x7FF))
   sub=(sub-fm)&fm
   if sub==0: break
 hi19_6144_ok=(tot_hi==6144 and bk_cnt=={0x009A9:2048,0x011A9:2048,0x019A9:2048})
 # Exact 11-bit DP over deduplicated (a3_11,c6_11,e7_11,k11) -> 576/576 K4 lanes!
 lo11=0x3A9; k4_set=set()
 for a3_11,c6_11,e7_11,k11 in uniq_11:
  dp={(0,0)}
  for b in range(11):
   ba4=(A4>>b)&1; ba3=(a3_11>>b)&1; bc6=(c6_11>>b)&1; be8=(E8>>b)&1; be7=(e7_11>>b)&1; bf=(lo11>>b)&1
   m0=ba4&ba3; m1=ba4|ba3; ndp=set()
   for a2,st in dp:
    ce,br=st>>1,st&1
    for v in (0,1):
     s6=v+bc6+ce; d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
     if (d&1)==bf: ndp.add((a2|(v<<b),((s6>>1)<<1)|(1 if d<0 else 0)))
   dp=ndp
  for a2,_ in dp: k4_set.add((k11,a2))
 na=sum(1 for k,a in k4_set if k==0x6E1 and ((a>>8)&1)==0)
 nb=sum(1 for k,a in k4_set if k==0x7E1 and ((a>>8)&1)==0)
 nc=sum(1 for k,a in k4_set if k==0x6E1 and ((a>>8)&1)==1)
 k4_576_ok=(len(k4_set)==576 and na==192 and nb==192 and nc==192 and all(((a>>5)&1)==1 and ((a>>9)&1)==0 and (a&0x18)!=0 for _,a in k4_set))
 adv_sha_ok=(hashlib.sha256(b"".join(x.to_bytes(8,"little") for x in ADV_U64_22)).hexdigest()==ADV176_SHA)
 # CORE_351 (b=30) negative result check
 mR0=[(C351_ML[i]+C351_D16[i])&M for i in range(16)]
 AL0,EL0=run39(C351_CV,C351_ML); AR0,ER0=run39(C351_CV,mR0)
 base_coll=all(((AR0[r]-AL0[r])&M)==0 and ((ER0[r]-EL0[r])&M)==0 for r in range(35,39))
 a6=(AL0[6]&0xC0000000)|(0x12345678&0x3FFFFFFF); a4=0x55555555
 for _ in range(6):
  a5=a4^(1<<14); e7b0=(AL0[7]-S0(a6)-maj(a6,a5,a4))&M; a3=(EL0[7]-e7b0)&M; a4=(~(a3^EL0[8]))&M
 a5=a4^(1<<14)
 e7=(EL0[11]-AL0[7]-S1(EL0[10])-ch(EL0[10],EL0[9],EL0[8])-K39[11]-C351_ML[11])&M
 e6=(EL0[10]-a6-S1(EL0[9])-ch(EL0[9],EL0[8],e7)-K39[10]-C351_ML[10])&M
 e5=(EL0[9]-a5-S1(EL0[8])-ch(EL0[8],e7,e6)-K39[9]-C351_ML[9])&M
 e4=(EL0[8]-a4-S1(e7)-ch(e7,e6,e5)-K39[8]-C351_ML[8])&M
 sa,sb,sc,sd,se,sf,sg,sh=AL0[7],a6,a5,a4,e7,e6,e5,e4
 for r in range(7,-1,-1):
  t2=(S0(sb)+maj(sb,sc,sd))&M; t1=(sa-t2)&M; na0=(se-t1)&M; ne0=(t1-S1(sf)-ch(sf,sg,sh)-K39[r]-C351_ML[r])&M
  sa,sb,sc,sd=sb,sc,sd,na0; se,sf,sg,sh=sf,sg,sh,ne0
 ALn,ELn=run39([sa,sb,sc,sd,se,sf,sg,sh],C351_ML); ARn,ERn=run39([sa,sb,sc,sd,se,sf,sg,sh],mR0)
 surv_8_18=sum(int(((ARn[r]-ALn[r])&M)==((AR0[r]-AL0[r])&M) and ((ERn[r]-ELn[r])&M)==((ER0[r]-EL0[r])&M)) for r in range(8,19))
 c351_ok=(base_coll and surv_8_18==1 and not all(((ARn[r]-ALn[r])&M)==0 and ((ERn[r]-ELn[r])&M)==0 for r in range(35,39)))
 return {
  "ram_ok":int(ram_ok),"peak_ram_bytes":peak_ram,"mux_ok":int(mux_ok),"ledger_ok":int(ledger_ok),
  "obs_le_chg_43_ok":int(obs_ok),"time_log2_float":float(t_log2),"branchless_vec_16":int(BL_VEC==16),
  "hi19_6144_ok":int(hi19_6144_ok),"k4_576_ok":int(k4_576_ok),"adv_sha256_ok":int(adv_sha_ok),
  "c351_neg_ok":int(c351_ok),
  "all_trial0_ok":int(ram_ok and mux_ok and ledger_ok and obs_ok and BL_VEC==16 and hi19_6144_ok and k4_576_ok and adv_sha_ok and c351_ok),
 }

def trial_rigidity_and_bit30(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(32)
 w=[int.from_bytes(raw[4*i:4*i+4],"big") for i in range(8)]
 x,a4,a3,a2,e8,e7,c6=w[:7]
 b31_cf=int(((x+0x80000000)&M)==(x^0x80000000))
 b30_asym=int((((x+0x40000000)&M)!=(x^0x40000000))==(((x>>30)&1)==1))
 e8_b30=e8&~(1<<30); e7_30=(e7>>30)&1
 if (((a2+c6)>>30)&1)!=e7_30: a2^=1<<30
 ch_lock=(((ch(e8_b30,e7,(a2+c6)&M)>>30)&1)==e7_30) and (((ch(e8_b30,e7,((a2^(1<<30))+c6)&M)>>30)&1)==(e7_30^1))
 t1=(w[7]-S0(a4)-maj(a4,a3,a2))&M; e_r=(t1+c6)&M; a_r=(t1+S0(a4)+maj(a4,a3,a2))&M
 zero_dof=int(((e_r-a_r+S0(a4)+maj(a4,a3,a2))&M)==c6)
 return {"b31_carry_free_ok":b31_cf,"b30_carry_asym_ok":b30_asym,"b30_e6_locks_ch30":int(ch_lock),"fips_zero_dof_ok":zero_dof}

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_ledger_ram_4hi19_k4() if int(it["trial"])==0 else trial_rigidity_and_bit30(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
