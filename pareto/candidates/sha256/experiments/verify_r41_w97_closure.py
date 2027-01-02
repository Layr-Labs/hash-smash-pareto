import hashlib,json,struct,sys
j,k=0xFFFFFFFF,1023
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
V=(0x7EABBE80,0x7ECBBE80,0x80ABBE80,0x80CBBE80)
aI=tuple((-x)&j for x in V)
DW16,W,q,F=0xEEFFE000,(-0xEEFFE000)&j,0xF6020000,0x80000000
aJ="8668331940882d53c4d11560c38903e8065911020ed5b0c95f95792f400ae3a3"
M,aj=0x12345678,0x93E0D349
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&j
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&j
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&j
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&j
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def aK():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 ok=1
 for i in range(16):
  x=(0x9E3779B9*(i+1))&j;y=s0(x);xr=0
  for ak in range(32):
   if(y>>ak)&1:xr^=b[ak]
  if xr!=x:ok=0
 return tuple(b),ok
aL,al=aK()
aM=1 if hashlib.sha256(b"".join(struct.pack(">I",x)for x in IV+K+(((K[40]+IV[0])&j),)+V+(DW16,q))).hexdigest()==aJ else 0
def am(y):
 x=0
 while y:
  an=y&-y;x^=aL[an.bit_length()-1];y^=an
 return x
def X(w):
 for i in range(16,41):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&j
def A(cv,w,lo,hi,wk=0):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&j;t2=(S0(a)+maj(a,b,c))&j
  h,g,f,e=g,f,e,(d+t1)&j;d,c,b,a=c,b,a,(t1+t2)&j
 return a,b,c,d,e,f,g,h
def c41(cv,aN):
 w=list(aN)+[0]*25;X(w);a,b,c,d,e,f,g,h=A(cv,w,0,41)
 return((cv[0]+a)&j,(cv[1]+b)&j,(cv[2]+c)&j,(cv[3]+d)&j,(cv[4]+e)&j,(cv[5]+f)&j,(cv[6]+g)&j,(cv[7]+h)&j)
ao=[F]+[0]*14+[1024]+[0]*25;X(ao);PWK=tuple((K[i]+ao[i])&j for i in range(41))
def Y(m,w,B,aO):
 w[15]=aO;X(w);a,b,c,d,e,f,g,h=A(B,w,15,41)
 G=((m[0]+a)&j,(m[1]+b)&j,(m[2]+c)&j,(m[3]+d)&j,(m[4]+e)&j,(m[5]+f)&j,(m[6]+g)&j,(m[7]+h)&j)
 return(G[7]+A(G,None,0,41,True)[7])&1
def Z(e,f,g):return((e&f)^((~e&j)&g))&j
def aa(x):return(((x>>7)|((x&0x7F)<<25))^((x>>18)|((x&0x3FFFF)<<14))^(x>>3))&j
def aP():
 aQ=[(0x11111111*(i+1))&j for i in range(16)];ab=[(0x01020304+i)&j for i in range(16)]
 m=c41(IV,aQ);G=c41(m,ab);td=tuple((G[i]+x)&j for i,x in enumerate(A(G,None,0,41,True)))
 ws=ab+[0]*25;B=A(m,ws,0,15)
 aR=1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and Y(m,ws,B,ab[15])==(td[7]&1))else 0
 aS=1 if(am((aa(M)+q)&j)==((M+aj)&j)and((s0((M+aj)&j)-s0(M))&j)==q)else 0
 return aR,aS
ap,ad=aP()
aq=tuple(((l>>7)^(l>>3))&k for l in range(1024))
def N(e,ep,p,pp,c,d5,dw,aT,hi,sg,aU):
 ae=0;ne=e^j;ar=ep^j;at=aT-sg-(pp&ep)+(p&e)
 hs=((hi>>7)^(hi>>18)^(hi>>3))&k;sl=aq;bc=(c-hi)&k;dl=dw&k
 dh=(hi+dw)&~k;hd=((dh>>7)^(dh>>18)^(dh>>3))&k;s=(dh+1024)&~k;O=((s>>7)^(s>>18)^(s>>3))&k
 hdd=hd^hs;bn=O^hs
 sp=1024-dl
 for rg,h,of in((range(sp),hd,dl),(range(sp,1024),O,-sp)):
  if aU:
   for lo in rg:
    ev=(bc-lo)&1023
    if((at-(ar&((ev+d5)&1023))+(ne&ev)+(h^sl[lo+of])-(hs^sl[lo]))&1023)==0:ae+=1
  else:
   for lo in rg:
    ev=(bc-lo)&1023
    if((at-(ar&ev)+(ne&ev)+(h^sl[lo+of])-(hs^sl[lo]))&1023)==0:ae+=1
 return ae
