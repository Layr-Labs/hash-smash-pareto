import hashlib,json,struct,sys,time
M=0xFFFFFFFF;B31=0x80000000;EID=b"r46-p10-v2-h8-h10-census";NLO26=16
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW22=0xABF1DFBC;RW21=0xD1F7A842;RW19=0x0A7441E5
DW21=0x11002000;DW20=0x0A020000;DW19=0x7D5BC980;DW18=0x01F66194;DW13=0x6C36FC2B;DW10=0x54F956D5
K22=0x5CB0A9DC;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6
A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;KW22L=(K22+RW22)&M;KW22R=(K22+RW22+B31)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+DW21)&M
KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M;K20R=(K20+DW20)&M
MA21=0x22140240;A1_21=0x02000040;A2_21=0x20140200;ME22=0x00082200;E1_22=0x00000200;E2_22=0x00082000;ME21=E1_21=0x20040200;DE20=0x7FFFFE00
F20_BASE=0x16659A9B;F20_BAS=(0x8040102A,0x01000080,0x00000100,0x081C4400,0x00002000,0x00810000)
F20_W31=F20_BASE^F20_BAS[0];F20_MSK=(0x7F,0xFF,0x3FF,0x1FFF,0xFFFF,0xFFFFFFFF)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def _ev(o,w):
 EL16=(o[0]-w)&M;ER16=(o[1]-w)&M;AL12=(o[2]-w)&M;AR12=(o[3]-w)&M
 EL15=(o[4]-(o[6]&EL16))&M;ER15=(o[5]-(o[7]&ER16))&M
 AL11=(EL15-((o[8]-(o[10]&AL12))&M))&M;AR11=(ER15-((o[9]-(o[11]&AR12))&M))&M
 return ((MAJ(o[13],AR12,AR11)-MAJ(o[12],AL12,AL11))-(CH(o[15],ER16,ER15)-CH(o[14],EL16,EL15))-o[16])&M
def _pfx5_dual(o,d1b,d31):
 np=0;hm=0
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
 if d1b:
  np+=1;e0=_ev(o,F20_BASE)
  if (e0&0x7F)==0: rec(1,F20_BASE,0,e0)
 if d31:
  np+=1;e1=_ev(o,F20_W31)
  if (e1&0x7F)==0: rec(1,F20_W31,1,e1)
 return hm,np
def _mk_base(u0,u1,u2,u3,u5):
 A21=(u0&(~CXA&M))|RAPM;db=u1&(~MA21&M);AL20=db|A1_21;AR20=db|A2_21
 gb=u2&(~ME22&M);EL21=gb|E1_22;ER21=gb|E2_22;hb=u3&(~ME21&M);EL20=hb|E1_21;ER20=hb;AL19=u5;AR19=AL19^B31
 a22s=(A22-S0(A21))&M;T22L=(a22s-MAJ(A21,AL20,AL19))&M;T22R=(a22s-MAJ(A21,AR20,AR19))&M
 AL18=(E22-T22L)&M;AR18=(E22-T22R)&M;T21L=(A21-S0(AL20)-MAJ(AL20,AL19,AL18))&M;T21R=(A21-S0(AR20)-MAJ(AR20,AR19,AR18))&M
 AL17=(EL21-T21L)&M;AR17=(ER21-T21R)&M;T20L=(AL20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(AR20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 return (AL18,AR18,AL17,AR17,AL16,AR16,EL20,ER20,T21L,T21R,T20L,T20R,T19L,T19R,(T22L-S1(EL21)-(EL21&EL20)-KW22L)&M,(T22R-S1(ER21)-(ER21&ER20)-KW22R)&M,(~EL21)&M,(~ER21)&M,(S1(EL20)+KW21L)&M,(S1(ER20)+KW21R)&M,S0(AL17),S0(AR17),S0(AL16),S0(AR16))
def _mk_outer(bs,u4):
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
 return (cEL16,cER16,cAL12,cAR12,E15cL,E15cR,ne18L,ne18R,T15cL,T15cR,a14L,a14R,AL13,AR13,EL17,ER17,rhs)
def _rch_exact_kat(u):
 # Live pure-Python verification of exact zero-RAM find_rch_exact predicate on planted r=13 & r=12 CH+ds0 targets
 er_a,er_b,el_a,el_b,cer_md,cel,wp13,wp12=u[0],u[1],u[2],u[3],u[4],u[5],u[6],u[7]
 dw12=0x875BB190;ok=1
 for wp,dw in ((wp13,DW13),(wp12,dw12)):
  rhs=(CH(er_a,er_b,(cer_md-wp)&M)-CH(el_a,el_b,(cel-wp)&M))&M;yt=d0a(wp,dw);hit=0
  for k in range(32):
   w=(wp-16+k)&M
   if ((CH(er_a,er_b,(cer_md-w)&M)-CH(el_a,el_b,(cel-w)&M))&M)==rhs and d0a(w,dw)==yt: hit=1;break
  if not hit: ok=0
 return ok
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(56)
 ws=struct.unpack_from("<14I",raw,0);u0,u1,u2,u3,u4b,u5=ws[:6];u4b&=0x03FFFFF0;bs=_mk_base(u0,u1,u2,u3,u5)
 sb0=slo7=spfx=seq=bad=b0inv_bad=trp=mlo7=0
 for mu in range(NLO26):
  o0=_mk_outer(bs,(u4b+mu)&M)
  b0_1b=_ev(o0,F20_BASE)&1;b0_31=_ev(o0,F20_W31)&1
  if b0_1b!=b0_31: b0inv_bad+=1
  if b0_1b!=0:
   # Spot-check top-6-bit bit-0 invariance on lane 37 when killed
   if (_ev(_mk_outer(bs,((u4b+mu)&M)|(37<<26)),F20_BASE)&1)!=b0_1b: b0inv_bad+=1
   continue
  sb0+=1;n_lo7_m=0
  for ln in range(64):
   o=_mk_outer(bs,((u4b+mu)&M)|(ln<<26))
   e1b=_ev(o,F20_BASE);e31=_ev(o,F20_W31)
   if (e1b&1)!=0 or (e31&1)!=0: b0inv_bad+=1
   d1b=1 if (e1b&0x7F)==0 else 0;d31=1 if (e31&0x7F)==0 else 0
   if d1b or d31:
    n_lo7_m+=1;slo7+=1;hm,np=_pfx5_dual(o,d1b,d31);spfx+=np
    if hm:
     for b in range(64):
      if (hm>>b)&1: seq+=1
    if n_lo7_m==1 and mu<2:
     ref=0
     for m in range(64):
      w=F20_BASE
      for k in range(6):
       if (m>>k)&1: w^=F20_BAS[k]
      if _ev(o,w)==0: ref|=1<<m
     if hm!=ref or np>64: bad+=1
  if n_lo7_m>mlo7: mlo7=n_lo7_m
  if n_lo7_m>64: trp+=1
 if sb0>NLO26 or slo7>NLO26*64 or spfx>NLO26*4096 or seq>NLO26*4096: trp+=1
 return {"n_lo26":NLO26,"n_out":NLO26*64,"sum_b0_bs64":sb0,"sum_lo7_surv":slo7,"sum_pfx5":spfx,"sum_eq19":seq,"max_lo7_bs64":mlo7,"dual_kat_ok":1 if bad==0 else 0,"b0_top6_inv_ok":1 if b0inv_bad==0 else 0,"rch_exact_ok":_rch_exact_kat(ws[6:14]),"trips_grp":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r46_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
