import hashlib,json,struct,sys,time
M=0xFFFFFFFF;DW6=0x81544080;DW16=0x09FE0000;T7=0x00000100;EI=b"r42v5-r8-f7-live-v5";N_F7=1024;N_R8=64
TZ={1<<i:i for i in range(32)};R32=range(32);H=hashlib.sha256
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M;ch=lambda e,f,g:(e&f)^((M^e)&g)
def _msb(m):
 p=0
 if m>>16: m>>=16;p+=16
 if m>>8: m>>=8;p+=8
 if m>>4: m>>=4;p+=4
 if m>>2: m>>=2;p+=2
 if m>>1: p+=1
 return p
def _init24():
 S=[sum(((s0(1<<b)>>r)&1)<<b for b in R32) for r in R32];ag=[(S[r],1<<r) for r in R32]
 for c in R32:
  pv=next(r for r in range(c,32) if (ag[r][0]>>c)&1);ag[c],ag[pv]=ag[pv],ag[c]
  for r in R32:
   if r!=c and ((ag[r][0]>>c)&1): ag[r]=(ag[r][0]^ag[c][0],ag[r][1]^ag[c][1])
 Si=[ag[r][1] for r in R32]
 def sinv(y):
  o=0
  for r in R32:
   if bin(Si[r]&y).count("1")&1: o|=(1<<r)
  return o
 su=0;sh=[]
 for j in range(24):
  Y=(((2<<j)-1)<<8)&M if j<23 else 0xFFFFFF00
  c=T7^Y;dfm=(T7^c)&0x7FFFFFFF;su+=1<<(32-bin(dfm).count("1"));D=sinv(Y)
  e2=tuple((S[8+k],0 if (j<23 and k==j) else 1) for k in range(j+1))
  sh.append((D,e2))
 assert len(sh)==24 and su==(1<<32)
 bk=[[] for _ in range(256)]
 for s in sh:
  d8=s[0]&0xFF
  for dw8 in range(256):
   c8=dw8^d8
   if (c8&1)==0 and ((((c8>>1)^dw8)&((~(dw8^c8))&0x7F))==0): bk[dw8].append(s)
 return tuple(tuple(x) for x in bk)
def _cnt_f7_ss(d7,bk):
 tot=0;wit=None;ss_ok=0;ss_nf=0;ss_bad=0
 for D,e2 in bk[d7&0xFF]:
  c=d7^D
  if c&1: continue
  fx=(d7^c)&0x7FFFFFFF
  if (((c>>1)^d7)&((~fx)&0x7FFFFFFF))!=0: continue
  pv={};dd=fx
  while dd: lb=dd&-dd;b=TZ[lb];pv[b]=(1<<b,(c>>(b+1))&1);dd^=lb
  ok=1
  for m,v in e2:
   while m:
    p=_msb(m)
    if p in pv: pm,pp=pv[p];m^=pm;v^=pp
    else: pv[p]=(m,v);break
   else:
    if v: ok=0;break
  if not ok: continue
  shc=1<<(32-len(pv));tot+=shc
  if wit is None or (shc>=32768 and not ss_ok):
   w=0
   for p in sorted(pv):
    pm,pp=pv[p]
    if (pp^(bin(pm&w).count("1")&1)): w|=(1<<p)
   if wit is None: wit=w
   if shc>=32768 and not ss_ok:
    ss_ok=1;ss_nf=bin(fx).count("1")
    if ((w&fx)!=((c>>1)&fx)) or ss_nf<14 or ds0(w,d7)!=T7: ss_bad=1
 return tot,wit,ss_ok,ss_nf,ss_bad
def _eval_trial(bk,shx,ti,nf7,nr8):
 pf=bytes.fromhex(shx)+EI+struct.pack(">Q",ti)
 raw=hashlib.shake_256(H(pf).digest()).digest(nf7*4+nr8*28)
 nz=ss15=mx=sf7=bf7=bfix=0
 for i in range(nf7):
  d7=struct.unpack_from("<I",raw,i*4)[0]
  c,w,sok,nf,sb=_cnt_f7_ss(d7,bk)
  if c:
   nz+=1;sf7+=c
   if c>mx: mx=c
   if sok: ss15+=1
   if sb or ds0(w,d7)!=T7: bf7+=1
   if sok and nf<14: bfix+=1
 r8_ok=r8_bad=0;off=nf7*4
 for i in range(nr8):
  el6,e5,ce4l,d8,w8=struct.unpack_from("<5I",raw,off);off+=20
  er6=(el6+DW6)&M;ce4r=(ce4l+d8)&M;e4=(ce4l-w8)&M
  d7_sc=(0-DW16-ds0(w8,d8))&M
  rhs8=((ch(er6,e5,e4)-ch(el6,e5,e4))+d7_sc)&M
  k8=(rhs8+DW16)&M
  lhs=((ch(er6,e5,(ce4r-((w8+d8)&M))&M)-ch(el6,e5,(ce4l-w8)&M))+s0(w8)-s0((w8+d8)&M))&M
  d7_st=(rhs8-(ch(er6,e5,e4)-ch(el6,e5,e4)))&M
  if lhs==k8 and d7_st==d7_sc: r8_ok+=1
  else: r8_bad+=1
 obs={"n_f7_ctx":nf7,"n_sheets":24,"mask_bits":32,"f7_nz":nz,"f7_ss15":ss15,"f7_sum":sf7,"f7_max":mx,"bad_f7":bf7,"bad_fix14":bfix,"r8_id_ok":r8_ok,"r8_id_bad":r8_bad,"complete":1}
 if ti==0:
  c0,w0,s0k,nf0,sb0=_cnt_f7_ss(0x5F4924E1,bk)
  obs["kat_40960_ok"]=1 if (c0==40960 and s0k==1 and nf0>=14 and sb0==0 and ds0(w0,0x5F4924E1)==T7) else 0
 return obs
def main():
 t0=time.perf_counter();rq=json.loads(sys.stdin.read());nf7=int(rq.get("n_f7",N_F7));nr8=int(rq.get("n_r8",N_R8))
 bk=_init24();ot=[]
 for it in rq.get("trials",[]):
  td=int(it["trial"]);ot.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":_eval_trial(bk,it["seed"],td,nf7,nr8)})
 sys.stderr.write(f"[verify_r42v5_r8_f7_live] trials={len(ot)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__": main()
