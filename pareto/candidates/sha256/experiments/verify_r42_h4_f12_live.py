import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;B=0x80000000;F=0xFFFF;HF=0xFFFF0000;EID=b"r42-b31-h4-f12-live-v3"
DW13=0xFFDFD000;DW12=0x0C03B9A8;DW11=0xBFFE7C41;DW6=0x81544080;K12=0x72BE5D74;K11=0x550C7DC3;FX=0x5A3C96E1;CAP12=32;NT=512
C0=(0xFF00FF00FF00FF,0xF0F0F0F0F0F0F0F,0x3333333333333333,0x5555555555555555)
C1=(0xFF00FF00FF00FF00,0xF0F0F0F0F0F0F0F0,0xCCCCCCCCCCCCCCCC,0xAAAAAAAAAAAAAAAA)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M;d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
is12=lambda w:((d0a(w,DW12)+DW11-B)&M)==0;is12x=lambda w:((d0a(w^FX,DW12)+DW11-B)&M)==0
def _bf13():
 SR=[0]*32
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if(y>>i)&1:SR[i]|=1<<j
 sh=[];tot=0;cd=[]
 def slv(mw,vw,X,V):
  pv={}
  for msk,rhs in([(1<<b,(vw>>b)&1) for b in range(32) if(mw>>b)&1]+[(SR[b],(V>>b)&1) for b in range(32) if(X>>b)&1]):
   for c in sorted(pv,reverse=True):
    if(msk>>c)&1:msk^=pv[c][0];rhs^=pv[c][1]
   if not msk:
    if rhs:return None
    continue
   h=31
   while not((msk>>h)&1):h-=1
   pv[h]=(msk,rhs)
  pc=sorted(pv)
  for i,c in enumerate(pc):
   m,r=pv[c]
   for c2 in pc[i+1:]:
    m2,r2=pv[c2]
    if(m2>>c)&1:pv[c2]=(m2^m,r2^r)
  bs=0
  for c,(m,r) in pv.items():
   if r:bs|=1<<c
  ba=[]
  for f in range(32):
   if f in pv:continue
   v=1<<f
   for c,(m,r) in pv.items():
    if(m>>f)&1:v|=1<<c
   ba.append(v)
  return bs,tuple(ba)
 rs=[]
 for w12 in(0,1):
  for m1,v1,d1,c14 in([(1<<12,0,1<<12,0)] if w12==0 else[(3<<12,1<<12,3<<12,0),(3<<12,3<<12,3<<12,1)]):
   s1=[(m1,v1,d1,1)] if c14 else[(m1|(((1<<(k-13))-1)<<14),v1|(1<<k),d1|(((1<<(k-13))-1)<<14),1) for k in range(14,21)]+[(m1|(127<<14),v1,d1|(127<<14),0)]
   for ma,va,da,c21 in s1:
    for m2,v2,d2,c22 in([(ma,va,da,0)] if not c21 else[(ma|(1<<21),va,da|(1<<21),0),(ma|(1<<21),va|(1<<21),da|(1<<21),1)]):
     if c22:rs.append((m2,v2,d2))
     else:
      for k in range(22,32):mm=((1<<(k-21))-1)<<22;rs.append((m2|mm,v2|(1<<k),d2|mm))
      rs.append((m2|(1023<<22),v2,d2|(1023<<22)))
 for mw,vw,D in rs:
  X=s0(D);sm=(X+DW12)&M
  if sm&1:continue
  v0=sm>>1
  for V in(v0,v0|B):
   if V&(~X&M):continue
   s=slv(mw,vw,X,V)
   if s:tot+=1<<len(s[1]);cd.append(tot);sh.append(s)
 return tot,tuple(cd),tuple(sh)
F13T,F13C,F13S=_bf13()
def df13(rv):
 b,ba=F13S[bisect.bisect_right(F13C,rv%F13T)];w=b;z=rv>>22
 for bv in ba:
  if z&1:w^=bv
  z>>=1
 return w
def _st(a,b,c,d,bm):p1=a^b;g1=a&b;p2=c^d;g2=c&d;s=p1^p2;z=p1&p2;k1=g1^g2^z;k2=(g1&g2)|(z&(g1^g2));po=(s^bm)&F;gs=(~s&bm)&F;return po,(k1^gs)&F,(k2^(~k1&gs))&F
def _bu(E,O,a,b,c,d,bm,fs,u):
 po,t1,t2=_st(a,b,c,d,bm);p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);iO=O&p3;ac=(E&(M^p3))|iO;u1=t13^iO;u2=t23^(t13&iO)
 n2=ac&(M^u2);y2=ac&u2;m0=n2&(M^u1);m1=n2&u1;m2=y2&(M^u1);m3=y2&u1
 nx=((m0&F)|(m3>>16)|(((m1&F)<<16)|(m0&HF)))|(((m2&F)|(m1>>16)|(((m3&F)<<16)|(m2&HF)))<<32)
 if u==0:
  for f,sh,m in zip(fs,(8,4,2,1),C0):
   if not f:nx=(nx|(nx>>sh))&m
 else:
  for f,sh,m in zip(fs,(8,4,2,1),C1):
   if f:nx=(nx|(nx<<sh))&m
 return nx
