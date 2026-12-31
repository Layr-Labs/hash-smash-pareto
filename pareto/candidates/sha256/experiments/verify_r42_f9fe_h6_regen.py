import hashlib as H,json as J,math as M,struct as S,sys;j=4294967295;D=0xffffffffffffffff;C=2147483648;Z=3965507724;aa=3543513684;q=3525450470;L=(1704103065,1535974377,1422767453,586603892);Y=K=2719220288;G=571736640;r=33554496;s=538182144;I=532992;v=512;y=532480;o=537133568;F=2147483136;T=1487475861;U=277348480;V=1352733844;N=8388736;X=1073742336;_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];O=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
ab=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&j
ac=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&j
E=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&j
n=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&j
def R(a,b,c,d,e,f,g,h,w,k):i=(h+ac(e)+((e&f)^((~e&j)&g))+k+w)&j;p=(ab(a)+((a&b)^(a&c)^(b&c)))&j;return((i+p)&j,a,b,c,(d+i)&j,e,f,g)
def Q(a):a=(a+0x9e3779b97f4a7c15)&D;z=((a^(a>>30))*0xbf58476d1ce4e5b9)&D;z=((z^(z>>27))*0x94d049bb133111eb)&D;return a,z^(z>>31)
def A(u):p=(u[0]&(~(Y|T)&j))|(K|U);x=u[1]&(~G&j);c=x|r;e=x|s;z=u[2]&(~(I|V)&j);h=z|(v|N);k=z|(y|N);W=u[3]&(~o&j);g=W|o;i=W;b=u[4]|X;f=(b+F)&j;a=u[5];d=a^C;t=(Z+q)&j;w=(aa+q)&j;return(t,p,c,a,w,h,g,f),(t,p,e,d,w,k,i,b)
def l(x,h,w):
 d=int.from_bytes(H.sha256(x+b"H6-f9fe-pub"+S.pack(">Q",h)).digest()[:8],"big");u=[]
 for _ in range(6):d,z=Q(d);u.append(z&j)
 e,f=A(u);a=L[h&3];g=(4292890624,4292882432,4292890624,4292849664)[h&3];i=p=0
 for _ in range(w):
  W=[0]*28
  for k in range(16):d,zw=Q(d);W[k]=zw&j
  W[16]=(n(W[14])+W[9]+E(W[1])+W[0])&j;W[2]=(a-n(W[16])-W[11]-E(W[3]))&j
  for t in range(16,28):W[t]=(n(W[t-2])+W[t-7]+E(W[t-15])+W[t-16])&j
  b=R(*e,W[19],O[19]);c=R(*f,W[19],O[19]);p+=int(W[18]!=a or((b[0]-c[0])&j)!=C or b[4]!=c[4])
  if((n((W[27]+C)&j)-n(W[27]))&j)==g:i+=1
 return i,p
def m(sb):
 a=[[],[],[]];t=g=d=u=e=0;W=256;ND=32
 for h in range(W):
  k,w=l(sb,h,ND);a[h%3].append(k/float(ND));t+=k;g+=ND;d+=w
  if h==0:u,e=k,w
 f=t/float(g);se=M.sqrt(max(f*(1.-f),1e-12)/float(g));b=max(0.,f-2.326348*se);p=[sum(c)/len(c)for c in a];vs=[sum((x-p[i])**2 for x in a[i])/(len(a[i])-1)for i in range(3)];mg=sum(p)/3.;z=(sum(len(a[i])*(p[i]-mg)**2 for i in range(3))/2.)/max(sum((len(a[i])-1)*vs[i]for i in range(3))/(W-3),1e-12);return{"regen_cores":W,"total_r19_fails":d,"live_f27_draws":g,"live_f27_hits":t,"live_f27_rate":round(f,6),"live_f27_lcb99":round(b,6),"live_anova_F":round(z,6),"t0_f27_hits":u,"t0_r19_fails":e,"h6_live_regen_ok":int(d==0 and b>=0.105)}
def main():
 c=J.loads(sys.stdin.read()).get("trials",[]);b=[]
 for f in c:
  d=int(f.get("trial",0));e=bytes.fromhex(str(f["seed"]));W=32
  if d==0:a=m(e)
  else:g,h=l(e,d,W);a={"f27_draws":W,"f27_hits":g,"r19_fails":h}
  b.append({"trial":d,"message_a_hex":None,"message_b_hex":None,"observations":a})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":b},separators=(",",":"))+"\n")
if __name__=="__main__":main()
