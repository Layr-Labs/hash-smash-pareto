import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;F4=0xFFFF
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
RCA,RCE,RW16,W15,W14=0xB4D133C,0x8AA5001A,0x9ED25B84,0x1F3FF5E3,0xC55E8033
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0x5FE0000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF3FBBA58,0x400181BF,0x7FC43F80
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x201C2000,0x20140000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
ESHA="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";XEX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1g*GL|p&^5U$)oLMjZ8>Fp}qD#RvM{88ispx9?qj%T~A<p`+~*9-8f+E5T;!6;6_8lD|lS8uPqeazrDwt6=f1={P(Z`v%>YA;g)W4y!ITl%I!Aved<+>vIjOdGq7-Dk}(v2!qHiuQbzRPA8mJ76y7wW-y13i_{2Dgvy0EbR0khgdnsej{4xID?Zbj>TQu^^tC7`DICD9}CV@_uX~<jD=Y-N01#B&AN<H$_8AG>+R995EfIfvXOjHrI*1EV=p1KN(Ox!h@~PcT`<g;;W)4Ggypkn9k6@r5y4C^4Z1)<)AacR8mT}OLI1Ae6?G9Bg~{gAw~{SIQn>Kq#u^qD`edqR^d2(oC=}^FiS<S^UEk7ZqCSx=IAvlH4uiQCt{MG;fjGG`a|n8`&<q?4Gf2>VQ!VN(mM5H8vOv6Y$?ryCANugYTFG$^Z~tgVz?#k%dFXTok#SqZr@$IZ+8?{<=Q>e%si`H|SkW#A#oLhYb}Z$K4D3RQJf|@HC&y09C&d=}uA~S@lu!*VmRMZf`eGy5N?fdo(tbEcTOxXH&$FPp$F}mS@`=RWJB!6&i<Q+C1XR5z^cgE0+pbX;T2+>x@0T@3`BC0ya|KV02l`Tkh?s7EL0P1fjcq^R(m^JIal}?Y^m)?IdJ<<&yt0)+gCir3VGvjERk|$uQdUVEX$!d*JzarOtk30*&t-yXoxM`VvsceI;jYM<su#j5^Ap3ROY`I6^^Z5n*CejzvrAZGT7J}oD~0MVc27ErOmDTq)D|!noepi7lV9@eWXy7;ypDe_is-eVRo9K&v1-NvE;L3Qa`mu0KktuDCol_)Gkxp1r#}g7)~Jid2-+<{Do5u4CgVTVuVW*m?<$0<+y71AEppf))oJ^%E-`VC+kRqaZrhRY@?~30k2WpKsDasdrVF+%9~!;_p{0~baf+#sTDome1KhX<AU8sZGNH|TcQ}U6NB~8(dO~lmC&5$4lmS2&B;)t!HbkT9wC9}&%sJytwDyIrv&Q^>ET9=#uO7`0texxjI$c^tXGcNofdW=;6Qxr;6-QlRv8c+d(^JD~FvnLhQD>P)sf*p=2XVF^H8#~eOVX=sG&CJM#skGV9I_=3nI|jMY@yW+FXIYT*;Cw{88$fESCf$CfTEF9|8Qs32(osvX>@uH90spS6(t4&k~-TC*2kXU?9dy&DpErG+$hXMNbkjSTyIM}yO9mq)g7XK3C*<Y-`H+O>0c{Et{gO*`FyN*-{aVjV2D+k7Rp<R5O>M>n~(Iv9I9$M8<UsR6(9?EKYD6(TRc7jQ(OWGXw;YTvH0_ov!|X!Az0;=rZP#@J<rOUb0}&aOWLs}uE3YrG^3q`B|{tDMgZ-sNLMJstufs9aHHzOIQH+g$GWvd6e)^_?x4s{|96djsPoo>29Ylz293ek0KbS1bVc)hZlrc?(C9g{$KyVepXrOf-=A9KEX98hcG83{IQ!Z6^=caujjcHZofD&@yH$Jp=Q5N+;BDwxNj0MB$k7~%(PK*o*Xt|994d*FHze2bMPM>KQ%&S<?GB8!0Sr^BB;Wx1{a4tkk+*=2(hLr?n8L@L{G3|Zp3*>>%yuAaomWaCK0t?VMn3IIk=XJ~pF+<8{XWOE8U{5;Igxadp(w8GR=R&`6#m6^&_znR7L4Xm40;?Y=cT22cpbaNBtl|-K8S9}*e<}zuCi5(EI_UjxmlmOONmIvU5?J^CnJ?iUXchEKV8(GE6Oyjh;oIb-d6`43^Bkzc+(lX$SC@6G2|Cu74dakNm~DHk@smcZQLb5@$qVG9r&CkrI;(h%{9SGdKar0K$_A$QzKe$LBkd-`Ei~UeFef16XSAv8r-rHDxFboQp6-2oSB9fR7r8dLEuNWsQKz~E5Pq@WF(D&e?x;M%o6msobvJawnjOE=}L?QC^2!R4<I3AHKLRF(iS9eQm$e?|NBjXWpPqgE7wHe=($|-Y&jCgNhR?RKLLit3!%MO)pl-W4^TsYX2E^f`OaqnUupKV%Qqg}2Kxi6f2EJSL+Rz+Yy@#ER*{qS6-IRe16yo4)wt_?_57%R><wPA(+&>b`MLn6jKmjU61c%d066sWSg<(iVqH>Z(L(-Hbk(&gz@v6yK(0X-iWVx1AH@$CyI$FPDLkMS6JS4XpPU?ax8p6OK|%-6su-BHHL#AdV2`Sm_jIP$AODY8?e^S*JqSm2@Aj`iRSU~qlKi~-6?)I~Nu?$nB~x6@YT<&(g*4x-XSYAhqAgmge!cnq&B1BCL%ldYeOpm6%J)?qUdHSo2R0^vX@Ya8%A}}d6b0*HFMkPDekc||!%%;`@$Y4B^t8rpYg@_>Sc?~#&KZSU0x>a+*;x_<PMHFw5ERJ2lAVQcce*aD4H1rg(FvGh-Ejy+<P`3%&-2n}{0vHOSA(j$XaHg;$c?5`YT~M@kfj|S<wA0BQr72K;S+-#eRYjGWlbp>TfH{N9ppEQdDdbKgWL+WbntdIx&n1#(hNd|6Ytb|DQfk87Zt`+wV!*^U})D}35#*!4}iQOJ(0#5A71s_v)K&rrOv=<<WVb1ZGMz`e4*@P9TJXIW`oFw*WzS~PRC((z>c2gW>mEY+Gk{Nkpk!a?$7?iRKi4c)yZ_mD3DPf<F3ZtlqlR+vkmE$6Xo+<CLyy-WlME{w-ktezkGb#&9zTrUA0YIzT<NGUBtgX`4|F)Yt_&%vQrBfGYWtGhlg?lC{D5mj9Cr<qy@Uf==Ob600H0->LvgH)5G&HvBYQl0ssI200dcD"));_nw=_B[0];_o=1;RDW=(D9,D10,D11,D12,D13)
PMW=[((255,255,255,255,0),v[0],v[1],v[2:10],(0,0,0,0,42238192,1431655765,0)+v[10:17]+(W14,W15),(0,0,0,0,2185805936)+v[17:21]+tuple((v[12+j]+RDW[j])&M for j in range(5))+(3411836979,239064547)) for v in (struct.unpack_from("<21I",_B,_o+84*i) for i in range(_nw))];_o+=84*_nw
_ns=_B[_o];_o+=1;_sc=[]
for _cf in "BBQQQQQQQQQQQQQQQQBB": _sz=_ns*(8 if _cf=="Q" else 1);_sc.append(struct.unpack_from(f"<{_ns}{_cf}",_B,_o));_o+=_sz
SH=list(zip(*_sc));_D=json.loads(_B[_o:].decode());EXR,RS=_D["e"],_D["r"]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c);d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def sm64(x): z=(x+0x9E3779B97F4A7C15)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return (z^(z>>31))&N
def stp(s,w,k): a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(A,E,w,k): t=(A[3]-S0(A[2])-MJ(A[2],A[1],A[0]))&M;A.insert(0,(E[3]-t)&M);E.insert(0,(t-S1(E[2])-CH(E[2],E[1],E[0])-k-w)&M);return t
def vwit(wit):
 (m13,m12,m11,m10,mR5),ea,eb,S4,WL,WR=wit;L=R=S4
 for r in range(4,16): L=stp(L,WL[r],K[r]);R=stp(R,WR[r],K[r])
 L=stp(L,RW16,K[16]);R=stp(R,(RW16+D)&M,K[16])
 if not (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and (L[0]&CXA)==CXA and (L[1]&CXA)==CXA and (L[4]&CME)==CVE and (L[2]&M19)==A1 and (R[2]&M19)==A2 and (L[2]^R[2])==M19 and (L[3]^R[3])==D and (L[5]^R[5])==M20 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M)==DE18 and ((L[0]-RW16)&M)==RCA and ((L[4]-RW16)&M)==RCE): return 0
 st=list(S4)
 for r in (3,2,1,0): a,b,c,d,e,f,g,h=st;t1=(a-S0(b)-MJ(b,c,d))&M;st=[b,c,d,(e-t1)&M,f,g,h,(t1-S1(f)-CH(f,g,h)-K[r])&M]
 y12=(d0a(WL[12],D12)+D11)&M
 return int(st[0]==ea and st[1]==eb and ((d0a(WL[13],D13)+D12)&m13)==0 and (m12==0 or any(((y12+im)&m12)==0 for im in IMG)) and ((d0a(WL[11],D11)+D10)&m11)==0 and ((d0a(WL[10],D10)+D9-D)&m10)==0 and ((WL[5]^WR[5])&mR5)==0)