def _br(v,a,b,c,d,bm,fs,u):
 if u==0:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C0[::-1]):
   if not f:t=v&m;v=t|(t<<sh)
 else:
  for f,sh,m in zip(fs[::-1],(1,2,4,8),C1[::-1]):
   if f:t=v&m;v=t|(t>>sh)
 po,t1,t2=_st(a,b,c,d,bm);v0=v&F;v1=(v>>16)&F;v2=(v>>32)&F;v3=(v>>48)&F
 m0=(~t2&~t1)&F;m1=(~t2&t1)&F;m2=(t2&~t1)&F;m3=(t2&t1)&F
 c0=(~po&F)&((v0&m0)|(v1&m1)|(v2&m2)|(v3&m3));md=(v1&m0)|(v2&m1)|(v3&m2)|(v0&m3)
 return c0|((po&md)<<16)|(((~po&F)&md)<<32)|((po&((v2&m0)|(v3&m1)|(v0&m2)|(v1&m3)))<<48)
def _ab(w,b):
 q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,r=w;fs=((c1>>b)&1,(c2>>b)&1,(d1>>b)&1,(d2>>b)&1);bm=F if(r>>b)&1 else 0
 x1=F if(q1>>b)&1 else 0;A0=F if(q0>>b)&1 else(x1&(0xFF if fs[0] else 0xFF00))
 x2=F if(q7>>b)&1 else 0;B0=F if(q6>>b)&1 else(x2&(0x5555 if fs[3] else 0xAAAA))
 x3=F if(q3>>b)&1 else 0;C0=(~(F if(q2>>b)&1 else(x3&(0xF0F if fs[1] else 0xF0F0))))&F
 x4=F if(q5>>b)&1 else 0;D0=(~(F if(q4>>b)&1 else(x4&(0x3333 if fs[2] else 0xCCCC))))&F
 return A0,B0,C0,D0,x1,x2,x3,x4,bm,fs
def _sc(cur,w,b):
 A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b);E=(cur&F)|((cur>>16)&HF);O=((cur>>16)&F)|((cur>>32)&HF)
 return _bu(E,O,A0,B0,C0,D0,bm,fs,0)|_bu(E,O,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1)
def _ex(w):
 cur=1<<32;rc=[cur]+[0]*32;vl=[0]*33
 for b in range(32):
  cur=_sc(cur,w,b);rc[b+1]=cur
  if not cur:return 0,0,0,[]
 vn=rc[32];vl[32]=vn
 for b in range(31,-1,-1):
  A0,B0,C0,D0,x1,x2,x3,x4,bm,fs=_ab(w,b);vn=rc[b]&(_br(vn,A0,B0,C0,D0,bm,fs,0)|_br(vn,A0^x1,B0^x2,C0^x3,D0^x4,bm,fs,1));vl[b]=vn
 if(vl[0]&(1<<32))==0:return 0,0,0,[]
 q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,r=w;sp=acc=vis=it=nx=hc=0;sk=[2]+[0]*32;f12=[]
 while it<524288 and sp>=0:
  it+=1
  if sp==32:
   if vis>=65536:hc=1;break
   vis+=1;w12=(-acc)&M
   if is12(w12):f12.append(w12)
   if is12x(w12):nx+=1
   sp-=1;acc=(acc<<1)&M;continue
  pk=sk[sp];u=pk>>6
  if u>=2:
   sp-=1
   if sp>=0:acc=(acc<<1)&M
   continue
  s=pk&63;sk[sp]=((u+1)<<6)|s
  s1=((c1>>sp)&1)+u+((s>>5)&1);s2=((c2>>sp)&1)+u+((s>>4)&1);e1=((d1>>sp)&1)+u+((s>>3)&1);e2=((d2>>sp)&1)+u+((s>>2)&1)
  su=6+(s&3)+(((q0>>sp)&1)^(((q1>>sp)&1)&(s1&1)))+(((q6>>sp)&1)^(((q7>>sp)&1)&(e2&1)))-(((q2>>sp)&1)^(((q3>>sp)&1)&(s2&1)))-(((q4>>sp)&1)^(((q5>>sp)&1)&(e1&1)))-((r>>sp)&1)
  if(su&1)==0:
   nc=((su>>1)-2)&3;ln=((s1>>1)<<3)|((s2>>1)<<2)|((e1>>1)<<1)|(e2>>1)
   if(vl[sp+1]>>((nc<<4)|ln))&1:sp+=1;sk[sp]=(ln<<2)|nc;acc=(acc>>1)|(u<<31)
 if sp>=0:hc=1
 return 1,hc,nx,f12
