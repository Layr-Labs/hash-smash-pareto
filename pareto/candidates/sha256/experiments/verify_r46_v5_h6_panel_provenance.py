import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M=(1<<32)-1;N=(1<<64)-1;B=0x80000000;EID=b"r46-p10-v5-h6-panel-provenance"
RCA_ARCH=0x0b4d133c;RCE_ARCH=0x8aa5001a
RCA=0x356eb372;RCE=0x1c37953a;RW22=0x89104000;RW21=0x514a38ad;CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000
MA21=0x22140240;A121=0x02000040;A221=0x20140200;ME22=0x00082200;E122=0x00000200;E222=0x00082000;ME21=0x20040200;DE20=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
DW21=0xeeffe000;DW20=0x09fe0000;DW19=0x812c3e80;DW18=0xe15e20c6;DW10=0x64175964;IMG22=0xffe03000
RW20B=0x0103a504;RW19=0x30f8f143;RW18=0x640c4819
DEN=34359738368.0;SG_REF=190464.0;K32_H=6413633.0;K32_D=4294967296.0
R46_G_WIN=3751808860959942475097954929
LAM_LCB=2.240000
EXP_PANEL_SHA="b5c65a19396abfc5cbf3b430e75cf86ce592acbad5681a5ac64921725c1560ec"
PANEL_B64="eNodVHtMlWUcfmoi53zX9/vgECunmFas1XLfnXJp6oqVKSnhUcFOXPQgcDhc5XKIA6iBlZGQIZsN04gpKSnmZc3ooiOtPJYWGk3SVmauzKlRudbv65933769+73P77nhDQP53q4CEy8LI0MOysRgp4MINzRFxxpxZqZJf8Zu0KnOPGsig2fHddTIXft0hNRot4ZqMThoYVVcSq+FJjElaCKq+hUdpVIsZiKXLTuhIyd+bIeB+qQJhzWsTZqTo8MvjJcayOPCs2ysFJdmG+jwDeYZKJCXcAbqhMABDSGxfUxHsTdlp4ZGPj9HwyrJU2uiUAhvt1CjjhDyl3ysyUKQRQYNhLmPD9kolO78zEC1EqYXK/iDRx3UStK3Otap+NVCVEx918Qq4bssDWVs2K9hjeRcpDvC/i90tErBShurPJXbdJT72v9xEBTnx1sIxW/bqaOAr/EaaBCPT3NQL/ZsMVCUMDKXkPiSp6TRRpf8DgpFdsJEWOpdoKGS4RcLJXKybmGFJz2DWGJYSm/x1/wmGrjRr4k95XAVzVT6zljoYH1vaQjI1zWXgZS3DRSySbaF0oTAKRObJf+fhMGTfZeJAvHkeQMrpL5vTFTJgaCFYtb1uYVyefIGC7VKIM5Go+r5ySDVsjstVHKtJx0UCKenmyhVxy84aEiKpqTh9YRYM+GXUze4251ZqBMnY+tdxVM7DYTkDotYVeYxHSX8pYdJcV93DmFjyb/pyONTS0w0KX03NAQT1w/SvuqFAybqlLUlBiIsusNEY1L2ezqC0pHNNkLCRlcR4cePLFRznGigRDL+1VHPsTMGKnlhl4Fc/tFa907XTQtZceO1hDzhILMR9qQ+YaBcvH6fRmhXnyPmhQ+3kiukoGpjucICpGbCB1M1hMVbpEtE3P0Q8eNBJ7kl/tBZUpnPuEpacOnkmVzB76PJLLlXp5PFyP/ipq9IcWEgZGCJmNiroV5a2+rQn8l/0GQuyDlYyaWqxLYy+x1C61kwl9wrz1io4UX10DM6KTuwhXzFz95jYqV3oEZHkThSbxIPs/bSK8qkTRpNyBomhN5+QpjNj+43sFrGNGKMeeQ0VPE1r2n0Z9L3OqqE69dpX3WEUtYh4zGX7b6QiQoldlpHtXxlk41cOWOdiXKeEZ4CxXPZoYy0F5L68gzmOjyYRZuK+44Sw3Lfs25a7//LRlvi+QGNVFu22Eal3FplIUca2KahRJxvGOTMT0ddhF3tBqrir053kDkx+WcL9Ykz6wyUKsPksRrFidnI88RGaSYfbCBF+PlLXdcNkYLlwtRzOp5idRdMLPUq7W6HjN+TRtpFdlN+hQBLowzO+53SLQ9Ruut8M445/+eCnCYfm0fJlRsnEDPqopM6GoWb5bSvwipJBXH4BR1tSaOkyDJhtUx6eUae1Fy2p9r07vztbgoeJH4aFIdeL1aD02xUiX2UptXiGPVGnRSVTRR5ymRSUI4RA+VSiOaXs8hWHSuFq9c0ut96N/lNTt/nei9Ge5VJ/SUOAszTqVFL3DziYI1v+DkLRSz6SBryfWHRRrW06E1SQXBGDDzvSZlro24iR/1W7PNLdLL0J2wUC1eeprzLKDOxnGs/7SAved0pYl7oW0uNwZL7LXp3rNVADVe51UD0js4fyIfqK4aGXG78fRsVE/fuoRYV7m0hx3oO/m2hWfbPsZHPHe8nnhPSB92GfLzfQEvCrW4Hy8XMLx1UyOOU4hrxVrOb0MT9GlrEHsdGC7s6lRrJu/kgMcynZJtYwV0kldep/jHXUT31pIg6nEmNzSp6SClhF+W0iWWkmyjxTn9VQ7MSjnM9GU0xEWKXWqh7lYhCzKitn+jkw0v11MxCzwMW4YncblBLjzWRw8UIObZZHU1KQ3PC7B4H69XujRqKvBN6NGqnocU68vlAm4U2xX9Zx4q4rttscuw4ZbOKH89yqPn9AfqWh6hpq5X/AGra6/o="
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199)
K46=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=tuple(int.from_bytes(bytes.fromhex(h),"big") for h in("202612274630c001","202612274630c102","202612274630c203"))
SM_C0=int.from_bytes(bytes.fromhex("9e3779b97f4a7c15"),"big")
SM_C1=int.from_bytes(bytes.fromhex("bf58476d1ce4e5b9"),"big")
SM_C2=int.from_bytes(bytes.fromhex("94d049bb133111eb"),"big")
COH_M=int.from_bytes(bytes.fromhex("d1b54a32d192ed03"),"big")
BWL10=(3488272261,2724883710,201956891,2204038900,2548000942,3687401977,3385526406,3908437894,1320500094,3958479109,1647917,3239425571,2105729973,31187363,4178565230,2917814805)
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M;s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M;S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def ex46(m):
 W=list(m);M_=M
 for t in range(16,46):
  x=W[t-2];y=W[t-15]
  W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&M_)
 return W
