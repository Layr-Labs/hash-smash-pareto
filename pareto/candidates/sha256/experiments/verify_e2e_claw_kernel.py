"""Organizer experiment: full <= 1 MiB Double-Claw v3+T2 engine reference, exhaustive 524,288 rec check, Window-10000 20/20 bit-exact replay, and live yield."""
import hashlib,json,struct,sys
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;M256=(1<<256)-1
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
COSET_OFF=(51,48,49,50,19,47,17,16,0,3,43,1,64,59,67,65)
COSET_NB=(4,4,3,2,2,2,2,2,1,1,1,1,1,1,1,1)
HI19_0,HI19_1=0x2f2bf,0x2f2b7
PROD_CAPS=(5300, 1173000, 404000, 13600, 36500, 1445000, 616000, 762000, 146000, 68000, 51000, 59000, 44900, 48900, 258000, 15800, 3350, 3550, 168, 176)
WIN10000_1024_C=(208, 48298, 16575, 523, 1396, 59340, 25029, 30940, 5884, 2649, 2033, 2259, 1728, 1910, 10247, 587, 127, 107, 1, 2)
STATIC_WORDS=(("BM1",8192),("BM2",4096),("a3_2f2_t2",256),("K4_Q_11",493),("CosetSched",16),("OUTBUF",8),("u_tab",16384))
PLANT_T1=("436e34d868c9e238ce4434c7fb11c4513cab272ad8279dd57742a4dba42b76e3e1223318cff61ada30047aadf086a59f25847dfbadff19a005543bd30ba9871c",)
PLANT_T2=("04534e33076af83a54dd6d6bf18000450cfff74769566e38bfab5b2516bcbfd2cd35868c7d141b96a417a7fba6a235394354799c5f94d8c227314efc0e02e06c",)
LBITS=(6,7,8,13,14,15,16,17)
LANE_FREE8=[sum((1<<l) for l in range(256) if (l>>k)&1) for k in range(8)]
NLANE_FREE8=[v^M256 for v in LANE_FREE8]
PROJA_TAB=[0x7ffc0e07|(blk<<3)|sum((1<<LBITS[k]) for k in range(8) if (ln>>k)&1) for blk in range(8) for ln in range(256)]
M_TE=sum(0x7f<<(11*s) for s in range(23))
import base64,zlib
_S=zlib.decompress(base64.b85decode('c-pm8Ylu}<6#mw_``o+F+<WIvSH~Ie9i3)!M5iQsN!pA#rHwj*6q;g1rc+AMG)ay2LMnRLgTX)yQYz<%R9YEDT0hGEXk|fJ5eZ53r-Fi_2SHKaUgvn{67{pQIs2^Vx7ONg?c<z-_i)}j@Nv$EkB=f48>9Y-QgL|VxW+i=VlyO&bK}<D*NhWs3ZBD%J}yn*UmhRj#-rC+{R1w_)&Y2DE|Hm&@%TR<j~oif!*MS_QKH152^mZz*M&~fGbpQ)%V8F}aW+>Qvg9wK`~vi18tJoe37T;lBGP$UDlWrZEW;A?5UC00qa7_oRg1F%{amZC6n$oU6&i32il$qNIg|`y05QtgNX-y+1Gtz`Bjy$`Zo(Q`4>5yvj9W>id2Gg=xPvQX5fS-bY&Fe#a*yL7Y%*>;>ris5tco3Y6g%-S?#7LbS|V=nZm_(@$nPWO3wX>t=du1V44cIP?4jo<?!yRulFDQAs^TsB9mTtN4{zXgTuphBVNA<U@IIc!Zk);JiS!&s`x2kiw!bF(0^i|n#!#H3Y&uWy9Y#-d-_Y_1zeRjc-PickV*kW$c%FA3=`4P?+Wx?w_!+<8a?-ycmaMEqMqa_wD9Ot_rvuh&CuMP@nq?w;RgtQcq$o4x8R9+<$VPlbc^NHo3~Mog*)(8+6wxX%rpZ2@(6_iAzhZ{mgIThco!W**Dc~#C`5AVhgV7K33>Cf7iTSMc3G78xhSAENE)wP2Nop$=%TC;E*=D%1T*4eYcSo5TRpgtoX$%!Mna-K@6zY_`knZ5@I#M$kqfFZj=>}pYdxn<YWV1PO&b(r-F#CNrzvr2^m}kaxg%mrsI}>qjU}tC3@>F-lvI}?~%W*EVNTi<o8bi*QO+@ZO(}W6oIC)71+jxTnw_;(6^$4eOGjG6LR!}gsfE8*eSq)Qpzowe)6uuAQiqx+S4^XlQx3H2zomYi^VZKi1EFEOmy6W;S@FeqGw_$Qkn&*B3A7Bg7#w|}^e=YYWB5q+0r*w_fNt)}mSeZ&guX095*4gka;6vV$is}F2oG#!WBHUS#94SftcH91>?aiD?<=IS<7IKq`)0|p0N?S^WP6=<M@J^OFaozlHOhUxzKFS&@to%?7`%>l<rlFhrbtX&jUbDRwFLFP_=q0u<=YLM{l-{88b(aq62o~sSY1jLCPv6uP=+z!ssH<^Ae?-3?mo|M)M_J1;or5dc?-6a+d3aTav{UcWVcmi0Iw~DHhL3Sv*P}~smu0#Ehczn$`h!$;kM5`cOY|S4|0eCA|KIQBnoj'))
_G=[(_S[i]>>2,(_S[i]>>1)&1,_S[i]&1,30+i-(_S[332+2*i]|(_S[333+2*i]<<8)),30+i-(_S[996+2*i]|(_S[997+2*i]<<8))) for i in range(332)]
_O=[((_S[1660+2*i]|(_S[1661+2*i]<<8))>>1,_S[1660+2*i]&1) for i in range(64)]
def rec_slp(Y,u4,o):
 n=[0]+list(Y)+list(u4)+[0]*332;k=30
 for op,ia,ib,a,b in _G:
  va=n[a]^o if ia else n[a];vb=n[b]^o if ib else n[b]
  n[k]=(va^vb) if op==0 else ((va&vb) if op==1 else (va|vb));k+=1
 return tuple(n[i]^o if iv else n[i] for i,iv in _O[:32]),tuple(n[i]^o if iv else n[i] for i,iv in _O[32:])

