import hashlib,json,struct,sys,time
M=0xFFFFFFFF;DW17,DW16,DW14,DW6=0xEEFFE000,0x09FE0000,0x20C810A2,0x81544180;T8=(-DW16)&M;EI=b"r42-h4-f8-live-v2";N_CTX=1024
F14=(0x8F387479,0x8F3874F9,0x8F3A7C78,0x8F3A7CF8,0x8F7C7479,0x8F7C74F9,0x8F7E7C78,0x8F7E7CF8,0x8FBC7C78,0x8FBC7CF8,0x8FBE7479,0x8FBE74F9,0x8FF87C78,0x8FF87CF8,0x8FFA7479,0x8FFA74F9,0xCF3C7E7C,0xCF3C7EFC,0xCF3E767D,0xCF3E76FD,0xCF787E7C,0xCF787EFC,0xCF7A767D,0xCF7A76FD,0xCFB8767D,0xCFB876FD,0xCFBA7E7C,0xCFBA7EFC,0xCFFC767D,0xCFFC76FD,0xCFFE7E7C,0xCFFE7EFC)
TZ={1<<i:i for i in range(32)};R32=range(32);U5=struct.unpack_from;H=hashlib.sha256
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M;ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M;ch=lambda e,f,g:(e&f)^((M^e)&g)
def _msb(m):
 p=0
 if m>>16: m>>=16; p+=16
 if m>>8: m>>=8; p+=8
 if m>>4: m>>=4; p+=4
 if m>>2: m>>=2; p+=2
 if m>>1: p+=1
 return p
def _sheets():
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
 ys=[]
 def df(b,c,y):
  tb=(T8>>b)&1;ny=y|((tb^c)<<b)
  if b==31: ys.append(ny);return
  if tb==c: df(b+1,tb,ny)
  else: df(b+1,0,ny);df(b+1,1,ny)
 df(0,0,0)
 assert len(ys)==117 and len(set(ys))==117
 su=0;sh=[]
 for Y in ys:
  c=T8^Y;dfm=(T8^c)&0x7FFFFFFF;su+=1<<(32-bin(dfm).count("1"));D=sinv(Y);e2=[]
  dd=dfm
  while dd: lb=dd&-dd;b=TZ[lb];e2.append((S[b],(c>>(b+1))&1));dd^=lb
  sh.append((D,tuple(e2)))
 assert su==(1<<32)
 bk=[[] for _ in range(1024)]
 for s in sh:
  d10=s[0]&0x3FF
  for dw10 in range(1024):
   c10=dw10^d10
   if (c10&1)==0 and ((((c10>>1)^dw10)&(~(dw10^c10)&0x1FF))==0): bk[dw10].append(s)
 return tuple(tuple(x) for x in bk)
def _solve(dw,bk):
 out=[]
 for D,e2 in bk[dw&0x3FF]:
  c=dw^D
  if (((c>>1)^dw)&(~(dw^c)&0x7FFFFFFF))!=0: continue
  pv={};dd=(dw^c)&0x7FFFFFFF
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
  ps=sorted(pv)
  for i,p in enumerate(ps):
   pm,pp=pv[p]
   for q in ps[i+1:]:
    qm,qp=pv[q]
    if (qm>>p)&1: pv[q]=(qm^pm,qp^pp)
  rp=sum(1<<p for p,(_,v) in pv.items() if v)
  bs=[(1<<fb)|sum(1<<p for p,(pm,_) in pv.items() if (pm>>fb)&1) for fb in R32 if fb not in pv]
  w=rp;out.append(w)
  for ix in range(1,1<<len(bs)): w^=bs[TZ[ix&-ix]];out.append(w)
 return out
def _rt(bk,d9,shx,tid,nc):
 pf=bytes.fromhex(shx)+EI+struct.pack(">Q",tid);nb=(nc*20+31)//32
 bf=b"".join(H(pf+struct.pack(">Q",k)).digest() for k in range(nb))
 nz=sk=su=su2=mu=dh=dr=bd=0;off=0
 for i in range(nc):
  w9,el6,e5,c4,g0=U5("<5I",bf,off);off+=20;dw8=(-DW17-ds0(w9,d9[i&31]))&M
  ss=_solve(dw8,bk)
  if not ss: continue
  nz+=1;sk+=len(ss);er6=(el6+DW6)&M;rsb=(ch(er6,e5,g0)-ch(el6,e5,g0))&M;rs=set();h=0
  for w8 in ss:
   if ds0(w8,dw8)!=T8: bd+=1
   g=(c4-w8)&M;r=(ch(er6,e5,g)-ch(el6,e5,g))&M;rs.add(r)
   if r==rsb: h+=1
  u=len(rs);su+=u;su2+=u*u
  if u>mu: mu=u
  if h: dh+=1;dr+=h
 return {"n_ctx":nc,"n_sheets":117,"mask_bits":32,"nz_dw8":nz,"sum_K":sk,"sum_U":su,"sum_U_sq":su2,"max_U":mu,"dir_sb_hits":dh,"dir_sb_roots":dr,"bad_f8":bd}
def main():
 t0=time.perf_counter();rq=json.loads(sys.stdin.read());nc=int(rq.get("n_ctx",N_CTX))
 bk=_sheets();d9=tuple((DW16-ds1(w,DW14))&M for w in F14);ot=[]
 for it in rq.get("trials",[]):
  td=int(it["trial"]);ot.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":_rt(bk,d9,it["seed"],td,nc)})
 sys.stderr.write(f"verify_r42_h4_f8_live trials={len(ot)} elapsed_ms={int((time.perf_counter()-t0)*1000.0+0.5)}\n")
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__": main()
