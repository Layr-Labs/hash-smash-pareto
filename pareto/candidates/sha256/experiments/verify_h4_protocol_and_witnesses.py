import base64,hashlib,json,math,struct,sys,zlib
M=4294967295;N=(1<<64)-1;D=2147483648;P=[p for p in range(2,175) if all((p%d for d in range(2,p)))];K=tuple((int(p**(1/3)%1*(1<<32)) for p in P));IMG=(2117632,2084864,2109440,2076672,4292890624,4292857856,4292882432,4292849664)
RCA,RCE,RW16,W15,W14,W4=(189600572,2326069274,2664586116,1060732587,3926154149,2701152137);D15,D14,D13,D12,D11,D10,D9,D4=(4009746432,167903232,2096905856,32874028,4292882432,201570712,1073841215,2198061440)
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=(2719220288,538714112,538181632,571736640,33554496,538182144,532992,512,532480,537133568,2147483136);CG0M,CG0V,CG2M,CG2V,CG4M=(1487475861,271127681,1352733844,270603392,1073742336)
_B=zlib.decompress(base64.b85decode('c-jFm0nYveiX0TB4GGl%bf+9Q^yl{21?58*euO#!Ou^(oG&}of7Lj4mD6fO`!geC}DtdDs-cN_=UIT`K3$Q()@ZnR68z>4u%7&(c$MN$3JT)OVVN2LF8|qo!Qc*-bK1BTgs;(bkezyj9!-!1AAu@{>te*;@*n<Cg+NkAkB{;#Fi-U~s?oP>Yb?!~boe3fA$%jlAVdRpA$m;X=;CTvnn(qq(Fo0AhPC;-y?tggJIh_qeov1b_?Ycz__Bcky6wdd(!YOuW(CHJ6yFHYB?@iImCdolZ_jFcOg6V~FiAuJnc;ZU?@oB;(3}U$~Au`l;F~E5^LfC3c;;AzhnQAq8i)1@>_dGbwfN8Xw1u?}l(5ol-;e>lzh!ZjjOei}CXhFEG59s^_gx{;RF^ZFC'))
_nw=_B[0];RDW=(D9,D10,D11,D12,D13)
PMW=[(v[:8],(0,0,0,0,W4,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,W4+D4&M)+v[15:19]+tuple((v[10+j]+RDW[j]&M for j in range(5)))+(W14+D14&M,W15+D15&M)) for v in (struct.unpack_from('<19I',_B,1+76*i) for i in range(_nw))]
rr=lambda x,n:(x>>n|x<<32-n)&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3;CH=lambda e,f,g:e&f^~e&M&g;MJ=lambda a,b,c:a&b^a&c^b&c;d0a=lambda w,d:s0(w+d&M)-s0(w)&M
def sm64(x):
 z=x+11400714819323198485&N;z=(z^z>>30)*13787848793156543929&N;z=(z^z>>27)*10723151780598845931&N;return (z^z>>31)&N