def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
S1_W14,S1_W15=s1(W14P),s1(W15P)
C_BASE=(E9-2*A5+S0(A4)-S1(E8)-K39[9])&M32;E7_BASE=(A7-S0(A6)-maj(A6,A5,A4))&M32
C_E6_BASE=(A6-S0(A5))&M32;C_W11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K39[11])&M32
def compress39(cv,m):
 w=list(m)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32
 a,b,c,d,e,f,g,h=cv
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+w[r])&M32;t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv+v)&M32 for iv,v in zip(cv,(a,b,c,d,e,f,g,h))]
def build_s0_inv():
 cols=[s0(1<<j) for j in range(32)]
 aug=[sum((1<<j) for j in range(32) if (cols[j]>>i)&1)|(1<<(32+i)) for i in range(32)]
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
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def pack_u4(u):return ((u>>24)&1)|(((u>>26)&1)<<1)|(((u>>28)&1)<<2)|(((u>>31)&1)<<3)
def rec_u4_scalar(Y,u4):
 c0,c1=rec_slp([(Y>>(5+i))&1 for i in range(25)],[(u4>>j)&1 for j in range(4)],1)
 return sum(b<<i for i,b in enumerate(c0)),sum(b<<i for i,b in enumerate(c1))
def kap_to_t2_idx(kap):
 b1=(kap>>1)&1
 return (((kap>>30)&3)<<6)|(((kap>>14)&1)<<5)|(b1<<4)|(((kap>>9)&1)<<3)|(((kap>>7)&1)<<2)|(((kap>>3)&1)<<1)|(((kap>>2)&1)&(b1^1))
def bm1_hash(y):return (y>>5)&0x1fffff
def bm2_hash(y):return ((((y>>13)^((y>>18)&0xfff))&0xfff)<<8)|((y>>5)&0xff)
def f8_ok(w):return ((s0((w+0x40000000)&M32)-s0(w))&M32)==T8
def f9_ok(w):return ((s0((w+0xf7801000)&M32)-s0(w))&M32)==T9
def f10_ok(w):return ((s0((w+0xc0000000)&M32)-s0(w))&M32)==T10
def f11_tier(w):
 d=(s0((w+0x0601dcd4)&M32)-s0(w))&M32
 return 1 if d in T11_T1 else (2 if d in T11_T2 else 0)
def reconstruct_pair(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]+[0]*4;E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in range(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-maj(A[3+t],A[2+t],A[1+t]))&M32
 mx=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K39[t])&M32 for t in range(12)]+[W12P,W13P,W14P,W15P]
 return mx,[(mx[i]+DELTA[i])&M32 for i in range(16)]
