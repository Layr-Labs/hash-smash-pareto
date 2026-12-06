"""Complete <= 1 MiB Double-Claw v4 live kernel verifier (fast Python stdlib)."""
import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;M8=(1<<256)-1
K=struct.unpack(">39I",zlib.decompress(base64.b85decode('c-jG+0Av3`iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSbSy-Wr')))
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9;E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W12P,W13P,W14P,W15P=0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c;G16,G17,R2M,R2V=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000;T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
CS=(0x008d17b4,0x008d1814,0x008d17f4,0x008d17d4,0x008d1bb4,0x008d1834,0x008d1bf4,0x008d1c14,0x008d1e14,0x008d1db4,0x008d18b4,0x008d1df4,0x008d1614,0x008d16b4,0x008d15b4,0x008d15f4)
CMAX=0x008d1e14;CO=(51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65)
CN4=(2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1);CN2=(2,2,2,1,1,1,1,1,0,0,0,0,0,0,0,0);H0,H1=0x2f2bf,0x2f2b7
CAPS=(5300,1209500,430000,1604000,815000,1001000,187000,56000,41800,49000,36800,36700,3900,65000,48500,15600,1300,287500,18000,3500,4500,224,216)
W10_256=(47,12050,4345,15993,7987,9808,1811,531,409,469,362,371,38,619,482,171,12,2695,154,28,32,0,0)
_PL3=struct.unpack(">48I",zlib.decompress(base64.b85decode('c-jHL06+hUZSjD7q}=5gtcyFJb#9*S@c!&40p*8R_MK^u<CExJ)g4+Ps?40Z>5Oe-R?=dEh^*TOg^MAMDHfwz6g)t1EzLJ3gA^-mq&${~^7krcRJ>XG@jM&D!Mja#K)&Fn-6Dt{qTpZqD3@8__$tH0G2mDV55ROOQ>gbpL%ZvtM>JwaJebBAkiMX#lY{O}W^a6(-=Ay%+)@skoMRhAhpwu@&bysTmg+NI)n475G4VpD6tQaDzyEpY(7PoEB4pw')))
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8)))for i in range(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1)for i in range(64)]
def rec_slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b];n[k]=(va^vb)if op==0 else((va&vb)if op==1 else(va|vb));k+=1
 return tuple(n[i]^o if iv else n[i]for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i]for i,iv in _O[32:])
M25=sum(0x3f<<(10*s)for s in range(25));M1_25=sum(1<<(10*s)for s in range(25));T6R=[sum(t<<(10*s)for s in range(25))for t in range(64)]
LF=[sum(1<<l for l in range(256)if(l>>k)&1)for k in range(8)];NF=[v^M8 for v in LF]
PAT=[0x7ffc0e07|(b<<3)|sum(1<<kb for kb,bk in zip((6,7,8,13,14,15,16,17),range(8))if(ln>>bk)&1)for b in range(8)for ln in range(256)]
REV13=[sum(((x>>i)&1)<<(12-i)for i in range(13))for x in range(8192)]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
S14,S15=s1(W14P),s1(W15P);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;E7B=(A7-S0(A6)-mj(A6,A5,A4))&M;C6B=(A6-S0(A5))&M;CW11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in range(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(cv,m):
 w=wex(m,39);a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))]
