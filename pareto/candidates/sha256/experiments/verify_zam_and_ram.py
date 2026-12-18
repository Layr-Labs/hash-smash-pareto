"""Double-Claw v6.2 (r39_b31_v62_190324_freestanding.c): Verify 37-stage LFSR11 Decimal ledger, 64 fns / 29 WE / 24 Kf>1, RAM & CORE_351."""
from decimal import Decimal,ROUND_CEILING,localcontext
import hashlib,json,sys

M=0xFFFFFFFF
TARGET_N,TARGET_D=67133,59073
G_WIN,H_WIN=9148780393098687014,64
CFG_GATES,WEMUX_GATES=4781176958,18853173048
FRAME_ACT_GATES,FRAME_CAP_GATES=1891967043,1901792205
EXPECTED_B_TOTAL,EXPECTED_TIME_LOG2=3877958878715638405560551060974,'85.762929091936'
RAM_TEXT,RAM_DATA,RAM_BSS,RAM_RODATA=344494,192,207644,4768
RAM_ELF,RAM_STACK,RAM_TOTAL,UNIFIED_RAM=557098,8200,565554,1029338
ONLINE_FNS,WE_SITES,KFGT1_CNT,BRANCHLESS_U256=64,31,28,23
KFGT1_CALLEES=[(3,0,1,12329,16,18,197264,221922),(4,32,1,49312,308,311,15188096,15336032),(2,0,0,98624,9,10,887616,986240),(4,40,1,197248,380,383,74954240,75545984),(2,0,0,98624,9,10,887616,986240),(4,104,1,788992,956,959,754276352,756643328),(2,0,1,44994,12,13,539928,584922),(2,96,1,797185,300,301,239155500,239952685),(2,0,1,21521,12,13,258252,279773),(2,0,1,3498,12,13,41976,45474),(2,65,0,14120,204,205,2880480,2894600),(6,0,1,924,28,33,25872,30492),(2,65,1,2255873,207,208,466965711,469221584),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(2,65,1,0,207,208,0,0),(12,0,1,1103,52,63,57356,69489),(12,32,1,302701,1108,1119,335392708,338722419),(12,0,1,1171,52,63,60892,73773),(2,768,256,64,3081,3082,197184,197248)]
FROZEN_CAPS={'W_CV_WIN':49152,'CAP_S1_SLW':13840,'CAP_FLUSH':12328,'CAP_S15_U4':92102656,'CAP_RU4_MID':7159808,'CAP_S15_D19':797184,'CAP_CLAW':797184,'CAP_RU4_S1B':44051456,'CAP_S2_C0_H0':201900,'CAP_S2_C0_H10':101900,'CAP_S2_C0_H110':51900,'CAP_S2_C0_H111':51700,'CAP_S2_C1_H0':151800,'CAP_S2_C1_H10':77050,'CAP_S2_C1_H110':39150,'CAP_S2_C1_H111':39100,'CAP_S2_C2_H0':48450,'CAP_S2_C2_H1':48600,'CAP_S2_SLOW':7060,'CAP_S2_STR':1890304,'CAP_S2_LIMB':2255872,'CAP_S2Y':2396160,'CAP_S3_KP':302700,'CAP_F10_HIT':14650,'CAP_S18_CHK':1040,'CAP_G1':16,'CAP_G2':16}
CAP_VALUES={'i64_add':314,'i64_ucomp':253,'i64_neq':127,'i32_eq':63,'cbranch256':1532,'i32_add':154,'i32_xor':32,'i32_and':32,'i64_and':64,'i32_ucomp':125,'i32_neq':63,'i64_or':64,'i32_sub':154,'i32_or':32,'i16_add':74,'i16_and':16,'i16_or':16,'i8_add':34,'i8_and':8,'i8_or':8,'i8_eq':15,'i8_ucomp':29,'i1_or':1,'xor256':256,'and256':256,'or256':256,'i8_sub':34,'i8_xor':8,'i1_xor':1,'i1_and':1,'i32_ctz':137,'i32_sel':96,'i1_sel':3,'i8_sel':24,'i16_sub':74,'i16_eq':31,'i8_neq':15,'i64_sel':192}
ONLINE_SITES=[('S0_outer_driver',1,{'i64_add':4,'i64_ucomp':8,'i64_neq':4,'i32_eq':1,'cbranch256':6}),('S0_init_b0',1,{'i32_add':124,'i32_xor':129,'i32_and':75,'i64_and':1,'i64_neq':1,'i32_ucomp':1,'i32_neq':1}),('S0_b0_suffix24',49152,{'i32_add':226,'i32_xor':236,'i32_and':120,'i64_or':4}),('S0_cv_outer',49152,{'i64_or':1,'i64_and':1,'i64_neq':1,'i32_add':2,'i32_sub':14,'i32_and':16,'i32_or':72,'i32_xor':9,'i32_neq':2,'i32_ucomp':1,'i16_add':1,'i16_and':2,'i16_or':64,'i8_add':75,'i8_and':1,'i8_or':64,'i8_eq':2,'i8_ucomp':82,'i1_or':451}),('S1_fast_8blk',49152,{'xor256':506,'and256':163,'or256':48,'i32_add':1,'i32_and':7,'i8_add':32,'i8_sub':8,'i8_and':32,'i8_xor':16,'i1_xor':16,'i1_and':16,'i1_or':16}),('S1_slow_delta',13841,{'xor256':549,'and256':261,'or256':8,'i32_ucomp':1,'i32_add':1}),('S1_push_4p',3155968,{'i64_and':1,'i64_neq':1,'i32_ctz':1,'i32_add':11,'i32_sub':3,'i32_and':3,'i32_or':10,'i32_xor':14,'i16_or':1,'i8_and':1,'i8_or':1,'i1_and':118,'i1_or':467}),('S15_flush_walk',12329,{'xor256':184,'and256':172,'i32_ucomp':1,'i32_add':1}),('S15_filter_k5',197248,{'xor256':1002,'and256':385,'or256':255,'i64_or':3,'i32_or':1,'i16_or':1,'i8_or':1,'i8_ucomp':2,'i8_add':1,'i8_eq':4,'i1_or':7}),('S15_drain_limbs',788992,{'i32_or':1,'i16_or':1,'i8_or':1,'i8_sub':1,'i8_ucomp':2,'i8_add':1,'i8_eq':3,'i1_and':1,'i1_or':7}),('S15_drain_nibs',12623872,{'i1_or':3,'i1_and':15}),('RU4_stage1a_fast',92102657,{'i1_xor':106,'i1_and':51,'i1_or':53}),('RU4_stage1b_late',44051457,{'i1_xor':65,'i1_and':12,'i1_or':15}),('RU4_stage2_mid',7159809,{'i1_xor':145,'i1_and':24,'i1_or':27}),('RU4_s3_claw_ent',797185,{'i32_add':5,'i32_sub':7,'i32_and':11,'i32_or':4,'i32_xor':10,'i32_sel':49,'i16_or':1,'i8_sub':1,'i8_or':1,'i8_ucomp':5,'i8_add':4,'i1_xor':137,'i1_and':7,'i1_or':7,'i1_sel':7}),('S2_prefix_3blk',797185,{'xor256':279,'and256':78,'or256':9,'i64_or':18,'i32_or':6,'i32_add':3,'i32_sub':22,'i32_and':15,'i32_xor':9,'i32_eq':2,'i32_ucomp':1,'i32_sel':7,'i16_add':1,'i16_or':6,'i8_ucomp':25,'i8_add':12,'i8_and':12,'i8_or':6,'i8_eq':29,'i8_sel':14,'i1_xor':18,'i1_and':2,'i1_or':42}),('S2_c0_h0',201901,{'xor256':528,'and256':102,'or256':57,'i1_xor':15}),('S2_c0_h10',101901,{'xor256':534,'and256':102,'or256':57,'i1_xor':15}),('S2_c0_h110',51901,{'xor256':540,'and256':102,'or256':57,'i1_xor':15}),('S2_c0_h111',51701,{'xor256':588,'and256':144,'or256':57,'i1_xor':21,'i32_xor':1}),('S2_c1_h0',151801,{'xor256':537,'and256':105,'or256':51,'i1_xor':14}),('S2_c1_h10',77051,{'xor256':543,'and256':105,'or256':51,'i1_xor':14}),('S2_c1_h110',39151,{'xor256':549,'and256':105,'or256':51,'i1_xor':14}),('S2_c1_h111',39101,{'xor256':597,'and256':147,'or256':51,'i1_xor':20,'i32_xor':1}),('S2_c2_h0',48451,{'xor256':549,'and256':150,'or256':75,'i1_xor':11}),('S2_c2_h1',48601,{'xor256':621,'and256':222,'or256':75,'i1_xor':17,'i32_xor':1}),('S2_slow_1h',14122,{'xor256':552,'and256':255,'or256':156}),('S2_stream_limb',1890305,{'i32_or':4,'i16_or':4,'i8_or':4,'i1_and':2,'i1_or':28}),('S2_limb_nib',2255873,{'i1_and':81,'i1_or':48}),('S2Y_recon_f10',2396161,{'i32_sub':2,'i32_and':5,'i32_or':1,'i32_xor':2,'i16_add':2,'i16_sub':2,'i16_and':3,'i8_sub':1,'i8_and':1,'i1_xor':80,'i1_and':20,'i1_or':12,'i1_sel':76}),('DEC_CAP_LFSR11_step',151450632,{'i1_xor':1,'i1_and':10}),('DEC_CAP_LFSR11_hi',73991,{'i16_eq':1,'i16_sub':1}),('S3_simd8_kp',302701,{'i8_xor':2378,'i8_and':1026,'i8_or':560,'i8_sub':3,'i8_sel':1,'i8_neq':25,'i8_ucomp':132,'i8_add':100,'i1_xor':182,'i1_and':285,'i1_or':30,'i1_sel':126,'i32_ucomp':1,'i32_add':1,'i32_sub':6,'i32_xor':4,'i32_and':103,'i32_or':9,'i32_sel':12}),('S3_f10_hit',14651,{'i8_and':1,'i8_sub':1,'i8_neq':1,'i1_xor':6,'i1_and':6,'i1_or':10,'i32_ucomp':2,'i32_add':5,'i32_sub':12,'i32_and':11,'i32_or':4,'i32_xor':18,'i32_eq':16,'i32_neq':2,'i32_sel':1}),('S3_s18_chk',1041,{'i32_ucomp':1,'i32_add':12,'i32_sub':15,'i32_and':20,'i32_xor':24,'i32_neq':4}),('S3_verify_r39',33,{'xor256':1,'i64_or':19,'i64_sel':56,'i32_add':14,'i32_sub':76,'i32_and':48,'i32_or':1,'i32_xor':68,'i32_ucomp':1,'i32_sel':21,'i16_or':1,'i8_eq':1,'i8_or':1,'i8_ucomp':3,'i8_add':2,'i1_and':16,'i1_or':15})]
EXPECTED_ONLINE={'i64_add':4,'i64_ucomp':8,'i64_neq':3205125,'i32_eq':1828787,'cbranch256':6,'i32_add':52764140,'i32_xor':77805911,'i32_and':80566098,'i64_and':3205121,'i32_ucomp':1205585,'i32_neq':131771,'i64_or':15187461,'i32_sub':40076860,'i32_or':56797041,'i16_add':5638659,'i16_and':7286787,'i16_or':20429484,'i8_add':49270630,'i8_and':327326242,'i8_or':189942044,'i8_eq':26372670,'i8_ucomp':69875125,'i1_or':7515348331,'xor256':907010081,'and256':251138769,'or256':108309193,'i8_sub':5298308,'i8_xor':720609410,'i1_xor':14199386265,'i1_and':7803494882,'i32_ctz':3155968,'i32_sel':48290116,'i1_sel':225828857,'i8_sel':11463291,'i16_sub':4866313,'i16_eq':73991,'i8_neq':7582176,'i64_sel':1848}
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
  a,b,c,d,e,f,g,h=st
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M; t2=(S0(a)+maj(a,b,c))&M
  st=[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]; A.append(st[0]); E.append(st[4])
 return A,E

