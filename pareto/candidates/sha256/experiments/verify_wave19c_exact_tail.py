#!/usr/bin/env python3
"""Wave-19C exact tail verifier: Step-18 2^32 Carry-DP, Step-19 S19_clean 2^32 Carry-DP + e19L^2^31
involution (D_19=1), Steps 22..23 DP + 8 full 39R SFS witness differential checks, exact W24/W26
schedule fibers (75/43/34 over 32,768; 1/8), and 100-digit 512-block MP-EB joint-99% LCB (ln400)."""
import base64, hashlib, json, struct, sys, zlib
from collections import defaultdict
from decimal import Decimal, ROUND_FLOOR, getcontext

getcontext().prec = 100
M32,H32,Z0,D19,D20,Y0,S18_M,S18_V = 0xFFFFFFFF,0x80000000,0x06020000,0xFFF00040,0xF9FE0000,0x00100040,0x01153A43,0x00140040
DW = {8:0x80000000,9:0xEF002000,10:0x80000000,11:0xEBFBCAA8,12:0xFFDFB000}
ML_TAIL = (0x54CC4406,0x31A6D998,0xE4051674,0xC9A01073,0xA720EFDC)
K64 = (
 0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,
 0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,
 0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,
 0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,
 0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,0x92722C85,
 0xA2BFE8A1,0xA81A664B,0xC24B8B70,0xC76C51A3,0xD192E819,0xD6990624,0xF40E3585,0x106AA070,
 0x19A4C116,0x1E376C08,0x2748774C,0x34B0BCB5,0x391C0CB3,0x4ED8AA4A,0x5B9CCA4F,0x682E6FF3,
 0x748F82EE,0x78A5636F,0x84C87814,0x8CC70208,0x90BEFFFA,0xA4506CEB,0xBEF9A3F7,0xC67178F2,
)
S17L = (0xC23B42B3,0xCD420365,0x16DFA319,0x305A4209,0xA43DFA5C,0x64ADA895,0x2D879805,0xAB3E0BA8)
S17R = (0xC23B42B3,0xC7400365,0x36D3A159,0xB0524249,0xA538C25F,0x64ADAA95,0x0D879805,0xAB3E0BA9)
U_B_SHA = "39854efb214a5f35e4632bb70c528831bc0c74d4255db2b6282db105098c5606"
U_B_85 = "c-j?}dr(x@9mmh=qUU|jg*Aaz?O8|Ts${b0QjyZ+?gUaytXXV)P{+6!e2~%UY9&z|Cl}o!W;Am(;46+^kP>2PdfB3Zh~}=3x~WDN!GvVAv(c2nM<+|QDLQSZ*Z<FVe!t)M`}xi}baX5iiHB$k08n?wkyhIb#mx1Jc5@$+J8TZ#z0K3tmnyPu1vf{PGLZqGIsX+!*o9>H#q}H&PgLXPajf^{QZTs<i^yW)`@5gX5~1k(b|~TcsY=I>O4Lx`II++Fn4~}5OpI+KbR_=<(;$G^4=zK!vlRnvoe~nuxK)|UlddV$2Du8*Aq7B^rWrN@piQ+u4B$}X68gx0iHPfA6^tGtH@|nZAca#Rfn-Ho0K*M|Zep`_fpAq_z<JgmSy}HHmYp9&g|}7{naZaw(1QGKKaM;<ff-|`(ZjD6Q~z(jK-MqncuIOH5Gs`~j&K0lN%rVEDtcX6X{(6XVg!riacrDD#@m{mo1<UxCi4;k{)be!4=WNhkcfGa*quqHJARh!tz>f#IQy8nbp4KQ6mB`eQ=WNLyfj{X)I1%T`<`RQmoeP&NffH05{L5c6JYzPC7-8N!p|aIM~Idmg<9dq1c?2ry5<2>4HvhQD~R#x0%jlE&GJgF^UoU(AS<tt8W*n-|L1^eQ-+|FImm2=MAk`C7WI-14Q?o>E>nfXaA+{Z;$OW&MA0cV704wO-xe^jtDS=6a;7={8K57@$*KV0JyO4Hf&jvx=Hm+tSks9LpfCrnvqT@K!R$(+?-?MbXAGMFiii^y(np_W0^BE#7^V*Xl9{#V#BeALo3;j7sqEk~V;l=N4%71d4Bp!oBgr!*sKRwn1@<*I^o`9Ur8|YaPmuJ(%M3g^q1cfg0)Puz+dZ__Q>*U55CUTv*UFYF>7^%;IatFw<q(hbLq!h=4x*JLQr{%}?i8(``ZoKzZZiEE_9ET;I?-Bv$a_SA;a~s*`zS5F+e4Gte@4K1%~QImhw2wUBOg@_k?^${Sgu^2nGFsjy#&GZ)ziq%n#BzFOhuP@EcE*iiLbs-&5owYG+#Ln;W(AS)5vwMQB6E|gox^!c)-7h0Wc4X7D!A|qyjJqf$%X+A4PKFKIm|bOA|Y}{pM6*>M7>GvsejD*@z?kcbSo_h4qj3bKsT=^{7zPzC(fef@5hP9r|Fo(y?>9qRrTjR56$9hZbbzSWhGW!{t<e+{gzi_G9h4vn&UgRF{_pSX~Z7qXWGD2NyBqadvI*9HPrrRIDji00^T9nMnLYnWWeEC#OfB5b)G-8qWADlumw;E&p(GG<i-5rUNG@v-G5UY}3eWdP7m@f#x;Ndy|?v#8tfwWVa!R4IGBNpRwfoKf&dVM^)+4#GXSX)a$2Y;>LgyDGWiYdg&7#HmqF;q;GMr5k+ej>|^x{O%4L>Op`URV0Jr^iK`@OeZf*i2YJE8j~#CkDD_<rN{B+m(w@vdLGw!P@{y7Wq-tOh)#?nI8H|yT9Lw6wE7-O+5nxg5KUPc)H(+b@mod0fqsn^|VB6}7%s6f*;I$TyR@RL*C@{+SCr_-LpP7324HNCt@n$zAmMld{(Lx$xjLRh}`Lvo6E~<Mt0w<a3fyg(16$TbS6{9<-(Of(((s@>ikNFJ>9rNLCe=80F9r@lkt%PRVEV02&4b6vjF$&6z2pO_&QUP*d)4yYIZv1!5ko{O@tWwG=Pjhq9TAu8_!qgy8fM+@@x8C91|81Z^AEI`C1zs|X&~$4hO7+ah1a6)5);)tk_y$Rj>qFTY9avVEGs|r|jD=w`@h>hSs#3pbFOzTgG6NV$J}BTSsC0Ip#^tZSq{)VW!`D%01jeIv=WB@Qj1sG$MaY~ewr`aYGj~fC(A#*|B8P{-LfX9qqyBAw;7wO-+*xhG<oc~tzA)@`_Bs{07?zgJW)h@mvicOa&UG>H*8eaBHWSgc1Oz>bnA?o~Q#O<2vnLSnCWR&2mEg8gZfCi9%K9lcS~fB(noG3cMdo#968neOsb0T=m(I0`9t*ScgA0^IETZTaw&I~aHx!vWag~S?uRWfE_{%i4;VA;*f+Pc)@SQ*Qq-!)oc^Z1%0KVJZNSAm{;jW?v2D(;pBRHP5E!;(u8ItHz7drn;nua@LSawwrq4%TV>fIddnMLY5HxX@^LNjwF|J&_d%o6Lw-7-qd;<ZpSc-AymwbPX_9S5GF(wSq9d7mKPRoDa+*i|!!%o$7*>F$6=;ja|?`)`$;ppRI886-)6E=tF?upI3_W7Bg!#mN2u>PCu-5;ybTS`5SQy#ehrKVx7;J{QGtuAgm#W-6kX<~%gXxl7zDqU*zFXnNZnX0^O29-V!b-MJql(!&_g!%WycN~(1&1lAm4-o8Xl^DSbG`Z*n*8N+(POYr~KMwC7"
W_SHA = "3adc60b4eaafc23313e30d340828612aad5a1a15a40fd928153839064b1b0655"
W_85 = ";}W1opzUHz&^N*xpppNYaUAYPj}M$U-C)$<a)yjYRgWUir~)!{wHRi3Rp;bd3mGFTipylrhH&x8FNyK56bU{7N=3(+2=3B-p8+W#f<NKJQ}4>NCmei`#6oJAd1-S**E`ktCB7l%mj(iCy#)qkBdniGq|fkI9mQN_TdYpzD4pZI$0cDYWnJ896WY>)9(9%<ks=J&;J(1p6|y+I(1E>^gf_NZH5uMSl#<w6ZvvaIVnJpMItb*~Y(&O;Ru!u5X*_3Oeo-f>F;fphObUk~wP2;WBq(=3k86pX+|^A#l@>2(N?}aN%RQK>Gl&Qc0o-41@LIa;?gn#k4FD(DN;euTs3Xx7b3hG52To}$8M<@aH7#6ja?I$}7L+AhnI*ur7g*NevKSt+otV@vq8fuba6-m7f^GP%(qzqSyG+|qiY>2<br+>4dK8|D&Uv`Vu%rYLxsk-ww^-#=6~2I<dFY&mt&}FE&M9X-8zfpn<w&Bznv)I8kWC8a=0kqlp}w|UuMEHnfk}(BafT9=Poqz*O3uaXQ^jtG2(+F>v#P;N%(8PYhT$7Vm-R;Sm6eK8jX4#&;ToVVGD;F6z8Eky$0WhHDXCp(L5ln^_e6>$Z77*{qDHlcqIKQHx0y;t3Y}<y)RbFUqI9gr*ecJoNFNdaVuiqSnZbuToKxzW|IGPBt16laU%_PKqCN!cP&T7Gr!nXpT0O$@`=7^mH>Am6B4n)a_yKHheFBkNTAIftbv3Z}@XFXa`IhNQ_D$emx{7jT$MDsk{WKS+a2B_ftc>ip!59!?Xm@5@E}y*O=3z2ZN3XpqHaZ=c0KtAyctxuN|4U2jdU2ZJ^%`p6C1&q(Ub$0OTGIQmLV?14vJ}p?N3>E)@AIr9Qsqxf?7o3GY^NMJ<lc*A#kfxH=!&L?xgo&JLrRhr%v}Xu!lFS80HkZl@Lz#+eE+E5Kg3bEx{zND-)1B&I%r$&GBf+s&rQs-9~oh~YSirF33`>Ojh3yCc&E>-7RS|2iY+h2qE#5oEv;yEJf5h{^E?cT_4zI1RvDXuLW%6IznxCNSXT=<=Tg&(Ilr=lEb|WtSTtUM)+LuP)*zqk!fLn6@964t#azb)"

