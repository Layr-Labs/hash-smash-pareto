#!/usr/bin/env python3
import json,sys
E,R,M,F0,BZ,BB,YT,NV=enumerate,range,0xFFFFFFFF,0x06FA8983,0x11002400,6,30,25
YB,GS,MSK=F0>>6,((1,27),(0,27),(0,29),(1,10),(1,24)),0x70F
RD,ST=(2,3,2,2,2),(0x80,0x1000,0x20000,0x800000,0x70000000)
def f8():
 co,dr,o=[0]*5,[1]*5,[]
 while 1:
  o+=[sum(c*s for c,s in zip(co,ST))+F0&M];p=4
  while p>=0:
   n=co[p]+dr[p]
   if 0<=n<RD[p]:co[p]=n;break
   dr[p]=-dr[p];p-=1
  if p<0:return o
def s3b():
 sr=[1<<(b+7&31)|1<<(b+18&31)|(1<<b+3 if b<29 else 0)for b in R(32)];iq=[(sr[b],0)for b in R(32)if BZ>>b&1]+[(sr[2]^sr[30],0),(sr[0]^sr[11],0),(sr[3]^sr[20],1)]+[(sr[b]^1<<b,0)for b in R(BB)];gt,gm=[],{}
 def ma(a,b):
  if not a[0]:return b if a[1]else(0,0)
  if not b[0]:return a if b[1]else(0,0)
  if a[0]==b[0]:return a if a[1]==b[1]else(0,0)
  if b<a:a,b=b,a
  if(a,b)not in gm:gm[(a,b)]=len(gt);gt.append((a,b))
  return(1<<NV+gm[(a,b)],0)
 mo=lambda a,b:(lambda r:(r[0],r[1]^1))(ma((a[0],a[1]^1),(b[0],b[1]^1)))
 mm=lambda u,c,y:(mo(c,y)if u[1]else ma(c,y))if not u[0]else(mo(u,y)if c[1]else ma(u,y))if not c[0]else(mo(u,c)if y[1]else ma(u,c))if not y[0]else(lambda t:(y[0]^t[0],y[1]^t[1]))(ma((y[0]^u[0],y[1]^u[1]),(y[0]^c[0],y[1]^c[1])))
 def add(st,m,r=(0,0),rc=0):
  bm,br=st[0],st[1]
  while m:
   h=m.bit_length()-1
   if bm[h]:m^=bm[h];r=r[0]^br[h][0],r[1]^br[h][1]
   else:bm[h]=m;br[h]=r;return 1
  if rc and any(r):st[5]+=[r]
  return 0
 def ev(st,m):
  bm,br=st[0],st[1];rm=rc=0
  while m:
   h=m.bit_length()-1
   if bm[h]:m^=bm[h];rm^=br[h][0];rc^=br[h][1]
   else:return
  return(rm,rc)
 def pr(st):
  ch=1
  while ch:
   ch=0;ck,cu,cv=st[2],st[3],st[4]
   for b in R(BB,YT+1):
    if~ck>>b&1:continue
    yb=(1<<b-BB,0)
    if~cu>>b&1:
     cu|=1<<b
     if add(st,sr[b]^1<<b,(yb[0]^cv[b][0],yb[1]^cv[b][1]),1):ch=1
    if b<YT and~ck>>b+1&1:
     if BZ>>b&1:cv[b+1]=mo(yb,cv[b]);ck|=1<<b+1;ch=1
     elif(uv:=ev(st,1<<b)):cv[b+1]=mm(uv,cv[b],yb);ck|=1<<b+1;ch=1
     elif(uv:=ev(st,sr[b])):cv[b+1]=mm((uv[0]^yb[0]^cv[b][0],uv[1]^yb[1]^cv[b][1]),cv[b],yb);ck|=1<<b+1;ch=1
   for b in R(BB+1,YT+1):
    if~ck>>b&1 and(l:=ev(st,sr[b]^1<<b)):cv[b]=(l[0]^1<<b-BB,l[1]);ck|=1<<b;cu|=1<<b;ch=1
   st[2],st[3]=ck,cu
 bs=[[0]*32,[(0,0)]*32,1<<BB,0,[(0,0)]*32,[]]
 for m,r in iq:add(bs,m,(0,r))
 pr(bs);bc=[]
 for bm in R(32):
  st=[bs[0][:],bs[1][:],bs[2],bs[3],bs[4][:],bs[5][:]]
  for d,(ty,bt)in E(GS):
   v=bm>>d&1
   if ty:st[2]|=1<<bt;st[4][bt]=(0,v)
   else:add(st,1<<bt,(0,v),1)
   pr(st)
  for b in R(BB,YT):
   yb=(1<<b-BB,0);p=mo(yb,st[4][b])if BZ>>b&1 else mm(ev(st,1<<b),st[4][b],yb);df=(p[0]^st[4][b+1][0],p[1]^st[4][b+1][1])
   if any(df):st[5]+=[df]
  assert len(st[5])==11;bc+=[st[5]]
 act=0
 for ci in R(11):
  if MSK>>ci&1:
   for bm in R(32):act|=bc[bm][ci][0]>>NV
 for gi in R(len(gt)-1,-1,-1):
  if act>>gi&1:act|=(gt[gi][0][0]>>NV)|(gt[gi][1][0]>>NV)
 ag=[gi for gi in R(len(gt))if act>>gi&1];xr={lf[0]for gi in ag for lf in gt[gi]if lf[0].bit_count()>=2}|{bc[bm][ci][0]for bm in R(32)for ci in R(11)if MSK>>ci&1 and bc[bm][ci][0].bit_count()>=2};na,nx,no=len(ag),len(xr),32*(MSK.bit_count()-1)+31;assert(na,nx,no)==(403,792,223);g2s={gi:NV+i for i,gi in E(ag)};rm=lambda m:tuple(b if b<NV else g2s[b-NV]for b in R(m.bit_length())if m>>b&1)
 return na,nx,no,[(rm(gt[gi][0][0]),gt[gi][0][1],rm(gt[gi][1][0]),gt[gi][1][1])for gi in ag],[[(rm(bc[bm][ci][0]),bc[bm][ci][1])for ci in R(11)if MSK>>ci&1]for bm in R(32)]
