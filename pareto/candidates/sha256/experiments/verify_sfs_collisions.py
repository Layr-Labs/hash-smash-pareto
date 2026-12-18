"""Double-Claw v8.1: Replay E8-SUPER #2 39R SFS collisions, exact Robbins-Stirling Decimal CP & EB99.5 + integer-parity MP99 -> Thm 4, S18_E_MASK counterexample & denom-tracked R18 probes."""
from collections import defaultdict
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,localcontext
import hashlib,json,math,sys

M=0xFFFFFFFF
PREC=80
OUTW=Decimal(10)**-25
CLAIMED_TAIL_LB='-73.242864'
CLAIMED_MU1_LB='1323.6907'
DED_EXP='-92.0'
EXPECTED_G_WIN=4173948189794746270
M1A_PASS,M1A_TOT=32768,4294967296
M1B_M,M1B_N19,M1B_N20,M1B_CAP=8192,524288,65536,384
M1B_MEAN,M1B_VAR='25.178711','146.051076'
M2_HITS,M2_TRIALS=18765,1099512119296
PB_N,PB_T,PB_S2,PB_CAP=4096,5482000,7345530206,4096
ST17L_E8S2=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
ST17R_E8S2=[0xc23b42b3,0xc7400365,0x36d3a159,0xb0524249,0xa538c25f,0x64adaa95,0x0d879805,0xab3e0ba9]
K39=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
SFS_WITNESSES=[([3828958229,1567761089,1233699245,1368835219,4169046356,1223800312,1846302307,3027863534],[800515394,653146313,4111490814,1724492219,3658393817,2705080343,3867456516,2924451523,1306283274,4283766246,1913811791,344736768,4071020512,3827651964,3382710387,2803970012],[800515394,653146313,4111490814,1724492219,3658393817,2705080343,3867456516,2924451523,3453766922,3998561766,4061295439,8916648,4068902880,3827651964,3382710387,2803970012],'4ecd96dd64119d2f3772121e3846f0732620c9b4cca62e018b3cedd2243c5500'),([3523566855,4103003178,2000551183,3666801960,2205332271,3129484239,943429024,2572799641],[2812728020,3151907206,546736972,516224347,3310114563,2065583152,1605772697,1959046822,1707940049,395943891,2476278878,344736768,4071020512,3827651964,3382710387,2803970012],[2812728020,3151907206,546736972,516224347,3310114563,2065583152,1605772697,1959046822,3855423697,110739411,328795230,8916648,4068902880,3827651964,3382710387,2803970012],'5545f23ba6884a7a6699c05aacdb1bf7a7558df8eb25168caf7b7806e37a20f2'),([2030078650,3639053197,1216124606,579089503,989165471,1795529574,84290176,3698576565],[338815634,3712452512,35613666,286305165,4107246236,3606952509,3911022911,2767492641,158653612,2005015231,2448516978,344736768,4071020512,3827651964,3382710387,2803970012],[338815634,3712452512,35613666,286305165,4107246236,3606952509,3911022911,2767492641,2306137260,1719810751,301033330,8916648,4068902880,3827651964,3382710387,2803970012],'ee0e09a9b6f4e3f9b657cb35a3732b7637f8d49a754bc5385ae9e3225f493596')]

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M

def _step1(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K39[r]+w)&M; t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]

def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv); A,E=[],[]
 for r in range(39): st=_step1(st,r,w[r]); A.append(st[0]); E.append(st[4])
 return A,E,w,"".join(f"{(cv[i]+st[i])&M:08x}" for i in range(8))

PI_D=Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def ln_fact_b(m):
 dm=Decimal(m)
 base=dm*dm.ln()-dm+(Decimal(2)*PI_D*dm).ln()/Decimal(2)
 return base+Decimal(1)/(Decimal(12)*dm+Decimal(1)),base+Decimal(1)/(Decimal(12)*dm)

