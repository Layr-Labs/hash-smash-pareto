import hashlib,json,struct,sys,time
M=(1<<32)-1;B31=0x80000000;EID=b"r46-p10-v4-h8-h10-census"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0b4d133c;RCE=0x8aa5001a;CXA=0xa2140240;CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
RW22=0x970f0408;RW21=0x514a38ad;MA21=0x22140240;A121=0x02000040;A221=0x20140200;ME22=0x00082200;E122=0x00000200;E222=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
DW21=0xeeffe000;DW20=0x09fe0000;DW19=0x812c3e80;DW18=0xe15e20c6;DW17=0x001fd000;DW16=0x0c043558;DW15=0x40027bbf;DW14=0x23507a42;DW13=0x3daf8d13;DW10=0x64175964
W10=0x0019252d;W14=0xf90fd86e;W15=0xadea5215;W17=0x56069004;W18=0x640c4819;W19=0x30f8f143;W20B=0x0482b544
W21H=(0x02000000,0x040a0000,0x08000000,0x20000000,0x80000002)
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K46[22]+RW22)&M;KW22R=(K46[22]+RW22+B31)&M;K21R=(K46[21]+DW21)&M
K20R=(K46[20]+DW20)&M;KW19L=(K46[19]+W19)&M;KW19R=(K46[19]+W19+DW19)&M
V20={0:0x00200015,1:0x00000002,3:0x00000008,5:0x00000020,6:0x00811040,7:0x00000080,8:0x20100100,9:0x00000200,10:0x80084400,11:0x00000800,13:0x10002000,18:0x00040000,22:0x00400000,24:0x05000000,30:0x40000000}
B_DET_PAIR_STEPS=33553408;B_DET_EX1_STEPS=147861504;B_DET_EQ19=33554432
BWL10=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805);BWR10=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1680899729,1182655134,2628721229,1066102454,476074672,3991719380)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(s,w,r):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+K46[r]+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def _k32():
 aug=[1<<(32+i) for i in range(32)]
 for j in range(32):
  col=s0(1<<j)^(1<<j)
  for i in range(32):
   if (col>>i)&1: aug[i]|=1<<j
 r=0;pc=[];ip=[False]*32
 for c in range(32):
  sel=next((i for i in range(r,32) if (aug[i]>>c)&1),-1)
  if sel<0: continue
  aug[r],aug[sel]=aug[sel],aug[r]
  for i in range(32):
   if i!=r and ((aug[i]>>c)&1): aug[i]^=aug[r]
  pc.append(c);ip[c]=True;r+=1
 fc=next(c for c in range(32) if not ip[c]);vk=(1<<fc)|sum((1<<pc[i]) for i in range(r) if (aug[i]>>fc)&1);pm=(aug[31]>>32)&M;mr=[0]*32
 for i in range(31): mr[pc[i]]=(aug[i]>>32)&M
 mc=[sum(((mr[i]>>j)&1)<<i for i in range(32)) for j in range(32)]
 lut=[]
 for k in range(4):
  tb=[0]*256
  for v in range(256):
   w=0
   for b in range(8):
    if (v>>b)&1: w^=mc[8*k+b]
   tb[v]=w
  lut.append(tuple(tb))
 p8=tuple(bin(x).count("1")&1 for x in range(256));cjb=[[],[]]
 for b in [0]+[((~0)<<j)&M for j in range(1,32)]:
  w=lut[0][b&255]^lut[1][(b>>8)&255]^lut[2][(b>>16)&255]^lut[3][b>>24];x=b&pm
  cjb[p8[x&255]^p8[(x>>8)&255]^p8[(x>>16)&255]^p8[x>>24]].append((w,s0(w)))
 return vk,pm,tuple(lut),p8,(tuple(cjb[0]),tuple(cjb[1]))
VK,PM,MLUT,P8,CJB=_k32()
def is_k32(rv):
 m0,m1,m2,m3=MLUT;wb=m0[rv&255]^m1[(rv>>8)&255]^m2[(rv>>16)&255]^m3[rv>>24];sb=s0(wb);x=rv&PM
 for c,sc in CJB[P8[x&255]^P8[(x>>8)&255]^P8[(x>>16)&255]^P8[x>>24]]:
  w=wb^c;sw=sb^sc
  if ((sw-w)&M)==rv or (((sw^VK)-(w^VK))&M)==rv: return 1
 return 0
