"""Double-Claw v5.0.1 zero-addr-mem E2E verifier."""
import base64,hashlib,json,lzma,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;M8=(1<<256)-1;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0)6SZe0K~f>rsz%2AV)#>oiPUYI;sh$fRNflDY^dfKg-jSXr(CVB;QX9gS@OGfVv%o?~mPoGKymQjmMyeuSFAK&f0`r3*!Yxd(nbj${i3I3+|g;(#lGedejn5IlW=a7LdARYD1Y7t$miP<xj`e)*W=f7`c=>8iqwIuH&N@O#WQPqfV2~vj|u;tVOJ`(LToG(+f*YtYPV#Zqf^g09S9+LI1zAHE|*&vT{rrq=f3FgNFD9ygS!@rGrR=tKuvef&?&tX`KEe_4s-?JMo6CSGNo<So}H?tQ(nJZRjA$^N7g9{BEtLgQofsX^td1eyUkd0KBTe|AUGPM5R0qYE-`=Bq(Qq0xs$(5Q@0l!XcZIIQKVz)QMXx(3!s6S|ouBK&|z_XsVmUWG9DT=CPCT<@Czj9g;;#(9`#W&B3$Mo0+rc^<hk5V#n#|0DvG9DXeZaB8?9a6&mc(f!2(}X`mSETX~P0AhN+&tDS`2@T=m5Q2uvktD!>%!qk`_BXKvh)M@J9<y@N)oI_oEI^@1=ff;Bz}{3L?s~1f{6~9HE1?BTZ2=@ssf66L4%}5ggp54p2RE^R%%ahSWCD!)gvQ9IEI9Zw%Ss`$f+y6Q4XHvqkf<cjWI3wsdp(#Zb6YA9noUsOzsC7zX<(qzJHjH<kC2Clv8|5rbZnKOv<F4pc8KWADpCOqL&*RW8uspIxLp-{%vh^tlvqBYBBa=6+Z_&tIz%Cjft8=NDmm=)6+?I=~S4(XZl3Sj1BS$>E}Fa>Lx79rM1<dX3GGMDD=)T4^-&uG&p#f|5w6Dqqp$yNw$4<%+v}b%K_ls6*e8Ei(W~EJ09h9uLpm9DSAxfX<l#7hjXrGESQV&8UAT)<-FALCn3mz;1gt)9-EyE%d|H4cp5=xsgTPPpmr<7K{NYWKac!%RPUoupZd(0G#o=4QSH&@Zt7omaxwJA%nYZ;H*^-3UHRd&b%G@=fQ#qJrM_KIsizNss##U~T@p!d<LgHhx7H^o>N~#m9@9rsFu##Qx?ZjI=hmdHtMhTqyZ}x~?1s;%AHYcAhXNVDz7#5EM{>^haA+6giqP@$2tcP=C0hn7CSL0IN*g%FTdea>*d!VIdKo?e9kWY0IWYEsZu0{o40ZNIf5|>6y%q^NII4OQep!^}kfI_O@FSDq6b+V!sPDbst$sRD?mY|`B>Tsbs8$RqIDu@7I`#`RRhuhgwTkALqqz_IeoeL9>|u?bvCyh*;QD{&;_&F!L6L@apocJ`rZIwrakgrXkrk1EcQ;kCyb(o%9MfadIjOUDB-F()f4`s%S@WiGrM-kIm)g8%dXlJ9V7&|P`~b(hZf`D#iUUF>%d{IyN+&vw3+t<8CEmqJjG0*<`Rcp9xaO(hE+a5?8MKC!TwW8VWfMW$EDr+}l>op>U~*%-#~I|!?JOJyB+x|KVn!cIf5Vh;1bK_LXIl&)ViFy6K85&qnl!6SsSlr6e96g*%%$N=9ZTJYhNDizQ!t+Fc02F@;VAe@n{^R;5X1AB0}c)>dMi13QrI?FE`Id;-IbK7=a6qY1_lUx<>SJ6^ecP>W6GI+i}P^k*T@<drR<^$92IJULBK<W8;K8xT+Pzy#Sb4lwP_q3a}mW{LB5;PXQPNKc^3JS5#sYiAS;umvCN6vB~H!6Dhd@YcJH;WCrX*u-H*+>9IE;ijSjW70DzC_Xu<91I8TG^@4Fkybv~ST7E5~C(7!!r_*kxuQ^&1a+Ho?%IP7S<qQkfr8Y4~CR-2f4%N`HQ6L^%W=XphOQ@?-MkLbg`$|URZOUVaVzG{l(!WieumqZ%0f{H%_Q?<99mN;owM{tMhFkFAc`~Hk9K(#IBK9loDpJJ+{N>O&$W<>*-`r(WVnMn~3<(Mnkr-X~_SZQ-Ycvl3%0pOinuTUqJ3h)xQ|4glA(MPqs(*-0Z)EYzvQdUQZ(A^eP5%Ue{35hC<K{a&v=(0J_Fi2*L-eD9K`@3-8q}ZTO|1e4!-8uKj7;~#(Uw}AquK8$Fzd>Z7dT`#y$RnF0pn;f-73E{E(bBg=jx)Dw2=|Gh=j5gZPB%4GNS?Q=JWx{6ezS51*Zbpjksy4ZIL3y-N1TJiP5F+C{h1zRW#hB(00000#$|xLTK1Nl00D{()ENK(<B=~uvBYQl0ssI200dcD'))
U=struct.unpack_from(">94I",_B,0);B1,B2,CV,MX,CP,W10=list(U[:16]),list(U[16:32]),U[32:40],U[40:56],list(U[56:75]),U[75:94]
_P2=_B[376:];_da=struct.unpack_from("<556H",_P2,556);_db=struct.unpack_from("<556H",_P2,1668)
G2=tuple((_P2[i]>>2,(_P2[i]>>1)&1,_P2[i]&1,29+i-_da[i],29+i-_db[i])for i in R(556))
_oc=struct.unpack_from("<64H",_P2,2780);O2C0=tuple((x>>1,x&1)for x in _oc[:32]);O2C1=tuple((x>>1,x&1)for x in _oc[32:])
K7C0=((371,1),(382,0),(394,0),(406,0),(415,0),(437,0),(471,0));K7C1=((483,0),(494,0),(506,1),(518,0),(527,0),(549,0),(583,1))
U4B=[sum((M8<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];M16=(1<<4096)-1
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,R2M,R2V=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000;H0=H1=0;F0S=()
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
NF=[sum(1<<l for l in R(256)if(l>>k)&1)^M8 for k in R(8)]
PAT=[0x7ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13)for i in R(2048)]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S14,S15=s1(WP[2]),s1(WP[3]);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6B=(A6-S0(A5))&M;CW=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M;CA3=(CW-E7B)&M
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=wex(m,39);s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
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
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
k2i=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1))
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def rgp(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7];E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP);return mx,[(mx[i]+D16[i])&M for i in R(16)]
def vgp(cv,mx,my,et):
 if any(((my[i]-mx[i])&M)!=D16[i]for i in R(16)):return 0
 wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(cv),list(cv);A=[];E=[]
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r]);A.append(sx[0]);E.append(sx[4])
  if(r==17 and sy[0]!=sx[0])or(r==18 and(sy[4]!=sx[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
def ev_ru4(yb,ub,msk):
 n=list(yb)+list(ub)+[0]*556;k=29
 for op,ia,ib,a,b in G2:va=n[a]^msk if ia else n[a];vb=n[b]^msk if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 f0=f1=0
 for w,iv in K7C0:f0|=(n[w]^msk)if iv else n[w]
 for w,iv in K7C1:f1|=(n[w]^msk)if iv else n[w]
 return((f0^msk)|(f1^msk)),n[472]^msk,n[584]^msk,tuple(n[i]^msk if iv else n[i]for i,iv in O2C0),tuple(n[i]^msk if iv else n[i]for i,iv in O2C1)
def s15_ev(yb):
 s15,o0,o1,c0,c1=ev_ru4([sum(y<<(256*u)for u in R(16))for y in yb],U4B,M16);ms=[(s15>>(256*u))&M8 for u in R(16)];an=0
 for m in ms:an|=m
 return ms,an,o0,o1,c0,c1
def pick64(w,l2):
 x=(w>>32)&M if(l2>>5)&1 else w&M;x=(x>>16)&0xffff if(l2>>4)&1 else x&0xffff;x=(x>>8)&0xff if(l2>>3)&1 else x&0xff
 b2,b1,b0=(l2>>2)&1,(l2>>1)&1,l2&1;q=[((x>>(j+4))if b2 else(x>>j))&1 for j in R(4)]
 return(q[3]if b0 else q[2])if b1 else(q[1]if b0 else q[0])
fa=lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));bc=lambda b:M8 if(b&1)else 0
def cs1(cv,ce0,c9,cx0):
 c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5];p9=((c9>>9)&(c9>>10)&(c9>>11))&1;a9b=(((c9>>9)&0xf)+8)&0xf;a9e=int(a9b==15);S9=a9b+((ce0>>9)&0xf)
 p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&0xfff)+((ce0>>18)&0xfff);lo7=Sh&0x7f;pg=int(lo7>=126);hi5=(Sh>>7)&0x1f;slw=int(p9 or a9e or p18 or pg);ms=[]
 for k in R(8):
  af=(c9&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=bc(af>>6);ef=al+(ce0&0x3f);el=ef&0x3f;ce=bc(ef>>6)
  a0=[bc(al>>b)for b in R(6)]+[0]*24;e0=[bc(el>>b)for b in R(6)]+[0]*24
  for b in R(6,9):a0[b],cn=fa(NF[b-6],bc(c9>>b),cn);e0[b],ce=fa(a0[b],bc(ce0>>b),ce)
  cn9,ce9=cn,ce;cn13=(bc(c9>>12)|cn9)if p9 else bc(c9>>12)
  if not a9e:
   x9=cn9^ce9;g9=cn9&ce9;s0b=bc(S9);e0[9]=s0b^x9;k1=s0b&x9;s1b=bc(S9>>1);e0[10],k2=fa(s1b,g9,k1);s2b=bc(S9>>2);e0[11]=s2b^k2;k3=s2b&k2;s3b=bc(S9>>3);e0[12]=s3b^k3;ce13=bc(S9>>4)|(s3b&k3)
  else:
   na9=cn9^M8;ct=ce9
   for b in R(9,13):e0[b],ct=fa(na9,bc(ce0>>b),ct)
   ce13=ct
  cn,ce=cn13,ce13
  for b in R(13,18):
   a0[b],cn=fa(NF[b-10],bc(c9>>b),cn);sv,ce=fa(a0[b],bc(ce0>>b),ce)
   if b<=15:e0[b]=sv
  c18,e18=cn,ce
  if not p18:
   for b in R(22,27):a0[b]=bc(c9>>b)
  else:
   ck=c18
   for b in R(22,27):cb=bc(c9>>b);a0[b]=cb^ck;ck&=cb
  if not pg:
   for j in R(5):e0[25+j]=bc(hi5>>j)
  else:
   ek=(c18|e18)if(lo7&1)else(c18&e18)
   for j in R(5):hb=bc(hi5>>j);e0[25+j]=hb^ek;ek&=hb
  sa=([bc(((al>>2)^(c9>>22))>>b)^a0[b+13]for b in R(4)]+[a0[6]^a0[17]^a0[26]])if not p18 else[a0[b+2]^a0[b+13]^a0[b+22]for b in R(5)]
  se=[e0[b+6]^e0[b+11]^e0[b+25]for b in R(5)];Ks=(cx0+(ca1^(al&c01))+(cv[5]^(el&c45))-al)&M
  ls=[sa[0]^se[0]^bc(Ks),0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in R(1,4):ls[b],lc[b+1]=fa(sa[b],se[b],bc(Ks>>b))
  ls[4]=sa[4]^se[4]^bc(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3])
  ms.append((ls[0]^M8)&(x1^M8)&x2&(x3^M8)&x4)
 return ms,slw
def cls4(c2):
 h=(c2>>11)&0x7ffff;r0=(h-H0)&0x7ffff;r1=(h-H1)&0x7ffff
 if(r0&0x7f)==0 or(r1&0x7f)==0:return 5
 if(r0&7)==0 or(r0&0x78)==0x78:return 4
 return(2 if(r0&1)else 3)if(r0&8)else(0 if(r0&1)else 1)
def es2(blk,Cw,c2):
 a2b,Db,vm=blk;U=[0]*11;z=[0]*11;ct=cz=0
 for b in R(11):U[b],ct=fa(a2b[b],bc(Cw>>b),ct)
 SC=(Cw&0x7ff)+(c2&0x7ff)
 for b in R(11):z[b],cz=fa(Db[b],bc(SC>>b),cz)
 d11=Db[11];ncu=ct^M8;gd=d11&cz;td=d11^cz
 p=(d11|cz|ncu)if(SC>>11)&1 else(gd|(td&ncu));q=(gd|(td&ncu))if(SC>>11)&1 else(gd&ncu)
 u18=U[3]^U[7]^z[0];u19=U[4]^U[8]^z[1];u20=U[5]^U[9]^z[2];u21=U[10]^U[6]^z[3];t74=U[7]^z[4];t85=U[8]^z[5];t96=U[9]^z[6];p25=U[10]^z[7];n25=p25^M8
 p15=t74^U[5]^z[8];p16=t85^U[6]^z[9];p17=t96^U[7]^z[10];p22=U[1]^u18;p23=u19^U[2];p24=u20^U[3];pc8=u18^u21^U[4]^p25;pz4=U[0]^u21
 nu8=u18^M8;nu3=U[3]^M8;s22=U[8]^p25;n22=s22^M8;c2h=(c2>>11)&0x7ffff;np=p^M8;out=[]
 for hi in(0,1):
  r0h=(c2h-(H1 if hi else H0))&0x7ffff;dlh=r0h^((r0h-1)&0x7ffff)
  Rh=[0]*11+[(p if(r0h>>j)&1 else np)if(j==0 or((dlh>>j)&1))else bc(r0h>>j)for j in R(19)]
  q18,q19,q20,q21=Rh[18]^u18,Rh[19]^u19,Rh[20]^u20,Rh[21]^u21;c8=pc8^Rh[18];c9=(Rh[18]&u18)|(c8&q18);z9,c0=c9^q19,(Rh[19]&u19)|(c9&q19)
  z0,c1=c0^q20,(Rh[20]&u20)|(c0&q20);z1,c22=c1^q21,(Rh[21]&u21)|(c1&q21)
  P20=q18&q19;P21=P20&q20;P22=P21&q21;z9s=(z9,z9^q18);z0s=(z0,z0^P20);z1s=(z1,z1^P21);c2s=(c22,c22^P22);c8s=(c8,c8^M8)
  u50=p15^z9;u60=p16^z0;u70=p17^z1;c40=Rh[14]^(pz4^u70)
  for u14 in(0,1):
   c14=((c40^P21)^M8)if u14 else c40;c15=(Rh[14]|c14)if u14 else(Rh[14]&c14);u15=u50^q18 if u14 else u50;u16=u60^P20 if u14 else u60;u17=u70^P21 if u14 else u70
   z15,c16=fa(Rh[15],u15,c15);z16,c17=fa(Rh[16],u16,c16);z17,c18t=fa(Rh[17],u17,c17)
   u22,u23,u24=p22^z15,p23^z16,p24^z17;u11,u12,u13=u22^t74,u23^t85,u24^t96;u26,u27,u28=u22^U[5]^z9s[u14],u23^U[6]^z0s[u14],u24^U[7]^z1s[u14]
   z11,c12=fa(Rh[11],u11,q);z12,c13=fa(Rh[12],u12,c12);z13,c14t=fa(Rh[13],u13,c13);u29,u30,u31=(nu8 if u14 else u18)^z11,u15^u19^z12,u16^u20^z13
   ub=U+[u11,u12,u13,M8 if u14 else 0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,n25 if u14 else p25,u26,u27,u28,u29,u30,u31];bd=(c18t^c8s[u14])|(c14t^c14);cc=c2s[u14]
   for b in R(22,29):zb,cc=fa(Rh[b],ub[b],cc);bd|=zb^((u29^(n22 if u14 else s22))if b==22 else(((nu3 if u14 else U[3])^u31)if b==28 else(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])))
   bd|=(cc^Rh[29]^u29)^U[4]^u15;rh=bd^M8;out.append((rh&vm,ub))
 return out
