import base64,hashlib,json,struct,sys,zlib
M32=0xFFFFFFFF;B31=0x80000000;F4=0xFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
RCA=0x0B4D133C;RCE=0x8AA5001A;RAPM=0xA2140240;RW16=0x9ED25B84;RW15L=0x1F3FF5E3;RW14L=0xC55E8033
DW15=0xEEFFE000;DW14=0x05FE0000;DW13=0x803BC080;DW12=0xFF17F0A2;DW11=0xFFE03000;DW10=0xF3FBBA58;DW9=0x400181BF;DW4=0x7FC43F80
CXA=0xA2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;E1_19=0x20040200;DE18=0x7FFFFE00
IMG=(0x00205000,0x001FD000,0x00203000,0x001FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
_S7B=zlib.decompress(base64.b64decode("eNoBDALz/ZgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpLC/KdD4W6HcHDioXWWm8y0pU02KOnULrkz9TiyIcWdOf7RsbNphBRgnVYFJD8mFipVSo4nYUNyU92FOSv82QUwBTx8ziuFwuGknurC+ydWiGjPvvIBQevc6YQUYOX5cCLzSSejGlIPCJqJcQeIsSTgEGIwkBPrUif017BVyVCtBadwhT9+SZf06xyL5WiMFmCINzflrFMcWrnSh4mJfEBlotlUHVYvoWWI0ogMun8U2Zl/yIFwZosAfQmWYYVbajfojBZgmV/IkAjwBLfSKaaKq8z/lvFiTy9bi15xuTJlekyeoEv/kQqb2x22Px8ir5nth5g4aYRQYP+xCoqLDw1u8ya/wMpT1YtzuJv1L/AaqkAFVoqCIC26Oip+82rQxJZx8fE3/nyJa+mEUGB7jeR15VER6S14AhXybIaa3dZCuc70FUliMbT2TYXsx5Jd6oouMzxTKfwdcMhvL1pojFJgULREiYvS6Xd3CA6Q19wAkw=="))
K40=struct.unpack_from("<40I",_S7B,0);_S7P=tuple(struct.unpack_from("<13I",_S7B,160+52*i) for i in range(7))
S7=tuple(((p[0],p[1],p[2],p[3],42238192,p[4],p[5],p[6],p[7],p[8],901634895,1059928547,p[9],443043669,3311304755,524285411),(p[0],p[1],p[2],p[3],2185805936,p[4],p[10],p[11],p[12],(p[8]+DW9)&M32,700028327,1057843683,(p[9]+DW12)&M32,2594443221,3411836979,239064547)) for p in _S7P)
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def CH(e,f,g): return (e&f)^((~e&M32)&g)
def MAJ(a,b,c): return (a&b)^(a&c)^(b&c)
def ds0a(w,d): return (s0((w+d)&M32)-s0(w))&M32
def ds1a(w,d): return (s1((w+d)&M32)-s1(w))&M32
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M32;t2=(S0(a)+MAJ(a,b,c))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32)
 st=list(cv)
 for r in range(40): st=list(stp(st,W[r],K40[r]))
 return tuple((cv[i]+st[i])&M32 for i in range(8))
def v7():
 ok=0
 for wl,wr in S7:
  ML,MR=list(wl),list(wr)
  for t in range(16,40):
   ML.append((s1(ML[t-2])+ML[t-7]+s0(ML[t-15])+ML[t-16])&M32)
   MR.append((s1(MR[t-2])+MR[t-7]+s0(MR[t-15])+MR[t-16])&M32)
  if ([t for t in range(40) if ML[t]!=MR[t]]==[4,6,7,8,9,10,11,12,13,14,15,16,25] and ((MR[16]-ML[16])&M32)==B31 and ((MR[25]-ML[25])&M32)==B31 and ML[5]==MR[5] and ds0a(ML[4],DW4)==((-DW12)&M32) and ds0a(ML[16],B31)==((-DW15)&M32) and ds1a(ML[16],B31)==((-DW11)&M32)): ok+=1
 return ok
def gf2_rank(rows):
 bs=[]
 for v in rows:
  for b in bs: v=min(v,v^b)
  if v: bs.append(v);bs.sort(reverse=True)
 return len(bs)
