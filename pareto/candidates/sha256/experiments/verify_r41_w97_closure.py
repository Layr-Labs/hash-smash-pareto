import hashlib,json,struct,sys
MASK,M10=0xFFFFFFFF,1023
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
DW14_4=(0x7EABBE80,0x7ECBBE80,0x80ABBE80,0x80CBBE80)
DW5_4=tuple((-x)&MASK for x in DW14_4)
DW16,NEG_DW16,NEG_DW15,SIGN=0xEEFFE000,(-0xEEFFE000)&MASK,0xF6020000,0x80000000
CONST_PIN="8668331940882d53c4d11560c38903e8065911020ed5b0c95f95792f400ae3a3"
W7_KAT,DW7_KAT=0x12345678,0x93E0D349
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&MASK
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&MASK
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&MASK
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&MASK
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def _s0i():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 ok=1
 for i in range(16):
  x=(0x9E3779B9*(i+1))&MASK;y=s0(x);xr=0
  for bit in range(32):
   if(y>>bit)&1:xr^=b[bit]
  if xr!=x:ok=0
 return tuple(b),ok
S0_INV,S0_INV_OK=_s0i()
PIN_OK=1 if hashlib.sha256(b"".join(struct.pack(">I",x)for x in IV+K+(((K[40]+IV[0])&MASK),)+DW14_4+(DW16,NEG_DW15))).hexdigest()==CONST_PIN else 0
def s0_inv(y):
 x=0
 while y:
  lsb=y&-y;x^=S0_INV[lsb.bit_length()-1];y^=lsb
 return x
def _ex(w):
 for i in range(16,41):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&MASK
def _cr(cv,w,lo,hi,wk=0):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&MASK;t2=(S0(a)+maj(a,b,c))&MASK
  h,g,f,e=g,f,e,(d+t1)&MASK;d,c,b,a=c,b,a,(t1+t2)&MASK
 return a,b,c,d,e,f,g,h
def c41(cv,blk):
 w=list(blk)+[0]*25;_ex(w);a,b,c,d,e,f,g,h=_cr(cv,w,0,41)
 return((cv[0]+a)&MASK,(cv[1]+b)&MASK,(cv[2]+c)&MASK,(cv[3]+d)&MASK,(cv[4]+e)&MASK,(cv[5]+f)&MASK,(cv[6]+g)&MASK,(cv[7]+h)&MASK)
_PW=[SIGN]+[0]*14+[1024]+[0]*25;_ex(_PW);PWK=tuple((K[i]+_PW[i])&MASK for i in range(41))
def _p1(cv1,w,s15,w15):
 w[15]=w15;_ex(w);a,b,c,d,e,f,g,h=_cr(s15,w,15,41)
 cv2=((cv1[0]+a)&MASK,(cv1[1]+b)&MASK,(cv1[2]+c)&MASK,(cv1[3]+d)&MASK,(cv1[4]+e)&MASK,(cv1[5]+f)&MASK,(cv1[6]+g)&MASK,(cv1[7]+h)&MASK)
 return(cv2[7]+_cr(cv2,None,0,41,True)[7])&1
def ch_ref(e,f,g):return((e&f)^((~e&MASK)&g))&MASK
def s0_ref(x):return(((x>>7)|((x&0x7F)<<25))^((x>>18)|((x&0x3FFFF)<<14))^(x>>3))&MASK
def _kat():
 tb0=[(0x11111111*(i+1))&MASK for i in range(16)];tb1=[(0x01020304+i)&MASK for i in range(16)]
 cv1=c41(IV,tb0);cv2=c41(cv1,tb1);td=tuple((cv2[i]+x)&MASK for i,x in enumerate(_cr(cv2,None,0,41,True)))
 ws=tb1+[0]*25;s15=_cr(cv1,ws,0,15)
 ok_f=1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and _p1(cv1,ws,s15,tb1[15])==(td[7]&1))else 0
 ok_s=1 if(s0_inv((s0_ref(W7_KAT)+NEG_DW15)&MASK)==((W7_KAT+DW7_KAT)&MASK)and((s0((W7_KAT+DW7_KAT)&MASK)-s0(W7_KAT))&MASK)==NEG_DW15)else 0
 return ok_f,ok_s
