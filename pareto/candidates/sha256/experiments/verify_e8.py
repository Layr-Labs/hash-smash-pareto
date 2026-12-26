from array import array;from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc;import hashlib as hl,json,lzma,struct as st,sys;gc().prec=120;F=[{"id":33,"lc":0}];DB="zuS[e9A@c#tr9eh}KAo[>1~qYjH?J)}BdKPOUFi{BVhI(^^5VSUpBM$AuZHHW{i|Uh!?@N;Lr^*t4+WIZd3$y-9:<jf-~Sd/{-8,mozRYy]Qe~fnStDC6-9ZN1qVB<osOe,^>7bTv7*-D&FizX5v[;.;kG@~wqDz+>zl^xjy(iUZ_HT>@.MWAU8W39${:[AHm2,8~3:Thgn{O}iBk6Ls(eOh-`/^(?(nhVjEv`Iv,nB6?xhVVM2W:YlNLST,FW[FO~7{}SL-M0r3kQYufSdKR45-Iu!oW5lEN<MbDMxi`I+8:PSP[$^!n9]uDRdBn1;3;>+iiRH)!6z-@VmsiY]Zr'(I&o)sU1{/~.AiW0TMD5eA7bv&4L{+OPJ{E'v^pty[E|oU[)z|1Qi`sG~,XFV$yZ3p,._r5Ka`2'KC{|2UB9TVm]>Y^P[_m@(@mU<tA3*k)cls+F1f#%P1TQ#z%:@4lmhXG!;|Pz+u6ng2M|0d1&L0UA>-`l7<je<oJptZksL~^>`V7s]@FeGGQhROd7kc4dEp!vbP[;~.JYtq6vg#n~9p%4KV6dTCacq)8|k:)Ksk/s]cK+NK[-wLnM}~V#BZaiR@lpwZ1<(3`}%/[D;F7c$@$x|;9Y!sr(k8})$^y,L(F>r[Imj!1:_}FZ)iR^|guVy_TH[&N-GrM(s,i]0V]*WB;5sDjA]:G&b'Rtw;7NkF<F:7H;0dKaO?*(vq&I|)EnLemta<F^Zvr]NCZ:I5sxLW^>fc0%o11f#%j4|:}eTG'%NP?5PJ;Oe`$UEF,%{0G^(-Ai+&$A:T2B);jRg5aw~UI_$LJ{nn;RFp?)h0*x~{/k;c2`Wr_^CrOuD/e2s*SJi_k,S/h4sHaS}KY/zqrmSE[566WHY,dsWA?QX,Q_jyQ47wI&-5vhoM@7P<Gj/_T..nyk*LiI*DL/%2@BwB9cDtHG^264-L#sk.&fRNgtcrz.XCz!lTU>88lCQtOhN@])KUh3Omo[1#yPUqb[OC^tm?Rif@X@<.VLuN.8HR_?EMe:OA#^FK^~zBJ?6h]mS!XgUqtau{dMoQ!hrSABq0T/XYOhG(F6~exX4n[9_M3S3n.b(&e+;kWLGEph4c!Tx1,[8U@n,O}bZ$K!W2J:u/xn>(pOz,B#J2{~&-T!Z@.xcx4<5QZ}>W_}WHD?{tJ*,}};+ze#mBf?dep75t,1U7B97/TBnTx,OUisb$Rq;@2vq[&-,,Sjgmw{LVo6!7J)1m`^iTDeZ{%w{-xj%pI;NA'emEP?IstRfg.9Iz(C2(>t7f)Az)6_%D/?8O8VUG:vmWv|o90F>8EALr65HKx,!@_49;8S4ldr&zloWNf9R>CHjmh^[sPCqAP@(W:M>ofo]D|U}]`5ijXduxjr/zR]'jkH?uAW^wx5hL8Hd'tu`#qI,~ncz3sJs?<f?LaJ'-q;Y12pBIV-F%>s&+GmhlO$kXt_<~OxRp0DORFZ`t7`iIy/Bn`x]V8sROXZc8JA--W7'6-h|yYbKaAM1,m*4KfjU_uq]%>ij/cVAt49d:4qfzY;U>B2'nsFZ'Vxg^tmI[UF99zTUTa0ph)^snK(1}tfhmn>yNj!bS:UXM|JIm/pkkwpCh*ajqdII1^[-voI+n%92^e&`_xQYAs.g]qz}Y%dUnvf2jRzFKB|<tOWg)eO7I&g-R(3Xz?yU]?;-S1rFF^>g/H3!6*_w}^[9ck8_X^XwP:~{^eMKC_3SSV',UK$tt5HwG{uV,nBg2&.miO%/B`-*bSR7Q(S!Y&]uou7?IZ`T!_JXkEb%>#hTt";RL=1448;er,b6,da,db,es=233489716147583165329170880,200000,"67.700293052","67.736238212044",799980000;PS="fccb8b982559a6926d1c1ba1c1b530d5c30ae5c614363bd4e6abef557b3ce1f7";CT="78.130811934188";af=20040132279045445;ak="6b40f3416284eb485b1246d39e28b4f1982948b139588af5c72dbe63b1cefe2a";am="2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97"
def dc(s,nb):
 n=0
 for c in s:o=ord(c);n=n*91+(o-33)-(o>34)-(o>61)-(o>92)
 return n.to_bytes(nb,"big")
