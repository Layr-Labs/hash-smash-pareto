import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;F4=0xFFFF
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
RCA,RCE,RW16,W15,W14=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3B67F581,0x8DF482E9
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0x6020000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF4043998,0xBFFD843F,0x7FC43F80
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x201C2000,0x20140000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
CG0M,CG0V,CG2M,CG2V,CG4M=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
ESHA="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";XEX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1fv*BV7OjH{B6i8qD$VOAwMCTFf+{4~7Q^pw-47cgp2|!scV&e!$P4oa(Jb7=_<Iw%TwFx9v;BRI_QaF2@Is6jj)tO{S)=H}ulrXxaH3MQ(vgdjLU$J+eQ_@r+HC$Hfk7oXtXP%mIYE$x$5JzGFY>Ix1r!bL&Th8<<y1GWOkXevaqZf~qtf(ETW~I>nP&af!G&s+G!sP}Mw#<)eDUu_Z<L6J8le)CMXBZS+GM^3&s)JadKMvo^UJECsiEvWK!ZUd?2Mx#;-0X3$|oT3t(?zfOr?L1>UP@n5W{<};F0T=kePeZb^89I&+3cdqILAORB(bCZy380>q(2#{ZoVBT5#dA9QU9Sb0_KQiY@VP~Y*ZgVMjw-z$aa;VT;k1to+4z~V)3+W-zZe$?unkY67)ZfTcSZIhE>y57qhPM3ns?MKH=*f=vQ#u|lW91{F(G>w2Z<D|j6$v?UWY`a>KNp+E7q&~|y#J>y?th^#M&o`?sv~=gJfO@T6``@`55|u=X`s#u>`?n_ixb1#0ek(IlZTRF{mE-U85|dhGqIX7gF>FthSu1`)>U&9%InIjr2yRv*68s9YcAtJ3d!`FUdt<f_CXQ|AU5GOVN^O_-3aV}H3`u3QryOMKb{eDj9Z;~ng|crXNqRkXE`5?r9UaD4ok$dvf{zcf+q-s4IGxQos!B~GH`<icBUYKShP$#p`LTtHf8~kch)Iw&zNyNmx6>q2O5hnuq;igJyJ}~8lHe5F!)BtI#h+a=26xoc*iZXR8Bpl7;1bMTv~crVmpM&XPVSQbRug&UmX<Ka+1={$777oIKrv>5Txe$^(Yu4zgM4Hyj<QARc&C9BM-NBGn5P=+-4n3tNN&`VdRJ@n&K7b?}2t+QqqoQ0{OPQ5NOUS16_rMR3UhM${16R0p-{f1Rd%*Drk`4?>%d9pcrzjx{}j$ww(BhJn-d77qndVQP>j%QwYyLNs|oNZo=w2gCrP(P#O3&<YPKH2yI-i51tNjwDZT#CBPz0-}XO8OJ(k_KA>#wOTO@XMAQ;8-tsqhgL^fNrx@02P#kG{88fpLAJ^wJLJIJ=Xa+Fsuu+#WkCzfNAVh~zY-dyB88jr6vt0ZNc8+U&dev`=j+_BgF+75RCYb@m`Ji-&{LQ6f7uN&~%aQ`Fy3IbY^2K@3yajc;xu|!?A?@`bqdh|^1iV?30x+hZg3`?$_l)#I`nnFFzFtY{-O1B-FsEd^s`yTbVyoTTu8~V!5D>`<S&k4c;Ejopo%he73>Z;p`dns2F4%{|14?#hg>ShdlVqwW_>r>kqFa?9qM?VzXCWi3hn$u{S=GQ?2B-#1g(>VCJB?mW7&4mZ!s3=X?{ls6E`jlQ!H7oTD(x<DJ6QJiHn6IGfPcH?l_JFf(`#3J`^B&530-i821R==J}RnzYKY+?58;YaP&6Qy{&YllGm3usda#z)il{hi)dj)W3}Rpqr=WBgM4a&|3Coe{9K&?46!4`!HtJ&@)$0-q3iuKcb6zjl87Z}Phw{p^)=c#eDyQ1j<-h>wj75%6%K42Zv^_j*TOXC~=ruh6nCB;cu%jZ&X8bA4O}lEDDFi6jV~5Xx$8CeTJ~C|O0iHBbfUupfB=8p&spuDm<g91ThSyyRCzFwbx4y00o_jk&o{VO@oEL%pc5BD7AGon(P@p9oB$_vxpoju`ar;fgJzCcKS5@_V3~j(Zski3@kWxC?_eZ{+<4~~}B$Cza8^lJNRPu~w5S9N3#>eMs@*%*Xox{frkuTPFnczZhM=J(chxbzYi?9&-MW*@zfns=q6-`D}w#HepVWGN!N7^`9Bl0NkU$Te(x59t2j1MhO<8I^t#&0U<O+LNCdH>47uT2`yHBeDJjFy&SZqaH39LO(lA4Sz5M?xKK$nD(s{<QA6!zZ4Wa~Tr(x!m44ZXc{B%JFoT?SnW=qDBy~uyS#ui7;EFz~sX|QLPqNA`V!rfwq%%tNw7a*Dw?#EFbC%eM4lnEY;7Z)B~@f!$&ug1lHVNgG14yS?B8Pr-yy~gv=e_6nId1A0AJLV>D?BEHGcs85S=1*}W-u!2}eZXTM=A3jfl&fA5EN*HB0a<MhrA4&r(#E+p!NWS8KYivHQ$;1u{1KXJrA`9Rb)y|VsGJweY-3gx-sgNINznZA2bXU*;dN!&N!If}UTsxkaw5i!q-{k5}T{Xfwv&11xuoJd&JbsrJ0mSc-^=TtQKzVI^}0Gj7;bhd{KWz&jZs;>u&vk}qS$WNLRhx2+uyk!!mQo;_iQ@}n@0B0%Sk2G_?`$&|Pjn~Lsi02s|s8_PetTE><7nW2;Wn90vR|i8BqH#V$Q2PO?A$swe8r4=g`Ne|d{gj-gz_|>^v7@b7kV~pAqVb1v;S6jh{yr(La~+RYo?9Y=IdyVlz(4=^Rx~jt2`DpQQsi+D8KlOL%N>_W(qkcp1R2jMDn{Ep4DtSY+n&PLrx#o*klajiNp?c;add60KuOj6%4v!xi5VdUdEQE^XE?$!06|9ZP}`XNACK6CVH|tm#@S+%zutLJ^WcWB6diAclUE2zDgAlgymGqBAwWcZe<H6{s^yRlGS(fG77p+Cnw9x}dE(d3vwI*K9h`$JWwNn7fE~a1x989^$u&O0?~B5{QnR=v?#~qg&k?nJd2IAc=45GIK%Y8-7BePaK`8(LfykCqq`HE000F-c$|e8+&(;}jvBYQl0ssI200dcD"));_nw=_B[0];_o=1;RDW=(D9,D10,D11,D12,D13)
PMW=[(v[:8],(0,0,0,0,42238192,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,(42238192+D4)&M)+v[15:19]+tuple((v[10+j]+RDW[j])&M for j in range(5))+((W14+D14)&M,(W15+D15)&M)) for v in (struct.unpack_from("<19I",_B,_o+76*i) for i in range(_nw))];_o+=76*_nw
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
 S4,WL,WR=wit;L=R=S4
 for r in range(4,16): L=stp(L,WL[r],K[r]);R=stp(R,WR[r],K[r])
 L=stp(L,RW16,K[16]);R=stp(R,(RW16+D)&M,K[16])
 if not (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and (L[0]&CXA)==CXA and (L[1]&CXA)==CXA and (L[1]&CG0M)==CG0V and (L[4]&CME)==CVE and (L[5]&CG2M)==CG2V and (R[7]&CG4M)==CG4M and (L[2]&M19)==A1 and (R[2]&M19)==A2 and (L[2]^R[2])==M19 and (L[3]^R[3])==D and (L[5]^R[5])==M20 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M)==DE18 and ((L[0]-RW16)&M)==RCA and ((L[4]-RW16)&M)==RCE): return 0
 y12=(d0a(WL[12],D12)+D11)&M
 return int(((d0a(WL[13],D13)+D12)&0x7E)==0 and any(((y12+im)&0xF)==0 for im in IMG))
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
  A15=(w0&M&~(CXA|CG0M))|(CXA|CG0V);db=((w0>>32)&M)&~M19;gb=(w1&M&~(M20|CG2M))|CG2V;hb=((w1>>32)&M)&~ME19;ER13=(w2&M)|CG4M;AL13=(w2>>32)&M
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
 for S4,WL,WR in PMW:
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
 mu=0.7841;ve=(207383.0-7841.0*0.7841)/9999.0;lg=math.log(80.0);s3cp=-math.log2(mu-(math.sqrt(2*ve*lg/1e4)+7*64*lg/29997.0))
 return (len(SH) if (sok and cok and dok and mre<1e-8) else 0),round(mre,12),round(a6m,4),round(chi2,4),round(s3cp,6),round(abs(s3cp-0.771405),12)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)));s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f13,e12,r12,f12,pok=lmc(s64,64);r5n,r5b,fk4,fk8=lr5(s64,64)
  if idx==0:
   sv,mre,bt,c2,ucl,ge=vsag();pw=sum(vwit(w) for w in PMW)
   obs={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"f12_k4_pass":f12,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pok,"shards_verified":sv,"max_rate_err":mre,"a6_oos_miss_b":bt,"h4_chi2_recomp":c2,"s3_eb975_ucl_b":ucl,"s3_eb975_err":ge,"partial_wits_ok":pw}
  else: obs={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"eq12_roots":r12,"f12_k4_pass":f12,"swar_dfs_parity_ok":pok,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
