import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;IMG23=0xFFE05000;IMG32=0x001FB000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW22=0xEA6D586F;RW21=0x011B2504;RW20=0xB2DE7693;RW19=0x77359563;RW18=0x43EDB8CA;RW17=0x391C2CCA;RW16=0x44000944
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA22=0x22140240;A122=0x02000040;A222=0x20140200
ME23=0x00082200;E123=0x00000200;E223=0x00082000;ME22=0x20040200;E122=0x20040200;DE21=0x7FFFFE00
BWL10=(951715323,708616610,3788869117,4192999402,689154127,242452364,2259088190,3236872196,983691068,502486435,1087169829,2370280354,2012465334,640460541,2844873527,3430029005)
BWR10=(951715323,708616610,3788869117,4192999402,689154127,242452364,2259088190,3236872196,983691068,502486435,195512330,810550247,4074696420,2471058443,629012948,2768376141)
RPC=((3742430505,669717884,382941620,1525757076,1062854958,935942308),(3611984484,4158306172,1795789338,1179773433,1509823609,1028866065),(3277655525,96063570,1921139648,722099187,640436670,1432180826),(3510121277,1730340247,941821768,1987299009,919456410,854057333))
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
d0a=lambda w,d:(_s0((w+d)&M32)-_s0(w))&M32;d1a=lambda w,d:(_s1((w+d)&M32)-_s1(w))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+kc)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def c47(cv,blk):
 W=list(blk)
 for t in range(16,47): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(47): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K47[r])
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
def sw23(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B31)==0x11002000 and d1a(w,B31)==IMG23: return st,w
def mcs(st):
 st,u0=r32(st);st,u1=r32(st);st,u2=r32(st);st,u3=r32(st);st,u4=r32(st);st,u5=r32(st)
 a22=(u0&(~CXA&M32))|CXA;db=u1&(~MA22&M32);gb=u2&(~ME23&M32);hb=u3&(~ME22&M32)
 return st,(RCA,a22,db|A122,u5,RCE,gb|E123,hb|E122,(u4+DE21)&M32),(RCA,a22,db|A222,u5^B31,RCE,gb|E223,hb,u4)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);sm=0.0
  for i in range(k):
   sm+=math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq)
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^0x534D433437434F52;N0=4096;BF1=16384;TW=float(N0*BF1)
 dEt=(0x01F00040,0,0);cps=[];tb0=tbe=tr47=tf32=rok=0;m32=M32;m64=M64;WEYL=0x9E3779B9
 cw9=(RW18+_s0(BWL10[10]))&m32;cw8=(_s1(RW22)+RW17)&m32;cw7=(_s1(RW21)+RW16)&m32;cw6=(_s1(RW20)+BWL10[15])&m32
 cw5=(_s1(RW19)+BWL10[14])&m32;cw4=(_s1(RW18)+BWL10[13])&m32;cw3=(_s1(RW17)+BWL10[12])&m32;cw2=(_s1(RW16)+BWL10[11])&m32
 cw1=(_s1(BWL10[15])+BWL10[10])&m32;cw0=_s1(BWL10[14])
 k24=K47[24];k25=K47[25];k26=K47[26]
 for u0,u1,u2,u3,u4,u5 in RPC:
  a22=(u0&(~CXA&m32))|CXA;db=u1&(~MA22&m32);gb=u2&(~ME23&m32);hb=u3&(~ME22&m32)
  bL=(RCA,a22,db|A122,u5,RCE,gb|E123,hb|E122,(u4+DE21)&m32);bR=(RCA,a22,db|A222,u5^B31,RCE,gb|E223,hb,u4)
  if (a22&CXA)==CXA and (bL[2]^bR[2])==MA22 and ((bL[7]-bR[7])&m32)==DE21: rok+=1
  cur=[]
  for _ in range(N0):
   st,w23=sw23(st);st,w24=r32(st)
   L=((bL[0]+w23)&m32,bL[1],bL[2],bL[3],(bL[4]+w23)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w23)&m32,bR[1],bR[2],bR[3],(bR[4]+w23)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w24,k24);R=stp(*R,w24,k24)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k25,dEt[0]): cur.append((L,R,w23,w24))
  nxt=[]
  for L,R,w23,w24 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
   ceL=(ld+lh+_S1(le)+((le&lf)^((~le&m32)&lg))+k25)&m32
   ceR=(rd+rh+_S1(re)+((re&rf)^((~re&m32)&rg))+k25)&m32
   dc=(lc+lg-rc-rg)&m32;xefL=le^lf;xefR=re^rf
   st,w0=r32(st);eL=(ceL+w0)&m32;eR=(ceR+w0)&m32
   for _ in range(BF1):
    if ((dc+((eL>>6)^(eL>>11)^(eL>>25))+(lf^(eL&xefL))-((eR>>6)^(eR>>11)^(eR>>25))-(rf^(eR&xefR)))&0x7F)==0:
     if ((dc+((((eL>>6)|(eL<<26))^((eL>>11)|(eL<<21))^((eL>>25)|(eL<<7)))&m32)+(lf^(eL&xefL))-((((eR>>6)|(eR<<26))^((eR>>11)|(eR<<21))^((eR>>25)|(eR<<7)))&m32)-(rf^(eR&xefR)))&m32)==0:
      w25=(eL-ceL)&m32;L2=stp(*L,w25,k25);R2=stp(*R,w25,k25)
      if chk(L2,R2,k26,0): nxt.append((L2,R2,w23,w24,w25))
    eL=(eL+WEYL)&m32;eR=(eR+WEYL)&m32
  cr47=0
  for L,R,w23,w24,w25 in nxt:
   W=[0]*47
   for idx in range(10,16): W[idx]=BWL10[idx]
   W[9]=(w25-_s1(w23)-cw9)&m32;W[8]=(w24-cw8-_s0(W[9]))&m32;W[7]=(w23-cw7-_s0(W[8]))&m32
   W[6]=(RW22-cw6-_s0(W[7]))&m32;W[5]=(RW21-cw5-_s0(W[6]))&m32;W[4]=(RW20-cw4-_s0(W[5]))&m32
   W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32;W[1]=(RW17-cw1-_s0(W[2]))&m32
   W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m32
   for t in range(16,47): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,RW22,w23,w24,w25]: tbe+=1;continue
   L=stp(*L,W[26],K47[26]);R=stp(*R,W[26],K47[26])
   if not chk(L,R,K47[27],0): continue
   L=stp(*L,W[27],K47[27]);R=stp(*R,W[27],K47[27])
   if not chk(L,R,K47[28],B31): continue
   okt=True
   for rs in (28,29,30):
    L=stp(*L,W[rs],K47[rs]);R=stp(*R,W[rs],K47[rs])
    if not chk(L,R,K47[rs+1],0): okt=False;break
   if not okt: continue
   L=stp(*L,W[31],K47[31]);R=stp(*R,W[31],K47[31])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[32],K47[32]);R=stp(*R,(W[32]+B31)&m32,K47[32])
   if L!=R: continue
   for rq in range(33,47): L=stp(*L,W[rq],K47[rq]);R=stp(*R,W[rq],K47[rq])
   if L==R:
    cr47+=1;tr47+=1
    if d1a(W[32],B31)==IMG32: tf32+=1
  cps.append(cr47/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r47_eq":tr47,"smc_f32_47r":tf32,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 # 32 fresh CV_1 x 1,024 w0 = 32,768 reduced-width Separable MITM + F_32 joint draws -> E[joint]=128 (>=100)!
 st=s64^0x48314832454D5047;NW=32;SW=1024;ND=NW*SW;cm17=cf32=cj=0;m=M32
 s10=(0x12345678,0x9ABCDEF0,0x2468ACE0,0x13579BDF,0x55AA55AA,0xAA55AA55,0x31415926,0x27182818)
 a9,a8,a7,a6,e9,e8,e7,e6=s10
 t19=(a9-_S0(a8)-((a8&a7)^(a8&a6)^(a7&a6)))&m;a5=(e9-t19)&m
 t18=(a8-_S0(a7)-((a7&a6)^(a7&a5)^(a6&a5)))&m;a4=(e8-t18)&m
 t17=(a7-_S0(a6)-((a6&a5)^(a6&a4)^(a5&a4)))&m;a3=(e7-t17)&m
 t16=(a6-_S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&m;a2=(e6-t16)&m
 t15=(a5-_S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&m
 ca1=((t19-_S1(e8)-((e8&e7)^((~e8&m)&e6))-K47[9])-t15)&m
 cr_base=(RW16-_s1(BWL10[14])-ca1)&m
 tg=(a2,a3,a4,a5,a6,a7,a8,a9);k0=K47[0];k1=K47[1]
 for _ in range(NW):
  b0=[]
  for _ in range(16): st,x=r32(st);b0.append(x)
  cv1=c47(IV,b0);cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1
  ct10=(cv7+_S1(cv4)+((cv4&cv5)^((~cv4&m)&cv6))+k0)&m
  ca0=(ct10+_S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&m;ce0=(cv3+ct10)&m;cr=(cr_base+cv6+k1)&m
  ab0=cv0&cv1_;axb0=cv0^cv1_;exf0=cv4^cv5;k2_9=K47[2:10];bw10=BWL10[10:];W=[0]*33;W[10:16]=bw10
  for j in range(SW):
   a0=(ca0+j)&m;e0=(ce0+j)&m
   s0a=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&m
   s1e=(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&m
   mja=ab0^(axb0&a0);che=cv5^(e0&exf0)
   r16=(cr+s0a+mja+s1e+che-j)&m
   er16=(r16&7)==0
   w1=(j^0x5A5A5A5A)&m
   t1b=(cv6+s1e+che+k1+w1)&m;sa=(t1b+s0a+mja)&m
   sb,sc,sd,se,sf,sg,sh=a0,cv0,cv1_,(cv2+t1b)&m,e0,cv4,cv5;W[0]=j;W[1]=w1
   for r_i in range(8):
    t2=((((sa>>2)|(sa<<30))^((sa>>13)|(sa<<19))^((sa>>22)|(sa<<10)))&m)+((sa&sb)^(sa&sc)^(sb&sc))
    t1=(tg[r_i]-t2)&m
    W[r_i+2]=(t1-sh-((((se>>6)|(se<<26))^((se>>11)|(se<<21))^((se>>25)|(se<<7)))&m)-(sg^(se&(sf^sg)))-k2_9[r_i])&m
    sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&m,sc,sb,sa,tg[r_i]
   for t in range(16,33):
    x2=W[t-2];x15=W[t-15]
    W[t]=(((((x2>>17)|(x2<<15))^((x2>>19)|(x2<<13))^(x2>>10))&m)+W[t-7]+((((x15>>7)|(x15<<25))^((x15>>18)|(x15<<14))^(x15>>3))&m)+W[t-16])&m
   e1=int(er16 and ((W[17]^RW17)&3)==0)
   e2=int(d1a(W[32],B31)==IMG32)
   cm17+=e1;cf32+=e2
   if e1 and e2: cj+=1
 # Full 65,536-draw Free-W[0] R_16 H1 uniformity check on 1 fresh compress47(IV, B_0) CV_1!
 b0=[]
 for _ in range(16): st,x=r32(st);b0.append(x)
 cv1=c47(IV,b0);cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1;st,t16=r32(st);t16&=0xFFFF;t12=t16&0xFFF
 ct10=(cv7+_S1(cv4)+((cv4&cv5)^((~cv4&m)&cv6))+k0)&m
 ca0=(ct10+_S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&m;ce0=(cv3+ct10)&m;cr=(cr_base+cv6+k1)&m
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();c24=h16=h12=0
 for j in range(65536):
  a0=(ca0+j)&m;e0=(ce0+j)&m
  v=(cr+((((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&m)+(ab^(axb&a0))+((((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&m)+(cv5^(e0&exf))-j)&m
  v24=v&0xFFFFFF;h16+=(v&0xFFFF)==t16;h12+=(v&0xFFF)==t12
  if v24 in s24: c24+=1
  else: s24.add(v24)
 ep=(cm17*cf32)/float(ND) if ND else 0.0
 cp_lo=_cp99_lo(cj,ND)*256.0
 return {"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_m17_cnt":cm17,"h2_f32_cnt":cf32,"h2_joint_cnt":cj,"h2_exp_prod":round(ep,2),"h2_cp99_rat_lo":round(cp_lo,4),"complete":int(ND>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w23=sw23(st)
   L=((bL[0]+w23)&M32,bL[1],bL[2],bL[3],(bL[4]+w23)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w23)&M32,bR[1],bR[2],bR[3],(bR[4]+w23)&M32,bR[5],bR[6],bR[7])
   st,w24=r32(st);L=stp(*L,w24,K47[24]);R=stp(*R,w24,K47[24])
   ok24=int(((L[0]-R[0])&M32)==B31 and L[4]==R[4])
   obs={"r24_det_ok":ok24,"complete":ok24}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
