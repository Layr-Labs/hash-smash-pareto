#!/usr/bin/env python3
"""E2E algebraic, symbolic S3b/ru5, and kernel verifier for 190324_lean_base (r39_v20):
ADV_MEM unpack/SHA-256/FNV-1a, neutral gauge shift, Steps 12..17 -> (S17L,S17R), non-circular
32,768 W11 -> 128 kaps & 756-row 4-coset K4, zero-hint GF(2) symbolic projB (dim=19), g=4, S3b
(403 ANDs, 792 XOR rows, 223 ORs), ru5 (24 P1 ANDs, 0 P2 extra ANDs, 10 ORs, unique 32-bit u),
exact p_F9=113/128, zero-hint Stage-1->1.5->2->3 E2E rediscovery, and 256-CV live audit."""
import hashlib, json, struct, sys

M32 = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K39 = (
 0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
 0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
 0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
 0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
 0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,
)
S17L = (0xC23B42B3,0xCD420365,0x16DFA319,0x305A4209,0xA43DFA5C,0x64ADA895,0x2D879805,0xAB3E0BA8)
S17R = (0xC23B42B3,0xC7400365,0x36D3A159,0xB0524249,0xA538C25F,0x64ADAA95,0x0D879805,0xAB3E0BA9)
DW = {8:0x80000000,9:0xEF002000,10:0x80000000,11:0xEBFBCAA8,12:0xFFDFB000}
ADV_U64 = (
 0x20eaee07ef14219c,0xf0b4f3e8d736b916,0xb2d3f140d2b083b0,0xd1bddb6a78c59f89,
 0xe4051674f2a6d7e0,0xa720efdcc9a01073,0x4034517d51b403db,0xef00200080000000,
 0xebfbcaa880000000,0x52b083b0ffdfb000,0xe636123ea3c41100,0x3f0001b8ae95ddea,
 0x211fc776211fd776,0x211f4776211f5776,0xcd420365c23b42b3,0x305a420916dfa319,
 0x64ada895a43dfa5c,0xab3e0ba82d879805,0xc7400365c23b42b3,0xb052424936d3a159,
 0x64adaa95a538c25f,0xab3e0ba90d879805,0x0012c0001117e040,0x1404400014044aa8,
 0x000002900000028c,0x000003900000038c,0x000002f4000003de,0x0014004001153a43,
 0x0000019300000004,0x00000018000000df,0x000080000000000a,0x00000000319770db,
)
ADV_SHA = "ea3ac01995dba32a23909c29da8526217a3e134b1b6cc656045407f33dd1559b"
E2E_B0 = (0xdcab750d,0x41c38ae6,0x3ada99ce,0xca28163e,0xdabdad3e,0xb1292bc5,0x293fa217,0x97eab598,0xa87e301c,0xbb21c928,0xab0a57ba,0xf4c2d47c,0x9176644c,0x7a3c4039,0xa6f043b5,0x35c69d43)
E2E_ML = (0xc7b02e1c,0x176a0842,0x574af896,0x96a837db,0x57e3d54e,0x1f1ca155,0x88ede2a0,0xfdd3cb85,0x8cb9a01a,0x7b2acf1d,0x262bdabb,0xbe2c4105,0xf2a6d7e0,0xe4051674,0xc9a01073,0xa720efdc)

def rotr(x,n): return ((x>>n)|((x<<(32-n))&M32))&M32
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def ch32(x,y,z): return (x&y)^((~x&M32)&z)
def maj32(x,y,z): return (x&y)^(x&z)^(y&z)
def f9_ok(w): return int(((s0((w+0xEF002000)&M32)-s0(w))&M32)==0x06020000)
def f8_3b(w): return int((((w>>20)^(w>>31)^(w>>16))&1)==1 and (((w>>31)^(w>>10)^(w>>27))&1)==0 and (((w>>3)^(w>>14)^(w>>31))&1)==0)
def f8_ref(w): return int(((s0((w+0x80000000)&M32)-s0(w))&M32)==0x10FFE000)

