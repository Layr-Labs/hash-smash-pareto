import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r45-p9-cg25-h6-panel-v4"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW21=0x9F925B84;RW20=0xFD0C39AD;RW19=0x956A1434;RW18=0xE15EB280;RW17=0x8F7E7CF8;RW16=0x4C769744
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4M=0x40000200
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW9=0x0A47179E
DEN=34359738368.0;SG_REF=190464.0
R45_G_WIN=10185079884928206047074989021506706510
LAM_LCB=9.400000
EXP_PANEL_SHA="03b05b12f834a8d6e9de718c656ccd66c8882c0058e0210fd6f59fadf596b4c8"
PANEL_B64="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"
FAC=float(R45_G_WIN)*(2.0**79)*(SG_REF*0.125)/(2.0**192)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274520C001,0x202612274520C102,0x202612274520C203)
BWL9=(1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+CH(e,f,g)+k+w)&M32;t2=(_S0(a)+MAJ(a,b,c))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+CH(le,lf,lg)+k)&M32;rt1=(rh+_S1(re)+CH(re,rf,rg)+k)&M32
 return((ld+lt1-rd-rt1)&M32)==te and((lt1+_S0(la)+MAJ(la,lb,lc))&M32)==((rt1+_S0(ra)+MAJ(ra,rb,rc))&M32)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _sg_for(CA,CE):
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(CA>>b)&1;bce=(CE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in(0,1):
    sa=bca+u+ca;se=bce+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(CA>>sh)&255;ceb=(CE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+ca;se=ceb+v+ce
    if((sa&mab)==mab) and((se&meb)==veb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg_for(RCA,RCE)
def sw21(st,tab=SGC):
 c0,c1,c2,c3=tab;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&0x11002000)==0 and(_s1(w)&0x00205000)==0x00001000:return st,w
def build_core_u(u):
 A20=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA20&M32);gb=u[2]&(~(ME21|C2M)&M32);hb=u[3]&(~ME20&M32);ER18=u[4]|C4M;AL18=u[5]
 return(RCA,A20,db|A1_20,AL18,RCE,gb|(E1_21|C2V),hb|ME20,(ER18+DE19)&M32),(RCA,A20,db|A2_20,AL18^B31,RCE,gb|(E2_21|C2V),hb,ER18)
def build_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return build_core_u(u)
def eq18_lo4(u):
 M=M32;K=K45;A21=(RCA+RW21)&M;E21=(RCE+RW21)&M
 A20=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA20&M);al9=db|A1_20;ar9=db|A2_20
 gb=u[2]&(~(ME21|C2M)&M);el0=gb|(E1_21|C2V);er0=gb|(E2_21|C2V);hb=u[3]&(~ME20&M);el9=hb|ME20;er9=hb
 er8=u[4]|C4M;el8=(er8+DE19)&M;al8=u[5];ar8=al8^B31
 def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-_S0(a)-MAJ(a,b,c))&M;return(e1-t)&M,(t-_S1(e)-CH(e,f,g)-kw)&M
 al7,el7=sb(A21,A20,al9,al8,E21,el0,el9,el8,(K[21]+RW21)&M);ar7,er7=sb(A21,A20,ar9,ar8,E21,er0,er9,er8,(K[21]+RW21+B31)&M)
 al6,el6=sb(A20,al9,al8,al7,el0,el9,el8,el7,(K[20]+RW20)&M);ar6,er6=sb(A20,ar9,ar8,ar7,er0,er9,er8,er7,(K[20]+RW20+DW20)&M)
 al5,el5=sb(al9,al8,al7,al6,el9,el8,el7,el6,(K[19]+RW19)&M);ar5,er5=sb(ar9,ar8,ar7,ar6,er9,er8,er7,er6,(K[19]+DW19+RW19)&M)
 al4,el4=sb(al8,al7,al6,al5,el8,el7,el6,el5,(K[18]+0x435C9680)&M);ar4,er4=sb(ar8,ar7,ar6,ar5,er8,er7,er6,er5,(K[18]+DW18+0x435C9680)&M)
 t17l=(al7-_S0(al6)-MAJ(al6,al5,al4))&M;t17r=(ar7-_S0(ar6)-MAJ(ar6,ar5,ar4))&M;al3=(el7-t17l)&M;ar3=(er7-t17r)&M
 t16l=(al6-_S0(al5)-MAJ(al5,al4,al3))&M;t16r=(ar6-_S0(ar5)-MAJ(ar5,ar4,ar3))&M;al2=(el6-t16l)&M;ar2=(er6-t16r)&M
 t15l=(al5-_S0(al4)-MAJ(al4,al3,al2))&M;t15r=(ar5-_S0(ar4)-MAJ(ar4,ar3,ar2))&M;al1=(el5-t15l)&M;ar1=(er5-t15r)&M
 t14l=(al4-_S0(al3)-MAJ(al3,al2,al1))&M;t14r=(ar4-_S0(ar3)-MAJ(ar3,ar2,ar1))&M;al0=(el4-t14l)&M;ar0=(er4-t14r)&M
 t13l=(al3-_S0(al2)-MAJ(al2,al1,al0))&M;t13r=(ar3-_S0(ar2)-MAJ(ar2,ar1,ar0))&M
 cl=(t17l-_S1(el6)-CH(el6,el5,el4)-K[17])&M;cr=(t17r-_S1(er6)-CH(er6,er5,er4)-K[17])&M
 return((cr-cl-DW17)-(t13r-t13l)-DW9)&0xF
