import base64,hashlib,json,struct,sys,zlib
M=4294967295;D=2147483648;N=(1<<64)-1;P=[p for p in range(2,175) if all((p%d for d in range(2,p)))];IV=tuple((int(p**0.5%1*(1<<32)) for p in P[:8]));K=tuple((int(p**(1/3)%1*(1<<32)) for p in P))
RCA,RCE,RW16,W15,W14,W4=(189600572,2326069274,2664586116,1060732587,3926154149,2701152137);D15,D14,D13,D12,D11,D10,D9,D4=(4009746432,167903232,2096905856,32874028,4292882432,201570712,1073841215,2198061440)
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=(2719220288,538714112,538181632,571736640,33554496,538182144,532992,512,532480,537133568,2147483136);CG0M,CG0V,CG2M,CG2V,CG4M=(1487475861,271127681,1352733844,270603392,1073742336)
A16,E16=(RCA+RW16&M,RCE+RW16&M);DOM0,DOM1=(1379151958,825774129);IMG=(2117632,2084864,2109440,2076672,4292890624,4292857856,4292882432,4292849664);K6B=(128,1024,4096,65536,8388624,1075838980)
_B=zlib.decompress(base64.b85decode('c-jH*0uTL`6psym#I}hAPj@1r5#TiTEE2lJ);dNHF_llhb*`c?CTxq#$ii$+L%SU<9G~_`G2Twg!k%of@7VrMS4D7|RMBu+TTq^g^ORta&=D%tJE}$~7JwArpv&a8+JOU2F+|thXfOpB7Ctwp4XXwm5PgPRl&gsvcjs_L9`YFY8D@9RT-e6a;rqOoUGy(=FF}Wqj!aN$r{Y#h=B10GZEEh0=+Nyww0(XrUE9_fG5j2!+UQvKvegv&CN&ex`JH%Vj%ivB%9GjGwB6yYDa6#ah^mBdk8S(tyyw{(q&DA-SOVnwKz3549ZLpdA%wn3ZF%XYMlhdQn0BSr5Q1(>Wkc@rDs(cT<tP|-l=Fr;O4>iFa{rA~H*jERFKsxEN#e}6Rv?okT~AgFFm;B2HT#Qc6+T$>(*h8NX{kxgpbhke)30u_Z4>xJd)K!9al;&3UW`m_JkuplRx!b!Z1`s%P1y=BOlv0%uznmz4&taM^CiaaHG@s%;|R@~RS<_*v|%=sU{4<HLPq`x^7j#h<rI<AG|Mh;BBJ`)Nh*wKOVs703?H@}uzkdGM0mH0cP=wTc6-E%92BJu3Dp2}ryMu*=l0kI<wF;KggOCC!Q?+QJNsxBkzvs&uY>f$b|UvGdUGD$PlxGV1BQVMusxvg;ZuqmC<;KzhNgqZ@$&#YH6b@)OV~6U>RH}WQA9mHMEw7%t{-52w+45^h)l*IGK&|ip9-Pag8zBisO4`ZIKi5WgN*O)PRVd}?oG&@2_fvshfEh?<dTNS>ht&Dc?x%$?+XJkfK(<<L2x|oe|Xk8oee~ts5U6=x<w53I7Y@4&iB2-DRyYk=@X5+J(PX#P0`CH$w5c=bXHY@>4kEMO17qW;!6ARX~HE8V!13KGSqc3z<D@A*lJ7SsWTRtYBhO_WIJ{DJUGpOX|$UKF~u{`t0(y3gnL_v6EX@+C_4veLAb3C===qQ->bDD9Bx1'))
S7=tuple((((p[0],p[1],p[2],p[3],W4,p[4],p[5],p[6],p[7],p[8],p[9],p[10],p[11],p[12],W14,W15),(p[0],p[1],p[2],p[3],W4+D4&M,p[4],p[13],p[14],p[15],p[8]+D9&M,p[9]+D10&M,p[10]+D11&M,p[11]+D12&M,p[12]+D13&M,W14+D14&M,W15+D15&M)) for p in (struct.unpack_from('<16I',_B,64*i) for i in range(7))))
U2C=tuple(((v[:8],(0,0,0,0,W4,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,W4+D4&M)+v[15:19]+(v[10]+D9&M,v[11]+D10&M,v[12]+D11&M,v[13]+D12&M,v[14]+D13&M,W14+D14&M,W15+D15&M)) for v in (struct.unpack_from('<19I',_B,448+76*i) for i in range(4))))
rr=lambda x,n:(x>>n|x<<32-n)&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10;CH=lambda e,f,g:e&f^~e&M&g;MJ=lambda a,b,c:a&b^a&c^b&c
d0a=lambda w,d:s0(w+d&M)-s0(w)&M;d1a=lambda w,d:s1(w+d&M)-s1(w)&M
def stp(s,w,k):
 a,b,c,d,e,f,g,h=s;i=h+S1(e)+CH(e,f,g)+k+w&M;j=S0(a)+MJ(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def c40(b,a):
 W=list(a)
 for t in range(16,40):
  W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 s=b
 for r in range(40):
  s=stp(s,W[r],K[r])
 return tuple((b[i]+s[i]&M for i in range(8)))
def v7():
 a=0
 for b,c in S7:
  L,R=(list(b),list(c))
  for t in range(16,40):
   L.append(s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16]&M);R.append(s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16]&M)
  a+=int([t for t in range(40) if L[t]!=R[t]]==[4,6,7,8,9,10,11,12,13,14,15,16,25] and R[16]-L[16]&M==D and (R[25]-L[25]&M==D) and (L[5]==R[5]) and (d0a(L[4],D4)==-D12&M) and (d0a(L[16],D)==-D15&M) and (d1a(L[16],D)==-D11&M))
 return a
