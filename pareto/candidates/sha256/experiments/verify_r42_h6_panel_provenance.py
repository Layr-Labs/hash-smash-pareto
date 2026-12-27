import base64,hashlib,json,math,struct,sys,time,zlib
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r42-v5-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW18=0x9F925B84;RW17=0xFD0C39AD;RW16=0x956A1434;RW15=0x435C9680
DW17=0xEEFFE000;DW16=0x09FE0000;DW15=0x7EABBE80;DW14=0x20C810A2;DW6=0x81544080
CXA=RAPM=0xA2140240;CME2=0x200C2000;CVE2=0x20040000
MA19=0x22140240;A119=0x02000040;A219=0x20140200;ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
DEN=137438953472.0;SG_REF=190464.0;F6C=18112.0;F7M=32768.0;KMAC=262144.0;BTR=0.0600
R42_G_MACRO=935017355786063218385149231104
LAM_LCB=70.000000
EXP_PANEL_SHA="3e12e1092c427094490b4e874a41901a827e9dde3b7af011a50f01f97085f155"
PANEL_B64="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"
FAC=float(R42_G_MACRO)*KMAC*65536.0*(F6C*F7M*SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274225C001,0x202612274225C102,0x202612274225C203)
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
K6=tuple(RW17^(B6[0] if j&1 else 0)^(B6[1] if j&2 else 0)^(B6[2] if j&4 else 0)^(B6[3] if j&8 else 0)^(B6[4] if j&16 else 0)^(B6[5] if j&32 else 0) for j in range(64))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _pgt(lam,km):
 s=0.0;lt=-lam
 for k in range(km+1):s+=math.exp(lt);lt+=math.log(lam)-math.log(k+1)
 return max(0.0,1.0-s)
def _sg2(ca,ce):
 dp=[1,1,1,1]
 for b in range(31,-1,-1):
  cb=(ca>>b)&1;eb=(ce>>b)&1;xb=(CXA>>b)&1;mb=(CME2>>b)&1;vb=(CVE2>>b)&1;nd=[0,0,0,0]
  for s in range(4):
   sA=cb+(s>>1);sE=eb+(s&1);t=0
   if (not xb or (sA&1)==xb) and (not mb or (sE&1)==vb):t+=dp[((sA>>1)<<1)|(sE>>1)]
   sA+=1;sE+=1
   if (not xb or (sA&1)==xb) and (not mb or (sE&1)==vb):t+=dp[((sA>>1)<<1)|(sE>>1)]
   nd[s]=t
  dp=nd
 return dp[0]>>6
def _cu(u):
 A17=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);aL6,aR6=db|A119,db|A219
 gb=u[2]&(~(ME20|C2M)&M);eL7,eR7=gb|(E120|C2V),gb|(E220|C2V);hb=u[3]&(~ME19&M);eL6,eR6=hb|ME19,hb
 eR5=u[4]|C4V;eL5=(eR5+DE18)&M;aL5=u[5];aR5=aL5^B31
 a8s=((RCA+RW18)-S0(A17))&M;E18=(RCE+RW18)&M
 t8L=(a8s-MAJ(A17,aL6,aL5))&M;t8R=(a8s-MAJ(A17,aR6,aR5))&M
 aL4=(E18-t8L)&M;aR4=(E18-t8R)&M
 eL4=(t8L-S1(eL7)-CH(eL7,eL6,eL5)-K42[18]-RW18)&M;eR4=(t8R-S1(eR7)-CH(eR7,eR6,eR5)-K42[18]-((RW18+B31)&M))&M
 t7L=(A17-S0(aL6)-MAJ(aL6,aL5,aL4))&M;t7R=(A17-S0(aR6)-MAJ(aR6,aR5,aR4))&M
 aL3=(eL7-t7L)&M;aR3=(eR7-t7R)&M
 eL3=(t7L-S1(eL6)-CH(eL6,eL5,eL4)-K42[17]-RW17)&M;eR3=(t7R-S1(eR6)-CH(eR6,eR5,eR4)-K42[17]-((RW17+DW17)&M))&M
 return(aL6,aL5,aL4,aL3,eL6,eL5,eL4,eL3),(aR6,aR5,aR4,aR3,eR6,eR5,eR4,eR3)
