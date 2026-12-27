import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000
P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(p**.5%1*2**32)for p in P[:8]);K=tuple(int(p**(1/3)%1*2**32)for p in P)
RW8,RW7,RW6,RW5=0x9F925B84,0xFD0C39AD,0x956A1434,0x435C9680
D7,D6,D5,D4,D3,D1=0xEEFFE000,0x09FE0000,0x7EABBE80,0x20C810A2,0xFFDFD000,0xBFFE7C41
LAM_LCB=70.000000
MAX_CORES=128
V28=(1,0x200015,2,2,4,8,8,32,64,0x811040,128,0x20100100,512,0x2A000400,0x80084400,2048,0x801000,8192,0x10002000,65536,1<<17,1<<18,1<<21,1<<22,5<<24,0x88000000,1<<28,1<<30)
I28=0x9a4deca
WIN_CAPS=((387090000000000,385140273851991,257639711647799552,139557),(425775000000000,423810676884174,610854240197275136,106496016),(609600000000000,606617217423695,787754549912498176,161520768),(794850000000000,791213525377734,2302531179950347008,495976576),(715000000000,693221193841,217597668919013,268435456))
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
T7D=(0x5FB92521,0xE0CB6F63,0xB725062B,0x18F9D4BB,0x6E4A8C57,0x9B7B7966,0x58126EC8,0xEF9DF8B1,0xA988298F,0x3DF4CF1A,0x2450BB15,0x0F4F17E2,0x41270AE5,0xC5A07402,0xFDF330E9,0x8D55B93F,0x744FEE7A,0xB726F9D5,0xA96FAE,0x46BCBE94,0xCA971CE0,0xE39DE12D,0xA9DF5E5E,0x3D5A20B8)
BL=(0x2e084290,0x10b90400,0x5ccb674a,0x5ad2c480,0x1c819e82,0x4002b804,0x4014882,0x191d0cc1,0x8f7e7c78,0xe15d9280)
BR=(0xaf5c8310,0x4f002121,0xd576bea5,0xbf5f2ec7,0x3f17c12,0x13445,0x1005022a,0x18fcdcc1,0xb0468d1a,0x60095100)
S7=((0x334d06fb,0xb602b057,0x6ba933f7,0x8f716f70,0xb077c6fa,0x965dbd2,0x90bfde4a),(0x2bea0106,0xe6e5b036,0xba5dd10e,0xe216d7fa,0xa4a17565,0x41664291,0x30bb164c),(0xc7f6589d,0x7932b311,0x8e19e3c2,0x6ec126e6,0xd86ffe2e,0xcc7ea5ee,0x30bf9c48),(0x84362ed4,0x9d4b310d,0x98cc88fc,0xb5d6bf63,0x6088cdd6,0x78610094,0xb0bf8e96),(0xae4ad12d,0x13508bdd,0x5502106e,0xb28b5381,0xad0abaa,0x23ecc45,0x30f99c50),(0xb60b74a5,0x5b330cad,0xf7416ca7,0x2cd6915f,0x78326cc,0x14443806,0xb0f94602),(0x56ad800,0xd22e29e9,0x7b127a81,0x7dde2a0f,0xb0f0f0d6,0xec016317,0x90bb9c86))
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:(rr(x,7)^rr(x,18)^x>>3)&M;s1=lambda x:(rr(x,17)^rr(x,19)^x>>10)&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:(e&f)^(~e&M&g);MJ=lambda a,b,c:a&b^a&c^b&c
d0=lambda w,d:s0(w+d&M)-s0(w)&M;d1=lambda w,d:s1(w+d&M)-s1(w)&M
def stp(s,w,k):a,b,c,d,e,f,g,h=s;t=h+S1(e)+CH(e,f,g)+k+w&M;return(t+S0(a)+MJ(a,b,c)&M,a,b,c,d+t&M,e,f,g)
def ex42(m):
 W=list(m)
 for t in range(16,42):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 return W
def c42(cv,m):
 W=ex42(m);s=cv
 for r in range(42):s=stp(s,W[r],K[r])
 return tuple(cv[i]+s[i]&M for i in range(8))
def mk(u):
 a=u[0]&0x0542E92A|0xF21C12C4;d=u[1]&0xDDEBFDBF;g=u[2]&0xAF56C96B;h=u[3]&0xDFFBFDFF;e=u[4]|0x40000200;A=0x0B4D133C+RW8&M;E=0x8AA5001A+RW8&M
 return(A,a,d|0x02000040,u[5],E,g|0x40001084|512,h|0x20040200,e+0x7FFFFE00&M),(A,a,d|0x20140200,u[5]^B,E,g|0x40083084,h,e)
