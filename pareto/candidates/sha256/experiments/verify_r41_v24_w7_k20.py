import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
W16B=struct.unpack(">8I",bytes.fromhex("91582821917828219158a8219178a821d1782821d1582821d178a821d158a821"))
DW15=(0x09FE0000,0xF9FE0000)
DW11=(0x0BFBC668,0x0BFBB668,0xEBFBC6A8,0xEBFBB6A8)
DW16,DW17=0xEEFFE000,0x80000000
PM=struct.unpack(">6I",bytes.fromhex("fb1fdbd56215824056fab79c600582004001820040018000"))
PV=struct.unpack(">6I",bytes.fromhex("ba144b400201004000400204200582000001820000010000"))
POP8=bytes(bin(i).count("1")for i in range(256))
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def aw():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 return tuple(b)
ax=aw()
def ay(y):
 x=0
 while y:
  lb=y&-y;x^=ax[lb.bit_length()-1];y^=lb
 return x
def L(w):
 f0=s0;f1=s1
 for i in range(16,41):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def o(cv,w,lo,hi,wk=0):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return a,b,c,d,e,f,g,h
def c41(cv,az):
 w=list(az)+[0]*25;L(w);a,b,c,d,e,f,g,h=o(cv,w,0,41)
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
X=[0x80000000]+[0]*14+[1024]+[0]*25;L(X);PWK=tuple((K[i]+X[i])&M for i in range(41))
def N(l,w,u,aA):
 w[15]=aA;L(w);a,b,c,d,e,f,g,h=o(u,w,15,41)
 B=((l[0]+a)&M,(l[1]+b)&M,(l[2]+c)&M,(l[3]+d)&M,(l[4]+e)&M,(l[5]+f)&M,(l[6]+g)&M,(l[7]+h)&M)
 return(B[7]+o(B,None,0,41,True)[7])&1
def aB():
 b0=[(0x11111111*(i+1))&M for i in range(16)];b1=[(0x01020304+i)&M for i in range(16)]
 l=c41(IV,b0);B=c41(l,b1);td=tuple((B[i]+x)&M for i,x in enumerate(o(B,None,0,41,True)))
 ws=b1+[0]*25;u=o(l,ws,0,15)
 return 1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and N(l,ws,u,b1[15])==(td[7]&1))else 0
def aC():
 Y=[];Z=[];aa=[]
 for m6 in range(64):
  ab=m6&1;aD=(m6>>1)&1;aE=(m6>>2)&1;aF=(m6>>3)&1;aG=(m6>>4)&1;aH=(m6>>5)&1
  ad=[];ae=[];af=[]
  for s in range(16):
   k1=s&1;k2=(s>>1)&1;aI=(s>>2)-2;nm=0;a0=-1;a1=-1
   for wb in(0,1):
    t1=ab-wb-k1;aJ=1 if t1<0 else 0;b1=t1&1
    t2=ab-wb-k2;aK=1 if t2<0 else 0;b2=t2&1
    df=(aG^(aH&b2))-(aE^(aF&b1))-aD+aI
    if(df&1)==0:
     nc=df>>1
     if-2<=nc<=1:
      ns=aJ|(aK<<1)|((nc+2)<<2);nm|=1<<ns
      if wb==0:a0=ns
      else:a1=ns
   ad.append(nm);ae.append(a0);af.append(a1)
  Y.append(tuple(ad));Z.append(tuple(ae));aa.append(tuple(af))
 return tuple(Y),tuple(Z),tuple(aa)
aL,aM,aN=aC()
SH=tuple(1<<i for i in range(32))
def ag(x):
 x^=x>>16;x^=x>>8;return POP8[x&255]&1
