import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;PIN16=0x00010000;EID=b"r45-p9-pure-h6-panel-v8"
RCA=0x0A44EDD1;RCE=0x0A44EDD1;RW21=0x97CF146F;RW20=0x1108A00A;RW19=0x0003B055;RW18=0x9D5A24E4;RW17=1607086995;RW16=3529311013
CX=0xA2140240;CME=0x200C2000;CVE=0x20040000;MA20=0x22140240;A1=0x02000040;A2=0x20140200
ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00;C0M=0x58A91495;C2M=0x50A11494;C4M=0x40000200
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7ED3B980;DW17=0x9783F008;DW9=0x8FC54466
DEN=549755813888.0;SG_REF=190464.0
R45_G_WIN=2772031561847655747338462790666081238
LAM_LCB=8.150000
EXP_PANEL_SHA="c0bdb3c04a8eec451dde537d5385a2d9558498e3e9fea6d164f2729aa01d2dcc"
PANEL_B64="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"
FAC=float(R45_G_WIN)*float(1<<80)*(SG_REF*0.125)/(2.0**192)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P);COH=(0x202612274581C001,0x202612274581C102,0x202612274581C203)
BWL9=(2962932950,675557094,606392269,738612004,461464904,3481897811,3129956215)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
_s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;_s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
_S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;_S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+CH(e,f,g)+k+w)&M;return((t1+_S0(a)+MJ(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 lt=(L[7]+_S1(L[4])+CH(L[4],L[5],L[6])+k)&M;rt=(R[7]+_S1(R[4])+CH(R[4],R[5],R[6])+k)&M
 return((L[3]+lt-R[3]-rt)&M)==te and((lt+_S0(L[0])+MJ(L[0],L[1],L[2]))&M)==((rt+_S0(R[0])+MJ(R[0],R[1],R[2]))&M)
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def _sg(CA,CE):
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ba,be,ma,me,ve=(CA>>b)&1,(CE>>b)&1,(CX>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   ca,ce=s>>1,s&1
   for u in(0,1):
    sa,se=ba+u+ca,be+u+ce
    if(ma and(sa&1)!=ma)or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;ab,eb,mb,nb,vb=(CA>>sh)&255,(CE>>sh)&255,(CX>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca,ce=s>>1,s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa,se=ab+v+ca,eb+v+ce
    if((sa&mb)==mb)and((se&nb)==vb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg(RCA,RCE)
def sw21(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 for _ in range(4096):
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w,s=v0[i0],n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&285220864)==0 and(_s1(w)&2117632)==16384:return st,w
 return st,RW21
def bcu(u):
 A20=(u[0]&(~(CX|C0M)&M))|CX;db=u[1]&(~MA20&M);al9,ar9=db|A1,db|A2;gb=u[2]&(~(ME21|C2M)&M)
 e8=u[4]|C4M;el8=(e8+DE19)&M;a8=(u[5]&(~PIN16&M))|(al9&PIN16);hb=((u[3]&(~PIN16&M))|(el8&PIN16))&(~ME20&M)
 return(RCA,A20,al9,a8,RCE,gb|E1,hb|ME20,el8),(RCA,A20,ar9,a8^B,RCE,gb|E2,hb,e8)
def bci(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M)
 return bcu(u)
def eq4(u):
 K=K45;bL,bR=bcu(u);A21,E21=(RCA+RW21)&M,(RCE+RW21)&M
 def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-_S0(a)-MJ(a,b,c))&M;return(e1-t)&M,(t-_S1(e)-CH(e,f,g)-kw)&M
 def tr(S,d21,d20,d19,d18):
  _,a0,a9,a8,_,e0,e9,e8=S
  a7,e7=sb(A21,a0,a9,a8,E21,e0,e9,e8,(K[21]+RW21+d21)&M);a6,e6=sb(a0,a9,a8,a7,e0,e9,e8,e7,(K[20]+RW20+d20)&M)
  a5,e5=sb(a9,a8,a7,a6,e9,e8,e7,e6,(K[19]+RW19+d19)&M);a4,e4=sb(a8,a7,a6,a5,e8,e7,e6,e5,(K[18]+RW18+d18)&M)
  t7=(a7-_S0(a6)-MJ(a6,a5,a4))&M;a3=(e7-t7)&M;t6=(a6-_S0(a5)-MJ(a5,a4,a3))&M;a2=(e6-t6)&M
  t5=(a5-_S0(a4)-MJ(a4,a3,a2))&M;a1=(e5-t5)&M;t4=(a4-_S0(a3)-MJ(a3,a2,a1))&M;a0_=(e4-t4)&M
  return(t7-_S1(e6)-CH(e6,e5,e4)-K[17])&M,(a3-_S0(a2)-MJ(a2,a1,a0_))&M
 cl,t3l=tr(bL,0,0,0,0);cr,t3r=tr(bR,B,DW20,DW19,DW18)
 return((cr-cl-DW17)-(t3r-t3l)-DW9)&15
def sra(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v8"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ix in range(64):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M)
  if eq4(u)==0:return ix+1,0,bcu(u)
 return 64,1,None
def mkW(w1,w2,w3,w4):
 W=[0]*45;W[9:16]=BWL9;W[8]=(w4-_s1(w2)-RW17-_s0(BWL9[0]))&M;W[7]=(w3-_s1(w1)-RW16-_s0(W[8]))&M
 W[6]=(w2-_s1(RW20)-BWL9[6]-_s0(W[7]))&M;W[5]=(w1-_s1(RW19)-BWL9[5]-_s0(W[6]))&M;W[4]=(RW20-_s1(RW18)-BWL9[4]-_s0(W[5]))&M
 W[3]=(RW19-_s1(RW17)-BWL9[3]-_s0(W[4]))&M;W[2]=(RW18-_s1(RW16)-BWL9[2]-_s0(W[3]))&M;W[1]=(RW17-_s1(BWL9[6])-BWL9[1]-_s0(W[2]))&M;W[0]=(RW16-_s1(BWL9[5])-BWL9[0]-_s0(W[1]))&M
 for t in range(16,45):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M
 return W
def ea8(bL,bR,sb,ti,sl):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v8"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big");e8=t8=be=0
 for _ in range(4):
  st,w1=sw21(st);st,z1=r64(st);st,z2=r64(st);w2,w3,w4=z1&M,(z1>>32)&M,z2&M;W=mkW(w1,w2,w3,w4)
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w1,w2,w3,w4]:be+=1;continue
  L=((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7]);R=((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7])
  for r in range(22,45):
   L=stp(*L,W[r],K45[r]);R=stp(*R,(W[r]+B)&M if r==30 else W[r],K45[r])
   if r==23 and(((L[4]-R[4]-32505920)&255)==0):t8+=1
  if((L[0]^R[0])&255)==0:e8+=1
 return e8,t8,be
def lrp(bL,bR,st,n0,bf):
 dE=(32505920,0,0);cur=[];k2,k3=K45[22],K45[23]
 for _ in range(n0):
  st,w1=sw21(st);st,z=r64(st);w2=z&M
  L2=stp((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7],w2,k2);R2=stp((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7],w2,k2)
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
 raw=zlib.decompress(base64.b64decode(PANEL_B64));pr=[struct.unpack_from("<IHH",raw,8*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr=tf=0;rs=0.0
 for ci,(sg,fr,ff) in enumerate(pr):
  co=ci//96;Rc=sg/SG_REF;pi=fr/DEN;pd=Rc*pi;gi=1.0-math.exp(-FAC*pd);tr+=fr;tf+=ff;rs+=Rc
  cl.append(f"{ci},{co},{sg},{fr},{ff},{round(Rc,8):.8f},{round(pd,16):.16f},{round(gi,10):.10f}")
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
   for ci in sel: lc+=1;bL,bR=bci(ci);st,hts,be,ph=lrp(bL,bR,st,2048,(1,1024,64));rh+=hts;rb+=be;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cm,"anova_F":af,"tost90_b":t9,"f30_given_45r":f3,"R_mean":rm,"live_cores":lc,"live_r45_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/float(lc),6),"complete":1}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=ac=0;aids=[]
   for sl in(0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v8"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids:ac+=1
    aids.append(aid);bLa,bRa=bci(aid);a1,a2,a3=ea8(bLa,bRa,sb,ti,sl);e8A+=a1;t8A+=a2;beT+=a3;dA+=4
    dr,nc,cR=sra(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:r1,r2,r3=ea8(cR[0],cR[1],sb,ti,2+sl);e8R+=r1;t8R+=r2;beT+=r3;dR+=4
   obs={"arch_col":ac,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_h6_panel] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
