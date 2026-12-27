import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;EID=b"r45-p9-c04-h6-panel-v7"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW21=0x96CF0708;RW20=0x1108A00A;RW19=0x00030115;RW18=0x1D2A1F94;RW17=4046012389;RW16=1513483012
CX=0xA2140240;CME=0x200C2000;CVE=0x20040000
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C0V=0x00000000;C2M=0x50A11494;C2V=0x00000000;C4M=0x40000200
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7F33C580;DW17=0x6883F008;DW9=0x8DF74862
DEN=549755813888.0;SG_REF=190464.0
R45_G_WIN=6326084076974989358551568862827378634
LAM_LCB=3.020000
EXP_PANEL_SHA="0d56025abdc242772bf3c5adbe8c88a84e5881b15be2700716a54df66c60b756"
PANEL_B64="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"
FAC=float(R45_G_WIN)*float(1<<28)*193986560.0*14680064.0*(SG_REF*0.125)/(2.0**192)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274574C001,0x202612274574C102,0x202612274574C203)
BWL9=(1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+CH(e,f,g)+k+w)&M;t2=(_S0(a)+MJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt=(lh+_S1(le)+CH(le,lf,lg)+k)&M;rt=(rh+_S1(re)+CH(re,rf,rg)+k)&M
 return((ld+lt-rd-rt)&M)==te and((lt+_S0(la)+MJ(la,lb,lc))&M)==((rt+_S0(ra)+MJ(ra,rb,rc))&M)
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def _sg(CA,CE):
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ba=(CA>>b)&1;be=(CE>>b)&1;ma=(CX>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca,ce=s>>1,s&1
   for u in(0,1):
    sa=ba+u+ca;se=be+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;ab=(CA>>sh)&255;eb=(CE>>sh)&255;mb=(CX>>sh)&255;nb=(CME>>sh)&255;vb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca,ce=s>>1,s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=ab+v+ca;se=eb+v+ce
    if((sa&mb)==mb) and((se&nb)==vb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg(RCA,RCE)
def sw21(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&285220864)==0 and(_s1(w)&2117632)==16384:return st,w
def bcu(u):
 A20=(u[0]&(~(CX|C0M)&M))|(CX|C0V);db=u[1]&(~MA20&M);gb=u[2]&(~(ME21|C2M)&M);hb=u[3]&(~ME20&M);e8=u[4]|C4M;a8=u[5]
 return(RCA,A20,db|A1,a8,RCE,gb|(E1|C2V),hb|ME20,(e8+DE19)&M),(RCA,A20,db|A2,a8^B,RCE,gb|(E2|C2V),hb,e8)
def bci(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M)
 return bcu(u)
def eq4(u):
 K=K45;A21=(RCA+RW21)&M;E21=(RCE+RW21)&M
 A20=(u[0]&(~(CX|C0M)&M))|(CX|C0V);db=u[1]&(~MA20&M);al9=db|A1;ar9=db|A2
 gb=u[2]&(~(ME21|C2M)&M);el0=gb|(E1|C2V);er0=gb|(E2|C2V);hb=u[3]&(~ME20&M);el9=hb|ME20;er9=hb
 er8=u[4]|C4M;el8=(er8+DE19)&M;al8=u[5];ar8=al8^B
 def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-_S0(a)-MJ(a,b,c))&M;return(e1-t)&M,(t-_S1(e)-CH(e,f,g)-kw)&M
 al7,el7=sb(A21,A20,al9,al8,E21,el0,el9,el8,(K[21]+RW21)&M);ar7,er7=sb(A21,A20,ar9,ar8,E21,er0,er9,er8,(K[21]+RW21+B)&M)
 al6,el6=sb(A20,al9,al8,al7,el0,el9,el8,el7,(K[20]+RW20)&M);ar6,er6=sb(A20,ar9,ar8,ar7,er0,er9,er8,er7,(K[20]+RW20+DW20)&M)
 al5,el5=sb(al9,al8,al7,al6,el9,el8,el7,el6,(K[19]+RW19)&M);ar5,er5=sb(ar9,ar8,ar7,ar6,er9,er8,er7,er6,(K[19]+DW19+RW19)&M)
 al4,el4=sb(al8,al7,al6,al5,el8,el7,el6,el5,(K[18]+RW18)&M);ar4,er4=sb(ar8,ar7,ar6,ar5,er8,er7,er6,er5,(K[18]+DW18+RW18)&M)
 t17l=(al7-_S0(al6)-MJ(al6,al5,al4))&M;t17r=(ar7-_S0(ar6)-MJ(ar6,ar5,ar4))&M;al3=(el7-t17l)&M;ar3=(er7-t17r)&M
 t16l=(al6-_S0(al5)-MJ(al5,al4,al3))&M;t16r=(ar6-_S0(ar5)-MJ(ar5,ar4,ar3))&M;al2=(el6-t16l)&M;ar2=(er6-t16r)&M
 t15l=(al5-_S0(al4)-MJ(al4,al3,al2))&M;t15r=(ar5-_S0(ar4)-MJ(ar4,ar3,ar2))&M;al1=(el5-t15l)&M;ar1=(er5-t15r)&M
 t14l=(al4-_S0(al3)-MJ(al3,al2,al1))&M;t14r=(ar4-_S0(ar3)-MJ(ar3,ar2,ar1))&M;al0=(el4-t14l)&M;ar0=(er4-t14r)&M
 t13l=(al3-_S0(al2)-MJ(al2,al1,al0))&M;t13r=(ar3-_S0(ar2)-MJ(ar2,ar1,ar0))&M
 cl=(t17l-_S1(el6)-CH(el6,el5,el4)-K[17])&M;cr=(t17r-_S1(er6)-CH(er6,er5,er4)-K[17])&M
 return((cr-cl-DW17)-(t13r-t13l)-DW9)&15
def sra(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v7"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ix in range(64):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M)
  if eq4(u)==0:return ix+1,0,bcu(u)
 return 64,1,None
def mkW(w1,w2,w3,w4):
 W=[0]*45;W[9:16]=BWL9
 W[8]=(w4-_s1(w2)-RW17-_s0(BWL9[0]))&M;W[7]=(w3-_s1(w1)-RW16-_s0(W[8]))&M
 W[6]=(w2-_s1(RW20)-BWL9[6]-_s0(W[7]))&M;W[5]=(w1-_s1(RW19)-BWL9[5]-_s0(W[6]))&M
 W[4]=(RW20-_s1(RW18)-BWL9[4]-_s0(W[5]))&M;W[3]=(RW19-_s1(RW17)-BWL9[3]-_s0(W[4]))&M
 W[2]=(RW18-_s1(RW16)-BWL9[2]-_s0(W[3]))&M;W[1]=(RW17-_s1(BWL9[6])-BWL9[1]-_s0(W[2]))&M
 W[0]=(RW16-_s1(BWL9[5])-BWL9[0]-_s0(W[1]))&M
 for t in range(16,45):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M
 return W
def ea8(bL,bR,sb,ti,sl):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v7"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 e8=t8=be=0
 for _ in range(8):
  st,w1=sw21(st);st,z1=r64(st);st,z2=r64(st);w2=z1&M;w3=(z1>>32)&M;w4=z2&M;W=mkW(w1,w2,w3,w4)
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w1,w2,w3,w4]:be+=1;continue
  L=((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7])
  R=((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7])
  for r in range(22,45):
   L=stp(*L,W[r],K45[r]);R=stp(*R,(W[r]+B)&M if r==30 else W[r],K45[r])
   if r==23 and(((L[4]-R[4]-32505920)&255)==0):t8+=1
  if((L[0]^R[0])&255)==0:e8+=1
 return e8,t8,be
def lrp(bL,bR,st,n0,bf):
 dE=(32505920,0,0);cur=[];k2,k3=K45[22],K45[23]
 for _ in range(n0):
  st,w1=sw21(st);st,z=r64(st);w2=z&M
  L2=stp((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7],w2,k2)
  R2=stp((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7],w2,k2)
  if chk(L2,R2,k3,dE[0]):cur.append((L2,R2,w1,w2,0,0))
 for si in(1,2):
  nx=[]
  if not cur:break
  kw,kc,te,bi=K45[22+si],K45[23+si],dE[si],bf[si]
  for L2,R2,w1,w2,w3,w4 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&M;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nx.append((L3,R3,w1,w2,w if si==1 else w3,w if si==2 else w4))
  cur=nx
 hts=be=0
 for L2,R2,w1,w2,w3,w4 in cur:
  W=mkW(w1,w2,w3,w4)
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w1,w2,w3,w4]:be+=1;continue
  L2=stp(*L2,W[25],K45[25]);R2=stp(*R2,W[25],K45[25])
  if not chk(L2,R2,K45[26],B):continue
  ok=1
  for rs in(26,27,28):
   L2=stp(*L2,W[rs],K45[rs]);R2=stp(*R2,W[rs],K45[rs])
   if not chk(L2,R2,K45[rs+1],0):ok=0;break
  if not ok:continue
  L2=stp(*stp(*L2,W[29],K45[29]),W[30],K45[30]);R2=stp(*stp(*R2,W[29],K45[29]),(W[30]+B)&M,K45[30])
  for rq in range(31,45):L2=stp(*L2,W[rq],K45[rq]);R2=stp(*R2,W[rq],K45[rq])
  if L2==R2:hts+=1
 return st,hts,be,hts/float(n0*bf[1]*bf[2])
def evp():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 pr=[struct.unpack_from("<IHH",raw,8*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr=tf=0;rs=0.0
 for ci,(sg,fr,ff) in enumerate(pr):
  co=ci//96;Rc=sg/SG_REF;pi=fr/DEN;pd=Rc*pi;gi=1.0-math.exp(-FAC*pd)
  tr+=fr;tf+=ff;rs+=Rc
  cl.append(json.dumps({"core":ci,"cohort":co,"sum_sg_64":sg,"fl_r45":fr,"fl_f30":ff,"R_core":round(Rc,8),"prod_i":round(pd,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[co].append(-math.log2(pd));cg[co].append(gi)
 ok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d9=1.0-0.01**(1/288);ds=1.0-(0.01/3)**(1/96);dc=1.0-0.01**(1/96);l2=math.log(200.0);p1=1.0-math.exp(-LAM_LCB)
 pos=p1*(1-d9)*min(g1s)-5e-5;pst=p1*(1-ds)*(sum(min(c) for c in cg)/3)-5e-5
 gm=sum(g1s)/288;gv=sum((x-gm)**2 for x in g1s)/287;peb=p1*(gm-(math.sqrt(2*gv*l2/288)+7*l2/(3*287)))-5e-5
 cm=min(p1*(1-dc)*min(c)-5e-5 for c in cg);ms=[sum(c)/96 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95 for i in range(3)];mg=sum(ms)/3
 af=(sum(96*(m-mg)**2 for m in ms)/2)/(sum(95*v for v in vs)/285)
 t9=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96) for i in range(3) for j in range(i+1,3))
 return 288 if ok else 0,ok,round(pos,6),round(pst,6),round(peb,6),round(cm,6),round(af,6),round(t9,6),round(tf/float(tr),6),round(rs/288,6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cm,af,t9,f3,rm=evp();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^5203440615477171792;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=lc=0;ps=[]
   for ci in sel:
    lc+=1;bL,bR=bci(ci);st,hts,be,ph=lrp(bL,bR,st,4096,(1,1024,64));rh+=hts;rb+=be;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cm,"anova_F":af,"tost90_b":t9,"f30_given_45r":f3,"R_mean":rm,"live_cores":lc,"live_r45_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/float(lc),6),"complete":1}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=ac=0;aids=[]
   for sl in(0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v7"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids:ac+=1
    aids.append(aid);bLa,bRa=bci(aid)
    a1,a2,a3=ea8(bLa,bRa,sb,ti,sl);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=sra(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:r1,r2,r3=ea8(cR[0],cR[1],sb,ti,2+sl);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":ac,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v7_h6_panel] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
