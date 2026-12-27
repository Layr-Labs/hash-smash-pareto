"""Pure-Python literal 2-input Boolean gate KAT for R44 v8 BitSlice-Unified v5C (carry=55, pre18_chk=22, pre18_dual=28, post17_chk1=25, post17_dual=31, lfsr4=1, eq4_1=3, inc14=25, inc15=27, S0=64, S1=64) + 256-bit CTR + k6."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v8-integrated-kat";G=[0]
R44_W19_L=0xfd0c39ad;R44_DW19=0xeeffe000
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
MAJ1=lambda a,b,c:BO(BA(a,b),BA(BX(a,b),c))
BR=lambda bi,x,u:BX(bi,BA(x^1,BX(u,bi)))
AD=lambda a,b,x,c:BO(BA(a,b),BA(x,c))
def INC(x,n):
 r=(x&1)^1;c=x&1
 for i in range(1,n-1):xi=(x>>i)&1;r|=BX(xi,c)<<i;c=BA(xi,c)
 return r|(BX((x>>(n-1))&1,c)<<(n-1))
LF4=lambda x:((x<<1)&14)|BX((x>>3)&1,(x>>2)&1)
EQ4_1=lambda x:BA(x&1,BO(BO((x>>1)&1,(x>>2)&1),(x>>3)&1)^1)
def BSIG(x,r1,r2,r3):
 o=0
 for i in range(32):o|=BX(BX((x>>((i+r1)&31))&1,(x>>((i+r2)&31))&1),(x>>((i+r3)&31))&1)<<i
 return o
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
pk=lambda a:sum(v<<i for i,v in enumerate(a))
def pre18(o,cs,w,b,du=0):
 v=[(y>>b)&1 for y in o];c=[(cs>>i)&1 for i in range(6)];x=[BX(v[i],c[i]) for i in range(6)]
 nL,nR,axL,axR,al,ar,el,er=v[6],v[7],v[10],v[11],v[12],v[13],v[14],v[15];xh=pk(x)<<24
 if not du:
  u=(w>>b)&1;eL,eR,aL,aR=BX(x[0],u),BX(x[1],u),BX(x[2],u),BX(x[3],u);a0,a1=BA(nL,eL),BA(nR,eR)
  return pk([a0,a1,BX(x[4],a0),BX(x[5],a1),BA(axL,aL),BA(axR,aR),BA(ar,aR),BX(ar,aR),BA(al,aL),BX(al,aL),BA(er,eR),BA(el,eL)])|xh
 a0,a1=BA(nL,x[0]),BA(nR,x[1]);b0,b1=BX(x[4],a0),BX(x[5],a1);c0,c1=BA(axL,x[2]),BA(axR,x[3]);mR,mL=BX(ar,x[3]),BX(al,x[2])
 p0=pk([a0,a1,b0,b1,c0,c1,BA(ar,x[3]),mR,BA(al,x[2]),mL,BA(er,x[1]),BA(el,x[0])])
 p1=pk([BX(a0,nL),BX(a1,nR),BX(b0,nL),BX(b1,nR),BX(c0,axL),BX(c1,axR),BA(ar,x[3]^1),mR^1,BA(al,x[2]^1),mL^1,BA(er,x[1]^1),BA(el,x[0]^1)])
 return p0|(p1<<12)|xh
def post17(o,cs,p,w,b,du=0):
 v=[(y>>b)&1 for y in o];c=[(cs>>i)&1 for i in range(13)];P=[(p>>i)&1 for i in range(12)]
 x6,x7=BX(P[2],c[6]),BX(P[3],c[7]);u=(w>>b)&1
 eL,eR=(x6,x7) if du else (BX(x6,u),BX(x7,u))
 x8=BX(eL,v[8]);tL=BX(x8,c[8]);x9=BX(tL,P[4]);aL=BX(x9,c[9])
 x10=BX(eR,v[9]);tR=BX(x10,c[10]);x11=BX(tR,P[5]);aR=BX(x11,c[11])
 mR,mL=BX(P[6],BA(P[7],aR)),BX(P[8],BA(P[9],aL));cR,cL=BX(P[10],BA(v[15]^1,eR)),BX(P[11],BA(v[14]^1,eL))
 bk0=BX(c[12],BX(BX(BX(BX(mR,cL),mL^1),cR^1),v[16]^1))^1
 q0=pk([eL,eR,tL,tR,mR,mL,cR,cL]);xh=pk([x6,x7,x8,x9,x10,x11])<<24
 if not du:return q0|(bk0<<8)|xh
 bk1=BX(bk0,BX(BX(P[7],P[9]),BX(v[15],v[14])))
 q1=pk([eL^1,eR^1,tL^1,tR^1,BX(mR,P[7]),BX(mL,P[9]),BX(cR,v[15]^1),BX(cL,v[14]^1)])
 return q0|(q1<<8)|(bk0<<16)|(bk1<<17)|xh
def carry1(o,cm,cx,w7,w8,b):
 u8,u7=(w8>>b)&1,(w7>>b)&1;m=[(cm>>i)&1 for i in range(29)];x=[(cx>>i)&1 for i in range(12)]
 bs=[BR(m[i],x[i],u8) for i in range(4)]+[BR(m[4],x[4],m[15]),BR(m[5],x[5],m[16]),BR(m[6],x[6],u7),BR(m[7],x[7],u7),AD(m[21],(o[8]>>b)&1,x[8],m[8]),AD(m[23],m[19],x[9],m[9]),AD(m[22],(o[9]>>b)&1,x[10],m[10]),AD(m[24],m[20],x[11],m[11])]
 x0=BX(m[25],m[28]);s0_=BX(x0,m[26]^1);c0_=BO(BA(m[25],m[28]),BA(x0,m[26]^1));c1_=MAJ1(s0_,m[27]^1,((o[16]>>b)&1)^1)
 x1=BX(c0_,c1_);sc=BX(x1,m[12]);cc2=BO(BA(c0_,c1_),BA(x1,m[12]));nc0,h1=BX(m[13],sc),BA(m[13],sc)
 u2=BO(m[14],h1);return pk(bs+[nc0,BX(u2,cc2),BA(u2,cc2)])
def eq32(o,w7,w8):
 e4L,e4R,a0L,a0R=(o[0]-w8)&M,(o[1]-w8)&M,(o[2]-w8)&M,(o[3]-w8)&M
 e3L,e3R=((o[4]-(o[6]&e4L))-w7)&M,((o[5]-(o[7]&e4R))-w7)&M;a9L,a9R=(e3L+o[8]+(o[10]&a0L))&M,(e3R+o[9]+(o[11]&a0R))&M
 mj=lambda a,b,c:(a&b)^((a^b)&c);ch=lambda e,f,g:(e&f)^((~e&M)&g)
 return (mj(o[13],a0R,a9R)-mj(o[12],a0L,a9L)+ch(o[14],e4L,e3L)-ch(o[15],e4R,e3R)-o[16])&M
def rt(sb,ti):
 H=hashlib.sha256;rng=int.from_bytes(H(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 bad=gp1=gpd=gq1=gqd=gcy=gl4=geq=gi4=gi5=gs0=gs1=0
 for _ in range(4):
  o=[]
  for _ in range(17):rng,z=r64(rng);o.append(z&M)
  rng,zw=r64(rng);w7,w8=zw&M,(zw>>32)&M;cs=0x3000;ok=1
  G[0]=0;pd=pre18(o,cs,0,0,1);gpd=G[0];G[0]=0;qd=post17(o,cs,pd&0xFFF,0,0,1);gqd=G[0]
  bad+=(pd&0xFFF)!=(pre18(o,cs,w8&~1,0)&0xFFF) or ((pd>>12)&0xFFF)!=(pre18(o,cs,w8|1,0)&0xFFF)
  for b in range(32):
   G[0]=0;pr=pre18(o,cs,w8,b);gp1=G[0];G[0]=0;qr=post17(o,cs,pr,w7,b);gq1=G[0]
   if not ((qr>>8)&1):ok=0;break
   if b<31:G[0]=0;cs=carry1(o,(cs&0x7FFF)|((pr&63)<<15)|((qr&255)<<21),((pr>>24)&63)|(((qr>>24)&63)<<6),w7,w8,b);gcy=G[0]
  bad+=ok!=(eq32(o,w7,w8)==0)
 lx=1;sn=0
 for st in range(1,16):G[0]=0;lx=LF4(lx);gl4=G[0];sn|=1<<lx;G[0]=0;bad+=EQ4_1(lx)!=(st==15);geq=G[0]
 bad+=sn!=0xFFFE;rng,zx=r64(rng);x14,x15,xv=zx&0x3FFF,(zx>>32)&0x7FFF,zx&M
 G[0]=0;bad+=INC(x14,14)!=((x14+1)&0x3FFF);gi4=G[0];G[0]=0;bad+=INC(x15,15)!=((x15+1)&0x7FFF);gi5=G[0]
 G[0]=0;bad+=BSIG(xv,2,13,22)!=S0(xv);gs0=G[0];G[0]=0;bad+=BSIG(xv,6,11,25)!=S1(xv);gs1=G[0]
 b0=(s0((R44_W19_L+R44_DW19)&M)-s0(R44_W19_L))&M;b1=(s1((R44_W19_L+R44_DW19)&M)-s1(R44_W19_L))&M
 bits=[2,4,8,10,12,16,20,21,23,30];k6=0
 for m in range(1<<10):
  d=0
  for i,bi in enumerate(bits):
   if (m>>i)&1:d|=1<<bi
  if (((d>>4)^(d>>23))&1) or (((d>>2)^(d>>21))&1) or (((d>>2)^(d>>30))&1):continue
  w=R44_W19_L^d
  if ((s0((w+R44_DW19)&M)-s0(w))&M)==b0 and ((s1((w+R44_DW19)&M)-s1(w))&M)==b1:k6+=1
 d0=H(sb).digest();m0=d0+b"R44X"+b"\0"*28;bA=m0+b"\0"*32;bB=bytes([d0[0]^1])+m0[1:]+b"\0"*32;bW=m0+b"\0"*16+b"\1"+b"\0"*15
 cc=int(len(bA)==96 and H(bA).digest()!=H(bB).digest() and H(bA).digest()!=H(bW).digest())
 return {"kat_bad":bad,"g_pre18_chk":gp1,"g_pre18_dual":gpd,"g_post17_chk1":gq1,"g_post17_dual":gqd,"g_carry":gcy,"g_lfsr4":gl4,"g_eq4_1":geq,"g_inc14":gi4,"g_inc15":gi5,"g_s0":gs0,"g_s1":gs1,"k6_ok":k6,"coins_ctr_ok":cc}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
