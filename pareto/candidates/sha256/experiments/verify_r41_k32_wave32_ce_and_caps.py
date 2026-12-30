import json,math,struct,sys
M=4294967295;MC,B,af,D=(96,64,15,31);e=32-af;an=32-D;g=M<<an&M;l=(1<<e)-1&g
def aR(sb,ti):t=(sb+struct.pack('>Q',ti)+b'\xba|3A')*4;q=struct.unpack('>4Q',t[:32]);s=(q[0]^q[1]^q[2]^q[3]^ti*0x9e3779b97f4a7c15^0x4269ba7c00003341)&0xffffffffffffffff;return [s if s else 0x9e3779b97f4a7c15]
def E(st):st[0]=st[0]+0x9e3779b97f4a7c15&0xffffffffffffffff;z=st[0];z=(z^z>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;z=(z^z>>27)*0x94d049bb133111eb&0xffffffffffffffff;return (z^z>>31)&0xffffffffffffffff
def lfsr15_period():
 s=1;p=0
 while True:
  fb=(s^s>>1)&1;s=s>>1|fb<<14;p+=1
  if s==1 or p>40000:return p
def cas_xor_k(a,b,sh):d=a^b;sw=1 if a>>sh>b>>sh else 0;m=d&(0-sw&M);return (a^m,b^m)
def cas_dag_k(a,b,aK,ap):
 aS=32-ap;aq=32-aK;sm=M<<aS&M;a,b=(a&sm,b&sm);d=a^b;gt=a>>aq&1&(d>>aq&1)
 for i in range(aq+1,32):ai,di=(a>>i&1,d>>i&1);gt=gt^di&(ai^gt)
 m=d&(0-gt&M&2147483647);aF=a&b&2147483648;aT=aF^d&2147483648;L=2147483647&sm;return ((a^m)&L|aF,(b^m)&L|aT)
def oe_back_merge(t,mc,b):
 P=1<<math.ceil(math.log2(max(mc,b,2)));ag,aU=(P-mc,P+b);k=P
 while k>0:
  aB,aV=((P<<1)-k,k<<1);s=0 if k==P else k
  while s<aB:
   aW=ag if s<ag else s;aX=min(s+k,max(0,aU-k))
   for v in range(aW,aX):i,j=(v-ag,v+k-ag);t[i],t[j]=cas_xor_k(t[i],t[j],e)
   s+=aV
  k>>=1
def scan_peel3(t,sh,r):
 n=len(t);Q=[];q=0
 while q+1<n:
  R=t[q]
  if R!=M:
   ar,aL=(R>>sh,R&r);j=q+1;at=0
   while j<n and t[j]>>sh==ar:
    kj=t[j]
    if kj!=M and kj&r==aL:at=1;break
    j+=1
   if at:Q.append(R)
  q+=1
 return Q
def J(t,sh,r,aM):
 n=len(t);Q=[]
 for q in range(n-1):
  R=t[q]
  if R==M:continue
  ar,aL=(R>>sh,R&r);sb=1;at=0
  for j in range(1,aM+1):
   if q+j>=n:break
   kj=t[q+j]
   if kj==M:continue
   sb&=int(ar==kj>>sh);at|=sb&int(aL==kj&r)
  if at:Q.append(R)
 return Q
def c(a,R,N=400):
 t=max(N,int(8*a**.5)+200);l=math.log(a);u=m=-a+R*l-math.lgamma(R+1);s=[u]
 for k in range(R+1,R+t):
  u+=l-math.log(k);s.append(u);m=u if u>m else m
  if a<k and u<m-35:break
 e=sum(math.exp(x-m)for x in s)
 if a<k and u>=m-35:r=a/(k+1);e+=math.exp(u-m)*r/(1-r)
 return min(1.,math.exp(m)*e)
def f(ao,R):
 if R<=ao:return 1.0
 return math.exp(R-ao+R*math.log(ao/R))
S=int(lfsr15_period()==32767)
def rt(sb,ti):
 st=aR(sb,ti);T=S;F=0
 for _ in range(32):
  a=E(st)&g;b=E(st)&g
  if cas_xor_k(a,b,e)!=cas_dag_k(a,b,af,D):F+=1
 L=4294841582&g;aY=[268435456+i*17 for i in range(64)]+[L]+[M]*10+[L];y=int(D==32 or (L&1==0 and M&1==1));aO=[268435456+i*17 for i in range(64)]+[L]+[M]*20+[L];Y=[268435456+i*17 for i in range(64)]+[L]+[M]*20;ah=int(y and L in scan_peel3(aY,e,l) and (L not in J(aY,e,l,6)) and (L in scan_peel3(aO,e,l)) and (L not in scan_peel3(Y,e,l)));w=sorted((E(st)&2147483647&g for _ in range(16)));Z=w[ti&15];aa=sorted(w+[Z]);o=int(Z in scan_peel3(sorted(aa+[Z]),e,l));au=sorted((E(st)&2147483647&g for _ in range(MC)));ab=[E(st)&2147483647&g for _ in range(B)];N=au[ti%MC];ab[(ti*19+7)%B]=N;ab.sort(key=lambda x:x>>e);av=au+ab;oe_back_merge(av,MC,B);G=int(all((av[i-1]>>e<=av[i]>>e for i in range(1,len(av)))));aj=int(N in scan_peel3(av,e,l));a0=4;aB=M//a0;U=E(st)&2147483647;c0,c1,c2,c3=(aB,M,M,U);c0=0 if c0>=aB else c0+1
 if c0==0:
  c1=c1+1&M
  if c1==0:
   c2=c2+1&M
   if c2==0:c3=c3+1&M
 aw=int((c0,c1,c2,c3)==(0,0,0,U+1&M));h,ac,K,V,H=(5120,5120,4096,14,23);O=h+K;A=K*h/float(1<<H);ae0=A*(1+(h-1)/float(1<<H))*(1+(K-1)/float(1<<H));ax=c(A,21,64);ad=c(ae0,20,64);e0,e1=(4094.51,3641.00);C=math.exp(-((e0+e1-5123)**2)/(2*(e0*30.2675+e1*34.0985)));W=((e0+e1)*(e0+e1-1)/(2*2**32))**3/6;I=1e-5;aP=f(A,21);aC=f(ae0,20);u=int(C<I and ax<=aP and ad<=aC and W<1e-7);al=C;ae=int(C<1e-5);L=1<<28;df=1+(h*(h-1)/2*K+K*(K-1)/2*h)/2**46/A;ay=c(L*h*K/2**32,1316167,8000);aG=c(L*A*df,671580378,40000);aH=c(L*ae0*df,672318170,40000);aI=(h/2**H)**2/2+(K/2**H)**2/2+1/2**32;eb=O/(1<<V);aJ=c(O-(1<<V)*(1-math.exp(-eb)),2387,250);aQ=sum((math.exp(-eb+k*math.log(eb)-math.lgamma(k+1))*(sum((min(7,k-8-i) for i in range(k-8)))+1) for k in range(9,65)));az=c(L*(1<<V)*aQ,88881,100);aA=1e-6+ax+ad+C+W+ay+aG+aH+aI+aJ+az;X=all((1.0-math.exp(-x*(1.0-Lv))>=1.0-math.exp(-x)-Lv-1e-15 for x in (0.4,0.512,1.0) for Lv in (1e-06,5e-05,0.05)));am=int(C<1e-05 and ax<1e-9 and (ad<1e-10) and (ay<2e-06) and (aG<2e-06) and (aH<2e-06) and (aI<1e-06) and (aJ<3e-06) and (az<2e-06) and (aA<5e-05) and u and ae and X);return{'target_lo16':N&65535,'pert_p_mcap':round(al,12),'lfsr15_ok':T,'cas_dag_ok':int(F==0),'r41r3_10pad_ok':ah,'nc_core_draw_ok':o,'oe_back_sorted_ok':G,'oe_back_hit_ok':aj,'r41r7_rollover_ok':aw,'h11_p_mcap':round(C,12),'h11_ch_mcap':round(I,10),'h11_l_sum':round(aA,9),'h11_chernoff_ok':u,'h11_conc_ok':int(X),'h11_ok':am,'complete':int(T and int(F==0) and ah and o and G and aj and aw and am)}
def main():
 aZ=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])];sys.stdout.write(json.dumps({'schema_version':1,'trials':aZ},separators=(',',':'))+'\n')
if __name__=='__main__':main()
