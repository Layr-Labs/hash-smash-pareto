import base64,bisect,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;RCA=0x0B4D133C;RCE=0x8AA5001A;RW16=0x9ED25B84;DW4=0x7FC43F80;DW12=0xFF17F0A2
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1=0x02000040;A2=0x20140200;ME20=0x82200;E1=0x200;E2=0x82000;ME19=0x20040200;DE18=0x7FFFFE00
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
IV=_u("6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19")
EXS=_u("5f2fc60b8d9933760e830e421cb15299805c4800008086001bc92fc7cd6c2fdb")
EXW=(0,0,0,0)+_u("028480f05555555512bbfe7141f79f1a3e06ad1fe7deb537c9ac52804262ce15a1bbbc37df99ff36c55e80331f3ff5e39ed25b84")
_B=zlib.decompress(base64.b64decode("eNoBoAJf/ZgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpLpRFcY0omuMKQTXWGhY+3ajjrQnDnM/QhymPsR5DD3IyEluV9CSnK/SGnuV5DS3K/sWLN2MfUx9a4XacN5lo+3PtEVRpXmfJQPdKQZ96wfKwcdaE7nfoeE60RTONaJpnBFVxr5rxdpw3uWj7c60RVGdKIrjM39Cilzv0JK5n6FlLiE81NZCej581JhjbVYZAsUv6HSMXk33f7h/iMUBWV8xUXb8wLp80v/VSK11IpDdWxaymn1MchtTXxhVcDDfsmq+E+KQ0BN4k5MBDK+1yP1LEU/aWyKqmmXIuBszTyd1VOHaLakJj2tfaiK/Er7JxmDw7kA9nKuWzMSIMXntfHTxNlqqDHXsBA46rvXbkzOfeBavxFzaFIpH8lLQY0YEK/Kugp1i1kXMWgEYuz3a70XxgbKceCKnxEVWWoon4mHwZ+wq2OGgwOGlIzfupp8Vzl9cxLBaxtD4U/68tqHalar561sICYsazWGoTgCXs7B+bYFWNnWt5yoEM1LpEELUQA3NVFQ4JkpP4Oxe09FIzpCtoi97bY1ONl4qLSnkI2HJPwCft3Djq6rnOtWg73EpiAXuw9pAOe16Gq0mJedLkveG0BmRiZTIdRJLiAEWpKBmdqpZZ9rZhLzWg1a4STfrmvsQF6lJFxJNFrzMPkIsCFEskx9jdrZRZ8NVyry2s2VYR+JSoQ="));K=struct.unpack_from("<40I",_B,0);SC=struct.unpack_from("<32I",_B,160)
RPC=[(v[:8],(0,0,0,0,42238192,1431655765,0)+v[8:15]+(3311304755,524285411),(0,0,0,0,2185805936)+v[15:24]+(3411836979,239064547)) for v in (struct.unpack_from("<24I",_B,288+96*i) for i in range(4))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g)
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def _mki():
 o=[]
 for k in range(4):
  t=[]
  for v in range(256):
   a=0
   for b in range(8):
    if (v>>b)&1: a^=SC[8*k+b]
   t.append(a)
  o.append(tuple(t))
 return tuple(o)