def stp(a,b,c,d,e,f,g,h,w,k):
 M_=M
 t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k+w)&M_
 t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&(b|c))|(b&c)))&M_
 return((t1+t2)&M_,a,b,c,(d+t1)&M_,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+S1(le)+CH(le,lf,lg)+k)&M;rt1=(rh+S1(re)+CH(re,rf,rg)+k)&M
 return ((ld+lt1-rd-rt1)&M)==te and ((lt1+S0(la)+MAJ(la,lb,lc))&M)==((rt1+S0(ra)+MAJ(ra,rb,rc))&M)
def r64(st): st=(st+SM_C0)&N;z=((st^(st>>30))*SM_C1)&N;z=((z^(z>>27))*SM_C2)&N;return st,z^(z>>31)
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
SGC_ARCH=_sg(RCA_ARCH,RCE_ARCH);SGC_RT=_sg(RCA,RCE)
def sw22(st,sgc):
 c0,c1,c2,c3=sgc;br=bisect.bisect_right;M_=M;N_=N;B_=B;C0=SM_C0;C1=SM_C1;C2=SM_C2;T0=(0-DW21)&M_;T1=IMG22
 while True:
  st=(st+C0)&N_;z=((st^(st>>30))*C1)&N_;z=((z^(z>>27))*C2)&N_;r0=z^(z>>31)
  st=(st+C0)&N_;z=((st^(st>>30))*C1)&N_;z=((z^(z>>27))*C2)&N_;r1=z^(z>>31)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M_)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M_)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  wb=(w+B_)&M_
  if (((((wb>>7)|(wb<<25))^((wb>>18)|(wb<<14))^(wb>>3))-(((w>>7)|(w<<25))^((w>>18)|(w<<14))^(w>>3)))&M_)==T0:
   if (((((wb>>17)|(wb<<15))^((wb>>19)|(wb<<13))^(wb>>10))-(((w>>17)|(w<<15))^((w>>19)|(w<<13))^(w>>10)))&M_)==T1: return st,w
