import hashlib,json,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
W16B=struct.unpack(">8I",bytes.fromhex("91582821917828219158a8219178a821d1782821d1582821d178a821d158a821"))
DW15=(0x09FE0000,0xF9FE0000)
DW11=(0x0BFBC668,0x0BFBB668,0xEBFBC6A8,0xEBFBB6A8)
DW16,DW17=0xEEFFE000,0x80000000
PM=struct.unpack(">6I",bytes.fromhex("fb1fdbd56215824056fab79c600582004001820040018000"))
PV=struct.unpack(">6I",bytes.fromhex("ba144b400201004000400204200582000001820000010000"))
POP8=bytes(bin(i).count("1")for i in range(256))
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def _s0i():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and((a[r]>>c)&1):a[r]^=ac;b[r]^=bc
 return tuple(b)
S0I=_s0i()
def s0_inv(y):
 x=0
 while y:
  lb=y&-y;x^=S0I[lb.bit_length()-1];y^=lb
 return x
def _ex(w):
 f0=s0;f1=s1
 for i in range(16,41):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def _cr(cv,w,lo,hi,wk=0):
 a,b,c,d,e,f,g,h=cv;Kw=PWK if wk else K
 for i in range(lo,hi):
  t1=(h+S1(e)+ch(e,f,g)+Kw[i]+(0 if wk else w[i]))&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return a,b,c,d,e,f,g,h
def c41(cv,blk):
 w=list(blk)+[0]*25;_ex(w);a,b,c,d,e,f,g,h=_cr(cv,w,0,41)
 return((cv[0]+a)&M,(cv[1]+b)&M,(cv[2]+c)&M,(cv[3]+d)&M,(cv[4]+e)&M,(cv[5]+f)&M,(cv[6]+g)&M,(cv[7]+h)&M)
_PW=[0x80000000]+[0]*14+[1024]+[0]*25;_ex(_PW);PWK=tuple((K[i]+_PW[i])&M for i in range(41))
def _p1(cv1,w,s15,w15):
 w[15]=w15;_ex(w);a,b,c,d,e,f,g,h=_cr(s15,w,15,41)
 cv2=((cv1[0]+a)&M,(cv1[1]+b)&M,(cv1[2]+c)&M,(cv1[3]+d)&M,(cv1[4]+e)&M,(cv1[5]+f)&M,(cv1[6]+g)&M,(cv1[7]+h)&M)
 return(cv2[7]+_cr(cv2,None,0,41,True)[7])&1
def _fk():
 b0=[(0x11111111*(i+1))&M for i in range(16)];b1=[(0x01020304+i)&M for i in range(16)]
 cv1=c41(IV,b0);cv2=c41(cv1,b1);td=tuple((cv2[i]+x)&M for i,x in enumerate(_cr(cv2,None,0,41,True)))
 ws=b1+[0]*25;s15=_cr(cv1,ws,0,15)
 return 1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and _p1(cv1,ws,s15,b1[15])==(td[7]&1))else 0
def _bt():
 nx_t=[];e0_t=[];e1_t=[]
 for m6 in range(64):
  c1b=m6&1;rhb=(m6>>1)&1;e1c=(m6>>2)&1;e1e=(m6>>3)&1;e2c=(m6>>4)&1;e2e=(m6>>5)&1
  nx_s=[];e0_s=[];e1_s=[]
  for s in range(16):
   k1=s&1;k2=(s>>1)&1;ceq=(s>>2)-2;nm=0;a0=-1;a1=-1
   for wb in(0,1):
    t1=c1b-wb-k1;nk1=1 if t1<0 else 0;b1=t1&1
    t2=c1b-wb-k2;nk2=1 if t2<0 else 0;b2=t2&1
    df=(e2c^(e2e&b2))-(e1c^(e1e&b1))-rhb+ceq
    if(df&1)==0:
     nc=df>>1
     if-2<=nc<=1:
      ns=nk1|(nk2<<1)|((nc+2)<<2);nm|=1<<ns
      if wb==0:a0=ns
      else:a1=ns
   nx_s.append(nm);e0_s.append(a0);e1_s.append(a1)
  nx_t.append(tuple(nx_s));e0_t.append(tuple(e0_s));e1_t.append(tuple(e1_s))
 return tuple(nx_t),tuple(e0_t),tuple(e1_t)
TR_NX,TR_E0,TR_E1=_bt()
SH=tuple(1<<i for i in range(32))
def _par(x):
 x^=x>>16;x^=x>>8;return POP8[x&255]&1
