import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
aD=(K[40]+IV[0])&M
KM=(1<<21)-1
_G=bytes.fromhex("000102030405060708090a0b0c0d0e0f0002010304060507080a090b0c0e0d0f0004010502060307080c090d0a0e0b0f00080109020a030b040c050d060e070f050a0609030c0d0e070b010204080104070d02080b0e02040506090a0b0d0308070c06080a0c03050709030405060708090a0b0c06070809");aE=tuple((_G[i],_G[i+1])for i in range(0,120,2))
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def rng(st):
 st[0]=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=st[0]
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def aF():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 return tuple(b)
aG=aF()
def X(y):
 x=0
 for j in range(32):
  if(y>>j)&1:x^=aG[j]
 return x
POP8=bytes(bin(i).count("1")for i in range(256))
def D(w):
 f0=s0;f1=s1
 for i in range(16,41):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def B(cv,w,lo,hi,wk=0):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return a,b,c,d,e,f,g,h
def c41(cv,F):
 w=list(F)+[0]*25;D(w);a,b,c,d,e,f,g,h=B(cv,w,0,41)
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
Y=[0x80000000]+[0]*14+[1024]+[0]*25;D(Y);PWK=tuple((K[i]+Y[i])&M for i in range(41))
def Z(l,w,G,H):
 w[15]=H;D(w);a,b,c,d,e,f,g,h=B(G,w,15,41)
 aa=((l[0]+a)&M,(l[1]+b)&M,(l[2]+c)&M,(l[3]+d)&M,(l[4]+e)&M,(l[5]+f)&M,(l[6]+g)&M,(l[7]+h)&M)
 return(aa[7]+B(aa,None,0,41,True)[7])&1
def aH():
 for c in (0,1):
  for x in (0,1):
   for b0,b1 in ((0,0),(1,0),(0,1)):
    nc=c^1;bn=b0+2*b1
    t=nc^x;cy=(nc&x)|(t&b0);r0=(cy^b1)|((cy&b1)<<1)
    if r0!=((-(c-x-bn)+1)>>1):return 0
    q=nc|x;g1=nc&x;m=q|b0;h=g1&b0;r1=(b1^m^h)|((h|(b1&q))<<1)
    if r1!=((-(c-x-1-bn)+1)>>1):return 0
 for u in range(5):
  for N in (0,1):
   for O in (0,1):
    for P in (0,1):
     for ab in (0,1):
      for mj in (0,1):
       sv=N+O+P-ab-mj+(u-2)
       if sv&1:continue
       u0,u1,u2=u&1,(u>>1)&1,(u>>2)&1;ad,ae=ab^1,mj^1
       p1=N^O;af=p1^P;c1=(N&O)|(p1&P);p2=ad^ae;c2=(ad&ae)|(p2&u0)
       q=c1^c2;t0=q^af;t1=(c1&c2)|(q&af);aI=t0^u1;t2=t0&u1;aJ=t1^t2^u2;aK=t1&(t2|u2)
       if(aI|(aJ<<1)|(aK<<2))!=((sv>>1)+2):return 0
 for v in range(32):
  r=v^1;c=v&1
  for i in range(1,5):vi=(v>>i)&1;r=(r&~(1<<i))|((vi^c)<<i);c&=vi
  if(r&31)!=((v+1)&31)or c!=(1 if v==31 else 0):return 0
 return 1
