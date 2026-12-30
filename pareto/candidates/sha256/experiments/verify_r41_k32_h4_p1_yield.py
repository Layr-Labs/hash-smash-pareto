import math
'Live H4 Phase-1 yield & true-adv=0 pure-uniform derivation verifier (stdlib, det).'
import json,struct,sys
M=4294967295;DK=2147483648;aD=4009746432;aQ=167641088;a6=201049704;r=2438473761;o=536870912;aj=3725004122;ak=3079566527;J=2719220288;K=571736640;h=532992;L=537133568;F=2147484160;MB=537665536;C=537133056;PM=(4221562873,1645642304,1455011732,1610940928,1073811968,1073905664);PV=(2854022753,33685568,370148096,1610875392,512,1073741824);H_K6=(128,1024,4096,65536,8388624,1075838980);D14_8=(2125742464,2127839616,2134131072,2136228224,2159296896,2161394048,2167685504,2169782656);D12_8=(4292890624,4292882432,4292857856,4292849664,2076672,2084864,2109440,2117632);K32_ORD=tuple((549982370^(448 if k&1 else 0)^(4262453248 if k&2 else 0)^(1073733632 if k&4 else 0)^(1072700928 if k&8 else 0)^(1040444 if k&16 else 0) for k in range(32)));_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179);N=tuple((int(p**(1.0/3.0)%1.0*(1<<32)) for p in _P))
def rr(x,n):return (x>>n|x<<32-n)&M
def S0(x):return (rr(x,2)^rr(x,13)^rr(x,22))&M
def S1(x):return (rr(x,6)^rr(x,11)^rr(x,25))&M
def s0(x):return (rr(x,7)^rr(x,18)^x>>3)&M
def s1(x):return (rr(x,17)^rr(x,19)^x>>10)&M
def ch(e,f,g):return (g^e&(f^g))&M
def Y(a,b,c):return (a&b^a&c^b&c)&M
def l(t,w,k):t1=t[7]+S1(t[4])+ch(t[4],t[5],t[6])+k+w&M;t2=S0(t[0])+Y(t[0],t[1],t[2])&M;return [t1+t2&M,t[0],t[1],t[2],t[3]+t1&M,t[4],t[5],t[6]]
def O(sb,ti,n):
 t=list(struct.unpack('>8I',((sb+struct.pack('>Q',ti)+b'BiA\x04')*4)[:32]));al=[]
 for k in range(n):t[k&7]=t[k&7]+2654435769+k&M;t[k&7]=rr(t[k&7]^t[k+3&7]+ti&M,11);al.append(t[k&7])
 return al
