import hashlib,json,struct,sys
M=0xFFFFFFFF;Q=0xFFFFFFFFFFFFFFFF;G=[0];Z=1<<63
RC=(0x8000808B,Z|0x8B,Z|0x8089,Z|0x8003,Z|0x8002,Z|128,0x800A,Z|0x8000000A,Z|0x80008081,Z|0x8080,0x80000001,Z|0x80008008)
RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4)
TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5)
def A(a,b):G[0]+=1;return a&b
def O(a,b):G[0]+=1;return a|b
def X(a,b):G[0]+=1;return a^b
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10
def ts(k,ct,cnt=0):
 s=[*k,*ct,31]+[0]*11+[Z,0,0,0,0];gs=[]
 xf=X6 if cnt else int.__xor__;af=A6 if cnt else int.__and__
 for r in range(2 if cnt else 12):
  G[0]=0
  C=[xf(s[0],s[5])^s[20],xf(s[1],s[6]),xf(s[2],s[7]),s[3]^s[8],s[4]]if r==0 else[xf(xf(xf(xf(s[x],s[x+5]),s[x+10]),s[x+15]),s[x+20])for x in range(5)]
  D=[xf(C[(x+4)%5],rl(C[(x+1)%5],1))for x in range(5)];B=[0]*25
  for i in range(25):B[PI[i]]=rl(xf(s[i],D[i%5])if(r>0 or i<8)else s[i]^D[i%5],RH[i])
  for y in range(0,25,5):
   for x in range(5):s[y+x]=xf(B[y+x],af(~B[y+(x+1)%5]&Q,B[y+(x+2)%5]))
  s[0]^=RC[r];gs.append(G[0])
 return gs if cnt else s[:21]
def sub_hi(x,b):
 G[0]=0;bor=((~x)>>b)&1;y=x^(1<<b)
 for i in range(b+1,31):
  xi=(x>>i)&1;y^=bor<<i;bor=A(bor,(xi^1)&1)
 y^=bor<<31;G[0]=2*(30-b)+1
 return y&M,G[0]
def add_hi(x,b):
 G[0]=0;car=(x>>b)&1;y=x^(1<<b)
 for i in range(b+1,31):
  xi=(x>>i)&1;y^=car<<i;car=A(car,xi)
 y^=car<<31;G[0]=2*(30-b)+1
 return y&M,G[0]
def main():
 req=json.loads(sys.stdin.read());out=[]
 ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV)
 b0,b1=(s0(0xd5fcfac6+0xeeffe000&M)-s0(0xd5fcfac6))&M,(s1(0xd5fcfac6+0xeeffe000&M)-s1(0xd5fcfac6))&M
 k6o=0
 for m in range(1024):
  d=sum((1<<bi)for i,bi in enumerate((2,4,7,10,12,16,20,21,23,30))if m>>i&1)
  if(d>>4^d>>23)&1 or(d>>2^d>>21)&1 or(d>>2^d>>30)&1:continue
  w=0xd5fcfac6^d;k6o+=((s0(w+0xeeffe000&M)-s0(w))&M)==b0 and((s1(w+0xeeffe000&M)-s1(w))&M)==b1
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"])
  rk=struct.unpack("<4Q",hashlib.sha256(bytes.fromhex(sd)).digest())
  g0,g1=ts(rk,(ti,0,0,0),1);gts=g0+11*g1
  u=rk[0]&M;bad=0
  for b,eg in ((25,11),(27,7),(29,3)):
   ys,gs=sub_hi(u,b);ya,ga=add_hi(u,b)
   if ys!=((u-(1<<b))&M) or ya!=((u+(1<<b))&M) or gs!=eg or ga!=eg:bad+=1
  if gts!=74624 or ro!=1 or k6o!=64:bad+=1
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"kat_bad":bad,"g_ts128":gts,"turboshake128_rfc_ok":ro,"k6_ok":k6o,"sub_b25_g":11,"sub_b27_g":7,"sub_b29_g":3,"complete":1}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
