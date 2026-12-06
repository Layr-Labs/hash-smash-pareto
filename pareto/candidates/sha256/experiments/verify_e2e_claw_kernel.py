"""<= 1 MiB Double-Claw v3+T2 engine ref: 524,288 rec check, Window-10000 20/20 replay, live yield."""
import base64,hashlib,json,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;M256=(1<<256)-1
K39=struct.unpack(">39I",zlib.decompress(base64.b85decode('c-jG+0Av3`iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSbSy-Wr')))
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9
E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W12P,W13P,W14P,W15P=0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c
G16,G17,R2_MASK,R2_VAL=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_T1={0x2000be60,0xe000be60};T11_T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
COSETS=(0x008d17b4,0x008d1814,0x008d17f4,0x008d17d4,0x008d1bb4,0x008d1834,0x008d1bf4,0x008d1c14,0x008d1e14,0x008d1db4,0x008d18b4,0x008d1df4,0x008d1614,0x008d16b4,0x008d15b4,0x008d15f4)
C_MIN,C_MAX,C_SPAN=0x008d15b4,0x008d1e14,0x0860
COSET_OFF=(51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65)
COSET_NB=(4,4,3,2,2,2,2,2,1,1,1,1,1,1,1,1)
HI19_0,HI19_1=0x2f2bf,0x2f2b7
PC=(5300, 1173000, 404000, 13600, 36500, 1445000, 616000, 762000, 146000, 68000, 51000, 59000, 44900, 48900, 258000, 15800, 3350, 3550, 168, 176)
W10=(208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2)
SB_SZ=sum(w*32 for w in (8192,4096,256,493,16,8,16384))
_PL=zlib.decompress(base64.b85decode('c-jGg0Du2OZZz0v$>KQ9L^Q|y5yVkEt0yYhC!N)ILZsWID|X}IA~P7z_8QtS1bVIThNYh+gnj$1{~4eKR6ElPsfQc{Q%*AnYWO---EC{}fB;1d|My2}R&F@It6L=&yuZ@THHM6R6dRVL7pMECqBS`~RC%0Vl-R;2F;4sr0^n?kxjc0'))
LF=[sum(1<<l for l in range(256) if (l>>k)&1) for k in range(8)]
NF=[v^M256 for v in LF]
PAT=[0x7ffc0e07|(b<<3)|sum(1<<kb for kb,bk in zip((6,7,8,13,14,15,16,17),range(8)) if (ln>>bk)&1) for b in range(8) for ln in range(256)]
M_TE=sum(0x7f<<(11*s) for s in range(23))
import base64,zlib
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8))) for i in range(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1) for i in range(64)]
def rec_slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b];n[k]=(va^vb) if op==0 else ((va&vb) if op==1 else (va|vb));k+=1
 return tuple(n[i]^o if iv else n[i] for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i] for i,iv in _O[32:])

