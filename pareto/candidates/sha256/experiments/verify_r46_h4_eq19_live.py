import hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;EID=b"r46-p10-h4-eq19-live-v1"
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW19=0x0A7441E5
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW10=0x54F956D5
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=E1_21=0x20040200;DE20=0x7FFFFE00
K22=0x5CB0A9DC;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M;K20R=(K20+DW20)&M
F20_BASE=0x16659A9B;F20_BAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000)
C17_S1=7471.0;C17_S2=32325.0;C17_N=400000000.0
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
# 64-lane SIMD over ALL 64 exact affine words of F_20_joint (33-bit lanes, 1 guard bit per lane!)
_F20W=[F20_BASE]
for _bv in F20_BAS: _F20W+=[_x^_bv for _x in _F20W]
_R64=((1<<(33*64))-1)//((1<<33)-1);_M64=_R64*M;_B32=_R64<<32;_F20V=0;_C6=_R64*0x3F;_H6=_R64<<6;_C8=_R64*0xFF;_H8=_R64<<8
for _i,_w in enumerate(_F20W): _F20V|=_w<<(33*_i)
def _vsub(a,b): return ((a|_B32)-b)&_M64
def _eval64(o):
 cEL16,cER16,cAL12,cAR12,E15L,E15R,n18L,n18R,T15L,T15R,a14L,a14R,AL13,AR13,EL17,ER17,rhs=o
 EL16=_vsub(cEL16*_R64,_F20V);ER16=_vsub(cER16*_R64,_F20V)
 AL12=_vsub(cAL12*_R64,_F20V);AR12=_vsub(cAR12*_R64,_F20V)
 EL15=_vsub(E15L*_R64,(n18L*_R64)&EL16);ER15=_vsub(E15R*_R64,(n18R*_R64)&ER16)
 AL11=_vsub(EL15,_vsub(T15L*_R64,(a14L*_R64)&AL12));AR11=_vsub(ER15,_vsub(T15R*_R64,(a14R*_R64)&AR12))
 aL=AL13*_R64;aR=AR13*_R64;eL=EL17*_R64;eR=ER17*_R64
 majR=(aR&AR12)^((aR^AR12)&AR11);majL=(aL&AL12)^((aL^AL12)&AL11)
 chR=ER15^(eR&(ER16^ER15));chL=EL15^(eL&(EL16^EL15))
 err=_vsub(_vsub(_vsub(majR,majL),_vsub(chR,chL)),rhs*_R64)
 # Zero-loop SWAR 64-lane count for (err & 0x3F)==0 (lo6) and (err & 0xFF)==0 (lo8), plus lane-0 err for scalar KAT!
 c6=bin((~((err&_C6)+_C6))&_H6).count("1");c8=bin((~((err&_C8)+_C8))&_H8).count("1")
 return c6,c8,err&M
def _mk_prod_o(u0,u1,u2,u3,u4,u5):
 A21=(u0&(~CXA&M))|RAPM;db=u1&(~MA21&M);AL20=db|A1_21;AR20=db|A2_21
 gb=u2&(~ME22&M);EL21=gb|E1_22;ER21=gb|E2_22;hb=u3&(~ME21&M);EL20=hb|E1_21;ER20=hb
 ER19=u4;EL19=(ER19+DE20)&M;AL19=u5;AR19=AL19^B
 a22s=(A22-S0(A21))&M;T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M;EL18=(T22L-S1(EL21)-CH(EL21,EL20,EL19)-KW22L)&M;ER18=(T22R-S1(ER21)-CH(ER21,ER20,ER19)-KW22R)&M
 T21L=(A21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;EL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M
 T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;cEL16=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-K20)&M;cER16=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-K20R)&M
 T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 T14Lb=(AL14-S0(AL13))&M;T14Rb=(AR14-S0(AR13))&M;CE14Lb=(T18L-S1(EL17)-K18)&M;CE14Rb=(T18R-S1(ER17)-K18)&M
 return ((cEL16,cER16,(cEL16-T16L)&M,(cER16-T16R)&M,(T19L-S1(EL18)-(EL18&EL17)-KW19L)&M,(T19R-S1(ER18)-(ER18&ER17)-KW19R)&M,
          (~EL18)&M,(~ER18)&M,(AL15-S0(AL14)-(AL14&AL13))&M,(AR15-S0(AR14)-(AR14&AR13))&M,AL14^AL13,AR14^AR13,
          AL13,AR13,EL17,ER17,(DW10-(CE14Rb-CE14Lb-DW18)+(T14Rb-T14Lb))&M))
