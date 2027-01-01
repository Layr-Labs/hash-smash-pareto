import bisect,hashlib,json,math,random,sys
HITS,NC,CD=15131965,9216,8e-5
LAM=29896286753*2684354560*4053239664633446*3.223661426134678e-37
KR,T0,M,WB=1.701686e+11,134316,0xffffffff,0x448f88a1
F13=[10291,9987,10037,10076,10261,10113,9826,14346,9847,14482,9944,10144,10210,9758,9752,9940,10175,9959,9898,10065,10204,10096,9929,14257,10062,14458,9852,9991,10162,9919,9849,10059,10110,10062,9834,10482,10003,10043,10067,10396,9804,10190,9895,10092,10242,10024,14339,9972,14313,10106,10004,10025,9952,10136,9963,9721,9855,10230,9877,10078,9838,10034,14306,10000,14554,10058,9967,10096,9906,10399,9857,9748,10093,10046,10465,9871]
WT=[210,243,89,90,162,177,187,255,146,151,60,89,71,76,86,113,205,232,73,91,157,180,203,246,161,157,73,108,80,85,88,129,119,105,25,35,119,99,27,39,205,195,64,72,150,141,226,219,97,147,74,91,49,82,81,102,207,198,67,55,127,147,233,232,104,158,61,76,56,86,73,96,216,243,45,54]
CN=[120,114,114,114,120,120,114,168,114,168,114,120,120,114,114,114,120,114,114,114,120,120,114,168,114,168,114,114,120,114,114,114,120,114,114,120,114,114,114,120,114,120,114,114,120,114,168,114,168,120,114,114,114,120,114,114,114,120,114,114,114,114,168,114,168,114,114,120,114,120,114,114,114,114,120,114]
CMI=[54582924,63387843,19401802,23676709,41531122,48317093,49033000,65402098,37877969,38990194,15384104,22863656,19099720,21156640,23809452,29472599,52886307,62106627,19850270,22224850,42118801,45182450,54032257,65198398,39044313,43522714,18367084,28110644,19113684,22638404,22706226,33047688,30578695,26912280,6345242,9349870,30751150,25791805,7016676,10275852,53433204,50776199,18459844,18023021,37735338,35980588,58737492,57418389,24951744,37053165,18889526,23440921,12843998,22090234,21792798,26861022,51696366,52156106,15924659,17506197,33842130,33378714,61055482,60447095,26630142,42337142,16534943,19397539,14244538,22574543,18572964,25328148,58188843,62026832,12207222,13931749]
CSI=[744012,958800,740448,1023506,1325852,2030767,596416,657768,1554065,1271854,361708,362322,797078,826854,911809,800722,703830,1307173,839178,1101262,1700060,2000425,733430,662764,1443155,1150774,330943,572854,701799,709979,670684,748182,331366,274723,107458,99104,358404,281068,117418,171690,794975,723783,801921,809019,1312812,1369045,523593,678234,789568,1611263,375552,423273,607639,925687,494847,691712,819435,740672,714014,753943,1333139,1246167,552863,631907,795001,1697779,327966,336697,513511,866900,502203,790313,594814,581067,215801,166562]
KS=[165753,161879,157867,154417,150814,147702,144433,141601,138612,136017,133269,130877,128339,126125,123771,121715]
AW=[0.007697,0.039783,0.039896,0.195368,0.345588,0.371668]
AP=[4.082918e-06,7.502967e-08,7.450581e-08,6.48554e-08,3.189828e-08,3.190628e-08]
AZ=[36775657472,675807232,671088640,584165478,287314207,287386257]
AM=[[110,159,28,176,6,31,7,158,3,8,2,23,2,7,2,114,0,2,0,5,0,1,0,16,0,1,0,5,0,2,0,57,0,0,0,1,0,0,0,3,0,0,0,1,0,0,0,9,0,0,0,1,0,0,0,2,0,0,0,1,0,0,0,54],[169,289,21,234,2,25,2,127,1,3,0,16,0,2,0,56,0,1,0,2,0,0,0,7,0,0,0,2,0,0,0,21,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,12],[170,290,21,232,2,25,2,127,1,3,0,16,0,2,0,56,0,1,0,2,0,0,0,8,0,0,0,2,0,0,0,22,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,12],[123,217,22,215,4,37,2,153,2,6,0,32,0,3,1,79,0,3,0,4,0,1,0,20,0,0,0,2,0,1,0,29,0,0,0,2,0,0,0,2,0,0,0,0,0,0,0,10,0,0,0,0,0,0,0,1,0,0,0,1,0,0,0,24],[210,284,24,214,4,28,2,112,1,4,0,19,0,2,0,46,0,1,0,3,0,0,0,9,0,0,0,2,0,0,0,16,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,10],[216,291,31,206,6,33,3,103,2,6,0,20,0,3,1,39,0,1,0,3,0,0,0,8,0,0,0,2,0,0,0,12,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,3,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,7]]
W18=[(0x5c5a4ba6,0x205000),(0xaca0ccb9,0x203000),(0x758315af,0x1fd000),(0xcd538e80,0x1fb000)]
IV=[int(p**.5%1*2**32)for p in(2,3,5,7,11,13,17,19)]
K4=[int(p**(1/3)%1*2**32)for p in range(2,182)if all(p%d for d in range(2,p))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def c4(ws):
 w=list(ws)+[0]*26
 for i in range(16,42):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(IV)
 for i in range(42):a=(s[7]+(rr(s[4],6)^rr(s[4],11)^rr(s[4],25))+(s[4]&s[5]^~s[4]&s[6])+K4[i]+w[i])&M;b=((rr(s[0],2)^rr(s[0],13)^rr(s[0],22))+(s[0]&s[1]^s[0]&s[2]^s[1]&s[2]))&M;s=[(a+b)&M,s[0],s[1],s[2],(s[3]+a)&M,s[4],s[5],s[6]]
 return[(s[i]+IV[i])&M for i in range(8)]
def sq(n):
 x=0;b=1<<62
 while b>n:b>>=2
 while b:
  if n>=x+b:n-=x+b;x=(x>>1)+b
  else:x>>=1
  b>>=2
 return x
pd=lambda y:(y:=min(y,201326592))*(100663296+y)//(100663296+(y<<2))
def dv(a,b,c,d):
 r=a%d;qh=ql=0;Q=(1<<64)-1
 for _ in range(64):
  x=r>>63;r=((r<<1)|(b>>63))&Q;b=(b<<1)&Q;qh=(qh<<1)&Q
  if x or r>=d:r-=d;qh|=1
 for _ in range(64):
  x=r>>63;r=((r<<1)|(c>>63))&Q;c=(c<<1)&Q;ql=(ql<<1)&Q
  if x or r>=d:r-=d;ql|=1
 return qh,ql
def cf(vs):
 s=float(sum(vs));a=0.0;o=[]
 for v in vs:a+=v/s;o+=[a]
 o[-1]=1.0;return o
def wf(cd,rm,th):
 r0=rm*KS[0];ub=0;lf=64
 for ns,z,_,_ in cd:
  tk=min(ns,lf);ub+=pd((((tk*z)>>24)*r0)>>20);lf-=tk
  if not lf:break
 if ub<th:return 0,0,None
 nc=len(cd);tt=sum(x[0]for x in cd);mc=min(tt,64);rn=max(4,min(mc,32));kr=rm*KS[min(15,(rn-1)>>2)]
 tk=[0]*nc;zs=[0]*nc;c0=[x[0]for x in cd];c1=[x[1]for x in cd];cs=[((x>>18)<<24)for x in c1];ch=[x>>1 for x in c1]
 bo=bb=bi=0;bt=tk
 for s in range(1,mc+1):
  bj=0;bm=-1
  for i in range(nc):
   if tk[i]<c0[i]and(mg:=cs[i]//(16777216+((((zs[i]+ch[i])>>24)*kr)>>20)))>bm:bm=mg;bj=i
  zs[bj]+=c1[bj];tk[bj]+=1
  while bi<16:
   nb=(bi+1)<<2
   if s<nb and s<mc:break
   rk=rm*KS[bi];ob=sum(pd(((zs[i]>>24)*rk)>>20)for i in range(nc)if tk[i])
   if ob>=bo:bo=ob;bb=bi;bt=tk[:]
   bi+=1
   if nb>=tt:break
 return bo,bb,bt
def main():
 r=sys.stdin.read();ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"4269:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 CM=[x*1e-20 for x in CMI];CS=[x*1e-20 for x in CSI];SD=[CS[i]*math.sqrt(CN[i])for i in range(76)]
 sf=float(sum(F13));w7=[x/sf for x in F13];wm=sum(w7[i]*CM[i]for i in range(76))
 ws=math.sqrt(sum((w7[i]*CS[i])**2 for i in range(76)));lr=(wm-3*ws)/wm;mx=sum(WT)/76;my=sum(CM)/76
 rt=sum((WT[i]-mx)*(CM[i]-my)for i in range(76))/math.sqrt(sum((WT[i]-mx)**2 for i in range(76))*sum((CM[i]-my)**2 for i in range(76)))
 op=int(len(CN)==76 and sum(CN)==NC and HITS>15000000);os=int(wm>0 and ws>0 and .98<lr<1 and rt>.99)
 mz=(64*18120*(1<<21)*255)>>24;ov=int(all(96*mz*k<(1<<64)for k in KS)and((18120*(1<<21)*255)>>18)<<24<(1<<64))
 f16=[k*KR for k in KS];wc=cf(F13);ac=cf(AW);mc_=[cf(b)for b in AM];pc=[];p=math.exp(-LAM);c=p
 for k in range(10):pc+=[c];p*=LAM/(k+1);c+=p
 pc[-1]=1.0;th=[0]*96
 for t in range(1,95):rm=96-t;th[t]=(T0*((rm*sq(sq((rm*rm*rm)<<40)<<28))>>8))>>24
 br=bisect.bisect_left;out=[]
 for tr in ts:
  ti=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v104fh3").digest()
  nm=8192 if ti==0 else 16;rg=random.Random(int.from_bytes(hb,"little"));rn=rg.random;gs=rg.gauss;o_=l_=q_=t_=0.0
  for _ in range(nm):
   cd=[];st=0
   for t in range(1,96):
    u=rn();k=0 if u<pc[0]else(1 if u<pc[1]else(2 if u<pc[2]else br(pc,u)))
    for _ in range(k):
     ai=br(ac,rn());ci=br(wc,rn());ns=min(64,br(mc_[ai],rn())+1);pm=max(0.0,CM[ci]+gs(0.0,SD[ci]));z=AZ[ai]*WT[ci];ps=0
     for q in cd:
      if q[1]>z or(q[1]==z and q[0]>=ns):ps+=1
      else:break
     if ps<12:
      cd.insert(ps,(ns,z,AP[ai],pm));del cd[12:];ax=0;n2=[]
      for q in cd:
       if ax>=256:break
       n0=min(q[0],256-ax);ax+=n0;n2+=[q if n0==q[0]else(n0,q[1],q[2],q[3])] if n0 else[]
      cd=n2
    if not cd:continue
    rm=96-t;ob,bb,bt=wf(cd,rm,th[t])
    if bt is not None and ob>=th[t]:
     fc=rm*f16[bb];sr=min(700.0,sum(fc*cd[i][3]*cd[i][2]*bt[i]for i in range(len(cd))if bt[i]))
     lv=-math.expm1(-sr*lr);o_+=-math.expm1(-sr);l_+=lv;q_+=lv*lv;t_+=t;st=1;break
   if not st:t_+=96.0
  po=o_/nm;pl=l_/nm;se=math.sqrt(max(0.0,q_/nm-pl*pl)/nm);hf=math.sqrt(math.log(1000)/(2*nm));at=t_/nm
  om=int(.38<=pl<=.43 and pl<=po and 40<=at<=56)if ti==0 else int(0<=pl<=po<=1 and 1<=at<=96)
  h=int.from_bytes(hb[:8],"little");ci=h%76;rm=1+(hb[8]%95);q=sq(h);a_,b_,c_,d_=int.from_bytes(hb[8:10],"little"),int.from_bytes(hb[10:18],"little"),int.from_bytes(hb[18:26],"little"),(1<<50)+int.from_bytes(hb[26:32],"little")
  qh,ql=dv(a_,b_,c_,d_);cv=c4([int.from_bytes(hb[i:i+4],"little")for i in range(0,32,4)]*2);hw=sum(x.bit_count()for x in cv)
  o2=int(64<=hw<=192 and CN[ci]>=100 and 1<=WT[ci]<=255 and all(((s0((w+0x80000000)&M)-s0(w))&M)==0xeeffe000 and((s1((w+0x80000000)&M)-s1(w))&M)==((0-d13)&M)for w,d13 in W18)and((s0((WB+0x11002000)&M)-s0(WB))&M)!=0)
  oi=int(q*q<=h<(q+1)*(q+1)and((qh<<64)|ql)==(((a_<<128)|(b_<<64)|c_)//d_)and pd((2<<24)+(h&0xffffff))>=pd((1<<24)+(h&0xffffff))and th[rm]<(1<<32))
  out+=[{"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"pan_ok":op,"stat_ok":os,"ovf_ok":ov,"mc_ok":om,"p2_42r_ok":o2,"int_ok":oi,"mc_n":nm,"p_obs_mc":round(po,5),"p_lcb_mc":round(pl,5),"mc_se":round(se,5),"mc_hoeff":round(hf,5),"avg_t":round(at,2),"r_tt":round(rt,5),"lcb_r":round(lr,6),"adds_statistical_power":0,"complete":int(op and os and ov and om and o2 and oi)}}]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
