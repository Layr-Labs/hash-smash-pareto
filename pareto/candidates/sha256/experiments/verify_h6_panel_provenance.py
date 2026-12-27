import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W6,CA,CE,W5,W4_,W4=0x9ED25B84,0xB4D133C,0x8AA5001A,0x3F397EAB,0xEA045BA5,0xA1004F89
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200;DN=549755813888.;P=[p for p in range(2,175)if all(p%d for d in range(2,p))]
K=tuple(int(p**(1/3)%1*(1<<32))for p in P);RW=(0x4001843F,0xC03B998,0xFFE03000,0x1F59E2C,0x7CFC3E80);D4_,D5,D4=0xA020000,0xEEFFE000,0x8303C180
KB=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);KC=tuple(W5^sum(KB[k]for k in range(6)if(j>>k)&1)for j in range(64))
RG,WP,LM,KF=10935886610269420835565469696,65536,23838.988266066593,10;BH=(8192.*202752.*.125)/(1<<128);ES="92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0"
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1AdiLR|oJGkt8TvMoDLdwEH%SV@6{pXA}tWgS9kj*uFX!R$(P(O<$x<}a@@Q?AsT3d6+n<0}2s)*P$;X;4(;><Ivf6ww~@B5e%^iE9U?5%WX<6!s6$A$UQZZTy$cMU-DkG7-i6)hNgg>}znTC*E!izB5wVJ_Kcqn18lD8b(FkI^CBgTs!2s&>P#L@>A0ZpiZ##$D4_hl59NC4FD|<VUDyr`LjD-{jfSeAKMdT2%+B(M{}Md)&%_is{PTQg7mmej^`ubi!$Iy#;ih50)*HQ${CxkR_~##oQUQ{qA=0L*cGiDty`|@lx&V@_frslk57sM`5ZGMx{A4CX4sTiK&9rwJT!)6)2ZQ5GI4TZy%DfNl<r|zG4V?@x#Oe&?vn#qraODp*PS!KQN3#s!)t`n<$UKkSQ*g#iLX(|BAEixNx^#rRBxD?ytpMuSfV_`&p1y^XBp*FTJy#=0D`qDs761`(d@H%E=cFw53(6gpEgfUQwQkMn5+_qPq7T~b6c%Ra^G|~M>$fBzra39pIa&$a~>uk$;b@GXwRrf!*j2<qCVf=chUO_F|Qz!b&JduqO+?>$TxmI3@`}_tz*y-Vfq{)k}6k@(PIcB#^)3k2*!&;<NCnR!Vn*N<uMj~lqbxgrlY9ad8_&dZz1E``$f_<uuIH7Lw4c)9cMT!uPn(-d3}(0mCSxl*1L4|8~Wx>5X?yFZ)QB6(ZVnLFe3I6h+;kqlm$8SY~hR{(T^{d20zTWnn^fxx?Cd^<X)x0XoSE4l5AsstN)ra=elm9sb<4PP+ivRzt71P$pzV&k5vlw6d3nM$zYpZK`4&hFtLe__Qh@2rd}Iv)~yG(bHz;FM0+d0Tt=|nY<{342BA`VOE1M<y+pwTgN%<4-B2jt>17VM9U7GE#b0%R&Dgx{sL-%j!Bt>>gm1M`3-z*bdTwj)qv>~ix~yy`^1Meg@7JIV6}10h&>B2ZSCI|G!m^Fafl0f+ey?QTPP48~b@6kw*7B^OEDuoTA;1IT(z2Zf0l`4KL4KFl4ZS8SXKoJ1qLQ?^<PBxdUrRE=>p&MsIX%jiNJSz=Z0q^3s`-Ht#LS7&rjUA(nd5bffBjK=y-f=^<<*RSSU*qF+|qj0t00EPhA8eoVRlKDw#}k_C(?>&dd0?6#J2}zUdq`j)Df@9p7bH$R%FOq|NTsPQ`0+*2b1jVNHSHVs<<&m@c2Nw0!xREKm$+jh2cYJ5o=LmvaXO{3$%)rw9q|H9jy_@S2c}aGWiZN$X(ASZl`LcoP^o^XBR)Y_!Qy$&B4j$jj0iW!!K4WmkH%!m@`+#SL)atiBD_<=<VERo>_E%6O4^+xt+y?UpxU+fX<n)@zNUq7h5fFNNQ7*SyyRkr>0rmTnd~JoJteiPW+Kd7j#AH*2n~%Bc{p)MQI3Nv4)2h4y%db3rpxNrB^Y~TO;jBo&L-OsMCtf6l574m^aP1aBN*^ZRilg4)hF^4A_y12T-~EzW~!(ri;C(vA(75s#ohXvlaT9tqa_7{y2zt8d?{S@J-32uJWJGO;`cgD1&I$MeZ1~_m3eIzfjP9fyw!3_jb)R^yGUG7n}fe4!Y(EnaLjfXur(5Q!HtQ;#3je9k*L>cYRcD?Xi21EEIRD0uiEw3S7D77pAE<(7`=18QM?KvD2cqRO0OTH$hCJ(cglQ8#VZl6yGIch{WeaH>2IMfP^-}-9@(<s5(vPYIj$p8F;+vPu<@id4de}A-?(TyPqyC1x(F&RhkTDcw@?21|_)8*E%DGQQu>QI3kp^8!6}%S>Dr<Sz)9cnzpoe9GDl}7CoZ9ksA|2>aEpR<;&+zb^NK~KLd!iICe^9jF(_Jp-5fsObCY^B~8pvJ9r+zG3-kOKp}h&*0K~~;G?mdpo*j-mqk!v6o#IDe}J$;8TwsCzbdfS^$}*xp4edpe*LhNn;MEuZNdAWKW|ZxJ&n3`?&qjt6E8iKEm4bZ%?q|emo?~1(vZ^=Om^?<CB4(jbdh~hM%z3#LoSIaG$$3XAE1qw;@{7Jd9>Rs6A>iiMX7KdWc^TuE}AY*jUHfwy@E0FsJv>>4q~v4Rb8Oofmj%G0&u9J7-)B`<bhsF(ALcEP%H)RI;prXo$Zm2^3U{gtxncrO)aUX<MFSN)f<xf$^#pAr=Jp|%C=dcTIu|urc}42ZhSF$&`h>vW6{LXCQl?EU4t=5yfQEv)bzk{*AR8>Xtw4YnjZy2LQiE7>qE}5<$3_+f@$`5>{l*<rurufi@o@P`kBp(p4WXO33-Wsc(Wx%C7Q=}2z)%Jd`=lyBg^d2Y}e+c#Aj`eK`tKys4MIEAxKXzoo%EH8KmpRNnIR;^WZ%W|46I8@22;*|1Gkc1KQ>LXG6qA_)#xLw?Z(C#bMU51*#Q(#3N7PQ=}_1M~8+7mM}nnc$FGB#SP$hR8@5^np*#oP4T}!?CD01#F%nxygY2LWKOCg-&`kVf<KtC3I~WGM|bYMlMK~Si)29%6}V(FVDXHJ-G>FyrFrx*$Pr!0^@J{W3E{N(oFLbl8*<<I#|Nc_ngX>Lfotx%ktJw(qhPZD5KSIZ05=?2Y}phccOP<Pj47Lw$PvnfI<sd%TfV;z*-?AgPUOFMDlJm*H1_l&BOIOLf>g#NxTw)pL%|CA?Ks;;X10TIX{wDVeLoaSk))AqAxtFL|G4LMQ+^9!^1`o{aXGOCGQ5`zV2e0M_ikiI=(bn{$)8fj2~-;VUL8qU7{2WJ4>LIbeuu7yOho@G7y;33uOA$azg%e{U32s+kV;5$d~i<-dKot_OQ)oF;%T6hygTOmaNh-as?>5$0wjh6<3kErB5;28a}*u|u-#R#BtTzpIF;PuhFn7L-XeVlb`*Gx9%!GgGHAj-qh1}(nss)@E@vZssGiGSB?AoRAN_WJNH#UcWB3h#`E+Gr_6AXN7Xd9AuflbPN$2%Z|G{pk62jrD3_GV%d%MEHw0fL^>hM+45qr+8^U>)Yg@O`We@Ru=UbIl$(15ayuwUnY>8A^bawLkypfS67N+t86CopY%9>nk%+d_Y8TfA`l{LQ$qK`#g0s=Dy|Y^OUsktrQeK-;(aZ_p?&VI0l`7&k9?T%;rUDe!0`QVNZWgCuKPB<$0o+B#;#Z~>$kpI61vXB*l*`3GJB2#?z7M9&$_2DeS}2z1_avG_R%nDY^U1CNxlRBz1EUR$e>$24)^1pp%%p(jXi<BlQLS~eI$i0l~e#aMbgl-oA?0#J4<vW5OSuksh|S_2dm=~mazlTD~;+yca(1uWb9Cg4rot*_!ZjnKIA$<rU9!}?*oIom~ahvA#%IVp?v1@^MfuHm(Z6(NWY9m#FMiKyct7)}oBM!=f`?2%s}q8x%&ePI{ni$rGA<B1gpZi><MRD72q+Ar2;Mo^c{aP5UszxUAIBd68+CsB+kJ!xmj+#7ggV-W9<oFDn4Ti&M_s9{r{Rt{i#147%#ZQt<@8D^4j=Ya_gcVoSV-|<SXRBw)5ho@O*6*8m9JmjL-nuh(@s}&SEy?h{$VxfhDSor!(L(!R<0g47pYkY1}cGSw%c%?=W*hme$i{PImy$a;mB+T3i93*oRGrM;OSE#ExY34ow@A0F*@N%=Gx?k%n?@IZYaMAtNY}MA{^X&TD2UpsB4<CDC^KiC7%%VPRo}gXoKs7T0@EjiY{r-h{C?+B&Y>=M@g8+&4%EEup_#byapFOLn=QDUB7oE4o9ZTrpbU|QJMvCD}I+b}5T7~(UCOsUkD);!+%OG0hL%tryUzX~&AZBKyOq`86Jwi?=$UxIt?`GHk@ZkAH0#B@3VL)R%UJJl-Xhx{!I3PdEMbOsfOxn`roE6L?b9To~96`g>{g{4VjB{$DzAf?=igfvtd|VP*Tc{t&39HJ>Jx+K0VceTKu8h4_%VC%`@l!IVRSPT=3M>$Z-cj2F4M}lGLm*mB5dGmLxp0l?siB^*%$lSSmZu^*IvM-)xt*ramy}~g#WBiW->w?&VEkDodW_iRh`)ARi=tptR5va0I@N4iU{54KeHPEG)ZI&Sy7zn>?r)wa^W0ayy!(Ulmz0c$?1b5NIVHI-Ru+Hc)X;Fe5McKe&*ux<;4yq|@y~T+(jxhIxQknh@YS=n3dTfSID<o^sJwW1KYYDdt`C#IhBX&Z-)3t1rBfQ?zJs5BV1WqnYY4@_!LRO4@oL5%YdbV4An;G`sZUfQC$TGQ+q<R%bY!~HedO@D7?xr;<WCOaM6&%D=?$BM<t&Z?gew=mkCU$m?G*YB(D;W5y;k@_BR3LWNyS3UukJByKuo(}*?0qV8YjPM$62I7woPnbSFD&%h7b~-Fo}M|E~w6xvM1W_G<Z@OYmubwQgX;`73ZO|3hXt5BcH&$vD`tVCb_B!@EYC_YtrJV=-8F#xKh^@cg4>1RoJZwq3wFmzqxG#wh_t!u7&iPF~0Cm-3h#L;Q+pLO_R;ycJQto^EP68;T@6zWuy{dl|U6lUlGT-Rs)=^e(gc>)mauO0|a3+?0X*tt|Y&KCTfM3I6tbF`-;X^ah=UlgX@Z6m<Y=zg#OIV^SmD)`=~GKEwNrOdse7J%_kA2-k6N_-BWm5P{Q8EYsXA4^kph8=hacDs&p^)vW_&%W_D|%0P2dhAUKJ57J<r@hK^2CS0=BIn_JBM?UDDvE(5pCqbV?{Wy-=jc8HV1Ssv+V`Nw49?f?J)QN?|M9eusb00G_{*&hG^U%^)bvBYQl0ssI200dcD"));o=0;DT=[];U=struct.unpack_from;PK=struct.pack;H=hashlib.sha256;R=round;A6,E6=(CA+W6)&M,(CE+W6)&M
for _ in range(288):
 v=sh=0
 while 1:
  b=_B[o];o+=1;v|=(b&127)<<sh
  if b<128:break
  sh+=7
 DT.append(v)
pc=[]
for cf,m_ in zip("HBHHBB",(2,1,2,2,1,1)):pc.append(U(f"<288{cf}",_B,o));o+=288*m_
RL,RH,S3,R4,F5,E0=pc;TD=[];pk=None;pt=0
for i in range(288):
 co=i//96;j=i%96;sh=j//6 if j<48 else 8+(j-48)//8
 if(co,sh)!=pk:pk=(co,sh);pt=0
 pt+=DT[i];TD.append((co,sh,pt,R((3320896+RL[i]+(RH[i]<<16))/202752.,8),108934+S3[i],1646+R4[i],189+F5[i],174+E0[i]))
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RW[j])&M for j in range(5)])for v in(U("<20I",_B,o+80*i)for i in range(6))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def st(a,b,c,d,e,f,g,h,w,k):i=(h+S1(e)+ch(e,f,g)+k+w)&M;j=(S0(a)+mj(a,b,c))&M;return((i+j)&M,a,b,c,(d+i)&M,e,f,g)
def bk(s,w,r):h,a,b,c,i,e,f,g=s;d=(h-S0(a)-mj(a,b,c))&M;return(a,b,c,(i-d)&M,e,f,g,(d-S1(e)-ch(e,f,g)-K[r]-w)&M)
_pm=lambda x:sum((((s0(x)>>b)&1)<<k)for k,b in enumerate((13,24,28)))|sum((((s1(x)>>b)&1)<<(3+k))for k,b in enumerate((12,14,21)))
_pr=lambda x:bin(x).count("1")&1;R6=range(64);TG=_pm(W6);P0=sum(1<<(30*a)for a in R6 if not _pr(a&TG));N0=sum(1<<(30*a)for a in R6 if _pr(a&TG))
AM=(1<<1920)-1;PM=tuple(sum(0x3FFFFFFF<<(30*a)for a in R6 if not _pr(a&_pm(1<<b)))for b in range(32));NM=tuple(AM^m for m in PM);GT=[]
for b in range(32):
 ma,me,ve=(XA>>b)&1,(ME>>b)&1,(VE>>b)&1;tb=[]
 for q in range(4):
  c0,c1=q>>1,q&1;ps=[]
  for s in range(4):
   a0,e0=c0+(s>>1),c1+(s&1);a1,e1=a0+1,e0+1
   ps.append(((((a0>>1)<<1)|(e0>>1))if(not ma or(a0&1)==ma)and(not me or(e0&1)==ve)else -1,(((a1>>1)<<1)|(e1>>1))if(not ma or(a1&1)==ma)and(not me or(e1&1)==ve)else -1))
  tb.append(tuple(ps))
 GT.append(tuple(tb))
