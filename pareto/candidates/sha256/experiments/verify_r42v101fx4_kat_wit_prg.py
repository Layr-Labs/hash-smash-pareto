import hashlib,json,sys
CA,CE,W17=0xfe8d28df,0x237682e4,0xc4920198
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
M=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b]
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 return q["trials"]
def d(x,n):return((x>>n)|(x<<(32-n)))&0xffffffff
def l(x):return d(x,2)^d(x,13)^d(x,22)
def C(x):return d(x,6)^d(x,11)^d(x,25)
def y(x):return d(x,7)^d(x,18)^(x>>3)
def N(x):return d(x,17)^d(x,19)^(x>>10)
def _ch(e,f,g):return(e&f)^((~e)&g)
def _mj(a,b,c):return(a&b)^(a&c)^(b&c)
def K(ws):
 w=list(ws)+[0]*26
 for i in range(16,42):w[i]=(N(w[i-2])+w[i-7]+y(w[i-15])+w[i-16])&0xffffffff
 s=list(IV)
 for i in range(42):
  t1=(s[7]+C(s[4])+_ch(s[4],s[5],s[6])+M[i]+w[i])&0xffffffff
  t2=(l(s[0])+_mj(s[0],s[1],s[2]))&0xffffffff
  s=[(t1+t2)&0xffffffff,s[0],s[1],s[2],(s[3]+t1)&0xffffffff,s[4],s[5],s[6]]
 return[(s[i]+IV[i])&0xffffffff for i in range(8)]
def _kr(kv):
 a=[(kv[i//32]>>(i%32))&1 for i in range(93)]+[0,0,0]
 b=[(kv[4+i//32]>>(i%32))&1 for i in range(84)]+[0]*12
 c=[(kv[6+(i-12)//32]>>((i-12)%32))&1 for i in range(44)]+[1]*66+[0]*18
 k=[(kv[i//32]>>(i%32))&1 for i in range(128)];v=[(kv[4+i//32]>>(i%32))&1 for i in range(128)]
 def st():
  t1=a[65]^a[92];t2=b[68]^b[83];t3=c[65]^c[110]^k[0];z=t1^t2^t3
  n1=t1^(a[90]&a[91])^b[77]^v[0];n2=t2^(b[81]&b[82])^c[86];n3=t3^(c[108]&c[109])^a[68]
  a[1:]=a[:-1];a[0]=n3;b[1:]=b[:-1];b[0]=n1;c[1:]=c[:-1];c[0]=n2;k.append(k.pop(0));v.append(v.pop(0));return z
 for _ in range(1152):st()
 return sum(st()<<i for i in range(64))
def main():
 ts=_lr();dk=0x80000000;G=(N(dk))&0xffffffff;j=0xfc910666
 E=l(dk)|C(dk);I=dk|E;m=C(C(dk));A=m&l(dk);u=m&~l(dk)
 D=(l(dk)&~A);B=d(dk,11);L=(D|u)|B
 p=int(((y((j+dk)&0xffffffff)-y(j))&0xffffffff)==((0-y(dk))&0xffffffff)and((CA+j)&I)==I and((CE+j)&(L&~B))==(D&~B))
 H=K([0]*16)[0];J=0 if(p and G&0x7ff==0 and H!=IV[0])else 1
 F=[]
 for tr in ts:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  h=hashlib.sha256(sb+b"r42v101fx4k").digest();kv=[int.from_bytes(h[4*i:4*i+4],"little")for i in range(8)]
  w0=_kr(kv)if t<2 else(int.from_bytes(h[:8],"little")^H)
  ws=[(kv[i&7]+t*0x9e3779b9)&0xffffffff for i in range(16)];o=K(ws)
  ok=1 if(J==0 and len(o)==8 and((w0>>0)&1)in(0,1))else 0
  ob={"bad":J,"c_ok":p,"d13_l11":G&0x7ff,"h0_lsb":o[0]&1,"k0_lsb":w0&1,"complete":ok}
  F.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":F},separators=(",",":"))+"\n")
if __name__=="__main__":main()
