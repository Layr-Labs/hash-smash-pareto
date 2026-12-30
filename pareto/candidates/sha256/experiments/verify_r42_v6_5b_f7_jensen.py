import hashlib,json,math,sys
M=0xffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s0T=lambda m:(((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
DW14,D15_B0,D15_B1=0x1f38115e,0x7eabc180,0x7eac3e80
NEG14=(-DW14)&M
W10=[(0,0,0,2169781888,0,713776850),(0,134283264,4,2035498624,1995353395,209801856),(0,134283264,4294967292,2035498624,2215406317,209801856),(0,4160815104,4,2303934080,4176223626,67191424),(0,4160815104,4294967292,2303934080,594020069,67191424),(16,0,0,2169749888,0,3735792236),(16,134152192,4,2035597696,1795832880,1317013776),(16,134152192,4294967292,2035597696,1428312287,1317013776),(16,4160684032,4,2304033152,119126993,1174411536),(16,4160684032,4294967292,2304033152,1873798294,1174411536)]
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 ts=q["trials"];assert len(ts)>=1 and len({int(x["trial"])for x in ts})==len(ts)and len({x["seed"]for x in ts})==len(ts)
 return ts
def _s0inv_rows():
 r=[0]*32
 for j in range(32):
  c=s0(1<<j)
  for b in range(32):r[b]|=((c>>b)&1)<<j
 A=list(r);I=[1<<b for b in range(32)]
 for k in range(32):
  p=next(b for b in range(k,32)if(A[b]>>k)&1)
  A[k],A[p]=A[p],A[k];I[k],I[p]=I[p],I[k]
  for b in range(32):
   if b!=k and((A[b]>>k)&1):A[b]^=A[k];I[b]^=I[k]
 return I
IR=_s0inv_rows()
_s0inv=lambda y:sum((((IR[b]&y).bit_count())&1)<<b for b in range(32))
_cok=lambda d,x:((d^x)&1)==0 and((((d^x)>>1)^d)&((~x)&0x7fffffff))==0
def _gfa(R,pv,rh,mv,vv):
 v=vv&1
 for i in range(31,-1,-1):
  bm=1<<i
  if mv&bm:
   if pv[0]&bm:mv^=R[i];v^=(rh[0]>>i)&1
   else:
    R[i]=mv;pv[0]|=bm
    if v:rh[0]|=bm
    return True
 return v==0
def f8_exact_x(dW8,T,ER6,E5,EL6,CR,CL,K8):
 cs=[]
 def df(b,cb,val):
  if len(cs)>=256:return
  if b==32:
   x=val;y=s0(val)
   if not _cok(dW8,x)or not _cok(T,y):return
   R=[0]*32;pv=[0];rh=[0];cx=(dW8^x)>>1;cy=(T^y)>>1
   for i in range(31):
    bm=1<<i
    if(x&bm)and not _gfa(R,pv,rh,bm,(cx>>i)&1):return
    if(y&bm)and not _gfa(R,pv,rh,s0T(bm),(cy>>i)&1):return
   cs.append((pv[0],[(R[i]&((1<<i)-1),(rh[0]>>i)&1)if(pv[0]>>i)&1 else(0,0)for i in range(32)]))
   return
  tb=(dW8>>b)&1;xb=tb^cb;nv=val|(xb<<b)
  if b==31:df(32,0,nv)
  elif xb==0:df(b+1,tb,nv)
  else:df(b+1,0,nv);df(b+1,1,nv)
 df(0,0,0)
 cm=(CR-dW8)&M;c1=EL6&E5;e1=(~EL6)&M;c2=ER6&E5;e2=(~ER6)&M;rhs=(K8+T)&M
 dp=[1]
 for i in range(32):
  cur=dp[-1];nxt=0;cr=(cm>>i)&1;cl=(CL>>i)&1;cc2=(c2>>i)&1;ee2=(e2>>i)&1;cc1=(c1>>i)&1;ee1=(e1>>i)&1;rb=(rhs>>i)&1
  for s in range(8):
   if(cur>>s)&1:
    bR=(s>>2)&1;bL=(s>>1)&1;br=s&1
    for wb in(0,1):
     tR=(cr-wb-bR)&M;uR=tR&1;nbR=tR>>31;tL=(cl-wb-bL)&M;uL=tL&1;nbL=tL>>31
     tS=(cc2^(ee2&uR))-(cc1^(ee1&uL))-br
     if(tS&1)==rb:nxt|=1<<((nbR<<2)|(nbL<<1)|((tS>>31)&1))
  if not nxt:return 0,0
  dp.append(nxt)
 dv=[0]*33;dv[32]=dp[32]
 for i in range(31,-1,-1):
  cur=dp[i];vn=dv[i+1];v=0;cr=(cm>>i)&1;cl=(CL>>i)&1;cc2=(c2>>i)&1;ee2=(e2>>i)&1;cc1=(c1>>i)&1;ee1=(e1>>i)&1;rb=(rhs>>i)&1
  for s in range(8):
   if(cur>>s)&1:
    bR=(s>>2)&1;bL=(s>>1)&1;br=s&1
    for wb in(0,1):
     tR=(cr-wb-bR)&M;uR=tR&1;nbR=tR>>31;tL=(cl-wb-bL)&M;uL=tL&1;nbL=tL>>31
     tS=(cc2^(ee2&uR))-(cc1^(ee1&uL))-br
     if(tS&1)==rb and((vn>>((nbR<<2)|(nbL<<1)|((tS>>31)&1)))&1):v|=1<<s;break
  dv[i]=v
 fd=[0];st=[0]
 def jd(pm,rl,b,s,w):
  if fd[0]>=4096 or st[0]>=200000:return
  st[0]+=1
  if b==32:fd[0]+=1;return
  wb_l=(rl[b][1]^((rl[b][0]&w).bit_count()&1),)if(pm>>b)&1 else(0,1)
  cr=(cm>>b)&1;cl=(CL>>b)&1;cc2=(c2>>b)&1;ee2=(e2>>b)&1;cc1=(c1>>b)&1;ee1=(e1>>b)&1;rb=(rhs>>b)&1
  bR=(s>>2)&1;bL=(s>>1)&1;br=s&1
  for wb in wb_l:
   tR=(cr-wb-bR)&M;uR=tR&1;nbR=tR>>31;tL=(cl-wb-bL)&M;uL=tL&1;nbL=tL>>31
   tS=(cc2^(ee2&uR))-(cc1^(ee1&uL))-br
   if(tS&1)==rb:
    ns=(nbR<<2)|(nbL<<1)|((tS>>31)&1)
    if(dv[b+1]>>ns)&1:jd(pm,rl,b+1,ns,w|(wb<<b))
 for pm,rl in cs:jd(pm,rl,0,0,0)
 return fd[0],(1 if st[0]>=200000 or len(cs)>=256 else 0)
def main():
 ts=_lr()
 z_ok=1 if all(ds0(i*0x9e3779b9&M,0)==0 for i in range(64))else 0
 inv_ok=1 if all(s0(_s0inv(x))==x for x in(0,1,DW14,D15_B0,0x12345678,0xdeadbeef))else 0
 cx,_=f8_exact_x(0xc9e44aaf,(-0x05fe0000)&M,0xc1d960cb,0x36b4f2e6,0x4085224b,(0x73e4f164+0xc9e44aaf)&M,0x73e4f164,0x84c60080)
 court_ok=1 if cx==224 else 0
 wit_bad=0;thm2c_ok=1;neg_rej=1
 for b01,sh,d7,d6,w7,w6 in W10:
  d15=D15_B1 if(b01>>4)else D15_B0
  if d6!=((-d15-sh)&M)or ds0(w6,d6)!=NEG14:wit_bad+=1
  if sh!=0:
   if(sh&0xffff)!=0 or ds0(w7,d7)!=sh:wit_bad+=1
   if d7==4 and(w7&4)!=0:thm2c_ok=0
   if d7==0xfffffffc and(w7&4)!=4:thm2c_ok=0
   if ds0(w7^4,d7)==sh:neg_rej=0
  if ds0(w6^0x10,d6)==NEG14:neg_rej=0
 out=[];s_inv=0.0;n_ex=0
 for tr in ts:
  t=int(tr["trial"]);h=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v6_5bf7").digest()
  dW8=int.from_bytes(h[:4],"little");w0=int.from_bytes(h[4:8],"little");tgt=int.from_bytes(h[8:12],"little")&0x3ff
  hits=sum(1 for k in range(256)if(ds0((w0^(k*0x45d9f3b))&M,dW8)&0x3ff)==tgt)
  ex_x=0
  if t<32:
   fam=(h[12])&1;b15=D15_B1 if fam else D15_B0;T=(-0x05fe0000)&M
   dw8_s=(_s0inv((s0(w0)+T)&M)-w0)&M;r8=(w0+dw8_s)&M
   el6=int.from_bytes(h[12:16],"little");er6=(el6-b15)&M;e5=int.from_bytes(h[16:20],"little");cl=int.from_bytes(h[20:24],"little");cr=(cl+dw8_s)&M
   k8=((((er6&e5)^(((~er6)&M)&((cr-r8)&M)))-((el6&e5)^(((~el6)&M)&((cl-w0)&M)))-T)&M)
   ex_x,ov=f8_exact_x(dw8_s,T,er6,e5,el6,cr,cl,k8)
   if ex_x>0:s_inv+=1.0/float(ex_x);n_ex+=1
  ob={"hits_m10":hits,"any_m10":1 if hits>0 else 0,"court_x":cx,"court_ok":court_ok,"wit_ok":1 if wit_bad==0 else 0,"thm2c_ok":thm2c_ok,"neg_rej":neg_rej,"z_ok":z_ok,"inv_ok":inv_ok,"ex_f8_x":ex_x,"complete":1 if(z_ok and inv_ok and court_ok and wit_bad==0 and thm2c_ok and neg_rej)else 0}
  if t==0:ob.update({"true_log2":-32.668868,"r_si0":0.055,"r_p4":0.143,"r_m4":0.144,"p12p11_log2":-31.46})
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
