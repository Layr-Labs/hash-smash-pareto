import hashlib,json,math,struct,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;F4=0xFFFF
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K41=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW17=0x9ED25B84;RW16=0x99617C95;RW15=0x52655C26
DW16=0xEEFFE000;DW15=0xFA020000;DW14=0x7FC43F80;DW13=0xFEE7F0A2;DW12=0xFFE03000;DW11=0x0C03BA58;DW5=0x803BC080
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
CG_M=0x00811490;CG_V=0x00011490;CG_E4=0x200;B5=(0x80,0x400,0x1000,0x10000,0x800010)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
BWL5=(0xD04370,0,0x7EE026B3,0xC8D519D8,0x64A5E729,0x40098410,0x181172DA,0x800687,0xA0A88265,0xA5A79FA0,0x52655C26)
BDW5=(DW5,0,0x8FE0F4A,0xA6994D59,0x968FC291,0x3FFE83C1,DW11,DW12,DW13,DW14,DW15)
S7F=((0x37B04787,0xABE5FB55,0xBDD52679,0x3FAAED54,0x11F20E0E,0x706EFF9C),(0x22F1CFBB,0x3151CFD0,0x93437AF5,0xA0E43662,0xB422FA5E,0x979F9346),(0x93E9D1D0,0x342480A1,0xD8363659,0xF11A9BFF,0x5B0DE586,0xD60FE354),(0x1AA2022B,0xAE6C8A74,0x4F2EE68D,0x1FFC10C5,0x2EBFB0BC,0x314D53B7),(0x3872612F,0x6540E17A,0x6CBAAD29,0xEF1EE75E,0x5B1FE697,0xE7812350),(0x7D02061C,0x56605732,0xE65C3F88,0x4C1DF182,0x16B50CC0,0xD5A16110),(0x35C3B5CA,0x62E151CD,0xEBAF7B1A,0x5370321F,0xF7EBE630,0xF6723208))
W52=((0x20261226415202,467197405647,0x912DBF8E,0xE06E8860,0x96AFBBC3),(0x20261226415202,2307439566050,0x27B582BB,0xE06E8860,0x868F8129),(0x20261226415202,2307439566050,0x27B582BB,0xE06E88E0,0x868F8129))
MU_D=1050e6;W_34=2147483648.0
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def sm64(x):
 z=(x+0x9E3779B97F4A7C15)&M64;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return (z^(z>>31))&M64
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def _bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-(S0(b)+MAJ(b,c,d)))&M32;return t,(e-t)&M32,(t-S1(f)-CH(f,g,h)-k-w)&M32
def ex41(m):
 W=list(m)
 for t in range(16,41): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c41(cv,m):
 W=ex41(m);s=cv
 for r in range(41): s=stp(s,W[r],K41[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def mk_s18(u,cg=1):
 cm=CG_M if cg else 0;cv=CG_V if cg else 0;ce=CG_E4 if cg else 0
 A16=(u[0]&(~(CXA|cm)&M32))|(RAPM|cv);db=u[1]&(~MA19&M32);gb=u[2]&(~(ME20|cm)&M32);hb=u[3]&(~ME19&M32);e4=u[4]|ce
 return ((RCA+RW17)&M32,A16,db|A1_19,u[5],(RCE+RW17)&M32,gb|(E1_20|cv),hb|E1_19,(e4+DE18)&M32),((RCA+RW17)&M32,A16,db|A2_19,u[5]^B31,(RCE+RW17)&M32,gb|(E2_20|cv),hb,e4)
def bws(q,m1,x1,m2,x2,c1,e1,c2,e2,C1,C2,E1,E2,R,us=(0,1)):
 El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
 M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2))
 b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4
 A0=M1^(X1&(0xFF00^((-b1)&F4)));B0=K2^(Z2&(0xAAAA^((-d2)&F4)))
 C0=(~(M2^(X2&(0xF0F0^((-b2)&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^((-d1)&F4)))))&F4;nx=0
 for u in us:
  A,B,C,D=(A0,B0,C0,D0) if u==0 else (A0^X1,B0^Z2,C0^X2,D0^Z1)
  p1,g1,p2,g2=A^B,A&B,C^D,C&D;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
  po=s^br;gs=((~s)&F4)&br;t1=k1^gs;t2=k2^(((~k1)&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M32))|o
  u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
  n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
  for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
   if u==0:
    if not fl: n=(n|(n>>sh))&mk
   elif fl: n=((n|(n<<sh))&(mk<<sh))&M64
  nx|=n
 return nx
def bw(a,b,c,d,e,f,g,h,C1,C2,E1,E2,R):
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,(~e)&M32,g&h,(~g)&M32;q=1<<32
 for sp in range(32):
  q=bws(q,m1>>sp,x1>>sp,m2>>sp,x2>>sp,c1>>sp,e1>>sp,c2>>sp,e2>>sp,C1>>sp,C2>>sp,E1>>sp,E2>>sp,R>>sp)
  if not q: return 0
 return 1
def f14_fw(br,sp,wa,vm0,vv0):
 if vm0: return vv0^1
 if sp in (8,12,25,30): return ((wa>>(36-sp if sp<13 else 17))^1)&1
 if sp in (26,27): return (wa>>11)&1
 if sp==31: return ((wa>>7)^(wa>>11))&1
 return (((wa>>28)^(wa>>22)^(wa>>18))&1 if sp==20 else (((wa>>28)^1)&1 if sp==28 else 2)) if br==0 else ((wa>>24)&1 if sp==9 else (((wa>>24)^(wa>>20))&1 if sp==13 else 2))
def dfs_it(eq,br):
 a,b,c,d,e,f,g,h,C1,C2,E1,E2,R=eq;vm,vv=(0xCC4080,0x484000) if br==0 else (0x1DC4080,0xD04000)
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,(~e)&M32,g&h,(~g)&M32;q=1<<32;rch=[q]
 for sp in range(32):
  q=bws(q,m1>>sp,x1>>sp,m2>>sp,x2>>sp,c1>>sp,e1>>sp,c2>>sp,e2>>sp,C1>>sp,C2>>sp,E1>>sp,E2>>sp,R>>sp,((vv>>sp)&1,) if ((vm>>sp)&1) else (0,1))
  if not q: return 0
  rch.append(q)
 it=0;stk=[(0,2,0,0)]
 while stk:
  sp,s,ui,wa=stk.pop();it+=1
  if sp==32: continue
  fw=f14_fw(br,sp,wa,(vm>>sp)&1,(vv>>sp)&1)
  if ui>=(1 if fw<2 else 2): continue
  stk.append((sp,s,ui+1,wa));u=(fw^1) if fw<2 else ui
  sa1=((C1>>sp)&1)+u+((s>>5)&1);sa2=((C2>>sp)&1)+u+((s>>4)&1);se1=((E1>>sp)&1)+u+((s>>3)&1);se2=((E2>>sp)&1)+u+((s>>2)&1)
  sm=6+(s&3)+(((m1>>sp)&1)^(((x1>>sp)&1)&(sa1&1)))+(((c2>>sp)&1)^(((e2>>sp)&1)&(se2&1)))-(((m2>>sp)&1)^(((x2>>sp)&1)&(sa2&1)))-(((c1>>sp)&1)^(((e1>>sp)&1)&(se1&1)))-((R>>sp)&1)
  if (sm&1)==0:
   nc=((sm>>1)-2)&3;ln=((sa1>>1)<<3)|((sa2>>1)<<2)|((se1>>1)<<1)|(se2>>1)
   if (rch[sp+1]>>((nc<<4)|ln))&1: stk.append((sp+1,(ln<<2)|nc,0,(wa>>1)|((u^1)<<31)))
 return it
def static_kat(sd64):
 sok=0
 for w0,w1,w2,w3,w4,w6 in S7F:
  wl=[w0,w1,w2,w3,w4,BWL5[0],w6]+list(BWL5[2:]);wr=[w0,w1,w2,w3,w4,(wl[5]+BDW5[0])&M32,w6]+[(wl[i]+BDW5[i-5])&M32 for i in range(7,16)]
  WL,WR=ex41(wl),ex41(wr)
  if WL[16]==RW16 and ((WR[16]-WL[16])&M32)==DW16 and WL[17]==RW17 and ((WR[17]-WL[17])&M32)==B31 and ((WR[26]-WL[26])&M32)==B31 and all(WL[t]==WR[t] for t in range(18,26)) and all(WL[t]==WR[t] for t in range(27,41)): sok+=1
 gb=(0x80,0x20801,0x440000,0x840801,0x40800204);w=0xA0A88265;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  if any((((d0a(w,DW13)+DW12)+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0;wok=0
 for sd,tid,w14,w13,dw9e in W52:
  bs=sd^((tid*0xD1B54A32D192ED03)&M64);r0,r1,r2=sm64((bs+1)&M64),sm64((bs+2)&M64),sm64((bs+3)&M64)
  sL,sR=mk_s18((r0&M32,(r0>>32)&M32,r1&M32,(r1>>32)&M32,r2&M32,(r2>>32)&M32),0)
  AL=[sL[3],sL[2],sL[1],sL[0]];AR=[sR[3],sR[2],sR[1],sR[0]];EL=[sL[7],sL[6],sL[5],sL[4]];ER=[sR[7],sR[6],sR[5],sR[4]];TL={};TR={}
  for r,wl,wr in ((17,RW17,(RW17+B31)&M32),(16,RW16,(RW16+DW16)&M32),(15,RW15,(RW15+DW15)&M32),(14,w14,(w14+DW14)&M32),(13,w13,(w13+DW13)&M32),(12,0,0),(11,0,0),(10,0,0),(9,0,0)):
   TL[r],al,el=_bk(AL[3],AL[2],AL[1],AL[0],EL[3],EL[2],EL[1],EL[0],wl,K41[r]);AL.insert(0,al);EL.insert(0,el)
   TR[r],ar,er=_bk(AR[3],AR[2],AR[1],AR[0],ER[3],ER[2],ER[1],ER[0],wr,K41[r]);AR.insert(0,ar);ER.insert(0,er)
  T8L=(AL[3]-S0(AL[2])-MAJ(AL[2],AL[1],AL[0]))&M32;T8R=(AR[3]-S0(AR[2])-MAJ(AR[2],AR[1],AR[0]))&M32
  C8L=(TL[12]-S1(EL[6])-CH(EL[6],EL[5],EL[4])-K41[12])&M32;C8R=(TR[12]-S1(ER[6])-CH(ER[6],ER[5],ER[4])-K41[12])&M32
  SL=(AL[7],AL[6],AL[5],AL[4],EL[7],EL[6],EL[5],EL[4]);SR=(AR[7],AR[6],AR[5],AR[4],ER[7],ER[6],ER[5],ER[4])
  for r,wl,wr in ((13,w13,(w13+DW13)&M32),(14,w14,(w14+DW14)&M32),(15,RW15,(RW15+DW15)&M32),(16,RW16,(RW16+DW16)&M32),(17,RW17,(RW17+B31)&M32)): SL=stp(SL,wl,K41[r]);SR=stp(SR,wr,K41[r])
  if ((d0a(w14,DW14)+DW13)&M32)==0 and (w13 in fs) and ((AR[0]-AL[0])&M32)==DW5 and ((C8R-T8R-DW12)-(C8L-T8L))&M32==0 and ((DW16-d1a(w14,DW14))&M32)==dw9e and SL==sL and SR==sR: wok+=1
 cg_ok=1 if ((CG_M&CXA)==0 and (CG_M&ME20)==0) else 0
 r0,r1,r2=sm64(sd64^0x13B),sm64(sd64^0x13C),sm64(sd64^0x13D)
 sL,sR=mk_s18((r0&M32,(r0>>32)&M32,r1&M32,(r1>>32)&M32,r2&M32,(r2>>32)&M32),1)
 _,a13L,e13L=_bk(*sL,RW17,K41[17]);_,a13R,e13R=_bk(*sR,(RW17+B31)&M32,K41[17])
 _,a12L,e12L=_bk(sL[1],sL[2],sL[3],a13L,sL[5],sL[6],sL[7],e13L,RW16,K41[16]);_,a12R,e12R=_bk(sR[1],sR[2],sR[3],a13R,sR[5],sR[6],sR[7],e13R,(RW16+DW16)&M32,K41[16])
 for m in range(32):
  w16=RW16
  for k in range(5):
   if (m>>k)&1: w16^=B5[k]
  if d0a(w16,DW16)!=((-DW15)&M32) or d1a(w16,DW16)!=((-DW11)&M32): cg_ok=0
  tL=stp((sL[2],sL[3],a13L,a12L,sL[6],sL[7],e13L,e12L),w16,K41[16]);tR=stp((sR[2],sR[3],a13R,a12R,sR[6],sR[7],e13R,e12R),(w16+DW16)&M32,K41[16])
  qL=stp(tL,0,K41[17]);qR=stp(tR,B31,K41[17])
  if tL[0]!=tR[0] or (tL[0]&CXA)!=RAPM or qL[0]!=qR[0] or qL[4]!=qR[4]: cg_ok=0
 def _xb(fr):
  k=ti=0
  for sp in range(32):
   if sp in fr: ti+=2*(1<<k)
   else: ti+=3*(1<<k);k+=1
  return ti+(1<<k)
 bp=_xb({7,8,12,14,18,19,20,22,23,25,26,27,28,30,31})+_xb({7,8,9,12,13,14,18,19,20,22,23,24,25,26,27,30,31})
 dp={0:(0,0,1)}
 for b in range(32):
  db_=(DW5>>b)&1;nd={}
  for c,(mh,mi,ml) in dp.items():
   for e in (0,1):
    s=e+db_+c;nc=s>>1;hw=mh+((e^(s&1))&1);ni=(mi+2*ml) if ((e^(s&1))&1) else (mi+3*ml);nl=ml if ((e^(s&1))&1) else (2*ml)
    if nc not in nd or ni>nd[nc][1]: nd[nc]=(hw,ni,nl)
  dp=nd
 r6_max=max(v[1]+v[2] for v in dp.values())
 bexp=lambda mu:round(((W_34-mu)**2)/(2.0*(bp*mu+bp*(W_34-mu)/3.0)),3)
 e1,e125,e15=bexp(MU_D),bexp(1.25*MU_D),bexp(1.5*MU_D)
 return {"sched7_ok":sok,"f13_gray32_ok":gok,"w52_full32_ok":wok,"cg13_32w16_ok":cg_ok,"b_prime_max":bp,"r6_dfs_max_it":r6_max,"h8_exp_1x":e1,"h8_exp_1p25x":e125,"h8_exp_1p5x":e15,"all_kat_ok":1 if (sok==7 and gok==1 and wok==3 and cg_ok==1 and bp==2197754 and r6_max==806502653 and e15>=40.0) else 0}
def main():
 req=json.loads(sys.stdin.read());sd0=int(hashlib.sha256(str(req["trials"][0]["seed"]).encode()).hexdigest()[:16],16);sk=static_kat(sd0);out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(struct.unpack(">16I",hashlib.sha256((sd+":0").encode()).digest()+hashlib.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15): s15=stp(s15,blk[r],K41[r])
  W=ex41(blk);sh=s15
  for r in range(15,41): sh=stp(sh,W[r],K41[r])
  hok=1 if tuple((IV[j]+sh[j])&M32 for j in range(8))==c41(IV,blk) else 0
  u=blk[:6];w18,w0t=blk[6],blk[7];L,R=mk_s18(u,1);L1=stp(L,w18,K41[18]);R1=stp(R,w18,K41[18])
  cok=1 if (((L1[0]-R1[0])&M32)==B31 and L1[4]==R1[4]) else 0
  rh=((MAJ(u[0],u[1],(u[4]-w0t)&M32)-MAJ(u[2],u[3],(u[5]-w0t)&M32))-(CH(blk[8],blk[9],(blk[12]-w0t)&M32)-CH(blk[10],blk[11],(blk[13]-w0t)&M32)))&M32
  obs={"hoist41_ok":hok,"core18_ok":cok,"bw14_ok":bw(u[0],u[1],u[2],u[3],blk[8],blk[9],blk[10],blk[11],u[4],u[5],blk[12],blk[13],rh)}
  if i==0: obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
