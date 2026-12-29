import hashlib as H,json as J,struct as S,sys
l=4294967295;ac=2147483648
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
aa,z,C,Z,K,DW12=285220864,4194172928,2160870016,523767650,4292857856,201046424
DW6,T7=2125184640,8912640;WFS=(1734247044,3304920779,3958225326,4266558083)
DW7_PS=(67108864,4227858432);W7_WS=(171873498,233766553)
W14T=(2420339480,268007440,2403564568,284784400,272791408,2415426680,256014448,2432201592)
W15,W16,W17,W18=1078214832,3430354585,2290909891,3525450470
O=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824)
N=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456)
V=(133121,1074135556,128,8781824,4456448)
G=(4292857856,4292890624);P=tuple(((-im-K)&l)for im in G)
def ab(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
rr=lambda x,n:((x>>n)|(x<<(32-n)))&l
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&l;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&l
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&l;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&l
o=lambda w,d:(s0((w+d)&l)-s0(w))&l;U=lambda w,d:(s1((w+d)&l)-s1(w))&l
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&l)&g))+k+w)&l;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&l
 return((t1+t2)&l,a,b,c,(d+t1)&l,e,f,g)
def ex42(m):
 W=list(m)
 for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&l)
 return W
def c42(cv,m):
 W=ex42(m);s=cv
 for r in range(42):s=stp(s,W[r],K42[r])
 return tuple((cv[i]+s[i])&l for i in range(8))
def I():
 r16=len({ab(v)for v in O});r15=len({ab(v)for v in N});r14=len({ab(v)for v in V})
 R=int(r16==21);y=1;u=set();A=W16^O[15]
 for cm in range(1024):
  cw=W16
  for bi,bv in enumerate((2097169,8388672,2147501056,16777216,67108864,32768,524288,1048576,69632,4)):
   if(cm>>bi)&1:cw^=bv
  d11=(ac-U(cw,z))&l;u.add(d11)
  if((o(cw,z)+C)&l)!=0 or((U(cw,z)+d11)&l)!=ac:y=0
  for bv in(2,8,32,128,537919744,512,2048,268443648,262144,4194304,1073741824):
   w2=cw^bv
   if((o(w2,z)+C)&l)!=0 or((U(w2,z)+d11)&l)!=ac:y=0
 M=[W15]
 for bv in N:M+=[x^bv for x in M]
 Q=int(len(set(M))==8192 and all(((o(w,C)+Z)&l)==0 and(U(w,C)&15)==0 for w in M))
 q=1
 for bi in range(4):
  b1,b0=bi>>1,bi&1;db=(b1<<21)|(b0<<25);d15=(C-db)&l;d6=(DW6+db)&l;w15b=W15|(b1<<20)|(b0<<24);B=A^(b1<<23)^(b1<<26)^(b0<<31)
  q&=int(((o(w15b,d15)+Z)&l)==0 and((o(WFS[bi],d6)+Z)&l)==0 and((d15+T7+d6)&l)==0 and((o(B,z)+d15)&l)==0 and(((B>>19)^(B>>10))&1)==0 and(((B>>16)^(B>>23)^(B>>24)^(B>>26))&1)==0)
 ims=set(G);F=D=E=1
 for fi in range(8):
  wx=(578813952 if fi&4 else 0)^(2147485696 if fi&2 else 0)^(2751463424 if fi&1 else 0)
  ad=(-o(W15^wx,C))&l;L=[W14T[fi]]
  for bv in V:L+=[x^bv for x in L]
  F&=int(len(set(L))==32 and all(((-(o(w,ad)+K))&l)in ims for w in L))
  D&=int(sum(1 for w in L if((-(o(w,ad)+K))&l)==G[0])==16 and sum(1 for w in L if((-(o(w,ad)+K))&l)==G[1])==16)
  E&=int(sum(1 for w in L if o(w,ad)==P[0])==16 and sum(1 for w in L if o(w,ad)==P[1])==16)
 Y=int(all(o(w,d)==T7 for w,d in zip(W7_WS,DW7_PS)))
 T=int(((o(W18,ac)+aa)&l)==0 and((U(W18,ac)+K)&l)==0 and((o(W17,aa)+z)&l)==0 and((U(W17,aa)+DW12)&l)==0 and len(u)==64)
 X=int((((A>>19)^(A>>10))&1)==0 and(((A>>16)^(A>>23)^(A>>24)^(A>>26))&1)==0)
 return{"f15_b21_ok":int(R and y),"f15_dw11_classes":len(u),"f14_8192_z_ok":Q,"b0b3_cube_ok":q,"t8_f13_32_ok":F,"f13_2rhs_16_16":D,"f13_ds0_16_16":E,"dim_joint":r16+r15+r14+3,"b19_b26_ok":X,"w6_w7_2p_ok":int(q and Y),"w18_w17_s1_ok":T,"all_kat_ok":int(R and y and Q and q and F and D and E and Y and T and X)}
def main():
 req=J.loads(sys.stdin.read());sk=I();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(S.unpack(">16I",H.sha256((sd+":0").encode()).digest()+H.sha256((sd+":1").encode()).digest()));M=IV
  for r in range(15):M=stp(M,blk[r],K42[r])
  W=ex42(blk);sh=M
  for r in range(15,42):sh=stp(sh,W[r],K42[r])
  obs={"hoist42_ok":int(tuple((IV[j]+sh[j])&l for j in range(8))==c42(IV,blk))}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
