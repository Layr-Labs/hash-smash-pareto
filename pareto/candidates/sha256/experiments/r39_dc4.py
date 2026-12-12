B=range;W=enumerate;y=zip;T=tuple;S=len;al=int;P=128;g=255;H=256;X=500;Y=512;I=1024;N=2048;v=4096;bo=8192;u=16384;ag=32768;a0=1023;aj=18272;A=0xFFFFFFFF;s=0x7FFFFFFF;a2=0x3FFFFFFF;ay=33554431;l=524287;x=131071;m=65535;b8=16383;o=4095;d=2047;e=(1<<64)-1;c5=(1<<P)-1;a8=(1<<H)-1;bv=list;a3=1<<30;bp=0xFCFF0000;cc=0x807D6401;az=0x7FFC0E07;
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
 for c in s:a=a*91+c-35-(c>92)
 s=a.to_bytes(3298,'big');P=[1024]*2700;o=[];R=A;C=al.from_bytes(s[7:11],'big');k=11;a=r=u=v=w=0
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
 def l(i,p):
  if b(i):return 16+t(i+34,8)if b(i+1)else 8+t(i+18+p*8,3)
  return t(i+2+p*8,3)
 while S(o)<19188:
  p=S(o)&1
  if b(a<<4|p)<1:
   x=1;e=256;m=o[-r-1]<<1 if a>6 else 0
   while x<256:f=m&e;m<<=1;d=b(1847+x+(e+f if a>6 else 0));x=x*2+d;e&=f if d else~f
   o+=[x&255];a=(0,a-3,a-6)[(a>3)+(a>9)];continue
  if b(192+a):
   if b(204+a):
    if b(216+a):
     if b(228+a):d=w;w=v
     else:d=v
     v=u
    else:d=u
    u=r;r=d
   elif b(240+(a<<4)+p)<1:a=9+2*(a>6);o+=[o[-r-1]];continue
   q=l(1333,p);a=8+3*(a>6)
  else:
   w=v;v=u;u=r;q=l(819,p);a=7+3*(a>6);d=t(432+(q,3)[q>3]*64,6)
   if d<4:r=d
   else:
    g=(d>>1)-1;r=(2|d&1)<<g
    if d<14:
     r+=t(687+r-d,g,1)
    else:
     for j in B(g-5,-1,-1):
      if R<1<<24:R<<=8;C=C<<8|s[k];k+=1
      R>>=1
      if C>=R:C-=R;r+=1<<j+4
     r+=t(803,4,1)
  for _ in B(q+2):o+=[o[-r-1]]
 return bytes(o)
