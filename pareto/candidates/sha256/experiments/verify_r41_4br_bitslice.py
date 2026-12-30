# -*- coding: utf-8 -*-
"""R8 4-branch DFS, 8-coset F_13[96], 4x-d11 TW0..TW3 (64/64/96/96), rch_iter_all."""
import hashlib, json, struct, sys

M = 0xFFFFFFFF
IV = (0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K = (
  0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
  0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
  0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
  0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
  0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1,
)
DW14 = (0x7EABBE80,0x7ECBBE80,0x80ABBE80,0x80CBBE80)
DW5 = tuple((-x)&M for x in DW14)
DW15,DW13,DW11,DW16,DW17 = 0x09FE0000,0x20C810A2,0x0C03B9A8,0xEEFFE000,0x80000000
DW12_4 = (0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
DS0_W12_TGT,B7_A18,B7_E18,B7_RW17,B7_RW16 = 0xF3FC4658,0xAADF6EC0,0x2A375B9E,0x9F925B84,0xFD0C39AD
CXA,CME,CVE = 0xA2140240,0x201C2000,0x20140000
F13_A_T = (0x8F387C78,0x8F3A7C78,0x8FBC7C78,0x8F3A7479,0x8F387479,0x8FBE7479,0xCFB87E7C,0xCFBA7E7C,0xCF3C7E7C,0xCFBA767D,0xCFB8767D,0xCF3E767D)
F13_B_T = (0x0F3A7870,0x0FBC7870,0x0FBE7870,0x0F387071,0x0FBE7071,0x0FBC7071,0x4FBA7A74,0x4F3C7A74,0x4F3E7A74,0x4FB87275,0x4F3E7275,0x4F3C7275)
F13_A_TGT,F13_B_TGT = (0x003F6000,0x003FE000,0x00406000),(0x003FA000,0x00402000,0x0040A000)
F13_REPS = (0x8F387C78,0x8F3A7479,0xCFB87E7C,0xCFBA767D,0x0F3A7870,0x0F387071,0x4FBA7A74,0x4FB87275)
CONST_PIN = "3bd0529e15c36aeacc3d77aed906c309296929e418ac3d3f749bc2d0e09f2100"
N_CAL_OUTERS,CAL_STEP_CAP,N_F12_DRAWS,N_C1_DRAWS = 8,32768,1024,4096
SUP_HI = frozenset((0x3FFE,0x4001,0xBFFE,0xC001))
SUP_LO = frozenset((0x7BBF,0x7C3F,0x83BF,0x843F))
W14_FIX0 = frozenset((4,5,8,11,14,26))
W14_FIX1 = frozenset((7,9,15,18,19,22,30))

def ror(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return ror(x,2)^ror(x,13)^ror(x,22)
def S1(x): return ror(x,6)^ror(x,11)^ror(x,25)
def s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def ch(e,f,g): return g^(e&(f^g))
def maj(a,b,c): return b^((a^b)&(c^b))

PIN_OK = 1 if hashlib.sha256(b"".join(struct.pack(">I",x) for x in IV+K+(CXA,CME,CVE)+F13_A_T+F13_B_T)).hexdigest()==CONST_PIN else 0

def step_bwd(st,w,k):
  a1,a0,b0,c0,e1,e0,f0,g0 = st
  t1 = (a1-(S0(a0)+maj(a0,b0,c0)))&M
  return (a0,b0,c0,(e1-t1)&M,e0,f0,g0,(t1-S1(e0)-ch(e0,f0,g0)-k-w)&M)

def rng_u32(st):
  z = (st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF; st[0] = z
  z = ((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  z = ((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return (z^(z>>31))&M

def rch_iter_all_nbits(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,nb):
  st = [(0,0,0,0,0,0,0)]; sols = []
  while st:
    b,w,bwc,cye,bwka,ceq,wb = st[-1]
    if b==nb: sols.append(w); st.pop(); continue
    if wb>=2: st.pop(); continue
    st[-1] = (b,w,bwc,cye,bwka,ceq,wb+1)
    eb,epb,fb,fpb = (E>>b)&1,(Ep>>b)&1,(F>>b)&1,(Fp>>b)&1
    cb,deb = (C>>b)&1,(dE>>b)&1
    mb,mpb,n_b,npb = (Mv>>b)&1,(Mp>>b)&1,(N>>b)&1,(Np>>b)&1
    kab,tb = (Ka>>b)&1,(tgt>>b)&1
    gb = cb^wb^bwc; nbwc = ((cb^1)&(wb|bwc))|(wb&bwc)
    gpb = gb^deb^cye; ncye = (gb&deb)|(gb&cye)|(deb&cye)
    c0 = gb^(eb&(fb^gb)); c1 = gpb^(epb&(fpb^gpb))
    ab = gb^kab^bwka; nbwka = ((gb^1)&(kab|bwka))|(kab&bwka)
    m0 = hm&(n_b^((mb^n_b)&(ab^n_b))); m1 = hm&(npb^((mpb^npb)&(ab^npb)))
    s = c1-c0-m1+m0-tb+ceq
    if s&1: continue
    st.append((b+1,w|(wb<<b),nbwc,ncye,nbwka,s>>1,0))
  return sols

def bool_ceq_next_u(dcb,ch13,mj9p,ch13p,mj9,u):
  u0,u1,u2 = u&1,(u>>1)&1,(u>>2)&1
  nch,nmj = ch13p^1,mj9^1; p1 = dcb^ch13; s1v = p1^mj9p
  c1 = (dcb&ch13)|(p1&mj9p); c2 = (nch&nmj)|((nch^nmj)&u0)
  q = c1^c2; t0,t1 = q^s1v,(c1&c2)|(q&s1v); nu0,t2 = t0^u1,t0&u1; r = t1^t2
  return nu0|((r^u2)<<1)|(((t1&t2)|(r&u2))<<2)

W14_CODE = tuple(-1 if b in W14_FIX0 else (-2 if b in W14_FIX1 else (0 if b not in (23,25,29,31) else b)) for b in range(32))
W15_CODE = tuple(-2 if b==17 else (-1 if b in (25,27) else (0 if b not in (4,14,16,19,21,23,26,28,29,31) else b)) for b in range(32))
CEQ_OK = [False]*160; CEQ_NU = [0]*160
for _u in range(5):
  _c = _u-2
  for _dcb in (0,1):
    for _c13 in (0,1):
      for _m9p in (0,1):
        for _c13p in (0,1):
          for _m9 in (0,1):
            _idx = ((((_u<<1)|_dcb)<<1|_c13)<<1|_m9p)<<2|(_c13p<<1)|_m9
            _ref = _dcb+_c13+_m9p-_c13p-_m9+_c
            if not (_ref&1): CEQ_OK[_idx] = True; CEQ_NU[_idx] = (_ref>>1)+2
CEQ_OK,CEQ_NU = tuple(CEQ_OK),tuple(CEQ_NU)

def compress41_lsb(b0,b1):
  def full(cv,blk):
    w = list(blk)
    for i in range(16,41): w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
    a,b,c,d,e,f,g,h = cv
    for i in range(41):
      t1 = (h+S1(e)+ch(e,f,g)+K[i]+w[i])&M; t2 = (S0(a)+maj(a,b,c))&M
      h,g,f,e = g,f,e,(d+t1)&M; d,c,b,a = c,b,a,(t1+t2)&M
    return ((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
  return full(full(full(IV,b0),b1),[0x80000000]+[0]*14+[1024])[7]&1

def count_f13_lo7_pass(S16,S16p,w15,w14,br):
  A16,A15,A14,A13,E16,E15,E14,E13 = S16
  A16p,A15p,A14p,A13p,E16p,E15p,E14p,E13p = S16p
  T1_15 = (A16-(S0(A15)+maj(A15,A14,A13)))&M; T1_15p = (A16p-(S0(A15p)+maj(A15p,A14p,A13p)))&M
  A12,A12p = (E16-T1_15)&M,(E16p-T1_15p)&M
  C15 = (T1_15-S1(E15)-ch(E15,E14,E13)-K[15])&M; C15p = (T1_15p-S1(E15p)-ch(E15p,E14p,E13p)-K[15])&M
  T1_14 = (A15-(S0(A14)+maj(A14,A13,A12)))&M; T1_14p = (A15p-(S0(A14p)+maj(A14p,A13p,A12p)))&M
  A11,A11p = (E15-T1_14)&M,(E15p-T1_14p)&M
  C14,C14p = (T1_14-S1(E14)-K[14])&M,(T1_14p-S1(E14p)-K[14])&M
  T1_13 = (A14-(S0(A13)+maj(A13,A12,A11)))&M; T1_13p = (A14p-(S0(A13p)+maj(A13p,A12p,A11p)))&M
  A10,A10p = (E14-T1_13)&M,(E14p-T1_13p)&M
  C13_b,C13p_b = (T1_13-S1(E13)-K[13])&M,(T1_13p-S1(E13p)-K[13])&M
  T1_12 = (A13-(S0(A12)+maj(A12,A11,A10)))&M; T1_12p = (A13p-(S0(A12p)+maj(A12p,A11p,A10p)))&M
  A9,A9p = (E13-T1_12)&M,(E13p-T1_12p)&M
  T1_11 = (A12-(S0(A11)+maj(A11,A10,A9)))&M; T1_11p = (A12p-(S0(A11p)+maj(A11p,A10p,A9p)))&M
  e12,e12p = (C15-w15)&M,(C15p-((w15+DW15)&M))&M
  e11 = (C14-ch(E14,E13,e12)-w14)&M; e11p = (C14p-ch(E14p,E13p,e12p)-((w14+DW14[br])&M))&M
  c13,c13p = (C13_b-ch(E13,e12,e11))&M,(C13p_b-ch(E13p,e12p,e11p))&M
  a8,a8p = (e12-T1_11)&M,(e12p-T1_11p)&M
  t1_10 = (A11-(S0(A10)+maj(A10,A9,a8)))&M; t1_10p = (A11p-(S0(A10p)+maj(A10p,A9p,a8p)))&M
  a7,a7p = (e11-t1_10)&M,(e11p-t1_10p)&M
  ka6 = (A10-(S0(A9)+maj(A9,a8,a7)))&M; ka6p = (A10p-(S0(A9p)+maj(A9p,a8p,a7p)))&M
  eq_ok = ((c13p-c13-DW13+S0(A9p)-A10p-S0(A9)+A10+maj(A9p,a8p,a7p)-maj(A9,a8,a7)-DW5[br])&M)==0
  dC12_b = ((T1_12p-S1(e12p))-(T1_12-S1(e12))-DW12_4[0])&M
  dK8 = ((S0(a8p)-A9p)-(S0(a8)-A9))&M
  hits = 0
  for rep in F13_REPS:
    e10,e10p = (c13-rep)&M,(c13p-((rep+DW13)&M))&M
    a6,a6p = (e10-ka6)&M,(e10p-ka6p)&M
    dE9 = (dC12_b-(ch(e12p,e11p,e10p)-ch(e12,e11,e10)))&M
    if ((dE9+dK8+(maj(a8p,a7p,a6p)-maj(a8,a7,a6)))&127)==0: hits += 1
  return hits,eq_ok

def run_one_outer(st,step_cap):
  u = [rng_u32(st) for _ in range(6)]
  A16 = (u[0]&(~(CXA|0x58A91495)&M))|(CXA|0x50081084)
  db = u[1]&(~0x22140240&M); AL15,AR15 = db|0x02000040,db|0x20140200
  gb = u[2]&(~(0x00082200|0x50A11494)&M); EL16,ER16 = gb|0x40001284,gb|0x40083084
  hb = u[3]&(~0x20040200&M); ER14 = u[4]|0x40000200; EL14 = (ER14+0x7FFFFE00)&M
  S18 = (B7_A18,A16,AL15,u[5],B7_E18,EL16,hb|0x20040200,EL14)
  S18p = (B7_A18,A16,AR15,u[5]^DW17,B7_E18,ER16,hb,ER14)
  S16 = step_bwd(step_bwd(S18,B7_RW17,K[17]),B7_RW16,K[16])
  S16p = step_bwd(step_bwd(S18p,B7_RW17^DW17,K[17]),(B7_RW16+DW16)&M,K[16])
  A16s,A15,A14,A13,E16s,E15,E14,E13 = S16; A16p,A15p,A14p,A13p,E16p,E15p,E14p,E13p = S16p
  T1_15 = (A16s-(S0(A15)+maj(A15,A14,A13)))&M; T1_15p = (A16p-(S0(A15p)+maj(A15p,A14p,A13p)))&M
  A12,A12p = (E16s-T1_15)&M,(E16p-T1_15p)&M
  C15 = (T1_15-S1(E15)-ch(E15,E14,E13)-K[15])&M; C15p = (T1_15p-S1(E15p)-ch(E15p,E14p,E13p)-K[15])&M
  T1_14 = (A15-(S0(A14)+maj(A14,A13,A12)))&M; T1_14p = (A15p-(S0(A14p)+maj(A14p,A13p,A12p)))&M
  A11,A11p = (E15-T1_14)&M,(E15p-T1_14p)&M
  C14,C14p = (T1_14-S1(E14)-K[14])&M,(T1_14p-S1(E14p)-K[14])&M
  T1_13 = (A14-(S0(A13)+maj(A13,A12,A11)))&M; T1_13p = (A14p-(S0(A13p)+maj(A13p,A12p,A11p)))&M
  A10,A10p = (E14-T1_13)&M,(E14p-T1_13p)&M
  dC13 = ((T1_13p-S1(E13p))-(T1_13-S1(E13))-DW13)&M
  T1_12 = (A13-(S0(A12)+maj(A12,A11,A10)))&M; T1_12p = (A13p-(S0(A12p)+maj(A12p,A11p,A10p)))&M
  A9,A9p = (E13-T1_12)&M,(E13p-T1_12p)&M
  T1_11 = (A12-(S0(A11)+maj(A11,A10,A9)))&M; T1_11p = (A12p-(S0(A11p)+maj(A11p,A10p,A9p)))&M
  K10,K10p = (S0(A10)-A11)&M,(S0(A10p)-A11p)&M
  base = dC13+((S0(A9p)-A10p)-(S0(A9)-A10))
  DC = tuple((base-DW5[b])&M for b in range(4))
  brw = tuple(((C15>>b)&1,(C15p>>b)&1,(T1_11>>b)&1,(T1_11p>>b)&1,(C14>>b)&1,(C14p>>b)&1,(K10>>b)&1,(K10p>>b)&1,(E14>>b)&1,(E14p>>b)&1,(E13>>b)&1,(E13p>>b)&1,(A10>>b)&1,(A10p>>b)&1,(A9>>b)&1,(A9p>>b)&1,(DW15>>b)&1,((DC[0]>>b)&1,(DC[1]>>b)&1,(DC[2]>>b)&1,(DC[3]>>b)&1),((DW14[0]>>b)&1,(DW14[1]>>b)&1,(DW14[2]>>b)&1,(DW14[3]>>b)&1)) for b in range(32))
  leaves = []; steps = 0; stack = [(0,0,0,0,0,0,0,0,0,0,0,0,0,2)]
  ok_t,nu_t = CEQ_OK,CEQ_NU
  while stack:
    if steps>=step_cap: break
    b,w15,w14,ce12,cw15p,ce12p,ca8,ca8p,be11,cw14p,be11p,ca7,ca7p,ceq_u = stack.pop()
    if b==32: leaves.append((w15,w14)); continue
    b1 = (((w14>>20)&1)^1) if b>20 else 0
    b0 = (((w14>>24)&1)^1) if b>24 else 0
    br = (b0<<1)|b1
    c15b,c15pb,t11b,t11pb,c14b,c14pb,k10b,k10pb,e14b,e14pb,e13b,e13pb,a10b,a10pb,a9b,a9pb,dw15b,dcb_t,dw14_t = brw[b]
    dcb,dw14b = dcb_t[br],dw14_t[br]
    wc = W15_CODE[b]
    if wc==0: r15 = (0,1)
    elif wc==-2: r15 = (1,)
    elif wc==-1: r15 = (0,)
    elif b in (4,21): r15 = ((w15&1)^1,)
    elif b==14: r15 = (((w15>>10)&1)^1,)
    elif b==16: r15 = (((w15>>12)&1)^1,)
    elif b==19: r15 = ((w15>>10)&1,)
    elif b==23: r15 = (((w15>>6)&1)^b1,)
    elif b==26: r15 = (((w15>>16)^(w15>>23)^(w15>>24))&1,)
    elif b==28: r15 = (((w15>>13)&1)^1,)
    elif b==29: r15 = ((w15>>8)&1,)
    else: r15 = (((w15>>10)&1)^b0,)
    c14k = W14_CODE[b]
    if c14k==-1: r14 = (0,)
    elif c14k==-2: r14 = (1,)
    elif c14k==0: r14 = (0,1)
    elif b==23: r14 = (((w14>>12)&1)^1,)
    elif b==25: r14 = ((w14>>10)&1,)
    elif b==29: r14 = (((w14>>10)&1)^1,)
    else: r14 = (((w14>>10)^(w14>>27)^1)&1,)
    sh,nb = 1<<b,b+1; bix = ((ceq_u<<1)|dcb)<<4
    for b15 in r15:
      if steps>=step_cap: break
      steps += 1
      sw15p = b15+dw15b+cw15p; w15pb,ncw15p = sw15p&1,sw15p>>1
      e12b = c15b^b15^ce12; nce12 = ((c15b^1)&(b15|ce12))|(b15&ce12)
      e12pb = c15pb^w15pb^ce12p; nce12p = ((c15pb^1)&(w15pb|ce12p))|(w15pb&ce12p)
      a8b = e12b^t11b^ca8; nca8 = ((e12b^1)&(t11b|ca8))|(t11b&ca8)
      a8pb = e12pb^t11pb^ca8p; nca8p = ((e12pb^1)&(t11pb|ca8p))|(t11pb&ca8p)
      ch14 = e12b^(e14b&(e13b^e12b)); ch14p = e12pb^(e14pb&(e13pb^e12pb))
      mj10 = a9b^((a10b^a9b)&(a8b^a9b)); mj10p = a9pb^((a10pb^a9pb)&(a8pb^a9pb))
      nw15 = w15|sh if b15 else w15
      for b14 in r14:
        sw14p = b14+dw14b+cw14p; w14pb,ncw14p = sw14p&1,sw14p>>1
        s11 = ch14+b14+be11; e11b,nbe11 = (c14b^s11)&1,(s11+1-c14b)>>1
        s11p = ch14p+w14pb+be11p; e11pb,nbe11p = (c14pb^s11p)&1,(s11p+1-c14pb)>>1
        sa7 = e11b+k10b+mj10+ca7; a7b,nca7 = sa7&1,sa7>>1
        sa7p = e11pb+k10pb+mj10p+ca7p; a7pb,nca7p = sa7p&1,sa7p>>1
        ch13 = e11b^(e13b&(e12b^e11b)); ch13p = e11pb^(e13pb&(e12pb^e11pb))
        mj9 = a8b^((a9b^a8b)&(a7b^a8b)); mj9p = a8pb^((a9pb^a8pb)&(a7pb^a8pb))
        idx = bix|(ch13<<3)|(mj9p<<2)|(ch13p<<1)|mj9
        if not ok_t[idx]: continue
        stack.append((nb,nw15,w14|sh if b14 else w14,nce12,ncw15p,nce12p,nca8,nca8p,nbe11,ncw14p,nbe11p,nca7,nca7p,nu_t[idx]))
  return S16,S16p,steps,leaves

def run_trial(seed_hex):
  st = [int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8],"big")]
  ceq_u_ok = 1
  for ceq in range(-2,3):
    u = ceq+2
    for dcb in (0,1):
      for c13 in (0,1):
        for m9p in (0,1):
          for c13p in (0,1):
            for m9 in (0,1):
              ref = dcb+c13+m9p-c13p-m9+ceq
              if (dcb^c13^m9p^c13p^m9^(u&1))!=(ref&1): ceq_u_ok = 0
              if not (ref&1) and bool_ceq_next_u(dcb,c13,m9p,c13p,m9,u)!=(ref>>1)+2: ceq_u_ok = 0
  f13_set = set(); f13_ok = 1
  for bases,tgts in ((F13_A_T,F13_A_TGT),(F13_B_T,F13_B_TGT)):
    for c in range(4):
      lo7 = bases[c*3]&127
      for ti in range(3):
        base = bases[c*3+ti]
        for g in range(4):
          w = base^(0x80 if (g&1) else 0)^(0x440000 if (g&2) else 0)
          if (w&127)!=lo7 or ((s0((w+DW13)&M)-s0(w))&M)!=tgts[ti]: f13_ok = 0
          f13_set.add(w)
  f13_96_ok = 1 if (f13_ok and len(f13_set)==96) else 0
  tw4_ok=1;B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);E3=B6[:3]+B6[4:]
  for dw,(b0,e0) in((0x0c03b9a8,(0xbd2c2929,None)),(0x0c03c9a8,(0xbd0c2929,None)),(0xec03b968,(0xbd2ca929,0xbd29a929)),(0xec03c968,(0xbd0ca929,0xbd09a929))):
    ws={b0^sum(B6[i]for i in range(6)if(m>>i)&1)for m in range(64)}
    if e0:ws|={e0^sum(E3[i]for i in range(5)if(m>>i)&1)for m in range(32)}
    if len(ws)!=(96 if e0 else 64) or any(((s1((w+DW16)&M)-s1(w))&M)!=((-dw)&M)or((s0((w+DW16)&M)-s0(w))&M)!=((-DW15)&M)for w in ws):tw4_ok=0
  cal_w15_sum = cal_w15_m2 = cal_eq14_sum = cal_f13_lo7 = leaf_bad = 0
  br_cnt = [0,0,0,0]
  for _ in range(N_CAL_OUTERS):
    S16,S16p,ws,leaves = run_one_outer(st,CAL_STEP_CAP)
    cal_w15_sum += ws; cal_w15_m2 += ws*ws; cal_eq14_sum += len(leaves)
    for w15,w14 in leaves:
      br = ((((w14>>24)&1)^1)<<1)|(((w14>>20)&1)^1); br_cnt[br] += 1
      if ((s0((w15+DW15)&M)-s0(w15))&M)!=((-DW14[br])&M): leaf_bad += 1
      if ((s0((w14+DW14[br])&M)-s0(w14))&M)!=((-DW13)&M): leaf_bad += 1
      fh,eo = count_f13_lo7_pass(S16,S16p,w15,w14,br); cal_f13_lo7 += fh
      if not eo: leaf_bad += 1
  f12_hits = [0,0,0,0]
  for di,dw12 in enumerate(DW12_4):
    for _ in range(N_F12_DRAWS):
      w12 = rng_u32(st)
      if ((s0((w12+dw12)&M)-s0(w12))&M)==DS0_W12_TGT: f12_hits[di] += 1
  c1_hits = 0
  for _ in range(N_C1_DRAWS):
    w11 = rng_u32(st); d = (s0((w11+DW11)&M)-s0(w11))&M
    if (d>>16) in SUP_HI and (d&0xFFFF) in SUP_LO: c1_hits += 1
  rch_bad = rch_sols = 0
  for i in range(12):
    E,Ep,F,Fp = rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023
    C,dE,Mv,Mp = rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023
    N,Np,Ka,tgt = rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023,rng_u32(st)&1023
    hm = i&1
    sols = rch_iter_all_nbits(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,10)
    bf = [w for w in range(1024) if (((ch(Ep,Fp,((C-w)+dE)&1023)-ch(E,F,(C-w)&1023))-hm*(maj(Mp,Np,((C-w)-Ka)&1023)-maj(Mv,N,((C-w)-Ka)&1023)))&1023)==tgt]
    if set(sols)!=set(bf) or len(sols)!=len(bf): rch_bad += 1
    rch_sols += len(sols)
  for hm in (0,1):
    fm = 0
    while bin(fm).count("1")<5: fm |= 1<<(rng_u32(st)&31)
    if hm==0: E,F,Ep,Fp = fm,M,M,0; Mv,Mp,N,Np = rng_u32(st),rng_u32(st),rng_u32(st),rng_u32(st)
    else: E,F,Ep,Fp = M,0,M,0; Mv,N,Mp,Np = fm,M,0,0
    Ka,C,dE,w0 = rng_u32(st),rng_u32(st),0x80000000,rng_u32(st)
    g0 = (C-w0)&M; gp0,a0 = (g0+dE)&M,(g0-Ka)&M
    tgt = ((ch(Ep,Fp,gp0)-ch(E,F,g0))-hm*(maj(Mp,Np,a0)-maj(Mv,N,a0)))&M
    sols = rch_iter_all_nbits(E,Ep,F,Fp,C,dE,Mv,Mp,N,Np,Ka,hm,tgt,32)
    if w0 not in sols or len(sols)!=32: rch_bad += 1
    for w in sols:
      g = (C-w)&M; gp,a = (g+dE)&M,(g-Ka)&M
      if (((ch(Ep,Fp,gp)-ch(E,F,g))-hm*(maj(Mp,Np,a)-maj(Mv,N,a)))&M)!=tgt: rch_bad += 1
    rch_sols += len(sols)
  b0 = [rng_u32(st) for _ in range(16)]; b1a = [rng_u32(st) for _ in range(16)]
  pa = compress41_lsb(b0,b1a)
  msg_a = b"".join(struct.pack(">I",x) for x in (b0+b1a)).hex(); msg_b = None
  for ctr in range(1,16):
    b1b = list(b1a); b1b[15] = (b1b[15]^ctr)&M
    if compress41_lsb(b0,b1b)==pa:
      msg_b = b"".join(struct.pack(">I",x) for x in (b0+b1b)).hex(); break
  all_ok = 1 if (PIN_OK and ceq_u_ok and f13_96_ok and tw4_ok and leaf_bad==0 and rch_bad==0 and cal_w15_sum>=1) else 0
  obs = {"const_pin_ok":PIN_OK,"ceq_u_ok":ceq_u_ok,"f13_96_ok":f13_96_ok,"tw4_ok":tw4_ok,"cal_w15_sum":cal_w15_sum,"cal_w15_m2":round(cal_w15_m2/float(N_CAL_OUTERS),2),"cal_eq14_sum":cal_eq14_sum,"cal_eq14_br_max":max(br_cnt),"cal_f13_lo7_pass":cal_f13_lo7,"leaf_bad":leaf_bad,"f12_hi_sum":f12_hits[0]+f12_hits[2],"f12_lo_sum":f12_hits[1]+f12_hits[3],"c1_hits":c1_hits,"rch_bad":rch_bad,"rch_sols":rch_sols,"all_ok":all_ok}
  return (msg_a if (msg_b and all_ok) else None),(msg_b if all_ok else None),obs

def main():
  req = json.loads(sys.stdin.read())
  out = [{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]} for it in req["trials"] for r in (run_trial(it["seed"]),)]
  n = len(out)
  if n>=64 and (sum(x["observations"]["cal_w15_sum"] for x in out)<4000*n or sum(x["observations"]["cal_eq14_sum"] for x in out)<6*n or sum(x["observations"]["cal_f13_lo7_pass"] for x in out)<1 or any(x["observations"]["leaf_bad"] for x in out)):
    for x in out: x["observations"]["all_ok"]=0; x["message_a_hex"]=x["message_b_hex"]=None
  sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))

if __name__=="__main__": main()
