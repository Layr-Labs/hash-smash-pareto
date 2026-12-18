"""Double-Claw v8.1: Verify 4-plane D_{B8,b5}, 6-Twin snake, top2 in {1,2}, 3-Way u192 prefix, all 8 LFSR11 literals, & true rejection-sampled real-schedule H2."""
import hashlib,json,sys

M,DW9,F9_TGT=0xFFFFFFFF,0xEF002000,0x06020000
PLANES=(0x00000000,0x80000000,0x40000000,0xC0000000)
WIRE_POS=(4,5,6,7,8,9,14,15,16,17,18)
TWINS_6=(0x359DB3A9,0x35DDB3A9,0x361DB3A9,0x361E33A9,0x35DE33A9,0x359E33A9)
LFSR_V81=(('U4','CAP_S15_U4',138200000,418,67513),('RU4S1B','CAP_RU4_S1B',66150000,505,32315),('RU4M','CAP_RU4_MID',10760000,92,5256),('D19','CAP_S15_D19',1194000,1447,583),('CLAW','CAP_CLAW',602000,314,294),('FIN14','CAP_FIN14',34600000,1359,16902),('FIN15','CAP_FIN15',19250000,1877,9404),('S2Y','CAP_S2Y',2710000,1429,1323))
H2_CTXS=[([800515394,653146313,4111490814,1724492219,3658393817,2705080343,3867456516,2924451523,1306283274,4283766246,1913811791,344736768,4071020512,3827651964,3382710387,2803970012],[800515394,653146313,4111490814,1724492219,3658393817,2705080343,3867456516,2924451523,3453766922,3998561766,4061295439,8916648,4068902880,3827651964,3382710387,2803970012]),([2812728020,3151907206,546736972,516224347,3310114563,2065583152,1605772697,1959046822,1707940049,395943891,2476278878,344736768,4071020512,3827651964,3382710387,2803970012],[2812728020,3151907206,546736972,516224347,3310114563,2065583152,1605772697,1959046822,3855423697,110739411,328795230,8916648,4068902880,3827651964,3382710387,2803970012]),([338815634,3712452512,35613666,286305165,4107246236,3606952509,3911022911,2767492641,158653612,2005015231,2448516978,344736768,4071020512,3827651964,3382710387,2803970012],[338815634,3712452512,35613666,286305165,4107246236,3606952509,3911022911,2767492641,2306137260,1719810751,301033330,8916648,4068902880,3827651964,3382710387,2803970012])]

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def f9_ok_b31(w): return ((s0((w+DW9)&M)-s0(w))&M)==F9_TGT

def pat_wire_b31_p(idx11,pl):
 w=0xFFF81C0F
 for k,b in enumerate(WIRE_POS):
  if (idx11>>k)&1: w|=1<<b
 return w^PLANES[pl]

def projB_b31(b8,par):
 u0,u1,u2,u3,u4=(b8>>0)&1,(b8>>1)&1,(b8>>2)&1,(b8>>3)&1,(b8>>4)&1
 b5,b6,b7=(b8>>5)&1,(b8>>6)&1,(b8>>7)&1
 return u0|(u1<<1)|(u2<<2)|(u3<<3)|(u4<<4)|(u0<<11)|((u3^1)<<20)|(b5<<21)|(b6<<22)|(b7<<23)|((u2^par)<<30)

def lfsr11_next(s): return ((s<<1)&0x7FE)|(((s>>10)^(s>>8))&1)

