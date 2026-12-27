import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;IMG30=0xFFE05000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW20=0xFD0C39AD;RW19=0x956A1434;RW18=0xE15EB280;RW17=0x8F7E7CF8;RW16=0x4C769744
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA20=0x22140240;A120=0x02000040;A220=0x20140200
ME21=0x00082200;E121=0x00000200;E221=0x00082000;ME20=0x20040200;E120=0x20040200;DE19=0x7FFFFE00
BWL9=(1575255929,3758839813,380780629,3520591248,3100388016,587606038,111512778)
BWR9=(1747687191,3973935676,794687149,910450647,3225159488,3808732247,313083506)
RPC=((3229776616,2085126411,1587770019,2935357403,2696923069,1556751836),(3663029366,1369801626,814774896,224865546,1224255022,2745960598),(3968103770,2312636013,2189621056,174131681,2911447911,4274502817),(3581048193,3221743754,2265635592,595149713,2731665109,3305458045))
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
d1a=lambda w,d:(_s1((w+d)&M32)-_s1(w))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+kc)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def c45(cv,blk):
 W=list(blk)
 for t in range(16,45): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(45): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K45[r])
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
def sw21(st):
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
 a20=(u0&(~CXA&M32))|CXA;db=u1&(~MA20&M32);gb=u2&(~ME21&M32);hb=u3&(~ME20&M32)
 return st,(RCA,a20,db|A120,u5,RCE,gb|E121,hb|E120,(u4+DE19)&M32),(RCA,a20,db|A220,u5^B31,RCE,gb|E221,hb,u4)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);cdf=0.0
  # Upper tail P(Bin(n,p) >= k) = 1 - P(Bin(n,p) <= k-1)
  sm=0.0
  for i in range(k):
   sm+=math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq)
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^0x534D433435434F52;N0=4096;BF=(1,1024,64);TW=float(N0*1024*64)
 dEt=(0x01F00040,0,0);cps=[];tb0=tbe=tr45=tf30=rok=0;m32=M32
 cw8=(RW17+_s0(BWL9[0]))&m32;cw7=RW16;cw6=(_s1(RW20)+BWL9[6])&m32;cw5=(_s1(RW19)+BWL9[5])&m32
 cw4=(_s1(RW18)+BWL9[4])&m32;cw3=(_s1(RW17)+BWL9[3])&m32;cw2=(_s1(RW16)+BWL9[2])&m32
 cw1=(_s1(BWL9[6])+BWL9[1])&m32;cw0=(_s1(BWL9[5])+BWL9[0])&m32
 for u0,u1,u2,u3,u4,u5 in RPC:
  a20=(u0&(~CXA&m32))|CXA;db=u1&(~MA20&m32);gb=u2&(~ME21&m32);hb=u3&(~ME20&m32)
  bL=(RCA,a20,db|A120,u5,RCE,gb|E121,hb|E120,(u4+DE19)&m32);bR=(RCA,a20,db|A220,u5^B31,RCE,gb|E221,hb,u4)
  if (a20&CXA)==CXA and (bL[2]^bR[2])==MA20 and ((bL[7]-bR[7])&m32)==DE19: rok+=1
  cur=[];k22=K45[22];k23=K45[23]
  for _ in range(N0):
   st,w21=sw21(st);st,w22=r32(st)
   L=((bL[0]+w21)&m32,bL[1],bL[2],bL[3],(bL[4]+w21)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w21)&m32,bR[1],bR[2],bR[3],(bR[4]+w21)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w22,k22);R=stp(*R,w22,k22)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k23,dEt[0]): cur.append((L,R,w21,w22,0,0))
  for si in (1,2):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K45[22+si];kc=K45[23+si];te=dEt[si]
   for L,R,w21,w22,w23,w24 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te): nxt.append((L2,R2,w21,w22,w if si==1 else w23,w if si==2 else w24))
   cur=nxt
  cr45=0
  for L,R,w21,w22,w23,w24 in cur:
   W=[0]*45
   for idx in range(7): W[9+idx]=BWL9[idx]
   W[8]=(w24-_s1(w22)-cw8)&m32;W[7]=(w23-_s1(w21)-cw7-_s0(W[8]))&m32
   W[6]=(w22-cw6-_s0(W[7]))&m32;W[5]=(w21-cw5-_s0(W[6]))&m32
   W[4]=(RW20-cw4-_s0(W[5]))&m32;W[3]=(RW19-cw3-_s0(W[4]))&m32
   W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32
   W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,45): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:25]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24]: tbe+=1;continue
   L=stp(*L,W[25],K45[25]);R=stp(*R,W[25],K45[25])
   if not chk(L,R,K45[26],B31): continue
   okt=True
   for rs in (26,27,28):
    L=stp(*L,W[rs],K45[rs]);R=stp(*R,W[rs],K45[rs])
    if not chk(L,R,K45[rs+1],0): okt=False;break
   if not okt: continue
   L=stp(*L,W[29],K45[29]);R=stp(*R,W[29],K45[29])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[30],K45[30]);R=stp(*R,(W[30]+B31)&m32,K45[30])
   if L!=R: continue
   for rq in range(31,45): L=stp(*L,W[rq],K45[rq]);R=stp(*R,W[rq],K45[rq])
   if L==R:
    cr45+=1;tr45+=1
    if d1a(W[30],B31)==IMG30: tf30+=1
  cps.append(cr45/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r45_eq":tr45,"smc_f30_45r":tf30,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 # Sized per Round-79 / 09fcb3e5: 32 fresh CV_1 x 1,024 w0 = 32,768 reduced-width Free-W[0] joint draws -> E[joint]=128 (>=100)!
 st=s64^0x48314832454D5045;NW=32;SW=1024;ND=NW*SW;cw1617=cf30=cj=0;m=M32
 tg=(0x11111111,0x22222222,0x33333333,0x44444444,0x55555555,0x66666666,0x77777777,0x88888888)
 c16_tgt=(RW16-_s1(BWL9[5])-BWL9[0])&m;k0=K45[0];k1=K45[1]
 for _ in range(NW):
  b0=[]
  for _ in range(16): st,x=r32(st);b0.append(x)
  cv1=c45(IV,b0);cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
  ct10=(cv7+_S1(cv4)+((cv4&cv5)^((~cv4&m)&cv6))+k0)&m
  ca0=(ct10+_S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&m;ce0=(cv3+ct10)&m;cw1=(tg[0]-cv6-k1)&m
  for j in range(SW):
   a0=(ca0+j)&m;e0=(ce0+j)&m
   w1=(cw1-_S0(a0)-((a0&cv0)^(a0&cv1_)^(cv0&cv1_))-_S1(e0)-((e0&cv4)^((~e0&m)&cv5)))&m
   ew16=((((_s0(w1)+j)&m)^c16_tgt)&7)==0
   sa,sb,sc,sd,se,sf,sg,sh=stp(cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7,j,k0);w08=[j]
   for r in range(1,9):
    t2=(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc)))&m;t1=(tg[r-1]-t2)&m
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&m)&sg))-K45[r])&m
    w08.append(wr);sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&m,sc,sb,sa,tg[r-1]
   W=w08+list(BWL9)
   for t in range(16,31): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m)
   e1=1 if (ew16 and ((W[17]^RW17)&3)==0) else 0
   e2=1 if (d1a(W[30],B31)==IMG30) else 0
   cw1617+=e1;cf30+=e2
   if e1 and e2: cj+=1
 # Full 65,536-draw Free-W[0] H1 uniformity check on 1 fresh compress45(IV, B_0) CV_1!
 b0=[]
 for _ in range(16): st,x=r32(st);b0.append(x)
 cv1=c45(IV,b0);cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1;st,t16=r32(st);t16&=0xFFFF;t12=t16&0xFFF
 ct10=(cv7+_S1(cv4)+((cv4&cv5)^((~cv4&m)&cv6))+k0)&m
 ca0=(ct10+_S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&m;ce0=(cv3+ct10)&m;cw1=(tg[0]-cv6-k1)&m
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();c24=h16=h12=0
 for j in range(65536):
  a0=(ca0+j)&m;e0=(ce0+j)&m
  w1=(cw1-((((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&m)-(ab^(axb&a0))-((((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&m)-(cv5^(e0&exf)))&m
  v=(((((w1>>7)|(w1<<25))^((w1>>18)|(w1<<14))^(w1>>3))&m)+j)&m
  v24=v&0xFFFFFF;h16+=(v&0xFFFF)==t16;h12+=(v&0xFFF)==t12
  if v24 in s24: c24+=1
  else: s24.add(v24)
 ep=(cw1617*cf30)/float(ND) if ND else 0.0
 cp_lo=_cp99_lo(cj,ND)*256.0
 return {"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_w1617_cnt":cw1617,"h2_f30_cnt":cf30,"h2_joint_cnt":cj,"h2_exp_prod":round(ep,2),"h2_cp99_rat_lo":round(cp_lo,4),"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w21=sw21(st)
   L=((bL[0]+w21)&M32,bL[1],bL[2],bL[3],(bL[4]+w21)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w21)&M32,bR[1],bR[2],bR[3],(bR[4]+w21)&M32,bR[5],bR[6],bR[7])
   st,w22=r32(st);L=stp(*L,w22,K45[22]);R=stp(*R,w22,K45[22])
   obs={"r22_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0,"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
