import hashlib as H,json as J,struct as S,sys;M=4294967295;Q=(1<<64)-1;G=[0];Z=1<<63;RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424);RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4);TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5);_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);ae=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
def aa(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
Y=lambda x,n:(x>>n|x<<32-n)&M
l=lambda x:Y(x,7)^Y(x,18)^x>>3;E=lambda x:Y(x,17)^Y(x,19)^x>>10
S0=lambda x:Y(x,2)^Y(x,13)^Y(x,22);S1=lambda x:Y(x,6)^Y(x,11)^Y(x,25)
def ts(k,f,b=0):
 s=[*k,*f,31]+[0]*11+[Z,0,0,0,0];d=[];a=X6 if b else int.__xor__;e=A6 if b else int.__and__
 for r in range(2 if b else 12):
  G[0]=0;C=[a(s[0],s[5])^s[20],a(s[1],s[6]),a(s[2],s[7]),s[3]^s[8],s[4]]if r==0 else[a(a(a(a(s[x],s[x+5]),s[x+10]),s[x+15]),s[x+20])for x in range(5)];D=[a(C[(x+4)%5],rl(C[(x+1)%5],1))for x in range(5)];B=[0]*25
  for i in range(25):B[PI[i]]=rl(a(s[i],D[i%5])if(r>0 or i<8)else s[i]^D[i%5],RH[i])
  for y in range(0,25,5):
   for x in range(5):s[y+x]=a(B[y+x],e(~B[y+(x+1)%5]&Q,B[y+(x+2)%5]))
  s[0]^=RC[r];d.append(G[0])
 return d if b else s[:21]
class DG:
 def __init__(s):s.o=[];s.c={}
 def C(s,v):return("C",1 if v else 0)
 def I(s,n):return("I",n)
 def N(s,x):return s.C(1-x[1])if x[0]=="C" else(x[1]if x[0]=="N" else("N",x))
 def g(s,d,a,b):
  if a[0]=="C" and b[0]=="C":return s.C(a[1]&b[1]if d=="A" else a[1]|b[1]if d=="O" else a[1]^b[1])
  if d=="A":
   if(a[0]=="C" and not a[1])or(b[0]=="C" and not b[1]):return s.C(0)
   if a[0]=="C":return b
   if b[0]=="C":return a
  elif d=="O":
   if(a[0]=="C" and a[1])or(b[0]=="C" and b[1]):return s.C(1)
   if a[0]=="C":return b
   if b[0]=="C":return a
  else:
   if a[0]=="C":return b if not a[1]else s.N(b)
   if b[0]=="C":return a if not b[1]else s.N(a)
  k=(d,a,b)
  if k in s.c:return s.c[k]
  s.o.append((d,a,b));n=("G",len(s.o)-1);s.c[k]=n;return n
 def A(s,a,b):return s.g("A",a,b)
 def O(s,a,b):return s.g("O",a,b)
 def X(s,a,b):return s.g("X",a,b)
def U(d,b,h,a=None,f=True):
 c=a;s=[]
 for i,(x,y)in enumerate(zip(b,h)):
  if c is None:s.append(d.X(x,y));c=d.A(x,y)if(f or i+1<len(b))else None
  else:e=d.X(x,y);s.append(d.X(e,c));c=d.O(d.A(x,y),d.A(e,c))if(f or i+1<len(b))else None
 return s,c
def ac(d,b,e,f):
 s=[];c=[]
 for x,y,z in zip(b,e,f):a=d.X(x,y);s.append(d.X(a,z));c.append(d.O(d.A(x,y),d.A(a,z)))
 return s,c
def W(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in "anfgxcyp")
def F(k,tf,w0=0):
 d=DG();a=[d.I(f"d{j}")for j in range(14 if w0 else 16)]
 def fa(x,y,z):D=d.X(x,y);return d.X(D,z),d.O(d.A(x,y),d.A(D,z))
 c=d.O(d.A(a[0],a[1]),d.A(a[2],a[3]));c3=d.O(a[12],a[13])if w0 else d.O(d.A(a[12],a[13]),d.A(a[14],a[15]));c0,c1=fa(d.O(d.A(a[4],a[5]),d.A(a[6],a[7])),d.O(d.A(a[8],a[9]),d.A(a[10],a[11])),c3);a3,nb,m,cg,mx,r,cx,n=W(d,k);t=[]
 for i in range(k):
  if i+1<k:v,c=fa(m[i],cg[i],c);t.append(v)
  else:t.append(d.X(d.X(m[i],cg[i]),c))
 mj=[d.A(mx[i],a3[i])for i in range(k)];e=[d.X(r[i],d.A(cx[i],t[i]))for i in range(k)];b=[];p=[None]*(k+1);w=[];h=[None]*(k+2);f=[None]*(k+2)
 for i in range(k):
  if i+1<k:v,p[i+1]=fa(n[i],nb[i],mj[i]);b.append(v)
  else:b.append(d.X(d.X(n[i],nb[i]),mj[i]))
 for i in range(k):
  if i==0:q,h[1]=fa(b[0],e[0],c0);w.append(q)
  elif i==1:
   if i+1<k:q,h[2]=fa(b[1],e[1],p[1]);s,f[2]=fa(q,c1,h[1]);w.append(s)
   else:w.append(d.X(d.X(d.X(d.X(b[1],e[1]),p[1]),c1),h[1]))
  elif i+1<k:q,h[i+1]=fa(b[i],e[i],p[i]);s,f[i+1]=fa(q,h[i],f[i]);w.append(s)
  else:w.append(d.X(d.X(d.X(d.X(b[i],e[i]),p[i]),h[i]),f[i]))
 tf(d,w);return len(d.o)
def u(f,h,j):
 d=DG();a=[d.I(f"a{i}")for i in range(f)];v=[d.I(f"v{i}")for i in range(h)]if h else[];c=None if h else d.C(1);b=[]
 for i in range(f):
  if i<h:
   if c is None:b.append(d.X(a[i],v[i]));c=d.A(a[i],v[i])
   else:k=d.X(a[i],v[i]);b.append(d.X(k,c));c=d.O(d.A(a[i],v[i]),d.A(k,c))
  else:b.append(d.X(a[i],c));c=d.A(a[i],c)if i+1<f else None
 m=d.C(0);e=d.C(1)
 for i in range(f-1,-1,-1):
  if(j>>i)&1:e=d.A(e,b[i])
  else:m=d.O(m,d.A(e,b[i]));e=d.A(e,d.N(b[i]))
 return len(d.o)
def V(b):
 d=DG();x=[d.I(f"x{i}")for i in range(32)];y=[d.I(f"y{i}")if(b>>i)&1 else None for i in range(32)];c=None
 for i in range(32):
  if y[i]is None:
   if c is not None:d.X(x[i],c);c=d.A(x[i],c)if i<31 else None
  elif c is None:d.X(x[i],y[i]);c=d.A(x[i],y[i])if i<31 else None
  elif i==31:d.X(d.X(x[i],y[i]),c)
  else:a=d.X(x[i],y[i]);d.X(a,c);c=d.O(d.A(x[i],y[i]),d.A(a,c))
 return len(d.o)
def T(y):
 a=y;b=0;d=1070101>>1
 for _ in range(31):
  if d&1:b^=a
  d>>=1;a=l(a)
 return b^a
def L(an,w4,w2,j):
 j&=65535;w=[0]*16;w[14]=an;w[13]=-l(w[14])&M;w[12]=-l(w[13])&M;w[4]=w4;w[3]=-(w[12]+l(w[4]))&M;w[2]=w2;w[11]=-(l(w[3])+w[2])&M;w[10]=-l(w[11])&M;w[1]=-(w[10]+l(w[2]))&M;w[9]=-l(w[10])&M;w[8]=-l(w[9])&M;w[0]=-(E(w[14])+w[9]+l(w[1]))&M;w[7]=-l(w[8])&M;w[5]=T(-(w[13]+w[4])&M);w[6]=T(-(w[14]+w[5])&M);wb=-(l(w[7])+w[6])&M;w[15]=(wb+j)&M;ws=list(w)
 for i in range(16,42):ws.append((E(ws[i-2])+ws[i-7]+l(ws[i-15])+ws[i-16])&M)
 st=IV
 for r in range(42):a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+ae[r]+ws[r])&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;st=((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
 k=E(w[15]);m=E(k);n=E(m);ah=j;p=E(n);q=(E(ah)+k)&M;s=E(p);t=(E(q)+m)&M;v=(E(s)+l(w[12])+w[11])&M;x=(E(t)+n)&M;y=(E(v)+j)&M;z=(E(x)+p+l(w[15])+w[14])&M;D=(E(y)+q+w[15])&M;ab=(E(z)+s+l(k))&M;af=(E(D)+t+k)&M;ag=(E(ab)+v+l(m))&M;ai=(E(af)+x+m)&M;aj=(E(ag)+y+l(n))&M;ak=(E(ai)+z+n+l(j))&M;al=(E(aj)+D+l(p)+j)&M;am=(E(ak)+ab+l(q)+p)&M;ao=(E(al)+af+l(s)+q)&M;ap=(E(am)+ag+l(t)+s)&M;mw=(0,k,0,m,0,n,ah,p,q,s,t,v,x,y,z,D,ab,af,ag,ai,aj,ak,al,am,ao,ap);return int(tuple(ws[16:42])==mw and len(st)==8)
def ad(x):
 a=x&(-x&Q);r=0
 for m,b in((0xffffffff00000000,32),(0xffff0000ffff0000,16),(0xff00ff00ff00ff00,8),(0xf0f0f0f0f0f0f0f0,4),(0xcccccccccccccccc,2),(0xaaaaaaaaaaaaaaaa,1)):
  if a&m:r|=b
 return r
def K():
 d=DG();a3,nb,h,cg,mx,ai,cx,f=W(d,5)
 fc=lambda a,b,c:d.X(a,d.A(d.X(a,b),d.X(a,c)))
 af,ak=U(d,h[:4],cg[:4],None,True);aK=d.X(d.X(h[4],cg[4]),ak);mj=[d.A(mx[i],a3[i])for i in range(5)];nc=[d.X(ai[i],d.A(cx[i],af[i]if i<4 else aK))for i in range(5)];ab,j=U(d,f[:4],nb[:4],None,True);s3=[None]*4;c3=[None]*5;c3[1]=fc(ab[0],mj[0],nc[0])
 for i in range(1,4):t=d.X(ab[i],mj[i]);s3[i]=d.X(t,nc[i]);c3[i+1]=d.O(d.A(ab[i],mj[i]),d.A(t,nc[i]))
 cr=fc(s3[3],c3[3],fc(s3[2],c3[2],d.A(s3[1],c3[1])));t=d.X(j,c3[4]);aC=d.X(t,cr);d.A(d.I("lv"),d.N(d.X(d.X(d.X(d.X(f[4],nb[4]),mj[4]),nc[4]),aC)));aF=len(d.o);d=DG();a3,nb,h,cg,mx,ai,cx,f=W(d,3);ak,aA,j,tc,cr,p1,p2,aB,aJ,m4,n4,az,aE=[d.I(x)for x in("sc","ab","cab","tc","cr","p1","p2","c4","n4b","m4","n4","a4","g4")];av=d.X(j,d.A(tc,d.X(j,cr)));D,_=U(d,h,cg,d.O(d.A(az,aE),d.A(aA,ak)),False);mj=[d.A(mx[i],a3[i])for i in range(3)];nc=[d.X(ai[i],d.A(cx[i],D[i]))for i in range(3)];m=d.A(aB,aJ);g2=d.A(m4,n4);z4=d.O(p1,p2);u4=d.O(m,z4);v4=d.O(g2,d.A(m,z4));aj,au=ac(d,f[:2],mj[:2],nc[:2]);aj.append(d.X(d.X(f[2],mj[2]),nc[2]));e,aw=ac(d,nb[:2],aj[:2],[u4,au[0]]);e.append(d.X(d.X(nb[2],aj[2]),au[1]));t5=d.X(e[0],v4);d.X(t5,av);aM=d.O(d.A(e[0],v4),d.A(t5,av));aN=d.X(e[1],d.A(d.X(e[1],aw[0]),d.X(e[1],aM)));w7=d.X(d.X(e[2],aw[1]),aN);d.A(d.I("so2a"),d.N(w7));aG=len(d.o)
 def t2a(d,w):w5,v,q,b1=d.I("5"),w[0],w[1],d.I("b1");nt=d.N(d.X(d.X(w5,q),b1));d.A(d.I("so2b"),d.A(d.O(d.N(w5),v),d.X(q,d.A(v,d.X(q,nt)))))
 an=F(2,t2a,1);ao=F(2,lambda d,w:d.A(d.I("so3"),d.N(d.X(d.X(d.I("5"),w[1]),d.I("f11")))));aH=F(3,lambda d,w:d.A(d.I("so4a1"),d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(d.X(w[1],d.I("q")),d.I("b0")),d.I("f6"))))));y=F(4,lambda d,w:d.A(d.I("so4a2"),d.A(d.N(w[3]),d.N(d.A(d.I("5"),d.N(w[0]))))),1);z=F(2,lambda d,w:d.A(d.I("so4b"),d.A(d.N(w[0]),d.N(w[1]))),1);ap=F(4,lambda d,w:d.A(d.I("so4c"),d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.X(d.I("2"),w[2]),d.I("f6"))))),1)
 def t4c(d,w):w5,ax,aL,b1,f6,aD,f9=[d.I(x)for x in("5","0","f","b1","f6","f11","f9")];at,ag=d.X(f9,f6),d.X(aD,f6);b=d.O(d.O(d.O(w[5],d.N(d.X(d.X(w5,w[1]),f9))),d.O(d.X(d.X(ax,d.N(w[0])),f6),d.N(d.X(d.X(ax,w[4]),at)))),d.O(d.N(d.X(d.X(d.X(w[2],w[4]),w[6]),ag)),d.A(d.N(aL),d.N(d.X(w[6],b1)))));d.A(d.I("wo"),d.N(b))
 aq=F(7,t4c,1);p=310*5+2*2;al=(u(43,9,2750500000000),u(42,9,1378000000000),u(41,9,524000000000),u(39,9,261800000000),u(38,9,88100000000),u(37,9,40500000000),u(35,9,10630000000),u(34,9,1756000000));ks=sum(61-2*aa(ae[r])for r in range(19,42));aI=61-2*aa(IV[0]);am=int(V(65535)==108 and V(2147475519)==132 and V(4294959103)==151 and all((E(c)&~2147475519)==0 and(l(c)&~4294959103)==0 for c in(0,1,21845,43690,65535)));gr=26*64+26*64+21*54+8*61+14+14+3*108+132+151+ks+aI+3*61+29+15;s=int(all((((0x5cb5b55c5cf5b55c>>(ah*16+i))&1)==((lambda b0,b1,g0,m,g2,g3:((m^(g2&(m^(g0^1))))^((b0^g3)&((m^(g2&(m^(g0^1))))^(((g0^g2)^1)|(g2&((m&((b0&(b1^1))^1))^1)))))))(ah&1,ah>>1,i&1,(i>>1)&1,(i>>2)&1,(i>>3)&1)))for ah in range(4)for i in range(16)));n=int(all(ad(1<<b)==b for b in range(64)));ay=(1734247044,3304920779,3958225326,4266558083);f7=int(all(((l((w+d)&M)-l(w))&M)==8912640 for w,d in((171873498,67108864),(233766553,4227858432)))and all(((2160870016-((k>>1)<<21)-((k&1)<<25)+8912640+2125184640+((k>>1)<<21)+((k&1)<<25))&M)==0 and((523767650+l((ay[k]+2125184640+((k>>1)<<21)+((k>>0&1)<<25))&M)-l(ay[k]))&M)==0 for k in range(4)));return(aF,aG,an,ao,aH,y,z,ap,aq),p,al,gr,ks,f7,s,n,am
