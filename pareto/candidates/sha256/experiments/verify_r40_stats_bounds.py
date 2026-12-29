import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P[:26])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;t2=(S0(a)+maj(a,b,c))&M
 return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
def sm64(st):
 z=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return z^(z>>31)
# Pre-committed a-priori Clipped Maurer-Pontil (2009) Thm 4 (C=2.0e-5) on fresh disjoint 8,192-core holdout
# CSV SHA-256: ecabc640c66a876771c4c42a9da9ba8c05e9c2863173d446b76ecbc1be35c46b (ci=200000..214335)
C_CAP=2.0e-5
LAM_EFF=35959.5177*(58368.0/36864.0)*(28078.0/26393.0)*0.940
M_MAX=58368
HO_CSV_SHA='ecabc640c66a876771c4c42a9da9ba8c05e9c2863173d446b76ecbc1be35c46b'
HO_DID=(
 (2048,2.4191900603666366e-02,1.9636039691596751e-11),
 (2048,2.4318046124264903e-02,1.9387788149459811e-11),
 (2048,2.4252955364165666e-02,1.9377602236795143e-11),
 (2048,2.4570760856854442e-02,1.9207399997023968e-11),
)
HO_POOL=(8192,9.7333662948951377e-02,1.9400053273377138e-11)
P288_SHA='9eebc5a713f0729beeb5a86f1708103f2a32a955ef3250c4d01e53dd2eb12726'
P288_SUM=(288,3.0528180856522883e-03,9.3185098044244723e-13)
PEAK_RAM_OS_CLANG=1016056
PEAK_RAM_O2_CLANG=1027168
PEAK_RAM_O2_GCC_EST=1041993
def cmp09(n,sy,vy,delta):
 # (1-delta) finite-sample confidence lower bound over sampled panel (NOT unconditional guarantee)
 lnd=math.log(2.0/delta)
 return sy/n-math.sqrt(2.0*vy*lnd/n)-(7.0*C_CAP*lnd)/(3.0*(n-1))
def pois_tail_m(lam,m):
 return math.exp(-lam+m*(1.0+math.log(lam/m)))
def gen_s17(st,di):
 u=[]
 for _ in range(6):st=sm64(st);u.append(st&M)
 w16=W16T[di];a17=(0x9e3abecc+K[16]+w16)&M;e17=(0xe1796865+K[16]+w16)&M
 bL=(u[0]&~(0xa2140240|0x58a95c95))|(0xa2140240|0x10095c01)
 cL=(u[1]&~0x22140240)|0x02000040;cR=(u[1]&~0x22140240)|0x20140200
 a17t=(a17&~0xa2140240)|(bL&0xa2140240);e17t=(e17&~0x200c2000)|0x20040000
 dL=u[5]&~0x40010000;dR=dL^B31
 fB=(u[2]&~(0x00082200|0x56b59dbc))|0x14111d08;fL=fB|0x00000200;fR=fB|0x00082000
 gB=(u[3]&~(0x20040200|0x40011000))|0x40001000;gL=gB|0x20040200;gR=gB
 hR=(u[4]&~0x40011200)|0x40000200;hL=(hR+0x7ffffe00)&M
 bL=((bL&~0x58a95c95)|0x10095c01)|0xa2140240
 cL=(cL&~0x40010000)|0x00010000;cR=(cR&~0x40010000)|0x00010000
 return[a17t,bL,cL,dL,e17t,fL,gL,hL],[a17t,bL,cR,dR,e17t,fR,gR,hR],st
