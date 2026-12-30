import hashlib,json,math,sys
M=0xffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
DW14,D15_B0,D15_B1=0x1f38115e,0x7eabc180,0x7eac3e80
NEG14=(-DW14)&M
TSH=[(0,0,0,0,0,0x2a8b5ed2,0xdeabaa6c,(4,7,14,18,19,20)),(0x0087ff00,0x04000000,0xfc000000,0x3b7e68e5,0xe425b869,0x986dca30,0,(4,7,14,18,19,20)),(0x00880100,0x04000000,0xfc000000,0xdab7cb56,0x6c719145,0x64c44310,0,(4,7,14,18,19,20)),(0x08010000,4,(-4)&M,0x76eead33,0x840c6aed,0x0c815280,0,(4,7,14,18,19,20))]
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
 sum_hits=0;sum_any=0;wit_bad=0;neg_rej=1
 out=[]
 for tr in ts:
  t=int(tr["trial"]);h=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42f7").digest()
  dW8=int.from_bytes(h[:4],"little");w0=int.from_bytes(h[4:8],"little");tgt=int.from_bytes(h[8:12],"little")&0x3ff
  hits=0
  for k in range(256):
   w=(w0^(k*0x45d9f3b))&M
   if((ds0(w,dW8)&0x3ff)==tgt):hits+=1
  sum_hits+=hits;sum_any+=(1 if hits>0 else 0)
  sh,dp,dn,wp,wn,w6_0,w6_16,bs=TSH[t%len(TSH)]
  d6_0=((-D15_B0)-sh)&M
  if ds0(wp,dp)!=sh or ds0(wn,dn)!=sh or ds0(w6_0,d6_0)!=NEG14:wit_bad+=1
  if sh!=0 and(ds0(wp^dp,dp)==sh or ds0(wn^dn,dn)==sh):neg_rej=0
  if ds0(w6_0^0x10,d6_0)==NEG14:neg_rej=0
  if w6_16 and ds0(w6_16,((-D15_B1)-sh)&M)!=NEG14:wit_bad+=1
  bk=1 if(bs[0]<=4 and 5<=bs[1]<=7 and 8<=bs[2]<=14 and 15<=bs[3]<=18 and bs[4]==19 and bs[5]==20)else 0
  ob={"hits_m10":hits,"any_m10":1 if hits>0 else 0,"wit_ok":1 if wit_bad==0 else 0,"band_ok":bk,"neg_rej":neg_rej,"z_ok":z_ok,"inv_ok":inv_ok,"complete":1 if(z_ok and inv_ok and wit_bad==0 and bk and neg_rej)else 0}
  if t==0:ob.update({"lin_17_log2":round(math.log2(17.0)-32.0,6),"jensen_32x9_log2":-28.589244,"jensen_loss_bits":round(-28.589244-(math.log2(17.0)-32.0),6),"d7z_only_log2":-33.323676})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 e_h=sum_hits/256.0;p_a=sum_any/256.0
 if len(ts)>=64:assert p_a<e_h
 out[0]["trial"]==0 and out[0]["observations"].update({"emp_e_hits":round(e_h,5),"emp_p_any":round(p_a,5),"emp_jensen_gap_bits":round(math.log2(p_a)-math.log2(e_h),4)})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
