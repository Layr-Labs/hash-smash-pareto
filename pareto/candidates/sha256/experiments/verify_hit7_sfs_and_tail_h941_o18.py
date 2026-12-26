from decimal import Decimal,localcontext;from fractions import Fraction as Fr;import hashlib,json,lzma,math,struct,sys;M=0xFFFFFFFF;DW=[0]*8+[0x80000000,0xeeffe000,0x80000000,0xebfbc9a8,0xffdfd000,0,0,0];K=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39]);b7,da,ag,a4,Q,aa,aw=0xfcccee0e,0x7cccee4e,0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15;dc,de,ah,b8,S,ai,ab,a5=0x907c348b,0x907c34a3,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71;en,cp,T,b9,a6,b_=0x7d7caace,0x3b283423,0x00100040,0xf9fe0000,0x2013fe40,0xe0040000;cq,a8,ax,ay,az,a_,ba=0x7856f806,0xffffffff,0x7fffffa9,0x00203000,0x11002000,0xfef7c801,0x01084801;aj,ak,bb=0x01186a41,0x00082040,'67.736240'
def ep(s,nb):
 n=0
 for c in s:o=ord(c);n=n*91+(o-33)-(o>34)-(o>61)-(o>92)
 return n.to_bytes(nb,"big")
bd=lzma.decompress(ep(")[iHylER?A>+5i3W3l5O#(2Nj[]#MWfU{:FS[-cGR6YJczgM7%+Io^*}$>#^ITcp>`Rg^WcR4H~4X!ewfl>;ekZ$+{Hd2*bhHo<KlB+J`n4Qz(+Zaz0wD5r{|/$/vIF2m,Dn5|yiV;']Qv-O'0h.KEb#7UXC!G_h_,bl>u:ed7bv$ZRPRdiVU;8BD6];&]7LR#gU9ZE?tk%_E5}/'Fu3Q*'LvZCTI.Kf.yWv`C^fl4-Z'A&KbO)%isu~|E:xf,1q5}&<WV:|B<<O7|SCMFePbC3[M6Cp<][j4rOJ-`88>RjoKEH:ECUB_cYF[!Tt>66#OEw)ItoU~DnP#H9t}C*$0;0X2vuvmf[fZw9m-8a~jTuY&c_#(S?2q}nf.21U#rB'BlWG$lXNt,|;<U~<Y7'lyv!:S!xalC/c_sd~ABe%L0$)^Lcq0+2HCiC>3uVVGt_~Xg-Z_ibBuzZ}qg?[r)-0dkzbrxtlcpJEk49#L>.zwb@(sP&^k90:>c,PCpBP!WeY(rX1a5M*qoY?UEfb%D)U&5m5^6Jev{UxW-7c9K<*S#wWWI!Fu*4j{xC#TZ^mvo]C(bN<*ys&@w#?'Ym9YXBlsA<)*%4HWYyzL2tlGy5<SEL_E)?ale>pL9N0L3Pm#YTCB#NuiBJpWFH|Ia}eIVR?nta,5M:r^CIJ)xs{'4n}^+;<$MXWw@X?OJ1h>MXAAtd9TeuKiCv%#^#M~Pxbjn5$bb%(6D`Eu5enG7)>W4K<!mv7#kP0T3JP22kA6E<#O}X<LfYj`%(F;+di}jIJtNMBt[I`I5(;9}RA<y81W'aG6`B['%Ql/14:E4&4'qVS6K(gc5+[8P'v}2BV;9@e!o'yo:Gie:`iHN^P-H+B2QN<PmGl%,z)SM1EwMjY-G^}a2am{0[QU+2?L:'_e~:)b2YDyJ*S~D:s4nWSii%74x~Rq-z>IBg#A63fH4LMtq})8Rits#u-dzS|X*lM[br4jz`h?DJAr,H<2ZjiH.!Z:AG?aya~6>hvQX&9f^veK{]k}FuO%HXr/oc]4#zIZ|;F]#l*n{(}`*'?Y}x;_~J~D8;jXW8dB:#%6rk5up*vj@g0N,<[cqgc^WQs80RR:MZM>l(^WI4+B2H[-a/baZ$<xdN.Hg_h4.{hw@;Vn~*BZwS6M2y#V;gDFtEERpB},01MgyJ(gp_j)Y%,XF>XZZQiJ_LU['E]<i|PiO!`",979),3,None,[{"id":33,"lc":3}]);cc=struct.unpack_from("<18I",bd,0);dh=bd[72:88].hex();fq=struct.unpack_from(">4I",bd,72);be=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in cc for k in range(4));B=tuple(x for d in be for x in(d,(d-0x00200000)&M));cr=tuple((d^s,c<<14)for d,c in((0x40017cc1,600),(0x3ffe8341,512),(0x400184c1,345),(0x400284c1,345),(0x40027cc1,344),(0x3ffd8341,256),(0x3ffe7b41,256),(0x3ffd7b41,256),(0x3ffd8441,341),(0x3ffe8441,341),(0x3ffd7c41,340),(0x3ffe7c41,340),(0x40017bc1,272),(0x400183c1,272),(0x40027bc1,272),(0x400283c1,272))for s in(0,0x80000000));eq=tuple((struct.unpack_from('>I',b,i)[0],b[i+4:i+36].hex(),b[i+36:i+84].hex(),b[i+84:i+116].hex())for b in(bd[88:552],)for i in range(0,464,116));di=tuple((struct.unpack_from('>I',b,i)[0],struct.unpack_from('>I',b,i+4)[0],b[i+8:i+40].hex(),b[i+40:i+88].hex(),b[i+88:i+120].hex())for b in(bd[552:],)for i in range(0,480,120));R=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);G=lambda x,y,z:((x&y)^((~x&M)&z))&M;q=lambda x,y,z:((x&y)^(x&z)^(y&z))&M
sg=lambda s,bs:sum(-(1<<b)if s&(1<<i)else 1<<b for i,b in enumerate(bs));mp=lambda f,e:0 if not f else(e if f==1 else 1-e)
def V(J,r,w):a,b,c,d,e,f,g,h=J;t1=(h+S1(e)+G(e,f,g)+K[r]+w)&M;t2=(S0(a)+q(a,b,c))&M;return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def dk(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 s=list(cv);A=[];E=[]
 for r in range(39):s=V(s,r,w[r]);A.append(s[0]);E.append(s[4])
 return A,E,w,''.join(f'{(cv[i]+s[i])&M:08x}'for i in range(8))
def H(d):return(((aw+d)&M,Q,ag,b7,(ab+d)&M,S,ah,dc),((aw+d)&M,aa,a4,da,(a5+d)&M,ai,b8,de))
def l(d):al,L,U=(aw+d)&M,(ab+d)&M,(a5+d)&M;C=(cq+(S1(L)-S1(ab))+(G(L,S,ah)-G(ab,S,ah)))&M;W=(S0(al)+q(al,Q,ag)-b7)&M;return al,L,U,C,W
def D(a1,d):
 al,L,U,C,W=l(d);dl=(C+a1)&M;cs=(C+W+a1)&M;dm=(b_+(G(dl,U,ai)-G(dl,L,S)))&M
 if(a6+dm)&M!=T:return 0
 ce=(cs+0x80000000)&M;ct=((S0(ce)-S0(cs))+(q(ce,al,aa)-q(cs,al,Q)))&M;return int((dm+ct)&M==0)
def mD(ds,N,sh,dd,dx,rq):
 for i,(rd,xp)in enumerate(ds):
  bt=1<<(sh+i);rq|=bt if(xp&N).bit_count()&1 else 0
  for b in range(32):
   if b and(rd>>b)&1:dd[b]|=bt
   if(xp>>b)&1:dx[b]|=bt
 return rq
def bq(d):
 o=[]
 def f(b,c,pm,N,xe):
  if b==32:o.append((pm,N,xe));return
  db=(d>>b)&1
  if c==db:f(b+1,c,pm,N,xe)
  else:bt=1<<b;f(b+1,0,pm|bt,N,xe|bt);f(b+1,1,pm|bt,N|bt,xe|bt)
 f(0,0,0,0,0);return o
def cu(bu,pm):
 fm=~pm&M;N={};F=[]
 for j in range(31):
  if not bu>>j&1:continue
  rt=1<<(j+6)%32|1<<(j+11)%32|1<<(j+25)%32;xf=rt&fm;xp=rt&pm;rd=1<<j+1
  while xf:
   lb=xf&-xf
   if lb in N:a,b,c=N[lb];xf^=a;rd^=b;xp^=c
   else:N[lb]=(xf,rd,xp);break
  if not xf:F.append((rd,xp))
 return len(N),F
def bv(es,tg,pb=None):
 t=0
 for pm,N,xe in es:
  if pb is not None:
   if pm&0x80000000 and N>>31&1!=pb:continue
   pm|=0x80000000;N=N|0x80000000 if pb else N&0x7fffffff
  M1=s1(xe);Dv=(M1-tg)&M
  if Dv&1:continue
  r=Dv>>1;bu=M1&0x7fffffff
  if r&~bu:continue
  sp=s1(N);pi={};ok=1
  for j in range(31):
   if not bu>>j&1:continue
   xf=(1<<(j+17)%32|1<<(j+19)%32|(1<<j+10 if j+10<32 else 0))&~pm;rh=r>>j&1^sp>>j&1
   while xf:
    lb=xf&-xf
    if lb in pi:a,b=pi[lb];xf^=a;rh^=b
    else:pi[lb]=(xf,rh);break
   if not xf and rh:ok=0;break
  if ok:t+=1<<32-pm.bit_count()-len(pi)
 return t
et=[sum(1<<i for i,bs in enumerate(((11,22,31),(8,20,31),(10,19,31)))if j in bs)for j in range(32)];do=[sum(1<<i for i,bs in enumerate(((12,17,31),(26,31,13),(31,4,18)))if j in bs)for j in range(32)]
def cw(L,U,a7,W,eu=0,ev=0):
 ew=(T-a6-b_)&M;ct=(a6-T)&M;ac=[];ad=0
 for s in range(8):
  ex=(ct-sg(s,(9,18,29)))&M;F={32:1};a2=[]
  for b in range(32):
   df,dg=((U>>b)&1)-((L>>b)&1),((ai>>b)&1)-((S>>b)&1);cf,kb,dq=(ew>>b)&1,(W>>b)&1,(ex>>b)&1;av,l6,r6,pm,ms=(a7>>b)&1,(Q>>b)&1,(aa>>b)&1,et[b],b==31;eo=(((ev>>b)&1),)if(eu>>b)&1 else(0,1);nd={};tb={}
   for J,w in F.items():
    br,ca,cm,p=(J>>5)-1,(J>>4)&1,(J>>3)&1,J&7
    for e in eo:
     v=(df if e else dg)-br
     if(v+4)&1!=cf:continue
     nb=(cf-v)>>1
     if nb<-1 or nb>1:continue
     sa=e+kb+ca;a=sa&1;ar=a^ms;sm=((a&av)^(a&l6)^(av&l6))+dq+cm
     if sm&1!=((ar&av)^(ar&r6)^(av&r6)):continue
     ns=(((nb+1)*2+(sa>>1))*2+(sm>>1))*8+(p^(pm if a else 0));nd[ns]=nd.get(ns,0)+w;tb[(J,e)]=ns
   F=nd;a2.append(tb)
   if not F:break
  if len(a2)==32:
   sc=sum(w for J,w in F.items()if J&7==s)
   if sc:ad+=sc;ac.append((a2,{J:0 for J in F if J&7==s}))
 if not ad:return 0,[],[]
 cy=[a for _,a in ac];nx=[None]*32
 for b in range(31,-1,-1):
  ey={};nb=[];nc=[]
  for i,(a2,_)in enumerate(ac):
   ez=cy[i];dr={}
   for J in{x for x,_ in a2[b]}:
    c0,c1=(ez.get(a2[b].get((J,e)),-1)for e in(0,1))
    if c0<0 and c1<0:continue
    k=(c0,c1);fi=ey.setdefault(k,len(nb))
    if fi==len(nb):nb.append(k)
    dr[J]=fi
   nc.append(dr)
  cy=nc;nx[b]=nb
 a3=sorted({c[32]for c in cy if 32 in c});lv=set(a3);tr=[]
 for b in range(32):
  tb={};nl=set()
  for J in lv:
   ed=tuple((c,e)for e,c in enumerate(nx[b][J])if c>=0)
   for c,_ in ed:nl.add(c)
   if ed:tb[J]=ed
  tr.append(tb);lv=nl
 return ad,a3,tr
dt={};du={};bf={}
def cz(c9):
 g=dt.get(c9)
 if g is not None:return g
 pm,N,xe=c9;M1=S1(xe);X=ba&~xe;pl=pm|X;rk,e3=cu(M1&0x7fffffff,pl);dd=[0]*32;dx=[0]*32;rq=mD(e3,N,0,dd,dx,0);g=(M1,X,pl,rk,tuple(dd),tuple(dx),rq,M1&0x7fffffff,32-pl.bit_count()-rk,tuple(range(32)));dt[c9]=g;return g
def c2(L,U,a3,tr,c9):
 pm,N,xe=c9;M1,X,pl,rk,dd,dx,rq,e4,sh,_=cz(c9);bc=(M1+cg)&M;em=[0]*32;bm=[0]*32
 for b in range(32):
  if xe>>b&1:
   if N>>b&1:bc=(bc+((U>>b&1)-1<<b))&M;em[b]=2
   else:bc=(bc-((L>>b&1)<<b))&M;em[b]=1
  elif X>>b&1:
   d=(U>>b&1)-(L>>b&1);bm[b]=2 if d==1 else 1 if d==-1 else 0
   if d==-1:bc=(bc-(1<<b))&M
 ch=1<<rk;am=ch<<2;F={s*am:1 for s in a3};bg=ch-1
 for b in range(32):
  cb,al,d0,x0,e0,b0,tb=bc>>b&1,e4>>(b-1)&1 if b else 0,dd[b],dx[b],em[b],bm[b],tr[b];nd={};ng=nd.get
  for Z,w in F.items():
   J=Z//am;rm=Z%am;cd=rm>>rk;p=rm&bg;ed=tb.get(J)
   if not ed:continue
   for ns,e in ed:
    ie=cb+mp(e0,e)+cd;ae=ns*am
    for x in((0,1)if b0 else(0,)):
     sm=ie+(mp(b0,x)if b0 else 0);db=sm&1
     if not(db and not al):nk=ae+((sm>>1)<<rk)+(p^(d0 if db else 0)^(x0 if b0 and x else 0));nd[nk]=ng(nk,0)+w
  F=nd
  if not F:return 0
 return sum(w for Z,w in F.items()if(Z&bg)==rq)<<sh
def c3(c9,c0):
 Z=(c9,c0);g=du.get(Z)
 if g is not None:return g
 m9,v9,x9=c9;m0,v0,x0=c0;M9,M0=S1(x9),S1(x0);X=ba&~x9;bx=(X|x0&~x9)&~m9;by=x9&~x0&~m0;mj,nj=m9|bx,m0|by;r9,d9=cu(M9&0x7fffffff,mj);r0,d0=cu(M0&0x7fffffff,nj);I=(M0+a_)&M;bw=[0]*32;dv=[0]*32;dy=[0]*32
 for b in range(32):
  bt=1<<b;i9,i0,p9,q9,p0,q0=x9>>b&1,x0>>b&1,m9>>b&1,v9>>b&1,m0>>b&1,v0>>b&1
  if i0 and i9:I=(I+((-q9 if q0 else(q9^1)-1)<<b))&M;bw[b]=1 if q0 else 2
  elif i0:
   if p9:I=(I+((-q9 if q0 else q9-1)<<b))&M;bw[b]=1 if q0 else 2
   else:I=(I-bt)&M;dv[b],bw[b]=(2,1)if q0 else(1,2)
  elif i9:
   if p0:I=(I+((-q0 if q9 else q0)<<b))&M
   else:dy[b]=2 if q9 else 1;I=(I-(bt if q9 else 0))&M
 ci=[0]*32;cj=[0]*32;dz=[0]*32;d1=[0]*32;rq=mD(d0,v0,len(d9),cj,d1,mD(d9,v9,0,ci,dz,0));rk=len(d9)+len(d0);e5,e6=M9&0x7fffffff,M0&0x7fffffff;g=(X,bx,by,rk,rq,64-mj.bit_count()-nj.bit_count()-r9-r0,tuple((I>>b&1,e5>>(b-1)&1 if b else 0,e6>>(b-1)&1 if b else 0,ci[b],cj[b],dz[b],d1[b],bw[b],dv[b],dy[b],bx>>b&1,by>>b&1)for b in range(32)));du[Z]=g;return g
def bz(L,U,a3,tr,c9,c0):
 m9,v9,x9=c9;X,bx,by,rk,rq,sh,bs=c3(c9,c0);M9=S1(x9);Y=(M9+cg)&M;c4=[0]*32;d2=[0]*32
 for b in range(32):
  i9,p9,q9=x9>>b&1,m9>>b&1,v9>>b&1
  if i9:
   if q9:Y=(Y+((U>>b&1)-1<<b))&M;c4[b]=2
   else:Y=(Y-((L>>b&1)<<b))&M;c4[b]=1
  elif X>>b&1:
   d=(U>>b&1)-(L>>b&1)
   if p9:Y=(Y+((0 if q9 else d)<<b))&M
   else:d2[b]=2 if d==1 else 1 if d==-1 else 0;Y=(Y-(1<<b if d==-1 else 0))&M
 d3=rk+2;c5=rk+4;ck=(1<<rk)-1;F={s<<c5:1 for s in a3}
 for b in range(32):
  tb=tr[b];e7,e8,e9,u0,u1,v1,w1,f1,g1,h1,xb,yb=bs[b];e_,f0,g0=Y>>b&1,c4[b],d2[b];nd={};ng=nd.get
  for Z,w in F.items():
   J=Z>>c5;ed=tb.get(J)
   if not ed:continue
   fa=(Z>>d3)&3;fb=(Z>>rk)&3;p=Z&ck
   for ns,e in ed:
    fc=e_+mp(f0,e)+fa;fd=e7+mp(f1,e)+fb;ae=ns<<c5
    for x in((0,1)if xb else(0,)):
     d4=fc+(mp(g0,x)if xb else 0);d5=d4&1
     if d5 and not e8:continue
     fe=(d4>>1)<<d3;px=p^(u0 if d5 else 0)^(v1 if xb and x else 0);ff=fd+(mp(g1,x)if xb else 0)
     for y in((0,1)if yb else(0,)):
      d6=ff+(mp(h1,y)if yb else 0);d7=d6&1
      if not(d7 and not e9):nk=ae|fe|((d6>>1)<<rk)|(px^(u1 if d7 else 0)^(w1 if yb and y else 0));nd[nk]=ng(nk,0)+w
  F=nd
  if not F:return 0
 return sum(w for Z,w in F.items()if(Z&ck)==rq)<<sh
cg,a_=0xffffe200,0xfef7c801
def fg(x9,x0,p0):
 Z=(x9,x0,p0);v=bf.get(Z)
 if v is not None:return v
 if x9&x0:bf[Z]=0;return 0
 nd=(-T)&M;a9,a0,l0=[[(u>>b)&1 for b in range(32)]for u in(x9,x0,p0)];ad=0
 for s in range(8):
  d8=(nd-(sg(s,(6,20,25))&M))&M;F=[0]*16;F[0]=1
  for b in range(31):
   tb,m,nq=(d8>>b)&1,do[b],[0]*16
   if not a0[b]:
    sh=0 if a9[b]else 1
    for c in(0,1):
     sm=tb+c
     if sm&1:continue
     bi,bo=c<<3,(sm>>1)<<3
     for p in range(8):
      v=F[bi|p]<<sh
      if v:nq[bo|p]+=v;nq[bo|(p^m)]+=v
   else:
    a,r2=l0[b],l0[b]^1
    for c in(0,1):
     bi=c<<3
     for e2 in(0,1):
      sm=(0 if e2 else a)+tb+c
      if sm&1!=(0 if e2 else r2):continue
      bo,px=(sm>>1)<<3,m if e2 else 0
      for p in range(8):
       v=F[bi|p]
       if v:nq[bo|(p^px)]+=v
   F=nq
  tb,m=(d8>>31)&1,do[31];eo=(1,)if a9[31]else((0,)if a0[31]else(0,1));fo=(l0[31],)if a0[31]else(0,1);wt=1+a0[31]
  for c in(0,1):
   bi=c<<3
   for e1 in eo:
    for e0 in fo:
     for e2 in(0,1):
      if((e1 if e2 else e0)+tb+c)&1==(e1 if e2^1 else e0^a0[31]):ad+=F[bi|(s^(m if e2 else 0))]*wt
 bf[Z]=ad;return ad
def t0():
 dj=int(len(cc)==18 and len(be)==72 and len(set(B))==144 and all(d in set(B)for d in be));iv=0
 for d in B:al,L,U,C,W=l(d);sl,sr=H(d);l8,r8=V(sl,18,0),V(sr,18,0);cl,cn=(cp+d)&M,(cp+d+0x80000000)&M;iv+=(al>>31&1 and(U-L)&M==a_ and L^U==ba and(S1(U)-S1(L))&M==ax and(G(U,ai,b8)-G(L,S,ah))&M==a8 and(q(al,aa,a4)-q(al,Q,ag))&M==((q(aw,aa,a4)-q(aw,Q,ag))&M)and l8[4]==C and l8[0]==(C+W)&M and r8[4]==l8[4]and(r8[0]-l8[0])&M==0x80000000 and(s1(cn)-s1(cl))&M==ay and(s0(cn)-s0(cl))&M==az)
 iv=int(iv==144);sb=ss=0
 for sh,d,ds,fh,mh,eh in[(0,0,*x)for x in eq]+[(1,*x)for x in di]:
  cv,mL=struct.unpack('>8I',bytes.fromhex(fh)),struct.unpack('>16I',bytes.fromhex(mh+dh));mR=[(mL[i]+DW[i])&M for i in range(16)];AL,EL,wL,hL=dk(cv,mL);AR,ER,wR,hR=dk(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)];ok=(not sh or(d!=0 and d in B))and mL!=mR and hL==hR==eh and(s0(mR[11])-s0(mL[11]))&M==ds and EL[8]==0x8a4d80cb and AL[17]==AR[17]==(aw+d)&M and EL[17]==(ab+d)&M and ER[17]==(a5+d)&M and wL[16]==en and wL[17]==(cp+d)&M and(AR[18]-AL[18])&M==0x80000000 and ER[18]==EL[18]and D(wL[18],d)and not any(dw[18:24])and dw[24]==0x06020000 and dw[25]==0 and dw[26]==0x80000000 and not any(dw[27:])
  if sh:ss+=ok
  else:sb+=ok
 b1,fj,b2=bq(T),bq(b9),bq(0x06020000);an=int(len(b2)==110 and len(cr)==32 and len({ds for ds,_ in cr})==32 and all(c6%16384==0 and bv(b2,-ds&M)==c6 and bv(b2,-ds&M,0)==bv(b2,-ds&M,1)==c6//2 for ds,c6 in cr));ao=int(bv(bq(0x80000000),0x00203000)==1<<29);af=1;bh=[];c7=674981706752757859719190650290176;d_={x9:[(c0,c8)for c0 in fj if(c8:=fg(x9,c0[2],c0[1]&c0[2]))]for x9 in{c[2]for c in b1}}
 for d in B:
  al,L,U,_,W=l(d);ma,sa,ta=cw(L,U,al,W,0,0)
  if ma!=524288:af=0
  ea=sum(bz(L,U,sa,ta,c9,c0)*c8 for c9 in b1 if d_[c9[2]]and c2(L,U,sa,ta,c9)for c0,c8 in d_[c9[2]]);bh.append((d,ea,Fr(ea,1<<165)*Fr(9830400,1<<32)*Fr(1,8)))
 co,ap,aq,_,bj=l(0xf7e00c8c);_,eb,ec=cw(ap,aq,co,bj,0,0);b3=sum(c2(ap,aq,eb,ec,c)for c in b1);_,ee,ef=cw(ap,aq,co,bj,aj,ak);c_=sum(c2(ap,aq,ee,ef,c)for c in b1);at=int(0<c_<b3)
 with localcontext()as cx:cx.prec=50;ub=Fr(Decimal(2)**(-Decimal(bb)))+Fr(1,10**45);hb=Fr(Decimal(2)**(-Decimal('67.700293')))-Fr(1,10**45)
 bk=min(p for _,_,p in bh);bl=max(p for _,_,p in bh);au=int(bk>=ub and bl<=hb);b4=math.log2(float(bk));b5=sum(float(Fr(n,c7))for _,n,_ in bh)/144.0;bn=int(af and au and all(p>0 for _,_,p in bh)and at);a0=int(dj and iv and sb==4 and ss==4 and an and ao and bn);assert a0;return{"all_trial0_ok":a0,"octets_cnt":18,"pairs_cnt":72,"targets_cnt":144,"s17star_invar_ok":iv,"disjoint_144_ok":dj,"sfs_total_ok":sb+ss,"m1a_all144_524288":af,"r26_32cls_b31_ok":an,"r28_1of8_ok":ao,"tau_67_736240_ok":au,"min_p5a_log2":round(b4,12),"max_p5a_log2":round(math.log2(float(bl)),12),"mean_p5a_ratio":round(b5,12),"old_emask_fn_dB0":at,"p5a_all144_exact_ok":bn}
def tn(tr,sd):
 eg=hashlib.shake_256(bytes.fromhex(sd)).digest(512);dn=np=fn=ei=ej=0;rc=[0]*4;fk=((0xbffe833f,0x3ffe833f),(0xc0017cbf,0x40017cbf),(0xbffe7b3f,0x3ffe7b3f),(0xc0027cbf,0x40027cbf))
 for ek,(rv,b6)in enumerate(zip(struct.unpack('>64I',eg[:256]),struct.unpack('>64I',eg[256:]))):
  d=B[(tr*64+ek)%144];sl,sr=H(d);_,_,_,C,_=l(d);a1=rv if ek&1 else((rv&~0x07086a01|0x04082000)-C)&M;l8,r8=V(sl,18,a1),V(sr,18,a1);l9,r9=V(l8,19,0),V(r8,19,0);e=l8[4];bp=D(a1,d);fl=(r9[4]-l9[4])&M==T and r9[0]==l9[0]
  if fl:
   dn+=1;np+=bp;fn+=int(not bp);l0,r0=V(l9,20,0),V(r9,20,0)
   if(r0[4]-l0[4])&M==b9 and r0[0]==l0[0]:ei+=int(e&aj!=ak)
  else:fn+=int(bool(bp))
  dw=(s1((b6+0x06020000)&M)-s1(b6))&M
  for c in range(4):rc[c]+=dw in fk[c]
  ej+=(s1((b6+0x80000000)&M)-s1(b6))&M==0x00203000
 assert not fn;return{"probes_cnt":64,"r18_pass_denom":dn,"s18_exact_pass":np,"s18_fn_cnt":fn,"s18_old_emask_fn":ei,"r26_t1":rc[0],"r26_c1":rc[1],"r26_c2":rc[2],"r26_c0":rc[3],"r28_hit_cnt":ej}
fp=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(t["trial"])==0 else tn(int(t["trial"]),t["seed"])}for t in fp["trials"]]},separators=(",",":"),sort_keys=True))
