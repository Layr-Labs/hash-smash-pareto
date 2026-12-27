import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000;EID=b"r47-p10-v2-h8-h10-census"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0b4d133c;RCE=0x8aa5001a;CXA=0xa2140240;CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
RW23=0x970f0408;RW22=0x514030ae;MA22=0x22140240;A122=0x02000040;A222=0x20140200;ME23=0x00082200;E123=0x00000200;E223=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
DW22=0xeeffe000;DW21=0x09fe0000;DW20=0x7ed3be80;DW19=0x003c0000;DW18=0xffd7b80f;DW17=0x1403ba58;DW16=0x3ffb86c1;DW15=0x95cf6450;DW14=0x89fe00e9;DW13=0x51d60065;DW12=0xd299ee91;DW11=0xccf12ae3;DW10=0x219f5b4a
W10=0x280452db;W11=0x701f973f;W12=0x5094126f;W13=0x325c2418;W14=0x06f39d52;W15=0xfcd45c93;W16=0xc8d10089;W17=0x5a05b4b4;W18=0x88d1e6d1;W19B=0x14000780;W20B=0x26e04e14;W21B=0x0fa2c028
W18R=(W18+DW18)&M
A23=(RCA+RW23)&M;E23=(RCE+RW23)&M;KW23L=(K47[23]+RW23)&M;KW23R=(K47[23]+RW23+B31)&M;KW22L=(K47[22]+RW22)&M;KW22R=(K47[22]+RW22+DW22)&M
K21R=(K47[21]+DW21)&M;K20R=(K47[20]+DW20)&M;K19R=(K47[19]+DW19)&M
B21=(0x0040002a,0x00000040,0x01000080,0x20000100,0x00084400,0x00001000,0x00002000,0x00810000,0x08040000,0x00100000,0x80000000)
F21=[W21B]
for _bv in B21: F21+=[x^_bv for x in F21]
F21=tuple(F21)
V20={0:0x00000005,1:0x00000002,3:0x00000008,5:0x44020020,6:0x80000440,8:0xa8000100,13:0x00002000,15:0x00008000,19:0x00080000,28:0x10000000}
V19={0:0x00020441,1:0x00402002,2:0x2a804114,3:0x01000088,5:0x00000220,11:0x00000800,12:0x00001000,15:0x54008000,16:0x80010000}
B_DET_U20=9962442752;B_DET_U19=10177060864;B_DET_EQ19=1073741824;P1_CAP_EQ18=2147483648;P1_CAP_EQ17=2147483649
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(s,w,r):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+K47[r]+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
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
 lut=[tuple(sum(mc[8*k+b] for b in range(8) if (v>>b)&1) for v in range(256)) for k in range(4)]
 for k in range(4):
  tb=[0]*256
  for v in range(256):
   w=0
   for b in range(8):
    if (v>>b)&1: w^=mc[8*k+b]
   tb[v]=w
  lut[k]=tuple(tb)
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
 wl=(W10,W11,W12,W13,W14,W15,W16,W17,W18,W19B,W20B,W21B,RW22,RW23)
 dw=(DW10,DW11,DW12,DW13,DW14,DW15,DW16,DW17,DW18,DW19,DW20,DW21,DW22,B31)
 sl=list(s10);sr=list(s10);EL={9:s10[4],8:s10[5],7:s10[6],6:s10[7]};ER=dict(EL);T1L={};T1R={}
 for idx in range(14):
  r=10+idx
  T1L[r]=(sl[7]+S1(sl[4])+CH(sl[4],sl[5],sl[6])+K47[r]+wl[idx])&M;T1R[r]=(sr[7]+S1(sr[4])+CH(sr[4],sr[5],sr[6])+K47[r]+((wl[idx]+dw[idx])&M))&M
  sl=list(stp(sl,wl[idx],r));sr=list(stp(sr,(wl[idx]+dw[idx])&M,r));EL[r]=sl[4];ER[r]=sr[4]
 ok=1
 for r,dm,dt in((18,DW18,DW10),(17,DW17,0),(16,DW16,0),(15,DW15,0)):
  if ((((T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K47[r])-dm-T1R[r-4])-((T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K47[r])-T1L[r-4]))&M)!=dt: ok=0
 for r,dm,tg in((14,DW14,(T1R[10]-T1L[10])&M),(13,0,DW13),(12,0,DW12),(11,0,DW11)):
  if (((T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K47[r])-(T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K47[r])-dm)&M)!=tg: ok=0
 return ok