def rotr(x,n): return ((x>>n)|((x<<(32-n))&M32))&M32
def s0(x): return rotr(x,7)^rotr(x,18)^(x>>3)
def s1(x): return rotr(x,17)^rotr(x,19)^(x>>10)
def S0(x): return rotr(x,2)^rotr(x,13)^rotr(x,22)
def S1(x): return rotr(x,6)^rotr(x,11)^rotr(x,25)
def ch32(e,f,g): return (e&f)^((~e&M32)&g)
def maj32(a,b,c): return (a&b)^(a&c)^(b&c)

def fips_tr(cv,m,rounds):
 W=list(m)+[0]*(rounds-16)
 for t in range(16,rounds): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M32
 a,b,c,d,e,f,g,h=cv; st18,As,Es=None,[0]*rounds,[0]*rounds
 for t in range(rounds):
  if t==18: st18=(a,b,c,d,e,f,g,h)
  t1=(h+S1(e)+ch32(e,f,g)+K64[t]+W[t])&M32; t2=(S0(a)+maj32(a,b,c))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32; As[t],Es[t]=a,e
 return tuple((cv[i]+v)&M32 for i,v in enumerate((a,b,c,d,e,f,g,h))),st18,W,As,Es

def exact_step18_dp():
 t1L=(S17L[7]+S1(S17L[4])+ch32(S17L[4],S17L[5],S17L[6])+K64[18])&M32
 t1R=(S17R[7]+S1(S17R[4])+ch32(S17R[4],S17R[5],S17R[6])+K64[18])&M32
 t2L,t2R=(S0(S17L[0])+maj32(S17L[0],S17L[1],S17L[2]))&M32,(S0(S17R[0])+maj32(S17R[0],S17R[1],S17R[2]))&M32
 assert ((t1R+t2R)-(t1L+t2L))&M32==H32 and ((S17R[3]+t1R)-(S17L[3]+t1L))&M32==0 and S0(H32)==0x20040200
 c18,dC,dG=(t2L-S17L[3])&M32,(S17R[2]-S17L[2])&M32,(S17R[6]-S17L[6])&M32
 ndc,dt1=(D19-dC-dG)&M32,(D19-dC)&M32; taps=[0]*32
 for i,p in enumerate((9,18,29)):
  for r in (2,13,22): taps[(p+r)&31]|=1<<i
 r18=b17=b25=s0c=s1c=0
 for sm in range(8):
  sv=((sm&1)<<9)|(((sm>>1)&1)<<18)|(((sm>>2)&1)<<29); ndm=(-(dt1+(((sv^0x20040200)-sv)&M32)))&M32
  dp={(0,0,0,0):[1,1,1,1,1]}
  for b in range(32):
   cb,tp=(c18>>b)&1,taps[b]
   eR,fR,eL,fL=(S17R[4]>>b)&1,(S17R[5]>>b)&1,(S17L[4]>>b)&1,(S17L[5]>>b)&1
   aR,bR,aL,bL=(S17R[0]>>b)&1,(S17R[1]>>b)&1,(S17L[0]>>b)&1,(S17L[1]>>b)&1
   tc,tm,mf,mv=(ndc>>b)&1,(ndm>>b)&1,(S18_M>>b)&1,(S18_V>>b)&1; ndp={}
   for (ca,bc,bm,pm),v in dp.items():
    for eb in (0,1):
     dc=(eR if eb else fR)-(eL if eb else fL)-bc
     if (dc&1)!=tc: continue
     sa=eb+cb+ca; ab=sa&1; abR=ab^(b==31)
     dm=((abR&aR)^(abR&bR)^(aR&bR))-((ab&aL)^(ab&bL)^(aL&bL))-bm
     if (dm&1)!=tm: continue
     v0,v1,v2,v3,v4=v
     if b==17 and eb: v1=0
     if b==25 and eb: v2=0
     if mf and eb!=mv: v3=v4=0
     if b==26:
      if eb: v3=0
      else: v4=0
     k=(sa>>1,dc<0,dm<0,pm^(tp if ab else 0)); cur=ndp.get(k)
     if cur is None: ndp[k]=[v0,v1,v2,v3,v4]
     else: cur[0]+=v0; cur[1]+=v1; cur[2]+=v2; cur[3]+=v3; cur[4]+=v4
   dp=ndp
  for (_,_,_,pm),v in dp.items():
   if pm==sm: r18+=v[0]; b17+=v[1]; b25+=v[2]; s0c+=v[3]; s1c+=v[4]
 assert r18==b17==b25==131072 and s0c==s1c==16384
 return r18,s0c+s1c,s0c,s1c

