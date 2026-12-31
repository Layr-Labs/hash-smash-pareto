# -*- coding: utf-8 -*-
"""v24 B5_K20 (EL16[15]=0,127 free,8-twist), rA&rD, zero-miss multi-hit w7 DFS, PAD3."""
import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
W16B=(0x91582821,0x91782821,0x9158A821,0x9178A821,0xD1782821,0xD1582821,0xD178A821,0xD158A821)
DW15=(0x09FE0000,0xF9FE0000)
DW11=(0x0BFBC668,0x0BFBB668,0xEBFBC6A8,0xEBFBB6A8)
DW16,DW17=0xEEFFE000,0x80000000
PM=(0xFB1FDBD5,0x62158240,0x56FAB79C,0x60058200,0x40018200,0x40018000)
PV=(0xBA144B40,0x02010040,0x00400204,0x20058200,0x00018200,0x00010000)
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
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
def rng(st):
 st[0]=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=st[0]
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def w7_step(cur,c1b,rhb,ec1b,ee1b,ec2b,ee2b):
 nxt=0
 for s in range(16):
  if not((cur>>s)&1):continue
  k1,k2,ceq=s&1,(s>>1)&1,(s>>2)-2
  for wb in(0,1):
   t1=c1b-wb-k1;nk1=1 if t1<0 else 0;b1=t1&1
   t2=c1b-wb-k2;nk2=1 if t2<0 else 0;b2=t2&1
   df=(ec2b^(ee2b&b2))-(ec1b^(ee1b&b1))-rhb+ceq
   if(df&1)==0:
    nc=df>>1
    if-2<=nc<=1:nxt|=1<<(nk1|(nk2<<1)|((nc+2)<<2))
 return nxt
def w7_enum(er,el,e4,ce,rh,dw,tgt,cap=2048):
 ec1,ee1,ec2,ee2=el&e4,(~el)&M,er&e4,(~er)&M
 fwd=[1<<8]
 for b in range(32):
  nx=w7_step(fwd[b],(ce>>b)&1,(rh>>b)&1,(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1)
  if not nx:return[]
  fwd.append(nx)
 rev=[0]*33;rev[32]=fwd[32]
 for b in range(31,-1,-1):
  r=0;c1b,rhb=(ce>>b)&1,(rh>>b)&1;e1c,e1e,e2c,e2e=(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1
  for s in range(16):
   if not((fwd[b]>>s)&1):continue
   k1,k2,ceq=s&1,(s>>1)&1,(s>>2)-2
   for wb in(0,1):
    t1=c1b-wb-k1;nk1=1 if t1<0 else 0;b1=t1&1
    t2=c1b-wb-k2;nk2=1 if t2<0 else 0;b2=t2&1
    df=(e2c^(e2e&b2))-(e1c^(e1e&b1))-rhb+ceq
    if(df&1)==0 and-2<=(df>>1)<=1 and((rev[b+1]>>(nk1|(nk2<<1)|(((df>>1)+2)<<2)))&1):r|=1<<s;break
  rev[b]=r
 if not((rev[0]>>8)&1):return[]
 out=[];stk=[(0,0,0,8,0,0)]
 while stk and len(out)<cap:
  b,w,r,st,cw,cs=stk.pop()
  if b==32:
   if((s0((w+dw)&M)-s0(w))&M)==tgt:out.append(w)
   continue
  k1,k2,ceq=st&1,(st>>1)&1,(st>>2)-2
  c1b,rhb=(ce>>b)&1,(rh>>b)&1;e1c,e1e,e2c,e2e=(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1
  for wb in(0,1):
   t1=c1b-wb-k1;nk1=1 if t1<0 else 0;b1=t1&1
   t2=c1b-wb-k2;nk2=1 if t2<0 else 0;b2=t2&1
   df=(e2c^(e2e&b2))-(e1c^(e1e&b1))-rhb+ceq
   if(df&1)!=0 or not(-2<=(df>>1)<=1):continue
   ns=nk1|(nk2<<1)|(((df>>1)+2)<<2)
   if not((rev[b+1]>>ns)&1):continue
   rs=wb+((dw>>b)&1)+cw;rb=rs&1;ncw=rs>>1;nw=w|(wb<<b);nr=r|(rb<<b);ncs=cs
   if b>=18:
    k=b-18;sd=(((nr>>(k+7))&1)^rb^((nr>>(k+3))&1))-(((nw>>(k+7))&1)^wb^((nw>>(k+3))&1))-cs;tb=(tgt>>k)&1
    if(sd&1)!=tb:continue
    ncs=1 if sd-tb<0 else 0
   stk.append((b+1,nw,nr,ns,ncw,ncs))
 return out
def k20_ok():
 ft=sum(32-bin(x).count("1")for x in PM)
 e15l=(PM[2]>>15)&1;e15v=(PV[2]>>15)&1;u4o=PM[4]&0xBC000000
 bad=0
 for ti in range(8):
  d15=DW15[ti>>2];d11=DW11[ti&3]
  for m in range(64):
   w=W16B[ti]
   for b in range(6):
    if(m>>b)&1:w^=B6[b]
   if((s0((w+DW16)&M)-s0(w))&M)!=((-d15)&M)or((s1((w+DW16)&M)-s1(w))&M)!=((-d11)&M):bad+=1
 return 1 if(ft==127 and e15l==1 and e15v==0 and u4o==0 and bad==0)else 0
K20OK=k20_ok()
def run_trial(seed_hex):
 st=[int.from_bytes(hashlib.sha256(seed_hex.encode("ascii")).digest()[:8],"big")]
 n_m=miss=tot=0
 for t in range(4):
  d15=DW15[t&1];el5,e4,wp,e3=rng(st),rng(st),rng(st),rng(st);er5=(el5+(-0x7EB44180))&M
  dw=(s0_inv((s0(wp)+((-d15)&M))&M)-wp)&M;ce=(e3+wp)&M;rh=(ch(er5,e4,e3)-ch(el5,e4,e3))&M
  sols=w7_enum(er5,el5,e4,ce,rh,dw,(-d15)&M,256);tot+=len(sols)
  if len(sols)>1:n_m+=1
  if len(sols)<256 and wp not in sols:miss+=1
 b0=[rng(st)for _ in range(16)];b1a=[rng(st)for _ in range(16)];cv1=c41(IV,b0);pad=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(cv1,b1a),pad)[7]&1;ma=b"".join(struct.pack(">I",x)for x in b0+b1a).hex();mb=None
 for ctr in range(1,16):
  b1b=list(b1a);b1b[15]=(b1b[15]^ctr)&M
  if(c41(c41(cv1,b1b),pad)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+b1b).hex();break
 ok=1 if(K20OK and miss==0 and tot>=4 and mb)else 0
 return(ma if ok else None),(mb if ok else None),{"k20_ok":K20OK,"w7_multi":n_m,"w7_hits":tot,"w7_miss":miss,"all_ok":ok}
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
