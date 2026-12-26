import hashlib
import json
import math
import sys
M32=0xFFFFFFFF
M64=0xFFFFFFFFFFFFFFFF
K40=(
 0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
 0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
 0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
 0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
 0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,
)
IMG=(0x00205000,0x001FD000,0x00203000,0x001FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
B31_DK=0x80000000
RING_CA=0x0B4D133C; RING_CE=0x8AA5001A; RING_APM=0xA2140240
RING_W16_REF=0x9ED25B84; RING_W15_L=0x1F3FF5E3; RING_W14_L=0xC55E8033
RING_DW15=0xEEFFE000; RING_DW14=0x05FE0000; RING_DW13=0x803BC080; RING_DW12=0xFF17F0A2
RING_DW11=0xFFE03000; RING_DW10=0xF3FBBA58; RING_DW9=0x400181BF; RING_DW4=0x7FC43F80
CORE_XA=0xA2140240; CORE_ME4=0x201C2000; CORE_VE4=0x20140000
CORE_M_A19=0x22140240; CORE_A1_19=0x02000040; CORE_A2_19=0x20140200
CORE_M_E20=0x00082200; CORE_E1_20=0x00000200; CORE_E2_20=0x00082000
CORE_M_E19=0x20040200; CORE_E1_19=0x20040200; CORE_E2_19=0x00000000
CORE_DE18=0x7FFFFE00
_PMW=((2627681854,1648671762,(1408468152,4192733529,2371965683,191125685,3533815572,3711400241,603906558,2086995220),(4091233733,1274276098,3038926335,1967360724,1774869100,1841836533,1432452173),(3380528064,2320496810,3796713539,839142478,4112766910,1765754156,1772784236,1826628247,3583851725)),(4067531152,3171008354,(3060303699,2906465956,4236945533,422050634,12174211,1538159350,3307213363,3555833319),(2825574852,280024881,3619416632,2110671982,297753312,693266547,1095485727),(2937067661,1963637450,823613835,3965846632,398289911,1909065414,295668448,678058261,3246885279)),(3413711449,1254038447,(1672196255,2248377222,3135212692,962034842,3239211901,3779271531,3673356879,2874567303),(543993319,896216102,37265798,4190228062,3646424502,2828842966,2756431120),(5311297,1347499319,1059690976,1333506435,1111106373,3988621494,3644339638,2813634680,612863376)),(1443264290,1722683990,(3716023036,2880343747,2203511708,547800253,1762638615,3904235264,2543367274,3729469085),(1181106203,3558953766,69217865,2575405658,2674239962,4078069355,3780775258),(1806622500,2774417644,877222948,4180734810,1143058440,2373799090,2672155098,4062861069,1637207514)))
PARTIAL_MASK_WITNESSES=[((255,255,255,255,0),a,b,s,(0,0,0,0,42238192,1431655765,0)+l+(3311304755,524285411),(0,0,0,0,2185805936)+r+(3411836979,239064547)) for a,b,s,l,r in _PMW]
def rr32(x,n): return ((x >> n)|(x << (32-n)))&M32
def S0(x): return rr32(x,2)^rr32(x,13)^rr32(x,22)
def S1(x): return rr32(x,6)^rr32(x,11)^rr32(x,25)
def s0(x): return rr32(x,7)^rr32(x,18)^(x >> 3)
def CH(e,f,g): return (e&f)^((~e&M32)&g)
def MAJ(a,b,c): return (a&b)^(a&c)^(b&c)
def ds0_add(w,d): return (s0((w+d)&M32)-s0(w))&M32
def sm64_mix(x):
 z=(x+0x9E3779B97F4A7C15)&M64
 z=((z^(z >> 30)) * 0xBF58476D1CE4E5B9)&M64
 z=((z^(z >> 27)) * 0x94D049BB133111EB)&M64
 return (z^(z >> 31))&M64
def trial_rand256(seed64,tid):
 base=seed64^((tid * 0xD1B54A32D192ED03)&M64)
 w0=sm64_mix((base+1)&M64); w1=sm64_mix((base+2)&M64)
 w2=sm64_mix((base+3)&M64); w3=sm64_mix((base+4)&M64)
 return (w0&M32,(w0 >> 32)&M32,w1&M32,(w1 >> 32)&M32,w2&M32,(w2 >> 32)&M32,w3&M32)
def step_round(st,w,k):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M32
 t2=(S0(a)+MAJ(a,b,c))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def verify_partial_witness(wit):
 masks,exp_a0,exp_b0,S4,WL,WR=wit
 m13,m12,m11,m10,mR5=masks
 L=list(S4); R=list(S4)
 for r in range(4,16):
  L=step_round(L,WL[r],K40[r]); R=step_round(R,WR[r],K40[r])
 L=step_round(L,RING_W16_REF,K40[16])
 R=step_round(R,(RING_W16_REF+B31_DK)&M32,K40[16])
 if not (L[0]==R[0] and L[1]==R[1] and L[4]==R[4]): return 0
 if not ((L[0]&CORE_XA)==CORE_XA and (L[1]&CORE_XA)==CORE_XA and (L[4]&CORE_ME4)==CORE_VE4): return 0
 if not ((L[2]&CORE_M_A19)==CORE_A1_19 and (R[2]&CORE_M_A19)==CORE_A2_19 and (L[2]^R[2])==CORE_M_A19): return 0
 if not ((L[3]^R[3])==B31_DK and (L[5]^R[5])==CORE_M_E20 and (L[6]^R[6])==CORE_M_E19): return 0
 if not (((L[7]-R[7])&M32)==CORE_DE18): return 0
 if not (((L[0]-RING_W16_REF)&M32)==RING_CA and ((L[4]-RING_W16_REF)&M32)==RING_CE): return 0
 st=list(S4)
 for step in range(4):
  r=3-step
  a,b,c,d,e,f,g,h=st
  t2=(S0(b)+MAJ(b,c,d))&M32
  t1=(a-t2)&M32
  st=[b,c,d,(e-t1)&M32,f,g,h,(t1-S1(f)-CH(f,g,h)-K40[r])&M32]
 if st[0]!=exp_a0 or st[1]!=exp_b0: return 0
 if ((ds0_add(WL[13],RING_DW13)+RING_DW12)&m13)!=0: return 0
 y12=(ds0_add(WL[12],RING_DW12)+RING_DW11)&M32
 if m12!=0 and not any(((y12+img)&m12)==0 for img in IMG): return 0
 if ((ds0_add(WL[11],RING_DW11)+RING_DW10)&m11)!=0: return 0
 if ((ds0_add(WL[10],RING_DW10)+RING_DW9-B31_DK)&m10)!=0: return 0
 if ((WL[5]^WR[5])&mR5)!=0: return 0
 return 1
def bitwave_lsb_exists(eq):
 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs=eq
 a1_mb_w,a1_mx_w=a1p&a1q,a1p^a1q
 a2_mb_w,a2_mx_w=a2p&a2q,a2p^a2q
 e1_cb_w,e1_ce_w=e1p&e1q,(~e1p)&M32
 e2_cb_w,e2_ce_w=e2p&e2q,(~e2p)&M32
 ca1_w,ca2_w,ce1_w,ce2_w,rhs_w=CA1,CA2,CE1,CE2,rhs
 cur=1 << 32
 for _ in range(32):
  E_lanes=(cur&0xFFFF)|((cur >> 16)&0xFFFF0000)
  O_lanes=((cur >> 16)&0xFFFF)|((cur >> 32)&0xFFFF0000)
  a1_mb=(-(a1_mb_w&1))&0xFFFF; a1_mx=(-(a1_mx_w&1))&0xFFFF
  a2_mb=(-(a2_mb_w&1))&0xFFFF; a2_mx=(-(a2_mx_w&1))&0xFFFF
  e1_cb=(-(e1_cb_w&1))&0xFFFF; e1_ce=(-(e1_ce_w&1))&0xFFFF
  e2_cb=(-(e2_cb_w&1))&0xFFFF; e2_ce=(-(e2_ce_w&1))&0xFFFF
  ba1,ba2,be1,be2,br=ca1_w&1,ca2_w&1,ce1_w&1,ce2_w&1,rhs_w&1
  A0=a1_mb^(a1_mx&(0xFF00^((-ba1)&0xFFFF)))
  B0=e2_cb^(e2_ce&(0xAAAA^((-be2)&0xFFFF)))
  C0=(~(a2_mb^(a2_mx&(0xF0F0^((-ba2)&0xFFFF)))))&0xFFFF
  D0=(~(e1_cb^(e1_ce&(0xCCCC^((-be1)&0xFFFF)))))&0xFFFF
  nxt=0
  for u,A,B,C,D in ((0,A0,B0,C0,D0),(1,A0^a1_mx,B0^e2_ce,C0^a2_mx,D0^e1_ce)):
   p1=A^B; g1=A&B; p2=C^D; g2=C&D
   s0_=p1^p2; c_ab=p1&p2
   k1=g1^g2^c_ab; k2=(g1&g2)|(c_ab&(g1^g2))
   br_m=(-br)&0xFFFF
   p_odd=s0_^br_m; g_sub=((~s0_)&0xFFFF)&br_m
   t1=k1^g_sub; t2=k2^(((~k1)&0xFFFF)&g_sub)
   p_odd32=p_odd|(p_odd << 16); t1_32=t1|(t1 << 16); t2_32=t2|(t2 << 16)
   act=(E_lanes&(~p_odd32&M32))|(O_lanes&p_odd32)
   is_O=O_lanes&p_odd32
   u1=t1_32^is_O; u2=t2_32^(t1_32&is_O)
   hi_e=act >> 16; lo_e=act&0xFFFF
   u1_l=u1&0xFFFF; u2_l=u2&0xFFFF; u1_h=u1 >> 16; u2_h=u2 >> 16
   o0=(lo_e&~u2_l&~u1_l)|(hi_e&u2_h&u1_h)
   o1=(lo_e&~u2_l&u1_l)|(hi_e&~u2_h&~u1_h)
   o2=(lo_e&u2_l&~u1_l)|(hi_e&~u2_h&u1_h)
   o3=(lo_e&u2_l&u1_l)|(hi_e&u2_h&~u1_h)
   nn=(o0&0xFFFF)|((o1&0xFFFF) << 16)|((o2&0xFFFF) << 32)|((o3&0xFFFF) << 48)
   if u==0:
    if ba1==0: nn=(nn|(nn >> 8))&0x00FF00FF00FF00FF
    if ba2==0: nn=(nn|(nn >> 4))&0x0F0F0F0F0F0F0F0F
    if be1==0: nn=(nn|(nn >> 2))&0x3333333333333333
    if be2==0: nn=(nn|(nn >> 1))&0x5555555555555555
   else:
    if ba1==1: nn=((nn|(nn << 8))&0xFF00FF00FF00FF00)&M64
    if ba2==1: nn=((nn|(nn << 4))&0xF0F0F0F0F0F0F0F0)&M64
    if be1==1: nn=((nn|(nn << 2))&0xCCCCCCCCCCCCCCCC)&M64
    if be2==1: nn=((nn|(nn << 1))&0xAAAAAAAAAAAAAAAA)&M64
   nxt |= nn
  if nxt==0: return 0
  cur=nxt
  a1_mb_w >>= 1; a1_mx_w >>= 1; a2_mb_w >>= 1; a2_mx_w >>= 1
  e1_cb_w >>= 1; e1_ce_w >>= 1; e2_cb_w >>= 1; e2_ce_w >>= 1
  ca1_w >>= 1; ca2_w >>= 1; ce1_w >>= 1; ce2_w >>= 1; rhs_w >>= 1
 return 1
def extract_lsbeq_roots(eq,cap=64,max_iters=4096):
 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs=eq
 am1,ax1=a1p&a1q,a1p^a1q; am2,ax2=a2p&a2q,a2p^a2q
 ec1,ee1=e1p&e1q,(~e1p)&M32; ec2,ee2=e2p&e2q,(~e2p)&M32
 reach=[set() for _ in range(33)]; reach[0].add(2)
 trans=[{} for _ in range(32)]
 for b in range(32):
  ba1=(CA1 >> b)&1; ba2=(CA2 >> b)&1; be1=(CE1 >> b)&1; be2=(CE2 >> b)&1; br=(rhs >> b)&1
  m1b=(am1 >> b)&1; m1x=(ax1 >> b)&1; m2b=(am2 >> b)&1; m2x=(ax2 >> b)&1
  c1b=(ec1 >> b)&1; c1e=(ee1 >> b)&1; c2b=(ec2 >> b)&1; c2e=(ee2 >> b)&1
  tb=trans[b]; rb1=reach[b+1]
  for s in reach[b]:
   ca1=(s >> 5)&1; ca2=(s >> 4)&1; ce1=(s >> 3)&1; ce2=(s >> 2)&1; ceq=(s&3)-2
   edges=[]
   for u in (0,1):
    sa1=ba1+u+ca1; sa2=ba2+u+ca2; se1=be1+u+ce1; se2=be2+u+ce2
    sm=((m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))
           - (m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-br+ceq)
    if (sm&1)==0:
     ns=((sa1 >> 1) << 5)|((sa2 >> 1) << 4)|((se1 >> 1) << 3)|((se2 >> 1) << 2)|(((sm >> 1)+2)&3)
     rb1.add(ns); edges.append((u,ns))
   if edges: tb[s]=edges
 if not reach[32]: return []
 valid=[set() for _ in range(33)]; valid[32]=set(reach[32])
 for b in range(31,-1,-1):
  vb1=valid[b+1]; vb=valid[b]
  for s,edges in trans[b].items():
   for _,ns in edges:
    if ns in vb1: vb.add(s); break
 if 2 not in valid[0]: return []
 out=[]; stk=[(0,2,0,0)]; it=0
 while stk and it < max_iters and len(out) < cap:
  it += 1; b,s,idx,acc=stk.pop()
  if b==32: out.append((-acc)&M32); continue
  edges=trans[b].get(s,())
  if idx < len(edges):
   stk.append((b,s,idx+1,acc))
   u,ns=edges[idx]
   if ns in valid[b+1]: stk.append((b+1,ns,0,(acc >> 1)|(u << 31)))
 return out
def build_eq13_from_seed(seed64,tid):
 u0,u1,u2,u3,u4,u5,_=trial_rand256(seed64,tid)
 A16=(RING_CA+RING_W16_REF)&M32; E16=(RING_CE+RING_W16_REF)&M32
 A15=(u0&(~CORE_XA&M32))|RING_APM
 db=u1&(~CORE_M_A19&M32); AL14=db|CORE_A1_19; AR14=db|CORE_A2_19
 gb=u2&(~CORE_M_E20&M32); EL15=gb|CORE_E1_20; ER15=gb|CORE_E2_20
 hb=u3&(~CORE_M_E19&M32); EL14=hb|CORE_E1_19; ER14=hb|CORE_E2_19
 ER13=u4; EL13=(ER13+CORE_DE18)&M32; AL13=u5; AR13=AL13^B31_DK
 T1_16_L=(A16-(S0(A15)+MAJ(A15,AL14,AL13)))&M32; T1_16_R=(A16-(S0(A15)+MAJ(A15,AR14,AR13)))&M32
 AL12=(E16-T1_16_L)&M32; AR12=(E16-T1_16_R)&M32
 EL12=(T1_16_L-S1(EL15)-CH(EL15,EL14,EL13)-K40[16]-RING_W16_REF)&M32
 ER12=(T1_16_R-S1(ER15)-CH(ER15,ER14,ER13)-K40[16]-((RING_W16_REF+B31_DK)&M32))&M32
 T1_15_L=(A15-(S0(AL14)+MAJ(AL14,AL13,AL12)))&M32; T1_15_R=(A15-(S0(AR14)+MAJ(AR14,AR13,AR12)))&M32
 AL11=(EL15-T1_15_L)&M32; AR11=(ER15-T1_15_R)&M32
 EL11=(T1_15_L-S1(EL14)-CH(EL14,EL13,EL12)-K40[15]-RING_W15_L)&M32
 ER11=(T1_15_R-S1(ER14)-CH(ER14,ER13,ER12)-K40[15]-((RING_W15_L+RING_DW15)&M32))&M32
 T1_14_L=(AL14-(S0(AL13)+MAJ(AL13,AL12,AL11)))&M32; T1_14_R=(AR14-(S0(AR13)+MAJ(AR13,AR12,AR11)))&M32
 AL10=(EL14-T1_14_L)&M32; AR10=(ER14-T1_14_R)&M32
 EL10=(T1_14_L-S1(EL13)-CH(EL13,EL12,EL11)-K40[14]-RING_W14_L)&M32
 ER10=(T1_14_R-S1(ER13)-CH(ER13,ER12,ER11)-K40[14]-((RING_W14_L+RING_DW14)&M32))&M32
 T1_13_L=(AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)))&M32; T1_13_R=(AR13-(S0(AR12)+MAJ(AR12,AR11,AR10)))&M32
 AL9=(EL13-T1_13_L)&M32; AR9=(ER13-T1_13_R)&M32
 EL9_b=(T1_13_L-S1(EL12)-CH(EL12,EL11,EL10)-K40[13])&M32
 ER9_b=(T1_13_R-S1(ER12)-CH(ER12,ER11,ER10)-K40[13]-RING_DW13)&M32
 T1_12_L=(AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)))&M32; T1_12_R=(AR12-(S0(AR11)+MAJ(AR11,AR10,AR9)))&M32
 AL8=(EL12-T1_12_L)&M32; AR8=(ER12-T1_12_R)&M32
 T1_11_L=(AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)))&M32; T1_11_R=(AR11-(S0(AR10)+MAJ(AR10,AR9,AR8)))&M32
 AL7=(EL11-T1_11_L)&M32; AR7=(ER11-T1_11_R)&M32
 T1_10_L=(AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)))&M32; T1_10_R=(AR10-(S0(AR9)+MAJ(AR9,AR8,AR7)))&M32
 AL6=(EL10-T1_10_L)&M32; AR6=(ER10-T1_10_R)&M32
 T1_9_L=(AL9-(S0(AL8)+MAJ(AL8,AL7,AL6)))&M32; T1_9_R=(AR9-(S0(AR8)+MAJ(AR8,AR7,AR6)))&M32
 T1_8_Lb=(AL8-S0(AL7))&M32; T1_8_Rb=(AR8-S0(AR7))&M32
 CE8_Lb=(T1_12_L-S1(EL11)-K40[12])&M32; CE8_Rb=(T1_12_R-S1(ER11)-K40[12])&M32
 rhs13=(RING_DW4-(CE8_Rb-CE8_Lb-RING_DW12)+(T1_8_Rb-T1_8_Lb))&M32
 return (AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,(ER9_b-T1_9_R)&M32,(EL9_b-T1_9_L)&M32,ER9_b,EL9_b,rhs13)
