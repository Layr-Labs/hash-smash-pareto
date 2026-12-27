import bisect,hashlib,json,math,struct,sys,time
M=(1<<32)-1;N=(1<<64)-1;B=0x80000000;IMG22=0xffe03000;IMG31=0x001fb000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0b4d133c;RCE=0x8aa5001a;RW22=0x970f0408;RW21=0x514a38ad;DW21=0xeeffe000
CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000;MA21=0x22140240;A121=0x02000040;A221=0x20140200
ME22=0x00082200;E122=0x00000200;E222=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
K6B=((1<<2)|(1<<21)|(1<<30),(1<<4)|(1<<23),1<<7,1<<10,1<<12,1<<16)
BWL10=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805)
COH=tuple(int.from_bytes(bytes.fromhex(h),"big") for h in("202612274630c001","202612274630c102","202612274630c203"))
SM_C0=int.from_bytes(bytes.fromhex("9e3779b97f4a7c15"),"big")
SM_C1=int.from_bytes(bytes.fromhex("bf58476d1ce4e5b9"),"big")
SM_C2=int.from_bytes(bytes.fromhex("94d049bb133111eb"),"big")
COH_M=int.from_bytes(bytes.fromhex("d1b54a32d192ed03"),"big")
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 M_=M
 t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k+w)&M_
 t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&(b|c))|(b&c)))&M_
 return((t1+t2)&M_,a,b,c,(d+t1)&M_,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R;M_=M
 lt1=(lh+(((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))+(lg^(le&(lf^lg)))+kc)&M_
 rt1=(rh+(((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))+(rg^(re&(rf^rg)))+kc)&M_
 return ((ld+lt1-rd-rt1)&M_)==te and ((lt1+(((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))+((la&(lb|lc))|(lb&lc)))&M_)==((rt1+(((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))+((ra&(rb|rc))|(rb&rc)))&M_)
def ex46(m):
 W=list(m);M_=M
 for t in range(16,46):
  x=W[t-2];y=W[t-15]
  W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&M_)
 return W
def c46(cv,blk):
 W=ex46(blk);s=cv
 for r in range(46): s=stp(*s,W[r],K46[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):
 st=(st+SM_C0)&N;z=((st^(st>>30))*SM_C1)&N;z=((z^(z>>27))*SM_C2)&N;return st,z^(z>>31)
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
def sw22(st,sgc):
 c0,c1,c2,c3=sgc;br=bisect.bisect_right
 if c0[0][0]==0: return st,None
 for _ in range(2048):
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B)==((0-DW21)&M) and d1a(w,B)==IMG22: return st,w
 return st,None
def mk_s21(u):
 A22=(RCA+RW22)&M;E22=(RCE+RW22)&M
 A21=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA21&M);gb=u[2]&(~(ME22|CM2)&M);hb=u[3]&(~ME21&M);ER19=u[4]|CM4
 def bk1(s,w,r):
  t1=(s[0]-S0(s[1])-((s[1]&s[2])^(s[1]&s[3])^(s[2]&s[3])))&M;d=(s[4]-t1)&M
  return(s[1],s[2],s[3],d,s[5],s[6],s[7],(t1-S1(s[5])-((s[5]&s[6])^((~s[5]&M)&s[7]))-K46[r]-w)&M)
 return bk1(bk1((A22,A21,db|A121,u[5],E22,gb|E122|CV2,hb|ME21,(ER19+DE20)&M),RW22,22),RW21,21),bk1(bk1((A22,A21,db|A221,u[5]^B,E22,gb|E222|CV2,hb,ER19),(RW22+B)&M,22),(RW21+DW21)&M,21)
def _cp99_lo(k,n):
 if k<=0: return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1.0-p);sm=sum(math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq) for i in range(k))
  if 1.0-sm<0.01: lo=p
  else: hi=p
 return lo
def rsmc(s64):
 st=s64^int.from_bytes(b"SMC465OR","big");N0=4096;BF1=32768;TW=float(N0*BF1)
 bw=ex46(BWL10);RW16,RW17,RW18,RW19,RW20=bw[16:21]
 cw9=(RW18+s0(BWL10[10]))&M;cw6=(s1(RW20)+BWL10[15])&M;cw5=(s1(RW19)+BWL10[14])&M;cw4=(s1(RW18)+BWL10[13])&M
 cw3=(s1(RW17)+BWL10[12])&M;cw2=(s1(RW16)+BWL10[11])&M;cw1=(s1(BWL10[15])+BWL10[10])&M;cw0=s1(BWL10[14])
 k23,k24,k25=K46[23],K46[24],K46[25];WEYL=2654435769;TE24=32505920;cps=[];tb0=tbe=tr46=tf31=rok=0
 for ci in range(4):
  cs=COH[0]^(((ci+1)*COH_M)&N);u=[]
  for _ in range(6): cs,z=r64(cs);u.append(z&M)
  bL,bR=mk_s21(u);s22a=[];sga=[]
  for w21 in(RW21,RW21^K6B[0],RW21^K6B[1]):
   sL=stp(*bL,w21,K46[21]);sR=stp(*bR,(w21+DW21)&M,K46[21])
   t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K46[22])&M
   sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
   if sg[0][0][0]>0:
    st,wt=sw22(st,sg)
    if wt is not None: s22a.append((w21,sL,sR));sga.append(sg)
   if len(s22a)==2: break
  if s22a and all((x[1][0]&CXA)==CXA for x in s22a): rok+=1
  cur=[];ns=len(s22a)
  for idx in range(N0):
   mi=idx%ns;w21,sL,sR=s22a[mi];st,w22=sw22(st,sga[mi])
   if w22 is None: continue
   st,w23=r32(st)
   L=stp(*stp(*sL,w22,K46[22]),w23,k23);R=stp(*stp(*sR,(w22+B)&M,K46[22]),w23,k23)
   if ((L[0]-R[0])&M)!=B or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k24,TE24): cur.append((L,R,w21,w22,w23))
  nxt=[]
  for L,R,w21,w22,w23 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
   ceL=(ld+lh+S1(le)+((le&lf)^((~le&M)&lg))+k24)&M;ceR=(rd+rh+S1(re)+((re&rf)^((~re&M)&rg))+k24)&M
   dc=(lc+lg-rc-rg)&M;xefL=le^lf;xefR=re^rf;st,w0=r32(st);eL=(ceL+w0)&M;eR=(ceR+w0)&M
   for _ in range(BF1):
    if ((dc+((eL>>6)^(eL>>11)^(eL>>25))+(lf^(eL&xefL))-((eR>>6)^(eR>>11)^(eR>>25))-(rf^(eR&xefR)))&127)==0:
     if ((dc+S1(eL)+(lf^(eL&xefL))-S1(eR)-(rf^(eR&xefR)))&M)==0:
      w24=(eL-ceL)&M;L2=stp(*L,w24,k24);R2=stp(*R,w24,k24)
      if chk(L2,R2,k25,0): nxt.append((L2,R2,w21,w22,w23,w24))
    eL=(eL+WEYL)&M;eR=(eR+WEYL)&M
  cr46=0
  for L,R,w21,w22,w23,w24 in nxt:
   st,w25=r32(st);W=[0]*10+list(BWL10[10:16])
   W[9]=(w25-s1(w23)-cw9)&M;W[8]=(w24-s1(w22)-RW17-s0(W[9]))&M;W[7]=(w23-s1(w21)-RW16-s0(W[8]))&M
   W[6]=(w22-cw6-s0(W[7]))&M;W[5]=(w21-cw5-s0(W[6]))&M;W[4]=(RW20-cw4-s0(W[5]))&M
   W[3]=(RW19-cw3-s0(W[4]))&M;W[2]=(RW18-cw2-s0(W[3]))&M;W[1]=(RW17-cw1-s0(W[2]))&M;W[0]=(RW16-cw0-W[9]-s0(W[1]))&M
   W=ex46(W)
   if W[16:26]!=[RW16,RW17,RW18,RW19,RW20,w21,w22,w23,w24,w25]: tbe+=1;continue
   okt=True
   for rs,te in((25,0),(26,B),(27,0),(28,0),(29,0)):
    L=stp(*L,W[rs],K46[rs]);R=stp(*R,W[rs],K46[rs])
    if not chk(L,R,K46[rs+1],te): okt=False;break
   if not okt: continue
   L=stp(*L,W[30],K46[30]);R=stp(*R,W[30],K46[30])
   if tuple((L[i]-R[i])&M for i in range(8))!=(0,0,0,0,0,0,0,B): continue
   L=stp(*L,W[31],K46[31]);R=stp(*R,(W[31]+B)&M,K46[31])
   if L!=R: continue
   for rq in range(32,46): L=stp(*L,W[rq],K46[rq]);R=stp(*R,W[rq],K46[rq])
   if L==R:
    cr46+=1;tr46+=1
    if d1a(W[31],B)==IMG31: tf31+=1
  cps.append(cr46/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return{"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r46_eq":tr46,"smc_f31_46r":tf31,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^int.from_bytes(b"H1H2EMPG","big");NW=24;SW=1024;ND=NW*SW;cm17=cf31=cj=0
 bw=ex46(BWL10);RW16,RW17=bw[16],bw[17]
 a9,a8,a7,a6,e9,e8,e7,e6=struct.unpack(">8I",hashlib.sha256(b"r46_v5_h12_s10").digest())
 t19=(a9-S0(a8)-((a8&a7)^(a8&a6)^(a7&a6)))&M;a5=(e9-t19)&M
 t18=(a8-S0(a7)-((a7&a6)^(a7&a5)^(a6&a5)))&M;a4=(e8-t18)&M
 t17=(a7-S0(a6)-((a6&a5)^(a6&a4)^(a5&a4)))&M;a3=(e7-t17)&M
 t16=(a6-S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&M;a2=(e6-t16)&M
 t15=(a5-S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M
 cr_base=(RW16-s1(BWL10[14])-((t19-S1(e8)-((e8&e7)^((~e8&M)&e6))-K46[9])-t15))&M
 tg=(a2,a3,a4,a5,a6,a7,a8,a9);k0,k1=K46[0],K46[1];k2_9=K46[2:10];bw10=BWL10[10:]
 for _ in range(NW):
  b0=[]
  for _ in range(16): st,x=r32(st);b0.append(x)
  cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c46(IV,b0)
  ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M)&cv6))+k0)&M
  ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M;ce0=(cv3+ct10)&M;cr=(cr_base+cv6+k1)&M
  ab0=cv0&cv1_;axb0=cv0^cv1_;exf0=cv4^cv5;W=[0]*32;W[10:16]=bw10
  for j in range(SW):
   w0p=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
   s0a=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&M
   s1e=(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&M
   mja=ab0^(axb0&a0);che=cv5^(e0&exf0)
   r16=(cr+s0a+mja+s1e+che-w0p)&M;er16=(r16&7)==0;w1=(j^1515870810)&M
   t1b=(cv6+s1e+che+k1+w1)&M;sa=(t1b+s0a+mja)&M;sb,sc,sd,se,sf,sg,sh=a0,cv0,cv1_,(cv2+t1b)&M,e0,cv4,cv5;W[0]=w0p;W[1]=w1
   for r_i in range(8):
    t1=(tg[r_i]-(((sa>>2)|(sa<<30))^((sa>>13)|(sa<<19))^((sa>>22)|(sa<<10)))-((sa&(sb|sc))|(sb&sc)))&M
    W[r_i+2]=(t1-sh-(((se>>6)|(se<<26))^((se>>11)|(se<<21))^((se>>25)|(se<<7)))-(sg^(se&(sf^sg)))-k2_9[r_i])&M;sh,sg,sf,se,sd,sc,sb,sa=sg,sf,se,(sd+t1)&M,sc,sb,sa,tg[r_i]
   for t in range(16,32):
    x=W[t-2];y=W[t-15]
    W[t]=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&M
   e1=int(er16 and ((W[17]^RW17)&3)==0);w31=W[31];w31b=(w31+B)&M
   e2=int((((((w31b>>17)|(w31b<<15))^((w31b>>19)|(w31b<<13))^(w31b>>10))-(((w31>>17)|(w31<<15))^((w31>>19)|(w31<<13))^(w31>>10)))&M)==IMG31);cm17+=e1;cf31+=e2
   if e1 and e2: cj+=1
 b0=[]
 for _ in range(16): st,x=r32(st);b0.append(x)
 cv0,cv1_,cv2,cv3,cv4,cv5,cv6,cv7=c46(IV,b0);st,t16=r32(st);t16&=65535;t12=t16&4095
 ct10=(cv7+S1(cv4)+((cv4&cv5)^((~cv4&M)&cv6))+k0)&M
 ca0=(ct10+S0(cv0)+((cv0&cv1_)^(cv0&cv2)^(cv1_&cv2)))&M;ce0=(cv3+ct10)&M;cr=(cr_base+cv6+k1)&M
 ab=cv0&cv1_;axb=cv0^cv1_;exf=cv4^cv5;s24=set();c24=h16=h12=0
 for j in range(32768):
  w0p=((j&63)<<26)|((j>>6)<<16);a0=(ca0+w0p)&M;e0=(ce0+w0p)&M
  v=(cr+S0(a0)+(ab^(axb&a0))+S1(e0)+(cv5^(e0&exf))-w0p)&M
  v24=v&16777215;h16+=(v&65535)==t16;h12+=(v&4095)==t12
  if v24 in s24: c24+=1
  else: s24.add(v24)
 return{"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_m17_cnt":cm17,"h2_f31_cnt":cf31,"h2_joint_cnt":cj,"h2_exp_prod":round((cm17*cf31)/float(ND),2),"h2_cp99_rat_lo":round(_cp99_lo(cj,ND)*256.0,4),"complete":int(ND>0)}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());sg_ref=_sg(RCA,RCE);to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode()).digest()[:8],"little")
  if tid==0: obs=rsmc(st);obs.update(rh12(st))
  else:
   u=[]
   for _ in range(6): st,x=r32(st);u.append(x)
   bL,bR=mk_s21(u);st,km=r32(st);w22=None;sL=sR=None
   if (tid&7)==0:
    for off in range(64):
     m=(km+off)&63;w21=RW21
     for kb in range(6):
      if (m>>kb)&1: w21^=K6B[kb]
     sL=stp(*bL,w21,K46[21]);sR=stp(*bR,(w21+DW21)&M,K46[21])
     t1=(sL[7]+S1(sL[4])+((sL[4]&sL[5])^((~sL[4]&M)&sL[6]))+K46[22])&M
     sg=_sg((t1+S0(sL[0])+((sL[0]&sL[1])^(sL[0]&sL[2])^(sL[1]&sL[2])))&M,(sL[3]+t1)&M)
     if sg[0][0][0]>0:
      st,w22=sw22(st,sg)
      if w22 is not None: break
   else:
    sL=stp(*bL,RW21,K46[21]);sR=stp(*bR,(RW21+DW21)&M,K46[21]);st,w22=sw22(st,sg_ref)
   st,w23=r32(st)
   L=stp(*stp(*sL,w22,K46[22]),w23,K46[23]);R=stp(*stp(*sR,(w22+B)&M,K46[22]),w23,K46[23])
   ok23=int(((L[0]-R[0])&M)==B and L[4]==R[4]);obs={"r23_det_ok":ok23,"complete":ok23}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v5_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
