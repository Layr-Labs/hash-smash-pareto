import hashlib,json,sys
WB,D16,D14,CA,CE,WREF,ATOP,ETOP=0x448f88a1,0x05fe0000,0x1f38115e,0xd9d5e488,0x7f9f172b,0xd2221ae6,0xabf7ff6e,0x51c13211
KW17L,KW17R,K16R,M,Q=0x344dd027,0x454df027,0xea9969c1,0xffffffff,0xffffffffffffffff
MX76=[3225288764, 3223191612, 3225223228, 3223126076, 3225190460, 3223093308, 3225321532, 3223224380, 3363607868, 3361510716, 3363738940, 3361641788, 3363640636, 3361543484, 3363771708, 3361674556, 3233677452, 3231580300, 3233611916, 3231514764, 3233579148, 3231481996, 3233710220, 3231613068, 3371996556, 3369899404, 3372127628, 3370030476, 3372029324, 3369932172, 3372160396, 3370063244, 3221225524, 3223322676, 3361740084, 3359642932, 3229614212, 3231711364, 3370128772, 3368031620, 4063288, 1966136, 3997752, 1900600, 3964984, 1867832, 4096056, 1998904, 142382392, 140285240, 142513464, 140416312, 142415160, 140318008, 142546232, 140449080, 12451976, 10354824, 12386440, 10289288, 12353672, 10256520, 12484744, 10387592, 150771080, 148673928, 150902152, 148805000, 150803848, 148706696, 150934920, 148837768, 8388752, 10485904, 148903312, 146806160]
WT76=[210, 243, 89, 90, 162, 177, 187, 255, 146, 151, 60, 89, 71, 76, 86, 113, 205, 232, 73, 91, 157, 180, 203, 246, 161, 157, 73, 108, 80, 85, 88, 129, 119, 105, 25, 35, 119, 99, 27, 39, 205, 195, 64, 72, 150, 141, 226, 219, 97, 147, 74, 91, 49, 82, 81, 102, 207, 198, 67, 55, 127, 147, 233, 232, 104, 158, 61, 76, 56, 86, 73, 96, 216, 243, 45, 54]
NV76=[16, 16, 8, 8, 16, 16, 16, 16, 16, 16, 16, 16, 8, 8, 16, 16, 16, 16, 8, 8, 16, 16, 16, 16, 16, 16, 16, 16, 8, 8, 16, 16, 8, 8, 8, 8, 8, 8, 8, 8, 16, 16, 8, 8, 16, 16, 16, 16, 16, 16, 16, 16, 8, 8, 16, 16, 16, 16, 8, 8, 16, 16, 16, 16, 16, 16, 16, 16, 8, 8, 16, 16, 16, 16, 16, 16]
NEG_D5=0x00203000
W18=[(0x5c5a4ba6,0x00205000),(0xaca0ccb9,0x00203000),(0x758315af,0x001fd000),(0xcd538e80,0x001fb000)]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
K4=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b]
RC=[0x8000808b,0x800000000000008b,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x800a,0x800000008000000a,0x8000000080008081,0x8000000000008080,0x80000001,0x8000000080008008]
AH=[(0,0,0)];x_,y_=1,0
for t_ in range(24):n_,m_=y_,(2*x_+3*y_)%5;AH.append((m_*5+n_,y_*5+x_,((t_+1)*(t_+2)//2)%64));x_,y_=n_,m_
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
l_=lambda x,n:((x<<n)|(x>>(64-n)))&Q
L_=lambda x:r_(x,2)^r_(x,13)^r_(x,22)
E_=lambda x:r_(x,6)^r_(x,11)^r_(x,25)
s_=lambda x:r_(x,7)^r_(x,18)^(x>>3)
z_=lambda x:r_(x,17)^r_(x,19)^(x>>10)
def br(x):
 for m,s in((0x55555555,1),(0x33333333,2),(0x0f0f0f0f,4),(0x00ff00ff,8)):x=((x&m)<<s)|((x>>s)&m)
 return((x<<16)|(x>>16))&M
def c4(ws):
 w=list(ws)+[0]*26
 for i in range(16,42):w[i]=(z_(w[i-2])+w[i-7]+s_(w[i-15])+w[i-16])&M
 s=list(IV)
 for i in range(42):a=(s[7]+E_(s[4])+(s[4]&s[5]^~s[4]&s[6])+K4[i]+w[i])&M;b=(L_(s[0])+(s[0]&s[1]^s[0]&s[2]^s[1]&s[2]))&M;s=[(a+b)&M,s[0],s[1],s[2],(s[3]+a)&M,s[4],s[5],s[6]]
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
 r=sys.stdin.read();qs=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 dk=0x80000000;d1=z_(dk);dw=0x11002000;t0=(0-D16)&M
 wr_ok=(((s_((WREF+dk)&M)-s_(WREF))&M)==((0-dw)&M)and((z_((WREF+dk)&M)-z_(WREF))&M)==NEG_D5 and((CA+WREF)&M)==ATOP and((CE+WREF)&M)==ETOP and((K4[17]+WB)&M)==KW17L and((K4[17]+WB+dw)&M)==KW17R and((K4[16]+D16)&M)==K16R and(d1&0x7ff)==0)
 w18_ok=all(((s_((w+dk)&M)-s_(w))&M)==((0-dw)&M)and((z_((w+dk)&M)-z_(w))&M)==((0-d13)&M)for w,d13 in W18)
 d12s={};mx_ok=True
 for i,mx in enumerate(MX76):
  wr=WB^mx
  if((s_((wr+dw)&M)-s_(wr))&M)!=t0 or not(1<=WT76[i]<=255):mx_ok=False
  d12=(0-((z_((wr+dw)&M)-z_(wr))&M))&M
  if d12 in d12s:mx_ok=False
  d12s[d12]=1
 mx_ok=mx_ok and len(d12s)==76 and NV76.count(16)==52 and NV76.count(8)==24
 wo=int(wr_ok and w18_ok and mx_ok)
 hd=lambda a,b:sum((x^y).bit_count()for x,y in zip(a,b));hw=lambda a:sum(x.bit_count()for x in a);j=[]
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);rs=[int.from_bytes(sb[8*i:8*i+8],"little")for i in range(4)]
  h=hashlib.sha256(sb+b"r42v104bhk").digest();kv=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  t0_,ta,tx=ts(*rs,t,0,0,0),ts(rs[0]^1,*rs[1:],t,0,0,0),ts(*rs,t+1,0,0,0);th,td,tw=hw(t0_),hd(t0_,ta),hd(t0_,tx)
  k0,ka,kx=k4(kv),k4(kv[:4]+[kv[4]^1]+kv[5:]),k4([kv[0]^1]+kv[1:]);kh,kd,kw=hw(k0),hd(k0,ka),hd(k0,kx)
  ws=[v for i in range(8)for v in(t0_[i]&M,t0_[i]>>32)];wa=list(ws);wa[0]^=1;wx=[v for i in range(8)for v in(tx[i]&M,tx[i]>>32)]
  s0,sa,sx=c4(ws),c4(wa),c4(wx);sh,sd,sw=hw(s0),hd(s0,sa),hd(s0,sx)
  f=(580<=th<=764,580<=td<=764,580<=tw<=764,88<=kh<=168,88<=kd<=168,88<=kw<=168,88<=sh<=168,88<=sd<=168,88<=sw<=168)
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"wref_ok":int(wr_ok),"w18_ok":int(w18_ok),"mx76_ok":int(mx_ok),"ts_bal_ok":int(f[0]),"ts_av_ok":int(f[1]),"ts_xw_ok":int(f[2]),"kr_bal_ok":int(f[3]),"kr_av_ok":int(f[4]),"kr_xw_ok":int(f[5]),"sha_bal_ok":int(f[6]),"sha_av_ok":int(f[7]),"sha_xw_ok":int(f[8]),"ts_hw":th,"kr_hw":kh,"sha_hw":sh,"complete":int(wo and all(f))}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
