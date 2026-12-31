import hashlib as H,json as J,struct as S,sys;M=4294967295;z=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];A=tuple(int((p**0.5%1)*(1<<32))for p in z[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in z)
l=lambda x,n:((x>>n)|(x<<(32-n)))&M
q=lambda x:(l(x,2)^l(x,13)^l(x,22))&M;y=lambda x:(l(x,6)^l(x,11)^l(x,25))&M
D=lambda x:(l(x,7)^l(x,18)^(x>>3))&M;E=lambda x:(l(x,17)^l(x,19)^(x>>10))&M
v=lambda e,f,g:((e&f)^((~e&M)&g))&M;o=lambda a,b,c:((a&(b|c))|(b&c))&M
def m(j,w,k):a,b,c,d,e,f,g,h=j;i=(h+y(e)+v(e,f,g)+k+w)&M;n=(q(a)+o(a,b,c))&M;return((i+n)&M,a,b,c,(d+i)&M,e,f,g)
def u(b,a):
 W=list(a)
 for t in range(16,42):W.append((E(W[t-2])+W[t-7]+D(W[t-15])+W[t-16])&M)
 s=b
 for r in range(42):s=m(s,W[r],K[r])
 return tuple((b[i]+s[i])&M for i in range(8))
def C(x,G):
 w=0;F=16
 for j in range(F):
  Q=H.sha256(x+S.pack(">QQ",G,j*2)).digest();R=H.sha256(x+S.pack(">QQ",G,j*2+1)).digest();T=H.sha256(x+b"S6"+S.pack(">QQ",G,j)).digest();n=u(A,S.unpack(">16I",Q+R));N=S.unpack(">8I",T);L,k,i,t,V,U=N[:6];I=(V-L+q(k)+o(k,i,t))&M;O=(U-k+q(i)+o(i,t,I))&M;s=n
  for r,p in enumerate((O,I,t,i,k,L)):a,b,c,d,e,f,g,h=s;W=(p-(q(a)+o(a,b,c))-h-y(e)-v(e,f,g)-K[r])&M;s=m(s,W,K[r])
  w+=int(s[:6]==N[:6])
 return{"messages":F,"back_solve_s6_ok":w,"bijection_err":F-w}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":C(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
