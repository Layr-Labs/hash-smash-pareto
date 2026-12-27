"""Live organizer-seeded reduced-scale replication of R44 v8 Phase-1 H8 (526/268.4M outers), H10 (8,416 outers), and exact 12-bit find_rch_exact using exact exhibited C constants."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v8-h8-h10-live-regen"
B31_DK=0x80000000;RING_CA=0x0b4d133c;RING_CE=0x8aa5001a;RING_APM=0xa2140240;CORE_XA=0xa2140240
R44_W20_REF=0x9f925b84;R44_W19_L=0xfd0c39ad;R44V1_W17_BASE=0x435c9680;R44V1_W18_BASE=0x956a1434
R44_DW19=0xeeffe000;R44_DW18=0x09fe0000;R44_DW17=0x7eabbe80;R44_DW16=0x20c810a2;R44_DW15=0xffdfd000;R44_DW8=0x69929b1f
SHA256_K_20=0x2de92c6f;SHA256_K_19=0x240ca1cc;SHA256_K_18=0x0fc19dc6;SHA256_K_17=0xefbe4786;SHA256_K_16=0xe49b69c1
CORE_M_A19=0x22140240;CORE_A1_19=0x02000040;CORE_A2_19=0x20140200;CORE_M_E20=0x00082200;CORE_E1_20=0x00000200;CORE_E2_20=0x00082000
CORE_M_E19=0x20040200;CORE_E1_19=0x20040200;CORE_E2_19=0x00000000;CORE_DE18=0x7ffffe00
CG25_MASK_U0=0x58A91495;CG25_VAL_U0=0x50081084;CG25_MASK_U2=0x50A11494;CG25_VAL_U2=0x40001084;CG25_MASK_U4=0x40000200
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I18=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c);bs=lambda a,b,c,e:(a-S0(b)-MJ(b,c,e))&M
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
A20=(RING_CA+R44_W20_REF)&M;E20=(RING_CE+R44_W20_REF)&M
KW20L=(SHA256_K_20+R44_W20_REF)&M;KW20R=(SHA256_K_20+R44_W20_REF+B31_DK)&M
KW19L=(SHA256_K_19+R44_W19_L)&M;KW19R=(SHA256_K_19+R44_W19_L+R44_DW19)&M
def mk(u):
 A9=(u[0]&(~(CORE_XA|CG25_MASK_U0)&M))|(RING_APM|CG25_VAL_U0)
 db=u[1]&(~CORE_M_A19&M);a8L,a8R=db|CORE_A1_19,db|CORE_A2_19
 gb=u[2]&(~(CORE_M_E20|CG25_MASK_U2)&M);e9L,e9R=gb|(CORE_E1_20|CG25_VAL_U2),gb|(CORE_E2_20|CG25_VAL_U2)
 hb=u[3]&(~CORE_M_E19&M);e8L,e8R=hb|CORE_E1_19,hb|CORE_E2_19
 e7R=u[4]|CG25_MASK_U4;e7L=(e7R+CORE_DE18)&M;a7L=u[5];a7R=a7L^B31_DK
 s=(A20-S0(A9))&M;T0L=(s-MJ(A9,a8L,a7L))&M;T0R=(s-MJ(A9,a8R,a7R))&M
 a6L=(E20-T0L)&M;a6R=(E20-T0R)&M
 e6L=(T0L-S1(e9L)-CH(e9L,e8L,e7L)-KW20L)&M;e6R=(T0R-S1(e9R)-CH(e9R,e8R,e7R)-KW20R)&M
 T9L=bs(A9,a8L,a7L,a6L);T9R=bs(A9,a8R,a7R,a6R);a5L=(e9L-T9L)&M;a5R=(e9R-T9R)&M
 e5L=(T9L-S1(e8L)-CH(e8L,e7L,e6L)-KW19L)&M;e5R=(T9R-S1(e8R)-CH(e8R,e7R,e6R)-KW19R)&M
 T8L=bs(a8L,a7L,a6L,a5L);T8R=bs(a8R,a7R,a6R,a5R);a4L=(e8L-T8L)&M;a4R=(e8R-T8R)&M
 cEL=(T8L-S1(e7L)-CH(e7L,e6L,e5L)-SHA256_K_18)&M;cER=(T8R-S1(e7R)-CH(e7R,e6R,e5R)-((SHA256_K_18+R44_DW18)&M))&M
 T7L=bs(a7L,a6L,a5L,a4L);T7R=bs(a7R,a6R,a5R,a4R);a3L=(e7L-T7L)&M;a3R=(e7R-T7R)&M
 T6L=bs(a6L,a5L,a4L,a3L);T6R=bs(a6R,a5R,a4R,a3R);a2L=(e6L-T6L)&M;a2R=(e6R-T6R)&M
 T5L=bs(a5L,a4L,a3L,a2L);T5R=bs(a5R,a4R,a3R,a2R);a1L=(e5L-T5L)&M;a1R=(e5R-T5R)&M
 T4L=bs(a4L,a3L,a2L,a1L);T4R=bs(a4R,a3R,a2R,a1R)
 T2Lb=(a2L-S0(a1L))&M;T2Rb=(a2R-S0(a1R))&M;C2L=(T6L-S1(e5L)-SHA256_K_16)&M;C2R=(T6R-S1(e5R)-SHA256_K_16)&M
 cAL=(cEL-T4L)&M;cAR=(cER-T4R)&M;E3L=(T7L-S1(e6L)-(e6L&e5L)-SHA256_K_17)&M;E3R=(T7R-S1(e6R)-(e6R&e5R)-((SHA256_K_17+R44_DW17)&M))&M
 T3L=(a3L-S0(a2L)-(a2L&a1L))&M;T3R=(a3R-S0(a2R)-(a2R&a1R))&M
 rh=(R44_DW8-(C2R-C2L-R44_DW16)+(T2Rb-T2Lb))&M
 return (cEL,cER,cAL,cAR,E3L,E3R,~e6L&M,~e6R&M,T3L,T3R,a2L^a1L,a2R^a1R,a1L,a1R,e5L,e5R,rh,T5L,T5R,T2Lb,T2Rb,C2L,C2R)
def ev(o,w7,w8):
 e4L=(o[0]-w8)&M;e4R=(o[1]-w8)&M;a0L=(o[2]-w8)&M;a0R=(o[3]-w8)&M
 bL=(o[4]-(o[6]&e4L))&M;bR=(o[5]-(o[7]&e4R))&M;tL=(o[8]-(o[10]&a0L))&M;tR=(o[9]-(o[11]&a0R))&M
 return (MJ(o[13],a0R,(bR-tR-w7)&M)-MJ(o[12],a0L,(bL-tL-w7)&M)+CH(o[14],e4L,(bL-w7)&M)-CH(o[15],e4R,(bR-w7)&M)-o[16])&M
def run_v3(o):
 st=[0,0,0,0,0]
 def dfs(si,w7,w8):
  lv,iq=ST[si];le=lv+iq;bf=0 if lv==0 else WC[lv-1];bt=WC[le]
  if iq:
   st[0]+=1
   for b1 in (0,1):
    c8=w8^(V28[lv+1] if b1 else 0)
    for b0 in (0,1):
     c7=w7^(V28[lv] if b0 else 0);e=ev(o,c7,c8)
     if (e>>bf)&1:continue
     ok=1
     for b in range(bf+1,bt):
      st[3]+=1
      if (e>>b)&1:ok=0;break
     if ok:
      if si==21:st[4]+=1
      else:dfs(si+1,c7,c8)
  else:
   st[2 if I18[lv] else 1]+=1
   for br in (0,1):
    c7=w7^(V28[lv] if (br and not I18[lv]) else 0);c8=w8^(V28[lv] if (br and I18[lv]) else 0);e=ev(o,c7,c8)
    if (e>>bf)&1:continue
    ok=1
    for b in range(bf+1,bt):
     st[3]+=1
     if (e>>b)&1:ok=0;break
    if ok:
     if si==21:st[4]+=1
     else:dfs(si+1,c7,c8)
 dfs(0,R44V1_W17_BASE,R44V1_W18_BASE);return st
def rch_exact_12b(er_a,er_b,el_a,el_b,cer,cel,dw,wstar):
 ec1,ee1=el_a&el_b,~el_a&0xFFF;ec2,ee2=er_a&er_b,~er_a&0xFFF
 rhs=((ec2^(ee2&((cer-wstar)&0xFFF)))-(ec1^(ee1&((cel-wstar)&0xFFF))))&0xFFF
 yt=(s0((wstar+dw)&M)-s0(wstar))&0xFFF
 for w in range(4096):
  if (((ec2^(ee2&((cer-w)&0xFFF)))-(ec1^(ee1&((cel-w)&0xFFF))))&0xFFF)==rhs and ((s0((w+dw)&M)-s0(w))&0xFFF)==yt:return 1
 return 0
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 n8=16 if ti==0 else 2;sq=sp7=sp8=sex=seq=tr8=0
 for _ in range(n8):
  u=[]
  for _ in range(6):rng,z=r64(rng);u.append(z&M)
  q,p7,p8,ex,eq=run_v3(mk(u));sq+=q;sp7+=p7;sp8+=p8;sex+=ex;seq+=eq
  tr8+=(q>16384 or p7>16384 or p8>16384 or ex>32768 or eq>512)
 n10=256 if ti==0 else 32;e17=f16=tr10=cap16=0
 for _ in range(n10):
  u=[]
  for _ in range(6):rng,z=r64(rng);u.append(z&M)
  o=mk(u)
  if (ev(o,R44V1_W17_BASE,R44V1_W18_BASE)&15)==0:
   e17+=1;e4L=(o[0]-R44V1_W18_BASE)&M;e4R=(o[1]-R44V1_W18_BASE)&M;a0L=(o[2]-R44V1_W18_BASE)&M;a0R=(o[3]-R44V1_W18_BASE)&M
   bL=(o[4]-(o[6]&e4L))&M;bR=(o[5]-(o[7]&e4R))&M;tL=(o[8]-(o[10]&a0L))&M;tR=(o[9]-(o[11]&a0R))&M
   e3L=(bL-R44V1_W17_BASE)&M;e3R=(bR-R44V1_W17_BASE)&M;a9L=(bL-tL-R44V1_W17_BASE)&M;a9R=(bR-tR-R44V1_W17_BASE)&M
   T2L=(o[19]-MJ(o[12],a0L,a9L))&M;T2R=(o[20]-MJ(o[13],a0R,a9R))&M;C2L=(o[21]-CH(o[14],e4L,e3L))&M;C2R=(o[22]-CH(o[15],e4R,e3R))&M
   w16=R44V1_W17_BASE;e2L=(C2L-w16)&M;e2R=(C2R-((w16+R44_DW16)&M))&M;a8L=(e2L-T2L)&M;a8R=(e2R-T2R)&M
   r16=((o[13]-o[12])-(S0(a0R)-S0(a0L))-((o[18]-o[17])-(S1(e4R)-S1(e4L))-R44_DW15))&M
   if ((MJ(a0R,a9R,a8R)-MJ(a0L,a9L,a8L)+CH(e4L,e3L,e2L)-CH(e4R,e3R,e2R)-r16)&15)==0:f16+=1;hc=(f16>64);tr10+=hc;cap16+=hc
 nr=4 if ti==0 else 1;rok=0
 for _ in range(nr):
  w=[]
  for _ in range(8):rng,z=r64(rng);w.append(z&M)
  rok+=rch_exact_12b(w[0]&0xFFF,w[1]&0xFFF,w[2]&0xFFF,w[3]&0xFFF,w[4]&0xFFF,w[5]&0xFFF,w[6],w[7]&0xFFF)
 return {"n8":n8,"mean_q":round(sq/n8,3),"mean_p17":round(sp7/n8,3),"mean_p18":round(sp8/n8,3),"mean_ex1":round(sex/n8,3),"eq17_hits":seq,"trips_h8":tr8,"n10":n10,"eq17_lo4":e17,"f16_lo4":f16,"trips_h10":tr10,"f16_in_capped":cap16,"rch_exact_n":nr,"rch_exact_ok":rok,"rch_miss":nr-rok}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
