import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;W6,CA,CE,W5,W4_,W4=0x9ED25B84,0xB4D133C,0x8AA5001A,0x3F397EAB,0xEA045BA5,0xA1004F89
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200;DN=549755813888.0
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RW=(0x4001843F,0xC03B998,0xFFE03000,0x1F59E2C,0x7CFC3E80);D4_,D5,D4=0xA020000,0xEEFFE000,0x8303C180
KB=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);KC=tuple(W5^sum(KB[k] for k in range(6) if (j>>k)&1) for j in range(64))
RG,WP,LM,KF=10265005602685781131701256192,65536,23838.988266066593,10;BH=(8192.0*202752.0*0.125)/(1<<128);ES="92796e237334e17a02634bd4845d2e24db0a3e188f85f53f716b8d5fde86e5f0"
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa6aWAK|L5!p;1GWf(Om#DIlMpyy-)Bf_&<NSVCv{00bN!<g16{r&UpeM`{+?i7MSQpNUQz1L^MR4jujZgFrICK=}QrI6#=q(b2@k2HGHW@oy|04eA`Nc_ziaHb1LRmSqz-del!kb#$l|QRl{FI_ZWgCmUp#|YzDuwIlD@b2uMLA5{It`l)4lL9uu|_osoFaK^O_kP}<cVIA_uP3akh|FuneZe2Lmpl-=<d_h!okSBvodx2}_)izTUl(n3;_{B(a;vWrP6kFHM-h~pawOM|#7oE5x#;B3=b#nHDz9jlG_kGt_bGuLW-WANAUs_z)-H!i*opI?H0JVOa%I@dSJyZ>GgAMK_j7>$u8+kGv^#}*E;)B4^4sdQCbg3mT0f=T9?5q&>R)uhd)3j+nUD(|i;G;++1>Sh#!mk2H$3k_0aL6mKpo1^R@vj53d0^`rz=x^E6=JgW~m3-|T>DD;DdmgwLV4Q#&fOtXDJAC6;RbX3lL{034v~eM44rD@Y;STA!W3s@Cd1%bdh%uaiP42X@hPbl#*o!}j)?Y<~)iR@%lNpx2#|=2&Y|1r{u(J#$3><(YROsVnFresu5cq-?P0*RJ5Gih$#$FG;UkqIde_U(S_2dJX9Hgh13>+?F`lhoHz8*ndmNBEd5{h(5zT`ePA)V`yx|ol@O@;ez7dVa~uf*>yDDwYRpE!~L&4>YR+5TKWd?4x-fPx!(q*S?dtu?5ZC^*GokSinMU?Kbi1^pA4w4+?dAUBIaWr5M2eMJd{LMM+?^F%Y~rkrDljC|h~G_XJX#jD*jyyzM;W0$ebLG6zKIOqLE_{2Iw0~RjjtjSj}L_@uj$x5v$dOI}#IFLt6wOfD4H|q)w;3#v<C5%OCl^NrZ&j~b`3>w}BqDKn7-bNvvA{-&*AMt;poPP>#_<+y{5cq3BYHp_vn~vlzfu<ziI!TZY@QcbIN@*WqjhOJ#AyhR5CxjX&Uf;>ajh!o}?T+hO6PJpZ=E^{S$YK}AY<-sa{^(5yGbalRyD+RpfdcQFm3si-9##icX8XtGPF9Zc!qRq($5}b)EVg4%e7`H-pdh1|K(3l~J<xfWHu%{VO0DSjc(2D>(H=mAsqrxZW%xn(_9s(z<y0Tzkerjsb5s^GYoHj;F4h%eW=!aI&PO<q5(eJOVt)zqFYAWuI#0J1@uvjCCb;MONLKg(=xOaO;NW5#(mJ|BrbnSmK~U|YElD4-{Z*T2i3eDFcTjr(&xlrj&DoJcK!-1Xm?JQu8$Uve5z4<tuHGf9hLily#>5B4L%%KiF+uZ`A-}lAyb-`y(#!QSxxxORdpMd_7jtfS**Xg9X6wEY=?L3fe8A<7MCKOn`U9Ufpu-$%xI4~y4a;3T4mM-5IK(B05}y2F({^o*BhD7J;Pc2R!&$p;X=l?1Fc0EIB4B<hjp>Buy0MCr*s0SKGytE=!~N>>wZ5hWgQ_jzF+eSi|CAXId_75JQXzU+obh1&{pIzvS+zWg;jrH!%8se_x-UfIr^Lg^dguj_Nx&K;#C@Wgf!Y5zH!_bHC+@>(a4YdPi4r>^bzpHU`mSRh0`~Fr#tol+%HKMj<w0;b$vdv(oKA6_2?$gkUV7(OZNhN#x&<$cybZ=xwVbENu&6^3E}2doA7sVb@CIgfTh^<e)5?@RHt*NMM0$22^2uKrQ7OYgrAUL$Od~R4z*@7Vf4vBFw-OhT1#(jvJJMRKLzykgSsxA@<om@W=F%bziM=ftNWl5kacFD^>D9m356%nN^z<`vGcAXudtePh{cINY#%>eJ7p+Ud0P;K(%RJv1h#5NrH=UZl(>V<4BBv$!Z_IsSn^<@}i_!u3KZm2eE2fMxEeA0<D1Z+YkRtA2BC+t=y~!_lk}60j<y65kk6W4GUHjftG|OhCx5sq4>{%8Uq7tnKpU0+2wd0?!?HVf@ZuUWLZ<T>5u(?(|WfgJ_F?lUgoT(?i2F*D@zp0qPSe95Bqz_ehAnuNjh%PkzlPY^0f?m9HcFtP3zhOwlw$4o04h*wd?1+g4*VxZR>KGPGbh?Qj+`QBEMqMT2K{cyGW2y?XoM3>4B8g+zvqhKxzJsKA<3-HH&LHe@B1lHl7I5?k(z;*sMxa@29a52(e65(je!+Ynp2;{{?q2-Mg3O+yL3QgTuG0?k@?U+!#3!ff!!87<e^dSh?Ebp(gIR(FI;}$nZjK3j^kRonR(%>|0H5&buD(o=ebQf$b-lNc>iP+#s1;%Qt`-u2sTq7XuOlyS8sF|9%~>wAhKtaXPjqSnd}}bGIi{)ujeCT!RVU$45k<=rkgJSh{7fK9E$%u<M6HUJh)67a*~t-e-rs0=RD?oE?F)mw{5WCEJb{;k%lWslHX(g|zYTT^*&&a(W26HLMOHu!H1B#fQ2GFHZWK5xOP)fYog$UN+etJ1ZGBUMT~L?fOxd(v@RH!6b15WJrwNGC_{sCNz3@b7&Lq1F#du$hN(eIu>w$pBhEFC2OyI@q7QWV{hct6P_Lc6s$`F5hZw>Ua6gLHsGgw!MX72Jmh$}DXj3(#5vt{!72Q8w*3SR_w_qoc%k#)(O<2r{@V6+~%DtsEuGLhMSP;BoEoa9?Jo=(S9<n*Q<v0Pk>e+Rw1d9y#adoPT%NnOfldd^Mi0)ls2Y$#Mr9f`XfB;!yu@gsg&w@ARjywYPz3K0-AzMKGSSTMm-nae2u%P#yXGH$0YgMq0#)9cd-YgUqy8Bz;F|HwgRbksYvAyOHWWjY9puxiX~WK6#-*63gaL>3*vy=2b@+%5jP9~D*sE=wJ*_TLQh7YNX?UA4)BRIAmHC?{E!$;_^U)3Ju!%C5d=SQq$ZQ3v|B>F_)ghPpp6c$6BtI_uKobe#T!`R9fBTNX5NKdDbo5QY=*daBk^LS3u@qv;IY%8mGizE6y{?Tc17j60}7P&+N80OaaTiWE7V$LBo$La~jXwUqJq&5SEd8`y^j0TGzh%F^|M;m>$7JwQhicGju@?tKi`1B_swj@aY50C(}rc+p8epC&AgzUN55H2;|C(KE>NvJYG7`F@BS_fy+ZW>MjQ^OBJnx09gT296$afdh?V0{f%?vapB{eNWvJK5}e4W~bH}tDT7pLQMfpn~OU<1ylj{8nNt{?hlttzcWG62ZzX?F$XqGm7B<XG~?=j6%|;Cr8Pp%ITj>&TN<VarVgpXZ)oR@1}L_QLjy0G<I#<6N9R%?w5m+o!G+GU8bP~ZvO=t@hS7C+=KT5?G77q7!uWV;H+(4Cc7258)}UHujAS|l^G+HufusHhPq|7-rU*&DvjxytFlWu658I1^81nPN!%Z~AvC-4iJ~3Y%(L*Ea+EARgFDEiTy=U5Mn;}_1Vd=q2I_*sN<a<slQ9pZ>urXPvaM^WI17hEAucd6Pr|Y0}gYP_LtEp-V{V-+ms1#2iKUQ#je_ii?^yv!$Vmp7=#f?}*)9R^rV`Qdc49dAHo6wxOg+^o;h#Cj5ulYCSPV+Yq$>mFE5<;5!Me<>eA8}5K1J;ACr32|4=m9gw1C0V7+H@;3R03AM;PWzB@>wEwYHUU_^;1cXDV&8N={c%MFg}Z}Z;ox*lO&Tcii%`^#ycvVz#mAxOc{*QtWlIp0=rp#1C`uBHN$>?VP8?JLR?82FVf&jYW1e0m#a@2yQ{tVRXg-Q<l>%CK#6C&Gru8^4blmztm~Y5W>Gzte7KrPOZB)M`eR$dxPFM-A$+TkiwQN(ou69-Xx>VZUBJBFPqEAF-Pu28<*eSKX!<{Lk&1xf6=zMXLpcYY-cdzuCTHk5&G4zu0m$a=<Uo>oL>Rus%9zAfAZBX7U@}C@c`_Bh*gO3Vq_=VR{fe8lf-pG^8PLRZiQIM5w7QI!e1}@p=@k)goXqGGx7que;x3joH?zw}jLd8h^;O`ps?P7{_dd3na5=o>4wSJ(X=SYuzGZZiO_UArk?G+d!V!L!u#ukU(9hR{%;c&*t&?w?TbZg<{;ZP=$aywcmUe_&4k*smsC%du5auX%*IY8&HY_)~B_bFrZg4?`5HO*6QT{zF4`O}y&SQ|u_GDO|i#5Z2Xcz9vgh&K`20XJFko&D-XvlRgSqkY^rpaKh)hF55SOkvGIguU~)M#e||KcD?ZQOgoZg8>wQ!OITpU5+Dgi=6*m}Z#^-ZpR)eAS4~FGu!?pYjn%YVb^>)*t15KzrZt!|PE)Azy9NA<(9)U6wr`pJYxHFOUO(*D(ZI_l~g6j5@=Av?mOC?Jy8*c~kBzj`Rt+u;Fw7#$CGJ8$Zu`+G+%?ObNYE(ji|-W07OsCvCz-G2^IO_n{Bz6$4dhmN%C7@QDHax<drAk;5rJ%#spsU?Zq!g@-Wgr(b}glb;Bs=dwe=x=hQ1>mEnEQ*v1=*X=FnON>TpWHWZ=%ULhL*d(Q3#bf*tZ6|K1vT$2oube!KZG)zcesbfzjt-YX$9-2Z=hs8E8$e}~%Q~}-V)k)(I0sYd!L5v1YUAg$7bJa!i^7ig&FTOD;tn0fZd|zpv#9XuAHxN5m2d%0)as{W+eENvsS|Q#zO1(nQfXs$5<nNieabRsJ0$O=*zK8D8=`+7#9VBB-8D2Z?#JI;+qkL+Rg~_n({4GbC@xqV=Slm4UO|Vg2PEV9ADUKk)n^f)2AEZ5r_b#uOvn%T&h!{gCS1P3`E2aWO%rSphd(GK-j}^uaNbq3L2KVn?Kg(xdR61GJ8Ky`a=mOL0}Mx8TbFEmk4L_eqGx^SyUBxBFSDfIFQB7_@?VNUyPNdhT;yTT><}|P%^KA>$iy2xUG$nL3oU;@iijkY%L@8h^g;l~Yc=_@TlRfrTHaGcL!=r>7B+#Ott2G=Iuw1b8BugJcyrKf&zGuzVLftt?+GI19wu{HFEwPw3*pJl00000!owTl+K>Id00HeCfFS??UKJ@NvBYQl0ssI200dcD"));o=0;pc=[];U=struct.unpack_from;H=hashlib.sha256;R=round;A6,E6=(CA+W6)&M,(CE+W6)&M
for cf,m_ in zip("IHBHHBB",(4,2,1,2,2,1,1)):pc.append(U(f"<288{cf}",_B,o));o+=288*m_
DT,RL,RH,S3,R4,F5,E0=pc;TD=[];pk=None;pt=0
for i in range(288):
 co=i//96;j=i%96;sh=j//6 if j<48 else 8+(j-48)//8
 if (co,sh)!=pk:pk=(co,sh);pt=0
 pt+=DT[i];TD.append((co,sh,pt,R((3320896+RL[i]+(RH[i]<<16))/202752.,8),108934+S3[i],1646+R4[i],189+F5[i],174+E0[i]))
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RW[j])&M for j in range(5)]) for v in (U("<20I",_B,o+80*i) for i in range(6))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def st(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(s,w,r):a1,a,b,c,e1,e,f,g=s;t1=(a1-S0(a)-mj(a,b,c))&M;return(a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-ch(e,f,g)-K[r]-w)&M)
_pm=lambda x:sum((((s0(x)>>b)&1)<<k) for k,b in enumerate((13,24,28)))|sum((((s1(x)>>b)&1)<<(3+k)) for k,b in enumerate((12,14,21)))
_pr=lambda x:bin(x).count("1")&1;R6=range(64);TG=_pm(W6);P0=sum(1<<(30*a) for a in R6 if not _pr(a&TG));N0=sum(1<<(30*a) for a in R6 if _pr(a&TG))
AM=(1<<1920)-1;PM=tuple(sum(0x3FFFFFFF<<(30*a) for a in R6 if not _pr(a&_pm(1<<b))) for b in range(32));NM=tuple(AM^m for m in PM)
def _gt():
 T=[]
 for b in range(32):
  ma,me,ve=(XA>>b)&1,(ME>>b)&1,(VE>>b)&1;tb=[]
  for q in range(4):
   c0,c1=q>>1,q&1;ps=[]
   for s in range(4):
    a0,e0=c0+(s>>1),c1+(s&1);a1,e1=a0+1,e0+1
    ps.append(((((a0>>1)<<1)|(e0>>1)) if (not ma or (a0&1)==ma) and (not me or (e0&1)==ve) else -1,(((a1>>1)<<1)|(e1>>1)) if (not ma or (a1&1)==ma) and (not me or (e1&1)==ve) else -1))
   tb.append(tuple(ps))
  T.append(tuple(tb))
 return tuple(T)
