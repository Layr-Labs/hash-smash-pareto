# no imports at module load: the organizer-experiment harness imports what it needs inside main() (G.38); the production driver k4_drive takes its 128-bit coin as an input (G.31 (A))
M=0xFFFFFFFF
ONES=(1<<256)-1
M32,M32_2=M,M|(M<<128)
M20,M25,M31,M40,ML=(1<<20)-1,(1<<25)-1,(1<<31)-1,(1<<40)-1,2047<<20
NM20,M64=ONES^M20,(1<<64)-1
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
def S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def CH(e,f,g): return (e&f)^((~e)&g&M)
def MAJ(a,b,c): return (a&b)^(a&c)^(b&c)
CV_PUB=[0xaa79ff87,0x65c5bb49,0xd0a84bfd,0x90ccc398,0xfac64fb6,0x4ff7998a,0xb1af5ec5,0xaa1ed4d5]
M_PUB=[0x8334d670,0x3813877e,0xf19d46d5,0x77556fc4,0x902f98c7,0x0500282c,0xa4235533,0x9100e365,0xe76f5fe2,0x5633326d,0x9d603088,0x06a64487,0xa94ae11e,0xb06304ad,0x43660038,0xd80d950f]
_mpx=[0x8334d670,0x3813877e,0xf19d46d5,0x77556fc4,0x902f98c7,0x0500282c,0xa4235533,0x9100e365,0xa76f5fe2,0x5eb3226d,0xdd603088,0x00a467b3,0xa95af91e,0xb06304ad,0x43660038,0xd80d950f]
T124_E=(0x95dbb2a8,0x2c210e77,0x1e3b4ffd,0xff00d825)
T124_A=(0x203c1b5a,0x58bd2ecb,0xf5a01075,0xcc8ef209)
T124_W=(0x576d201f,0x306524bd,0xc3662028,0xd80db51f)
FIB,E11_BASE,K4_CUBE=0x28b7f117,0x08226d10,0xf74400ca
def expand(w,n=39):
 W=[0]*n
 for i in range(16): W[i]=w[i]
 for i in range(16,n): W[i]=(W[i-16]+s0(W[i-15])+W[i-7]+s1(W[i-2]))&M
 return W
def expand_w17(w): return (w[1]+s0(w[2])+w[10]+s1(w[15]))&M
def traj(cv,w16,n=39):
 w=expand(w16,n);A=[0]*(n+4);E=[0]*(n+4)
 A[0],A[1],A[2],A[3]=cv[3],cv[2],cv[1],cv[0]
 E[0],E[1],E[2],E[3]=cv[7],cv[6],cv[5],cv[4]
 for r in range(n):
  t1=(E[r]+S1(E[r+3])+CH(E[r+3],E[r+2],E[r+1])+K[r]+w[r])&M
  t2=(S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1]))&M
  A[r+4]=(t1+t2)&M;E[r+4]=(A[r]+t1)&M
 return A,E,w
def compress(cv,w16,n=39):
 A,E,_=traj(cv,w16,n);st=(A[n+3],A[n+2],A[n+1],A[n],E[n+3],E[n+2],E[n+1],E[n]);out=[0]*8
 for i in range(8): out[i]=(st[i]+cv[i])&M
 return out
BA,BE,_=traj(CV_PUB,_mpx)
CA,CE,_=traj(CV_PUB,M_PUB)
Wp_=expand(_mpx)
G16,W17PUB=Wp_[16],Wp_[17]
K4_DL=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x601dcd4,0xffefe800,0,0,0)
D8,D9,D10,D11=K4_DL[8],K4_DL[9],K4_DL[10],K4_DL[11]
T8,T9,T10,T11=0x087ff000,0x03010000,0x087ff000,0x1fff41a0
def inF(w,D,T): return ((s0((w+D)&M)-s0(w))&M)==T
def k4_second(w):
 r=[0]*16
 for i in range(16): r[i]=(w[i]+K4_DL[i])&M
 return r
T124_C9=(T124_E[1]-T124_A[1]-S1(T124_E[0])-K[9]-(T124_A[1]-S0(T124_A[0]))+FIB)&M
K4_C11=(T124_A[3]-S0(T124_A[2])-MAJ(T124_A[2],T124_A[1],T124_A[0]))&M
K4_CA10=(T124_A[2]-S0(T124_A[1]))&M
K4_W11C=(T124_E[3]-T124_A[3]-K4_C11-S1(T124_E[2])-CH(T124_E[2],T124_E[1],T124_E[0])-K[11])&M
R2_MASK=0x08b81020
W9C=(
  T124_A[0],(T124_A[1]-S0(T124_A[0]))&M,(T124_A[2]-S0(T124_A[1]))&M,K4_C11,
  T124_A[1]&T124_A[0],T124_A[1]^T124_A[0],
  (T124_E[1]-T124_A[1]-S1(T124_E[0])-K[9])&M,T124_E[0],(~T124_E[0])&M,
)
def consts(cv):
 t20=(S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;eb=(cv[3]-t20)&M
 k0=(-t20-cv[7]-S1(cv[4])-CH(cv[4],cv[5],cv[6])-K[0])&M
 cw=(G16-s1(T124_W[2])-T124_C9-k0+cv[6]+K[1])&M
 return cw,eb,cv[0],cv[1],cv[4],cv[5]
def fstep(x,c):
 if x&1: return (s0(x)-x)&M
 cw,eb,cv0,cv1,cv4,cv5=c;e0=(x+eb)&M
 return (cw+S0(x)+MAJ(x,cv0,cv1)+S1(e0)+CH(e0,cv4,cv5)-x)&M
def recover_a1(cv,a0,u):
 t20=(S0(cv[0])+MAJ(cv[0],cv[1],cv[2]))&M;e0=(cv[3]+a0-t20)&M
 return (u+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])+cv[6]+K[1])&M
def kw(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,*T124_A]
 E=[cv[7],cv[6],cv[5],cv[4],0,0,0,0,0,0,0,0,*T124_E]
 W=[0]*12+list(T124_W)
 for r in range(8):
  t1=(A[r+4]-S0(A[r+3])-MAJ(A[r+3],A[r+2],A[r+1]))&M
  W[r]=(t1-E[r]-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r])&M
  E[r+4]=(A[r]+t1)&M
 for r in range(8,12):
  t1=(E[r+4]-A[r])&M
  W[r]=(t1-E[r]-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r])&M
 return W
def g3(m,v,a,b,c,f=0):return m.x6(m.x6(m.q3(v,a),m.q3(v,b)),v>>c if f else m.q3(v,c))
def mw(m,t,E,r):return m.u3(m.u3(m.u3(m.u3(t,E[r]),g3(m,E[r+3],6,11,25)),m.x6(m.a6(E[r+3],E[r+2]),m.a6(m.x6(E[r+3],M),E[r+1]))),K[r])
def mkw(m,cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,*T124_A];E=[cv[7],cv[6],cv[5],cv[4],0,0,0,0,0,0,0,0,*T124_E];W=[0]*12+list(T124_W)
 for r in range(8):
  a,b,c=A[r+3],A[r+2],A[r+1];t=m.u3(m.u3(A[r+4],g3(m,a,2,13,22)),m.x6(m.x6(m.a6(a,b),m.a6(a,c)),m.a6(b,c)));W[r]=mw(m,t,E,r);E[r+4]=m.d3(A[r],t)
 for r in range(8,12):W[r]=mw(m,m.u3(E[r+4],A[r]),E,r)
 return W
def mx17(m,w):return m.d3(m.d3(m.d3(w[1],g3(m,w[2],7,18,3,1)),w[10]),g3(m,w[15],17,19,10,1))
def mF(m,w,D,T):return m.eq3(m.u3(g3(m,m.d3(w,D),7,18,3,1),g3(m,w,7,18,3,1)),T)
def stage1_sfs_step(m,cv,w1,w2,mw):
 i=0
 while not m.jge(i,16):v=m.x6(w1[i],mw[i]);w1[i]=v;w2[i]=m.d3(v,K4_DL[i]);i=m.ad6(i,1)
 h1=m.hc(cv,w1);h2=m.hc(cv,w2);e=1;i=0
 while not m.jge(i,8):
  if m.jne(h1[i],h2[i]):e=0
  i=m.ad6(i,1)
 return e
def stage1_campaign(m,cap,rng,nbm):
 best=None;i=0
 while best is None and not m.jge6(i,cap):
  mw=[0]*16;w1=[0]*16;w2=[0]*16
  for j in range(16):mw[j]=m.a6(rng.getrandbits(32),nbm[j]);w1[j]=_mpx[j];m.o+=16*(314+445)
  if stage1_sfs_step(m,CV_PUB,w1,w2,mw):best=(w1,w2);m.o+=32*GW
  i=m.ad6(i,1)
 return best,i
def stage2_t124_step(m,e11b,sub,w11c,c11):return 1 if mF(m,m.u3(w11c,m.u3(m.o6(e11b,sub),c11)),D11,T11) else 0
def h4ok(a2,a3):
 e11=(a3+K4_C11)&M
 if (e11&R2_MASK)!=(E11_BASE&R2_MASK): return 0
 if not inF((K4_W11C-a3)&M,D11,T11): return 0
 t16=(K4_CA10-MAJ(T124_A[1],T124_A[0],a3))&M;e10=(a2+t16)&M
 if (e10^e11)>>30&1: return 0
 if ((MAJ(T124_A[0],a3,a2)-CH(T124_E[0],e11,e10))&M)!=FIB: return 0
 w10=(T124_E[2]-T124_A[2]-e10-S1(T124_E[1])-CH(T124_E[1],T124_E[0],e11)-K[10])&M
 return int(inF(w10,D10,T10))
def _k4class(a3):
 E11=(a3+K4_C11)&M;t16=(K4_CA10-MAJ(T124_A[1],T124_A[0],a3))&M
 C17K=(s1(T124_W[3])+T124_E[2]-T124_A[2]-S1(T124_E[1])-CH(T124_E[1],T124_E[0],E11)-K[10])&M
 return (a3,E11,t16,C17K)
