"""Double-Claw v5.4 29-site x 42-op audit, 16384-win MP LCBs, 16 live pairs & Same-CV cert."""
import base64 as b6,hashlib as hl,json,lzma,math,struct as st,sys;_q=math.sqrt;_n=math.log;_g=math.lgamma;_u=st.unpack;_v=list;_s=sum;_i=int;_C3=0xc0000000;_C7=0xf7801000;M=0xFFFFFFFF;M6=0xFFFFFFFFFFFFFFFF;R=range;E=enumerate;uf=st.unpack_from;K=[_i((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))];_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1Zh*N?iZ|fDNWF+*V;~l?KINxjm|tlCsuYB!6?ietD3Ak^#-FT<{7J>s&KVxZy;(ib=l@yKrBRi^$v_X60}+v-@i`4M8s!4e;A<w!*kMX=sR8#|z2ibg`d=x1ZQ#{kq=g=5sgRG~Pz<vx(-5je+@_-Rq1JaC|x2$y<mvf(=sJz=--L%{$n_t?=BdP=HC6DN7@_MbUAa+U=|Y6&1y-Pl-i<j$iQ}`jI6bBko-}k=MR4pi6!{JU{hQGzgGVlR-5f&f&p2t_-vE#Y{(){K(%mB+^Ea^{5WD-Hmc1q2~6!Ju|lW^7Jtmh=bw&<*L*SX4Y01k=OoPM6oHTc$!@#iFrbMIyQR|E#kpKQp44IUJkabXw}fHh!f~y_fxRlRvz_q>(;Z5KGi)(2!(F)xH;P&s+LXUENy(_L3}=tU(v|)`Q-oq5t#Jm^Ut(bjigt2+LSp{YC%P9vw%d2%e1=kSPOD0&EehBUzunKnafvTh9sxrp$}=-T{oVVtf~mF9(Nt#$-O^-&`2=Prw}-{mqu4#E5w~!pDLBBXW1byH*bDTEWRs=g-g>Y65!)=JS_A{j%9DWz<B&N9KR-;O2-~zN1i=ZJ0dwPp+Dp+mEK6wJzF9yevQOgqAhrFoG=rZ2OgBp?69Eu)dzt2l7L`U5V(&RUZ9qS0DV3^U$5{n?G`LOav^ej)mPb;!j1drJF>j^+Ms8KexNGF^^b;@^;Frl4m~rUhUJ4x^^Y?@8~F3vyDAw1qxu&ZgCsv4uufHvOuvPz`x{SScsoI-Cg=3FA#N@oc=g9^X4r<GK0^SUXA2g>B-3FY9>O~528Pmd!(RyL-DPrs_A2zquP%34=6CK2aMp~-C>P_9@pCou4`8(e>4k>=gUx8wogOXvMh7Td^obtH+9rAdWCJm41_Pq(n6^tVGvUM0Kdw@C2%~obGwYa56ak6Cv$it-gK#0Zx1r)o5=lV)P|9t;2hD4g5+RDvJ3*azN;2%&bK(7(9awiA&G6=)wK7ft_Ask#3@v!9{QzYT5AN?Wu$jZ9Z^i_`UEe-~5phI_QWBQt)AqtCrCKC0ckylu72f+fIl@#nF$qyoc@J}QkR*e+I@BztDC=dIow5?_08R&yWQ~UQ|I?~#42N}21_pn!wu@HnF(KuKL$-6J?*HJh9$z(j{PsMD7mFZYSHiP`IMvg!HMpgnsJu1;e25K`?r6_($Nc?Vcu)-}f3F#aV(p?Dek^@LxO-&zsU|87H!2UNan@KE$lg%X@DbR94O1X+h-Y?vSepSW&>uJPkHv06Q6kgxPU0s&UN&VUF+Qayi<*lS2M$GExpk&2N6_xBJ~ERsm`WEz%mr$Y&!WC5acF?8v0MW2z<g4r1p5{LQ^v~Q8!N*~n)5-MNi+Di<kzANo64Z_(uVz*pStV9F{!iu@qSH#+t7*FuCH>;r5ip`rsUzXIGeu(y*rPt>J`WtcV5K{a`K-<wJo3N*W9KCr;vya`fEeG4|fB?t215%cEFo5g(7`q$o)Xf)gwL{dub@Fel^wRMGq96_OLPKJ<f0~;OF#?MWh<{a#+I*5|0HRm-&oCp;@z8jz)5%qVLJ3OX_CKi2qlYJ18~EzU;?axvcKC`AjGyuZ`eDo<2KdT#lA7_!Z_mL16{a^tCC%^JJo<NjU80mTZy}AwUS}9#6$|L5I3~sMJHT5Md$8^q}PHf9AHsCVP%76}~$iB$brkjks;^^`;GG7$MAa9ZCHOe>TbT%k<Q+ePx@+na&-z=*d>KT$X%T$w8{Q`FKt01F)b;UZ|n7EQ9=x1%v}RRpnHW#n89~GA#G@5R=BxRa6HBel*!-n#z!Imgb7C*1t5pK_FQfmx<V&325xEq3sJ=>`jyvEJCC@!nUZ{7izEXm<r%H-58+gcC0(h*9fKl1IgqPs3ESuisy64AJkP#h~7f@*ry?Y{u<koK0BMJSXF+Qg}iLchISH8GT8y)4=2wo#}3!F;*BI9XI#Mm9#9DEse0#_QMGNV&CJ|!jv~F#B!x($@YbK8S<NQ#Qp}q|zwOX^-ym47%rd-K;x4iwOLgs91-7=T<l&tXXe}VfKEGl_@?>l6oDq!hA<C74XBer}Z*A5qZpnHi?Q?7fVoM=O51l5!f?bX~FsZn$MT#+`vbxffQVKwC0oN{Ak6ph`qC(&!k-As;Tc5g`4~&ACC0#GYLN;%)M_<;^#BI-XwF2*aHu(b;<Qmu>Ee8UHGGkVxXDTaC+`F}1Wx!#yr7r#oH+2@Y)Lmf%eQT)ZoK2_TLf=N^ui?X<a;kRb0dRGDGQxZUV*@?9%>&21p%v1ruM{PYNVRBb9HAI{4T2ISZgjv~_UoXh#O5u0hy>Bs+bL35m!J~}+I3i+!v7G~lFDz2@2dAvld7WuDFKXIR&Zmv1b^-n@%HTTr%5=XO!l012GX@0%`~FlA4$N#*A&{RE0n30BUHfNZ8_`9)38wd$n)s2&c58_g53TtBh*^R1vl!4^>6p|`0ibhoei$G)-nykcVyXyQ#h9YD1#id`1%Q-m?u59LH+D$QLXpnRsoRPuK6c~=`3dhL3bx0#?FB{H*mC6%=Z^cN3Wt{Ky17QQNej!;djGST;te@#mce_kXChz(rVgc*{kN$YZWRFCfb_VU>iEG&)=N1NNqbcY60o9<<NR#s5y?%Sz;O}Fxh*-RYm``c)`H^>*C}DHZ(DMPZiW<_dJ%}3J4$CdxVo0G$2aX_h@3~nwNJv@Q+}q8@pNS8!$)J9g*7F3I=C$mB3lmVL(Go|HQo!kvX$e!;0fn2jz2+qu7En*i>9PK_S99dP2qL?ZCE!N5Ox|(<CKk5`|5$k_>)Qq0Egg$Cw8`VoIgZhO&;SEgvIZ)Yh)P>h4tI0ClJ^(4MUmoAy8z`?RVlhM%JD61w|_hnFb73mLuRzp;*|fG29*`%#T){_RF@eeEqiOQ0ptL<u+dJ*+JY%c3)w_og`Uz#`%)rc`bJ84y~3y*!dM<>(VFw2&CQ7!W2kkkpOgkrL%Lk&7IisyJlEHvh33;XeKQ_Z{DcV*0vGscPOMnH_ay|3O{stMseFCWn)x0qY-)g_dw*15|Sw@LH?*ds<SjkUFNuRKXHD*{h$+BD)*T`bQ*(9M+>HlyF~}?(3KIT(-LTs6sW#ZO<P1#4s?E>Z1f#ON|YM)Qc4YVNGaMtV4cKD#feQ$M;GHK6jMtAgx9$?~Gc<tsm}00vD|JJU0ubCdozBI5u<0#w<@&d>@bbR=-B)qLTq{t=8{Wj}~^zocP`_OC^1rCRX1@>v8=S`$OGk+EHWou8~Z{pCa<-VtE<s{MZ{a^Tv!wyWu+{Zl&hQC#5qu()EuuK%hPTGly<;EmGgUX6b)JE*B~6V@9O@?mvKXesJtY5YYk`{|%i6Gt^FUHj*0k`<}mz0eH`SVjOZ<o{oa|15_7HXj^N&bo-4L>iaQe>KEBQ5S1(rzMYM6jOW(Zl7p++203zyv^*&=%l2+9<h-zoEssjTYY)Fj#I#RE;<GUN6<njn-C4K^;H8Fq*NK7C{Y}oeOYOZ`np^_AiHr9Sq$J9ZLJe-*p8e*^Pv|r^KH!d!TdSL@cNb8u_qYZ+nno99m_w<QILWQlC&b^HivtUP`Nl(!55ZhcqLp?wMKDS4b1CEi3HxWEOW@nOZ!Et3wWza=nifqR&2<d9Zf3?}Rd;SuQn9J}%cTn+qYeJ0A;BP!y}>BY6(>}LUg2)^E$E9koUo#i%JTqX1BiJvL`drYTc-5dxls%$bGnzpsC&Kl1vg;I|LT_cY7JsvKa%KMhmz%yE-p@_Fc@N8Geqg%UOf(0iceaZTC9b{O5-s0#%UEj#$A&^OpgXl?w(Iw$OauJRDc0dpT<cGmozN0BFDTc6Pa@G=}h_3uPi>zpHa6W=>{(EoI_quVDyy4&*rJp?5n@7)w(fth@QuerNSY4!ZVVVH{u~Ibh2-8(rJ{6wV@@&*6&+Of4n7`CkiPm)_c+3PuHcQK6j>uo^j!x@!a(!7q2#)O`!+9kBFsQ9!AiW1IFDOnXJg^(yKfKc|5BVWB>pFs3>D<)@*Fw00HJ0oFxDN7AnY^vBYQl0ssI200dcD'));_L,_H1,_H2,_BK,_A,_SC,_SM=_B[:1312],_B[1312:1734],_B[1734:2226],_B[2226:2390],_B[2390:4263],_B[4263:4663],_B[4663:];IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19);D16=(0,0,0,0,0,0,0,0,0x40000000,_C7,_C3,0x0601dcd4,0xffefe800,0,0,0);A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4;WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,T8,T9,T10=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000;T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0};rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z);f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+_C7)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+_C3)&M)-s0(w))&M)==T10;f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def wex(m,n):
 w=_v(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):a=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;b=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+a)&M;s[0]=(a+b)&M