def bwe(eq):
 a,b,c,d,e,f,g,h,C1,C2,E1,E2,R=eq;m1,x1,m2,x2,c1,e1,c2,e2=a&b,a^b,c&d,c^d,e&f,~e&M,g&h,~g&M;q=1<<32
 for _ in range(32):
  El=(q&F4)|((q>>16)&0xFFFF0000);Ol=((q>>16)&F4)|((q>>32)&0xFFFF0000);M1,X1,M2,X2,K1,Z1,K2,Z2=(-(v&1)&F4 for v in (m1,x1,m2,x2,c1,e1,c2,e2))
  b1,b2,d1,d2,br=C1&1,C2&1,E1&1,E2&1,(-(R&1))&F4;A0=M1^(X1&(0xFF00^(-b1&F4)));B0=K2^(Z2&(0xAAAA^(-d2&F4)))
  C0=(~(M2^(X2&(0xF0F0^(-b2&F4)))))&F4;D0=(~(K1^(Z1&(0xCCCC^(-d1&F4)))))&F4;nx=0
  for u,A,B,C,D_ in ((0,A0,B0,C0,D0),(1,A0^X1,B0^Z2,C0^X2,D0^Z1)):
   p1,g1,p2,g2=A^B,A&B,C^D_,C&D_;s=p1^p2;ab=p1&p2;k1=g1^g2^ab;k2=(g1&g2)|(ab&(g1^g2));po=s^br;gs=(~s&F4)&br;t1=k1^gs;t2=k2^((~k1&F4)&gs);p3=po|(po<<16);o=Ol&p3;ac=(El&(~p3&M))|o
   u1=(t1|(t1<<16))^o;u2=(t2|(t2<<16))^((t1|(t1<<16))&o);he,le,l1,l2,h1,h2=ac>>16,ac&F4,u1&F4,u2&F4,u1>>16,u2>>16
   n=(((le&~l2&~l1)|(he&h2&h1))&F4)|((((le&~l2&l1)|(he&~h2&~h1))&F4)<<16)|((((le&l2&~l1)|(he&~h2&h1))&F4)<<32)|((((le&l2&l1)|(he&h2&~h1))&F4)<<48)
   for fl,sh,mk in ((b1,8,0x00FF00FF00FF00FF),(b2,4,0x0F0F0F0F0F0F0F0F),(d1,2,0x3333333333333333),(d2,1,0x5555555555555555)):
    if u==0:
     if not fl: n=(n|(n>>sh))&mk
    elif fl: n=((n|(n<<sh))&(mk<<sh))&N
   nx|=n
  if not nx: return 0
  q=nx;m1>>=1;x1>>=1;m2>>=1;x2>>=1;c1>>=1;e1>>=1;c2>>=1;e2>>=1;C1>>=1;C2>>=1;E1>>=1;E2>>=1;R>>=1
 return 1