ab=_Y(b"%?N}{`{+*)<thc%Ei46Q7<3]dT&PEksXsYE`6t;t=`j4tG7Df^]7JFZod+6RW*YBM}UxcaKV?I]zhu#~DQQS.W#atjNrK8<_SV&gJ0dbldmOt]d-c?UA#=O9zw-V*1k(>*;j*rF:&;&#bH`zg^Q(Dw&i9;1X@5S[EF#.~9Nz>)#VytNSMo1DiIBEUpm?zv=^h3=,z^P#M)a+4<s4%g63p`lSG[tkharfHYF@Hto=tIB_-bz#UN~P2JPP)9^b4zvA83f~QHcg2vK[yII.r,)8zckzOE61;1<pfJ5[xC,ef#gd*au~6}d=fqpXQQT5:7ium':)5(82QCjsT_Wn>v(.#T^f}lMATJ8|5,=XG8fZu;OJCGM7Mt@wFn7oA9e@IuOMW~JIUuK_fEa~`oDXja22_|kf5'u,G}~tZ+hG<?MM-f>'kZ4ci8_YW4dra*rFjJ1[W9bWl1O9c%rMDA2|2B7^-h>1kthO]F(bR)%s[q]iGG0IX,u{@Txifo3h.lW0ft3=lqXm&?DGz(-[b$%B2:,E%*>S_)lD=?5NeLSF>c%U%U-M:$Fp|2'26n>~Hnm,gmUaBEUr_xcg5?Kv,{Hy?<^h]1EFvAy&Fp#XYv|a>Mu(lVDfc8&gi-#%dJ-t>,=UgKT|h>9{N`;B/@2Y7L|BUy)8XKKbHq(-q9&[D|JFtq81pevR^shGXH*iXrC/@ecD|ofU~^P`S1o1DCS0w<]^n&EE&<PdFv_go78)n9P%oOGQt[kWBk}XO16FPVG+ZLBA4TI4.5od].Af)VUp8//;r]cod'f7Z>+X26{#44bw}u&H3p;#snd<*:T08i?d=-VI?q}#R(ao$?noPi^2>'9EvHL#'Y{?*6)/;dRjrz''Op5nkI'?o;k_X'uy$dK%YS.LhDh5:iJJHavgMSb{^Tm+SS;5Oeh*b/DlI(-}uB6yu#BW.?%CVr?j|(nHBVn]?msr2_)_R3k,2JI+$I(?/^k9x{s4j~3v-{H0ZtOdH[Y@OxhW`c8V|f_VetR?;7P)V2&KFaD9u/)SQjyG9R=;u_sOVTu]zN6Tp6gtn;)hX)D6D9fd2Za1>ea}0XGckZA'2WfC_ksBW7G|e~Lk:MrHkE#^m0C0MebtXUw1>FTNJ-0q+g(6`t4uNn|o<?huIN0rilAv@*Uc};Za26vLpPMAkD,}1CGZW>uCV'1H<'/pdws%Yyw.la7@{1L~ce_F]Lq]x/3POSpgB8/0G%-T#:R]#L.m_C#IBza((^Yy%YxpYV}uf=WrSVl`Z*jyWhKN{5|~p]e'l<V|xGo;>`%/1PY['xo0d/df_&DB<A<,90s2Z?b=8cNK?4$}HQ)w06,z>_]9aW|A9U_Vhm5uILF7F|Z[.583R/_CjMham5G91.d)rr3*43?;2CJ#B14?H/l>x0d=2oimRu@9Clj1j_G9eV|)5OwoJG|/JJE*vKtwdv>|@I;g'qk%/m(cg[rh+xW0D']L%NQH[u}FL@2{eM1JkI;OTX@zm49jvxEMBhrN{tlTfhupZMj&1buh*ig6xet&=9VlRa#]%=tQT.9yoRC,Tu9K^d^F1$fQB(&6>J`@medBD9=fB@(vC[=3$V=iiK(_95v1(oxk%R~`lg2jh6LNxpbO1jpK<lvSg;?B3O5Ms.qz}?Fi3Ek)1H#DYG5ZkEh/@;?jZ]zco#/Kj?pMG{Onjc=E,N%%l8c/.iOA>m9]]Q`+$}egMwTz_+%Q}A;ehu#vvj58;bgOqc//p=KOIv-DXESl]Xh:X*]E&9}ANGaqiu6XO|'Aqv&seoI%lSYt:])l%cCH>VH7$H%(h0X](Y&I(~woKo-8}o0{0eCF8soa%EXJ=8=rwXi1Hh`)Dv]r?~*8h33gyUx<ACvgbvkP]RX.I6&TkB.kJ[WN~[SaLKSHM~7u4pGT?,J}WixI'fN-0iovSZ~Y@a9S{Y`Bo>,JicYYn[x}IE}Rbzkb*&CM=mZs[/|bys>Sr`a6}apKd.`d3ez/B5he_2k<y~Nlr<jp(H(#x*]Ar[XCG{[TIuC)iM>.p%M3~@Cc|(p:].EX#GLOL_*ws`jR(6g0-~Hm(]$c89,/v*T(TG?L;;X.>{v;ty3|>~gOhYQEXe=p|t^:R+n5unXAvj*N'(6uta~Hp<t3$9#+r}XA'-h$*xYb[DgZn[*deHpHkypSZe`+_=vtlKw-c=8iv#,3m~Y.>L*H&I@|h,afG*x}@oe}@5=>i-|1EC4f9vIV|*W=:HytR@bXi|<-wT0lSWPJShQdf(V~T4wHy&9WAPv[,u`S0HUH}8WjIIhmoXTUi}9j1imKaz=^xgNC?FaixPHDo]T/An|7Cn}U>4&@O9][wv.Y5W3]9u$jbP}P8ik$~>l~>b+Kn.aLvbh-Xrgt-:&)}Oc<:59T-?d^JU7Fy)N7W*c;auk]OlcO^?/gr_bJ%Yp2.Q*clE1fo&$d/eHvGIo5`WnIk3[o]/UI9#P`D(mFVAE-}'@@DOpnf*$)bcQw51w6SG%jTII~G-pv1@$O&2x$]8$R|I0P*)AWtfuS[wyTEr2Yc+>6jM?|:xRJmLWJ&TtS?WX-1^~SSPI6&N;4Tc;^uE<~$lWv#R|esCdL`^nt`B}n:0UHxcObp5?YCFg.VZR[GVXL7|85Qgo'^ain*7r~je2IjPNv35S`xFwr_/u/qJ|No(`~}hg2unTW=NK|C1Y|g[>zucD#j5d[5pfs@6shyTD&x{0c^BkB>Uf0,u_UVR4Y(%[(X{In1`ZT^ykY_m:,hklS3{[1SLhH=(##~VKi?jt/8jre{Pai+[&`dY*(kg7n8Q+m/~pdiT:^.H-]*vDdl*N*>5xBt|:k?I@qQjgc%H5U4s~AE(Jx(VWryVr}s1nlncjdb]#*&*w.:DmUG)Po,.,~G/f&I5EAiJI9kjrmLC?VOoHM%cq.5Y1Y1`*|-Kl%s]r#)e*]7Vq_^F.$Yy|@KuA+0ZWJY[<w75;9}$nzym>=a-Y;K]pO|/4}}:1E]U[/NOU7m`W;]oSix~_;h{.*lx=5uN}7fO(o/z@g;CPH5crwc$eC&nXCv()D0dSbhION]{4tx94$[:cZW|n.9zls_yc4uO9/vZEf3DvD}djQ(WOE'QeHf%&H9A_tzu,S}fax>102C:b,U`gU0xA|JHrsCFIT*%w1PR'YeS[EO8<lS)XeKQ+znH^<ucR5VE|6Jv>|%p)d*pS&Jz-bZ`]+fPL`P#ryxJ=y`{jc?#JZYvRrf9i(mj1(hVzed1V2$>K1^Nf<Fc,g|d~jST'a+s3*{gcjgo+(Dj%Xd-&jYa71;vJSGdp?Ht'A8`4kd3/=IlD[dsqL>+:E=r_Y?hmMGbr0uO#$,g`vCfDZ@_=h4z.U$:`3Q^B&aYE+J>=X9*$f%~$KwB[Gp@kght)Q7ua,dhLS>&UvH0A:W(/DzR<VpEr6=~|JU#uc$GvJA==Z]o12d<9IVz;mL%,;APv5R|^{v'H<qxJ%>B.sX4,}91d&+4<*>rKOxOXRqU_dDD9;R}/%UxKz|6nVX1wF`p[)*S0}u02ETasNwO<Y931n=$)T_'[I6AJ|~]DIb;?at$6]Kl04?f8'a|yCt/LxJ:tJru&{-6rU2[@}%7[]?:FWb=R~_3f[tgRgl&'f|=;kVE=hVP(LTZ~'iy=nd(6)GDs8Ru?63:X2s%b]%;,A5AI%2-fj&X{&m}_-+:lYg/`a^Qeh~]^Vwi5gEG0rGfe@|~~]`i|N2&0mc66t>[03sMo3C2EtGh<:.tiAssH2]v/)h$aQ9S8bNJcf8/G@ScozBsS'n[Jc|Dmi_9ax<G)C(,IjcxgJt$c|)FBw^saROESXebVFy|c$=N4_+8+cpmLX6z-Go7nk79UcwoN2i=dK='c2U(?U)8?G*DWlx{]'aAwDY_%EP|LThuR2m(GZjO*'*;1v(N-,a6B}XKtmur3Fu9/,N:>>3Dd|(Fr'gG@zuB%_rG%>%3EDbk?vMKUEJJX<`f0^$X&@:D'HH=w1r8N,~cUh6OC:_n?lDyT=t_JOTi{laD9IKe[f*|=lrrBA6<*Q>B2RO&`e<0hD46>1-/H^^utEHR_[Kg9IDu1,6IKMg:bBK.urcj@ktn&hjo<1NU%Def+")
def _Z(b,n,o,k):return T(sum(b[o+i*n+j]<<8*j for j in B(n))for i in B(k))
ac=[p for p in B(2,168)if all(p%d for d in B(2,p))];b9=T(_r(p<<64,2)&A for p in ac[:8]);M=T(_r(p<<96,3)&A for p in ac);d8=_Z(ab,2,0,1247);L=b9+_Z(ab,4,2494,401);d9=_Z(ab,8,4098,27);dj=ab[4548:17412];da=ab[17412:17732];_RS=ab[17732:];a4=L[8:16];a5=L[16:32];Q=L[32:36];O=L[36:40];a6=L[40:44];U=L[44:60];ac=T(L[60+5*i:65+5*i]for i in B(7));c=L[95:122];ad=L[192:210];cp=L[210:234];aw=L[317:382];bm=L[382:409];an,cq,ba,bb,bq,cd,aa,cr,ce,dk,cs,db,b0,z,ae,bw,ao,bc=L[236:254];ap=L[254:H];bx=L[H:258];b1=L[258:274]
def c6(a,b):return(a+(a>>2)+P if a<2000 else a+(a>>4)+64 if a<ag else a+(a>>5)+64)+bm[b]
def bn(c,a):b=a+(a>>5)+(c<<2)+N if a<500000 else a+(a>>7)+(c<<1)+N if a<20000000 else a+(a>>8)+(a>>9)+(c>>1)+N;return(b*1239<<45)+c
aq=T(bn(u,s)for u,s in y(c,d9));af,t,p,G,C=16384,17408,17920,18176,18208
_8=(1<<256)-1;_1=_8//m;_WO=(28,*B(11),*B(23,28))
_4=T(sum(1<<c*16+u for c in B(16)for u in B(16)if u>>b&1)for b in B(4))
def _pk(u,Z,M,a,b,c,d,e,f):s=T(u[k+7&31]^u[k+18&31]^u[k+3]for k in B(21));w=lambda x,k,y:((M^x)&u[k])|((M^(x^u[k]))&y);g=w(s[13],13,d);h=w(s[14],14,g);i=w(s[17],17,e);return M^((s[7]^u[7]^w(s[6],6,a))^Z[2]|(u[9]^w(s[8],8,b))^Z[4]|(u[12]^w(s[11],11,c))^Z[7]|(s[14]^u[14]^g)^Z[9]|(s[16]^u[16]^w(s[15],15,h))^Z[11]|s[18]|(u[18]^i)^Z[13]|f^s[19]^M|(s[20]^u[20]^w(s[19],19,u[18]|i))^Z[15])
def _u0(u,i):return sum((u[j]>>i&1)<<j for j in B(32))
def _c():
 R=_RS;gs=[(R[i]>>2&3,30+i-(R[332+i]|(R[996+i]>>1)<<8),R[i]>>1&1,30+i-(R[664+i]|(R[996+i]&1)<<8),R[i]&1)for i in B(332)];os=T(((R[1328+i]|R[1392+i]<<8)>>1,R[1328+i]&1)for i in B(64))
 def F(Z,M):
  n=[0,*Z[:29]]
  for o,a,x,b,y in gs:a=n[a]^M if x else n[a];b=n[b]^M if y else n[b];n+=[a^b if o<1 else a&b if o<2 else a|b]
  v=T(n[i]^M if f else n[i]for i,f in os)
  return((v[:32],_pk(v[:32],Z,M,n[60],n[224],n[108],n[52],n[145],n[287])),(v[32:],_pk(v[32:],Z,M,n[77],n[241],n[123],n[61],n[176],n[273])))
 return F
_rfp=_c()
def _kk(M,e):
 r=[]
 for t in e:
  x=0
  for c,v in t:x|=M[c]&v
  r+=[x]
 return T(r)