def _delta_lcb99(p_cnt,q_cnt,n_arm):
 if p_cnt<=0 or q_cnt<=0: return 0.0,0.0
 pp=p_cnt/float(n_arm);pq=q_cnt/float(n_arm);rho=pp/pq
 se2=((1.0-pp)/(pp*n_arm))+((1.0-pq)/(pq*n_arm))
 return rho,rho*math.exp(-2.326347874*math.sqrt(se2))
def _eval_trial(seed_b,ti):
 # Trial 0: 4,096 outers x 64 = 262,144/arm (E[lo6]=4,096, E[lo8]=1,024); Trials 1..255: 1,024 outers x 64 = 65,536/arm (E[lo6]=1,024, E[lo8]=256)!
 n_out=4096 if ti==0 else 1024;n_arm=n_out*64
 rtp=hashlib.sha256(seed_b+EID+b"prod"+struct.pack(">Q",ti)).digest()
 rtq=hashlib.sha256(seed_b+EID+b"qarm"+struct.pack(">Q",ti)).digest()
 raw_p=hashlib.shake_256(rtp).digest(n_out*24+32);raw_q=hashlib.shake_256(rtq).digest(n_out*68+32)
 p6=q6=p8=q8=bf=0
 for j in range(n_out):
  op=_mk_prod_o(*struct.unpack_from("<6I",raw_p,j*24))
  oq=struct.unpack_from("<17I",raw_q,j*68)
  a,b,e0p=_eval64(op);c,d,_=_eval64(oq);p6+=a;p8+=b;q6+=c;q8+=d
  if ti==0 and j<16:
   # Exact 32-bit lane-0 scalar cross-check vs 64-lane SIMD on first 16 outers!
   w0=F20_BASE;EL16=(op[0]-w0)&M;ER16=(op[1]-w0)&M;AL12=(op[2]-w0)&M;AR12=(op[3]-w0)&M
   EL15=(op[4]-(op[6]&EL16))&M;ER15=(op[5]-(op[7]&ER16))&M
   AL11=(EL15-((op[8]-(op[10]&AL12))&M))&M;AR11=(ER15-((op[9]-(op[11]&AR12))&M))&M
   es=((MAJ(op[13],AR12,AR11)-MAJ(op[12],AL12,AL11))-(CH(op[15],ER16,ER15)-CH(op[14],EL16,EL15))-op[16])&M
   if es!=e0p: bf+=1
 rho6,lcb6=_delta_lcb99(p6,q6,n_arm);rho8,lcb8=_delta_lcb99(p8,q8,n_arm)
 obs={"n_arm":n_arm,"prod_lo6":p6,"q_lo6":q6,"rho_lo6":round(rho6,5),"lcb99_lo6":round(lcb6,5),
      "prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(rho8,5),"lcb99_lo8":round(lcb8,5),"n_bridge_fail":bf,"complete":1}
 if ti==0:
  mu=C17_S1/C17_N;vr=(C17_S2-C17_S1*mu)/(C17_N-1.0);lg=math.log(200.0)
  eb99=-math.log2(mu-(math.sqrt(2.0*vr*lg/C17_N)+7.0*32.0*lg/(3.0*(C17_N-1.0))))
  obs["f20_card_exact"]=len(set(_F20W));obs["c32_eb99_b"]=round(eb99,6)
 return obs
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(sb,ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_h4_eq19_live] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