def er(eq,cap=64,mit=4096):
 a1,a2,a3,a4,e1,e2,e3,e4,C1,C2,E1,E2,R=eq;m1,x1,m2,x2,c1,z1,c2,z2=a1&a2,a1^a2,a3&a4,a3^a4,e1&e2,~e1&M,e3&e4,~e3&M
 rc=[set() for _ in range(33)];rc[0].add(2);tr=[{} for _ in range(32)]
 for b in range(32):
  ba1,ba2,be1,be2,br,m1b,m1x,m2b,m2x,c1b,c1e,c2b,c2e=((v>>b)&1 for v in (C1,C2,E1,E2,R,m1,x1,m2,x2,c1,z1,c2,z2));tb=tr[b];rb1=rc[b+1]
  for s in rc[b]:
   ca1,ca2,ce1,ce2,cq=(s>>5)&1,(s>>4)&1,(s>>3)&1,(s>>2)&1,(s&3)-2;ed=[]
   for u in (0,1):
    sa1,sa2,se1,se2=ba1+u+ca1,ba2+u+ca2,be1+u+ce1,be2+u+ce2;sm=(m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))-(m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-br+cq
    if (sm&1)==0: ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm>>1)+2)&3);rb1.add(ns);ed.append((u,ns))
   if ed: tb[s]=ed
 if not rc[32]: return []
 vd=[set() for _ in range(33)];vd[32]=set(rc[32])
 for b in range(31,-1,-1):
  vb1,vb=vd[b+1],vd[b]
  for s,ed in tr[b].items():
   if any(ns in vb1 for _,ns in ed): vb.add(s)
 if 2 not in vd[0]: return []
 out=[];stk=[(0,2,0,0)];it=0
 while stk and it<mit and len(out)<cap:
  it+=1;b,s,i,ac=stk.pop()
  if b==32: out.append((-ac)&M);continue
  ed=tr[b].get(s,())
  if i<len(ed):
   stk.append((b,s,i+1,ac));u,ns=ed[i]
   if ns in vd[b+1]: stk.append((b+1,ns,0,(ac>>1)|(u<<31)))
 return out
