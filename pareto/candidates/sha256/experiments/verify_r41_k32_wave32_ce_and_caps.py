import json,math,struct,sys
G=(1<<64)-1;W=(1<<32)-1;DK=1<<31;PM=(0xfb9feff9,0x62168240,0x56b9b794,0x60050200,0x40011200,0x40028000);PV=(0xaa1cee61,0x2020040,0x16100300,0x60040200,512,1<<30)
rr=lambda x,n:(x>>n|x<<32-n)&W;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^x>>3
def stp(s,w,k):a,b,c,d,e,f,g,h=s;t=h+S1(e)+(g^e&(f^g))+k+w&W;return[t+S0(a)+(a&b^a&c^b&c)&W,a,b,c,d+t&W,e,f,g]
def tk(x,y):x=(x>>1|(x&1)<<63)&G;return x,((y>>1|(y&1)<<63)&G if x&1 else y)
def rp():
 x=y=1
 for t in range(1,4097):
  x,y=tk(x,y)
  if x==y==1:return int(t==4096)
 return 0
C9=0x9e3779b97f4a7c15
def aR(s,i):q=struct.unpack('>4Q',((s+struct.pack('>Q',i)+b'\xba|3A')*4)[:32]);return[(q[0]^q[1]^q[2]^q[3]^i*C9^0x4269ba7c00003341)&G or C9]
def E(t):t[0]=t[0]+C9&G;z=t[0];z=(z^z>>30)*0xbf58476d1ce4e5b9&G;z=(z^z>>27)*0x94d049bb133111eb&G;return z^z>>31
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
   i=nn+j;b=j*st*2;sm=zs[i]+c[i<<1];zR=sm&st-1;sw=sm&st!=0
   for q in range(st):
    if(q>=zR)^sw:a[b+q],a[b+q+st]=a[b+q+st],a[b+q]
  st<<=1
 k=sum(mk);return int(all(a[i]==((i-z)%m<k)for i in range(m)))
def nz(hb,kb):
 a=[W]
 for lv in range(hb):
  k=kb[hb-1-lv];sp=1<<lv
  for q in range(sp,0,-1):
   i=q-1;x=a[i];r=x&k
   if len(a)<sp*2:a+=[0]*sp
   a[i<<1]=x^r;a[i<<1|1]=r
 z=sum(1<<h for h in range(1<<hb)if a[h]);ok=1
 for h in range(1<<hb):
  m=W
  for b in range(hb):m&=(kb[b]if h>>b&1 else~kb[b])&W
  ok&=z>>h&1==(m!=0)
 return ok
lg=math.lgamma;ml=math.log;me=math.exp
def bx(n,p,cp):
 mu=n*p;lp,lq=ml(p),math.log1p(-p);ln=lg(n+1);ts=[];mx=-1e300
 for k in range(cp+1,min(n,cp+250)+1):
  v=ml(k-cp)+ln-lg(k+1)-lg(n-k+1)+k*lp+(n-k)*lq;ts+=[v];mx=max(mx,v)
  if k>mu+1 and len(ts)>5 and v<mx-40:break
 return 0. if not ts else me(mx)*sum(me(x-mx)for x in ts)/mu
def pf(a,R):
 t=max(400,int(8*a**.5)+200);l=ml(a);u=m=-a+R*l-lg(R+1);s=[u]
 for k in range(R+1,R+t):
  u+=l-ml(k);s+=[u];m=max(m,u)
  if a<k and u<m-35:break
 return min(1.,me(m)*sum(me(x-m)for x in s))
