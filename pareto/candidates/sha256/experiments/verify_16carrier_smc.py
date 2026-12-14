"""16-carrier (120/120 disjoint) SFS witness replay, 7x64 LCB audit & live exact-schedule SMC probe."""
import base64,hashlib,json,lzma,math,random,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1LfF<6Qs%fFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!jGY?j$OmfP*oM#o}nPGgB~o2)jaU4N0AoFwQ_Ub_9?zF=s^RDymKUnET4ibHt%2R@`xqW81XR7M}k6iTOhtTG-07X!RY5BoZ|EX33@Q{T?a8R#fv0od#OQ|E5eU7Zy>fk)!%jyW(i?>{DURJbx9c2KEp6lEc92+<b3M4&RZ1u8Yfpi;|L9*KMflRHQ)b333+|$_a!H(4_go1$Dl1weD>{kC=|h&^ennjRaql=9(5>!8cq-v_C!=_vbgr;l+G?CS_~V@q>$W#|3_^Wc{g%EW3wZ#j-~o(*Vuf4>hRCjQXTVT$&^z**lGIrXM^<J>qWvO8|Tz$xhktx(e3t4+sn=BSBG5>u_ry@`5U12~w_n_1ourT}vs6^P~X?Bi~w#fMAKo>m~+f$u0fZninf1ay&_bG)7Fcg7P<e1<@OR4dm@vJE+QR$)`#VT^r@8+N|<Gn&@lvs2X@6w^+zQpccp<8}37Sm4<6+d3;X_M8YOD%sDHn;Xx9})1u+q0v#d8M0I~n6o`|L(k?BpAb6RZ`>T|wh2^yGO&r2c6Dk1i_kQ)t-VK&fu|tR8=3AV+u65nj<J{E0rd`^h+nHiHE)s7t7@mf^QX0o!``>>c+^=gpOY8G?5=Cw?|4DNJp(Lv-B$X5U3$1heqNe(x=<m|+^jf@1+DWT807hKndVodpM&DqlxU=-~DB5iSuk-+CY|#i~k@skn$Ft|&Q3YU4`QcHTHhN~mkR2<*9}nsqXA>TLH2UZi^{oPOH$j>rKK-`9(8)2%0aWjY>0P<aEu7~1J>q+@69fmMB?n}+;CYq<nCXEo?Dex^(6Y;HqT7=Vqx(ja{asavK!Zp4W^<t3Rj4H}7=7Lh`drb~9DZIlOZu&z&A{zpJ<NU4a6X-&HX<7E?uf&6mB32qWVL<yR9F<=gwINgBTt^bTixk2gC}8@DRw=ajzGlStt7gjXGB8$gK;X_O`u!9n%<cj6%9vO@`w!n#D=82@_!O=CY4YO>ZCR3<$Fafo?TCnrhz`eM@L$W!e9T2gPc^pe2;<njeX3=Bjdpkzld!fW_L7@)S!(hbP>boYNuaHVkzi%M1GLrwLZNt<cws0;P6qSqf_6dqqCFy7sTbJxqC}iHogl2PX;5XLvR(T2kMv=)J_co73a6^59m%2py7g!w5x)nHz1juZy5z7>Z#2`#l>Pwk%}M}VH;wMNWIyL@J^NQT~(8Cu!v`bTSfL^VT#Lj*A0`S#FpgsNzdIH`x5f?D{Ell)4sO~VcC~OQA&6nKF-z25*1~d-biY2rbe>3;ONX!w)8Zb5Z@0Gf_Q})I|6oc*N-e9^!Kb=A%CxNSePXt?uJXNGL@}^j6|r6nh6n-A5p)rSVxaqg;R>H+2u>*{^SbTpL}KZMprYt*|_lWy~`(GtgTwnR{|{P;)Mz;xNZ~MS0I5`$uomXR@dE<1ocTk+$LMQ5uzQRTBoVyBOTkTq}X$uuqNHZ8kwxdMW=AW>&FOBb6cqNe0;<%qT<B?6Sw0Rs-)Oj?3wIoh(tHoS5278sU{qzeADiG<pE>0=`T+i&3La-v2OG;0P1@i0G`qkaHzNQ0*BQ~dQWU>6j>L2L+X47{Yfcj7PSz=Fn>!%gB@qaPBrpR{!Wj+XVQHvquB^Apw6Ru+%BmtIDk!ZRwN{W3Lbt`#7R8g1{&_y|LzP+N^0a(jW}=}jjK$UdqY>8+}R5h5;ruXkfTUV7WxeEugR9YB3^5x4~-J95^C5wp|+?rYLH$>d0W0<rJ|6jW1i2Bpu-*+L<?S{-&N;g;gpbdk8HKn({gqHMw*D0*uNTw)j%#d1g)2U5_3B#f^@CK61b-lXGCf%%ZVn-*P<tvDNoqZul7%qs$@K;rFxtkxw>wE1mn(61J|&!avd()|4gI=$B6YI0AX?IJgspnp5X6LPG@Wu|2FCYPokmiykbKNF&4Nt+O_(4FehXSStnGn7?nZUvnZ6N;4<WFhxSo$%__wNwZGCYWwTPx#=sA0yKGqOp01d}t#=25p_?5}3}vej0fvI5(kSI=RIKg`D>f&&1ea?<u8T2KMwiSmY8VI{a<4H6r~RHXHI^JdxsgclvnVv=N_S66xH6|`FtERblOLQ^u2gn>-bPSBn12ing{{;63ZA|OvbQs_8~9nR-C?1ji0G+W*LvH`x`J<u=>5Uaq+}ArkqJQYLncsTFHY9GQ$2B2LFl>D>lBZwc4Qw1gn@LMXDpFPg8`j99NMVo+D4?Q!<Z71Gy#?-t{S8GCn%a{2V!>L2tpT5IpYTf*d5I!G!Kf82=n3h1}&G!f&JaqWyZnDz6=j8*9<qSmWx@ARc@vGWSz)_hNerzBC8RjZ*?;%T=6-!<k}-PAix2B*;ads21)M|TCqZ0X7457mOt0PXpCqEv*l4CzIbzAcy0{(KC+?+M4wOR3A+D<geOGRATaYT!&gu9+=*Q-81uNlk*OeYCMviPWmsxDFw-~I!}wO60H_iwLTLiV4d3I4B^n*I4;W-b$7*M~s{kq!&7g7;6dIR&8|kHIW3K1)GwV$!TsK@830y}?drJ)8QxB>2R{W42)L7<XiRc|1#BrEBV;#|*H~SDl0Uy+Q=Oq$r-N?X)w09Uq>XRY_EdBOgAW<9_=nPj)jccr~l)#x7B3FyHGLR-K6#(19WH7QKvUA-{xf!b&m*;aFX#pX~b*h1hn^<>z$~;}BEaSm=(*)s8ZuS?Bqn)<1m~`P3_S70=6~jI`EJ(b6-jIQwzQHGrr=axo&6RDu{YS6s7iXl(#b^A?P?j;BwlKGOWlg8v{6;hhkm9qNYU%!kfss!GovP;4EQk{SCYPFd>dL6n^EK@-sJ6vxzlT}06U}~fz_dpzUXS5W2*o#_0Q1C&eB>l&9mJF5l~t;i{4JeqNeCLDw?mMN<fqKec>yz%3)-5Ae`EQ;czvlJ$qg-Kju^aXH{Y=HvktP8IFaranh{{7l7~qEN{U;)1Q2Wypx+Aq_i-8PD^Cm0C|}e(bzrhsP~&eih52HD2Vdz}0N=wASvGnktJ6HoOe}YO9|+O@y7vn8W(lkQ0Q-a9Rv0AP5}ndt-tr4znclQ(|IsTN*w@#u#%zHKlFSN6{|#xh{H^E#uEMa26jRu;0tBPSRRplYS;lHEluqlbFbj=voiF-W2#x+)anEXhCaxVe^4O9>>8ZR>YMzO+N8^qLjab=yxMdi<e)z2e^FZ^!tP@^_OX8hYp`j&I#*7<ITB^808B)mSVdaBWdSYrF#laDZA$bBFHp}*4m~t=#-fsD_J(ErL9L5zEV>(d<Y7g&X@{Y9L&B_LiWUKluUc!&aKj@0<J}+drpx6Uek(AQ{)a<8^)D}BZLG!n(bh?FH9`O~HRRy1iK;443>0&YZi?H&RIOLO+=hhYt%y+k?p_Jo2#e~>#i?e)PI$TsH3Z70EuO0m*OVXD_w}%|OsQtT7yTB$PQ&>zZqnnLsC|=^zm2>A@C{O7zjjhy;T%*5MpnS4t038Vl<SCm03lpe^_VNsKrn`P&HGVTaFha$wLNd3ix}k{}SNe+K32&Z|F4w>ks$oz*T@bPAz<dj_Ef^p*K)2hMZ2tmxb@|==9-PcDK*<xgqD)4Jw9QWzfa?=<IimESrC^5z6|&Qv0b*icd3zqb|1~fB5Jw~KPRkYvS-YNgf}hGI7_(@7Y=z-F)J2G+8hfd+^efYrnZ+3fnO?@Tq`~eO8=?ZFF9l1PzC}Zm=6gnPhFU>>wh#wd0$BqSG-z^Cr$&n07HZoO*Ok=X>|@4Hj^cwmKCe40r3H4e??G}fZrL3CH14Zy0yx4`S$4wmySooZV2C^V#gsf)l(X)ZOF!&37@D&;eJlt1@jo|fNQ@pa@kM@s$?XRZpcbB?)e?eFSgvuoYQKbaby4{O=K~}C5#95^7dG?(Kp=HU+#^s?hY2NCS}N^5@pomJDGiO`@p+W<u{N`VXOr?S1dgi5!R~sOXh=bBK@Z&|W@dAN|2%Co-@>HQV^MRd`Mh)Dun4N|zI3G$P89xr#M0oI@w@;4zmH0KHD8bi00I9UkRkv82w!M9vBYQl0ssI200dcD'))
_W=_B[:784];_S=_B[784:]
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);G16,G17=0xbca1c321,0x71e9ba98
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S0L=[S0(i)for i in R(65536)];S0H=[S0(i<<16)for i in R(65536)];S1L=[S1(i)for i in R(65536)];S1H=[S1(i<<16)for i in R(65536)]
def cN(cv,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in R(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))],A,E,w
def bs0():
 cl=[s0(1<<j)for j in R(32)];ag=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in R(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in R(32)if(ag[i]>>(32+j))&1)for j in R(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def pc(*p):
 fm=fv=xv=0
 for b,c in p:
  k=1<<b;fm|=k
  if c in"1u":fv|=k
  if c in"un":xv|=k
 return fm,fv,xv
chd=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1])
cdj=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]))
A=(pc((30,"u")),pc((31,"u"),(30,"n")),pc((31,"n"),(30,"n")))
E8=(pc((31,"0"),(23,"0"),(17,"1"),(16,"0"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")),pc((31,"0"),(23,"0"),(17,"1"),(16,"1"),(15,"0"),(12,"0"),(11,"0"),(10,"0"),(8,"0"),(0,"0")))
E9=pc((19,"u"),(5,"n"));EQ=(0,0,0)
E0=(pc((25,"u"),(24,"u"),(16,"u")),pc((26,"u"),(25,"n"),(24,"u"),(16,"u")),pc((25,"u"),(24,"u"),(17,"u"),(16,"n")),pc((26,"u"),(25,"n"),(24,"u"),(17,"u"),(16,"n")))
E2=(A[0],A[2],A[1]);E3=(pc((30,"0")),EQ)
CS=((0,0,0,0,0,1),(1,0,0,0,0,0),(0,0,0,1,0,1),(0,0,0,2,1,1),(0,0,1,0,0,1),(2,0,0,0,0,0),(0,1,2,0,0,1),(0,0,1,1,0,1),(0,0,1,2,1,1),(1,0,0,1,0,0),(1,0,0,2,1,0),(1,0,1,0,0,0),(0,1,2,1,0,1),(0,1,2,2,1,1),(1,1,2,0,0,0),(0,1,3,0,0,1))
CR=[({18:A[a],19:EQ,20:EQ,21:EQ,22:EQ,23:EQ},{18:E8[b],19:E9,20:E0[c],21:EQ,22:E2[d],23:E3[e]},r)for a,b,c,d,e,r in CS]
def eam(cl,d):
 fm,fv,xv=cl;c=(d^xv)&M
 if c&1:return None
 cn=c>>1
 if(((~(d^c))&0x7fffffff)&(d^cn))!=0:return None
 sm=(d^c)&0x7fffffff;sv=sm&cn
 if(fm&sm&(fv^sv))!=0:return None
 return(fm|sm,(fv&fm)|sv)
def rt(stx,r):
 ax,ex,ay,ey,wx,wy=stx
 dw=(s1(wy[r-2])-s1(wx[r-2])+wy[r-7]-wx[r-7]+s0(wy[r-15])-s0(wx[r-15])+D16[r-16])&M
 rx=(ax[r-4]+ex[r-4]+S1(ex[r-1])+ch(ex[r-1],ex[r-2],ex[r-3]))&M;ry=(ay[r-4]+ey[r-4]+S1(ey[r-1])+ch(ey[r-1],ey[r-2],ey[r-3]))&M
 cx=(-ax[r-4]+S0(ax[r-1])+mj(ax[r-1],ax[r-2],ax[r-3]))&M;cy=(-ay[r-4]+S0(ay[r-1])+mj(ay[r-1],ay[r-2],ay[r-3]))&M
 de=(ry-rx+dw)&M;return(rx+K[r])&M,cx,cy,dw,de,(de+cy-cx)&M
def sp(stx,xe,rk,cx,cy,dw,de):ax,ex,ay,ey,wx,wy=stx;ye=(xe+de)&M;w0=(xe-rk)&M;return(ax+[(xe+cx)&M],ex+[xe],ay+[(ye+cy)&M],ey+[ye],wx+[w0],wy+[(w0+dw)&M])
def bbs(cv,mx):_,Ax,Ex,Wx=cN(cv,mx,18);_,Ay,Ey,Wy=cN(cv,[(mx[i]+D16[i])&M for i in R(16)],18);return(Ax,Ex,Ay,Ey,Wx,Wy)
def lsmc(cid,base,sd):
 ca,ce,rel=CR[cid];rng=random.Random(sd);rb=rng.randbytes;up=struct.unpack;l0,h0,l1,h1=S0L,S0H,S1L,S1H;ld=(24576,6144,6144,128,256)
 for _ in R(3):
  ps=[base];ok=1
  for ix,rw in enumerate(R(18,23)):
   nce=ce[rw+1];efm,efv,exv=nce;ee=(efm==0 and exv==0);pl=[];dr=ld[ix];fm=f"<{dr}I";nb=4*dr;lm=48 if ix==0 else 24
   for p in ps:
    rk,cx,cy,dw,de,da=rt(p,rw)
    if dw!=0:continue
    em=eam(ce[rw],de);am=eam(ca[rw],da)
    if em is None or am is None:continue
    tm,tv=em;atm,atv=am;itm=(~tm)&M;ax,ex,ay,ey,_,_=p;bdn=(ay[rw-3]+ey[rw-3]-ax[rw-3]-ex[rw-3])&M
    ex1,ex2,ey1,ey2=ex[rw-1],ex[rw-2],ey[rw-1],ey[rw-2];ex12,ey12=ex1^ex2,ey1^ey2
    ax1,ax2,ay1,ay2,ax3,ay3=ax[rw-1],ax[rw-2],ay[rw-1],ay[rw-2],ax[rw-3],ay[rw-3];axn,ayn,axo,ayo=ax1&ax2,ay1&ay2,ax1|ax2,ay1|ay2
    eqe=(de==0 and ex1==ey1 and ex2==ey2)
    if eqe and eam(nce,bdn)is None:continue
    rv=up(fm,rb(nb))
    if eqe:
     a17,e17=ax[17],ex[17]
     for v in rv:
      xe=(v&itm)|tv;xa=(xe+cx)&M
      if atm and(xa&atm)!=atv:continue
      ya=(xe+cy)&M
      if(bdn-ay3+(l0[ya&0xffff]^h0[ya>>16])+(ayn|(ya&ayo))+ax3-(l0[xa&0xffff]^h0[xa>>16])-(axn|(xa&axo)))&M:continue
      if rw==18 and rel and((((a17^xa)>>16)&1)|(((a17^xa)>>24)&1)|(((a17^xa)>>26)&1)|(((a17^xa)>>30)&1)|((((xa>>10)^(a17>>21))&1))|((((xa>>7)^(xa>>19))&1)^1)|((((xa>>9)^(xa>>18))&1)^1)|(((e17^xe)>>5)&1)|(((e17^xe)>>19)&1)):continue
      pl.append(sp(p,xe,rk,cx,cy,dw,de))
      if len(pl)>=lm:break
    else:
     for v in rv:
      xe=(v&itm)|tv
      if atm:
       xa=(xe+cx)&M
       if(xa&atm)!=atv:continue
      ye=(xe+de)&M;nde=(bdn+(l1[ye&0xffff]^h1[ye>>16])+(ey2^(ye&ey12))-(l1[xe&0xffff]^h1[xe>>16])-(ex2^(xe&ex12)))&M
      if ee:
       if nde:continue
      else:
       cc=(nde^exv)&M
       if cc&1:continue
       cn=cc>>1;dce=nde^cc;cfm=dce&0x7fffffff
       if((~dce&0x7fffffff)&(nde^cn))or(efm&cfm&(efv^(cfm&cn))):continue
      if not atm:xa=(xe+cx)&M
      ya=(ye+cy)&M
      if(nde-ay3+(l0[ya&0xffff]^h0[ya>>16])+(ayn|(ya&ayo))+ax3-(l0[xa&0xffff]^h0[xa>>16])-(axn|(xa&axo)))&M:continue
      pl.append(sp(p,xe,rk,cx,cy,dw,de))
      if len(pl)>=lm:break
    if len(pl)>=lm:break
   if not pl:ok=0;break
   ps=[pl[rng.randrange(len(pl))]for _ in R(48)]
  if ok:
   sf=0
   for _,_,_,_,wx,_ in ps[:8]:
    m=list(wx[:16])
    for k,rw in enumerate(R(18,23),3):m[k]=s0i((wx[rw]-s1(wx[rw-2])-wx[rw-7]-m[k-1])&M)
    chk=m+[0]*7
    for i in R(16,23):
     chk[i]=(s1(chk[i-2])+chk[i-7]+s0(chk[i-15])+chk[i-16])&M
     if chk[i]!=wx[i]:sf+=1
   return 1,sf
 return 0,0
def main():
 req=json.loads(sys.stdin.read())
 d120=sum(any(cdj(CR[i][0][r],CR[j][0][r])or cdj(CR[i][1][r],CR[j][1][r])for r in R(18,24))for i in R(16)for j in R(i+1,16))
 wf=wc=0
 for ix in R(8):
  v=struct.unpack_from(">BB8I16I",_W,ix*98);cid,cv,mx=v[1],list(v[2:10]),list(v[10:26]);my=[(mx[i]+D16[i])&M for i in R(16)]
  d3x,Ax,Ex,Wx=cN(cv,mx,39);d3y,Ay,Ey,_=cN(cv,my,39);d6x,_,_,_=cN(cv,mx,64);d6y,_,_,_=cN(cv,my,64)
  if d3x!=d3y or d6x==d6y or mx==my or Wx[16]!=G16 or Wx[17]!=G17 or not all(chd(CR[cid][0][r],Ax[r],Ay[r])and chd(CR[cid][1][r],Ex[r],Ey[r])for r in R(18,24)):wf+=1
  else:wc+=1
 lc=[]
 for m in R(7):vs=struct.unpack_from(">64d",_S,m*512);mn=sum(vs)/64.0;lc.append(math.log2(mn-3.190389*math.sqrt(sum((x-mn)**2 for x in vs)/63.0)/8.0))
 m1,m2=min(lc[:4]),min(lc[4:]);lok=int(m1>-74.4300 and m2>-75.3550 and abs(m1-(-74.425977))<1e-4 and abs(m2-(-75.353704))<1e-4)
 CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,G16,G17)
 WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291))
 def fcv(sd,tr):
  r7=struct.unpack(">7I",hashlib.shake_256(sd+b"r39-v51-smc-cv").digest(28));w8=r7[0]
  while((s0((w8+0x40000000)&M)-s0(w8))&M)!=0x087ff000:w8=(w8+0x9e3779b9)&M
  m=[0,0,r7[6],*r7[1:6],w8,*WT[tr],*CO[8:12]]
  m[1]=(G17-s1(m[15])-m[10]-s0(m[2]))&M;m[0]=(G16-s1(m[14])-m[9]-s0(m[1]))&M
  e=[0]*12+list(CO[4:8]);a=[0]*8+list(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  cv=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);return cv,bbs(list(cv),m)
 ao=int(d120==120 and wc==8 and wf==0 and lok==1);sc=(0,2,6,1,0,2,6,1);sn=set();out=[]
 for it in req["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"]);cv,bs=fcv(sd,ti&1);sn.add(cv)
  if ti<8:
   ok,sf=lsmc(sc[ti],bs,sd)
   obs={"disj_120":d120,"wit8_ok":wc,"wit8_fail":wf,"lcb7_ok":lok,"smc_stage_ok":ok,"sched_fail":sf,"min_t1_lcb":round(m1,4),"min_t2_lcb":round(m2,4),"distinct_live_cvs":1}if ti==0 else{"ok":ao,"smc":ok,"sf":sf}
  else:
   cid=ti&15;st=int.from_bytes(sd[:8],"big")|1;ca,ce,_=CR[cid];efm,efv,exv=ce[18];afm,afv,axv=ca[18];ne=~efm&M;rk,cx,cy,dw,de,da=rt(bs,18);h=0
   for _ in R(256):
    st=(st+0x9e3779b97f4a7c15)&M6;z=((st^(st>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6
    xe=(((z^(z>>31))&M)&ne)|efv;xa=(xe+cx)&M
    if(xe^((xe+de)&M))==exv and(xa&afm)==afv and(xa^((xa+da)&M))==axv:h+=1
   obs={"ok":ao,"r18":h}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 out[0]["observations"]["distinct_live_cvs"]=len(sn)
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
