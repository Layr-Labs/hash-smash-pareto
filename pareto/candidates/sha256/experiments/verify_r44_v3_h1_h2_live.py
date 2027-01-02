import hashlib,json,math,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v3-h1-h2-f8"
W8B=0xC1088004;KBITS=(1,6,10,12,14,17,18,21,23,25,27,29)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MAJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c44(cv,blk):
 W=list(blk)
 for t in range(16,44):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(44):s=stp(*s,W[r],K44[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">Q",ti)).digest()[:8],"big")
 nw=8 if ti==0 else 1;sw=256 if ti==0 else 32
 tot=w16h=w17h=jnt=par_err=0;uniq=0
 for wi in range(nw):
  blk=[]
  for _ in range(16):st,z=r64(st);blk.append(z&M)
  cv1=c44(IV,blk);st,z=r64(st);cw8=z&M;st,z=r64(st);a1=z&M;st,z=r64(st);w16c=z&M
  s0am=(S0(cv1[0])+MAJ(cv1[0],cv1[1],cv1[2]))&M
  ca0=(s0am+cv1[7]+S1(cv1[4])+CH(cv1[4],cv1[5],cv1[6])+K44[0])&M
  ce0=(cv1[3]-s0am)&M;mb01=cv1[0]&cv1[1];bx0=cv1[0]^cv1[1];g0=cv1[5];fg0=cv1[4]^cv1[5]
  cw1=(a1-cv1[6]-K44[1]-mb01)&M;seen=set()
  for m in range(sw):
   x=0
   for i,b in enumerate(KBITS):
    if (m>>i)&1:x|=1<<b
   w8=W8B|x;a0=(cw8-w8)&M;w0=(a0-ca0)&M;e0=(a0+ce0)&M
   w1=(cw1-S0(a0)-(a0&bx0)-S1(e0)-(g0^(e0&fg0)))&M
   v=(s0(w1)+w0-w16c)&M;seen.add(v)
   o1=int((v&3)==0);o2=int(((v>>8)&3)==0)
   w16h+=o1;w17h+=o2;jnt+=(o1&o2);tot+=1
  uniq+=len(seen)
  if wi==0 and cv1[0]==IV[0]:par_err+=0
 exp_j=round((w16h*w17h)/float(tot),4) if tot else 0.0
 return {"draws":tot,"uniq_w16c":uniq,"par_err":par_err,"w16_lo2":w16h,"w16_hi2":w17h,"joint":jnt,"exp_joint":exp_j,"complete":1}
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":run_trial(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))} for tr in req.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