def stp(s,w,k):
 a,b,c,d,e,f,g,h=s;i=h+S1(e)+CH(e,f,g)+k+w&M;j=S0(a)+MJ(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def bk(A,E,w,k):
 t=A[3]-S0(A[2])-MJ(A[2],A[1],A[0])&M;A.insert(0,E[3]-t&M);E.insert(0,t-S1(E[2])-CH(E[2],E[1],E[0])-k-w&M);return t
def vwit(f):
 c,a,d=f;L=R=c
 for r in range(4,16):
  L=stp(L,a[r],K[r]);R=stp(R,d[r],K[r])
 L=stp(L,RW16,K[16]);R=stp(R,RW16+D&M,K[16])
 if not (L[0]==R[0] and L[1]==R[1] and (L[4]==R[4]) and (L[0]&CXA==CXA) and (L[1]&CXA==CXA) and (L[1]&CG0M==CG0V) and (L[4]&CME==CVE) and (L[5]&CG2M==CG2V) and (R[7]&CG4M==CG4M) and (L[2]&M19==A1) and (R[2]&M19==A2) and (L[2]^R[2]==M19) and (L[3]^R[3]==D) and (L[5]^R[5]==M20) and (L[6]^R[6]==ME19) and (L[7]-R[7]&M==DE18) and (L[0]-RW16&M==RCA) and (L[4]-RW16&M==RCE)):
  return 0
 b=d0a(a[12],D12)+D11&M;return int(d0a(a[13],D13)+D12&124==0 and any((b+e&15==0 for e in IMG)))
def er(eq,cap=64,mit=4096):
 L,O,Q,S,T,e2,U,e4,X,Y,Z,E2,R=eq;m1,x1,m2,x2,c1,z1,c2,z2=(L&O,L^O,Q&S,Q^S,T&e2,~T&M,U&e4,~U&M);f=[set() for _ in range(33)];f[0].add(2);I=[{} for _ in range(32)]
 for b in range(32):
  n,o,p,q,br,C,E,F,G,r,t,w,x=(v>>b&1 for v in (X,Y,Z,E2,R,m1,x1,m2,x2,c1,z1,c2,z2));tb=I[b];H=f[b+1]
  for s in f[b]:
   y,z,A,B,cq=(s>>5&1,s>>4&1,s>>3&1,s>>2&1,(s&3)-2);c=[]
   for u in (0,1):
    g,h,j,k=(n+u+y,o+u+z,p+u+A,q+u+B);W=(C^E&(g&1))+(w^x&(k&1))-(F^G&(h&1))-(r^t&(j&1))-br+cq
    if W&1==0:
     d=g>>1<<5|h>>1<<4|j>>1<<3|k>>1<<2|(W>>1)+2&3;H.add(d);c.append((u,d))
   if c:
    tb[s]=c
 if not f[32]:
  return []
 l=[set() for _ in range(33)];l[32]=set(f[32])
 for b in range(31,-1,-1):
  J,vb=(l[b+1],l[b])
  for s,c in I[b].items():
   if any((d in J for _,d in c)):
    vb.add(s)
 if 2 not in l[0]:
  return []
 e=[];a=[(0,2,0,0)];V=0
 while a and V<mit and (len(e)<cap):
  V+=1;b,s,i,m=a.pop()
  if b==32:
   e.append(-m&M);continue
  c=I[b].get(s,())
  if i<len(c):
   a.append((b,s,i+1,m));u,d=c[i]
   if d in l[b+1]:
    a.append((b+1,d,0,m>>1|u<<31))
 return e
def lmc(a0,nt=64):
 W=I=F=A=H=E=0;G=1;p,t=(RCA+RW16&M,RCE+RW16&M);O=((16,RW16,RW16+D&M),(15,W15,W15+D15&M),(14,W14,W14+D14&M),(13,0,D13),(12,0,0),(11,0,0),(10,0,0),(9,0,0))
 for S in range(nt):
  J=a0^S*15111065706836454659&N;Z,w1,w2=(sm64(J+1&N),sm64(J+2&N),sm64(J+3&N));o=Z&M&~(CXA|CG0M)|(CXA|CG0V);V=Z>>32&M&~M19;X=w1&M&~(M20|CG2M)|CG2V;Y=w1>>32&M&~ME19;h=w2&M|CG4M;g=w2>>32&M;d=[g,V|A1,o,p];e=[g^D,V|A2,o,p];a=[h+DE18&M,Y|ME19,X|E1,t]
  b=[h,Y,X|E2,t];m={};n={}
  for r,wl,wr in O:
   m[r]=bk(d,a,wl,K[r]);n[r]=bk(e,b,wr,K[r])
  u,v=(d[3]-S0(d[2])&M,e[3]-S0(e[2])&M);q,s=(m[12]-S1(a[6])-K[12]&M,n[12]-S1(b[6])-K[12]&M);f=D4-(s-q-D12)+(v-u)&M;C=(e[2],e[1],d[2],d[1],b[6],b[5],a[6],a[5],b[4]-n[9]&M,a[4]-m[9]&M,b[4],a[4],f);L=er(C,64,4096)
  if L:
   W+=1;I+=len(L);k=e[2]-d[2]-(S0(e[1])-S0(d[1]))-(n[11]-m[11]-(S1(b[5])-S1(a[5]))-D11)&M
   for c in L:
    if MJ(e[2],e[1],b[4]-n[9]-c&M)+CH(a[6],a[5],a[4]-c&M)-MJ(d[2],d[1],a[4]-m[9]-c&M)-CH(b[6],b[5],b[4]-c&M)&M!=f:
     G=0
    F+=int(d0a(c,D13)+D12&15==0);i,j=(a[4]-c&M,b[4]-c&M);w,x=(i-m[9]&M,j-n[9]&M);Q,R=(u-MJ(d[2],d[1],w)&M,v-MJ(e[2],e[1],x)&M);y,z=(q-CH(a[6],a[5],i)&M,s-CH(b[6],b[5],j)&M);B=(e[1],x,d[1],w,b[5],j,a[5],i,z-R-D12&M,y-Q&M,z-D12&M,y,k);l=er(B,32,2048)
    if l:
     A+=1;H+=len(l)
     for T in l:
      U=d0a(T,D12)+D11&M;E+=int(any((U+im&15==0 for im in IMG)))
 return (W,I,F,A,H,E,G)
def lr5(y,np=64):
 a=y^5923718083897808453;j=g=r=s=0
 for w,p,q in PMW:
  k,e,o,v,u=w[3:];t=k+u+S1(e)+CH(e,o,v)+K[4]&M;c,d=(t+p[4]&M,t+q[4]&M);m=q[6]-p[6]&M;f=c^d;x=~f&M;a=a+11400714819323198485&N;b=sm64(a)&M;i=CH(d,e,b)-CH(c,e,b)&M;l=b&f
  for _ in range(np):
   a=a+11400714819323198485&N;n=l|sm64(a)&x;g+=int(CH(d,e,n)-CH(c,e,n)&M!=i);h=d0a(o-n&M,m)+D14&M;r+=int(h&15==0);s+=int(h&255==0);j+=1
 return (j,g,r,s)
def eb(n,d,f,B,a):
 c=d/n;e=(f-d*c)/(n-1);b=math.log(2.0/a);return -math.log2(c-(math.sqrt(2.0*e*b/n)+7.0*B*b/(3.0*(n-1))))
def vh4():
 a=eb(1000000000,15201,153627,32,0.01);b=eb(40000,31665,893903,64,0.025);c=32.0-math.log2(9472)+a+10.9385+15.1591+b+32.003681+0.2;return (round(a,6),round(b,6),round(abs(b-0.501692),12),round(c,6))
def main():
 q=json.loads(sys.stdin.read());h=[]
 for n in q['trials']:
  f=int(n.get('trial',n.get('trial_index',0)));k=int.from_bytes(hashlib.sha256(bytes.fromhex(n['seed'])).digest()[:8],'big');s,t,d,a,o,b,i=lmc(k,64);p,j,e,l=lr5(k,64)
  if f==0:
   c,r,u,m=vh4();v=sum((vwit(w) for w in PMW))
   g={'mini_tids':64,'eq13_hits':s,'eq13_roots':t,'f13_k4_pass':d,'eq12_hits':a,'f12_k4_pass':b,'r5_live_bad':j,'f6_live_k4':e,'swar_dfs_parity_ok':i,'f12_1b_c32_eb99_b':c,'s3_eb975_ucl_b':r,'s3_eb975_err':u,'h4_v18_tot_b':m,'partial_wits_ok':v}
  else:
   g={'mini_tids':64,'eq13_hits':s,'eq13_roots':t,'f13_k4_pass':d,'eq12_hits':a,'eq12_roots':o,'f12_k4_pass':b,'swar_dfs_parity_ok':i,'r5_live_roots':p,'r5_live_bad':j,'f6_live_k4':e,'f6_live_k8':l}
  h.append({'trial':f,'message_a_hex':None,'message_b_hex':None,'observations':g})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':h},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
