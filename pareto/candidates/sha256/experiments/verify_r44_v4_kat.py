"""Pure-Python literal 2-input Boolean gate KAT for R44 v4 BitSlice-Unified v3 (pre18=40g, post17=61g, slice1_v3=101g, inc15=27g, inc16=29g) + 64/64 k6 check."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r44-v4-integrated-kat"
G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
def SUB1(ck,u,bi):x=BX(ck,bi);return BX(x,u),BX(bi,BA(x^1,BX(u,bi)))
def FA(a,b,c):x=BX(a,b);return BX(x,c),BO(BA(a,b),BA(x,c))
def INC(x,n):
 r=(x&1)^1;c=x&1
 for i in range(1,n-1):xi=(x>>i)&1;r|=BX(xi,c)<<i;c=BA(xi,c)
 return r|(BX((x>>(n-1))&1,c)<<(n-1))
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def pre18(o,cs,w18,b):
 u18=(w18>>b)&1
 be4L,be4R,ba0L,ba0R,be3L,be3R=((cs>>i)&1 for i in range(6))
 e4L,be4L=SUB1((o[0]>>b)&1,u18,be4L);e4R,be4R=SUB1((o[1]>>b)&1,u18,be4R)
 a0L,ba0L=SUB1((o[2]>>b)&1,u18,ba0L);a0R,ba0R=SUB1((o[3]>>b)&1,u18,ba0R)
 e3bL,be3L=SUB1((o[4]>>b)&1,BA((o[6]>>b)&1,e4L),be3L);e3bR,be3R=SUB1((o[5]>>b)&1,BA((o[7]>>b)&1,e4R),be3R)
 xaL=BA((o[10]>>b)&1,a0L);xaR=BA((o[11]>>b)&1,a0R)
 ar1,al1,er5,el5=((o[13]>>b)&1,(o[12]>>b)&1,(o[15]>>b)&1,(o[14]>>b)&1)
 mRa,mRx=BA(ar1,a0R),BX(ar1,a0R);mLa,mLx=BA(al1,a0L),BX(al1,a0L)
 cRa,cLa=BA(er5,e4R),BA(el5,e4L)
 return (be4L|(be4R<<1)|(ba0L<<2)|(ba0R<<3)|(be3L<<4)|(be3R<<5)|(e3bL<<6)|(e3bR<<7)|(xaL<<8)|(xaR<<9)|(mRa<<10)|(mRx<<11)|(mLa<<12)|(mLx<<13)|(cRa<<14)|(cLa<<15))
def post17(o,cs,pr,w17,b):
 u17=(w17>>b)&1
 e3bL,e3bR,xaL,xaR,mRa,mRx,mLa,mLx,cRa,cLa=((pr>>i)&1 for i in range(6,16))
 bewL,bewR,caL0,caL1,caR0,caR1,c0,c1,c2=((cs>>i)&1 for i in range(6,15))
 e3L,bewL=SUB1(e3bL,u17,bewL);e3R,bewR=SUB1(e3bR,u17,bewR)
 tL,caL0=FA(e3L,(o[8]>>b)&1,caL0);a9L,caL1=FA(tL,xaL,caL1)
 tR,caR0=FA(e3R,(o[9]>>b)&1,caR0);a9R,caR1=FA(tR,xaR,caR1)
 mjR=BX(mRa,BA(mRx,a9R));mjL=BX(mLa,BA(mLx,a9L))
 chR=BX(cRa,BA(((o[15]>>b)&1)^1,e3R));chL=BX(cLa,BA(((o[14]>>b)&1)^1,e3L))
 s0_,c0_=FA(mjR,chL,mjL^1);s1_,c1_=FA(s0_,chR^1,((o[16]>>b)&1)^1)
 bok=BX(c0,s1_)^1;sc,cc2=FA(c0_,c1_,c0);nc0=BX(c1,sc);c1,c2=FA(c2,cc2,BA(c1,sc));c0=nc0
 return ((pr&0x3F)|(bewL<<6)|(bewR<<7)|(caL0<<8)|(caL1<<9)|(caR0<<10)|(caR1<<11)|(c0<<12)|(c1<<13)|(c2<<14)|(bok<<15))
def eq32(o,w7,w8):
 e4L=(o[0]-w8)&M;e4R=(o[1]-w8)&M;a0L=(o[2]-w8)&M;a0R=(o[3]-w8)&M
 e3L=((o[4]-(o[6]&e4L))-w7)&M;e3R=((o[5]-(o[7]&e4R))-w7)&M
 a9L=(e3L+o[8]+(o[10]&a0L))&M;a9R=(e3R+o[9]+(o[11]&a0R))&M
 mj=lambda a,b,c:(a&b)^((a^b)&c);ch=lambda e,f,g:(e&f)^((~e&M)&g)
 return (mj(o[13],a0R,a9R)-mj(o[12],a0L,a9L)+ch(o[14],e4L,e3L)-ch(o[15],e4R,e3R)-o[16])&M
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 bad=0;gp=gq=gi5=gi6=0
 for _ in range(4):
  o=[]
  for _ in range(17):rng,z=r64(rng);o.append(z&M)
  rng,zw=r64(rng);w7=zw&M;w8=(zw>>32)&M
  cs=0x3000;ok=1
  for b in range(32):
   G[0]=0;pr=pre18(o,cs,w8,b);gp=G[0]
   G[0]=0;r=post17(o,cs,pr,w7,b);gq=G[0]
   cs=r&0x7FFF
   if not ((r>>15)&1):ok=0;break
  if ok!=(1 if eq32(o,w7,w8)==0 else 0):bad+=1
 rng,zx=r64(rng);x15=zx&0x7FFF;x16=(zx>>32)&0xFFFF
 G[0]=0;bad+=(INC(x15,15)!=((x15+1)&0x7FFF));gi5=G[0]
 G[0]=0;bad+=(INC(x16,16)!=((x16+1)&0xFFFF));gi6=G[0]
 # Verify all 64 k6 W[19] words (R44_K6_SUP = 0x40A11494) preserve ds0/ds1!
 W19=0xFD0C39AD;DW19=0xEEFFE000;b0=(s0((W19+DW19)&M)-s0(W19))&M;b1=(s1((W19+DW19)&M)-s1(W19))&M
 bits=[2,4,8,10,12,16,20,21,23,30];k6=0
 for m in range(1<<10):
  d=0
  for i,bi in enumerate(bits):
   if (m>>i)&1:d|=1<<bi
  if (((d>>4)^(d>>23))&1) or (((d>>2)^(d>>21))&1) or (((d>>2)^(d>>30))&1):continue
  w=W19^d
  if ((s0((w+DW19)&M)-s0(w))&M)==b0 and ((s1((w+DW19)&M)-s1(w))&M)==b1:k6+=1
 return {"kat_bad":bad,"g_pre18":gp,"g_post17":gq,"g_slice1_v3":gp+gq,"g_inc15":gi5,"g_inc16":gi6,"k6_ok":k6}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