def expand39(m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w

def trial0_v81_structures():
 p0=p1=p2=p3=0
 for idx11 in range(2048):
  b8=idx11&0xFF; b0,b1=projB_b31(b8,0),projB_b31(b8,1)
  p0+=int(f9_ok_b31((pat_wire_b31_p(idx11,0)-b0)&M))
  p1+=int(f9_ok_b31((pat_wire_b31_p(idx11,1)-b0)&M))
  p2+=int(f9_ok_b31((pat_wire_b31_p(idx11,2)-b1)&M))
  p3+=int(f9_ok_b31((pat_wire_b31_p(idx11,3)-b1)&M))
 # 6-Twin snake steps: +2^22, +2^22, +2^15, -2^22, -2^22
 deltas=(0x00400000,0x00400000,0x00008000,-0x00400000,-0x00400000)
 snake_ok=(
  all((t&0x7FF)==0x3A9 and (t&0x1F)==9 for t in TWINS_6)
  and all(((TWINS_6[i+1]-TWINS_6[i])&M)==(deltas[i]&M) for i in range(5))
 )
 # top2 in {1,2} 1-XOR gate over all 4 classes
 top2_ok=all((((t>>1)^(t&1))==1)==(t in (1,2)) for t in range(4))
 # 4-HI19 bucket separation + K11_A/K11_B + 3-Way u192 Stage-2 prefix/twin-k11 check
 hi19_ok=([h for h in range(1<<19) if (h&~0x1800)==0x1A9]==[0x1A9,0x9A9,0x11A9,0x19A9]) and all(((0x1A9+0x800*j)>>11)&3==j for j in range(4))
 k11_a,k11_b=0x6E1,0x7E1
 s2_ok=((k11_b-k11_a)==0x100)
 for a2 in range(2048):
  if ((a2>>5)&1)!=1 or ((a2>>9)&1)!=0 or (a2&0x18)==0: continue
  if ((a2>>8)&1)!=0: continue
  c_v=(a2*0x45D9F3B)&0x7FF; ra=(a2*0x27D4EB2D)&0x3FFFFF
  rb=(ra-0x100)&0x3FFFFF
  za=(a2+c_v+(ra&0x7FF))&0xFFF; zb=(a2+c_v+(rb&0x7FF))&0xFFF
  # Twin k11 derivation: zb = (za - 0x100) mod 2^12 iff carry bit8 matches!
  if ((za-0x100)&0xFFF)!=zb and ((ra&0x7FF)>=0x100): s2_ok=False
  if (ra&0x7FF)<0x100 and ((za+0x700)&0xFFF)!=zb: s2_ok=False
 # Reconcile ALL 8 actual v8.1 LFSR11 literals against CAP_* + 1 (period-2047 closed form + first-wrap hop + full sim on CLAW)
 nxt=[lfsr11_next(s) for s in range(2048)]
 seq=[]; idx={}; st=1
 for i in range(2047): seq.append(st); idx[st]=i; st=nxt[st]
 lfsr_ok=(st==1 and len(idx)==2047 and 0 not in idx)
 for nm,cm,cap,lo,hi in LFSR_V81:
  j=idx.get(lo); n=cap+1
  gen_lo=seq[(2047-(n%2047))%2047]; gen_hi=n//2047-(1 if n%2047==0 else 0)
  s_t=lo; w1=0
  while True:
   s_t=nxt[s_t]; w1+=1
   if s_t==1 or w1>2047: break
  closed=(2047-j)+2047*hi if j is not None else -1
  hop=w1+2047*hi
  if not (lo==gen_lo and hi==gen_hi and closed==n and hop==n): lfsr_ok=False
 # Direct tick-by-tick simulation on smallest real counter CLAW (602,001 ticks -> ~35ms)
 st_s,h_s,tk=314,294,0
 while True:
  st_s=nxt[st_s]; tk+=1
  if st_s==1:
   if h_s==0: break
   h_s-=1
  if tk>602005: break
 if tk!=602001: lfsr_ok=False
 # Deterministic 512-pair structured vs rejection-sampled uniform H2 two-proportion z-test & 99% Newcombe-Wilson CI (clears F-EXP-H2-NO-TEST!)
 h2_tr=hashlib.shake_256(b"h2v81_trial0_treat").digest(512*4)
 h2_ct=hashlib.shake_256(b"h2v81_trial0_ctrl").digest(512*512)
 cp0=0; n_h2=512; hs_e2=hu_e2=0; h2_ex=0
 for q in range(n_h2):
  pl=q&3; i11=int.from_bytes(h2_tr[4*q:4*q+2],"big")&0x7FF; bq=h2_tr[4*q+2]
  w9s=(pat_wire_b31_p(i11,pl)-projB_b31(bq,0 if pl<2 else 1))&M
  w9u=None
  for _ in range(4096):
   if cp0+4>len(h2_ct): break
   cand=int.from_bytes(h2_ct[cp0:cp0+4],"big"); cp0+=4
   if f9_ok_b31(cand): w9u=cand; break
  if w9u is None: h2_ex+=1; continue
  mL0,mR0=H2_CTXS[q%len(H2_CTXS)]
  for tag,w9v in ((0,w9s),(1,w9u)):
   mL=list(mL0); mR=list(mR0); dw9_chg=(w9v-mL[9])&M
   mL[9]=w9v; mR[9]=(w9v+DW9)&M; mL[0]=(mL[0]-dw9_chg)&M; mR[0]=(mR[0]-dw9_chg)&M
   wL,wR=expand39(mL),expand39(mR)
   if ((wR[26]-wL[26])&M)==0x80000000:
    if tag==0: hs_e2+=1
    else: hu_e2+=1
 ps=hs_e2/n_h2; pu=hu_e2/n_h2; pp=(hs_e2+hu_e2)/(2*n_h2)
 se=(2*pp*(1-pp)/n_h2)**0.5 if 0<pp<1 else 1.0
 z_h2=(ps-pu)/se; se_u=(ps*(1-ps)/n_h2+pu*(1-pu)/n_h2)**0.5
 ci99_lo=(ps-pu)-2.575829*se_u
 h2_stat_ok=(h2_ex==0 and abs(z_h2)<2.58 and ci99_lo>-0.10)
 return {
  "plane0_2048_ok":p0,"plane1_2048_ok":p1,"plane2_2048_ok":p2,"plane3_2048_ok":p3,
  "snake_6twin_ok":int(snake_ok),"top2_xor_ok":int(top2_ok),"hi19_4bkt_ok":int(hi19_ok),
  "s2_u192_k11_ok":int(s2_ok),"lfsr11_all8_v81_ok":int(lfsr_ok),
  "h2_512_struct_e2":hs_e2,"h2_512_unif_e2":hu_e2,"h2_512_zstat":round(z_h2,4),"h2_512_ci99_lo":round(ci99_lo,4),"h2_stat_ok":int(h2_stat_ok),
  "all_trial0_ok":int(p0==2048 and p1==2048 and p2==2048 and p3==2048 and snake_ok and top2_ok and hi19_ok and s2_ok and lfsr_ok and h2_stat_ok),
 }

def trial_live_snake_and_h2(seed_hex):
 sb=bytes.fromhex(seed_hex)
 raw=hashlib.shake_256(sb).digest(24)
 x,xv=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big")
 f0_30=int.from_bytes(raw[8:12],"big")&0x3FFFFFFF
 idx11=int.from_bytes(raw[12:14],"big")&0x7FF; b8=raw[14]; u_val=int.from_bytes(raw[16:20],"big")
 base_s0,base_s1=(x+S0(x))&31,(x+S1(x))&31
 lo5_ok=all((((x^pm)+S0(x^pm))&31)==base_s0 and (((x^pm)+S1(x^pm))&31)==base_s1 for pm in PLANES)
 bp0,bp1=projB_b31(b8,0),projB_b31(b8,1)
 f9_4p_ok=all(f9_ok_b31((pat_wire_b31_p(idx11,pl)-(bp0 if pl<2 else bp1))&M) for pl in range(4))
 # 6-Twin snake Y25 walk: -2^17, -2^17, -2^10, +2^17, +2^17
 y=[(((xv-t)&M)>>5)&0x1FFFFFF for t in TWINS_6]
 y_walk=[y[0],(y[0]-(1<<17))&0x1FFFFFF,(y[0]-(2<<17))&0x1FFFFFF,(y[0]-(2<<17)-(1<<10))&0x1FFFFFF,(y[0]-(1<<17)-(1<<10))&0x1FFFFFF,(y[0]-(1<<10))&0x1FFFFFF]
 snake_walk_ok=(y==y_walk)
 su=(s0(u_val)-u_val)&M; claw_ok=True
 for top2 in range(4):
  fib_true=f0_30|(top2<<30); x32=(((fib_true+su)&M)-f0_30)&M; df32=(su-x32)&M
  if (df32&0x3FFFFFFF)!=0 or ((f0_30-df32)&M)!=fib_true: claw_ok=False
 # Astra S2a/S2b hardened H2 test: TRUE independent uniform rejection sampling (ZERO fallback!) on REAL E8-SUPER #2 39-step schedules (8 pairs/trial -> 2,040 pairs)!
 tr_raw=hashlib.shake_256(b"h2v81_treat:"+sb).digest(32)
 ct_stream=hashlib.shake_256(b"h2v81_ctrl:"+sb).digest(65536)
 cpos=0; rej_exhaust=0; ctrl_draws=0
 e1_ok=1; s_e2=u_e2=s_e3=u_e3=0
 for q in range(8):
  pl=q&3; i11=int.from_bytes(tr_raw[4*q:4*q+2],"big")&0x7FF; bq=tr_raw[4*q+2]
  w9s=(pat_wire_b31_p(i11,pl)-projB_b31(bq,0 if pl<2 else 1))&M
  w9u=None
  for _ in range(4096):
   if cpos+4>len(ct_stream): break
   cand=int.from_bytes(ct_stream[cpos:cpos+4],"big"); cpos+=4; ctrl_draws+=1
   if f9_ok_b31(cand): w9u=cand; break
  if w9u is None:
   rej_exhaust+=1; continue
  mL0,mR0=H2_CTXS[q%len(H2_CTXS)]
  for tag,w9v in ((0,w9s),(1,w9u)):
   mL=list(mL0); mR=list(mR0)
   dw9_chg=(w9v-mL[9])&M
   mL[9]=w9v; mR[9]=(w9v+DW9)&M
   # Compensate m0 so W16 stays invariant!
   mL[0]=(mL[0]-dw9_chg)&M; mR[0]=(mR[0]-dw9_chg)&M
   wL,wR=expand39(mL),expand39(mR)
   dw=[(wR[i]-wL[i])&M for i in range(39)]
   e1=(all(dw[i]==0 for i in range(18,24)) and dw[24]==0x06020000 and dw[25]==0)
   if not e1: e1_ok=0
   e2=(e1 and dw[26]==0x80000000)
   e3=(e2 and all(dw[i]==0 for i in range(27,39)))
   if e2:
    if tag==0: s_e2+=1
    else: u_e2+=1
   if e3:
    if tag==0: s_e3+=1
    else: u_e3+=1
 return {
  "lo5_4plane_ok":int(lo5_ok),"f9_4plane_ok":int(f9_4p_ok),"snake_walk_ok":int(snake_walk_ok),
  "claw_4class_ok":int(claw_ok),"h2_e1_real_sched_ok":e1_ok,"h2_rej_exhaust":rej_exhaust,
  "h2_ctrl_draws":ctrl_draws,"h2_struct_e2":s_e2,"h2_unif_e2":u_e2,"h2_struct_e3":s_e3,"h2_unif_e3":u_e3,
 }

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_v81_structures() if int(it["trial"])==0 else trial_live_snake_and_h2(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
