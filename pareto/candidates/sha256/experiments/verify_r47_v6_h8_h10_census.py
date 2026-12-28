import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000;EID=b"r47-p10-v6-h8-h10-census"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x000d0000;RCE=0x00050000;CXA=0xa2140240;CM0=0x58a91495;CV0=0x50890494;CM2=0x50a11494;CV2=0x40810494;CM4=0x40000200
RW23=0xab504340;RW22=0x51c124be;MA22=0x22140240;A122=0x02000040;A222=0x20140200;ME23=0x00082200;E123=0x00000200;E223=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
DW22=0xeeffe000;DW21=0x09fe0000;DW20=0x7ed3be80;DW19=0x003c0000;DW18=0xffd7b80f;DW17=0x1403ba58;DW16=0x3ffb86c1;DW15=0x95cf6450;DW14=0x89fe00e9;DW13=0x51d60065;DW12=0xd299ee91;DW11=0xccf12ae3;DW10=0x219f5b4a
W10=0x280452db;W11=0x701f973f;W12=0x5094126f;W13=0x325c2418;W14=0x06f39d52;W15=0xfcd45c93;W16=0xc8d10089;W17=0x5a05b4b4;W18=0x88d1e6d1;W19B=0x14000780;W20B=0x26e04e14;W21B=0x0fa2c028
A23=(RCA+RW23)&M;E23=(RCE+RW23)&M;KW23L=(K47[23]+RW23)&M;KW23R=(K47[23]+RW23+B31)&M;KW22L=(K47[22]+RW22)&M;KW22R=(K47[22]+RW22+DW22)&M
K21R=(K47[21]+DW21)&M;K20R=(K47[20]+DW20)&M;K19R=(K47[19]+DW19)&M
B21=(0x0040002a,0x00000040,0x01000080,0x20000100,0x00084400,0x00001000,0x00002000,0x00810000,0x08040000,0x00100000,0x80000000)
F21=[W21B]
for _bv in B21: F21+=[x^_bv for x in F21]
F21=tuple(F21)
V20={0:0x00000005,1:0x00000002,3:0x00000008,5:0x44020020,6:0x80000440,8:0xa8000100,13:0x00002000,15:0x00008000,19:0x00080000,28:0x10000000}
V19={0:0x00020441,1:0x00402002,2:0x2a804114,3:0x01000088,5:0x00000220,11:0x00000800,12:0x00001000,15:0x54008000,16:0x80010000}
P1_OUT_BDET_EQ19=1073741824
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(s,w,r):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+K47[r]+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def _k1562():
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
 p8=tuple(bin(x).count("1")&1 for x in range(256))
 same=[i for i in range(10,31) if i!=fc and ((vk>>i)&1)==0];diff=[i for i in range(10,31) if i!=fc and ((vk>>i)&1)==1]
 pos=list(range(11,32))
 vecs=[0]+[(M^((1<<p1)-1))&M for p1 in pos]+[(((1<<p2)-1)^((1<<p1)-1))&M for i,p1 in enumerate(pos) for p2 in pos[i+1:]]+[(((1<<p2)-1)^((1<<p1)-1)^(M^((1<<p3)-1)))&M for i,p1 in enumerate(pos) for j,p2 in enumerate(pos[i+1:],i+1) for p3 in pos[j+1:]]
 cjb=[[],[]]
 for b in vecs:
  cb=lut[0][b&255]^lut[1][(b>>8)&255]^lut[2][(b>>16)&255]^lut[3][b>>24];x=b&pm;ms1=0
  for i in same:
   bi=(b>>i)&1;bn=(b>>(i+1))&1;ci=(cb>>i)&1
   if bi==0 and bn==0: ms1|=1<<((0 if ci==0 else 31)+i)
   elif bi==0 and bn==1: ms1|=1<<((124 if ci==0 else 155)+i)
   elif bi==1 and bn==1: ms1|=1<<((93 if ci==0 else 62)+i)
   else: ms1|=1<<((217 if ci==0 else 186)+i)
  for i in diff+[fc]:
   bi=(b>>i)&1;bn=(b>>(i+1))&1
   if bi==0 and bn==1: ms1|=1<<(280+i)
   elif bi==1 and bn==0: ms1|=1<<(248+i)
  cjb[p8[x&255]^p8[(x>>8)&255]^p8[(x>>16)&255]^p8[x>>24]].append((ms1,cb,s0(cb)))
 return vk,pm,tuple(lut),p8,(tuple(cjb[0]),tuple(cjb[1]))
