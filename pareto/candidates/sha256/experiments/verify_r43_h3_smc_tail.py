import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA,RCE,RW18,RW17,RW16,DW15,DW14,DW7=0x0B4D133C,0x8AA5001A,0xFD0C39AD,0x956A1434,0xE1DE8280,0x20C810A2,0xFFDFD000,0x7EABBE80
CXA,CME,CVE,MA19,A119,A219=0xA2140240,0x201C2000,0x20140000,0x22140240,0x02000040,0x20140200
ME20,E120,E220,ME19,E119,DE18=0x00082200,0x200,0x82000,0x20040200,0x20040200,0x7FFFFE00
BWL=(0xCB5E1680,0x157858D5,0xB772ACAD,0x0617C606,0x3DCAD494,0x4023E0B3,0x04014882,0x804D0DC9,0x8F387479)
EX_S8=(1944106174,3895491535,4058114071,1201021898,1243418839,2507464196,941546047,647379112)
BC_WL=(0,0,0,0,0,0,0,3411940992,1973955567,235031644,1698429944,70113028,3727979795,3629377711,2779703847,328884073)
BC_W16=3111591557;BC_W17=2506757172
RPC=((2402841721,4150051808,3256912210,804310511,2863879705,569763568,822016976),(2411494520,3996489314,1512179023,865524947,673696583,1841274497,1388369856),(3476848252,3885367010,2655547456,2027947966,1581469689,2944173587,1718793295),(3484972669,3057560525,3322589518,345254583,3637906400,700939238,309205422))
def _s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def d0a(w,d):return(_s0((w+d)&M32)-_s0(w))&M32
def d1a(w,d):return(_s1((w+d)&M32)-_s1(w))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def sbk(st,w,k):
 a1,b1,c1,d1,e1,f1,g1,h1=st;a,b,c,e,f,g=b1,c1,d1,f1,g1,h1;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32;t1=(a1-t2)&M32
 return (a,b,c,(e1-t1)&M32,e,f,g,(t1-_S1(e)-((e&f)^((~e&M32)&g))-k-w)&M32)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+kc)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def c43(cv,blk):
 W=list(blk)
 for t in range(16,43): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(43): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K43[r])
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
def sw19(st):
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
 a18=(u0&(~CXA&M32))|CXA;db=u1&(~MA19&M32);gb=u2&(~ME20&M32);hb=u3&(~ME19&M32)
 return st,(RCA,a18,db|A119,u5,RCE,gb|E120,hb|E119,(u4+DE18)&M32),(RCA,a18,db|A219,u5^B31,RCE,gb|E220,hb,u4)
