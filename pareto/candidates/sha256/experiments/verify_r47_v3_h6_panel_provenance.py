import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M=0xFFFFFFFF;N=0xFFFFFFFFFFFFFFFF;B=0x80000000;EID=b"r47-p10-v3-h6-panel-provenance"
RCA=0x0b4d133c;RCE=0x8aa5001a;RW23=0x970f0408;RW22=0x514030ae;CXA=0xa2140240;CME=0x200c2000;CVE=0x20040000
MA22=0x22140240;A122=0x02000040;A222=0x20140200;ME23=0x00082200;E123=0x00000200;E223=0x00082000;ME22=0x20040200;DE21=0x7ffffe00
CM0=0x58a91495;CV0=0x50081084;CM2=0x50a11494;CV2=0x40001084;CM4=0x40000200
DW22=0xeeffe000;DW21=0x09fe0000;DW20=0x7ed3be80;DW19=0x003c0000;DW18=0xffd7b80f;DW10=0x219f5b4a;IMG23=0xffe03000
RW21B=0x0fa2c028;RW20B=0x26e04e14;RW19B=0x14000780;RW18=0x88d1e6d1
DEN=34359738368.0;SG_REF=190464.0;K497_H=36008512.0;K497_D=4294967296.0
R47_G_WIN=1942369599141973134905860180268634
LAM_LCB=24.000000
EXP_PANEL_SHA="b810d36a850100fa205e65339a467456ded71b80cb016ff74a2415702da5dedd"
PANEL_B64="eNoVlGtsFGUYhU+8pLsz881lt4VqjFYtpjGgdWa+2WkkcYOK1aCAFyyCuLUXFkph2y5lWnpTDG7A1KoIqzFSlctKvDRalBgljTakRk2qIlZBsiZFqyGmKDE1+sMzfzabzbfv5ZznvFXSRbu15CsHGXW6y0OzuOo2F9uUkTddbIgufs1FrxEs5WcsGLfRJNqvdZGNT/7joEOvvMXF1lj6XomMlu1MYIOoHZRoVM5ccNCoVRyXaDJnf/CxURRLfGxScze7aFa/Xe6iU69akkC/Pnope5kLDBfd1lUfedgqglKJzXrpyzaenpf/UnKGTJuLzdqDPzp8Odwq0W/s+cJh31X3SbSpd6QTaFGLP7pIi8u+tNFQEjntYqM6dsJBNvrfWs6sNF6Q6DOTvS7nr32TmxoFlb3iz3Tb2GTl/5BYHzvZxI2UkUYb/WblDxKd6sDpBJ4qK/4r8bhV/mqC9T/+3EODOva7j1bxxSMOukX5CxI7RDbgVNrUVh+bRbVqo1urfN1FzsoP2tShen4N+sSfVLhNS3/uIqPXUbc2dfAzO9TWk6wW7JTonX/+HepTcuAPGx3meKvNjt9EOJuROuIgF0+bCQzGIteHW/y3zEOHcA96GJhX/DTBN6Vv8H10oozKGGYb1dZSqySy+sAS9ipNXcf59QNNkrrVqT6eNEZqJXpis0d9NOrD9eE8w2USXaWnHBvrtekXqad25nYH7bHZBz10iap5EvXG3M/sop5d5KJDHTzl4jGz/AMbGyNzUxId8eIxyX8NH5JoN3J7fDQbVVQviFeXkKXS1AUfu8zi3TV4TK2cdbHduDLjoEvbdEPoVGY3fTcv3BlWy4+yi4a3uWlk+wMO1kYj5LBdDAwlqHmy2UMQG73T5bQ9C9xw6/cS2Hvlsf02dui5gzYVLn7notU0X2EdvXwldRBThbDC+N8u1ih42UW/MnzOxQ5jVb+LQFy22sE+c+xWG81KXULiUfXiwy4azOTVJEf0VZJYYyTc2pw+ZaOldGSXh6w6MUVu9Uvud7DriuWfkB8juSasObo3zFTdzaRIKd/moz06WeOhXq8d5SRK+dceWqN7ow7q1YrH+V1LrqxBt5GrrEGbYX5CVZWxTn7qkzf66LGGbRdb9IUus2mlLB9PWGPnfKTE5EmJFt2s97hLZDXJsbJNJF//+LCNwMJ9HvpiCzvIm/LWvVRDm32fzqonrpFYE00uSjAjJwselkau7mfKIoUZD016sMmnwjXcpcVY1mLjSXHRdNCqO0foV/Senx2sVlac9Zmg/ISP1WLolIcN5uIGm27+ddDFs/HsI6R63rL5rClMQXr1wtEwuceaPOZ0QvGxwQr+ps76iXclBpQzc0yiksx62KJVT/rYGmk851C3CBO0XZx/ySMtEXrXo/VeQxeESSa7rBXkIaNe3M9bZJ14lr10hTdkvT42RA5F6iwrqM81MgtiaYyuCcz56FPT63iLIoV9HtrMi1EbAyI4Sj7VqcPkwTrTHV6zgU6JbVb+I/5LX0sas0aGezUbPu9he+QIFQ6swrUktnTouI/OshXPM79WWjpYL8ZM7qIlC6E7FdMJXpjqn8KL8dxvvCrGwZzDVE6tTXAefx8rx6Z9/nL59SonFzlS3Vd2/riNnfGZu1w8Kp76R+IBUTzNNyXBhyEn+JXJUofp106rJ5egX1VUo0mdZb76tfGHHHI7MuPjxbL6dXQhlhJ0Jz7elmDGM7vpvnGI6UiZdUF4Q9KHqYY+qNSwQrHOQ6eWXOOT0sIEM6VWXM5e+savJRUbWiiZ9PmDDj2aI1E7zORO1tQaPwzv28w432jn09RNzy5OoMdsXuShJ1p7i8dLstSng9H8MkmuKjjbFqNiwkaXEdzErWODFdRTL9/tsdfcK1TYDHiFHrZWfE/+1SFStzlWledLZYRZbojmR/g+NtPgoDe+5xcH6/T/Abub5dA="
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211)
K47=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274720C001,0x202612274720C102,0x202612274720C203)
BWL10=(4173994392,3710131828,3632144670,1130529947,4142131323,1616700177,4054204038,3161576266,719835199,494922486,671371995,1881118527,1351881327,844899352,116628818,4241775763)
s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M;s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M;S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def ex47(m):
 W=list(m)
 for t in range(16,47): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+S1(le)+CH(le,lf,lg)+k)&M;rt1=(rh+S1(re)+CH(re,rf,rg)+k)&M
 return ((ld+lt1-rd-rt1)&M)==te and ((lt1+S0(la)+MAJ(la,lb,lc))&M)==((rt1+S0(ra)+MAJ(ra,rb,rc))&M)