gn=lambda yh,st:(yh-(0xE0000 if~st&2 else 0x20000)if~st&1 else yh-(0x1000 if~st&4 else 0xFF000)if~st&2 else yh-(0xFFFC0 if st&8 else 0x40)if~st&4 else yh-2)&0xFFFFF
gr=lambda yh,st:(yh+(0x20000 if~st&2 else 0xE0000)if~st&1 else yh+(0xFF000 if~st&4 else 0x1000)if~st&2 else yh+(0xFFFC0 if st&8 else 0x40)if~st&4 else yh+2)&0xFFFFF
def main():
 req=json.load(sys.stdin);fs=f8();na,nx,no,cg,cb=s3b();lv=[]
 for yl in R(32):
  l=0
  for br in cb:
   vl={i:yl>>i&1 for i in R(5)}
   for gi,(ba,ca,bb,c2)in E(cg):
    va=None if not all(j in vl for j in ba)else ca^sum(vl[j]for j in ba)&1
    vb=None if not all(j in vl for j in bb)else c2^sum(vl[j]for j in bb)&1
    if va==0 or vb==0:vl[NV+gi]=0
    elif va==1 and vb!=None:vl[NV+gi]=vb
    elif vb==1 and va!=None:vl[NV+gi]=va
   l+=not any(all(j in vl for j in mk)and(rh^sum(vl[j]for j in mk)&1)for mk,rh in br)
  lv+=[l]
 k3=[{lv[yl]for yl in R(32)if(yl&1|(yl>>2&2)|(yl>>2&4))==bk}for bk in R(8)];ko=all(s=={24}for s in k3);assert set(lv)=={24}and ko and len(fs)==48 and len({x&0x7FFFFFFF for x in fs})==48;c1=sum((x&0x7FF)==0x183 for x in fs);c2=sum((x&0x7FF)==0x203 for x in fs);assert c1==c2==24;y0=YB&31
 assert all((x&63)==3 for x in fs)and{x>>6&31 for x in fs if(x&0x7FF)==0x183}=={y0}and{x>>6&31 for x in fs if(x&0x7FF)==0x203}=={y0+2&31}and all(fs[24+i]==(fs[23-i]+128&M)for i in R(24))
 def cg_(k,b):
  xv=(YB+(k<<5|b)<<6|3)&M;yh=((xv>>6)-YB&0x1FFFFFF)>>5;vs=[];w=0
  for st in R(24):
   vs+=[(yh<<5|b)&0x1FFFFFF]
   if st<23:yh=gn(yh,st)
   elif b<2:yh=yh-1&0xFFFFF;w=1
  b2=b-2&31
  for st in R(24):
   vs+=[(yh<<5|b2)&0x1FFFFFF]
   if st<23:yh=gr(yh,st)
  assert vs==[(xv-f>>6)&0x1FFFFFF for f in fs]and len(set(vs))==48;return w
 bh=sum(cg_(0x12345,b)for b in R(32));assert all(gn(0,st)==(-(fs[st+1]-fs[st]>>11)&0xFFFFF)and gr(0,st)==(fs[23-st]-fs[22-st]>>11&0xFFFFF)for st in R(23))
 for tr in req["trials"]:sd=int(tr["seed"][:8],16);cg_(sd,sd&31)
 o0=dict(a=na,x=nx,o=no,op=na+nx+no,m=MSK,f=48,c1=c1,c2=c2,y=True,k3=8,k3o=ko,k5=32,mn=min(lv),mx=max(lv),g=32,bh=bh);assert len(o0)<17;json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({}if t["trial"]else{"observations":o0})}for t in req["trials"]]},sys.stdout,sort_keys=1,separators=(",",":"))
main()