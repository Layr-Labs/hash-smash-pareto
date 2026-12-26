import base64,bisect,hashlib,json,math,struct,sys,zlib
M=4294967295;N=(1<<64)-1;D=2147483648;RCA,RCE,RW16,W15,W14,W4=(189600572,2326069274,2664586116,1060732587,3926154149,2701152137)
D15,D14,D13,D12,D11,D10,D9,DW4=(4009746432,167903232,2096905856,32874028,4292882432,201570712,1073841215,2198061440)
CXA,CME,CVE,MA19,A1,A2,ME20,E1,E2,ME19,DE18=(2719220288,538714112,538181632,571736640,33554496,538182144,532992,512,532480,537133568,2147483136);CG0M,CG0V,CG2M,CG2V,CG4M=(1487475861,271127681,1352733844,270603392,1073742336)
P=[p for p in range(2,175) if all((p%d for d in range(2,p)))];IV=tuple((int(p**0.5%1*(1<<32)) for p in P[:8]));K=tuple((int(p**(1/3)%1*(1<<32)) for p in P))
_B=zlib.decompress(base64.b85decode('c-jFl0nh$qOCZazy31(s7rOhe*zU^$_4gQT6`5c{#@VmE#ta(5#P}`PGTK6rsXW#GzaBU6RTqCW0$1~V96|mYj`*lA?+w6aF*^)dk3~FwxfEEtT1d-uT%WzUL0i5)%K;p!+Fq0>#-wl*O?!A3Ox->0zS2v0Jrz6PJ?jRg{%OVCb+dyevW;`5;SyjJ7@L~*Ww0QP79=u?92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTNB;FKT'))
RPC=[(v[:8],(0,0,0,0,W4,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,W4+DW4&M)+v[15:19]+(v[10]+D9&M,v[11]+D10&M,v[12]+D11&M,v[13]+D12&M,v[14]+D13&M,W14+D14&M,W15+D15&M)) for v in (struct.unpack_from('<19I',_B,76*i) for i in range(4))]
EXS,EXW=(RPC[0][0],RPC[0][1]+(RW16,));rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:e&f^~e&M&g
mj=lambda a,b,c:a&b^a&c^b&c;d0a=lambda w,d:s0(w+d&M)-s0(w)&M;d1a=lambda w,d:s1(w+d&M)-s1(w)&M
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   A[i]|=(y>>i&1)<<j
 for c in range(32):
  p=next((r for r in range(c,32) if A[r]>>c&1));A[c],A[p]=(A[p],A[c]);I[c],I[p]=(I[p],I[c])
  for r in range(32):
   if r!=c and A[r]>>c&1:
    A[r]^=A[c];I[r]^=I[c]
 a=[sum(((I[r]>>c&1)<<r for r in range(32))) for c in range(32)];T=[]
 for b in range(4):
  d=[0]*256
  for k in range(8):
   f=a[b*8+k];e=1<<k
   for v in range(e):
    d[v|e]=d[v]^f
  T.append(tuple(d))
 return tuple(T)
