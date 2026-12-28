import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;F=0xFFFF;HF=0xFFFF0000;PIN16=0x00010000;EID=b"r45-p9-pure-h4-f15-live-v8"
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7ED3B980;DW17=0x9783F008;DW16=0xFFE03000;DW15=0xF3FBC668;DW14=0x3FFD7CC1;DW9=0x8FC54466
RCA=0x0A44EDD1;RCE=0x0A44EDD1;CXA=0xA2140240;RW21=0x97CF146F;RW20=0x1108A00A;RW19=0x0003B055;W18B=0x9D5A24E4;W17B=1607086995
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C2M=0x50A11494;C4M=0x40000200
W20B=(0x80000002,0x00000040,0x00000100,0x00000200,0x00004000,0x040a0000,0x00040000,0x02000000,0x08000000,0x20000000)
K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B)&M;K19R=(K19+DW19)&M;K18R=(K18+DW18)&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def _bf16():
 S0R=[0]*32
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if (y>>i)&1: S0R[i]|=1<<j
 shs=[];tot=0;cdf=[]
 def _sl(mw,vw,X,V):
  eq=[(1<<b,(vw>>b)&1) for b in range(32) if (mw>>b)&1]+[(S0R[b],(V>>b)&1) for b in range(32) if (X>>b)&1]
  piv={}
  for m,r in eq:
   for c in sorted(piv,reverse=True):
    if (m>>c)&1: m^=piv[c][0];r^=piv[c][1]
   if not m:
    if r: return None
    continue
   hi=31
   while hi>=0 and not ((m>>hi)&1): hi-=1
   piv[hi]=(m,r)
  pc=sorted(piv)
  for i,c in enumerate(pc):
   m,r=piv[c]
   for c2 in pc[i+1:]:
    m2,r2=piv[c2]
    if (m2>>c)&1: piv[c2]=(m2^m,r2^r)
  bs=sum(1<<c for c,(m,r) in piv.items() if r)
  ba=tuple((1<<f)|sum(1<<c for c,(m,r) in piv.items() if (m>>f)&1) for f in range(32) if f not in piv)
  return bs,ba
 ch=[]
 for m1,v1,d1,c14 in((3<<12,0,3<<12,0),(3<<12,2<<12,3<<12,1),(1<<12,1<<12,1<<12,1)):
  s1s=[(m1,v1,d1,0)] if not c14 else [(m1|(((1<<(k-13))-1)<<14),v1|(((1<<(k-14))-1)<<14),d1|(((1<<(k-13))-1)<<14),0) for k in range(14,21)]+[(m1|(127<<14),v1|(127<<14),d1|(127<<14),1)]
  for ma,va,da,c21 in s1s:
   if c21: ch.append((ma,va,da))
   else:
    for k in range(21,32): ch.append((ma|(((1<<(k-20))-1)<<21),va|(1<<k),da|(((1<<(k-20))-1)<<21)))
    ch.append((ma|(2047<<21),va,da|(2047<<21)))
 for mw,vw,D in ch:
  X=s0(D);sm=(X+DW15)&M
  if sm&1: continue
  v0=sm>>1
  for V in(v0,v0|B):
   if V&(~X&M): continue
   sl=_sl(mw,vw,X,V)
   if sl is not None: tot+=1<<len(sl[1]);cdf.append(tot);shs.append(sl)
 return tot,tuple(cdf),tuple(shs)
FT,FC,FS=_bf16()
def df16(rv):
 w,ba=FS[bisect.bisect_right(FC,rv%FT)];z=rv>>22
 for bv in ba:
  if z&1: w^=bv
  z>>=1
 return w