def r64(st): st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def _sg():
 dp=[[0]*4 for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   for u in(0,1):
    sa=bca+u+(s>>1);se=bce+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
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
SGC=_sg()
def sw23(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if d0a(w,B)==((0-DW22)&M) and d1a(w,B)==IMG23: return st,w
def bcu(u):
 A22=(u[0]&(~(CXA|CM0)&M))|(CXA|CV0);db=u[1]&(~MA22&M);gb=u[2]&(~(ME23|CM2)&M);hb=u[3]&(~ME22&M);e4=u[4]|CM4
 return(RCA,A22,db|A122,u[5],RCE,gb|E123|CV2,hb|ME22,(e4+DE21)&M),(RCA,A22,db|A222,u[5]^B,RCE,gb|E223|CV2,hb,e4)
def bc(ci):
 st=COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&N);u=[]
 for _ in range(6): st,z=r64(st);u.append(z&M)
 return bcu(u)
def eq19_lo4(u):
 A23=(RCA+RW23)&M;E23=(RCE+RW23)&M
 bL,bR=bcu(u)
 L=((A23,bL[1],bL[2],bL[3],E23,bL[5],bL[6],bL[7]));R=((A23,bR[1],bR[2],bR[3],E23,bR[5],bR[6],bR[7]))
 def bk(s,w,r):
  t1=(s[0]-S0(s[1])-MAJ(s[1],s[2],s[3]))&M;d=(s[4]-t1)&M;h=(t1-S1(s[5])-CH(s[5],s[6],s[7])-K47[r]-w)&M
  return(s[1],s[2],s[3],d,s[5],s[6],s[7],h),t1
 for r,wl,dw in((23,RW23,B),(22,RW22,DW22),(21,RW21B,DW21),(20,RW20B,DW20),(19,RW19B,DW19),(18,RW18,DW18)):
  L,_=bk(L,wl,r);R,_=bk(R,(wl+dw)&M,r)
 # Now L=(A17..A14,E17..E14), compute T14..T17 -> eq19 = ((EL14-T14L) diff)
 for r in(17,16,15):
  L,_=bk(L,0,r);R,_=bk(R,0,r)
 _,T14L=bk(L,0,14);_,T14R=bk(R,0,14)
 # L[4]=E14? After r=18 bk: L[7]=E14. Step back 3 times: r=17->L[6]=E14, r=16->L[5]=E14, r=15->L[4]=E14!
 return((R[4]-T14R)-(L[4]-T14L)-DW10)&15
def sel_rt(sb,ti,slot):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v2"+struct.pack(">QI",ti,slot)).digest()[:8],"big")
 for idx in range(64):
  u=[]
  for _ in range(6): st,z=r64(st);u.append(z&M)
  if eq19_lo4(u)==0: return idx+1,0,bcu(u)
 return 64,1,None
def inv_w(bw,w23,w24,w25):
 W=[0]*10+list(BWL10[10:16]);R16,R17,R18,R19,R20,R21=bw[16:22]
 W[9]=(w25-s1(w23)-R18-s0(W[10]))&M;W[8]=(w24-s1(RW22)-R17-s0(W[9]))&M;W[7]=(w23-s1(R21)-R16-s0(W[8]))&M
 W[6]=(RW22-s1(R20)-W[15]-s0(W[7]))&M;W[5]=(R21-s1(R19)-W[14]-s0(W[6]))&M;W[4]=(R20-s1(R18)-W[13]-s0(W[5]))&M
 W[3]=(R19-s1(R17)-W[12]-s0(W[4]))&M;W[2]=(R18-s1(R16)-W[11]-s0(W[3]))&M;W[1]=(R17-s1(W[15])-W[10]-s0(W[2]))&M;W[0]=(R16-s1(W[14])-W[9]-s0(W[1]))&M
 W=ex47(W)
 return W,int(W[16:26]!=[R16,R17,R18,R19,R20,R21,RW22,w23,w24,w25])
def eval_arm(bL,bR,sb,ti,slot,bw):
 ck=hashlib.sha256(struct.pack(">16I",*bL,*bR)).digest()[:8]
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v2"+struct.pack(">QI",ti,slot)+ck).digest()[:8],"big")
 e8=t8=be=0
 for _ in range(8):
  st,w23=sw23(st);st,z1=r64(st);W,err=inv_w(bw,w23,z1&M,(z1>>32)&M)
  if err: be+=1;continue
  L=((bL[0]+w23)&M,bL[1],bL[2],bL[3],(bL[4]+w23)&M,bL[5],bL[6],bL[7])
  R=((bR[0]+w23)&M,bR[1],bR[2],bR[3],(bR[4]+w23)&M,bR[5],bR[6],bR[7])
  for r in range(24,47):
   L=stp(*L,W[r],K47[r]);R=stp(*R,(W[r]+B)&M if r==32 else W[r],K47[r])
   if r==25 and (((L[4]-R[4]-0x01F00040)&0xFF)==0): t8+=1
  if ((L[0]^R[0])&0xFF)==0: e8+=1
 return e8,t8,be
def live_p(bL,bR,st,n0,bf1,bw):
 cur=[];k24,k25,k26=K47[24],K47[25],K47[26];WEYL=0x9E3779B9
 for _ in range(n0):
  st,w23=sw23(st);st,z=r64(st);w24=z&M
  L2=stp((bL[0]+w23)&M,bL[1],bL[2],bL[3],(bL[4]+w23)&M,bL[5],bL[6],bL[7],w24,k24)
  R2=stp((bR[0]+w23)&M,bR[1],bR[2],bR[3],(bR[4]+w23)&M,bR[5],bR[6],bR[7],w24,k24)
  if chk(L2,R2,k25,0x01F00040): cur.append((L2,R2,w23,w24))
 nxt=[]
 for L2,R2,w23,w24 in cur:
  la,lb,lc,ld,le,lf,lg,lh=L2;ra,rb,rc,rd,re,rf,rg,rh=R2
  ceL=(ld+lh+S1(le)+CH(le,lf,lg)+k25)&M;ceR=(rd+rh+S1(re)+CH(re,rf,rg)+k25)&M
  dc=(lc+lg-rc-rg)&M;xL=le^lf;xR=re^rf;st,z=r64(st);eL=(ceL+(z&M))&M;eR=(ceR+(z&M))&M
  for _ in range(bf1):
   if ((dc+((eL>>6)^(eL>>11)^(eL>>25))+(lf^(eL&xL))-((eR>>6)^(eR>>11)^(eR>>25))-(rf^(eR&xR)))&0x7F)==0:
    if ((dc+S1(eL)+(lf^(eL&xL))-S1(eR)-(rf^(eR&xR)))&M)==0:
     w25=(eL-ceL)&M;L3=stp(*L2,w25,k25);R3=stp(*R2,w25,k25)
     if chk(L3,R3,k26,0): nxt.append((L3,R3,w23,w24,w25))
   eL=(eL+WEYL)&M;eR=(eR+WEYL)&M
 hits=berr=0
 for L3,R3,w23,w24,w25 in nxt:
  W,err=inv_w(bw,w23,w24,w25)
  if err: berr+=1;continue
  ok=True
  for rs,te in((26,0),(27,B),(28,0),(29,0),(30,0)):
   L3=stp(*L3,W[rs],K47[rs]);R3=stp(*R3,W[rs],K47[rs])
   if not chk(L3,R3,K47[rs+1],te): ok=False;break
  if not ok: continue
  L3=stp(*stp(*L3,W[31],K47[31]),W[32],K47[32]);R3=stp(*stp(*R3,W[31],K47[31]),(W[32]+B)&M,K47[32])
  for rq in range(33,47): L3=stp(*L3,W[rq],K47[rq]);R3=stp(*R3,W[rq],K47[rq])
  if L3==R3: hits+=1
 return st,hits,berr,hits/float(n0*bf1)
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IBB",raw,6*i) for i in range(288)]
 fac=float(R47_G_WIN)*(2.0**130)*(K497_H/K497_D)*(SG_REF*0.125)/(2.0**224)
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr47=tf32=0
 for ci,(sg64,r47,f32) in enumerate(prows):
  coh=ci//96;prod=(sg64/SG_REF)*(r47/DEN);gi=1.0-math.exp(-fac*prod);tr47+=r47;tf32+=f32
  cl.append(json.dumps({"core":ci,"cohort":coh,"sum_sg_64":sg64,"fl_r47":r47,"fl_f32":f32,"prod_i":round(prod,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(prod));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5;pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0;peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf32/float(tr47),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f32r=eval_panel();bw=ex47(BWL10);out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343732414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel: bL,bR=bc(ci);st,hts,ber,ph=live_p(bL,bR,st,1024,73728,bw);rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f32_given_47r":f32r,"live_cores":len(sel),"live_r47_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/len(sel),6),"complete":int(len(sel)==6)}
  else:
   drR=noR=dA=dR=e8A=e8R=t8A=t8R=beT=a_col=0;aids=[]
   for sl in(0,1):
    aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v2"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
    if aid in aids: a_col+=1
    aids.append(aid);bLa,bRa=bc(aid)
    a1,a2,a3=eval_arm(bLa,bRa,sb,ti,sl,bw);e8A+=a1;t8A+=a2;beT+=a3;dA+=8
    dr,nc,cR=sel_rt(sb,ti,sl);drR+=dr;noR+=nc
    if cR is not None:
     r1,r2,r3=eval_arm(cR[0],cR[1],sb,ti,2+sl,bw);e8R+=r1;t8R+=r2;beT+=r3;dR+=8
   obs={"arch_col":a_col,"rt_draws":drR,"rt_no_core":noR,"draws_A":dA,"draws_R":dR,"e8_hits_A":e8A,"e8_hits_R":e8R,"tail8_A":t8A,"tail8_R":t8R,"biject_err":beT,"complete":int(dA==16)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r47_v3_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
