from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import hashlib as hl,json,lzma,math,struct as st,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="$IP5=/FiQ$:hNaq!e-Kez&kQ$N4v&)AeoFj;99&4k+wloht9_&#*=#Zy$>F6?#yZ;+=gk[VQ2o)jEMO^YMw5H8J<#%CzZ}UHt2ehq$]7VE`C.CHfhUKcxZ(w/fi9|!&#Nk?gux,/07UNM}yEHH13g_4Zz}b`]bdp/h4tja[im}deZp{C?57Npe<hw~NDb{qo@$|kMsRtORrW($]!vWkjZ;~*XJa)2#OrbNmn6&tgZQto4r_gn/71+t6Y<yokqWCxNawp$NE-`R.'!:{>eyk68Qv}ied]p(m{Rz4;q}dVU0$eopi]U6{<'*HF@i%HH{$)sc^7OPz*g4X9ksKsvgWJOSp8~jPTNc7`|!Oj!Mda$}[5+u.E_Q~]##LK=S|QeKj8#):%?xldmNCQF6>VRtIav4<f;tLJ$5(HO!,UTZNqyR2=W7=t4+H2a(@)p._e{]:rh0HzwL$y5Uk712ar-&aq=!n;1)|htaH%X[mPKAgj+-[nyeI>i+vUTMoy>IV%gS5l5s-m@(cj#{R@RmS[LL!z5fXxz/J3rIUl>'ppY=J)xO2x0Umejr?q}|biyvw/.+6(u7xm+sfU={#FMDG}?'E*>5F2{lj;/f2U$'|mBAU:;OaQFQ&zUW=gQ,{l]BhhFC{]B$v[&Z-:+sO;^Zqc/9/BF^_f$&'[--N<@%KKY:3zh)):d?7v!$,pT9V{N)Q$.g`2BgK:nF!E/.K]ulVIW~Kw}K/oLF}te=W@+TaNeb&1@{v+0|rnO8Vk%CnmLZ;/jdef^Ts!%1?j%3%g}1a6?7(2tUd.c};MFE+!$$xY^;m:E;qAfxF+oF/P=r;#4_;TM^.ac3cK@JNQZ!~Ff3&/Q6uuJsn&;gH(-32EioBF:Hgb([Lv3Qj2yMQ0@Hyz@2B=/n}Ki$k$wLraGJr>Dz+ANNr7^i<l^a2uE6P{d-{tT,D,vL:`0IDF_7#fn'gTu[!*p,:UBt{}Lx?S/pRvM>UIc>*LM>>#3-R]g`4oaG3E/g49nNX|h^wQOhP!/bPA!~<w1~rZ833O1^tCcqA0F'3ef]>A_#a7$'Rr*idn`t8eB6>=uNp#[D{=M%=FYE8`u)WRK(ziV?L0h2pE+~Lyzdv[RRZ-[jY?:K#f(M{S%`owl;llBRV(1-xCOLUUc>!lZKz^dd4&ugQJO545KG2+)a''jT]0=L5;~V6ZV9fI{WRd=},ce--Yz=%B<C7oANz>$[36AAW7l;4m~N![%6<h_Grt:[q$EI$x+i|#-.4tgN6.wiFq4PeJ<MGtD0XJ7$Egdn.WBuNvTt2fd}U3S}+RanYiOdmBT{N~&?[[G_#iY3Ja|)nH$]'LP*,Hz0/E#)`.=bLP7D]eZ36|@{3=DkBI2Y'@q56Y8sK,5|JO9lBT1rwfrRAqU-T%aP+UM1+pyV%=gPv%6?Sp;N4d5<+>0-q5~WIdcZT7%#.Be1YmK+M>g)i2;g6!td<qB'/FMQ@G&`-w.Wy>E+AJvyWuFjO*i-#s#C2g0+5-(#k@GbDe)U{1`${Im`Tt(t]<W&O^j!{t}BWjk(>^UvXW%[{8e;[-TM#]6%x;5Ke,'xub/#=Pe]M6eo?%eYmo>8ST('J_CN+9$kcR9n:=9irnPA{^euN9Ou>Ht_@5FIT'njz=v;FK`j-4CLz4CzVmHa.o.>|`BYm+-Q;C&ShYP[OY':}mC414jm5o<+hZ~H7Sy81Fq3/9Im;W=<GN-X~Fr~r8uN5)m4E?bDJ02k3)7/Xh_;`z?azVHNm:@<eil8^*"
QB="#%%p.QI[sE+kS#^n,n%$/Fc<<^di(`xppQ,xa8'q|A]RHtm6g.87hTQu&?IN`$+uu2w8uoj%/2cA;pUo=HP+?S;S,LO*mX!DVUKTLcHdPtKtL<_]sY.v+B<D4&pfSpnIbm2BwX!4O,X,~BPP~~U_xo0Y^<U__1<V9w>d=_E%6S|R*tHCM;xUBfP_=T7{iF?]QQ+~ojNB9@$MXYlGNa.ANjTOu^HtNrVX488ER`|VVO>BpUvb'JOGnrDdy#!<s<FCI!T.2*SZ}8y=$Kyn`Vkle#56]>`0}b0_I3p8=-v`hl`R<6*0S,jygY{aim^vAmD5zHHMw,@{KN$kH(@!tk}aZ/Q-i3QM|=[?.):'7oB_&lnH)/]xPqacJ+p&'3^E(yuRq#xrcsSaNTK:CfP%v}x]!+3)n5kNAPhm,}{h#Dn;fee=k/[CH/H[uXgZ>fj6#7k#sHPIlwjsPI{bi'1T%36WWJ|OW=edT<a>@y~e>`>Q$fHssaJj'PbS4X;{Vec;dk|,#]TpHH3OczmXgYZm2-jl5RIGm[86[fs}X~F,6FzIT!A:l'PZEL|~>SocXS^z~`oetHm1e74m<Kt_y(ZEzy=-Ypkpfw]pj/q0/gjR4Wu@5S(2QFaJ,Ro6]&RPM9wkzM-A_Tes-gHX@`5r8F/er#i<W=5J%<tf:RS_6+@87pQGi$|A~BfvS41YH[yj9G,4=(v/^|$xb`&SWkQ!Mw`5wm.H6C#Q~r4HeE,>XT)%k!z'D~?R6;Q$>gR3J&r!.{tYz%1`U3eM+js_W7aqzD.T?W6mg;)Lea4@g)fs6v5iTxx:{uE20g=^|'M2s+sH+jWd&p56cI[g'G|'18argFW]P.%^YL$y-R!,npvAI)g]d(*Phg;Ux~0k{Q4SA84d1Eo!8#,8?n^>E5;/W_c'1LPO6f%LRYsy:tIq&3)w(Jp;k!5v3_;]'mVt;U1iPTN>'FZNx(i7:Luj6yAT0l^d^aFu=VMZ9rbgUaf^dE*HPHWdeGAy!lYJe>Ej>)NdF>,~LqvR~GVhxU256[6,UVE@MWB@SoswXf(0FMYmrke.~],M~nVVZ[He^Ut7F|XK$eJy0W{(^]MsR:aAZ@%rLB2y,!Z#5G{]uv4uej'V,pG+0J6GnQL-fS-&(a,T2X3t-|VOq4WU7u!ipz!iE52<k@>Z3Ds!}M;8L~H{B^7#=@pd<]avG/%K<fG/y,e[UGovAUjJC`NC+LBT+yNjZ4>]%ZYN|ZNz^YPE^'6%32by.?kY?rFx0NFYI#giBVsJKTe_k}E!4g|:mWW*khI|P%l]/c~_qjL[&C@CZ}Ol72`bO2EPe*@'x5;pE2(l=m,-pb.4`cV5%]X/TB!pbo9A)Z1T)p'4A&K_ZMyYhnz#0@56{7v$^B]e5[r=mg<1#F]<jc1}zKnZ*&y!Zqg[.f{E#v8<&cvldRE@J.7[#_LVzXjZba~R5yuTU&xd02I{|OOjj>n;o7dAw_}0YNd9@f,dQ<J4@vpA7PZktl&|G<k1@AlY~;c@|L:k$%i,:wVHdEm.[.0YMS:v,&C}iZ-6MoMrRD(~7r;;~R-s4-aQD5'vz}(<-u(.^N3]S1G3Y:6'6o-_6]4wK]W,>?_(=}Mm6SfFY*dHRlivkm?fY{T.%Gbnh2qR2tC`%nb]-|U--(!.G,eV?wPeG8oskJ<IOC).ii{_2qR$=i[Y6!8`*{Q|u8Fv.H/(Q/gnXuVpz<.AKk+3JTeOw<>~3m<J'e_Z&m/;#^|?U9'h+n/M+G/Fs|e#D6Sq)kT[C,c!]CuEamZ7;Xf#U=QDjr=dg,dPzcj1jL}4dMBi,6k#[`*FntQu)y!ra@Bn<sO*9`Lbq*}@]<}&>&9-Pj3y{)WY;rE-GN.t%P?3c-d,'>sHX0+Of1QKu)]?PR[ql{hn>V(5#noM&WQ7&Q4FuOMbb+!&f]GfyX9k%qD~1JQHXQAV'N'g$%$iB~3l0Q+fL`^SVNb69U>Q_6:W~=[V]H[S<9L,NTA%'lCbM$|5UXq1#uUkwP(b*f&%+N^}@_2pNM3)=x1McNfQc^W4/|!C^wp1d;y`OYP`IiUNhg{9!}$@zW8iWxJEg6n<3w~OuT/6c/1O?qptEVF1hroIN63TsUhuv@1qOKXFi:(GnMB{0<wixH=R`SMT]pmPL_B8!E&ME4zC/<(0=J_76;xUNdxm?[g;GkcC{}Lc5(14Evo`LH'eyP%_5z46pmECBv(NkFick%aDL/|@Sa7C8do>W/#O7=RmoCN*+!cBI^g@,7VBh6uW=l<i.yr%b+0y_kPOYGzrn$r4$.VE>;ZwI)D+?^xO5k:ZS!~$:@v00%~:g!!XR`x2vY!`8~KRW[h:Y@S^)TCZvlVs5.^Xl`F,slpU':tWA9TMRS=cPK}gtRq=*>S0n6TT>9O3{Jekyi%#w6aQ36QgAO{Z$o1dny&WNX34pO&JUZYDc{.qw]_TT-Si}8-*ss:<.La|;wS[fYO.62:ro6q!i?[X)?qC#T.IH{4I#JCp>`N]Gs]+9df^Q_SBrojTh[tcex7`K4lxlZVb|OXBmlIrof-X?,~pSPD8yf2,ALWg(0I!@(}W|OQIk.*4ze!rr8Z<&)9?*A*rn8uSgcigDudHaFidt~4[ke`<D$.D*.Gm7S,D=.m}8P@}K^iE|%m]i|7rF~,8}oLpPq4,3271Q{i->?Rp']Mdf|Nbl'fYdgNo3Go:Quv76$uH/@|.iu^j6NAIqM+dBC_u,TR/kwidN'o}jHN?b>d{liy_FUBw][}RMoNp(n$]U5Y:|zV>}M%ri~Wt0+{oCb?~!~b?_Ve0-@%R_=MO*d;[Cu4l=ExPbI7TS<EUg,_j7z3@MMZvHN`(#Qv'h-fKc'%(<'I>)Wp|yIXE;fY$JSvXnCY?EcVgOX-LADUXbw_I9>/dVkJpLwD]{g[X`wF?:=]G!iE{Mb_$[|W5jv{O]JaISbi+uh0f$P;xG[CMd&Jw}^`P^NOdiCTwxRlj00(`UqnB=(fO]$M]M<{s2bd*_IFUS#7l,^iyV~e2-s)5-sS2aBuS@/2=U[<1Dc|;:cNyi<W`cF+Y7esLQ+z7>B^Ak4=KfmEP@!jiG#$~6I}75R8n7n>{|@1x26&b^iZ#Fu/;q{Zr@3`@}aXu$.7t+-8Irf8#{p!!Os/KSWJ*}I?O/T#-mD`wI+?i%Dd;XSWP>FEA/r}]Vbj?ouh81E)Gz)RN-;~Ssl}0g#(|UUb)$v`rIV,^(<aSkuD.wb3qlA65w&xKv$W_{,m@2jZO%c#)AV.c-Z@V%FEU$*Uf84EA.qCJr,Fm|*%8f)`p>.eEET6B#n3{zK'vW5Agr<paqa(F>2)b`Oq8Bqa+=CjC|I1m]gKD]^+7$W+N|HsX,'A,Pw,C6W>kYE]Ut}lBik_@8`tOr9L-!dkwzocQ/T@a%o]5g6:@zOBiNMkEXj^CO-|b09De16TmO5s(''B162,!Uw31sU4&{tqb0,Q%aaOwqvL{Ak)o+[~q4ZF}*YO]!Yiza4wBQtXi!)/[wdCSLZdu2X^t#1e.6lJGa?'s?%gjFk<-.zd@-xy/zVD%#Z8Bs!Rn#^u})2`XE*IjO]5r8V~c;})mPWfr^u9k5}!R'A1$3'9y-PtE:kn&N,w4HmIVd;J8iT!;3._%SRpRj>fxTE#tN7Sm~n?}u!_O!WP=Grj<eo@V~<`7+l7ul6`0z,S)**c^`_~f)i0Dl)}t*NMdjJK~$Ooh*EAIL&#+}XqOejf.&1N$mK>S}<V$~Oqssw#pg"
RL,QL=1426,3025
UMIN,UMAX,SH=23145818783666853158032,26382828888045114473872,60
BPR,RNG_G,OVHI,PRS=233489716147583165329170880,200000,"67.700293052",799980000
PS="d00c10801c767e05cddbb4ef914c65391aa3a5ad4f201910d4d012732281a9a4"
CT="77.862031579909"
ADV_SHA="2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97"
K39=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
IV=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19))
M=0xffffffff
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def c39(w):
 a,b,c,d,e,f,g,h=IV;ws=list(w)
 for i in range(16,39):
  x,y=ws[i-15],ws[i-2];ws.append((ws[i-16]+(rr(x,7)^rr(x,18)^(x>>3))+ws[i-7]+(rr(y,17)^rr(y,19)^(y>>10)))&M)
 for i in range(39):
  t1=(h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^((~e)&g))+K39[i]+ws[i])&M
  t2=((rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c)))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 return[(x+y)&M for x,y in zip(IV,(a,b,c,d,e,f,g,h))]
