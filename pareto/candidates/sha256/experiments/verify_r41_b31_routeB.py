import base64,hashlib,json,math,struct,sys
M32=(1<<32)-1;M64=(1<<64)-1;B31=0x80000000;F4=0xFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K41=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0xB4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9F925B84;RW16=0xFD0C39AD;RW15=0x956A1434
DW16=0xEEFFE000;DW15=0x9FE0000;DW14=0x7EABBE80;DW13=0x20C810A2;DW12=0xFFDFD000;DW11=0xC03B9A8;DW10=0xBFFE7C41;DW5=0x81544180
MA19=0x22140240;A1_19=0x2000040;A2_19=0x20140200;ME20=0x82200;E1_20=0x200;E2_20=0x82000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
CG25_M0=0x58A91495;CG25_V0=0x50081084;CG25_M2=0x50A11494;CG25_V2=0x40001084;CG25_E4=0x40000200
VMASK_BR1=0x455CCBB0;VVAL_BR1=0x4004930;BP_CAP=2048;MU_D=240e6;W_34=402653184.0;LAM_LCB=1.490000
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
BWL5=(0x3A09687C,0x55555555,0xA73CBF81,0x300684ED,0xE3AF1660,0xCE929A26,0x8DF3F981,0x4A4E6110,0x8F387479,0x79FF8282,0x956A1434)
BWR5=(0xBB5DA9FC,0x55555555,0xCB8D7AB4,0x6F071CD0,0x3B1EF8F0,0x8E911667,0x99F7B329,0x4A2E3110,0xB000851B,0xF8AB4102,0x9F681434)
_S=struct.unpack(">42I",base64.b64decode("7jg7eXSGUbBOGHODpFAgOc6a6UBAx5mbXO4cLN4ujJnkOcVjrnmH0L+Pdcjhd/Bh9EIBsb5Q2uqNiI19qWUnbxJ3AhMlQ+8DGNZdPkGPtxWZJVqBl4muy/7uJtMS2+9t4NWui9Z/GG26XZ/g/qnZZAXP2+Gp/LKJc4Bpjq3s+K9LKgapxQsC/S6pqL+DLuoKkSi7ofIpohCGGG9OiLgfnW269CEeILvn"));S7F=[_S[i:i+6] for i in range(0,42,6)]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def sm64(x):
 z=(x+0x9E3779B97F4A7C15)&M64;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return(z^(z>>31))&M64
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def _bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-(S0(b)+MAJ(b,c,d)))&M32;return t,(e-t)&M32,(t-S1(f)-CH(f,g,h)-k-w)&M32
def ex41(m):
 W=list(m)
 for t in range(16,41):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c41(cv,m):
 W=ex41(m);s=cv
 for r in range(41):s=stp(s,W[r],K41[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s18(u):
 A16=(u[0]&(~(CXA|CG25_M0)&M32))|(RAPM|CG25_V0);db=u[1]&(~MA19&M32);gb=u[2]&(~(ME20|CG25_M2)&M32);hb=u[3]&(~ME19&M32);e4=u[4]|CG25_E4
 return((RCA+RW17)&M32,A16,db|A1_19,u[5],(RCE+RW17)&M32,gb|(E1_20|CG25_V2),hb|E1_19,(e4+DE18)&M32),((RCA+RW17)&M32,A16,db|A2_19,u[5]^B31,(RCE+RW17)&M32,gb|(E2_20|CG25_V2),hb,e4)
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
  if not q:return 0
 return 1
def static_kat(sd64):
 sok=0
 for w0,w1,w2,w3,w4,w6 in S7F:
  wl=[w0,w1,w2,w3,w4,BWL5[0],w6]+list(BWL5[2:]);wr=[w0,w1,w2,w3,w4,BWR5[0],w6]+list(BWR5[2:])
  WL,WR=ex41(wl),ex41(wr)
  if WL[16]==RW16 and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17 and ((WR[17]-WL[17])&M32)==B31 and ((WR[26]-WL[26])&M32)==B31 and all(WL[t]==WR[t] for t in range(18,26)) and all(WL[t]==WR[t] for t in range(27,41)): sok+=1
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
  if((d0a(wa,DW14)+DW13)&M32)!=0:br_bad+=1
  brs.add(wa)
 br_ok=int(len(brs)==8192 and br_bad==0)
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0x8F387479;fs=set()
 for i in range(32):
  if i:w^=gb[[j for j in range(5) if(i>>j)&1][0]]
  if any((((d0a(w,DW13)+DW12)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=int(len(fs)==32)
 cg_ok=int((CG25_M0&CXA)==0 and (CG25_M2&ME20)==0)
 r0,r1,r2=sm64(sd64^0x25B),sm64(sd64^0x25C),sm64(sd64^0x25D)
 sL,sR=mk_s18((r0&M32,(r0>>32)&M32,r1&M32,(r1>>32)&M32,r2&M32,(r2>>32)&M32))
 _,a13L,e13L=_bk(*sL,RW17,K41[17]);_,a13R,e13R=_bk(*sR,(RW17+B31)&M32,K41[17])
 _,a12L,e12L=_bk(sL[1],sL[2],sL[3],a13L,sL[5],sL[6],sL[7],e13L,RW16,K41[16]);_,a12R,e12R=_bk(sR[1],sR[2],sR[3],a13R,sR[5],sR[6],sR[7],e13R,(RW16+DW16)&M32,K41[16])
 for m in range(64):
  w16=RW16
  for k in range(6):
   if(m>>k)&1:w16^=B6[k]
  if d0a(w16,DW16)!=((-DW15)&M32) or d1a(w16,DW16)!=((-DW11)&M32): cg_ok=0
  tL=stp((sL[2],sL[3],a13L,a12L,sL[6],sL[7],e13L,e12L),w16,K41[16]);tR=stp((sR[2],sR[3],a13R,a12R,sR[6],sR[7],e13R,e12R),(w16+DW16)&M32,K41[16])
  qL=stp(tL,0,K41[17]);qR=stp(tR,B31,K41[17])
  if tL[0]!=tR[0] or (tL[0]&CXA)!=RAPM or qL[0]!=qR[0] or qL[4]!=qR[4]: cg_ok=0
 fr={b for b in range(32) if(VMASK_BR1>>b)&1}|{23,25,29,31}
 k=ti=0
 for sp in range(32):
  if sp in fr: ti+=2*(1<<k)
  else:ti+=3*(1<<k);k+=1
 bp_u=ti+(1<<k)
 dp={0:(0,0,1)}
 for b in range(32):
  db_=(DW5>>b)&1;nd={}
  for c,(mh,mi,ml) in dp.items():
   for e in(0,1):
    s=e+db_+c;nc=s>>1;hw=mh+((e^(s&1))&1);ni=(mi+2*ml) if((e^(s&1))&1) else (mi+3*ml);nl=ml if((e^(s&1))&1) else (2*ml)
    if nc not in nd or ni>nd[nc][1]: nd[nc]=(hw,ni,nl)
  dp=nd
 r6_max=max(v[1]+v[2] for v in dp.values())
 bexp=lambda mu:round(((W_34-mu)**2)/(2.0*(BP_CAP*mu+BP_CAP*(W_34-mu)/3.0)),3)
 e1,e15=bexp(MU_D),bexp(1.5*MU_D)
 ps=0.0;lt=-LAM_LCB
 for j in range(17):ps+=math.exp(lt);lt+=math.log(LAM_LCB)-math.log(j+1)
 pgt16=round(max(0.0,1.0-ps)*1e12,4)
 b2ok=1
 for v in range(32):
  a,b,c,d,e=((v>>i)&1 for i in range(5));s=b+(a^b)+c+d+(e^d);g1=a^c;g3=e^g1;g4=a|(b^g1);g5=g1^g4;g8=g4^((e^1)&(d^g3));q2=a|b;q4=a^e;s4=b+(a^b)+c+d
  if g3!=(s&1) or (g8^g5)+g5!=(s>>1):b2ok=0
  if(c==0 and(q4!=(s&1)or((q2^((e^1)&(a^d)))^(a^q2))+(a^q2)!=(s>>1)))or(c and((q4^1)!=(s&1)or((b^((d|e)^(a&((b^e)^1))))^(d|e))+(d|e)!=(s>>1))):b2ok=0
  if e==0 and((a^c^d)!=(s4&1)or((c&d)^((a|b)&((a&((c^d)^1))^1))^(c&d))+(c&d)!=(s4>>1)):b2ok=0
 return {"sched7_ok":sok,"br1_bij_8192_ok":br_ok,"f13_gray32_ok":gok,"cg25_64w16_ok":cg_ok,"bp_uncap":bp_u,"bp_cap":BP_CAP,"r6_dfs_max_it":r6_max,"h8_exp_1x":e1,"h8_exp_1p5x":e15,"h11_pois_gt16_e12":pgt16,"b2_cells_ok":b2ok,"all_kat_ok":int(sok==7 and br_ok and gok and cg_ok and b2ok and bp_u==109949 and r6_max==101655293 and e15>=1000)}
def main():
 req=json.loads(sys.stdin.read());sd0=int(hashlib.sha256(str(req["trials"][0]["seed"]).encode()).hexdigest()[:16],16);sk=static_kat(sd0);out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15):s15=stp(s15,blk[r],K41[r])
  W=ex41(blk);sh=s15
  for r in range(15,41):sh=stp(sh,W[r],K41[r])
  hok=int(tuple((IV[j]+sh[j])&M32 for j in range(8))==c41(IV,blk))
  u=blk[:6];w18,w0t=blk[6],blk[7];L,R=mk_s18(u);L1=stp(L,w18,K41[18]);R1=stp(R,w18,K41[18])
  cok=int(((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4])
  rh=((MAJ(u[0],u[1],(u[4]-w0t)&M32)-MAJ(u[2],u[3],(u[5]-w0t)&M32))-(CH(blk[8],blk[9],(blk[12]-w0t)&M32)-CH(blk[10],blk[11],(blk[13]-w0t)&M32)))&M32
  obs={"hoist41_ok":hok,"core18_ok":cok,"bw14_ok":bw(u[0],u[1],u[2],u[3],blk[8],blk[9],blk[10],blk[11],u[4],u[5],blk[12],blk[13],rh)}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=='__main__':main()