def binom_tail_upper(n,k,dp):
 # Rigorous upper bound F_upper(dp) on P(Bin(n,dp)>=k) via Robbins-Stirling + geometric tail cap
 with localcontext() as ctx:
  ctx.prec=PREC
  dq=Decimal(1)-dp; n_hi=ln_fact_b(n)[1]; k_lo=ln_fact_b(k)[0]; nk_lo=ln_fact_b(n-k)[0]
  tk_hi=(n_hi-k_lo-nk_lo+dp.ln()*k+dq.ln()*(n-k)).exp()*(Decimal(1)+OUTW)
  pq=dp/dq; term=Decimal(1); tot=Decimal(1); j=k; eps=Decimal(10)**-22
  for _ in range(200000):
   r=Decimal(n-j)/Decimal(j+1)*pq
   term*=r; tot+=term; j+=1
   r_next=Decimal(n-j)/Decimal(j+1)*pq if j<n else Decimal(0)
   if r_next<Decimal(1) and term<eps*tot:
    return tk_hi*(tot+term*r_next/(Decimal(1)-r_next))*(Decimal(1)+OUTW)
  return Decimal(1)

def exact_r18_2p32_dp(mask,val):
 # Exact 32-bit bit-slice carry-DP over ALL 2^32 W[18] values (ZERO Monte Carlo!)
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,h17L=ST17L_E8S2
 a17R,a16R,a15R,d17R,e17R,e16R,e15R,h17R=ST17R_E8S2
 c18L=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M
 tgt_dch=(0xFFF00040-(a15R-a15L)-(e15R-e15L))&M
 dT1_19=(0xFFF00040-(a15R-a15L))&M
 total=0
 for s9 in (0,1):
  for s18 in (0,1):
   for s29 in (0,1):
    ds0=((1<<9) if s9==0 else -(1<<9))+((1<<18) if s18==0 else -(1<<18))+((1<<29) if s29==0 else -(1<<29))
    tgt_dmj=(0-dT1_19-ds0)&M
    dp={(0,0,0,0,0,0):1}
    for b in range(32):
     ndp=defaultdict(int)
     c18b=(c18L>>b)&1; tc=(tgt_dch>>b)&1; tm=(tgt_dmj>>b)&1
     e17Lb,e17Rb=(e17L>>b)&1,(e17R>>b)&1; e16Lb,e16Rb=(e16L>>b)&1,(e16R>>b)&1
     a17Lb,a17Rb=(a17L>>b)&1,(a17R>>b)&1; a16Lb,a16Rb=(a16L>>b)&1,(a16R>>b)&1
     eb_opts=((val>>b)&1,) if ((mask>>b)&1) else (0,1)
     for (ca,bch,bmj,p9,p18,p29),cnt in dp.items():
      for eb in eb_opts:
       d_ch=(e17Rb if eb else e16Rb)-(e17Lb if eb else e16Lb)-bch
       if (d_ch&1)!=tc: continue
       sa=eb+c18b+ca; aL=sa&1; aR=aL^(1 if b==31 else 0)
       d_mj=((aR&a17Rb)^(aR&a16Rb)^(a17Rb&a16Rb))-((aL&a17Lb)^(aL&a16Lb)^(a17Lb&a16Lb))-bmj
       if (d_mj&1)!=tm: continue
       np9=p9^(aL if b in (11,22,31) else 0)
       np18=p18^(aL if b in (20,31,8) else 0)
       np29=p29^(aL if b in (31,10,19) else 0)
       ndp[(sa>>1,1 if d_ch<0 else 0,1 if d_mj<0 else 0,np9,np18,np29)]+=cnt
     dp=ndp
    for (_,_,_,p9,p18,p29),cnt in dp.items():
     if p9==s9 and p18==s18 and p29==s29: total+=cnt
 return total

