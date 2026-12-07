"""Double-Claw v4.1 <=1MiB strict 1-per-CV live kernel verifier (512 CVs)."""
import base64,hashlib,json,lzma,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;M8=(1<<256)-1;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0V(N1YH0`n_4IYAjJgOjM(rP8p3^RGuIdK2DLfHk*P!Ic%}FX)*zq%(k>8}<#XLKhT%t=tXLj8_OGx_yix)o0(><4Pp+`qriBMg6)d#_ES2Ed4vYVw$dWN6+NX^PXw4o3LE}6v{pVU82h62D{nBAyaF$e|bEcVv)QE#d8{snzR=}>x=Y9F%(@RY|iK@ypR>Q_d{%x$(Od4r>&LBaJSOw(Zlq6ZTgAaxu4IkgqvFE%|f$7~~^B%agI&}v#7Ek1E3+>H^XVvgEfFyGhX{d!u5?Y*<yeKn^At%-|WB@2=@=ch(v7;j#ao>o#c&2q-6YCbg4QFZ<^4#3t@Ob5)Tf=*`OcFh5oW8)%Fvs!j&B>DH6?VVD!<!JmIuBhqr<a4>0J`lwIn_QFE|=85d4*EJLdS)P65=AJd_X}uiMme&T-n-^KGU^d`9EqN8bVQ!<A(j{1{c}sTloY8%bHe~fuf3yF8Kfg3fLU*>l2&BfK`-*?tY$K2VU2FBKEXo&BA$MD}tqGthE9=2R)K=({Ubg$$k^~B)aa(47BDy-h)c3aE`j4Zyps{BIsG<69b@*b9OT{Nwb7g@-J8V)adme3j_RM7St5UYRki*8+!C|ZVwTfdB1A4K$e%s4#$|L^Qujm{Omz6Cd6F)!uzg<8}D{Zge>8jaMmh09|+25AYIp0?|_tTK$WtSp<zo>U4edj<Nly!b-4bi+o>vJfsN8#+fv<Ox1HfTKNMvQhnkTtP|nL&x6m!ZqHzYc^(KfnE#`+*A2I<vbh}eYjWx%}7~_Nbj9T-x@YC!1aV0c<^0DdKRVfrXS}DPriLhzBnj7@;kTXvkc+YLE>V)GwQ&e(=AW|(xditgMIlX?}N*(Ust0mVngMd33t8kqchy&W%TW7Mk><V2EHc6aUgdy6E<gF?Qe~;hvd-3s#QEY@c20=>c4uJ!e`4DP5Yf`EoqktxvrTWqnN@lhH9&~LcciLnLbrg3eA|~Jb0?Zs6yZlc{84ehwe)JkbU^c5c;a2(;uOeg|v!jH3D3*>6U>$*8yUFSBwMa1pseie6oJ^Dghr~g4rk!lwe|!_jpO^$Gjo=aDTYQ0jN|#F6@v1Y|&_4uLKX>afi67R^xUd)n7!nP30vi8U-DXh?NET|T6g5Y;i`byb8J|Mx>dO3H2`8>DsoNm%u9y*Pkn&&(agsq5V!Mcip3Z%ZFpzz{<j3oQI!|l=T-v?{eaZS&3n$Hpf3jekHDgZv!C#*odMcjrrxiAQgV9+^9J89-s9555qT6?e*^{{>k-uO)QFGwonhY$dD_=uPSA=2Uq4ai=V%n|yR0P!@g0q<6eVs~|HsOPIZIs##F)K?e-C(vbkB0NsQui0Wy!qzi3KB8XkiP+0c9~T$q+OXc^enoM9oXg0BQ0DXey;%O>|tv@74Wk&nAMH~Ut{dLKC}sl;w!>?yW5B0<8yu(w~XyMnB~bwCvggvXh9i4LfLTcGgaWKMIgJkxX+j*KgAFyH_n#{Y(qloa?X^+5{J%BBbb&6$RABM%zz)`D%);U`S?c##gO6I=<{;Y@AssZ<d5;G8yaC=R+`@;^f2phqg`r(mxeIs(%G0dJS=;RO*`r?o5mbKr@P&9r`z7!uMdU<W`vScv$st$#dbVd>r<;<MYkXTNpbDqOQwq}00E#1)DZvx8#*f_vBYQl0ssI200dcD'))
U=struct.unpack_from(">118I",_B,0);_P,CV,MX,CP,W10=U[:48],U[48:56],U[56:72],list(U[72:95]),U[95:118];_S=_B[472:]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,R2M,R2V=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000;CM=H0=H1=0;CO=()
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8)))for i in R(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1)for i in R(64)]
def slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 return tuple(n[i]^o if iv else n[i]for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i]for i,iv in _O[32:])
M25=sum(0x3f<<(10*s)for s in R(25));M1=sum(1<<(10*s)for s in R(25));T6R=[sum(t<<(10*s)for s in R(25))for t in R(64)]
NF=[sum(1<<l for l in R(256)if(l>>k)&1)^M8 for k in R(8)]
PAT=[0x7ffc0e07|(b<<3)|sum(1<<kb for kb,bk in zip((6,7,8,13,14,15,16,17),R(8))if(ln>>bk)&1)for b in R(8)for ln in R(256)]
R13=[sum(((x>>i)&1)<<(12-i)for i in R(13))for x in R(8192)]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S14,S15=s1(WP[2]),s1(WP[3]);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6B=(A6-S0(A5))&M;CW=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(cv,m):
 w=wex(m,39);a,b,c,d,e,f,g,h=cv
 for r in R(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))]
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
ubk=lambda x:(lambda q:(((q+(q>>4))>>3)<<10)|((x>>5)&0x3ff))((x>>15)&0x7f)
def ru4(Y,u4):c0,c1=slp([(Y>>(5+i))&1 for i in R(25)],[(u4>>j)&1 for j in R(4)],1);return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
k2i=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1))
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def rgp(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP);return mx,[(mx[i]+D16[i])&M for i in R(16)]
def vgp(cv,mx,my,et):
 if any(((my[i]-mx[i])&M)!=D16[i]for i in R(16)):return 0
 wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in R(19):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+wx[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
  p1=(hp+S1(ep)+ch(ep,fp,gp)+K[r]+wy[r])&M;p2=(S0(ap)+mj(ap,bp,cp))&M;hp=gp;gp=fp;fp=ep;ep=(dp+p1)&M;dp=cp;cp=bp;bp=ap;ap=(p1+p2)&M
  A.append(a);E.append(e)
  if(r==17 and ap!=a)or(r==18 and(ep!=e or((ap-a)&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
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
def cls2(c2):r0=((c2>>11)-H0)&0x7ffff;return 3 if(r0&0x7f)==0 else(2 if(r0&7)==0 else(0 if(r0&1)else 1))
def es2(blk,Cw,c2,ns):
 a2b,Db,vhi=blk;U=[0]*11;z=[0]*11;ct=cz=0
 for b in R(11):U[b],ct=fa(a2b[b],bc(Cw>>b),ct)
 SC=(Cw&0x7ff)+(c2&0x7ff)
 for b in R(11):z[b],cz=fa(Db[b],bc(SC>>b),cz)
 d11=Db[11];ncu=ct^M8;gd=d11&cz;td=d11^cz
 p=(d11|cz|ncu)if(SC>>11)&1 else(gd|(td&ncu));q=(gd|(td&ncu))if(SC>>11)&1 else(gd&ncu)
 u18=U[3]^U[7]^z[0];u19=U[4]^U[8]^z[1];u20=U[5]^U[9]^z[2];u21=U[10]^U[6]^z[3];t74=U[7]^z[4];t85=U[8]^z[5];t96=U[9]^z[6];p25=U[10]^z[7];n25=p25^M8
 p15=t74^U[5]^z[8];p16=t85^U[6]^z[9];p17=t96^U[7]^z[10];p22=U[1]^u18;p23=u19^U[2];p24=u20^U[3];pc8=u18^u21^U[4]^p25;pz4=U[0]^u21
 nu8=u18^M8;nu3=U[3]^M8;s22=U[8]^p25;n22=s22^M8;c2h=(c2>>11)&0x7ffff;np=p^M8;out=[];vm=((1<<128)-1)|(vhi<<128)
 for hi in R(2 if ns==4 else 1):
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
   bd|=(cc^Rh[29]^u29)^U[4]^u15;rh=bd^M8;out.append((rh&vm,rh,vm,ub))
 return out
def build_v4():
 global CM,H0,H1,CO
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
 a3t=[None]*256;asi=[]
 for si,v in enumerate(ra):
  if not v:continue
  sv=[a for _,a in sorted(v)];asi.append((si,sv))
  if len(sv)==8:a3t[si]=sv
  else:a3t[si]=sv[:8];a3t[si|1]=sv[8:]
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
 am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+E7B)&M,((a+E7B)>>30)&1,(C6B-mj(A5,A4,a))&M)for si,sv in asi for a in sv]
 ds=lambda g,d:tuple(sum(d[x]for x in b)for b in BK[g])
 fs=lambda g,f:tuple(sum(f[x]for x in b)for b in FW[g])
 ds30=lambda g,dp,b30:tuple(sum(dp[(c1<<1)|b1]for v,c1,b1 in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==b30)for s in R(4))
 fw0={}
 for _,wmu,a3,e7,e30,c6 in am:
  for t in R(64):
   a2=(t*0x9e3779b9)&M;e6=(a2+c6)&M
   if((e6>>30)&1)!=e30:continue
   f0=(mj(A4,a3,a2)-ch(E8,e7,e6))&0x3fffffff
   if(f0&0x1f)==0x14:fw0[f0]=fw0.get(f0,0)+wmu
 bm0=max(fw0.items(),key=lambda kv:kv[1])[0];f135=[(bm0+((k-67)*32))&0x3fffffff for k in R(135)]
 hf0=f135[0];up14=[];w135=[0]*135;his=sorted({(f>>10)&0xf for f in f135});hx={h:i for i,h in enumerate(his)}
 fhl=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in f135]
 for k11,wmu,a3,e7,e30,c6 in am:
  cfb=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)for b in R(32)]
  d14s=[];t14=[0,0,0,0]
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
 bi16=max((sorted(R(s0i,s0i+68),key=lambda i:(-w135[i],f135[i]))[:16]for s0i in R(68)),key=lambda ix:sum(w135[i]for i in ix))
 mxk=max(bi16);CM=f135[mxk];CS=[f135[i]for i in bi16];CO=tuple(mxk-i for i in bi16);sc=[];qb=[];d0f=0;mv=256
 for ci in R(16):
  f0=CS[ci];f0b=[(f0>>b)&1 for b in R(14)];wm={}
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
  sp=[pk for pk,_ in sorted(wm.items(),key=lambda kv:(-kv[1],kv[0]))];np=len(sp)
  nb=min(30-len(qb),4 if np>=768 else(2 if np>=384 else 1));n4=(nb+1)>>1;n2=nb-n4;sc.append((f0,len(qb),n4,n2))
  for bi in R(n4+n2):
   st0=bi*256;en0=min(st0+256,len(sp));mv=min(mv,en0-st0);a2b=[0]*11;Db=[0]*12;vhi=0
   for ln in R(256):
    pk=sp[st0+ln]if st0+ln<en0 else sp[st0];a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=a2+nk+1
    if(Dv&1)!=((a2&1)^1):d0f+=1
    bit=1<<ln
    for b in R(11):
     if(a2>>b)&1:a2b[b]|=bit
    for b in R(12):
     if(Dv>>b)&1:Db[b]|=bit
    if ln>=128 and st0+ln<en0:vhi|=1<<(ln-128)
   qb.append((a2b,Db,vhi))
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
 rec=0;cB,cU=Bp,up
 for hi in R(1,129):
  Bh=[Bl[b]^(M12 if(cB>>b)&1 else 0)for b in R(32)];Uh=[Ul[b]^(M12 if(cU>>b)&1 else 0)for b in R(32)];Yb=[0]*30;br=0
  for b in R(5,30):t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^M12)&Uh[b])|((t^M12)&br)if b<29 else 0
  c0,c1=slp(Yb[5:30],(Uh[24],Uh[26],Uh[28],Uh[31]),M12)
  if sum((c0[b]^Uh[b])&(c1[b]^Uh[b])for b in R(32)):rec+=1
  if hi<128:bt=(hi&-hi).bit_length()-1;cB^=nB[12+bt];cU^=nU[12+bt]
 loB=[0]*512;loU=[0]*512;hiB=[Bp]*1024;hiU=[up]*1024
 for a,o,n in(((loB,loU),0,9),((hiB,hiU),9,10)):
  for k in R(n):
   s=1<<k;bv,uv=nB[o+k],nU[o+k]
   for i in R(s):a[0][s+i]=a[0][i]^bv;a[1][s+i]=a[1][i]^uv
 bm1=[0]*8192;bm2=[0]*4096;ut=[0]*17408;uc=bytearray(17408);sn=[set()for _ in R(17408)];nc=0;sok=1
 r13=R13;q7b=[((q+(q>>4))>>3)<<10 for q in R(128)];b256=[1<<i for i in R(256)]
 f4=lambda us:[(((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3))<<6 for u in us]
 lp=list(zip(loB,loU,f4(loU)))
 for hB,hU,h_4 in zip(hiB,hiU,f4(hiU)):
  for lB,lU,l_4 in lp:
   Y=((hB^lB)-(hU^lU))&M;bk=q7b[(Y>>15)&0x7f]|((Y>>5)&0x3ff);sl10=(h_4^l_4)|((Y>>24)&0x3f);sb=sn[bk]
   if sl10 not in sb:
    if uc[bk]>=25:continue
    sb.add(sl10);cn=uc[bk];ut[bk]|=sl10<<(10*cn);uc[bk]=cn+1
   u17=(Y>>13)&0x1ffff;bit=b256[(Y>>5)&0xff];bm1[u17&0x1fff]|=bit;bm1[r13[(u17>>4)&0x1fff]]|=bit;bm2[(u17^(u17>>5))&0xfff]|=bit;nc+=1
 del sn
 for bk in R(17408):
  cn=uc[bk]
  if cn<25:
   row=ut[bk];usd=0
   for s in R(cn):usd|=1<<((row>>(10*s))&0x3f)
   snt=(~usd&-~usd).bit_length()-1
   if snt>=64 or((usd>>snt)&1):sok=0
   for s in R(cn,25):row|=snt<<(10*s)
   ut[bk]=row
 del uc;c68=sum(1<<o for o in CO);sc68=[None]*68
 for ci,o in enumerate(CO):sc68[o]=sc[ci]
 dok=int(H0==0x2f2bf and H1==0x2f2b7 and CM==0x008d1e14 and (c68&M)==0x000b000b and ((c68>>32)&M)==0x080f8800 and ((c68>>64)&0xff)==0x0b and all(CS[i]==((CM-32*CO[i])&0x3fffffff)for i in R(16)))
 return a3t,sc68,qb,bm1,bm2,ut,nc,rec,d0f,mv,sok,dok,c68
def cvc(b0):cv=c39(IV,b0);ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M;ch0=(-cv[6]-K[1])&M;c9=(G16-S14-cw0)&M;return cv,ce0,ch0,c9,(G16-S14-cw0-CB-ch0)&M
def ex68(l,m,h,p,c):
 if p&32:l,m=((l>>32)|(m<<32))&M6,((m>>32)|(h<<32))&M6
 for k,q in((16,M),(8,65535),(4,255),(2,255),(1,255)):
  if p&k:l,m=((l>>k)|(m<<(64-k)))&M6,(m>>k)&q
  else:m&=q
 return(l|(m<<64))&c
def run_cv(b0,tb,st,cp):
 a3t,sc68,qb,bm1,bm2,ut,c68=tb;cv,ce0,ch0,c9,cx0=cvc(b0);bms,slw=cs1(cv,ce0,c9,cx0);ps=[];dp=vf=mf=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 try:
  if slw:g(0)
  for blk in R(8):
   bm=bms[blk]
   while bm:
    lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;a0s=(c9-PAT[(blk<<8)|ln])&M;e0s=(a0s+ce0)&M
    s0a=S0(a0s);mja=mj(a0s,cv[0],cv[1]);s1e=S1(e0s);che=ch(e0s,cv[4],cv[5])
    Xv=(cx0+s0a+mja+s1e+che-a0s)&M;Ym=(Xv-CM)&M;u17=(Ym>>13)&0x1ffff;p8=(Ym>>5)&0xff
    w1=bm1[u17&0x1fff]&bm1[R13[(u17>>4)&0x1fff]]&bm2[(u17^(u17>>5))&0xfff]
    if p8<189:g(1);hmc=(w1>>p8)&c68
    else:g(2);uh=(u17+1)&0x1ffff;hmc=((w1|((bm1[uh&0x1fff]&bm1[R13[(uh>>4)&0x1fff]]&bm2[(uh^(uh>>5))&0xfff])<<256))>>p8)&c68
    while hmc:
     g(3);lh=hmc&-hmc;cof=lh.bit_length()-1;hmc^=lh;x=(Ym+(cof<<5))&M
     row=ut[ubk(x)];fl=(row^T6R[(x>>24)&0x3f])&M25;fl|=fl>>1;fl|=fl>>2;fl|=fl>>2;sm=(~fl)&M1
     if not sm:continue
     g(4)
     while sm:
      g(5);lbs=sm&-sm;off=lbs.bit_length()-1;sm^=lbs
      for u in ru4(x&0x3fffffff,(row>>(off+6))&0xf):
       df=(((s0(u)-u)&M)-x)&M
       if(df&0xbfffffff)!=0:continue
       g(6);f0,bst,n4,n2=sc68[cof];fib=f0|(0xc0000000 if(df>>30)else 0);a1=(u-((ch0-s0a-mja-s1e-che)&M))&M;e1=(cv[2]+a1-s0a-mja)&M
       cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M;cn2=(G17-S15-u-cw2)&M;c4,c2=cls4(cn2),cls2(cn2);sn=set()
       for bi in R(n4+n2):
        is4=bi<n4;g((7+c4)if is4 else(13+c2))
        for hit,rh,vm,ub in es2(qb[bst+bi],cw2,cn2,4 if is4 else 2):
         if(hit&(~vm))or(rh!=hit and(rh&1)==0):mf+=1
         while hit:
          g(17);lb2=hit&-hit;ln2=lb2.bit_length()-1;hit^=lb2
          y=sum(((ub[b]>>ln2)&1)<<b for b in R(32));a2=(y-cw2)&M;kp=(cn2-((s0(y)-y)&M))&M
          if not f10k((kp-a2)&M):continue
          s16=(kp>>1)&1;g(19 if s16 else 18);si=k2i(kp)
          for a3 in(a3t[si]+a3t[si|1]if s16 else a3t[si]):
           e7=(a3+E7B)&M;e6=(a2+C6B-mj(A5,A4,a3))&M
           if((e6>>30)&1)!=((e7>>30)&1)or((mj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
           g(20)
           if(a2,a3)in sn:dp+=1;continue
           sn.add((a2,a3));e4=(a0s+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
           if not f8k((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
           tr=f11t((CW-e7)&M);g(21 if tr==1 else 22);mx,my=rgp(cv,a0s,a1,a2,a3)
           if tr==0 or not vgp(cv,mx,my,tr):vf+=1
           else:ps.append((tr,tuple(mx)));return 0,ps,dp,vf,mf
 except ValueError as e:return e.args[0],ps,dp,vf,mf
 return 0,ps,dp,vf,mf
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def gb0(rn):
 b0=[]
 for _ in R(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def pob(b0,mx,my):b4=(b0,mx,b0,my);return[tuple(s[2*k]|(s[2*k+1]<<32)for k in R(4))for t in R(8)for s in(b4[t>>1][(t&1)<<3:((t&1)<<3)+8],)]
def uop(ob):o=([],[]);[o[t>>2].extend((w&M,(w>>32)&M))for t,ow in enumerate(ob)for w in ow];return o
def chk_ob(b1,mx1):
 pp=[0x80000000]+[0]*14+[1024];my1=[(mx1[i]+D16[i])&M for i in R(16)];ma,mb=uop(pob(b1,mx1,my1))
 k1=ma[:16]==b1==mb[:16]and ma[16:]==mx1 and mb[16:]==my1 and ma[24]!=mb[24]and c39(IV,b1)==c39(IV,mb[:16])
 wa,wb=uop(pob(b1,list(MX),[(MX[i]+D16[i])&M for i in R(16)]))
 k2=len(wa)==len(wb)==32 and wa!=wb and wa[24]!=wb[24]and c39(c39(CV,wa[16:]),pp)==c39(c39(CV,wb[16:]),pp)
 h3=lambda m:c39(c39(c39(IV,m[:16]),m[16:]),pp);return int(k1 and k2 and len(struct.pack(">32I",*ma))==128 and h3(ma)!=h3(mb)and h3(ma)==c39(c39(c39(IV,b1),mx1),pp))
def main():
 req=json.loads(sys.stdin.read())
 a3t,sc68,qb,bm1,bm2,ut,nc,re,d0f,mv,sok,dok,c68=build_v4();tb=(a3t,sc68,qb,bm1,bm2,ut,c68)
 eok=1;tv=0x9e3779b97f4a7c15d1b54a32d192ed036c62272e07bb0142a1b2c3d4e5f60718;tw=0xbf58476d1ce4e5b994d049bb133111eb243f6a8885a308d313198a2e03707344
 for p8 in R(256):
  if p8<189:sh=(p8>>6)*64;gt=ex68((tv>>sh)&M6,(tv>>(sh+64))&M6,(tv>>(sh+128))&255 if sh<128 else 0,p8&63,c68)
  else:d=p8-189;s=((tv>>189)|(tw<<67))&((1<<134)-1);lo,md,h8=s&M6,(s>>64)&M6,(s>>128)&255;gt=ex68(md if d>=64 else lo,h8 if d>=64 else md,0 if d>=64 else h8,d&63,c68)
  if gt!=(((tv|(tw<<256))>>p8)&c68):eok=0
 tok=int(dok and eok and all(x is not None for x in a3t)and len(qb)==30 and nc==475575 and re==0 and d0f==0 and mv==182 and sok==1)
 b1,b2,bm=list(_P[:16]),list(_P[16:32]),list(_P[32:48])
 cv1,ce0,_,c9,cx0=cvc(b1);bms,_=cs1(cv1,ce0,c9,cx0);s1k=1
 for k in R(8):
  for ln in R(256):
   a0=(c9-PAT[(k<<8)|ln])&M;e0=(a0+ce0)&M
   if((bms[k]>>ln)&1)!=int(((cx0+S0(a0)+mj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M)&0x1f==0x14):s1k=0
 s1s,s2s,sms=[0]*23,[0]*23,[0]*23
 r1,p1,d1,v1,m1=run_cv(b1,tb,s1s,CP);r2,p2,d2,v2,m2=run_cv(b2,tb,s2s,CP);rm,pm,dm,vm,mm=run_cv(bm,tb,sms,CP)
 pok=int(r1==0 and len(p1)==1 and p1[0][0]==1 and r2==0 and len(p2)==1 and p2[0][0]==2 and rm==0 and len(pm)==1 and(d1+d2+dm+v1+v2+vm+m1+m2+mm)==0)
 obk=chk_ob(b1,list(p1[0][1]))if p1 else 0;tg=[b1 if s1s[i]else(b2 if s2s[i]else None)for i in R(23)]
 stw=[0]*23;rn=0x5233395634444357^(10000*0x9e3779b97f4a7c15);wd=wv=wm=0
 for _ in R(256):
  rn,b0=gb0(rn);pr=list(stw);_,ps,dp,vf,mf=run_cv(b0,tb,stw,CP);wd+=dp;wv+=vf;wm+=mf
  for i in R(23):
   if tg[i]is None and stw[i]>pr[i]:tg[i]=b0
 wok=int(tuple(stw)==W10 and wd==0 and wv==0 and wm==0);cab=0
 for i in R(23):
  if tg[i]is not None:
   tc=list(CP);tc[i]=0
   if run_cv(tg[i],tb,[0]*23,tc)[0]==-(i+1):cab+=1
 ao=int(tok and s1k and pok and obk and cab==23 and wok);out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v41-nat512").digest(128);n1=n2=nd=nv=nm=0
  for q in(0,64):
   _,ps,dp,vf,mf=run_cv(list(struct.unpack_from(">16I",raw,q)),tb,[0]*23,CP)
   n1+=sum(1 for t,_ in ps if t==1);n2+=sum(1 for t,_ in ps if t==2);nd+=dp;nv+=vf;nm+=mf
  obs={"v41_tables_dyn_ok":tok,"s1_bs_ok":s1k,"plant_1cv_ok":pok,"outbuf_2blk_ok":obk,"cap_aborts_23":cab,"win10000_256_23exact":wok,"live_cvs_per_trial":2,"nat_t1":n1,"nat_t2":n2,"nat_dups":nd,"nat_vfail":nv,"nat_mfail":nm}if it["trial"]==0 else{"ok":ao,"t1":n1,"t2":n2,"df":nd+nv+nm}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
