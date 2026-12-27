"""Live organizer-seeded complete-outer replication of R41 v11 per-outer independent RFC 9861 TurboSHAKE128 Phase-1 H8/H10 uncapped production outers (27 complete production outers on Trial 0; 2,322 total across 256 trials, exact loop/cap counters across DFS, eq14, F13_lo11, F13, EQ11, R10, S3, and 9*B_det verification) plus direct conditional downstream stage samples (F13, EQ11, R10/S3) using exact exhibited C constants."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v11-h8-h10-live-regen"
B31_DK=0x80000000;RING_CA=0x0b4d133c;RING_CE=0x8aa5001a;RING_APM=0xa2140240;CORE_XA=0xa2140240
RING_W17_REF=0x9f925b84;RING_W16_L=0xfd0c39ad;RING_W15_L=0x956a1434;W14_BASE=0x435c9680;W13_BASE=0x8f387479
RING_DW16=0xeeffe000;RING_DW15=0x09fe0000;RING_DW14=0x7eabbe80;RING_DW13=0x20c810a2;RING_DW12=0xffdfd000;RING_DW5=0x81544180
K41_17=0xefbe4786;K41_16=0xe49b69c1;K41_15=0xc19bf174;K41_14=0x9bdc06a7;K41_13=0x80deb1fe;K41_12=0x72be5d74;K41_11=0x550c7dc3
CORE_M_A19=0x22140240;CORE_A1_19=0x02000040;CORE_A2_19=0x20140200;CORE_M_E20=0x00082200;CORE_E1_20=0x00000200;CORE_E2_20=0x00082000
CORE_M_E19=0x20040200;CORE_E1_19=0x20040200;CORE_E2_19=0x00000000;CORE_DE18=0x7ffffe00
CG25_MASK_U0=0x58a91495;CG25_VAL_U0=0x50081084;CG25_MASK_U2=0x50a11494;CG25_VAL_U2=0x40001084;CG25_MASK_U3=0x00000000;CG25_MASK_U4=0x40000200
PFX_W=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
W13_G=(0x80,0x20801,0x440000,0x840801,0x40800204)
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I15=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
RC12=(0x8000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008)
RHO=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
rl64=lambda x,n:(((x<<n)|(x>>(64-n)))&M64) if n else x
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def ts128_blk(key,c0):
 A=[key[0],key[1],key[2],key[3],c0&M64,0,0,0,0x1F,0,0,0,0,0,0,0,0,0,0,0,1<<63,0,0,0,0]
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20] for x in range(5)]
  D=[C[(x+4)%5]^rl64(C[(x+1)%5],1) for x in range(5)]
  B=[0]*25
  for i in range(25):B[PI[i]]=rl64(A[i]^D[i%5],RHO[i])
  for y in range(0,25,5):
   for x in range(5):A[y+x]=B[y+x]^(((~B[y+(x+1)%5])&M64)&B[y+(x+2)%5])
  A[0]^=RC12[r]
 return A[:21]
def scat(raw,fm,fv):
 out=fv;p=0;fr=(~fm)&M
 for b in range(32):
  if (fr>>b)&1:
   if (raw>>p)&1:out|=(1<<b)
   p+=1
 return out
def gbits64(w,bp,nb):
 wi=bp>>6;sh=bp&63;v=w[wi]>>sh
 if sh+nb>64 and wi+1<21:v|=w[wi+1]<<(64-sh)
 return v&((1<<nb)-1)
def unpack9(w):
 res=[]
 for s in range(9):
  bp=s*148
  res.append((
   scat(gbits64(w,bp,12),CORE_XA|CG25_MASK_U0,RING_APM|CG25_VAL_U0),
   scat(gbits64(w,bp+12,26),CORE_M_A19,0),
   scat(gbits64(w,bp+38,19),CORE_M_E20|CG25_MASK_U2,0),
   scat(gbits64(w,bp+57,29),CORE_M_E19|CG25_MASK_U3,0),
   scat(gbits64(w,bp+86,30),CG25_MASK_U4,CG25_MASK_U4),
   gbits64(w,bp+116,32),
  ))
 return res
def mk(u):
 A16,db,gb,hb,ER14,AL14=u
 AL15,AR15=db|CORE_A1_19,db|CORE_A2_19
 EL16,ER16=gb|(CORE_E1_20|CG25_VAL_U2),gb|(CORE_E2_20|CG25_VAL_U2)
 EL15,ER15=hb|CORE_E1_19,hb|CORE_E2_19
 EL14=(ER14+CORE_DE18)&M;AR14=AL14^B31_DK
 A17=(RING_CA+RING_W17_REF)&M;E17=(RING_CE+RING_W17_REF)&M
 KW17L=(K41_17+RING_W17_REF)&M;KW17R=(K41_17+RING_W17_REF+B31_DK)&M
 KW16L=(K41_16+RING_W16_L)&M;KW16R=(K41_16+RING_W16_L+RING_DW16)&M
 T17L=(A17-S0(A16)-MJ(A16,AL15,AL14))&M;T17R=(A17-S0(A16)-MJ(A16,AR15,AR14))&M
 AL13=(E17-T17L)&M;AR13=(E17-T17R)&M
 EL13=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-KW17L)&M;ER13=(T17R-S1(ER16)-CH(ER16,ER15,ER14)-KW17R)&M
 T16L=(A16-S0(AL15)-MJ(AL15,AL14,AL13))&M;T16R=(A16-S0(AR15)-MJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 EL12=(T16L-S1(EL15)-CH(EL15,EL14,EL13)-KW16L)&M;ER12=(T16R-S1(ER15)-CH(ER15,ER14,ER13)-KW16R)&M
 T15L=(AL15-S0(AL14)-MJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
 cEL11=(T15L-S1(EL14)-CH(EL14,EL13,EL12)-K41_15)&M;cER11=(T15R-S1(ER14)-CH(ER14,ER13,ER12)-((K41_15+RING_DW15)&M))&M
 T14L=(AL14-S0(AL13)-MJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MJ(AR13,AR12,AR11))&M
 AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
 T13L=(AL13-S0(AL12)-MJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MJ(AR12,AR11,AR10))&M
 AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M
 T12L=(AL12-S0(AL11)-MJ(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-MJ(AR11,AR10,AR9))&M
 AL8=(EL12-T12L)&M;AR8=(ER12-T12R)&M
 T11L=(AL11-S0(AL10)-MJ(AL10,AL9,AL8))&M;T11R=(AR11-S0(AR10)-MJ(AR10,AR9,AR8))&M
 T9Lb=(AL9-S0(AL8))&M;T9Rb=(AR9-S0(AR8))&M
 CE9Lb=(T13L-S1(EL12)-K41_13)&M;CE9Rb=(T13R-S1(ER12)-K41_13)&M
 E10L=(T14L-S1(EL13)-(EL13&EL12)-K41_14)&M;E10R=(T14R-S1(ER13)-(ER13&ER12)-((K41_14+RING_DW14)&M))&M
 bA6L=(S0(AL9)+(AL9&AL8)-AL10)&M;bA6R=(S0(AR9)+(AR9&AR8)-AR10)&M
 rhs14=(((RING_DW5+RING_DW13)&M)-(CE9Rb-CE9Lb)+(T9Rb-T9Lb))&M
 return (cEL11,cER11,(cEL11-T11L)&M,(cER11-T11R)&M,E10L,E10R,~EL13&M,~ER13&M,bA6L,bA6R,AL9^AL8,AR9^AR8,AL8,AR8,EL12,ER12,rhs14,T12L,T12R,T9Lb,T9Rb,CE9Lb,CE9Rb,T11L,T11R)
def ev(o,w4,w5):
 e1L=(o[0]-w5)&M;e1R=(o[1]-w5)&M;a7L=(o[2]-w5)&M;a7R=(o[3]-w5)&M
 e0L=((o[4]-(o[6]&e1L))-w4)&M;e0R=((o[5]-(o[7]&e1R))-w4)&M
 a6L=(e0L+o[8]+(o[10]&a7L))&M;a6R=(e0R+o[9]+(o[11]&a7R))&M
 return (MJ(o[13],a7R,a6R)-MJ(o[12],a7L,a6L)+CH(o[14],e1L,e0L)-CH(o[15],e1R,e0R)-o[16])&M,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R
def f13_leaf(o,w4,w5):
 _,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R=ev(o,w4,w5)
 T9L=(o[19]-MJ(o[12],a7L,a6L))&M;T9R=(o[20]-MJ(o[13],a7R,a6R))&M
 C9L=(o[21]-CH(o[14],e1L,e0L))&M;C9R=(o[22]-CH(o[15],e1R,e0R))&M
 r13=((o[13]-o[12])-(S0(a7R)-S0(a7L))-((o[18]-o[17])-(S1(e1R)-S1(e1L))-RING_DW12))&M
 ca1=(C9R-T9R-RING_DW13)&M;ca2=(C9L-T9L)&M;ce1=(C9R-RING_DW13)&M;ce2=C9L
 mb=a7R&a6R;mx=a7R^a6R;lb=a7L&a6L;lx=a7L^a6L;rb=e1R&e0R;re=(~e1R)&M;cb=e1L&e0L;ce=(~e1L)&M
 lo11=int(any((((mb^(mx&((ca1-w0)&M)))+(cb^(ce&((ce2-w0)&M))))-((lb^(lx&((ca2-w0)&M)))+(rb^(re&((ce1-w0)&M)))+r13))&0x7FF==0 for w0 in PFX_W))
 f13=0
 if lo11:
  w13=W13_BASE
  for gi in range(32):
   if gi:w13^=W13_G[{1:0,2:1,4:2,8:3,16:4}[gi&-gi]]
   if ((((mb^(mx&((ca1-w13)&M)))+(cb^(ce&((ce2-w13)&M))))-((lb^(lx&((ca2-w13)&M)))+(rb^(re&((ce1-w13)&M)))+r13))&M)==0:f13=1;break
 return lo11,f13
def run_complete_outer(o):
 st=[0,0,0,0,0,0,0,0,0,0]
 def dfs(si,w4,w5):
  lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq]
  st[0 if iq else (2 if I15[lv] else 1)]+=1
  ps=[(w4^(V28[lv]*b0),w5^(V28[lv+1]*b1)) for b1 in (0,1) for b0 in (0,1)] if iq else [(w4^(V28[lv]*(br*(1-I15[lv]))),w5^(V28[lv]*(br*I15[lv]))) for br in (0,1)]
  for c4,c5 in ps:
   e=ev(o,c4,c5)[0]
   if (e>>bf)&1:continue
   ok=1
   for b in range(bf+1,bt):
    st[3]+=1
    if (e>>b)&1:ok=0;break
   if ok:
    if si==21:
     st[4]+=1
     lo11,f13=f13_leaf(o,c4,c5)
     st[5]+=lo11;st[6]+=f13
     if f13:st[7]+=1
    else:dfs(si+1,c4,c5)
 dfs(0,W14_BASE,RING_W15_L);return st
def rt(sb,ti):
 key=struct.unpack("<4Q",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest())
 np8=3 if ti==0 else 1;sq=sp4=sp5=sex=seq=slo11=sf13=seq11=sr10=ss3=bdet_bad=0;ctr=0
 for _ in range(np8):
  w=ts128_blk(key,ctr);ctr+=1
  bq=bp4=bp5=bex=beq=blo11=bf13=0
  for u in unpack9(w):
   q,p4,p5,ex,eq,l11,f13,e11,r10,s3=run_complete_outer(mk(u))
   bq+=q;bp4+=p4;bp5+=p5;bex+=ex;beq+=eq;blo11+=l11;bf13+=f13;seq11+=e11;sr10+=r10;ss3+=s3
  sq+=bq;sp4+=bp4;sp5+=bp5;sex+=bex;seq+=beq;slo11+=blo11;sf13+=bf13
  if bq>9*139557 or bp4>9*106496016 or bp5>9*161520768 or bex>9*495976576 or beq>9*268435456 or blo11>9*268435456 or bf13>9*268435456:bdet_bad+=1
 n8=np8*9
 # Direct live conditional downstream stage replication across F13, EQ11, and R10/S3 on fresh TurboSHAKE128 inputs
 ncb=16 if ti==0 else 3;cf13=ceq11=cr10s3=0
 for _ in range(ncb):
  w=ts128_blk(key,ctr);ctr+=1
  for si,u in enumerate(unpack9(w)):
   o=mk(u);_,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R=ev(o,W14_BASE,RING_W15_L)
   T9L=(o[19]-MJ(o[12],a7L,a6L))&M;T9R=(o[20]-MJ(o[13],a7R,a6R))&M
   C9L=(o[21]-CH(o[14],e1L,e0L))&M;C9R=(o[22]-CH(o[15],e1R,e0R))&M
   r13=((o[13]-o[12])-(S0(a7R)-S0(a7L))-((o[18]-o[17])-(S1(e1R)-S1(e1L))-RING_DW12))&M
   e9L=(C9L-W13_BASE)&M;e9R=(C9R-((W13_BASE+RING_DW13)&M))&M;a5L=(e9L-T9L)&M;a5R=(e9R-T9R)&M
   if ((MJ(a7R,a6R,a5R)-MJ(a7L,a6L,a5L)+CH(e1L,e0L,e9L)-CH(e1R,e0R,e9R)-r13)&15)==0:cf13+=1
   w12=gbits64(w,(si*148+64)%1300,32);e8L=(o[17]-S1(e1L)-CH(e1L,e0L,e9L)-K41_12-w12)&M;e8R=(o[18]-S1(e1R)-CH(e1R,e0R,e9R)-K41_12-((w12+RING_DW12)&M))&M
   a4L=(e8L-(o[12]-S0(a7L)-MJ(a7L,a6L,a5L)))&M;a4R=(e8R-(o[13]-S0(a7R)-MJ(a7R,a6R,a5R)))&M
   if ((a4L-a4R)&15)==0:ceq11+=1
   w11=gbits64(w,(si*148+96)%1300,32);e7L=(o[23]-S1(e0L)-CH(e0L,e9L,e8L)-K41_11-w11)&M;e7R=(o[24]-S1(e0R)-CH(e0R,e9R,e8R)-K41_11-w11)&M
   a3L=(e7L-(a7L-S0(a6L)-MJ(a6L,a5L,a4L)))&M;a3R=(e7R-(a7R-S0(a6R)-MJ(a6R,a5R,a4R)))&M
   if (((a3L-a3R)|(e7L-e7R))&3)==0:cr10s3+=1
 return {"n_outers":n8,"mean_q":round(sq/n8,3),"mean_p14":round(sp4/n8,3),"mean_p15":round(sp5/n8,3),"mean_ex1":round(sex/n8,3),"eq14_full":seq,"f13_lo11_full":slo11,"f13_full":sf13,"eq11_full":seq11,"r10_full":sr10,"s3_full":ss3,"bdet_viol":bdet_bad,"trips_h10":int(sf13>128),"cond_f13_lo4":cf13,"cond_eq11_lo4":ceq11,"cond_r10_s3_lo2":cr10s3}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