def _e15(u):
 SL,SR=_cu(u);a6,a5,a4,a3,e6,e5,e4,e3=SL;A6,A5,A4,A3,E6,E5,E4,E3=SR
 t6L=(a6-S0(a5)-MAJ(a5,a4,a3))&M;t6R=(A6-S0(A5)-MAJ(A5,A4,A3))&M;a2=(e6-t6L)&M;A2=(E6-t6R)&M
 cL=(t6L-S1(e5)-CH(e5,e4,e3)-K42[16])&M;cR=(t6R-S1(E5)-CH(E5,E4,E3)-((K42[16]+DW16)&M))&M
 t5L=(a5-S0(a4)-MAJ(a4,a3,a2))&M;t5R=(A5-S0(A4)-MAJ(A4,A3,A2))&M;a1=(e5-t5L)&M;A1=(E5-t5R)&M
 t4L=(a4-S0(a3)-MAJ(a3,a2,a1))&M;t4R=(A4-S0(A3)-MAJ(A3,A2,A1))&M;a0=(e4-t4L)&M;A0=(E4-t4R)&M
 t3L=(a3-S0(a2)-MAJ(a2,a1,a0))&M;t3R=(A3-S0(A2)-MAJ(A2,A1,A0))&M;a9=(e3-t3L)&M;A9=(E3-t3R)&M
 t2L=(a2-S0(a1)-MAJ(a1,a0,a9))&M;t2R=(A2-S0(A1)-MAJ(A1,A0,A9))&M
 e2=(cL-RW16)&M;E2=(cR-RW16)&M;a8=(cL-t2L-RW16)&M;A8=(cR-t2R-RW16)&M
 bL=(t5L-S1(e4)-CH(e4,e3,e2)-K42[15])&M;bR=(t5R-S1(E4)-CH(E4,E3,E2)-((K42[15]+DW15)&M))&M
 T1L=(a1-S0(a0)-MAJ(a0,a9,a8))&M;T1R=(A1-S0(A0)-MAJ(A0,A9,A8))&M
 e1=(bL-RW15)&M;E1=(bR-RW15)&M;a7=(e1-T1L)&M;A7=(E1-T1R)&M
 rh=(DW6-((t4R-S1(E3)-K42[14])-(t4L-S1(e3)-K42[14])-DW14)+((A0-S0(A9))-(a0-S0(a9))))&M
 return(((MAJ(A9,A8,A7)-MAJ(a9,a8,a7)-(CH(E3,E2,E1)-CH(e3,e2,e1))-rh)&0xF)==0),SL,SR
def _evo(SL,SR,sb,ti,tg):
 nv=ssg=0
 for ix,w17 in enumerate(K6):
  L=stp(*SL,w17,K42[17]);R=stp(*SR,(w17+DW17)&M,K42[17])
  if L[0]!=R[0] or (L[0]&CXA)!=RAPM or (L[4]^R[4])!=ME20:continue
  L=stp(*L,0,K42[18]);R=stp(*R,B31,K42[18])
  if L[0]==R[0] and L[4]==R[4]:
   nv+=1
   if (ix&3)==0:ssg+=4*_sg2(L[0],L[4])
 ost=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">Q",ti)+tg+struct.pack(">4I",SL[0],SL[1],SL[4],SL[5])).digest()[:8],"big")
 L9=stp(*stp(*SL,RW17,K42[17]),RW18,K42[18]);R9=stp(*stp(*SR,(RW17+DW17)&M,K42[17]),(RW18+B31)&M,K42[18])
 e8=t8=ff=0
 for _ in range(8):
  ost,w19=r64(ost);Ls=stp(*L9,w19&M,K42[19]);Rs=stp(*R9,w19&M,K42[19])
  if ((Ls[0]-Rs[0])&M)!=B31 or Ls[4]!=Rs[4]:ff+=1
  if (((stp(*Ls,0,K42[20])[4]-stp(*Rs,0,K42[20])[4])-0x01F00040)&0xFF)==0:t8+=1
  for r in range(20,42):
   ost,wr=r64(ost);wr&=M;Ls=stp(*Ls,wr,K42[r]);Rs=stp(*Rs,(wr+B31)&M if r==27 else wr,K42[r])
  if ((Ls[0]^Rs[0])&0xFF)==0:e8+=1
 return nv,round(ssg/SG_REF,4),e8,t8,ff
