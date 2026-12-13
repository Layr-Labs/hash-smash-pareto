B=range;W=enumerate;y=zip;T=tuple;S=len;al=int;P=128;g=255;H=256;X=500;Y=512;I=1024;N=2048;v=4096;bo=8192;u=16384;ag=32768;a0=1023;aj=18272;A=2**32-1;s=2**31-1;a2=2**30-1;ay=33554431;l=524287;x=131071;m=65535;b8=16383;o=4095;d=2047;e=(1<<64)-1;c5=(1<<P)-1;a8=(1<<H)-1;bv=list;a3=1<<30;bp=0xFCFF0000;cc=0x807D6401;az=0x7FFC0E07;
def ah(s):import random;return random.Random(s)
def lg(x):import math;return math.log2(x)
def _r(n,e):
 x=n
 while 1:
  y=((e-1)*x+n//x**(e-1))//e
  if y>=x:return x
  x=y
def _Y(s):
 a=0
 for c in s:a=a*93+c-32-(c>34)-(c>92)
 s=a.to_bytes(3633,'big');P=[1024]*2700;o=[];R=A;C=al.from_bytes(s[7:11],'big');k=11;a=r=u=v=w=0
 def b(i):
  nonlocal R,C,k
  if R<1<<24:R<<=8;C=C<<8|s[k];k+=1
  t=(R>>11)*P[i]
  if C<t:R=t;P[i]+=2048-P[i]>>5;return 0
  R-=t;C-=t;P[i]-=P[i]>>5;return 1
 def t(i,m,c=0):
  x=1;r=0
  for j in B(m):y=b(i+x);x=x*2+y;r+=y<<j
  return r if c else x-(1<<m)
 def l(i,p):return(16+t(i+34,8)if b(i+1)else 8+t(i+18+p*8,3))if b(i)else t(i+2+p*8,3)
 while S(o)<19063:
  p=S(o)&1
  if b(a<<4|p)<1:
   x=1;e=256;m=o[-r-1]<<1 if a>6 else 0
   while x<256:f=m&e;m<<=1;d=b(1847+x+((a>6)*(e+f)));x=x*2+d;e&=f if d else~f
   o+=[x&255];a=(0,a-3,a-6)[(a>3)+(a>9)];continue
  if b(192+a):
   if b(204+a):d,v,w=(u,v,w)if not b(216+a)else(w,u,v)if b(228+a)else(v,u,w);u,r=r,d
   elif b(240+(a<<4)+p)<1:a=9+2*(a>6);o+=[o[-r-1]];continue
   q=l(1333,p);a=8+3*(a>6)
  else:
   w=v;v=u;u=r;q=l(819,p);a=7+3*(a>6);d=t(432+(q,3)[q>3]*64,6)
   if d<4:r=d
   else:
    g=(d>>1)-1;r=(2|d&1)<<g
    if d<14:r+=t(687+r-d,g,1)
    else:
     for j in B(g-5,-1,-1):
      if R<1<<24:R<<=8;C=C<<8|s[k];k+=1
      R>>=1
      if C>=R:C-=R;r+=1<<j+4
     r+=t(803,4,1)
  for _ in B(q+2):o+=[o[-r-1]]
 return bytes(o)
ab=_Y(b".kP_X#OiIyX2WWXN&U>z>=T6R)s8.ACgPfVh>J_hPsbG)j-N-Lc&[`=8~Wt_4nd<YoHX<-]$qKPPhwF(&WBy!%Sg2Zgx%8Md;apYZr-Ko(~dNuTO=^H>ZXP[[f'l;TLgEyqv6vSii{f3S&$`2f39ej}g%@tM4eK(^qJEnf`~*=)qf]aQu,Yy*wQ'!b1g6`-acI<D7<[@},9gr/4Roe!^$ ,1ruwRGR4(N{=nE@ONOF$!8h63MWLha(7fSyLBcIl6VBQxM5W/v}F08ij&y?yobrs}C2JZ%{XjPm45~b+Qcuvs-u`wX#-'Y.im(<tQ~FDU&~$G*b1_>L5Y6LUTFc!#i8xCqrmIcVSuCqXv3EN]`@B,t-CyZ2Frf|j:5+Q&Y^S-7fM&dt0_LsKojB(nP^@J&uQn3V<BNZer5IV88nKdkXj:n`fMBH8XGd^9J[ob7K}8Wv{qmG+fR^V!e`:U`lqx-S/:|>MCFS!pvg.kP#~Yjxy^v)rH^)5|pKZ+RjUqLny?+=2XSw;^&|F,Kp.{1*UYg^4P}]9?Gy.@6`Fmi0Q=5bkgMnzXv?hG-,@ocpVmg=O'wp>1>8#Sd9 q1:u!P{fg%g::6Tm|ncK$Eu(-7AZILT,&nE81gUlweSkqB6Med:Lpp/[>O-X!36Qeb7Gz;FZW{22>Q$#i,{ J^ojLl3XpExs(0dZ652$VV3MLpKRWkeOe==do%TsaozNsRkg{1&|cjUAoJ)23Ba%yge&NyFM{Cm,{T5v_Cot)|5rmBLVBLoAoQm=wvk.XGO=fSkavc2hXUUpoX3ZOtVJATb6N9W7H`Z[?p(68Jha,&I}naBrKt^N?=JEozglC~R)q~PC0s4M*v{cT2Gqg!)#o1r&/4hro? mzf^1?j|RhC!CkZlT4tl{2;J<ThvK9/p#ZM!51b6W^u|+sfyHFLMiqpAY7H2wM@r uVm,GkVmY`qSr'ISt#W58ZtGhQ?FMY|vTVkJi)7 K>wQj$IMPXjeP1N1rc2S4:w9tz,svp=k%,xW'-Yess#c$(VR6[UpWJz/|T(Cm$n%_!QWMqKh)yb;]i[x_c}#Gz9}73OkV^cK|D;!~=M;| 7R3iWl)0_QL%rtU#eRp_Wt.u?lx~m9-:49>i``K;y%]+>.``N;qz?ML*d2S,xsgp,A(~x2%z[O;#N<yX!Jc~l-l<Qt!>UMH] 5Rc$Y7p^o- v<7Bn:d5^!S5O^M-#RUl.^s^vO|bZxC/,2eGl*$axSZp?#;K{wQ(&B]EeYC;|N1FfUY8AiPYHkVd $Hp0w!<(j4_[$xtD^`?0#b`HH`d#KJY5b}(T=yUc@*OA,~nv~|<bT Sb2yn=sch`-tudU)m7]O(wt6]MJYY?l'zF0Fto/3D<E8mGt*?k9SqZA^Q%dMP27Q.l(8_*CkeQ7HUgbEkU|POF<iy0[OB+ $!YqfpJ_S%>nPqq.rgn/agCxcMw=uH2j$_EL21PyLbS2]UUpwief^qTmIl#1kV91fbG}tJRd.D}sP!-VMI@I@5%]#?lP7{gYdDe$z3Jot(T_at|A!HxH*O}Tt+/3jjSDlif|Dsl7x+_:/%~G=02%7oxr5@FCATQf3'gWyjbL;_+W&H5vj;LG!u[?JUz8~/]Uy3b~]xtp%zc5A5qUq-7))/fg(> EK?hJXy0=E%G=fdk5GJ=A:YQi/{J7k;~w$g`)VPF*MJ=R#DYZ-XZfLAk-WuTJXZ{SE'MYfB.N>!NKvf-?o1=12:{F|>3@!/~SibW_D)Sy?TdGUW]Cxz>d{ygaRl_3>yKs%U^MEDUJ{:CqsoJ%Q4(/Q_VR,'jT%S-wFvGWRr+i/:1>k6c'{MHoNJ$=Y1^Lk}pfoJ(?yV=8V-9x<<UG+jS<Qef'ZY3~y?a_PgP?|c(T&3,,zE!qhnmZlh*6jl`JW0<%f~)6oUxr}EqnjcMUT3lK^p6u(lWoh#/x46a;Yb}U0h[klrj~$2{sDO$<NjnAdJE2h+z$`X}aJ@@}Zv+Gj/VvgNyeI?P&K]s=h,s]gu@8TMhb<BEE&i=`GM=,8RQ z7V#QbzY>Oa<H?&H'Z!~PkR'3(2^C>D$K #FF#.>y+!%l~`zb;+D{#)KC1]Mq2FzQ~DJL*UTY*li~`GpV/O,0whaY*U%h@flxRF03(8`r6HRkZwS?.-Q L}5(l;#$g(DSs(&]hFrtW!lZdsW.`#xS7N?@E~5}GXO2EDNh?|Q9d).WMRbj%l_oYQLtx!i,]f 58%F`s$R$ KF{KTQ5#EKh><1RY]dLhBS +N|l /l/$0xBL#F~anmb%3jFOJDc]0/gax3:8uUN%~P's^+:h_oDK-#9-O!_+*~eD_y[*l6?'El,cZtlev`FX3`Y|#^5#,85@r-JDge>W41}Vj`m,|Fz>xad [+~9<lHl ?2jYgJwZU']N|}u?*;6KZG@2*L#RDiwe;a?xIjL5BsBxrsEMs!!q@w/^<y:}`}]HnD)*r%&J;Vy^1DUxT<*h/*ch$_xweXzK(cDe1_jRz16|0'&;nbj!h40uva5^)N^9*SII[s0|=s8cabNHrt8kPBwd:dSY]lRo?JdR)3eL9mN`8$4*GsA|ba^*=;`EQEEaYhC5+0<+?%W$cW[[gYQX^(p{Zj#a!s&iURnIi(Ol9$X6P(5=64%h'~^NPaJpW0+]`5hnh.{M:=BiG;;.`2%71IuS9WT7<QB]h`Y&Sbn5YpM0}F{5?eBFq|{l_<z$`'alG[Sn1o>[jA3VPyDS!DulM{S$@4,cD?[9N<,C[GI^#/+C>J%dcUnKrc8T^MOrB vzWg({M*IW~y_ $6~.DM]Ea6?qB9~7pLUO)JZSKMT{RzT>:LZxnybcSSi} bOr9C:;WE@D{z7?5nhjkAwg9cL_'GUC#Jp7gp/ v_-Bgw3n(.YgKo{}c+B6iTkn8:qD,'XXH[M<~VeMRW7zH{`<X>B>Jd#L7T:l/n%qUn^e+*aNO@f!tP+.zqP3|b4u)g=?:<x@MXz<6..d1-?>^&go3'DuBp!O?VeLvu[;{cZ~wqNz6~.PgCEjS#abASJaUcO8$wZ*%EPK_:HRmn{-bnP$@ogZ}<BVqvk=bp%LSxMA+|<oaDaU- ~i_H`Vx'sUVkL=0=$y?kn/ia Z`HA-kdFuR=cL4@[lk{*VE4_ljrPC}%2K4[B7y]]Zd#FRQvkf~b^AmYm]31MhVw+;6#rHP$C&ItAv)-Lc.A% 8aaf@Pjmd=uvPK@v'c7a}f)%ajr=iQ8U[eXR9'jezHv60:uTj%aXg~2KsoD'!2x]?=~}q[Y30yyn)cWFhkT#F$]vo$WRM_?nTY>9!;^0.tqnLq05^{O';JhmMfu+w7LfH2c*VJ@_.Mpp6-l1:8d0`)xUGC~sw2e/tpW+wo*e1~^vUUF3T?$HVI EKVtvXD'ZW3iqyngd8@bWB%Zw3m(Q7-`E[ $|*M{k/+k]XjXIaty4^]K!zM^qRGb1:tweqS-+uiJB($v$Ikl(;B6Upt7nT47EKnv7.sBqCk0)..EM6>?aPL/}A/k0MI_P,Axt(KZO5@J<4'[l/Iw H`o0]>k1O9n0]qzBTK>M.g,bUf)e)!,.om#o:pss7=JZ=cv#^^.ixMswKGTW8#Gb~/FSy,j@*Q*y1d6hK=FKV`)F0o&`#_I|_L|]]Ux;>~3k%4wXAS8F!@'5.&:+b9LmtQ3FJ>LPh+;JO H}_W;V^/H`_1rNoGPF{R@=xteM&'}ukd8Nio+;pk(nT:rd'%.Y;PfmOYw8|a3hkID(Yer+#*VY*B]*9(b:eu50#,g9ZDvr/v<uz(DJ_@3Wd3%~&K:E8}559-M!/uxd%Szq&m4$d%_=0*D^~H8'cH=SN?ekt 4e7b-|`'@'m7Xpv[(Olg,p=A>d2yw'gKd)q/<iJJ`QaTvNx40b#>MvDn{LW2z@lv%_<g~9|I*F?rX+R#.^~~EEtGSq*/#*uOViSM%s^`5my_v5h0?:)spA~`h4Nbx<dM?$e<rmEZ]+%z=ZFi;|(<+$Ha<nBDAD}^V+Xx] *v|;p3JVHI8C Qk3t+%<ld!Pwg0b8GyW3jO9hRd{D0GG9VK&'zHVbL|CIs@;Shq)`2M_Bk5-j)2(vvl#I]T]x%h,me7e(+'Gz$Y>t)[vw@yf_8c3l(LWRo*VVJWI=z:J2;Cl#L:zX9N4tT$w!DVX9aF1jdpC,hfiNDV1nwWELt{T)tJdMvYL,1M}r^miu[.-(Cu5s!2HEQL)<,d&h>Xc>akm[8eEW|HCI$c.3]<lk_4SX2/Sw0;dKw,(DPKJ|JXf?US5x*MUy$qZS05=P[dIt)x9.ul[W-2wogr- PrW(m@Igk7r4u!gHPJb~Sd6o4qX80=v`C-1#eo<z<?=K+50w/8&xB7Wo;X[<xjUk!3pRJ,Mbm{n{x+=+>.W~P{e$hiM9BdgURJivC[ptyS9)DV|k>+:4%/rR(kTEy$zoGHm^XJG.(fk=i9G5U}xC+z*hDx[EfnK)E[O ,E)??h[z,ZT-xr_s>9xe%9")
def _Z(b,n,o,k):return T(sum(b[o+i*n+j]<<8*j for j in B(n))for i in B(k))
ac=[p for p in B(2,168)if all(p%d for d in B(2,p))];b9=T(_r(p<<64,2)&A for p in ac[:8]);M=T(_r(p<<96,3)&A for p in ac);d8=_Z(ab,2,0,1247);L=b9+_Z(ab,4,2494,401);d9=_Z(ab,8,4098,27);dj=ab[4314:17178];da=ab[17178:17498];_RS=ab[17498:];a4=L[8:16];a5=L[16:32];Q=L[32:36];O=L[36:40];a6=L[40:44];U=L[44:60];ac=T(L[60+5*i:65+5*i]for i in B(7));c=L[95:122];ad=L[192:210];cp=L[210:234];aw=L[317:382];bm=L[382:409];an,cq,ba,bb,bq,cd,aa,cr,ce,dk,cs,db,b0,z,ae,bw,ao,bc=L[236:254];ap=L[254:H];bx=L[H:258];b1=L[258:274]
def c6(a,b):return(a+(a>>2)+P if a<2000 else a+(a>>4)+64 if a<ag else a+(a>>5)+64)+bm[b]
def bn(c,a):b=a+(a>>5)+(c<<2)+N if a<500000 else a+(a>>7)+(c<<1)+N if a<20000000 else a+(a>>8)+(a>>9)+(c>>1)+N;return(b*1239<<45)+c
aq=T(bn(u,s)for u,s in y(c,d9));af,t,p,G,C=16384,17408,17920,18176,18208;_8=(1<<256)-1;_1=_8//m;_WO=(28,*B(11),*B(23,28))
def _S(J):
 Z=[0]*25
 for e in B(16):
  k,c=-b1[e]&ay,0
  for b in B(25):x=J[b];d=k>>b&1;w,c=(x^c^m*d,x|c if d else x&c)if c else(x^m*d,x*d);Z[b]|=w<<(e<<4)
 return Z
def _c():
 b=_RS;k=b[0]|b[1]<<8;r=[(x>>1,x&1)for x in _Z(b,2,2,66)];p=[(f&1,f>>1&1,f>>2&1,30+i-(x|(f>>3&1)<<8),30+i-(t|(f>>4&1)<<8))for i,(f,x,t)in W(y(b[134:134+k],b[134+k:134+2*k],b[134+2*k:134+3*k]))]
 def sc(s):
  V={x for x,_ in s};b=[*V]
  while b:
   if(x:=b.pop())>29:[b.append(a)or V.add(a)for a in p[x-30][3:]if a not in V]
  a=[i for i in B(k)if i+30 in V]
  def f(z):
   w=[z>>j&1 for j in B(30)]+[0]*k
   for i in a:o,e,l,c,d=p[i];w[30+i]=(w[c]^e)&(w[d]^l)if o else w[c]^e^w[d]^l
   return sum((w[n]^v)<<j for j,(n,v)in W(s))
  return f,S(a)
 q=[];u=[];K=(1<<Y)-1;z=ah(9).getrandbits;Z=[z(Y)for _ in B(25)]
 for f in B(16):
  h=[*B(25)]+[25]*5;b=[0]*25+[f>>j&1 for j in B(4)]+[0]
  for i in B(467):o,j,l,a,c=p[i];j,g=b[a]^j,b[c]^l;h+=[26+S(q)];b+=[0 if o else j^g];q+=[(o and 4|j|g<<1,h[a],h[c])]
  u+=[(h[n],b[n]^v)for n,v in r[:2]]
 u=u[::2]+u[1::2]
 for t in 0,1,3,0,1,2,3,0,1,2:
  w=[(i,0)for i in B(26)];G=[]
  if t>2:
   s=Z+[0];m={};[m.update({v:(i,0),v^K:(i,1)})for i,v in W(Z)]
   for o,a,c in q:
    (a,x),(c,g)=w[a],w[c]
    if o:x^=o&1;g^=o>>1&1;v=(s[a]^K*x)&(s[c]^K*g);o=4|x|g<<1;f=0
    else:v=s[a]^s[c];f=x^g
    j=11<v.bit_count()<X
    if j and v in m:n,l=m[v];w+=[(n,l^f)]
    else:
     i=26+S(G);G+=[(o,a,c)];s+=[v];w+=[(i,f)]
     if j:m[v]=(i,0);m[v^K]=(i,1)
   q,u=G,[(w[x][0],v^w[x][1])for x,v in u];continue
  D=[1<<i for i in B(25)]+[0];M={x:i for i,x in W(D)};H={};P=[]
  for o,a,c in q:
   (a,x),(c,g)=w[a],w[c];x^=o&1;g^=o>>1&1
   if not o:
    if(l:=D[a]^D[c])in M:j,b=M[l],x^g
    else:
     for m in P:
      if(l^D[m])in M:a,c=M[l^D[m]],m;break
     d=0,min(a,c),max(a,c);b=D[a]^D[c]
     if d not in H:i=26+S(G);H[d]=i;G+=[d];D+=[b];M[b]=i;t and P.append(i)
     j,b=H[d],x^g
   else:
    if(l:=D[a]^D[c])in M:c=M[l];g^=x^1
    if(a,x)>(c,g):a,x,c,g=c,g,a,x
    if a==c and x!=g or c==25 and not g or a==25 and not x:j,b=25,0
    elif a==c or c==25:j,b=a,x
    elif a==25:j,b=c,g
    else:
     d=4|x|g<<1,a,c
     if d not in H:i=26+S(G);H[d]=i;G+=[d];D+=[1<<i];M[1<<i]=i
     j,b=H[d],0
   w+=[(j,b)]
  U=[(w[x][0],w[x][1]^v)for x,v in u];V={x for x,_ in U if x>25};n=[*V]
  while n:
   for a in G[n.pop()-26][1:]:
    if a>25 and a not in V:V.add(a);n+=[a]
  h={i:i for i in B(26)};Q=[(o,h[a],h[c])for j,(o,a,c)in W(G,26)if j in V and not h.__setitem__(j,S(h))]
  if S(Q)<S(q):q,u=Q,[(h[x],v)for x,v in U]
 def R(Z,M):
  w=[*Z,0]
  for o,a,c in q:w+=[w[a]^w[c]if o<1 else(w[a]^M*(o&1))&(w[c]^M*(o>>1&1))]
  return[w[i]^M*v for i,v in u]
 (b,_),(c,_),(d,f),(g,h)=(sc(z)for z in([r[0]],[r[1]],r[2:34],r[34:]));return R,b,c,d,g,S(q),max(f,h)
_r,_p0,_p1,_0,_1_,_g16,_gu=_c()
def _mk_k4q(a,g_):
 a.al0,a.al1,a.al2=[T(a.b_[c]>k and g_[u|(a.s_[c]+k<<5)|29]for c in B(16))for k in B(3)]
 def m_(c,a):
  for i in B(a):
   for j in B(1<<a):
    if j>>i&1:c[j]^=c[j^1<<i]
  n=[(k,c[k])for k in B(1,1<<a)if c[k]];c0=c[0]
  def f(z):
   r=c0
   for k,v in n:
    if z&k==k:r^=v
   return r
  return f
 a.a3f=m_([((v:=c7(g_[G+(k>>4)],k&15))>>13<<8|v&g)for k in B(192)]+[0]*64,8);a.a3t=m_([*g_[p:p+H]],8);a.ik=m_(a.ik,5)
 def kt(k):
  e=[]
  for b in B(16):
   d=[g_[u|(a.s_[b]+k<<5)|o]if a.b_[b]>k else 0 for o in _WO];V=d[0]^d[13]^d[14];b=0;f=d[:17]
   for x,c in y(d[1:12],(d[0],*d[12:15],d[0]^(V&d[12]),V,d[0],d[15],0,d[16],(d[0]^d[16])&(d[0]^(d[15]&V)))):f+=[x^c^b];b=x&c|(x^c)&b
   e+=[sum(x<<(i<<8)for i,x in W(f+[b]))]
  fn=m_(e,4);return lambda c:(u_:=[fn(c)>>(i<<8)&_8 for i in B(29)])and(u_[0],u_[1:12],u_[12:17],u_[17:28],u_[28])
 a.k0,a.k1,a.k2=(kt(k)for k in B(3))
def ax(a):return[a[z]+U[z]&A for z in B(16)]
def be(a,b):return ak(a,b)==ak(a,ax(b))
def J(a):return(a>>2^a<<30^a>>13^a<<19^a>>22^a<<10)&A
def D(a):return(a>>6^a<<26^a>>11^a<<21^a>>25^a<<7)&A
def R(a):return(a>>7^a<<25^a>>18^a<<14^a>>3)&A
def V(a):return(a>>17^a<<15^a>>19^a<<13^a>>10)&A
def E(b,c,a):return a^b&(c^a)
def F(a,b,c):return a&b|c&(a^b)
def ar(a):return(a&-a).bit_length()-1 if a&A else 32
def n(a,b):return R(a+b&A)-R(a)&A
def bz(a):return n(a,an)==cq
def c0(a):return n(a,ba)==bb
def bf(a):return n(a,bq)==cd
def q(c):a=n(c,aa);b=a&536870911;return 0 if a>>29 not in(1,7)else 1 if b==48736 else 2 if b in(48608,81504,81376)else 0
def ak(l,o):
 a=bv(o)+[0]*23
 for e in B(16,39):a[e]=a[e-16]+R(a[e-15])+a[e-7]+V(a[e-2])&A
 b,f,c,i,d,g,h,j=l
 for m in B(39):k=j+D(d)+E(d,g,h)+M[m]+a[m]&A;n=J(b)+F(b,f,c)&A;j,h,g,d,i,c,f,b=h,g,d,i+k&A,c,f,b,k+n&A
 return[v+c&A for v,c in y((b,f,c,i,d,g,h,j),l)]
def cu(a):return T(ak(b9,[0x44433452,a&A,a>>32&A,0x52484F57]+[0]*12)[:4])
def bg(b,f):
 c=[b[3],b[2],b[1],b[0]]+[0]*16;d=[b[7],b[6],b[5],b[4]]+[0]*16
 for a in B(16):e=d[a]+D(d[a+3])+E(d[a+3],d[a+2],d[a+1])+M[a]+f[a]&A;d[a+4]=c[a]+e&A;c[a+4]=e+J(c[a+3])+F(c[a+3],c[a+2],c[a+1])&A
 return c,d
def bh(a,c,d):b=a[7]+D(a[4])+E(a[4],a[5],a[6])+c+d&A;return[b+J(a[0])+F(a[0],a[1],a[2])&A,a[0],a[1],a[2],a[3]+b&A,a[4],a[5],a[6]]
def cv(c,r,s,t,u):
 h=[c[3],c[2],c[1],c[0],r,s,t,u,*O,0,0,0,0];e=[c[7],c[6],c[5],c[4],0,0,0,0,0,0,0,0,*Q];b=[0]*12+[*a6]
 for a in B(12):
  n,v,w,x,o=h[a],e[a],e[a+1],e[a+2],e[a+3]
  if a<8:m=h[a+3];l=h[a+4]-J(m)-F(m,h[a+2],h[a+1])&A;e[a+4]=n+l&A
  else:l=e[a+4]-n&A
  b[a]=l-v-D(o)-E(o,x,w)-M[a]&A
 g=[*b,0,0,0,0];k=[*ax(b),0,0,0,0]
 for i in B(16,20):
  for j in g,k:j[i]=j[i-16]+R(j[i-15])+j[i-7]+V(j[i-2])&A
 p=q(b[11])
 if g[16]!=cr or g[17]!=ce or k[16]-g[16]&A!=0xF7801000 or k[17]-g[17]&A!=3<<30 or not(p and bz(b[8])and c0(b[9])and bf(b[10])):return 0,b
 d,f=[*c],[*c]
 for a in B(18):
  d=bh(d,M[a],g[a]);f=bh(f,M[a],k[a])
  if a==7 and d[:4]!=[*O[::-1]]or a==11 and d[4:]!=[*Q[::-1]]or a==16 and(f[0]-d[0]&A!=bp or f[4]-d[4]&A!=256)or a==17 and(f[0]!=d[0]or f[4]-d[4]&A!=cc):return 0,b
 return p,b
def cf(c,a,b):return(a&b)if c==1 else a|b if c else a^b
class cg:
 def __init__(a):
  g=a.M=[0]*aj;a.lp=[a8//((1<<(1<<b))+1)<<(1<<b)for b in B(8)];o=dj;u=_Z(o,2,0,24);a.n_=[-k&d for k in u];a.ik=[0]*32
  for i in B(24):k=a.n_[i];a.ik[k>>1&7|k>>4&8|k>>5&16]=i
  a.b_=bv(o[48:64]);n=0;a.s_=[(n:=n+c)-c for c in a.b_];assert n==25
  for i in B(24):c1(g,G+12,i,u[i])
  for c in B(16):f(g,G+24,c,a.b_[c]<<5|a.s_[c])
  j=lambda b,i:K(g,b,i);U,X,b,c=advice_slp_sram(g);a.p_=U,X,b,c;a.pg=T(((k_:=j(260,i))>>4&a0,k_>>14&a0)for i in B(X));a.po=T(j(280,i)for i in B(24));a.l_=T((T(j(300+(l<<5),i)for i in B(j(402,l))),T(j(324+(l<<5),i)for i in B((7,7,5)[l])))for l in B(3));g[:2660]=[0]*2660;C,b,r=advice_b8b_sram(g);a.B_=C,b,Z(g,16,19),Z(g,19,19);e=S(o)-64>>1;v=0
  for J in B(25):
   c=J<<8;h=t+(J<<4)
   for l in B(H):v=v+(o[64+c+l]<<8|o[64+e+c+l])&m;_(g,h,l,v)
  stage123_sram(g,C,b,G+18,G+21,0,1,0,0);C=ao-bc&A;c=V(a6[3]);s=p
  for e in 0,1:
   for P in B(24):
    J=-(bx[e]<<11|u[P])-c&a2;n=[(0,0,0)]
    for i in B(32):
     I,D,y,U,X,Y,an,au,al=(x>>i&1 for x in(O[1],O[0],Q[1],Q[0],ae,C,J,z,b0));k=[]
     for h,ag,ah in n:
      for x in 0,1:
       o=x+X+ag;M=o&1
       if(not au or M==al)and(i>29 or not(v:=ah+Y+(U if y else M)-(I&D^I&x^D&x)-an)&1):k+=[(h|x<<i,o>>1,0 if i>29 else v>>1)]
     n=k
    L=[[],[],[],[]]
    for h,r,r in n:
     if q(bw-h&A):L[(-(ao-F(O[1],O[0],h)-(bc-E(Q[1],Q[0],h+ae&A)))-c&A)>>30]+=[h]
    for N in B(4):
     R=L[N]
     for v in B(1,S(R)):
      w=R[v];_k=w+ae&A;b=v
      while b and R[b-1]+ae&A>_k:R[b]=R[b-1];b-=1
      R[b]=w
     w=S(R);assert w in(8,16);_(g,G,e*96+P*4+N,w<<9|s-p)
     for v,h in W(R):f(g,s,v,h)
     s+=w>>3
  assert s==p+H;_mk_k4q(a,g)
class de:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf","mb","m0"
 def __init__(a):a.c=[0]*43;a.ev=[0]*27;a.ok=1;a.gt1=a.gt2=a.vf=a.ca=a.cf=a.mb=a.m0=0
 def gates(a):return sum(a.c[i]*L[274+i]for i in B(43))
dl=T(d8[i*43:(i+1)*43]for i in B(29))
def df(b,a):return[sum(m*dl[r][k]for r,m in W((1,b,*a)))for k in B(43)]
def dg(l,k,c,f):
 a=l+k&d;b=a+(c&d);e=b&N;b&=d;a|=f<<14|((b>>7^f^a>>10)&1)<<25|((b^a>>3^a>>7)&15)<<18
 def i(d,f):
  nonlocal e
  for b in B(d,f):e|=F(a>>b&1,c>>b&1,e>>b&1)<<b+1
 e|=((c>>18^b^b>>3^b>>7^f^a>>3^a>>4^a>>6^a>>7)&1)<<18;i(18,22);a|=((c>>19^b>>1^b>>4^b>>8^e>>19^a>>4^a>>5^a>>7^a>>8)&7)<<15;e|=((c>>14^c>>21^b>>10^b>>6^e>>21^f^a^a>>7^a>>9)&1)<<14;i(14,17);g=c^e;h=(g>>15^b^b>>4^b>>8^a>>1^a>>3)&7;j=(h^g>>19^b>>1^a>>4^a>>5^a>>8)&7;a|=h<<26|j<<22|((j^b>>4^a>>7)&7)<<11|((c>>11^g>>15^g>>19^b>>1^b>>8^e>>11^f^a>>1^a>>4^a>>5^a>>8)&1)<<29;i(22,24);a|=((h^h>>1^g>>20^c>>23^e>>23^b>>2^a>>5^a>>6)&3)<<30;assert R(a)-a&a2==c;return a
def c7(a,c):return a>>(c<<4)&m
def c3(c,e):d=c>>30&1^e;a=lambda b:(c>>(b+7&31)^c>>(b+18&31)^c>>b+3)&1;return(a(12)^d^1)&(a(23)^d)&(a(27)^d)&(d|a(13)&(a(24)^1)&(a(28)^1))!=0
def run_window_py(f,W,at,K=None,_=None,pz=None):
 c=de();r=c.c;a=c.ev;s=a8;v=b1;b=f.M;z=f.lp;aj=V(a6[3]);ab=ce-aj&A
 if _ is None:_=cu(W)
 pz=pz or(lambda:_)
 def u(a=1):r[41]+=a
 def y(*a):
  for b in B(0,S(a),2):r[a[b]]+=a[b+1]
 def aa():r[6]+=3;r[7]+=1;u()
 def U():r[6]+=7;r[7]+=1;u()
 def i(b):
  nonlocal n;r[19]+=1;u()
  if K and a[b]>=K[b]:c.ca+=1;n=1;return 1
  r[20]+=1;a[b]+=1;return 0
 def Z(*d):
  nonlocal n
  if a9 and any(a[b]>a9[b]for b in d):c.ca+=1;n=1;return 1
  return 0
 def L(a,b,c,d=0):u();r[40]+=2;return a^b^s*c,a|b if c^d else a&b
 def h(a,b):return a^s*b
 def X(a,b,c):r[0]+=1;r[18]+=1;return s*a if a==b else h(c,b^1)
 def a7(a,c,d,e):y(c,1,d,1,e,1);b=a&-a;return ar(b),a^b
 def q(a,b):r[40]+=1;return a^b
 def w(a,b):r[40]+=1;return a&b
 def j(a,b):r[40]+=1;return a|b
 def a1(a,b,e,f,c,g):d=q(a,b);return q(d,c),q(q(e,f),q(g,j(w(a,b),w(d,c))))
 def a4(n,h,o,e,k,a,b,c):
  g=d=0;u(3);m=n^s*(a&1)
  if not a&1:l=q(h,o);f,d,(b,c)=(l^s,(i:=w(e,k))^s,C(b,c,i))if a&2 else(l,j(e,k),(b,c))
  elif a&2:f,d,(b,c)=h,e^s,C(b,c,e)
  else:f=h^s;g=1+(i:=a>>2&1);a=a+8*i&31
  return w(m^s,f^s),d,g,b,c,a
 def a5(c,d,f,l,i,e,g,a,b):return(w(c,h(q(d,i),g)),*C(a,b,(j if g else w)(f,l)))if not e else(w(c,d^s),*C(a,b,f))if e==1 else(w(c,d),a,b)
 def C(a,c,b):return q(a,b),q(c,w(a,b))
 def an(a,c,e,b,d):u(2);r[40]+=4 if e else 1;return a&b|(a^b)&h(d,c)if e else a|b if c else a&b
 def T(b,c,f,a,g):u(2);r[40]+=3 if f else 1;return((b^(d:=h(g,c)))&(e:=q(a,d))^d,e)if f else(b|a if c else b&a,h(a,c))
 def au(a,d,c,b):u(2);return h(q(a,b)if c else a,d)
 def ad(a,b,c):r[40]+=2;return(a^b^s,a|b)if c else(a^b,a&b)
 def aq(b,C,V,E):
  a1=E&d;x=(V&d)+a1;b4=x&d;b2=x>>11&1;r[16]+=1;r[32]+=22;ag,a4,R,O,M,Q,U1,U2=[[0]*C for _ in B(8)];W,Z,_,ar=[-1,-1],[[],[]],[0,0],[0,0];x=(f.al0[b],f.al1[b],f.al2[b]);v=(E>>11)+ap[0]&l;D=(E>>11)+ap[1]&l
  def ab(a):f=a+8&l;g=a>>3&1;return 3 if a&120==120 else((c:=sum(13 if(d:=f if g^b else a)>>4&1^b else 7 if d>>5&1^b else d>>6&1^b for b in(0,1)))>14)+(c>20)
  for k in B(C):
   al=x[k];y(8,1,9,1,2,2,16,2,15,2);c=O[k]=0 if a1+(al>>16)<N else 1 if a1+(al&m)>=N else 2
   if c<2:
    if not Z[c]:
     _[c]=v+c&l;ar[c]=D+c&l;W[c]=ab(_[c]);y(20,2,7,2,41,2,0,8)
     if i(8+(W[c]>2)):return
    M[k]=W[c]
    if i(10+M[k]):return
    Z[c]+=[k]
   else:
    a0=v&127;M[k]=5 if a0 in(119,127)else 4 if a0&120==120 else 3 if a0&7==7 else ab(v);r[0]+=8
    if i(14+M[k]):return
  for k in B(C):r[0]+=(5406,166,31)[k];a4[k],Q[k],U2[k],U1[k],ag[k]=(f.k0,f.k1,f.k2)[k](b)
  def a7(b,f):
   u();a=f&1;e=[[h(r[0],a)]+[0]*10 for r in b];c=[r[0]if a else 0 for r in b]
   for d in B(1,11):
    j=f>>d&1;u()
    for a in B(C):e[a][d],c[a]=ad(b[a][d],c[a],j)
   return e,c
  V,b3=a7(Q,V);aw,b1=a7(U1,b4);u();P,U=[0]*C,[0]*C
  for k in B(C):
   b=q(q(b1[k],ag[k]),b3[k])^h(0,b2^(O[k]==1));R[k]=b;x=aw[k]+V[k]+[b];r[40]+=S(f.pg)
   for b,az in f.pg:x+=[x[b]^x[az]]
   P[k]=[x[o_]for o_ in f.po];U[k]=[[0]*4,(x[45],x[6],x[20],x[3],x[25],x[58],x[67],P[k][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]+[[1,1]]
  def F(a,b,c):return q(q(a,b),c)
  def K(a):return[a>>j&1 for j in B(19)]
  def L(a,b,c):return h(a,c)if b is None else q(a,b)
  def a5(b,c,d,a):return(w(b^s,a^s)if c else w(b,a))if d==0 else j(b,a^s)if c else j(b^s,a)
  def aa(c,b,J,C,a,v,y,f,i,z,A,B,G,H,I,K,u):a=w(a,J);D=t(11,y,C);j=h(p(14,v),c);k=t(14,h(e[4],c),j);l=t(15,z,k);a=w(a,h(p(15,q(G,k)),c)^s);E,d=o(12,f,D);x,n=o(13,i,E);a=w(a,q(x,j)^s);m=t(16,A,l);a=w(a,p(16,F(H,d,l))^s);r=t(17,B,m);a=w(a,h(p(17,F(I,n,m)),c)^s);g[0][b]=w(w(a,h(p(18,q(r,K)),c)^s),q(u,d)^s);g[5][b]=f;g[6][b]=i;g[11][b]=d;g[12][b]=n
  def Y(b):c=t(7,e[0],b);h,d=o(8,e[1],c);i,f=o(9,e[2],h);a,g=o(10,e[3],i);return a,d,f,g,w(X,p(11,q(J,a))^s)
  def z(c,a,b):return(j if c else w)(a,b)
  def a8(c):d=lambda k,a,b:z(c[k],a,b);return d,lambda k,a,b:(d(k,a,b),h(b,c[k])),lambda k,a:h(a,c[k])
  def a6(X,an,ao,ap,a,aj,ak,D,a4):
   nonlocal t,o,p;t,o,p=a8(X)
   for b in 0,1:
    ab=h(0,b);r=h(e[5],X[7]^b);al,y,M,B,am=Y(r);g[9][b]=y;g[10][b]=M;Q=q(e[7],y);E=q(e[8],M);J=q(e[9],B);Z=q(e[11],y);ad=q(e[13],y);S=q(G,w(A^s,y));ag=F(H,y,M);ae=q(e[14],M);_=F(e[17],M,B);M=q(e[19],B);ah=q(e[18],B);v=F(e[10],B,D)if a else q(e[10],B)^s
    for C in 0,1:
     d=b<<1|C;R=X[3]^C;x=an[C];l=ao[C];m=ap[C];n=N=O=0
     if a:
      W=a5(v,R,b,D)
      if not R:u(3);f=z(x,Q,W);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(W,x),h(f,l),h(c,m)
      else:V=ak if C else aj;f,i=T(Q,x,V>>4&1,W,D);c,j=T(E,l,V>>5&1,f,D);y,k=T(J,m,V>>6&1,c,D);K=q(y,r)^s
      g[7][d]=i;g[8][d]=j;g[13][d]=h(v,R^b)
     elif R==b:n=x^b;i=None;f=Q if n else ab;u(4*a4);c,j,y=(z(l,E,f),h(f,l),0)if n else(E if(N:=l^b)else ab,None,N^1);O,k,K=(y:=m^b,None,q(J,r)^s if y else h(r,b^1))if y else(0,h(c,m),q(z(m,J,c),r)^s);g[7][d]=h(0,n);g[8][d]=j if n else h(0,N);g[13][d]=v^s
     else:u(4*a4);f=z(x,Q,v);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(v,x),h(f,l),h(c,m);g[7][d]=i;g[8][d]=j;g[13][d]=v
     B,V,a1=(q(Z,y:=q(i,k)),q(_,y),q(S,w(A^s,i)))if i is not None else(L(h(Z,n),k,O),L(h(_,n),k,O),q(S,A^s)if n else S);U=lambda a:L(a,i,n);P=lambda a:L(a,j,N);y=lambda a:L(a,k,O);aa(b,d,am,al,K,B,U(ad),P(ae),y(M),U(e[15]),P(e[16]),y(e[20]),P(ag),V,P(ah),U(I),a1)
  def a9(v,j,u,p,t,m,f,h,d,k,l,n):c,i,o=(q(d,m),q(k,f),q(l,h))if n else(m,f,h);b=lambda a,r:q(a,r)if n else a;g[7][j]=c;g[8][j]=i;aa(v,j,u,p,t,b(q(e[11],c),l),q(e[13],c),q(e[14],i),q(e[19],o),b(e[15],d),b(e[16],k),b(e[20],l),F(H,m,i),b(F(e[17],f,o),d),b(q(e[18],h),k),b(I,d),q(G,w(A^s,c)))
  def ac(F,E,G):
   nonlocal t,o,p
   if G:r[40]+=4
   for a in 0,1:
    v=K(E if a else F);t,o,p=a8(v);d=w if a else j
    for b in 0,1:k=b<<1|a;i=h(e[5],v[7]^b);C,A,B,c,D=Y(i);l=b==a;g[13][k],u,(x,y,z)=(f:=q(e[10],c)^s,q(d(q(e[9],c),n:=d(q(e[8],B),m:=d(q(e[7],A),f))),i)^s,(h(f,a^1),h(m,a^1),h(n,a^1)))if l else(q(e[10],c),h(i,b^1),(0,0,0));a9(b,k,D,C,u,A,B,c,x,y,z,l)
  t=o=p=e=g=X=A=G=J=H=I=0
  for c in 0,1:
   x=Z[c]
   if not x:continue
   am,V,ao=_[c],ar[c],W[c];a=K(am);r[0]+=2;u(30-4*(ao>2));ai,ak,aj=h(0,a[1]),h(0,a[2]),h(0,a[1]^a[2])
   for k in x:
    e=P[k];g=U[k];X=a4[k];g[2:5]=[[v_]*2 for v_ in(ai,ak,aj)];A=h(R[k],b:=a[0]);G=q(w(A,h(e[22],b)),h(e[23],b^a[1]));J=h(e[6],b);H=h(e[12],b);I=h(e[21],b)
    if ao<3:a6(a,*[(a[w_],V>>w_&1)for w_ in(4,5,6)],0,0,0,0,0)
    else:ac(am,V,1)
  def ax(m):
   nonlocal t,o,p,e,g,X,A,G,J,H,I;e=P[m];g=U[m];X=a4[m];_=M[m];N,a,b,c,i=U2[m];W=q(a,b)^s;a=s,N,a,b,w(W,N)^s,W,s,c,0,i,w(i^s,w(c,W)^s);u(2);C=s if E&3==3 else N if E&3 else 0
   for L in B(2,11):Z=E>>L&1;r[18]+=1;r[40]+=2*(6!=L!=8);C=(s if Z else C)if L==6 else(C if Z else 0)if L==8 else(C|a[L])if Z else C&a[L]
   f=C;y(20,2,7,2,41,2);ak=q(e[22],f)
   def S(b,g):u(2);r[0]+=1;a,d,i,j,k,c=(R[m]^s,ak^s,e[23],e[6]^s,e[12]^s,e[21]^s)if b else(R[m],ak,q(e[23],f),e[6],e[12],e[21]);return a,q(w(a,d),h(i,b^g)),j,k,c
   def a0(b,a,c,d):u(c);r[0]+=1;e=lambda y,v:h(f if y else 0,v);return e(c,b),e(d,a),e(c^d,b^a)
   def a1(a,b,f):c,e,d=a0(b,f,a,a&b);g[2:5]=[[h]*2 for h in(c,e,d)];g[14]=[a^1,a^1]
   if _<4:
    a=_==3;d=K(v);A,G,J,H,I=S(d[0],d[1]);u(13);a1(d[0],d[1],d[2]);b=c=0
    if a:b=v^v+1&l;c=D^D+1&l;y(20,2,17,2,41,2)
    a6(d,*[(d[i],D>>i&1)for i in(4,5,6)],a,b,c,f,1)
   elif _==4:r[7]+=1;u(25);a=v&1;b=v>>1&1;A,G,J,H,I=S(a,b);a1(a,b,v>>2&1);ac(v,D,0)
   else:
    r[7]+=1;u();z=v,D;C=v^v+1&l,D^D+1&l;y(20,2,17,2)
    for n in 0,1:
     d=K(z[n]);k=K(C[n]);A,G,J,H,I=S(d[0],d[1]);g[2][n],g[3][n],g[4][n]=a0(d[1],d[2],k[1],k[2]);g[14][n]=not k[1]|k[2];t=lambda j,a,c:an(a,d[j],k[j],c,f);o=lambda j,a,c:T(a,d[j],k[j],c,f);p=lambda j,a:au(a,d[j],k[j],f);L=p(7,e[5])
     for x in 0,1:a=x<<1|n;b=h(0,x);c=L^b;N,i,j,O,Q=Y(c);u(2);V,b=(V:=h(q(e[10],O),d[3]^x),b if d[3]==x else V)if not k[3]else(h(b:=F(e[10],O,f),d[3]^x),a5(b,d[3],x,f));b,W=o(4,q(e[7],i),b);b,Z=o(5,q(e[8],j),b);b,_=o(6,q(e[9],O),b);g[13][a]=V;a9(x,a,Q,N,q(b,c)^s,i,j,O,W,Z,_,1)
  [ax(k)for k in B(C)if O[k]>1];return U,Q,U2
 y(39,28,38,28,41,30);n=0;a9=K and[a-b for a,b in zip(K,bm)]
 def ac(z,G,T,Z,ax,_,b,b1):
  nonlocal n;y(0,29,8,1,29,11,33,14);W=f.b_[b];b=aq(b,W,Z,_)
  if b is None:return 1
  an,U0,U2=b
  for a9 in B(W):
   h=an[a9];b=h[1];J1,J2=b[1]^b[2],b[3]^b[4]^b[5]^b[6];r[2]+=2;r[0]+=4;V=[(h[2][t]&1)<<1|h[3][t]&1 if h[14][t]else 4 for t in(0,1)]
   for l in B(4):
    o=l&1;S=l>>1;b3=h[0][l];s=V[o]
    for d in B(4):
     am=d<<6;K=b3>>am&e;U()
     if not K:continue
     r[20]+=1;a[20+(s>3)]+=1;r[34]+=18+4*(s>3);v=(h[5][l]^b[0])>>am&e;w=(b[7]^h[7][l]^h[9][S]^h[11][l])>>am&e;k=(J2^h[8][l]^h[10][S]^h[12][l])>>am&e;H=(h[6][l]^J1)>>am&e;I=h[13][l]>>am&e;j,d,p=(-(s>>1),-(s&1),-(s>>1^s&1))if s<4 else(h[2][o]>>am&e,h[3][o]>>am&e,h[4][o]>>am&e);x=(v^j)&w^k^p;C=(H^d)&k^I^d;K&=~(x|C)&e;U()
     while K:
      y(34,1,35,1,36,1);b0=(K&-K).bit_length()-1;K&=K-1;r[20]+=1;a[22]+=1;j=sum(((U0[a9][x]>>am&e)>>b0&1)<<x for x in B(11));c5=U2[a9];d=sum(((c5[k]>>am&e)>>b0&1)<<(1,2,3,7,9)[k]for k in B(5));p=_+(ap[o]<<11|di(d))&a2;y(1,1008,0,186,10,2,28,1);j=dg(j,Z,p,S);X=ax-R(j)&A;y(29,2,33,1,0,21,41,1)
      if not c3(X,0):U();continue
      d=f.ik(d>>1&7|d>>4&8|d>>5&16);r[0]+=67;q=j-Z&A;j=(X+q&A)>>30;d=(o<<6|o<<5)+(d<<2|j);d=f.a3f(d);r[0]+=392;N=16 if d>>8 else 8;d=d&g
      if i(23+(N>8)):return 1
      y(33,2,37,1,31,1,8,4+(N>8),41,2,0,21*(1+(N>8)));bc=f.a3t(d);bd=f.a3t(d+1&g)if N>8 else 0
      for d in B(N):
       u();m=(bc if d<8 else bd)>>((d&7)<<5)&A;L=m+ae&A;d=ao-F(O[1],O[0],m)&A;P=q+d&A;y(33,4,29,11,30,1,0,1,41,2)
       if(P^L)&a3 or F(O[0],m,q)-E(Q[0],L,P)&A!=b1:continue
       if i(25):return 1
       d=T+(O[1]-J(O[0])-F(O[0],m,q))&A;j=G+(O[0]-J(m)-F(m,q,T))&A;bf=Q[0]-O[0]-j-D(L)-E(L,P,d)-M[8]&A;y(33,11,29,15,0,21,41,1)
       if not c3(bf,1):continue
       if i(26):return 1
       y(33,420,29,596,30,35,0,14,41,28,42,2);Y,av=cv(z,G,T,q,m);c.gt1+=Y==1;c.gt2+=Y==2;c.vf+=Y<1
       if Y and be(z,av):c.m0=c.m0 or(c.mb,av);c.cf=1
       return 1
      U()
  return 0
 def ai(f,m,S,v,A,H,e,c,k):
  n=(e&7)-7;b=n<0;n&=7;a=[0]*15;W=e>>3&1;y(33,13,29,10,0,4,41,2);a[3]=h(z[0],W^b);j=s*b if W^b else z[0]
  for b in B(4,9):a[b],j=L(z[b-3],j,e>>b&1,1)
  l=j;Z=(e>>9&15)-7;t=Z-1;D=Z<0;G=t<0
  for b in B(9,13):a[b]=X(Z>>b-9&1,t>>b-9&1,l)
  j=X(D,G,l);a[13],j=L(z[6],j,e>>13&1,1);a[14],g=L(z[7],j,e>>14&1,1);U=n+(H&7);j=U&7;l=[0]*15;N=H>>3&1;u(2);l[3]=h(a[3],N^(U>=8));R=s*(U>7)if(U<8)^N else a[3]
  for b in B(4,15):l[b],R=L(a[b],R,H>>b&1)
  Y=R;af=q(g,Y);K=q(a[3],a[14]);M=q(a[4],g);_=q(a[5],g);a2=q(a[6],g);T=q(l[10],af);d=[q(l[b+6],l[b+11])for b in B(4)];at=q(a[13],d[0]);au=q(K,d[1]);av=q(M,d[2]);p=dk+A+1+(F(n,f,m)&7)+(E(j,S,v)&7)+(~n&7)&31;I=a[3]^s;o=a[4]^s
  for t,b,A,G in(3,8,a[3],l[3]),(4,16,a[4],l[4]):
   for D,Q,j in(f>>t&1,m>>t&1,A),(S>>t&1,v>>t&1,h(G,S>>t&1^1)):
    u(2)
    if D==Q:p=p+b*D&31
    elif b==8:I,o=C(I,o,j)
    else:o=q(o,j)
  if c&127>=8 and 8<=k&a0<=1022:
   r[0]+=4;u(8);b,f,m,j,l=(n>>2^c>>7)&1,c>>8&1,k>>10&1,k>>11&1,k>>12&1;b3,ax,b9,b0,b1,O=a4(h(at,b^m),h(au,f^j),h(a[13],b),h(K,f),h(d[1],j),p^(k>>14&1)<<4,I,o);r[0]+=3;u(4);b=(c>>9^(c-1&1)^1)&1;P=lambda v,f:(h(v,f),h(v,f^1));ba,bj,t=P(M,b),P(av,b^l),P(T,k&1);bd,D=h(d[2],l),h(d[3],k>>13&1);b6=O>>2&1;N,P,Q=zip(*(a5(b3,bj[m],ba[m],bd,ax,b9,b6,b0,b1)for m in(0,1)));b=O>>3&1;O=(O>>4^b)&1;f,j,R,V=c>>10&1,c>>11&1,c&127,[0]*8
   for G in B(4):m=G&1;A=R-G;v=A-1;y(8,1,0,3,41,4);l=h(a[5],(A>>1^f)&1)if A&1 else h(_,(f^1-(v>>1&1))&1);v,A=(a[6],(A>>2^j)&1)if A&3 else(a2,(j^1-(v>>2&1))&1);l,J=a1(l,D,v,t[m],P[m],Q[m]);J=h(J,O^A);l=w(N[m],h(l,b^1));V[G]=w(l,J);V[G+4]=w(l,J^s)
   return V
  def bk():
   Q=[]
   for U in B(8):
    y(41,3,8,1,9,1,20,5,17,6,0,2,7,2);c=(e>>15)-(65528|U)&x;k=c-1&x;F=not(c^k)&2;C=not(c^k)&4;z=c&127;f=c+(H>>15)&x;G=f+1&x;J=f-1&x;A=not(G^f|J^f)&31744;R=S=0;N=(n>>2^c>>7)&1;O=c>>8&1;P=(c>>9^k&1^1)&1;W=f>>10&1;Z=f>>11&1;l=f>>12&1;u(14 if z and A else 2+(8 if z else 6)+5*A);r[0]+=3*(z>0<A);i=(h(a[13],N),h(K,O),h(M,P),h(a[5]if F else _,((c>>1 if F else k>>1&1^1)^c>>10)&1),a[6]if C else a2)if z else((t:=[X(c>>b+7&1,k>>b+7&1,g)for b in B(5)])and(h(q(a[13],t[0]),n>>2&1),q(K,t[1]),q(h(M,k&1^1),t[2]),q(h(a[5],c>>1&1)if F else h(_,k>>1&1^1),t[3]),q(h(a[6],c>>2&1)if C else h(a2,k>>2&1^1),t[4])));R=z and(((c>>2 if C else k>>2&1^1)^c>>11)&1)<<4;c=h(T,f&1);j,S=([h(d[b],f>>10+b&1)for b in B(4)]+[c],(f>>14&1)<<4)if A else((j:=w(g^s,Y),k:=w(g,Y^s),[(u(3),q(d[b]if b<4 else c,h(0 if not((D:=(G^f)>>(E:=b+10)&1)|(L:=(J^f)>>E&1))else af if D&L else j if D else k,f>>E&1)))[1]for b in B(5)],u())[2],0);c,f,k=(h(at,N^W),h(au,O^Z),h(av,P^l))if z and A else(q(i[0],j[0]),q(i[1],j[1]),q(i[2],j[2]));l=p^R^S;m,v=a1(i[3],j[3],i[4],j[4],I,o);c,V,f,m,v,l=a4(c,f,i[0],i[1],j[1],l,m,v);c,m,v=a5(c,k,i[2],j[2],V,f,l>>2&1,m,v);u(2)
    if l>>3&1:m^=s;l^=16
    Q+=[w(c,w(m^s,h(v,l>>4&1)))]
   return Q
  return 0 if i(0)else bk()
 B0=[];g0=0;p0=0
 def _fl():
  nonlocal n,g0,p0
  if i(1):return
  a=S(B0);q=((1<<a)-1)*_1;r[40]+=32*(a<16);d=[sum((B0[d][9]>>5+b&1)<<d for d in B(a))for b in B(25)];m=_r(_S(d),_8);r[11]+=653;r[40]+=_g16
  for p in B(32):
   s=m[p]&q;r[5]+=1;u()
   if not s:continue
   t=_1_ if p>>4 else _0;Y=p&15
   for d in 0,64,P,192:
    h=s>>d&e;r[34]+=1;r[4]+=1;u()
    if not h:continue
    while h:
     r[7]+=1;u()
     if not p0:
      if i(2):return
      p0=8
     p0-=1;r[8]+=1;o=h&-h;h^=o;o=d|o.bit_length()-1;f=o>>4;Q,l,T,K,M,N,O,L,U,j,W,cv_=B0[o&15];w=(j-(v[f]<<5)&a2)>>5;o=w|Y<<25;y(34,2,35,1,36,1,31,15,29,1,33,1);u()
     if i(5):return
     X=(j&a2)<(w<<5);k=t(o);z=R(k)>>5&ay;C=k>>5&ay;y(0,52+_gu,29,1,3,1,25,2,24,1);u()
     if(z-C&ay)==w:
      V=(j>>30)-(((k>>5^k>>16)&3)-(k>>30)-(z<C)&3)-X&3;u()
      if not(V^V>>1)&1:
       if i(6)or i(7):return
       y(19,3,0,2,41,1)
       if Z(20,21,22):return
       _=V<<30|9240596|(173+v[f]&g)<<5;G=j+l+k+W&A;o=N+G-K-M&A;H=-J(G)-F(G,l,L)-O-D(o)-E(o,T,U)&A;I=ab-k&A;b5=I-H&a2;c.mb=cv_
       if ac(Q,l,G,H,I,b5,f,_):
        g0=cv_;x=sum(_1<<d for d in B(a)if B0[d][11]is cv_);h&=~(x>>d&e);s&=~x
        for o in B(p+1,32):m[o]&=~x
        y(40,32,30,16,41,16)
     r[4]+=1;u()
  B0.clear()
 def ag(b):
  nonlocal n;y(41,2,22,1,21,4,0,2)
  if Z(1,4):return
  b=[b&A,W&A,W>>32&A,970735620,*pz(),W>>64&A]+[0]*7;Q=ak(b9,b);r[42]+=1;L,X,i,d,S,N,c,c=Q;e,c,f,w=ch(Q);U=d-e&A;k=f-Y&A;m=c+Y-w+az&A;o=N+M[2]&A;p=L^X;q=L&X;s=S^N;d=(w>>15)-65528&x;e=d+(U>>15)&x;y(29,14,33,18,20,2,15,3,41,3);c=ai(L,X,S,N,c,U,w,d,e)
  if not c:return
  for d in B(8):
   y(21,1,19,1,0,1,41,1);t=c[d]
   for e in B(8):
    O=t>>(e<<5)&A;aa()
    while O:
     f,O=a7(O,32,33,29);f=e<<5|f;f=(f&63)<<3|f>>6<<13|d<<15;g=az|f;l=w-g&A;T=l+U&A;g=J(l);h=l&p|q;j=m+f+g+h+D(T)+(T&s^N)&A;y(29,8,27,3,33,4,12,1,41,1,22,1);a[4]+=1;B0.append((Q,l,T,g,h,i,o,L,S,j,k,b))
     if len(B0)==16:
      _fl();u()
      if n or g0 is b:return
     aa()
 for al in B(at):
  if n or ag(al):break
 r[7]+=1;u()
 if not n and B0:_fl()
 r[39]+=27;y(0,P,13,P,15,P,16,P,40,P,41,24);return c
def ch(k):d,l,i,n,e,m,g,j=k;f=J(d)+F(d,l,i)&A;h=-f-j-D(e)-E(e,m,g)-M[0]&A;b=g+M[1]&A;c=cr-db-cs-h+b&A;a=b-c&A;return f,c,a,cs-a&A
def c8(s=8,t=8,w=0):
 c,d,h=[],[],[]
 for i in B(20):
  b=1 if i<8 else 2
  if(b==1 and S(c)>=s)or b==2 and S(d)>=t:continue
  v,f,m,n,o=_Z(da,2,i*16,2)+_Z(da,4,i*16+4,3);j,q=divmod(v,24576);u=cu(j);e=[q,j,0,970735620,*u]+[0]*8;g=ak(b9,e);k,k,k,p=ch(g);l=p-(az|(f&63)<<3|f>>6<<13)&A;r,a=cv(g,l,m,n,o);assert r==b;(c if b==1 else d).append((a[8],a[9],a[10],a[11]))
  if w:h+=[(b,e,a,ax(a))]
 return c,d,h
def a1(b,e):c=e^b;a=e&s;d=c>>1;return(-1,0)if(c&1)or(a^s)&(d^b)else(a,d&a)
_B4=[]
def cz(bj,a,b2,d0,d2,d3,cr,cs):
 C=[a-b&A for a,b in y(a5,U)];c,d=bg(a4,C);g,h=bg(a4,a5);a,b=0xCC19E60C,0xF9983C0F
 def ao(b,d,e):
  c=[];a=0
  while not(n(a,d)==e and c.append(a))and(a:=a-b&b):0
  return c
 if not _B4:_B4.extend((ao(a,an,cq),ao(b,ba,bb)))
 b4,b7=_B4;c5,c6,c7,c8=S(b4),S(b7),~a&A,~b&A
 def ay(d,e,c,b):a,f=a1(b,c);return a>=0 and not(f^e)&a&d
 k=[0]*24;[f(k,a,j,l[16+j])for j in B(4)for a,l in((0,c),(2,d),(4,g),(6,h))];[f(k,8,j,C[j])or f(k,12,j,a5[j])for j in B(16)];w(k,16,L[234]);w(k,17,L[235]);b3={m:[0,0,.0,0]for m in b2};r=0,0,0
 def d1(P,v,L):
  a0=[(st,a)for st in v if(a:=ck(st))]
  for a in b2:
   x=ah(f"{bj}|c{P}|m{a}");c=x.getrandbits;w=x.random;k=b3[a];k[3]+=1;n=0;y=8 if a<2 else 12 if a==5 else 32
   for st,(g,O,E)in a0:
    for Q in B(y):
     if a in(1,5):i,d,e,f=(d3,d2)[a==1][Q]
     else:
      i=b4[al(w()*c5)]|c(32)&c7;e,f=C[10:12]if a==3 else(cs,cr)[a<4][c(4)]
      if a in(2,6):
       t=c(11);r,G,K,G=d0;N=c(19)
       for u in B(19):r^=K[u]*(N>>u&1)
       d=(az|(t&63)<<3|t>>6<<13)-r&A
      else:d=b7[al(w()*c6)]|c(32)&c8
     z=cl(g,O,E,i,d,e,f)
     if not z:continue
     T,U,W,X,Y,_,s,m,H,I,D=z;o,p=(Z(st,q,24)+r+[0]*12 for q,r in((8,[T,W,Y]),(12,[U,X,_])));o[8:12]=i,d,e,f;p[8:12]=i+an&A,d+ba&A,e+bq&A,f+aa&A;l=[D+J(m)+F(m,s,g[0])&A,m,s,g[0],g[1]+D&A,I,H,g[4]];q=l[:]
     for b in B(27,39):
      for h in o,p:h[b]=V(h[b-2])+h[b-7]+R(h[b-15])+h[b-16]&A
      l=bh(l,M[b],o[b]);q=bh(q,M[b],p[b])
     if l==q:n+=1;j=st[:];c9(j,i,d,e,f);k[1]+=not be(Z(j,16,4)[::-1]+Z(j,19,4)[::-1],Z(j,8,16))
   k[0]+=n;k[2]+=n/(S(v)*y)*2.**L
 for a,(b,t,E,_,bz)in W(ac):
  N=lambda x,m:(x&s,(m^x)>>1&(x&s));ab=((*N(b,3<<30),b),)+(r,)*5;N=ad[:3],ad[3:6],(*N(t,bp),t),r,(*N(E,3<<30),E),(_,bz,0);E=24+200*(not a);bm=b==a3;b=ah(f"{bj}|c{a}");b9=b.getrandbits;t=[k[:]for _ in B(E)];b0=.0
  for c in B(18,24):
   a2=(H,768,768,32,P,16)[c-18];g=[];o=.0;h=c<23;I,X,T=N[c-18];bs,bv,cx=ab[c-18];z=c-12;bn,bu,bo=ab[c-17]if h else r;c0,c2,c1=N[c-17]if h else r;cj=D(T)
   for i,G in W(t):
    e=lambda b,i:K(G,b,i);c3,_,aw,m,cv,_=b6(G,c)
    if c>18 and(cv or m or c<22 and e(12,c-5)-e(8,c-5)+U[c-14]+R(e(12,c-13))-R(e(8,c-13))&A):continue
    v,Q=a1(aw,T)
    if v<0 or(Q^X)&v&I:continue
    if c==18:bx,aq=e(2,5),e(0,5);Y=I|524320|v;a0=X|bx&524320|Q;ce,cg=a1(m,cx);ar=a3*bm;cf=bs|ce|83952640|ar;ch=bv|cg|aq&(83951616|ar)|(aq>>21&1)<<10
    else:Y,a0=I|v,X|Q
    b1=~Y&A;p=2.**-Y.bit_count();O,cw=(O_:=b5(G,c+1),e(6,z-3)-e(2,z-3)+O_&A)if h else(0,0)
    if c>18 and O:continue
    ai,aj,ap,bc,cy,ak,bw,bd=(e(q,z-j)for q in(4,0,6,2)for j in(1,2));cn,cp,cm,co,ca,cb=cy^ak,bw^bd,ai^aj,ap^bc,ai&aj,ap&bc
    for _ in B(a2):
     u=b9(32)&b1|a0
     if h:
      d=u+c3&A
      if c==18:
       if d&cf!=ch or not(d>>7^d>>19)&(d>>9^d>>18)&1:continue
       l=u+aw&A;q=d+m&A;av=D(l)-D(u)+J(q)-J(d)
      else:l=u^T;q=d;bl=D(u);av=(bl^cj)-bl
      if cw+av+(ak^l&cn)-(bd^u&cp)+(ca^q&cm)-(cb^d&co)&A:continue
      cd,_,at,ci=bt(G,z+1,d,u,q,l,O)
      if not(ay(bn,bu,bo,at+ci-cd&A)and ay(c0,c2,c1,at)):continue
     g+=[(i,u,p)];o+=p
   if not g:break
   b0+=lg(o/(E*a2));x=[]
   if h:
    bk=o/E;cu=b.random()*bk;au=.0;j=0
    for c4 in B(E):
     ct=cu+c4*bk
     while au+g[j][2]<ct and j+1<S(g):au+=g[j][2];j+=1
     x+=[(w(x_:=t[g[j][0]][:],c,g[j][1]),x_)[1]]
   else:x=[(w(x_:=t[i][:],c,u),x_)[1]for i,u,_ in g]
   t=x
  else:d1(a,t,b0)
 return b3
def a7(b,a):return b[a if 0<=a<aj else 0]
def j(b,a,c):
 if 0<=a<aj:b[a]=c&a8
def at(e,c,b,a,d):return a7(e,c+(b>>8-a))>>((b&(1<<8-a)-1)<<a)&d
def au(d,g,b,h,a,c):f=g+(b>>8-a);e=(b&(1<<8-a)-1)<<a;j(d,f,a7(d,f)&~(c<<e)|(h&c)<<e)
def r(c,a,b):return at(c,a,b,4,m)
def _(c,a,b,d):au(c,a,b,d,4,m)
def K(c,a,b):i=a+(b>>3);return c[i if 0<=i<aj else 0]>>((b&7)<<5)&A
def f(c,a,b,d):au(c,a,b,d,5,A)
def bi(c,a,b):return at(c,a,b,6,e)
def c1(c,a,b,d):au(c,a,b,d,6,e)
def av(c,a,b):return at(c,a,b,7,c5)
def bj(c,a,b,d):au(c,a,b,d,7,c5)
def Z(b,a,c):return[K(b,a,i)for i in B(c)]
def a(c,b,d=0):return K(c,b,d),K(c,b,d+1),K(c,b,d+2),K(c,b,d+3)
def _comp39_sram(m,n,u,d,v):
 p,y,c,s,p,p=h(m)
 for b in B(16):s(d,b,c(u,b))
 for b in B(16,39):s(d,b,c(d,b-16)+R(c(d,b-15))+c(d,b-7)+V(c(d,b-2))&A)
 e,g,i,o=a(m,n);f,j,k,l=a(m,n,4)
 for r in B(39):t=l+D(f)+E(f,j,k)+M[r]+c(d,r)&A;w=J(e)+F(e,g,i)&A;l,k,j,f,o,i,g,e=k,j,f,o+t&A,i,g,e,t+w&A
 q=0;b=0
 for x in e,g,i,o,f,j,k,l:q|=(x+c(n,b)&A)<<(b<<5);b+=1
 y(v,q)
def bs(m,n,o,q,d,b,i,p):
 f,f,c,g,f,f=h(m)
 for e in B(4):g(d,i+e,c(n,e));g(b,i+e,c(o,e))
 a=i+3
 while a>=4:l=c(d,a-1);j=c(b,a)-c(d,a)+J(l)+F(l,c(d,a-2),c(d,a-3))&A;g(d,a-4,j);k=c(b,a-1);g(b,a-4,c(b,a)-j-D(k)-E(k,c(b,a-2),c(b,a-3))-M[a-4+p]-c(q,a-4)&A);a-=1
b3=2,9,15,3,10,16;b4=13,26,19,14,27,20;ci=7,7,7,6,6,6;d0=H,1536,1536,32,P,16
def bk(a):
 b=0
 while a>>32:b+=32;a>>=32
 return b+cw(a)
def cw(c):
 b=0
 for a in 16,8,4,2,1:
  if c>>a:b+=a;c>>=a
 return b
def i(g):f=a7(g,31);b=f&e;c=f>>64&e;d=f>>P&e;a=f>>192&e;h=b+a&e;k=c<<17&e;d^=b;a^=c;c^=d;b^=a;d^=k;a=(a<<45|a>>19)&e;j(g,31,b|c<<64|d<<P|a<<192);return h>>32&A
def h(c):return lambda w:a7(c,w),lambda a,v:j(c,a,v),lambda b,i:K(c,b,i),lambda b,i,v:f(c,b,i,v),lambda b,i:bi(c,b,i),lambda b,i,v:c1(c,b,i,v)
def bt(n,a,g,j,d,f,o):c=lambda b,i:K(n,b,i);h=c(0,a-4);p=c(2,a-4);e=c(4,a-4);m=c(6,a-4);k=h+p+D(j)+E(j,c(2,a-2),c(2,a-3))&A;l=e+m+D(f)+E(f,c(6,a-2),c(6,a-3))&A;return-h+J(g)+F(g,c(0,a-2),c(0,a-3))&A,k,l-k+o&A,-e+J(d)+F(d,c(4,a-2),c(4,a-3))&A
def b5(b,a):return V(K(b,12,a-2))-V(K(b,8,a-2))+(K(b,12,a-7)-K(b,8,a-7))+U[a-16]+(R(K(b,12,a-15))-R(K(b,8,a-15)))&A
def b6(d,e):c=lambda b,i:K(d,b,i);a=e-12;g=b5(d,e);h,k,f,j=bt(d,a,c(0,a-1),c(2,a-1),c(4,a-1),c(6,a-1),g);return h,k+M[e]&A,f,f+j-h&A,g,j
def w(h,d,e):c=lambda b,i,v:f(h,b,i,v);k,m,n,p,o,l=b6(h,d);a=d-12;c(2,a,e);j=e-m&A;c(8,d,j);c(0,a,e+k&A);g=e+n&A;c(6,a,g);c(12,d,j+o&A);c(4,a,g+l&A)
def cj(b,c,d,e,a,f):return f-c-D(a)-E(a,e,d)-M[11]&A,a-b&A
def c4(a):
 b=0
 while a:a&=a-1;b+=1
 return b
def ck(f):c=lambda b,i:K(f,b,i);d=*a(f,0,8)[::-1],*a(f,2,8)[::-1];e=*a(f,4,8)[::-1],*a(f,6,8)[::-1];g=V(c(8,22))+c(8,17)&A;h=V(c(12,22))+c(12,17)&A;n=V(c(8,23))+c(8,18)&A;o=V(c(12,23))+c(12,18)&A;l=d[7]+D(d[4])+E(d[4],d[5],d[6])+M[24]&A;m=e[7]+D(e[4])+E(e[4],e[5],e[6])+M[24]&A;j=J(d[0])+F(d[0],d[1],d[2])&A;k=J(e[0])+F(e[0],e[1],e[2])&A;return 0 if(m+h+k+bb+an-l-g-j&A)else(d,e,(g,h,n,o,c(8,19),c(12,19),l,m,j,k))
def c9(a,g,h,c,d):
 for e,i in W((g,h,c,d)):f(a,8,8+e,i)
 for b in B(23,15,-1):f(a,8,b-16,K(a,8,b)-V(K(a,8,b-2))-K(a,8,b-7)-R(K(a,8,b-15))&A)
 bs(a,0,2,8,16,19,16,0)
def cl(a0,a1,y,t,h,e,k):
 B,H,K,N,l,o,P,z=a0;C,I,L,O,m,p,Q,z=a1;S,T,U,W,X,Y,a2,a3,Z,_=y;s=R(h);i=S+s+t&A;j=T+(s+bb&A)+(t+an&A)&A;a=a2+i&A;c=a3+j&A;b=a+Z&A
 if b!=c+_&A:return 0
 d=N+a&A;f=O+c&A;r=R(e);u=U+r+h&A;v=W+(r+cd&A)+(h+ba&A)&A;a=P+D(d)+E(d,l,o)+M[25]+u&A;c=Q+D(f)+E(f,m,p)+M[25]+v&A;q=F(b,B,H)
 if a+q&A!=c+F(b,C,I)&A:return 0
 G=a+J(b)+q&A;g=K+a&A;n=L+c&A;w=V(i)+X+R(k)+e&A;x=V(j)+Y+R(k+aa&A)+(e+bq&A)&A;a=o+D(g)+E(g,d,l)+M[26]+w&A
 if a!=p+D(n)+E(n,f,m)+M[26]+x&A:return 0
 return i,j,u,v,w,x,b,G,d,g,a
def c2(f,x,y,p,n,q,o):
 m,m,d,r,m,m=h(f);bs(f,0,2,x,p,n,4,12);bs(f,4,6,y,q,o,4,12);j,g,t,z=a(f,n);k,i,v,C=a(f,o)
 if(j>>30&1)or k!=j^a3 or i!=g-D(j)+D(k)+U[9]&A or c4(g^i)!=8:return-1,0
 w=v-t-(D(i)-D(g))-U[10]&A;l=(g^i)&A;e=0
 while 1:
  if E(i,k,e)-E(g,j,e)&A==w:
   for c,u in(p,n),(q,o):
    for b in B(3,-1,-1):r(c,b+4,d(c,b))
    for b in B(3,-1,-1):s=d(c,b+3);r(c,b,d(u,b)-d(c,b+4)+J(s)+F(s,d(c,b+2),d(c,b+1))&A)
   return e,l
  e=e-l&l
  if not e:return-1,0
def cm(d):
 e,e,c,g,e,e=h(d)
 for b in B(16):
  if b<8:g(8,b,0);g(12,b,0)
  else:g(12,b,c(8,b)+U[b]&A)
 if n(c(8,12),U[12])!=-aa&A:return 0
 for b in B(4):g(10,b,c(8,12+b));g(14,b,c(12,12+b))
 s,e=c2(d,10,14,16,18,20,22)
 if s<0:return 0
 f,m=c(16,4),c(20,4);p,q,i,r=a(d,18);t,u,j,k=a(d,22)
 if c(16,6)!=c(20,6)or c(16,7)!=c(20,7)or(f>>30&1)or m!=f^a3 or k-r&A!=D(j)-D(i)+E(j,u,t)-E(i,q,p)+U[11]&A:return 0
 if a(d,16)!=a(d,20):return 0
 w(d,16,c(C+1,6));w(d,17,c(C+1,7))
 if c(4,4)-c(0,4)&A!=bp or c(6,4)-c(2,4)&A!=256 or c(4,5)!=c(0,5)or c(6,5)-c(2,5)&A!=cc:return 0
 e,e,o,l,e,e=b6(d,18);return(not o)&(l==3<<30)
def k(b):a=aw[b+10];c=a&s;return c,(a^aw[b])>>1&c,a
def a9(h,j):
 a=1
 for c in B(32):
  i=j>>c&1;f=h>>c&1;d=0
  for b in 0,1:
   if not a>>b&1:continue
   for g in(-1,0,1)if f else(0,):
    e=g-b
    if e&1==i:d|=1<<(1 if e<0 else 0)
  a=d
  if not a:return 0
 return 1
def d1(D,E,q,s,n,L,J,e):
 F,M,O=k(q)if e==3 else k(n)if n>=0 else(1<<28|H,aw[46],0)if n==-2 else(0,0,0);G,N,P=k(s)if e==3 else(0,0,0);j=1;C=0
 for c in B(32):
  a=lambda z:z>>c&1;f,g,l,m,K,y,x,I=a(D),a(E),a(q),a(s),a(L),a(F),a(G),a(J);p=A=0
  for b in 0,1:
   if not j>>b&1:continue
   for u in 0,1:
    if y and u:break
    d=a(M)if y else I^u;i=d^a(O)
    for v in(0,1)if e==3 else(0,):
     if e==3:
      if x and v:break
      r=a(N)if x else v;h=(i if g else r^a(P))-(d if f else r)-b
     elif e==0:h=(g&m|i&(g^m))-(f&l|d&(f^l))-b
     elif e==1:h=(m if g else i)-(l if f else d)-b
     else:h=(g if i else m)-(f if d else l)-b
     if h&1==K:
      o=1 if h<0 else 0
      if not p>>o&1:p|=1<<o;A|=(b<<1|d)<<(o<<1)
  j=p;C|=A<<(c<<2)
  if not j:return-1
 b=0 if(j&1)else 1;t=0;c=31
 while c>=0:w=C>>(c<<2)+(b<<1)&3;t|=(w&1)<<c;b=w>>1;c-=1
 return t
def cx(a,c,p,f,q):
 l=f&s;r=(f^p)>>1&l;j=J(f);m=j&s;t=(j^q)>>1&m
 for b in B(32):a[c+b]=0
 def k(b,h):
  while b:
   d=cw(b);e=a[c+d]
   if e:b^=e>>1;h^=e&1
   else:
    f=b<<1|h
    for g in B(32):
     if a[c+g]>>d+1&1:a[c+g]^=f
    a[c+d]=f;return
 for b in B(32):
  if l>>b&1:k(1<<b,r>>b&1)
  if m>>b&1:k(1<<(b+2&31)|1<<(b+13&31)|1<<(b+22&31),t>>b&1)
 n=e=0
 for d in B(32):
  h=a[c+d]
  if h:n|=(h&1)<<d
  else:
   i=1<<d
   for o in B(32):
    g=a[c+o]
    if g and g>>d+1&1:i|=1<<o
   a[c+34+e]=i;e+=1
 a[c+32]=n;a[c+33]=e
def bl(a,b):
 d=a[b+32];e=a[b+33];f=i(a)
 for c in B(e):
  if f>>c&1:d^=a[b+34+c]
 return d
def stage0_core_sram(f,ap,an=1<<36,ah=1<<60):
 q=a5=ac=K=0;j(f,31,ap&a8|1);o,o,o,G,o,o=h(f);e=aw
 def m(a):
  nonlocal q,K
  if K or q+a>ah:K=1;return 1
  q+=a
 def g(j,a,b,c,d,k,e=1,h=1):return-1 if m(bo)else d1(j,a,b,c,d,k,i(f)if h else 0,e)
 l=lambda fn_,x,d:fn_(x^d)-fn_(x)&A;P=lambda a,b,c,x,y,z:F(a^x,b^y,c^z)-F(a,b,c)&A;L=lambda a,b,c,d:a-J(b)-F(b,c,d)&A;T=lambda t,a,b,c,d,r:t-D(a)-E(a,b,c)-M[r]-d&A
 if m(N):return 0,0,q
 for X in 1,2,4:
  if m(ag):return 0,0,q
  cx(f,200+(X<<6),e[4+X],e[14+X],e[40+X])
 al,ar,_=k(28);am,at,o=k(29);aj,aq,Q=k(0);ak,ad,O=k(1);o,af,R=k(25);o,ae,Z=k(24)
 def ao(k,q,S,a2,t):
  a0,a1,a3=k^e[14],q^e[15],t^_;M=L(a2,S,q,k);a5=e[52]-l(D,t,_)&A
  def a4():
   a1=b^Z;ad=L(j,h,a,d);ab,t,X,Y=e[30:34]
   for K in B(u):
    if(k:=g(c,s,b,a1,23,x))<0:break
    S=k-ad&A
    if P(a,d,S,O,Q,0)!=w:continue
    a0=k^Y;a8=e[57]-l(D,k,Y)&A
    if not a9(Y|X|t,a8):continue
    ac=L(h,a,d,S)
    for K in B(32):
     if(q:=g(b,a1,k,a0,22,W))<0:break
     if(q-ac^S)>>30&1:continue
     V=q^X;a7=e[58]-l(D,q,X)&A
     if g(q,V,21,20,0,a7,3,0)<0:continue
     for K in B(H):
      if(r:=g(k,a0,q,V,21,a8))<0:break
      a2=r^t;a6=e[59]-l(D,r,t)&A
      if not a9(t,a6-((r>>30&1)<<30)&A):continue
      ae=T(y,k,q,r,0,12)
      for K in B(u):
       if(N:=g(q,V,r,a2,20,a7))<0:break
       if l(D,N,ab)!=e[60]:continue
       J=a5=0
       while 1:
        if m(64):return 0
        if E(a2,N^ab,J)-E(r,N,J)&A==a6:a5=1;break
        J=J-t&t
        if not J:break
       if not a5:continue
       _=ae-N&A
       if n(_,U[12])!=-aa&A:continue
       if m(I):return 0
       for R,a3,af in(0,b,_),(1,c,T(z,b,k,q,r,13)),(2,o,T(F,c,b,k,q,14)),(3,p,T(M,o,c,b,k,15)):G(2,R,a3);G(6,R,a3+e[24+R]&A);G(8,12+R,af)
       for K in B(v):
        if m(18432):return 0
        G(C+1,7,i(f)&(~am&A)|at)
        if cm(f):return 1
   return 0
  for r in B(v):
   if(j:=g(q,a1,k,a0,-1,e[50],0))<0:break
   p=j+M&A
   if p&(1<<28|H|R)!=e[45]:continue
   V=p^e[37];X=e[53]-l(D,p,e[37])&A
   if not a9(e[37]|R,X):continue
   F=L(S,q,k,j)
   for r in B(Y):
    if(o:=g(af,af^R,ae,ae^Z,-2,e[54],2))<0:break
    h=o-F&A
    if E(a3,V,o)-E(t,p,o)&A!=a5 or P(k,j,h,e[14],0,0)!=e[51]or P(j,h,ad,0,0,O)!=e[61]:continue
    z=L(q,k,j,h)
    for r in B(I):
     if(c:=g(p,V,o,o,25,X))<0:break
     a=c-z&A
     if a&ak!=ad:continue
     w=e[62]-l(J,a,O)&A
     if not a9(O|Q,w):continue
     s=c^R;x=e[55]-l(D,c,R)&A
     if g(c,s,24,23,0,x,3,0)<0:continue
     y=L(k,j,h,a)
     for r in B(N):
      if(b:=g(c,s,24,23,0,x,3))<0:break
      d=b-y&A
      if d&aj!=aq or l(J,d,Q)!=e[63]or P(h,a,d,0,O,Q)!=e[64]:continue
      if m(N):return 0
      W=e[56]-l(D,b,Z)&A
      if not a9(Z|e[33]|e[32],W)or g(a,a^O,d,d^Q,-1,w,0,0)<0:continue
      if a4():return 1
      if K:return 0
  return 0
 while ac<an and not K:
  ac+=1
  if m(Y):break
  w=bl(f,264);a1=w^e[15];p=bl(f,328);a2=p^e[16];a3=lambda ix,tg,r=1:g(p,a2,w,a1,ix,tg,0,r)
  if a3(7,e[48],0)<0 or a3(4,e[49],0)<0:continue
  ai=~(p^w|a2^a1)&A
  def ab(e,h,b,c,d):
   g=ai&(~(b&s)&A)
   for j in B(16):
    if(k:=a3(e,h))<0:return-1
    for j in B(32):
     if m(H):return-1
     a=k^i(f)&g
     if l(J,a,b)==c and d(a)>=0:return a
   return-1
  if(S:=ab(7,e[48],e[17],e[43],lambda x:g(x,x^e[17],p,a2,8,e[47],0,0)))<0:continue
  if(a0:=ab(4,e[49],e[14],e[40],lambda x:g(w,a1,x,x^e[14],-1,e[50],0,0)))<0:continue
  for o in B(Y):
   if m(N):break
   a7=bl(f,456)
   if P(a7,S,p,e[18],e[17],e[16])!=e[47]:continue
   V=a0+L(a7,S,p,w)&A
   if V&al==ar and a9(_|e[37],e[52]-l(D,V,_)&A):break
  else:continue
  if K:continue
  a5=1
  for a4,a6 in W((a0,w,p,S)):G(0,a4,a6);G(4,a4,a6+e[4+a4]&A)
  G(C+1,6,V)
  if ao(a0,w,p,S,V):return 1,a5,q
 return 0,a5,q
def stage0a_sram(d,bb,b3=1<<50,au=1<<65,aw=1<<68):
 u=r=x=a0=0;j(d,31,bb&a8|1);p,p,c,g,p,p=h(d)
 def l(a):
  nonlocal r,x
  if x or r+a>aw:x=1;return 1
  r+=a
 if l(Y):return 0,0,r
 b0,aj=c(C,12),c(C,13);bd,al=c(C,8),c(C,9);ay,bc=cj(c(C,6),c(C,7),*a(d,C,8))
 while a0<b3 and not x:
  if a0&63==0:
   for ab in 0,1:
    o=0
    while o<16 and not l(Y):
     s=i(d)
     if bz(s)if ab==0 else c0(s):g(36+(ab<<1),o,s);o+=1
   o=0
   while o<16 and not l(Y):
    Q=i(d)&(aj^A)|b0&aj;an=ay-Q&A
    if q(an):
     ax=bc-D(al)-E(al,bd,Q)-M[10]&A
     while not l(Y):
      am=ax-(i(d)&(1<<30^A)|Q&1<<30)&A
      if bf(am):g(40,o,am);g(42,o,an);o+=1;break
   if l(N):break
   for e in B(4):k=c(36+(e<<1),0);g(8,8+e,k);g(12,8+e,k+U[8+e]&A);g(12,12+e,c(8,12+e)+U[12+e]&A)
   w(d,16,c(C+1,6));w(d,17,c(C+1,7))
  b=0;H=1
  while b>=0 and not x:
   if H:
    if l(v):break
    f=18+b;m=f-12;ah=b+b+b;S,T,b1=ad[ah:ah+3];V,p,z,a2,aq,p=b6(d,f);G,O=a1(z,b1);aa=b5(d,f+1)if b<5 else 0;Z=G>=0 and not(O^T)&G&S and(b==0 or not(aq or a2 or aa or f<22 and c(12,f-5)-c(8,f-5)+U[f-14]+R(c(12,f-13))-R(c(8,f-13))&A))
    if Z and b==0:
     ai,b7=a1(a2,a3)
     if ai<0:Z=0
     else:az,a6=c(2,5),c(0,5);ac=S|524320|G;ae=T|az&524320|O;g(30,0,0x45010400|ai);g(30,1,a3|b7|a6&0x45010000|(a6>>21&1)<<10)
    else:ac,ae=S|G,T|O
    if not Z:b-=1;H=0;continue
    ar=c(4,m-3)+c(6,m-3)-c(0,m-3)-c(2,m-3)+aa&A if b<5 else 0;at=c(0,m-3)-c(4,m-3)&A if b<5 else 0
    for e,y in W((d0[b],~ac&A,ae,V,z,ar,at,a2)):g(24+b,e,y)
    H=0
   k=24+b
   if l(64):break
   ak=c(k,0)
   if ak<=0:b-=1;continue
   if l(v):break
   g(k,0,ak-1);f=18+b;m=f-12;t=i(d)&c(k,1)|c(k,2);V,z=c(k,3),c(k,4)
   if b<5:
    n=t+V&A
    if b==0 and(n&c(30,0)!=c(30,1)or not(n>>7^n>>19)&(n>>9^n>>18)&1):continue
    y=t+z&A;_=n+c(k,7)&A;K,L=m-1,m-2
    if c(k,5)+D(y)+E(y,c(6,K),c(6,L))-D(t)-E(t,c(2,K),c(2,L))+(J(_)-J(n)if b==0 else 0)+F(_,c(4,K),c(4,L))-F(n,c(0,K),c(0,L))+c(k,6)&A:continue
    b4,p,a9,b8=bt(d,m+1,n,t,_,y,b5(d,19)if b==0 else 0);X=b+b+b+3;b2,p=a1(a9+b8-b4&A,0);ag,be=a1(a9,ad[X+2])
    if b2<0 or ag<0 or(be^ad[X+1])&ag&ad[X]:continue
   if l(I):break
   w(d,f,t)
   if b<5:b+=1;H=1;continue
   if l(N):break
   if not(bg:=ck(d)):continue
   b9,ba,av=bg
   for bh in B(P):
    if l(I):break
    s=i(d);af=s&15;ao,ap,a4,a5=c(36,s>>4&15),c(38,s>>8&15),c(40,af),c(42,af)
    if not cl(b9,ba,av,ao,ap,a4,a5):continue
    if u+2>au or l(bo):return 0,u,r
    c9(d,ao,ap,a4,a5)
    for e in B(4):g(C+12,e,c(16,3-e));g(C+12,4+e,c(19,3-e))
    for e in B(16):g(12,e,c(8,e)+U[e]&A)
    _comp39_sram(d,C+12,8,C+5,C+10);_comp39_sram(d,C+12,12,C+5,C+11);u+=2
    if a7(d,C+10)==a7(d,C+11):return 1,u,r
  a0+=1
 return 0,u,r
def cn(e,d):
 c=0
 for b in B(32):a=d&bi(e,0,b)>>32;a^=a>>16;a^=a>>8;a^=a>>4;a^=a>>2;a^=a>>1;c|=(a&1)<<b
 return c
def advice_b8b_sram(r,L=1<<24):
 e=0;K,K,c,d,l,s=h(r)
 def o(a):
  nonlocal e
  if e+a>L:return 1
  e+=a;return 0
 if o(ag):return 0,0,e
 for a in B(32):
  k=1<<32+a
  for b in B(32):k|=(R(1<<b)>>a&1)<<b
  s(0,a,k)
 for g in B(32):
  if o(N):return 0,0,e
  for w in B(g,32):
   if l(0,w)>>g&1:break
  i=l(0,w);s(0,w,l(0,g));s(0,g,i)
  for a in B(32):
   if a!=g and l(0,a)>>g&1:s(0,a,l(0,a)^i)
 D=cn(r,1028);v=0
 for m in B(32):
  if 142874118>>m&1:continue
  if o(I):return 0,0,e
  z=1<<m|(4 if m==19 else I if m==31 else 2 if m==29 else 0);d(8,v,z);d(11,v,cn(r,z));v+=1
 if o(u):return 0,0,e
 for a in B(5):
  k=((1028^D)>>a&1)<<24
  for b in B(24):k|=((c(8,b)^c(11,b))>>a&1)<<b
  d(14,a,k)
 C=a=0
 for b in B(24):
  if a>=5:break
  q=-1
  for f in B(a,5):
   if c(14,f)>>b&1:q=f;break
  if q<0:continue
  i=c(14,q);d(14,q,c(14,a));d(14,a,i)
  for f in B(5):
   if f!=a and c(14,f)>>b&1:d(14,f,c(14,f)^i)
  d(15,a,b);C|=1<<b;a+=1
 x,E=1028,D
 for j in B(5):
  p=c(15,j)
  if c(14,j)>>24&1:x^=c(8,p);E^=c(11,p)
 t=0
 for b in B(24):
  if C>>b&1:continue
  y,F=c(8,b),c(11,b)
  for j in B(5):
   if c(14,j)>>b&1:p=c(15,j);y^=c(8,p);F^=c(11,p)
  d(16,t,y);d(19,t,F);t+=1
 for n in B(19):
  if o(I):return 0,0,e
  H,J=c(16,n),c(19,n)
  for A in B(n):H^=c(16,A);J^=c(19,A)
  d(G+18,n,H);d(G+21,n,J)
 return x,E,e
def co(g,b,h,a,y,D,A,x,C):
 p,s,l,i,n,d=h&1,h>>1&1,h>>2&1,g-1,0,0;c=lambda z:z>>b&1;o=lambda j:ci[j]>>g&1
 for j in B(6):
  if o(j)and b3[j]<b<=b4[j]:n|=(h>>3+d&1)<<j;d+=1
 u,w,r,t=c(y),c(D),c(A),c(x);q=w^a^p;k=r|a if c(O[0])else r&a;m=t if c(Q[0])else q
 if not 1^k^m^s^c(C):return-1
 e=u^a^l
 for j in B(6):
  if o(j)and b4[j]==b:
   f=n>>j&1
   if e!=(1^f if j<2 else f if j==2 else f^i if j<5 else 1^f^i):return-1
 if b==30 and(e==(g!=0)or q!=t)or b==31 and g and e!=(i!=0):return-1
 v=a&p|(a|p)&w|((1^k)&m|(1^k^m)&s)<<1|(a&l|(a|l)&(1^u))<<2;d=0
 for j in B(6):
  if o(j)and b3[j]<b+1<=b4[j]:v|=(e if b3[j]==b else n>>j&1)<<3+d;d+=1
 return v
def advice_k4dp_sram(a,am=16,al=2048,an=256,af=1<<40):
 C=i=b=0;at,ac,ad,ad,g,s=h(a);ap=V(a6[3])
 def c(a):
  nonlocal C,b
  if b or C+a>af:b=1;return 1
  C+=a
 for a4 in B(am):
  if b:break
  a5=9246132+(b1[a4]<<5)
  for ar in B(12288):
   if c(12):break
   ac(ar,0)
  for ah in B(al):
   if c(Y):break
   u=K(a,p,ah);ab=q(bw-u&A)
   if not ab:continue
   M=u+ae&A;X=ao-F(O[1],O[0],u)&A;R=-(X-(bc-E(Q[1],Q[0],M)))-ap&A;ai=R&d;x=0
   while x<24 and g(G+12,x)!=ai:x+=1
   if x>23:continue
   for U in B(3):
    if c(Y):break
    v,T=12288,12416
    def a0(c):
     b=3
     for a in B(6):
      if(ci[a]>>U&1)and b3[a]<c<=b4[a]:b+=1
     return 1<<b
    for k in B(a0(32)):s(v,k,1)
    for j in B(31,10,-1):
     for k in B(a0(j)):
      if c(I):break
      Z=0
      for L in 0,1:
       y=co(U,j,k,L,R,X,u,M,a5)
       if y>=0:Z+=g(v,y)
      s(T,k,Z)
     if b:break
     v,T=T,v
    s(12544,0,0);z=1
    while z and not c(I):
     z-=1;W=g(12544,z);a1,k,j=W>>16,W>>4&o,W&15
     if j==11:
      l=g(v,k)
      if l:w=(x<<11)+a1;s(0,w,g(0,w)+((l<<6)+(l<<5)if ab==1 else(l<<5)+(l<<4))+(l<<2))
     else:
      for L in 0,1:
       y=co(U,j,k,L,R,X,u,M,a5)
       if y>=0:s(12544,z,(a1|L<<j)<<16|y<<4|j+1);z+=1
  if b:break
  D=i
  for ag in B(3):
   if i>=25 or c(H):break
   a3=0;e=t+(i<<4)
   for aq in B(16):ac(e+aq,a8)
   for ak in B(an):
    S,J=0,-1
    for w in B(49152):
     if c(32):break
     aa=g(0,w)
     if aa>S:S,J=aa,w
    if b or J<0 or c(P):break
    s(0,J,0);a3+=S;_(a,e,ak,J)
   if b or ag and a3<2200000000:break
   i+=1
  if not(b or c(P)):
   f(a,G+24,a4,i-D<<5|D);e=t+(D<<4);a2=lambda v_:(N,0)if v_==m else(-g(G+12,v_>>11)&d,v_&d)
   for a7 in B(1,i-D<<8):
    if c(P):break
    a9=r(a,e,a7);aj=a2(a9);n=a7
    while n and a2(r(a,e,n-1))>aj:
     if c(P):break
     _(a,e,n,r(a,e,n-1));n-=1
    _(a,e,n,a9)
 return i,C
def bu(r,b,i,k,q,l,M,n,R,u,S=0):
 G,U,V,o,m,H=h(r);c=(1<<i)-1;d=0
 def g(a):
  nonlocal u,d
  if d or u+a>R:d=1;return 1
  u+=a
 def L(x,e):
  nonlocal b,n;z,f=bk(x),bk(e);o(M,n,z<<4|f<<14);n+=1;H(l,b,m(l,z)^m(l,f));p=x|e;j=1<<b
  for a in B(i):
   if c>>a&1 and(f:=G(k+a))&p==p:U(k+a,f^p|j)
  b+=1
 for a in B(i):
  if g(v):break
  if not(s:=m(q,a)):c^=1<<a;continue
  for N in B(b):
   if m(l,N)==s:o(q+16,a,N);c^=1<<a;break
 while c and not d:
  j=0
  for a in B(i):
   if not c>>a&1:continue
   if g(I):break
   if not(x:=G(k+a)):c^=1<<a;continue
   f=x&-x;p=x^f
   if not p:o(q+16,a,bk(f));c^=1<<a;j=1
   elif not p&p-1:o(q+16,a,b);c^=1<<a;L(f,p);j=1
  if j or d:continue
  if g(Y):break
  t=E=J=0;K=1
  for a in B(i):t|=r[k+a]*(c>>a&1)
  while t and not g(Y):
   f=t&-t;t^=f;w=0
   for a in B(i):w|=(c>>a&1 and r[k+a]&f>0)<<a
   if E and not w&w-1:continue
   z=t
   while z and not g(I):
    D=z&-z;z^=D;F=sum(r[k+a]&D>0 for a in B(i)if w>>a&1)
    if F>E:E,J,K=F,f,D
  if not g(I):L(J,K)
 return b,n,u,not d
def dh(a,_,a1,Y,s):
 T=lambda b,i,v:f(a,b,i,v);k=23;P=o=0;l=0xFBD64DB4B2015106;h=2200;q=2300;j=2330;K=2400
 def z(a):
  nonlocal s,o
  if o or s+a>Y:o=1;return 1
  s+=a
 def W(b):a[I+((b&b8)>>8)]|=1<<(b&g)
 def C(b,d):
  if a[I+((b&b8)>>8)]>>(b&g)&1:
   for c in B(d):
    if a[h+c]==b:return c
  return-1
 def O(e,d):
  for b in B(d):
   c=C(e^a[h+b],d)
   if c>b:return b,c
  return-1,-1
 for a2 in B(I,1088):
  if z(12):break
  a[a2]=0
 if not z(N):
  for i in B(23):v=1<<i;a[h+i]=v;W(v)
  for c in B(24):V=cp[c];a[q+c]=a[X+c]=V;a[j+c]=c4(V)-1
 while not o:
  U=0;A=-1
  for c in B(24):
   d=a[j+c]
   if d:U+=1
   if d==1 and A<0:A=c
  if not U:return P,s,1
  if z(u):break
  if A>=0:G,J=O(a[q+A],k)
  else:
   y=-1;L=-1000000;m=0
   for i in B(k):
    Z=a[h+i];a0=1<<i
    for D in B(i+1,k):
     if z(ag):break
     M=Z^a[h+D]
     if C(M,k)>=0:continue
     p=a0|1<<D;x=F=0
     for c in B(24):
      d=a[j+c]
      if d and(a[X+c]&p==p or(d==2 and C(a[q+c]^M,k)>=0)or d==3 and O(a[q+c]^M,k)[0]>=0):x+=1;F+=(d<<1)-1
     if x>y or x==y and F>L:y,L,m=x,F,1;a[K]=i<<8|D
     elif x==y and F==L and m<H:a[K+m]=i<<8|D;m+=1
    if o:break
   if o:break
   l^=l<<13&e;l^=l>>7;l^=l<<17&e;n=m;Q=l
   while n<=l>>1:n<<=1
   while n>=m:
    if Q>=n:Q-=n
    n>>=1
   S=a[K+Q];G,J=S>>8,S&g
  w=a[h+G]^a[h+J];t=k;k+=1;a[h+t]=w;W(w);T(_,P,G<<4|J<<14);P+=1;p=1<<G|1<<J;E=1<<t
  for c in B(24):
   d=a[j+c]
   if not d:continue
   R=a[q+c]
   if R==w:a[j+c]=0;T(a1,c,t);a[X+c]=E
   elif a[X+c]&p==p:a[X+c]=a[X+c]^p|E;a[j+c]=d-1
   elif d==2:
    r=C(R^w,t)
    if r>=0:a[X+c]=E|1<<r;a[j+c]=1
   elif d==3:
    r,b=O(R^w,t)
    if r>=0:a[X+c]=E|1<<r|1<<b;a[j+c]=2
 return 0,s,0
def advice_slp_sram(D,E=1<<55):
 c=w=q=i=aa=ab=A=0;b3,a3,g,o,s,l=h(D)
 def p(a):
  nonlocal c,A
  if A or c+a>E:A=1;return 1
  c+=a
 if p(H):return 0,0,0,c
 for bk in B(16):a3(bk,0)
 aa,c,r=dh(D,260,280,E,c)
 if not r or p(I):return i,aa,ab,c
 for O in B(3):
  V,y,Y=((4,16,7),(4,16,7),(5,24,5))[O];a1=1<<V;a9=300+(O<<5);be=a9+24;U=ak=0
  if p(u):break
  for f in B(Y):
   n=0
   for a0 in B(y):
    if O==0:ah=b1[a0]
    elif O==1:ah=g(G+24,a0)
    else:ac=-s(G+12,a0)&d;ah=ac>>1&7|(ac>>7&1)<<3|(ac>>9&1)<<4
    if ah>>f&1:n|=1<<a0
   for bg,bd in(1,0x55555555),(2,858993459),(4,252645135),(8,16711935):n^=(n&bd)<<bg
   if V==5:n^=(n&m)<<16
   n&=(1<<a1)-1;ak|=(n&1)<<f;T=n&~1;o(404,f,T);U|=T
  for e in B(a1-1,0,-1):
   if(U>>e&1)and e&e-1:U|=1<<(e^e&-e)
  z,x=V,0
  for a in B(V):o(408,1<<a,a);l(48,a,1<<a)
  for e in B(1,a1):
   if(U>>e&1)and e&e-1:ar=e&-e;o(a9,x,1|g(408,ar)<<4|g(408,e^ar)<<14);x+=1;o(408,e,z);l(48,z,1<<z);z+=1
  for f in B(Y):
   T=g(404,f);af=0
   for e in B(1,a1):
    if T>>e&1:af|=1<<g(408,e)
   l(180,f,af);a3(X+f,af);o(196,f,m)
  z,x,c,r=bu(D,z,Y,X,180,48,a9,x,E,c,0)
  if not r:break
  for f in B(Y):o(be,f,g(196,f)<<1|ak>>f&1)
  o(402,O,x);ab+=x
 return i,aa,ab,c
def stage0b_sram(e,R,Q=2,P=4096,k=1<<50):
 if k<H:return 0,0,0,0
 f,f,g,d,f,f=h(e);c=256;l=r=s=0;j(e,31,R&a8|1)
 for L in B(Q):
  if c+u>k:break
  for b in B(4):G=g(8,12+b)if L==0 else i(e);d(9,b,G);d(10,b,G+U[12+b]&A)
  if n(g(9,0),U[12])!=-aa&A:c+=256;continue
  c+=12288;m,o=c2(e,9,10,11,13,15,17)
  if m<0:continue
  I,K,w,x=a(e,11);O,T,z,N=a(e,13);y=x-J(w)-F(w,K,I)&A;V=N-x-y-D(z)-E(z,T,O)-M[11]&A;p=o^A;S=0x9E3779B9&p|p&-p;v=t=0
  for f in B(P):
   if c+H>k:return r,s,l,c
   if q(V-((t|m)-y&A)&A):v+=1
   t=(t|o)+S&p;c+=256
  if c+H>k:break
  c+=256
  if v>l:
   l,r,s=v,m,o
   for b in B(4):d(C,b,g(9,b));d(C,4+b,g(11,b));d(C+1,b,g(13,b))
   d(C+1,4,m);d(C+1,5,o)
 return r,s,l,c
def startup_sram(c,e,d=1000000):
 a=0
 for b in B(16):
  if a+64>d:return a
  j(c,C+b,0);a+=64
 for b in B(6):
  if a+64>d:return a
  j(c,G+12+b,a7(e,G+12+b));a+=64
 return a
def stage123_sram(a,b1,bf,b6,bh,al=1<<19,b4=1,aq=0,an=0,a9=1<<37):
 bj,a3,ag,bb,a5,bi=h(a);j=ap=aa=c=0
 def l(a):
  nonlocal j,c
  if c or j+a>a9:c=1;return 1
  j+=a
 def a4(a,b):
  for c in B(a,b):
   if l(12):return 1
   a3(c,0)
  return 0
 D,f=b1,bf
 if b4 and not c and not a4(af,t):
  e,a8=af,t
  for M in B(25):
   U,X=2047,0
   for aj in B(H):
    if l(Y):break
    a1=r(a,a8,aj)
    if a1==m:continue
    ab=a1&d;k=-a5(G+12,a1>>11)&d;aw=ab+k;s=1<<aj
    if k<U:U=k
    if k>X:X=k
    for v in B(11):
     if ab>>v&1:a[e+v]|=s
     if aw>>v&1:a[e+11+v]|=s
    if aw>>11&1:a[e+22]|=s
    for b5,x in W((1,2,3,7,9)):
     if k>>x&1:a[e+23+b5]|=s
    a[e+28]|=s
   if c:break
   a[e+29]=X<<16|U;e+=32;a8+=16
 be=V(a6[3])
 if an and not c and not(a4(p,p+H)or l(P)):
  for b in B(12):a3(G+b,0)
  for av in B(2):
   if av:
    y=0
    for b in B(192):
     if l(64):break
     ad=r(a,G,b)>>9;_(a,G,b,ad<<9|y);y+=ad+7>>3
    if l(64):break
    for b3 in B(6):a3(C+40+b3,0)
   for ba in B(aq,aq+an):
    if l(I):break
    J=b0&z;x=0
    for M in B(32):
     if not z>>M&1:
      if ba>>x&1:J|=1<<M
      x+=1
    L=J-ae&A
    if not q(bw-L&A):continue
    a7=-(ao-F(O[1],O[0],L)-(bc-E(Q[1],Q[0],J)))-be&A;b7=a7>>30;ai=a7&a2;ah=ai>>11;b9=ai&d;a0=0 if ah==bx[0]else 1 if ah==bx[1]else 2
    if a0>1:continue
    u=0
    while u<24 and a5(G+12,u)!=b9:u+=1
    if u>23:continue
    b=(a0<<6)+(a0<<5)+(u<<2)+b7;ak=r(a,G,b)
    if not av:_(a,G,b,(ak>>9)+1<<9);aa+=1
    else:y=ak&511;S=at(a,C+40,b,3,g);bb(p+y+(S>>3),S&7,L);au(a,C+40,b,S+1,3,g)
   if c:break
 return ap,aa,j
def stage4_sel_sram(b,k,l=C+46,i=8000000):
 d=0
 if k==0:
  for m in B(C,C+32):
   if d+12>i:return d
   j(b,m,0);d+=12
  return d
 for a in B(27):
  if d+P>i:return d
  d+=128
  if k==1:
   g=K(b,l,a)
   if g>K(b,C,a):f(b,C,a,g)
   c1(b,C+4,a,bi(b,C+4,a)+g)
  else:
   e=c6(K(b,C,a),a)
   if e>c[a]:e=c[a]
   h=bn(e,bi(b,C+4,a))
   if h>aq[a]:h=aq[a]
   f(b,C+14,a,e);bj(b,C+18,a,h)
 return d
def s13_out_sram(l,b,i,f=1024):
 a=0;d=C+32
 for g in B(4):
  for h in 0,8:
   if a+96>f:return a
   e=0
   for c in B(8):z=h+c;e|=((i if g&1 else b)[z]+(U[z]&-(g>2))&A)<<224-(c<<5)
   j(l,d,e);d+=1;a+=96
 return a
def dc4_drive_sram(n,p,g=0,r=196608,i=c,o=aq):
 b=n.M;g=g or 1239<<53;[bj(b,C,a,0)or bj(b,C+18,a,o[a])or f(b,C+14,a,i[a])for a in B(27)];e=h=k=0
 while e<g:
  if any(av(b,C,a)+K(b,C+14,a)>av(b,C+18,a)for a in B(27)):k=1;break
  l=run_window_py(n,e,r,i,(),lambda:[((d:=p())if not s else d)>>s&A for s in(0,32,64,96)])
  if l.cf:h=1;s13_out_sram(b,l.m0[0],l.m0[1]);break
  for a in B(27):bj(b,C,a,av(b,C,a)+l.ev[a])
  e+=1
 return h,e,k
def b7(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def di(b):c,d,e,f,g=(b>>j&1 for j in(1,2,3,7,9));a=1^d^e;return 65|b&14|(1^a&c)<<4|a<<5|b&640|((1^g)&(1^f&a))<<10
def d3(cv):
 j=cg();D=j.M;J=[a-b&A for a,b in y(a5,U)];bk=be(a4,J)|0;a=sum(ac[a][:3]!=ac[b][:3]for a in B(7)for b in B(a+1,7));ao=sum(di(k)==k for k in j.n_);assert bk and a==21 and S(D)==18272 and ao==24;bo=[];_P=lambda s:not(s&0x8841200 or(s>>1^s>>29|s>>2^s>>19^1|s>>10^s>>31^1)&1)
 for s in cv["trials"]:
  b4=s["trial"];b8=None
  if not b4:
   bf=ah(f"alg|{s['seed']}");Y=al=0;bb=bf.randrange;w_=j.B_[1]
   for s in B(16):
    U_=[((R(d)>>5)-(d>>5)&ay,d,d>>24&1|d>>25&2|d>>26&4|d>>28&8)for _ in B(16)for k in[bb(1<<19)]if[d:=w_,*(d:=d^K(D,G+21,b)*(k>>b&1)for b in B(19))]];ot=_r(_S([sum(((n+b1[w]&ay)>>b&1)<<w for w,(n,_,_)in W(U_))for b in B(25)]),_8)
    for w,(n,d,g_)in W(U_):
     f0=0;s0=R(d)
     for s in B(32):g,q_=((_p0,_0),(_p1,_1_))[s>15];I=n|(r_:=s&15)<<25;o=q_(I);I=ot[s]>>w*17&1 and g(I);s=R(o);eq=(s>>5)-(o>>5)&ay==n;Y+=eq and(I>0)!=(_P(s)and not(s^o)&31);f0|=I and o==d and r_==g_
     al+=f0 and _P(s0)and not(s0^d)&31
   assert not Y and al==H;e=[0]*aj;_,q=h(e)[2:4];s=1<<28;[q(C+1,E,J[E])or q(C+3,E,a5[E])or E<8 and q(C,E,a4[E])for E in B(16)];I=_comp39_sram;I(e,C,C+1,C+5,C+10);I(e,C,C+3,C+5,C+11);bl=(e[C+10]==e[C+11])|0;at,df=bg(a4,J);bt,bx=bg(a4,a5)
   def a9():[q(8,12+a,J[12+a])or[q(b,a,c[16+a])for b,c in((0,at),(2,df),(4,bt),(6,bx))]for a in B(4)];q(C+1,6,L[234]);q(C+1,7,L[235])
   a9();bs=cm(e);I=bf.getrandbits;V,W2=I(H),I(H);I=stage0_core_sram;bi=stage0a_sram;e4=10**4;x,bz,bu=I(e,V,1<<20,s);au=bz==1 and 0<bu<=s and _(0,3)!=at[19]and _(C+1,6)!=L[234];x,I,bw=I(e,V,8,e4);a9();cr,ct,cu,x=stage0b_sram(e,V,2,N);b9=ct==z and cr&z==b0&z and Z(e,C,12)==bv(a6+O+Q)and cu>=1;u=(bs and au and not I and 0<bw<=e4)|0;ad=[]
   for I in V,W2:a9();ck,c5,x=bi(e,I,X,e4,1<<36);I=Z(e,C+12,8);u&=ck and c5>=2 and _(C,0)==a6[0]and T(I)!=a4 and(am:=Z(e,8,16))!=(br:=Z(e,12,16))and be(I,am)and br==ax(am);ad+=[I]
   I,c4,d7=bi(e,V,4,2,N);u&=ad[0]!=ad[1]and not(I|c4)and 0<d7<=N;b5=run_window_py(j,0,8,c);[f(D,C+46,k,b5.ev[k])for k in B(27)];I=stage4_sel_sram;ai=0<I(D,0)+I(D,1)+I(D,2)<=8*10**6 and 0<I(e,1,C+46,200)<=200 and all(K(D,C+14,k)==(bq:=min(c[k],c6(b6:=b5.ev[k],k)))and av(D,C+18,k)==min(aq[k],bn(bq,b6))for k in B(27));an,bp=j.B_[:2];I,dd,db=advice_b8b_sram(e);dc=I==an and dd==bp and db<=1<<24 and e[G+18:G+24]==D[G+18:G+24]
   def a8(a,b):e[a:a+b]=D[a:a+b]
   I=startup_sram(e,D)==1408;a8(t,400);cs,d8,cq=stage123_sram(e,an,bp,G+18,G+21,0,1,0xd83d38,64);I&=not cs and d8==8 and e[af:af+800]==D[af:af+800]and not(e[p]^D[p])&A and cq<=1<<37;a8(p,H);r2=advice_k4dp_sram;c9,c8=r2(e,2,4,4,s);x,ca=r2(e,1,1,H,N);cb={r(D,t,l)for l in B(H)};s=c9>=2 and _(G+24,0)*_(G+24,1)and 0<c8<=s and 0<ca<=N and all(r(e,t,l)in cb if l<4 else r(e,t,l)==m for l in B(H));a8(G+24,2);d0=advice_slp_sram(e,v)[3];cc,cd,ce,cz=j.p_;a2=[1<<i for i in B(23)];[a2.append(a2[da]^a2[de])for da,de in j.pg];ae=sum(S(b3)<=c1 and([a7:=[R_>>i&1 for i in B(ch)]]+[a7.append(cf(Y_&3,a7[Y_>>4&a0]^Y_>>2&1,a7[Y_>>14&a0]^Y_>>3&1))for Y_ in b3])and sum(1<<b for b,o in W(cl)if(o&1 if o>>1==m else a7[o>>1]^o&1))==(b1[R_]if not ag else j.b_[R_]<<5|j.s_[R_]if ag==1 else(k:=j.n_[R_])>>1&7|k>>4&8|k>>5&16)for ag,((b3,cl),(ch,ci,c1))in W(y(j.l_,((4,16,38),(4,16,29),(5,24,64))))for R_ in B(ci));s=dc and s and not cc and cd==63 and 0<ce<=123 and T(a2[i]for i in j.po)==cp and ae==56 and 0<cz<=1<<55 and 0<d0<=v;bh=s13_out_sram(e,[0]*16,J);aa=1
   for P in B(N):
    for M in j.n_:
     F=(P|M if P&1 else M&P)>>1&1
     for b in B(2,11):g=P>>b&1;F=g|F if b==6 else F&g if b==8 else F|M>>b&1 if g else F&M>>b&1
     aa&=F==P+M>>11
   assert bl&u&s&b9&I&ai&aa and bh<=1024;b8=dict(y("sfs_ok sfs_sram disjoint_21 mem_words nk5_ok_24 lut3_ok_56 rsl_262k_fails rsl_ok_256 csb_2048_ok p0_core_s1_ok p0a_live_ok adv_sram_ok p0b_ok p13_ok p4_exact_ok s13_aux".split(),(bk,bl,a,S(D),ao,ae,Y,al,aa,au|0,u|0,s|0,b9|0,I|0,ai|0,bh)))
  bo+=[b7(b4,b8)]
 return bo
def d4(p):
 n,n,e=c8(8,8,1);j=[]
 for r in p["trials"]:
  b=r["trial"];f=g=None;h=None
  if b<S(e):i,k,a,o=e[b];f=''.join('%08x'%v for v in k+a);g=''.join('%08x'%v for v in k+o);c,d,l,m=bz(a[8])|0,c0(a[9])|0,bf(a[10])|0,q(a[11]);assert c&d&l and m==i;h={"tier":i,"f8":c,"f9":d,"f10":l,"f11_tier":m}
  j+=[b7(b,h,f,g)]
 return j
def ca(D):
 f=cg();J=[];N=D["experiment_id"][-1]=="d";m=run_window_py
 def j(e,a):d=df(e,a.ev);return d,sum(a>b for a,b in y(a.c,d))
 for E in D["trials"]:
  w=E["trial"];l=None
  if not w:
   if not N:d=m(f,10000,Y,c);P,n=j(Y,d);a,u=(sum(abs(a-b)for a,b in y(x,z))for x,z in((d.c,L[149:]),(d.ev,L[122:])));assert not(n|a|u|d.vf|d.ca)and d.gt1==5 and d.gt2==5;l=dict(y("win_id n_cvs cdiff_l1 ediff_l1 thm41_viol verif_fail good_t1 good_t2 gates thm41_ub".split(),(10000,Y,a,u,n,d.vf,d.gt1,d.gt2,d.gates(),sum(a*b for a,b in y(P,L[274:])))))
   else:O=ah("nat|"+E["seed"]);g=O.getrandbits;o=g(48);A=[g(32)for _ in B(4)];d=m(f,o,Y,c,A);b,i=j(Y,d);assert not(i|d.vf|d.ca)and d.ok and d.gt1+d.gt2 and 25000<=(a:=d.ev)[4]<=42000 and 22000<=a[5]<=48000 and 2500<=a[7]<=6000;n=[max(bm[k]+1,e>>13)for k,e in W(c)];h=m(f,o,32,n,A);b,Q=j(32,h);q=all(a<=b for a,b in y(h.ev,n))|0;z=lambda:g(H);n=dc4_drive_sram;b,o,p=n(f,z,2,8,c,aq);F_=[e+100 for e in c];b,b,b=n(f,z,4,16,c,F_);v=all(av(f.M,C,k)<=F_[k]for k in B(27))|0;assert not(Q|h.vf|p)and h.ca&q&b&v and o==2;l=dict(y("nat_cvs nat_t1 nat_t2 nat_a0 nat_rsl_hit nat_claw nat_viol tight_abort tight_ok drv_wins drv_halt drv_ok".split(),(Y,d.gt1,d.gt2,a[4],a[5],a[7],i,h.ca,q,o,b,v)))
  J+=[b7(w,l)]
 return J
def d5(i):
 h=ah("w1011|"+i);g=h.getrandbits;l,j=cj(O[2],O[3],Q[0],Q[1],Q[2],Q[3]);a,b=[],[]
 while S(a)<16 or S(b)<16:
  c=g(32)&(~z&A)|b0&z;f=l-c&A;d=q(f)
  if(d==1 and S(a)<16)or d==2 and S(b)<16:
   k=j-D(Q[1])-E(Q[1],Q[0],c)-M[10]&A
   while 1:
    m=g(32)&~(1<<30)|c&1<<30;e=k-m&A
    if bf(e):(a if d==1 else b).append((e,f));break
 return a,b
def d6(p):
 k=p["experiment_id"];j=[];f=[0]*aj;r,A,s=advice_b8b_sram(f);t=r,A,Z(f,16,19),Z(f,19,19);a={"1":(1,),"3":(0,2,3),"6":(4,6),"5":(5,)}[k[-1]];u,v,s=c8(8*(1 in a),12*(5 in a));m=-78-(a[0]>3);o=2+6*(S(a)<2)
 for i in p["trials"]:
  l=i["trial"];g=None
  if not l:
   q=k+"|"+i["seed"];y,z=d5(q);h={d:[0,0,.0,0]for d in a}
   for w in B(o):
    x=cz(f"{q}|r{w}",0,a,t,u,v,y,z)
    for d in a:c,e=h[d],x[d];h[d]=[c[0]+e[0],c[1]+e[1],c[2]+e[2]/o,max(c[3],e[3])]
   g={"disjoint_cars":7}
   for d in a:b=h[d];n=round(lg(b[2]),5)if b[2]else-999.;assert not b[1]and b[0]>1<b[3]and m<=n<=m+6;g|={f"m{d}_hits":b[0],f"m{d}_alive":b[3],f"m{d}_vf":b[1],f"m{d}_log2":n}
  j+=[b7(l,g)]
 return j
def main():import json,sys;a=json.load(sys.stdin);b=a["experiment_id"];c={"a":d3,"s":d4,"y":ca,"d":ca}.get(b[-1],d6)(a);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
