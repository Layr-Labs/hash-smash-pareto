"""Double-Claw v5.4 4-plane zero-addr-mem E2E verifier."""
import base64 as b6,hashlib as hl,json,lzma,struct as st,sys;_u=st.unpack;_o=sorted;_v=list;_i=int;_C3=0xc0000000;_C7=0xf7801000;M=(1<<32)-1;M6=(1<<64)-1;M8=(1<<256)-1;R=range;E=enumerate;S=sum;L=list;T=tuple;uf=st.unpack_from;bl=lambda x:x.bit_length()-1;K=[_i((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1#L~&Rqa78dQO38u>W^c;5wjLD>HwBIQ2{a88~f4?(j#2#{i#gWi(6A%bfwUMjqIG*!$~&uG#`Y(K*Cdt;@ePaM&agz6f47?F)Ktl}ubQQv98Zxpwv?k)n^>7UDYwL-LoHp<H3>r%r&sEweM9IhavmMMVLos&3~Z#3<>Y+(W7{=I;7#mm74BplZ~L5Fq@w)fMI(Frp6-RQj-U8R5T7O`Gv*hElBadmIds3+aNhmh(RE?)a_lxOE$j@^n}Z*j-~Y|`Ot%%dA_{jD+ze5@lJY&ToE$>l@Va?K{AZK$X;f)5Coj1rRmMkgc%3f_6SfpQQtxd6zzS{`obbGIo>muH*iPj~mJ2Ogth>u=lqxkGrq8%?(gb~nweM15kzjVYx4oE<7%<U#jAFn9Ge<q=Qek^7DtM|5mKniWB*&QY_Sk%Ws~8-_UA1&O7j<&DxP4?7P5u5=^E*jil7S@WTUL117_^mxVC=EKi-i<%mi1>)JhwO%km*1c;5NRw#9Xd`5$RJb&#M#8#h9`o(v_$@6yf!8#WGHh>E*ab~hSksyexshZ=BQ+Q8Pny=!gG7Nv<jbiNEYVfbiK__${Q(evaTbAPe-Pl%lQ5ohat&~);abiHRZzVfRqp(>%o)xX4Y>U-v5i}eT|WGki`MtE{=quX=LWnZ;DM|_;j?j{c}7&hAdZ?+!{@VsEB4Jt2DCj4G0=&<sA~^Nmb6bMm_sd^W{3Xny{mfPK1<#km7Afa3Jx|ZNDMvCVk%xF8LN0)OF*pc71Xjq6ouY$ggZd%12vm-E1U>7ZW$WO+r0d+qf9^mF<j7-5iz!WzSIVFinCd4@m~D$iKr2(9h)0mpyc?fT~0Uj-TTzBfgvYg-WobWDyS|4#TMtV@+^58HpW?-noH1!Y$c%e)+}i=r13T@P2(ma4AKM!+ZD@Udsvv#9`-c!c)XUyEXA@!Z|SqdKCXVXHz!5sIQCY#$?t8O+w_Cvne@K3ku?}&bVoYx*jjDIWDM~cS)yU$lCiTGFL}w)m-=@v>A(b>?b>=<wGojf{FU+>PJOl;Vp?OL-GRKw>T8EU)@5Pb&uc5DsX4HNzK9<(hO<9d=TT>j6*267x{KR8>p{CeN4msyIYY&xG&%hMWfP$kQ@OMZ!`SMz+(#T>oW?-)mS9iG%l)vNmy`NM1l=C)Z1)g$_fKj21kp2x(tjP#?qJJQIRhE%#IWh@YbW|@+8;NI*Ld+9*_^J^$b&@a(O4dJj~}(V%Q(!(8<blt`lA(wKz8gda{ygFb^MzU!)iG|i7i!dhSEwMGH#A>leIU~IBDI{wPCWs%_6DPxg3?4b+9sv8^&X!d#x)%QT0e7w?4FQW@yz4cB6YnjpFf4=-*<#6s!n;a&fK^7Ru5q4)l!?dF{xp&_le>gsgx)h48Kt)VFg$)XJKGqeihk%EA@J0dqFKTf$X#aN5U<<y3TT@^_TAw@eZihX4W4tF1yQrb7VC;i%FikW57cg6VXCC)J%s1_o_G%_XwL9CrBm-DgUDXRqxlD>eR6htBlW=Afa_YH??MJRt3<i{}`E@)UH`$MVgZ#2{pjqdL0j6M+QvGGg_8sp@{NYbu^3wWuElSFLdDf+c}|PRz9B(!iH6<5;hHUXILQQkA3-Jg~UpJ$5*UFZuvk?S%G-!a|{KgC84B;#QHo)MIZ15pWjSucD7v=a<mmZqdS}L@PigOR{XW3)Z-}<=%Xz=F`+g?5nL=JS_0=I!2(~fJr>RQ^{Y;ftQ0+u4dy*LXdvcz;`SPuWbkl;ct!g(@2R9N%iBVMmv-d$~{%v+`Diq%4Gi07S<yMRu^kxiuHUaj@D3!UH;ANd_AZjM3?>FC^V*GG&{8%ES}?8x$Aw)<Q_zRksq>-zX--z(x&>*c0+a=HFae-JX$~>Q6nkm>G2iguo8akpphPO_ZQy6XJ4Ty>wr;yN=VT;9Y1!jL8xEj;>?BVN{iW>%;5SR8?h6wP;DHFl{=7R%OF9_jo7}tlm>Lh#o6K)F~!~BL%wumZRz?jHEKXn(vxl}PMS$$LQmrEIv75Zes-5W7+>jT2AWDyf4-<sRpGYzgl1^UM(usxneKa|95*+SDb>n6+N`;LskFLfa28)6j!SSLYC3EbwP{lvA6Z;o!1Kl}Ffqzt*)_};?$rp5K$Ultiv9CzOBlGYuq98X4O<wuQb*sllrD<S0eeDC%{+3%n@pCx0zv(`Q?{-0FI%Q-bl+gy0r-2U(I+V@<O@&5@^?@c-O!^O4H*!+38(ht&xnQ>G@DL#DgM$uFS)|$7F1?`@&mUoT#*rHf9w6AAP@Uy-h}8OLuBA`RdVGHD)o_SJM}`)c5|FcN84j$Jg5|)pHFcY;8z@vXt6RLo-Z8&|Jnl9bzG%zR&pN@gndcm@Za-(;}MMVgkAz`M$Jsd-@&<UPRN2VW`Ea5h~Ny~e^mJo;;k3ff{w7G#Oi7n`F{o3ucjY)E6l)IvpdBKW7Y`hp0JX5dSClQs<dH9IiH)1FUa5)(h_iaJOW#oK6AS{)>kRx<{p)me>*SS)hWbK#bWC?<nVGBnjWp}PN?dth~KW$q5u==AZ+vSZa?th@vFN}#F);%rA^%}<i?*;dI1t@JGTJToUCkJ*u0G)X^r+{zHR2Bu~2+v;l$ob=;MRDA#DkX=#_jvA3}f?#>U_zbUv7z%o*usp>Og*Aw}V}Q$kd95_x)Vbd9>M=SVm#;oUq{f70oTemK<LSJZv#7b81)TYaqSJEl=459koq2L*33-ADBCwl}FZv~Ri=4<!P<?xTTTGAnjCh9X7iFhW)bp9bb(y^D449;e6WtG1|x2t^j|{0W!hbL-|ALmQHWpX~!^7K!a%nBfuAYGsCmHi_|sB8%Vw-_KF7E?k*_O#2L6SmBp(?=mOu0?YwX^{18*(*W%!8VlIk=CQvhD%W2*Aups#y!TMoBrCW32jB=WVYqgd7(C&Z1M6{Ut=aWeo{T^8LXvY9c@S%#t<T0o>4n~xLm%+=f;DI~yGGoHw4AD?pl=>V5NEcvmk)}qYa`frT(}>2nIr7;%$851p7Bql^9^+G${NmRi3o7O!uBhqXUBbZ<)zy;$~ZgrtOaIWg%o0{;fpU7QpcaaGtt9Nnxc(O0b<c_NS1WCXRq%cZ86f_8!>Kij#Q$Llcr9*4WCDGO*{)l3?k#L9cX7$$3YlEdlQZQg2~-n-@G_@C_xc&id9CX=X}2wFxxhxJq;L900000C?q|+!8=2B00HU~t1AEiZZ^36vBYQl0ssI200dcD'));U=uf(">96I",_B,0);B1,B2,CV,MX,CP,W10=L(U[:16]),L(U[16:32]),U[32:40],U[40:56],L(U[56:76]),U[76:96];_K=uf(">72H",_B,384);K8=T((T((x>>1,x&1)for x in _K[18*p:18*p+8]),T((x>>1,x&1)for x in _K[18*p+8:18*p+16]),_K[18*p+16],_K[18*p+17])for p in R(4))
def _ug(a,n,d=None):
 b=uf(f"<{n}H",a,n);c=uf(f"<{n}H",a,3*n);f=L(uf("<64H",a,5*n));e=[]
 for i in R(n):
  o=a[i]
  if d is not None:o^=(d[i>>2]>>((i&3)*2))&3
  e+=[(o>>2,(o>>1)&1,o&1,29+i-b[i],29+i-c[i])]
 if d is not None:
  g=uf("<Q",d,(n+3)//4)[0]
  for i in R(64):
   if(g>>i)&1:f[i]^=1
 return T(e),T((x>>1,x&1)for x in f[:32]),T((x>>1,x&1)for x in f[32:])
_P0,_D02,_P1,_D13=_B[528:2966],_B[2966:3090],_B[3090:5428],_B[5428:];RU4=(_ug(_P0,462),_ug(_P1,442),_ug(_P0,462,_D02),_ug(_P1,442,_D13));U4B=[S((M8<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];M16=(1<<4096)-1;IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);D16=(0,0,0,0,0,0,0,0,0x40000000,_C7,_C3,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4;WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,R2M,R2V=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000;T8,T9,T10=0x087ff000,0x03010000,0x087ff000;H0=H1=0;F0S=();T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};NF=[S(1<<l for l in R(256)if(l>>k)&1)^M8 for k in R(8)];PAT=[[((pl<<30)|0x3ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13))for i in R(2048)]for pl in R(4)];rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);S14,S15,SG16=s1(WP[2]),s1(WP[3]),s1(G16);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6B=(A6-S0(A5))&M;CW=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M;CA3=(CW-E7B)&M
def wex(m,n):
 w=L(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):a=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;b=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+a)&M;s[0]=(a+b)&M
def c39(a,m):
 w=wex(m,39);s=L(a)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(a,s)]
def bs0():
 b=[s0(1<<j)for j in R(32)];a=[S(1<<j for j in R(32)if(b[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(a[r]>>c)&1);a[c],a[p]=a[p],a[c]
  for r in R(32):
   if r!=c and((a[r]>>c)&1):a[r]^=a[c]
 return[S(1<<i for i in R(32)if(a[i]>>(32+j))&1)for j in R(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[bl(l)];y^=l
 return x
pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9);k2i=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1));f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+_C7)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+_C3)&M)-s0(w))&M)==T10;f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def rgp(e,a,b,c,d):
 A=[e[3],e[2],e[1],e[0],a,b,c,d,A4,A5,A6,A7];E=[e[7],e[6],e[5],e[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 f=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+_v(WP);return f,[(f[i]+D16[i])&M for i in R(16)]
def vgp(a,c,d,b):
 if any(((d[i]-c[i])&M)!=D16[i]for i in R(16)):return 0
 g,h=wex(c,24),wex(d,24)
 if g[16]!=G16 or g[17]!=G17 or((h[16]-g[16])&M)!=_C7 or((h[17]-g[17])&M)!=_C3 or g[18:]!=h[18:]:return 0
 e,f=_v(a),_v(a);A=[];E=[]
 for r in R(19):
  stp(e,r,g[r]);stp(f,r,h[r]);A+=[e[0]];E+=[e[4]]
  if(r==17 and f[0]!=e[0])or(r==18 and(f[4]!=e[4]or((f[0]-e[0])&M)!=_C3)):return 0
 return _i(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(c[8])and f9k(c[9])and f10k(c[10])and f11t(c[11])==b)
def er4(v,A,x,c):
 m,f,g=RU4[v];s,t,d,e=K8[v];n=_v(A)+_v(x)+[0]*len(m);k=29
 for u,q,r,a,b in m:y=n[a]^c if q else n[a];z=n[b]^c if r else n[b];n[k]=(y^z)if u==0 else((y&z)if u==1 else(y|z));k+=1
 h=l=0
 for w,iv in s:h|=(n[w]^c)if iv else n[w]
 for w,iv in t:l|=(n[w]^c)if iv else n[w]
 o=lambda i,iv:(c if iv else 0)if i==511 else(n[i]^c if iv else n[i]);return((h^c)|(l^c)),n[d]^c,n[e]^c,tuple(o(i,iv)for i,iv in f),tuple(o(i,iv)for i,iv in g)
def s5e(h,l):
 a,f,g,c,d=er4(h,[sum(y<<(256*u)for u in R(16))for y in l],U4B,M16);e=[(a>>(256*u))&M8 for u in R(16)];b=0
 for m in e:b|=m
 return e,b,f,g,c,d
def pk6(w,d):x=(w>>8)&0xff if(d>>3)&1 else w&0xff;c,b,a=(d>>2)&1,(d>>1)&1,d&1;q=[((x>>(j+4))if c else(x>>j))&1 for j in R(4)];return(q[3]if a else q[2])if b else(q[1]if a else q[0])
fa=lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));bc=lambda b:M8 if(b&1)else 0
def cs1(V,m,I,q):
 f,l,h=V[0]^V[1],V[0]&V[1],V[4]^V[5];aj=((I>>9)&(I>>10)&(I>>11))&1;d=(((I>>9)&0xf)+8)&0xf;e=_i(d==15);C=d+((m>>9)&0xf);v=((I>>18)&(I>>19)&(I>>20)&(I>>21))&1;D=((I>>18)&0xfff)+((m>>18)&0xfff);t=D&0x7f;ak=_i(t>=126);s=(D>>7)&0x1f;A=_i(aj or e or v or ak);ai=[]
 for k in R(8):
  G=(I&0x3f)+((~(7|(k<<3)))&0x3f)+1;H=G&0x3f;P=bc(G>>6);X=H+(m&0x3f);Z=X&0x3f;N=bc(X>>6);F=[bc(H>>b)for b in R(6)]+[0]*24;W=[bc(Z>>b)for b in R(6)]+[0]*24
  for b in R(6,9):F[b],P=fa(NF[b-6],bc(I>>b),P);W[b],N=fa(F[b],bc(m>>b),N)
  o,n=P,N;c=(bc(I>>12)|o)if aj else bc(I>>12)
  if not e:au=o^n;aa=o&n;w=bc(C);W[9]=w^au;ac=w&au;x=bc(C>>1);W[10],ad=fa(x,aa,ac);y=bc(C>>2);W[11]=y^ad;ae=y&ad;z=bc(C>>3);W[12]=z^ae;a=bc(C>>4)|(z&ae)
  else:
   u=o^M8;Q=n
   for b in R(9,13):W[b],Q=fa(u,bc(m>>b),Q)
   a=Q
  P,N=c,a
  for b in R(13,18):
   F[b],P=fa(NF[b-10],bc(I>>b),P);ao,N=fa(F[b],bc(m>>b),N)
   if b<=15:W[b]=ao
  g,r=P,N
  if not v:
   for b in R(22,27):F[b]=bc(I>>b)
  else:
   O=g
   for b in R(22,27):J=bc(I>>b);F[b]=J^O;O&=J
  if not ak:
   for j in R(5):W[25+j]=bc(s>>j)
  else:
   Y=(g|r)if(t&1)else(g&r)
   for j in R(5):ab=bc(s>>j);W[25+j]=ab^Y;Y&=ab
  am=([bc(((H>>2)^(I>>22))>>b)^F[b+13]for b in R(4)]+[F[6]^F[17]^F[26]])if not v else[F[b+2]^F[b+13]^F[b+22]for b in R(5)];an=[W[b+6]^W[b+11]^W[b+25]for b in R(5)];B=(q+(l^(H&f))+(V[5]^(Z&h))-H)&M;ah=[am[0]^an[0]^bc(B),0,0,0,0];ag=[0,am[0]|an[0],0,0,0]
  for b in R(1,4):ah[b],ag[b+1]=fa(am[b],an[b],bc(B>>b))
  ah[4]=am[4]^an[4]^bc(B>>4);ap=ah[1]^ag[1];aq=ah[2]^ag[2]^ah[1];ar=ah[3]^ag[3]^(ah[2]&ag[2]);at=ah[4]^ag[4]^(ah[3]|ag[3]);ai.append((ah[0]^M8)&(ap^M8)&aq&(ar^M8)&at)
 return ai,A
