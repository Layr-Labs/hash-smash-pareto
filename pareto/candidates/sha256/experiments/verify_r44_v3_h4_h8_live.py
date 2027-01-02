import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v3-h4-h8-d5-d7"
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def rch_dfs_w(er_a,er_b,el_a,el_b,cm,cl,rhs,W):
 ec1=el_a&el_b;ee1=(~el_a)&M;ec2=er_a&er_b;ee2=(~er_a)&M;reach=[1]
 for b in range(W):
  cur=reach[b];nxt=0
  rb=(cm>>b)&1;lb=(cl>>b)&1;rhb=(rhs>>b)&1
  c1=(ec1>>b)&1;e1=(ee1>>b)&1;c2=(ec2>>b)&1;e2=(ee2>>b)&1
  for st in range(8):
   if not((cur>>st)&1):continue
   bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
   for u in (0,1):
    dR=rb-u-bR;dL=lb-u-bL
    df=(c2^(e2&(dR&1)))-(c1^(e1&(dL&1)))-bS
    if (df&1)==rhb:nxt|=1<<(((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0))
  reach.append(nxt)
  if not nxt:return []
 valid=[0]*(W+1);valid[W]=reach[W]
 for b in range(W-1,-1,-1):
  nxt=valid[b+1];rev=0
  rb=(cm>>b)&1;lb=(cl>>b)&1;rhb=(rhs>>b)&1
  c1=(ec1>>b)&1;e1=(ee1>>b)&1;c2=(ec2>>b)&1;e2=(ee2>>b)&1
  for st in range(8):
   if not((reach[b]>>st)&1):continue
   bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
   for u in (0,1):
    dR=rb-u-bR;dL=lb-u-bL
    df=(c2^(e2&(dR&1)))-(c1^(e1&(dL&1)))-bS
    if (df&1)==rhb and ((nxt>>(((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0)))&1):
     rev|=1<<st;break
  valid[b]=rev
 if not(valid[0]&1):return []
 out=[];stk=[(0,0,0)]
 while stk and len(out)<256:
  sp,st,w=stk.pop()
  if sp==W:out.append(w);continue
  bR=(st>>2)&1;bL=(st>>1)&1;bS=st&1
  rb=(cm>>sp)&1;lb=(cl>>sp)&1;rhb=(rhs>>sp)&1
  c1=(ec1>>sp)&1;e1=(ee1>>sp)&1;c2=(ec2>>sp)&1;e2=(ee2>>sp)&1
  for u in (0,1):
   dR=rb-u-bR;dL=lb-u-bL
   df=(c2^(e2&(dR&1)))-(c1^(e1&(dL&1)))-bS
   if (df&1)==rhb:
    nst=((1 if dR<0 else 0)<<2)|((1 if dL<0 else 0)<<1)|(1 if df<0 else 0)
    if (valid[sp+1]>>nst)&1:stk.append((sp+1,nst,w|(u<<sp)))
 return out
def main():
 req=json.loads(sys.stdin.read());out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest()[:8],"big")
  mk=255;fn=fp=sols=0
  nchk=8 if ti==0 else 2
  for _ in range(nchk):
   vs=[]
   for _k in range(7):st,z=r64(st);vs.append(z&mk)
   ea,eb,la,lb,cm,cl,rhs=vs
   bf={w for w in range(256) if ((((ea&eb)^(((~ea)&mk)&((cm-w)&mk)))-((la&lb)^(((~la)&mk)&((cl-w)&mk))))&mk)==rhs}
   df=set(rch_dfs_w(ea,eb,la,lb,cm,cl,rhs,8))
   if len(bf)<=255 and len(df)<256:
    if bf-df:fn+=1
    if df-bf:fp+=1
   sols+=len(bf)
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"rch_8b_checks":nchk,"rch_fn":fn,"rch_fp":fp,"rch_bf_sols":sols,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