ag=aH()
def aL():
 for c in(0,1):
  for p in(0,1):
   for bn in(0,1,2):
    b0,b1=bn&1,(bn>>1)&1;t0=c^b0;t1=p&(t0^1);t2=b1&t1;t3=b1^t1
    if((b0^t3)|(t2<<1))!=((-(c-(p^c)-bn)+1)>>1):return 0
    u1=b0|b1;u2=p&t0;u3=b1^u2
    if((u3^1)|((u1&u3)<<1))!=((-(c-(p^c)-1-bn)+1)>>1):return 0
    for y in(0,1):
     a0=(c^1)&p;a1=(p^1)&y;a2=p^y;a3=a0^a1;a4=b0&(a2^1);a5=b1^a3;a6=a4^a5
     if(a6|((a3&(a6^1))<<1))!=((-(c-(p^c)-y-bn)+1)>>1):return 0
 for c in(0,1):
  for p in(0,1):
   for t in(0,1):
    for bn in(0,1,2):
     b0,b1=bn&1,(bn>>1)&1
     if(((b1^(p&(c^b0)))^1))!=(((-(c-(p^c)-1-bn)+1)>>1)&1):return 0
     g0=t&(b0^1);g1=c^t;g2=g1^b0;g3=p&g2;g4=g0^g3
     if(((g4^b1)^1))!=(((-(c-(p^c)-(t^1)-bn)+1)>>1)&1):return 0
 r=[1]+[0]*63;hi=0
 for s in range(1,8193):
  rp=r[0]&1
  for i in range(63,-1,-1):rn=r[i]&1;r[i]=(r[i]>>1)|(rp<<63);rp=rn
  if r[0]&1:hi+=1
  if s in(4095,4096,4097,8191,8192)and hi!=(0 if s==4095 else 2 if s==8192 else 1):return 0
 return 1 if(r[0]==1 and not any(r[1:]))else 0
ah=aL()
def aM(a,g,sh):
 for i,j in aE:
  ai,aj=a[g+i],a[g+j]
  if(ai>>sh)>(aj>>sh):a[g+i],a[g+j]=aj,ai
def Q(a,n,sh):
 ce=0
 for g in range(0,n,16):aM(a,g,sh);ce+=60
 p=16
 while p<n:
  F=p<<1
  for g in range(0,n,F):
   k=p
   while k>=1:
    st=k<<1;s=0 if k==p else k;R=F-k
    while s<R:
     b=g+s
     for t in range(k):
      i,j=b+t,b+t+k;ai,aj=a[i],a[j]
      if(ai>>sh)>(aj>>sh):a[i],a[j]=aj,ai
     ce+=k;s+=st
    k>>=1
  p<<=1
 return ce
def S(a,n,sh,aN):
 ce=0;m=n>>1
 for i in range(m):
  ai,aj=a[i],a[i+m]
  if(ai>>sh)>(aj>>sh):a[i],a[i+m]=aj,ai
 ce+=m;k=m>>1
 while k>=aN:
  st=k<<1;R=n-k
  for s in range(k,R,st):
   for t in range(k):
    i,j=s+t,s+t+k;ai,aj=a[i],a[j]
    if(ai>>sh)>(aj>>sh):a[i],a[j]=aj,ai
   ce+=k
  k>>=1
 return ce
