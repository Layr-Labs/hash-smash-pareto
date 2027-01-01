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
def H(t,n):return tuple((n,s*1e-33,v*1e-75)for s,v in t)
def W(a,b):
 def pp(h):
  n=sum(x[0]for x in h);s=sum(x[1]for x in h);m=s/n
  return n,s,sum((x[0]-1)*x[2]+x[0]*(x[1]/x[0]-m)**2 for x in h)/(n-1)
 x,y=pp(a),pp(b);n=x[0]+y[0];s=x[1]+y[1];m=s/n
 return(n,s,((x[0]-1)*x[2]+(y[0]-1)*y[2]+x[0]*(x[1]/x[0]-m)**2+y[0]*(y[1]/y[0]-m)**2)/(n-1))
HO_M6=H(((2.458509876,3.621715035),(2.459556291,3.644464438),(2.425461143,3.589631460),(2.428230558,3.592779084),(2.398641556,3.494339140),(2.391731609,3.501769605),(2.413470596,3.513922062),(2.389249781,3.477766438),(2.402307546,3.529974342),(2.413009016,3.627185377),(2.392670660,3.541095667),(2.384509769,3.502258179),(2.363496182,3.484950385),(2.387084625,3.447933742),(2.382696435,3.465523612),(2.371217088,3.464464324)),32768)
HO_M2=H(((2.422254011,3.577418947),(2.414867966,3.560248611),(2.402420168,3.529958523),(2.430974875,3.584446879),(2.455133967,3.680720519),(2.474486173,3.652424242),(2.451761629,3.631694690),(2.428349238,3.584032526),(2.375322894,3.432805252),(2.372932827,3.453696552),(2.375497451,3.459291052),(2.374446604,3.466038107),(2.393257832,3.519563095),(2.413696180,3.542275551),(2.408688821,3.595067196),(2.409843501,3.571281168)),32768)
HO_POOL=W(HO_M6,HO_M2)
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
def c41(cv,X):
 w=list(X)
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
def o(s):return[tuple(map(int,x.split(":")))for x in s.split(",")]
def A(hb,B,d):
 n=sum(c for _,c in hb);pt=sum(c*(min(v,B)/v)for v,c in hb)/n
 vr=sum(c*((min(v,B)/v-pt)**2)for v,c in hb)/(n-1);l=math.log(2/d)
 return pt-(2*vr*l/n)**.5-7*l/(3*(n-1))
def I(hb,B):
 w={}
 for v,c in hb:k=min(v,B);w[k]=w.get(k,0)+c/v
 t=sum(w.values());return{b:z/t for b,z in w.items()}
def Y():
 b9,b8,b6,b2=o(W9_B),o(W8_B),o(W6_B),o(W2_B)
 w6=[sum(F12_EX[t])*F11_M6[t]for t in range(4)];w2=[sum(F12_EX[t])*F11_M2[t]for t in range(4)]
 f6=sum(w6)/(sum(w6)+sum(w2));f2=1-f6
 hm=A(b9,64,0.01/64)*A(b8,64,0.01/64)*(f6*A(b6,2048,0.01/64)+f2*A(b2,2048,0.01/64))
 u6,u2=I(b6,2048),I(b2,2048)
 e6=sum(b*p for b,p in u6.items());e2=sum(b*p for b,p in u2.items());em=1/(f6/e6+f2/e2)
 um={b:(f6*u6.get(b,0)/e6+f2*u2.get(b,0)/e2)*em for b in sorted(set(u6)|set(u2))}
 return hm,tuple(sorted(um.items()))
J,F_NZ=Y()
def mp(n,sy,vy,c,d):
 l=math.log(2/d);return(sy/n)-(2*vy*l/n)**.5-7*c*l/(3*(n-1))