AB=dc("+;uEHDSc.epT8X.]?:Q@7+R4z^&ip8@]KYTgqEb;5^(A?KGmO~6kyOD7@a/u)S>2t_OGQ-L|gaZpVbtIdIYWlKI8?",72);G,bv,M=16,4,0xffffffff;et,eu,dd=0x80000000,0xeeffe000,0xebfbc9a8;IV=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));bx=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,312)if all(n%d for d in range(2,n))]);K=bx[:39];A4,A5,A6,A7,E8,E9,a6,ev,ew,ex,ey,ez=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xe0f43016,0x538d83d9,0x7d7caace,0x3b283423;e0={d^s:c<<14 for d,c in((0x40017cc1,600),(0x3ffe8341,512),(0x400184c1,345),(0x400284c1,345),(0x40027cc1,344),(0x3ffd8341,256),(0x3ffe7b41,256),(0x3ffd7b41,256),(0x3ffd8441,341),(0x3ffe8441,341),(0x3ffd7c41,340),(0x3ffe7c41,340),(0x40017bc1,272),(0x400183c1,272),(0x40027bc1,272),(0x400283c1,272))for s in(0,0x80000000)};dg=st.unpack("<18I",AB);dh=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in dg for k in range(4));V=tuple((a,(a-0x00200000)&M)for a in dh);PL=(0,0x80000000,0x40000000,0xc0000000);di=tuple((0x200000*p|k,l,0x15e40000-0x200000*p)for k,l in((0x2a8f,0x4190),(0x278f,0x4090),(0x2a6f,0x4180),(0x276f,0x4080))for p in(1,0));an={k:tuple((h<<8)|b for h in(range(8)if k<999 else(1,5))for b in((0x49,0x59,0x69,0x79)if k&128 else(0x29,0x69)))for k in(0x28f,0x78f,0x26f,0x76f)};RR=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:RR(x,2)^RR(x,13)^RR(x,22);S1=lambda x:RR(x,6)^RR(x,11)^RR(x,25);s0=lambda x:RR(x,7)^RR(x,18)^(x>>3);s1=lambda x:RR(x,17)^RR(x,19)^(x>>10);ch=lambda e,f,g:((e&f)^((~e)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c);f8=lambda w:((s0((w+et)&M)-s0(w))&M)==0x11002000;f9=lambda w:((s0((w+eu)&M)-s0(w))&M)==0x06020000;UT=tuple(sum(((v>>i)&1)<<(32*i)for i in range(8)).to_bytes(32,"little")for v in range(256))
def H(ws,nb=32):
 n=len(ws);r=st.pack(f"<{n}I",*ws);m1,m3,mf,mF=(int.from_bytes(x*(n//len(x)),"little")for x in(b"\x01",b"\x03\x00",b"\x0f\0\0\0",b"\xff"+b"\0"*7));o=[]
 for j in range(nb):x=(int.from_bytes(r[j>>3::4],"little")>>(j&7))&m1;x=(x|x>>7)&m3;x=(x|x>>14)&mf;x=(x|x>>28)&mF;o.append(int.from_bytes(x.to_bytes(n,"little")[::8],"little"))
 return o
def by(C,N):return st.unpack(f"<{N}I",sum(int.from_bytes(b"".join(UT[c]for c in C[b].to_bytes(N>>3,"little")),"little")<<b for b in range(32)).to_bytes(4*N,"little"))
def ba(x,y):
 o=[0]*32;c=0
 for b in range(32):xb,yb=x[b],y[b];p=xb^yb;o[b]=p^c;c=(xb&yb)|(p&c)
 return o
def dj(x,kv,X):
 o=[0]*32;c=0
 for b in range(32):
  xb=x[b]
  if(kv>>b)&1:o[b]=(xb^X)^c;c=xb|c
  else:o[b]=xb^c;c=xb&c
 return o
def e2(a):return[a[(b+2)&31]^a[(b+13)&31]^a[(b+22)&31]for b in range(32)]
def e3(e):return[e[(b+6)&31]^e[(b+11)&31]^e[(b+25)&31]for b in range(32)]
def e8(w):return[w[(b+7)&31]^w[(b+18)&31]^(w[b+3]if b<29 else 0)for b in range(32)]
def e9(w):return[w[(b+17)&31]^w[(b+19)&31]^(w[b+10]if b<22 else 0)for b in range(32)]
def e_(e,f,g,X):return[(e[b]&f[b])^((e[b]^X)&g[b])for b in range(32)]
def fd(a,b_,c):return[(a[i]&b_[i])^(a[i]&c[i])^(b_[i]&c[i])for i in range(32)]
def dm(W,b7,nr,X):
 W=list(W);a,b,c,d,e,f,g,h=[list(p)for p in b7]
 for r in range(nr):
  if r>=16:W.append(ba(ba(e9(W[r-2]),W[r-7]),ba(e8(W[r-15]),W[r-16])))
  t1=ba(ba(ba(h,e3(e)),e_(e,f,g,X)),dj(W[r],bx[r],X));t2=ba(e2(a),fd(a,b,c));h,g,f,e,d,c,b,a=g,f,e,ba(d,t1),c,b,a,ba(t1,t2)
 return a,b,c,d,e,f,g,h
def bz(wp,N):X=(1<<N)-1;b7=[[X if(IV[j]>>bi)&1 else 0 for bi in range(32)]for j in range(8)];return[by(dj(x,IV[j],X),N)for j,x in enumerate(dm(wp,b7,39,X))]
def b0(a7,N):X=(1<<N)-1;Z=[0]*32;C3=[X if(320>>b)&1 else 0 for b in range(32)];C8=[X if b==31 else 0 for b in range(32)];sp=[H(a7[j])for j in range(8)];return[ba(sp[j],x)for ct in(0,1)for j,x in enumerate(dm(list(sp)+[Z,[X if ct and b==0 else 0 for b in range(32)],C8,Z,Z,Z,Z,C3],sp,64,X))]
fe,ff=s1(ew),s1(ex);CB,CW,fg,fh,fj=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M,(ev-A7-S1(a6)-ch(a6,E9,E8)-K[11])&M,(A7-S0(A6)-mj(A6,A5,A4))&M,(A6-S0(A5))&M,(a6-A6-S1(E9)-K[10])&M;TW=tuple((0x76fa8983+(m3<<12)+(Y<<17)+(a8<<23)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for Y in(0,1)for a8 in(0,1)for dt in(0,1));fk=tuple((m3,a8<<17,m3<<6,Y,Y<<11,((m3*2+Y)*2+a8)*2)for m3 in(0,1,2)for a8 in(0,1)for Y in(0,1));b8=tuple(0x3ffe3c0f|i>>6<<4|(i&7)<<7|(i>>3&7)<<14 for i in range(512));BK={}
for aa,lo,hb in di:
 kt=aa&0x7ff;fl=(0,0x400)if(lo&0x100)==0 else(0,)
 for l2 in(1,2,5,6):
  for fc in fl:
   for ao in range(64):
    ap=((hb+(((ao>>3)&3)<<22))|lo|l2|fc|((ao&1)<<15)|(((ao>>1)&1)<<16)|(((ao>>2)&1)<<19)|(((ao>>5)&1)<<31))&M;rc=e0[(s0((ap+dd)&M)-s0(ap))&M];e7=(CW-ap)&M;a3=(e7-fg)&M;c6=(fh-mj(A5,A4,a3))&M;kp=(fj-c6-ch(E9,E8,e7))&M
    if(kp&0x3fffff)==aa:
     for al in an[kt]:
      if((mj(A4,a3,al)-ch(E8,e7,(al+c6)&0x7ff))&0x7ff)==0x183:BK.setdefault((kp,al),[]).append((a3,c6,e7,ap,rc))
GR=tuple((0x38400000|aa,aa&0x7ff,an[aa&0x7ff])for aa,_,_ in di if aa&0x200000);dn=tuple((ag,kt,al)for ag,kt,fn in GR for al in fn);Q=[sum(1<<j for j in range(32)if s0(1<<j)>>b&1)for b in range(32)]
def do(pa):
 R=[(Q[b]^1<<b,0)for b in range(6)]+[(Q[b],0)for b in(10,13,24,28)]+[(Q[0]^Q[11],0),(Q[3]^Q[20],1),(Q[2]^Q[30],pa)];pv=[];r=0
 for cl in range(32):
  f=next((i for i in range(r,len(R))if R[i][0]>>cl&1),None)
  if f is None:continue
  R[r],R[f]=R[f],R[r];pm,pc=R[r]
  for i in range(len(R)):
   if i!=r and R[i][0]>>cl&1:R[i]=(R[i][0]^pm,R[i][1]^pc)
  pv.append(cl);r+=1
 p0=sum(1<<cl for(_,c),cl in zip(R,pv)if c);vc=[1<<fc|sum(1<<cl for(m,_),cl in zip(R,pv)if m>>fc&1)for fc in range(32)if fc not in pv]
 def sp(vs,u0,z0):
  us,zs=[u0],[z0]
  for v in vs:us+=[x^v for x in us];sv=s0(v);zs+=[x^sv for x in zs]
  return us,zs
 return sp(vc[:15],0,0)+sp(vc[15:],p0,s0(p0))
fo=(do(0),do(1));E=(1<<512)-1;fp=tuple(sum(1<<i for i,w in enumerate(b8)if(-w&M)>>b&1)for b in range(32));dq=(0x7,0xe,0x7,0xc0000006,0x70000000,0xe0000000,0x70000000,0x6c000000)
def fa(xs,ys,c=0):
 o=[]
 for xb,yb in zip(xs,ys):p=xb^yb;o.append(p^c);c=(xb&yb)|(p&c)
 return o,c
S=128;dr=(1<<S)-1;B=(1<<(60*S))-1;T=B//dr;lm=lambda f:sum((dr<<(i*S))for i,x in enumerate(dn)if f(x));ds=[lm(lambda x:(x[2]>>b)&1)for b in range(11)];b9=tuple(tuple(lm(lambda x:(((dA-x[0])&0x7fffffff)>>b)&1)for b in range(31))for dA,_ in V);fq=tuple(tuple(lm(lambda x:(((dA-x[0]-0x00200000)&0x7fffffff)>>b)&1)for b in range(21,31))for dA,_ in V)
def b1(cf,Nt):
 dw=[];sx=[];fs,ft,fu,fv,fw,fx,fy,fz=cf
 for ci in range(Nt):
  c0,c1,c2,c3,c4,c5,c6,c7=fs[ci],ft[ci],fu[ci],fv[ci],fw[ci],fx[ci],fy[ci],fz[ci];ah=(c3-S0(c0)-mj(c0,c1,c2))&M;f1=(ah-c3-c7-S1(c4)-ch(c4,c5,c6)-K[0])&M;a9=(-c6-K[1])&M;c9=(ey-fe-f1)&M;aq=(c9-CB-a9)&M;f2,f3,f4=c0^c1,c0&c1,c4^c5;dw.append((c0,c1,c2,c4,c5,ah,a9,c9,aq));a=[0]*32;e=[0]*32;ca=ce=0
  for b in range(32):cb,nb,cg=-(c9>>b&1)&E,fp[b],-(ah>>b&1)&E;ab=cb^nb^ca;ca=cb&nb|(cb^nb)&ca;a[b]=ab;eb=ab^cg^ce;ce=ab&cg|(ab^cg)&ce;e[b]=eb
  cd=aq-0x76fa8983;sm=[-(cd>>b&1)&E for b in range(5)]
  for v,c_ in(([(a[b]&(-(f2>>b&1)&E))^(-(f3>>b&1)&E)for b in range(5)],0),([(e[b]&(-(f4>>b&1)&E))^(-(c5>>b&1)&E)for b in range(5)],0),([a[b]^E for b in range(5)],E),([a[b+2]^a[b+13]^a[b+22]for b in range(5)],0),([e[b+6]^e[b+11]^e[b+25]for b in range(5)],0)):
   for b in range(5):s_,vb=sm[b],v[b];sm[b]=s_^vb^c_;c_=s_&vb|(s_^vb)&c_
  mk=(sm[0]|sm[1]|sm[2]|sm[3]|sm[4])^E;R=[]
  while mk:
   lb=mk&-mk;i9=lb.bit_length()-1;mk^=lb;pb=b8[i9];xs=[]
   for pm in PL:t=(c9-(pb^pm))&M;ai=(t+ah)&M;xs.append((aq+S0(t)+mj(t,c0,c1)+S1(ai)+ch(ai,c4,c5)-t)&M)
   R.append((i9,xs))
  sx.append(R)
 cj=[]
 for pa in(0,1):
  a_=bytearray(1<<22);dx=pa*2;ac=array("Q")
  for lc in range(Nt):
   for i9,xs in sx[lc]:
    for dp in(0,1):
     xv=xs[dx+dp]
     if(xv-0x76fa8983)&63:continue
     y0=((xv-0x76fa8983)&M)>>6&0x1ffffff;bt=lc<<17|i9<<8|(dx+dp)<<6
     for m3,f5,f6,Y,f7,fb in fk:
      yd=(y0-f5)&0x1ffffff
      if((yd>>6)&0x7f)<m3:continue
      ym=(yd-f6)&0x1ffffff
      if Y and((ym>>11)&3)==0:continue
      k0=(ym-f7)&0x1ffffff;k1=(k0-(1<<22))&0x1ffffff;a_[k0>>3]|=1<<(k0&7);a_[k1>>3]|=1<<(k1&7);ac.append((bt|fb)<<25|k0);ac.append((bt|fb|1)<<25|k1)
  f_,ga,gb,gd=fo[pa];dy={};ug=dy.get
  for ou,oz in zip(gb,gd):
   for ui,zi in zip(f_,ga):
    u=ui^ou;z=zi^oz;k=(z-u)>>6&0x1ffffff
    if a_[k>>3]>>(k&7)&1:dy.setdefault(k,[]).append((u,z))
  del a_
  for tk in ac:
   dz=ug(tk&0x1ffffff)
   if dz is not None:
    tg=tk>>25;fi,pl,i9,lc=tg&63,tg>>6&3,tg>>8&511,tg>>17;c0,c1,c2,c4,c5,ah,a9,c9,aq=dw[lc];pw=b8[i9]^PL[pl]
    for u,z in dz:
     if not f9((pw-z)&M):continue
     du=(z-u)&M;t=(c9-pw)&M;ai=(t+ah)&M;ck,cm,d0,d1=S0(t),mj(t,c0,c1),S1(ai),ch(ai,c4,c5);f0=TW[fi];df=(du-(((aq+ck+cm+d0+d1-t)&M)-f0&M))&M
     if df&0x3fffffff:continue
     a1=(u-(a9-ck-cm-d0-d1))&M;e1=(c2+a1-ck-cm)&M;ar=(-S0(a1)-mj(a1,t,c0)-c5-S1(e1)-ch(e1,ai,c4)-K[2])&M;cj.append((lc,t,a1,(f0-df)&M,ar,(ez-ff-u-ar)&M))
 d2=[0]*Nt;ae=[0]*Nt
 for si in range(0,len(cj),S):
  sb=cj[si:si+S];nb=len(sb);sp=sb if nb==S else sb+[sb[0]]*(S-nb);ge=((1<<nb)-1)*T;d3=H([x[4]&0x3fff for x in sp],14);gf=[x*T for x in d3[:11]];at=[x*T for x in d3[11:14]];d4=[x*T for x in H([((5-(x[3]>>11))>>1)&3 for x in sp],2)];au=[x*T for x in H([x[5]&0x7fffffff for x in sp],31)];u,d5=fa(ds,gf);u0,u1,u2,u3,u4,u5,u6,u7,u8,u9,av=u
  for oi in range(18):
   d6,gg=fa(au[:7],b9[4*oi][:7]);ad,gh=fa(u[:7],d6);aw,bb,bc,ax=u3^u7^ad[0],u4^u8^ad[1],u5^u9^ad[2],av^u6^ad[3];d7,d8=aw^ax^u4,u0^ax;z4,z5,z6=ad[4],ad[5],ad[6]
   for ot in(0,1):
    d9,d_=fa(au[7:10],b9[4*oi+ot][7:10],gg);cn,b2=fa(u[7:10],d9,gh);z7,z8,z9=cn[0],cn[1],cn[2];gi,gj=u7^z4^u5^z8,u8^z5^u6^z9
    for gk in(0,2):
     pi=4*oi+ot+gk;dA,dB=V[pi];de=b9[pi];I,b3=fa(au[10:21],de[10:21],d_);b4=I[0];ea=av^b4;gl=ea^b2;gm=(av&b4)|(ea&b2);gn=u9^z6^u7^gl;bd,be,bf,ec,ed=I[1:4],I[4:8],I[8:11],I[4],I[8];ee,_=fa(au[21:],de[21:],b3);ef,_=fa(au[21:],fq[pi],b3)
     for eg in(0,1):
      aj=B if eg else 0;bg=av^z7^aj;eh=d7^bg^ed;(_,ei,ej),b5=fa(bf,(aw,bb,bc),eh);bh,bj=gi^ei,gj^ej
      for io,co in((0,ee),(1,ef)):
       ek=co[0]^ax;el=ek^b5;go=(co[0]&ax)|(ek&b5);cp=gn^el;em=d8^cp^ec^aj;(_,gp,gq,gr),cc=fa(be,(aj,bh,bj,cp),em);sv=((cc^eh)^B)&ge
       if not sv:continue
       bk,bl,bm=u1^aw^gp,u2^bb^gq,u3^bc^gr;U,ay,bn=bk^u7^z4,bl^u8^z5,bm^u9^z6;(gs,gt,gu),cc=fa(bd,(U,ay,bn),gm);sv&=(cc^em)^B
       if not sv:continue
       bo=((U^B)&at[0])|(((U^at[0])^B)&d5);p_=ay^at[1];en=p_^bo;bo=((ay^B)&at[1])|((p_^B)&bo);sv&=((en^d4[0])|((bn^at[2]^bo)^d4[1]))^B
       if not sv:continue
       cq,cr,cs,bp,bq,cu=bk^u5^ei,bl^u6^ej,bm^u7^el,aw^aj^gs,bh^bb^gt,bj^bc^gu;cv=go;cw=0
       for k,yk,sk in zip(range(9),(bk,bl,bm,bg,cq,cr,cs,bp,bq),(bp^u8^bg,bq^u9^cq,cu^av^cr,u0^U^cs,u1^ay^bp,u2^bn^bq,u3^aj^cu,u4^bh,u5^bj)):
        rk=co[1+k];s_=yk^rk^cv;cv=yk&rk|(yk^rk)&cv;dk=s_^sk^cw;cw=(s_^B)&sk|(s_^sk^B)&cw
        if k not in(0,2):
         sv&=dk^B
         if not sv:break
       while sv:
        lb=sv&-sv;C=lb.bit_length()-1;sv^=lb;li,j=divmod(C,S);ag,kt,al=dn[li];ci,t,a1,eo,ar,gv=sb[j];yv=((al+ar)&0x7ff)|(U>>C&1)<<11|(ay>>C&1)<<12|(bn>>C&1)<<13|(aj>>C&1)<<14|(bh>>C&1)<<15|(bj>>C&1)<<16|(cp>>C&1)<<17|(aw>>C&1)<<18|(bb>>C&1)<<19|(bc>>C&1)<<20|(ax>>C&1)<<21|(bk>>C&1)<<22|(bl>>C&1)<<23|(bm>>C&1)<<24|(bg>>C&1)<<25|(cq>>C&1)<<26|(cr>>C&1)<<27|(cs>>C&1)<<28|(bp>>C&1)<<29|(bq>>C&1)<<30|(cu>>C&1)<<31;a2=(yv-ar)&M
        if not(dq[(a2>>26)&7]>>((eo>>26)&31)&1):continue
        sy=(s0(yv)-yv)&M
        for dl,rq in(((dA,ag&0x3fffff),(dB,ag&0x1fffff))if not io else((dA,ag&0x1fffff),(dB,ag&0x3fffff))):
         kp=((gv+dl)-sy)&M
         if(kp&0x3fffff)!=rq:continue
         for a3,c6,e7,ap,rc in BK.get((kp,al),()):
          e6=(a2+c6)&M
          if(mj(A4,a3,a2)-ch(E8,e7,e6))&M==eo and(e6^e7)>>31==0:
           if not f8((a6-A6-e6-S1(E9)-ch(E9,E8,e7)-K[10])&M):continue
           e4=(t+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
           if not f8((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
           d2[ci]+=1;ae[ci]+=rc
 return d2,ae
def br(k,N):
 if k<=0:return D(0)
 a=D("0.05")
 if k>=N:return(a.ln()/D(N)).exp()
 tg=D(1)-a;lo,hi=D(0),D(k)/D(N)
 for _ in range(130):
  md=(lo+hi)/D(2);om=D(1)-md;rt=md/om;tm=(D(N)*om.ln()).exp();cd=tm
  for j in range(1,k):tm=tm*D(N-j+1)/D(j)*rt;cd+=tm
  if cd>tg:lo=md
  else:hi=md
 return lo
def q():
 assert hl.sha256(b"abc").hexdigest()=="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad";gw=st.unpack(">8I",bytes.fromhex("123456789abcdef01122334455667788deadbeefcafebabe0badf00dfeedface"));az=b0([[gw[j]]*8 for j in range(8)],8);m0=[by(az[r],8)[0]for r in range(16)];wc=[[m0[r]]*16 for r in range(15)]+[[(m0[15]+i)&M for i in b"\0ILUiqu\x83\x84\x87\x92\xa2\xad\xae\xd8\xf7"]];hk,_=b1(bz([H(gx)for gx in wc],16),16);assert tuple(hk)==(0,4,0,0,4,1,1,1,4,2,5,3,2,2,3,1),hk;mb=json.loads(lzma.decompress(dc(DB,RL),3,None,F));o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=ep=0
 for m,dv,wb,pl in sm:
  td+=m*dv;ep+=m*wb
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 assert hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS;bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*ep+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+64*67133+b6;cx=D(2).ln();pL=br(77,4096);eq=(-D(db)*cx).exp();cy=(-D(da)*cx).exp();ov=D(es)*(cy*cy+D(2)**(-32)*cy)+D(4831789056)*D(2)**(-256);assert ov<D(2)**(-70);pe=D(98304)*D(bv)*pL*eq;g1=int(((-D("0.61").ln())/((pe-ov)*(D(1)-D(3)/D(2048)))).to_integral_value(rounding=RC));t1=((D(g1*bw+4546+er)/59073).ln()/cx).quantize(D("1e-12"),rounding=RC);assert g1==af and str(t1)==CT and hl.sha256(AB).hexdigest()==am
q();gy=json.loads(sys.stdin.read());bs=gy["trials"];bu=len(bs);assert bu>=1;J=bu*G;a7=[[]for _ in range(8)];a0=[]
for a4 in bs:
 ti=int(a4["trial"]);sb=bytes.fromhex(a4["seed"]);tb=ti.to_bytes(4,"little")
 for j in range(G):
  jb=j.to_bytes(4,"little");ws=st.unpack("<8I",hl.sha256(b"R39-E8U-WIN-v1"+sb+tb+jb).digest())
  for k in range(8):a7[k].append(ws[k])
  ct=0;fr=-1
  while fr<0:
   vl=int.from_bytes(hl.sha256(b"R39-E8U-IDX-v1"+sb+tb+jb+ct.to_bytes(2,"little")).digest(),"little")
   for _ in range(15):
    cd=vl&0x1ffff
    if cd<98304:fr=cd;break
    vl>>=17
   ct+=1
  a0.append(fr)
assert len(a0)==J;az=b0(a7,J);az[15]=ba(az[15],H(a0,32));cf=bz(az,J);_,ae=b1(cf,J);cz=9830400*bv;gz=(1<<32)-((1<<32)%cz);A=[];L=0
for c8,a4 in enumerate(bs):
 ti=int(a4["trial"]);sb=bytes.fromhex(a4["seed"]);tb=ti.to_bytes(4,"little");ht=0;a5=0
 for j in range(G):
  a5+=1;nm=min(cz,ae[c8*G+j])
  if nm>0:
   jb=j.to_bytes(4,"little");ct=0
   while True:
    uv=st.unpack_from("<I",hl.sha256(b"R39-E8U-BERN-v1"+sb+tb+jb+ct.to_bytes(2,"little")).digest(),0)[0]
    if uv<gz:vu=uv%cz;break
    ct+=1
   if vu<nm:ht+=1
 assert a5==G and 0<=ht<=G;L+=ht;A.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"trial_id":ti,"cv_count":a5,"hit_count":ht}})
assert len(A)==bu
if bu==256:
 assert L>0
 if bs[0]["seed"]==ak:assert L==77,L
sys.stdout.write(json.dumps({"schema_version":1,"trials":A},separators=(",",":"),sort_keys=True))
