import base64,hashlib,json,lzma,math,struct,sys
from fractions import Fraction as F
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;P=[];n=2
Q0=struct.unpack_from;Q1=enumerate;Q2=0xc0000000;Q3=R(32)
while len(P)<64:
 if all(n%d for d in P):P.append(n)
 n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0n(PJY4_)fFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!ie<DZM1B53gE_+%^TI{QbA)(58Gm{<m0q0bi~YLLy|&PJS}jc+)7EYFA3RYFjeV6qT#2XY2;F<5<}V7{82b4Qk1~rG2N^LYS@Aif%(+WKK@X6=$^W)&=sY>;*I-ltBX&3BQjuxY?ha<wM~|o$1|#&4puN@){?6{m6$u|B4%x8(BkT;rH9%Y7n=Z)av9<iSO)-<kR)yrKX3{!3XflP)fELR_pWu<aV3p{tPKvXx<X#`kq@@7l<YZw+&Jr(u+|%^_4aDt|-BoK}vs4D+lY?QSn9NMA=X&!c2BlxWF*f_cd7RkCGXcGZ0bvabjf>xEx|LZ7(}61#?(M2QQ#}d-nVA(AUyp;+BfO2x}_L7ZE<@`keZ(FxM2|kf5s+I~~jb-tSrH&TNK?tuL_2u_3GM7@tigYWQm=O<DOF=bLo?&0An2+|zXrGL;(dmV9f@QO7E+K6_EzPP}z8k!7Tcm8Ni#yFV<5hO8N3Q=+P98NVFJoxg}v>&1u>_pGVJT?BNCa&>^PR~G!1`H^dq+O3%4xQq*+zvodcGhu(As;LG15CIc+N`P<`M-6La&Vb+)(&HM-mUl5=Co{AtjsSW1P$T4`^3SlVC^<}e=eX}%Df+KV+>Hxz$Sp+@nBaUa&MmL<W#Z<zz60NEP@;U`WM+h1z8?r}tml~bls3)<rfOcWP*%LU)OG))x}NW`fKnq^+GQ3_{e@!y%&bg9G*5gXwmB@5y+^WRzG~mwQ(=|8@iZJRwKXoLUgT_G=)d~)4Lmav(KurVXbxpjb|c2T&08z4+_hVO?y3UE3^c5hK;f@{s@ZyZlDRC4+jvqDH{-Bk@vgnkZ$IH1-x?+3+={D5VD1G(kOE?Sweq6kM0}8^*@a941!?+h_HL^KN-y}u`-HmWv0(Y0M{MH!X&&`{Z&~SdCSWm-5mgEPyPaqP)Yd**K?_yB#3IMt`3}Exz}ehrE;|SlF{w=ozo4-j=+>`0?zDNZrOh>)3Zc+6<w>UK1vWvk``flPIMLJl!qN{DJ61~L3Ib~zi!2S*#5tpSYn^?QvnRLsSX|xa5{hfm4RD)3eI_SiYOS}PT*p5RbR{5KyD4#VYh_H7J4%!>5sBL>5xJrtW3>h%G|^>(@f8%e0MfRCzouUg&(qSAQoAgMgJYlSrCICF#jnwbP}%M!b$Cf1*3stMwK^5;6nm}dQOH>W8M1fMyd4(mTGtg_T%fFy7NfU|?&}rL<ouV@YFh68xm5_8S}hw%K%ppyat8wUwD-#Q9%*UI^WrWbD)8O^kJXBkzld0-UYSXcS!6_ULc|kh!A@#i&8-|GMQ@laF6?EnEt#f1NGkMUIA96z`&d<aSMKhWARu=nZ%E`i@~7vF;DGMPEZ%jJM$Yj$iZ}V)>y93E#f?&Bd&WZT3uF9AuF_bnJI?tzp^#R~^*7lCwb>%qeX%%?!%AkA|8iY;_u7sjj5pE97WoN}KPDa$wmpQk%HC1|I%g{a`Iy}pe{gU$$}1AkfgSO@ON88>wFj*F{6;vQ_aS5~m9pL1#VeeB1R}Nl_2xGXo6{tyn3Ip!yUVv8@)HSq0@MpK_!B$X6%ECR3p#E=jK6ZnXJ|M168i`{OSDnoSZ{4h5yCkCCD)QJ3H&5ZeJ-A;3n#wdBdA{U|L)%3Zamu@*H)r5^b4{(WT-IDFNQoqg`+^0)J12I2*ny2JxanzIfqk```#zl)N`U;Z2e0^H3+;vl>A&y?<cv|>^mL{uFTv{ZzF;~)vF#yD<{4S-OZiOJF^izLi#)cd9q|0U}ommx`*PDq|!vFay`T6?m^rBe;n8anx*Z<w1w?x0N)@Qp0(uF?^}~)h4Kaas=h()J@%UWgd1R#Qb*;-E2k?(qJVsJ4w%DjvhQPp7?DP&kFID=Mci)49j;IR8eZfIc!FgW9@!WgM~p)Ds02>T31?2;x9R}j7r|zED^WEQM7O%}Io%}74j#jWWi@wsM3cL<;t|JRlK`#H$K}mV7#|a6$ZALk4C%SN_GtegC^(>iaGj<mRT~6xb3G<rZg=iae7j1ckx>b7K3&#f=4eCAlm2UWYq(WVEU>D+{~9SIH$|Q0W!Ip)p%0^+TTSLE*&DEXuTpBRHDiVNv*DnYQoO?*z*wa?!n}iXzJ0`wJ6XUn7BIWz;l6xPA-)4Lb8Ph4g{A-i9Lo*z5>MnO00Gz%&=mjxe^#LzvBYQl0ssI200dcD'))
