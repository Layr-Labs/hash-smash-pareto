#!/usr/bin/env python3
import base64,hashlib,json,math,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
IMG=(0x00205000,0x001FD000,0x00203000,0x001FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=0xA2140240;RW16=0x9ED25B84;RW15L=0x1F3FF5E3;RW14L=0xC55E8033
DW15=0xEEFFE000;DW14=0x05FE0000;DW13=0x803BC080;DW12=0xFF17F0A2;DW11=0xFFE03000;DW10=0xF3FBBA58;DW9=0x400181BF;DW4=0x7FC43F80
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;E1_19=0x20040200;DE18=0x7FFFFE00
ESHA="30be03b1e07c70e25011554733cb6a83000d967b59c45ae2b6c1cbee4b90cbfb";X_EX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003)
MASKS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))
_D=json.loads(zlib.decompress(base64.b64decode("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")).decode("utf-8"))
PMW=[((255,255,255,255,0),a,b,tuple(s),(0,0,0,0,42238192,1431655765,0)+tuple(l)+(3311304755,524285411),(0,0,0,0,2185805936)+tuple(r)+(3411836979,239064547)) for a,b,s,l,r in _D["w"]]
SH=_D["s"];EXR=_D["e"];RS=_D["r"];K40=tuple(_D["k"])
def S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def CH(e,f,g): return (e&f)^((~e&M32)&g)
def MAJ(a,b,c): return (a&b)^(a&c)^(b&c)
def ds0a(w,d): return (s0((w+d)&M32)-s0(w))&M32
def sm64(x):
 z=(x+0x9E3779B97F4A7C15)&M64;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return (z^(z>>31))&M64
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32;return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def vwit(wit):
 masks,ea,eb,S4,WL,WR=wit;m13,m12,m11,m10,mR5=masks;L=list(S4);R=list(S4)
 for r in range(4,16): L=stp(L,WL[r],K40[r]);R=stp(R,WR[r],K40[r])
 L=stp(L,RW16,K40[16]);R=stp(R,(RW16+B31)&M32,K40[16])
 if not (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and (L[0]&CXA)==CXA and (L[1]&CXA)==CXA and (L[4]&CME)==CVE): return 0
 if not ((L[2]&MA19)==A1_19 and (R[2]&MA19)==A2_19 and (L[2]^R[2])==MA19 and (L[3]^R[3])==B31 and (L[5]^R[5])==ME20 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M32)==DE18 and ((L[0]-RW16)&M32)==RCA and ((L[4]-RW16)&M32)==RCE): return 0
 st=list(S4)
 for step in range(4): r=3-step;a,b,c,d,e,f,g,h=st;t1=(a-S0(b)-MAJ(b,c,d))&M32;st=[b,c,d,(e-t1)&M32,f,g,h,(t1-S1(f)-CH(f,g,h)-K40[r])&M32]
 y12=(ds0a(WL[12],DW12)+DW11)&M32
 if st[0]!=ea or st[1]!=eb or ((ds0a(WL[13],DW13)+DW12)&m13)!=0 or (m12!=0 and not any(((y12+im)&m12)==0 for im in IMG)) or ((ds0a(WL[11],DW11)+DW10)&m11)!=0 or ((ds0a(WL[10],DW10)+DW9-B31)&m10)!=0 or ((WL[5]^WR[5])&mR5)!=0: return 0
 return 1