def lmc(s64,nt=128):
 eh=r13=f13=e12=r12=f12=0;pok=1;A16,E16=(RCA+RW16)&M,(RCE+RW16)&M
 rs0=((16,RW16,(RW16+D)&M),(15,W15,(W15+D15)&M),(14,W14,(W14+D14)&M),(13,0,D13),(12,0,0),(11,0,0),(10,0,0),(9,0,0))
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&N);w0,w1,w2=sm64((bs+1)&N),sm64((bs+2)&N),sm64((bs+3)&N)
  A15=(w0&M&~CXA)|CXA;db=((w0>>32)&M)&~M19;gb=(w1&M)&~M20;hb=((w1>>32)&M)&~ME19;ER13=w2&M;AL13=(w2>>32)&M
  AL=[AL13,db|A1,A15,A16];AR=[AL13^D,db|A2,A15,A16];EL=[(ER13+DE18)&M,hb|ME19,gb|E1,E16];ER=[ER13,hb,gb|E2,E16];TL={};TR={}
  for r,wl,wr in rs0: TL[r]=bk(AL,EL,wl,K[r]);TR[r]=bk(AR,ER,wr,K[r])
  T8L,T8R=(AL[3]-S0(AL[2]))&M,(AR[3]-S0(AR[2]))&M;C8L,C8R=(TL[12]-S1(EL[6])-K[12])&M,(TR[12]-S1(ER[6])-K[12])&M;rhs13=(D4-(C8R-C8L-D12)+(T8R-T8L))&M
  eq13=(AR[2],AR[1],AL[2],AL[1],ER[6],ER[5],EL[6],EL[5],(ER[4]-TR[9])&M,(EL[4]-TL[9])&M,ER[4],EL[4],rhs13)
  if bwe(eq13):
   eh+=1;rs=er(eq13,64,4096)
   if not rs: pok=0
   r13+=len(rs);rhs12=(((AR[2]-AL[2])-(S0(AR[1])-S0(AL[1])))-((TR[11]-TL[11])-(S1(ER[5])-S1(EL[5]))-D11))&M
   for w13 in rs:
    f13+=int(((d0a(w13,D13)+D12)&15)==0);el9,er9=(EL[4]-w13)&M,(ER[4]-w13)&M;al5,ar5=(el9-TL[9])&M,(er9-TR[9])&M
    t8L,t8R=(T8L-MJ(AL[2],AL[1],al5))&M,(T8R-MJ(AR[2],AR[1],ar5))&M;c8L,c8R=(C8L-CH(EL[6],EL[5],el9))&M,(C8R-CH(ER[6],ER[5],er9))&M
    eq12=(AR[1],ar5,AL[1],al5,ER[5],er9,EL[5],el9,(c8R-t8R-D12)&M,(c8L-t8L)&M,(c8R-D12)&M,c8L,rhs12)
    if bwe(eq12):
     e12+=1;rs2=er(eq12,32,2048)
     if not rs2: pok=0
     r12+=len(rs2)
     for w12 in rs2: y12=(d0a(w12,D12)+D11)&M;f12+=int(any(((y12+im)&15)==0 for im in IMG))
 return eh,r13,f13,e12,r12,f12,pok
