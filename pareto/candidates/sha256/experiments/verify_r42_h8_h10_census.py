import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;M21=(1<<21)-1
EID=b"r42-v4c-h8-h10-census";NOUT=16
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW18=0x9F925B84;RW17=0xFD0C39AD;W15B=0x435C9680;W16B=0x956A1434
DW17=0xEEFFE000;DW16=0x09FE0000;DW15=0x7EABBE80;DW14=0x20C810A2;DW13=0xFFDFD000;DW6=0x81544080
K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7
A18=(RCA+RW18)&M;E18=(RCE+RW18)&M;KW18L=(K18+RW18)&M;KW18R=(K18+RW18+B31)&M;KW17L=(K17+RW17)&M;KW17R=(K17+RW17+DW17)&M
K16R=(K16+DW16)&M;K15R=(K15+DW15)&M
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=E1_19=0x20040200;DE18=0x7FFFFE00
PFX_IS16=(0,1,0,1,0,0,1,1,0,1,1,1,1,0,1,1,0,0,1,0,0,1)
PFX_VEC=(0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000)
PFX_CHK=(0x0,0x1,0x1,0x3,0x7,0x7,0x1F,0x3F,0x3F,0x7F,0xFF,0x1FF,0x3FF,0x3FF,0x7FF,0xFFF,0x1FFF,0x1FFF,0xFFFF,0x1FFFF,0x3FFFF,0x1FFFFF)
BS_IS16=(0,1,1,0,0,1);BS_VEC=(0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000)
L0,L1,L2,L3,L4,L5=0xAAAAAAAAAAAAAAAA,0xCCCCCCCCCCCCCCCC,0xF0F0F0F0F0F0F0F0,0xFF00FF00FF00FF00,0xFFFF0000FFFF0000,0xFFFFFFFF00000000
SL_CFG=((21,L0,0),(22,0,L1),(23,0,0),(24,0,L2),(25,0,0),(26,0,L2),(27,L3,0),(28,L4,0),(29,0,0),(30,0,L5),(31,L3,0))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _mk_o(u):
 A17=(u[0]&(~(CXA|0x58A91495)&M))|(RAPM|0x50081084);db=u[1]&(~MA19&M);AL16=db|A1_19;AR16=db|A2_19
 gb=u[2]&(~(ME20|0x50A11494)&M);EL17=gb|(E1_20|0x40001084);ER17=gb|(E2_20|0x40001084);hb=u[3]&(~ME19&M);EL16=hb|E1_19;ER16=hb
 ER15=u[4]|0x40000200;EL15=(ER15+DE18)&M;AL15=u[5];AR15=AL15^B31
 a18s=(A18-S0(A17))&M;T18L=(a18s-MAJ(A17,AL16,AL15))&M;T18R=(a18s-MAJ(A17,AR16,AR15))&M
 AL14=(E18-T18L)&M;AR14=(E18-T18R)&M;EL14=(T18L-S1(EL17)-CH(EL17,EL16,EL15)-KW18L)&M;ER14=(T18R-S1(ER17)-CH(ER17,ER16,ER15)-KW18R)&M
 T17L=(A17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(A17-S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;EL13=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-KW17L)&M;ER13=(T17R-S1(ER16)-CH(ER16,ER15,ER14)-KW17R)&M
 T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;cEL12=(T16L-S1(EL15)-CH(EL15,EL14,EL13)-K16)&M;cER12=(T16R-S1(ER15)-CH(ER15,ER14,ER13)-K16R)&M
 T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M
 T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AR11))&M;AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
 T13L=(AL13-S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MAJ(AR12,AR11,AR10))&M
 AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M;T12L=(AL12-S0(AL11)-MAJ(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-MAJ(AR11,AR10,AR9))&M
 T10Lb=(AL10-S0(AL9))&M;T10Rb=(AR10-S0(AR9))&M;CE10Lb=(T14L-S1(EL13)-K14)&M;CE10Rb=(T14R-S1(ER13)-K14)&M
 cAL8=(cEL12-T12L)&M;cAR8=(cER12-T12R)&M
 EL11cL=(T15L-S1(EL14)-(EL14&EL13)-K15)&M;EL11cR=(T15R-S1(ER14)-(ER14&ER13)-K15R)&M
 ne14L=(~EL14)&M;ne14R=(~ER14)&M;T11cL=(AL11-S0(AL10)-(AL10&AL9))&M;T11cR=(AR11-S0(AR10)-(AR10&AR9))&M
 bA7L=(-T11cL)&M;bA7R=(-T11cR)&M;a109xL=AL10^AL9;a109xR=AR10^AR9;ne13L=(~EL13)&M;ne13R=(~ER13)&M
 rhs15=(DW6-(CE10Rb-CE10Lb-DW14)+(T10Rb-T10Lb))&M
 return (cEL12,cER12,cAL8,cAR8,EL11cL,EL11cR,ne14L,ne14R,bA7L,bA7R,a109xL,a109xR,AL9,AR9,EL13,ER13,rhs15,T11cL,T11cR,ne13L,ne13R)
def _ld16(o,w16):
 cEL12,cER12,cAL8,cAR8,EL11cL,EL11cR,ne14L,ne14R,_,_,a109xL,a109xR,AL9,AR9,EL13,ER13,rhs15,T11cL,T11cR=o[:19]
 EL12=(cEL12-w16)&M;ER12=(cER12-w16)&M;AL8=(cAL8-w16)&M;AR8=(cAR8-w16)&M
 E11bL=(EL11cL-(ne14L&EL12))&M;E11bR=(EL11cR-(ne14R&ER12))&M
 T11L=(T11cL-(a109xL&AL8))&M;T11R=(T11cR-(a109xR&AR8))&M
 return ((E11bL-T11L)&M,(E11bR-T11R)&M,E11bL,E11bR,AL9^AL8,AR9^AR8,((AR9&AR8)-(AL9&AL8)-(ER13&ER12)+(EL13&EL12)-rhs15)&M,EL12,ER12,AL8,AR8)
def _err(o,L,w15):
 return (((L[5]&((L[1]-w15)&M))-(L[4]&((L[0]-w15)&M)))-((o[20]&((L[3]-w15)&M))-(o[19]&((L[2]-w15)&M)))+L[6])&M
def _bs64_wc(o,L,w15,w16):
 cEL12,cER12,cAL8,cAR8,EL11cL,EL11cR,ne14L,ne14R,bA7L,bA7R,a109xL,a109xR,AL9,AR9,EL13,ER13,rhs15=o[:17]
 cAL,cAR,cEL,cER,_,_,_,EL12,ER12,AL8,AR8=L
 bc=lambda c:M64 if c else 0
 be12L=bc((cEL12&M21)<(w16&M21));be12R=bc((cER12&M21)<(w16&M21))
 ba8L=bc((cAL8&M21)<(w16&M21));ba8R=bc((cAR8&M21)<(w16&M21))
 be11L=bc((EL11cL&M21)<((ne14L&EL12)&M21));be11R=bc((EL11cR&M21)<((ne14R&ER12)&M21))
 bewL=bc((cEL&M21)<(w15&M21));bewR=bc((cER&M21)<(w15&M21))
 loL=(cEL&M21)+(bA7L&M21)+((a109xL&AL8)&M21)+((~w15)&M21)+1
 loR=(cER&M21)+(bA7R&M21)+((a109xR&AR8)&M21)+((~w15)&M21)+1
 cLi=(loL>>21)&3;cRi=(loR>>21)&3;caL0,caL1,caR0,caR1=bc(cLi&1),bc(cLi&2),bc(cRi&1),bc(cRi&2)
 AL7=(cAL-w15)&M;AR7=(cAR-w15)&M;EL11=(cEL-w15)&M;ER11=(cER-w15)&M
 lob=((MAJ(AR9,AR8,AR7)&M21)+(CH(EL13,EL12,EL11)&M21)-(MAJ(AL9,AL8,AL7)&M21)-(CH(ER13,ER12,ER11)&M21)-(rhs15&M21)+(3<<21))&M
 ci=(lob>>21)&7;c0,c1,c2=bc(ci&1),bc(ci&2),bc(ci&4);alive=M64
 for K,X15,X16 in SL_CFG:
  u15=(M64 if (w15>>K)&1 else 0)^X15;u16=(M64 if (w16>>K)&1 else 0)^X16
  s=lambda ck,u,bi:(ck^u^bi,(((~ck)&M64)&(u|bi))|(u&bi))
  fa=lambda a,b,c:(a^b^c,(a&b)|((a^b)&c))
  e12L,be12L=s(bc((cEL12>>K)&1),u16,be12L);e12R,be12R=s(bc((cER12>>K)&1),u16,be12R)
  a8L,ba8L=s(bc((cAL8>>K)&1),u16,ba8L);a8R,ba8R=s(bc((cAR8>>K)&1),u16,ba8R)
  e11bL,be11L=s(bc((EL11cL>>K)&1),bc((ne14L>>K)&1)&e12L,be11L)
  e11bR,be11R=s(bc((EL11cR>>K)&1),bc((ne14R>>K)&1)&e12R,be11R)
  fsL,fk0L=fa(e11bL,bc((bA7L>>K)&1),bc((a109xL>>K)&1)&a8L);a7L,fk1L=fa(fsL,(~u15)&M64,caL0);caL0,caL1=fa(fk0L,fk1L,caL1)
  fsR,fk0R=fa(e11bR,bc((bA7R>>K)&1),bc((a109xR>>K)&1)&a8R);a7R,fk1R=fa(fsR,(~u15)&M64,caR0);caR0,caR1=fa(fk0R,fk1R,caR1)
  e11L,bewL=s(e11bL,u15,bewL);e11R,bewR=s(e11bR,u15,bewR)
  ar9,al9,er13,el13=bc((AR9>>K)&1),bc((AL9>>K)&1),bc((ER13>>K)&1),bc((EL13>>K)&1)
  majR=(ar9&a8R)^((ar9^a8R)&a7R);majL=(al9&a8L)^((al9^a8L)&a7L)
  chR=(er13&e12R)^(((~er13)&M64)&e11R);chL=(el13&e12L)^(((~el13)&M64)&e11L)
  s0_,c0_=fa(majR,chL,(~majL)&M64);s1_,c1_=fa(s0_,(~chR)&M64,(~bc((rhs15>>K)&1))&M64)
  alive&=(~(c0^s1_))&M64;sc,cc2=fa(c0_,c1_,c0&s1_);nc0=c1^sc;c1,c2=fa(c2,cc2,c1&sc);c0=nc0
 return alive
def _cnt3w(ar9,ar8,al9,al8,er13,er12,el13,el12,cAR,cAL,cER,cEL,rh):
 c8=c12=c16=0
 stk=[(0,0,0,0,0,0)]
 while stk:
  b,bAR,bAL,bER,bEL,cy=stk.pop()
  if b==8: c8+=1
  elif b==12: c12+=1
  elif b==16: c16+=1;continue
  xR=(ar9>>b)&1;yR=(ar8>>b)&1;xL=(al9>>b)&1;yL=(al8>>b)&1
  pR=(er13>>b)&1;qR=(er12>>b)&1;pL=(el13>>b)&1;qL=(el12>>b)&1
  kAR=(cAR>>b)&1;kAL=(cAL>>b)&1;kER=(cER>>b)&1;kEL=(cEL>>b)&1;rb=(rh>>b)&1
  for wb in (0,1):
   dAR=kAR-wb-bAR;zAR=dAR&1;nAR=1 if dAR<0 else 0
   dAL=kAL-wb-bAL;zAL=dAL&1;nAL=1 if dAL<0 else 0
   dER=kER-wb-bER;zER=dER&1;nER=1 if dER<0 else 0
   dEL=kEL-wb-bEL;zEL=dEL&1;nEL=1 if dEL<0 else 0
   mR=(xR&yR)|((xR|yR)&zAR);mL=(xL&yL)|((xL|yL)&zAL)
   hR=qR if pR else zER;hL=qL if pL else zEL
   s=mR+hL-mL-hR-rb+cy
   if (s&1)==0: stk.append((b+1,nAR,nAL,nER,nEL,s>>1))
 return c8,c12,c16
def _eval_trial(sb,ti):
 rt=hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest();raw=hashlib.shake_256(rt).digest(NOUT*24)
 sp15=sp16=sbs=seq=bad=trp=nout_run=0
 p8=p12=p16=q8=q12=q16=0
 st=int.from_bytes(rt[:8],"big")
 for j in range(NOUT):
  nout_run+=1
  o=_mk_o(struct.unpack_from("<6I",raw,j*24));L0=_ld16(o,W16B);e0=_err(o,L0,W15B)
  op15=op16=obs=oal=oeq=0
  def dfs(lv,w15,w16,L,ce):
   nonlocal op15,op16,obs,oal,oeq,bad
   if lv==22:
    obs+=1;al=_bs64_wc(o,L,w15,w16)
    if al:
     oal+=1
     for k in range(64):
      if (al>>k)&1:
       oeq+=1;cw15=w15;cw16=w16
       for b in range(6):
        if (k>>b)&1:
         if BS_IS16[b]: cw16^=BS_VEC[b]
         else: cw15^=BS_VEC[b]
       hL=_ld16(o,cw16)
       if _err(o,hL,cw15)!=0: bad+=1
    return
   if PFX_IS16[lv]: op16+=1
   else: op15+=1
   chk=PFX_CHK[lv]
   if (ce&chk)==0: dfs(lv+1,w15,w16,L,ce)
   if PFX_IS16[lv]:
    nw16=w16^PFX_VEC[lv];nL=_ld16(o,nw16);ne=_err(o,nL,w15)
    if (ne&chk)==0: dfs(lv+1,w15,nw16,nL,ne)
   else:
    nw15=w15^PFX_VEC[lv];ne=_err(o,L,nw15)
    if (ne&chk)==0: dfs(lv+1,nw15,w16,L,ne)
  dfs(0,W15B,W16B,L0,e0)
  sp15+=op15;sp16+=op16;sbs+=obs;seq+=oeq
  if op15>16384 or op16>32768 or obs>4096 or oal>1024 or oeq>4096: trp+=1
  a8,a12,a16=_cnt3w(o[13],L0[10],o[12],L0[9],o[15],L0[8],o[14],L0[7],L0[1],L0[0],L0[3],L0[2],o[16])
  p8+=a8;p12+=a12;p16+=a16
  qu=[]
  for _ in range(13):
   st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;qu.append((z^(z>>31))&0xFFFF)
  b8,b12,b16=_cnt3w(*qu)
  q8+=b8;q12+=b12;q16+=b16
 n_ex=1008 if ti==0 else 48
 raw2=hashlib.shake_256(rt+b"H4-3W-EX").digest(n_ex*24)
 for j2 in range(n_ex):
  o2=_mk_o(struct.unpack_from("<6I",raw2,j2*24));L2=_ld16(o2,W16B)
  a8,a12,a16=_cnt3w(o2[13],L2[10],o2[12],L2[9],o2[15],L2[8],o2[14],L2[7],L2[1],L2[0],L2[3],L2[2],o2[16])
  p8+=a8;p12+=a12;p16+=a16
  qu=[]
  for _ in range(13):
   st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;qu.append((z^(z>>31))&0xFFFF)
  b8,b12,b16=_cnt3w(*qu)
  q8+=b8;q12+=b12;q16+=b16
 nw=64 if ti==0 else 16;ws=[]
 for _ in range(nw):
  c=0
  for _ in range(16):
   st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z^=(z>>31)
   if (z&31)==0: c+=1
  ws.append(c)
 mw=sum(ws)/float(nw);vw=sum((x-mw)**2 for x in ws)/float(nw-1)
 return {"n":nout_run,"sum_pfx15":sp15,"sum_pfx16":sp16,"sum_bs64":sbs,"sum_eq15":seq,"bs64_kat_ok":1 if bad==0 else 0,"trips_outer":trp,"prod8":p8,"q8":q8,"prod12":p12,"q12":q12,"prod16":p16,"q16":q16,"h10_arr_sum":sum(ws),"h10_disp":round(vw/mw,4) if mw else 0.0,"complete":1}
def main():
 t0=time.perf_counter();trs=json.load(sys.stdin).get("trials",[]);out=[]
 for tr in trs:
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bytes.fromhex(str(tr["seed"])),ti)})
 json.dump({"schema_version":1,"trials":out},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
 sys.stderr.write(f"[verify_r42_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