def mix_mp(d,c):
 w6=[sum(F12_EX[t])*F11_M6[t]for t in range(4)];w2=[sum(F12_EX[t])*F11_M2[t]for t in range(4)];L=0
 for ho,wv in((HO_M6,w6),(HO_M2,w2)):
  for t in range(4):
   fs=sum(F12_EX[t]);L+=wv[t]*sum((F12_EX[t][i]/fs)*mp(*ho[4*t+i],c,d)for i in range(4))
 return L/(sum(w6)+sum(w2))
def cpm(lb,mx=4096):
 p=[0.]*(mx+1);p[0]=math.exp(-lb);s0=p[0]
 for n in range(1,mx+1):
  s=sum(b*w*p[n-b]for b,w in F_NZ if b<=n);p[n]=lb/n*s;s0+=p[n]
 return p,max(0.,1.-s0)
def ph(n,rm,q,dd):
 x=rm*2**32*q;pr=1.-math.exp(-n*x);return max(0.,pr-(1.-pr)*.5*.809613**2*x*x*n*197.92-dd),x
def as_fwd(dW,q,dd):
 eb=sum(b*p for b,p in F_NZ);TH=(3928,3915,3899,3879,3855,3825,3789,3744,3691,3629,3561,3485,3402,3314,3224,3131,3035,2937);G1=dW*1602550198845980
 RM=[(167174000*10**30-k*G1)//182798164289532 for k in range(22,41)];ab=(3815./48523786948918787440640.)*(1554.536/1514.56)*.875
 pm,tl=cpm(dW*ab/eb);nz=[(d,v)for d,v in enumerate(pm)if v>1e-9]
 ds,t0=cpm(22*dW*ab/eb);ds[4096]+=t0;pt=es=s2=ep=0.
 for i,tk in enumerate(TH):
  rm=RM[i]
  for n in range(tk,4097):
   m=ds[n]
   if m:v,x=ph(n,rm,q,dd);pt+=m*v;u=1.-math.exp(-x);es+=m*n*u;s2+=m*(n*u+n*(n-1)*u*u);ep+=m*(22+i)/40.;ds[n]=0.
  nx=[0.]*4097
  for n in range(tk):
   m=ds[n]
   if m<1e-14:continue
   for d,pd in nz:j=n+d;nx[4096 if j>4096 else j]+=m*pd
   nx[4096]+=m*tl
  ds=nx
 for n,m in enumerate(ds):
  if m:v,x=ph(n,RM[-1],q,dd);pt+=m*v;u=1.-math.exp(-x);es+=m*n*u;s2+=m*(n*u+n*(n-1)*u*u);ep+=m
 return pt,es*es/s2 if s2 else 0.,ep
def cb():
 ms=1<<24;cc=2**-121;dd=32e-5;q4=mix_mp(1e-3/(4e3*ms),cc);c=mix_mp;qs=(c(.01/(32*ms),cc),c(.01/(192*ms),cc),c(1e-3/(192*ms),cc),c(.01/(400*ms),cc),q4,mp(*HO_POOL,cc,.01/ms))
 p4,pz,ep=as_fwd(1548948763789607567360,q4,2*dd);cp=1.35*(math.exp(-846)+math.exp(-2631)+1e-6)+2e-6;mn=int(min(qs)>=q4)
 ok=int(p4>.3901 and mn and J>=.875 and cp<=dd and cp+633e-6<=2*dd and abs(sum(p for _,p in F_NZ)-1)<1e-9)
 return{"m_sel":ms,"p_4k2d_as":int(p4*1e6)/1e6,"q_4k2d_l2":round(math.log2(q4),5),"ep1_as":round(ep,4),"pz_min":round(pz,6),"cap_ub":cp,"h5_mix_b4":round(J,6),"mono_6":mn,"all_gt_039":ok}
SB=cb()
def run_trial(sh):
 st=[int.from_bytes(hashlib.sha256(sh.encode("ascii")).digest()[:8],"big")]
 b0=[rng(st)for _ in range(16)];G=[rng(st)for _ in range(16)];O=c41(IV,b0);P=[0x80000000]+[0]*14+[1024]
 pa=c41(c41(O,G),P)[7]&1;ma=b"".join(struct.pack(">I",x)for x in b0+G).hex();mb=None
 for ad in range(1,16):
  C=list(G);C[15]=(C[15]^ad)&M
  if(c41(c41(O,C),P)[7]&1)==pa:mb=b"".join(struct.pack(">I",x)for x in b0+C).hex();break
 D=dict(SB);D["all_ok"]=1 if(mb and SB["all_gt_039"])else 0
 return(ma if(mb and D["all_ok"])else None),(mb if D["all_ok"]else None),D
def E(x,n):return((x<<n)|(x>>(32-n)))&M
def ae(k,a,b,c,t=0):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574,*k,t,a,b,c];x=st[:]
 for _ in range(10):
  for p,q,r,s in((0,4,8,12),(1,5,9,13),(2,6,10,14),(3,7,11,15),(0,5,10,15),(1,6,11,12),(2,7,8,13),(3,4,9,14)):
   a=(x[p]+x[q])&M;d=E(x[s]^a,16);c=(x[r]+d)&M;b=E(x[q]^c,12);a=(a+b)&M;d=E(d^a,8);c=(c+d)&M;b=E(b^c,7);x[p],x[q],x[r],x[s]=a,b,c,d
 return[(x[i]+st[i])&M for i in range(16)]
