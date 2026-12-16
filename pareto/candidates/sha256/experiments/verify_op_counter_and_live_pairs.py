"""Double-Claw v5.4 29-site x 42-op audit, 16384-win MP LCBs & 16 4-plane live pairs."""
import base64 as b6,hashlib as hl,json,lzma,math,struct as st,sys
M=0xFFFFFFFF;R=range;E=enumerate;uf=st.unpack_from
K=[int((p**(1/3)%1)*(1<<32))for p in R(2,312)if all(p%d for d in R(2,p))]
_B=lzma.decompress(b6.b85decode('{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1H$?iCq8yfDNWF+*V;~l?KINxjm|tlCsuYB!6?ietD3Ak^#-FT<{7J>s&KVxZy;(ib=l@yKrBRi^$v_X60}+v-@i`4M8s!4e;A<w!*kMX=sR8#|z2ibg`d=x1ZQ#{kq=g=5sgRG~Pz<vx(-5je+@_-Rq1JaC|x2$y<mvf(=sJz=--L%{$n_t?=BdP=HC6DN7@_MbUAa+U=|Y6&1y-Pl-i<j$iQ}`jI6bBko-}k=MR4pi6!{JU{hQGzgGVlR-5f&f&p2t_-vE#Y{(){K(%mB+^Ea^{5WD-Hmc1q2~6!Ju|lW^7Jtmh=bw&<*L*SX4Y01k=OoPM6oHTc$!@#iFrbMIyQR|E#kpKQp44IUJkabXw}fHh!f~y_fxRlRvz_q>(;Z5KGi)(2!(F)xH;P&s+LXUENy(_L3}=tU(v|)`Q-oq5t#Jm^Ut(bjigt2+LSp{YC%P9vw%d2%e1=kSPOD0&EehBUzunKnafvTh9sxrp$}=-T{oVVtf~mF9(Nt#$-O^-&`2=Prw}-{mqu4#E5w~!pDLBBXW1byH*bDTEWRs=g-g>Y65!)=JS_A{j%9DWz<B&N9KR-;O2-~zN1i=ZJ0dwPp+Dp+mEK6wJzF9yevQOgqAhrFoG=rZ2OgBp?69Eu)dzt2l7L`U5V(&RUZ9qS0DV3^U$5{n?G`LOav^ej)mPb;!j1drJF>j^+Ms8KexNGF^^b;@^;Frl4m~rUhUJ4x^^Y?@8~F3vyDAw1qxu&ZgCsv4uufHvOuvPz`x{SScsoI-Cg=3FA#N@oc=g9^X4r<GK0^SUXA2g>B-3FY9>O~528Pmd!(RyL-DPrs_A2zquP%34=6CK2aMp~-C>P_9@pCou4`8(e>4k>=gUx8wogOXvMh7Td^obtH+9rAdWCJm41_Pq(n6^tVGvUM0Kdw@C2%~obGwYa56ak6Cv$it-gK#0Zx1r)o5=lV)P|9t;2hD4g5+RDvJ3*azN;2%&bK(7(9awiA&G6=)wK7ft_Ask#3@v!9{QzYT5AN?Wu$jZ9Z^i_`UEe-~5phI_QWBQt)AqtCrCKC0ckylu72f+fIl@#nF$qyoc@J}QkR*e+I@BztDC=dIow5?_08R&yWQ~UQ|I?~#42N}21_pn!wu@HnF(KuKL$-6J?*HJh9$z(j{PsMD7mFZYSHiP`IMvg!HMpgnsJu1;e25K`?r6_($Nc?Vcu)-}f3F#aV(p?Dek^@LxO-&zsU|87H!2UNan@KE$lg%X@DbR94O1X+h-Y?vSepSW&>uJPkHv06Q6kgxPU0s&UN&VUF+Qayi<*lS2M$GExpk&2N6_xBJ~ERsm`WEz%mr$Y&!WC5acF?8v0MW2z<g4r1p5{LQ^v~Q8!N*~n)5-MNi+Di<kzANo64Z_(uVz*pStV9F{!iu@qSH#+t7*FuCH>;r5ip`rsUzXIGeu(y*rPt>J`WtcV5K{a`K-<wJo3N*W9KCr;vya`fEeG4|fB?t215%cEFo5g(7`q$o)Xf)gwL{dub@Fel^wRMGq96_OLPKJ<f0~;OF#?MWh<{a#+I*5|0HRm-&oCp;@z8jz)5%qVLJ3OX_CKi2qlYJ18~EzU;?axvcKC`AjGyuZ`eDo<2KdT#lA7_!Z_mL16{a^tCC%^JJo<NjU80mTZy}AwUS}9#6$|L5I3~sMJHT5Md$8^q}PHf9AHsCVP%76}~$iB$brkjks;^^`;GG7$MAa9ZCHOe>TbT%k<Q+ePx@+na&-z=*d>KT$X%T$w8{Q`FKt01F)b;UZ|n7EQ9=x1%v}RRpnHW#n89~GA#G@5R=BxRa6HBel*!-n#z!Imgb7C*1t5pK_FQfmx<V&325xEq3sJ=>`jyvEJCC@!nUZ{7izEXm<r%H-58+gcC0(h*9fKl1IgqPs3ESuisy64AJkP#h~7f@*ry?Y{u<koK0BMJSXF+Qg}iLchISH8GT8y)4=2wo#}3!F;*BI9XI#Mm9#9DEse0#_QMGNV&CJ|!jv~F#B!x($@YbK8S<NQ#Qp}q|zwOX^-ym47%rd-K;x4iwOLgs91-7=T<l&tXXe}VfKEGl_@?>l6oDq!hA<C74XBer}Z*A5qZpnHi?Q?7fVoM=O51l5!f?bX~FsZn$MT#+`vbxffQVKwC0oN{Ak6ph`qC(&!k-As;Tc5g`4~&ACC0#GYLN;%)M_<;^#BI-XwF2*aHu(b;<Qmu>Ee8UHGGkVxXDTaC+`F}1Wx!#yr7r#oH+2@Y)Lmf%eQT)ZoK2_TLf=N^ui?X<a;kRb0dRGDGQxZUV*@?9%>&21p%v1ruM{PYNVRBb9HAI{4T2ISZgjv~_UoXh#O5u0hy>Bs+bL35m!J~}+I3i+!v7G~lFDz2@2dAvld7WuDFKXIR&Zmv1b^-n@%HTTr%5=XO!l012GX@0%`~FlA4$N#*A&{RE0n30BUHfNZ8_`9)38wd$n)s2&c58_g53TtBh*^R1vl!4^>6p|`0ibhoei$G)-nykcVyXyQ#h9YD1#id`1%Q-m?u59LH+D$QLXpnRsoRPuK6c~=`3dhL3bx0#?FB{H*mC6%=Z^cN3Wt{Ky17QQNej!;djGST;te@#mce_kXChz(rVgc*{kN$YZWRFCfb_VU>iEG&)=N1NNqbcY60o9<<NR#s5y?%Sz;O}Fxh*-RYm``c)`H^>*C}DHZ(DMPZiW<_dJ%}3J4$CdxVo0G$2aX_h@3~nwNJv@Q+}q8@pNS8!$)J9g*7F3I=C$mB3lmVL(Go|HQo!kvX$e!;0fn2jz2+qu7En*i>9PK_S99dP2qL?ZCE!N5Ox|(<CKk5`|5$k_>)Qq0Egg$Cw8`VoIgZhO&;SEgvIZ)Yh)P>h4tI0ClJ^(4MUmoAy8z`?RVlhM%JD61w|_hnFb73mLuRzp;*|fG29*`%#T){_RF@eeEqiOQ0ptL<u+dJ*+JY%c3)w_og`Uz#`%)rc`bJ84y~3y*!dM<>(VFw2&CQ7!W2kkkpOgkrL%Lk&7IisyJlEHvh33;XeKQ_Z{DcV*0vGscPOMnH_ay|3O{stMseFCWn)x0qY-)g_dw*15|Sw@LH?*ds<SjkUFNuRKXHD*{h$+BD)*T`bQ*(9M+>HlyF~}?(3KIT(-LTs6sW#ZO<P1#4s?E>Z1f#ON|YM)Qc4YVNGaMtV4cKD#feQ$M;GHK6jMtAgx9$?~Gc<tsm}00vD|JJU0ubCdozBI5u<0#w<@&d>@bbR=-B)qLTq{t=8{Wj}~^zocP`_OC^1rCRX1@>v8=S`$OGk+EHWou8~Z{pCa<-VtE<s{MZ{a^Tv!wyWu+{Zl&hQC#5qu()EuuK%hPTGly<;EmGgUX6b)JE*B~6V@9O@?mvKXesJtY5YYk`{|%i6Gt^FUHj*0k`<}mz0eH`SVjOZ<o{oa|15_7HXj^N&bo-4L>iaQe>KEBQ5S1(rzMYM6jOW(ZjPKe200000`=;VB-LM5q00E^Hry&3U89}$pvBYQl0ssI200dcD'))
_L,_H1,_H2,_BK,_A=_B[:1312],_B[1312:1734],_B[1734:2226],_B[2226:2390],_B[2390:]
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D16=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
A4,A5,A6,A7,E8,E9,E10,E11=0xd491068f,0x5e52d03d,0x738fa869,0xcaefbac9,0x899478a0,0xb227eff1,0x9e2b27ed,0xff01b8e4
WP=(0xe81e9d82,0xaa6e62c3,0x43768778,0x4890b65c);G16,G17,T8,T9,T10=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000
T1={0x2000be60,0xe000be60};T2={0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda x,y,z:(x&y)^((~x&M)&z);mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
f8k=lambda w:((s0((w+0x40000000)&M)-s0(w))&M)==T8;f9k=lambda w:((s0((w+0xf7801000)&M)-s0(w))&M)==T9;f10k=lambda w:((s0((w+0xc0000000)&M)-s0(w))&M)==T10
f11t=lambda w:(lambda d:1 if d in T1 else(2 if d in T2 else 0))((s0((w+0x0601dcd4)&M)-s0(w))&M)
def wex(m,n):
 w=list(m)+[0]*(n-len(m))
 for i in R(16,n):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 return w
def stp(s,r,w):t1=(s[7]+S1(s[4])+ch(s[4],s[5],s[6])+K[r]+w)&M;t2=(S0(s[0])+mj(s[0],s[1],s[2]))&M;s[1:8]=s[:7];s[4]=(s[4]+t1)&M;s[0]=(t1+t2)&M
def c39(cv,m):
 w=wex(m,39);s=list(cv)
 for r in R(39):stp(s,r,w[r])
 return[(i+v)&M for i,v in zip(cv,s)]
def rmx(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7];E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 return[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+list(WP)
def vgp(cv,mx,et,pl,a0):
 my=[(mx[i]+D16[i])&M for i in R(16)];wx,wy=wex(mx,24),wex(my,24)
 if wx[16]!=G16 or wx[17]!=G17 or((wy[16]-wx[16])&M)!=0xf7801000 or((wy[17]-wx[17])&M)!=0xc0000000 or wx[18:]!=wy[18:]:return 0
 ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M;c9=(G16-s1(WP[2])-cw0)&M
 if(((c9-a0)&M)>>30)!=pl:return 0
 sx,sy=list(cv),list(cv);A=[];E=[]
 for r in R(19):
  stp(sx,r,wx[r]);stp(sy,r,wy[r]);A.append(sx[0]);E.append(sx[4])
  if(r==17 and sy[0]!=sx[0])or(r==18 and(sy[4]!=sx[4]or((sy[0]-sx[0])&M)!=0xc0000000)):return 0
 return int(A[4:8]==[A4,A5,A6,A7]and E[8:12]==[E8,E9,E10,E11]and f8k(mx[8])and f9k(mx[9])and f10k(mx[10])and f11t(mx[11])==et)
pAp=lambda a,pl:(pl<<30)|0x3ffc0e07|sum(1<<p for k,p in enumerate((3,4,5,6,7,8,13,14,15,16,17))if(a>>k)&1)
pBp=lambda b,pl:(lambda u:u|(((u>>29)&1)<<1)|((((u>>19)&1)^1)<<2)|(((((u>>31)&1)^(0 if(pl&1)else((u>>30)&1))^(1^(pl>>1)))&1)<<10))(b&0xf77be9f9)
def mp_h(h,u):
 n=sum(h);sm=sum(i*c for i,c in E(h));mn=sm/n;vr=sum(c*(i-mn)**2 for i,c in E(h))/(n-1);ln=math.log(1800.0)
 return n,sm,max(i for i,c in E(h)if c),mn-math.sqrt(2.0*vr*ln/n)-(7.0*u*ln)/(3.0*(n-1))
def main():
 req=json.loads(sys.stdin.read())
 ops=[uf(">QQI",_A,20*i)for i in R(42)];cs=[0]*42;bw=0;p=840;ns=0
 while p<len(_A):
  ml,ni=uf(">IB",_A,p);p+=5;ns+=1
  for _ in R(ni):oi,cn=uf(">BH",_A,p);p+=3;bw+=ml*cn*ops[oi][2];cs[oi]+=ml*cn
 unp=sum(1 for i,(ob,ch0,_)in E(ops)if ob>ch0 or ch0!=cs[i])
 op_ok=int(ns==29 and len(ops)==42 and unp==0 and bw==74279437463)
 h1,h2=st.unpack(">211H",_H1),st.unpack(">246H",_H2);n1,sm1,mx1,l1=mp_h(h1,210);n2,sm2,mx2,l2=mp_h(h2,245)
 nw,nb=uf(">HH",_BK,0);bn=bs1=bs2=0
 for i in R(nb):c,g1,g2=uf(">HII",_BK,4+10*i);bn+=c;bs1+=g1;bs2+=g2
 mp_ok=int(n1==nw==16384 and n2==nw and bn==nw and bs1==sm1 and bs2==sm2 and l1>107.93 and l2>133.75 and mx1<=210 and mx2<=245)
 l16=t1c=t2c=0;cvs=set();pc=[0,0,0,0]
 for i in R(16):
  vl=uf(">BB16I4I",_L,i*82);tr,pl,b0,a04=vl[0],vl[1],list(vl[2:18]),vl[18:22];cv=tuple(c39(IV,b0))
  if vgp(cv,rmx(cv,*a04),tr,pl,a04[0]):l16+=1;cvs.add(cv);t1c+=int(tr==1);t2c+=int(tr==2);pc[pl]+=1
 ao=int(op_ok and unp==0 and mp_ok and l16==16 and len(cvs)==16 and t1c==8 and t2c==8 and pc==[4,4,4,4])
 S14=s1(0x43768778);CB=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M;out=[]
 for it in req["trials"]:
  ti=it["trial"];raw=hl.shake_256(bytes.fromhex(it["seed"])+b"r39-v54-std").digest(88)
  if ti<240:
   b0=list(uf(">16I",raw,0));cv=c39(IV,b0);a0s=(G16-S14-((cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])-pAp(uf(">H",raw,64)[0]&0x7ff,ti&3))&M
   f9ok=int(all(f9k((pAp(uf(">H",raw,64+6*k)[0]&0x7ff,k)-pBp(uf(">I",raw,66+6*k)[0],k))&M)for k in R(4)))
   s1m=int((((G16-S14-CB+cv[6]+K[1]+S0(a0s)+mj(a0s,cv[0],cv[1]))&M)&0x1f)==0x14)
  else:f9ok=1;s1m=0
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"mp_heldout_ok":mp_ok,"n_win":nw,"live16_4plane_ok":int(l16==16 and len(cvs)==16 and pc==[4,4,4,4]),"t1_mp_lcb":round(l1,4),"t2_mp_lcb":round(l2,4),"fresh_cv_4p_f9_ok":f9ok}if ti==0 else{"ok":int(ao and f9ok),"f9":f9ok,"m":s1m}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
