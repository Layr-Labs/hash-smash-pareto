import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;F=0xFFFF;HF=0xFFFF0000;EID=b"r45-p9-cg25-h4-f15-live-v4"
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7EABBE80;DW17=0x20C810A2;DW16=0xFFDFD000;DW15=0x0C03B9A8;DW14=0xBFFE7C41;DW9=0x0A47179E
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=CXA=0xA2140240;RW21=0x9F925B84;RW20=0xFD0C39AD;RW19=0x956A1434;W18B=0x435C9680;W17B=0x8F387479
MA20=0x22140240;A1_20=0x02000040;A2_20=0x20140200;ME21=0x00082200;E1_21=0x00000200;E2_21=0x00082000;ME20=E1_20=0x20040200;DE19=0x7FFFFE00
CG0M=0x58A91495;CG0V=0x50081084;CG2M=0x50A11494;CG2V=0x40001084;CG4M=0x40000200
K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6;K17=0xEFBE4786;K16=0xE49B69C1;K15=0xC19BF174;K14=0x9BDC06A7
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B)&M;KW20L=(K20+RW20)&M;KW20R=(K20+RW20+DW20)&M;K19R=(K19+DW19)&M;K18R=(K18+DW18)&M
N0_ARM=4096;NSUB_ARM=256
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def _build_f16_sampler():
 S0R=[0]*32
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if (y>>i)&1: S0R[i]|=1<<j
 shs=[];tot=0;cdf=[]
 def _solve_sheet(mw,vw,X,V):
  eqs=[]
  for b in range(32):
   if (mw>>b)&1: eqs.append((1<<b,(vw>>b)&1))
   if (X>>b)&1: eqs.append((S0R[b],(V>>b)&1))
  piv={}
  for msk,rhs in eqs:
   for c in sorted(piv.keys(),reverse=True):
    if (msk>>c)&1: msk^=piv[c][0];rhs^=piv[c][1]
   if msk==0:
    if rhs: return None
    continue
   hi=31
   while hi>=0 and not ((msk>>hi)&1): hi-=1
   piv[hi]=(msk,rhs)
  pcols=sorted(piv.keys())
  for i,c in enumerate(pcols):
   m,r=piv[c]
   for c2 in pcols[i+1:]:
    m2,r2=piv[c2]
    if (m2>>c)&1: piv[c2]=(m2^m,r2^r)
  base=0
  for c,(m,r) in piv.items():
   if r: base|=1<<c
  basis=[]
  for f in range(32):
   if f in piv: continue
   vec=1<<f
   for c,(m,r) in piv.items():
    if (m>>f)&1: vec|=1<<c
   basis.append(vec)
  return base,tuple(basis)
 def _gen_chains():
  res=[]
  for w12 in (0,1):
   if w12==0: st14=[(1<<12,0,1<<12,0)]
   else: st14=[(3<<12,1<<12,3<<12,0),(3<<12,3<<12,3<<12,1)]
   for m1,v1,d1,c14 in st14:
    if c14==1: seg1=[(m1,v1,d1,1)]
    else:
     seg1=[]
     for k in range(14,21):
      mm=m1|(((1<<(k-14+1))-1)<<14);vv=v1|(1<<k);dd=d1|(((1<<(k-14+1))-1)<<14);seg1.append((mm,vv,dd,1))
     mm=m1|(((1<<7)-1)<<14);dd=d1|(((1<<7)-1)<<14);seg1.append((mm,v1,dd,0))
    for ma,va,da,c21 in seg1:
     if c21==0: st22=[(ma,va,da,0)]
     else: st22=[(ma|(1<<21),va,da|(1<<21),0),(ma|(1<<21),va|(1<<21),da|(1<<21),1)]
     for m2,v2,d2,c22 in st22:
      if c22==1: res.append((m2,v2,d2))
      else:
       for k in range(22,32):
        mm=m2|(((1<<(k-22+1))-1)<<22);vv=v2|(1<<k);dd=d2|(((1<<(k-22+1))-1)<<22);res.append((mm,vv,dd))
       mm=m2|(((1<<10)-1)<<22);dd=d2|(((1<<10)-1)<<22);res.append((mm,v2,dd))
  return res
 for mw,vw,D in _gen_chains():
  X=s0(D);sm=(X+DW15)&M
  if sm&1: continue
  v0=sm>>1
  for V in (v0,v0|B):
   if V&(~X&M): continue
   sol=_solve_sheet(mw,vw,X,V)
   if sol is not None:
    base,bas=sol;sz=1<<len(bas);tot+=sz;cdf.append(tot);shs.append((base,bas))
 return tot,tuple(cdf),tuple(shs)