VK,PM,MLUT,P8,CJB=_k1562()
M31=(1<<31)-1
def eval_k1562_s2v(rv):
 m0,m1,m2,m3=MLUT;wb=m0[rv&255]^m1[(rv>>8)&255]^m2[(rv>>16)&255]^m3[rv>>24];x=rv&PM
 pb=P8[x&255]^P8[(x>>8)&255]^P8[(x>>16)&255]^P8[x>>24]
 p0=wb&rv;p1=(~wb&M)&rv;q0=wb&(~rv&M);q1=(~wb&M)&(~rv&M)
 lm=(p0&M31)|((p1&M31)<<31)|((q0&M31)<<62)|((q1&M31)<<93)|(((~p0)&M31)<<124)|(((~p1)&M31)<<155)|(((~q0)&M31)<<186)|(((~q1)&M31)<<217)|(rv<<248)|(((~rv)&M)<<280)
 s2v=0;kh=0;sb=None
 for ms1,c,sc in CJB[pb]:
  if (lm&ms1)==0:
   s2v+=1
   if kh==0:
    if sb is None: sb=s0(wb)
    w=wb^c;sw=sb^sc
    if ((sw-w)&M)==rv or (((sw^VK)-(w^VK))&M)==rv: kh=1
 return s2v,kh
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
 u20s=u19s=xs=hits=0;stk=[(0,W20B,W19B,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0)];v20g=V20.get;v19g=V19.get
 while stk:
  b,w20,w19,b16L,b16R,b12L,b12R,b15L0,b15L1,b15R0,b15R1,cAL0,cAL1,cAR0,cAR1,uc0,uc1,uc2=stk.pop()
  if b==32: hits+=1;continue
  v20=v20g(b,0);v19=v19g(b,0)
  c16Lb=(c16L>>b)&1;c16Rb=(c16R>>b)&1;c12Lb=(c12L>>b)&1;c12Rb=(c12R>>b)&1;ne18Lb=(ne18L>>b)&1;ne18Rb=(ne18R>>b)&1
  aaLb=(aaL>>b)&1;axLb=(axL>>b)&1;aaRb=(aaR>>b)&1;axRb=(axR>>b)&1;c15Lb=(c15L>>b)&1;c15Rb=(c15R>>b)&1;ngLb=(ngL>>b)&1;ngRb=(ngR>>b)&1
  e17Lb=(e17L>>b)&1;e17Rb=(e17R>>b)&1;a13Lb=(a13L>>b)&1;a13Rb=(a13R>>b)&1;bdb=(bd>>b)&1
  w20l=((0,w20),(1,w20^v20)) if v20 else ((0,w20),);n19=2 if v19 else 1;b19_0=(w19>>b)&1
  for fx20,nw20 in w20l:
   if fx20: xs+=1
   u20s+=1;u20=(nw20>>b)&1
   e16L=c16Lb^u20^b16L;nb16L=((1-c16Lb)&(u20|b16L))|(u20&b16L);e16R=c16Rb^u20^b16R;nb16R=((1-c16Rb)&(u20|b16R))|(u20&b16R)
   a12L=c12Lb^u20^b12L;nb12L=((1-c12Lb)&(u20|b12L))|(u20&b12L);a12R=c12Rb^u20^b12R;nb12R=((1-c12Rb)&(u20|b12R))|(u20&b12R)
   mL=ne18Lb&e16L;mR=ne18Rb&e16R;m15L=aaLb^(axLb&a12L);m15R=aaRb^(axRb&a12R)
   for i19 in range(n19):
    u19s+=1;u19=b19_0^i19
    t=mL^u19;s0_=t^b15L0;c0_=(mL&u19)|(t&b15L0);e15L=c15Lb^s0_;bl=(1-c15Lb)&s0_;t=c0_^b15L1;nb15L0=t^bl;nb15L1=(c0_&b15L1)|(t&bl)
    t=mR^u19;s0_=t^b15R0;c0_=(mR&u19)|(t&b15R0);e15R=c15Rb^s0_;bl=(1-c15Rb)&s0_;t=c0_^b15R1;nb15R0=t^bl;nb15R1=(c0_&b15R1)|(t&bl)
    t=e15L^m15L;s0_=t^ngLb;c0_=(e15L&m15L)|(t&ngLb);a11L=s0_^cAL0;c1_=s0_&cAL0;t=c0_^c1_;ncAL0=t^cAL1;ncAL1=(c0_&c1_)|(t&cAL1)
    t=e15R^m15R;s0_=t^ngRb;c0_=(e15R&m15R)|(t&ngRb);a11R=s0_^cAR0;c1_=s0_&cAR0;t=c0_^c1_;ncAR0=t^cAR1;ncAR1=(c0_&c1_)|(t&cAR1)
    chL=e15L^(e17Lb&(e16L^e15L));chR=e15R^(e17Rb&(e16R^e15R));mjL=(a13Lb&a12L)^((a13Lb^a12L)&a11L);mjR=(a13Rb&a12R)^((a13Rb^a12R)&a11R)
    t1=bdb^chL;p0=t1^mjR;q0=(bdb&chL)|(t1&mjR);t2=chR^mjL;p1=t2^uc0;q1=(1-(chR|mjL))|(t2&uc0)
    if p0!=p1: continue
    if i19: xs+=1
    r0=p0&p1;t3=q0^q1;u0_=t3^r0;v0_=(q0&q1)|(t3&r0);nuc0=u0_^uc1;v1_=u0_&uc1;t4=v0_^v1_;nuc1=t4^uc2;nuc2=(v0_&v1_)|(t4&uc2)
    stk.append((b+1,nw20,w19^v19 if i19 else w19,nb16L,nb16R,nb12L,nb12R,nb15L0,nb15L1,nb15R0,nb15R1,ncAL0,ncAL1,ncAR0,ncAR1,nuc0,nuc1,nuc2))
 return u20s,u19s,xs,hits