I0,I1,I2,I3=_mki()
s0i=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,kc,te):
 lt1=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+kc)&M;rt1=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+kc)&M
 return ((L[3]+lt1-R[3]-rt1)&M)==te and ((lt1+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt1+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40): s=stp(*s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca0,ce0,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=ca0+u+(s>>1);se=ce0+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab,ceb,mab,meb,veb=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if (sa&mab)==mab and (se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000: return st,w
def rrc(s4,wl,wr):
 L=R=tuple(s4)
 for r in range(4,16): L=stp(*L,wl[r],K[r]);R=stp(*R,wr[r],K[r])
 L=stp(*L,RW16,K[16]);R=stp(*R,(RW16+D)&M,K[16])
 ok=(L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and ((L[0]-RW16)&M)==RCA and ((L[4]-RW16)&M)==RCE and (L[1]&CXA)==CXA and (L[2]^R[2])==MA19 and (L[3]^R[3])==D and (L[5]^R[5])==ME20 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M)==DE18)
 return ok,(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]
def mcs(st):
 u=[]
 for _ in range(6): st,x=r32(st);u.append(x)
 a15=(u[0]&~CXA&M)|CXA;db=u[1]&~MA19&M;gb=u[2]&~ME20&M;hb=u[3]&~ME19&M
 return st,(RCA,a15,db|A1,u[5],RCE,gb|E1,hb|ME19,(u[4]+DE18)&M),(RCA,a15,db|A2,u[5]^D,RCE,gb|E2,hb,u[4])
def rsmc(s64):
 st=s64^0x534D433430434F52;N0=8192;BF=(1,1024,32,8);TW=float(N0*1024*32*8);dEt=(0x01F00040,0,0,D)
 cps=[];tb0=tbe=ts25=ts26=tr40=tf25=rok=0
 for s4,wl,wr in RPC:
  okc,bL,bR=rrc(s4,wl,wr);rok+=int(okc)
  cw3=(wl[12]+s0(wl[4]))&M;cw2=wl[11];cw1=(s1(wl[15])+wl[10])&M;cw0=(s1(wl[14])+wl[9])&M;cw5=(wl[13]+wl[4])&M;cur=[]
  for _ in range(N0):
   st,w16=sw16(st);st,w17=r32(st)
   L=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   if ((L[0]-R[0])&M)!=D or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,K[18],dEt[0]): cur.append((L,R,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   bf=BF[si];kw,kc,te=K[17+si],K[18+si],dEt[si]
   for L,R,w16,w17,w18,w19,w20 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te): nxt.append((L2,R2,w16,w17,w if si==1 else w18,w if si==2 else w19,w if si==3 else w20))
   cur=nxt
  cr40=0
  for L,R,w16,w17,w18,w19,w20 in cur:
   W=[0]*4+list(wl[4:16])+[0]*24
   W[3]=(w19-s1(w17)-cw3)&M;W[2]=(w18-s1(w16)-cw2-s0(W[3]))&M;W[1]=(w17-cw1-s0(W[2]))&M;W[0]=(w16-cw0-s0(W[1]))&M;W[5]=s0i((w20-s1(w18)-cw5)&M)
   for t in range(16,40): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w16,w17,w18,w19,w20]: tbe+=1;continue
   okt=True
   for rs in (21,22,23):
    L=stp(*L,W[rs],K[rs]);R=stp(*R,W[rs],K[rs]);Lc=stp(*L,0,K[rs+1]);Rc=stp(*R,0,K[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L=stp(*L,W[24],K[24]);R=stp(*R,W[24],K[24])
   if tuple((L[i]-R[i])&M for i in range(8))==(0,0,0,0,0,0,0,D): ts25+=1
   L=stp(*L,W[25],K[25]);R=stp(*R,(W[25]+D)&M,K[25])
   if L==R: ts26+=1
   for rq in range(26,40): L=stp(*L,W[rq],K[rq]);R=stp(*R,W[rq],K[rq])
   if L==R:
    cr40+=1;tr40+=1
    if d1a(W[25],D)==0x205000: tf25+=1
  cps.append(cr40/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_n_final":tr40,"smc_s25_eq":ts25,"smc_s26_eq":ts26,"smc_r40_eq":tr40,"smc_f25_40r":tf25,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5000;cf4=csg=c25=cj=0;a2,a1,e4,e3,e2s,e1s=EXS[2:]
 for _ in range(16):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,wb=r32(st)
  for j in range(128):
   cv1=c40(IV,pf+[(wb+j)&M]);A0,B0=cv1[0],cv1[1]
   e2=(a2-S0(a1)-mj(a1,A0,B0)+cv1[2])&M;w5p=(EXW[5]+e2s-e2)&M
   e1=(a1-S0(A0)-mj(A0,B0,cv1[2])+cv1[3])&M;w4p=(EXW[4]+e1s+ch(e4,e3,e2s)-e1-ch(e4,e3,e2))&M
   sa,sb,sc,sd,se,sf,sg,sh=cv1;w03=[]
   for r in range(4):
    t1=(EXS[3-r]-S0(sa)-mj(sa,sb,sc))&M;wr=(t1-sh-S1(se)-ch(se,sf,sg)-K[r])&M
    w03.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K[r])
   W=w03+[w4p,w5p]+list(EXW[6:16])
   for t in range(16,26): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
   ef4=int((((d0a(w4p,DW4)+DW12)>>16)&15)==0)
   esg=int(((RCA+W[16])&0x240)==0x240 and ((RCE+W[16])&0x42000)==0x40000)
   ef25=int(d1a(W[25],D)==0x205000)
   cf4+=ef4;csg+=esg;c25+=ef25;cj+=int(ef4 and esg and ef25)
 p65=[]
 for _ in range(15): st,x=r32(st);p65.append(x)
 st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF;s15=IV
 for r in range(15): s15=stp(*s15,p65[r],K[r])
 s24=set();c24=h16=h20=0;m=M;k15=K[15];ks=K[16:]
 for cvi in range(65536):
  a,b,c,d,e,f,g,h=s15;W=p65+[(wb+cvi)&m]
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
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode()).digest()[:8],"little")
  if tid==0: obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w16=sw16(st);st,w17=r32(st)
   L=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   obs={"r17_det_ok":int(((L[0]-R[0])&M)==D and L[4]==R[4])}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__": main()
