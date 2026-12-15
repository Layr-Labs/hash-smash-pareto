"""v5.1 E2E + Executed Organizer-Seeded 2,048-CV Drift Test."""
import base64
import hashlib
import json
import lzma
import math
import struct
import sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;L=(1<<256)-1;R=range;P=[];_n=2
Q0=struct.unpack_from;Q1=struct.unpack;Q2=hashlib.shake_256;Q3=enumerate;Q4=0x7ffff;Q5=0xc0000000;Q6=R(32)
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0lQaRb2oxf>rsz%2AV)#>oiPUYI;sh$fRNflDY^dfKg-jSXr(CVB;QX9gS@OGfVv%o?~mPoGKymQjmMyeuSFAK&f0`r3*!Yxd(nbj${i3I3+|g;(#lGedejn5IlW=a7LdARYD1Y7t$miP<xj`e)*W=f7`c=>8iqwIuH&N@O#WQPqfV2~vj|u;tVOJ`(LToG(+f*YtYPV#Zqf^g09S9+LI1zAHE|*&vT{rrq=f3FgNFD9ygS!@rGrR=tKuvef&?&tX`KEe_4s-?JMo6CSGNo<So}H?tQ(nJZRjA$^N7g9{BEtLgQofryvSn2&!&*;An0bLuuV0w?VbC;9N>DQKv6KjvCu`nFqV!2g5QBQt@q+W3RM3Y$c(SgXJ5y$g;sSVSWuHUV21^4t3<H_-(zeEv!iodto|Kz#@7$q=6nk9+j?Ge-Vxl)E`OEd9-F;<@Om)eXjfE1mBf^nVt)aO=x!^7?F9?c&>`dvzsK3;i}BRxTY(5@L{|6Mq%!=*H2@%2gP7HmkfaEgKnGlkv;(eW`k8t@s0?t*h{+T@AS3)>do}i@^2#h4m;>(*rDz8qc;d&#OsEH5s|KN(_%fxD;v%_UfgdTvO;Z*BOj7)Pec>hfxQJ92LKKJ?_XG^_&CIIh03?HV${F+W`S{PyKYqR<cTB=;Awz2ns+)Rc}N#N+J}gzAbHFbHYAKAqQ!j0*ZfDIsxG}F!*F<<Mx!NT=P-q4a*z}v+p2?x4$>g1n7%b-TsTY9#tV}$_3=KE&y8p@#E%}`wNNJh)h`MEo1ckvhDaw`TGE<ZOeD7s>0B+=b~WD%-G2GT5_7Z3bQIdR%%K-G#t^$o%&-&9$}J-9XEIs>7JyddTpq(QZHS!;Eq!mO`)Tdiv!O#k9<)a!%X}qL3$}31<ocrP<bRNI)F~v?X_~%>EBlNDKuTihb#rM$WM<Plj3DwmJPb)u~u9A;r<pO1OFh<x0lA105R^W-<#>sQ)(+XP^M8og^7PPpCl-uAPvFNZVBrgMQU5^-gj~;Agx9uC`Z|_P<8Q$%g(z0=~!0y3VyEYnSl`YmxkoS*CJy_k_CqgjdFN#3Dc7KDWIfwv%Nw4&G}Wbq$Q)IUI1|ha*g|9-SlFcis~=le;Nx9KQ>0-_zLu>9S`AEtxUDWhizWVyfOrQ4#HIR{RVREKvL)#2N8#wAh2bs6zqJoQO)DSq2(#Md@`+BzL)=}X1O1#u#&pT2xUn@Q!NblML74kQN$W92CRMAiXmuK<1@Hi6jTt=X&LYUicxxPmCdtTyXmKHonq<N>QSfkO*?Y?m%niGq^zLso*64edo#RR@%A)UB`ke^+xAmnt8zym{`ebg5@WRamfUi$`tH77=;Qh3wX*Vvl|<irf42LVs*?M!^Lm5$*8uneksNt#cRxJOJg<nW(=iomdYo75vKqxUz51V5I>pNJd4aHg8<5O_PfBdY@d?eI*O=~i5Y}4)wJrCS!J$UgjLj6_b$!wB+WjnUWBzz<idOv-z4xh(tx-a&uwjDH2@*=l%y^Li<be63yO4MO3~*o|hUXdK(Rhw<bqC?NK4QATjw%F?rxAg~lTL)mCan}zmALD~h!>~skeamuaLcP6HX?I#hkuS`saR&{^B!a4Zf2K^tGCh6E&+p=`-&eO<*=H`mKrCY05WE5=4zZVQRO+|dX$2bIFMCrVpGs(SgrW~n-rM*gq&phjUf4F%}vCcPk`(DgQS57nWVJL8XXcdMvO;nPKdztR-wEl000007Uxe`G#jZF00Hp|iWL9=1TiAdvBYQl0ssI200dcD'))
U=Q0(">90I",_B,0);B1,B2,CV,MX,CP,cM=list(U[:16]),list(U[16:32]),U[32:40],U[40:56],list(U[56:73]),U[73:90];_s=_B[360:];cN=Q0("<442H",_s,442);cO=Q0("<442H",_s,1326);G2=tuple((_s[i]>>2,(_s[i]>>1)&1,_s[i]&1,29+i-cN[i],29+i-cO[i])for i in R(442));bk=Q0("<64H",_s,2210);cm=tuple((x>>1,x&1)for x in bk[:32]);co=tuple((x>>1,x&1)for x in bk[32:]);cf=((283,0),(219,0),(228,1),(300,0),(236,0),(124,1),(177,0),(305,0));cj=((289,0),(222,0),(231,0),(302,0),(240,1),(165,0),(182,1),(307,0));cL=[sum((L<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];cF=(1<<4096)-1;IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);_U=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,Q5,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,_A,at=(0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4)
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);au,be,cH,cI=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000;T8,T9,cK=0x087ff000,0x03010000,0x087ff000;H0=H1=0;_D=();T1={0x2000be60,0xe000be60};bh={0x2000bde0,0xe000bde0,0x20013de0,0xe0013de0};bj={0x20013e60,0xe0013e60};T2=bh|bj;b_=34817.0/32768.0;_h=306.2127090589/49152.0;a9=22.887286416/math.sqrt(49152.0);NF=[sum(1<<l for l in R(256)if(l>>k)&1)^L for k in R(8)];aw=[0x7ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13)for i in R(2048)];rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);bg,cJ=s1(WP[2]),s1(WP[3]);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;_C=(A7-S0(A6)-mj(A6,A5,A4))&M;ar=(A6-S0(A5))&M;CW=(at-A7-S1(_A)-ch(_A,E9,E8)-K[11])&M;cE=(CW-_C)&M
def a8(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def aX(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def J(B,m):
 w=a8(m,39);s=list(B)
 for r in R(39):aX(s,r,w[r])
 return[(i+v)&M for i,v in zip(B,s)]
def cT():
 cl=[s0(1<<j)for j in Q6];ag=[sum(1<<j for j in Q6 if(cl[j]>>i)&1)|(1<<(32+i))for i in Q6]
 for c in Q6:
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in Q6:
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in Q6 if(ag[i]>>(32+j))&1)for j in Q6]
IC=cT()
def bO(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pB=lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9);do=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1));bF=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;dj=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;ai=lambda w:((s0((w+Q5)&M)-s0(w))&M)==cK;_P=lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def dI(B,X,a1,Y,a3):
 A=[B[3],B[2],B[1],B[0],X,a1,Y,a3,A4,A5,A6,A7];E=[B[7],B[6],B[5],B[4]]+[0]*8+[E8,E9,_A,at]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP);return mx,[(mx[i]+_U[i])&M for i in R(16)]