def run_organizer_probe(seed_hex):
 seed64 = int.from_bytes(hashlib.sha256(bytes.fromhex(seed_hex)).digest()[:8], "big")
 eq13_hits=0; roots_tot=0; f13_k1=0; f13_k2=0; parity_ok=1
 for tid in range(4):
  eq13=build_eq13_from_seed(seed64,tid)
  h=bitwave_lsb_exists(eq13)
  if h:
   eq13_hits += 1
   rs=extract_lsbeq_roots(eq13,64,4096)
   if not rs: parity_ok=0
   roots_tot += len(rs)
   for w13 in rs:
    e13=(ds0_add(w13,RING_DW13)+RING_DW12)&M32
    if (e13&0x1)==0: f13_k1 += 1
    if (e13&0x3)==0: f13_k2 += 1
 return eq13_hits,roots_tot,f13_k1,f13_k2,parity_ok
RULE_SEEDS=(
 ("H4_V4C_AMEND2B_1225_A0",       "5c02f88f7b10cac4"),
 ("H4_V4C_AMEND2B_1225_A1",       "6437a8fa3a51776d"),
 ("H4_V4C_AMEND2_1225_A2",        "da0a514615df84c2"),
 ("H4_V4C_AMEND2_1225_A3",        "7bf0a314b4b7fbff"),
 ("H4_V4C_AMEND2_1225_A4",        "be5535d05ec93fed"),
 ("H4_V4C_AMEND2_1225_B_R5F6",    "3104c1d31fec74bb"),
 ("H4_V4C_AMEND2C_1225_C3_F11",   "f63a9df0aa035936"),
 ("H4_V4C_AXIS_B_R5SUBSPACE_F6_1225", "9a983b9006659bc0"),
)
A0_A5_RECEIPTS=[(0.0,500000,990,765332,2),(3.646273,4500000,1921,1881021,3),(8.471336,134217728,2554,5550632,10),(13.887872,4473924267,2545,1271459,19),(20.096863,402653184000,1805,158745,79),(22.997003,1006632960000,815,62049,48)]
def verify_rule_seeds_and_h4_glm():
 seeds_ok=1
 for label,exp_hex in RULE_SEEDS:
  if hashlib.sha256(label.encode("ascii")).hexdigest()[:16]!=exp_hex: seeds_ok=0
 ys=[];ses=[];xs=[]
 for x,N,c,sc2,_ in A0_A5_RECEIPTS:
  xs.append(x);ys.append(math.log2(N/c));ses.append(math.sqrt(sc2)/(c*math.log(2.0)))
 ws=[1.0/(s*s) for s in ses];S0=sum(ws);Sx=sum(w*x for w,x in zip(ws,xs));Sy=sum(w*y for w,y in zip(ws,ys))
 Sxx=sum(w*x*x for w,x in zip(ws,xs));Sxy=sum(w*x*y for w,x,y in zip(ws,xs,ys));det=S0*Sxx-Sx*Sx
 al=(Sxx*Sy-Sx*Sxy)/det;bt=(S0*Sxy-Sx*Sy)/det;X32=70.143009
 se32=math.sqrt((Sxx-2.0*X32*Sx+X32*X32*S0)/det)
 axA=al+max(1.0,bt)*X32+2.131847*se32
 R4=(2.0**(ys[0]+xs[-1]-ys[-1]));sig=math.sqrt(ses[0]*ses[0]+ses[-1]*ses[-1])*math.log(2.0)
 dep=max(0.0,-math.log2(R4*math.exp(-1.6448536*sig)))
 ucl=axA+32.003556649397+1.714400000000+dep
 err=abs(ucl-116.472290723226)
 return seeds_ok,round(ucl,6),round(err,12)
