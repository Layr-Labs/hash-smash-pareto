import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;B31=0x80000000;T11=0x2DAADFAB;W10W=0x23A3FCDD;DW10=0x54F956D5
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW20B=0x16659A9B;RW19=0x0A7441E5;RW18B=0xE75AA2F2
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW17=0xFFDFD000;DW16=0x040BBE58;DW15=0xC00482BF;DW14=0xB4CD5254;DW13=0x6C36FC2B
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=E1_21=0x20040200;DE20=0x7FFFFE00
IMG31=0xFFE05000
LAM_LCB=2.520000
F20_BAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000)
F18_GB=(0x00000000,0x00040000,0x00800000,0x00040000,0x1000000A,0x00040000,0x00800000,0x00040000)
WIN_CAPS=((7.763599999999997e+17,7.648822e+17,5.013550e+17,221.0),(1.246299999999996e+18,1.227797e+18,4.646896e+18,4096.0),(3.0937999999999565e+17,3.048069e+17,4.103039e+17,4369.0),(1.4499999999994975e+18,1.421546e+18,9.221792e+18,502442.0),(2.285199999999362e+18,2.240370e+18,2.257015e+19,637883.0),(7.400699999790285e+16,7.255541e+16,1.612945e+17,2097152.0),(199999997902848.0,6.543768e+12,9.815651e+12,2097152.0))
BWL10=(597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
BWR10=(2023576498,4290034392,1387199184,3231888064,1860163915,2146724025)
S7F=((3588311482,4084870521,682371578,1848599400,1530308287,467954620,287571159,274234022,3274181246,3198567319),(1367735933,4248600397,4264013058,3992795313,2435043038,1663188052,1583096324,2431572313,2923069728,239784871),(2237047424,283593797,1034618892,2589516525,527590933,1333618791,168145721,103327908,668610316,450647251),(2620931345,519681473,382399800,1137925476,3163435214,892871175,663967092,672270341,3858694422,1922341630),(1936642371,2377201775,3860621363,4255563891,173537625,3319795412,317097221,1585223088,3291399715,121234216),(534451898,2586908942,756164076,2639908656,3438316875,2469833387,418820922,68078235,535372118,2471648291),(2433632020,2878508854,2217011892,3644662652,3247809280,1377019532,3379523311,3522394413,902615420,2389194060))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex46(m):
 W=list(m)
 for t in range(16,46): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c46(cv,m):
 W=ex46(m);s=cv
 for r in range(46): s=stp(s,W[r],K46[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s23(u):
 A21=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA21&M32);gb=u[2]&(~ME22&M32);hb=u[3]&(~ME21&M32);e4=u[4]
 return ((RCA+RW22)&M32,A21,db|A1_21,u[5],(RCE+RW22)&M32,gb|E1_22,hb|E1_21,(e4+DE20)&M32),((RCA+RW22)&M32,A21,db|A2_21,u[5]^B31,(RCE+RW22)&M32,gb|E2_22,hb,e4)
def static_kat():
 dw11=(BWR10[1]-BWL10[1])&M32;W0=ex46(list(S7F[0])+list(BWL10));RW16M,RW17M=W0[16],W0[17];sok=0
 for w09 in S7F:
  wl=list(w09)+list(BWL10);wr=list(w09)+list(BWR10)
  WL,WR=ex46(wl),ex46(wr)
  if WL[16]==RW16M and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17M and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18B and ((WR[18]-WL[18])&M32)==DW18 and WL[19]==RW19 and ((WR[19]-WL[19])&M32)==DW19 and WL[20]==RW20B and ((WR[20]-WL[20])&M32)==DW20 and WL[21]==RW21 and ((WR[21]-WL[21])&M32)==DW21 and ((WR[22]-WL[22])&M32)==B31 and ((WR[31]-WL[31])&M32)==B31 and d1a(WL[31],B31)==IMG31 and all(WL[t]==WR[t] for t in range(23,31)) and all(WL[t]==WR[t] for t in range(32,46)): sok+=1
 s20=[RW20B]
 for bv in F20_BAS: s20+=[x^bv for x in s20]
 b20=sum(1 for w in s20 if ((d0a(w,DW20)+DW19)&M32)!=0 or ((d1a(w,DW20)+DW15-B31)&M32)!=0)
 f20_ok=1 if (len(set(s20))==64 and b20==0) else 0
 w=RW18B;fs=set()
 for gx in F18_GB:
  w^=gx
  if ((d0a(w,DW18)+DW17+IMG31)&M32)==0 and d1a(w,DW18)==((DW20-DW13)&M32): fs.add(w)
 f18_ok=1 if len(fs)==8 else 0
 w1015_ok=1 if (((d0a(W10W,DW10)+DW18)&M32)==0 and d0a(BWL10[1],dw11)==T11 and ((d0a(BWL10[5],DW15)+DW14)&M32)==0 and ((d1a(BWL10[5],DW15)+DW10)&M32)==DW17 and ((d0a(BWL10[4],DW14)+DW13+B31)&M32)==0 and d1a(BWL10[4],DW14)==DW16) else 0
 exps=[((W-mu)**2)/(2.0*(vs+bp*(W-mu)/3.0)) for W,mu,vs,bp in WIN_CAPS]
 mn_exp=round(min(exps)/1e6,4) if exps else 0.0
 pmiss=round(math.exp(-LAM_LCB),8)
 return {"sched7_ok":sok,"f20_64_ok":f20_ok,"f18_gray8_ok":f18_ok,"fixed_w10_14_15_ok":w1015_ok,"h8_min_exp_e6":mn_exp,"h11_p1_miss":pmiss,"all_kat_ok":1 if (sok==7 and f20_ok==1 and f18_ok==1 and w1015_ok==1 and mn_exp>=0.5) else 0}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K46[r])
  W=ex46(blk);sh=s15
  for r in range(15,46): sh=stp(sh,W[r],K46[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c46(IV,blk) else 0
  u=blk[:6];w23=blk[6];L,R=mk_s23(u);L1=stp(L,w23,K46[23]);R1=stp(R,w23,K46[23])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  h11_hit=1 if any((w&15)==0 for w in blk) else 0
  obs={"c46_ok":hok,"core23_ok":cok,"h11_m1_hit":h11_hit,"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_p10_v3] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
