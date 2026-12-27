import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;B31=0x80000000;T9=0x17C1A661;W8W=0x0046CBE2;DW8=0x69929B1F
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW20=0x9F925B84;RW19=0xFD0C39AD;RW18=0x956A1434;RW17B=0x435C9680;RW17M=0xE1DE8280;RW16M=0x8F387479
DW19=0xEEFFE000;DW18=0x09FE0000;DW17=0x7EABBE80;DW16=0x20C810A2;DW15=0xFFDFD000;DW14=0x0C03B9A8;DW13=0xBFFE7C41
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
LAM_LCB=0.620000
PFX_IS18=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
BS_IS18=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
WIN_CAPS=((2.05e+16,2.02e+16,4.418194e+18,16384.0),(3.5e+16,3.465e+16,1.000959e+19,32768.0),(580000000000000.0,570000000000000.0,3.156830e+16,4096.0),(16000000000000.0,12000000000000.0,2.098893e+14,1024.0),(24000000000000.0,19000000000000.0,6.963627e+14,4096.0))
IMG=(0xFFE05000,0xFFDFD000)
BWL8=(4639714,3030130512,2217295640,102221318,1036702868,1076093107,259501196,2152533449)
BWR8=(1775855361,425606053,886367712,4070789195,1429909828,2252020,461071924,2150424009)
S7F=((4284637207,2182275215,4194022307,1589128880,1457120350,1827754611,2740724720,1918288043),(2351549757,3131042531,1892699571,2989357888,1109703854,1698487287,758599144,3585828694),(953660597,391609552,2328259146,1831057942,480511329,2126609621,2024762269,2508732463),(1759467570,3997116364,3603489330,3430662074,1597842193,2939094833,2609422149,4193149019),(388205952,2406010206,1831634629,431854149,784834427,2911579164,2451776649,2828885364),(313444846,3801812541,1050607818,658324011,934074651,2184861996,3802591442,2478941699),(4284583740,806769682,701570338,91908437,4226437201,424816457,3134658260,2461924493))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex44(m):
 W=list(m)
 for t in range(16,44): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c44(cv,m):
 W=ex44(m);s=cv
 for r in range(44): s=stp(s,W[r],K44[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s21(u):
 A19=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);e4=u[4]
 return ((RCA+RW20)&M32,A19,db|A1_19,u[5],(RCE+RW20)&M32,gb|E1_20,hb|E1_19,(e4+DE18)&M32),((RCA+RW20)&M32,A19,db|A2_19,u[5]^B31,(RCE+RW20)&M32,gb|E2_20,hb,e4)
def static_kat():
 dw9=(BWR8[1]-BWL8[1])&M32;sok=0
 for w07 in S7F:
  wl=list(w07)+list(BWL8);wr=list(w07)+list(BWR8)
  WL,WR=ex44(wl),ex44(wr)
  if WL[16]==RW16M and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17M and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18 and ((WR[18]-WL[18])&M32)==DW18 and WL[19]==RW19 and ((WR[19]-WL[19])&M32)==DW19 and WL[20]==RW20 and ((WR[20]-WL[20])&M32)==B31 and ((WR[29]-WL[29])&M32)==B31 and all(WL[t]==WR[t] for t in range(21,29)) and all(WL[t]==WR[t] for t in range(30,44)): sok+=1
 v17=[v for f,v in zip(PFX_IS18,PFX_VEC) if not f]+[v for f,v in zip(BS_IS18,BS_VEC) if not f]
 v18=[v for f,v in zip(PFX_IS18,PFX_VEC) if f]+[v for f,v in zip(BS_IS18,BS_VEC) if f]
 s17=[RW17B]
 for bv in v17: s17+=[x^bv for x in s17]
 b17=sum(1 for w in s17 if ((d0a(w,DW17)+DW16)&M32)!=0)
 br_ok=1 if (len(set(s17))==8192 and b17==0) else 0
 s18=[RW18]
 for bv in v18: s18+=[x^bv for x in s18]
 b18=sum(1 for w in s18 if ((d0a(w,DW18)+DW17)&M32)!=0 or ((d1a(w,DW18)+DW13-B31)&M32)!=0)
 f18_ok=1 if (len(set(s18))==32768 and b18==0) else 0
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW16)+DW15)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0
 w89_ok=1 if (((d0a(W8W,DW8)+DW16)&M32)==0 and d0a(BWL8[1],dw9)==T9) else 0
 exps=[((W-mu)**2)/(2.0*(vs+bp*(W-mu)/3.0)) for W,mu,vs,bp in WIN_CAPS]
 mn_exp=round(min(exps)/1e6,4) if exps else 0.0
 pmiss=round(math.exp(-LAM_LCB),6)
 return {"sched7_ok":sok,"br1_8192_ok":br_ok,"f18_32768_ok":f18_ok,"f16_gray32_ok":gok,"dim_joint":28,"fixed_w8_w9_ok":w89_ok,"h8_min_exp_e6":mn_exp,"h11_p1_miss":pmiss,"all_kat_ok":1 if (sok==7 and br_ok==1 and f18_ok==1 and gok==1 and w89_ok==1 and mn_exp>=1000.0) else 0}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K44[r])
  W=ex44(blk);sh=s15
  for r in range(15,44): sh=stp(sh,W[r],K44[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c44(IV,blk) else 0
  u=blk[:6];w21=blk[6];L,R=mk_s21(u);L1=stp(L,w21,K44[21]);R1=stp(R,w21,K44[21])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  # Reduced-scale H11 M_max=1 single-core first-hit composition sample (n=16 windows, p=1/16 -> lam=1, stops on 1st hit!)
  h11_hit=1 if any((w&15)==0 for w in blk) else 0
  obs={"hoist44_ok":hok,"core21_ok":cok,"h11_m1_hit":h11_hit,"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r44_p8_v1] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
