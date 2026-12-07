"""Organizer experiment: full <= 1 MiB Double-Claw v3+T2 engine reference, exhaustive 524,288 rec check, Window-10000 20/20 bit-exact replay, and live yield."""
import base64,hashlib,json,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;M8=(1<<256)-1;BM=(0,M8)
K39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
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
COF=(51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65)
CMK=sum(1<<o for o in COF);O2C={1<<o:1<<i for i,o in enumerate(COF)}
CNB=(4,4,3,2,2,2,2,2,1,1,1,1,1,1,1,1)
HI19_0,HI19_1=0x2f2bf,0x2f2b7
CAPS=(5133,1166989,401285,13424,35670,1434328,610842,755569,145204,66900,58925,29750,15280,4591,256212,15548,3152,3341,145,154)
W10K=(208,48298,16575,523,1396,59340,25029,30940,5884,2649,2033,2259,1728,1910,10247,587,127,107,1,2)
SW=(("BM1",8192),("BM2",4096),("a3_2f2_t2",256),("K4_Q_11",928),("CosetSched",16),("OUTBUF",8),("u_tab",16384))
PLANT_T1=("436e34d868c9e238ce4434c7fb11c4513cab272ad8279dd57742a4dba42b76e3e1223318cff61ada30047aadf086a59f25847dfbadff19a005543bd30ba9871c",)
PLANT_T2=("04534e33076af83a54dd6d6bf18000450cfff74769566e38bfab5b2516bcbfd2cd35868c7d141b96a417a7fba6a235394354799c5f94d8c227314efc0e02e06c",)
LBITS=(6,7,8,13,14,15,16,17)
PT=[0x7ffc0e07|(blk<<3)|sum((1<<LBITS[k]) for k in range(8) if (ln>>k)&1) for blk in range(8) for ln in range(256)]
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[i+i+332]|(_S[i+i+333]<<8)),30+i-(_S[i+i+996]|(_S[i+i+997]<<8))) for i in range(332)]
_O=[((_S[i+i+1660]|(_S[i+i+1661]<<8))>>1,_S[i+i+1660]&1) for i in range(64)]
def _compile():
 o=("^","&","|");q=lambda i,x:f"n{i}^o" if x else f"n{i}"
 b=[f"n{30+i}=({q(a,ia)}){o[p]}({q(b_,ib)})" for i,(p,ia,ib,a,b_) in enumerate(_G)]
 si=[f"n{i+1}=(Y>>{5+i})&1" for i in range(25)]+[f"n{26+i}=(u4>>{i})&1" for i in range(4)]
 vi=[f"n{i+1}=Y[{i}]" for i in range(25)]+[f"n{26+i}=u4[{i}]" for i in range(4)]
 o0="|".join(f"(({f'n{i}^1' if iv else f'n{i}'})<<{k})" for k,(i,iv) in enumerate(_O[:32]))
 o1="|".join(f"(({f'n{i}^1' if iv else f'n{i}'})<<{k})" for k,(i,iv) in enumerate(_O[32:]))
 v0=",".join(f"n{i}^o" if iv else f"n{i}" for i,iv in _O[:32]);v1=",".join(f"n{i}^o" if iv else f"n{i}" for i,iv in _O[32:])
 yx="|".join(f"(((u[{k}]>>l)&1)<<{k})" for k in range(32))
 ns={};exec("def rs(Y,u4):\n n0=0;o=1;"+";".join(si+b)+f";return ({o0}),({o1})\ndef sl(Y,u4,o):\n n0=0;"+";".join(vi+b)+f";return ({v0}),({v1})\ndef yx(u,l):return {yx}",ns)
 return ns["rs"],ns["sl"],ns["yx"]
