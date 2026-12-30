import hashlib,json,sys
M32=0xffffffff
def rotr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def CH(x,y,z): return (x&y)^((~x)&z)
def MAJ(x,y,z): return (x&y)^(x&z)^(y&z)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
K=[ 0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0xfc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x6ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,]
ML16=[ 0x5b9f84dc,0x1866dba9,0x42a080fa,0x6cbbe688,0xf39f6cbd,0x4ac300cb,0xf2a0779c,0x54f61534,0x9bf67f9f,0xf4157f45,0xfcc394be,0xdab4812b,0xf177dce,0xdc3328d2,0x10417f91,0xb5f48509,]
MR16=[ 0x5b9f84dc,0x1866dba9,0x42a080fa,0x6cbbe688,0xf39f6cbd,0x4ac300cb,0x73f4b61c,0x54f61534,0xcd81ae6f,0x93a60d8c,0xb433b14e,0x9ab5fd6c,0x1b133766,0xdc1358d2,0x2f798ef3,0x34a04689,]
def e42(m16):
 w=list(m16)
 for r in range(16,42):
  w.append((s1(w[r-2])+w[r-7]+s0(w[r-15])+w[r-16])&M32)
 return w
def c42(state,w,rs0=0):
 a,b,c,d,e,f,g,h=state
 for r in range(rs0,42):
  t1=(h+S1(e)+CH(e,f,g)+K[r]+w[r])&M32
  t2=(S0(a)+MAJ(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(state[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def _lq():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return q
def sA(st,w,re0):
 a,b,c,d,e,f,g,h=st
 for r in range(re0):
  t1=(h+S1(e)+CH(e,f,g)+K[r]+w[r])&M32
  t2=(S0(a)+MAJ(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [a,b,c,d,e,f,g,h]
K5W=[(0,0,0,2169781888,0,713776850),(0,134283264,4,2035498624,1995353395,209801856),(0,134283264,4294967292,2035498624,2215406317,209801856),(0,4160815104,4,2303934080,4176223626,67191424),(0,4160815104,4294967292,2303934080,594020069,67191424),(16,0,0,2169749888,0,3735792236),(16,134152192,4,2035597696,1795832880,1317013776),(16,134152192,4294967292,2035597696,1428312287,1317013776),(16,4160684032,4,2304033152,119126993,1174411536),(16,4160684032,4294967292,2304033152,1873798294,1174411536)]
def _chk_k5():
 for b01,sh,d7,d6,w7,w6 in K5W:
  d15=0x7eac3e80 if(b01>>4)else 0x7eabc180
  if d6!=((-d15-sh)&M32)or((s0((w6+d6)&M32)-s0(w6))&M32)!=((-0x1f38115e)&M32):return 0
  if sh!=0:
   if (sh&0xffff)!=0 or((s0((w7+d7)&M32)-s0(w7))&M32)!=sh:return 0
   if (d7==4 and(w7&4)!=0)or(d7==0xfffffffc and(w7&4)!=4):return 0
 return 1
def main():
 req=_lq()
 wl,wr=e42(ML16),e42(MR16)
 dw7_zero=1 if (wr[7]-wl[7])&M32==0 else 0
 dw12_ok=1 if (wr[12]-wl[12])&M32==0xbfbb998 else 0
 dw16_ok=1 if (wr[16]-wl[16])&M32==0x5fe0000 else 0
 dw18_27_ok=1 if ((wr[18]-wl[18])&M32==0x80000000 and (wr[27]-wl[27])&M32==0x80000000) else 0
 sched_ok=1 if all(((wr[r]-wl[r])&M32)==(0x80000000 if r==27 else 0) for r in range(19,42)) else 0
 hl_iv,hr_iv=c42(IV,wl,0),c42(IV,wr,0)
 sl27,sr27=sA(IV,wl,27),sA(IV,wr,27)
 fl=[(IV[i]+c42(sl27,wl,27)[i]-sl27[i])&M32 for i in range(8)]
 fr=[(IV[i]+c42(sr27,wr,27)[i]-sr27[i])&M32 for i in range(8)]
 k5_5br_ok=_chk_k5()
 full42_ok=1 if (ML16!=MR16 and fl==hl_iv and fr==hr_iv and hl_iv!=hr_iv and k5_5br_ok) else 0
 wr_neg=list(wr);wr_neg[27]^=1
 to=[]
 for tr in req["trials"]:
  t=int(tr["trial"])
  digest=hashlib.sha256(bytes.fromhex(tr["seed"])+ b"r42_v5_wit").digest()
  sa=[int.from_bytes(digest[4*i:4*i+4],"little") for i in range(8)]
  sb=list(sa);sb[7]=(sb[7]+0x80000000)&M32
  ha,hb=c42(sa,wl,27),c42(sb,wr,27)
  h_neg=c42(sb,wr_neg,27)
  ds42_zero=1 if all(((hb[i]-sb[i])&M32)==((ha[i]-sa[i])&M32) for i in range(8)) else 0
  neg_diff_nz=1 if any(((h_neg[i]-sb[i])&M32)!=((ha[i]-sa[i])&M32) for i in range(8)) else 0
  h42_lo16=ha[0]&0xffff
  comp=1 if (dw7_zero and dw12_ok and dw16_ok and dw18_27_ok and sched_ok and ds42_zero and neg_diff_nz and full42_ok) else 0
  to.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{ "dw7_zero":dw7_zero,"dw12_ok":dw12_ok,"dw16_ok":dw16_ok,"dw18_27_ok":dw18_27_ok,"sched_ok":sched_ok,"ds42_zero":ds42_zero,"neg_diff_nz":neg_diff_nz,"h42_lo16":h42_lo16,"k5_5br_ok":k5_5br_ok,"full42_ok":full42_ok,"complete":comp,}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+ "\n")
if __name__== "__main__":
 main()