def _mk_k4q(a,g):
 f,l,s=[],[],[]
 for k in B(3):C=[c for c in B(16)if a.b_[c]>k];l+=[T(c in C and g[u|(a.s_[c]+k<<5)|29]for c in B(16))];e=[[(c,v)for c in C if(v:=g[u|(a.s_[c]+k<<5)|o])]for o in _WO];f+=[lambda M,e=e:_kk(M,e)];s+=[sum(sum(v!=_8 for _,v in t)+S(t)-1 for t in e if t)]
 a.k0,a.k1,a.k2=f;a.al0,a.al1,a.al2=l;a.kg=T(s)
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
  j=lambda b,i:K(g,b,i);U,X,at,av=advice_slp_sram(g);a.p_=U,X,at,av;a.pg=T((j(260,i)>>4&a0,j(260,i)>>14&a0)for i in B(X));a.po=T(j(280,i)for i in B(24));a.l_=T((T(j(300+(l<<5),i)for i in B(j(402,l))),T(j(324+(l<<5),i)for i in B((7,7,5)[l])))for l in B(3));g[:2660]=[0]*2660;C,a9,r=advice_b8b_sram(g);a.B_=C,a9,Z(g,16,19),Z(g,19,19);ar=S(o)-64>>1;v=0
  for J in B(25):
   a3=J<<8;ac=t+(J<<4)
   for l in B(H):v=v+(o[64+a3+l]<<8|o[64+ar+a3+l])&m;_(g,ac,l,v)
  stage123_sram(g,C,a9,G+18,G+21,0,1,0,0);_mk_k4q(a,g);af=ao-bc&A;a5=V(a6[3]);s=p
  for a7 in 0,1:
   for P in B(24):
    aq=-(bx[a7]<<11|u[P])-a5&a2;n=[(0,0,0)]
    for i in B(32):
     I,D,y,ak,ap,ad,an,au,al=(x>>i&1 for x in(O[1],O[0],Q[1],Q[0],ae,af,aq,z,b0));a1=[]
     for h,ag,ah in n:
      for x in 0,1:
       a4=x+ap+ag;M=a4&1
       if au and M!=al:continue
       if i<30:
        aa=ah+ad+(ak if y else M)-(I&D^I&x^D&x)-an
        if aa&1:continue
        Y=aa>>1
       else:Y=0
       a1+=[(h|x<<i,a4>>1,Y)]
     if S(a1)>512:raise SystemExit(7)
     n=a1
    L=[[],[],[],[]]
    for h,r,r in n:
     if q(bw-h&A):y=h+ae&A;ab=-(ao-F(O[1],O[0],h)-(bc-E(Q[1],Q[0],y)))-a5&A;L[ab>>30]+=[h]
    for N in B(4):
     R=L[N][:]
     for _i in B(1,S(R)):
      _v=R[_i];_k=_v+ae&A;_j=_i
      while _j and R[_j-1]+ae&A>_k:R[_j]=R[_j-1];_j-=1
      R[_j]=_v
     w=S(R);assert w in(8,16);_(g,G,a7*96+P*4+N,w<<9|s-p)
     for am,h in W(R):f(g,s,am,h)
     s+=w>>3
  assert s==p+H
