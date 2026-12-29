import hashlib as H,json as J,struct as S,sys
M=0xFFFFFFFF
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def s0inv(y):
 c=y;a=0;p=0x105415>>1
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=s0(c)
 return a^c
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def mb_base(w14,w4,w2):
 w=[0]*16;w[14]=w14;w[13]=-s0(w14)&M;w[12]=-s0(w[13])&M;w[4]=w4;w[3]=-(w[12]+s0(w4))&M;w[2]=w2
 w[11]=-(s0(w[3])+w2)&M;w[10]=-s0(w[11])&M;w[1]=-(w[10]+s0(w2))&M;w[9]=-s0(w[10])&M;w[8]=-s0(w[9])&M
 w[0]=-(s1(w14)+w[9]+s0(w[1]))&M;w[7]=-s0(w[8])&M;w[5]=s0inv(-(w[13]+w4)&M);w[6]=s0inv(-(w14+w[5])&M)
 return w,-(s0(w[7])+w[6])&M
def rt(sb,ti):
 w14,w4,w2,c6,c7,cg,mb,mx=S.unpack("<8I",H.sha256(sb+b"H1H2-mb"+S.pack(">Q",ti)).digest())
 cb,cx=S.unpack("<2I",H.sha256(sb+b"H1H2-cx"+S.pack(">Q",ti)).digest()[:8])
 b0,wb=mb_base(w14,w4,w2);s15=IV
 for r in range(15):s15=stp(s15,b0[r],K[r])
 nd=32;err=m0=m1=jn=0;cvs=set()
 for cvi in range(nd):
  b0[15]=(wb+cvi)&M;W=list(b0)
  for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
  sh=s15
  for r in range(15,42):sh=stp(sh,W[r],K[r])
  cv=tuple((IV[k]+sh[k])&M for k in range(8));cvs.add(cv)
  if ti==0 and cvi<4:
   sf=IV
   for r in range(42):sf=stp(sf,W[r],K[r])
   if tuple((IV[k]+sf[k])&M for k in range(8))!=cv:err+=1
  if not(W[16]==0 and W[18]==0 and W[20]==0 and W[22]==cvi):err+=1
  a3,b42=cv[0],cv[1];a42=(a3-IV[0])&M;sg=(a42+cg)&M
  we=(c6+2-0x415c0080-b42+(mb^(mx&a3))-(cb^(cx&sg)))&M
  f6=int(((we>>4)&1)==0 and((we>>7)&1)==0)
  w7=(c7-a42)&M;f7=int((((s0((w7+0x04000000)&M)-s0(w7))&M)^0x0087ff00)&3==0)
  m0+=f6;m1+=f7;jn+=(f6&f7)
 return{"n_draws":nd,"mb_hoist_err":err,"cv1_dup":nd-len(cvs),"f6_s01_hits":m0,"f7_lo2_hits":m1,"joint_f67_hits":jn,"jnt_rate":round(jn/nd,5)}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