def lr5(s64,np=64):
 rng=s64^0x523546364C495645;tot=bad=k4=k8=0
 for _,_,_,S4,WL,WR in PMW:
  A0s,E3,E2,E1,E0=S4[3:];tb=(A0s+E0+S1(E3)+CH(E3,E2,E1)+K[4])&M;EL4,ER4=(tb+WL[4])&M,(tb+WR[4])&M;dW6=(WR[6]-WL[6])&M;act=EL4^ER4;fm=~act&M
  rng=(rng+0x9E3779B97F4A7C15)&N;E20=sm64(rng)&M;rhss=(CH(ER4,E3,E20)-CH(EL4,E3,E20))&M;be2=E20&act
  for _ in range(np):
   rng=(rng+0x9E3779B97F4A7C15)&N;e2=be2|(sm64(rng)&fm);bad+=int(((CH(ER4,E3,e2)-CH(EL4,E3,e2))&M)!=rhss)
   err=(d0a((E2-e2)&M,dW6)+D14)&M;k4+=int((err&15)==0);k8+=int((err&255)==0);tot+=1
 return tot,bad,k4,k8
def wls(xs,ys,ws):
 S0v=sum(ws);Sx=sum(w*x for w,x in zip(ws,xs));Sy=sum(w*y for w,y in zip(ws,ys));Sxx=sum(w*x*x for w,x in zip(ws,xs));Sxy=sum(w*x*y for w,x,y in zip(ws,xs,ys));dt=S0v*Sxx-Sx*Sx
 return (Sxx*Sy-Sx*Sxy)/dt,(S0v*Sxy-Sx*Sy)/dt
def vsag():
 sok=int(all(hashlib.sha256(lb.encode()).hexdigest()[:16]==eh for lb,eh in RS));cl=[];cok=1;agg=[[0,0,0,0] for _ in range(7)]
 for row in SH:
  ri,si,st,N_,e13,v13,f13,e12,v12,f12,v11,f11,e10,v10,f10,co,dt,sc2,comp,cf=row
  rg="A6_OPT" if ri==6 else f"A{ri}";sd="0x"+(RS[12][1] if ri==6 else RS[5+si if ri==5 else ri][1])
  cl.append(json.dumps({"shard":f"{rg}_s{si}","rung":rg,"masks":MS[ri],"seed":sd,"start_tid":st,"end_tid":st+N_,"N":N_,"eq13":e13,"vis13":v13,"f13":f13,"eq12":e12,"vis12":v12,"f12":f12,"vis11":v11,"f11":f11,"eq10":e10,"vis10":v10,"f10":f10,"cores":co,"dist_tids":dt,"sum_c2":sc2,"completed_fixed_N":comp,"cap_fails":cf},separators=(",",":")))
  if comp!=1 or cf!=0: cok=0
  for j,v in enumerate((N_,co,dt,sc2)): agg[ri][j]+=v
 dok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);ys=[];ses=[];xs=[];mre=0.0
 for ri in range(7):
  N_,c,dt,sc2=agg[ri];ey,ese,eN,ec,edt,esc2=EXR[ri]
  if (N_,c,dt,sc2)!=(eN,ec,edt,esc2): mre=999.0
  y=math.log2(N_/c);se=math.sqrt(sc2)/(c*math.log(2.0));mre=max(mre,abs(y-ey),abs(se-ese));xs.append(XEX[ri]);ys.append(y);ses.append(se)
 ws=[1.0/(s*s) for s in ses];al,bt=wls(xs,ys,ws);chi2=sum(w*(y-(al+bt*x))**2 for w,x,y in zip(ws,xs,ys))
 a5,b5=wls(xs[:-1],ys[:-1],ws[:-1]);a6m=ys[6]-(a5+b5*xs[6])
 mu=0.8823;ve=(231353.0-8823.0*0.8823)/9999.0;lg=math.log(80.0);s3cp=-math.log2(mu-(math.sqrt(2*ve*lg/1e4)+7*64*lg/29997.0))
 return (len(SH) if (sok and cok and dok and mre<1e-8) else 0),round(mre,12),round(a6m,4),round(chi2,4),round(s3cp,6),round(abs(s3cp-0.563048),12)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)));s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f13,e12,r12,f12,pok=lmc(s64,128);r5n,r5b,fk4,fk8=lr5(s64,64)
  if idx==0:
   sv,mre,bt,c2,ucl,ge=vsag();pw=sum(vwit(w) for w in PMW)
   obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"f12_k4_pass":f12,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pok,"shards_verified":sv,"max_rate_err":mre,"a6_oos_miss_b":bt,"h4_chi2_recomp":c2,"s3_eb975_ucl_b":ucl,"s3_eb975_err":ge,"partial_wits_ok":pw}
  else: obs={"mini_tids":128,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"eq12_roots":r12,"f12_k4_pass":f12,"swar_dfs_parity_ok":pok,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
