import hashlib,json,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;PIN16=0x00010000;EID=b"r45-v8-sha256ctr-h8-h10-census"
RCA=0x0A44EDD1;RCE=0x0A44EDD1;CX=0xA2140240;RW21=0x97CF146F;RW20=0x1108A00A;RW19=0x0003B055;RW18=0x9D5A24E4
DW20=0xEEFFE000;DW19=0x09FE0000;DW18=0x7ED3B980;DW17=0x9783F008;DW9=0x8FC54466
MA20=0x22140240;A1=0x02000040;A2=0x20140200;ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C2M=0x50A11494;C4M=0x40000200;K21=0x4A7484AA;K20=0x2DE92C6F;K19=0x240CA1CC;K18=0x0FC19DC6
A21=(RCA+RW21)&M;E21=(RCE+RW21)&M;KW21L=(K21+RW21)&M;KW21R=(K21+RW21+B)&M;K20R=(K20+DW20)&M;K19R=(K19+DW19)&M
KW18L0=(K18+RW18)&M;KW18R0=(K18+RW18+DW18)&M;KW18L1=(K18+(RW18^8))&M;KW18R1=(K18+(RW18^8)+DW18)&M
WLO=(0x80000002,0x00000040,0x00000100,0x00000200,0x00004000);WHI=(0x040a0000,0x00040000,0x02000000,0x08000000,0x20000000)
B15=(0x00200015,0x00000002,0x00000008,0x00000020,0x00811040,0x00000080,0x20100100,0x00000200,0x80084400,0x00000800,0x10002000,0x00040000,0x00400000,0x05000000,0x40000000)
PIV=(0,1,3,5,6,7,8,9,10,11,13,18,22,24,30)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K64=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def _ic():
 A=[0]*32;Bm=[1<<r for r in range(32)]
 for c in range(32):
  y=s0(1<<c)
  for r in range(32):
   if (y>>r)&1: A[r]|=1<<c
 for c in range(32):
  p=c
  while not ((A[p]>>c)&1): p+=1
  A[c],A[p]=A[p],A[c];Bm[c],Bm[p]=Bm[p],Bm[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];Bm[r]^=Bm[c]
 return tuple(sum(((Bm[r]>>c)&1)<<r for r in range(32)) for c in range(32))
IC=_ic()
def inv16(y):
 r=0
 for b in range(32):
  if (y>>b)&1: r^=IC[b]
 return r&0xFFFF