def dR(B,mx,my,et):
 if any(((my[i]-mx[i])&M)!=_U[i]for i in R(16)):return 0
 wx,wy=a8(mx,24),a8(my,24)
 if wx[16]!=au or wx[17]!=be or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=Q5 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(B),list(B);A=[];E=[]
 for r in R(19):
  aX(sx,r,wx[r]);aX(sy,r,wy[r]);A.append(sx[0]);E.append(sx[4])
  if(r==17 and sy[0]!=sx[0])or(r==18 and(sy[4]!=sx[4]or((sy[0]-sx[0])&M)!=Q5)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,_A,at]and bF(mx[8])and dj(mx[9])and ai(mx[10])and _P(mx[11])==et)
def __(yb,ub,T):
 n=list(yb)+list(ub)+[0]*442;k=29
 for op,ia,ib,a,b in G2:va=n[a]^T if ia else n[a];vb=n[b]^T if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 f0=f1=0
 for w,iv in cf:f0|=(n[w]^T)if iv else n[w]
 for w,iv in cj:f1|=(n[w]^T)if iv else n[w]
 gt=lambda i,iv:(T if iv else 0)if i==511 else(n[i]^T if iv else n[i]);return((f0^T)|(f1^T)),n[317]^T,n[327]^T,tuple(gt(i,iv)for i,iv in cm),tuple(gt(i,iv)for i,iv in co)
def ab(yb):
 aU,o0,o1,c0,c1=__([sum(y<<(256*u)for u in R(16))for y in yb],cL,cF);ms=[(aU>>(256*u))&L for u in R(16)];an=0
 for m in ms:an|=m
 return ms,an,o0,o1,c0,c1
