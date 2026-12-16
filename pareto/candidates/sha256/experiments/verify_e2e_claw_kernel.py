"""Double-Claw v5.4 4-plane zero-addr-mem E2E verifier."""
import base64 as b6,hashlib as hl,json,lzma,struct as st,sys
M=(1<<32)-1;M6=(1<<64)-1;M8=(1<<256)-1;R=range;E=enumerate;S=sum;L=list;T=tuple;uf=st.unpack_from;bl=lambda x:x.bit_length()-1
K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))]
_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1#L~&Rqa78dQO38u>W^c;5wjLD>HwBIQ2{a88~f4?(j#2#{i#gWi(6A%bfwUMjqIG*!$~&uG#`Y(K*Cdt;@ePaM&agz6f47?F)Ktl}ubQQv98Zxpwv?k)n^>7UDYwL-LoHp<H3>r%r&sEweM9IhavmMMVLos&3~Z#3<>Y+(W7{=I;7#mm74BplZ~L5Fq@w)fMI(Frp6-RQj-U8R5T7O`Gv*hElBadmIds3+aNhmh(RE?)a_lxOE$j@^n}Z*j-~Y|`Ot%%dA_{jD+ze5@lJY&ToE$>l@Va?K{AZK$X;f)5Coj1rRmMkgc%3f_6SfpQQtxd6zzS{`obbGIo>muH*iPj~mJ2Ogth>u=lqxkGrq8%?(gb~nweM15kzjVYx4oE<7%<U#jAFn9Ge<q=Qek^7DtM|5mKniWB*&QY_Sk%Ws~8-_UA1&O7j<&DxP4?7P5u5=^E*jil7S@WTUL117_^mxVC=EKi-i<%mi1>)JhwO%km*1c;5NRw#9Xd`5$RJb&#M#8#h9`o(v_$@6yf!8#WGHh>E*ab~hSksyexshZ=BQ+Q8Pny=!gG7Nv<jbiNEYVfbiK__${Q(evaTbAPe-Pl%lQ5ohat&~);abiHRZzVfRqp(>%o)xX4Y>U-v5i}eT|WGki`MtE{=quX=LWnZ;DM|_;j?j{c}7&hAdZ?+!{@VsEB4Jt2DCj4G0=&<sA~^Nmb6bMm_sd^W{3Xny{mfPK1<#km7Afa3Jx|ZNDMvCVk%xF8LN0)OF*pc71Xjq6ouY$ggZd%12vm-E1U>7ZW$WO+r0d+qf9^mF<j7-5iz!WzSIVFinCd4@m~D$iKr2(9h)0mpyc?fT~0Uj-TTzBfgvYg-WobWDyS|4#TMtV@+^58HpW?-noH1!Y$c%e)+}i=r13T@P2(ma4AKM!+ZD@Udsvv#9`-c!c)XUyEXA@!Z|SqdKCXVXHz!5sIQCY#$?t8O+w_Cvne@K3ku?}&bVoYx*jjDIWDM~cS)yU$lCiTGFL}w)m-=@v>A(b>?b>=<wGojf{FU+>PJOl;Vp?OL-GRKw>T8EU)@5Pb&uc5DsX4HNzK9<(hO<9d=TT>j6*267x{KR8>p{CeN4msyIYY&xG&%hMWfP$kQ@OMZ!`SMz+(#T>oW?-)mS9iG%l)vNmy`NM1l=C)Z1)g$_fKj21kp2x(tjP#?qJJQIRhE%#IWh@YbW|@+8;NI*Ld+9*_^J^$b&@a(O4dJj~}(V%Q(!(8<blt`lA(wKz8gda{ygFb^MzU!)iG|i7i!dhSEwMGH#A>leIU~IBDI{wPCWs%_6DPxg3?4b+9sv8^&X!d#x)%QT0e7w?4FQW@yz4cB6YnjpFf4=-*<#6s!n;a&fK^7Ru5q4)l!?dF{xp&_le>gsgx)h48Kt)VFg$)XJKGqeihk%EA@J0dqFKTf$X#aN5U<<y3TT@^_TAw@eZihX4W4tF1yQrb7VC;i%FikW57cg6VXCC)J%s1_o_G%_XwL9CrBm-DgUDXRqxlD>eR6htBlW=Afa_YH??MJRt3<i{}`E@)UH`$MVgZ#2{pjqdL0j6M+QvGGg_8sp@{NYbu^3wWuElSFLdDf+c}|PRz9B(!iH6<5;hHUXILQQkA3-Jg~UpJ$5*UFZuvk?S%G-!a|{KgC84B;#QHo)MIZ15pWjSucD7v=a<mmZqdS}L@PigOR{XW3)Z-}<=%Xz=F`+g?5nL=JS_0=I!2(~fJr>RQ^{Y;ftQ0+u4dy*LXdvcz;`SPuWbkl;ct!g(@2R9N%iBVMmv-d$~{%v+`Diq%4Gi07S<yMRu^kxiuHUaj@D3!UH;ANd_AZjM3?>FC^V*GG&{8%ES}?8x$Aw)<Q_zRksq>-zX--z(x&>*c0+a=HFae-JX$~>Q6nkm>G2iguo8akpphPO_ZQy6XJ4Ty>wr;yN=VT;9Y1!jL8xEj;>?BVN{iW>%;5SR8?h6wP;DHFl{=7R%OF9_jo7}tlm>Lh#o6K)F~!~BL%wumZRz?jHEKXn(vxl}PMS$$LQmrEIv75Zes-5W7+>jT2AWDyf4-<sRpGYzgl1^UM(usxneKa|95*+SDb>n6+N`;LskFLfa28)6j!SSLYC3EbwP{lvA6Z;o!1Kl}Ffqzt*)_};?$rp5K$Ultiv9CzOBlGYuq98X4O<wuQb*sllrD<S0eeDC%{+3%n@pCx0zv(`Q?{-0FI%Q-bl+gy0r-2U(I+V@<O@&5@^?@c-O!^O4H*!+38(ht&xnQ>G@DL#DgM$uFS)|$7F1?`@&mUoT#*rHf9w6AAP@Uy-h}8OLuBA`RdVGHD)o_SJM}`)c5|FcN84j$Jg5|)pHFcY;8z@vXt6RLo-Z8&|Jnl9bzG%zR&pN@gndcm@Za-(;}MMVgkAz`M$Jsd-@&<UPRN2VW`Ea5h~Ny~e^mJo;;k3ff{w7G#Oi7n`F{o3ucjY)E6l)IvpdBKW7Y`hp0JX5dSClQs<dH9IiH)1FUa5)(h_iaJOW#oK6AS{)>kRx<{p)me>*SS)hWbK#bWC?<nVGBnjWp}PN?dth~KW$q5u==AZ+vSZa?th@vFN}#F);%rA^%}<i?*;dI1t@JGTJToUCkJ*u0G)X^r+{zHR2Bu~2+v;l$ob=;MRDA#DkX=#_jvA3}f?#>U_zbUv7z%o*usp>Og*Aw}V}Q$kd95_x)Vbd9>M=SVm#;oUq{f70oTemK<LSJZv#7b81)TYaqSJEl=459koq2L*33-ADBCwl}FZv~Ri=4<!P<?xTTTGAnjCh9X7iFhW)bp9bb(y^D449;e6WtG1|x2t^j|{0W!hbL-|ALmQHWpX~!^7K!a%nBfuAYGsCmHi_|sB8%Vw-_KF7E?k*_O#2L6SmBp(?=mOu0?YwX^{18*(*W%!8VlIk=CQvhD%W2*Aups#y!TMoBrCW32jB=WVYqgd7(C&Z1M6{Ut=aWeo{T^8LXvY9c@S%#t<T0o>4n~xLm%+=f;DI~yGGoHw4AD?pl=>V5NEcvmk)}qYa`frT(}>2nIr7;%$851p7Bql^9^+G${NmRi3o7O!uBhqXUBbZ<)zy;$~ZgrtOaIWg%o0{;fpU7QpcaaGtt9Nnxc(O0b<c_NS1WCXRq%cZ86f_8!>Kij#Q$Llcr9*4WCDGO*{)l3?k#L9cX7$$3YlEdlQZQg2~-n-@G_@C_xc&id9CX=X}2wFxxhxJq;L900000C?q|+!8=2B00HU~t1AEiZZ^36vBYQl0ssI200dcD'))
U=uf(">96I",_B,0);B1,B2,CV,MX,CP,W10=L(U[:16]),L(U[16:32]),U[32:40],U[40:56],L(U[56:76]),U[76:96]
_K=uf(">72H",_B,384);K8=T((T((x>>1,x&1)for x in _K[18*p:18*p+8]),T((x>>1,x&1)for x in _K[18*p+8:18*p+16]),_K[18*p+16],_K[18*p+17])for p in R(4))
def _ug(buf,n,dl=None):
 da=uf(f"<{n}H",buf,n);db=uf(f"<{n}H",buf,3*n);oc=L(uf("<64H",buf,5*n))
 gs=[]
 for i in R(n):
  o=buf[i]
  if dl is not None:o^=(dl[i>>2]>>((i&3)*2))&3
  gs.append((o>>2,(o>>1)&1,o&1,29+i-da[i],29+i-db[i]))
 if dl is not None:
  ox=uf("<Q",dl,(n+3)//4)[0]
  for i in R(64):
   if(ox>>i)&1:oc[i]^=1
 return T(gs),T((x>>1,x&1)for x in oc[:32]),T((x>>1,x&1)for x in oc[32:])
_P0,_D02,_P1,_D13=_B[528:2966],_B[2966:3090],_B[3090:5428],_B[5428:]
RU4=(_ug(_P0,462),_ug(_P1,442),_ug(_P0,462,_D02),_ug(_P1,442,_D13))
U4B=[S((M8<<(256*u))for u in R(16)if(u>>j)&1)for j in R(4)];M16=(1<<4096)-1
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,R2M,R2V=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000;H0=H1=0;F0S=()
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
NF=[S(1<<l for l in R(256)if(l>>k)&1)^M8 for k in R(8)]
PAT=[[((pl<<30)|0x3ffc0e07|(((i>>8)&7)<<3)|((i&7)<<6)|(((i>>3)&0x1f)<<13))for i in R(2048)]for pl in R(4)]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S14,S15,SG16=s1(WP[2]),s1(WP[3]),s1(G16);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6B=(A6-S0(A5))&M;CW=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M;CA3=(CW-E7B)&M
def wex(m,n):
 w=L(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=wex(m,39);s=L(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def bs0():
 cl=[s0(1<<j)for j in R(32)];ag=[S(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in R(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[S(1<<i for i in R(32)if(ag[i]>>(32+j))&1)for j in R(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[bl(l)];y^=l
 return x
pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9)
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
def ev_ru4(pl,yb,ub,msk):
 gs,oc0,oc1=RU4[pl];k0,k1,o0w,o1w=K8[pl];n=list(yb)+list(ub)+[0]*len(gs);k=29
 for op,ia,ib,a,b in gs:va=n[a]^msk if ia else n[a];vb=n[b]^msk if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 f0=f1=0
 for w,iv in k0:f0|=(n[w]^msk)if iv else n[w]
 for w,iv in k1:f1|=(n[w]^msk)if iv else n[w]
 gt=lambda i,iv:(msk if iv else 0)if i==511 else(n[i]^msk if iv else n[i])
 return((f0^msk)|(f1^msk)),n[o0w]^msk,n[o1w]^msk,tuple(gt(i,iv)for i,iv in oc0),tuple(gt(i,iv)for i,iv in oc1)
def s15_ev(pl,yb):
 s15,o0,o1,c0,c1=ev_ru4(pl,[sum(y<<(256*u)for u in R(16))for y in yb],U4B,M16);ms=[(s15>>(256*u))&M8 for u in R(16)];an=0
 for m in ms:an|=m
 return ms,an,o0,o1,c0,c1
def pick16(w,l4):
 x=(w>>8)&0xff if(l4>>3)&1 else w&0xff;b2,b1,b0=(l4>>2)&1,(l4>>1)&1,l4&1
 q=[((x>>(j+4))if b2 else(x>>j))&1 for j in R(4)]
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
 if(r0&0x7f)==0 or(r1&0x7f)==0:return 6
 if(r0&0x78)==0x78:return 5
 if(r0&7)==0:return 4
 return(2 if(r0&8)else 0)if(r0&1)else(3 if(r0&8)else 1)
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
def build_v54():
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
 K6=[T(T(k6(g,s>>1,s&1))for s in R(4))for g in R(64)]
 BK=[[T((c1<<1)|b1 for _,c1,b1 in K6[g][s])for s in R(4)]for g in R(64)]
 FW=[[T(s for s in R(4)for _,c1,b1 in K6[g][s]if((c1<<1)|b1)==t)for t in R(4)]for g in R(64)]
 trs=[[S(1<<s for s in R(4)if any((nx>>((c1<<1)|b1))&1 for _,c1,b1 in K6[g][s]))for nx in R(16)]for g in R(64)]
 am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+E7B)&M,((a+E7B)>>30)&1,(C6B-mj(A5,A4,a))&M)for si,v in E(ra)if v for _,a in sorted(v)]
 ds=lambda g,d:T(S(d[x]for x in b)for b in BK[g]);fs=lambda g,f:T(S(f[x]for x in b)for b in FW[g])
 ds30=lambda g,dp,b30:T(S(dp[(c1<<1)|b1]for v,c1,b1 in K6[g][s]if((v+((g>>3)&1)+(s>>1))&1)==b30)for s in R(4))
 fw0={}
 for _,wmu,a3,e7,e30,c6 in am:
  for t in R(64):
   a2=(t*0x9e3779b9)&M;e6=(a2+c6)&M
   if((e6>>30)&1)!=e30:continue
   f0=(mj(A4,a3,a2)-ch(E8,e7,e6))&0x3fffffff
   if(f0&0x1f)==0x14:fw0[f0]=fw0.get(f0,0)+wmu
 bm0=max(fw0.items(),key=lambda kv:kv[1])[0];f135=[(bm0+((k-67)*32))&0x3fffffff for k in R(135)]
 hf0=f135[0];up14=[];w135=[0]*135;his=sorted({(f>>10)&0xf for f in f135});hx={h:i for i,h in E(his)};fhl=[(hx[(f>>10)&0xf],(f>>5)&0x1f)for f in f135]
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
  tt=T(t14);uh=[]
  for h in his:
   d=tt
   for b in(13,12,11,10):d=ds(cfb[b]|((h>>(b-10))&1),d)
   uh.append(d)
  for k,(hi_i,lo_i)in E(fhl):u=uh[hi_i];l=lv[lo_i];w135[k]+=u[0]*l[0]+u[1]*l[1]+u[2]*l[2]+u[3]*l[3]
 o135=sorted(R(135),key=lambda i:(-w135[i],f135[i]));F0S=T(f135[o135[k]]for k in R(3));k4=[];d0f=0;vp=0
 for ci in R(3):
  f0=F0S[ci];f0b=[(f0>>b)&1 for b in R(14)];wm={};blks=[]
  for k11,wmu,cf14,d14s in up14:
   cg=[cf14[b]|f0b[b]for b in R(14)]
   for d14 in d14s:
    d12=ds(cg[12],ds(cg[13],d14));rk=S(1<<s for s in R(4)if d12[s])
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
def chk_s15_4p():
 M12=(1<<4096)-1;L12=[S(1<<l for l in R(4096)if(l>>k)&1)for k in R(12)];fn_s=fn_r=fp=0
 rv=st.unpack(">4096I",hl.shake_256(b"r39-v54-fpchk").digest(16384))
 Yf=[S((((rv[l]>>b)&1)<<l)for l in R(4096))for b in R(25)];Uf=[S((((rv[l]>>(25+j))&1)<<l)for l in R(4096))for j in R(4)]
 for pl in R(4):
  B0=pBp(0,pl);u0=s0i(B0);Bb=[pBp(1<<b,pl)^B0 for b in R(32)if(0xf77be9f9>>b)&1];ub=[s0i(v)for v in Bb]
  rhs=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in R(24)];rw=[S(1<<c for c in R(24)if(eq[c]>>r)&1)|(((rhs>>r)&1)<<24)for r in R(5)];pv=[]
  for r in R(5):
   pc=next(c for c in R(24)if(rw[r]>>c)&1);pv.append(pc)
   for r2 in R(5):
    if r2!=r and((rw[r2]>>pc)&1):rw[r2]^=rw[r]
  fc=[c for c in R(24)if c not in pv];Bp,up=B0,u0
  for r,pc in E(pv):
   if(rw[r]>>24)&1:Bp^=Bb[pc];up^=ub[pc]
  nB,nU=[],[]
  for f in fc:
   bv,uv=Bb[f],ub[f]
   for r,pc in E(pv):
    if(rw[r]>>f)&1:bv^=Bb[pc];uv^=ub[pc]
   nB.append(bv);nU.append(uv)
  Bl=[0]*32;Ul=[0]*32
  for k in R(12):
   for b in R(32):
    if(nB[k]>>b)&1:Bl[b]^=L12[k]
    if(nU[k]>>b)&1:Ul[b]^=L12[k]
  cB,cU=Bp,up
  for hi in R(1,129):
   Bh=[Bl[b]^(M12 if(cB>>b)&1 else 0)for b in R(32)];Uh=[Ul[b]^(M12 if(cU>>b)&1 else 0)for b in R(32)];Yb=[0]*30;br=br26=0
   for b in R(5,30):
    t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^M12)&Uh[b])|((t^M12)&br)if b<29 else 0
    if b==25:br26=br
   s15,o0,o1,c0,c1=ev_ru4(pl,Yb[5:30],(br26,Uh[26],Uh[28],Uh[5]),M12)
   if s15!=M12:fn_s+=1
   m0=o0;m1=o1
   for b in R(32):m0&=(c0[b]^Uh[b])^M12;m1&=(c1[b]^Uh[b])^M12
   if(m0|m1)!=M12:fn_r+=1
   if hi<128:bt=bl(hi&-hi);cB^=nB[12+bt];cU^=nU[12+bt]
  _,o0,o1,c0,c1=ev_ru4(pl,Yf,Uf,M12)
  for l in R(4096):
   for ok,cb in((o0,c0),(o1,c1)):
    if(ok>>l)&1:
     u=S(((cb[b]>>l)&1)<<b for b in R(32));bu=s0(u)
     if(((bu-u)&0x3fffffff)!=(rv[l]&0x1ffffff)<<5)or pBp(bu,pl)!=bu:fp+=1
 return int(fn_s==0 and fn_r==0 and fp==0)
def s18_consts():
 w=wex(MX,20);sx,sy=list(CV),list(CV);Ax=[];Ex=[];Ay=[];Ey=[]
 wy=wex([(MX[i]+D16[i])&M for i in R(16)],20)
 for r in R(19):stp(sx,r,w[r]);stp(sy,r,wy[r]);Ax.append(sx[0]);Ex.append(sx[4]);Ay.append(sy[0]);Ey.append(sy[4])
 t18=(Ex[14]+S1(Ex[17])+ch(Ex[17],Ex[16],Ex[15])+K[18])&M
 return((Ax[14]+t18)&M,(t18+S0(Ax[17])+mj(Ax[17],Ax[16],Ax[15]))&M,Ax[16],Ay[16],Ax[17],Ex[16],Ey[16],Ex[17],Ey[17],(Ay[15]-Ax[15])&M,(Ey[15]-Ex[15])&M)
def cvc(b0):cv=c39(IV,b0);ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M;ch0=(-cv[6]-K[1])&M;c9=(G16-S14-cw0)&M;return cv,ce0,ch0,c9,(G16-S14-cw0-CB-ch0)&M
def x4(a0,e0,cv,cx0):
 s0a,s1e=S0(a0),S1(e0);bs=(cx0+mj(a0,cv[0],cv[1])+ch(e0,cv[4],cv[5])-a0)&M
 x1=s0a^0x10020100;x3=x1^0x20040200;y1=s1e^0x01080020;y3=y1^0x02100040;ab,eb=(a0>>30)&1,(e0>>30)&1
 return((bs+(x3 if ab else x1)+(y3 if eb else y1))&M,(bs+s0a+s1e)&M,(bs+(x1 if ab else x3)+(y1 if eb else y3))&M,(bs+(s0a^0x20040200)+(s1e^0x02100040))&M)
def run_cvs(b0s,k4,cp,s18c):
 e18b,a18b,a16,a16p,a17,e16,e16p,e17,e17p,da15,de15=s18c
 st=[0]*20;ps=[];vf=0;sl=[None]*8;act=bsl=0;bx=[[0]*25 for _ in R(4)];ba=[0]*11;bc3=[0]*3;bv=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 def s18f(a0,a1,a2,a3,ym2,w11,tr,tag,cv,ce0):
  nonlocal vf;g(16 if tr==1 else 17);mx,my=rgp(cv,a0,a1,a2,a3)
  if not vgp(cv,mx,my,tr):vf+=1
  else:ps.append((tr,tuple(mx)))
  e0=(a0+ce0)&M;e1=(a1+cv[2]-S0(a0)-mj(a0,cv[0],cv[1]))&M;e2=(a2+cv[1]-S0(a1)-mj(a1,a0,cv[0]))&M
  m3=(a3-S0(a2)-mj(a2,a1,a0)-cv[4]-S1(e2)-ch(e2,e1,e0)-K[3])&M;w18=(SG16+w11+s0(m3)+ym2)&M;e18=(e18b+w18)&M
  if(e18&0x80829d01)!=0x00020000:return
  g(18);a18=(a18b+w18)&M;a18p=(a18+0xc0000000)&M;dt1=(de15+ch(e18,e17p,e16p)-ch(e18,e17,e16))&M
  if((da15+dt1)&M)!=0xfff80020:return
  dt2=(S0(a18p)-S0(a18)+mj(a18p,a17,a16p)-mj(a18,a17,a16))&M
  if((dt1+dt2)&M)!=0:return
  if sl[tag][5]:return
  g(19);sl[tag][5]=1
 def s3(y,cw2,cn2,fib,a0s,a1,cv,ce0,tag):
  g(12);a2=(y-cw2)&M;kp=(cn2-((s0(y)-y)&M))&M
  if not f10k((kp-a2)&M):return
  b1,b2,b5,b7,b9,b14=(kp>>1)&1,(kp>>2)&1,(kp>>5)&1,(kp>>7)&1,(kp>>9)&1,(kp>>14)&1;g(14 if b1 else 13)
  wb=0x16a83440|b1|(b5<<3)|(b5<<5)|((b5^b7)<<7)|(((b5|b7)^b9^1)<<9)|(b14<<14)|((b14^1)<<15)
  t0=(-(kp&0xc0000000))&M;t1=(t0-0x20000000)&0xe0000000
  for w1 in((0,1)if b1 else(b2^1,)):
   for tv in(t0,t1):
    for i18 in(0,1):
     for i22 in(0,1):
      w11=wb|(w1<<1)|tv|(i18<<18)|(i22<<22);a3=(CA3-w11)&M;e7=(a3+E7B)&M;e6=(a2+C6B-mj(A5,A4,a3))&M
      if(((e6^e7)>>30)&1)or((mj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
      g(15);e4=(a0s+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
      if not f8k((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
      tr=f11t(w11)
      if tr:s18f(a0s,a1,a2,a3,y,w11,tr,tag,cv,ce0)
 def flush():
  nonlocal bx,ba,bc3,bv;g(1);am1=act-1
  for ci in R(3):
   f0=F0S[ci]
   for pl in R(4):
    yb=[0]*25;br=0;bxp=bx[pl]
    for b in R(25):
     if(f0>>(5+b))&1:yb[b]=(bxp[b]^br)^M8;br=(bxp[b]^M8)|br
     else:yb[b]=bxp[b]^br;br=(bxp[b]^M8)&br
    ms,an,o0,o1,c0b,c1b=s15_ev(pl,yb);an&=bv
    while an:
     lb=an&-an;ln=bl(lb);an^=lb;u4m=S(((ms[j]>>ln)&1)<<j for j in R(16))
     while u4m:
      lu=u4m&-u4m;u4=bl(lu);u4m^=lu;g(2);k=(u4<<8)|ln
      for ok,cb in((o0,c0b),(o1,c1b)):
       if(ok>>k)&1:
        g(3);u=S(((cb[b]>>k)&1)<<b for b in R(32));tag=am1-S(((bc3[j]>>ln)&1)<<j for j in R(3))
        a0i=S(((ba[j]>>ln)&1)<<j for j in R(11));cv,ce0,ch0,c9,cx0,_=sl[tag]
        a0s=(c9-PAT[pl][a0i])&M;e0s=(a0s+ce0)&M;s0a=S0(a0s);mja=mj(a0s,cv[0],cv[1]);s1e=S1(e0s);che=ch(e0s,cv[4],cv[5])
        df=(((s0(u)-u)&M)-(((cx0+s0a+mja+s1e+che-a0s)-f0)&M))&M
        if(df&0xbfffffff)!=0:continue
        g(4);fib=f0|(0xc0000000 if(df>>30)else 0);a1=(u-((ch0-s0a-mja-s1e-che)&M))&M;e1=(cv[2]+a1-s0a-mja)&M
        cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M;cn2=(G17-S15-u-cw2)&M
        c4=cls4(cn2);g(5 if c4 in(0,2)else(6 if c4 in(1,3)else(7 if c4==4 else(8 if c4==5 else 9))))
        for bi in R(4):
         for hm,ub in es2(k4[ci][bi],cw2,cn2):
          if not hm:continue
          g(10)
          for li in R(4):
           lm=(hm>>(64*li))&M6
           if not lm:continue
           g(11)
           while lm:
            ll=lm&-lm;ln2=64*li+bl(ll);lm^=ll
            s3(S(((ub[b]>>ln2)&1)<<b for b in R(32)),cw2,cn2,fib,a0s,a1,cv,ce0,tag)
  bx=[[0]*25 for _ in R(4)];ba=[0]*11;bc3=[0]*3;bv=0
 try:
  for b0 in b0s:
   if act==8:
    if bv&1:flush()
    act=0
   bsl=act;act+=1;cv,ce0,ch0,c9,cx0=cvc(b0);sl[1:8]=sl[:7];sl[0]=[cv,ce0,ch0,c9,cx0,0];bms,slw=cs1(cv,ce0,c9,cx0)
   if slw:g(0)
   c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
   for blk in R(8):
    bm=bms[blk];bb=blk<<8
    while bm:
     lb=bm&-bm;ln=bl(lb);bm^=lb;a0i=bb|ln;a0s=(c9-PAT[1][a0i])&M;e0s=(a0s+ce0)&M;xvs=x4(a0s,e0s,cv,cx0)
     for pl in R(4):
      xv=xvs[pl];bxp=bx[pl]
      for b in R(25):bxp[b]=((bxp[b]<<1)|((xv>>(5+b))&1))&M8
     for b in R(11):ba[b]=((ba[b]<<1)|((a0i>>b)&1))&M8
     for b in R(3):bc3[b]=((bc3[b]<<1)|((bsl>>b)&1))&M8
     bv=((bv<<1)|1)&M8
     if(bv>>255)&1:
      flush();bsl=0;act=1
      if sl[0][5]:break
    if sl[0][5]:break
  if bv&1:flush()
 except ValueError as e:return e.args[0],st,ps,vf
 return 0,st,ps,vf
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def gb0(rn):
 b0=[]
 for _ in R(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def chk_ob(b1,mx1):
 pad=st.unpack(">16I",b"\x80"+b"\x00"*55+st.pack(">Q",1024));my1=[(mx1[i]+D16[i])&M for i in R(16)]
 sbe=lambda s:b"".join(bytes((v>>24,(v>>16)&255,(v>>8)&255,v&255))for k in R(4)for w in(s[2*k]|(s[2*k+1]<<32),)for v in(w&M,(w>>32)&M))
 m0=sbe(b1[:8])+sbe(b1[8:])+sbe(mx1[:8])+sbe(mx1[8:]);m1=sbe(b1[:8])+sbe(b1[8:])+sbe(my1[:8])+sbe(my1[8:])
 ma,mb=list(st.unpack(">32I",m0)),list(st.unpack(">32I",m1))
 k1=len(m0)==128 and m0!=m1 and ma==b1+mx1 and mb==b1+my1 and c39(IV,ma[:16])==c39(IV,mb[:16])
 wmy=[(MX[i]+D16[i])&M for i in R(16)];wx,wy=sbe(MX[:8])+sbe(MX[8:]),sbe(wmy[:8])+sbe(wmy[8:])
 k2=wx!=wy and c39(c39(CV,st.unpack(">16I",wx)),pad)==c39(c39(CV,st.unpack(">16I",wy)),pad)
 return int(k1 and k2 and c39(c39(c39(IV,ma[:16]),ma[16:]),pad)!=c39(c39(c39(IV,mb[:16]),mb[16:]),pad))
def main():
 req=json.loads(sys.stdin.read())
 k4,dok=build_v54();s18c=s18_consts();srk=chk_s15_4p()
 p16=int(all(pick16(0x9e37,l)==((0x9e37>>l)&1)for l in R(16)))
 cv1,ce0,_,c9,cx0=cvc(B1);bms,_=cs1(cv1,ce0,c9,cx0);s1k=p4k=1
 for k in R(8):
  for ln in R(256):
   a0=(c9-PAT[1][(k<<8)|ln])&M;e0=(a0+ce0)&M
   if((bms[k]>>ln)&1)!=int(((cx0+S0(a0)+mj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M)&0x1f==0x14):s1k=0
   if(ln&63)==0:
    xvs=x4(a0,e0,cv1,cx0)
    for pl in R(4):
     ap=(c9-PAT[pl][(k<<8)|ln])&M;ep=(ap+ce0)&M;xd=(cx0+S0(ap)+mj(ap,cv1[0],cv1[1])+S1(ep)+ch(ep,cv1[4],cv1[5])-ap)&M
     if((xvs[pl]^xd)&0x3fffffe0)!=0:p4k=0
 r1,_,p1,v1=run_cvs([B1],k4,CP,s18c);r2,_,p2,v2=run_cvs([B2],k4,CP,s18c)
 pok=int(r1==0 and any(t==1 for t,_ in p1)and r2==0 and any(t==2 for t,_ in p2)and v1==0 and v2==0)
 obk=chk_ob(B1,list(p1[0][1]))if p1 else 0
 rn=0x52333956355A4D57^(10000*0x9e3779b97f4a7c15);w64=[]
 for _ in R(64):rn,b0=gb0(rn);w64.append(b0)
 rw,stw,pw,vw=run_cvs(w64,k4,CP,s18c);wok=int(rw==0 and tuple(stw)==W10 and vw==0)
 cab=0
 for i in R(18):
  tc=list(CP);tc[i]=0;src=[B1]if i==16 else([B2]if i==17 else w64)
  if run_cvs(src,k4,tc,s18c)[0]==-(i+1):cab+=1
 Axw=[];Exw=[];w_m=wex(MX,20);sx=list(CV)
 for r in R(19):stp(sx,r,w_m[r]);Axw.append(sx[0]);Exw.append(sx[4])
 e18b,a18b,a16,a16p,a17,e16,e16p,e17,e17p,da15,de15=s18c
 w18w=(SG16+MX[11]+s0(MX[3])+MX[2])&M;e18w=(e18b+w18w)&M;a18w=(a18b+w18w)&M;a18pw=(a18w+0xc0000000)&M
 dt1w=(de15+ch(e18w,e17p,e16p)-ch(e18w,e17,e16))&M;dt2w=(S0(a18pw)-S0(a18w)+mj(a18pw,a17,a16p)-mj(a18w,a17,a16))&M
 if e18w==Exw[18]and(e18w&0x80829d01)==0x00020000 and((da15+dt1w)&M)==0xfff80020 and((dt1w+dt2w)&M)==0:cab+=2
 ao=int(dok and srk and p16 and s1k and p4k and pok and obk and wok and cab==20)
 ncvs=[list(uf(">16I",hl.shake_256(bytes.fromhex(it["seed"])+b"r39-v54-nat").digest(64),0))for it in req["trials"]]
 nr,_,np,nv=run_cvs(ncvs[:16],k4,CP,s18c);nok=int(nr==0 and nv==0);out=[]
 for it in req["trials"]:
  ti=it["trial"]
  obs={"v54_p12_dyn_ok":dok,"s15_ru4_4plane_exact_ok":srk,"pick16_16_ok":p16,"s1_bs_ok":s1k,"push_4p_ok":p4k,"plant_p1d8_ok":pok,"outbuf_2blk_ok":obk,"win10000_64_20exact":wok,"cap_aborts_20":cab,"nat16_4p_ok":nok,"nat16_pairs":len(np)}if ti==0 else{"ok":int(ao and nok)}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