GT=_gt()
def _hs(v):
 for s in (960,480,240,120,60,30):v=(v&((1<<s)-1))+(v>>s)
 return v
def s4c(ca,ce):
 p=[P0,P0,P0,P0,0];n=[N0,N0,N0,N0,0]
 for i in range(31,-1,-1):
  rr_=GT[i][(((ca>>i)&1)<<1)|((ce>>i)&1)];pm,nm=PM[i],NM[i]
  sp=[(x&pm)|(y&nm) for x,y in zip(p,n)];sn=[(y&pm)|(x&nm) for x,y in zip(p,n)]
  p=[p[a]+sp[b] for a,b in rr_]+[0];n=[n[a]+sn[b] for a,b in rr_]+[0]
 return (_hs(p[0])-_hs(n[0]))>>6
KS="i,c,sh,seed,tid,rng,R2,st3,r40,f25,e1,e0".split(",");JD=lambda o:json.dumps(o,separators=(",",":"))
def rl(ci):
 co,sh,td,rc,s3,r4,f5,e0=TD[ci];r2=(0x202612262A560000+(ci+1)*0x9E3779B97F4A7C15)&N
 sd=f"0x{0x2026122640150001+(co<<40)+(sh<<32):016x}";rp=f"0x{r2:016x}"
 return JD(dict(zip(KS,(ci,f"U{co}",sh,sd,td,rp,rc,s3,r4,f5,r4-e0,e0)))),r4/DN,rc,co,sh,td,rp