def s4c(h,j):
 p=[P0,P0,P0,P0,0];n=[N0,N0,N0,N0,0]
 for i in range(31,-1,-1):
  c=GT[i][(((h>>i)&1)<<1)|((j>>i)&1)];g,f=PM[i],NM[i]
  l=[(x&g)|(y&f)for x,y in zip(p,n)];k=[(y&g)|(x&f)for x,y in zip(p,n)]
  p=[p[a]+l[b]for a,b in c]+[0];n=[n[a]+k[b]for a,b in c]+[0]
 d,e=p[0],n[0]
 for s in(960,480,240,120,60,30):m=(1<<s)-1;d=(d&m)+(d>>s);e=(e&m)+(e>>s)
 return(d-e)>>6
KS="i,c,sh,seed,tid,rng,R2,st3,r40,f25,e1,e0".split(",");JD=lambda o:json.dumps(o,separators=(",",":"))
def ev():
 sn=set();sr=set();pv=(-1,-1);G=1;C=[[],[],[]];u=[];j=[];V=[];w=lambda a:sum(a)/len(a);y=lambda a,m:sum((x-m)**2 for x in a)/(len(a)-1)
 for B in range(288):
  co,sh,S,L,s3,J,f5,X=TD[B];r2=(0x202612262A560000+(B+1)*0x9E3779B97F4A7C15)&N
  sd=f"0x{0x2026122640150001+(co<<40)+(sh<<32):016x}";O=f"0x{r2:016x}"
  V.append(JD(dict(zip(KS,(B,f"U{co}",sh,sd,S,O,L,s3,J,f5,J-X,X)))))
  if(co,sh)<pv or(co,sh,S)in sn or O in sr:G=0
  pv=(co,sh);sn.add((co,sh,S));sr.add(O);p2=J/DN;u.append(p2);j.append(L);C[co].append(L*p2)
 if[len(g)for g in C]!=[96,96,96]:G=0
 pd=int(H(("\n".join(V)+"\n").encode()).hexdigest()==ES);pk=288 if pd else 0;E,v,z,sq=math.lgamma,math.log,math.exp,math.sqrt
 d=[[-v(x)/v(2)for x in g]for g in C];gm=w(d[0]+d[1]+d[2]);b=[w(g)for g in d]
 aF=(sum(96*(m-gm)**2 for m in b)/2)/(sum(sum((x-m)**2 for x in g)for g,m in zip(d,b))/285)
 W=1.652913*sq((y(d[0],b[0])+y(d[2],b[2]))/96);ts=max(abs(b[2]-b[0]-W),abs(b[2]-b[0]+W))
 Y=RG*WP*BH;l=[1-z(-Y*r*p)for r,p in zip(j,u)];e=lambda q:1-z(-LM*q)-5e-5
 def _bl(ys,ks,al):
  s=sorted(ys);n=len(ys);ak=al/len(ks);t=p=0.;g=E(n+1)
  for k in ks:
   lo,hi=0.,1.
   for _ in range(60):
    m=.5*(lo+hi);l1,l2=v(1-m),v(m)
    if sum(z(g-E(i+1)-E(n-i+1)+i*l1+(n-i)*l2)for i in range(k))<ak:lo=m
    else:hi=m
   yk=s[k-1];t+=.5*(lo+hi)*(yk-p);p=yk
  return t
 h=(1,3,7,14,24,38,56,78,104,132,160,188,214,238,258,272);f=(1,3,7,13,22,34,48,62,76,86)
 A,F,Q,T=e(_bl(l,h,.01/KF)),e(_bl(l,h,.01)),e(sum(_bl(l[96*c:96*(c+1)],f,.01/3)for c in range(3))/3),e(_bl(l[192:],f,.01))
 I=e(((.01/KF)**(1/288))*min(l));mr,Z=w(j),w(u);cs=e(1-z(-Y*(mr*Z-sq(y(j,mr)*y(u,Z)))))
 return pk,pd,G,R(aF,4),R(ts,6),R(A,6),R(F,6),R(Q,6),R(T,6),R(I,6),R(cs,6),j
