import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;B31=0x80000000;T10=0x770D29E2;W9W=0x5DE47F79;DW9=0x0A47179E
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW21=0x9F925B84;RW20=0xFD0C39AD;RW19=0x956A1434;RW18B=0x435C9680;RW18M=0xE15EB280;RW17M=0x8F7E7CF8;RW16M=0x4C769744
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW16=0xFFDFD000;DW15=0x0C03B9A8;DW14=0xBFFE7C41
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=E1_20=0x20040200;DE19=0x7FFFFE00
CG0M=0x58A91495;CG0V=0x50081084;CG2M=0x50A11494;CG2V=0x40001084;CG4M=0x40000200;K6_SUP=0x40A11494
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
LAM_LCB=9.400000
PFX_IS19=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
BS_IS19=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
WIN_CAPS=((9899300000000000.0,9.859823e+15,1.615433e+20,16384.0),(1.0893e+16,1.084951e+16,1.777584e+20,16384.0),(1.5594e+16,1.553094e+16,2.544589e+20,16384.0),(2.0334e+16,2.025276e+16,6.636424e+20,32768.0),(17965000000000.0,1.789313e+13,9.161281e+15,512.0))
IMG=(0xFFE05000,0xFFDFD000)
BWL9=(1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
BWR9=(1747687191,3973935676,794687149,910450647,3225159488,3808732247,313083506)
S7F=((1140336987,2741846734,894876446,3842603612,1154257760,301142363,1002404732,1548247954,36207806),(2409832393,945349209,15959055,4090007302,2751928071,1316239627,4254405727,2610495765,3270888983),(1859025664,1645109533,1049238314,1883502721,1260540414,245510386,3371638525,4062629891,626652226),(1457109871,556886860,603128297,1235686368,2177893452,3785251548,3035436800,2348276497,1351116994),(404881800,162875691,2659020082,1879636177,2716537560,1900326811,1369974881,3207386502,1604029445),(1667166911,2668301237,2699885785,1320402107,1328214427,2480917186,1059289507,968966926,3727684239),(3034760245,1205525355,1289775742,2278512144,3565567215,3451153137,248438632,3323711051,1100224697))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex45(m):
 W=list(m)
 for t in range(16,45): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c45(cv,m):
 W=ex45(m);s=cv
 for r in range(45): s=stp(s,W[r],K45[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s22(u):
 A20=(u[0]&(~(CXA|CG0M)&M32))|(RAPM|CG0V);db=u[1]&(~MA20&M32);gb=u[2]&(~(ME21|CG2M)&M32);hb=u[3]&(~ME20&M32);e4=u[4]|CG4M
 return ((RCA+RW21)&M32,A20,db|A1_20,u[5],(RCE+RW21)&M32,gb|(E1_21|CG2V),hb|E1_20,(e4+DE19)&M32),((RCA+RW21)&M32,A20,db|A2_20,u[5]^B31,(RCE+RW21)&M32,gb|(E2_21|CG2V),hb,e4)
def static_kat():
 dw10=(BWR9[1]-BWL9[1])&M32;sok=0
 for w08 in S7F:
  wl=list(w08)+list(BWL9);wr=list(w08)+list(BWR9)
  WL,WR=ex45(wl),ex45(wr)
  if WL[16]==RW16M and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17M and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18M and ((WR[18]-WL[18])&M32)==DW18 and WL[19]==RW19 and ((WR[19]-WL[19])&M32)==DW19 and WL[20]==RW20 and ((WR[20]-WL[20])&M32)==DW20 and WL[21]==RW21 and ((WR[21]-WL[21])&M32)==B31 and ((WR[30]-WL[30])&M32)==B31 and all(WL[t]==WR[t] for t in range(22,30)) and all(WL[t]==WR[t] for t in range(31,45)): sok+=1
 v18=[v for f,v in zip(PFX_IS19,PFX_VEC) if not f]+[v for f,v in zip(BS_IS19,BS_VEC) if not f]
 v19=[v for f,v in zip(PFX_IS19,PFX_VEC) if f]+[v for f,v in zip(BS_IS19,BS_VEC) if f]
 s18=[RW18B]
 for bv in v18: s18+=[x^bv for x in s18]
 b18=sum(1 for w in s18 if ((d0a(w,DW18)+DW17)&M32)!=0)
 br_ok=1 if (len(set(s18))==8192 and b18==0) else 0
 s19=[RW19]
 for bv in v19: s19+=[x^bv for x in s19]
 b19=sum(1 for w in s19 if ((d0a(w,DW19)+DW18)&M32)!=0 or ((d1a(w,DW19)+DW14-B31)&M32)!=0)
 f19_ok=1 if (len(set(s19))==32768 and b19==0) else 0
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW17)+DW16)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0
 k6=0
 for j in range(64):
  w20=RW20
  for k in range(6):
   if (j>>k)&1: w20^=B6[k]
  dw=w20^RW20
  if (dw&(~K6_SUP&M32))==0 and (((dw>>4)^(dw>>23))&1)==0 and (((dw>>2)^(dw>>21))&1)==0 and (((dw>>2)^(dw>>30))&1)==0 and ((d0a(w20,DW20)+DW19)&M32)==0 and ((d1a(w20,DW20)+DW15)&M32)==0: k6+=1
 w910_ok=1 if (((d0a(W9W,DW9)+DW17)&M32)==0 and d0a(BWL9[1],dw10)==T10 and ((d1a(BWL9[5],DW14)+DW9)&M32)==DW16 and ((DW18+T10+DW9)&M32)==0) else 0
 exps=[((W-mu)**2)/(2.0*(vs+bp*(W-mu)/3.0)) for W,mu,vs,bp in WIN_CAPS]
 mn_exp=round(min(exps)/1e6,4) if exps else 0.0
 pmiss=round(math.exp(-LAM_LCB),8)
 return {"sched7_ok":sok,"br1_8192_ok":br_ok,"f19_32768_ok":f19_ok,"f17_gray32_ok":gok,"k6_64_ok":k6,"fixed_w9_w10_ok":w910_ok,"h8_min_exp_e6":mn_exp,"h11_p1_miss":pmiss,"all_kat_ok":1 if (sok==7 and br_ok==1 and f19_ok==1 and gok==1 and k6==64 and w910_ok==1 and mn_exp>=0.1) else 0}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K45[r])
  W=ex45(blk);sh=s15
  for r in range(15,45): sh=stp(sh,W[r],K45[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c45(IV,blk) else 0
  u=blk[:6];w22=blk[6];L,R=mk_s22(u);L1=stp(L,w22,K45[22]);R1=stp(R,w22,K45[22])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  h11_hit=1 if any((w&15)==0 for w in blk) else 0
  obs={"c45_ok":hok,"core22_ok":cok,"h11_m1_hit":h11_hit,"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_p9_v4] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
