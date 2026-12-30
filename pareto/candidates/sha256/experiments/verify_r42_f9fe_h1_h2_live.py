import hashlib as H,json as J,struct as S,sys;M=4294967295;v=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];s=tuple(int((p**0.5%1)*(1<<32))for p in v[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in v)
o=lambda x,n:((x>>n)|(x<<(32-n)))&M
z=lambda x:(o(x,2)^o(x,13)^o(x,22))&M;A=lambda x:(o(x,6)^o(x,11)^o(x,25))&M
i=lambda x:(o(x,7)^o(x,18)^(x>>3))&M;u=lambda x:(o(x,17)^o(x,19)^(x>>10))&M
def m(y):
 c=y;a=0;p=1070101>>1
 for _ in range(31):
  if p&1:a^=c
  p>>=1;c=i(c)
 return a^c
def q(n,w,k):a,b,c,d,e,f,g,h=n;j=(h+A(e)+((e&f)^((~e&M)&g))+k+w)&M;p=(z(a)+((a&b)^(a&c)^(b&c)))&M;return((j+p)&M,a,b,c,(d+j)&M,e,f,g)
def l(a,c,b):w=[0]*16;w[14]=a;w[13]=-i(a)&M;w[12]=-i(w[13])&M;w[4]=c;w[3]=-(w[12]+i(c))&M;w[2]=b;w[11]=-(i(w[3])+b)&M;w[10]=-i(w[11])&M;w[1]=-(w[10]+i(b))&M;w[9]=-i(w[10])&M;w[8]=-i(w[9])&M;w[0]=-(u(a)+w[9]+i(w[1]))&M;w[7]=-i(w[8])&M;w[5]=m(-(w[13]+c)&M);w[6]=m(-(a+w[5])&M);return w,-(i(w[7])+w[6])&M
def C(O,p):
 g,w4,w2,T,U,X,Z,mx=S.unpack("<8I",H.sha256(O+b"H1H2-mb"+S.pack(">Q",p)).digest());V,Y=S.unpack("<2I",H.sha256(O+b"H1H2-cx"+S.pack(">Q",p)).digest()[:8]);h,wb=l(g,w4,w2);d=s
 for r in range(15):d=q(d,h[r],K[r])
 D=32;c=L=N=x=0;f=set();a=(p*2041)&65504
 for k in range(D):
  b=(a+k)&65535;h[15]=(wb+b)&M;W=list(h)
  for t in range(16,42):W.append((u(W[t-2])+W[t-7]+i(W[t-15])+W[t-16])&M)
  E=d
  for r in range(15,42):E=q(E,W[r],K[r])
  n=tuple((s[j]+E[j])&M for j in range(8));f.add(n)
  if p==0 and k<4:
   y=s
   for r in range(42):y=q(y,W[r],K[r])
   if tuple((s[j]+y[j])&M for j in range(8))!=n:c+=1
  if not(W[16]==0 and W[18]==0 and W[20]==0 and W[22]==b and W[29]==(u(W[27])+b)&M and W[30]==(u(W[28])+W[23]+i(h[15])+g)&M):c+=1
  F,w=n[0],n[1];e=(F-s[0])&M;sg=(e+X)&M;R=(T+2-1091846288-w+(Z^(mx&F))-(V^(Y&sg)))&M;G=int(((R>>4)&1)==0 and((R>>7)&1)==0);Q=(U-e)&M;I=int(((i(Q)-i(Q))&M)==0);L+=G;N+=I;x+=(G&I)
 return{"n_draws":D,"mb_hoist_err":c,"cv1_dup":D-len(f),"f6_s01_hits":L,"f7_lo2_hits":N,"joint_f67_hits":x,"jnt_rate":round(x/D,5)}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":C(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
