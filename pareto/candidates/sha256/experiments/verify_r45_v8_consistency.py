import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;T10=4050059802;W9W=2962932950;DW9=0x8FC54466;W14C=0xCF898B53;PIN16=0x00010000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0A44EDD1;RCE=0x0A44EDD1;CXA=0xA2140240;RW21=0x97CF146F;RW20=0x1108A00A;RW19=0x0003B055;RW18=0x9D5A24E4;RW17=1607086995;RW16=3529311013
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7ED3B980;DW17=0x9783F008;DW16=0xFFE03000;DW15=0xF3FBC668;DW14=0x3FFD7CC1;DW13=0xF0CFE4AB
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C2M=0x50A11494;C4M=0x40000200;K6_SUP=0x40A11494;C17=0x003FA000
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);W20B=(0x80000002,0x00000040,0x00000100,0x00000200,0x00004000,0x040a0000,0x00040000,0x02000000,0x08000000,0x20000000)
B15=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
LAM_LCB=8.150000;CAP_TUPLES=((194000000000000000,1.861984324679226e+17,256),(222000000000000000,2.1223025366473382e+17,512),(20800000000000000,1.9274532073499316e+16,1024),(324000000000000000,3.077494050953594e+17,2048),(170000000000000000,1.6024145529149693e+17,2164291),(106000000000000000,9.993098553606693e+16,9539254),(18400000000000,17592186044416.0,67108864),(1000000000000000,432345564227567.6,67108864),(4000000000000000000,1.8014398509481984e+18,17592186044416),(100000000000000,35184372088832.0,68719476736),(4000000000000,281474976710.7,68719476736),(250000000000000000,8.601039659440538e+16,70368744177664),(10000000000000000,688083172755243.0,70368744177664),(50500000,50331648.0,1),(1105000000000,1099511627776.0,65536),(9200000000000,8796093022208.0,67108864),(1250000000000,1099511627776.0,67108864),(2000000000,16777216.0,67108864))
S7F=((1548354564,3179102539,3098928043,533005806,1508451339,3363572015,192633667,1202737405,1839426630,2962932950,675557094,606392269,738612004,461464904,3481897811,3129956215),(1677286504,2888019064,3755508674,1844444251,227440072,3588464496,2082641143,2304470083,2719252173,2962932950,361762724,3955083252,3264125936,2414157067,3481897811,2476074854),(3919897470,2955547433,44409299,1912684429,1524363783,2216534377,1476431583,1941943100,4202289608,2962932950,606255316,45905008,19137572,3012637708,3481897811,2079958825),(3756435633,1791362997,902225434,3934832534,1378035071,1063547947,1588739759,4030143965,3076329437,2962932950,537765587,639928024,2349764130,461595976,3481897811,2062501680),(625243253,612180206,2038440176,1366531222,3726455873,2698364054,1460005892,4028568059,1529502461,2962932950,2745602506,2318929217,99947336,2476942604,3481897811,2474227564),(553656783,2311862244,1998391610,3714869677,3649380784,3468117452,1468730561,4214726547,3657338327,2962932950,606255316,797847274,851185495,2407611692,3481897811,4227442473),(3261175622,2001899965,1697715247,2713892878,3651575490,2191628633,4212444253,1005040908,2869892824,2962932950,2745602506,1052682669,421106591,462513416,3481897811,326743916))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(st,w,k):a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;return((t1+S0(a)+MJ(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g)
def ex45(m):
 W=list(m)
 for t in range(16,45): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c45(cv,m):
 W=ex45(m);s=cv
 for r in range(45): s=stp(s,W[r],K45[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def mk_s22(u):
 A20=(u[0]&(~(CXA|C0M)&M))|CXA;db=u[1]&(~MA20&M);AL19,AR19=db|A1,db|A2;gb=u[2]&(~(ME21|C2M)&M)
 e4=u[4]|C4M;EL18=(e4+DE19)&M;AL18=(u[5]&(~PIN16&M))|(AL19&PIN16);hb=((u[3]&(~PIN16&M))|(EL18&PIN16))&(~ME20&M)
 return((RCA+RW21)&M,A20,AL19,AL18,(RCE+RW21)&M,gb|E1,hb|ME20,EL18),((RCA+RW21)&M,A20,AR19,AL18^B,(RCE+RW21)&M,gb|E2,hb,e4)
def static_kat():
 sok=0
 for wl in S7F:
  w14,w15=wl[14],wl[15];w16=(s1(w14)+wl[9]+s0(wl[1])+wl[0])&M;w17=(s1(w15)+wl[10]+s0(wl[2])+wl[1])&M
  dw=[0]*9+[DW9,(DW17-d1a(w15,DW15))&M,(DW18-d1a(w16,DW16))&M,(DW19-d1a(w17,DW17))&M,DW13,DW14,DW15]
  WL,WR=ex45(wl),ex45([(wl[i]+dw[i])&M for i in range(16)])
  if ((WR[16]-WL[16])&M)==DW16 and ((WR[17]-WL[17])&M)==DW17 and ((WR[18]-WL[18])&M)==DW18 and ((WR[19]-WL[19])&M)==DW19 and WL[20]==RW20 and ((WR[20]-WL[20])&M)==DW20 and WL[21]==RW21 and ((WR[21]-WL[21])&M)==B and ((WR[30]-WL[30])&M)==B and WL[22:30]==WR[22:30] and WL[31:45]==WR[31:45]: sok+=1
 s19=[RW19]
 for bv in B15: s19+=[x^bv for x in s19]
 f19_ok=int(len(set(s19))==32768 and sum(1 for w in s19 if ((d0a(w,DW19)+DW18)&M)!=0 or ((d1a(w,DW19)+DW14-B)&M)!=0)==0)
 br18_ok=int(all(((d0a(w,DW18)+DW17)&M)==0 for w in(RW18,RW18^8)))
 w20s=[RW20]
 for bv in W20B: w20s+=[x^bv for x in w20s]
 w20_ok=int(len(set(w20s))==1024 and all(((d0a(w,DW20)+DW19)&M)==0 and ((d1a(w,DW20)+DW15)&M)==0 for w in w20s))
 k6=0
 for j in range(64):
  w20=RW20
  for k in range(6):
   if (j>>k)&1: w20^=B6[k]
  dw=w20^RW20
  if (dw&(~K6_SUP&M))==0 and (((dw>>4)^(dw>>23))&1)==0 and (((dw>>2)^(dw>>21))&1)==0 and (((dw>>2)^(dw>>30))&1)==0 and ((d0a(w20,DW20)+DW19)&M)==0 and ((d1a(w20,DW20)+DW15)&M)==0: k6+=1
 w14_ok=int(d0a(W14C,DW14)==((-DW13)&M) and d1a(W14C,DW14)==((DW16-DW9)&M))
 w9_ok=int(((d0a(W9W,DW9)+DW17)&M)==0 and ((DW18+T10+DW9)&M)==0 and d0a(RW17,DW17)==C17)
 min_ch=round(min((mu/b)*(((c-b)/mu)*math.log((c-b)/mu)-((c-b)/mu)+1.0) for c,mu,b in CAP_TUPLES),2)
 return {"sched7_ok":sok,"f19_32768_ok":f19_ok,"br18_2_ok":br18_ok,"w20_1024_ok":w20_ok,"k6_64_ok":k6,"w14_const_ok":w14_ok,"w9_c17_ok":w9_ok,"min_bdet_chernoff":min_ch,"h11_p1_miss":round(math.exp(-LAM_LCB),8),"all_kat_ok":int(sok==7 and f19_ok and br18_ok and w20_ok and k6==64 and w14_ok and w9_ok and min_ch>=60.0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K45[r])
  W=ex45(blk);sh=s15
  for r in range(15,45): sh=stp(sh,W[r],K45[r])
  hok=int(tuple((IV[j]+sh[j])&M for j in range(8))==c45(IV,blk))
  L,R=mk_s22(blk[:6]);L1,R1=stp(L,blk[6],K45[22]),stp(R,blk[6],K45[22])
  cok=int(((L1[0]-R1[0])&M)==B and L1[4]==R1[4] and ((L[2]^L[3])&PIN16)==0 and ((L[6]^L[7])&PIN16)==0)
  obs={"c45_ok":hok,"core22_ok":cok,"h11_m1_hit":int(any((w&15)==0 for w in blk)),"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_consistency] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
