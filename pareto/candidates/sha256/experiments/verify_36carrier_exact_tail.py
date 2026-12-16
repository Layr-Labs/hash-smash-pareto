import base64 as b6,hashlib as hl,json,lzma,math,struct as st,sys
from fractions import Fraction as F
M=0xFFFFFFFF;M6=(1<<64)-1;R=range;P=[];n=2
Q0=st.unpack_from;Q1=enumerate;Q2=0xc0000000;Q3=R(32)
while len(P)<64:
 if all(n%d for d in P):P.append(n)
 n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];B=lzma.decompress(b6.b85decode('Yyc1d0RR90|NsC0{{R4h8KrcB+E}KE^TjEey)Y-D8j8ixM-E;0aM;puMg7g#@}7r?Kly)FA4+%v+!X)v5+Xc;+<a|%1Meyd{|m*ZRDH`TEC&}n7UG_rs7uEV;~&O{|Fc;t{A~CI#z?h8j&N9Y4oJdP!rDcHfA7^M5G<Rau`JrdAX{X0kRBq9TudluL13tQwYg;AQvv9$lM&M6!R|f9>rv2dT>kf>ufc^&OfpMN9JWDzraR&1qxVB+tms)F(S&8Id^;fD8Efd`Mig$#jC7GC0Hc9#hrkvAP`3{nyaCypk+Q!fQNh`8{s14-o0PS2`BKo5HpI4uB_DBXa=?Gl!?V%4A1#N2%LLowadG=eL%!qcCD(CWF6OF?>`XU@;-C!Qq6nBGIG2hCp4MqgzDDtJPJNtnk3-HV*Gx&#iMGU|poVHHVxRBo&)+GcOO6gl2iqiMy^QjUBARlN8$`QW1H&WBaZ`Hw(k!ZlN}*L^*9&6=CBA{p%05a3B_De$;HT4=jI>2PE`dwxAEm3vF_T^Ts;~c5quPu1;Yxx3jJ<7aUEfTa55gZ&^z{JnH)wcWiY<!kq0wA{dIAhdT#f+3AI;Bq@vzh&GL_NDy0n@qr0Ss+>8O$X`zYSRoUXVX7mzmU(Q{Y)m8(F{g|cvm8LQ8ddv9rIayTi$ET@-5!|-3Np26)mo!VX(A2;Z_D?Y*d`DtT-b}Nt$ep0slkFe!-8jAo)MLKwXk!7eLItf=bz7TOEk$qnUz-_Hx)t|IWCxWu4rTVV?w3qbxT~X^BHlTpg4*9|8;8MZw0`yCN4$t(rw!c}r*mYG54?26%pL+R?aQGH6^8PgNbD7T-S)XsP4R}CYxi=zsFMl}5`E4#$i*;%|+%__f(f#D&BHsf&BBM`1>rVF~FYlMC&?~@M;B3N&^xO8}1C&m5;{NRF1mTGJ%j-LB4Kf4@YF37Ng!VQ0kq&Z%$e4G6#*!q1Mj*r%(J@{ekUCSVUwLyH4fLHP;b(v&dd3NM0t*AfoeNT>H>hcZt*59(Lev^?-`AJ_?*w?^j&|RKceHvncrw*V9ehrNebkfX*mckcf^#EF0Bl~e>T+r_yGJqo?0XZgRNx&NlPkG9uj`l{<WQqLYWfd7TxHqg7et5z$jYNi`CbbFJ+X<%??Lqj!k)FaFApP9kn_&|f=Hocgt6v;EM<P(4^pwebOtFTq@oHIXirfwdZ)Z#KPkMA6s8`^<#U;@9^Arl2B`DXFo~SrzX-Cv)Gngtg>wAKu$`FsSKp6*G>7!hhJ~g9%ft()D3=;k1Di7DxjZNRe}N&u?yB}!p$->O;CI@eMX(rBSjAMX_%<1OifrMnah3%qSyT^v9P8P&hal8zA&lwQZnJa81Z9h5imS9zF}bF2Qg81@bSfGthyz>2B&)TS?4(rnqyk{QW`R||2ozrjE4@rVy4{SIEyz7|u2t92l5V%{nX?cO9Jl$AO?=-C`12QX*5r%;gS=^Q-o9rL#wHEC4oli@gnAQcUR2d{<cL$_l%Z8tVTr2ekaQqXMafcF?}J(QO+M-?bF0g}?VA?yNuFH0o~Ja$bCbV+IVy1|+y)gv*RaR0(oH3``K=o;RKw;Z6RcB+WZLJ$yEDPgNpok|0P(J=AZ3gV`fd2p?z))Y28w^M+`$m`4%oKWX1Bvfs|8QLa8xLR^G<x1<Rn6Gq%87>z^o@L)sJw?z9xzr90I3lG7YXV@q_~V)_C=d-C{_XHl4j&U7Pa`_%?mB`QC;?(}n;YSkNI{H>tNEaU^=k`KU+GaZDJHJcX?Yi|X}vE2nt=R~M%(N!UsMa@Hh3k!F%muDIUtju1y!yVqxticmD{AFb0_4E94WBRjatBCNyJ@1YU!eYvxOZeqlY-~P@JZra2q+_&#>u}t$w_rF#iFoXvetNd!my#+=sZ&GTRjRfpIltO~0=^Y6i%4)h5#00`*a}mJ{ynC%|<JmDW++Cn1sUUwA5COE^V1X6%%~k1JYR-B^HfO)ZQR2q&QYwh_wn@i64Fm?~(<R|O??y7>(<WxU0HjhwRYd@_4={vH2%_ohvvk*-YNewOe7S)A(b3e@hc6okFYgC~U+2maO?<CI7p;%P$A|hp_ufZ^1|lzLuZcdcdW3OwseKJfyh<9TzXV@WD&sG!Re^|NaY0kxXSN57TPA7Z@ywQAvw42=%w58)3hmvgPL^eUd-(YY`sD}uCqk%nZNlMVW*y@3+3dOZ10Wuq8ge3bm53PDc0F4}E+2)WkhQLcJx<XzF1sU$BI}+&^C|UW)9_F*%7bMRb*K-Lu3IYIO%Pa6EcSmS?Yls<hRsX5PbK{z9$gXj(0GHNz7n2n(`txiSm>PJqjDGNjrdf|mHR8qK?u`V1xhh_stpz}4aU!Ie;?w+N7O#d2=<k$#H9btTIMGP{jt5S`)2(=Q2bm#Z=1HH4^HVv)=zR9BY5@xlJXM_jg3br5}FcXKhj#4r#rI~nf4YNU;QiCAM=i`F{Xa8J$Sba!1DS(1@;M_{qOx`@YYP9oTo(1>5FyyvM|D?E7hOvL*D>Q#4_Eectoe$b3GC3*Tw05-bx47rh<JZ70Oylw)89)@<ZPPF1x>8Kf3L;<-*OvPyEzv^4v3;TaP-b|3feCJ6b_4oyWTJvJSuNd?k~<R66U+Aq2(v6rcCKn(;RMpzixveVFqcN8J8*RW6Qo;;o6loNV1j2L9Qj+sUCGmCQ-YFk*$5$1LWYiwZh>43Pt<fBvNkZ{M$w*U|@HD^jQ2Twz6sKIiEE*FG*|F&HD>i|0de;@x&8KN-GmowZv|V3XDV@}z(O'))