def aO():
 st=[0x243F6A8885A308D3];M4=4096;ME=2000;I=0x7FFFFF
 c=[((rng(st)&I)if i<ME else 0x800000)for i in range(M4)]
 d=[rng(st)&I for _ in range(M4)]
 pk=I;c[5]=c[500]=c[1234]=pk;d[3]=d[888]=d[3999]=pk
 c[10]=c[11]=0x7FFFC1;d[10]=d[11]=0x7FFFC2
 cs=[(x<<1)if i<ME else 0x01FFFFFE for i,x in enumerate(c)]
 ds=[(x<<1)|1 for x in d]
 sc=Q(cs,M4,11);sd=Q(ds,M4,10)
 mg=cs+ds;mc=S(mg,8192,11,1)
 if sc!=138495 or sd!=138495 or mc!=49153:return 0
 gw=[0]*64;gs=[0]*6
 def aP(jh,ht):
  sn,h2=gs[4],gs[5];b1=b2=l0=l1=0
  for k in range(64):
   e=1 if((gw[k]^ht)&0xFFFFFF)==0 else 0;e1=e&(sn^1);e2=e&sn&(h2^1);h2|=e2;sn|=e;b1|=e1;b2|=e2;l0|=(-e1)&k;l1|=(-e2)&k
  gs[0]|=l0;gs[1]|=l1;gs[2]|=(-b1)&jh;gs[3]|=(-b2)&jh;gs[4]=sn;gs[5]=h2
 def r2(a,ht):
  gs[:]=[0]*6
  for jh in range(64):gw[:]=a[jh*64:jh*64+64];aP(jh,ht)
  return gs[0]|(gs[2]<<6),gs[1]|(gs[3]<<6),gs[5]
 c0,c1,ch=r2(c,pk);d0,d1,dh=r2(d,pk)
 if r2([0x800000]*4096,0)!=(0,0,0)or r2([0x800000]*4095+[0],0)!=(4095,0,0):return 0
 for ps in((0,),(63,64),(0,4094,4095),(63,64,127,4095)):
  a=[0x800000]*4096
  for p in ps:a[p]=5
  a[0 if ps[0]!=0 else 1]=5|0x800000
  e0=ps[0];e1=ps[1]if len(ps)>1 else 0;eh=1 if len(ps)>1 else 0
  if r2(a,5)!=(e0,e1,eh):return 0
 w=[0x01FFFFFE]*8;ts=[0]*7;pt=-1;ak=al=am=0
 for vi in mg:
  tp=vi>>11;T=vi>>24;lo=(vi>>1)&1023;ti=vi&1;tn=1 if tp==pt else 0;sb=tn&(T^1)
  for o in range(8):
   if sb and lo==((w[o]>>1)&1023) and ti!=(w[o]&1):
    vj=w[o];an=vj>>24
    if not T and not an:
     if((vi>>1)&I)==pk:ak=1
    elif T and an:am+=1
    else:al+=1
   if o<7:sb&=ts[o]
  w=[vi]+w[:7];ts=[tn]+ts[:6];pt=tp
 if any((cs[i-1]>>11)>(cs[i]>>11)for i in range(1,M4))or any((ds[i-1]>>10)>(ds[i]>>10)for i in range(1,M4))or any((mg[i-1]>>11)>(mg[i]>>11)for i in range(1,8192)):return 0
 s9=[(0x100<<1)]*4+[(0x101<<1)]*4+[(0x100<<1)|1]
 if not any(((s9[8]>>1)&1023)==((s9[o]>>1)&1023)and(s9[8]&1)!=(s9[o]&1)for o in range(8)):return 0
 for p in range(17):
  for q in range(17):
   a=[0]*p+[1]*(16-p)+[0]*q+[1]*(16-q);S(a,32,0,1)
   if a!=sorted(a):return 0
 return 1 if(ak and al==0 and am==0 and ch and dh and(c0,c1)==(5,500)and(d0,d1)==(3,888))else 0
