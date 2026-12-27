import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000
P=[p for p in range(2,175)if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32))for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32))for p in P)
CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
A6,E6=(CA+W6)&M,(CE+W6)&M
IM=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
KB=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
_B=zlib.decompress(base64.b85decode("c-jH*0uTL`6psym#I}hAPj@1r5#TiTEE2lJ);dNHF_llhb*`c?CTxq#$ii$+L%SU<9G~_`G2Twg!k%of@7VrMS4D7|RMBu+TTq^g^ORta&=D%tJE}$~7JwArpv&a8+JOU2F+|thXfOpB7Ctwp4XXwm5PgPRl&gsvcjs_L9`YFY8D@9RT-e6a;rqOoUGy(=FF}Wqj!aN$r{Y#h=B10GZEEh0=+Nyww0(XrUE9_fG5j2!+UQvKvegv&CN&ex`JH%Vj%ivB%9GjGwB6yYDa6#ah^mBdk8S(tyyw{(q&DA-SOVnwKz3549ZLpdA%wn3ZF%XYMlhdQn0BSr5Q1(>Wkc@rDs(cT<tP|-l=Fr;O4>iFa{rA~H*jERFKsxEN#e}6Rv?okT~AgFFm;B2HT#Qc6+T$>(*h8NX{kxgpbhke)30u_Z4>xJd)K!9al;&3UW`m_JkuplRx!b!Z1`s%P1y=BOlv0%uznmz4&taM^CiaaHG@s%;|R@~RS<_*v|%=sU{4<HLPq`x^7j#h<rI<AG|Mh;BBJ`)Nh*wKOVs703?H@}uzkdGM0mH0cP=wTc6-E%92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTNS>ht&Dc?x%$?+XJkfK(<<L2x|oe|Xk8oee~ts5U6=x<w53I7Y@4&iB2-DRyYk=@X5+J(PX#P0`CH$w5c=bXHY@>4kEMO17qW;!6ARX~HE8V!13KGSqc3z<D@A*lJ7SsWTRtYBhO_WIJ{DJUGpOX|$UKF~u{`t0(y3gnL_v6EX@+C_4veLAb3C===qQ->bDD9Bx1"));RW=(D9,D0,D1,D2,D3);R3=range(32)
S7=tuple(((*p[:4],W4,*p[4:13],W4_,W5),(*p[:4],(W4+D4)&M,p[4],*p[13:16],*((p[8+j]+RW[j])&M for j in range(5)),(W4_+D4_)&M,(W5+D5)&M))for p in(struct.unpack_from("<16I",_B,64*i)for i in range(7)))
U2=tuple((v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M))for v in(struct.unpack_from("<19I",_B,448+76*i)for i in range(4)))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1=lambda w,d:(s1((w+d)&M)-s1(w))&M
def st(s,w,k):a,b,c,d,e,f,g,h=s;i=(h+S1(e)+CH(e,f,g)+k+w)&M;j=(S0(a)+MJ(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def c4(a,b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=a
 for r in range(40):s=st(s,W[r],K[r])
 return tuple((a[i]+s[i])&M for i in range(8))
def vrng(p):
 f=(1<<64)-1;h=lambda x,k:((x<<k)|(x>>(64-k)))&f
 e=struct.unpack('<8I',hashlib.sha256(bytes.fromhex(p)).digest())
 j=(0x243F6A88,0x85A308D3,0x13198A2E,0x03707344,0xA4093822,0x299F31D0,0x082EFA98,0xEC4E6C89)
 def p1(c):
  s=[j[i]^c[i]for i in range(8)];rw=0x9E3779B9
  for r in range(24):s=st(s,rw,K[r]);rw=(rw+0x85EBCA6B)&M
  a=(s[1]<<32)|s[0];b=(s[3]<<32)|s[2];cc=(s[5]<<32)|s[4];d=(s[7]<<32)|s[6];o1=0;f0=0
  for i in range(256):o=(h((a+d)&f,23)+a)&f;t=(b<<17)&f;cc^=a;d^=b;b^=cc;a^=d;cc^=t;d=h(d,45);o1+=bin(o).count('1');f0=o if i==0 else f0
  return o1,f0
 def p2(c):
  sd=tuple((IV[i]^((0x43483333,0x5032524E,0,0,0,0,0,0)[i])^c[i])for i in range(8))
  return[c4(sd,(i^c[0],c[1],c[2],c[3],c[4],c[5],c[6],c[7],D,0,0,0,0,0,0,256))for i in range(64)]
 o1,f0=p1(e);_,m=p1((e[0]^1,)+e[1:])
 g=p2(e);l=p2((e[0]^1,)+e[1:])
 n=sum(bin(w).count('1')for r in g for w in r)
 return int(7000<o1<9384 and f0!=m and len(set(g))==64 and g[0]!=l[0]and 7000<n<9384)
def v7():
 a=0
 for b,c in S7:
  L,R=list(b),list(c)
  for t in range(16,40):L.append((s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16])&M);R.append((s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16])&M)
  a+=int([t for t in range(40)if L[t]!=R[t]]==[4,*range(6,17),25]and((R[16]-L[16])&M,(R[25]-L[25])&M,L[5],d0(L[4],D4),d0(L[16],D),d1(L[16],D))==(D,D,R[5],-D2&M,-D5&M,-D1&M))
 return a
def rk(c):
 a=[]
 for v in c:
  for b in a:v=min(v,v^b)
  if v:a.append(v);a.sort(reverse=True)
 return len(a)
def pf():
 e=s1(D)==0x205000 and s0(D)==0x11002000 and all(s1(1<<j)==s1((1<<j)^D)^0x205000 for j in R3)
 d=[sum(((s1(1<<j)>>b)&1)<<j for j in R3)for b in(21,14,12)];f=[sum(((s0(1<<j)>>b)&1)<<j for j in R3)for b in(28,24,13)]
 return int(e and rk(d)==3 and rk(d+f)==6 and{(((1-2*a)<<21)+((1-2*b)<<14)+((1-2*c)<<12))&M for a in(0,1)for b in(0,1)for c in(0,1)}==set(IM))
def mk(u):
 q=(u[0]&~(XA|G0)&M)|(XA|V0);a=u[1]&~M9&M;c=(u[2]&~(M0|G2)&M)|V2;d=u[3]&~N9&M;b=u[4]|G4
 return(A6,q,a|A1,u[5],E6,c|E1,d|N9,(b+DE)&M),(A6,q,a|A2,u[5]^D,E6,c|E2,d,b)
def ck(m):
 a=struct.unpack(">22I",hashlib.shake_256(bytes.fromhex(m)).digest(88));b=a[:16];e=IV
 for r in range(15):e=st(e,b[r],K[r])
 W=list(b);s=st(e,W[15],K[15])
 for r in range(16,40):W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M);s=st(s,W[r],K[r])
 l=int(tuple((IV[i]+s[i])&M for i in range(8))==c4(IV,b));u=a[16:];f=s1(u[0]);g=d1(u[0],D)
 k=int(g==((((1-2*((f>>21)&1))<<21)+((1-2*((f>>14)&1))<<14)+((1-2*((f>>12)&1))<<12))&M)and g in IM)
 c,d=mk(u);h=st(c,a[0],K[17]);j=st(d,a[0],K[17])
 return l,int(((S0(c[0])+MJ(*c[:3]))&M)==((S0(d[0])+MJ(*d[:3]))&M)and(((h[4]-h[0])&M)^((j[4]-j[0])&M))==D),k