def exact_step19_dp(s0c,s1c):
 assert S1(Y0)==0x00006201 and S1(H32)==0x02100040 and (S1(Y0)&S1(H32))==0
 assert ((S17L[4]>>31)&1)==((S17R[4]>>31)&1)==1 and S17L[0]==S17R[0]
 assert (S18_M&Y0)==(S18_V&Y0)==Y0 and ((Y0>>31)&1)==0
 taps=[0]*32
 for i,p in enumerate((0,9,13,14)):
  for r in (6,11,25): taps[(p+r)&31]|=1<<i
 assert taps[31]==0
 de16,sub4=(S17R[5]-S17L[5])&M32,[0]*4
 for sm in range(16):
  sv=(sm&1)|(((sm>>1)&1)<<9)|(((sm>>2)&1)<<13)|(((sm>>3)&1)<<14)
  need=(-(de16+(((sv^0x00006201)-sv)&M32)))&M32; dp={(0,0):[1,1,1,1]}
  for b in range(32):
   tb,gR,gL,fV,tp=(need>>b)&1,(S17R[4]>>b)&1,(S17L[4]>>b)&1,(S18_V>>b)&1,taps[b]
   vals=(0,) if b==6 else ((1,) if b==20 else (0,1)); ndp={}
   for (br,pm),v in dp.items():
    for eb in vals:
     df=(fV if (eb^(b in (6,20))) else gR)-(fV if eb else gL)-br
     if (df&1)!=tb: continue
     v0,v1,v2,v3=v
     if b==17:
      if eb: v0=v2=0
      else: v1=v3=0
     if b==26:
      if eb: v0=v1=0
      else: v2=v3=0
     k=(df<0,pm^(tp if eb else 0)); cur=ndp.get(k)
     if cur is None: ndp[k]=[v0,v1,v2,v3]
     else: cur[0]+=v0; cur[1]+=v1; cur[2]+=v2; cur[3]+=v3
   dp=ndp
  for (_,pm),v in dp.items():
   if pm==sm:
    for j in range(4): sub4[j]+=v[j]
 s19=sum(sub4); pp=s19//2; st8=[s0c*(c//2) for c in sub4]+[s1c*(c//2) for c in sub4]
 assert s19==262144 and sub4==[65536]*4 and pp==131072 and sum(st8)==(1<<32) and st8==[536870912]*8
 return s19,pp,st8[0]