W,S,R1,C1=B[:784],B[784:2576],Q0(">12Q",B,2576),Q0(">96B",B,2672);_q=(0,)*8+((1<<30),0xf7801000,Q2,0x0601dcd4,0xffefe800,0,0,0);__,_a=0xbca1c321,0x71e9ba98;X=lambda x,k:((x>>k)|(x<<(32-k)))&M;S0=lambda x:X(x,2)^X(x,13)^X(x,22);U=lambda x:X(x,6)^X(x,11)^X(x,25);s0=lambda x:X(x,7)^X(x,18)^(x>>3);Y=lambda x:X(x,17)^X(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);BL={1<<k:k for k in Q3}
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
 tg={((1<<31)-d)&M:(t,d)for t,ds in((0,(0x2000be60,0xe000be60)),(1,(0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0)),(2,(0x20013e60,0xe0013e60)))for d in ds};wc={k:0 for k in tg};u=0
 for(e,sh),q in h.items():
  ms=Y(e);bt=[j for j in Q3 if(ms>>j)&1];m,w=_k(sum(((_0[i]>>j)&1)<<x for x,j in Q1(bt))for i in R(16));l=1<<(16-len(m));u+=q*l*(1<<len(m));E=sum(((sh>>j)&1)<<x for x,j in Q1(bt));C=sum(1<<j for j in bt);G=[2<<j for j in bt]
  for s in w:
   y=E^s;f=C
   while y:v=y&-y;f-=G[BL[v]];y^=v
   f&=M
   if f in wc:wc[f]+=q*l
 return int(u==(1<<32)and all({wc[k]for k,(tr,_)in tg.items()if tr==ti}=={cn}for ti,cn in((0,1<<24),(1,8913152),(2,1<<23))))