def bw_ex(eq):
 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs=eq
 a1m_w=a1p&a1q;a1x_w=a1p^a1q;a2m_w=a2p&a2q;a2x_w=a2p^a2q;e1c_w=e1p&e1q;e1e_w=(~e1p)&M32;e2c_w=e2p&e2q;e2e_w=(~e2p)&M32
 ca1_w=CA1;ca2_w=CA2;ce1_w=CE1;ce2_w=CE2;rhs_w=rhs;cur=1<<32
 for _ in range(32):
  El=(cur&0xFFFF)|((cur>>16)&0xFFFF0000);Ol=((cur>>16)&0xFFFF)|((cur>>32)&0xFFFF0000)
  a1m=-(a1m_w&1)&0xFFFF;a1x=-(a1x_w&1)&0xFFFF;a2m=-(a2m_w&1)&0xFFFF;a2x=-(a2x_w&1)&0xFFFF
  e1c=-(e1c_w&1)&0xFFFF;e1e=-(e1e_w&1)&0xFFFF;e2c=-(e2c_w&1)&0xFFFF;e2e=-(e2e_w&1)&0xFFFF
  ba1=ca1_w&1;ba2=ca2_w&1;be1=ce1_w&1;be2=ce2_w&1;brm=(-(rhs_w&1))&0xFFFF
  A0=a1m^(a1x&(0xFF00^((-ba1)&0xFFFF)));B0=e2c^(e2e&(0xAAAA^((-be2)&0xFFFF)))
  C0=(~(a2m^(a2x&(0xF0F0^((-ba2)&0xFFFF)))))&0xFFFF;D0=(~(e1c^(e1e&(0xCCCC^((-be1)&0xFFFF)))))&0xFFFF
  nxt=0
  for u,A,B,C,D in ((0,A0,B0,C0,D0),(1,A0^a1x,B0^e2e,C0^a2x,D0^e1e)):
   p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0_=p1^p2;cab=p1&p2;k1=g1^g2^cab;k2=(g1&g2)|(cab&(g1^g2))
   po=s0_^brm;gs=((~s0_)&0xFFFF)&brm;t1=k1^gs;t2=k2^(((~k1)&0xFFFF)&gs)
   po32=po|(po<<16);t132=t1|(t1<<16);t232=t2|(t2<<16);iso=Ol&po32;act=(El&(~po32&M32))|iso
   u1=t132^iso;u2=t232^(t132&iso);he=act>>16;le=act&0xFFFF;u1l=u1&0xFFFF;u2l=u2&0xFFFF;u1h=u1>>16;u2h=u2>>16
   nn=(((le&~u2l&~u1l)|(he&u2h&u1h))&0xFFFF)|((((le&~u2l&u1l)|(he&~u2h&~u1h))&0xFFFF)<<16)|((((le&u2l&~u1l)|(he&~u2h&u1h))&0xFFFF)<<32)|((((le&u2l&u1l)|(he&u2h&~u1h))&0xFFFF)<<48)
   if u==0:
    if not ba1: nn=(nn|(nn>>8))&0x00FF00FF00FF00FF
    if not ba2: nn=(nn|(nn>>4))&0x0F0F0F0F0F0F0F0F
    if not be1: nn=(nn|(nn>>2))&0x3333333333333333
    if not be2: nn=(nn|(nn>>1))&0x5555555555555555
   else:
    if ba1: nn=((nn|(nn<<8))&0xFF00FF00FF00FF00)&M64
    if ba2: nn=((nn|(nn<<4))&0xF0F0F0F0F0F0F0F0)&M64
    if be1: nn=((nn|(nn<<2))&0xCCCCCCCCCCCCCCCC)&M64
    if be2: nn=((nn|(nn<<1))&0xAAAAAAAAAAAAAAAA)&M64
   nxt|=nn
  if not nxt: return 0
  cur=nxt;a1m_w>>=1;a1x_w>>=1;a2m_w>>=1;a2x_w>>=1;e1c_w>>=1;e1e_w>>=1;e2c_w>>=1;e2e_w>>=1;ca1_w>>=1;ca2_w>>=1;ce1_w>>=1;ce2_w>>=1;rhs_w>>=1
 return 1
