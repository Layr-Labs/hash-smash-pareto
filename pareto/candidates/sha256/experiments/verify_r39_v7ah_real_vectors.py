#!/usr/bin/env python3
"""Verify 39R KATs, 8/8 SFS/SFSS, m0!=m1, b0_w15, cvi; full-collision event schema, None/None (power=0)."""
import json,struct as _pst,sys
M=0xffffffff
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
DW=(0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000)
def pr(x,n):return((x>>n)|(x<<(32-n)))&M
def c3(k,j):
 w=list(j)
 for i in range(16,39):
  x,y=w[i-15],w[i-2];w.append((w[i-16]+(pr(x,7)^pr(x,18)^(x>>3))+w[i-7]+(pr(y,17)^pr(y,19)^(y>>10)))&M)
 a,b,c,d,e,f,g,h=k
 for i in range(39):
  l=(h+(pr(e,6)^pr(e,11)^pr(e,25))+(g^(e&(f^g)))+K[i]+w[i])&M
  m=((pr(a,2)^pr(a,13)^pr(a,22))+(b^((a^b)&(b^c))))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+l)&M,c,b,a,(l+m)&M
 return tuple((k[i]+v)&M for i,v in enumerate((a,b,c,d,e,f,g,h)))
def h3(a):
 b=a+b"\x80"+b"\x00"*((55-len(a))%64)+_pst.pack(">Q",len(a)*8);c=IV
 for i in range(0,len(b),64):c=c3(c,_pst.unpack(">16I",b[i:i+64]))
 return b"".join(_pst.pack(">I",x)for x in c)
A4,A5,A6,A7=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960
E8,E9,E10,E11=0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100
W12,W13,W14,W15=0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
RB={0x40017cc1,0x3ffe8341,0x400184c1,0x400284c1,0x40027cc1,0x3ffd8341,0x3ffe7b41,0x3ffd7b41,0x3ffd8441,0x3ffe8441,0x3ffd7c41,0x3ffe7c41,0x40017bc1,0x400183c1,0x40027bc1,0x400283c1}
VS=[
("SFS0",(0x9dee01a9,0xdc523552,0xd4b8952a,0xbb64d484,0x8b2ee828,0x03e90a9f,0xd7c71207,0xff40063b),0x1c74b8f9,0xd3725418,0x40db97ae,0xb611b93a,(0x3341e1ee,0x1797837d,0x1c4d0e64,0x8a5eb195,0xd713a8db,0xcf66ec44,0x9cfdb752,0xf48bc863)),
("SFS1",(0x246f750a,0xd493ce54,0xbb8d11ad,0x6e930d31,0xbdbc6e78,0x4792596d,0x36a1fb9e,0xf774fbd0),0x1426a2f0,0x13e73aa5,0xa66c37cb,0x364fba3e,(0x4c7153c6,0xbde30a52,0x592aeb6b,0x3cb6db5d,0x4b3f33b9,0x52116650,0x5e907152,0x38a717b4)),
("SFS2",(0x31df04a6,0xfdf544b9,0x42c6e868,0xc73c17ae,0xd754273d,0x45460f04,0xd913155d,0x34d7bff1),0xe63c9f81,0xf630beef,0x3dd85d12,0xb5efb93c,(0x6323771c,0x068db61e,0x65fb8c0b,0x485538e8,0xc59645db,0x539ad065,0x5e064799,0x8510f615)),
("SFS3",(0xc5bc326f,0xd5ed8537,0x81aa2590,0xf9e296b1,0x4dae4a5d,0x1766d2fb,0x26b3f38a,0x3962b6c6),0xe6b5146d,0x8060e899,0xbd0e8511,0x3677b948,(0x04319e50,0x8f6946aa,0x82e27abb,0xdac7f9cc,0xb8055496,0x683d5f04,0x3437f4d5,0xb30b23e6)),
("SFSS0",(0x2e2885fa,0xd06793b0,0x895d6b98,0xb72bf836,0x5b3d1852,0xe582b7d0,0x6f6466a4,0xf3d6d713),0x1c74b8f9,0xd3725418,0x40db97ae,0xb611b93a,(0x0ca4bd1b,0xd237db95,0xc0c8d0d2,0xe1c35c24,0x588811bf,0x9e74d3c6,0x36f93111,0xea322bba)),
("SFSS1",(0xe35fa313,0x954849a1,0x00483dc2,0x01128710,0x2191416d,0x58370d48,0x42daf6cb,0x75315bdd),0x1426a2f0,0x13e73aa5,0xa66c37cb,0x364fba3e,(0x3476a1c7,0x56fd889c,0x93def571,0x274ca273,0x3ccdd4c2,0xda0ac1de,0xf6118494,0x58244fa0)),
("SFSS2",(0x152ceac6,0x3ace139b,0xabea523e,0x1bf81e50,0x93cf5d83,0x1add664c,0x2d077e51,0x25c28ff9),0xe63c9f81,0xf630beef,0x3dd85d12,0xb5efb93c,(0x237cd70f,0xf592ae16,0xf3b908f4,0x11807094,0x0a5b597c,0x9e0d2473,0x5fc20726,0x7af18d41)),
("SFSS3",(0x655e85ba,0xed367aa6,0x8d7b9f21,0x30a2fc0a,0xfcfe2421,0xfdf85118,0xe0c0cf06,0x3f070672),0xe6b5146d,0x8060e899,0xbd0e8511,0x3677b948,(0x91fba708,0xc1b96db6,0xc7c2dc38,0xcfcb55a6,0xd7b57e1a,0x29f1545a,0xe331220a,0xbdd962ce)),
]
def S0(x):return pr(x,2)^pr(x,13)^pr(x,22)
def S1(x):return pr(x,6)^pr(x,11)^pr(x,25)
def s0(x):return pr(x,7)^pr(x,18)^(x>>3)
def ch(e,f,g):return g^(e&(f^g))
def mj(a,b,c):return b^((a^b)&(b^c))
def d1(w):
 b=(w>>31)&1;return(not(((w>>20)^(w>>16)^b)&1))and(not(((w>>10)^(w>>27)^b)&1))and(not(((w>>3)^(w>>14)^b)&1))