_K4TM=(
 (16,0x0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff0000ffff),
 (8,0x00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff00ff),
 (4,0x0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f0f),
 (2,0x3333333333333333333333333333333333333333333333333333333333333333),
 (1,0x5555555555555555555555555555555555555555555555555555555555555555),
)
def _k4tr(W,o):
 for s_,mk in _K4TM:
  for q in range(16):
   r=(q // s_)*2*s_+q % s_;a,b=W[r],W[r+s_];t=((a>>s_)^b)&mk
   W[r+s_]=b^t;W[r]=a^((t<<s_)&ONES)
 o[0]+=80*32+64
_K4CAP=((2,13,7),(9,26,7),(15,19,7),(3,14,6),(10,27,6),(16,20,6))
_K4LV_N=[0]*99
_K4LV_I=[0]*396
for _s in range(3):
 for _i in range(33):
  _cnt=0;_base=(_s*33+_i)*4
  for _j in range(6):
   _a,_b,_c=_K4CAP[_j]
   if ((_c>>_s)&1) and _a<_i<=_b:_K4LV_I[_base+_cnt]=_j;_cnt+=1
  _K4LV_N[_s*33+_i]=_cnt
def _k4st_flat(i,s,v,x,K_,T_,A7,E1,L,cp,Vv,pm,pb,qm,qb,ov,op,o,_I=_K4LV_I,_N=_K4LV_N,_C=_K4CAP,_A=T124_A[0],_E=T124_E[0],_F=FIB):
 cy=v&1;bw=(v>>1)&1;b10=(v>>2)&1;g=s-1;lw=(L.bit_length()+255)>>8
 cp[0]=cp[1]=cp[2]=cp[3]=cp[4]=cp[5]=-1
 base=(s*33+i)*4;ln=_N[s*33+i]
 for k in range(ln):cp[_I[base+k]]=(v>>(3+k))&1
 o[0]+=320*lw
 Y=T_^(L*(x^cy))
 mj=(A7|(L*x)) if (_A>>i)&1 else (A7&(L*x))
 ch=E1 if (_E>>i)&1 else Y
 ok=L^mj^ch^(L*(bw^((_F>>i)&1)));W=K_^(L*(x^b10))
 for k in range(ln):
  j=_I[base+k]
  if _C[j][1]==i:
   c=cp[j];cp[j]=-1;ok &= W if (1^c,1^c,c,c^g,c^g,1^c^g)[j] else (L^W)
 if i==30:ok &= (L^W if s else W)&(L^Y^E1)
 if i==31 and s:ok &= W if g else (L^W)
 if not ok:return 0
 Vv[0]=L if (x&cy) else (T_ if (x|cy) else 0)
 Vv[1]=((L^mj)&ch)|((L^mj^ch)&(L*bw))
 Vv[2]=L if (x&b10) else ((L^K_) if (x|b10) else 0)
 nbase=(s*33+i+1)*4;lnn=_N[s*33+i+1];nj=-1
 for k in range(lnn):
  j=_I[nbase+k]
  if cp[j]<0:nj=j;break
 nv=3
 if nj>=0:Vv[3]=W;nv=4
 pc=1;pm[0]=ok;pb[0]=0
 for t in range(nv):
  vt=Vv[t];nvt=~vt;qc=0
  for idx in range(pc):
   p=pm[idx];b=pb[idx];q1=p&vt
   if q1:qm[qc]=q1;qb[qc]=b|(1<<t);qc+=1
   q0=p&nvt
   if q0:qm[qc]=q0;qb[qc]=b;qc+=1
  pm,qm=qm,pm;pb,qb=qb,pb;pc=qc
 o[0]+=pc*24*lw
 for idx in range(pc):
  b=pb[idx]
  if nj>=0:cp[nj]=b>>3
  pv=b&7
  for k in range(lnn):pv|=cp[_I[nbase+k]]<<(3+k)
  ov[idx]=pv;op[idx]=pm[idx]
 return pc
def _shell_f(n,fk,fa,fe,ft,fc,off,o):
 for gap in (256,128,64,32,16,8,4,2,1):
  for i in range(gap,n):
   kk=fk[off+i];ka=fa[off+i];ke=fe[off+i];kt=ft[off+i];kc=fc[off+i];j=i
   while j>=gap:
    p=off+j-gap;pk=fk[p];pa=fa[p];o[0]+=48
    if pk>kk or (pk==kk and pa>ka):
     d=off+j;fk[d]=pk;fa[d]=pa;fe[d]=fe[p];ft[d]=ft[p];fc[d]=fc[p];j-=gap
    else:break
   d=off+j;fk[d]=kk;fa[d]=ka;fe[d]=ke;ft[d]=kt;fc[d]=kc
def _k4build_all48(e11b,t11v):
 o=[0];fk=[0]*6;nfk=0;fn=[0]*6
 fk_a=[0]*3072;fa_a=[0]*3072;fe_a=[0]*3072;ft_a=[0]*3072;fc_a=[0]*3072
 V0=[0]*512;V1=[0]*512;V2=[0]*512;V3=[0]*512
 PL0=[0]*32;PL1=[0]*32;PL2=[0]*32;PL3=[0]*32
 F=[0]*(33*384);gm_a=[0]*16;cs_t=[0]*64
 tr_c=[0]*13824;tr_v=[0]*221184;tr_p=[0]*221184
 sk_sv=[0]*(19*384);sk_mk=[0]*(19*384);sk_cnt=[0]*19;sk_pf=[0]*19;sk_dr=[0]*19
 anxt=[0]*384;pf=[0]*16384;W_=[0]*32;bt=[0]*64
 cp=[0]*6;Vv=[0]*4;pm=[0]*16;pb=[0]*16;qm=[0]*16;qb=[0]*16;ov=[0]*16;op=[0]*16
 rg=[None]*48;fb=[None]*6;ngr=0;s1w3=s1(T124_W[3]);m=0
 oc=4*(15380+2048+128+33*384+13824+442368+16+64+19*384*2+60+384+16384+32+64+128+52)
 while True:
  a3=((e11b|m)-K4_C11)&M;oc+=64
  if inF((K4_W11C-a3)&M,D11,t11v):
   E11_=(a3+K4_C11)&M;t16_=(K4_CA10-MAJ(T124_A[1],T124_A[0],a3))&M
   c17_=(s1w3+T124_E[2]-T124_A[2]-S1(T124_E[1])-CH(T124_E[1],T124_E[0],E11_)-K[10])&M
   kap=(t16_-c17_)&M;lo=kap&0x003FFFFF;q=0;oc+=128
   while q<nfk and fk[q]!=lo:q+=1;oc+=8
   if q==nfk:fk[nfk]=lo;nfk+=1
   ix=(q<<9)+fn[q];fk_a[ix]=kap;fa_a[ix]=a3;fe_a[ix]=E11_;ft_a[ix]=t16_;fc_a[ix]=c17_;fn[q]+=1
  m=(m-K4_CUBE)&K4_CUBE;oc+=6
  if not m:break
 fo=[0]*nfk
 for q in range(nfk):fo[q]=q
 for a in range(nfk-1):
  for b in range(a+1,nfk):
   oc+=16
   if fk[fo[b]]<fk[fo[a]]:fo[a],fo[b]=fo[b],fo[a]
 fl_=[0]*nfk
 for q in range(nfk):fl_[q]=fk[fo[q]]
 fam_lo22=tuple(fl_)
 for fi in range(nfk):
  fq=fo[fi];off=fq<<9;cfl=fn[fq]
  o[0]=oc;_shell_f(cfl,fk_a,fa_a,fe_a,ft_a,fc_a,off,o);L=(1<<cfl)-1
  for l in range(cfl):
   p=off+l;V0[l]=(fc_a[p]-s1w3-ft_a[p])&M;V1[l]=ft_a[p];V2[l]=fa_a[p];V3[l]=fe_a[p]
  for b in range(32):
   w0=w1=w2=w3=0
   for l in range(cfl):w0|=((V0[l]>>b)&1)<<l;w1|=((V1[l]>>b)&1)<<l;w2|=((V2[l]>>b)&1)<<l;w3|=((V3[l]>>b)&1)<<l
   PL0[b]=w0;PL1[b]=w1;PL2[b]=w2;PL3[b]=w3
  o[0]+=256*cfl
  for s in range(3):
   lim=8<<_K4LV_N[s*33+32];base=32*384+(s<<7)
   for v in range(lim):F[base+v]=L;o[0]+=8
  for i in range(31,-1,-1):
   db=i*384;nb=(i+1)*384;K_,T_,A7,E1=PL0[i],PL1[i],PL2[i],PL3[i];rec=i<18
   for s in range(3):
    n=_K4LV_N[s*33+i];lim=8<<n;sb=db+(s<<7);nsb=nb+(s<<7)
    for v in range(lim):
     o[0]+=16+4*n;a=0
     for x in (0,1):
      pc=_k4st_flat(i,s,v,x,K_,T_,A7,E1,L,cp,Vv,pm,pb,qm,qb,ov,op,o)
      if rec:
       tid=(sb+v)*2+x;tbase=tid<<4;tc=0
       for ix in range(pc):
        nv=ov[ix];pmv=op[ix]&F[nsb+nv]
        if pmv:tr_v[tbase+tc]=nv;tr_p[tbase+tc]=pmv;tc+=1;a|=pmv
       tr_c[tid]=tc
      else:
       for ix in range(pc):a|=op[ix]&F[nsb+ov[ix]]
     F[sb+v]=a
  oc=o[0];act=F[0]|F[128]|F[256];ngm=0;i=0
  while i<cfl:
   j=i;kap=fk_a[off+i]
   while j<cfl and fk_a[off+j]==kap:j+=1;oc+=8
   nc=0;gm=0;l0=-1
   for l in range(i,j):
    oc+=8
    if (act>>l)&1:
     cs_t[nc]=fa_a[off+l];nc+=1;gm|=1<<l
     if l0<0:l0=l
   if nc:
    K_,T_,A_,E_=V0[l0],V1[l0],V2[l0],V3[l0];s0s=0
    for s in range(3):
     if (F[s<<7]>>l0)&1:s0s=s;break
    cv_=0;p32=0;o[0]=oc
    for bi_ in range(32):
     nbs=(bi_+1)*384+(s0s<<7);fx=0
     for x in (0,1):
      pc=_k4st_flat(bi_,s0s,cv_,x,(K_>>bi_)&1,(T_>>bi_)&1,(A_>>bi_)&1,(E_>>bi_)&1,1,cp,Vv,pm,pb,qm,qb,ov,op,o)
      for ix in range(pc):
       nv=ov[ix]
       if (F[nbs+nv]>>l0)&1:p32|=x<<bi_;cv_=nv;fx=1;break
      if fx:break
    oc=o[0];gm_a[ngm]=gm;ngm+=1;cs_a=[0]*nc
    for ki in range(nc):cs_a[ki]=cs_t[ki];oc+=8
    rg[ngr]=(kap,tuple(cs_a),(p32,cs_a[0]));ngr+=1
   i=j
  c0=0
  for s in range(3):
   mk0=F[s<<7]
   if mk0:sk_sv[c0]=s<<7;sk_mk[c0]=mk0;c0+=1
  sk_cnt[0]=c0;sk_pf[0]=0;sk_dr[0]=0;npf=0;bi=0
  while bi>=0:
   oc+=16
   if bi==18:
    lm=0;cb=sk_cnt[18];bo=18*384
    for ki in range(cb):lm|=sk_mk[bo+ki];oc+=8
    for gim in range(ngm):assert lm&gm_a[gim]
    pf[npf]=sk_pf[18];npf+=1;bi-=1;continue
   dx=sk_dr[bi]
   if dx>=2:bi-=1;continue
   sk_dr[bi]=dx+1
   bo=bi*384;no=(bi+1)*384;cb=sk_cnt[bi];tb0=(bo<<1)+dx
   cn=0
   for ki in range(cb):
    sv=sk_sv[bo+ki];mk=sk_mk[bo+ki];tid=tb0+(sv<<1);tc=tr_c[tid];tb=tid<<4;nss=sv&384;oc+=12*tc
    for ix in range(tc):
     q=mk&tr_p[tb+ix]
     if q:
      nsv=nss|tr_v[tb+ix]
      if not anxt[nsv]:sk_sv[no+cn]=nsv;cn+=1
      anxt[nsv]|=q
   oc+=8*cn
   for ki in range(cn):
    nsv=sk_sv[no+ki];sk_mk[no+ki]=anxt[nsv];anxt[nsv]=0
   if cn>0:bi+=1;sk_cnt[bi]=cn;sk_pf[bi]=sk_pf[bi-1]|(dx<<(bi-1));sk_dr[bi]=0
  nbl=0;ix=0
  while ix<npf:
   end=ix+256
   if end>npf:end=npf
   for qw in range(32):W_[qw]=0
   oc+=128;chn=end-ix
   for j in range(chn):W_[j&31]|=pf[ix+j]<<(32*(j>>5));oc+=16
   o[0]=oc;_k4tr(W_,o);oc=o[0];w18=[0]*18
   for qw in range(18):w18[qw]=W_[qw];oc+=8
   bt[nbl]=(tuple(w18),chn);nbl+=1;ix+=256
  ba=[None]*nbl
  for kb in range(nbl):ba[kb]=bt[kb];oc+=8
  fb[fi]=tuple(ba)
 assert ngr==48
 for gap in (32,16,8,4,2,1):
  for i in range(gap,48):
   r0=rg[i];j=i
   while j>=gap and rg[j-gap][0]>r0[0]:rg[j]=rg[j-gap];j-=gap;oc+=16
   rg[j]=r0
 ma=[0]*48;ta=[0]*48
 for i in range(48):kp=rg[i][0];ma[i]=kp&0x1FC00000;ta[i]=kp&0xE0000000;oc+=12
 for arr in (ma,ta):
  for gap in (32,16,8,4,2,1):
   for i in range(gap,48):
    kv=arr[i];j=i
    while j>=gap and arr[j-gap]>kv:arr[j]=arr[j-gap];j-=gap;oc+=8
    arr[j]=kv
 mu=[0]*3;nmu=0;tu=[0]*4;ntu=0
 for i in range(48):
  mv=ma[i];tv=ta[i];oc+=12
  if nmu==0 or mu[nmu-1]!=mv:mu[nmu]=mv;nmu+=1
  if ntu==0 or tu[ntu-1]!=tv:tu[ntu]=tv;ntu+=1
 assert nmu==3 and ntu==4
 mid_d1=(mu[0],mu[1],mu[2]);top_d2=(tu[0],tu[1],tu[2],tu[3])
 fg=[None]*nfk
 for q in range(nfk):fg[q]=([-1,-1,-1,-1],[-1,-1,-1,-1],[-1,-1,-1,-1])
 for gi in range(48):
  kp=rg[gi][0];lk=kp&0x003FFFFF;d1k=kp&0x1FC00000;d2k=kp&0xE0000000
  fi=0
  while fam_lo22[fi]!=lk:fi+=1
  d1i=0
  while mid_d1[d1i]!=d1k:d1i+=1
  d2i=0
  while top_d2[d2i]!=d2k:d2i+=1
  oc+=24;assert ((fam_lo22[fi]+mid_d1[d1i]+top_d2[d2i])&M)==kp
  fg[fi][d1i][d2i]=gi
 K4_FA=[None]*nfk
 for fi in range(nfk):
  gr=fg[fi]
  K4_FA[fi]=(fam_lo22[fi],(fam_lo22[fi]+W17PUB)&M,fb[fi],((gr[0][0],gr[0][1],gr[0][2],gr[0][3]),(gr[1][0],gr[1][1],gr[1][2],gr[1][3]),(gr[2][0],gr[2][1],gr[2][2],gr[2][3])))
 return tuple(rg),tuple(K4_FA),fam_lo22,mid_d1,top_d2,oc
_K4_C_SPEC=((136473872,536822176),(136373520,3758047648),(136372496,3758046816),(136375568,3758047136),(136471824,536821664),(136470800,536821856),(136473873,536789408),(136373521,3758014880))
_K4_CORES=[None]*8;_K4_BUILD_OPS=0;_ct=[None]*8
for _ci in range(8):_c=_k4build_all48(_K4_C_SPEC[_ci][0],_K4_C_SPEC[_ci][1]);_K4_CORES[_ci]=_c;_K4_BUILD_OPS+=_c[5];_ct[_ci]=(_c[1],_c[3],_c[4],_c[0])
E11_BASE,T11=0x08226d10,0x1fff41a0
K4_Q,K4_FAM,FAM_LO22,MID_D1,TOP_D2,_=_K4_CORES[0]
_CORE_TABS=tuple(_ct);del _ct
K4_NG=len(K4_Q);K4_NC=K4_BLKS=K4_UPREF=K4_BLKS3=K4_UPREF3=K4_NG3=K4_NC3=0
for _g in K4_Q:K4_NC+=len(_g[1])
for _f in K4_FAM:
 K4_BLKS+=len(_f[2])
 for _p in _f[2]:K4_UPREF+=_p[1]
for _ci in range(8):
 _c=_K4_CORES[_ci];K4_NG3+=len(_c[0])
 for _g in _c[0]:K4_NC3+=len(_g[1])
 for _f in _c[1]:
  K4_BLKS3+=len(_f[2])
  for _p in _f[2]:K4_UPREF3+=_p[1]
K4_S=[NM20|l for l in range(256)]
R_INIT=[sum(1<<l for l in range(256) if (l>>j)&1) if j<8 else 0 for j in range(32)]
OP_XOR,OP_AND,OP_OR,OP_NOT=0,1,2,3
Z0,O1=(-1,0),(-1,1)
GEN_CAP=1024
class Gen:
 def __init__(s,nin,m=None):
  s.nin=nin;s.m=m or Mach();gm=s.m
  s.op=gm.gZ(0,GEN_CAP);s.a=gm.gZ(0,GEN_CAP);s.b=gm.gZ(0,GEN_CAP);s.nr=0
 def add(s,op,a,b=-1):
  i=s.nr;assert i<GEN_CAP;nid=s.m.gad(s.nin,i)
  s.op[i]=op;s.a[i]=a;s.b[i]=b;s.nr=i+1;return nid
 def X(s,a,b):
  v=s.m.gX(a[1],b[1])
  if a[0]<0 and b[0]<0: return (-1,v)
  if a[0]<0: return (b[0],v)
  if b[0]<0: return (a[0],v)
  if a[0]==b[0]: return (-1,v)
  return (s.add(OP_XOR,a[0],b[0]),v)
 def NOTm(s,a): return (s.add(OP_NOT,a[0]),0)
 def A(s,a,b,orr=0):
  orr=s.m.gA(orr)
  if a[0]<0 or b[0]<0:
   if a[0]<0: a,b=b,a
   return (-1,1 if orr else 0) if ((b[1]==0)!=bool(orr)) else a
  if a[0]==b[0]: return a if a[1]==b[1] else (-1,1 if orr else 0)
  if a[1]==b[1]:
   op=(OP_OR if orr else OP_AND) if a[1]==0 else (OP_AND if orr else OP_OR)
   return (s.add(op,a[0],b[0]),a[1])
  if a[1]==1: a,b=b,a
  nb=s.add(OP_NOT,b[0])
  return (s.add(OP_OR if orr else OP_AND,a[0],nb),0)
 def O(s,a,b): return s.A(a,b,1)
 def full(s,a,b,c,ncy):
  cs,nc,vs,nd=s.m.gF((a,b,c));sX,sA=s.X,s.A
  if nc==0:
   if a[1]==b[1]==c[1]: p,x,y=c,a,b
   elif a[1]!=b[1] and a[1]!=c[1]: p,x,y=a,b,c
   elif b[1]!=a[1] and b[1]!=c[1]: p,x,y=b,a,c
   else: p,x,y=c,a,b
   u=sX(x,p);sm=sX(u,y)
   return (sm,Z0) if not ncy else (sm,sX(sA(u,sX(y,p)),p))
  if nc==1:
   x,y=vs[0],vs[1];k=cs[0];t=sX(x,y);p=x if x[1]==k[1] else y;sm=sX(t,k)
   if not ncy: return sm,Z0
   cy=(sA(p,t,1) if k[1] else sA(p,(t[0],0))) if x[1]!=y[1] else (sA(x,y,1) if k[1] else sA(x,y))
   return sm,cy
  if nc==2:
   k=cs[0][1]^cs[1][1];x=vs[0]
   return sX(x,(-1,k)),(x if cs[0][1]!=cs[1][1] else (-1,cs[0][1]))
  sm_v=cs[0][1]+cs[1][1]+cs[2][1]
  return (-1,sm_v&1),(-1,1 if sm_v>=2 else 0)
def c5(c):
 cw,eb,cv0,cv1,cv4,cv5=c
 return (cw+(cv0&cv1))&M,eb,cv0^cv1,cv4^cv5,cv5
def build_even_only(c,m=None):
 cw,eb,v0,v1,v4,v5=c;mc=v0&v1;mv=v0^v1;c1=v4&v5;ce=v4&(~v5&M);cn=(~v4&M)&v5;cc=(cw+mc+c1+2+(mv&~1))&M
 g=Gen(31,m);gm=g.m;x=gm.gZ(Z0,32);Sx=gm.gZ(Z0,32);e0=gm.gZ(Z0,32);Se=gm.gZ(Z0,32);rs=gm.gZ(Z0,32);b=gm.gZ(Z0,16);nb=gm.gZ(Z0,16);bw=gm.gZ(Z0,16)
 gm.o+=31*314
 for j in range(1,32): x[j]=(j-1,0)
 gm.o+=32*314
 for j in range(32): Sx[j]=g.X(g.X(x[(j+2)&31],x[(j+13)&31]),x[(j+22)&31])
 cy=Z0;gm.o+=32*314
 for j in range(32): e0[j],cy=g.full(x[j],(-1,(eb>>j)&1),cy,j<31)
 gm.o+=32*314
 for j in range(32): Se[j]=g.X(g.X(e0[(j+6)&31],e0[(j+11)&31]),e0[(j+25)&31])
 nn=0;cy=Z0
 for j in range(32):
  gm.gL(j,0);gm.o+=ADD32+CMP32+BR+8*314;bn=bh=0
  if (cc>>j)&1: b[bn]=O1;bn+=1
  for k_ in range(nn): b[bn]=nb[k_];bn+=1;gm.o+=ADD32+CMP32+BR+314
  b[bn]=Sx[j];b[bn+1]=Se[j];bn+=2
  if j>=1 and not ((mv>>j)&1): b[bn]=(x[j][0],x[j][1]^1);bn+=1
  if (ce>>j)&1: b[bn]=e0[j];bn+=1
  elif (cn>>j)&1: ej=e0[j];b[bn]=(ej[0],ej[1]^1) if ej[0]>=0 else (-1,ej[1]^1);bn+=1
  nn=n1=nc=0
  for wi in range(bn):
   w=b[wi];wid=w[0];gm.o+=CMP32+BR
   if wid<0:
    if w[1]: n1+=1
   else:
    mt=-1
    for ki in range(nc):
     gm.o+=EQ32+BR
     if bw[ki][0]==wid: mt=ki;break
    if mt>=0:
     pw=bw[mt]
     for kj in range(mt,nc-1): bw[kj]=bw[kj+1]
     nc-=1;gm.o+=EQ8+BR
     if pw[1]==w[1]:
      if j<31: assert nn<16;nb[nn]=w;nn+=1
     else: n1+=1
    else: bw[nc]=w;nc+=1
  bn=0;gm.o+=(n1>>1)*314+CMP32+BR
  while n1>=2:
   if j<31: assert nn<16;nb[nn]=O1;nn+=1
   n1-=2
  if n1: b[0]=O1;bn=1
  for ki in range(nc): b[bn]=bw[ki];bn+=1
  while bn-bh>2:
   gm.o+=SUB32+CMP32+BR+ADD32;tk=2 if bn-bh==3 else 3;sm,c2=g.full(b[bh],b[bh+1],b[bh+2] if tk==3 else Z0,j<31);bh+=tk
   if sm!=Z0: assert bn<16;b[bn]=sm;bn+=1;gm.o+=314
   if j<31 and c2!=Z0: assert nn<16;nb[nn]=c2;nn+=1;gm.o+=314
  gm.o+=SUB32+CMP32+BR+314;t0=b[bh] if bn-bh>=1 else Z0;t1=b[bh+1] if bn-bh>=2 else Z0;rs[j],cy=g.full(t0,t1,cy,j<31)
 return g,rs
def build_odd_only(m=None):
 g=Gen(31,m);gm=g.m;x=gm.gZ(O1,32);s0x=gm.gZ(Z0,32);res=gm.gZ(Z0,32)
 for j in range(1,32): x[j]=(j-1,0)
 for j in range(32): s0x[j]=g.X(g.X(x[(j+7)&31],x[(j+18)&31]),x[j+3] if j+3<32 else Z0)
 cy=O1
 for j in range(32): nxj=Z0 if j==0 else (x[j][0],x[j][1]^1);res[j],cy=g.full(s0x[j],nxj,cy,j<31)
 return g,res
def _eval_gen(g,res,xval):
 vals=[0]*(31+g.nr)
 for j in range(1,32): vals[j-1]=(xval>>j)&1
 op_a,a_a,b_a=g.op,g.a,g.b
 for i in range(g.nr):
  op=op_a[i];ai=a_a[i];bi=b_a[i]
  if op==0: vals[31+i]=vals[ai]^vals[bi]
  elif op==1: vals[31+i]=vals[ai]&vals[bi]
  elif op==2: vals[31+i]=vals[ai]|vals[bi]
  else: vals[31+i]=vals[ai]^1
 acc=0
 for j in range(32): r=res[j];acc |= ((vals[r[0]] if r[0]>=0 else 0)^r[1])<<j
 return acc
ADD32,SUB32,XOR32,AND32,OR32=154,154,32,32,32
EQ32,CMP32,AND64,OR64,AND8,EQ8,OR1,CTZ16,BR=63,125,64,64,8,15,1,58,192
GK,GB,GW,GSHA=6375,1532,314,67133
_DEC={1:0,2:4,3:12,4:24,5:48,6:88,7:164,8:304}
_DPW=26112
_DPK=(51,17)
def _dpidx(m,r): return m.src(m.ad6(m.ad6(m.ad6(m.slc(r,5),m.slc(r,4)),m.slc(r,1)),r),17)
def _p8(x): x-=(x>>1)&85;x=(x&51)+((x>>2)&51);return (x+(x>>4))&15
_NC={20:985}
_MN={(16,0xF0):480,(37,0xE0):498,(8,0xF8):496}
_X2=2256;_K2=((1<<32)-1)|(((1<<32)-1)<<128)
_XC={(0xFF,25):1341,(0xF0,16):720,(0xE0,32):672,(0xF8,8):744,(0xC0,64):576}
class Mach:
 def __init__(s): s.o=0;s.cat={};s.xc=0
 def x(s,a,b): s.o+=256;return a^b
 def a(s,a,b): s.o+=256;return a&b
 def r(s,a,b): s.o+=256;return a|b
 def n(s,a): return a^ONES
 def ad(s,a,b): s.o+=1274;return (a+b)&ONES
 def sb(s,a,b): s.o+=1274;return (a-b)&ONES
 def sl(s,a,k): s.o+=6144;return (a<<k)&ONES
 def rl(s,a,k): s.o+=6144;k %= 256;return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def rr(s,a,k): return s.rl(a,256-k%256)
 def rlm(s,a,k,mk): k %= 256;assert k & ~mk == 0 and 0 < mk < 256;s.o+=768*_p8(mk);return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def slm(s,a,k,mk): assert 0 <= k and k & ~mk == 0 and 0 < mk < 256;s.o+=768*_p8(mk);return (a<<k)&ONES
 def slg(s,a,k): return s.slm(a,k,0x38) if not s.jge6(k,64) else s.sl(a,k)
 def rxm(s,a,k,mk,w): k %= 256;assert k & ~mk == 0;s.o+=_XC[(mk,w)];k=(256-k)%256;return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def rln(s,a,k,w): assert 0 <= a < (1<<w);s.o+=_NC[w];k %= 256;return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def fsel42(s,v,ts):
  assert ts in (0,42,84,126,168,210)
  if s.jnz(s.src(v,42)): return s.slm(v,ts,0xFE)
  s.o+=6*42+_DEC[3];return (v<<ts)&ONES
 def rlmn(s,a,k,mk,w): k %= 256;assert 0 <= a < (1<<w) and k & ~mk == 0;s.o+=_MN[(w,mk)];return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def rx2(s,a,k): k %= 256;r=a if k==0 else ((a>>k)|(a<<(256-k)))&ONES;assert r & ~_K2 == 0;s.o+=_X2;return r
 def nz(s,a): s.o+=255;return 1 if a else 0
 def bc1(s,b): assert b in (0,1);return ONES if b else 0
 def lsb(s,a): s.o+=511;return a&((-a)&ONES)
 def enc8(s,a): assert a and a & (a - 1) == 0 and a >> 256 == 0;s.o+=8*127;return a.bit_length()-1
 def onehot(s,q,n): assert 0 <= q < (1<<n) and 1 <= n <= 8;s.o+=_DEC[n];return 1<<q
 def slc(s,a,k): return (a<<k)&ONES
 def src(s,a,k): return a>>k
 def rlc(s,a,k): k %= 256;return a if k==0 else ((a<<k)|(a>>(256-k)))&ONES
 def rrc(s,a,k): return s.rlc(a,256-k%256)
 def ne(s,a,b): s.o+=511;return 1 if a!=b else 0
 def jz(s,a): s.o+=447;return a==0
 def jnz(s,a): s.o+=447;return a!=0
 def jeq(s,a,b,w=256): s.o+=(703 if w==256 else EQ32+BR);return a==b
 def jne(s,a,b): s.o+=703;return a!=b
 def jge(s,a,b): s.o+=1213;return a>=b
 def ld(s,arr,i): return arr[i]
 def st(s,arr,i,v): arr[i]=v
 def mv(s): pass
 def sel64(s,c,a,b): s.o+=192;return a if c else b
 def add64(s,a,b): s.o+=314;return (a+b)&((1<<64)-1)
 def gad(s,n,k):s.o+=1256;return n+k
 def gX(s,a,b):s.o+=1718;return a^b
 def gA(s,o):s.o+=2700;return 1 if o else 0
 def gF(s,t):
  s.o+=8000;c=[None,None,None];d=[None,None,None];nc=nd=0
  for k_ in range(3):
   v=t[k_]
   if v[0]<0: c[nc]=v;nc+=1
   else: d[nd]=v;nd+=1
  return c,nc,d,nd
 def gM(s,a,b):s.o+=3100;return a^b
 lim=0
 def ck(s,c):
  s.xc+=445
  if s.o+s.xc+c+XGR>s.lim:raise CapStop
 def gL(s,j,k):
  s.o+=759+k
  if s.lim:s.ck(0)
  return j
 def gZ(s,v,n):
  if s.lim:s.ck(314*n)
  s.o+=314*n;return [v]*n
 def gS(s,f,n):
  s.o+=n*(n.bit_length()+1)*445+n*314;b=0;i=1
  while i<n:
   if f[i]<f[b]: b=i
   i+=1
  v=f[b];f[b]=f[n-1];return v,n-1
 def gR(s,n):
  if s.lim:s.ck(1256*n)
  s.o+=1256*n;return n
 def fam(s,a,b,c):s.o+=GW*13;return(a-b-c)&M
 def zt(s,n):s.o+=GW*4*n;return[0]*n
 def o6(s,a,b):s.o+=64;return a|b
 def x6(s,a,b):s.o+=64;return a^b
 def a6(s,a,b):s.o+=64;return a&b
 def d3(s,a,b):s.o+=378;return(a+b)&M
 def u3(s,a,b):s.o+=378;return(a-b)&M
 def q3(s,a,k):s.o+=64;return((a>>k)|(a<<(32-k)))&M
 def eq3(s,a,b):s.o+=319;return a==b
 def hc(s,cv,w): s.o+=115276;return compress(cv,w)
 def bcast(s,v,q): assert v>>64==0;s.o+=1338;return ONES if (v>>q)&1 else 0
 def jz6(s,a): assert a>>64==0;s.o+=319;return a==0
 def jnz6(s,a): assert a>>64==0;s.o+=319;return a!=0
 def jeq6(s,a,b): assert (a|b)>>64==0;s.o+=319;return a==b
 def jgs(s,a,b): assert -(1<<63)<a<(1<<63) and -(1<<63)<b<(1<<63);s.o+=445;return a>=b
 def jge6(s,a,b): assert (a|b)>>64==0;s.o+=445;return a>=b
 def ad6(s,a,b): r=a+b;assert r>>64==0;s.o+=314;return r
 def sb6(s,a,b): assert 0<=b<=a and a>>64==0;s.o+=314;return a-b
 def tick(s,name,t0): s.cat[name]=s.cat.get(name,0)+(s.o-t0)
_F1_G,_F1_R=build_odd_only()
F1_COST=0
for _i in range(_F1_G.nr):
 if _F1_G.op[_i]!=OP_NOT: F1_COST+=1
def mS0(m,v): d=m.r(v,m.slc(v,32));return m.x(m.x(m.src(d,2),m.src(d,13)),m.src(d,22))
def mS1(m,v): d=m.r(v,m.slc(v,32));return m.x(m.x(m.src(d,6),m.src(d,11)),m.src(d,25))
def ms0(m,v): d=m.r(v,m.slc(v,32));return m.x(m.x(m.src(d,7),m.src(d,18)),m.src(v,3))
def mCH(m,e,f,g): return m.x(m.a(e,f),m.a(m.x(e,M32),g))
def s32(m,a,b): return m.a(m.sb(a,b),M32)
class P:
 DPB,MAXS,CUTP,WIN=6,768,256,1<<26
 KTRY,DTRY,QCAP,QFULL,WHEEL=32,8192,640,384,2048
 WDIG=((5,1),(7,1),(10,1),(11,1),(12,1),(13,1))
 GCAP,RCAP,KCAP,KCAP0,SCREEN,CMP1,D0,KRES=575000,206,680,710,0,10,82,5
TABLE_BUCKETS=6*_DPW
TABLE_RECORDS_PER_WORD=6
def table_words(wdig=P.WDIG): return _DPW
WS_R_SETUP=140+(GW*4*_DPW+GK-1)//GK+(P.QCAP//4+1)+5+64+3*256
def pop32_swar(x):
 x -= (x>>1)&0x55555555;x=(x&0x33333333)+((x>>2)&0x33333333)
 x=(x+(x>>4))&0x0f0f0f0f;x+=x>>8;x+=x>>16
 return x&63
def k4_scr(cv):
 _,eb_,P_,R_=c5(consts(cv))[:4]
 return (3*pop32_swar(R_&0x00F27618)+2*pop32_swar(R_&0x7F0D89E6)
        +2*((eb_>>1)&1)+((eb_>>2)&1)+((P_>>31)&1)-pop32_swar(P_&0x1FFFFFFE)+28)
K4_PASS_WC=748+4*295+52*(308+3*71+12*31)
K4_GUARD_G11,K4_GUARD_G13,K4_GUARD_G14,K4_GUARD_G15=55000,55000,55000,62000
WMAX_CAP,K4D_ST=489036384,6
class CapStop(Exception): pass
WS_R_DRAW=128
WS_R_ITER=320
WS_R_SCAN=280
class GateFullStop(Exception): pass
class HR:
 def __init__(s,key,m):s.k=key;s.c=0;s.m=m
 def blk16(s):
  k=s.k;h=[k&M,(k>>32)&M,(k>>64)&M,(k>>96)&M];c=s.c;s.c+=2;s.m.xc+=2*(GSHA+GW)
  return compress(IV,h+[c&M]+[0]*11)[::-1]+compress(IV,h+[(c+1)&M]+[0]*11)[::-1]
class Attack:
 def __init__(s,win=P.WIN,seed=None,check=False,k4=False,screen=None,wmax=1<<60,rng=None):
  s.wmax=wmax;s.screen=P.SCREEN if screen is None else screen;s.k4=k4
  s.m=Mach();s.win=win;s.check=check;s.W=table_words()
  s.rnd=HR(seed or 0,s.m) if rng is None else rng
  s.st={"f9":0,"f8":0};s.idc0=256;s.cv_id=0;s.cv_try=False
  s.C9=T124_C9;s.C9P=s.C9|(1<<64);s.gR=None;s.gl=0;s.glx=0;s.gk=""
  s.k4D_a=[0]*1258;s.k4D_u=[0]*1258;s.k4D_n=0;s.m0=None;s.found=None;s.success=False;s.k4C_keys=None;s.k4C_bmp=None;s.k4C_cnt=0;s.ws_ops=0;s.gate_full=False
  s.f0_cost=679;s.f1_cost=F1_COST;s.xs=None;s.st_step=None;s.cnid=None;s.idc=256;s.it=0;s.tab=None;s._ge=None;s._rese=None
 def wsg(s,R):
  w=s.wmax
  if w:
   s.m.xc+=314+253+192
   if s.m.o+s.m.xc+GK*R+XGR>w:s.st["k4_capped"]=1;raise CapStop
 def ws(s,cv=None):
  m=s.m;t0=m.o;s.m0=None;s.skip=False;dp=0;s.wsg(16);m.o+=8*GW+2*(CMP32+BR)
  pf=(cv is None and s.win>(1<<21) and not s.screen);nd=1024 if pf else 1;kg=10 if pf else 1
  ts=m.gZ(1<<30,kg);tc=m.gZ(None,kg);tm=m.gZ(None,kg);fcv=cv
  for _ci in range(nd):
   m.o+=ADD32+CMP32+BR;cvc=fcv
   while True:
    dr=cvc is None or s.cv_try;s.wsg(WS_R_DRAW if dr else 8);m.o+=4*(EQ32+BR)+2*BR
    if dr: blk=s.rnd.blk16();m.o+=GB*18;m0c=blk;cvc=compress(IV,blk);m.o+=GSHA
    else: m0c=s.m0
    s.cv_try=True
    if dr and s.screen:
     t_=m.o;m.o+=GK*4;S=k4_scr(cvc);m.o+=GK*65
     if m.jgs(S,34): m.o+=GK*3
     if s.check: s.__dict__.setdefault("scr",[]).append((S,m.o-t_))
     if m.jgs(S,34):
      dp=m.ad6(dp,1)
      if s.check: s.st["ddraws"]=s.st.get("ddraws",0)+1
      if m.jge6(dp,P.DTRY): s.skip=True;return
      cvc=None;continue
    break
   if pf:
    w_,e_,a_,b_,c_,d_=consts(cvc);mv_=a_^b_;cc_=(w_+(a_&b_)+(c_&d_)+2+(mv_&~1))&M
    px_=2*pop32_swar(e_)+5*pop32_swar((~mv_)&M&~1)+5*pop32_swar((c_^d_)&M)+2*pop32_swar(cc_)
    mi=0;mv=ts[0]
    for ti_ in range(1,kg):
     if ts[ti_]>mv: mv=ts[ti_];mi=ti_
    if px_<mv: ts[mi]=px_;tc[mi]=cvc;tm[mi]=m0c
    m.o+=GK*14+4*(6*AND32+5*ADD32)+20*ADD32+kg*(CMP32+BR)+3*GW
   else: tc[0]=cvc;tm[0]=m0c
  bf0=1<<30;bp=None
  for ki in range(kg):
   cvc=tc[ki];m0c=tm[ki];s.wsg(WS_R_ITER);m.lim=(s.wmax-GK*WS_R_ITER) if s.wmax else 0
   try: ge,rese=build_even_only(consts(cvc),m);m.gR(ge.nr);m.xc+=ge.nr*32
   finally:m.lim=0
   s.wsg(WS_R_SCAN);f0c=0;opa=ge.op
   for ri_ in range(ge.nr):
    if m.gL(opa[ri_],0)!=OP_NOT: f0c+=1;m.o+=ADD32
    m.o+=EQ8+BR+ADD32+CMP32+BR
   m.o+=2*(CMP32+BR)
   if f0c<bf0: bf0=f0c;bp=(cvc,m0c,ge,rese);m.o+=28*GW
  m.o+=CMP32+BR+27*GW;cv,s.m0,ge,rese=bp
  s.f0_cost=bf0;s._ge=ge if s.check else None;s._rese=rese if s.check else None;ts=tc=tm=None
  s.wsg(WS_R_SETUP)
  s.cv=cv;s.cv_id+=1;s.c=consts(cv);cw,eb,cv0,cv1,cv4,cv5=s.c
  s.Pv=cv0^cv1;s.mc=cv0&cv1;s.Rv=cv4^cv5;s.Gv=cv5;m.o+=GK*140
  s.CA1=(cv[6]+K[1]-cw)&M32;s.tab=[None]*s.W
  for ti_ in range(s.W): s.tab[ti_]=[0,0,0,0,0,0]
  m.o+=GW*4*s.W
  s.it=0;s.xs=[0]*256;s.st_step=[0]*256;s.cnid=[0]*256
  for li_ in range(256): s.xs[li_]=li_;s.cnid[li_]=li_
  m.o+=GK*64
  s.idc=s.idc0;s.k4C_keys=None;s.k4C_bmp=None;s.k4C_cnt=0;s.ws_ops=m.o;m.tick("window_setup",t0)
 def k4d(s,a,u):
  m=s.m;t0=m.o
  if s.k4C_keys is None: s.k4C_keys=m.gZ(0,2048);s.k4C_bmp=m.gZ(0,8);s.k4C_cnt=0
  keys=s.k4C_keys;bmp=s.k4C_bmp;cnt=s.k4C_cnt
  p=(a<<32)|u;h=(a^u)>>21;m.o+=XOR32+2*ADD32;n=0
  while True:
   z=h>>8;b=h&255;m.o+=AND64+EQ32+BR
   if not ((bmp[z]>>b)&1):
    m.o+=CMP32+BR;n=int(cnt<1258)
    if n: keys[h]=p;bmp[z]|=1<<b;s.k4C_cnt=cnt+1;m.o+=2*GW+OR64+ADD32
    break
   m.o+=2*EQ32+AND8+BR
   if keys[h]==p: n=0;break
   h=(h+1)&2047;m.o+=ADD32+AND32
  m.tick("k4",t0);return n
 def k4_eval(s,a0,a1,u):
  m=s.m;t0=m.o
  try:
   s.cap(K4_GUARD_G11,"g11");s.k4q(a0,a1,u);idx_=s.k4D_n;s.k4D_a[idx_]=a0;s.k4D_u[idx_]=u;s.k4D_n=idx_+1;m.o+=GW*4
   last=s.k4C_cnt>=1258
   s.cap(1 if last else 76864,"gate_full");m.o+=GK*1
   s.gate_full=last
  finally: m.tick("k4",t0)
 def _k4m(s,a0,a1,a2,x3,w9,fi,Dv,Tv):
  m=s.m;W=mkw(m,s.cv,a0,a1,a2,x3)
  if s.check:assert W==kw(s.cv,a0,a1,a2,x3)
  return W if m.eq3(W[9],w9) and m.eq3(mx17(m,W),W17PUB) and mF(m,W[fi],Dv,Tv) else None
 def k4q(s,a0,a1,u):
  m=s.m;mx,mr,mad,msb,mld=m.x,m.r,m.ad,m.sb,m.ld;m.o+=GB*6;m.xc+=GW*40
  if s.check: s.st["k4q"]=s.st.get("k4q",0)+K4_UPREF3
  cv0,cv1,cv2,cv4,cv5=s.cv[0],s.cv[1],s.cv[2],s.cv[4],s.cv[5]
  o6,x6,a6,d3,u3,q3=m.o6,m.x6,m.a6,m.d3,m.u3,m.q3
  a0c0=x6(a0,cv0);z=a6(a0,cv0);maj0=x6(z,a6(cv1,a0c0))
  s0a0=x6(x6(q3(a0,2),q3(a0,13)),q3(a0,22));s0a1=x6(x6(q3(a1,2),q3(a1,13)),q3(a1,22))
  e1=u3(u3(d3(cv2,a1),s0a0),maj0);e0=d3(a0,s.c[1]);maj1=x6(z,a6(a1,a0c0))
  s1e1=x6(x6(q3(e1,6),q3(e1,11)),q3(e1,25));ch1=x6(a6(e1,e0),a6(e1^M32,cv4))
  w=u3(u3(u3(u3(u3(0,s0a1),maj1),cv5),s1e1),ch1);w=u3(w,K[2])
  w18=w&0x3FFFF;tzw=(w18&-w18).bit_length()-1 if w18 else 18;m.o+=GW*4
  for _FAM,_MID,_TOP,_Q in _CORE_TABS:
   for lo22,lo22_w17,blks,gidx in _FAM:
    r0=m.fam(lo22_w17,u,w)
    r22=r0&0x3FFFFF;tz0=(r22&-r22).bit_length()-1 if r22 else 22;m.o+=GW*4
    r1_val=None;r2_val=[None,None,None]
    for P_,nlanes in blks:
     LM=(1<<nlanes)-1;y=[0]*32;cw=kw_=acc=0;m.xc+=17466
     for i in range(18):
      p=mld(P_,i)
      if i<tzw:
       y[i]=p
       if i==0: cw=0
      elif i==tzw: y[i]=m.n(p);cw=p
      else:
       m.o+=BR
       if (w>>i)&1:
        y[i]=m.n(mx(p,cw))
        if i<17: cw=mr(p,cw)
       else:
        y[i]=mx(p,cw)
        if i<17: cw=m.a(p,cw)
     for i in range(22):
      yi=y[i]
      if i<tz0:
       v=yi
       if i==0: kw_=0
      elif i==tz0: v=m.n(yi);kw_=yi
      else:
       m.o+=BR
       if (r0>>i)&1: v=m.n(mx(yi,kw_));kw_=mr(yi,kw_)
       else: v=mx(yi,kw_);kw_=m.a(yi,kw_)
      if i<14: y[18+i]=mx(mx(v,y[i+7]),y[i+3])
      else:
       e=mx(v,mx(mx(y[(i+7)&31],y[i-14]),y[i+3]))
       acc=(e if LM==ONES else mr(e,m.n(LM))) if i==14 else mr(acc,e)
     if not m.jnz(m.n(acc)): m.o+=GB*4;continue
     if r1_val is None:
      r1_val=[0]*3
      for di,d1_off in enumerate(_MID): m.o+=GW*3;r1_val[di]=(r0+d1_off)&M
     k22,acc22=kw_,acc
     for d1 in range(3):
      k1,acc1=k22,acc22;alive=True;rv1=r1_val[d1]
      for i in range(22,29):
       yi=y[i];m.o+=BR
       if (rv1>>i)&1: v=m.n(mx(yi,k1));k1=mr(yi,k1)
       else: v=mx(yi,k1);k1=m.a(yi,k1)
       acc1=mr(acc1,mx(v,mx(mx(y[(i+7)&31],y[i-14]),y[i+3])))
       if not m.jnz(m.n(acc1)): alive=False;break
      if not alive: continue
      if r2_val[d1] is None:
       r2_val[d1]=[0]*4
       for di,d2_off in enumerate(_TOP): m.o+=GW*3;r2_val[d1][di]=(rv1+d2_off)&M
      for d2 in range(4):
       kw2,acc2=k1,acc1;rv2=r2_val[d1][d2]
       for i in range(29,32):
        yi=y[i];m.o+=BR
        if (rv2>>i)&1:
         v=m.n(mx(yi,kw2))
         if i<31:
          kw2=mr(yi,kw2)
        else:
         v=mx(yi,kw2)
         if i<31:
          kw2=m.a(yi,kw2)
        acc2=mr(acc2,mx(v,mx(y[(i+7)&31],y[i-14])))
       h2=m.n(acc2);m.o+=GB*6
       while m.jnz(h2):
        s.cap(K4_GUARD_G13,"g13")
        lo=h2&-h2;j=lo.bit_length()-1;h2 ^= lo;m.o+=GK*3;x=0
        for b_ in range(32):
         x=m.o6(x,m.ne(m.a(y[b_],lo),0)<<b_)
        if s.check: assert x==sum(((y[b_]>>j)&1)<<b_ for b_ in range(32))
        if s.check: s.st["k4s"]=s.st.get("k4s",0)+1
        if s.check: assert s0(x)==((x+r2_val[d1][d2])&M)
        a2=(x-w)&M;w9=(T124_C9-a1)&M
        pU=a2|W9C[0];pV=a2&W9C[0];pP9=(a1+W9C[1])&M;pP10=(a2+W9C[2])&M;m.o+=GK*4
        cs=_Q[gidx[d1][d2]][1]
        for a3 in cs:
         s.cap(K4_GUARD_G14,"g14")
         e11=(a3+W9C[3])&M;e10=(pP10-(W9C[4]^(a3&W9C[5])))&M
         e9=(pP9-((a3&pU)|pV))&M
         pw9=(W9C[6]-e9-((e11&W9C[7])|(e10&W9C[8])))&M;m.o+=GW*20
         if pw9!=w9: continue
         if s._k4m(a0,a1,a2,a3,w9,10,D10,T10) is None: continue
         if s.check: s.st["k4_w17a"]=s.st.get("k4_w17a",0)+1
         for b3 in cs:
          s.cap(K4_GUARD_G15,"g15")
          Wm=s._k4m(a0,a1,a2,b3,w9,8,D8,T8)
          if Wm is None: continue
          m.o+=2*GSHA
          if s.check: s.st["k4_w17"]=s.st.get("k4_w17",0)+1
          _o=m.o;V2=[0]*16
          for i_v in range(16): V2[i_v]=m.d3(Wm[i_v],K4_DL[i_v])
          m.xc+=m.o-_o+16*(314+445);m.o=_o
          m.xc+=XEQ
          if compress(s.cv,Wm)==compress(s.cv,V2):
           s.found=(s.m0,Wm,V2);s.success=True;m.xc+=2*16*GW
         break
 def claw(s,a,b):
  m=s.m;t0=m.o
  if m.jnz(m.a(a,1)): a0,u=b,a
  else: a0,u=a,b
  m.mv()
  if s.check: assert fstep(a0,s.c)==fstep(u,s.c) and (a0&1)==0 and (u&1)==1
  a1u=m.ad(m.ad(ms0(m,u),a0),s.CA1);W9=m.sb(s.C9P,a1u)
  z9=ms0(m,m.a(m.r(W9,m.slc(m.ad(W9,D9),128)),M32_2))
  ok=m.jeq(s32(m,m.src(z9,128),z9),T9)
  if s.check:
   a1c=recover_a1(s.cv,a0,u);Wk=kw(s.cv,a0,a1c,*K4_Q[0][2]);Wx=expand(Wk,18)
   assert (W9&M32)==((T124_C9-a1c)&M)==Wk[9] and Wx[16]==G16 and Wk[1]==u and ok==inF(Wk[9],D9,T9)
  m.tick("claw_filter",t0)
  if not ok: return 0
  a1=m.a(a1u,M32)
  if s.check: s.st["f9"]+=1
  if s.k4 and s.k4d(a0,u):
   s.k4_eval(a0,a1,u)
   if s.gate_full: raise GateFullStop
  return int(s.success)
 def _hit_dp(s,l_idx,xval,cur_it):
  m=s.m;r_dp=xval>>6;wd=((r_dp<<5)+(r_dp<<4)+(r_dp<<1)+r_dp)>>17;ck=r_dp&1023
  row=s.tab[wd];cur_len=cur_it-s.st_step[l_idx];cur_id=s.cnid[l_idx];ho=3*ADD32+SUB32
  col_flag=0;old_len=0;old_nid=0;min_slot=0;min_len=1<<30;ins_done=0
  for sl in range(6):
   val=row[sl];ho+=AND64+EQ32+BR
   if val==0:
    row[sl]=(ck<<30)|((cur_len&0x3FF)<<20)|(cur_id&M20);ins_done=1;break
   sl_ck=val>>30;sl_len=(val>>20)&0x3FF;ho+=EQ32+BR
   if sl_ck==ck:
    col_flag=1;old_len=sl_len;old_nid=val&M20;ho+=CMP32+BR
    if cur_len>=sl_len: row[sl]=(ck<<30)|((cur_len&0x3FF)<<20)|(cur_id&M20)
    ins_done=1;break
   ho+=CMP32
   if sl_len<min_len: min_len=sl_len;min_slot=sl
  if not ins_done:
   ho+=CMP32+BR
   if cur_len>=min_len: row[min_slot]=(ck<<30)|((cur_len&0x3FF)<<20)|(cur_id&M20)
  m.o+=ho
  if col_flag: s._resolve_claw(cur_len,cur_id,old_len,old_nid)
  m.o+=CMP32+BR
  if s.idc<(1<<20):
   nx=s.idc;s.xs[l_idx]=nx;s.cnid[l_idx]=nx;s.st_step[l_idx]=cur_it;s.idc=nx+1;m.o+=ADD32
 def _adv8(s,x,diff):
  m=s.m;cw,eb=s.c[0],s.c[1];Pv,mc,Rv,Gv=s.Pv,s.mc,s.Rv,s.Gv;f0c=s.f0_cost;f1c=s.f1_cost;so=SUB32
  while diff>=8:
   so+=CMP32+BR+SUB32
   for _ in range(8):
    so+=BR
    if x&1: x=((((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))-x)&M;so+=f1c
    else: e0=(x+eb)&M;x=(cw+(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))+((x&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-x)&M;so+=f0c
   diff-=8
  so+=CMP32+BR
  while diff>0:
   so+=CMP32+BR+SUB32+BR
   if x&1: x=((((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))-x)&M;so+=f1c
   else: e0=(x+eb)&M;x=(cw+(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))+((x&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-x)&M;so+=f0c
   diff-=1
  m.o+=so+CMP32+BR
  return x
 def _resolve_claw(s,lA,nA,lB,nB):
  m=s.m;cw,eb=s.c[0],s.c[1];Pv,mc,Rv,Gv=s.Pv,s.mc,s.Rv,s.Gv
  f0c=s.f0_cost;f1c=s.f1_cost;a=nA;b=nB;s.cap(17000,"g6");so=CMP32+BR
  if lA>lB: m.o+=so;a=s._adv8(a,lA-lB);rem=lB;so=0
  else:
   so+=CMP32+BR
   if lB>lA: m.o+=so;b=s._adv8(b,lB-lA);so=0
   rem=lA
  m.o+=so
  if m.jeq(a,b,32): return
  ax=[0]*9;bx=[0]*9;so=0
  while rem>=8:
   so+=CMP32+BR+SUB32;ax[0]=a;bx[0]=b
   for t_ in range(8):
    so+=2*BR
    if a&1: a=((((a>>7)|(a<<25))^((a>>18)|(a<<14))^(a>>3))-a)&M;so+=f1c
    else: e0=(a+eb)&M;a=(cw+(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-a)&M;so+=f0c
    if b&1: b=((((b>>7)|(b<<25))^((b>>18)|(b<<14))^(b>>3))-b)&M;so+=f1c
    else: e0=(b+eb)&M;b=(cw+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+((b&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-b)&M;so+=f0c
    ax[t_+1]=a;bx[t_+1]=b
   rem-=8;m.o+=so;so=0
   if m.jeq(a,b,32):
    lo=0;hi=8
    for _ in range(3):
     mid=(lo+hi)>>1
     if m.jeq(ax[mid],bx[mid],32): hi=mid
     else: lo=mid
    pa=ax[hi-1];pb=bx[hi-1];m.o+=AND8+EQ8+BR
    if (pa^pb)&1: s.success=bool(s.success+s.claw(pa,pb))
    return
  so+=CMP32+BR
  while rem>0:
   so+=CMP32+BR+SUB32+2*BR
   if a&1: na=((((a>>7)|(a<<25))^((a>>18)|(a<<14))^(a>>3))-a)&M;so+=f1c
   else: e0=(a+eb)&M;na=(cw+(((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-a)&M;so+=f0c
   if b&1: nb=((((b>>7)|(b<<25))^((b>>18)|(b<<14))^(b>>3))-b)&M;so+=f1c
   else: e0=(b+eb)&M;nb=(cw+(((b>>2)|(b<<30))^((b>>13)|(b<<19))^((b>>22)|(b<<10)))+((b&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-b)&M;so+=f0c
   rem-=1;m.o+=so;so=0
   if m.jeq(na,nb,32):
    m.o+=AND8+EQ8+BR
    if (a^b)&1: s.success=bool(s.success+s.claw(a,b))
    return
   a,b=na,nb
  so+=CMP32+BR;m.o+=so
 def _cutscan_scalar(s,cur_it):
  s.cap(76864,"g2");m=s.m;co=256*(SUB32+CMP32+BR);xs=s.xs;ss=s.st_step;cn=s.cnid
  for l_ in range(256):
   if cur_it-ss[l_]>=768 and s.idc<(1<<20):
    nx=s.idc;xs[l_]=nx;cn[l_]=nx;ss[l_]=cur_it;s.idc=nx+1;co+=ADD32
  m.o+=co
 def cap(s,R,k=""):
  m=s.m;w=s.wmax
  if w:
   assert (m.o+GK*R)>>64==0 and w>>64==0;m.o+=314+253;m.xc+=192
   if s.gR is not None: assert m.o-s.gl<=s.gR and m.xc-s.glx<=XGR,s.gk
   s.gl=m.o;s.glx=m.xc;s.gR=GK*R;s.gk=k
  if w and m.o+m.xc+GK*R+XGR>w: s.st["k4_capped"]=1;m.o+=GK*3;raise CapStop
 def run_window(s,cv=None,iters=None):
  s.success=False
  try:s.ws(cv)
  except CapStop:s.skip=True
  s.gR=None
  if s.skip:
   assert s.wmax is None or s.m.o<=s.wmax
   return s.st
  m=s.m;lim1=iters if iters else s.win // 256;lim2=(lim1*3) // 2;M_=M
  cw,eb=s.c[0],s.c[1];Pv,mc,Rv,Gv=s.Pv,s.mc,s.Rv,s.Gv
  f0_c=s.f0_cost+BR+6*OR1;f1_c=s.f1_cost+BR+6*OR1
  xs=s.xs;chk=s.check;ge=s._ge;rese=s._rese;mo=0;chk_ev=chk_od=0
  try:
   for fp in (1,2):
    if fp==2:
     if s.win<=(1<<21) or s.success or s.gate_full: break
     start_it=lim1+1;end_it=lim2
    else: start_it=1;end_it=lim1
    for cur_it in range(start_it,end_it+1):
     if s.success or s.gate_full: break
     s.it=cur_it
     if ((cur_it-1)&15)==0: m.o+=mo;mo=0;s.cap(15424,"g8")
     for base in range(0,256,16):
      dp_mask=0
      for l_ in range(base,base+16):
       x=xs[l_]
       if x&1:
        nv=((((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))-x)&M_;mo+=f1_c
        if chk and chk_od<32: assert _eval_gen(_F1_G,_F1_R,x)==nv;chk_od+=1
       else:
        e0=(x+eb)&M_;nv=(cw+(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))+((x&Pv)^mc)+(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))+((e0&Rv)^Gv)-x)&M_;mo+=f0_c
        if chk and chk_ev<32: assert _eval_gen(ge,rese,x)==nv;chk_ev+=1
       xs[l_]=nv
       if not (nv&63): dp_mask |= 1<<(l_-base)
      mo+=EQ32+BR
      if dp_mask:
       m.o+=mo;mo=0;s.cap(13129,"g1");ho=0;mm=dp_mask
       while mm:
        ho+=CTZ16+XOR32+EQ32+BR;lb=mm&-mm;k_=lb.bit_length()-1;mm ^= lb
        m.o+=ho;ho=0;l_=base+k_;s._hit_dp(l_,xs[l_],cur_it)
       m.o+=ho+EQ32+BR
     if (cur_it&255)==0 and cur_it>=768: m.o+=mo;mo=0;s._cutscan_scalar(cur_it)
   m.o+=mo;mo=0;s.cap(11328,"g10")
  except (CapStop,GateFullStop): m.o+=mo
  assert s.wmax is None or s.m.o<=s.wmax
  return s.st
G48_W=(
  31536,107136,66096,222336,378432,1285632,793152,2668032,
  189216,642816,396576,1334016,80056,279344,168352,588208,
  778320,2656560,1632336,5524848,382224,1306784,801808,2719776,
  15768,53568,33048,111168,189216,642816,396576,1334016,
  94608,321408,198288,667008,166264,562560,344664,1167056,
  1564992,5318016,3275328,11037120,770016,2616832,1610720,5431168,
)
K4_SETUP=_K4_BUILD_OPS+65536
K4_SETUP_PRICED=1140000000
K4_MEM=(
  32*table_words()+32*18*K4_BLKS3+3072
 +4111*36+2592*36+4448+(K4_NG3*16+K4_NC3*4+296)
 +(256+3076)+11609+1258*8+2560
)
K4_DIV=0.011965031061108585
B_CLAW=3000000
W_SAFE=WMAX_CAP-B_CLAW
R_LB,EN_LB=0.9999930171643273,4424756.50
K4_DELTA=9.094947017729282e-13
K4_BW=12368300927561698411574
G_BW=4867441183914082697216
K4_MEAN_BOUND=443491598
K4_GLOBAL_BUDGET=5485237543111719356458968063962
WMAX_G=312983285760
MEAN_G=72780426956
K4_GLOBAL_G=G_BW*MEAN_G
XEQ=8*EQ32+7*OR1+BR  # 8 x 32-bit word equalities OR-reduced + branch (703 gates under caps-v7)
XGR=GW*40+17466*K4_BLKS3+XEQ+32768  # max xc between guards (g15 adds V2 18,192 + XEQ + 2*16*GW 10,048 + cap 192 + 4,096 margin across all K4_BLKS3 blocks)
XC_MAX=WMAX_G//32
K4_DRV=32
K4_INIT=640
K4_N_TOTAL=K4_GLOBAL_BUDGET+K4_BW*K4_DRV+K4_SETUP_PRICED+2812*(1<<43)
def k4_budget_cap(spent):
 assert 0<=spent<=K4_GLOBAL_G
 r=K4_GLOBAL_G-spent;return WMAX_G if WMAX_G<r else r
def k4_mk(i,cap,seed0):
 return Attack(seed=(seed0+i)&((1<<128)-1),k4=True,wmax=cap)
def k4_drive(seed0,mk=k4_mk,nw=G_BW):
 assert seed0 is not None and 0<=seed0<(1<<128)  # the run's coin: one uniform 128-bit draw from the model's randomness source, supplied by the caller
 sp=dv=0
 for i in range(nw):
  dv+=K4_DRV;A=mk(i,k4_budget_cap(sp),seed0);A.m.o+=GK*K4_INIT;A.run_window();assert A.m.xc<=XC_MAX;sp+=A.m.o+A.m.xc
  if A.success or sp>=K4_GLOBAL_G: return A.success,sp,dv,A.found
 return False,sp,dv,None
assert (K4_NG,K4_NC,K4_BLKS,K4_UPREF)==(48,1088,52,12928) and (K4_NG3,K4_NC3,K4_BLKS3)==(384,7616,156)
assert sum(G48_W)==62955816
assert TABLE_BUCKETS==6*_DPW and table_words()==_DPW
assert K4_MEM-(4111*36+2592*36+4448)+48382+32*54<=1<<20
assert K4_SETUP<=K4_SETUP_PRICED
assert K4_N_TOTAL==5485237938897373773047995683226+40000000
assert K4_PASS_WC+1000<K4_GUARD_G11 and K4_PASS_WC+583+1000<K4_GUARD_G14 and K4_PASS_WC+6184+1000<K4_GUARD_G15
for _gi in range(48):assert h4ok(K4_Q[_gi][2][0],K4_Q[_gi][2][1])
class Sw:
 def __init__(w,L):
  w.L=L;w.m=int.from_bytes(M.to_bytes(8,"little")*L,"little")
  w.o=int.from_bytes((1).to_bytes(8,"little")*L,"little")
 def bc(w,c): return (c&M)*w.o
 def rnd(w,rng): return rng.getrandbits(64*w.L)&w.m
 def S1(w,e): return (((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&w.m
 def S0(w,a): return (((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&w.m
 def s1(w,u): return (((u>>17)|(u<<15))^((u>>19)|(u<<13))^(u>>10))&w.m
 def s0(w,v): return (((v>>7)|(v<<25))^((v>>18)|(v<<14))^(v>>3))&w.m
 def neg(w,z): return ((z&w.m)^w.m)+w.o
 def zero(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;out=[]
  while f: lo=f&-f;out.append((lo.bit_length()-1)>>6);f ^= lo
  return out
 def get(w,x,i): return (x>>(64*i))&M
PIN={16: 0x9776869e,17: 0x771adf7e}
MASK8,MASK9=0xCC19E60C,0xF9983C0F
_CA_TXT={18: "=u"+"="*30}
_CE_TXT={
  18: "0=======0=====100==000=0=======0",19: "============u=============n=====",
  20: "======uu=======u================",22: "=u"+"="*30,23: "=0"+"="*30,
}
_LIN=(
  (0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),
  (0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),
  (0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0),
)
DA_TAIL=[];_EQ=None;_CAr={};_CEr={};_NF={}
def _cell(s):
 m=v=d=0
 for i,c in enumerate(s):
  b=1<<(31-i);m |= b*(c in "01un");v |= b*(c in "1u");d |= b*(c in "un")
 return (m,v,M,d)
def _init_smc():
 global _EQ
 if _NF: return
 DA_TAIL.extend((BA[t+4]^CA[t+4],BE[t+4]^CE[t+4]) for t in range(39))
 _EQ=_cell("="*32)
 for t in range(18,24): _CAr[t]=_cell(_CA_TXT.get(t,"="*32));_CEr[t]=_cell(_CE_TXT.get(t,"="*32));_NF[t]=bin(_CEr[t][0]).count("1")
def _fd_tail(cv,w):
 x=traj(cv,w,39);y=traj(cv,k4_second(w),39)
 for t in range(16,39):
  if (x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DA_TAIL[t]: return t
 return 39
def _xd(w):
 w=list(w)
 w[1]=(W17PUB-s1(w[15])-w[10]-s0(w[2]))&M
 w[0]=(G16-s1(w[14])-w[9]-s0(w[1]))&M
 A={r: BA[r+4] for r in range(12,16)};E={r: BE[r+4] for r in range(12,16)}
 for i in range(15,-1,-1):
  A[i-4]=(E[i]-A[i]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M
  E[i-4]=(E[i]-A[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i]-w[i])&M
 cv=[A[-1],A[-2],A[-3],A[-4],E[-1],E[-2],E[-3],E[-4]]
 At,Et,_=traj(cv,w,21);Bt,Ft,_=traj(cv,k4_second(w),21)
 f=lambda t: (At[t]^Bt[t])==(BA[t]^CA[t]) and (Et[t]^Ft[t])==(BE[t]^CE[t])
 return int(f(22))*(1+int(f(23)))
def _members(mask,D,T):
 out=[];sub=0
 while True:
  if inF(sub,D,T): out.append(sub)
  sub=(sub-mask)&mask
  if sub==0: return out
def _build_group_dp(gi):
 cs=K4_Q[gi][1];C=[_k4class(a3) for a3 in cs];L=(1<<len(C))-1
 V=[((c[3]-s1(T124_W[3])-c[2])&M,c[2],c[0],c[1]) for c in C]
 PL=[[sum(((v[q]>>b)&1)<<l for l,v in enumerate(V)) for q in range(4)] for b in range(32)]
 cp=[0]*6;Vv=[0]*4;pm=[0]*16;pb=[0]*16;qm=[0]*16;qb=[0]*16;ov=[0]*16;op=[0]*16;oc=[0]
 F=[None]*33;F[32]={(s,v): L for s in range(3) for v in range(8)}
 for i in range(31,-1,-1):
  D={};Fi1=F[i+1];kb,tb,ab,eb=PL[i]
  for s in range(3):
   n=_K4LV_N[s*33+i]
   for v in range(8<<n):
    acc=0
    for x in (0,1):
     pc=_k4st_flat(i,s,v,x,kb,tb,ab,eb,L,cp,Vv,pm,pb,qm,qb,ov,op,oc)
     for ix in range(pc):acc |= op[ix]&Fi1.get((s,ov[ix]),0)
    if acc: D[(s,v)]=acc
  F[i]=D
 cls_counts=[];cls_dps=[]
 for l in range(len(C)):
  K_,T_,A_,E_=V[l];dp=[{} for _ in range(33)]
  for st,mk in F[32].items():
   if (mk>>l)&1: dp[32][st]=1
  for i in range(31,-1,-1):
   kb,tb,ab,eb=(K_>>i)&1,(T_>>i)&1,(A_>>i)&1,(E_>>i)&1
   for st,mk in F[i].items():
    if not ((mk>>l)&1): continue
    tot=0;s_=st[0];v_=st[1]
    for x in (0,1):
     pc=_k4st_flat(i,s_,v_,x,kb,tb,ab,eb,1,cp,Vv,pm,pb,qm,qb,ov,op,oc)
     for ix in range(pc):
      if op[ix]&1:tot+=dp[i+1].get((s_,ov[ix]),0)
    if tot: dp[i][st]=tot
  cls_counts.append(sum(dp[0].get((s,0),0) for s in range(3)));cls_dps.append(dp)
 tot_g=sum(cls_counts);assert tot_g==G48_W[gi]
 def sample(rng):
  u=rng.randrange(tot_g);l=0
  while u>=cls_counts[l]: u -= cls_counts[l];l+=1
  K_,T_,A_,E_=V[l];dp=cls_dps[l];st=None
  for s in range(3):
   c=dp[0].get((s,0),0)
   if u<c: st=(s,0);break
   u -= c
  a2=0
  for i in range(32):
   kb,tb,ab,eb=(K_>>i)&1,(T_>>i)&1,(A_>>i)&1,(E_>>i)&1;s_=st[0];v_=st[1]
   for x in (0,1):
    pc=_k4st_flat(i,s_,v_,x,kb,tb,ab,eb,1,cp,Vv,pm,pb,qm,qb,ov,op,oc)
    for ix in range(pc):
     ns=(s_,ov[ix]);c=dp[i+1].get(ns,0)
     if u<c: a2 |= x<<i;st=ns;break
     u -= c
    else: continue
    break
  return a2,cs[l]
 return cs,sample
class _St: pass
def _cp(s):
 n=_St();n.xa,n.xe,n.xw=s.xa[:],s.xe[:],s.xw[:];n.ya,n.ye,n.yw=s.ya[:],s.ye[:],s.yw[:];return n
def _wd(s,u):
 return s1(s.yw[u-2])-s1(s.xw[u-2])+s.yw[u-7]-s.xw[u-7]+K4_DL[u-16]+s0(s.yw[u-15])-s0(s.xw[u-15])
def _sconsts(s,t):
 xa,xe,ya,ye=s.xa,s.xe,s.ya,s.ye;i=t+4
 rx=xa[i-4]+xe[i-4]+S1(xe[i-1])+CH(xe[i-1],xe[i-2],xe[i-3])
 ry=ya[i-4]+ye[i-4]+S1(ye[i-1])+CH(ye[i-1],ye[i-2],ye[i-3])
 cx=-xa[i-4]+S0(xa[i-1])+MAJ(xa[i-1],xa[i-2],xa[i-3])
 cy=-ya[i-4]+S0(ya[i-1])+MAJ(ya[i-1],ya[i-2],ya[i-3])
 d=_wd(s,t);de=ry-rx+d
 return cx&M,(rx+K[t])&M,de&M,(de+cy-cx)&M,d&M,cy&M
def _setrow(s,t,ex):
 cx,rx,de,_,d,cy=_sconsts(s,t);i=t+4
 s.xe[i]=ex;s.xw[t]=(ex-rx)&M;s.xa[i]=(ex+cx)&M
 s.ye[i]=(ex+de)&M;s.yw[t]=(s.xw[t]+d)&M;s.ya[i]=(s.ye[i]+cy)&M
def _dok(c,D):
 m,v,dm,d=c;cs=1
 for b in range(32):
  ns=0;db=(D>>b)&1
  for cin in (0,1):
   if (cs>>cin)&1:
    for xb in (0,1):
     if ((m>>b)&1) and xb!=((v>>b)&1): continue
     if ((dm>>b)&1) and (db^cin)!=((d>>b)&1): continue
     ns |= 1<<((xb&db)|(xb&cin)|(db&cin))
  cs=ns
  if not cs: return False
 return True
def _cok(c,x,y): return (x&c[0])==c[1] and ((x^y)&c[2])==c[3]
def _rowokv(s,t,xw,ex,ax,yw,ye,ay):
 if not (_cok(_CAr[t],ax,ay) and _cok(_CEr[t],ex,ye) and _cok(_EQ,xw,yw)): return False
 if t!=18: return True
 for k1,r1,b1,k2,r2,b2,df in _LIN:
  v1=(ax if k1==0 else ex) if r1==18 else (s.xa if k1==0 else s.xe)[r1+4]
  v2=(ax if k2==0 else ex) if r2==18 else (s.xa if k2==0 else s.xe)[r2+4]
  if (((v1>>b1)^(v2>>b2))&1)!=df: return False
 return True
def _look1(s,t,ex,ax,ye,ay):
 i=t+5;d=_wd(s,t+1)&M
 if d: return False
 rx=s.xa[i-4]+s.xe[i-4]+S1(ex)+CH(ex,s.xe[i-2],s.xe[i-3])
 ry=s.ya[i-4]+s.ye[i-4]+S1(ye)+CH(ye,s.ye[i-2],s.ye[i-3])
 cx=-s.xa[i-4]+S0(ax)+MAJ(ax,s.xa[i-2],s.xa[i-3])
 cy=-s.ya[i-4]+S0(ay)+MAJ(ay,s.ya[i-2],s.ya[i-3])
 de=ry-rx+d
 return _dok(_CAr[t+1],(de+cy-cx)&M) and _dok(_CEr[t+1],de&M)
def _cands(s,t,nb,sw,rng):
 cx,rx,de,da,dw,cy=_sconsts(s,t)
 if dw: return []
 mA,vA,_,dA=_CAr[t];mE,vE,_,dE=_CEr[t];nx=t<23;m=sw.m
 xa,xe,ya,ye=s.xa,s.xe,s.ya,s.ye;i=t+4;bc=sw.bc;S0v,S1v=sw.S0,sw.S1
 DE,CX,DA,NM,VE,DEc,MA,VA,DAc=bc(de),bc(cx),bc(da),bc(~mE),bc(vE),bc(dE),bc(mA),bc(vA),bc(dA)
 if nx:
  CD=bc(ya[i-3]+ye[i-3]-xa[i-3]-xe[i-3]+_wd(s,t+1));CN=bc(xa[i-3]-ya[i-3])
  xe1,xe2,ye1,ye2,xa1,xa2,ya1,ya2=[bc(z) for z in (xe[i-1],xe[i-2],ye[i-1],ye[i-2],xa[i-1],xa[i-2],ya[i-1],ya[i-2])]
 good=[]
 for _ in range(nb):
  ex=(sw.rnd(rng)&NM)|VE;ey=(ex+DE)&m;ax=(ex+CX)&m;ay=(ax+DA)&m
  bad=(ex^ey^DEc)|((ax&MA)^VA)|(ax^ay^DAc)
  if nx:
   deu=(CD+S1v(ey)+(ye2^(ey&(ye1^ye2)))+sw.neg(S1v(ex)+(xe2^(ex&(xe1^xe2)))))&m
   bad |= (deu+S0v(ay)+((ay&(ya1|ya2))|(ya1&ya2))+sw.neg(S0v(ax)+((ax&(xa1|xa2))|(xa1&xa2)))+CN)&m
  good+=[sw.get(ex,q) for q in sw.zero(bad)]
 out=[]
 for ex in good:
  axv=(ex+cx)&M;yev=(ex+de)&M;xwv=(ex-rx)&M;ywv=(xwv+dw)&M;ayv=(yev+cy)&M
  if not _rowokv(s,t,xwv,ex,axv,ywv,yev,ayv): continue
  if nx and not _look1(s,t,ex,axv,yev,ayv): continue
  if t<22 and ((s1(ywv)-s1(xwv)+s.yw[t-5]-s.xw[t-5]+K4_DL[t-14]+s0(s.yw[t-13])-s0(s.xw[t-13]))&M): continue
  out.append(ex)
 return out
def _smc_start(w12_15=None):
 s=_St();s.xa=[0]*43;s.xe=[0]*43;s.ya=[0]*43;s.ye=[0]*43
 mx=_mpx[:]
 if w12_15 is not None: mx[12:16]=list(w12_15)
 s.xw=mx+[0]*23;s.yw=[(a+b)&M for a,b in zip(mx,K4_DL)]+[0]*23
 for r in range(15,20): s.xa[r],s.xe[r],s.ya[r],s.ye[r]=BA[r],BE[r],CA[r],CE[r]
 for t in (16,17): _setrow(s,t,PIN[t])
 return s
_SMC_CFG={18: (512,8),19: (2048,8),20: (2048,8),21: (128,4),22: (256,6),23: (4,1)}
def _smc(rng,w12_15=None,np_=100):
 _init_smc();Pt=[_smc_start(w12_15)]*np_;l2=0.0;SW={}
 for t in range(18,24):
  L,nb=_SMC_CFG[t];sw=SW.setdefault(L,Sw(L));pool=[]
  for pi,p in enumerate(Pt):
   for ex in _cands(p,t,nb,sw,rng): pool.append((pi<<32)|ex)
  if not pool: return None,None
  l2+=math.log2(len(pool) / (np_*nb*L))-_NF[t];P2=[]
  for _ in range(np_):
   e=pool[rng.randrange(len(pool))];s2=_cp(Pt[e>>32]);_setrow(s2,t,e&M);P2.append(s2)
  Pt=P2
 return Pt,l2
def _finals(s,sw,x8,x9):
 m=sw.m;bc=sw.bc;S0v,S1v,s0v,s1v=sw.S0,sw.S1,sw.s0,sw.s1
 if not hasattr(sw,"kp"): sw.kp=(bc(D8),bc(D9),[bc(K[t]) for t in range(39)])
 kb8,kb9,kb=sw.kp
 xw=[bc(v) for v in s.xw[:24]]+[0]*15;yw=[bc(v) for v in s.yw[:24]]+[0]*15
 xw[8],xw[9]=x8,x9;yw[8],yw[9]=(x8+kb8)&m,(x9+kb9)&m
 a,b,c,d=[bc(s.xa[i]) for i in (27,26,25,24)];e,f,g,h=[bc(s.xe[i]) for i in (27,26,25,24)]
 A,B,C,D=[bc(s.ya[i]) for i in (27,26,25,24)];E,F,G,H=[bc(s.ye[i]) for i in (27,26,25,24)]
 for t in range(24,39):
  xw[t]=(s1v(xw[t-2])+xw[t-7]+s0v(xw[t-15])+xw[t-16])&m
  yw[t]=(s1v(yw[t-2])+yw[t-7]+s0v(yw[t-15])+yw[t-16])&m;k=kb[t]
  t1=h+S1v(e)+(g^(e&(f^g)))+k+xw[t];t2=S0v(a)+((a&(b|c))|(b&c))
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&m,c,b,a,(t1+t2)&m
  t1=H+S1v(E)+(G^(E&(F^G)))+k+yw[t];t2=S0v(A)+((A&(B|C))|(B&C))
  H,G,F,E,D,C,B,A=G,F,E,(D+t1)&m,C,B,A,(t1+t2)&m
 return sw.zero((a^A)|(b^B)|(c^C)|(d^D)|(e^E)|(f^F)|(g^G)|(h^H))
def _verify_smc_hit(s,w8,w9):
 xw=s.xw[:];xw[8],xw[9]=w8,w9
 for t in range(23,15,-1): xw[t-16]=(xw[t]-s1(xw[t-2])-xw[t-7]-s0(xw[t-15]))&M
 w=xw[:16];A={r: s.xa[r+4] for r in range(12,16)};E={r: s.xe[r+4] for r in range(12,16)}
 for i in range(15,-1,-1):
  A[i-4]=(E[i]-A[i]+S0(A[i-1])+MAJ(A[i-1],A[i-2],A[i-3]))&M
  E[i-4]=(E[i]-A[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i]-w[i])&M
 cv=[A[-1],A[-2],A[-3],A[-4],E[-1],E[-2],E[-3],E[-4]]
 return compress(cv,w)==compress(cv,k4_second(w)),(A[0]&1)*2+(w[1]&1),cv,w,(A[0],A[1],A[2],A[3])
def _planted_check_all48(cv_base,seed):
 rng=random.Random(seed);found=0
 for kap,cs,(a2,a3) in K4_Q:
  a0=rng.getrandbits(32)&~1;a1=rng.getrandbits(32);W0=kw(cv_base,a0,a1,a2,a3)
  c_=consts(cv_base);e0=(a0+c_[1])&M
  e1=(cv_base[2]+a1-S0(a0)-MAJ(a0,cv_base[0],cv_base[1]))&M
  w2b=(-S0(a1)-MAJ(a1,a0,cv_base[0])-cv_base[5]-S1(e1)-CH(e1,e0,cv_base[4])-K[2])&M
  u_target=(kap+W17PUB+a2-s0((a2+w2b)&M))&M
  cv_p=list(cv_base);cv_p[6]=(cv_base[6]+W0[1]-u_target)&M
  Wp=kw(cv_p,a0,a1,a2,a3)
  assert Wp[1]==u_target and expand_w17(Wp)==W17PUB and Wp[9]==((T124_C9-a1)&M)
  A=Attack(win=1<<16,seed=1,check=True,k4=True,screen=0,wmax=1<<60)
  A.cv=cv_p;A.c=consts(cv_p);A.k4q(a0,a1,u_target)
  assert A.st.get("k4_w17a",0)>=1;found+=1
 return found
def _run_transplant(req):
 rows=[]
 for t in req["trials"]:
  i=t["trial"];sd=int(t["seed"][:16],16);obs=None
  if i==0:
   sfs_ok=int(compress(CV_PUB,_mpx)==compress(CV_PUB,M_PUB) and _mpx!=M_PUB)
   m1=Mach();s1e=stage1_sfs_step(m1,CV_PUB,list(_mpx),[0]*16,[0]*16);m3=Mach();bp,ni=stage1_campaign(m3,4,random.Random(sd),[0]*16);m2=Mach();stage2_t124_step(m2,E11_BASE,sd&0x1FFF,T124_W[3],T124_C9)
   assert s1e==1 and m1.o<=18157052 and m2.o<=1632000
   assert sfs_ok==1 and expand(_mpx,18)[16]==G16 and expand(_mpx,18)[17]==W17PUB
   A0,E0,_=traj(CV_PUB,_mpx,16);A1,E1,_=traj(CV_PUB,M_PUB,16)
   valid=w9_ok=tr_ok=0;w16s=set()
   for kap,cs,(a2,a3) in K4_Q:
    assert h4ok(a2,a3)==1;valid+=1
    w=kw(CV_PUB,BA[4],BA[5],a2,a3)
    if w[9]==((T124_C9-BA[5])&M): w9_ok+=1
    w16s.add(expand(w,18)[16])
    a,e,_=traj(CV_PUB,w,16);b,f,_=traj(CV_PUB,k4_second(w),16)
    assert a[16:20]==A0[16:20] and e[16:20]==E0[16:20] and b[16:20]==A1[16:20] and f[16:20]==E1[16:20]
    tr_ok+=1
   assert valid==48 and w9_ok==48 and tr_ok==48 and len(w16s)==1
   planted=_planted_check_all48(CV_PUB,sd);assert planted==48
   obs={
    "sfs_collision": sfs_ok,"stage1_ok": s1e,"campaign_pair": int(bp is not None),"campaign_gates": m3.o,"stage1_gates": m1.o,"groups": K4_NG,"classes": K4_NC,"blocks": K4_BLKS,
    "unique_pref": K4_UPREF,"sample_valid": valid,"sample_w9_ok": w9_ok,
    "sample_trail": tr_ok,"sample_w16_one": len(w16s),"planted_48": planted,
    "k4_mem_bytes": K4_MEM,"k4_pass_wc": K4_PASS_WC,
   }
  else:
   rng=random.Random(sd);cv=[rng.getrandbits(32) for _ in range(8)]
   a0=rng.getrandbits(32)&~1;u=rng.getrandbits(32)|1
   c=consts(cv);a1=recover_a1(cv,a0,u);gi=sd % K4_NG;a2,a3=K4_Q[gi][2]
   W=kw(cv,a0,a1,a2,a3);V=k4_second(W)
   A1,E1,Wx=traj(cv,W,18);A2,E2,Vx=traj(cv,V,18)
   assert W[1]==u and W[9]==((T124_C9-a1)&M)
   assert (fstep(a0,c)==fstep(u,c))==(Wx[16]==G16)
   assert A1[16:20]==BA[16:20] and E1[16:20]==BE[16:20]
   assert A2[16:20]==CA[16:20] and E2[16:20]==CE[16:20]
   assert ((Vx[16]-Wx[16])&M)==D9 and ((Vx[17]-Wx[17])&M)==D10
   if i<=3: obs={"group": gi,"w1_ok": 1,"w9_ok": 1,"transplant_ok": 1}
  row={"trial": i,"message_a_hex": None,"message_b_hex": None}
  if obs: row["observations"]=obs
  rows.append(row)
 return rows
def _dclaw(A):
 D=set();c_orig=A.claw
 def cw(a,b): D.add((b,a) if a&1 else (a,b));return c_orig(a,b)
 A.claw=cw;return D
def _stamp(A,SL):
 c_orig=A.cap;e_orig=A.k4_eval;r=[0]
 def cp(R,k=""):
  x=c_orig(R,k)
  if A.m.o+R>r[0]: r[0]=A.m.o+R
  return x
 def ev(a0,a1,u):
  pre=r[0] if r[0]>A.m.o else A.m.o
  x=e_orig(a0,a1,u);SL.append((a0,u,r[0],pre));return x
 A.cap=cp;A.k4_eval=ev
def _run_window_small(req):
 rows=[]
 for t in req["trials"]:
  i=t["trial"];sd=int(t["seed"][:16],16);obs=None
  if i<=3:
   win=(1<<20) if i==0 else (1<<19)
   A=Attack(win=win,seed=sd,check=True,k4=True,screen=0,wmax=1<<60);SL=[];DA=_dclaw(A)
   if i==0:
    _ke=A.k4_eval
    def _kew(a0,a1,u,orig=_ke):
     wl=A.__dict__.get("_wl");wc=A.__dict__.get("_wc",0)
     r=orig(a0,a1,u)
     if wl is None: A.__dict__.pop("_wl",None);A.__dict__.pop("_wc",None)
     else: A._wl=wl;A._wc=wc
     return r
    A.k4_eval=_kew
   if i==1: _stamp(A,SL)
   A.run_window();st=A.st
   obs={
    "distinct_claws": len(DA),"passed_f9": st["f9"],
    "k4_lanes": st.get("k4q",0),"k4_surv": st.get("k4s",0),"k4_w17": st.get("k4_w17",0),
    "k4_ops": A.m.cat.get("k4",0),"ops": A.m.o,"xc": A.m.xc,"k4_setup": K4_SETUP,"k4_mem": K4_MEM,
   }
   if i==0:
    O=Attack(win=win,seed=sd,check=True,k4=False,screen=0,wmax=1<<60);DO=_dclaw(O);O.run_window()
    assert (DO,O.st["f9"],O.m.o)==(DA,st["f9"],A.m.o-A.m.cat.get("k4",0))
    Z=Attack(win=1<<16,seed=sd,check=True,k4=True,screen=1,wmax=1<<60);Z.run_window()
    Lscr=Z.__dict__.get("scr",[])
    assert not Z.skip and k4_scr(Z.cv)<=33 and Lscr and all(c==GK*(69+3*(S>33))+445 for S,c in Lscr) and Z.st.get("ddraws",0)==sum(S>33 for S,_ in Lscr)
    pl=_planted_check_all48(A.cv,sd);assert pl==48
    obs["off_inv_ok"]=1;obs["screen_ok"]=1;obs["planted_48"]=pl
   if i==1:
    stamps=sorted(x[2] for x in SL)
    W=stamps[len(stamps) // 2] if stamps else max(A.ws_ops+20000,(A.ws_ops+A.m.o) // 2)
    C=Attack(win=win,seed=sd,check=False,k4=True,screen=0,wmax=W);CL=[];ck_orig=C.k4_eval
    def ck4(a0,a1,u,orig=ck_orig,out=CL): r=orig(a0,a1,u);out.append((a0,u));return r
    C.k4_eval=ck4;C.run_window()
    assert C.m.o<=W and CL==[(a,u) for a,u,stp,pre in SL if stp<=W][:len(CL)] and all(stp-pre<GK*B_CLAW for _,_,stp,pre in SL)
    obs["stamp_claws"]=len(SL);obs["stamp_kept"]=len(CL);obs["stamp_ok"]=1
  _pa,_pb=(lambda f:(b"".join(int(w).to_bytes(4,"big") for w in list(f[0])+list(f[1])).hex(),b"".join(int(w).to_bytes(4,"big") for w in list(f[0])+list(f[2])).hex()))(A.found) if getattr(A,"found",None) else (None,None);row={"trial": i,"message_a_hex": _pa,"message_b_hex": _pb}
  if obs: row["observations"]=obs
  rows.append(row)
 return rows
def _draw_group(rng):
 u_g=rng.randrange(sum(G48_W));gi=0
 while u_g>=G48_W[gi]: u_g -= G48_W[gi];gi+=1
 return gi
def _run_mate(req):
 _init_smc();eid=req["experiment_id"];p8=_members(MASK8,D8,T8);p9=_members(MASK9,D9,T9)
 LF,NB=2048,40;sw=Sw(LF);n8,n9=sw.bc(~MASK8),sw.bc(~MASK9)
 pk=lambda v: int.from_bytes(struct.pack("<%dQ" % LF,*v),"little")
 seed0=req["trials"][0]["seed"]
 P_k,l2_k=_smc(random.Random(f"{eid}|smc|{seed0}"),T124_W)
 assert P_k is not None
 grng=random.Random(f"{eid}|grp|{seed0}")
 gi=_draw_group(grng);cs,samp=_build_group_dp(gi)
 gi2=_draw_group(grng);_,samp2=(cs,samp) if gi2==gi else _build_group_dp(gi2)
 rk=random.Random(f"{eid}|k|{seed0}");hk=cls01_k=mates=mates_f8=t19=0
 h_dig=hashlib.sha256();hits_cv=[]
 for b in range(NB):
  s2=_cp(P_k[b]);a2,a3=samp(rk);v=kw([0]*8,0,0,a2,a3)
  s2.xw[10],s2.xw[11]=v[10],v[11];s2.yw[10],s2.yw[11]=(v[10]+D10)&M,(v[11]+D11)&M
  x8=pk(rk.choices(p8,k=LF))|(sw.rnd(rk)&n8);x9=pk(rk.choices(p9,k=LF))|(sw.rnd(rk)&n9)
  for l in _finals(s2,sw,x8,x9):
   ok,cl,cv,mw,A4=_verify_smc_hit(s2,sw.get(x8,l),sw.get(x9,l))
   assert ok and A4[2]==a2 and A4[3]==a3 and kw(cv,*A4)==mw and _fd_tail(cv,mw)==39
   hk+=1;cls01_k+=int(cl==1);h_dig.update(struct.pack("<8I16I",*(cv+mw)));hits_cv.append(cv)
   for b3 in cs:
    if b3!=a3 and h4ok(a2,b3):
     mates+=1;um=kw(cv,A4[0],A4[1],a2,b3)
     if inF(um[8],D8,T8):
      mates_f8+=1;d=_fd_tail(cv,um);assert d>=18
      if d>19:
       dd=(b3-a3)&M;assert ((s0((mw[3]+dd)&M)-s0(mw[3])-dd)&M)!=0;t19+=1
 xa18=xu18=xa20=xu20=xc_n=0
 for hi,cv in enumerate(hits_cv):
  for arm in (0,1):
   r=random.Random(f"{eid}|xc|{seed0}|{hi}|{arm}")
   u_cv=[r.getrandbits(32) for _ in range(8)] if arm else cv
   for _ in range(32):
    b2,b3=samp2(r)
    W9=r.choice(p9)|(r.getrandbits(32)&~MASK9);a1=(kw(cv,0,0,b2,b3)[9]-W9)&M
    W8=r.choice(p8)|(r.getrandbits(32)&~MASK8);k8=kw(cv,0,a1,b2,b3)[8]
    w=kw(u_cv,(k8-((W8&~1)|(k8&1)))&M,a1,b2,b3)
    d=_xd(w)
    if arm==0: xa18+=int(d>0);xa20+=int(d>1)
    else: xu18+=int(d>0);xu20+=int(d>1)
  xc_n+=32
 obs0={
  "group": gi,"xc_group": gi2,"hits": hk,"cls01": cls01_k,"mates": mates,"mates_f8": mates_f8,
  "through19": t19,"xc_n": xc_n,"xa18": xa18,"xu18": xu18,"xa20": xa20,"xu20": xu20,
  "l2": round(l2_k,6),"digest48": int.from_bytes(h_dig.digest()[:6],"big"),
 }
 if hk>0: obs0["log2_tail"]=round(l2_k+math.log2(hk / (NB*LF)),6)
 rp=random.Random(f"{eid}|p|{seed0}");hp=cls01_p=0;p_dig=hashlib.sha256()
 for b in range(NB):
  s=_cp(P_k[b]);s.xw[12:16]=_mpx[12:16];s.yw[12:16]=M_PUB[12:16]
  x8=pk(rp.choices(p8,k=LF))|(sw.rnd(rp)&n8);x9=pk(rp.choices(p9,k=LF))|(sw.rnd(rp)&n9)
  for l in _finals(s,sw,x8,x9):
   ok,cl,cv,mw,_=_verify_smc_hit(s,sw.get(x8,l),sw.get(x9,l));assert ok
   hp+=1;cls01_p+=int(cl==1);p_dig.update(struct.pack("<8I16I",*(cv+mw)))
 obs1={"hits": hp,"cls01": cls01_p,"l2": round(l2_k,6),"digest48": int.from_bytes(p_dig.digest()[:6],"big")}
 if hp>0: obs1["log2_tail"]=round(l2_k+math.log2(hp / (NB*LF)),6)
 rows=[]
 for t in req["trials"]:
  idx=t["trial"];row={"trial": idx,"message_a_hex": None,"message_b_hex": None}
  if idx==0: row["observations"]=obs0
  elif idx==1: row["observations"]=obs1
  rows.append(row)
 return rows
def _run_equalg(req):
 WIN=1<<int(req.get("win_log2",22));rows=[]
 for t in req["trials"]:
  i=t["trial"]
  if i>=1:rows.append({"trial":i,"message_a_hex":None,"message_b_hex":None});continue
  sd=int(t["seed"][:16],16);A=Attack(win=WIN,seed=sd,k4=True,wmax=1<<60,check=False);W=[];q=A.k4q
  def k4q_w(a0,a1,u,orig=q,A=A,W=W):
   cv=A.cv;e1=(cv[2]+a1-S0(a0)-MAJ(a0,cv[0],cv[1]))&M;e0=(a0+A.c[1])&M
   W.append((-S0(a1)-MAJ(a1,a0,cv[0])-cv[5]-S1(e1)-CH(e1,e0,cv[4])-K[2])&M);return orig(a0,a1,u)
  A.k4q=k4q_w;A.run_window();n=len(W);obs={"n_w":n}
  if n:
   ones=[sum((w>>b)&1 for w in W) for b in range(32)]
   def chi16(sh):
    c=[0]*16
    for w in W:c[(w>>sh)&15]+=1
    e=n/16;return sum((x-e)**2 for x in c)/e
   obs.update({"bit_chi2_df32":round(sum((2*o-n)**2 for o in ones)/n,4),"bitbal_zmax":round(max(abs(2*o-n) for o in ones)/n**0.5,4),
    "nib_chi2_b0_df15":round(chi16(0),4),"nib_chi2_b16_df15":round(chi16(16),4),"nib_chi2_b28_df15":round(chi16(28),4),
    "distinct_w":len(set(W)),"mean_w_frac":round(sum(W)/n/2**32,6),"lag1_xor_pop_mean":round(sum(bin(W[j]^W[j+1]).count("1") for j in range(n-1))/max(1,n-1),4),"f9":A.st.get("f9",0)})
  _pa,_pb=(lambda f:(b"".join(int(w).to_bytes(4,"big") for w in list(f[0])+list(f[1])).hex(),b"".join(int(w).to_bytes(4,"big") for w in list(f[0])+list(f[2])).hex()))(A.found) if getattr(A,"found",None) else (None,None);rows.append({"trial":i,"message_a_hex":_pa,"message_b_hex":_pb,"observations":obs})
 return rows
def main():
 global sys,json,math,random,struct,hashlib;import sys,json,math,random,struct,hashlib;req=json.load(sys.stdin);eid=req["experiment_id"]
 if eid=="r39-transplant-claw": rows=_run_transplant(req)
 elif eid=="r39k4-window-small": rows=_run_window_small(req)
 elif eid.startswith("r39-mate-"): rows=_run_mate(req)
 elif eid.startswith("r39-equalg"): rows=_run_equalg(req)
 else: raise SystemExit(f"unknown experiment id: {eid}")
 sys.stdout.write(json.dumps({"schema_version": 1,"trials": rows},sort_keys=True,separators=(",",":")))
if __name__=="__main__": main()