def rk(c):
 a=[]
 for v in c:
  for b in a:
   v=min(v,v^b)
  if v:
   a.append(v);a.sort(reverse=True)
 return len(a)
def pf25():
 e=s1(D)==2117632 and s0(D)==285220864 and all((s1(1<<j)==s1(1<<j^D)^2117632 for j in range(32)));d=[sum(((s1(1<<j)>>b&1)<<j for j in range(32))) for b in (21,14,12)];f=[sum(((s0(1<<j)>>b&1)<<j for j in range(32))) for b in (28,24,13)]
 return int(e and rk(d)==3 and (rk(d+f)==6) and ({(1-2*a<<21)+(1-2*b<<14)+(1-2*c<<12)&M for a in (0,1) for b in (0,1) for c in (0,1)}==set(IMG)))
def mk(u):
 a=u[0]&~(CXA|CG0M)&M|(CXA|CG0V);b=u[1]&~M19&M;d=u[2]&~(M20|CG2M)&M|CG2V;e=u[3]&~ME19&M;c=u[4]|CG4M;return ((A16,a,b|A1,u[5],E16,d|E1,e|ME19,c+DE18&M),(A16,a,b|A2,u[5]^D,E16,d|E2,e,c))
def h11_kat(w):
 z=w[:8];v,u,r=(w[8],w[9]&255,w[10]&1048575);y=(DOM0,DOM1,v,w[11],u,r,0,0,0,0,0,0,0,0,0,0);J=(DOM0,DOM1,v,w[11],u,r+1&M,0,0,0,0,0,0,0,0,0,0);A=c40(z,y);L=c40(z,J)
 if A!=c40(z,y) or A==L or y[:2]==IV[:2]:
  return 0
 O,Q,R,S,T,B=A[:6];a=O&~(CXA|CG0M)&M|(CXA|CG0V);E=Q&~M19&M;d,e=(E|A1,E|A2);F=R&~(M20|CG2M)&M|CG2V;b,c=(F|E1,F|E2);G=S&~ME19&M;h,i=(G|ME19,G);f=T|CG4M;g=f+DE18&M;k=A16-S0(a)&M;p=S1(b)+CH(b,h,g)+K[16]+RW16&M;q=S1(c)+CH(c,i,f)+K[16]+RW16+D&M;l,m=(a&d,a|d)
 n,o=(a&e,a|e)
 for j in (0,1,37,63):
  x=B+j&M;C=x^D;H=k-(l|m&x)&M;I=k-(n|o&C)&M;s=A16-S0(a)-MJ(a,d,x)&M;t=A16-S0(a)-MJ(a,e,C)&M
  if H!=s or I!=t or H-p&M!=s-S1(b)-CH(b,h,g)-K[16]-RW16&M or (I-q&M!=t-S1(c)-CH(c,i,f)-K[16]-RW16-D&M):
   return 0
 return 1
def chk(n):
 e=struct.unpack('>22I',hashlib.shake_256(bytes.fromhex(n)).digest(88));f=e[:16];a=IV
 for r in range(15):
  a=stp(a,f[r],K[r])
 W=list(f);h=stp(a,W[15],K[15])
 for r in range(16,40):
  W.append(s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16]&M);h=stp(h,W[r],K[r])
 g=int(tuple((IV[i]+h[i]&M for i in range(8)))==c40(IV,f));u=e[16:];j=s1(u[0]);k=d1a(u[0],D);d=int(k==(1-2*(j>>21&1)<<21)+(1-2*(j>>14&1)<<14)+(1-2*(j>>12&1)<<12)&M and k in IMG);b,c=mk(u);l=stp(b,e[0],K[17]);m=stp(c,e[0],K[17])
 return (g,int(S0(b[0])+MJ(*b[:3])&M==S0(c[0])+MJ(*c[:3])&M and l[4]-l[0]&M^m[4]-m[0]&M==D),d,h11_kat(e))