def vc():
 J,Y=0xE0BA674,0x800A250;o=[i for i in R3 if not((J>>i)&1)and i not in(29,31)];B=int(len(o)==16)
 for t in range(256):
  w=0
  for i in R3:
   Z=(((Y>>i)&1)^1)if(J>>i)&1 else((((w>>8)&1)^1)if i==29 else(((w>>20)&1)if i==31 else((t>>(o.index(i)&7))&1 if o.index(i)<8 else((t*13+i)>>3)&1)))
   w|=Z<<i
  y=(d0(w,D2)+D1)&M
  if not any(((y+S)&M)==0 for S in IM):B=0
 p=[];w=W5;W,X=(-D4_)&M,(-D0)&M;u=0
 for C in range(4):
  if C:w^=KB[4]if C&1 else KB[5]
  for j in range(16):
   p.append(w);u+=int(d0(w,D5)!=W or d1(w,D5)!=X)
   if j<15:w^=KB[(0,1,0,2,0,1,0,3,0,1,0,2,0,1,0)[j]]
 T=int(len(set(p))==64 and rk(KB)==6 and(G0&XA)==0 and(G2&M0)==0 and u==0);H=0
 for V,wl,wr in U2:
  L=R=V
  for r in range(4,15):L=st(L,wl[r],K[r]);R=st(R,wr[r],K[r])
  a=st(st(L,W5,K[15]),W6,K[16]);d=st(st(R,(W5+D5)&M,K[15]),(W6+D)&M,K[16])
  U=((a[0],a[1],a[4])==(d[0],d[1],d[4])and(a[4]&ME)==VE and(a[1]&G0)==V0 and(a[5]&G2)==V2 and(d[7]&G4)==G4 and((a[0]-W6)&M)==CA and((a[4]-W6)&M)==CE and(a[2]^d[2])==M9 and(a[5]^d[5])==M0 and((a[7]-d[7])&M)==DE)
  I=0
  for N in p:
   h=st(L,N,K[15]);s=st(R,(N+D5)&M,K[15])
   if h[0]==s[0]and(h[0]&XA)==XA and(h[4]^s[4])==M0:E=st(h,0,K[16]);G=st(s,D,K[16]);I+=int(E[0]==G[0]and E[4]==G[4])
  H+=int(U and I==64)
 def xb(m):
  k=ti=0
  for sp in range(32):f=(m>>sp)&1;ti+=(2 if f else 3)<<k;k+=not f
  return ti+(1<<k)
 O=xb(0xBDF45EA8)+xb(0xFDF67EA8)+xb(0xFFF77EA8);l=8192;e=[[0]*33,[0]*33];e[0][0]=1
 for b in range(32):
  z=(D4>>b)&1;q=[[0]*33,[0]*33]
  for g in(0,1):
   A=z^g
   for f in range(33):
    if not e[g][f]:continue
    F=f+(not A);x=e[g][f]+((2 if A else 3)<<f)
    for Q in(0,1):
     v=(Q+z+g)>>1
     if x>q[v][F]:q[v][F]=x
  e=q
 xr=max(e[c][f]-1+(1<<f)for c in(0,1)for f in range(33)if e[c][f])
 n=lambda m:round((400000000.0-m)**2/(2*(l*m+l*(400000000.0-m)/3)),3)
 return B,T,H,l,O,xr,n(300000000.0),n(1.1*300000000.0),n(1.25*300000000.0)
def main():
 t=json.loads(sys.stdin.read());o=[]
 for d in t["trials"]:
  l=d["trial"];c,a,b=ck(d["seed"])
  if l==0:
   q=v7();k=pf();p=vrng(d['seed']);j,m,r,h,i,s,e,f,g=vc()
   n={"hoist_ok":c,"core17_ok":a,"f25_linear_law_ok":b,"sched7_fips40_ok":q,"f25_partition_ok":k,"f12_aff16_ok":j,"k6_gray64_ok":m,"cg25_u2_ok":r,"b_prime_cap":h,"b_prime_unc":i,"r5_dfs_max_it":s,"bern_tr_1x":e,"bern_tr_110x":f,"bern_tr_125x":g,"rng_ok":p,"all_kat_ok":int(c==1 and a==1 and b==1 and q==7 and k==1 and j==1 and m==1 and r==4 and h==8192 and i==137543 and s==207692541 and e>=1700.0 and f>=500.0 and g>=90.0 and p==1)}
  else:n={"hoist_ok":c,"core17_ok":a,"f25_linear_law_ok":b}
  o.append({"trial":l,"message_a_hex":None,"message_b_hex":None,"observations":n})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":o},separators=(",",":"))+"\n")
main()