FIPS_KAT_OK,W7_KAT_OK=_kat()
S0_L10=tuple(((l>>7)^(l>>3))&M10 for l in range(1024))
def _cnt(e,ep,p,pp,c,d5,dw,dcb,hi,sg,is9):
 cnt=0;ne=e^MASK;nep=ep^MASK;base=dcb-sg-(pp&ep)+(p&e)
 hs=((hi>>7)^(hi>>18)^(hi>>3))&M10;sl=S0_L10;bc=(c-hi)&M10;dl=dw&M10
 dh=(hi+dw)&~M10;hd=((dh>>7)^(dh>>18)^(dh>>3))&M10;dh1=(dh+1024)&~M10;hd1=((dh1>>7)^(dh1>>18)^(dh1>>3))&M10
 hdd=hd^hs;hd1d=hd1^hs
 sp=1024-dl
 for rg,h,of in((range(sp),hd,dl),(range(sp,1024),hd1,-sp)):
  if is9:
   for lo in rg:
    ev=(bc-lo)&1023
    if((base-(nep&((ev+d5)&1023))+(ne&ev)+(h^sl[lo+of])-(hs^sl[lo]))&1023)==0:cnt+=1
  else:
   for lo in rg:
    ev=(bc-lo)&1023
    if((base-(nep&ev)+(ne&ev)+(h^sl[lo+of])-(hs^sl[lo]))&1023)==0:cnt+=1
 return cnt
