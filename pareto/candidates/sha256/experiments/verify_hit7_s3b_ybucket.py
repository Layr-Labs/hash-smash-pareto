#!/usr/bin/env python3
import json,sys
R=range
M,F0,BZ,BB,YT,NV=0xFFFFFFFF,0x06FA8983,0x11002400,6,30,25
YB,GS,MSK=F0>>6,((1,27),(0,27),(0,29),(1,10),(1,24)),0x70F
RD,ST=(2,3,2,2,2),(0x80,0x1000,0x20000,0x800000,0x70000000)
def f48():
 co,dr,out=[0]*5,[1]*5,[]
 while 1:
  v=F0
  for c,s in zip(co,ST):v=(v+c*s)&M
  out.append(v);p=4
  while p>=0:
   n=co[p]+dr[p]
   if 0<=n<RD[p]:co[p]=n;break
   dr[p]=-dr[p];p-=1
  if p<0:return out
def s3b():
 sr=[(1<<((b+7)&31))|(1<<((b+18)&31))|((1<<(b+3))if b+3<32 else 0)for b in R(32)]
 iq=[(sr[b],0)for b in R(32)if(BZ>>b)&1]+[(sr[2]^sr[30],0),(sr[0]^sr[11],0),(sr[3]^sr[20],1)]+[(sr[b]^(1<<b),0)for b in R(BB)]
 gt,gm=[],{}
 def ma(a,b):
  if not a[0]:return b if a[1]else(0,0)
  if not b[0]:return a if b[1]else(0,0)
  if a[0]==b[0]:return a if a[1]==b[1]else(0,0)
  if b<a:a,b=b,a
  g=gm.get((a,b))
  if g is None:g=len(gt);gt.append((a,b));gm[(a,b)]=g
  return(1<<(NV+g),0)
 def mo(a,b):r=ma((a[0],a[1]^1),(b[0],b[1]^1));return(r[0],r[1]^1)
 def mm(u,c,y):
  if not u[0]:return mo(c,y)if u[1]else ma(c,y)
  if not c[0]:return mo(u,y)if c[1]else ma(u,y)
  if not y[0]:return mo(u,c)if y[1]else ma(u,c)
  t=ma((y[0]^u[0],y[1]^u[1]),(y[0]^c[0],y[1]^c[1]));return(y[0]^t[0],y[1]^t[1])
 def add(st,m,r=(0,0),rc=0):
  bm,br=st[0],st[1]
  while m:
   h=m.bit_length()-1
   if bm[h]:m^=bm[h];r=(r[0]^br[h][0],r[1]^br[h][1])
   else:bm[h]=m;br[h]=r;return 1
  if rc and(r[0]or r[1]):st[5].append(r)
  return 0
 def ev(st,m):
  bm,br=st[0],st[1];rm=rc=0
  while m:
   h=m.bit_length()-1
   if bm[h]:m^=bm[h];rm^=br[h][0];rc^=br[h][1]
   else:return None
  return(rm,rc)
 def pr(st):
  ch=1
  while ch:
   ch=0;ck,cu,cv=st[2],st[3],st[4]
   for b in R(BB,YT+1):
    if not((ck>>b)&1):continue
    yb=(1<<(b-BB),0)
    if not((cu>>b)&1):
     cu|=1<<b
     if add(st,sr[b]^(1<<b),(yb[0]^cv[b][0],yb[1]^cv[b][1]),1):ch=1
    if b<YT and not((ck>>(b+1))&1):
     if(BZ>>b)&1:cv[b+1]=mo(yb,cv[b]);ck|=1<<(b+1);ch=1
     elif(uv:=ev(st,1<<b))is not None:cv[b+1]=mm(uv,cv[b],yb);ck|=1<<(b+1);ch=1
     elif(uv:=ev(st,sr[b]))is not None:cv[b+1]=mm((uv[0]^yb[0]^cv[b][0],uv[1]^yb[1]^cv[b][1]),cv[b],yb);ck|=1<<(b+1);ch=1
   for b in R(BB+1,YT+1):
    if not((ck>>b)&1)and(l:=ev(st,sr[b]^(1<<b)))is not None:cv[b]=(l[0]^(1<<(b-BB)),l[1]);ck|=1<<b;cu|=1<<b;ch=1
   st[2],st[3]=ck,cu
 bs=[[0]*32,[(0,0)]*32,1<<BB,0,[(0,0)]*32,[]]
 for m,r in iq:add(bs,m,(0,r),0)
 pr(bs);bc=[]
 for bm in R(32):
  st=[bs[0][:],bs[1][:],bs[2],bs[3],bs[4][:],bs[5][:]]
  for d,(ty,bt)in enumerate(GS):
   v=(bm>>d)&1
   if ty:st[2]|=1<<bt;st[4][bt]=(0,v)
   else:add(st,1<<bt,(0,v),1)
   pr(st)
  for b in R(BB,YT):
   yb=(1<<(b-BB),0);p=mo(yb,st[4][b])if((BZ>>b)&1)else mm(ev(st,1<<b),st[4][b],yb)
   df=(p[0]^st[4][b+1][0],p[1]^st[4][b+1][1])
   if df[0]or df[1]:st[5].append(df)
  assert len(st[5])==11;bc.append(st[5])
 act=0
 for ci in R(11):
  if(MSK>>ci)&1:
   for bm in R(32):act|=bc[bm][ci][0]>>NV
 for gi in R(len(gt)-1,-1,-1):
  if(act>>gi)&1:act|=(gt[gi][0][0]>>NV)|(gt[gi][1][0]>>NV)
 ag=[gi for gi in R(len(gt))if(act>>gi)&1]
 xr={lf[0]for gi in ag for lf in gt[gi]if lf[0].bit_count()>=2}|{bc[bm][ci][0]for bm in R(32)for ci in R(11)if((MSK>>ci)&1)and bc[bm][ci][0].bit_count()>=2}
 na,nx,no=len(ag),len(xr),32*(MSK.bit_count()-1)+31;assert(na,nx,no)==(403,792,223)
 mb=lambda m:tuple(i for i in R(m.bit_length())if(m>>i)&1)
 g2s={gi:NV+i for i,gi in enumerate(ag)};rm=lambda m:tuple(b if b<NV else g2s[b-NV]for b in mb(m))
 return na,nx,no,[(rm(gt[gi][0][0]),gt[gi][0][1],rm(gt[gi][1][0]),gt[gi][1][1])for gi in ag],[[(rm(bc[bm][ci][0]),bc[bm][ci][1])for ci in R(11)if(MSK>>ci)&1]for bm in R(32)]
