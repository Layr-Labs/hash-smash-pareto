import base64,hashlib,json,lzma,math,struct,sys
from fractions import Fraction as F
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;P=[];n=2
while len(P)<64:
 if all(n%d for d in P):P.append(n)
 n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0n(PJY4_)fFFt^={14_CW-=PB1*+GJ*V0ImMHo#;nOO;(JJ=a9qzymH~ctxKi!g&J)ZHpvEN9EtTfh!;;jRRRcpWX4yyOPjSu<Nr=~V*SI!{!O^-dNktx1I{8|7wu4b(Flk?7XFr<fS0xsi#8hR%~P_u3^3mK?Li-Ehp&B{VOg-dOnwQn)HM>Nu_gU&0sb><PoA5Ll}*&tS7OlngDXx%Bh^!wM4$}3Q6XVxc2gZ;Ebi3DdpZuHd63|6S=4dOND{S+qK#&6NMu>?}qj;7QX5{+O6IXmM)4~VbQ-HIuIF5@Dejg0!Tju=kt%#a%XJT~pJ@yc4?dH{iv?*Gwz<CQ!kHeVk4OclDZSedg^nVZGjDT{=h9cVf>#bfQirTY7#dqwKac$~7AjvQj^*95R34CV}3OU$JM5=N=1@Jao#<l4aaBl3;lEECdJUGzm}{67JNtI$;pk!`SUwzL08QjEW_VLI?$Lz(gZI$Jn)qjr)7!Zv@p7>TdD#2-%X-qE#o`$!dehhgZG)kk(^TWXUySv?Ony~ucthSj93Vd7E94^zAt@B8+r{4?j3H&qgJ{Ey3LI>7!ZelCYKykl?Rxl7KeIh$YNArxHfX+uH(ILZ^DY<&#uwnE}GK)93?-uJ<kV7Y{Wl`~wdGz4hLC@eW47-&~J8%WvpGHT#Lihr?wb85)prSsCx;Vt=1sF(>y1>^pRY|2?$Z$Rf|DPRp3P>}VIf@A(0o*3n<{Tj5m?+YkW5LDH^-*}Q@xdA-4egB<$X7)G5XAWtMVXrO`+A)Q&6z`xRk3!GYR_9AsBs`f0$0x_G7C~v9(mM~zQgfX%e0f$UAO}V|M#L;W3CIs)C$Gq8-f0V`7a5YM%!ie<DZM1B53gE_+%^TI{QbA)(58Gm{<m0q0bi~YLLy|&PJS}jc+)7EYFA3RYFjeV6qT#2XY2;F<5<}V7{82b4Qk1~rG2N^LYS@Aif%(+WKK@X6=$^W)&=sY>;*I-ltBX&3BQjuxY?ha<wM~|o$1|#&4puN@){?6{m6$u|B4%x8(BkT;rH9%Y7n=Z)av9<iSO)-<kR)yrKX3{!3XflP)fELR_pWu<aV3p{tPKvXx<X#`kq@@7l<YZw+&Jr(u+|%^_4aDt|-BoK}vs4D+lY?QSn9NMA=X&!c2BlxWF*f_cd7RkCGXcGZ0bvabjf>xEx|LZ7(}61#?(M2QQ#}d-nVA(AUyp;+BfO2x}_L7ZE<@`keZ(FxM2|kf5s+I~~jb-tSrH&TNK?tuL_2u_3GM7@tigYWQm=O<DOF=bLo?&0An2+|zXrGL;(dmV9f@QO7E+K6_EzPP}z8k!7Tcm8Ni#yFV<5hO8N3Q=+P98NVFJoxg}v>&1u>_pGVJT?BNCa&>^PR~G!1`H^dq+O3%4xQq*+zvodcGhu(As;LG15CIc+N`P<`M-6La&Vb+)(&HM-mUl5=Co{AtjsSW1P$T4`^3SlVC^<}e=eX}%Df+KV+>Hxz$Sp+@nBaUa&MmL<W#Z<zz60NEP@;U`WM+h1z8?r}tml~bls3)<rfOcWP*%LU)OG))x}NW`fKnq^+GQ3_{e@!y%&bg9G*5gXwmB@5y+^WRzG~mwQ(=|8@iZJRwKXoLUgT_G=)d~)4Lmav(KurVXbxpjb|c2T&08z4+_hVO?y3UE3^c5hK;f@{s@ZyZlDRC4+jvqDH{-Bk@vgnkZ$IH1-x?+3+={D5VD1G(kOE?Sweq6kM0}8^*@a941!?+h_HL^KN-y}u`-HmWv0(Y0M{MH!X&&`{Z&~SdCSWm-5mgEPyPaqP)Yd**K?_yB#3IMt`3}Exz}ehrE;|SlF{w=ozo4-j=+>`0?zDNZrOh>)3Zc+6<w>UK1vWvk``flPIMLJl!qN{DJ61~L3Ib~zi!2S*#5tpSYn^?QvnRLsSX|xa5{hfm4RD)3eI_SiYOS}PT*p5RbR{5KyD4#VYh_H7J4%!>5sBL>5xJrtW3>h%G|^>(@f8%e0MfRCzouUg&(qSAQoAgMgJYlSrCICF#jnwbP}%M!b$Cf1*3stMwK^5;6nm}dQOH>W8M1fMyd4(mTGtg_T%fFy7NfU|?&}rL<ouV@YFh68xm5_8S}hw%K%ppyat8wUwD-#Q9%*UI^WrWbD)8O^kJXBkzld0-UYSXcS!6_ULc|kh!A@#i&8-|GMQ@laF6?EnEt#f1NGkMUIA96z`&d<aSMKhWARu=nZ%E`i@~7vF;DGMPEZ%jJM$Yj$iZ}V)>y93E#f?&Bd&WZT3uF9AuF_bnJI?tzp^#R~^*7lCwb>%qeX%%?!%AkA|8iY;_u7sjj5pE97WoN}KPDa$wmpQk%HC1|I%g{a`Iy}pe{gU$$}1AkfgSO@ON88>wFj*F{6;vQ_aS5~m9pL1#VeeB1R}Nl_2xGXo6{tyn3Ip!yUVv8@)HSq0@MpK_!B$X6%ECR3p#E=jK6ZnXJ|M168i`{OSDnoSZ{4h5yCkCCD)QJ3H&5ZeJ-A;3n#wdBdA{U|L)%3Zamu@*H)r5^b4{(WT-IDFNQoqg`+^0)J12I2*ny2JxanzIfqk```#zl)N`U;Z2e0^H3+;vl>A&y?<cv|>^mL{uFTv{ZzF;~)vF#yD<{4S-OZiOJF^izLi#)cd9q|0U}ommx`*PDq|!vFay`T6?m^rBe;n8anx*Z<w1w?x0N)@Qp0(uF?^}~)h4Kaas=h()J@%UWgd1R#Qb*;-E2k?(qJVsJ4w%DjvhQPp7?DP&kFID=Mci)49j;IR8eZfIc!FgW9@!WgM~p)Ds02>T31?2;x9R}j7r|zED^WEQM7O%}Io%}74j#jWWi@wsM3cL<;t|JRlK`#H$K}mV7#|a6$ZALk4C%SN_GtegC^(>iaGj<mRT~6xb3G<rZg=iae7j1ckx>b7K3&#f=4eCAlm2UWYq(WVEU>D+{~9SIH$|Q0W!Ip)p%0^+TTSLE*&DEXuTpBRHDiVNv*DnYQoO?*z*wa?!n}iXzJ0`wJ6XUn7BIWz;l6xPA-)4Lb8Ph4g{A-i9Lo*z5>MnO00Gz%&=mjxe^#LzvBYQl0ssI200dcD'))
W,S,R1,C1=B[:784],B[784:2576],struct.unpack_from(">12Q",B,2576),struct.unpack_from(">96B",B,2672);_m=(0,)*8+(0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);X,Y=0xbca1c321,0x71e9ba98;Q= lambda x,k:((x>>k)|(x<<(32-k)))&M;S0= lambda x:Q(x,2)^Q(x,13)^Q(x,22);S1= lambda x:Q(x,6)^Q(x,11)^Q(x,25);s0= lambda x:Q(x,7)^Q(x,18)^(x>>3);T= lambda x:Q(x,17)^Q(x,19)^(x>>10);ch= lambda x,y,z:(x&y)^((~x&M)&z);mj= lambda x,y,z:(x&y)^(x&z)^(y&z);BL={1<<k:k for k in R(32)}
def cN(v,m,nr):
 w=list(m)+[0]*(nr-16)
 for i in R(16,nr):w[i]=(T(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=v;A=[];E=[]
 for r in R(nr):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M;A.append(a);E.append(e)
 return[(i+u)&M for i,u in zip(v,(a,b,c,d,e,f,g,h))],A,E,w
cl=[s0(1<<j)for j in R(32)];V=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
for c in R(32):
 p=next(r for r in R(c,32)if(V[r]>>c)&1);V[c],V[p]=V[p],V[c]
 for r in R(32):
  if r!=c and((V[r]>>c)&1):V[r]^=V[c]
IC=[sum(1<<i for i in R(32)if(V[i]>>(32+j))&1)for j in R(32)]
def _U(y):
 x=0
 while y:l=y&-y;x^=IC[BL[l]];y^=l
 return x
_o= lambda c,x,y:((x^y)==c[2])and((x&c[0])==c[1]);_n= lambda a,b:bool(((a[0]&b[0])&(a[1]^b[1]))or((a[0]&b[0])&((a[1]^a[2])^(b[1]^b[2])))or(a[2]!=b[2]));A=((1<<30,1<<30,1<<30),(0xc0000000,1<<31,0xc0000000),(0xc0000000,0,0xc0000000));E8=((0x80839d01,1<<17,0),(0x80839d01,0x30000,0));E9=(0x80020,1<<19,0x80020);G=(0,0,0);E0=((0x3010000,0x3010000,0x3010000),(0x7010000,0x5010000,0x7010000),(0x3030000,0x3020000,0x3030000),(0x7030000,0x5020000,0x7030000));E2=(A[0],A[2],A[1]);E3=((1<<30,0,0),G);D=[({18:A[C1[6*i]],19:G,20:G,21:G,22:G,23:G},{18:E8[C1[6*i+1]],19:E9,20:E0[C1[6*i+2]],21:G,22:E2[C1[6*i+3]],23:E3[C1[6*i+4]]},C1[6*i+5])for i in R(16)];o=[({18:A[a],19:G,20:G,21:G,22:G,23:G},{18:E8[b],19:E9,20:E0[c],21:G,22:E2[d],23:E3[0 if d<2 else 1]},(a,c,d,b,0 if d<2 else 1,1 if a==0 else 0))for a in R(3)for c,b in((0,0),(1,0),(2,1),(3,1))for d in R(3)]
def _f(cs):
 bs=[]
 for v in cs:
  for b in bs:
   if(v^b)<v:v^=b
  if v:bs.append(v);bs.sort(reverse=True)
 sp=[0]
 for b in bs:sp+=[s^b for s in sp]
 return bs,sp
def _H():
 _V=[T(1<<i)for i in R(16)];_j={}
 for hi in R(65536):dx=(((hi+0x0301)&0xFFFF)^hi)<<16;ms=T(dx);k=(dx,T(hi<<16)&ms);_j[k]=_j.get(k,0)+1
 tg={(0x80000000-d)&M:(t,d)for t,ds in((0,(0x2000be60,0xe000be60)),(1,(0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0)),(2,(0x20013e60,0xe0013e60)))for d in ds};wc={k:0 for k in tg};_z=0
 for(dx,sh),mu in _j.items():
  ms=T(dx);bt=[j for j in R(32)if(ms>>j)&1];bs,sp=_f(sum(((_V[i]>>j)&1)<<x for x,j in enumerate(bt))for i in R(16));nm=1<<(16-len(bs));_z+=mu*nm*(1<<len(bs));sv=sum(((sh>>j)&1)<<x for x,j in enumerate(bt));bm=sum(1<<j for j in bt);wt=[2<<j for j in bt]
  for s in sp:
   y=sv^s;df=bm
   while y:lb=y&-y;df-=wt[BL[lb]];y^=lb
   df&=M
   if df in wc:wc[df]+=mu*nm
 return int(_z==(1<<32)and all({wc[k]for k,(tr,_)in tg.items()if tr==ti}=={cn}for ti,cn in((0,1<<24),(1,8913152),(2,1<<23))))
def _d():
 v0=struct.unpack_from(">BB8I16I",W,0);J,mx=list(v0[2:10]),list(v0[10:26]);my=[(mx[i]+_m[i])&M for i in R(16)];_,Ax,Ex,U=cN(J,mx,39);_,Ay,Ey,Wy=cN(J,my,39);_J=int(Ax[14:18]==[0xbd4f5653,0x269f8f4f,0xcc8fd4cb,0xce7b54b4]and Ay[14:17]==[0xfd4b5673,0x36998e6f,0xc98ed4cb]and Ay[17]==Ax[17]and Ex[15:18]==[0xd2c3ec33,0x9776869e,0x771adf7e]and Ey[15:18]==[0xc2c3ec33,0x9776879e,0xf798437f]and[(Wy[r]-U[r])&M for r in R(16,39)]==[0xf7801000,0xc0000000]+6*[0]+[0x03010000,0,0x40000000]+[0]*12);d6=sum(any(_n(o[i][0][r],o[j][0][r])or _n(o[i][1][r],o[j][1][r])for r in R(18,24))for i in R(36)for j in R(i+1,36));_I=int(all(any(c[0]==u[0]and c[1]==u[1]and c[2]==u[2][5]for u in o)for c in D));_B=[i for i in R(32)if(0x818edc63>>i)&1];_r=(1<<19)|(1<<5);_v=0
 for m in R(1<<len(_B)):
  H=sum(((m>>k)&1)<<j for k,j in enumerate(_B))
  if((H>>19)&1)and not((H>>5)&1)and((0x100+S1(H^0x00080020)-S1(H)+ch(H^0x00080020,_r,Ey[17])-ch(H,_r,Ex[17]))&M)==0:_v+=1
 _W=[S1(1<<i)for i in R(32)];_a={}
 for c in R(4):
  _s,_t,_0=E0[c];Z=[j for j in R(32)if(_s>>j)&1]
  for d in R(3):
   _e,L,_g=E2[d];_i=[j for j in R(32)if(_e>>j)&1];_A=[j for j in R(32)if(_g>>j)&1];sb=[j for j in R(32)if(S1(_g)>>j)&1];_P=[1<<j for j in _i]+[1<<j for j in Z]+[sum(((_W[i]>>j)&1)<<i for i in R(32))for j in sb];_,sp=_f(sum(((f>>i)&1)<<k for k,f in enumerate(_P))for i in R(32));n1,n2=len(_i),len(Z);_C=sum(((L>>j)&1)<<x for x,j in enumerate(_i));__={}
   for vc in sp:
    if(vc&((1<<n1)-1))==_C:O=(vc>>n1)&((1<<n2)-1);_q=sum((1-2*(((vc>>(n1+n2))>>x)&1))<<j for x,j in enumerate(sb))&M;__.setdefault(O,{});__[O][_q]=__[O].get(_q,0)+1
   ab=[j for j in R(32)if(((1<<19)|(1<<5)|_s|_e)>>j)&1];vs=set()
   for t2 in R(4):
    eb=_t|(t2<<30);fb=(_t^_0)|(t2<<30);gd=0
    for _Q in R(1<<len(ab)):
     q=sum(((_Q>>i)&1)<<j for i,j in enumerate(ab));_K=(-(1<<19)if not((q>>19)&1)else 0)+((1<<5)if not((q>>5)&1)else 0)+sum((((fb>>j)&1)-((eb>>j)&1))<<j for j in Z if(q>>j)&1)
     if _K&M:continue
     _O=sum(((((q>>j)&1)if(((L>>j)&1)^1)else((fb>>j)&1))-(((q>>j)&1)if((L>>j)&1)else((eb>>j)&1)))<<j for j in _A)
     for O,dm in __.items():gd+=dm.get((-(-(1<<19)+(1<<5)+_O+sum((((fb>>j)&1)-((eb>>j)&1))<<j for x,j in enumerate(Z)if not((O>>x)&1))))&M,0)
    vs.add(F(gd,(1<<len(ab))*len(sp))*F(1,1<<(2*len(_A))))
   if len(vs)!=1:return 0,0,0
   _a[(c,d)]=next(iter(vs))
 q=((1<<15,1<<21,1<<21),(1<<16,(1<<24,3),(1<<24,3)),(1<<17,1<<23,1<<23),(1<<18,1<<25,1<<24));_w=0
 for x0 in(0,1):
  for x1 in(0,1):
   _X=T((1<<30)if x0==0 else(0xc0000000))
   for ms in R(64):sx=sum(((ms>>k)&1)<<j for k,j in enumerate((11,12,13,14,20,21)));sy=sx^_X;_w+=int(((sy&0x7800)-(sx&0x7800)==0x1800)and((sy&0x300000)-(sx&0x300000)==0x100000))
 I=F(_w,256);_l=sum(F(R1[3*c+a],1<<96)*_a[(c,d)]for _,_,(a,c,d,_,_,_)in o);_S,_F,_G=_l*F(1,256)*I,_l*F(34817,1<<24)*I,_l*F(1,512)*I;_b=int(_J and d6==630 and _I and _v==4 and all(_a[(c,d)]==(F(v[1],v[0])if isinstance(v,tuple)else F(1,v))for c,rw in enumerate(q)for d,v in enumerate(rw))and _H()and I==F(9,128)and _S==F(3701071975710601917,1<<136)and _F==F(128860222978316026944189,1<<152)and _G==F(3701071975710601917,1<<137));_x=sum(F(R1[3*u[2][1]+u[2][0]],1<<96)*_a[(u[2][1],u[2][2])]for u in o if any(c[0]==u[0]and c[1]==u[1]and c[2]==u[2][5]for c in D));_u=math.log2(float(_x*F(1,256)*I));_y=math.log2(sum(sum(struct.unpack_from(">64f",S,m*256))/64.0 for m in R(4))/4.0);_E=math.log2(float(_x*(F(2,3)*F(34817,1<<24)+F(1,3)*F(1,512))*I));_Z=math.log2(sum(sum(struct.unpack_from(">64f",S,(4+m)*256))/64.0 for m in R(3))/3.0);return _b,int(abs(_u-_y)<0.004 and abs(_E-_Z)<0.004),round(abs(_u-_y),6)
def _D():
 _T=json.loads(sys.stdin.read());wc=wf=0
 for ix in R(8):
  v=struct.unpack_from(">BB8I16I",W,ix*98);_p,J,mx=v[1],list(v[2:10]),list(v[10:26]);my=[(mx[i]+_m[i])&M for i in R(16)];dx,Ax,Ex,U=cN(J,mx,39);dy,Ay,Ey,_=cN(J,my,39);_L,_,_,_=cN(J,mx,64);_M,_,_,_=cN(J,my,64)
  if dx!=dy or _L==_M or mx==my or U[16]!=X or U[17]!=Y or not all(_o(D[_p][0][r],Ax[r],Ay[r])and _o(D[_p][1][r],Ex[r],Ey[r])for r in R(18,24)):wf+=1
  else:wc+=1
 _b,N,_N=_d();CO=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4,0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c,X,Y);WT=((3169594914,3389004381,3064493760),(2677141204,3309451346,4142429291));ao=int(wc==8 and wf==0 and _b==1 and N==1);sn=set();_k=[]
 for it in _T["trials"]:
  ti=it["trial"];sd=bytes.fromhex(it["seed"]);r7=struct.unpack(">7I",hashlib.shake_256(sd+b"r39-v51-smc-cv").digest(28));w8=r7[0]
  while((s0((w8+0x40000000)&M)-s0(w8))&M)!=0x087ff000:w8=(w8+0x9e3779b9)&M
  m=[0,0,r7[6],*r7[1:6],w8,*WT[ti&1],*CO[8:12]];m[1]=(Y-T(m[15])-m[10]-s0(m[2]))&M;m[0]=(X-T(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+list(CO[4:8]);a=[0]*8+list(CO[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-S1(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  J=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);sn.add(J);_,Ax,_,U=cN(list(J),m,18);O=list(U[:16]);_Y=Ax[:3];st=int.from_bytes(sd[:8],"big")|1;_c=[]
  for _ in R(5):st=(st+0x9e3779b97f4a7c15)&M6;z=((st^(st>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;_c.append((z^(z>>31))&M)
  for k in R(5):O[3+k]=_U((_c[k]-T(_c[k-2]if k>=2 else(U[16]if k==0 else U[17]))-U[11+k]-O[2+k])&M)
  C=list(O)+[0]*7
  for i in R(16,23):C[i]=(T(C[i-2])+C[i-7]+s0(C[i-15])+C[i-16])&M
  _h=int(C[16:18]==[X,Y]and C[18:23]==_c and _Y==cN(list(J),O,3)[1]);_R={"disj_630":630,"wit8_ok":wc,"wit8_fail":wf,"exact_36c_ok":_b,"smc16_match_ok":N,"smc16_diff_b":_N,"s0_bij_ok":_h,"distinct_live_cvs":1}if ti==0 else {"ok":int(ao and _h),"bij":_h};_k.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":_R})
 _k[0]["observations"]["distinct_live_cvs"]=len(sn);sys.stdout.write(json.dumps({"schema_version":1,"trials":_k},separators=(",",":")))
if __name__=="__main__":_D()
