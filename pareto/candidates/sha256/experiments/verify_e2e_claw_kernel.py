"""Step-22 38-cap 8x Double-Claw v3+T2 reference,25x10b u_tab (407,627),Window-10000 38/38 exact replay,live yield."""
import base64,hashlib,json,struct,sys,zlib
_R=range;M32=(1<<32)-1;M64=(1<<64)-1;M8=(1<<256)-1;K39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);DL=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9;E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4;W2,W3,W4,W5=0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c;G16,G17,RM,RV=0xbca1c321,0x71e9ba98,0x18b81020,0x10080000;H0,H1,T8,T9,T10=0x2f2bf,0x2f2b7,0x087ff000,0x03010000,0x087ff000
T11_T1={0x2000be60,0xe000be60};T11_T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};CS=(0x8d17b4,0x8d1814,0x8d17f4,0x8d17d4,0x8d1bb4,0x8d1834,0x8d1bf4,0x8d1c14,0x8d1e14,0x8d1db4,0x8d18b4,0x8d1df4,0x8d1614,0x8d16b4,0x8d15b4,0x8d15f4);CMN,CMX,CSP=0x8d15b4,0x8d1e14,0x0860;COF=(51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65);CNB=(4,4,3,2,2,2,2,2,1,1,1,1,1,1,1,1);CK=0;OC={}
for ci_,of_ in enumerate(COF):CK|=1<<of_;OC[1<<of_]=1<<ci_
CP=(39104,6299433,3007349,3198882,104626,299835,13036391,7117439,1249430,314337,157856,79455,274948,138198,69573,138267,69456,810970,709753,204555,102640,29985,105835,53427,26995,92609,46833,23716,46689,23671,6993,7774467,2207992,131296,25865,25367,941,1041);W10=(208,32599,15641,16553,523,1496,67423,36472,6369,1589,843,397,1376,649,370,717,329,4099,3500,1040,501,138,552,278,131,442,225,130,251,111,34,39045,11065,618,134,119,2,3)
SW=(("BM1",8192),("BM2",4096),("a3_2f2_t2",256),("K4_Q_11",928),("CosetSched",16),("OUTBUF",8),("u_tab",16384));P1=("436e34d868c9e238ce4434c7fb11c4513cab272ad8279dd57742a4dba42b76e3e1223318cff61ada30047aadf086a59f25847dfbadff19a005543bd30ba9871c",);P2=("04534e33076af83a54dd6d6bf18000450cfff74769566e38bfab5b2516bcbfd2cd35868c7d141b96a417a7fba6a235394354799c5f94d8c227314efc0e02e06c",);LBITS=(6,7,8,13,14,15,16,17)
PT=[0x7ffc0e07|(blk<<3)|sum((1<<LBITS[k]) for k in _R(8) if (ln>>k)&1) for blk in _R(8) for ln in _R(256)]
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[i+i+332]|(_S[i+i+333]<<8)),30+i-(_S[i+i+996]|(_S[i+i+997]<<8))) for i in _R(332)];_O=[((_S[i+i+1660]|(_S[i+i+1661]<<8))>>1,_S[i+i+1660]&1) for i in _R(64)]
def _compile():
 o=("^","&","|");q=lambda i,x:f"n{i}^o" if x else f"n{i}";b=[f"n{30+i}=({q(a,ia)}){o[p]}({q(b_,ib)})" for i,(p,ia,ib,a,b_) in enumerate(_G)];si=[f"n{i+1}=(Y>>{5+i})&1" for i in _R(25)]+[f"n{26+i}=(u4>>{i})&1" for i in _R(4)];vi=[f"n{i+1}=Y[{i}]" for i in _R(25)]+[f"n{26+i}=u4[{i}]" for i in _R(4)];o0="|".join(f"(({f'n{i}^1' if iv else f'n{i}'})<<{k})" for k,(i,iv) in enumerate(_O[:32]))
 o1="|".join(f"(({f'n{i}^1' if iv else f'n{i}'})<<{k})" for k,(i,iv) in enumerate(_O[32:]));v0=",".join(f"n{i}^o" if iv else f"n{i}" for i,iv in _O[:32]);v1=",".join(f"n{i}^o" if iv else f"n{i}" for i,iv in _O[32:]);yx="|".join(f"(((u[{k}]>>l)&1)<<{k})" for k in _R(32));ns={};exec("def rs(Y,u4):\n n0=0;o=1;"+";".join(si+b)+f";return ({o0}),({o1})\ndef sl(Y,u4,o):\n n0=0;"+";".join(vi+b)+f";return ({v0}),({v1})\ndef yx(u,l):return {yx}",ns)
 return ns["rs"],ns["sl"],ns["yx"]
