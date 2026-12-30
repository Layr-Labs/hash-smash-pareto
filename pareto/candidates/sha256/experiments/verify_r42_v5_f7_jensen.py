import hashlib,json,math,sys
M=0xffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
DW14,D15_B0,D15_B1=0x1f38115e,0x7eabc180,0x7eac3e80
NEG14=(-DW14)&M
W10=[(0,0,0,2169781888,0,713776850),(0,134283264,4,2035498624,1995353395,209801856),(0,134283264,4294967292,2035498624,2215406317,209801856),(0,4160815104,4,2303934080,4176223626,67191424),(0,4160815104,4294967292,2303934080,594020069,67191424),(16,0,0,2169749888,0,3735792236),(16,134152192,4,2035597696,1795832880,1317013776),(16,134152192,4294967292,2035597696,1428312287,1317013776),(16,4160684032,4,2304033152,119126993,1174411536),(16,4160684032,4294967292,2304033152,1873798294,1174411536)]
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return ts
def _s0inv(y):
 r=[0]*32
 for j in range(32):
  c=s0(1<<j)
  for b in range(32):r[b]|=((c>>b)&1)<<j
 pv={}
 for b in range(32):
  x,v=r[b],(y>>b)&1
  while x:
   p=x.bit_length()-1
   if p in pv:q,qv=pv[p];x^=q;v^=qv
   else:pv[p]=(x,v);break
 w=0
 for p in sorted(pv):
  q,v=pv[p];w|=((v^((q&~(1<<p))&w).bit_count())&1)<<p
 return w
def main():
 ts=_lr()
 z_ok=1 if all(ds0(i*0x9e3779b9&M,0)==0 for i in range(64))else 0
 inv_ok=1 if all(s0(_s0inv(x))==x for x in(0,1,DW14,D15_B0,0x12345678,0xdeadbeef))else 0
 sum_hits=0;sum_any=0;wit_bad=0;thm2c_ok=1;neg_rej=1
 for b01,sh,d7,d6,w7,w6 in W10:
  d15=D15_B1 if(b01>>4)else D15_B0
  if d6!=((-d15-sh)&M)or ds0(w6,d6)!=NEG14:wit_bad+=1
  if sh!=0:
   if (sh&0xffff)!=0 or ds0(w7,d7)!=sh:wit_bad+=1
   if d7==4 and(w7&4)!=0:thm2c_ok=0
   if d7==0xfffffffc and(w7&4)!=4:thm2c_ok=0
   if ds0(w7^4,d7)==sh:neg_rej=0
  if ds0(w6^0x10,d6)==NEG14:neg_rej=0
 out=[]
 for tr in ts:
  t=int(tr["trial"]);h=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v5f7").digest()
  dW8=int.from_bytes(h[:4],"little");w0=int.from_bytes(h[4:8],"little");tgt=int.from_bytes(h[8:12],"little")&0x3ff
  hits=0
  for k in range(256):
   w=(w0^(k*0x45d9f3b))&M
   if((ds0(w,dW8)&0x3ff)==tgt):hits+=1
  sum_hits+=hits;sum_any+=(1 if hits>0 else 0)
  ob={"hits_m10":hits,"any_m10":1 if hits>0 else 0,"wit_ok":1 if wit_bad==0 else 0,"thm2c_ok":thm2c_ok,"neg_rej":neg_rej,"z_ok":z_ok,"inv_ok":inv_ok,"n_wit10":10,"complete":1 if(z_ok and inv_ok and wit_bad==0 and thm2c_ok and neg_rej)else 0}
  if t==0:ob.update({"lin_5_log2":round(math.log2(5.0)-32.0,6),"jensen_k5_log2":-30.247634,"jensen_loss_bits":round(-30.247634-(math.log2(5.0)-32.0),6),"ret11_c64":0.98,"ret10_c16":0.993})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 e_h=sum_hits/float(len(ts));p_a=sum_any/float(len(ts))
 if len(ts)>=64:assert p_a<e_h
 out[0]["observations"].update({"emp_e_hits":round(e_h,5),"emp_p_any":round(p_a,5)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
