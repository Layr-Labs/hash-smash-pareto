import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r45-p9-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW21=0x9F925B84;RW20=0xFD0C39AD;RW19=0x956A1434;RW18=0xE15EB280;RW17=0x8F7E7CF8;RW16=0x4C769744
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW9=0x0A47179E
DEN=34359738368.0;SG_REF=190464.0
R45_G_WIN=151464967531772563375507123362917527926
LAM_LCB=9.000000
EXP_PANEL_SHA="8a6ffc2b109446b6baa0cbd0a433954eae749bac0af7a7ff16486ad0f2e712dd"
PANEL_B64="eNotk1tzEkEQhfvJCpdld1k2ifHFX2aVZSpBC8WQQIAs14UEWEElsaxofNTf6ddHH6Zm+n769PQ3i2xhiW2sYRM7sK3VbW2Bza1iObYJcob8UbrUWtwj/Gf4Tq1mQwuJd5u/q3aPvMK+xjdDV9ih9SzGliDXkUvW4Yzwe0ONt/h4vpzYrpWJi4ivWZ/8M+IeyT1Ff4F9iP4r9iU5R8ht5Bl3Ycd2hZ/juKXGmDNTXxXeCT1FyIntuO+I7WPfELMg/1K2gFxlMMRgS+wndtd34OQS3S3nFLnPGZJzh/8e3dae2yfue+4B+lP071TPdbE9IWf0cUevXvMG3dyOwBSSJ7Imthz/CWdBrTE5MnzacOdcXNNbC1/n2XEV4iWkdkKtkJ4rwum4MnwH1LjA5wnbnDNAP8B3SO5C+WNyVckbq45jdv8mOIfiJmFWCXKJ+pG4/GEv7JyYKbwtiSmEN4aDWPw67p5mkNiDZhdp5ufYLsnrsxxwepwzYn5zcvUTCaP3WXBnwhlSM6VWw75Q+xd5vmveoX0QdyEYnZtA858it8E6Rfcofk7A1gBbgm8krjfoxtRz7I5lTd4zeL+ibp8zQ9fGd0xO/xMP+LfFXaCeNuLkEH1AzAHvkL6qmqXz2tTepPJfSReA0d9H+IXC0yXntfgqk6OGLVR8lzwj5D2YXoFhr30LhNX1/m9mYGqJl4B/dQxvB9pJ56ejP+C4A/3dFflyfHzuzuuO2jm2f/Op2mvZSnDaoH6K7iW8NqhzQqzvVKQ/sVPvsXamS42mdiCih5L9Ic5360Z9xuyjzyrU7D7zbqvnmnZt/v/f+3/fareq8JiyMym16vbentlfFPahqA=="
FAC=float(R45_G_WIN)*(2.0**79)*(SG_REF*0.125)/(2.0**192)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274509C001,0x202612274509C102,0x202612274509C203)
BWL9=(1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
CH=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+k)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+k)&M32
 if((ld+lt1-rd-rt1)&M32)!=te:return False
 return((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in(0,1):
    sa=bca+u+ca;se=bce+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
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
SGC=_sg()
def sw21(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&0x11002000)==0 and(_s1(w)&0x00205000)==0x00001000:return st,w
def build_core_u(u):
 A20=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA20&M32);gb=u[2]&(~ME21&M32);hb=u[3]&(~ME20&M32);ER18=u[4];AL18=u[5]
 return(RCA,A20,db|A1_20,AL18,RCE,gb|E1_21,hb|ME20,(ER18+DE19)&M32),(RCA,A20,db|A2_20,AL18^B31,RCE,gb|E2_21,hb,ER18)
def build_core_seed(st):
 u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return build_core_u(u)
def build_core(ci):
 return build_core_seed(COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&M64))