def dp_step22_e21(e20L,e20R,e19L,e19R):
 dp0,dp1=1,0
 for b in range(31):
  y1,z1,y0,z0=(e20R>>b)&1,(e19R>>b)&1,(e20L>>b)&1,(e19L>>b)&1; n0=n1=0
  for d,w in ((z1-z0,dp0),(z1-z0-1,dp1),(y1-y0,dp0),(y1-y0-1,dp1)):
   if (d&1)==0:
    if d<0: n1+=w
    else: n0+=w
  dp0,dp1=n0,n1
 y1,z1,y0,z0=(e20R>>31)&1,(e19R>>31)&1,(e20L>>31)&1,(e19L>>31)&1
 return (dp0 if ((z1-z0)&1)==0 else 0)+(dp1 if ((z1-z0-1)&1)==0 else 0),(dp0 if ((y1-y0)&1)==0 else 0)+(dp1 if ((y1-y0-1)&1)==0 else 0)

FIX23=(4,12,13,17,18,26,31); FIX23_M=sum(1<<b for b in FIX23)
def dp_step23_e22(e20L,e20R,b31):
 tot=0
 for m in range(128):
  ep=sum((1<<bit) for i,bit in enumerate(FIX23) if (m>>i)&1)
  need=(-(D19+((S1(ep^H32)-S1(ep))&M32)))&M32; dp0,dp1=1,0
  for b in range(31):
   tb,gR,gL,fx,fv=(need>>b)&1,(e20R>>b)&1,(e20L>>b)&1,(FIX23_M>>b)&1,(ep>>b)&1; n0=n1=0
   if not fx or fv==0:
    for d,w in ((gR-gL,dp0),(gR-gL-1,dp1)):
     if (d&1)==tb:
      if d<0: n1+=w
      else: n0+=w
   if not fx or fv==1:
    if tb: n1+=dp1
    else: n0+=dp0
   dp0,dp1=n0,n1
   if (dp0|dp1)==0: break
  if dp0|dp1:
   tb,gR,gL,eb=(need>>31)&1,(e20R>>31)&1,(e20L>>31)&1,(ep>>31)&1
   cR,cL=(b31 if (eb^1) else gR),(b31 if eb else gL)
   if ((cR-cL)&1)==tb: tot+=dp0
   if ((cR-cL-1)&1)==tb: tot+=dp1
 return tot