def er(eq,cap=64,mit=4096):
 a1p,a1q,a2p,a2q,e1p,e1q,e2p,e2q,CA1,CA2,CE1,CE2,rhs=eq
 am1,ax1=a1p&a1q,a1p^a1q;am2,ax2=a2p&a2q,a2p^a2q;ec1,ee1=e1p&e1q,(~e1p)&M32;ec2,ee2=e2p&e2q,(~e2p)&M32
 reach=[set() for _ in range(33)];reach[0].add(2);trans=[{} for _ in range(32)]
 for b in range(32):
  ba1=(CA1>>b)&1;ba2=(CA2>>b)&1;be1=(CE1>>b)&1;be2=(CE2>>b)&1;br=(rhs>>b)&1
  m1b=(am1>>b)&1;m1x=(ax1>>b)&1;m2b=(am2>>b)&1;m2x=(ax2>>b)&1;c1b=(ec1>>b)&1;c1e=(ee1>>b)&1;c2b=(ec2>>b)&1;c2e=(ee2>>b)&1
  tb=trans[b];rb1=reach[b+1]
  for s in reach[b]:
   ca1=(s>>5)&1;ca2=(s>>4)&1;ce1=(s>>3)&1;ce2=(s>>2)&1;ceq=(s&3)-2;ed=[]
   for u in (0,1):
    sa1=ba1+u+ca1;sa2=ba2+u+ca2;se1=be1+u+ce1;se2=be2+u+ce2
    sm=((m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))-(m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-br+ceq)
    if (sm&1)==0: ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm>>1)+2)&3);rb1.add(ns);ed.append((u,ns))
   if ed: tb[s]=ed
 if not reach[32]: return []
 valid=[set() for _ in range(33)];valid[32]=set(reach[32])
 for b in range(31,-1,-1):
  vb1=valid[b+1];vb=valid[b]
  for s,ed in trans[b].items():
   for _,ns in ed:
    if ns in vb1: vb.add(s);break
 if 2 not in valid[0]: return []
 out=[];stk=[(0,2,0,0)];it=0
 while stk and it<mit and len(out)<cap:
  it+=1;b,s,idx,acc=stk.pop()
  if b==32: out.append((-acc)&M32);continue
  ed=trans[b].get(s,())
  if idx<len(ed):
   stk.append((b,s,idx+1,acc));u,ns=ed[idx]
   if ns in valid[b+1]: stk.append((b+1,ns,0,(acc>>1)|(u<<31)))
 return out