K=256;R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
MK,L16,H16=sp(M),sp(F),sp(HF)
M0=tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555))
M1=tuple(sp(x) for x in(0xFF00FF00,0xF0F0F0F0,0xCCCCCCCC,0xAAAAAAAA))
l0f,lf0,l09,l90,l33,lcc,l55,laa=(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA))
def evb(rp,rq,op,oq):
 def ra(raw,off,ip):
  q0=q1=q2=q3=q4=q5=q6=q7=c1=c2=d1=d2=rh=bf=0;rok=1
  def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-S0(a)-MJ(a,b,c))&M;return(e1-t)&M,(t-S1(e)-CH(e,f,g)-kw)&M
  for j in range(K):
   if ip:
    u0,u1,u2,u3,u4,u5,u6,u7=struct.unpack_from("<8I",raw,off+j*32)
    A20=(u0&(~(CXA|C0M)&M))|CXA;db=u1&(~MA20&M);AL19=db|A1;AR19=db|A2;gb=u2&(~(ME21|C2M)&M);EL20=gb|E1;ER20=gb|E2
    ER18=u4|C4M;EL18=(ER18+DE19)&M;AL18=(u5&(~PIN16&M))|(AL19&PIN16);AR18=AL18^B;hb=((u3&(~PIN16&M))|(EL18&PIN16))&(~ME20&M);EL19=hb|ME20;ER19=hb
    w20=RW20;cm=(u7>>22)&1023
    for bi in range(10):
     if (cm>>bi)&1: w20^=W20B[bi]
    if ((d1a(w20,DW20)+DW15)&M)!=0: bf+=1
    AL17,EL17=sb(A21,A20,AL19,AL18,E21,EL20,EL19,EL18,KW21L);AR17,ER17=sb(A21,A20,AR19,AR18,E21,ER20,ER19,ER18,KW21R)
    AL16,EL16=sb(A20,AL19,AL18,AL17,EL20,EL19,EL18,EL17,(K20+w20)&M);AR16,ER16=sb(A20,AR19,AR18,AR17,ER20,ER19,ER18,ER17,(K20+w20+DW20)&M)
    AL15,EL15=sb(AL19,AL18,AL17,AL16,EL19,EL18,EL17,EL16,(K19+RW19)&M);AR15,ER15=sb(AR19,AR18,AR17,AR16,ER19,ER18,ER17,ER16,(K19R+RW19)&M)
    AL14,EL14=sb(AL18,AL17,AL16,AL15,EL18,EL17,EL16,EL15,(K18+W18B)&M);AR14,ER14=sb(AR18,AR17,AR16,AR15,ER18,ER17,ER16,ER15,(K18R+W18B)&M)
    T17L=(AL17-S0(AL16)-MJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
    T16L=(AL16-S0(AL15)-MJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MJ(AR15,AR14,AR13))&M;AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
    T15L=(AL15-S0(AL14)-MJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MJ(AR14,AR13,AR12))&M;AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
    T14L=(AL14-S0(AL13)-MJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MJ(AR13,AR12,AR11))&M;AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
    T13L=(AL13-S0(AL12)-MJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MJ(AR12,AR11,AR10))&M
    CE13L=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-K17)&M;CE13R=(CE13L+(T13R-T13L)+DW17+DW9)&M
    EL13=(CE13L-W17B)&M;ER13=(CE13R-W17B-DW17)&M;AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M
    if ((AR9-AL9)&M)!=DW9: bf+=1
    T12L=(AL12-S0(AL11)-MJ(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-MJ(AR11,AR10,AR9))&M
    CE12L=(T16L-S1(EL15)-CH(EL15,EL14,EL13)-K16)&M;w16=df16((u7<<32)|u6)
   else:
    u=struct.unpack_from("<16I",raw,off+j*64);AL9=u[0];AR9=(AL9+DW9)&M
    AL10,AR10,AL11,AR11,EL14,ER14,EL13,ER13,T15L,T12L,T12R,T14L,T14R,CE12L=u[1:15];w16=df16((u[15]<<32)|u[0])
   if ((d0a(w16,DW16)+DW15)&M)!=0: bf+=1
   CE12R=(CE12L+(T12R-T12L)+DW16)&M;EL12=(CE12L-w16)&M;ER12=(CE12R-w16-DW16)&M;AL8=(EL12-T12L)&M;AR8=(ER12-T12R)&M
   if AL8!=AR8: bf+=1
   if ip and j==0 and off==0:
    wt=u6;c1_=EL12&EL13;e1_=(~EL12)&M;c2_=ER12&ER13;e2_=(~ER12)&M
    rht=((c2_^(e2_&((T14R-DW14-wt)&M)))-(c1_^(e1_&((T14L-wt)&M))))&M;yt=d0a(wt,DW14);s1t=d1a(wt,DW14);sw=(wt-(u7&127))&M;hit=0
    for k in range(256):
     cw=(sw+k)&M
     if ((((c2_^(e2_&((T14R-DW14-cw)&M)))-(c1_^(e1_&((T14L-cw)&M))))&M)==rht) and d0a(cw,DW14)==yt and d1a(cw,DW14)==s1t: hit=1;break
    rok&=hit
   T11L=(AL11-S0(AL10)-MJ(AL10,AL9,AL8))&M;T11R=(AR11-S0(AR10)-MJ(AR10,AR9,AL8))&M
   CE11L=(T15L-S1(EL14)-CH(EL14,EL13,EL12)-K15)&M;CE11R=(CE11L+(T11R-T11L)+DW15)&M
   ca=(CE11L-T11L)&M;r5=(((AR10-AL10)-(S0(AR9)-S0(AL9)))-((T14R-T14L)-(S1(ER13)-S1(EL13))-DW14))&M;ce1=(CE11R-DW15)&M;sh=j*33
   q0|=(AR9&AL8)<<sh;q1|=(AR9^AL8)<<sh;q2|=(AL9&AL8)<<sh;q3|=(AL9^AL8)<<sh;q4|=(ER13&ER12)<<sh;q5|=(~ER13&M)<<sh;q6|=(EL13&EL12)<<sh;q7|=(~EL13&M)<<sh
   c1|=ca<<sh;c2|=ca<<sh;d1|=ce1<<sh;d2|=CE11L<<sh;rh|=r5<<sh
  def stu(E,O,A,B_,C,D,bm,ms,u_):
   p1=A^B_;g1=A&B_;p2=C^D;g2=C&D;s0_=p1^p2;z=p1&p2;k1=g1^g2^z;k2=(g1&g2)|(z&(g1^g2))
   po=(s0_^bm)&L16;gs=(L16^s0_)&bm;t1=(k1^gs)&L16;t2=(k2^((L16^k1)&gs))&L16
   p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);iO=O&p3;ac=(E&(MK^p3))|iO;u1=t13^iO;u2=t23^(t13&iO)
   n2=ac&(MK^u2);y2=ac&u2;m0=n2&(MK^u1);m1=n2&u1;m2=y2&(MK^u1);m3=y2&u1
   lo=(m0&L16)|((m3>>16)&L16)|(((m1&L16)<<16)|(m0&H16));hi=(m2&L16)|((m1>>16)&L16)|(((m3&L16)<<16)|(m2&H16))
   if u_==0:
    for mk,sh_,m0_ in zip(ms,(8,4,2,1),M0):z_=MK^mk;lo=(lo&mk)|(((lo|((lo>>sh_)&m0_))&m0_)&z_);hi=(hi&mk)|(((hi|((hi>>sh_)&m0_))&m0_)&z_)
   else:
    for mk,sh_,m0_,m1_ in zip(ms,(8,4,2,1),M0,M1):z_=MK^mk;lo=(lo&z_)|(((lo|((lo&m0_)<<sh_))&m1_)&mk);hi=(hi&z_)|(((hi|((hi&m0_)<<sh_))&m1_)&mk)
   return lo,hi
  def cnt(al):
   c=0
   def fl(lo_,hi_,v_):
    nonlocal c
    if hi_-lo_==1: c+=1;return
    md=(lo_+hi_)>>1;sh_=(md-lo_)*33;lv=v_&((1<<sh_)-1);hv=v_>>sh_
    if lv: fl(lo_,md,lv)
    if hv: fl(md,hi_,hv)
   if al: fl(0,K,al)
   return c
  E=R<<16;O=0;c8=c12=0
  for b in range(12):
   b1,b2,p1,p2,bm,x0,x1,x6,x7,x2,x3,x4,x5=(((t<<16)-t) for t in(((v>>b)&R) for v in(c1,c2,d1,d2,rh,q0,q1,q6,q7,q2,q3,q4,q5)))
   ms=tuple(z|(z<<16) for z in(b1,b2,p1,p2))
   A0=x0|((L16^x0)&x1&((b1&l0f)|((L16^b1)&lf0)));B0=x6|((L16^x6)&x7&((p2&l55)|((L16^p2)&laa)))
   C0=L16^(x2|((L16^x2)&x3&((b2&l09)|((L16^b2)&l90))));D0=L16^(x4|((L16^x4)&x5&((p1&l33)|((L16^p1)&lcc))))
   l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1);lo=l0|l1;hi=h0|h1
   E=(lo&L16)|((hi&L16)<<16);O=((lo>>16)&L16)|(hi&H16)
   if b==7: c8=cnt(E|O)
   elif b==11: c12=cnt(E|O)
  return c8,c12,bf,rok
 p8,p12,bfp,rok=ra(rp,op,True);q8,q12,bfq,_=ra(rq,oq,False)
 return p8,q8,p12,q12,bfp+bfq,rok