def run_trial(aV):
 au=hashlib.sha256(aV.encode("utf-8")).digest();z=int.from_bytes(au[:8],"big");br=au[8]&3;av,d5=V[br],aI[br]
 def ru():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  t=((t^(t>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return(t^(t>>31))&j
 aw=ax=ay=az=aA=aB=0
 for _ in range(2):
  H=ru();d9=(DW16-(s1((H+av)&j)-s1(H)))&j;e8,P,e7,u=ru(),ru(),ru(),ru()
  c9,aW,hi=ru(),ru(),ru()&~k;m9=N(e8,P,e7,u,c9,d5,d9,aW,hi,F,1)
  aw+=m9;ax+=m9*m9
  if m9>=9:ay+=1
  aC=ru();aX=(F-(s0((aC+d9)&j)-s0(aC)))&j;e6=ru();C=(e6+d5)&j;c8,aY,aZ=ru(),ru(),ru()&~k
  m8=N(e7,u,e6,C,c8,0,aX,aY,aZ,W,0)
  az+=m8;aA+=m8*m8
  if m8>=9:aB+=1
 H=ru();d9=(DW16-(s1((H+av)&j)-s1(H)))&j;e8,P,e7,u=ru(),ru(),ru(),ru()
 c9,Q=ru(),ru();R=(c9-Q)&j;af=(R+d5)&j;ag=(F-(s0((Q+d9)&j)-s0(Q)))&j
 ba=((ch(P,u,af)-ch(e8,e7,R))+ag)&j;I=N(e8,P,e7,u,c9,d5,d9,ba,Q&~k,F,1)
 c8,S=ru(),ru();aD=(c8-S)&j;bb=(W-(s0((S+ag)&j)-s0(S)))&j
 bd=((ch(u,af,aD)-ch(e7,R,aD))+bb)&j;J=N(e7,u,R,af,c8,0,ag,bd,S&~k,W,0)
 o=ru();be=am((s0(o)+q)&j);T=(be-o)&j;e6,e5,c7=ru(),ru(),ru();C=(e6+d5)&j;D=(c7-o)&j
 aE=(ch(C,e5,D)-ch(e6,e5,D))&j;bf=(Z(C,e5,D)-Z(e6,e5,D))&j;L=o&~k;v=aF=0
 bg=e6^j;bh=C^j;bi=(e5&C)-(e5&e6)-aE;hs=((L>>7)^(L>>18)^(L>>3))&k;sl=aq;dl=T&k;sp=1024-dl
 dh=(L+T)&~k;hd=((dh>>7)^(dh>>18)^(dh>>3))&k;s=(dh+1024)&~k;O=((s>>7)^(s>>18)^(s>>3))&k
 for rg,h,of in((range(sp),hd,dl),(range(sp,1024),O,-sp)):
  for lo in rg:
   if(((h^sl[lo+of])-(hs^sl[lo])-q)&1023)==0:
    w7=L|lo;e4=(c7-w7)&j
    if(((bh&e4)-(bg&e4)+bi)&1023)==0:
     v+=1
     if w7==o:aF=1
 aG=1 if(ad and aF and((aa((o+T)&j)-aa(o))&j)==q and((s0((o+T)&j)-s0(o))&j)==q and aE==bf and ch(e6,e5,D)==Z(e6,e5,D))else 0
 ah=1 if(aM and ap and al and ad and aG and I>=1 and J>=1 and v>=1)else 0
 b0=[ru()for _ in range(16)];E=[ru()for _ in range(16)];m=c41(IV,b0);ws=E+[0]*25;B=A(m,ws,0,15);aH=E[15]
 pa=Y(m,ws,B,aH);bj=struct.pack(">32I",*(b0+E)).hex();ai=None
 for bk in range(1,16):
  E[15]=(aH^bk)&j
  if Y(m,ws,B,E[15])==pa:ai=struct.pack(">32I",*(b0+E)).hex();break
 bl={"fips_s0_kat_ok":1 if(ap and al and ad)else 0,"w7_32_res_ok":aG,"w9_u_mean":round(aw/2.0,4),"w9_u_m2":round(ax/2.0,4),"w9_u_ge9":ay,"w9_sb_kept8":round(min(I,8)/float(I),6),"w9_sb_kept64":round(min(I,64)/float(I),6),"w8_u_mean":round(az/2.0,4),"w8_u_m2":round(aA/2.0,4),"w8_u_ge9":aB,"w8_sb_kept8":round(min(J,8)/float(J),6),"w8_sb_kept64":round(min(J,64)/float(J),6),"w7_sb_m10":v,"w7_sb_kept4":round(min(v,4)/float(v),6),"w7_sb_kept128":round(min(v,128)/float(v),6),"all_ok":ah}
 return(bj if(ai and ah)else None),(ai if ah else None),bl
def main():
 bm=json.loads(sys.stdin.read());U=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in bm["trials"]for r in(run_trial(it["seed"]),)]
 n=len(U)
 if n>=64 and(sum(t["observations"]["w7_sb_kept128"]for t in U)/n)<0.85:
  for t in U:t["observations"]["all_ok"]=0;t["message_a_hex"]=t["message_b_hex"]=None
 sys.stdout.write(json.dumps({"schema_version":1,"trials":U},separators=(",",":")))
if __name__=="__main__":main()
