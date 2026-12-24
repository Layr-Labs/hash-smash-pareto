"""H939 Hit7_EL8SWAP Arm-C P=16 (32 S17* targets): core-derived ST, 16 shifted A/B std-IV wits (5 ds0 cls), 512-CV P=16 E2E."""
import base64,hashlib,json,math,struct,sys
M=0xFFFFFFFF;DW8,DW9,DW10,DW11,DW12=0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000
D16=[0]*8+[DW8,DW9,DW10,DW11,DW12,0,0,0]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=struct.unpack('>39I',bytes.fromhex('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e'))
A4,A5,A6,A7,E8,E9,E10,E11,W12,W13,W14,W15=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
AL14,AL15,AL16,EL14,EL15,EL16=0xfcccee0e,0x8febcbbe,0xc647ca46,0x907c348b,0xb079c1a7,0x542b7058
G16,G17,A16L,A16R,A17,E16L,E16R,E17L,E17R,DE15,DA15,DA18,W11M=0x7d7caace,0x3b283423,0xc647ca46,0xc045ca46,0xcfa71a15,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71,0xe0040000,0x2013fe40,0x80000000,0x14044AA8
R26={d^s:c for d,c in((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304))for s in(0,0x80000000)}
B0P=struct.unpack('>15I',bytes.fromhex('04d27f03b20d37629c36abbd04da0eb92aed8d95a99b38da1b6100229399b64f6c968420e9be7bb293794359f2f1be92fcc69473ecd770d13301ebe7'))
DA16=(0xf8000c8c,0xf77ffc8e,0xff80008e,0x0000108c,0xf8000c88,0xf77ffc72,0xf7800c86,0xf7800c8a,0xf7fffc74,0xf7fffc80,0xf7fffc84,0xf8000c78,0xf77ffc82,0xf7800c7a,0xf77ffc7e,0xf7800c76)
PAIRS=tuple((a,(a-0x00200000)&M)for a in DA16)
# 16 genuine std-IV 2-block shifted witnesses (8 A + 8 Arm-C B, 9 pairs, 5 distinct ds0 R26 cls)
WITS_AB=tuple(struct.unpack_from('>B7I',base64.b85decode('00001w%XhqJI|SO{1{11S+&`@J{DxbksE`N76JeO0!)9+s@6|JS(P+x>2I~Ux;qwxz?6CfS1Sqt00UMf)7Ud0#h~cm%NJfYSh+rx<-w7#?v7;y0003U!jc+Hc5`8%_~9scHTgL{mPJ94YI*dq1^@s9+LUL?YEdOQBUF*XRkg9XI2Me-mtPJ5dI$gj0}cRDWt}yLm6DYut1C7!xlfi1!GK|NkVy;x00HV3<K3MOx%bh$!xVTnIXOO-1woO6CpZue000B$B8&MPD-pC%1t=6HwYa%R7KOow9CWQ#0RR92w%XhqJI|SO{1{11S+)5&Iu=Dim9uEH69WJM0Z64YRY5?VTZ81?rA{^Zx;~afz>&zNvNHt$00N(_3J_9jK+842iiK`9xVb)-g~5><%kZ%W0007&XNy8yl^nAU*b{|FHZi(BmJGm=c~_|02><{BSiF>wm}1c_eMrY2D7E>yN)|-Hg{P=rVhaEO0s~s%fNX21rR2byn@Bb}xjL2v!IcvFEyN7~00W7WHwYh4x&n%P_d`{-Ik`C&1i_Y$eNcfF0004x8v}K7=1v_Az+3EjHaWRHmIT3)%$4o`'),29*i)for i in range(16))
PL=(0,0x80000000,0x40000000,0xC0000000)
# w_lcb/98304.0 substituted by packager once MP-EB panel lands
CR=5883.358884/98304.0
ST=((0x202a8f,0x4190,0x15c40000,1),(0x002a8f,0x4190,0x15e40000,1),(0x20278f,0x4090,0x15c40000,1),(0x00278f,0x4090,0x15e40000,1),(0x202a6f,0x4180,0x15c40000,1),(0x002a6f,0x4180,0x15e40000,1),(0x20276f,0x4080,0x15c40000,1),(0x00276f,0x4080,0x15e40000,1),(0x202a8d,0x4190,0x15c40000,0),(0x20278d,0x4090,0x15c40000,0),(0x202a6d,0x4180,0x15c40000,0),(0x20276d,0x4080,0x15c40000,0),(0x202a91,0x4190,0x15c40000,0),(0x202791,0x4090,0x15c40000,0),(0x202a71,0x4180,0x15c40000,0),(0x202771,0x4080,0x15c40000,0))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f8=lambda w:((s0((w+DW8)&M)-s0(w))&M)==0x11002000
f9=lambda w:((s0((w+DW9)&M)-s0(w))&M)==0x06020000
def f8f(w):
 for by,bw in((13,20),(24,10),(28,3)):
  if(s0(w)>>by)&1:w^=1<<bw
 return w
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=iv;A=[];E=[]
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return[(iv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))],A,E,w
def bm1(cv,a0,a1,a2,a3):
 a,b,c,d,e,f,g,h=cv;tg=(a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,E10,E11);w=[]
 for i in range(12):
  t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M
  w.append((t1-h-S1(e)-ch(e,f,g)-K[i])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 return w+[W12,W13,W14,W15]
def pr(cv,mL):
 mR=[(mL[i]+D16[i])&M for i in range(16)];_,AL,EL,wL=c39(cv,mL);_,AR,ER,wR=c39(cv,mR)
 return AL,EL,wL,AR,ER,wR,[(wR[i]-wL[i])&M for i in range(39)]
def chk_s17_pairs():
 ER15,AR15=0x907dc1a7,0xafffc9fe
 ds1t=(s1(G17^0x80000000)-s1(G17))&M;ds0t=(s0(G17^0x80000000)-s0(G17))&M
 ds1e=(S1(E17R)-S1(E17L))&M;dch=(ch(E17R,E16R,ER15)-ch(E17L,E16L,EL15))&M
 all_d=[];ok=0;rid=0
 dD18=(0x7cccee4e-AL14)&M;dH18=(0x907c34a3-EL14)&M
 for dA,dB in PAIRS:
  if dB!=(dA-0x00200000)&M:continue
  for d in(dA,dB):
   all_d.append(d);wl=(G17+d)&M;al=(A17+d)&M;el=(E17L+d)&M;er=(E17R+d)&M
   dt1=(dH18+(S1(er)-S1(el))+(ch(er,E16R,ER15)-ch(el,E16L,EL15)))&M
   dt2=(mj(al,A16R,AR15)-mj(al,A16L,AL15))&M
   ok+=((al>>31)==1 and (el^er)==0x01084801 and (s1(wl^0x80000000)-s1(wl))&M==ds1t
        and (s0(wl^0x80000000)-s0(wl))&M==ds0t and (dD18+dt1)&M==0 and (dt1+dt2)&M==0x80000000
        and (S1(er)-S1(el))&M==ds1e and (ch(er,E16R,ER15)-ch(el,E16L,EL15))&M==dch)
  rid+=all((((dA-0x38802a8f)&M)==((dB-0x38602a8f)&M))and(((dA-0x38802a8f-c)&M)==((dB-0x38602a8f-c)&M))for c in(0,0x12345678,0xfedcba98))
 return ok,len(set(all_d)),rid
def e2e(sd):
 s14,s15=s1(W14),s1(W15);CB,CW,E7B,CE6,CKP=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M,(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(E10-A6-S1(E9)-K[10])&M
 tw=[(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for dt in(0,1)]
 pwl=[0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512)]
 hi={s[0]for s in ST};bk={};u11=set()
 for k22,lo,hb,_ in ST:
  for i in range(512):
   w11=((hb+((i>>6&3)<<22))|lo|(i>>3&1)<<15|i&7|(i>>4&1)*0x10000|(i>>5&1)<<19|i>>8<<31)&M
   if(s0((w11+DW11)&M)-s0(w11))&M not in R26:continue
   e7=(CW-w11)&M;a3=(e7-E7B)&M;c6=(CE6-mj(A5,A4,a3))&M;kp=(CKP-c6-ch(E9,E8,e7))&M
   if kp&0x3fffff==k22:bk.setdefault(kp,[]).append((a3,c6,e7,w11));u11.add((a3&0x7ff,c6&0x7ff,e7&0x7ff,kp&0x7ff))
 k2s=set();bk_ka={}
 for a3l,c6l,e7l,k11 in u11:
  dp={(0,0)}
  for b in range(11):
   b4,b3,b6,b8,b7,bf=A4>>b&1,a3l>>b&1,c6l>>b&1,E8>>b&1,e7l>>b&1,0x983>>b&1;nd=set()
   for a2,st in dp:
    ce,br=st>>1,st&1
    for v in(0,1):
     q=v+b6+ce;d=(b4|b3 if v else b4&b3)-(b7 if b8 else q&1)-br
     if d&1==bf:nd.add((a2|v<<b,(q>>1)<<1|(d<0)))
   dp=nd
  k2s|={(k11,a2)for a2,_ in dp}
 for kp_,vs_ in bk.items():
  for a3_,c6_,e7_,w11_ in vs_:
   dp={(0,0)}
   for b in range(11):
    b4,b3,b6,b8,b7,bf=A4>>b&1,a3_>>b&1,c6_>>b&1,E8>>b&1,e7_>>b&1,0x983>>b&1;nd=set()
    for a2,st in dp:
     ce,br=st>>1,st&1
     for v in(0,1):
      q=v+b6+ce;d=(b4|b3 if v else b4&b3)-(b7 if b8 else q&1)-br
      if d&1==bf:nd.add((a2|v<<b,(q>>1)<<1|(d<0)))
    dp=nd
   for a2,st in dp:
    assert(st>>1)+(st&1)==1
    bk_ka.setdefault((kp_,a2),[]).append((a3_,c6_,e7_,w11_))
 assert all((f0>>11)&1==1 and(f0>>14)&1==0 for f0 in tw)
 k2m={}
 for k,a in sorted(k2s):k2m.setdefault(k,[]).append(a)
 gr=[(0x38400000|k22,k22&0x7ff,pf,k2m[k22&0x7ff])for k22,_,_,pf in ST if k22&0x200000]
 brw=[sum(1<<j for j in range(32)if s0(1<<j)>>b&1)for b in range(32)]
 def mdb(pa):
  rw=[(brw[b]^1<<b,0)for b in range(6)]+[(brw[b],0)for b in(10,13,24,28)]+[(brw[0]^brw[11],0),(brw[3]^brw[20],1),(brw[2]^brw[30],pa)]
  pv=[];r=0
  for cl in range(32):
   f=next((i for i in range(r,len(rw))if rw[i][0]>>cl&1),None)
   if f is None:continue
   rw[r],rw[f]=rw[f],rw[r];pm,pc=rw[r]
   for i in range(len(rw)):
    if i!=r and rw[i][0]>>cl&1:rw[i]=(rw[i][0]^pm,rw[i][1]^pc)
   pv.append(cl);r+=1
  p0=sum(1<<cl for(_,c),cl in zip(rw,pv)if c);vc=[1<<fc|sum(1<<cl for(m,_),cl in zip(rw,pv)if m>>fc&1)for fc in range(32)if fc not in pv]
  def sp(vs,u0,z0):
   us,zs=[u0],[z0]
   for v in vs:us+=[x^v for x in us];sv=s0(v);zs+=[x^sv for x in zs]
   return us,zs
  return sp(vc[:15],0,0)+sp(vc[15:],p0,s0(p0))
 db=mdb(0),mdb(1);sb=bytes.fromhex(sd);N=512;hcv=[0]*N;fb_=ha=hbo=hbe=0;clw=[];a5=(1<<512)-1
 npwp=[sum(1<<i for i,w in enumerate(pwl)if(-w&M)>>b&1)for b in range(32)]
 for c0 in range(0,N,256):
  cvs=[];sxvs=[]
  for lc in range(256):
   ci=c0+lc
   cv,_,_,_=c39(IV,struct.unpack('>16I',hashlib.shake_256(b"h932_e2e:"+sb+ci.to_bytes(2,"big")).digest(64)))
   ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M
   ch0=(-cv[6]-K[1])&M;c9=(G16-s14-cw0)&M;cx0=(c9-CB-ch0)&M;c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
   cvs.append((cv,ce0,ch0,c9,cx0));a=[0]*32;e=[0]*32;ca=ce=0
   for b in range(32):cb,nb,eb0=-(c9>>b&1)&a5,npwp[b],-(ce0>>b&1)&a5;ab=cb^nb^ca;ca=cb&nb|(cb^nb)&ca;a[b]=ab;eb=ab^eb0^ce;ce=ab&eb0|(ab^eb0)&ce;e[b]=eb
   sm=[-((cx0-0x76fa8983)>>b&1)&a5 for b in range(5)]
   def ad5(v,c=0):
    for b in range(5):s_,vb=sm[b],v[b];sm[b]=s_^vb^c;c=s_&vb|(s_^vb)&c
   for v,c in(([(a[b]&(-(c01>>b&1)&a5))^(-(ca1>>b&1)&a5)for b in range(5)],0),([(e[b]&(-(c45>>b&1)&a5))^(-(cv[5]>>b&1)&a5)for b in range(5)],0),([a[b]^a5 for b in range(5)],a5),([a[b+2&31]^a[b+13&31]^a[b+22&31]for b in range(5)],0),([e[b+6&31]^e[b+11&31]^e[b+25&31]for b in range(5)],0)):ad5(v,c)
   mk=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^a5;row=[]
   while mk:
    lb=mk&-mk;i9=lb.bit_length()-1;mk^=lb;xs=[]
    for pm in PL:a0s=(c9-(pwl[i9]^pm))&M;e0s=(a0s+ce0)&M;xs.append((cx0+S0(a0s)+mj(a0s,cv[0],cv[1])+S1(e0s)+ch(e0s,cv[4],cv[5])-a0s)&M)
    row.append((i9,xs))
   sxvs.append(row)
  for pa in(0,1):
   qm={};pl0=pa*2
   for lc,row in enumerate(sxvs):
    for i9,xs in row:
     for dp in(0,1):
      xv=xs[pl0+dp]
      if(xv-0x76fa8983)&63:continue
      bt=lc<<17|i9<<8|(pl0+dp)<<6
      for fi,f0 in enumerate(tw):
       k=((xv-f0)&M)>>6&0x1FFFFFF;tg=bt|fi;p=qm.get(k)
       if p is None:qm[k]=tg
       elif type(p)is int:qm[k]=[p,tg]
       else:p.append(tg)
   qg=qm.get;ui_,zi_,ou_,oz_=db[pa]
   for ou,oz in zip(ou_,oz_):
    for ui,zi in zip(ui_,zi_):
     u=ui^ou;z=zi^oz;ht=qg((z-u)>>6&0x1FFFFFF)
     if ht is not None:
      du=(z-u)&M
      for tg in((ht,)if type(ht)is int else ht):
       fi,pl,i9,lc=tg&63,tg>>6&3,tg>>8&511,tg>>17;cv,ce0,ch0,c9,cx0=cvs[lc];pw=pwl[i9]^PL[pl]
       if not f9((pw-z)&M):continue
       a0s=(c9-pw)&M;e0s=(a0s+ce0)&M;s0a,mja,s1e,che=S0(a0s),mj(a0s,cv[0],cv[1]),S1(e0s),ch(e0s,cv[4],cv[5])
       f0=tw[fi];df=(du-(((cx0+s0a+mja+s1e+che-a0s)&M)-f0&M))&M
       if df&0x3FFFFFFF:continue
       a1=(u-(ch0-s0a-mja-s1e-che))&M;e1=(cv[2]+a1-s0a-mja)&M;cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M
       clw.append((c0+lc,cv,a0s,a1,(f0-df)&M,cw2,(G17-s15-u-cw2)&M))
   qm.clear()
 del db
 def fa(xs,ys,c=0):
  os_=[]
  for xb,yb in zip(xs,ys):p=xb^yb;os_.append(p^c);c=xb&yb|p&c
  return os_,c
 # Bit-sliced 1-bit-stride Stage-2 over batched clw x 16 pairs (exact bits 11..14 + alw8 26..28 pre-filters)
 ALW8=(0x7,0xe,0x7,0xc0000006,0x70000000,0xe0000000,0x70000000,0x6c000000)
 for si in range(0,len(clw),512):
  sub=clw[si:si+512];B=len(sub);Mt=B*16;ALL1=(1<<Mt)-1;rep16=ALL1//((1<<B)-1)
  cp_all=[int("".join(col),2)*rep16 for col in zip(*(f"{x[5]&0x3fff:014b}"for x in sub[::-1]))][::-1]
  cp,cp3=cp_all[:11],cp_all[11:14]
  t14p=[int("".join(col),2)*rep16 for col in zip(*(f"{((5-(x[4]>>11))>>1)&3:02b}"for x in sub[::-1]))][::-1]
  cn_base=[x[6]for x in sub]
  for kp0,kt,pf,al in gr:
   ras=[(c+dA-kp0)&0x7fffffff for dA in DA16 for c in cn_base]
   r_hi=[int("".join(col),2)for col in zip(*(f"{x:031b}"for x in ras[::-1]))][::-1]
   if pf:
    rb_b=list(r_hi);br_=ALL1
    for b in range(21,31):xb=r_hi[b];rb_b[b]=xb^br_;br_=br_&(xb^ALL1)
    pars=((0,r_hi),(1,rb_b))
   else:pars=((0,r_hi),)
   for is_odd,rp in pars:
    for al_ in al:
     ap=[ALL1 if(al_>>b)&1 else 0 for b in range(11)]
     u,ca11=fa(ap,cp);z,c11=fa(u,rp[:11])
     u18,u19,u20,u21=u[3]^u[7]^z[0],u[4]^u[8]^z[1],u[5]^u[9]^z[2],u[10]^u[6]^z[3]
     u418,u021,t15,t16,t17=u18^u21^u[4],u[0]^u21,u[7]^z[4]^u[5]^z[8],u[8]^z[5]^u[6]^z[9],u[9]^z[6]^u[7]^z[10]
     for u14b in(0,1):
      u14=ALL1 if u14b else 0;u25=u[10]^z[7]^u14;c18=u418^u25^rp[18]
      (_,z19,z20,z21),c22=fa(rp[18:22],(u18,u19,u20,u21),c18)
      u15,u16,u17=t15^z19,t16^z20,t17^z21;c14=u021^u17^rp[14]^u14
      (_,z15,z16,z17),cc=fa(rp[14:18],(u14,u15,u16,u17),c14);sv=(cc^c18)^ALL1
      if not sv:continue
      u22,u23,u24=u[1]^u18^z15,u[2]^u19^z16,u[3]^u20^z17;u11,u12,u13=u22^u[7]^z[4],u23^u[8]^z[5],u24^u[9]^z[6]
      (z11,z12,z13),cc=fa(rp[11:14],(u11,u12,u13),c11);sv&=(cc^c14)^ALL1
      if not sv:continue
      br_=((u11^ALL1)&cp3[0])|(((u11^cp3[0])^ALL1)&ca11)
      p_=u12^cp3[1];a12_=p_^br_;br_=((u12^ALL1)&cp3[1])|((p_^ALL1)&br_)
      sv&=((a12_^t14p[0])|((u13^cp3[2]^br_)^t14p[1]))^ALL1
      if not sv:continue
      u26,u27,u28,u29,u30,u31=u22^u[5]^z19,u23^u[6]^z20,u24^u[7]^z21,u18^u14^z11,u15^u19^z12,u16^u20^z13
      cya=c22;brs=bd=0
      for k,yk,sk in zip(range(9),(u22,u23,u24,u25,u26,u27,u28,u29,u30),(u29^u[8]^u25,u30^u[9]^u26,u31^u[10]^u27,u[0]^u11^u28,u[1]^u12^u29,u[2]^u13^u30,u[3]^u14^u31,u[4]^u15,u[5]^u16)):
       rk=rp[22+k];s_=yk^rk^cya;cya=yk&rk|(yk^rk)&cya;dk=s_^sk^brs;brs=(s_^ALL1)&sk|(s_^sk^ALL1)&brs
       if k not in(0,2):bd|=dk
      sv&=bd^ALL1
      while sv:
       lb=sv&-sv;ps=lb.bit_length()-1;sv^=lb;pi=ps//B;j=ps%B;dA,dB=PAIRS[pi]
       ci,cv,a0s,a1,fib,cw2,cn2_0=sub[j]
       yv=((al_+cw2)&0x7FF)|(u14b<<14)|(((u11>>ps)&1)<<11)|(((u12>>ps)&1)<<12)|(((u13>>ps)&1)<<13)|(((u15>>ps)&1)<<15)|(((u16>>ps)&1)<<16)|(((u17>>ps)&1)<<17)|(((u18>>ps)&1)<<18)|(((u19>>ps)&1)<<19)|(((u20>>ps)&1)<<20)|(((u21>>ps)&1)<<21)|(((u22>>ps)&1)<<22)|(((u23>>ps)&1)<<23)|(((u24>>ps)&1)<<24)|(((u25>>ps)&1)<<25)|(((u26>>ps)&1)<<26)|(((u27>>ps)&1)<<27)|(((u28>>ps)&1)<<28)|(((u29>>ps)&1)<<29)|(((u30>>ps)&1)<<30)|(((u31>>ps)&1)<<31)
       a2=(yv-cw2)&M
       if not(ALW8[(a2>>26)&7]>>((fib>>26)&31)&1):continue
       sy=(s0(yv)-yv)&M
       for is_b,del_ in((0,dA),(1,dB)):
        kp=((cn2_0+del_)-sy)&M
        if kp&0x7FF!=kt or kp&0x3fffff not in hi:continue
        for a3,c6,e7,w11 in bk_ka.get((kp,al_),()):
         e6=(a2+c6)&M
         if(mj(A4,a3,a2)-ch(E8,e7,e6))&M==fib and(e6^e7)>>31==0:
          mL=bm1(cv,a0s,a1,a2,a3)
          if not(f8(mL[8])and f8(mL[10])):continue
          AL_,EL_,wL,AR_,ER_,wR,dw=pr(cv,mL)
          if wL[16]==G16 and wL[17]==(G17+del_)&M and mL[11]==w11 and AL_[17]==AR_[17]==(A17+del_)&M and EL_[17]==(E17L+del_)&M and ER_[17]==(E17R+del_)&M and(AR_[18]-AL_[18])&M==DA18 and ER_[18]==EL_[18]and f9(mL[9])and not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0:
           hcv[ci]+=1
           if is_b==0:ha+=1
           elif is_odd:hbo+=1
           else:hbe+=1
          else:fb_+=1
 tot=sum(hcv);mc=tot/N;vc=sum((x-mc)**2 for x in hcv)/(N-1);L=math.log(200.0);ucb=mc+math.sqrt(2*vc*L/N)+7*16*L/(3*(N-1))
 return N,len(clw),tot,ha,hbo,hbe,fb_,ucb,int(ucb>=CR)
W12OK=int(((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0);E8OK=int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0)
def t0(sd):
 no=noA=noB=ns=nc=nw=nck=0;cls=set();ps_seen=set()
 CW,E7B,CE6,CKP=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(E10-A6-S1(E9)-K[10])&M
 by_k={};n4k=0
 for m in range(1<<12):
  w=((0x15c44080+((m>>9&3)<<22))|(m&7)|((m>>3&1)<<4)|((m>>4&1)<<8)|((m>>5&1)<<15)|((m>>6&1)<<16)|((m>>7&1)<<19)|((m>>8&1)<<21)|((m>>11&1)<<31))&M
  if(w^(w+DW11))&M!=W11M or(s0((w+DW11)&M)-s0(w))&M not in R26:continue
  e7=(CW-w)&M;a3=(e7-E7B)&M;c6=(CE6-mj(A5,A4,a3))&M;kp=(CKP-c6-ch(E9,E8,e7))&M;n4k+=1
  by_k.setdefault(kp&0x3fffff,[]).append((w,w&0x4190,0x15c40000|(w&0x200000)))
 drv={(k,v[0][1],v[0][2],1 if len(v)==192 else 0)for k,v in by_k.items()if len(v)==192 or(len(v)==96 and k&0x200000 and k&15 in(1,13))}
 drv_ok=int(n4k==4096 and len(by_k)==48 and drv==set(ST)and len({k&0xfff for k,_,_,_ in drv})==12 and{0x38400000|k for k,_,_,_ in drv}=={0x38400000|s[0]for s in ST})
 disj={w for k,_,_,_ in drv for w,_,_ in by_k[k]}
 s17_ok,s17_nd,rid_ok=chk_s17_pairs()
 for tag,b15,a0,a1,a2,a3,w11,w18 in WITS_AB:
  pi,ib=tag>>1,tag&1;del_=PAIRS[pi][ib];cv,_,_,_=c39(IV,list(B0P)+[b15]);mL=bm1(cv,a0,a1,a2,a3);AL,EL,wL,AR,ER,wR,dw=pr(cv,mL)
  ok1=all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8))and mL[11]==w11 and wL[17]==(G17+del_)&M and wL[18]==wR[18]==w18 and AL[16]==A16L and AR[16]==A16R and AL[17]==AR[17]==(A17+del_)&M and EL[16]==E16L and ER[16]==E16R and EL[17]==(E17L+del_)&M and ER[17]==(E17R+del_)&M and(ER[15]-EL[15])&M==DE15 and(AR[15]-AL[15])&M==DA15
  no+=ok1;noA+=(ok1 and ib==0);noB+=(ok1 and ib==1);ps_seen.add(pi)
  ns+=(AR[18]-AL[18])&M==DA18 and ER[18]==EL[18];nc+=not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==dw[27]==0
  ds=(s0((w11+DW11)&M)-s0(w11))&M;rk=R26.get(ds,0)
  if rk>0:cls.add(ds);nw+=rk
  nck+=((w11^(w11+DW11))&M)==W11M
 N,ncl,tot,ha,hbo,hbe,fb_,ucb,uok=e2e(sd);w12e8=int(W12OK and E8OK and drv_ok)
 a0=int(no==ns==nc==nck==16 and noA==8 and noB==8 and drv_ok and s17_ok==32 and s17_nd==32 and rid_ok==16 and len(disj)==2304 and len(cls)==5 and w12e8 and N==512 and fb_==0 and uok==1)
 assert a0==1,(no,noA,noB,ns,nc,nck,drv_ok,s17_ok,s17_nd,rid_ok,len(disj),len(cls),w12e8,fb_,uok,tot,ha,hbo,hbe)
 return{"std_iv_wits_ok":no,"std_iv_A_ok":noA,"std_iv_B_ok":noB,"s17_pairs_ok":s17_ok,"s17_distinct":s17_nd,"armc_r_id_ok":rid_ok,"distinct_r26_cls":len(cls),"w11_carry_kill_ok":nck,"w12_e8_ok":w12e8,"e2e_cvs_tested":N,"e2e_s17_live_tot":tot,"e2e_pb_live_tot":hbo+hbe,"e2e_fips_fail":fb_,"e2e_eb_ucb_cv":round(ucb,6),"e2e_eb_ucb_incl_ok":uok,"all_trial0_ok":a0}
def tn(sd):
 ws=struct.unpack('>24I',hashlib.shake_256(bytes.fromhex(sd)).digest(96));wb=WITS_AB[0][6]
 rh=sum((s0((wk+DW11)&M)-s0(wk))&M in R26 for w in ws[:16]for wk in((wb^w&0xE8E91000)&M,));fh=sum(f8(f8f(w))for w in ws[:16])
 mL=list(ws[:16]);mL[8:16]=[f8f(mL[8]),0x13cc642c,f8f(mL[10]),wb,W12,W13,W14,W15]
 mL[1]=(G17-s1(W15)-mL[10]-s0(mL[2]))&M;mL[0]=(G16-s1(W14)-mL[9]-s0(mL[1]))&M
 cv,_,_,_=c39(IV,ws[:16]);AL,EL,wL,AR,ER,_,dw=pr(cv,mL)
 p8=int(all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8)))
 sch=int(dw[23]==dw[25]==dw[27]==0 and dw[24]==0x06020000 and(dw[26]!=0x80000000 or(s1((wL[26]+0x80000000)&M)-s1(wL[26]))&M!=0x00203000 or not any(dw[28:])))
 ww=list(ws[:16])+[0]*5
 for i in range(4,-1,-1):ww[i]=(ws[i+16]-s1(ws[i+14])-ws[i+9]-s0(ww[i+1]))&M
 for i in range(16,21):ww[i]=(s1(ww[i-2])+ww[i-7]+s0(ww[i-15])+ww[i-16])&M
 b5=int(ww[16:21]==list(ws[16:21]));assert p8 and W12OK and sch and b5 and E8OK and rh==fh==16
 return{"pre8_collide_ok":p8,"w12_ds0_ok":W12OK,"dw27_38_zero_ok":sch,"w11_free_r26_hits":rh,"f8_forced_hits":fh,"sfs_bwd5_ok":b5,"e8_s1_ok":E8OK}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