def dl99(p,q,n):
 if p<=0 or q<=0: return 0.0,0.0
 pp,pq=p/float(n),q/float(n);rh=pp/pq
 return rh,rh*math.exp(-2.326347874*math.sqrt(((1.0-pp)/(pp*n))+((1.0-pq)/(pq*n))))
def et(sb,ti):
 nb=16 if ti==0 else 1;na=nb*256
 rp=hashlib.shake_256(hashlib.sha256(sb+EID+b"prod"+struct.pack(">Q",ti)).digest()).digest(na*32+64)
 rq=hashlib.shake_256(hashlib.sha256(sb+EID+b"qarm"+struct.pack(">Q",ti)).digest()).digest(na*64+64)
 p8=q8=p12=q12=bf=0;rok=1
 for bi in range(nb):
  a,b,c,d,e,f_=evb(rp,rq,bi*8192,bi*16384);p8+=a;q8+=b;p12+=c;q12+=d;bf+=e;rok&=f_
 r8,l8=dl99(p8,q8,na);r12,l12=dl99(p12,q12,na)
 obs={"n_arm":na,"prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(r8,5),"lcb99_lo8":round(l8,5),"prod_lo12":p12,"q_lo12":q12,"rho_lo12":round(r12,5),"lcb99_lo12":round(l12,5),"rch_exact_ok":rok,"n_bridge_fail":bf,"complete":1}
 if ti==0: obs["f16_card_exact"]=FT
 return obs
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":et(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in req.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_h4_f15_live] trials={len(out)} f16_tot={FT} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
