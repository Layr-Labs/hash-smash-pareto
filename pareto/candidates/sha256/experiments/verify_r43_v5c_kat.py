"""Pure-Python stdlib literal 2-input Boolean gate-counting KAT for R43 v5c BitSlice-Unified v4 + wrap-proof bool_inc16/25/26/27 + A3 + exact F_7(75g) + 2-block 256-bit SHA-256 CTR (0 file reads)."""
import hashlib,json,struct,sys
M32=0xFFFFFFFF; M64=0xFFFFFFFFFFFFFFFF
EID=b"r43-v5c-integrated-kat"
RW18=0xFD0C39AD; K6_SUP=0x40A11494; DW7=0xFFFF7CE0; NEG_DW15=(-0x20C810A2)&M32; W7_WIT=0x4008D650
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
VEC28=(
 0x1,0x200015,0x2,0x2,0x4,0x8,0x8,0x20,0x40,0x811040,0x80,0x20100100,0x200,0x2A000400,
 0x80084400,0x800,0x801000,0x2000,0x10002000,0x10000,0x20000,0x40000,
 0x200000,0x400000,0x5000000,0x88000000,0x10000000,0x40000000,
)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
K23=(K43[19],)+K43[21:43]
rr=lambda x,n:((x>>n)|(x<<(32 -n)))&M32
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M32
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M32
G=[0]
def BA(a,b):G[0]+=1; return a&b
def BO(a,b):G[0]+=1; return a|b
def BX(a,b):G[0]+=1; return a^b
def BN(a):return a^1
def B_SUB1(ck,u,bi):
 x=BX(ck,bi); return BX(x,u),BX(bi,BA(BN(x),BX(u,bi)))
def B_FA(a,b,c):
 x=BX(a,b); return BX(x,c),BO(BA(a,b),BA(x,c))
def B_INC(x,n):
 res=BN(x&1); c=x&1
 for i in range(1,n -1):
  xi=(x>>i)&1; res|=BX(xi,c)<<i; c=BA(xi,c)
 return res|(BX((x>>(n -1))&1,c)<<(n -1))
def B_ADDK(x,K):
 tz=0
 while ((K>>tz)&1)==0:tz+=1
 res=x&((1<<tz)-1); bt=(x>>tz)&1; res|=BN(bt)<<tz; c=bt
 for i in range(tz+1,31):
  xi=(x>>i)&1; ki=(K>>i)&1
  if ki==0:res|=BX(xi,c)<<i; c=BA(xi,c)
  else:res|=BN(BX(xi,c))<<i; c=BO(xi,c)
 s31=BX((x>>31)&1,c)
 if (K>>31)&1:s31=BN(s31)
 return res|(s31<<31)
def B_ADDU16(x,y):
 res=BX(x&1,y&1); c=BA(x&1,y&1)
 for i in range(1,16):
  si,c=B_FA((x>>i)&1,(y>>i)&1,c); res|=si<<i
 for i in range(16,31):
  xi=(x>>i)&1; res|=BX(xi,c)<<i; c=BA(xi,c)
 return res|(BX((x>>31)&1,c)<<31)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def run_pre_cs(o,cs,b):
 x0=BX((o[0]>>b)&1,(cs>>0)&1); b0=BA(BN((o[0]>>b)&1),(cs>>0)&1)
 x1=BX((o[1]>>b)&1,(cs>>1)&1); b1=BA(BN((o[1]>>b)&1),(cs>>1)&1)
 x2=BX((o[2]>>b)&1,(cs>>2)&1); b2=BA(BN((o[2]>>b)&1),(cs>>2)&1)
 x3=BX((o[3]>>b)&1,(cs>>3)&1); b3=BA(BN((o[3]>>b)&1),(cs>>3)&1)
 return x0|(b0<<1)|(x1<<2)|(b1<<3)|(x2<<4)|(b2<<5)|(x3<<6)|(b3<<7)
