"""Live R43 v6 H8/H10 census: complete uncapped production outers via RFC-8439 ChaCha20+HChaCha20 10-outer triples + BitSlice-v6 + lo11 + 5b LFSR + downstream caps + 12b find_rch_exact (0 file reads)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;EID=b"r43-v6-h8-h10-census"
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,131072,262144,0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
I17=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1,0,1,1,0,0,1)
WC=(0,1,1,2,3,3,5,6,6,7,8,9,10,10,11,12,13,13,16,17,18,21,22,24,27,28,30,32)
ST=((0,1),(2,1),(4,0),(5,1),(7,0),(8,1),(10,0),(11,0),(12,0),(13,1),(15,0),(16,0),(17,1),(19,0),(20,0),(21,0),(22,0),(23,0),(24,0),(25,0),(26,0),(27,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;rl=lambda x,n:((x<<n)|(x>>(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&(b|c))|(b&c)
A19=(0x0B4D133C+0x9F925B84)&M;E19=(0x8AA5001A+0x9F925B84)&M;KW9L=(0x240CA1CC+0x9F925B84)&M;KW9R=(KW9L+0x80000000)&M
KW8L=(0x0FC19DC6+0xFD0C39AD)&M;KW8R=(KW8L+0xEEFFE000)&M;K7L=0xEFBE4786;K7R=(K7L+0x09FE0000)&M;K6L=0xE49B69C1;K6R=(K6L+0x7EABBE80)&M
NK5=(-0xC19BF174)&M;D715=(0x20C810A2-0x00008320)&M;P8=(0x479,0x478,0x67D,0x67C,0x4F9,0x4F8,0x6FD,0x6FC);FB=(0x80,0x20801,0x440000,0x840801,0x40800204)
BD=(45019,34353554,52103474,159992445,2684354560,2684354560);FM=(0x0542E92A,0xDDEBFDBF,0xAF56C96B,0xDFFBFDFF,0xBFFFFDFF,M);FX=(0xF21C12C4,0,0,0,0x40000200,0)
def qr(x,a,b,c,d):
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],16);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],12)
 x[a]=(x[a]+x[b])&M;x[d]=rl(x[d]^x[a],8);x[c]=(x[c]+x[d])&M;x[b]=rl(x[b]^x[c],7)
def cb(sub,c0,ff=True):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+sub+[c0&M,(c0>>32)&M,0,0];x=list(st)
 for _ in range(10):
  for a,b,c,d in ((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)):qr(x,a,b,c,d)
 return [(x[i]+st[i])&M for i in range(16)] if ff else x[:4]+x[12:]
def up10(ws):
 bp=0;out=[]
 for _ in range(10):
  u=[]
  for mk,fx in zip(FM,FX):
   v=fx
   for b in range(32):
    if (mk>>b)&1:
     if (ws[bp>>5]>>(bp&31))&1:v|=1<<b
     bp+=1
   u.append(v)
  out.append(u)
 return out
def mk(u):
 A18,db,gb,hb,ER6,AL6=u;AL7,AR7=db|0x02000040,db|0x20140200;EL8,ER8=gb|0x40001284,gb|0x40083084;EL7,ER7=hb|0x20040200,hb;EL6=ER6^0x80000200;AR6=AL6^0x80000000
 a9s=(A19-S0(A18))&M;T9L=(a9s-MJ(A18,AL7,AL6))&M;T9R=(a9s-MJ(A18,AR7,AR6))&M;AL5=(E19-T9L)&M;AR5=(E19-T9R)&M
 EL5=(T9L-S1(EL8)-CH(EL8,EL7,EL6)-KW9L)&M;ER5=(T9R-S1(ER8)-CH(ER8,ER7,ER6)-KW9R)&M
 T8L=(A18-S0(AL7)-MJ(AL7,AL6,AL5))&M;T8R=(A18-S0(AR7)-MJ(AR7,AR6,AR5))&M;AL4=(EL8-T8L)&M;AR4=(ER8-T8R)&M
 EL4=(T8L-S1(EL7)-CH(EL7,EL6,EL5)-KW8L)&M;ER4=(T8R-S1(ER7)-CH(ER7,ER6,ER5)-KW8R)&M
 T7L=(AL7-S0(AL6)-MJ(AL6,AL5,AL4))&M;T7R=(AR7-S0(AR6)-MJ(AR6,AR5,AR4))&M;AL3=(EL7-T7L)&M;AR3=(ER7-T7R)&M
 cEL3=(T7L-S1(EL6)-CH(EL6,EL5,EL4)-K7L)&M;cER3=(T7R-S1(ER6)-CH(ER6,ER5,ER4)-K7R)&M
 T6L=(AL6-S0(AL5)-MJ(AL5,AL4,AL3))&M;T6R=(AR6-S0(AR5)-MJ(AR5,AR4,AR3))&M;AL2=(EL6-T6L)&M;AR2=(ER6-T6R)&M
 T5L=(AL5-S0(AL4)-MJ(AL4,AL3,AL2))&M;T5R=(AR5-S0(AR4)-MJ(AR4,AR3,AR2))&M;AL1=(EL5-T5L)&M;AR1=(ER5-T5R)&M
 T4L=(AL4-S0(AL3)-MJ(AL3,AL2,AL1))&M;T4R=(AR4-S0(AR3)-MJ(AR3,AR2,AR1))&M;AL0=(EL4-T4L)&M;AR0=(ER4-T4R)&M
 T3L=(AL3-S0(AL2)-MJ(AL2,AL1,AL0))&M;T3R=(AR3-S0(AR2)-MJ(AR2,AR1,AR0))&M
 T1Lb=(AL1-S0(AL0))&M;T1Rb=(AR1-S0(AR0))&M;C1Lb=(T5L-S1(EL4)+NK5)&M;C1Rb=(T5R-S1(ER4)+NK5)&M
 return (cEL3,cER3,(cEL3-T3L)&M,(cER3-T3R)&M,(T6L-S1(EL5)-(EL5&EL4)-K6L)&M,(T6R-S1(ER5)-(ER5&ER4)-K6R)&M,~EL5&M,~ER5&M,(S0(AL1)+(AL1&AL0)-AL2)&M,(S0(AR1)+(AR1&AR0)-AR2)&M,AL1^AL0,AR1^AR0,AL0,AR0,EL4,ER4,((T1Rb-T1Lb)-(C1Rb-C1Lb)+D715)&M,T3L,T3R,T1Lb,T1Rb,C1Lb,C1Rb,T4L,T4R)
def ev(o,w6,w7):
 e3L=(o[0]-w7)&M;e3R=(o[1]-w7)&M;a9L=(o[2]-w7)&M;a9R=(o[3]-w7)&M;e2L=(o[4]-(o[6]&e3L)-w6)&M;e2R=(o[5]-(o[7]&e3R)-w6)&M
 a8L=(e2L+o[8]+(o[10]&a9L))&M;a8R=(e2R+o[9]+(o[11]&a9R))&M
 return (MJ(o[13],a9R,a8R)+CH(o[14],e3L,e2L)-MJ(o[12],a9L,a8L)-CH(o[15],e3R,e2R)-o[16])&M
def leaf(o,w6,w7,ct):
 ct[4]+=1;e3L=(o[0]-w7)&M;e3R=(o[1]-w7)&M;a9L=(o[2]-w7)&M;a9R=(o[3]-w7)&M
 e2L=(o[4]-(o[6]&e3L)-w6)&M;e2R=(o[5]-(o[7]&e3R)-w6)&M;a8L=(e2L+o[8]+(o[10]&a9L))&M;a8R=(e2R+o[9]+(o[11]&a9R))&M
 T1L=(o[19]-MJ(o[12],a9L,a8L))&M;T1R=(o[20]-MJ(o[13],a9R,a8R))&M;C1L=(o[21]-CH(o[14],e3L,e2L))&M;C1R=(o[22]-CH(o[15],e3R,e2R))&M
 r5=((o[13]-o[12])-(S0(a9R)-S0(a9L))-((o[24]-o[23])-(S1(e3R)-S1(e3L))-0xFFDFD000))&M
 ca1=(C1R-T1R-0x20C810A2)&M;ca2=(C1L-T1L)&M;ce1=(C1R-0x20C810A2)&M;ce2=C1L
 mb,mx,lb,lx=a9R&a8R,a9R^a8R,a9L&a8L,a9L^a8L;rb,re,cb_,le=e3R&e2R,~e3R&M,e3L&e2L,~e3L&M
 if any((((mb^(mx&((ca1-p)&M)))+(cb_^(le&((ce2-p)&M)))-(lb^(lx&((ca2-p)&M)))-(rb^(re&((ce1-p)&M)))-r5)&0x7FF)==0 for p in P8):
  ct[5]+=1
  for j in range(32):
   w5=0x8F387479
   for k in range(5):
    if (j>>k)&1:w5^=FB[k]
   if (((mb^(mx&((ca1-w5)&M)))+(cb_^(le&((ce2-w5)&M))))&M)==(((lb^(lx&((ca2-w5)&M)))+(rb^(re&((ce1-w5)&M)))+r5)&M):ct[6]+=1;break
def rv6(o,ct):
 def dfs(si,w6,w7):
  lv,iq=ST[si];bf=0 if lv==0 else WC[lv-1];bt=WC[lv+iq]
  if iq:
   ct[0]+=1;ps=[(w6^(V28[lv] if b0 else 0),w7^(V28[lv+1] if b1 else 0)) for b1 in (0,1) for b0 in (0,1)]
  else:
   ct[2 if I17[lv] else 1]+=1;ps=[(w6^(V28[lv] if (br and not I17[lv]) else 0),w7^(V28[lv] if (br and I17[lv]) else 0)) for br in (0,1)]
  for c6,c7 in ps:
   e=ev(o,c6,c7)
   if (e>>bf)&1:continue
   ok=1
   for b in range(bf+1,bt):
    ct[3]+=1
    if (e>>b)&1:ok=0;break
   if ok:(leaf(o,c6,c7,ct) if si==21 else dfs(si+1,c6,c7))
 dfs(0,0x435C9680,0x956A1434)
def rch12(a,b,c,d,cr,cl,dw,ws):
 e1,f1=c&d,~c&0xFFF;e2,f2=a&b,~a&0xFFF;rh=((e2^(f2&((cr-ws)&0xFFF)))-(e1^(f1&((cl-ws)&0xFFF))))&0xFFF;yt=(s0((ws+dw)&M)-s0(ws))&0xFFF
 return int(any((((e2^(f2&((cr-w)&0xFFF)))-(e1^(f1&((cl-w)&0xFFF))))&0xFFF)==rh and ((s0((w+dw)&M)-s0(w))&0xFFF)==yt for w in range(4096)))
def run_trial(sb,ti):
 sub=cb(list(struct.unpack("<8I",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest())),0,False)
 nt=100 if ti==0 else 1;tot=[0]*7;tr8=0
 for g in range(nt):
  ws=cb(sub,3*g)+cb(sub,3*g+1)+cb(sub,3*g+2);ct=[0]*7
  for u in up10(ws):rv6(mk(u),ct)
  if any(v>BD[k] for k,v in enumerate(((ct[0]+30)//31,(ct[1]+30)//31,(ct[2]+30)//31,(ct[3]+30)//31,ct[4],ct[5]))):tr8+=1
  for k in range(7):tot[k]+=ct[k]
 n10=20 if ti==0 else 2;e4=f4=0
 for j in range(n10):
  for u in up10(cb(sub,512+3*j)+cb(sub,512+3*j+1)+cb(sub,512+3*j+2)):
   o=mk(u)
   if (ev(o,0x435C9680,0x956A1434)&15)==0:
    e4+=1;e3L=(o[0]-0x956A1434)&M;e3R=(o[1]-0x956A1434)&M;a9L=(o[2]-0x956A1434)&M;a9R=(o[3]-0x956A1434)&M
    e2L=(o[4]-(o[6]&e3L)-0x435C9680)&M;e2R=(o[5]-(o[7]&e3R)-0x435C9680)&M;a8L=(e2L+o[8]+(o[10]&a9L))&M;a8R=(e2R+o[9]+(o[11]&a9R))&M
    T1L=(o[19]-MJ(o[12],a9L,a8L))&M;T1R=(o[20]-MJ(o[13],a9R,a8R))&M;C1L=(o[21]-CH(o[14],e3L,e2L))&M;C1R=(o[22]-CH(o[15],e3R,e2R))&M
    e1L=(C1L-0x8F387479)&M;e1R=(C1R-0xB000851B)&M;a7L=(e1L-T1L)&M;a7R=(e1R-T1R)&M
    T0L=(o[12]-S0(a9L)-MJ(a9L,a8L,a7L))&M;T0R=(o[13]-S0(a9R)-MJ(a9R,a8R,a7R))&M
    C0L=(o[23]-S1(e3L)-CH(e3L,e2L,e1L)-0x9BDC06A7)&M;C0R=(o[24]-S1(e3R)-CH(e3R,e2R,e1R)-0x9BDC06A7)&M
    r4=((a9R-a9L)-(S0(a8R)-S0(a8L))-((o[18]-o[17])-(S1(e2R)-S1(e2L))-0x0C03B9A8))&M
    e0L=(C0L-0x12345678)&M;e0R=(C0R-0x12345678-0xFFDFD000)&M;a6L=(e0L-T0L)&M;a6R=(e0R-T0R)&M
    if ((MJ(a8R,a7R,a6R)-MJ(a8L,a7L,a6L)+CH(e2L,e1L,e0L)-CH(e2R,e1R,e0R)-r4)&15)==0:f4+=1
 nr=4 if ti==0 else 1;rok=sum(rch12(w[0]&0xFFF,w[1]&0xFFF,w[2]&0xFFF,w[3]&0xFFF,w[4]&0xFFF,w[5]&0xFFF,w[6],w[7]&0xFFF) for j in range(nr) for w in [cb(sub,1024+j)])
 return {"h8_outers":nt*10,"q_hi":tot[0]//31,"p16_hi":tot[1]//31,"p17_hi":tot[2]//31,"ex1_hi":tot[3]//31,"eq16_hits":tot[4],"f15_lo11_hits":tot[5],"f15_hits":tot[6],"trips_h8":tr8,"eq16_lo4":e4,"f14_lo4":f4,"trips_h10":int(tot[6]>64 or f4>64),"rch_exact_n":nr,"rch_exact_ok":rok,"rch_miss":nr-rok}
def main():
 pl=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(t["seed"])),int(t.get("trial",t.get("trial_index",0))))} for t in pl.get("trials",[])]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
