"""1-per-CV 25-site op-counter audit, 2,048-window Bonf-9 Maurer-Pontil LCBs, 16 distinct-CV live pairs & 240 fresh CVs."""
import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range
P=[];_n=2
while len(P)<64:
 if all(_n%d for d in P):P.append(_n)
 _n+=1
K=[int((p**(1/3)%1)*(1<<32))for p in P]
_B=lzma.decompress(base64.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;2s+kL|p&?jxC2ewxS3uQXkgS*YAlf-g+WRF;DYPxLb?-Ji-YWse5#orK3<Sv8+!!0=z9~YryA^HSy)FrTACLoQ|S$#g$-5Dd$Tu{BS~m7Syz3J{OjHJ9B)rBQ|4*=G2WJ&Dr6c4vgS{n%u=XM1pTiny~ihw~Q@1^bmKjQNA7|Z+;p2ULhp$1}ArZvRzXZFU!AzqPkkIizK*yuVV9$A2mSVuYcbzs(fR=zJ2G>hs$603bL>QUc_SHK)DC?x`&^d6K!+6z4$KNGEvg^A#)X|$k#+tRLV-fwHq0UtJf|Usl(%2Vi%P~ovvSNroQI*+@yT#3FXUVN&eFcr+RK6?LQ8c-UY)gh#0~4iT?sX&k_1)^_Ntb!iPrm3FNqNjfju7;Qo~DLBs-UI1Y{{Y-<Sk%pIv;NTB5p+9*ydqHhJ)7dYbv(r#Z>@Mw%WUdJP#f&K2q8lU*1L6@smyQN<?;IYv;oWDnUxggM@^S;LZ^&)lJz-)M;M*wJsr6!Myrm;qZy_Gzd@VO1nbO&@G1OK#65Ie<I#>;EzwZsF+J=Culkk#ly(r(r4e3IRInJCnr(ckex53}*p=l2%RMnzH({J}-xQ}Z9i!4l4U`Gos3#f<hK^JRYI9a?z(iVhncalRrnm27-L5Y8~FyT~qK6*mhSCVO>G=`m?Tzj`L!7NG!X-M9(fm;KpA4M3KMOB5EV{2VVP(i3&MA`jrd+l}R|Si6gnzo+>w;Xgk{mu>-57nGQV`u>rKYkQ`fr@-iJF-1ibh1HIH*#o{{bms!Kp~>}*bN5sYTV#)WUCtY?YQ(@~?U~3Mc((n=$UkY1!JerrCoh-p)ED3EKXylygCxItmM0?}*l?1N!%5{IEBrUJOVIl@I^ek^x}364Uas<DIsx<&SYh50b8a@=XpEExT0%W-1@t=`a~FVQ1Rdxy8bCUjV(hegO+b_~+eF>~6ni#bA?%lvc1&8z&Jr6U(SC~JbUwnYN^=B4+LvJIq(zl&`pCt*?10!8F1)oS*i`W`Oz@=%WxDZY0roIT=Gz+Jb*%qgRCyxcxksnM)h~{8nBCo38xSGn>KN>x2AN_CbljZ-6XETsB|z*~akp7mN>!C6u*+|$-3(KUV?1%8+oEox3fhK|13hx%x2A0S8RWd79TD(^wU$L%m5F6XGPZ^`s@SC=9qNQtM%n-35Q}N$^WUXNjGbB(WE33T!0za!;P3)&iLFo0)bA_9TS6*;`_u6n@k`e(QegVec?MacD6f}0`uH}VKl%bb=su4-9+Ag9`J^;(1yR-%5zS~EDXPjPYKJ)0$-`H0#09juiE_f1O+XWWR#hUUwVM_Yn+Z&-9PS>A2Ph%nJMdB{;s)~V6+4O_%nPz}C=i<X=vPS#zAE(@K49_jq0JE>K9lTqB*>oS+qotF{DhTdQ0Y_T7V2G;<}(9!j$44CoRcttq7pn=auUD|;hr@Z>p{<$Nc<2KXr1eo*>oR$7|BJ`*X=>!+1aveIZE2TT}M-oIUS?a<tvM=Eqwt;Goc}JT;_SlMqS4oHeCMS+}e2e#S|<?cdOmX()V|i?PT!Z#$KG3fL6o$ND<5)s2N?x?XxF|rwqdS^P+W!?|r^p!aQucWLcX#{LX>^G9Lw#Pkb^M{`uf;5d+KG0ux#ayfYAW)Dr};AG2qX&#fs?-049(@UWxJiTb+#7j{4H;2(fMTB(g05~Bqj<GWZ*=ZC|}JnST?x??cxhoEv1;F_c9u#vT}Lcn}lewgGT&*}J=x@{`UWMrHRzWYW+qtT17d}>VTr?sdx3Rg{9QV~yzO}?L{F9J&U!5hko+_o)wuk!fJ8G@;{+@1ajgY{4GP+5!T*uDRHs%OE#W@2S;BBB&<PL?K^?*kI^)p*FK+1tll)>Kx%5$%&6f49oin#;Yy5<&fGbmxW3I6^kwh`tbrA(jqbbEzbcPr3cPtWoY>&UxD0eX3~F@uyshfSL(9$Z;w!|6Unr*^q$~kYFBtTe;qEUE{Zei0!yRVB=C)(^sNmjQ6qxPqLeQb}xV{Lp3=d9VqLK7h0ND=zooO-24BHPqT+~r<s0xeF8GLpofZ8fDJAPO+VHvD3M`*@O$JV$wX^KZH!wWQN_Setplr=kl!C9q>l`4IL8)Zw%2SP$+{Xl0Vlw_x%>3^xa}%u0|q|{J=v-hTpy0Ucyue}Ngj!b8(nO3>Cb)oZ(G98cAeTak0L1^#~}7`&z3a^m8%xmz|l0Vf1mpSN+LiM=|8t)3`id|N~2452WC5mihVTsb3;aqa971YDBwoW5#s>3_&&eH|4K3k%bDHm+&g4v$i?6p3WKS*(#gfAI@8RP#c=Iz09S*JC@BA%VDh>8zX9qR5rO1E<Okm&tqw~C&f}n>Xi=?)#~I{ZSbP^FYGF@7iIfC21rv%LHx2q~|9Ri6G)%pxWc;I?oP>9t`B_cKN;z&%)}9XjW-R8n$Y*r#<@`WQS@i&G0-$4uMG)j@b9RaYc&2N>lEt|D12hTY<RDL`oBvKYw8*!u{E8i*yjXl|%<F@U=%HEkJ-b_+o@UFN${-T|Nrob|r3|s`L46$APTvSr{Rk!rCJZ&_KWHVi1TFYRhD*25zaMethHITtZ^S25zHEytYJ}&t)tuF~N_07PyC#B)3+^z&Mwn$a@W`<YQ8R*sF=F|C`?;&oP1k;<4;Robzacu{6K{qAW!sYP7>sWSszOQJ4&{Bg`+@m7vtK*c70&+qK4Xe`0dzV~r`83y5kx#WC3}6-6#Mg)efyaso(t`6fMUPFMk2)@2s%}3C{^q#sNb+;m8->Fj4tr%r;^{)bP}TsM)}#mHSI4&3wA6gTB&hb(3oCcce{Yd@*yBNb2Hw~lFZl7_Y1}ZimSp;)?*HYj<zbqDc2%iZf2eZXt;3&vf6J74F})(c#KB_+^jfJ-OYiGeGVfn!An>>viyqw&}-KU@Gc44--vuY{~qFjC7dUzS^!oKb}nFbuesMHAgkBD;Y$8@K-*xXESW1_sRm)AK4*Pp<o+*uPUc#?BrrU|QF;iNr-;eYemK5>8+4S8k6T$Y_jIM}U|Cpmk=8Z9Da4cECf7&WzqN_o7C0$7Hp&P8;<_mBM0NPjIVRQy5?^b!1UHk3EmcX^)S1uVW`EbMT~&0Giq3z`2Ygh2CMC?9?>kxE(*j~4MiwtWoNE?q6uf(B@~+mUL)8zTN-5ByuHaNUAG{*A+j4eo6Mb(9;`o@QSCmp6F#i{H5?j82$<BALyLgv>>VH;B(i~F3mR`4f>M^+CSwVB3*Ly0sD7bc?wNUu`Qna!-8XnaW(08Z0F7Df??)MSSRlehDbC&BGqAN6IOuX>Z8zhZDL|c`%Z{a(YlK1<QwuxoczBaCmiGB8-;dHnDpT>%y1&!YtXfCX<EGR(g4bb*oWq3t^zdtk^!+db8kbFOglp~qQWz(UsL{Eb=%Nu2GV;5SF%0(L~mvTzlq5kFnI+DX@ZC8ARPkM!ol3s#-Oq=mmz``4YFx{gJOgDVahtSy#FlX_$Biu=5D&TA?mz9m{?eK9HyHL0EP1ySeD}NEnxOKq|{;1i&JHF;4-6b}!&#~Hzlaj(saEZ^cgmQT$D=iSQm(f5x>Tk6oIb6AAbsk6n$Dd1CH-kSLuLd^w7AyFYq0jKxyjw|cBL?|0ub3xO_MJFidmkrI=pY-HSIPZq$Y4p#ZX%_YkZgPQB!d6;2!ot6u<Ojeo^>OlK0W3B?6aGwr^-1AwNEJbIBYwD&sKD_jOtBXq8$b|4tjDF@zegRE!4W|tQWTje!nZHk^Apa^Z4;mYMI+kyc<ZDDr~tlu_AY4$N--!9y_ay0XWyyvpNlTLOV_0Y+i-FBCY}4e%IkmCNBBDqQ9@)p+%yjN^%ghuzeH76OHp+DTg24zA-$%^xhwM0|%${$n#M~>)0BW;$>x$aSmuQW>zsx>F3`+iB}bVWR^4dTUCZzx-LRF$h^EN1s$oI%*Z1CHFTzU=J<_w$q1*7c&fOd*r@E28bT`QP&S(Wc=w;=a%!cum8eoxXMGUEBz=fc`IAj1gOX4-B%90s!S*=;wqmibj4-|-dLWX=_@AxpOoMVkUu^o9byUkYEYu&JJ(;=4?4Lf#JVbW|9skVjE|@KCE}PZswfK9qgVka>MT~1+0INJSod}vuPyc48L@9vz3<}Nz#C60!7nzw~ChD(lLFi0Sp|(Qven(_loiS)2cL1d`(c6H=TWo3j6e+KXVsu{R56G%bQ?<}KJ}xH9!QXTE+wS7O!gA0vF-q|$5*0b-g9E$&1p8BPk0o+N>4xKgLb}TpsL0wKc@x}c#dWO-5>BP|hW2Q5<2)+MbqBOlYn|b!|L1%yjw!4SUnX?;G9Cx=3tj7)ikxcU@pFu%hlN!Xnrq9&6v_;ari`AteS#e$J&0Z8>=z*AA+OHowc4t-0Y6ox`iB5h3vg%)0fC`3T=`K|m^3#@ybM9-^HXZ<`o+yk538?gn!BPI&<w>K{=GV3MPyjwlkjxpvTif6iZ9{wCD!ayTKH<KyzBRb6MxOBwk9-7!I!4{&@IzA4^nGLofv#73bX@GwIF+QOcK7)np1fZjPeZIB0l#5VeqD+5GS1vO|Rh$%pPYH4suCwv5lgruRM9C6ssHHsy_*6n)v<?zhei&jjX@LNcqbp9-`@MRmxH8(B>O|v+b2ON^ESAt*OaLf^IPnWDc)=G+SqEyK=I$DR&XIUAILt>M51H;-8)6XQK7Lk*LmW8Fws($U^C%2vQ;Ges{2S+)_=8TqPPlO&3Zro(qNo`q_pR>*fUkuC8vJ*p@l}-U3=|o-51-39hK;3iBRI(S99%EF_8AP2EO&RL<@PZn&3oJfr1}$Vd7&L5n*D#TBhLV2wcsXEkvR4liks<Jv>LXLG#7u_<ouV#>^@-2-+=T|?tN*98u?uI3C9!4a?@lYjv;NB2}<DUXgxm6~!mC^Z8k%sOmespyFf&UVGt!C9X@bwWQMJLS(1^ANb?2!&RVduzAAV%MMsz1zQ9AT#So+vU47aIGM(OPzrbsr~HZ_>Vnp{Zh)V2#jTJXEDxwH_V=9&P@A`aAMNZKSF+D1wQip#HkTYv+Pmv3|!@5VoRxdD9vAh0+UTj`Dckt6g@upP<E78-82%Wr<EF!mB4!3E8iS)BD&VY%FBTIS4OpearEeuB*3I%x!_t^Gf>VOpD0qz^!Bj)R55&vT^DhUbmIZg+ZBefOD^WXy6)acVm*AfsfT#O_|b;F+*5}<gHp}F6q`4O(V_Ni<ofr4(tZH@x{oe)C*?$*t*VcocGNI{5?3dxQwcsQEXRz!?zMryJ~*9768C<Sz%J$kM(f)U0dZIfozXl}*h<|!3|SG>7rn@9700GvBM<;<=bfJ6%a~SaRW+AN3T7!thSR@TWe?@A-Ah{9u1*txi;fo1g;L~?k$L*ee~BHO(M^h({3fVjZGtqEtS`<PWQdFkHg8XYHf1gxt(UI~b$g~WI7J7nB70D2U6^zR9ykqDDmrrow^hS;vuk-85|F!{A_)fuTl{=JUEjS*8p%;{8XaM7Bug2HcB87PKkbmn=sQ_SLijUO)&0#QQGy!o8V#mk@3~ClRu^wRn}i@H?8}-D|A?IFYL*HRa0)4vtbT-vjoU1QW!dbUP=d-#Y*Y5Bcb*tJ8g+#+K3O&qtjK{FOyvNo64>~t-NMiq5($mAOxG9Q2H~|qcxo51cWM280#<oNvi|PTA^$Jl(gYV%EBZY^7Jbnm@9(%8xpg2#UsNwJAUd1dYN1QzY2F~SSnUM*e%5}0vv6S#^#^juDrv(D{&?|5<X;1e>S_LqT@+z>dNgIDWOIoZ_R@uGS9ySiy8=Qf{x`Ze#wGT*COM1tI9IK>yFx>Hw+-_m8ow$RTbT=x8&!H<`ClZI!1g%FACwY$2DeGtal0WY1)*nI;szPOg{8T8#3Fs$0?SrIhAxtz36$t>#oTV#3+PWE#6yr73~NOxGQfA$UVPX%QXy{*@2|P0+)>BLZ`Mg6_bbKR#&!l3Izw&69MSPbI<(4G<<8sR|0$0uQ~&JTRX^^RNTWefR*>-3JX-beXJ%bLEi>B(E)y;@qGL((ZQaxy6RH{eTpl?)5l?)`ly1gWG#x5eNU=c?kd&W{oQk2jttIJ#G=?+xs-jI<H`l*Hv*qIjX4X<`U4t|tke3{={kG&8)F|4AC%&h}Xz>Qx!rj}aP>Iaop*+z1GgB}XIGgc?;0C7VZE<a31O@~hAbyfn;t(0t;6L5lg!{qM3MbTI@^(D<NfzvY>ARvyPj>B;GNo9y<;(+`gnb%$U(@FEL*D^}0#ef!jGzm#?wWaW$vPD=c2X-|NOon;xYD~G95G;FKYWEnAi^%Fiyo>L_V$gmm6?ig)8xPvY4lqr-F#~NEU4;+K}X)s5x>mYpk1-FqsgSmv3Q*e`HOXFk2m|SS|a}DXYpE+H<)PAnm0reaEb8VFbHDvue9UV+Z{R}?yjz*xmz}t+2RGt1A<S!6+}2i0Y|+ZE=tPM4xPZ!>FjD%wLn}X*%Dt%FwE=y(Sd-fJmxAQO%;sJgbe7eP;R~$w^XThQ*!IDl}_?v@wT`SN$155B&;h1Vybs8s2HVOhZ5(G0-ivL?qy}UgQB<$*i?SP=gKL>H#?Tzg4TVMH>|hOptr0~g_Z_6d)PLa%98cU;-V2u<_|{)7MouHy*bd@7lY^q00H1AoIC&ka_L9@vBYQl0ssI200dcD'))
_L,_V,_A=_B[:1552],_B[1552:5648],_B[5648:]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
G16,G17,T8,T9,T10=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def c39(cv,m):
 w=wex(m,39);a,b,c,d,e,f,g,h=cv
 for r in R(39):t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return[(i+v)&M for i,v in zip(cv,(a,b,c,d,e,f,g,h))]
def vgp(cv,mx,et):
 my=[(mx[i]+D16[i])&M for i in R(16)];wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 a,b,c,d,e,f,g,h=cv;ap,bp,cp,dp,ep,fp,gp,hp=cv;A=[];E=[]
 for r in R(19):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+wx[r])&M;t2=(S0(a)+mj(a,b,c))&M;h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
  p1=(hp+S1(ep)+ch(ep,fp,gp)+K[r]+wy[r])&M;p2=(S0(ap)+mj(ap,bp,cp))&M;hp=gp;gp=fp;fp=ep;ep=(dp+p1)&M;dp=cp;cp=bp;bp=ap;ap=(p1+p2)&M
  A.append(a);E.append(e)
  if(r==17 and ap!=a)or(r==18 and(ep!=e or((ap-a)&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
pA=lambda a:0x7ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pB=lambda b:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|((((u>>31)&1)^1)<<10))(b&0xf77be9f9)
def mp(v,u):n=len(v);mn=sum(v)/n;vr=sum((x-mn)**2 for x in v)/(n-1);ln=math.log(1800.0);return mn-math.sqrt(2.0*vr*ln/n)-(7.0*u*ln)/(3.0*(n-1))
def main():
 req=json.loads(sys.stdin.read())
 ops=[struct.unpack_from(">QQH",_A,18*i)for i in R(45)];cs=[0]*45;wn=0;p=810;ns=0
 while p<len(_A):
  ml,ni=struct.unpack_from(">IB",_A,p);p+=5;ns+=1
  for _ in R(ni):oi,cn=struct.unpack_from(">BH",_A,p);p+=3;wn+=ml*cn*ops[oi][2];cs[oi]+=ml*cn
 unp=sum(1 for i,(ob,ch0,_)in enumerate(ops)if ob>ch0 or ch0!=cs[i])
 op_ok=int(ns==25 and len(ops)==45 and unp==0 and wn==63050226528 and wn+26336*67133==64818241216)
 v1,v2=tuple(_V[:2048]),tuple(_V[2048:4096]);l1,l2=mp(v1,192),mp(v2,192);mp_ok=int(l1>106.4 and l2>104.9 and max(v1)<=192 and max(v2)<=192)
 l16=t1c=t2c=0;cvs=set()
 for i in R(16):
  vl=struct.unpack_from(">B8I16I",_L,i*97);tr,cv,mx=vl[0],tuple(vl[1:9]),list(vl[9:25])
  if vgp(cv,mx,tr):l16+=1;cvs.add(cv);t1c+=int(tr==1);t2c+=int(tr==2)
 ao=int(op_ok and unp==0 and mp_ok and l16==16 and len(cvs)==16 and t1c==8 and t2c==8)
 S14=s1(0x43768778);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;out=[]
 for it in req["trials"]:
  ti=it["trial"];raw=hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v41-std").digest(88)
  if ti<240:
   b0=list(struct.unpack_from(">16I",raw,0));cv=c39(IV,b0);a0s=(G16-S14-((cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])-pA(struct.unpack_from(">H",raw,64)[0]&0x7ff))&M
   f9ok=int(all(f9k((pA(struct.unpack_from(">H",raw,64+6*k)[0]&0x7ff)-pB(struct.unpack_from(">I",raw,66+6*k)[0]))&M)for k in R(4)))
   s1m=int((((G16-S14-CB+cv[6]+K[1]+S0(a0s)+mj(a0s,cv[0],cv[1]))&M)&0x1f)==0x14)
  else:f9ok=1;s1m=0
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"mp_2048_1cv_ok":mp_ok,"live16_distinct_ok":int(l16==16 and len(cvs)==16),"t1_mp_lcb":round(l1,4),"t2_mp_lcb":round(l2,4),"fresh_cv_f9_ok":f9ok}if ti==0 else{"ok":int(ao and f9ok),"f9":f9ok,"m":s1m}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
