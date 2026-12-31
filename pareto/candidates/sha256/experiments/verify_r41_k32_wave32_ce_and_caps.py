import json,math,random,struct,sys
def aR(sb,ti):
 q=struct.unpack('>4Q',((sb+struct.pack('>Q',ti)+b'\xba|3A')*4)[:32])
 s=(q[0]^q[1]^q[2]^q[3]^ti*0x9e3779b97f4a7c15^0x4269ba7c00003341)&((1<<64)-1)
 return [s or 0x9e3779b97f4a7c15]
def E(st):
 st[0]=st[0]+0x9e3779b97f4a7c15&((1<<64)-1);z=st[0]
 z=(z^z>>30)*0xbf58476d1ce4e5b9&((1<<64)-1);z=(z^z>>27)*0x94d049bb133111eb&((1<<64)-1)
 return z^z>>31
def ls15(n=0):
 s=p=1
 while True:
  s=(s>>1)|(((s^(s>>1))&1)<<14)
  if n and p==n:return s
  if not n and (s==1 or p>40000):return p
  p+=1
def oc_sim(m,z,mk):
 a=mk[:];c={}
 def bd(b,sz,i):
  c[i]=sum(a[b:b+sz])
  if sz>1:h=sz>>1;bd(b,h,i<<1);bd(b+h,h,i<<1|1)
 bd(0,m,1);zs={1:z};sz=m;bs=1
 while sz>1:
  h=sz>>1
  for j in range(bs):i=bs+j;zb=zs[i];mL=c[i<<1];zs[i<<1]=zb&h-1;zs[i<<1|1]=zb+mL&h-1
  sz=h;bs<<=1
 st=1
 while st<m:
  nn=m//(st<<1)
  for j in range(nn):
   i=nn+j;b=j*(st<<1);zb=zs[i];mL=c[i<<1];zR=zb+mL&st-1;sw=int(zb+mL&st!=0)
   for q in range(st):
    if int(q>=zR)^sw:a[b+q],a[b+q+st]=a[b+q+st],a[b+q]
  st<<=1
 k=sum(mk);return int(all(a[i]==int((i-z)%m<k)for i in range(m)))
def nz_sim(hb,kb):
 v0=0xffffffff;a0=[v0]
 for lv in range(hb):
  k0=kb[hb-1-lv];sp=1<<lv
  for q in range(sp,0,-1):
   i=q-1;x0=a0[i];r0=x0&k0
   if len(a0)<sp<<1:a0+=[0]*sp
   a0[i<<1]=x0^r0;a0[i<<1|1]=r0
 nz=sum(1<<h for h in range(1<<hb)if a0[h]);ok=1
 for h in range(1<<hb):
  m=v0
  for b in range(hb):m&=(kb[b] if h>>b&1 else ~kb[b])&v0
  ok&=((nz>>h)&1)==int(m!=0)
 return ok
def bexc(n,p,cap):
 mu=n*p;lp,lq=math.log(p),math.log1p(-p);ln1=math.lgamma(n+1);ts=[];mx=-1e300
 for k in range(cap+1,min(n,cap+250)+1):
  v=math.log(k-cap)+ln1-math.lgamma(k+1)-math.lgamma(n-k+1)+k*lp+(n-k)*lq
  ts.append(v);mx=max(mx,v)
  if k>mu+1 and len(ts)>5 and v<mx-40:break
 return 0. if not ts else math.exp(mx)*sum(math.exp(x-mx)for x in ts)/mu
def psf(a,R):
 t=max(400,int(8*a**.5)+200);l=math.log(a);u=m=-a+R*l-math.lgamma(R+1);s=[u]
 for k in range(R+1,R+t):
  u+=l-math.log(k);s.append(u);m=max(m,u)
  if a<k and u<m-35:break
 return min(1.,math.exp(m)*sum(math.exp(x-m)for x in s))
