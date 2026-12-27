import base64,bisect,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200;P=[p for p in range(2,175)if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32))for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32))for p in P);R3=range(32);RW=(D9,D0,D1,D2,D3)
_B=zlib.decompress(base64.b85decode("c-jHT0XP0+OCZazy31(s7rOhe*zU^$_4gQT6`5c{#@VmE#ta(5#P}`PGTK6rsXW#GzaBU6RTqCW0$1~V96|mYj`*lA?+w6aF*^)dk3~GP(Ag+&^JuvC5N8vxOH0cR>H(9d;vfd)MT!dL!_sb)FVXWWGh7DeAsYz&%MMMxXkK`~gRHbbdX^W$&yv>hjg}KfjcczJgsh={xfEEtT1d-uT%WzUL0i5)%K;p!+Fq0>#-wl*O?!A3Ox->0zS2v0Jrz6PJ?jRg{%OVCb+dyevW;`5;SyjJ7@L~*Ww0QP79=vpjl#@x7zZik1C(m>yo>G5opw)!6IFCuxA!#Phr<2UOzK3qmQ82rIXAXgw*B=<;O)^*rvw{%df;~0i^3>7+h9B=BKaFcAbk>w92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTLH-{H0"))
RC=[(v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M))for v in(struct.unpack_from("<19I",_B,76*i)for i in range(6))]
XS,XW=RC[0][0],RC[0][1]+(W6,);rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1=lambda w,d:(s1((w+d)&M)-s1(w))&M
A=[sum(((s0(1<<j)>>i)&1)<<j for j in R3)for i in R3];I_=[1<<i for i in R3]
for c in R3:
 p=next(r for r in range(c,32)if(A[r]>>c)&1);A[c],A[p]=A[p],A[c];I_[c],I_[p]=I_[p],I_[c]
 for r in R3:
  if r!=c and((A[r]>>c)&1):A[r]^=A[c];I_[r]^=I_[c]
CL=tuple(sum(((I_[r]>>c)&1)<<r for r in R3)for c in R3)
def si(y):
 r=0
 for j in R3:
  if(y>>j)&1:r^=CL[j]
 return r