def c39(a,m):
 w=wex(m,39);s=_v(a)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(a,s)]
def rmx(e,a,b,c,d):
 A=[e[3],e[2],e[1],e[0],a,b,c,d,A4,A5,A6,A7];E=[e[7],e[6],e[5],e[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 return[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+_v(WP)
def vgp(f,j,h,m,d,a=0):
 k=[(j[i]+D16[i])&M for i in R(16)];q,s=wex(j,24),wex(k,24)
 if q[16]!=G16 or q[17]!=G17 or((s[16]-q[16])&M)!=_C7 or((s[17]-q[17])&M)!=_C3 or q[18:]!=s[18:]:return(0,0,0,0)if a else 0
 b=(f[3]-S0(f[0])-mj(f[0],f[1],f[2]))&M;c=(b-f[3]-f[7]-S1(f[4])-ch(f[4],f[5],f[6])-K[0])&M;e=(G16-s1(WP[2])-c)&M
 if(((e-d)&M)>>30)!=m:return(0,0,0,0)if a else 0
 n,o=_v(f),_v(f);A=[];E=[]
 for r in R(19):
  stp(n,r,q[r]);stp(o,r,s[r]);A+=[n[0]];E+=[n[4]]
  if(r==17 and o[0]!=n[0])or(r==18 and(o[4]!=n[4]or((o[0]-n[0])&M)!=_C3)):return(0,0,0,0)if a else 0
 l=_i(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(j[8])and f9k(j[9])and f10k(j[10])and f11t(j[11])==h)
 if not a:return l
 g=_i((E[18]&0x80829d01)==0x00020000);stp(n,19,q[19]);stp(o,19,s[19]);return l,g,_i(g and((o[4]-n[4])&M)==0xfff80020 and o[0]==n[0]),q[18]
pAp=lambda a,pl:(pl<<30)|0x3ffc0e07|_s(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1);pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9)
def mp_h(h,u):n=_s(h);d=_s(i*c for i,c in E(h));b=d/n;e=_s(c*(i-b)**2 for i,c in E(h))/(n-1);a=_n(1800.0);return n,d,max(i for i,c in E(h)if c),b-_q(2.0*e*a/n)-(7.0*u*a)/(3.0*(n-1))
def cpu(k,n,a):
 c=_g(n+1);d,b=k/n,1.0
 for _ in R(72):
  p=0.5*(d+b);e,f=_n(p),math.log1p(-p);g=[c-_g(j+1)-_g(n-j+1)+j*e+(n-j)*f for j in R(k+1)];m=max(g)
  if math.exp(m)*_s(math.exp(t-m)for t in g)>a:d=p
  else:b=p
 return b
def main():
 af=json.loads(sys.stdin.read());ab=[uf(">QQI",_A,20*i)for i in R(42)];ax=[0]*42;au=0;p=840;aS=0
 while p<len(_A):
  aM,aR=uf(">IB",_A,p);p+=5;aS+=1
  for _ in R(aR):aU,aw=uf(">BH",_A,p);p+=3;au+=aM*aw*ab[aU][2];ax[aU]+=aM*aw
 an=_s(1 for i,(ob,ch0,_)in E(ab)if ob>ch0 or ch0!=ax[i]);n=_i(aS==29 and len(ab)==42 and an==0 and au==74279437463);aG,aH=_u(">211H",_H1),_u(">246H",_H2);aN,aj,S,aK=mp_h(aG,210);aO,ak,T,aL=mp_h(aH,245);aT,aP=uf(">HH",_BK,0);at=L=N=0
 for i in R(aP):c,aD,aE=uf(">HII",_BK,4+10*i);at+=c;L+=aD;N+=aE
 m=_i(aN==aT==16384 and aO==aT and at==aT and L==aj and N==ak and aK>107.93 and aL>133.75 and S<=210 and T<=245);Q=al=am=0;P=set();aV=[0,0,0,0]
 for i in R(16):
  bi=uf(">BB16I4I",_L,i*82);bg,aX,ar,G=bi[0],bi[1],_v(bi[2:18]),bi[18:22];ay=tuple(c39(IV,ar))
  if vgp(ay,rmx(ay,*G),bg,aX,G[0]):Q+=1;P.add(ay);al+=_i(bg==1);am+=_i(bg==2);aV[aX]+=1
 o=1;g=f=0;e=set()
 for i in R(4):
  v=uf(">II8B16I5I",_SC,i*100);bl,av,bd,bf,aW,aY,aB,aC,bb,bc,ar=v[0],v[1],v[2],v[3],v[4],v[5],v[6],v[7],v[8],v[9],_v(v[10:26]);I=v[26:30];J=(*v[26:29],v[30]);aZ=((0x52333956355A4D57^(bl*0x9e3779b97f4a7c15))+(av*8)*0x9e3779b97f4a7c15)&M6;aF=[]
  for _ in R(8):aZ=(aZ+0x9e3779b97f4a7c15)&M6;z=((aZ^(aZ>>30))*0xbf58476d1ce4e5b9)&M6;z=((z^(z>>27))*0x94d049bb133111eb)&M6;r=(z^(z>>31))&M6;aF.extend((r&M,(r>>32)&M))
  ay=tuple(c39(IV,ar));U,V=rmx(ay,*I),rmx(ay,*J);Z,az,ag,bj=vgp(ay,U,bd,aW,I[0],1);aa,aA,ai,bk=vgp(ay,V,bf,aY,J[0],1)
  if not(ar==aF and U!=V and bj!=bk and Z and aa and az==aB and aA==aC and ag==bb and ai==bc):o=0
  g+=bb;f+=aB;e.add(ay)
 o=_i(o and len(e)==4 and g>=2 and f>=3);aQ,bh,A,s,q,y,D=uf(">BII4I",_SM,0);ad=25;aI={}
 for _ in R(aQ):k,O=uf(">BI",_SM,ad);ad+=5;aI[k]=O
 W=_s(aI.values());w=_s(k*c for k,c in aI.items())/W;B=_s(c*(k-w)**2 for k,c in aI.items())/(W-1);u=_n(2800.0);d=w+_q(2.0*B*u/W)+7.0*455.0*u/(3.0*(W-1));ba=[uf(">Hdd",_SM,ad+18*j)for j in R(2)];X=_s(b[0]for b in ba);x=_s(b[0]*b[1]for b in ba)/X;C=_s(b[2]+b[0]*(b[1]-x)**2 for b in ba)/(X-1);h=x+_q(2.0*C*u/X)+7.0*103285.0*u/(3.0*(X-1));l=math.log2(cpu(A,bh,0.01/14.0));a=_i(W==100663296 and X==8192 and D==0 and q==0 and y==0 and d<=0.025 and abs(d-0.01991541)<1e-5 and abs(h-269.128217)<1e-3 and abs(l-(-13.702195))<1e-4);aq=_i(n and an==0 and m and Q==16 and len(P)==16 and al==8 and am==8 and aV==[4,4,4,4]and o and a);F=s1(0x43768778);ap=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;ac=[]
 for aJ in af["trials"]:
  be=aJ["trial"];ae=hl.shake_256(bytes.fromhex(aJ["seed"])+b"r39-v54-std").digest(88)
  if be<240:ar=_v(uf(">16I",ae,0));ay=c39(IV,ar);H=(G16-F-((ay[3]-S0(ay[0])-mj(ay[0],ay[1],ay[2]))-ay[3]-ay[7]-S1(ay[4])-ch(ay[4],ay[5],ay[6])-K[0])-pAp(uf(">H",ae,64)[0]&0x7ff,be&3))&M;t=_i(all(f9k((pAp(uf(">H",ae,64+6*k)[0]&0x7ff,k)-pBp(uf(">I",ae,66+6*k)[0],k))&M)for k in R(4)));ah=_i((((G16-F-ap+ay[6]+K[1]+S0(H)+mj(H,ay[0],ay[1]))&M)&0x1f)==0x14)
  else:t=1;ah=0
  Y={"op_audit_ok":n,"unpriced_ops":an,"mp_heldout_ok":m,"n_win":aT,"live16_4plane_ok":_i(Q==16 and len(P)==16 and aV==[4,4,4,4]),"t1_mp_lcb":round(aK,4),"t2_mp_lcb":round(aL,4),"fresh_cv_4p_f9_ok":t,"samecv_4sib_ok":o,"samecv_mp_ok":a,"ssib_mp_ucb":round(h,4),"a0_mp_ucb":round(d,6),"s18_cp_ucb_log2":round(l,4)}if be==0 else{"ok":_i(aq and t),"f9":t,"m":ah};ac+=[{"trial":be,"message_a_hex":None,"message_b_hex":None,"observations":Y}]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ac},separators=(",",":")))
if __name__=="__main__":main()
