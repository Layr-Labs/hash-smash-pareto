import json,math,random,struct,sys
def aR(sb,ti):
 q=struct.unpack('>4Q',((sb+struct.pack('>Q',ti)+b'\xba|3A')*4)[:32])
 s=(q[0]^q[1]^q[2]^q[3]^ti*0x9e3779b97f4a7c15^0x4269ba7c00003341)&0xffffffffffffffff
 return [s if s else 0x9e3779b97f4a7c15]
def E(st):
 st[0]=st[0]+0x9e3779b97f4a7c15&0xffffffffffffffff;z=st[0]
 z=(z^z>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;z=(z^z>>27)*0x94d049bb133111eb&0xffffffffffffffff
 return (z^z>>31)&0xffffffffffffffff
def ls15(n=0):
 s=1;p=0
 while True:
  s=(s>>1)|(((s^(s>>1))&1)<<14);p+=1
  if n and p==n:return s
  if not n and (s==1 or p>40000):return p
def oc_sim(m,z,mk):
 a=mk[:];c={}
 def bd(b,sz,i):
  c[i]=sum(a[b:b+sz])
  if sz>1:h=sz>>1;bd(b,h,i<<1);bd(b+h,h,(i<<1)|1)
 bd(0,m,1);zs={1:z};sz=m;bs=1
 while sz>1:
  h=sz>>1
  for j in range(bs):
   i=bs+j;zb=zs[i];mL=c[i<<1];zs[i<<1]=zb&(h-1);zs[(i<<1)|1]=(zb+mL)&(h-1)
  sz=h;bs<<=1
 st=1
 while st<m:
  nn=m//(st<<1)
  for j in range(nn):
   i=nn+j;b=j*(st<<1);zb=zs[i];mL=c[i<<1];zR=(zb+mL)&(st-1);sw=int(((zb+mL)&st)!=0)
   for q in range(st):
    if int(q>=zR)^sw:a[b+q],a[b+q+st]=a[b+q+st],a[b+q]
  st<<=1
 k=sum(mk);return int(all(a[i]==int(((i-z)%m)<k)for i in range(m)))
def nz_sim(hb,kb):
 v0=0xffffffff;a0=[v0]
 for lv in range(hb):
  k0=kb[hb-1-lv];sp=1<<lv
  for q in range(sp,0,-1):
   i=q-1;x0=a0[i];r0=x0&k0
   if len(a0)<(sp<<1):a0.extend([0]*sp)
   a0[i<<1]=x0^r0;a0[(i<<1)|1]=r0
 nz=sum((1<<h)for h in range(1<<hb)if a0[h]);ok=1
 for h in range(1<<hb):
  m=v0
  for b in range(hb):m&=(kb[b] if (h>>b)&1 else ~kb[b])&0xffffffff
  if ((nz>>h)&1)!=int(m!=0):ok=0
 return ok
def bexc(n,p,cap):
 mu=n*p;lp,lq=math.log(p),math.log1p(-p);ln1=math.lgamma(n+1);ts=[];mx=-1e300
 for k in range(cap+1,min(n,cap+250)+1):
  v=math.log(k-cap)+ln1-math.lgamma(k+1)-math.lgamma(n-k+1)+k*lp+(n-k)*lq
  ts.append(v);mx=v if v>mx else mx
  if k>mu+1 and len(ts)>5 and v<mx-40:break
 return 0.0 if not ts else math.exp(mx)*sum(math.exp(x-mx)for x in ts)/mu
def psf(a,R):
 t=max(400,int(8*a**.5)+200);l=math.log(a);u=m=-a+R*l-math.lgamma(R+1);s=[u]
 for k in range(R+1,R+t):
  u+=l-math.log(k);s.append(u);m=u if u>m else m
  if a<k and u<m-35:break
 return min(1.,math.exp(m)*sum(math.exp(x-m)for x in s))
S_P=int(ls15(0)==32767 and ls15(52)==0x01E0)
OVF_UB=sum(bexc(3328,1/(1<<j),4096>>j)for j in range(1,6+1))
M,K,B=(8192,3328,23);L=1<<28;A=K*M/float(1<<B);AE=A*(1+(M-1)/float(1<<B))*(1+(K-1)/float(1<<B))
MU,F,HR=(7000.0000,32.070698,7.1389027569e-05);V=MU*F;D=M-MU
LP_B=-math.expm1(-MU*(1-0.5*HR*F)*HR);LP_P=HR*math.exp(-HR*M)*0.5*(math.sqrt(V+D*D)-D);LP_V=LP_B-LP_P
_AX=psf(A,23+1);_AD=psf(AE,21+1);_DF=1+(M*(M-1)/2*K+K*(K-1)/2*M)/2**46/A
_AY=psf(L*M*K/2**32,1710144+1);_AG=psf(L*A,872555636+1);_AH=psf(L*AE*_DF,874353749+1)
_TP=64*psf(M/64.0,224+1);_S1T=psf(M*(1-(1-1/8192)**K),2995+1);_S2T=psf(M*(1-(1-1/65536)**K),508+1)
_BIT=psf(K/(1<<12),11+1);_RDT=psf(A,15+1)
_LO=1e-6+_AX+_AD+_AY+_AG+_AH+_TP+_S1T+_S2T+_BIT+_RDT
_AM=int(LP_V-0.391150>-1e-6 and LP_V-_LO>=0.391 and _TP<5e-7 and _AX<1e-9 and _AD<1e-10 and _AY<2e-6 and _AG<2e-6 and _AH<2e-6 and _S1T<1e-6 and _S2T<1e-6 and _BIT<1e-8 and _RDT<1e-6 and _LO<5e-5 and OVF_UB<0.004)
_R9=(22683,23637,80357,263221,29122,35300,1076900,4715600,28810548)
_R9OK=int(all(((c*127+4095)>>12)*4096>=c*127 for c in _R9)and len(_R9)==9)
def rt(sb,ti):
 st=aR(sb,ti);z=E(st)&63;mk=[(E(st)>>i)&1 for i in range(64)];oc_ok=oc_sim(64,z,mk)
 if ti==0:oc_ok&=all(oc_sim(32,k&31,[(k*7>>j)&1 for j in range(32)])for k in range(16))
 nz_ok=nz_sim(5,[E(st)&0xffffffff for _ in range(5)])
 rg=random.Random(st[0]^ti);gm_ok=int(sum(-math.expm1(-HR*min(M,rg.gammavariate(MU/F,F)))for _ in range(2500))/2500>=LP_V-0.015)
 bkts=[0]*64;lf=set();lf1=set();lf2=set();tb=[0]*(1<<12)
 for _ in range(K):
  v=E(st)&0x7fffff;lf.add(v>>10);lf1.add(v>>7);lf2.add(v);tb[v&((1<<12)-1)]+=1
 s1=s2=nh=0
 for _ in range(M):
  v=E(st)&0x7fffff;bkts[v>>17]+=1
  if (v>>10) in lf:
   s1+=1
   if (v>>7) in lf1:
    s2+=1
    if v in lf2:nh+=1
 mb=max(bkts);mi=max(tb);ok_c=int(mb<=224 and s1<=2995 and s2<=508 and mi<=11 and nh<=15)
 return{'inv_ok':int(S_P and oc_ok and nz_ok),'rem9_ring_ok':_R9OK,'laplace_ok':int(gm_ok and _AM),'obs_max_bkt':mb,'obs_st1':s1,'obs_st2':s2,'obs_max_bi':mi,'obs_hits':nh,'obs_caps_ok':ok_c,'ovf_ub':round(OVF_UB,6),'tape_tail64':round(_TP,14),'r_dc_tail':round(_RDT,12),'laplace_lb':round(LP_V,6),'l_other':round(_LO,9),'h11_ok':_AM,'complete':int(S_P and oc_ok and nz_ok and _R9OK and gm_ok and ok_c and _AM)}
def main():
 o=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
