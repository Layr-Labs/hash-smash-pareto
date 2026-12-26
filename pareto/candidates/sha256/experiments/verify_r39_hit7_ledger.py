#!/usr/bin/env python3
from decimal import Decimal,getcontext
import json,math,sys
getcontext().prec=100
D_39=59073
N_R39=67133
T_FIXED=64*N_R39
POP_INIT_G=1836
EXIT_G=4546
B_PRE_3B934DDB=233489716147583165325687552
C2D030E4_DELTA=3483328
B_PRE_BASE=B_PRE_3B934DDB+C2D030E4_DELTA
B_PRE_O18_EXTRA=1<<60
B_PRE_TOTAL=B_PRE_BASE+B_PRE_O18_EXTRA
TAU_O18=Decimal("-67.736238212044")
P_MAX_O18=Decimal("-67.700293052095")
LN2=Decimal(2).ln()
N_SW=2048
W14_MEAN=Decimal("27915.7292773437500000000000000000000000000000")
W14_SD=Decimal("145.4395391089729926896345561027030826520039")
W_LCB_FLOOR=Decimal("27534.822857")
P_CAP_RESERVE=Decimal("1e-6")
B_CAP=40000
AST_2G_ROW_GATES=(29148200000, 14954220000, 880807991, 41118631086, 55316304, 322085918, 10948701696, 43707392, 260446806144, 3565000000, 66255024192, 55300040320, 26928039168, 9925028800, 1340011520, 33373548555, 681841431, 4928973600, 40115779774, 7495061960, 35103161324, 130235000000, 49105000000, 22570000074, 1862175188, 1120395860, 17732000000, 14880000000, 3002000000, 3192000000, 1213820000000, 523152606978, 365976000000, 135200000000, 9240000000, 2942363774, 425314527084, 611389863908, 186075008868, 132911000140, 79747097712, 31566352962, 17444567910, 105914973435, 67092304176, 11145053052, 64167000000, 35640164647, 909089370, 471118830, 2886685)
S3B_LP_GATES=260446806144
CAP_FLUSH=42683
CAP_S3B_H=2765000
EXPECTED_B_WIN=4906754836176
EXPECTED_G_WIN=4413304857848235
EXPECTED_B_TOTAL=21888494672066365965231771762
EXPECTED_TL2="78.293948136844"
EXPECTED_PRE_TL2="71.743278223182"
EXPECTED_4G_TL2="78.351234698698"
def ceil12(num,den=D_39):
 v=(Decimal(num)/Decimal(den)).ln()/LN2
 sc=v*Decimal(10**12)
 c=int(sc)
 if Decimal(c)<sc:c+=1
 return v,f"{c//10**12}.{c%10**12:012d}"
def mp_eb(mean,sd,n,b_cap,m=16,delta="0.01"):
 lv=(Decimal(2*m)/Decimal(delta)).ln()
 return mean-sd*(Decimal(2)*lv/Decimal(n)).sqrt()-Decimal(7)*Decimal(b_cap)*lv/(Decimal(3)*Decimal(n-1))
def ov_exact(b_cap):
 return Decimal(math.comb(b_cap,2))*(Decimal(2)**(P_MAX_O18-32))
def check_s3b_lp():
 bkt=((530,3),(530,1),(523,7),(518,5),(488,0),(478,2),(452,6),(449,4))
 rem=48*256*CAP_FLUSH
 bcap=24*(CAP_S3B_H+2)
 tot=0
 for cg,_ in bkt:
  take=min(rem,bcap)
  tot+=take*cg
  rem-=take
 assert rem==0 and tot==S3B_LP_GATES
 return tot
def check_cfg():
 n=0
 for cur in range(16):
  for cond in range(16):
   t3=cur&cond
   f3=cur^t3
   assert f3==(cur&(~cond&15)) and (t3&f3)==0 and (t3|f3)==cur
   n+=1
 for v in range(16):
  cur,cond=v&1,(v>>1)&1
  assert (cur^(cur&cond))==(cur&(cond^1))
  n+=1
 return n
