"""Pure-Python stdlib R43 v4 288-core 25b-CG+2q-SG panel digest/Campbell-M12 LCB check + paired Arm A vs runtime Arm R check (0 file reads)."""
import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF; M64=0xFFFFFFFFFFFFFFFF; B31=0x80000000; EID=b"r43-v4-h6-panel-sel"
RCA=0x0B4D133C; RCE=0x8AA5001A; RW19=0x9F925B84; RW18=0xFD0C39AD; RW17=0xC5FFA67E
DW18=0xEEFFE000; DW17=0x09FE0000; DW7=0xFFFF7CE0
CXA=RAPM=0xA2140240; CME2=0x200C2000; CVE2=0x20040000
MA19=0x22140240; A1_19=0x02000040; A2_19=0x20140200; ME20=0x00082200; E1_20=0x00000200; E2_20=0x00082000; ME19=0x00040200; DE18=0x7FFFFE00
C0M=0x58A91495; C0V=0x50081084; C2M=0x50A11494; C2V=0x40001084; C4V=0x40000200
DEN=float(1<<37); SG_REF=190464.0; F7_REF=466944.0
R43_G_WIN=103802590480032862413871994590461952; LAM_LCB=4.300000
EXP_PANEL_SHA="fb574fc3a2597ca231d1329bea9d2269d24a550d1e2d2b447fcaeb52025029c8"
PANEL_B64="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"
FAC=float(R43_G_WIN)*float(1<<34)*(F7_REF/float(1<<32))*(SG_REF*0.125)/(2.0**128)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274325C001,0x202612274325C102,0x202612274325C203)
BWL7=(1074320976,449814612,1014308453,2921754231,2590703155,2612780083,2596426528,1188512308,3480780412)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32
 t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def _core_from_u(u):
 A18=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V); db=u[1]&(~MA19&M32); AL17=db|A1_19; AR17=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32); EL18=gb|(E1_20|C2V); ER18=gb|(E2_20|C2V); hb=u[3]&(~ME19&M32); EL17=hb|ME19; ER17=hb
 ER16=u[4]|C4V; EL16=(ER16+DE18)&M32; AL16=u[5]; AR16=AL16^B31
 A19=(RCA+RW19)&M32; E19=(RCE+RW19)&M32; a19s=(A19 -_S0(A18))&M32
 t19L=(a19s -((A18&AL17)^(A18&AL16)^(AL17&AL16)))&M32; t19R=(a19s -((A18&AR17)^(A18&AR16)^(AR17&AR16)))&M32
 AL15=(E19 -t19L)&M32; AR15=(E19 -t19R)&M32
 EL15=(t19L -_S1(EL18)-((EL18&EL17)^((~EL18&M32)&EL16))-K43[19]-RW19)&M32
 ER15=(t19R -_S1(ER18)-((ER18&ER17)^((~ER18&M32)&ER16))-K43[19]-((RW19+B31)&M32))&M32
 t18L=(A18 -_S0(AL17)-((AL17&AL16)^(AL17&AL15)^(AL16&AL15)))&M32; t18R=(A18 -_S0(AR17)-((AR17&AR16)^(AR17&AR15)^(AR16&AR15)))&M32
 AL14=(EL18 -t18L)&M32; AR14=(ER18 -t18R)&M32
 EL14=(t18L -_S1(EL17)-((EL17&EL16)^((~EL17&M32)&EL15))-K43[18]-RW18)&M32
 ER14=(t18R -_S1(ER17)-((ER17&ER16)^((~ER17&M32)&ER15))-K43[18]-((RW18+DW18)&M32))&M32
 L20=(A19,A18,AL17,AL16,E19,EL18,EL17,EL16); R20=(A19,A18,AR17,AR16,E19,ER18,ER17,ER16)
 ck=hashlib.sha256(struct.pack("<8I",AL17,AL16,AL15,AL14,EL17,EL16,EL15,EL14)).digest()[:8]
 return L20,R20,ck,(AL15,AR15,AL14,AR14,EL15,ER15,EL14,ER14)
def _arch_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64); u=[]
 for _ in range(6):st,z=r64(st); u.append(z&M32)
 return _core_from_u(u)
