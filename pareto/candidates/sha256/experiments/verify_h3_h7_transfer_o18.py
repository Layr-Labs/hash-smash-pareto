import hashlib,json,math,struct,sys
M=0xFFFFFFFF
K=tuple(int((p**(1/3)%1)*(1<<32)) for p in [n for n in range(2,170) if all(n%d for d in range(2,n))][:39])
bn,bN,bo,bO,aW,bp,bz=0xfcccee0e,0x7cccee4e,0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15
bP,bQ,aX,bR,aH,bq,aI,bs=0x907c348b,0x907c34a3,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
bS,bT,bU,bA=0xe0040000,0x2013fe40,0x00100040,0x7856f806
cu,bu,bV,aY=0xebfbc9a8,0x06020000,0x80000000,0x00203000
bL=(0xf77ffbee,0xf77ffbf2,0xf77ffbfe,0xf77ffc02,0xf77ffc0e,0xf7800bf6,0xf7800bfa,0xf7800c06,0xf7800c0a,0xf7fffbf0,0xf7fffbf4,0xf7fffc00,0xf7fffc04,0xf8000bec,0xf8000bf8,0xf8000bfc,0xf8000c08,0xf8000c0c,)
aV=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in bL for k in range(4))
cd=tuple(x for d in aV for x in (d,(d-0x00200000)&M))
bM=tuple((d^s,c) for d,c in ((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304),(0x3ffd8441,5586944),(0x3ffe8441,5586944),(0x3ffd7c41,5570560),(0x3ffe7c41,5570560),(0x40017bc1,4456448),(0x400183c1,4456448),(0x40027bc1,4456448),(0x400283c1,4456448),) for s in (0,0x80000000))
R= lambda x,n:((x>>n)|(x<<(32-n)))&M
S0= lambda x:R(x,2)^R(x,13)^R(x,22)
S1= lambda x:R(x,6)^R(x,11)^R(x,25)
s0= lambda x:R(x,7)^R(x,18)^(x>>3)
s1= lambda x:R(x,17)^R(x,19)^(x>>10)
ch= lambda x,y,z:((x&y)^((~x&M)&z))&M
mj= lambda x,y,z:((x&y)^(x&z)^(y&z))&M
def an(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K[r]+w)&M
 t2=(S0(a)+by(a,b,c))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
by=mj
def bK(d):
 return (((bz+d)&M,aW,bo,bn,(aI+d)&M,aH,aX,bP),((bz+d)&M,bp,bO,bN,(bs+d)&M,bq,bR,bQ),)
def aw(d):
 al,el,er=(bz+d)&M,(aI+d)&M,(bs+d)&M
 aJ=(bA+(S1(el)-S1(aI))+(ch(el,aH,aX)-ch(aI,aH,aX)))&M
 bB=(S0(al)+mj(al,aW,bo)-bn)&M
 return al,el,er,aJ,bB
def am(w18,d):
 al,el,er,aJ,bB=aw(d)
 bW=(aJ+w18)&M
 aZ=(aJ+bB+w18)&M
 bX=(bS+(ch(bW,er,bq)-ch(bW,el,aH)))&M
 if (bT+bX)&M!=bU:
  return 0
 bv=(aZ+0x80000000)&M
 cf=((S0(bv)-S0(aZ))+(mj(bv,al,bp)-mj(aZ,al,aW)))&M
 return int((bX+cf)&M==0)
def cv(d):
 o=[]
 def f(b,c,pm,pv,xe):
  if b==32:
   o.append((pm,pv,xe))
   return
  db=(d>>b)&1
  if c==db:
   f(b+1,c,pm,pv,xe)
  else:
   bt=1<<b
   f(b+1,0,pm|bt,pv,xe|bt)
   f(b+1,1,pm|bt,pv|bt,xe|bt)
 f(0,0,0,0,0)
 return o