def cf7(d7):
 S=[sum((s0(1<<b)>>r&1)<<b for b in range(32))for r in range(32)]
 for j,D in enumerate(T7D):
  c=d7^D
  if c&1:continue
  fx=(d7^c)&0x7FFFFFFF
  if((c>>1^d7)&(~fx&0x7FFFFFFF))!=0:continue
  pv={b:(1<<b,c>>b+1&1)for b in range(31)if fx>>b&1};ok=1
  for k in range(j+1):
   m,v=S[8+k],0 if(j<23 and k==j)else 1
   while m:
    p=m.bit_length()-1
    if p in pv:pm,pp=pv[p];m^=pm;v^=pp
    else:pv[p]=(m,v);break
   else:
    if v:ok=0;break
  if ok and len(pv)<=17:return 1<<32-len(pv)
 return 0
def pg(l,km):
 s=0.0;t=-l
 for k in range(km+1):s+=math.exp(t);t+=math.log(l)-math.log(k+1)
 return max(0.0,1.0-s)
def skat():
 dw7=BR[1]-BL[1]&M;sok=0
 for w in S7:
  WL=ex42(list(w[:6])+[BL[0],w[6]]+list(BL[2:]));WR=ex42(list(w[:6])+[BR[0],w[6]+dw7&M]+list(BR[2:]))
  sok+=WL[16]==RW6 and(WR[16]-WL[16]&M)==D6 and WL[17]==RW7 and(WR[17]-WL[17]&M)==D7 and WL[18]==RW8 and(WR[18]-WL[18]&M)==B and(WR[27]-WL[27]&M)==B and d0(w[6],dw7)==256 and all(WL[t]==WR[t]for t in range(19,27))and all(WL[t]==WR[t]for t in range(28,42))
 s15=[RW5];s16=[RW6];s17=[RW7]
 for i,v in enumerate(V28):
  if I28>>i&1:s16+=[x^v for x in s16]
  else:s15+=[x^v for x in s15]
 for v in(0x80,0x400,0x1000,0x10000,0x800010,0x40200004):s17+=[x^v for x in s17]
 br=int(len(set(s15))==8192 and all((d0(w,D5)+D4&M)==0 for w in s15))
 f16=int(len(set(s16))==32768 and all((d0(w,D6)+D5&M)==0 and(d1(w,D6)+D1-B&M)==0 for w in s16))
 k6=int(len(set(s17))==64 and all((d0(w,D7)+D6&M)==0 for w in s17))
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i:w^=gb[(i&-i).bit_length()-1]
  if any((d0(w,D4)+D3+im&M)==0 for im in IMG):fs.add(w)
 gok=int(len(fs)==32);f7c=cf7(dw7)
 exps=[round((W-mu)**2/(2.0*(vs+bp*(W-mu)/3.0)),2)for W,mu,vs,bp in WIN_CAPS]
 pv=round(pg(LAM_LCB,MAX_CORES)*1e10,4)
 return{"sched7_ok":sok,"br1_8192_ok":br,"f16_32768_ok":f16,"k6_64_ok":k6,"f14_gray32_ok":gok,"anchor_f7_card":f7c,"h8_exp_qhi":exps[0],"h8_exp_p15hi":exps[1],"h8_exp_p16hi":exps[2],"h8_exp_eq15":exps[4],"d2_ovf_e10":pv,"all_kat_ok":int(sok==7 and br and f16 and k6 and gok and f7c>=32768 and min(exps)>=1.0)}
t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=skat();out=[]
for it in req.get("trials",[]):
 i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
 blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s=IV
 for r in range(15):s=stp(s,blk[r],K[r])
 W=ex42(blk)
 for r in range(15,42):s=stp(s,W[r],K[r])
 hok=int(tuple(IV[j]+s[j]&M for j in range(8))==c42(IV,blk))
 L,R=mk(blk[:6]);L1,R1=stp(L,blk[6],K[19]),stp(R,blk[6],K[19])
 obs={"hoist42_ok":hok,"core19_ok":int((L1[0]-R1[0]&M)==B and L1[4]==R1[4]),"complete":1}
 if i==0:obs.update(sk)
 out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
sys.stderr.write(f"[verify_r42_b31_routeB] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
