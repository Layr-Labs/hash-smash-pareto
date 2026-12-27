import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;T7=0x00000100
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW18=0x9F925B84;RW17=0xFD0C39AD;RW16=0x956A1434;RW15=0x435C9680
DW17=0xEEFFE000;DW16=0x09FE0000;DW15=0x7EABBE80;DW14=0x20C810A2;DW13=0xFFDFD000;DW12=0x0C03B9A8;DW11=0xBFFE7C41;DW6=0x81544080
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
K6B=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
LAM_LCB=19.000000
MAX_CORES=48
PFX_IS16=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
BS_IS16=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
WIN_CAPS=((19520000000.0,19200000000.0,4.277319e+12,16384.0),(33540000000.0,33000000000.0,9.685958e+12,32768.0),(560000000.0,542000000.0,3.044702e+10,4096.0),(15000000.0,11200000.0,2.006176e+08,1024.0),(23500000.0,17200000.0,6.637808e+08,4096.0))
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
T7_D=(0x5FB92521,0xE0CB6F63,0xB725062B,0x18F9D4BB,0x6E4A8C57,0x9B7B7966,0x58126EC8,0xEF9DF8B1,0xA988298F,0x3DF4CF1A,0x2450BB15,0x0F4F17E2,0x41270AE5,0xC5A07402,0xFDF330E9,0x8D55B93F,0x744FEE7A,0xB726F9D5,0x00A96FAE,0x46BCBE94,0xCA971CE0,0xE39DE12D,0xA9DF5E5E,0x3D5A20B8)
BWL6=(772293264,280560640,1556834122,1523762304,478256770,1073920004,67192962,421334209,2407431288,3781005952)
BWR6=(2942075664,1325408545,3581329061,3210686151,66157586,78917,268763690,419224769,2957413658,1611223296)
S7F=((860686075,3053629527,1806250999,2406575984,2960639738,157670354,2428493386),(736755974,3873812534,3126710542,3793147898,2762044773,1097220753,817567308),(3354810525,2033365777,2384061378,1858152166,3631218222,3430852078,817863752),(2218143444,2638950669,2563541244,3050749795,1619578326,2019623060,2965343894),(2924138797,324045789,1426198638,2995475329,181447594,37669957,821664848),(3054204069,1530072237,4148260007,752259423,126035660,340015110,2969126402),(90888192,3526240745,2064808577,2111711759,2968580310,3959513879,2428214406))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex42(m):
 W=list(m)
 for t in range(16,42): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c42(cv,m):
 W=ex42(m);s=cv
 for r in range(42): s=stp(s,W[r],K42[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s19(u):
 A17=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);gb=u[2]&(~(ME20|C2M)&M32);hb=u[3]&(~ME19&M32);e4=u[4]|C4V
 return ((RCA+RW18)&M32,A17,db|A1_19,u[5],(RCE+RW18)&M32,gb|(E1_20|C2V),hb|E1_19,(e4+DE18)&M32),((RCA+RW18)&M32,A17,db|A2_19,u[5]^B31,(RCE+RW18)&M32,gb|(E2_20|C2V),hb,e4)
def _cnt_f7(d7):
 S=[sum(((s0(1<<b)>>r)&1)<<b for b in range(32)) for r in range(32)]
 for j,D in enumerate(T7_D):
  c=d7^D
  if c&1: continue
  fx=(d7^c)&0x7FFFFFFF
  if (((c>>1)^d7)&((~fx)&0x7FFFFFFF))!=0: continue
  pv={}
  for b in range(31):
   if (fx>>b)&1: pv[b]=(1<<b,(c>>(b+1))&1)
  ok=1
  for k in range(j+1):
   m=S[8+k];v=0 if (j<23 and k==j) else 1
   while m:
    p=31
    while p>=0 and not ((m>>p)&1): p-=1
    if p in pv: pm,pp=pv[p];m^=pm;v^=pp
    else: pv[p]=(m,v);break
   else:
    if v: ok=0;break
  if ok and len(pv)<=17: return 1<<(32-len(pv))
 return 0
def _pois_gt(lam,km):
 s=0.0;lt=-lam
 for k in range(km+1): s+=math.exp(lt);lt+=math.log(lam)-math.log(k+1)
 return max(0.0,1.0-s)
def static_kat():
 dw7=(BWR6[1]-BWL6[1])&M32;sok=0
 for w0,w1,w2,w3,w4,w5,w7 in S7F:
  wl=[w0,w1,w2,w3,w4,w5,BWL6[0],w7]+list(BWL6[2:]);wr=[w0,w1,w2,w3,w4,w5,BWR6[0],(w7+dw7)&M32]+list(BWR6[2:])
  WL,WR=ex42(wl),ex42(wr)
  if WL[16]==RW16 and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17 and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18 and ((WR[18]-WL[18])&M32)==B31 and ((WR[27]-WL[27])&M32)==B31 and d0a(w7,dw7)==T7 and all(WL[t]==WR[t] for t in range(19,27)) and all(WL[t]==WR[t] for t in range(28,42)): sok+=1
 v15=[v for f,v in zip(PFX_IS16,PFX_VEC) if not f]+[v for f,v in zip(BS_IS16,BS_VEC) if not f]
 v16=[v for f,v in zip(PFX_IS16,PFX_VEC) if f]+[v for f,v in zip(BS_IS16,BS_VEC) if f]
 s15=[RW15]
 for bv in v15: s15+=[x^bv for x in s15]
 br_ok=1 if (len(set(s15))==8192 and all(((d0a(w,DW15)+DW14)&M32)==0 for w in s15)) else 0
 s16=[RW16]
 for bv in v16: s16+=[x^bv for x in s16]
 f16_ok=1 if (len(set(s16))==32768 and all(((d0a(w,DW16)+DW15)&M32)==0 and ((d1a(w,DW16)+DW11-B31)&M32)==0 for w in s16)) else 0
 s17=[RW17]
 for bv in K6B: s17+=[x^bv for x in s17]
 k6_ok=1 if (len(set(s17))==64 and all(((d0a(w,DW17)+DW16)&M32)==0 for w in s17)) else 0
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW14)+DW13)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0
 f7c=_cnt_f7(dw7)
 exps=[round(((W-mu)**2)/(2.0*(vs+bp*(W-mu)/3.0)),2) for W,mu,vs,bp in WIN_CAPS]
 povf=round(_pois_gt(LAM_LCB,MAX_CORES)*1e10,4)
 return {"sched7_ok":sok,"br1_8192_ok":br_ok,"f16_32768_ok":f16_ok,"k6_64_ok":k6_ok,"f14_gray32_ok":gok,"anchor_f7_card":f7c,"h8_exp_pfx15":exps[0],"h8_exp_pfx16":exps[1],"h8_exp_bs64":exps[2],"h8_exp_eq15":exps[4],"d2_ovf_e10":povf,"all_kat_ok":1 if (sok==7 and br_ok==1 and f16_ok==1 and k6_ok==1 and gok==1 and f7c>=32768 and min(exps)>=500.0) else 0}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K42[r])
  W=ex42(blk);sh=s15
  for r in range(15,42): sh=stp(sh,W[r],K42[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c42(IV,blk) else 0
  u=blk[:6];w19=blk[6];L,R=mk_s19(u);L1=stp(L,w19,K42[19]);R1=stp(R,w19,K42[19])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  obs={"hoist42_ok":hok,"core19_ok":cok,"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_b31_routeB] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