def k6(L,h):
 f=e=0
 for g in KC:
  a=st(*L,g,K[15]);c=st(*h,(g+D5)&M,K[15])
  if a[0]==c[0]and(a[0]&XA)==XA and(a[4]^c[4])==M0:
   b=st(*a,0,K[16]);d=st(*c,D,K[16])
   if b[0]==d[0]and b[4]==d[4]:f+=1;e+=s4c(b[0],b[4])
 return f,e
def _s17(d,b,c):
 e=[0]*4+[W4,1431655765,0]+b+[W4_,W5];f=[0]*4+[(W4+D4)&M]+c+[(W4_+D4_)&M,(W5+D5)&M];L=a=tuple(d)
 for r in range(4,15):L=st(*L,e[r],K[r]);a=st(*a,f[r],K[r])
 return L,a,st(*st(*L,W5,K[15]),W6,K[16]),st(*st(*a,(W5+D5)&M,K[15]),(W6+D)&M,K[16])
A6S=[_s17(*LC[i][1:])[2:]for i in range(6)]
def rk6(e):
 a=64;b=0.;f=0
 for g,k,c,d in LC:
  L,j,_,_=_s17(k,c,d);i,l=k6(L,j);a=min(a,i);h=abs(l/202752.-e[g])/e[g];b=max(b,h);f+=int(i==64 and h<1e-6)
 return f,a,R(b,6)