def eq18_lo4(u):
 M=M32;A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K45[21]+RW21)&M;KW21R=(K45[21]+RW21+B31)&M
 KW20L=(K45[20]+RW20)&M;KW20R=(K45[20]+RW20+DW20)&M;K19R=(K45[19]+DW19)&M;K18R=(K45[18]+DW18)&M
 A20=(u[0]&(~CXA&M))|RAPM;db=u[1]&(~MA20&M);AL19=db|A1_20;AR19=db|A2_20
 gb=u[2]&(~ME21&M);EL20=gb|E1_21;ER20=gb|E2_21;hb=u[3]&(~ME20&M);EL19=hb|ME20;ER19=hb
 ER18=u[4];EL18=(ER18+DE19)&M;AL18=u[5];AR18=AL18^B31
 a21s=(A21-_S0(A20))&M;T21L=(a21s-MAJ(A20,AL19,AL18))&M;T21R=(a21s-MAJ(A20,AR19,AR18))&M
 AL17=(E21-T21L)&M;AR17=(E21-T21R)&M;EL17=(T21L-_S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-_S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M
 T20L=(A20-_S0(AL19)-MAJ(AL19,AL18,AL17))&M;T20R=(A20-_S0(AR19)-MAJ(AR19,AR18,AR17))&M
 AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M;EL16=(T20L-_S1(EL19)-CH(EL19,EL18,EL17)-KW20L)&M;ER16=(T20R-_S1(ER19)-CH(ER19,ER18,ER17)-KW20R)&M
 T19L=(AL19-_S0(AL18)-MAJ(AL18,AL17,AL16))&M;T19R=(AR19-_S0(AR18)-MAJ(AR18,AR17,AR16))&M
 AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M;EL15=(T19L-_S1(EL18)-CH(EL18,EL17,EL16)-K45[19]-RW19)&M;ER15=(T19R-_S1(ER18)-CH(ER18,ER17,ER16)-K19R-RW19)&M
 T18L=(AL18-_S0(AL17)-MAJ(AL17,AL16,AL15))&M;T18R=(AR18-_S0(AR17)-MAJ(AR17,AR16,AR15))&M
 AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M;T17L=(AL17-_S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-_S0(AR16)-MAJ(AR16,AR15,AR14))&M
 AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M;T16L=(AL16-_S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-_S0(AR15)-MAJ(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M;T15L=(AL15-_S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-_S0(AR14)-MAJ(AR14,AR13,AR12))&M
 AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M;T14L=(AL14-_S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-_S0(AR13)-MAJ(AR13,AR12,AR11))&M
 EL14=(T18L-_S1(EL17)-CH(EL17,EL16,EL15)-K45[18]-0x435C9680)&M;ER14=(T18R-_S1(ER17)-CH(ER17,ER16,ER15)-K18R-0x435C9680)&M
 AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
 T13L=(AL13-_S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-_S0(AR12)-MAJ(AR12,AR11,AR10))&M
 CE13L=(T17L-_S1(EL16)-CH(EL16,EL15,EL14)-K45[17])&M;CE13R=(T17R-_S1(ER16)-CH(ER16,ER15,ER14)-K45[17])&M
 return ((CE13R-CE13L-DW17)-(T13R-T13L)-DW9)&0xF
def select_runtime_arm(sb,ti,slot):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,slot)).digest()[:8],"big")
 for idx in range(64):
  u=[]
  for _ in range(6): st,z=r64(st);u.append(z&M32)
  if eq18_lo4(u)==0: return idx+1,0,build_core_u(u)
 return 64,1,None
def eval_arm_8(bL,bR,sb,ti,slot):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">QI",ti,slot)+ck).digest()[:8],"big")
 m32=M32;cw8=(RW17+_s0(BWL9[0]))&m32;cw7=RW16;cw6=(_s1(RW20)+BWL9[6])&m32;cw5=(_s1(RW19)+BWL9[5])&m32
 cw4=(_s1(RW18)+BWL9[4])&m32;cw3=(_s1(RW17)+BWL9[3])&m32;cw2=(_s1(RW16)+BWL9[2])&m32
 cw1=(_s1(BWL9[6])+BWL9[1])&m32;cw0=(_s1(BWL9[5])+BWL9[0])&m32
 e8=t8=be=0
 for _ in range(8):
  st,w21=sw21(st);st,z1=r64(st);st,z2=r64(st);w22=z1&m32;w23=(z1>>32)&m32;w24=z2&m32
  W=[0]*45
  for j in range(7): W[9+j]=BWL9[j]
  W[8]=(w24-_s1(w22)-cw8)&m32;W[7]=(w23-_s1(w21)-cw7-_s0(W[8]))&m32
  W[6]=(w22-cw6-_s0(W[7]))&m32;W[5]=(w21-cw5-_s0(W[6]))&m32
  W[4]=(RW20-cw4-_s0(W[5]))&m32;W[3]=(RW19-cw3-_s0(W[4]))&m32
  W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32
  W[0]=(RW16-cw0-_s0(W[1]))&m32
  for t in range(16,45): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24]: be+=1;continue
  L=((bL[0]+w21)&m32,bL[1],bL[2],bL[3],(bL[4]+w21)&m32,bL[5],bL[6],bL[7])
  R=((bR[0]+w21)&m32,bR[1],bR[2],bR[3],(bR[4]+w21)&m32,bR[5],bR[6],bR[7])
  for r in range(22,45):
   wR=(W[r]+B31)&m32 if r==30 else W[r]
   L=stp(*L,W[r],K45[r]);R=stp(*R,wR,K45[r])
   if r==23 and (((L[4]-R[4]-0x01F00040)&0xFF)==0): t8+=1
  if ((L[0]^R[0])&0xFF)==0: e8+=1
 return e8,t8,be