def F(s,w,k):t2=(S0(s[1])+maj(s[1],s[2],s[3]))&M;t1=(s[0]-t2)&M;return(s[1],s[2],s[3],(s[4]-t1)&M,s[5],s[6],s[7],(t1-S1(s[5])-ch(s[5],s[6],s[7])-k-w)&M)
def Q(s,w,k):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+k+w)&M;t2=(S0(s[0])+maj(s[0],s[1],s[2]))&M;return((t1+t2)&M,s[0],s[1],s[2],(s[3]+t1)&M,s[4],s[5],s[6])
af=((0x80004008,3),(0x88000400,10),(0x80110000,16),(0x80000140,6),(0x81000002,1),(0xa0400000,22))
ag=(0xfb1fdbd5,0x62158240,0x56fab79c,0x60058200,0x40018200,0x40018000);ah=(0xba144b40,0x02010040,0x00400204,0x20058200,0x00018200,0x00010000)
def ai():
 a=[s0(1<<i)for i in range(32)];b=[1<<i for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c];b[c],b[p]=b[p],b[c];ac,bc=a[c],b[c]
  for r in range(32):
   if r!=c and(a[r]>>c)&1:a[r]^=ac;b[r]^=bc
 return tuple(b)
aj=ai()
def ak(sh):
 v=ae([0x03020100+0x04040404*i for i in range(8)],0x09000000,0x4a000000,0,1)
 if(v[0],v[1],v[15])!=(0xe4e7f110,0x15593bd1,0x4e3c50a2):return{"live_ok":0}
 k8=struct.unpack("<8I",hashlib.sha256(("HO|"+sh).encode()).digest());R=0x4037b3e1;S=0xbff07e0c;h1=g1=fh=nf=0;np=2048
 for cl in range(32):
  md,tw,di=cl>>4,(cl>>2)&3,cl&3;im=(DW12_4[0],DW12_4[1])if di<2 else(DW12_4[3],DW12_4[2]);rv=(0,0,0,0,int(di in(1,2)),int(di<2))
  wa=[W16B[md*4+tw]^sum(B6[b]for b in range(6)if(m>>b)&1)for m in range(64)]
  for ix in range(np>>5):
   bf=ae(k8,24+md,(tw<<4)|di,ix);u=[(bf[i]&~ag[i])|ah[i]for i in range(6)]
   db=u[1]&~0x22140240;gb=u[2]&~0x82200;hb=u[3]&~0x20040200;er=u[4]|0x200
   l6=F(F((R,u[0],db|0x2000040,u[5],S,gb|0x200,hb|0x20040200,er^0x80000200),0x20000000,K[17]),0x91582821,K[16])
   r6=F(F((R,u[0],db|0x20140200,u[5]^DW17,S,gb|0x82000,hb,er),0xa0000000,K[17]),(0x91582821+DW16)&M,K[16])
   for ci in(6,7,8):
    sl=Q(l6,wa[bf[ci]&63],K[16]);sr=Q(r6,(wa[bf[ci]&63]+DW16)&M,K[16])
    bl=(sl[7]+S1(sl[4])+ch(sl[4],sl[5],sl[6])+K[17])&M;tl=(S0(sl[0])+maj(sl[0],sl[1],sl[2]))&M
    br=(sr[7]+S1(sr[4])+ch(sr[4],sr[5],sr[6])+K[17]+DW17)&M;tr=(S0(sr[0])+maj(sr[0],sr[1],sr[2]))&M
    for j in range(6):
     w=bf[9+j]^(ci*0x9e3779b1)&M
     for (em,pb),r_ in zip(af,rv):
      w&=~(1<<pb)
      if((w&em).bit_count()&1)^r_:w|=1<<pb
     ul=(bl+w)&M;ur=(br+w)&M;al=(ul+tl)&M
     if al==((ur+tr)&M)and(al&0xa2140240)==0xa2140240:
      el=(sl[3]+ul)&M
      if el==((sr[3]+ur)&M)and(el&0x200c2000)==0x20040000:h1+=1;g1+=bool(el&0x100000)
   for wf in(bf[14],bf[15]):nf+=1;fh+=((s1(wf^DW17)-s1(wf))&M)in im
 nt=np*18;am=h1/nt;gf=g1/h1 if h1 else 0;ff=fh/nf;p0,g0,f0=0.00079335,0.741193,0.250093
 zp=(am-p0)/(p0*(1-p0)/nt)**.5;zg=(gf-g0)/(g0*(1-g0)/max(1,h1))**.5;zf=(ff-f0)/(f0*(1-f0)/nf)**.5
 st=[int.from_bytes(hashlib.sha256(("OV|"+sh).encode()).digest()[:8],"big")];c0,c2,c3=rng(st),rng(st),rng(st)
 b=[0]*16;b[10]=c3;b[11]=c0;x=(-c0)&M;y=0
 while x:lb=x&-x;y^=aj[lb.bit_length()-1];x^=lb
 b[12]=y;b[13]=c2;b[14]=rng(st)
 for i in(9,8,7,6):b[i]=(-s0(b[i+1]))&M
 for i in(5,4,3,2,1):b[i]=(-b[i+9]-s0(b[i+1]))&M
 b[0]=(-s1(b[14])-b[9]-s0(b[1]))&M;wb=rng(st)&0xFFF00000;an,ap=rng(st)&15,rng(st)&15;n1=n2=T=0;nb=1024
 for ct in range(nb):
  b[15]=wb^((ct^(ct>>1))<<20);ao=c41(IV,b)[0];a_=(ao&15)==an;b_=((ao>>4)&15)==ap;n1+=a_;n2+=b_;T+=a_ and b_
 cv=T/nb-(n1/nb)*(n2/nb);U=cv/((1/256)*(225/256)/nb)**.5
 ok=int(h1>=8 and abs(zp)<=5 and abs(zg)<=5 and abs(zf)<=5 and abs(U)<=5)
 return{"live_zp":round(zp,2),"live_zov":round(U,2),"live_ok":ok}
def main():
 tr=json.loads(sys.stdin.read())["trials"];lv=ak(tr[0]["seed"]);V=[]
 for it in tr:
  ma,mb,ob=run_trial(it["seed"]);ob.update(lv);ok=int(ob["all_ok"]and lv["live_ok"]);ob["all_ok"]=ok
  V.append({"trial":it["trial"],"message_a_hex":ma if ok else None,"message_b_hex":mb if ok else None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":V},separators=(",",":")))
if __name__=="__main__":main()