def aa(w,l4):x=(w>>8)&0xff if(l4>>3)&1 else w&0xff;b2,O,b0=(l4>>2)&1,(l4>>1)&1,l4&1;q=[((x>>(j+4))if b2 else(x>>j))&1 for j in R(4)];return(q[3]if b0 else q[2])if O else(q[1]if b0 else q[0])
fa=lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));I=lambda b:L if(b&1)else 0
def by(B,C,F,S):
 cV,dd,db=B[0]^B[1],B[0]&B[1],B[4]^B[5];p9=((F>>9)&(F>>10)&(F>>11))&1;bl=(((F>>9)&0xf)+8)&0xf;bn=int(bl==15);S9=bl+((C>>9)&0xf);aO=((F>>18)&(F>>19)&(F>>20)&(F>>21))&1;Sh=((F>>18)&0xfff)+((C>>18)&0xfff);bI=Sh&0x7f;pg=int(bI>=126);bG=(Sh>>7)&0x1f;aW=int(p9 or bn or aO or pg);ms=[]
 for k in R(8):
  af=(F&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=I(af>>6);ef=al+(C&0x3f);el=ef&0x3f;ce=I(ef>>6);X=[I(al>>b)for b in R(6)]+[0]*24;e0=[I(el>>b)for b in R(6)]+[0]*24
  for b in R(6,9):X[b],cn=fa(NF[b-6],I(F>>b),cn);e0[b],ce=fa(X[b],I(C>>b),ce)
  _Z,aC=cn,ce;cw=(I(F>>12)|_Z)if p9 else I(F>>12)
  if not bn:x9=_Z^aC;g9=_Z&aC;bN=I(S9);e0[9]=bN^x9;k1=bN&x9;dK=I(S9>>1);e0[10],k2=fa(dK,g9,k1);bR=I(S9>>2);e0[11]=bR^k2;k3=bR&k2;bS=I(S9>>3);e0[12]=bS^k3;ah=I(S9>>4)|(bS&k3)
  else:
   dw=_Z^L;ct=aC
   for b in R(9,13):e0[b],ct=fa(dw,I(C>>b),ct)
   ah=ct
  cn,ce=cw,ah
  for b in R(13,18):
   X[b],cn=fa(NF[b-10],I(F>>b),cn);sv,ce=fa(X[b],I(C>>b),ce)
   if b<=15:e0[b]=sv
  aA,bE=cn,ce
  if not aO:
   for b in R(22,27):X[b]=I(F>>b)
  else:
   ck=aA
   for b in R(22,27):cb=I(F>>b);X[b]=cb^ck;ck&=cb
  if not pg:
   for j in R(5):e0[25+j]=I(bG>>j)
  else:
   ek=(aA|bE)if(bI&1)else(aA&bE)
   for j in R(5):hb=I(bG>>j);e0[25+j]=hb^ek;ek&=hb
  sa=([I(((al>>2)^(F>>22))>>b)^X[b+13]for b in R(4)]+[X[6]^X[17]^X[26]])if not aO else[X[b+2]^X[b+13]^X[b+22]for b in R(5)];se=[e0[b+6]^e0[b+11]^e0[b+25]for b in R(5)];Ks=(S+(dd^(al&cV))+(B[5]^(el&db))-al)&M;ls=[sa[0]^se[0]^I(Ks),0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in R(1,4):ls[b],lc[b+1]=fa(sa[b],se[b],I(Ks>>b))
  ls[4]=sa[4]^se[4]^I(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3]);ms.append((ls[0]^L)&(x1^L)&x2&(x3^L)&x4)
 return ms,aW
def cu(c2):
 h=(c2>>11)&Q4;r0=(h-H0)&Q4;r1=(h-H1)&Q4
 if(r0&0x7f)==0 or(r1&0x7f)==0:return 5
 if(r0&7)==0 or(r0&0x78)==0x78:return 4
 return(2 if(r0&1)else 3)if(r0&8)else(0 if(r0&1)else 1)
def dh(_Y,Cw,c2):
 _X,Db,vm=_Y;U=[0]*11;z=[0]*11;ct=cz=0
 for b in R(11):U[b],ct=fa(_X[b],I(Cw>>b),ct)
 SC=(Cw&0x7ff)+(c2&0x7ff)
 for b in R(11):z[b],cz=fa(Db[b],I(SC>>b),cz)
 Z=Db[11];_2=ct^L;gd=Z&cz;td=Z^cz;p=(Z|cz|_2)if(SC>>11)&1 else(gd|(td&_2));q=(gd|(td&_2))if(SC>>11)&1 else(gd&_2);_k=U[3]^U[7]^z[0];_L=U[4]^U[8]^z[1];_M=U[5]^U[9]^z[2];_N=U[10]^U[6]^z[3];bV=U[7]^z[4];bW=U[8]^z[5];bX=U[9]^z[6];_3=U[10]^z[7];du=_3^L;dz=bV^U[5]^z[8];aN=bW^U[6]^z[9];dA=bX^U[7]^z[10];dB=U[1]^_k;dC=_L^U[2];dD=_M^U[3];dE=_k^_N^U[4]^_3;dF=U[0]^_N;dy=_k^L;dx=U[3]^L;bQ=U[8]^_3;dt=bQ^L;d_=(c2>>11)&Q4;np=p^L;_J=[]
 for hi in(0,1):
  _6=(d_-(H1 if hi else H0))&Q4;dg=_6^((_6-1)&Q4);W=[0]*11+[(p if(_6>>j)&1 else np)if(j==0 or((dg>>j)&1))else I(_6>>j)for j in R(19)];_5,aP,aQ,aR=W[18]^_k,W[19]^_L,W[20]^_M,W[21]^_N;c8=dE^W[18];F=(W[18]&_k)|(c8&_5);z9,c0=F^aP,(W[19]&_L)|(F&aP);z0,c1=c0^aQ,(W[20]&_M)|(c0&aQ);z1,bq=c1^aR,(W[21]&_N)|(c1&aR);av=_5&aP;_V=av&aQ;cG=_V&aR;d0=(z9,z9^_5);dS=(z0,z0^av);dZ=(z1,z1^_V);da=(bq,bq^cG);dc=(c8,c8^L);b8=dz^z9;c_=aN^z0;a7=dA^z1;bs=W[14]^(dF^a7)
  for G in(0,1):
   az=((bs^_V)^L)if G else bs;cZ=(W[14]|az)if G else(W[14]&az);_7=b8^_5 if G else b8;aY=c_^av if G else c_;b4=a7^_V if G else a7;dW,c3=fa(W[15],_7,cZ);dX,c5=fa(W[16],aY,c3);dY,cr=fa(W[17],b4,c5);aZ,a4,a5=dB^dW,dC^dX,dD^dY;bY,bZ,b3=aZ^bV,a4^bW,a5^bX;dN,dO,dP=aZ^U[5]^d0[G],a4^U[6]^dS[G],a5^U[7]^dZ[G];dT,cX=fa(W[11],bY,q);dU,cY=fa(W[12],bZ,cX);dV,cq=fa(W[13],b3,cY);a6,dQ,b6=(dy if G else _k)^dT,_7^_L^dU,aY^_M^dV;ub=U+[bY,bZ,b3,L if G else 0,_7,aY,b4,_k,_L,_M,_N,aZ,a4,a5,du if G else _3,dN,dO,dP,a6,dQ,b6];bd=(cr^dc[G])|(cq^az);cc=da[G]
   for b in R(22,29):zb,cc=fa(W[b],ub[b],cc);bd|=zb^((a6^(dt if G else bQ))if b==22 else(((dx if G else U[3])^b6)if b==28 else(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])))
   bd|=(cc^W[29]^a6)^U[4]^_7;rh=bd^L;_J.append((rh&vm,ub))
 return _J
