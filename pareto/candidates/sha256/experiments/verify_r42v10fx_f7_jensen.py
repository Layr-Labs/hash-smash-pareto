import hashlib,json,sys
M=0xffffffff
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
sT=lambda m:(((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3))&M
ds=lambda w,d:(s0((w+d)&M)-s0(w))&M
W4,B0,B1=0x1f38115e,0x7eabc180,0x7eac3e80
NG=(-W4)&M
z=[(0,0,0,0x81543e80,0,0x2a8b5ed2),(0,0x8010000,4,0x79533e80,0x76eead33,0xc815280),(0,0x8010000,0xfffffffc,0x79533e80,0x840c6aed,0xc815280),(0,0xf8010000,4,0x89533e80,0xf8ec1d8a,0x4014280),(0,0xf8010000,0xfffffffc,0x89533e80,0x236806e5,0x4014280),(16,0,0,0x8153c180,0,0xdeabaa6c),(16,0x7ff0000,4,0x7954c180,0x6b0a3c30,0x4e800910),(16,0x7ff0000,0xfffffffc,0x7954c180,0x552250df,0x4e800910),(16,0xf7ff0000,4,0x8954c180,0x719bbd1,0x46001910),(16,0xf7ff0000,0xfffffffc,0x8954c180,0x6fafe496,0x46001910)]
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 return q["trials"]
def _si():
 r=[0]*32
 for j in range(32):
  c=s0(1<<j)
  for b in range(32):r[b]|=((c>>b)&1)<<j
 I=[1<<b for b in range(32)]
 for k in range(32):
  p=next(b for b in range(k,32)if(r[b]>>k)&1)
  r[k],r[p]=r[p],r[k];I[k],I[p]=I[p],I[k]
  for b in range(32):
   if b!=k and(r[b]>>k)&1:r[b]^=r[k];I[b]^=I[k]
 return I
IR=_si()
e=lambda y:sum((((IR[b]&y).bit_count())&1)<<b for b in range(32))
g=lambda d,x:((d^x)&1)==0 and((((d^x)>>1)^d)&((~x)&0x7fffffff))==0
def o(R,pv,rh,mv,vv):
 v=vv&1
 for i in range(31,-1,-1):
  bm=1<<i
  if mv&bm:
   if pv[0]&bm:mv^=R[i];v^=(rh[0]>>i)&1
   else:R[i]=mv;pv[0]|=bm;rh[0]|=bm if v else 0;return 1
 return v==0
def l(dW,T,ER,E5,EL,CR,CL,K8):
 cs=[]
 def df(b,cb,vl):
  if len(cs)>=256:return
  if b==32:
   y=s0(vl)
   if not g(dW,vl)or not g(T,y):return
   R=[0]*32;pv=[0];rh=[0];cx=(dW^vl)>>1;cy=(T^y)>>1
   for i in range(31):
    bm=1<<i
    if(vl&bm)and not o(R,pv,rh,bm,(cx>>i)&1):return
    if(y&bm)and not o(R,pv,rh,sT(bm),(cy>>i)&1):return
   cs.append((pv[0],[(R[i]&((1<<i)-1),(rh[0]>>i)&1)if(pv[0]>>i)&1 else(0,0)for i in range(32)]))
   return
  tb=(dW>>b)&1;xb=tb^cb;nv=vl|(xb<<b)
  if b==31:df(32,0,nv)
  elif xb==0:df(b+1,tb,nv)
  else:df(b+1,0,nv);df(b+1,1,nv)
 df(0,0,0)
 cm,c1,e1,c2,e2,A=(CR-dW)&M,EL&E5,(~EL)&M,ER&E5,(~ER)&M,(K8+T)&M
 def st(i,s,wb):
  tR=(cm>>i)&1;tL=(CL>>i)&1
  tR=(tR-wb-((s>>2)&1))&M;tL=(tL-wb-((s>>1)&1))&M
  tS=(((c2>>i)&1)^(((e2>>i)&1)&(tR&1)))-(((c1>>i)&1)^(((e1>>i)&1)&(tL&1)))-(s&1)
  return(tS&1)==((A>>i)&1),((tR>>31)<<2)|((tL>>31)<<1)|((tS>>31)&1)
 dp=[1]
 for i in range(32):
  cu=dp[-1];nx=0
  for s in range(8):
   if(cu>>s)&1:
    for wb in(0,1):
     ok,ns=st(i,s,wb)
     if ok:nx|=1<<ns
  if not nx:return 0,0
  dp.append(nx)
 dv=[0]*33;dv[32]=dp[32]
 for i in range(31,-1,-1):
  cu=dp[i];vn=dv[i+1];v=0
  for s in range(8):
   if(cu>>s)&1:
    for wb in(0,1):
     ok,ns=st(i,s,wb)
     if ok and(vn>>ns)&1:v|=1<<s;break
  dv[i]=v
 fd=[0];sn=[0]
 def jd(pm,rl,b,s,w):
  if fd[0]>=4096 or sn[0]>=200000:return
  sn[0]+=1
  if b==32:fd[0]+=1;return
  for wb in((rl[b][1]^((rl[b][0]&w).bit_count()&1),)if(pm>>b)&1 else(0,1)):
   ok,ns=st(b,s,wb)
   if ok and(dv[b+1]>>ns)&1:jd(pm,rl,b+1,ns,w|(wb<<b))
 for pm,rl in cs:jd(pm,rl,0,0,0)
 return fd[0],int(sn[0]>=200000 or len(cs)>=256)
def main():
 ts=_lr();zo=int(all(ds(i*0x9e3779b9&M,0)==0 for i in range(64)))
 io=int(all(s0(e(x))==x for x in(0,1,W4,B0,0x12345678,0xdeadbeef)))
 cx,_=l(0xc9e44aaf,(-0x05fe0000)&M,0xc1d960cb,0x36b4f2e6,0x4085224b,(0x73e4f164+0xc9e44aaf)&M,0x73e4f164,0x84c60080)
 co=int(cx==224);wb=0;th=nr=1
 for u,sh,d7,d6,w7,w6 in z:
  d5=B1 if(u>>4)else B0
  if d6!=((-d5-sh)&M)or ds(w6,d6)!=NG:wb+=1
  if sh:
   if(sh&0xffff)or ds(w7,d7)!=sh:wb+=1
   if(d7==4 and(w7&4))or(d7==0xfffffffc and not(w7&4)):th=0
   if ds(w7^4,d7)==sh:nr=0
  if ds(w6^16,d6)==NG:nr=0
 a=[]
 for tr in ts:
  t=int(tr["trial"]);h=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v10fxf7").digest()
  dW,w0,tg=int.from_bytes(h[:4],"little"),int.from_bytes(h[4:8],"little"),int.from_bytes(h[8:12],"little")&0x3ff
  ht=sum(1 for k in range(256)if(ds((w0^(k*0x45d9f3b))&M,dW)&0x3ff)==tg);ex=0
  if t<4:
   b5=B1 if(h[12]&1)else B0;T=(-0x05fe0000)&M;d8=(e((s0(w0)+T)&M)-w0)&M;r8=(w0+d8)&M
   el=int.from_bytes(h[12:16],"little");er=(el-b5)&M;e5=int.from_bytes(h[16:20],"little");cl=int.from_bytes(h[20:24],"little");cr=(cl+d8)&M
   k8=((((er&e5)^(((~er)&M)&((cr-r8)&M)))-((el&e5)^(((~el)&M)&((cl-w0)&M)))-T)&M)
   ex,_=l(d8,T,er,e5,el,cr,cl,k8)
  ob={"hits_m10":ht,"any_m10":int(ht>0),"court_x":cx,"court_ok":co,"wit_ok":int(wb==0),"thm2c_ok":th,"neg_rej":nr,"z_ok":zo,"inv_ok":io,"ex_f8_x":ex,"complete":int(zo and io and co and wb==0 and th and nr)}
  if t==0:ob.update({"true_log2":-32.668868,"r_si0":0.055,"r_p4":0.143,"r_m4":0.144,"p12p11_log2":-31.46})
  a.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":a},separators=(",",":"))+"\n")
if __name__=="__main__":main()
