import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1
EID=b"r43-v1-h8-h10-census";NOUT=4
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW19=0x9F925B84;RW18=0xFD0C39AD;W16B=0x435C9680;W17B=0x956A1434
DW18=0xEEFFE000;DW17=0x09FE0000;DW16=0x7EABBE80;DW15=0x20C810A2;DW14=0xFFDFD000;DW7=0x7EABBE80
K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174
A19=(RCA+RW19)&M;E19=(RCE+RW19)&M;KW19L=(K19+RW19)&M;KW19R=(K19+RW19+B31)&M;KW18L=(K18+RW18)&M;KW18R=(K18+RW18+DW18)&M
K17R=(K17+DW17)&M;K16R=(K16+DW16)&M
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
PFX_IS17=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
PFX_CHK=(0x0,0x1,0x1,0x3,0x7,0x7,0x1F,0x3F,0x3F,0x7F,0xFF,0x1FF,0x3FF,0x3FF,0x7FF,0xFFF,0x1FFF,0x1FFF,0xFFFF,0x1FFFF,0x3FFFF,0x1FFFFF)
BS_IS17=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
L0,L1,L2,L3,L4,L5=0xAAAAAAAAAAAAAAAA,0xCCCCCCCCCCCCCCCC,0xF0F0F0F0F0F0F0F0,0xFF00FF00FF00FF00,0xFFFF0000FFFF0000,0xFFFFFFFF00000000
SL_CFG=((21,L0,0),(22,0,L1),(23,0,0),(24,0,L2),(25,0,0),(26,0,L2),(27,L3,0),(28,L4,0),(29,0,0),(30,0,L5),(31,L3,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _mk_o(u):
 a8=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA19&M);aL7=db|A1_19;aR7=db|A2_19
 gb=u[2]&(~ME20&M);eL8=gb|E1_20;eR8=gb|E2_20;hb=u[3]&(~ME19&M);eL7=hb|E1_19;eR7=hb
 eR6=u[4];eL6=(eR6+DE18)&M;aL6=u[5];aR6=aL6^B31
 s=(A19-S0(a8))&M;T9L=(s-MAJ(a8,aL7,aL6))&M;T9R=(s-MAJ(a8,aR7,aR6))&M
 aL5=(E19-T9L)&M;aR5=(E19-T9R)&M;eL5=(T9L-S1(eL8)-CH(eL8,eL7,eL6)-KW19L)&M;eR5=(T9R-S1(eR8)-CH(eR8,eR7,eR6)-KW19R)&M
 T8L=(a8-S0(aL7)-MAJ(aL7,aL6,aL5))&M;T8R=(a8-S0(aR7)-MAJ(aR7,aR6,aR5))&M
 aL4=(eL8-T8L)&M;aR4=(eR8-T8R)&M;eL4=(T8L-S1(eL7)-CH(eL7,eL6,eL5)-KW18L)&M;eR4=(T8R-S1(eR7)-CH(eR7,eR6,eR5)-KW18R)&M
 T7L=(aL7-S0(aL6)-MAJ(aL6,aL5,aL4))&M;T7R=(aR7-S0(aR6)-MAJ(aR6,aR5,aR4))&M
 aL3=(eL7-T7L)&M;aR3=(eR7-T7R)&M;cEL3=(T7L-S1(eL6)-CH(eL6,eL5,eL4)-K17)&M;cER3=(T7R-S1(eR6)-CH(eR6,eR5,eR4)-K17R)&M
 T6L=(aL6-S0(aL5)-MAJ(aL5,aL4,aL3))&M;T6R=(aR6-S0(aR5)-MAJ(aR5,aR4,aR3))&M
 aL2=(eL6-T6L)&M;aR2=(eR6-T6R)&M;T5L=(aL5-S0(aL4)-MAJ(aL4,aL3,aL2))&M;T5R=(aR5-S0(aR4)-MAJ(aR4,aR3,aR2))&M
 aL1=(eL5-T5L)&M;aR1=(eR5-T5R)&M;T4L=(aL4-S0(aL3)-MAJ(aL3,aL2,aL1))&M;T4R=(aR4-S0(aR3)-MAJ(aR3,aR2,aR1))&M
 aL0=(eL4-T4L)&M;aR0=(eR4-T4R)&M;T3L=(aL3-S0(aL2)-MAJ(aL2,aL1,aL0))&M;T3R=(aR3-S0(aR2)-MAJ(aR2,aR1,aR0))&M
 T1L=(aL1-S0(aL0))&M;T1R=(aR1-S0(aR0))&M;C1L=(T5L-S1(eL4)-K15)&M;C1R=(T5R-S1(eR4)-K15)&M
 T2L=(aL2-S0(aL1)-(aL1&aL0))&M;T2R=(aR2-S0(aR1)-(aR1&aR0))&M
 return(cEL3,cER3,(cEL3-T3L)&M,(cER3-T3R)&M,(T6L-S1(eL5)-(eL5&eL4)-K16)&M,(T6R-S1(eR5)-(eR5&eR4)-K16R)&M,(~eL5)&M,(~eR5)&M,(-T2L)&M,(-T2R)&M,aL1^aL0,aR1^aR0,aL0,aR0,eL4,eR4,(DW7-(C1R-C1L-DW15)+(T1R-T1L))&M,T2L,T2R,(~eL4)&M,(~eR4)&M)
def _ld17(o,w17):
 cEL13,cER13,cAL9,cAR9,EL12cL,EL12cR,ne15L,ne15R,_,_,a1110xL,a1110xR,AL10,AR10,EL14,ER14,rhs16,T12cL,T12cR=o[:19]
 EL13=(cEL13-w17)&M;ER13=(cER13-w17)&M;AL9=(cAL9-w17)&M;AR9=(cAR9-w17)&M
 E12bL=(EL12cL-(ne15L&EL13))&M;E12bR=(EL12cR-(ne15R&ER13))&M
 return ((E12bL-(T12cL-(a1110xL&AL9)))&M,(E12bR-(T12cR-(a1110xR&AR9)))&M,E12bL,E12bR,AL10^AL9,AR10^AR9,((AR10&AR9)-(AL10&AL9)-(ER14&ER13)+(EL14&EL13)-rhs16)&M,EL13,ER13,AL9,AR9)
def _err(o,L,w16):return(((L[5]&((L[1]-w16)&M))-(L[4]&((L[0]-w16)&M)))-((o[20]&((L[3]-w16)&M))-(o[19]&((L[2]-w16)&M)))+L[6])&M
def _bs64_wc(o,L,w16,w17):
 eL,eR,aL,aR,cL,cR,nL,nR,bL,bR,xL,xR,A0,A1,E0,E1,rh=o[:17];cAL,cAR,cEL,cER,_,_,_,EL13,ER13,AL9,AR9=L
 bc=lambda c:M64 if c else 0;s=lambda ck,u,bi:(ck^u^bi,(((~ck)&M64)&(u|bi))|(u&bi));fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
 be13L=bc((eL&M21)<(w17&M21));be13R=bc((eR&M21)<(w17&M21));ba9L=bc((aL&M21)<(w17&M21));ba9R=bc((aR&M21)<(w17&M21))
 be12L=bc((cL&M21)<((nL&EL13)&M21));be12R=bc((cR&M21)<((nR&ER13)&M21));bewL=bc((cEL&M21)<(w16&M21));bewR=bc((cER&M21)<(w16&M21))
 cLi=(((cEL&M21)+(bL&M21)+((xL&AL9)&M21)+((~w16)&M21)+1)>>21)&3;cRi=(((cER&M21)+(bR&M21)+((xR&AR9)&M21)+((~w16)&M21)+1)>>21)&3
 caL0,caL1,caR0,caR1=bc(cLi&1),bc(cLi&2),bc(cRi&1),bc(cRi&2)
 lob=((MAJ(A1,AR9,(cAR-w16)&M)&M21)+(CH(E0,EL13,(cEL-w16)&M)&M21)-(MAJ(A0,AL9,(cAL-w16)&M)&M21)-(CH(E1,ER13,(cER-w16)&M)&M21)-(rh&M21)+(3<<21))&M
 ci=(lob>>21)&7;c0,c1,c2=bc(ci&1),bc(ci&2),bc(ci&4);alive=M64
 for K,X16,X17 in SL_CFG:
  u16=bc((w16>>K)&1)^X16;u17=bc((w17>>K)&1)^X17
  e13L,be13L=s(bc((eL>>K)&1),u17,be13L);e13R,be13R=s(bc((eR>>K)&1),u17,be13R)
  a9L,ba9L=s(bc((aL>>K)&1),u17,ba9L);a9R,ba9R=s(bc((aR>>K)&1),u17,ba9R)
  e12bL,be12L=s(bc((cL>>K)&1),bc((nL>>K)&1)&e13L,be12L);e12bR,be12R=s(bc((cR>>K)&1),bc((nR>>K)&1)&e13R,be12R)
  fsL,fk0L=fa(e12bL,bc((bL>>K)&1),bc((xL>>K)&1)&a9L);a8L,fk1L=fa(fsL,(~u16)&M64,caL0);caL0,caL1=fa(fk0L,fk1L,caL1)
  fsR,fk0R=fa(e12bR,bc((bR>>K)&1),bc((xR>>K)&1)&a9R);a8R,fk1R=fa(fsR,(~u16)&M64,caR0);caR0,caR1=fa(fk0R,fk1R,caR1)
  e12L,bewL=s(e12bL,u16,bewL);e12R,bewR=s(e12bR,u16,bewR)
  ar10,al10,er14,el14=bc((A1>>K)&1),bc((A0>>K)&1),bc((E1>>K)&1),bc((E0>>K)&1)
  majR=(ar10&a9R)^((ar10^a9R)&a8R);majL=(al10&a9L)^((al10^a9L)&a8L)
  chR=(er14&e13R)^(((~er14)&M64)&e12R);chL=(el14&e13L)^(((~el14)&M64)&e12L)
  s0_,c0_=fa(majR,chL,(~majL)&M64);s1_,c1_=fa(s0_,(~chR)&M64,(~bc((rh>>K)&1))&M64)
  alive&=(~(c0^s1_))&M64;sc,cc2=fa(c0_,c1_,c0&s1_);nc0=c1^sc;c1,c2=fa(c2,cc2,c1&sc);c0=nc0
 return alive
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NOUT*24)
 sp16=sp17=sbs=sal=seq=mp16=mp17=mbs=meq=bad=trp=0
 for j in range(NOUT):
  o=_mk_o(struct.unpack_from("<6I",raw,j*24));L0=_ld17(o,W17B);e0=_err(o,L0,W16B)
  op16=op17=obs=oal=oeq=0
  def dfs(lv,w16,w17,L,ce):
   nonlocal op16,op17,obs,oal,oeq,bad
   if lv==22:
    obs+=1;al=_bs64_wc(o,L,w16,w17)
    if al:
     oal+=1
     for k in range(64):
      if (al>>k)&1:
       oeq+=1;cw16=w16;cw17=w17
       for b in range(6):
        if (k>>b)&1:
         if BS_IS17[b]: cw17^=BS_VEC[b]
         else: cw16^=BS_VEC[b]
       hL=_ld17(o,cw17)
       if _err(o,hL,cw16)!=0: bad+=1
    return
   if PFX_IS17[lv]: op17+=1
   else: op16+=1
   chk=PFX_CHK[lv]
   if (ce&chk)==0: dfs(lv+1,w16,w17,L,ce)
   if PFX_IS17[lv]:
    nw17=w17^PFX_VEC[lv];nL=_ld17(o,nw17);ne=_err(o,nL,w16)
    if (ne&chk)==0: dfs(lv+1,w16,nw17,nL,ne)
   else:
    nw16=w16^PFX_VEC[lv];ne=_err(o,L,nw16)
    if (ne&chk)==0: dfs(lv+1,nw16,w17,L,ne)
  dfs(0,W16B,W17B,L0,e0)
  sp16+=op16;sp17+=op17;sbs+=obs;sal+=oal;seq+=oeq
  if op16>mp16: mp16=op16
  if op17>mp17: mp17=op17
  if obs>mbs: mbs=obs
  if oeq>meq: meq=oeq
  if op16>16384 or op17>32768 or obs>8192 or oal>1024 or oeq>4096: trp+=1
 return {"n":NOUT,"sum_pfx16":sp16,"sum_pfx17":sp17,"sum_bs64":sbs,"sum_alive":sal,"sum_eq16":seq,"max_pfx16":mp16,"max_pfx17":mp17,"max_bs64":mbs,"max_eq16":meq,"bs64_kat_ok":1 if bad==0 else 0,"trips_outer":trp,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r43_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
