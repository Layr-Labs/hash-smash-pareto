import base64 as B,hashlib as H,json as J,struct as S,sys,zlib as Z
M=4294967295;E=2147483648
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
W18,W17,W15_0=3525450470,2290909891,1078214832
T,q,l,C,A,Y,D7,W7=285220864,4194172928,2160870016,4292857856,201046424,2125184640,67108864,171873498
X=(4292857856,4292890624)
PAD=(E,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024)
_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66"
_B="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769"
G=_A+"f487f04b447ea95bf25a629d5175806b6adb"+_B;I=_A+"e48df06bcc6ff94ba8548a9e6275806beadf"+_B
z="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3"
y="eNqb6VXu08AU999yUjvjAau1R66nfdrisGKSj0Ywq+QBhvlsM4rZJ2wIOZY1E6qucQdjcTrjzdQd880XLnzWcgah7uiEDQFHHKDqDhvPrf3X4WB1f8eC3bscNJgmwdRNqNjLv6Hg2BOYOr4HD++wabB0nZa2u+G8oNIJoa6ef0PAM4g6rrjnGZNE4wM91hotaNsmuXDNlSyYOskSx/4NEUcOwNRJNDIyJlUsyO/ZsnkusjqJmqPI6m4zWhbcCJ/37mfj3itiCSsmRcDUCZTvFQCqS4Gpk2DqNLS9bFw0rW/GkoVPWv7D1E0p/R+wIeaIH8Qf9+5yTjNwvPXQtmGb8laRhA4huD8+1jsIbHA4kgRTx8RYoxK2KzN1D/NGFHUlpS4BSOoeur75UJGluvokh+uWqQvPhYTD1P0s2dcPVHcMpu5J08KdYWe/ljc2SU0oPlBZAFNXUWPVv6HAFaKO697RDXpcO9vVwnkaPK5yTfQJUYGp+1DhxL/B5+gJmDrBkB4PmRd364+E2PydfkT3I9wfBcf4N2QceQRV91NDy5HN+uyS/xOYJfknsrBshKmrKbS5sMHjqBtMnUjC5irfuomnZzBM5U04YBoCU1dZbTFhg8+RHAA2dhPx"
F=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(F(x,7)^F(x,18)^(x>>3))&M;V=lambda x:(F(x,17)^F(x,19)^(x>>10))&M
S0=lambda x:(F(x,2)^F(x,13)^F(x,22))&M;S1=lambda x:(F(x,6)^F(x,11)^F(x,25))&M
k=lambda w,d:(s0((w+d)&M)-s0(w))&M;ac=lambda w,d:(V((w+d)&M)-V(w))&M
def u():
 raw=Z.decompress(B.b64decode(y));N=[];ok=0
 for idx in range(16):
  P=X[idx&1];v,w6,w8,w9,w10,w11,w12,w13,af,ag=S.unpack_from("<10I",raw,40*idx)
  O=(-k(ag,l))&M;ab=(E-ac(v,q))&M;aa=(T-ac(ag,l))&M;d9=(q-ac(af,O))&M;d8=(-(T+k(w9,d9)))&M
  ok+=int(((k(v,q)+l)&M)==0 and((-(k(af,O)+C))&M)==P and((k(w13,C)+A)&M)==0 and((k(w12,A)-(E-ab))&M)==0 and((k(w11,ab)+aa)&M)==0 and((k(w10,aa)+E+d9)&M)==0 and((k(w8,d8)+q+D7)&M)==0 and((k(W7,D7)+l+Y)&M)==0 and((k(w6,Y)+O)&M)==0)
  R=(w6,W7,w8,w9,w10,w11,w12,w13,af,ag);ds=(Y,D7,d8,d9,aa,ab,A,C,O,l)
  N.append((v,R,tuple((a+b)&M for a,b in zip(R,ds)),P))
 return N,ok//2
def D(m):
 W=list(m)
 for t in range(16,42):W.append((V(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def sf(st,w,r):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def cr(cv,blk,nr=42):
 W=D(blk);s=cv
 for r in range(nr):s=sf(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
def L():
 b0,b1=bytes.fromhex(G),bytes.fromhex(I)
 if b0==b1 or b0[:64]!=b1[:64]:return 0
 dg=lambda b:S.pack(">8I",*cr(cr(cr(IV,S.unpack(">16I",b[:64]),31),S.unpack(">16I",b[64:]),31),PAD,31)).hex()
 return int(dg(b0)==dg(b1)==z)
def main():
 req=J.loads(sys.stdin.read());r31k=L();N,t8k=u();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"]).encode();ns=16;ae=fh=ad=o=0
  for j in range(ns):
   v,R,tR,P=N[(i+j)&15];d0=H.sha256(sd+S.pack(">II",i,j*2)).digest();d1=H.sha256(sd+S.pack(">II",i,j*2+1)).digest()
   w3,w4,w5=S.unpack_from(">3I",d0,0);st7=S.unpack_from("<7I",d1,0)
   w2=(W18-V(v)-R[5]-s0(w3))&M;w1=(W17-V(R[9])-R[4]-s0(w2))&M;w0=(v-V(R[8])-R[3]-s0(w1))&M
   ML=(w0,w1,w2,w3,w4,w5)+R;MR=(w0,w1,w2,w3,w4,w5)+tR
   WL=D(ML);U=D(MR);Q=WL[27]
   ae+=int(ML!=MR and ML[:6]==MR[:6]and U[19:27]==WL[19:27]and((U[27]-Q)&M)==E)
   sL=sf((*st7,Q),Q,27);sR=sf((*st7,U[27]),U[27],27)
   for r in range(28,42):sL=sf(sL,WL[r],r);sR=sf(sR,U[r],r)
   hit=int(((V(U[27])-V(Q))&M)==P);fh+=hit
   if hit:ad+=int(U[28:42]==WL[28:42]and sL==sR)
   else:o+=int(U[29]!=WL[29])
  obs={"n_pairs":ns,"pair_k27_ok":ae,"f27_hits":fh,"f27_tail42_ok":ad,"non_f27_div_ok":o,"t8_img13_ok":t8k,"r31_cal_wit_ok":r31k}if i==0 else{"n_pairs":ns,"pair_k27_ok":ae,"f27_hits":fh,"f27_tail42_ok":ad,"non_f27_div_ok":o}
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
