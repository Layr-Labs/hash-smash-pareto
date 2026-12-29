import hashlib as H,json as J,struct as S,sys
M=4294967295
O=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
V=tuple(int((p**0.5%1)*(1<<32))for p in O[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in O)
l=lambda x,n:((x>>n)|(x<<(32-n)))&M
q=lambda x:(l(x,2)^l(x,13)^l(x,22))&M;N=lambda x:(l(x,6)^l(x,11)^l(x,25))&M
s0=lambda x:(l(x,7)^l(x,18)^(x>>3))&M;s1=lambda x:(l(x,17)^l(x,19)^(x>>10))&M
L=lambda e,f,g:((e&f)^((~e&M)&g))&M;o=lambda a,b,c:((a&(b|c))|(b&c))&M
def m(st,w,k):
 a,b,c,d,e,f,g,h=st;U=(h+N(e)+L(e,f,g)+k+w)&M;t2=(q(a)+o(a,b,c))&M
 return((U+t2)&M,a,b,c,(d+U)&M,e,f,g)
def z(R,y):
 W=list(y)
 for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=R
 for r in range(42):s=m(s,W[r],K[r])
 return tuple((R[i]+s[i])&M for i in range(8))
def rt(G,I):
 F=0;E=16
 for j in range(E):
  Y=H.sha256(G+S.pack(">QQ",I,j*2)).digest();Z=H.sha256(G+S.pack(">QQ",I,j*2+1)).digest()
  d2=H.sha256(G+b"S6"+S.pack(">QQ",I,j)).digest()
  A=z(V,S.unpack(">16I",Y+Z));T=S.unpack(">8I",d2);Q,v,u,D,e9,e8=T[:6]
  P=(e9-Q+q(v)+o(v,u,D))&M;X=(e8-v+q(u)+o(u,D,P))&M;s=A
  for r,B in enumerate((X,P,D,u,v,Q)):
   a,b,c,d,e,f,g,h=s;wr=(B-(q(a)+o(a,b,c))-h-N(e)-L(e,f,g)-K[r])&M;s=m(s,wr,K[r])
  F+=int(s[:6]==T[:6])
 return{"messages":E,"back_solve_s6_ok":F,"bijection_err":E-F}
def main():
 C=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in C]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