def run_pre17_cs(o,cs,pcs,w17,b):
 u17=(w17>>b)&1
 x0=(pcs>>0)&1; b0=(pcs>>1)&1; x1=(pcs>>2)&1; b1=(pcs>>3)&1; x2=(pcs>>4)&1; b2=(pcs>>5)&1; x3=(pcs>>6)&1; b3=(pcs>>7)&1
 e13L=BX(x0,u17); nbe13L=BO(b0,BA(BN(x0),u17)); e13R=BX(x1,u17); nbe13R=BO(b1,BA(BN(x1),u17))
 a9L =BX(x2,u17); nba9L =BO(b2,BA(BN(x2),u17)); a9R =BX(x3,u17); nba9R =BO(b3,BA(BN(x3),u17))
 be12L=(cs>>4)&1; be12R=(cs>>5)&1; bewL=(cs>>6)&1; bewR=(cs>>7)&1
 caL0=(cs>>8)&1; caL1=(cs>>9)&1; caR0=(cs>>10)&1; caR1=(cs>>11)&1
 e12bL,be12L=B_SUB1((o[4]>>b)&1,BA((o[6]>>b)&1,e13L),be12L)
 e12bR,be12R=B_SUB1((o[5]>>b)&1,BA((o[7]>>b)&1,e13R),be12R)
 xaL=BA((o[10]>>b)&1,a9L); xaR=BA((o[11]>>b)&1,a9R)
 ar10=(o[13]>>b)&1; al10=(o[12]>>b)&1; er14=(o[15]>>b)&1; el14=(o[14]>>b)&1
 mRa=BA(ar10,a9R); mRx=BX(ar10,a9R); mLa=BA(al10,a9L); mLx=BX(al10,a9L)
 cRa=BA(er14,e13R); cLa=BA(el14,e13L)
 pA8L,ncaL0=B_FA((o[8]>>b)&1,xaL,caL0); pA8R,ncaR0=B_FA((o[9]>>b)&1,xaR,caR0)
 xL=BX(e12bL,bewL); bxL=BA(BN(e12bL),bewL); xR=BX(e12bR,bewR); bxR=BA(BN(e12bR),bewR)
 zL=BX(pA8L,caL1); gL=BA(pA8L,caL1); zR=BX(pA8R,caR1); gR=BA(pA8R,caR1)
 return (nbe13L|(nbe13R<<1)|(nba9L<<2)|(nba9R<<3)|(be12L<<4)|(be12R<<5)|(ncaL0<<6)|(ncaR0<<7)
         |(xL<<8)|(bxL<<9)|(xR<<10)|(bxR<<11)|(zL<<12)|(gL<<13)|(zR<<14)|(gR<<15)
         |(mRa<<16)|(mRx<<17)|(mLa<<18)|(mLx<<19)|(cRa<<20)|(cLa<<21))
def run_post16_v4(o,cs,pre,w16,b):
 u16=(w16>>b)&1
 ncaL0=(pre>>6)&1; ncaR0=(pre>>7)&1; xL=(pre>>8)&1; bxL=(pre>>9)&1; xR=(pre>>10)&1; bxR=(pre>>11)&1
 zL=(pre>>12)&1; gL=(pre>>13)&1; zR=(pre>>14)&1; gR=(pre>>15)&1
 mRa=(pre>>16)&1; mRx=(pre>>17)&1; mLa=(pre>>18)&1; mLx=(pre>>19)&1; cRa=(pre>>20)&1; cLa=(pre>>21)&1
 c0=(cs>>12)&1; c1=(cs>>13)&1; c2=(cs>>14)&1
 e12L=BX(xL,u16); nbewL=BO(bxL,BA(BN(xL),u16)); e12R=BX(xR,u16); nbewR=BO(bxR,BA(BN(xR),u16))
 a8L=BX(e12L,zL); ncaL1=BO(gL,BA(zL,e12L)); a8R=BX(e12R,zR); ncaR1=BO(gR,BA(zR,e12R))
 majR=BX(mRa,BA(mRx,a8R)); majL=BX(mLa,BA(mLx,a8L))
 chR=BX(cRa,BA(BN((o[15]>>b)&1),e12R)); chL=BX(cLa,BA(BN((o[14]>>b)&1),e12L))
 s0_,c0_=B_FA(majR,chL,BN(majL)); s1_,c1_=B_FA(s0_,BN(chR),BN((o[16]>>b)&1))
 bok=BN(BX(c0,s1_))
 sc,cc2=B_FA(c0_,c1_,c0); nc0=BX(c1,sc); h=BA(c1,sc); t=BX(c2,h); nc1=BX(t,cc2); nc2=BA(cc2,t)
 return ((pre&0x3F)|(nbewL<<6)|(nbewR<<7)|(ncaL0<<8)|(ncaL1<<9)|(ncaR0<<10)|(ncaR1<<11)
         |(nc0<<12)|(nc1<<13)|(nc2<<14)|(bok<<15))
