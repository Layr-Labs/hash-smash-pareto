import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1
EID=b"r44-p8-v1-h8-h10-census";NOUT=16
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW20=0x9F925B84;RW19=0xFD0C39AD;W17B=0x435C9680;W18B=0x956A1434
DW19=0xEEFFE000;DW18=0x09FE0000;DW17=0x7EABBE80;DW16=0x20C810A2;DW15=0xFFDFD000;DW8=0x69929B1F
K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1
A20=(RCA+RW20)&M;E20=(RCE+RW20)&M;KW20L=(K20+RW20)&M;KW20R=(K20+RW20+B31)&M;KW19L=(K19+RW19)&M;KW19R=(K19+RW19+DW19)&M
K18R=(K18+DW18)&M;K17R=(K17+DW17)&M
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
PFX_IS18=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
PFX_CHK=(0x0,0x1,0x1,0x3,0x7,0x7,0x1F,0x3F,0x3F,0x7F,0xFF,0x1FF,0x3FF,0x3FF,0x7FF,0xFFF,0x1FFF,0x1FFF,0xFFFF,0x1FFFF,0x3FFFF,0x1FFFFF)
BS_IS18=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
L0,L1,L2,L3,L4,L5=0xAAAAAAAAAAAAAAAA,0xCCCCCCCCCCCCCCCC,0xF0F0F0F0F0F0F0F0,0xFF00FF00FF00FF00,0xFFFF0000FFFF0000,0xFFFFFFFF00000000
SL_CFG=((21,L0,0),(22,0,L1),(23,0,0),(24,0,L2),(25,0,0),(26,0,L2),(27,L3,0),(28,L4,0),(29,0,0),(30,0,L5),(31,L3,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _mk_o(u):
 A19=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA19&M);AL18=db|A1_19;AR18=db|A2_19
 gb=u[2]&(~ME20&M);EL19=gb|E1_20;ER19=gb|E2_20;hb=u[3]&(~ME19&M);EL18=hb|E1_19;ER18=hb
 ER17=u[4];EL17=(ER17+DE18)&M;AL17=u[5];AR17=AL17^B31
 a20s=(A20-S0(A19))&M;T20L=(a20s-MAJ(A19,AL18,AL17))&M;T20R=(a20s-MAJ(A19,AR18,AR17))&M
 AL16=(E20-T20L)&M;AR16=(E20-T20R)&M;EL16=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-KW20L)&M;ER16=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-KW20R)&M
 T19L=(A19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(A19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;EL15=(T19L-S1(EL18)-CH(EL18,EL17,EL16)-KW19L)&M;ER15=(T19R-S1(ER18)-CH(ER18,ER17,ER16)-KW19R)&M
 T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;cEL14=(T18L-S1(EL17)-CH(EL17,EL16,EL15)-K18)&M;cER14=(T18R-S1(ER17)-CH(ER17,ER16,ER15)-K18R)&M
 T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M
 T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M;AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AR11))&M
 T12Lb=(AL12-S0(AL11))&M;T12Rb=(AR12-S0(AR11))&M;CE12Lb=(T16L-S1(EL15)-K16)&M;CE12Rb=(T16R-S1(ER15)-K16)&M
 cAL10=(cEL14-T14L)&M;cAR10=(cER14-T14R)&M
 EL13cL=(T17L-S1(EL16)-(EL16&EL15)-K17)&M;EL13cR=(T17R-S1(ER16)-(ER16&ER15)-K17R)&M
 ne16L=(~EL16)&M;ne16R=(~ER16)&M;T13cL=(AL13-S0(AL12)-(AL12&AL11))&M;T13cR=(AR13-S0(AR12)-(AR12&AR11))&M
 bA9L=(-T13cL)&M;bA9R=(-T13cR)&M;a1211xL=AL12^AL11;a1211xR=AR12^AR11;ne15L=(~EL15)&M;ne15R=(~ER15)&M
 rhs17=(DW8-(CE12Rb-CE12Lb-DW16)+(T12Rb-T12Lb))&M
 return (cEL14,cER14,cAL10,cAR10,EL13cL,EL13cR,ne16L,ne16R,bA9L,bA9R,a1211xL,a1211xR,AL11,AR11,EL15,ER15,rhs17,T13cL,T13cR,ne15L,ne15R)