def rsmc(s64):
 st=s64^0x534D433433434F52;N0=6144;BF=(1,1024,32);TW=float(N0*1024*32)
 dEt=(0x01F00040,0,0);cps=[];tb0=tbe=tr43=tf28=rok=0;m32=M32
 for w15,a18,al17,al16,el18,el17,el16 in RPC:
  bL=(RCA,a18,al17,al16,RCE,el18,el17,el16);bR=(RCA,a18,al17^MA19,al16^B31,RCE,el18^ME20,el17^ME19,(el16-DE18)&m32)
  if (a18&CXA)==CXA and (bL[2]^bR[2])==MA19 and ((bL[7]-bR[7])&m32)==DE18: rok+=1
  wl=list(BWL);wl[8]=w15;f28t=(-(d0a(w15,DW15)+DW14))&m32
  cw6=(wl[8]+_s0(wl[0]))&m32;cw5=wl[7];cw4=(_s1(RW18)+wl[6])&m32
  cw3=(_s1(RW17)+wl[5])&m32;cw2=(_s1(RW16)+wl[4])&m32;cw1=(_s1(wl[8])+wl[3])&m32;cw0=(_s1(wl[7])+wl[2])&m32
  cur=[];k20=K43[20];k21=K43[21]
  for _ in range(N0):
   st,w19=sw19(st);st,w20=r32(st)
   L=((bL[0]+w19)&m32,bL[1],bL[2],bL[3],(bL[4]+w19)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w19)&m32,bR[1],bR[2],bR[3],(bR[4]+w19)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w20,k20);R=stp(*R,w20,k20)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k21,dEt[0]): cur.append((L,R,w19,w20,0,0))
  for si in (1,2):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K43[20+si];kc=K43[21+si];te=dEt[si]
   for L,R,w19,w20,w21,w22 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te):
      if si==1: nxt.append((L2,R2,w19,w20,w,0))
      else: nxt.append((L2,R2,w19,w20,w21,w))
   cur=nxt
  cr43=0
  for L,R,w19,w20,w21,w22 in cur:
   W=[0]*43
   for idx in range(9): W[7+idx]=wl[idx]
   W[6]=(w22-_s1(w20)-cw6)&m32;W[5]=(w21-_s1(w19)-cw5-_s0(W[6]))&m32
   W[4]=(w20-cw4-_s0(W[5]))&m32;W[3]=(w19-cw3-_s0(W[4]))&m32
   W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,43): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:23]!=[RW16,RW17,RW18,w19,w20,w21,w22]: tbe+=1;continue
   okt=True
   for rs in (23,24,25,26):
    L=stp(*L,W[rs],K43[rs]);R=stp(*R,W[rs],K43[rs])
    Lc=stp(*L,0,K43[rs+1]);Rc=stp(*R,0,K43[rs+1])
    te2=B31 if rs==23 else 0
    if rs==23:
     if ((Lc[4]-Rc[4])&m32)!=te2 or Lc[0]!=Rc[0]: okt=False;break
    else:
     if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L=stp(*L,W[27],K43[27]);R=stp(*R,W[27],K43[27])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[28],K43[28]);R=stp(*R,(W[28]+B31)&m32,K43[28])
   if L!=R: continue
   for rq in range(29,43): L=stp(*L,W[rq],K43[rq]);R=stp(*R,W[rq],K43[rq])
   if L==R:
    cr43+=1;tr43+=1
    if d1a(W[28],B31)==f28t: tf28+=1
  cps.append(cr43/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r43_eq":tr43,"smc_f28_43r":tf28,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5043;NW=16;SW=128;cf7=cw1618=cf28=cj=0
 s7=sbk(EX_S8,BC_WL[7],K43[7])
 a6,a5,a4,a3,e6,e5,e4,e3=s7
 a2=(e6-((a6-_S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&M32))&M32
 a1=(e5-((a5-_S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M32))&M32
 a0=(e4-((a4-_S0(a3)-((a3&a2)^(a3&a1)^(a2&a1)))&M32))&M32
 f28t=(-(d0a(BWL[8],DW15)+DW14))&M32;tg=(a0,a1,a2,a3,a4,a5,a6)
 for _ in range(NW):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,w15b=r32(st)
  for j in range(SW):
   cv1=c43(IV,pf+[(w15b+j)&M32]);sa,sb,sc,sd,se,sf,sg,sh=cv1;w06=[]
   for r in range(7):
    t1=(tg[r]-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K43[r])&M32
    w06.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K43[r])
   w7p=(BC_WL[7]+e3-sh)&M32
   W=w06+[w7p]+list(BC_WL[8:])
   for t in range(16,29): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   ef7=1 if (((d0a(w7p,DW7)+DW15)&0xF)==0) else 0
   ew1618=1 if (((W[16]^BC_W16)&0x3)==0 and ((W[17]^BC_W17)&0x3)==0 and (((RCA+W[19])&0x00000240)==0x00000240) and (((RCE+W[19])&0x00042000)==0x00040000)) else 0
   ef28=1 if (d1a(W[28],B31)==f28t) else 0
   cf7+=ef7;cw1618+=ew1618;cf28+=ef28
   if ef7 and ew1618 and ef28: cj+=1
 m=M32;k15=K43[15];ks=K43[16:];c24=h16=h20=0;NW1=1
 for _ in range(NW1):
  p65=[]
  for _ in range(15): st,x=r32(st);p65.append(x)
  st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF
  a15,b15,c15,d15,e15,f15,g15,h15=IV
  for r in range(15):a15,b15,c15,d15,e15,f15,g15,h15=stp(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K43[r])
  W=p65+[0]*28;W[16]=(_s1(W[14])+W[9]+_s0(W[1])+W[0])&m;P0=[(_s0(W[r+1])+W[r]+(W[r+9]if r<6 else 0))&m for r in range(1,14)];s24=set();k16=ks[0];ks1=ks[1:]
  for cvi in range(65536):
   a,b,c,d,e,f,g,h=a15,b15,c15,d15,e15,f15,g15,h15;w15=(wb+cvi)&m;W[15]=w15
   for kw,wn in((k15,w15),(k16,W[16])):
    t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+kw+wn)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   for r in range(1,27):
    x=W[r+14];s1x=(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))
    if r<6:wn=(s1x+P0[r-1])&m
    elif r<14:wn=(s1x+W[r+9]+P0[r-1])&m
    else:y=W[r+1];wn=(s1x+W[r+9]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[r])&m
    W[r+16]=wn;t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+ks1[r-1]+wn)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16;h20+=(a&0xFFFFF)==t20
   if v in s24:c24+=1
   else:s24.add(v)
 return{"h1_wins":NW1,"h1_col24":c24,"h1_hit16":h16,"h1_hit20":h20,"h2_f7_cnt":cf7,"h2_w1618_sg_cnt":cw1618,"h2_f28_cnt":cf28,"h2_joint_cnt":cj,"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w19=sw19(st)
   L=((bL[0]+w19)&M32,bL[1],bL[2],bL[3],(bL[4]+w19)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w19)&M32,bR[1],bR[2],bR[3],(bR[4]+w19)&M32,bR[5],bR[6],bR[7])
   st,w20=r32(st);L=stp(*L,w20,K43[20]);R=stp(*R,w20,K43[20])
   obs={"r20_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0,"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r43_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
