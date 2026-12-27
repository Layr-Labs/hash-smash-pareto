import hashlib as H,json,struct as S,sys,time
M=0xFFFFFFFF;D6=0x81544080;D1=0x09FE0000;EI=b"r42v5-r8-f7-live-v5";R=range(32)
rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3
ds=lambda w,d:s0(w+d&M)-s0(w)&M;ch=lambda e,f,g:(e&f)^((M^e)&g)
def init():
 A=[sum((s0(1<<b)>>r&1)<<b for b in R)for r in R];g=[(A[r],1<<r)for r in R]
 for c in R:
  p=next(r for r in range(c,32)if g[r][0]>>c&1);g[c],g[p]=g[p],g[c]
  for r in R:
   if r!=c and g[r][0]>>c&1:g[r]=(g[r][0]^g[c][0],g[r][1]^g[c][1])
 Si=[g[r][1]for r in R];sh=[]
 for j in range(24):
  Y=((2<<j)-1<<8)&M if j<23 else 0xFFFFFF00;D=sum((((Si[r]&Y).bit_count()&1)<<r)for r in R)
  sh.append((D,tuple((A[8+k],0 if j<23 and k==j else 1)for k in range(j+1))))
 bk=[[]for _ in range(256)]
 for s in sh:
  for d in range(256):
   c=d^(s[0]&255)
   if(c&1)==0 and((c>>1^d)&(~(d^c)&127))==0:bk[d].append(s)
 return tuple(tuple(x)for x in bk)
def cnt(d7,bk):
 tot=sk=nf=sb=0;wit=None
 for D,e2 in bk[d7&255]:
  c=d7^D
  if c&1:continue
  fx=(d7^c)&0x7FFFFFFF
  if((c>>1^d7)&(~fx&0x7FFFFFFF))!=0:continue
  pv={};dd=fx
  while dd:lb=dd&-dd;b=lb.bit_length()-1;pv[b]=(1<<b,c>>b+1&1);dd^=lb
  ok=1
  for m,v in e2:
   while m:
    p=m.bit_length()-1
    if p in pv:pm,pp=pv[p];m^=pm;v^=pp
    else:pv[p]=(m,v);break
   else:
    if v:ok=0;break
  if not ok:continue
  sc=1<<32-len(pv);tot+=sc
  if wit is None or(sc>=32768 and not sk):
   w=0
   for p in sorted(pv):
    pm,pp=pv[p]
    if pp^((pm&w).bit_count()&1):w|=1<<p
   if wit is None:wit=w
   if sc>=32768 and not sk:
    sk=1;nf=fx.bit_count()
    if(w&fx)!=((c>>1)&fx)or nf<14 or ds(w,d7)!=256:sb=1
 return tot,wit,sk,nf,sb
def ev(bk,shx,ti,n7,n8):
 raw=H.shake_256(H.sha256(bytes.fromhex(shx)+EI+S.pack(">Q",ti)).digest()).digest(n7*4+n8*28)
 nz=s5=mx=sf=bf=bx=ro=rb=0
 for i in range(n7):
  d7=S.unpack_from("<I",raw,i*4)[0];c,w,sk,nf,sb=cnt(d7,bk)
  if c:
   nz+=1;sf+=c;mx=max(mx,c);s5+=sk;bf+=sb or ds(w,d7)!=256;bx+=sk and nf<14
 off=n7*4
 for _ in range(n8):
  l6,e5,cl,d8,w8=S.unpack_from("<5I",raw,off);off+=20;r6=l6+D6&M;cr=cl+d8&M;e4=cl-w8&M;d7=-D1-ds(w8,d8)&M
  rh=ch(r6,e5,e4)-ch(l6,e5,e4)+d7&M;lh=ch(r6,e5,cr-(w8+d8)&M)-ch(l6,e5,e4)+s0(w8)-s0(w8+d8&M)&M
  ok=lh==(rh+D1&M)and(rh-(ch(r6,e5,e4)-ch(l6,e5,e4))&M)==d7;ro+=ok;rb+=1-ok
 o={"n_f7_ctx":n7,"n_sheets":24,"mask_bits":32,"f7_nz":nz,"f7_ss15":s5,"f7_sum":sf,"f7_max":mx,"bad_f7":bf,"bad_fix14":bx,"r8_id_ok":ro,"r8_id_bad":rb,"complete":1}
 if ti==0:c0,w0,s0k,nf0,sb0=cnt(0x5F4924E1,bk);o["kat_40960_ok"]=int(c0==40960 and s0k==1 and nf0>=14 and sb0==0 and ds(w0,0x5F4924E1)==256)
 return o
t0=time.perf_counter();rq=json.loads(sys.stdin.read());n7,n8=int(rq.get("n_f7",1024)),int(rq.get("n_r8",64));bk=init()
ot=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":ev(bk,it["seed"],int(it["trial"]),n7,n8)}for it in rq.get("trials",[])]
sys.stderr.write(f"[verify_r42v5_r8_f7_live] trials={len(ot)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
