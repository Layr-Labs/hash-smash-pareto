"""v5.1 E2E."""
import base64,hashlib,json,lzma,struct,sys
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;L=(1<<256)-1;R=range;P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P];_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0lQaRb2oxf>rsz%2AV)#>oiPUYI;sh$fRNflDY^dfKg-jSXr(CVB;QX9gS@OGfVv%o?~mPoGKymQjmMyeuSFAK&f0`r3*!Yxd(nbj${i3I3+|g;(#lGedejn5IlW=a7LdARYD1Y7t$miP<xj`e)*W=f7`c=>8iqwIuH&N@O#WQPqfV2~vj|u;tVOJ`(LToG(+f*YtYPV#Zqf^g09S9+LI1zAHE|*&vT{rrq=f3FgNFD9ygS!@rGrR=tKuvef&?&tX`KEe_4s-?JMo6CSGNo<So}H?tQ(nJZRjA$^N7g9{BEtLgQofryvSn2&!&*;An0bLuuV0w?VbC;9N>DQKv6KjvCu`nFqV!2g5QBQt@q+W3RM3Y$c(SgXJ5y$g;sSVSWuHUV21^4t3<H_-(zeEv!iodto|Kz#@7$q=6nk9+j?Ge-Vxl)E`OEd9-F;<@Om)eXjfE1mBf^nVt)aO=x!^7?F9?c&>`dvzsK3;i}BRxTY(5@L{|6Mq%!=*H2@%2gP7HmkfaEgKnGlkv;(eW`k8t@s0?t*h{+T@AS3)>do}i@^2#h4m;>(*rDz8qc;d&#OsEH5s|KN(_%fxD;v%_UfgdTvO;Z*BOj7)Pec>hfxQJ92LKKJ?_XG^_&CIIh03?HV${F+W`S{PyKYqR<cTB=;Awz2ns+)Rc}N#N+J}gzAbHFbHYAKAqQ!j0*ZfDIsxG}F!*F<<Mx!NT=P-q4a*z}v+p2?x4$>g1n7%b-TsTY9#tV}$_3=KE&y8p@#E%}`wNNJh)h`MEo1ckvhDaw`TGE<ZOeD7s>0B+=b~WD%-G2GT5_7Z3bQIdR%%K-G#t^$o%&-&9$}J-9XEIs>7JyddTpq(QZHS!;Eq!mO`)Tdiv!O#k9<)a!%X}qL3$}31<ocrP<bRNI)F~v?X_~%>EBlNDKuTihb#rM$WM<Plj3DwmJPb)u~u9A;r<pO1OFh<x0lA105R^W-<#>sQ)(+XP^M8og^7PPpCl-uAPvFNZVBrgMQU5^-gj~;Agx9uC`Z|_P<8Q$%g(z0=~!0y3VyEYnSl`YmxkoS*CJy_k_CqgjdFN#3Dc7KDWIfwv%Nw4&G}Wbq$Q)IUI1|ha*g|9-SlFcis~=le;Nx9KQ>0-_zLu>9S`AEtxUDWhizWVyfOrQ4#HIR{RVREKvL)#2N8#wAh2bs6zqJoQO)DSq2(#Md@`+BzL)=}X1O1#u#&pT2xUn@Q!NblML74kQN$W92CRMAiXmuK<1@Hi6jTt=X&LYUicxxPmCdtTyXmKHonq<N>QSfkO*?Y?m%niGq^zLso*64edo#RR@%A)UB`ke^+xAmnt8zym{`ebg5@WRamfUi$`tH77=;Qh3wX*Vvl|<irf42LVs*?M!^Lm5$*8uneksNt#cRxJOJg<nW(=iomdYo75vKqxUz51V5I>pNJd4aHg8<5O_PfBdY@d?eI*O=~i5Y}4)wJrCS!J$UgjLj6_b$!wB+WjnUWBzz<idOv-z4xh(tx-a&uwjDH2@*=l%y^Li<be63yO4MO3~*o|hUXdK(Rhw<bqC?NK4QATjw%F?rxAg~lTL)mCan}zmALD~h!>~skeamuaLcP6HX?I#hkuS`saR&{^B!a4Zf2K^tGCh6E&+p=`-&eO<*=H`mKrCY05WE5=4zZVQRO+|dX$2bIFMCrVpGs(SgrW~n-rM*gq&phjUf4F%}vCcPk`(DgQS57nWVJL8XXcdMvO;nPKdztR-wEl000007Uxe`G#jZF00Hp|iWL9=1TiAdvBYQl0ssI200dcD'))
U=struct.unpack_from(">90I",_B,0);B1,B2,CV,MX,CP,cf=list(U[:16]),list(U[16:32]),U[32:40],U[40:56],list(U[56:73]),U[73:90];_h=_B[360:];cj=struct.unpack_from("<442H",_h,442);cm=struct.unpack_from("<442H",_h,1326);G2=tuple((_h[i]>>2,(_h[i]>>1)&1,_h[i]&1,29+i-cj[i],29+i-cm[i])for i in R(442));aO=struct.unpack_from("<64H",_h,2210);bM=tuple((x>>1,x&1)for x in aO[:32]);bN=tuple((x>>1,x&1)for x in aO[32:]);bK=((283,0),(219,0),(228,1),(300,0),(236,0),(124,1),(177,0),(305,0));bL=((289,0),(222,0),(231,0),(302,0),(240,1),(165,0),(182,1),(307,0));cd=[sum((L<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];b3=(1<<4096)-1;IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);_E=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,_o,_4=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);_5,aL,b6,b8=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000;T8,T9,ca=0x087ff000,0x03010000,0x087ff000;H0=H1=0;_q=();T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};NF=[sum(1<<l for l in R(256)if(l>>k)&1)^L for k in R(8)];_7=[0x7ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13)for i in R(2048)];rr= lambda x,n:((x>>n)|(x<<(32-n)))&M;S0= lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1= lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0= lambda x:rr(x,7)^rr(x,18)^(x>>3);s1= lambda x:rr(x,17)^rr(x,19)^(x>>10);ch= lambda x,y,z:(x&y)^((~x&M)&z);mj= lambda x,y,z:(x&y)^(x&z)^(y&z);aN,c_=s1(WP[2]),s1(WP[3]);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;_p=(A7-S0(A6)-mj(A6,A5,A4))&M;_3=(A6-S0(A5))&M;CW=(_4-A7-S1(_o)-ch(_o,E9,E8)-K[11])&M;bZ=(CW-_p)&M
def aK(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def aD(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def J(B,m):
 w=aK(m,39);s=list(B)
 for r in R(39):aD(s,r,w[r])
 return[(i+v)&M for i,v in zip(B,s)]
def cu():
 cl=[s0(1<<j)for j in R(32)];ag=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in R(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in R(32)if(ag[i]>>(32+j))&1)for j in R(32)]
IC=cu()
def bl(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pB= lambda b:( lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9);cV= lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1));a7= lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;cP= lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;_Z= lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==ca;_C= lambda w:( lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def dh(B,W,a1,X,a3):
 A=[B[3],B[2],B[1],B[0],W,a1,X,a3,A4,A5,A6,A7];E=[B[7],B[6],B[5],B[4]]+[0]*8+[E8,E9,_o,_4]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP); return mx,[(mx[i]+_E[i])&M for i in R(16)]