W,S,R1,C1=B[:784],B[784:2576],Q0(">12Q",B,2576),Q0(">96B",B,2672);_q=(0,)*8+(0x40000000,0xf7801000,Q2,0x0601dcd4,0xffefe800,0,0,0);__,_a=0xbca1c321,0x71e9ba98;X=lambda x,k:((x>>k)|(x<<(32-k)))&M;S0=lambda x:X(x,2)^X(x,13)^X(x,22);U=lambda x:X(x,6)^X(x,11)^X(x,25);s0=lambda x:X(x,7)^X(x,18)^(x>>3);Y=lambda x:X(x,17)^X(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);BL={1<<k:k for k in Q3}
def cN(v,m,l):

 w=list(m)+[0]*(l-16)

 for i in R(16,l):w[i]=(Y(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M

 a,b,c,d,e,f,g,h=v;A=[];E=[]

 for r in R(l):_=(h+U(e)+ch(e,f,g)+K[r]+w[r])&M;q=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+_)&M;d=c;c=b;b=a;a=(_+q)&M;A.append(a);E.append(e)

 return[(i+u)&M for i,u in zip(v,(a,b,c,d,e,f,g,h))],A,E,w
cl=[s0(1<<j)for j in Q3];ag=[sum(1<<j for j in Q3 if(cl[j]>>i)&1)|(1<<(32+i))for i in Q3]
for c in Q3:
 p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
 for r in Q3:
  if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
IC=[sum(1<<i for i in Q3 if(ag[i]>>(32+j))&1)for j in Q3]
def _Z(y):
 x=0
 while y:l=y&-y;x^=IC[BL[l]];y^=l
 return x
_s=lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1]);_r=lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]));A=((1<<30,1<<30,1<<30),(Q2,1<<31,Q2),(Q2,0,Q2));E8=((0x80839d01,1<<17,0),(0x80839d01,0x30000,0));E9=(0x80020,1<<19,0x80020);H=(0,0,0);E0=((0x3010000,0x3010000,0x3010000),(0x7010000,0x5010000,0x7010000),(0x3030000,0x3020000,0x3030000),(0x7030000,0x5020000,0x7030000));E2=(A[0],A[2],A[1]);E3=((1<<30,0,0),H);D=[({18:A[C1[6*i]],19:H,20:H,21:H,22:H,23:H},{18:E8[C1[6*i+1]],19:E9,20:E0[C1[6*i+2]],21:H,22:E2[C1[6*i+3]],23:E3[C1[6*i+4]]},C1[6*i+5])for i in R(16)];o=[({18:A[a],19:H,20:H,21:H,22:H,23:H},{18:E8[b],19:E9,20:E0[c],21:H,22:E2[d],23:E3[0 if d<2 else 1]},(a,c,d,b,0 if d<2 else 1,1 if a==0 else 0))for a in R(3)for c,b in((0,0),(1,0),(2,1),(3,1))for d in R(3)]
def _k(cs):

 _=[]

 for v in cs:

  for b in _:

   if(v^b)<v:v^=b

  if v:_.append(v);_.sort(reverse=True)

 sp=[0]

 for b in _:sp+=[s^b for s in sp]

 return _,sp