def _rt_core(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-r43-v4"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ci in range(1,65):
  u=[]
  for _ in range(6):st,z=r64(st); u.append(z&M32)
  L20,R20,ck,(AL15,AR15,AL14,AR14,EL15,ER15,EL14,ER14)=_core_from_u(u)
  AL17,AL16,EL17,EL16=L20[2],L20[3],L20[6],L20[7]
  AR17,AR16,ER17,ER16=R20[2],R20[3],R20[6],R20[7]
  T17L=(AL17 -_S0(AL16)-((AL16&AL15)^(AL16&AL14)^(AL15&AL14)))&M32
  T17R=(AR17 -_S0(AR16)-((AR16&AR15)^(AR16&AR14)^(AR15&AR14)))&M32
  AL13=(EL17 -T17L)&M32; AR13=(ER17 -T17R)&M32
  EL13=(T17L -_S1(EL16)-((EL16&EL15)^((~EL16&M32)&EL14))-K43[17]-RW17)&M32
  ER13=(T17R -_S1(ER16)-((ER16&ER15)^((~ER16&M32)&ER14))-K43[17]-DW17 -RW17)&M32
  if (((AL13 -AR13)^(EL13 -ER13))&0xF)==0:
   return ci,0,L20,R20,ck
 return 64,1,None,None,None
def _eval_out(sb,ti,sl,L20,R20,ck,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-r43-v4"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 g8=t8=fail=0
 for _ in range(nd):
  L=L20; R=R20; W=[0]*7+list(BWL7)+[0]*27
  for k in range(7):st,z=r64(st); W[k]=z&M32
  for t in range(16,43):W[t]=(_s1(W[t -2])+W[t -7]+_s0(W[t -15])+W[t -16])&M32
  L21=stp(*L,W[20],K43[20]); R21=stp(*R,W[20],K43[20])
  if ((L21[0]-R21[0])&M32)!=B31 or L21[4]!=R21[4]:fail+=1
  L=L21; R=R21
  for r in range(21,28):L=stp(*L,W[r],K43[r]); R=stp(*R,W[r],K43[r])
  if (((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
  L=stp(*L,W[28],K43[28]); R=stp(*R,(W[28]+B31)&M32,K43[28])
  for r in range(29,43):L=stp(*L,W[r],K43[r]); R=stp(*R,W[r],K43[r])
  if ((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,t8,fail
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHHH",raw,10*i) for i in range(288)]
 cl=[]; g1s=[]; cb=[[],[],[]]; cg=[[],[],[]]; tr43=tf28=0; rs=[]
 for ci,(sg64,r43,f28,e1) in enumerate(prows):
  coh=ci//96; e0=r43 -e1; Rc=sg64/SG_REF; p2q=r43/DEN; pr_=Rc*p2q
  gi=1.0 -math.exp(-FAC*pr_); tr43+=r43; tf28+=f28; rs.append(Rc)
  cl.append(f'{{"core":{ci},"cohort":{coh},"valid_w18":64,"sum_sg_64":{sg64},"R_2q":{Rc:.8f},"r43":{r43},"f28":{f28},"e1":{e1},"e0":{e0},"p_2q":{p2q:.16e},"prod_i":{pr_:.16e}}}')
  g1s.append(gi); cb[coh].append(-math.log2(pr_)); cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 tr12=1.0 if LAM_LCB>=13.0 else min(1.0,math.exp(13.0 -LAM_LCB)*((LAM_LCB/13.0)**13))
 d99=1.0 -0.01**(1.0/288.0); d99c=1.0 -0.01**(1.0/96.0); l200=math.log(200.0)
 qos=(1.0 -d99)*min(g1s)
 pos=(1.0 -math.exp(-LAM_LCB*qos))-((1.0 -qos)**12)*tr12 -5e-5
 qcs=[(1.0 -d99c)*min(c) for c in cg]
 qst=sum(qcs)/3.0; qcm=min(qcs)
 pstrat=(1.0 -math.exp(-LAM_LCB*qst))-((1.0 -qst)**12)*tr12 -5e-5
 cmin=(1.0 -math.exp(-LAM_LCB*qcm))-((1.0 -qcm)**12)*tr12 -5e-5
 gm=sum(g1s)/288.0; gv=sum((x -gm)**2 for x in g1s)/287.0
 qeb=max(0.0,gm -(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))
 peb=(1.0 -math.exp(-LAM_LCB*qeb))-((1.0 -qeb)**12)*tr12 -5e-5
 ms=[sum(c)/96.0 for c in cb]; vs=[sum((x -ms[i])**2 for x in cb[i])/95.0 for i in range(3)]; mg=sum(ms)/3.0
 af=(sum(96.0*(m -mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return (288 if pdok else 0),pdok,round(pos,6),round(pstrat,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf28/float(tr43),6),round(sum(rs)/288.0,6)
def main():
 pl=json.loads(sys.stdin.read()); pok,pdok,pos,pstrat,peb,cmin,af,t90,f28r,rmean=eval_panel(); out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0))); sb=bytes.fromhex(str(tr["seed"]))
  ag8=at8=ad=rg8=rt8=rd=rc=rn=fl=0
  for sl in (0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-r43-v4"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   L20,R20,ck,_=_arch_core(aid); g8,t8,f0=_eval_out(sb,ti,sl,L20,R20,ck,16); ad+=16; ag8+=g8; at8+=t8; fl+=f0
   c1,nc,rL,rR,rck=_rt_core(sb,ti,sl); rc+=c1; rn+=nc
   if not nc:
    g8,t8,f1=_eval_out(sb,ti,sl,rL,rR,rck,16); rd+=16; rg8+=g8; rt8+=t8; fl+=f1
  if ti==0:
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pstrat,"p_eb99_bg1":peb,
                   "coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f28_given_43r":f28r,"R_2q_mean":rmean,
                   "a_g8":ag8,"r_g8":rg8,"r_nocore":rn,"fail_cnt":fl}
  else:
   obs={"a_draws":ad,"a_g8":ag8,"a_tail8":at8,"r_cands":rc,"r_nocore":rn,"r_draws":rd,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