F16_TOT,F16_CDF,F16_SHS=_build_f16_sampler()
def draw_f16(rv):
 ix=bisect.bisect_right(F16_CDF,rv%F16_TOT);base,bas=F16_SHS[ix];w=base;z=rv>>22
 for bv in bas:
  if z&1: w^=bv
  z>>=1
 return w
def _mk_simd(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 return(K,R,sp(M),sp(F),sp(HF),
  tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555)),
  tuple(sp(x) for x in(0xFF00FF00,0xF0F0F0F0,0xCCCCCCCC,0xAAAAAAAA)),
  tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)))
SIMD256=_mk_simd(256)
def _eval_batch_simd(raw_p,raw_q,off_p,off_q,simd):
 K,R,MK,L16,H16,M0,M1,LM=simd;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 def _run_arm(raw,off,is_prod):
  q0=q1=q2=q3=q4=q5=q6=q7=c1=c2=d1=d2=rh=0;bf=0;rok=1
  for j in range(K):
   if is_prod:
    u0,u1,u2,u3,u4,u5,u6,u7=struct.unpack_from("<8I",raw,off+j*32)
    A20=(u0&(~(CXA|CG0M)&M))|(RAPM|CG0V);db=u1&(~MA20&M);AL19=db|A1_20;AR19=db|A2_20
    gb=u2&(~(ME21|CG2M)&M);EL20=gb|(E1_21|CG2V);ER20=gb|(E2_21|CG2V);hb=u3&(~ME20&M);EL19=hb|E1_20;ER19=hb
    ER18=u4|CG4M;EL18=(ER18+DE19)&M;AL18=u5;AR18=AL18^B
    def sb(a1,a,b,c,e1,e,f,g,kw):t=(a1-S0(a)-MAJ(a,b,c))&M;return(e1-t)&M,(t-S1(e)-CH(e,f,g)-kw)&M,t
    AL17,EL17,_=sb(A21,A20,AL19,AL18,E21,EL20,EL19,EL18,KW21L);AR17,ER17,_=sb(A21,A20,AR19,AR18,E21,ER20,ER19,ER18,KW21R)
    AL16,EL16,_=sb(A20,AL19,AL18,AL17,EL20,EL19,EL18,EL17,KW20L);AR16,ER16,_=sb(A20,AR19,AR18,AR17,ER20,ER19,ER18,ER17,KW20R)
    AL15,EL15,_=sb(AL19,AL18,AL17,AL16,EL19,EL18,EL17,EL16,(K19+RW19)&M);AR15,ER15,_=sb(AR19,AR18,AR17,AR16,ER19,ER18,ER17,ER16,(K19R+RW19)&M)
    AL14,EL14,_=sb(AL18,AL17,AL16,AL15,EL18,EL17,EL16,EL15,(K18+W18B)&M);AR14,ER14,_=sb(AR18,AR17,AR16,AR15,ER18,ER17,ER16,ER15,(K18R+W18B)&M)
    T17L=(AL17-S0(AL16)-MAJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MAJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
    T16L=(AL16-S0(AL15)-MAJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MAJ(AR15,AR14,AR13))&M;AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
    T15L=(AL15-S0(AL14)-MAJ(AL14,AL13,AL12))&M;T15R=(AR15-S0(AR14)-MAJ(AR14,AR13,AR12))&M;AL11=(EL15-T15L)&M;AR11=(ER15-T15R)&M
    T14L=(AL14-S0(AL13)-MAJ(AL13,AL12,AL11))&M;T14R=(AR14-S0(AR13)-MAJ(AR13,AR12,AR11))&M;AL10=(EL14-T14L)&M;AR10=(ER14-T14R)&M
    T13L=(AL13-S0(AL12)-MAJ(AL12,AL11,AL10))&M;T13R=(AR13-S0(AR12)-MAJ(AR12,AR11,AR10))&M
    CE13L=(T17L-S1(EL16)-CH(EL16,EL15,EL14)-K17)&M;CE13R=(CE13L+(T13R-T13L)+DW17+DW9)&M
    EL13=(CE13L-W17B)&M;ER13=(CE13R-W17B-DW17)&M;AL9=(EL13-T13L)&M;AR9=(ER13-T13R)&M
    if ((AR9-AL9)&M)!=DW9: bf+=1
    T12L=(AL12-S0(AL11)-MAJ(AL11,AL10,AL9))&M;T12R=(AR12-S0(AR11)-MAJ(AR11,AR10,AR9))&M
    CE12L=(T16L-S1(EL15)-CH(EL15,EL14,EL13)-K16)&M;w16=draw_f16((u7<<32)|u6)
   else:
    u=struct.unpack_from("<16I",raw,off+j*64)
    AL9=u[0];AR9=(AL9+DW9)&M;AL10,AR10,AL11,AR11,EL14,ER14,EL13,ER13,T15L,T12L,T12R,T14L,T14R,CE12L=u[1:15]
    w16=draw_f16((u[15]<<32)|u[0])
   if ((d0a(w16,DW16)+DW15)&M)!=0: bf+=1
   CE12R=(CE12L+(T12R-T12L)+DW16)&M;EL12=(CE12L-w16)&M;ER12=(CE12R-w16-DW16)&M
   AL8=(EL12-T12L)&M;AR8=(ER12-T12R)&M
   if AL8!=AR8: bf+=1
   if is_prod and j==0 and off==0:
    wt=u6;cel=T14L;cer=T14R;c1_=EL12&EL13;e1_=(~EL12)&M;c2_=ER12&ER13;e2_=(~ER12)&M
    rh_t=((c2_^(e2_&((cer-DW14-wt)&M)))-(c1_^(e1_&((cel-wt)&M))))&M;yt=d0a(wt,DW14);s1t=d1a(wt,DW14)
    st_w=(wt-(u7&0x7F))&M;hit=0
    for k in range(256):
     cw=(st_w+k)&M
     if ((((c2_^(e2_&((cer-DW14-cw)&M)))-(c1_^(e1_&((cel-cw)&M))))&M)==rh_t) and d0a(cw,DW14)==yt and d1a(cw,DW14)==s1t: hit=1;break
    rok&=hit
   T11L=(AL11-S0(AL10)-MAJ(AL10,AL9,AL8))&M;T11R=(AR11-S0(AR10)-MAJ(AR10,AR9,AL8))&M
   CE11L=(T15L-S1(EL14)-CH(EL14,EL13,EL12)-K15)&M;CE11R=(CE11L+(T11R-T11L)+DW15)&M
   ca=(CE11L-T11L)&M;rhs15=(((AR10-AL10)-(S0(AR9)-S0(AL9)))-((T14R-T14L)-(S1(ER13)-S1(EL13))-DW14))&M;ce1=(CE11R-DW15)&M;sh=j*33
   q0|=(AR9&AL8)<<sh;q1|=(AR9^AL8)<<sh;q2|=(AL9&AL8)<<sh;q3|=(AL9^AL8)<<sh
   q4|=(ER13&ER12)<<sh;q5|=(~ER13&M)<<sh;q6|=(EL13&EL12)<<sh;q7|=(~EL13&M)<<sh
   c1|=ca<<sh;c2|=ca<<sh;d1|=ce1<<sh;d2|=CE11L<<sh;rh|=rhs15<<sh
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
  def cnt_al(al):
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
   if b==7: c8=cnt_al(E|O)
   elif b==11: c12=cnt_al(E|O)
  return c8,c12,bf,rok
 p8,p12,bfp,rok=_run_arm(raw_p,off_p,True);q8,q12,bfq,_=_run_arm(raw_q,off_q,False)
 return p8,q8,p12,q12,bfp+bfq,rok
def _delta_lcb99(p_cnt,q_cnt,n_arm):
 if p_cnt<=0 or q_cnt<=0: return 0.0,0.0
 pp=p_cnt/float(n_arm);pq=q_cnt/float(n_arm);rho=pp/pq
 se2=((1.0-pp)/(pp*n_arm))+((1.0-pq)/(pq*n_arm))
 return rho,rho*math.exp(-2.326347874*math.sqrt(se2))
def _eval_trial(seed_b,ti):
 nb=16 if ti==0 else 1;n_arm=nb*256
 rtp=hashlib.sha256(seed_b+EID+b"prod"+struct.pack(">Q",ti)).digest()
 rtq=hashlib.sha256(seed_b+EID+b"qarm"+struct.pack(">Q",ti)).digest()
 raw_p=hashlib.shake_256(rtp).digest(n_arm*32+64);raw_q=hashlib.shake_256(rtq).digest(n_arm*64+64)
 p8=q8=p12=q12=bf=0;rok=1
 for bi in range(nb):
  a,b,c,d,e,f_=_eval_batch_simd(raw_p,raw_q,bi*256*32,bi*256*64,SIMD256)
  p8+=a;q8+=b;p12+=c;q12+=d;bf+=e;rok&=f_
 rho8,lcb8=_delta_lcb99(p8,q8,n_arm);rho12,lcb12=_delta_lcb99(p12,q12,n_arm)
 obs={"n_arm":n_arm,"prod_lo8":p8,"q_lo8":q8,"rho_lo8":round(rho8,5),"lcb99_lo8":round(lcb8,5),
      "prod_lo12":p12,"q_lo12":q12,"rho_lo12":round(rho12,5),"lcb99_lo12":round(lcb12,5),
      "rch_exact_ok":rok,"n_bridge_fail":bf,"complete":1}
 if ti==0:
  obs["f16_card_exact"]=F16_TOT
 return obs
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(sb,ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_h4_f15_live] trials={len(out)} f16_tot={F16_TOT} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