def aO(er,el,e4,ce,rh,dw,C,ah=256):
 aP,aQ,aR,aS=el&e4,(~el)&M,er&e4,(~er)&M
 ms=[0]*32;D=[0]*33;D[0]=256;tr=aL;t0=aM;t1=aN;ht=SH
 for b in range(32):
  m6=((ce>>b)&1)|(((rh>>b)&1)<<1)|(((aP>>b)&1)<<2)|(((aQ>>b)&1)<<3)|(((aR>>b)&1)<<4)|(((aS>>b)&1)<<5)
  ms[b]=m6;O=tr[m6];nx=0;cm=D[b]
  while cm:
   lb=cm&-cm;nx|=O[lb.bit_length()-1];cm^=lb
  if not nx:return[]
  D[b+1]=nx
 n=[0]*33;n[32]=D[32]
 for b in range(31,-1,-1):
  r=0;cm=D[b];rn=n[b+1];O=tr[ms[b]]
  while cm:
   lb=cm&-cm;s=lb.bit_length()-1
   if O[s]&rn:r|=lb
   cm^=lb
  n[b]=r
 if not(n[0]&256):return[]
 E=F=0
 for b in range(32):
  mb=ms[b];aT=t0[mb];aU=t1[mb];rn=n[b+1];cm=n[b];P=Q=0
  while cm:
   lb=cm&-cm;si=lb.bit_length()-1;cm^=lb
   e0=aT[si];e1=aU[si]
   if e0>=0 and(rn&ht[e0]):P=1
   if e1>=0 and(rn&ht[e1]):Q=1
  if P and not Q:E|=ht[b]
  elif Q and not P:E|=ht[b];F|=ht[b]
 z=(C&-C).bit_length()-1 if C else 32
 cs=[0]*64;ws=[0]*64;ds=[0]*64;sp=1
 ai=[]
 while sp:
  sp-=1;b=cs[sp];cw=ws[sp];d=ds[sp]
  if b==32:
   sd=s0(d);cx=sd^C
   if(cx&1)==0 and(((~sd)&(cx^(cx>>1)))&0x7FFFFFFF)==0:
    ai.append((cw,sd,cx))
   continue
  G=(dw>>b)&1;bm=ht[b]
  if b==0:o0=0;no=1
  else:
   pc=(cw>>(b-1))&1;pd=(dw>>(b-1))&1
   if pc==pd:o0=pc;no=1
   elif E&ht[b-1]:o0=(F>>(b-1))&1;no=1
   else:o0=0;no=2
  if b>=18 and(b-18)<z:
   k=b-18;cb=((d>>(k+7))^(d>>(k+3))^G)&1
   if no==1 and cb!=o0:continue
   o0=cb;no=1
  nb=b+1
  if no==2:
   cs[sp]=nb;ws[sp]=cw|bm;ds[sp]=d|(bm if 1^G else 0);sp+=1
   cs[sp]=nb;ws[sp]=cw;ds[sp]=d|(bm if G else 0);sp+=1
  else:
   cs[sp]=nb;ws[sp]=cw|(bm if o0 else 0);ds[sp]=d|(bm if(o0^G)else 0);sp+=1
 v=[];aj=set();sa=[0]*64;wa=[0]*64;xa=[0]*64
 pm=[0]*32;pr=[0]*32;pl=[0]*32;pb=[None]*32
 for cw,sd,cx in ai:
  if len(v)>=ah:break
  R=(cw^dw)&0x7FFFFFFF;ak=(cw>>1)&R
  if((F^ak)&(E&R))!=0:continue
  fm=E|R;fv=F|ak;sm=sd&0x7FFFFFFF;sv=(cx>>1)&sm
  for j in range(32):pm[j]=0;pr[j]=0
  al=1;H=sm
  while H:
   lb=H&-H;k=lb.bit_length()-1;H^=lb
   rm=ht[(k+7)&31]|ht[(k+18)&31]|(ht[k+3]if k<29 else 0)
   S=((sv>>k)&1)^ag(rm&fm&fv);rm&=~fm
   while rm:
    hi=rm.bit_length()-1
    if pm[hi]:rm^=pm[hi];S^=pr[hi]
    else:pm[hi]=rm;pr[hi]=S;break
   if rm==0 and S==1:al=0;break
  if not al:continue
  am=fm;an=fv;T=0
  for j in range(32):pb[j]=None
  for hi in range(32):
   mv=pm[hi]
   if not mv:continue
   rv=pr[hi]
   for q in range(T):
    qk=pl[q]
    if mv&ht[qk]:mv^=pm[qk];rv^=pr[qk]
   pm[hi]=mv;pr[hi]=rv;pl[T]=hi;T+=1
   if(mv&(mv-1))==0:
    am|=mv
    if rv:an|=mv
   else:
    if pb[hi]is None:pb[hi]=[(mv,rv)]
    else:pb[hi].append((mv,rv))
  sa[0]=0;wa[0]=0;xa[0]=8;sp=1
  while sp and len(v)<ah:
   sp-=1;b=sa[sp];w=wa[sp];st=xa[sp]
   if b==32:
    if w not in aj and((s0((w+dw)&M)-s0(w))&M)==C:
     aj.add(w);v.append(w)
    continue
   mb=ms[b];rn=n[b+1];bm=ht[b];ao=pb[b];nb=b+1
   for wb in(((1,)if(an&bm)else(0,))if(am&bm)else(0,1)):
    ns=t1[mb][st]if wb else t0[mb][st]
    if ns<0 or not(rn&ht[ns]):continue
    nw=w|bm if wb else w;pk=1
    if ao:
     for p0,p1 in ao:
      if ag(nw&p0)!=p1:pk=0;break
    if pk:sa[sp]=nb;wa[sp]=nw;xa[sp]=ns;sp+=1
 return v