def R(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 a,r,y,s,v,D,j,i,b=K();m=J.loads(sys.stdin.read()).get("trials",[]);f=[]
 for t in m:n=int(t.get("trial",0));x=bytes.fromhex(str(t["seed"]));ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(x).digest());g0,g1=ts(rk,(n,0,0,0),1);e=g0+11*g1;d,q,p,z=S.unpack("<4I",H.sha256(x+S.pack("<I",n)).digest()[:16]);w=L(d,q,p,z)&L(d,q,p,65535)&L(d,q,p,0);h=int(not ro)+int(e!=74624)+int(a!=(86,69,52,49,75,93,46,95,178))+int(r!=1554)+int(y!=(209,200,197,173,186,167,163,164))+int(R(11)!=21 or R(7)!=13 or R(8)!=15 or R(9)!=17)+int(s!=7240)+int(v!=1367)+int(not D)+int(not w)+int(not j)+int(not i)+int(not b);k={"kat_bad":h,"g_ts128":e,"g_s0":a[0],"g_s1":a[1],"g_s2a":a[2],"g_s2b":a[3],"g_s3":a[4],"g_s4a1":a[5],"g_s4a2":a[6],"g_s4b":a[7],"g_s4c":a[8],"g_dadda319":r,"g_r15_41_mb":s,"g_k42_23":v,"modeb_ok":w,"cv_u16_ok":b};f.append({"trial":n,"message_a_hex":None,"message_b_hex":None,"observations":k})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":f},separators=(",",":"))+"\n")
if __name__=="__main__":main()