def verify_axis_b_r5_subspace_f6():
 rng = int(hashlib.sha256(b"H4_V4C_AXIS_B_R5SUBSPACE_F6_1225").hexdigest()[:16], 16)
 n_roots=0; bad_r5=0; k4=0; k8=0; k12=0
 for wit in PARTIAL_MASK_WITNESSES:
  _,_,_,S4,WL,WR=wit
  A0_s4,E3,E2,E1,E0=S4[3],S4[4],S4[5],S4[6],S4[7]
  t1_l=(E0+S1(E3)+CH(E3,E2,E1)+K40[4]+WL[4])&M32
  t1_r=(E0+S1(E3)+CH(E3,E2,E1)+K40[4]+WR[4])&M32
  EL4=(A0_s4+t1_l)&M32; ER4=(A0_s4+t1_r)&M32
  CE2_L=E2; dW6=(WR[6]-WL[6])&M32
  active=EL4^ER4; free_m=(~active)&M32
  rng=(rng+0x9E3779B97F4A7C15)&M64
  E2_0=sm64_mix(rng)&M32
  rhs_star=(CH(ER4,E3,E2_0)-CH(EL4,E3,E2_0))&M32
  base_e2=E2_0&active
  for _ in range(4096):
   rng=(rng+0x9E3779B97F4A7C15)&M64
   rb=sm64_mix(rng)&M32
   e2=base_e2|(rb&free_m)
   if ((CH(ER4,E3,e2)-CH(EL4,E3,e2))&M32)!=rhs_star:
    bad_r5 += 1
   w6=(CE2_L-e2)&M32
   err=(ds0_add(w6,dW6)+RING_DW14)&M32
   if (err&0xF)==0: k4 += 1
   if (err&0xFF)==0: k8 += 1
   if (err&0xFFF)==0: k12 += 1
   n_roots += 1
 return n_roots,bad_r5,k4,k8,k12
