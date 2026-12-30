import base64 as B64,hashlib as H,json as J,struct as S,sys,zlib as Z64;M=4294967295;Q=(1<<64)-1;B=1<<31;Z=1<<63;aw,ak=203620352,113279232;ad,ab,R,aa,ay,ax,at=285220864,4194172928,2161361280,523767650,4292857856,201046424,2133606016;N=(4292890624,4292882432,4292857856,4292849664);l=(4292890624,4292882432,4292890624,4292882432);U=(4292857856,4292849664,4292857856,4292849664);G,al=3525450470,2290909891;an=(3965507724+G)&M;au=(3543513684+G)&M;K=[int(p**(1/3)%1*2**32)for p in range(2,80)if all(p%d for d in range(2,int(p**.5)+1))];RC=(2147516555,Z|139,Z|32905,Z|32771,Z|32770,Z|128,32778,Z|2147483658,Z|2147516545,Z|32896,2147483649,Z|2147516424);RH=(0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14);PI=(0,10,20,5,15,16,1,11,21,6,7,17,2,12,22,23,8,18,3,13,14,24,9,19,4);aq=(2097169,2,4,8,32,8388672,128,537919744,512,2147501056,2048,69632,268443648,32768,262144,524288,1048576,4194304,16777216,67108864,1073741824);ap=(1,2,4,8,64,704644096,8392704,8192,65536,131072,2097152,2281701376,268435456);ao=(133121,1074135556,128,8781824,4456448)
def m(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
aj={m(v):v for v in aq};ai={m(v):v for v in ap};ah={m(v):v for v in ao}
def S0(x):return((x>>2|x<<30)^(x>>13|x<<19)^(x>>22|x<<10))&M
def X(x):return((x>>6|x<<26)^(x>>11|x<<21)^(x>>25|x<<7))&M
def s0(x):return((x>>7|x<<25)^(x>>18|x<<14)^(x>>3))&M
def I(w,d):return(s0(w+d&M)-s0(w))&M
ag=S.unpack("<80I",Z64.decompress(B64.b64decode("eNrb4mVyd6ajicPHTLbQe+Xtn3b7iTlvzjcJ+ufF8vF3VPuDb8HTY/8WTYvZf4zt/d+jbP8u126L3+Zk9uOfk1rixerlb35kbX//IW96zOe89thfUexln6tEo3/6Tf/xtUrFe3+d6oudTlOe36w0f7TPbYnr/sTlz74mbbv9uUwsY3OgavDuUpUMieLmCRLFjRMEyhsFILSzgEC5o4BAhSW/QIU1v0SNdT+E/tkvUfMbiJuBuBEo1sgPoZ2B6hz5BcotgfqsgWZYT4DQP4Hm/p5QUN4kUFDeIFBR3DABQjtNqCh2mFBRY9FfUWPVX1BhxQ+hf/AXVPwC4iYgbgCKNfRDaCegOof+imILoD4roBlWAhD6B9DcXwIA4PeOVw==")))[32:];AB=sorted(set(aj)|set(ai))
def am(a,c,d=None):
 o=[]
 for i,b in enumerate(a):
  g=a[i+1]if i+1<len(a)else 32;L=g-b-1;e=i+1 if i+1<len(a)else-1
  if d is None:o.append((b,c[b],L,((1<<(L+1))-1)<<b,1<<b,b+1,(1<<L)-1,e))
  else:o.append((b,0 if(b in c and b in d)else 1 if b in c else 2,c.get(b,0),d.get(b,0),L,((1<<(L+1))-1)<<b,1<<b,b+1,(1<<L)-1,e))
 return tuple(o)
TR=am(AB,ai,aj);ae=am(sorted(ah),ah);O=tuple((-I(ak^(578813952 if i&4 else 0)^(2147485696 if i&2 else 0)^(2751463424 if i&1 else 0),R))&M for i in range(8));V=(0,0,1,2,3,3);af=(l[0],U[0],l[1],l[2],l[3],U[3]);f=tuple(tuple((V[k],ag[6*fi+k])for k in range(6))for fi in range(8));AA=int(all(sd!=0 and I(sd,O[fi])==(-N[V[k]]-af[k])&M for fi in range(8)for k,(_,sd)in enumerate(f[fi])));LF=tuple(((x<<1)&14)|(((x>>3)^(x>>2))&1)for x in range(16));av=tuple(tuple((lambda c,h:[(c,h)]+[(c:=LF[c],h:=h+(c==1))for _ in range(32)])(s,0))for s in range(16))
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
KW=((K[18]+G&M,K[18]+G+B&M),(K[17]+al&M,K[17]+al+ad&M))
def mk(w,L):
 b=L*148;v,C,g,h,D,s=(sc(gb(w,b,12),4206696149,2996568768),sc(gb(w,b+12,26),571736640,0),sc(gb(w,b+38,19),1353266836,0),sc(gb(w,b+57,29),537133568,0),sc(gb(w,b+86,30),1073742336,1073742336),gb(w,b+116,32));A=[[v,C|33554496,s],[v,C|538182144,s^B]];E=[[g|8389248,h|537133568,D+2147483136&M],[g|8921216,h,D]];T=[[],[]]
 for k in 0,1:
  a,e,t=A[k],E[k],T[k]
  for r in range(7):
   x,y,z=a[r],a[r+1],a[r+2];j=(an if r==0 else a[r-1])-S0(x)-(x&(y|z)|y&z)&M;t.append(j)
   if r<6:a.append((au if r==0 else e[r-1])-j&M)
   if r<2:p,q,u=e[r],e[r+1],e[r+2];e.append(j-X(p)-(p&q^(~p&M)&u)-KW[r][k]&M)
 i=[T[k][2]-X(E[k][2])-(E[k][2]&E[k][3]^(~E[k][2]&M)&E[k][4])-K[16]-ab*k&M for k in(0,1)];d=[A[k][7]-S0(A[k][8])&M for k in(0,1)];c=[T[k][4]-X(E[k][4])-K[14]&M for k in(0,1)];n=[T[k][3]-X(E[k][3])-(E[k][3]&E[k][4])-K[15]-R*k&M for k in(0,1)];o=[A[k][6]-S0(A[k][7])-(A[k][7]&A[k][8])&M for k in(0,1)];return(i[0],i[1],i[0]-T[0][6]&M,i[1]-T[1][6]&M,n[0],n[1],~E[0][3]&M,~E[1][3]&M,o[0],o[1],A[0][7]^A[0][8],A[1][7]^A[1][8],A[0][8],A[1][8],E[0][4],E[1][4],at-c[1]+c[0]+aa+d[1]-d[0]&M,T[0][5],T[1][5],d[0],d[1],c[0],c[1])
def W(o,lo):
 o0,o1,o2,o3,o4,o5,o6,o7,o8,o9,aP,aQ,aC,aD,aE,aF,a6,aY,aZ,a0,a1,a2,a3=o;ac=~aE&M;az=~aF&M;hi=[0]*9;p=[0]*9;lf=LF;aN=av;tr=TR;ft=ae
 def inc(i):
  p[i]+=1;v=lf[lo[i]];lo[i]=v
  if v==1:hi[i]+=1
 def chk(e,L,ma,q,sh,me):
  if not(e&ma):p[3]+=L;lo[3],dh=aN[lo[3]][L];hi[3]+=dh;return 1
  if not(e&q):t=(e>>sh)&me;c=(t&-t).bit_length();p[3]+=c;lo[3],dh=aN[lo[3]][c];hi[3]+=dh
  return 0
 def ev(d,h,ne,u):xL=o0-h&M;xR=o1-h&M;D=o2-h&M;E=o3-h&M;bL=o4-(o6&xL)&M;bR=ne-(o7&xR)&M;aL=bL-(o8-(aP&D))-d;aR=bR-(o9-(aQ&E))-d;return((aD&(E|aR)|E&aR)-(aC&(D|aL)|D&aL)+(aE&xL^ac&(bL-d))-(aF&xR^az&(bR-d))-u)&M
 def f13(j,n,a,A):
  xL=o0-n&M;xR=o1-n&M;D=o2-n&M;E=o3-n&M;bL=o4-(o6&xL)&M;bR=a-(o7&xR)&M;tL=o8-(aP&D)&M;tR=o9-(aQ&E)&M;aK=bL-j&M;aM=bR-j&M;T=bL-tL-j&M;Y=bR-tR-j&M;aJ=O[A];aS=a0-(aC&(D|T)|D&T)&M;aT=a1-(aD&(E|Y)|E&Y)&M;aG=a2-(aE&xL^ac&aK)&M;aH=a3-(aF&xR^az&aM)&M;a5=aD-aC-S0(E)+S0(D)-aZ+aY+X(xR)-X(xL)&M;aU=aH-aT-aJ&M;aV=aG-aS&M;aW=aH-aJ&M;aX=aG;q,mx,lb,lx,rb,re,cb,ce=E&Y,E^Y,D&T,D^T,xR&aM,~xR&M,xL&aK,~xL&M
  for di,sd in f[A]:
   a4=(a5+N[di])&M
   def g(ni,w):
    z,v4,L,ma,aO,sh,me,C=ft[ni];hi[6]+=1;p[6]+=1;cw=w^v4 if w&aO else w
    for _ in 0,1:
     e=((q^(mx&(aU-cw)))+(cb^(ce&(aX-cw)))-(lb^(lx&(aV-cw)))-(rb^(re&(aW-cw)))-a4)&M
     if not(e&ma):
      hi[7]+=L;p[7]+=L
      if C<0:hi[8]+=1;p[8]+=1
      else:g(C,cw)
     elif not(e&aO):t=(e>>sh)&me;c=(t&-t).bit_length();hi[7]+=c;p[7]+=c
     cw^=v4
   g(0,sd)
 def dfs(ni,j,n,a,s,f6,s9,A,r):
  z,k,v5,v6,L,ma,q,sh,me,C=tr[ni];mm=M
  if z==6:
   y=n^v6 if n&q else n;x=j^v5 if j&q else j
   for nf in 0,1:
    inc(0);u=s-192&mm if nf else s;aA=x^578813952 if nf else x;h=y
    for _ in 0,1:
     d=aA
     for _ in 0,1:
      if chk(ev(d,h,a,u),L,ma,q,sh,me):dfs(C,d,h,a,u,nf,s9,A,r)
      d^=v5
     h^=v6
  elif z in(9,11,20,21):
   if z==21:
    inc(1);d=(j^v5 if j&q else j)&~16777216
    for _ in 0,1:
     b0=((d>>12)^(d>>21))&1;x=d|(b0<<24);ne=a+(b0<<25)&mm;u=s+(b0<<25)&mm;aI=n^(b0<<31)
     if not(ev(x,aI,ne,u)&q):dfs(C,x,aI,ne,u,f6,s9,A,r|b0)
     d^=v5
   else:
    if z==20:inc(2);inc(4)
    y=n^v6 if n&q else n;dd=7340032 if s9 else 4287627264
    for b in 0,1:
     if z in(9,11):inc(2)
     if z==9:u=s+26214912&mm if b else s;ne=a;d=j^2751463424 if b else j;h=y;ns,aB,nb=b,A,r
     elif z==11:u=s+dd&mm if b else s;ne=a;d=j^603981824 if b else j;h=y;ns,aB,nb=s9,(f6<<2)|(b<<1)|(s9^b),r
     else:u=s+(b<<21)&mm;ne=a+(b<<21)&mm;d=j&~1048576|(b<<20);h=y^(b<<23);ns,aB,nb=s9,A,b<<1
     for _ in 0,1:
      if not(ev(d,h,ne,u)&q):dfs(C,d,h,ne,u,f6,ns,aB,nb)
      h^=v6
  elif k==0:
   inc(0);h=n^v6 if n&q else n;aA=j^v5 if j&q else j
   for _ in 0,1:
    d=aA
    for _ in 0,1:
     if chk(ev(d,h,a,s),L,ma,q,sh,me):dfs(C,d,h,a,s,f6,s9,A,r)
     d^=v5
    h^=v6
  elif k==1:
   inc(1);d=j^v5 if j&q else j
   for _ in 0,1:
    if z!=27 or((0x3aadad3a3aadad3a>>(r<<4))>>((d>>13&1)|((d>>16&1)<<1)|((d>>17&1)<<2)|(((d>>27^d>>10)&1)<<3))&1):
     if chk(ev(d,n,a,s),L,ma,q,sh,me):dfs(C,d,n,a,s,f6,s9,A,r)
    d^=v5
  else:
   inc(2);h=n^v6 if n&q else n
   for _ in 0,1:
    if not((z==19 and((h>>19^h>>10)&1))or(z==26 and((h>>16^h>>23^h>>24^h>>26)&1))):
     if chk(ev(j,h,a,s),L,ma,q,sh,me):
      if C<0:hi[5]+=1;p[5]+=1;f13(j,h,a,A)
      else:dfs(C,j,h,a,s,f6,s9,A,r)
    h^=v6
 dfs(0,ak,aw,o5,a6,0,0,0,0);return hi,p
def F(g,aA,e,az,E,D,Y,dW,yt):
 A,L,C,T=e&az,~e&M,g&aA,~g&M;n=[0]*33;n[0]=1
 for i in range(32):
  cu,nx=n[i],0;x,t,r,p,q,o,u=E>>i&1,D>>i&1,C>>i&1,T>>i&1,A>>i&1,L>>i&1,Y>>i&1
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
  cu,vn,v=n[i],y[i+1],0;x,t,r,p,q,o,u=E>>i&1,D>>i&1,C>>i&1,T>>i&1,A>>i&1,L>>i&1,Y>>i&1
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
   if I(z,dW)==yt:return 1,int((((C^(T&((E-z)&M)))-(A^(L&((D-z)&M))))&M)==Y)
   continue
  j,h,k=s>>2&1,s>>1&1,s&1;x,t,r,p,q,o,u=E>>a&1,D>>a&1,C>>a&1,T>>a&1,A>>a&1,L>>a&1,Y>>a&1
  for w in 1,0:
   c=x-w-j;b=t-w-h;d=(r^(p&(c&1)))-(q^(o&(b&1)))-k
   if d&1==u:
    ns=((c<0)<<2)|((b<0)<<1)|(d<0)
    if y[a+1]>>ns&1:st.append((a+1,ns,z|(w<<a)))
 return 0,0
def rt(t,u):
 k=S.unpack("<4Q",H.sha256(t+b"r42pl8h8").digest());w=ts(k,u*16);D=[1]*5;a=[0]*9;n=0;A=1;h=(12405895, 129709777900, 234195435332, 535091540416, 2528737979, 323154693518, 60117997190343, 981280984741042)
 for E in range(A):
  C,o=W(mk(w,E),D)
  for j in range(9):a[j]+=C[j]
  n+=int(any(o[i]>b for i,b in enumerate(h)))
 d,g,c,e,r,q,p,s=S.unpack("<8I",H.sha256(t+b"dp32"+S.pack(">I",u)).digest());d=0;c=(c&~16843009)|4278124286;v,y,x,z=c&e,~c&M,d&g,~d&M;T=((x^(z&((r-p)&M)))-(v^(y&((q-p)&M))))&M;o,L=F(d,g,c,e,r,q,T,s,I(p,s));return{"outers":A,"q_hi":round(a[0]/A,2),"p15_hi":round(a[1]/A,2),"p16_hi":round(a[2]/A,2),"ex1_hi":round(a[3]/A,2),"b20_hi":round(a[4]/A,2),"eq17":round(a[5]/A,2),"f13_p":round(a[6]/A,2),"f13_ex":round(a[7]/A,2),"f14_tot":a[8],"bdet_viol":n,"trips_h10":int(a[8]>128*A or n>0),"rch_exact_ok":o,"rch_miss":1-L,"t8_4d13_ok":AA}
def main():a=J.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in a]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