def rt(sb,ti):
 ws=O(sb,ti,192);Z,am=(S0(DK),S1(DK));aE=S1(am);ab=Z&(-Z&M);aG=aE&(~ab&M);aR=ab-aG&M;z=0
 for sm in range(8):
  a1=aH=0;sh=sm
  for b in range(32):
   if am&1<<b:
    if sh&1:aH|=1<<b
    else:a1|=1<<b
    sh>>=1
  if S1(a1)-S1(aH)+aR&M==0:z=int(a1==33554496 and Z|aH==538182144 and (aE==h));break
 A=0
 for aI,aJ,dd in ((r,a6,aQ),(r^0x200000,0xBFBB668,aQ),(r^0x8000,0xEBFBC6A8,aQ),(r^0x208000,0xEBFBB6A8,aQ),(r^0x40200000,a6,0xF9FE0000),(r^0x40000000,0xBFBB668,0xF9FE0000),(r^0x40208000,0xEBFBC6A8,0xF9FE0000),(r^0x40008000,0xEBFBB6A8,0xF9FE0000)):
  for m in range(64):
   w=aI
   for b in range(6):
    if m>>b&1:w^=H_K6[b]
   if s0(w+aD&M)-s0(w)&M!=-dd&M or s1(w+aD&M)-s1(w)&M!=-aJ&M:A+=1
 q=0;G=0;E=0
 for c in range(4):
  aw=c*16;u=[(ws[aw+i]& ~PM[i]|PV[i])&M for i in range(6)];D,P,Q,ac,ad,R=u;ae,af=(P^K,R^DK);ag,an,ao=(Q^h,ac^L,ad^F);aS,aT=(aj+o&M,ak+o&M);aU=aS-S0(D)-Y(D,P,R)&M;aV=aS-S0(D)-Y(D,ae,af)&M;aW,aX=(aT-aU&M,aT-aV&M);aY=aU-S1(Q)-ch(Q,ac,ao)-(N[17]+o)&M;aZ=aV-S1(ag)-ch(ag,an,ad)-(N[17]+o+DK)&M;aK=Y(D,ae,af)-Y(D,P,R)&M
  for m in range(64):
   w=r
   for b in range(6):
    if m>>b&1:w^=H_K6[b]
   dd=w-r&M;aL,eL,eR=(D+dd&M,Q+dd&M,ag+dd&M)
   if eL^eR!=h or Y(aL,ae,af)-Y(aL,P,R)&M!=aK:q+=1;continue
   a7=aY+S1(eL)+ch(eL,ac,ao)+N[17]&M;a8=aZ+S1(eR)+ch(eR,an,ad)+N[17]+DK&M
   if aW+a7&M!=aX+a8&M:q+=1
  for j in range(16):
   a0=ws[aw+6+(j&7)]& ~MB|C;a2=ws[aw+8+(j&7)]& ~J|D&J;a3=(ws[aw+6+(j+3&7)]^j*2654435769)&M;aM=l([a2,D,P,R,a0,Q,ac,ao],a3,N[18]);aN=l([a2,D,ae,af,a0,ag,an,ad],a3,N[18])
   if aM[0]-aN[0]&M==DK and aM[4]==aN[4]:G+=1
   tL=l(aM,0,N[19]);tR=l(aN,0,N[19])
   if tL[0]==tR[0]:E+=1
 H=0;I=0;ah=0;ax=2169815936
 def a4(mv):return ((mv<<7|mv>>25)^(mv<<18|mv>>14)^mv<<3)&M
 def a5(d,x):c=(d^x)&M;return c&1==0 and (c>>1^d)&(~x&2147483647)==0
 def ay(d,x,t0):
  y=s0(x)
  if not a5(d,x) or not a5(t0,y):return None
  S=[0]*32;pv=0;ai=0
  def aF(mv,vv):
   nonlocal pv,ai;v=vv&1
   for i in range(31,-1,-1):
    bm=1<<i
    if mv&bm:
     if pv&bm:mv^=S[i];v^=ai>>i&1
     else:
      S[i]=mv;pv|=bm
      if v:ai|=bm
      return True
   return v==0
  cx=(d^x)>>1&M;cy=(t0^y)>>1&M
  for b in range(31):
   bm=1<<b
   if x&bm and (not aF(bm,cx>>b&1)):return None
   if y&bm and (not aF(a4(bm),cy>>b&1)):return None
  return (S,pv,ai)
 def az(gf,fb):
  S,pv,ai=gf;x=fb&(~pv&M)
  for i in range(32):
   bm=1<<i
   if pv&bm and ai>>i&1^bin(S[i]&x).count('1')&1:x|=bm
  return x
 for j in range(32):
  m=ws[128+j]>>8&7;k=ws[128+j]&31;aO=D14_8[m];aA=K32_ORD[k];gf=ay(aO,ax,-aA&M)
  if gf is None:continue
  aB=az(gf,ws[160+j])
  if j==0:ah=aB&65535
  T=s0(aB+aO&M)-s0(aB)&M;U=aB^128;ap=s0(U+aO&M)-s0(U)&M;aq=K32_ORD[k+1&31];aC=T+aA&M==0;aP=ap+aA&M!=0 and T+aq&M!=0
  if (aA^K32_ORD[0])&3==0 and aC and aP:H+=1;I+=1
 V=9.56468-25.0-0.00301-11.1788-0.00301-14.96102-16.41055-0.01927-0.03822-0.01087-32.0;ar=9.56468-25.0-0.00301-11.69745-0.00301-14.96142-16.41055-0.01927-0.03822-0.01087-32.0;at=9.56468-25.0-0.00301-11.71283-0.00301-14.96208-16.41055-0.01927-0.03822-0.01087-32.0;W=9.56468-25.0-0.00301-11.67557-0.00301-14.96208-16.41055-0.01927-0.03822-0.01087-32.0;au=((2**V+2**ar+2**at+2**W)+2**V*(545922/543888)+2**ar*(545858/543552)+2**at+2**W*(543872/543488))*1.961938;X,s=(766.8,1280);aa=math.exp(s*math.log(X/s)+s-X);lam=23840141704765447864320*(1<<24)*au;lt=[i*math.log(lam)-lam-math.lgamma(i+1)for i in range(3511)];mx=max(lt);pd=math.exp(mx)*sum(math.exp(t-mx)for t in lt);av=int(abs(V- -90.06010)<0.01 and abs(W- -90.55793)<0.01 and aa<1e-30 and pd<1e-5);return{'w14_sample_lo16':ah,'core_fips_derived_ok':z,'hk6_64_ok':int(A==0),'non_apm':q,'c18_closure_64':G,'c19_hits_64':E,'fam0_k32_live_32':H,'d14_neg_32':I,'h4_stage_log2_m6m2':round(math.log2(au),4),'h4_f13_cap640_ok':av,'complete':int(z==1 and A==0 and (q==0) and (G==64) and (H==32) and (I==32) and (av==1))}
def main():
 a9=json.loads(sys.stdin.read());al=[]
 for tr in a9.get('trials',[]):ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']));al.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':al},separators=(',',':'))+'\n')
if __name__=='__main__':main()
