import hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;F4=0xFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW18=0x9F925B84;RW17=0xFD0C39AD;RW16=0x956A1434
DW17=0xEEFFE000;DW16=0x09FE0000;DW15=0x7EABBE80;DW14=0x20C810A2;DW13=0xFFDFD000;DW12=0x0C03B9A8;DW11=0xBFFE7C41;DW6=0x81544180
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
VMASK_BR1=0x455CCBB0;VVAL_BR1=0x04004930;BP_CAP=2048;MU_D=240e6;W_34=402653184.0;LAM_LCB=0.557000
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
BWL6=(0x00086C30,0x77777777,0x1168D11B,0x5AD2C480,0x1C819E82,0x4002B804,0x04014882,0x191D0CC1,0x8F7E7C78,0xE15D9280)
BWR6=(0x815CADB0,0x77777777,0x8A142876,0xBF5F2EC7,0x03F17C12,0x00013445,0x1005022A,0x18FCDCC1,0xB0468D1A,0x60095100)
S7F=((3512793105,3588487881,1359060977,2926306580,296489429,3125137795,2262084726),(1842990673,109930433,1253037137,2463122791,4182685032,1620480173,4017132944),(3696407544,2166601288,2921327237,2145861332,2637793440,2207385565,4059344280),(579542947,3713110444,2074893896,199368969,2364698428,3584637365,57817285),(856499184,4018339675,1126325493,628985178,4253086342,94229586,3290552377),(1663915718,4093108481,3240375090,4252077972,3293445081,2203983211,3197524043),(2343009929,3977921688,1532188243,1920453795,4042293148,2349915094,2284006825))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32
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
 A17=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);e4=u[4]
 return ((RCA+RW18)&M32,A17,db|A1_19,u[5],(RCE+RW18)&M32,gb|E1_20,hb|E1_19,(e4+DE18)&M32),((RCA+RW18)&M32,A17,db|A2_19,u[5]^B31,(RCE+RW18)&M32,gb|E2_20,hb,e4)