def w7_enum(er,el,e4,ce,rh,dw,tgt,cap=256):
 ec1,ee1,ec2,ee2=el&e4,(~el)&M,er&e4,(~er)&M
 ms=[0]*32;fwd=[0]*33;fwd[0]=256;tr=TR_NX;t0=TR_E0;t1=TR_E1;ht=SH
 for b in range(32):
  m6=((ce>>b)&1)|(((rh>>b)&1)<<1)|(((ec1>>b)&1)<<2)|(((ee1>>b)&1)<<3)|(((ec2>>b)&1)<<4)|(((ee2>>b)&1)<<5)
  ms[b]=m6;row=tr[m6];nx=0;cm=fwd[b]
  while cm:
   lb=cm&-cm;nx|=row[lb.bit_length()-1];cm^=lb
  if not nx:return[]
  fwd[b+1]=nx
 rev=[0]*33;rev[32]=fwd[32]
 for b in range(31,-1,-1):
  r=0;cm=fwd[b];rn=rev[b+1];row=tr[ms[b]]
  while cm:
   lb=cm&-cm;s=lb.bit_length()-1
   if row[s]&rn:r|=lb
   cm^=lb
  rev[b]=r
 if not(rev[0]&256):return[]
 dpm=dp_v=0
 for b in range(32):
  mb=ms[b];e0r=t0[mb];e1r=t1[mb];rn=rev[b+1];cm=rev[b];ok0=ok1=0
  while cm:
   lb=cm&-cm;si=lb.bit_length()-1;cm^=lb
   e0=e0r[si];e1=e1r[si]
   if e0>=0 and(rn&ht[e0]):ok0=1
   if e1>=0 and(rn&ht[e1]):ok1=1
  if ok0 and not ok1:dpm|=ht[b]
  elif ok1 and not ok0:dpm|=ht[b];dp_v|=ht[b]
 z=(tgt&-tgt).bit_length()-1 if tgt else 32
 cs=[0]*64;ws=[0]*64;ds=[0]*64;sp=1
 spl=[]
 while sp:
  sp-=1;b=cs[sp];cw=ws[sp];d=ds[sp]
  if b==32:
   sd=s0(d);cx=sd^tgt
   if(cx&1)==0 and(((~sd)&(cx^(cx>>1)))&0x7FFFFFFF)==0:
    spl.append((cw,sd,cx))
   continue
  dwb=(dw>>b)&1;bm=ht[b]
  if b==0:o0=0;no=1
  else:
   pc=(cw>>(b-1))&1;pd=(dw>>(b-1))&1
   if pc==pd:o0=pc;no=1
   elif dpm&ht[b-1]:o0=(dp_v>>(b-1))&1;no=1
   else:o0=0;no=2
  if b>=18 and(b-18)<z:
   k=b-18;cb=((d>>(k+7))^(d>>(k+3))^dwb)&1
   if no==1 and cb!=o0:continue
   o0=cb;no=1
  nb=b+1
  if no==2:
   cs[sp]=nb;ws[sp]=cw|bm;ds[sp]=d|(bm if 1^dwb else 0);sp+=1
   cs[sp]=nb;ws[sp]=cw;ds[sp]=d|(bm if dwb else 0);sp+=1
  else:
   cs[sp]=nb;ws[sp]=cw|(bm if o0 else 0);ds[sp]=d|(bm if(o0^dwb)else 0);sp+=1
 out=[];seen=set();sa=[0]*64;wa=[0]*64;xa=[0]*64
 pm=[0]*32;pr=[0]*32;pl=[0]*32;pb=[None]*32
 for cw,sd,cx in spl:
  if len(out)>=cap:break
  cmask=(cw^dw)&0x7FFFFFFF;cval=(cw>>1)&cmask
  if((dp_v^cval)&(dpm&cmask))!=0:continue
  fm=dpm|cmask;fv=dp_v|cval;sm=sd&0x7FFFFFFF;sv=(cx>>1)&sm
  for j in range(32):pm[j]=0;pr[j]=0
  ok_lin=1;tmp=sm
  while tmp:
   lb=tmp&-tmp;k=lb.bit_length()-1;tmp^=lb
   rm=ht[(k+7)&31]|ht[(k+18)&31]|(ht[k+3]if k<29 else 0)
   rhs=((sv>>k)&1)^_par(rm&fm&fv);rm&=~fm
   while rm:
    hi=rm.bit_length()-1
    if pm[hi]:rm^=pm[hi];rhs^=pr[hi]
    else:pm[hi]=rm;pr[hi]=rhs;break
   if rm==0 and rhs==1:ok_lin=0;break
  if not ok_lin:continue
  fmc=fm;fvc=fv;np_=0
  for j in range(32):pb[j]=None
  for hi in range(32):
   mv=pm[hi]
   if not mv:continue
   rv=pr[hi]
   for q in range(np_):
    qk=pl[q]
    if mv&ht[qk]:mv^=pm[qk];rv^=pr[qk]
   pm[hi]=mv;pr[hi]=rv;pl[np_]=hi;np_+=1
   if(mv&(mv-1))==0:
    fmc|=mv
    if rv:fvc|=mv
   else:
    if pb[hi]is None:pb[hi]=[(mv,rv)]
    else:pb[hi].append((mv,rv))
  sa[0]=0;wa[0]=0;xa[0]=8;sp=1
  while sp and len(out)<cap:
   sp-=1;b=sa[sp];w=wa[sp];st=xa[sp]
   if b==32:
    if w not in seen and((s0((w+dw)&M)-s0(w))&M)==tgt:
     seen.add(w);out.append(w)
    continue
   mb=ms[b];rn=rev[b+1];bm=ht[b];pchk=pb[b];nb=b+1
   for wb in(((1,)if(fvc&bm)else(0,))if(fmc&bm)else(0,1)):
    ns=t1[mb][st]if wb else t0[mb][st]
    if ns<0 or not(rn&ht[ns]):continue
    nw=w|bm if wb else w;pk=1
    if pchk:
     for p0,p1 in pchk:
      if _par(nw&p0)!=p1:pk=0;break
    if pk:sa[sp]=nb;wa[sp]=nw;xa[sp]=ns;sp+=1
 return out