def live_r45_pair(bL,bR,st,n0,bf):
 dEt=(0x01F00040,0,0);cur=[];m32=M32;k22=K45[22];k23=K45[23]
 cw8=(RW17+_s0(BWL9[0]))&m32;cw7=RW16;cw6=(_s1(RW20)+BWL9[6])&m32;cw5=(_s1(RW19)+BWL9[5])&m32
 cw4=(_s1(RW18)+BWL9[4])&m32;cw3=(_s1(RW17)+BWL9[3])&m32;cw2=(_s1(RW16)+BWL9[2])&m32
 cw1=(_s1(BWL9[6])+BWL9[1])&m32;cw0=(_s1(BWL9[5])+BWL9[0])&m32
 for _ in range(n0):
  st,w21=sw21(st);st,z=r64(st);w22=z&m32
  L2=stp((bL[0]+w21)&m32,bL[1],bL[2],bL[3],(bL[4]+w21)&m32,bL[5],bL[6],bL[7],w22,k22)
  R2=stp((bR[0]+w21)&m32,bR[1],bR[2],bR[3],(bR[4]+w21)&m32,bR[5],bR[6],bR[7],w22,k22)
  if chk(L2,R2,k23,dEt[0]):cur.append((L2,R2,w21,w22,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K45[22+si],K45[23+si],dEt[si],bf[si]
  for L2,R2,w21,w22,w23,w24 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m32;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w21,w22,w if si==1 else w23,w if si==2 else w24))
  cur=nxt
 hits=berr=0
 for L2,R2,w21,w22,w23,w24 in cur:
  W=[0]*45
  for j in range(7):W[9+j]=BWL9[j]
  W[8]=(w24-_s1(w22)-cw8)&m32;W[7]=(w23-_s1(w21)-cw7-_s0(W[8]))&m32
  W[6]=(w22-cw6-_s0(W[7]))&m32;W[5]=(w21-cw5-_s0(W[6]))&m32
  W[4]=(RW20-cw4-_s0(W[5]))&m32;W[3]=(RW19-cw3-_s0(W[4]))&m32
  W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32
  W[0]=(RW16-cw0-_s0(W[1]))&m32
  for t in range(16,45):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24]:berr+=1;continue
  L2=stp(*L2,W[25],K45[25]);R2=stp(*R2,W[25],K45[25])
  if not chk(L2,R2,K45[26],B31):continue
  okt=True
  for rs in(26,27,28):
   L2=stp(*L2,W[rs],K45[rs]);R2=stp(*R2,W[rs],K45[rs])
   if not chk(L2,R2,K45[rs+1],0):okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[29],K45[29]),W[30],K45[30]);R2=stp(*stp(*R2,W[29],K45[29]),(W[30]+B31)&m32,K45[30])
  for rq in range(31,45):L2=stp(*L2,W[rq],K45[rq]);R2=stp(*R2,W[rq],K45[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*bf[1]*bf[2])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr45=tf30=0
 for ci,(r45,f30) in enumerate(prows):
  coh=ci//96;pi=r45/DEN;gi=1.0-math.exp(-FAC*pi);tr45+=r45;tf30+=f30
  cl.append(json.dumps({"core":ci,"cohort":coh,"r45":r45,"f30":f30,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pi));cg[coh].append(gi)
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
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf30/float(tr45),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f30r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343550414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:bL,bR=build_core(ci);st,hts,ber,ph=live_r45_pair(bL,bR,st,4096,(1,1024,64));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f30_given_45r":f30r,"live_cores":6,"live_r45_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6.0,6),"complete":1}
  else:
   # Two-arm H6 spec (n_core_slots=2 per arm, 8 exact 45R draws/core on independent H6-outcome-v1 tape)
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=a_col=0;aids=[]
   for sl in (0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids: a_col+=1
    aids.append(aid);bLa,bRa=build_core(aid)
    a1,a2,a3=eval_arm_8(bLa,bRa,sb,ti,sl);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=select_runtime_arm(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:
     r1,r2,r3=eval_arm_8(cR[0],cR[1],sb,ti,2+sl);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