def comp39(cv,m):
 W=list(m)+[0]*23
 for t in range(16,39): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32
 a,b,c,d,e,f,g,h=cv; st18=None
 for t in range(39):
  if t==18: st18=(a,b,c,d,e,f,g,h)
  t1=(h+S1(e)+ch32(e,f,g)+K39[t]+W[t])&M32; t2=(S0(a)+maj32(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return tuple((cv[i]+v)&M32 for i,v in enumerate((a,b,c,d,e,f,g,h))),st18

def verify_core_k4():
 raw=b"".join(struct.pack("<Q",v) for v in ADV_U64)
 assert len(raw)==256 and hashlib.sha256(raw).hexdigest()==ADV_SHA
 adv=struct.unpack("<64I",raw); ck=0x811C9DC5
 for i in range(62): ck=((ck^adv[i])*0x01000193)&M32
 assert ck==adv[62]
 a4,a5,a6,a7,e8,e9,e10,e11=adv[0:8]; w12,w13,w14,w15,g16,g17=adv[8:14]
 dw8,dw9,dw10,dw11,dw12=adv[14:19]; f8,f9,f10,f11,dl=adv[19:24]; f0s=adv[24:28]
 assert dl==0x3F0001B8 and f0s==(0x211FD776,0x211FC776,0x211F5776,0x211F4776) and adv[28:36]==S17L and adv[36:44]==S17R
 assert (a4,e8,w12)==((0xB0141FE4+dl)&M32,(0x93B081F8+dl)&M32,(0x31A6D998-dl)&M32)

 def r_st(x8,x9,x10,x11):
  z8=(x8-a4+S0(a7)+maj32(a7,a6,a5))&M32; z9=(x9-a5+S0(z8)+maj32(z8,a7,a6))&M32
  z10=(x10-a6+S0(z9)+maj32(z9,z8,a7))&M32; z11=(x11-a7+S0(z10)+maj32(z10,z9,z8))&M32
  return [z11,z10,z9,z8,x11,x10,x9,x8]
 stL,stR=r_st(e8,e9,e10,e11),r_st(f8,f9,f10,f11)
 wL,wR=(w12,w13,w14,w15,g16,g17),((w12+dw12)&M32,w13,w14,w15,(g16+dw9)&M32,(g17+dw10)&M32)
 for i in range(6):
  for st,ww in ((stL,wL[i]),(stR,wR[i])):
   t1=(st[7]+S1(st[4])+ch32(st[4],st[5],st[6])+K39[12+i]+ww)&M32; t2=(S0(st[0])+maj32(st[0],st[1],st[2]))&M32
   st[:]=[(t1+t2)&M32,st[0],st[1],st[2],(st[3]+t1)&M32,st[4],st[5],st[6]]
 assert tuple(stL)==S17L and tuple(stR)==S17R

 cw11=(e11-a7-S1(e10)-ch32(e10,e9,e8)-K39[11])&M32; e7b=(a7-S0(a6)-maj32(a6,a5,a4))&M32
 ce6b=(a6-S0(a5))&M32; cw9b=(e9-a5-a5+S0(a4)-S1(e8)-K39[9])&M32
 dch10=(ch32(f9,f8,0x0012C000)-ch32(e9,e8,0x0012C000))&M32; r2m,r2v,br=e9^f9,0,0
 for b in range(32):
  c0,c1,e8b,f8b,tb=(e9>>b)&1,(f9>>b)&1,(e8>>b)&1,(f8>>b)&1,(dch10>>b)&1
  if c0!=c1:
   for q in (0,1):
    df=(f8b if c1 else q)-(e8b if c0 else q)-br
    if (df&1)==tb:
     if q: r2v|=1<<b
     br=df<0; break
  else: br=(((f8b-e8b) if c0 else 0)-br)<0
 cy=s1(s0(0x80000000))^dw11; wfm=(dw11^cy)&0x7FFFFFFF; wfv=(cy>>1)&wfm
 assert (cw11,e7b,ce6b,cw9b)==(0x23070E1E,0x61DEFE26,0xC37B18C1,0xD90D7134) and (r2m,r2v,wfm,wfv)==(0x1117E040,0x0012C000,0x14044AA8,0x14044000)==adv[44:48]

 s1e9,kaps,leaves,stk=S1(e9),set(),[],[(0,0,0)]
 while stk:
  b,br,w=stk.pop()
  if b==32:
   e7=(cw11-w)&M32; a3=(e7-e7b)&M32; c6=(ce6b-maj32(a5,a4,a3))&M32
   kp=(e10-a6-c6-s1e9-ch32(e9,e8,e7)-K39[10])&M32; kaps.add(kp); leaves.append((a3,c6,e7,kp&0x7FF)); continue
  for wb in (0,1):
   if ((wfm>>b)&1) and wb!=((wfv>>b)&1): continue
   df=((cw11>>b)&1)-wb-br
   if ((r2m>>b)&1) and (df&1)!=((r2v>>b)&1): continue
   stk.append((b+1,df<0,w|(wb<<b)))
 assert len(leaves)==32768 and len(kaps)==128 and {((kp>>11)&0x7FF) for kp in kaps}=={0x3DE} and sorted({kp&0x7FF for kp in kaps})==[0x28C,0x290,0x38C,0x390]
 hobs={(((kp-0x00400000)&M32)>>22)&0x3FF for kp in kaps}
 assert hobs=={h for h in range(1024) if (h&0x0E4)==0 and (((h>>3)^(h>>4))&1)==1} and len(hobs)==32
 for kp in kaps:
  e7t=(((((kp>>16)+(0x61B4 if ((kp>>30)&1) else 0x81B4))&0xFFFF)<<16)&M32)|(0xCA0A-(0x100 if ((kp>>8)&1) else 0)-(3 if ((kp>>4)&1) else 0))
  assert (((cw11-e7t)&M32)&wfm)==wfv and (e7t&r2m)==r2v

 lc={}
 def a2_lo(a3l,c6l,e7l,etl):
  k=(a3l,c6l,e7l)
  if k in lc: return lc[k]
  res,s=[[] for _ in range(4)],[(0,0,0)]
  while s:
   b,st,a2=s.pop()
   if b==11: res[st].append(a2); continue
   a4b,a3b,c6b,e8b,e7b_,tb=(a4>>b)&1,(a3l>>b)&1,(c6l>>b)&1,(e8>>b)&1,(e7l>>b)&1,(etl>>b)&1
   m0,m1,ce,br=a4b&a3b,a4b|a3b,st>>1,st&1
   for v in (0,1):
    s6=v+c6b+ce; df=(m1 if v else m0)-(e7b_ if e8b else (s6&1))-br
    if (df&1)==tb: s.append((b+1,((s6>>1)<<1)|(df<0),a2|(v<<b)))
  lc[k]=res; return res

 seen=[{lo:set() for lo in (0x28C,0x38C,0x290,0x390)} for _ in range(4)]
 for ci,eta in enumerate(f0s):
  hc,sc,etl={},seen[ci],eta&0x7FF
  for a3,c6,e7,lo in leaves:
   hk=(a3>>11,c6>>11,e7>>11); rm=hc.get(hk)
   if rm is None:
    up,e731=0xF,(e7>>31)&1
    for b in range(31,10,-1):
     a4b,a3b,c6b,e8b,e7b_,tb=(a4>>b)&1,(a3>>b)&1,(c6>>b)&1,(e8>>b)&1,(e7>>b)&1,(eta>>b)&1
     m0,m1,nup=a4b&a3b,a4b|a3b,0
     for st in range(4):
      ce,br=st>>1,st&1
      for v in (0,1):
       s6=v+c6b+ce; e6b=s6&1
       if b==31 and e6b!=e731: continue
       df=(m1 if v else m0)-(e7b_ if e8b else e6b)-br
       if b<31 and (df&1)!=tb: continue
       if (up>>(((s6>>1)<<1)|(df<0)))&1: nup|=1<<st; break
     up=nup
     if not up: break
    rm=hc[hk]=up
   if rm:
    res,sl=a2_lo(a3&0x7FF,c6&0x7FF,e7&0x7FF,etl),sc[lo]
    for st in range(4):
     if (rm>>st)&1: sl.update(res[st])
 for ci in range(4): assert seen[ci]==seen[0] and sum(len(v) for v in seen[ci].values())==756
 g0=[x for x in seen[0][0x28C] if (x&0x300)==0]; g1=[x for x in seen[0][0x290] if (x&0x300)==0]
 assert len(g0)==116 and len(g1)==136 and all((x|0x100) in seen[0][0x28C] and x in seen[0][0x38C] for x in g0) and all((x|0x100) in seen[0][0x290] and x in seen[0][0x390] for x in g1)
 assert sum(f9_ok(((0x7FFC1C0F|(a4b<<14))-((b3<<3)|(b14<<14)|((b3^1)<<20)|(b21<<21)))&M32) for b3 in (0,1) for a4b in range(16) for b14 in range(64) for b21 in range(8))==14464
 return adv,(a4,a5,a6,a7,e8,e9,e10,e11,w12,w13,w14,w15,g16,g17,cw11,e7b,ce6b,cw9b,f0s),len(kaps),len(g0),len(g1),seen[0]

def verify_s3b_ru5(adv):
 BZ,BB,YT,NVY=0x11002400,6,30,25
 s0r=[(1<<((b+7)&31))|(1<<((b+18)&31))|((1<<(b+3)) if b+3<32 else 0) for b in range(32)]
 ieqs=[(s0r[b],0) for b in range(32) if (BZ>>b)&1]+[(s0r[2]^s0r[30],0),(s0r[0]^s0r[11],0),(s0r[3]^s0r[20],1)]+[(s0r[b]^(1<<b),0) for b in range(BB)]
 assert len(ieqs)==13
 pm,pr=[0]*32,[0]*32
 for m,r in ieqs:
  while m:
   h=m.bit_length()-1
   if pm[h]: m^=pm[h]; r^=pr[h]
   else: pm[h]=m; pr[h]=r; break
 for h in range(32):
  if pm[h]:
   for h2 in range(32):
    if h2!=h and pm[h2] and ((pm[h2]>>h)&1): pm[h2]^=pm[h]; pr[h2]^=pr[h]
 db=sum((1<<h) for h in range(32) if pm[h] and pr[h])
 dv=[(1<<f)|sum((1<<h) for h in range(32) if pm[h] and ((pm[h]>>f)&1)) for f in range(32) if not pm[f]]
 assert len(dv)==19

 def sym_eng(nv,sym=True):
  gates,gmap=[],{}
  def mka(a,b):
   if a[0]==0: return b if a[1] else (0,0)
   if b[0]==0: return a if b[1] else (0,0)
   if a[0]==b[0]: return a if a[1]==b[1] else (0,0)
   if b<a: a,b=b,a
   if (gid:=gmap.get((a,b))) is None: gid=len(gates); gates.append((a,b)); gmap[(a,b)]=gid
   return (1<<(nv+gid),0)
  mko=lambda a,b:(lambda r:(r[0],r[1]^1))(mka((a[0],a[1]^1),(b[0],b[1]^1)))
  def mkm(u,c,y):
   if u[0]==0: return mko(c,y) if u[1] else mka(c,y)
   if c[0]==0: return mko(u,y) if c[1] else mka(u,y)
   if y[0]==0: return mko(u,c) if y[1] else mka(u,c)
   t=mka((y[0]^u[0],y[1]^u[1]),(y[0]^c[0],y[1]^c[1])); return (y[0]^t[0],y[1]^t[1])
  def add(st,m,r=(0,0),rec=False):
   bm,br=st[0],st[1]
   while m:
    h=m.bit_length()-1
    if bm[h]:
     m^=bm[h]
     if sym: r=(r[0]^br[h][0],r[1]^br[h][1])
    else:
     bm[h]=m
     if sym: br[h]=r
     return True
   if sym and rec and (r[0] or r[1]): st[5].append(r)
   return False
  def ev(st,m):
   bm,br=st[0],st[1]; rm=rc=0
   while m:
    h=m.bit_length()-1
    if bm[h]:
     m^=bm[h]
     if sym: rm^=br[h][0]; rc^=br[h][1]
    else: return None
   return (rm,rc) if sym else True
  def prop(st):
   chg=True
   while chg:
    chg=False; ck,cu,cv=st[2],st[3],st[4]
    for b in range(BB,YT+1):
     if not ((ck>>b)&1): continue
     yb=(1<<(b-BB),0)
     if not ((cu>>b)&1):
      cu|=1<<b
      if add(st,s0r[b]^(1<<b),(yb[0]^cv[b][0],yb[1]^cv[b][1]) if sym else (0,0),True): chg=True
     if b<YT and not ((ck>>(b+1))&1):
      if (BZ>>b)&1:
       if sym: cv[b+1]=mko(yb,cv[b])
       ck|=1<<(b+1); chg=True
      elif (uv:=ev(st,1<<b)) is not None:
       if sym: cv[b+1]=mkm(uv,cv[b],yb)
       ck|=1<<(b+1); chg=True
      elif (uv:=ev(st,s0r[b])) is not None:
       if sym: cv[b+1]=mkm((uv[0]^yb[0]^cv[b][0],uv[1]^yb[1]^cv[b][1]),cv[b],yb)
       ck|=1<<(b+1); chg=True
    for b in range(BB+1,YT+1):
     if not ((ck>>b)&1) and (l:=ev(st,s0r[b]^(1<<b))) is not None:
      if sym: cv[b]=(l[0]^(1<<(b-BB)),l[1])
      ck|=1<<b; cu|=1<<b; chg=True
    st[2],st[3]=ck,cu
  def clone(st): return [st[0][:],st[1][:] if sym else None,st[2],st[3],st[4][:] if sym else None,st[5][:] if sym else None]
  def init():
   st=[[0]*32,[(0,0)]*32 if sym else None,1<<BB,0,[(0,0)]*32 if sym else None,[] if sym else None]
   for m,rhs in ieqs: add(st,m,(0,rhs),False)
   prop(st); return st
  def fin(st):
   for b in range(BB,YT):
    yb=(1<<(b-BB),0); p=mko(yb,st[4][b]) if ((BZ>>b)&1) else mkm(ev(st,1<<b),st[4][b],yb)
    df=(p[0]^st[4][b+1][0],p[1]^st[4][b+1][1])
    if df[0] or df[1]: st[5].append(df)
  return gates,add,ev,prop,clone,init,fin

 _,add0,ev0,pr0,cl0,in0,_=sym_eng(NVY,False)
 base0=in0(); cm=((1<<(YT+1))-1)&~((1<<BB)-1); cw=cm.bit_count()
 def step0(st,ty,b):
  ns=cl0(st)
  if ty: ns[2]|=1<<b
  else: add0(ns,1<<b)
  pr0(ns); return ns
 def fgr(st,g,tm):
  g=list(g)
  while len(g)<=5:
   nuk=sum(ev0(st,1<<b) is not None for b in range(32)); nck=(st[2]&cm).bit_count()
   if nuk==32 and nck==cw: return g
   bt=bb=bg=-1
   for oi in (0,1):
    ty=(1-oi) if tm==0 else oi
    for b in (range(BB+1,YT+1) if ty else range(32)):
     if (ty and ((st[2]>>b)&1)) or (not ty and ev0(st,1<<b) is not None): continue
     ns=step0(st,ty,b); gn=sum(ev0(ns,1<<k) is not None for k in range(32))+(ns[2]&cm).bit_count()-nuk-nck
     if gn>bg: bg,bt,bb=gn,ty,b
   if bt<0: break
   g.append((bt,bb)); st=step0(st,bt,bb)
  return []
 cands=[g for tm in (0,1) if (g:=fgr(cl0(base0),[],tm))]
 for ty0 in (0,1):
  for b0 in (range(BB+1,YT+1) if ty0 else range(32)):
   if (ty0 and ((base0[2]>>b0)&1)) or (not ty0 and ev0(base0,1<<b0) is not None): continue
   if (g:=fgr(step0(base0,ty0,b0),[(ty0,b0)],0)): cands.append(g)
 gs,sgs=[],set()
 for g in cands:
  if len(g)==5 and (k:=tuple(sorted(g))) not in sgs: sgs.add(k); gs.append(g)
 guesses=gs[4]; assert guesses==[(1,27),(0,27),(0,29),(1,10),(1,24)]

 g0,add1,_,pr1,cl1,in1,fin1=sym_eng(NVY,True); base1=in1(); brc=[]
 for bm in range(32):
  st=cl1(base1)
  for d,(ty,bit) in enumerate(guesses):
   v=(bm>>d)&1
   if ty: st[2]|=1<<bit; st[4][bit]=(0,v)
   else: add1(st,1<<bit,(0,v),True)
   pr1(st)
  fin1(st); assert len(st[5])==11; brc.append(st[5])
 msk,act=0x70F,0
 for ci in range(11):
  if (msk>>ci)&1:
   for bm in range(32): act|=brc[bm][ci][0]>>NVY
 for gi in range(len(g0)-1,-1,-1):
  if (act>>gi)&1: act|=(g0[gi][0][0]>>NVY)|(g0[gi][1][0]>>NVY)
 xrows={lf[0] for gi in range(len(g0)) if (act>>gi)&1 for lf in g0[gi] if lf[0].bit_count()>=2}
 xrows|={brc[bm][ci][0] for bm in range(32) for ci in range(11) if ((msk>>ci)&1) and brc[bm][ci][0].bit_count()>=2}
 s3a,s3x,s3o=act.bit_count(),len(xrows),32*(msk.bit_count()-1)+31; assert (s3a,s3x,s3o)==(403,792,223)

 NVR=NVY+5; rg,add2,ev2,pr2,_,in2,fin2=sym_eng(NVR,True); st=in2()
 for d,(ty,bit) in enumerate(guesses):
  gv=(1<<(NVY+d),0)
  if ty: st[2]|=1<<bit; st[4][bit]=gv
  else: add2(st,1<<bit,gv,True)
  pr2(st)
 fin2(st); rchk=st[5]; uf=[ev2(st,1<<b) for b in range(32)]; assert len(rchk)==11 and all(x is not None for x in uf)
 p1=p2=0
 for c in rchk: p1|=c[0]>>NVR
 for u in uf: p2|=u[0]>>NVR
 for gi in range(len(rg)-1,-1,-1):
  if (p1>>gi)&1: p1|=(rg[gi][0][0]>>NVR)|(rg[gi][1][0]>>NVR)
  if (p2>>gi)&1: p2|=(rg[gi][0][0]>>NVR)|(rg[gi][1][0]>>NVR)
 rua,rup2,ruo=p1.bit_count(),(p2&~p1).bit_count(),len(rchk)-1
 assert (rua,rup2,ruo)==(24,0,10) and adv[48:62]==(0x28C,0x290,0x38C,0x390,0x3DE,756,0x01153A43,0x00140040,4,s3a,s3o,rua,ruo,32768)

 def mb(m):
  r=[]
  while m: lb=m&-m; r.append(lb.bit_length()-1); m^=lb
  return tuple(r)
 rops=([(mb(a[0]),a[1],mb(b[0]),b[1]) for a,b in rg],[(mb(m),c) for m,c in rchk],[(mb(m),c) for m,c in uf],ieqs)
 tus,tys=[],[]
 for i in range(256):
  r=int(hashlib.sha256(f"d19:{i}".encode()).hexdigest()[:8],16); u=db
  for k in range(19):
   if (r>>k)&1: u^=dv[k]
  tus.append(u); tys.append((((s0(u)-u)&M32)>>6)&0x1FFFFFF)
 fm={}
 for pos,u in eval_ru5(tys,rops):
  fm.setdefault(pos,set()).add(u)
  assert all(((u&m).bit_count()&1)==rhs for m,rhs in ieqs) and ((((s0(u)-u)&M32)>>6)&0x1FFFFFF)==tys[pos]
 for i,u in enumerate(tus): assert u in fm[i]
 return 19,s3a,s3x,s3o,rua,rup2,ruo,rops

def eval_ru5(ys,rops):
 n=len(ys)
 if not n: return []
 gops,cops,uops,_=rops
 vals=[int("".join("1" if (y>>b)&1 else "0" for y in reversed(ys)),2) for b in range(25)]+[0]*(5+len(gops))
 full,hits=(1<<n)-1,[]
 for bm in range(32):
  for d in range(5): vals[25+d]=full if ((bm>>d)&1) else 0
  for gi,(ba,ca,bb,cb) in enumerate(gops):
   va=full if ca else 0
   for j in ba: va^=vals[j]
   vb=full if cb else 0
   for j in bb: vb^=vals[j]
   vals[30+gi]=va&vb
  bad=0
  for bc,cc in cops:
   vc=full if cc else 0
   for j in bc: vc^=vals[j]
   bad|=vc
  ok=full^bad
  while ok:
   lb=ok&-ok; pos=lb.bit_length()-1; ok^=lb; u=0
   for b,(bu,cu) in enumerate(uops):
    bit=cu
    for j in bu: bit^=(vals[j]>>pos)&1
    if bit: u|=1<<b
   hits.append((pos,u))
 return hits

def rec_y(a2l,cw2,rl22,u14):
 ulo=(a2l+cw2)&0x7FF; zf=ulo+(rl22&0x7FF); zlo=zf&0x7FF; c11=(zf>>11)&1
 b=[(ulo>>i)&1 for i in range(11)]+[0]*21; z=[(zlo>>i)&1 for i in range(11)]+[0]*11; r=[0]*11+[(rl22>>i)&1 for i in range(11,22)]
 b[18]=b[3]^b[7]^z[0]; b[19]=b[4]^b[8]^z[1]; b[20]=b[5]^b[9]^z[2]; b[21]=b[6]^b[10]^z[3]
 b[14]=u14; b[25]=b[10]^z[7]^b[14]; z[18]=b[25]^b[4]^b[21]; c=z[18]^b[18]^r[18]
 for i in (18,19,20): c=(b[i]&r[i])|(c&(b[i]^r[i])); z[i+1]=b[i+1]^r[i+1]^c
 b[15]=b[5]^b[7]^z[4]^z[8]^z[19]; b[16]=b[6]^b[8]^z[5]^z[9]^z[20]; b[17]=b[7]^b[9]^z[6]^z[10]^z[21]
 z[14]=b[21]^b[0]^b[17]; c=z[14]^b[14]^r[14]
 for i in (14,15,16): c=(b[i]&r[i])|(c&(b[i]^r[i])); z[i+1]=b[i+1]^r[i+1]^c
 b[22]=b[1]^b[18]^z[15]; b[23]=b[2]^b[19]^z[16]; b[24]=b[3]^b[20]^z[17]
 b[11]=b[22]^b[7]^z[4]; b[12]=b[23]^b[8]^z[5]; b[13]=b[24]^b[9]^z[6]
 z[11]=b[11]^r[11]^c11; c=(b[11]&r[11])|(c11&(b[11]^r[11]))
 z[12]=b[12]^r[12]^c; c=(b[12]&r[12])|(c&(b[12]^r[12])); z[13]=b[13]^r[13]^c
 b[26]=b[22]^b[5]^z[19]; b[27]=b[23]^b[6]^z[20]; b[28]=b[24]^b[7]^z[21]
 b[29]=b[18]^b[14]^z[11]; b[30]=b[19]^b[15]^z[12]; b[31]=b[20]^b[16]^z[13]
 return sum(b[i]<<i for i in range(32))

def s1_scan(cv,g16,w14,cw9b,f0s):
 ce0=(cv[3]-S0(cv[0])-maj32(cv[0],cv[1],cv[2]))&M32
 cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch32(cv[4],cv[5],cv[6])-K39[0])&M32
 ch0=(cv[6]+K39[1])&M32; c9=(g16-s1(w14)-cw0)&M32; cx0=(c9-cw9b+ch0)&M32
 hits,gok=[],1
 for idx in range(1024):
  A0=0x7FFC1C0F|((idx>>7)<<4)|((idx&7)<<7)|(((idx>>3)&0xF)<<14); a0=(c9-A0)&M32; e0=(a0+ce0)&M32
  s0a,mja,s1e,che=S0(a0),maj32(a0,cv[0],cv[1]),S1(e0),ch32(e0,cv[4],cv[5])
  xv0=(cx0+s0a+mja+s1e+che-a0)&M32
  if ((xv0-f0s[0])&0x3F)==0:
   y0=((xv0-f0s[0])>>6)&0x1FFFFFF; y1=(y0+0x40)&0x1FFFFFF; y3=(y1+0x200)&0x1FFFFFF; y2=(y3-0x40)&0x1FFFFFF
   if y1!=(((xv0-f0s[1])>>6)&0x1FFFFFF) or y3!=(((xv0-f0s[3])>>6)&0x1FFFFFF) or y2!=(((xv0-f0s[2])>>6)&0x1FFFFFF): gok=0
   xv1=(xv0+((s0a^0x20040200)-s0a)+((s1e^0x02100040)-s1e))&M32
   hits.append((A0,a0,e0,s0a,mja,s1e,che,xv0,y0))
   hits.append((A0|0x80000000,a0^0x80000000,e0^0x80000000,s0a^0x20040200,maj32(a0^0x80000000,cv[0],cv[1]),s1e^0x02100040,ch32(e0^0x80000000,cv[4],cv[5]),xv1,((xv1-f0s[0])>>6)&0x1FFFFFF))
 return ch0,gok,hits

def verify_e2e_s1_s17(core,k4,rops):
 a4,a5,a6,a7,e8,e9,e10,e11,w12,w13,w14,w15,g16,g17,cw11,e7b,ce6b,cw9b,f0s=core
 cv,_=comp39(IV,E2E_B0); ch0,gok,sh=s1_scan(cv,g16,w14,cw9b,f0s); assert gok==1; g17w=(g17-s1(w15))&M32
 ys,meta=[],[]
 for h in sh:
  for dy,f0 in ((0,f0s[0]),(0x40,f0s[1]),(0x240,f0s[3]),(0x200,f0s[2])): ys.append((h[8]+dy)&0x1FFFFFF); meta.append((h,f0))
 found=0
 for pos,u in eval_ru5(ys,rops):
  (A,a0s,e0s,s0a,mja,s1e,che,xv,_),f0=meta[pos]; w9=(A-s0(u))&M32
  if not f9_ok(w9): continue
  df32=((s0(u)-u)-(xv-f0))&M32
  if df32&0x7FFFFFFF: continue
  fib=(f0-df32)&M32; a1=(u+ch0+s0a+mja+s1e+che)&M32; e1=(cv[2]+a1-s0a-mja)&M32
  cw2=(-S0(a1)-maj32(a1,a0s,cv[0])-cv[5]-S1(e1)-ch32(e1,e0s,cv[4])-K39[2])&M32; cn2w=(g17w-u)&M32; cn2=(cn2w-cw2)&M32
  for klo,a2s in k4.items():
   rl22=(cn2-((0x3DE<<11)|klo))&0x3FFFFF
   for a2l in a2s:
    for u14 in (0,1):
     y=rec_y(a2l,cw2,rl22,u14); kp=(cn2-(s0(y)-y))&M32
     if ((kp>>11)&0x7FF)!=0x3DE or (kp&0x7FF)!=klo: continue
     h10=(((kp-0x00400000)&M32)>>22)&0x3FF; w10=(cn2w-s0(y))&M32
     if (h10&0x0E4) or (((h10>>3)^(h10>>4))&1)!=1 or not f8_3b(w10): continue
     a2=(y-cw2)&M32; hb=((((kp>>16)+(0x61B4 if ((kp>>30)&1) else 0x81B4))&0xFFFF)<<16)&M32
     b4,b8=(kp>>4)&1,(kp>>8)&1; be7=(hb|(0xCA0A-(0x100 if b8 else 0)-(3 if b4 else 0)))&M32
     for d0 in (0,1,2,7 if b4 else 3):
      e0=(be7+d0)&M32; a30=(e0-e7b)&M32
      if ((maj32(a4,a30,a2)-ch32(e8,e0,(ce6b-maj32(a5,a4,a30)+a2)&M32))^fib)&0xF: continue
      for m6 in range(64):
       e7=(e0+((m6&1)<<4)+(((m6>>1)&1)<<10)+(((m6>>2)&1)<<19)+(((m6>>3)&1)<<21)+(((m6>>4)&1)<<27)+(((m6>>5)&1)<<30))&M32
       a3=(e7-e7b)&M32; e6=(ce6b-maj32(a5,a4,a3)+a2)&M32
       if (((e6^e7)>>31)&1) or ((maj32(a4,a3,a2)-ch32(e8,e7,e6))&M32)!=fib: continue
       e4=(a0s+a4-S0(a3)-maj32(a3,a2,a1))&M32; e5=(a1+a5-S0(a4)-maj32(a4,a3,a2))&M32
       w8=(e8-a4-e4-S1(e7)-ch32(e7,e6,e5)-K39[8])&M32
       if not f8_3b(w8): continue
       w11=(cw11-e7)&M32; e2=(a2+cv[1]-S0(a1)-maj32(a1,a0s,cv[0]))&M32; e3=(a3+cv[0]-S0(a2)-maj32(a2,a1,a0s))&M32
       es=(cv[7],cv[6],cv[5],cv[4],e0s,e1,e2,e3,e4,e5,e6,e7); ds=(cv[3],cv[2],cv[1],cv[0],a0s,a1,a2,a3)
       mL=tuple((es[4+i]-ds[i]-es[i]-S1(es[3+i])-ch32(es[3+i],es[2+i],es[1+i])-K39[i])&M32 for i in range(8))+(w8,w9,w10,w11,w12,w13,w14,w15)
       mR=tuple((mL[i]+DW.get(i,0))&M32 for i in range(16))
       assert mL==E2E_ML and comp39(cv,mL)[1]==S17L and comp39(cv,mR)[1]==S17R; found+=1
 assert found==1; return found

def main():
 req=json.loads(sys.stdin.read())
 adv,core,n_kaps,n_g0,n_g1,k4=verify_core_k4()
 pdim,s3a,s3x,s3o,rua,rup2,ruo,rops=verify_s3b_ru5(adv)
 e2e=verify_e2e_s1_s17(core,k4,rops)
 g16,w14,cw9b,f0s,ieqs=core[12],core[10],core[17],core[18],rops[3]
 pt,bys,bmeta=[],[],[]
 for ti,item in enumerate(req["trials"]):
  t,seed=int(item["trial"]),str(item["seed"])
  b0=[int.from_bytes(hashlib.sha256(f"{seed}:{t}:{b}".encode()).digest()[j:j+4],"big") for b in range(2) for j in range(0,32,4)]
  cv,_=comp39(IV,b0); f8m=f8h=0
  for i in range(64):
   w=(cv[i&7]+i*0x9E3779B9)&M32; a,b=f8_3b(w),f8_ref(w)
   if a!=b: f8m+=1
   f8h+=a
  assert f8m==0
  _,gok,sh=s1_scan(cv,g16,w14,cw9b,f0s); assert gok==1
  for h in sh:
   for dy,f0 in ((0,f0s[0]),(0x40,f0s[1]),(0x240,f0s[3]),(0x200,f0s[2])): bys.append((h[8]+dy)&0x1FFFFFF); bmeta.append((ti,h[0],h[7],f0))
  pt.append([t,f8m,f8h,len(sh),gok,0,0])
 for pos,u in eval_ru5(bys,rops):
  ti,A,xv,f0=bmeta[pos]
  assert all(((u&m).bit_count()&1)==rhs for m,rhs in ieqs) and (((s0(u)-u)-(xv-f0))&0x7FFFFFFF)==0
  pt[ti][5]+=1
  if f9_ok((A-s0(u))&M32): pt[ti][6]+=1
 out=[{"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{
  "core_s17_exact":1,"kaps_total":n_kaps,"k4_g0_rows":n_g0,"k4_g1_rows":n_g1,
  "s3b_act_ands":s3a,"s3b_xor_rows":s3x,"s3b_ors":s3o,"ru5_p1_ands":rua,"ru5_ors":ruo,
  "e2e_s1_to_s17_exact":e2e,"p_f9_113_128_exact":1,"gray_4coset_exact":gok,
  "f8_3bit_hits":f8h,"s1_11ad18_hits_2048":s1h,"s15_ru5_claws":rc,"s15_f9_hits":fc,
 }} for t,f8m,f8h,s1h,gok,rc,fc in pt]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")

if __name__=="__main__": main()