def k20_ok():
 ft=sum(32-bin(x).count("1")for x in PM)
 e15l=(PM[2]>>15)&1;e15v=(PV[2]>>15)&1;u4o=PM[4]&0xBC000000
 bad=0
 for ti in range(8):
  d15=DW15[ti>>2];d11=DW11[ti&3]
  for m in range(64):
   w=W16B[ti]
   for b in range(6):
    if(m>>b)&1:w^=B6[b]
   if((s0((w+DW16)&M)-s0(w))&M)!=((-d15)&M)or((s1((w+DW16)&M)-s1(w))&M)!=((-d11)&M):bad+=1
 return 1 if(ft==127 and e15l==1 and e15v==0 and u4o==0 and bad==0)else 0
K20OK=k20_ok()
FIPS_KAT=_fk()
def run_trial(seed_hex):
 z=int.from_bytes(hashlib.sha256(seed_hex.encode("utf-8")).digest()[:8],"big")
 def rg():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  t=((t^(t>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return(t^(t>>31))&M
 n_m=miss=tot=0
 for t in range(4):
  d15=DW15[t&1];el5=rg();e4=rg();wp=rg();e3=rg();er5=(el5+(-0x7EB44180))&M
  dw=(s0_inv((s0(wp)+((-d15)&M))&M)-wp)&M;ce=(e3+wp)&M;rh=(ch(er5,e4,e3)-ch(el5,e4,e3))&M
  sols=w7_enum(er5,el5,e4,ce,rh,dw,(-d15)&M,256);tot+=len(sols)
  if len(sols)>1:n_m+=1
  if len(sols)<256 and wp not in sols:miss+=1
 b0=[rg()for _ in range(16)];b1a=[rg()for _ in range(16)];cv1=c41(IV,b0);ws=b1a+[0]*25;s15=_cr(cv1,ws,0,15);o15=b1a[15]
 pa=_p1(cv1,ws,s15,o15);ma=struct.pack(">32I",*(b0+b1a)).hex();mb=None
 for ctr in range(1,16):
  b1a[15]=(o15^ctr)&M
  if _p1(cv1,ws,s15,b1a[15])==pa:mb=struct.pack(">32I",*(b0+b1a)).hex();break
 ok=1 if(K20OK and FIPS_KAT and miss==0 and tot>=4 and mb)else 0
 return(ma if ok else None),(mb if ok else None),{"k20_ok":K20OK,"fips_kat":FIPS_KAT,"w7_multi":n_m,"w7_hits":tot,"w7_miss":miss,"all_ok":ok}
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