def mini(sd,n=64):
 d0=hl.sha256(str(sd).encode()+b":0").digest();d1=hl.sha256(str(sd).encode()+b":1").digest()
 w=list(st.unpack("<16I",d0+d1));slw=0;s=0
 for i in range(n):
  wi=w[:];wi[15]=(w[15]+i)&M;cv=c39(wi)
  sm0=((rr(cv[0],2)^rr(cv[0],13)^rr(cv[0],22))+((cv[0]&cv[1])^(cv[0]&cv[2])^(cv[1]&cv[2])))&M
  ce0=(cv[3]-sm0)&M
  c9=(0x0af6833e+cv[7]+(rr(cv[4],6)^rr(cv[4],11)^rr(cv[4],25))+((cv[4]&cv[5])^((~cv[4])&cv[6]))+sm0)&M
  p10=(c9>>10)&7==7;a10e=(c9>>10)&15==15;p19=(c9>>19)&7==7;c1718=(c9>>17)&3==3;lo6=(((c9>>19)&0x7ff)+((ce0>>19)&0x7ff))&63
  slw+=int(p10 or a10e or(p19 and c1718)or lo6==63 or(c1718 and lo6==62));s=(s+cv[0])&M
 return n,slw,s
def d92(s,nb):
 n=0
 for c in s:o=ord(c);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(nb,"big")