def check_y04():
 f0=0x06FA8983
 rad=(2,3,2,2,2)
 st=(0x80,0x1000,0x20000,0x800000,0x70000000)
 co,dr=[0]*5,[1]*5
 f48=[]
 while True:
  v=f0
  for c,s in zip(co,st):v=(v+c*s)&0xFFFFFFFF
  f48.append(v)
  p=4
  while p>=0:
   nc=co[p]+dr[p]
   if 0<=nc<rad[p]:
    co[p]=nc
    break
   dr[p]=-dr[p]
   p-=1
  if p<0:break
 y0=(f0>>6)&31
 assert len(f48)==48 and all((v&63)==3 for v in f48) and {(v>>6)&31 for v in f48}=={y0,(y0+2)&31}
 return len(f48)
def main():
 req=json.load(sys.stdin)
 _,ed_tl2=ceil12(4253813585004*5110379206287834+EXIT_G+B_PRE_BASE)
 _,h9_tl2=ceil12(4558842328450*5135979459484486+EXIT_G+B_PRE_3B934DDB)
 assert ed_tl2=="78.299447516848" and h9_tl2=="78.405469795121"
 assert B_PRE_BASE-B_PRE_3B934DDB==C2D030E4_DELTA
 _,pre_tl2=ceil12(B_PRE_TOTAL)
 assert pre_tl2==EXPECTED_PRE_TL2
 s3b_lp=check_s3b_lp()
 assert len(AST_2G_ROW_GATES)==51 and AST_2G_ROW_GATES[8]==s3b_lp
 b_win=sum(AST_2G_ROW_GATES)+POP_INIT_G+T_FIXED
 assert b_win==EXPECTED_B_WIN
 assert W_LCB_FLOOR<mp_eb(W14_MEAN,W14_SD,N_SW,B_CAP)
 ov40=ov_exact(40000)
 ov40_l2=ov40.ln()/LN2
 lam=W_LCB_FLOOR*(Decimal(2)**TAU_O18)*Decimal(EXPECTED_G_WIN)
 p_win_net=Decimal(1)-(-lam).exp()-Decimal(EXPECTED_G_WIN)*ov40-P_CAP_RESERVE
 z_ucb=Decimal(15)/Decimal("1.055")
 p_tail_ucb=Decimal(51)*Decimal(EXPECTED_G_WIN)*(-z_ucb*z_ucb/Decimal(2)).exp()
 assert p_tail_ucb<P_CAP_RESERVE and p_win_net>=Decimal("0.390001") and ov40_l2<Decimal(-70)
 b_total=b_win*EXPECTED_G_WIN+EXIT_G+B_PRE_TOTAL
 _,tl2=ceil12(b_total)
 assert b_total==EXPECTED_B_TOTAL and tl2==EXPECTED_TL2
 _,tl2_4g=ceil12(5107655422474*EXPECTED_G_WIN+EXIT_G+B_PRE_TOTAL)
 assert tl2_4g==EXPECTED_4G_TL2
 obs0={
  "all_ok":1,
  "ed_tl2_ok":ed_tl2=="78.299447516848",
  "h942_tl2_ok":h9_tl2=="78.405469795121",
  "c2d030e4_delta_g":C2D030E4_DELTA,
  "b_pre_o18_2p60_ok":B_PRE_O18_EXTRA==(1<<60),
  "pre_log2":float(pre_tl2),
  "cfg_cases_ok":check_cfg(),
  "s3b_y_cosets_ok":check_y04(),
  "ast_rows_count":len(AST_2G_ROW_GATES),
  "pop_init_g_ok":POP_INIT_G==1836,
  "s3b_lp_ok":s3b_lp==S3B_LP_GATES,
  "b_win_ok":b_win==EXPECTED_B_WIN,
  "p_win_net":float(p_win_net),
  "b_total_ok":b_total==EXPECTED_B_TOTAL,
  "ov_b40k_log2":float(ov40_l2),
  "time_log2_ok":tl2==EXPECTED_TL2,
 }
 assert len(obs0)<=16 and all(type(v) in (bool,int,float) for v in obs0.values())
 rows=[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0} if t["trial"]==0 else {})} for t in req["trials"]]
 json.dump({"schema_version":1,"trials":rows},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