def bs0():
 cl=[s0(1<<j)for j in range(32)];ag=[sum(1<<j for j in range(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in range(32):
   if r!=c and((ag[r]>>c)&1):ag[r]^=ag[c]
 return[sum(1<<i for i in range(32)if(ag[i]>>(32+j))&1)for j in range(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
pu4=lambda u:((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def ubuck(x):q7=(x>>15)&0x7f;return(((q7+(q7>>4))>>3)<<10)|((x>>5)&0x3ff)
def ru4(Y,u4):c0,c1=rec_slp([(Y>>(5+i))&1 for i in range(25)],[(u4>>j)&1 for j in range(4)],1);return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
k2i=lambda k:(((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(((k>>1)&1)<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(((k>>1)&1)^1))
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
def f11t(w):d=(s0((w+0x0601dcd4)&M)-s0(w))&M;return 1 if d in T1 else(2 if d in T2 else 0)
def rgp(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in range(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in range(12)]+[W12P,W13P,W14P,W15P];return mx,[(mx[i]+D16[i])&M for i in range(16)]
def vgp(cv,mx,my,et):
 if any(((my[i]-mx[i])&M)!=D16[i]for i in range(16)):return False
 wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or any(wx[r]!=wy[r]for r in range(18,24)):return False
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in range(19):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+wx[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
  t1p=(hp+S1(ep)+ch(ep,fp,gp)+K[r]+wy[r])&M;t2p=(S0(ap)+mj(ap,bp,cp))&M;hp=gp;gp=fp;fp=ep;ep=(dp+t1p)&M;dp=cp;cp=bp;bp=ap;ap=(t1p+t2p)&M
  A.append(a);E.append(e)
  if(r==17 and ap!=a)or(r==18 and(ep!=e or((ap-a)&M)!=0xc0000000)):return False
 return A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et
fa=lambda x,y,c:(x^y^c,(x&y)|((x^y)&c));bc=lambda b:M8 if(b&1)else 0
def cs1(cv,ce0,c9,cx0):
 c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5];p9=((c9>>9)&(c9>>10)&(c9>>11))&1;a9b=(((c9>>9)&0xf)+8)&0xf;a9e=int(a9b==15);S9=a9b+((ce0>>9)&0xf)
 p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&0xfff)+((ce0>>18)&0xfff);lo7=Sh&0x7f;pg=int(lo7>=126);hi5=(Sh>>7)&0x1f;slw=int(p9 or a9e or p18 or pg);ms=[]
 for k in range(8):
  af=(c9&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=bc(af>>6);ef=al+(ce0&0x3f);el=ef&0x3f;ce=bc(ef>>6)
  a0=[bc(al>>b)for b in range(6)]+[0]*24;e0=[bc(el>>b)for b in range(6)]+[0]*24
  for b in range(6,9):a0[b],cn=fa(NF[b-6],bc(c9>>b),cn);e0[b],ce=fa(a0[b],bc(ce0>>b),ce)
  cn9,ce9=cn,ce;cn13=(bc(c9>>12)|cn9)if p9 else bc(c9>>12)
  if not a9e:
   x9=cn9^ce9;g9=cn9&ce9;s0b=bc(S9);e0[9]=s0b^x9;k1=s0b&x9;s1b=bc(S9>>1);e0[10],k2=fa(s1b,g9,k1);s2b=bc(S9>>2);e0[11]=s2b^k2;k3=s2b&k2;s3b=bc(S9>>3);e0[12]=s3b^k3;ce13=bc(S9>>4)|(s3b&k3)
  else:
   na9=cn9^M8;ct=ce9
   for b in range(9,13):e0[b],ct=fa(na9,bc(ce0>>b),ct)
   ce13=ct
  cn,ce=cn13,ce13
  for b in range(13,18):
   a0[b],cn=fa(NF[b-10],bc(c9>>b),cn);sv,ce=fa(a0[b],bc(ce0>>b),ce)
   if b<=15:e0[b]=sv
  cn18,ce18=cn,ce
  if not p18:
   for b in range(22,27):a0[b]=bc(c9>>b)
  else:
   ck=cn18
   for b in range(22,27):cb=bc(c9>>b);a0[b]=cb^ck;ck&=cb
  if not pg:
   for j in range(5):e0[25+j]=bc(hi5>>j)
  else:
   ek=(cn18|ce18)if(lo7&1)else(cn18&ce18)
   for j in range(5):hb=bc(hi5>>j);e0[25+j]=hb^ek;ek&=hb
  sa=([bc(((al>>2)^(c9>>22))>>b)^a0[b+13]for b in range(4)]+[a0[6]^a0[17]^a0[26]])if not p18 else[a0[b+2]^a0[b+13]^a0[b+22]for b in range(5)]
  se=[e0[b+6]^e0[b+11]^e0[b+25]for b in range(5)];Ks=(cx0+(ca1^(al&c01))+(cv[5]^(el&c45))-al)&M
  ls=[sa[0]^se[0]^bc(Ks),0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in range(1,4):ls[b],lc[b+1]=fa(sa[b],se[b],bc(Ks>>b))
  ls[4]=sa[4]^se[4]^bc(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3])
  ms.append((ls[0]^M8)&(x1^M8)&x2&(x3^M8)&x4)
 return ms,slw
def cls4(c2):
 c2h=(c2>>11)&0x7ffff;r0=(c2h-H0)&0x7ffff;r1=(c2h-H1)&0x7ffff
 if(r0&0x7f)==0 or(r1&0x7f)==0:return 5
 if(r0&7)==0 or(r0&0x78)==0x78:return 4
 return(2 if(r0&1)else 3)if(r0&8)else(0 if(r0&1)else 1)
def cls2(c2):
 r0=((c2>>11)-H0)&0x7ffff
 return 3 if(r0&0x7f)==0 else(2 if(r0&7)==0 else(0 if(r0&1)else 1))
def es2_v4(blk,Cw2,c2,nstr):
 a2b,Db,vhi=blk;U=[0]*11;z=[0]*11;ct=0
 for b in range(11):U[b],ct=fa(a2b[b],bc(Cw2>>b),ct)
 SC=(Cw2&0x7ff)+(c2&0x7ff);cz=0
 for b in range(11):z[b],cz=fa(Db[b],bc(SC>>b),cz)
 d11=Db[11];ncu=ct^M8;gd=d11&cz;td=d11^cz
 p=(d11|cz|ncu)if(SC>>11)&1 else(gd|(td&ncu))
 q=(gd|(td&ncu))if(SC>>11)&1 else(gd&ncu)
 u18=U[3]^U[7]^z[0];u19=U[4]^U[8]^z[1];u20=U[5]^U[9]^z[2];u21=U[10]^U[6]^z[3];t74=U[7]^z[4];t85=U[8]^z[5];t96=U[9]^z[6];pu25=U[10]^z[7];np25=pu25^M8
 pu15=t74^U[5]^z[8];pu16=t85^U[6]^z[9];pu17=t96^U[7]^z[10];pu22=U[1]^u18;pu23=u19^U[2];pu24=u20^U[3];pc18=u18^u21^U[4]^pu25;pz14=U[0]^u21
 nu18=u18^M8;nu3=U[3]^M8;ps22=U[8]^pu25;np22=ps22^M8;c2h=(c2>>11)&0x7ffff;np=p^M8;nh=2 if nstr==4 else 1
 out=[];vmask=((1<<128)-1)|(vhi<<128)
 for hi in range(nh):
  r0h=(c2h-(H1 if hi else H0))&0x7ffff;dlh=r0h^((r0h-1)&0x7ffff)
  Rh=[0]*11+[(p if(r0h>>j)&1 else np)if(j==0 or((dlh>>j)&1))else bc(r0h>>j)for j in range(19)]
  p18,p19,p20,p21=Rh[18]^u18,Rh[19]^u19,Rh[20]^u20,Rh[21]^u21;c18_0=pc18^Rh[18];c19_0=(Rh[18]&u18)|(c18_0&p18);z19_0,c20_0=c19_0^p19,(Rh[19]&u19)|(c19_0&p19)
  z20_0,c21_0=c20_0^p20,(Rh[20]&u20)|(c20_0&p20);z21_0,c22_0=c21_0^p21,(Rh[21]&u21)|(c21_0&p21)
  P20=p18&p19;P21=P20&p20;P22=P21&p21;z19s=(z19_0,z19_0^p18);z20s=(z20_0,z20_0^P20);z21s=(z21_0,z21_0^P21);c22s=(c22_0,c22_0^P22);c18s=(c18_0,c18_0^M8)
  u15_0=pu15^z19_0;u16_0=pu16^z20_0;u17_0=pu17^z21_0;c14_0=Rh[14]^(pz14^u17_0)
  for u14 in(0,1):
   c14=((c14_0^P21)^M8)if u14 else c14_0;c15=(Rh[14]|c14)if u14 else(Rh[14]&c14);u15=u15_0^p18 if u14 else u15_0;u16=u16_0^P20 if u14 else u16_0;u17=u17_0^P21 if u14 else u17_0
   z15,c16=fa(Rh[15],u15,c15);z16,c17=fa(Rh[16],u16,c16);z17,c18_t=fa(Rh[17],u17,c17)
   u22,u23,u24=pu22^z15,pu23^z16,pu24^z17;u11,u12,u13=u22^t74,u23^t85,u24^t96;u26,u27,u28=u22^U[5]^z19s[u14],u23^U[6]^z20s[u14],u24^U[7]^z21s[u14]
   z11,c12=fa(Rh[11],u11,q);z12,c13=fa(Rh[12],u12,c12);z13,c14_t=fa(Rh[13],u13,c13);u29,u30,u31=(nu18 if u14 else u18)^z11,u15^u19^z12,u16^u20^z13
   ub=U+[u11,u12,u13,M8 if u14 else 0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,np25 if u14 else pu25,u26,u27,u28,u29,u30,u31];bd=(c18_t^c18s[u14])|(c14_t^c14);cc=c22s[u14]
   for b in range(22,29):zb,cc=fa(Rh[b],ub[b],cc);bd|=zb^((u29^(np22 if u14 else ps22))if b==22 else(((nu3 if u14 else U[3])^u31)if b==28 else(ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])))
   bd|=(cc^Rh[29]^u29)^U[4]^u15;raw_hit=bd^M8;out.append((raw_hit&vmask,raw_hit,vmask,ub))
 return out
def build_v4_tables():
 # P1: A3_T2_W[256]
 wf=[b for b in range(32)if(0xe044c2ab>>b)&1];ra=[[]for _ in range(256)];sk=[0]*256;st=[0]*256
 for i in range(8192):
  w11=0x16a83440|sum(1<<wf[k]for k in range(13)if(i>>k)&1);tr=f11t(w11)
  if not tr:continue
  e7=(CW11-w11)&M
  if(e7&R2M)!=R2V:continue
  a3=(e7-E7B)&M;c6=(C6B-mj(A5,A4,a3))&M;kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K[10])&M;hi=(kap>>11)&0x7ffff
  if hi!=H0 and hi!=H1:continue
  si=k2i(kap);sk[si]=kap;st[si]=tr;ra[si].append((e7,a3))
 a3t=[None]*256;asi=[]
 for si,v in enumerate(ra):
  if not v:continue
  sv=[a for _,a in sorted(v)];asi.append((si,sv))
  if len(sv)==8:a3t[si]=sv
  else:a3t[si]=sv[:8];a3t[si|1]=sv[8:]
 # P2: 30 aligned 32w blocks (19x4s + 11x2s), D=a2+nk+1, D[0]=~a2[0], valid_hi128!
 # Key speedup: ALL 16 cosets CS[0..15] share identical top 20 bits (CS[ci]>>12 == 0x008d1)!
 # Compute upper DP dp[12][0..3] ONCE per (a3, fi) instead of 16x!
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in(0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1)if(g>>2)&1 else(s6&1))-br
   if(d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 K6T=[tuple(tuple(k6(g,s>>1,s&1))for s in range(4))for g in range(64)]
 trs=[[sum(1<<s for s in range(4)if any((nx>>((c1<<1)|b1))&1 for _,c1,b1 in K6T[g][s]))for nx in range(16)]for g in range(64)]
 am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+E7B)&M,((a+E7B)>>30)&1,(C6B-mj(A5,A4,a))&M)for si,sv in asi for a in sv]
 ds=lambda g,dp:[sum(dp[(c1<<1)|b1]for _,c1,b1 in K6T[g][s])for s in range(4)]
 ds30=lambda g,dp,b30:[sum(dp[(c1<<1)|b1]for v,c1,b1 in K6T[g][s]if((v+((g>>3)&1)+(s>>1))&1)==b30)for s in range(4)]
 hi_f0=CS[0];up_cache=[]
 for k11,wmu,a3,e7,e30,c6 in am:
  cfb=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)for b in range(32)]
  cf_lo=cfb[:12];dp12_pair=[]
  for fi in(0,1):
   dp=ds30(cfb[30]|((hi_f0>>30)&1)|fi,ds(cfb[31]|((hi_f0>>31)&1)|fi,[1,1,1,1]),e30)
   for b in range(29,11,-1):dp=ds(cfb[b]|((hi_f0>>b)&1),dp)
   if any(dp):dp12_pair.append((dp,sum(1<<s for s in range(4)if dp[s])))
  if dp12_pair:up_cache.append((k11,wmu,cf_lo,dp12_pair))
 sc=[];qb=[];d0_fail=0;min_v=256
 for ci in range(16):
  f0=CS[ci];f0b=[(f0>>b)&1 for b in range(12)];wm={}
  for k11,wmu,cf_lo,dp12_pair in up_cache:
   cg=[cf_lo[b]|f0b[b]for b in range(12)]
   for dp12,rk12 in dp12_pair:
    rk=rk12
    for b in range(11,-1,-1):
     rk=trs[cg[b]][rk]
     if not rk:break
    if not(rk&1):continue
    dp11=ds(cg[11],dp12);fw={(0,0):1}
    for b in range(11):
     kt=K6T[cg[b]];nf={}
     for(a2,st0),cvv in fw.items():
      for v,c1,b1 in kt[st0]:s2=(a2|(v<<b),(c1<<1)|b1);nf[s2]=nf.get(s2,0)+cvv
     fw=nf
    for(a2,st0),cvv in fw.items():
     rem=dp11[st0]
     if rem:pk=(k11<<11)|a2;wm[pk]=wm.get(pk,0)+cvv*rem*wmu
  sp=[pk for pk,_ in sorted(wm.items(),key=lambda kv:(-kv[1],kv[0]))];n4,n2=CN4[ci],CN2[ci];sc.append((f0,len(qb),n4,n2))
  for bi in range(n4+n2):
   st0=bi*256;en0=min(st0+256,len(sp));min_v=min(min_v,en0-st0);a2b=[0]*11;Db=[0]*12;vhi=0
   for ln in range(256):
    pk=sp[st0+ln]if st0+ln<en0 else sp[st0];a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff;Dv=a2+nk+1
    if(Dv&1)!=((a2&1)^1):d0_fail+=1
    bit=1<<ln
    for b in range(11):
     if(a2>>b)&1:a2b[b]|=bit
    for b in range(12):
     if(Dv>>b)&1:Db[b]|=bit
    if ln>=128 and st0+ln<en0:vhi|=1<<(ln-128)
   qb.append((a2b,Db,vhi))
 # P3: Exhaustive 524,288/524,288 BP-SLP check (4096-lane chunks!) + streaming RREF UTAB_W[17408] + Pigeonhole sentinel!
 B0=pB(0);u0=s0i(B0);Bb=[pB(1<<b)^B0 for b in range(32)if(0xf77be9f9>>b)&1];ub=[s0i(v)for v in Bb]
 rhs=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in range(24)];rw=[sum(1<<c for c in range(24)if(eq[c]>>r)&1)|(((rhs>>r)&1)<<24)for r in range(5)];pv=[]
 for r in range(5):
  pc=next(c for c in range(24)if(rw[r]>>c)&1);pv.append(pc)
  for r2 in range(5):
   if r2!=r and((rw[r2]>>pc)&1):rw[r2]^=rw[r]
 fc=[c for c in range(24)if c not in pv];Bp,up=B0,u0
 for r,pc in enumerate(pv):
  if(rw[r]>>24)&1:Bp^=Bb[pc];up^=ub[pc]
 nB,nU=[],[]
 for f in fc:
  bv,uv=Bb[f],ub[f]
  for r,pc in enumerate(pv):
   if(rw[r]>>f)&1:bv^=Bb[pc];uv^=ub[pc]
  nB.append(bv);nU.append(uv)
 # 4096-lane (2^12) bigint bit-sliced exhaustive 524,288/524,288 BP-SLP check!
 M12=(1<<4096)-1;L12=[sum(1<<l for l in range(4096)if(l>>k)&1)for k in range(12)]
 Bl=[0]*32;Ul=[0]*32
 for k in range(12):
  for b in range(32):
   if(nB[k]>>b)&1:Bl[b]^=L12[k]
   if(nU[k]>>b)&1:Ul[b]^=L12[k]
 re_cnt=0;cB,cU=Bp,up
 for hi in range(1,129):
  Bh=[Bl[b]^(M12 if(cB>>b)&1 else 0)for b in range(32)];Uh=[Ul[b]^(M12 if(cU>>b)&1 else 0)for b in range(32)];Yb=[0]*30;br=0
  for b in range(5,30):t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^M12)&Uh[b])|((t^M12)&br)if b<29 else 0
  c0,c1=rec_slp(Yb[5:30],(Uh[24],Uh[26],Uh[28],Uh[31]),M12)
  if sum((c0[b]^Uh[b])&(c1[b]^Uh[b])for b in range(32)):re_cnt+=1
  if hi<128:bt=(hi&-hi).bit_length()-1;cB^=nB[12+bt];cU^=nU[12+bt]
 # Streaming exact ascending-B RREF traversal (0 sorting, 0 raw buffer, < 20 MB peak RAM!):
 loB=[0]*512;loU=[0]*512;hiB=[Bp]*1024;hiU=[up]*1024
 for k in range(9):
  st1=1<<k;bv,uv=nB[k],nU[k]
  for i in range(st1):loB[st1+i]=loB[i]^bv;loU[st1+i]=loU[i]^uv
 for k in range(10):
  st1=1<<k;bv,uv=nB[9+k],nU[9+k]
  for i in range(st1):hiB[st1+i]=hiB[i]^bv;hiU[st1+i]=hiU[i]^uv
 bm1=[0]*8192;bm2=[0]*4096;ut=[0]*17408;uc=bytearray(17408);ncov=0;sent_ok=1
 rev13=REV13
 for hB,hU in zip(hiB,hiU):
  for lB,lU in zip(loB,loU):
   u=hU^lU;Y=((hB^lB)-u)&M
   q7=(Y>>15)&0x7f;bk=(((q7+(q7>>4))>>3)<<10)|((Y>>5)&0x3ff)
   sl10=((((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3))<<6)|((Y>>24)&0x3f)
   row=ut[bk];cn=uc[bk];fd=0
   for s in range(cn):
    if((row>>(10*s))&0x3ff)==sl10:fd=1;break
   if fd or cn<25:
    if not fd:ut[bk]=row|(sl10<<(10*cn));uc[bk]=cn+1
    u17=(Y>>13)&0x1ffff;bit=1<<((Y>>5)&0xff)
    bm1[u17&0x1fff]|=bit;bm1[rev13[(u17>>4)&0x1fff]]|=bit;bm2[(u17^(u17>>5))&0xfff]|=bit;ncov+=1
 for bk in range(17408):
  cn=uc[bk]
  if cn<25:
   row=ut[bk];used=0
   for s in range(cn):used|=1<<((row>>(10*s))&0x3f)
   sent=(~used&-~used).bit_length()-1
   if sent>=64 or((used>>sent)&1):sent_ok=0
   for s in range(cn,25):row|=sent<<(10*s)
   ut[bk]=row
 del uc;return a3t,sc,qb,bm1,bm2,ut,ncov,re_cnt,d0_fail,min_v,sent_ok
def cvc(b0):cv=c39(IV,b0);ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M;ch0=(-cv[6]-K[1])&M;c9s=(G16-S14-cw0)&M;return cv,ce0,ch0,c9s,(G16-S14-cw0-CB-ch0)&M
h16=lambda w,p8:sum(1<<c for c in range(16)if(w>>(p8+CO[c]))&1)
def run_cv(b0,tb,st,cp):
 a3t,sc,qb,bm1,bm2,ut=tb;cv,ce0,ch0,c9s,cx0=cvc(b0);bms,slw=cs1(cv,ce0,c9s,cx0)
 pairs=[];dups=0;vfail=0;mfail=0
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 try:
  if slw:g(0)
  for blk in range(8):
   bm=bms[blk]
   while bm:
    lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;a0s=(c9s-PAT[(blk<<8)|ln])&M;e0s=(a0s+ce0)&M
    s0a=S0(a0s);mja=mj(a0s,cv[0],cv[1]);s1e=S1(e0s);che=ch(e0s,cv[4],cv[5])
    Xv=(cx0+s0a+mja+s1e+che-a0s)&M;Ym=(Xv-CMAX)&M;u17=(Ym>>13)&0x1ffff;p8=(Ym>>5)&0xff
    w1=bm1[u17&0x1fff]&bm1[REV13[(u17>>4)&0x1fff]]&bm2[(u17^(u17>>5))&0xfff]
    if p8<189:g(1);hmc=h16(w1,p8)
    else:
     g(2);uh=(u17+1)&0x1ffff;w2=bm1[uh&0x1fff]&bm1[REV13[(uh>>4)&0x1fff]]&bm2[(uh^(uh>>5))&0xfff]
     hmc=h16(w1|(w2<<256),p8)
    while hmc:
     g(3);lh=hmc&-hmc;ci=lh.bit_length()-1;hmc^=lh;f0,bst,n4,n2=sc[ci];x=(Xv-f0)&M;t6=(x>>24)&0x3f
     row=ut[ubuck(x)];fl=(row^T6R[t6])&M25;fl|=fl>>1;fl|=fl>>2;fl|=fl>>2;sm=(~fl)&M1_25
     if not sm:continue
     g(4)
     while sm:
      g(5);lbs=sm&-sm;off=lbs.bit_length()-1;sm^=lbs;u4=(row>>(off+6))&0xf
      for u in ru4(x&0x3fffffff,u4):
       df=(((s0(u)-u)&M)-x)&M
       if(df&0xbfffffff)!=0:continue
       g(6);fib=f0|(0xc0000000 if(df>>30)else 0);ha0=(ch0-s0a-mja-s1e-che)&M;a1=(u-ha0)&M;e1=(cv[2]+a1-s0a-mja)&M
       cw2=(-S0(a1)-mj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K[2])&M;cn2=(G17-S15-u-cw2)&M
       c4,c2=cls4(cn2),cls2(cn2);sn=set()
       for bi in range(n4+n2):
        is4=bi<n4;g((7+c4)if is4 else(13+c2))
        for hit,raw_hit,vmask,ub in es2_v4(qb[bst+bi],cw2,cn2,4 if is4 else 2):
         if(hit&(~vmask))or(raw_hit!=hit and(raw_hit&1)==0):mfail+=1
         while hit:
          g(17);lb2=hit&-hit;ln2=lb2.bit_length()-1;hit^=lb2
          y=sum(((ub[b]>>ln2)&1)<<b for b in range(32));a2=(y-cw2)&M;kap=(cn2-((s0(y)-y)&M))&M
          if not f10k((kap-a2)&M):continue
          sz16=(kap>>1)&1;g(19 if sz16 else 18);si=k2i(kap);al=a3t[si]+a3t[si|1]if sz16 else a3t[si]
          for a3 in al:
           e7=(a3+E7B)&M;e6=(a2+C6B-mj(A5,A4,a3))&M
           if((e6>>30)&1)!=((e7>>30)&1)or((mj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
           g(20)
           if(a2,a3)in sn:dups+=1;continue
           sn.add((a2,a3));e4=(a0s+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
           if not f8k((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M):continue
           tr=f11t((CW11-e7)&M);g(21 if tr==1 else 22);mx,my=rgp(cv,a0s,a1,a2,a3)
           if tr==0 or not vgp(cv,mx,my,tr):vfail+=1
           else:pairs.append((tr,tuple(mx)))
 except ValueError as e:return e.args[0],pairs,dups,vfail,mfail
 return 0,pairs,dups,vfail,mfail
def sm(x):x=(x+0x9e3779b97f4a7c15)&M6;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;return x,(z^(z>>31))&M6
def gb0(rn):
 b0=[]
 for _ in range(8):rn,r=sm(rn);b0.extend((r&M,(r>>32)&M))
 return rn,b0
def main():
 req=json.loads(sys.stdin.read())
 a3t,sc,qb,bm1,bm2,ut,ncov,rec_e,d0f,minv,sok_p3=build_v4_tables();tb=(a3t,sc,qb,bm1,bm2,ut)
 tok=int(all(x is not None for x in a3t)and len(qb)==30 and ncov==475575 and rec_e==0 and d0f==0 and minv==182 and sok_p3==1)
 b1,b2,bm=list(_PL3[:16]),list(_PL3[16:32]),list(_PL3[32:48])
 cv1,ce0,_,c9s,cx0=cvc(b1);bms,_=cs1(cv1,ce0,c9s,cx0);s1_ok=1
 for k in range(8):
  for ln in range(256):
   a0=(c9s-PAT[(k<<8)|ln])&M;e0=(a0+ce0)&M
   if((bms[k]>>ln)&1)!=int(((cx0+S0(a0)+mj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M)&0x1f==0x14):s1_ok=0
 st1=[0]*23;rc1,p1,d1,v1,m1=run_cv(b1,tb,st1,CAPS)
 st2=[0]*23;rc2,p2,d2,v2,m2=run_cv(b2,tb,st2,CAPS)
 stm=[0]*23;rcm,pm,dm,vm,mm=run_cv(bm,tb,stm,CAPS)
 pok=int(rc1==0 and any(t==1 for t,_ in p1)and rc2==0 and any(t==2 for t,_ in p2)and rcm==0 and len(pm)==3 and len({x for _,x in pm})==3 and(d1+d2+dm+v1+v2+vm+m1+m2+mm)==0)
 # Exact 23/23 cross-replay of Held-Out Window 10000 first 256 CVs + discover live cap triggers!
 trig=[None]*23
 for ci in range(23):
  if st1[ci]:trig[ci]=b1
  elif st2[ci]:trig[ci]=b2
 stw=[0]*23;rn=0x5233395634444357^(10000*0x9e3779b97f4a7c15);wdups=wvf=wmf=0
 for _ in range(256):
  rn,b0=gb0(rn);prev=list(stw);_,ps,dp,vf,mf=run_cv(b0,tb,stw,CAPS);wdups+=dp;wvf+=vf;wmf+=mf
  for ci in range(23):
   if trig[ci]is None and stw[ci]>prev[ci]:trig[ci]=b0
 wok=int(tuple(stw)==W10_256 and wdups==0 and wvf==0 and wmf==0)
 # Verify all 23 hard-cap immediate aborts in 23 live calls!
 cab=0
 for ci in range(23):
  if trig[ci]is not None:
   tc=list(CAPS);tc[ci]=0;rc,_,_,_,_=run_cv(trig[ci],tb,[0]*23,tc)
   if rc==-(ci+1):cab+=1
 all_ok=int(tok and s1_ok and pok and cab==23 and wok)
 # 256 fresh organizer-seeded live natural-distribution CVs!
 out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v4-nat").digest(64)
  stn=[0]*23;_,ps,dp,vf,mf=run_cv(list(struct.unpack(">16I",raw)),tb,stn,CAPS)
  nt1=sum(1 for t,_ in ps if t==1);nt2=sum(1 for t,_ in ps if t==2)
  obs={"v4_tables_ok":tok,"s1_bs_ok":s1_ok,"plant_t1_t2_m3_ok":pok,"cap_aborts_23":cab,"win10000_256_23exact":wok,"nat_t1":nt1,"nat_t2":nt2,"nat_dups":dp,"nat_vfail":vf,"nat_mfail":mf}if it["trial"]==0 else{"ok":all_ok,"t1":nt1,"t2":nt2,"df":dp+vf+mf}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