def rc(n,o,p,q,s):
 A=[o,p,q,s,A4,A5,A6,A7];E=[E8,E9,E10,E11];a,c,d,h,b,e,f,j=n;m=[0]*16
 for r in range(8):
  l=(S0(a)+mj(a,c,d))&M;g=(A[r]-l)&M;t=(h+g)&M
  m[r]=(g-j-S1(b)-ch(b,e,f)-K[r])&M;j,f,e,b,h,d,c,a=f,e,b,t,d,c,a,A[r]
 for r in range(4):
  g=(E[r]-h)&M;l=(S0(a)+mj(a,c,d))&M;u=(g+l)&M
  m[8+r]=(g-j-S1(b)-ch(b,e,f)-K[8+r])&M;j,f,e,b,h,d,c,a=f,e,b,E[r],d,c,a,u
 m[12],m[13],m[14],m[15]=W12,W13,W14,W15;k=list(m)
 for i in range(5):k[8+i]=(k[8+i]+DW[i])&M
 return m,k
def main():
 k=json.loads(sys.stdin.read())
 assert h3(b"").hex()=="0862ca96124b8ad3dd0546cf096fddb2d6b566a3830d530b1a44449896512bc2"
 assert h3(b"abc").hex()=="d7cf60f1f046c4897e1550230af0c51e41866e47400d0dc926f67c165090cfef"
 assert(0x76fa8a03-0x76fa8983)==0x80
 for b in range(16384):
  e,f,q=(b*37+13)&0x1ff,(b*7+3)&0x1f,(b*5+1)&0xf;a=e|(f<<9)|(q<<14)|(b<<18)
  assert(a&0x1ff)==e and((a>>9)&0x1f)==f and((a>>14)&0xf)==q and((a>>18)&0x3fff)==b
 g=[(0x01020304*(i+1))&M for i in range(15)]+[0xffffffff]
 for b in range(4):
  m=list(g);m[15]=(m[15]+b)&M;assert c3(IV,m)[0]!=c3(IV,g)[0]or b==0
 c=0
 for _,j,r,s,u,v,o in VS:
  h,n=rc(j,r,s,u,v)
  assert h!=n and c3(j,h)==c3(j,n)==o and d1(h[8])
  assert((s0((h[11]+DW[3])&M)-s0(h[11]))&0x7fffffff)in RB
  p=list(n);p[15]^=1;assert c3(j,p)!=o;c+=1
 l={"std_iv_kat_ok":2,"vecs_passed":c,"twin_delta":128,"cvi_roundtrip":16384,"b0_wrap_ok":4,"neg_ctrl_rejected":c}
 d=[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,"observations":l}for t in k["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":d},sort_keys=True,separators=(",",":"))+"\n")
if __name__=="__main__":main()
