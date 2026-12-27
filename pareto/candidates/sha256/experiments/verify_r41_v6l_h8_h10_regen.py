"""Live organizer-seeded reduced-scale regeneration of R41 v6l H8 (BitSlice-Unified v3) and H10 (zero literal census fields)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r41-v6l-h8-h10-live-regen"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9F925B84;RW16=0xFD0C39AD;W14B=0x435C9680;W15B=0x956A1434
DW16=0xEEFFE000;DW15=0x09FE0000;DW14=0x7EABBE80;DW13=0x20C810A2;DW12=0xFFDFD000;DW5=0x81544080
K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7;K13=0x72BE5D74
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I15=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def mk(u):
 A16=(u[0]&(~(CXA|0x58A91495)&M))|(RAPM|0x50081084);db=u[1]&(~MA19&M);a5L,a5R=db|A1_19,db|A2_19
 gb=u[2]&(~(ME20|0x50A11494)&M);e6L,e6R=gb|(E1_20|0x40001084),gb|(E2_20|0x40001084);hb=u[3]&(~ME19&M);e5L,e5R=hb|ME19,hb
 e4R=u[4]|0x40000200;e4L=(e4R+DE18)&M;a4L=u[5];a4R=a4L^B31
 A17=(RCA+RW17)&M;E17=(RCE+RW17)&M;a17s=(A17-S0(A16))&M
 T17L=(a17s-MJ(A16,a5L,a4L))&M;T17R=(a17s-MJ(A16,a5R,a4R))&M;a3L=(E17-T17L)&M;a3R=(E17-T17R)&M
 e3L=(T17L-S1(e6L)-CH(e6L,e5L,e4L)-((K17+RW17)&M))&M;e3R=(T17R-S1(e6R)-CH(e6R,e5R,e4R)-((K17+RW17+B31)&M))&M
 T16L=(A16-S0(a5L)-MJ(a5L,a4L,a3L))&M;T16R=(A16-S0(a5R)-MJ(a5R,a4R,a3R))&M;a2L=(e6L-T16L)&M;a2R=(e6R-T16R)&M
 e2L=(T16L-S1(e5L)-CH(e5L,e4L,e3L)-((K16+RW16)&M))&M;e2R=(T16R-S1(e5R)-CH(e5R,e4R,e3R)-((K16+RW16+DW16)&M))&M
 T15L=(a5L-S0(a4L)-MJ(a4L,a3L,a2L))&M;T15R=(a5R-S0(a4R)-MJ(a4R,a3R,a2R))&M;a1L=(e5L-T15L)&M;a1R=(e5R-T15R)&M
 cEL=(T15L-S1(e4L)-CH(e4L,e3L,e2L)-K15)&M;cER=(T15R-S1(e4R)-CH(e4R,e3R,e2R)-((K15+DW15)&M))&M
 T14L=(a4L-S0(a3L)-MJ(a3L,a2L,a1L))&M;T14R=(a4R-S0(a3R)-MJ(a3R,a2R,a1R))&M;a0L=(e4L-T14L)&M;a0R=(e4R-T14R)&M
 T13L=(a3L-S0(a2L)-MJ(a2L,a1L,a0L))&M;T13R=(a3R-S0(a2R)-MJ(a2R,a1R,a0R))&M;a9L=(e3L-T13L)&M;a9R=(e3R-T13R)&M
 T12L=(a2L-S0(a1L)-MJ(a1L,a0L,a9L))&M;T12R=(a2R-S0(a1R)-MJ(a1R,a0R,a9R))&M;a8L=(e2L-T12L)&M;a8R=(e2R-T12R)&M
 T11L=(a1L-S0(a0L)-MJ(a0L,a9L,a8L))&M;T11R=(a1R-S0(a0R)-MJ(a0R,a9R,a8R))&M
 T9Lb=(a9L-S0(a8L))&M;T9Rb=(a9R-S0(a8R))&M;C9L=(T13L-S1(e2L)-K13)&M;C9R=(T13R-S1(e2R)-K13)&M
 cAL=(cEL-T11L)&M;cAR=(cER-T11R)&M;E10L=(T14L-S1(e3L)-(e3L&e2L)-K14)&M;E10R=(T14R-S1(e3R)-(e3R&e2R)-((K14+DW14)&M))&M
 T10L=(a0L-S0(a9L)-(a9L&a8L))&M;T10R=(a0R-S0(a9R)-(a9R&a8R))&M
 rh=(DW5-(C9R-C9L-DW13)+(T9Rb-T9Lb))&M
 return (cEL,cER,cAL,cAR,E10L,E10R,~e3L&M,~e3R&M,T10L,T10R,a9L^a8L,a9R^a8R,a8L,a8R,e2L,e2R,rh,T12L,T12R,T9Lb,T9Rb,C9L,C9R)
def ev(o,w4,w5):
 e1L=(o[0]-w5)&M;e1R=(o[1]-w5)&M;a7L=(o[2]-w5)&M;a7R=(o[3]-w5)&M
 bL=(o[4]-(o[6]&e1L))&M;bR=(o[5]-(o[7]&e1R))&M;tL=(o[8]-(o[10]&a7L))&M;tR=(o[9]-(o[11]&a7R))&M
 return (MJ(o[13],a7R,(bR-tR-w4)&M)-MJ(o[12],a7L,(bL-tL-w4)&M)+CH(o[14],e1L,(bL-w4)&M)-CH(o[15],e1R,(bR-w4)&M)-o[16])&M
def run_v3(o):
 st=[0,0,0,0,0]
 def dfs(si,w4,w5):
  lv,iq=ST[si];le=lv+iq;bf=0 if lv==0 else WC[lv-1];bt=WC[le]
  if iq:
   st[0]+=1
   for b1 in (0,1):
    c5=w5^(V28[lv+1] if b1 else 0)
    for b0 in (0,1):
     c4=w4^(V28[lv] if b0 else 0);e=ev(o,c4,c5)
     if (e>>bf)&1:continue
     ok=1
     for b in range(bf+1,bt):
      st[3]+=1
      if (e>>b)&1:ok=0;break
     if ok:
      if si==21:st[4]+=1
      else:dfs(si+1,c4,c5)
  else:
   st[2 if I15[lv] else 1]+=1
   for br in (0,1):
    c4=w4^(V28[lv] if (br and not I15[lv]) else 0);c5=w5^(V28[lv] if (br and I15[lv]) else 0);e=ev(o,c4,c5)
    if (e>>bf)&1:continue
    ok=1
    for b in range(bf+1,bt):
     st[3]+=1
     if (e>>b)&1:ok=0;break
    if ok:
     if si==21:st[4]+=1
     else:dfs(si+1,c4,c5)
 dfs(0,W14B,W15B);return st
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 n8=16 if ti==0 else 2;sq=sp4=sp5=sex=seq=tr8=0
 for _ in range(n8):
  u=[]
  for _ in range(6):rng,z=r64(rng);u.append(z&M)
  q,p4,p5,ex,eq=run_v3(mk(u));sq+=q;sp4+=p4;sp5+=p5;sex+=ex;seq+=eq
  tr8+=(q>16384 or p4>16384 or p5>16384 or ex>32768 or eq>512)
 n10=256 if ti==0 else 32;e14=f13=tr10=0
 for _ in range(n10):
  u=[]
  for _ in range(6):rng,z=r64(rng);u.append(z&M)
  o=mk(u)
  if (ev(o,W14B,W15B)&15)==0:
   e14+=1;e1L=(o[0]-W15B)&M;e1R=(o[1]-W15B)&M;a7L=(o[2]-W15B)&M;a7R=(o[3]-W15B)&M
   bL=(o[4]-(o[6]&e1L))&M;bR=(o[5]-(o[7]&e1R))&M;tL=(o[8]-(o[10]&a7L))&M;tR=(o[9]-(o[11]&a7R))&M
   e0L=(bL-W14B)&M;e0R=(bR-W14B)&M;a6L=(bL-tL-W14B)&M;a6R=(bR-tR-W14B)&M
   T9L=(o[19]-MJ(o[12],a7L,a6L))&M;T9R=(o[20]-MJ(o[13],a7R,a6R))&M
   C9L=(o[21]-CH(o[14],e1L,e0L))&M;C9R=(o[22]-CH(o[15],e1R,e0R))&M
   w13=0x8F387479;e9L=(C9L-w13)&M;e9R=(C9R-((w13+DW13)&M))&M;a5L=(e9L-T9L)&M;a5R=(e9R-T9R)&M
   r13=((o[13]-o[12])-(S0(a7R)-S0(a7L))-((o[18]-o[17])-(S1(e1R)-S1(e1L))-DW12))&M
   if ((MJ(a7R,a6R,a5R)-MJ(a7L,a6L,a5L)+CH(e1L,e0L,e9L)-CH(e1R,e0R,e9R)-r13)&15)==0:f13+=1;tr10+=(f13>64)
 return {"n8":n8,"mean_q":round(sq/n8,3),"mean_p14":round(sp4/n8,3),"mean_p15":round(sp5/n8,3),"mean_ex1":round(sex/n8,3),"eq14_hits":seq,"trips_h8":tr8,"n10":n10,"eq14_lo4":e14,"f13_lo4":f13,"trips_h10":tr10}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