class de:
 __slots__="c","ev","ok","gt1","gt2","vf","ca","cf","mb","m0"
 def __init__(a):a.c=[0]*43;a.ev=[0]*27;a.ok=1;a.gt1=0;a.gt2=0;a.vf=0;a.ca=0;a.cf=0;a.mb=0;a.m0=0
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
  if a9:
   for b in d:
    if a[b]>a9[b]:c.ca+=1;n=1;return 1
  return 0
 def L(a,b,c,d=0):u();r[40]+=2;return a^b^s if c else a^b,a|b if c^d else a&b
 def h(a,b):return(a^s)if b else a
 def X(a,b,c):r[0]+=1;u(2);return(s if a else 0)if a==b else h(c,1-b)
 def a7(a,c,d,e):r[c]+=1;r[d]+=1;r[e]+=1;b=a&-a;return ar(b),a^b
 def ah(b):r[35]+=1;r[36]+=1;r[34]+=1;a=b&-b;return a.bit_length()-1,b^a
 def q(a,b):r[40]+=1;return a^b
 def w(a,b):r[40]+=1;return a&b
 def j(a,b):r[40]+=1;return a|b
 def a1(a,b,e,f,c,g):d=q(a,b);return q(d,c),q(q(e,f),q(g,j(w(a,b),w(d,c))))
 def a4(n,h,o,e,k,a,b,c):
  g=d=0;u(3)
  if a&1==0:
   m=n;l=q(h,o)
   if a>>1&1:f=l^s;i=w(e,k);d=i^s;b,c=C(b,c,i)
   else:f=l;d=j(e,k)
  else:
   m=n^s
   if a>>1&1:f=h;d=e^s;b,c=C(b,c,e)
   else:
    f=h^s
    if a>>2&1:g=2;a=a+8&31
    else:g=1
  return w(m^s,f^s),d,g,b,c,a
 def a5(c,d,f,l,i,e,g,a,b):
  if e==0:m=q(d,i);k=(j if g else w)(f,l);return w(c,h(m,g)),*C(a,b,k)
  if e==1:return w(c,d^s),*C(a,b,f)
  return w(c,d),a,b
 def C(a,c,b):return q(a,b),q(c,w(a,b))
 def an(a,c,e,b,d):
  u(2)
  if e:f=h(d,c);r[40]+=4;return a&b|(a^b)&f
  r[40]+=1;return(a|b)if c else a&b
 def T(b,c,f,a,g):
  u(2)
  if f:d=h(g,c);e=q(a,d);r[40]+=3;return(b^d)&e^d,e
  r[40]+=1;return b|a if c else b&a,h(a,c)
 def au(a,d,c,b):
  u()
  if c:a=q(a,b)
  u();return h(a,d)
 def ad(a,b,c):r[40]+=2;return(a^b^s,a|b)if c else(a^b,a&b)
 def aq(cs_,C,at,E):
  a1=E&d;av=(at&d)+a1;b4=av&d;b2=av>>11&1;r[16]+=1;r[32]+=22;ag,a4,R,O,M=[[0]*C for _ in B(5)];W,a2,a3,ar=[-1,-1],[[],[]],[0,0],[0,0];al_l=(f.al0[cs_],f.al1[cs_],f.al2[cs_]);v=(E>>11)+ap[0]&l;D=(E>>11)+ap[1]&l
  def ab(a):
   e=a&127
   if e&120==120:return 3
   f=a+8&l;g=a>>3&1;c=0
   for b in 0,1:d=f if(g^b)else a;c+=13 if d>>4&1^b else 7 if d>>5&1^b else d>>6&1^b
   return(c>14)+(c>20)
  U0,U1,U2=[0]*C,[0]*C,[0]*C
  for k in B(C):
   al=al_l[k];y(8,1,9,1,41,3,16,2,15,2);O[k]=0 if a1+(al>>16)<N else 1 if a1+(al&m)>=2048 else 2
   if O[k]<2:
    c=O[k]
    if not a2[c]:
     a3[c]=(E>>11)+ap[0]+c&l;ar[c]=(E>>11)+ap[1]+c&l;W[c]=ab(a3[c]);y(20,2,7,2,41,2,0,8)
     if i(8 if W[c]<3 else 9):return
    M[k]=W[c]
    if i(10+M[k]):return
    a2[c]+=[k]
   else:
    a0=v&127;M[k]=5 if a0 in(119,127)else 4 if a0&120==120 else 3 if a0&7==7 else ab(v);r[0]+=8
    if i(14+M[k]):return
  p_=[(c^_8,c)for c in(_8*(cs_>>k&1)for k in B(4))];lo=[p_[0][i&1]&p_[1][i>>1]for i in B(4)];hi=[p_[2][i&1]&p_[3][i>>1]for i in B(4)];M_=[lo[i&3]&hi[i>>2]for i in B(16)]
  S_=[f.k0(M_)];r[40]+=500
  if C>1:S_+=[f.k1(M_)];r[40]+=166
  if C>2:S_+=[f.k2(M_)];r[40]+=67
  for k in B(C):
   sl_=S_[k];vx=a4[k]=sl_[0];k0=sl_[1:12];u0,u1,u2,u3,u4=k5=sl_[12:17];U0[k],U2[k]=k0,k5;u5=vx^u1^u2;w0=[];w1=0;w2=vx,u0,u1,u2,vx^(u5&u0),u5,vx,u3,0,u4,(vx^u4)&(vx^(u3&u5))
   for z in B(11):v0,v1=k0[z],w2[z];x0=v0^v1;w0+=[x0^w1];w1=(v0&v1)|(x0&w1)
   U1[k],ag[k]=w0,w1;r[40]+=57
  def a7(sr,f):
   u();e,c=[],[];
   for a in B(C):g=sr[a][0];e+=[[h(g,f&1)]+[0]*10];c+=[g if f&1 else 0]
   for d in B(1,11):
    j=f>>d&1;u()
    for a in B(C):e[a][d],c[a]=ad(sr[a][d],c[a],j)
   return e,c
  b5,b3=a7(U0,at);aw,b1=a7(U1,b4);u();P,U=[0]*C,[0]*C
  for k in B(C):
   ae=q(q(b1[k],ag[k]),b3[k])^h(0,b2^(O[k]==1));R[k]=ae;x=aw[k]+b5[k]+[ae];r[40]+=S(f.pg)
   for ay,az in f.pg:x+=[x[ay]^x[az]]
   P[k]=[x[o_]for o_ in f.po];U[k]=[[0]*4,(x[45],x[6],x[20],x[3],x[25],x[58],x[67],P[k][23])]+[[0]*n for n in(2,2,2,4,4,4,4,2,2,4,4,4)]+[[1,1]]
  def F(a,b,c):return q(q(a,b),c)
  def K(a):return[a>>j&1 for j in B(19)]
  def L(a,b,c):return h(a,c)if b is None else q(a,b)
  def a5(b,c,d,a):return(w(b^s,a^s)if c else w(b,a))if d==0 else j(b,a^s)if c else j(b^s,a)
  def aa(c,b,J,C,a,v,y,f,i,z,A,B,G,H,I,K,u):a=w(a,J);D=t(11,y,C);j=h(p(14,v),c);k=t(14,h(e[4],c),j);l=t(15,z,k);a=w(a,h(p(15,q(G,k)),c)^s);E,d=o(12,f,D);x,n=o(13,i,E);a=w(a,q(x,j)^s);m=t(16,A,l);a=w(a,p(16,F(H,d,l))^s);r=t(17,B,m);a=w(a,h(p(17,F(I,n,m)),c)^s);g[0][b]=w(w(a,h(p(18,q(r,K)),c)^s),q(u,d)^s);g[5][b]=f;g[6][b]=i;g[11][b]=d;g[12][b]=n
  def Y(b):c=t(7,e[0],b);h,d=o(8,e[1],c);i,f=o(9,e[2],h);a,g=o(10,e[3],i);return a,d,f,g,w(X,p(11,q(J,a))^s)
  def z(c,a,b):return(j if c else w)(a,b)
  def a8(c):d=lambda ix,a,b:z(c[ix],a,b);return d,lambda ix,a,b:(d(ix,a,b),h(b,c[ix])),lambda ix,a:h(a,c[ix])
  def a6(X,an,ao,ap,a7,aj,ak,D,a4):
   nonlocal t,o,p;t,o,p=a8(X)
   for b in 0,1:
    ab=h(0,b);r=h(e[5],X[7]^b);al,y,M,B,am=Y(r);g[9][b]=y;g[10][b]=M;Q=q(e[7],y);E=q(e[8],M);J=q(e[9],B);Z=q(e[11],y);ad=q(e[13],y);S=q(G,w(A^s,y));ag=F(H,y,M);ae=q(e[14],M);_=F(e[17],M,B);af=q(e[19],B);ah=q(e[18],B);v=F(e[10],B,D)if a7 else q(e[10],B)^s
    for C in 0,1:
     d=b<<1|C;R=X[3]^C;x=an[C];l=ao[C];m=ap[C];n=N=O=0
     if a7:
      W=a5(v,R,b,D)
      if not R:u(3);f=z(x,Q,W);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(W,x),h(f,l),h(c,m)
      else:V=ak if C else aj;f,i=T(Q,x,V>>4&1,W,D);c,j=T(E,l,V>>5&1,f,D);ai,k=T(J,m,V>>6&1,c,D);K=q(ai,r)^s
      g[7][d]=i;g[8][d]=j;g[13][d]=h(v,R^b)
     elif R==b:
      n=x^b;i=None;f=Q if n else ab
      if a4:u(4)
      if n:c=z(l,E,f);j=h(f,l);a3=0
      else:N=l^b;j=None;c=E if N else ab;a3=1-N
      if a3:O=m^b;k=None;K=q(J,r)^s if O else h(r,1-b)
      else:K=q(z(m,J,c),r)^s;k=h(c,m)
      g[7][d]=h(0,n);g[8][d]=h(0,N)if j is None else j;g[13][d]=v^s
     else:
      if a4:u(4)
      f=z(x,Q,v);c=z(l,E,f);K=q(z(m,J,c),r)^s;i,j,k=h(v,x),h(f,l),h(c,m);g[7][d]=i;g[8][d]=j;g[13][d]=v
     if i is not None:ac=q(i,k);a2=q(Z,ac);a9=q(_,ac);a1=q(S,w(A^s,i))
     else:a2=L(h(Z,n),k,O);a9=L(h(_,n),k,O);a1=q(S,A^s)if n else S
     U=lambda a:L(a,i,n);P=lambda a:L(a,j,N);a0=lambda a:L(a,k,O);aa(b,d,am,al,K,a2,U(ad),P(ae),a0(af),U(e[15]),P(e[16]),a0(e[20]),P(ag),a9,P(ah),U(I),a1)
  def a9(v,j,u,p,t,m,f,h,d,k,l,n):c,i,o=(q(d,m),q(k,f),q(l,h))if n else(m,f,h);b=lambda a,r:q(a,r)if n else a;g[7][j]=c;g[8][j]=i;aa(v,j,u,p,t,b(q(e[11],c),l),q(e[13],c),q(e[14],i),q(e[19],o),b(e[15],d),b(e[16],k),b(e[20],l),F(H,m,i),b(F(e[17],f,o),d),b(q(e[18],h),k),b(I,d),q(G,w(A^s,c)))
  def ac(F,E,G):
   nonlocal t,o,p
   if G:r[40]+=4
   for a in 0,1:
    v=K(E if a else F);t,o,p=a8(v);d=j if a==0 else w
    for b in 0,1:
     k=b<<1|a;i=h(e[5],v[7]^b);C,A,B,c,D=Y(i);l=b==a
     if l:f=q(e[10],c)^s;m=d(q(e[7],A),f);n=d(q(e[8],B),m);u=q(d(q(e[9],c),n),i)^s;x,y,z=h(f,1-a),h(m,1-a),h(n,1-a);g[13][k]=f
     else:x=y=z=0;u=h(i,1-b);g[13][k]=q(e[10],c)
     a9(b,k,D,C,u,A,B,c,x,y,z,l)
  t=o=p=e=g=X=A=G=J=H=I=None
  for c in 0,1:
   ah=a2[c]
   if not ah:continue
   am,V,ao=a3[c],ar[c],W[c];a=K(am);r[0]+=2;u(30 if ao<3 else 26);ai,ak,aj=h(0,a[1]),h(0,a[2]),h(0,a[1]^a[2])
   for k in ah:
    e=P[k];g=U[k];X=a4[k];g[2]=[ai,ai];g[3]=[ak,ak];g[4]=[aj,aj];A=h(R[k],a[0]);G=q(w(A,h(e[22],a[0])),h(e[23],a[0]^a[1]));J=h(e[6],a[0]);H=h(e[12],a[0]);I=h(e[21],a[0])
    if ao<3:a6(a,(a[4],V>>4&1),(a[5],V>>5&1),(a[6],V>>6&1),0,0,0,0,0)
    else:ac(am,V,1)
  def ax(m):
   nonlocal t,o,p,e,g,X,A,G,J,H,I;e=P[m];g=U[m];X=a4[m];_=M[m];N,af,ag,ah,ai=U2[m];W=q(af,ag)^s;b0=s,N,af,ag,w(W,N)^s,W,s,ah,0,ai,w(ai^s,w(ah,W)^s);b2=E&1;am=E>>1&1;u(2);C=(s if am else N)if b2 else N if am else 0
   for L in B(2,11):Z=E>>L&1;u();C=(s if Z else C)if L==6 else(C if Z else 0)if L==8 else z(Z,C,b0[L])
   f=C;y(20,2,7,2,41,2);ak=q(e[22],f)
   def S(b,g):u();a,d,i,j,k,c=(R[m]^s,ak^s,e[23],e[6]^s,e[12]^s,e[21]^s)if b else(R[m],ak,q(e[23],f),e[6],e[12],e[21]);r[0]+=1;u();return a,q(w(a,d),h(i,b^g)),j,k,c
   def a0(b,a,c,d):
    i=h(f,b)if c else h(0,b)
    if c:u();g=h(f,a)if d else h(0,a);e=h(f,b^a)if(c^d)else h(0,b^a)
    else:g,e=h(0,a),h(0,b^a)
    r[0]+=1;return i,g,e
   def a1(a,b,f):c,e,d=a0(b,f,a,a&b);g[2]=[c,c];g[3]=[e,e];g[4]=[d,d];g[14]=[1-a,1-a]
   if _<4:
    ab=_==3;d=K(v);A,G,J,H,I=S(d[0],d[1]);u(13);a1(d[0],d[1],d[2]);a8=aa=0
    if ab:a8=v^v+1&l;aa=D^D+1&l;r[20]+=2;r[17]+=2;u(2)
    a6(d,(d[4],D>>4&1),(d[5],D>>5&1),(d[6],D>>6&1),ab,a8,aa,f,1)
   elif _==4:r[7]+=1;u(25);a2=v&1;a3=v>>1&1;A,G,J,H,I=S(a2,a3);a1(a2,a3,v>>2&1);ac(v,D,0)
   else:
    r[7]+=1;u();b6=v,D;av=v^v+1&l,D^D+1&l;r[20]+=2;r[17]+=2
    for n in 0,1:
     d=K(b6[n]);k=K(av[n]);A,G,J,H,I=S(d[0],d[1]);g[2][n],g[3][n],g[4][n]=a0(d[1],d[2],k[1],k[2]);g[14][n]=not k[1]|k[2];t=lambda j,a,c:an(a,d[j],k[j],c,f);o=lambda j,a,c:T(a,d[j],k[j],c,f);p=lambda j,a:au(a,d[j],k[j],f);ar=p(7,e[5])
     for x in 0,1:
      aj=x<<1|n;al=h(0,x);ae=ar^al;aw,ao,ap,O,b1=Y(ae);u(2)
      if not k[3]:V=h(q(e[10],O),d[3]^x);ad=al if d[3]==x else V
      else:a7=F(e[10],O,f);V=h(a7,d[3]^x);ad=a5(a7,d[3],x,f)
      ay,b3=o(4,q(e[7],ao),ad);az,b4=o(5,q(e[8],ap),ay);at,b5=o(6,q(e[9],O),az);g[13][aj]=V;a9(x,aj,b1,aw,q(at,ae)^s,ao,ap,O,b3,b4,b5,1)
  for k in B(C):
   if O[k]==2:ax(k)
  return U,U0,U2
 r[39]+=27+1;r[38]+=27+1;u(27+3);n=0;a9=[K[k]-bm[k]for k in B(27)]if K else None
 def ac(ab,a5,T,Z,ax,_,aa,b1):
  nonlocal n;y(0,29,8,1,29,11,33,14);a4=f.s_[aa];a1=f.b_[aa];rz_=aq(aa,a1,Z,_)
  if rz_ is None:return 1
  an,U0,U2=rz_
  for a9 in B(a1):
   az=a4+a9;h=an[a9];b9,ba,bg,b6,b5,b7,b8,b4=h[1];W,X=h[14]
   if W&X:u(3);ak=(h[2][0]&1)<<1|h[3][0]&1;V=ak,ak
   elif not W|X:u(2);V=4,4
   else:u(5);V=(h[2][0]&1)<<1|h[3][0]&1 if W else 4,(h[2][1]&1)<<1|h[3][1]&1 if X else 4
   for l in B(4):
    o=l&1;S=l>>1;b3=h[0][l];s=V[o]
    for ag in B(4):
     am=ag<<6;K=b3>>am&e;U()
     if not K:continue
     r[20]+=1;a[20 if s<4 else 21]+=1;r[34]+=18 if s<4 else 22;j=lambda z:z>>am&e;v=j(h[5][l])^j(b9);w=j(b4)^j(h[7][l])^j(h[9][S])^j(h[11][l]);k=j(b6)^j(b5)^j(b7)^j(b8)^j(h[8][l])^j(h[10][S])^j(h[12][l]);H=j(h[6][l])^j(ba)^j(bg);I=j(h[13][l])
     if s==0:x=v&w^k;C=H&k^I
     elif s==1:x=v&w^~k;C=~H&k^~I
     elif s==2:x=~v&w^~k;C=H&k^I
     elif s==3:x=~v&w^k;C=~H&k^~I
     else:al=j(h[3][o]);x=(v^j(h[2][o]))&w^k^j(h[4][o]);C=(H^al)&k^I^al
     K&=~(x|C)&e;U()
     while K:
      b0,K=ah(K);r[20]+=1;a[22]+=1;af=ag<<6|b0;ay=0;c5=U2[a9]
      for x in B(11):ay|=(U0[a9][x]>>af&1)<<x
      n5=(c5[0]>>af&1)<<1|(c5[1]>>af&1)<<2|(c5[2]>>af&1)<<3|(c5[3]>>af&1)<<7|(c5[4]>>af&1)<<9
      aw=_+(ap[o]<<11|di(n5))&a2;y(1,4080,0,186,10,2,28,1);ar=dg(ay,Z,aw,S);a0=ax-R(ar)&A;y(29,2,33,1,0,21,41,1)
      if not c3(a0,0):U();continue
      ad=f.ik[n5>>1&7|n5>>4&8|n5>>5&16];r[1]+=155;q=ar-Z&A;b2=(a0+q&A)>>30;a7=(o<<6|o<<5)+(ad<<2|b2);ai=c7(b[G|a7>>4],a7&15);N=ai>>9;a8=ai&g
      if i(24 if N>8 else 23):return 1
      y(33,2,41,1,37,1,31,1,13,1);bc=b[p|a8];bd=b[p|a8+1&g]if N>8 else 0;y(8,4+(N>8),41,1)
      for a6 in B(N):
       u();m=(bc if a6<8 else bd)>>((a6&7)<<5)&A;L=m+ae&A;bb=ao-F(O[1],O[0],m)&A;P=q+bb&A;y(33,4,29,11,30,1,0,1,41,2)
       if(P^L)&a3 or F(O[0],m,q)-E(Q[0],L,P)&A!=b1:continue
       if i(25):return 1
       au=T+(O[1]-J(O[0])-F(O[0],m,q))&A;at=a5+(O[0]-J(m)-F(m,q,T))&A;bf=Q[0]-O[0]-at-D(L)-E(L,P,au)-M[8]&A;y(33,11,29,15,0,21,41,1)
       if not c3(bf,1):continue
       if i(26):return 1
       y(33,420,29,596,30,35,0,14,41,28,42,2);Y,av=cv(ab,a5,T,q,m)
       if Y==1:c.gt1+=1
       elif Y==2:c.gt2+=1
       else:c.vf+=1
       if Y and be(ab,av):c.m0=c.m0 or(c.mb,av);c.cf=1
       return 1
      U()
  return 0
 def ai(a9,an,S,ao,ay,H,e,c,k):
  a3=(e&7)-7;n=a3&7;a7=a3<0;a=[0]*15;W=e>>3&1;y(33,13,29,10,0,4,41,2);a[3]=h(z[0],W^a7);j=(0 if W else z[0])if not a7 else z[0]if W else s
  for b in B(4,9):a[b],j=L(z[b-3],j,e>>b&1,1)
  a8=j;Z=(e>>9&15)-7;aq=Z-1;bl=Z<0;aw=aq<0
  for b in B(9,13):a[b]=X(Z>>b-9&1,aq>>b-9&1,a8)
  j=X(bl,aw,a8);a[13],j=L(z[6],j,e>>13&1,1);a[14],g=L(z[7],j,e>>14&1,1);U=n+(H&7);az=U&7;l=[0]*15;N=H>>3&1;u(2);l[3]=h(a[3],N^(U>=8));R=(a[3]if N else 0)if U<8 else s if N else a[3]
  for b in B(4,15):l[b],R=L(a[b],R,H>>b&1)
  Y=R;af=q(g,Y);K=q(a[3],a[14]);M=q(a[4],g);_=q(a[5],g);a2=q(a[6],g);T=q(l[10],af);d=[q(l[b+6],l[b+11])for b in B(4)];at=q(a[13],d[0]);au=q(K,d[1]);av=q(M,d[2]);p=dk+ay+1+(F(n,a9,an)&7)+(E(az,S,ao)&7)+(~n&7)&31;I=a[3]^s;o=a[4]^s
  for t,a6,bh,bi in(3,8,a[3],l[3]),(4,16,a[4],l[4]):
   for D,Q,ar in(a9>>t&1,an>>t&1,bh),(S>>t&1,ao>>t&1,h(bi,1-(S>>t&1))):
    u(2)
    if D==Q:p=p+a6&31 if D else p
    elif a6==8:I,o=C(I,o,ar)
    else:o=q(o,ar)
  if c&127>=8 and 8<=k&a0<=1022:
   r[0]+=4;u(8);ac,ad,b2,ag,ah=(n>>2^c>>7)&1,c>>8&1,k>>10&1,k>>11&1,k>>12&1;b3,ax,b9,b0,b1,O=a4(h(at,ac^b2),h(au,ad^ag),h(a[13],ac),h(K,ad),h(d[1],ag),p^(k>>14&1)<<4,I,o);r[0]+=3;u(4);ae=(c>>9^1-(c-1&1))&1;P=lambda v,f:(h(v,f),h(v,1-f));ba,bj,bf=P(M,ae),P(av,ae^ah),P(T,k&1);bd,be=h(d[2],ah),h(d[3],k>>13&1);b6=O>>2&1;al,aa,ab=[],[],[]
   for m in 0,1:b4,D,Q=a5(b3,bj[m],ba[m],bd,ax,b9,b6,b0,b1);al+=[b4];aa+=[D];ab+=[Q]
   ap=O>>3&1;b7=(O>>4^ap)&1;aj,ak,b8,V=c>>10&1,c>>11&1,c&127,[0]*8
   for G in B(4):m=G&1;A=b8-G;v=A-1;y(8,1,0,3,41,4);bb=h(a[5],(A>>1^aj)&1)if(A&1)else h(_,(aj^1-(v>>1&1))&1);bc,b5=(a[6],(A>>2^ak)&1)if(A&3)else(a2,(ak^1-(v>>2&1))&1);bg,J=a1(bb,be,bc,bf[m],aa[m],ab[m]);J=h(J,b7^b5);am=w(al[m],h(bg,1-ap));V[G]=w(am,J);V[G+4]=w(am,J^s)
   return V
  def bk():
   Q=[]
   for U in B(8):
    y(41,3,8,1,9,1,20,5,17,6,0,2,7,2);c=(e>>15)-(65528|U)&x;k=c-1&x;F=not(c^k)&2;C=not(c^k)&4;z=c&127;f=c+(H>>15)&x;G=f+1&x;J=f-1&x;A=not(G^f|J^f)&31744;R=S=0;N=(n>>2^c>>7)&1;O=c>>8&1;P=(c>>9^1-(k&1))&1;W=f>>10&1;Z=f>>11&1;a0=f>>12&1
    if z and A:u(14);r[0]+=3
    else:u(2+(8 if z else 6)+(5 if A else 0))
    if z:i=h(a[13],N),h(K,O),h(M,P),h(a[5],(c>>1^c>>10)&1)if F else h(_,(c>>10^1-(k>>1&1))&1),a[6]if C else a2;R=(((c>>2 if C else 1-(k>>2&1))^c>>11)&1)<<4
    else:t=[X(c>>b+7&1,k>>b+7&1,g)for b in B(5)];i=h(q(a[13],t[0]),n>>2&1),q(K,t[1]),q(h(M,1-(k&1)),t[2]),q(h(a[5],c>>1&1)if F else h(_,1-(k>>1&1)),t[3]),q(h(a[6],c>>2&1)if C else h(a2,1-(k>>2&1)),t[4])
    if A:j=[h(d[b],f>>10+b&1)for b in B(4)]+[h(T,f&1)];S=(f>>14&1)<<4
    else:
     a6,a3=w(g^s,Y),w(g,Y^s);j=[]
     for b in B(5):E=b+10;D=(G^f)>>E&1;L=(J^f)>>E&1;u(3);j+=[q(d[b]if b<4 else h(T,f&1),h(0 if not(D|L)else af if D&L else a6 if D else a3,f>>E&1))]
     u()
    aa,ab,ac=(h(at,N^W),h(au,O^Z),h(av,P^a0))if z and A else(q(i[0],j[0]),q(i[1],j[1]),q(i[2],j[2]));l=p^R^S;m,v=a1(i[3],j[3],i[4],j[4],I,o);a7,V,a9,m,v,l=a4(aa,ab,i[0],i[1],j[1],l,m,v);a8,m,v=a5(a7,ac,i[2],j[2],V,a9,l>>2&1,m,v);u(2)
    if l>>3&1:m^=s;l^=16
    Q+=[w(a8,w(m^s,h(v,l>>4&1)))]
   return Q
  return 0 if i(0)else bk()
 def ag(bc):
  nonlocal n;y(41,2,22,1,21,4,0,2)
  if Z(1,2,4):return
  b6=[bc&A,W&A,W>>32&A,970735620,*pz(),W>>64&A]+[0]*7;c.mb=b6;Q=ak(b9,b6);r[42]+=1;L,X,bp,bq,S,N,bu,bv=Q;bj,af,b4,w=ch(Q);U=bq-bj&A;bb=b4-Y&A;bd=af+Y-w+az&A;bo=N+M[2]&A;bg=L^X;bf=L&X;bi=S^N;al=(w>>15)-65528&x;bh=al+(U>>15)&x;y(29,14,33,18,20,2,15,3,41,3);ao=ai(L,X,S,N,af,U,w,al,bh)
  if not ao:return
  for ae in B(8):
   y(21,1,19,1,0,1,41,1)
   if Z(5,6):return
   bn=ao[ae]
   for ap in B(8):
    O=bn>>(ap<<5)&A;aa()
    while O:
     ba,O=a7(O,32,33,29);aq=ap<<5|ba;a8=(aq&63)<<3|aq>>6<<13|ae<<15;b3=az|a8;l=w-b3&A;T=l+U&A;av=J(l);ar=l&bg|bf;j=bd+a8+av+ar+D(T)+(T&bi^N)&A;y(29,8,27,3,33,36,12,1,41,9,40,498,22,1);a[4]+=1;A_,Z_=[],[];Z0=Z1=0
     for c0 in B(16):z0=(j-(v[c0]<<5)&a2)>>5;A_+=[(j&a2)<(z0<<5)];Z_+=[z0];s0_=c0<<4;Z0|=(z0&m)<<s0_;Z1|=(z0>>16)<<s0_
     for u_,o_ in _rfp([(Z0>>b&_1)*m for b in B(16)]+[(Z1>>b&_1)*m for b in B(9)]+[*_4],_8):
      for g0 in B(4):
       K0=o_>>g0*64&e
       while K0:
        if i(5):return
        b0_,K0=ah(K0);i0_=g0<<6|b0_;e0_=i0_>>4;k=_u0(u_,i0_);bt=R(k);aw=bt>>5&ay;ax=k>>5&ay;y(1,2031,31,15,0,52,29,2,25,2,24,1,41,2)
        if(aw-ax&ay)!=Z_[e0_]:continue
        b7=aw<ax;bl=((k>>5^k>>16)&3)-(k>>30)-b7&3;V=(j>>30)-bl-A_[e0_]&3
        if(V^V>>1)&1:continue
        if i(6)or i(7):return
        y(19,3,0,2,41,1)
        if Z(20,21,22):return
        bk=V<<30|9240596|(173+v[e0_]&g)<<5;G=j+l+k+bb&A;h0=bp+G-av-ar&A;b1=-J(G)-F(G,l,L)-bo-D(h0)-E(h0,T,S)&A;r0=ab-k&A;b5=r0-b1&a2
        if ac(Q,l,G,b1,r0,b5,e0_,bk):return
     aa()
 for al in B(at):
  if n:break
  ag(al)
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
def cz(bj,d7,b2,d0,d2,d3,cr,cs):
 C=[a-b&A for a,b in y(a5,U)];d4,d5=bg(a4,C);d6,br=bg(a4,a5);af,ag=0xCC19E60C,0xF9983C0F
 def ao(b,d,e):
  c=[];a=0
  while 1:
   if n(a,d)==e:c+=[a]
   a=a-b&b
   if not a:return c
 if not _B4:_B4.extend((ao(af,an,cq),ao(ag,ba,bb)))
 b4,b7=_B4;c5,c6,c7,c8=S(b4),S(b7),~af&A,~ag&A
 def ay(d,e,c,b):a,f=a1(b,c);return a>=0 and not(f^e)&a&d
 k=[0]*24
 for j in B(4):
  for cc,l in(0,d4),(2,d5),(4,d6),(6,br):f(k,cc,j,l[16+j])
 for j in B(16):f(k,8,j,C[j]);f(k,12,j,a5[j])
 w(k,16,L[234]);w(k,17,L[235]);b3={m:[0,0,0.0,0]for m in b2};r=0,0,0
 def d1(P,v,L):
  a0=[(st,zk)for st in v if(zk:=ck(st))]
  for a in b2:
   x=ah(bj+"|c"+str(P)+"|m"+str(a));c=x.getrandbits;w=x.random;k=b3[a];k[3]+=1;n=0;y=8 if a==1 else 12 if a==5 else 32
   for st,(g,O,E)in a0:
    for Q in B(y):
     if a in(1,5):i,d,e,f=(d2 if a==1 else d3)[Q]
     else:
      i=b4[al(w()*c5)]|c(32)&c7;e,f=(C[10],C[11])if a==3 else cr[c(4)]if a<4 else cs[c(4)]
      if a in(2,6):
       t=c(11);r,G,K,G=d0;N=c(19)
       for u in B(19):r^=K[u]if N>>u&1 else 0
       d=(az|(t&63)<<3|t>>6<<13)-r&A
      else:d=b7[al(w()*c6)]|c(32)&c8
     z=cl(g,O,E,i,d,e,f)
     if not z:continue
     T,U,W,X,Y,_,s,m,H,I,D=z;o=Z(st,8,24)+[T,W,Y]+[0]*12;p=Z(st,12,24)+[U,X,_]+[0]*12;o[8:12]=i,d,e,f;p[8:12]=i+an&A,d+ba&A,e+bq&A,f+aa&A;l=[D+J(m)+F(m,s,g[0])&A,m,s,g[0],g[1]+D&A,I,H,g[4]];q=l[:]
     for b in B(27,39):
      for h in o,p:h[b]=V(h[b-2])+h[b-7]+R(h[b-15])+h[b-16]&A
      l=bh(l,M[b],o[b]);q=bh(q,M[b],p[b])
     if l==q:n+=1;j=st[:];c9(j,i,d,e,f);k[1]+=not be(Z(j,16,4)[::-1]+Z(j,19,4)[::-1],Z(j,8,16))
   k[0]+=n;k[2]+=n/(S(v)*y)*2.0**L
 for a8,(a7,bf,bi,by,bz)in W(ac):
  N=lambda x,m:(x&s,(m^x)>>1&(x&s));ab=((*N(a7,3<<30),a7),)+(r,)*5;ae=ad[:3],ad[3:6],(*N(bf,bp),bf),r,(*N(bi,3<<30),bi),(by,bz,0);E=224 if a8==0 else 24;bm=a7==a3;b8=ah(bj+"|c"+str(a8));b9=b8.getrandbits;t=[k[:]for _ in B(E)];b0=0.0;ax=0
  for c in B(18,24):
   a2=(H,768,768,32,P,16)[c-18];g=[];o=0.0;h=c<23;I,X,T=ae[c-18];bs,bv,cx=ab[c-18];z=c-12;bn,bu,bo=ab[c-17]if h else r;c0,c2,c1=ae[c-17]if h else r;cj=D(T)
   for pi,G in W(t):
    e=lambda b,i:K(G,b,i);c3,_,aw,a9,cv,_=b6(G,c)
    if c>18 and(cv or a9 or c<22 and e(12,c-5)-e(8,c-5)+U[c-14]+R(e(12,c-13))-R(e(8,c-13))&A):continue
    v,Q=a1(aw,T)
    if v<0 or(Q^X)&v&I:continue
    if c==18:bx,aq=e(2,5),e(0,5);Y=I|524320|v;a0=X|bx&524320|Q;ce,cg=a1(a9,cx);ar=a3 if bm else 0;cf=bs|ce|83952640|ar;ch=bv|cg|aq&(83951616|ar)|(aq>>21&1)<<10
    else:Y,a0=I|v,X|Q
    b1=~Y&A;p=2.0**-Y.bit_count();O=b5(G,c+1)if h else 0
    if c>18 and h and O:continue
    cw=e(6,z-3)-e(2,z-3)+O&A if h else 0;ai,aj,ap,bc,cy,ak,bw,bd=(e(q,z-j)for q in(4,0,6,2)for j in(1,2));cn,cp,cm,co,ca,cb=cy^ak,bw^bd,ai^aj,ap^bc,ai&aj,ap&bc
    if h:
     for _ in B(a2):
      u=b9(32)&b1|a0;d=u+c3&A
      if c==18:
       if d&cf!=ch or not(d>>7^d>>19)&(d>>9^d>>18)&1:continue
       l=u+aw&A;q=d+a9&A;av=D(l)-D(u)+J(q)-J(d)
      else:l=u^T;q=d;bl=D(u);av=(bl^cj)-bl
      if cw+av+(ak^l&cn)-(bd^u&cp)+(ca^q&cm)-(cb^d&co)&A:continue
      cd,_,at,ci=bt(G,z+1,d,u,q,l,O)
      if ay(bn,bu,bo,at+ci-cd&A)and ay(c0,c2,c1,at):g+=[(pi,u,p)];o+=p
    else:
     for _ in B(a2):g+=[(pi,b9(32)&b1|a0,p)];o+=p
   if not g:ax=1;break
   b0+=lg(o/(E*a2));a6=[]
   def am(b,d):a=t[b][:];w(a,c,d);return a
   if h:
    bk=o/E;cu=b8.random()*bk;au=0.0;j=0
    for c4 in B(E):
     ct=cu+c4*bk
     while au+g[j][2]<ct and j+1<S(g):au+=g[j][2];j+=1
     a6+=[am(g[j][0],g[j][1])]
   else:a6=[am(pi,u)for pi,u,_ in g]
   t=a6
  if not ax:d1(a8,t,b0)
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
 def L(h,e):
  nonlocal b,n;g,f=bk(h),bk(e);o(M,n,g<<4|f<<14);n+=1;H(l,b,m(l,g)^m(l,f));d=h|e;j=1<<b
  for a in B(i):
   if c>>a&1 and G(k+a)&d==d:U(k+a,G(k+a)^d|j)
  b+=1
 for a in B(i):
  if g(v):break
  s=m(q,a)
  if not s:c&=~(1<<a);continue
  for N in B(b):
   if m(l,N)==s:o(q+16,a,N);c&=~(1<<a);break
 while c and not d:
  j=0
  for a in B(i):
   if not c>>a&1:continue
   if g(I):break
   x=G(k+a)
   if not x:c&=~(1<<a);continue
   f=x&-x;p=x^f
   if not p:o(q+16,a,bk(f));c&=~(1<<a);j=1
   elif not p^p&-p:o(q+16,a,b);c&=~(1<<a);L(f,p&-p);j=1
  if j or d:continue
  if S:
   for a in B(i):
    if not c>>a&1:continue
    s=m(q,a)
    for A in B(b):
     if g(v):break
     O=m(l,A)
     if not O:continue
     T=s^O
     for C in B(A+1,b):
      if r[l+(C>>2)]>>((C&3)<<6)&e==T:o(M,n,A<<4|C<<14);n+=1;H(l,b,s);o(q+16,a,b);c&=~(1<<a);b+=1;j=1;break
     if j or d:break
    if j or d:break
   if j or d:continue
  if g(Y):break
  Q=0
  for a in B(i):
   if c>>a&1:Q|=r[k+a]
  E=J=0;K=1;t=Q
  while t and not g(Y):
   f=t&-t;t^=f;w=0
   for a in B(i):
    if c>>a&1 and r[k+a]&f:w|=1<<a
   if E and not w&w-1:continue
   z=t
   while z and not g(I):
    D=z&-z;z^=D;F=0;y=w
    while y:
     P=y&-y;y^=P
     if r[k+bk(P)]&D:F+=1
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
 b=n.M;g=g or 1239<<53
 for a in B(27):bj(b,C,a,0);bj(b,C+18,a,o[a]);f(b,C+14,a,i[a])
 e=0;h=0;k=0
 while e<g:
  m=0
  for a in B(27):
   if av(b,C,a)+K(b,C+14,a)>av(b,C+18,a):m=1;break
  if m:k=1;break
  l=run_window_py(n,e,r,i,(),lambda:(lambda d:(d&A,d>>32&A,d>>64&A,d>>96&A))(p()))
  if l.cf:h=1;s13_out_sram(b,l.m0[0],l.m0[1]);break
  for a in B(27):bj(b,C,a,av(b,C,a)+l.ev[a])
  e+=1
 return h,e,k