I0,I1,I2,I3=_mki();s0i=lambda y:I0[y&255]^I1[y>>8&255]^I2[y>>16&255]^I3[y>>24&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 i=h+S1(e)+ch(e,f,g)+k+w&M;j=S0(a)+mj(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def chk(L,R,c,d):
 a=L[7]+S1(L[4])+ch(L[4],L[5],L[6])+c&M;b=R[7]+S1(R[4])+ch(R[4],R[5],R[6])+c&M;return L[3]+a-R[3]-b&M==d and a+S0(L[0])+mj(L[0],L[1],L[2])&M==b+S0(R[0])+mj(R[0],R[1],R[2])&M
def c40(b,a):
 W=list(a)
 for t in range(16,40):
  W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 s=b
 for r in range(40):
  s=stp(*s,W[r],K[r])
 return tuple((b[i]+s[i]&M for i in range(8)))
def r64(a):
 a=a+11400714819323198485&N;z=(a^a>>30)*13787848793156543929&N;z=(z^z>>27)*10723151780598845931&N;return (a,z^z>>31)
def r32(a):
 a,z=r64(a);return (a,z&M)
def _sg():
 g=[[0,0,0,0] for _ in range(33)];g[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  i,l,t,z,A=(RCA>>b&1,RCE>>b&1,CXA>>b&1,CME>>b&1,CVE>>b&1)
  for s in range(4):
   for u in (0,1):
    e=i+u+(s>>1);f=l+u+(s&1)
    if t and e&1!=t or (z and f&1!=A):
     continue
    g[b][s]+=g[b+1][e>>1<<1|f>>1]
 c=[]
 for k in range(4):
  a=8*k;j,m,d,o,p=(RCA>>a&255,RCE>>a&255,CXA>>a&255,CME>>a&255,CVE>>a&255);q=[]
  for s in range(4):
   y=[];w=[];x=[];h=0
   for v in range(256):
    e=j+v+(s>>1);f=m+v+(s&1)
    if e&d==d and f&o==p:
     n=e>>8<<1|f>>8;r=g[a+8][n]
     if r:
      h+=r;y.append(v<<a);w.append(n);x.append(h)
   q.append((h,tuple(x),tuple(y),tuple(w)))
  c.append(tuple(q))
 return tuple(c)
SGC=_sg()
def sw16(b):
 e,f,g,h=SGC;a=bisect.bisect_right
 while True:
  b,c=r64(b);b,d=r64(b);t,p,v,n=e[0];i=a(p,(c&M)*t>>32);w=v[i];s=n[i];t,p,v,n=f[s];i=a(p,(c>>32)*t>>32);w|=v[i];s=n[i];t,p,v,n=g[s];i=a(p,(d&M)*t>>32);w|=v[i];s=n[i];t,p,v,n=h[s];i=a(p,(d>>32)*t>>32);w|=v[i]
  if s0(w)&285220864==0 and s1(w)&2117632==16384:
   return (b,w)
def rrc(b,c,d):
 L=R=tuple(b)
 for r in range(4,16):
  L=stp(*L,c[r],K[r]);R=stp(*R,d[r],K[r])
 L=stp(*L,RW16,K[16]);R=stp(*R,RW16+D&M,K[16])
 a=L[0]==R[0] and L[1]==R[1] and (L[4]==R[4]) and (L[0]-RW16&M==RCA) and (L[4]-RW16&M==RCE) and (L[1]&CXA==CXA) and (L[1]&CG0M==CG0V) and (L[5]&CG2M==CG2V) and (R[7]&CG4M==CG4M) and (L[2]^R[2]==MA19) and (L[3]^R[3]==D) and (L[5]^R[5]==ME20) and (L[6]^R[6]==ME19) and (L[7]-R[7]&M==DE18)
 return (a,(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:])
def mcs(f):
 u=[]
 for _ in range(6):
  f,x=r32(f);u.append(x)
 a=u[0]&~(CXA|CG0M)&M|(CXA|CG0V);b=u[1]&~MA19&M;d=u[2]&~(ME20|CG2M)&M|CG2V;e=u[3]&~ME19&M;c=u[4]|CG4M;return (f,(RCA,a,b|A1,u[5],RCE,d|E1,e|ME19,c+DE18&M),(RCA,a,b|A2,u[5]^D,RCE,d|E2,e,c))
def rsmc(a0):
 q=a0^6002527769781817170;Q=4096;X=(1,512,32,8);Y=float(Q*512*32*8);r=(32505920,0,0,D);g=[];x=y=m=n=d=l=v=0
 for s4,f,wr in RPC:
  I,z,A=rrc(s4,f,wr);v+=int(I);G=f[12]+s0(f[4])&M;F=f[11];E=s1(f[15])+f[10]&M;C=s1(f[14])+f[9]&M;H=f[13]+f[4]&M;c=[]
  for _ in range(Q):
   q,a=sw16(q);q,b=r32(q);L=stp(z[0]+a&M,*z[1:4],z[4]+a&M,*z[5:],b,K[17]);R=stp(A[0]+a&M,*A[1:4],A[4]+a&M,*A[5:],b,K[17])
   if L[0]-R[0]&M!=D or L[4]!=R[4]:
    x+=1;continue
   if chk(L,R,K[18],r[0]):
    c.append((L,R,a,b,0,0,0))
  for o in (1,2,3):
   s=[]
   if not c:
    break
   Z=X[o];U,kc,te=(K[17+o],K[18+o],r[o])
   for L,R,a,b,e,h,j in c:
    for _ in range(Z):
     q,w=r32(q);J=stp(*L,w,U);S=stp(*R,w,U)
     if chk(J,S,kc,te):
      s.append((J,S,a,b,w if o==1 else e,w if o==2 else h,w if o==3 else j))
   c=s
  k=0
  for L,R,a,b,e,h,j in c:
   W=[0]*4+list(f[4:16])+[0]*24;W[3]=h-s1(b)-G&M;W[2]=e-s1(a)-F-s0(W[3])&M;W[1]=b-E-s0(W[2])&M;W[0]=a-C-s0(W[1])&M;W[5]=s0i(j-s1(e)-H&M)
   for t in range(16,40):
    W[t]=s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M
   if W[16:21]!=[a,b,e,h,j]:
    y+=1;continue
   u=True
   for p in (21,22,23):
    L=stp(*L,W[p],K[p]);R=stp(*R,W[p],K[p]);O=stp(*L,0,K[p+1]);T=stp(*R,0,K[p+1])
    if O[0]!=T[0] or O[4]!=T[4]:
     u=False;break
   if not u:
    continue
   L=stp(*L,W[24],K[24]);R=stp(*R,W[24],K[24])
   if tuple((L[i]-R[i]&M for i in range(8)))==(0,0,0,0,0,0,0,D):
    m+=1
   L=stp(*L,W[25],K[25]);R=stp(*R,W[25]+D&M,K[25])
   if L==R:
    n+=1
   for B in range(26,40):
    L=stp(*L,W[B],K[B]);R=stp(*R,W[B],K[B])
   if L==R:
    k+=1;d+=1;l+=int(d1a(W[25],D)==2117632)
  g.append(k/Y)
 V=sum(g)/len(g) if g else 0.0;return {'real_cores_ok':v,'biject_err':y,'smc_bad0':x,'smc_n_final':d,'smc_s25_eq':m,'smc_s26_eq':n,'smc_r40_eq':d,'smc_f25_40r':l,'smc_pool_b':round(-math.log2(V),4) if V>0.0 else 99.0}
def rh12(a8):
 m=a8^5202018425337892864;C=E=B=cj=0;a2,Z,e4,e3,F,a0=EXS[2:]
 for _ in range(16):
  pf=[]
  for _ in range(15):
   m,x=r32(m);pf.append(x)
  m,wb=r32(m)
  for j in range(128):
   k=c40(IV,pf+[wb+j&M]);Y,B0=(k[0],k[1]);e2=a2-S0(Z)-mj(Z,Y,B0)+k[2]&M;a7=EXW[5]+F-e2&M;e1=Z-S0(Y)-mj(Y,B0,k[2])+k[3]&M;T=EXW[4]+a0+ch(e4,e3,F)-e1-ch(e4,e3,e2)&M;V,sb,sc,sd,X,sf,sg,sh=k;S=[]
   for r in range(4):
    u=EXS[3-r]-S0(V)-mj(V,sb,sc)&M;wr=u-sh-S1(X)-ch(X,sf,sg)-K[r]&M;S.append(wr);V,sb,sc,sd,X,sf,sg,sh=stp(V,sb,sc,sd,X,sf,sg,sh,wr,K[r])
   W=S+[T,a7]+list(EXW[6:16])
   for t in range(16,26):
    W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
   G=int(d0a(T,DW4)+D12>>16&15==0);H=int(RCA+W[16]&576==576 and RCE+W[16]&270336==262144);o=int(d1a(W[25],D)==2117632);C+=G;E+=H;B+=o;cj+=int(G and H and o)
 p=[]
 for _ in range(15):
  m,x=r32(m);p.append(x)
 m,wb=r32(m);m,w=r32(m);w&=1048575;a6=w&65535;q=IV
 for r in range(15):
  q=stp(*q,p[r],K[r])
 Q=set();A=I=J=0;U=512;R=((1<<35*U)-1)//((1<<35)-1);l=R*M;i=lambda c:R*(c&M);rm={n:(i((1<<32-n)-1),i((1<<n)-1),32-n) for n in (2,6,7,11,13,17,18,19,22,25)};sh3=i(536870911);sh10=i(4194303)
 def rot(x,n):
  a,b,s=rm[n];return x>>n&a|(x&b)<<s
 y=lambda x:rot(x,2)^rot(x,13)^rot(x,22);z=lambda x:rot(x,6)^rot(x,11)^rot(x,25);a4=lambda x:rot(x,7)^rot(x,18)^x>>3&sh3;a5=lambda x:rot(x,17)^rot(x,19)^x>>10&sh10;O=tuple((i(x) for x in q));L=[i(x) for x in p];kv=[i(K[r]) for r in range(15,40)]
 a3=sum((j<<35*j for j in range(U)))
 for bi in range(128):
  a,b,c,d,e,f,g,h=O;W=L+[i(wb+bi*U&M)+a3&l];u=h+z(e)+(e&f^(l^e)&g)+kv[0]+W[15]&l;t2=y(a)+(a&b^a&c^b&c)&l;a,b,c,d,e,f,g,h=(u+t2&l,a,b,c,d+u&l,e,f,g)
  for r in range(24):
   wn=a5(W[r+14])+W[r+9]+a4(W[r+1])+W[r]&l;W.append(wn);u=h+z(e)+(e&f^(l^e)&g)+kv[r+1]+wn&l;t2=y(a)+(a&b^a&c^b&c)&l;a,b,c,d,e,f,g,h=(u+t2&l,a,b,c,d+u&l,e,f,g)
  for j in range(U):
   aj=a>>35*j&M;v=aj&16777215;I+=aj&65535==a6;J+=aj&1048575==w
   if v in Q:
    A+=1
   else:
    Q.add(v)
 return {'h1_w65k_col24':A,'h1_w65k_hit16':I,'h1_w65k_hit20':J,'h2_f4_cnt':C,'h2_sg_cnt':E,'h2_f25_cnt':B,'h2_joint3_cnt':cj}
def main():
 i=json.loads(sys.stdin.read());j=[]
 for h in i.get('trials',[]):
  d=int(h.get('trial',h.get('trial_index',0)));b=int.from_bytes(hashlib.sha256(f"{h['seed']}:{d}".encode()).digest()[:8],'little')
  if d==0:
   c=rsmc(b);c.update(rh12(b))
  else:
   b,f,g=mcs(b);b,a=sw16(b);b,e=r32(b);L=stp(f[0]+a&M,*f[1:4],f[4]+a&M,*f[5:],e,K[17]);R=stp(g[0]+a&M,*g[1:4],g[4]+a&M,*g[5:],e,K[17]);c={'r17_det_ok':int(L[0]-R[0]&M==D and L[4]==R[4])}
  j.append({'trial':d,'message_a_hex':None,'message_b_hex':None,'observations':c})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':j},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
