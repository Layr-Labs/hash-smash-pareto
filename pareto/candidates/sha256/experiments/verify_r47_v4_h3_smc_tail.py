import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;B=0x80000000;IMG23=0xffe03000;IMG32=0x00205000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0b4d133c;RCE=0x8aa5001a;RW23=0x970f0408;RW22=0x514030ae;DW22=0xeeffe000
CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000;MA22=0x22140240;A122=0x02000040;A222=0x20140200
ME23=0x00082200;E123=0x00000200;E223=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
K6B=((1<<2)|(1<<21)|(1<<30),(1<<4)|(1<<23),1<<7,1<<10,1<<12,1<<16)
BWL10=(4173994392,3710131828,3632144670,1130529947,4142131323,1616700177,4054204038,3161576266,719835199,494922486,671371995,1881118527,1351881327,844899352,116628818,4241775763)
COH=(0x202612274720C001,0x202612274720C102,0x202612274720C203)
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+S1(le)+((le&lf)^((~le&M)&lg))+kc)&M;rt1=(rh+S1(re)+((re&rf)^((~re&M)&rg))+kc)&M
 return ((ld+lt1-rd-rt1)&M)==te and ((lt1+S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M)==((rt1+S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M)
def ex47(m):
 W=list(m)
 for t in range(16,47): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def c47(cv,blk):
 W=ex47(blk);s=cv
 for r in range(47): s=stp(*s,W[r],K47[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg(ca,ce):
 dp=[[0]*4 for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(ca>>b)&1;bce=(ce>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   for u in(0,1):
    sa=bca+u+(s>>1);se=bce+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(ca>>sh)&255;ceb=(ce>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if ((sa&mab)==mab) and ((se&meb)==veb):
     nx=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][nx]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(nx);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
def sw23(st,sgc):
 c0,c1,c2,c3=sgc;br=bisect.bisect_right
 if c0[0][0]==0: return st,None
 for _ in range(2048):
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B)==((0-DW22)&M) and d1a(w,B)==IMG23: return st,w
 return st,None
def mk_s22(u):
 A23=(RCA+RW23)&M;E23=(RCE+RW23)&M
 A22=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA22&M);gb=u[2]&(~(ME23|CM2)&M);hb=u[3]&(~ME22&M);ER20=u[4]|CM4
 def bk1(s,w,r):
  t1=(s[0]-S0(s[1])-((s[1]&s[2])^(s[1]&s[3])^(s[2]&s[3])))&M;d=(s[4]-t1)&M
  return(s[1],s[2],s[3],d,s[5],s[6],s[7],(t1-S1(s[5])-((s[5]&s[6])^((~s[5]&M)&s[7]))-K47[r]-w)&M)
 return bk1(bk1((A23,A22,db|A122,u[5],E23,gb|E123|CV2,hb|ME22,(ER20+DE21)&M),RW23,23),RW22,22),bk1(bk1((A23,A22,db|A222,u[5]^B,E23,gb|E223|CV2,hb,ER20),(RW23+B)&M,23),(RW22+DW22)&M,22)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);sm=sum(math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq) for i in range(k))
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^0x534D433437324F52;N0=4096;BF1=16384;TW=float(N0*BF1)
 bw=ex47(BWL10);RW16,RW17,RW18,RW19,RW20,RW21=bw[16:22]
 cw9=(RW18+s0(BWL10[10]))&M;cw7=(s1(RW21)+RW16)&M;cw5=(s1(RW19)+BWL10[14])&M;cw4=(s1(RW18)+BWL10[13])&M
 cw3=(s1(RW17)+BWL10[12])&M;cw2=(s1(RW16)+BWL10[11])&M;cw1=(s1(BWL10[15])+BWL10[10])&M;cw0=s1(BWL10[14])
 k24,k25,k26=K47[24],K47[25],K47[26];WEYL=0x9E3779B9;cps=[];tb0=tbe=tr47=tf32=rok=0
 for ci in range(4):
  cs=COH[0]^(((ci+1)*0xD1B54A32D192ED03)&N);u=[]
  for _ in range(6): cs,z=r64(cs);u.append(z&M)
  bL,bR=mk_s22(u);s23a=[];sga=[]
  for w22 in(RW22,RW22^K6B[0],RW22^K6B[1]):
   sL=stp(*bL,w22,K47[22]);sR=stp(*bR,(w22+DW22)&M,K47[22])
   t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K47[23])&M
   sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
   if sg[0][0][0]>0:
    st,wt=sw23(st,sg)
    if wt is not None: s23a.append((w22,sL,sR));sga.append(sg)
   if len(s23a)==2: break
  if s23a and all((x[1][0]&CXA)==CXA for x in s23a): rok+=1
  cur=[];ns=len(s23a)
  for idx in range(N0):
   mi=idx%ns;w22,sL,sR=s23a[mi];st,w23=sw23(st,sga[mi])
   if w23 is None: continue
   st,w24=r32(st)
   L=stp(*stp(*sL,w23,K47[23]),w24,k24);R=stp(*stp(*sR,(w23+B)&M,K47[23]),w24,k24)
   if ((L[0]-R[0])&M)!=B or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k25,0x01F00040): cur.append((L,R,w22,w23,w24))
  nxt=[]
  for L,R,w22,w23,w24 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
   ceL=(ld+lh+S1(le)+((le&lf)^((~le&M)&lg))+k25)&M;ceR=(rd+rh+S1(re)+((re&rf)^((~re&M)&rg))+k25)&M
   dc=(lc+lg-rc-rg)&M;xefL=le^lf;xefR=re^rf;st,w0=r32(st);eL=(ceL+w0)&M;eR=(ceR+w0)&M;M_=M;W_=WEYL;lf7=lf&127;rf7=rf&127;xL7=xefL&127;xR7=xefR&127;dc7=dc&127
   for _ in range(BF1):
    if ((dc7+((eL>>6)^(eL>>11)^(eL>>25))+(lf7^(eL&xL7))-((eR>>6)^(eR>>11)^(eR>>25))-(rf7^(eR&xR7)))&127)==0:
     if ((dc+S1(eL)+(lf^(eL&xefL))-S1(eR)-(rf^(eR&xefR)))&M_)==0:
      w25=(eL-ceL)&M_;L2=stp(*L,w25,k25);R2=stp(*R,w25,k25)
      if chk(L2,R2,k26,0): nxt.append((L2,R2,w22,w23,w24,w25))
    eL=(eL+W_)&M_;eR=(eR+W_)&M_
  cr47=0
  for L,R,w22,w23,w24,w25 in nxt:
   W=[0]*10+list(BWL10[10:16])
   W[9]=(w25-s1(w23)-cw9)&M;W[8]=(w24-s1(w22)-RW17-s0(W[9]))&M;W[7]=(w23-cw7-s0(W[8]))&M
   W[6]=(w22-s1(RW20)-BWL10[15]-s0(W[7]))&M;W[5]=(RW21-cw5-s0(W[6]))&M;W[4]=(RW20-cw4-s0(W[5]))&M
   W[3]=(RW19-cw3-s0(W[4]))&M;W[2]=(RW18-cw2-s0(W[3]))&M;W[1]=(RW17-cw1-s0(W[2]))&M;W[0]=(RW16-cw0-W[9]-s0(W[1]))&M
   W=ex47(W)
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,RW21,w22,w23,w24,w25]: tbe+=1;continue
   okt=True
   for rs,te in((26,0),(27,B),(28,0),(29,0),(30,0)):
    L=stp(*L,W[rs],K47[rs]);R=stp(*R,W[rs],K47[rs])
    if not chk(L,R,K47[rs+1],te): okt=False;break
   if not okt: continue
   L=stp(*L,W[31],K47[31]);R=stp(*R,W[31],K47[31])
   if tuple((L[i]-R[i])&M for i in range(8))!=(0,0,0,0,0,0,0,B): continue
   L=stp(*L,W[32],K47[32]);R=stp(*R,(W[32]+B)&M,K47[32])
   if L!=R: continue
   for rq in range(33,47): L=stp(*L,W[rq],K47[rq]);R=stp(*R,W[rq],K47[rq])
   if L==R:
    cr47+=1;tr47+=1
    if d1a(W[32],B)==IMG32: tf32+=1
  cps.append(cr47/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return{"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r47_eq":tr47,"smc_f32_47r":tf32,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5047;NW=32;SW=1024;ND=NW*SW;cm17=cf32=cj=0
 bw=ex47(BWL10);RW16,RW17=bw[16],bw[17]
 a9,a8,a7,a6,e9,e8,e7,e6=(0x12345678,0x9abcdef0,0x2468ace0,0x13579bdf,0x55aa55aa,0xaa55aa55,0x31415926,0x27182818)
 t19=(a9-S0(a8)-((a8&a7)^(a8&a6)^(a7&a6)))&M;a5=(e9-t19)&M
 t18=(a8-S0(a7)-((a7&a6)^(a7&a5)^(a6&a5)))&M;a4=(e8-t18)&M
 t17=(a7-S0(a6)-((a6&a5)^(a6&a4)^(a5&a4)))&M;a3=(e7-t17)&M
 t16=(a6-S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&M;a2=(e6-t16)&M
 t15=(a5-S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M
 cr_base=(RW16-s1(BWL10[14])-((t19-S1(e8)-((e8&e7)^((~e8&M)&e6))-K47[9])-t15))&M
 tg=(a2,a3,a4,a5,a6,a7,a8,a9);t1c=(0,0,0,t15,t16,t17,t18,t19);k0,k1=K47[0],K47[1];k2_9=K47[2:10];bw10=BWL10[10:];M_=M;B_=B;IMG_=IMG32;d1a_=d1a;r8=range(8);r16=range(16,33)
 for _ in range(NW):
  b0=[]
  for _ in range(16): st,x=r32(st);b0.append(x)
  cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c47(IV,b0)
  ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M_)&cv6))+k0)&M_
  ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M_;ce0=(cv3+ct10)&M_;cr=(cr_base+cv6+k1)&M_
  ab0=cv0&cv1_;axb0=cv0^cv1_;exf0=cv4^cv5;W=[0]*33;W[10:16]=bw10
  for j in range(SW):
   w0p=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0p)&M_;e0=(ce0+w0p)&M_
   s0a=((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10))
   s1e=((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7))
   mja=ab0^(axb0&a0);che=cv5^(e0&exf0)
   r16v=(cr+s0a+mja+s1e+che-w0p)&7;er16=r16v==0;w1=(j^0x5a5a5a5a)&M_
   t1b=(cv6+s1e+che+k1+w1)&M_;sa=(t1b+s0a+mja)&M_;sb,sc,sd,se,sf,sg,sh=a0,cv0,cv1_,(cv2+t1b)&M_,e0,cv4,cv5;W[0]=w0p;W[1]=w1
   for r_i in r8:
    t1=t1c[r_i] if r_i>2 else (tg[r_i]-(((sa>>2)|(sa<<30))^((sa>>13)|(sa<<19))^((sa>>22)|(sa<<10)))-((sa&sb)^(sa&sc)^(sb&sc)))&M_
    W[r_i+2]=(t1-sh-(((se>>6)|(se<<26))^((se>>11)|(se<<21))^((se>>25)|(se<<7)))-(sg^(se&(sf^sg)))-k2_9[r_i])&M_;sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&M_,sc,sb,sa,tg[r_i]
   for t in r16:
    x2=W[t-2];x15=W[t-15]
    W[t]=((((x2>>17)|(x2<<15))^((x2>>19)|(x2<<13))^(x2>>10))+W[t-7]+(((x15>>7)|(x15<<25))^((x15>>18)|(x15<<14))^(x15>>3))+W[t-16])&M_
   e1=int(er16 and ((W[17]^RW17)&3)==0);e2=int(d1a_(W[32],B_)==IMG_);cm17+=e1;cf32+=e2
   if e1 and e2: cj+=1
 b0=[]
 for _ in range(16): st,x=r32(st);b0.append(x)
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c47(IV,b0);st,t16=r32(st);t16&=0xFFFF;t12=t16&0xFFF
 ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M_)&cv6))+k0)&M_
 ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M_;ce0=(cv3+ct10)&M_;cr=(cr_base+cv6+k1)&M_
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();s24a=s24.add;h16=h12=0
 for j in range(65536):
  w0p=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0p)&M_;e0=(ce0+w0p)&M_
  v=(cr+(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))+(ab^(axb&a0))+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+(cv5^(e0&exf))-w0p)&0xFFFFFF
  s24a(v&0xFFFFFF);h16+=(v&0xFFFF)==t16;h12+=(v&0xFFF)==t12
 c24=65536-len(s24)
 return{"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_m17_cnt":cm17,"h2_f32_cnt":cf32,"h2_joint_cnt":cj,"h2_exp_prod":round((cm17*cf32)/float(ND),2),"h2_cp99_rat_lo":round(_cp99_lo(cj,ND)*256.0,4),"complete":int(ND>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sg_ref=_sg(RCA,RCE);to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode()).digest()[:8],"little")
  if tid==0: obs=rsmc(st);obs.update(rh12(st))
  else:
   u=[]
   for _ in range(6): st,x=r32(st);u.append(x)
   bL,bR=mk_s22(u);st,km=r32(st);w23=None;sL=sR=None
   if (tid&31)==0:
    for off in range(64):
     m=(km+off)&63;w22=RW22
     for kb in range(6):
      if (m>>kb)&1: w22^=K6B[kb]
     sL=stp(*bL,w22,K47[22]);sR=stp(*bR,(w22+DW22)&M,K47[22])
     t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K47[23])&M
     sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
     if sg[0][0][0]>0:
      st,w23=sw23(st,sg)
      if w23 is not None: break
   else:
    sL=stp(*bL,RW22,K47[22]);sR=stp(*bR,(RW22+DW22)&M,K47[22]);st,w23=sw23(st,sg_ref)
   st,w24=r32(st)
   L=stp(*stp(*sL,w23,K47[23]),w24,K47[24]);R=stp(*stp(*sR,(w23+B)&M,K47[23]),w24,K47[24])
   ok24=int(((L[0]-R[0])&M)==B and L[4]==R[4]);obs={"r24_det_ok":ok24,"complete":ok24}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_v4_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
