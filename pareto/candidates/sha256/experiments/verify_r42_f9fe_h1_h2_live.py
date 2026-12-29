import hashlib as H,json as J,struct as S,sys
M=4294967295
R=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
B=tuple(int((p**0.5%1)*(1<<32))for p in R[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in R)
o=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(o(x,2)^o(x,13)^o(x,22))&M;S1=lambda x:(o(x,6)^o(x,11)^o(x,25))&M
i=lambda x:(o(x,7)^o(x,18)^(x>>3))&M;Z=lambda x:(o(x,17)^o(x,19)^(x>>10))&M
def m(y):
 c=y;a=0;p=1070101>>1
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=i(c)
 return a^c
def v(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def l(j,D,C):
 w=[0]*16;w[14]=j;w[13]=-i(j)&M;w[12]=-i(w[13])&M;w[4]=D;w[3]=-(w[12]+i(D))&M;w[2]=C
 w[11]=-(i(w[3])+C)&M;w[10]=-i(w[11])&M;w[1]=-(w[10]+i(C))&M;w[9]=-i(w[10])&M;w[8]=-i(w[9])&M
 w[0]=-(Z(j)+w[9]+i(w[1]))&M;w[7]=-i(w[8])&M;w[5]=m(-(w[13]+D)&M);w[6]=m(-(j+w[5])&M)
 return w,-(i(w[7])+w[6])&M
def rt(sb,Q):
 j,D,C,c6,c7,cg,mb,mx=S.unpack("<8I",H.sha256(sb+b"H1H2-mb"+S.pack(">Q",Q)).digest())
 cb,cx=S.unpack("<2I",H.sha256(sb+b"H1H2-cx"+S.pack(">Q",Q)).digest()[:8])
 L,wb=l(j,D,C);u=B
 for r in range(15):u=v(u,L[r],K[r])
 F=32;s=X=Y=N=0;A=set()
 for q in range(F):
  L[15]=(wb+q)&M;W=list(L)
  for t in range(16,42):W.append((Z(W[t-2])+W[t-7]+i(W[t-15])+W[t-16])&M)
  P=u
  for r in range(15,42):P=v(P,W[r],K[r])
  E=tuple((B[k]+P[k])&M for k in range(8));A.add(E)
  if Q==0 and q<4:
   O=B
   for r in range(42):O=v(O,W[r],K[r])
   if tuple((B[k]+O[k])&M for k in range(8))!=E:s+=1
  if not(W[16]==0 and W[18]==0 and W[20]==0 and W[22]==q):s+=1
  T,G=E[0],E[1];z=(T-B[0])&M;sg=(z+cg)&M
  we=(c6+2-1096548480-G+(mb^(mx&T))-(cb^(cx&sg)))&M
  U=int(((we>>4)&1)==0 and((we>>7)&1)==0)
  w7=(c7-z)&M;V=int((((i((w7+67108864)&M)-i(w7))&M)^8912640)&3==0)
  X+=U;Y+=V;N+=(U&V)
 return{"n_draws":F,"mb_hoist_err":s,"cv1_dup":F-len(A),"f6_s01_hits":X,"f7_lo2_hits":Y,"joint_f67_hits":N,"jnt_rate":round(N/F,5)}
def main():
 I=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in I]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
