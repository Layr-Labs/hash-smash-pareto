import hashlib as H,json as J,math,struct as S,sys;M=4294967295;Q=(1<<64)-1;O=Q>>1;L=int((2**0.5%1)*(1<<32))
def f(x):
 c=0
 while x:x&=x-1;c+=1
 return c
def l(u,s,m):j,q,a,k,p,c,n,b,g=u;i=((a>>s)&m)+((k>>s)&m)+(g&1);return i,((b>>s)&m)+((q>>s)&m)+(((p>>s)&(j>>s))&m)+(((c>>s)^((n>>s)&i))&m)+(g>>1)
def E(s,n,a,g,t,c,i,b):q=(a&15)+(g&15);p=(q>>4)&1;v=((a>>4)^(g>>4)^p)&1;k=t&s;j=(k>>4)&1;u=(c^(i&q))&15;m=((c>>4)^((i>>4)&v))&1;r=(b&15)+(n&15)+(k&15)+u;return p,r,j,m,(((b>>4)^(n>>4)^j^m^(r>>4))&1)^1
def F(i,r,a,j,p,c,k,b,t,u,m,q):g=((a>>4)&15)+((j>>4)&15)+t;n=m|((((p>>5)&(i>>5))&7)<<1);s=q|((((c>>5)^((k>>5)&(g>>1)))&7)<<1);w=((b>>4)&15)+((r>>4)&15)+n+s+((u>>4)&3);return g,w,(w>>1)&1,((w>>3)&1)^1
def G(r,K,b,t,z,j,u,c,k,T,m,s,i):a=(k>>4)&1;n=(T>>4)&3;g=a|(n<<1);p=((b>>8)&15)+((t>>8)&15)+a;x=((z>>8)&(r>>8))&15;R=((j>>8)^((u>>8)&p))&15;w=((c>>8)&15)+((K>>8)&15)+x+R+n;v,q=w&1,(w>>1)&1;return g,(p>>4)|((w>>4)<<1),v,q,(w>>2)&1,((m^((w>>3)&1)^i)^1)&(v|q)&((m^1)|v)&((v^1)|((m^q^s)^1))
def I(*a):*u,v,q,b,c=a;g,w=l(u,12,7);return(g>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&((v^1)|(((w>>1)&1)^q^b^c))
def y(*a):*u,g=a;c,w=l(u,15,63);b=w&1;return(c>>6)|((w>>6)<<1),b,(((w>>3)&1)^1)&(((w>>4)&1)^1)&(((w>>5)&1)^1)&((g&(b^1))^1)
def A(*a):*u,b,c=a;g,w=l(u,21,15);return(g>>4)|((w>>4)<<1),(((w>>1)&1)^1)&(((w>>3)&1)^1)&((b^((w>>2)&1)^c)^1)
def C(*a):*u,m,b,g,k,i,c,j=a;_,w=l(u,25,127);return(((w>>5)&1)|(m^((w>>1)&1)^1^j)|(b^((w&1)^1)^i)|(b^((w>>4)&1)^1^j^i)|(((w>>2)&1)^((w>>4)&1)^((w>>6)&1)^1^c^i)|((g^1)&((((w>>6)&1)^k)^1)))^1
def h(i,p,q,u,w):
 v=i|(p<<64)|(q<<128)|(u<<192)|((w&O)<<256);n=319;b=0
 for j in range(9):
  c=g=0
  while n>=3:a=n//3;m=(1<<a)-1;t=(v&m)^((v>>a)&m);s=t^((v>>(2*a))&m);k=((v&m)&((v>>a)&m))|(t&((v>>(2*a))&m));r=n-3*a;v=s|((v>>(3*a))<<a if r else 0);c|=k<<g;g+=a;n=a+r
  if n==2:k=(v&1)&((v>>1)&1);v=(v&1)^((v>>1)&1);c|=k<<g;g+=1
  b|=(v&1)<<j;v,n=c,g
 return b
def N(j,u,a,k,mb,n,cb,m,c6,Z,W,X,t,f9):fv=1096548480^(Z<<24)^(W<<20);p=~u&M;c=~cb&M;b=(c6+2-fv+mb)&M;sc,wl,m4,n4,p0=E(j,p,a,k,n,c,m,b);R,w7,Y,p1=F(j,p,a,k,n,c,m,b,sc,wl,m4,n4);w,r,v,q,T,p2=G(j,p,a,k,n,c,m,b,R,w7,Y,W,t);s,U,p3=I(j,p,a,k,n,c,m,b,r,v,q,Z,X);g,V,x=y(j,p,a,k,n,c,m,b,s,Y);i,z=A(j,p,a,k,n,c,m,b,g,U,X);K=C(j,p,a,k,n,c,m,b,i,Y,T,V,W,X,t,f9);return p0,p1,p2,p3,x,z,K,int(w>7 or r>7 or s>7 or g>7 or i>7)
def e():
 X=0;V=[0.]*6
 for U in range(8):
  f6,r,f9=(U>>2)&1,(U>>1)&1,U&1
  for bi in range(4):
   Z,b1=bi&1,(bi>>1)&1;n1=n2=n3=W=0
   for w in range(32768):
    sc,wl,m4,a,p0=E(0,0,0,0,0,0,0,w)
    if p0:
     n1+=1;t,w7,j,p1=F(0,0,0,0,0,0,0,w,sc,wl,m4,a)
     if p1:
      n2+=1;n,c,v,q,_,p2=G(0,0,0,0,0,0,0,w,t,w7,j,b1,r);X+=int(n>7 or c>7)
      if p2:
       n3+=1;p,_,p3=I(0,0,0,0,0,0,0,w,c,v,q,Z,f6);X+=int(p>7)
       if p3:W+=1
   d3=a=0
   for x in range(256):
    j,m,Y,u,z,K,R,T=[(x>>b)&1 for b in range(8)]
    if(m|Y)&((j^1)|m)&((m^1)|((j^Y^b1)^1))&((m^1)|(u^Y^Z^f6)):d3+=1;a+=(K^1)&(R^1)&(T^1)&((j&(z^1))^1)
   g=(W/32768.)*(a/d3);s=g/8.
   for k,i in enumerate((n1/32768.,n2/32768.,n3/32768.,W/32768.,g,s)):
    if i>V[k]:V[k]=i
 return tuple(V)+(X,)
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def o(k,n):z=3.090232;p=k/float(n);a=z*z;return min(1.,(p+a/(2.*n)+z*math.sqrt((p*(1.-p)+a/(4.*n))/n))/(1.+a/n))
def d(sb,U,r,Y):
 MM=319;s1=s2=s3=T=sh=td=dh=v=ov=pb=0
 for si in range(r):
  k=H.sha256(sb+b"r42-s7f-h7"+S.pack(">QQ",U,si)).digest();K=310 if(U==0 and si==0)else 1+((U+si)%MM);lv=(1<<K)-1;b=[D(k,i)for i in range(K)]
  for j in range(Y):
   sw=D(k,400+(j>>2));s,g=sw[j&3],sw[(j&3)+4];a3=(g+L)&M;W=X=m3=u=mh=0
   for a in range(K):
    c=b[a];b0,V=a&1,(a>>1)&1;fi=a&7;q,n,f9=(fi>>2)&1,(fi>>1)&1,fi&1;a5,a4=c[1],c[6];mb=a5&a4;mx=a5^a4;p0,p1,p2,p3,x,z,R,Z=N(a3,s,g,c[0],mb,mx,c[3],c[4],c[5],b0,V,q,n,f9);ov+=Z
    if p0:
     W|=1<<a
     if p1:
      X|=1<<a
      if p2:
       m3|=1<<a
       if p3:
        u|=1<<a
        if x&z&R:mh|=1<<a
    sg=(g+c[0])&M;w=(c[5]-s+(mb^(mx&a3))-(c[3]^(c[4]&sg)))&M
    fv=1096548480^(b0<<24)^(V<<20);we=(w-fv)&M;B=lambda t:(we>>t)&1
    ex=int(B(4)==0 and B(7)==0 and(B(5)^B(11))==n and(B(8)|B(9))and((not B(5))or B(8))and((not B(8))or((B(5)^B(9)^V)==0))and B(14)==0 and((not B(8))or((B(13)^B(9)^b0^q)==1))and B(18)==0 and B(19)==0 and B(20)==0 and(not(B(5)and not B(15)))and B(22)==0 and B(24)==0 and(B(12)^B(23)^q)==0 and B(30)==0 and(B(5)^B(26))==(1^f9)and(B(10)^B(25))==(1^q)and(B(10)^B(29))==(1^f9^q)and(B(27)^B(29)^B(31))==(1^n^q)and(B(15)or(B(31)^V)))
    if(p0&p1&p2&p3&x&z&R)!=ex:v+=1
   if U==0 or(U&7)==0:
    p=tuple(h(m&Q,(m>>64)&Q,(m>>128)&Q,(m>>192)&Q,m>>256)for m in(W,X))
    if p!=(f(W),f(X)):pb+=1
    p=p+(f(m3),)
   else:p=(f(W),f(X),f(m3))
   s1+=p[0];s2+=p[1];s3+=p[2];T+=f(u);sh+=f(mh&lv);td+=K
   for i in range(K,MM):dh+=((mh&lv)>>i)&1
 return s1,s2,s3,T,sh,td,dh,v,ov,pb
def main():
 W,X,Y,b,U,V,ad=e();ps=(W,X,Y,b,U,V);q=319.;MD=float(1<<34);u=(2750500000000,1378000000000,261800000000,88100000000,10630000000,1756000000);ac=[p*q*MD for p in ps];aa=[(q*m)/((c-m)**2)for m,c in zip(ac,u)];t=q*MD*(22528./4294967296.);ab=(q*t)/((50200000.-t)**2);k=t*(286343168./4294967296.);w=(q*k)/((8160000.-k)**2);s=q*MD*(18112./4294967296.)*(286343168./4294967296.);Z=(q*s)/((7540000.-s)**2);j=s/4294967296.;v=(q*j)/((512.-j)**2);a=sum(aa)+ab+w+Z+v;ae=J.loads(sys.stdin.read()).get("trials",[]);T=[]
 for tr in ae:
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  if ti==0:r=d(sb,0,4,16);g1,g2,g3,g4,gh,gd,x,i,ov,K=r;z=ov+ad;n=int(all(p<=o(g,max(gd,1))for p,g in zip((W,X,Y,b),(g1,g2,g3,g4)))and(22528./4294967296.)<=o(gh,max(gd,1)));R={"p_s1":W,"p_s2":X,"p_s3":Y,"p_s4a":b,"p_s4b":round(U,8),"p_s4c":round(V,8),"s04_mis":i,"cs_ovf":z,"pop_bad":K,"pooled_draws":gd,"model_le_ucb999":n,"dummy_slot_hits":x,"cheb_sum":round(a,10),"h7_overflow_ok":int((W,X,Y,b)==(0.5,0.25,3/64,1/64)and i==0 and z==0 and K==0 and x==0 and n and a<=8e-5)}
  else:r=d(sb,ti,1,1);R={"draws":r[5],"s1_hits":r[0],"s4a_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7]}
  T.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":R})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":T},separators=(",",":"))+"\n")
if __name__=="__main__":main()
