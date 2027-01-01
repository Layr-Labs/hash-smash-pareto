import hashlib,math
M=0xFFFFFFFF;M64=(1<<64)-1
K41=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1)
DK=0x80000000;CA0=0x0b4d133c;CE0=0x8aa5001a;APM=0xa2140240;W17R=0x9f925b84;W16L=0xfd0c39ad;W15L=0x956a1434
DW16=0xeeffe000;DW15=0x09fe0000;DW14=0x7eabbe80;DW13=0x20c810a2;DW12=0xffdfd000;DW11=0x0c03b9a8;DW10=0xbffe7c41;DW5=0x81544180
XA=0xa2140240;ME4=0x201c2000;VE4=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;E1_19=0x20040200;DE18=0x7ffffe00
MU0=0x58a91495;VU0=0x50081084;MU2=0x50a11494;VU2=0x40001084;MU4=0x40000200
F13_32=(0x8f387479,0x8f3874f9,0x8f3a7c78,0x8f3a7cf8,0x8f7c7479,0x8f7c74f9,0x8f7e7c78,0x8f7e7cf8,0x8fbc7c78,0x8fbc7cf8,0x8fbe7479,0x8fbe74f9,0x8ff87c78,0x8ff87cf8,0x8ffa7479,0x8ffa74f9,0xcf3c7e7c,0xcf3c7efc,0xcf3e767d,0xcf3e76fd,0xcf787e7c,0xcf787efc,0xcf7a767d,0xcf7a76fd,0xcfb8767d,0xcfb876fd,0xcfba7e7c,0xcfba7efc,0xcffc767d,0xcffc76fd,0xcffe7e7c,0xcffe7efc)
BWL=(0x5f27ece8,0xafbbb638,0x2222222a,0x33333334,0x44444444,0x3a09687c,0x55555555,0xa73cbf81,0x300684ed,0xe3af1660,0xce929a26,0x8df3f981,0x4a4e6110,0x8f387479,0x79ff8282,0x956a1434)
BWR=(0x5f27ece8,0xafbbb638,0x2222222a,0x33333334,0x44444444,0xbb5da9fc,0x55555555,0xcb8d7ab4,0x6f071cd0,0x3b1ef8f0,0x8e911667,0x99f7b329,0x4a2e3110,0xb000851b,0xf8ab4102,0x9f681434)
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(e,f,g):return(e&f)^(~e&M&g)
def mj(a,b,c):return(a&b)^(a&c)^(b&c)
def ds0(w,d):return(s0((w+d)&M)-s0(w))&M
def ds1(w,d):return(s1((w+d)&M)-s1(w))&M
def sm64(s):
 s=(s+0x9e3779b97f4a7c15)&M64;z=((s^(s>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64
 return s,z^(z>>31)
def step(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+ch(e,f,g)+K41[r]+w)&M;t2=(S0(a)+mj(a,b,c))&M
 return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def czero(L,R,kc,te):
 lt=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+kc)&M;rt=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+kc)&M
 if((L[3]+lt-R[3]-rt)&M)!=te:return 0
 return int(((lt+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt+S0(R[0])+mj(R[0],R[1],R[2]))&M))
_INV=None
def inv_s0(y):
 global _INV
 if _INV is None:
  aug=[1<<(32+r)for r in range(32)]
  for b in range(32):
   yy=s0(1<<b)
   for r in range(32):
    if(yy>>r)&1:aug[r]|=1<<b
  for col in range(32):
   piv=next(r for r in range(col,32)if(aug[r]>>col)&1);aug[col],aug[piv]=aug[piv],aug[col]
   for r in range(32):
    if r!=col and(aug[r]>>col)&1:aug[r]^=aug[col]
  cv=[0]*32
  for c in range(32):
   for r in range(32):
    if(aug[r]>>(32+c))&1:cv[c]|=1<<r
  T=[[0]*256 for _ in range(4)]
  for b in range(4):
   for v in range(256):
    a=0
    for k in range(8):
     if(v>>k)&1:a^=cv[b*8+k]
    T[b][v]=a
  _INV=T
 return _INV[0][y&255]^_INV[1][(y>>8)&255]^_INV[2][(y>>16)&255]^_INV[3][y>>24]
_SG=None
def sg_tables():
 global _SG
 if _SG is None:
  s0b=(13,24,28);s1b=(12,14,21);col=[]
  for b in range(32):
   y0=s0(1<<b);y1=s1(1<<b);m=0
   for k in range(3):
    if(y0>>s0b[k])&1:m|=1<<k
   for k in range(3):
    if(y1>>s1b[k])&1:m|=1<<(3+k)
   col.append(m)
  y0=s0(W17R);y1=s1(W17R);tg=0
  for k in range(3):
   if(y0>>s0b[k])&1:tg|=1<<k
  for k in range(3):
   if(y1>>s1b[k])&1:tg|=1<<(3+k)
  dp=[[0]*256 for _ in range(33)]
  for c in range(4):dp[32][(c<<6)|tg]=1
  for b in range(31,-1,-1):
   ca=(CA0>>b)&1;ce=(CE0>>b)&1;xa=(XA>>b)&1;ap=(APM>>b)&1;me=(ME4>>b)&1;ve=(VE4>>b)&1;pc=col[b];nx=dp[b+1];cu=dp[b]
   for s in range(256):
    cA=(s>>7)&1;cE=(s>>6)&1;par=s&63;acc=0;sA0=ca+cA;sE0=ce+cE
    if(not xa or(sA0&1)==ap)and(not me or(sE0&1)==ve):acc+=nx[((sA0>>1)<<7)|((sE0>>1)<<6)|par]
    sA1=sA0+1;sE1=sE0+1
    if(not xa or(sA1&1)==ap)and(not me or(sE1&1)==ve):acc+=nx[((sA1>>1)<<7)|((sE1>>1)<<6)|(par^pc)]
    cu[s]=acc
  _SG=(col,dp,dp[0][0])
 return _SG
def sg_draw(rng):
 col,dp,tot=sg_tables();rng,z=sm64(rng);pick=z%tot;s=0;w=0
 for b in range(32):
  ca=(CA0>>b)&1;ce=(CE0>>b)&1;xa=(XA>>b)&1;ap=(APM>>b)&1;me=(ME4>>b)&1;ve=(VE4>>b)&1;pc=col[b]
  cA=(s>>7)&1;cE=(s>>6)&1;par=s&63;sA0=ca+cA;sE0=ce+cE;ns0=((sA0>>1)<<7)|((sE0>>1)<<6)|par
  w0=dp[b+1][ns0]if((not xa or(sA0&1)==ap)and(not me or(sE0&1)==ve))else 0
  if pick<w0:s=ns0
  else:
   pick-=w0;w|=1<<b;sA1=sA0+1;sE1=sE0+1;s=((sA1>>1)<<7)|((sE1>>1)<<6)|(par^pc)
 return rng,w
_KAT=None
def kat():
 global _KAT
 if _KAT is not None:return _KAT
 col,dp,tot=sg_tables();bad=0;rng=0x123456789ABCDEF0
 for _ in range(200):
  rng,w=sg_draw(rng)
  if((CA0+w)&XA)!=APM or((CE0+w)&ME4)!=VE4 or ds0(w,DK)!=((0-DW16)&M)or ds1(w,DK)!=((0-DW12)&M):bad+=1
 sbad=0;WL=list(BWL);WR=list(BWR)
 for t in range(16,41):
  WL.append((s1(WL[t-2])+WL[t-7]+s0(WL[t-15])+WL[t-16])&M);WR.append((s1(WR[t-2])+WR[t-7]+s0(WR[t-15])+WR[t-16])&M)
 if WL[16]!=W16L or(WR[16]-WL[16])&M!=DW16:sbad|=1
 if WL[17]!=W17R or(WR[17]-WL[17])&M!=DK:sbad|=2
 if any(WL[t]!=WR[t]for t in range(18,26)):sbad|=4
 if(WR[26]-WL[26])&M!=DK:sbad|=8
 if any(WL[t]!=WR[t]for t in range(27,41)):sbad|=16
 _KAT=(tot,bad,sbad);return _KAT
def build_core(src_seed,ci):
 WL=list(BWL);WR=list(BWR);w13=F13_32[ci&31];WL[13]=w13;WR[13]=(w13+DW13)&M
 f26=(0-(ds0(w13,DW13)+DW12))&M;cst=src_seed;u=[]
 for _ in range(6):cst,z=sm64(cst);u.append(z&M)
 u0,u1,u2,u3,u4,u5=u
 A16=(u0&~(XA|MU0)&M)|(APM|VU0);db=u1&~MA19&M;AL15=db|A1_19;AR15=db|A2_19
 gb=u2&~(ME20|MU2)&M;EL16=gb|(E1_20|VU2);ER16=gb|(E2_20|VU2);hb=u3&~ME19&M;EL15=hb|E1_19;ER15=hb
 ER14=u4|MU4;EL14=(ER14+DE18)&M;AL14=u5;AR14=AL14^DK
 S18L=[CA0,A16,AL15,AL14,CE0,EL16,EL15,EL14];S18R=[CA0,A16,AR15,AR14,CE0,ER16,ER15,ER14]
 A17=(CA0+W17R)&M;E17=(CE0+W17R)&M;a17s=(A17-S0(A16))&M
 T1L=(a17s-mj(A16,AL15,AL14))&M;T1R=(a17s-mj(A16,AR15,AR14))&M
 AL13=(E17-T1L)&M;AR13=(E17-T1R)&M
 EL13=(T1L-S1(EL16)-ch(EL16,EL15,EL14)-K41[17]-W17R)&M;ER13=(T1R-S1(ER16)-ch(ER16,ER15,ER14)-K41[17]-(W17R+DK))&M
 T16L=(A16-S0(AL15)-mj(AL15,AL14,AL13))&M;T16R=(A16-S0(AR15)-mj(AR15,AR14,AR13))&M
 AL12=(EL16-T16L)&M;AR12=(ER16-T16R)&M
 EL12=(T16L-S1(EL15)-ch(EL15,EL14,EL13)-K41[16]-W16L)&M;ER12=(T16R-S1(ER15)-ch(ER15,ER14,ER13)-K41[16]-(W16L+DW16))&M
 SL16=[AL15,AL14,AL13,AL12,EL15,EL14,EL13,EL12];SR16=[AR15,AR14,AR13,AR12,ER15,ER14,ER13,ER12]
 L=step(step(SL16,W16L,16),0,17);R=step(step(SR16,(W16L+DW16)&M,16),DK,17)
 return dict(WL=WL,WR=WR,f26=f26,L18=L,R18=R,SL16=SL16,SR16=SR16,ok=int(L==S18L and R==S18R))
def run_core(c,rng,N0):
 L0=c['L18'];R0=c['R18'];WL0=c['WL'];WR0=c['WR'];f26t=c['f26']
 dEt=(0x01f00040,0,0,DK);cur=[]
 cw6=(WL0[14]+WL0[5])&M;cw4=(WL0[13]+s0(WL0[5]))&M;cw3=WL0[12];cw1=(s1(WL0[15])+WL0[10])&M;cw0=(s1(WL0[14])+WL0[9])&M
 bad0=berr=0;n0=0
 for _ in range(N0):
  rng,w17=sg_draw(rng);rng,z=sm64(rng);w18=z&M
  L=list(L0);R=list(R0);L[0]=(L[0]+w17)&M;R[0]=(R[0]+w17)&M;L[4]=(L[4]+w17)&M;R[4]=(R[4]+w17)&M
  L=step(L,w18,18);R=step(R,w18,18)
  if((L[0]-R[0])&M)!=DK or L[4]!=R[4]:bad0+=1;continue
  if czero(L,R,K41[19],dEt[0]):cur.append((L,R,w17,w18,0,0,0))
 n0=len(cur);lens=[n0]
 for st in(1,2,3):
  nxt=[];bf=(1,2048,32,16)[st];kc=K41[19+st];te=dEt[st]
  for(L,R,w17,w18,w19,w20,w21)in cur:
   for _ in range(bf):
    rng,z=sm64(rng);w=z&M
    Ln=step(L,w,18+st);Rn=step(R,w,18+st)
    if czero(Ln,Rn,kc,te):
     nxt.append((Ln,Rn,w17,w18,w if st==1 else w19,w if st==2 else w20,w if st==3 else w21))
  cur=nxt;lens.append(len(cur))
 r23=r24=r25=r41=f26=0;hits=[]
 for(Lp,Rp,w17,w18,w19,w20,w21)in cur:
  WL=[0]*41;WR=[0]*41
  for j in range(5,16):WL[j]=WL0[j];WR[j]=WR0[j]
  WL[6]=WR[6]=inv_s0((w21-s1(w19)-cw6)&M);WL[4]=WR[4]=(w20-s1(w18)-cw4)&M
  WL[3]=WR[3]=(w19-s1(w17)-cw3-s0(WL[4]))&M;WL[2]=WR[2]=(w18-s1(W16L)-WL0[11]-s0(WL[3]))&M
  WL[1]=WR[1]=(w17-cw1-s0(WL[2]))&M;WL[0]=WR[0]=(W16L-cw0-s0(WL[1]))&M
  for t in range(16,41):
   WL[t]=(s1(WL[t-2])+WL[t-7]+s0(WL[t-15])+WL[t-16])&M;WR[t]=(s1(WR[t-2])+WR[t-7]+s0(WR[t-15])+WR[t-16])&M
  if WL[16]!=W16L or WL[17]!=w17 or WL[18]!=w18 or WL[19]!=w19 or WL[20]!=w20 or WL[21]!=w21 or(WR[16]-WL[16])&M!=DW16 or(WR[17]-WL[17])&M!=DK:berr+=1;continue
  for t in range(18,26):
   if WL[t]!=WR[t]:bad0+=1
  if((WR[26]-WL[26])&M)!=DK or WL[27]!=WR[27]:bad0+=1
  L=list(Lp);R=list(Rp)
  L=step(L,WL[22],22);R=step(R,WR[22],22)
  if not czero(L,R,K41[23],0):continue
  r23+=1;L=step(L,WL[23],23);R=step(R,WR[23],23)
  if not czero(L,R,K41[24],0):continue
  r24+=1;L=step(L,WL[24],24);R=step(R,WR[24],24)
  if not czero(L,R,K41[25],0):continue
  r25+=1;L=step(L,WL[25],25);R=step(R,WR[25],25);L=step(L,WL[26],26);R=step(R,WR[26],26)
  eq27=int(L==R);isf=int(ds1(WL[26],DK)==f26t)
  for rq in range(27,41):L=step(L,WL[rq],rq);R=step(R,WL[rq],rq)
  if eq27 and L==R:
   r41+=1;hits.append((tuple(WL[:16]),tuple(WR[:16]),isf))
   if isf:f26+=1
 return dict(st=lens,r23=r23,r24=r24,r25=r25,r41=r41,f26=f26,bad0=bad0,berr=berr,hits=hits)
def fips_replay(WL16,WR16,SL16,SR16):
 if tuple(WL16)==tuple(WR16):return 0
 def ex(W):
  W=list(W)
  while len(W)<41:
   n=len(W);a=W[n-2];b=W[n-15]
   x=(((a>>17)|(a<<15))^((a>>19)|(a<<13))^(a>>10))&M;y=(((b>>7)|(b<<25))^((b>>18)|(b<<14))^(b>>3))&M
   W.append((x+W[n-7]+y+W[n-16])&M)
  return W
 def run(S,W):
  a,b,c,d,e,f,g,h=S
  for r in range(16,41):
   E=(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M;A=(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M
   t1=(h+E+((e&f)^(~e&g&M))+K41[r]+W[r])&M;t2=(A+((a&b)^(a&c)^(b&c)))&M
   h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
  return[a,b,c,d,e,f,g,h]
 return int(run(SL16,ex(WL16))==run(SR16,ex(WR16)))
PANEL_RATE=147709/(288*131072.0)
def rt(sb,ti):
 tot,dpbad,sbad=kat()
 kat_ok=int(tot==190464 and dpbad==0 and sbad==0)
 nc=16 if ti==0 else 1;n0=1024 if ti==0 else 32
 draws=hits=f26=ver=bad=s0n=s3n=0;core_ok=1;per=[]
 for ci in range(nc):
  h=hashlib.sha256(sb+b'r41-regen-core'+bytes([ti&255,ci])).digest()
  src=int.from_bytes(h[:8],'big');rng=int.from_bytes(h[8:16],'big')
  c=build_core(src,(ti*16+ci)&31);core_ok&=c['ok']
  r=run_core(c,rng,n0);draws+=n0;hits+=r['r41'];f26+=r['f26'];bad+=r['bad0']+r['berr'];s0n+=r['st'][0];s3n+=r['st'][3];per.append(r['r41'])
  for wl,wr,isf in r['hits']:
   if isf:ver+=fips_replay(wl,wr,c['SL16'],c['SR16'])
 rate=hits/draws;ratio=rate/PANEL_RATE;heavy=int(ti==0)
 sd=math.sqrt(max(hits,1)*0.125*0.875);z=(f26-hits*0.125)/sd
 mp=hits/nc;dsp=(sum((x-mp)**2 for x in per)/max(1,nc-1))/mp if(nc>1 and mp>0)else 0.0
 ok_h=int(hits>=20 and 0.5<=ratio<=2.0 and abs(z)<=4.0)if heavy else 1
 comp=int(kat_ok and core_ok and bad==0 and ver==f26 and ok_h)
 return{'kat_ok':kat_ok,'cores_ok':core_ok,'cores':nc,'draws':draws,'stage0_surv':s0n,'stage3_surv':s3n,'hits':hits,'hits_f26':f26,'pairs_replayed':ver,'f26_z':round(z,3)if heavy else 0,'schedule_bad':bad,'hit_rate_e4':round(rate*1e4,3),'rate_vs_panel':round(ratio,4)if heavy else 0,'dispersion':round(dsp,3),'complete':comp}
def main():
 import sys,json
 rq=json.loads(sys.stdin.read());o=[]
 for t in rq.get('trials',[]):
  ti=int(t.get('trial',t.get('trial_index',0)));o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()