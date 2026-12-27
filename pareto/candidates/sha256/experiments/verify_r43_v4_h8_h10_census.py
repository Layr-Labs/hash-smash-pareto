"""Live organizer-seeded reduced-scale R43 v4 H8 (BitSlice-Unified v4 + U4_WEYL_B1024 + 5-bit LFSR), H10, and exact 12-bit find_rch_exact census (0 file reads)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;EID=b"r43-v4-h8-h10-census"
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I17=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
A19=(0x0B4D133C+0x9F925B84)&M;E19=(0x8AA5001A+0x9F925B84)&M
KW19L=(0x240CA1CC+0x9F925B84)&M;KW19R=(KW19L+0x80000000)&M
KW18L=(0x0FC19DC6+0xFD0C39AD)&M;KW18R=(KW18L+0xEEFFE000)&M
K17L=0xEFBE4786;K17R=(K17L+0x09FE0000)&M;K16L=0xE49B69C1;K16R=(K16L+0x7EABBE80)&M
NK15=(-0xC19BF174)&M;DW7P15=(0x20C810A2-0x00008320)&M
def ctr256(c32,c0):
 return struct.unpack(">8I",hashlib.sha256(struct.pack(">5I",c0,0,0,0,0)+c32+b"R43").digest())
def blk_hoist(u):
 A18=(u[0]&0x0542E92A)|0xF21C12C4;db=u[1]&0xDDEBFDBF;AL17,AR17=db|0x02000040,db|0x20140200
 gb=u[2]&0xAF56C96B;EL18,ER18=gb|0x40001284,gb|0x40083084;hb=u[3]&0xDFFBFDFF;EL17,ER17=hb|0x20040200,hb
 AL16=u[5];AR16=AL16^0x80000000;a19s=(A19-S0(A18))&M
 T19L=(a19s-MJ(A18,AL17,AL16))&M;T19R=(a19s-MJ(A18,AR17,AR16))&M
 AL15=(E19-T19L)&M;AR15=(E19-T19R)&M
 cEL15=(T19L-S1(EL18)-(EL18&EL17)-KW19L)&M;cER15=(T19R-S1(ER18)-(ER18&ER17)-KW19R)&M
 ne18L=~EL18&M;ne18R=~ER18&M
 T18L=(A18-S0(AL17)-MJ(AL17,AL16,AL15))&M;T18R=(A18-S0(AR17)-MJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 cEL14=(T18L-S1(EL17)-KW18L)&M;cER14=(T18R-S1(ER17)-KW18R)&M;ne17L=~EL17&M;ne17R=~ER17&M
 T17L=(AL17-S0(AL16)-MJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;cEL13=(T17L-K17L)&M;cER13=(T17R-K17R)&M
 T16L=(AL16-S0(AL15)-MJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MJ(AR15,AR14,AR13))&M
 cEL12L=(T16L-K16L)&M;cEL12R=(T16R-K16R)&M
 cT15L=(AL15-S0(AL14)-(AL14&AL13))&M;cT15R=(AR15-S0(AR14)-(AR14&AR13))&M
 mxL=AL14^AL13;mxR=AR14^AR13;cT14L=(AL14-S0(AL13))&M;cT14R=(AR14-S0(AR13))&M
 return (EL17,ER17,AL13,AR13,T16L,T16R,cEL15,cER15,ne18L,ne18R,cEL14,cER14,ne17L,ne17R,cEL13,cER13,cEL12L,cEL12R,cT15L,cT15R,mxL,mxR,cT14L,cT14R,(u[4]&0xC00003FF)|0x40000200,u[4]&0x3FFFFC00)
def mk_outer(h,ER16):
 (EL17,ER17,AL13,AR13,T16L,T16R,cEL15,cER15,ne18L,ne18R,cEL14,cER14,ne17L,ne17R,cEL13b,cER13b,cEL12L,cEL12R,cT15L,cT15R,mxL,mxR,cT14L,cT14R,_,_)=h
 EL16=(ER16+0x7FFFFE00)&M;EL15=(cEL15-(ne18L&EL16))&M;ER15=(cER15-(ne18R&ER16))&M
 EL14=(cEL14-((EL17&EL16)^(ne17L&EL15)))&M;ER14=(cER14-((ER17&ER16)^(ne17R&ER15)))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(cT15L-(mxL&AL12))&M;T15R=(cT15R-(mxR&AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;T14L=(cT14L-MJ(AL13,AL12,AL11))&M;T14R=(cT14R-MJ(AR13,AR12,AR11))&M
 AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M;T13L=(AL13-S0(AL12)-MJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MJ(AR12,AR11,AR10))&M
 cEL13=(cEL13b-S1(EL16)-CH(EL16,EL15,EL14))&M;cER13=(cER13b-S1(ER16)-CH(ER16,ER15,ER14))&M
 T11Lb=(AL11-S0(AL10))&M;T11Rb=(AR11-S0(AR10))&M;CE11Lb=(T15L-S1(EL14)+NK15)&M;CE11Rb=(T15R-S1(ER14)+NK15)&M
 rh=((T11Rb-T11Lb)-(CE11Rb-CE11Lb)+DW7P15)&M
 return (cEL13,cER13,(cEL13-T13L)&M,(cER13-T13R)&M,(cEL12L-S1(EL15)-(EL15&EL14))&M,(cEL12R-S1(ER15)-(ER15&ER14))&M,~EL15&M,~ER15&M,(S0(AL11)+(AL11&AL10)-AL12)&M,(S0(AR11)+(AR11&AR10)-AR12)&M,AL11^AL10,AR11^AR10,AL10,AR10,EL14,ER14,rh,T13L,T13R,T11Lb,T11Rb,CE11Lb,CE11Rb,T14L,T14R)
def ev(o,w16,w17):
 e13L=(o[0]-w17)&M;e13R=(o[1]-w17)&M;a9L=(o[2]-w17)&M;a9R=(o[3]-w17)&M
 e12L=(o[4]-(o[6]&e13L)-w16)&M;e12R=(o[5]-(o[7]&e13R)-w16)&M
 a8L=(e12L+o[8]+(o[10]&a9L))&M;a8R=(e12R+o[9]+(o[11]&a9R))&M
 return (MJ(o[13],a9R,a8R)+CH(o[14],e13L,e12L)-MJ(o[12],a9L,a8L)-CH(o[15],e13R,e12R)-o[16])&M
def run_v4(o,ct):
 def dfs(si,w16,w17):
  lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq]
  if iq:
   ct[0]+=1
   for b1 in (0,1):
    c7=w17^(V28[lv+1] if b1 else 0)
    for b0 in (0,1):
     c6=w16^(V28[lv] if b0 else 0);e=ev(o,c6,c7)
     if (e>>bf)&1:continue
     ok=1
     for b in range(bf+1,bt):
      ct[3]+=1
      if (e>>b)&1:ok=0;break
     if ok:
      if si==21:ct[4]+=1
      else:dfs(si+1,c6,c7)
  else:
   ct[2 if I17[lv] else 1]+=1
   for br in (0,1):
    c6=w16^(V28[lv] if (br and not I17[lv]) else 0);c7=w17^(V28[lv] if (br and I17[lv]) else 0);e=ev(o,c6,c7)
    if (e>>bf)&1:continue
    ok=1
    for b in range(bf+1,bt):
     ct[3]+=1
     if (e>>b)&1:ok=0;break
    if ok:
     if si==21:ct[4]+=1
     else:dfs(si+1,c6,c7)
 dfs(0,0x435C9680,0x956A1434)
def rch_12b(er_a,er_b,el_a,el_b,cer,cel,dw,ws):
 ec1,ee1=el_a&el_b,~el_a&0xFFF;ec2,ee2=er_a&er_b,~er_a&0xFFF
 rhs=((ec2^(ee2&((cer-ws)&0xFFF)))-(ec1^(ee1&((cel-ws)&0xFFF))))&0xFFF
 yt=(s0((ws+dw)&M)-s0(ws))&0xFFF
 for w in range(4096):
  if (((ec2^(ee2&((cer-w)&0xFFF)))-(ec1^(ee1&((cel-w)&0xFFF))))&0xFFF)==rhs and ((s0((w+dw)&M)-s0(w))&0xFFF)==yt:return 1
 return 0
def run_trial(sb,ti):
 c32=hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest()
 n_out=1024 if ti==0 else 4
 h=blk_hoist(ctr256(c32,0));u4f,u4w=h[24],h[25];ct=[0,0,0,0,0]
 for _ in range(n_out):
  run_v4(mk_outer(h,u4f|u4w),ct);u4w=(u4w+0x278DDC00)&0x3FFFFC00
 qh,p16h,p17h,ex1h,eq16=ct[0]//31,ct[1]//31,ct[2]//31,ct[3]//31,ct[4]
 tr8=int(qh>=4096 or p16h>=4096 or p17h>=4096 or ex1h>=8192 or eq16>=2048)
 n10=256 if ti==0 else 32;e16=f15=tr10=0
 for j in range(n10):
  hj=blk_hoist(ctr256(c32,1+j));o=mk_outer(hj,hj[24]|hj[25])
  if (ev(o,0x435C9680,0x956A1434)&15)==0:
   e16+=1;e13L=(o[0]-0x956A1434)&M;e13R=(o[1]-0x956A1434)&M;a9L=(o[2]-0x956A1434)&M;a9R=(o[3]-0x956A1434)&M
   e12L=(o[4]-(o[6]&e13L)-0x435C9680)&M;e12R=(o[5]-(o[7]&e13R)-0x435C9680)&M
   a8L=(e12L+o[8]+(o[10]&a9L))&M;a8R=(e12R+o[9]+(o[11]&a9R))&M
   T11L=(o[19]-MJ(o[12],a9L,a8L))&M;T11R=(o[20]-MJ(o[13],a9R,a8R))&M
   C11L=(o[21]-CH(o[14],e13L,e12L))&M;C11R=(o[22]-CH(o[15],e13R,e12R))&M
   e11L=(C11L-0x8F387479)&M;e11R=(C11R-0xB000851B)&M;a7L=(e11L-T11L)&M;a7R=(e11R-T11R)&M
   T10L=(o[12]-S0(a9L)-MJ(a9L,a8L,a7L))&M;T10R=(o[13]-S0(a9R)-MJ(a9R,a8R,a7R))&M
   C10L=(o[23]-S1(e13L)-CH(e13L,e12L,e11L)-0x9BDC06A7)&M;C10R=(o[24]-S1(e13R)-CH(e13R,e12R,e11R)-0x9BDC06A7)&M
   r14=((a9R-a9L)-(S0(a8R)-S0(a8L))-((o[18]-o[17])-(S1(e12R)-S1(e12L))-0x0C03B9A8))&M
   e10L=(C10L-0x12345678)&M;e10R=(C10R-0x12345678-0xFFDFD000)&M;a6L=(e10L-T10L)&M;a6R=(e10R-T10R)&M
   if ((MJ(a8R,a7R,a6R)-MJ(a8L,a7L,a6L)+CH(e12L,e11L,e10L)-CH(e12R,e11R,e10R)-r14)&15)==0:f15+=1
 tr10=int(f15>64)
 nr=4 if ti==0 else 1;rok=0
 for j in range(nr):
  w=ctr256(c32,512+j)
  rok+=rch_12b(w[0]&0xFFF,w[1]&0xFFF,w[2]&0xFFF,w[3]&0xFFF,w[4]&0xFFF,w[5]&0xFFF,w[6],w[7]&0xFFF)
 return {"h8_outers":n_out,"q_hi":qh,"p16_hi":p16h,"p17_hi":p17h,"ex1_hi":ex1h,"eq16_hits":eq16,"trips_h8":tr8,"n10":n10,"eq16_lo4":e16,"f15_lo4":f15,"trips_h10":tr10,"rch_exact_n":nr,"rch_exact_ok":rok,"rch_miss":nr-rok}
def main():
 pl=json.loads(sys.stdin.read())
 out=[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))} for t in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