def exact_w24_w26():
 m26=0x00205000
 c26=sum(1 for a in range(8) if ((((a&1)<<12)|(((a>>1)&1)<<14)|(((a>>2)&1)<<21))^m26)-(((a&1)<<12)|(((a>>1)&1)<<14)|(((a>>2)&1)<<21))==m26)
 cw,wfm,wfv,r2m,r2v,dw11=0x23070E1E,0x14044AA8,0x14044000,0x1117E040,0x0012C000,0xEBFBCAA8
 ds0s,stk,nw=set(),[(0,0,0)],0
 while stk:
  b,br,w=stk.pop()
  if b==32: nw+=1; ds0s.add((s0((w+dw11)&M32)-s0(w))&M32); continue
  for wb in (0,1):
   if ((wfm>>b)&1) and wb!=((wfv>>b)&1): continue
   df=((cw>>b)&1)-wb-br
   if ((r2m>>b)&1) and (df&1)!=((r2v>>b)&1): continue
   stk.append((b+1,df<0,w|(wb<<b)))
 assert nw==32768 and len(ds0s)==8
 s1r=[sum((1<<c) for c in range(32) if (s1(1<<c)>>r)&1) for r in range(32)]
 bdx=defaultdict(list)
 for hi in range(1<<15): wh=hi<<17; bdx[wh^((wh+Z0)&M32)].append(hi)
 tn={}
 for ds0 in sorted(ds0s):
  tgt,tot=(-ds0)&M32,0
  for dx,his in bdx.items():
   dy=s1(dx)
   if (tgt^dy)&1: continue
   ok,eqs=True,[]
   for b in range(31):
    cb1=((tgt^dy)>>(b+1))&1
    if ((dy>>b)&1)==0:
     if cb1!=((tgt>>b)&1): ok=False; break
    else: row=s1r[b]; eqs.append((row&0x1FFFF,row>>17,cb1))
   if not ok: continue
   piv,zeq={},[]
   for lo,hm,rhs in eqs:
    while lo:
     hb=lo.bit_length()-1
     if hb in piv: plo,phm,prhs=piv[hb]; lo^=plo; hm^=phm; rhs^=prhs
     else: piv[hb]=(lo,hm,rhs); break
    else: zeq.append((hm,rhs))
   tot+=sum(1 for hi in his if all(((hi&hm).bit_count()&1)==rhs for hm,rhs in zeq))<<(17-len(piv))
  assert tot%(1<<17)==0; tn[ds0]=tot>>17
 assert sorted(tn.values())==[34,34,34,34,43,43,75,75] and tn[0x3FFE7CBF]==tn[0x40017CBF]==75 and tn[0x3FFD7CBF]==tn[0x40027CBF]==43
 return c26,8,75,43,34