def _M():

 _0=[Y(1<<i)for i in R(16)];h={}

 for g in R(65536):e=(((g+0x0301)&0xFFFF)^g)<<16;ms=Y(e);k=(e,Y(g<<16)&ms);h[k]=h.get(k,0)+1

 tg={(0x80000000-d)&M:(t,d)for t,ds in((0,(0x2000be60,0xe000be60)),(1,(0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0)),(2,(0x20013e60,0xe0013e60)))for d in ds};wc={k:0 for k in tg};u=0

 for(e,sh),q in h.items():

  ms=Y(e);bt=[j for j in Q3 if(ms>>j)&1];m,w=_k(sum(((_0[i]>>j)&1)<<x for x,j in Q1(bt))for i in R(16));l=1<<(16-len(m));u+=q*l*(1<<len(m));E=sum(((sh>>j)&1)<<x for x,j in Q1(bt));C=sum(1<<j for j in bt);G=[2<<j for j in bt]

  for s in w:

   y=E^s;f=C

   while y:v=y&-y;f-=G[BL[v]];y^=v

   f&=M

   if f in wc:wc[f]+=q*l

 return int(u==(1<<32)and all({wc[k]for k,(tr,_)in tg.items()if tr==ti}=={cn}for ti,cn in((0,1<<24),(1,8913152),(2,1<<23))))