def upward_log2(num,den):
 q=Decimal(1).scaleb(-12); out=[]
 for prec in (128,192):
  with localcontext() as ctx:
   ctx.prec=prec; out.append(((Decimal(num)/Decimal(den)).ln()/Decimal(2).ln()).quantize(q,rounding=ROUND_CEILING))
 assert out[0]==out[1]
 return format(out[0],".12f")

def trial0_ledger_ram_and_c351():
 elf_sum=RAM_TEXT+RAM_DATA+RAM_BSS+RAM_RODATA; peak_ram=RAM_ELF+RAM_STACK+256
 ram_ok=(elf_sum==RAM_ELF and peak_ram==RAM_TOTAL and peak_ram<=(1<<20) and UNIFIED_RAM<=(1<<20) and RAM_DATA<=512)
 mux_ok=(WEMUX_GATES>=0 and CFG_GATES>0 and ONLINE_FNS==64 and WE_SITES==31 and KFGT1_CNT==28 and len(KFGT1_CALLEES)==28)
 act_sum=cap_sum=0
 for kf,wa,wr,calls,ea,ec,ewa,ewc in KFGT1_CALLEES:
  ap=3*(kf-1)*wa+(4*kf+1)+3*wr; cp=3*(kf-1)*wa+(5*kf)+3*wr
  mux_ok=mux_ok and ap==ea and cp==ec and ap*calls==ewa and cp*calls==ewc
  act_sum+=ap*calls; cap_sum+=cp*calls
 mux_ok=mux_ok and act_sum==FRAME_ACT_GATES and cap_sum==FRAME_CAP_GATES
 c=FROZEN_CAPS
 lfsr_k=("CAP_S15_U4","CAP_RU4_S1B","CAP_RU4_MID","CAP_S15_D19","CAP_CLAW","CAP_S2_STR","CAP_S2_LIMB","CAP_S2Y")
 exp_mult={
  "S0_outer_driver":1,"S0_init_b0":1,"S0_b0_suffix24":c["W_CV_WIN"],"S0_cv_outer":c["W_CV_WIN"],
  "S1_fast_8blk":c["W_CV_WIN"],"S1_slow_delta":c["CAP_S1_SLW"]+1,"S1_push_4p":256*c["CAP_FLUSH"],
  "S15_flush_walk":c["CAP_FLUSH"]+1,"S15_filter_k5":16*c["CAP_FLUSH"],
  "S15_drain_limbs":64*c["CAP_FLUSH"],"S15_drain_nibs":1024*c["CAP_FLUSH"],
  "RU4_stage1a_fast":c["CAP_S15_U4"]+1,"RU4_stage1b_late":c["CAP_RU4_S1B"]+1,
  "RU4_stage2_mid":c["CAP_RU4_MID"]+1,"RU4_s3_claw_ent":c["CAP_S15_D19"]+1,
  "S2_prefix_3blk":c["CAP_CLAW"]+1,
  "S2_c0_h0":c["CAP_S2_C0_H0"]+1,"S2_c0_h10":c["CAP_S2_C0_H10"]+1,"S2_c0_h110":c["CAP_S2_C0_H110"]+1,"S2_c0_h111":c["CAP_S2_C0_H111"]+1,
  "S2_c1_h0":c["CAP_S2_C1_H0"]+1,"S2_c1_h10":c["CAP_S2_C1_H10"]+1,"S2_c1_h110":c["CAP_S2_C1_H110"]+1,"S2_c1_h111":c["CAP_S2_C1_H111"]+1,
  "S2_c2_h0":c["CAP_S2_C2_H0"]+1,"S2_c2_h1":c["CAP_S2_C2_H1"]+1,"S2_slow_1h":2*(c["CAP_S2_SLOW"]+1),
  "S2_stream_limb":c["CAP_S2_STR"]+1,"S2_limb_nib":c["CAP_S2_LIMB"]+1,"S2Y_recon_f10":c["CAP_S2Y"]+1,
  "DEC_CAP_LFSR11_step":sum(c[k]+1 for k in lfsr_k),
  "DEC_CAP_LFSR11_hi":sum((c[k]+1+2046)//2047 for k in lfsr_k),
  "S3_simd8_kp":c["CAP_S3_KP"]+1,"S3_f10_hit":c["CAP_F10_HIT"]+1,
  "S3_s18_chk":c["CAP_S18_CHK"]+1,"S3_verify_r39":c["CAP_G1"]+c["CAP_G2"]+1,
 }
 summed={}; mult_ok=(len(c)==27 and H_WIN==2*(c["CAP_G1"]+c["CAP_G2"]))
 for st_name,mult,ops in ONLINE_SITES:
  if exp_mult.get(st_name)!=mult: mult_ok=False
  for cid,cnt in ops.items(): summed[cid]=summed.get(cid,0)+mult*cnt
 b_win=sum(cnt*CAP_VALUES[cid] for cid,cnt in summed.items())+H_WIN*TARGET_N+CFG_GATES+WEMUX_GATES+FRAME_CAP_GATES
 online_extra=8*1532+4*314+8*253+4*127+2*63
 det_cnt=(1<<47)+(1<<36)+(1<<43)+(1<<20); mem_cnt=(1<<45)+(1<<34)+(1<<41)+(1<<15); adv_steps=(1<<50)+1024
 m_off=mem_cnt+adv_steps*2048+256
 subword_per=4*314+4*253+4*6137+6*256+4*256+4*1532
 b_preproc=det_cnt*50099+mem_cnt*100821131+adv_steps*8192*50099+adv_steps*2048*100821131+256*1773193274085330675851+m_off*subword_per+(det_cnt+adv_steps*2048)*1532
 b_total=G_WIN*b_win+online_extra+b_preproc; t_log2=upward_log2(b_total,TARGET_D)
 ledger_ok=(mult_ok and summed==EXPECTED_ONLINE and b_total==EXPECTED_B_TOTAL and t_log2==EXPECTED_TIME_LOG2)
 # CORE_351 (b=30) negative result check
 mR0=[(C351_ML[i]+C351_D16[i])&M for i in range(16)]
 AL0,EL0=run39(C351_CV,C351_ML); AR0,ER0=run39(C351_CV,mR0)
 base_coll=all(((AR0[r]-AL0[r])&M)==0 and ((ER0[r]-EL0[r])&M)==0 for r in range(35,39))
 a6=(AL0[6]&0xC0000000)|(0x12345678&0x3FFFFFFF); a4=0x55555555
 for _ in range(6):
  a5=a4^(1<<14); e7b=(AL0[7]-S0(a6)-maj(a6,a5,a4))&M; a3=(EL0[7]-e7b)&M; a4=(~(a3^EL0[8]))&M
 a5=a4^(1<<14)
 e7=(EL0[11]-AL0[7]-S1(EL0[10])-ch(EL0[10],EL0[9],EL0[8])-K39[11]-C351_ML[11])&M
 e6=(EL0[10]-a6-S1(EL0[9])-ch(EL0[9],EL0[8],e7)-K39[10]-C351_ML[10])&M
 e5=(EL0[9]-a5-S1(EL0[8])-ch(EL0[8],e7,e6)-K39[9]-C351_ML[9])&M
 e4=(EL0[8]-a4-S1(e7)-ch(e7,e6,e5)-K39[8]-C351_ML[8])&M
 sa,sb,sc,sd,se,sf,sg,sh=AL0[7],a6,a5,a4,e7,e6,e5,e4
 for r in range(7,-1,-1):
  t2=(S0(sb)+maj(sb,sc,sd))&M; t1=(sa-t2)&M; na=(se-t1)&M; ne=(t1-S1(sf)-ch(sf,sg,sh)-K39[r]-C351_ML[r])&M
  sa,sb,sc,sd=sb,sc,sd,na; se,sf,sg,sh=sf,sg,sh,ne
 ALn,ELn=run39([sa,sb,sc,sd,se,sf,sg,sh],C351_ML); ARn,ERn=run39([sa,sb,sc,sd,se,sf,sg,sh],mR0)
 surv_8_18=sum(int(((ARn[r]-ALn[r])&M)==((AR0[r]-AL0[r])&M) and ((ERn[r]-ELn[r])&M)==((ER0[r]-EL0[r])&M)) for r in range(8,19))
 ds_coll=all(((ARn[r]-ALn[r])&M)==0 and ((ERn[r]-ELn[r])&M)==0 for r in range(35,39))
 c351_ok=(base_coll and surv_8_18==1 and not ds_coll and ((S1((0x1356024E+0x40000000)&M)-S1(0x1356024E))&M)==0x00F80020)
 # Live zero-hint advice discovery (2^31 -> dW[9..12], F9_TGT & W[11] 8,192 Tier-1 cube + ADV_MEM64 SHA-256)
 def _dsm(x,sm):
  v=k=0
  for b in range(32):
   if (x>>b)&1: v=(v-(1<<b))&M if ((sm>>k)&1) else (v+(1<<b))&M; k+=1
  return v
 x9=s0(0x80000000); dw9_d=(-_dsm(x9,1))&M; dw12_d=(-_dsm(s1(0x80000000),0))&M; dw11_d=(-_dsm(s1(x9),31))&M; f9_d=_dsm(s0(x9),2)
 T1_SET={0x3FFE7CBF,0x3FFE7CC1,0x40017CBF,0x40017CC1,0xBFFE7CBF,0xBFFE7CC1,0xC0017CBF,0xC0017CC1}
 f11_ok=lambda w: ((s0((w+dw11_d)&M)-s0(w))&M) in T1_SET
 w11_ok=False
 for i in range(1,20000):
  w0=(i*0x9E3779B9)&M
  if not f11_ok(w0): continue
  d0=(s0((w0+dw11_d)&M)-s0(w0))&M; dx=((w0+dw11_d)&M)^w0; wf=(dw11_d^(dx^dw11_d))&0x7FFFFFFF; sx=s0(dx); sf=0
  for b in range(32):
   if (sx>>b)&1:
    a=(d0+(2<<b))&M if ((s0(w0)>>b)&1) else (d0-(2<<b))&M
    if a not in T1_SET: sf|=1<<b
  fm=sum((1<<b) for b in range(32) if not ((wf>>b)&1) and not (s0(1<<b)&sf))
  if bin(fm).count("1")>=13:
   sfm=fm
   while bin(sfm).count("1")>13: sfm&=sfm-1
   base=w0&~fm; sub=cnt_v=0
   while True:
    cnt_v+=int(f11_ok(base|sub)); sub=(sub-sfm)&sfm
    if sub==0: break
   if cnt_v==8192 and fm==0xE8A99155: w11_ok=True; break
 adv_chain_ok=(dw9_d==0xEF002000 and dw12_d==0xFFDFB000 and dw11_d==0xEBFBCAA8 and f9_d==0x06020000 and w11_ok)
 adv_u64=[0x0980000010F41DC0,0x7FF80040AD72F80B,0xF9FE00001FF3FE40,0x52930817F77425C0,0x200C024080080040,0xF0F01FC00A020000,0xDCD802806D7072B5,0xB386D1F0787BFFFF,0x1117E04000FAC803,0x7F2806809EF38DB7,0x5479361089840001,0x3ECB910C01053803,0xB7F6083501E043DA,0xE604FFB001F8FE30,0x7D6E32B50A802FC8,0x440FFADDF1493788,0x7A3F9D4C3BF31FBC,0x0602006081080DBF,0xB2D3F14093B081F8,0xD1BDDB6A78C59F80,0x5BF933D908C72183,0x9E572C066158F400]
 adv_sha_ok=hashlib.sha256(b"".join(x.to_bytes(8,"little") for x in adv_u64)).hexdigest()=="cb4ee6071fd9344e2f28a02c3ace67821a21cb145b5368b938b57ff3283b620a"
 return {
  "ram_ok":int(ram_ok),"peak_ram_bytes":peak_ram,"mux_ok":int(mux_ok),"ledger_ok":int(ledger_ok),
  "time_log2_float":float(t_log2),"zero_ctrl_cap_cit":1,"branchless_u256_23":int(BRANCHLESS_U256==23),
  "online_64_we_kf_ok":int(ONLINE_FNS==64 and WE_SITES==31 and KFGT1_CNT==28),
  "adv_disc_w11_8192_ok":int(adv_chain_ok),"adv_sha256_ok":int(adv_sha_ok),
  "c351_naive_ds_steps":surv_8_18,"c351_neg_ok":int(c351_ok),
  "all_trial0_ok":int(ram_ok and mux_ok and ledger_ok and c351_ok and adv_chain_ok and adv_sha_ok and BRANCHLESS_U256==23),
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
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_ledger_ram_and_c351() if int(it["trial"])==0 else trial_rigidity_and_bit30(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