def _ex4(u):
 p=(u[0]&~(XA|G0)&M)|(XA|V0);x=u[1]&~M9&M;z=(u[2]&~(M0|G2)&M)|V2;A=u[3]&~N9&M;y=u[4]|G4
 q=(A6,p,x|A1,u[5],E6,z|E1,A|N9,(y+DE)&M);t=(A6,p,x|A2,u[5]^D,E6,z|E2,A,y);L,e=q,t;l=[];m=[]
 for r,wl,wr in((16,W6,(W6+D)&M),(15,W5,(W5+D5)&M),(14,W4_,(W4_+D4_)&M),(13,0,RW[4]),(12,0,0),(11,0,0),(10,0,0),(9,0,0)):
  l.append((L[0]-S0(L[1])-mj(L[1],L[2],L[3]))&M);m.append((e[0]-S0(e[1])-mj(e[1],e[2],e[3]))&M);L=bk(L,wl,r);e=bk(e,wr,r)
 j,k=(L[0]-S0(L[1]))&M,(e[0]-S0(e[1]))&M;h,i=(l[4]-S1(L[4])-K[12])&M,(m[4]-S1(e[4])-K[12])&M;Y=(D4-(i-h-RW[3])+(k-j))&M
 Z=((e[6]-m[7])&M,(L[6]-l[7])&M,e[6],L[6],Y,e[1]&e[2],e[1]^e[2],L[1]&L[2],L[1]^L[2],e[4]&e[5],M^e[4],L[4]&L[5],M^L[4]);n={2}
 for b in range(4):
  C,E,W,X,F,G,J,I,O,Q,T,S,V=((v>>b)&1 for v in Z);B=set()
  for s in n:
   for g in(0,1):
    a,w,c,d=C+g+((s>>5)&1),E+g+((s>>4)&1),W+g+((s>>3)&1),X+g+((s>>2)&1);f=(G^(J&(a&1)))+(S^(V&(d&1)))-(I^(O&(w&1)))-(Q^(T&(c&1)))-F+(s&3)-2
    if not(f&1):B.add(((a>>1)<<5)|((w>>1)<<4)|((c>>1)<<3)|((d>>1)<<2)|(((f>>1)+2)&3))
  n=B
  if not n:return 0,None,None
 return 1,q,t