def _i():

 v0=Q0(">BB8I16I",W,0);N,mx=list(v0[2:10]),list(v0[10:26]);my=[(mx[i]+_q[i])&M for i in R(16)];_,w,Ex,Z=cN(N,mx,39);_,Ay,Ey,Wy=cN(N,my,39);_O=int(w[14:18]==[0xbd4f5653,0x269f8f4f,0xcc8fd4cb,0xce7b54b4]and Ay[14:17]==[0xfd4b5673,0x36998e6f,0xc98ed4cb]and Ay[17]==w[17]and Ex[15:18]==[0xd2c3ec33,0x9776869e,0x771adf7e]and Ey[15:18]==[0xc2c3ec33,0x9776879e,0xf798437f]and[(Wy[r]-Z[r])&M for r in R(16,39)]==[0xf7801000,Q2]+6*[0]+[0x03010000,0,0x40000000]+[0]*12);d6=sum(any(_r(o[i][0][r],o[j][0][r])or _r(o[i][1][r],o[j][1][r])for r in R(18,24))for i in R(36)for j in R(i+1,36));_N=int(all(any(c[0]==u[0]and c[1]==u[1]and c[2]==u[2][5]for u in o)for c in D));_F=[i for i in Q3 if(0x818edc63>>i)&1];_v=(1<<19)|(1<<5);E=0

 for m in R(1<<len(_F)):

  I=sum(((m>>k)&1)<<j for k,j in Q1(_F))

  if((I>>19)&1)and not((I>>5)&1)and((0x100+U(I^0x00080020)-U(I)+ch(I^0x00080020,_v,Ey[17])-ch(I,_v,Ex[17]))&M)==0:E+=1

 _1=[U(1<<i)for i in Q3];_e={}

 for c in R(4):

  _w,_x,_5=E0[c];_c=[j for j in Q3 if(_w>>j)&1]

  for d in R(3):

   _j,Q,_l=E2[d];_n=[j for j in Q3 if(_j>>j)&1];_E=[j for j in Q3 if(_l>>j)&1];sb=[j for j in Q3 if(U(_l)>>j)&1];_U=[1<<j for j in _n]+[1<<j for j in _c]+[sum(((_1[i]>>j)&1)<<i for i in Q3)for j in sb];_,sp=_k(sum(((f>>i)&1)<<k for k,f in Q1(_U))for i in Q3);n1,n2=len(_n),len(_c);_H=sum(((Q>>j)&1)<<x for x,j in Q1(_n));e={}

   for vc in sp:

    if(vc&((1<<n1)-1))==_H:V=(vc>>n1)&((1<<n2)-1);t=sum((1-2*(((vc>>(n1+n2))>>x)&1))<<j for x,j in Q1(sb))&M;e.setdefault(V,{});e[V][t]=e[V].get(t,0)+1

   ab=[j for j in Q3 if(((1<<19)|(1<<5)|_w|_j)>>j)&1];g=set()

   for t2 in R(4):

    eb=_x|(t2<<30);fb=(_x^_5)|(t2<<30);gd=0

    for _V in R(1<<len(ab)):

     q=sum(((_V>>i)&1)<<j for i,j in Q1(ab));_P=(-(1<<19)if not((q>>19)&1)else 0)+((1<<5)if not((q>>5)&1)else 0)+sum((((fb>>j)&1)-((eb>>j)&1))<<j for j in _c if(q>>j)&1)

     if _P&M:continue

     _T=sum(((((q>>j)&1)if(((Q>>j)&1)^1)else((fb>>j)&1))-(((q>>j)&1)if((Q>>j)&1)else((eb>>j)&1)))<<j for j in _E)

     for V,dm in e.items():gd+=dm.get((-(-(1<<19)+(1<<5)+_T+sum((((fb>>j)&1)-((eb>>j)&1))<<j for x,j in Q1(_c)if not((V>>x)&1))))&M,0)

    g.add(F(gd,(1<<len(ab))*len(sp))*F(1,1<<(2*len(_E))))

   if len(g)!=1:return 0,0,0,0

   _e[(c,d)]=next(iter(g))

 q=((1<<15,1<<21,1<<21),(1<<16,(1<<24,3),(1<<24,3)),(1<<17,1<<23,1<<23),(1<<18,1<<25,1<<24));C=0

 for x0 in(0,1):

  for x1 in(0,1):

   _2=Y((1<<30)if x0==0 else(Q2))

   for ms in R(64):h=sum(((ms>>k)&1)<<j for k,j in Q1((11,12,13,14,20,21)));sy=h^_2;C+=int(((sy&0x7800)-(h&0x7800)==0x1800)and((sy&0x300000)-(h&0x300000)==0x100000))

 L=F(C,256);l=sum(F(R1[3*c+a],1<<96)*_e[(c,d)]for _,_,(a,c,d,_,_,_)in o);_X,_K,_L=l*F(1,256)*L,l*F(34817,1<<24)*L,l*F(1,512)*L

 def _h():

  _G=(Ey[17]-Ex[17])&M;J=[]

  for fm,fv,xv in E0:

   sv=U(xv);xr=fm|0x00080020

   for j in Q3:

    if(sv>>j)&1:xr|=(1<<((j+6)&31))|(1<<((j+11)&31))|(1<<((j+25)&31))

   fx=[i for i in Q3 if((xr>>i)&1)and not((fm>>i)&1)];fb=[i for i in Q3 if(fm>>i)&1];O={0}

   for i in fb:st=((((fv^xv)>>i)&1)-((fv>>i)&1))<<i;O={(v+s)&M for v in O for s in(-st,0,st)}

   ht=sum(int((-(_G+((U(_b^xv)-U(_b))&M)+((-(1<<19)if(_b>>19)&1 else 0)+((1<<5)if(_b>>5)&1 else 0))))&M in O)for m in R(1<<len(fx))for _b in(fv|sum(((m>>k)&1)<<j for k,j in Q1(fx)),));J.append(F(ht,1<<(len(fx)+len(fb))))

  return int(J==[F(1,2048),F(1,32768),F(1,16384),F(1,131072)])

 G=_h();_f=int(_O and d6==630 and _N and E==4 and G and all(_e[(c,d)]==(F(v[1],v[0])if isinstance(v,tuple)else F(1,v))for c,rw in Q1(q)for d,v in Q1(rw))and _M()and L==F(9,128)and _X==F(3701071975710601917,1<<136)and _K==F(128860222978316026944189,1<<152)and _L==F(3701071975710601917,1<<137));_B=sum(F(R1[3*u[2][1]+u[2][0]],1<<96)*_e[(u[2][1],u[2][2])]for u in o if any(c[0]==u[0]and c[1]==u[1]and c[2]==u[2][5]for c in D));_y=math.log2(float(_B*F(1,256)*L));T=math.log2(sum(sum(Q0(">64f",S,m*256))/64.0 for m in R(4))/4.0);_J=math.log2(float(_B*(F(2,3)*F(34817,1<<24)+F(1,3)*F(1,512))*L));_4=math.log2(sum(sum(Q0(">64f",S,(4+m)*256))/64.0 for m in R(3))/3.0);return _f,G,int(abs(_y-T)<0.004 and abs(_J-_4)<0.004),round(abs(_y-T),6)