def aV():
 ft=sum(32-bin(x).count("1")for x in PM)
 aW=(PM[2]>>15)&1;aX=(PV[2]>>15)&1;aY=PM[4]&0xBC000000
 ap=0
 for ti in range(8):
  I=DW15[ti>>2];aZ=DW11[ti&3]
  for m in range(64):
   w=W16B[ti]
   for b in range(6):
    if(m>>b)&1:w^=B6[b]
   if((s0((w+DW16)&M)-s0(w))&M)!=((-I)&M)or((s1((w+DW16)&M)-s1(w))&M)!=((-aZ)&M):ap+=1
 return 1 if(ft==127 and aW==1 and aX==0 and aY==0 and ap==0)else 0
aq=aV()
ar=aB()
def run_trial(ba):
 z=int.from_bytes(hashlib.sha256(ba.encode("utf-8")).digest()[:8],"big")
 def rg():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  t=((t^(t>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return(t^(t>>31))&M
 at=U=V=0
 for t in range(4):
  I=DW15[t&1];W=rg();e4=rg();wp=rg();e3=rg();au=(W+(-0x7EB44180))&M
  dw=(ay((s0(wp)+((-I)&M))&M)-wp)&M;ce=(e3+wp)&M;rh=(ch(au,e4,e3)-ch(W,e4,e3))&M
  J=aO(au,W,e4,ce,rh,dw,(-I)&M,256);V+=len(J)
  if len(J)>1:at+=1
  if len(J)<256 and wp not in J:U+=1
 b0=[rg()for _ in range(16)];A=[rg()for _ in range(16)];l=c41(IV,b0);ws=A+[0]*25;u=o(l,ws,0,15);av=A[15]
 pa=N(l,ws,u,av);ma=struct.pack(">32I",*(b0+A)).hex();mb=None
 for bb in range(1,16):
  A[15]=(av^bb)&M
  if N(l,ws,u,A[15])==pa:mb=struct.pack(">32I",*(b0+A)).hex();break
 ok=1 if(aq and ar and U==0 and V>=4 and mb)else 0
 return(ma if ok else None),(mb if ok else None),{"k20_ok":aq,"fips_kat":ar,"w7_multi":at,"w7_hits":V,"w7_miss":U,"all_ok":ok}
def main():
 bd=json.loads(sys.stdin.read())
 v=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in bd["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":v},separators=(",",":")))
if __name__=="__main__":main()
