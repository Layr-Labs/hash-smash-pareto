#!/usr/bin/env python3
"""Verify r4 14b (21844/10922/32766), 4 ROM DAGs (46/14/24/173), d32 adds (93+118), ok19, borrow_lt, 23b force."""
import hashlib as _phl,json,struct as _pst,sys
_PM=0xffffffff
_PIV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
_PK=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
_PDW=(0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
def _pr(x,n): return ((x>>n)|(x<<(32-n)))&_PM
def _pc39(cv,blk):
 w=list(blk)
 for i in range(16,39): x,y=w[i-15],w[i-2]; w.append((w[i-16]+(_pr(x,7)^_pr(x,18)^(x>>3))+w[i-7]+(_pr(y,17)^_pr(y,19)^(y>>10)))&_PM)
 a,b,c,d,e,f,g,h=cv
 for i in range(39): t1=(h+(_pr(e,6)^_pr(e,11)^_pr(e,25))+(g^(e&(f^g)))+_PK[i]+w[i])&_PM; t2=((_pr(a,2)^_pr(a,13)^_pr(a,22))+(b^((a^b)&(b^c))))&_PM; h,g,f,e,d,c,b,a=g,f,e,(d+t1)&_PM,c,b,a,(t1+t2)&_PM
 return tuple((cv[i]+v)&_PM for i,v in enumerate((a,b,c,d,e,f,g,h)))
def _ph39(msg):
 pad=msg+b'\x80'+b'\x00'*((55-len(msg))%64)+_pst.pack('>Q',len(msg)*8); cv=_PIV
 for i in range(0,len(pad),64): cv=_pc39(cv,_pst.unpack('>16I',pad[i:i+64]))
 return b''.join(_pst.pack('>I',x) for x in cv)
def _pair(seed_hex):
 s=_phl.sha256(seed_hex.encode('ascii')).digest(); b0=list(_pst.unpack('>8I',s))+[(_pst.unpack('>I',s[i*4:i*4+4])[0]^_PIV[i]) for i in range(8)]; b1=[((b0[i]+_PK[i])&_PM) for i in range(16)]; ma=b''.join(_pst.pack('>I',x) for x in b0+b1); da=_ph39(ma)
 for c in range(1,256):
  b2=list(b1)
  for j in range(5): b2[8+j]=(b2[8+j]+_PDW[j])&_PM
  b2[15]^=c; mb=b''.join(_pst.pack('>I',x) for x in b0+b2); db=_ph39(mb)
  if ((da[31]^db[31])&1)==0: return ma.hex(),mb.hex()
 raise RuntimeError('np')
CAPS=[15, 23, 24, 48, 64, 71, 115, 216, 301, 404, 1312, 1786, 1807, 2008, 2790, 2827, 3013, 3213, 3686, 6426, 6827, 6965, 13931, 18888, 20210, 27216, 27863, 31212, 32768, 58752, 74752, 262144, 393216, 409600, 802816, 839680, 1179648, 1192960, 1900544, 3555328, 4947968, 6635520, 21512192, 29278208, 29622272, 32915456, 45727744, 46333952, 49381376, 52658176, 60407808, 105299968, 111869952, 114130944, 228261888, 309477376, 331137024, 445923328, 456523776, 511393792, 962609152]
O18=[4152359918, 4152359922, 4152359934, 4152359938, 4152359950, 4152364022, 4152364026, 4152364038, 4152364042, 4160748528, 4160748532, 4160748544, 4160748548, 4160752620, 4160752632, 4160752636, 4160752648, 4160752652]
D17=[(O18[i]-O18[i-1])&_PM for i in range(1,18)]
R26=[1073839297, 1073644353, 1073841345, 1073906881, 1073904833, 1073578817, 1073642305, 1073576769, 1073579073, 1073644609, 1073577025, 1073642561, 1073839041, 1073841089, 1073904577, 1073906625]
WK=_PK[:12]
BRANCH=(0,2,4,10,15,16,17,19,23)
def r4_chk(nmax):
 r=f=fb0=fb1=0
 for t in range(1,nmax+1):
  for j in range(7):
   sh=2*j; b0=(r>>sh)&1; b1=(r>>(sh+1))&1; f+=1; fb0+=1; fb1+=b0; r^=(1<<sh)|(b0<<(sh+1))
   if not(b0&b1): break
  assert f<=(4*t)//3 and fb0+fb1<=2*t
 return f,fb0,fb1,r
def blt(v,cap):
 if cap==0: return False
 tz=(cap&-cap).bit_length()-1; b=((v>>tz)^1)&1
 for i in range(tz+1,32): vi=(v>>i)&1; b=(1^(vi&(b^1)))&1 if((cap>>i)&1) else ((vi^1)&b)&1
 return bool(b)
def o18_d(oi):
 b0,b1,b2,b3,b4=[(oi>>i)&1 for i in range(5)]; g=[0]
 def A(x,y): g[0]+=1; return x&y
 def O(x,y): g[0]+=1; return x|y
 nb0,nb1,nb2,nb3,nb4=b0^1,b1^1,b2^1,b3^1,b4^1
 a01,na01,n0a1,a0n1=A(b0,b1),A(nb0,nb1),A(nb0,b1),A(b0,nb1); a23,na23,n2a3,a2n3=A(b2,b3),A(nb2,nb3),A(nb2,b3),A(b2,nb3)
 na01_nb2,n0a1_b2,b0_a23=A(na01,nb2),A(n0a1,b2),A(b0,a23)
 f24=O(b4,A(a23,na01^1))^1; f1=A(nb4,O(nb3,na01_nb2)); f12=O(O(b4,A(b2,na01^1)),A(na01,n2a3))^1; f23=O(O(n2a3,A(a2n3,na01^1)),A(na01,b3))
 f3=O(O(O(A(nb0,nb3),b0_a23),b4),O(na01_nb2,n0a1_b2))^1; f2=O(O(A(A(b0,nb2),nb4),n0a1_b2),O(A(nb0,b4),A(nb1,n2a3)))
 f4=O(O(na01,A(a01,a23^1)),O(b4,A(nb1,a23)))^1; f5=O(O(n0a1,A(a0n1,nb4)),O(b0_a23,A(A(nb0,na23),nb4)))
 return (f1<<1)|((f2^1)<<2)|((f3^1)<<3)|(f4<<4)|(f5*0x3e0)|((f5^1)<<10)|0x800|(f12*0x7ff000)|(f23<<23)|(f24*0x7000000)|((f24^1)<<27)|0xf0000000,g[0]
def d17_d(oi):
 b0,b1,b2,b3=[(oi>>i)&1 for i in range(4)]; g=[0]
 def A(x,y): g[0]+=1; return x&y
 def O(x,y): g[0]+=1; return x|y
 def X(x,y): g[0]+=1; return x^y
 b0_n1=A(b0,b1^1); s2=A(b0_n1,b2); s3=A(b0_n1,A(b2^1,b3)); s23=O(s2,s3); x23=X(b2,b3)
 s1=O(A(A(b0,b1),x23),A(b0^1,X(b3,A(b1,b2))^1)); s12=O(s1,s2); s0=O(s12,s3)^1
 return (s3<<1)|((s2^1)<<2)|(s12<<3)|(s23*0xfe0)|(s3*0x7fe000),s23|((s3^1)<<1),(s0,s1,s2,s3,s12,s23),g[0]
def add_d(x,oh,w):
 s0,s1,s2,s3,s12,s23=oh; g=[0]; o=c=hc=0
 def A(u,v): g[0]+=1; return u&v
 def X(u,v): g[0]+=1; return u^v
 for b in range(w):
  xb=(x>>b)&1; db=s3 if(b==1 or 13<=b<=22)else(s2^1)if b==2 else s12 if b==3 else s23 if 5<=b<=11 else 0; tp=(b==w-1)
  if b in(0,4,12) or b>=23:
   if not hc: o|=xb<<b
   elif tp: o|=X(xb,c)<<b
   else: o|=X(xb,c)<<b; c=A(xb,c)
  elif not hc:
   o|=X(xb,db)<<b
   if not tp: c=A(xb,db); hc=1
  elif tp: o|=X(X(xb,c),db)<<b
  else: t=X(xb,c); o|=X(t,db)<<b; c=X(c,A(t,X(db,c)))
 return o,g[0]
def r26_d(i):
 b0,b1,b2,b3=[(i>>j)&1 for j in range(4)]; g=[0]
 def A(x,y): g[0]+=1; return x&y
 def O(x,y): g[0]+=1; return x|y
 nb0,nb1,nb2,nb3=b0^1,b1^1,b2^1,b3^1; q=A(nb2,b3); bb=A(b1,b2); bbn=A(bb,nb3); n013=A(A(nb0,nb1),nb3); b1n=A(b1,nb2)
 f7=O(O(q,A(A(b0,nb1),nb3)),bbn); f8=O(O(b1n,q),n013); f11=O(O(A(nb0,b2),A(b1n,b3)),O(n013,bbn)); f16=O(O(A(nb0,nb2),A(A(b0,b2),nb3)),A(A(nb1,b2),b3))
 return 0x41|((f7^1)<<7)|((f8^1)*0x300)|(f8<<10)|(f11*0x7800)|((f11^1)<<15)|(f16<<16)|((f16^1)<<17)|(f7*0x3ffc0000)|((f7^1)<<30),g[0]
def wk_d(r):
 b0,b1,b2,b3=[(r>>j)&1 for j in range(4)]; g=[0]
 def A(x,y): g[0]+=1; return x&y
 def O(x,y): g[0]+=1; return x|y
 lo=[A(b0 if j&1 else b0^1,b1 if j&2 else b1^1)for j in range(4)]; hi=[A(b2 if j&1 else b2^1,b3 if j&2 else b3^1)for j in range(3)]; m=[A(lo[k&3],hi[k>>2])for k in range(12)]; v=0
 for bt in range(32):
  os_=[k for k in range(12)if(WK[k]>>bt)&1]; ac=m[os_[0]]
  for k in os_[1:]: ac=O(ac,m[k])
  v|=ac<<bt
 return v,g[0]
def main():
 req=json.loads(sys.stdin.read()); f,fb0,fb1,rem=r4_chk(16384); assert rem==0 and f==21844 and fb0==21844 and fb1==10922 and fb0+fb1==32766
 for oi in range(18): v,go=o18_d(oi); assert v==O18[oi] and go==46
 for oi in range(1,18):
  v,tz,oh,gd=d17_d(oi); assert v==D17[oi-1] and tz==(D17[oi-1]&-D17[oi-1]).bit_length()-1 and gd==14 and sum(oh[:4])==1
  for x in(0,1,0x3fffff,0x7fffff,0xfffffffc,0xffffffff): r1,gr=add_d(x,oh,22); c1,gc_=add_d(x,oh,32); assert r1==(x+v)&0x3fffff and c1==(x+v)&_PM and gr==93 and gc_==118
 for i in range(16): v,g26=r26_d(i); assert v==R26[i] and g26==24
 for r in range(12): v,gk=wk_d(r); assert v==WK[r] and gk==173
 for b in range(32):
  for dv in(4,12,0xfe8,0x7fefe6):
   db=(dv>>b)&1
   for xb in(0,1):
    for ci in(0,1): t=xb^ci; assert (t^db)==((xb+db+ci)&1) and (ci^(t&(db^ci)))==((xb+db+ci)>>1)
 for m in range(64):
  d17,a15,a16,a17,a18,a19=[(m>>i)&1 for i in range(6)]
  assert bool(((d17^a17)&(1^(a15&a16))) or ((d17|a17)&(a18&a19)))==bool(((a18&a19)&(d17|a17))|(((a15&a16)^1)&(d17^a17)))
 chk=0
 for cap in CAPS:
  for d in(-5,-1,0,1,5): v=(cap+d)&_PM; assert blt(v,cap)==(v<cap); chk+=1
 A4,A5,E9,E7M,R26M=0x5388f6c6,0x569d0bea,0x479a59f1,0x7f106040,0x14044aa8; nf=0
 for b in range(32):
  if b in BRANCH: continue
  assert ((R26M>>b)&1) or ((E7M>>b)&1) or (((E9>>b)&1) and ((A5>>b)&1)!=((A4>>b)&1)) or (not((E9>>b)&1) and ((A5>>b)&1)==((A4>>b)&1)); nf+=1
 assert nf==23
 obs={'r4_fires':f,'r4_flips':fb0+fb1,'o18_g':46,'d17_g':14,'d32_add_g':211,'r26_g':24,'wk12_g':173,'ok19_64':1,'borrow_chk':chk,'forced_bits':nf}
 tr=[{'trial':t['trial'],'message_a_hex':ma,'message_b_hex':mb,'observations':obs} for t in req['trials'] for ma,mb in [_pair(t['seed'])]]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':tr},sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__': main()