def dfs_w21(c16L,c16R,c12L,c12R,c15L,c15R,ne18L,ne18R,aaL,axL,aaR,axR,ngL,ngR,e17L,e17R,a13L,a13R,bd):
 u20s=u19s=hits=0;h17=[];stk=[(0,W20B,W19B,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0)];v20g=V20.get;v19g=V19.get
 while stk:
  b,w20,w19,b16L,b16R,b12L,b12R,b15L0,b15L1,b15R0,b15R1,cAL0,cAL1,cAR0,cAR1,uc0,uc1,uc2=stk.pop()
  if b==17: h17.append((w20,w19))
  if b==32: hits+=1;continue
  v20=v20g(b,0);v19=v19g(b,0)
  c16Lb=(c16L>>b)&1;c16Rb=(c16R>>b)&1;c12Lb=(c12L>>b)&1;c12Rb=(c12R>>b)&1;ne18Lb=(ne18L>>b)&1;ne18Rb=(ne18R>>b)&1
  aaLb=(aaL>>b)&1;axLb=(axL>>b)&1;aaRb=(aaR>>b)&1;axRb=(axR>>b)&1;c15Lb=(c15L>>b)&1;c15Rb=(c15R>>b)&1;ngLb=(ngL>>b)&1;ngRb=(ngR>>b)&1
  e17Lb=(e17L>>b)&1;e17Rb=(e17R>>b)&1;a13Lb=(a13L>>b)&1;a13Rb=(a13R>>b)&1;bdb=(bd>>b)&1
  w20l=(w20,w20^v20) if v20 else (w20,);w19l=(w19,w19^v19) if v19 else (w19,)
  for nw20 in w20l:
   u20s+=1;u20=(nw20>>b)&1
   e16L=c16Lb^u20^b16L;nb16L=((1-c16Lb)&(u20|b16L))|(u20&b16L);e16R=c16Rb^u20^b16R;nb16R=((1-c16Rb)&(u20|b16R))|(u20&b16R)
   a12L=c12Lb^u20^b12L;nb12L=((1-c12Lb)&(u20|b12L))|(u20&b12L);a12R=c12Rb^u20^b12R;nb12R=((1-c12Rb)&(u20|b12R))|(u20&b12R)
   mL=ne18Lb&e16L;mR=ne18Rb&e16R;m15L=aaLb^(axLb&a12L);m15R=aaRb^(axRb&a12R)
   for nw19 in w19l:
    u19s+=1;u19=(nw19>>b)&1
    t=mL^u19;s0_=t^b15L0;c0_=(mL&u19)|(t&b15L0);e15L=c15Lb^s0_;bl=(1-c15Lb)&s0_;t=c0_^b15L1;nb15L0=t^bl;nb15L1=(c0_&b15L1)|(t&bl)
    t=mR^u19;s0_=t^b15R0;c0_=(mR&u19)|(t&b15R0);e15R=c15Rb^s0_;bl=(1-c15Rb)&s0_;t=c0_^b15R1;nb15R0=t^bl;nb15R1=(c0_&b15R1)|(t&bl)
    t=e15L^m15L;s0_=t^ngLb;c0_=(e15L&m15L)|(t&ngLb);a11L=s0_^cAL0;c1_=s0_&cAL0;t=c0_^c1_;ncAL0=t^cAL1;ncAL1=(c0_&c1_)|(t&cAL1)
    t=e15R^m15R;s0_=t^ngRb;c0_=(e15R&m15R)|(t&ngRb);a11R=s0_^cAR0;c1_=s0_&cAR0;t=c0_^c1_;ncAR0=t^cAR1;ncAR1=(c0_&c1_)|(t&cAR1)
    chL=e15L^(e17Lb&(e16L^e15L));chR=e15R^(e17Rb&(e16R^e15R));mjL=(a13Lb&a12L)^((a13Lb^a12L)&a11L);mjR=(a13Rb&a12R)^((a13Rb^a12R)&a11R)
    t1=bdb^chL;p0=t1^mjR;q0=(bdb&chL)|(t1&mjR);t2=chR^mjL;p1=t2^uc0;q1=(1-(chR|mjL))|(t2&uc0)
    if p0!=p1: continue
    r0=p0&p1;t3=q0^q1;u0_=t3^r0;v0_=(q0&q1)|(t3&r0);nuc0=u0_^uc1;v1_=u0_&uc1;t4=v0_^v1_;nuc1=t4^uc2;nuc2=(v0_&v1_)|(t4&uc2)
    stk.append((b+1,nw20,nw19,nb16L,nb16R,nb12L,nb12R,nb15L0,nb15L1,nb15R0,nb15R1,ncAL0,ncAL1,ncAR0,ncAR1,nuc0,nuc1,nuc2))
 return u20s,u19s,hits,h17