def c4_(a):
 h=(a>>11)&0x7ffff;b=(h-H0)&0x7ffff;c=(h-H1)&0x7ffff
 if(b&0x7f)==0 or(c&0x7f)==0:return 6
 if(b&0x78)==0x78:return 5
 if(b&7)==0:return 4
 return(2 if(b&8)else 0)if(b&1)else(3 if(b&8)else 1)
def es2(h,aO,aV):
 g,aP,bj=h;U=[0]*11;z=[0]*11;aZ=ba=0
 for b in R(11):U[b],aZ=fa(g[b],bc(aO>>b),aZ)
 aR=(aO&0x7ff)+(aV&0x7ff)
 for b in R(11):z[b],ba=fa(aP[b],bc(aR>>b),ba)
 y=aP[11];D=aZ^M8;bb=y&ba;bh=y^ba;p=(y|ba|D)if(aR>>11)&1 else(bb|(bh&D));q=(bb|(bh&D))if(aR>>11)&1 else(bb&D);ao=U[3]^U[7]^z[0];ap=U[4]^U[8]^z[1];aq=U[5]^U[9]^z[2];ar=U[10]^U[6]^z[3];ae=U[7]^z[4];af=U[8]^z[5];ag=U[9]^z[6];V=U[10]^z[7];C=V^M8;I=ae^U[5]^z[8];J=af^U[6]^z[9];N=ag^U[7]^z[10];O=U[1]^ao;P=ap^U[2];Q=aq^U[3];W=ao^ar^U[4]^V;X=U[0]^ar;G=ao^M8;F=U[3]^M8;ad=U[8]^V;B=ad^M8;u=(aV>>11)&0x7ffff;bf=p^M8;H=[]
 for be in(0,1):
  ac=(u-(H1 if be else H0))&0x7ffff;A=ac^((ac-1)&0x7ffff);aQ=[0]*11+[(p if(ac>>j)&1 else bf)if(j==0 or((A>>j)&1))else bc(ac>>j)for j in R(19)];Y,Z,aa,ab=aQ[18]^ao,aQ[19]^ap,aQ[20]^aq,aQ[21]^ar;aW=W^aQ[18];aX=(aQ[18]&ao)|(aW&Y);bn,aT=aX^Z,(aQ[19]&ap)|(aX&Z);bk,aU=aT^aa,(aQ[20]&aq)|(aT&aa);bm,t=aU^ab,(aQ[21]&ar)|(aU&ab);d=Y&Z;e=d&aa;f=e&ab;aN=(bn,bn^Y);aF=(bk,bk^d);aM=(bm,bm^e);v=(t,t^f);x=(aW,aW^M8);aC=I^bn;aD=J^bk;aE=N^bm;w=aQ[14]^(X^aE)
  for ak in(0,1):
   n=((w^e)^M8)if ak else w;o=(aQ[14]|n)if ak else(aQ[14]&n);al=aC^Y if ak else aC;am=aD^d if ak else aD;an=aE^e if ak else aE;aJ,r=fa(aQ[15],al,o);aK,s=fa(aQ[16],am,r);aL,c=fa(aQ[17],an,s);at,au,av=O^aJ,P^aK,Q^aL;ah,ai,aj=at^ae,au^af,av^ag;aw,ax,ay=at^U[5]^aN[ak],au^U[6]^aF[ak],av^U[7]^aM[ak];aG,l=fa(aQ[11],ah,q);aH,m=fa(aQ[12],ai,l);aI,a=fa(aQ[13],aj,m);az,aA,aB=(G if ak else ao)^aG,al^ap^aH,am^aq^aI;bi=U+[ah,ai,aj,M8 if ak else 0,al,am,an,ao,ap,aq,ar,at,au,av,C if ak else V,aw,ax,ay,az,aA,aB];aS=(c^x[ak])|(a^n);aY=v[ak]
   for b in R(22,29):bo,aY=fa(aQ[b],bi[b],aY);aS|=bo^((az^(B if ak else ad))if b==22 else(((F if ak else U[3])^aB)if b==28 else(bi[(b+7)&31]^bi[(b+18)&31]^bi[b+3])))
   aS|=(aY^aQ[29]^az)^U[4]^al;bg=aS^M8;H+=[(bg&bj,bi)]
 return H
