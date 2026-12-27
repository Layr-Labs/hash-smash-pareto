import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1
EID=b"r45-p9-v1-h8-h10-census";NOUT=16
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW21=0x9F925B84;RW20=0xFD0C39AD;W18B=0x435C9680;W19B=0x956A1434
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW16=0xFFDFD000;DW9=0x0A47179E
K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B31)&M;KW20L=(K20+RW20)&M;KW20R=(K20+RW20+DW20)&M
K19R=(K19+DW19)&M;K18R=(K18+DW18)&M
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=E1_20=0x20040200;DE19=0x7FFFFE00
PFX_IS19=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
PFX_CHK=(0x0,0x1,0x1,0x3,0x7,0x7,0x1F,0x3F,0x3F,0x7F,0xFF,0x1FF,0x3FF,0x3FF,0x7FF,0xFFF,0x1FFF,0x1FFF,0xFFFF,0x1FFFF,0x3FFFF,0x1FFFFF)
BS_IS19=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
L0,L1,L2,L3,L4,L5=0xAAAAAAAAAAAAAAAA,0xCCCCCCCCCCCCCCCC,0xF0F0F0F0F0F0F0F0,0xFF00FF00FF00FF00,0xFFFF0000FFFF0000,0xFFFFFFFF00000000
SL_CFG=((21,L0,0),(22,0,L1),(23,0,0),(24,0,L2),(25,0,0),(26,0,L2),(27,L3,0),(28,L4,0),(29,0,0),(30,0,L5),(31,L3,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _mk_o(u):
 A20=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA20&M);AL19=db|A1_20;AR19=db|A2_20
 gb=u[2]&(~ME21&M);EL20=gb|E1_21;ER20=gb|E2_21;hb=u[3]&(~ME20&M);EL19=hb|E1_20;ER19=hb
 ER18=u[4];EL18=(ER18+DE19)&M;AL18=u[5];AR18=AL18^B31
 a21s=(A21-S0(A20))&M;T21L=(a21s-MAJ(A20,AL19,AL18))&M;T21R=(a21s-MAJ(A20,AR19,AR18))&M
 AL17=(E21-T21L)&M;AR17=(E21-T21R)&M;EL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M
 T20L=(A20-S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(A20-S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;EL16=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-KW20L)&M;ER16=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-KW20R)&M
 T19L=(AL19-S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;cEL15=(T19L-S1(EL18)-CH(EL18,EL17,EL16)-K19)&M;cER15=(T19R-S1(ER18)-CH(ER18,ER17,ER16)-K19R)&M
 T18L=(AL18-S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M
 T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 T13Lb=(AL13-S0(AL12))&M;T13Rb=(AR13-S0(AR12))&M;CE13Lb=(T17L-S1(EL16)-K17)&M;CE13Rb=(T17R-S1(ER16)-K17)&M
 cAL11=(cEL15-T15L)&M;cAR11=(cER15-T15R)&M
 EL14cL=(T18L-S1(EL17)-(EL17&EL16)-K18)&M;EL14cR=(T18R-S1(ER17)-(ER17&ER16)-K18R)&M
 ne17L=(~EL17)&M;ne17R=(~ER17)&M;T14cL=(AL14-S0(AL13)-(AL13&AL12))&M;T14cR=(AR14-S0(AR13)-(AR13&AR12))&M
 bA10L=(-T14cL)&M;bA10R=(-T14cR)&M;a1312xL=AL13^AL12;a1312xR=AR13^AR12;ne16L=(~EL16)&M;ne16R=(~ER16)&M
 rhs18=(DW9-(CE13Rb-CE13Lb-DW17)+(T13Rb-T13Lb))&M
 return (cEL15,cER15,cAL11,cAR11,EL14cL,EL14cR,ne17L,ne17R,bA10L,bA10R,a1312xL,a1312xR,AL12,AR12,EL16,ER16,rhs18,T14cL,T14cR,ne16L,ne16R)
def _ld19(o,w19):
 cEL15,cER15,cAL11,cAR11,EL14cL,EL14cR,ne17L,ne17R,_,_,a1312xL,a1312xR,AL12,AR12,EL16,ER16,rhs18,T14cL,T14cR=o[:19]
 EL15=(cEL15-w19)&M;ER15=(cER15-w19)&M;AL11=(cAL11-w19)&M;AR11=(cAR11-w19)&M
 E14bL=(EL14cL-(ne17L&EL15))&M;E14bR=(EL14cR-(ne17R&ER15))&M
 T14L=(T14cL-(a1312xL&AL11))&M;T14R=(T14cR-(a1312xR&AR11))&M
 return ((E14bL-T14L)&M,(E14bR-T14R)&M,E14bL,E14bR,AL12^AL11,AR12^AR11,((AR12&AR11)-(AL12&AL11)-(ER16&ER15)+(EL16&EL15)-rhs18)&M,EL15,ER15,AL11,AR11)
def _err(o,L,w18):
 return (((L[5]&((L[1]-w18)&M))-(L[4]&((L[0]-w18)&M)))-((o[20]&((L[3]-w18)&M))-(o[19]&((L[2]-w18)&M)))+L[6])&M
def _bs64_wc(o,L,w18,w19):
 cEL15,cER15,cAL11,cAR11,EL14cL,EL14cR,ne17L,ne17R,bA10L,bA10R,a1312xL,a1312xR,AL12,AR12,EL16,ER16,rhs18=o[:17]
 cAL,cAR,cEL,cER,_,_,_,EL15,ER15,AL11,AR11=L
 bc=lambda c:M64 if c else 0
 be15L=bc((cEL15&M21)<(w19&M21));be15R=bc((cER15&M21)<(w19&M21))
 ba11L=bc((cAL11&M21)<(w19&M21));ba11R=bc((cAR11&M21)<(w19&M21))
 be14L=bc((EL14cL&M21)<((ne17L&EL15)&M21));be14R=bc((EL14cR&M21)<((ne17R&ER15)&M21))
 bewL=bc((cEL&M21)<(w18&M21));bewR=bc((cER&M21)<(w18&M21))
 loL=(cEL&M21)+(bA10L&M21)+((a1312xL&AL11)&M21)+((~w18)&M21)+1
 loR=(cER&M21)+(bA10R&M21)+((a1312xR&AR11)&M21)+((~w18)&M21)+1
 cLi=(loL>>21)&3;cRi=(loR>>21)&3;caL0,caL1,caR0,caR1=bc(cLi&1),bc(cLi&2),bc(cRi&1),bc(cRi&2)
 AL10=(cAL-w18)&M;AR10=(cAR-w18)&M;EL14=(cEL-w18)&M;ER14=(cER-w18)&M
 lob=((MAJ(AR12,AR11,AR10)&M21)+(CH(EL16,EL15,EL14)&M21)-(MAJ(AL12,AL11,AL10)&M21)-(CH(ER16,ER15,ER14)&M21)-(rhs18&M21)+(3<<21))&M
 ci=(lob>>21)&7;c0,c1,c2=bc(ci&1),bc(ci&2),bc(ci&4);alive=M64
 for K,X18,X19 in SL_CFG:
  u18=(M64 if (w18>>K)&1 else 0)^X18;u19=(M64 if (w19>>K)&1 else 0)^X19
  s=lambda ck,u,bi:(ck^u^bi,(((~ck)&M64)&(u|bi))|(u&bi))
  fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
  e15L,be15L=s(bc((cEL15>>K)&1),u19,be15L);e15R,be15R=s(bc((cER15>>K)&1),u19,be15R)
  a11L,ba11L=s(bc((cAL11>>K)&1),u19,ba11L);a11R,ba11R=s(bc((cAR11>>K)&1),u19,ba11R)
  e14bL,be14L=s(bc((EL14cL>>K)&1),bc((ne17L>>K)&1)&e15L,be14L)
  e14bR,be14R=s(bc((EL14cR>>K)&1),bc((ne17R>>K)&1)&e15R,be14R)
  fsL,fk0L=fa(e14bL,bc((bA10L>>K)&1),bc((a1312xL>>K)&1)&a11L);a10L,fk1L=fa(fsL,(~u18)&M64,caL0);caL0,caL1=fa(fk0L,fk1L,caL1)
  fsR,fk0R=fa(e14bR,bc((bA10R>>K)&1),bc((a1312xR>>K)&1)&a11R);a10R,fk1R=fa(fsR,(~u18)&M64,caR0);caR0,caR1=fa(fk0R,fk1R,caR1)
  e14L,bewL=s(e14bL,u18,bewL);e14R,bewR=s(e14bR,u18,bewR)
  ar12,al12,er16,el16=bc((AR12>>K)&1),bc((AL12>>K)&1),bc((ER16>>K)&1),bc((EL16>>K)&1)
  majR=(ar12&a11R)^((ar12^a11R)&a10R);majL=(al12&a11L)^((al12^a11L)&a10L)
  chR=(er16&e15R)^(((~er16)&M64)&e14R);chL=(el16&e15L)^(((~el16)&M64)&e14L)
  s0_,c0_=fa(majR,chL,(~majL)&M64);s1_,c1_=fa(s0_,(~chR)&M64,(~bc((rhs18>>K)&1))&M64)
  alive&=(~(c0^s1_))&M64;sc,cc2=fa(c0_,c1_,c0&s1_);nc0=c1^sc;c1,c2=fa(c2,cc2,c1&sc);c0=nc0
 return alive
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NOUT*24)
 sp18=sp19=sbs=sal=seq=mp18=mp19=mbs=meq=bad=trp=0
 for j in range(NOUT):
  o=_mk_o(struct.unpack_from("<6I",raw,j*24));L0=_ld19(o,W19B);e0=_err(o,L0,W18B)
  op18=op19=obs=oal=oeq=0
  def dfs(lv,w18,w19,L,ce):
   nonlocal op18,op19,obs,oal,oeq,bad
   if lv==22:
    obs+=1;al=_bs64_wc(o,L,w18,w19)
    if al:
     oal+=1
     for k in range(64):
      if (al>>k)&1:
       oeq+=1;cw18=w18;cw19=w19
       for b in range(6):
        if (k>>b)&1:
         if BS_IS19[b]: cw19^=BS_VEC[b]
         else: cw18^=BS_VEC[b]
       hL=_ld19(o,cw19)
       if _err(o,hL,cw18)!=0: bad+=1
    return
   if PFX_IS19[lv]: op19+=1
   else: op18+=1
   chk=PFX_CHK[lv]
   if (ce&chk)==0: dfs(lv+1,w18,w19,L,ce)
   if PFX_IS19[lv]:
    nw19=w19^PFX_VEC[lv];nL=_ld19(o,nw19);ne=_err(o,nL,w18)
    if (ne&chk)==0: dfs(lv+1,w18,nw19,nL,ne)
   else:
    nw18=w18^PFX_VEC[lv];ne=_err(o,L,nw18)
    if (ne&chk)==0: dfs(lv+1,nw18,w19,L,ne)
  dfs(0,W18B,W19B,L0,e0)
  sp18+=op18;sp19+=op19;sbs+=obs;sal+=oal;seq+=oeq
  if op18>mp18: mp18=op18
  if op19>mp19: mp19=op19
  if obs>mbs: mbs=obs
  if oeq>meq: meq=oeq
  if op18>32768 or op19>65536 or obs>16384 or oal>2048 or oeq>4096: trp+=1
 return {"n":NOUT,"sum_pfx18":sp18,"sum_pfx19":sp19,"sum_bs64":sbs,"sum_alive":sal,"sum_eq18":seq,"max_pfx18":mp18,"max_pfx19":mp19,"max_bs64":mbs,"max_eq18":meq,"bs64_kat_ok":1 if bad==0 else 0,"trips_outer":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r45_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
