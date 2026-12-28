import hashlib,json,math,struct,sys,time
M=(1<<32)-1;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x356eb372;RCE=0x1c37953a;CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
RW22=0x89104000;RW21=0x514a38ad;K6S=0x40a11494;IMG22=0xffe03000;IMG31=0x001fb000
RW20B=0x0103a504;RW19=0x30f8f143;RW18=(0x640c4819,0x640d4819);RW15=(0xadea5215,0xadea521d,0xadfa5235,0xadfa523d);RW14=0xf90fd86e;RW10=0x0019252d
DW21=0xeeffe000;DW20=0x09fe0000;DW19=0x812c3e80;DW18=0xe15e20c6;DW17=0x001fd000;DW16=0x0c043558;DW15=0x40027bbf;DW14=0x23507a42;DW13=0x3daf8d13;DW10=0x64175964
B20=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
W21B=(1<<6,1<<8,1<<9,1<<14,1<<18,0x02000000,0x040a0000,0x08000000,0x20000000,0x80000002)
K6B=((1<<2)|(1<<21)|(1<<30),(1<<4)|(1<<23),1<<7,1<<10,1<<12,1<<16)
F17G=(
 (0x1f2c3698,0x56069004,(0x00000020,0x00000080,0x00800100,0x01500200,0x20040002,0x80000008)),
 (0x1f2c46a8,0x161e9000,(0x00000020,0x00000080,0x00800100,0x01500200,0x20040002,0x80000008)),
 (0x4f2c4708,0xcae7aaac,(0x00000100,)),
 (0x4f2c9718,0x2afbaaa2,(0x00000100,)),
 (0x4f2ce708,0xe9e3aaae,()),
 (0x5f2c8758,0x3af36226,(0x00000100,0x00008000,0x00080004,0x540208a1,0xa014220a)),
 (0x5f2c9758,0x2af36aa6,(0x00000100,0x00008000,0x00080004,0x540208a1,0xa014220a)),
 (0xcf2c4708,0x9eeda209,(0x00000100,)),
 (0xcf2c9718,0x7ef1a207,(0x00000100,)),
 (0xcf2ce708,0xbde9a20b,()),
)
D11W38=(
 (0x8d5a1856,0xfa050500),(0x7d5a2856,0x02021e26),(0x7d5a2836,0x8093b912),(0x85682c7b,0xe199e6c8),
 (0xed582c33,0xedc88281),(0xfd6c1a71,0xa0acb1b4),(0xed681c79,0x34a9b931),(0xed581c79,0x75b0bb35),
 (0xed582c73,0x75b0b336),(0xed581c33,0xdefca400),(0x95682c79,0xe1a8b311),(0x856c1a7b,0x866861a5),
 (0x855c2a71,0x0b31c540),(0x85581c7b,0x8ef5a814),(0x85681c31,0xf5a0bf05),(0x85580839,0xbb6e8165),
 (0xeff8145a,0xbc817dd8),(0xeafc165a,0xb8c31990),(0xeaf80652,0xabb55f12),(0x92bc1e5a,0xc4b14e12),
 (0x92bc1e7a,0x80b1ce02),(0xeaf82652,0x9e872815),(0xefbc2472,0xeb11b350),(0xeabc165a,0xabd13710),
 (0xeff8147a,0x63bdd564),(0xeff82452,0xbc6175be),(0x97bc2c72,0xa4ac8390),(0xeaf8167a,0x738ce312),
 (0xeff82472,0x3060768e),(0xefbc2452,0x81992052),(0xefbc2432,0x81a8a062),(0x92f82e52,0xf7f14c13),
 (0xeaf8163a,0xdc27f82c),(0xeab8163a,0xfe87fd2a),(0xeffc3455,0xa219d550),(0xeffc3415,0xa619d770),
 (0xeff81475,0xb0a06e8d),(0x97f81c77,0x359bd146),
)
W10_15=(1647917,3239425571,2105729973,31187363,4178565230,2917814805)
WR10_15=(1680899729,1182655134,2628721229,1066102454,476074672,3991719380)
S7H=((3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109),(1797875155,467494239,717717126,369574906,2655270542,2790983472,1993455412,866503147,2222828625,3738002429),(19825039,1056127642,1638587780,2019361616,2487929472,2243792870,1165678793,488231919,238391260,803146301),(3067311097,2597438873,200506180,661496084,3380735305,4211959399,314938600,1749076639,1433858183,641018081),(4019320307,1765241233,539292760,1111362013,3241386515,3763917404,867839406,1493819982,1316756166,1257228759),(2406415816,4230068812,153625983,3559580274,165830766,3001284177,2252743251,3658846741,3596911130,3048493417),(533021194,299528217,1756806561,1138516860,1717042707,3080414865,2384761607,1037540185,3512507457,1647221191))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex46(m):
 W=list(m)
 for t in range(16,46):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c46(cv,m):
 W=ex46(m);s=cv
 for r in range(46):s=stp(s,W[r],K46[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def mk_s23(u,w22):
 A21=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA21&M);gb=u[2]&(~(ME22|CM2)&M);hb=u[3]&(~ME21&M);e4=u[4]|CM4
 return((RCA+w22)&M,A21,db|A1_21,u[5],(RCE+w22)&M,gb|E1_22|CV2,hb|ME21,(e4+DE20)&M),((RCA+w22)&M,A21,db|A2_21,u[5]^B31,(RCE+w22)&M,gb|E2_22|CV2,hb,e4)
def _sp(base,bas):
 s=[base]
 for bv in bas:s+=[x^bv for x in s]
 return s
def static_kat():
 sok=0
 for h in S7H:
  WL,WR=ex46(h+W10_15),ex46(h+WR10_15)
  if all(WL[t]==WR[t] for t in range(10)) and tuple((WR[t]-WL[t])&M for t in range(16,23))==(DW16,DW17,DW18,DW19,DW20,DW21,B31) and ((WR[31]-WL[31])&M)==B31 and WL[23:31]==WR[23:31] and WL[32:]==WR[32:]:sok+=1
 s20=_sp(RW20B,B20);ok20=int(len(set(s20))==32768 and all(((d0a(w,DW20)+DW19)&M)==0 and ((d1a(w,DW20)+DW15-B31)&M)==0 for w in s20))
 ok19=int(((d0a(RW19,DW19)+DW18)&M)==0 and ((d1a(RW19,DW19)+DW14-DW21)&M)==0)
 ok18=int(all(((d0a(w,DW18)+IMG31-IMG22)&M)==0 and ((d1a(w,DW18)+DW13-DW20)&M)==0 for w in RW18))
 f17_cnt=0;ok17=1
 for d12,b17,bs17 in F17G:
  sp=_sp(b17,bs17);f17_cnt+=len(set(sp))
  if not all(((d0a(w,DW17)+DW16)&M)==0 and ((DW19-d1a(w,DW17))&M)==d12 for w in sp):ok17=0
 ok15=int(len(set(RW15))==4 and all(((d0a(w,DW15)+DW14)&M)==0 and ((DW17-d1a(w,DW15))&M)==DW10 for w in RW15))
 ok14=int(d1a(RW14,DW14)==DW16 and ((B31-d0a(RW14,DW14))&M)==DW13)
 ok10=int(d0a(RW10,DW10)==((0-DW18)&M))
 tgt11=(0-DW19-DW10)&M
 ok38=int(len(D11W38)==38 and all(w!=0 and d0a(w,d)==tgt11 for d,w in D11W38))
 sw21=_sp(RW21,W21B);sk6=_sp(RW21,K6B)
 okk6=int(len(set(sw21))==1024 and len(set(sk6))==64 and all(((d0a(w,DW21)+DW20)&M)==0 and ((d1a(w,DW21)+DW16)&M)==0 and ((w&K6S)==(RW21&K6S)) for w in sw21) and all(((d0a(w,DW21)+DW20)&M)==0 and ((d1a(w,DW21)+DW16)&M)==0 and (((w^RW21)&(~K6S&M))==0) for w in sk6))
 j8_exact=round(256.0-math.log2(1024.0*32768.0*2.0*4.0*10205120.0),6)
 ns=float(7*(1<<41)-1);bd_p=1080287.0;mu_p=ns*30.400;t_p=478000000000000.0-bd_p-mu_p;e_p=(t_p*t_p)/(2.0*(bd_p*mu_p+bd_p*t_p/3.0))
 bd_19=float(1<<25);c_19=365000000000.0-bd_19;mu_19=float(7*(1<<34));e_19=(c_19/bd_19)*math.log(c_19/mu_19)-(c_19-mu_19)/bd_19
 nr=float((1<<42)-1);mu_k=(nr*(17.0/64.0)*(14680064.0/512.0))*(593177.0/8388608.0);bd_k=262144.0;c_k=2395000000000000.0-bd_k;e_k=(c_k/bd_k)*math.log(c_k/mu_k)-(c_k-mu_k)/bd_k
 all_ok=int(sok==7 and ok20 and ok19 and ok18 and ok17 and f17_cnt==202 and ok15 and ok14 and ok10 and ok38 and okk6)
 return{"sched7_ok":sok,"f20_32k_ok":ok20,"f19_f18_f15_f14_ok":ok19&ok18&ok15&ok14,"f17_live_cnt":f17_cnt,"f10_d11_k6_ok":ok10&ok38&okk6,"j8_exact_b":j8_exact,"bern_pair":round(e_p,2),"cp_eq19":round(e_19,2),"cp_k464_e4":round(e_k/1e4,2),"all_kat_ok":all_ok}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15):s15=stp(s15,blk[r],K46[r])
  W=ex46(blk);sh=s15
  for r in range(15,46):sh=stp(sh,W[r],K46[r])
  hok=int(tuple((IV[j]+sh[j])&M for j in range(8))==c46(IV,blk))
  L,R=mk_s23(blk[:6],RW22);L1=stp(L,blk[6],K46[23]);R1=stp(R,blk[6],K46[23])
  cok=int(((L1[0]-R1[0])&M)==B31 and L1[4]==R1[4] and (((RCA+RW22)&CXA)==CXA) and (((RCE+RW22)&CME)==CVE))
  obs={"c46_ok":hok,"core23_ok":cok,"h11_m1_hit":int(any((w&15)==0 for w in blk)),"complete":hok&cok}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v6_consistency] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
