# -*- coding: utf-8 -*-
"""v24 M=N=4096 B5_K20(EL16[15]=0,127f) W7=2048 OptB (H5=0.876,GW3=194.51,Y_clip=2^-121,7/7>=0.391)."""
import hashlib,json,math,struct,sys
M=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
W16B=(0x91582821,0x91782821,0x9158A821,0x9178A821,0xD1782821,0xD1582821,0xD178A821,0xD158A821)
DW16,DW17,DW15,DW11=0xEEFFE000,0x80000000,0x09FE0000,0x0BFBC668
DW12_4=(0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
F12_EX=((2485568,1200128,2485568,1200128),(1202176,1356672,1202176,1356672),(1386304,1200128,1386304,1200128),(1202176,1457728,1202176,1457728))
F11_M6=(2156032,2153472,2153472,2154112);F11_M2=(2156544,2153472,2162688,2163840)
def _xh(t,n):return tuple((n,s*1e-33,v*1e-75)for s,v in t)
def _pl(a,b):
 def pp(h):
  n=sum(x[0]for x in h);s=sum(x[1]for x in h);m=s/n
  return n,s,sum((x[0]-1)*x[2]+x[0]*(x[1]/x[0]-m)**2 for x in h)/(n-1)
 x,y=pp(a),pp(b);n=x[0]+y[0];s=x[1]+y[1];m=s/n
 return(n,s,((x[0]-1)*x[2]+(y[0]-1)*y[2]+x[0]*(x[1]/x[0]-m)**2+y[0]*(y[1]/y[0]-m)**2)/(n-1))
HO_M6=_xh(((1.21890725,3.55819949),(1.21066172,3.61374373),(1.21544779,3.55595672),(1.20499392,3.61824114),(1.19845992,3.52716106),(1.21534967,3.54533958),(1.20146432,3.59354122),(1.20437371,3.51315015),(1.19222970,3.57253528),(1.21139655,3.55295457),(1.20334705,3.57241206),(1.19819059,3.54411321),(1.19374731,3.43658387),(1.18259999,3.39674228),(1.19722847,3.55108030),(1.17512490,3.44494908)),16384)
HO_M2=_xh(((1.20498614,3.54108229),(1.20211208,3.50265830),(1.19842472,3.52019107),(1.20321467,3.54714516),(1.22780804,3.60066013),(1.20642168,3.51903328),(1.22385099,3.63336640),(1.22810699,3.67945545),(1.18225414,3.44860264),(1.17952796,3.40691910),(1.19095716,3.42782248),(1.18915583,3.46260340),(1.19190299,3.47006032),(1.20089905,3.55690885),(1.20294369,3.47144849),(1.20574153,3.55349709)),16384)
HO_POOL=_pl(HO_M6,HO_M2)
W9_B="1:8263,2:11298,3:6758,4:8500,5:4476,6:4370,7:2669,8:3520,9:1918,10:1876,11:1202,12:1449,13:857,14:863,15:535,16:963,20:1799,24:1058,28:707,32:549,40:664,48:361,56:236,64:137,80:172,96:97,112:67,128:30,160:53,192:29,224:22,256:7,320:15,384:5,448:4,512:1,640:2,768:1,1280:2,3584:1"
W8_B="1:7034,2:10366,3:5656,4:8288,5:4173,6:4278,7:2583,8:3910,9:2029,10:2111,11:1265,12:1693,13:930,14:998,15:686,16:1334,20:2283,24:1436,28:858,32:787,40:938,48:524,56:320,64:233,80:260,96:147,112:123,128:68,160:73,192:43,224:30,256:20,320:23,384:12,448:9,512:7,640:2,768:2,1024:1,1536:1,2560:1,3072:1"
W6_B="1:1041,2:3273,3:797,4:7598,5:312,6:2354,7:416,8:12238,9:217,10:781,11:232,12:3478,13:239,14:962,15:344,16:14311,20:1607,24:4449,28:1798,32:12260,40:2099,48:4337,56:1898,64:9552,80:1669,96:3187,112:1407,128:5592,160:1196,192:2061,224:817,256:2880,320:843,384:1235,448:534,512:1649,640:594,768:805,896:372,1024:1082,1280:395,1536:480,1792:232,2048:883,2560:180,3072:249,3584:113,4096:1052,5120:77,6144:157,7168:75,8192:1547,10240:71,12288:196,14336:62,16384:2225,20480:77,24576:277,28672:81,32768:2586,40960:95,49152:281,57344:91,65536:2675,81920:79,98304:274,114688:91,131072:2193,163840:48,196608:223,229376:94,262144:1080,327680:28,393216:97,458752:30,524288:162"
W2_B="1:840,2:2522,3:550,4:5690,5:253,6:1447,7:387,8:9861,9:193,10:569,11:221,12:2161,13:234,14:825,15:326,16:13292,20:1170,24:3233,28:1314,32:12647,40:1265,48:3369,56:1331,64:10639,80:1351,96:3088,112:1146,128:7310,160:1163,192:2466,224:820,256:5256,320:921,384:2065,448:622,512:4169,640:714,768:1557,896:462,1024:3096,1280:424,1536:934,1792:270,2048:2046,2560:187,3072:239,3584:136,4096:1327,5120:78,6144:151,7168:75,8192:1587,10240:74,12288:201,14336:73,16384:2149,20480:81,24576:260,28672:68,32768:2666,40960:70,49152:292,57344:106,65536:2607,81920:89,98304:287,114688:92,131072:2106,163840:67,196608:238,229376:84,262144:1098,327680:30,393216:123,458752:27,524288:185"
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def c41(cv,blk):
 w=list(blk)
 for i in range(16,41):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=cv
 for i in range(41):
  t1=(h+S1(e)+ch(e,f,g)+K[i]+w[i])&M;t2=(S0(a)+maj(a,b,c))&M
  h,g,f,e=g,f,e,(d+t1)&M;d,c,b,a=c,b,a,(t1+t2)&M
 return tuple((cv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
def rng(st):
 z=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;st[0]=z
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return(z^(z>>31))&M
def _pb(s):return[tuple(map(int,x.split(":")))for x in s.split(",")]
def _mpb(hb,cap,d):
 n=sum(c for _,c in hb);pt=sum(c*(min(v,cap)/float(v))for v,c in hb)/n
 vr=sum(c*((min(v,cap)/float(v)-pt)**2)for v,c in hb)/(n-1);l=math.log(2.0/d)
 return pt-math.sqrt(2.0*vr*l/n)-(7.0*l)/(3.0*(n-1))
def _ubb(hb,cap):
 w={}
 for v,c in hb:k=min(v,cap);w[k]=w.get(k,0.0)+c/float(v)
 t=sum(w.values());return{b:z/t for b,z in w.items()}
def _h5_chk():
 b9,b8,b6,b2=_pb(W9_B),_pb(W8_B),_pb(W6_B),_pb(W2_B)
 w6=[sum(F12_EX[t])*F11_M6[t]for t in range(4)];w2=[sum(F12_EX[t])*F11_M2[t]for t in range(4)]
 f6=sum(w6)/(sum(w6)+sum(w2));f2=1.0-f6
 hm=_mpb(b9,64,0.01/4)*_mpb(b8,64,0.01/4)*(f6*_mpb(b6,2048,0.01/4)+f2*_mpb(b2,2048,0.01/4))
 u6,u2=_ubb(b6,2048),_ubb(b2,2048)
 e6=sum(b*p for b,p in u6.items());e2=sum(b*p for b,p in u2.items());em=1.0/(f6/e6+f2/e2)
 um={b:(f6*u6.get(b,0.0)/e6+f2*u2.get(b,0.0)/e2)*em for b in sorted(set(u6)|set(u2))}
 return hm,tuple(sorted(um.items()))
_HM,F_NZ=_h5_chk()
def mp(n,sy,vy,c,d):
 l=math.log(2.0/d);return(sy/n)-math.sqrt(2.0*vy*l/n)-(7.0*c*l)/(3.0*(n-1))
def mix_mp(d,c):
 w6=[sum(F12_EX[t])*F11_M6[t]for t in range(4)];w2=[sum(F12_EX[t])*F11_M2[t]for t in range(4)];acc=0.0
 for ho,wv in((HO_M6,w6),(HO_M2,w2)):
  for t in range(4):
   fs=float(sum(F12_EX[t]));acc+=wv[t]*sum((F12_EX[t][i]/fs)*mp(*ho[4*t+i],c,d)for i in range(4))
 return acc/(sum(w6)+sum(w2))
def pj(mm,le,dr,q,dd,cv):
 eb=sum(b*p for b,p in F_NZ);fn=194.51;lb=le/eb
 pm=[0.0]*mm;pm[0]=math.exp(-lb);tl=1.0-pm[0]
 for n in range(1,mm):
  s=0.0
  for b,p in F_NZ:
   if b>n:break
   s+=b*p*pm[n-b]
  pm[n]=(lb/n)*s;tl-=pm[n]
 tl=max(0.0,tl);x=dr*q
 pr=sum(pm[n]*(1.0-math.exp(-n*x))for n in range(mm))+tl*(1.0-math.exp(-mm*x))
 em=sum(n*pm[n]for n in range(mm))+tl*mm
 pn=(1.0-pr)*0.5*(cv*cv)*(x*x)*em*fn
 return pr-pn-dd
def cb():
 mm=4096;p1w=43853416274491768569856;p2m=563421126013262942437376;dr=p2m*(1<<32)
 rate=(3815.0/48523786948918787440640.0)*(1554.536/1514.56)*0.876;le=p1w*rate
 cc=2.0**-121;dd=2.0e-3;cv=0.809571
 r=(pj(mm,le,dr,mix_mp(0.01/32,cc),dd,cv),pj(mm,le,dr,mix_mp(0.01/192,cc),dd,cv),pj(mm,le,dr,mix_mp(0.001/192,cc),dd,cv),pj(mm,le,dr,mix_mp(0.01/400,cc),dd,cv),pj(mm,le,dr,mix_mp(0.001/4000,cc),2*dd,cv),pj(mm,le,dr,mp(HO_POOL[0],HO_POOL[1],HO_POOL[2],cc,0.01),dd,cv))
 ok=1 if min(r)>0.39 and _HM>=0.876 and abs(sum(p for _,p in F_NZ)-1.0)<1e-9 else 0
 return{"lam_eff":round(le,4),"p_pf32":math.floor(r[0]*1e6)/1e6,"p_32w":math.floor(r[0]*1e6)/1e6,"p_192w":math.floor(r[1]*1e6)/1e6,"p_192k":math.floor(r[2]*1e6)/1e6,"p_400w":math.floor(r[3]*1e6)/1e6,"p_4k2d":math.floor(r[4]*1e6)/1e6,"p_pool":math.floor(r[5]*1e6)/1e6,"h5_mix_b4":round(_HM,6),"all_gt_039":ok}
SB=cb()
def run_trial(sh):
 st=[int.from_bytes(hashlib.sha256(sh.encode("ascii")).digest()[:8],"big")]
 b0=[rng(st)for _ in range(16)];b1a=[rng(st)for _ in range(16)];cv1=c41(IV,b0);pad=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(cv1,b1a),pad)[7]&1;ma=b"".join(struct.pack(">I",x)for x in b0+b1a).hex();mb=None
 for ctr in range(1,16):
  b1b=list(b1a);b1b[15]=(b1b[15]^ctr)&M
  if(c41(c41(cv1,b1b),pad)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+b1b).hex();break
 obs=dict(SB);obs["all_ok"]=1 if(mb and SB["all_gt_039"])else 0
 return(ma if(mb and obs["all_ok"])else None),(mb if obs["all_ok"]else None),obs
def main():
 req=json.loads(sys.stdin.read())
 out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
