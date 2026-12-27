import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000;EID=b"r47-p10-v1-h8-h10-census";NOUT=16
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW23=0x00000040;RW22=0xEA6D586F;RW20=0xB2DE7693
DW22=0xEEFFE000;DW21=0x09FE0000;DW20=0x812C3E80;DW19=0x1EED0FBE;DW18=0xB48FDFE5;DW17=0xCBF44658;DW16=0xC00283C1;DW15=0xD88FFA80;DW14=0x7BECA69D;DW13=0x6D1CB50E;DW12=0x7AEB262E;DW10=0xCADA62E5
W10W=0x40CCE525;W14W=0xA9915337;W15B=0xCC7216CD;W16C=0x44000944;W17B=0x391C2CCA;W18B=0x43EDB8CA;W19B=0x77359563;W21B=0x011B2504
MA22=0x22140240;A1_22=0x02000040;A2_22=0x20140200;ME23=0x00082200;E1_23=0x00000200;E2_23=0x00082000;ME22=E1_22=0x20040200;DE21=0x7FFFFE00
A23=(RCA+RW23)&M;E23=(RCE+RW23)&M;KW23L=(K47[23]+RW23)&M;KW23R=(K47[23]+RW23+B31)&M;KW22L=(K47[22]+RW22)&M;KW22R=(K47[22]+RW22+DW22)&M
KW20L=(K47[20]+RW20)&M;KW20R=(K47[20]+RW20+DW20)&M;K21R=(K47[21]+DW21)&M;K19R=(K47[19]+DW19)&M
B21=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080)
F21=[W21B]
for _bv in B21: F21+=[x^_bv for x in F21]
F21=tuple(F21);F19=(0x77359563,0x77359567,0x77359573,0x77359577)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(s,w,r):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+K47[r]+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def _check_planted_8eq(s10):
 wl=(W10W,0x8D479BA2,0x77F3C8B6,0x262CA6FB,W14W,W15B,W16C,W17B,W18B,W19B,RW20,W21B,RW22,RW23)
 dw=(DW10,0xA3086845,DW12,DW13,DW14,DW15,DW16,DW17,DW18,DW19,DW20,DW21,DW22,B31)
 sl=list(s10);sr=list(s10);AL={};AR={};EL={9:s10[4],8:s10[5],7:s10[6],6:s10[7]};ER=dict(EL);T1L={};T1R={}
 for idx in range(14):
  r=10+idx
  T1L[r]=(sl[7]+S1(sl[4])+CH(sl[4],sl[5],sl[6])+K47[r]+wl[idx])&M
  T1R[r]=(sr[7]+S1(sr[4])+CH(sr[4],sr[5],sr[6])+K47[r]+((wl[idx]+dw[idx])&M))&M
  sl=list(stp(sl,wl[idx],r));sr=list(stp(sr,(wl[idx]+dw[idx])&M,r))
  AL[r],AR[r],EL[r],ER[r]=sl[0],sr[0],sl[4],sr[4]
 ok=1
 for r,dw_m,dt_use in ((18,DW18,DW10),(17,DW17,0),(16,DW16,0),(15,DW15,0)):
  ceL=(T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K47[r])&M
  ceR=(T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K47[r])&M
  if (((ceR-dw_m-T1R[r-4])-(ceL-T1L[r-4]))&M)!=dt_use: ok=0
 for r,dw_m,tgt in ((14,DW14,(T1R[10]-T1L[10])&M),(13,0,DW13),(12,0,DW12),(11,0,0xA3086845)):
  ceL=(T1L[r]-S1(EL[r-1])-CH(EL[r-1],EL[r-2],EL[r-3])-K47[r])&M
  ceR=(T1R[r]-S1(ER[r-1])-CH(ER[r-1],ER[r-2],ER[r-3])-K47[r])&M
  if ((ceR-ceL-dw_m)&M)!=tgt: ok=0
 return ok
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NOUT*24+256)
 s_lo6=s_lo8=s_eq19=mx_lo8=trp=lv_tot=0
 for j in range(NOUT):
  u0,u1,u2,u3,u4,u5=struct.unpack_from("<6I",raw,j*24)
  A22=(u0&(~CXA&M))|RAPM;db=u1&(~MA22&M);AL21=db|A1_22;AR21=db|A2_22
  gb=u2&(~ME23&M);EL22=gb|E1_23;ER22=gb|E2_23;hb=u3&(~ME22&M);EL21=hb|E1_22;ER21=hb
  ER20=u4;EL20=(ER20+DE21)&M;AL20=u5;AR20=AL20^B31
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
  EL16cL=(T20L-S1(EL19)-(EL19&EL18)-KW20L)&M;EL16cR=(T20R-S1(ER19)-(ER19&ER18)-KW20R)&M;ne19L=(~EL19)&M;ne19R=(~ER19)&M
  T19cL=(T19L-S1(EL18)-K47[19])&M;T19cR=(T19R-S1(ER18)-K19R)&M
  T16cL=(AL16-S0(AL15)-(AL15&AL14))&M;T16cR=(AR16-S0(AR15)-(AR15&AR14))&M;a1514L=AL15^AL14;a1514R=AR15^AR14
  A15sL=(AL15-S0(AL14))&M;A15sR=(AR15-S0(AR14))&M;rhsC=(T18R-T18L-DW18-DW10-(AR14-AL14))&M
  o8=0
  for w21 in F21:
   EL17=(cEL17-w21)&M;ER17=(cER17-w21)&M;EL16=(EL16cL-(ne19L&EL17))&M;ER16=(EL16cR-(ne19R&ER17))&M
   cEL15=(T19cL-((EL18&EL17)^((~EL18&M)&EL16)))&M;cER15=(T19cR-((ER18&ER17)^((~ER18&M)&ER16)))&M
   AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;AL12=(EL16-(T16cL-(a1514L&AL13)))&M;AR12=(ER16-(T16cR-(a1514R&AR13)))&M
   cAL11=(cEL15-(A15sL-((AL14&(AL13|AL12))|(AL13&AL12))))&M;cAR11=(cER15-(A15sR-((AR14&(AR13|AR12))|(AR13&AR12))))&M
   ne17L=(~EL17)&M;ne17R=(~ER17)&M;a1312L=AL13^AL12;a1312R=AR13^AR12
   s1L=(((EL17>>6)|(EL17<<26))^((EL17>>11)|(EL17<<21))^((EL17>>25)|(EL17<<7)))&M
   s1R=(((ER17>>6)|(ER17<<26))^((ER17>>11)|(ER17<<21))^((ER17>>25)|(ER17<<7)))&M
   s0R=(((AR13>>2)|(AR13<<30))^((AR13>>13)|(AR13<<19))^((AR13>>22)|(AR13<<10)))&M
   s0L=(((AL13>>2)|(AL13<<30))^((AL13>>13)|(AL13<<19))^((AL13>>22)|(AL13<<10)))&M
   bd=(rhsC+(s1L-s1R)+(s0R-s0L)+((EL17&EL16)-(ER17&ER16))+((AR13&AR12)-(AL13&AL12)))&M
   for w19 in F19:
    lv_tot+=1;e15L=(cEL15-w19)&M;e15R=(cER15-w19)&M;a11L=(cAL11-w19)&M;a11R=(cAR11-w19)&M
    er=(bd+((ne17L&e15L)-(ne17R&e15R))+((a1312R&a11R)-(a1312L&a11L)))&M
    if (er&0x3F)==0:
     s_lo6+=1
     if (er&0xFF)==0:
      s_lo8+=1;o8+=1
      if er==0: s_eq19+=1
  if o8>mx_lo8: mx_lo8=o8
  if o8>256: trp+=1
 # Pure-REGEN live MITM R_16 hi-6b trigger sample (8 random CV_1 x 64 w0 = 512 draws -> E=8.0/trial) + planted 8-eq check!
 m_tr=0;m_dr=0
 for ci in range(8):
  cv=struct.unpack_from("<8I",raw,NOUT*24+ci*32)
  ct0=(cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+K47[0])&M
  ca0=(ct0+S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;ce0=(cv[3]+ct0)&M;cr=cv[6]
  for w0 in range(64):
   m_dr+=1;a0=(ca0+w0)&M;e0=(ce0+w0)&M
   r16=(cr+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])-w0)&M
   if (r16>>26)==0: m_tr+=1
 eq8_ok=_check_planted_8eq(struct.unpack_from("<8I",raw,NOUT*24))
 return {"n_outers":lv_tot//256,"leaves_eval":lv_tot,"sum_lo6":s_lo6,"sum_lo8":s_lo8,"sum_eq19":s_eq19,"max_lo8":mx_lo8,"mitm_draws":m_dr,"mitm_hi6_trigs":m_tr,"eq8_kat_ok":eq8_ok,"trips_outer":trp,"complete":int(lv_tot==NOUT*256)}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r47_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