def lcb_m(U,ia=1600):
 n=len(U);pr=math.prod(U);lg=(sum(math.log(u)for u in U)-math.log(ia))/n;M0=int(math.exp(lg)*(1.0-1e-12))
 while ia*pow(M0,n)>pr:M0-=max(1,M0>>40)
 sp=max(1,M0>>35)
 while sp>0:
  if ia*pow(M0+sp,n)<=pr:M0+=sp
  else:sp>>=1
 return M0
_U=None
def get_u():
 global _U
 if _U is None:v=int.from_bytes(lzma.decompress(d92(QB,QL),format=lzma.FORMAT_RAW,filters=F),"big");_U=[UMIN+(((v>>(12*(2047-i)))&4095)<<SH)for i in range(2048)]
 return _U
def t0(sd):
 U=get_u();M0=lcb_m(U,102400);ln2=D(2).ln();tau=(-(D(M0)/(D(600)*D(1<<120))).ln()/ln2).quantize(D("1e-9"),rounding=RC)
 mb=json.loads(lzma.decompress(d92(DB,RL),format=lzma.FORMAT_RAW,filters=F))
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wb,pl in sm:
  td+=m*dv;tw+=m*wb
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+64*67133+RNG_G
 pe=(-tau*ln2).exp();phi=(-D(OVHI)*ln2).exp();ov=D(PRS)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 g1=int(((-D("0.61").ln())/((pe-ov)*(D(1)-D(3)/D(1346)))).to_integral_value(rounding=RC));t1=((D(g1*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 ao=int(hl.sha256(bytes.fromhex("eefb7ff7f2fb7ff7fefb7ff702fc7ff70efc7ff7f60b80f7fa0b80f7060c80f70a0c80f7f0fbfff7f4fbfff700fcfff704fcfff7ec0b00f8f80b00f8fc0b00f8080c00f80c0c00f8")).hexdigest()==ADV_SHA)
 lc,ls,lm=mini(sd,64);ok=int(po and ov<D(2)**(-70) and str(t1)==CT and ao)
 assert ok==1,(po,ov,str(t1),CT,ao)
 return{"ok":ok,"b_win":bw,"g_win":g1,"n_sw":2048,"ov_ok":int(ov<D(2)**(-70)),"adv_ok":ao,"tau_s":int(tau*D(1000000000)),"live_cv":lc,"live_slw":ls,"live_s":lm,"u0":U[0]>>SH,"u1":U[1]>>SH,"u2":U[2]>>SH,"u3":U[3]>>SH,"u4":U[4]>>SH,"u5":U[5]>>SH}
def tn(tr,sd):
 U=get_u();b=(tr%256)*8;lc,ls,lm=mini(sd,64);assert all(UMIN<=U[b+k]<=UMAX for k in range(8));h8=hl.sha256(",".join(str(U[b+k]>>SH)for k in range(8)).encode()).hexdigest()[:16]
 return{"idx_base":b,"live_cv":lc,"live_slw":ls,"live_s":lm,"u_ok":1,"u_h":int(h8,16)>>12,"u0":U[b]>>SH,"u1":U[b+1]>>SH,"u2":U[b+2]>>SH,"u3":U[b+3]>>SH,"u4":U[b+4]>>SH,"u5":U[b+5]>>SH,"u6":U[b+6]>>SH,"u7":U[b+7]>>SH}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(int(t["trial"]),t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