def _eval_trial(sb,ti):
 raw=hashlib.shake_256(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()).digest(256)
 u0,u1,u2,u3,u4,u5=struct.unpack_from("<6I",raw,0)
 A22=(u0&(~(CXA|CM0)&M))|(CXA|CV0);db=u1&(~MA22&M);AL21=db|A122;AR21=db|A222
 gb=u2&(~(ME23|CM2)&M);EL22=gb|E123|CV2;ER22=gb|E223|CV2;hb=u3&(~ME22&M);EL21=hb|ME22;ER21=hb
 ER20=u4|CM4;EL20=(ER20+DE21)&M;AL20=u5;AR20=AL20^B31
 a23s=(A23-S0(A22))&M;T23L=(a23s-MAJ(A22,AL21,AL20))&M;T23R=(a23s-MAJ(A22,AR21,AR20))&M
 AL19=(E23-T23L)&M;AR19=(E23-T23R)&M;EL19=(T23L-S1(EL22)-CH(EL22,EL21,EL20)-KW23L)&M;ER19=(T23R-S1(ER22)-CH(ER22,ER21,ER20)-KW23R)&M
 T22L=(A22-S0(AL21)-MAJ(AL21,AL20,AL19))&M;T22R=(A22-S0(AR21)-MAJ(AR21,AR20,AR19))&M
 AL18=(EL22-T22L)&M;AR18=(ER22-T22R)&M;EL18=(T22L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(AL21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(AR21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;cEL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-K47[21])&M;cER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-K21R)&M
 T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 EL16cL=(T20L-S1(EL19)-(EL19&EL18)-K47[20])&M;EL16cR=(T20R-S1(ER19)-(ER19&ER18)-K20R)&M;ne19L=(~EL19)&M;ne19R=(~ER19)&M
 T19cL=(T19L-S1(EL18)-K47[19])&M;T19cR=(T19R-S1(ER18)-K19R)&M;ne18L=(~EL18)&M;ne18R=(~ER18)&M
 T16cL=(AL16-S0(AL15)-(AL15&AL14))&M;T16cR=(AR16-S0(AR15)-(AR15&AR14))&M;a1514L=AL15^AL14;a1514R=AR15^AR14
 ngL=(S0(AL14)-AL15)&M;ngR=(S0(AR14)-AR15)&M;rhsC=(T18R-T18L-DW18-DW10-(AR14-AL14))&M
 nw=2048 if ti==0 else 8;u20_tot=u19_tot=h19_tot=h19_lo17=h18_lo4=h18_lo8=0
 for k in range(nw):
  w21=F21[k if ti==0 else ((ti*8+k)&2047)]
  EL17=(cEL17-w21)&M;ER17=(cER17-w21)&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
  c16L=(EL16cL-(ne19L&EL17))&M;c16R=(EL16cR-(ne19R&ER17))&M
  c12L=(c16L-(T16cL-(a1514L&AL13)))&M;c12R=(c16R-(T16cR-(a1514R&AR13)))&M
  c15L=(T19cL-(EL18&EL17))&M;c15R=(T19cR-(ER18&ER17))&M
  bd=(rhsC+(S1(EL17)-S1(ER17))+(S0(AR13)-S0(AL13)))&M
  a,b,h,h17=dfs_w21(c16L,c16R,c12L,c12R,c15L,c15R,ne18L,ne18R,AL14&AL13,AL14^AL13,AR14&AR13,AR14^AR13,ngL,ngR,EL17,ER17,AL13,AR13,bd)
  u20_tot+=a;u19_tot+=b;h19_tot+=h;h19_lo17+=len(h17)
  if h17:
   t18sL=(T18L-S1(EL17)-K47[18]-W18)&M;t18sR=(T18R-S1(ER17)-K47[18]-W18R)&M;a15sL=(AL15-S0(AL14))&M;a15sR=(AR15-S0(AR14))&M;a14sL=(AL14-S0(AL13))&M;a14sR=(AR14-S0(AR13))&M
   for w20,w19 in h17:
    EL16=(c16L-w20)&M;ER16=(c16R-w20)&M;AL12=(c12L-w20)&M;AR12=(c12R-w20)&M
    EL15=(c15L-(ne18L&EL16)-w19)&M;ER15=(c15R-(ne18R&ER16)-w19)&M
    AL11=(EL15-((a15sL-MAJ(AL14,AL13,AL12))&M))&M;AR11=(ER15-((a15sR-MAJ(AR14,AR13,AR12))&M))&M
    EL14=(t18sL-CH(EL17,EL16,EL15))&M;ER14=(t18sR-CH(ER17,ER16,ER15))&M
    AL10=(EL14-((a14sL-MAJ(AL13,AL12,AL11))&M))&M;AR10=(ER14-((a14sR-MAJ(AR13,AR12,AR11))&M))&M
    T13L=(AL13-S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MAJ(AR12,AR11,AR10))&M
    CE13L=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-K47[17])&M;CE13R=(T17R-S1(ER16)-CH(ER16,ER15,ER14)-K47[17])&M
    r18=((CE13R-DW17-T13R)-(CE13L-T13L))&M
    if (r18&15)==0: h18_lo4+=1
    if (r18&255)==0: h18_lo8+=1
 trp=int(u20_tot>B_DET_U20 or u19_tot>B_DET_U19 or h19_tot>B_DET_EQ19)
 trp18=int(h18_lo4>=P1_CAP_EQ18 or h18_lo8>=P1_CAP_EQ17)
 m_tr=m_dr=0
 for ci in range(4):
  cv=struct.unpack_from("<8I",raw,32+ci*32);ct0=(cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+K47[0])&M
  ca0=(ct0+S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;ce0=(cv[3]+ct0)&M;cr=cv[6]
  for l in range(64):
   w0p=l<<26;m_dr+=1;a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
   m_tr+=is_k32((cr+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])-w0p)&M)
 return{"w21_dfs_calls":nw,"leaves_covered":nw*524288,"u20_steps":u20_tot,"u19_steps":u19_tot,"eq19_hits":h19_tot,"eq19_lo17_hits":h19_lo17,"eq18_lo4_hits":h18_lo4,"eq18_lo8_hits":h18_lo8,"mitm_draws":m_dr,"mitm_k32_trigs":m_tr,"eq8_kat_ok":_chk8(struct.unpack_from("<8I",raw,32)),"trips_det":trp,"trips_eq18":trp18,"complete":int(nw>0 and m_dr==256)}
def main():
 t0=time.perf_counter();out=[]
 for tr in json.load(sys.stdin).get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r47_v2_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