def run_trial(seed_hex):
 dig=hashlib.sha256(seed_hex.encode("utf-8")).digest();z=int.from_bytes(dig[:8],"big");br=dig[8]&3;dw14,d5=DW14_4[br],DW5_4[br]
 def ru():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  t=((t^(t>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return(t^(t>>31))&MASK
 w9_s=w9_q=w9_g9=w8_s=w8_q=w8_g9=0
 for _ in range(2):
  w14=ru();d9=(DW16-(s1((w14+dw14)&MASK)-s1(w14)))&MASK;e8,e8p,e7,e7p=ru(),ru(),ru(),ru()
  c9,dc8b,hi=ru(),ru(),ru()&~M10;m9=_cnt(e8,e8p,e7,e7p,c9,d5,d9,dc8b,hi,SIGN,1)
  w9_s+=m9;w9_q+=m9*m9
  if m9>=9:w9_g9+=1
  w9r=ru();dw8=(SIGN-(s0((w9r+d9)&MASK)-s0(w9r)))&MASK;e6=ru();e6p=(e6+d5)&MASK;c8,dc7b,hi8=ru(),ru(),ru()&~M10
  m8=_cnt(e7,e7p,e6,e6p,c8,0,dw8,dc7b,hi8,NEG_DW16,0)
  w8_s+=m8;w8_q+=m8*m8
  if m8>=9:w8_g9+=1
 w14=ru();d9=(DW16-(s1((w14+dw14)&MASK)-s1(w14)))&MASK;e8,e8p,e7,e7p=ru(),ru(),ru(),ru()
 c9,w9_0=ru(),ru();e6_0=(c9-w9_0)&MASK;e6p_0=(e6_0+d5)&MASK;dw8_0=(SIGN-(s0((w9_0+d9)&MASK)-s0(w9_0)))&MASK
 dc8b_0=((ch(e8p,e7p,e6p_0)-ch(e8,e7,e6_0))+dw8_0)&MASK;sb9=_cnt(e8,e8p,e7,e7p,c9,d5,d9,dc8b_0,w9_0&~M10,SIGN,1)
 c8,w8_0=ru(),ru();e5_0=(c8-w8_0)&MASK;dw7_0=(NEG_DW16-(s0((w8_0+dw8_0)&MASK)-s0(w8_0)))&MASK
 dc7b_0=((ch(e7p,e6p_0,e5_0)-ch(e7,e6_0,e5_0))+dw7_0)&MASK;sb8=_cnt(e7,e7p,e6_0,e6p_0,c8,0,dw8_0,dc7b_0,w8_0&~M10,NEG_DW16,0)
 w7_0=ru();w7p_0=s0_inv((s0(w7_0)+NEG_DW15)&MASK);dw7=(w7p_0-w7_0)&MASK;e6,e5,c7=ru(),ru(),ru();e6p=(e6+d5)&MASK;e4_0=(c7-w7_0)&MASK
 tgt=(ch(e6p,e5,e4_0)-ch(e6,e5,e4_0))&MASK;tgt_ref=(ch_ref(e6p,e5,e4_0)-ch_ref(e6,e5,e4_0))&MASK;hi7=w7_0&~M10;sb7=hit7=0
 ne6=e6^MASK;ne6p=e6p^MASK;m_ef=(e5&e6p)-(e5&e6)-tgt;hs=((hi7>>7)^(hi7>>18)^(hi7>>3))&M10;sl=S0_L10;dl=dw7&M10;sp=1024-dl
 dh=(hi7+dw7)&~M10;hd=((dh>>7)^(dh>>18)^(dh>>3))&M10;dh1=(dh+1024)&~M10;hd1=((dh1>>7)^(dh1>>18)^(dh1>>3))&M10
 for rg,h,of in((range(sp),hd,dl),(range(sp,1024),hd1,-sp)):
  for lo in rg:
   if(((h^sl[lo+of])-(hs^sl[lo])-NEG_DW15)&1023)==0:
    w7=hi7|lo;e4=(c7-w7)&MASK
    if(((ne6p&e4)-(ne6&e4)+m_ef)&1023)==0:
     sb7+=1
     if w7==w7_0:hit7=1
 w7_ok=1 if(W7_KAT_OK and hit7 and((s0_ref((w7_0+dw7)&MASK)-s0_ref(w7_0))&MASK)==NEG_DW15 and((s0((w7_0+dw7)&MASK)-s0(w7_0))&MASK)==NEG_DW15 and tgt==tgt_ref and ch(e6,e5,e4_0)==ch_ref(e6,e5,e4_0))else 0
 all_ok=1 if(PIN_OK and FIPS_KAT_OK and S0_INV_OK and W7_KAT_OK and w7_ok and sb9>=1 and sb8>=1 and sb7>=1)else 0
 b0=[ru()for _ in range(16)];b1a=[ru()for _ in range(16)];cv1=c41(IV,b0);ws=b1a+[0]*25;s15=_cr(cv1,ws,0,15);o15=b1a[15]
 pa=_p1(cv1,ws,s15,o15);msg_a=struct.pack(">32I",*(b0+b1a)).hex();msg_b=None
 for ctr in range(1,16):
  b1a[15]=(o15^ctr)&MASK
  if _p1(cv1,ws,s15,b1a[15])==pa:msg_b=struct.pack(">32I",*(b0+b1a)).hex();break
 obs={"fips_s0_kat_ok":1 if(FIPS_KAT_OK and S0_INV_OK and W7_KAT_OK)else 0,"w7_32_res_ok":w7_ok,"w9_u_mean":round(w9_s/2.0,4),"w9_u_m2":round(w9_q/2.0,4),"w9_u_ge9":w9_g9,"w9_sb_kept8":round(min(sb9,8)/float(sb9),6),"w9_sb_kept64":round(min(sb9,64)/float(sb9),6),"w8_u_mean":round(w8_s/2.0,4),"w8_u_m2":round(w8_q/2.0,4),"w8_u_ge9":w8_g9,"w8_sb_kept8":round(min(sb8,8)/float(sb8),6),"w8_sb_kept64":round(min(sb8,64)/float(sb8),6),"w7_sb_m10":sb7,"w7_sb_kept4":round(min(sb7,4)/float(sb7),6),"w7_sb_kept128":round(min(sb7,128)/float(sb7),6),"all_ok":all_ok}
 return(msg_a if(msg_b and all_ok)else None),(msg_b if all_ok else None),obs
def main():
 req=json.loads(sys.stdin.read());out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 n=len(out)
 if n>=64 and(sum(t["observations"]["w7_sb_kept128"]for t in out)/n)<0.85:
  for t in out:t["observations"]["all_ok"]=0;t["message_a_hex"]=t["message_b_hex"]=None
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
