"""Pure-Python literal 2-input Boolean gate KAT for R41 v7 (pre15=40, post14=61, lfsr4=1, eq4_1=3, inc14=25, inc15=27, S0=64, S1=64, r40_lo16=845, chk16_16b=511, or16_gate=16)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v7-integrated-kat";K40=0xA2BFE8A1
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
def ADDN(a,b,n):
 r=BX(a&1,b&1);c=BA(a&1,b&1)
 for i in range(1,n-1):s,c=FA((a>>i)&1,(b>>i)&1,c);r|=s<<i
 return r|(BX(BX((a>>(n-1))&1,(b>>(n-1))&1),c)<<(n-1))
def ADDK16(x,K):
 r=(x&1)^1;c=x&1
 for i in range(1,15):xi=(x>>i)&1;ki=(K>>i)&1;r|=((BX(xi,c)^ki)<<i);c=BO(xi,c) if ki else BA(xi,c)
 return r|((BX((x>>15)&1,c)^((K>>15)&1))<<15)
def SIG(x,r0,r1,r2,n,sh):
 r=0
 for i in range(n):
  v=BX((x>>((i+r0)&31))&1,(x>>((i+r1)&31))&1)
  t=(x>>(i+r2))&1 if sh else (x>>((i+r2)&31))&1
  r|=BX(v,t)<<i
 return r
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def pre15(o,cs,w15,b):
 u=(w15>>b)&1;be1L,be1R,ba7L,ba7R,be0L,be0R=((cs>>i)&1 for i in range(6))
 e1L,be1L=SUB1((o[0]>>b)&1,u,be1L);e1R,be1R=SUB1((o[1]>>b)&1,u,be1R)
 a7L,ba7L=SUB1((o[2]>>b)&1,u,ba7L);a7R,ba7R=SUB1((o[3]>>b)&1,u,ba7R)
 e0bL,be0L=SUB1((o[4]>>b)&1,BA((o[6]>>b)&1,e1L),be0L);e0bR,be0R=SUB1((o[5]>>b)&1,BA((o[7]>>b)&1,e1R),be0R)
 xaL,xaR=BA((o[10]>>b)&1,a7L),BA((o[11]>>b)&1,a7R)
 ar8,al8,er2,el2=(o[13]>>b)&1,(o[12]>>b)&1,(o[15]>>b)&1,(o[14]>>b)&1
 return be1L|(be1R<<1)|(ba7L<<2)|(ba7R<<3)|(be0L<<4)|(be0R<<5)|(e0bL<<6)|(e0bR<<7)|(xaL<<8)|(xaR<<9)|(BA(ar8,a7R)<<10)|(BX(ar8,a7R)<<11)|(BA(al8,a7L)<<12)|(BX(al8,a7L)<<13)|(BA(er2,e1R)<<14)|(BA(el2,e1L)<<15)
def post14(o,cs,pr,w14,b):
 u=(w14>>b)&1;e0bL,e0bR,xaL,xaR,mRa,mRx,mLa,mLx,cRa,cLa=((pr>>i)&1 for i in range(6,16))
 bewL,bewR,caL0,caL1,caR0,caR1,c0,c1,c2=((cs>>i)&1 for i in range(6,15))
 e0L,bewL=SUB1(e0bL,u,bewL);e0R,bewR=SUB1(e0bR,u,bewR)
 tL,caL0=FA(e0L,(o[8]>>b)&1,caL0);a6L,caL1=FA(tL,xaL,caL1);tR,caR0=FA(e0R,(o[9]>>b)&1,caR0);a6R,caR1=FA(tR,xaR,caR1)
 mjR,mjL=BX(mRa,BA(mRx,a6R)),BX(mLa,BA(mLx,a6L));chR,chL=BX(cRa,BA(((o[15]>>b)&1)^1,e0R)),BX(cLa,BA(((o[14]>>b)&1)^1,e0L))
 s0_,c0_=FA(mjR,chL,mjL^1);s1_,c1_=FA(s0_,chR^1,((o[16]>>b)&1)^1);bok=BX(c0,s1_)^1
 sc,cc2=FA(c0_,c1_,c0);nc0=BX(c1,sc);c1,c2=FA(c2,cc2,BA(c1,sc));c0=nc0
 return (pr&63)|(bewL<<6)|(bewR<<7)|(caL0<<8)|(caL1<<9)|(caR0<<10)|(caR1<<11)|(c0<<12)|(c1<<13)|(c2<<14)|(bok<<15)
def eq32(o,w4,w5):
 e1L,e1R,a7L,a7R=(o[0]-w5)&M,(o[1]-w5)&M,(o[2]-w5)&M,(o[3]-w5)&M;e0L,e0R=((o[4]-(o[6]&e1L))-w4)&M,((o[5]-(o[7]&e1R))-w4)&M
 a6L,a6R=(e0L+o[8]+(o[10]&a7L))&M,(e0R+o[9]+(o[11]&a7R))&M
 mj=lambda a,b,c:(a&b)^((a^b)&c);ch=lambda e,f,g:(e&f)^((~e&M)&g)
 return (mj(o[13],a7R,a6R)-mj(o[12],a7L,a6L)+ch(o[14],e1L,e0L)-ch(o[15],e1R,e0R)-o[16])&M
def r40_lo16(w38,w33,w25,w24,e,f,g,h,a,b,xab):
 w40=ADDN(ADDN(ADDN(SIG(w38,17,19,10,16,1),w33&0xFFFF,16),SIG(w25,7,18,3,16,1),16),w24&0xFFFF,16)
 S1e=SIG(e,6,11,25,16,0);ch=mj=0
 for i in range(16):ch|=BX((g>>i)&1,BA((e>>i)&1,BX((f>>i)&1,(g>>i)&1)))<<i
 t1=ADDN(ADDN(ADDN(h&0xFFFF,S1e,16),ADDK16(ch,K40),16),w40,16);S0a=SIG(a,2,13,22,16,0)
 for i in range(16):mj|=BX((b>>i)&1,BA(BX((a>>i)&1,(b>>i)&1),(xab>>i)&1))<<i
 return ADDN(t1,ADDN(S0a,mj,16),16)
def chk16(a16,tgts):
 hit=0
 for j in range(16):
  eq=BX(a16&1,tgts[j]&1)^1
  for k in range(1,16):eq=BA(eq,BX((a16>>k)&1,(tgts[j]>>k)&1)^1)
  hit=eq if j==0 else BO(hit,eq)
 return hit
def or16g(op,hh):
 h=hh[0]
 for j in range(1,16):h=BO(h,hh[j])
 return BA(h,op)
def rt(sb,ti):
 rng=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 bad=gp=gq=glf=geq=gi4=gi5=gS0=gS1=gr40=gc16=go16=0
 sl=1;per=0
 while True:
  sl=((sl<<1)&14)|(((sl>>3)^(sl>>2))&1);per+=1
  if sl==1 or per>=20:break
 bad+=(per!=15)
 for _ in range(2):
  o=[]
  for _ in range(17):rng,z=r64(rng);o.append(z&M)
  rng,zw=r64(rng);w4,w5=zw&M,(zw>>32)&M;cs=0x3000;ok=1
  for b in range(32):
   G[0]=0;pr=pre15(o,cs,w5,b);gp=G[0];G[0]=0;r=post14(o,cs,pr,w4,b);gq=G[0];cs=r&0x7FFF
   if not ((r>>15)&1):ok=0;break
  bad+=(ok!=(1 if eq32(o,w4,w5)==0 else 0))
 x4=1+(ti%15)
 G[0]=0;lf=((x4<<1)&14)|BX((x4>>3)&1,(x4>>2)&1);glf=G[0];bad+=(lf!=(((x4<<1)&14)|(((x4>>3)^(x4>>2))&1)))
 G[0]=0;eq4=BA(x4&1,BO(BO((x4>>1)&1,(x4>>2)&1),(x4>>3)&1)^1);geq=G[0];bad+=(eq4!=(1 if x4==1 else 0))
 rng,zx=r64(rng);x14,x15=zx&0x3FFF,(zx>>32)&0x7FFF
 G[0]=0;bad+=(INC(x14,14)!=((x14+1)&0x3FFF));gi4=G[0];G[0]=0;bad+=(INC(x15,15)!=((x15+1)&0x7FFF));gi5=G[0]
 rng,zs=r64(rng);xa,xe=zs&M,(zs>>32)&M
 G[0]=0;bad+=(SIG(xa,2,13,22,32,0)!=S0(xa));gS0=G[0];G[0]=0;bad+=(SIG(xe,6,11,25,32,0)!=S1(xe));gS1=G[0]
 v=[]
 for _ in range(11):rng,z=r64(rng);v.append(z&M)
 w38,w33,w25,w24,e,f,g,h,a,b,xab=v
 G[0]=0;lo16=r40_lo16(w38,w33,w25,w24,e,f,g,h,a,b,xab);gr40=G[0]
 ref16=(((h+S1(e)+(g^(e&(f^g)))+K40+s1(w38)+w33+s0(w25)+w24)+(S0(a)+(b^((a^b)&xab))))&0xFFFF)
 bad+=(lo16!=ref16)
 tgts=[]
 for _ in range(16):rng,zt=r64(rng);tgts.append(zt&0xFFFF)
 rng,za=r64(rng);a16=tgts[ti&15] if (ti&1)==0 else (za&0xFFFF)
 G[0]=0;ht=chk16(a16,tgts);gc16=G[0];bad+=(ht!=(1 if any(t==a16 for t in tgts) else 0))
 rng,zh=r64(rng);hh=[(zh>>j)&1 for j in range(16)];op=(ti>>1)&1
 G[0]=0;og=or16g(op,hh);go16=G[0];bad+=(og!=(1 if (op and any(hh)) else 0))
 d0=hashlib.sha256(sb).digest();m0=d0+struct.pack(">I7I",0x52343156,0,0,0,0,0,0,0);m0b=bytes([d0[0]^1])+m0[1:]
 bA=m0+b"\0"*32;bB=m0b+b"\0"*32;bW=m0+struct.pack("<4Q",0,0,1,0)
 cc=int(len(bA)==96 and hashlib.sha256(bA).digest()!=hashlib.sha256(bB).digest() and hashlib.sha256(bA).digest()!=hashlib.sha256(bW).digest())
 return {"kat_bad":bad,"g_pre15":gp,"g_post14":gq,"g_lfsr4":glf,"g_eq4_1":geq,"g_inc14":gi4,"g_inc15":gi5,"g_S0":gS0,"g_S1":gS1,"g_r40_lo16":gr40,"g_chk16_16b":gc16,"g_or16_gate":go16,"coins_ctr_ok":cc}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
