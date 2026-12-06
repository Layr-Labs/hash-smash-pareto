"""7-carrier disjoint union SMC reference (Tier-1 & Tier-2)."""
import base64,bisect,hashlib,json,math,random,struct,sys,zlib
M=0xFFFFFFFF;K=struct.unpack(">39I",zlib.decompress(base64.b85decode('c-jG+0Av3`iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSbSy-Wr')))
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
CV=[0x39270038,0x48b1db34,0x2a52ee53,0x3ccebf95,0x0c46e14c,0x1be67ece,0xc419180a,0xd107377e]
MP=[0xe3da7e02,0x00325ad5,0xac6246b3,0x86b50b22,0xe958b1fe,0x255d831f,0xef60aa41,0x3370e523,0xb7793b56,0x08cfe0c8,0x40476f09,0x16ecf668,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c]
D=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,T8,T9=0xbca1c321,0x087ff000,0x03010000
_L=zlib.decompress(base64.b85decode('c-nK$Gr5s*@{z?k7n9?^1&;*UtX9{$p+5I&xzm!{OSH=#KU6Z7IR8!RmH|uE+7E3@=c~5V{$BfEasg|I^=0mr?J_G97EEKZYsq5mofzG8e?^{p*RN$$BCZ^mG5eo@>WRjy?Z)d(xRx;T`W<)iy|!Z8ffsUfn^xr|9d<5juke_#EygiqHrGzY3zK%)+MY<AU1+TPY`5_1DYKqL=oRi}yb{D~png}?NxfOU_3y!Fy?bY_Nd9$$W9_A>r)Q}@yZNnjG5gB6hA@qNdqfRNX8S7Yhi`0do%>FZecH|XN$&oqST1R3u9RW=zdN_dq0H`7*_tv8`&okhjM=k(ScTlp&HmWH;L7v=yL)C>p2hyv(W+v5_Fp<{+SXGmB0X)1`10S&7MWT)hg8mqpK{}nx}o16KBfmbE936R6{sAaGWVkkziOs{sxQyMV&$sziu?H*^8*{EX->>Ee46oB@phQIjl{JzB^dVWe^{F>|F8MzL#Lya9>wz%rKN9&Xqp=Bo%B~p{)T(F&}qfnj(e}(lRSJ|WM|SI?fAx)C>>{gvr}FVA3g~>yx`u-ID0XtTg>(ITRObzK8SrtJ1K9<(BY-ht`;1-&*<sS3Gy~uIsawtu(5i(O6<iJ4Eq5fO!eC'))
L8=[(_L[o:o+64].hex(),_L[o+64:o+128].hex())for o in range(0,len(_L),128)]
R18=((0,17,16,0,18,16,0),(0,17,24,0,18,24,0),(0,17,26,0,18,26,0),(0,17,30,0,18,30,0),(0,18,10,0,17,21,0),(0,18,7,0,18,19,1),(0,18,9,0,18,18,1),(1,17,5,1,18,5,0),(1,17,19,1,18,19,0))
Q="="*30;E0="0=======0=====100==000=0=======0";E1="0=======0=====110==000=0=======0"
E19="============u=============n=====";E20="======uu=======u"+Q[:16];U="=u"+Q;Z0="=0"+Q
CS=(("C00",U,E0,E19,E20,U,Z0,1),("C01","un"+Q,E0,E19,E20,U,Z0,0),("C02",U,E0,E19,E20,"nn"+Q,Z0,1),("C03",U,E0,E19,E20,"un"+Q,"=="+Q,1),("C04",U,E0,E19,"=====unu=======u"+Q[:16],U,Z0,1),("C05","nn"+Q,E0,E19,E20,U,Z0,0),("C06",U,E1,E19,"======uu======un"+Q[:16],U,Z0,1))
P4=(0,2,3,6)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S1L=[S1(i)for i in range(65536)];S1H=[S1(i<<16)for i in range(65536)];S0L=[S0(i)for i in range(65536)];S0H=[S0(i<<16)for i in range(65536)]
def bs0():
 cl=[s0(1<<j)for j in range(32)];ag=[sum(1<<j for j in range(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in range(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return [sum(1<<i for i in range(32)if(ag[i]>>(32+j))&1)for j in range(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pA=lambda a:(a&0x0003e1f8)|0x7ffc0e07
def pB(b):u=b&0xf77be9f9;return u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10)
def pc(p):
 fm=fv=xv=0
 for i,c in enumerate(p):
  b=1<<(31-i)
  if c in"01un":fm|=b
  if c in"1u":fv|=b
  if c in"un":xv|=b
 return(fm,fv,xv,fm.bit_count())
def mc(sp):
 eq=pc("="*32);ca={r:eq for r in range(18,24)};ce={r:eq for r in range(18,24)}
 ca[18]=pc(sp[1]);ce[18]=pc(sp[2]);ce[19]=pc(sp[3]);ce[20]=pc(sp[4]);ce[22]=pc(sp[5]);ce[23]=pc(sp[6]);return(ca,ce,sp[7])
def dj7():
 dm={"=": {(0,0),(1,1)},"0": {(0,0)},"1": {(1,1)},"u": {(1,0)},"n": {(0,1)}}
 return sum(1 for i in range(7)for j in range(i+1,7)if any(dm[CS[i][r][p]].isdisjoint(dm[CS[j][r][p]])for r in range(1,7)for p in range(32)))
def eam(cl,d):
 fm,fv,xv,_=cl;c=(d^xv)&M
 if c&1:return None
 cn=c>>1
 if(((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 sm=(d^c)&0x7fffffff;sv=sm&cn
 if(fm&sm&(fv^sv))!=0:return None
 tm=fm|sm;return(tm,(fv&fm)|sv,tm.bit_count())
def c39(cv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+S0(a)+mj(a,b,c))&M
 return[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)]
def tp(cv,mx):
 my=[(mx[i]+D[i])&M for i in range(16)]
 def tr(m):
  w=list(m)+[0]*8
  for i in range(16,24):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
  a,e=[0]*28,[0]*28
  for i in range(4):a[3-i],e[3-i]=cv[i],cv[4+i]
  for r in range(24):t1=(a[r]+e[r]+S1(e[r+3])+ch(e[r+3],e[r+2],e[r+1])+K[r]+w[r])&M;e[r+4]=t1;a[r+4]=(t1-a[r]+S0(a[r+3])+mj(a[r+3],a[r+2],a[r+1]))&M
  return(a,e,w)
 return(tr(mx),tr(my))
sdff=lambda tx,ty,r:(s1(ty[2][r-2])-s1(tx[2][r-2])+ty[2][r-7]-tx[2][r-7]+s0(ty[2][r-15])-s0(tx[2][r-15])+D[r-16])&M
def rt(tx,ty,row):
 ax,ex,_=tx;ay,ey,_=ty;r=row+4;rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M;ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M
 cx=(-ax[r-4]+S0(ax[r-1])+mj(ax[r-1],ax[r-2],ax[r-3]))&M;cy=(-ay[r-4]+S0(ay[r-1])+mj(ay[r-1],ay[r-2],ay[r-3]))&M;dw=sdff(tx,ty,row);de=(ry-rx+dw)&M;return(cx,(rx+K[row])&M,de,(de+cy-cx)&M,dw,cy)
r18=lambda ax,ex:all((((ax[r1+4]if k1==0 else ex[r1+4])>>b1)^((ax[r2+4]if k2==0 else ex[r2+4])>>b2))&1==ep for k1,r1,b1,k2,r2,b2,ep in R18)
def vf(tx,mx,my):
 ax,ex,_=tx;a=[0]*16;e=[0]*16
 for r in range(4,8):a[r+4]=ax[r+4]
 for r in range(6,10):e[r+4]=ex[r+4]
 e[9]=(ex[13]-ax[9]-S1(ex[12])-ch(ex[12],ex[11],ex[10])-K[9]-mx[9])&M;e[8]=(ex[12]-ax[8]-S1(ex[11])-ch(ex[11],ex[10],e[9])-K[8]-mx[8])&M
 for r in range(7,-1,-1):t1=(a[r+4]-S0(a[r+3])-mj(a[r+3],a[r+2],a[r+1]))&M;a[r]=(e[r+4]-t1)&M;e[r]=(t1-S1(e[r+3])-ch(e[r+3],e[r+2],e[r+1])-K[r]-mx[r])&M
 cvc=[a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]];return c39(cvc,mx)==c39(cvc,my)
SD7=((384,1536,1536,64,128),(1024,8192,6144,64,128),(384,1536,1536,64,512),(384,1536,1536,64,512),(384,2048,10240,64,128),(2048,8192,6144,64,128),(384,2048,5120,64,128))
def rsmc(cr,bp,lw9,modes,sb,ci=0,np=64,fn=16):
 ca,ce,u18=cr;sd=SD7[ci];rng=random.Random(sb);rb=rng.randbytes;grb=rng.getrandbits;up=struct.unpack
 s1l,s1h,s0l,s0h=S1L,S1H,S0L,S0H;pt=[bp]*np;lc=0.0;sok=0;mp=999999
 for idx,row in enumerate(range(18,23)):
  dr=sd[idx];cer=ce[row];car=ca[row];afm,_,_,_=ca[row+1];efm,efv,exv,_=ce[row+1]
  assert afm==0;ee=(efm==0 and exv==0);pl=[];ws=[];tw=0.0;r=row+4;fmt=f"<{dr}I";nb=4*dr
  for tx,ty in pt:
   cx,rxk,de,da,dw,cy=rt(tx,ty,row)
   if dw!=0:continue
   em=eam(cer,de);am=eam(car,da)
   if em is None or am is None or sdff(tx,ty,row+1)!=0 or(row<22 and sdff(tx,ty,row+2)!=0):continue
   tm,tv,fb=em;atm,atv,_=am;itm=(~tm)&M;wp=2.0**(-fb);ax,ex,wx=tx;ay,ey,wy=ty;bdn=(ay[r-3]+ey[r-3]-ax[r-3]-ex[r-3])&M
   ex1,ex2=ex[r-1],ex[r-2];ey1,ey2=ey[r-1],ey[r-2];ex12=ex1^ex2;ey12=ey1^ey2;ax1,ax2=ax[r-1],ax[r-2];ay1,ay2=ay[r-1],ay[r-2];axm3,aym3=ax[r-3],ay[r-3];ay12=ay1&ay2;ax12=ax1&ax2;ayo=ay1|ay2;axo=ax1|ax2;rv=up(fmt,rb(nb))
   if de==0 and ex1==ey1 and ex2==ey2:
    if eam(ce[row+1],bdn)is None:continue
    for v in rv:
     xe=(v&itm)|tv;xa=(xe+cx)&M
     if(xa&atm)!=atv:continue
     ya=(xe+cy)&M
     if(bdn-aym3+(s0l[ya&0xffff]^s0h[ya>>16])+(ay12|(ya&ayo))+axm3-(s0l[xa&0xffff]^s0h[xa>>16])-(ax12|(xa&axo)))&M:continue
     axn,exn,wxn=ax[:],ex[:],wx[:];ayn,eyn,wyn=ay[:],ey[:],wy[:];exn[r],axn[r]=xe,xa;wrow=(xe-rxk)&M;wxn[row]=wrow;eyn[r],ayn[r],wyn[row]=xe,ya,wrow
     if row==18 and u18 and not r18(axn,exn):continue
     pl.append(((axn,exn,wxn),(ayn,eyn,wyn)));tw+=wp;ws.append(tw)
   else:
    for v in rv:
     xe=(v&itm)|tv
     if atm:
      xa=(xe+cx)&M
      if(xa&atm)!=atv:continue
     ye=(xe+de)&M;nde=(bdn+(s1l[ye&0xffff]^s1h[ye>>16])+(ey2^(ye&ey12))-(s1l[xe&0xffff]^s1h[xe>>16])-(ex2^(xe&ex12)))&M
     if ee:
      if nde:continue
     else:
      cc=(nde^exv)&M
      if cc&1:continue
      cn=cc>>1;dce=nde^cc;cfm=dce&0x7fffffff
      if(~dce&0x7fffffff)&(nde^cn)or(efm&cfm&(efv^(cfm&cn))):continue
     if not atm:xa=(xe+cx)&M
     ya=(ye+cy)&M
     if(nde-aym3+(s0l[ya&0xffff]^s0h[ya>>16])+(ay12|(ya&ayo))+axm3-(s0l[xa&0xffff]^s0h[xa>>16])-(ax12|(xa&axo)))&M:continue
     axn,exn,wxn=ax[:],ex[:],wx[:];ayn,eyn,wyn=ay[:],ey[:],wy[:];exn[r],axn[r]=xe,xa;wrow=(xe-rxk)&M;wxn[row]=wrow;eyn[r],ayn[r],wyn[row]=ye,ya,wrow
     if row==18 and u18 and not r18(axn,exn):continue
     pl.append(((axn,exn,wxn),(ayn,eyn,wyn)));tw+=wp;ws.append(tw)
  cnt=len(pl)
  if cnt==0:return(sok,0,-999.0,0,0,0)
  sok+=1;mp=min(mp,cnt);lc+=math.log2(tw/(np*dr));u0=rng.random();stp=tw/np
  pt=[pl[min(cnt-1,bisect.bisect_left(ws,(u0+k)*stp))]for k in range(np)]
 sk=1;fp=[]
 for tx,ty in pt:
  wx,wy=tx[2][:],ty[2][:];wx[3]=s0i((wx[18]-s1(wx[16])-wx[11]-wx[2])&M);wx[4]=s0i((wx[19]-s1(wx[17])-wx[12]-wx[3])&M)
  wx[5]=s0i((wx[20]-s1(wx[18])-wx[13]-wx[4])&M);wx[6]=s0i((wx[21]-s1(wx[19])-wx[14]-wx[5])&M);wx[7]=s0i((wx[22]-s1(wx[20])-wx[15]-wx[6])&M)
  wy[3:8]=wx[3:8];cx2,cy2=wx[:16],wy[:16]
  for i in range(16,23):
   cx2.append((s1(cx2[i-2])+cx2[i-7]+s0(cx2[i-15])+cx2[i-16])&M);cy2.append((s1(cy2[i-2])+cy2[i-7]+s0(cy2[i-15])+cy2[i-16])&M)
   if cx2[i]!=wx[i]or cy2[i]!=wy[i]:sk=0
  fp.append(((tx[0],tx[1],wx),(ty[0],ty[1],wy)))
 afm23,afv23,axv23,_=ca[23];efm23,efv23,exv23,_=ce[23];r23=vfc=0
 def st(s,w,k):a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+ch(e,f,g)+k+w)&M;return(t1+S0(a)+mj(a,b,c))&M,a,b,c,(d+t1)&M,e,f,g
 for md in modes:
  for _ in range(fn):
   tx,ty=fp[grb(32)%np];mx=tx[2][:16]
   while True:
    w8=grb(32)
    if((s0((w8+D[8])&M)-s0(w8))&M)==T8:mx[8]=w8;break
   if md!=3:
    if md==1:mx[9]=lw9
    elif md==2:
     while True:
      B=pB(grb(32))
      if((B-s0i(B))&0x1f)==0:mx[9]=(pA(grb(32))-B)&M;break
    else:
     while True:
      w9=grb(32)
      if((s0((w9+D[9])&M)-s0(w9))&M)==T9:mx[9]=w9;break
    mx[0]=(G16-s1(mx[14])-mx[9]-s0(mx[1]))&M
   my=[(mx[i]+D[i])&M for i in range(16)];wx,wy=mx[:],my[:]
   for i in range(16,39):wx.append((s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M);wy.append((s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M)
   ax,ex,_=tx;ay,ey,_=ty;sx=st((ax[26],ax[25],ax[24],ax[23],ex[26],ex[25],ex[24],ex[23]),wx[23],K[23]);sy=st((ay[26],ay[25],ay[24],ay[23],ey[26],ey[25],ey[24],ey[23]),wy[23],K[23])
   if wx[23]!=wy[23]or(sx[0]&afm23)!=afv23 or(sx[0]^sy[0])!=axv23 or(sx[4]&efm23)!=efv23 or(sx[4]^sy[4])!=exv23:continue
   r23+=1
   for i in range(24,39):sx=st(sx,wx[i],K[i]);sy=st(sy,wy[i],K[i])
   if sx==sy and not vf(tx,mx,my):vfc+=1
 return(sok,sk,round(lc,3),mp,r23,vfc)
def main():
 req=json.loads(sys.stdin.read());cs=[mc(sp)for sp in CS];dj=int(dj7()==21);bs=[]
 for b0h,mxh in L8:
  cv=c39(IV,list(struct.unpack(">16I",bytes.fromhex(b0h))));mx=list(struct.unpack(">16I",bytes.fromhex(mxh)));bp=tp(cv,mx);tx,ty=bp
  bs.append((bp,mx[9],int(all(tx[2][r]==ty[2][r]for r in range(18,24))),int(((s0((mx[9]+D[9])&M)-s0(mx[9]))&M)==T9),rt(tx,ty,18)))
 bp3=tp(CV,MP);out=[]
 for it in req["trials"]:
  tid=it["trial"];sb=bytes.fromhex(it["seed"])
  if tid<3:
   use_bp,use_w9,mds,cxs=(bs[0][0],bs[0][1],(1,2,0),(0,1,2,3,4,5,6))if tid==0 else((bs[2][0],bs[2][1],(1,2,0),P4)if tid==1 else(bp3,MP[9],(3,),P4))
   pu=0.0;cok=0;sa=1;vft=0;r23t=0;c0l=-999.0;mpm=999999;rtt=0
   for ci in cxs:
    for at in range(4):
     st_ok,sc_ok,lc,mp,r23p,vfc=rsmc(cs[ci],use_bp,use_w9,mds,sb+f"c7-{ci}-{at}".encode(),ci=ci,np=64,fn=16)
     if st_ok==5:rtt+=at;break
    if st_ok==5:cok+=1;pu+=2.0**lc
    if ci==0:c0l=lc
    if sc_ok==0 or st_ok<5:sa=0
    mpm=min(mpm,mp);r23t+=r23p;vft+=vfc
   ul=round(math.log2(pu),3)if pu>0 else -999.0
   obs={"carriers_disjoint_21":dj,"carriers_expected":len(cxs),"carriers_completed":cok,"all_carriers_ok":int(cok==len(cxs)),"sched_exact_ok":sa,"union_log2_p18_22_x100":int(round(ul*100)),"c0_log2_p18_22_x100":int(round(c0l*100)),"min_pool":mpm,"row23_exact_pass":r23t,"retries_used":rtt,"verif_fail":vft}
  else:
   bp,_,dwk,f9k,rt18=bs[tid%len(bs)];cx,_,de,da,_,_=rt18;ws=struct.unpack(">64I",hashlib.shake_256(sb+b"r39-v3-smc").digest(256));c0c=c0r=unc=0
   for xe in ws:
    if((xe+de)&M)!=xe:continue
    xa=(xe+cx)&M;dx=xa^((xa+da)&M)
    if dx==0x40000000 and((xa>>30)&1)==1:
     c0c+=1;at,et=bp[0][0][:],bp[0][1][:];at[22],et[22]=xa,xe
     if r18(at,et):c0r+=1
    elif dx==0xc0000000 and((xa>>30)&3)==2:unc+=1
   obs={"dw18_23_zero":dwk,"f9_live_ok":f9k,"row18_c0_cell_of_64":c0c,"row18_c0_rel18_of_64":c0r,"row18_un_cell_of_64":unc}
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
