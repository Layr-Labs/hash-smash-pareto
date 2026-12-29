import base64,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r41-v6h-h6-panel-sel"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW17=0x9F925B84;RW16=0xFD0C39AD;RW15=0x956A1434;DW16=0xEEFFE000;DW15=0x09FE0000;DW5=0x81544180
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
DEN=137438953472.0;SG_REF=190464.0;F5_C=18112.0;R41_G_WIN=822898240750961086460441395200;LAM_LCB=187.0617;K_CAP=208;BZ_CAP=0.02
EXP_PANEL_SHA="777cbc719dccb7636ba2eebfccced4a3047991c4d01b4c3a45565084d1021cb6"
PANEL_B64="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"
FAC=float(R41_G_WIN)*65536.0*(F5_C*SG_REF*0.125)/(2.0**128)
FAC_ARCH=float(173524518968678144974645293481984)*65536.0*(F5_C*SG_REF*0.125)/(2.0**128)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K41=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
COH=(0x202612264106C001,0x202612264106C102,0x202612264106C203)
BWL=(0xBE888BCD,0x60DF6C7F,0x725580A5,0x5C8B7DF7,0x6C0CA3F5,0x3A09687C,0xED180F26,0xA73CBF81,0x300684ED,0xE3AF1660,0xCE929A26,0x8DF3F981,0x4A4E6110,0x8F387479,0x79FF8282,0x956A1434)
_s0= lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1= lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0= lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1= lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32; return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64; return st,z^(z>>31)
def _core_from_u(u):
 A16=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL15=db|A1_19;AR15=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL16=gb|(E1_20|C2V);ER16=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL15=hb|ME19;ER15=hb
 ER14=u[4]|C4V;EL14=(ER14+DE18)&M32;AL14=u[5];AR14=AL14^B31
 A17=(RCA+RW17)&M32;E17=(RCE+RW17)&M32;a17s=(A17-_S0(A16))&M32
 t17L=(a17s-((A16&AL15)^(A16&AL14)^(AL15&AL14)))&M32;t17R=(a17s-((A16&AR15)^(A16&AR14)^(AR15&AR14)))&M32
 AL13=(E17-t17L)&M32;AR13=(E17-t17R)&M32
 EL13=(t17L-_S1(EL16)-((EL16&EL15)^((~EL16&M32)&EL14))-K41[17]-RW17)&M32
 ER13=(t17R-_S1(ER16)-((ER16&ER15)^((~ER16&M32)&ER14))-K41[17]-((RW17+B31)&M32))&M32
 t16L=(A16-_S0(AL15)-((AL15&AL14)^(AL15&AL13)^(AL14&AL13)))&M32;t16R=(A16-_S0(AR15)-((AR15&AR14)^(AR15&AR13)^(AR14&AR13)))&M32
 AL12=(EL16-t16L)&M32;AR12=(ER16-t16R)&M32
 EL12=(t16L-_S1(EL15)-((EL15&EL14)^((~EL15&M32)&EL13))-K41[16]-RW16)&M32
 ER12=(t16R-_S1(ER15)-((ER15&ER14)^((~ER15&M32)&ER13))-K41[16]-((RW16+DW16)&M32))&M32
 L17=(A17,A16,AL15,AL14,E17,EL16,EL15,EL14);R17=(A17,A16,AR15,AR14,E17,ER16,ER15,ER14)
 ck=hashlib.sha256(struct.pack("<8I",AL15,AL14,AL13,AL12,EL15,EL14,EL13,EL12)).digest()[:8]
 return L17,R17,ck,(AL13,AR13,AL12,AR12,EL13,ER13,EL12,ER12)
def _arch_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return _core_from_u(u)
def _rt_core(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ci in range(1,65):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M32)
  L17,R17,ck,(AL13,AR13,AL12,AR12,EL13,ER13,EL12,ER12)=_core_from_u(u)
  AL15,AL14,EL15,EL14=L17[2],L17[3],L17[6],L17[7]
  AR15,AR14,ER15,ER14=R17[2],R17[3],R17[6],R17[7]
  T15L=(AL15-_S0(AL14)-((AL14&AL13)^(AL14&AL12)^(AL13&AL12)))&M32;T15R=(AR15-_S0(AR14)-((AR14&AR13)^(AR14&AR12)^(AR13&AR12)))&M32
  AL11=(EL15-T15L)&M32;AR11=(ER15-T15R)&M32
  EL11=(T15L-_S1(EL14)-((EL14&EL13)^((~EL14&M32)&EL12))-K41[15]-RW15)&M32
  ER11=(T15R-_S1(ER14)-((ER14&ER13)^((~ER14&M32)&ER12))-K41[15]-DW15-RW15)&M32
  if(((AL11-AR11)^(EL11-ER11))&0xF)==0:return ci,0,L17,R17,ck
 return 64,1,None,None,None