r_sc,r_sl,_yx=_compile()
def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
SW4,SW5=s1(W4),s1(W5);CB=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M32;E7B=(A7-S0(A6)-maj(A6,A5,A4))&M32;CE6=(A6-S0(A5))&M32;CW1=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M32
def c39(cv,m):
 w=list(m)+[0]*23;K=K39;M=M32
 for i in _R(16,39):x,y=w[i-2],w[i-15];w[i]=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+w[i-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+w[i-16])&M
 a,b,c,d,e,f,g,h=cv
 for r in _R(39):t1=(h+((((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M)+((e&f)^((~e&M)&g))+K[r]+w[r])&M;t2=(((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M)+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return [(x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))]
def _ic():
 cl=[s0(1<<j) for j in _R(32)];ag=[sum((1<<j) for j in _R(32) if (cl[j]>>i)&1)|(1<<(32+i)) for i in _R(32)]
 for col in _R(32):
  p=next(r for r in _R(col,32) if (ag[r]>>col)&1);ag[col],ag[p]=ag[p],ag[col]
  for r in _R(32):
   if r!=col and ((ag[r]>>col)&1):ag[r]^=ag[col]
 return [sum((1<<i) for i in _R(32) if (ag[i]>>(32+j))&1) for j in _R(32)]
IC=_ic()
def s0i(y):
 x=0
 while y:lsb=y&-y;x^=IC[lsb.bit_length()-1];y^=lsb
 return x
def pB(b):base=b&0xf77be9f9;return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pu4(u):return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def k2i(k):b1=(k>>1)&1;return (((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(b1<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(b1^1))
def bh(y):return ((((y>>13)^((y>>18)&4095))&4095)<<8)|((y>>5)&0xff)
def f8(w):return ((s0((w+0x40000000)&M32)-s0(w))&M32)==T8
def f9(w):return ((s0((w+0xf7801000)&M32)-s0(w))&M32)==T9
def f10(w):return ((s0((w+0xc0000000)&M32)-s0(w))&M32)==T10
def f11(w):d=(s0((w+0x0601dcd4)&M32)-s0(w))&M32;return 1 if d in T11_T1 else (2 if d in T11_T2 else 0)
def rp(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in _R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-maj(A[3+t],A[2+t],A[1+t]))&M32
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K39[t])&M32 for t in _R(12)]+[W2,W3,W4,W5]
 return mx,[(mx[i]+DL[i])&M32 for i in _R(16)]
def vg(cv,mx,my,et):
 if any(((my[i]-mx[i])&M32)!=DL[i] for i in _R(16)):return False
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in _R(16,24):wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M32;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M32
 if wx[16]!=G16 or wx[17]!=G17 or ((wy[16]-wx[16])&M32)!=0xf7801000 or ((wy[17]-wx[17])&M32)!=0xc0000000 or any(wx[r]!=wy[r] for r in _R(18,24)):return False
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in _R(19):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+wx[r])&M32;t2=(S0(a)+maj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32;A.append(a);E.append(e);t1p=(hp+S1(ep)+ch(ep,fp,gp)+K39[r]+wy[r])&M32;t2p=(S0(ap)+maj(ap,bp,cp))&M32;hp,gp,fp,ep,dp,cp,bp,ap=gp,fp,ep,(dp+t1p)&M32,cp,bp,ap,(t1p+t2p)&M32
  if (r==17 and ap!=a) or (r==18 and (ep!=e or ((ap-a)&M32)!=0xc0000000)):return False
 return A[4:8]==[A4,A5,A6,A7] and E[8:12]==[E8,E9,E10,E11] and f8(mx[8]) and f9(mx[9]) and f10(mx[10]) and f11(mx[11])==et
BM=(0,M8);L8=[sum((1<<ln) for ln in _R(256) if (ln>>b)&1) for b in _R(8)];N8=[v^M8 for v in L8]
def s1b(cv,ce0,c9,cx0):
 B=BM;x1a,a1a,x5e=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5];p9=((c9>>9)&(c9>>10)&(c9>>11))&1;a9=(((c9>>9)&0xf)+8)&0xf;ae=a9==15;S9=a9+((ce0>>9)&0xf);p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&4095)+((ce0>>18)&4095);l7=Sh&0x7f;pg=l7>=126;h5=(Sh>>7)&0x1f;slw=int(p9 or ae or p18 or pg);ms=[]
 for k in _R(8):
  af=(c9&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=B[(af>>6)&1];ef=al+(ce0&0x3f);el=ef&0x3f;ce=B[(ef>>6)&1];a0=[B[(al>>b)&1] for b in _R(6)]+[0]*24;e0=[B[(el>>b)&1] for b in _R(6)]+[0]*24
  for b in _R(6,9):
   nb=N8[b-6];a0[b],cn=((nb^cn)^M8,nb|cn) if (c9>>b)&1 else (nb^cn,nb&cn);e0[b],ce=((a0[b]^ce)^M8,a0[b]|ce) if (ce0>>b)&1 else (a0[b]^ce,a0[b]&ce)
  c9i,e9i=cn,ce;c13=(B[(c9>>12)&1]|c9i) if p9 else B[(c9>>12)&1]
  if not ae:x9=c9i^e9i;g9=c9i&e9i;s0b=B[S9&1];e0[9]=s0b^x9;k1=s0b&x9;s1b=B[(S9>>1)&1];t1=s1b^g9;e0[10]=t1^k1;k2=(s1b&g9)|(t1&k1);s2b=B[(S9>>2)&1];e0[11]=s2b^k2;k3=s2b&k2;s3b=B[(S9>>3)&1];e0[12]=s3b^k3;e13=B[(S9>>4)&1]|(s3b&k3)
  else:
   na9=c9i^M8;ct=e9i
   for b in _R(9,13):cb=B[(ce0>>b)&1];te=na9^cb;e0[b]=te^ct;ct=(na9&cb)|(te&ct)
   e13=ct
  cn,ce=c13,e13
  for b in _R(13,18):
   nb=N8[b-10];a0[b],cn=((nb^cn)^M8,nb|cn) if (c9>>b)&1 else (nb^cn,nb&cn)
   if (ce0>>b)&1:
    if b<=15:e0[b]=(a0[b]^ce)^M8
    ce=a0[b]|ce
   else:
    if b<=15:e0[b]=a0[b]^ce
    ce=a0[b]&ce
  c18,e18=cn,ce
  if not p18:
   for b in _R(22,27):a0[b]=B[(c9>>b)&1]
  else:
   ck=c18
   for b in _R(22,27):cb=B[(c9>>b)&1];a0[b]=cb^ck;ck=cb&ck
  if not pg:
   for j in _R(5):e0[25+j]=B[(h5>>j)&1]
  else:
   ek=(c18|e18) if (l7&1) else (c18&e18)
   for j in _R(5):hb=B[(h5>>j)&1];e0[25+j]=hb^ek;ek=hb&ek
  sa=([B[(((al>>2)^(c9>>22))>>b)&1]^a0[b+13] for b in _R(4)]+[a0[6]^a0[17]^a0[26]]) if not p18 else [a0[b+2]^a0[b+13]^a0[b+22] for b in _R(5)];se=[e0[b+6]^e0[b+11]^e0[b+25] for b in _R(5)];Ks=(cx0+(a1a^(al&x1a))+(cv[5]^(el&x5e))-al)&M32;ls=[sa[0]^se[0]^B[Ks&1],0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in _R(1,4):kb=B[(Ks>>b)&1];t=sa[b]^se[b];ls[b]=t^kb;lc[b+1]=(sa[b]&se[b])|(t&kb)
  ls[4]=sa[4]^se[4]^B[(Ks>>4)&1];x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3]);ms.append((ls[0]^M8)&(x1^M8)&x2&(x3^M8)&x4)
 return ms,slw
def s2a(c2):
 r0=((c2>>11)-H0)&524287;l3=r0&7
 if l3==0:m4=r0&0x78;return 8 if (m4==0 or m4==0x78) else 6
 if (r0&8) and (r0&0x70)==0x70:return 7
 if not (r0&8):return 0 if (r0&1) else (1 if (r0&2) else 2)
 return 3 if (r0&1) else (4 if (r0&2) else 5)
def es2(blk,Cw,c2):
 ab,nf,val=blk;k1,k2,k3,k7,k9=nf;k5=(k2^k3)^M8;k4=(k5&k1)^M8;k10=(k9^M8)&((k7&k5)^M8);B=BM;cw0=B[Cw&1];ul=[ab[0]^cw0]+[0]*10;ct=ab[0]&cw0
 for b in _R(1,11):cw=B[(Cw>>b)&1];t=ab[b]^cw;ul[b]=t^ct;ct=(ab[b]&cw)|(t&ct)
 sv=(c2&1)+1;rl=[B[sv&1]]+[0]*10;cb=B[sv>>1];nm=(0,k1,k2,k3,k4,k5,0,k7,0,k9,k10)
 for b in _R(1,11):
  c=B[(c2>>b)&1]
  if b==6:rl[6]=(c^M8)^cb;cb=c|cb
  elif b==8:rl[8]=c^cb;cb=c&cb
  else:n=nm[b];t=c^n;rl[b]=t^cb;cb=(c&n)|(t&cb)
 zl=[ul[0]^rl[0]]+[0]*10;c11=ul[0]&rl[0]
 for b in _R(1,11):t=rl[b]^ul[b];zl[b]=t^c11;c11=(rl[b]&ul[b])|(t&c11)
 cv=cb&val;isc=int(cv==0 or cv==val);ncb=cb^M8;u0,u1,u2,u3,u4,u5,u6,u7,u8,u9,u10=ul;u18=u3^u7^zl[0];u19=u4^u8^zl[1];u20=u5^u9^zl[2];u21=u10^u6^zl[3];t74=u7^zl[4];t85=u8^zl[5];t96=u9^zl[6];pu5=u10^zl[7];np5=pu5^M8;pa5=t74^u5^zl[8];pa6=t85^u6^zl[9];pa7=t96^u7^zl[10];pb2=u1^u18;pb3=u19^u2;pb4=u20^u3;p8_=u18^u21^u4^pu5;p4_=u0^u21;n8_=u18^M8;nu3=u3^M8;ps2=u8^pu5;np2=ps2^M8
 ch_=(c2>>11)&524287;rm0=(ch_-H0-1)&524287;rm1=(ch_-H1-1)&524287;r0=[(rm0+1)&524287,(rm1+1)&524287];dl=[r0[0]^rm0,r0[1]^rm1];R=[[0]*11+[B[(r0[i]>>j)&1]^(B[(dl[i]>>j)&1]&ncb) for j in _R(19)] for i in _R(2)];out=[]
 for hi in (0,1):
  Rh=R[hi];r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29=Rh[14:30];r11,r12,r13=Rh[11],Rh[12],Rh[13];g18,p18=r18&u18,r18^u18;g19,p19=r19&u19,r19^u19;g20,p20=r20&u20,r20^u20;g21,p21=r21&u21,r21^u21;k18=p8_^r18;k19=g18|(k18&p18);y19=k19^p19;k20=g19|(k19&p19);y20=k20^p20;k21=g20|(k20&p20);y21=k21^p21;k22=g21|(k21&p21)
  P20=p18&p19;P21=P20&p20;P22=P21&p21;z9s=(y19,y19^p18);z0s=(y20,y20^P20);z1s=(y21,y21^P21);c2s=(k22,k22^P22);c8s=(k18,k18^M8);v15=pa5^y19;v16=pa6^y20;v17=pa7^y21;k14=r14^(p4_^v17)
  for u14 in (0,1):
   c14=((k14^P21)^M8) if u14 else k14;c15=(r14|c14) if u14 else (r14&c14);u15=v15^p18 if u14 else v15;u16=v16^P20 if u14 else v16;u17=v17^P21 if u14 else v17;p15=r15^u15;z15=c15^p15;c16=(r15&u15)|(c15&p15);p16=r16^u16;z16=c16^p16;c17=(r16&u16)|(c16&p16);p17=r17^u17;z17=c17^p17;d18=(r17&u17)|(c17&p17);u22=pb2^z15;u23=pb3^z16;u24=pb4^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96;u26=u22^u5^z9s[u14];u27=u23^u6^z0s[u14];u28=u24^u7^z1s[u14]
   p11=r11^u11;z11=c11^p11;c12=(r11&u11)|(c11&p11);p12=r12^u12;z12=c12^p12;c13=(r12&u12)|(c12&p12);p13=r13^u13;z13=c13^p13;d14=(r13&u13)|(c13&p13);u29=(n8_ if u14 else u18)^z11;u30=u15^u19^z12;u31=u16^u20^z13;u25=np5 if u14 else pu5;cc=c2s[u14];eq=[d18^c8s[u14],d14^c14]
   for rh,uh,sh in ((r22,u22,u29^(np2 if u14 else ps2)),(r23,u23,u30^u9^u26),(r24,u24,u31^u10^u27),(r25,u25,u0^u11^u28),(r26,u26,u1^u12^u29),(r27,u27,u2^u13^u30),(r28,u28,(nu3 if u14 else u3)^u31)):pb=rh^uh;eq.append((cc^pb)^sh);cc=(rh&uh)|(cc&pb)
   eq.append((cc^r29^u29)^u4^u15);b8=eq[0]|eq[1]|eq[2]|(eq[3]^eq[7])|(eq[4]^eq[8])|eq[5]|eq[6]|eq[9];h8=(b8^M8)&val;hit=((b8|eq[3]|eq[4]|eq[7]|eq[8])^M8)&val;out.append((h8,hit,ul+[u11,u12,u13,B[u14],u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31] if hit else None))
 return isc,out
def bft():
 wf=[b for b in _R(32) if (0xe044c2ab>>b)&1];ra=[[] for _ in _R(256)];sk=[0]*256;st_=[0]*256
 for i in _R(8192):
  w=0x16a83440
  for k in _R(13):
   if (i>>k)&1:w|=(1<<wf[k])
  tr=f11(w)
  if not tr:continue
  e7=(CW1-w)&M32
  if (e7&RM)!=RV:continue
  a3=(e7-E7B)&M32;c6=(CE6-maj(A5,A4,a3))&M32;kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K39[10])&M32;hi=(kap>>11)&524287
  if hi!=H0 and hi!=H1:continue
  si=k2i(kap);sk[si]=kap;st_[si]=tr;ra[si].append((e7,a3))
 a3t=[None]*256;asi=[]
 for si,v in enumerate(ra):
  if not v:continue
  sv=[a3 for _,a3 in sorted(v)];asi.append((si,sv))
  if len(sv)==8:a3t[si]=sv
  else:a3t[si]=sv[:8];a3t[si|1]=sv[8:]
 trs=[[0]*16 for _ in _R(64)];fl=[[None]*4 for _ in _R(64)]
 for c in _R(64):
  ba4,ba3,bc6,be8,be7,bf=(c>>5)&1,(c>>4)&1,(c>>3)&1,(c>>2)&1,(c>>1)&1,c&1;m0=ba4&ba3;m1=ba4|ba3
  for ce in (0,1):
   for br in (0,1):
    l=[]
    for v in (0,1):
     s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
     if (d&1)==bf:l.append((v,(s6&2)|(d<0)))
    fl[c][(ce<<1)|br]=l
  for nxt in _R(1,16):
   cur=0
   for s in _R(4):
    for _,ns_ in fl[c][s]:
     if (nxt>>ns_)&1:cur|=1<<s;break
   trs[c][nxt]=cur
 am=[]
 for si,sv in asi:
  k11=sk[si]&2047;wm=2 if st_[si]==1 else 1
  for a3 in sv:e7=(a3+E7B)&M32;c6=(CE6-maj(A5,A4,a3))&M32;am.append((k11,wm,a3,e7,(e7>>30)&1,c6))
 def ds(c,dp,b30=None):
  flc=fl[c]
  if b30 is None:return [sum(dp[ns_] for _,ns_ in flc[s]) for s in _R(4)]
  ba4,ba3,bc6,be8,be7,bf=(c>>5)&1,(c>>4)&1,(c>>3)&1,(c>>2)&1,(c>>1)&1,c&1;m0=ba4&ba3;m1=ba4|ba3;nd=[0,0,0,0]
  for ce in (0,1):
   for br in (0,1):
    t=0
    for v in (0,1):
     s6=v+bc6+ce
     if (s6&1)==b30:
      d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
      if (d&1)==bf:t+=dp[(s6&2)|(d<0)]
    nd[(ce<<1)|br]=t
  return nd
 top=[]
 for k11,wm,a3,e7,eb,c6 in am:
  bc0=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1) for b in _R(32)];cfh=[bc0[b]|((0x8d1000>>b)&1) for b in _R(32)]
  for fi in (0,1):
   dp30=ds(cfh[30]|fi,ds(cfh[31]|fi,[1,1,1,1]),eb);rk=sum((1<<s) for s in _R(4) if dp30[s])
   if not rk:continue
   for b in _R(29,11,-1):
    rk=trs[cfh[b]][rk]
    if not rk:break
   if not rk:continue
   dp=dp30
   for b in _R(29,11,-1):dp=ds(cfh[b],dp)
   top.append((k11,wm,bc0[:12],rk,dp))
 sc=[];qb=[]
 for ci in _R(16):
  fb0=CS[ci];wm_={}
  for k11,wm,b12,r12,d12 in top:
   cf0=[b12[b]|((fb0>>b)&1) for b in _R(12)];rk=r12
   for b in _R(11,-1,-1):
    rk=trs[cf0[b]][rk]
    if not rk:break
   if not (rk&1):continue
   dp=ds(cf0[11],d12);fw={0:1}
   for b in _R(11):
    lt=fl[cf0[b]];nf={};vb=1<<(b+2)
    for st,cvv in fw.items():
     hi=st&-4
     for v,ns_ in lt[st&3]:s2=(hi|vb|ns_) if v else (hi|ns_);nf[s2]=nf.get(s2,0)+cvv
    fw=nf
   for st,cvv in fw.items():
    rem=dp[st&3]
    if rem:pk=(k11<<11)|(st>>2);wm_[pk]=wm_.get(pk,0)+cvv*rem*wm
  sp=[pk for pk,_ in sorted(wm_.items(),key=lambda kv:(-kv[1],kv[0]))];nb=min(CNB[ci],(len(sp)+255)//256);sc.append((fb0,len(qb),nb))
  for bi in _R(nb):
   ck=sp[bi*256:(bi+1)*256];a2b=[0]*11;nkf=[0]*5;vl=0
   for ln,pk in enumerate(ck):
    bt=1<<ln;vl|=bt;a2=pk&2047;nk=(~(pk>>11))&2047
    for b in _R(11):
     if (a2>>b)&1:a2b[b]|=bt
    for k,bp in enumerate((1,2,3,7,9)):
     if (nk>>bp)&1:nkf[k]|=bt
   qb.append((a2b,nkf,vl))
 B0=pB(0);u0=s0i(B0);fb=[b for b in _R(32) if (0xf77be9f9>>b)&1];Bb_=[pB(1<<b)^B0 for b in fb];ub_=[s0i(v) for v in Bb_];rhs=(B0^u0)&0x1f;eq=[(Bb_[i]^ub_[i])&0x1f for i in _R(24)];rw=[sum((1<<c) for c in _R(24) if (eq[c]>>r)&1)|(((rhs>>r)&1)<<24) for r in _R(5)];pvs=[]
 for r in _R(5):
  pc=next(c for c in _R(24) if (rw[r]>>c)&1);pvs.append(pc)
  for r2 in _R(5):
   if r2!=r and ((rw[r2]>>pc)&1):rw[r2]^=rw[r]
 fcs=[c for c in _R(24) if c not in pvs];xp=sum((1<<pc) for r,pc in enumerate(pvs) if (rw[r]>>24)&1);Bp,up=B0,u0
 for c in _R(24):
  if (xp>>c)&1:Bp^=Bb_[c];up^=ub_[c]
 nB,nU=[],[]
 for fc in fcs:
  bv,uv=Bb_[fc],ub_[fc]
  for r,pc in enumerate(pvs):
   if (rw[r]>>fc)&1:bv^=Bb_[pc];uv^=ub_[pc]
  nB.append(bv);nU.append(uv)
 M16=(1<<65536)-1;L16=[((M16//((1<<(1<<(k+1)))-1))*(((1<<(1<<k))-1)<<(1<<k)))&M16 for k in _R(16)];Bl=[];Ul=[]
 for b in _R(32):
  mB=mU=0
  for k in _R(16):
   if (nB[k]>>b)&1:mB^=L16[k]
   if (nU[k]>>b)&1:mU^=L16[k]
  Bl.append(mB);Ul.append(mU)
 ree=0;cB,cU=Bp,up
 for hi in _R(1,9):
  Bb=[Bl[b]^(M16 if (cB>>b)&1 else 0) for b in _R(32)];Ub=[Ul[b]^(M16 if (cU>>b)&1 else 0) for b in _R(32)];Yb=[0]*30;br=0
  for b in _R(5,30):
   t=Bb[b]^Ub[b];Yb[b]=t^br
   if b<29:br=((Bb[b]^M16)&Ub[b])|((t^M16)&br)
  c0,c1=r_sl(Yb[5:30],(Ub[24],Ub[26],Ub[28],Ub[31]),M16);d0=d1=0
  for b in _R(32):d0|=c0[b]^Ub[b];d1|=c1[b]^Ub[b]
  if d0&d1:ree+=1
  if hi<8:bt=(hi&-hi).bit_length()-1;cB^=nB[16+bt];cU^=nU[16+bt]
 P0=[(Bp,up,((Bp&0xf77be9f9)<<42)|(pu4(up)<<32))];P1=[(0,0,0)];nBp=[((b&0xf77be9f9)<<42)|(pu4(u)<<32) for b,u in zip(nB,nU)]
 for k in _R(13):b,u,pk=nB[k],nU[k],nBp[k];P0+=[(x^b,y^u,z^pk) for x,y,z in P0]
 for k in _R(13,19):b,u,pk=nB[k],nU[k],nBp[k];P1+=[(x^b,y^u,z^pk) for x,y,z in P1]
 raw=[[] for _ in _R(16384)];ap=[r.append for r in raw];M=M32
 for bh,uh,pkh in P1:
  for bl,ul,pkl in P0:
   Y=((bh^bl)-(uh^ul))&M;ap[(Y>>5)&16383]((pkh^pkl)|((Y&0x3f000000)<<12)|Y)
 bm1=[0]*8192;bm2=[0]*4096;ut=[None]*16384;nst=0;te=0
 for bk,lst in enumerate(raw):
  if len(lst)>25:lst.sort();lst=lst[:25]
  n=len(lst);nst+=n;d=[];c4=n-12;b0,b1,b2,b3=c4&1,(c4>>1)&1,(c4>>2)&1,(c4>>3)&1;o10,a10,g4,g12=b1|b0,b1&b0,b3|b2,b3&b2;ge=(g4|o10,b3|b2|b1,g4|a10,g4,b3|(b2&o10),b3|(b2&b1),b3|(b2&a10),b3,b3&(b2|o10),b3&(b2|b1),b3&(b2|a10),g12,g12&o10)
  if n<12 or n>25 or any(ge[t]!=int(c4>t) for t in _R(13)):te+=1
  for ent in lst:
   pk=ent>>32;Yv=ent&M32;h1=(Yv>>5)&0x1fffff;bm1[h1>>8]|=1<<(h1&255);h2=((((Yv>>13)^((Yv>>18)&4095))&4095)<<8)|((Yv>>5)&0xff);bm2[h2>>8]|=1<<(h2&255);d.append(((pk>>4)&0x3f,pk&0xf))
  ut[bk]=d
 return a3t,sc,qb,bm1,bm2,ut,nst,ree,te
def rc_(b0,tb,st,cp):
 a3t,sc,qb,bm1,bm2,ut=tb;cv=c39(IV,b0);c0,c1,_,c3,c4,c5,c6,c7=cv;M=M32;cmk=CK;o2c=OC;Ce=(c3-S0(c0)-maj(c0,c1,cv[2]))&M;Cw=(Ce-c3-c7-S1(c4)-ch(c4,c5,c6)-K39[0])&M;Ch=(-c6-K39[1])&M;C9=(G16-SW4-Cw)&M;CX=(G16-SW4-Cw-CB-Ch)&M;bms,slw=s1b(cv,Ce,C9,CX)
 if slw:
  if st[0]>=cp[0]:return (-1,0)
  st[0]+=1
 c01=c0&c1;c0a=c0^c1
 for k in _R(8):
  bm=bms[k];pb=k<<8
  while bm:
   lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb;a0=(C9-PT[pb|ln])&M;e0=(a0+Ce)&M;sa=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&M;ma=(a0&c0a)^c01;se=(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&M;ce=(e0&c4)^((~e0&M)&c5);Xv=(CX+sa+ma+se+ce-a0)&M;bx=(Xv-CMX)&M;bb=bx>>5;p8=bb&0xff;q13=bb>>8;dx=(Xv-CMN)&M;hm=0
   if (dx&8191)>=CSP:
    pi=1 if p8<128 else 2
    if st[pi]>=cp[pi]:return (-(pi+1),0)
    st[pi]+=1;h18=(bx>>18)&4095;h=((bm1[q13&8191]&bm2[(q13^h18)&4095])>>p8)&cmk
    while h:l=h&-h;hm|=o2c[l];h^=l
   elif (dx&0x3ffff)>=CSP:
    if st[3]>=cp[3]:return (-4,0)
    st[3]+=1;h18=(bx>>18)&4095;w0=bm1[q13&8191]&bm2[(q13^h18)&4095];w1=bm1[(q13+1)&8191]&bm2[((q13+1)^h18)&4095];h=((w0|(w1<<256))>>p8)&cmk
    while h:l=h&-h;hm|=o2c[l];h^=l
   else:
    if st[4]>=cp[4]:return (-5,0)
    st[4]+=1;h=((bm1[q13&8191]|(bm1[(q13+1)&8191]<<256))>>p8)&cmk;m1=0
    while h:l=h&-h;m1|=o2c[l];h^=l
    while m1:
     if st[5]>=cp[5]:return (-6,0)
     st[5]+=1;l=m1&-m1;ci=l.bit_length()-1;m1^=l;h2=bh((Xv-CS[ci])&M)
     if (bm2[h2>>8]>>(h2&255))&1:hm|=1<<ci
   while hm:
    if st[6]>=cp[6]:return (-7,0)
    st[6]+=1;l=hm&-hm;ci=l.bit_length()-1;hm^=l;fb0,bs,nb=sc[ci];x=(Xv-fb0)&M;t6=(x>>24)&0x3f
    for u4 in [u4 for tg,u4 in ut[(x>>5)&16383] if tg==t6]:
     if st[7]>=cp[7]:return (-8,0)
     st[7]+=1
     for u in r_sc(x&0x3fffffff,u4):
      df=(((s0(u)-u)&M)-x)&M
      if df&0xbfffffff:continue
      if st[8]>=cp[8]:return (-9,0)
      st[8]+=1;fib=fb0|(0xc0000000 if (df>>30) else 0);ha0=(Ch-sa-ma-se-ce)&M;a1=(u-ha0)&M;e1=(cv[2]+a1-sa-ma)&M;Cw=(-S0(a1)-maj(a1,a0,c0)-c5-S1(e1)-ch(e1,e0,c4)-K39[2])&M;c2=(G17-SW5-u-Cw)&M;sn=set();arm=s2a(c2)
      if arm<8:
       r0i=9+arm
       if st[r0i]>=cp[r0i]:return (-(r0i+1),0)
       st[r0i]+=1
      sc_c=17 if arm<3 else (18 if arm<6 else 13+arm);vc_c=22+arm
      for bi in _R(nb):
       isc,rw=es2(qb[bs+bi],Cw,c2);si_=sc_c if isc else vc_c
       if st[si_]>=cp[si_]:return (-(si_+1),0)
       st[si_]+=1
       for h8,hit,ub in rw:
        for hl in _R(4):
         hm8=(h8>>(64*hl))&M64
         if hm8:
          if st[31]>=cp[31]:return (-32,0)
          st[31]+=1
         hb=(hit>>(64*hl))&M64
         while hb:
          if st[32]>=cp[32]:return (-33,0)
          st[32]+=1;l2=hb&-hb;ln=l2.bit_length()-1;hb^=l2;y=_yx(ub,ln+(hl<<6));a2=(y-Cw)&M;kp=(c2-((s0(y)-y)&M))&M
          if not f10((kp-a2)&M):continue
          sz=(kp>>1)&1;gi=34 if sz else 33
          if st[gi]>=cp[gi]:return (-(gi+1),0)
          st[gi]+=1;si=k2i(kp);al=a3t[si]+a3t[si|1] if sz else a3t[si]
          for a3 in al:
           e7=(a3+E7B)&M;e6=(a2+CE6-maj(A5,A4,a3))&M
           if ((e6>>30)&1)!=((e7>>30)&1) or ((maj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
           if st[35]>=cp[35]:return (-36,0)
           st[35]+=1
           if (a2,a3) in sn:continue
           sn.add((a2,a3));e4=(a0+A4-S0(a3)-maj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M
           if not f8((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M):continue
           tr=f11((CW1-e7)&M);gi=36 if tr==1 else 37
           if st[gi]>=cp[gi]:return (-(gi+1),0)
           st[gi]+=1;mx,my=rp(cv,a0,a1,a2,a3)
           return (tr,int(tr==0 or not vg(cv,mx,my,tr)))
 return (0,0)
def sm64(x):x=(x+0x9e3779b97f4a7c15)&M64;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64;return x,(z^(z>>31))&M64
def main():
 req=json.load(sys.stdin);a3t,sc,qb,bm1,bm2,ut,nst,re,te=bft();tb=(a3t,sc,qb,bm1,bm2,ut);sb_=sum(w*32 for _,w in SW);mo=int(sb_==956160 and sb_+24000<=1048576);to=int(all(x is not None for x in a3t) and len(qb)==29 and nst==407627 and re==0 and te==0);p1=list(struct.unpack(">16I",bytes.fromhex(P1[0])));p2=list(struct.unpack(">16I",bytes.fromhex(P2[0])));cv1=c39(IV,p1);C_e0=(cv1[3]-S0(cv1[0])-maj(cv1[0],cv1[1],cv1[2]))&M32;C_w0=(C_e0-cv1[3]-cv1[7]-S1(cv1[4])-ch(cv1[4],cv1[5],cv1[6])-K39[0])&M32
 C_h0=(-cv1[6]-K39[1])&M32;C9s=(G16-SW4-C_w0)&M32;CX0=(G16-SW4-C_w0-CB-C_h0)&M32;bms,_=s1b(cv1,C_e0,C9s,CX0);so=1
 for blk in _R(8):
  for ln in _R(256):
   a0=(C9s-PT[(blk<<8)|ln])&M32;e0=(a0+C_e0)&M32;X=(CX0+S0(a0)+maj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M32
   if ((bms[blk]>>ln)&1)!=int((X&0x1f)==0x14):so=0
 s1_=[0]*38;rc1,vf1=rc_(p1,tb,s1_,CP);s2_=[0]*38;rc2,vf2=rc_(p2,tb,s2_,CP);po=int(rc1==1 and vf1==0 and rc2==2 and vf2==0);rng=0x5233395633543257^(10000*0x9e3779b97f4a7c15);wb=[];sw_=[0]*38;wvf=0
 for _ in _R(1024):
  b0=[]
  for _ in _R(8):rng,r=sm64(rng);b0.append(r&M32);b0.append((r>>32)&M32)
  wb.append(b0);_,vf=rc_(b0,tb,sw_,CP);wvf+=vf
 wk=int(tuple(sw_)==W10 and wvf==0);ca=0
 for ci in _R(38):
  tc=list(CP);tc[ci]=0;st=[0]*38;ha=0
  for bp in [p1,p2]+wb[:96]:
   rc,_=rc_(bp,tb,st,tc)
   if rc==-(ci+1):ha=1;break
  ca+=ha
 out=[]
 for item in req["trials"]:
  tid=item["trial"];sb=bytes.fromhex(item["seed"]);raw=hashlib.shake_256(sb+b"r39-v3-nat").digest(128);w32=struct.unpack(">32I",raw);sn_=[0]*38;g1=g2=nvf=0
  for k in _R(2):
   rc,vf=rc_(list(w32[16*k:16*(k+1)]),tb,sn_,CP);nvf+=vf
   if rc==1:g1+=1
   elif rc==2:g2+=1
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"mem_ok":mo,"tables_ex_524288_ok":to,"s1_bs_ok":so,"plant_t1_t2_ok":po,"cap_aborts_38":ca,"win10000_1024_38exact":wk,"nat_t1":g1,"nat_t2":g2,"nat_live_vfail":nvf}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