def dt(B,mx,my,et):
 if any(((my[i]-mx[i])&M)!=_E[i]for i in R(16)):return 0
 wx,wy=aK(mx,24),aK(my,24)
 if wx[16]!=_5 or wx[17]!=aL or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 sx,sy=list(B),list(B);A=[];E=[]
 for r in R(19):
  aD(sx,r,wx[r]);aD(sy,r,wy[r]);A.append(sx[0]);E.append(sx[4])
  if(r==17 and sy[0]!=sx[0])or(r==18 and(sy[4]!=sx[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,_o,_4]and a7(mx[8])and cP(mx[9])and _Z(mx[10])and _C(mx[11])==et)
def Z(yb,ub,T):
 n=list(yb)+list(ub)+[0]*442;k=29
 for op,ia,ib,a,b in G2:va=n[a]^T if ia else n[a];vb=n[b]^T if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 f0=f1=0
 for w,iv in bK:f0|=(n[w]^T)if iv else n[w]
 for w,iv in bL:f1|=(n[w]^T)if iv else n[w]
 gt= lambda i,iv:(T if iv else 0)if i==511 else(n[i]^T if iv else n[i]);return((f0^T)|(f1^T)),n[317]^T,n[327]^T,tuple(gt(i,iv)for i,iv in bM),tuple(gt(i,iv)for i,iv in bN)
def _V(yb):
 aA,o0,o1,c0,c1=Z([sum(y<<(256*u)for u in R(16))for y in yb],cd,b3);ms=[(aA>>(256*u))&L for u in R(16)];an=0
 for m in ms:an|=m
 return ms,an,o0,o1,c0,c1
def _U(w,l4):x=(w>>8)&0xff if(l4>>3)&1 else w&0xff;b2,O,b0=(l4>>2)&1,(l4>>1)&1,l4&1;q=[((x>>(j+4))if b2 else(x>>j))&1 for j in R(4)];return(q[3]if b0 else q[2])if O else(q[1]if b0 else q[0])
fa= lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));I= lambda b:L if(b&1)else 0
def aW(B,C,F,S):
 cw,cK,cI=B[0]^B[1],B[0]&B[1],B[4]^B[5];p9=((F>>9)&(F>>10)&(F>>11))&1;aP=(((F>>9)&0xf)+8)&0xf;aQ=int(aP==15);S9=aP+((C>>9)&0xf);au=((F>>18)&(F>>19)&(F>>20)&(F>>21))&1;Sh=((F>>18)&0xfff)+((C>>18)&0xfff);b_=Sh&0x7f;pg=int(b_>=126);a8=(Sh>>7)&0x1f;aC=int(p9 or aQ or au or pg);ms=[]
 for k in R(8):
  af=(F&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=I(af>>6);ef=al+(C&0x3f);el=ef&0x3f;ce=I(ef>>6);W=[I(al>>b)for b in R(6)]+[0]*24;e0=[I(el>>b)for b in R(6)]+[0]*24
  for b in R(6,9):W[b],cn=fa(NF[b-6],I(F>>b),cn);e0[b],ce=fa(W[b],I(C>>b),ce)
  _J,ac=cn,ce;bS=(I(F>>12)|_J)if p9 else I(F>>12)
  if not aQ:x9=_J^ac;g9=_J&ac;bk=I(S9);e0[9]=bk^x9;k1=bk&x9;dj=I(S9>>1);e0[10],k2=fa(dj,g9,k1);bp=I(S9>>2);e0[11]=bp^k2;k3=bp&k2;bq=I(S9>>3);e0[12]=bq^k3;_Y=I(S9>>4)|(bq&k3)
  else:
   cZ=_J^L;ct=ac
   for b in R(9,13):e0[b],ct=fa(cZ,I(C>>b),ct)
   _Y=ct
  cn,ce=bS,_Y
  for b in R(13,18):
   W[b],cn=fa(NF[b-10],I(F>>b),cn);sv,ce=fa(W[b],I(C>>b),ce)
   if b<=15:e0[b]=sv
  aa,a6=cn,ce
  if not au:
   for b in R(22,27):W[b]=I(F>>b)
  else:
   ck=aa
   for b in R(22,27):cb=I(F>>b);W[b]=cb^ck;ck&=cb
  if not pg:
   for j in R(5):e0[25+j]=I(a8>>j)
  else:
   ek=(aa|a6)if(b_&1)else(aa&a6)
   for j in R(5):hb=I(a8>>j);e0[25+j]=hb^ek;ek&=hb
  sa=([I(((al>>2)^(F>>22))>>b)^W[b+13]for b in R(4)]+[W[6]^W[17]^W[26]])if not au else[W[b+2]^W[b+13]^W[b+22]for b in R(5)];se=[e0[b+6]^e0[b+11]^e0[b+25]for b in R(5)];Ks=(S+(cK^(al&cw))+(B[5]^(el&cI))-al)&M;ls=[sa[0]^se[0]^I(Ks),0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in R(1,4):ls[b],lc[b+1]=fa(sa[b],se[b],I(Ks>>b))
  ls[4]=sa[4]^se[4]^I(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3]);ms.append((ls[0]^L)&(x1^L)&x2&(x3^L)&x4)
 return ms,aC
def bR(c2):
 h=(c2>>11)&0x7ffff;r0=(h-H0)&0x7ffff;r1=(h-H1)&0x7ffff
 if(r0&0x7f)==0 or(r1&0x7f)==0:return 5
 if(r0&7)==0 or(r0&0x78)==0x78:return 4
 return(2 if(r0&1)else 3)if(r0&8)else(0 if(r0&1)else 1)
def cN(_I,Cw,c2):
 _H,Db,vm=_I;U=[0]*11;z=[0]*11;ct=cz=0
 for b in R(11):U[b],ct=fa(_H[b],I(Cw>>b),ct)
 SC=(Cw&0x7ff)+(c2&0x7ff)
 for b in R(11):z[b],cz=fa(Db[b],I(SC>>b),cz)
 _v=Db[11];_L=ct^L;gd=_v&cz;td=_v^cz;p=(_v|cz|_L)if(SC>>11)&1 else(gd|(td&_L));q=(gd|(td&_L))if(SC>>11)&1 else(gd&_L);_d=U[3]^U[7]^z[0];_x=U[4]^U[8]^z[1];_y=U[5]^U[9]^z[2];_z=U[10]^U[6]^z[3];by=U[7]^z[4];bz=U[8]^z[5];bA=U[9]^z[6];_N=U[10]^z[7];cY=_N^L;d_=by^U[5]^z[8];_M=bz^U[6]^z[9];da=bA^U[7]^z[10];db=U[1]^_d;dc=_x^U[2];dd=_y^U[3];de=_d^_z^U[4]^_N;dg=U[0]^_z;c5=_d^L;c3=U[3]^L;bo=U[8]^_N;cX=bo^L;cG=(c2>>11)&0x7ffff;np=p^L;_w=[]
 for hi in(0,1):
  _Q=(cG-(H1 if hi else H0))&0x7ffff;cM=_Q^((_Q-1)&0x7ffff);V=[0]*11+[(p if(_Q>>j)&1 else np)if(j==0 or((cM>>j)&1))else I(_Q>>j)for j in R(19)];_P,av,aw,ax=V[18]^_d,V[19]^_x,V[20]^_y,V[21]^_z;c8=de^V[18];F=(V[18]&_d)|(c8&_P);z9,c0=F^av,(V[19]&_x)|(F&av);z0,c1=c0^aw,(V[20]&_y)|(c0&aw);z1,aT=c1^ax,(V[21]&_z)|(c1&ax);_6=_P&av;_F=_6&aw;b4=_F&ax;dC=(z9,z9^_P);du=(z0,z0^_6);dB=(z1,z1^_F);cH=(aT,aT^b4);cJ=(c8,c8^L);bG=d_^z9;bH=_M^z0;aJ=da^z1;aU=V[14]^(dg^aJ)
  for G in(0,1):
   a_=((aU^_F)^L)if G else aU;cC=(V[14]|a_)if G else(V[14]&a_);_R=bG^_P if G else bG;aE=bH^_6 if G else bH;bE=aJ^_F if G else aJ;dy,cD=fa(V[15],_R,cC);dz,cE=fa(V[16],aE,cD);dA,bP=fa(V[17],bE,cE);aF,aG,aH=db^dy,dc^dz,dd^dA;bB,bC,bD=aF^by,aG^bz,aH^bA;dn,do,dq=aF^U[5]^dC[G],aG^U[6]^du[G],aH^U[7]^dB[G];dv,cy=fa(V[11],bB,q);dw,cA=fa(V[12],bC,cy);dx,bO=fa(V[13],bD,cA);aI,dr,bF=(c5 if G else _d)^dv,_R^_x^dw,aE^_y^dx;ub=U+[bB,bC,bD,L if G else 0,_R,aE,bE,_d,_x,_y,_z,aF,aG,aH,cY if G else _N,dn,do,dq,aI,dr,bF];bd=(bP^cJ[G])|(bO^a_);cc=cH[G]
   for b in R(22,29):zb,cc=fa(V[b],ub[b],cc);bd|=zb^((aI^(cX if G else bo))if b==22 else(((c3 if G else U[3])^bF)if b==28 else(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])))
   bd|=(cc^V[29]^aI)^U[4]^_R;rh=bd^L;_w.append((rh&vm,ub))
 return _w
