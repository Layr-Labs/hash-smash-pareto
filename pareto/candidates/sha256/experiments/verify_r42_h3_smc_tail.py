import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;T7=0x00000100
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW17=0xFD0C39AD;RW16=0x956A1434;DW14=0x20C810A2;DW13=0xFFDFD000;DW6=0x81544080
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A119=0x02000040;A219=0x20140200
ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;E119=0x20040200;DE18=0x7FFFFE00
BWL=(772293264,280560640,1556834122,1523762304,478256770,1073920004,67192962,421334209,2407431288,3781005952)
DW7_B=1044847905
EX_S6=(3437803920,1120123605,320762999,2976736811,1175637048,965499039,1748586150,3181999166)
RPC=((2407431288,4204219116,3284749808,3642933977,4110557054,931076793,1487321750),(2402841721,4092997483,311063618,2963901104,272077640,613926672,538356970),(3476848252,2817857263,2466465986,1159252210,2540111574,671005438,2782594983),(3489562236,4149711565,3282675809,3866357294,4028893082,600620677,388747567))
def _s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def d0a(w,d):return(_s0((w+d)&M32)-_s0(w))&M32
def d1a(w,d):return(_s1((w+d)&M32)-_s1(w))&M32
def _mk_s0i():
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
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
def s0i(y): return S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+kc)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def c42(cv,blk):
 W=list(blk)
 for t in range(16,42): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(42): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K42[r])
 return tuple((cv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h)))
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M32
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in (0,1):
    sa=bca+u+ca;se=bce+u+ce
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+ca;se=ceb+v+ce
    if ((sa&mab)==mab) and ((se&meb)==veb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw18(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if (_s0(w)&0x11002000)==0 and (_s1(w)&0x00205000)==0x00001000: return st,w
def mcs(st):
 st,u0=r32(st);st,u1=r32(st);st,u2=r32(st);st,u3=r32(st);st,u4=r32(st);st,u5=r32(st)
 a17=(u0&(~CXA&M32))|CXA;db=u1&(~MA19&M32);gb=u2&(~ME20&M32);hb=u3&(~ME19&M32)
 return st,(RCA,a17,db|A119,u5,RCE,gb|E120,hb|E119,(u4+DE18)&M32),(RCA,a17,db|A219,u5^B31,RCE,gb|E220,hb,u4)
def rsmc(s64):
 st=s64^0x534D433432434F52;N0=3072;BF=(1,1024,32,8);TW=float(N0*1024*32*8)
 dEt=(0x01F00040,0,0,B31);cps=[];tb0=tbe=tr42=tf27=rok=0;m32=M32
 for w14,a17,al16,al15,el17,el16,el15 in RPC:
  bL=(RCA,a17,al16,al15,RCE,el17,el16,el15);bR=(RCA,a17,al16^MA19,al15^B31,RCE,el17^ME20,el16^ME19,(el15-DE18)&m32)
  if (a17&CXA)==CXA and (bL[2]^bR[2])==MA19 and ((bL[7]-bR[7])&m32)==DE18: rok+=1
  wl=list(BWL);wl[8]=w14;f27t=(-(d0a(w14,DW14)+DW13))&m32
  cw7=(wl[9]+wl[0])&m32;cw5=(wl[8]+_s0(wl[0]))&m32;cw4=wl[7]
  cw3=(_s1(RW17)+wl[6])&m32;cw2=(_s1(RW16)+wl[5])&m32;cw1=(_s1(wl[9])+wl[4])&m32;cw0=(_s1(wl[8])+wl[3])&m32
  cur=[];k19=K42[19];k20=K42[20]
  for _ in range(N0):
   st,w18=sw18(st);st,w19=r32(st)
   L=((bL[0]+w18)&m32,bL[1],bL[2],bL[3],(bL[4]+w18)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w18)&m32,bR[1],bR[2],bR[3],(bR[4]+w18)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w19,k19);R=stp(*R,w19,k19)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k20,dEt[0]): cur.append((L,R,w18,w19,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K42[19+si];kc=K42[20+si];te=dEt[si]
   for L,R,w18,w19,w20,w21,w22 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te):
      if si==1: nxt.append((L2,R2,w18,w19,w,0,0))
      elif si==2: nxt.append((L2,R2,w18,w19,w20,w,0))
      else: nxt.append((L2,R2,w18,w19,w20,w21,w))
   cur=nxt
  cr42=0
  for L,R,w18,w19,w20,w21,w22 in cur:
   W=[0]*42
   for idx in range(10): W[6+idx]=wl[idx]
   W[7]=s0i((w22-_s1(w20)-cw7)&m32);W[5]=(w21-_s1(w19)-cw5)&m32
   W[4]=(w20-_s1(w18)-cw4-_s0(W[5]))&m32;W[3]=(w19-cw3-_s0(W[4]))&m32
   W[2]=(w18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,42): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:23]!=[RW16,RW17,w18,w19,w20,w21,w22]: tbe+=1;continue
   okt=True
   for rs in (23,24,25):
    L=stp(*L,W[rs],K42[rs]);R=stp(*R,W[rs],K42[rs])
    Lc=stp(*L,0,K42[rs+1]);Rc=stp(*R,0,K42[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L=stp(*L,W[26],K42[26]);R=stp(*R,W[26],K42[26])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[27],K42[27]);R=stp(*R,(W[27]+B31)&m32,K42[27])
   if L!=R: continue
   for rq in range(28,42): L=stp(*L,W[rq],K42[rq]);R=stp(*R,W[rq],K42[rq])
   if L==R:
    cr42+=1;tr42+=1
    if d1a(W[27],B31)==f27t: tf27+=1
  cps.append(cr42/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r42_eq":tr42,"smc_f27_42r":tf27,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5042;NW=16;SW=128;cf67=cw1617=cf27=cj=0
 a5,a4,a3,a2,e5,e4,e3s,e2s=EX_S6
 a1=(e5-((a5-_S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M32))&M32
 a0=(e4-((a4-_S0(a3)-((a3&a2)^(a3&a1)^(a2&a1)))&M32))&M32
 f27t=(-(d0a(BWL[8],DW14)+DW13))&M32;tg=(a0,a1,a2,a3,a4,a5)
 for _ in range(NW):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,w15b=r32(st)
  for j in range(SW):
   cv1=c42(IV,pf+[(w15b+j)&M32]);sa,sb,sc,sd,se,sf,sg,sh=cv1;w05=[]
   for r in range(6):
    t1=(tg[r]-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K42[r])&M32
    w05.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K42[r])
   w6p=(BWL[0]+(e2s+((e5&e4)^((~e5&M32)&e3s)))-(sh+((e5&e4)^((~e5&M32)&sg))))&M32
   w7p=(BWL[1]+e3s-sg)&M32
   W=w05+[w6p,w7p]+list(BWL[2:])
   for t in range(16,28): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   ef67=1 if ((((d0a(w6p,DW6)+DW14)&0x7)==0) and (((d0a(w7p,DW7_B)-T7)&0x7)==0)) else 0
   ew1617=1 if (((W[16]^RW16)&0x3)==0 and ((W[17]^RW17)&0x3)==0 and (((RCA+W[18])&0x00000240)==0x00000240) and (((RCE+W[18])&0x00042000)==0x00040000)) else 0
   ef27=1 if (d1a(W[27],B31)==f27t) else 0
   cf67+=ef67;cw1617+=ew1617;cf27+=ef27
   if ef67 and ew1617 and ef27: cj+=1
 m=M32;k15=K42[15];ks=K42[16:];c24=h16=h20=0;NW1=1
 for _ in range(NW1):
  p65=[]
  for _ in range(15): st,x=r32(st);p65.append(x)
  st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF
  a15,b15,c15,d15,e15,f15,g15,h15=IV
  for r in range(15): a15,b15,c15,d15,e15,f15,g15,h15=stp(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K42[r])
  W=p65+[0]*27;W[16]=(_s1(W[14])+W[9]+_s0(W[1])+W[0])&m;P0=[(_s0(W[r+1])+W[r]+(W[r+9] if r<6 else 0))&m for r in range(1,14)];s24=set();k16=ks[0];ks1=ks[1:]
  for cvi in range(65536):
   a,b,c,d,e,f,g,h=a15,b15,c15,d15,e15,f15,g15,h15;w15=(wb+cvi)&m;W[15]=w15
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k15+w15)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k16+W[16])&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   for r in range(1,26):
    x=W[r+14];s1x=(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))
    if r<6:wn=(s1x+P0[r-1])&m
    elif r<14:wn=(s1x+W[r+9]+P0[r-1])&m
    else:y=W[r+1];wn=(s1x+W[r+9]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[r])&m
    W[r+16]=wn;t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+ks1[r-1]+wn)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16;h20+=(a&0xFFFFF)==t20
   if v in s24:c24+=1
   else:s24.add(v)
 return {"h1_wins":NW1,"h1_col24":c24,"h1_hit16":h16,"h1_hit20":h20,"h2_f67_cnt":cf67,"h2_w1617_sg_cnt":cw1617,"h2_f27_cnt":cf27,"h2_joint_cnt":cj,"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w18=sw18(st)
   L=((bL[0]+w18)&M32,bL[1],bL[2],bL[3],(bL[4]+w18)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w18)&M32,bR[1],bR[2],bR[3],(bR[4]+w18)&M32,bR[5],bR[6],bR[7])
   st,w19=r32(st);L=stp(*L,w19,K42[19]);R=stp(*R,w19,K42[19])
   obs={"r19_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0,"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