def lmc(s64,nt=128):
 eh=r13=f13=e12=r12=f12=0;pok=1;A16=(RCA+RW16)&M32;E16=(RCE+RW16)&M32
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&M64);w0=sm64((bs+1)&M64);w1=sm64((bs+2)&M64);w2=sm64((bs+3)&M64)
  A15=((w0&M32)&(~CXA&M32))|RAPM;db=((w0>>32)&M32)&(~MA19&M32);AL14=db|A1_19;AR14=db|A2_19
  gb=(w1&M32)&(~ME20&M32);EL15=gb|E1_20;ER15=gb|E2_20;hb=((w1>>32)&M32)&(~ME19&M32);EL14=hb|E1_19;ER14=hb
  ER13=w2&M32;EL13=(ER13+DE18)&M32;AL13=(w2>>32)&M32;AR13=AL13^B31
  tL=(A16-(S0(A15)+MAJ(A15,AL14,AL13)))&M32;tR=(A16-(S0(A15)+MAJ(A15,AR14,AR13)))&M32
  AL12=(E16-tL)&M32;AR12=(E16-tR)&M32;EL12=(tL-S1(EL15)-CH(EL15,EL14,EL13)-K40[16]-RW16)&M32;ER12=(tR-S1(ER15)-CH(ER15,ER14,ER13)-K40[16]-((RW16+B31)&M32))&M32
  tL=(A15-(S0(AL14)+MAJ(AL14,AL13,AL12)))&M32;tR=(A15-(S0(AR14)+MAJ(AR14,AR13,AR12)))&M32
  AL11=(EL15-tL)&M32;AR11=(ER15-tR)&M32;EL11=(tL-S1(EL14)-CH(EL14,EL13,EL12)-K40[15]-RW15L)&M32;ER11=(tR-S1(ER14)-CH(ER14,ER13,ER12)-K40[15]-((RW15L+DW15)&M32))&M32
  tL=(AL14-(S0(AL13)+MAJ(AL13,AL12,AL11)))&M32;tR=(AR14-(S0(AR13)+MAJ(AR13,AR12,AR11)))&M32
  AL10=(EL14-tL)&M32;AR10=(ER14-tR)&M32;EL10=(tL-S1(EL13)-CH(EL13,EL12,EL11)-K40[14]-RW14L)&M32;ER10=(tR-S1(ER13)-CH(ER13,ER12,ER11)-K40[14]-((RW14L+DW14)&M32))&M32
  tL=(AL13-(S0(AL12)+MAJ(AL12,AL11,AL10)))&M32;tR=(AR13-(S0(AR12)+MAJ(AR12,AR11,AR10)))&M32
  AL9=(EL13-tL)&M32;AR9=(ER13-tR)&M32;EL9b=(tL-S1(EL12)-CH(EL12,EL11,EL10)-K40[13])&M32;ER9b=(tR-S1(ER12)-CH(ER12,ER11,ER10)-K40[13]-DW13)&M32
  T12L=(AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)))&M32;T12R=(AR12-(S0(AR11)+MAJ(AR11,AR10,AR9)))&M32;AL8=(EL12-T12L)&M32;AR8=(ER12-T12R)&M32
  T11L=(AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)))&M32;T11R=(AR11-(S0(AR10)+MAJ(AR10,AR9,AR8)))&M32;AL7=(EL11-T11L)&M32;AR7=(ER11-T11R)&M32
  tL=(AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)))&M32;tR=(AR10-(S0(AR9)+MAJ(AR9,AR8,AR7)))&M32;AL6=(EL10-tL)&M32;AR6=(ER10-tR)&M32
  T9L=(AL9-(S0(AL8)+MAJ(AL8,AL7,AL6)))&M32;T9R=(AR9-(S0(AR8)+MAJ(AR8,AR7,AR6)))&M32;T8Lb=(AL8-S0(AL7))&M32;T8Rb=(AR8-S0(AR7))&M32
  C8Lb=(T12L-S1(EL11)-K40[12])&M32;C8Rb=(T12R-S1(ER11)-K40[12])&M32;rhs13=(DW4-(C8Rb-C8Lb-DW12)+(T8Rb-T8Lb))&M32
  eq13=(AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,(ER9b-T9R)&M32,(EL9b-T9L)&M32,ER9b,EL9b,rhs13)
  if bw_ex(eq13):
   eh+=1;rs=er(eq13,64,4096)
   if not rs: pok=0
   r13+=len(rs);rhs12=(((AR7-AL7)-(S0(AR6)-S0(AL6)))-((T11R-T11L)-(S1(ER10)-S1(EL10))-DW11))&M32
   for w13 in rs:
    if ((ds0a(w13,DW13)+DW12)&0xF)==0: f13+=1
    EL9=(EL9b-w13)&M32;ER9=(ER9b-w13)&M32;AL5=(EL9-T9L)&M32;AR5=(ER9-T9R)&M32
    T8L=(T8Lb-MAJ(AL7,AL6,AL5))&M32;T8R=(T8Rb-MAJ(AR7,AR6,AR5))&M32;C8L=(C8Lb-CH(EL11,EL10,EL9))&M32;C8R=(C8Rb-CH(ER11,ER10,ER9))&M32
    eq12=(AR6,AR5,AL6,AL5,ER10,ER9,EL10,EL9,(C8R-T8R-DW12)&M32,(C8L-T8L)&M32,(C8R-DW12)&M32,C8L,rhs12)
    if bw_ex(eq12):
     e12+=1;rs2=er(eq12,32,2048)
     if not rs2: pok=0
     r12+=len(rs2)
     for w12 in rs2:
      y12=(ds0a(w12,DW12)+DW11)&M32
      if any(((y12+im)&0xF)==0 for im in IMG): f12+=1
 return eh,r13,f13,e12,r12,f12,pok
def lr5(s64,np=64):
 rng=s64^0x523546364C495645;tot=bad=k4=k8=0
 for _,_,_,S4,WL,WR in PMW:
  A0s,E3,E2,E1,E0=S4[3],S4[4],S4[5],S4[6],S4[7];tb=(A0s+E0+S1(E3)+CH(E3,E2,E1)+K40[4])&M32
  EL4=(tb+WL[4])&M32;ER4=(tb+WR[4])&M32;dW6=(WR[6]-WL[6])&M32;act=EL4^ER4;fm=(~act)&M32
  rng=(rng+0x9E3779B97F4A7C15)&M64;E20=sm64(rng)&M32;rhss=(CH(ER4,E3,E20)-CH(EL4,E3,E20))&M32;be2=E20&act
  for _ in range(np):
   rng=(rng+0x9E3779B97F4A7C15)&M64;e2=be2|(sm64(rng)&fm)
   if ((CH(ER4,E3,e2)-CH(EL4,E3,e2))&M32)!=rhss: bad+=1
   err=(ds0a((E2-e2)&M32,dW6)+DW14)&M32
   if (err&0xF)==0: k4+=1
   if (err&0xFF)==0: k8+=1
   tot+=1
 return tot,bad,k4,k8
