import base64 as B,hashlib as H,json as J,struct as S,sys,lzma as Z
M=4294967295;o=1<<31;P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int(p**.5%1*2**32)for p in P[:8]);K=tuple(int(p**(1/3)%1*2**32)for p in P);O=(4292857856,4292849664,4292890624,4292882432);A,q,l,z,Q,Y=285220864,4194172928,2161361280,201046424,2133606016,2290909891;X=(o,)+(0,)*14+(1024,);_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66";_B="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769";E=_A+"f487f04b447ea95bf25a629d5175806b6adb"+_B;F=_A+"e48df06bcc6ff94ba8548a9e6275806beadf"+_B;y="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3";v='T>t<81poj4|NsC0{{R4Jq^|G4hcS8Ce+RbWug%+-L@Ii37xP6K{*qV7D~;NZWD|`aw8a83Qee&<(GHUvG|8-z(_`&eiP-6{qy9!)mG2CmvW0a}w`N4+AH{^FNaiY$&8F<~y!8jEcwHY7ZJiSE4t(09u<gq5Z~D+zBCl1_IprN2?;wQS3%OWbWT0b@=0WfVLTT)2-|v4Ju37xA<Tcr4ou){Zao>|J(1~(X1%>NKhL%QQ`($+7Gs+9v0X>g+u(tP+?X%lJJT}L61GG@ysg|72_wNw4)u&{k<zhQ*E;^w9V^B4YeAkMZM+JR*>{nHgvE|~Ze{y{@;_OyZEtk_n9DMU8wP*X-k1p}l`vAaHqLMG<{;%NKnS#c&+kCG_x44&Pe4wkmxtSq*U9Exz-FQ-Dm1_M=iQj~b--eAlIx<5XhsK3H|D*%oScivl^DjXJ)an~-PkFGsjuF0@>mHa9qp-6wiv|yTGS$>ty%J~XYC7a)?X*5UW9)+t7A4-rObj`O&H)oYLmyoXvV~*$J+BWDLjC``GZAMeXzvL;;rXSi6-7%5Ns>&v=)DLvpyV2Dk+Pyc2qjXiEZk%uX+y3_mN8-mh1`06zN%AO7!`PrJ8At+!Ad4J=sZta%nNO@&Y3|tmVqc1>58LVl$2Y<)l*J-^gcl3t}#{o#E!NJ-zh7Csz(aAu*+M5kc?KOYFl>^TFpVH4~<S(r~uP$>~=GZI^}39ZhMQk_QAWgTrNfxTff7bwVSXYr{7s5$3>Y6TRg#&!Xb9UoLHwxlPSDyD!9V)@koJE_2GLwwb}V7_<EaA7>6Vn<pdCw)-Tx!`YFg$-~%W#+LGxbGbX$aah34mMe(B6cG7cFhPr~A2)X|c(s);{O{@)Ba{(#^j&U|IOeFNJC@Lk|bWHl`ppauq%t=UtF;d>d_g^)pUwo)TcnK#duP*&y22K%Al};ke<GcWh(j~8q#tR(n|4Mp525xV>#ht2h<5@H=Ql#}6hV@GQV+LH&-}zj!`WR%O;<RV-&Tt!(5-g-0%i&uGdyA@#X=`3ScI4VU>D-OY7X!_#_;#UGrQ}k$>h($GrsIg4&ab=pl}V7O$MtMk&steA(g3hEVL#0U&>=34Q#)x4dJd(eZ9ISBP{mTarv#9#pYCgHN1|RD^y%j_f8(8_+B5H!V1@VrIH2A)b7AnbU-i>p(ozm!!UEXE?;swQy6BwZ!xZ4f!EY!O=#`^Y%fsN5e#NR?!KIcQEv%<;p3^$=-}yq8q#JlW*L&)pk&rW@v9NZ!v<|6DDe@S9E^H6*u^F#lierF6Za>XB+4D71<y)qynmgtbi#->IDG@S{1=rO{?5yP>a9`KwHdkWZIh`&;L5z45nc^!c|1gT6e`ajW8ilrOFm^FJyld5a=y%Nv0Ws3Q<g$;gb5zUUIh`~CbKY9GoJ#6g#b{c>H*R=SN68UCgP*v7xi>gu6~#o;4-&uW=7v#XKdo}+kl?=aI#!lgwbAbs_Xg@Lt&7U^ornL@q7kIsaAkj)(mB;%nlp+_3t%*X%bnhmdbFxk{8-!QUo9%UZiK@=c;f7_aDh2!V_>C?g^*hSUb~@L1Ie<{akz{1MO61!Q%VzuqnV#9TXvFwq{tH?v00|-XK47s>TGny+-nx(YB0iMVladnVZ;qZZM_jP&0H{#&QCW9VF5mtvAtLEN39Dh4F=FH+KYnHR{RRT7(%!MGpiB>G<W44v^d4_`)C4zA3~Ss>;7t9AOF&fL)r'
D=lambda x,n:(x>>n|x<<32-n)&M
R=lambda x:(D(x,7)^D(x,18)^x>>3)&M
N=lambda x:(D(x,17)^D(x,19)^x>>10)&M
S0=lambda x:(D(x,2)^D(x,13)^D(x,22))&M
S1=lambda x:(D(x,6)^D(x,11)^D(x,25))&M
k=lambda w,d:R(w+d&M)-R(w)&M
I=lambda w,d:N(w+d&M)-N(w)&M
def u():
 x=Z.decompress(B.b85decode(v));n=[];ok=0
 for p in range(32):
  fb,j,w6,w8,w9,r,s,t,w,h,i,w16,dd,g=S.unpack_from("<14I",x,56*p);bi=fb&3;db=((bi>>1)<<21)|((bi&1)<<25);dl=l-db&M;dQ=Q+db&M;c=-I(j,o)&M;d1=o-I(w16,q)&M;d0=A-I(i,dl)&M;d9=q-I(h,dd)&M;d8=-A-k(w9,d9)&M;ok+=g in O and k(j,o)+A&M==0 and I(j,o)+c&M==0 and k(w16,q)+dl&M==0 and-k(h,dd)-c&M==g and k(w,c)+z&M==0 and k(t,z)-o+d1&M==0 and k(s,d1)+d0&M==0 and k(r,d0)+o+d9&M==0 and k(w8,d8)+q&M==0 and dl+dQ&M==0 and k(w6,dQ)+dd&M==0;L=(w6,0,w8,w9,r,s,t,w,h,i);n+=[(j,w16,L,tuple(a+b&M for a,b in zip(L,(dQ,0,d8,d9,d0,d1,z,c,dd,dl))),g)]
 return n,ok
