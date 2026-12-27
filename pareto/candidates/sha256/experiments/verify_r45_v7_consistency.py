import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;B31=0x80000000;T10=4074041886;W9W=1480720430;DW9=0x8DF74862;W14C=0x3F198FFB
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW21=0x96CF0708;RW20=0x1108A00A;RW19=0x00030115;RW18=0x1D2A1F94;RW17=4046012389;RW16=1513483012
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7F33C580;DW17=0x6883F008;DW16=0xFFE03000;DW15=0xF3FBC668;DW14=0xBFFD7CC1;DW13=0xED2FDCDB
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=E1_20=0x20040200;DE19=0x7FFFFE00
CG0M=0x58A91495;CG0V=0x00000000;CG2M=0x50A11494;CG2V=0x00000000;CG4M=0x40000200;K6_SUP=0x40A11494;C17=0x003FA000
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
B15=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
LAM_LCB=3.020000
S7F=(
 (2247331442,768071286,986680716,1003229022,2303873128,2422837831,4284596932,321238278,620782863,1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017),
 (2084210080,3536181284,3383502430,1773195319,859299595,3180010824,2026602923,3714446587,2424763324,1480720430,1309716049,2691513900,733373417,1341693527,1058639867,2997520171),
 (4288680733,2040027479,2444568696,3986201150,1533163995,3531602011,2721013299,69771327,3920454182,1480720430,420743876,122428104,488270888,359180820,1058639867,4063151906),
 (706139504,522578504,304264154,2052794916,3471369842,706192932,2154719202,2343391942,2895149222,1480720430,471901733,450365201,737135562,1363157204,1058639867,3642274415),
 (1278026626,1997354748,1660319058,3807181570,3082065028,1227010999,1769627740,2856282962,985014937,1480720430,37979878,1895047554,2287546320,1102611062,1058639867,4045173603),
 (2056045201,3782400626,3765020812,2282020037,1805742653,2214446524,3747411306,3025960078,99714705,1480720430,414100128,206424762,403062422,1091568211,1058639867,3091645045),
 (3940861094,2995422941,218221324,4054542210,2860607008,1669785957,4128840357,2613738847,360677070,1480720430,420743876,3661629069,2354545712,2639850004,1058639867,2020000308),
)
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
 sok=0
 for wl in S7F:
  w14=wl[14];w15=wl[15];w16=(s1(w14)+wl[9]+s0(wl[1])+wl[0])&M32;w17=(s1(w15)+wl[10]+s0(wl[2])+wl[1])&M32
  dw12=(DW19-d1a(w17,DW17))&M32;dw11=(DW18-d1a(w16,DW16))&M32;dw10=(DW17-d1a(w15,DW15))&M32
  dw=[0]*9+[DW9,dw10,dw11,dw12,DW13,DW14,DW15];wr=[(wl[i]+dw[i])&M32 for i in range(16)]
  WL,WR=ex45(wl),ex45(wr)
  if ((WR[16]-WL[16])&M32)==DW16 and ((WR[17]-WL[17])&M32)==DW17 and ((WR[18]-WL[18])&M32)==DW18 and ((WR[19]-WL[19])&M32)==DW19 and WL[20]==RW20 and ((WR[20]-WL[20])&M32)==DW20 and WL[21]==RW21 and ((WR[21]-WL[21])&M32)==B31 and ((WR[30]-WL[30])&M32)==B31 and all(WL[t]==WR[t] for t in range(22,30)) and all(WL[t]==WR[t] for t in range(31,45)): sok+=1
 s19=[RW19]
 for bv in B15: s19+=[x^bv for x in s19]
 b19=sum(1 for w in s19 if ((d0a(w,DW19)+DW18)&M32)!=0 or ((d1a(w,DW19)+DW14-B31)&M32)!=0)
 f19_ok=1 if (len(set(s19))==32768 and b19==0) else 0
 br18_ok=1 if all(((d0a(w,DW18)+DW17)&M32)==0 for w in (RW18,RW18^8)) else 0
 k6=0
 for j in range(64):
  w20=RW20
  for k in range(6):
   if (j>>k)&1: w20^=B6[k]
  dw=w20^RW20
  if (dw&(~K6_SUP&M32))==0 and (((dw>>4)^(dw>>23))&1)==0 and (((dw>>2)^(dw>>21))&1)==0 and (((dw>>2)^(dw>>30))&1)==0 and ((d0a(w20,DW20)+DW19)&M32)==0 and ((d1a(w20,DW20)+DW15)&M32)==0: k6+=1
 w14_ok=1 if (d0a(W14C,DW14)==((-DW13)&M32) and d1a(W14C,DW14)==((DW16-DW9)&M32)) else 0
 w9_ok=1 if (((d0a(W9W,DW9)+DW17)&M32)==0 and ((DW18+T10+DW9)&M32)==0 and d0a(RW17,DW17)==C17) else 0
 # Transfer-free B_det Chernoff exponent check across sub-window & Phase-2 so-block caps!
 def _ch(C,mu,B):
  cr=C-B;r=cr/mu;return (mu/B)*(r*math.log(r)-r+1.0)
 ex_q=_ch(438e15,4.3275e17,4.0);ex_p19=_ch(506e16,4.9920e18,65523.0);ex_ex1=_ch(264e16,2.5964e18,288788.0)
 ex_eq18=_ch(136e11,1.3194139533312e13,65536.0);ex_ext17=_ch(1e15,1.903e14,17179869184.0);ex_r17=_ch(30e9,6.442450944e9,67108864.0)
 ex_acc=_ch(194500000.0,193986560.0,1.0);ex_lo13=_ch(355e9,347623915520.0,262144.0);ex_w16=_ch(30e6,663035.0,262144.0)
 min_ch=round(min(ex_q,ex_p19,ex_ex1,ex_eq18,ex_ext17,ex_r17,ex_acc,ex_lo13,ex_w16),2)
 pmiss=round(math.exp(-LAM_LCB),8)
 return {"sched7_ok":sok,"f19_32768_ok":f19_ok,"br18_2_ok":br18_ok,"k6_64_ok":k6,"w14_const_ok":w14_ok,"w9_c17_ok":w9_ok,"min_bdet_chernoff":min_ch,"h11_p1_miss":pmiss,"all_kat_ok":1 if (sok==7 and f19_ok==1 and br18_ok==1 and k6==64 and w14_ok==1 and w9_ok==1 and min_ch>=60.0) else 0}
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
 sys.stderr.write(f"[verify_r45_v7_consistency] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
