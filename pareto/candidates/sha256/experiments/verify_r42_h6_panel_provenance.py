import base64,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r42-v4c-h6-panel-sel"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW18=0x9F925B84;RW17=0xFD0C39AD;RW16=0x956A1434;DW17=0xEEFFE000;DW16=0x09FE0000;DW14=0x20C810A2;DW6=0x81544080
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
DEN=137438953472.0;SG_REF=190464.0;F6_C=18112.0;F7_MIN=32768.0;R42_G_WIN=20042498786092442001456467403218092032;LAM_LCB=9.250000
EXP_PANEL_SHA="92846630fe125cf702a5035db5a6e2e1e7b977d255a8ee5a503130aa08f8bbe0"
PANEL_B64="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"
FAC=float(R42_G_WIN)*65536.0*(F6_C*F7_MIN*SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274217C001,0x202612274217C102,0x202612274217C203)
BWL=(0x676FEEC7,0x1F7F711F,0x60A7CCDD,0x6D5FA076,0xE85CCA10,0xF8128F2A,0x2E084290,0x30F99C84,0x5CCB674A,0x5AD2C480,0x1C819E82,0x4002B804,0x04014882,0x191D0CC1,0x8F7E7C78,0xE15D9280)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _core_from_u(u):
 A17=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL16=db|A1_19;AR16=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL17=gb|(E1_20|C2V);ER17=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL16=hb|ME19;ER16=hb
 ER15=u[4]|C4V;EL15=(ER15+DE18)&M32;AL15=u[5];AR15=AL15^B31
 A18=(RCA+RW18)&M32;E18=(RCE+RW18)&M32;a18s=(A18-_S0(A17))&M32
 t18L=(a18s-((A17&AL16)^(A17&AL15)^(AL16&AL15)))&M32;t18R=(a18s-((A17&AR16)^(A17&AR15)^(AR16&AR15)))&M32
 AL14=(E18-t18L)&M32;AR14=(E18-t18R)&M32
 EL14=(t18L-_S1(EL17)-((EL17&EL16)^((~EL17&M32)&EL15))-K42[18]-RW18)&M32
 ER14=(t18R-_S1(ER17)-((ER17&ER16)^((~ER17&M32)&ER15))-K42[18]-((RW18+B31)&M32))&M32
 t17L=(A17-_S0(AL16)-((AL16&AL15)^(AL16&AL14)^(AL15&AL14)))&M32;t17R=(A17-_S0(AR16)-((AR16&AR15)^(AR16&AR14)^(AR15&AR14)))&M32
 AL13=(EL17-t17L)&M32;AR13=(ER17-t17R)&M32
 EL13=(t17L-_S1(EL16)-((EL16&EL15)^((~EL16&M32)&EL14))-K42[17]-RW17)&M32
 ER13=(t17R-_S1(ER16)-((ER16&ER15)^((~ER16&M32)&ER14))-K42[17]-((RW17+DW17)&M32))&M32
 L18=(A18,A17,AL16,AL15,E18,EL17,EL16,EL15);R18=(A18,A17,AR16,AR15,E18,ER17,ER16,ER15)
 ck=hashlib.sha256(struct.pack("<8I",AL16,AL15,AL14,AL13,EL16,EL15,EL14,EL13)).digest()[:8]
 return L18,R18,ck,(AL14,AR14,AL13,AR13,EL14,ER14,EL13,ER13)
def _arch_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return _core_from_u(u)
def _rt_core(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ci in range(1,65):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M32)
  L18,R18,ck,(AL14,AR14,AL13,AR13,EL14,ER14,EL13,ER13)=_core_from_u(u)
  AL16,AL15,EL16,EL15=L18[2],L18[3],L18[6],L18[7]
  AR16,AR15,ER16,ER15=R18[2],R18[3],R18[6],R18[7]
  T16L=(AL16-_S0(AL15)-((AL15&AL14)^(AL15&AL13)^(AL14&AL13)))&M32;T16R=(AR16-_S0(AR15)-((AR15&AR14)^(AR15&AR13)^(AR14&AR13)))&M32
  AL12=(EL16-T16L)&M32;AR12=(ER16-T16R)&M32
  EL12=(T16L-_S1(EL15)-((EL15&EL14)^((~EL15&M32)&EL13))-K42[16]-RW16)&M32
  ER12=(T16R-_S1(ER15)-((ER15&ER14)^((~ER15&M32)&ER13))-K42[16]-DW16-RW16)&M32
  if (((AL12-AR12)^(EL12-ER12))&0xF)==0: return ci,0,L18,R18,ck
 return 64,1,None,None,None
def _eval_out(sb,ti,sl,L18,R18,ck,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 g8=t8=fail=0
 for _ in range(nd):
  L=L18;R=R18;W=list(BWL)+[0]*26
  for k in range(6):st,z=r64(st);W[k]=z&M32
  for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L19=stp(*L,W[19],K42[19]);R19=stp(*R,W[19],K42[19])
  if ((L19[0]-R19[0])&M32)!=B31 or L19[4]!=R19[4]: fail+=1
  L=L19;R=R19
  for r in range(20,27):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  if (((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0: t8+=1
  L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&M32,K42[27])
  for r in range(28,42):L=stp(*L,W[r],K42[r]);R=stp(*R,W[r],K42[r])
  if ((L[0]^R[0])&0xFF)==0: g8+=1
 return g8,t8,fail
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHHHH",raw,12*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr42=tf27=0;rs=[]
 for ci,(sg64,fl42,fl27,pn42,pn27) in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pfl=fl42/DEN;pr=Rc*pfl;gi=1.0-math.exp(-FAC*pr);tr42+=fl42;tf27+=fl27;rs.append(Rc)
  cl.append('{"core":%d,"cohort":%d,"valid_w17":64,"sum_sg_64":%d,"R_core":%.8f,"pin_r42":%d,"pin_f27":%d,"fl_r42":%d,"fl_f27":%d,"fl_p":%.16e,"prod_i":%.16e}' % (ci,coh,sg64,Rc,pn42,pn27,fl42,fl27,pfl,pr))
  g1s.append(gi);cb[coh].append(-math.log2(pr));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5;pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return prows,288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf27/float(tr42),6),round(sum(rs)/288.0,6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());prows,pok,pdok,pos,pst,peb,cmin,af,t90,f27r,rmean=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  ag8=at8=ad=rg8=rt8=rd=rc=rn=fl=0
  for sl in (0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   L18,R18,ck,_=_arch_core(aid);g8,t8,f0=_eval_out(sb,ti,sl,L18,R18,ck,16);ad+=16;ag8+=g8;at8+=t8;fl+=f0
   c1,nc,rL,rR,rck=_rt_core(sb,ti,sl);rc+=c1;rn+=nc
   if not nc:
    g8,t8,f1=_eval_out(sb,ti,sl,rL,rR,rck,16);rd+=16;rg8+=g8;rt8+=t8;fl+=f1
  if ti==0:
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f27_given_42r":f27r,"R_mean":rmean,"a_g8":ag8,"r_g8":rg8,"r_nocore":rn,"fail_cnt":fl,"complete":1}
  else:
   obs={"a_draws":ad,"a_g8":ag8,"a_tail8":at8,"r_cands":rc,"r_nocore":rn,"r_draws":rd,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