def _eval_out(sb,ti,sl,L17,R17,ck,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 g8=t8=fail=0
 for _ in range(nd):
  L=L17;R=R17;W=list(BWL)+[0]*25
  for k in range(5):st,z=r64(st);W[k]=z&M32
  for t in range(16,41):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L18=stp(*L,W[18],K41[18]);R18=stp(*R,W[18],K41[18])
  if((L18[0]-R18[0])&M32)!=B31 or L18[4]!=R18[4]:fail+=1
  L=L18;R=R18
  for r in range(19,26):L=stp(*L,W[r],K41[r]);R=stp(*R,W[r],K41[r])
  if(((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
  L=stp(*L,W[26],K41[26]);R=stp(*R,(W[26]+B31)&M32,K41[26])
  for r in range(27,41):L=stp(*L,W[r],K41[r]);R=stp(*R,W[r],K41[r])
  if((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,t8,fail
def _etr(x):
  mu=LAM_LCB;s=0.0;cum=0.0;lm=math.log(mu)
  for n in range(K_CAP):
   pn=math.exp(-mu+n*lm-math.lgamma(n+1));cum+=pn;s+=pn*(1.0-x)**n
  return s+max(0.0,1.0-cum)*(1.0-x)**K_CAP
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHHHH",raw,12*i)for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr41=tf26=0;rs=[]
 for ci,(sg64,pr,pf26,fr,ff26)in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pfl=fr/DEN;pr_=Rc*pfl;gi=1.0-math.exp(-FAC*pr_);gi_a=1.0-math.exp(-FAC_ARCH*pr_);tr41+=fr;tf26+=ff26;rs.append(Rc)
  cl.append(json.dumps({"core":ci,"cohort":coh,"valid_w16":64,"sum_sg_64":sg64,"R_core":round(Rc,8),"pin_r41":pr,"pin_f26":pf26,"fl_r41":fr,"fl_f26":ff26,"fl_p":round(pfl,16),"prod_i":round(pr_,16),"g1_i":round(gi_a,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pr_));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=1.0-_etr((1.0-d99)*min(g1s))-8e-5
 ys=[min(x,BZ_CAP)for x in g1s];ym=sum(ys)/288.0;yv=sum((x-ym)**2 for x in ys)/287.0
 peb=1.0-_etr(max(0.0,ym-(math.sqrt(2.0*yv*l200/288.0)+7.0*BZ_CAP*l200/(3.0*287.0))))-8e-5
 cmin=min(1.0-_etr((1.0-d99c)*min(c))-8e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0)for i in range(3)for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf26/float(tr41),6),round(sum(rs)/288.0,6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,peb,cmin,af,t90,f26r,rmean=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  ag8=at8=ad=rg8=rt8=rd=rc=rn=fl=0
  for sl in(0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   L17,R17,ck,_=_arch_core(aid);g8,t8,f0=_eval_out(sb,ti,sl,L17,R17,ck,16);ad+=16;ag8+=g8;at8+=t8;fl+=f0
   c1,nc,rL,rR,rck=_rt_core(sb,ti,sl);rc+=c1;rn+=nc
   if not nc:
    g8,t8,f1=_eval_out(sb,ti,sl,rL,rR,rck,16);rd+=16;rg8+=g8;rt8+=t8;fl+=f1
  if ti==0:
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_1f":pos,"p_eb99_1f":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f26_given_41r":f26r,"R_mean":rmean,"a_g8":ag8,"r_g8":rg8,"r_nocore":rn,"fail_cnt":fl,"complete":1}
  else:
   obs={"a_draws":ad,"a_g8":ag8,"a_tail8":at8,"r_cands":rc,"r_nocore":rn,"r_draws":rd,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6h_h6_panel] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
