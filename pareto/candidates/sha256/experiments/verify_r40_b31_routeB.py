import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000;F4=0xFFFF;N=(1<<64)-1
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
IV=_u("6a09e667bb67ae853c6ef372a54ff53a510e527f9b05688c1f83d9ab5be0cd19")
RCA,RCE,RAPM,RW16,RW15L,RW14L=0x0B4D133C,0x8AA5001A,0xA2140240,0x9ED25B84,0x1F3FF5E3,0xC55E8033
DW15,DW14,DW13,DW12,DW11,DW10,DW9,DW4=0xEEFFE000,0x05FE0000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF3FBBA58,0x400181BF,0x7FC43F80
CXA,MA19,A1,A2,ME20,E1,E2,ME19,DE18=0xA2140240,0x22140240,0x02000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
_B=zlib.decompress(base64.b64decode("eNoBDALz/ZgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpLC/KdD4W6HcHDioXWWm8y0pU02KOnULrkz9TiyIcWdOf7RsbNphBRgnVYFJD8mFipVSo4nYUNyU92FOSv82QUwBTx8ziuFwuGknurC+ydWiGjPvvIBQevc6YQUYOX5cCLzSSejGlIPCJqJcQeIsSTgEGIwkBPrUif017BVyVCtBadwhT9+SZf06xyL5WiMFmCINzflrFMcWrnSh4mJfEBlotlUHVYvoWWI0ogMun8U2Zl/yIFwZosAfQmWYYVbajfojBZgmV/IkAjwBLfSKaaKq8z/lvFiTy9bi15xuTJlekyeoEv/kQqb2x22Px8ir5nth5g4aYRQYP+xCoqLDw1u8ya/wMpT1YtzuJv1L/AaqkAFVoqCIC26Oip+82rQxJZx8fE3/nyJa+mEUGB7jeR15VER6S14AhXybIaa3dZCuc70FUliMbT2TYXsx5Jd6oouMzxTKfwdcMhvL1pojFJgULREiYvS6Xd3CA6Q19wAkw=="))
K=struct.unpack_from("<40I",_B,0)
S7=tuple(((p[0],p[1],p[2],p[3],42238192,p[4],p[5],p[6],p[7],p[8],901634895,1059928547,p[9],443043669,3311304755,524285411),(p[0],p[1],p[2],p[3],2185805936,p[4],p[10],p[11],p[12],(p[8]+DW9)&M,700028327,1057843683,(p[9]+DW12)&M,2594443221,3411836979,239064547)) for p in (struct.unpack_from("<13I",_B,160+52*i) for i in range(7)))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g)
MJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(st,w,k):
 a,b,c,d,e,f,g,h=st;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(a,b,c,d,e,f,g,h,w,k):
 t=(a-S0(b)-MJ(b,c,d))&M;return t,(e-t)&M,(t-S1(f)-CH(f,g,h)-k-w)&M
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40): s=stp(s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def v7():
 ok=0
 for wl,wr in S7:
  L,R=list(wl),list(wr)
  for t in range(16,40): L.append((s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16])&M);R.append((s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16])&M)
  ok+=int([t for t in range(40) if L[t]!=R[t]]==[4,6,7,8,9,10,11,12,13,14,15,16,25] and ((R[16]-L[16])&M)==D and ((R[25]-L[25])&M)==D and L[5]==R[5] and d0a(L[4],DW4)==(-DW12&M) and d0a(L[16],D)==(-DW15&M) and d1a(L[16],D)==(-DW11&M))
 return ok
def rk(rows):
 bs=[]
 for v in rows:
  for b in bs: v=min(v,v^b)
  if v: bs.append(v);bs.sort(reverse=True)
 return len(bs)
def pf25():
 lo=s1(D)==0x205000 and s0(D)==0x11002000 and all(s1(1<<j)==s1((1<<j)^D)^0x205000 for j in range(32))
 r1=[sum(((s1(1<<j)>>b)&1)<<j for j in range(32)) for b in (21,14,12)]
 r0=[sum(((s0(1<<j)>>b)&1)<<j for j in range(32)) for b in (28,24,13)]
 k3,k6=rk(r1),rk(r1+r0)
 im={(((1-2*a)<<21)+((1-2*b)<<14)+((1-2*c)<<12))&M for a in (0,1) for b in (0,1) for c in (0,1)}
 return k3,k6,int(lo and k3==3 and k6==6 and im==set(IMG))