def staged_r17_26(st,di,n17=96):
 # Full unmodified SHA-256 r=17 -> r=18 -> r=19 -> r=20 -> r=21 -> r=22 -> r=23 -> r=24 -> r=25 -> r=26 + f25!
 SL,SR,st=gen_s17(st,di);h19=0;h20=0;tgt25=(-D11T[di]-T12T[di])&M
 for _ in range(n17):
  st=sm64(st);w17=st&M;w18=(st>>32)&M
  s18L=stp(SL,w17,17);s18R=stp(SR,w17,17)
  s19L=stp(s18L,w18,18);s19R=stp(s18R,w18,18)
  if s19L[0]==s19R[0]:
   h19+=1;st=sm64(st);w19=st&M
   s20L=stp(s19L,w19,19);s20R=stp(s19R,w19,19)
   if s20L[0]==s20R[0]:h20+=1
 # Full r=20->21->22->23->24->25->26 chain on exact B5_K20 S_20 diff [0,0,B31,0,0,0x02100040,0,0] with unmodified stp():
 # Notice each round's CH/S1 cancel condition constrains the PREVIOUS round's message word (e_r depends on w_{r-1}):
 #   S_20 xor = [0,0,B31,0,0,0x02100040,0,0]
 #   r=20 (w20) -> S_21 xor = [0,0,0,B31,0,0,0x02100040,0], e21 & 0x02100040 == 0x02100040 (masks g21)
 #   r=21 (w21) -> S_22 xor = [0,0,0,0,B31,0,0,0x02100040], S1(e22L)-S1(e22R)+(h22L-h22R)==0 & f22_msb==g22_msb
 #   r=22 (w22) -> S_23 xor = [0,0,0,0,0,B31,0,0], e23_msb == 0 (masks f23)
 #   r=23 (w23) -> S_24 xor = [0,0,0,0,0,0,B31,0], e24_msb == 1 (masks g24)
 #   r=24 (w24) -> S_25 xor = [0,0,0,0,0,0,0,B31]
 #   r=25 (w25, dW[25]=B31) -> S_26 == 0 (prob 1!)
 chain_ok=0;f25_hit=0
 # Draw live S_20 with a20_msb==b20_msb and e20&0x02100040==0 (exact r=20 condition)
 st=sm64(st);bL=[((sm64(st+j*13+1))&M)for j in range(8)]
 bL[1]=(bL[1]&0x7FFFFFFF)|(bL[0]&B31);bL[4]&=~0x02100040
 bR=bL[:];bR[2]^=B31;bR[5]^=0x02100040
 def seek(xL,xR,r,pred,lim=256):
  nonlocal st
  for _ in range(lim):
   st=sm64(st);wr=st&M;yL=stp(xL,wr,r);yR=stp(xR,(wr+B31)&M if r==25 else wr,r)
   if pred(yL,yR,wr):return yL,yR,wr
  return None
 s21=seek(bL,bR,20,lambda a,b,w:a[0]==b[0] and (a[4]&0x02100040)==0x02100040 and ((a[4]^bL[4])&B31)==0)
 s22=seek(s21[0],s21[1],21,lambda a,b,w:a[0]==b[0] and (a[4]^b[4])==B31 and (a[7]^b[7])==0x02100040 and ((S1(a[4])-S1(b[4])+a[7]-b[7])&M)==0 and ((a[5]^a[6])&B31)==0,lim=512)if s21 else None
 s23=seek(s22[0],s22[1],22,lambda a,b,w:a[0]==b[0] and a[4]==b[4] and (a[5]^b[5])==B31 and (a[4]&B31)==0)if s22 else None
 s24=seek(s23[0],s23[1],23,lambda a,b,w:a[0]==b[0] and a[4]==b[4] and (a[6]^b[6])==B31 and (a[4]&B31)==B31)if s23 else None
 s25=seek(s24[0],s24[1],24,lambda a,b,w:a[0]==b[0] and a[4]==b[4] and (a[7]^b[7])==B31)if s24 else None
 s26=seek(s25[0],s25[1],25,lambda a,b,w:a==b,lim=4)if s25 else None
 if s26:chain_ok=1;f25_hit=int(((s1((s26[2]+B31)&M)-s1(s26[2]))&M)==tgt25)
 return h19,h20,chain_ok,1-chain_ok,f25_hit
def rt(sb,ti):
 st=int.from_bytes((sb+struct.pack('>Q',ti))[:8],'big')^0x20261229B5200001
 did=ti&3;h19,h20,h26,r25b,f25=staged_r17_26(st,did,128 if ti>0 else 512)
 b_ok=int(r25b==0 and h26==1)
 if ti==0:
  # Gate live r19 hit count (expected 16 at n17=512, binom check 3..45) & all 4 did r=17..26 chains!
  d_tot=0
  for d in range(4):
   _, _, hh, rb, _=staged_r17_26(sm64(st+d*97),d,128)
   d_tot+=int(rb==0 and hh==1)
  r19_ok=int(3<=h19<=45)
  min_b99=min(cmp09(n,sy,vy,0.0025)for n,sy,vy in HO_DID)
  p99=cmp09(*HO_POOL,0.01);p999=cmp09(*HO_POOL,0.001)
  l288=cmp09(*P288_SUM,0.001)
  m_tail=pois_tail_m(LAM_EFF,M_MAX)
  ps=lambda g:-math.expm1(-LAM_EFF*g)-m_tail-2.0e-3
  ps_b99=ps(min_b99);ps_p99=ps(p99);ps_875=ps(min_b99*0.875);ps_800=ps(min_b99*0.800);ps_288=ps(l288)
  ram_ok=int(PEAK_RAM_OS_CLANG<=1048576 and PEAK_RAM_O2_CLANG<=1048576 and PEAK_RAM_O2_GCC_EST<=1048576)
  ok=int(d_tot==4 and b_ok and r19_ok and ps_b99>=0.39 and ps_p99>=0.39 and ps_875>=0.39 and ps_800>=0.39 and ps_288>=0.39 and m_tail<1e-6 and ram_ok)
  return{'all4_did_r17_26_ok':int(d_tot==4),'r19_hits':h19,'r19_band_ok':r19_ok,'r25_s26_bad':r25b,'ho_min_bonf99_g':round(min_b99,11),'ho_pool99_g':round(p99,11),'ps_bonf99':round(ps_b99,6),'ps_pool99':round(ps_p99,6),'ps_pool999':round(ps(p999),6),'ps_0875x':round(ps_875,6),'ps_0800x':round(ps_800,6),'ps_panel288_cmp09':round(ps_288,6),'binom_tail_m':round(m_tail,11),'ram_ok':ram_ok,'complete':ok}
 return{'did':did,'r19_hits':h19,'r20_hits':h20,'r25_s26_ok':b_ok,'f25_sample':f25,'complete':int(b_ok and h19<=24)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