def _eval_trial(sb,ti):
 raw=hashlib.shake_256(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()).digest(512)
 u0,u1,u2,u3,u4,u5=struct.unpack_from("<6I",raw,0)
 A22=(u0&(~(CXA|CM0)&M))|(CXA|CV0);db=u1&(~MA22&M);gb=u2&(~(ME23|CM2)&M);hb=u3&(~ME22&M);ER20=u4|CM4
 AL=[0]*24;AR=[0]*24;EL=[0]*24;ER=[0]*24;TL=[0]*24;TR=[0]*24
 AL[23]=AR[23]=A23;AL[22]=AR[22]=A22;AL[21]=db|A122;AR[21]=db|A222;AL[20]=u5;AR[20]=u5^B31
 EL[23]=ER[23]=E23;EL[22]=gb|E123|CV2;ER[22]=gb|E223|CV2;EL[21]=hb|ME22;ER[21]=hb;EL[20]=(ER20+DE21)&M;ER[20]=ER20
 for r in range(23,16,-1):
  TL[r]=(AL[r]-S0(AL[r-1])-MAJ(AL[r-1],AL[r-2],AL[r-3]))&M;TR[r]=(AR[r]-S0(AR[r-1])-MAJ(AR[r-1],AR[r-2],AR[r-3]))&M
  if r>=18: AL[r-4]=(EL[r]-TL[r])&M;AR[r-4]=(ER[r]-TR[r])&M
  if r==23: EL[19]=(TL[23]-S1(EL[22])-CH(EL[22],EL[21],EL[20])-KW23L)&M;ER[19]=(TR[23]-S1(ER[22])-CH(ER[22],ER[21],ER[20])-KW23R)&M
  elif r==22: EL[18]=(TL[22]-S1(EL[21])-CH(EL[21],EL[20],EL[19])-KW22L)&M;ER[18]=(TR[22]-S1(ER[21])-CH(ER[21],ER[20],ER[19])-KW22R)&M
 cEL17=(TL[21]-S1(EL[20])-CH(EL[20],EL[19],EL[18])-K47[21])&M;cER17=(TR[21]-S1(ER[20])-CH(ER[20],ER[19],ER[18])-K21R)&M
 EL16cL=(TL[20]-S1(EL[19])-(EL[19]&EL[18])-K47[20])&M;EL16cR=(TR[20]-S1(ER[19])-(ER[19]&ER[18])-K20R)&M;ne19L=(~EL[19])&M;ne19R=(~ER[19])&M
 T19cL=(TL[19]-S1(EL[18])-K47[19])&M;T19cR=(TR[19]-S1(ER[18])-K19R)&M;ne18L=(~EL[18])&M;ne18R=(~ER[18])&M
 T16cL=(AL[16]-S0(AL[15])-(AL[15]&AL[14]))&M;T16cR=(AR[16]-S0(AR[15])-(AR[15]&AR[14]))&M;a1514L=AL[15]^AL[14];a1514R=AR[15]^AR[14]
 ngL=(S0(AL[14])-AL[15])&M;ngR=(S0(AR[14])-AR[15])&M;rhsC=(TR[18]-TL[18]-DW18-DW10-(AR[14]-AL[14]))&M
 nw=2048 if ti==0 else 8;u20_tot=u19_tot=x_tot=h19_tot=0
 for k in range(nw):
  w21=F21[k if ti==0 else ((ti*8+k)&2047)]
  EL17=(cEL17-w21)&M;ER17=(cER17-w21)&M;AL13=(EL17-TL[17])&M;AR13=(ER17-TR[17])&M
  c16L=(EL16cL-(ne19L&EL17))&M;c16R=(EL16cR-(ne19R&ER17))&M
  c12L=(c16L-(T16cL-(a1514L&AL13)))&M;c12R=(c16R-(T16cR-(a1514R&AR13)))&M
  c15L=(T19cL-(EL[18]&EL17))&M;c15R=(T19cR-(ER[18]&ER17))&M
  bd=(rhsC+(S1(EL17)-S1(ER17))+(S0(AR13)-S0(AL13)))&M
  a,b,x,h=dfs_w21(c16L,c16R,c12L,c12R,c15L,c15R,ne18L,ne18R,AL[14]&AL13,AL[14]^AL13,AR[14]&AR13,AR[14]^AR13,ngL,ngR,EL17,ER17,AL13,AR13,bd)
  u20_tot+=a;u19_tot+=b;x_tot+=x;h19_tot+=h
 trp=int(h19_tot>P1_OUT_BDET_EQ19)
 m_s2v=m_k1562=m_lo10=0
 for j in range(64):
  rv=(struct.unpack_from("<I",raw,64+j*4)[0]&((~1023)&M))&M
  s2v,kh=eval_k1562_s2v(rv);m_lo10+=1;m_s2v+=s2v;m_k1562+=kh
 return{"w21_dfs_calls":nw,"leaves_covered":nw*524288,"u20_steps":u20_tot,"u19_steps":u19_tot,"xor_steps":x_tot,"eq19_hits":h19_tot,"lo10_samples":m_lo10,"mitm_s2v_trigs":m_s2v,"mitm_k1562_trigs":m_k1562,"eq8_kat_ok":_chk8(struct.unpack_from("<8I",raw,32)),"trips_det":trp,"complete":int(nw>0 and m_lo10==64)}
def main():
 t0=time.perf_counter();out=[]
 for tr in json.load(sys.stdin).get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
if __name__=="__main__": main()
