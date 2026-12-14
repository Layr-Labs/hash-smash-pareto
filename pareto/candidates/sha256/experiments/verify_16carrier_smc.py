"""16-carrier (120/120 disjoint) SFS witness replay, 7x64 LCB audit & live exact-schedule SMC probe."""
import base64,hashlib,json,lzma,math,random,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1LfF<6Qs%fFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!jGY?j$OmfP*oM#o}nPGgB~o2)jaU4N0AoFwQ_Ub_9?zF=s^RDymKUnET4ibHt%2R@`xqW81XR7M}k6iTOhtTG-07X!RY5BoZ|EX33@Q{T?a8R#fv0od#OQ|E5eU7Zy>fk)!%jyW(i?>{DURJbx9c2KEp6lEc92+<b3M4&RZ1u8Yfpi;|L9*KMflRHQ)b333+|$_a!H(4_go1$Dl1weD>{kC=|h&^ennjRaql=9(5>!8cq-v_C!=_vbgr;l+G?CS_~V@q>$W#|3_^Wc{g%EW3wZ#j-~o(*Vuf4>hRCjQXTVT$&^z**lGIrXM^<J>qWvO8|Tz$xhktx(e3t4+sn=BSBG5>u_ry@`5U12~w_n_1ourT}vs6^P~X?Bi~w#fMAKo>m~+f$u0fZninf1ay&_bG)7Fcg7P<e1<@OR4dm@vJE+QR$)`#VT^r@8+N|<Gn&@lvs2X@6w^+zQpccp<8}37Sm4<6+d3;X_M8YOD%sDHn;Xx9})1u+q0v#d8M0I~n6o`|L(k?BpAb6RZ`>T|wh2^yGO&r2c6Dk1i_kQ)t-VK&fu|tR8=3AV+u65nj<J{E0rd`^h+nHiHE)s7t7@mf^QX0o!``>>c+^=gpOY8G?5=Cw?|4DNJp(Lv-B$X5U3$1heqNe(x=<m|+^jf@1+DWT807hKndVodpM&DqlxU=-~DB5iSuk-+CY|#i~k@skn$Ft|&Q3YU4`QcHTHhN~mkR2<*9}nsqXA>TLH2UZi^{oPOH$j>rKK-`9(8)2%0aWjY>0P<aEu7~1J>q+@69fmMB?n}+;CYq<nCXEo?Dex^(6Y;HqT7=Vqx(ja{asavK!Zp4W^<t3Rj4H}7=7Lh`drb~9DZIlOZu&z&A{zpJ<NU4a6X-&HX<7E?uf&6mB32qWVL<yR9F<=gwINgBTt^bTixk2gC}8@DRw=ajzGlStt7gjXGB8$gK;X_O`u!9n%<cj6%9vO@`w!n#D=82@_!O=CY4YO>ZCR3<$Fafo?TCnrhz`eM@L$W!e9T2gPc^pe2;<njeX3=Bjdpkzld!fW_L7@)S!(hbP>boYNuaHVkzi%M1GLrwLZNt<cws0;P6qSqf_6dqqCFy7sTbJxqC}iHogl2PX;5XLvR(T2kMv=)J_co73a6^59m%2py7g!w5x)nHz1juZy5z7>Z#2`#l>Pwk%}M}VH;wMNWIyL@J^NQT~(8Cu!v`bTSfL^VT#Lj*A0`S#FpgsNzdIH`x5f?D{Ell)4sO~VcC~OQA&6nKF-z25*1~d-biY2rbe>3;ONX!w)8Zb5Z@0Gf_Q})I|6oc*N-e9^!Kb=A%CxNSePXt?uJXNGL@}^j6|r6nh6n-A5p)rSVxaqg;R>H+2u>*{^SbTpL}KZMprYt*|_lWy~`(GtgTwnR{|{P;)Mz;xNZ~MS0I5`$uomXR@dE<1ocTk+$LMQ5uzQRTBoVyBOTkTq}X$uuqNHZ8kwxdMW=AW>&FOBb6cqNe0;<%qT<B?6Sw0Rs-)Oj?3wIoh(tHoS5278sU{qzeADiG<pE>0=`T+i&3La-v2OG;0P1@i0G`qkaHzNQ0*BQ~dQWU>6j>L2L+X47{Yfcj7PSz=Fn>!%gB@qaPBrpR{!Wj+XVQHvquB^Apw6Ru+%BmtIDk!ZRwN{W3Lbt`#7R8g1{&_y|LzP+N^0a(jW}=}jjK$UdqY>8+}R5h5;ruXkfTUV7WxeEugR9YB3^5x4~-J95^C5wp|+?rYLH$>d0W0<rJ|6jW1i2Bpu-*+L<?S{-&N;g;gpbdk8HKn({gqHMw*D0*uNTw)j%#d1g)2U5_3B#f^@CK61b-lXGCf%%ZVn-*P<tvDNoqZul7%qs$@K;rFxtkxw>wE1mn(61J|&!avd()|4gI=$B6YI0AX?IJgspnp5X6LPG@Wu|2FCYPokmiykbKNF&4Nt+O_(4FehXSStnGn7?nZUvnZ6N;4<WFhxSo$%__wNwZGCYWwTPx#=sA0yKGqOp01d}t#=25p_?5}3}vej0fvI5(kSI=RIKg`D>f&&1ea?<u8T2KMwiSmY8VI{a<4H6r~RHXHI^JdxsgclvnVv=N_S66xH6|`FtERblOLQ^u2gn>-bPSBn12ing{{;63ZA|OvbQs_8~9nR-C?1ji0G+W*LvH`x`J<u=>5Uaq+}ArkqJQYLncsTFHY9GQ$2B2LFl>D>lBZwc4Qw1gn@LMXDpFPg8`j99NMVo+D4?Q!<Z71Gy#?-t{S8GCn%a{2V!>L2tpT5IpYTf*d5I!G!Kf82=n3h1}&G!f&JaqWyZnDz6=j8*9<qSmWx@ARc@vGWSz)_hNerzBC8RjZ*?;%T=6-!<k}-PAix2B*;ads21)M|TCqZ0X7457mOt0PXpCqEv*l4CzIbzAcy0{(KC+?+M4wOR3A+D<geOGRATaYT!&gu9+=*Q-81uNlk*OeYCMviPWmsxDFw-~I!}wO60H_iwLTLiV4d3I4B^n*I4;W-b$7*M~s{kq!&7g7;6dIR&8|kHIW3K1)GwV$!TsK@830y}?drJ)8QxB>2R{W42)L7<XiRc|1#BrEBV;#|*H~SDl0Uy+Q=Oq$r-N?X)w09Uq>XRY_EdBOgAW<9_=nPj)jccr~l)#x7B3FyHGLR-K6#(19WH7QKvUA-{xf!b&m*;aFX#pX~b*h1hn^<>z$~;}BEaSm=(*)s8ZuS?Bqn)<1m~`P3_S70=6~jI`EJ(b6-jIQwzQHGrr=axo&6RDu{YS6s7iXl(#b^A?P?j;BwlKGOWlg8v{6;hhkm9qNYU%!kfss!GovP;4EQk{SCYPFd>dL6n^EK@-sJ6vxzlT}06U}~fz_dpzUXS5W2*o#_0Q1C&eB>l&9mJF5l~t;i{4JeqNeCLDw?mMN<fqKec>yz%3)-5Ae`EQ;czvlJ$qg-Kju^aXH{Y=HvktP8IFaranh{{7l7~qEN{U;)1Q2Wypx+Aq_i-8PD^Cm0C|}e(bzrhsP~&eih52HD2Vdz}0N=wASvGnktJ6HoOe}YO9|+O@y7vn8W(lkQ0Q-a9Rv0AP5}ndt-tr4znclQ(|IsTN*w@#u#%zHKlFSN6{|#xh{H^E#uEMa26jRu;0tBPSRRplYS;lHEluqlbFbj=voiF-W2#x+)anEXhCaxVe^4O9>>8ZR>YMzO+N8^qLjab=yxMdi<e)z2e^FZ^!tP@^_OX8hYp`j&I#*7<ITB^808B)mSVdaBWdSYrF#laDZA$bBFHp}*4m~t=#-fsD_J(ErL9L5zEV>(d<Y7g&X@{Y9L&B_LiWUKluUc!&aKj@0<J}+drpx6Uek(AQ{)a<8^)D}BZLG!n(bh?FH9`O~HRRy1iK;443>0&YZi?H&RIOLO+=hhYt%y+k?p_Jo2#e~>#i?e)PI$TsH3Z70EuO0m*OVXD_w}%|OsQtT7yTB$PQ&>zZqnnLsC|=^zm2>A@C{O7zjjhy;T%*5MpnS4t038Vl<SCm03lpe^_VNsKrn`P&HGVTaFha$wLNd3ix}k{}SNe+K32&Z|F4w>ks$oz*T@bPAz<dj_Ef^p*K)2hMZ2tmxb@|==9-PcDK*<xgqD)4Jw9QWzfa?=<IimESrC^5z6|&Qv0b*icd3zqb|1~fB5Jw~KPRkYvS-YNgf}hGI7_(@7Y=z-F)J2G+8hfd+^efYrnZ+3fnO?@Tq`~eO8=?ZFF9l1PzC}Zm=6gnPhFU>>wh#wd0$BqSG-z^Cr$&n07HZoO*Ok=X>|@4Hj^cwmKCe40r3H4e??G}fZrL3CH14Zy0yx4`S$4wmySooZV2C^V#gsf)l(X)ZOF!&37@D&;eJlt1@jo|fNQ@pa@kM@s$?XRZpcbB?)e?eFSgvuoYQKbaby4{O=K~}C5#95^7dG?(Kp=HU+#^s?hY2NCS}N^5@pomJDGiO`@p+W<u{N`VXOr?S1dgi5!R~sOXh=bBK@Z&|W@dAN|2%Co-@>HQV^MRd`Mh)Dun4N|zI3G$P89xr#M0oI@w@;4zmH0KHD8bi00I9UkRkv82w!M9vBYQl0ssI200dcD'))
_W=_B[:784];_S=_B[784:];_a=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);_b,_c=0xbca1c321,0x71e9ba98;U= lambda x,n:((x>>n)|(x<<(32-n)))&M;S0= lambda x:U(x,2)^U(x,13)^U(x,22);S1= lambda x:U(x,6)^U(x,11)^U(x,25);X= lambda x:U(x,7)^U(x,18)^(x>>3);s1= lambda x:U(x,17)^U(x,19)^(x>>10);ch= lambda x,y,z:(x&y)^((~x&M)&z);mj= lambda x,y,z:(x&y)^(x&z)^(y&z);_Q=[S0(i)for i in R(65536)];_P=[S0(i<<16)for i in R(65536)];_T=[S1(i)for i in R(65536)];_R=[S1(i<<16)for i in R(65536)]
def cN(u,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+X(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=u;A=[];E=[]
 for r in R(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+v)&M for i,v in zip(u,(a,b,c,d,e,f,g,h))],A,E,w
def _Z():
 cl=[X(1<<j)for j in R(32)];V=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(V[r]>>c)&1);V[c],V[p]=V[p],V[c]
  for r in R(32):
   if r!=c and((V[r]>>c)&1):V[r]^=V[c]
 return[sum(1<<i for i in R(32)if(V[i]>>(32+j))&1)for j in R(32)]
