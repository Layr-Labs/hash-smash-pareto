import hashlib as H,json as J,struct as S,sys
M32=0xFFFFFFFF;B31=0x80000000
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K42=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
DW17,DW16,DW15,DW14,DW13,DW12=0x11002000,0xf9fe0000,0x80cc4280,0x1f380f62,0xffdfd000,0x0bfbb998
DW6,T7=0x7eabbe80,0x0087ff00;WFS=(0x675e8284,0xc4fd16cb,0xebedb9ae,0xfe4e8283)
DW7_PS=(0x04000000,0xfc000000);W7_WS=(0x0a3e94da,0x0deefe99)
W14T=(0x90437318,0xff97810,0x8f437c18,0x10f97710,0x10427770,0x8ff87c78,0xf427870,0x90f87378)
W15,W16,W17,W18=0x404440b0,0xcc770e99,0x888c82c3,0xd2221ae6
B21_16=(0x00200011,2,4,8,32,0x00800040,128,0x20100100,512,0x80004400,2048,0x00011000,0x10002000,0x8000,0x40000,0x80000,0x100000,0x400000,0x01000000,0x04000000,0x40000000)
B13_15=(1,2,4,8,64,0x2a000400,0x00801000,8192,0x10000,0x20000,0x200000,0x88000000,0x10000000)
B5_14=(0x00020801,0x40060204,0x80,0x00860000,0x00440000)
IMG13=(0xffdfd000,0xffe05000);DS0_13=tuple(((-im-DW13)&M32)for im in IMG13)
def _ctz(v):
 c=0
 while not(v&1):v>>=1;c+=1
 return c
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M32;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M32
d0a=lambda w,d:(s0((w+d)&M32)-s0(w))&M32;d1a=lambda w,d:(s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def ex42(m):
 W=list(m)
 for t in range(16,42):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 return W
def c42(cv,m):
 W=ex42(m);s=cv
 for r in range(42):s=stp(s,W[r],K42[r])
 return tuple((cv[i]+s[i])&M32 for i in range(8))
def static_kat():
 r16=len({_ctz(v)for v in B21_16});r15=len({_ctz(v)for v in B13_15});r14=len({_ctz(v)for v in B5_14})
 f15_rk=int(r16==21);s16_ok=1;dw11_set=set();W16P=W16^B21_16[15]
 for cm in range(1024):
  cw=W16
  for bi,bv in enumerate((0x00200011,0x00800040,0x80004400,0x01000000,0x04000000,0x8000,0x80000,0x100000,0x11000,4)):
   if(cm>>bi)&1:cw^=bv
  d11=(B31-d1a(cw,DW16))&M32;dw11_set.add(d11)
  if((d0a(cw,DW16)+DW15)&M32)!=0 or((d1a(cw,DW16)+d11)&M32)!=B31:s16_ok=0
  for bv in(2,8,32,128,0x20100100,512,2048,0x10002000,0x40000,0x400000,0x40000000):
   w2=cw^bv
   if((d0a(w2,DW16)+DW15)&M32)!=0 or((d1a(w2,DW16)+d11)&M32)!=B31:s16_ok=0
 s15=[W15]
 for bv in B13_15:s15+=[x^bv for x in s15]
 f14_ok=int(len(set(s15))==8192 and all(((d0a(w,DW15)+DW14)&M32)==0 and(d1a(w,DW15)&15)==0 for w in s15))
 b0b3_ok=1
 for bi in range(4):
  b1,b0=bi>>1,bi&1;db=(b1<<21)|(b0<<25);d15=(DW15-db)&M32;d6=(DW6+db)&M32;w15b=W15|(b1<<20)|(b0<<24);w16b=W16P^(b1<<23)^(b1<<26)^(b0<<31)
  b0b3_ok&=int(((d0a(w15b,d15)+DW14)&M32)==0 and((d0a(WFS[bi],d6)+DW14)&M32)==0 and((d15+T7+d6)&M32)==0 and((d0a(w16b,DW16)+d15)&M32)==0 and(((w16b>>19)^(w16b>>10))&1)==0 and(((w16b>>16)^(w16b>>23)^(w16b>>24)^(w16b>>26))&1)==0)
 ims=set(IMG13);f13_ok=f13_2r=f13_ds=1
 for fi in range(8):
  wx=(0x22800000 if fi&4 else 0)^(0x80000800 if fi&2 else 0)^(0xa4000000 if fi&1 else 0)
  d14=(-d0a(W15^wx,DW15))&M32;s14=[W14T[fi]]
  for bv in B5_14:s14+=[x^bv for x in s14]
  f13_ok&=int(len(set(s14))==32 and all(((-(d0a(w,d14)+DW13))&M32)in ims for w in s14))
  f13_2r&=int(sum(1 for w in s14 if((-(d0a(w,d14)+DW13))&M32)==IMG13[0])==16 and sum(1 for w in s14 if((-(d0a(w,d14)+DW13))&M32)==IMG13[1])==16)
  f13_ds&=int(sum(1 for w in s14 if d0a(w,d14)==DS0_13[0])==16 and sum(1 for w in s14 if d0a(w,d14)==DS0_13[1])==16)
 w7_ok=int(all(d0a(w,d)==T7 for w,d in zip(W7_WS,DW7_PS)))
 w18_ok=int(((d0a(W18,B31)+DW17)&M32)==0 and((d1a(W18,B31)+DW13)&M32)==0 and((d0a(W17,DW17)+DW16)&M32)==0 and((d1a(W17,DW17)+DW12)&M32)==0 and len(dw11_set)==64)
 pr_ok=int((((W16P>>19)^(W16P>>10))&1)==0 and(((W16P>>16)^(W16P>>23)^(W16P>>24)^(W16P>>26))&1)==0)
 return{"f15_b21_ok":int(f15_rk and s16_ok),"f15_dw11_classes":len(dw11_set),"f14_8192_z_ok":f14_ok,"b0b3_cube_ok":b0b3_ok,"t8_f13_32_ok":f13_ok,"f13_2rhs_16_16":f13_2r,"f13_ds0_16_16":f13_ds,"dim_joint":r16+r15+r14+3,"b19_b26_ok":pr_ok,"w6_w7_2p_ok":int(b0b3_ok and w7_ok),"w18_w17_s1_ok":w18_ok,"all_kat_ok":int(f15_rk and s16_ok and f14_ok and b0b3_ok and f13_ok and f13_2r and f13_ds and w7_ok and w18_ok and pr_ok)}
def main():
 req=J.loads(sys.stdin.read());sk=static_kat();out=[]
 for it in req.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"])
  blk=list(S.unpack(">16I",H.sha256((sd+":0").encode()).digest()+H.sha256((sd+":1").encode()).digest()));s15=IV
  for r in range(15):s15=stp(s15,blk[r],K42[r])
  W=ex42(blk);sh=s15
  for r in range(15,42):sh=stp(sh,W[r],K42[r])
  obs={"hoist42_ok":int(tuple((IV[j]+sh[j])&M32 for j in range(8))==c42(IV,blk))}
  if i==0:obs.update(sk)
  out.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
