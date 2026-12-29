import hashlib as H,json as J,struct as S,sys;M=4294967295;Q=(1<<64)-1;G=[0];Z=1<<63;RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424);RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4);TV=(0xc05c60a1ce8ec7ca,0x44afa6fe8e4ad5c6,0xe704704fe9fa0c61,0xa0979a6ea02171b5);_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);ae=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
def aa(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
def A6(a,b):G[0]+=64;return a&b
def X6(a,b):G[0]+=64;return a^b
rl=lambda x,n:(x<<n|x>>64-n)&Q if n else x
W=lambda x,n:(x>>n|x<<32-n)&M
j=lambda x:W(x,7)^W(x,18)^x>>3;l=lambda x:W(x,17)^W(x,19)^x>>10
S0=lambda x:W(x,2)^W(x,13)^W(x,22);S1=lambda x:W(x,6)^W(x,11)^W(x,25)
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
def T(d,b,h,a=None,f=True):
 c=a;s=[]
 for i,(x,y)in enumerate(zip(b,h)):
  if c is None:s.append(d.X(x,y));c=d.A(x,y)if(f or i+1<len(b))else None
  else:e=d.X(x,y);s.append(d.X(e,c));c=d.O(d.A(x,y),d.A(e,c))if(f or i+1<len(b))else None
 return s,c
def ac(d,b,e,f):
 s=[];c=[]
 for x,y,z in zip(b,e,f):a=d.X(x,y);s.append(d.X(a,z));c.append(d.O(d.A(x,y),d.A(a,z)))
 return s,c
def V(d,k):I=lambda p:[d.I(f"{p}{i}")for i in range(k)];return tuple(I(p)for p in "anfgxcyp")
def u(d,k,D,tf,p,f,h):
 a3,nb,m,cg,mx,af,cx,q=V(d,k);c=p;c0=f;c1=h;sg=[]
 for i in range(k):
  if D or i+1<k:r=d.X(m[i],cg[i]);sg.append(d.X(r,c));c=d.O(d.A(m[i],cg[i]),d.A(r,c))
  else:sg.append(d.X(d.X(m[i],cg[i]),c))
 mj=[d.A(mx[i],a3[i])for i in range(k)];e=[d.X(af[i],d.A(cx[i],sg[i]))for i in range(k)];a=[];t=[None]*(k+1);w=[];n=[None]*(k+2);b=[None]*(k+2)
 def fa(x,y,z):r=d.X(x,y);return d.X(r,z),d.O(d.A(x,y),d.A(r,z))
 for i in range(k):
  if D or i+1<k:s,t[i+1]=fa(q[i],nb[i],mj[i]);a.append(s)
  else:a.append(d.X(d.X(q[i],nb[i]),mj[i]))
 for i in range(k):
  if i==0:v,n[1]=fa(a[0],e[0],c0);w.append(v)
  elif i==1:v,n[2]=fa(a[1],e[1],t[1]);sb,b[2]=fa(v,c1,n[1]);w.append(sb)
  elif D or i+1<k:v,n[i+1]=fa(a[i],e[i],t[i]);sb,b[i+1]=fa(v,n[i],b[i]);w.append(sb)
  else:w.append(d.X(d.X(d.X(d.X(a[i],e[i]),t[i]),n[i]),b[i]))
 if D:fa(t[k],n[k],b[k])
 tf(d,w);return len(d.o)
def Y(k,e,a,b):d=DG();return u(d,k,a,b,d.I("sc"),d.I("0"),d.I("1"))
def E(f,h,k):
 d=DG();a=[d.I(f"a{i}")for i in range(f)];v=[d.I(f"v{i}")for i in range(h)]if h else[];c=None if h else d.C(1);b=[]
 for i in range(f):
  if i<h:
   if c is None:b.append(d.X(a[i],v[i]));c=d.A(a[i],v[i])
   else:m=d.X(a[i],v[i]);b.append(d.X(m,c));c=d.O(d.A(a[i],v[i]),d.A(m,c))
  else:b.append(d.X(a[i],c));c=d.A(a[i],c)if i+1<f else None
 n=d.C(0);e=d.C(1)
 for i in range(f-1,-1,-1):
  if(k>>i)&1:e=d.A(e,b[i])
  else:n=d.O(n,d.A(e,b[i]));e=d.A(e,d.N(b[i]))
 return len(d.o)
def U(b):
 d=DG();x=[d.I(f"x{i}")for i in range(32)];y=[d.I(f"y{i}")if(b>>i)&1 else None for i in range(32)];c=None
 for i in range(32):
  if y[i]is None:
   if c is not None:d.X(x[i],c);c=d.A(x[i],c)if i<31 else None
  elif c is None:d.X(x[i],y[i]);c=d.A(x[i],y[i])if i<31 else None
  elif i==31:d.X(d.X(x[i],y[i]),c)
  else:a=d.X(x[i],y[i]);d.X(a,c);c=d.O(d.A(x[i],y[i]),d.A(a,c))
 return len(d.o)
def R(y):
 a=y;b=0;d=1070101>>1
 for _ in range(31):
  if d&1:b^=a
  d>>=1;a=j(a)
 return b^a
def K(ao,w4,w2,k):
 k&=65535;w=[0]*16;w[14]=ao;w[13]=-j(w[14])&M;w[12]=-j(w[13])&M;w[4]=w4;w[3]=-(w[12]+j(w[4]))&M;w[2]=w2;w[11]=-(j(w[3])+w[2])&M;w[10]=-j(w[11])&M;w[1]=-(w[10]+j(w[2]))&M;w[9]=-j(w[10])&M;w[8]=-j(w[9])&M;w[0]=-(l(w[14])+w[9]+j(w[1]))&M;w[7]=-j(w[8])&M;w[5]=R(-(w[13]+w[4])&M);w[6]=R(-(w[14]+w[5])&M);wb=-(j(w[7])+w[6])&M;w[15]=(wb+k)&M;ws=list(w)
 for i in range(16,42):ws.append((l(ws[i-2])+ws[i-7]+j(ws[i-15])+ws[i-16])&M)
 st=IV
 for r in range(42):a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M)&g))+ae[r]+ws[r])&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M;st=((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
 m=l(w[15]);n=l(m);p=l(n);ai=k;q=l(p);s=(l(ai)+m)&M;t=l(q);v=(l(s)+n)&M;x=(l(t)+j(w[12])+w[11])&M;y=(l(v)+p)&M;z=(l(x)+k)&M;D=(l(y)+q+j(w[15])+w[14])&M;ab=(l(z)+s+w[15])&M;af=(l(D)+t+j(m))&M;ag=(l(ab)+v+m)&M;ah=(l(af)+x+j(n))&M;aj=(l(ag)+y+n)&M;ak=(l(ah)+z+j(p))&M;al=(l(aj)+D+p+j(k))&M;am=(l(ak)+ab+j(q)+k)&M;an=(l(al)+af+j(s)+q)&M;ap=(l(am)+ag+j(t)+s)&M;aq=(l(an)+ah+j(v)+t)&M;mw=(0,m,0,n,0,p,ai,q,s,t,v,x,y,z,D,ab,af,ag,ah,aj,ak,al,am,an,ap,aq);return int(tuple(ws[16:42])==mw and len(st)==8)
def ad(x):
 a=x&(-x&Q);r=0
 for m,b in((0xffffffff00000000,32),(0xffff0000ffff0000,16),(0xff00ff00ff00ff00,8),(0xf0f0f0f0f0f0f0f0,4),(0xcccccccccccccccc,2),(0xaaaaaaaaaaaaaaaa,1)):
  if a&m:r|=b
 return r
def F():
 d=DG();a3,nb,h,cg,mx,ap,cx,n=V(d,5)
 fc=lambda a,b,c:d.X(a,d.A(d.X(a,b),d.X(a,c)))
 aj,at=T(d,h[:4],cg[:4],None,True);aP=d.X(d.X(h[4],cg[4]),at);mj=[d.A(mx[i],a3[i])for i in range(5)];nc=[d.X(ap[i],d.A(cx[i],aj[i]if i<4 else aP))for i in range(5)];ab,am=T(d,n[:4],nb[:4],None,True);s3=[None]*4;c3=[None]*5;c3[1]=fc(ab[0],mj[0],nc[0])
 for i in range(1,4):t=d.X(ab[i],mj[i]);s3[i]=d.X(t,nc[i]);c3[i+1]=d.O(d.A(ab[i],mj[i]),d.A(t,nc[i]))
 cr=fc(s3[3],c3[3],fc(s3[2],c3[2],d.A(s3[1],c3[1])));t=d.X(am,c3[4]);an=d.X(t,cr);d.A(d.I("lv"),d.N(d.X(d.X(d.X(d.X(n[4],nb[4]),mj[4]),nc[4]),an)));aK=len(d.o);d=DG();a3,nb,h,cg,mx,ap,cx,n=V(d,4);at,an,am,aJ,tc,cr,m4,n4=[d.I(x)for x in("sc","c0","cab","c34","tc","cr","m4","n4")];aC=d.O(d.A(am,aJ),d.A(tc,cr));aG=d.X(h[0],cg[0]);ai,_=T(d,h[1:],cg[1:],d.O(d.A(h[0],cg[0]),d.A(aG,at)),False);mj=[m4]+[d.A(mx[i],a3[i])for i in range(1,4)];nc=[n4]+[d.X(ap[i],d.A(cx[i],ai[i-1]))for i in range(1,4)];aq,aB=ac(d,n[:3],mj[:3],nc[:3]);aq.append(d.X(d.X(n[3],mj[3]),nc[3]));m,s=ac(d,nb[:3],aq[:3],[an]+aB[:2]);m.append(d.X(d.X(nb[3],aq[3]),aB[2]));t5=d.X(m[1],s[0]);d.X(t5,aC);aR=d.O(d.A(m[1],s[0]),d.A(t5,aC));t6=d.X(m[2],s[1]);aS=d.O(d.A(m[2],s[1]),d.A(t6,aR));w7=d.X(d.X(m[3],s[2]),aS);d.A(d.I("so2"),d.N(w7));aL=len(d.o)
 def t2(d,w):w5,v,q,b1,ao=d.I("5"),w[0],w[1],d.I("b1"),d.I("f11");p=d.A(d.A(d.N(d.X(d.X(w5,w[3]),ao)),d.O(v,q)),d.A(d.O(d.N(w5),v),d.O(d.N(v),d.N(d.X(d.X(w5,q),b1)))));d.A(d.I("so3"),p)
 e=DG();f=[e.I(f"dw{k}")for k in range(16)];az=e.O(e.A(f[0],f[1]),e.A(f[2],f[3]));y=e.O(e.A(f[4],f[5]),e.A(f[6],f[7]));z=e.O(e.A(f[8],f[9]),e.A(f[10],f[11]));aE=e.O(e.A(f[12],f[13]),e.A(f[14],f[15]));tf=e.X(y,z);aH=e.X(tf,aE);aI=e.O(e.A(y,z),e.A(tf,aE));aM=u(e,4,True,t2,az,aH,aI);aN=Y(3,(1,2),True,lambda d,w:d.A(d.I("so4a"),d.A(d.N(w[2]),d.O(d.N(d.I("v")),d.X(d.X(d.X(w[1],d.I("q")),d.I("b0")),d.I("f6"))))));aw=Y(6,(0,3,4,5),True,lambda d,w:d.A(d.I("so4b"),d.A(d.A(d.N(w[3]),d.N(w[4])),d.A(d.N(w[5]),d.N(d.A(d.I("5"),d.N(w[0])))))));ax=Y(4,(1,2,3),True,lambda d,w:d.A(d.I("so4c"),d.A(d.A(d.N(w[1]),d.N(w[3])),d.N(d.X(d.X(d.I("2"),w[2]),d.I("f6"))))))
 def t4c(d,w):w5,aD,aQ,b1,f6,ao,f9=[d.I(x)for x in("5","0","f","b1","f6","f11","f9")];aA,ak=d.X(f9,f6),d.X(ao,f6);b=d.O(d.O(d.O(w[5],d.N(d.X(d.X(w5,w[1]),f9))),d.O(d.X(d.X(aD,d.N(w[0])),f6),d.N(d.X(d.X(aD,w[4]),aA)))),d.O(d.N(d.X(d.X(d.X(w[2],w[4]),w[6]),ak)),d.A(d.N(aQ),d.N(d.X(w[6],b1)))));d.A(d.I("wo"),d.N(b))
 ay=Y(7,(0,1,2,4,5,6),False,t4c);ag=310*5+2*2;au=(E(43,9,2750500000000),E(42,9,1378000000000),E(39,9,261800000000),E(38,0,88100000000),E(37,0,10630000000),E(34,0,1756000000));ks=sum(61-2*aa(ae[r])for r in range(19,42));aO=61-2*aa(IV[0]);av=int(U(65535)==108 and U(2147475519)==132 and U(4294959103)==151 and all((l(c)&~2147475519)==0 and(j(c)&~4294959103)==0 for c in(0,1,21845,43690,65535)));gr=26*64+26*64+21*54+8*61+14+14+3*108+132+151+ks+aO+3*61+29+15;ah=int(all((((0x5cb5b55c5cf5b55c>>(al*16+i))&1)==((lambda b0,b1,g0,g1,g2,g3:((g1^(g2&(g1^(g0^1))))^((b0^g3)&((g1^(g2&(g1^(g0^1))))^(((g0^g2)^1)|(g2&((g1&((b0&(b1^1))^1))^1)))))))(al&1,al>>1,i&1,(i>>1)&1,(i>>2)&1,(i>>3)&1)))for al in range(4)for i in range(16)));af=int(all(ad(1<<b)==b for b in range(64)));aF=(1734247044,3304920779,3958225326,4266558083);f7=int(all(((j((w+d)&M)-j(w))&M)==8912640 for w,d in((171873498,67108864),(233766553,4227858432)))and all(((2160870016-((D>>1)<<21)-((D&1)<<25)+8912640+2125184640+((D>>1)<<21)+((D&1)<<25))&M)==0 and((523767650+j((aF[D]+2125184640+((D>>1)<<21)+((D&1)<<25))&M)-j(aF[D]))&M)==0 for D in range(4)));return(aK,aL,aM,aN,aw,ax,ay),ag,au,gr,ks,f7,ah,af,av
def L(k):
 d=DG();c=d.I("b")
 for i in range(k):x=d.I(f"x{i}");d.X(x,c);c=d.A(x,c)if i+1<k else c
 return len(d.o)
def main():
 b,s,z,v,w,f7,f,e,a=F();n=J.loads(sys.stdin.read()).get("trials",[]);i=[]
 for t in n:p=int(t.get("trial",0));y=bytes.fromhex(str(t["seed"]));ro=int(tuple(ts((0,0,0,0),(0,0,0,0))[:4])==TV);rk=S.unpack("<4Q",H.sha256(y).digest());g0,g1=ts(rk,(p,0,0,0),1);h=g0+11*g1;d,r,q,D=S.unpack("<4I",H.sha256(y+S.pack("<I",p)).digest()[:16]);x=K(d,r,q,D)&K(d,r,q,65535)&K(d,r,q,0);k=int(not ro)+int(h!=74624)+int(b!=(86,74,120,75,143,97,163))+int(s!=1554)+int(z!=(209,200,173,160,147,138))+int(L(11)!=21 or L(7)!=13 or L(8)!=15 or L(9)!=17)+int(v!=7240)+int(w!=1367)+int(not f7)+int(not x)+int(not f)+int(not e)+int(not a);m={"kat_bad":k,"g_ts128":h,"g_s0":b[0],"g_s1":b[1],"g_s2":b[2],"g_s3":b[3],"g_s4a":b[4],"g_s4b":b[5],"g_s4c":b[6],"g_dadda319":s,"g_r15_41_mb":v,"g_k42_23":w,"modeb_ok":x,"gm12_ok":f,"ctz64_ok":e,"cv_u16_ok":a};i.append({"trial":p,"message_a_hex":None,"message_b_hex":None,"observations":m})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":i},separators=(",",":"))+"\n")
if __name__=="__main__":main()