def main():
 req=json.loads(sys.stdin.read())
 trials_out=[]
 for item in req["trials"]:
  idx = int(item.get("trial", item.get("trial_index", 0)))
  eh, rt, k1, k2, pok = run_organizer_probe(item["seed"])
  obs={
   "subtrials": 4, "eq13_hits": eh, "eq13_roots": rt,
   "f13_k1_pass": k1, "f13_k2_pass": k2, "swar_dfs_parity_ok": pok,
  }
  if idx==0:
   obs["partial_wits_n"] = len(PARTIAL_MASK_WITNESSES)
   obs["partial_wits_ok"] = sum(verify_partial_witness(w) for w in PARTIAL_MASK_WITNESSES)
   s_ok,ucl_b,g_err=verify_rule_seeds_and_h4_glm()
   obs["rule_seeds_ok"] = s_ok
   obs["h4_a0_a5_ucl_b"] = ucl_b
   obs["h4_glm_max_err"] = g_err
   nr,br,fk4,fk8,fk12=verify_axis_b_r5_subspace_f6()
   obs["r5_subspace_roots"] = nr
   obs["r5_subspace_bad"] = br
   obs["f6_k4_hits"] = fk4
   obs["f6_k8_hits"] = fk8
   obs["f6_k12_hits"] = fk12
  trials_out.append({"trial": idx, "message_a_hex": None, "message_b_hex": None, "observations": obs})
 sys.stdout.write(json.dumps({"schema_version": 1, "trials": trials_out}, separators=(",", ":")) + "\n")
if __name__ == "__main__":
 main()
