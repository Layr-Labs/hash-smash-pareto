"""Credits: Porechna et al. (arXiv:2611.38903), pr1809 (Jbenisek, mitchuski, dariolina, newjordan, sraiw, 0xplemonade)."""
import sys,random  # host harness CLI/IO and RAND oracle emulation (outside gate-RAM machine)
M=0xFFFFFFFF
ONES=(1<<256)-1
M32=M;M32_2=M|M<<128
M20,M31,M40,ML=(1<<20)-1,(1<<31)-1,(1<<40)-1,2047<<20
NM20=ONES^M20
M64=(1<<64)-1
M25=(1<<25)-1
K=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
def ror(x,k):return(x>>k|x<<32-k)&M
def S0(x):return ror(x,2)^ror(x,13)^ror(x,22)
def S1(x):return ror(x,6)^ror(x,11)^ror(x,25)
def s0(x):return ror(x,7)^ror(x,18)^x>>3
def s1(x):return ror(x,17)^ror(x,19)^x>>10
def CH(e,f,g):return e&f^~e&g&M
def MAJ(a,b,c):return a&b^a&c^b&c
CV_PUB=(0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e)
M_PUB=(0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xf7793b56,0x004ff0c8,0x00476f09,0x1ceed33c,0xe80e8582,0xaa6e62c3,0x43768778,0x4890b65c)
MP_PUB=(0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c)
def expand(w,n=39):
 w=list(w)
 for i in range(16,n):w.append(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2])&M)
 return w
def traj(cv,w16,n=39):
 w=expand(w16,n)
 A=[cv[3],cv[2],cv[1],cv[0]];E=[cv[7],cv[6],cv[5],cv[4]]
 for r in range(n):
  a,b,c,d=A[r+3],A[r+2],A[r+1],A[r]
  e,f,g,h=E[r+3],E[r+2],E[r+1],E[r]
  t1=h+S1(e)+CH(e,f,g)+K[r]+w[r]&M
  t2=S0(a)+MAJ(a,b,c)&M
  A.append(t1+t2&M);E.append(d+t1&M)
 return A,E,w
def compress(cv,w16,n=39):
 A,E,_=traj(cv,w16,n)
 st=[A[n+3],A[n+2],A[n+1],A[n],E[n+3],E[n+2],E[n+1],E[n]]
 return[st[i]+cv[i]&M for i in range(8)]
BA,BE,BW=traj(CV_PUB,MP_PUB)[0],traj(CV_PUB,MP_PUB)[1],MP_PUB
CA,CE,CW_=traj(CV_PUB,M_PUB)[0],traj(CV_PUB,M_PUB)[1],M_PUB
Wp_,Wq_=expand(MP_PUB),expand(M_PUB)
G16=Wp_[16]
W17PUB=Wp_[17]
D8=M_PUB[8]-MP_PUB[8]&M
D9=M_PUB[9]-MP_PUB[9]&M
T8,T9=0x087FF000,0x03010000
def inF(w,D,T):return s0(w+D&M)-s0(w)&M==T
def consts(cv):
 t20=S0(cv[0])+MAJ(cv[0],cv[1],cv[2])&M
 eb=cv[3]-t20&M
 k0=-t20-cv[7]-S1(cv[4])-CH(cv[4],cv[5],cv[6])-K[0]&M
 c9=BW[9]+BA[5]+K4_HD&M
 cw=G16-s1(BW[14])-c9-k0+cv[6]+K[1]&M
 return cw,eb,cv[0],cv[1],cv[4],cv[5]
def fstep(x,c):
 if x&1:return s0(x)-x&M
 cw,eb,cv0,cv1,cv4,cv5=c
 e0=x+eb&M
 return cw+S0(x)+MAJ(x,cv0,cv1)+S1(e0)+CH(e0,cv4,cv5)-x&M
def recover_a1(cv,a0,u):
 t20=S0(cv[0])+MAJ(cv[0],cv[1],cv[2])&M
 e0=cv[3]+a0-t20&M
 return u+S0(a0)+MAJ(a0,cv[0],cv[1])+S1(e0)+CH(e0,cv[4],cv[5])+cv[6]+K[1]&M
ROW_MASKS_16_17={16:(0x05010000,0x04010000,0x00000100,0,0x08801000,0x08800000),17:(0,0,0x80829C01,0x00029C00,0x40000000,0x40000000)}
_C1617=14195250,7866380,13109778,8915986,4460562,530956,1580562,2110988,13675058,9183762,6293010,7342604,3684364,14989364,14956556,11568690,15875084,163880,11085388,7416402,8467020,9515602,5411890,10566220,5936680,6461490,80972,8035890,9085490,2163794,12234280,21570,23620,16432690,10028114,5324364,15270476,13143091,13667885,15769645,2755085,9476659,4493365,4329491,1091635,2141229,2663469,8658963,9052691,15249459,9577485,15774259,6861869,7386669,571443,1621043,12857363,9472045,9996851,13906963,14858293,14825491,4753459,12618291,11090003,12124237,3738189,15875091,7939667,13701709,6882381
CONDS_16_17=lambda:[(16+(v&1),((v>>5&3,16+(v&1)-(v>>7&3),v>>9&31),)+(()if v>>14&1 else((v>>15&3,16+(v&1)-(v>>17&3),v>>19&31),)),v>>1&15)for v in _C1617]
def _build_by_bit():
 ex=CONDS_16_17()
 for _ in range(4):
  cs=set(ex)
  for kr1,t1,a1 in list(ex):
   for kr2,t2,a2 in list(ex):
    if kr1!=kr2 or len(t2)!=2 or a2 not in(6,9):continue
    for x,y in(t2[0],t2[1]),(t2[1],t2[0]):
     if len(t1)==2 and a1 in(6,9):
      for u,v in(t1[0],t1[1]),(t1[1],t1[0]):
       if v==x and u!=y and(kr1,(u,y),9 if a1==a2 else 6)not in cs:
        nc=kr1,(u,y),9 if a1==a2 else 6;cs.add(nc);ex.append(nc)
     elif len(t1)==1 and t1[0]==x:
      nc=kr1,(y,),a1 if a2==9 else 3^a1
      if nc not in cs:cs.add(nc);ex.append(nc)
 bb={16:[[]for _ in range(32)],17:[[]for _ in range(32)]}
 for kr,terms,allowed in ex:bb[kr][max(b for _,rw,b in terms if rw==kr)].append((terms,allowed))
 return bb
BY_BIT_16_17=[]
def solve_row_exact(A0,E0,W0,A1,E1,W1,r):
 ma_r,sa_r,me_r,se_r,mw_r,sw_r=ROW_MASKS_16_17[r]
 dsch=s1(W1[r-2])+W1[r-7]+s0(W1[r-15])-(s1(W0[r-2])+W0[r-7]+s0(W0[r-15]))&M
 idx=r+4
 t10=E0[idx-4]+S1(E0[idx-1])+CH(E0[idx-1],E0[idx-2],E0[idx-3])+K[r]&M
 t11=E1[idx-4]+S1(E1[idx-1])+CH(E1[idx-1],E1[idx-2],E1[idx-3])+K[r]&M
 t20=S0(A0[idx-1])+MAJ(A0[idx-1],A0[idx-2],A0[idx-3])&M
 t21=S0(A1[idx-1])+MAJ(A1[idx-1],A1[idx-2],A1[idx-3])&M
 ce0,ce1,ca0,ca1=A0[idx-4]+t10&M,A1[idx-4]+t11+dsch&M,t10+t20&M,t11+t21+dsch&M
 by_bit=(BY_BIT_16_17 or BY_BIT_16_17.append(_build_by_bit())or BY_BIT_16_17)[0][r];out=[];steps=[0]
 def dfs(b,w_low):
  if b==32:out.append(w_low);return
  steps[0]+=1
  mw,sw,me,se,ma,sa=mw_r>>b&1,sw_r>>b&1,me_r>>b&1,se_r>>b&1,ma_r>>b&1,sa_r>>b&1
  for bit in 0,1:
   w=w_low|bit<<b;wx1=w+dsch>>b&1
   if bit^wx1!=mw or bit&mw!=sw:continue
   ex_f=ce0+w&M;ex0,ex1=ex_f>>b&1,ce1+w>>b&1
   if ex0^ex1!=me or ex0&me!=se:continue
   ax_f=ca0+w&M;ax0,ax1=ax_f>>b&1,ca1+w>>b&1
   if ax0^ax1!=ma or ax0&ma!=sa:continue
   ok=True
   for terms,allowed in by_bit[b]:
    cidx=0
    for q,(kind,rw,cb)in enumerate(terms):
     wd=(w if kind==2 else ex_f if kind==1 else ax_f)if rw==r else W0[rw]if kind==2 else E0[rw+4]if kind==1 else A0[rw+4]
     cidx|=(wd>>cb&1)<<q
    if not allowed>>cidx&1:ok=False;break
   if ok:dfs(b+1,w)
 dfs(0,0)
 return out,steps[0]
def invert_downward(A_top,E_top,W):
 A=[0]*14+list(A_top);E=[0]*14+list(E_top)
 for r in range(13,-1,-1):
  t2=S0(A[r+3])+MAJ(A[r+3],A[r+2],A[r+1])&M;t1=A[r+4]-t2&M
  A[r]=E[r+4]-t1&M;E[r]=t1-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K[r]-W[r]&M
 return[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]],A,E