def g24n(yh,st):return(yh-(0xE0000 if(st&2)==0 else 0x20000)if(st&1)==0 else yh-(0x1000 if(st&4)==0 else 0xFF000)if(st&2)==0 else yh-(0xFFFC0 if(st&8)else 0x40)if(st&4)==0 else yh-2)&0xFFFFF
def g24r(yh,st):return(yh+(0x20000 if(st&2)==0 else 0xE0000)if(st&1)==0 else yh+(0xFF000 if(st&4)==0 else 0x1000)if(st&2)==0 else yh+(0xFFFC0 if(st&8)else 0x40)if(st&4)==0 else yh+2)&0xFFFFF
def main():
 req=json.load(sys.stdin);fs=f48();na,nx,no,cg,cb=s3b();lv=[]
 for yl in R(32):
  l=0
  for br in cb:
   vl={i:(yl>>i)&1 for i in R(5)}
   for gi,(ba,ca,bb,c2)in enumerate(cg):
    va=ca if all(j in vl for j in ba)else None
    if va is not None:
     for j in ba:va^=vl[j]
    vb=c2 if all(j in vl for j in bb)else None
    if vb is not None:
     for j in bb:vb^=vl[j]
    if va==0 or vb==0:vl[NV+gi]=0
    elif va==1 and vb is not None:vl[NV+gi]=vb
    elif vb==1 and va is not None:vl[NV+gi]=va
   kl=0
   for mk,rh in br:
    if all(j in vl for j in mk):
     v=rh
     for j in mk:v^=vl[j]
     if v:kl=1;break
   if not kl:l+=1
  lv.append(l)
 k3_live=[set()for _ in R(8)]
 for yl in R(32):
  bk=(yl&1)|(((yl>>3)&1)<<1)|(((yl>>4)&1)<<2)
  k3_live[bk].add(lv[yl])
 k3_ok=all(s=={24}for s in k3_live)
 assert set(lv)=={24}and k3_ok and len(fs)==48 and len({x&0x7FFFFFFF for x in fs})==48
 c1=sum(1 for x in fs if(x&0x7FF)==0x183);c2=sum(1 for x in fs if(x&0x7FF)==0x203);assert c1==c2==24
 y0=YB&31;assert all((x&63)==3 for x in fs)and{(x>>6)&31 for x in fs if(x&0x7FF)==0x183}=={y0}and{(x>>6)&31 for x in fs if(x&0x7FF)==0x203}=={(y0+2)&31}
 assert all(fs[24+i]==((fs[23-i]+0x80)&M)for i in R(24))
 bh=0
 for b in R(32):
  xv=(((YB+((0x12345<<5)|b))<<6)|3)&M;yh=(((xv>>6)-YB)&0x1FFFFFF)>>5;vs=[]
  for st in R(24):
   vs.append(((yh<<5)|b)&0x1FFFFFF)
   if st<23:yh=g24n(yh,st)
   elif b<2:yh=(yh-1)&0xFFFFF;bh+=1
  b2=(b-2)&31
  for st in R(24):
   vs.append(((yh<<5)|b2)&0x1FFFFFF)
   if st<23:yh=g24r(yh,st)
  assert vs==[((xv-f)>>6)&0x1FFFFFF for f in fs]and len(set(vs))==48
 for st in R(23):assert g24n(0,st)==((-((fs[st+1]-fs[st])>>11))&0xFFFFF)and g24r(0,st)==(((fs[23-st]-fs[22-st])>>11)&0xFFFFF)
 for tr in req["trials"]:
  sd=int(tr["seed"][:8],16);b=sd&31;xv=(((YB+((sd<<5)|b))<<6)|3)&M;yh=(((xv>>6)-YB)&0x1FFFFFF)>>5;vs=[]
  for st in R(24):
   vs.append(((yh<<5)|b)&0x1FFFFFF)
   if st<23:yh=g24n(yh,st)
   elif b<2:yh=(yh-1)&0xFFFFF
  b2=(b-2)&31
  for st in R(24):
   vs.append(((yh<<5)|b2)&0x1FFFFFF)
   if st<23:yh=g24r(yh,st)
  assert vs==[((xv-f)>>6)&0x1FFFFFF for f in fs]
 obs0={"s3b_and":na,"s3b_xor_rows":nx,"s3b_or":no,"s3b_total_ops":na+nx+no,"s3b_msk":MSK,"f48_cosets":48,"f48_lo183":c1,"f48_lo203":c2,"y0_y4_invariant_all48":True,"k3_appA_buckets":8,"k3_live24_ok":k3_ok,"k5_buckets":32,"k5_live_min":min(lv),"k5_live_max":max(lv),"gray24_buckets_ok":32,"borrow_b_lt_2_hits":bh}
 assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values())
 json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