r_sc,r_sl,_yx=_compile()
def S0(x):return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def S1(x):return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def s0(x):return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def s1(x):return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
S1_W14,S1_W15=s1(W14P),s1(W15P)
C_BASE=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M32;E7_BASE=(A7-S0(A6)-maj(A6,A5,A4))&M32
C_E6_BASE=(A6-S0(A5))&M32;C_W11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M32
def compress39(cv,m):
 w=list(m)+[0]*23;K=K39;M=M32
 for i in range(16,39):x,y=w[i-2],w[i-15];w[i]=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+w[i-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+w[i-16])&M
 a,b,c,d,e,f,g,h=cv
 for r in range(39):t1=(h+((((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M)+((e&f)^((~e&M)&g))+K[r]+w[r])&M;t2=(((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M)+((a&b)^(a&c)^(b&c)))&M;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return [(iv+v)&M for iv,v in zip(cv,(a,b,c,d,e,f,g,h))]
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)];aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
 for col in range(32):
  p=next(r for r in range(col,32) if (aug[r]>>col)&1);aug[col],aug[p]=aug[p],aug[col]
  for r in range(32):
   if r!=col and ((aug[r]>>col)&1):aug[r]^=aug[col]
 return [sum((1<<i) for i in range(32) if (aug[i]>>(32+j))&1) for j in range(32)]
INV_COLS=build_s0_inv()
def s0_inv(y):
 x=0
 while y:lsb=y&-y;x^=INV_COLS[lsb.bit_length()-1];y^=lsb
 return x
def pB(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pack_u4(u):return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def k2i(k):b1=(k>>1)&1;return (((k>>30)&3)<<6)|(((k>>14)&1)<<5)|(b1<<4)|(((k>>9)&1)<<3)|(((k>>7)&1)<<2)|(((k>>3)&1)<<1)|(((k>>2)&1)&(b1^1))
def bm2_hash(y):return ((((y>>13)^((y>>18)&0xfff))&0xfff)<<8)|((y>>5)&0xff)
def f8_ok(w):return ((s0((w+0x40000000)&M32)-s0(w))&M32)==T8
def f9_ok(w):return ((s0((w+0xf7801000)&M32)-s0(w))&M32)==T9
def f10_ok(w):return ((s0((w+0xc0000000)&M32)-s0(w))&M32)==T10
def f11_tier(w):d=(s0((w+0x0601dcd4)&M32)-s0(w))&M32;return 1 if d in T11_T1 else (2 if d in T11_T2 else 0)
def rec_p(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in range(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-maj(A[3+t],A[2+t],A[1+t]))&M32
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K39[t])&M32 for t in range(12)]+[W12P,W13P,W14P,W15P]
 return mx,[(mx[i]+DELTA[i])&M32 for i in range(16)]
def ver_gp(cv,mx,my,et):
 if any(((my[i]-mx[i])&M32)!=DELTA[i] for i in range(16)):return False
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in range(16,24):wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M32;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M32
 if wx[16]!=G16 or wx[17]!=G17 or ((wy[16]-wx[16])&M32)!=0xf7801000 or ((wy[17]-wx[17])&M32)!=0xc0000000 or any(wx[r]!=wy[r] for r in range(18,24)):return False
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in range(19):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+wx[r])&M32;t2=(S0(a)+maj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32;A.append(a);E.append(e)
  t1p=(hp+S1(ep)+ch(ep,fp,gp)+K39[r]+wy[r])&M32;t2p=(S0(ap)+maj(ap,bp,cp))&M32;hp,gp,fp,ep,dp,cp,bp,ap=gp,fp,ep,(dp+t1p)&M32,cp,bp,ap,(t1p+t2p)&M32
  if (r==17 and ap!=a) or (r==18 and (ep!=e or ((ap-a)&M32)!=0xc0000000)):return False
 return A[4:8]==[A4,A5,A6,A7] and E[8:12]==[E8,E9,E10,E11] and f8_ok(mx[8]) and f9_ok(mx[9]) and f10_ok(mx[10]) and f11_tier(mx[11])==et
LF8=[sum((1<<l) for l in range(256) if (l>>k)&1) for k in range(8)]
NF8=[v^M8 for v in LF8]
def s1_8b(cv,ce0,c9,cx0):
 B=BM;x1a,a1a,x5e=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
 p9=((c9>>9)&(c9>>10)&(c9>>11))&1;a9=(((c9>>9)&0xf)+8)&0xf;ae=a9==15;S9=a9+((ce0>>9)&0xf)
 p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&0xfff)+((ce0>>18)&0xfff);l7=Sh&0x7f;pg=l7>=126;h5=(Sh>>7)&0x1f
 slw=int(p9 or ae or p18 or pg);ms=[]
 for k in range(8):
  af=(c9&0x3f)+((~(7|(k<<3)))&0x3f)+1;al=af&0x3f;cn=B[(af>>6)&1];ef=al+(ce0&0x3f);el=ef&0x3f;ce=B[(ef>>6)&1]
  a0=[B[(al>>b)&1] for b in range(6)]+[0]*24;e0=[B[(el>>b)&1] for b in range(6)]+[0]*24
  for b in range(6,9):
   nb=NF8[b-6];a0[b],cn=((nb^cn)^M8,nb|cn) if (c9>>b)&1 else (nb^cn,nb&cn);e0[b],ce=((a0[b]^ce)^M8,a0[b]|ce) if (ce0>>b)&1 else (a0[b]^ce,a0[b]&ce)
  c9i,e9i=cn,ce;c13=(B[(c9>>12)&1]|c9i) if p9 else B[(c9>>12)&1]
  if not ae:x9=c9i^e9i;g9=c9i&e9i;s0b=B[S9&1];e0[9]=s0b^x9;k1=s0b&x9;s1b=B[(S9>>1)&1];t1=s1b^g9;e0[10]=t1^k1;k2=(s1b&g9)|(t1&k1);s2b=B[(S9>>2)&1];e0[11]=s2b^k2;k3=s2b&k2;s3b=B[(S9>>3)&1];e0[12]=s3b^k3;e13=B[(S9>>4)&1]|(s3b&k3)
  else:
   na9=c9i^M8;ct=e9i
   for b in range(9,13):cb=B[(ce0>>b)&1];te=na9^cb;e0[b]=te^ct;ct=(na9&cb)|(te&ct)
   e13=ct
  cn,ce=c13,e13
  for b in range(13,18):
   nb=NF8[b-10];a0[b],cn=((nb^cn)^M8,nb|cn) if (c9>>b)&1 else (nb^cn,nb&cn)
   if (ce0>>b)&1:
    if b<=15:e0[b]=(a0[b]^ce)^M8
    ce=a0[b]|ce
   else:
    if b<=15:e0[b]=a0[b]^ce
    ce=a0[b]&ce
  c18,e18=cn,ce
  if not p18:
   for b in range(22,27):a0[b]=B[(c9>>b)&1]
  else:
   ck=c18
   for b in range(22,27):cb=B[(c9>>b)&1];a0[b]=cb^ck;ck=cb&ck
  if not pg:
   for j in range(5):e0[25+j]=B[(h5>>j)&1]
  else:
   ek=(c18|e18) if (l7&1) else (c18&e18)
   for j in range(5):hb=B[(h5>>j)&1];e0[25+j]=hb^ek;ek=hb&ek
  sa=([B[(((al>>2)^(c9>>22))>>b)&1]^a0[b+13] for b in range(4)]+[a0[6]^a0[17]^a0[26]]) if not p18 else [a0[b+2]^a0[b+13]^a0[b+22] for b in range(5)]
  se=[e0[b+6]^e0[b+11]^e0[b+25] for b in range(5)]
  Ks=(cx0+(a1a^(al&x1a))+(cv[5]^(el&x5e))-al)&M32;ls=[sa[0]^se[0]^B[Ks&1],0,0,0,0];lc=[0,sa[0]|se[0],0,0,0]
  for b in range(1,4):kb=B[(Ks>>b)&1];t=sa[b]^se[b];ls[b]=t^kb;lc[b+1]=(sa[b]&se[b])|(t&kb)
  ls[4]=sa[4]^se[4]^B[(Ks>>4)&1];x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3])
  ms.append((ls[0]^M8)&(x1^M8)&x2&(x3^M8)&x4)
 return ms,slw