def run_f7_exact(w):
 c6=(w>>5)&1; c9=(w>>8)&1; c10=BA((w>>9)&1,c9); c11=BO((w>>10)&1,c10); c16=(w>>15)&1
 k3=BN(BX(c6,c10)); ok=BO(c6,(w>>6)&1)
 ok=BA(ok,BO((w>>11)&1,c11)); ok=BA(ok,BO(c16,(w>>16)&1))
 ok=BA(ok,(w>>4)&1); ok=BA(ok,(w>>19)&1); ok=BA(ok,(w>>30)&1)
 ok=BA(ok,BX((w>>12)&1,(w>>23)&1)); ok=BA(ok,BN(BX((w>>22)&1,(w>>26)&1))); ok=BA(ok,BN(BX((w>>25)&1,(w>>29)&1)))
 u2 =BX(BX((w>>9)&1,(w>>20)&1),(w>>5)&1);  u3 =BX(BX((w>>10)&1,(w>>21)&1),(w>>6)&1)
 u4 =BX(BX((w>>11)&1,(w>>22)&1),(w>>7)&1); u6 =BX(BX((w>>13)&1,(w>>24)&1),(w>>9)&1)
 u7 =BX(BX((w>>14)&1,(w>>25)&1),(w>>10)&1);u8 =BX(BX((w>>15)&1,(w>>26)&1),(w>>11)&1)
 u9 =BX(BX((w>>16)&1,(w>>27)&1),(w>>12)&1);u13=BX(BX((w>>20)&1,(w>>31)&1),(w>>16)&1)
 u20=BX(BX((w>>27)&1,(w>>6)&1),(w>>23)&1); u23=BN(BX((w>>9)&1,(w>>26)&1))
 u24=BX(BX((w>>31)&1,(w>>10)&1),(w>>27)&1);u25=BX(BX((w>>0)&1,(w>>11)&1),(w>>28)&1)
 u30=BX((w>>5)&1,(w>>16)&1)
 ok=BA(ok,BN(BX(BO(u2,c9),k3))); ok=BA(ok,BN(BX(BO(u3,k3),c11))); ok=BA(ok,BO(u4,c11))
 ok=BA(ok,BN(BX(BO(u6,BN(c9)),BN(c10)))); ok=BA(ok,BN(BX(BA(u7,BN(c10)),BN(c11))))
 ok=BA(ok,BN(BX(BO(u8,BN(c11)),c16))); ok=BA(ok,BO(u9,c16)); ok=BA(ok,BO(u13,c16)); ok=BA(ok,BO(u20,c6))
 ok=BA(ok,BN(BX(BA(u23,c9),c10))); ok=BA(ok,BN(BX(BO(u24,c10),c11))); ok=BA(ok,BO(u25,c11))
 ok=BA(ok,BN(BX(BO(u30,BN(c16)),c6)))
 return ok
