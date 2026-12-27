import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;IMG29=0xFFE05000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW19=0xFD0C39AD;RW18=0x956A1434;RW17=0xE1DE8280;RW16=0x8F387479
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A119=0x02000040;A219=0x20140200
ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;E119=0x20040200;DE18=0x7FFFFE00
BWL8=(4639714,3030130512,2217295640,102221318,1036702868,1076093107,259501196,2152533449)
BWR8=(1775855361,425606053,886367712,4070789195,1429909828,2252020,461071924,2150424009)
RPC=((3086431296,1750851710,4069694383,555471207,1998693536,780799919),(4245930483,376295933,45931105,3564153548,694395957,3334202181),(3429976804,3218182421,694670640,3362005928,75653525,4102987290),(2816303729,2840596536,692631991,2011552108,3315762908,2109424558))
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
def c44(cv,blk):
 W=list(blk)
 for t in range(16,44): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(44): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K44[r])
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
def sw20(st):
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
 a19=(u0&(~CXA&M32))|CXA;db=u1&(~MA19&M32);gb=u2&(~ME20&M32);hb=u3&(~ME19&M32)
 return st,(RCA,a19,db|A119,u5,RCE,gb|E120,hb|E119,(u4+DE18)&M32),(RCA,a19,db|A219,u5^B31,RCE,gb|E220,hb,u4)