def _ep():
 raw=zlib.decompress(base64.b64decode(PANEL_B64));pr=[struct.unpack_from("<IHH",raw,8*i) for i in range(288)]
 cl=[];g1=[];cb=[[],[],[]];cg=[[],[],[]];tr=tf=0;sR=0.0
 for ci,(ssg,r42,f27) in enumerate(pr):
  coh=ci//96;Rc=ssg/SG_REF;p=Rc*(r42/DEN);gi=1.0-math.exp(-FAC*p);tr+=r42;tf+=f27;sR+=Rc
  cl.append(json.dumps({"core":ci,"cohort":coh,"sum_sg_64":ssg,"r42":r42,"f27":f27,"prod_i":round(p,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1.append(gi);cb[coh].append(-math.log2(p));cg[coh].append(gi)
 ok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d1=1.0-0.01**(1.0/288.0);d2=1.0-(0.01/3.0)**(1.0/96.0);d3=1.0-0.01**(1.0/96.0);l2=math.log(200.0);ov=_pgt(LAM_LCB,128)
 pos=1.0-math.exp(-LAM_LCB*(1.0-d1)*min(g1))-ov-8e-5
 pst=1.0-math.exp(-LAM_LCB*(1.0-d2)*(sum(min(c) for c in cg)/3.0))-ov-8e-5
 hs=[min(x,BTR) for x in g1];hm=sum(hs)/288.0;hv=sum((x-hm)**2 for x in hs)/287.0
 peb=1.0-math.exp(-LAM_LCB*max(0.0,hm-(math.sqrt(2.0*hv*l2/288.0)+7.0*BTR*l2/(3.0*287.0))))-ov-8e-5
 cm=min(1.0-math.exp(-LAM_LCB*(1.0-d3)*min(c))-ov-8e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t9=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if ok else 0,ok,round(pos,6),round(pst,6),round(peb,6),round(cm,6),round(af,6),round(t9,6),round(tf/float(tr),6),round(sR/288.0,4)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,dok,pos,pst,peb,cm,af,t9,f27r,mR=_ep();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  cidA=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,0)).digest()[:8],"big")%288
  stA=COH[cidA//96]^(((cidA+1)*0x9E3779B97F4A7C15)&M64);uA=[]
  for _ in range(6):stA,z=r64(stA);uA.append(z&M)
  SLA,SRA=_cu(uA)
  stR=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,0)).digest()[:8],"big")
  r_dr=0;r_nc=1;SLR=SRR=None
  for d in range(1,65):
   uR=[]
   for _ in range(6):stR,z=r64(stR);uR.append(z&M)
   ok,slr,srr=_e15(uR);r_dr=d
   if ok:r_nc=0;SLR,SRR=slr,srr;break
  nvA,r2A,e8A,t8A,ffA=_evo(SLA,SRA,sb,ti,b"A")
  nvR,r2R,e8R,t8R,ffR=_evo(SLR,SRR,sb,ti,b"R") if not r_nc else (0,0.0,0,0,0)
  if ti==0:obs={"prov_ok":pok,"panel_digest_ok":dok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_trunc":peb,"coh_min_p_os99":cm,"anova_F":af,"tost90_b":t9,"f27_given_42r":f27r,"mean_R2q":mR,"armA_valid_w17":nvA,"armR_valid_w17":nvR,"armR_no_core":r_nc,"fwd_fail":ffA+ffR,"complete":1}
  else:obs={"armA_cid":cidA,"armR_draws":r_dr,"armR_no_core":r_nc,"valid_w17_A":nvA,"valid_w17_R":nvR,"sg_dp_A":r2A,"sg_dp_R":r2R,"g8_hits_A":e8A,"g8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"fwd_fail":ffA+ffR,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