def run_trial(sb,ti):
 st=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
 nchk=8 if ti==0 else 2
 bad=0; g_p17v4=0; g_p16v4=0; g_slv4=0; g_lfsr5=0; g_i16=0; g_i25=0; g_i26=0; g_i27=0; g_u16=0; g_k23=0; g_f7=0; g_p12=0
 lf=1
 for step in range(1,32):
  G[0]=0; nb=BX((lf>>4)&1,(lf>>2)&1); lf=((lf<<1)&0x1E)|nb; g_lfsr5=G[0]
  if step<31 and lf==1:bad+=1
 if lf!=1:bad+=1
 for idx in range(nchk):
  o=[]
  for _ in range(17):st,z=r64(st); o.append(z&M32)
  st,z=r64(st); cs=(z&0xFFF)|((z%5)<<12)
  st,z2=r64(st); w16=z2&M32; w17=(z2>>32)&M32
  G[0]=0; pcs=run_pre_cs(o,cs,4); pre=run_pre17_cs(o,cs,pcs,w17,4); g_p17v4=G[0]
  G[0]=0; res=run_post16_v4(o,cs,pre,w16,4); g_p16v4=G[0]; g_slv4=g_p17v4+g_p16v4
  if (res&0x3F)!=(pre&0x3F) or (((res>>14)&1) and ((res>>13)&1)):bad+=1
  x16=w16&0xFFFF; x25=w16&0x1FFFFFF; x26=w17&0x3FFFFFF; x27=w17&0x7FFFFFF
  G[0]=0; y16=B_INC(x16,16); g_i16=G[0]
  if y16!=((x16+1)&0xFFFF):bad+=1
  G[0]=0; y25=B_INC(x25,25); g_i25=G[0]
  if y25!=((x25+1)&0x1FFFFFF):bad+=1
  G[0]=0; y26=B_INC(x26,26); g_i26=G[0]
  if y26!=((x26+1)&0x3FFFFFF):bad+=1
  G[0]=0; y27=B_INC(x27,27); g_i27=G[0]
  if y27!=((x27+1)&0x7FFFFFF):bad+=1
  G[0]=0; u16r=B_ADDU16(w16,w17&0xFFFF); g_u16=G[0]
  if u16r!=((w16+(w17&0xFFFF))&M32):bad+=1
  G[0]=0
  for K in K23:
   if B_ADDK(w16,K)!=((w16+K)&M32):bad+=1
  g_k23=G[0]
  wf7=W7_WIT if idx==0 else w16
  G[0]=0; f7b=run_f7_exact(wf7); g_f7=G[0]
  if f7b!=int(((s0((wf7+DW7)&M32)-s0(wf7))&M32)==NEG_DW15):bad+=1
  G[0]=0; hm=0; anyb=0; am=w17&0xFFF; ob=1
  for i in range(12):
   bi=BA((w16>>i)&1,(am>>i)&1); hm|=bi<<i; anyb=bi if i==0 else BO(anyb,bi)
  anyb=BA(anyb,ob); g_p12=G[0]
  if hm!=(w16&am) or anyb!=int(hm!=0):bad+=1
 for vec in VEC28:
  G[0]=0; w=0xA5A55A5A; res=w
  for k in range(32):
   if (vec>>k)&1:bit=BX((w>>k)&1,1); res=(res&~(1<<k))|(bit<<k)
  if G[0]>4 or res!=(w^vec):bad+=1
 k6_ok=0
 for j in range(64):
  w18=RW18
  for k in range(6):
   if (j>>k)&1:w18^=B6[k]
  dw=w18^RW18
  if ((dw&~K6_SUP)==0 and (((dw>>4)^(dw>>23))&1)==0 and (((dw>>2)^(dw>>21))&1)==0 and (((dw>>2)^(dw>>30))&1)==0):k6_ok+=1
 if not (((s0((W7_WIT+DW7)&M32)-s0(W7_WIT))&M32)==NEG_DW15 and run_f7_exact(W7_WIT)==1):bad+=1
 c32=sb[:32] if len(sb)>=32 else hashlib.sha256(sb+EID).digest()
 m0=c32+struct.pack(">8I",0x52343356,0x35435452,0,0,0,0,0,0)
 ctr_ones=0
 for ctr in range(32 if ti==0 else 4):
  msg=m0+struct.pack(">8I",ctr,0,0,0,0,0,0,0)
  ctr_ones+=bin(int.from_bytes(hashlib.sha256(msg).digest(),"big")).count("1")
 ctr_rng_ok=int(ctr_ones>3500 and ctr_ones<4700 if ti==0 else ctr_ones>350 and ctr_ones<674)
 return {"kat_bad":bad,"g_p17v4":g_p17v4,"g_p16v4":g_p16v4,"g_slv4":g_slv4,"g_lfsr5":g_lfsr5,
   "g_i16":g_i16,"g_i25":g_i25,"g_i26":g_i26,"g_i27":g_i27,"g_u16":g_u16,"g_k43_23":g_k23,
   "g_f7":g_f7,"g_p12":g_p12,"k6_valid":k6_ok,"ctr_rng_ok":ctr_rng_ok}
def main():
 pl=json.loads(sys.stdin.read())
 out=[{"trial":int(tr.get("trial",tr.get("trial_index",0))),
   "message_a_hex":None,"message_b_hex":None,
   "observations":run_trial(bytes.fromhex(str(tr["seed"])),int(tr.get("trial",tr.get("trial_index",0))))}
   for tr in pl.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