def prove_f25_f16():
 lin_ok=1 if (s1(B31)==0x00205000 and s0(B31)==0x11002000 and all(s1(1<<j)==s1((1<<j)^B31)^0x00205000 for j in range(32))) else 0
 r_s1=[sum(((s1(1<<j)>>b)&1)<<j for j in range(32)) for b in (21,14,12)]
 r_s0=[sum(((s0(1<<j)>>b)&1)<<j for j in range(32)) for b in (28,24,13)]
 rk3=gf2_rank(r_s1);rk6=gf2_rank(r_s1+r_s0)
 imgs=set()
 for b21 in (0,1):
  for b14 in (0,1):
   for b12 in (0,1): imgs.add((((1-2*b21)<<21)+((1-2*b14)<<14)+((1-2*b12)<<12))&M32)
 img_ok=1 if (len(imgs)==8 and imgs==set(IMG)) else 0
 return rk3,rk6,(1 if (lin_ok and rk3==3 and rk6==6 and img_ok) else 0)
def bw(a,b,c,d,e,f,g,h,C1,C2,E1,E2,R):
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,(~e)&M32,g&h,(~g)&M32;q=1<<32;M64=(1<<64)-1
 for _ in range(32):
  El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
  M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2))
  b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4
  A0=M1^(X1&(0xFF00^((-b1)&F4)));B0=K2^(Z2&(0xAAAA^((-d2)&F4)))
  C0=(~(M2^(X2&(0xF0F0^((-b2)&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^((-d1)&F4)))))&F4;nx=0
  for u,A,B,C,D in ((0,A0,B0,C0,D0),(1,A0^X1,B0^Z2,C0^X2,D0^Z1)):
   p1,g1,p2,g2=A^B,A&B,C^D,C&D;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
   po=s^br;gs=((~s)&F4)&br;t1=k1^gs;t2=k2^(((~k1)&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M32))|o
   u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
   n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
   for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
    if u==0:
     if not fl: n=(n|(n>>sh))&mk
    elif fl: n=((n|(n<<sh))&(mk<<sh))&M64
   nx|=n
  if not nx: return 0
  q=nx;m1>>=1;x1>>=1;m2>>=1;x2>>=1;c1>>=1;e1>>=1;c2>>=1;e2>>=1;C1>>=1;C2>>=1;E1>>=1;E2>>=1;R>>=1
 return 1
def _bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-(S0(b)+MAJ(b,c,d)))&M32;return t,(e-t)&M32,(t-S1(f)-CH(f,g,h)-k-w)&M32
def chk(sh):
 raw=hashlib.shake_256(bytes.fromhex(sh)).digest(88);ws=[int.from_bytes(raw[4*i:4*i+4],"big") for i in range(22)]
 b0=ws[:16];st15=list(IV)
 for r in range(15): st15=list(stp(st15,b0[r],K40[r]))
 W=list(b0);st=list(stp(st15,W[15],K40[15]))
 for r in range(16,40): W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M32);st=list(stp(st,W[r],K40[r]))
 hok=1 if tuple((IV[i]+st[i])&M32 for i in range(8))==c40(IV,b0) else 0
 u0,u1,u2,u3,u4,u5=ws[16:22];sw=s1(u0)
 flok=1 if (ds1a(u0,B31)==((((1-2*((sw>>21)&1))<<21)+((1-2*((sw>>14)&1))<<14)+((1-2*((sw>>12)&1))<<12))&M32) and ds1a(u0,B31) in IMG) else 0
 A16=(RCA+RW16)&M32;E16=(RCE+RW16)&M32;A15=(u0&(~CXA&M32))|RAPM
 db=u1&(~MA19&M32);AL14=db|A1_19;AR14=db|A2_19;gb=u2&(~ME20&M32);EL15=gb|E1_20;ER15=gb|E2_20
 hb=u3&(~ME19&M32);EL14=hb|E1_19;ER14=hb;ER13=u4;EL13=(ER13+DE18)&M32;AL13=u5;AR13=AL13^B31
 t2L=(S0(A16)+MAJ(A16,A15,AL14))&M32;t2R=(S0(A16)+MAJ(A16,A15,AR14))&M32
 sL=stp((A16,A15,AL14,AL13,E16,EL15,EL14,EL13),ws[0],K40[17]);sR=stp((A16,A15,AR14,AR13,E16,ER15,ER14,ER13),ws[0],K40[17])
 cok=1 if (t2L==t2R and (((sL[4]-sL[0])&M32)^((sR[4]-sR[0])&M32))==B31) else 0
 _,AL12,EL12=_bk(A16,A15,AL14,AL13,E16,EL15,EL14,EL13,RW16,K40[16]);_,AR12,ER12=_bk(A16,A15,AR14,AR13,E16,ER15,ER14,ER13,(RW16+B31)&M32,K40[16])
 _,AL11,EL11=_bk(A15,AL14,AL13,AL12,EL15,EL14,EL13,EL12,RW15L,K40[15]);_,AR11,ER11=_bk(A15,AR14,AR13,AR12,ER15,ER14,ER13,ER12,(RW15L+DW15)&M32,K40[15])
 _,AL10,EL10=_bk(AL14,AL13,AL12,AL11,EL14,EL13,EL12,EL11,RW14L,K40[14]);_,AR10,ER10=_bk(AR14,AR13,AR12,AR11,ER14,ER13,ER12,ER11,(RW14L+DW14)&M32,K40[14])
 _,AL9,EL9b=_bk(AL13,AL12,AL11,AL10,EL13,EL12,EL11,EL10,0,K40[13]);_,AR9,ER9b=_bk(AR13,AR12,AR11,AR10,ER13,ER12,ER11,ER10,DW13,K40[13])
 T12L=(AL12-(S0(AL11)+MAJ(AL11,AL10,AL9)))&M32;T12R=(AR12-(S0(AR11)+MAJ(AR11,AR10,AR9)))&M32;AL8=(EL12-T12L)&M32;AR8=(ER12-T12R)&M32
 T11L=(AL11-(S0(AL10)+MAJ(AL10,AL9,AL8)))&M32;T11R=(AR11-(S0(AR10)+MAJ(AR10,AR9,AR8)))&M32;AL7=(EL11-T11L)&M32;AR7=(ER11-T11R)&M32
 tL=(AL10-(S0(AL9)+MAJ(AL9,AL8,AL7)))&M32;tR=(AR10-(S0(AR9)+MAJ(AR9,AR8,AR7)))&M32;AL6=(EL10-tL)&M32;AR6=(ER10-tR)&M32
 T9L=(AL9-(S0(AL8)+MAJ(AL8,AL7,AL6)))&M32;T9R=(AR9-(S0(AR8)+MAJ(AR8,AR7,AR6)))&M32;T8Lb=(AL8-S0(AL7))&M32;T8Rb=(AR8-S0(AR7))&M32
 C8Lb=(T12L-S1(EL11)-K40[12])&M32;C8Rb=(T12R-S1(ER11)-K40[12])&M32;rhs13=(DW4-(C8Rb-C8Lb-DW12)+(T8Rb-T8Lb))&M32
 eh=bw(AR7,AR6,AL7,AL6,ER11,ER10,EL11,EL10,(ER9b-T9R)&M32,(EL9b-T9L)&M32,ER9b,EL9b,rhs13)
 return hok,cok,eh,flok