IC=_Z()
def _7(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def L(*p):
 fm=fv=xv=0
 for b,c in p:
  k=1<<b;fm|=k
  if c in"1u":fv|=k
  if c in"un":xv|=k
 return fm,fv,xv
_y= lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1]);_w= lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]));A=(L((30,"u")),L((31,"u"),(30,"n")),L((31,"n"),(30,"n")));E8=(L((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),L((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")));E9=L((19,"u"),(5,"n"));EQ=(0,0,0);E0=(L((25,"u"),(24,"u"),(16,"u")),L((26,"u"),(25,"n"),(24,"u"),(16,"u")),L((25,"u"),(24,"u"),(17,"u"),(16,"n")),L((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")));E2=(A[0],A[2],A[1]);E3=(L((30,"0")),EQ);CS=((0,0,0,0,0,1),(1,0,0,0,0,0),(0,0,0,1,0,1),(0,0,0,2,1,1),(0,0,1,0,0,1),(2,0,0,0,0,0),(0,1,2,0,0,1),(0,0,1,1,0,1),(0,0,1,2,1,1),(1,0,0,1,0,0),(1,0,0,2,1,0),(1,0,1,0,0,0),(0,1,2,1,0,1),(0,1,2,2,1,1),(1,1,2,0,0,0),(0,1,3,0,0,1));CR=[({18:A[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]},r)for a,b,c,d,e,r in CS]
def _e(cl,d):
 fm,fv,xv=cl;c=(d^xv)&M
 if c&1:return None
 cn=c>>1
 if(((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 sm=(d^c)&0x7fffffff;sv=sm&cn
 if(fm&sm&(fv^sv))!=0:return None
 return(fm|sm,(fv&fm)|sv)
def rt(_j,r):B,I,C,J,N,wy=_j;W=(s1(wy[r-2])-s1(N[r-2])+wy[r-7]-N[r-7]+X(wy[r-15])-X(N[r-15])+_a[r-16])&M;rx=(B[r-4]+I[r-4]+S1(I[r-1])+ch(I[r-1],I[r-2],I[r-3]))&M;ry=(C[r-4]+J[r-4]+S1(J[r-1])+ch(J[r-1],J[r-2],J[r-3]))&M;G=(-B[r-4]+S0(B[r-1])+mj(B[r-1],B[r-2],B[r-3]))&M;T=(-C[r-4]+S0(C[r-1])+mj(C[r-1],C[r-2],C[r-3]))&M;H=(ry-rx+W)&M; return(rx+K[r])&M,G,T,W,H,(H+T-G)&M
def sp(_j,s,rk,G,T,W,H):B,I,C,J,N,wy=_j;ye=(s+H)&M;w0=(s-rk)&M; return(B+[(s+G)&M],I+[s],C+[(ye+T)&M],J+[ye],N+[w0],wy+[(w0+W)&M])
def _Y(u,mx):_,Ax,Ex,Wx=cN(u,mx,18);_,Ay,Ey,Wy=cN(u,[(mx[i]+_a[i])&M for i in R(16)],18); return(Ax,Ex,Ay,Ey,Wx,Wy)
def _N(F,_K,sd):
 ca,ce,_5=CR[F];_J=random.Random(sd);rb=_J.randbytes;up=struct.unpack;l0,h0,l1,h1=_Q,_P,_T,_R;ld=(24576,6144,6144,128,256)
 for _ in R(3):
  ps=[_K];ok=1
  for ix,o in enumerate(R(18,23)):
   _H=ce[o+1];Y,_f,Z=_H;ee=(Y==0 and Z==0);pl=[];dr=ld[ix];fm=f"<{dr}I";nb=4*dr;lm=48 if ix==0 else 24
   for p in ps:
    rk,G,T,W,H,da=rt(p,o)
    if W!=0:continue
    em=_e(ce[o],H);am=_e(ca[o],da)
    if em is None or am is None:continue
    tm,tv=em;Q,_k=am;_F=(~tm)&M;B,I,C,J,_,_=p;_d=(C[o-3]+J[o-3]-B[o-3]-I[o-3])&M;_D,_g,_E,_h=I[o-1],I[o-2],J[o-1],J[o-2];_L,_M=_D^_g,_E^_h;_l,_m,_r,_s,_o,_t=B[o-1],B[o-2],C[o-1],C[o-2],B[o-3],C[o-3];_p,_u,_q,_v=_l&_m,_r&_s,_l|_m,_r|_s;_C=(H==0 and _D==_E and _g==_h)
    if _C and _e(_H,_d)is None:continue
    rv=up(fm,rb(nb))
    if _C:
     O,_A=B[17],I[17]
     for v in rv:
      s=(v&_F)|tv;q=(s+G)&M
      if Q and(q&Q)!=_k:continue
      ya=(s+T)&M
      if(_d-_t+(l0[ya&0xffff]^h0[ya>>16])+(_u|(ya&_v))+_o-(l0[q&0xffff]^h0[q>>16])-(_p|(q&_q)))&M:continue
      if o==18 and _5 and((((O^q)>>16)&1)|(((O^q)>>24)&1)|(((O^q)>>26)&1)|(((O^q)>>30)&1)|((((q>>10)^(O>>21))&1))|((((q>>7)^(q>>19))&1)^1)|((((q>>9)^(q>>18))&1)^1)|(((_A^s)>>5)&1)|(((_A^s)>>19)&1)):continue
      pl.append(sp(p,s,rk,G,T,W,H))
      if len(pl)>=lm:break
    else:
     for v in rv:
      s=(v&_F)|tv
      if Q:
       q=(s+G)&M
       if(q&Q)!=_k:continue
      ye=(s+H)&M;S=(_d+(l1[ye&0xffff]^h1[ye>>16])+(_h^(ye&_M))-(l1[s&0xffff]^h1[s>>16])-(_g^(s&_L)))&M
      if ee:
       if S:continue
      else:
       cc=(S^Z)&M
       if cc&1:continue
       cn=cc>>1;_z=S^cc;_x=_z&0x7fffffff
       if((~_z&0x7fffffff)&(S^cn))or(Y&_x&(_f^(_x&cn))):continue
      if not Q:q=(s+G)&M
      ya=(ye+T)&M
      if(S-_t+(l0[ya&0xffff]^h0[ya>>16])+(_u|(ya&_v))+_o-(l0[q&0xffff]^h0[q>>16])-(_p|(q&_q)))&M:continue
      pl.append(sp(p,s,rk,G,T,W,H))
      if len(pl)>=lm:break
    if len(pl)>=lm:break
   if not pl:ok=0;break
   ps=[pl[_J.randrange(len(pl))]for _ in R(48)]
  if ok:
   sf=0
   for _,_,_,_,N,_ in ps[:8]:
    m=list(N[:16])
    for k,o in enumerate(R(18,23),3):m[k]=_7((N[o]-s1(N[o-2])-N[o-7]-m[k-1])&M)
    D=m+[0]*7
    for i in R(16,23):
     D[i]=(s1(D[i-2])+D[i-7]+X(D[i-15])+D[i-16])&M
     if D[i]!=N[i]:sf+=1
   return 1,sf
 return 0,0
def _O():
 _6=json.loads(sys.stdin.read());__=sum(any(_w(CR[i][0][r],CR[j][0][r])or _w(CR[i][1][r],CR[j][1][r])for r in R(18,24))for i in R(16)for j in R(i+1,16));wf=wc=0
 for ix in R(8):
  v=struct.unpack_from(">BB8I16I",_W,ix*98);F,u,mx=v[1],list(v[2:10]),list(v[10:26]);my=[(mx[i]+_a[i])&M for i in R(16)];_0,Ax,Ex,Wx=cN(u,mx,39);_1,Ay,Ey,_=cN(u,my,39);_2,_,_,_=cN(u,mx,64);_3,_,_,_=cN(u,my,64)
  if _0!=_1 or _2==_3 or mx==my or Wx[16]!=_b or Wx[17]!=_c or not all(_y(CR[F][0][r],Ax[r],Ay[r])and _y(CR[F][1][r],Ex[r],Ey[r])for r in R(18,24)):wf+=1
  else:wc+=1
 lc=[]
 for m in R(7):vs=struct.unpack_from(">64d",_S,m*512);mn=sum(vs)/64.0;lc.append(math.log2(mn-3.190389*math.sqrt(sum((x-mn)**2 for x in vs)/63.0)/8.0))
 m1,m2=min(lc[:4]),min(lc[4:]);_G=int(m1>-74.4300 and m2>-75.3550 and abs(m1-(-74.425977))<1e-4 and abs(m2-(-75.353704))<1e-4);CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,_b,_c);WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291))
 def _4(sd,tr):
  r7=struct.unpack(">7I",hashlib.shake_256(sd+b"r39-v51-smc-cv").digest(28));w8=r7[0]
  while((X((w8+0x40000000)&M)-X(w8))&M)!=0x087ff000:w8=(w8+0x9e3779b9)&M
  m=[0,0,r7[6],*r7[1:6],w8,*WT[tr],*CO[8:12]];m[1]=(_c-s1(m[15])-m[10]-X(m[2]))&M;m[0]=(_b-s1(m[14])-m[9]-X(m[1]))&M;e=[0]*12+list(CO[4:8]);a=[0]*8+list(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  u=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]); return u,_Y(list(u),m)
 ao=int(__==120 and wc==8 and wf==0 and _G==1);sc=(0,2,6,1,0,2,6,1);sn=set();_i=[]
 for it in _6["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"]);u,bs=_4(sd,ti&1);sn.add(u)
  if ti<8:ok,sf=_N(sc[ti],bs,sd);_I={"disj_120":__,"wit8_ok":wc,"wit8_fail":wf,"lcb7_ok":_G,"smc_stage_ok":ok,"sched_fail":sf,"min_t1_lcb":round(m1,4),"min_t2_lcb":round(m2,4),"distinct_live_cvs":1}if ti==0 else {"ok":ao,"smc":ok,"sf":sf}
  else:
   F=ti&15;st=int.from_bytes(sd[:8],"big")|1;ca,ce,_=CR[F];Y,_f,Z=ce[18];_U,_V,_X=ca[18];ne=~Y&M;rk,G,T,W,H,da=rt(bs,18);h=0
   for _ in R(256):
    st=(st+0x9e3779b97f4a7c15)&M6;z=((st^(st>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;s=(((z^(z>>31))&M)&ne)|_f;q=(s+G)&M
    if(s^((s+H)&M))==Z and(q&_U)==_V and(q^((q+da)&M))==_X:h+=1
   _I={"ok":ao,"r18":h}
  _i.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_I})
 _i[0]["observations"]["distinct_live_cvs"]=len(sn);sys.stdout.write(json.dumps({"schema_version":1,"trials":_i},separators=(",",":")))
if __name__=="__main__":_O()