def build_v5():
 global H0,H1,F0S
 wf=[b for b in R(32)if(0xe044c2ab>>b)&1];ae=[];hc={}
 for i in R(8192):
  w11=0x16a83440|sum(1<<wf[k]for k in R(13)if(i>>k)&1);tr=f11t(w11)
  if not tr:continue
  e7=(CW-w11)&M
  if(e7&R2M)!=R2V:continue
  a3=(e7-E7B)&M;c6=(C6B-mj(A5,A4,a3))&M;kp=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K[10])&M;hi=(kp>>11)&0x7ffff;hc[hi]=hc.get(hi,0)+1;ae.append((hi,kp,tr,e7,a3))
 H0,H1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024)
 ra=[[]for _ in R(256)];sk=[0]*256;st=[0]*256
 for hi,kp,tr,e7,a3 in ae:
  if hi==H0 or hi==H1:si=k2i(kp);sk[si]=kp;st[si]=tr;ra[si].append((e7,a3))
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1)if(g>>2)&1 else(s6&1))-br
   if(d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 K6=[tuple(tuple(k6(g,s>>1,s&1))for s in R(4))for g in R(64)]
 BK=[[tuple((c1<<1)|b1 for _,c1,b1 in K6[g][s])for s in R(4)]for g in R(64)]
 FW=[[tuple(s for s in R(4)for _,c1,b1 in K6[g][s]if((c1<<1)|b1)==t)for t in R(4)]for g in R(64)]
 trs=[[sum(1<<s for s in R(4)if any((nx>>((c1<<1)|b1))&1 for _,c1,b1 in K6[g][s]))for nx in R(16)]for g in R(64)]
 am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+E7B)&M,((a+E7B)>>30)&1,(C6B-mj(A5,A4,a))&M)for si,v in enumerate(ra)if v for _,a in sorted(v)]
 ds=lambda g,d:tuple(sum(d[x]for x in b)for b in BK[g]);fs=lambda g,f:tuple(sum(f[x]for x in b)for b in FW[g])
 ds30=lambda g,dp,b30:tuple(sum(dp[(c1<<1)|b1]for v,c1,b1 in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==b30)for s in R(4))
 fw0={}
 for _,wmu,a3,e7,e30,c6 in am:
  for t in R(64):
   a2=(t*0x9e3779b9)&M;e6=(a2+c6)&M
   if((e6>>30)&1)!=e30:continue
   f0=(mj(A4,a3,a2)-ch(E8,e7,e6))&0x3fffffff
   if(f0&0x1f)==0x14:fw0[f0]=fw0.get(f0,0)+wmu
 bm0=max(fw0.items(),key=lambda kv:kv[1])[0];f135=[(bm0+((k-67)*32))&0x3fffffff for k in R(135)]
 hf0=f135[0];up14=[];w135=[0]*135;his=sorted({(f>>10)&0xf for f in f135});hx={h:i for i,h in enumerate(his)};fhl=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in f135]
 for k11,wmu,a3,e7,e30,c6 in am:
  cfb=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)for b in R(32)];d14s=[];t14=[0,0,0,0]
  for fi in(0,1):
   dp=ds30(cfb[30]|((hf0>>30)&1)|fi,ds(cfb[31]|((hf0>>31)&1)|fi,(1,1,1,1)),e30)
   for b in R(29,13,-1):dp=ds(cfb[b]|((hf0>>b)&1),dp)
   if any(dp):
    d14s.append(dp)
    for s in R(4):t14[s]+=dp[s]*wmu
  if not d14s:continue
  up14.append((k11,wmu,cfb[:14],d14s));fw=(1,0,0,0)
  for b in R(5):fw=fs(cfb[b]|((0x14>>b)&1),fw)
  lv=[fw]
  for b in R(5,10):c=cfb[b];lv=[fs(c,v)for v in lv]+[fs(c|1,v)for v in lv]
  tt=tuple(t14);uh=[]
  for h in his:
   d=tt
   for b in(13,12,11,10):d=ds(cfb[b]|((h>>(b-10))&1),d)
   uh.append(d)
  for k,(hi_i,lo_i)in enumerate(fhl):u=uh[hi_i];l=lv[lo_i];w135[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 o135=sorted(R(135),key=lambda i:(-w135[i],f135[i]));F0S=tuple(f135[o135[k]]for k in R(3));k4=[];d0f=0;vp=0
 for ci in R(3):
  f0=F0S[ci];f0b=[(f0>>b)&1 for b in R(14)];wm={};blks=[]
  for k11,wmu,cf14,d14s in up14:
   cg=[cf14[b]|f0b[b]for b in R(14)]
   for d14 in d14s:
    d12=ds(cg[12],ds(cg[13],d14));rk=sum(1<<s for s in R(4)if d12[s])
    for b in R(11,-1,-1):
     rk=trs[cg[b]][rk]
     if not rk:break
    if not(rk&1):continue
    d11=ds(cg[11],d12);fw={(0,0):1}
    for b in R(11):
     kt=K6[cg[b]];nf={}
     for(a2,s0s),cvv in fw.items():
      for v,c1,b1 in kt[s0s]:s2=(a2|(v<<b),(c1<<1)|b1);nf[s2]=nf.get(s2,0)+cvv
     fw=nf
    for(a2,s0s),cvv in fw.items():
     rem=d11[s0s]
     if rem:pk=(k11<<11)|a2;wm[pk]=wm.get(pk,0)+cvv*rem*wmu
  sp=[pk for pk,_ in sorted(wm.items(),key=lambda kv:(-kv[1],kv[0]))]
  for bi in R(4):
   st0=bi*256;en0=min(st0+256,len(sp));a2b=[0]*11;Db=[0]*12;vm=M8 if(ci<2 or bi<3)else((1<<(en0-st0))-1)
   if ci==2 and bi==3:vp=en0-st0
   for ln in R(256):
    pk=sp[st0+ln]if st0+ln<en0 else sp[st0];a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=a2+nk+1
    if(Dv&1)!=((a2&1)^1):d0f+=1
    bit=1<<ln
    for b in R(11):
     if(a2>>b)&1:a2b[b]|=bit
    for b in R(12):
     if(Dv>>b)&1:Db[b]|=bit
   blks.append((a2b,Db,vm))
  k4.append(blks)
 return k4,int(H0==0x2f2bf and H1==0x2f2b7 and F0S==(0x008d17b4,0x008d1814,0x008d17f4)and d0f==0 and vp==182)
def chk_s15_ru4():
 B0=pB(0);u0=s0i(B0);Bb=[pB(1<<b)^B0 for b in R(32)if(0xf77be9f9>>b)&1];ub=[s0i(v)for v in Bb]
 rhs=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in R(24)];rw=[sum(1<<c for c in R(24)if(eq[c]>>r)&1)|(((rhs>>r)&1)<<24)for r in R(5)];pv=[]
 for r in R(5):
  pc=next(c for c in R(24)if(rw[r]>>c)&1);pv.append(pc)
  for r2 in R(5):
   if r2!=r and((rw[r2]>>pc)&1):rw[r2]^=rw[r]
 fc=[c for c in R(24)if c not in pv];Bp,up=B0,u0
 for r,pc in enumerate(pv):
  if(rw[r]>>24)&1:Bp^=Bb[pc];up^=ub[pc]
 nB,nU=[],[]
 for f in fc:
  bv,uv=Bb[f],ub[f]
  for r,pc in enumerate(pv):
   if(rw[r]>>f)&1:bv^=Bb[pc];uv^=ub[pc]
  nB.append(bv);nU.append(uv)
 M12=(1<<4096)-1;L12=[sum(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];Bl=[0]*32;Ul=[0]*32
 for k in R(12):
  for b in R(32):
   if(nB[k]>>b)&1:Bl[b]^=L12[k]
   if(nU[k]>>b)&1:Ul[b]^=L12[k]
 fn_s15=fn_r=0;cB,cU=Bp,up
 for hi in R(1,129):
  Bh=[Bl[b]^(M12 if(cB>>b)&1 else 0)for b in R(32)];Uh=[Ul[b]^(M12 if(cU>>b)&1 else 0)for b in R(32)];Yb=[0]*30;br=0
  for b in R(5,30):t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^M12)&Uh[b])|((t^M12)&br)if b<29 else 0
  s15,o0,o1,c0,c1=ev_ru4(Yb[5:30],(Uh[24],Uh[26],Uh[28],Uh[31]),M12)
  if s15!=M12:fn_s15+=1
  m0=o0;m1=o1
  for b in R(32):m0&=(c0[b]^Uh[b])^M12;m1&=(c1[b]^Uh[b])^M12
  if(m0|m1)!=M12:fn_r+=1
  if hi<128:bt=(hi&-hi).bit_length()-1;cB^=nB[12+bt];cU^=nU[12+bt]
 rv=struct.unpack(">4096I",hashlib.shake_256(b"r39-v5-fpchk").digest(16384))
 Yb=[sum((((rv[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];Ub=[sum((((rv[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)]
 _,o0,o1,c0,c1=ev_ru4(Yb,Ub,M12);fp=0
 for l in R(4096):
  for ok,cb in((o0,c0),(o1,c1)):
   if(ok>>l)&1:
    u=sum(((cb[b]>>l)&1)<<b for b in R(32));bu=s0(u)
    if(((bu-u)&0x3fffffff)!=(rv[l]&0x1ffffff)<<5)or pB(bu)!=bu:fp+=1
 return int(fn_s15==0 and fn_r==0 and fp==0)
def cvc(b0):cv=c39(IV,b0);ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M;ch0=(-cv[6]-K[1])&M;c9=(G16-S14-cw0)&M;return cv,ce0,ch0,c9,(G16-S14-cw0-CB-ch0)&M
def run_cvs(b0s,k4,cp):
 st=[0]*19;ps=[];vf=0;sl=[None]*8;act=bsl=bcnt=0;bx=[0]*25;ba=[0]*11;bc3=[0]*3;bv=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 def s3(y,cw2,cn2,fib,a0s,a1,cv,tag):
  nonlocal vf;g(13);a2=(y-cw2)&M;kp=(cn2-((s0(y)-y)&M))&M
  if not f10k((kp-a2)&M):return
  b1,b2,b5,b7,b9,b14=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;g(15 if b1 else 14)
  wb=0x16a83440|b1|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(b14<<14)|((b14^1)<<15)
  t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000
  for w1 in((0,1)if b1 else(b2^1,)):
   for tv in(t0,t1):
    for i18 in(0,1):
     for i22 in(0,1):
      w11=wb|(w1<<1)|tv|(i18<<18)|(i22<<22);a3=(CA3-w11)&M;e7=(a3+E7B)&M;e6=(a2+C6B-mj(A5,A4,a3))&M
      if(((e6^e7)>>30)&1)or((mj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
      g(16);e4=(a0s+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
      if not f8k((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
      tr=f11t(w11)
      if tr:
       g(17 if tr==1 else 18);sl[tag][5]=1;mx,my=rgp(cv,a0s,a1,a2,a3)
       if not vgp(cv,mx,my,tr):vf+=1
       else:ps.append((tr,tuple(mx)))
       return
 def flush(ks):
  nonlocal bx,ba,bc3,bv;g(2)
  for ci in R(3):
   f0=F0S[ci];yb=[0]*25;br=0
   for b in R(25):
    if(f0>>(5+b))&1:yb[b]=(bx[b]^br)^M8;br=(bx[b]^M8)|br
    else:yb[b]=bx[b]^br;br=(bx[b]^M8)&br
   ms,an,o0,o1,c0b,c1b=s15_ev(yb);an&=bv
   while an:
    lb=an&-an;ln=lb.bit_length()-1;an^=lb;g(3);u4m=sum(((ms[j]>>ln)&1)<<j for j in R(16))
    while u4m:
     lu=u4m&-u4m;u4=lu.bit_length()-1;u4m^=lu;g(4);k=(u4<<8)|ln
     for ok,cb in((o0,c0b),(o1,c1b)):
      if(ok>>k)&1:
       g(5);u=sum(((cb[b]>>k)&1)<<b for b in R(32));tag=sum(((bc3[j]>>ln)&1)<<j for j in R(3))
       if sl[tag][5]:continue
       a0i=sum(((ba[j]>>ln)&1)<<j for j in R(11));cv,ce0,ch0,c9,cx0,_=sl[tag]
       a0s=(c9-PAT[a0i])&M;e0s=(a0s+ce0)&M;s0a=S0(a0s);mja=mj(a0s,cv[0],cv[1]);s1e=S1(e0s);che=ch(e0s,cv[4],cv[5])
       df=(((s0(u)-u)&M)-(((cx0+s0a+mja+s1e+che-a0s)-f0)&M))&M
       if(df&0xbfffffff)!=0:continue
       g(6);fib=f0|(0xc0000000 if(df>>30)else 0);a1=(u-((ch0-s0a-mja-s1e-che)&M))&M;e1=(cv[2]+a1-s0a-mja)&M
       cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M;cn2=(G17-S15-u-cw2)&M
       c4=cls4(cn2);g(7 if c4 in(0,2)else(8 if c4 in(1,3)else(9 if c4==4 else 10)))
       for bi in R(4):
        if sl[tag][5]:break
        for hm,ub in es2(k4[ci][bi],cw2,cn2):
         if not hm:continue
         g(11)
         for li in R(4):
          lm=(hm>>(64*li))&M6
          if not lm:continue
          g(12)
          while lm:
           ll=lm&-lm;ln2=64*li+ll.bit_length()-1;lm^=ll
           s3(sum(((ub[b]>>ln2)&1)<<b for b in R(32)),cw2,cn2,fib,a0s,a1,cv,tag)
           if sl[tag][5]:break
          if sl[tag][5]:break
         if sl[tag][5]:break
  bx=[0]*25;ba=[0]*11;bc3=[0]*3;bv=0;sl[0]=sl[ks&7]
 try:
  for b0 in b0s:
   if act==8:
    if bcnt:flush(8);bcnt=0
    act=0
   bsl=act;act+=1;cv,ce0,ch0,c9,cx0=cvc(b0);sl[bsl]=[cv,ce0,ch0,c9,cx0,0];bms,slw=cs1(cv,ce0,c9,cx0)
   if slw:g(0)
   for blk in R(8):
    if sl[bsl][5]:break
    bm=bms[blk];bb=blk<<8
    while bm:
     lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;g(1);a0i=bb|ln;a0s=(c9-PAT[a0i])&M;e0s=(a0s+ce0)&M
     Xv=(cx0+S0(a0s)+mj(a0s,cv[0],cv[1])+S1(e0s)+ch(e0s,cv[4],cv[5])-a0s)&M
     for b in R(25):bx[b]=((bx[b]<<1)|((Xv>>(5+b))&1))&M8
     for b in R(11):ba[b]=((ba[b]<<1)|((a0i>>b)&1))&M8
     for b in R(3):bc3[b]=((bc3[b]<<1)|((bsl>>b)&1))&M8
     bv=((bv<<1)|1)&M8;bcnt+=1
     if bcnt==256:
      flush(bsl);bsl=0;act=1;bcnt=0
      if sl[0][5]:break
  if bcnt:flush(8)
 except ValueError as e:return e.args[0],st,ps,vf
 return 0,st,ps,vf
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def gb0(rn):
 b0=[]
 for _ in R(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def chk_ob(b1,mx1):
 pad=struct.unpack(">16I",b"\x80"+b"\x00"*55+struct.pack(">Q",1024));my1=[(mx1[i]+D16[i])&M for i in R(16)]
 sbe=lambda s:b"".join(bytes((v>>24,(v>>16)&255,(v>>8)&255,v&255))for k in R(4)for w in(s[2*k]|(s[2*k+1]<<32),)for v in(w&M,(w>>32)&M))
 m0=sbe(b1[:8])+sbe(b1[8:])+sbe(mx1[:8])+sbe(mx1[8:]);m1=sbe(b1[:8])+sbe(b1[8:])+sbe(my1[:8])+sbe(my1[8:])
 ma,mb=list(struct.unpack(">32I",m0)),list(struct.unpack(">32I",m1))
 k1=len(m0)==128 and m0!=m1 and ma==b1+mx1 and mb==b1+my1 and c39(IV,ma[:16])==c39(IV,mb[:16])
 wmy=[(MX[i]+D16[i])&M for i in R(16)];wx,wy=sbe(MX[:8])+sbe(MX[8:]),sbe(wmy[:8])+sbe(wmy[8:])
 k2=wx!=wy and c39(c39(CV,struct.unpack(">16I",wx)),pad)==c39(c39(CV,struct.unpack(">16I",wy)),pad)
 return int(k1 and k2 and c39(c39(c39(IV,ma[:16]),ma[16:]),pad)!=c39(c39(c39(IV,mb[:16]),mb[16:]),pad))
def main():
 req=json.loads(sys.stdin.read())
 k4,dok=build_v5();srk=chk_s15_ru4()
 p64=int(all(pick64(0x9e3779b97f4a7c15,l)==((0x9e3779b97f4a7c15>>l)&1)for l in R(64)))
 cv1,ce0,_,c9,cx0=cvc(B1);bms,_=cs1(cv1,ce0,c9,cx0);s1k=1
 for k in R(8):
  for ln in R(256):
   a0=(c9-PAT[(k<<8)|ln])&M;e0=(a0+ce0)&M
   if((bms[k]>>ln)&1)!=int(((cx0+S0(a0)+mj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M)&0x1f==0x14):s1k=0
 r1,st1,p1,v1=run_cvs([B1],k4,CP);r2,st2,p2,v2=run_cvs([B2],k4,CP)
 pok=int(r1==0 and len(p1)==1 and p1[0][0]==1 and r2==0 and len(p2)==1 and p2[0][0]==2 and v1==0 and v2==0)
 obk=chk_ob(B1,list(p1[0][1]))if p1 else 0
 rn=0x52333956355A4D57^(10000*0x9e3779b97f4a7c15);w256=[]
 for _ in R(256):rn,b0=gb0(rn);w256.append(b0)
 rw,stw,pw,vw=run_cvs(w256,k4,CP);wok=int(rw==0 and tuple(stw)==W10 and vw==0)
 cab=0
 for i in R(19):
  tc=list(CP);tc[i]=0;src=[B1]if i==17 else([B2]if i==18 else w256)
  if run_cvs(src,k4,tc)[0]==-(i+1):cab+=1
 ao=int(dok and srk and p64 and s1k and pok and obk and wok and cab==19)
 ncvs=[list(struct.unpack_from(">16I",hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v5-nat").digest(64),0))for it in req["trials"]]
 nr,_,np,nv=run_cvs(ncvs[:64],k4,CP);nok=int(nr==0 and nv==0);out=[]
 for it in req["trials"]:
  ti=it["trial"]
  obs={"v5_p12_dyn_ok":dok,"s15_ru4_exact_ok":srk,"pick64_64_ok":p64,"s1_bs_ok":s1k,"plant_1cv_ok":pok,"outbuf_2blk_ok":obk,"win10000_256_19exact":wok,"cap_aborts_19":cab,"nat64_ok":nok,"nat64_pairs":len(np)}if ti==0 else{"ok":int(ao and nok)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