def v11_chk():
 gb=(0x80,0x20801,0x440000,0x840801,0x40040a05);w=0x20108e6c;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  y=(ds0a(w,DW12)+DW11)&M32
  if any(((y+im)&M32)==0 for im in IMG): fs.add(w)
 gok=1 if len(fs)==32 else 0;M64=(1<<64)-1
 def sm(x):
  z=(x+0x9E3779B97F4A7C15)&M64;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return (z^(z>>31))&M64
 A16=(RCA+RW16)&M32;E16=(RCE+RW16)&M32;wok=0
 for sd,tid,w13,w12 in ((0x20261226401104,16717665576,0x8d7a6174,0x201286ed),(0x20261226401104,16717665576,0xad7a6174,0x201286ed),(0x20261226401104,1420822142953,0x6ef2de63,0x60508469)):
  bs=sd^((tid*0xD1B54A32D192ED03)&M64);r0,r1,r2=sm((bs+1)&M64),sm((bs+2)&M64),sm((bs+3)&M64)
  u=[r0&M32,(r0>>32)&M32,r1&M32,(r1>>32)&M32,r2&M32,(r2>>32)&M32]
  A15=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb_=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32)
  sL=[A16,A15,db|A1_19,u[5],E16,gb_|E1_20,hb|E1_19,(u[4]+DE18)&M32];sR=[A16,A15,db|A2_19,u[5]^B31,E16,gb_|E2_20,hb,u[4]]
  AL=[sL[3],sL[2],sL[1],sL[0]];AR=[sR[3],sR[2],sR[1],sR[0]];EL=[sL[7],sL[6],sL[5],sL[4]];ER=[sR[7],sR[6],sR[5],sR[4]];TL={};TR={}
  for r,wl,wr in ((16,RW16,(RW16+B31)&M32),(15,RW15L,(RW15L+DW15)&M32),(14,RW14L,(RW14L+DW14)&M32),(13,w13,(w13+DW13)&M32),(12,w12,(w12+DW12)&M32),(11,0,0),(10,0,0),(9,0,0),(8,0,0)):
   TL[r],al,el=_bk(AL[3],AL[2],AL[1],AL[0],EL[3],EL[2],EL[1],EL[0],wl,K40[r]);AL.insert(0,al);EL.insert(0,el)
   TR[r],ar,er=_bk(AR[3],AR[2],AR[1],AR[0],ER[3],ER[2],ER[1],ER[0],wr,K40[r]);AR.insert(0,ar);ER.insert(0,er)
  T7L=(AL[3]-S0(AL[2])-MAJ(AL[2],AL[1],AL[0]))&M32;T7R=(AR[3]-S0(AR[2])-MAJ(AR[2],AR[1],AR[0]))&M32
  C7L=(TL[11]-S1(EL[6])-CH(EL[6],EL[5],EL[4])-K40[11])&M32;C7R=(TR[11]-S1(ER[6])-CH(ER[6],ER[5],ER[4])-K40[11])&M32
  SL=(AL[7],AL[6],AL[5],AL[4],EL[7],EL[6],EL[5],EL[4]);SR=(AR[7],AR[6],AR[5],AR[4],ER[7],ER[6],ER[5],ER[4])
  for r,wl,wr in ((12,w12,(w12+DW12)&M32),(13,w13,(w13+DW13)&M32),(14,RW14L,(RW14L+DW14)&M32),(15,RW15L,(RW15L+DW15)&M32),(16,RW16,(RW16+B31)&M32)):
   SL=stp(SL,wl,K40[r]);SR=stp(SR,wr,K40[r])
  if ((ds0a(w13,DW13)+DW12)&M32)==0 and (w12 in fs) and ((AR[0]-AL[0])&M32)==DW4 and ((C7R-T7R-DW11)-(C7L-T7L))&M32==0 and SL==tuple(sL) and SR==tuple(sR): wok+=1
 def _xb(fr):
  k=ti=0
  for sp in range(32):
   if sp in fr: ti+=2*(1<<k)
   else: ti+=3*(1<<k);k+=1
  return ti+(1<<k)
 bp=_xb({7,8,12,14,18,19,20,22,23,25,26,27,28,30,31})+_xb({7,8,9,12,13,14,18,19,20,22,23,24,25,26,27,30,31});xr5=_xb({7,14,18,22,31})
 tc=480e6-16*13040740.0;tu=160e6
 return gok,wok,bp,xr5,round(tc*tc/(2*(bp*16*13040740.0+bp*tc/3)),3),round(tu*tu/(2*(bp*320e6+bp*tu/3)),3)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=it["trial"];hok,cok,eh,flok=chk(it["seed"])
  obs={"hoist_ok":hok,"core17_ok":cok,"eq13_hit":eh,"f25_linear_law_ok":flok}
  if idx==0:
   s7=v7();rk3,rk6,fok=prove_f25_f16();gok,wok,bp,xr5,bc,bu=v11_chk()
   obs["sched7_fips40_ok"]=s7;obs["f25_gf2_rank"]=rk3;obs["f16_gf2_rank"]=rk6;obs["f25_partition_ok"]=fok
   obs["f12_gray32_ok"]=gok;obs["w46_full32_ok"]=wok;obs["b_prime_max"]=bp;obs["r5_dfs_max_it"]=xr5;obs["bern_tr_cal"]=bc;obs["bern_tr_ub"]=bu
   obs["all_kat_ok"]=1 if (hok==1 and cok==1 and flok==1 and s7==7 and fok==1 and gok==1 and wok==3 and bp==2197754 and xr5==806502653 and bu>=15.5) else 0
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