def _chk8(s10):
 WL=list(BWL10);WR=list(BWR10)
 for t in range(16,23): WL.append((s1(WL[t-2])+WL[t-7]+s0(WL[t-15])+WL[t-16])&M);WR.append((s1(WR[t-2])+WR[t-7]+s0(WR[t-15])+WR[t-16])&M)
 sl=list(s10);sr=list(s10);EL={9:s10[4],8:s10[5],7:s10[6],6:s10[7]};ER=dict(EL);T1L={};T1R={}
 for r in range(10,23):
  T1L[r]=(sl[7]+S1(sl[4])+CH(sl[4],sl[5],sl[6])+K46[r]+WL[r])&M;T1R[r]=(sr[7]+S1(sr[4])+CH(sr[4],sr[5],sr[6])+K46[r]+WR[r])&M
  sl=list(stp(sl,WL[r],r));sr=list(stp(sr,WR[r],r));EL[r]=sl[4];ER[r]=sr[4]
 d12=(WR[12]-WL[12])&M;d11=(WR[11]-WL[11])&M;ok=1
 for r,dm,dt in((18,DW18,DW10),(17,DW17,0),(16,DW16,0),(15,DW15,0)):
  if ((((T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K46[r])-dm-T1R[r-4])-((T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K46[r])-T1L[r-4]))&M)!=dt: ok=0
 for r,dm,tg in((14,DW14,(T1R[10]-T1L[10])&M),(13,0,DW13),(12,0,d12),(11,0,d11)):
  if (((T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K46[r])-(T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K46[r])-dm)&M)!=tg: ok=0
 return ok
def dfs_w20(c16L,c16R,c12L,c12R,c15L,c15R,ne18L,ne18R,bA11L,axL,bA11R,axR,e17L,e17R,a13L,a13R,bd):
 np=ne=hits=0;stk=[(0,W20B,0,0,0,0,0,0,0,0,0,0,0,1,0)];vg=V20.get
 while stk:
  b,w20,b16L,b16R,b12L,b12R,b15L,b15R,cAL0,cAL1,cAR0,cAR1,c0,c1,c2=stk.pop()
  if b==32: hits+=1;continue
  v=vg(b,0)
  if v: np+=1;w20l=(w20,w20^v)
  else: ne+=1;w20l=(w20,)
  c16Lb=(c16L>>b)&1;c16Rb=(c16R>>b)&1;c12Lb=(c12L>>b)&1;c12Rb=(c12R>>b)&1;c15Lb=(c15L>>b)&1;c15Rb=(c15R>>b)&1
  ne18Lb=(ne18L>>b)&1;ne18Rb=(ne18R>>b)&1;bA11Lb=(bA11L>>b)&1;axLb=(axL>>b)&1;bA11Rb=(bA11R>>b)&1;axRb=(axR>>b)&1
  e17Lb=(e17L>>b)&1;e17Rb=(e17R>>b)&1;a13Lb=(a13L>>b)&1;a13Rb=(a13R>>b)&1;bdb=(bd>>b)&1
  for nw20 in w20l:
   u=(nw20>>b)&1
   t=u^b16L;e16L=c16Lb^t;nb16L=(u&b16L)|((c16Lb^1)&t)
   t=u^b16R;e16R=c16Rb^t;nb16R=(u&b16R)|((c16Rb^1)&t)
   t=u^b12L;a12L=c12Lb^t;nb12L=(u&b12L)|((c12Lb^1)&t)
   t=u^b12R;a12R=c12Rb^t;nb12R=(u&b12R)|((c12Rb^1)&t)
   mL=ne18Lb&e16L;t=mL^b15L;e15L=c15Lb^t;nb15L=(mL&b15L)|((c15Lb^1)&t)
   mR=ne18Rb&e16R;t=mR^b15R;e15R=c15Rb^t;nb15R=(mR&b15R)|((c15Rb^1)&t)
   xaL=axLb&a12L;t=e15L^bA11Lb;tL=t^cAL0;ncAL0=(e15L&bA11Lb)|(t&cAL0);t=tL^xaL;a11L=t^cAL1;ncAL1=(tL&xaL)|(t&cAL1)
   xaR=axRb&a12R;t=e15R^bA11Rb;tR=t^cAR0;ncAR0=(e15R&bA11Rb)|(t&cAR0);t=tR^xaR;a11R=t^cAR1;ncAR1=(tR&xaR)|(t&cAR1)
   chL=e15L^(e17Lb&(e16L^e15L));chR=e15R^(e17Rb&(e16R^e15R))
   mjL=(a13Lb&a12L)^((a13Lb^a12L)&a11L);mjR=(a13Rb&a12R)^((a13Rb^a12R)&a11R)
   t=mjR^chL;s0_=t^(mjL^1);c0_=(mjR&chL)|(t&(mjL^1))
   t=s0_^(chR^1);s1_=t^bdb;c1_=(s0_&(chR^1))|(t&bdb)
   if (c0^s1_)!=0: continue
   t=c0_^c1_;sc=t^c0;cc2=(c0_&c1_)|(t&c0);nc0=c1^sc;h1=c1&sc
   t=c2^cc2;nc1=t^h1;nc2=(c2&cc2)|(t&h1)
   stk.append((b+1,nw20,nb16L,nb16R,nb12L,nb12R,nb15L,nb15R,ncAL0,ncAL1,ncAR0,ncAR1,nc0,nc1,nc2))
 return np,ne,hits