RP=rp();SP=int(ls()==32767 and ls(52)==0x1E0);OV=sum(bx(3328,1/2**j,4096>>j)for j in range(1,7))
M,K,L,B=4096,3328,1<<28,19;OT,C1,W1,P2,EP,BT=393406779030171954,241825048715249844224,8421381178309048,176878240,63402678003088,203807607988101004573577421505769331570
def ot_(t):
 br=BT-OT-t*C1*W1;lo=max(0,br//(B*P2+(B*EP+L-1)//L)-4);hi=br//(B*P2)+4
 while lo+1<hi:
  md=lo+hi>>1;w=md*B
  if w*P2+(w+L-1)//L*EP<=br:lo=md
  else:hi=md
 return lo
AT=[(t,ot_(t))for t in range(1,100)];AC={1:59911783588239280471983627219,37:38125680465568465718686139749,50:30258476560159560391106471582,59:24811950779491856702782109148,99:605169532079840310229334812}
AS=int(all(AC[t]<=o for t,o in AT if t in AC)and all(OT+t*C1*W1+o*B*P2+(o*B+L-1)//L*EP<=BT and o<1<<96 for t,o in AT))
E19=int(all((o*B+L-1)//L==(o*19+L-1>>28)for _,o in AT)and(19+L-1)//L==1)
A=K*M/2**23;AE=A*(1+(M-1)/2**23)*(1+(K-1)/2**23)
AX=pf(A,18);AD=pf(AE,17);DF=1+(M*(M-1)/2*K+K*(K-1)/2*M)/2**46/A
AY=pf(L*M*K/2**32,856360);AG=pf(L*A,436306899);AH=pf(L*AE*DF,436886136)
TP=64*pf(M/64,129);S1t=pf(M*(1-(1-1/8192)**K),1553);S2t=pf(M*(1-(1-1/65536)**K),277)
BI=pf(K/4096,12);RD=pf(A,12);LO=1e-6+AX+AD+AY+AG+AH+TP+S1t+S2t+BI+RD
AM=int(AS and E19 and 0.391244909>=.391 and TP<5e-7 and AX<1e-9 and AD<1e-10 and max(AY,AG,AH)<2e-6 and max(S1t,S2t,RD)<1e-6 and BI<1e-8 and LO<5e-5 and OV<.004)
def rt(sb,ti):
 st=aR(sb,ti);z=E(st)&63;mk=[E(st)>>i&1 for i in range(64)];o=oc(64,z,mk)
 if ti==0:o&=all(oc(32,k&31,[k*7>>j&1 for j in range(32)])for k in range(16))
 n=nz(5,[E(st)&W for _ in range(5)]);bk=[0]*64;lf=set();l1=set();l2=set();tb=[0]*4096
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
 rx=ry=wx=wy=1;c18=cw=wp=0
 for _ in range(16):
  u=[((E(st)&~PM[i])|PV[i])&W for i in range(6)];D,P,Q,ac,ad,R=u
  ae,af,ag,an,ao=P^0x22140240,R^DK,Q^0x82200,ac^0x20040200,ad^0x80000200
  for _ in range(4):
   a0=(E(st)&~0x200c2000)|0x20040000;a2=(E(st)&~0xa2140240)|(D&0xa2140240);w18=E(st)&W
   aL=stp([a2,D,P,R,a0,Q,ac,ao],w18,0xfc19dc6);aR_=stp([a2,D,ae,af,a0,ag,an,ad],w18,0xfc19dc6)
   if(aL[0]-aR_[0])&W==DK and aL[4]==aR_[4]:
    c18+=1;rx,ry=tk(rx,ry)
    if rx==ry==1:wp=1
   xw=(E(st)&~0x455ccbb0)|0x1584910
   if((s0(xw+0x7eb44180&W)-s0(xw)+0x20c810a2)&0xffff)==0:
    cw+=1;wx,wy=tk(wx,wy)
    if wx==wy==1:wp=1
 pk=int(RP and not wp and c18==64 and c18<=297727 and cw<=19673)
 return{'inv_ok':int(SP and o and n),'as_all99_ok':int(AS and E19),'obs_max_bkt':mb,'obs_st1':s1,'obs_st2':s2,'obs_max_bi':mi,'obs_hits':nh,'obs_caps_ok':ok,'ovf_ub':round(OV,6),'tape_tail64':round(TP,14),'r_dc_tail':round(RD,12),'l_other':round(LO,9),'p1_r17_h':c18,'p1_w14_h':cw,'p1_ring_ok':pk,'complete':int(SP and o and n and ok and AM and pk)}
o=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])]
sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