def ctr_blk(coins,c0):
 W=list(coins)+[c0&M,(c0>>32)&M,0,0,0,0,0,0]
 for t in range(16,64): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 a,b,c,d,e,f,g,h=IV
 for r in range(64):
  t1=(h+S1(e)+CH(e,f,g)+K64[r]+W[r])&M;t2=(S0(a)+MJ(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return tuple((IV[i]+v)&M for i,v in enumerate((a,b,c,d,e,f,g,h)))
G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def BS(k,u,i):x=BX(k,i);return BX(x,u),BX(i,BA(x^1,BX(u,i)))
def BF(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def gs0(o,w):
 u=w&1;eL=BX(o[0]&1,u);b0=BA((o[0]&1)^1,u);eR=BX(o[1]&1,u);b1=BA((o[1]&1)^1,u);aL=BX(o[2]&1,u);b2=BA((o[2]&1)^1,u);aR=BX(o[3]&1,u);b3=BA((o[3]&1)^1,u)
 mL=BA(o[6]&1,eL);dL=BX(o[4]&1,mL);b4=BA((o[4]&1)^1,mL);mR=BA(o[7]&1,eR);dR=BX(o[5]&1,mR);b5=BA((o[5]&1)^1,mR)
 tL=BX(dL,o[8]&1);L0=BA(dL,o[8]&1);xL=BA(o[10]&1,aL);pL=BX(tL,xL);L1=BA(tL,xL)
 tR=BX(dR,o[9]&1);R0=BA(dR,o[9]&1);xR=BA(o[11]&1,aR);pR=BX(tR,xR);R1=BA(tR,xR)
 cL=BX(dL,BA(o[14]&1,BX(eL,dL)));cR=BX(dR,BA(o[15]&1,BX(eR,dR)))
 a2L=o[12]&1;a2R=o[13]&1;mL=BX(BA(a2L,aL),BA(BX(a2L,aL),pL));mR=BX(BA(a2R,aR),BA(BX(a2R,aR),pR))
 s0_,k0=BF(mR,cL,mL^1);s1_,k1=BF(s0_,cR^1,o[16]&1);return s1_,(b0,b1,b2,b3,b4,b5,L0,L1,R0,R1,k0,k1)
def gs1(o,cs,u,b):
 b0,b1,b2,b3,b4,b5,L0,L1,R0,R1,c0,c1,c2=cs
 eL,b0=BS((o[0]>>b)&1,u,b0);eR,b1=BS((o[1]>>b)&1,u,b1);aL,b2=BS((o[2]>>b)&1,u,b2);aR,b3=BS((o[3]>>b)&1,u,b3)
 dL,b4=BS((o[4]>>b)&1,BA((o[6]>>b)&1,eL),b4);dR,b5=BS((o[5]>>b)&1,BA((o[7]>>b)&1,eR),b5)
 tL,L0=BF(dL,(o[8]>>b)&1,L0);pL,L1=BF(tL,BA((o[10]>>b)&1,aL),L1);tR,R0=BF(dR,(o[9]>>b)&1,R0);pR,R1=BF(tR,BA((o[11]>>b)&1,aR),R1)
 cL=BX(dL,BA((o[14]>>b)&1,BX(eL,dL)));cR=BX(dR,BA((o[15]>>b)&1,BX(eR,dR)))
 a2L=(o[12]>>b)&1;a2R=(o[13]>>b)&1;mL=BX(BA(a2L,aL),BA(BX(a2L,aL),pL));mR=BX(BA(a2R,aR),BA(BX(a2R,aR),pR))
 s0_,k0=BF(mR,cL,mL^1);s1_,k1=BF(s0_,cR^1,(o[16]>>b)&1);cb=BX(c0,s1_);gc=G[0]
 sc,k2=BF(k0,k1,c0);n0=BX(c1,sc);c1,c2=BF(c2,k2,BA(c1,sc))
 return cb,gc,(b0,b1,b2,b3,b4,b5,L0,L1,R0,R1,n0,c1,c2)
def ev_tree(u,nwl,dk):
 A20=(u[0]&(~(CX|C0M)&M))|CX;db=u[1]&(~MA20&M);AL19=db|A1;AR19=db|A2;gb=u[2]&(~(ME21|C2M)&M);EL20=gb|E1;ER20=gb|E2
 ER18=u[4]|C4M;EL18=(ER18+DE19)&M;AL18=(u[5]&(~PIN16&M))|(AL19&PIN16);AR18=AL18^B;hb=((u[3]&(~PIN16&M))|(EL18&PIN16))&(~ME20&M);EL19=hb|ME20;ER19=hb
 a21s=(A21-S0(A20))&M;T21L=(a21s-MJ(A20,AL19,AL18))&M;T21R=(a21s-MJ(A20,AR19,AR18))&M;AL17=(E21-T21L)&M;AR17=(E21-T21R)&M
 T20L=(A20-S0(AL19)-MJ(AL19,AL18,AL17))&M;T20R=(A20-S0(AR19)-MJ(AR19,AR18,AR17))&M;AL16=(EL20-T20L)&M;AR16=(ER20-T20R)&M
 T19L=(AL19-S0(AL18)-MJ(AL18,AL17,AL16))&M;T19R=(AR19-S0(AR18)-MJ(AR18,AR17,AR16))&M;AL15=(EL19-T19L)&M;AR15=(ER19-T19R)&M
 T18L=(AL18-S0(AL17)-MJ(AL17,AL16,AL15))&M;T18R=(AR18-S0(AR17)-MJ(AR17,AR16,AR15))&M
 EL17=(T21L-S1(EL20)-CH(EL20,EL19,EL18)-KW21L)&M;ER17=(T21R-S1(ER20)-CH(ER20,ER19,ER18)-KW21R)&M;AL14=(EL18-T18L)&M;AR14=(ER18-T18R)&M
 T17L=(AL17-S0(AL16)-MJ(AL16,AL15,AL14))&M;T17R=(AR17-S0(AR16)-MJ(AR16,AR15,AR14))&M;AL13=(EL17-T17L)&M;AR13=(ER17-T17R)&M
 T16L=(AL16-S0(AL15)-MJ(AL15,AL14,AL13))&M;T16R=(AR16-S0(AR15)-MJ(AR15,AR14,AR13))&M
 CE16Lo=(T20L-S1(EL19)-CH(EL19,EL18,EL17)-K20)&M;CE16Ro=(T20R-S1(ER19)-CH(ER19,ER18,ER17)-K20R)&M
 T15sL=(AL15-S0(AL14))&M;T15sR=(AR15-S0(AR14))&M;c15sL=(T19L-K19-S1(EL18)-(EL18&EL17))&M;c15sR=(T19R-K19R-S1(ER18)-(ER18&ER17))&M
 n8L=(~EL18)&M;n8R=(~ER18)&M;n7L=(~EL17)&M;n7R=(~ER17)&M
 c4L0=(T18L-KW18L0-S1(EL17))&M;c4R0=(T18R-KW18R0-S1(ER17))&M;c4L1=(T18L-KW18L1-S1(EL17))&M;c4R1=(T18R-KW18R1-S1(ER17))&M
 bAL=(S0(AL13)-AL14)&M;bAR=(S0(AR13)-AR14)&M;bdo=((T17R-T17L)-(DW9+DW17)-(AR13-AL13))&M
 ob1=ob3=ob17=oq=op=ox=oe=0;ek=1
 def mkc(eL,eR,aL,aR):
  a1=AL13&aL;x1=AL13^aL;a2=AR13&aR;x2=AR13^aR;tL=(T15sL-(a1^(x1&AL14)))&M;tR=(T15sR-(a2^(x2&AR14)))&M
  pL=(c15sL-(n8L&eL))&M;pR=(c15sR-(n8R&eR))&M;qL=(pL-tL)&M;qR=(pR-tR)&M
  return(pL,pR,qL,qR,(c4L0-(EL17&eL))&M,(c4R0-(ER17&eR))&M,(c4L1-(EL17&eL))&M,(c4R1-(ER17&eR))&M,(bAL+a1)&M,(bAR+a2)&M,x1,x2,eL,eR,aL,aR)
 def ev(c,bh,bd,w):
  pL,pR,qL,qR,fL0,fR0,fL1,fR1,gL,gR,xL,xR,eL,eR,aL,aR=c;fL,fR=(fL1,fR1) if bh else(fL0,fR0)
  e5L=(pL-w)&M;e5R=(pR-w)&M;a1L=(qL-w)&M;a1R=(qR-w)&M;e4L=(fL-(n7L&e5L))&M;e4R=(fR-(n7R&e5R))&M
  a0L=(e4L+gL+(xL&a1L))&M;a0R=(e4R+gR+(xR&a1R))&M
  return((MJ(aR,a1R,a0R)-MJ(aL,a1L,a0L))+(CH(eL,e5L,e4L)-CH(eR,e5R,e4R))+bd)&M
 for il in range(nwl):
  wl=RW20
  for bi in range(5):
   if (il>>bi)&1: wl^=WLO[bi]
  eL0=(CE16Lo-wl)&M;eR0=(CE16Ro-wl)&M;aL0=(eL0-T16L)&M;aR0=(eR0-T16R)&M;c0=mkc(eL0,eR0,aL0,aR0)
  for ih3 in range(8):
   wb0=wl
   for bi in range(3):
    if (ih3>>bi)&1: wb0^=WHI[bi]
   eL=(CE16Lo-wb0)&M;eR=(CE16Ro-wb0)&M;bd0=(bdo+(S1(eL)-S1(eR))+(S0((eR-T16R)&M)-S0((eL-T16L)&M)))&M;ok1=[]
   for w0 in(0x0003B055,0x0023B040):
    er0=ev(c0,0,bd0,w0)
    if (er0&1)==0:
     op+=1
     for dw1 in(0,2):
      w1=w0^dw1;er1=er0 if dw1==0 else ev(c0,0,bd0,w1)
      if (er1&3)==0: ok1.append(w1)
   if not ok1: continue
   ob1+=1
   for f27 in(0,1):
    wb27=wb0^(WHI[3] if f27 else 0);eL7=(CE16Lo-wb27)&M;eR7=(CE16Ro-wb27)&M;bd7=(bdo+(S1(eL7)-S1(eR7))+(S0((eR7-T16R)&M)-S0((eL7-T16L)&M)))&M
    o0=[];o1=[]
    for w1 in ok1:
     ox+=1
     if (ev(c0,0,bd7,w1)&7)==0:
      oq+=1
      for dw3 in(0,8):
       w3=w1^dw3
       if (ev(c0,0,bd7,w3)&15)==0: o0.append(w3)
       if (ev(c0,1,bd7,w3)&15)==0: o1.append(w3)
    if not (o0 or o1): continue
    ob3+=1
    for f29 in(0,1):
     wb=wb27^(WHI[4] if f29 else 0);eLf=(CE16Lo-wb)&M;eRf=(CE16Ro-wb)&M;aLf=(eLf-T16L)&M;aRf=(eRf-T16R)&M
     bdf=(bdo+(S1(eLf)-S1(eRf))+(S0(aRf)-S0(aLf)))&M;hc=None
     for bh,sds in((0,o0),(1,o1)):
      if not sds: continue
      stk=[]
      for w3 in sds:
       ox+=1
       if (ev(c0,bh,bdf,w3)&31)==0: stk.append((3,w3))
      while stk:
       lv,w9=stk.pop();bf=PIV[lv];bt=PIV[lv+1] if lv<14 else 32;op+=1
       for br in(0,1):
        cw=w9^(B15[lv] if br else 0);er=ev(c0 if lv<11 else hc,bh,bdf,cw)
        if (er>>bf)&1: continue
        ok=1
        for bx in range(bf+1,bt):
         if bx==17:
          if hc is None: hc=mkc(eLf,eRf,aLf,aRf);ob17+=1
          er=ev(hc,bh,bdf,cw)
         ox+=1
         if (er>>bx)&1: ok=0;break
        if ok:
         if lv==14: oe+=1
         else: stk.append((lv+1,cw))
 if dk:
  eL0=(CE16Lo-RW20)&M;eR0=(CE16Ro-RW20)&M;aL0=(eL0-T16L)&M;aR0=(eR0-T16R)&M;c0=mkc(eL0,eR0,aL0,aR0)
  bd0=(bdo+(S1(eL0)-S1(eR0))+(S0(aR0)-S0(aL0)))&M;erw=ev(c0,0,bd0,RW19)
  ov=(c0[0],c0[1],c0[2],c0[3],c0[4],c0[5],n7L,n7R,c0[8],c0[9],c0[10],c0[11],aL0,aR0,eL0,eR0,bd0)
  s1b,st0=gs0(ov,RW19)
  if s1b!=(erw&1): ek=0
  if (erw&1)==0:
   b0,b1,b2,b3,b4,b5,L0,L1,R0,R1,k0,k1=st0;sc=k0^k1;cc2=k0&k1;cs=(b0,b1,b2,b3,b4,b5,L0,L1,R0,R1,sc^1,cc2^sc,cc2&sc)
   for b in range(1,32):
    cb,_,cs=gs1(ov,cs,(RW19>>b)&1,b)
    if cb!=((erw>>b)&1): ek=0;break
    if cb: break
 return ob1,ob3,ob17,oq,op,ox,oe,ek
def p2s(coins,ti):
 acc=js=dr=l13=l16=0;k0=0x428a2f98;k1=0x71374491;c16=3529311013;a1c=305419896
 for i in range(256):
  cv=struct.unpack(">8I",hashlib.sha256(struct.pack(">8III",*coins,ti,i)).digest())
  ct0=(cv[7]+S1(cv[4])+CH(cv[4],cv[5],cv[6])+k0)&M;ca0=(ct0+S0(cv[0])+MJ(cv[0],cv[1],cv[2]))&M;ce0=(cv[3]+ct0)&M
  w0z=(0-ca0)&M;ez=(ce0+w0z)&M;dz=(c16-w0z)&M;em=(ez>>16)&63;dm=(dz>>16)&63
  if (em not in(0,63)) or (dm not in(0,63)): continue
  je=(65536-(ez&65535)) if (ez&65535) else 65536;jd=(dz&65535)+1
  jlo=max(0 if em==0 else je,0 if dm==63 else jd);jhi=min(je if em==0 else 65536,jd if dm==63 else 65536)
  if jlo>=jhi: continue
  acc+=1;js+=(jhi-jlo);cw1=(a1c-cv[6]-k1)&M
  for j in range(jlo,min(jhi,jlo+16)):
   for uh in range(16):
    w0=(w0z+j+(uh<<28))&M;a0=(ca0+w0)&M;e0=(ce0+w0)&M
    w1=(cw1-S0(a0)-MJ(a0,cv[0],cv[1])-S1(e0)-CH(e0,cv[4],cv[5]))&M;xv=(w1^inv16((c16-w0)&M))&0xFFFF;dr+=1
    if (xv&0x1FFF)==0:
     l13+=1
     if xv==0: l16+=1
 return acc,js,dr,l13,l16
def rt(sb,ti):
 coins=struct.unpack(">8I",hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest());bad=gb0=gsc=gsu=0
 if ti==0:
  b0=ctr_blk(coins,1);b1=ctr_blk((coins[0]^1,)+coins[1:],1);bad+=int(b0==b1)
  ov=list(b0)+list(b1)+[coins[0]];G[0]=0;gs0(ov,coins[1]);gb0=G[0]
  G[0]=0;_,gsc,_=gs1(ov,(0,)*13,1,3);gsu=G[0]-gsc;bad+=int(gb0!=48 or gsc!=79 or gsu!=12)
  def _ort(v):
   while len(v)>1: v=[BO(v[i],v[i+1]) for i in range(0,len(v),2)]
   return v[0]
  def _ctz64(xv):
   w=[(xv>>k)&1 for k in range(63)];out=0
   for st in(5,4,3,2):
    h=1<<st;bk=_ort(w[:h])^1;out|=(bk<<st)
    w=[BX(w[k],BA(bk,BX(w[k],w[k+h]))) for k in range(h-1)]
   b1=BO(w[0],w[1])^1;w20=BX(w[0],BA(b1,BX(w[0],w[2])));b0=w20^1
   return out|(b1<<1)|b0
  for bi in range(64):
   xv=(1<<bi)|((5<<(bi+1)) if bi<60 else 0)
   G[0]=0;cv=_ctz64(xv)
   if cv!=bi or G[0]!=228: bad+=1
 no=2 if ti==0 else 1;nw=32 if ti==0 else 1;sb1=sb3=sb17=sq=sp=sx=se=trp=0;ek=1
 for oi in range(no):
  r=ctr_blk(coins,ti*8+oi+1);b1,b3,b17,q,p,x,e,ko=ev_tree(r[:6],nw,ti==0 and oi==0)
  sb1+=b1;sb3+=b3;sb17+=b17;sq+=q;sp+=p;sx+=x;se+=e;ek&=ko
  if b1>256 or b3>512 or b17>1024 or q>2048 or p>67092992 or x>295716864 or e>67108864: trp+=1
 acc,js,dr,l13,l16=p2s(coins,ti)
 obs={"n_w20":no*nw*32,"sum_b1":sb1,"sum_b3":sb3,"sum_b17":sb17,"sum_q":sq,"sum_pair":sp,"sum_ex1":sx,"sum_eq18":se,"p2_acc":acc,"p2_j":js,"p2_lo13":l13,"p2_lo16":l16,"kat_bad":bad,"dfs_equiv_ok":ek,"trips_bdet":trp}
 if ti==0: obs.update({"g_b0":gb0,"g_s1_chk":gsc,"g_s1_upd":gsu});del obs["sum_b1"];del obs["sum_b3"];del obs["sum_b17"]
 return obs
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v8_h8_h10_census] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__": main()