def _eval_trial(sb,ti):
 raw=hashlib.shake_256(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()).digest(256)
 u0,u1,u2,u3,u4,u5=struct.unpack_from("<6I",raw,0)
 A21=(u0&(~(CXA|CM0)&M))|(CXA|CV0);db=u1&(~MA21&M);AL20=db|A121;AR20=db|A221
 gb=u2&(~(ME22|CM2)&M);EL21=gb|E122|CV2;ER21=gb|E222|CV2;hb=u3&(~ME21&M);EL20=hb|ME21;ER20=hb
 AL19=u5;AR19=AL19^B31;ER19=u4|CM4;EL19=(ER19+DE20)&M;a22s=(A22-S0(A21))&M
 T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M
 T21L=(A21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M
 T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M
 T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 EL18=(T22L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M
 T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 CE17Lo=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-K46[21])&M;CE17Ro=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-K21R)&M
 T16sL=(AL16-S0(AL15))&M;T16sR=(AR16-S0(AR15))&M
 c16sL=(T20L-K46[20]-S1(EL19)-(EL19&EL18))&M;c16sR=(T20R-K20R-S1(ER19)-(ER19&ER18))&M
 ne19L=(~EL19)&M;ne19R=(~ER19)&M;ne18L=(~EL18)&M;ne18R=(~ER18)&M
 c15sL=(T19L-KW19L-S1(EL18))&M;c15sR=(T19R-KW19R-S1(ER18))&M
 bA11sL=(S0(AL14)-AL15)&M;bA11sR=(S0(AR14)-AR15)&M;bdo=(T18R-T18L-DW18-DW10-(AR14-AL14))&M
 nw=1024 if ti==0 else 16;np_t=ne_t=h19_t=0
 for k in range(nw):
  h21=k>>5;l21=k&31;wh=RW21
  for bi in range(5):
   if (h21>>bi)&1: wh^=W21H[bi]
  wb=wh^((l21&1)<<6)^((l21&6)<<7)^((l21&8)<<11)^((l21&16)<<14)
  EL17=(CE17Lo-wb)&M;ER17=(CE17Ro-wb)&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
  aaL=AL14&AL13;axL=AL14^AL13;aaR=AR14&AR13;axR=AR14^AR13
  T16L=(T16sL-(aaL^(axL&AL15)))&M;T16R=(T16sR-(aaR^(axR&AR15)))&M
  c16L=(c16sL-(ne19L&EL17))&M;c16R=(c16sR-(ne19R&ER17))&M
  c15L=(c15sL-(EL18&EL17))&M;c15R=(c15sR-(ER18&ER17))&M
  bA11L=(bA11sL+aaL)&M;bA11R=(bA11sR+aaR)&M
  bd=(bdo+(S1(EL17)-S1(ER17))+(S0(AR13)-S0(AL13)))&M
  a,b,h=dfs_w20(c16L,c16R,(c16L-T16L)&M,(c16R-T16R)&M,c15L,c15R,ne18L,ne18R,bA11L,axL,bA11R,axR,EL17,ER17,AL13,AR13,bd)
  np_t+=a;ne_t+=b;h19_t+=h
 trp=int(np_t>B_DET_PAIR_STEPS or ne_t>B_DET_EX1_STEPS or h19_t>B_DET_EQ19)
 m_tr=m_dr=0
 for ci in range(4):
  cv=struct.unpack_from("<8I",raw,32+ci*32);ct0=(cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+K46[0])&M
  ca0=(ct0+S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;ce0=(cv[3]+ct0)&M;cr=cv[6]
  for l in range(64):
   w0p=l<<26;m_dr+=1;a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
   m_tr+=is_k32((cr+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])-w0p)&M)
 return{"w21_dfs_calls":nw,"leaves_covered":nw*32768,"pair_steps":np_t,"ex1_steps":ne_t,"eq19_hits":h19_t,"mitm_draws":m_dr,"mitm_k32_trigs":m_tr,"eq8_kat_ok":_chk8(struct.unpack_from("<8I",raw,32)),"trips_bdet":trp,"complete":int(nw>0 and m_dr==256)}
def main():
 t0=time.perf_counter();out=[]
 for tr in json.load(sys.stdin).get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r46_v4_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
