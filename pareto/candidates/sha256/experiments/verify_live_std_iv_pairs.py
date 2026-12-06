"""Verifies 16 distinct live Standard-IV 2-block (8 Tier-1 + 8 Tier-2) v3 pairs from Window 10000."""
import base64,hashlib,json,struct,sys,zlib
M32=0xFFFFFFFF
K39=struct.unpack(">39I",zlib.decompress(base64.b85decode('c-jG+0Av3`iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSbSy-Wr')))
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
DELTA=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9
E8,E9,E10,E11=0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
W14P,G16,G17=0x43768778,0xbca1c321,0x71e9ba98
T8,T9,T10=0x087ff000,0x03010000,0x087ff000
T11_T1={0x2000be60,0xe000be60}
T11_T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
_LB=zlib.decompress(base64.b85decode('c-nQ<`#;lt9|!OmB}2}mgdDb!<8`r|g%#4poQiH4LSYW6S#jNk%^_tGq8yj=*P(7%$i`5JIdm0b%VCU*5D7UoH~q|i@O->pulMHz0)cp%NpdUWpe8R=h~AKY=Y&D;S-p-ev3HIp6^K(qh}?nOmPM>0b^Ih-Nmr(C?Ko41FS2SWzBnHidv~j9=NS2ri}5ExAmIeyMa}@5#ReWCJ$5IIm4zT4Y?h?E^*2Aw=8D4J#|$LszSM&h@d(>@oV6P)t8Jc<&n1+HTz!keC)}|~sl5W)wSY*{D<^j?7B1P4H;Nxp8%#~#`(=meYEDxn=F+n`Zdzefo_;4`9mELC5<x`7{c4#eH9jlz*&I4j_3;TK3o$*s7GB5?V4^RnHqoSXaM^Z>+OE~axZH1I{29Yhsn+N&zK^PEzzOgUHJD(IH|xSz;t#OMOYT_^0MkaSRSRBdIHHUOG~h`io*{?;(&j%~Ov-li$UL{9Fenc6=}aV(>QEhAATPnkd=;Tb_%@JogpIqnm<f2(wVIBvt@gQo-r>;w-u%<s?&O@RV956x+urITW>i=2Zeg|w>2kV|R*Emf`|oFICP`8DEXxcp6eu4^TMDwr23+K-p4&(eDs5w7V{|K)8!p-qnO>18vz}k6jWM%!kte#iD}os&rZ8<pIq;m!wM&TyFkbfA({4xPznpe2?0kK>%^uxgoa1kJxSg)Fvt3A%TUzd(tF@Ev%NiFrJ%gXw-y;3nvVDWrKK)GOZ;R_3*s$%5%RCJAfbNvRprhf7HIZxsXw*jO)fV=VnJMdPn+3`7SMbEl)Z|l{+s{=WYKTPK>;*i=^48+n!|T}4Zl8Yp!ftf->gR&;vyE+0f&wfbEzxda_dtqe?T0H}LW7n2=K><h{kG7XqFc#^cR>=gVxyP-H<-RV-%}Y*VPCi5`3#Xdn%Be6`8^zyu_X1CCnXe@9*sbWc;a$~!8-}{m*G}|Eh2#T8E(4q$EOaw)`|VIUnbI)-MY?xO{x?3n5xc_tL9C8WWg%?;aAs=QxRM%J7_P`{d<<4>Dz&)er>&lQ=ScWPY0i~su6(7Kjo*-QGCa1CV9J*9QC)72)wbiqP~%}khPn<fYkyK9NWuz5-nVx`Yag0>{uC0YH+9GNoM}ZFH0c{=TE#Yffb@E*C#8!EWVKQrmCPTp9iQi^Q`d)Sei*Pzqbo>*A6CEzqkrEyb!L2JRgR<VS&^(yQ8CVvtER%hikX=F%r?X9iE`Y4MXJURs-jS9F!D`H97D9XRo8Y488?;(V?*XS}hv80)hHl*5OAYI(%xWSUmR@zq)qlhK6kElVe?py`9}~@7clmeLDg-lVo>0Y8>Ztw%6qkTsLwV3C4bp2Avby`Dq<+Da3$Y;SPh+=pTEK@kw_jWiyJTOSei2kcKFih#b%Kp;p8n_S;9n<3Rvs40A)JBR%)~SrJ%(D9lc%<(6{f^*dvss`-x58ETIM{+ROrrO3KuZ6Y&RiQ6w1@NP$x@m-7dQWaK#OKf9Xwnf<7%2Sk;Wx1#!|7=YCrKB)q?JCYtWLY#0j2?T-l6-TOrtTRN`yUOI_USHLHk;%0mOKhz&Oj}hyixhF_igVjL6@#|Dj-4kZB-KB&K^yFPQ6J{FnKM&4XigYS}2FkP!6!jNbXsjMkB-X{KkA93ij+s^d}X?SS2+?N<NyQNKdLRB%S<7_a1nxnqw@8q*6&bx}8%indkjUr701vsYEvZhXWn(jN-03Z(wbFbG*{S19g|cyawPJKE2b*1E-Cay+k1*asoCSH5Kz?ivk&C6!ZNpyMF+W>9_^m{F;sVgW$N~($46kb8NyF?OyoSJP#6KxaCHS^XvOd?B{}|lph#Ta}RrGz1g$mRc!bQo%NMdDF4U|g8@872PN#*f4xH667J8^oKI>HwYk+QnYLt2V@0jHGyIup;Em+uEHv~=@7g@YV*kDDzAw8LO~n*4MzN3Kcuwsd0mrk*C6gr8{w2#G3BdHDRna>A%4{t0vwCkrTDb4#^{S?o!<p3O5q%WN<N0yaoW}#eQ{m`*|3EvWl-76ezp>?gVno?{-dY*WVGf!XXRB5Ue)c?Ob|WI%%h}?WW^i-+=OVkZw_VNaBaonPmN@@InZgT0>#j9YzGQ}{bSK84Vzf`cp5L8QbLd*mBt#rcZw)1Eb1q}wwq=;>%iJ9HSuy)k4h1murdA=e>-q;*bc+~X@2(;#%=-LorA@z?rX2VLNTj&khxM&;y}OF!3Z377yUlx+-CX2`CNeLSt3^ME7S0BV`b;>jz7UNNV$!NG*I!|a#r%3t{52XeZ(oUSSo0x}YS<?kLKSIHl*rPL&{6*?@0i`az!i)OuG#Vi{Ir_#)HMq7no2CYU~6b;>cQ%b?momoi@P;;wR8v#*k7u|wH%Pk@0$)?mNMJ0o61$ze<U4MFWmP4j-on-b-t{R3NC;~uZNGBN*oR;*TU4(3UI5euUSz|i+xh&rV=N4=NEb|BxwSkbombFjq2kCHsJ9@DoySaq#)D%)4z=5kUXT|&tqUif86HkwR;^Vl?H43<nn*4`#Hh'))
LIVE_PAIRS=[(t,f,t11,b.hex(),m.hex()) for o in range(0,len(_LB),140) for t,f,t11,b,m in [struct.unpack(">III64s64s",_LB[o:o+140])]]
def rotr(x,n):return ((x>>n)|(x<<(32-n)))&M32
def S0(x):return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x):return rotr(x,6)^rotr(x,11)^rotr(x,25)
def s0(x):return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x):return rotr(x,17)^rotr(x,19)^(x>>10)
def ch(x,y,z):return (x&y)^((~x&M32)&z)
def maj(x,y,z):return (x&y)^(x&z)^(y&z)
def sha256_r39_trace(cv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 A={-1-i:cv[i] for i in range(4)};E={-1-i:cv[4+i] for i in range(4)}
 for r in range(39):
  t1=(E[r-4]+S1(E[r-1])+ch(E[r-1],E[r-2],E[r-3])+K39[r]+w[r])&M32;t2=(S0(A[r-1])+maj(A[r-1],A[r-2],A[r-3]))&M32
  E[r]=(A[r-4]+t1)&M32;A[r]=(t1+t2)&M32
 st=[A[38],A[37],A[36],A[35],E[38],E[37],E[36],E[35]]
 return w,A,E,[(x+y)&M32 for x,y in zip(st,cv)]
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
def projA_21a_8b(a):return (a&0x0003e1f8)|0x7ffc0e07
def projB_21a_8b(b):
 base=b&0xf77be9f9
 return base|(((base>>29)&1)<<1)|((((base>>19)&1)^1)<<2)|((((base>>31)&1)^1)<<10)
def verify_live_pair(tier,exp_fib,exp_t11,b0_hex,mx_hex):
 b0=list(struct.unpack(">16I",bytes.fromhex(b0_hex)));_,_,_,cv=sha256_r39_trace(IV,b0)
 mx=list(struct.unpack(">16I",bytes.fromhex(mx_hex)));my=[(mx[i]+DELTA[i])&M32 for i in range(16)]
 wx,Ax,Ex,_=sha256_r39_trace(cv,mx);wy,Ay,Ey,_=sha256_r39_trace(cv,my)
 u=mx[1];B=s0(u);got_t11=(s0((wx[11]+DELTA[11])&M32)-s0(wx[11]))&M32
 t_ok=(got_t11 in T11_T1) if tier==1 else (got_t11 in T11_T2)
 ok=(mx!=my and B==projB_21a_8b(B) and ((B-u)&0x1f)==0 and wx[16]==G16 and wx[17]==G17
     and ((wy[16]-wx[16])&M32)==0xf7801000 and ((wy[17]-wx[17])&M32)==0xc0000000
     and all(wx[r]==wy[r] for r in range(18,24)) and (Ax[4],Ax[5],Ax[6],Ax[7])==(A4,A5,A6,A7)
     and (Ex[8],Ex[9],Ex[10],Ex[11])==(E8,E9,E10,E11) and Ey[18]==Ex[18] and ((Ay[18]-Ax[18])&M32)==0xc0000000
     and ((s0((wx[8]+DELTA[8])&M32)-s0(wx[8]))&M32)==T8 and ((s0((wx[9]+DELTA[9])&M32)-s0(wx[9]))&M32)==T9
     and ((s0((wx[10]+DELTA[10])&M32)-s0(wx[10]))&M32)==T10 and got_t11==exp_t11 and t_ok
     and ((maj(A4,Ax[3],Ax[2])-ch(E8,Ex[7],Ex[6]))&M32)==exp_fib)
 return int(ok),b0_hex+mx_hex,b0_hex+struct.pack(">16I",*my).hex()
def main():
 req=json.loads(sys.stdin.read());out=[]
 for item in req["trials"]:
  tid=item["trial"]
  if tid<len(LIVE_PAIRS):
   tier,ef,et11,b0h,mxh=LIVE_PAIRS[tid];ok,ma,mb=verify_live_pair(tier,ef,et11,b0h,mxh)
   out.append({"trial":tid,"message_a_hex":ma,"message_b_hex":mb,"observations":{"live_pair_valid":ok,"t11_tier":tier,"msg_len_bytes":128}})
  else:
   raw=hashlib.shake_256(bytes.fromhex(item["seed"])+b"r39-v3-live").digest(192);words=struct.unpack(">48I",raw)
   _,_,_,cv=sha256_r39_trace(IV,list(words[:16]))
   C_e0=(cv[3]-S0(cv[0])-maj(cv[0],cv[1],cv[2]))&M32
   C_w0=(C_e0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K39[0])&M32;C9_star=(G16-s1(W14P)-C_w0)&M32
   derr=fh=0
   for k in range(16):
    A=projA_21a_8b(words[16+2*k]);B=projB_21a_8b(words[16+2*k+1]);a0=(C9_star-A)&M32;u=s0_inv(B);w9=(A-B)&M32
    if ((s1(W14P)+w9+s0(u)+a0+C_w0)&M32)!=G16:derr+=1
    if ((s0((w9+DELTA[9])&M32)-s0(w9))&M32)==T9:fh+=1
   out.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":{"fresh_cv_decouple_errors":derr,"fresh_cv_f9_hits_of_16":fh}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
