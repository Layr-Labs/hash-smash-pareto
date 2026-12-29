"""R42 dW[7]==0 H1/H2: LIVE RFC 9861 TurboSHAKE128 (Keccak-p[1600,12], 0x1F) PRG + KAT + avalanche -> 42R CV_1 balance check."""
import json,struct,sys
M=0xFFFFFFFF;M64=(1<<64)-1
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
RL=lambda x,n:((x<<n)|(x>>(64-n)))&M64
RC=(0x000000008000808B,0x800000000000008B,0x8000000000008089,0x8000000000008003,0x8000000000008002,0x8000000000000080,0x000000000000800A,0x800000008000000A,0x8000000080008081,0x8000000000008080,0x0000000080000001,0x8000000080008008)
RHO=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
def keccak_p12(st):
 a=list(st)
 for rc in RC:
  c=[a[x]^a[x+5]^a[x+10]^a[x+15]^a[x+20]for x in range(5)]
  d=[c[(x-1)%5]^RL(c[(x+1)%5],1)for x in range(5)]
  a=[a[i]^d[i%5]for i in range(25)]
  b=[0]*25
  for i in range(25):b[PI[i]]=RL(a[i],RHO[i])
  a=[b[y*5+x]^((~b[y*5+(x+1)%5]&M64)&b[y*5+(x+2)%5])for y in range(5)for x in range(5)]
  a[0]^=rc
 return a
def ts128_blk(root4,ctr4):
 st=[root4[0],root4[1],root4[2],root4[3],ctr4[0],ctr4[1],ctr4[2],ctr4[3]]+[0]*17
 st[8]^=0x1F;st[20]^=0x8000000000000000
 return keccak_p12(st)[:21]
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c42(blk):
 W=list(blk)
 for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=IV
 for r in range(42):s=stp(s,W[r],K[r])
 return tuple((IV[i]+s[i])&M for i in range(8))
def rt(sb,ti):
 kat_ok=int(tuple(ts128_blk((0,0,0,0),(0,0,0,0))[:4])==TV)
 r4=struct.unpack("<4Q",(sb+sb)[:32])
 blk=ts128_blk(r4,(ti,0,0,0))
 blkf=ts128_blk(r4,(ti^1,0,0,0))
 hd=sum((blk[k]^blkf[k]).bit_count()for k in range(8))
 av_ok=int(192<=hd<=320)
 b0=list(struct.unpack("<16I",struct.pack("<8Q",*blk[:8])))
 s15=IV
 for r in range(15):s15=stp(s15,b0[r],K[r])
 nd=64 if ti==0 else 16;err=m0=m1=jn=0;wh=b0[15]&0xFFFF0000
 for j in range(nd):
  b0[15]=wh|j;cv=c42(b0);W=list(b0)
  for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
  sh=s15
  for r in range(15,42):sh=stp(sh,W[r],K[r])
  if tuple((IV[k]+sh[k])&M for k in range(8))!=cv:err+=1
  f0=int((cv[0]&3)==0);f1=int((cv[4]&3)==0);m0+=f0;m1+=f1;jn+=(f0&f1)
 ts_ok=int(blk[0]!=0 or blk[1]!=0)
 return{"n_draws":nd,"ts128_live_ok":ts_ok,"ts128_kat_ok":kat_ok,"ts128_avalanche_ok":av_ok,"h1_par_err":err,"marg0_lo2":m0,"marg1_lo2":m1,"joint_lo2":jn,"complete":int(ts_ok and kat_ok and av_ok and err==0)}
def main():
 trs=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