def _msd(K):
 R=((1<<(33*K))-1)//((1<<33)-1);sp=lambda c:R*(c&M)
 return(K,R,sp(M),sp(F),sp(HF),tuple(sp(x) for x in(0xFF00FF,0xF0F0F0F,0x33333333,0x55555555)),tuple(sp(x) for x in(0xFF00FF00,0xF0F0F0F0,0xCCCCCCCC,0xAAAAAAAA)),tuple(sp(x) for x in(0xFF,0xFF00,0xF0F,0xF0F0,0x3333,0xCCCC,0x5555,0xAAAA)))
SIMD=_msd(NT)
def _ev(sb,ti):
 K,R,MK,L16,H16,M0,M1,LM=SIMD;l0f,lf0,l09,l90,l33,lcc,l55,laa=LM
 raw=hashlib.shake_256(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()).digest(K*64+64)
 q0=q1=q2=q3=q4=q5=q6=q7=c1=c2=d1=d2=rh=0;ctx=[];bf=0
 for j in range(K):
  u=struct.unpack_from("<16I",raw,j*64);aL6=u[0];aR6=(aL6+DW6)&M;aL7,aR7,aL8,aR8,eL1,eR1,eL0,eR0,t2L,t9L,t9R,t1L,t1R,c9L=u[1:15]
  w13=df13((u[15]<<32)|u[0])
  if((d0a(w13,DW13)+DW12)&M)!=0:bf+=1
  c9R=(c9L+(t9R-t9L)+DW13)&M;eL9=(c9L-w13)&M;eR9=(c9R-w13-DW13)&M;aL5=(eL9-t9L)&M;aR5=(eR9-t9R)&M
  if aL5!=aR5:bf+=1
  t8L=(aL8-S0(aL7)-MAJ(aL7,aL6,aL5))&M;t8R=(aR8-S0(aR7)-MAJ(aR7,aR6,aR5))&M
  c8L=(t2L-S1(eL1)-CH(eL1,eL0,eL9)-K12)&M;c8R=(c8L+(t8R-t8L)+DW12)&M;ca=(c8L-t8L)&M
  r12=(((aR7-aL7)-(S0(aR6)-S0(aL6)))-((t1R-t1L)-(S1(eR0)-S1(eL0))-DW11))&M;ce1=(c8R-DW12)&M;sh=j*33
  q0|=(aR6&aR5)<<sh;q1|=(aR6^aR5)<<sh;q2|=(aL6&aL5)<<sh;q3|=(aL6^aL5)<<sh
  q4|=(eR0&eR9)<<sh;q5|=(~eR0&M)<<sh;q6|=(eL0&eL9)<<sh;q7|=(~eL0&M)<<sh
  c1|=ca<<sh;c2|=ca<<sh;d1|=ce1<<sh;d2|=c8L<<sh;rh|=r12<<sh
  ctx.append((aL6,aR6,aL7,aR7,aL5,eL0,eR0,eL9,eR9,t8L,t8R,t1L,t1R,c8L,c8R))
 def stu(E,O,A,B_,C,D,bm,ms,u_):
  p1=A^B_;g1=A&B_;p2=C^D;g2=C&D;s_=p1^p2;z=p1&p2;k1=g1^g2^z;k2=(g1&g2)|(z&(g1^g2))
  po=(s_^bm)&L16;gs=(L16^s_)&bm;t1=(k1^gs)&L16;t2=(k2^((L16^k1)&gs))&L16
  p3=po|(po<<16);t13=t1|(t1<<16);t23=t2|(t2<<16);iO=O&p3;ac=(E&(MK^p3))|iO;u1=t13^iO;u2=t23^(t13&iO)
  n2=ac&(MK^u2);y2=ac&u2;m0=n2&(MK^u1);m1=n2&u1;m2=y2&(MK^u1);m3=y2&u1
  lo=(m0&L16)|((m3>>16)&L16)|(((m1&L16)<<16)|(m0&H16));hi=(m2&L16)|((m1>>16)&L16)|(((m3&L16)<<16)|(m2&H16))
  if u_==0:
   for mk,sh_,m0_ in zip(ms,(8,4,2,1),M0):z_=MK^mk;lo=(lo&mk)|(((lo|((lo>>sh_)&m0_))&m0_)&z_);hi=(hi&mk)|(((hi|((hi>>sh_)&m0_))&m0_)&z_)
  else:
   for mk,sh_,m0_,m1_ in zip(ms,(8,4,2,1),M0,M1):z_=MK^mk;lo=(lo&z_)|(((lo|((lo&m0_)<<sh_))&m1_)&mk);hi=(hi&z_)|(((hi|((hi&m0_)<<sh_))&m1_)&mk)
  return lo,hi
 E=R<<16;O=0
 for b in range(14):
  b1,b2,p1,p2,bm,x0,x1,x6,x7,x2,x3,x4,x5=(((t<<16)-t) for t in(((v>>b)&R) for v in(c1,c2,d1,d2,rh,q0,q1,q6,q7,q2,q3,q4,q5)))
  ms=tuple(z|(z<<16) for z in(b1,b2,p1,p2))
  A0=x0|((L16^x0)&x1&((b1&l0f)|((L16^b1)&lf0)));B0=x6|((L16^x6)&x7&((p2&l55)|((L16^p2)&laa)))
  C0=L16^(x2|((L16^x2)&x3&((b2&l09)|((L16^b2)&l90))));D0=L16^(x4|((L16^x4)&x5&((p1&l33)|((L16^p1)&lcc))))
  l0,h0=stu(E,O,A0,B0,C0,D0,bm,ms,0);l1,h1=stu(E,O,A0^x1,B0^x7,C0^x3,D0^x5,bm,ms,1);lo=l0|l1;hi=h0|h1
  E=(lo&L16)|((hi&L16)<<16);O=((lo>>16)&L16)|(hi&H16)
 eq_ex=f12_r=f12_t=c32_s=c32_sq=f12_x=nc=0;al=E|O
 if al:
  hs=[]
  def fl(lo_,hi_,v_):
   if hi_-lo_==1:hs.append(lo_);return
   md=(lo_+hi_)>>1;sh_=(md-lo_)*33;lv=v_&((1<<sh_)-1);hv=v_>>sh_
   if lv:fl(lo_,md,lv)
   if hv:fl(md,hi_,hv)
  fl(0,K,al)
  for ix in hs:
   sh_=ix*33;ei=(E>>sh_)&M;oi=(O>>sh_)&M;c=(ei&F)|((oi&F)<<16)|((ei>>16)<<32)|((oi>>16)<<48)
   w=tuple((v>>sh_)&M for v in(q0,q1,q2,q3,q4,q5,q6,q7,c1,c2,d1,d2,rh))
   for b in range(14,32):
    c=_sc(c,w,b)
    if not c:break
   if not c:continue
   ok,hc,nx,f12s=_ex(w)
   if ok:
    eq_ex+=1;nc+=hc;f12_x+=nx
    if f12s:
     h0=len(f12s);f12_r+=h0;f12_t+=1
     if not hc:c32=CAP12 if h0>CAP12 else h0;c32_s+=c32;c32_sq+=c32*c32
     aL6,aR6,aL7,aR7,aL5,eL0,eR0,eL9,eR9,t8L,t8R,t1L,t1R,c8L,c8R=ctx[ix]
     for w12 in f12s[:CAP12]:
      eL8=(c8L-w12)&M;eR8=(c8R-w12-DW12)&M;aL4=(eL8-t8L)&M;aR4=(eR8-t8R)&M
      if aL4!=aR4:bf+=1
      t7L=(aL7-S0(aL6)-MAJ(aL6,aL5,aL4))&M;t7R=(aR7-S0(aR6)-MAJ(aR6,aL5,aR4))&M
      c7L=(t1L-S1(eL0)-CH(eL0,eL9,eL8)-K11)&M;c7R=(t1R-S1(eR0)-CH(eR0,eR9,eR8)-K11)&M
      if((c7R-t7R-DW11)-(c7L-t7L))&M:bf+=1
 obs={"n_tid":K,"n_f13":K,"n_eq12_ex":eq_ex,"n_f12_root":f12_r,"n_f12_tid":f12_t,"n_f12_c32":c32_s,"sum_f12_c32_sq":c32_sq,"n_f12_xor":f12_x,"n_cap":nc,"n_bridge_fail":bf,"complete":1}
 if ti==0:
  n5=500000000.0;s1=14338.0;s2=191992.0;mu=s1/n5;vr=(s2-s1*mu)/(n5-1.0);lg=math.log(200.0)
  obs["f13_card_exact"]=F13T;obs["c32_eb99_b"]=round(-math.log2(mu-(math.sqrt(2.0*vr*lg/n5)+7.0*32.0*lg/(3.0*(n5-1.0)))),6)
 return obs
def main():
 t0=time.perf_counter();out=[]
 for tr in json.loads(sys.stdin.read()).get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)))
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_ev(bytes.fromhex(str(tr["seed"])),ti)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h4_f12_live] trials={len(out)} f13_tot={F13T} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