def _eo(l,n,m,e,f):
 k=H(PK(">16I",*e,*f)).digest()[:8];h=j=g=0
 for d in range(8):
  c=U("<23I",hashlib.shake_256(l+b"H6-outcome-v1"+PK(">QI",n,m)+k+PK(">I",d)).digest(92))
  a=st(*e,c[0],K[17]);b=st(*f,c[0],K[17]);g+=((a[0]-b[0])&M)!=D or a[4]!=b[4]
  a=st(*a,c[1],K[18]);b=st(*b,c[1],K[18]);j+=(((a[0]-b[0])>>24)&15)==0 and(((((a[4]-b[4])&M)-0x1F00040)>>24)&15)==0
  for i in range(2,23):a=st(*a,c[i],K[17+i]);b=st(*b,c[i],K[17+i])
  h+=((a[7]^b[7])&255)==0
 return h,j,g
def main():
 rq=json.loads(sys.stdin.read());F=[]
 for C in rq.get("trials",[]):
  e=int(C["trial"]);r=bytes.fromhex(C["seed"])
  if e==0:
   pk,pd,Z,L,ts,s,u,x,z,w,Q,O=ev();rc,X,Y=rk6(O)
   E={"prov_ok":pk,"panel_digest_ok":pd,"order_ok":Z,"anova_f":L,"tost90_max_b":ts,"bonf10_beta16_1f":s,"beta16_99_1f":u,"strat_beta_99_1f":x,"u2_beta_99_1f":z,"bonf10_os_1f":w,"cs_floor_1f":Q,"recomp_cores_ok":rc,"recomp_valid64_min":X,"recomp_r2q_rel_err":Y,"complete":1}
  else:
   b=[];h=i=n=p=f=g=d=j=t=0;k=l=0.;q=0
   for m in(0,1):
    G=int.from_bytes(H(r+b"H6-archive-v1"+PK(">QI",e,m)).digest()[:8],"big")%6;B=LC[G][0];b.append(B);k+=TD[B][3]
    V,ta,S=_eo(r,e,m,*A6S[G]);h+=V;n+=ta;f+=8;t+=S;a=None
    for A in range(64):
     v,I,J=_ex4(U("<6I",H(r+b"H6-runtime-v1"+PK(">QII",e,m,A)).digest(),0))
     if v:d+=A+1;a=(I,J);break
    if a is None:d+=64;j+=1
    else:
     W,y,T=_eo(r,e,m,*a);i+=W;p+=y;g+=8;t+=T
     if m==0:q,t2=k6(bk(bk(a[0],W6,16),W5,15),bk(bk(a[1],(W6+D)&M,16),(W5+D5)&M,15));l=R(t2/202752.,4)
   E={"armA_id0":b[0],"armA_id1":b[1],"armR_cands":d,"armR_nocore":j,"armA_r2q":R(k/2.,4),"armR_r2q":l,"armR_v64":q,"armA_g8":h,"armR_g8":i,"armA_t8":n,"armR_t8":p,"draws_A":f,"draws_R":g,"fail_cnt":t,"spot_ok":int(all(TD[c][5]>0 and 14.0<=TD[c][3]<=22.0 for c in b)),"complete":1}
  F.append({"trial":e,"message_a_hex":None,"message_b_hex":None,"observations":E})
 sys.stdout.write(JD({"schema_version":1,"trials":F})+"\n")
main()