def ev():
 sn=set();sr=set();pv=(-1,-1);ok=1;gr=[[],[],[]];ap=[];ar=[];cl=[]
 mn=lambda a:sum(a)/len(a);vr=lambda a,m:sum((x-m)**2 for x in a)/(len(a)-1)
 for ci in range(288):
  c,p2,rc,co,sh,td,rp=rl(ci);cl.append(c)
  if (co,sh)<pv or (co,sh,td) in sn or rp in sr:ok=0
  pv=(co,sh);sn.add((co,sh,td));sr.add(rp);ap.append(p2);ar.append(rc);gr[co].append(rc*p2)
 if [len(g) for g in gr]!=[96,96,96]:ok=0
 pd=int(H(("\n".join(cl)+"\n").encode()).hexdigest()==ES);pk=288 if pd else 0
 lg,ln,xp,sq=math.lgamma,math.log,math.exp,math.sqrt
 bs=[[-ln(x)/ln(2) for x in g] for g in gr];gm=mn(bs[0]+bs[1]+bs[2]);ms=[mn(g) for g in bs]
 aF=(sum(96*(m-gm)**2 for m in ms)/2)/(sum(sum((x-m)**2 for x in g) for g,m in zip(bs,ms))/285)
 d_=1.652913*sq((vr(bs[0],ms[0])+vr(bs[2],ms[2]))/96);ts=max(abs(ms[2]-ms[0]-d_),abs(ms[2]-ms[0]+d_))
 fc=RG*WP*BH;gs=[1-xp(-fc*r*p) for r,p in zip(ar,ap)];L_=lambda q:1-xp(-LM*q)-5e-5
 def _bl(ys,ks,al):
  s=sorted(ys);n=len(ys);ak=al/len(ks);t=p=0.;g=lg(n+1)
  for k in ks:
   lo,hi=0.,1.
   for _ in range(60):
    m=.5*(lo+hi);l1,l2=ln(1-m),ln(m)
    if sum(xp(g-lg(i+1)-lg(n-i+1)+i*l1+(n-i)*l2) for i in range(k))<ak:lo=m
    else:hi=m
   yk=s[k-1];t+=.5*(lo+hi)*(yk-p);p=yk
  return t
 K16=(1,3,7,14,24,38,56,78,104,132,160,188,214,238,258,272);K10=(1,3,7,13,22,34,48,62,76,86)
 b16,o99,s10,u2_=L_(_bl(gs,K16,.01/KF)),L_(_bl(gs,K16,.01)),L_(sum(_bl(gs[96*c:96*(c+1)],K10,.01/3) for c in range(3))/3),L_(_bl(gs[192:],K10,.01))
 os1=L_(((.01/KF)**(1/288))*min(gs));mr,mp=mn(ar),mn(ap);cs=L_(1-xp(-fc*(mr*mp-sq(vr(ar,mr)*vr(ap,mp)))))
 return pk,pd,ok,R(aF,4),R(ts,6),R(b16,6),R(o99,6),R(s10,6),R(u2_,6),R(os1,6),R(cs,6),ar