def _p():
 global H0,H1,_D
 wf=[b for b in Q6 if(0xe044c2ab>>b)&1];ae=[];hc={}
 for i in R(8192):
  _O=0x16a83440|sum(1<<wf[k]for k in R(13)if(i>>k)&1);tr=_P(_O)
  if not tr:continue
  e7=(CW-_O)&M
  if(e7&cH)!=cI:continue
  a3=(e7-_C)&M;c6=(ar-mj(A5,A4,a3))&M;kp=(_A-A6-c6-S1(E9)-ch(E9,E8,e7)-K[10])&M;hi=(kp>>11)&Q4;hc[hi]=hc.get(hi,0)+1;ae.append((hi,kp,tr,e7,a3))
 H0,H1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024);ra=[[]for _ in R(256)];sk=[0]*256;st=[0]*256
 for hi,kp,tr,e7,a3 in ae:
  if hi==H0 or hi==H1:si=do(kp);sk[si]=kp;st[si]=tr;ra[si].append((e7,a3))
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1)if(g>>2)&1 else(s6&1))-br
   if(d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 K6=[tuple(tuple(k6(g,s>>1,s&1))for s in R(4))for g in R(64)];BK=[[tuple((c1<<1)|O for _,c1,O in K6[g][s])for s in R(4)]for g in R(64)];FW=[[tuple(s for s in R(4)for _,c1,O in K6[g][s]if((c1<<1)|O)==t)for t in R(4)]for g in R(64)];_K=[[sum(1<<s for s in R(4)if any((nx>>((c1<<1)|O))&1 for _,c1,O in K6[g][s]))for nx in R(16)]for g in R(64)];am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+_C)&M,((a+_C)>>30)&1,(ar-mj(A5,A4,a))&M)for si,v in Q3(ra)if v for _,a in sorted(v)];ds=lambda g,d:tuple(sum(d[x]for x in b)for b in BK[g]);fs=lambda g,f:tuple(sum(f[x]for x in b)for b in FW[g]);cx=lambda g,dp,cR:tuple(sum(dp[(c1<<1)|O]for v,c1,O in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==cR)for s in R(4));aI={}
 for _,_x,a3,e7,aF,c6 in am:
  for t in R(64):
   Y=(t*0x9e3779b9)&M;e6=(Y+c6)&M
   if((e6>>30)&1)!=aF:continue
   f0=(mj(A4,a3,Y)-ch(E8,e7,e6))&0x3fffffff
   if(f0&0x1f)==0x14:aI[f0]=aI.get(f0,0)+_x
 cS=max(aI.items(),key=lambda kv:kv[1])[0];_e=[(cS+((k-67)*32))&0x3fffffff for k in R(135)];aJ=_e[0];ak=[];ap=[0]*135;bH=sorted({(f>>10)&0xf for f in _e});hx={h:i for i,h in Q3(bH)};dk=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in _e]
 for aK,_x,a3,e7,aF,c6 in am:
  _j=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)for b in Q6];_d=[];bU=[0,0,0,0]
  for fi in(0,1):
   dp=cx(_j[30]|((aJ>>30)&1)|fi,ds(_j[31]|((aJ>>31)&1)|fi,(1,1,1,1)),aF)
   for b in R(29,13,-1):dp=ds(_j[b]|((aJ>>b)&1),dp)
   if any(dp):
    _d.append(dp)
    for s in R(4):bU[s]+=dp[s]*_x
  if not _d:continue
  ak.append((aK,_x,_j[:14],_d));fw=(1,0,0,0)
  for b in R(5):fw=fs(_j[b]|((0x14>>b)&1),fw)
  lv=[fw]
  for b in R(5,10):c=_j[b];lv=[fs(c,v)for v in lv]+[fs(c|1,v)for v in lv]
  tt=tuple(bU);uh=[]
  for h in bH:
   d=tt
   for b in(13,12,11,10):d=ds(_j[b]|((h>>(b-10))&1),d)
   uh.append(d)
  for k,(cy,cA)in Q3(dk):u=uh[cy];l=lv[cA];ap[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 cD=sorted(R(135),key=lambda i:(-ap[i],_e[i]));_D=tuple(_e[cD[k]]for k in R(3));k4=[];bB=0;vp=0
 for ci in R(3):
  f0=_D[ci];di=[(f0>>b)&1 for b in R(14)];wm={};ac=[]
  for aK,_x,cs,_d in ak:
   cg=[cs[b]|di[b]for b in R(14)]
   for de in _d:
    bC=ds(cg[12],ds(cg[13],de));rk=sum(1<<s for s in R(4)if bC[s])
    for b in R(11,-1,-1):
     rk=_K[cg[b]][rk]
     if not rk:break
    if not(rk&1):continue
    Z=ds(cg[11],bC);fw={(0,0):1}
    for b in R(11):
     kt=K6[cg[b]];nf={}
     for(Y,aT),aE in fw.items():
      for v,c1,O in kt[aT]:s2=(Y|(v<<b),(c1<<1)|O);nf[s2]=nf.get(s2,0)+aE
     fw=nf
    for(Y,aT),aE in fw.items():
     bM=Z[aT]
     if bM:pk=(aK<<11)|Y;wm[pk]=wm.get(pk,0)+aE*bM*_x
  sp=[pk for pk,_ in sorted(wm.items(),key=lambda kv:(-kv[1],kv[0]))]
  for bi in R(4):
   _w=bi*256;aG=min(_w+256,len(sp));_X=[0]*11;Db=[0]*12;vm=L if(ci<2 or bi<3)else((1<<(aG-_w))-1)
   if ci==2 and bi==3:vp=aG-_w
   for ln in R(256):
    pk=sp[_w+ln]if _w+ln<aG else sp[_w];Y=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=Y+nk+1
    if(Dv&1)!=((Y&1)^1):bB+=1
    bp=1<<ln
    for b in R(11):
     if(Y>>b)&1:_X[b]|=bp
    for b in R(12):
     if(Dv>>b)&1:Db[b]|=bp
   ac.append((_X,Db,vm))
  k4.append(ac)
 return k4,int(H0==0x2f2bf and H1==0x2f2b7 and _D==(0x008d17b4,0x008d1814,0x008d17f4)and bB==0 and vp==182)
def _c():
 B0=pB(0);u0=bO(B0);Bb=[pB(1<<b)^B0 for b in Q6 if(0xf77be9f9>>b)&1];ub=[bO(v)for v in Bb];dJ=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in R(24)];rw=[sum(1<<c for c in R(24)if(eq[c]>>r)&1)|(((dJ>>r)&1)<<24)for r in R(5)];pv=[]
 for r in R(5):
  pc=next(c for c in R(24)if(rw[r]>>c)&1);pv.append(pc)
  for r2 in R(5):
   if r2!=r and((rw[r2]>>pc)&1):rw[r2]^=rw[r]
 fc=[c for c in R(24)if c not in pv];Bp,up=B0,u0
 for r,pc in Q3(pv):
  if(rw[r]>>24)&1:Bp^=Bb[pc];up^=ub[pc]
 nB,nU=[],[]
 for f in fc:
  bv,uv=Bb[f],ub[f]
  for r,pc in Q3(pv):
   if(rw[r]>>f)&1:bv^=Bb[pc];uv^=ub[pc]
  nB.append(bv);nU.append(uv)
 Q=(1<<4096)-1;bf=[sum(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];Bl=[0]*32;Ul=[0]*32
 for k in R(12):
  for b in Q6:
   if(nB[k]>>b)&1:Bl[b]^=bf[k]
   if(nU[k]>>b)&1:Ul[b]^=bf[k]
 _r=aj=0;cB,cU=Bp,up
 for hi in R(1,129):
  Bh=[Bl[b]^(Q if(cB>>b)&1 else 0)for b in Q6];Uh=[Ul[b]^(Q if(cU>>b)&1 else 0)for b in Q6];Yb=[0]*30;br=ad=0
  for b in R(5,30):
   t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^Q)&Uh[b])|((t^Q)&br)if b<29 else 0
   if b==25:ad=br
  aU,o0,o1,c0,c1=__(Yb[5:30],(ad,Uh[26],Uh[28],Uh[5]),Q)
  if aU!=Q:_r+=1
  m0=o0;m1=o1
  for b in Q6:m0&=(c0[b]^Uh[b])^Q;m1&=(c1[b]^Uh[b])^Q
  if(m0|m1)!=Q:aj+=1
  if hi<128:bt=(hi&-hi).bit_length()-1;cB^=nB[12+bt];cU^=nU[12+bt]
 rv=Q1(">4096I",Q2(b"r39-v51-fpchk").digest(16384));Yb=[sum((((rv[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];Ub=[sum((((rv[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)];_,o0,o1,c0,c1=__(Yb,Ub,Q);fp=0
 for l in R(4096):
  for ok,cb in((o0,c0),(o1,c1)):
   if(ok>>l)&1:
    u=sum(((cb[b]>>l)&1)<<b for b in Q6);bu=s0(u)
    if(((bu-u)&0x3fffffff)!=(rv[l]&0x1ffffff)<<5)or pB(bu)!=bu:fp+=1
 return int(_r==0 and aj==0 and fp==0)
def bz(b0):B=J(IV,b0);C=(B[3]-S0(B[0])-mj(B[0],B[1],B[2]))&M;bA=(C-B[3]-B[7]-S1(B[4])-ch(B[4],B[5],B[6])-K[0])&M;_u=(-B[6]-K[1])&M;F=(au-bg-bA)&M;return B,C,_u,F,(au-bg-bA-CB-_u)&M
def D(cQ,k4,cp):
 st=[0]*17;ps=[];vf=0;sl=[None]*8;_t=ay=0;bx=[0]*25;ba=[0]*11;_E=[0]*3;bv=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 def s3(y,_H,_F,aH,H,a1,B,V):
  nonlocal vf
  g(11);Y=(y-_H)&M;kp=(_F-((s0(y)-y)&M))&M
  if not ai((kp-Y)&M):return
  O,b2,b5,b7,b9,bo=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;g(13 if O else 12);wb=0x16a83440|O|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(bo<<14)|((bo^1)<<15);t0=(-(kp&Q5))&M;t1=(t0-0x20000000)&0xe0000000
  for w1 in((0,1)if O else(b2^1,)):
   for tv in(t0,t1):
    for dm in(0,1):
     for dn in(0,1):
      _O=wb|(w1<<1)|tv|(dm<<18)|(dn<<22);a3=(cE-_O)&M;e7=(a3+_C)&M;e6=(Y+ar-mj(A5,A4,a3))&M
      if(((e6^e7)>>30)&1)or((mj(A4,a3,Y)-ch(E8,e7,e6))&M)!=aH:continue
      g(14);e4=(H+A4-S0(a3)-mj(a3,Y,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,Y))&M
      if not bF((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
      tr=_P(_O)
      if tr:
       g(15 if tr==1 else 16);sl[V][5]=1;mx,my=dI(B,H,a1,Y,a3)
       if not dR(B,mx,my,tr):vf+=1
       else:ps.append((tr,tuple(mx),sl[V][6]))
       return
 def _l():
  nonlocal bx,ba,_E,bv
  g(1);cP=_t-1
  for ci in R(3):
   f0=_D[ci];yb=[0]*25;br=0
   for b in R(25):
    if(f0>>(5+b))&1:yb[b]=(bx[b]^br)^L;br=(bx[b]^L)|br
    else:yb[b]=bx[b]^br;br=(bx[b]^L)&br
   ms,an,o0,o1,cW,c7=ab(yb);an&=bv
   while an:
    lb=an&-an;ln=lb.bit_length()-1;an^=lb;_8=sum(((ms[j]>>ln)&1)<<j for j in R(16))
    while _8:
     lu=_8&-_8;u4=lu.bit_length()-1;_8^=lu;g(2);k=(u4<<8)|ln
     for ok,cb in((o0,cW),(o1,c7)):
      if(ok>>k)&1:
       g(3);u=sum(((cb[b]>>k)&1)<<b for b in Q6);V=cP-sum(((_E[j]>>ln)&1)<<j for j in R(3))
       if sl[V][5]:continue
       _W=sum(((ba[j]>>ln)&1)<<j for j in R(11));B,C,_u,F,S,_,_=sl[V];H=(F-aw[_W])&M;_v=(H+C)&M;aS=S0(H);aL=mj(H,B[0],B[1]);bP=S1(_v);bw=ch(_v,B[4],B[5]);df=(((s0(u)-u)&M)-(((S+aS+aL+bP+bw-H)-f0)&M))&M
       if(df&0xbfffffff)!=0:continue
       g(4);aH=f0|(Q5 if(df>>30)else 0);a1=(u-((_u-aS-aL-bP-bw)&M))&M;e1=(B[2]+a1-aS-aL)&M;_H=(-S0(a1)-mj(a1,H,B[0])-B[5]-S1(e1)-ch(e1,_v,B[4])-K[2])&M;_F=(be-cJ-u-_H)&M;c4=cu(_F);g(5 if c4 in(0,2)else(6 if c4 in(1,3)else(7 if c4==4 else 8)))
       for bi in R(4):
        if sl[V][5]:break
        for hm,ub in dh(k4[ci][bi],_H,_F):
         if not hm:continue
         g(9)
         for li in R(4):
          lm=(hm>>(64*li))&M6
          if not lm:continue
          g(10)
          while lm:
           ll=lm&-lm;dq=64*li+ll.bit_length()-1;lm^=ll;s3(sum(((ub[b]>>dq)&1)<<b for b in Q6),_H,_F,aH,H,a1,B,V)
           if sl[V][5]:break
          if sl[V][5]:break
         if sl[V][5]:break
  bx=[0]*25;ba=[0]*11;_E=[0]*3;bv=0
 try:
  for aD,b0 in Q3(cQ):
   if _t==8:
    if bv&1:_l()
    _t=0
   ay=_t;_t+=1;B,C,_u,F,S=bz(b0);sl[1:8]=sl[:7];sl[0]=[B,C,_u,F,S,0,aD];ax,aW=by(B,C,F,S)
   if aW:g(0)
   for _Y in R(8):
    if sl[0][5]:break
    bm=ax[_Y];bb=_Y<<8
    while bm:
     lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;_W=bb|ln;H=(F-aw[_W])&M;_v=(H+C)&M;Xv=(S+S0(H)+mj(H,B[0],B[1])+S1(_v)+ch(_v,B[4],B[5])-H)&M
     for b in R(25):bx[b]=((bx[b]<<1)|((Xv>>(5+b))&1))&L
     for b in R(11):ba[b]=((ba[b]<<1)|((_W>>b)&1))&L
     for b in R(3):_E[b]=((_E[b]<<1)|((ay>>b)&1))&L
     bv=((bv<<1)|1)&L
     if(bv>>255)&1:
      _l();ay=0;_t=1
      if sl[0][5]:break
  if bv&1:_l()
 except ValueError as e:return e.args[0],st,ps,vf
 return 0,st,ps,vf
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def dl(rn):
 b0=[]
 for _ in R(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def _9(O,_1):_4=Q1(">16I",b"\x80"+b"\x00"*55+struct.pack(">Q",1024));aM=[(_1[i]+_U[i])&M for i in R(16)];N=lambda s:b"".join(bytes((v>>24,(v>>16)&255,(v>>8)&255,v&255))for k in R(4)for w in(s[2*k]|(s[2*k+1]<<32),)for v in(w&M,(w>>32)&M));m0=N(O[:8])+N(O[8:])+N(_1[:8])+N(_1[8:]);m1=N(O[:8])+N(O[8:])+N(aM[:8])+N(aM[8:]);ma,mb=list(Q1(">32I",m0)),list(Q1(">32I",m1));k1=len(m0)==128 and m0!=m1 and ma==O+_1 and mb==O+aM and J(IV,ma[:16])==J(IV,mb[:16]);ca=[(MX[i]+_U[i])&M for i in R(16)];wx,wy=N(MX[:8])+N(MX[8:]),N(ca[:8])+N(ca[8:]);k2=wx!=wy and J(J(CV,Q1(">16I",wx)),_4)==J(J(CV,Q1(">16I",wy)),_4);return int(k1 and k2 and J(J(J(IV,ma[:16]),ma[16:]),_4)!=J(J(J(IV,mb[:16]),mb[16:]),_4))
def cC():
 dH=json.loads(sys.stdin.read());k4,bD=_p();bT=_c();aN=int(all(aa(0x9e37,l)==((0x9e37>>l)&1)for l in R(16)));_G,C,_,F,S=bz(B1);ax,_=by(_G,C,F,S);aV=1
 for k in R(8):
  for ln in R(256):
   X=(F-aw[(k<<8)|ln])&M;e0=(X+C)&M
   if((ax[k]>>ln)&1)!=int(((S+S0(X)+mj(X,_G[0],_G[1])+S1(e0)+ch(e0,_G[4],_G[5])-X)&M)&0x1f==0x14):aV=0
 r1,_,p1,v1=D([B1],k4,CP);r2,_,p2,v2=D([B2],k4,CP);bL=int(r1==0 and len(p1)==1 and p1[0][0]==1 and r2==0 and len(p2)==1 and p2[0][0]==2 and v1==0 and v2==0);bJ=_9(B1,list(p1[0][1]))if p1 else 0;rn=0x52333956355A4D57^(10000*0x9e3779b97f4a7c15);_Q=[]
 for _ in R(256):rn,b0=dl(rn);_Q.append(b0)
 rw,dM,_,vw=D(_Q,k4,CP);cd=int(rw==0 and tuple(dM)==cM and vw==0);aB=0
 for i in R(17):
  tc=list(CP);tc[i]=0;dL=[B1]if i==15 else([B2]if i==16 else _Q)
  if D(dL,k4,tc)[0]==-(i+1):aB+=1
 ao=int(bD and bT and aN and aV and bL and bJ and cd and aB==17);_K=dH["trials"];nt=len(_K);_I=8;_R=[]
 for it in _K:
  dG=Q2(bytes.fromhex(it["seed"])+b"r39-v51-drift").digest(64*_I)
  for j in R(_I):_R.append(list(Q0(">16I",dG,64*j)))
 _y=[c*max(1,nt)for c in CP];dr,_,dp,dv=D(_R,k4,_y);_m=[0]*nt;_a=[0]*nt;_b=[0]*nt;_g=[0.0]*nt;_i=0
 for _,mx,aD in dp:
  ti=aD//_I;Z=(s0((mx[11]+0x0601dcd4)&M)-s0(mx[11]))&M
  if Z in T1:_m[ti]+=1;_g[ti]+=2.0
  elif Z in bh:_a[ti]+=1;_g[ti]+=b_
  elif Z in bj:_b[ti]+=1;_g[ti]+=1.0
  else:_i+=1
 _f=_I*nt;a_=sum(_m);_S=sum(_a);_T=sum(_b);_o=sum(_g);aq=(_o-_f*_h)/(math.sqrt(_f)*a9)if _f>0 else 0.0;_z=int(dr==0 and dv==0 and _i==0 and aq>=-2.326347874);_q=int(ao and _z);_J=[]
 for _0,it in Q3(_K):
  ti=it["trial"]
  if ti==0:bK={"v51_p12_dyn_ok":bD,"s15_k8_ru4_exact_ok":bT,"s1_bs_ok":aV,"plant_1cv_ok":bL,"outbuf_2blk_ok":bJ,"win10000_256_17exact":cd,"cap_aborts_17":aB,"drift_cvs":_f,"drift_g1":a_,"drift_g2a":_S,"drift_g2b":_T,"drift_z_sum":round(_o,4),"drift_rate_cv":round(_o/max(1,_f),6),"claim_rate_cv":round(_h,6),"drift_z_1s":round(aq,4),"drift_pass":_q}
  else:bK={"ok":_q,"cvs":_I,"g1":_m[_0],"g2a":_a[_0],"g2b":_b[_0],"z_w":round(_g[_0],5)}
  _J.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":bK})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":_J},separators=(",",":")))
if __name__=="__main__":cC()
