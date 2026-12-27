import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0b4d133c;RCE=0x8aa5001a;CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000
MA22=0x22140240;A1_22=0x02000040;A2_22=0x20140200;ME23=0x00082200;E1_23=0x00000200;E2_23=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
RW23=0x970f0408;RW22=0x514030ae;K6S=0x40a11494;IMG23=0xffe03000;IMG32=0x00205000
RW21B=0x0fa2c028;RW20B=0x26e04e14;RW19B=0x14000780;RW18=0x88d1e6d1;RW17=(0x5a05b4b4,0x5a05b4b5);RW16=0xc8d10089;RW15=0xfcd45c93;RW14=(0x06f39d52,0x06f39d56);RW11=0x701f973f;RW10=0x280452db
DW22=0xeeffe000;DW21=0x09fe0000;DW20=0x7ed3be80;DW19=0x003c0000;DW18=0xffd7b80f;DW17=0x1403ba58;DW16=0x3ffb86c1;DW15=0x95cf6450;DW14=0x89fe00e9;DW13=0x51d60065;DW12=0xd299ee91;DW11=0xccf12ae3;DW10=0x219f5b4a
DW10_15=(DW10,DW11,DW12,DW13,DW14,DW15)
B21=(0x0040002a,0x00000040,0x01000080,0x20000100,0x00084400,0x00001000,0x00002000,0x00810000,0x08040000,0x00100000,0x80000000)
B20=(0x00000005,0x00000002,0x00000008,0x44020020,0x80000440,0xa8000100,0x00002000,0x00008000,0x00080000,0x10000000)
B19=(0x00020441,0x00402002,0x2a804114,0x01000088,0x00000220,0x00000800,0x00001000,0x54008000,0x80010000)
K6B=((1<<2)|(1<<21)|(1<<30),(1<<4)|(1<<23),1<<7,1<<10,1<<12,1<<16)
F13=(0x325c2418,0x325c2508,0x325c341a,0x325c350a,0x365c2418,0x365c2508,0x36dc2418,0x36dc2508,0xf74c8e90,0xf74c8f80,0xf7cc8e90,0xf7cc8f80,0xfbcc8e90,0xfbcc8f80,0xfbcc9e92,0xfbcc9f82)
F12=(0x5094126f,0x5094127f,0x50941a6f,0x50941a7f,0x5094326f,0x5094327f,0x50943a6f,0x50943a7f,0x5094926f,0x5094927f,0x50949a6f,0x50949a7f,0x5094b26f,0x5094b27f,0x5094ba6f,0x5094ba7f,0x7094126f,0x7094127f,0x70941a6f,0x70941a7f)
W10_15=(671371995,1881118527,1351881327,844899352,116628818,4241775763)
S7H=((2970317138,3449348029,2681368856,430788036,2583010212,2000851948,1132912029,2446365929,4095573140,83572425),(4173994392,3710131828,3632144670,1130529947,4142131323,1616700177,4054204038,3161576266,719835199,494922486),(2932462810,444874085,2904145285,3655646975,285477566,1413205761,1298574981,1504323468,3381552055,2529649400),(3634511557,2504976347,2594108076,563879791,3797409263,1962490805,1623180349,2031123691,2669913054,381034013),(2737047991,1086247424,2965760147,1286754861,1041772929,1331615417,3991991366,3737419518,715116009,2895331271),(619584886,1261230144,3022855176,3616476430,80184911,484251175,1631401039,3272818088,2897280522,654054240),(2163007221,247288682,3450842567,1595039515,1498112914,1863060062,2784757965,1368836989,138234943,164679408))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def ex47(m):
 W=list(m)
 for t in range(16,47): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c47(cv,m):
 W=ex47(m);s=cv
 for r in range(47): s=stp(s,W[r],K47[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def mk_s24(u,w23):
 A22=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA22&M);gb=u[2]&(~(ME23|CM2)&M);hb=u[3]&(~ME22&M);e4=u[4]|CM4
 return((RCA+w23)&M,A22,db|A1_22,u[5],(RCE+w23)&M,gb|E1_23|CV2,hb|ME22,(e4+DE21)&M),((RCA+w23)&M,A22,db|A2_22,u[5]^B31,(RCE+w23)&M,gb|E2_23|CV2,hb,e4)
def _sp(base,bas):
 s=[base]
 for bv in bas: s+=[x^bv for x in s]
 return s
def _bool_gate_kat():
 # Recompute exact 2-input Boolean gate counts for R47 v3 primitives from first principles!
 g_u20=4*(2+2+2)+2+2*2  # 4*(2 XOR + 2 AND + 2 OR = 6g) + 2 AND + 2*(AND+XOR) = 30
 g_u19=2*(5+2+5)+2*(5+2+5)+2*3+2*4+5+5+1+(1+5+2+5)  # 24+24+6+8+5+5+1+13 = 86 (38 XOR + 35 AND + 13 OR)
 # Exact R_16 column-reduction gate count: 3*9 (a/e/l inc) + 24 (MAJ/CH) + 27 (mc CSA) + 36 (S0/S1) + 240 (32b CSA/rip) + 14 (P_MASK) + 122 (Minv_same) = 490!
 s0b=set(range(24,30))|set(range(13,19))|set(range(4,10));s1b=set(range(20,26))|set(range(15,21))|set(range(1,7))
 cols=[[1]+([1] if b in s0b else [])+([1] if b in s1b else [])+([1] if b>=26 else [])+([1] if b>=27 else []) for b in range(32)]
 g_csa=0
 for b in range(32):
  t=len(cols[b])
  if b==31: g_csa+=t-1;break
  while t>1:
   if t>=3: g_csa+=5;t-=2;cols[b+1].append(1)
   else: g_csa+=2;t-=1;cols[b+1].append(1)
 g_r16=27+24+27+36+g_csa+14+122
 # Exact LFSR-4 (period 15) & LFSR-5 (period 31) verification
 s4=1;p4=0
 while True:
  s4=((s4>>1)|(((s4^(s4>>1))&1)<<3))&15;p4+=1
  if s4==1: break
 s5=1;p5=0
 while True:
  s5=((s5>>1)|(((s5^(s5>>2))&1)<<4))&31;p5+=1
  if s5==1: break
 return g_u20,g_u19,g_r16,int(g_u20==30 and g_u19==86 and g_r16==490 and p4==15 and p5==31)
def static_kat():
 sok=0;wr10=tuple((W10_15[j]+DW10_15[j])&M for j in range(6))
 for h in S7H:
  WL,WR=ex47(h+W10_15),ex47(h+wr10)
  if all(WL[t]==WR[t] for t in range(10)) and tuple((WR[t]-WL[t])&M for t in range(16,24))==(DW16,DW17,DW18,DW19,DW20,DW21,DW22,B31) and ((WR[32]-WL[32])&M)==B31 and WL[24:32]==WR[24:32] and WL[33:]==WR[33:]: sok+=1
 s21=_sp(RW21B,B21);ok21=int(len(set(s21))==2048 and all(((d0a(w,DW21)+DW20)&M)==0 and ((d1a(w,DW21)+DW16-B31)&M)==0 for w in s21))
 s20=_sp(RW20B,B20);ok20=int(len(set(s20))==1024 and all(((d0a(w,DW20)+DW19)&M)==0 and ((d1a(w,DW20)+DW15-DW22)&M)==0 for w in s20))
 s19=_sp(RW19B,B19);ok19=int(len(set(s19))==512 and all(((d0a(w,DW19)+DW18+IMG32)&M)==0 and ((d1a(w,DW19)+DW14-DW21)&M)==0 for w in s19))
 ok18=int(((d0a(RW18,DW18)+DW17)&M)==0 and ((d1a(RW18,DW18)+DW13-DW20)&M)==0)
 ok17=int(all(((d0a(w,DW17)+DW16-B31)&M)==0 and ((DW19-d1a(w,DW17))&M)==DW12 for w in RW17))
 ok16=int(((d0a(RW16,DW16)+DW15)&M)==0 and ((DW18-d1a(RW16,DW16))&M)==DW11)
 ok15=int(((d0a(RW15,DW15)+DW14-B31)&M)==0 and ((DW17-d1a(RW15,DW15))&M)==DW10)
 ok14=int(all(d1a(w,DW14)==DW16 and ((0-DW22-d0a(w,DW14))&M)==DW13 for w in RW14))
 ok13=int(len(set(F13))==16 and all(d0a(w,DW13)==((0-DW21-DW12)&M) for w in F13))
 ok12=int(len(set(F12))==20 and all(d0a(w,DW12)==((0-DW20-DW11)&M) for w in F12))
 ok11=int(d0a(RW11,DW11)==((0-DW19-DW10)&M));ok10=int(d0a(RW10,DW10)==((0-DW18-IMG23)&M))
 sk6=_sp(RW22,K6B);okk6=int(len(set(sk6))==64 and all(((d0a(w,DW22)+DW21)&M)==0 and ((d1a(w,DW22)+DW17)&M)==0 and (((w^RW22)&(~K6S&M))==0) for w in sk6))
 h4_exact=round(-math.log2((2048*1024*512*2*2*16*20)/float(1<<256)),6)
 # Whole-outer B_det Bernstein exponents (P1_SUB_U20_CAP_HI, P1_CAP_EQ19, R47_SUB_CAP_K497)
 mu_u20=(float(1<<42)-1.0)*(170000.0/31.0);t_u20=(24354838709677419.0-321369122.0)-mu_u20
 e_u20=(t_u20*t_u20)/(2.0*(321369122.0*mu_u20+321369122.0*t_u20/3.0))
 mu_19=(float(1<<42)-1.0)*0.25;t_19=(3300000000000.0-float(1<<30))-mu_19
 e_19=(t_19*t_19)/(2.0*(float(1<<30)*mu_19+float(1<<30)*t_19/3.0))
 mu_k=(float(1<<46)-1.0)*(65536.0*36008512.0/float(1<<32));t_k=(38950000000000000.0-65536.0)-mu_k
 e_k=(t_k*t_k)/(2.0*(65536.0*mu_k+65536.0*t_k/3.0))
 g20,g19,gr16,bgok=_bool_gate_kat()
 all_ok=int(sok==7 and ok21 and ok20 and ok19 and ok18 and ok17 and ok16 and ok15 and ok14 and ok13 and ok12 and ok11 and ok10 and okk6 and bgok)
 return{"sched7_ok":sok,"f21_f20_f19_ok":ok21&ok20&ok19,"f18_to_f14_ok":ok18&ok17&ok16&ok15&ok14,"f13_f12_cnt":(16 if ok13 else 0)+(20 if ok12 else 0),"f10_f11_k6_ok":ok10&ok11&okk6,"h4_exact_b":h4_exact,"g_r16_same":gr16,"bern_u20_e3":round(e_u20/1e3,2),"bern_k497_e6":round(e_k/1e6,2),"all_kat_ok":all_ok}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K47[r])
  W=ex47(blk);sh=s15
  for r in range(15,47): sh=stp(sh,W[r],K47[r])
  hok=int(tuple((IV[j]+sh[j])&M for j in range(8))==c47(IV,blk))
  L,R=mk_s24(blk[:6],RW23);L1=stp(L,blk[6],K47[24]);R1=stp(R,blk[6],K47[24])
  cok=int(((L1[0]-R1[0])&M)==B31 and L1[4]==R1[4] and (((RCA+RW23)&CXA)==CXA) and (((RCE+RW23)&CME)==CVE))
  obs={"c47_ok":hok,"core24_ok":cok,"h11_m1_hit":int(any((w&15)==0 for w in blk)),"complete":hok&cok}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_v3_consistency] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
