import base64 as B64,hashlib as H,json as J,struct as S,sys,zlib as Z64;M=4294967295;Q=(1<<64)-1;B=1<<31;Z=1<<63;at,aj=3430354585,1078214832;ae,ad,U,ab,av,au,ap=285220864,4194172928,2160870016,523767650,4292857856,201046424,2125184640;O=(4292890624,4292882432,4292857856,4292849664);m=(4292890624,4292882432,4292890624,4292882432);V=(4292857856,4292849664,4292857856,4292849664);L,ak=3525450470,2290909891;al=(3965507724+L)&M;aq=(3543513684+L)&M;K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))];RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424);RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4);ao=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824);an=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456);am=(133121,1074135556,128,8781824,4456448)
def F(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
aa={F(v):v for v in ao};I={F(v):v for v in an};ai={F(v):v for v in am}
def S0(x):return((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&M
def S1(x):return((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&M
def s0(x):return((x>>7|x<<25)^(x>>18|x<<14)^(x>>3))&M
def N(w,d):return(s0(w+d&M)-s0(w))&M
ah=S.unpack("<80I",Z64.decompress(B64.b64decode("eNolzDtOw0AQxnHJZZodpbJyksRu8uh4pAjQuoYGjFbKbuFinBxg90wB2hyARwQNXMFOJOAvbfHT92k0M5pVf5pVvzrcO6zpT9jRz3Gmg+oH3zraP+Ce/oZX+hVWmh0+8K7D5Q2u6V/4pN/hVgeHFzzraHmJC3qPjv6IOrfbmNs2imsl5ULEzUT8xIgvTd6UIWUf8uaELVpmrUm5YG9mxE24K/lRxpQ9f0+xdhupnYq3GlPOo7fT6Jtx8E0Ral+YlJ2p/REbKDMNKefsTYO3Y+4KfhSSsuPvUf4BwK+ACQ==")))[32:];AB=sorted(set(aa)|set(I));TR=[(b,0 if(b in I and b in aa)else 1 if b in I else 2,I.get(b,0),aa.get(b,0),tuple(range(b+1,AB[i+1]if i+1<len(AB)else 32)),i+1 if i+1<len(AB)else-1)for i,b in enumerate(AB)];l=sorted(ai);af=[(b,ai[b],tuple(range(b+1,l[i+1]if i+1<len(l)else 32)),i+1 if i+1<len(l)else-1)for i,b in enumerate(l)];R=[(-N(aj^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),U))&M for i in range(8)];W=(0,0,1,2,3,3);ag=(m[0],V[0],m[1],m[2],m[3],V[3]);f=[tuple((W[k],ah[6*fi+k])for k in range(6))for fi in range(8)];AA=int(all(sd!=0 and N(sd,R[fi])==(-O[W[k]]-ag[k])&M for fi in range(8)for k,(_,sd)in enumerate(f[fi])));LF=tuple(((x<<1)&14)|(((x>>3)^(x>>2))&1)for x in range(16))
def ts(k,c):
 A=[*k,c&Q,0,0,0,31]+[0]*11+[Z,0,0,0,0]
 for r in range(12):
  C=[A[x]^A[x+5]^A[x+10]^A[x+15]^A[x+20]for x in range(5)];D=[C[(x+4)%5]^((C[(x+1)%5]<<1|C[(x+1)%5]>>63)&Q)for x in range(5)];Y=[0]*25
  for j in range(25):v=A[j]^D[j%5];n=RH[j];Y[PI[j]]=(v<<n|v>>64-n)&Q if n else v
  for y in range(0,25,5):
   for x in range(5):A[y+x]=Y[y+x]^(~Y[y+(x+1)%5]&Q)&Y[y+(x+2)%5]
  A[0]^=RC[r]
 return A[:21]
def sc(r,a,d):
 o,p,c=d,0,~a&M
 for b in range(32):
  if c>>b&1:o|=(r>>p&1)<<b;p+=1
 return o
gb=lambda w,bp,nb:((w[bp>>6]>>(bp&63))|(w[(bp>>6)+1]<<64-(bp&63)if(bp&63)+nb>64 and(bp>>6)+1<21 else 0))&((1<<nb)-1)
KW=((K[18]+L&M,K[18]+L+B&M),(K[17]+ak&M,K[17]+ak+ae&M))
def mk(w,Y):
 b=Y*148;v,C,g,h,D,s=(sc(gb(w,b,12),4206696149,2996568768),sc(gb(w,b+12,26),571736640,0),sc(gb(w,b+38,19),1353266836,0),sc(gb(w,b+57,29),537133568,0),sc(gb(w,b+86,30),1073742336,1073742336),gb(w,b+116,32));A=[[v,C|33554496,s],[v,C|538182144,s^B]];E=[[g|8389248,h|537133568,D+2147483136&M],[g|8921216,h,D]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   x,y,z=a[r],a[r+1],a[r+2];j=(al if r==0 else a[r-1])-S0(x)-(x&(y|z)|y&z)&M;t.append(j)
   if r<6:a.append((aq if r==0 else e[r-1])-j&M)
   if r<2:p,q,u=e[r],e[r+1],e[r+2];e.append(j-S1(p)-(p&q^(~p&M)&u)-KW[r][k]&M)
 i=[T[k][2]-S1(E[k][2])-(E[k][2]&E[k][3]^(~E[k][2]&M)&E[k][4])-K[16]-ad*k&M for k in(0,1)];d=[A[k][7]-S0(A[k][8])&M for k in(0,1)];c=[T[k][4]-S1(E[k][4])-K[14]&M for k in(0,1)];n=[T[k][3]-S1(E[k][3])-(E[k][3]&E[k][4])-K[15]-U*k&M for k in(0,1)];o=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)];return(i[0],i[1],i[0]-T[0][6]&M,i[1]-T[1][6]&M,n[0],n[1],~E[0][3]&M,~E[1][3]&M,o[0],o[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],ap-c[1]+c[0]+ab+d[1]-d[0]&M,T[0][5],T[1][5],d[0],d[1],c[0],c[1])
def X(o,lo):
 o0,o1,o2,o3,o4,o5,o6,o7,o8,o9,aJ,aK,az,aA,aB,aC,a1,aT,aU,aV,aW,aX,aY=o;ac=~aB&M;aw=~aC&M;hi=[0]*9;q=[0]*9;lf=LF
 def inc(D):
  q[D]+=1;v=lf[lo[D]];lo[D]=v
  if v==1:hi[D]+=1
 def f13(h,j,a,u):
  xL=o0-j&M;xR=o1-j&M;y=o2-j&M;z=o3-j&M;bL=o4-(o6&xL)&M;bR=a-(o7&xR)&M;tL=o8-(aJ&y)&M;tR=o9-(aK&z)&M;aH=bL-h&M;aI=bR-h&M;A=bL-tL-h&M;C=bR-tR-h&M;aG=R[u];aM=aV-(az&(y|A)|y&A)&M;aN=aW-(aA&(z|C)|z&C)&M;aD=aX-(aB&xL^ac&aH)&M;aE=aY-(aC&xR^aw&aI)&M;a0=aA-az-S0(z)+S0(y)-aU+aT+S1(xR)-S1(xL)&M;aO=aE-aN-aG&M;aP=aD-aM&M;aQ=aE-aG&M;aS=aD;mb,mx,lb,lx,rb,re,cb,ce=z&C,z^C,y&A,y^A,xR&aI,~xR&M,xL&aH,~xL&M
  for di,sd in f[u]:
   aZ=(a0+O[di])&M
   def g(ni,w):
    i,v4,ex,x=af[ni];hi[6]+=1;q[6]+=1;cw=w^v4 if w>>i&1 else w
    for _ in 0,1:
     e=((mb^(mx&(aO-cw&M)))+(cb^(ce&(aS-cw&M)))-(lb^(lx&(aP-cw&M)))-(rb^(re&(aQ-cw&M)))-aZ)&M
     if not(e>>i&1):
      for E in ex:
       hi[7]+=1;q[7]+=1
       if e>>E&1:break
      else:
       if x<0:hi[8]+=1;q[8]+=1
       else:g(x,cw)
     cw^=v4
   g(0,sd)
 def ev(c,d,T,r):xL=o0-d&M;xR=o1-d&M;y=o2-d&M;z=o3-d&M;bL=o4-(o6&xL)&M;bR=T-(o7&xR)&M;tL=o8-(aJ&y)&M;tR=o9-(aK&z)&M;aL=bL-tL-c&M;aR=bR-tR-c&M;eL=bL-c&M;eR=bR-c&M;return((aA&(z|aR)|z&aR)-(az&(y|aL)|y&aL)+(aB&xL^ac&eL)-(aC&xR^aw&eR)-r)&M
 def dfs(ni,h,j,a,p,f6,Y,u,n):
  i,k,v5,v6,ex,x=TR[ni];mm=M
  if i==6:
   t=j^v6 if j>>6&1 else j;s=h^v5 if h>>6&1 else h
   for nf in 0,1:
    inc(0);r=p-192&mm if nf else p;ax=s^578813952 if nf else s;d=t
    for _ in 0,1:
     c=ax
     for _ in 0,1:
      e=ev(c,d,a,r)
      if not(e>>6&1):
       for E in ex:
        inc(3)
        if e>>E&1:break
       else:dfs(x,c,d,a,r,nf,Y,u,n)
      c^=v5
     d^=v6
  elif i in(9,11,20,21):
   if i==21:
    inc(1);c=(h^v5 if h>>21&1 else h)&~16777216
    for _ in 0,1:
     b0=((c>>12)^(c>>21)^1)&1;s=c|(b0<<24);T=a+(b0<<25)&mm;r=p+(b0<<25)&mm;aF=j^(b0<<31)
     if not(ev(s,aF,T,r)>>21&1):dfs(x,s,aF,T,r,f6,Y,u,n|b0)
     c^=v5
   else:
    if i==20:inc(2);inc(4)
    t=j^v6 if j>>i&1 else j;dd=7340032 if Y else 4287627264
    for b in 0,1:
     if i in(9,11):inc(2)
     if i==9:r=p+26214912&mm if b else p;T=a;c=h^2751463424 if b else h;d=t;ns,ay,nb=b,u,n
     elif i==11:r=p+dd&mm if b else p;T=a;c=h^603981824 if b else h;d=t;ns,ay,nb=Y,(f6<<2)|(b<<1)|(Y^b),n
     else:r=p+(b<<21)&mm;T=a+(b<<21)&mm;c=h&~1048576|(b<<20);d=t^(b<<23);ns,ay,nb=Y,u,b<<1
     for _ in 0,1:
      if not(ev(c,d,T,r)>>i&1):dfs(x,c,d,T,r,f6,ns,ay,nb)
      d^=v6
  elif k==0:
   inc(0);d=j^v6 if j>>i&1 else j;ax=h^v5 if h>>i&1 else h
   for _ in 0,1:
    c=ax
    for _ in 0,1:
     e=ev(c,d,a,p)
     if not(e>>i&1):
      for E in ex:
       inc(3)
       if e>>E&1:break
      else:dfs(x,c,d,a,p,f6,Y,u,n)
     c^=v5
    d^=v6
  elif k==1:
   inc(1);c=h^v5 if h>>i&1 else h
   for _ in 0,1:
    if i!=27 or((0x5cb5b55c5cf5b55c>>(n<<4))>>((c>>13&1)|((c>>16&1)<<1)|((c>>17&1)<<2)|(((c>>27^c>>10)&1)<<3))&1):
     e=ev(c,j,a,p)
     if not(e>>i&1):
      for E in ex:
       inc(3)
       if e>>E&1:break
      else:dfs(x,c,j,a,p,f6,Y,u,n)
    c^=v5
  else:
   inc(2);d=j^v6 if j>>i&1 else j
   for _ in 0,1:
    if not((i==19 and((d>>19^d>>10)&1))or(i==26 and((d>>16^d>>23^d>>24^d>>26)&1))):
     e=ev(h,d,a,p)
     if not(e>>i&1):
      for E in ex:
       inc(3)
       if e>>E&1:break
      else:
       if x<0:hi[5]+=1;q[5]+=1;f13(h,d,a,u)
       else:dfs(x,h,d,a,p,f6,Y,u,n)
    d^=v6
 dfs(0,aj,at,o5,a1,0,0,0,0);return hi,q
def G(g,ax,e,aw,E,D,rh,dW,yt):
 A,T,C,Y=e&aw,~e&M,g&ax,~g&M;n=[0]*33;n[0]=1
 for i in range(32):
  cu,nx=n[i],0;x,t,r,p,q,o,u=E>>i&1,D>>i&1,C>>i&1,Y>>i&1,A>>i&1,T>>i&1,rh>>i&1
  for s in range(8):
   if cu>>s&1:
    j,h,k=s>>2&1,s>>1&1,s&1
    for w in 0,1:
     c=x-w-j;b=t-w-h;d=(r^(p&(c&1)))-(q^(o&(b&1)))-k
     if d&1==u:nx|=1<<(((c<0)<<2)|((b<0)<<1)|(d<0))
  n[i+1]=nx
  if not nx:return 0,0
 y=[0]*33;y[32]=n[32]
 for i in range(31,-1,-1):
  cu,vn,v=n[i],y[i+1],0;x,t,r,p,q,o,u=E>>i&1,D>>i&1,C>>i&1,Y>>i&1,A>>i&1,T>>i&1,rh>>i&1
  for s in range(8):
   if cu>>s&1:
    j,h,k=s>>2&1,s>>1&1,s&1
    for w in 0,1:
     c=x-w-j;b=t-w-h;d=(r^(p&(c&1)))-(q^(o&(b&1)))-k
     if d&1==u and vn>>(((c<0)<<2)|((b<0)<<1)|(d<0))&1:v|=1<<s;break
  y[i]=v
 if not y[0]:return 0,0
 st=[(0,0,0)]
 for _ in range(4096):
  if not st:return 0,0
  a,s,z=st.pop()
  if a==32:
   if N(z,dW)==yt:return 1,int((((C^(Y&((E-z)&M)))-(A^(T&((D-z)&M))))&M)==rh)
   continue
  j,h,k=s>>2&1,s>>1&1,s&1;x,t,r,p,q,o,u=E>>a&1,D>>a&1,C>>a&1,Y>>a&1,A>>a&1,T>>a&1,rh>>a&1
  for w in 1,0:
   c=x-w-j;b=t-w-h;d=(r^(p&(c&1)))-(q^(o&(b&1)))-k
   if d&1==u:
    ns=((c<0)<<2)|((b<0)<<1)|(d<0)
    if y[a+1]>>ns&1:st.append((a+1,ns,z|(w<<a)))
 return 0,0
def rt(t,u):
 k=S.unpack("<4Q",H.sha256(t+b"r42pl8h8").digest());w=ts(k,u*16);D=[1]*5;a=[0]*9;n=0;A=2;h=(12102138,126533763072,228461119488,521989539840,2415919104,309237645312,57518202028032,938845491167232)
 for E in range(A):
  C,o=X(mk(w,E),D)
  for j in range(9):a[j]+=C[j]
  n+=int(any(o[i]>b for i,b in enumerate(h)))
 d,g,c,e,r,q,p,s=S.unpack("<8I",H.sha256(t+b"dp32"+S.pack(">I",u)).digest());d=0;c=(c&~16843009)|4278124286;v,y,x,z=c&e,~c&M,d&g,~d&M;Y=((x^(z&((r-p)&M)))-(v^(y&((q-p)&M))))&M;o,T=G(d,g,c,e,r,q,Y,s,N(p,s));return{"outers":A,"q_hi":round(a[0]/A,2),"p15_hi":round(a[1]/A,2),"p16_hi":round(a[2]/A,2),"ex1_hi":round(a[3]/A,2),"b20_hi":round(a[4]/A,2),"eq17":round(a[5]/A,2),"f13_p":round(a[6]/A,2),"f13_ex":round(a[7]/A,2),"f14_tot":a[8],"bdet_viol":n,"trips_h10":int(a[8]>128*A or n>0),"rch_exact_ok":o,"rch_miss":1-T,"t8_4d13_ok":AA}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
