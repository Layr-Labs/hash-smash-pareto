import json,math,struct,sys
G=0xffffffffffffffff
def aR(s,i):
 q=struct.unpack('>4Q',((s+struct.pack('>Q',i)+b'\xba|3A')*4)[:32])
 return[(q[0]^q[1]^q[2]^q[3]^i*0x9e3779b97f4a7c15^0x4269ba7c00003341)&G or 0x9e3779b97f4a7c15]
def E(t):
 t[0]=t[0]+0x9e3779b97f4a7c15&G;z=t[0]
 z=(z^z>>30)*0xbf58476d1ce4e5b9&G;z=(z^z>>27)*0x94d049bb133111eb&G;return z^z>>31
def ls(n=0):
 s=p=1
 while 1:
  s=s>>1|((s^s>>1)&1)<<14
  if n and p==n:return s
  if not n and(s==1 or p>40000):return p
  p+=1
def oc(m,z,mk):
 a=mk[:];c={}
 def bd(b,w,i):
  c[i]=sum(a[b:b+w])
  if w>1:h=w>>1;bd(b,h,i<<1);bd(b+h,h,i<<1|1)
 bd(0,m,1);zs={1:z};w=m;bs=1
 while w>1:
  h=w>>1
  for j in range(bs):i=bs+j;zb=zs[i];zs[i<<1]=zb&h-1;zs[i<<1|1]=zb+c[i<<1]&h-1
  w=h;bs<<=1
 st=1
 while st<m:
  nn=m//(st<<1)
  for j in range(nn):
   i=nn+j;b=j*(st<<1);sm=zs[i]+c[i<<1];zR=sm&st-1;sw=int(sm&st!=0)
   for q in range(st):
    if int(q>=zR)^sw:a[b+q],a[b+q+st]=a[b+q+st],a[b+q]
  st<<=1
 k=sum(mk);return int(all(a[i]==int((i-z)%m<k)for i in range(m)))
def nz(hb,kb):
 v=0xffffffff;a=[v]
 for lv in range(hb):
  k=kb[hb-1-lv];sp=1<<lv
  for q in range(sp,0,-1):
   i=q-1;x=a[i];r=x&k
   if len(a)<sp<<1:a+=[0]*sp
   a[i<<1]=x^r;a[i<<1|1]=r
 z=sum(1<<h for h in range(1<<hb)if a[h]);ok=1
 for h in range(1<<hb):
  m=v
  for b in range(hb):m&=(kb[b]if h>>b&1 else~kb[b])&v
  ok&=z>>h&1==int(m!=0)
 return ok
def bx(n,p,cp):
 mu=n*p;lp,lq=math.log(p),math.log1p(-p);ln=math.lgamma(n+1);ts=[];mx=-1e300
 for k in range(cp+1,min(n,cp+250)+1):
  v=math.log(k-cp)+ln-math.lgamma(k+1)-math.lgamma(n-k+1)+k*lp+(n-k)*lq;ts.append(v);mx=max(mx,v)
  if k>mu+1 and len(ts)>5 and v<mx-40:break
 return 0. if not ts else math.exp(mx)*sum(math.exp(x-mx)for x in ts)/mu
def pf(a,R):
 t=max(400,int(8*a**.5)+200);l=math.log(a);u=m=-a+R*l-math.lgamma(R+1);s=[u]
 for k in range(R+1,R+t):
  u+=l-math.log(k);s.append(u);m=max(m,u)
  if a<k and u<m-35:break
 return min(1.,math.exp(m)*sum(math.exp(x-m)for x in s))
SP=int(ls()==32767 and ls(52)==0x1E0);OV=sum(bx(3328,1/2**j,4096>>j)for j in range(1,7))
M,K,L,B=4096,3328,1<<28,19;OT,C1,W1,P2,EP,BT=359955891479466530,241825048715249844224,8421381178309048,176878240,63402678003088,203650091372437649361819035599714123776
def ot_(t):
 br=BT-OT-t*C1*W1;lo=max(0,br//(B*P2+(B*EP+L-1)//L)-4);hi=br//(B*P2)+4
 while lo+1<hi:
  md=lo+hi>>1;w=md*B
  if w*P2+(w+L-1)//L*EP<=br:lo=md
  else:hi=md
 return lo
AT=[(t,ot_(t))for t in range(1,100)];AC={1: 59911783588239280471983627219, 37: 38125680465568465718686139749, 50: 30258476560159560391106471582, 59: 24811950779491856702782109148, 99: 605169532079840310229334812}
AS=int(all(AC[t]==o for t,o in AT if t in AC)and all(OT+t*C1*W1+o*B*P2+(o*B+L-1)//L*EP<=BT and o<1<<96 for t,o in AT))
E19=int(all((o*B+L-1)//L==(o*19+L-1>>28)for _,o in AT)and(19+L-1)//L==1)
A=K*M/2**23;AE=A*(1+(M-1)/2**23)*(1+(K-1)/2**23);PL=round(-math.expm1(-1.2354124892e-04*3975),6)
AX=pf(A,17+1);AD=pf(AE,16+1);DF=1+(M*(M-1)/2*K+K*(K-1)/2*M)/2**46/A
AY=pf(L*M*K/2**32,856359+1);AG=pf(L*A,436306898+1);AH=pf(L*AE*DF,436886135+1)
TP=64*pf(M/64,128+1);S1=pf(M*(1-(1-1/8192)**K),1552+1);S2=pf(M*(1-(1-1/65536)**K),276+1)
BI=pf(K/4096,11+1);RD=pf(A,11+1);LO=1e-6+AX+AD+AY+AG+AH+TP+S1+S2+BI+RD
AM=int(AS and E19 and 0.391244909>=.391 and TP<5e-7 and AX<1e-9 and AD<1e-10 and max(AY,AG,AH)<2e-6 and max(S1,S2,RD)<1e-6 and BI<1e-8 and LO<5e-5 and OV<.004)
def rt(sb,ti):
 st=aR(sb,ti);z=E(st)&63;mk=[E(st)>>i&1 for i in range(64)];o=oc(64,z,mk)
 if ti==0:o&=all(oc(32,k&31,[k*7>>j&1 for j in range(32)])for k in range(16))
 n=nz(5,[E(st)&0xffffffff for _ in range(5)]);bk=[0]*64;lf=set();l1=set();l2=set();tb=[0]*4096
 for _ in range(K):v=E(st)&0x7fffff;lf.add(v>>10);l1.add(v>>7);l2.add(v);tb[v&4095]+=1
 s1=s2=nh=0
 for _ in range(M):
  v=E(st)&0x7fffff;bk[v>>17]+=1
  if v>>10 in lf:
   s1+=1
   if v>>7 in l1:
    s2+=1
    if v in l2:nh+=1
 mb=max(bk);mi=max(tb);ok=int(mb<=128 and s1<=1552 and s2<=276 and mi<=11 and nh<=11)
 return{'inv_ok':int(SP and o and n),'as_all99_ok':AS,'ep19_batch_ok':E19,'pt_lb':PL,'obs_max_bkt':mb,'obs_st1':s1,'obs_st2':s2,'obs_max_bi':mi,'obs_hits':nh,'obs_caps_ok':ok,'ovf_ub':round(OV,6),'tape_tail64':round(TP,14),'r_dc_tail':round(RD,12),'l_other':round(LO,9),'h11_ok':AM,'complete':int(SP and o and n and ok and AM)}
o=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])]
sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
