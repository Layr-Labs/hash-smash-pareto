# -*- coding: utf-8 -*-
"""SHA-256 r=41 R9k_v7: v10 t=3, Batcher(64,64,k=21,d=4)+k23_ok+k_drop=1 9/8 N=16, ring4096."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=(0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,0xA2BFE8A1)
K40=(K[40]+IV[0])&M
KM=(1<<21)-1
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
 x=y=1;p=0
 for s in range(1,4097):
  x=((x>>1)|((x&1)<<63))&0xFFFFFFFFFFFFFFFF
  if x&1:
   y=((y>>1)|((y&1)<<63))&0xFFFFFFFFFFFFFFFF
   if y&1:p+=1
   if(s==4096)!=(p==1):return 0
 return 1 if(x==1 and y==1 and p==1)else 0
W25OK=w25_ok()
def k23_ok():
 c=[((0x7ffffe-i*137)&0x7fffff)for i in range(64)];c[5]=c[19]=c[33]=0x7fffff
 d=[(i*3971)&0x7fffff for i in range(64)];d[3]=d[41]=0x7fffff
 cs=[(x<<1)if i<40 else 0x01fffffe for i,x in enumerate(c)];cs[5]=cs[19]=cs[33]=0x7fffff<<1
 ds=[(x<<1)|1 for x in d]
 cs.sort(key=lambda v:v>>8);ds.sort(key=lambda v:v>>8);mg=sorted(cs+ds,key=lambda v:v>>8)
 def r2(a,k):
  a0=a1=s=h=0
  for j,v in enumerate(a):
   e=1 if((v^k)&0xffffff)==0 else 0;h1=e&(s^1);h2=e&s&(h^1);a0|=(-h1)&j;a1|=(-h2)&j;h|=h2;s|=e
  return a0,a1,h
 c0,c1,ch=r2(c[:40]+[0x800000]*24,0x7fffff);d0,d1,dh=r2(d,0x7fffff)
 hit=any(not(mg[i]>>24)and not(mg[j]>>24)and((mg[i]>>1)&0x7fffff)==((mg[j]>>1)&0x7fffff)==0x7fffff and((mg[i]^mg[j])&1)for i in range(128)for j in range(max(0,i-8),i))
 for p in range(17):
  for q in range(17):
   a=[0]*p+[1]*(16-p)+[0]*q+[1]*(16-q)
   for i in range(16):
    if a[i]>a[i+16]:a[i],a[i+16]=a[i+16],a[i]
   k=8
   while k>=2:
    for s in range(k,32-k,2*k):
     for i in range(k):
      if a[s+i]>a[s+i+k]:a[s+i],a[s+i+k]=a[s+i+k],a[s+i]
    k>>=1
   for s in range(1,31,2):
    if a[s]>a[s+1]:a[s],a[s+1]=a[s+1],a[s]
   if a!=sorted(a):return 0
 return 1 if(hit and ch and dh and(c0,c1)==(5,19)and(d0,d1)==(3,41))else 0
K23OK=k23_ok()
def green16(a,g):
 for i,j in((0,1),(2,3),(4,5),(6,7),(8,9),(10,11),(12,13),(14,15),(0,2),(1,3),(4,6),(5,7),(8,10),(9,11),(12,14),(13,15),(0,4),(1,5),(2,6),(3,7),(8,12),(9,13),(10,14),(11,15),(0,8),(1,9),(2,10),(3,11),(4,12),(5,13),(6,14),(7,15),(5,10),(6,9),(3,12),(13,14),(7,11),(1,2),(4,8),(1,4),(7,13),(2,8),(11,14),(2,4),(5,6),(9,10),(11,13),(3,8),(7,12),(6,8),(10,12),(3,5),(7,9),(3,4),(5,6),(7,8),(9,10),(11,12),(6,7),(8,9)):
  ai,aj=a[g+i],a[g+j]
  if(ai>>11)>(aj>>11):a[g+i],a[g+j]=aj,ai
def bsort64(a):
 for g in range(0,64,16):green16(a,g)
 for p in(16,32):
  blk=p<<1
  for g in range(0,64,blk):
   k=p
   while k>=1:
    lim=blk-k;step=k<<1;s=0 if k==p else k
    while s<lim:
     for t in range(k):
      i,j=g+s+t,g+s+t+k
      if(a[i]>>11)>(a[j]>>11):a[i],a[j]=a[j],a[i]
     s+=step
    k>>=1
def bmerge128(a):
 k=64
 while k>=1:
  lim=128-k;step=k<<1;s=0 if k==64 else k
  while s<lim:
   for t in range(k):
    i,j=s+t,s+t+k
    if(a[i]>>12)>(a[j]>>12):a[i],a[j]=a[j],a[i]
   s+=step
  k>>=1
def run_trial(seed_hex):
 st=[int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8],"big")]
 c0,c2,c3=rng(st),rng(st),rng(st)
 b0=[0]*16;b0[10]=c3;b0[11]=c0;b0[12]=s0_inv((-c0)&M);b0[13]=c2;b0[14]=0x80000000;b0[15]=0
 for i in(9,8,7,6):b0[i]=(-s0(b0[i+1]))&M
 for i in(5,4,3,2,1):b0[i]=(-b0[i+9]-s0(b0[i+1]))&M
 b0[0]=(-s1(b0[14])-b0[9]-s0(b0[1]))&M
 c1z_bad=lo21_bad=0
 for _ in range(16):
  w15=rng(st);b0[15]=w15;w=list(b0)
  for i in range(16,28):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
  if w[16]or w[18]or w[20]or w[22]!=w15 or w[27]!=s1(w[25]):c1z_bad+=1
  cv=c41(IV,b0);w_f=list(b0)
  for i in range(16,41):w_f.append((s1(w_f[i-2])+w_f[i-7]+s0(w_f[i-15])+w_f[i-16])&M)
  a,b,c,d,e,f,g,h=IV
  for r in range(40):
   t1=(h+S1(e)+ch(e,f,g)+K[r]+w_f[r])&M;t2=(S0(a)+maj(a,b,c))&M
   h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
  lo21=((h&KM)+(S1(e)&KM)+(ch(e,f,g)&KM)+(w_f[40]&KM)+(S0(a)&KM)+(maj(a,b,c)&KM))&KM
  if lo21!=((cv[0]-K40)&KM):lo21_bad+=1
 # Verify Batcher(64,64,k=21,d=4) w/ forced 3-core tie
 cs=[rng(st)&KM for _ in range(64)];ds=[rng(st)&KM for _ in range(64)]
 tk=cs[0];cs[1]=cs[2]=tk;ds[17]=tk;ds[3]=tk
 exp=sum(1 for x in cs for y in ds if x==y)
 cp=sorted(((k<<12)|i)for i,k in enumerate(cs))
 dp=[((k<<11)|i)for i,k in enumerate(ds)];bsort64(dp)
 mrg=cp+[(((v>>11)<<12)|(1<<11)|(v&2047))for v in dp];bmerge128(mrg)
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
 ok=1 if(S12OK and W25OK and K23OK and m2ok and c1z_bad==0 and lo21_bad==0 and serr==0 and merr==0 and miss==0)else 0
 return(ma if(mb and ok)else None),(mb if ok else None),{"s12_k5_ok":S12OK,"c1z_bad":c1z_bad,"lo21_bad":lo21_bad,"sort_err":serr,"mrg_err":merr,"miss":miss,"tie_pairs":exp,"m2_ok":m2ok,"k23_ok":K23OK,"w25_ok":W25OK,"all_ok":ok}
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