SP=int(ls15(0)==32767 and ls15(52)==0x1E0);OV=sum(bexc(3328,1/(1<<j),4096>>j)for j in range(1,6+1))
M,K,L=7168,3328,1<<28;A=K*M/float(1<<23);AE=A*(1+(M-1)/float(1<<23))*(1+(K-1)/float(1<<23))
MU,F,HR=5850.0,32.070698,8.5309657559e-05;V=MU*F;D=M-MU
LB=-math.expm1(-MU*(1-.5*HR*F)*HR)-HR*math.exp(-HR*M)*.5*((V+D*D)**.5-D)
AX=psf(A,21+1);AD=psf(AE,20+1);DF=1+(M*(M-1)/2*K+K*(K-1)/2*M)/2**46/A
AY=psf(L*M*K/2**32,1496752+1);AG=psf(L*A,763494664+1);AH=psf(L*AE*DF,764928074+1)
TP=64*psf(M/64.,192+1);S1=psf(M*(1-(1-1/8192)**K),2636+1);S2=psf(M*(1-(1-1/65536)**K),451+1)
BI=psf(K/(1<<12),11+1);RD=psf(A,14+1);LO=1e-6+AX+AD+AY+AG+AH+TP+S1+S2+BI+RD
AS=int(all(359329484097296002+t*313201577101717667840*3861101083849914+o*9*140671125+(o*9+L-1)//L*136892578759287<=120930294882444983580741417573539643392 and o<1<<96 for t,o in((17,78994010883608442261332291255),(99,951735071936928521678285181))))
AM=int(AS and abs(LB-0.390880)<1e-5 and 0.391145>=.391 and TP<5e-7 and AX<1e-9 and AD<1e-10 and max(AY,AG,AH)<2e-6 and max(S1,S2,RD)<1e-6 and BI<1e-8 and LO<5e-5 and OV<.004)
R9=(22683, 24200, 80100, 263600, 14900, 21000, 627100, 2666300, 28810548);RK=int(all((c*127+4095)>>12<<12>=c*127 for c in R9)and len(R9)==9)
def rt(sb,ti):
 st=aR(sb,ti);z=E(st)&63;mk=[E(st)>>i&1 for i in range(64)];oc=oc_sim(64,z,mk)
 if ti==0:oc&=all(oc_sim(32,k&31,[k*7>>j&1 for j in range(32)])for k in range(16))
 nz=nz_sim(5,[E(st)&0xffffffff for _ in range(5)])
 rg=random.Random(st[0]^ti);gm=int(sum(-math.expm1(-HR*min(M,rg.gammavariate(MU/F,F)))for _ in range(2500))/2500>=LB-.015)
 bk=[0]*64;lf=set();l1=set();l2=set();tb=[0]*(1<<12)
 for _ in range(K):v=E(st)&0x7fffff;lf.add(v>>10);l1.add(v>>7);l2.add(v);tb[v&((1<<12)-1)]+=1
 s1=s2=nh=0
 for _ in range(M):
  v=E(st)&0x7fffff;bk[v>>17]+=1
  if v>>10 in lf:
   s1+=1
   if v>>7 in l1:
    s2+=1
    if v in l2:nh+=1
 mb=max(bk);mi=max(tb);ok=int(mb<=192 and s1<=2636 and s2<=451 and mi<=11 and nh<=14)
 return{'inv_ok':int(SP and oc and nz),'rem9_ring_ok':RK,'laplace_ok':int(gm and AM),'obs_max_bkt':mb,'obs_st1':s1,'obs_st2':s2,'obs_max_bi':mi,'obs_hits':nh,'obs_caps_ok':ok,'ovf_ub':round(OV,6),'tape_tail64':round(TP,14),'r_dc_tail':round(RD,12),'laplace_lb':round(LB,6),'l_other':round(LO,9),'h11_ok':AM,'complete':int(SP and oc and nz and RK and gm and ok and AM)}
def main():
 o=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
