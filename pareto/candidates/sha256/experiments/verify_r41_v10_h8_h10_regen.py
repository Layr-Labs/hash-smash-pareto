"""Live organizer-seeded reduced-scale replication of R41 v10 per-outer independent RFC 8439 ChaCha20 Phase-1 H8 uncapped DFS counters (2,580 outers, zero per-outer caps, B_det verified) and H10 downstream eq14_lo4 -> f13_lo11/f13_lo4 arrivals (7,810 outers) using exact exhibited C constants."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;EID=b"r41-v10-h8-h10-live-regen"
B31_DK=0x80000000;RING_CA=0x0b4d133c;RING_CE=0x8aa5001a;RING_APM=0xa2140240;CORE_XA=0xa2140240
RING_W17_REF=0x9f925b84;RING_W16_L=0xfd0c39ad;RING_W15_L=0x956a1434;W14_BASE=0x435c9680
RING_DW16=0xeeffe000;RING_DW15=0x09fe0000;RING_DW14=0x7eabbe80;RING_DW13=0x20c810a2;RING_DW12=0xffdfd000;RING_DW5=0x81544180
K41_17=0xefbe4786;K41_16=0xe49b69c1;K41_15=0xc19bf174;K41_14=0x9bdc06a7;K41_13=0x80deb1fe
CORE_M_A19=0x22140240;CORE_A1_19=0x02000040;CORE_A2_19=0x20140200;CORE_M_E20=0x00082200;CORE_E1_20=0x00000200;CORE_E2_20=0x00082000
CORE_M_E19=0x20040200;CORE_E1_19=0x20040200;CORE_E2_19=0x00000000;CORE_DE18=0x7ffffe00
CG25_MASK_U0=0x58a91495;CG25_VAL_U0=0x50081084;CG25_MASK_U2=0x50a11494;CG25_VAL_U2=0x40001084;CG25_MASK_U3=0x00000000;CG25_MASK_U4=0x40000200
PFX_W=(0x479,0x478,0x67d,0x67c,0x4f9,0x4f8,0x6fd,0x6fc)
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I15=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rl=lambda x,n:((x<<n)|(x>>(32-n)))&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def qr(x,a,b,c,d):
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],12)
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],7)
def chacha20_blk(key,c0,c1,n0,n1):
 s=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(key)+[c0&M,c1&M,n0&M,n1&M]
 x=list(s)
 for _ in range(10):
  qr(x,0,4,8,12);qr(x,1,5,9,13);qr(x,2,6,10,14);qr(x,3,7,11,15)
  qr(x,0,5,10,15);qr(x,1,6,11,12);qr(x,2,7,8,13);qr(x,3,4,9,14)
 return [(x[i]+s[i])&M for i in range(16)]
def scat(raw,fm,fv):
 out=fv;p=0;fr=(~fm)&M
 for b in range(32):
  if (fr>>b)&1:
   if (raw>>p)&1:out|=(1<<b)
   p+=1
 return out
def gbits(w,bp,nb):
 wi=bp>>5;sh=bp&31;v=w[wi]>>sh
 if sh+nb>32 and wi+1<48:v|=w[wi+1]<<(32-sh)
 return v&((1<<nb)-1)
def unpack10(w):
 res=[]
 for s in range(10):
  bp=s*148
  res.append((
   scat(gbits(w,bp,12),CORE_XA|CG25_MASK_U0,RING_APM|CG25_VAL_U0),
   scat(gbits(w,bp+12,26),CORE_M_A19,0),
   scat(gbits(w,bp+38,19),CORE_M_E20|CG25_MASK_U2,0),
   scat(gbits(w,bp+57,29),CORE_M_E19|CG25_MASK_U3,0),
   scat(gbits(w,bp+86,30),CG25_MASK_U4,CG25_MASK_U4),
   gbits(w,bp+116,32),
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
 return (cEL11,cER11,(cEL11-T11L)&M,(cER11-T11R)&M,E10L,E10R,~EL13&M,~ER13&M,bA6L,bA6R,AL9^AL8,AR9^AR8,AL8,AR8,EL12,ER12,rhs14,T12L,T12R,T9Lb,T9Rb,CE9Lb,CE9Rb)
def ev(o,w4,w5):
 e1L=(o[0]-w5)&M;e1R=(o[1]-w5)&M;a7L=(o[2]-w5)&M;a7R=(o[3]-w5)&M
 e0L=((o[4]-(o[6]&e1L))-w4)&M;e0R=((o[5]-(o[7]&e1R))-w4)&M
 a6L=(e0L+o[8]+(o[10]&a7L))&M;a6R=(e0R+o[9]+(o[11]&a7R))&M
 return (MJ(o[13],a7R,a6R)-MJ(o[12],a7L,a6L)+CH(o[14],e1L,e0L)-CH(o[15],e1R,e0R)-o[16])&M,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R
def run_dfs(o):
 st=[0,0,0,0,0]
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
    if si==21:st[4]+=1
    else:dfs(si+1,c4,c5)
 dfs(0,W14_BASE,RING_W15_L);return st
def rt(sb,ti):
 key=struct.unpack("<8I",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest())
 np8=3 if ti==0 else 1;sq=sp4=sp5=sex=seq=bdet_bad=0;ctr=0
 for _ in range(np8):
  w=chacha20_blk(key,ctr,0,0,0)+chacha20_blk(key,ctr+1,0,0,0)+chacha20_blk(key,ctr+2,0,0,0);ctr+=3
  for u in unpack10(w):
   q,p4,p5,ex,eq=run_dfs(mk(u));sq+=q;sp4+=p4;sp5+=p5;sex+=ex;seq+=eq
   if q>139557 or p4>106496016 or p5>161520768 or ex>495976576 or eq>268435456:bdet_bad+=1
 n8=np8*10
 np10=16 if ti==0 else 3;n10=np10*10;e14=f13=lo11=tr10=0
 for _ in range(np10):
  w=chacha20_blk(key,ctr,0,0,0)+chacha20_blk(key,ctr+1,0,0,0)+chacha20_blk(key,ctr+2,0,0,0);ctr+=3
  for u in unpack10(w):
   o=mk(u);e,e1L,e1R,a7L,a7R,e0L,e0R,a6L,a6R=ev(o,W14_BASE,RING_W15_L)
   if (e&15)==0:
    e14+=1
    T9L=(o[19]-MJ(o[12],a7L,a6L))&M;T9R=(o[20]-MJ(o[13],a7R,a6R))&M
    C9L=(o[21]-CH(o[14],e1L,e0L))&M;C9R=(o[22]-CH(o[15],e1R,e0R))&M
    r13=((o[13]-o[12])-(S0(a7R)-S0(a7L))-((o[18]-o[17])-(S1(e1R)-S1(e1L))-RING_DW12))&M
    ca1=(C9R-T9R-RING_DW13)&M;ca2=(C9L-T9L)&M;ce1=(C9R-RING_DW13)&M;ce2=C9L
    mb=a7R&a6R;mx=a7R^a6R;lb=a7L&a6L;lx=a7L^a6L;rb=e1R&e0R;re=(~e1R)&M;cb=e1L&e0L;ce=(~e1L)&M
    if any((((mb^(mx&((ca1-w0)&M)))+(cb^(ce&((ce2-w0)&M))))-((lb^(lx&((ca2-w0)&M)))+(rb^(re&((ce1-w0)&M)))+r13))&0x7FF==0 for w0 in PFX_W):lo11+=1
    w13=0x8F387479;e9L=(C9L-w13)&M;e9R=(C9R-((w13+RING_DW13)&M))&M;a5L=(e9L-T9L)&M;a5R=(e9R-T9R)&M
    if ((MJ(a7R,a6R,a5R)-MJ(a7L,a6L,a5L)+CH(e1L,e0L,e9L)-CH(e1R,e0R,e9R)-r13)&15)==0:
     f13+=1
     if f13>128:tr10+=1
 return {"n8_outers":n8,"mean_q":round(sq/n8,3),"mean_p14":round(sp4/n8,3),"mean_p15":round(sp5/n8,3),"mean_ex1":round(sex/n8,3),"eq14_hits":seq,"bdet_viol":bdet_bad,"n10_outers":n10,"eq14_lo4":e14,"f13_lo11":lo11,"f13_lo4":f13,"trips_h10":tr10}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