def s2_cat(c2):
 r0=((c2>>11)-HI19_0)&0x7ffff;l3=r0&7
 if l3==0 or ((r0&8)!=0 and (r0&0x70)==0x70):return 13
 return (9 if (r0&1) else 10) if (r0&8)==0 else (11 if (r0&1) else 12)
def ev_s2(blk,Cw2,c2):
 ab,nf,val=blk;k1,k2,k3,k7,k9=nf;k5=(k2^k3)^M8;k4=(k5&k1)^M8;k10=(k9^M8)&((k7&k5)^M8);B=BM
 cw0=B[Cw2&1];ul=[ab[0]^cw0]+[0]*10;ct=ab[0]&cw0
 for b in range(1,11):cw=B[(Cw2>>b)&1];t=ab[b]^cw;ul[b]=t^ct;ct=(ab[b]&cw)|(t&ct)
 sv=(c2&1)+1;rl=[B[sv&1]]+[0]*10;cb=B[sv>>1];nm=(0,k1,k2,k3,k4,k5,0,k7,0,k9,k10)
 for b in range(1,11):
  c=B[(c2>>b)&1]
  if b==6:rl[6]=(c^M8)^cb;cb=c|cb
  elif b==8:rl[8]=c^cb;cb=c&cb
  else:n=nm[b];t=c^n;rl[b]=t^cb;cb=(c&n)|(t&cb)
 zl=[ul[0]^rl[0]]+[0]*10;c11=ul[0]&rl[0]
 for b in range(1,11):t=rl[b]^ul[b];zl[b]=t^c11;c11=(rl[b]&ul[b])|(t&c11)
 u0,u1,u2,u3,u4,u5,u6,u7,u8,u9,u10=ul;u18=u3^u7^zl[0];u19=u4^u8^zl[1];u20=u5^u9^zl[2];u21=u10^u6^zl[3]
 t74=u7^zl[4];t85=u8^zl[5];t96=u9^zl[6];pu25=u10^zl[7];np25=pu25^M8
 p15a=t74^u5^zl[8];p16a=t85^u6^zl[9];p17a=t96^u7^zl[10];p22a=u1^u18;p23a=u19^u2;p24a=u20^u3
 pc18=u18^u21^u4^pu25;pz14=u0^u21;nu18=u18^M8;nu3=u3^M8;ps22=u8^pu25;np22=ps22^M8
 ncb=cb^M8;ch_=(c2>>11)&0x7ffff;rm0=(ch_-HI19_0-1)&0x7ffff;rm1=(ch_-HI19_1-1)&0x7ffff;r0=[(rm0+1)&0x7ffff,(rm1+1)&0x7ffff];dl=[r0[0]^rm0,r0[1]^rm1]
 R=[[0]*11+[B[(r0[i]>>j)&1]^(B[(dl[i]>>j)&1]&ncb) for j in range(19)] for i in range(2)];out=[]
 for hi in (0,1):
  Rh=R[hi];r14,r15,r16,r17,r18,r19,r20,r21,r22,r23,r24,r25,r26,r27,r28,r29=Rh[14:30];r11,r12,r13=Rh[11],Rh[12],Rh[13]
  g18,p18=r18&u18,r18^u18;g19,p19=r19&u19,r19^u19;g20,p20=r20&u20,r20^u20;g21,p21=r21&u21,r21^u21
  k18=pc18^r18;k19=g18|(k18&p18);y19=k19^p19;k20=g19|(k19&p19);y20=k20^p20;k21=g20|(k20&p20);y21=k21^p21;k22=g21|(k21&p21)
  P20=p18&p19;P21=P20&p20;P22=P21&p21;z19s=(y19,y19^p18);z20s=(y20,y20^P20);z21s=(y21,y21^P21);c22s=(k22,k22^P22);c18s=(k18,k18^M8)
  v15=p15a^y19;v16=p16a^y20;v17=p17a^y21;k14=r14^(pz14^v17)
  for u14 in (0,1):
   c14=((k14^P21)^M8) if u14 else k14;c15=(r14|c14) if u14 else (r14&c14)
   u15=v15^p18 if u14 else v15;u16=v16^P20 if u14 else v16;u17=v17^P21 if u14 else v17
   p15=r15^u15;z15=c15^p15;c16=(r15&u15)|(c15&p15);p16=r16^u16;z16=c16^p16;c17=(r16&u16)|(c16&p16);p17=r17^u17;z17=c17^p17;d18=(r17&u17)|(c17&p17)
   u22=p22a^z15;u23=p23a^z16;u24=p24a^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96;u26=u22^u5^z19s[u14];u27=u23^u6^z20s[u14];u28=u24^u7^z21s[u14]
   p11=r11^u11;z11=c11^p11;c12=(r11&u11)|(c11&p11);p12=r12^u12;z12=c12^p12;c13=(r12&u12)|(c12&p12);p13=r13^u13;z13=c13^p13;d14=(r13&u13)|(c13&p13)
   u29=(nu18 if u14 else u18)^z11;u30=u15^u19^z12;u31=u16^u20^z13;u25=np25 if u14 else pu25;cc=c22s[u14];bad=(d18^c18s[u14])|(d14^c14)
   for rh,uh,sh in ((r22,u22,u29^(np22 if u14 else ps22)),(r23,u23,u30^u9^u26),(r24,u24,u31^u10^u27),(r25,u25,u0^u11^u28),(r26,u26,u1^u12^u29),(r27,u27,u2^u13^u30),(r28,u28,(nu3 if u14 else u3)^u31)):pb=rh^uh;bad|=(cc^pb)^sh;cc=(rh&uh)|(cc&pb)
   bad|=(cc^r29^u29)^u4^u15;hit=(bad^M8)&val
   if hit:out.append((hit,ul+[u11,u12,u13,B[u14],u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,u25,u26,u27,u28,u29,u30,u31]))
 return out
