import hashlib,json,sys
from collections import defaultdict
from decimal import Decimal,localcontext

M=0xFFFFFFFF;PREC=80;OUTW=Decimal(10)**-25
D16=(0,0,0,0,0,0,0,0,0x80000000,0xEF002000,0x80000000,0xEBFBCAA8,0xFFDFB000,0,0,0)
CLAIMED_TAIL_LB='-73.276010'
M1A_PASS,M1A_TOT=32768,4294967296
M1B_M,M1B_N19,M1B_N20,M1B_CAP=8192,524288,65536,384
M1B_MEAN,M1B_VAR='25.178711','146.051076'
M2_HITS,M2_TRIALS=18765,1099512119296
ST17L_E8S2=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
ST17R_E8S2=[0xc23b42b3,0xc7400365,0x36d3a159,0xb0524249,0xa538c25f,0x64adaa95,0x0d879805,0xab3e0ba9]
K39=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
_SUF='148c4400f2a6d7e0e425557cc9a01073a7212fdc'
SFS_WITNESSES=[('e43944155d7222c14988c1ad5196c493f87e995448f1b5f86e0c5663b47987ee','2fb6e54226ee38c9f5105efe66c9a9bbda0ea8d9a13c4017e684b404ae4f96c34ddc4d0aff5515e67212734f'+_SUF,'4ecd96dd64119d2f3772121e3846f0732620c9b4cca62e018b3cedd2243c5500'),('d2055d07f48edc2a773dfd0fda8ef5288372b32fba8823cf383b95a09959ce99','a7a6d2d4bbde498620968b4c1ec4f55bc54c57037b1e4c305fb6259974c4aea665cd18d117999fd39399045e'+_SUF,'5545f23ba6884a7a6699c05aacdb1bf7a7558df8eb25168caf7b7806e37a20f2'),('79008abad8e78b8d487c96be2284345f3af5779f6b059b6605062a80dc73ccb5','1431ea92dd4787a0021f6be21110ab8df4cf9a9cd6fdba3de91d793fa4f496210974dcac77821abf91f16772'+_SUF,'ee0e09a9b6f4e3f9b657cb35a3732b7637f8d49a754bc5385ae9e3225f493596')]
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M
def _step1(st,r,w):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+ch(e,f,g)+K39[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv);A,E=[],[]
 for r in range(39): st=_step1(st,r,w[r]);A.append(st[0]);E.append(st[4])
 return A,E,w,"".join(f"{(cv[i]+st[i])&M:08x}" for i in range(8))
PI_D=Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def ln_fact_b(m):
 dm=Decimal(m);base=dm*dm.ln()-dm+(Decimal(2)*PI_D*dm).ln()/2
 return base+Decimal(1)/(12*dm+1),base+Decimal(1)/(12*dm)
def binom_tail_upper(n,k,dp):
 with localcontext() as ctx:
  ctx.prec=PREC;dq=1-dp;tk=(ln_fact_b(n)[1]-ln_fact_b(k)[0]-ln_fact_b(n-k)[0]+dp.ln()*k+dq.ln()*(n-k)).exp()*(1+OUTW)
  pq=dp/dq;term=tot=Decimal(1);j=k;eps=Decimal(10)**-22
  for _ in range(200000):
   term*=Decimal(n-j)/Decimal(j+1)*pq;tot+=term;j+=1;rn=Decimal(n-j)/Decimal(j+1)*pq if j<n else Decimal(0)
   if rn<1 and term<eps*tot: return tk*(tot+term*rn/(1-rn))*(1+OUTW)
  return Decimal(1)
def exact_r18_2p32_dp(mask,val):
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,_=ST17L_E8S2;a17R,a16R,a15R,_,e17R,e16R,e15R,_=ST17R_E8S2
 c18L=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M
 tc0=(0xFFF00040-(a15R-a15L)-(e15R-e15L))&M;dT1=(0xFFF00040-(a15R-a15L))&M;total=0
 for s9 in (0,1):
  for s18 in (0,1):
   for s29 in (0,1):
    ds0=(512 if s9==0 else -512)+((1<<18) if s18==0 else -(1<<18))+((1<<29) if s29==0 else -(1<<29))
    tm0=(0-dT1-ds0)&M;dp={(0,0,0,0,0,0):1}
    for b in range(32):
     ndp=defaultdict(int);c18b=(c18L>>b)&1;tc=(tc0>>b)&1;tm=(tm0>>b)&1
     e7L,e7R=(e17L>>b)&1,(e17R>>b)&1;e6L,e6R=(e16L>>b)&1,(e16R>>b)&1
     a7L,a7R=(a17L>>b)&1,(a17R>>b)&1;a6L,a6R=(a16L>>b)&1,(a16R>>b)&1
     opts=((val>>b)&1,) if ((mask>>b)&1) else (0,1)
     for (ca,bc,bm,p9,p18,p29),cnt in dp.items():
      for eb in opts:
       dc=(e7R if eb else e6R)-(e7L if eb else e6L)-bc
       if (dc&1)!=tc: continue
       sa=eb+c18b+ca;aL=sa&1;aR=aL^(1 if b==31 else 0)
       dm=((aR&a7R)^(aR&a6R)^(a7R&a6R))-((aL&a7L)^(aL&a6L)^(a7L&a6L))-bm
       if (dm&1)!=tm: continue
       ndp[(sa>>1,int(dc<0),int(dm<0),p9^(aL if b in(11,22,31)else 0),p18^(aL if b in(20,31,8)else 0),p29^(aL if b in(31,10,19)else 0))]+=cnt
     dp=ndp
    total+=sum(cnt for (_,_,_,p9,p18,p29),cnt in dp.items() if p9==s9 and p18==s18 and p29==s29)
 return total