def _f():
 global H0,H1,_q
 wf=[b for b in R(32)if(0xe044c2ab>>b)&1];ae=[];hc={}
 for i in R(8192):
  _A=0x16a83440|sum(1<<wf[k]for k in R(13)if(i>>k)&1);tr=_C(_A)
  if not tr:continue
  e7=(CW-_A)&M
  if(e7&b6)!=b8:continue
  a3=(e7-_p)&M;c6=(_3-mj(A5,A4,a3))&M;kp=(_o-A6-c6-S1(E9)-ch(E9,E8,e7)-K[10])&M;hi=(kp>>11)&0x7ffff;hc[hi]=hc.get(hi,0)+1;ae.append((hi,kp,tr,e7,a3))
 H0,H1=next((h,h^8)for h,c in hc.items()if((h>>3)&1)and c==1024 and hc.get(h^8)==1024);ra=[[]for _ in R(256)];sk=[0]*256;st=[0]*256
 for hi,kp,tr,e7,a3 in ae:
  if hi==H0 or hi==H1:si=cV(kp);sk[si]=kp;st[si]=tr;ra[si].append((e7,a3))
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1)if(g>>2)&1 else(s6&1))-br
   if(d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 K6=[tuple(tuple(k6(g,s>>1,s&1))for s in R(4))for g in R(64)];BK=[[tuple((c1<<1)|O for _,c1,O in K6[g][s])for s in R(4)]for g in R(64)];FW=[[tuple(s for s in R(4)for _,c1,O in K6[g][s]if((c1<<1)|O)==t)for t in R(4)]for g in R(64)];dm=[[sum(1<<s for s in R(4)if any((nx>>((c1<<1)|O))&1 for _,c1,O in K6[g][s]))for nx in R(16)]for g in R(64)];am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+_p)&M,((a+_p)>>30)&1,(_3-mj(A5,A4,a))&M)for si,v in enumerate(ra)if v for _,a in sorted(v)];ds= lambda g,d:tuple(sum(d[x]for x in b)for b in BK[g]);fs= lambda g,f:tuple(sum(f[x]for x in b)for b in FW[g]);bT= lambda g,dp,cr:tuple(sum(dp[(c1<<1)|O]for v,c1,O in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==cr)for s in R(4));ak={}
 for _,_m,a3,e7,ah,c6 in am:
  for t in R(64):
   X=(t*0x9e3779b9)&M;e6=(X+c6)&M
   if((e6>>30)&1)!=ah:continue
   f0=(mj(A4,a3,X)-ch(E8,e7,e6))&0x3fffffff
   if(f0&0x1f)==0x14:ak[f0]=ak.get(f0,0)+_m
 cs=max(ak.items(),key= lambda kv:kv[1])[0];_b=[(cs+((k-67)*32))&0x3fffffff for k in R(135)];ap=_b[0];_1=[];_2=[0]*135;a9=sorted({(f>>10)&0xf for f in _b});hx={h:i for i,h in enumerate(a9)};cQ=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in _b]
 for aq,_m,a3,e7,ah,c6 in am:
  _c=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)for b in R(32)];_a=[];bw=[0,0,0,0]
  for fi in(0,1):
   dp=bT(_c[30]|((ap>>30)&1)|fi,ds(_c[31]|((ap>>31)&1)|fi,(1,1,1,1)),ah)
   for b in R(29,13,-1):dp=ds(_c[b]|((ap>>b)&1),dp)
   if any(dp):
    _a.append(dp)
    for s in R(4):bw[s]+=dp[s]*_m
  if not _a:continue
  _1.append((aq,_m,_c[:14],_a));fw=(1,0,0,0)
  for b in R(5):fw=fs(_c[b]|((0x14>>b)&1),fw)
  lv=[fw]
  for b in R(5,10):c=_c[b];lv=[fs(c,v)for v in lv]+[fs(c|1,v)for v in lv]
  tt=tuple(bw);uh=[]
  for h in a9:
   d=tt
   for b in(13,12,11,10):d=ds(_c[b]|((h>>(b-10))&1),d)
   uh.append(d)
  for k,(bU,bV)in enumerate(cQ):u=uh[bU];l=lv[bV];_2[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 bY=sorted(R(135),key= lambda i:(-_2[i],_b[i]));_q=tuple(_b[bY[k]]for k in R(3));k4=[];aZ=0;vp=0
 for ci in R(3):
  f0=_q[ci];cO=[(f0>>b)&1 for b in R(14)];wm={};_W=[]
  for aq,_m,bQ,_a in _1:
   cg=[bQ[b]|cO[b]for b in R(14)]
   for cL in _a:
    a4=ds(cg[12],ds(cg[13],cL));rk=sum(1<<s for s in R(4)if a4[s])
    for b in R(11,-1,-1):
     rk=dm[cg[b]][rk]
     if not rk:break
    if not(rk&1):continue
    _v=ds(cg[11],a4);fw={(0,0):1}
    for b in R(11):
     kt=K6[cg[b]];nf={}
     for(X,az),ad in fw.items():
      for v,c1,O in kt[az]:s2=(X|(v<<b),(c1<<1)|O);nf[s2]=nf.get(s2,0)+ad
     fw=nf
    for(X,az),ad in fw.items():
     bh=_v[az]
     if bh:pk=(aq<<11)|X;wm[pk]=wm.get(pk,0)+ad*bh*_m
  sp=[pk for pk,_ in sorted(wm.items(),key= lambda kv:(-kv[1],kv[0]))]
  for bi in R(4):
   _l=bi*256;ai=min(_l+256,len(sp));_H=[0]*11;Db=[0]*12;vm=L if(ci<2 or bi<3)else((1<<(ai-_l))-1)
   if ci==2 and bi==3:vp=ai-_l
   for ln in R(256):
    pk=sp[_l+ln]if _l+ln<ai else sp[_l];X=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=X+nk+1
    if(Dv&1)!=((X&1)^1):aZ+=1
    aS=1<<ln
    for b in R(11):
     if(X>>b)&1:_H[b]|=aS
    for b in R(12):
     if(Dv>>b)&1:Db[b]|=aS
   _W.append((_H,Db,vm))
  k4.append(_W)
 return k4,int(H0==0x2f2bf and H1==0x2f2b7 and _q==(0x008d17b4,0x008d1814,0x008d17f4)and aZ==0 and vp==182)
def __():
 B0=pB(0);u0=bl(B0);Bb=[pB(1<<b)^B0 for b in R(32)if(0xf77be9f9>>b)&1];ub=[bl(v)for v in Bb];di=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in R(24)];rw=[sum(1<<c for c in R(24)if(eq[c]>>r)&1)|(((di>>r)&1)<<24)for r in R(5)];pv=[]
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
 Q=(1<<4096)-1;aM=[sum(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];Bl=[0]*32;Ul=[0]*32
 for k in R(12):
  for b in R(32):
   if(nB[k]>>b)&1:Bl[b]^=aM[k]
   if(nU[k]>>b)&1:Ul[b]^=aM[k]
 _g=_0=0;cB,cU=Bp,up
 for hi in R(1,129):
  Bh=[Bl[b]^(Q if(cB>>b)&1 else 0)for b in R(32)];Uh=[Ul[b]^(Q if(cU>>b)&1 else 0)for b in R(32)];Yb=[0]*30;br=_X=0
  for b in R(5,30):
   t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^Q)&Uh[b])|((t^Q)&br)if b<29 else 0
   if b==25:_X=br
  aA,o0,o1,c0,c1=Z(Yb[5:30],(_X,Uh[26],Uh[28],Uh[5]),Q)
  if aA!=Q:_g+=1
  m0=o0;m1=o1
  for b in R(32):m0&=(c0[b]^Uh[b])^Q;m1&=(c1[b]^Uh[b])^Q
  if(m0|m1)!=Q:_0+=1
  if hi<128:bt=(hi&-hi).bit_length()-1;cB^=nB[12+bt];cU^=nU[12+bt]
 rv=struct.unpack(">4096I",hashlib.shake_256(b"r39-v51-fpchk").digest(16384));Yb=[sum((((rv[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];Ub=[sum((((rv[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)];_,o0,o1,c0,c1=Z(Yb,Ub,Q);fp=0
 for l in R(4096):
  for ok,cb in((o0,c0),(o1,c1)):
   if(ok>>l)&1:
    u=sum(((cb[b]>>l)&1)<<b for b in R(32));bu=s0(u)
    if(((bu-u)&0x3fffffff)!=(rv[l]&0x1ffffff)<<5)or pB(bu)!=bu:fp+=1
 return int(_g==0 and _0==0 and fp==0)
def aX(b0):B=J(IV,b0);C=(B[3]-S0(B[0])-mj(B[0],B[1],B[2]))&M;aY=(C-B[3]-B[7]-S1(B[4])-ch(B[4],B[5],B[6])-K[0])&M;_j=(-B[6]-K[1])&M;F=(_5-aN-aY)&M; return B,C,_j,F,(_5-aN-aY-CB-_j)&M
def D(cq,k4,cp):
 st=[0]*17;ps=[];vf=0;sl=[None]*8;_i=_9=0;bx=[0]*25;ba=[0]*11;_r=[0]*3;bv=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 def s3(y,_u,_s,aj,H,a1,B,Y):
  nonlocal vf;g(11);X=(y-_u)&M;kp=(_s-((s0(y)-y)&M))&M
  if not _Z((kp-X)&M):return
  O,b2,b5,b7,b9,aR=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;g(13 if O else 12);wb=0x16a83440|O|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(aR<<14)|((aR^1)<<15);t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000
  for w1 in((0,1)if O else(b2^1,)):
   for tv in(t0,t1):
    for cS in(0,1):
     for cT in(0,1):
      _A=wb|(w1<<1)|tv|(cS<<18)|(cT<<22);a3=(bZ-_A)&M;e7=(a3+_p)&M;e6=(X+_3-mj(A5,A4,a3))&M
      if(((e6^e7)>>30)&1)or((mj(A4,a3,X)-ch(E8,e7,e6))&M)!=aj:continue
      g(14);e4=(H+A4-S0(a3)-mj(a3,X,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,X))&M
      if not a7((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
      tr=_C(_A)
      if tr:
       g(15 if tr==1 else 16);sl[Y][5]=1;mx,my=dh(B,H,a1,X,a3)
       if not dt(B,mx,my,tr):vf+=1
       else:ps.append((tr,tuple(mx)))
       return
 def _e():
  nonlocal bx,ba,_r,bv;g(1);co=_i-1
  for ci in R(3):
   f0=_q[ci];yb=[0]*25;br=0
   for b in R(25):
    if(f0>>(5+b))&1:yb[b]=(bx[b]^br)^L;br=(bx[b]^L)|br
    else:yb[b]=bx[b]^br;br=(bx[b]^L)&br
   ms,an,o0,o1,cx,cF=_V(yb);an&=bv
   while an:
    lb=an&-an;ln=lb.bit_length()-1;an^=lb;_S=sum(((ms[j]>>ln)&1)<<j for j in R(16))
    while _S:
     lu=_S&-_S;u4=lu.bit_length()-1;_S^=lu;g(2);k=(u4<<8)|ln
     for ok,cb in((o0,cx),(o1,cF)):
      if(ok>>k)&1:
       g(3);u=sum(((cb[b]>>k)&1)<<b for b in R(32));Y=co-sum(((_r[j]>>ln)&1)<<j for j in R(3))
       if sl[Y][5]:continue
       _G=sum(((ba[j]>>ln)&1)<<j for j in R(11));B,C,_j,F,S,_=sl[Y];H=(F-_7[_G])&M;_k=(H+C)&M;ay=S0(H);ar=mj(H,B[0],B[1]);bn=S1(_k);aV=ch(_k,B[4],B[5]);df=(((s0(u)-u)&M)-(((S+ay+ar+bn+aV-H)-f0)&M))&M
       if(df&0xbfffffff)!=0:continue
       g(4);aj=f0|(0xc0000000 if(df>>30)else 0);a1=(u-((_j-ay-ar-bn-aV)&M))&M;e1=(B[2]+a1-ay-ar)&M;_u=(-S0(a1)-mj(a1,H,B[0])-B[5]-S1(e1)-ch(e1,_k,B[4])-K[2])&M;_s=(aL-c_-u-_u)&M;c4=bR(_s);g(5 if c4 in(0,2)else(6 if c4 in(1,3)else(7 if c4==4 else 8)))
       for bi in R(4):
        if sl[Y][5]:break
        for hm,ub in cN(k4[ci][bi],_u,_s):
         if not hm:continue
         g(9)
         for li in R(4):
          lm=(hm>>(64*li))&M6
          if not lm:continue
          g(10)
          while lm:
           ll=lm&-lm;cW=64*li+ll.bit_length()-1;lm^=ll;s3(sum(((ub[b]>>cW)&1)<<b for b in R(32)),_u,_s,aj,H,a1,B,Y)
           if sl[Y][5]:break
          if sl[Y][5]:break
         if sl[Y][5]:break
  bx=[0]*25;ba=[0]*11;_r=[0]*3;bv=0
 try:
  for b0 in cq:
   if _i==8:
    if bv&1:_e()
    _i=0
   _9=_i;_i+=1;B,C,_j,F,S=aX(b0);sl[1:8]=sl[:7];sl[0]=[B,C,_j,F,S,0];_8,aC=aW(B,C,F,S)
   if aC:g(0)
   for _I in R(8):
    if sl[0][5]:break
    bm=_8[_I];bb=_I<<8
    while bm:
     lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;_G=bb|ln;H=(F-_7[_G])&M;_k=(H+C)&M;Xv=(S+S0(H)+mj(H,B[0],B[1])+S1(_k)+ch(_k,B[4],B[5])-H)&M
     for b in R(25):bx[b]=((bx[b]<<1)|((Xv>>(5+b))&1))&L
     for b in R(11):ba[b]=((ba[b]<<1)|((_G>>b)&1))&L
     for b in R(3):_r[b]=((_r[b]<<1)|((_9>>b)&1))&L
     bv=((bv<<1)|1)&L
     if(bv>>255)&1:
      _e();_9=0;_i=1
      if sl[0][5]:break
  if bv&1:_e()
 except ValueError as e:return e.args[0],st,ps,vf
 return 0,st,ps,vf
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6; return x,(z^(z>>31))&M6
def cR(rn):
 b0=[]
 for _ in R(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def _T(O,_K):_O=struct.unpack(">16I",b"\x80"+b"\x00"*55+struct.pack(">Q",1024));at=[(_K[i]+_E[i])&M for i in R(16)];N= lambda s:b"".join(bytes((v>>24,(v>>16)&255,(v>>8)&255,v&255))for k in R(4)for w in(s[2*k]|(s[2*k+1]<<32),)for v in(w&M,(w>>32)&M));m0=N(O[:8])+N(O[8:])+N(_K[:8])+N(_K[8:]);m1=N(O[:8])+N(O[8:])+N(at[:8])+N(at[8:]);ma,mb=list(struct.unpack(">32I",m0)),list(struct.unpack(">32I",m1));k1=len(m0)==128 and m0!=m1 and ma==O+_K and mb==O+at and J(IV,ma[:16])==J(IV,mb[:16]);bI=[(MX[i]+_E[i])&M for i in R(16)];wx,wy=N(MX[:8])+N(MX[8:]),N(bI[:8])+N(bI[8:]);k2=wx!=wy and J(J(CV,struct.unpack(">16I",wx)),_O)==J(J(CV,struct.unpack(">16I",wy)),_O);return int(k1 and k2 and J(J(J(IV,ma[:16]),ma[16:]),_O)!=J(J(J(IV,mb[:16]),mb[16:]),_O))
def bW():
 bj=json.loads(sys.stdin.read());k4,a5=_f();bs=__();_M=int(all(_U(0x9e37,l)==((0x9e37>>l)&1)for l in R(16)));_t,C,_,F,S=aX(B1);_8,_=aW(_t,C,F,S);aB=1
 for k in R(8):
  for ln in R(256):
   W=(F-_7[(k<<8)|ln])&M;e0=(W+C)&M
   if((_8[k]>>ln)&1)!=int(((S+S0(W)+mj(W,_t[0],_t[1])+S1(e0)+ch(e0,_t[4],_t[5])-W)&M)&0x1f==0x14):aB=0
 r1,dD,p1,v1=D([B1],k4,CP);r2,dE,p2,v2=D([B2],k4,CP);bg=int(r1==0 and len(p1)==1 and p1[0][0]==1 and r2==0 and len(p2)==1 and p2[0][0]==2 and v1==0 and v2==0);bf=_T(B1,list(p1[0][1]))if p1 else 0;rn=0x52333956355A4D57^(10000*0x9e3779b97f4a7c15);_D=[]
 for _ in R(256):rn,b0=cR(rn);_D.append(b0)
 rw,dl,pw,vw=D(_D,k4,CP);bJ=int(rw==0 and tuple(dl)==cf and vw==0);ab=0
 for i in R(17):
  tc=list(CP);tc[i]=0;dk=[B1]if i==15 else([B2]if i==16 else _D)
  if D(dk,k4,tc)[0]==-(i+1):ab+=1
 ao=int(a5 and bs and _M and aB and bg and bf and bJ and ab==17);bX=[list(struct.unpack_from(">16I",hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v51-nat").digest(64),0))for it in bj["trials"]];nr,_,np,nv=D(bX[:64],k4,CP);be=int(nr==0 and nv==0);_w=[]
 for it in bj["trials"]:ti=it["trial"];c7={"v51_p12_dyn_ok":a5,"s15_k8_ru4_exact_ok":bs,"pick16_16_ok":_M,"s1_bs_ok":aB,"plant_1cv_ok":bg,"outbuf_2blk_ok":bf,"win10000_256_17exact":bJ,"cap_aborts_17":ab,"nat64_ok":be,"nat64_pairs":len(np)}if ti==0 else {"ok":int(ao and be)};_w.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":c7})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":_w},separators=(",",":")))
if __name__=="__main__":bW()