def st(a,b,c,d,e,f,g,h,w,k):i=(h+S1(e)+ch(e,f,g)+k+w)&M;j=(S0(a)+mj(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def ck(L,R,k,a):l=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;r=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M;return((L[3]+l-R[3]-r)&M)==a and((l+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((r+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def r6(s):s=(s+0x9E3779B97F4A7C15)&N;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return s,z^(z>>31)
r3=lambda s:(lambda a,b:(a,b&M))(*r6(s))
def rv(s,k):
 a=[]
 for _ in range(k):s,x=r3(s);a.append(x)
 return s,a
def zb(b):
 w=[0]*15;w[11:15]=b;w[5]=(-w[14])&M
 for i in range(4,1,-1):w[i]=(-w[i+9]-s0(w[i+1]))&M
 w[1]=(-s0(w[2]))&M;w[0]=(-s1(w[14])-s0(w[1]))&M;a=IV
 for r in range(15):a=st(*a,w[r],K[r])
 return w,a
dp=[[0]*4 for _ in range(33)];dp[32]=[1,1,1,1]
for b in range(31,-1,-1):
 c0,c1,ma,me,ve=(CA>>b)&1,(CE>>b)&1,(XA>>b)&1,(ME>>b)&1,(VE>>b)&1
 for s in range(4):
  for u in(0,1):
   sa,se=c0+u+(s>>1),c1+u+(s&1)
   if(not ma or(sa&1)==ma)and(not me or(se&1)==ve):dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
SG=[]
for k in range(4):
 sh=8*k;ab,eb,mb,nb,vb=(CA>>sh)&255,(CE>>sh)&255,(XA>>sh)&255,(ME>>sh)&255,(VE>>sh)&255;ck_=[]
 for s in range(4):
  vs,ns,ps,ac=[],[],[],0
  for v in range(256):
   sa,se=ab+v+(s>>1),eb+v+(s&1)
   if(sa&mb)==mb and(se&nb)==vb:
    n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
    if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
  ck_.append((ac,tuple(ps),tuple(vs),tuple(ns)))
 SG.append(tuple(ck_))
def sw(s):
 d,e,f,g=SG;c=bisect.bisect_right
 while 1:
  s,a=r6(s);s,b=r6(s);t,p,v,n=d[0];i=c(p,((a&M)*t)>>32);w,q=v[i],n[i]
  t,p,v,n=e[q];i=c(p,((a>>32)*t)>>32);w|=v[i];q=n[i];t,p,v,n=f[q];i=c(p,((b&M)*t)>>32);w|=v[i];q=n[i];t,p,v,n=g[q];i=c(p,((b>>32)*t)>>32);w|=v[i]
  if(s0(w)&0x11002000)==0 and(s1(w)&0x205000)==0x4000:return s,w
def rs(s6):
 s=s6^0x534D433430434F52;p=3072;Q=(1,512,32,8);S=float(p*512*32*8);B=(0x1F00040,0,0,D);k=[];x=y=I=J=H=O=G=0
 for s4,c,wr in RC:
  L=R=tuple(s4)
  for r in range(4,16):L=st(*L,c[r],K[r]);R=st(*R,wr[r],K[r])
  L=st(*L,W6,K[16]);R=st(*R,(W6+D)&M,K[16])
  G+=int((L[0],L[1],L[4])==(R[0],R[1],R[4])and((L[0]-W6)&M)==CA and((L[4]-W6)&M)==CE and(L[1]&(XA|G0))==(XA|V0)and(L[5]&G2)==V2 and(R[7]&G4)==G4 and(L[2]^R[2],L[3]^R[3],L[5]^R[5],L[6]^R[6],(L[7]-R[7])&M)==(M9,D,M0,N9,DE))
  h,j=(CA,)+L[1:4]+(CE,)+L[5:],(CA,)+R[1:4]+(CE,)+R[5:];Y=(c[12]+s0(c[4]))&M;X=c[11];V=(s1(c[15])+c[10])&M;U=(s1(c[14])+c[9])&M;Z=(c[13]+c[4])&M;e=[]
  for _ in range(p):
   s,b=sw(s);s,d=r3(s);L=st((h[0]+b)&M,*h[1:4],(h[4]+b)&M,*h[5:],d,K[17]);R=st((j[0]+b)&M,*j[1:4],(j[4]+b)&M,*j[5:],d,K[17])
   if((L[0]-R[0])&M)!=D or L[4]!=R[4]:x+=1;continue
   if ck(L,R,K[18],B[0]):e.append((L,R,b,d,0,0,0))
  for q in(1,2,3):
   F=[]
   if not e:break
   T=Q[q];C,kc,te=K[17+q],K[18+q],B[q]
   for L,R,b,d,g,m,l in e:
    for _ in range(T):
     s,w=r3(s);n=st(*L,w,C);u=st(*R,w,C)
     if ck(n,u,kc,te):F.append((n,u,b,d,w if q==1 else g,w if q==2 else m,w if q==3 else l))
   e=F
  z=0
  for L,R,b,d,g,m,l in e:
   W=[0]*4+list(c[4:16])+[0]*24;W[3]=(m-s1(d)-Y)&M;W[2]=(g-s1(b)-X-s0(W[3]))&M;W[1]=(d-V-s0(W[2]))&M;W[0]=(b-U-s0(W[1]))&M;W[5]=si((l-s1(g)-Z)&M)
   for t in range(16,40):W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[b,d,g,m,l]:y+=1;continue
   f=1
   for a in(21,22,23):
    L=st(*L,W[a],K[a]);R=st(*R,W[a],K[a]);o=st(*L,0,K[a+1]);v=st(*R,0,K[a+1])
    if o[0]!=v[0]or o[4]!=v[4]:f=0;break
   if not f:continue
   L=st(*L,W[24],K[24]);R=st(*R,W[24],K[24]);I+=tuple((L[i]-R[i])&M for i in range(8))==(0,0,0,0,0,0,0,D)
   L=st(*L,W[25],K[25]);R=st(*R,(W[25]+D)&M,K[25]);J+=L==R
   for a in range(26,40):L=st(*L,W[a],K[a]);R=st(*R,W[a],K[a])
   if L==R:z+=1;H+=1;O+=int(d1(W[25],D)==0x205000)
  k.append(z/S)
 E=sum(k)/len(k)if k else 0.
 return{"real_cores_ok":G,"biject_err":y,"smc_bad0":x,"smc_n_final":H,"smc_s25_eq":I,"smc_s26_eq":J,"smc_f25_40r":O,"smc_pool_b":round(-math.log2(E),4)if E>0 else 99.}
def rh(s6):
 s=s6^0x48314832454D5000;S=T=U=0;a2,L,e4,e3,C,Q=XS[2:];y=512;R=((1<<(35*y))-1)//((1<<35)-1);m=R*M;l=lambda c:R*(c&M)
 X={n:(l((1<<(32-n))-1),l((1<<n)-1),32-n)for n in(2,6,7,11,13,17,18,19,22,25)};s3,Y=l(0x1FFFFFFF),l(0x3FFFFF);k=lambda x,n:((x>>n)&X[n][0])|((x&X[n][1])<<X[n][2])
 I=lambda x:k(x,2)^k(x,13)^k(x,22);J=lambda x:k(x,6)^k(x,11)^k(x,25);Z=lambda x:k(x,7)^k(x,18)^((x>>3)&s3);s1v=lambda x:k(x,17)^k(x,19)^((x>>10)&Y)
 kv=[l(K[r])for r in range(15,40)];ic=sum(((j<<19)&M)<<(35*j)for j in range(y))
 def r512(p5v,s5v,w15b):
  a,b,c,d,e,f,g,h=s5v;W=p5v+[(l(w15b)+ic)&m]
  for r in range(25):
   wn=W[15]if r==0 else(s1v(W[r+13])+W[r+8]+Z(W[r])+W[r-1])&m
   if r:W.append(wn)
   t1_=(h+J(e)+((e&f)^((m^e)&g))+kv[r]+wn)&m;t2_=(I(a)+((a&b)^(a&c)^(b&c)))&m;a,b,c,d,e,f,g,h=(t1_+t2_)&m,a,b,c,(d+t1_)&m,e,f,g
  return a,b,c,d,e,f,g,h
 for _ in range(48):
  s,w=rv(s,4);s,tg=r3(s);tg&=15;V,s5=zb(w);qs=r512([l(x)for x in V],tuple(l(x)for x in s5),0)
  for j in range(y):
   sh=35*j;u=tuple((IV[i]+((qs[i]>>sh)&M))&M for i in range(8));z=((qs[1]>>sh)&15)==tg;H,B0=u[0],u[1]
   e2=(a2-S0(L)-mj(L,H,B0)+u[2])&M;w5=(XW[5]+C-e2)&M;e1=(L-S0(H)-mj(H,B0,u[2])+u[3])&M;w=(XW[4]+Q+ch(e4,e3,C)-e1-ch(e4,e3,e2))&M
   F,sb,sc,sd,G,sf,p,q=u;E=[]
   for r in range(4):t1=(XS[3-r]-S0(F)-mj(F,sb,sc))&M;wr=(t1-q-S1(G)-ch(G,sf,p)-K[r])&M;E.append(wr);F,sb,sc,sd,G,sf,p,q=st(F,sb,sc,sd,G,sf,p,q,wr,K[r])
   o=E+[w,w5]+list(XW[6:16])
   for t in range(16,26):o.append((s1(o[t-2])+o[t-7]+s0(o[t-15])+o[t-16])&M)
   B=((((d0(w,D4)+D2)>>16)&3)==0)and(((CA+o[16])&0x40)==0x40)and(((d1(o[25],D)>>21)&1)==1)
   S+=z;T+=B;U+=z and B
 s,w=rv(s,4);s,t2=r3(s);t2&=0xFFFFF;t1=t2&0xFFFF;V,s5=zb(w);s5v=tuple(l(x)for x in s5);p5v=[l(x)for x in V];s2=set();c2=h6=h0=0
 for bi in range(128):
  b=r512(p5v,s5v,(((bi>>4)<<16)|(((bi&15)*y)<<19))&M)[1]
  for j in range(y):O=(b>>(35*j))&M;v=O&0xFFFFFF;h6+=(O&0xFFFF)==t1;h0+=(O&0xFFFFF)==t2;c2+=v in s2;s2.add(v)
 pe=(S*T)/24576.
 return{"h1_w65k_col24":c2,"h1_w65k_hit16":h6,"h1_w65k_hit20":h0,"h12_draws":24576,"h12_h1_cnt":S,"h12_h2_cnt":T,"h12_joint_obs":U,"h12_obs_over_prod":round(U/pe,4)if pe>0 else 0.}
def main():
 i=json.loads(sys.stdin.read());g=[]
 for it in i.get("trials",[]):
  td=int(it["trial"]);s=int.from_bytes(hashlib.sha256(f"{it['seed']}:{td}".encode()).digest()[:8],"little")
  if td==0:b=rs(s);b.update(rh(s))
  else:
   s,u=rv(s,6);q=(u[0]&~(XA|G0)&M)|(XA|V0);c=u[1]&~M9&M;e=(u[2]&~(M0|G2)&M)|V2;f=u[3]&~N9&M;d=u[4]|G4
   s,a=sw(s);s,h=r3(s);L=st((CA+a)&M,q,c|A1,u[5],(CE+a)&M,e|E1,f|N9,(d+DE)&M,h,K[17]);R=st((CA+a)&M,q,c|A2,u[5]^D,(CE+a)&M,e|E2,f,d,h,K[17])
   b={"r17_det_ok":int(((L[0]-R[0])&M)==D and L[4]==R[4])}
  g.append({"trial":td,"message_a_hex":None,"message_b_hex":None,"observations":b})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":g},separators=(",",":"))+"\n")
main()