def v15c():
 q,G=(235644532,134259280);p=[i for i in range(32) if not q>>i&1 and i not in (29,31)];g=int(len(p)==16)
 for t in range(256):
  w=0
  for i in range(32):
   if q>>i&1:
    H=G>>i&1^1
   elif i==29:
    H=w>>8&1^1
   elif i==31:
    H=w>>20&1
   else:
    j=p.index(i);H=t>>(j&7)&1 if j<8 else t*13+i>>3&1
   w|=H<<i
  y=d0a(w,D12)+D11&M
  if not any((y+im&M==0 for im in IMG)):
   g=0
 s=[];h=W15;Q,S=(-D14&M,-D10&M);e=0;O=(K6B[0],K6B[1],K6B[0],K6B[2],K6B[0],K6B[1],K6B[0],K6B[3],K6B[0],K6B[1],K6B[0],K6B[2],K6B[0],K6B[1],K6B[0],0)
 for X in range(4):
  if X:
   h^=K6B[4] if X&1 else K6B[5]
  for j in range(16):
   s.append(h);e+=int(d0a(h,D15)!=Q or d1a(h,D15)!=S)
   if j<15:
    h^=O[j]
 z=int(len(set(s))==64 and rk(K6B)==6 and (CG0M&CXA==0) and (CG2M&M20==0) and (e==0));E=0
 for s4,wl,wr in U2C:
  L=R=s4
  for r in range(4,15):
   L=stp(L,wl[r],K[r]);R=stp(R,wr[r],K[r])
  a=stp(stp(L,W15,K[15]),RW16,K[16]);d=stp(stp(R,W15+D15&M,K[15]),RW16+D&M,K[16])
  B=a[0]==d[0] and a[1]==d[1] and (a[4]==d[4]) and (a[1]&CG0M==CG0V) and (a[5]&CG2M==CG2V) and (d[7]&CG4M==CG4M) and (a[0]-RW16&M==RCA) and (a[4]-RW16&M==RCE) and (a[2]^d[2]==M19) and (a[5]^d[5]==M20) and (a[7]-d[7]&M==DE18);F=0
  for Z in s:
   o=stp(L,Z,K[15]);u=stp(R,Z+D15&M,K[15])
   if o[0]==u[0] and o[0]&CXA==CXA and (o[4]^u[4]==M20):
    A=stp(o,0,K[16]);C=stp(u,D,K[16]);F+=int(A[0]==C[0] and A[4]==C[4])
  E+=int(B and F==64)
 def xb(fr):
  k=ti=0
  for sp in range(32):
   ti+=(2 if sp in fr else 3)<<k;k+=sp not in fr
  return ti+(1<<k)
 l=xb({3,5,7,9,10,11,12,14,18,20,21,22,23,24,26,27,28,29,31})+xb({3,5,7,9,10,11,12,13,14,17,18,20,21,22,23,24,26,27,28,29,30,31})+xb({3,5,7,9,10,11,12,13,14,16,17,18,20,21,22,23,24,25,26,27,28,29,30,31});bp=8192;v=[[0]*33,[0]*33];v[0][0]=1
 for b in range(32):
  x=D4>>b&1;J=[[0]*33,[0]*33]
  for n in (0,1):
   W=x^n
   for f in range(33):
    if not v[n][f]:
     continue
    Y=f+(0 if W else 1);ad=(2 if W else 3)<<f;V=v[n][f]-1+ad+1
    for el in (0,1):
     U=el+x+n>>1
     if V>J[U][Y]:
      J[U][Y]=V
  v=J
 T=max((v[c][f]-1+(1<<f) for c in (0,1) for f in range(33) if v[c][f]));I=lambda m:round((1700000000.0-m)**2/(2*(bp*m+bp*(1700000000.0-m)/3)),3);return (g,z,E,bp,l,T,I(1050000000.0),I(1.25*1050000000.0),I(1.5*1050000000.0))
def main():
 p=json.loads(sys.stdin.read());m=[]
 for s in p['trials']:
  k=s['trial'];g,e,b,f=chk(s['seed'])
  if k==0:
   t=v7();j=pf25();a,d,n,r,i,o,q,c,h=v15c()
   l={'hoist_ok':g,'core17_ok':e,'f25_linear_law_ok':b,'h11_ctr_kat_ok':f,'sched7_fips40_ok':t,'f25_partition_ok':j,'f12_aff16_ok':a,'k6_gray64_ok':d,'cg25_u2_ok':n,'b_prime_cap':r,'b_prime_unc':i,'r5_dfs_max_it':o,'bern_tr_1x':q,'bern_tr_125x':c,'bern_tr_15x':h,'all_kat_ok':int(g==1 and e==1 and (b==1) and (f==1) and (t==7) and (j==1) and (a==1) and (d==1) and (n==4) and (r==8192) and (i==137543) and (o==207692541) and (q>=10000.0) and (c>=5000.0) and (h>=500.0))}
  else:
   l={'hoist_ok':g,'core17_ok':e,'f25_linear_law_ok':b,'h11_ctr_kat_ok':f}
  m.append({'trial':k,'message_a_hex':None,'message_b_hex':None,'observations':l})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':m},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