def select_runtime_arm(sb,ti,slot):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v3"+struct.pack(">QI",ti,slot)).digest()[:8],"big")
 for idx in range(64):
  u=[]
  for _ in range(6): st,z=r64(st);u.append(z&M32)
  if eq18_lo4(u)==0: return idx+1,0,build_core_u(u)
 return 64,1,None
def _mkW(w21,w22,w23,w24):
 m=M32;W=[0]*45;W[9:16]=BWL9
 W[8]=(w24-_s1(w22)-RW17-_s0(BWL9[0]))&m;W[7]=(w23-_s1(w21)-RW16-_s0(W[8]))&m
 W[6]=(w22-_s1(RW20)-BWL9[6]-_s0(W[7]))&m;W[5]=(w21-_s1(RW19)-BWL9[5]-_s0(W[6]))&m
 W[4]=(RW20-_s1(RW18)-BWL9[4]-_s0(W[5]))&m;W[3]=(RW19-_s1(RW17)-BWL9[3]-_s0(W[4]))&m
 W[2]=(RW18-_s1(RW16)-BWL9[2]-_s0(W[3]))&m;W[1]=(RW17-_s1(BWL9[6])-BWL9[1]-_s0(W[2]))&m
 W[0]=(RW16-_s1(BWL9[5])-BWL9[0]-_s0(W[1]))&m
 for t in range(16,45):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m
 return W
def eval_arm_8(bL,bR,sb,ti,slot):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v3"+struct.pack(">QI",ti,slot)+ck).digest()[:8],"big")
 m=M32;e8=t8=be=0
 for _ in range(8):
  st,w21=sw21(st);st,z1=r64(st);st,z2=r64(st);w22=z1&m;w23=(z1>>32)&m;w24=z2&m;W=_mkW(w21,w22,w23,w24)
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24]:be+=1;continue
  L=((bL[0]+w21)&m,bL[1],bL[2],bL[3],(bL[4]+w21)&m,bL[5],bL[6],bL[7])
  R=((bR[0]+w21)&m,bR[1],bR[2],bR[3],(bR[4]+w21)&m,bR[5],bR[6],bR[7])
  for r in range(22,45):
   L=stp(*L,W[r],K45[r]);R=stp(*R,(W[r]+B31)&m if r==30 else W[r],K45[r])
   if r==23 and (((L[4]-R[4]-0x01F00040)&0xFF)==0):t8+=1
  if ((L[0]^R[0])&0xFF)==0:e8+=1
 return e8,t8,be
def live_r45_pair(bL,bR,st,n0,bf):
 dEt=(0x01F00040,0,0);cur=[];m=M32;k22=K45[22];k23=K45[23]
 for _ in range(n0):
  st,w21=sw21(st);st,z=r64(st);w22=z&m
  L2=stp((bL[0]+w21)&m,bL[1],bL[2],bL[3],(bL[4]+w21)&m,bL[5],bL[6],bL[7],w22,k22)
  R2=stp((bR[0]+w21)&m,bR[1],bR[2],bR[3],(bR[4]+w21)&m,bR[5],bR[6],bR[7],w22,k22)
  if chk(L2,R2,k23,dEt[0]):cur.append((L2,R2,w21,w22,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K45[22+si],K45[23+si],dEt[si],bf[si]
  for L2,R2,w21,w22,w23,w24 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w21,w22,w if si==1 else w23,w if si==2 else w24))
  cur=nxt
 hits=berr=0
 for L2,R2,w21,w22,w23,w24 in cur:
  W=_mkW(w21,w22,w23,w24)
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24]:berr+=1;continue
  L2=stp(*L2,W[25],K45[25]);R2=stp(*R2,W[25],K45[25])
  if not chk(L2,R2,K45[26],B31):continue
  okt=True
  for rs in(26,27,28):
   L2=stp(*L2,W[rs],K45[rs]);R2=stp(*R2,W[rs],K45[rs])
   if not chk(L2,R2,K45[rs+1],0):okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[29],K45[29]),W[30],K45[30]);R2=stp(*stp(*R2,W[29],K45[29]),(W[30]+B31)&m,K45[30])
  for rq in range(31,45):L2=stp(*L2,W[rq],K45[rq]);R2=stp(*R2,W[rq],K45[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*bf[1]*bf[2])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHH",raw,8*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr45=tf30=0;rsum=0.0
 for ci,(sg64,fl_r45,fl_f30) in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pi=fl_r45/DEN;prod=Rc*pi;gi=1.0-math.exp(-FAC*prod)
  tr45+=fl_r45;tf30+=fl_f30;rsum+=Rc
  cl.append(json.dumps({"core":ci,"cohort":coh,"sum_sg_64":sg64,"fl_r45":fl_r45,"fl_f30":fl_f30,"R_core":round(Rc,8),"prod_i":round(prod,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(prod));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5
 pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf30/float(tr45),6),round(rsum/288.0,6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f30r,rmean=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x4836523435563350;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=lc=0;ps=[]
   for ci in sel:
    lc+=1;bL,bR=build_core(ci);st,hts,ber,ph=live_r45_pair(bL,bR,st,4096,(1,1024,64));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f30_given_45r":f30r,"R_mean":rmean,"live_cores":lc,"live_r45_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/float(lc),6),"complete":1}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=a_col=0;aids=[]
   for sl in (0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v3"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids: a_col+=1
    aids.append(aid);bLa,bRa=build_core(aid)
    a1,a2,a3=eval_arm_8(bLa,bRa,sb,ti,sl);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=select_runtime_arm(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:
     r1,r2,r3=eval_arm_8(cR[0],cR[1],sb,ti,2+sl);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v4_h6_panel] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
