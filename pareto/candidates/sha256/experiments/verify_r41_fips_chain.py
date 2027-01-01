import hashlib,json,struct,sys
l=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
DW17,DW16,DW15,aM,DW11=0x80000000,0xEEFFE000,0x09FE0000,0x20C810A2,0x0C03B9A8
DW12_4=(0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
aN=struct.unpack(">11I",bytes.fromhex("3a09687c55555555a73cbf81300684ede3af1660ce929a268df3f9814a4e61108f38747979ff8282956a1434"))
aO=struct.unpack(">11I",bytes.fromhex("bb5da9fc55555555cb8d7ab46f071cd03b1ef8f08e91166799f7b3294a2e3110b000851bf8ab41029f681434"))
al=(0x8FBC7C78,0x8F387C78,0x0F3A7870,0x0FBE7870)
aP=DW12_4
am,aQ,an,ao=0xF3FC4658,0xFD0C39AD,0xAADF6EC0,0x2A375B9E
POP8=bytes(bin(i).count("1")for i in range(256))
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&l
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&l
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&l
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&l
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def sf(q,w,k):
 a,b,c,d,e,f,g,h=q;t1=(h+S1(e)+ch(e,f,g)+k+w)&l;t2=(S0(a)+maj(a,b,c))&l
 return((t1+t2)&l,a,b,c,(d+t1)&l,e,f,g)
def y(w,hi=41):
 f0=s0;f1=s1;M=l
 for i in range(16,hi):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def A(cv,w,lo,hi,wk=False):
 a,b,c,d,e,f,g,h=cv;M=l;Kw=ap if wk else K;f1=S1;f0=S0
 for i in range(lo,hi):
  t1=(h+f1(e)+(g^(e&(f^g)))+Kw[i]+(0 if wk else w[i]))&M
  t2=(f0(a)+(b^((a^b)&(c^b))))&M
  h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return a,b,c,d,e,f,g,h
def c4(cv,aR):
 w=list(aR)+[0]*25;y(w);a,b,c,d,e,f,g,h=A(cv,w,0,41)
 return((cv[0]+a)&l,(cv[1]+b)&l,(cv[2]+c)&l,(cv[3]+d)&l,(cv[4]+e)&l,(cv[5]+f)&l,(cv[6]+g)&l,(cv[7]+h)&l)
L=[0x80000000]+[0]*14+[1024]+[0]*25;y(L)
ap=tuple((K[i]+L[i])&l for i in range(41))
def aq(c1,w,s,x):
 w[15]=x;y(w);t=A(s,w,15,41);m=l;c2=tuple((c1[i]+t[i])&m for i in range(8))
 return(c2[7]+A(c2,None,0,41,True)[7])&0xFF
def aS():
 aT=[(0x11111111*(i+1))&l for i in range(16)];V=[(0x01020304+i)&l for i in range(16)]
 I=c4(IV,aT);td=c4(c4(I,V),L[:16]);ws=V+[0]*25;W=A(I,ws,0,15)
 aU=(aq(I,ws,W,V[15])==(td[7]&0xFF))and all(ap[i]==((K[i]+L[i])&l)for i in range(41))
 aV=all(POP8[i]==bin(i).count("1")for i in range(256))
 return 1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and aU and aV)else 0
aW=aS()
def aX(n):
 aY=am;N=[];X=[(0,0,0)]
 while X:
  b,cw,d=X.pop()
  if b==32:
   sd=s0(d);cx=sd^aY
   if(cx&1)==0 and(((~sd)&(cx^(cx>>1)))&0x7FFFFFFF)==0:
    cm=(cw^n)&0x7FFFFFFF;cv=(cw>>1)&cm;sm=sd&0x7FFFFFFF;sv=(cx>>1)&sm;p={};ok=1;O=sm
    while O:
     lb=O&-O;k=lb.bit_length()-1;O^=lb
     rm=(1<<((k+7)&31))|(1<<((k+18)&31))|((1<<(k+3))if k<29 else 0)
     Y=((sv>>k)&1)^(bin(rm&cm&cv).count("1")&1);rm&=~cm
     while rm:
      hb=1<<(rm.bit_length()-1)
      if hb in p:pm,pr=p[hb];rm^=pm;Y^=pr
      else:p[hb]=(rm,Y);break
     if rm==0 and Y==1:ok=0;break
    if ok:
     Z=[]
     for hk in sorted(p):
      pm,pr=p[hk]
      for h2,(p2,r2)in Z:
       if pm&h2:pm^=p2;pr^=r2
      Z.append((hk,(pm,pr)))
     N.append((cm,cv,tuple((hk,pm^hk,pr)for hk,(pm,pr)in Z)))
   continue
  aZ=(n>>b)&1;bm=1<<b
  if b<12:ar=(0,)
  else:
   pc=(cw>>(b-1))&1;pd=(n>>(b-1))&1;ar=(pc,)if pc==pd else(0,1)
  for cb in ar:X.append((b+1,cw|(bm if cb else 0),d|(bm if(cb^aZ)else 0)))
 return tuple(N)