def trial0():
 dp_tot=exact_r18_2p32_dp(0,0);dp_old9=exact_r18_2p32_dp(0x01053A03,0x00040000);dp_s18=exact_r18_2p32_dp(0x01153A43,0x00140040)
 dp_ok=int(dp_tot==131072 and dp_old9==131072 and dp_s18==32768 and dp_s18==M1A_PASS);ver=0
 for cvh,mLh,ex in SFS_WITNESSES:
  cv=[int(cvh[8*i:8*i+8],16)for i in range(8)];mL=[int(mLh[8*i:8*i+8],16)for i in range(16)];mR=[(mL[i]+D16[i])&M for i in range(16)]
  AL,EL,WL,hL=run39(cv,mL);AR,ER,WR,hR=run39(cv,mR);dw=[(WR[i]-WL[i])&M for i in range(39)]
  ver+=int(mL!=mR and hL==hR==ex and AL[38]==AR[38] and EL[38]==ER[38] and dw[8]==0x80000000 and dw[9]==0xEF002000 and dw[10]==0x80000000 and dw[11]==0xEBFBCAA8 and dw[12]==0xFFDFB000 and dw[24]==0x06020000 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)) and ((AR[17]-AL[17])&M)==0 and ((ER[18]-EL[18])&M)==0 and ((AR[18]-AL[18])&M)==0x80000000)
 with localcontext() as ctx:
  ctx.prec=PREC;ln2=Decimal(2).ln();l1a=(Decimal(M1A_PASS)/M1A_TOT).ln()/ln2
  def eb1b(a):
   L=(Decimal(2)/Decimal(a)).ln()
   return ((Decimal(M1B_MEAN)-(Decimal(2)*Decimal(M1B_VAR)*L/M1B_M).sqrt()-(Decimal(7)*M1B_CAP*L)/(Decimal(3)*(M1B_M-1)))/(M1B_N19*M1B_N20)).ln()/ln2
  l1b_1w,l1b_m16=eb1b("0.005"),eb1b("0.0003125")
  cp_ok=int(binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.831484")*ln2).exp())<=Decimal("0.005") and binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.840446")*ln2).exp())<=Decimal("0.0003125"))
  tail_ok=int(cp_ok and l1a+l1b_1w+Decimal("-25.831484")>=Decimal("-73.242864") and l1a+l1b_m16+Decimal("-25.840446")>=Decimal(CLAIMED_TAIL_LB))
 def _chk(w18,w19):
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,w19),_step1(s18R,19,w19);s20L,s20R=_step1(s19L,20,0),_step1(s19R,20,0)
  return (((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0,((s20R[4]-s20L[4])&M)==0xF9FE0000 and ((s20R[0]-s20L[0])&M)==0,(s18L[4]&0x01053A03)==0x00040000,(s18L[4]&0x01153A43)==0x00140040)
 ce_ok=int(_chk(0x03710FF0,0x37BC9C3B)==(True,True,True,False) and _chk(0x03110FCC,0x6B4B1614)==(True,True,True,True))
 return {"sfs_39r_verified":ver,"dp_r18_exact_ok":dp_ok,"dp_s18_count":dp_s18,"cp_m2_fwer_ok":cp_ok,"tail_fwer_lcb_ok":tail_ok,"lean_s18_ce_honest_ok":ce_ok,"all_trial0_ok":int(ver==3 and dp_ok and tail_ok and ce_ok)}
def tn(sd):
 raw=hashlib.shake_256(bytes.fromhex(sd)).digest(272)
 e20L,e19L,e18=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big"),int.from_bytes(raw[8:12],"big")
 if (e20L&0x01FE0000)==0: e20L|=1<<17
 e20R=(e20L+0xF9FE0000)&M;xe20=e20L^e20R;e19R=(e19L+0xFFF00040)&M
 old_fn=0;ck=1;den=0;np=0
 for i in range(64):
  w18=int.from_bytes(raw[16+4*i:20+4*i],"big")
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18);s19L,s19R=_step1(s18L,19,0),_step1(s18R,19,0)
  e,a=s18L[4],s18L[0]
  if ((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0:
   den+=1
   if not(((e&0x01053A03)==0x00040000)and((a&0x0A020000)==0x02020000)): old_fn+=1
   if (e&0x01153A43)==0x00140040: np+=1
   if ((e>>17)&1)or((e>>25)&1): ck=0
 return {"lo17_zero_ok":int((xe20&0x1FFFF)==0),"xe20_bit25_one":int(((xe20>>25)&1)==1),"de17_forced_odd":int((-((S1(e20R)-S1(e20L))+(ch(e20R,e19R,e18)-ch(e20L,e19L,e18))))&1),"old9bit_fn_cnt":old_fn,"s18_cliffs_ok":ck,"r18_pass_denom":den,"s18_emask_pass":np}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