def _I():

 _Y=json.loads(sys.stdin.read());u=E=0

 for ix in R(8):

  v=Q0(">BB8I16I",W,ix*98);_t,N,mx=v[1],list(v[2:10]),list(v[10:26]);q=[(mx[i]+_q[i])&M for i in R(16)];dx,Ax,Ex,Z=cN(N,mx,39);dy,Ay,Ey,_=cN(N,q,39);_Q,_,_,_=cN(N,mx,64);_R,_,_,_=cN(N,q,64)

  if dx!=dy or _Q==_R or mx==q or Z[16]!=__ or Z[17]!=_a or not all(_s(D[_t][0][r],Ax[r],Ay[r])and _s(D[_t][1][r],Ex[r],Ey[r])for r in R(18,24)):E+=1

  else:u+=1

 _f,G,T,_S=_i();s=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,__,_a);WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291));ao=int(u==8 and E==0 and _f==1 and T==1);L=set();J=[]

 for Q in _Y["trials"]:

  l=Q["trial"];O=bytes.fromhex(Q["seed"]);I=struct.unpack(">7I",hashlib.shake_256(O+b"r39-v51-smc-cv").digest(28));f=I[0]

  while((s0((f+0x40000000)&M)-s0(f))&M)!=0x087ff000:f=(f+0x9e3779b9)&M

  m=[0,0,I[6],*I[1:6],f,*WT[l&1],*s[8:12]];m[1]=(_a-Y(m[15])-m[10]-s0(m[2]))&M;m[0]=(__-Y(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+list(s[4:8]);a=[0]*8+list(s[:4])

  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-U(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M

  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-U(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M

  N=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);L.add(N);_,Ax,_,Z=cN(list(N),m,18);V=list(Z[:16]);_3=Ax[:3];h=int.from_bytes(O[:8],"big")|1;g=[]

  for _ in R(5):h=(h+0x9e3779b97f4a7c15)&M6;z=((h^(h>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;g.append((z^(z>>31))&M)

  for k in R(5):V[3+k]=_Z((g[k]-Y(g[k-2]if k>=2 else(Z[16]if k==0 else Z[17]))-Z[11+k]-V[2+k])&M)

  C=list(V)+[0]*7

  for i in R(16,23):C[i]=(Y(C[i-2])+C[i-7]+s0(C[i-15])+C[i-16])&M

  w=int(C[16:18]==[__,_a]and C[18:23]==g and _3==cN(list(N),V,3)[1]);_W={"disj_630":630,"wit8_ok":u,"wit8_fail":E,"r1820_e20_ok":G,"exact_36c_ok":_f,"smc16_match_ok":T,"smc16_diff_b":_S,"s0_bij_ok":w,"distinct_live_cvs":1}if l==0 else {"ok":int(ao and w),"bij":w};J.append({"trial":l,"message_a_hex":None,"message_b_hex":None,"observations":_W})

 J[0]["observations"]["distinct_live_cvs"]=len(L);sys.stdout.write(json.dumps({"schema_version":1,"trials":J},separators=(",",":")))
if __name__=="__main__":_I()
