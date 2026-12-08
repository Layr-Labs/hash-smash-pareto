"""100% schedule-consistent 7-carrier disjoint union SMC reference (Tier-1 & Tier-2)."""
import bisect,hashlib,json,math,random,struct,sys
M32=0xFFFFFFFF
K39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
CV_351=[0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e]
MP_351=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,T8,T9=0xbca1c321,0x087ff000,0x03010000
LIVE_8=(
 ("436e34d868c9e238ce4434c7fb11c4513cab272ad8279dd57742a4dba42b76e3e1223318cff61ada30047aadf086a59f25847dfbadff19a005543bd30ba9871c","a960a096023e846a058d915b82dfa86e278afaa69458d4c0989bfe1025c881d58733af340aa4010d4ec7444dd6a8b6c0e81e9d82aa6e62c3437687784890b65c"),
 ("41549b0ab921d092ba3d3dc8659b71332de6bb13eb949ae4582e71bb01d4520d3027dd254227832785fdc1e68dbd99a863fad808add295cb9a27e6d9f675a307","a95e805628bebc1530749b4d212f57b183859dee110796d97f92474fca04d22829a91c02ffbb6d8240763eca76ac76c0e81e9d82aa6e62c3437687784890b65c"),
 ("04534e33076af83a54dd6d6bf18000450cfff74769566e38bfab5b2516bcbfd2cd35868c7d141b96a417a7fba6a235394354799c5f94d8c227314efc0e02e06c","a95edf5e7024c7949df1440f256910254d0cc173237a6778df6f289f51809629916931e568fd21db56473c18d6ac74c0e81e9d82aa6e62c3437687784890b65c"),
 ("2ff0ad6b1ffe83c5e142c57948739e211b1bdb54293532bd92fd221fd8475712cb21db41bdd5de19c3db14b962bc2b5f81845a2c432f36ca4ae1e1e452c3a0de","a95e3f1642da037f9f84884a7ef016f066c91f3500884a248726535dbe32e5b9901f3cb509fe6ab83c3aedaa16e8b4c0e81e9d82aa6e62c3437687784890b65c"),
)
REL18=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0))
Q="="*30;E18_0="0=======0=====100==000=0=======0";E18_1="0=======0=====110==000=0=======0"
E19="============u=============n=====";E20="======uu=======u"+Q[:16];U="=u"+Q;Z0="=0"+Q
CARRIER_SPECS=(("C00",U,E18_0,E19,E20,U,Z0,1),("C01","un"+Q,E18_0,E19,E20,U,Z0,0),("C02",U,E18_0,E19,E20,"nn"+Q,Z0,1),("C03",U,E18_0,E19,E20,"un"+Q,"=="+Q,1),("C04",U,E18_0,E19,"=====unu=======u"+Q[:16],U,Z0,1),("C05","nn"+Q,E18_0,E19,E20,U,Z0,0),("C06",U,E18_1,E19,"======uu======un"+Q[:16],U,Z0,1))
PRIMARY_4=(0,2,3,6)
def S0(x):return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def S1(x):return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def s0(x):return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def s1(x):return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
S1L=[S1(i) for i in range(65536)];S1H=[S1(i<<16) for i in range(65536)]
S0L=[S0(i) for i in range(65536)];S0H=[S0(i<<16) for i in range(65536)]
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)]
 aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for col in range(32):
  p=next(r for r in range(col,32) if (aug[r]>>col)&1);aug[col],aug[p]=aug[p],aug[col]
  for r in range(32):
   if r!=col and ((aug[r]>>col)&1):aug[r]^=aug[col]
 return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
 x=0
 while y:lsb=y&-y;x^=INV_COLS[lsb.bit_length()-1];y^=lsb
 return x
def projA_21a_8b(a):return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def parse_cell(p):
 fm=fv=xv=0
 for i,c in enumerate(p):
  bit=1<<(31-i)
  if c in "01un":fm|=bit
  if c in "1u":fv|=bit
  if c in "un":xv|=bit
 return (fm,fv,xv,fm.bit_count())
def make_carrier(sp):
 eq=parse_cell("="*32);ca={r:eq for r in range(18,24)};ce={r:eq for r in range(18,24)}
 ca[18]=parse_cell(sp[1]);ce[18]=parse_cell(sp[2]);ce[19]=parse_cell(sp[3]);ce[20]=parse_cell(sp[4]);ce[22]=parse_cell(sp[5]);ce[23]=parse_cell(sp[6])
 return (ca,ce,sp[7])