def verify_advice_construction():
 cv0,A0_i,E0_i=invert_downward(BA[14:20],BE[14:20],MP_PUB)
 cv1,A1_i,E1_i=invert_downward(CA[14:20],CE[14:20],M_PUB)
 inv_ok=int(cv0==list(CV_PUB)and cv1==list(CV_PUB)and A0_i==BA[:20]and E0_i==BE[:20]and A1_i==CA[:20]and E1_i==CE[:20])
 sbits=1,2,3,9,12,13,14,19;e0_15,e1_15,a0_15,a1_15=BE[19],CE[19],BA[19],CA[19]
 me_15,se_15,ma_15,sa_15=e0_15^e1_15,e0_15&(e0_15^e1_15),a0_15^a1_15,a0_15&(a0_15^a1_15)
 dsch16=s1(M_PUB[14])+M_PUB[9]+s0(M_PUB[1])-(s1(MP_PUB[14])+MP_PUB[9]+s0(MP_PUB[1]))&M
 hits=tot_steps=g16_sz=g17_sz=base_ops=0
 for idx in range(256):
  w15=MP_PUB[15]^sum((idx>>k&1)<<sbits[k]for k in range(8));dw=w15-MP_PUB[15]&M
  ne0,ne1,na0,na1=e0_15+dw&M,e1_15+dw&M,a0_15+dw&M,a1_15+dw&M
  if ne0^ne1!=me_15 or ne0&me_15!=se_15 or na0^na1!=ma_15 or na0&ma_15!=sa_15:continue
  A0,E0,W0=BA[:19]+[na0],BE[:19]+[ne0],list(MP_PUB[:15])+[w15]
  A1,E1,W1=CA[:19]+[na1],CE[:19]+[ne1],list(M_PUB[:15])+[w15]
  g16,s16=solve_row_exact(A0,E0,W0,A1,E1,W1,16);tot_steps+=s16
  if idx==0:g16_sz=len(g16);assert G16 in g16
  for g in g16:
   w16_0,w16_1=g,g+dsch16&M
   t10=E0[16]+S1(E0[19])+CH(E0[19],E0[18],E0[17])+K[16]+w16_0&M;t20=S0(A0[19])+MAJ(A0[19],A0[18],A0[17])&M
   t11=E1[16]+S1(E1[19])+CH(E1[19],E1[18],E1[17])+K[16]+w16_1&M;t21=S0(A1[19])+MAJ(A1[19],A1[18],A1[17])&M
   g17,s17=solve_row_exact(A0+[t10+t20&M],E0+[A0[16]+t10&M],W0+[w16_0],A1+[t11+t21&M],E1+[A1[16]+t11&M],W1+[w16_1],17)
   tot_steps+=s17
   if idx==0 and g==G16:g17_sz=len(g17);base_ops=(s16+s17)*6;assert g17==[W17PUB]
   if g17:hits+=1
 return{"g16_fibre_size":g16_sz,"g17_fibre_size":g17_sz,"fibre_dfs_ops":base_ops,"downward_inv_ok":inv_ok,"advice_slice_cands":256,"advice_slice_hits":hits,"ops_per_cand":(288*256+16*tot_steps)//256}
HIGHMASK=tuple(sum(1<<p for p in range(256)if p>>k&1)for k in range(8))
C_LOG16=sum(r<<(5*((1<<r)-(1<<r>>7))&255)for r in range(16))
FS_INIT=tuple(sum(32*i+j<<8*j for j in range(32))for i in range(4))
GCAPS=(256,256,256,1274,1274,511,511,1021,1532,6137,6144,67133)
class Mach:
 def __init__(s):s.o=0;s.c=[0]*12;s.z=[0]*7
 def rst(s):
  s.o=0
  for i in range(12):s.c[i]=0
  for i in range(7):s.z[i]=0
 def ch(s,n=1):s.o+=2812*n;s.c[11]+=n
 def x(s,a,b):s.o+=1;s.c[0]+=1;return a^b
 def a(s,a,b):s.o+=1;s.c[1]+=1;return a&b
 def r(s,a,b):s.o+=1;s.c[2]+=1;return a|b
 def n(s,a):s.o+=1;s.z[0]+=1;return a^ONES
 def ad(s,a,b):s.o+=1;s.c[3]+=1;return a+b&ONES
 def sb(s,a,b):s.o+=1;s.c[4]+=1;return a-b&ONES
 def sl(s,a,k):s.o+=1;s.z[1]+=1;return a<<k&ONES
 def sr(s,a,k):s.o+=1;s.z[1]+=1;return a>>k
 def slv(s,a,k):s.o+=1;s.c[9]+=1;return a<<k&ONES
 def srv(s,a,k):s.o+=1;s.c[9]+=1;return a>>k
 def rl(s,a,k):s.o+=1;s.z[2]+=1;k%=256;return a if k==0 else(a<<k|a>>256-k)&ONES
 def rr(s,a,k):return s.rl(a,256-k%256)
 def rlv(s,a,k):s.o+=1;s.c[10]+=1;k%=256;return a if k==0 else(a<<k|a>>256-k)&ONES
 def rrv(s,a,k):return s.rlv(a,256-k%256)
 def ne(s,a,b):s.o+=1;s.c[6]+=1;return 1 if a!=b else 0
 def jz(s,a):s.o+=2;s.c[5]+=1;s.c[8]+=1;return a==0
 def jnz(s,a):s.o+=2;s.c[6]+=1;s.c[8]+=1;return a!=0
 def jeq(s,a,b):s.o+=2;s.c[5]+=1;s.c[8]+=1;return a==b
 def jne(s,a,b):s.o+=2;s.c[6]+=1;s.c[8]+=1;return a!=b
 def jge(s,a,b):s.o+=2;s.c[7]+=1;s.c[8]+=1;return a>=b
 def ld(s,arr,i):s.o+=4;s.c[3]+=1;s.c[7]+=1;s.c[8]+=1;s.z[3]+=1;return arr[i]
 def st(s,arr,i,v):s.o+=4;s.c[3]+=1;s.c[7]+=1;s.c[8]+=1;s.z[4]+=1;arr[i]=v
 def mv(s,n=1):s.o+=n;s.z[5]+=n
 def rndw(s,n=1):s.o+=n;s.z[6]+=n
 def gates(s):return sum(c*g for c,g in zip(s.c,GCAPS))
def mS0(m,v):d=m.r(v,m.sl(v,32));return m.x(m.x(m.sr(d,2),m.sr(d,13)),m.sr(d,22))
def mS1(m,v):d=m.r(v,m.sl(v,32));return m.x(m.x(m.sr(d,6),m.sr(d,11)),m.sr(d,25))
def ms0(m,v):d=m.r(v,m.sl(v,32));return m.x(m.x(m.sr(d,7),m.sr(d,18)),m.sr(v,3))
def ms1(m,v):d=m.r(v,m.sl(v,32));return m.x(m.x(m.sr(d,17),m.sr(d,19)),m.sr(v,10))
def mMAJ(m,a,b,c):return m.r(m.a(a,b),m.a(c,m.r(a,b)))
def mCH(m,e,f,g):return m.x(m.a(e,f),m.a(m.x(e,M32),g))
def a32(m,a,b):return m.a(m.ad(a,b),M32)
def s32(m,a,b):return m.a(m.sb(a,b),M32)
def m_consts(m,cv):
 t20=a32(m,mS0(m,cv[0]),mMAJ(m,cv[0],cv[1],cv[2]))
 eb=s32(m,cv[3],t20)
 k0=s32(m,s32(m,s32(m,s32(m,s32(m,0,t20),cv[7]),mS1(m,cv[4])),mCH(m,cv[4],cv[5],cv[6])),K[0])
 cw=a32(m,a32(m,s32(m,s32(m,s32(m,G16,ms1(m,BW[14])),C9_CONST),k0),cv[6]),K[1])
 return cw,eb,cv[0],cv[1],cv[4],cv[5]
def m_prep_planes(m,c,c5p):
 cw,eb,cv0,cv1,cv4,cv5=c
 ws=(a32(m,a32(m,cw,m.a(cv0,cv1)),1),eb,m.x(cv0,cv1),m.x(cv4,cv5),cv5)
 for k in range(5):
  w=ws[k];dst=c5p[k]
  for j in range(32):dst[j]=m.sb(0,m.a(m.sr(w,j),1))
STATIC_STEP_COUNTS=(625,401,190,65)
def static_step(R,src,dst,c5p,ss,m,mc=None):
 m.jeq(src,0)
 cwe,eb,P_,R_,G_=c5p;u,e0,s1_,c1_,s2_,Sev,Cev=ss
 if mc is None:
  x0=R[src]
  for j in range(32):
   k=(j+11)&31
   if j==0:u[0]=R[src+k]
   elif k==0:u[j]=R[src+j]
   else:u[j]=R[src+j]^R[src+k]
  e0[0]=eb[0];e0[1]=R[src+1]^eb[1];cy=R[src+1]&eb[1]
  for j in range(2,32):
   xj=R[src+j];t=xj^eb[j];e0[j]=t^cy
   if j<31:cy=(xj&eb[j])|(t&cy)
  for j in range(32):
   k2=(j+2)&31;k22=(j+22)&31
   t1=u[k2]if k22==0 else u[k2]^R[src+k22]
   t2=e0[(j+6)&31]^e0[(j+11)&31]^e0[(j+25)&31]
   t3=(e0[j]&R_[j])^G_[j]
   ab=cwe[j]^t1;sa=ab^t2;s2_[j]=(cwe[j]&t1)|(ab&t2)
   if j==0:
    s1_[0]=(sa^t3)^ONES;c1_[0]=sa|t3
   else:
    t4=(R[src+j]^ONES)|P_[j]
    ab=sa^t3;s1_[j]=ab^t4;c1_[j]=(sa&t3)|(ab&t4)
  Sev[0]=s1_[0];Cev[0]=0
  for j in range(1,32):
   a=s1_[j];b=c1_[j-1];d=s2_[j-1];ab=a^b;Sev[j]=ab^d
   if j<31:Cev[j+1]=(a&b)|(ab&d)
  od0=u[7]^R[src+3]
  A0=Sev[0]^(x0&(od0^Sev[0]));R[dst]=A0^x0;cy=A0&x0
  for j in range(1,32):
   k7=(j+7)&31
   uoj=(u[k7]^ONES)if(k7==0 or k7==21)else u[k7]
   odj=(uoj^R[src+j+3])if j<29 else uoj
   Aj=Sev[j]^(x0&(odj^Sev[j]))
   nxj=R[src+j]^ONES
   Bj=Cev[j]^(x0&(nxj^Cev[j]))
   t=Aj^Bj;R[dst+j]=t^cy
   if j<31:cy=(Aj&Bj)|(t&cy)
  R[64]=R[dst]|R[dst+1]|R[dst+2]|R[dst+3]|R[dst+4]|R[dst+5]|R[dst+6]
  m.c[0]+=625;m.c[1]+=401;m.c[2]+=190;m.z[0]+=65;m.o+=1281
  return
 X=mc.x;A=mc.a;O=mc.r;N=mc.n
 x0=R[src]
 for j in range(32):
  k=(j+11)&31
  if j==0:u[0]=R[src+k]
  elif k==0:u[j]=R[src+j]
  else:u[j]=X(R[src+j],R[src+k])
 e0[0]=eb[0];e0[1]=X(R[src+1],eb[1]);cy=A(R[src+1],eb[1])
 for j in range(2,32):
  xj=R[src+j];t=X(xj,eb[j]);e0[j]=X(t,cy)
  if j<31:cy=O(A(xj,eb[j]),A(t,cy))
 for j in range(32):
  k2=(j+2)&31;k22=(j+22)&31
  t1=u[k2]if k22==0 else X(u[k2],R[src+k22])
  t2=X(X(e0[(j+6)&31],e0[(j+11)&31]),e0[(j+25)&31])
  t3=X(A(e0[j],R_[j]),G_[j])
  ab=X(cwe[j],t1);sa=X(ab,t2);s2_[j]=O(A(cwe[j],t1),A(ab,t2))
  if j==0:
   s1_[0]=N(X(sa,t3));c1_[0]=O(sa,t3)
  else:
   t4=O(N(R[src+j]),P_[j])
   ab=X(sa,t3);s1_[j]=X(ab,t4);c1_[j]=O(A(sa,t3),A(ab,t4))
 Sev[0]=s1_[0];Cev[0]=0
 for j in range(1,32):
  a=s1_[j];b=c1_[j-1];d=s2_[j-1];ab=X(a,b);Sev[j]=X(ab,d)
  if j<31:Cev[j+1]=O(A(a,b),A(ab,d))
 od0=X(u[7],R[src+3])
 A0=X(Sev[0],A(x0,X(od0,Sev[0])));R[dst]=X(A0,x0);cy=A(A0,x0)
 for j in range(1,32):
  k7=(j+7)&31
  uoj=N(u[k7])if(k7==0 or k7==21)else u[k7]
  odj=X(uoj,R[src+j+3])if j<29 else uoj
  Aj=X(Sev[j],A(x0,X(odj,Sev[j])))
  nxj=N(R[src+j])
  Bj=X(Cev[j],A(x0,X(nxj,Cev[j])))
  t=X(Aj,Bj);R[dst+j]=X(t,cy)
  if j<31:cy=O(A(Aj,Bj),A(t,cy))
 acc=R[dst]
 for j in range(1,7):acc=O(acc,R[dst+j])
 R[64]=acc
class P:
 DPB=7
 MAXS=1536
 CUTP=512
 WIN=1<<26
 QCAP,QFULL=3584,3328
 WHEEL=2048
 WDIG=(13,1),(12,1),(11,1),(10,1),(7,1),(5,1)
 CMP1=10
 D0,KRES=82,6
def table_words(wdig=P.WDIG):return sum(sg*(1<<k)for k,sg in wdig)
GCAP_WIN=(410000000, 295000000, 145000000, 17500000, 6150000, 5450000, 11000000, 31500000, 44200000, 2850000, 8950000, 64)
GR_DEF=(0,(55000,38000,22000,10000,4000,2000,4000,10000,12000,600,600,3))
class CapStop(Exception):pass
class Attack:
 def __init__(s,win=P.WIN,seed=1,check=False,k4=False,wmax=1<<60,gcap=None,measure=True):
  s.wmax=wmax;s.gcap=gcap;s.glim=None if gcap is None else tuple(gcap[i]-GR_DEF[1][i]for i in range(12))
  s.gR=None;s.glc=[0]*12;s.k4=k4;s.k4_max=None;s.m=Mach();s.win=win;s.check=check;s.W=table_words()
  s.R=[0]*65;s.c5p=([0]*32,[0]*32,[0]*32,[0]*32,[0]*32);s.ss=tuple([0]*32 for _ in range(7))
  s.rnd=random.SystemRandom()if seed is None else random.Random(seed)
  s.measure=measure;s.st=dict(f9=0,f8=0,claws_distinct=0)if(check or measure)else None
  s.idc0=256;s.distinct=set()if(check or measure)else None;s.cv_id=0
  s.LA=[0]*256;s.sav=[0]*32;s.tab=[0]*s.W;s.qw=[0]*(P.QCAP//4+1)
  s.rec=[0]*32;s.wh=[0]*(P.WHEEL//16);s.fs=[0]*4;s.s2_sv=[0]*6;s.s2_act=0
  s.k4_tab=[0]*512;s.k4_bmp=[0]*8;s.k4_cnt=0;s.m0=[0]*16;s.out_buf=[0]*8
  s.k4_WB=[0]*18;s.k4_RB=[0]*32;s.k4_y=[0]*32;s.k4_A=[0]*12;s.k4_E=[0]*16;s.k4_W=[0]*16;s.k4_W2=[0]*16
  s.C9=C9_CONST;s.C9P=s.C9|1<<64;s.k4o=0
 def window_setup(s,cv=None):
  m=s.m;s.cap('g0')
  if cv is None:
   r0=s.rnd.getrandbits(256);r1=s.rnd.getrandbits(256);m.rndw(2)
   for j in range(8):s.m0[j]=m.a(m.sr(r0,32*(7-j)),M32)
   for j in range(8):s.m0[8+j]=m.a(m.sr(r1,32*(7-j)),M32)
   m.st(s.out_buf,0,r0);m.st(s.out_buf,1,r1)
   cv=compress(IV,s.m0);m.ch(1)
  s.cv=cv;s.cv_id+=1
  s.c=m_consts(m,cv);cw=s.c[0]
  s.CA1=s32(m,a32(m,cv[6],K[1]),cw)
  m_prep_planes(m,s.c,s.c5p)
  for i in range(s.W):
   if(i&2047)==0:s.cap('g0')
   m.st(s.tab,i,0);m.ad(i,1);m.jge(i,s.W)
  s.cap('g0')
  nqw=P.QCAP//4+1
  for i in range(nqw):m.st(s.qw,i,0);m.ad(i,1);m.jge(i,nqw)
  for i in range(32):m.st(s.rec,i,0);m.ad(i,1);m.jge(i,32)
  nwh=P.WHEEL//16
  for i in range(nwh):m.st(s.wh,i,0);m.ad(i,1);m.jge(i,nwh)
  for i in range(4):m.st(s.fs,i,FS_INIT[i]);m.ad(i,1);m.jge(i,4)
  for i in range(8):m.st(s.k4_bmp,i,0);m.ad(i,1);m.jge(i,8)
  s.k4_cnt=0;s.qn=0;s.cur=0;s.it=0;s.s2_act=0;s.cut0=s.cut1=s.cut2=0;s.cut_at=P.CUTP;s.idc=s.idc0;m.mv(10)
  for j in range(32):s.R[j]=HIGHMASK[j]if j<8 else 0;m.mv()
  for l in range(256):m.st(s.LA,l,m.r(NM20,l));m.ad(l,1);m.jge(l,256)
 def insert_lane(s,base,low,l,val,nbits=20):
  m=s.m;R=s.R;m.jeq(base,0)
  Z=m.rlv(val,l)if l is not None else val;nl=m.n(low)
  for j in range(nbits):
   t=Z if j==0 else m.rr(Z,j);p=R[base+j]
   R[base+j]=m.x(p,m.a(m.x(p,t),low))
  for j in range(nbits,32):R[base+j]=m.a(R[base+j],nl)
 def delta_lanes(s,base,G,ZI,Z):
  m=s.m;R=s.R;m.jeq(base,0)
  for j in range(7):
   t=ZI if j==0 else m.rr(ZI,j);R[base+j]=m.r(R[base+j],m.a(t,G))
  Z=m.x(Z,m.rr(ZI,7))
  for j in range(7,20):
   t=Z if j==7 else m.rr(Z,j-7);R[base+j]=m.x(R[base+j],m.a(t,G))
 def find_lane(s,mask,hi=7):
  m=s.m
  low=m.a(mask,m.sb(0,mask));l=0
  for k in range(hi,3,-1):
   b=m.ne(m.a(low,HIGHMASK[k]),0)
   l=m.sl(b,k)if k==hi else m.r(l,m.sl(b,k))
  x=m.srv(low,l);y=m.sb(x,m.sr(x,7))
  l=m.r(l,m.a(m.rrv(C_LOG16,m.ad(y,m.sl(y,2))),15))
  return low,l
 def extract(s,base,jlo,jhi,low,l):
  m=s.m;R=s.R;m.jeq(base,0)
  Z=m.a(R[base+jhi],low)
  for j in range(jhi-1,jlo-1,-1):Z=m.r(m.rl(Z,1),m.a(R[base+j],low))
  return m.rrv(Z,l)if l is not None else Z
 def claw(s,a,b):
  m=s.m
  if m.jnz(m.a(a,1)):a0,u=b,a
  else:a0,u=a,b
  m.mv(2)
  if s.measure and(s.cv_id,a0,u)not in s.distinct:
   s.distinct.add((s.cv_id,a0,u));s.st['claws_distinct']+=1
  if s.check:assert fstep(a0,s.c)==fstep(u,s.c)and a0%2==0 and u%2==1
  a1u=m.ad(m.ad(ms0(m,u),a0),s.CA1)
  W9=m.sb(s.C9P,a1u);z9=ms0(m,m.a(m.r(W9,m.sl(m.ad(W9,D9),128)),M32_2))
  ok=m.jeq(s32(m,m.sr(z9,128),z9),T9)
  if s.check:
   a1c=recover_a1(s.cv,a0,u);Wk=k4_words(s.cv,a0,a1c,*K4_Q[0][3]);Wx=expand(Wk)
   assert W9&M32==BW[9]+BA[5]+K4_HD-a1c&M==Wk[9]and Wx[16]==G16 and Wk[1]==u and ok==inF(Wk[9],D9,T9)
  if not ok:return 0
  if s.check or s.measure:s.st['f9']+=1
  a1=m.a(a1u,M32)
  if s.k4 and(s.k4_max is None or s.st['f9']<=s.k4_max)and s.k4d(a0,u):s.k4_eval(a0,a1,u)
  return 0
 def qpush(s,pk):
  m=s.m
  wi=m.sr(s.qn,2);sh=m.a(s.qn,3)
  w=pk if m.jz(sh)else m.r(m.ld(s.qw,wi),m.slv(pk,m.sl(sh,6)))
  m.st(s.qw,wi,w);s.qn=m.ad(s.qn,1)
 def qpop(s,qi):
  m=s.m
  w=m.ld(s.qw,m.sr(qi,2))
  return m.a(m.rrv(w,m.sl(qi,6)),M64)
 def iter1(s):
  m=s.m;R=s.R;src=m.sl(s.cur,5);nxt=m.x(s.cur,1);dst=m.sl(nxt,5)
  static_step(R,src,dst,s.c5p,s.ss,m);s.cur=nxt;s.it=m.ad(s.it,1)
  n0=R[64];m.mv();dp=m.jne(n0,ONES)
  if dp:
   hit=m.n(n0);s.cut0=m.r(s.cut0,hit);s.it20=m.sl(s.it,20);s.it20p=m.ad(s.it20,1<<20);G=0;m.mv()
   while True:
    low,l=s.find_lane(hit);hit=m.x(hit,low);wl=m.rlv(M25,l);cf=m.jnz(m.a(wl,W))if m.jnz(G)else False
    if cf:
     s.cap('g1');s.hit_group(G,HL);G=0;m.mv()
    if m.jnz(G):W=m.r(W,wl);G=m.r(G,low);HL=m.r(HL,m.slv(l,nl));nl=m.ad(nl,8)
    else:W=wl;G=low;HL=l;nl=8;m.mv(4)
    assert not s.check or nl<=80
    if not m.jnz(hit):break
   s.cap('g1');s.hit_group(G,HL)
   base=m.sl(s.cur,5);m.jeq(base,0);nd=R[64];m.mv()
   if s.check:assert nd==n0
   for j in range(20,32):R[base+j]=m.a(R[base+j],nd)
   if m.jge(s.qn,P.QFULL):s.stage2()
  if m.jz(m.a(s.it,P.CUTP-1)):s.cap('g2');s.cutscan()
 def wr(s,word,w,w1,word1,rsh,st2,sh,d):
  m=s.m;m.st(s.tab,word,m.x(w,m.slv(d,sh)))
  if m.jnz(st2):m.st(s.tab,word1,m.x(w1,m.srv(d,rsh)))
 def hit_group(s,G,HL):
  m=s.m;base=m.sl(s.cur,5);s.ZI=0;m.mv()
  Z=s.extract(base,P.DPB,31,G,None)
  while True:
   more=m.jge(HL,256)
   if more:l=m.a(HL,255);HL=m.sr(HL,8)
   else:l=HL;m.mv()
   r=m.a(m.rrv(Z,l),M25)
   if s.check:assert sum((s.R[base+j]>>l&1)<<j for j in range(32))==r<<P.DPB
   s.hit(l,r)
   if not more:break
  s.delta_lanes(base,G,s.ZI,Z)
 def hit(s,l,r):
  m=s.m
  bk=m.sr(m.ad(m.ad(m.sl(r,6),m.sl(r,5)),r),15);pos=m.ad(m.sl(bk,5),m.sl(bk,3))
  word=m.sr(pos,8);sh=m.a(pos,255);chk=m.a(r,511)
  w=m.ld(s.tab,word);v=m.srv(w,sh);w1=0;word1=0;rsh=0;st2=m.jge(sh,217)
  if st2:word1=m.ad(word,1);rsh=m.sb(256,sh);w1=m.ld(s.tab,word1);v=m.r(v,m.slv(w1,rsh))
  e=m.a(v,M40)
  lw=m.ld(s.LA,l);en0=m.ad(lw,s.it20p)
  if s.check:
   ln=s.it-((lw^NM20)>>20)
   assert 0<=ln<2048 and pos==40*(r*97>>15)and en0==lw&M20|ln<<20
  if m.jeq(m.sr(e,31),chk)and m.jnz(e0:=m.a(e,M31)):
   ln20=m.a(en0,NM20)
   if m.jge(e0,ln20):
    pk=m.r(m.sl(m.sb(e0,ln20),20),m.a(lw,M20))
   else:
    s.wr(word,w,w1,word1,rsh,st2,sh,m.x(e0,en0))
    pk=m.r(m.sl(m.sb(en0,m.a(e0,NM20)),20),m.a(e0,M20))
   s.qpush(pk)
  else:
   if m.jge(m.a(en0,ML),m.a(e,ML)):
    s.wr(word,w,w1,word1,rsh,st2,sh,m.x(e,m.r(en0,m.sl(chk,31))))
  nid=s.idc
  if m.jge(nid,1<<20):s.lim=0;m.mv();return
  s.idc=m.ad(nid,1)
  m.st(s.LA,l,m.sb(nid,s.it20p))
  zi=m.rlv(nid,l);s.ZI=m.r(s.ZI,zi)if m.jnz(s.ZI)else zi
 def cut_lane(s,base,l,it20,cthr):
  m=s.m
  lw=m.ld(s.LA,l)
  if m.jge(lw,cthr):
   if not m.jge(s.idc,1<<20):
    low=m.slv(1,l);nid=s.idc;s.idc=m.ad(nid,1)
    m.st(s.LA,l,m.r(nid,it20));s.insert_lane(base,low,l,nid)
   else:s.lim=0;m.mv()
 def cutscan(s):
  m=s.m;base=m.sl(s.cur,5)
  regular=m.jeq(s.it,s.cut_at)and m.jne(s.idc,1<<20);G=ONES;m.mv()
  if regular:G=m.n(m.r(s.cut0,m.r(s.cut1,s.cut2)))
  else:s.cut0=s.cut1=s.cut2=0;m.mv(3)
  s.cut2,s.cut1,s.cut0=s.cut1,s.cut0,0;m.mv(3);s.cut_at=m.ad(s.it,P.CUTP)
  if not m.jge(s.it,P.MAXS):return
  it20=m.x(NM20,m.sl(s.it,20));cthr=m.ad(it20,P.MAXS<<20)
  if m.jnz(regular):
   while m.jnz(G):
    s.cap('g2l')
    low,l=s.find_lane(G);G=m.x(G,low);s.cut_lane(base,l,it20,cthr)
  else:
   for l in range(256):
    s.cap('g2l')
    s.cut_lane(base,l,it20,cthr);m.ad(l,1);m.jge(l,256)
 def bank(s,src,dst):
  m=s.m;R=s.R;m.jeq(0 if src is None else src,0);m.jeq(0 if dst is None else dst,0)
  for j in range(32):
   if src is None:R[dst+j]=m.ld(s.sav,j)
   elif dst is None:m.st(s.sav,j,R[src+j])
   else:x=R[src+j];R[dst+j]=m.ld(s.sav,j);m.st(s.sav,j,x)
   m.ad(j,1);m.jge(j,32)
 def qins(s,base,low,l,val):
  m=s.m
  wl=m.rlv(M20,l);z=m.rlv(val,l)
  if m.jz(s.QG):
   s.QW=wl;s.QZ=z;s.QG=low;m.mv(3)
  elif m.jnz(m.a(wl,s.QW)):
   s.insert_lane(base,s.QG,None,s.QZ);s.QW=wl;s.QZ=z;s.QG=low;m.mv(3)
  else:
   s.QW=m.r(s.QW,wl);s.QZ=m.r(s.QZ,z);s.QG=m.r(s.QG,low)
 def qflush(s,base):
  m=s.m
  if m.jnz(s.QG):
   s.insert_lane(base,s.QG,None,s.QZ);s.QG=0;m.mv()
 def move_lane(s,base,q,r,lowr):
  m=s.m;R=s.R;m.jeq(base,0);k=m.sb(r,q)
  for j in range(32):
   p=R[base+j];R[base+j]=m.x(p,m.a(m.x(p,m.rlv(p,k)),lowr))
 def link(s,rec,wh,it2,d,q,v):
  m=s.m
  idx=m.ad(it2,d);wi=m.sr(m.a(idx,P.WHEEL-1),4);sh=m.sl(idx,4)
  w=m.ld(wh,wi);head=m.a(m.rrv(w,sh),0xFFFF)
  v=m.r(v,m.sl(head,21));ri=m.sr(q,3);rs=m.sl(q,5);rw=m.ld(rec,ri)
  m.st(rec,ri,m.x(rw,m.rlv(m.x(m.a(m.rrv(rw,rs),M32),v),rs)))
  m.st(wh,wi,m.x(w,m.rlv(m.x(head,m.ad(q,1)),sh)))
 def fpop(s,fs,nf):
  m=s.m
  nf=m.sb(nf,1);w=m.ld(fs,m.sr(nf,5));q=m.a(m.rrv(w,m.sl(nf,3)),255)
  return nf,m.slv(1,q),q
 def stage2(s,final=0):
  m=s.m;R=s.R;sv=s.cur;sv32=m.sl(sv,5);rec=s.rec;wh=s.wh;fs=s.fs
  if m.jz(s.s2_act):
   s.bank(sv32,None)
   cur=0;it2=0;bact=0;live=0;occ=0;nf=128;m.mv(6)
   for i in range(4):m.st(fs,i,FS_INIT[i]);m.ad(i,1);m.jge(i,4)
  else:
   cur=m.ld(s.s2_sv,0);it2=m.ld(s.s2_sv,1);bact=m.ld(s.s2_sv,2)
   live=m.ld(s.s2_sv,3);occ=m.ld(s.s2_sv,4);nf=m.ld(s.s2_sv,5)
   s.bank(sv32,m.sl(cur,5))
  qi=0;qn=s.qn;pw=0;s.QW=0;s.QZ=0;s.QG=0;m.mv(6)
  while True:
   s.cap('g3')
   wi=m.sr(m.a(it2,P.WHEEL-1),4);sh=m.sl(it2,4)
   w=m.ld(wh,wi);head=m.a(m.rrv(w,sh),0xFFFF)
   has_cb=m.jnz(head)
   if has_cb:m.st(wh,wi,m.x(w,m.rlv(head,sh)))
   if has_cb:
    while True:
     s.cap('g4')
     q=m.sb(head,1);v=m.a(m.rrv(m.ld(rec,m.sr(q,3)),m.sl(q,5)),M32);head=m.sr(v,21);cB=m.a(v,M20)
     qp=m.x(q,128);lowq=m.slv(1,q);lowp=m.rl(lowq,128);c32=m.sl(cur,5)
     if m.jnz(m.a(v,1<<20)):
      s.qins(c32,lowp,qp,cB);bact=m.r(bact,lowq)
     elif m.jz(m.a(occ,lowp)):
      s.qins(c32,lowp,qp,cB);occ=m.r(occ,lowp);bact=m.r(bact,m.slv(1,m.a(q,127)))
     elif m.jnz(nf):
      nf,lowr,r=s.fpop(fs,nf)
      if s.check:assert not occ>>r&1 and not occ>>r+128&1
      s.qflush(c32);s.move_lane(c32,q,r,lowr)
      lowrp=m.sl(lowr,128);s.qins(c32,lowrp,m.ad(r,128),cB)
      occ=m.r(m.x(occ,lowq),m.r(lowr,lowrp));bact=m.r(bact,lowr)
     else:
      occ=m.x(occ,lowq);live=m.sb(live,1)
     if not m.jnz(head):break
   while True:
    s.cap('g5')
    if m.jz(pw):
     if m.jge(qi,qn):break
     pw=s.qpop(qi);qi=m.ad(qi,1)
    c32=m.sl(cur,5)
    if m.jge(pw,P.D0<<40):
     hm=m.a(m.n(occ),m.rl(occ,128))
     if m.jnz(hm):lowq,q=s.find_lane(hm)
     elif m.jge(nf,P.KRES):nf,lowq,q=s.fpop(fs,nf)
     else:break
     iB=m.a(pw,M20);iA=m.a(m.sr(pw,20),M20);d=m.sr(pw,40)
     s.qins(c32,lowq,q,iA);occ=m.r(occ,lowq);s.link(rec,wh,it2,d,q,iB)
    else:
     if not m.jge(nf,P.KRES):break
     iB=m.a(pw,M20);iA=m.a(m.sr(pw,20),M20);d=m.sr(pw,40)
     nf,lowq,q=s.fpop(fs,nf);lowqh=m.sl(lowq,128)
     s.qins(c32,lowq,q,iA);occ=m.r(occ,m.r(lowq,lowqh))
     if m.jz(d):s.qins(c32,lowqh,m.ad(q,128),iB);bact=m.r(bact,lowq)
     else:s.link(rec,wh,it2,d,q,m.r(iB,1<<20))
    live=m.ad(live,1);pw=0;m.mv()
   s.qflush(m.sl(cur,5))
   if m.jz(live):break
   if m.jz(pw)and m.jz(final):break
   assert not s.check or s.QG==0
   src=m.sl(cur,5);nxt=m.x(cur,1);dst=m.sl(nxt,5)
   static_step(R,src,dst,s.c5p,s.ss,m);cur=nxt;it2=m.ad(it2,1)
   base=dst;m.jeq(base,0);acc=0
   for j in range(P.CMP1):
    pl=R[base+j];dj=m.x(pl,m.rl(pl,128));acc=dj if j==0 else m.r(acc,dj)
   cand=m.a(m.n(acc),bact)
   if m.jnz(cand):
    acc2=0
    for j in range(P.CMP1,32):
     pl=R[base+j];dj=m.x(pl,m.rl(pl,128));acc2=dj if j==P.CMP1 else m.r(acc2,dj)
    full=m.a(cand,m.n(acc2))
    pbase=src;pp=R[pbase];ppd=None;m.mv()
    while m.jnz(full):
     s.cap('g6')
     low,l=s.find_lane(full,6);full=m.x(full,low);low2=m.r(low,m.sl(low,128))
     if ppd is None:ppd=m.x(pp,m.rl(pp,128))
     if s.check:assert pp==R[pbase]
     if m.jnz(m.a(ppd,low)):
      Z=s.extract(pbase,0,31,low2,l)
      a=m.a(Z,M32);b=m.sr(Z,128)
      s.claw(a,b)
     bact=m.x(bact,low);occ=m.x(occ,low2);live=m.sb(live,1)
     fi=m.sr(nf,5);fsh=m.sl(nf,3);fw=m.ld(fs,fi);m.st(fs,fi,m.r(m.a(fw,m.rlv(ONES^255,fsh)),m.rlv(l,fsh)));nf=m.ad(nf,1)
     if m.jnz(s.success):break
    if m.jnz(s.success):break
  s.cap('g7')
  if s.check:assert pw==0 or s.success
  if m.jnz(live):
   m.st(s.s2_sv,0,cur);m.st(s.s2_sv,1,it2);m.st(s.s2_sv,2,bact)
   m.st(s.s2_sv,3,live);m.st(s.s2_sv,4,occ);m.st(s.s2_sv,5,nf)
   s.s2_act=1;m.mv();s.bank(m.sl(cur,5),sv32)
  else:
   s.s2_act=0;m.mv();s.bank(None,sv32)
   if s.check:assert not any(wh)
  s.qn=0;m.mv()
 def cap(s,k=''):
  m=s.m;gl=s.glim
  if gl is not None:
   mc=m.c;mc[7]+=12;mc[8]+=12;m.o+=24
   if s.gR is not None:
    if s.check:
     for i in range(12):assert mc[i]-s.glc[i]<=GR_DEF[1][i],(s.gk,k,i,mc[i]-s.glc[i])
   for i in range(12):s.glc[i]=mc[i]
   s.gR=GR_DEF;s.gk=k
   for i in range(12):
    if mc[i]>gl[i]:
     if s.st is not None:s.st['k4_capped']=1
     raise CapStop
 def run_window(s,cv=None,iters=None):
  s.success=0;s.gR=None;m=s.m;m.rst()
  try:
   s.window_setup(cv)
   s.lim=iters if iters else m.sr(s.win,8);m.mv()
   while m.jge(s.lim,m.ad(s.it,1)):
    if m.jz(m.a(s.it,15)):s.cap('g8')
    s.iter1()
    if m.jnz(s.success):break
   go=(m.jnz(s.qn)or m.jnz(s.s2_act))and m.jz(s.success)
   if go:s.cap('g9');s.stage2(final=1)
   if m.jge(s.win,(1<<21)+1)and m.jz(s.success):
    s.lim=m.ad(s.lim,m.sr(s.lim,2))
    while m.jge(s.lim,m.ad(s.it,1))and m.jz(s.success):
     if m.jz(m.a(s.it,15)):s.cap('g8')
     s.iter1()
    go=(m.jnz(s.qn)or m.jnz(s.s2_act))and m.jz(s.success)
    if go:s.cap('g9');s.stage2(final=1)
   s.cap('g10')
  except CapStop:pass
  if s.check:assert s.gcap is None or all(s.m.c[i]<=s.gcap[i]for i in range(12)),'gcap'
  if s.k4 and s.__dict__.get('k4D'):o=m.o;cc=list(m.c);zz=list(m.z);s.k4f(s.k4D);m.o=o;m.c=cc;m.z=zz
  return s.st
def k4_words(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,BA[8],BA[9],BA[10],BA[11]]
 E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[BE[12],BE[13],BE[14],BE[15]];W=[0]*16
 for r in range(8):
  a,b,c=A[r+3],A[r+2],A[r+1];t1=A[r+4]-(S0(a)+MAJ(a,b,c)&M)&M
  e,f,g,h=E[r+3],E[r+2],E[r+1],E[r];W[r]=t1-h-S1(e)-CH(e,f,g)-K[r]&M;E[r+4]=A[r]+t1&M
 for r in range(8,12):
  e,f,g,h=E[r+3],E[r+2],E[r+1],E[r];t1=E[r+4]-A[r]&M;W[r]=t1-h-S1(e)-CH(e,f,g)-K[r]&M
 for r in range(12,16):W[r]=BW[r]
 return W
def m_k4_words(m,cv,a0,a1,a2,a3,A,E,W):
 A[0]=cv[3];A[1]=cv[2];A[2]=cv[1];A[3]=cv[0];A[4]=a0;A[5]=a1;A[6]=a2;A[7]=a3
 A[8]=BA[8];A[9]=BA[9];A[10]=BA[10];A[11]=BA[11]
 E[0]=cv[7];E[1]=cv[6];E[2]=cv[5];E[3]=cv[4];E[12]=BE[12];E[13]=BE[13];E[14]=BE[14];E[15]=BE[15];m.mv(20)
 for r in range(8):
  t1=s32(m,A[r+4],a32(m,mS0(m,A[r+3]),mMAJ(m,A[r+3],A[r+2],A[r+1])))
  W[r]=s32(m,s32(m,s32(m,s32(m,t1,E[r]),mS1(m,E[r+3])),mCH(m,E[r+3],E[r+2],E[r+1])),K[r])
  E[r+4]=a32(m,A[r],t1)
 for r in range(8,12):
  t1=s32(m,E[r+4],A[r])
  W[r]=s32(m,s32(m,s32(m,s32(m,t1,E[r]),mS1(m,E[r+3])),mCH(m,E[r+3],E[r+2],E[r+1])),K[r])
 for r in range(12,16):W[r]=BW[r];m.mv()
 return W
def m_expand18(m,W):
 return a32(m,a32(m,a32(m,W[1],ms0(m,W[2])),W[10]),ms1(m,W[15]))
def m_inF(m,w,D,T):return m.jeq(s32(m,ms0(m,a32(m,w,D)),ms0(m,w)),T)
K4_DL=tuple(b-a&M for a,b in zip(BW[:16],M_PUB[:16]))
def k4_second(W):return[w+d&M for w,d in zip(W,K4_DL)]
def m_k4_second(m,W,W2):
 for i in range(16):W2[i]=a32(m,W[i],K4_DL[i])
 return W2
class _L:
 def __init__(s,v):s.v=v
_LZ,_LO=_L(0),_L(1)
class K4BS:
 def __init__(s,m):s.m=m
 def X(s,a,b):
  if a is _LZ:return b
  if b is _LZ:return a
  if a is _LO:return s.N(b)
  if b is _LO:return s.N(a)
  return s.m.x(a,b)
 def A(s,a,b):
  if a is _LZ or b is _LZ:return _LZ
  if a is _LO:return b
  if b is _LO:return a
  return s.m.a(a,b)
 def R(s,a,b):
  if a is _LO or b is _LO:return _LO
  if a is _LZ:return b
  if b is _LZ:return a
  return s.m.r(a,b)
 def N(s,a):
  if a is _LZ:return _LO
  if a is _LO:return _LZ
  return s.m.n(a)
 def lit(s,k):return[_LO if k>>i&1 else _LZ for i in range(32)]
 def bcast(s,c):m=s.m;return[m.sb(0,m.a(m.sr(c,i),1))for i in range(32)]
 def add(s,P,Q,cin=_LZ):
  out=[];c=cin
  for i in range(32):
   t=s.X(P[i],Q[i]);out.append(s.X(t,c))
   if i<31:c=s.R(P[i],c)if Q[i]is _LO else s.R(s.A(P[i],Q[i]),s.A(t,c))
  return out
 def sub(s,P,Q):return s.add(P,[s.N(q)for q in Q],_LO)
 def s0p(s,P):return[s.X(s.X(P[(i+7)%32],P[(i+18)%32]),P[i+3]if i+3<32 else _LZ)for i in range(32)]
K4_C11=BA[11]-S0(BA[10])-MAJ(BA[10],BA[9],BA[8])&M;K4_CA10=BA[10]-S0(BA[9])&M
def _k4class(a3):
 E11=a3+K4_C11&M
 return dict(a3=a3,E11=E11,t16=K4_CA10-MAJ(BA[9],BA[8],a3)&M,S0a3=S0(a3),CW8=BE[12]-BA[8]-S1(E11)-K[8]&M,CE5B=BA[9]-S0(BA[8])&M,C17K=s1(BW[15])+BE[14]-BA[10]-S1(BE[13])-CH(BE[13],BE[12],E11)-K[10]&M)
def _k4ctup(a3):
 E11=a3+K4_C11&M;t16=K4_CA10-MAJ(BA[9],BA[8],a3)&M
 C17K=s1(BW[15])+BE[14]-BA[10]-S1(BE[13])-CH(BE[13],BE[12],E11)-K[10]&M
 return a3,E11,t16,C17K,t16-C17K&M
_K4TM=((16,sum(0x0000FFFF<<32*t for t in range(8))),(8,sum(0x00FF00FF<<32*t for t in range(8))),(4,sum(0x0F0F0F0F<<32*t for t in range(8))),(2,sum(0x33333333<<32*t for t in range(8))),(1,sum(0x55555555<<32*t for t in range(8))))
def _k4new(m):
 if m:m.o+=96
 return[0]*32
def _k4acc(W,j,v,m):
 W[j&31]|=v<<32*(j>>5)
 if m:m.o+=12
def _k4tr(W,m):
 W=list(W)
 for s_,mk in _K4TM:
  for q in range(16):
   r=q//s_*2*s_+q%s_;a,b=W[r],W[r+s_];t=(a>>s_^b)&mk;W[r+s_]=b^t;W[r]=a^t<<s_&ONES
 if m:m.o+=2500
 return W
K4_NG,K4_NC,K4_NB,K4_IND=68,512,280,17
FIB=0x008d17b4;K4_CUBE=0xa247cfda;K4_E11A=BA[7]+K4_C11&M
K4_HD=FIB-MAJ(BA[8],BA[7],BA[6])+CH(BE[12],K4_E11A,BA[6]+K4_CA10-MAJ(BA[9],BA[8],BA[7])&M)&M
C9_CONST=BW[9]+BA[5]+K4_HD&M
K4_W11C=BE[15]-BA[11]-K4_C11-S1(BE[14])-CH(BE[14],BE[13],BE[12])-K[11]&M
K4_DIF10=CE[14]-BE[14]-K4_DL[10]-(S1(CE[13])-S1(BE[13]))&M;K4_GOOD=(0x2000be60,0xe000be60)
_K4CAP=((2,13,7),(9,26,7),(15,19,7),(3,14,6),(10,27,6),(16,20,6))
_K4LV=tuple(tuple(tuple(j for j,(a,b,c)in enumerate(_K4CAP)if c>>s&1 and a<i<=b)for i in range(33))for s in range(3))
_K4META=tuple(tuple((len(_K4LV[s][i]),tuple((3+k,j)for k,j in enumerate(_K4LV[s][i])if _K4CAP[j][1]==i),tuple((3+k,3+_K4LV[s][i+1].index(j))for k,j in enumerate(_K4LV[s][i])if j in _K4LV[s][i+1]),next((3+k for k,j in enumerate(_K4LV[s][i+1])if j not in _K4LV[s][i]),-1))for i in range(32))for s in range(3))
def _ctz256(lo):
 l=0
 for k in(7,6,5,4):
  if lo&HIGHMASK[k]:l|=1<<k
 x=lo>>l;y=x-(x>>7)
 return l|(C_LOG16>>((y+(y<<2))&255)&15)
def _k4st(s,i,v,x,Kv,Tv,A7,E1,L,o):
 n,drops,keeps,addp=_K4META[s][i];cy=v&1;bw=v>>1&1;b10=v>>2&1;g=s-1
 o.o+=512
 Y=Tv^(L if(x^cy)else 0);mj=(A7|(L if x else 0))if BA[8]>>i&1 else A7&(L if x else 0);ch=E1 if BE[12]>>i&1 else Y
 ok=L^mj^ch^(L if(bw^FIB>>i&1)else 0);W=Kv^(L if(x^b10)else 0)
 for bp,j in drops:
  c=v>>bp&1;ok&=W if(1^c,1^c,c,c^g,c^g,1^c^g)[j]else L^W
 if i==30:ok&=(L^W if s else W)&(L^Y^E1)
 if i==31 and s:ok&=W if g else L^W
 if not ok:return()
 bcp=0
 for ob,nb in keeps:
  if v>>ob&1:bcp|=1<<nb
 v0=L if(x&cy)else(Tv if(x|cy)else 0);v1=((L^mj)&ch)|((L^mj^ch)&(L if bw else 0));v2=L if(x&b10)else((L^Kv)if(x|b10)else 0)
 out=[]
 for b0,p0 in((1,ok&v0),(0,ok&~v0)):
  if not p0:continue
  for b1,p1 in((2,p0&v1),(0,p0&~v1)):
   if not p1:continue
   for b2,p2 in((4,p1&v2),(0,p1&~v2)):
    if not p2:continue
    nv=b0|b1|b2|bcp
    if addp>=0:
     q1=p2&W;q0=p2&~W
     if q1:out.append((nv|1<<addp,q1))
     if q0:out.append((nv,q0))
    else:out.append((nv,p2))
 return out
def _k4fe(C,o):
 nc=len(C);L=(1<<nc)-1
 if isinstance(C[0],tuple):V=[(c[3]-s1(BW[15])-c[2]&M,c[2],c[0],c[1])for c in C]
 else:V=[(c['C17K']-s1(BW[15])-c['t16']&M,c['t16'],c['a3'],c['E11'])for c in C]
 PL=[[sum((v[q]>>b&1)<<l for l,v in enumerate(V))for q in range(4)]for b in range(32)];o.o+=128*nc
 F=[[[0]*(8<<len(_K4LV[s][i]))for s in range(3)]for i in range(33)]
 for s in range(3):
  for v in range(8):F[32][s][v]=L
 for i in range(31,-1,-1):
  Ki,Ti,A7i,E1i=PL[i]
  for s in range(3):
   fi=F[i][s];fn=F[i+1][s]
   for v in range(8<<len(_K4LV[s][i])):
    a=0
    for x in(0,1):
     for ns,p in _k4st(s,i,v,x,Ki,Ti,A7i,E1i,L,o):a|=p&fn[ns]
    fi[v]=a
 return F,V
def _k4lf(F,V,l,d,o,Mm=None,Tg=None,tag=1):
 Kv,Tv,Av,Ev=V[l]
 if Mm is None:Mm=[[[None]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)];Tg=[[[0]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)]
 S=[(s,0,0,0)for s in range(3)if F[0][s][0]>>l&1]
 while S:
  s,i,v,p=S.pop();o.o+=64
  if i==d:yield p;continue
  if Tg[s][i][v]!=tag:
   fn=F[i+1][s]
   Mm[s][i][v]=[(ns,x)for x in(0,1)for ns,_ in _k4st(s,i,v,x,Kv>>i&1,Tv>>i&1,Av>>i&1,Ev>>i&1,1,o)if fn[ns]>>l&1]
   Tg[s][i][v]=tag
  for ns,x in Mm[s][i][v]:S.append((s,i+1,ns,p|x<<i))
def _k4dp(F,V,l,o):
 Kv,Tv,Av,Ev=V[l]
 Mm=[[[None]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)]
 W=[[[-1]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)]
 def cn(s,i,v):
  if i==32:return 1
  r=W[s][i][v]
  if r>=0:return r
  fn=F[i+1][s]
  q=[(ns,x,cn(s,i+1,ns))for x in(0,1)for ns,_ in _k4st(s,i,v,x,Kv>>i&1,Tv>>i&1,Av>>i&1,Ev>>i&1,1,o)if fn[ns]>>l&1]
  Mm[s][i][v]=q;sm=0
  for _,_,w in q:sm+=w
  W[s][i][v]=sm;return sm
 rt=[(s,cn(s,0,0))for s in range(3)if F[0][s][0]>>l&1]
 return sum(w for _,w in rt),rt,Mm
def _k4dr(D,u):
 for cl,ct,rt,Mm in D:
  if u<ct:
   for s,w in rt:
    if u<w:v=0;break
    u-=w
   p=0
   for i in range(32):
    for ns,x,w in Mm[s][i][v]:
     if u<w:p|=x<<i;v=ns;break
     u-=w
   return p,cl
  u-=ct
def _k4cls(o):
 rc=[[0,0]for _ in range(33)];rc[32]=[1,1];nx=[[[-1,-1],[-1,-1]]for _ in range(32)]
 for b in range(31,-1,-1):
  e9,e8,e9p,e8p,di=BE[13]>>b&1,BE[12]>>b&1,CE[13]>>b&1,CE[12]>>b&1,K4_DIF10>>b&1
  al=(0,1)if K4_CUBE>>b&1 else(K4_E11A>>b&1,)
  for bw in(0,1):
   for bt in al:
    d=(e8p if e9p else bt)-(e8 if e9 else bt)-bw;o.o+=20
    if(d&1)==di and rc[b+1][d<0]:rc[b][bw]=1;nx[b][bw][bt]=int(d<0)
 C=[];S=[(0,0,0)];c11e=K4_W11C+K4_C11&M
 while S:
  b,v,bw=S.pop();o.o+=16
  if b==32:
   w11=c11e-v&M;o.o+=32
   if(s0(w11+K4_DL[11]&M)-s0(w11)&M)in K4_GOOD:C.append(_k4ctup(v-K4_C11&M));o.o+=48
   continue
  for bt in(0,1):
   nb=nx[b][bw][bt]
   if nb>=0:S.append((b+1,v|bt<<b,nb))
 n=len(C);keys=[(c[4]<<32)|c[0]for c in C];o.o+=8*n
 for gap in(701,301,132,57,23,10,4,1):
  for i in range(gap,n):
   tk=keys[i];tc=C[i];j=i
   while j>=gap and keys[j-gap]>tk:keys[j]=keys[j-gap];C[j]=C[j-gap];j-=gap;o.o+=20
   keys[j]=tk;C[j]=tc;o.o+=16
 return C
class _K4C:o=0
_k4c=_K4C();K4_Q=[]
def _k4fin(k,cs,bmp,sm,o):
 B=[];W=_k4new(o);j=0
 for wi in range(1024):
  x=bmp[wi];o.o+=24
  if not x:continue
  bmp[wi]=0
  while x:
   lo=x&-x;x^=lo;b=_ctz256(lo);v=(wi<<8)|b;_k4acc(W,j,v,o);j+=1;o.o+=64
   if j==256:B.append((tuple(_k4tr(W,o)[:18]),256,ONES));W=_k4new(o);j=0
 if j:B.append((tuple(_k4tr(W,o)[:18]),j,(1<<j)-1))
 K4_Q.append((k,tuple(cs),tuple(B),sm))
def _k4build(o):
 C=_k4cls(o);g=-1;cs=[];sm=None;bmp=[0]*1024;o.o+=8*1024
 Mm=[[[None]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)]
 Tg=[[[0]*(8<<len(_K4LV[s][i]))for i in range(32)]for s in range(3)];tag=0
 for lo in range(0,len(C),256):
  F,V=_k4fe(C[lo:lo+256],o)
  for l,c in enumerate(C[lo:lo+256]):
   k=c[4]
   if k!=g:
    if cs:_k4fin(g,cs,bmp,sm,o)
    g=k;cs=[];sm=None
   e=0;tag+=1
   for p in _k4lf(F,V,l,18,o,Mm,Tg,tag):bmp[p>>8]|=1<<(p&255);e=1;o.o+=14
   if e:
    cs.append(c[0])
    if sm is None:tag+=1;sm=(next(_k4lf(F,V,l,32,o,Mm,Tg,tag)),c[0])
  F=V=None
 if cs:_k4fin(g,cs,bmp,sm,o)
_k4build(_k4c)
assert len({g[0]for g in K4_Q})==len(K4_Q)==K4_NG and sum(len(g[1])for g in K4_Q)==K4_NC and sum(len(g[2])for g in K4_Q)==K4_NB,'k4 list'
K4_SETUP=_k4c.o;K4_T10=s0(BW[10]+K4_DL[10]&M)-s0(BW[10])&M
K4_CLASS_CONST={}
def h4ok(a2,a3):c=_k4class(a3);return int(MAJ(BA[8],a3,a2)-CH(BE[12],c['E11'],a2+c['t16']&M)&M==FIB and inF(c['C17K']-s1(BW[15])-c['t16']-a2&M,K4_DL[10],K4_T10)and not(a2+c['t16']^c['E11'])>>30&1)
def _k4ind():
 f=_k4ind.__dict__
 if'X'not in f:
  X=f['X']=[];o=_K4C()
  for k,cs,_,_ in K4_Q[::K4_IND]:
   C=[_k4class(cs[0])];F,V=_k4fe(C,o)
   for l,c in enumerate(C):
    G=[];z=n=M;e=[v for idx,v in enumerate(_k4lf(F,V,l,32,o))if not idx&15]
    for i in range(0,len(e),256):
     W=_k4new(None)
     for j,v in enumerate(e[i:i+256]):_k4acc(W,j,v,None)
     P_=_k4tr(W,None);r=len(e[i:i+256]);R_=(1<<r)-1;zb=ob=M
     for b in range(32):
      if P_[b]&R_:zb&=~(1<<b)
      if P_[b]&R_!=R_:ob&=~(1<<b)
     G.append((P_,r,zb,ob));z&=zb;n&=ob
     if len(G)==28:X.append((c,G));G=[]
    if G:X.append((c,G))
    K4_CLASS_CONST[c['a3']]=z,n
 return f['X']
def k4_x(planes,j):return sum((planes[b]>>j&1)<<b for b in range(32))
def k4_eval(s,a0,a1,u):
 s.cap('g11');t0=s.m.o;s.k4q(a0,u);s.k4o+=s.m.o-t0
 if s.check or s.measure:
  m=s.m;o=m.o;cc=list(m.c);zz=list(m.z);z=dict(s.st)
  if s.check and s.st['f9']<2:
   _gc=s.gcap;s.gcap=None
   for g in K4_Q:
    n=s.st.get('k4_w17a',0);s.k4q(a0,u,(g[0],expand(k4_words(s.cv,a0,a1,*g[3]),18)[17]))
    assert s.st.get('k4_w17a',0)>n,'k4 plant'
   s.st=z;s.gcap=_gc
  s.__dict__.setdefault('k4D',[]).append((a0,u));m.o=o;m.c=cc;m.z=zz
def k4q(s,a0,u,T=None):
 m=s.m;cv=s.cv;a0,a1,u,w=s.k4x((a0,u));tg=T[1]if T else W17PUB
 WB=s.k4_WB;RB=s.k4_RB;y=s.k4_y
 for i in range(18):WB[i]=m.sb(0,m.a(m.sr(w,i),1))
 for gi in range(K4_NG):
  kd,cs,B,_=K4_Q[gi]
  if T and T[0]!=kd:continue
  m.ad(gi,1);m.jge(gi,K4_NG)
  r=m.a(m.sb(m.sb(m.ad(kd,tg),u),w),M32)
  for i in range(32):RB[i]=m.sb(0,m.a(m.sr(r,i),1))
  nb=len(B)
  for bi in range(nb):
   P_,n,nm=B[bi];m.ad(bi,1);m.jge(bi,nb)
   c=k=acc=None
   for i in range(18):
    p=m.ld(P_,i);t=m.x(p,WB[i]);y[i]=t if c is None else m.x(t,c)
    if i<17:c=m.a(p,WB[i])if c is None else m.r(m.a(p,WB[i]),m.a(t,c))
   for i in range(32):
    t=m.x(y[i],RB[i]);v=t if k is None else m.x(t,k)
    if i<31:k=m.a(y[i],RB[i])if k is None else m.r(m.a(y[i],RB[i]),m.a(t,k))
    if i<14:y[18+i]=m.x(m.x(v,y[i+7]),y[i+3])
    else:
     e=m.x(y[(i+7)%32],y[i-14]);e=m.x(e,y[i+3])if i<29 else e;e=m.x(v,e);acc=e if acc is None else m.r(acc,e)
    if not T and i>=22 and not m.jnz(m.a(m.n(acc),nm)):break
   h=m.a(m.n(acc),nm)
   if s.st is not None:s.st['k4q']=s.st.get('k4q',0)+n
   while m.jnz(h):
    s.cap('g13')
    lo,j=s.find_lane(h);h=m.x(h,lo);x=0;m.mv()
    for b in range(32):x=m.r(x,m.sl(m.a(m.srv(y[b],j),1),b))
    if s.st is not None:s.st['k4s']=s.st.get('k4s',0)+1
    if s.check:assert s0(x)==x+r&M
    x=s32(m,x,w);w9=s32(m,s.C9,a1)
    ncs=len(cs)
    for ci in range(ncs):
     s.cap('g14');a3=cs[ci];m.ad(ci,1);m.jge(ci,ncs)
     W=m_k4_words(m,cv,a0,a1,x,a3,s.k4_A,s.k4_E,s.k4_W)
     if m.jne(W[9],w9)or m.jne(m_expand18(m,W),tg)or not m_inF(m,W[10],K4_DL[10],K4_T10):continue
     if s.st is not None:s.st['k4_w17a']=s.st.get('k4_w17a',0)+1
     if T:break
     for bi2 in range(ncs):
      s.cap('g15');b=cs[bi2];m.ad(bi2,1);m.jge(bi2,ncs)
      W1m=m_k4_words(m,cv,a0,a1,x,b,s.k4_A,s.k4_E,s.k4_W)
      if m.jne(W1m[9],w9)or m.jne(m_expand18(m,W1m),W17PUB)or not m_inF(m,W1m[8],D8,T8):continue
      if s.st is not None:s.st['k4_w17']=s.st.get('k4_w17',0)+1
      W2m=m_k4_second(m,W1m,s.k4_W2);h1=compress(cv,W1m);h2=compress(cv,W2m);m.ch(2)
      neq=0;eqh=1
      for q in range(16):neq=m.r(neq,m.ne(W1m[q],W2m[q]))
      for q in range(8):eqh=m.a(eqh,m.x(1,m.ne(h1[q],h2[q])))
      if m.jnz(neq)and m.jnz(eqh):
       for p_ in range(2):
        w1p=w2p=0
        for q in range(8):w1p=m.r(w1p,m.sl(W1m[8*p_+q],32*(7-q)));w2p=m.r(w2p,m.sl(W2m[8*p_+q],32*(7-q)))
        m.st(s.out_buf,2+p_,w1p);m.st(s.out_buf,4+p_,m.ld(s.out_buf,p_));m.st(s.out_buf,6+p_,w2p)
       s.success=1;m.mv()
       if s.st is not None:s.st['collisions']=s.st.get('collisions',0)+1
       return
     break
def k4x(s,q):
 m=s.m;cv=s.cv;a0,u=q;a1=m.a(m.ad(m.ad(ms0(m,u),a0),s.CA1),M32)
 e1=s32(m,m.sb(m.ad(cv[2],a1),mS0(m,a0)),mMAJ(m,a0,cv[0],cv[1]));e0=m.ad(a0,s.c[1])
 w2b=s32(m,m.sb(m.sb(m.sb(m.sb(m.sb(0,mS0(m,a1)),mMAJ(m,a1,a0,cv[0])),cv[5]),mS1(m,e1)),mCH(m,e1,e0,cv[4])),K[2])
 return a0,a1,u,w2b
Attack.k4x=k4x
def k4f(s,ks):
 for C,G in _k4ind():
  for q in ks:s.k4p(*s.k4x(q),C,G)
def k4p(s,a0,a1,u,w2b,C,G):
 m=s.m;B=K4BS(m);ib=getattr(s,'k4_ib',0)
 a3=C['a3'];Lw=B.lit(w2b);Sl=B.lit(C['t16']-u-C['C17K']+W17PUB&M);f8=ib or s.check or s.measure
 if f8:
  _t8=(m.o,list(m.c),list(m.z));P_a0A8=B.bcast(m.a(m.ad(a0,BA[8]),M32));P_a1=B.bcast(a1);L8=B.lit(BA[8])
  P_or=B.bcast(m.r(a3,a1));P_and=B.bcast(m.a(a3,a1));P_a0p=B.sub(B.lit(C['CW8']),B.sub(P_a0A8,B.lit(C['S0a3'])));P_a1=B.add(P_a1,B.lit(C['CE5B']));La3=B.lit(a3);m.o,m.c,m.z=_t8
 zz,oo=K4_CLASS_CONST[a3]
 for planes,nl,zb,ob in G:
  zc=zz|zb;oc=oo|ob
  Xp=[_LO if oc>>i&1 else _LZ if zc>>i&1 else m.ld(planes,i)for i in range(32)]
  y=B.add(Xp,Lw);z=B.add(Xp,Sl);sy=B.s0p(y)
  acc17=_LZ
  for i in range(32):acc17=B.R(acc17,B.X(sy[i],z[i]))
  acc8=None
  if f8:
   _t8=(m.o,list(m.c),list(m.z))
   E10=B.add(Xp,B.lit(C['t16']))
   MJ=[B.R(B.A(Xp[i],P_or[i]),P_and[i])for i in range(32)]
   MJ2=[B.R(B.A(L8[i],La3[i]),B.A(Xp[i],B.R(L8[i],La3[i])))for i in range(32)]
   E9=B.sub(P_a1,MJ2)
   CHp=[E10[i]if C['E11']>>i&1 else E9[i]for i in range(32)]
   W8=B.sub(B.add(P_a0p,MJ),CHp)
   W8D=list(W8);W8D[30]=B.N(W8[30]);W8D[31]=B.X(W8[31],W8[30])
   Sb=B.s0p(W8);Sa=list(Sb)
   for i in 12,13,23,24,27,28:Sa[i]=B.X(B.X(W8D[(i+7)%32],W8D[(i+18)%32]),W8D[i+3])
   Sb=B.add(Sb,B.lit(T8));acc8=_LZ
   for i in range(32):acc8=B.R(acc8,B.X(Sa[i],Sb[i]))
   m.o,m.c,m.z=_t8
  if ib:
   F=(1<<nl)-1;q=~(acc8&F if not isinstance(acc8,_L)else F*acc8.v)&F
   while q:
    j=_ctz256(q&-q);q&=q-1;s.k4n=getattr(s,'k4n',0)+1
    x=k4_x(planes,j);c=C['C17K']-x-C['t16']&M;y=x,c;R_=s.__dict__.setdefault('k4i',{}).setdefault((a0,u),[0,set(),0,set()]);R_[0]+=1;R_[1].add(y);w=c+s0(x+w2b&M)+u&M
    if(w*2654435761&M)>>32-ib==0:R_[2]+=1;R_[3].add(y)
Attack.k4_eval=k4_eval;Attack.k4f=k4f;Attack.k4p=k4p;Attack.k4q=k4q
def k4d(s,a0,u):
 m=s.m;t0=m.o;s.cap('g12')
 k=m.r(m.sl(a0,32),u);h=m.a(m.x(m.x(a0,u),m.sr(a0,11)),2047)
 for step in range(2048):
  if(step&63)==63:s.cap('g12')
  m.ad(step,1);m.jge(step,2048)
  bi=m.sr(h,8);bp=m.a(h,255);bw=m.ld(s.k4_bmp,bi);occ=m.a(m.srv(bw,bp),1)
  if m.jz(occ):
   if m.jge(s.k4_cnt,944):s.k4o+=m.o-t0;return 0
   wi=m.sr(h,2);sh=m.sl(m.a(h,3),6);tw=m.ld(s.k4_tab,wi)
   msk=m.n(m.slv(M64,sh));m.st(s.k4_tab,wi,m.r(m.a(tw,msk),m.slv(k,sh)))
   m.st(s.k4_bmp,bi,m.r(bw,m.slv(1,bp)));s.k4_cnt=m.ad(s.k4_cnt,1)
   s.k4o+=m.o-t0;return 1
  wi=m.sr(h,2);sh=m.sl(m.a(h,3),6);cur=m.a(m.srv(m.ld(s.k4_tab,wi),sh),M64)
  if m.jeq(cur,k):s.k4o+=m.o-t0;return 0
  h=m.a(m.ad(h,1),2047)
 s.k4o+=m.o-t0;return 0
Attack.k4d=k4d
K4_EN_F9_LB=7182690.0
K4_F9_WIN=940.0
R_LB=0.991045
K4_DIV=1.0-0.0120
BW_CONST=9770571140656445521920
def k4_budget():
 import math
 lam=(-math.log(1-0.39)+2**-40)/K4_DIV;B=lam/(K4_F9_WIN*K4_EN_F9_LB*2**-32*2**-74.6877)
 bw=math.ceil(B/R_LB);bg=sum(c*g for c,g in zip(GCAP_WIN,GCAPS))+759536*3827+2865520*2299+22*1274+511+22*1021+23*1532
 return bw,bw*bg
K4_PASS=733+sum(110+401*len(g[2])for g in K4_Q);assert K4_PASS==120493 and K4_HD==0 and 32*(table_words()+P.QCAP//4+1+18*sum(len(g[2])for g in K4_Q))+356797<=2**20,'k4 opc'
def _xd(w):
 w[1]=W17PUB-s1(w[15])-w[10]-s0(w[2])&M;w[0]=G16-s1(w[14])-w[9]-s0(w[1])&M;c=invert_downward(BA[14:20],BE[14:20],w)[0];A,E,_=traj(c,w,21);B,F,_=traj(c,k4_second(w),21);f=lambda t:A[t]^B[t]==BA[t]^CA[t]and E[t]^F[t]==BE[t]^CE[t]
 return f(22)*(1+f(23))
GEN_EXPERIMENTS="r39-transplant-claw","r39k4-window-small"
def _e1(i,sd):
 if i==0:
  adv=verify_advice_construction()
  assert adv=={"g16_fibre_size":2,"g17_fibre_size":1,"fibre_dfs_ops":1944,"downward_inv_ok":1,"advice_slice_cands":256,"advice_slice_hits":1,"ops_per_cand":422}
  # Self-verify static_step exact gate counts & bit-exactness against scalar fstep!
  tr=random.Random(1);tcv=[tr.getrandbits(32)for _ in range(8)];tc=consts(tcv);tm=Mach();am=Mach()
  R1=[0]*65;R2=[0]*65;cp=([0]*32,[0]*32,[0]*32,[0]*32,[0]*32);ss=tuple([0]*32 for _ in range(7));m_prep_planes(tm,tc,cp)
  xs=[tr.getrandbits(32)for _ in range(256)]
  for j in range(32):R1[j]=R2[j]=sum(((xs[l]>>j)&1)<<l for l in range(256))
  static_step(R1,0,32,cp,ss,tm);static_step(R2,0,32,cp,ss,Mach(),am)
  assert R1[32:65]==R2[32:65]and am.c==[625,401,190,0,0,0,0,0,0,0,0,0]and am.z[0]==65
  for l in range(256):assert sum(((R1[32+j]>>l)&1)<<j for j in range(32))==fstep(xs[l],tc)
  # Self-verify exact big-endian 128-byte SHA-256 output serialization round-trip (window_setup + k4q + main)!
  sr0,sr1=tr.getrandbits(256),tr.getrandbits(256);sm0=[(sr0>>32*(7-j))&M for j in range(8)]+[(sr1>>32*(7-j))&M for j in range(8)]
  ob=[sr0,sr1,0,0,sr0,sr1,0,0]
  for p_ in range(2):
   w1p=w2p=0
   for q in range(8):w1p|=MP_PUB[8*p_+q]<<32*(7-q);w2p|=M_PUB[8*p_+q]<<32*(7-q)
   ob[2+p_]=w1p;ob[6+p_]=w2p
  b1=bytes.fromhex("".join("%064x"%ob[j]for j in range(4)));b2=bytes.fromhex("".join("%064x"%ob[4+j]for j in range(4)))
  u32=lambda b:[int.from_bytes(b[4*k:4*k+4],"big")for k in range(16)]
  assert len(b1)==len(b2)==128 and b1[:64]==b2[:64]and b1!=b2 and u32(b1[:64])==sm0 and u32(b1[64:])==list(MP_PUB)and u32(b2[64:])==list(M_PUB)and compress(CV_PUB,u32(b1[64:]))==compress(CV_PUB,u32(b2[64:]))
  Q=[g[3]for g in K4_Q];W=[k4_words(CV_PUB,BA[4],BA[5],*q)for q in Q];A0,E0,_=traj(CV_PUB,MP_PUB,16);A1,E1,_=traj(CV_PUB,M_PUB,16);T=[]
  for w in W:
   a,e,_=traj(CV_PUB,w,16);b,f,_=traj(CV_PUB,k4_second(w),16)
   T.append(int(all(a[r]^b[r]==A0[r]^A1[r]and e[r]^f[r]==E0[r]^E1[r]for r in range(20))and a[8:20]==A0[8:20]and e[12:20]==E0[12:20]))
  out={"sfs_collision":int(compress(CV_PUB,MP_PUB)==compress(CV_PUB,M_PUB)and MP_PUB!=M_PUB),"advice_w16_is_g":int(expand(MP_PUB)[16]==G16),"advice_w17":int(expand(MP_PUB)[17]==W17PUB),"fibre":FIB,"fibre_shift":K4_HD,"groups":len(Q),"classes":sum(len(g[1])for g in K4_Q),"sample_valid":sum(h4ok(*q)for q in Q),"sample_w9_shifted":sum(w[9]==BW[9]+K4_HD&M for w in W),"sample_w16_one_value":len({expand(w)[16]for w in W}),"sample_trail":sum(T),"g16_fibre_size":adv["g16_fibre_size"],"g17_fibre_size":adv["g17_fibre_size"],"fibre_dfs_ops":adv["fibre_dfs_ops"],"advice_slice_hits":adv["advice_slice_hits"],"static_step_ok":1}
  assert out=={"advice_slice_hits":1,"advice_w16_is_g":1,"advice_w17":1,"classes":512,"fibre":9246644,"fibre_dfs_ops":1944,"fibre_shift":0,"g16_fibre_size":2,"g17_fibre_size":1,"groups":68,"sample_trail":68,"sample_valid":68,"sample_w16_one_value":1,"sample_w9_shifted":68,"sfs_collision":1,"static_step_ok":1}
  return out
 rnd=random.Random(sd)
 cv=[rnd.getrandbits(32)for _ in range(8)]
 a0=rnd.getrandbits(32)&~1;u=rnd.getrandbits(32)|1
 c=consts(cv)
 a1=recover_a1(cv,a0,u);W=k4_words(cv,a0,a1,*K4_Q[sd%len(K4_Q)][3]);V=k4_second(W)
 A1,E1,_=traj(cv,W);A2,E2,_=traj(cv,V)
 out={"transplant_ok":int(A1[8:20]==BA[8:20]and E1[12:20]==BE[12:20]and A2[8:20]==CA[8:20]and E2[12:20]==CE[12:20]),"w1_is_u":int(W[1]==u),"w16_identity":int(expand(W)[16]-G16&M==fstep(u,c)-fstep(a0,c)&M)}
 assert out=={"transplant_ok":1,"w1_is_u":1,"w16_identity":1}
 if i==1:out.update(verify_advice_construction())
 return out
def _k4e(i,sd):
 if i>3:return None
 A=Attack(win=1<<21,seed=sd,check=True,k4=True,gcap=GCAP_WIN);A.k4_ib=7
 A.run_window();st=A.st;assert all(A.m.c[j]<=GCAP_WIN[j]for j in range(12))
 t=st["claws_distinct"],st["f9"],0,st.get("k4q",0),st.get("k4s",0),st.get("k4_w17",0),A.k4o,A.m.o
 if i==1:
  gc_mid=tuple(max(GR_DEF[1][j]+100,A.m.c[j]//2)for j in range(12))
  C=Attack(win=1<<21,seed=sd,k4=True,check=False,gcap=gc_mid);C.run_window()
  assert all(C.m.c[j]<=gc_mid[j]for j in range(12)),'gcap_mid'
 I=[(len(r[1]),len(r[3]))for r in getattr(A,'k4i',{}).values()]
 v=sum(d for d,k in I),sum(k for d,k in I),round(sum((k-d/128)**2/(d/128*127/128)for d,k in I),4),len(I)
 R=_k4e.__dict__.setdefault('R',[]);R+=[v];d,q,x,nc=[sum(e[j]for e in R)for j in range(4)]
 if len(R)==4 and d>0:assert(q-d/128)**2<10.83*d/128,'k4 diag'
 if i!=1:
  c=K4_Q[sd%K4_NG][1];o=_K4C();F,V=_k4fe([_k4class(a)for a in c],o);D=[(c[l],*_k4dp(F,V,l,o))for l in range(len(c))];tot=sum(d[1]for d in D);r=random.Random(sd);g=r.getrandbits;C=A.cv;X=_k4e.__dict__.setdefault('X',[0]*3);x=X[:]
  for a0,u in getattr(A,'k4D',[]):
   a1=recover_a1(C,a0,u)
   for _ in range(1000):
    w=k4_words(C,a0,a1,*_k4dr(D,r.randrange(tot)))
    if inF(w[8],D8,T8):
     X[0]+=1;X[1]+=_xd(w)>0
     while 1:
      a2,a3=_k4dr(D,r.randrange(tot));W9=W8=1
      while not inF(W9,D9,T9):W9=g(32)
      while not inF(W8,D8,T8):W8=g(32)
      b1=k4_words(C,0,0,a2,a3)[9]-W9&M;k=k4_words(C,0,b1,a2,a3)[8];W8^=k-W8&1;y=k4_words(C,k-W8&M,b1,a2,a3)
      if y[1]&1:break
     X[2]+=_xd(y)>0
  if i==3 and X[0]>0:assert(X[1]-X[2])**2<=4.5*X[0]
 return{"distinct_claws":t[0],"passed_f9":t[1],"k4_lanes":t[3],"k4_surv":t[4],"k4_w17":t[5],"k4_ops":t[6],"ops":t[7],"gates":A.m.gates(),"k4_setup":K4_SETUP,"ind_D":v[0],"ind_K":v[1],"ind_x2":v[2],"ind_claws":v[3],**({"gcap_mid_ok":1}if i==1 else{"xr_n":X[0]-x[0],"xr18":X[1]-x[1],"xv18":X[2]-x[2]})}
def serve():
 import json
 req=json.load(sys.stdin)
 eid=req["experiment_id"]
 if eid[:9]=="r39-mate-":return exec(open(__file__).read().split("'"*3)[1],{"L":sys.modules[__name__],"Q_":req})
 if eid not in GEN_EXPERIMENTS:raise SystemExit("unknown experiment id")
 fn=_h8 if eid==GEN_EXPERIMENTS[0]else _k4e
 rows=[]
 for t in req["trials"]:
  obs=fn(t["trial"],int(t["seed"][:16],16))
  row={"trial":t["trial"],"message_a_hex":None,"message_b_hex":None}
  if obs:row["observations"]=obs
  rows.append(row)
 sys.stdout.write(json.dumps({"schema_version":1,"trials":rows},sort_keys=True,separators=(",",":"))+"\n")
def main():
 a=sys.argv[1:]
 if "--attack" in a:
  seed=int(a[a.index("--seed")+1])if "--seed" in a else None;w=0;BW_=BW_CONST
  A=Attack(win=P.WIN,seed=seed,check=False,k4=True,gcap=GCAP_WIN,measure=False)
  while w<BW_:
   A.run_window();w+=1
   if A.success:
    m1="".join("%064x"%A.out_buf[j]for j in range(4));m2="".join("%064x"%A.out_buf[4+j]for j in range(4))
    print("collision",m1,m2,flush=True);return
  print("no collision %d %d"%(w,BW_),flush=True);sys.exit(1)
 serve()
H8T=(2,3)
def _h8w(sd):
 A=Attack(win=1<<21,seed=sd,k4=True,gcap=GCAP_WIN,measure=True);A.run_window();assert all(A.m.c[j]<=GCAP_WIN[j]for j in range(12))
 return A.st['f9'],A.m.o,A.m.gates()
def _h8(i,sd):
 o=_e1(i,sd)
 if i in H8T:
  f9,op,gt=_h8w(sd);o.update({'h8_F':f9,'h8_ops':op,'h8_gates':gt})
 return o
r'''import sys,json,random,math,struct
M=0xffffffff
class Sw:
 def __init__(w,L):
  w.L=L;w.m=int.from_bytes((M).to_bytes(8,"little")*L,"little");w.o=int.from_bytes((1).to_bytes(8,"little")*L,"little")
 def bc(w,c):return(c&M)*w.o
 def rnd(w,rng):return rng.getrandbits(64*w.L)&w.m
 def S1(w,e):return((e>>6|e<<26)^(e>>11|e<<21)^(e>>25|e<<7))&w.m
 def S0(w,a):return((a>>2|a<<30)^(a>>13|a<<19)^(a>>22|a<<10))&w.m
 def s1(w,u):return((u>>17|u<<15)^(u>>19|u<<13)^(u>>10))&w.m
 def s0(w,v):return((v>>7|v<<25)^(v>>18|v<<14)^(v>>3))&w.m
 def neg(w,z):return((z&w.m)^w.m)+w.o
 def zero(w,x):
  f=(((x+w.m)>>32)&w.o)^w.o;out=[]
  while f:lo=f&-f;out.append((lo.bit_length()-1)>>6);f^=lo
  return out
 def get(w,x,i):return(x>>(64*i))&M
Z=Sw(1);S0,S1,s0,s1=Z.S0,Z.S1,Z.s0,Z.s1
def CH(e,f,g):return(e&f)^(~e&g&M)
def MJ(a,b,c):return(a&b)^(a&c)^(b&c)
def cr(n):
 x=1<<(n.bit_length()//3+1)
 while 1:
  y=(2*x+n//(x*x))//3
  if y>=x:return x
  x=y
K=[cr(p<<96)&M for p in[p for p in range(2,168)if all(p%q for q in range(2,p))]]
NR=39
CV=[int(x,16)for x in "39270038 48b1db34 2a52ee53 3ccebf95 0c46e14c 1be67ece c419180a d107377e".split()]
MX=[int(x,16)for x in("e3da7e02 00325ad5 ac6246b3 86b50b22 e958b1fe 255d831f ef60aa41 3370e523 "
"b7793b56 08cfe0c8 40476f09 16ecf668 e81e9d82 aa6e62c3 43768778 4890b65c").split()]
DL=[0]*8+[0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0]
MY=[(a+b)&M for a,b in zip(MX,DL)]
PIN={16:0x9776869e,17:0x771adf7e}
T8,T9,MASK8,MASK9=0x087ff000,0x03010000,0xCC19E60C,0xF9983C0F
CA={18:"=u"+"="*30}
CE={18:"0=======0=====100==000=0=======0",19:"============u=============n=====",
20:"======uu=======u================",22:"=u"+"="*30,23:"=0"+"="*30}
LIN=[(0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),
(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),
(1,17,19,1,18,19,0)]
def cell(s):
 m=v=d=0
 for i,c in enumerate(s):
  b=1<<(31-i);m|=b*(c in "01un");v|=b*(c in "1u");d|=b*(c in "un")
 return(m,v,M,d)
EQ=cell("="*32);CAr={t:cell(CA.get(t,"="*32))for t in range(18,24)};CEr={t:cell(CE.get(t,"="*32))for t in range(18,24)}
NF={t:bin(CEr[t][0]).count("1")for t in CEr}
def trace(cv,w,nr):
 W=list(w)
 for i in range(16,nr):W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M)
 A=[cv[3],cv[2],cv[1],cv[0]];E=[cv[7],cv[6],cv[5],cv[4]]
 for i in range(nr):
  e=(A[i]+E[i]+S1(E[i+3])+CH(E[i+3],E[i+2],E[i+1])+K[i]+W[i])&M
  A.append((e-A[i]+S0(A[i+3])+MJ(A[i+3],A[i+2],A[i+1]))&M);E.append(e)
 return A,E,W
def compress(cv,w):
 A,E,_=trace(cv,w,NR)
 return[(x+y)&M for x,y in zip(cv,A[-1:-5:-1]+E[-1:-5:-1])]
def dok(c,D):
 m,v,dm,d=c;cs=1
 for b in range(32):
  ns=0;db=(D>>b)&1
  for cin in(0,1):
   if(cs>>cin)&1:
    for xb in(0,1):
     if(m>>b)&1 and xb!=(v>>b)&1:continue
     if(dm>>b)&1 and db^cin!=(d>>b)&1:continue
     ns|=1<<((xb&db)|(xb&cin)|(db&cin))
  cs=ns
  if not cs:return False
 return True
class St:pass
def cp(s):
 n=St();n.xa,n.xe,n.xw,n.ya,n.ye,n.yw=s.xa[:],s.xe[:],s.xw[:],s.ya[:],s.ye[:],s.yw[:];return n
def wd(s,u):return s1(s.yw[u-2])-s1(s.xw[u-2])+s.yw[u-7]-s.xw[u-7]+DL[u-16]+s0(s.yw[u-15])-s0(s.xw[u-15])
def consts(s,t):
 xa,xe,ya,ye=s.xa,s.xe,s.ya,s.ye;i=t+4
 rx=xa[i-4]+xe[i-4]+S1(xe[i-1])+CH(xe[i-1],xe[i-2],xe[i-3])
 ry=ya[i-4]+ye[i-4]+S1(ye[i-1])+CH(ye[i-1],ye[i-2],ye[i-3])
 cx=-xa[i-4]+S0(xa[i-1])+MJ(xa[i-1],xa[i-2],xa[i-3])
 cy=-ya[i-4]+S0(ya[i-1])+MJ(ya[i-1],ya[i-2],ya[i-3])
 d=wd(s,t);de=ry-rx+d
 return cx&M,(rx+K[t])&M,de&M,(de+cy-cx)&M,d&M,cy&M
def setrow(s,t,ex):
 cx,rx,de,da,d,cy=consts(s,t);i=t+4
 s.xe[i]=ex;s.xw[t]=(ex-rx)&M;s.xa[i]=(ex+cx)&M
 s.ye[i]=(ex+de)&M;s.yw[t]=(s.xw[t]+d)&M;s.ya[i]=(s.ye[i]+cy)&M
def cok(c,x,y):return(x&c[0])==c[1]and((x^y)&c[2])==c[3]
def rowok(s,t):
 i=t+4
 if not(cok(CAr[t],s.xa[i],s.ya[i])and cok(CEr[t],s.xe[i],s.ye[i])and cok(EQ,s.xw[t],s.yw[t])):return False
 g=lambda k,r:(s.xa if k==0 else s.xe)[r+4]
 return t!=18 or all(((g(k1,r1)>>b1)^(g(k2,r2)>>b2))&1==df for k1,r1,b1,k2,r2,b2,df in LIN)
def rowokv(s,t,xw,ex,ax,yw,ye,ay):
 if not(cok(CAr[t],ax,ay)and cok(CEr[t],ex,ye)and cok(EQ,xw,yw)):return False
 if t!=18:return True
 for k1,r1,b1,k2,r2,b2,df in LIN:
  v1=(ax if k1==0 else ex)if r1==18 else(s.xa if k1==0 else s.xe)[r1+4]
  v2=(ax if k2==0 else ex)if r2==18 else(s.xa if k2==0 else s.xe)[r2+4]
  if((v1>>b1)^(v2>>b2))&1!=df:return False
 return True
def look1(s,t,ex,ax,ye,ay):
 i=t+5
 d=wd(s,t+1)&M
 if d:return False
 rx=s.xa[i-4]+s.xe[i-4]+S1(ex)+CH(ex,s.xe[i-2],s.xe[i-3])
 ry=s.ya[i-4]+s.ye[i-4]+S1(ye)+CH(ye,s.ye[i-2],s.ye[i-3])
 cx=-s.xa[i-4]+S0(ax)+MJ(ax,s.xa[i-2],s.xa[i-3])
 cy=-s.ya[i-4]+S0(ay)+MJ(ay,s.ya[i-2],s.ya[i-3])
 de=ry-rx+d
 return dok(CAr[t+1],(de+cy-cx)&M)and dok(CEr[t+1],de&M)
def wd2(s,t,xw,yw):return(s1(yw)-s1(xw)+s.yw[t-5]-s.xw[t-5]+DL[t-14]+s0(s.yw[t-13])-s0(s.xw[t-13]))&M
def cands(s,t,nb,sw,rng):
 cx,rx,de,da,dw,cy=consts(s,t)
 if dw:return[]
 mA,vA,_,dA=CAr[t];mE,vE,_,dE=CEr[t];nx=t<23;m=sw.m
 xa,xe,ya,ye=s.xa,s.xe,s.ya,s.ye;i=t+4;bc=sw.bc;S0v,S1v=sw.S0,sw.S1
 DE,CX,DA,NM,VE,DEc,MA,VA,DAc=bc(de),bc(cx),bc(da),bc(~mE),bc(vE),bc(dE),bc(mA),bc(vA),bc(dA)
 if nx:
  CD=bc(ya[i-3]+ye[i-3]-xa[i-3]-xe[i-3]+wd(s,t+1));CN=bc(xa[i-3]-ya[i-3])
  xe1,xe2,ye1,ye2,xa1,xa2,ya1,ya2=[bc(z)for z in(xe[i-1],xe[i-2],ye[i-1],ye[i-2],xa[i-1],xa[i-2],ya[i-1],ya[i-2])]
 good=[]
 for _ in range(nb):
  ex=(sw.rnd(rng)&NM)|VE;ey=(ex+DE)&m;ax=(ex+CX)&m;ay=(ax+DA)&m
  bad=(ex^ey^DEc)|((ax&MA)^VA)|(ax^ay^DAc)
  if nx:
   deu=(CD+S1v(ey)+(ye2^(ey&(ye1^ye2)))+sw.neg(S1v(ex)+(xe2^(ex&(xe1^xe2)))))&m
   bad|=(deu+S0v(ay)+((ay&(ya1|ya2))|(ya1&ya2))+sw.neg(S0v(ax)+((ax&(xa1|xa2))|(xa1&xa2)))+CN)&m
  good+=[sw.get(ex,q)for q in sw.zero(bad)]
 out=[]
 for ex in good:
  axv=(ex+cx)&M;yev=(ex+de)&M;xwv=(ex-rx)&M;ywv=(xwv+dw)&M;ayv=(yev+cy)&M
  if not rowokv(s,t,xwv,ex,axv,ywv,yev,ayv):continue
  if nx and not look1(s,t,ex,axv,yev,ayv):continue
  if t<22 and wd2(s,t,xwv,ywv):continue
  out.append(ex)
 return out
def start():
 s=St();s.xa=[0]*43;s.xe=[0]*43;s.ya=[0]*43;s.ye=[0]*43
 s.xw=MX[:]+[0]*(NR-16);s.yw=MY[:]+[0]*(NR-16)
 Ax,Ex,_=trace(CV,MX,NR);Ay,Ey,_=trace(CV,MY,NR)
 for r in range(15,20):s.xa[r],s.xe[r],s.ya[r],s.ye[r]=Ax[r],Ex[r],Ay[r],Ey[r]
 for t in(16,17):setrow(s,t,PIN[t])
 return s
CFG={18:(512,8),19:(2048,8),20:(2048,8),21:(128,4),22:(256,6),23:(4,1)}
NP=800
def smc(rng):
 P=[start()]*NP;ks=[];l2=0.0;SW={}
 for t in range(18,24):
  L,nb=CFG[t];sw=SW.setdefault(L,Sw(L));pool=[]
  for pi,p in enumerate(P):
   for ex in cands(p,t,nb,sw,rng):pool.append((pi<<32)|ex)
  ks.append(len(pool))
  if not pool:return None,ks,None
  l2+=math.log2(len(pool)/(NP*nb*L))-NF[t]
  P2=[]
  for _ in range(NP):
   e=pool[rng.randrange(len(pool))];s2=cp(P[e>>32]);setrow(s2,t,e&M);P2.append(s2)
  P=P2
 return P,ks,l2
def inF(i,T,w):return((s0((w+DL[i])&M)-s0(w))&M)==T
def members(mask,i,T):
 out=[];sub=0
 while True:
  if inF(i,T,sub):out.append(sub)
  sub=(sub-mask)&mask
  if sub==0:return out
def finals(s,sw,x8,x9):
 m=sw.m;bc=sw.bc;S0v,S1v,s0v,s1v=sw.S0,sw.S1,sw.s0,sw.s1
 if not hasattr(sw,"kp"):sw.kp=(bc(DL[8]),bc(DL[9]),[bc(K[t])for t in range(NR)])
 kb8,kb9,kb=sw.kp
 xw=[bc(v)for v in s.xw[:24]]+[0]*(NR-24);yw=[bc(v)for v in s.yw[:24]]+[0]*(NR-24)
 xw[8]=x8;xw[9]=x9;yw[8]=(x8+kb8)&m;yw[9]=(x9+kb9)&m
 a,b,c,d=[bc(s.xa[i])for i in(27,26,25,24)];e,f,g,h=[bc(s.xe[i])for i in(27,26,25,24)]
 A,B,C,D=[bc(s.ya[i])for i in(27,26,25,24)];E,F,G,H=[bc(s.ye[i])for i in(27,26,25,24)]
 for t in range(24,NR):
  xw[t]=(s1v(xw[t-2])+xw[t-7]+s0v(xw[t-15])+xw[t-16])&m
  yw[t]=(s1v(yw[t-2])+yw[t-7]+s0v(yw[t-15])+yw[t-16])&m
  k=kb[t]
  t1=h+S1v(e)+(g^(e&(f^g)))+k+xw[t];t2=S0v(a)+((a&(b|c))|(b&c))
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&m,c,b,a,(t1+t2)&m
  t1=H+S1v(E)+(G^(E&(F^G)))+k+yw[t];t2=S0v(A)+((A&(B|C))|(B&C))
  H,G,F,E,D,C,B,A=G,F,E,(D+t1)&m,C,B,A,(t1+t2)&m
 return sw.zero((a^A)|(b^B)|(c^C)|(d^D)|(e^E)|(f^F)|(g^G)|(h^H))
def verify(s,w8,w9):
 xw=s.xw[:];xw[8]=w8;xw[9]=w9
 for t in range(23,15,-1):xw[t-16]=(xw[t]-s1(xw[t-2])-xw[t-7]-s0(xw[t-15]))&M
 w=xw[:16];A={r:s.xa[r+4]for r in range(12,16)};E={r:s.xe[r+4]for r in range(12,16)}
 for i in range(15,-1,-1):
  A[i-4]=(E[i]-A[i]+S0(A[i-1])+MJ(A[i-1],A[i-2],A[i-3]))&M
  E[i-4]=(E[i]-A[i-4]-S1(E[i-1])-CH(E[i-1],E[i-2],E[i-3])-K[i]-w[i])&M
 cv=[A[-1],A[-2],A[-3],A[-4],E[-1],E[-2],E[-3],E[-4]]
 return compress(cv,w)==compress(cv,[(a+b)&M for a,b in zip(w,DL)]),(A[0]&1)*2+(w[1]&1)
def known_answer():
 s=start();Ex=trace(CV,MX,NR)[1]
 for t in range(18,24):
  setrow(s,t,Ex[t+4])
  if not rowok(s,t):return 0
 return int(finals(s,Sw(1),MX[8],MX[9])==[0]and verify(s,MX[8],MX[9])[0])
LF=2048
import zlib,base64,hashlib
N=NR;AX,EX,_=trace(CV,MX,N);AY,EY,_=trace(CV,MY,N);DA=[(AX[t+4]^AY[t+4],EX[t+4]^EY[t+4])for t in range(N)]
z=zlib.decompress(base64.b85decode(b'c-rGX|AaB)16x>w{v&A?XI`#<a~M{cFgQ0bF>PaLy~V0{hoR^XldJ=O>k-D-Kg_FL7=5NNv@<ZjJH*Jnh2g&ggAM~jK?5@j14A1F!=VNSJ_ZIZ7-@8XK^02MFOOl`@`LBmfdp|E4$})_Wg?8;Z{X%|ab__5n!zIIAXn7K^ecc}D1m8u3nL!```s2M@eIa~2N;qa7)~{?K4W0iV_=MDV31~D5OIK#i4Pb&6(A%48Y?<!'));G=[int.from_bytes(z[i:i+3],'big')*4 for i in range(0,len(z),3)]
def kw(c,a):
 A=[c[3],c[2],c[1],c[0],*a,*AX[8:12]];E=c[7:3:-1]+[0]*8+EX[12:16];W=MX[:]
 for i in range(12):
  if i<8:t=A[i+4]-S0(A[i+3])-MJ(A[i+3],A[i+2],A[i+1])&M;E[i+4]=A[i]+t&M
  else:t=E[i+4]-A[i]&M
  W[i]=t-E[i]-S1(E[i+3])-CH(E[i+3],E[i+2],E[i+1])-K[i]&M
 return W
def fd(c,w):
 x=trace(c,w,N);y=trace(c,[p+q&M for p,q in zip(w,DL)],N)
 for t in range(N):
  if(x[0][t+4]^y[0][t+4],x[1][t+4]^y[1][t+4])!=DA[t]:return t
 return N
Q=[];_cp=compress
def compress(c,w):Q.append((c,w));return _cp(c,w)
X_=''
def main(q):
 e=q.get('experiment_id','');tr=q['trials'];assert sum(G)==103620408 and known_answer()==1
 R=random.Random;P,ks,l2=smc(R(tr[0]['seed']));g=R(tr[0]['seed']+'g');C=[];X=[];gs=[]
 for _ in range(4):
  u=g.randrange(103620408);i=0
  while u>=G[i]:u-=G[i];i+=1
  c=L.K4_Q[i][1];o=L._K4C();F,V=L._k4fe([L._k4class(a)for a in c],o);D=[(c[l],*L._k4dp(F,V,l,o))for l in range(len(c))]
  tot=sum(d[1]for d in D);assert tot==G[i];C+=[c];X+=[(tot,D)];gs+=[i]
 p8=members(MASK8,8,T8);p9=members(MASK9,9,T9);w=Sw(LF);n8=w.bc(~MASK8);n9=w.bc(~MASK9)
 pk=lambda v:int.from_bytes(struct.pack('<%dQ'%LF,*v),'little');h=f=m=0;dv={};cl={};cc=[0]*4;W3=[];H=[]
 for j in range(1,7):
  r=R(tr[j]['seed'])
  for b in range(80):
   s=cp(P[((j-1)*80+b)%NP]);k=r.randrange(4);tot,D=X[k];a2,a3=L._k4dr(D,r.randrange(tot));v=kw([0]*8,(0,0,a2,a3))
   s.xw[10],s.xw[11]=v[10],v[11];s.yw[10],s.yw[11]=v[10]+DL[10]&M,v[11]+DL[11]&M
   x8=pk(r.choices(p8,k=LF))|(w.rnd(r)&n8);x9=pk(r.choices(p9,k=LF))|(w.rnd(r)&n9)
   for l in finals(s,w,x8,x9):
    Q.clear();v=verify(s,w.get(x8,l),w.get(x9,l));assert v[0];cc[v[1]]+=1;c,mw=Q[0];W3+=[mw[3]];A=trace(c,mw,N)[0][4:8]
    assert A[2:]==[a2,a3]and kw(c,A)==mw and fd(c,mw)==N;h+=1;H+=[(c,A)];cl[s.xw[18]]=cl.get(s.xw[18],0)+1
    for b3 in C[k]:
     if b3!=a3 and L.h4ok(a2,b3):
      m+=1;u=kw(c,(*A[:2],a2,b3))
      if inF(8,T8,u[8]):f+=1;d=fd(c,u);assert d>17;dv[d]=dv.get(d,0)+1
 t=sum(n for d,n in dv.items()if d>19);assert t==0
 o=dict(log2_carrier=round(l2,6),ks=ks,groups=gs,hits=h,mates=m,mates_f8=f,first_deviation_row={str(d):n for d,n in sorted(dv.items())},through19=t,carrier_w18_clusters=len(cl),cluster_sum_sq=sum(n*n for n in cl.values()),cluster_sizes=sorted(cl.values()),cls=cc,w3=W3)
 o['digest']=hashlib.sha256(json.dumps(o,sort_keys=True).encode()).hexdigest()[:16]
 if X_:k=int(e[9:])-1;assert o['digest'][:12]==X_[12*k:12*k+12]
 Z=[0]*4;T=sum(t for t,_ in X)
 for i,(c,A)in enumerate(H):
  for a in 0,1:
   r=R(tr[0]['seed']+'xc%d'%i+'AU'[a]);u=[r.getrandbits(32)for _ in c]if a else c
   for _ in range(32):
    z=r.randrange(T);j=0
    while z>=X[j][0]:z-=X[j][0];j+=1
    b2,b3=L._k4dr(X[j][1],z)
    while 1:
     W9=r.choice(p9)|r.getrandbits(32)&~MASK9;a1=kw(c,(0,0,b2,b3))[9]-W9&M
     W8=r.choice(p8)|r.getrandbits(32)&~MASK8;k8=kw(c,(0,a1,b2,b3))[8];w=kw(u,(k8-(W8&~1|k8&1)&M,a1,b2,b3))
     if w[1]&1:break
    d=L._xd(w);Z[a]+=d>0;Z[a+2]+=d>1
 assert Z[2]<=17
 v={x:y for x,y in o.items()if type(y)in(int,float)};v['digest48']=int(o['digest'][:12],16);v['xc_n']=32*h;v['xa18'],v['xu18'],v['xa20'],v['xu20']=Z
 print(json.dumps({'schema_version':1,'trials':[{'trial':j,'message_a_hex':None,'message_b_hex':None,**({'observations':v}if j<1 else{})}for j in range(len(tr))]}))
main(Q_)
'''
if __name__=="__main__":
 main()