ba=tuple(aX(d)for d in DW12_4)
def bb(di,ru):
 sp=ba[di];cm,cv,p=sp[ru()%len(sp)];w=(ru()&~cm)|cv
 for hk,bc,pr in p:
  if((bin(w&bc).count("1")&1)^pr):w|=hk
  else:w&=~hk
 return w
def P(c0,c1,c2,c3,bd,c5,c6,c7,w0,w1,w2,w3,w4,w5,w6,w7):
 return A((c0,c1,c2,c3,bd,c5,c6,c7),(w0,w1,w2,w3,w4,w5,w6,w7),0,8)
def run_trial(be):
 z=int.from_bytes(hashlib.sha256(be.encode("utf-8")).digest()[:8],"big");M=l;aa=0xFFFFFFFFFFFFFFFF
 def ru():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&aa;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&aa;t=((t^(t>>27))*0x94D049BB133111EB)&aa
  return(t^(t>>31))&M
 fk=aW;d5=0x81544180
 s5=(ru(),ru(),ru(),ru(),ru(),ru(),ru(),ru());w5,w6,w7,ab=ru(),ru(),ru(),ru()
 s6=sf(s5,w5,K[5]);bf=sf(s5,(w5+d5)&M,K[5]);s7=sf(s6,w6,K[6]);at=sf(bf,w6,K[6])
 s8=sf(s7,w7,K[7]);au=sf(at,(w7+ab)&M,K[7])
 a7,a6,a5,a4,e7,e6,e5,e4=s7;a7p,a6p,bg,bh,bi,av,bj,bk=at
 aw=1 if(((ch(av,e5,e4)-ch(e6,e5,e4))&M)==(((bi-e7)-(S1(av)-S1(e6)))&M)and a5==bg and a4==bh and e5==bj and e4==bk)else 0
 ac=(a7-(S0(a6)+maj(a6,a5,a4)))&M;a3=(e7-ac)&M
 ad=(a6-(S0(a5)+maj(a5,a4,a3)))&M;a2=(e6-ad)&M
 a1=(S0(a4)+maj(a4,a3,a2)-(a5-e5))&M;a0=(S0(a3)+maj(a3,a2,a1)-(a4-e4))&M
 ae=(a0,ru(),ru(),ru(),ru(),ru(),ru(),ru());A0,B0,C0,D0,E0,F0,G0,H0=ae
 E3=(a3+B0-(S0(a2)+maj(a2,a1,A0)))&M;E2=(a2+C0-(S0(a1)+maj(a1,A0,B0)))&M;E1=(a1+D0-(S0(A0)+maj(A0,B0,C0)))&M
 bw=(((E1-D0)-H0-S1(E0)-ch(E0,F0,G0)-K[0])&M,((E2-C0)-G0-S1(E1)-ch(E1,E0,F0)-K[1])&M,((E3-B0)-F0-S1(E2)-ch(E2,E1,E0)-K[2])&M,((e4-A0)-E0-S1(E3)-ch(E3,E2,E1)-K[3])&M,((e5-a1)-E1-S1(e4)-ch(e4,E3,E2)-K[4])&M,(ad-S1(e5)-ch(e5,e4,E3)-K[5]-E2)&M,(ac-S1(e6)-ch(e6,e5,e4)-K[6]-E3)&M,w7)
 ax=1 if(P(*ae,*bw)==s8 and P(*ae,bw[0],bw[1],bw[2],bw[3],bw[4],(bw[5]+d5)&M,bw[6],(w7+ab)&M)==au)else 0
 u=(ru(),ru(),ru(),ru(),ru(),ru())
 ay=(u[0]&(~(0xA2140240|0x58A91495)&M))|(0xA2140240|0x50081084)
 db=u[1]&(~0x22140240&M);gb=u[2]&(~(0x00082200|0x50A11494)&M);hb=u[3]&(~0x20040200&M);az=u[4]|0x40000200
 bl=(an,ay,db|0x02000040,u[5],ao,gb|0x40001284,hb|0x20040200,(az+0x7FFFFE00)&M)
 bn=(an,ay,db|0x20140200,u[5]^DW17,ao,gb|0x40083084,hb,az)
 aA=ru();aB=sf(bl,aA,K[18]);aC=sf(bn,aA,K[18])
 aD=1 if(((aB[0]-aC[0])&M)==DW17 and aB[4]==aC[4])else 0
 af=(ru(),ru(),ru(),ru(),ru(),ru(),ru(),ru());bo=af[:7]+(af[7]^DW17,);aE=ru()
 aF=sf(af,aE,K[26]);aG=sf(bo,aE^DW17,K[26])
 aH=1 if aF==aG else 0
 qt,ag=aF,aG
 for r in range(27,41):wr=ru();qt=sf(qt,wr,K[r]);ag=sf(ag,wr,K[r])
 aI=1 if qt==ag else 0
 dk=0;wl=[0]*41;wr=[0]*41
 for di in range(4):
  n=DW12_4[di];it=aP[di]
  for j in range(5):wl[j]=wr[j]=ru()
  for j in range(11):wl[5+j]=aN[j];wr[5+j]=aO[j]
  Q=bb(di,ru)
  if((s0((Q+n)&M)-s0(Q))&M)!=am:continue
  wl[12]=Q;wr[12]=(Q+n)&M;wl[13]=al[di];wr[13]=(al[di]+aM)&M
  bp=(-DW16)&M;bq=(-n)&M
  while True:
   R=ru();wx=R^DW17
   if((s0(wx)-s0(R))&M)==bp and((s1(wx)-s1(R))&M)==bq:break
  v1=(R-s1(wl[15])-wl[10]-s0(wl[2]))&M;wl[1]=wr[1]=v1
  v0=(aQ-s1(wl[14])-wl[9]-s0(v1))&M;wl[0]=wr[0]=v0
  while True:
   wl[4]=wr[4]=ru();y(wl,27)
   if((s1(wl[26]^DW17)-s1(wl[26]))&M)==it:break
  y(wl,41);y(wr,41)
  if(((wr[16]-wl[16])&M)==DW16 and((wr[17]-wl[17])&M)==DW17 and wr[19]==wl[19]and((wr[26]-wl[26])&M)==DW17 and all(wl[t]==wr[t]for t in range(20,26))and all(wl[t]==wr[t]for t in range(27,41))):dk+=1
 wn=256;wb=0;wp=0;aJ=set();wx=0;ep=ru()&1
 k0,k1,k2,k3,k4,k5,k6=K[0],K[1],K[2],K[3],K[4],K[5],K[6];p8=POP8;ah=S0;v=S1
 q2=ah(a2);q1=ah(a1);q0=ah(a0);r4=v(e4);r5=v(e5)
 br=(ac-v(e6)-(e4^(e6&(e5^e4)))-k6)&M;bs=(ad-r5-k5)&M;bt=(w7+ab)&M
 for _ in range(wn):
  B,C,D,E,F,G,H=ru(),ru(),ru(),ru(),ru(),ru(),ru()
  e3=(a3+B-(q2+(a1^((a2^a1)&(a0^a1)))))&M
  e2=(a2+C-(q1+(a0^((a1^a0)&(B^a0)))))&M
  e1=(a1+D-(q0+(B^((a0^B)&(C^B)))))&M
  x0=((e1-D)-H-v(E)-(G^(E&(F^G)))-k0)&M
  x1=((e2-C)-G-v(e1)-(F^(e1&(E^F)))-k1)&M
  x2=((e3-B)-F-v(e2)-(E^(e2&(e1^E)))-k2)&M
  x3=((e4-a0)-E-v(e3)-(e1^(e3&(e2^e1)))-k3)&M
  x4=((e5-a1)-e1-r4-(e2^(e4&(e3^e2)))-k4)&M
  x5=(bs-(e3^(e5&(e4^e3)))-e2)&M;x6=(br-e3)&M
  if P(a0,B,C,D,E,F,G,H,x0,x1,x2,x3,x4,x5,x6,w7)!=s8 or P(a0,B,C,D,E,F,G,H,x0,x1,x2,x3,x4,(x5+d5)&M,x6,bt)!=au:wb+=1
  wp+=p8[x5&255]+p8[(x5>>8)&255]+p8[(x5>>16)&255]+p8[x5>>24]
  aJ.add(x5&0xFF)
  if((x5>>16)^(H>>16)^ep)&1:wx+=1
 b0=[ru()for _ in range(16)];J=[ru()for _ in range(16)]
 I=c4(IV,b0);ws=J+[0]*25;W=A(I,ws,0,15);ai=J[15];S={};aj=None;aK=None;aL=0
 for T in range(64):
  aL+=1;U=aq(I,ws,W,(ai^T)&M)
  if U in S and S[U]!=T:
   J[15]=(ai^S[U])&M;aj=struct.pack(">32I",*(b0+J)).hex()
   J[15]=(ai^T)&M;aK=struct.pack(">32I",*(b0+J)).hex()
   break
  S[U]=T
 o={"fips_kat_ok":fk,"s5_s8_dw6_ok":aw,"backsolve_s5_ok":ax,"s19_det_ok":aD,"s27_cancel_ok":aH,"s41_quiet_ok":aI,"dw12_sched_ok":dk,"w5_match_n":wn,"w5_bs_bad":wb,"w5_bit_mean":round(wp/256.0,4),"w5_lo8_uniq":len(aJ),"w5_indep_frac":round(wx/256.0,4),"mask_bits":8,"draws_used":aL,"mask_hit_ok":1 if aj is not None else 0}
 ak=1 if(fk and aw and ax and aD and aH and aI and dk==4 and wb==0 and 14.5<=o["w5_bit_mean"]<=17.5 and o["w5_lo8_uniq"]>=135 and 0.35<=o["w5_indep_frac"]<=0.65 and o["mask_hit_ok"]==1)else 0
 o["all_ok"]=ak
 return(aj if ak else None),(aK if ak else None),o
def main():
 bu=json.loads(sys.stdin.read());N=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in bu["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":N},separators=(",",":")))
if __name__=="__main__":main()
