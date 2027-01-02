import hashlib,json,sys
WB,D16,D14,D15,DF=0x0,0x05fe0000,0x1f38115e,0x7eac3e80,0x00008320
D17,DK,EXT=0x11002000,0x80000000,0x58e3dd9e
B0,B1,FM=0x1000700a,0x90007402,0x40c60a85
MX16=[0x4,0x8004,0x20004,0x28004,0x200004,0x208004,0x220004,0x228004,0x8400104,0x8408104,0x8420104,0x8428104,0x8600104,0x8608104,0x8620104,0x8628104]
M,Q=0xffffffff,0xffffffffffffffff
S20L=[0xafff02c2,0xbf56fbf4,0x920198dd,0x253a97dc,0xe2474258,0x6b869e9e,0x3eb57214,0xa96128a1]
S20R=[0xafff02c2,0xbf56fbf4,0xb0159a9d,0xa53a97dc,0xe2474258,0x6b8ebc9e,0x1eb17014,0x29612aa1]
WT20=[0xa05d5b55,0xfdf62909,0x5a6f6378,0x98e2fb1a,0xf0a4b264,0x0f491816,0x1a486d56,0x4bd62c0f,0xfcf2aa5c,0xca5d1aaf,0x87949040,0xe7ba9738,0x16047f3d,0x8c8b5c34,0xefd1d386,0x8a227709,0xc44a2a78,0x1df95a43,0x2b579f83,0x30c2f06d,0x255d669e,0xd97a1643,0x60ef20e7]
S43=[0xaf65e151,0x6f1c0b83,0xafdded0b,0x85f7d834,0x4ed36172,0x79839782,0x10f3ee56,0xecb51e59]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
K4=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70]
RC=[0x8000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008]
AH=[(0,0,0)];x_,y_=1,0
for t_ in range(24):n_,m_=y_,(2*x_+3*y_)%5;AH.append((m_*5+n_,y_*5+x_,((t_+1)*(t_+2)//2)%64));x_,y_=n_,m_
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M;l_=lambda x,n:((x<<n)|(x>>(64-n)))&Q
L_=lambda x:r_(x,2)^r_(x,13)^r_(x,22);E_=lambda x:r_(x,6)^r_(x,11)^r_(x,25)
s_=lambda x:r_(x,7)^r_(x,18)^(x>>3);z_=lambda x:r_(x,17)^r_(x,19)^(x>>10)
ds0=lambda w,d:(s_((w+d)&M)-s_(w))&M;ds1=lambda w,d:(z_((w+d)&M)-z_(w))&M
def br(x):
 for m,s in((0x55555555,1),(0x33333333,2),(0x0f0f0f0f,4),(0x00ff00ff,8)):x=((x&m)<<s)|((x>>s)&m)
 return((x<<16)|(x>>16))&M
def rnd(s,w,k):
 a=(s[7]+E_(s[4])+(s[4]&s[5]^~s[4]&s[6])+k+w)&M;b=(L_(s[0])+(s[0]&s[1]^s[0]&s[2]^s[1]&s[2]))&M
 return[(a+b)&M,s[0],s[1],s[2],(s[3]+a)&M,s[4],s[5],s[6]]
def c43(ws):
 w=list(ws)+[0]*27
 for i in range(16,43):w[i]=(z_(w[i-2])+w[i-7]+s_(w[i-15])+w[i-16])&M
 s=list(IV)
 for i in range(43):s=rnd(s,w[i],K4[i])
 return[(s[i]+IV[i])&M for i in range(8)]
def ts(r0,r1,r2,r3,c0,c1,c2,c3):
 k=[r0,r1,r2,r3,c0,c1,c2,c3,31]+[0]*11+[1<<63]+[0]*4;b=[0]*25
 for rc in RC:
  tc=[k[x]^k[x+5]^k[x+10]^k[x+15]^k[x+20]for x in range(5)];td=[tc[(x+4)%5]^l_(tc[(x+1)%5],1)for x in range(5)]
  for i in range(25):k[i]^=td[i%5]
  for d,s,rt in AH:b[d]=l_(k[s],rt)if rt else k[s]
  for y in(0,5,10,15,20):
   for x in range(5):k[y+x]=b[y+x]^((~b[y+(x+1)%5])&b[y+(x+2)%5])
  k[0]^=rc
 return k[:21]
def k4(kv):
 k0,k1,k2,k3,v0,v1,v2,v3=kv;p,l,q,u,z,g,e=br(k0),br(k1),br(k2),br(v0),br(v1),br(v2),br(v3)
 a0,a1,b0,b1=l|(p<<32),q&0xfffffff8,z|(u<<32),g&0xfffff000
 c0,c1=(((e<<20)&M)|0xfffff)|((((g<<20)|(e>>12))&M)<<32),0xfffffffffffc0000
 K0,K1,V0,V1,o=k0|(k1<<32),k2|(k3<<32),v0|(v1<<32),v2|(v3<<32),[]
 for r in range(22):
  al,ah,bl,bh=a1|((a0&M)<<32),a0>>32,b1|((b0&M)<<32),b0>>32
  p1=((al>>30)|(ah<<34))&Q;p2=((al>>3)|(ah<<61))&Q;q1=((bl>>27)|(bh<<37))&Q;q2=((bl>>12)|(bh<<52))&Q;u1=((c1>>62)|(c0<<2))&Q;u2=((c1>>17)|(c0<<47))&Q
  t1,t2,t3=p1^p2,q1^q2,u1^u2^K0
  n1=t1^((((al>>5)|(ah<<59))&((al>>4)|(ah<<60)))^((bl>>18)|(bh<<46))^V0)&Q
  n2=t2^((((bl>>14)|(bh<<50))&((bl>>13)|(bh<<51)))^((c1>>41)|(c0<<23)))&Q
  n3=t3^((((c1>>19)|(c0<<45))&((c1>>18)|(c0<<46)))^((al>>27)|(ah<<37)))&Q
  a1,a0,b1,b0,c1,c0,K0,K1,V0,V1=a0>>32,n3,b0>>32,n1,c0,n2,K1,K0,V1,V0
  if r>=18:o.append((t1^t2^t3)&Q)
 return o
def main():
 r=sys.stdin.read();qs=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"r43v6:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 t0=(0-D16)&M;d13s={};mx_ok=True
 for mx in MX16:
  wr=WB^mx
  if ds0(wr,D17)!=t0 or((wr-WB)&~EXT)!=0:mx_ok=False
  d13=(0-ds1(wr,D17))&M
  if d13 in d13s:mx_ok=False
  d13s[d13]=1
 mx_ok=mx_ok and len(d13s)==16
 d4=[(0-ds1(1<<6,DK))&M,ds1(1<<24,DK),ds1(1<<22,DK),(0-ds1(1<<31,DK))&M];d4_ok=set(d4)=={0x1fb000,0x1fd000,0x203000,0x205000}
 tgts=[(0-d4[3]-d4[3])&M,(0-d4[2]-d4[2])&M,(0-d4[1]-d4[3])&M,(0-d4[0]-d4[2])&M,(0-d4[1]-d4[1])&M,(0-d4[0]-d4[0])&M]
 bits=[b for b in range(32)if(FM>>b)&1];l7s=set();l12s={};ntup=0;w96_ok=(len(bits)==10)
 for ti in range(6):
  base=B1 if(ti&1)else B0;nw=0;dn=2 if ti in(2,3)else 1
  for m in range(1024):
   w=base
   for j,b in enumerate(bits):
    if(m>>j)&1:w|=1<<b
   if ds0(w,D14)==tgts[ti]:nw+=1;ntup+=dn;l7=w&0x7f;l12=w&0xfff;l7s.add(l7);l12s.setdefault(l7,set()).add(l12)
  w96_ok=w96_ok and nw==16
 w96_ok=w96_ok and ntup==128 and len(l7s)==8 and all(len(v)==2 for v in l12s.values())
 sL,sR=list(S20L),list(S20R)
 for i in range(23):
  sL=rnd(sL,WT20[i],K4[20+i]);sR=rnd(sR,(WT20[i]+(DK if i==8 else 0))&M,K4[20+i])
  if i==8 and sL!=sR:break
 tail_ok=(sL==sR==S43 and((S20R[7]>>9)&1)==1 and((S20L[7]>>9)&1)==0)
 f7_ok=(ds0(0xeee3a660,DF)==(0-D14)&M and(0xeee3a660&0x80000)==0)
 hd=lambda a,b:sum((x^y).bit_count()for x,y in zip(a,b));hw=lambda a:sum(x.bit_count()for x in a);j=[]
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);rs=[int.from_bytes(sb[8*i:8*i+8],"little")for i in range(4)]
  h=hashlib.sha256(sb+b"r43v6hk").digest();kv=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  t0_,ta,tx=ts(*rs,t,0,0,0),ts(rs[0]^1,*rs[1:],t,0,0,0),ts(*rs,t+1,0,0,0);th,td,tw=hw(t0_),hd(t0_,ta),hd(t0_,tx)
  k0,ka,kx=k4(kv),k4(kv[:4]+[kv[4]^1]+kv[5:]),k4([kv[0]^1]+kv[1:]);kh,kd,kw=hw(k0),hd(k0,ka),hd(k0,kx)
  ws=[v for i in range(8)for v in(t0_[i]&M,t0_[i]>>32)];wa=list(ws);wa[0]^=1;wx=[v for i in range(8)for v in(tx[i]&M,tx[i]>>32)]
  s0,sa,sx=c43(ws),c43(wa),c43(wx);sh,sd,sw=hw(s0),hd(s0,sa),hd(s0,sx)
  f=(580<=th<=764,580<=td<=764,580<=tw<=764,88<=kh<=168,88<=kd<=168,88<=kw<=168,88<=sh<=168,88<=sd<=168,88<=sw<=168)
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"mx16_ok":int(mx_ok),"w96_bkt_ok":int(w96_ok),"d4_derive_ok":int(d4_ok),"s20_s43_ok":int(tail_ok),"f7_wit_ok":int(f7_ok),"ts_bal_ok":int(f[0]),"ts_av_ok":int(f[1]),"ts_xw_ok":int(f[2]),"kr_bal_ok":int(f[3]),"kr_av_ok":int(f[4]),"kr_xw_ok":int(f[5]),"sha_bal_ok":int(f[6]),"sha_av_ok":int(f[7]),"sha_xw_ok":int(f[8]),"complete":int(mx_ok and w96_ok and d4_ok and tail_ok and f7_ok and all(f))}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