ao=aO()
def run_trial(aQ):
 st=[int.from_bytes(hashlib.sha256(aQ.encode("ascii")).digest()[:8],"big")]
 c0,c2,c3=rng(st),rng(st),rng(st)
 b0=[0]*16;b0[10]=c3;b0[11]=c0;b0[12]=X((-c0)&M);b0[13]=c2;b0[14]=0x80000000;b0[15]=0
 for i in(9,8,7,6):b0[i]=(-s0(b0[i+1]))&M
 for i in(5,4,3,2,1):b0[i]=(-b0[i+9]-s0(b0[i+1]))&M
 b0[0]=(-s1(b0[14])-b0[9]-s0(b0[1]))&M
 U=V=0;J=[];ap=[]
 for _ in range(16):
  b0[14]=rng(st);b0[5]=(-b0[14]-s0(b0[6]))&M
  for i in(4,3,2,1):b0[i]=(-b0[i+9]-s0(b0[i+1]))&M
  b0[0]=(-s1(b0[14])-b0[9]-s0(b0[1]))&M
  H=rng(st)&0xFFF00000;b0[15]=H;A=b0+[0]*25;D(A)
  if A[16]or A[18]or A[20]or A[22]!=H or A[27]!=s1(A[25]):U+=1
  a,b,c,d,e,f,g,h=B(IV,A,0,40)
  se=(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)));ce=g^(e&(f^g));sa=(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)));aq=b^((a^b)&(c^b))
  aR=((h&KM)+(se&KM)+(ce&KM)+(A[40]&KM)+(sa&KM)+(aq&KM))&KM
  t1=(h+se+ce+K[40]+A[40])&M;t2=(sa+aq)&M
  cv=((IV[0]+((t1+t2)&M))&M,(IV[1]+a)&M,(IV[2]+b)&M,(IV[3]+c)&M,(IV[4]+((d+t1)&M))&M,(IV[5]+e)&M,(IV[6]+f)&M,(IV[7]+g)&M)
  J.append(cv);ap.append(cv[0])
  if aR!=((cv[0]-aD)&KM):V+=1
 ar=16-len(set(J));at=16-len(set(ap));au=0;p8=POP8
 for i in range(16):
  ci=J[i]
  for j in range(i+1,16):
   cj=J[j]
   for t in range(8):dv=ci[t]^cj[t];au+=p8[dv&255]+p8[(dv>>8)&255]+p8[(dv>>16)&255]+p8[dv>>24]
 av=round(au/120.0,4)
 cs=[rng(st)&KM for _ in range(64)];ds=[rng(st)&KM for _ in range(64)]
 tk=cs[0];cs[1]=cs[2]=tk;ds[17]=tk;ds[3]=tk
 aw=sum(1 for x in cs for y in ds if x==y)
 cp=sorted(((k<<12)|i)for i,k in enumerate(cs))
 dp=[((k<<11)|i)for i,k in enumerate(ds)];Q(dp,64,11)
 L=cp+[(((v>>11)<<12)|(1<<11)|(v&2047))for v in dp];S(L,128,12,1)
 ax=sum(1 for i in range(1,64)if(dp[i-1]>>11)>(dp[i]>>11))
 ay=sum(1 for i in range(1,128)if(L[i-1]>>12)>(L[i]>>12))
 E=0;w0=w1=w2=w3=0xFFFFFFFF
 for vi in L:
  ki=vi>>12;ti=(vi>>11)&1
  if w0!=0xFFFFFFFF and ki==(w0>>12)and ti!=((w0>>11)&1):E+=1
  if w1!=0xFFFFFFFF and ki==(w1>>12)and ti!=((w1>>11)&1):E+=1
  if w2!=0xFFFFFFFF and ki==(w2>>12)and ti!=((w2>>11)&1):E+=1
  if w3!=0xFFFFFFFF and ki==(w3>>12)and ti!=((w3>>11)&1):E+=1
  w3=w2;w2=w1;w1=w0;w0=vi
 az=abs(aw-E)
 C=[rng(st)for _ in range(16)];l=c41(IV,b0);ws=C+[0]*25;G=B(l,ws,0,15);aA=C[15]
 pa=Z(l,ws,G,aA);ma=struct.pack(">32I",*(b0+C)).hex();mb=None
 for aS in range(1,16):
  C[15]=(aA^aS)&M
  if Z(l,ws,G,C[15])==pa:mb=struct.pack(">32I",*(b0+C)).hex();break
 aB=1 if((0x09fe0000|0xf0000000)==0xf9fe0000 and (0x09fe0000&0xf0000000)==0 and ((s0((0xbd2c292d+0xeeffe000)&M)-s0(0xbd2c292d))&M)==((-0xf9fe0000)&M))else 0
 ok=1 if(ag and ah and ao and aB and U==0 and V==0 and ax==0 and ay==0 and az==0 and ar==0 and at==0 and abs(av-128.0)<20.0)else 0
 return(ma if(mb and ok)else None),(mb if ok else None),{"s12_k5_ok":ag,"c1z_bad":U,"lo21_bad":V,"mrg_err":ay,"miss":az,"m2_ok":aB,"k23_ok":ao,"w25_ok":ah,"cv1_col":ar,"a0_col":at,"all_ok":ok}
