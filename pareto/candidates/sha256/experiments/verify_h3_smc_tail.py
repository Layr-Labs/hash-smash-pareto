import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
_B=zlib.decompress(base64.b64decode("eNoBoAJf/ZgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpLpRFcY0omuMKQTXWGhY+3ajjrQnDnM/QhymPsR5DD3IyEluV9CSnK/SGnuV5DS3K/sWLN2MfUx9a4XacN5lo+3PtEVRpXmfJQPdKQZ96wfKwcdaE7nfoeE60RTONaJpnBFVxr5rxdpw3uWj7c60RVGdKIrjM39Cilzv0JK5n6FlLiE81NZCej581JhjbVYZAsUv6HSMXk33f7h/iMUBWV8xUXb8wLp80v/VSK11IpDdWxaymn1MchtTXxhVcDDfsmq+E+KQ0BN4k5MBDK+1yP1LEU/aWyKqmmXIuBszTyd1VOHaLakJj2tfaiK/Er7JxmDw7kA9nKuWzMSIMXntfHTxNlqqDHXsBA46rvXbkzOfeBavxFzaFIpH8lLQY0YEK/Kugp1i1kXMWgEYuz3a70XxgbKceCKnxEVWWoon4mHwZ+wq2OGgwOGlIzfupp8Vzl9cxLBaxtD4U/68tqHalar561sICYsazWGoTgCXs7B+bYFWNnWt5yoEM1LpEELUQA3NVFQ4JkpP4Oxe09FIzpCtoi97bY1ONl4qLSnkI2HJPwCft3Djq6rnOtWg73EpiAXuw9pAOe16Gq0mJedLkveG0BmRiZTIdRJLiAEWpKBmdqpZZ9rZhLzWg1a4STfrmvsQF6lJFxJNFrzMPkIsCFEskx9jdrZRZ8NVyry2s2VYR+JSoQ="));K40=struct.unpack_from("<40I",_B,0);S0C=struct.unpack_from("<32I",_B,160)
RPC=[(v[:8],(0,0,0,0,42238192,1431655765,0)+v[8:15]+(3311304755,524285411),(0,0,0,0,2185805936)+v[15:24]+(3411836979,239064547)) for v in (struct.unpack_from("<24I",_B,288+96*i) for i in range(4))]
B31=0x80000000
RCA=0x0B4D133C;RCE=0x8AA5001A;RW16=0x9ED25B84
DW15=0xEEFFE000;DW12=0xFF17F0A2;DW11=0xFFE03000;DW4=0x7FC43F80
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A119=0x02000040;A219=0x20140200
ME20=0x00082200;E120=0x00000200;E220=0x00082000
ME19=0x20040200;E119=0x20040200;E219=0x00000000
DE18=0x7FFFFE00
EX_S4=(0x5F2FC60B,0x8D993376,0x0E830E42,0x1CB15299,0x805C4800,0x00808600,0x1BC92FC7,0xCD6C2FDB)
EX_WL=(0,0,0,0,0x028480F0,0x55555555,0x12BBFE71,0x41F79F1A,0x3E06AD1F,0xE7DEB537,0xC9AC5280,0x4262CE15,0xA1BBBC37,0xDF99FF36,0xC55E8033,0x1F3FF5E3,0x9ED25B84)
def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def d0a(w,d): return (_s0((w+d)&M32)-_s0(w))&M32
def d1a(w,d): return (_s1((w+d)&M32)-_s1(w))&M32
def _mk_s0i():
 out=[]
 for k in range(4):
  sh=8*k;t=[]
  for v in range(256):
   a=0
   for b in range(8):
    if (v>>b)&1: a^=S0C[sh+b]
   t.append(a)
  out.append(tuple(t))
 return tuple(out)
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
def s0i(y): return S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+((((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M32)+((e&f)^((~e&M32)&g))+k+w)&M32
 t2=(((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M32)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+((((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))&M32)+((le&lf)^((~le&M32)&lg))+kc)&M32
 rt1=(rh+((((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))&M32)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 lt2=(((((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))&M32)+((la&lb)^(la&lc)^(lb&lc)))&M32
 rt2=(((((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))&M32)+((ra&rb)^(ra&rc)^(rb&rc)))&M32
 return ((lt1+lt2)&M32)==((rt1+rt2)&M32)
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(40): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K40[r])
 return tuple((cv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h)))
def r32(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,(z^(z>>31))&M32
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in (0,1):
    sa=bca+u+ca;se=bce+u+ce
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;ca_b=(RCA>>sh)&255;ce_b=(RCE>>sh)&255;ma_b=(CXA>>sh)&255;me_b=(CME>>sh)&255;ve_b=(CVE>>sh)&255
  ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns_=[];ps=[];ac=0
   for v in range(256):
    sa=ca_b+v+ca;se=ce_b+v+ce
    if ((sa&ma_b)==ma_b) and ((se&me_b)==ve_b):
     ns=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][ns]
     if ct: ac+=ct;vs.append(v<<sh);ns_.append(ns);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns_)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st=(st+0x9E3779B97F4A7C15)&M64;z0=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
  r0=(((z0^(z0>>27))*0x94D049BB133111EB)&M64);r0^=(r0>>31)
  st=(st+0x9E3779B97F4A7C15)&M64;z1=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
  r1=(((z1^(z1>>27))*0x94D049BB133111EB)&M64);r1^=(r1>>31)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if ((((w>>7)|(w<<25))^((w>>18)|(w<<14))^(w>>3))&0x11002000)==0:
   if ((((w>>17)|(w<<15))^((w>>19)|(w<<13))^(w>>10))&0x00205000)==0x00004000: return st,w
def rrc(s4,wl,wr):
 L=tuple(s4);R=tuple(s4)
 for r in range(4,16): L=stp(*L,wl[r],K40[r]);R=stp(*R,wr[r],K40[r])
 L=stp(*L,RW16,K40[16]);R=stp(*R,(RW16+B31)&M32,K40[16])
 ok=(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[0]-RW16)&M32)==RCA
 and ((L[4]-RW16)&M32)==RCE and (L[1]&CXA)==CXA
 and (L[2]^R[2])==MA19 and (L[3]^R[3])==B31 and (L[5]^R[5])==ME20
 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M32)==DE18)
 return ok,(RCA,L[1],L[2],L[3],RCE,L[5],L[6],L[7]),(RCA,R[1],R[2],R[3],RCE,R[5],R[6],R[7])
def mcs(st):
 st,u0=r32(st);st,u1=r32(st);st,u2=r32(st);st,u3=r32(st);st,u4=r32(st);st,u5=r32(st)
 a15=(u0&(~CXA&M32))|CXA;db=u1&(~MA19&M32);gb=u2&(~ME20&M32);hb=u3&(~ME19&M32)
 er13=u4;el13=(er13+DE18)&M32;al13=u5;ar13=al13^B31
 return st,(RCA,a15,db|A119,al13,RCE,gb|E120,hb|E119,el13),(RCA,a15,db|A219,ar13,RCE,gb|E220,hb|E219,er13)
def rsmc(s64):
 st=s64^0x534D433430434F52;N0=8192;BF=(1,1024,32,8);TW=float(N0*1024*32*8)
 dEt=(0x01F00040,0,0,B31,0,0,0);cps=[];tb0=tbe=ts25=ts26=tr40=tf25=rok=0;m32=M32
 for s4,wl,wr in RPC:
  okc,bL,bR=rrc(s4,wl,wr)
  if okc: rok+=1
  c_w3=(wl[12]+_s0(wl[4]))&m32;c_w2=wl[11];c_w1=(_s1(wl[15])+wl[10])&m32;c_w0=(_s1(wl[14])+wl[9])&m32;c_w5=(wl[13]+wl[4])&m32
  cur=[];k17=K40[17];k18=K40[18]
  for _ in range(N0):
   st,w16=sw16(st);st,w17=r32(st)
   L=((bL[0]+w16)&m32,bL[1],bL[2],bL[3],(bL[4]+w16)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w16)&m32,bR[1],bR[2],bR[3],(bR[4]+w16)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w17,k17);R=stp(*R,w17,k17)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k18,dEt[0]): cur.append((L,R,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   bf=BF[si];k_w=K40[17+si];kc=K40[18+si];te=dEt[si]
   for L,R,w16,w17,w18,w19,w20 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,k_w);R2=stp(*R,w,k_w)
     if chk(L2,R2,kc,te):
      if si==1: nxt.append((L2,R2,w16,w17,w,0,0))
      elif si==2: nxt.append((L2,R2,w16,w17,w18,w,0))
      else: nxt.append((L2,R2,w16,w17,w18,w19,w))
   cur=nxt
  cr40=0
  for L,R,w16,w17,w18,w19,w20 in cur:
   W=[0]*40
   for idx in range(4,16): W[idx]=wl[idx]
   W[3]=(w19-_s1(w17)-c_w3)&m32;W[2]=(w18-_s1(w16)-c_w2-_s0(W[3]))&m32
   W[1]=(w17-c_w1-_s0(W[2]))&m32;W[0]=(w16-c_w0-_s0(W[1]))&m32;W[5]=s0i((w20-_s1(w18)-c_w5)&m32)
   for t in range(16,40): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16]!=w16 or W[17]!=w17 or W[18]!=w18 or W[19]!=w19 or W[20]!=w20: tbe+=1;continue
   okt=True
   for rs in (21,22,23):
    L=stp(*L,W[rs],K40[rs]);R=stp(*R,W[rs],K40[rs])
    Lc=stp(*L,0,K40[rs+1]);Rc=stp(*R,0,K40[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L=stp(*L,W[24],K40[24]);R=stp(*R,W[24],K40[24])
   if tuple((L[i]-R[i])&m32 for i in range(8))==(0,0,0,0,0,0,0,B31): ts25+=1
   L=stp(*L,W[25],K40[25]);R=stp(*R,(W[25]+B31)&m32,K40[25])
   if L==R: ts26+=1
   for rq in range(26,40): L=stp(*L,W[rq],K40[rq]);R=stp(*R,W[rq],K40[rq])
   if L==R:
    cr40+=1;tr40+=1
    if d1a(W[25],B31)==0x00205000: tf25+=1
  cps.append(cr40/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_n_final":tr40,
 "smc_s25_eq":ts25,"smc_s26_eq":ts26,"smc_r40_eq":tr40,"smc_f25_40r":tf25,
 "smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5000;NW=16;SW=128;N=NW*SW
 cf4=csg=c25=cj=0
 ta=(EX_S4[3],EX_S4[2],EX_S4[1],EX_S4[0]);a2,a1,e4,e3,e2s,e1s=EX_S4[2],EX_S4[3],EX_S4[4],EX_S4[5],EX_S4[6],EX_S4[7]
 for _ in range(NW):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,w15b=r32(st)
  for j in range(SW):
   cv1=c40(IV,pf+[(w15b+j)&M32])
   A0,B0=cv1[0],cv1[1]
   e2=(a2-(_S0(a1)+((a1&A0)^(a1&B0)^(A0&B0)))+cv1[2])&M32;w5p=(EX_WL[5]+e2s-e2)&M32
   e1=(a1-(_S0(A0)+((A0&B0)^(A0&cv1[2])^(B0&cv1[2])))+cv1[3])&M32
   ch_s=(e4&e3)^((~e4&M32)&e2s);ch_n=(e4&e3)^((~e4&M32)&e2);w4p=(EX_WL[4]+(e1s+ch_s)-(e1+ch_n))&M32
   sa,sb,sc,sd,se,sf,sg,sh=cv1;w03=[]
   for r in range(4):
    t1=(ta[r]-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K40[r])&M32
    w03.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K40[r])
   W=w03+[w4p,w5p]+list(EX_WL[6:16])
   for t in range(16,26): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   w16,w25=W[16],W[25]
   ef4=1 if ((((d0a(w4p,DW4)+DW12)>>16)&0xF)==0) else 0
   esg=1 if (((RCA+w16)&0x00000240)==0x00000240 and ((RCE+w16)&0x00042000)==0x00040000) else 0
   ef25=1 if (d1a(w25,B31)==0x00205000) else 0
   cf4+=ef4;csg+=esg;c25+=ef25
   if ef4 and esg and ef25: cj+=1
 p65=[];m=M32;k15=K40[15];ks=K40[16:]
 for _ in range(15): st,x=r32(st);p65.append(x)
 st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF
 a15,b15,c15,d15,e15,f15,g15,h15=IV
 for r in range(15): a15,b15,c15,d15,e15,f15,g15,h15=stp(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K40[r])
 w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14=p65
 s24=set();c24=h16=h20=0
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
  v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16;h20+=(a&0xFFFFF)==t20
  if v in s24: c24+=1
  else: s24.add(v)
 return {"h1_w65k_col24":c24,"h1_w65k_hit16":h16,"h1_w65k_hit20":h20,"h2_f4_cnt":cf4,"h2_sg_cnt":csg,"h2_f25_cnt":c25,"h2_joint3_cnt":cj}
def main():
 req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w16=sw16(st)
   L=((bL[0]+w16)&M32,bL[1],bL[2],bL[3],(bL[4]+w16)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w16)&M32,bR[1],bR[2],bR[3],(bR[4]+w16)&M32,bR[5],bR[6],bR[7])
   st,w17=r32(st);L=stp(*L,w17,K40[17]);R=stp(*R,w17,K40[17])
   obs={"r17_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
