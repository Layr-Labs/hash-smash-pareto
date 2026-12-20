"""Double-Claw v8.1 (E8-SUPER #2): Verify Steps 0..18, cleared cliffs, 8 live fixed-IV witnesses, 512 W11 spans, live 448-CV organizer-seeded E2E kernel (DF MP-EB UCB + z_1s) & 255 Block-0 trials."""
import hashlib,json,math,sys

M=0xFFFFFFFF
DW8,DW9,DW10,DW11,DW12=0x80000000,0xEF002000,0x80000000,0xEBFBCAA8,0xFFDFB000
D16=(0,0,0,0,0,0,0,0,DW8,DW9,DW10,DW11,DW12,0,0,0)
F8_TGT,F9_TGT,DW11_MASK,W11_FREE=0x10FFE000,0x06020000,0x14044AA8,0xE8A99155
DW11_BITS=(3,5,7,9,11,14,18,26,28)
W11_COSET_BASIS=(0x02000400,0x01022002,0x00400002,0x00100002,0x00002400)
W11_T1={0xC0017CBF,0xBFFE7CBF,0xBFFE7CC1,0x40017CBF,0xC0017CC1,0x40017CC1,0x3FFE7CBF,0x3FFE7CC1}
W11_T2={0xC001833F,0xBFFE833F,0x4001833F,0xBFFE8341,0xC0018341,0x3FFE8341,0x3FFE833F,0x40018341}
K39=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
CORE_CV=[226882812,2456566646,1304654573,1290134905,140462656,438265697,894455892,1916751299]
CORE_ML=[1911394398,3818943579,1310973770,760510708,862217863,476235583,2178642583,4293738648,3964193269,521864978,1070407172,344736768,4071020512,3827651964,3382710387,2803970012]
CORE_MR=[(CORE_ML[i]+D16[i])&M for i in range(16)]
ST17L_E8S2=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
LIVE_WITS=[(3390331751,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7cca36','87b5318c1b2e0e15de40f7d7d908ac5dfaa8d5ed124192f0368d80f690ecd370fb1ff1011522415ae948cba4b6cc4103f2a6d7e0e425557cc9a01073a7212fdc'),(975417080,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7cca44','c7ae704c66cc59db7fca0484661ef015385d215d57a706e6ac1eb3d795cca6288b6491cbd39d1374a1041cf876cc4013f2a6d7e0e425557cc9a01073a7212fdc'),(561472041,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7cca4b','c7b4703c2ace65ada036ca06a50e9b09419c04900a565f1cb20a4e5554eedc60fe71d9f6b992c2f2b762bfb836944113f2a6d7e0e425557cc9a01073a7212fdc'),(562307713,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7cca4b','c7b4703c2ace65ada036ca06a4ee9b0992438d8f208db0cfa1b0d156448767618e2a50f7b992c2f2b762bfb836b44113f2a6d7e0e425557cc9a01073a7212fdc'),(508597711,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7cca6e','47b02dfc403bb95687a1ec4ba7119c4e3b037db6ee2af16c6c558f5dc9a73add56f499c0b52b8fa950d2e92ffe6c4013f2a6d7e0e425557cc9a01073a7212fdc'),(3696731300,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7ccad1','07b1f0dc8aeff1e4ff67908167b2c260cf3f558a8711a448364e1c05bf3e12eb9fff5bf11bcb59bb0ad60d72b6cc4003f2a6d7e0e425557cc9a01073a7212fdc'),(4241842004,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7ccafb','87b3eedc9f54e9940aa42be189c99123b4a91947c4f9ae42ec84b2b759a257a30e142ff0bf494beb24e9c928164c4003f2a6d7e0e425557cc9a01073a7212fdc'),(1581906694,'379c95bf53e6f8d9992a52080dc7c72a88ae84d45ad24f9a878f63d5470e875ab316bee5251dc0260d9d36141be4c08b992488955bb62f5ac0d341ce0d7ccb27','87b5af4c6e86eea994f13ee5b2474896615955760298b72e20b89d37629fa82e28e736c4db5113068962b2f836cc4113f2a6d7e0e425557cc9a01073a7212fdc')]
CLAIM_RATE_CV=0.027005810547

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M
def maj(x,y,z): return (x&y)^(x&z)^(y&z)
def f8_ok(w): return ((s0((w+DW8)&M)-s0(w))&M)==F8_TGT
def f9_ok(w): return ((s0((w+DW9)&M)-s0(w))&M)==F9_TGT

def step(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K39[r]+w)&M
 t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]

def expand_w39(m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w

def run_steps(cv,w,n):
 st=list(cv)
 for r in range(n): st=step(st,r,w[r])
 return st

def compress39_full(cv,m16):
 st=run_steps(cv,expand_w39(m16),39)
 return [(cv[i]+st[i])&M for i in range(8)]

def compress39_suffix24(cv,m15,w15):
 st=list(cv)
 for r in range(15): st=step(st,r,m15[r])
 w=list(m15)+[w15]+[0]*23
 st=step(st,15,w15)
 for i in range(16,39):
  w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
  st=step(st,i,w[i])
 return [(cv[i]+st[i])&M for i in range(8)]

def derive_w11_base(dw11):
 w=((DW11_MASK-dw11)&M)>>1; y=s0(w)
 if (((y>>6)^(y>>7))&1)!=0: w^=1<<10
 if (((y>>6)^(y>>10))&1)!=1: w^=1<<17
 if (((y>>15)^(y>>17))&1)!=1: w^=1<<1
 return w

def force_f8_b31(w8):
 y=s0(w8)
 for by,bw,tgt in ((13,20,1),(24,10,0),(28,3,0)):
  if ((y>>by)&1)!=tgt: w8^=1<<bw; y=s0(w8)
 return w8

def check_e8super2_core(cv,mL,mR):
 wL,wR=expand_w39(mL),expand_w39(mR)
 s8L=run_steps(cv,wL,9)
 s17L,s17R=run_steps(cv,wL,18),run_steps(cv,wR,18)
 s18L,s18R=step(s17L,18,wL[18]),step(s17R,18,wR[18])
 c18=(S0(s17L[0])+((s17L[0]&s17L[1])^(s17L[0]&s17L[2])^(s17L[1]&s17L[2]))-s17L[3])&M
 cliffs_ok=(c18==0x9E1ACFA6 and ((c18>>16)&1)==0 and (((c18>>17)^(s17L[0]>>17))&1)==0 and ((c18>>24)&1)==0 and (((c18>>25)^(s17L[0]>>25))&1)==0)
 core_ok=(
  s8L[4]==0xD2B083B0 and mL[12]==0xF2A6D7E0
  and ((s17R[1]-s17L[1])&M)==0xF9FE0000 and (s17L[1]^s17R[1])==0x0A020000 and ((s17R[0]-s17L[0])&M)==0
  and (s17L[4]^s17R[4])==0x01053803 and ((s17R[4]-s17L[4])&M)==0x00FAC803
  and ((s18R[0]-s18L[0])&M)==0x80000000 and ((s18R[4]-s18L[4])&M)==0
  and all(((wR[i]-wL[i])&M)==0 for i in range(18,24))
  and ((wR[24]-wL[24])&M)==0x06020000 and ((wR[25]-wL[25])&M)==0 and ((wR[27]-wL[27])&M)==0
  and ((s17L[0]>>31)&1)==((s17L[1]>>31)&1) and ((s17L[0]>>26)&1)==0
 )
 return core_ok,cliffs_ok

def run_live_e2e_448(seed0_hex):
 # Live organizer-seeded E2E Double-Claw v8.1 (E8-SUPER #2) compatibility & non-inferiority diagnostic (448 fresh CVs)
 A4,A5,A6,A7=0xD614219A,0x1FEA9E05,0xD736B916,0xF0B4F3E8
 E8,E9,E10,E11=0xD2B083B0,0xB2D3F140,0x78C59F89,0xD1BDDB6A
 W12,W13,W14,W15=0xF2A6D7E0,0xE425557C,0xC9A01073,0xA7212FDC
 G16,G17=0x51B443DB,0x4034517D
 s1_14,s1_15=s1(W14),s1(W15)
 c_base=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M; e7_b=(A7-S0(A6)-maj(A6,A5,A4))&M; ce6_b=(A6-S0(A5))&M
 cw11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M; ckp_b=(E10-A6-S1(E9)-K39[10])&M
 twins=(0x359DB3A9,0x35DDB3A9,0x361DB3A9,0x361E33A9,0x35DE33A9,0x359E33A9)
 planes=(0,0x80000000,0x40000000,0xC0000000); wpos=(7,8,9,14,15,16,17,18,4,5,6)
 hi_ok={0x009A9,0x011A9,0x019A9}; r2m,r2v=0x1117E040,0x0012C000
 by_kap={}; u11=set()
 for m13 in range(8192):
  ln02=m13&7; b1=(ln02>>1)&1; b4=(m13>>3)&1; b8=(m13>>4)&1; b10=(m13>>5)&1
  b21=(m13>>6)&1; b22=(m13>>7)&1; b23=(m13>>8)&1; b27=(m13>>9)&1; t3=(m13>>10)&7
  w11=0x14044000|ln02|(b4<<4)|(b8<<8)|(b10<<10)|((b1^b22^1)<<19)|((b1^b22)<<20)|(b21<<21)|(b22<<22)|((b22^b23)<<23)|((b10^1)<<25)|(b27<<27)|(t3<<29)
  e7=(cw11-w11)&M
  if (e7&r2m)==r2v and ((s0((w11+DW11)&M)-s0(w11))&M) in W11_T1:
   a3=(e7-e7_b)&M; c6=(ce6_b-maj(A5,A4,a3))&M; kp=(ckp_b-c6-ch(E9,E8,e7))&M
   if ((kp>>11)&0x7FFFF) in hi_ok:
    by_kap.setdefault(kp,[]).append((a3,c6,e7,w11)); u11.add((a3&0x7FF,c6&0x7FF,e7&0x7FF,kp&0x7FF))
 k4s=set()
 for a3_11,c6_11,e7_11,k11 in u11:
  dp={(0,0)}
  for b in range(11):
   ba4=(A4>>b)&1; ba3=(a3_11>>b)&1; bc6=(c6_11>>b)&1; be8=(E8>>b)&1; be7=(e7_11>>b)&1; bf=(0x3A9>>b)&1
   m0=ba4&ba3; m1=ba4|ba3; ndp=set()
   for a2,st in dp:
    ce,br=st>>1,st&1
    for v in (0,1):
     s6=v+bc6+ce; d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
     if (d&1)==bf: ndp.add((a2|(v<<b),((s6>>1)<<1)|(1 if d<0 else 0)))
   dp=ndp
  for a2,_ in dp: k4s.add((k11,a2))
 k4l=sorted(k4s); n576=len(k4l); one576=(1<<n576)-1; a2p1=[0]*11; k11b1=0
 for i,(k11,a2) in enumerate(k4l):
  bt=1<<i
  for b in range(11):
   if (a2>>b)&1: a2p1[b]|=bt
  if k11==0x7E1: k11b1|=bt
 k11a1=one576^k11b1
 all2048=(1<<2048)-1; pwl=[]; npwp=[0]*32
 for i11 in range(2048):
  w=0xFFF81C0F
  for k,b in enumerate(wpos):
   if (i11>>k)&1: w|=1<<b
  pwl.append(w); nw=(-w)&M; bt=1<<i11
  for b in range(32):
   if (nw>>b)&1: npwp[b]|=bt
 brow=[0]*32
 for j in range(32):
  v=s0(1<<j)
  for b in range(32):
   if (v>>b)&1: brow[b]|=1<<j
 def mk_db(par):
  eqs=[(brow[b]^(1<<b),0) for b in range(5)]+[(brow[b],0) for b in (10,13,19,24,28)]+[(brow[0]^brow[11],0),(brow[3]^brow[20],1),(brow[2]^brow[30],par)]
  piv=[]; rows=list(eqs); r=0
  for col in range(32):
   f=next((i for i in range(r,len(rows)) if (rows[i][0]>>col)&1),None)
   if f is None: continue
   rows[r],rows[f]=rows[f],rows[r]; pm,pc=rows[r]
   for i in range(len(rows)):
    if i!=r and ((rows[i][0]>>col)&1): rows[i]=(rows[i][0]^pm,rows[i][1]^pc)
   piv.append(col); r+=1
  p0=sum(1<<col for (_,c),col in zip(rows,piv) if c)
  vecs=[(1<<fc)|sum(1<<col for (m,_),col in zip(rows,piv) if (m>>fc)&1) for fc in range(32) if fc not in piv]
  ui,zi=[0],[0]
  for v in vecs[:15]: ui.extend([x^v for x in ui]); sv=s0(v); zi.extend([x^sv for x in zi])
  ou,oz=[p0],[s0(p0)]
  for v in vecs[15:]: ou.extend([x^v for x in ou]); sv=s0(v); oz.extend([x^sv for x in oz])
  return ui,zi,ou,oz
 N_CVS=448; CHUNK=224; sb=bytes.fromhex(seed0_hex); hits_cv=[0]*N_CVS; fips_ok=fips_fail=tot_claws=0
 db0,db1=mk_db(0),mk_db(1)
 for base_ci in range(0,N_CVS,CHUNK):
  cvs=[]; params=[]
  for loc in range(CHUNK):
   ci=base_ci+loc; raw=hashlib.shake_256(b"v81_e2e_cv:"+sb+ci.to_bytes(4,"big")).digest(64)
   cv=compress39_full(IV,[int.from_bytes(raw[4*j:4*j+4],"big") for j in range(16)])
   ce0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M
   cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M
   ch0=(0-cv[6]-K39[1])&M; c9=(G16-s1_14-cw0)&M; cx0=(c9-c_base-ch0)&M
   c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
   cvs.append((ci,cv,ce0,ch0,c9,cx0,c01,ca1,c45)); params.append((c9,ce0,(cx0-twins[0])&M,c01,ca1,c45,cv[5]))
  masks=[]
  for s0i in range(0,CHUNK,32):
   sub=params[s0i:s0i+32]; B=len(sub); ALL=(1<<(B*2048))-1; rep=ALL//all2048
   c9p=[0]*32; ce0p=[0]*32; cxp=[0]*5; c01p=[0]*5; ca1p=[0]*5; c45p=[0]*5; cv5p=[0]*5
   for j,(c9,ce0,cxf,c01,ca1,c45,cv5) in enumerate(sub):
    blk=all2048<<(j*2048)
    for b in range(32):
     if (c9>>b)&1: c9p[b]|=blk
     if (ce0>>b)&1: ce0p[b]|=blk
    for b in range(5):
     if (cxf>>b)&1: cxp[b]|=blk
     if (c01>>b)&1: c01p[b]|=blk
     if (ca1>>b)&1: ca1p[b]|=blk
     if (c45>>b)&1: c45p[b]|=blk
     if (cv5>>b)&1: cv5p[b]|=blk
   a=[0]*32; e=[0]*32; ca=ce=0
   for b in range(32):
    npb=npwp[b]*rep; c9b=c9p[b]; ab=c9b^npb^ca; ca=(c9b&npb)|((c9b^npb)&ca); a[b]=ab
    ceb=ce0p[b]; eb=ab^ceb^ce; ce=(ab&ceb)|((ab^ceb)&ce); e[b]=eb
   sm=list(cxp)
   def add5(v,cin=0):
    c=ALL if cin else 0
    for b in range(5): sb0=sm[b]; vb=v[b]; sm[b]=sb0^vb^c; c=(sb0&vb)|((sb0^vb)&c)
   add5([(a[b]&c01p[b])^ca1p[b] for b in range(5)])
   add5([(e[b]&c45p[b])^cv5p[b] for b in range(5)])
   add5([a[b]^ALL for b in range(5)],1)
   add5([a[(b+2)&31]^a[(b+13)&31]^a[(b+22)&31] for b in range(5)])
   add5([e[(b+6)&31]^e[(b+11)&31]^e[(b+25)&31] for b in range(5)])
   ok=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^ALL
   masks.extend([(ok>>(j*2048))&all2048 for j in range(B)])
  sxvs=[]
  for (ci,cv,ce0,ch0,c9,cx0,c01,ca1,c45),mk in zip(cvs,masks):
   row=[]
   while mk:
    lb=mk&-mk; i11=lb.bit_length()-1; mk^=lb
    a0s0=(c9-pwl[i11])&M; e0s0=(a0s0+ce0)&M; s0a=S0(a0s0); s1e=S1(e0s0)
    base=(cx0+((a0s0&c01)^ca1)+((e0s0&c45)^cv[5])-a0s0)&M
    x0=(base+s0a+s1e)&M; x1=(base+(s0a^0x20040200)+(s1e^0x02100040))&M
    s0x=s0a^0x10020100; s1x=s1e^0x01080020
    am=0x20040200 if ((a0s0>>30)&1) else 0; em=0x02100040 if ((e0s0>>30)&1) else 0
    row.append((i11,x0,x1,(base+(s0x^am)+(s1x^em))&M,(base+(s0x^(0x20040200^am))+(s1x^(0x02100040^em)))&M))
   sxvs.append(row)
  claws=[]
  for par,dbp in ((0,db0),(1,db1)):
   qm={}; plo=0 if par==0 else 2
   for loc,row in enumerate(sxvs):
    for i11,x0,x1,x2,x3 in row:
     for dp,xv in ((0,x0 if par==0 else x2),(1,x1 if par==0 else x3)):
      bt=(loc<<16)|(i11<<5)|((plo+dp)<<3)
      for fi,f0 in enumerate(twins):
       k=(((xv-f0)&M)>>5)&0x1FFFFFF; tg=bt|fi; prev=qm.get(k)
       if prev is None: qm[k]=tg
       elif type(prev) is int: qm[k]=[prev,tg]
       else: prev.append(tg)
   qm_get=qm.get; ui_l,zi_l,ou_l,oz_l=dbp
   for ou,oz in zip(ou_l,oz_l):
    for ui,zi in zip(ui_l,zi_l):
     u=ui^ou; z=zi^oz; hit=qm_get(((z-u)>>5)&0x1FFFFFF)
     if hit is not None:
      du=(z-u)&M
      for tg in ((hit,) if type(hit) is int else hit):
       fi=tg&7; pl=(tg>>3)&3; i11=(tg>>5)&0x7FF; loc=(tg>>16)&0xFFF
       ci,cv,ce0,ch0,c9,cx0,_,_,_=cvs[loc]
       a0s=(c9-(pwl[i11]^planes[pl]))&M; e0s=(a0s+ce0)&M
       s0a=S0(a0s); mja=maj(a0s,cv[0],cv[1]); s1e=S1(e0s); che=ch(e0s,cv[4],cv[5])
       f0=twins[fi]; df32=(du-((((cx0+s0a+mja+s1e+che-a0s)&M)-f0)&M))&M
       if df32&0x3FFFFFFF: continue
       fib=(f0-df32)&M
       if (((fib>>30)^(fib>>31))&1)==0: continue
       a1=(u-(ch0-s0a-mja-s1e-che))&M; e1=(cv[2]+a1-s0a-mja)&M
       cw2=(0-S0(a1)-maj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K39[2])&M
       claws.append((ci,cv,a0s,a1,fib,cw2,(G17-s1_15-u-cw2)&M))
   del qm
  tot_claws+=len(claws); del sxvs
  for s2i in range(0,len(claws),128):
   sub=claws[s2i:s2i+128]; B=len(sub); ALL=(1<<(B*n576))-1; rep=ALL//one576
   a2p=[a2p1[b]*rep for b in range(11)]; cwp=[0]*11; rp=[0]*31
   for j,(_,_,_,_,_,cw2,cn2) in enumerate(sub):
    sh=j*n576; blk=one576<<sh; mab=k11a1<<sh; mbb=k11b1<<sh
    for b in range(11):
     if (cw2>>b)&1: cwp[b]|=blk
    Ra=(cn2-((0x001A9<<11)|0x6E1))&0x7FFFFFFF; Rb=(cn2-((0x001A9<<11)|0x7E1))&0x7FFFFFFF
    for b in range(31):
     ra=(Ra>>b)&1; rb=(Rb>>b)&1
     if ra and rb: rp[b]|=blk
     elif ra: rp[b]|=mab
     elif rb: rp[b]|=mbb
   u=[0]*11; cy=0
   for b in range(11): ab=a2p[b]; wb=cwp[b]; u[b]=ab^wb^cy; cy=(ab&wb)|((ab^wb)&cy)
   z=[0]*11; cy=0
   for b in range(11): ub=u[b]; rb=rp[b]; z[b]=ub^rb^cy; cy=(ub&rb)|((ub^rb)&cy)
   c11=cy
   u18=u[3]^u[7]^z[0]; u19=u[4]^u[8]^z[1]; u20=u[5]^u[9]^z[2]; u21=u[10]^u[6]^z[3]
   r18,r19,r20,r21=rp[18],rp[19],rp[20],rp[21]; r14,r15,r16,r17=rp[14],rp[15],rp[16],rp[17]; r11,r12,r13=rp[11],rp[12],rp[13]
   p18,p19,p20,p21=r18^u18,r19^u19,r20^u20,r21^u21; g18,g19,g20,g21=r18&u18,r19&u19,r20&u20,r21&u21
   u4_18=u18^u21^u[4]; u0_21=u[0]^u21; tu15=u[7]^z[4]^u[5]^z[8]; tu16=u[8]^z[5]^u[6]^z[9]; tu17=u[9]^z[6]^u[7]^z[10]
   for u14b in (0,1):
    u14=ALL if u14b else 0; u25=u[10]^z[7]^u14; c18=u4_18^u25^r18
    c19=g18|(p18&c18); z19=p19^c19; c20=g19|(p19&c19); z20=p20^c20; c21=g20|(p20&c20); z21=p21^c21; c22=g21|(p21&c21)
    u15=tu15^z19; u16=tu16^z20; u17=tu17^z21; c14=u0_21^u17^r14^u14
    p14=r14^u14; c15=(r14&u14)|(p14&c14); p15=r15^u15; z15=p15^c15; c16=(r15&u15)|(p15&c15)
    p16=r16^u16; z16=p16^c16; c17=(r16&u16)|(p16&c16); p17=r17^u17; z17=p17^c17; surv=(((r17&u17)|(p17&c17))^c18)^ALL
    if not surv: continue
    u22=u[1]^u18^z15; u23=u[2]^u19^z16; u24=u[3]^u20^z17
    u11=u22^u[7]^z[4]; u12=u23^u[8]^z[5]; u13=u24^u[9]^z[6]
    p11=r11^u11; z11=p11^c11; c12=(r11&u11)|(p11&c11); p12=r12^u12; z12=p12^c12; c13=(r12&u12)|(p12&c12)
    p13=r13^u13; z13=p13^c13; surv&=((((r13&u13)|(p13&c13))^c14)^ALL)
    if not surv: continue
    u26=u22^u[5]^z19; u27=u23^u[6]^z20; u28=u24^u[7]^z21; u29=u18^u14^z11; u30=u15^u19^z12; u31=u16^u20^z13
    ys=(u22,u23,u24,u25,u26,u27,u28,u29,u30)
    s0s=(u29^u[8]^u25,u30^u[9]^u26,u31^u[10]^u27,u[0]^u11^u28,u[1]^u12^u29,u[2]^u13^u30,u[3]^u14^u31,u[4]^u15,u[5]^u16)
    cya=c22; brs=badh=d0=d1=0
    for k in range(9):
     yk=ys[k]; rk=rp[22+k]; sk=s0s[k]; sm0=yk^rk^cya; cya=(yk&rk)|((yk^rk)&cya)
     dk=sm0^sk^brs; brs=((sm0^ALL)&sk)|(((sm0^sk)^ALL)&brs)
     if k==0: d0=dk
     elif k==1: d1=dk
     else: badh|=dk
    surv&=(badh^ALL)&(d0|d1)
    ups=(u11,u12,u13,0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31)
    while surv:
     lb=surv&-surv; pos=lb.bit_length()-1; surv^=lb
     j=pos//n576; k11,a2l=k4l[pos%n576]; ci,cv,a0s,a1,fib,cw2,cn2=sub[j]
     yv=((a2l+cw2)&0x7FF)|(u14b<<14)
     for bi,uv in enumerate(ups,11):
      if bi!=14 and ((uv>>pos)&1): yv|=1<<bi
     kp=(cn2-((s0(yv)-yv)&M))&M
     if (kp&0x7FF)!=k11 or ((kp>>11)&0x7FFFF) not in hi_ok: continue
     a2=(yv-cw2)&M
     if not f8_ok((kp-a2)&M): continue
     for a3,c6,e7,w11 in by_kap.get(kp,()):
      e6=(a2+c6)&M
      if ((maj(A4,a3,a2)-ch(E8,e7,e6))&M)==fib and (((e6^e7)>>31)&1)==0:
       e4=(A4+a0s-S0(a3)-maj(a3,a2,a1))&M; e5=(A5+a1-S0(A4)-maj(A4,a3,a2))&M
       if f8_ok((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M):
        hits_cv[ci]+=1
        av=[cv[3],cv[2],cv[1],cv[0],a0s,a1,a2,a3,A4,A5,A6,A7]
        ev=[cv[7],cv[6],cv[5],cv[4],(a0s+cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M,(a1+cv[2]-S0(a0s)-maj(a0s,cv[0],cv[1]))&M,(a2+cv[1]-S0(a1)-maj(a1,a0s,cv[0]))&M,(a3+cv[0]-S0(a2)-maj(a2,a1,a0s))&M,e4,e5,e6,e7,E8,E9,E10,E11]
        mL=[(ev[r+4]-av[r]-ev[r]-S1(ev[r+3])-ch(ev[r+3],ev[r+2],ev[r+1])-K39[r])&M for r in range(12)]+[W12,W13,W14,W15]
        mR=[(mL[i]+D16[i])&M for i in range(16)]
        wL,wR=expand_w39(mL),expand_w39(mR)
        s17L,s17R=run_steps(cv,wL,18),run_steps(cv,wR,18)
        ok_f=(wL[16]==G16 and wL[17]==G17 and s17L[0]==s17R[0] and ((s17R[4]-s17L[4])&M)==0x00FAC803
              and f8_ok(mL[8]) and f9_ok(mL[9]) and f8_ok(mL[10]) and ((s0((mL[11]+DW11)&M)-s0(mL[11]))&M) in W11_T1)
        if ok_f: fips_ok+=1
        else: fips_fail+=1
 tot=sum(hits_cv); mean_cv=tot/N_CVS; var_cv=sum((x-mean_cv)**2 for x in hits_cv)/(N_CVS-1)
 L99=math.log(200.0); eb_ucb=mean_cv+math.sqrt(2.0*var_cv*L99/N_CVS)+(7.0*16.0*L99)/(3.0*(N_CVS-1))
 se0=math.sqrt((2099.0752/49152.0)/N_CVS); z1s=(mean_cv-CLAIM_RATE_CV)/se0
 return N_CVS,tot_claws,tot,fips_fail,mean_cv,eb_ucb,int(eb_ucb>=CLAIM_RATE_CV),z1s,int(z1s>=-2.5758)

def trial0_core_cliffs_and_w11(seed0_hex):
 core_ok,cliffs_ok=check_e8super2_core(CORE_CV,CORE_ML,CORE_MR)
 live_ok=0
 for w18,b0h,mLh in LIVE_WITS:
  b0=[int(b0h[8*i:8*i+8],16) for i in range(16)]; mL=[int(mLh[8*i:8*i+8],16) for i in range(16)]
  cv=compress39_full(IV,b0); mR=[(mL[i]+D16[i])&M for i in range(16)]
  ok_c,ok_f=check_e8super2_core(cv,mL,mR); wL=expand_w39(mL)
  if ok_c and ok_f and wL[18]==w18: live_ok+=1
 spans_ok=split_ok=subspace_ok=0
 for m in range(512):
  v11=0
  for i,b in enumerate(DW11_BITS):
   if (m>>i)&1: v11|=1<<b
  dw11=(DW11_MASK-2*v11)&M; base=derive_w11_base(dw11); y=s0(base); ds=(s0((base+dw11)&M)-y)&M
  eq12=((base&DW11_MASK)==v11 and ((y>>6)&1)==((y>>7)&1) and ((y>>6)&1)!=((y>>10)&1) and ((y>>15)&1)!=((y>>17)&1))
  if (ds in W11_T1 or ds in W11_T2) and eq12: spans_ok+=1
  if (((y>>6)&1)==0 and ds in W11_T1) or (((y>>6)&1)==1 and ds in W11_T2): split_ok+=1
  if (base&W11_FREE)==0 and all(((s0(((base^v)+dw11)&M)-s0(base^v))&M) in (W11_T1|W11_T2) for v in W11_COSET_BASIS): subspace_ok+=1
 w11_all=int(spans_ok==512 and split_ok==512 and subspace_ok==512)
 mask_def_ok=int((0x01153A43&~0x01053A03)==((1<<6)|(1<<20)) and (0x00140040&0x01053A03)==0x00040000)
 n_cvs,n_claws,n_s17,fips_fail,m_cv,ucb_cv,ucb_ok,z1s,z1s_ok=run_live_e2e_448(seed0_hex)
 return {
  "core_e8super2_ok":int(core_ok),"step18_cliffs_ok":int(cliffs_ok),"live_wits_ok":live_ok,
  "w11_512_all_ok":w11_all,"s18_mask_def_ok":mask_def_ok,
  "e2e_cvs_tested":n_cvs,"e2e_claws_found":n_claws,"e2e_s17_live_pairs":n_s17,"e2e_fips_fail":fips_fail,
  "e2e_mean_cv":round(m_cv,6),"e2e_eb_ucb_cv":round(ucb_cv,6),"e2e_eb_ucb_incl_ok":ucb_ok,
  "e2e_z1s":round(z1s,4),"e2e_z1s_ok":z1s_ok,
  "all_trial0_ok":int(core_ok and cliffs_ok and live_ok==len(LIVE_WITS) and w11_all==1 and mask_def_ok==1 and fips_fail==0 and ucb_ok==1 and z1s_ok==1),
 }

def trial_step17_live(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(96)
 words=[int.from_bytes(raw[4*i:4*i+4],"big") for i in range(24)]
 m5_15=words[:11]; w16,w17,w18,w19,w20=words[11:16]
 m4=(w20-s1(w18)-m5_15[8]-s0(m5_15[0]))&M
 m3=(w19-s1(w17)-m5_15[7]-s0(m4))&M
 m2=(w18-s1(w16)-m5_15[6]-s0(m3))&M
 m1=(w17-s1(m5_15[10])-m5_15[5]-s0(m2))&M
 m0=(w16-s1(m5_15[9])-m5_15[4]-s0(m1))&M
 w=[m0,m1,m2,m3,m4]+m5_15+[0]*5
 for i in range(16,21): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 bwd5_ok=int(w[16:21]==[w16,w17,w18,w19,w20])
 m15=words[:15]; w15_a,w15_b=words[15],(words[15]+1)&M
 cv_a=compress39_full(IV,m15+[w15_a])
 s24_ok=int(cv_a==compress39_suffix24(IV,m15,w15_a) and compress39_full(IV,m15+[w15_b])==compress39_suffix24(IV,m15,w15_b))
 pw0=0xFFF81C0F|sum((1<<b) for k,b in enumerate((4,5,6,7,8,9,14,15,16,17,18)) if ((cv_a[0]>>k)&1))
 cv_4p_ok=int(all(((s0(((((pw0^pm)-bp)&M)+DW9)&M)-s0(((pw0^pm)-bp)&M))&M)==F9_TGT for pm,bp in ((0,0x00100000),(0x80000000,0x00100000),(0x40000000,0x40100000),(0xC0000000,0x40100000))))
 w8f=force_f8_b31(words[16]); f8_i=int(f8_ok(w8f))
 w10f=force_f8_b31(words[17]); f10_i=int(f8_ok(w10f))
 x=words[18]; sink_ok=int(((x+DW8)&M)==(x^DW8)==((x-DW8)&M))
 st18=step(ST17L_E8S2,18,words[19]); e18,a18,a17=st18[4],st18[0],ST17L_E8S2[0]
 cliff17_ok=int(not(((e18>>16)&1)==0 and ((a18>>17)&1)==((a17>>17)&1)) or ((e18>>17)&1)==0)
 cliff25_ok=int(not(((e18>>24)&1)==0 and ((a18>>25)&1)==((a17>>25)&1)) or ((e18>>25)&1)==0)
 return {"sfs_bwd5_bijection_ok":bwd5_ok,"suffix24_ok":s24_ok,"live_cv_4p_ok":cv_4p_ok,"f8_forced_ok":f8_i,"f10_forced_ok":f10_i,"b31_sink_ok":sink_ok,"cliff17_law_ok":cliff17_ok,"cliff25_law_ok":cliff25_ok}

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_core_cliffs_and_w11(it["seed"]) if int(it["trial"])==0 else trial_step17_live(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
