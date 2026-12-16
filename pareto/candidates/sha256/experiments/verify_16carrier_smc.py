"""16-carrier (120/120 disjoint) SFS witness + P1-D1 replay, 7x4096 Chan-LCB & Same-CV SMC."""
import base64 as b6,hashlib as hl,json,lzma,math,random,struct as st,sys;_q=math.sqrt;_y=math.log2;_e=enumerate;_v=list;M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;uf=st.unpack_from;K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;08ejYh3^UfFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!h?zd&>N54};xIvIxW){db;X)X2E2`lhK1bZEBbi_$Hl5KCvV5FeMN-Gr>>Tx$SHWQdrG%#t1T)UH+Y?vtzB4fDyZj4J3}O)NDIm9U7_=`5Am++T7mw4!~;J3|Ii<!?KwNB+fO5x5z);Brd+i<vxf+)r(Q&<cbA=Ob9({zFapT-qux;>D{;C0dP&@<x&!J161Zp%#m*YgoO#3#{voO62RREX3%@^zzcUQPTP~*Db&nBI_n@tfW}JXnXCICR~8|tZCFhS8t<Pz8xPjuje?8zH=;rt9K`Qp*m@t0&SJHY1z*98WDjfW-E07Zz`&^U_DbUGr9*nEZtWU@mk0K30?U8^TgY<%saG^<?mFsp63ZhauhrGQpZ;r1}vf~hExiz9|EKP5rx}dDapwt%o5OTirG*RP#+W{u=hQ~y39}h<6Na!2KqctcED>ci`Ao%rFvfT(`fqLqGr62k#zvDEmqagevo9Wi;W%Hhk#XcL5Gr6`yL&|mW3?xrXsJKxmJS3rbr0b0R&Auwbf<DXNsLm8q7ubDkps@@6gmU;?_5vAanl6nMK^!g-e$XFTC@0*^n!rIi&`)E$Q}B?Cs|lq`T8k3qr*KPPmaSc417*dkx><#<|wOT$ciS$>FCfiOwpOehr9PbQwvvOgSjgW{zm5Hb)tj;n|raZzxfQlYLG^k$95f`GwxDP=hyb2E=7-E^HMN@!^S>C{t~A0**V3LYtJS`s+ea@%n@GHZO!VTEA+$+13$uE7b+^ijXC#qt7<PdL2I!7f2Ia;AkCs)!HbXCje+bQdTeaU>EpstX0Oi@5e5;f0Sfirjc;5(;f(#IDH@eu6jyz8%$7t!(HgZoa-lkdtt@elX-Rk>^F0Zl7SQ@*LGYk&ZHS6NwNMN*m%?DT9?R^dYqdXQ6K;SaKfxz8_r%E00D;!!VCZaMILTqvBYQl0ssI200dcD'));_W,_WS,_S,_M78,_SC=_B[:784],_B[784:980],_B[980:1314],_B[1314:1394],_B[1394:];D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);G16,G17=0xbca1c321,0x71e9ba98;rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);S0L=[S0(i)for i in R(65536)];S0H=[S0(i<<16)for i in R(65536)];S1L=[S1(i)for i in R(65536)];S1H=[S1(i<<16)for i in R(65536)]
def cN(j,m,k):
 w=_v(m)+[0]*(k-16)
 for i in R(16,k):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=j;A=[];E=[]
 for r in R(k):l=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;n=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+l)&M;d=c;c=b;b=a;a=(l+n)&M;A+=[a];E+=[e]
 return[(i+v)&M for i,v in zip(j,(a,b,c,d,e,f,g,h))],A,E,w
def bs0():
 g=[s0(1<<j)for j in R(32)];f=[sum(1<<j for j in R(32)if(g[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(f[r]>>c)&1);f[c],f[p]=f[p],f[c]
  for r in R(32):
   if r!=c and((f[r]>>c)&1):f[r]^=f[c]
 return[sum(1<<i for i in R(32)if(f[i]>>(32+j))&1)for j in R(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def pc(*p):
 f=g=h=0
 for b,c in p:
  k=1<<b;f|=k
  if c in"1u":g|=k
  if c in"un":h|=k
 return f,g,h
chd=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1]);cdj=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]));A=(pc((30,"u")),pc((31,"u"),(30,"n")),pc((31,"n"),(30,"n")));E8=(pc((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),pc((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")));E9=pc((19,"u"),(5,"n"));EQ=(0,0,0);E0=(pc((25,"u"),(24,"u"),(16,"u")),pc((26,"u"),(25,"n"),(24,"u"),(16,"u")),pc((25,"u"),(24,"u"),(17,"u"),(16,"n")),pc((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")));E2=(A[0],A[2],A[1]);E3=(pc((30,"0")),EQ);CS=((0,0,0,0,0,1),(1,0,0,0,0,0),(0,0,0,1,0,1),(0,0,0,2,1,1),(0,0,1,0,0,1),(2,0,0,0,0,0),(0,1,2,0,0,1),(0,0,1,1,0,1),(0,0,1,2,1,1),(1,0,0,1,0,0),(1,0,0,2,1,0),(1,0,1,0,0,0),(0,1,2,1,0,1),(0,1,2,2,1,1),(1,1,2,0,0,0),(0,1,3,0,0,1));CR=[({18:A[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]},r)for a,b,c,d,e,r in CS]
def eam(f,d):
 h,j,m=f;c=(d^m)&M
 if c&1:return None
 g=c>>1
 if(((~(d^c))&(M>>1))&(d^g))!=0:return None
 k=(d^c)&(M>>1);l=k&g
 if(h&k&(j^l))!=0:return None
 return(h|k,(j&h)|l)
def rt(f,r):g,n,h,o,t,u=f;m=(s1(u[r-2])-s1(t[r-2])+u[r-7]-t[r-7]+s0(u[r-15])-s0(t[r-15])+D16[r-16])&M;q=(g[r-4]+n[r-4]+S1(n[r-1])+ch(n[r-1],n[r-2],n[r-3]))&M;s=(h[r-4]+o[r-4]+S1(o[r-1])+ch(o[r-1],o[r-2],o[r-3]))&M;j=(-g[r-4]+S0(g[r-1])+mj(g[r-1],g[r-2],g[r-3]))&M;k=(-h[r-4]+S0(h[r-1])+mj(h[r-1],h[r-2],h[r-3]))&M;l=(s-q+m)&M;return(q+K[r])&M,j,k,m,l,(l+k-j)&M
def sp(f,v,q,j,k,m,l):g,n,h,o,t,u=f;w=(v+l)&M;s=(v-q)&M;return(g+[(v+j)&M],n+[v],h+[(w+k)&M],o+[w],t+[s],u+[(s+m)&M])
def bbs(m,n):_,f,h,k=cN(m,n,18);_,g,j,l=cN(m,[(n[i]+D16[i])&M for i in R(16)],18);return(f,h,g,j,k,l)
def ls_(F,f,aJ):
 ab,ad,W=CR[F];X=random.Random(aJ);aF=X.randbytes;aN=st.unpack;av,ar,aw,at=S0L,S0H,S1L,S1H;az=(24576,3072,3072,128,256)
 for _ in R(6):
  aE=[f];aC=1
  for au,aI in _e(R(18,23)):
   U=ad[aI+1];I,J,P=U;al=(I==0 and P==0);aD=[];aj=az[au];aq=f"<{aj}I";aB=4*aj;aA=24 if au==0 else 12
   for p in aE:
    aG,af,ag,ak,ai,ah=rt(p,aI)
    if ak!=0:continue
    an=eam(ad[aI],ai);Y=eam(ab[aI],ah)
    if an is None or Y is None:continue
    aL,aM=an;l,n=Y;T=(~aL)&M;Z,ao,aa,ap,_,_=p;C=(aa[aI-3]+ap[aI-3]-Z[aI-3]-ao[aI-3])&M;N,O,Q,S=ao[aI-1],ao[aI-2],ap[aI-1],ap[aI-2];g,h=N^O,Q^S;o,q,w,x,s,y=Z[aI-1],Z[aI-2],aa[aI-1],aa[aI-2],Z[aI-3],aa[aI-3];t,z,u,B=o&q,w&x,o|q,w|x;L=(ai==0 and N==Q and O==S)
    if L and eam(U,C)is None:continue
    aH=aN(aq,aF(aB))
    if L:
     j,H=Z[17],ao[17]
     for v in aH:
      aQ=(v&T)|aM;aP=(aQ+af)&M
      if l and(aP&l)!=n:continue
      aR=(aQ+ag)&M
      if(C-y+(av[aR&0xffff]^ar[aR>>16])+(z|(aR&B))+s-(av[aP&0xffff]^ar[aP>>16])-(t|(aP&u)))&M:continue
      if aI==18 and W and((((j^aP)>>16)&1)|(((j^aP)>>24)&1)|(((j^aP)>>26)&1)|(((j^aP)>>30)&1)|((((aP>>10)^(j>>21))&1))|((((aP>>7)^(aP>>19))&1)^1)|((((aP>>9)^(aP>>18))&1)^1)|(((H^aQ)>>5)&1)|(((H^aQ)>>19)&1)):continue
      aD+=[sp(p,aQ,aG,af,ag,ak,ai)]
      if len(aD)>=aA:break
    else:
     for v in aH:
      aQ=(v&T)|aM
      if l:
       aP=(aQ+af)&M
       if(aP&l)!=n:continue
      aS=(aQ+ai)&M;V=(C+(aw[aS&0xffff]^at[aS>>16])+(S^(aS&h))-(aw[aQ&0xffff]^at[aQ>>16])-(O^(aQ&g)))&M
      if al:
       if V:continue
      else:
       ac=(V^P)&M
       if ac&1:continue
       ae=ac>>1;G=V^ac;D=G&(M>>1)
       if((~G&(M>>1))&(V^ae))or(I&D&(J^(D&ae))):continue
      if not l:aP=(aQ+af)&M
      aR=(aS+ag)&M
      if(V-y+(av[aR&0xffff]^ar[aR>>16])+(z|(aR&B))+s-(av[aP&0xffff]^ar[aP>>16])-(t|(aP&u)))&M:continue
      aD+=[sp(p,aQ,aG,af,ag,ak,ai)]
      if len(aD)>=aA:break
    if len(aD)>=aA:break
   if not aD:aC=0;break
   aE=[aD[X.randrange(len(aD))]for _ in R(24)]
  if aC:
   aK=0
   for _,_,_,_,aO,_ in aE[:8]:
    m=_v(aO[:16])
    for k,aI in _e(R(18,23),3):m[k]=s0i((aO[aI]-s1(aO[aI-2])-aO[aI-7]-m[k-1])&M)
    E=m+[0]*7
    for i in R(16,23):
     E[i]=(s1(E[i-2])+E[i-7]+s0(E[i-15])+E[i-16])&M
     if E[i]!=aO[i]:aK+=1
   return 1,aK
 return 0,0
def tcf(f,z=3.058751867879):g=z*z;h=g*z;j=h*g;k=j*g;l=k*g;v=float(f);return z+(h+z)/(4*v)+(5*j+16*h+3*z)/(96*v*v)+(3*k+19*j+17*h-15*z)/(384*v*v*v)+(79*l+776*k+1482*j-1920*h-945*z)/(92160*v**4)
CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,G16,G17)
def rmx(k,f,g,h,j):
 A=[k[3],k[2],k[1],k[0],f,g,h,j,*CO[:4]];E=[k[7],k[6],k[5],k[4]]+[0]*8+_v(CO[4:8])
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 return[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+_v(CO[8:12])
def main():
 X=json.loads(sys.stdin.read());g=sum(any(cdj(CR[i][0][r],CR[j][0][r])or cdj(CR[i][1][r],CR[j][1][r])for r in R(18,24))for i in R(16)for j in R(i+1,16));be=bd=V=ac=0;bc=_W+_WS
 for az in R(10):
  v=uf(">BB8I16I",bc,az*98);s,cv,aF=v[1],_v(v[2:10]),_v(v[10:26]);aG=[(aF[i]+D16[i])&M for i in R(16)];u,ae,ag,aj=cN(cv,aF,39);w,af,ah,_=cN(cv,aG,39);x,_,_,_=cN(cv,aF,64);y,_,_,_=cN(cv,aG,64);T=(u==w and x!=y and aF!=aG and aj[16]==G16 and aj[17]==G17 and all(chd(CR[s][0][r],ae[r],af[r])and chd(CR[s][1][r],ag[r],ah[r])for r in R(18,24)))
  if az<8:
   if(ag[18]&0x80829d01)==0x00020000 and((ah[19]-ag[19])&M)==0xfff80020 and ae[19]==af[19]:V+=1
   if T:bd+=1
   else:be+=1
  elif T:ac+=1
 def chv(h):m=sum(b[0]for b in h);j=sum(b[0]*b[1]for b in h)/m;t=sum(b[2]+b[0]*(b[1]-j)**2 for b in h);return m,j,t
 aL,aJ,aO,aV=uf(">BBHd",_S,0);W=12;aA=[];aB=[];aW=0;bb=1
 for _ in R(aL):
  tr,J,ax,ba=uf(">BBII",_S,W);W+=10;aW+=ax
  if ba!=aO:bb=0
  bl=[uf(">Hdd",_S,W+18*j)for j in R(aJ)];W+=18*aJ;nt,mn,ss=chv(bl);aC=_y(mn-aV*_q(ss/(nt-1))/_q(nt))
  if nt!=aO:bb=0
  (aA if tr==1 else aB).append(aC)
 aD,aE=min(aA),min(aB);H=int(bb==1 and abs(aV-tcf(aO-1))<1e-4 and aD>-74.3550 and aE>-75.2920 and abs(aD-(-74.354133))<1e-4 and abs(aE-(-75.291374))<1e-4);I=uf(">d",_M78,0)[0];al=[uf(">Hdd",_M78,8+18*j)for j in R(2)];am=[uf(">Hdd",_M78,44+18*j)for j in R(2)];aH,L,aP=chv(al);aI,N,aQ=chv(am);aa,ab=aP/(aH-1),aQ/(aI-1);ad=3.188815258638;aY=L+tcf(aH-1,ad)*_q(aa/aH);aZ=N+tcf(aI-1,ad)*_q(ab/aI);k=math.log(2800.0);B=N+_q(2.0*ab*k/aI)+7.0*I*k/(3.0*(aI-1));aw=269.1282169006*7.502882594626e-05*aZ;C=269.1282169006*7.502882594626e-05*B;f=int(aH==1024 and aI==631 and abs(_y(L)-(-149.407112))<1e-4 and abs(_y(aY)-(-149.274238))<1e-4 and abs(_y(N)-(-74.706362))<1e-4 and abs(_y(aZ)-(-74.600402))<1e-4 and abs(_y(B)-(-74.449332))<1e-4 and aw<(2.0**-78)and C<(2.0**-78));ai=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291))
 def fcv(v,bh):
  j=st.unpack(">7I",hl.shake_256(v+b"r39-v54-smc-cv").digest(28));bi=j[0]
  while((s0((bi+0x40000000)&M)-s0(bi))&M)!=0x087ff000:bi=(bi+0x9e3779b9)&M
  m=[0,0,j[6],*j[1:6],bi,*ai[bh],*CO[8:12]];m[1]=(G17-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(G16-s1(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+_v(CO[4:8]);a=[0]*8+_v(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):ao=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;z=(a[t+4]-ao)&M;a[t]=(e[t+4]-z)&M;e[t]=(z-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  h=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);return h,bbs(_v(h),m)
 ak=int(g==120 and bd==8 and be==0 and V==8 and ac==2 and H==1 and f==1);aR=(0,2);aT=set();U=[]
 for ay in X["trials"]:
  aX=ay["trial"];sd=bytes.fromhex(ay["seed"])
  if aX<2:cv,an=fcv(sd,aX&1);aT.add(cv);aM,aS=ls_(aR[aX],an,sd);P={"disj_120":g,"wit8_ok":bd,"wit8_p1d1_ok":V,"wit8_fail":be,"samecv_wit2_ok":ac,"lcb_chan_ok":H,"samecv_chan_ok":f,"reps":aO,"smc_hits":aW,"smc_stage_ok":aM,"samecv_lsmc_ok":1,"sched_fail":aS,"min_t1_lcb":round(aD,4),"min_t2_lcb":round(aE,4),"mode8_t_ucb_log2":round(_y(aZ),4),"mode8_dfmp_ucb_log2":round(_y(B),4),"ded_within_log2":round(_y(aw),4),"ded_ratio_2m78":round((2.0**-78)/aw,2),"distinct_live_cvs":1}if aX==0 else{"ok":ak,"smc":aM,"sf":aS}
  elif aX<4:
   v=uf(">8I5I",_SC,(0 if aX==2 else 3)*52);cv=v[:8];aT.add(cv);O=rmx(cv,*v[8:12]);l=rmx(cv,*v[8:11],v[12]);Q,Y=ls_(0,bbs(_v(cv),O),sd+b"g");S,Z=ls_(0,bbs(_v(cv),l),sd+b"p");P={"ok":ak,"smc":int(Q and S),"sf":Y+Z}
   if not(Q and S and Y==0 and Z==0):U[0]["observations"]["samecv_lsmc_ok"]=0
  else:
   cv,an=fcv(sd,aX&1);aT.add(cv);s=aX&15;aU=int.from_bytes(sd[:8],"big")|1;ap,aq,_=CR[s];E,F,G=aq[18];n,o,q=ap[18];aK=~E&M;aN,ar,at,D,av,au=rt(an,18);h=0
   for _ in R(256):
    aU=(aU+0x9e3779b97f4a7c15)&M6;z=((aU^(aU>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;bg=(((z^(z>>31))&M)&aK)|F;bf=(bg+ar)&M
    if(bg^((bg+av)&M))==G and(bf&n)==o and(bf^((bf+au)&M))==q:h+=1
   P={"ok":ak,"r18":h}
  U+=[{"trial":aX,"message_a_hex":None,"message_b_hex":None,"observations":P}]
 U[0]["observations"]["distinct_live_cvs"]=len(aT);sys.stdout.write(json.dumps({"schema_version":1,"trials":U},separators=(",",":")))
if __name__=="__main__":main()
