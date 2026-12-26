#!/usr/bin/env python3
import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;F4=0xFFFF
IMG=(0x00205000,0x001FD000,0x00203000,0x001FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=0xA2140240;RW16=0x9ED25B84;RW15L=0x1F3FF5E3;RW14L=0xC55E8033
DW15=0xEEFFE000;DW14=0x05FE0000;DW13=0x803BC080;DW12=0xFF17F0A2;DW11=0xFFE03000;DW10=0xF3FBBA58;DW9=0x400181BF;DW4=0x7FC43F80
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;E1_19=0x20040200;DE18=0x7FFFFE00
ESHA="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";X_EX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MASKS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
_B=zlib.decompress(base64.b64decode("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"));K40=struct.unpack_from("<40I",_B,0);_o=160
_nw,=struct.unpack_from("<B",_B,_o);_o+=1;_rdw=(DW9,DW10,DW11,DW12,DW13);PMW=[((255,255,255,255,0),v[0],v[1],v[2:10],(0,0,0,0,42238192,1431655765,0)+v[10:17]+(3311304755,524285411),(0,0,0,0,2185805936)+v[17:21]+tuple((v[12+j]+_rdw[j])&M32 for j in range(5))+(3411836979,239064547)) for v in (struct.unpack_from("<21I",_B,_o+84*i) for i in range(_nw))];_o+=84*_nw
_ns,=struct.unpack_from("<B",_B,_o);_o+=1;_sc=[]
for _cf in "BBQQQQQQQQQQQQQQQQBB":
 _sz=_ns*(8 if _cf=="Q" else 1);_sc.append(struct.unpack_from(f"<{_ns}{_cf}",_B,_o));_o+=_sz
SH=list(zip(*_sc))
_D=json.loads(_B[_o:].decode("utf-8"));EXR=_D["e"];RS=_D["r"]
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
  El=(cur&F4)|((cur>>16)&0xFFFF0000);Ol=((cur>>16)&F4)|((cur>>32)&0xFFFF0000)
  a1m=-(a1m_w&1)&F4;a1x=-(a1x_w&1)&F4;a2m=-(a2m_w&1)&F4;a2x=-(a2x_w&1)&F4
  e1c=-(e1c_w&1)&F4;e1e=-(e1e_w&1)&F4;e2c=-(e2c_w&1)&F4;e2e=-(e2e_w&1)&F4
  ba1=ca1_w&1;ba2=ca2_w&1;be1=ce1_w&1;be2=ce2_w&1;brm=(-(rhs_w&1))&F4
  A0=a1m^(a1x&(0xFF00^((-ba1)&F4)));B0=e2c^(e2e&(0xAAAA^((-be2)&F4)))
  C0=(~(a2m^(a2x&(0xF0F0^((-ba2)&F4)))))&F4;D0=(~(e1c^(e1e&(0xCCCC^((-be1)&F4)))))&F4
  nxt=0
  for u,A,B,C,D in ((0,A0,B0,C0,D0),(1,A0^a1x,B0^e2e,C0^a2x,D0^e1e)):
   p1=A^B;g1=A&B;p2=C^D;g2=C&D;s0_=p1^p2;cab=p1&p2;k1=g1^g2^cab;k2=(g1&g2)|(cab&(g1^g2))
   po=s0_^brm;gs=((~s0_)&F4)&brm;t1=k1^gs;t2=k2^(((~k1)&F4)&gs)
   po32=po|(po<<16);t132=t1|(t1<<16);t232=t2|(t2<<16);iso=Ol&po32;act=(El&(~po32&M32))|iso
   u1=t132^iso;u2=t232^(t132&iso);he=act>>16;le=act&F4;u1l=u1&F4;u2l=u2&F4;u1h=u1>>16;u2h=u2>>16
   nn=(((le&~u2l&~u1l)|(he&u2h&u1h))&F4)|((((le&~u2l&u1l)|(he&~u2h&~u1h))&F4)<<16)|((((le&u2l&~u1l)|(he&~u2h&u1h))&F4)<<32)|((((le&u2l&u1l)|(he&u2h&~u1h))&F4)<<48)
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
def _bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-(S0(b)+MAJ(b,c,d)))&M32;return t,(e-t)&M32,(t-S1(f)-CH(f,g,h)-k-w)&M32
def lmc(s64,nt=128):
 eh=r13=f13=e12=r12=f12=0;pok=1;A16=(RCA+RW16)&M32;E16=(RCE+RW16)&M32
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&M64);w0=sm64((bs+1)&M64);w1=sm64((bs+2)&M64);w2=sm64((bs+3)&M64)
  A15=((w0&M32)&(~CXA&M32))|RAPM;db=((w0>>32)&M32)&(~MA19&M32);AL14=db|A1_19;AR14=db|A2_19
  gb=(w1&M32)&(~ME20&M32);EL15=gb|E1_20;ER15=gb|E2_20;hb=((w1>>32)&M32)&(~ME19&M32);EL14=hb|E1_19;ER14=hb
  ER13=w2&M32;EL13=(ER13+DE18)&M32;AL13=(w2>>32)&M32;AR13=AL13^B31
  _,AL12,EL12=_bk(A16,A15,AL14,AL13,E16,EL15,EL14,EL13,RW16,K40[16]);_,AR12,ER12=_bk(A16,A15,AR14,AR13,E16,ER15,ER14,ER13,(RW16+B31)&M32,K40[16])
  _,AL11,EL11=_bk(A15,AL14,AL13,AL12,EL15,EL14,EL13,EL12,RW15L,K40[15]);_,AR11,ER11=_bk(A15,AR14,AR13,AR12,ER15,ER14,ER13,ER12,(RW15L+DW15)&M32,K40[15])
  _,AL10,EL10=_bk(AL14,AL13,AL12,AL11,EL14,EL13,EL12,EL11,RW14L,K40[14]);_,AR10,ER10=_bk(AR14,AR13,AR12,AR11,ER14,ER13,ER12,ER11,(RW14L+DW14)&M32,K40[14])
  _,AL9,EL9b=_bk(AL13,AL12,AL11,AL10,EL13,EL12,EL11,EL10,0,K40[13]);_,AR9,ER9b=_bk(AR13,AR12,AR11,AR10,ER13,ER12,ER11,ER10,DW13,K40[13])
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
 clines=[];cok=1;agg=[[0,0,0,0] for _ in range(7)]
 for row in SH:
  ri,si,st,N,e13,v13,f13,e12,v12,f12,v11,f11,e10,v10,f10,co,dt,sc2,comp,cf=row
  rg="A6_OPT" if ri==6 else f"A{ri}"
  sd="0x"+(RS[12][1] if ri==6 else RS[5+si if ri==5 else ri][1])
  rec={"shard":f"{rg}_s{si}","rung":rg,"masks":MASKS[ri],"seed":sd,"start_tid":st,"end_tid":st+N,"N":N,"eq13":e13,"vis13":v13,"f13":f13,"eq12":e12,"vis12":v12,"f12":f12,"vis11":v11,"f11":f11,"eq10":e10,"vis10":v10,"f10":f10,"cores":co,"dist_tids":dt,"sum_c2":sc2,"completed_fixed_N":comp,"cap_fails":cf}
  clines.append(json.dumps(rec,separators=(",",":")))
  if comp!=1 or cf!=0: cok=0
  agg[ri][0]+=N;agg[ri][1]+=co;agg[ri][2]+=dt;agg[ri][3]+=sc2
 dok=1 if hashlib.sha256(("\n".join(clines)+"\n").encode("utf-8")).hexdigest()==ESHA else 0
 ys=[];ses=[];xs=[];mre=0.0
 for ri in range(7):
  N,c,dt,sc2=agg[ri];ey,ese,eN,ec,edt,esc2=EXR[ri]
  if (N,c,dt,sc2)!=(eN,ec,edt,esc2): mre=999.0
  y=math.log2(N/c);se=math.sqrt(sc2)/(c*math.log(2.0));mre=max(mre,abs(y-ey),abs(se-ese));xs.append(X_EX[ri]);ys.append(y);ses.append(se)
 ws=[1.0/(s*s) for s in ses];S0v=sum(ws);Sx=sum(w*x for w,x in zip(ws,xs));Sy=sum(w*y for w,y in zip(ws,ys))
 Sxx=sum(w*x*x for w,x in zip(ws,xs));Sxy=sum(w*x*y for w,x,y in zip(ws,xs,ys));det=S0v*Sxx-Sx*Sx
 al=(Sxx*Sy-Sx*Sxy)/det;bt=(S0v*Sxy-Sx*Sy)/det;chi2=sum(w*(y-(al+bt*x))**2 for w,x,y in zip(ws,xs,ys))
 X32=70.143009;se32=math.sqrt((Sxx-2.0*X32*Sx+X32*X32*S0v)/det);axA=al+max(1.0,bt)*X32+2.015048373*se32
 R4=(2.0**(ys[0]+xs[-1]-ys[-1]));sig=math.sqrt(ses[0]*ses[0]+ses[-1]*ses[-1])*math.log(2.0);dep=max(0.0,-math.log2(R4*math.exp(-1.6448536*sig)))
 ucl=axA+32.003556649397+1.714400000000+dep;gerr=abs(ucl-115.884059520340)
 return (len(SH) if (sok==1 and cok==1 and dok==1 and mre<1e-8) else 0),round(mre,12),round(bt,6),round(chi2,4),round(ucl,6),round(gerr,12)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)))
  s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f13,e12,r12,f12,pok=lmc(s64,128);r5n,r5b,fk4,fk8=lr5(s64,64)
  if idx==0:
   sv,mre,bt,c2,ucl,ge=vsag();pw=sum(vwit(w) for w in PMW)
   obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"f12_k4_pass":f12,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pok,"shards_verified":sv,"max_rate_err":mre,"h4_beta_recomp":bt,"h4_chi2_recomp":c2,"h4_a0_a6_ucl_b":ucl,"h4_glm_max_err":ge,"partial_wits_ok":pw}
  else:
   obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"eq12_roots":r12,"f12_k4_pass":f12,"swar_dfs_parity_ok":pok,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
