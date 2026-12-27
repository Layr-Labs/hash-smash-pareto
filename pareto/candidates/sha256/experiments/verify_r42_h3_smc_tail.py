import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;T7=0x100
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW17=0xFD0C39AD;RW16=0x956A1434;DW14=0x20C810A2;DW13=0xFFDFD000;DW6=0x81544080
CXA=0xA2140240;CME2=0x200C2000;CVE2=0x20040000;MA19=0x22140240;A119=0x02000040;A219=0x20140200
ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
BWL=(772293264,280560640,1556834122,1523762304,478256770,1073920004,67192962,421334209,2407431288,3781005952)
DW7_B=1044847905
EX_S6=(3437803920,1120123605,320762999,2976736811,1175637048,965499039,1748586150,3181999166)
RPC=((2407431288,4204219116,3284749808,3642933977,4110557054,931076793,1487321750),(2402841721,4092997483,311063618,2963901104,272077640,613926672,538356970),(3476848252,2817857263,2466465986,1159252210,2540111574,671005438,2782594983),(3489562236,4149711565,3282675809,3866357294,4028893082,600620677,388747567))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
_s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;_s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
_S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;_S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
d0a=lambda w,d:(_s0((w+d)&M)-_s0(w))&M;d1a=lambda w,d:(_s1((w+d)&M)-_s1(w))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def _ms():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=_s0(1<<j)
  for i in range(32):
   if(y>>i)&1:A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if(A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and((A[r]>>c)&1):A[r]^=A[c];I[r]^=I[c]
 cs=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)];o=[]
 for b in range(4):
  t=[0]*256
  for k in range(8):
   c=cs[b*8+k];s=1<<k
   for v in range(s):t[v|s]=t[v]^c
  o.append(tuple(t))
 return tuple(o)
S00,S01,S02,S03=_ms()
s0i=lambda y:S00[y&255]^S01[(y>>8)&255]^S02[(y>>16)&255]^S03[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+CH(e,f,g)+k+w)&M;t2=(_S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,kc,te):
 lt=(L[7]+_S1(L[4])+CH(L[4],L[5],L[6])+kc)&M;rt=(R[7]+_S1(R[4])+CH(R[4],R[5],R[6])+kc)&M
 return((L[3]+lt-R[3]-rt)&M)==te and((lt+_S0(L[0])+MAJ(L[0],L[1],L[2]))&M)==((rt+_S0(R[0])+MAJ(R[0],R[1],R[2]))&M)