def build_full_tables():
 wf=[b for b in range(32) if (0xe044c2ab>>b)&1];ra=[[] for _ in range(256)];sk=[0]*256;st_=[0]*256
 for i in range(8192):
  w=0x16a83440
  for k in range(13):
   if (i>>k)&1:w|=(1<<wf[k])
  tr=f11_tier(w)
  if not tr:continue
  e7=(C_W11-w)&M32
  if (e7&R2_MASK)!=R2_VAL:continue
  a3=(e7-E7_BASE)&M32;c6=(C_E6_BASE-maj(A5,A4,a3))&M32;kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K39[10])&M32;hi=(kap>>11)&0x7ffff
  if hi!=HI19_0 and hi!=HI19_1:continue
  si=k2i(kap);sk[si]=kap;st_[si]=tr;ra[si].append((e7,a3))
 a3t=[None]*256;asi=[]
 for si,v in enumerate(ra):
  if not v:continue
  sv=[a3 for _,a3 in sorted(v)];asi.append((si,sv))
  if len(sv)==8:a3t[si]=sv
  else:a3t[si]=sv[:8];a3t[si|1]=sv[8:]
 trs=[[0]*16 for _ in range(64)];fl=[[None]*4 for _ in range(64)]
 for c in range(64):
  ba4,ba3,bc6,be8,be7,bf=(c>>5)&1,(c>>4)&1,(c>>3)&1,(c>>2)&1,(c>>1)&1,c&1;m0=ba4&ba3;m1=ba4|ba3
  for ce in (0,1):
   for br in (0,1):
    l=[]
    for v in (0,1):
     s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
     if (d&1)==bf:l.append((v,(s6&2)|(d<0)))
    fl[c][(ce<<1)|br]=l
  for nxt in range(1,16):
   cur=0
   for s in range(4):
    for _,ns in fl[c][s]:
     if (nxt>>ns)&1:cur|=1<<s;break
   trs[c][nxt]=cur
 am=[]
 for si,sv in asi:
  k11=sk[si]&0x7ff;wm=2 if st_[si]==1 else 1
  for a3 in sv:e7=(a3+E7_BASE)&M32;c6=(C_E6_BASE-maj(A5,A4,a3))&M32;am.append((k11,wm,a3,e7,(e7>>30)&1,c6))
 def ds(c,dp,b30=None):
  flc=fl[c]
  if b30 is None:return [sum(dp[ns] for _,ns in flc[s]) for s in range(4)]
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
  bc0=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1) for b in range(32)]
  cfh=[bc0[b]|((0x008d1000>>b)&1) for b in range(32)]
  for fi in (0,1):
   dp30=ds(cfh[30]|fi,ds(cfh[31]|fi,[1,1,1,1]),eb);rk=sum((1<<s) for s in range(4) if dp30[s])
   if not rk:continue
   for b in range(29,11,-1):
    rk=trs[cfh[b]][rk]
    if not rk:break
   if not rk:continue
   dp=dp30
   for b in range(29,11,-1):dp=ds(cfh[b],dp)
   top.append((k11,wm,bc0[:12],rk,dp))
 sc=[];qb=[]
 for ci in range(16):
  fb0=COSETS[ci];wm_={}
  for k11,wm,b12,r12,d12 in top:
   cf0=[b12[b]|((fb0>>b)&1) for b in range(12)];rk=r12
   for b in range(11,-1,-1):
    rk=trs[cf0[b]][rk]
    if not rk:break
   if not (rk&1):continue
   dp=ds(cf0[11],d12);fw={0:1}
   for b in range(11):
    lt=fl[cf0[b]];nf={};vb=1<<(b+2)
    for st,cvv in fw.items():
     hi=st&-4
     for v,ns in lt[st&3]:s2=(hi|vb|ns) if v else (hi|ns);nf[s2]=nf.get(s2,0)+cvv
    fw=nf
   for st,cvv in fw.items():
    rem=dp[st&3]
    if rem:pk=(k11<<11)|(st>>2);wm_[pk]=wm_.get(pk,0)+cvv*rem*wm
  sp=[pk for pk,_ in sorted(wm_.items(),key=lambda kv:(-kv[1],kv[0]))]
  nb=min(CNB[ci],(len(sp)+255)//256);sc.append((fb0,len(qb),nb))
  for bi in range(nb):
   ck=sp[bi*256:(bi+1)*256];a2b=[0]*11;nkf=[0]*5;vl=0
   for ln,pk in enumerate(ck):
    bt=1<<ln;vl|=bt;a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff
    for b in range(11):
     if (a2>>b)&1:a2b[b]|=bt
    for k,bp in enumerate((1,2,3,7,9)):
     if (nk>>bp)&1:nkf[k]|=bt
   qb.append((a2b,nkf,vl))
 B0=pB(0);u0=s0_inv(B0);fb=[b for b in range(32) if (0xf77be9f9>>b)&1]
 Bb_=[pB(1<<b)^B0 for b in fb];ub_=[s0_inv(v) for v in Bb_]
 rhs=(B0^u0)&0x1f;eq=[(Bb_[i]^ub_[i])&0x1f for i in range(24)]
 rows=[sum((1<<c) for c in range(24) if (eq[c]>>r)&1)|(((rhs>>r)&1)<<24) for r in range(5)];pvs=[]
 for r in range(5):
  pc=next(c for c in range(24) if (rows[r]>>c)&1);pvs.append(pc)
  for r2 in range(5):
   if r2!=r and ((rows[r2]>>pc)&1):rows[r2]^=rows[r]
 fcs=[c for c in range(24) if c not in pvs];xp=sum((1<<pc) for r,pc in enumerate(pvs) if (rows[r]>>24)&1);Bp,up=B0,u0
 for c in range(24):
  if (xp>>c)&1:Bp^=Bb_[c];up^=ub_[c]
 nB,nU=[],[]
 for fc in fcs:
  bv,uv=Bb_[fc],ub_[fc]
  for r,pc in enumerate(pvs):
   if (rows[r]>>fc)&1:bv^=Bb_[pc];uv^=ub_[pc]
  nB.append(bv);nU.append(uv)
 M16=(1<<65536)-1;L16=[((M16//((1<<(1<<(k+1)))-1))*(((1<<(1<<k))-1)<<(1<<k)))&M16 for k in range(16)];Bl=[];Ul=[]
 for b in range(32):
  mB=mU=0
  for k in range(16):
   if (nB[k]>>b)&1:mB^=L16[k]
   if (nU[k]>>b)&1:mU^=L16[k]
  Bl.append(mB);Ul.append(mU)
 ree=0;cB,cU=Bp,up
 for hi in range(1,9):
  Bb=[Bl[b]^(M16 if (cB>>b)&1 else 0) for b in range(32)];Ub=[Ul[b]^(M16 if (cU>>b)&1 else 0) for b in range(32)];Yb=[0]*30;br=0
  for b in range(5,30):
   t=Bb[b]^Ub[b];Yb[b]=t^br
   if b<29:br=((Bb[b]^M16)&Ub[b])|((t^M16)&br)
  c0,c1=r_sl(Yb[5:30],(Ub[24],Ub[26],Ub[28],Ub[31]),M16);d0=d1=0
  for b in range(32):d0|=c0[b]^Ub[b];d1|=c1[b]^Ub[b]
  if d0&d1:ree+=1
  if hi<8:bt=(hi&-hi).bit_length()-1;cB^=nB[16+bt];cU^=nU[16+bt]
 P0=[(Bp,up,((Bp&0xf77be9f9)<<42)|(pack_u4(up)<<32))];P1=[(0,0,0)]
 nBp=[((b&0xf77be9f9)<<42)|(pack_u4(u)<<32) for b,u in zip(nB,nU)]
 for k in range(13):b,u,pk=nB[k],nU[k],nBp[k];P0+=[(x^b,y^u,z^pk) for x,y,z in P0]
 for k in range(13,19):b,u,pk=nB[k],nU[k],nBp[k];P1+=[(x^b,y^u,z^pk) for x,y,z in P1]
 raw=[[] for _ in range(16384)];ap=[r.append for r in raw];M=M32
 for bh,uh,pkh in P1:
  for bl,ul,pkl in P0:
   Y=((bh^bl)-(uh^ul))&M;ap[(Y>>5)&0x3fff]((pkh^pkl)|((Y&0x3f000000)<<12)|Y)
 bm1=[0]*8192;bm2=[0]*4096;ut=[None]*16384;nst=0
 for bk,lst in enumerate(raw):
  if len(lst)>23:lst.sort();lst=lst[:23]
  nst+=len(lst);d=[]
  for ent in lst:
   pk=ent>>32;Yv=ent&M32;h1=(Yv>>5)&0x1fffff;bm1[h1>>8]|=1<<(h1&255);h2=((((Yv>>13)^((Yv>>18)&0xfff))&0xfff)<<8)|((Yv>>5)&0xff);bm2[h2>>8]|=1<<(h2&255);d.append(((pk>>4)&0x3f,pk&0xf))
  ut[bk]=d
 del raw
 return a3t,sc,qb,bm1,bm2,ut,nst,ree
def run_cv(b0,tb,st,cp):
 a3t,sc,qb,bm1,bm2,ut=tb;cv=compress39(IV,b0);c0,c1,_,c3,c4,c5,c6,c7=cv;M=M32;cmk=CMK;o2c=O2C
 Ce=(c3-S0(c0)-maj(c0,c1,cv[2]))&M;Cw=(Ce-c3-c7-S1(c4)-ch(c4,c5,c6)-K39[0])&M
 Ch=(-c6-K39[1])&M;C9=(G16-S1_W14-Cw)&M;CX=(G16-S1_W14-Cw-C_BASE-Ch)&M
 bms,slw=s1_8b(cv,Ce,C9,CX)
 if slw:
  if st[0]>=cp[0]:return (-1,0)
  st[0]+=1
 c01=c0&c1;c0a=c0^c1
 for k in range(8):
  bm=bms[k];pb=k<<8
  while bm:
   lb=bm&-bm;ln=lb.bit_length()-1;bm^=lb
   a0=(C9-PT[pb|ln])&M;e0=(a0+Ce)&M
   sa=(((a0>>2)|(a0<<30))^((a0>>13)|(a0<<19))^((a0>>22)|(a0<<10)))&M;ma=(a0&c0a)^c01
   se=(((e0>>6)|(e0<<26))^((e0>>11)|(e0<<21))^((e0>>25)|(e0<<7)))&M;ce=(e0&c4)^((~e0&M)&c5)
   Xv=(CX+sa+ma+se+ce-a0)&M;bx=(Xv-C_MAX)&M;bb=bx>>5;p8=bb&0xff;q13=bb>>8;dx=(Xv-C_MIN)&M;hm=0
   if (dx&0x1fff)>=C_SPAN:
    if st[1]>=cp[1]:return (-2,0)
    st[1]+=1;h18=(bx>>18)&0xfff;h=((bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff])>>p8)&cmk
    while h:l=h&-h;hm|=o2c[l];h^=l
   elif (dx&0x3ffff)>=C_SPAN:
    if st[2]>=cp[2]:return (-3,0)
    st[2]+=1;h18=(bx>>18)&0xfff;w0=bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff];w1=bm1[(q13+1)&0x1fff]&bm2[((q13+1)^h18)&0xfff];h=((w0|(w1<<256))>>p8)&cmk
    while h:l=h&-h;hm|=o2c[l];h^=l
   else:
    if st[3]>=cp[3]:return (-4,0)
    st[3]+=1;h=((bm1[q13&0x1fff]|(bm1[(q13+1)&0x1fff]<<256))>>p8)&cmk;m1=0
    while h:l=h&-h;m1|=o2c[l];h^=l
    while m1:
     if st[4]>=cp[4]:return (-5,0)
     st[4]+=1;l=m1&-m1;ci=l.bit_length()-1;m1^=l;h2=bm2_hash((Xv-COSETS[ci])&M)
     if (bm2[h2>>8]>>(h2&255))&1:hm|=1<<ci
   while hm:
    if st[5]>=cp[5]:return (-6,0)
    st[5]+=1;l=hm&-hm;ci=l.bit_length()-1;hm^=l;fb0,bs,nb=sc[ci];x=(Xv-fb0)&M;t6=(x>>24)&0x3f
    hs=[u4 for tg,u4 in ut[(x>>5)&0x3fff] if tg==t6]
    if not hs:continue
    if st[6]>=cp[6]:return (-7,0)
    st[6]+=1
    for u4 in hs:
     if st[7]>=cp[7]:return (-8,0)
     st[7]+=1
     for u in r_sc(x&0x3fffffff,u4):
      df=(((s0(u)-u)&M)-x)&M
      if df&0xbfffffff:continue
      if st[8]>=cp[8]:return (-9,0)
      st[8]+=1;fib=fb0|(0xc0000000 if (df>>30) else 0);ha0=(Ch-sa-ma-se-ce)&M;a1=(u-ha0)&M;e1=(cv[2]+a1-sa-ma)&M
      Cw2=(-S0(a1)-maj(a1,a0,c0)-c5-S1(e1)-ch(e1,e0,c4)-K39[2])&M;c2=(G17-S1_W15-u-Cw2)&M;sn=set();sc2=s2_cat(c2)
      for bi in range(nb):
       if st[sc2]>=cp[sc2]:return (-(10+sc2-9),0)
       st[sc2]+=1
       for hit,ub in ev_s2(qb[bs+bi],Cw2,c2):
        while hit:
         if st[14]>=cp[14]:return (-15,0)
         st[14]+=1;l2=hit&-hit;ln=l2.bit_length()-1;hit^=l2
         y=_yx(ub,ln);a2=(y-Cw2)&M;kp=(c2-((s0(y)-y)&M))&M
         if not f10_ok((kp-a2)&M):continue
         sz=(kp>>1)&1;gi=16 if sz else 15
         if st[gi]>=cp[gi]:return (-(gi+1),0)
         st[gi]+=1;si=k2i(kp);al=a3t[si]+a3t[si|1] if sz else a3t[si]
         for a3 in al:
          e7=(a3+E7_BASE)&M;e6=(a2+C_E6_BASE-maj(A5,A4,a3))&M
          if ((e6>>30)&1)!=((e7>>30)&1) or ((maj(A4,a3,a2)-ch(E8,e7,e6))&M)!=fib:continue
          if st[17]>=cp[17]:return (-18,0)
          st[17]+=1
          if (a2,a3) in sn:continue
          sn.add((a2,a3));e4=(a0+A4-S0(a3)-maj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M
          if not f8_ok((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M):continue
          tr=f11_tier((C_W11-e7)&M);gi=18 if tr==1 else 19
          if st[gi]>=cp[gi]:return (-(gi+1),0)
          st[gi]+=1;mx,my=rec_p(cv,a0,a1,a2,a3)
          return (tr,int(tr==0 or not ver_gp(cv,mx,my,tr)))
 return (0,0)
def sm64(x):x=(x+0x9e3779b97f4a7c15)&M64;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64;return x,(z^(z>>31))&M64
def main():
 req=json.loads(sys.stdin.read());a3_t2,sched,q11_blks,bm1,bm2,utab,n_st,rec_err=build_full_tables();tables=(a3_t2,sched,q11_blks,bm1,bm2,utab)
 static_bytes=sum(w*32 for _,w in SW);mem_ok=int(static_bytes==956160 and static_bytes+24000<=1048576);tbl_ok=int(all(x is not None for x in a3_t2) and len(q11_blks)==29 and n_st==376206 and rec_err==0)
 b0_1=list(struct.unpack(">16I",bytes.fromhex(PLANT_T1[0])));b0_2=list(struct.unpack(">16I",bytes.fromhex(PLANT_T2[0])))
 cv1=compress39(IV,b0_1);C_e0=(cv1[3]-S0(cv1[0])-maj(cv1[0],cv1[1],cv1[2]))&M32;C_w0=(C_e0-cv1[3]-cv1[7]-S1(cv1[4])-ch(cv1[4],cv1[5],cv1[6])-K39[0])&M32
 C_h0=(-cv1[6]-K39[1])&M32;C9s=(G16-S1_W14-C_w0)&M32;CX0=(G16-S1_W14-C_w0-C_BASE-C_h0)&M32;bms,_=s1_8b(cv1,C_e0,C9s,CX0);s1_ok=1
 for blk in range(8):
  for ln in range(256):
   a0=(C9s-PT[(blk<<8)|ln])&M32;e0=(a0+C_e0)&M32;X=(CX0+S0(a0)+maj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M32
   if ((bms[blk]>>ln)&1)!=int((X&0x1f)==0x14):s1_ok=0
 st1=[0]*20;rc1,vf1=run_cv(b0_1,tables,st1,CAPS);st2=[0]*20;rc2,vf2=run_cv(b0_2,tables,st2,CAPS);plant_ok=int(rc1==1 and vf1==0 and rc2==2 and vf2==0);cap_ab=0
 for ci in range(20):
  tc=list(CAPS);tc[ci]=0;st=[0]*20;hit_ab=0
  for bp in (b0_1,b0_2):
   rc,_=run_cv(bp,tables,st,tc)
   if rc==-(ci+1):hit_ab=1;break
  if not hit_ab:
   rng=0x5233395633543257^(10000*0x9e3779b97f4a7c15)
   for _ in range(128):
    b0=[]
    for _ in range(8):rng,r=sm64(rng);b0.append(r&M32);b0.append((r>>32)&M32)
    rc,_=run_cv(b0,tables,st,tc)
    if rc==-(ci+1):hit_ab=1;break
  cap_ab+=hit_ab
 stw=[0]*20;rng=0x5233395633543257^(10000*0x9e3779b97f4a7c15);wvf=0
 for _ in range(1024):
  b0=[]
  for _ in range(8):rng,r=sm64(rng);b0.append(r&M32);b0.append((r>>32)&M32)
  rc,vf=run_cv(b0,tables,stw,CAPS);wvf+=vf
 w10k_ok=int(tuple(stw)==W10K and wvf==0);out=[]
 for item in req["trials"]:
  tid=item["trial"];sb=bytes.fromhex(item["seed"]);raw=hashlib.shake_256(sb+b"r39-v3-nat").digest(128);w32=struct.unpack(">32I",raw);stn=[0]*20;g1=g2=nvf=0
  for k in range(2):
   rc,vf=run_cv(list(w32[16*k:16*(k+1)]),tables,stn,CAPS);nvf+=vf
   if rc==1:g1+=1
   elif rc==2:g2+=1
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"mem_ok":mem_ok,"tables_ex_524288_ok":tbl_ok,"s1_bs_ok":s1_ok,"plant_t1_t2_ok":plant_ok,"cap_aborts_20":cap_ab,"win10000_1024_20exact":w10k_ok,"nat_t1":g1,"nat_t2":g2,"nat_live_vfail":nvf}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