def main():
 req=json.loads(sys.stdin.read())
 uraw=zlib.decompress(base64.b85decode(U_B_85)); assert len(uraw)==2048 and hashlib.sha256(uraw).hexdigest()==U_B_SHA
 u_b=struct.unpack("<512I",uraw)
 wraw=base64.b85decode(W_85); assert len(wraw)==864 and hashlib.sha256(wraw).hexdigest()==W_SHA
 ww=struct.unpack("<216I",wraw); wits=[(k,ww[k*27:k*27+8],ww[k*27+8:k*27+19],ww[k*27+19:k*27+27]) for k in range(8)]
 ln2,n,M_W,sc=Decimal(2).ln(),Decimal(512),Decimal(10)**21,Decimal(1<<41)
 ws=[Decimal(u)*sc for u in u_b]; assert all(w<=M_W for w in ws)
 mw=sum(ws)/n; vw=sum((w-mw)**2 for w in ws)/(n-Decimal(1)); fac=Decimal(75)/(Decimal(2)**148)
 lb=lambda lc:str(((fac*(mw-(Decimal(2)*vw*lc/n).sqrt()-(Decimal(7)*M_W*lc)/(Decimal(3)*(n-Decimal(1))))).ln()/ln2).quantize(Decimal("0.000001"),rounding=ROUND_FLOOR))
 pt,lb200,lb300,lb400=str(((fac*mw).ln()/ln2).quantize(Decimal("0.000001"))),lb(Decimal(200).ln()),lb(Decimal(300).ln()),lb(Decimal(400).ln())
 assert lb400=="-73.284041" and lb300=="-73.278234" and lb200=="-73.270035"
 r18_c,s18_c,s18_0,s18_1=exact_step18_dp(); s19_c,c19_pp,c19_st=exact_step19_dp(s18_0,s18_1)
 c26_n,c26_d,w24_1,w24_2,w24_3=exact_w24_w26(); assert (c26_n,c26_d,w24_1,w24_2,w24_3)==(1,8,75,43,34)
 w_ok=d64=dp_ok=0; wdps=[]
 for k,cv,mh,dg in wits:
  ml=mh+ML_TAIL; mr=tuple((ml[i]+DW.get(i,0))&M32 for i in range(16)); assert ml!=mr
  dL,stL,WL,AL,EL=fips_tr(cv,ml,39); dR,stR,WR,AR,ER=fips_tr(cv,mr,39)
  assert dL==dR==dg and stL==S17L and stR==S17R and (EL[18]&S18_M)==S18_V
  assert ((((EL[18]>>26)&1)<<2)|(((EL[19]>>26)&1)<<1)|((EL[19]>>17)&1))==k
  dW=[(WR[t]-WL[t])&M32 for t in range(39)]; dA=[(AR[t]-AL[t])&M32 for t in range(39)]; dE=[(ER[t]-EL[t])&M32 for t in range(39)]
  assert dW[18:24]==[0]*6 and dW[24]==Z0 and dW[25]==0 and dW[26]==H32 and dW[27:39]==[0]*12
  assert (dE[18],dA[18],dE[19],dA[19],dE[20],dA[20],dE[21],dA[21],dE[22],dA[22],dE[23],dA[23],dE[24],dA[24])==(0,H32,D19,0,D20,0,0,0,H32,0,0,0,0,0)
  assert all(dE[t]==0 and dA[t]==0 for t in range(25,39)) and ((EL[23]>>31)&1)==0 and ((EL[24]>>31)&1)==1
  c0,c1=dp_step22_e21(EL[20],ER[20],EL[19],ER[19])
  dpv=(c0*dp_step23_e22(EL[20],ER[20],0) if c0 else 0)+(c1*dp_step23_e22(EL[20],ER[20],1) if c1 else 0)
  assert dpv>0; wdps.append(dpv); w_ok+=1; dp_ok+=1
  if fips_tr(cv,ml,64)[0]!=fips_tr(cv,mr,64)[0]: d64+=1
 assert w_ok==d64==dp_ok==8
 out=[]
 for item in req["trials"]:
  t,seed=int(item["trial"]),str(item["seed"])
  h=int(hashlib.sha256(f"{seed}:{t}".encode()).hexdigest()[:8],16); idx=h%8; k,cv,mh,dg=wits[idx]
  ml=mh+ML_TAIL; mr=tuple((ml[i]+DW.get(i,0))&M32 for i in range(16))
  dL,stL,_,_,_=fips_tr(cv,ml,39); dR,stR,_,_,_=fips_tr(cv,mr,39)
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{
   "blocks_n":512,"truncated_blocks":0,"point_log2_e6":int(Decimal(pt)*1000000),
   "mp_eb_ln400_log2_e6":int(Decimal(lb400)*1000000),"mp_eb_ln300_log2_e6":int(Decimal(lb300)*1000000),
   "mp_eb_ln200_log2_e6":int(Decimal(lb200)*1000000),
   "s18_emask_exact_count":s18_c,"c19_per_parent_exact":c19_pp,"c19_stratum_exact":c19_st,
   "w24_t1_32768":w24_1,"w26_den":c26_d,"witnesses_verified_39r":w_ok,
   "seeded_stratum":k,"seeded_witness_ok":int(dL==dR==dg and stL==S17L and stR==S17R),
   "seeded_witness_dp22_23":wdps[idx],"seeded_block_u_shift41":u_b[(h>>3)%512],
  }})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")

if __name__=="__main__": main()