def k6(L,R_):
 v6=t2=0
 for w_ in KC:
  l6=st(*L,w_,K[15]);r6=st(*R_,(w_+D5)&M,K[15])
  if l6[0]==r6[0] and (l6[0]&XA)==XA and (l6[4]^r6[4])==M0:
   l7=st(*l6,0,K[16]);r7=st(*r6,D,K[16])
   if l7[0]==r7[0] and l7[4]==r7[4]:v6+=1;t2+=s4c(l7[0],l7[4])
 return v6,t2
def rk6(ar):
 mv=64;mx=0.;ok=0
 for px,s4,w7_,w9_ in LC:
  wl=[0]*4+[W4,1431655765,0]+w7_+[W4_,W5];wr=[0]*4+[(W4+D4)&M]+w9_+[(W4_+D4_)&M,(W5+D5)&M];L=R_=tuple(s4)
  for r in range(4,15):L=st(*L,wl[r],K[r]);R_=st(*R_,wr[r],K[r])
  v6,t2=k6(L,R_);mv=min(mv,v6);re=abs(t2/202752.-ar[px])/ar[px];mx=max(mx,re);ok+=int(v6==64 and re<1e-6)
 return ok,mv,R(mx,6)
def lv(shx,td):
 u=U("<7I",H(bytes.fromhex(shx)+b"r40-h6-live-s17"+struct.pack(">Q",td)).digest())
 A5=(u[0]&~(XA|G0)&M)|(XA|V0);db=u[1]&~M9&M;gb=(u[2]&~(M0|G2)&M)|V2;hb=u[3]&~N9&M;er=u[4]|G4
 L7=(A6,A5,db|A1,u[5],E6,gb|E1,hb|N9,(er+DE)&M);R7=(A6,A5,db|A2,u[5]^D,E6,gb|E2,hb,er)
 sL=st(*L7,u[6],K[17]);sR=st(*R7,u[6],K[17]);v6,t2=k6(bk(bk(L7,W6,16),W5,15),bk(bk(R7,(W6+D)&M,16),(W5+D5)&M,15))
 return v6,R(t2/202752.,4),int(((sL[0]-sR[0])&M)==D and sL[4]==sR[4])