def c42(cv,blk):
 W=list(blk)
 for t in range(16,42):W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(42):s=stp(*s,W[r],K42[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def r32(st):st,z=r64(st);return st,z&M
def _sg():
 dp=[[0]*4 for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca=(RCA>>b)&1;ce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME2>>b)&1;ve=(CVE2>>b)&1
  for s in range(4):
   for u in(0,1):
    sa=ca+u+(s>>1);se=ce+u+(s&1)
    if(ma and(sa&1)!=ma)or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME2>>sh)&255;veb=(CVE2>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if(sa&mab)==mab and(se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw18(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if(_s0(w)&0x11002000)==0 and(_s1(w)&0x205000)==0x1000:return st,w
def mcs(st):
 u=[]
 for _ in range(6):st,z=r32(st);u.append(z)
 a7=(u[0]&(~(CXA|C0M)&M))|(CXA|C0V);db=u[1]&(~MA19&M);gb=u[2]&(~(ME20|C2M)&M);hb=u[3]&(~ME19&M);e4=u[4]|C4V
 return st,(RCA,a7,db|A119,u[5],RCE,gb|(E120|C2V),hb|ME19,(e4+DE18)&M),(RCA,a7,db|A219,u[5]^B31,RCE,gb|(E220|C2V),hb,e4)
def rsmc(s64):
 st=s64^0x534D433432434F52;N0=3072;BF=(1,1024,32,8);TW=float(N0*1024*32*8);dE=(0x1F00040,0,0,B31)
 cps=[];tb0=tbe=tr42=tf27=rok=0
 for w14,a7,al6,al5,el7,el6,el5 in RPC:
  bL=(RCA,a7,al6,al5,RCE,el7,el6,el5);bR=(RCA,a7,al6^MA19,al5^B31,RCE,el7^ME20,el6^ME19,(el5-DE18)&M)
  if(a7&CXA)==CXA and(bL[2]^bR[2])==MA19 and((bL[7]-bR[7])&M)==DE18:rok+=1
  wl=list(BWL);wl[8]=w14;ft=(-(d0a(w14,DW14)+DW13))&M
  cw7=(wl[9]+wl[0])&M;cw5=(wl[8]+_s0(wl[0]))&M;cw4=wl[7];cw3=(_s1(RW17)+wl[6])&M;cw2=(_s1(RW16)+wl[5])&M;cw1=(_s1(wl[9])+wl[4])&M;cw0=(_s1(wl[8])+wl[3])&M
  cur=[]
  for _ in range(N0):
   st,w8=sw18(st);st,w9=r32(st)
   L=stp((bL[0]+w8)&M,bL[1],bL[2],bL[3],(bL[4]+w8)&M,bL[5],bL[6],bL[7],w9,K42[19])
   R=stp((bR[0]+w8)&M,bR[1],bR[2],bR[3],(bR[4]+w8)&M,bR[5],bR[6],bR[7],w9,K42[19])
   if((L[0]-R[0])&M)!=B31 or L[4]!=R[4]:tb0+=1;continue
   if chk(L,R,K42[20],dE[0]):cur.append((L,R,w8,w9,0,0,0))
  for si in(1,2,3):
   nxt=[]
   if not cur:break
   bf=BF[si];kw=K42[19+si];kc=K42[20+si];te=dE[si]
   for L,R,w8,w9,w0,w1,w2 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te):nxt.append((L2,R2,w8,w9,w if si==1 else w0,w if si==2 else w1,w if si==3 else w2))
   cur=nxt
  cr=0
  for L,R,w8,w9,w0,w1,w2 in cur:
   W=[0]*42
   for i in range(10):W[6+i]=wl[i]
   W[7]=s0i((w2-_s1(w0)-cw7)&M);W[5]=(w1-_s1(w9)-cw5)&M;W[4]=(w0-_s1(w8)-cw4-_s0(W[5]))&M
   W[3]=(w9-cw3-_s0(W[4]))&M;W[2]=(w8-cw2-_s0(W[3]))&M;W[1]=(RW17-cw1-_s0(W[2]))&M;W[0]=(RW16-cw0-_s0(W[1]))&M
   for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M
   if W[16:23]!=[RW16,RW17,w8,w9,w0,w1,w2]:tbe+=1;continue
   ok=True
   for rs in(23,24,25):
    L=stp(*L,W[rs],K42[rs]);R=stp(*R,W[rs],K42[rs]);Lc=stp(*L,0,K42[rs+1]);Rc=stp(*R,0,K42[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]:ok=False;break
   if not ok:continue
   L=stp(*L,W[26],K42[26]);R=stp(*R,W[26],K42[26])
   if tuple((L[i]-R[i])&M for i in range(8))!=(0,0,0,0,0,0,0,B31):continue
   L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&M,K42[27])
   if L!=R:continue
   for rq in range(28,42):L=stp(*L,W[rq],K42[rq]);R=stp(*R,W[rq],K42[rq])
   if L==R:
    cr+=1;tr42+=1
    if d1a(W[27],B31)==ft:tf27+=1
  cps.append(cr/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return{"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r42_eq":tr42,"smc_f27_42r":tf27,"smc_pool_b":round(-math.log2(mp),4) if mp>0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5042;NW=16;SW=128;NT=NW*SW;c67=c16=cj=0
 a5,a4,a3,a2,e5,e4,e3s,e2s=EX_S6
 a1=(e5-((a5-_S0(a4)-MAJ(a4,a3,a2))&M))&M;a0=(e4-((a4-_S0(a3)-MAJ(a3,a2,a1))&M))&M;tg=(a0,a1,a2,a3,a4,a5)
 for _ in range(NW):
  pf=[]
  for _ in range(15):st,x=r32(st);pf.append(x)
  st,wb=r32(st)
  for j in range(SW):
   sa,sb,sc,sd,se,sf,sg,sh=c42(IV,pf+[(wb+j)&M]);w05=[]
   for r in range(6):
    t1=(tg[r]-(_S0(sa)+MAJ(sa,sb,sc)))&M;wr=(t1-sh-_S1(se)-CH(se,sf,sg)-K42[r])&M
    w05.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K42[r])
   w6p=(BWL[0]+(e2s+CH(e5,e4,e3s))-(sh+CH(e5,e4,sg)))&M;w7p=(BWL[1]+e3s-sg)&M
   w16=(_s1(BWL[8])+BWL[3]+_s0(w05[1])+w05[0])&M
   e67=int((((d0a(w6p,DW6)+DW14)&3)==0)and(((d0a(w7p,DW7_B)-T7)&3)==0));e16=int(((w16^RW16)&3)==0)
   c67+=e67;c16+=e16;cj+=(e67&e16)
 ep=(c67*c16)/float(NT) if(c67 and c16)else 1.0
 p65=[]
 for _ in range(15):st,x=r32(st);p65.append(x)
 st,wb=r32(st);st,t16=r32(st);t16&=0xFFFF;s15=IV
 for r in range(15):s15=stp(*s15,p65[r],K42[r])
 W=p65+[0]*27;W[16]=(_s1(W[14])+W[9]+_s0(W[1])+W[0])&M;P0=[(_s0(W[r+1])+W[r]+(W[r+9] if r<6 else 0))&M for r in range(1,14)]
 s24=set();c24=h16=0;k15,k16=K42[15],K42[16];ks1=K42[17:]
 for cvi in range(65536):
  a,b,c,d,e,f,g,h=s15;w15=(wb+cvi)&M;W[15]=w15
  for ww,kk in((w15,k15),(W[16],k16)):
   t1=(h+_S1(e)+(g^(e&(f^g)))+kk+ww)&M;t2=(_S0(a)+((a&b)|(c&(a|b))))&M;a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  for r in range(1,26):
   s1x=_s1(W[r+14]);wn=(s1x+P0[r-1])&M if r<6 else((s1x+W[r+9]+P0[r-1])&M if r<14 else(s1x+W[r+9]+_s0(W[r+1])+W[r])&M)
   W[r+16]=wn;t1=(h+_S1(e)+(g^(e&(f^g)))+ks1[r-1]+wn)&M;t2=(_S0(a)+((a&b)|(c&(a|b))))&M;a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16
  if v in s24:c24+=1
  else:s24.add(v)
 return{"h1_wins":1,"h1_col24":c24,"h1_hit16":h16,"h2_f67_lo2":c67,"h2_w16_lo2":c16,"h2_joint_lo6":cj,"h2_joint_ratio":round(cj/ep,4),"complete":1}
def main():
 t0=time.perf_counter();to=[]
 for it in json.loads(sys.stdin.read()).get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)));st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode()).digest()[:8],"little")
  if tid==0:obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w8=sw18(st);st,w9=r32(st)
   L=stp((bL[0]+w8)&M,bL[1],bL[2],bL[3],(bL[4]+w8)&M,bL[5],bL[6],bL[7],w9,K42[19])
   R=stp((bR[0]+w8)&M,bR[1],bR[2],bR[3],(bR[4]+w8)&M,bR[5],bR[6],bR[7],w9,K42[19])
   obs={"r19_det_ok":int(((L[0]-R[0])&M)==B31 and L[4]==R[4]),"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