def bws(q,m1,x1,m2,x2,c1,e1,c2,e2,C1,C2,E1,E2,R):
 El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
 M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in(m1,x1,m2,x2,c1,e1,c2,e2))
 b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4
 A0=M1^(X1&(0xFF00^((-b1)&F4)));B0=K2^(Z2&(0xAAAA^((-d2)&F4)))
 C0=(~(M2^(X2&(0xF0F0^((-b2)&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^((-d1)&F4)))))&F4;nx=0
 for u in(0,1):
  A,B,C,D=(A0,B0,C0,D0) if u==0 else(A0^X1,B0^Z2,C0^X2,D0^Z1)
  p1,g1,p2,g2=A^B,A&B,C^D,C&D;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
  po=s^br;gs=((~s)&F4)&br;t1=k1^gs;t2=k2^(((~k1)&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M32))|o
  u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
  n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
  for fl,sh,mk in((b1,8,0xFF00FF00FF00FF),(b2,4,0xF0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
   if u==0:
    if not fl:n=(n|(n>>sh))&mk
   elif fl:n=((n|(n<<sh))&(mk<<sh))&M64
  nx|=n
 return nx
def bw(a,b,c,d,e,f,g,h,C1,C2,E1,E2,R):
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,(~e)&M32,g&h,(~g)&M32;q=1<<32
 for sp in range(32):
  q=bws(q,m1>>sp,x1>>sp,m2>>sp,x2>>sp,c1>>sp,e1>>sp,c2>>sp,e2>>sp,C1>>sp,C2>>sp,E1>>sp,E2>>sp,R>>sp)
  if not q: return 0
 return 1
def static_kat():
 sok=0
 for w0,w1,w2,w3,w4,w5,w7 in S7F:
  wl=[w0,w1,w2,w3,w4,w5,BWL6[0],w7]+list(BWL6[2:]);wr=[w0,w1,w2,w3,w4,w5,BWR6[0],w7]+list(BWR6[2:])
  WL,WR=ex42(wl),ex42(wr)
  if WL[16]==RW16 and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17 and ((WR[17]-WL[17])&M32)==DW17 and WL[18]==RW18 and ((WR[18]-WL[18])&M32)==B31 and ((WR[27]-WL[27])&M32)==B31 and all(WL[t]==WR[t] for t in range(19,27)) and all(WL[t]==WR[t] for t in range(28,42)): sok+=1
 brs=set();br_bad=0
 for m in range(8192):
  wa=fi=0
  for sp in range(32):
   if(VMASK_BR1>>sp)&1:wb=((VVAL_BR1>>sp)&1)^1
   elif sp==23:wb=((wa>>21)^1)&1
   elif sp==25:wb=(wa>>17)&1
   elif sp==29:wb=((wa>>13)^1)&1
   elif sp==31:wb=((wa>>11)^(wa>>28)^1)&1
   else:wb=(m>>fi)&1;fi+=1
   wa=(wa>>1)|(wb<<31)
  if((d0a(wa,DW15)+DW14)&M32)!=0:br_bad+=1
  brs.add(wa)
 br_ok=1 if(len(brs)==8192 and br_bad==0) else 0
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW14)+DW13)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0
 fr={b for b in range(32) if (VMASK_BR1>>b)&1}|{23,25,29,31}
 k=ti=0
 for sp in range(32):
  if sp in fr: ti+=2*(1<<k)
  else: ti+=3*(1<<k);k+=1
 bp_u=ti+(1<<k)
 dp={0:(0,0,1)}
 for b in range(32):
  db_=(DW6>>b)&1;nd={}
  for c,(mh,mi,ml) in dp.items():
   for e in (0,1):
    s=e+db_+c;nc=s>>1;hw=mh+((e^(s&1))&1);ni=(mi+2*ml) if ((e^(s&1))&1) else (mi+3*ml);nl=ml if ((e^(s&1))&1) else (2*ml)
    if nc not in nd or ni>nd[nc][1]: nd[nc]=(hw,ni,nl)
  dp=nd
 r7_max=max(v[1]+v[2] for v in dp.values())
 bexp=lambda mu:round(((W_34-mu)**2)/(2.0*(BP_CAP*mu+BP_CAP*(W_34-mu)/3.0)),3)
 e1,e125,e15=bexp(MU_D),bexp(1.25*MU_D),bexp(1.5*MU_D)
 ps=0.0;lt=-LAM_LCB
 for j in range(9): ps+=math.exp(lt);lt+=math.log(LAM_LCB)-math.log(j+1)
 pgt8=round(max(0.0,1.0-ps)*1e10,4)
 return {"sched7_ok":sok,"br1_bij_8192_ok":br_ok,"f14_gray32_ok":gok,"bp_uncap":bp_u,"bp_cap":BP_CAP,"r7_dfs_max_it":r7_max,"h8_exp_1x":e1,"h8_exp_1p25x":e125,"h8_exp_1p5x":e15,"h11_pois_gt8_e10":pgt8,"all_kat_ok":1 if (sok==7 and br_ok==1 and gok==1 and bp_u==109949 and r7_max==101655293 and e15>=1000.0) else 0}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K42[r])
  W=ex42(blk);sh=s15
  for r in range(15,42): sh=stp(sh,W[r],K42[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c42(IV,blk) else 0
  u=blk[:6];w19,w0t=blk[6],blk[7];L,R=mk_s19(u);L1=stp(L,w19,K42[19]);R1=stp(R,w19,K42[19])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  rh=((MAJ(u[0],u[1],(u[4]-w0t)&M32)-MAJ(u[2],u[3],(u[5]-w0t)&M32))-(CH(blk[8],blk[9],(blk[12]-w0t)&M32)-CH(blk[10],blk[11],(blk[13]-w0t)&M32)))&M32
  obs={"hoist42_ok":hok,"core19_ok":cok,"bw15_ok":bw(u[0],u[1],u[2],u[3],blk[8],blk[9],blk[10],blk[11],u[4],u[5],blk[12],blk[13],rh),"complete":1}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_b31_routeB] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
