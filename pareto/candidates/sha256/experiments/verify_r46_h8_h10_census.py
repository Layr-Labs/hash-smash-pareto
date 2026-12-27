import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000;EID=b"r46-p10-v1-h8-h10-census";NGRP=2
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW19=0x0A7441E5
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW10=0x54F956D5
K22=0x5CB0A9DC;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B31)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M;K20R=(K20+DW20)&M
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=E1_21=0x20040200;DE20=0x7FFFFE00
F20_BASE=0x16659A9B;F20_BAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000)
F20_MSK=(0x7F,0xFF,0x3FF,0x1FFF,0xFFFF,0xFFFFFFFF)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _ev(o,w):
 EL16=(o[0]-w)&M;ER16=(o[1]-w)&M;AL12=(o[2]-w)&M;AR12=(o[3]-w)&M
 EL15=(o[4]-(o[6]&EL16))&M;ER15=(o[5]-(o[7]&ER16))&M
 AL11=(EL15-((o[8]-(o[10]&AL12))&M))&M;AR11=(ER15-((o[9]-(o[11]&AR12))&M))&M
 return ((MAJ(o[13],AR12,AR11)-MAJ(o[12],AL12,AL11))-(CH(o[15],ER16,ER15)-CH(o[14],EL16,EL15))-o[16])&M
def _pfx6(o):
 np=1;hm=0;e0=_ev(o,F20_BASE)
 def rec(lv,w,ix,ev):
  nonlocal np,hm
  mk=F20_MSK[lv]
  if lv==5:
   if ev==0: hm|=1<<ix
   np+=1
   if _ev(o,w^F20_BAS[5])==0: hm|=1<<(ix|32)
   return
  if (ev&mk)==0: rec(lv+1,w,ix,ev)
  w1=w^F20_BAS[lv];np+=1;e1=_ev(o,w1)
  if (e1&mk)==0: rec(lv+1,w1,ix|(1<<lv),e1)
 rec(0,F20_BASE,0,e0)
 return hm,np
def _mk_base(u0,u1,u2,u3,u5):
 A21=(u0&(~CXA&M))|RAPM;db=u1&(~MA21&M);AL20=db|A1_21;AR20=db|A2_21
 gb=u2&(~ME22&M);EL21=gb|E1_22;ER21=gb|E2_22;hb=u3&(~ME21&M);EL20=hb|E1_21;ER20=hb;AL19=u5;AR19=AL19^B31
 a22s=(A22-S0(A21))&M;T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M;T21L=(A21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 return (AL18,AR18,AL17,AR17,AL16,AR16,EL20,ER20,T21L,T21R,T20L,T20R,T19L,T19R,(T22L-S1(EL21)-(EL21&EL20)-KW22L)&M,(T22R-S1(ER21)-(ER21&ER20)-KW22R)&M,(~EL21)&M,(~ER21)&M,(S1(EL20)+KW21L)&M,(S1(ER20)+KW21R)&M,S0(AL17),S0(AR17),S0(AL16),S0(AR16))
def _fin_u4(bs,u4):
 AL18,AR18,AL17,AR17,AL16,AR16,EL20,ER20,T21L,T21R,T20L,T20R,T19L,T19R,cE18L,cE18R,n21L,n21R,s1e20L,s1e20R,s0a17L,s0a17R,s0a16L,s0a16R=bs
 ER19=u4;EL19=(ER19+DE20)&M;EL18=(cE18L-(n21L&EL19))&M;ER18=(cE18R-(n21R&ER19))&M
 EL17=(T21L-s1e20L-CH(EL20,EL19,EL18))&M;ER17=(T21R-s1e20R-CH(ER20,ER19,ER18))&M
 cEL16=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-K20)&M;cER16=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-K20R)&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;T18L=(AL18-s0a17L-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-s0a17R-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-s0a16L-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-s0a16R-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 T14Lb=(AL14-S0(AL13))&M;T14Rb=(AR14-S0(AR13))&M;CE14Lb=(T18L-S1(EL17)-K18)&M;CE14Rb=(T18R-S1(ER17)-K18)&M
 cAL12=(cEL16-T16L)&M;cAR12=(cER16-T16R)&M;ne18L=(~EL18)&M;ne18R=(~ER18)&M
 E15cL=(T19L-S1(EL18)-(EL18&EL17)-KW19L)&M;E15cR=(T19R-S1(ER18)-(ER18&ER17)-KW19R)&M
 T15cL=(AL15-S0(AL14)-(AL14&AL13))&M;T15cR=(AR15-S0(AR14)-(AR14&AR13))&M;a14L=AL14^AL13;a14R=AR14^AR13
 rhs=(DW10-(CE14Rb-CE14Lb-DW18)+(T14Rb-T14Lb))&M
 el16=cEL16^1;er16=cER16^1;al12=cAL12^1;ar12=cAR12^1
 el15=E15cL^(ne18L&el16);er15=E15cR^(ne18R&er16);al11=el15^T15cL^(a14L&al12);ar11=er15^T15cR^(a14R&ar12)
 if (MAJ(AR13,ar12,ar11)^MAJ(AL13,al12,al11)^CH(ER17,er16,er15)^CH(EL17,el16,el15)^rhs)&1: return None
 return (cEL16,cER16,cAL12,cAR12,E15cL,E15cR,ne18L,ne18R,T15cL,T15cR,a14L,a14R,AL13,AR13,EL17,ER17,rhs)
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NGRP*24)
 sb0=spfx=seq=mb0=mpfx=bad=trp=0
 for g in range(NGRP):
  u0,u1,u2,u3,u4b,u5=struct.unpack_from("<6I",raw,g*24);bs=_mk_base(u0,u1,u2,u3,u5);gb0=gpfx=geq=0
  for j in range(64):
   o=_fin_u4(bs,(u4b+j)&M)
   if o is None: continue
   gb0+=1;hm,np=_pfx6(o);gpfx+=np
   if hm:
    for b in range(64):
     if (hm>>b)&1: geq+=1
   if g==0 and j<2:
    # Brute-force 64-leaf KAT on first 2 bit0-passing outers of each trial!
    ref=0
    for m in range(64):
     w=F20_BASE
     for k in range(6):
      if (m>>k)&1: w^=F20_BAS[k]
     if _ev(o,w)==0: ref|=1<<m
    if hm!=ref or np>64: bad+=1
  sb0+=gb0;spfx+=gpfx;seq+=geq
  if gb0>mb0: mb0=gb0
  if gpfx>mpfx: mpfx=gpfx
  if gb0>64 or gpfx>4096 or geq>4096: trp+=1
 return {"n_grp":NGRP,"n_out":NGRP*64,"sum_b0":sb0,"sum_pfx":spfx,"sum_eq19":seq,"max_b0":mb0,"max_pfx":mpfx,"pfx6_kat_ok":1 if bad==0 else 0,"trips_grp":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r46_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