def _i():
 v0=Q0(">BB8I16I",W,0);N,mx=list(v0[2:10]),list(v0[10:26]);my=[(mx[i]+_q[i])&M for i in R(16)];_,w,Ex,Z=cN(N,mx,39);_,Ay,Ey,Wy=cN(N,my,39);_O=int(w[14:18]==[0xbd4f5653,0x269f8f4f,0xcc8fd4cb,0xce7b54b4]and Ay[14:17]==[0xfd4b5673,0x36998e6f,0xc98ed4cb]and Ay[17]==w[17]and Ex[15:18]==[0xd2c3ec33,0x9776869e,0x771adf7e]and Ey[15:18]==[0xc2c3ec33,0x9776879e,0xf798437f]and[(Wy[r]-Z[r])&M for r in R(16,39)]==[0xf7801000,Q2]+6*[0]+[0x03010000,0,(1<<30)]+[0]*12);d6=sum(any(_r(o[i][0][r],o[j][0][r])or _r(o[i][1][r],o[j][1][r])for r in R(18,24))for i in R(36)for j in R(i+1,36));_N=int(all(any(c[0]==u[0]and c[1]==u[1]and c[2]==u[2][5]for u in o)for c in D));_F=[i for i in Q3 if(0x818edc63>>i)&1];_v=(1<<19)|(1<<5);E=0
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
  l=Q["trial"];O=bytes.fromhex(Q["seed"]);I=st.unpack(">7I",hl.shake_256(O+b"r39-v51-smc-cv").digest(28));f=I[0]
  while((s0((f+(1<<30))&M)-s0(f))&M)!=0x087ff000:f=(f+0x9e3779b9)&M
  m=[0,0,I[6],*I[1:6],f,*WT[l&1],*s[8:12]];m[1]=(_a-Y(m[15])-m[10]-s0(m[2]))&M;m[0]=(__-Y(m[14])-m[9]-s0(m[1]))&M;e=[0]*12+list(s[4:8]);a=[0]*8+list(s[:4])
  for t in R(11,7,-1):e[t]=(e[t+4]-a[t]-U(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  for t in R(7,-1,-1):t2=(S0(a[t+3])+mj(a[t+3],a[t+2],a[t+1]))&M;t1=(a[t+4]-t2)&M;a[t]=(e[t+4]-t1)&M;e[t]=(t1-U(e[t+3])-ch(e[t+3],e[t+2],e[t+1])-K[t]-m[t])&M
  N=(a[3],a[2],a[1],a[0],e[3],e[2],e[1],e[0]);L.add(N);_,Ax,_,Z=cN(list(N),m,18);V=list(Z[:16]);_3=Ax[:3];h=int.from_bytes(O[:8],"big")|1;g=[]
  for _ in R(5):h=(h+0x9e3779b97f4a7c15)&M6;z=((h^(h>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;g.append((z^(z>>31))&M)
  for k in R(5):V[3+k]=_Z((g[k]-Y(g[k-2]if k>=2 else(Z[16]if k==0 else Z[17]))-Z[11+k]-V[2+k])&M)
  C=list(V)+[0]*7
  for i in R(16,23):C[i]=(Y(C[i-2])+C[i-7]+s0(C[i-15])+C[i-16])&M
  w=int(C[16:18]==[__,_a]and C[18:23]==g and _3==cN(list(N),V,3)[1]);_W={"disj_630":630,"wit8_ok":u,"wit8_fail":E,"r1820_e20_ok":G,"exact_36c_ok":_f,"smc16_match_ok":T,"smc16_diff_b":_S,"s0_bij_ok":w,"distinct_live_cvs":1}if l==0 else{"ok":int(ao and w),"bij":w};J.append({"trial":l,"message_a_hex":None,"message_b_hex":None,"observations":_W})
 J[0]["observations"]["distinct_live_cvs"]=len(L);sys.stdout.write(json.dumps({"schema_version":1,"trials":J},separators=(",",":")))
_I()
