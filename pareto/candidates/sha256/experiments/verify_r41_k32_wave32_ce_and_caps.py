import json,math,struct,sys
def aR(sb,ti):
 q=struct.unpack('>4Q',((sb+struct.pack('>Q',ti)+b'\xba|3A')*4)[:32])
 s=(q[0]^q[1]^q[2]^q[3]^ti*0x9e3779b97f4a7c15^0x4269ba7c00003341)&0xffffffffffffffff
 return [s if s else 0x9e3779b97f4a7c15]
def E(st):
 st[0]=st[0]+0x9e3779b97f4a7c15&0xffffffffffffffff;z=st[0]
 z=(z^z>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;z=(z^z>>27)*0x94d049bb133111eb&0xffffffffffffffff
 return (z^z>>31)&0xffffffffffffffff
def ls15(steps=0):
 s=1;p=0
 while True:
  s=(s>>1)|(((s^(s>>1))&1)<<14);p+=1
  if steps and p==steps:return s
  if not steps and (s==1 or p>40000):return p
def oc_sim(m,z,mk):
 a=mk[:];cnt={}
 def bd(b,sz,i):
  cnt[i]=sum(a[b:b+sz])
  if sz>1:h=sz>>1;bd(b,h,i<<1);bd(b+h,h,(i<<1)|1)
 bd(0,m,1);zs={1:z};sz=m;bs=1
 while sz>1:
  h=sz>>1
  for j in range(bs):
   i=bs+j;zb=zs[i];mL=cnt[i<<1];zs[i<<1]=zb&(h-1);zs[(i<<1)|1]=(zb+mL)&(h-1)
  sz=h;bs<<=1
 st=1
 while st<m:
  nn=m//(st<<1)
  for j in range(nn):
   i=nn+j;b=j*(st<<1);zb=zs[i];mL=cnt[i<<1];zR=(zb+mL)&(st-1);swa=int(((zb+mL)&st)!=0)
   for q in range(st):
    if int(q>=zR)^swa:a[b+q],a[b+q+st]=a[b+q+st],a[b+q]
  st<<=1
 k=sum(mk);return int(all(a[i]==int(((i-z)%m)<k)for i in range(m)))
def nz_sim(hb,kb):
 v0=0xffffffff;a0=[v0]
 for lv in range(hb):
  k0=kb[hb-1-lv];sp=1<<lv
  for q in range(sp,0,-1):
   i=q-1;x0=a0[i];r0=x0&k0
   if len(a0)<(sp<<1):a0.extend([0]*(sp))
   a0[i<<1]=x0^r0;a0[(i<<1)|1]=r0
 nz=0
 for h in range(1<<hb):
  if a0[h]:nz|=1<<h
 ok=1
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
S_P=int(ls15(0)==32767);S_52=int(ls15(52)==0x01E0)
OVF_UB=sum(bexc(3328,1/(1<<j),4096>>j)for j in range(1,6+1))
_H_M,_H_K,_H_B=(6144,3328,23);_L=1<<28;_A=_H_K*_H_M/float(1<<_H_B);_AE=_A*(1+(_H_M-1)/float(1<<_H_B))*(1+(_H_K-1)/float(1<<_H_B))
_E0,_E1=(4755.62,4228.88);_C=math.exp(-((_E0+_E1-6147)**2)/(2*(_E0*30.2675+_E1*34.0985)))
_AX=psf(_A,20+1);_AD=psf(_AE,19+1)
_DF=1+(_H_M*(_H_M-1)/2*_H_K+_H_K*(_H_K-1)/2*_H_M)/2**46/_A
_AY=psf(_L*_H_M*_H_K/2**32,1283329+1);_AG=psf(_L*_A,654433018+1);_AH=psf(_L*_AE*_DF,655541718+1)
_TP=64*psf(_H_M/64.0,160+1)
_S1T=psf(_H_M*(1-(1-1/8192)**_H_K),2277+1);_S2T=psf(_H_M*(1-(1-1/65536)**_H_K),393+1);_BIT=psf(_H_K/(1<<12),11+1);_RDT=psf(_A,13+1)
_LS=1e-6+_C+_AX+_AD+_AY+_AG+_AH+_TP+_S1T+_S2T+_BIT+_RDT
_X=all(1-math.exp(-x*(1-Lv))>=1-math.exp(-x)-Lv-1e-15 for x in(.4,.512,1.)for Lv in(1e-6,5e-5,.05))
_AM=int(_C<1e-5 and _TP<5e-7 and _AX<1e-9 and _AD<1e-10 and _AY<2e-6 and _AG<2e-6 and _AH<2e-6 and _S1T<1e-6 and _S2T<1e-6 and _BIT<1e-8 and _RDT<1e-6 and _LS<5e-5 and _X and OVF_UB<0.004)
_REM8=(22683,23637,80357,263221,29122,35300,5788000,28810548)
_R8OK=int(all(((c*127+4095)>>12)*4096>=c*127 for c in _REM8)and len(_REM8)==8)
def rt(sb,ti):
 st=aR(sb,ti);z=E(st)&63;mk=[(E(st)>>i)&1 for i in range(64)];oc_ok=oc_sim(64,z,mk)
 if ti==0:oc_ok&=all(oc_sim(32,k&31,[(k*7>>j)&1 for j in range(32)])for k in range(16))
 nz_ok=nz_sim(5,[E(st)&0xffffffff for _ in range(5)])
 bkts=[0]*64;lf=set();lf1=set();lf2=set();tb=[0]*(1<<12)
 for _ in range(3328):
  v=E(st)&0x7fffff;lf.add(v>>10);lf1.add(v>>7);lf2.add(v);tb[v&((1<<12)-1)]+=1
 st1_obs=st2_obs=hits_obs=0
 for _ in range(6144):
  v=E(st)&0x7fffff;bkts[v>>17]+=1
  if (v>>10) in lf:
   st1_obs+=1
   if (v>>7) in lf1:
    st2_obs+=1
    if v in lf2:hits_obs+=1
 max_bkt=max(bkts);max_bi=max(tb)
 tape_ok=int(max_bkt<=160 and st1_obs<=2277 and st2_obs<=393 and max_bi<=11 and hits_obs<=13)
 return{'inv_ok':int(S_P and S_52 and oc_ok and nz_ok),'rem8_ring_ok':_R8OK,'obs_max_bkt':max_bkt,'obs_st1':st1_obs,'obs_st2':st2_obs,'obs_max_bi':max_bi,'obs_hits':hits_obs,'obs_caps_ok':tape_ok,'ovf_ub':round(OVF_UB,6),'tape_tail64':round(_TP,12),'r_dc_tail':round(_RDT,12),'h11_p_mcap':round(_C,12),'h11_l_sum':round(_LS,9),'h11_ok':_AM,'complete':int(S_P and S_52 and oc_ok and nz_ok and _R8OK and tape_ok and _AM)}
def main():
 o=[{'trial':(ti:=int(t.get('trial',t.get('trial_index',0)))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(t['seed'])),ti)}for t in json.loads(sys.stdin.read()).get('trials',[])]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
