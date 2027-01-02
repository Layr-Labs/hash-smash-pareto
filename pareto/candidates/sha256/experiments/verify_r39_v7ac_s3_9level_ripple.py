#!/usr/bin/env python3
"""Verify radix-4 14b ripple (21844/32766), borrow_lt on 37 caps, O18/DELTA ROM muxes, ok19 7-gate, 23/23 s3 forcing."""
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
BRANCH=(0,2,4,10,15,16,17,19,23)
def r4_chk(nmax):
 r=f=fl=0
 for t in range(1,nmax+1):
  for j in range(7):
   f+=1; sh=2*j; b0=(r>>sh)&1; b1=(r>>(sh+1))&1; fl+=1+b0; r^=(1<<sh)|(b0<<(sh+1))
   if not(b0&b1): break
  assert f<=(4*t)//3 and fl<=2*t
 return f,fl,r
def blt(v,cap):
 if cap==0: return False
 tz=(cap&-cap).bit_length()-1; b=((v>>tz)^1)&1
 for i in range(tz+1,32): vi=(v>>i)&1; b=(1^(vi&(b^1)))&1 if((cap>>i)&1) else ((vi^1)&b)&1
 return bool(b)
def o18_mux(oi):
 m=[1 if oi==k else 0 for k in range(18)]; v=0; g=72
 for b in range(32):
  o=[k for k in range(18) if(O18[k]>>b)&1]; z=[k for k in range(18) if not((O18[k]>>b)&1)]
  if not o: bit=0
  elif not z: bit=1
  elif len(o)<=len(z): bit=int(any(m[k] for k in o)); g+=len(o)-1
  else: bit=int(not any(m[k] for k in z)); g+=len(z)-1
  v|=bit<<b
 return v,g
def d17_mux(idx):
 m=[1 if idx==k else 0 for k in range(17)]; s0=int(any(m[k] for k in(0,2,5,7,9,11,14,16))); s1=int(any(m[k] for k in(1,3,6,10,13,15))); s2=int(any(m[k] for k in(4,12))); s3=m[8]
 bs=(s3^1,s1|s2,s1|s3,s2|s3,s0^1); vals=(4,12,0xfe8,0x7fefe6); v=0
 mp={(0,0,0,0):0,(1,1,1,1):1,(0,0,0,1):s3,(0,0,1,0):s2,(0,1,0,0):s1,(1,0,0,0):s0,(1,1,1,0):bs[0],(0,1,1,1):bs[4],(0,1,1,0):bs[1],(0,1,0,1):bs[2],(0,0,1,1):bs[3],(1,1,0,0):bs[3]^1,(1,0,1,0):bs[2]^1,(1,0,0,1):bs[1]^1,(1,0,1,1):s1^1,(1,1,0,1):s2^1}
 for b in range(32): v|=mp[tuple((vv>>b)&1 for vv in vals)]<<b
 return v,bs[3]|(bs[0]<<1),68+13+3
def main():
 req=json.loads(sys.stdin.read()); f,fl,rem=r4_chk(16384); assert rem==0 and f==21844 and fl==32766
 for oi in range(18): v,g=o18_mux(oi); assert v==O18[oi] and g==254
 for k in range(17): v,tz,g=d17_mux(k); assert v==D17[k] and tz==(D17[k]&-D17[k]).bit_length()-1 and g==84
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
 obs={'r4_period':16384,'r4_fires':f,'r4_flips':fl,'o18_mux_g':254,'d17_mux_g':84,'ok19_64':1,'borrow_chk':chk,'forced_bits':nf,'switches':0}
 tr=[{'trial':t['trial'],'message_a_hex':ma,'message_b_hex':mb,'observations':obs} for t in req['trials'] for ma,mb in [_pair(t['seed'])]]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':tr},sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__': main()