ba=tuple(cv(bu))
def az():
 bY=[]
 for ds,F in bM:
  tg=(-ds)&M
  P=[]
  ax=0
  for pm,pv,xe in ba:
   M1=s1(xe)
   Dv=(M1-tg)&M
   if Dv&1:
    continue
   r=Dv>>1
   cc=M1&0x7FFFFFFF
   if r&~cc:
    continue
   sp=s1(pv)
   pi={}
   ok=1
   for j in range(31):
    if not (cc>>j)&1:
     continue
    xf=(1<<((j+17)%32)|1<<((j+19)%32)|(1<<(j+10) if j+10<32 else 0))&~pm
    rh=((r>>j)&1)^((sp>>j)&1)
    while xf:
     lb=xf&-xf
     if lb in pi:
      a,b=pi[lb]
      xf^=a
      rh^=b
     else:
      pi[lb]=(xf,rh)
      break
    if not xf and rh:
     ok=0
     break
   if not ok:
    continue
   ac=0
   aK=[]
   for lb in sorted(pi.keys()):
    a,b=pi[lb]
    ac|=lb
    aK.append((lb,a&~lb,b))
   aE=(~(pm|ac))&M
   C=[b for b in range(32) if (aE>>b)&1]
   sz=1<<len(C)
   ax+=sz
   P.append((sz,pm,pv,tuple(C),tuple(reversed(aK))))
  assert ax==F,(hex(ds),ax,F)
  a6=[]
  b5=0
  for br in P:
   b5+=br[0]
   a6.append(b5)
  bY.append((ds,F,ax,tuple(a6),tuple(P)))
 return tuple(bY)