def bv5():
 global H0,H1,F0S;be=[b for b in R(32)if(0xe044c2ab>>b)&1];ar=[];aF={}
 for i in R(8192):
  ah=0x16a83440|sum(1<<be[k]for k in R(13)if(i>>k)&1);aY=f11t(ah)
  if not aY:continue
  aA=(CW-ah)&M
  if(aA&R2M)!=R2V:continue
  aq=(aA-E7B)&M;av=(C6B-mj(A5,A4,aq))&M;aJ=(E10-A6-av-S1(E9)-ch(E9,E8,aA)-K[10])&M;aG=(aJ>>11)&0x7ffff;aF[aG]=aF.get(aG,0)+1;ar+=[(aG,aJ,aY,aA,aq)]
 H0,H1=next((h,h^8)for h,c in aF.items()if((h>>3)&1)and c==1024 and aF.get(h^8)==1024);aR=[[]for _ in R(256)];aV=[0]*256;aX=[0]*256
 for aG,aJ,aY,aA,aq in ar:
  if aG==H0 or aG==H1:aU=k2i(aJ);aV[aU]=aJ;aX[aU]=aY;aR[aU].append((aA,aq))
 def k6(g,b,a):
  c=(g>>5)&(g>>4)&1;f=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   h=v+((g>>3)&1)+b;d=(f if v else c)-(((g>>1)&1)if(g>>2)&1 else(h&1))-a
   if(d&1)==(g&1):o+=[(v,h>>1,_i(d<0))]
  return o
 ao=[T(T(k6(g,s>>1,s&1))for s in R(4))for g in R(64)];aj=[[T((c1<<1)|b1 for _,c1,b1 in ao[g][s])for s in R(4)]for g in R(64)];an=[[T(s for s in R(4)for _,c1,b1 in ao[g][s]if((c1<<1)|b1)==t)for t in R(4)]for g in R(64)];ag=[[S(1<<s for s in R(4)if any((aP>>((c1<<1)|b1))&1 for _,c1,b1 in ao[g][s]))for aP in R(16)]for g in R(64)];at=[(aV[aU]&0x7ff,2 if aX[aU]==1 else 1,a,(a+E7B)&M,((a+E7B)>>30)&1,(C6B-mj(A5,A4,a))&M)for aU,v in E(aR)if v for _,a in _o(v)];ay=lambda g,d:T(S(d[x]for x in b)for b in aj[g]);aD=lambda g,f:T(S(f[x]for x in b)for b in an[g]);q=lambda g,dp,b30:T(S(dp[(c1<<1)|b1]for v,c1,b1 in ao[g][s]if((v+((g>>3)&1)+(s>>1))&1)==b30)for s in R(4));X={}
 for _,ai,aq,aA,P,av in at:
  for t in R(64):
   ap=(t*0x9e3779b9)&M;az=(ap+av)&M
   if((az>>30)&1)!=P:continue
   aB=(mj(A4,aq,ap)-ch(E8,aA,az))&(M>>2)
   if(aB&0x1f)==0x14:X[aB]=X.get(aB,0)+ai
 F=max(X.items(),key=lambda kv:kv[1])[0];r=[(F+((k-67)*32))&(M>>2) for k in R(135)];Y=r[0];A=[];B=[0]*135;Z=_o({(f>>10)&0xf for f in r});aH={h:i for i,h in E(Z)};W=[(aH[(f>>10)&0xf],(f>>5)&0x1f)for f in r]
 for aa,ai,aq,aA,P,av in at:
  G=[(((A4>>b)&1)<<5)|(((aq>>b)&1)<<4)|(((av>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((aA>>b)&1)<<1)for b in R(32)];n=[];af=[0,0,0,0]
  for aC in(0,1):
   dp=q(G[30]|((Y>>30)&1)|aC,ay(G[31]|((Y>>31)&1)|aC,(1,1,1,1)),P)
   for b in R(29,13,-1):dp=ay(G[b]|((Y>>b)&1),dp)
   if any(dp):
    n+=[dp]
    for s in R(4):af[s]+=dp[s]*ai
  if not n:continue
  A+=[(aa,ai,G[:14],n)];aE=(1,0,0,0)
  for b in R(5):aE=aD(G[b]|((0x14>>b)&1),aE)
  aM=[aE]
  for b in R(5,10):c=G[b];aM=[aD(c,v)for v in aM]+[aD(c|1,v)for v in aM]
  aZ=T(af);ba=[]
  for h in Z:
   d=aZ
   for b in(13,12,11,10):d=ay(G[b]|((h>>(b-10))&1),d)
   ba+=[d]
  for k,(w,y)in E(W):u=ba[w];l=aM[y];B[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 z=_o(R(135),key=lambda i:(-B[i],r[i]));F0S=T(r[z[k]]for k in R(3));aI=[];I=0;bd=0
 for ax in R(3):
  aB=F0S[ax];V=[(aB>>b)&1 for b in R(14)];bf={};e=[]
  for aa,ai,m,n in A:
   aw=[m[b]|V[b]for b in R(14)]
   for O in n:
    N=ay(aw[12],ay(aw[13],O));aS=S(1<<s for s in R(4)if N[s])
    for b in R(11,-1,-1):
     aS=ag[aw[b]][aS]
     if not aS:break
    if not(aS&1):continue
    J=ay(aw[11],N);aE={(0,0):1}
    for b in R(11):
     aK=ao[aw[b]];aN={}
     for(ap,ac),H in aE.items():
      for v,c1,b1 in aK[ac]:aT=(ap|(v<<b),(c1<<1)|b1);aN[aT]=aN.get(aT,0)+H
     aE=aN
    for(ap,ac),H in aE.items():
     ab=J[ac]
     if ab:aQ=(aa<<11)|ap;bf[aQ]=bf.get(aQ,0)+H*ab*ai
  aW=[aQ for aQ,_ in _o(bf.items(),key=lambda kv:(-kv[1],kv[0]))]
  for au in R(4):
   ad=au*256;Q=min(ad+256,len(aW));C=[0]*11;ak=[0]*12;bb=M8 if(ax<2 or au<3)else((1<<(Q-ad))-1)
   if ax==2 and au==3:bd=Q-ad
   for aL in R(256):
    aQ=aW[ad+aL]if ad+aL<Q else aW[ad];ap=aQ&0x7ff;aO=(~(aQ>>11))&0x7ff;al=ap+aO+1
    if(al&1)!=((ap&1)^1):I+=1
    D=1<<aL
    for b in R(11):
     if(ap>>b)&1:C[b]|=D
    for b in R(12):
     if(al>>b)&1:ak[b]|=D
   e+=[(C,ak,bb)]
  aI.append(e)
 return aI,_i(H0==0x2f2bf and H1==0x2f2b7 and F0S==(0x008d17b4,0x008d1814,0x008d17f4)and I==0 and bd==182)
def cs5():
 h=(1<<4096)-1;g=[S(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];e=d=W=0;aj=_u(">4096I",hl.shake_256(b"r39-v54-fpchk").digest(16384));C=[S((((aj[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];y=[S((((aj[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)]
 for ag in R(4):
  o=pBp(0,ag);al=s0i(o);q=[pBp(1<<b,ag)^o for b in R(32)if(0xf77be9f9>>b)&1];am=[s0i(v)for v in q];m=(o^al)&0x1f;Q=[(q[i]^am[i])&0x1f for i in R(24)];ak=[S(1<<c for c in R(24)if(Q[c]>>r)&1)|(((m>>r)&1)<<24)for r in R(5)];ah=[]
  for r in R(5):
   af=next(c for c in R(24)if(ak[r]>>c)&1);ah+=[af]
   for ai in R(5):
    if ai!=r and((ak[ai]>>af)&1):ak[ai]^=ak[r]
  V=[c for c in R(24)if c not in ah];x,an=o,al
  for r,af in E(ah):
   if(ak[r]>>24)&1:x^=q[af];an^=am[af]
  aa,ab=[],[]
  for f in V:
   H,ao=q[f],am[f]
   for r,af in E(ah):
    if(ak[r]>>f)&1:H^=q[af];ao^=am[af]
   aa+=[H];ab+=[ao]
  w=[0]*32;A=[0]*32
  for k in R(12):
   for b in R(32):
    if(aa[k]>>b)&1:w[b]^=g[k]
    if(ab[k]>>b)&1:A[b]^=g[k]
  N,O=x,an
  for X in R(1,129):
   s=[w[b]^(h if(N>>b)&1 else 0)for b in R(32)];z=[A[b]^(h if(O>>b)&1 else 0)for b in R(32)];B=[0]*30;D=a=0
   for b in R(5,30):
    t=s[b]^z[b];B[b]=t^D;D=((s[b]^h)&z[b])|((t^h)&D)if b<29 else 0
    if b==25:a=D
   n,ac,ad,I,J=er4(ag,B[5:30],(a,z[26],z[28],z[5]),h)
   if n!=h:e+=1
   Y=ac;Z=ad
   for b in R(32):Y&=(I[b]^z[b])^h;Z&=(J[b]^z[b])^h
   if(Y|Z)!=h:d+=1
   if X<128:F=bl(X&-X);N^=aa[12+F];O^=ab[12+F]
  _,ac,ad,I,J=er4(ag,C,y,h)
  for l in R(4096):
   for ae,P in((ac,I),(ad,J)):
    if(ae>>l)&1:
     u=S(((P[b]>>l)&1)<<b for b in R(32));G=s0(u)
     if(((G-u)&(M>>2))!=(aj[l]&0x1ffffff)<<5)or pBp(G,ag)!=G:W+=1
 return _i(e==0 and d==0 and W==0)
def s8c():
 w=wex(MX,20);f,g=_v(CV),_v(CV);b=[];d=[];c=[];e=[];h=wex([(MX[i]+D16[i])&M for i in R(16)],20)
 for r in R(19):stp(f,r,w[r]);stp(g,r,h[r]);b+=[f[0]];d+=[f[4]];c+=[g[0]];e+=[g[4]]
 a=(d[14]+S1(d[17])+ch(d[17],d[16],d[15])+K[18])&M;return((b[14]+a)&M,(a+S0(b[17])+mj(b[17],b[16],b[15]))&M,b[16],c[16],b[17],d[16],e[16],d[17],e[17],(c[15]-b[15])&M,(e[15]-d[15])&M)
def cvc(d):f=c39(IV,d);a=(f[3]-S0(f[0])-mj(f[0],f[1],f[2]))&M;c=(a-f[3]-f[7]-S1(f[4])-ch(f[4],f[5],f[6])-K[0])&M;b=(-f[6]-K[1])&M;e=(G16-S14-c)&M;return f,a,b,e,(G16-S14-c-CB-b)&M
def x4(d,h,g,a):b,c=S0(d),S1(h);f=(a+mj(d,g[0],g[1])+ch(h,g[4],g[5])-d)&M;m=b^0x10020100;n=m^0x20040200;o=c^0x01080020;q=o^0x02100040;e,l=(d>>30)&1,(h>>30)&1;return((f+(n if e else m)+(q if l else o))&M,(f+b+c)&M,(f+(m if e else n)+(o if l else q))&M,(f+(b^0x20040200)+(c^0x02100040))&M)
def rcv(s,V,Q,n):
 m,c,o,a,q,C,h,D,l,d,f=n;Y=[0]*20;W=[];Z=0;X=[None]*8;r=x=0;P=[[0]*25 for _ in R(4)];I=[0]*11;t=[0]*3;O=0
 def g(i):
  if Y[i]>=Q[i]:raise ValueError(-(i+1))
  Y[i]+=1
 def sf_(ah,ai,aj,ak,ag,ae,at,ad,al,u):
  nonlocal Z;g(16 if at==1 else 17);aq,ar=rgp(al,ah,ai,aj,ak)
  if not vgp(al,aq,ar,at):Z+=1
  else:W.append((at,tuple(aq)))
  am=(ah+u)&M;an=(ai+al[2]-S0(ah)-mj(ah,al[0],al[1]))&M;ao=(aj+al[1]-S0(ai)-mj(ai,ah,al[0]))&M;ap=(ak-S0(aj)-mj(aj,ai,ah)-al[4]-S1(ao)-ch(ao,an,am)-K[3])&M;af=(SG16+ae+s0(ap)+ag)&M;ac=(m+af)&M
  if(ac&0x80829d01)!=0x00020000:return
  g(18);e=(c+af)&M;b=(e+_C3)&M;y=(f+ch(ac,l,h)-ch(ac,D,C))&M
  if((d+y)&M)!=0xfff80020:return
  ab=(S0(b)-S0(e)+mj(b,q,a)-mj(e,q,o))&M
  if((y+ab)&M)!=0:return
  if X[ad][5]:return
  g(19);X[ad][5]=1
 def s3(y,ac,ab,ad,b,ai,aq,u,ag):
  g(12);aj=(y-ac)&M;aw=(ab-((s0(y)-y)&M))&M
  if not f10k((aw-aj)&M):return
  al,am,an,ao,ap,e=(aw>>1)&1,(aw>>2)&1,(aw>>5)&1,(aw>>7)&1,(aw>>9)&1,(aw>>14)&1;g(14 if al else 13);aC=0x16a83440|al|(an<<3)|(an<<5)|((an^ao)<<7)|(((an|ao)^ap^1)<<9)|(e<<14)|((e^1)<<15);ax=(-(aw&_C3))&M;ay=(ax-0x20000000)&0xe0000000
  for aB in((0,1)if al else(am^1,)):
   for aA in(ax,ay):
    for ae in(0,1):
     for af in(0,1):
      ah=aC|(aB<<1)|aA|(ae<<18)|(af<<22);ak=(CA3-ah)&M;av=(ak+E7B)&M;au=(aj+C6B-mj(A5,A4,ak))&M
      if(((au^av)>>30)&1)or((mj(A4,ak,aj)-ch(E8,av,au))&M)!=ad:continue
      g(15);ar=(b+A4-S0(ak)-mj(ak,aj,ai))&M;at=(ai+A5-S0(A4)-mj(A4,ak,aj))&M
      if not f8k((E8-A4-ar-S1(av)-ch(av,au,at)-K[8])&M):continue
      az=f11t(ah)
      if az:sf_(b,ai,aj,ak,y,ah,az,ag,aq,u)
 def fl_():
  nonlocal P,I,t,O;g(1);ab=r-1
  for aC in R(3):
   aG=F0S[aC]
   for aS in R(4):
    aV=[0]*25;ay=0;ac=P[aS]
    for b in R(25):
     if(aG>>(5+b))&1:aV[b]=(ac[b]^ay)^M8;ay=(ac[b]^M8)|ay
     else:aV[b]=ac[b]^ay;ay=(ac[b]^M8)&ay
    aO,aw,aP,aQ,ad,ae=s5e(aS,aV);aw&=O
    while aw:
     aI=aw&-aw;aM=bl(aI);aw^=aI;au=S(((aO[j]>>aM)&1)<<j for j in R(16))
     while au:
      aN=au&-au;aT=bl(aN);au^=aN;g(2);k=(aT<<8)|aM
      for aR,aB in((aP,ad),(aQ,ae)):
       if(aR>>k)&1:
        g(3);u=S(((aB[b]>>k)&1)<<b for b in R(32));at=ab-S(((t[j]>>aM)&1)<<j for j in R(3));e=S(((I[j]>>aM)&1)<<j for j in R(11));aD,af,ag,aA,ak,_=X[at];y=(aA-PAT[aS][e])&M;al=(y+af)&M;aq=S0(y);ap=mj(y,aD[0],aD[1]);ar=S1(al);ah=ch(al,aD[4],aD[5]);aE=(((s0(u)-u)&M)-(((ak+aq+ap+ar+ah-y)-aG)&M))&M
        if(aE&0xbfffffff)!=0:continue
        g(4);am=aG|(_C3 if(aE>>30)else 0);av=(u-((ag-aq-ap-ar-ah)&M))&M;aF=(aD[2]+av-aq-ap)&M;aj=(-S0(av)-mj(av,y,aD[0])-aD[5]-S1(aF)-ch(aF,al,aD[4])-K[2])&M;ai=(G17-S15-u-aj)&M;az=c4_(ai);g(5 if az in(0,2)else(6 if az in(1,3)else(7 if az==4 else(8 if az==5 else 9))))
        for ax in R(4):
         for aH,aU in es2(V[aC][ax],aj,ai):
          if not aH:continue
          g(10)
          for aJ in R(4):
           aL=(aH>>(64*aJ))&M6
           if not aL:continue
           g(11)
           while aL:aK=aL&-aL;ao=64*aJ+bl(aK);aL^=aK;s3(S(((aU[b]>>ao)&1)<<b for b in R(32)),aj,ai,am,y,av,aD,af,at)
  P=[[0]*25 for _ in R(4)];I=[0]*11;t=[0]*3;O=0
 try:
  for H in s:
   if r==8:
    if O&1:fl_()
    r=0
   x=r;r+=1;cv,ce0,ch0,c9,cx0=cvc(H);X[1:8]=X[:7];X[0]=[cv,ce0,ch0,c9,cx0,0];w,F=cs1(cv,ce0,c9,cx0)
   if F:g(0)
   z,B,A=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
   for v in R(8):
    N=w[v];J=v<<8
    while N:
     lb=N&-N;ln=bl(lb);N^=lb;a0i=J|ln;a0s=(c9-PAT[1][a0i])&M;e0s=(a0s+ce0)&M;G=x4(a0s,e0s,cv,cx0)
     for pl in R(4):
      aa=G[pl];bxp=P[pl]
      for b in R(25):bxp[b]=((bxp[b]<<1)|((aa>>(5+b))&1))&M8
     for b in R(11):I[b]=((I[b]<<1)|((a0i>>b)&1))&M8
     for b in R(3):t[b]=((t[b]<<1)|((x>>b)&1))&M8
     O=((O<<1)|1)&M8
     if(O>>255)&1:
      fl_();x=0;r=1
      if X[0][5]:break
    if X[0][5]:break
  if O&1:fl_()
 except ValueError as e:return e.args[0],Y,W,Z
 return 0,Y,W,Z
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def gb0(b):
 a=[]
 for _ in R(8):b,r=sm(b);a.extend((r&M,(r>>32)&M))
 return b,a
def cob(f,a):c=_u(">16I",b"\x80"+b"\x00"*55+st.pack(">Q",1024));b=[(a[i]+D16[i])&M for i in R(16)];d=lambda s:b"".join(bytes((v>>24,(v>>16)&255,(v>>8)&255,v&255))for k in R(4)for w in(s[2*k]|(s[2*k+1]<<32),)for v in(w&M,(w>>32)&M));l=d(f[:8])+d(f[8:])+d(a[:8])+d(a[8:]);m=d(f[:8])+d(f[8:])+d(b[:8])+d(b[8:]);n,o=_v(_u(">32I",l)),_v(_u(">32I",m));g=len(l)==128 and l!=m and n==f+a and o==f+b and c39(IV,n[:16])==c39(IV,o[:16]);e=[(MX[i]+D16[i])&M for i in R(16)];q,r=d(MX[:8])+d(MX[8:]),d(e[:8])+d(e[8:]);h=q!=r and c39(c39(CV,_u(">16I",q)),c)==c39(c39(CV,_u(">16I",r)),c);return _i(g and h and c39(c39(c39(IV,n[:16]),n[16:]),c)!=c39(c39(c39(IV,o[:16]),o[16:]),c))
def main():
 X=json.loads(sys.stdin.read());aq,G=bv5();u=s8c();aa=cs5();Q=_i(all(pk6(0x9e37,l)==((0x9e37>>l)&1)for l in R(16)));D,C,_,ak,F=cvc(B1);A,_=cs1(D,C,ak,F);Y=V=1
 for k in R(8):
  for ar in R(256):
   ag=(ak-PAT[1][(k<<8)|ar])&M;al=(ag+C)&M
   if((A[k]>>ar)&1)!=_i(((F+S0(ag)+mj(ag,D[0],D[1])+S1(al)+ch(al,D[4],D[5])-ag)&M)&0x1f==0x14):Y=0
   if(ar&63)==0:
    af=x4(ag,al,D,F)
    for ay in R(4):
     ai=(ak-PAT[ay][(k<<8)|ar])&M;am=(ai+C)&M;aK=(F+S0(ai)+mj(ai,D[0],D[1])+S1(am)+ch(am,D[4],D[5])-ai)&M
     if((af[ay]^aK)&0x3fffffe0)!=0:V=0
 aA,_,aw,aH=rcv([B1],aq,CP,u);aB,_,ax,aI=rcv([B2],aq,CP,u);W=_i(aA==0 and any(t==1 for t,_ in aw)and aB==0 and any(t==2 for t,_ in ax)and aH==0 and aI==0);N=cob(B1,_v(aw[0][1]))if aw else 0;aC=0x52333956355A4D57^(10000*0x9e3779b97f4a7c15);ac=[]
 for _ in R(64):aC,aj=gb0(aC);ac+=[aj]
 aD,ab,az,aJ=rcv(ac,aq,CP,u);ae=_i(aD==0 and tuple(ab)==W10 and aJ==0);B=0
 for i in R(18):
  aF=_v(CP);aF[i]=0;Z=[B1]if i==16 else([B2]if i==17 else ac)
  if rcv(Z,aq,aF,u)[0]==-(i+1):B+=1
 w=[];x=[];ad=wex(MX,20);aE=_v(CV)
 for r in R(19):stp(aE,r,ad[r]);w+=[aE[0]];x+=[aE[4]]
 o,c,y,b,z,H,m,I,n,e,f=u;v=(SG16+MX[11]+s0(MX[3])+MX[2])&M;q=(o+v)&M;d=(c+v)&M;a=(d+_C3)&M;g=(f+ch(q,n,m)-ch(q,I,H))&M;h=(S0(a)-S0(d)+mj(a,z,b)-mj(d,z,y))&M
 if q==x[18]and(q&0x80829d01)==0x00020000 and((e+g)&M)==0xfff80020 and((g+h)&M)==0:B+=2
 ah=_i(G and aa and Q and Y and V and W and N and ae and B==20);s=[_v(uf(">16I",hl.shake_256(bytes.fromhex(an["seed"])+b"r39-v54-nat").digest(64),0))for an in X["trials"]];au,_,at,av=rcv(s[:16],aq,CP,u);J=_i(au==0 and av==0);P=[]
 for an in X["trials"]:aG=an["trial"];O={"v54_p12_dyn_ok":G,"s15_ru4_4plane_exact_ok":aa,"pick16_16_ok":Q,"s1_bs_ok":Y,"push_4p_ok":V,"plant_p1d8_ok":W,"outbuf_2blk_ok":N,"win10000_64_20exact":ae,"cap_aborts_20":B,"nat16_4p_ok":J,"nat16_pairs":len(at)}if aG==0 else{"ok":_i(ah and J)};P+=[{"trial":aG,"message_a_hex":None,"message_b_hex":None,"observations":O}]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":P},separators=(",",":")))
if __name__=="__main__":main()