def bcu(u,ca=RCA,ce=RCE):
 A21=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA21&M);gb=u[2]&(~(ME22|CM2)&M);hb=u[3]&(~ME21&M);e4=u[4]|CM4
 return(ca,A21,db|A121,u[5],ce,gb|E122|CV2,hb|ME21,(e4+DE20)&M),(ca,A21,db|A221,u[5]^B,ce,gb|E222|CV2,hb,e4)
def bc(ci):
 st=COH[ci//96]^(((ci+1)*COH_M)&N);u=[]
 for _ in range(6): st,z=r64(st);u.append(z&M)
 return bcu(u,RCA_ARCH,RCE_ARCH)
def eq19_lo4(u):
 A22=(RCA+RW22)&M;E22=(RCE+RW22)&M;bL,bR=bcu(u)
 L=(A22,bL[1],bL[2],bL[3],E22,bL[5],bL[6],bL[7]);R=(A22,bR[1],bR[2],bR[3],E22,bR[5],bR[6],bR[7])
 def bk(s,w,r):
  t1=(s[0]-S0(s[1])-MAJ(s[1],s[2],s[3]))&M;d=(s[4]-t1)&M;h=(t1-S1(s[5])-CH(s[5],s[6],s[7])-K46[r]-w)&M
  return(s[1],s[2],s[3],d,s[5],s[6],s[7],h),t1
 for r,wl,dw in((22,RW22,B),(21,RW21,DW21),(20,RW20B,DW20),(19,RW19,DW19),(18,RW18,DW18)):
  L,_=bk(L,wl,r);R,_=bk(R,(wl+dw)&M,r)
 for r in(17,16,15):
  L,_=bk(L,0,r);R,_=bk(R,0,r)
 _,T14L=bk(L,0,14);_,T14R=bk(R,0,14)
 return((R[4]-T14R)-(L[4]-T14L)-DW10)&15
def sel_rt(sb,ti,slot):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v4"+struct.pack(">QI",ti,slot)).digest()[:8],"big")
 for idx in range(64):
  u=[]
  for _ in range(6): st,z=r64(st);u.append(z&M)
  if eq19_lo4(u)==0: return idx+1,0,bcu(u)
 return 64,1,None
def inv_w(bw,w22,w23,w24,w25):
 W=[0]*10+list(BWL10[10:16]);R16,R17,R18,R19,R20=bw[16:21]
 W[9]=(w25-s1(w23)-R18-s0(W[10]))&M;W[8]=(w24-s1(w22)-R17-s0(W[9]))&M;W[7]=(w23-s1(RW21)-R16-s0(W[8]))&M
 W[6]=(w22-s1(R20)-W[15]-s0(W[7]))&M;W[5]=(RW21-s1(R19)-W[14]-s0(W[6]))&M;W[4]=(R20-s1(R18)-W[13]-s0(W[5]))&M
 W[3]=(R19-s1(R17)-W[12]-s0(W[4]))&M;W[2]=(R18-s1(R16)-W[11]-s0(W[3]))&M;W[1]=(R17-s1(W[15])-W[10]-s0(W[2]))&M;W[0]=(R16-s1(W[14])-W[9]-s0(W[1]))&M
 W=ex46(W)
 return W,int(W[16:26]!=[R16,R17,R18,R19,R20,RW21,w22,w23,w24,w25])
def eval_arm(bL,bR,sb,ti,slot,bw,sgc):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v4"+struct.pack(">QI",ti,slot)+ck).digest()[:8],"big")
 e8=t8=be=0;TE24=32505920
 for _ in range(8):
  st,w22=sw22(st,sgc);st,z1=r64(st);st,z2=r64(st);W,err=inv_w(bw,w22,z1&M,(z1>>32)&M,z2&M)
  if err: be+=1;continue
  L=((bL[0]+w22)&M,bL[1],bL[2],bL[3],(bL[4]+w22)&M,bL[5],bL[6],bL[7])
  R=((bR[0]+w22)&M,bR[1],bR[2],bR[3],(bR[4]+w22)&M,bR[5],bR[6],bR[7])
  for r in range(23,46):
   L=stp(*L,W[r],K46[r]);R=stp(*R,(W[r]+B)&M if r==31 else W[r],K46[r])
   if r==24 and (((L[4]-R[4]-TE24)&255)==0): t8+=1
  if ((L[0]^R[0])&255)==0: e8+=1
 return e8,t8,be
def live_p(bL,bR,st,n0,bf1,bw):
 cur=[];k23,k24,k25=K46[23],K46[24],K46[25];WEYL=2654435769;TE24=32505920
 for _ in range(n0):
  st,w22=sw22(st,SGC_ARCH);st,z=r64(st);w23=z&M
  L2=stp((bL[0]+w22)&M,bL[1],bL[2],bL[3],(bL[4]+w22)&M,bL[5],bL[6],bL[7],w23,k23)
  R2=stp((bR[0]+w22)&M,bR[1],bR[2],bR[3],(bR[4]+w22)&M,bR[5],bR[6],bR[7],w23,k23)
  if chk(L2,R2,k24,TE24): cur.append((L2,R2,w22,w23))
 nxt=[]
 for L2,R2,w22,w23 in cur:
  la,lb,lc,ld,le,lf,lg,lh=L2;ra,rb,rc,rd,re,rf,rg,rh=R2
  ceL=(ld+lh+S1(le)+CH(le,lf,lg)+k24)&M;ceR=(rd+rh+S1(re)+CH(re,rf,rg)+k24)&M
  dc=(lc+lg-rc-rg)&M;xL=le^lf;xR=re^rf;st,z=r64(st);eL=(ceL+(z&M))&M;eR=(ceR+(z&M))&M
  for _ in range(bf1):
   if ((dc+((eL>>6)^(eL>>11)^(eL>>25))+(lf^(eL&xL))-((eR>>6)^(eR>>11)^(eR>>25))-(rf^(eR&xR)))&127)==0:
    if ((dc+S1(eL)+(lf^(eL&xL))-S1(eR)-(rf^(eR&xR)))&M)==0:
     w24=(eL-ceL)&M;L3=stp(*L2,w24,k24);R3=stp(*R2,w24,k24)
     if chk(L3,R3,k25,0): nxt.append((L3,R3,w22,w23,w24))
   eL=(eL+WEYL)&M;eR=(eR+WEYL)&M
 hits=berr=0
 for L3,R3,w22,w23,w24 in nxt:
  st,z=r64(st);W,err=inv_w(bw,w22,w23,w24,z&M)
  if err: berr+=1;continue
  ok=True
  for rs,te in((25,0),(26,B),(27,0),(28,0),(29,0)):
   L3=stp(*L3,W[rs],K46[rs]);R3=stp(*R3,W[rs],K46[rs])
   if not chk(L3,R3,K46[rs+1],te): ok=False;break
  if not ok: continue
  L3=stp(*stp(*L3,W[30],K46[30]),W[31],K46[31]);R3=stp(*stp(*R3,W[30],K46[30]),(W[31]+B)&M,K46[31])
  for rq in range(32,46): L3=stp(*L3,W[rq],K46[rq]);R3=stp(*R3,W[rq],K46[rq])
  if L3==R3: hits+=1
 return st,hits,berr,hits/float(n0*bf1)
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IBB",raw,6*i) for i in range(288)]
 fac=float(R46_G_WIN)*(2.0**122)*(K32_H/K32_D)*(SG_REF*0.125)/(2.0**192)
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr46=tf31=0
 for ci,(sg64,r46,f31) in enumerate(prows):
  coh=ci//96;prod=(sg64/SG_REF)*(r46/DEN);gi=1.0-math.exp(-fac*prod);tr46+=r46;tf31+=f31
  cl.append(json.dumps({"core":ci,"cohort":coh,"sum_sg_64":sg64,"fl_r46":r46,"fl_f31":f31,"prod_i":round(prod,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(prod));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5;pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0;peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf31/float(tr46),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f31r=eval_panel();bw=ex46(BWL10);out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^int.from_bytes(b"H6R463AN","big")
   sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel: bL,bR=bc(ci);st,hts,ber,ph=live_p(bL,bR,st,1024,73728,bw);rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f31_given_46r":f31r,"live_cores":len(sel),"live_r46_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/len(sel),6),"complete":int(len(sel)==6)}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=a_col=0;aids=[]
   for sl in(0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v4"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids: a_col+=1
    aids.append(aid);bLa,bRa=bc(aid)
    a1,a2,a3=eval_arm(bLa,bRa,sb,ti,sl,bw,SGC_ARCH);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=sel_rt(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:
     r1,r2,r3=eval_arm(cR[0],cR[1],sb,ti,2+sl,bw,SGC_RT);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":int(dA==16)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r46_v5_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
