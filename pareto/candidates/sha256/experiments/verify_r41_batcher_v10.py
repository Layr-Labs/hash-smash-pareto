# -*- coding: utf-8 -*-
"""SHA-256 r=41 R9k_v12 w64_2arg: live 4096x4096 KEY23 k_drop=1 9/8, ring4096, v10 t=3 CV_1, Batcher(64,64)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1)
K40=(K[40]+IV[0])&M
KM=(1<<21)-1
G16=((0,1),(2,3),(4,5),(6,7),(8,9),(10,11),(12,13),(14,15),(0,2),(1,3),(4,6),(5,7),(8,10),(9,11),(12,14),(13,15),(0,4),(1,5),(2,6),(3,7),(8,12),(9,13),(10,14),(11,15),(0,8),(1,9),(2,10),(3,11),(4,12),(5,13),(6,14),(7,15),(5,10),(6,9),(3,12),(13,14),(7,11),(1,2),(4,8),(1,4),(7,13),(2,8),(11,14),(2,4),(5,6),(9,10),(11,13),(3,8),(7,12),(6,8),(10,12),(3,5),(7,9),(3,4),(5,6),(7,8),(9,10),(11,12),(6,7),(8,9))
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def rng(st):
 st[0]=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=st[0]
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def _s0i():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 return tuple(b)
S0I=_s0i()
def s0_inv(y):
 x=0
 for j in range(32):
  if(y>>j)&1:x^=S0I[j]
 return x
def c41(cv,blk):
 w=list(blk)
 for i in range(16,41):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for i in range(41):
  t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return tuple((cv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
def s12_ok():
 for c in (0,1):
  for x in (0,1):
   for b0,b1 in ((0,0),(1,0),(0,1)):
    nc=c^1;bn=b0+2*b1
    t=nc^x;cy=(nc&x)|(t&b0);r0=(cy^b1)|((cy&b1)<<1)
    if r0!=((-(c-x-bn)+1)>>1):return 0
    q=nc|x;g1=nc&x;m=q|b0;h=g1&b0;r1=(b1^m^h)|((h|(b1&q))<<1)
    if r1!=((-(c-x-1-bn)+1)>>1):return 0
 for u in range(5):
  for dcb in (0,1):
   for ch_ in (0,1):
    for mjp in (0,1):
     for chp in (0,1):
      for mj in (0,1):
       sv=dcb+ch_+mjp-chp-mj+(u-2)
       if sv&1:continue
       u0,u1,u2=u&1,(u>>1)&1,(u>>2)&1;nch,nmj=chp^1,mj^1
       p1=dcb^ch_;s1v=p1^mjp;c1=(dcb&ch_)|(p1&mjp);p2=nch^nmj;c2=(nch&nmj)|(p2&u0)
       q=c1^c2;t0=q^s1v;t1=(c1&c2)|(q&s1v);nu0=t0^u1;t2=t0&u1;nu1=t1^t2^u2;nu2=t1&(t2|u2)
       if(nu0|(nu1<<1)|(nu2<<2))!=((sv>>1)+2):return 0
 for v in range(32):
  r=v^1;c=v&1
  for i in range(1,5):vi=(v>>i)&1;r=(r&~(1<<i))|((vi^c)<<i);c&=vi
  if(r&31)!=((v+1)&31)or c!=(1 if v==31 else 0):return 0
 return 1
S12OK=s12_ok()
def w25_ok():
 for c in(0,1):
  for p in(0,1):
   for bn in(0,1,2):
    b0,b1=bn&1,(bn>>1)&1;t0=c^b0;t1=p&(t0^1);t2=b1&t1;t3=b1^t1
    if((b0^t3)|(t2<<1))!=((-(c-(p^c)-bn)+1)>>1):return 0
    u1=b0|b1;u2=p&t0;u3=b1^u2
    if((u3^1)|((u1&u3)<<1))!=((-(c-(p^c)-1-bn)+1)>>1):return 0
    for y in(0,1):
     a0=(c^1)&p;a1=(p^1)&y;a2=p^y;a3=a0^a1;a4=b0&(a2^1);a5=b1^a3;a6=a4^a5
     if(a6|((a3&(a6^1))<<1))!=((-(c-(p^c)-y-bn)+1)>>1):return 0
 for c in(0,1):
  for p in(0,1):
   for t in(0,1):
    for bn in(0,1,2):
     b0,b1=bn&1,(bn>>1)&1
     if(((b1^(p&(c^b0)))^1))!=(((-(c-(p^c)-1-bn)+1)>>1)&1):return 0
     g0=t&(b0^1);g1=c^t;g2=g1^b0;g3=p&g2;g4=g0^g3
     if(((g4^b1)^1))!=(((-(c-(p^c)-(t^1)-bn)+1)>>1)&1):return 0
 # ring4096 wraparound check matching R41_RING4096_ROT1 (4095->0, 4096->1, 4097->1, 8191->1, 8192->2)
 r=[1]+[0]*63;hi=0
 for s in range(1,8193):
  rp=r[0]&1
  for i in range(63,-1,-1):
   rn=r[i]&1;r[i]=(r[i]>>1)|(rp<<63);rp=rn
  if r[0]&1:hi+=1
  if s in(4095,4096,4097,8191,8192)and hi!=(0 if s==4095 else 2 if s==8192 else 1):return 0
 return 1 if(r[0]==1 and not any(r[1:]))else 0
W25OK=w25_ok()
def green16(a,g,sh):
 for i,j in G16:
  ai,aj=a[g+i],a[g+j]
  if(ai>>sh)>(aj>>sh):a[g+i],a[g+j]=aj,ai
def bsort(a,n,sh):
 ce=0
 for g in range(0,n,16):green16(a,g,sh);ce+=60
 p=16
 while p<n:
  blk=p<<1
  for g in range(0,n,blk):
   k=p
   while k>=1:
    st=k<<1;s=0 if k==p else k;lim=blk-k
    while s<lim:
     b=g+s
     for t in range(k):
      i,j=b+t,b+t+k;ai,aj=a[i],a[j]
      if(ai>>sh)>(aj>>sh):a[i],a[j]=aj,ai
     ce+=k;s+=st
    k>>=1
  p<<=1
 return ce
def bmerge(a,n,sh,kmin):
 ce=0;m=n>>1
 for i in range(m):
  ai,aj=a[i],a[i+m]
  if(ai>>sh)>(aj>>sh):a[i],a[i+m]=aj,ai
 ce+=m;k=m>>1
 while k>=kmin:
  st=k<<1;lim=n-k
  for s in range(k,lim,st):
   for t in range(k):
    i,j=s+t,s+t+k;ai,aj=a[i],a[j]
    if(ai>>sh)>(aj>>sh):a[i],a[j]=aj,ai
   ce+=k
  k>>=1
 return ce
def k23_ok():
 st=[0x243F6A8885A308D3];M4=4096;ME=2000;KM23=0x7FFFFF
 c=[((rng(st)&KM23)if i<ME else 0x800000)for i in range(M4)]
 d=[rng(st)&KM23 for _ in range(M4)]
 pk=KM23;c[5]=c[500]=c[1234]=pk;d[3]=d[888]=d[3999]=pk
 c[10]=c[11]=0x7FFFC1;d[10]=d[11]=0x7FFFC2
 cs=[(x<<1)if i<ME else 0x01FFFFFE for i,x in enumerate(c)]
 ds=[(x<<1)|1 for x in d]
 sc=bsort(cs,M4,8);sd=bsort(ds,M4,7)
 mg=cs+ds;mc=bmerge(mg,8192,8,2)
 if sc!=138495 or sd!=138495 or mc!=45058:return 0
 gw=[0]*64;gs=[0]*6
 def b64(jh,ht):
  sn,h2=gs[4],gs[5];b1=b2=l0=l1=0
  for k in range(64):
   e=1 if((gw[k]^ht)&0xFFFFFF)==0 else 0;e1=e&(sn^1);e2=e&sn&(h2^1);h2|=e2;sn|=e;b1|=e1;b2|=e2;l0|=(-e1)&k;l1|=(-e2)&k
  gs[0]|=l0;gs[1]|=l1;gs[2]|=(-b1)&jh;gs[3]|=(-b2)&jh;gs[4]=sn;gs[5]=h2
 def r2(a,ht):
  gs[:]=[0]*6
  for jh in range(64):gw[:]=a[jh*64:jh*64+64];b64(jh,ht)
  return gs[0]|(gs[2]<<6),gs[1]|(gs[3]<<6),gs[5]
 c0,c1,ch=r2(c,pk);d0,d1,dh=r2(d,pk)
 if r2([0x800000]*4096,0)!=(0,0,0)or r2([0x800000]*4095+[0],0)!=(4095,0,0):return 0
 for ps in((0,),(63,64),(0,4094,4095),(63,64,127,4095)):
  a=[0x800000]*4096
  for p in ps:a[p]=5
  a[0 if ps[0]!=0 else 1]=5|0x800000
  e0=ps[0];e1=ps[1]if len(ps)>1 else 0;eh=1 if len(ps)>1 else 0
  if r2(a,5)!=(e0,e1,eh):return 0
 w=[0x01FFFFFE]*9;hit=sent_blk=bad_s=0
 for j,vi in enumerate(mg):
  invi=vi>>24;ki=(vi>>1)&KM23;ti=vi&1;lim=8 if(j&1)else 9
  for o in range(lim):
   vj=w[o];invj=vj>>24
   if ki==((vj>>1)&KM23)and ti!=(vj&1):
    if not invi and not invj:
     if ki==pk:hit=1
    elif invi and invj:bad_s+=1
    else:sent_blk+=1
  w=[vi]+w[:8]
 # Verify all-positions 0-1-2 k_drop=1 N=16 + sortedness of cs/ds
 if any((cs[i-1]>>8)>(cs[i]>>8)for i in range(1,M4))or any((ds[i-1]>>7)>(ds[i]>>7)for i in range(1,M4)):return 0
 for p in range(17):
  for q in range(17):
   a=[0]*p+[1]*(16-p)+[0]*q+[1]*(16-q);bmerge(a,32,0,2)
   for s in range(1,31,2):
    if a[s]>a[s+1]:a[s],a[s+1]=a[s+1],a[s]
   if a!=sorted(a):return 0 # oracle, not implementation
 return 1 if(hit and sent_blk>0 and bad_s==0 and ch and dh and(c0,c1)==(5,500)and(d0,d1)==(3,888))else 0
K23OK=k23_ok()
def run_trial(seed_hex):
 st=[int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8],"big")]
 c0,c2,c3=rng(st),rng(st),rng(st)
 b0=[0]*16;b0[10]=c3;b0[11]=c0;b0[12]=s0_inv((-c0)&M);b0[13]=c2;b0[14]=0x80000000;b0[15]=0
 for i in(9,8,7,6):b0[i]=(-s0(b0[i+1]))&M
 for i in(5,4,3,2,1):b0[i]=(-b0[i+9]-s0(b0[i+1]))&M
 b0[0]=(-s1(b0[14])-b0[9]-s0(b0[1]))&M
 c1z_bad=lo21_bad=0;cv1s=[];a0s=[]
 for _ in range(16):
  w15=rng(st);b0[15]=w15;w=list(b0)
  for i in range(16,28):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
  if w[16]or w[18]or w[20]or w[22]!=w15 or w[27]!=s1(w[25]):c1z_bad+=1
  cv=c41(IV,b0);cv1s.append(cv);a0s.append(cv[0])
  w_f=list(b0)
  for i in range(16,41):w_f.append((s1(w_f[i-2])+w_f[i-7]+s0(w_f[i-15])+w_f[i-16])&M)
  a,b,c,d,e,f,g,h=IV
  for r in range(40):
   t1=(h+S1(e)+ch(e,f,g)+K[r]+w_f[r])&M;t2=(S0(a)+maj(a,b,c))&M
   h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
  lo21=((h&KM)+(S1(e)&KM)+(ch(e,f,g)&KM)+(w_f[40]&KM)+(S0(a)&KM)+(maj(a,b,c)&KM))&KM
  if lo21!=((cv[0]-K40)&KM):lo21_bad+=1
 cv1_col=16-len(set(cv1s));a0_col=16-len(set(a0s));hds=0
 for i in range(16):
  ci=cv1s[i]
  for j in range(i+1,16):
   cj=cv1s[j]
   for t in range(8):hds+=bin(ci[t]^cj[t]).count("1")
 cv1_hd=round(hds/120.0,4)
 cs=[rng(st)&KM for _ in range(64)];ds=[rng(st)&KM for _ in range(64)]
 tk=cs[0];cs[1]=cs[2]=tk;ds[17]=tk;ds[3]=tk
 exp=sum(1 for x in cs for y in ds if x==y)
 cp=sorted(((k<<12)|i)for i,k in enumerate(cs)) # input precondition for merge network under test
 dp=[((k<<11)|i)for i,k in enumerate(ds)];bsort(dp,64,11)
 mrg=cp+[(((v>>11)<<12)|(1<<11)|(v&2047))for v in dp];bmerge(mrg,128,12,1)
 serr=sum(1 for i in range(1,64)if(dp[i-1]>>11)>(dp[i]>>11))
 merr=sum(1 for i in range(1,128)if(mrg[i-1]>>12)>(mrg[i]>>12))
 found=0;win=[0xFFFFFFFF]*4
 for vi in mrg:
  ki,ti=vi>>12,(vi>>11)&1
  for vj in win:
   if vj!=0xFFFFFFFF and ki==(vj>>12)and ti!=((vj>>11)&1):found+=1
  win=[vi]+win[:3]
 miss=abs(exp-found)
 b1a=[rng(st)for _ in range(16)];cv1=c41(IV,b0);pad=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(cv1,b1a),pad)[7]&1
 ma=b"".join(struct.pack(">I",x)for x in b0+b1a).hex();mb=None
 for ctr in range(1,16):
  b1b=list(b1a);b1b[15]=(b1b[15]^ctr)&M
  if(c41(c41(cv1,b1b),pad)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+b1b).hex();break
 m2ok=1 if((0x09fe0000|0xf0000000)==0xf9fe0000 and (0x09fe0000&0xf0000000)==0 and ((s0((0xbd2c292d+0xeeffe000)&M)-s0(0xbd2c292d))&M)==((-0xf9fe0000)&M))else 0
 ok=1 if(S12OK and W25OK and K23OK and m2ok and c1z_bad==0 and lo21_bad==0 and serr==0 and merr==0 and miss==0 and cv1_col==0 and a0_col==0 and abs(cv1_hd-128.0)<20.0)else 0
 return(ma if(mb and ok)else None),(mb if ok else None),{"s12_k5_ok":S12OK,"c1z_bad":c1z_bad,"lo21_bad":lo21_bad,"sort_err":serr,"mrg_err":merr,"miss":miss,"tie_pairs":exp,"m2_ok":m2ok,"k23_ok":K23OK,"w25_ok":W25OK,"cv1_col":cv1_col,"a0_col":a0_col,"cv1_hd":cv1_hd,"all_ok":ok}
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