def aT(tr):
 nb=4096;nt=len(tr);kb=min(nt,8);bt=[0]*256;bp=[0]*256;hw=p1=p2=r1=r2=0;p8=POP8
 for j in range(kb):
  st=[int.from_bytes(hashlib.sha256(("H10|"+tr[j*nt//kb]["seed"]).encode()).digest()[:8],"big")]
  c0,c2,c3=rng(st),rng(st),rng(st);b=[0]*16;b[10]=c3;b[11]=c0;b[12]=X((-c0)&M);b[13]=c2;b[14]=rng(st)
  for i in(9,8,7,6):b[i]=(-s0(b[i+1]))&M
  for i in(5,4,3,2,1):b[i]=(-b[i+9]-s0(b[i+1]))&M
  b[0]=(-s1(b[14])-b[9]-s0(b[1]))&M;w=b+[0]*25;D(w);s=B(IV,w,0,15);wb=rng(st)&0xFFF00000;d1={};d2={};q1={};q2={}
  for ct in range(nb):
   u=wb^((ct^(ct>>1))<<20);w[15]=u
   for i in range(17,41):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
   a=B(s,w,15,41);cv=tuple((IV[i]+a[i])&M for i in range(8))
   if ct==0 and cv!=c41(IV,b[:15]+[u]):return{"h10_u_ok":0,"h10_chi2":-1}
   v=cv[0];bt[v&255]+=1;k=v&4095;d1[k]=d1.get(k,0)+1;k=v&65535;d2[k]=d2.get(k,0)+1
   rc=rng(st);k=rc&4095;q1[k]=q1.get(k,0)+1;k=rc&65535;q2[k]=q2.get(k,0)+1
   for wi,wv in enumerate(cv):
    o=wi<<5;hw+=p8[wv&255]+p8[(wv>>8)&255]+p8[(wv>>16)&255]+p8[wv>>24]
    for bi in range(32):bp[o+bi]+=(wv>>bi)&1
  for d,W in((d1,0),(d2,1),(q1,2),(q2,3)):
   z=sum(v*(v-1)>>1 for v in d.values())
   if W==0:p1+=z
   elif W==1:p2+=z
   elif W==2:r1+=z
   else:r2+=z
 n=kb*nb;eb=n/256;c2=sum((x-eb)**2/eb for x in bt);hm=hw/n;mz=max(abs(x-.5*n)/(.5*n**.5)for x in bp)
 e1=kb*nb*(nb-1)/8192;e2=e1/16;a1,a2,x1,x2=p1/e1,p2/e2,r1/e1,r2/e2;t1,t2=(.12,.28)if kb>=4 else(.25,.65)
 ok=int(140<=c2<=400 and abs(hm-128)<1 and mz<=5.5 and abs(a1-1)<=t1 and abs(a2-1)<=t2 and abs(a1-x1)<=t1*1.4 and abs(a2-x2)<=t2*1.4)
 return{"h10_chi2":round(c2,2),"h10_maxz":round(mz,3),"h10_c12r":round(a1,4),"h10_c16r":round(a2,4),"h10_u_ok":ok}
def main():
 tr=json.loads(sys.stdin.read())["trials"];h=aT(tr);aC=[]
 for it in tr:
  ma,mb,ob=run_trial(it["seed"]);ob.update(h);ok=int(ob["all_ok"]and h["h10_u_ok"]);ob["all_ok"]=ok
  aC.append({"trial":it["trial"],"message_a_hex":ma if ok else None,"message_b_hex":mb if ok else None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":aC},separators=(",",":")))
if __name__=="__main__":main()
