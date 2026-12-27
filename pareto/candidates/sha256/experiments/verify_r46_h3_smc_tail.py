import bisect,hashlib,json,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;IMG31=0xFFE05000;DE25=32505920
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW21=0xD1F7A842;RW20=0x16659A9B;RW19=0x0A7441E5;RW18=0xE75AA2F2
RW16=250284390;RW17=549877136
DW21=0x11002000;DW17=0xFFDFD000
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA21=0x22140240;A121=0x02000040;A221=0x20140200
ME22=0x00082200;E122=0x00000200;E222=0x00082000;ME21=0x20040200;E121=0x20040200;DE20=0x7FFFFE00
BWL10=(597949661,3545125742,3411233088,1416345237,3121776375,3220170234)
BWR10=(2023576498,4290034392,1387199184,3231888064,1860163915,2146724025)
RPC=((1077497998,4143530591,48924457,2162764177,469716658,3590379693),(2903294579,1639815310,4110808437,2438701888,2737244572,2801233032),(1751797632,2162713818,1409624058,3612502432,1809509434,2418946037),(1044089737,2816773405,3195936013,193828319,1044544082,3579714045))
S10_REF=struct.unpack(">8I",hashlib.sha256(b"r46-p10-v3-s10-ref").digest())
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
def c46(cv,blk):
 W=list(blk)
 for t in range(16,46): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(46): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K46[r])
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
def sw22(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right;nd21=(-DW21)&M32;nd17=(-DW17)&M32
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B31)==nd21 and d1a(w,B31)==nd17: return st,w
def mcs(st):
 st,u0=r32(st);st,u1=r32(st);st,u2=r32(st);st,u3=r32(st);st,u4=r32(st);st,u5=r32(st)
 a21=(u0&(~CXA&M32))|CXA;db=u1&(~MA21&M32);gb=u2&(~ME22&M32);hb=u3&(~ME21&M32)
 return st,(RCA,a21,db|A121,u5,RCE,gb|E122,hb|E121,(u4+DE20)&M32),(RCA,a21,db|A221,u5^B31,RCE,gb|E222,hb,u4)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);sm=0.0
  for i in range(k): sm+=math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq)
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^0x534D433436434F52;N0=1024;NW23=32;BF=(1,512,64);TW=float(N0*NW23*512*64)
 dEt=(DE25,0,0);cps=[];tb0=tbe=tr46=tf31=rok=0;m32=M32;m64=M64;b31=B31;S0=_S0;S1=_S1
 c1=0x9E3779B97F4A7C15;c2=0xBF58476D1CE4E5B9;c3=0x94D049BB133111EB
 cw9=(RW18+_s0(BWL10[0]))&m32;cw8=RW17;cw7=RW16;cw6=(_s1(RW20)+BWL10[5])&m32;cw5=(_s1(RW19)+BWL10[4])&m32
 cw4=(_s1(RW18)+BWL10[3])&m32;cw3=(_s1(RW17)+BWL10[2])&m32;cw2=(_s1(RW16)+BWL10[1])&m32
 cw1=(_s1(BWL10[5])+BWL10[0])&m32;cw0=_s1(BWL10[4])
 for u0,u1,u2,u3,u4,u5 in RPC:
  a21=(u0&(~CXA&m32))|CXA;db=u1&(~MA21&m32);gb=u2&(~ME22&m32);hb=u3&(~ME21&m32)
  bL=(RCA,a21,db|A121,u5,RCE,gb|E122,hb|E121,(u4+DE20)&m32);bR=(RCA,a21,db|A221,u5^b31,RCE,gb|E222,hb,u4)
  if (a21&CXA)==CXA and (bL[2]^bR[2])==MA21 and ((bL[7]-bR[7])&m32)==DE20: rok+=1
  cur=[];k23=K46[23];k24=K46[24];te0=dEt[0]
  la1,la2,la3,la4,la5,la6,la7=bL[1],bL[2],bL[3],bL[5],bL[6],bL[7],bL[0]
  ra1,ra2,ra3,ra4,ra5,ra6,ra7=bR[1],bR[2],bR[3],bR[5],bR[6],bR[7],bR[0]
  for _ in range(N0):
   st,w22=sw22(st)
   l0=(la7+w22)&m32;l4=(bL[4]+w22)&m32;r0=(ra7+w22)&m32;r4=(bR[4]+w22)&m32
   lt1b=(la6+S1(l4)+(la5^(l4&(la4^la5)))+k23)&m32;lt2b=(S0(l0)+((l0&(la1|la2))|(la1&la2)))&m32
   rt1b=(ra6+S1(r4)+(ra5^(r4&(ra4^ra5)))+k23)&m32;rt2b=(S0(r0)+((r0&(ra1|ra2))|(ra1&ra2)))&m32
   l4x=l4^la4;r4x=r4^ra4;l5k=(la5+k24)&m32;r5k=(ra5+k24)&m32
   for _ in range(NW23):
    st=(st+c1)&m64;z=((st^(st>>30))*c2)&m64;z=((z^(z>>27))*c3)&m64;w23=(z^(z>>31))&m32
    lt1=(lt1b+w23)&m32;na=(lt1+lt2b)&m32;ne=(la3+lt1)&m32
    rt1=(rt1b+w23)&m32;ra=(rt1+rt2b)&m32;rne=(ra3+rt1)&m32
    if ((na-ra)&m32)!=b31 or ne!=rne: tb0+=1;continue
    ctL=(l5k+(((ne>>6)|(ne<<26))^((ne>>11)|(ne<<21))^((ne>>25)|(ne<<7)))+(la4^(ne&l4x)))&m32
    ctR=(r5k+(((rne>>6)|(rne<<26))^((rne>>11)|(rne<<21))^((rne>>25)|(rne<<7)))+(ra4^(rne&r4x)))&m32
    if ((la2+ctL-ra2-ctR)&m32)!=te0: continue
    if ((ctL+S0(na)+((na&(l0|la1))|(l0&la1)))&m32)==((ctR+S0(ra)+((ra&(r0|ra1))|(r0&ra1)))&m32):
     cur.append(((na,l0,la1,la2,ne,l4,la4,la5),(ra,r0,ra1,ra2,rne,r4,ra4,ra5),w22,w23,0,0))
  for si in (1,2):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K46[23+si];kc=K46[24+si];te=dEt[si]
   for L,R,w22,w23,w24,w25 in cur:
    la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
    lt1b=(lh+S1(le)+(lg^(le&(lf^lg)))+kw)&m32;lt2b=(S0(la)+((la&(lb|lc))|(lb&lc)))&m32
    rt1b=(rh+S1(re)+(rg^(re&(rf^rg)))+kw)&m32;rt2b=(S0(ra)+((ra&(rb|rc))|(rb&rc)))&m32
    lex=le^lf;rex=re^rf;lgk=(lg+kc)&m32;rgk=(rg+kc)&m32
    for _ in range(bf):
     st=(st+c1)&m64;z=((st^(st>>30))*c2)&m64;z=((z^(z>>27))*c3)&m64;w=(z^(z>>31))&m32
     lt1=(lt1b+w)&m32;na=(lt1+lt2b)&m32;ne=(ld+lt1)&m32
     rt1=(rt1b+w)&m32;nra=(rt1+rt2b)&m32;nre=(rd+rt1)&m32
     ctL=(lgk+(((ne>>6)|(ne<<26))^((ne>>11)|(ne<<21))^((ne>>25)|(ne<<7)))+(lf^(ne&lex)))&m32
     ctR=(rgk+(((nre>>6)|(nre<<26))^((nre>>11)|(nre<<21))^((nre>>25)|(nre<<7)))+(rf^(nre&rex)))&m32
     if ((lc+ctL-rc-ctR)&m32)!=te: continue
     if ((ctL+S0(na)+((na&(la|lb))|(la&lb)))&m32)==((ctR+S0(nra)+((nra&(ra|rb))|(ra&rb)))&m32):
      nxt.append(((na,la,lb,lc,ne,le,lf,lg),(nra,ra,rb,rc,nre,re,rf,rg),w22,w23,w if si==1 else w24,w if si==2 else w25))
   cur=nxt
  cr46=0
  for L,R,w22,w23,w24,w25 in cur:
   W=[0]*46
   for idx in range(6): W[10+idx]=BWL10[idx]
   W[9]=(w25-_s1(w23)-cw9)&m32;W[8]=(w24-_s1(w22)-cw8-_s0(W[9]))&m32
   W[7]=(w23-_s1(RW21)-cw7-_s0(W[8]))&m32;W[6]=(w22-cw6-_s0(W[7]))&m32
   W[5]=(RW21-cw5-_s0(W[6]))&m32;W[4]=(RW20-cw4-_s0(W[5]))&m32
   W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32
   W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-W[9]-_s0(W[1]))&m32
   for t in range(16,46): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,w22,w23,w24,w25]: tbe+=1;continue
   L=stp(*L,W[26],K46[26]);R=stp(*R,W[26],K46[26])
   if not chk(L,R,K46[27],B31): continue
   okt=True
   for rs in (27,28,29):
    L=stp(*L,W[rs],K46[rs]);R=stp(*R,W[rs],K46[rs])
    if not chk(L,R,K46[rs+1],0): okt=False;break
   if not okt: continue
   L=stp(*L,W[30],K46[30]);R=stp(*R,W[30],K46[30])
   if tuple((L[i]-R[i])&m32 for i in range(8))!=(0,0,0,0,0,0,0,B31): continue
   L=stp(*L,W[31],K46[31]);R=stp(*R,(W[31]+B31)&m32,K46[31])
   if L!=R: continue
   for rq in range(32,46): L=stp(*L,W[rq],K46[rq]);R=stp(*R,W[rq],K46[rq])
   if L==R:
    cr46+=1;tr46+=1
    if d1a(W[31],B31)==IMG31: tf31+=1
  cps.append(cr46/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r46_eq":tr46,"smc_f31_46r":tf31,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64,coins):
 st=s64^0x48314832464D5045;NW=32;SW=1024;ND=NW*SW;cw1617=cf31=cj=0;m=M32;m64=M64;b31=B31
 c1=0x9E3779B97F4A7C15;c2=0xBF58476D1CE4E5B9;c3=0x94D049BB133111EB
 a9,a8,a7,a6,e9,e8,e7,e6=S10_REF
 T9=(a9-_S0(a8)-((a8&a7)^(a8&a6)^(a7&a6)))&m;a5=(e9-T9)&m
 T8=(a8-_S0(a7)-((a7&a6)^(a7&a5)^(a6&a5)))&m;a4=(e8-T8)&m
 T7=(a7-_S0(a6)-((a6&a5)^(a6&a4)^(a5&a4)))&m;a3=(e7-T7)&m
 T6=(a6-_S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&m;a2=(e6-T6)&m
 T5=(a5-_S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&m
 Ca1=((T9-_S1(e8)-((e8&e7)^((~e8&m)&e6))-K46[9])-T5)&m
 cr_b=(RW16-_s1(BWL10[4])-Ca1)&m;tg=(a2,a3,a4,a5,a6,a7,a8,a9);k0=K46[0];k1=K46[1];k2_9=K46[2:10]
 b10,b11,b12,b13,b14,b15=BWL10;rw16=RW16;rw17=RW17;im31=IMG31
 for ci in range(NW):
  b0=list(coins)+[0,0,0,0,0,0,0,ci]
  cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c46(IV,b0)
  t10b=(cv7+(((cv4>>6)|(cv4<<26))^((cv4>>11)|(cv4<<21))^((cv4>>25)|(cv4<<7)))+(cv6^(cv4&(cv5^cv6)))+k0)&m
  t20b=((((cv0>>2)|(cv0<<30))^((cv0>>13)|(cv0<<19))^((cv0>>22)|(cv0<<10)))+((cv0&(cv1_|cv2))|(cv1_&cv2)))&m
  c6k1=(cv6+k1)&m;c45x=cv4^cv5;c01=cv0&cv1_;c01x=cv0^cv1_
  for j in range(SW):
   st=(st+c1)&m64;z=((st^(st>>30))*c2)&m64;z=((z^(z>>27))*c3)&m64;w1=(z^(z>>31))&m
   t10=(t10b+j)&m;a0=(t10+t20b)&m;e0=(cv3+t10)&m
   t11=(c6k1+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+(cv5^(e0&c45x))+w1)&m
   t21=((((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))+(c01^(a0&c01x)))&m
   sa=(t11+t21)&m;sb=a0;sc=cv0;sd=cv1_;se=(cv2+t11)&m;sf=e0;sg=cv4;sh=cv5
   W=[j,w1,0,0,0,0,0,0,0,0,b10,b11,b12,b13,b14,b15,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
   for idx in range(8):
    t2=((((sa>>2)|(sa<<30))^((sa>>13)|(sa<<19))^((sa>>22)|(sa<<10)))+((sa&(sb|sc))|(sb&sc)))&m
    ntg=tg[idx];t1=(ntg-t2)&m
    W[idx+2]=(t1-sh-(((se>>6)|(se<<26))^((se>>11)|(se<<21))^((se>>25)|(se<<7)))-(sg^(se&(sf^sg)))-k2_9[idx])&m
    sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&m,sc,sb,sa,ntg
   for t in range(16,32):
    x=W[t-2];y=W[t-15]
    W[t]=(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&m)+W[t-7]+((((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))&m)+W[t-16])&m
   e1=1 if (((W[16]^rw16)&7)==0 and ((W[17]^rw17)&3)==0) else 0
   w31=W[31];w31b=(w31+b31)&m
   d1=(((((w31b>>17)|(w31b<<15))^((w31b>>19)|(w31b<<13))^(w31b>>10))&m)-((((w31>>17)|(w31<<15))^((w31>>19)|(w31<<13))^(w31>>10))&m))&m
   e2=1 if d1==im31 else 0
   cw1617+=e1;cf31+=e2
   if e1 and e2: cj+=1
 # Full 65,536-draw keyed Block-0 B_0[0..7]=coins -> compress46(IV, B_0) R(CV_1, W[0]) H1 uniformity check!
 b0=list(coins)+[0,0,0,0,0,0,1,0]
 cv1=c46(IV,b0);cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=cv1;st,t16=r32(st);t16&=0xFFFF;t12=t16&0xFFF
 ct10=(cv7+_S1(cv4)+((cv4&cv5)^((~cv4&m)&cv6))+k0)&m
 ca0=(ct10+_S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&m;ce0=(cv3+ct10)&m;cr=(cr_b+cv6+k1)&m
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();c24=h16=h12=0
 for j in range(65536):
  w0=((j&1023)<<16)|((j>>10)<<26);a0=(ca0+w0)&m;e0=(ce0+w0)&m
  Rv=(cr+((((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&m)+(ab^(axb&a0))+((((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&m)+(cv5^(e0&exf))-w0)&m
  v24=Rv&0xFFFFFF;h16+=(Rv&0xFFFF)==t16;h12+=(Rv&0xFFF)==t12
  if v24 in s24: c24+=1
  else: s24.add(v24)
 ep=(cw1617*cf31)/float(ND) if ND else 0.0
 cp_lo=_cp99_lo(cj,ND)*256.0
 return {"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_w1617_cnt":cw1617,"h2_f31_cnt":cf31,"h2_joint_cnt":cj,"h2_exp_prod":round(ep,2),"h2_cp99_rat_lo":round(cp_lo,4),"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  sb=bytes.fromhex(str(it["seed"]))
  coins=struct.unpack("<8I",sb[:32] if len(sb)>=32 else hashlib.sha256(sb).digest())
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st,coins))
  else:
   st,bL,bR=mcs(st);st,w22=sw22(st)
   L=((bL[0]+w22)&M32,bL[1],bL[2],bL[3],(bL[4]+w22)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w22)&M32,bR[1],bR[2],bR[3],(bR[4]+w22)&M32,bR[5],bR[6],bR[7])
   st,w23=r32(st);L=stp(*L,w23,K46[23]);R=stp(*R,w23,K46[23])
   obs={"r23_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0,"complete":1}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