def trial0_sfs_stats_and_lean_ce():
 dp_tot=exact_r18_2p32_dp(0,0)
 dp_old9=exact_r18_2p32_dp(0x01053A03,0x00040000)
 dp_s18=exact_r18_2p32_dp(0x01153A43,0x00140040)
 dp_r18_exact_ok=int(dp_tot==131072 and dp_old9==131072 and dp_s18==32768 and dp_s18==M1A_PASS)
 verified=0
 for cv,mL,mR,exp_hex in SFS_WITNESSES:
  AL,EL,WL,hL=run39(cv,mL); AR,ER,WR,hR=run39(cv,mR)
  dw=[(WR[i]-WL[i])&M for i in range(39)]
  ok=(mL!=mR and hL==hR==exp_hex and AL[38]==AR[38] and EL[38]==ER[38] and dw[8]==0x80000000 and dw[9]==0xEF002000 and dw[10]==0x80000000 and dw[11]==0xEBFBCAA8 and dw[12]==0xFFDFB000 and dw[24]==0x06020000 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)) and ((AR[17]-AL[17])&M)==0 and ((ER[18]-EL[18])&M)==0 and ((AR[18]-AL[18])&M)==0x80000000)
  verified+=int(ok)
 with localcontext() as ctx:
  ctx.prec=PREC; ln2=Decimal(2).ln()
  # Mode 1A exact rational: 32,768 / 2^32 = 2^-17.000000
  log2_1a=(Decimal(M1A_PASS)/Decimal(M1A_TOT)).ln()/ln2
  # Mode 1B cluster-valid Maurer-Pontil EB 99.5% (alpha=0.005)
  L1b=(Decimal(2)/Decimal("0.005")).ln()
  pen1b=(Decimal(2)*Decimal(M1B_VAR)*L1b/Decimal(M1B_M)).sqrt()+(Decimal(7)*Decimal(M1B_CAP)*L1b)/(Decimal(3)*Decimal(M1B_M-1))
  rate1b=(Decimal(M1B_MEAN)-pen1b)/Decimal(M1B_N19*M1B_N20)
  log2_1b=rate1b.ln()/ln2
  # Mode 2 rigorous Robbins-Stirling outward-rounded CP 99.5% certificate at p_claim = 2^-25.831495 (ZERO SLACK!)
  p2_claim=(Decimal("-25.831495")*ln2).exp()
  f2_up=binom_tail_upper(M2_TRIALS,M2_HITS,p2_claim)
  cp_m2_cert_ok=int(f2_up<=Decimal("0.005"))
  # Check combined exact <= claimed? We want combined_lcb >= CLAIMED_TAIL_LB (more conservative!)
  # Use outward-certified p2_claim (-25.831495) + exact log2_1a (-17) + exact log2_1b (-30.411369004)
  # Check also p2 at exact -25.831484 (strictly above -25.831495):
  p2_tight=(Decimal("-25.831484")*ln2).exp()
  f2_up_tight=binom_tail_upper(M2_TRIALS,M2_HITS,p2_tight)
  tail_exact_cert_ok=int(cp_m2_cert_ok==1 and f2_up_tight<=Decimal("0.005") and (log2_1a+log2_1b+Decimal("-25.831484"))>=Decimal(CLAIMED_TAIL_LB))
  # Part B exact integer-parity Maurer-Pontil 99% LCB (ZERO SLACK!)
  Q=PB_N*PB_S2-PB_T*PB_T
  parity_ok=int(Q>=0 and ((Q-PB_T)%2)==0)
  dn=Decimal(PB_N); var_pb=Decimal(Q)/(dn*(dn-1)); L99=(Decimal(2)/Decimal("0.01")).ln()
  mp99_exact=(Decimal(PB_T)/dn)-(Decimal(2)*var_pb*L99/dn).sqrt()-(Decimal(7)*Decimal(PB_CAP)*L99)/(Decimal(3)*(dn-1))
  mp99_floor=mp99_exact.quantize(Decimal("0.0001"),rounding=ROUND_FLOOR)
  mp99_ok=int(parity_ok==1 and mp99_exact>=Decimal(CLAIMED_MU1_LB) and mp99_floor==Decimal(CLAIMED_MU1_LB))
  p_win=Decimal(CLAIMED_MU1_LB)*(Decimal(CLAIMED_TAIL_LB)*ln2).exp()-(Decimal(DED_EXP)*ln2).exp()
  g_win=int((Decimal("0.49435")/p_win).to_integral_value(rounding=ROUND_CEILING))
  thm4_ok=int(g_win==EXPECTED_G_WIN)
  # Theorem 4A All-Pairs Within-Window Bonferroni Overlap verification (distinct-CV + same-CV < 2^-92!)
  p_tail=(Decimal(CLAIMED_TAIL_LB)*ln2).exp()
  ded_distinct=Decimal(2050*2049//2)*p_tail*p_tail+Decimal(49152*49151//2)*(Decimal(-256)*ln2).exp()
  ded_same=Decimal(388)*((Decimal(-32)*ln2).exp()*p_tail+p_tail*p_tail)
  ded_cap=(Decimal(DED_EXP)*ln2).exp()
  all_pairs_ovlp_ok=int((ded_distinct+ded_same)<ded_cap and ded_distinct<(Decimal(-125)*ln2).exp() and ded_same<(Decimal(-96)*ln2).exp())
 # Replay Lean-4 kernel-proved S18_E_MASK counterexample (0x03710ff0, 0x37bc9c3b) & clean hit (0x03110fcc, 0x6b4b1614)!
 def _chk_r1819(w18,w19):
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,w19),_step1(s18R,19,w19)
  s20L,s20R=_step1(s19L,20,0),_step1(s19R,20,0)
  r18=((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0
  r19=((s20R[4]-s20L[4])&M)==0xF9FE0000 and ((s20R[0]-s20L[0])&M)==0
  oldm=(s18L[4]&0x01053A03)==0x00040000
  newm=(s18L[4]&0x01153A43)==0x00140040
  return r18,r19,oldm,newm
 ce_r=_chk_r1819(0x03710FF0,0x37BC9C3B); ok_r=_chk_r1819(0x03110FCC,0x6B4B1614)
 lean_ce_ok=int(ce_r==(True,True,True,False) and ok_r==(True,True,True,True))
 return {
  "sfs_39r_verified":verified,"sfs_39r_expected":len(SFS_WITNESSES),"dp_r18_exact_ok":dp_r18_exact_ok,
  "dp_s18_count":dp_s18,"m1a_exact_ok":int(log2_1a==Decimal(-17)),
  "cp995_m2_cert_ok":cp_m2_cert_ok,"tail_lcb_zero_slack_ok":tail_exact_cert_ok,
  "mp99_parity_ok":parity_ok,"mp99_zero_slack_ok":mp99_ok,"mp99_lcb_val":float(mp99_floor),
  "all_pairs_ovlp_ok":all_pairs_ovlp_ok,"thm4_g_win_ok":thm4_ok,"lean_s18_ce_honest_ok":lean_ce_ok,
  "all_trial0_ok":int(verified==len(SFS_WITNESSES) and dp_r18_exact_ok==1 and tail_exact_cert_ok==1 and mp99_ok==1 and all_pairs_ovlp_ok==1 and thm4_ok==1 and lean_ce_ok==1),
 }

def trial_r18_probes_with_denom(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(272)
 e20L,e19L,e18=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big"),int.from_bytes(raw[8:12],"big")
 if (e20L&0x01FE0000)==0: e20L|=1<<17
 e20R=(e20L+0xF9FE0000)&M; xe20=e20L^e20R
 lo17_zero=int((xe20&0x1FFFF)==0); bit25_one=int(((xe20>>25)&1)==1)
 e19R=(e19L+0xFFF00040)&M
 dch21_b0=(ch(e20R,e19R,e18)-ch(e20L,e19L,e18))&1; ds1_20_b0=(S1(e20R)-S1(e20L))&1; de17_b0=(-(ds1_20_b0+dch21_b0))&1
 old_fn=0; cliff_ok=1; r18_denom=0; s18_new_pass=0
 for i in range(64):
  w18=int.from_bytes(raw[16+4*i:20+4*i],"big")
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,0),_step1(s18R,19,0)
  e18_v,a18_v=s18L[4],s18L[0]
  if ((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0:
   r18_denom+=1
   if not (((e18_v&0x01053A03)==0x00040000) and ((a18_v&0x0A020000)==0x02020000)): old_fn+=1
   if (e18_v&0x01153A43)==0x00140040: s18_new_pass+=1
   if ((e18_v>>17)&1)!=0 or ((e18_v>>25)&1)!=0: cliff_ok=0
 return {"lo17_zero_ok":lo17_zero,"xe20_bit25_one":bit25_one,"de17_forced_odd":de17_b0,"old9bit_fn_cnt":old_fn,"s18_cliffs_ok":cliff_ok,"r18_pass_denom":r18_denom,"s18_emask_pass":s18_new_pass}

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_sfs_stats_and_lean_ce() if int(it["trial"])==0 else trial_r18_probes_with_denom(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