def bw(a,b,c,d,e,f,g,h,C1,C2,E1,E2,R):
 m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,~e&M,g&h,~g&M;q=1<<32
 for _ in range(32):
  El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000)
  M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2))
  b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4
  A0=M1^(X1&(0xFF00^(-b1&F4)));B0=K2^(Z2&(0xAAAA^(-d2&F4)))
  C0=(~(M2^(X2&(0xF0F0^(-b2&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^(-d1&F4)))))&F4;nx=0
  for u,A,B,C,D_ in ((0,A0,B0,C0,D0),(1,A0^X1,B0^Z2,C0^X2,D0^Z1)):
   p1,g1,p2,g2=A^B,A&B,C^D_,C&D_;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2))
   po=s^br;gs=(~s&F4)&br;t1=k1^gs;t2=k2^((~k1&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M))|o
   u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
   n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
   for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
    if u==0:
     if not fl: n=(n|(n>>sh))&mk
    elif fl: n=((n|(n<<sh))&(mk<<sh))&N
   nx|=n
  if not nx: return 0
  q=nx;m1>>=1;x1>>=1;m2>>=1;x2>>=1;c1>>=1;e1>>=1;c2>>=1;e2>>=1;C1>>=1;C2>>=1;E1>>=1;E2>>=1;R>>=1
 return 1
def mk_s17(u):
 A16,E16=(RCA+RW16)&M,(RCE+RW16)&M;A15=(u[0]&~CXA&M)|RAPM;db=u[1]&~MA19&M;gb=u[2]&~ME20&M;hb=u[3]&~ME19&M
 return (A16,A15,db|A1,u[5],E16,gb|E1,hb|ME19,(u[4]+DE18)&M),(A16,A15,db|A2,u[5]^D,E16,gb|E2,hb,u[4])
def chk(sh):
 ws=struct.unpack(">22I",hashlib.shake_256(bytes.fromhex(sh)).digest(88));b0=ws[:16];s15=IV
 for r in range(15): s15=stp(s15,b0[r],K[r])
 W=list(b0);st=stp(s15,W[15],K[15])
 for r in range(16,40): W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M);st=stp(st,W[r],K[r])
 hok=int(tuple((IV[i]+st[i])&M for i in range(8))==c40(IV,b0))
 u=ws[16:];sw=s1(u[0]);d1=d1a(u[0],D)
 flok=int(d1==((((1-2*((sw>>21)&1))<<21)+((1-2*((sw>>14)&1))<<14)+((1-2*((sw>>12)&1))<<12))&M) and d1 in IMG)
 sL0,sR0=mk_s17(u);t2L=(S0(sL0[0])+MJ(*sL0[:3]))&M;t2R=(S0(sR0[0])+MJ(*sR0[:3]))&M
 sL=stp(sL0,ws[0],K[17]);sR=stp(sR0,ws[0],K[17])
 cok=int(t2L==t2R and (((sL[4]-sL[0])&M)^((sR[4]-sR[0])&M))==D)
 AL=[sL0[3],sL0[2],sL0[1],sL0[0]];AR=[sR0[3],sR0[2],sR0[1],sR0[0]];EL=[sL0[7],sL0[6],sL0[5],sL0[4]];ER=[sR0[7],sR0[6],sR0[5],sR0[4]];TL={};TR={}
 for r,wl,wr in ((16,RW16,(RW16+D)&M),(15,RW15L,(RW15L+DW15)&M),(14,RW14L,(RW14L+DW14)&M),(13,0,DW13),(12,0,0),(11,0,0),(10,0,0),(9,0,0)):
  TL[r],al,el=bk(AL[3],AL[2],AL[1],AL[0],EL[3],EL[2],EL[1],EL[0],wl,K[r]);AL.insert(0,al);EL.insert(0,el)
  TR[r],ar,er=bk(AR[3],AR[2],AR[1],AR[0],ER[3],ER[2],ER[1],ER[0],wr,K[r]);AR.insert(0,ar);ER.insert(0,er)
 T8L,T8R=(AL[3]-S0(AL[2]))&M,(AR[3]-S0(AR[2]))&M;C8L,C8R=(TL[12]-S1(EL[6])-K[12])&M,(TR[12]-S1(ER[6])-K[12])&M
 rhs13=(DW4-(C8R-C8L-DW12)+(T8R-T8L))&M
 eh=bw(AR[2],AR[1],AL[2],AL[1],ER[6],ER[5],EL[6],EL[5],(ER[4]-TR[9])&M,(EL[4]-TL[9])&M,ER[4],EL[4],rhs13)
 return hok,cok,eh,flok