def C(m):
 W=list(m)
 for t in range(16,42):W+=[N(W[t-2])+W[t-7]+R(W[t-15])+W[t-16]&M]
 return W
def U(j,w,r):a,b,c,d,e,f,g,h=j;i=h+S1(e)+(e&f^~e&g)+K[r]+w&M;return(i+S0(a)+(a&b^a&c^b&c)&M,a,b,c,d+i&M,e,f,g)
def cr(b,a,c=42):
 W=C(a);s=b
 for r in range(c):s=U(s,W[r],r)
 return tuple(b[i]+s[i]&M for i in range(8))
def G():
 a,c=bytes.fromhex(E),bytes.fromhex(F);d=lambda b:S.pack(">8I",*cr(cr(cr(IV,S.unpack(">16I",b[:64]),31),S.unpack(">16I",b[64:]),31),X,31)).hex();return int(a!=c and a[:64]==c[:64]and d(a)==d(c)==y)
def main():
 x=J.loads(sys.stdin.read());g=G();t,W=u();m=[]
 for it in x.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"]).encode();e=fh=d=a=0
  for j in range(16):
   ab,p,f,tR,aa=t[i*5+j&31];w3,w4,w5=S.unpack_from(">3I",H.sha256(sd+S.pack(">II",i,j*2)).digest());n=S.unpack_from("<7I",H.sha256(sd+S.pack(">II",i,j*2+1)).digest());w2=ab-N(p)-f[5]-R(w3)&M;w1=Y-N(f[9])-f[4]-R(w2)&M;w0=p-N(f[8])-f[3]-R(w1)&M;ML=(w0,w1,w2,w3,w4,w5)+f;MR=(w0,w1,w2,w3,w4,w5)+tR;s=C(ML);c=C(MR);b=s[27];e+=ML!=MR and ML[:6]==MR[:6]and c[19:27]==s[19:27]and c[27]-b&M==o;sL=U((*n,b),b,27);sR=U((*n,c[27]),c[27],27)
   for r in range(28,42):sL=U(sL,s[r],r);sR=U(sR,c[r],r)
   h=I(b,o)==aa;fh+=h;d+=h and c[28:42]==s[28:42]and sL==sR;a+=not h and c[29]!=s[29]
  w={"n_pairs":16,"pair_k27_ok":e,"f27_hits":fh,"f27_tail42_ok":d,"non_f27_div_ok":a}
  if not i:w.update(t8_4d13_ok=W,r31_cal_wit_ok=g)
  m+=[{"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":w}]
 sys.stdout.write(J.dumps({"schema_version":1,"trials":m},separators=(",",":"))+"\n")
main()
