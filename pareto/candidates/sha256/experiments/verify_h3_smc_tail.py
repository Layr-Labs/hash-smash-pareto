import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
_B=zlib.decompress(base64.b64decode("eNoBoAJf/ZgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpLpRFcY0omuMKQTXWGhY+3ajjrQnDnM/QhymPsR5DD3IyEluV9CSnK/SGnuV5DS3K/sWLN2MfUx9a4XacN5lo+3PtEVRpXmfJQPdKQZ96wfKwcdaE7nfoeE60RTONaJpnBFVxr5rxdpw3uWj7c60RVGdKIrjM39Cilzv0JK5n6FlLiE81NZCej581JhjbVYZAsUv6HSMXk33f7h/iMUBWV8xUXb8wLp80v/VSK11IpDdWxaymn1MchtTXxhVcDDfsmq+E+KQ0BN4k5MBDK+1yP1LEU/aWyKqmmXIuBszTyd1VOHaLakJj2tfaiK/Er7JxmDw7kA9nKuWzMSIMXntfHTxNlqqDHXsBA46rvXbkzOfeBavxFzaFIpH8lLQY0YEK/Kugp1i1kXMWgEYuz3a70XxgbKceCKnxEVWWoon4mHwZ+wq2OGgwOGlIzfupp8Vzl9cxLBaxtD4U/68tqHalar561sICYsazWGoTgCXs7B+bYFWNnWt5yoEM1LpEELUQA3NVFQ4JkpP4Oxe09FIzpCtoi97bY1ONl4qLSnkI2HJPwCft3Djq6rnOtWg73EpiAXuw9pAOe16Gq0mJedLkveG0BmRiZTIdRJLiAEWpKBmdqpZZ9rZhLzWg1a4STfrmvsQF6lJFxJNFrzMPkIsCFEskx9jdrZRZ8NVyry2s2VYR+JSoQ="));K40=struct.unpack_from("<40I",_B,0);S0_INV_COLS=struct.unpack_from("<32I",_B,160)
REAL_PHASE1_CORES=[(v[:8],(0,0,0,0,42238192,1431655765,0)+v[8:15]+(3311304755,524285411),(0,0,0,0,2185805936)+v[15:24]+(3411836979,239064547)) for v in (struct.unpack_from("<24I",_B,288+96*i) for i in range(4))]
B31_DK=0x80000000
RING_CA=0x0B4D133C;RING_CE=0x8AA5001A;RING_W16_REF=0x9ED25B84
RING_DW15=0xEEFFE000;RING_DW12=0xFF17F0A2;RING_DW11=0xFFE03000;RING_DW4=0x7FC43F80
CORE_XA=0xA2140240;CORE_ME4=0x201C2000;CORE_VE4=0x20140000
CORE_M_A19=0x22140240;CORE_A1_19=0x02000040;CORE_A2_19=0x20140200
CORE_M_E20=0x00082200;CORE_E1_20=0x00000200;CORE_E2_20=0x00082000
CORE_M_E19=0x20040200;CORE_E1_19=0x20040200;CORE_E2_19=0x00000000
CORE_DE18=0x7FFFFE00
EX_S4=(0x5F2FC60B,0x8D993376,0x0E830E42,0x1CB15299,0x805C4800,0x00808600,0x1BC92FC7,0xCD6C2FDB)
EX_WL=(0,0,0,0,0x028480F0,0x55555555,0x12BBFE71,0x41F79F1A,0x3E06AD1F,0xE7DEB537,0xC9AC5280,0x4262CE15,0xA1BBBC37,0xDF99FF36,0xC55E8033,0x1F3FF5E3,0x9ED25B84)
def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def ds0_add(w,d): return (_s0((w+d)&M32)-_s0(w))&M32
def ds1_add(w,d): return (_s1((w+d)&M32)-_s1(w))&M32
def _mk_s0i():
 out=[]
 for k in range(4):
  sh=8*k;t=[]
  for v in range(256):
   a=0
   for b in range(8):
    if (v>>b)&1: a^=S0_INV_COLS[sh+b]
   t.append(a)
  out.append(tuple(t))
 return tuple(out)
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
def s0_inv(y): return S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
def step40(a,b,c,d,e,f,g,h,w,k):
 t1=(h+((((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M32)+((e&f)^((~e&M32)&g))+k+w)&M32
 t2=(((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M32)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk_step(L,R,k_chk,tgt_e):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+((((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))&M32)+((le&lf)^((~le&M32)&lg))+k_chk)&M32
 rt1=(rh+((((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))&M32)+((re&rf)^((~re&M32)&rg))+k_chk)&M32
 if ((ld+lt1-rd-rt1)&M32)!=tgt_e: return False
 lt2=(((((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))&M32)+((la&lb)^(la&lc)^(lb&lc)))&M32
 rt2=(((((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))&M32)+((ra&rb)^(ra&rc)^(rb&rc)))&M32
 return ((lt1+lt2)&M32)==((rt1+rt2)&M32)
def compress40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(40): a,b,c,d,e,f,g,h=step40(a,b,c,d,e,f,g,h,W[r],K40[r])
 return tuple((cv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h)))
def rng_u32(st):
 st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return st,(z^(z>>31))&M32
def build_sg_byte_dp():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RING_CA>>b)&1;bce=(RING_CE>>b)&1;ma=(CORE_XA>>b)&1;me=(CORE_ME4>>b)&1;ve=(CORE_VE4>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in (0,1):
    sa=bca+u+ca;se=bce+u+ce
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 chunks=[]
 for k in range(4):
  sh=8*k;ca_b=(RING_CA>>sh)&255;ce_b=(RING_CE>>sh)&255;ma_b=(CORE_XA>>sh)&255;me_b=(CORE_ME4>>sh)&255;ve_b=(CORE_VE4>>sh)&255
  ch_k=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vals=[];nss=[];prefs=[];acc=0
   for v in range(256):
    sa=ca_b+v+ca;se=ce_b+v+ce
    if ((sa&ma_b)==ma_b) and ((se&me_b)==ve_b):
     ns=((sa>>8)<<1)|(se>>8);cnt=dp[sh+8][ns]
     if cnt: acc+=cnt;vals.append(v<<sh);nss.append(ns);prefs.append(acc)
   ch_k.append((acc,tuple(prefs),tuple(vals),tuple(nss)))
  chunks.append(tuple(ch_k))
 return tuple(chunks)
SG_CHUNKS=build_sg_byte_dp()
def sample_sg_w16(st):
 c0,c1,c2,c3=SG_CHUNKS;br=bisect.bisect_right
 while True:
  st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z0=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  r0=(((z0^(z0>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF);r0^=(r0>>31)
  st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z1=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  r1=(((z1^(z1>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF);r1^=(r1>>31)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&0xFFFFFFFF)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&0xFFFFFFFF)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if ((((w>>7)|(w<<25))^((w>>18)|(w<<14))^(w>>3))&0x11002000)==0:
   if ((((w>>17)|(w<<15))^((w>>19)|(w<<13))^(w>>10))&0x00205000)==0x00004000: return st,w
def replay_real_core_s17(s4,wl,wr):
 L=tuple(s4);R=tuple(s4)
 for r in range(4,16): L=step40(*L,wl[r],K40[r]);R=step40(*R,wr[r],K40[r])
 L=step40(*L,RING_W16_REF,K40[16]);R=step40(*R,(RING_W16_REF+B31_DK)&M32,K40[16])
 ok=(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[0]-RING_W16_REF)&M32)==RING_CA
 and ((L[4]-RING_W16_REF)&M32)==RING_CE and (L[1]&CORE_XA)==CORE_XA
 and (L[2]^R[2])==CORE_M_A19 and (L[3]^R[3])==B31_DK and (L[5]^R[5])==CORE_M_E20
 and (L[6]^R[6])==CORE_M_E19 and ((L[7]-R[7])&M32)==CORE_DE18)
 return ok,(RING_CA,L[1],L[2],L[3],RING_CE,L[5],L[6],L[7]),(RING_CA,R[1],R[2],R[3],RING_CE,R[5],R[6],R[7])
def make_core_s17(st):
 st,u0=rng_u32(st);st,u1=rng_u32(st);st,u2=rng_u32(st);st,u3=rng_u32(st);st,u4=rng_u32(st);st,u5=rng_u32(st)
 a15=(u0&(~CORE_XA&M32))|CORE_XA;db=u1&(~CORE_M_A19&M32);gb=u2&(~CORE_M_E20&M32);hb=u3&(~CORE_M_E19&M32)
 er13=u4;el13=(er13+CORE_DE18)&M32;al13=u5;ar13=al13^B31_DK
 return st,(RING_CA,a15,db|CORE_A1_19,al13,RING_CE,gb|CORE_E1_20,hb|CORE_E1_19,el13),(RING_CA,a15,db|CORE_A2_19,ar13,RING_CE,gb|CORE_E2_20,hb|CORE_E2_19,er13)
def run_live_fips_sched_smc_real_cores(seed_u64):
 st=seed_u64^0x534D433430434F52;N0=8192;B_FAC=(1,1024,32,8);TOT_W=float(N0*1024*32*8)
 dEt=(0x01F00040,0,0,B31_DK,0,0,0);core_ps=[];tot_bad0=tot_biject_err=tot_s25=tot_s26=tot_r40=tot_f25_40r=real_ok=0;m32=M32
 for s4,wl,wr in REAL_PHASE1_CORES:
  ok_c,bL,bR=replay_real_core_s17(s4,wl,wr)
  if ok_c: real_ok+=1
  c_w3=(wl[12]+_s0(wl[4]))&m32;c_w2=wl[11];c_w1=(_s1(wl[15])+wl[10])&m32;c_w0=(_s1(wl[14])+wl[9])&m32;c_w5=(wl[13]+wl[4])&m32
  cur=[];k17=K40[17];k18=K40[18]
  for _ in range(N0):
   st,w16=sample_sg_w16(st);st,w17=rng_u32(st)
   L=((bL[0]+w16)&m32,bL[1],bL[2],bL[3],(bL[4]+w16)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w16)&m32,bR[1],bR[2],bR[3],(bR[4]+w16)&m32,bR[5],bR[6],bR[7])
   L=step40(*L,w17,k17);R=step40(*R,w17,k17)
   if ((L[0]-R[0])&m32)!=B31_DK or L[4]!=R[4]: tot_bad0+=1;continue
   if chk_step(L,R,k18,dEt[0]): cur.append((L,R,w16,w17,0,0,0))
  for step_i in (1,2,3):
   nxt=[]
   if not cur: break
   bf=B_FAC[step_i];k_w=K40[17+step_i];k_chk=K40[18+step_i];tgt_e=dEt[step_i]
   for L,R,w16,w17,w18,w19,w20 in cur:
    for _ in range(bf):
     st,w=rng_u32(st);L2=step40(*L,w,k_w);R2=step40(*R,w,k_w)
     if chk_step(L2,R2,k_chk,tgt_e):
      if step_i==1: nxt.append((L2,R2,w16,w17,w,0,0))
      elif step_i==2: nxt.append((L2,R2,w16,w17,w18,w,0))
      else: nxt.append((L2,R2,w16,w17,w18,w19,w))
   cur=nxt
  c_r40=0
  for L,R,w16,w17,w18,w19,w20 in cur:
   W=[0]*40
   for idx in range(4,16): W[idx]=wl[idx]
   W[3]=(w19-_s1(w17)-c_w3)&m32;W[2]=(w18-_s1(w16)-c_w2-_s0(W[3]))&m32
   W[1]=(w17-c_w1-_s0(W[2]))&m32;W[0]=(w16-c_w0-_s0(W[1]))&m32;W[5]=s0_inv((w20-_s1(w18)-c_w5)&m32)
   for t in range(16,40): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16]!=w16 or W[17]!=w17 or W[18]!=w18 or W[19]!=w19 or W[20]!=w20: tot_biject_err+=1;continue
   ok_tail=True
   for r_step in (21,22,23):
    L=step40(*L,W[r_step],K40[r_step]);R=step40(*R,W[r_step],K40[r_step])
    Lchk=step40(*L,0,K40[r_step+1]);Rchk=step40(*R,0,K40[r_step+1])
    if Lchk[0]!=Rchk[0] or Lchk[4]!=Rchk[4]: ok_tail=False;break
   if not ok_tail: continue
   L=step40(*L,W[24],K40[24]);R=step40(*R,W[24],K40[24])
   if tuple((L[i]-R[i])&m32 for i in range(8))==(0,0,0,0,0,0,0,B31_DK): tot_s25+=1
   L=step40(*L,W[25],K40[25]);R=step40(*R,(W[25]+B31_DK)&m32,K40[25])
   if L==R: tot_s26+=1
   for r_q in range(26,40): L=step40(*L,W[r_q],K40[r_q]);R=step40(*R,W[r_q],K40[r_q])
   if L==R:
    c_r40+=1;tot_r40+=1
    if ds1_add(W[25],B31_DK)==0x00205000: tot_f25_40r+=1
  core_ps.append(c_r40/TOT_W)
 mean_p=sum(core_ps)/len(core_ps) if core_ps else 0.0
 return {"real_cores_ok":real_ok,"biject_err":tot_biject_err,"smc_bad0":tot_bad0,"smc_n_final":tot_r40,
 "smc_s25_eq":tot_s25,"smc_s26_eq":tot_s26,"smc_r40_eq":tot_r40,"smc_f25_40r":tot_f25_40r,
 "smc_pool_b":round(-math.log2(mean_p),4) if mean_p>0.0 else 99.0}
def run_h1_h2_swept_prefix(seed_u64):
 st=seed_u64^0x48314832454D5000;N_WIN=16;SWEEP=64;N=N_WIN*SWEEP
 bit_ones=[0]*8;nib0=[0]*16;nib1=[0]*16;c_f4=c_sg=c_f25=c_j=0
 tgt_a=(EX_S4[3],EX_S4[2],EX_S4[1],EX_S4[0]);a2,a1,e4,e3,e2s,e1s=EX_S4[2],EX_S4[3],EX_S4[4],EX_S4[5],EX_S4[6],EX_S4[7]
 for _ in range(N_WIN):
  pref=[]
  for _w in range(15): st,x=rng_u32(st);pref.append(x)
  st,w15_base=rng_u32(st)
  for j in range(SWEEP):
   cv1=compress40(IV,pref+[(w15_base+j)&M32])
   for i in range(8): bit_ones[i]+=bin(cv1[i]).count("1")
   nib0[cv1[0]&15]+=1;nib1[cv1[1]&15]+=1;A0,B0=cv1[0],cv1[1]
   e2=(a2-(_S0(a1)+((a1&A0)^(a1&B0)^(A0&B0)))+cv1[2])&M32;w5p=(EX_WL[5]+e2s-e2)&M32
   e1=(a1-(_S0(A0)+((A0&B0)^(A0&cv1[2])^(B0&cv1[2])))+cv1[3])&M32
   ch_s=(e4&e3)^((~e4&M32)&e2s);ch_n=(e4&e3)^((~e4&M32)&e2);w4p=(EX_WL[4]+(e1s+ch_s)-(e1+ch_n))&M32
   sa,sb,sc,sd,se,sf,sg,sh=cv1;w03=[]
   for r in range(4):
    t1=(tgt_a[r]-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K40[r])&M32
    w03.append(wr);sa,sb,sc,sd,se,sf,sg,sh=step40(sa,sb,sc,sd,se,sf,sg,sh,wr,K40[r])
   W=w03+[w4p,w5p]+list(EX_WL[6:16])
   for t in range(16,26): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   w16,w25=W[16],W[25]
   e_f4=1 if ((((ds0_add(w4p,RING_DW4)+RING_DW12)>>16)&0xF)==0) else 0
   e_sg=1 if (((RING_CA+w16)&0x00000240)==0x00000240 and ((RING_CE+w16)&0x00042000)==0x00040000) else 0
   e_f25=1 if (ds1_add(w25,B31_DK)==0x00205000) else 0
   c_f4+=e_f4;c_sg+=e_sg;c_f25+=e_f25
   if e_f4 and e_sg: c_j+=1
 bit_fracs=[round(x/(N*32.0),4) for x in bit_ones]
 chi0=sum(((x-N/16.0)**2)/(N/16.0) for x in nib0);chi1=sum(((x-N/16.0)**2)/(N/16.0) for x in nib1)
 p65=[];m=M32;k15=K40[15];ks=K40[16:]
 for _w in range(15): st,x=rng_u32(st);p65.append(x)
 st,wb=rng_u32(st)
 a15,b15,c15,d15,e15,f15,g15,h15=IV
 for r in range(15): a15,b15,c15,d15,e15,f15,g15,h15=step40(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K40[r])
 w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14=p65
 nib65=[0]*16;seen38=set();col38=0;b1_65=0
 for cvi in range(65536):
  a,b,c,d,e,f,g,h=a15,b15,c15,d15,e15,f15,g15,h15
  W=[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,(wb+cvi)&m]
  t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g))+k15+W[15])&m
  t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&m
  a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
  for r in range(24):
   x=W[r+14];y=W[r+1]
   wn=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[r+9]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[r])&m
   W.append(wn)
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g))+ks[r]+wn)&m
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&m
   a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
  nib65[a&15]+=1;b1_65+=(a&1)
  if b in seen38: col38+=1
  else: seen38.add(b)
 chi65=sum(((x-4096.0)**2)/4096.0 for x in nib65)
 bal65=1 if (0.485<=b1_65/65536.0<=0.515 and all(0.47<=f<=0.53 for f in bit_fracs)) else 0
 return {"h1_bal_ok":bal65,"h1_w65k_col32":col38,"h1_w65k_chi2":round(chi65,2),"h2_f4_cnt":c_f4,"h2_sg_cnt":c_sg,"h2_f25_cnt":c_f25,"h2_joint_cnt":c_j}
def main():
 req=json.loads(sys.stdin.read());trials_out=[]
 for item in req.get("trials",[]):
  tid=int(item.get("trial",item.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{item['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=run_live_fips_sched_smc_real_cores(st);obs.update(run_h1_h2_swept_prefix(st))
  else:
   st,bL,bR=make_core_s17(st);st,w16=sample_sg_w16(st)
   L=((bL[0]+w16)&M32,bL[1],bL[2],bL[3],(bL[4]+w16)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w16)&M32,bR[1],bR[2],bR[3],(bR[4]+w16)&M32,bR[5],bR[6],bR[7])
   st,w17=rng_u32(st);L=step40(*L,w17,K40[17]);R=step40(*R,w17,K40[17])
   obs={"r17_det_ok":1 if (((L[0]-R[0])&M32)==B31_DK and L[4]==R[4]) else 0}
  trials_out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials_out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