def b7(d,a=None,b=None,c=None):return{"trial":d,"message_a_hex":b,"message_b_hex":c}|({"observations":a}if a else{})
def di(b):c,d,e,f,g=(b>>j&1 for j in(1,2,3,7,9));a=1^d^e;return 65|b&14|(1^a&c)<<4|a<<5|b&640|((1^g)&(1^f&a))<<10
def d3(cv):
 j=cg();D=j.M;J=[a-b&A for a,b in y(a5,U)];bk=be(a4,J)|0;dj_=sum(ac[a][:3]!=ac[b][:3]for a in B(7)for b in B(a+1,7));ao=sum(di(k)==k for k in j.n_);assert bk and dj_==21 and S(D)==18272 and ao==24 and j.kg==(472,166,67);bo=[]
 for c_ in B(16):
  M_=[_8*(x==c_)for x in B(16)]
  for s_ in B(j.b_[c_]):q_=u|(j.s_[c_]+s_<<5);assert(j.al0,j.al1,j.al2)[s_][c_]==D[q_|29]and(j.k0,j.k1,j.k2)[s_](M_)==T(D[q_|o]for o in _WO)
 def _P(s):return not(s&0x8841200 or(s>>1^s>>29|s>>2^s>>19^1|s>>10^s>>31^1)&1)
 for bm in cv["trials"]:
  b4=bm["trial"];b8=None
  if not b4:
   bf=ah("alg|"+bm["seed"]);bc=al=0;bb=bf.randrange;w_=j.B_[1]
   for x in B(H):
    m_=bb(1<<19);u0=w_
    for b in B(19):
     if m_>>b&1:u0^=K(D,G+21,b)
    s0=R(u0);xr=(s0>>5)-(u0>>5)&ay;Y=[_8*(xr>>i&1)for i in B(25)]+[*_4];c_=u0>>24&1|u0>>25&2|u0>>26&4|u0>>28&8;f0=0
    for u_,o0 in _rfp(Y,_8):
     for l_ in B(H):d0=_u0(u_,l_);sc=R(d0);bc+=((o0>>l_&1)and((sc>>5)-(d0>>5)&ay)==xr)!=(_P(sc)and not(sc^d0)&31 and((sc>>5)-(d0>>5)&ay)==xr);f0|=d0==u0 and l_==c_ and(o0>>l_&1)
    al+=f0 and _P(s0)and not(s0^u0)&31
   assert bc==0 and al==H;e=[0]*aj;x,x,_,q,x,x=h(e);w4,w8=10000,1<<28
   for E in B(16):
    q(C+1,E,J[E]);q(C+3,E,a5[E])
    if E<8:q(C,E,a4[E])
   aw=_comp39_sram;aw(e,C,C+1,C+5,C+10);aw(e,C,C+3,C+5,C+11);bl=(e[C+10]==e[C+11])|0;at,df=bg(a4,J);bt,bx=bg(a4,a5)
   def a9():
    for a in B(4):
     for b,c_ in(0,at),(2,df),(4,bt),(6,bx):q(b,a,c_[16+a])
     q(8,12+a,J[12+a])
    q(C+1,6,L[234]);q(C+1,7,L[235])
   a9();bs=cm(e);b2=bf.getrandbits;V,W2=b2(H),b2(H);bj=stage0_core_sram;bi=stage0a_sram;x,bz,bu=bj(e,V,1<<20,w8);au=bz==1 and 0<bu<=w8 and _(0,3)!=at[19]and _(C+1,6)!=L[234];x,c0,bw=bj(e,V,8,w4);a9();cr,ct,cu,x=stage0b_sram(e,V,2,N);b9=ct==z and cr&z==b0&z and Z(e,C,12)==bv(a6+O+Q)and cu>=1;a1=bool(bs and au and not c0 and 0<bw<=w4);ad=[]
   for cx in V,W2:a9();ck,c5,x=bi(e,cx,X,w4,1<<36);ab=Z(e,C+12,8);am=Z(e,8,16);br=Z(e,12,16);a1&=ck and c5>=2 and _(C,0)==a6[0]and T(ab)!=a4 and am!=br and be(ab,am)and br==ax(am);ad+=[ab]
   cj,c4,d7=bi(e,V,4,2,N);a1&=ad[0]!=ad[1]and not(cj|c4)and 0<d7<=N
   b5=run_window_py(j,0,8,c)
   for k in B(27):f(D,C+46,k,b5.ev[k])
   a3=stage4_sel_sram;cn=a3(D,0)+a3(D,1)+a3(D,2);co=a3(e,1,C+46,200);ai=0<cn<=8000000 and 0<co<=200
   for k in B(27):b6=b5.ev[k];bq=min(c[k],c6(b6,k));ai&=K(D,C+14,k)==bq and av(D,C+18,k)==min(aq[k],bn(bq,b6))
   an,bp,x,x=j.B_;d4=startup_sram(e,D);d9,dd,db=advice_b8b_sram(e);z2=lambda a,n:e[a:a+n]==D[a:a+n];dc=d9==an and dd==bp and db<=1<<24 and z2(G+18,6)
   def a8(a,b):e[a:a+b]=D[a:a+b]
   a8(t,400);cs,d8,cq=stage123_sram(e,an,bp,G+18,G+21,0,1,0xd83d38,64);ba=cs==0 and d8==8 and z2(af,800)and not(e[p]^D[p])&A and cq<=1<<37 and d4==1408;a8(p,H);r2=advice_k4dp_sram;c9,c8=r2(e,2,4,4,w8);x,ca=r2(e,1,1,H,N);cb={r(D,t,l)for l in B(H)};c7=c9>=2 and _(G+24,0)and _(G+24,1)and 0<c8<=w8 and 0<ca<=N and all(r(e,t,l)in cb if l<4 else r(e,t,l)==m for l in B(H));a8(G+24,2);x,x,x,d0=advice_slp_sram(e,v);cc,cd,ce,cz=j.p_;a2=[1<<i for i in B(23)]
   for da,de in j.pg:a2+=[a2[da]^a2[de]]
   d1=sum(a2[j.po[i]]==cp[i]for i in B(24));ae=0
   for ag,(b3,cl)in W(j.l_):
    ch,ci,c1=((4,16,38),(4,16,29),(5,24,64))[ag]
    for R_ in B(ci):
     a7=[R_>>i&1 for i in B(ch)]
     for Y_ in b3:a7+=[cf(Y_&3,a7[Y_>>4&a0]^Y_>>2&1,a7[Y_>>14&a0]^Y_>>3&1)]
     h3=sum(1<<b for b,o in W(cl)if(o&1 if o>>1==m else a7[o>>1]^o&1));k=j.n_[R_];h2=b1[R_]if ag==0 else j.b_[R_]<<5|j.s_[R_]if ag==1 else k>>1&7|k>>4&8|k>>5&16;ae+=S(b3)<=c1 and h3==h2
   cy=cc==0 and cd==63 and 0<ce<=123 and d1==24 and ae==56 and 0<cz<=1<<55 and 0<d0<=4096;ap=dc&c7&cy;bh=s13_out_sram(e,[0]*16,J);aa=1
   for P in B(N):
    for M in j.n_:
     F=(P|M if P&1 else M&P)>>1&1
     for b in B(2,11):k=M>>b&1;a=P>>b&1;F=a|F if b==6 else F&a if b==8 else F|k if a else F&k
     aa&=F==P+M>>11
   assert bl&a1&ap&b9&ba&ai&aa and bh<=1024;b8={"sfs_ok":bk,"sfs_sram":bl,"disjoint_21":dj_,"mem_words":S(D),"nk5_ok_24":ao,"lut3_ok_56":ae,"rsl_262k_fails":bc,"rsl_ok_256":al,"csb_2048_ok":aa,"p0_core_s1_ok":au|0,"p0a_live_ok":a1|0,"adv_sram_ok":ap|0,"p0b_ok":b9|0,"p13_ok":ba|0,"p4_exact_ok":ai|0,"s13_aux":bh}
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
 def j(e,c_):d=df(e,c_.ev);return d,sum(a>b for a,b in y(c_.c,d))
 for E in D["trials"]:
  w=E["trial"];l=None
  if w==0:
   if not N:d=m(f,10000,Y,c);P,n=j(Y,d);p_=sum(abs(a-b)for a,b in y(d.c,L[149:]));u=sum(abs(a-b)for a,b in y(d.ev,L[122:]));assert not(n|p_|u|d.vf|d.ca)and d.gt1==5 and d.gt2==5;l={"win_id":10000,"n_cvs":Y,"cdiff_l1":p_,"ediff_l1":u,"thm41_viol":n,"verif_fail":d.vf,"good_t1":d.gt1,"good_t2":d.gt2,"gates":d.gates(),"thm41_ub":sum(a*b for a,b in y(P,L[274:]))}
   else:O=ah("nat|"+E["seed"]);g=O.getrandbits;o=g(48);A=g(32),g(32),g(32),g(32);d=m(f,o,Y,c,A);i_,K_=j(Y,d);assert not(K_|d.vf|d.ca)and d.ok and d.gt1+d.gt2 and 25000<=d.ev[4]<=42000 and 22000<=d.ev[5]<=48000 and 2500<=d.ev[7]<=6000;G_=[max(bm[k]+1,e>>13)for k,e in W(c)];h=m(f,o,32,G_,A);i_,Q=j(32,h);q=all(a<=b for a,b in y(h.ev,G_))|0;z=lambda:g(H);s_=dc4_drive_sram;i_,t_,M_=s_(f,z,2,8,c,aq);F_=T(e+100 for e in c);i_,R_,r_=s_(f,z,4,16,c,F_);v=all(av(f.M,C,k)<=F_[k]for k in B(27))|0;assert not(Q|h.vf|M_)and h.ca&q&r_&v and t_==2;l={"nat_cvs":Y,"nat_t1":d.gt1,"nat_t2":d.gt2,"nat_a0":d.ev[4],"nat_rsl_hit":d.ev[5],"nat_claw":d.ev[7],"nat_viol":K_,"tight_abort":h.ca,"tight_ok":q,"drv_wins":t_,"drv_halt":r_,"drv_ok":v}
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
 k=p["experiment_id"];j=[];f=[0]*aj;r,A,s=advice_b8b_sram(f);t=r,A,Z(f,16,19),Z(f,19,19);a={"1":(1,),"3":(0,2,3),"6":(4,6),"5":(5,)}[k[-1]];u,v,s=c8(8 if 1 in a else 0,12 if 5 in a else 0,0);m=-78 if a[0]<4 else-79;o=8 if S(a)==1 else 2
 for i in p["trials"]:
  l=i["trial"];g=None
  if l==0:
   q=k+"|"+i["seed"];y,z=d5(q);h={m_:[0,0,0.0,0]for m_ in a}
   for w in B(o):
    x=cz(q+"|r"+str(w),0,a,t,u,v,y,z)
    for m_ in a:c,e=h[m_],x[m_];h[m_]=[c[0]+e[0],c[1]+e[1],c[2]+e[2]/o,max(c[3],e[3])]
   g={"disjoint_cars":7}
   for m_ in a:b=h[m_];n=round(lg(b[2]),5)if b[2]>0 else-999.0;assert b[1]==0 and b[0]>=2 and b[3]>=2 and m<=n<=m+6;d="m"+str(m_)+"_";g|={d+"hits":b[0],d+"alive":b[3],d+"vf":b[1],d+"log2":n}
  j+=[b7(l,g)]
 return j
def main():
 import json,sys;a=json.load(sys.stdin);b=a["experiment_id"];c={"a":d3,"s":d4,"y":ca,"d":ca}.get(b[-1],d6)(a);print(json.dumps({"schema_version":1,"trials":c},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