def verify_good_pair_full(cv,mx,my,exp_tier):
 if any(((my[i]-mx[i])&M32)!=DELTA[i] for i in range(16)):return False
 wx,wy=list(mx)+[0]*8,list(my)+[0]*8
 for i in range(16,24):
  wx[i]=(s1(wx[i-2])+wx[i-7]+s0(wx[i-15])+wx[i-16])&M32;wy[i]=(s1(wy[i-2])+wy[i-7]+s0(wy[i-15])+wy[i-16])&M32
 if wx[16]!=G16 or wx[17]!=G17 or ((wy[16]-wx[16])&M32)!=0xf7801000 or ((wy[17]-wx[17])&M32)!=0xc0000000 or any(wx[r]!=wy[r] for r in range(18,24)):return False
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in range(19):
  t1=(h+S1(e)+ch(e,f,g)+K39[r]+wx[r])&M32;t2=(S0(a)+maj(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32;A.append(a);E.append(e)
  t1p=(hp+S1(ep)+ch(ep,fp,gp)+K39[r]+wy[r])&M32;t2p=(S0(ap)+maj(ap,bp,cp))&M32
  hp,gp,fp,ep,dp,cp,bp,ap=gp,fp,ep,(dp+t1p)&M32,cp,bp,ap,(t1p+t2p)&M32
  if (r==17 and ap!=a) or (r==18 and (ep!=e or ((ap-a)&M32)!=0xc0000000)):return False
 return A[4:8]==[A4,A5,A6,A7] and E[8:12]==[E8,E9,E10,E11] and f8_ok(mx[8]) and f9_ok(mx[9]) and f10_ok(mx[10]) and f11_tier(mx[11])==exp_tier
def bc(bit):return M256 if (bit&1) else 0
def compute_s1_cv_8blks(cv,ce0,c9,cx0):
 c0x1,c0a1,c4x5=cv[0]^cv[1],cv[0]&cv[1],cv[4]^cv[5]
 p9_11=((c9>>9)&(c9>>10)&(c9>>11))&1;a9b=(((c9>>9)&0xf)+8)&0xf;a9e=int(a9b==15);S9=a9b+((ce0>>9)&0xf)
 p18=((c9>>18)&(c9>>19)&(c9>>20)&(c9>>21))&1;Sh=((c9>>18)&0xfff)+((ce0>>18)&0xfff);lo7=Sh&0x7f;pg=int(lo7>=126);hi5=(Sh>>7)&0x1f
 is_slow=int(p9_11 or a9e or p18 or pg);masks=[]
 for blk in range(8):
  a0f=(c9&0x3f)+((~(7|(blk<<3)))&0x3f)+1;a0l=a0f&0x3f;cin=bc(a0f>>6);e0f=a0l+(ce0&0x3f);e0l=e0f&0x3f;ce=bc(e0f>>6)
  a0=[bc(a0l>>b) for b in range(6)]+[0]*24;e0=[bc(e0l>>b) for b in range(6)]+[0]*24
  for b in range(6,9):
   nb=NLANE_FREE8[b-6]
   a0[b],cin=((nb^cin)^M256,nb|cin) if (c9>>b)&1 else (nb^cin,nb&cin)
   e0[b],ce=((a0[b]^ce)^M256,a0[b]|ce) if (ce0>>b)&1 else (a0[b]^ce,a0[b]&ce)
  cin9,ce9=cin,ce;cin13=(bc(c9>>12)|cin9) if p9_11 else bc(c9>>12)
  if not a9e:
   x9=cin9^ce9;g9=cin9&ce9;s0b=bc(S9);e0[9]=s0b^x9;k1=s0b&x9;s1b=bc(S9>>1);t1=s1b^g9;e0[10]=t1^k1;k2=(s1b&g9)|(t1&k1)
   s2b=bc(S9>>2);e0[11]=s2b^k2;k3=s2b&k2;s3b=bc(S9>>3);e0[12]=s3b^k3;k4=s3b&k3;ce13=bc(S9>>4)|k4
  else:
   na9=cin9^M256;cet=ce9
   for b in range(9,13):ceb=bc(ce0>>b);te=na9^ceb;e0[b]=te^cet;cet=(na9&ceb)|(te&cet)
   ce13=cet
  cin,ce=cin13,ce13
  for b in range(13,18):
   nb=NLANE_FREE8[b-10]
   a0[b],cin=((nb^cin)^M256,nb|cin) if (c9>>b)&1 else (nb^cin,nb&cin)
   if (ce0>>b)&1:
    if b<=15:e0[b]=(a0[b]^ce)^M256
    ce=a0[b]|ce
   else:
    if b<=15:e0[b]=a0[b]^ce
    ce=a0[b]&ce
  cin18,ce18=cin,ce
  if not p18:
   for b in range(22,27):a0[b]=bc(c9>>b)
  else:
   ck=cin18
   for b in range(22,27):cb=bc(c9>>b);a0[b]=cb^ck;ck=cb&ck
  if not pg:
   for j in range(5):e0[25+j]=bc(hi5>>j)
  else:
   ek=(cin18|ce18) if (lo7&1) else (cin18&ce18)
   for j in range(5):hb=bc(hi5>>j);e0[25+j]=hb^ek;ek=hb&ek
  s0a=([bc(((a0l>>2)^(c9>>22))>>b)^a0[b+13] for b in range(4)]+[a0[6]^a0[17]^a0[26]]) if not p18 else [a0[b+2]^a0[b+13]^a0[b+22] for b in range(5)]
  s1e=[e0[b+6]^e0[b+11]^e0[b+25] for b in range(5)]
  Ks=(cx0+(c0a1^(a0l&c0x1))+(cv[5]^(e0l&c4x5))-a0l)&M32
  ls=[s0a[0]^s1e[0]^bc(Ks),0,0,0,0];lc=[0,s0a[0]|s1e[0],0,0,0]
  for b in range(1,4):kb=bc(Ks>>b);t=s0a[b]^s1e[b];ls[b]=t^kb;lc[b+1]=(s0a[b]&s1e[b])|(t&kb)
  ls[4]=s0a[4]^s1e[4]^bc(Ks>>4);x1=ls[1]^lc[1];x2=ls[2]^lc[2]^ls[1];x3=ls[3]^lc[3]^(ls[2]&lc[2]);x4=ls[4]^lc[4]^(ls[3]|lc[3])
  masks.append((ls[0]^M256)&(x1^M256)&x2&(x3^M256)&x4)
 return masks,is_slow
def classify_s2_cat(c2):
 r0=((c2>>11)-HI19_0)&0x7ffff;lo3=r0&7
 if lo3==0 or ((r0&8)!=0 and (r0&0x70)==0x70):return 13
 return (9 if (r0&1) else 10) if (r0&8)==0 else (11 if (r0&1) else 12)
def eval_stage2_fused4_t2(blk,Cw2,c2):
 a2b,nkf,val=blk;nk1,nk2,nk3,nk7,nk9=nkf;nk5=(nk2^nk3)^M256;nk4=(nk5&nk1)^M256;nk10=(nk9^M256)&((nk7&nk5)^M256)
 cw0=bc(Cw2);u_lo=[a2b[0]^cw0]+[0]*10;ct=a2b[0]&cw0
 for b in range(1,11):cwb=bc(Cw2>>b);t=a2b[b]^cwb;u_lo[b]=t^ct;ct=(a2b[b]&cwb)|(t&ct)
 s0v=(c2&1)+1;r_lo=[bc(s0v)]+[0]*10;csb=bc(s0v>>1);nkm={1:nk1,2:nk2,3:nk3,4:nk4,5:nk5,7:nk7,9:nk9,10:nk10}
 for b in range(1,11):
  cb=bc(c2>>b)
  if b==6:r_lo[6]=(cb^M256)^csb;csb=cb|csb
  elif b==8:r_lo[8]=cb^csb;csb=cb&csb
  else:nkb=nkm[b];t=cb^nkb;r_lo[b]=t^csb;csb=(cb&nkb)|(t&csb)
 z_lo=[u_lo[0]^r_lo[0]]+[0]*10;c11=u_lo[0]&r_lo[0]
 for b in range(1,11):t=r_lo[b]^u_lo[b];z_lo[b]=t^c11;c11=(r_lo[b]&u_lo[b])|(t&c11)
 u18=u_lo[3]^u_lo[7]^z_lo[0];u19=u_lo[4]^u_lo[8]^z_lo[1];u20=u_lo[5]^u_lo[9]^z_lo[2];u21=u_lo[10]^u_lo[6]^z_lo[3]
 t74=u_lo[7]^z_lo[4];t85=u_lo[8]^z_lo[5];t96=u_lo[9]^z_lo[6];pu25=u_lo[10]^z_lo[7];np25=pu25^M256
 pu15=t74^u_lo[5]^z_lo[8];pu16=t85^u_lo[6]^z_lo[9];pu17=t96^u_lo[7]^z_lo[10]
 pu22=u_lo[1]^u18;pu23=u19^u_lo[2];pu24=u20^u_lo[3];pc18=u18^u21^u_lo[4]^pu25
 pz14=u_lo[0]^u21;nu18=u18^M256;nu3=u_lo[3]^M256;ps22=u_lo[8]^pu25;np22=ps22^M256
 ncsb=csb^M256;c2h=(c2>>11)&0x7ffff
 rm1=[((c2h-HI19_0-1)&0x7ffff),((c2h-HI19_1-1)&0x7ffff)];r0=[(x+1)&0x7ffff for x in rm1];dl=[r0[i]^rm1[i] for i in range(2)]
 R=[[0]*11+[bc(r0[i]>>j)^(bc(dl[i]>>j)&ncsb) for j in range(19)] for i in range(2)];out=[]
 for hi in range(2):
  Rh=R[hi];g18,p18=Rh[18]&u18,Rh[18]^u18;g19,p19=Rh[19]&u19,Rh[19]^u19;g20,p20=Rh[20]&u20,Rh[20]^u20;g21,p21=Rh[21]&u21,Rh[21]^u21
  c18_0=pc18^Rh[18];c19_0=g18|(c18_0&p18);z19_0=c19_0^p19;c20_0=g19|(c19_0&p19);z20_0=c20_0^p20
  c21_0=g20|(c20_0&p20);z21_0=c21_0^p21;c22_0=g21|(c21_0&p21);P20=p18&p19;P21=P20&p20;P22=P21&p21
  z19s=(z19_0,z19_0^p18);z20s=(z20_0,z20_0^P20);z21s=(z21_0,z21_0^P21);c22s=(c22_0,c22_0^P22);c18s=(c18_0,c18_0^M256)
  u15_0=pu15^z19_0;u16_0=pu16^z20_0;u17_0=pu17^z21_0;c14_0=Rh[14]^(pz14^u17_0)
  for u14 in (0,1):
   c14=((c14_0^P21)^M256) if u14 else c14_0;c15=(Rh[14]|c14) if u14 else (Rh[14]&c14)
   u15=u15_0^p18 if u14 else u15_0;u16=u16_0^P20 if u14 else u16_0;u17=u17_0^P21 if u14 else u17_0
   p15=Rh[15]^u15;z15=c15^p15;c16=(Rh[15]&u15)|(c15&p15);p16=Rh[16]^u16;z16=c16^p16;c17=(Rh[16]&u16)|(c16&p16)
   p17=Rh[17]^u17;z17=c17^p17;c18_t=(Rh[17]&u17)|(c17&p17)
   u22=pu22^z15;u23=pu23^z16;u24=pu24^z17;u11=u22^t74;u12=u23^t85;u13=u24^t96
   u26=u22^u_lo[5]^z19s[u14];u27=u23^u_lo[6]^z20s[u14];u28=u24^u_lo[7]^z21s[u14]
   p11=Rh[11]^u11;z11=c11^p11;c12=(Rh[11]&u11)|(c11&p11);p12=Rh[12]^u12;z12=c12^p12;c13=(Rh[12]&u12)|(c12&p12)
   p13=Rh[13]^u13;z13=c13^p13;c14_t=(Rh[13]&u13)|(c13&p13)
   u29=(nu18 if u14 else u18)^z11;u30=u15^u19^z12;u31=u16^u20^z13
   ub=u_lo+[u11,u12,u13,M256 if u14 else 0,u15,u16,u17,u18,u19,u20,u21,u22,u23,u24,np25 if u14 else pu25,u26,u27,u28,u29,u30,u31]
   bad=(c18_t^c18s[u14])|(c14_t^c14);cc=c22s[u14]
   for b in range(22,29):
    pb=Rh[b]^ub[b];zb=cc^pb;cc=(Rh[b]&ub[b])|(cc&pb)
    s0b=(u29^(np22 if u14 else ps22)) if b==22 else (((nu3 if u14 else u_lo[3])^u31) if b==28 else (ub[(b+7)&31]^ub[(b+18)&31]^ub[b+3]))
    bad|=zb^s0b
   bad|=(cc^Rh[29]^u29)^u_lo[4]^u15;out.append(((bad^M256)&val,ub))
 return out
def build_full_tables():
 w11_free=[b for b in range(32) if (0xe044c2ab>>b)&1]
 raw_a3=[[] for _ in range(256)];span_kap=[0]*256;span_tier=[0]*256
 for i in range(8192):
  w11=0x16a83440
  for k in range(13):
   if (i>>k)&1:w11|=(1<<w11_free[k])
  tr=f11_tier(w11)
  if not tr:continue
  e7=(C_W11-w11)&M32
  if (e7&R2_MASK)!=R2_VAL:continue
  a3=(e7-E7_BASE)&M32;c6=(C_E6_BASE-maj(A5,A4,a3))&M32
  kap=(E10-A6-c6-S1(E9)-ch(E9,E8,e7)-K39[10])&M32;hi=(kap>>11)&0x7ffff
  if hi!=HI19_0 and hi!=HI19_1:continue
  si=kap_to_t2_idx(kap);span_kap[si]=kap;span_tier[si]=tr;raw_a3[si].append((e7,a3))
 a3_t2=[None]*256;active_si=[]
 for si,v in enumerate(raw_a3):
  if not v:continue
  sv=[a3 for _,a3 in sorted(v)];active_si.append((si,sv))
  if len(sv)==8:a3_t2[si]=sv
  else:a3_t2[si]=sv[:8];a3_t2[si|1]=sv[8:]
 trans=[[0]*16 for _ in range(64)]
 for cfg in range(64):
  ba4,ba3,bc6,be8,be7,bf=(cfg>>5)&1,(cfg>>4)&1,(cfg>>3)&1,(cfg>>2)&1,(cfg>>1)&1,cfg&1;m0=ba4&ba3;m1=ba4|ba3
  for nxt in range(1,16):
   cur=0
   for ce in (0,1):
    for br in (0,1):
     for v in (0,1):
      s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
      if (d&1)==bf and ((nxt>>(((s6>>1)<<1)|(1 if d<0 else 0)))&1):cur|=1<<((ce<<1)|br);break
   trans[cfg][nxt]=cur
 a3_meta=[]
 for si,sv in active_si:
  k11=span_kap[si]&0x7ff;wm=2 if span_tier[si]==1 else 1
  for a3 in sv:
   e7=(a3+E7_BASE)&M32;c6=(C_E6_BASE-maj(A5,A4,a3))&M32
   a3_meta.append((k11,wm,a3,e7,(e7>>30)&1,c6))
 sched=[];q11_blks=[]
 for ci in range(16):
  fib0=COSETS[ci];wmap={}
  for k11,wm,a3,e7,e7b30,c6 in a3_meta:
   cfgs=[(((A4>>b)&1)<<5)|(((a3>>b)&1)<<4)|(((c6>>b)&1)<<3)|(((E8>>b)&1)<<2)|(((e7>>b)&1)<<1)|((fib0>>b)&1) for b in range(30)]
   for fi in (0,1):
    fib=fib0|(0xc0000000 if fi else 0);dp30=[1,1,1,1]
    for b in (31,30):
     ba4,ba3,bc6,be8,be7,bf=(A4>>b)&1,(a3>>b)&1,(c6>>b)&1,(E8>>b)&1,(e7>>b)&1,(fib>>b)&1;m0=ba4&ba3;m1=ba4|ba3;nd=[0,0,0,0]
     for ce in (0,1):
      for br in (0,1):
       t=0
       for v in (0,1):
        s6=v+bc6+ce
        if b==30 and (s6&1)!=e7b30:continue
        d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
        if (d&1)==bf:t+=dp30[((s6>>1)<<1)|(1 if d<0 else 0)]
       nd[(ce<<1)|br]=t
     dp30=nd
    r0=sum((1<<s) for s in range(4) if dp30[s])
    if not r0:continue
    rk=r0
    for b in range(29,-1,-1):
     rk=trans[cfgs[b]][rk]
     if not rk:break
    if not (rk&1):continue
    dp=dp30
    for b in range(29,10,-1):
     cfg=cfgs[b];ba4,ba3,bc6,be8,be7,bf=(cfg>>5)&1,(cfg>>4)&1,(cfg>>3)&1,(cfg>>2)&1,(cfg>>1)&1,cfg&1;m0=ba4&ba3;m1=ba4|ba3;nd=[0,0,0,0]
     for ce in (0,1):
      for br in (0,1):
       t=0
       for v in (0,1):
        s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
        if (d&1)==bf:t+=dp[((s6>>1)<<1)|(1 if d<0 else 0)]
       nd[(ce<<1)|br]=t
     dp=nd
    fwd={(0,0,0):1}
    for b in range(11):
     cfg=cfgs[b];ba4,ba3,bc6,be8,be7,bf=(cfg>>5)&1,(cfg>>4)&1,(cfg>>3)&1,(cfg>>2)&1,(cfg>>1)&1,cfg&1;m0=ba4&ba3;m1=ba4|ba3;nf={}
     for (a2,ce,br),cvv in fwd.items():
      for v in (0,1):
       s6=v+bc6+ce;d=(m1 if v else m0)-(be7 if be8 else (s6&1))-br
       if (d&1)==bf:st2=(a2|(v<<b),s6>>1,1 if d<0 else 0);nf[st2]=nf.get(st2,0)+cvv
     fwd=nf
    for (a2,ce,br),cvv in fwd.items():
     rem=dp[(ce<<1)|br]
     if rem:pk=(k11<<11)|a2;wmap[pk]=wmap.get(pk,0)+cvv*rem*wm
  sp=[pk for pk,_ in sorted(wmap.items(),key=lambda kv:(-kv[1],kv[0]))]
  nb=min(COSET_NB[ci],(len(sp)+255)//256);sched.append((fib0,len(q11_blks),nb))
  for bi in range(nb):
   chunk=sp[bi*256:(bi+1)*256];a2b=[0]*11;nkf=[0]*5;val=0
   for ln,pk in enumerate(chunk):
    bit=1<<ln;val|=bit;a2=pk&0x7ff;nk=(~(pk>>11))&0x7ff
    for b in range(11):
     if (a2>>b)&1:a2b[b]|=bit
    for k,bp in enumerate((1,2,3,7,9)):
     if (nk>>bp)&1:nkf[k]|=bit
   q11_blks.append((a2b,nkf,val))
 B0=projB_21a_8b(0);u0=s0_inv(B0);fb=[b for b in range(32) if (0xf77be9f9>>b)&1]
 B_bas=[projB_21a_8b(1<<b)^B0 for b in fb];u_bas=[s0_inv(v) for v in B_bas]
 rhs=(B0^u0)&0x1f;eq=[(B_bas[i]^u_bas[i])&0x1f for i in range(24)]
 rows=[sum((1<<c) for c in range(24) if (eq[c]>>r)&1)|(((rhs>>r)&1)<<24) for r in range(5)]
 pivs=[]
 for r in range(5):
  pc=next(c for c in range(24) if (rows[r]>>c)&1);pivs.append(pc)
  for r2 in range(5):
   if r2!=r and ((rows[r2]>>pc)&1):rows[r2]^=rows[r]
 fcols=[c for c in range(24) if c not in pivs];xp=sum((1<<pc) for r,pc in enumerate(pivs) if (rows[r]>>24)&1)
 Bp,up=B0,u0
 for c in range(24):
  if (xp>>c)&1:Bp^=B_bas[c];up^=u_bas[c]
 nB,nU=[],[]
 for fc in fcols:
  bv,uv=B_bas[fc],u_bas[fc]
  for r,pc in enumerate(pivs):
   if (rows[r]>>fc)&1:bv^=B_bas[pc];uv^=u_bas[pc]
  nB.append(bv);nU.append(uv)
 B_lo,U_lo=[],[]
 for b in range(32):
  mB=mU=0
  for k in range(8):
   if (nB[k]>>b)&1:mB^=LANE_FREE8[k]
   if (nU[k]>>b)&1:mU^=LANE_FREE8[k]
  B_lo.append(mB);U_lo.append(mU)
 rec_ex_err=0;curB,curU=Bp,up
 for hi in range(1,2049):
  Bb=[B_lo[b]^(M256 if (curB>>b)&1 else 0) for b in range(32)]
  Ub=[U_lo[b]^(M256 if (curU>>b)&1 else 0) for b in range(32)]
  Yb=[0]*30;br=0
  for b in range(5,30):
   t=Bb[b]^Ub[b];Yb[b]=t^br
   if b<29:br=((Bb[b]^M256)&Ub[b])|((t^M256)&br)
  c0,c1=rec_slp(Yb[5:30],(Ub[24],Ub[26],Ub[28],Ub[31]),M256)
  d0=d1=0
  for b in range(32):d0|=c0[b]^Ub[b];d1|=c1[b]^Ub[b]
  if d0&d1:rec_ex_err+=1
  if hi<2048:bit=(hi&-hi).bit_length()-1;curB^=nB[8+bit];curU^=nU[8+bit]
 raw=[[] for _ in range(16384)];curB,curU=Bp,up
 for g in range(1,1<<19):
  Y=(curB-curU)&M32;raw[(Y>>5)&0x3fff].append(((curB&0xf77be9f9)<<10)|(((Y>>24)&0x3f)<<4)|pack_u4(curU))
  bit=(g&-g).bit_length()-1;curB^=nB[bit];curU^=nU[bit]
 Y=(curB-curU)&M32;raw[(Y>>5)&0x3fff].append(((curB&0xf77be9f9)<<10)|(((Y>>24)&0x3f)<<4)|pack_u4(curU))
 bm1=[0]*8192;bm2=[0]*4096;utab=[None]*16384;n_st=0
 for bk,lst in enumerate(raw):
  if len(lst)>23:lst.sort();lst=lst[:23]
  n_st+=len(lst);d=[]
  for pk in lst:
   B=projB_21a_8b(pk>>10);Yv=(B-s0_inv(B))&M32
   h1=bm1_hash(Yv);bm1[h1>>8]|=1<<(h1&255);h2=bm2_hash(Yv);bm2[h2>>8]|=1<<(h2&255)
   d.append(((pk>>4)&0x3f,pk&0xf))
  utab[bk]=d
 del raw
 return a3_t2,sched,q11_blks,bm1,bm2,utab,n_st,rec_ex_err
def run_one_cv(b0,tables,st,caps):
 a3_t2,sched,q11_blks,bm1,bm2,utab=tables
 cv=compress39(IV,b0)
 C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
 C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32
 C_h0=(-cv[6]-K39[1])&M32;C9_star=(G16-S1_W14-C_w0)&M32;C_X0=(G16-S1_W14-C_w0-C_BASE-C_h0)&M32
 bmasks,is_slow=compute_s1_cv_8blks(cv,C_e0,C9_star,C_X0)
 if is_slow:
  if st[0]>=caps[0]:return (-1,0)
  st[0]+=1
 for blk in range(8):
  bm=bmasks[blk]
  while bm:
   lsb=bm&-bm;lane=lsb.bit_length()-1;bm^=lsb
   a0_s=(C9_star-PROJA_TAB[(blk<<8)|lane])&M32;e0_s=(a0_s+C_e0)&M32
   s0a_s=S0(a0_s);maja_s=maj(a0_s,cv[0],cv[1]);s1e_s=S1(e0_s);che_s=ch(e0_s,cv[4],cv[5])
   X_val=(C_X0+s0a_s+maja_s+s1e_s+che_s-a0_s)&M32
   bx=(X_val-C_MAX)&M32;bb=bx>>5;pos8=bb&0xff;q13=bb>>8;dxm=(X_val-C_MIN)&M32;hm_c=0
   if (dxm&0x1fff)>=C_SPAN:
    if st[1]>=caps[1]:return (-2,0)
    st[1]+=1;h18=(bx>>18)&0xfff;wb0=bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff]
    for ci in range(16):
     if (wb0>>(pos8+COSET_OFF[ci]))&1:hm_c|=1<<ci
   elif (dxm&0x3ffff)>=C_SPAN:
    if st[2]>=caps[2]:return (-3,0)
    st[2]+=1;h18=(bx>>18)&0xfff;wb0=bm1[q13&0x1fff]&bm2[(q13^h18)&0xfff];wb1=bm1[(q13+1)&0x1fff]&bm2[((q13+1)^h18)&0xfff];w512=wb0|(wb1<<256)
    for ci in range(16):
     if (w512>>(pos8+COSET_OFF[ci]))&1:hm_c|=1<<ci
   else:
    if st[3]>=caps[3]:return (-4,0)
    st[3]+=1;w512=bm1[q13&0x1fff]|(bm1[(q13+1)&0x1fff]<<256);m1=0
    for ci in range(16):
     if (w512>>(pos8+COSET_OFF[ci]))&1:m1|=1<<ci
    while m1:
     if st[4]>=caps[4]:return (-5,0)
     st[4]+=1;lb=m1&-m1;ci=lb.bit_length()-1;m1^=lb;h2=bm2_hash((X_val-COSETS[ci])&M32)
     if (bm2[h2>>8]>>(h2&255))&1:hm_c|=1<<ci
   while hm_c:
    if st[5]>=caps[5]:return (-6,0)
    st[5]+=1;lb=hm_c&-hm_c;ci=lb.bit_length()-1;hm_c^=lb;fib0,blk_st,nb=sched[ci];x=(X_val-fib0)&M32;t6=(x>>24)&0x3f
    hits_s=[u4 for tg,u4 in utab[(x>>5)&0x3fff] if tg==t6]
    if not hits_s:continue
    if st[6]>=caps[6]:return (-7,0)
    st[6]+=1
    for u4 in hits_s:
     if st[7]>=caps[7]:return (-8,0)
     st[7]+=1
     for u in rec_u4_scalar(x&0x3fffffff,u4):
      diff=(((s0(u)-u)&M32)-x)&M32
      if (diff&0xbfffffff)!=0:continue
      if st[8]>=caps[8]:return (-9,0)
      st[8]+=1;fib=fib0|(0xc0000000 if (diff>>30) else 0)
      h_a0=(C_h0-s0a_s-maja_s-s1e_s-che_s)&M32;a1=(u-h_a0)&M32;e1=(cv[2]+a1-s0a_s-maja_s)&M32
      C_w2=(-S0(a1)-maj(a1,a0_s,cv[0])-cv[5]-S1(e1)-ch(e1,e0_s,cv[4])-K39[2])&M32
      const2=(G17-S1_W15-u-C_w2)&M32;seen=set();s2c=classify_s2_cat(const2)
      for bi in range(nb):
       if st[s2c]>=caps[s2c]:return (-(10+s2c-9),0)
       st[s2c]+=1
       for hit,ub in eval_stage2_fused4_t2(q11_blks[blk_st+bi],C_w2,const2):
        while hit:
         if st[14]>=caps[14]:return (-15,0)
         st[14]+=1;lb2=hit&-hit;ln=lb2.bit_length()-1;hit^=lb2
         y=sum((((ub[b]>>ln)&1)<<b) for b in range(32));a2=(y-C_w2)&M32;kap=(const2-((s0(y)-y)&M32))&M32
         if not f10_ok((kap-a2)&M32):continue
         sz16=(kap>>1)&1
         if sz16:
          if st[16]>=caps[16]:return (-17,0)
          st[16]+=1
         else:
          if st[15]>=caps[15]:return (-16,0)
          st[15]+=1
         sidx=kap_to_t2_idx(kap);a3_list=a3_t2[sidx]+a3_t2[sidx|1] if sz16 else a3_t2[sidx]
         for a3 in a3_list:
          e7=(a3+E7_BASE)&M32;e6=(a2+C_E6_BASE-maj(A5,A4,a3))&M32
          if ((e6>>30)&1)!=((e7>>30)&1) or ((maj(A4,a3,a2)-ch(E8,e7,e6))&M32)!=fib:continue
          if st[17]>=caps[17]:return (-18,0)
          st[17]+=1
          if (a2,a3) in seen:continue
          seen.add((a2,a3))
          e4=(a0_s+A4-S0(a3)-maj(a3,a2,a1))&M32;e5=(a1+A5-S0(A4)-maj(A4,a3,a2))&M32
          if not f8_ok((E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K39[8])&M32):continue
          tr=f11_tier((C_W11-e7)&M32);gi=18 if tr==1 else 19
          if st[gi]>=caps[gi]:return (-(19+gi-18),0)
          st[gi]+=1;mx,my=reconstruct_pair(cv,a0_s,a1,a2,a3)
          return (tr,int(tr==0 or not verify_good_pair_full(cv,mx,my,tr)))
 return (0,0)
def splitmix64(x):
 x=(x+0x9e3779b97f4a7c15)&M64;z=((x^(x>>30))*0xbf58476d1ce4e5b9)&M64
 z=((z^(z>>27))*0x94d049bb133111eb)&M64;return x,(z^(z>>31))&M64
def main():
 req=json.loads(sys.stdin.read())
 a3_t2,sched,q11_blks,bm1,bm2,utab,n_st,rec_err=build_full_tables()
 tables=(a3_t2,sched,q11_blks,bm1,bm2,utab)
 static_bytes=sum(w*32 for _,w in STATIC_WORDS)
 mem_ok=int(static_bytes==942240 and static_bytes+24000<=1048576)
 tbl_ok=int(all(x is not None for x in a3_t2) and len(q11_blks)==29 and n_st==376206 and rec_err==0)
 b0_1=list(struct.unpack(">16I",bytes.fromhex(PLANT_T1[0])));b0_2=list(struct.unpack(">16I",bytes.fromhex(PLANT_T2[0])))
 cv1=compress39(IV,b0_1);C_e0=(cv1[3]-S0(cv1[0])-maj(cv1[0],cv1[1],cv1[2]))&M32
 C_w0=(C_e0-cv1[3]-cv1[7]-S1(cv1[4])-ch(cv1[4],cv1[5],cv1[6])-K39[0])&M32
 C_h0=(-cv1[6]-K39[1])&M32;C9s=(G16-S1_W14-C_w0)&M32;CX0=(G16-S1_W14-C_w0-C_BASE-C_h0)&M32
 bms,_=compute_s1_cv_8blks(cv1,C_e0,C9s,CX0);s1_ok=1
 for blk in range(8):
  for ln in range(256):
   a0=(C9s-PROJA_TAB[(blk<<8)|ln])&M32;e0=(a0+C_e0)&M32
   X=(CX0+S0(a0)+maj(a0,cv1[0],cv1[1])+S1(e0)+ch(e0,cv1[4],cv1[5])-a0)&M32
   if ((bms[blk]>>ln)&1)!=int((X&0x1f)==0x14):s1_ok=0
 st1=[0]*20;rc1,vf1=run_one_cv(b0_1,tables,st1,PROD_CAPS);st2=[0]*20;rc2,vf2=run_one_cv(b0_2,tables,st2,PROD_CAPS)
 plant_ok=int(rc1==1 and vf1==0 and rc2==2 and vf2==0);cap_ab=0
 for ci in range(20):
  tc=list(PROD_CAPS);tc[ci]=0;st=[0]*20;hit_ab=0
  for bp in (b0_1,b0_2):
   rc,_=run_one_cv(bp,tables,st,tc)
   if rc==-(ci+1):hit_ab=1;break
  if not hit_ab:
   rng=0x5233395633543257^(10000*0x9e3779b97f4a7c15)
   for _ in range(128):
    b0=[]
    for _ in range(8):rng,r=splitmix64(rng);b0.append(r&M32);b0.append((r>>32)&M32)
    rc,_=run_one_cv(b0,tables,st,tc)
    if rc==-(ci+1):hit_ab=1;break
  cap_ab+=hit_ab
 stw=[0]*20;rng=0x5233395633543257^(10000*0x9e3779b97f4a7c15);wvf=0
 for _ in range(1024):
  b0=[]
  for _ in range(8):rng,r=splitmix64(rng);b0.append(r&M32);b0.append((r>>32)&M32)
  rc,vf=run_one_cv(b0,tables,stw,PROD_CAPS);wvf+=vf
 w10k_ok=int(tuple(stw)==WIN10000_1024_C and wvf==0)
 out=[]
 for item in req["trials"]:
  tid=item["trial"];sb=bytes.fromhex(item["seed"])
  raw=hashlib.shake_256(sb+b"r39-v3-nat").digest(128);w32=struct.unpack(">32I",raw)
  stn=[0]*20;g1=g2=nvf=0
  for k in range(2):
   rc,vf=run_one_cv(list(w32[16*k:16*(k+1)]),tables,stn,PROD_CAPS);nvf+=vf
   if rc==1:g1+=1
   elif rc==2:g2+=1
  obs={"mem_ok":mem_ok,"tables_ex_524288_ok":tbl_ok,"s1_bs_ok":s1_ok,"plant_t1_t2_ok":plant_ok,"cap_aborts_20":cap_ab,"win10000_1024_20exact":w10k_ok,"nat_t1":g1,"nat_t2":g2,"nat_live_vfail":nvf}
  out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
