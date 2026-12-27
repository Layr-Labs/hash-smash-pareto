import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;EID=b"r47-p10-v4-h4-eq19-live"
RCA=0x000d0000;RCE=0x00050000;CXA=0xa2140240
CG_MU0=0x58a91495;CG_VU0=0x50890494;CG_MU2=0x50a11494;CG_VU2=0x40810494;CG_MU4=0x40000200
RW23=0xab504340;RW22=0x51c124be
DW22=0xeeffe000;DW21=0x09fe0000;DW20=0x7ed3be80;DW19=0x003c0000;DW18=0xffd7b80f;DW10=0x219f5b4a
MA22=0x22140240;A1_22=0x02000040;A2_22=0x20140200;ME23=0x00082200;E1_23=0x00000200;E2_23=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
K23=0x76f988da;K22=0x5cb0a9dc;K21=0x4a7484aa;K20=0x2de92c6f;K19=0x240ca1cc
A23=(RCA+RW23)&M;E23=(RCE+RW23)&M;KW23L=(K23+RW23)&M;KW23R=(K23+RW23+B)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+DW22)&M
K21R=(K21+DW21)&M;K20R=(K20+DW20)&M;K19R=(K19+DW19)&M
B21S=(0x0040002a,0x00000040,0x01000080,0x20000100,0x00084400)
F21=[0x0fa2c028]
for _bv in B21S: F21+=[x^_bv for x in F21]
F21=tuple(F21)
F20=(0x26e04e14,0x26e04e14^0x00000005,0x26e04e14^0x00000002,0x26e04e14^0x00000005^0x00000002)
F19=(0x14000780,0x14000780^0x00020441)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _outer_eval(u,is_prod,q_raw):
 u0,u1,u2,u3,u4,u5=u
 A22=(u0&(~(CXA|CG_MU0)&M))|(CXA|CG_VU0);db=u1&(~MA22&M);AL21=db|A1_22;AR21=db|A2_22
 gb=u2&(~(ME23|CG_MU2)&M);EL22=gb|E1_23|CG_VU2;ER22=gb|E2_23|CG_VU2;hb=u3&(~ME22&M);EL21=hb|ME22;ER21=hb
 ER20=u4|CG_MU4;EL20=(ER20+DE21)&M;AL20=u5;AR20=AL20^B
 a23s=(A23-S0(A22))&M;T23L=(a23s-MAJ(A22,AL21,AL20))&M;T23R=(a23s-MAJ(A22,AR21,AR20))&M
 AL19=(E23-T23L)&M;AR19=(E23-T23R)&M;EL19=(T23L-S1(EL22)-CH(EL22,EL21,EL20)-KW23L)&M;ER19=(T23R-S1(ER22)-CH(ER22,ER21,ER20)-KW23R)&M
 T22L=(A22-S0(AL21)-MAJ(AL21,AL20,AL19))&M;T22R=(A22-S0(AR21)-MAJ(AR21,AR20,AR19))&M
 AL18=(EL22-T22L)&M;AR18=(ER22-T22R)&M;EL18=(T22L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(AL21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(AR21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M
 cEL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-K21)&M;cER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-K21R)&M
 T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 EL16cL=(T20L-S1(EL19)-(EL19&EL18)-K20)&M;EL16cR=(T20R-S1(ER19)-(ER19&ER18)-K20R)&M
 ne19L=(~EL19)&M;ne19R=(~ER19)&M;T19cL=(T19L-S1(EL18)-K19)&M;T19cR=(T19R-S1(ER18)-K19R)&M
 ne18L=(~EL18)&M;ne18R=(~ER18)&M
 T16cL=(AL16-S0(AL15)-(AL15&AL14))&M;T16cR=(AR16-S0(AR15)-(AR15&AR14))&M;a1514L=AL15^AL14;a1514R=AR15^AR14
 ngL=(S0(AL14)-AL15)&M;ngR=(S0(AR14)-AR15)&M;rhsC=(T18R-T18L-DW18-DW10-(AR14-AL14))&M
 if not is_prod:
  cEL17,cER17,EL16cL,EL16cR,T19cL,T19cR,T17L,T17R,rhsC=q_raw
 c6=c8=bf=0
 if ((EL20-ER20)&M)!=DE21 or (AL20^AR20)!=B: bf+=1
 for w21 in F21:
  EL17=(cEL17-w21)&M;ER17=(cER17-w21)&M
  AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
  T16L=(T16cL-(a1514L&AL13))&M;T16R=(T16cR-(a1514R&AR13))&M
  c16L=(EL16cL-(ne19L&EL17))&M;c16R=(EL16cR-(ne19R&ER17))&M
  c12L=(c16L-T16L)&M;c12R=(c16R-T16R)&M
  c15L=(T19cL-(EL18&EL17))&M;c15R=(T19cR-(ER18&ER17))&M
  aaL=AL14&AL13;axL=AL14^AL13;aaR=AR14&AR13;axR=AR14^AR13
  s1L=(((EL17>>6)|(EL17<<26))^((EL17>>11)|(EL17<<21))^((EL17>>25)|(EL17<<7)))&M
  s1R=(((ER17>>6)|(ER17<<26))^((ER17>>11)|(ER17<<21))^((ER17>>25)|(ER17<<7)))&M
  s0R=(((AR13>>2)|(AR13<<30))^((AR13>>13)|(AR13<<19))^((AR13>>22)|(AR13<<10)))&M
  s0L=(((AL13>>2)|(AL13<<30))^((AL13>>13)|(AL13<<19))^((AL13>>22)|(AL13<<10)))&M
  bd=(rhsC+(s1L-s1R)+(s0R-s0L))&M
  for w20 in F20:
   e16L=(c16L-w20)&M;e16R=(c16R-w20)&M;a12L=(c12L-w20)&M;a12R=(c12R-w20)&M
   cL=(c15L-(ne18L&e16L))&M;cR=(c15R-(ne18R&e16R))&M
   m15L=(aaL^(axL&a12L))&M;m15R=(aaR^(axR&a12R))&M
   for w19 in F19:
    e15L=(cL-w19)&M;e15R=(cR-w19)&M
    a11L=(e15L+m15L+ngL)&M;a11R=(e15R+m15R+ngR)&M
    er=(bd+((EL17&e16L)^((~EL17&M)&e15L))-((ER17&e16R)^((~ER17&M)&e15R))+((AR13&(a12R|a11R))|(a12R&a11R))-((AL13&(a12L|a11L))|(a12L&a11L)))&M
    if (er&0x3f)==0:
     c6+=1
     if (er&0xff)==0: c8+=1
 return c6,c8,bf
def _delta_lcb99(p_cnt,q_cnt,n_l):
 if p_cnt<=0 or q_cnt<=0: return 0.0,0.0
 pp=p_cnt/float(n_l);pq=q_cnt/float(n_l);rho=pp/pq
 se2=((1.0-pp)/(pp*n_l))+((1.0-pq)/(pq*n_l))
 return rho,rho*math.exp(-2.326347874*math.sqrt(se2))
def _eval_trial(sb,ti):
 no=256 if ti==0 else 16;nl=no*256
 rtp=hashlib.sha256(sb+EID+b"prod"+struct.pack(">Q",ti)).digest()
 rtq=hashlib.sha256(sb+EID+b"qarm"+struct.pack(">Q",ti)).digest()
 rp=hashlib.shake_256(rtp).digest(no*24+32);rq=hashlib.shake_256(rtq).digest(no*60+32)
 p6=p8=q6=q8=bf=0
 for j in range(no):
  up=struct.unpack_from("<6I",rp,j*24);a,b,e=_outer_eval(up,True,None);p6+=a;p8+=b;bf+=e
  uq=struct.unpack_from("<15I",rq,j*60);c,d,e2=_outer_eval(uq[:6],False,uq[6:]);q6+=c;q8+=d;bf+=e2
 r6,l6=_delta_lcb99(p6,q6,nl);r8,l8=_delta_lcb99(p8,q8,nl)
 return {"n_outers_arm":no,"n_leaves_arm":nl,"prod_lo6":p6,"q_lo6":q6,"rho_lo6":round(r6,5),"lcb99_lo6":round(l6,5),
         "prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(r8,5),"lcb99_lo8":round(l8,5),"n_bridge_fail":bf,"complete":int(no>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(sb,ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_v4_h4_eq19_live] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
