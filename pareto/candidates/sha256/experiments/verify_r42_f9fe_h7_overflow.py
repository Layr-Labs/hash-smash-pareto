import hashlib as H,json as J,math,struct as S,sys;M=4294967295;Q=(1<<64)-1;T=Q>>1;O=int((2**0.5%1)*(1<<32))
def f(x):
 c=0
 while x:x&=x-1;c+=1
 return c
def h(u,s,m):j,q,a,k,p,c,n,b,g=u;i=((a>>s)&m)+((k>>s)&m)+(g&1);return i,((b>>s)&m)+((q>>s)&m)+(((p>>s)&(j>>s))&m)+(((c>>s)^((n>>s)&i))&m)+(g>>1)
def I(s,n,a,g,t,c,i,b):q=(a&15)+(g&15);p=(q>>4)&1;v=((a>>4)^(g>>4)^p)&1;k=t&s;j=(k>>4)&1;u=(c^(i&q))&15;m=((c>>4)^((i>>4)&v))&1;r=(b&15)+(n&15)+(k&15)+u;return p,r,j,m,(((b>>4)^(n>>4)^j^m^(r>>4))&1)^1
def L(i,r,a,j,p,c,k,b,t,u,m,q):g=((a>>4)&15)+((j>>4)&15)+t;n=m|((((p>>5)&(i>>5))&7)<<1);s=q|((((c>>5)^((k>>5)&(g>>1)))&7)<<1);w=((b>>4)&15)+((r>>4)&15)+n+s+((u>>4)&3);return((g>>4)&1)|(((w>>4)&3)<<1),(w>>1)&1,((w>>3)&1)^1
def o(*a):*u,b,c=a;i,w=h(u,8,3);v,q=w&1,(w>>1)&1;g=(b^q^c)^1;return(i>>2)|((w>>2)<<1),v,q,((b^1)|v)&(q^(v&(q^g)))
def y(*a):*u,g,b=a;c,w=h(u,10,3);return(c>>2)|((w>>2)<<1),w&1,(g^((w>>1)&1)^b)^1
def N(*a):*u,v,q,b,c=a;g,w=h(u,12,7);return(g>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&((v^1)|(((w>>1)&1)^q^b^c))
def C(*a):*u,g=a;c,w=h(u,15,15);b=w&1;return(c>>4)|((w>>4)<<1),b,(((w>>3)&1)^1)&((g&(b^1))^1)
def E(*u):a,w=h(u,19,3);return(a>>2)|((w>>2)<<1),int((w&3)==0)
def F(*a):*u,b,c=a;g,w=h(u,21,15);return(g>>4)|((w>>4)<<1),(((w>>1)&1)^1)&(((w>>3)&1)^1)&((b^((w>>2)&1)^c)^1)
def G(*a):*u,m,b,g,k,i,c,j=a;_,w=h(u,25,127);return(((w>>5)&1)|(m^((w>>1)&1)^1^j)|(b^((w&1)^1)^i)|(b^((w>>4)&1)^1^j^i)|(((w>>2)&1)^((w>>4)&1)^((w>>6)&1)^1^c^i)|((g^1)&((((w>>6)&1)^k)^1)))^1
def l(i,p,q,u,w):
 v=i|(p<<64)|(q<<128)|(u<<192)|((w&T)<<256);n=319;b=0
 for j in range(9):
  c=g=0
  while n>=3:a=n//3;m=(1<<a)-1;t=(v&m)^((v>>a)&m);s=t^((v>>(2*a))&m);k=((v&m)&((v>>a)&m))|(t&((v>>(2*a))&m));r=n-3*a;v=s|((v>>(3*a))<<a if r else 0);c|=k<<g;g+=a;n=a+r
  if n==2:k=(v&1)&((v>>1)&1);v=(v&1)^((v>>1)&1);c|=k<<g;g+=1
  b|=(v&1)<<j;v,n=c,g
 return b
def R(g,K,a,i,mb,k,cb,j,c6,b0,b1,f6,x,f9):fv=1096548480^(b0<<24)^(b1<<20);m=~K&M;c=~cb&M;b=(c6+2-fv+mb)&M;sc,wl,m4,n4,p0=I(g,m,a,i,k,c,j,b);u,z,p1=L(g,m,a,i,k,c,j,b,sc,wl,m4,n4);n,v,q,U=o(g,m,a,i,k,c,j,b,u,z,b1);p,aa,V=y(g,m,a,i,k,c,j,b,n,z,x);w,ab,p3=N(g,m,a,i,k,c,j,b,p,v,q,b0,f6);r,ac,W=C(g,m,a,i,k,c,j,b,w,z);s,X=E(g,m,a,i,k,c,j,b,r);t,Y=F(g,m,a,i,k,c,j,b,s,ab,f6);Z=G(g,m,a,i,k,c,j,b,t,z,aa,ac,b1,f6,x,f9);return p0,p1,U,V,p3,W,X,Y,Z,int(max(u,n,p,w,r,s,t)>7)
def e():
 z=0;mx=[0.]*8
 for fi in range(8):
  f6,V,f9=(fi>>2)&1,(fi>>1)&1,fi&1
  for bi in range(4):
   b0,b1=bi&1,(bi>>1)&1;n1=n=p=n3=r=0
   for w in range(32768):
    sc,wl,m4,a,p0=I(0,0,0,0,0,0,0,w)
    if p0:
     n1+=1;m,j,p1=L(0,0,0,0,0,0,0,w,sc,wl,m4,a);z+=m>7
     if p1:
      n+=1;c,v,q,W=o(0,0,0,0,0,0,0,w,m,j,b1);z+=c>7
      if W:
       p+=1;g,_,X=y(0,0,0,0,0,0,0,w,c,j,V);z+=g>7
       if X:
        n3+=1;U,_,p3=N(0,0,0,0,0,0,0,w,g,v,q,b0,f6);z+=U>7
        if p3:r+=1
   d3=s=a=0
   for x in range(256):
    j,K,w9,aa,ab,ac,ad,ae=[(x>>b)&1 for b in range(8)]
    if(K|w9)&((j^1)|K)&((K^1)|((j^w9^b1)^1))&((K^1)|(aa^w9^b0^f6)):d3+=1;q1=(ac^1)&((j&(ab^1))^1);s+=q1;a+=q1&(ad^1)&(ae^1)
   i=r/32768.;Y=i*(s/d3);t=i*(a/d3);Z=t/8.
   for k,u in enumerate((n1/32768.,n/32768.,p/32768.,n3/32768.,i,Y,t,Z)):
    if u>mx[k]:mx[k]=u
 return tuple(mx)+(z,)
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def A(k,n):z=3.090232;p=k/float(n);a=z*z;return min(1.,(p+a/(2.*n)+z*math.sqrt((p*(1.-p)+a/(4.*n))/n))/(1.+a/n))
def d(sb,ti,r,ae):
 MM=319;s1=aa=ab=s3=ac=ad=sh=td=dh=z=ov=pb=0
 for si in range(r):
  k=H.sha256(sb+b"r42-s7f-h7"+S.pack(">QQ",ti,si)).digest();K=310 if(ti==0 and si==0)else 1+((ti+si)%MM);lv=(1<<K)-1;g=[D(k,i)for i in range(K)]
  for j in range(ae):
   sw=D(k,400+(j>>2));s,n=sw[j&3],sw[(j&3)+4];a3=(n+O)&M;m1=b=u=m3=v=x=mh=0
   for a in range(K):
    c=g[a];b0,b1=a&1,(a>>1)&1;fi=a&7;q,p,f9=(fi>>2)&1,(fi>>1)&1,fi&1;a5,a4=c[1],c[6];mb=a5&a4;mx=a5^a4;p0,p1,U,V,p3,W,X,Y,Z,af=R(a3,s,n,c[0],mb,mx,c[3],c[4],c[5],b0,b1,q,p,f9);ov+=af
    if p0:
     m1|=1<<a
     if p1:
      b|=1<<a
      if U:
       u|=1<<a
       if V:
        m3|=1<<a
        if p3:
         v|=1<<a
         if W:
          x|=1<<a
          if X&Y&Z:mh|=1<<a
    sg=(n+c[0])&M;w=(c[5]-s+(mb^(mx&a3))-(c[3]^(c[4]&sg)))&M
    fv=1096548480^(b0<<24)^(b1<<20);we=(w-fv)&M;B=lambda t:(we>>t)&1
    ex=int(B(4)==0 and B(7)==0 and(B(5)^B(11))==p and(B(8)|B(9))and((not B(5))or B(8))and((not B(8))or((B(5)^B(9)^b1)==0))and B(14)==0 and((not B(8))or((B(13)^B(9)^b0^q)==1))and B(18)==0 and B(19)==0 and B(20)==0 and(not(B(5)and not B(15)))and B(22)==0 and B(24)==0 and(B(12)^B(23)^q)==0 and B(30)==0 and(B(5)^B(26))==(1^f9)and(B(10)^B(25))==(1^q)and(B(10)^B(29))==(1^f9^q)and(B(27)^B(29)^B(31))==(1^p^q)and(B(15)or(B(31)^b1)))
    if(p0&p1&U&V&p3&W&X&Y&Z)!=ex:z+=1
   if ti==0 or(ti&7)==0:
    cs=tuple(l(m&Q,(m>>64)&Q,(m>>128)&Q,(m>>192)&Q,m>>256)for m in(m1,b))
    if cs!=(f(m1),f(b)):pb+=1
   else:cs=(f(m1),f(b))
   s1+=cs[0];aa+=cs[1];ab+=f(u);s3+=f(m3);ac+=f(v);ad+=f(x);sh+=f(mh&lv);td+=K
   for i in range(K,MM):dh+=((mh&lv)>>i)&1
 return s1,aa,ab,s3,ac,ad,sh,td,dh,z,ov,pb
def main():
 p1,b,i,p3,j,k,Z,aa,aj=e();ps=(p1,b,i,p3,j,k,Z,aa);u=319.;MD=float(1<<34);x=(2750500000000,1378000000000,524000000000,261800000000,88100000000,40500000000,10630000000,1756000000);ai=[p*u*MD for p in ps];ac=[(u*m)/((c-m)**2)for m,c in zip(ai,x)];w=u*MD*(22528./4294967296.);ad=(u*w)/((50500000.-w)**2);s=w*(286343168./4294967296.);K=(u*s)/((8200000.-s)**2);v=u*MD*(18112./4294967296.)*(286343168./4294967296.);ab=(u*v)/((7580000.-v)**2);q=v/4294967296.;z=(u*q)/((512.-q)**2);a=sum(ac)+ad+K+ab+z;ak=J.loads(sys.stdin.read()).get("trials",[]);Y=[]
 for tr in ak:
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  if ti==0:r=d(sb,0,4,16);g1,ae,af,g3,ag,ah,gh,gd,U,n,ov,W=r;V=ov+aj;t=int(all(p<=A(g,max(gd,1))for p,g in zip((p1,b,i,p3,j,k),(g1,ae,af,g3,ag,ah)))and(22528./4294967296.)<=A(gh,max(gd,1)));X={"p_s1":p1,"p_s2a":b,"p_s2b":i,"p_s3":p3,"p_s4a1":j,"p_s4a2":k,"p_s4b":round(Z,8),"p_s4c":round(aa,8),"s04_mis":n,"cs_ovf":V,"pop_bad":W,"pooled_draws":gd,"model_le_ucb999":t,"dummy_slot_hits":U,"cheb_sum":round(a,10),"h7_overflow_ok":int((p1,b,i,p3,j,k)==(0.5,0.25,3/32,3/64,1/64,7/1024)and n==0 and V==0 and W==0 and U==0 and t and a<=8e-5)}
  else:r=d(sb,ti,1,1);X={"draws":r[7],"s1_hits":r[0],"s4a1_hits":r[4],"hits":r[6],"dummy_slot_hits":r[8],"s04_mis":r[9]}
  Y.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":X})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":Y},separators=(",",":"))+"\n")
if __name__=="__main__":main()
