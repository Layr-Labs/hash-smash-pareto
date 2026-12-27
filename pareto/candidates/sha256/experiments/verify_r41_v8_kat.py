"""Pure-Python literal 2-input Boolean gate KAT for R41 v8 BitSlice-Unified v5C (pre15_chk=22, pre15_dual=28, post14_chk1=25, post14_dual=31, carry=55, lfsr4=1, eq4_1=3, inc14=25, inc15=27, S0=64, S1=64, r40_lo16=845, chk16_16b=511, or16_gate=16)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;EID=b"r41-v8-integrated-kat";K40=0xA2BFE8A1;G=[0]
def BA(a,b):G[0]+=1;return a&b
def BO(a,b):G[0]+=1;return a|b
def BX(a,b):G[0]+=1;return a^b
MAJ1=lambda a,b,c:BO(BA(a,b),BA(BX(a,b),c))
BOR3=lambda bi,x,u:BX(bi,BA(x^1,BX(u,bi)))
ADD3=lambda a,b,x,c:BO(BA(a,b),BA(x,c))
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
def pre15_chk(o,cs,w,b):
 u=(w>>b)&1
 x0=BX((o[0]>>b)&1,(cs>>0)&1);x1=BX((o[1]>>b)&1,(cs>>1)&1);x2=BX((o[2]>>b)&1,(cs>>2)&1);x3=BX((o[3]>>b)&1,(cs>>3)&1)
 eL,eR,aL,aR=BX(x0,u),BX(x1,u),BX(x2,u),BX(x3,u)
 aeL,aeR=BA((o[6]>>b)&1,eL),BA((o[7]>>b)&1,eR)
 x4=BX((o[4]>>b)&1,(cs>>4)&1);x5=BX((o[5]>>b)&1,(cs>>5)&1);ebL,ebR=BX(x4,aeL),BX(x5,aeR)
 xaL,xaR=BA((o[10]>>b)&1,aL),BA((o[11]>>b)&1,aR)
 ar,al,er,el=(o[13]>>b)&1,(o[12]>>b)&1,(o[15]>>b)&1,(o[14]>>b)&1
 return aeL|aeR<<1|ebL<<2|ebR<<3|xaL<<4|xaR<<5|BA(ar,aR)<<6|BX(ar,aR)<<7|BA(al,aL)<<8|BX(al,aL)<<9|BA(er,eR)<<10|BA(el,eL)<<11|x0<<24|x1<<25|x2<<26|x3<<27|x4<<28|x5<<29
def pre15_dual(o,cs,b):
 x0=BX((o[0]>>b)&1,(cs>>0)&1);x1=BX((o[1]>>b)&1,(cs>>1)&1);x2=BX((o[2]>>b)&1,(cs>>2)&1);x3=BX((o[3]>>b)&1,(cs>>3)&1)
 nL,nR=(o[6]>>b)&1,(o[7]>>b)&1;aeL0=BA(nL,x0);aeL1=BX(aeL0,nL);aeR0=BA(nR,x1);aeR1=BX(aeR0,nR)
 x4=BX((o[4]>>b)&1,(cs>>4)&1);x5=BX((o[5]>>b)&1,(cs>>5)&1);ebL0=BX(x4,aeL0);ebL1=BX(ebL0,nL);ebR0=BX(x5,aeR0);ebR1=BX(ebR0,nR)
 axL,axR=(o[10]>>b)&1,(o[11]>>b)&1;xaL0=BA(axL,x2);xaL1=BX(xaL0,axL);xaR0=BA(axR,x3);xaR1=BX(xaR0,axR)
 ar,al,er,el=(o[13]>>b)&1,(o[12]>>b)&1,(o[15]>>b)&1,(o[14]>>b)&1;mR=BX(ar,x3);mL=BX(al,x2)
 p0=aeL0|aeR0<<1|ebL0<<2|ebR0<<3|xaL0<<4|xaR0<<5|BA(ar,x3)<<6|mR<<7|BA(al,x2)<<8|mL<<9|BA(er,x1)<<10|BA(el,x0)<<11
 p1=aeL1|aeR1<<1|ebL1<<2|ebR1<<3|xaL1<<4|xaR1<<5|BA(ar,x3^1)<<6|(mR^1)<<7|BA(al,x2^1)<<8|(mL^1)<<9|BA(er,x1^1)<<10|BA(el,x0^1)<<11
 return p0|p1<<12|x0<<24|x1<<25|x2<<26|x3<<27|x4<<28|x5<<29
def post14_chk1(o,cs,p,w,b):
 u=(w>>b)&1;x6=BX((p>>2)&1,(cs>>6)&1);x7=BX((p>>3)&1,(cs>>7)&1);eL,eR=BX(x6,u),BX(x7,u)
 x8=BX(eL,(o[8]>>b)&1);tL=BX(x8,(cs>>8)&1);x9=BX(tL,(p>>4)&1);aL=BX(x9,(cs>>9)&1)
 x10=BX(eR,(o[9]>>b)&1);tR=BX(x10,(cs>>10)&1);x11=BX(tR,(p>>5)&1);aR=BX(x11,(cs>>11)&1)
 mR=BX((p>>6)&1,BA((p>>7)&1,aR));mL=BX((p>>8)&1,BA((p>>9)&1,aL))
 cR=BX((p>>10)&1,BA(((o[15]>>b)&1)^1,eR));cL=BX((p>>11)&1,BA(((o[14]>>b)&1)^1,eL))
 s1_=BX(BX(BX(BX(mR,cL),mL^1),cR^1),((o[16]>>b)&1)^1);bok=BX((cs>>12)&1,s1_)^1
 return eL|eR<<1|tL<<2|tR<<3|mR<<4|mL<<5|cR<<6|cL<<7|bok<<8|x6<<24|x7<<25|x8<<26|x9<<27|x10<<28|x11<<29
def post14_dual(o,cs,p,b):
 x6=BX((p>>2)&1,(cs>>6)&1);x7=BX((p>>3)&1,(cs>>7)&1)
 x8=BX(x6,(o[8]>>b)&1);tL=BX(x8,(cs>>8)&1);x9=BX(tL,(p>>4)&1);aL=BX(x9,(cs>>9)&1)
 x10=BX(x7,(o[9]>>b)&1);tR=BX(x10,(cs>>10)&1);x11=BX(tR,(p>>5)&1);aR=BX(x11,(cs>>11)&1)
 mRx,mLx,er,el=(p>>7)&1,(p>>9)&1,(o[15]>>b)&1,(o[14]>>b)&1
 mR=BX((p>>6)&1,BA(mRx,aR));mL=BX((p>>8)&1,BA(mLx,aL));cR=BX((p>>10)&1,BA(er^1,x7));cL=BX((p>>11)&1,BA(el^1,x6))
 s1_=BX(BX(BX(BX(mR,cL),mL^1),cR^1),((o[16]>>b)&1)^1);bk0=BX((cs>>12)&1,s1_)^1;bk1=BX(bk0,BX(BX(mRx,mLx),BX(er,el)))
 q0=x6|x7<<1|tL<<2|tR<<3|mR<<4|mL<<5|cR<<6|cL<<7
 q1=(x6^1)|(x7^1)<<1|(tL^1)<<2|(tR^1)<<3|BX(mR,mRx)<<4|BX(mL,mLx)<<5|BX(cR,er^1)<<6|BX(cL,el^1)<<7
 return q0|q1<<8|bk0<<16|bk1<<17|x6<<24|x7<<25|x8<<26|x9<<27|x10<<28|x11<<29
def carry1(o,cm,cx,w4,w5,b):
 u5,u4=(w5>>b)&1,(w4>>b)&1
 b0=BOR3((cm>>0)&1,(cx>>0)&1,u5);b1=BOR3((cm>>1)&1,(cx>>1)&1,u5);b2=BOR3((cm>>2)&1,(cx>>2)&1,u5);b3=BOR3((cm>>3)&1,(cx>>3)&1,u5)
 b4=BOR3((cm>>4)&1,(cx>>4)&1,(cm>>15)&1);b5=BOR3((cm>>5)&1,(cx>>5)&1,(cm>>16)&1);b6=BOR3((cm>>6)&1,(cx>>6)&1,u4);b7=BOR3((cm>>7)&1,(cx>>7)&1,u4)
 b8=ADD3((cm>>21)&1,(o[8]>>b)&1,(cx>>8)&1,(cm>>8)&1);b9=ADD3((cm>>23)&1,(cm>>19)&1,(cx>>9)&1,(cm>>9)&1)
 ba=ADD3((cm>>22)&1,(o[9]>>b)&1,(cx>>10)&1,(cm>>10)&1);bb=ADD3((cm>>24)&1,(cm>>20)&1,(cx>>11)&1,(cm>>11)&1)
 c0,c1,c2=(cm>>12)&1,(cm>>13)&1,(cm>>14)&1;mR,mL,cR,cL=(cm>>25)&1,(cm>>26)&1,(cm>>27)&1,(cm>>28)&1
 x0=BX(mR,cL);s0_=BX(x0,mL^1);c0_=BO(BA(mR,cL),BA(x0,mL^1));c1_=MAJ1(s0_,cR^1,((o[16]>>b)&1)^1)
 x1=BX(c0_,c1_);sc=BX(x1,c0);cc2=BO(BA(c0_,c1_),BA(x1,c0));nc0=BX(c1,sc);h1=BA(c1,sc)
 u2=BO(c2,h1);nc1=BX(u2,cc2);nc2=BA(u2,cc2)
 return b0|b1<<1|b2<<2|b3<<3|b4<<4|b5<<5|b6<<6|b7<<7|b8<<8|b9<<9|ba<<10|bb<<11|nc0<<12|nc1<<13|nc2<<14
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
 bad=gp1=gpd=gq1=gqd=gcy=glf=geq=gi4=gi5=gS0=gS1=gr40=gc16=go16=0
 sl=1;per=0
 while True:
  sl=((sl<<1)&14)|(((sl>>3)^(sl>>2))&1);per+=1
  if sl==1 or per>=20:break
 bad+=(per!=15)
 for _ in range(2):
  o=[]
  for _ in range(17):rng,z=r64(rng);o.append(z&M)
  rng,zw=r64(rng);w4,w5=zw&M,(zw>>32)&M;cs=0x3000;ok=1
  G[0]=0;pd=pre15_dual(o,cs,0);gpd=G[0];G[0]=0;qd=post14_dual(o,cs,pd&0xFFF,0);gqd=G[0]
  bad+=(pd&0xFFF)!=(pre15_chk(o,cs,w5&~1,0)&0xFFF) or ((pd>>12)&0xFFF)!=(pre15_chk(o,cs,w5|1,0)&0xFFF)
  for b in range(32):
   G[0]=0;pr=pre15_chk(o,cs,w5,b);gp1=G[0];G[0]=0;qr=post14_chk1(o,cs,pr,w4,b);gq1=G[0]
   if not ((qr>>8)&1):ok=0;break
   if b<31:G[0]=0;cs=carry1(o,(cs&0x7FFF)|((pr&63)<<15)|((qr&255)<<21),((pr>>24)&63)|(((qr>>24)&63)<<6),w4,w5,b);gcy=G[0]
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
 d0=hashlib.sha256(sb).digest();m0=d0+struct.pack(">I7I",0x52343158,0,0,0,0,0,0,0);m0b=bytes([d0[0]^1])+m0[1:]
 bA=m0+b"\0"*32;bB=m0b+b"\0"*32;bW=m0+struct.pack("<4Q",0,0,1,0)
 cc=int(len(bA)==96 and hashlib.sha256(bA).digest()!=hashlib.sha256(bB).digest() and hashlib.sha256(bA).digest()!=hashlib.sha256(bW).digest())
 return {"kat_bad":bad,"g_pre15_chk":gp1,"g_pre15_dual":gpd,"g_post14_chk1":gq1,"g_post14_dual":gqd,"g_carry":gcy,"g_lfsr4":glf,"g_eq4_1":geq,"g_inc14":gi4,"g_inc15":gi5,"g_S0":gS0,"g_S1":gS1,"g_r40_lo16":gr40,"g_chk16_16b":gc16,"g_or16_gate":go16,"coins_ctr_ok":cc}
pl=json.loads(sys.stdin.read())
print(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))} for t in pl.get("trials",[])]},separators=(",",":")))