def v11c():
 gb=(0x80,0x20801,0x440000,0x840801,0x40040a05);w=0x20108e6c;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  y=(d0a(w,DW12)+DW11)&M
  if any(((y+im)&M)==0 for im in IMG): fs.add(w)
 gok=int(len(fs)==32);wok=0
 def sm(x):
  z=(x+0x9E3779B97F4A7C15)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return (z^(z>>31))&N
 for sd,tid,w13,w12 in ((0x20261226401104,16717665576,0x8d7a6174,0x201286ed),(0x20261226401104,16717665576,0xad7a6174,0x201286ed),(0x20261226401104,1420822142953,0x6ef2de63,0x60508469),(0x20261226401201,1025466085993,0x44d2d226,0x20d28e6c)):
  bs=sd^((tid*0xD1B54A32D192ED03)&N);r0,r1,r2=sm((bs+1)&N),sm((bs+2)&N),sm((bs+3)&N)
  sL,sR=mk_s17((r0&M,(r0>>32)&M,r1&M,(r1>>32)&M,r2&M,(r2>>32)&M))
  AL=[sL[3],sL[2],sL[1],sL[0]];AR=[sR[3],sR[2],sR[1],sR[0]];EL=[sL[7],sL[6],sL[5],sL[4]];ER=[sR[7],sR[6],sR[5],sR[4]];TL={};TR={}
  for r,wl,wr in ((16,RW16,(RW16+D)&M),(15,RW15L,(RW15L+DW15)&M),(14,RW14L,(RW14L+DW14)&M),(13,w13,(w13+DW13)&M),(12,w12,(w12+DW12)&M),(11,0,0),(10,0,0),(9,0,0),(8,0,0)):
   TL[r],al,el=bk(AL[3],AL[2],AL[1],AL[0],EL[3],EL[2],EL[1],EL[0],wl,K[r]);AL.insert(0,al);EL.insert(0,el)
   TR[r],ar,er=bk(AR[3],AR[2],AR[1],AR[0],ER[3],ER[2],ER[1],ER[0],wr,K[r]);AR.insert(0,ar);ER.insert(0,er)
  T7L,T7R=(AL[3]-S0(AL[2])-MJ(AL[2],AL[1],AL[0]))&M,(AR[3]-S0(AR[2])-MJ(AR[2],AR[1],AR[0]))&M
  C7L,C7R=(TL[11]-S1(EL[6])-CH(EL[6],EL[5],EL[4])-K[11])&M,(TR[11]-S1(ER[6])-CH(ER[6],ER[5],ER[4])-K[11])&M
  SL=(AL[7],AL[6],AL[5],AL[4],EL[7],EL[6],EL[5],EL[4]);SR=(AR[7],AR[6],AR[5],AR[4],ER[7],ER[6],ER[5],ER[4])
  for r,wl,wr in ((12,w12,(w12+DW12)&M),(13,w13,(w13+DW13)&M),(14,RW14L,(RW14L+DW14)&M),(15,RW15L,(RW15L+DW15)&M),(16,RW16,(RW16+D)&M)):
   SL=stp(SL,wl,K[r]);SR=stp(SR,wr,K[r])
  wok+=int(((d0a(w13,DW13)+DW12)&M)==0 and w12 in fs and ((AR[0]-AL[0])&M)==DW4 and ((C7R-T7R-DW11)-(C7L-T7L))&M==0 and SL==sL and SR==sR)
 def xb(fr):
  k=ti=0
  for sp in range(32):
   if sp in fr: ti+=2<<k
   else: ti+=3<<k;k+=1
  return ti+(1<<k)
 bp=xb({7,8,12,14,18,19,20,22,23,25,26,27,28,30,31})+xb({7,8,9,12,13,14,18,19,20,22,23,24,25,26,27,30,31});xr5=xb({7,14,18,22,31})
 tc=1280000000.0-824587453.65625;tu=1280000000.0-853198263.0936049
 return gok,wok,bp,xr5,round(tc*tc/(2*(bp*824587453.65625+bp*tc/3)),3),round(tu*tu/(2*(bp*853198263.0936049+bp*tu/3)),3)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=it["trial"];hok,cok,eh,flok=chk(it["seed"])
  obs={"hoist_ok":hok,"core17_ok":cok,"eq13_hit":eh,"f25_linear_law_ok":flok}
  if idx==0:
   s7=v7();k3,k6,fok=pf25();gok,wok,bp,xr5,bc,bu=v11c()
   obs.update({"sched7_fips40_ok":s7,"f25_gf2_rank":k3,"f16_gf2_rank":k6,"f25_partition_ok":fok,"f12_gray32_ok":gok,"w46_full32_ok":wok,"b_prime_max":bp,"r5_dfs_max_it":xr5,"bern_tr_cal":bc,"bern_tr_ub":bu,"all_kat_ok":int(hok==1 and cok==1 and flok==1 and s7==7 and fok==1 and gok==1 and wok==4 and bp==2197754 and xr5==806502653 and bu>=41.0)})
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