def main():
 rq=json.loads(sys.stdin.read());ot=[]
 for it in rq.get("trials",[]):
  ix=int(it["trial"]);sd=int.from_bytes(H(f"{it['seed']}:{ix}".encode()).digest()[:8],"little")
  if ix==0:
   pk,pd,ok,af,ts,b16,o99,s10,u2_,os1,cs,ar=ev();rc,mv,mx=rk6(ar)
   ob={"prov_ok":pk,"panel_digest_ok":pd,"order_ok":ok,"anova_f":af,"tost90_max_b":ts,"bonf10_beta16_1f":b16,"beta16_99_1f":o99,"strat_beta_99_1f":s10,"u2_beta_99_1f":u2_,"bonf10_os_1f":os1,"cs_floor_1f":cs,"recomp_cores_ok":rc,"recomp_valid64_min":mv,"recomp_r2q_rel_err":mx}
  else:
   ci=sd%288;c,p2,rc,co,sh,td,rp=rl(ci);v6,lr,r17=lv(it["seed"],ix)
   ob={"spot_core_idx":ci,"spot_cohort":co,"spot_row_ok":int(TD[ci][5]>0 and 14.<=rc<=22. and len(c)>110),"live_s17_valid64":v6,"live_s17_r2q_est":lr,"live_r17_det_ok":r17}
  ot.append({"trial":ix,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(JD({"schema_version":1,"trials":ot})+"\n")
if __name__=="__main__":main()