def rr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def s1(x):return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
S14,S15=s1(W14P),s1(W15P)
C_B=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M32;E7B=(A7-S0(A6)-maj(A6,A5,A4))&M32
C6B=(A6-S0(A5))&M32;CW11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M32
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in range(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
 return w
def st1(a,b,c,d,e,f,g,h,k,w):t1=(h+S1(e)+ch(e,f,g)+k+w)&M32;t2=(S0(a)+maj(a,b,c))&M32;return (t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g
def c39(cv,m):
 w=wex(m,39);st=tuple(cv)
 for r in range(39):st=st1(*st,K39[r],w[r])
 return [(iv+v)&M32 for iv,v in zip(cv,st)]
def bs0():
 cl=[s0(1<<j) for j in range(32)];ag=[sum(1<<j for j in range(32) if (cl[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for c in range(32):
  p=next(r for r in range(c,32) if (ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in range(32):
   if r!=c and ((ag[r]>>c)&1):ag[r]^=ag[c]
 return [sum(1<<i for i in range(32) if (ag[i]>>(32+j))&1) for j in range(32)]
IC=bs0()
def s0i(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def pB(b):u=b&0xf77be9f9;return u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10)
def pu4(u):return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def ru4(Y,u4):c0,c1=rec_slp([(Y>>(5+i))&1 for i in range(25)],[(u4>>j)&1 for j in range(4)],1);return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
def k2i(k):b1=(k>>1)&1;return (((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(b1<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(b1^1))
def bh1(y):return (y>>5)&0x1fffff
def bh2(y):return ((((y>>13)^((y>>18)&0xfff))&0xfff)<<8)|((y>>5)&0xff)
def f8k(w):return ((s0((w+0x40000000)&M32)-s0(w))&M32)==T8
def f9k(w):return ((s0((w+0xf7801000)&M32)-s0(w))&M32)==T9
def f10k(w):return ((s0((w+0xc0000000)&M32)-s0(w))&M32)==T10
def f11t(w):d=(s0((w+0x0601dcd4)&M32)-s0(w))&M32;return 1 if d in T11_T1 else (2 if d in T11_T2 else 0)
def rgp(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in range(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-maj(A[3+t],A[2+t],A[1+t]))&M32
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K39[t])&M32 for t in range(12)]+[W12P,W13P,W14P,W15P]
 return mx,[(mx[i]+DELTA[i])&M32 for i in range(16)]
def vgp(cv,mx,my,et):
 if any(((my[i]-mx[i])&M32)!=DELTA[i] for i in range(16)):return False
 wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or ((wy[16]-wx[16])&M32)!=0xf7801000 or ((wy[17]-wx[17])&M32)!=0xc0000000 or any(wx[r]!=wy[r] for r in range(18,24)):return False
 st=tuple(cv);sp=tuple(cv);A=[];E=[]
 for r in range(19):
  st=st1(*st,K39[r],wx[r]);sp=st1(*sp,K39[r],wy[r]);A.append(st[0]);E.append(st[4])
  if (r==17 and sp[0]!=st[0]) or (r==18 and (sp[4]!=st[4] or ((sp[0]-st[0])&M32)!=0xc0000000)):return False
 return A[4:8]==[A4,A5,A6,A7] and E[8:12]==[E8,E9,E10,E11] and f8k(mx[8]) and f9k(mx[9]) and f10k(mx[10]) and f11t(mx[11])==et
def fa(x,y,c):t=x^y;return t^c,(x&y)|(t&c)
def bc(b):return M256 if (b&1) else 0
def cs1(cv,ce0,c9,cx0):
 c01,ca1,c45=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5];p9=((c9>>9)&(c9>>10)&(c9>>11))&1;a9b=(((c9>>9)&0xf)+8)&0xf;a9e=int(a9b==15);S9=a9b+((ce0>>9)&0xf)
 p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&0xfff)+((ce0>>18)&0xfff);lo7=Sh&0x7f;pg=int(lo7>=126);hi5=(Sh>>7)&0x1f;slw=int(p9 or a9e or p18 or pg);ms=[]
 for k in range(8):
  af=(c9&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=bc(af>>6);ef=al+(ce0&0x3f);el=ef&0x3f;ce=bc(ef>>6)
  a0=[bc(al>>b) for b in range(6)]+[0]*24;e0=[bc(el>>b) for b in range(6)]+[0]*24
  for b in range(6,9):a0[b],cn=fa(NF[b-6],bc(c9>>b),cn);e0[b],ce=fa(a0[b],bc(ce0>>b),ce)
  cn9,ce9=cn,ce;cn13=(bc(c9>>12)|cn9) if p9 else bc(c9>>12)
  if not a9e:
   x9=cn9^ce9;g9=cn9&ce9;s0b=bc(S9);e0[9]=s0b^x9;k1=s0b&x9;s1b=bc(S9>>1);e0[10],k2=fa(s1b,g9,k1)
   s2b=bc(S9>>2);e0[11]=s2b^k2;k3=s2b&k2;s3b=bc(S9>>3);e0[12]=s3b^k3;ce13=bc(S9>>4)|(s3b&k3)
  else:
   na9=cn9^M256;ct=ce9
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
   ek=(cn18|ce18) if (lo7&1) else (cn18&ce18)
   for j in range(5):hb=bc(hi5>>j);e0[25+j]=hb^ek;ek&=hb
  sa=([bc(((al>>2)^(c9>>22))>>b)^a0[b+13] for b in range(4)]+[a0[6]^a0[17]^a0[26]]) if not p18 else [a0[b+2]^a0[b+13]^a0[b+22] for b in range(5)]
  se=[e0[b+6]^e0[b+11]^e0[b+25] for b in range(5)];Ks=(cx0+(ca1^(al&c01))+(cv[5]^(el&c45))-al)&M32
  ls=[sa[0]^se[0]^bc(Ks),0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in range(1,4):ls[b],lc[b+1]=fa(sa[b],se[b],bc(Ks>>b))
  ls[4]=sa[4]^se[4]^bc(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3])
  ms.append((ls[0]^M256)&(x1^M256)&x2&(x3^M256)&x4)
 return ms,slw
def cs2(c2):
 r0=((c2>>11)-HI19_0)&0x7ffff
 if (r0&7)==0 or ((r0&8)!=0 and (r0&0x70)==0x70):return 13
 return (9 if (r0&1) else 10) if (r0&8)==0 else (11 if (r0&1) else 12)
def es2(blk,Cw2,c2):
 a2b,(nk1,nk2,nk3,nk7,nk9),val=blk;nk5=(nk2^nk3)^M256;nk4=(nk5&nk1)^M256;nk10=(nk9^M256)&((nk7&nk5)^M256)
 U=[0]*11;r=[0]*11;z=[0]*11;ct=0
 for b in range(11):U[b],ct=fa(a2b[b],bc(Cw2>>b),ct)
 sv=(c2&1)+1;r[0]=bc(sv);cs=bc(sv>>1);nm={1:nk1,2:nk2,3:nk3,4:nk4,5:nk5,7:nk7,9:nk9,10:nk10}
 for b in range(1,11):cb=bc(c2>>b);r[b],cs=((cb^M256)^cs,cb|cs) if b==6 else ((cb^cs,cb&cs) if b==8 else fa(cb,nm[b],cs))
 c11=0
 for b in range(11):z[b],c11=fa(U[b],r[b],c11)
 u18=U[3]^U[7]^z[0];u19=U[4]^U[8]^z[1];u20=U[5]^U[9]^z[2];u21=U[10]^U[6]^z[3]
 t74=U[7]^z[4];t85=U[8]^z[5];t96=U[9]^z[6];pu25=U[10]^z[7];np25=pu25^M256
 pu15=t74^U[5]^z[8];pu16=t85^U[6]^z[9];pu17=t96^U[7]^z[10];pu22=U[1]^u18;pu23=u19^U[2];pu24=u20^U[3]
 pc18=u18^u21^U[4]^pu25;pz14=U[0]^u21;nu18=u18^M256;nu3=U[3]^M256;ps22=U[8]^pu25;np22=ps22^M256
 nc=cs^M256;c2h=(c2>>11)&0x7ffff;rm1=[((c2h-HI19_0-1)&0x7ffff),((c2h-HI19_1-1)&0x7ffff)];r0=[(x+1)&0x7ffff for x in rm1];dl=[r0[i]^rm1[i] for i in range(2)]
 R=[[0]*11+[bc(r0[i]>>j)^(bc(dl[i]>>j)&nc) for j in range(19)] for i in range(2)];out=[]
 for Rh in R:
  p18,p19,p20,p21=Rh[18]^u18,Rh[19]^u19,Rh[20]^u20,Rh[21]^u21;c18_0=pc18^Rh[18]
  c19_0=(Rh[18]&u18)|(c18_0&p18);z19_0,c20_0=c19_0^p19,(Rh[19]&u19)|(c19_0&p19)
  z20_0,c21_0=c20_0^p20,(Rh[20]&u20)|(c20_0&p20);z21_0,c22_0=c21_0^p21,(Rh[21]&u21)|(c21_0&p21)
  P20=p18&p19;P21=P20&p20;P22=P21&p21;z19s=(z19_0,z19_0^p18);z20s=(z20_0,z20_0^P20);z21s=(z21_0,z21_0^P21);c22s=(c22_0,c22_0^P22);c18s=(c18_0,c18_0^M256)
  u15_0=pu15^z19_0;u16_0=pu16^z20_0;u17_0=pu17^z21_0;c14_0=Rh[14]^(pz14^u17_0)
  for u14 in (0,1):
   c14=((c14_0^P21)^M256) if u14 else c14_0;c15=(Rh[14]|c14) if u14 else (Rh[14]&c14)
   u15=u15_0^p18 if u14 else u15_0;u16=u16_0^P20 if u14 else u16_0;u17=u17_0^P21 if u14 else u17_0
   z15,c16=fa(Rh[15],u15,c15);z16,c17=fa(Rh[16],u16,c16);z17,c18_t=fa(Rh[17],u17,c17)
   u22,u23,u24=pu22^z15,pu23^z16,pu24^z17;u11,u12,u13=u22^t74,u23^t85,u24^t96;u26,u27,u28=u22^U[5]^z19s[u14],u23^U[6]^z20s[u14],u24^U[7]^z21s[u14]
   z11,c12=fa(Rh[11],u11,c11);z12,c13=fa(Rh[12],u12,c12);z13,c14_t=fa(Rh[13],u13,c13);u29,u30,u31=(nu18 if u14 else u18)^z11,u15^u19^z12,u16^u20^z13
   ub=U+[u11,u12,u13,M256 if u14 else 0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,np25 if u14 else pu25,u26,u27,u28,u29,u30,u31]
   bd=(c18_t^c18s[u14])|(c14_t^c14);cc=c22s[u14]
   for b in range(22,29):zb,cc=fa(Rh[b],ub[b],cc);bd|=zb^((u29^(np22 if u14 else ps22)) if b==22 else (((nu3 if u14 else U[3])^u31) if b==28 else (ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3])))
   bd|=(cc^Rh[29]^u29)^U[4]^u15;out.append(((bd^M256)&val,ub))
 return out
def bft():
 wf=[b for b in range(32) if (0xe044c2ab>>b)&1];ra=[[] for _ in range(256)];sk=[0]*256;st=[0]*256
 for i in range(8192):
  w11=0x16a83440|sum(1<<wf[k] for k in range(13) if (i>>k)&1);tr=f11t(w11)
  if not tr:continue
  e7=(CW11-w11)&M32
  if (e7&R2_MASK)!=R2_VAL:continue
  a3=(e7-E7B)&M32;c6=(C6B-maj(A5,A4,a3))&M32;kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K39[10])&M32;hi=(kap>>11)&0x7ffff
  if hi!=HI19_0 and hi!=HI19_1:continue
  si=k2i(kap);sk[si]=kap;st[si]=tr;ra[si].append((e7,a3))
 a3t=[None]*256;asi=[]
 for si,v in enumerate(ra):
  if not v:continue
  sv=[a for _,a in sorted(v)];asi.append((si,sv))
  if len(sv)==8:a3t[si]=sv
  else:a3t[si]=sv[:8];a3t[si|1]=sv[8:]
 def k6(g,ce,br):
  m0=(g>>5)&(g>>4)&1;m1=((g>>5)|(g>>4))&1;o=[]
  for v in (0,1):
   s6=v+((g>>3)&1)+ce;d=(m1 if v else m0)-(((g>>1)&1) if (g>>2)&1 else (s6&1))-br
   if (d&1)==(g&1):o.append((v,s6>>1,int(d<0)))
  return o
 trs=[[sum(1<<s for s in range(4) if any((nx>>((c1<<1)|b1))&1 for _,c1,b1 in k6(g,s>>1,s&1))) for nx in range(16)] for g in range(64)]
 am=[(sk[si]&0x7ff,2 if st[si]==1 else 1,a,(a+E7B)&M32,((a+E7B)>>30)&1,(C6B-maj(A5,A4,a))&M32) for si,sv in asi for a in sv]
 def ds(g,dp,b30=None):return [sum(dp[(c1<<1)|b1] for v,c1,b1 in k6(g,s>>1,s&1) if b30 is None or ((v+((g>>3)&1)+(s>>1))&1)==b30) for s in range(4)]
 sc=[];qb=[]
 for ci in range(16):
  f0=COSETS[ci];wm={}
  for k11,wmu,a3,e7,e30,c6 in am:
   cf=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)|((f0>>b)&1) for b in range(32)]
   for fi in (0,1):
    dp30=ds(cf[30]|fi,ds(cf[31]|fi,[1,1,1,1]),e30);rk=sum(1<<s for s in range(4) if dp30[s])
    for b in range(29,-1,-1):
     rk=trs[cf[b]][rk]
     if not rk:break
    if not (rk&1):continue
    dp=dp30
    for b in range(29,10,-1):dp=ds(cf[b],dp)
    fw={(0,0,0):1}
    for b in range(11):
     g=cf[b];nf={}
     for (a2,ce,br),cvv in fw.items():
      for v,c1,b1 in k6(g,ce,br):s2=(a2|(v<<b),c1,b1);nf[s2]=nf.get(s2,0)+cvv
     fw=nf
    for (a2,ce,br),cvv in fw.items():
     rem=dp[(ce<<1)|br]
     if rem:pk=(k11<<11)|a2;wm[pk]=wm.get(pk,0)+cvv*rem*wmu
  sp=[pk for pk,_ in sorted(wm.items(),key=lambda kv:(-kv[1],kv[0]))];nb=min(COSET_NB[ci],(len(sp)+255)//256);sc.append((f0,len(qb),nb))
  for bi in range(nb):
   ck=sp[bi*256:(bi+1)*256];a2b=[0]*11;nkf=[0]*5;val=0
   for ln,pk in enumerate(ck):
    bit=1<<ln;val|=bit;a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff
    for b in range(11):a2b[b]|=bit if (a2>>b)&1 else 0
    for k,bp in enumerate((1,2,3,7,9)):nkf[k]|=bit if (nk>>bp)&1 else 0
   qb.append((a2b,nkf,val))
 B0=pB(0);u0=s0i(B0);Bb=[pB(1<<b)^B0 for b in range(32) if (0xf77be9f9>>b)&1];ub=[s0i(v) for v in Bb]
 rhs=(B0^u0)&0x1f;eq=[(Bb[i]^ub[i])&0x1f for i in range(24)];rw=[sum(1<<c for c in range(24) if (eq[c]>>r)&1)|(((rhs>>r)&1)<<24) for r in range(5)];pv=[]
 for r in range(5):
  pc=next(c for c in range(24) if (rw[r]>>c)&1);pv.append(pc)
  for r2 in range(5):
   if r2!=r and ((rw[r2]>>pc)&1):rw[r2]^=rw[r]
 fc=[c for c in range(24) if c not in pv];Bp,up=B0,u0
 for r,pc in enumerate(pv):
  if (rw[r]>>24)&1:Bp^=Bb[pc];up^=ub[pc]
 nB,nU=[],[]
 for f in fc:
  bv,uv=Bb[f],ub[f]
  for r,pc in enumerate(pv):
   if (rw[r]>>f)&1:bv^=Bb[pc];uv^=ub[pc]
  nB.append(bv);nU.append(uv)
 Bl=[0]*32;Ul=[0]*32
 for k in range(8):
  for b in range(32):
   if (nB[k]>>b)&1:Bl[b]^=LF[k]
   if (nU[k]>>b)&1:Ul[b]^=LF[k]
 re=0;cB,cU=Bp,up
 for hi in range(1,2049):
  Bh=[Bl[b]^(M256 if (cB>>b)&1 else 0) for b in range(32)];Uh=[Ul[b]^(M256 if (cU>>b)&1 else 0) for b in range(32)];Yb=[0]*30;br=0
  for b in range(5,30):t=Bh[b]^Uh[b];Yb[b]=t^br;br=((Bh[b]^M256)&Uh[b])|((t^M256)&br) if b<29 else 0
  c0,c1=rec_slp(Yb[5:30],(Uh[24],Uh[26],Uh[28],Uh[31]),M256)
  if sum((c0[b]^Uh[b])&(c1[b]^Uh[b]) for b in range(32)):re+=1
  if hi<2048:bt=(hi&-hi).bit_length()-1;cB^=nB[8+bt];cU^=nU[8+bt]
 raw=[[] for _ in range(16384)];cB,cU=Bp,up
 for g in range(1,1<<19):Y=(cB-cU)&M32;raw[(Y>>5)&0x3fff].append(((cB&0xf77be9f9)<<10)|(((Y>>24)&0x3f)<<4)|pu4(cU));bt=(g&-g).bit_length()-1;cB^=nB[bt];cU^=nU[bt]
 Y=(cB-cU)&M32;raw[(Y>>5)&0x3fff].append(((cB&0xf77be9f9)<<10)|(((Y>>24)&0x3f)<<4)|pu4(cU))
 bm1=[0]*8192;bm2=[0]*4096;ut=[None]*16384;nst=0
 for bk,ls in enumerate(raw):
  if len(ls)>23:ls.sort();ls=ls[:23]
  nst+=len(ls);d=[]
  for pk in ls:B=pB(pk>>10);Yv=(B-s0i(B))&M32;h1=bh1(Yv);bm1[h1>>8]|=1<<(h1&255);h2=bh2(Yv);bm2[h2>>8]|=1<<(h2&255);d.append(((pk>>4)&0x3f,pk&0xf))
  ut[bk]=d
 del raw
 return a3t,sc,qb,bm1,bm2,ut,nst,re
def cvc(b0):
 cv=c39(IV,b0);ce0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
 ch0=(-cv[6]-K39[1])&M32;c9s=(G16-S14-cw0)&M32;return cv,ce0,ch0,c9s,(G16-S14-cw0-C_B-ch0)&M32
def h16(w,p8):return sum(1<<c for c in range(16) if (w>>(p8+COSET_OFF[c]))&1)
def r1(b0,tb,st,cp):
 a3t,sc,qb,bm1,bm2,ut=tb;cv,ce0,ch0,c9s,cx0=cvc(b0);bms,slw=cs1(cv,ce0,c9s,cx0)
 def g(i):
  if st[i]>=cp[i]:raise ValueError(-(i+1))
  st[i]+=1
 try:
  if slw:g(0)
  for blk in range(8):
   bm=bms[blk]
   while bm:
    lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;a0s=(c9s-PAT[(blk<<8)|ln])&M32;e0s=(a0s+ce0)&M32
    s0a=S0(a0s);mja=maj(a0s,cv[0],cv[1]);s1e=S1(e0s);che=ch(e0s,cv[4],cv[5]);Xv=(cx0+s0a+mja+s1e+che-a0s)&M32
    bx=(Xv-C_MAX)&M32;bb=bx>>5;p8=bb&0xff;q13=bb>>8;dxm=(Xv-C_MIN)&M32;hmc=0
    if (dxm&0x1fff)>=C_SPAN:g(1);h18=(bx>>18)&0xfff;hmc=h16(bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff],p8)
    elif (dxm&0x3ffff)>=C_SPAN:g(2);h18=(bx>>18)&0xfff;hmc=h16((bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff])|((bm1[(q13+1)&0x1fff]&bm2[((q13+1)^h18)&0xfff])<<256),p8)
    else:
     g(3);m1=h16(bm1[q13&0x1fff]|(bm1[(q13+1)&0x1fff]<<256),p8)
     while m1:
      g(4);l1=m1&-m1;ci=l1.bit_length()-1;m1^=l1;h2=bh2((Xv-COSETS[ci])&M32)
      if (bm2[h2>>8]>>(h2&255))&1:hmc|=1<<ci
    while hmc:
     g(5);lh=hmc&-hmc;ci=lh.bit_length()-1;hmc^=lh;f0,bst,nb=sc[ci];x=(Xv-f0)&M32;t6=(x>>24)&0x3f
     hs=[u4 for tg,u4 in ut[(x>>5)&0x3fff] if tg==t6]
     if not hs:continue
     g(6)
     for u4 in hs:
      g(7)
      for u in ru4(x&0x3fffffff,u4):
       df=(((s0(u)-u)&M32)-x)&M32
       if (df&0xbfffffff)!=0:continue
       g(8);fib=f0|(0xc0000000 if (df>>30) else 0);ha0=(ch0-s0a-mja-s1e-che)&M32;a1=(u-ha0)&M32;e1=(cv[2]+a1-s0a-mja)&M32
       cw2=(-S0(a1)-maj(a1,a0s,cv[0])-cv[5]-S1(e1)-ch(e1,e0s,cv[4])-K39[2])&M32;cn2=(G17-S15-u-cw2)&M32;sn=set();s2c=cs2(cn2)
       for bi in range(nb):
        g(s2c)
        for hit,ub in es2(qb[bst+bi],cw2,cn2):
         while hit:
          g(14);lb2=hit&-hit;ln2=lb2.bit_length()-1;hit^=lb2;y=sum(((ub[b]>>ln2)&1)<<b for b in range(32));a2=(y-cw2)&M32;kap=(cn2-((s0(y)-y)&M32))&M32
          if not f10k((kap-a2)&M32):continue
          sz16=(kap>>1)&1;g(16 if sz16 else 15);si=k2i(kap);al=a3t[si]+a3t[si|1] if sz16 else a3t[si]
          for a3 in al:
           e7=(a3+E7B)&M32;e6=(a2+C6B-maj(A5,A4,a3))&M32
           if ((e6>>30)&1)!=((e7>>30)&1) or ((maj(A4,a3,a2)-ch(E8,e7,e6))&M32)!=fib:continue
           g(17)
           if (a2,a3) in sn:continue
           sn.add((a2,a3));e4=(a0s+A4-S0(a3)-maj(a3,a2,a1))&M32;e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M32
           if not f8k((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M32):continue
           tr=f11t((CW11-e7)&M32);g(18 if tr==1 else 19);mx,my=rgp(cv,a0s,a1,a2,a3);return (tr,int(tr==0 or not vgp(cv,mx,my,tr)))
 except ValueError as e:return (e.args[0],0)
 return (0,0)
def sm(x):
 x=(x+0x9e3779b97f4a7c15)&M64;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M64
 z=((z^(z>>27))*0x94d049bb133111eb)&M64;return x,(z^(z>>31))&M64
def gb0(rn):
 b0=[]
 for _ in range(8):rn,r=sm(rn);b0.extend((r&M32,(r>>32)&M32))
 return rn,b0
def main():
 req=json.loads(sys.stdin.read());a3t,sc,qb,bm1,bm2,ut,nst,re=bft();tb=(a3t,sc,qb,bm1,bm2,ut)
 mok=int(SB_SZ==942240 and SB_SZ+24000<=1048576);tok=int(all(x is not None for x in a3t) and len(qb)==29 and nst==376206 and re==0)
 b1=list(struct.unpack(">16I",_PL[:64]));b2=list(struct.unpack(">16I",_PL[64:]))
 cv1,ce0,_,c9s,cx0=cvc(b1);bms,_=cs1(cv1,ce0,c9s,cx0);sok=1
 for k in range(8):
  for ln in range(256):
   a0=(c9s-PAT[(k<<8)|ln])&M32;e0=(a0+ce0)&M32
   if ((bms[k]>>ln)&1)!=int(((cx0+S0(a0)+maj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M32)&0x1f==0x14):sok=0
 s1s=[0]*20;rc1,vf1=r1(b1,tb,s1s,PC);s2s=[0]*20;rc2,vf2=r1(b2,tb,s2s,PC);pok=int(rc1==1 and vf1==0 and rc2==2 and vf2==0);cab=0
 for ci in range(20):
  tc=list(PC);tc[ci]=0;st=[0]*20;ha=0
  for bp in (b1,b2):
   rc,_=r1(bp,tb,st,tc)
   if rc==-(ci+1):ha=1;break
  if not ha:
   rn=0x5233395633543257^(10000*0x9e3779b97f4a7c15)
   for _ in range(128):
    rn,b0=gb0(rn);rc,_=r1(b0,tb,st,tc)
    if rc==-(ci+1):ha=1;break
  cab+=ha
 stw=[0]*20;rn=0x5233395633543257^(10000*0x9e3779b97f4a7c15);wvf=0
 for _ in range(1024):rn,b0=gb0(rn);rc,vf=r1(b0,tb,stw,PC);wvf+=vf
 wok=int(tuple(stw)==W10 and wvf==0);out=[]
 for it in req["trials"]:
  raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v3-nat").digest(128);w32=struct.unpack(">32I",raw);stn=[0]*20;g1=g2=nvf=0
  for k in range(2):
   rc,vf=r1(list(w32[16*k:16*(k+1)]),tb,stn,PC);nvf+=vf
   if rc==1:g1+=1
   elif rc==2:g2+=1
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":{"mem_ok":mok,"tables_ex_524288_ok":tok,"s1_bs_ok":sok,"plant_t1_t2_ok":pok,"cap_aborts_20":cab,"win10000_1024_20exact":wok,"nat_t1":g1,"nat_t2":g2,"nat_live_vfail":nvf}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