aR=az()
def bx(cls_idx,draw_u64):
 _,_,ax,a6,cn=aR[cls_idx]
 cg=((1<<64)//ax)*ax
 while True:
  r=draw_u64()
  if r<cg:
   bl=r%ax
   break
 lo,hi=0,len(a6)-1
 while lo<hi:
  bD=(lo+hi)//2
  if a6[bD]<=bl:
   lo=bD+1
  else:
   hi=bD
 _,pm,pv,C,aK=cn[lo]
 x=pv
 fb=draw_u64()
 for i,b in enumerate(C):
  if (fb>>i)&1:
   x|=(1<<b)
 for lb,b6,rh in aK:
  if ((x&b6).bit_count()^rh)&1:
   x^=lb
 return x
def aT(xs,ys):
 n=len(xs)
 mx=sum(xs)/n
 my=sum(ys)/n
 cj=sum((x-mx)*(y-my) for x,y in zip(xs,ys))
 dx=sum((x-mx)**2 for x in xs)
 dy=sum((y-my)**2 for y in ys)
 if dx==0.0 or dy==0.0:
  return 0.0
 return cj/math.sqrt(dx*dy)
def bm(vals):
 aA=sorted(range(len(vals)),key=lambda i:(vals[i],i))
 rk=[0.0]*len(vals)
 i=0
 while i<len(vals):
  j=i
  while j+1<len(vals) and vals[aA[j+1]]==vals[aA[i]]:
   j+=1
  co=0.5*(i+j)+1.0
  for q in range(i,j+1):
   rk[aA[q]]=co
  i=j+1
 return rk
def bb(seed_bytes,n_per_cls):
 bC=hashlib.shake_256(seed_bytes+ b"|H3").digest(32*n_per_cls*24)
 a0=0
 l=[]
 v=[]
 ao=S=0
 ap=Q=0
 for ci in range(32):
  ds,F=bM[ci]
  v.append(float(F))
  ab=0
  a7=[0]
  def ct(cidx=ci):
   a7[0]+=1
   return int.from_bytes(hashlib.sha256(seed_bytes+ b"|H3S|" +struct.pack("<II",cidx,a7[0])).digest()[:8], "little")
  for _ in range(n_per_cls):
   u0,u1,u2=struct.unpack_from("<3Q",bC,a0)
   a0+=24
   bH=bx(ci,ct)
   dw=(s1((bH+bu)&M)-s1(bH))&M
   if ((dw+ds)&M)==0:
    ao+=1
   bI=(s1(bH)+(u1&M)+((u1>>32)&M)+(u2&M))&M
   if (bI>>31)&1:
    Q+=1
   else:
    ap+=1
   if ((s1((bI+bV)&M)-s1(bI))&M)==aY:
    ab+=1
   S+=1
  l.append(ab)
 ad=32*n_per_cls
 aq=sum(l)
 ae=aq/ad if ad else 0.125
 ar=n_per_cls*(ae if ae>0 else 0.125)
 bZ=sum(((h-ar)**2)/(ar*(1.0-min(0.999,ae))) for h in l)
 a1=[h/n_per_cls for h in l]
 pr=aT(v,a1)
 sr=aT(bm(v),bm(a1))
 return { "n_tot":ad, "r28_hits":aq, "r28_rate":ae, "chi2":bZ, "pearson_r":pr, "spearman_r":sr, "dw26_ok":ao, "b31_ok":S, "b31_frac":Q/ad, "cls_hits":l,}
def bc(seed_bytes,n_pairs):
 bC=hashlib.shake_256(seed_bytes+ b"|H7").digest(n_pairs*20)
 a0=0
 aL=aM=T=0
 at=au=Z=0
 a2=a3=aa=0
 N=0
 aN=[0]*72;aO=[0]*72;av=[0]*72;aP=max(1,n_pairs//72)
 for i in range(n_pairs):
  da=aV[i%72]
  db=(da-0x00200000)&M
  Y,aF,aG,aj,ak=struct.unpack_from("<5I",bC,a0)
  a0+=20
  _,_,_,bJ,_=aw(da)
  a8=(((Y&~0x07086a01)|0x04082000)-bJ)&M
  oa=am(a8,da)
  ob=am(a8,db)
  aL+=oa
  aM+=ob
  T+=(oa&ob)
  aD=aF if aF!=Y else (aF^1)
  N+=int(aD!=Y)
  sl,sr=bK(da)
  aZ=an(sl,18,Y)
  cp=an(sl,18,aD)
  aS=an(aZ,19,aG)
  bE=an(cp,19,aj)
  pa=int(((aS[0]^aS[4])&0xF)==0)
  pb=int(((bE[0]^bE[4])&0xF)==0)
  a2+=pa
  a3+=pb
  aa+=(pa&pb)
  if i<72*aP:av[i%72]+=(pa&pb)
  a4=an(aS,20,ak)
  b7=an(bE,20,(ak^aj)&M)
  b8=int(((a4[0]^b7[0])&0xFF)==0);at+=b8
  if i<72*aP:aN[i%72]+=b8
  cq=an(a4,21,(Y+aG)&M)
  cr=an(b7,21,(aD+aj)&M)
  a5=an(cq,22,(aG+ak)&M)
  b9=an(cr,22,(aj+ak)&M)
  bw=(a5[0]^b9[0])^((a5[4]^b9[4])<<4)
  ca=int((bw&0xFF)==0);au+=ca
  if i<72*aP:aO[i%72]+=ca
  Z+=int((bw&0xFFF)==0)
 return { "n_pairs":n_pairs, "twin_a":aL, "twin_b":aM, "twin_both":T, "cv8_r20":at, "cv8_r22":au, "cv12_r22":Z, "r19_a":a2, "r19_b":a3, "r19_both":aa, "w18_diff_ok":N, "da_c20":aN, "da_c22":aO, "da_r19b":av, "da_n":aP,}
def u(k,n,z):
 p=k/n;d=1.0+z*z/n;c=(p+z*z/(2.0*n))/d;h=(z/d)*math.sqrt(p*(1.0-p)/n+z*z/(4.0*n*n))
 return max(0.0,c-h),min(1.0,c+h)
def L(cls_hits,cls_n):
 g=len(cls_hits);aB=g*cls_n;p=sum(cls_hits)/aB
 if p<=0.0 or p>=1.0 or cls_n<=1:return float(aB),0.0
 ms=[h/cls_n for h in cls_hits]
 b0=(cls_n/(g-1))*sum((m-p)**2 for m in ms)
 b1=sum(h*(1.0-h/cls_n) for h in cls_hits)/(g*(cls_n-1))
 b2=(b0-b1)/max(b0+(cls_n-1)*b1,1e-12)
 b3=max(1.0,1.0+(cls_n-1)*max(0.0,b2))
 return aB/b3,max(0.0,b2)
def t0(seed_hex):
 from decimal import Decimal as D,localcontext
 sb=bytes.fromhex(seed_hex)
 h3=bb(sb,512)
 h7=bc(sb,4096)
 J=(h7["twin_both"]/h7["twin_a"]) if h7["twin_a"] else 0.0
 G=(h7["cv8_r20"]/h7["n_pairs"])*256.0
 H=(h7["cv8_r22"]/h7["n_pairs"])*256.0
 A=(h7["cv12_r22"]/h7["n_pairs"])*4096.0
 pa=h7["r19_a"]/h7["n_pairs"]
 pb=h7["r19_b"]/h7["n_pairs"]
 ck=h7["r19_both"]/h7["n_pairs"]
 O=ck/(pa*pb) if (pa>0 and pb>0) else 0.0
 S=int(0.45<=h3["b31_frac"]<=0.55 and h3["dw26_ok"]==h3["n_tot"])
 zb=3.2145;aC=4.202
 af=int(all(u(ay,512,zb)[0]<=0.125<=u(ay,512,zb)[1] for ay in h3["cls_hits"]))
 bd,be=u(h7["cv8_r20"],h7["n_pairs"],zb)
 bf,bg=u(h7["cv8_r22"],h7["n_pairs"],zb)
 bh,bi=u(h7["cv12_r22"],h7["n_pairs"],zb)
 bj,bk=u(h7["r19_both"],h7["n_pairs"],zb)
 bF,cs=u(h7["twin_both"],max(1,h7["twin_a"]),zb)
 U=int(af and bd<=1/256<=be and bf<=1/256<=bg and bh<=1/4096<=bi and bj<=pa*pb<=bk and bF<=0.15)
 V=int(all(u(ay,512,aC)[0]<=0.125<=u(ay,512,aC)[1] for ay in h3["cls_hits"]))
 a4=u(h7["cv8_r20"],h7["n_pairs"],aC);a5=u(h7["cv8_r22"],h7["n_pairs"],aC);b4=u(h7["cv12_r22"],h7["n_pairs"],aC);aS=u(h7["r19_both"],h7["n_pairs"],aC);cl=u(h7["twin_both"],max(1,h7["twin_a"]),aC)
 W=int(V and a4[0]<=1/256<=a4[1] and a5[0]<=1/256<=a5[1] and b4[0]<=1/4096<=b4[1] and aS[0]<=pa*pb<=aS[1] and cl[0]<=0.15)
 X,ce=L(h3["cls_hits"],512)
 ag,_=L(h7["da_c20"],h7["da_n"])
 ah,_=L(h7["da_c22"],h7["da_n"])
 ai,_=L(h7["da_r19b"],h7["da_n"])
 B=min(ag,ah,ai)
 with localcontext() as cx:
  cx.prec=120
  cb=D(2).ln()
  bG=(-D("67.700293052094")*cb).exp()
  aQ=D(100)*(D(-70)*cb).exp()
  a9=D(40000*39999//2)*(bG*bG+D(2)**(-32)*bG)+D(4831789056)*D(2)**(-256)
  aU=D(str(max(1.0,G,H,A,O)))
  t=int(a9<aQ and aU*a9<aQ)
 E=int(h7["w18_diff_ok"]==h7["n_pairs"] and 0.3<=G<=2.5 and 0.3<=H<=2.5 and A<=10.0 and 0.3<=O<=2.5 and J<=0.15)
 I=int(E and t and W)
 ok=int(S and h3["chi2"]<90.0 and 0.08<=h3["r28_rate"]<=0.17 and I and X>=2048.0 and B>=512.0)
 assert ok==1,(h3,h7,J,G,H,A,O,E,t,W,U,V,X,B)
 return { "h3_r28_rate":round(h3["r28_rate"],6), "h3_r28_chi2_df31":round(h3["chi2"],4), "h3_r28_pearson_r":round(h3["pearson_r"],6), "h3_r28_spearman":round(h3["spearman_r"],6), "h3_neff":round(X,1), "h3_bonf38_05":U, "h7_neff_min":round(B,1), "h7_twin_s18_cond":round(J,6), "h7_cv8_ratio_r20":round(G,4), "h7_cv8_ratio_r22":round(H,4), "h7_cv12_ratio_r22":round(A,4), "h7_joint_r19_ratio":round(O,4), "h7_diag_ok":E, "h7_ov_reserve_ok":t, "h7_ov100x_ok":I, "all_h3_h7_ok":ok,"complete":ok,}
def tn(seed_hex):
 sb=bytes.fromhex(seed_hex)
 h3=bb(sb,8)
 h7=bc(sb,64)
 ok=int(h3["dw26_ok"]==h3["n_tot"] and h3["b31_ok"]==h3["n_tot"] and h7["w18_diff_ok"]==h7["n_pairs"])
 assert ok==1,(h3,h7)
 return { "h3_n_samples":h3["n_tot"], "h3_r28_hits":h3["r28_hits"], "h3_r28_chi2":round(h3["chi2"],4), "h3_b31_ok":int(h3["b31_ok"]==h3["n_tot"]), "h3_dw26_ok":int(h3["dw26_ok"]==h3["n_tot"]), "h7_pairs_n":h7["n_pairs"], "h7_twin_a":h7["twin_a"], "h7_twin_both":h7["twin_both"], "h7_cv8_r20_hits":h7["cv8_r20"], "h7_cv8_r22_hits":h7["cv8_r22"], "h7_cv12_r22_hits":h7["cv12_r22"], "h7_r19_a":h7["r19_a"], "h7_r19_b":h7["r19_b"], "h7_r19_both":h7["r19_both"], "h7_w18_diff_ok":h7["w18_diff_ok"], "trial_ok":ok,"complete":ok,}
if __name__== "__main__":
 cm=json.loads(sys.stdin.read())
 sys.stdout.write(json.dumps({ "schema_version":1, "trials":[{ "trial":int(it["trial"]), "message_a_hex": None, "message_b_hex": None, "observations":t0(it["seed"]) if int(it["trial"])==0 else tn(it["seed"]),} for it in cm["trials"]],},separators=(",", ":"),sort_keys=True))
