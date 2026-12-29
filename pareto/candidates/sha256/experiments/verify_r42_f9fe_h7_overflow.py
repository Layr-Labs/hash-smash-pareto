import hashlib as H,json as J,math,struct as S,sys;M=4294967295;Q=(1<<64)-1;U=Q>>1;R=int((2**0.5%1)*(1<<32))
def h(x):
 c=0
 while x:x&=x-1;c+=1
 return c
def y(u,s,m):j,q,a,k,p,c,n,b,g=u;i=((a>>s)&m)+((k>>s)&m)+(g&1);return i,((b>>s)&m)+((q>>s)&m)+(((p>>s)&(j>>s))&m)+(((c>>s)^((n>>s)&i))&m)+(g>>1)
def I(t,p,a,i,v,c,j,b):r=(a&15)+(i&15);q=(r>>4)&1;x=((a>>4)^(i>>4)^q)&1;m=(v&t)&31;k=m>>4;w=(c^(j&r))&15;n=((c>>4)^((j>>4)&x))&1;s=(b&15)+(p&15)+(m&15)+w;g=(s>>4)&1;u=(s>>5)&1;return q,g,u,k,n,(((b>>4)^(p>>4)^k^n^g)&1)^1
def L(i,t,a,m,r,c,n,b,v,j,k,p,s):g=((a>>4)&15)+((m>>4)&15)+v;q=p|((((r>>5)&(i>>5))&7)<<1);u=s|((((c>>5)^((n>>5)&(g>>1)))&7)<<1);w=((b>>4)&15)+((t>>4)&15)+q+u+j+(k<<1);return(g>>4)|((w>>4)<<1),(w>>1)&1,((w>>3)&1)^1
def N(*a):*u,c,g,b=a;i,w=y(u,8,15);v,q=w&1,(w>>1)&1;return(i>>4)|((w>>4)<<1),v,q,(w>>2)&1,((c^((w>>3)&1)^b)^1)&(v|q)&((c^1)|v)&((v^1)|((c^q^g)^1))
def O(*a):*u,v,q,b,c=a;g,w=y(u,12,7);return(g>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&((v^1)|(((w>>1)&1)^q^b^c))
def E(*a):*u,g=a;c,w=y(u,15,63);b=w&1;return(c>>6)|((w>>6)<<1),b,(((w>>3)&1)^1)&(((w>>4)&1)^1)&(((w>>5)&1)^1)&((g&(b^1))^1)
def F(*a):*u,b,c=a;g,w=y(u,21,15);return(g>>4)|((w>>4)<<1),(((w>>1)&1)^1)&(((w>>3)&1)^1)&((b^((w>>2)&1)^c)^1)
def G(*a):*u,m,b,g,k,i,c,j=a;_,w=y(u,25,127);return(((w>>5)&1)|(m^((w>>1)&1)^1^j)|(b^((w&1)^1)^i)|(b^((w>>4)&1)^1^j^i)|(((w>>2)&1)^((w>>4)&1)^((w>>6)&1)^1^c^i)|((g^1)&((((w>>6)&1)^k)^1)))^1
def f(a,b,c):t=a^b;return t^c,(a&b)|(t&c)
def o(a,b):return a^b,a&b
def l(w,j,n):
 c=[];p=0
 for a,m in j:s,k=f(w&m,(w>>a)&m,(w>>(2*a))&m);w=s|((w>>(3*a))<<a if n>3*a else 0);c.append((k,p));p+=a;n=a+(n-3*a)
 b,k=o(w&1,(w>>1)&1);c.append((k,p));g=0
 for k,i in c:g|=k<<i
 return b&1,g
def A(W,X,Y,n):n&=U;a,b=f(W,X,Y);m,g=o(a&U,n);m|=((a>>63)&1)<<63;p,c=l(m,((21,2097151),(7,127),(2,3),(1,1)),64);i,k=f(b&M,g&M,c);j,z=o((b>>32)&2147483647,g>>32);a=i|(j<<32)|((b>>63)<<63);q,c=l(a,((21,2097151),(7,127),(2,3),(1,1)),64);i,K=f(k&2147483647,z,c&2147483647);j,V=o(k>>31,c>>31);a=i|(j<<31);b=K|(V<<31);r,c=l(a,((10,1023),(4,15),(1,1)),32);a,g=f(b&65535,b>>16,c);s,c=l(a,((5,31),(2,3)),16);a,b=f(g&255,g>>8,c);t,c=l(a,((2,3),(1,1)),8);a,g=f(b&15,b>>4,c);u,c=l(a,((1,1),),4);a,b=f(g&3,g>>2,c);v,x=o(a&1,(a>>1)&1);w=(b&1)^((b>>1)&1)^x;return p|(q<<1)|(r<<2)|(s<<3)|(t<<4)|(u<<5)|(v<<6)|(w<<7)
def T(j,w,a,k,mb,n,cb,m,c6,b0,Y,Z,u,f9):fv=1096548480^(b0<<24)^(Y<<20);p=~w&M;c=~cb&M;b=(c6+2-fv+mb)&M;sc,c0,c1,m4,n4,p0=I(j,p,a,k,n,c,m,b);r,w5,p1=L(j,p,a,k,n,c,m,b,sc,c0,c1,m4,n4);s,v,q,V,p2=N(j,p,a,k,n,c,m,b,r,w5,Y,u);t,W,p3=O(j,p,a,k,n,c,m,b,s,v,q,b0,Z);g,X,x=E(j,p,a,k,n,c,m,b,t,w5);i,z=F(j,p,a,k,n,c,m,b,g,W,Z);K=G(j,p,a,k,n,c,m,b,i,w5,V,X,Y,Z,u,f9);return p0,p1,p2,p3,x,z,K,int(r>7 or s>7 or t>7 or g>7 or i>7)
def e():
 n=0;Y=[0.]*6
 for X in range(8):
  f6,s,f9=(X>>2)&1,(X>>1)&1,X&1
  for bi in range(4):
   b0,b1=bi&1,(bi>>1)&1;n1=n2=n3=Z=0
   for w in range(32768):
    sc,c0,c1,m4,a,p0=I(0,0,0,0,0,0,0,w)
    if p0:
     n1+=1;c,m,p1=L(0,0,0,0,0,0,0,w,sc,c0,c1,m4,a);n+=int(c>7)
     if p1:
      n2+=1;g,v,q,_,p2=N(0,0,0,0,0,0,0,w,c,m,b1,s);n+=int(g>7)
      if p2:
       n3+=1;r,_,p3=O(0,0,0,0,0,0,0,w,g,v,q,b0,f6);n+=int(r>7)
       if p3:Z+=1
   d3=a=0
   for x in range(256):
    m,p,w9,u,z,K,V,W=[(x>>b)&1 for b in range(8)]
    if(p|w9)&((m^1)|p)&((p^1)|((m^w9^b1)^1))&((p^1)|(u^w9^b0^f6)):d3+=1;a+=(K^1)&(V^1)&(W^1)&((m&(z^1))^1)
   i=(Z/32768.)*(a/d3);t=i/8.
   for k,j in enumerate((n1/32768.,n2/32768.,n3/32768.,Z/32768.,i,t)):
    if j>Y[k]:Y[k]=j
 return tuple(Y)+(n,)
D=lambda k,i:S.unpack("<8I",H.sha256(k+S.pack("<I",i)).digest())
def C(k,n):z=3.090232;p=k/float(n);a=z*z;return min(1.,(p+a/(2.*n)+z*math.sqrt((p*(1.-p)+a/(4.*n))/n))/(1.+a/n))
def d(sb,X,r,aa):
 MM=255;s1=s2=s3=W=sh=td=dh=v=ov=pb=0
 for si in range(r):
  k=H.sha256(sb+b"r42-s7f-h7"+S.pack(">QQ",X,si)).digest();K=248 if(X==0 and si==0)else 1+((X+si)%MM);lv=(1<<K)-1;b=[D(k,i)for i in range(K)]
  for j in range(aa):
   sw=D(k,300+(j>>2));s,g=sw[j&3],sw[(j&3)+4];a3=(g+R)&M;Z=m2=m3=u=mh=0
   for a in range(K):
    c=b[a];b0,Y=a&1,(a>>1)&1;fi=a&7;q,n,f9=(fi>>2)&1,(fi>>1)&1,fi&1;a5,a4=c[1],c[6];mb=a5&a4;mx=a5^a4;p0,p1,p2,p3,x,z,V,ab=T(a3,s,g,c[0],mb,mx,c[3],c[4],c[5],b0,Y,q,n,f9);ov+=ab
    if p0:
     Z|=1<<a
     if p1:
      m2|=1<<a
      if p2:
       m3|=1<<a
       if p3:
        u|=1<<a
        if x&z&V:mh|=1<<a
    sg=(g+c[0])&M;w=(c[5]-s+(mb^(mx&a3))-(c[3]^(c[4]&sg)))&M
    fv=1096548480^(b0<<24)^(Y<<20);we=(w-fv)&M;B=lambda t:(we>>t)&1
    ex=int(B(4)==0 and B(7)==0 and(B(5)^B(11))==n and(B(8)|B(9))and((not B(5))or B(8))and((not B(8))or((B(5)^B(9)^Y)==0))and B(14)==0 and((not B(8))or((B(13)^B(9)^b0^q)==1))and B(18)==0 and B(19)==0 and B(20)==0 and(not(B(5)and not B(15)))and B(22)==0 and B(24)==0 and(B(12)^B(23)^q)==0 and B(30)==0 and(B(5)^B(26))==(1^f9)and(B(10)^B(25))==(1^q)and(B(10)^B(29))==(1^f9^q)and(B(27)^B(29)^B(31))==(1^n^q)and(B(15)or(B(31)^Y)))
    if(p0&p1&p2&p3&x&z&V)!=ex:v+=1
   if X==0 or(X&7)==0:
    p=tuple(A(m&Q,(m>>64)&Q,(m>>128)&Q,m>>192)for m in(Z,m2))
    if p!=(h(Z),h(m2)):pb+=1
    p=p+(h(m3),)
   else:p=(h(Z),h(m2),h(m3))
   s1+=p[0];s2+=p[1];s3+=p[2];W+=h(u);sh+=h(mh&lv);td+=K
   for i in range(K,MM):dh+=((mh&lv)>>i)&1
 return s1,s2,s3,W,sh,td,dh,v,ov,pb
def main():
 Z,p2,p3,b,X,Y,ae=e();ps=(Z,p2,p3,b,X,Y);q=255.;MD=float(1<<34);u=(2198545086783,1101341929071,209188272151,70369342340,8482773388,1400439558);ad=[p*q*MD for p in ps];ab=[(q*m)/((c-m)**2)for m,c in zip(ad,u)];t=q*MD*(22528./4294967296.);ac=(q*t)/((40000000.-t)**2);k=t*(286343168./4294967296.);w=(q*k)/((6500000.-k)**2);s=q*MD*(18112./4294967296.)*(286343168./4294967296.);aa=(q*s)/((6000000.-s)**2);j=s/4294967296.;v=(q*j)/((512.-j)**2);a=sum(ab)+ac+w+aa+v;af=J.loads(sys.stdin.read()).get("trials",[]);W=[]
 for tr in af:
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  if ti==0:r=d(sb,0,4,16);g1,g2,g3,g4,gh,gd,x,i,ov,K=r;z=ov+ae;n=int(all(p<=C(g,max(gd,1))for p,g in zip((Z,p2,p3,b),(g1,g2,g3,g4)))and(22528./4294967296.)<=C(gh,max(gd,1)));V={"p_s1":Z,"p_s2":p2,"p_s3":p3,"p_s4a":b,"p_s4b":round(X,8),"p_s4c":round(Y,8),"s04_mis":i,"cs_ovf":z,"pop_bad":K,"pooled_draws":gd,"model_le_ucb999":n,"dummy_slot_hits":x,"cheb_sum":round(a,10),"h7_overflow_ok":int((Z,p2,p3,b)==(0.5,0.25,3/64,1/64)and i==0 and z==0 and K==0 and x==0 and n and a<=8e-5)}
  else:r=d(sb,ti,1,1);V={"draws":r[5],"s1_hits":r[0],"s4a_hits":r[3],"hits":r[4],"dummy_slot_hits":r[6],"s04_mis":r[7]}
  W.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":V})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":W},separators=(",",":"))+"\n")
if __name__=="__main__":main()