def vsag():
 sok=1
 for lb,eh in RS:
  if hashlib.sha256(lb.encode("ascii")).hexdigest()[:16]!=eh: sok=0
 clines=[];cok=1;agg=[[0,0,0,0] for _ in range(6)]
 for row in SH:
  ri,si,st,N,e13,v13,f13,e12,v12,f12,v11,f11,e10,v10,f10,co,dt,sc2,comp,cf=row
  sd="0x"+RS[5+si if ri==5 else ri][1]
  rec={"shard":f"A{ri}_s{si}","rung":f"A{ri}","masks":MASKS[ri],"seed":sd,"start_tid":st,"end_tid":st+N,"N":N,"eq13":e13,"vis13":v13,"f13":f13,"eq12":e12,"vis12":v12,"f12":f12,"vis11":v11,"f11":f11,"eq10":e10,"vis10":v10,"f10":f10,"cores":co,"dist_tids":dt,"sum_c2":sc2,"completed_fixed_N":comp,"cap_fails":cf}
  clines.append(json.dumps(rec,separators=(",",":")))
  if comp!=1 or cf!=0: cok=0
  agg[ri][0]+=N;agg[ri][1]+=co;agg[ri][2]+=dt;agg[ri][3]+=sc2
 dok=1 if hashlib.sha256(("\n".join(clines)+"\n").encode("utf-8")).hexdigest()==ESHA else 0
 ys=[];ses=[];xs=[];mre=0.0
 for ri in range(6):
  N,c,dt,sc2=agg[ri];ey,ese,eN,ec,edt,esc2=EXR[ri]
  if (N,c,dt,sc2)!=(eN,ec,edt,esc2): mre=999.0
  y=math.log2(N/c);se=math.sqrt(sc2)/(c*math.log(2.0));mre=max(mre,abs(y-ey),abs(se-ese));xs.append(X_EX[ri]);ys.append(y);ses.append(se)
 ws=[1.0/(s*s) for s in ses];S0v=sum(ws);Sx=sum(w*x for w,x in zip(ws,xs));Sy=sum(w*y for w,y in zip(ws,ys))
 Sxx=sum(w*x*x for w,x in zip(ws,xs));Sxy=sum(w*x*y for w,x,y in zip(ws,xs,ys));det=S0v*Sxx-Sx*Sx
 al=(Sxx*Sy-Sx*Sxy)/det;bt=(S0v*Sxy-Sx*Sy)/det;chi2=sum(w*(y-(al+bt*x))**2 for w,x,y in zip(ws,xs,ys))
 X32=70.143009;se32=math.sqrt((Sxx-2.0*X32*Sx+X32*X32*S0v)/det);axA=al+max(1.0,bt)*X32+2.131847*se32
 R4=(2.0**(ys[0]+xs[-1]-ys[-1]));sig=math.sqrt(ses[0]*ses[0]+ses[-1]*ses[-1])*math.log(2.0);dep=max(0.0,-math.log2(R4*math.exp(-1.6448536*sig)))
 ucl=axA+32.003556649397+1.714400000000+dep;gerr=abs(ucl-116.472290723226)
 return (len(SH) if (sok==1 and cok==1 and dok==1 and mre<1e-8) else 0),round(mre,12),round(bt,6),round(chi2,4),round(ucl,6),round(gerr,12)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)))
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f13,e12,r12,f12,pok=lmc(s64,128);r5n,r5b,fk4,fk8=lr5(s64,64)
  if idx==0:
   sv,mre,bt,c2,ucl,ge=vsag();pw=sum(vwit(w) for w in PMW)
   obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"f12_k4_pass":f12,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pok,"shards_verified":sv,"max_rate_err":mre,"h4_beta_recomp":bt,"h4_chi2_recomp":c2,"h4_a0_a5_ucl_b":ucl,"h4_glm_max_err":ge,"partial_wits_ok":pw}
  else:
   obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"eq12_roots":r12,"f12_k4_pass":f12,"swar_dfs_parity_ok":pok,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