def check_disjoint_7():
 dom={"=": {(0,0),(1,1)},"0": {(0,0)},"1": {(1,1)},"u": {(1,0)},"n": {(0,1)}}
 return sum(1 for i in range(7) for j in range(i+1,7) if any(dom[CARRIER_SPECS[i][r][p]].isdisjoint(dom[CARRIER_SPECS[j][r][p]]) for r in range(1,7) for p in range(32)))
def exact_add_mask(cell,d):
 fm,fv,xv,_=cell;c=(d^xv)&M32
 if c&1:return None
 cn=c>>1
 if (((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 forced_m=(d^c)&0x7fffffff;forced_v=forced_m&cn
 if (fm&forced_m&(fv^forced_v))!=0:return None
 tm=fm|forced_m;return (tm,(fv&fm)|forced_v,tm.bit_count())
def compress39(cv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M32;t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(x+y)&M32 for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def trace_pair(cv,mx):
 my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
 def tr(m):
  w=list(m)+[0]*8
  for i in range(16,24):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
  a,e=[0]*28,[0]*28
  for i in range(4):a[3-i],e[3-i]=cv[i],cv[4+i]
  for r in range(24):
   t1=(a[r]+e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K39[r]+w[r])&M32
   e[r+4]=t1;a[r+4]=(t1-a[r]+S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32
  return (a,e,w)
 return (tr(mx),tr(my))
def sched_diff(tx,ty,row):
 wx,wy=tx[2],ty[2]
 return (s1(wy[row-2])-s1(wx[row-2])+wy[row-7]-wx[row-7]+s0(wy[row-15])-s0(wx[row-15])+DELTA[row-16])&M32
def rterms(tx,ty,row):
 ax,ex,_=tx;ay,ey,_=ty;r=row+4
 rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M32
 ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M32
 cx=(-ax[r-4]+S0(ax[r-1])+maj(ax[r-1],ax[r-2],ax[r-3]))&M32
 cy=(-ay[r-4]+S0(ay[r-1])+maj(ay[r-1],ay[r-2],ay[r-3]))&M32
 dw=sched_diff(tx,ty,row);de=(ry-rx+dw)&M32;da=(de+cy-cx)&M32
 return (cx,(rx+K39[row])&M32,de,da,dw,cy)
def rel18_ok(ax,ex):
 for k1,r1,b1,k2,r2,b2,exp in REL18:
  v1=ax[r1+4] if k1==0 else ex[r1+4];v2=ax[r2+4] if k2==0 else ex[r2+4]
  if (((v1>>b1)^(v2>>b2))&1)!=exp:return False
 return True
def verify_full_39_collision(tx,mx,my):
 ax,ex,_=tx;a=[0]*16;e=[0]*16
 for r in range(4,8):a[r+4]=ax[r+4]
 for r in range(6,10):e[r+4]=ex[r+4]
 e[9]=(ex[13]-ax[9]-S1(ex[12])-ch(ex[12],ex[11],ex[10])-K39[9]-mx[9])&M32
 e[8]=(ex[12]-ax[8]-S1(ex[11])-ch(ex[11],ex[10],e[9])-K39[8]-mx[8])&M32
 for r in range(7,-1,-1):
  t2=(S0(a[r+3])+maj(a[r+3],a[r+2],a[r+1]))&M32;t1=(a[r+4]-t2)&M32;a[r]=(e[r+4]-t1)&M32
  e[r]=(t1-S1(e[r+3])-ch(e[r+3],e[r+2],e[r+1])-K39[r]-mx[r])&M32
 cvc=[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]]
 return compress39(cvc,mx)==compress39(cvc,my)
STAGE_DRAWS_7=((384,1536,1536,64,128),(1024,8192,6144,64,128),(384,1536,1536,64,512),(384,1536,1536,64,512),(384,2048,10240,64,128),(2048,8192,6144,64,128),(384,2048,5120,64,128))
def run_smc_exact_sched(carrier,base_pair,live_w9,modes,seed_bytes,ci=0,n_part=64,fwd_n=16):
 ca,ce,use_rel18=carrier;sd=STAGE_DRAWS_7[ci];rng=random.Random(seed_bytes);rb=rng.randbytes;grb=rng.getrandbits;unpack=struct.unpack
 s1l,s1h,s0l,s0h,m=S1L,S1H,S0L,S0H,M32
 part=[base_pair]*n_part;log_c=0.0;st_ok=0;mp=999999
 for idx,row in enumerate(range(18,23)):
  draws=sd[idx];ce_r=ce[row];ca_r=ca[row];n_afm,n_afv,n_axv,_=ca[row+1];n_efm,n_efv,n_exv,_=ce[row+1]
  assert n_afm==0 and n_axv==0;e_eq=(n_efm==0 and n_exv==0);ivd=(~n_exv)&0x7fffffff;efm=n_efm&n_exv&0x7fffffff;efv=n_efv&efm
  pool=[];weights=[];tot_w=0.0;r=row+4;fmt=f"<{draws}I";nbytes=4*draws;r18f=row==18 and use_rel18
  for tx,ty in part:
   cx,rxk,de,da,dw,cy=rterms(tx,ty,row)
   if dw!=0:continue
   em=exact_add_mask(ce_r,de);am=exact_add_mask(ca_r,da)
   if em is None or am is None or sched_diff(tx,ty,row+1)!=0 or (row<22 and sched_diff(tx,ty,row+2)!=0):continue
   tm,tv,fb=em;atm,atv,_=am;it=(~tm)&m;w_p=2.0**(-fb);ax,ex,wx=tx;ay,ey,wy=ty
   bn=(ay[r-3]+ey[r-3]-ax[r-3]-ex[r-3])&m
   ex1,ex2=ex[r-1],ex[r-2];ey1,ey2=ey[r-1],ey[r-2];e2=ex1^ex2;f2=ey1^ey2
   ax1,ax2=ax[r-1],ax[r-2];ay1,ay2=ay[r-1],ay[r-2];dm=(ax[r-3]-ay[r-3])&m
   y2=ay1&ay2;x2=ax1&ax2;ayo=ay1|ay2;axo=ax1|ax2;rvals=unpack(fmt,rb(nbytes));hits=[];ha=hits.append
   if de==0 and ex1==ey1 and ex2==ey2:
    if exact_add_mask(ce[row+1],bn) is None:continue
    bd=(bn+dm)&m
    for rv in rvals:
     xe=(rv&it)|tv;xa=(xe+cx)&m
     if (xa&atm)!=atv:continue
     ya=(xe+cy)&m
     if (bd+(s0l[ya&0xffff]^s0h[ya>>16])+(y2|(ya&ayo))-(s0l[xa&0xffff]^s0h[xa>>16])-(x2|(xa&axo)))&m:continue
     ha((xe,xe,xa,ya))
   elif e_eq:
    for rv in rvals:
     xe=(rv&it)|tv
     if atm:
      xa=(xe+cx)&m
      if (xa&atm)!=atv:continue
     ye=(xe+de)&m
     if (bn+(s1l[ye&0xffff]^s1h[ye>>16])+(ey2^(ye&f2))-(s1l[xe&0xffff]^s1h[xe>>16])-(ex2^(xe&e2)))&m:continue
     if not atm:xa=(xe+cx)&m
     ya=(ye+cy)&m
     if (dm+(s0l[ya&0xffff]^s0h[ya>>16])+(y2|(ya&ayo))-(s0l[xa&0xffff]^s0h[xa>>16])-(x2|(xa&axo)))&m:continue
     ha((xe,ye,xa,ya))
   elif not atm:
    for rv in rvals:
     xe=(rv&it)|tv;ye=(xe+de)&m
     nde=(bn+(s1l[ye&0xffff]^s1h[ye>>16])+(ey2^(ye&f2))-(s1l[xe&0xffff]^s1h[xe>>16])-(ex2^(xe&e2)))&m
     cc=nde^n_exv
     if (cc&1) or (ivd&(nde^(cc>>1))) or (efm&(efv^(cc>>1))):continue
     xa=(xe+cx)&m;ya=(ye+cy)&m
     if (nde+dm+(s0l[ya&0xffff]^s0h[ya>>16])+(y2|(ya&ayo))-(s0l[xa&0xffff]^s0h[xa>>16])-(x2|(xa&axo)))&m:continue
     ha((xe,ye,xa,ya))
   else:
    for rv in rvals:
     xe=(rv&it)|tv;xa=(xe+cx)&m
     if (xa&atm)!=atv:continue
     ye=(xe+de)&m
     nde=(bn+(s1l[ye&0xffff]^s1h[ye>>16])+(ey2^(ye&f2))-(s1l[xe&0xffff]^s1h[xe>>16])-(ex2^(xe&e2)))&m
     cc=nde^n_exv
     if (cc&1) or (ivd&(nde^(cc>>1))) or (efm&(efv^(cc>>1))):continue
     ya=(ye+cy)&m
     if (nde+dm+(s0l[ya&0xffff]^s0h[ya>>16])+(y2|(ya&ayo))-(s0l[xa&0xffff]^s0h[xa>>16])-(x2|(xa&axo)))&m:continue
     ha((xe,ye,xa,ya))
   for xe,ye,xa,ya in hits:
    axn,exn,wxn=ax[:],ex[:],wx[:];ayn,eyn,wyn=ay[:],ey[:],wy[:]
    exn[r],axn[r]=xe,xa;wr=(xe-rxk)&m;wxn[row]=wr;eyn[r],ayn[r],wyn[row]=ye,ya,wr
    if r18f and not rel18_ok(axn,exn):continue
    pool.append(((axn,exn,wxn),(ayn,eyn,wyn)));tot_w+=w_p;weights.append(tot_w)
  cnt=len(pool)
  if cnt==0:return (st_ok,0,-999.0,0,0,0)
  st_ok+=1
  if cnt<mp:mp=cnt
  log_c+=math.log2(tot_w/(n_part*draws))
  u0=rng.random();stp=tot_w/n_part
  part=[pool[min(cnt-1,bisect.bisect_left(weights,(u0+k)*stp))] for k in range(n_part)]
 sc_ok=1;fp=[]
 for tx,ty in part:
  wx,wy=tx[2][:],ty[2][:]
  wx[3]=s0_inv((wx[18]-s1(wx[16])-wx[11]-wx[2])&M32);wx[4]=s0_inv((wx[19]-s1(wx[17])-wx[12]-wx[3])&M32)
  wx[5]=s0_inv((wx[20]-s1(wx[18])-wx[13]-wx[4])&M32);wx[6]=s0_inv((wx[21]-s1(wx[19])-wx[14]-wx[5])&M32)
  wx[7]=s0_inv((wx[22]-s1(wx[20])-wx[15]-wx[6])&M32)
  for k in range(3,8):wy[k]=wx[k]
  cx2,cy2=wx[:16],wy[:16]
  for rr in range(16,23):
   cx2.append((s1(cx2[rr-2])+cx2[rr-7]+s0(cx2[rr-15])+cx2[rr-16])&M32)
   cy2.append((s1(cy2[rr-2])+cy2[rr-7]+s0(cy2[rr-15])+cy2[rr-16])&M32)
   if cx2[rr]!=wx[rr] or cy2[rr]!=wy[rr]:sc_ok=0
  fp.append(((tx[0],tx[1],wx),(ty[0],ty[1],wy)))
 afm23,afv23,axv23,_=ca[23];efm23,efv23,exv23,_=ce[23];r23=vf=0
 def step(st,w,k):
  a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+ch(e,f,g)+k+w)&M32;t2=(S0(a)+maj(a,b,c))&M32
  return (t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g
 for mode in modes:
  for _ in range(fwd_n):
   tx,ty=fp[grb(32)%n_part];mx=tx[2][:16]
   while True:
    w8=grb(32)
    if ((s0((w8+DELTA[8])&M32)-s0(w8))&M32)==T8:mx[8]=w8;break
   if mode!=3:
    if mode==1:mx[9]=live_w9
    elif mode==2:
     while True:
      B=projB_21a_8b(grb(32))
      if ((B-s0_inv(B))&0x1f)==0:mx[9]=(projA_21a_8b(grb(32))-B)&M32;break
    else:
     while True:
      w9=grb(32)
      if ((s0((w9+DELTA[9])&M32)-s0(w9))&M32)==T9:mx[9]=w9;break
    mx[0]=(G16-s1(mx[14])-mx[9]-s0(mx[1]))&M32
   my=[(mx[i]+DELTA[i])&M32 for i in range(16)];wx,wy=mx[:],my[:]
   for rr in range(16,39):
    wx.append((s1(wx[rr-2])+wx[rr-7]+s0(wx[rr-15])+wx[rr-16])&M32)
    wy.append((s1(wy[rr-2])+wy[rr-7]+s0(wy[rr-15])+wy[rr-16])&M32)
   ax,ex,_=tx;ay,ey,_=ty
   sx=step((ax[26],ax[25],ax[24],ax[23],ex[26],ex[25],ex[24],ex[23]),wx[23],K39[23])
   sy=step((ay[26],ay[25],ay[24],ay[23],ey[26],ey[25],ey[24],ey[23]),wy[23],K39[23])
   if wx[23]!=wy[23] or (sx[0]&afm23)!=afv23 or (sx[0]^sy[0])!=axv23 or (sx[4]&efm23)!=efv23 or (sx[4]^sy[4])!=exv23:continue
   r23+=1
   for rr in range(24,39):sx=step(sx,wx[rr],K39[rr]);sy=step(sy,wy[rr],K39[rr])
   if sx==sy and not verify_full_39_collision(tx,mx,my):vf+=1
 return (st_ok,sc_ok,round(log_c,3),mp,r23,vf)
def main():
 req=json.loads(sys.stdin.read());carriers=[make_carrier(sp) for sp in CARRIER_SPECS];disj21=int(check_disjoint_7()==21)
 bases=[]
 for b0h,mxh in LIVE_8:
  cv=compress39(IV,list(struct.unpack(">16I",bytes.fromhex(b0h))));mx=list(struct.unpack(">16I",bytes.fromhex(mxh)))
  bp=trace_pair(cv,mx);tx,ty=bp
  bases.append((bp,mx[9],int(all(tx[2][r]==ty[2][r] for r in range(18,24))),int(((s0((mx[9]+DELTA[9])&M32)-s0(mx[9]))&M32)==T9),rterms(tx,ty,18)))
 bp351=trace_pair(CV_351,MP_351);out=[]
 for item in req["trials"]:
  tid=item["trial"];sb=bytes.fromhex(item["seed"])
  if tid<3:
   if tid==0:use_bp,use_w9,modes,cidxs=bases[0][0],bases[0][1],(1,2,0),(0,1,2,3,4,5,6)
   elif tid==1:use_bp,use_w9,modes,cidxs=bases[2][0],bases[2][1],(1,2,0),PRIMARY_4
   else:use_bp,use_w9,modes,cidxs=bp351,MP_351[9],(3,),PRIMARY_4
   p_u=0.0;c_ok=0;sc_all=1;vf_tot=0;r23_tot=0;c0_log=-999.0;mp_min=999999;ret_tot=0
   for ci in cidxs:
    for att in range(4):
     st_ok,sc_ok,lc,mp,r23p,vf=run_smc_exact_sched(carriers[ci],use_bp,use_w9,modes,sb+f"c7-{ci}-{att}".encode(),ci=ci,n_part=64,fwd_n=16)
     if st_ok==5:ret_tot+=att;break
    if st_ok==5:c_ok+=1;p_u+=2.0**lc
    if ci==0:c0_log=lc
    if sc_ok==0 or st_ok<5:sc_all=0
    if mp<mp_min:mp_min=mp
    r23_tot+=r23p;vf_tot+=vf
   u_log=round(math.log2(p_u),3) if p_u>0 else -999.0
   obs={"carriers_disjoint_21":disj21,"carriers_expected":len(cidxs),"carriers_completed":c_ok,"all_carriers_ok":int(c_ok==len(cidxs)),"sched_exact_ok":sc_all,"union_log2_p18_22_x100":int(round(u_log*100)),"c0_log2_p18_22_x100":int(round(c0_log*100)),"min_pool":mp_min,"row23_exact_pass":r23_tot,"retries_used":ret_tot,"verif_fail":vf_tot}
  else:
   bp,_,dw_ok,f9_ok,rt18=bases[tid%len(bases)];cx,_,de,da,_,_=rt18
   words=struct.unpack(">64I",hashlib.shake_256(sb+b"r39-v3-smc").digest(256));c0c=c0r=unc=0
   for xe in words:
    if ((xe+de)&M32)!=xe:continue
    xa=(xe+cx)&M32;dx=xa^((xa+da)&M32)
    if dx==0x40000000 and ((xa>>30)&1)==1:
     c0c+=1;at,et=bp[0][0][:],bp[0][1][:];at[22],et[22]=xa,xe
     if rel18_ok(at,et):c0r+=1
    elif dx==0xc0000000 and ((xa>>30)&3)==2:unc+=1
   obs={"dw18_23_zero":dw_ok,"f9_live_ok":f9_ok,"row18_c0_cell_of_64":c0c,"row18_c0_rel18_of_64":c0r,"row18_un_cell_of_64":unc}
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