def _ld18(o,w18):
 cEL14,cER14,cAL10,cAR10,EL13cL,EL13cR,ne16L,ne16R,_,_,a1211xL,a1211xR,AL11,AR11,EL15,ER15,rhs17,T13cL,T13cR=o[:19]
 EL14=(cEL14-w18)&M;ER14=(cER14-w18)&M;AL10=(cAL10-w18)&M;AR10=(cAR10-w18)&M
 E13bL=(EL13cL-(ne16L&EL14))&M;E13bR=(EL13cR-(ne16R&ER14))&M
 T13L=(T13cL-(a1211xL&AL10))&M;T13R=(T13cR-(a1211xR&AR10))&M
 return ((E13bL-T13L)&M,(E13bR-T13R)&M,E13bL,E13bR,AL11^AL10,AR11^AR10,((AR11&AR10)-(AL11&AL10)-(ER15&ER14)+(EL15&EL14)-rhs17)&M,EL14,ER14,AL10,AR10)
def _err(o,L,w17):
 return (((L[5]&((L[1]-w17)&M))-(L[4]&((L[0]-w17)&M)))-((o[20]&((L[3]-w17)&M))-(o[19]&((L[2]-w17)&M)))+L[6])&M
def _bs64_wc(o,L,w17,w18):
 cEL14,cER14,cAL10,cAR10,EL13cL,EL13cR,ne16L,ne16R,bA9L,bA9R,a1211xL,a1211xR,AL11,AR11,EL15,ER15,rhs17=o[:17]
 cAL,cAR,cEL,cER,_,_,_,EL14,ER14,AL10,AR10=L
 bc=lambda c:M64 if c else 0
 be14L=bc((cEL14&M21)<(w18&M21));be14R=bc((cER14&M21)<(w18&M21))
 ba10L=bc((cAL10&M21)<(w18&M21));ba10R=bc((cAR10&M21)<(w18&M21))
 be13L=bc((EL13cL&M21)<((ne16L&EL14)&M21));be13R=bc((EL13cR&M21)<((ne16R&ER14)&M21))
 bewL=bc((cEL&M21)<(w17&M21));bewR=bc((cER&M21)<(w17&M21))
 loL=(cEL&M21)+(bA9L&M21)+((a1211xL&AL10)&M21)+((~w17)&M21)+1
 loR=(cER&M21)+(bA9R&M21)+((a1211xR&AR10)&M21)+((~w17)&M21)+1
 cLi=(loL>>21)&3;cRi=(loR>>21)&3;caL0,caL1,caR0,caR1=bc(cLi&1),bc(cLi&2),bc(cRi&1),bc(cRi&2)
 AL9=(cAL-w17)&M;AR9=(cAR-w17)&M;EL13=(cEL-w17)&M;ER13=(cER-w17)&M
 lob=((MAJ(AR11,AR10,AR9)&M21)+(CH(EL15,EL14,EL13)&M21)-(MAJ(AL11,AL10,AL9)&M21)-(CH(ER15,ER14,ER13)&M21)-(rhs17&M21)+(3<<21))&M
 ci=(lob>>21)&7;c0,c1,c2=bc(ci&1),bc(ci&2),bc(ci&4);alive=M64
 for K,X17,X18 in SL_CFG:
  u17=(M64 if (w17>>K)&1 else 0)^X17;u18=(M64 if (w18>>K)&1 else 0)^X18
  s=lambda ck,u,bi:(ck^u^bi,(((~ck)&M64)&(u|bi))|(u&bi))
  fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
  e14L,be14L=s(bc((cEL14>>K)&1),u18,be14L);e14R,be14R=s(bc((cER14>>K)&1),u18,be14R)
  a10L,ba10L=s(bc((cAL10>>K)&1),u18,ba10L);a10R,ba10R=s(bc((cAR10>>K)&1),u18,ba10R)
  e13bL,be13L=s(bc((EL13cL>>K)&1),bc((ne16L>>K)&1)&e14L,be13L)
  e13bR,be13R=s(bc((EL13cR>>K)&1),bc((ne16R>>K)&1)&e14R,be13R)
  fsL,fk0L=fa(e13bL,bc((bA9L>>K)&1),bc((a1211xL>>K)&1)&a10L);a9L,fk1L=fa(fsL,(~u17)&M64,caL0);caL0,caL1=fa(fk0L,fk1L,caL1)
  fsR,fk0R=fa(e13bR,bc((bA9R>>K)&1),bc((a1211xR>>K)&1)&a10R);a9R,fk1R=fa(fsR,(~u17)&M64,caR0);caR0,caR1=fa(fk0R,fk1R,caR1)
  e13L,bewL=s(e13bL,u17,bewL);e13R,bewR=s(e13bR,u17,bewR)
  ar11,al11,er15,el15=bc((AR11>>K)&1),bc((AL11>>K)&1),bc((ER15>>K)&1),bc((EL15>>K)&1)
  majR=(ar11&a10R)^((ar11^a10R)&a9R);majL=(al11&a10L)^((al11^a10L)&a9L)
  chR=(er15&e14R)^(((~er15)&M64)&e13R);chL=(el15&e14L)^(((~el15)&M64)&e13L)
  s0_,c0_=fa(majR,chL,(~majL)&M64);s1_,c1_=fa(s0_,(~chR)&M64,(~bc((rhs17>>K)&1))&M64)
  alive&=(~(c0^s1_))&M64;sc,cc2=fa(c0_,c1_,c0&s1_);nc0=c1^sc;c1,c2=fa(c2,cc2,c1&sc);c0=nc0
 return alive
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NOUT*24)
 sp17=sp18=sbs=sal=seq=mp17=mp18=mbs=meq=bad=trp=0
 for j in range(NOUT):
  o=_mk_o(struct.unpack_from("<6I",raw,j*24));L0=_ld18(o,W18B);e0=_err(o,L0,W17B)
  op17=op18=obs=oal=oeq=0
  def dfs(lv,w17,w18,L,ce):
   nonlocal op17,op18,obs,oal,oeq,bad
   if lv==22:
    obs+=1;al=_bs64_wc(o,L,w17,w18)
    if al:
     oal+=1
     for k in range(64):
      if (al>>k)&1:
       oeq+=1;cw17=w17;cw18=w18
       for b in range(6):
        if (k>>b)&1:
         if BS_IS18[b]: cw18^=BS_VEC[b]
         else: cw17^=BS_VEC[b]
       hL=_ld18(o,cw18)
       if _err(o,hL,cw17)!=0: bad+=1
    return
   if PFX_IS18[lv]: op18+=1
   else: op17+=1
   chk=PFX_CHK[lv]
   if (ce&chk)==0: dfs(lv+1,w17,w18,L,ce)
   if PFX_IS18[lv]:
    nw18=w18^PFX_VEC[lv];nL=_ld18(o,nw18);ne=_err(o,nL,w17)
    if (ne&chk)==0: dfs(lv+1,w17,nw18,nL,ne)
   else:
    nw17=w17^PFX_VEC[lv];ne=_err(o,L,nw17)
    if (ne&chk)==0: dfs(lv+1,nw17,w18,L,ne)
  dfs(0,W17B,W18B,L0,e0)
  sp17+=op17;sp18+=op18;sbs+=obs;sal+=oal;seq+=oeq
  if op17>mp17: mp17=op17
  if op18>mp18: mp18=op18
  if obs>mbs: mbs=obs
  if oeq>meq: meq=oeq
  if op17>16384 or op18>32768 or obs>4096 or oal>1024 or oeq>4096: trp+=1
 return {"n":NOUT,"sum_pfx17":sp17,"sum_pfx18":sp18,"sum_bs64":sbs,"sum_alive":sal,"sum_eq17":seq,"max_pfx17":mp17,"max_pfx18":mp18,"max_bs64":mbs,"max_eq17":meq,"bs64_kat_ok":1 if bad==0 else 0,"trips_outer":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r44_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
