import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v3-h4-h8-rch32"
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def step_m(cur,rb,lb,rhb,c1,e1,c2,e2):
 nxt=0
 for st in range(8):
  if not((cur>>st)&1):continue
  bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
  for u in (0,1):
   dR=rb-u-bR;dL=lb-u-bL
   df=(c2^(e2&(dR&1)))-(c1^(e1&(dL&1)))-bS
   if (df&1)==rhb:nxt|=1<<(((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0))
 return nxt
def rev_m(rb_in,nv,rb,lb,rhb,c1,e1,c2,e2):
 rev=0
 for st in range(8):
  if not((rb_in>>st)&1):continue
  bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
  for u in (0,1):
   dR=rb-u-bR;dL=lb-u-bL
   df=(c2^(e2&(dR&1)))-(c1^(e1&(dL&1)))-bS
   if (df&1)==rhb and ((nv>>(((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0)))&1):
    rev|=1<<st;break
 return rev
def find_rch32(ea,eb,la,lb,cm,cl,rhs,dw,yt,cap):
 ec1=la&lb;ee1=(~la)&M;ec2=ea&eb;ee2=(~ea)&M
 rw=[0]*33;rw[0]=1;cur=1
 for b in range(32):
  nxt=step_m(cur,(cm>>b)&1,(cl>>b)&1,(rhs>>b)&1,(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1)
  rw[b+1]=nxt
  if not nxt:return 0,0,0,0
  cur=nxt
 vw=[0]*33;vw[32]=cur;vn=cur
 for b in range(31,-1,-1):
  vn=rev_m(rw[b],vn,(cm>>b)&1,(cl>>b)&1,(rhs>>b)&1,(ec1>>b)&1,(ee1>>b)&1,(ec2>>b)&1,(ee2>>b)&1)
  vw[b]=vn
 if not(vn&1):return 0,0,0,0
 sw=[0]*33;sp=0;acc=0;nodes=0
 while nodes<cap:
  nodes+=1
  if sp==32:
   w=acc
   if ds0(w,dw)==yt:return 1,w,0,nodes
   sp-=1;acc=(acc<<1)&M;continue
  pk=sw[sp];u=pk>>3
  if u>=2:
   if sp==0:return 0,0,0,nodes
   sp-=1;acc=(acc<<1)&M;continue
  st=pk&7;sw[sp]=((u+1)<<3)|st
  bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
  dR=((cm>>sp)&1)-u-bR;dL=((cl>>sp)&1)-u-bL
  df=(((ec2>>sp)&1)^(((ee2>>sp)&1)&(dR&1)))-(((ec1>>sp)&1)^(((ee1>>sp)&1)&(dL&1)))-bS
  if (df&1)==((rhs>>sp)&1):
   nst=((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0)
   if (vw[sp+1]>>nst)&1:
    sp+=1;sw[sp]=nst;acc=(acc>>1)|(u<<31)
 return 0,0,1,nodes
def chk(ea,eb,la,lb,cm,cl,rhs,dw,yt,w):
 return int((((CH(ea,eb,(cm-w)&M)-CH(la,lb,(cl-w)&M))&M)==rhs) and (ds0(w,dw)==yt))
def main():
 req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest()[:8],"big")
  cap=65536 if ti==0 else 4096
  np=8 if ti==0 else 1;nc=8 if ti==0 else 1
  pok=pbad=pcap=pmax=cfp=ccap=ybad=ctrip=0
  for pi in range(np):
   vs=[]
   for _k in range(8):st,z=r64(st);vs.append(z&M)
   ea,eb,la,lb,cm,cl,dw,wt=vs
   rhs=(CH(ea,eb,(cm-wt)&M)-CH(la,lb,(cl-wt)&M))&M;yt=ds0(wt,dw)
   ok,w,ch,nd=find_rch32(ea,eb,la,lb,cm,cl,rhs,dw,yt,cap)
   pok+=ok;pcap+=ch
   if nd>pmax:pmax=nd
   if ok and not chk(ea,eb,la,lb,cm,cl,rhs,dw,yt,w):pbad+=1
   if pi==0:
    ok1,_,ch1,nd1=find_rch32(ea,eb,la,lb,cm,cl,rhs,dw,yt,1)
    ctrip=int(ok1==0 and ch1==1 and nd1==1)
   if ok:
    okm,wm,chm,_=find_rch32(ea,eb,la,lb,cm,cl,rhs,dw,yt^1,cap)
    if okm and not chk(ea,eb,la,lb,cm,cl,rhs,dw,yt^1,wm):ybad+=1
  for _ in range(nc):
   vs=[]
   for _k in range(9):st,z=r64(st);vs.append(z&M)
   ea,eb,la,lb,cm,cl,dw,rhs,yt=vs
   ok,w,ch,_=find_rch32(ea,eb,la,lb,cm,cl,rhs,dw,yt,cap)
   ccap+=ch
   if ok and not chk(ea,eb,la,lb,cm,cl,rhs,dw,yt,w):cfp+=1
  obs={"planted_n":np,"planted_ok":pok,"planted_bad":pbad,"planted_cap_hit":pcap,"planted_max_nodes":pmax,"ctrl_n":nc,"ctrl_fp":cfp,"ctrl_cap_hit":ccap,"yt_flip_bad":ybad,"cap_trip_ok":ctrip,"cap_limit":cap,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