def rsmc(s64):
 st=s64^0x534D433434434F52;N0=4096;BF=(1,1024,64);TW=float(N0*1024*64)
 dEt=(0x01F00040,0,0);cps=[];tb0=tbe=tr44=tf29=rok=0;m32=M32
 cw7=(RW16+_s0(BWL8[0]))&m32;cw6=BWL8[7];cw5=(_s1(RW19)+BWL8[6])&m32;cw4=(_s1(RW18)+BWL8[5])&m32
 cw3=(_s1(RW17)+BWL8[4])&m32;cw2=(_s1(RW16)+BWL8[3])&m32;cw1=(_s1(BWL8[7])+BWL8[2])&m32;cw0=(_s1(BWL8[6])+BWL8[1])&m32
 for u0,u1,u2,u3,u4,u5 in RPC:
  a19=(u0&(~CXA&m32))|CXA;db=u1&(~MA19&m32);gb=u2&(~ME20&m32);hb=u3&(~ME19&m32)
  bL=(RCA,a19,db|A119,u5,RCE,gb|E120,hb|E119,(u4+DE18)&m32);bR=(RCA,a19,db|A219,u5^B31,RCE,gb|E220,hb,u4)
  if (a19&CXA)==CXA and (bL[2]^bR[2])==MA19 and ((bL[7]-bR[7])&m32)==DE18: rok+=1
  cur=[];k21=K44[21];k22=K44[22]
  for _ in range(N0):
   st,w20=sw20(st);st,w21=r32(st)
   L=((bL[0]+w20)&m32,bL[1],bL[2],bL[3],(bL[4]+w20)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w20)&m32,bR[1],bR[2],bR[3],(bR[4]+w20)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w21,k21);R=stp(*R,w21,k21)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k22,dEt[0]): cur.append((L,R,w20,w21,0,0))
  for si in (1,2):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K44[21+si];kc=K44[22+si];te=dEt[si]
   for L,R,w20,w21,w22,w23 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te): nxt.append((L2,R2,w20,w21,w if si==1 else w22,w if si==2 else w23))
   cur=nxt
  cr44=0
  for L,R,w20,w21,w22,w23 in cur:
   W=[0]*44
   for idx in range(8): W[8+idx]=BWL8[idx]
   W[7]=(w23-_s1(w21)-cw7)&m32;W[6]=(w22-_s1(w20)-cw6-_s0(W[7]))&m32
   W[5]=(w21-cw5-_s0(W[6]))&m32;W[4]=(w20-cw4-_s0(W[5]))&m32
   W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32
   W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,44): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:24]!=[RW16,RW17,RW18,RW19,w20,w21,w22,w23]: tbe+=1;continue
   L=stp(*L,W[24],K44[24]);R=stp(*R,W[24],K44[24])
   if not chk(L,R,K44[25],B31): continue
   okt=True
   for rs in (25,26,27):
    L=stp(*L,W[rs],K44[rs]);R=stp(*R,W[rs],K44[rs])
    if not chk(L,R,K44[rs+1],0): okt=False;break
   if not okt: continue
   L=stp(*L,W[28],K44[28]);R=stp(*R,W[28],K44[28])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[29],K44[29]);R=stp(*R,(W[29]+B31)&m32,K44[29])
   if L!=R: continue
   for rq in range(30,44): L=stp(*L,W[rq],K44[rq]);R=stp(*R,W[rq],K44[rq])
   if L==R:
    cr44+=1;tr44+=1
    if d1a(W[29],B31)==IMG29: tf29+=1
  cps.append(cr44/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r44_eq":tr44,"smc_f29_44r":tf29,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5044;NW=16;SW=128;cw1619=cf29=cj=0
 tg=(0x11111111,0x22222222,0x33333333,0x44444444,0x55555555,0x66666666,0x77777777,0x88888888)
 for _ in range(NW):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,w15b=r32(st)
  for j in range(SW):
   cv1=c44(IV,pf+[(w15b+j)&M32]);sa,sb,sc,sd,se,sf,sg,sh=cv1;w07=[]
   for r in range(8):
    t1=(tg[r]-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K44[r])&M32
    w07.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K44[r])
   W=w07+list(BWL8)
   for t in range(16,30): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   ew16=1 if (((W[16]^RW16)&0x3)==0 and ((W[17]^RW17)&0x3)==0 and (((RCA+W[20])&0x00000240)==0x00000240) and (((RCE+W[20])&0x00042000)==0x00040000)) else 0
   ef29=1 if (d1a(W[29],B31)==IMG29) else 0
   cw1619+=ew16;cf29+=ef29
   if ew16 and ef29: cj+=1
 m=M32;k15=K44[15];ks=K44[16:];c24=h16=h20=0;NW1=1
 for _ in range(NW1):
  p65=[]
  for _ in range(15): st,x=r32(st);p65.append(x)
  st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF
  a15,b15,c15,d15,e15,f15,g15,h15=IV
  for r in range(15): a15,b15,c15,d15,e15,f15,g15,h15=stp(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K44[r])
  W=p65+[0]*29;W[16]=(_s1(W[14])+W[9]+_s0(W[1])+W[0])&m;P0=[(_s0(W[r+1])+W[r]+(W[r+9] if r<6 else 0))&m for r in range(1,14)];s24=set();k16=ks[0];ks1=ks[1:]
  for cvi in range(65536):
   a,b,c,d,e,f,g,h=a15,b15,c15,d15,e15,f15,g15,h15;w15=(wb+cvi)&m;W[15]=w15
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k15+w15)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k16+W[16])&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   for r in range(1,28):
    x=W[r+14];s1x=(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))
    if r<6:wn=(s1x+P0[r-1])&m
    elif r<14:wn=(s1x+W[r+9]+P0[r-1])&m
    else:y=W[r+1];wn=(s1x+W[r+9]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[r])&m
    W[r+16]=wn;t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+ks1[r-1]+wn)&m;t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m;a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16;h20+=(a&0xFFFFF)==t20
   if v in s24:c24+=1
   else:s24.add(v)
 return {"h1_wins":NW1,"h1_col24":c24,"h1_hit16":h16,"h1_hit20":h20,"h2_w1619_sg_cnt":cw1619,"h2_f29_cnt":cf29,"h2_joint_cnt":cj,"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w20=sw20(st)
   L=((bL[0]+w20)&M32,bL[1],bL[2],bL[3],(bL[4]+w20)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w20)&M32,bR[1],bR[2],bR[3],(bR[4]+w20)&M32,bR[5],bR[6],bR[7])
   st,w21=r32(st);L=stp(*L,w21,K44[21]);R=stp(*R,w21,K44[21])
   obs={"r21_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0,"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r44_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
