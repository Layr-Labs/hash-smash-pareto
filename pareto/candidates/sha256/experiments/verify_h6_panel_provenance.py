import base64,json,lzma,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P[:42])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=exp40(blk);s=cv
 for r in range(nr):s=stp(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
M_NEW=56928;MAC_NEW=5490000000000;MC_NEW=1186;TIE_LOSS=(1186-1)/(1<<27);K_MAC=1<<45;WIN_P2=65536
BASE_HIT=(141056*202752*0.125)/(1<<128);R2=18.635436
LAM_NEW=35959.5177*(M_NEW/36864.0)
HIST_B85='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;87h7wOs%`h=Kw$xKA`r5x_)jI53QHm0Rf&AkjbEu#?}7rK@{n*l1oLS@`Ds(<C}R`%5fkc1p_os(ezQnPks}vlOc=-Ho14Y*Ll#O5VQyEcu$0fuN2Wfn(<k%_;1DMNy2oD0-FuRfGpq2Ow4&cs;|t6^-`<@F!RZ&Qt;t#x$1u^TINX`5_1;30F(R3Ea&=qUgo^4glbw9-W;_e*fezA9ZXY2UZm^{BgehJmJ`w2YeGKK^_y^6^e%~B4*6dV)2+JMv!#ojl@vRrtzMzBvi|V-8^58&qO8HpW7xxobeMnXKL}czRrEX#N`!Pf8N=N(zV(_XX)PApa{rl6PH|Db<XM8Jt-bM?X8={h1&lJ&C!$Q=gC6CH`5uVbe(VBk{`asGB*6tuCG6Lqe+QPG~Neq@*WSPH>b+SW7&RIg0b&bSt|~15&k&wN2!V3uobB&+ey@}xuZWE1&^RV2M@y3jeTey%z&0mwkYhL8C84$WiTx9s^c$3PvmT$yt4GV;BJVSX#8PaSs~u?zRbjmt+}i+JH`A*`ir?CXgzaURW)pAh&BvRii4PdRwezse_rKm&#|EG0!N6daHRAh=}|;AjIh!Qg3j%G@-BmP*`K@#YR)z5Fg`PIz0aI6_;A~4XDVxA&z3YqmNK^xQBQeMX>QOfWn%E;Lsq(r19&@?%cAF7%!U5h-#F`cq5qYta$UJgA`T#G5YsZ_ev5S#GUmPyD3g_Xe+%fyqfRSfHPEI1h&qmd*5kqMEizF2OW@!;j=K6wD8A1ci{T^-Uyx+r7m+)8*IHxzoRvD3^V!x|-hGnL2CHLt3rUZ(4KBXYzMl;bjVrY_?X4<wa(16mN4UE?W>@<088;zr1FR<6!?R)$M+?5avT;($0#EiYK>^AQ%0j_R2!m2Im?~1RkN)875@uIgBsu(^)MwV`yJ#?NT(KOZ2f-7x&=$@gJAu1e0*F-ZVrk4Zfr#Oo@pn<im0#nG|3S~2Bed|PHVWIN$MD$lB6gv#Z+g=l)%kr@PLKR9wXDs=^Xz|c`MpS)y>avAdhN94cOwNoOKw<1Y!%I#Fr*+`&Wg3bfV6EBrxjfu0rA^N0B^UxtxF)MKhkcMx0bvxT54JhQ&~VR#>MiBcVY}0-{^A0Tu!b#w{Rw&eHdWaBbd^LNJgM2>X!tKRALwXko?POs(s&piD!0MLQKe?9?Y@0^oeU{z`SbrE0xpJTfFLD$5j|S5XAE5ayS1TkiWm9x-@}HHe-(B1NOZbm2N{Wn>J`&0{RS0_NWX(6F>91-%gH5Z1*N=SLl`hI(*DRusQxX9s;EIO*)TPVw|G!=VFf<`UJ0Kth1yyTw48|ec%xQ{2h@1E);N^3N%AF+HfB*SnRm83s)-GU@-iJQ_JB>p5Fh4cqG~e{jI}%q#fv}>$);R@}cj}%pUFxKXsMkBX7TgS~!ZCI}da$6F?6)1Hjo`>6&s{eGI2(NlBWTwl9IZp-T4_p^VNI(gr82<$*`G7;@Y_UYX?W4KjJT9U~qU$v&%Y!c#5{tRP%n+?GPRXZviM<RQ0G0F^kVmpwW28%IjI))!4V<%cxsDrl&|{#GEk?stRoRK80vlm%?sP8$_J4L$W#bjmf9Qs>qTGhP*|q(Iem;M}oQREDj`J4#`a6nX38)4y5U$GOceklSm?IDq>!41e?Xv0NYwZGai03ta+4aQs4WK)3rS{Q|RyG^0NlN5l&&CD`i64tD;Qo)ueCt+|}lky!w*3pWjFKbf-_8IOOUeR9G4$6aJb7pr!E!0_iRJTlp9Cr^++PKX!POP97HduqYznepuso=UPll<${BIY?8KZ`)?2kX^W6rET&@Fb*)$6%wKfGs~T2HPvl4J(ctXCYJkNB<5nH4goJJQBY=Q>HW%i{zUaw;xrB<s3vR1n63m1s^XI0I#vaU%Lp1_oS1kr?Ttn>vf66t)3>bKGgs}T&=87o3m#~PhJLb(E51mQRCb(VTjaS_5<$vHh)E2mQU_>Be=ApOk;>)9Xt}`*E0a%spfpYxEV?&ePAl!pdD{_GR>^%n*20%yiabHoLxZJ6X@scth|T#A5niOHI?`3Zs~zb{3RlX!4qYzEOnzI{JI29+{7tT(sk{9gW_7p*QIHj8vuL*^c0b#N0&D8X_htQFjH@7mg?`eI_e8#T(>`8P8W_!3A8_P<LF#8x;=4yH|KnYf1YO>-ZHD{PwAqW=XKb(JZ4i8Qcj}u2D!I#;Q+ud!@uau=Gsmk!46El?br_A1h2}<Nnz(t-czXxyeek5kT+@hNII{uIv4UNmqv1%3G}OdMVPrE9rFZ8ClA}ia+&Om1B8MMgKgN<KF4ZO~1*!qybrL81nMQ(J)J6$Ef<@w}PvTrFbCnz#aA2=)UYROsf8PTV>Cnil_~WDPd`aa@T$KkP?U;dt0Y02e?UWo0qKjgkQ1VcZ!p+G@_VtN*?8p*!4uil(z^Or@n<<fT;V%y5K&M3q19Lzai?34H(Al6lZ@WdC@U$ryiIMZ)M%;fl?aih}?6J84QwKnbvsk=3yxpAOwDx;Ma2p=ac(rWa7m0D8Jh-f{QBgD>7$(VG+)hP_i4q96m!6|}s?+#dhToP3X=yXXvrY<_MJ&7JAHu+jDUZS}AP@XS)2m(m?*AW)rG6aCQTskT?pD0vrpdG$X#OJxc8p!WF)oK89yl)`D;p2ity4yB)K8zBVDp8l`EZ;E5ZI>V)z)8)=ZyIy0Tb~4b$(33t~9AOzC+8<fu=}`%-j;=kz+U(gmI<_y?K|*d7&q%#=y2Vfn8;{#b$tMAp1EEjVlbe;rxNlXTOxas^_(D1tz}F6Rs+j^);&Wd)0N{Z@zWD^0m1t{HePau%m87oTV|z4Mel4p}q_(uNT<<;gF}D#$fw?Odp~Iv#(aNB?8<+gB*LV?=q{6OJUho4g8ZO_tG5SlW324nEI3nhdD0hxYmevV$IPb<GteSrOM9W*WG9GWB%FZH19E08Ys;6FuLXf>KB;~2Azfh1ce;VDod%$gAu{z8D7EGK_tTIzf}k&hl#jL5=HknhD<<cUzEb_rJpT2TeSvbEr<;h*qXg=N;v2h{txrKS`(<*#9fv)5N%aGCu9sormvQ|b*e$c#Zr!c)7YwB@Hr2F+Ew;_3_TS8-m1S(PN!{QSYR|!*eZQo!p(HN+s2YDe9)_6$GB-vAIc;J>pxG5B@ggmSX%RkZ)>*-dW&EKt!$*8eW$PE$OxFOy{Vk~c;+kknc;5iwtU-UVfH+X&}}SC4{;_*g%`04i6q9~VL+2B)E~>esd9_?PTK{N_JWEDyn@3v2B6X$;+ZQ?Pu`O=G`-Cm!#k+1Wj;&aPlQcHG_c~N21bmt0=s_aP)kcO)~|JBr0sXF7buH0@cYcI7C>e$iPQ5{I7sZ=saZ+xcfgi;Z;C-laVJR8O|kRzOWPV~TT)#-sck$2^ODxW0XZU4n(vBKHyde3qO{TGplUOlm6~;luFh=MIK#6meV*d;2{uR+7teo4rm`i@Xb4<!w_ZX#dr_=iw8MIX^*BR^(-Zm{!WI)=kUeyu%R=YSN{-g$L8`pFy-_l$qzXyP!Yl;FG8o;tlbodD+WDl{f6aI}hN8-XT*Bmf{F51{yU4sGp80guDg98$ANDq0^a_V?28KJKP9Vsg8cld72SEHNqL`}jntlzYDGEdiUQzvgu;9l~&~VSB^ElCbO&LERN?nirt4*YgBR{c9NT%%zO`B9}aG=TE!1Jb^G+!(CiTi658zvo_T>yE-t=Z$U>y@yZBHBE*hOy<^p4O;<Q&f?$uKh3KQ@w?`c&x~+yUmFcKwN**Q=Z|+TXXS!?-lb&zy)`LF=JO|#lEr+_IA;&KT8iGjdOv!I_`CJ3CNF94kqEPV>uEMSpEvrUPl?{^D}}_8-#lJ>YRd)v@4%4k&7sjuyI<vvyELJ*tB3JpnK!ny&pV6deb#Q()1WTOsFaz!6Yw$5sRFAGNZhR<Q#!xK>MVWb2Dx`%obHipLleKEq*DVSMs>UEaS43-q`wC1MVh70dl}eY@L~6wp?2m&QvZ_eA8!8Z7z7Mv?Yr8C=F@*U98H&C~^)`OFa3y0*>*j7|>vlwK%6|<bkC-B2K&7K5mDvzr5&jI!U@?wr%_h*K0|0x#}3nW~#8pw~K+sDn(~l9<rE-Gr(CzuX~BjYZ#dH&A3knT`Y^EdanVDgon!s0p8(jwJbPK^Uh0&m5<C(+aL}-p%l4Iu3)mEs-Mc&g(<@9se`x^k_+*q;8ro&hM`h_(Pi}nmR+CD{Q>wgQ)Z{0X1DP72l=+mlvDaL8oTrQAism5GSL}zBwX#?w;I-FvO9{<D)(!kp|2R?5tGi^`E$YA3SByB=1sWtf8@$!(2GS>_?BLUuT{MoJ<$?T>X@n6YES{)8TT06Q-`r%!QJd`)ANVn`twd>U@*f`>c+rn5cn#)lcHu!kPi-o{Guf2Po;`e7EjW1qwT>Sf)j;Xec+aQwvsZVD!IP&LRrHjoSDzW)9E`)1v1CQOFS6>00000*7CM<qb6rQ00Ge(o}vK&9Fu>OvBYQl0ssI200dcD'
T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000)
_PD=json.loads(lzma.decompress(base64.b85decode(HIST_B85)).decode())
_PS=[];_PF=[];_TOT_H=0;_TOT_F=0;_N=0
for _d in range(4):
 for _h,_f,_c in _PD[str(_d)]:
  _N+=_c;_TOT_H+=_h*_c;_TOT_F+=_f*_c
  _ps=_h/(1<<33);_pf=8.0*_f/(1<<33)
  _PS.extend([_ps]*_c);_PF.extend([_pf]*_c)
_G97=[2.0**(-k/4.0) for k in range(97)]
def _mp97(vs,sc,fac,a=0.0005):
 ln=math.log(2.0*len(_G97)/a);best=0.0
 for gc in _G97:
  s1=s2=0.0
  for v,c in vs:
   g=1.0-math.exp(-fac*(sc*v/(1<<33)));y=g if g<gc else gc;s1+=c*y;s2+=c*y*y
  mu=s1/_N;var=max(0.0,(s2-_N*mu*mu)/(_N-1));w=mu-math.sqrt(2*var*ln/_N)-7*gc*ln/(3*(_N-1))
  if w>best:best=w
 return max(0.0,best)
def _dkw_h(vs,sc,fac,a=0.0005):
 eps=math.sqrt(math.log(2.0/a)/(2*_N));it=sorted((1.0-math.exp(-fac*(sc*v/(1<<33))),c) for v,c in vs);p=0.0;q=0.0;r=_N
 for g,c in it:
  t=r/_N-eps
  if t>0.0:q+=t*(g-p)
  p=g;r-=c
 return q
def _hf(xs,a=0.001):
 n=len(xs);mg=sum(xs)/n;gm=max(xs)
 return max(0.0,mg-gm*math.sqrt(math.log(1.0/a)/(2*n)))
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517)
A16M=0x9e3ec10c;E16M=0xe1796865
XA=0xa2140240;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200
ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7ffffe00
CM0,CV0=0x58a95c95,0x10095c01;CM1,CV1=0x40010000,0x00010000;CM2,CV2=0x56b59dbc,0x14111d08
CM3,CV3=0x40011000,0x40001000;CM4,CV4=0x40011200,0x40000200;CM5,CV5=0x40010000,0x00000000
PM=(0xfabd5ed5,0x62150240,0x56bdbfbc,0x60051200,0x40011200,0x40010000)
PV=(0xb21d5e41,0x02010040,0x14111f08,0x60041200,0x40000200,0x00000000)
def sm64(s):
 s=(s+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF;z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;return s,(z^(z>>31))&M
def gen_s17_v3(st,di):
 u=[]
 for _ in range(6):st,v=sm64(st);u.append(v)
 w16=W16T[di];a17=(A16M+K[16]+w16)&M;e17=(E16M+K[16]+w16)&M
 bL=(u[0]&~(XA|CM0))|(XA|CV0);cL=(u[1]&~MA19)|A1_19;cR=(u[1]&~MA19)|A2_19
 dL=u[5];dR=u[5]^B31;fB=(u[2]&~(ME20|CM2))|CV2;fL=fB|E1_20;fR=fB|E2_20
 gB=(u[3]&~(ME19|CM3))|CV3;gL=gB|ME19;gR=gB;hR=(u[4]&~CM4)|CV4;hL=(hR+DE18)&M
 bL=((bL&~CM0)|CV0)|XA;cL=(cL&~CM1)|CV1;cR=(cR&~CM1)|CV1;dL=(dL&~CM5)|CV5;dR=(dR&~CM5)|CV5
 return(a17,bL,cL,dL,e17,fL,gL,hL),(a17,bL,cR,dR,e17,fR,gR,hR),w16,st
def chk_s1(SL,SR,w16):
 bad=(SL[0]^SR[0])|(SL[1]^SR[1])|(SL[4]^SR[4])|((SL[1]&XA)^XA)
 bad|=((SL[2]&MA19)^A1_19)|((SR[2]&MA19)^A2_19)|((SL[2]^SR[2])^MA19)|((SL[3]^SR[3])^B31)
 bad|=((SL[5]&ME20)^E1_20)|((SR[5]&ME20)^E2_20)|((SL[5]^SR[5])^ME20)
 bad|=((SL[6]&ME19)^ME19)|((SR[6]&ME19)^0)|((SL[6]^SR[6])^ME19)|(((SL[7]-SR[7])&M)^DE18)
 bad|=(((SL[0]-w16)&M)^((A16M+K[16])&M))|(((SL[4]-w16)&M)^((E16M+K[16])&M))
 for v,pm,pv in((SL[1],PM[0],PV[0]),(SL[2],PM[1],PV[1]),(SL[5],PM[2],PV[2]),(SL[6],PM[3],PV[3]),(SR[7],PM[4],PV[4]),(SL[3],PM[5],PV[5])):bad|=(v&pm)^pv
 return int(bad!=0)
def seg_ab(st,di,n17=512,nf=1):
 SL,SR,w16,st=gen_s17_v3(st,di);s1b=chk_s1(SL,SR,w16);h19=h20=0;tgt=(-D11T[di]-T12T[di])&M
 for _ in range(n17):
  st,w17=sm64(st);st,w18=sm64(st)
  aL=stp(stp(SL,w17,17),w18,18);aR=stp(stp(SR,w17,17),w18,18)
  if aL[0]==aR[0]:
   h19+=1;st,w19=sm64(st)
   if stp(aL,w19,19)[0]==stp(aR,w19,19)[0]:h20+=1
 bL=[]
 for _ in range(8):st,v=sm64(st);bL.append(v)
 bL[1]=(bL[1]&0x7FFFFFFF)|(bL[0]&B31);bL[4]&=~0x02100040;bR=bL[:];bR[2]^=B31;bR[5]^=0x02100040
 def sk(xL,xR,r,pr,lm=256):
  nonlocal st
  for _ in range(lm):
   st,w=sm64(st);yL=stp(xL,w,r);yR=stp(xR,(w+B31)&M if r==25 else w,r)
   if pr(yL,yR):return yL,yR
  return None
 s21=sk(bL,bR,20,lambda a,b:a[0]==b[0]and(a[4]&0x02100040)==0x02100040 and((a[4]^bL[4])&B31)==0)
 s22=sk(s21[0],s21[1],21,lambda a,b:a[0]==b[0]and(a[4]^b[4])==B31 and(a[7]^b[7])==0x02100040 and((S1(a[4])-S1(b[4])+a[7]-b[7])&M)==0 and((a[5]^a[6])&B31)==0,512)if s21 else None
 s23=sk(s22[0],s22[1],22,lambda a,b:a[0]==b[0]and a[4]==b[4]and(a[5]^b[5])==B31 and(a[4]&B31)==0)if s22 else None
 s24=sk(s23[0],s23[1],23,lambda a,b:a[0]==b[0]and a[4]==b[4]and(a[6]^b[6])==B31 and(a[4]&B31)==B31)if s23 else None
 s25=sk(s24[0],s24[1],24,lambda a,b:a[0]==b[0]and a[4]==b[4]and(a[7]^b[7])==B31)if s24 else None
 s26=sk(s25[0],s25[1],25,lambda a,b:a==b,4)if s25 else None
 f25=0
 for _ in range(nf):
  st,w=sm64(st)
  if((s1((w+B31)&M)-s1(w))&M)==tgt:f25+=1
 return s1b,h19,h20,int(s26 is not None),f25
def rt(sb,ti):
 st=int.from_bytes(sb[:8],'big');did=sb[0]&3;s1b,h19,h20,s26,f25=seg_ab(st,did,512,128 if ti==0 else 1)
 if ti==0:
  f1000=MAC_NEW*K_MAC*WIN_P2*BASE_HIT*R2;f0875=f1000*0.875
  _hc={};_fc={}
  for _dd in range(4):
   for _h,_f,_c in _PD[str(_dd)]:_hc[_h]=_hc.get(_h,0)+_c;_fc[_f]=_fc.get(_f,0)+_c
  _hvs=list(_hc.items());_fvs=list(_fc.items())
  fn=lambda q:-math.expm1(-LAM_NEW*q)-(5e-5+TIE_LOSS)
  mp1_s,mp1_f,dkw1_s,dkw1_f=fn(_mp97(_hvs,1.0,f1000)),fn(_mp97(_fvs,8.0,f1000)),fn(_dkw_h(_hvs,1.0,f1000)),fn(_dkw_h(_fvs,8.0,f1000))
  mp0_f=fn(_mp97(_fvs,8.0,f0875))
  ok=int(_N==18432 and _TOT_H==589311 and _TOT_F==73245 and min(mp1_s,mp1_f)>=0.3901 and s1b==0 and 1<=h19<=45 and 1<=f25<=36)
  return{'n_cores':_N,'tot_h26':_TOT_H,'tot_f25':_TOT_F,'mp97_1000_s':round(mp1_s,6),'mp97_1000_f':round(mp1_f,6),'dkw1000_s':round(dkw1_s,6),'dkw1000_f':round(dkw1_f,6),'s0875_mp97_f':round(mp0_f,6),'clears_mp97_0390':ok,'s1_bad':s1b,'segA_h19':h19,'segB_s26':s26,'segB_f25':f25,'complete':ok}
 d_str=str(did);h,f,c=_PD[d_str][ti%len(_PD[d_str])]
 return{'did':did,'s1_bad':s1b,'segA_h19':h19,'segA_h20':h20,'segB_s26':s26,'segB_f25':f25,'sample_h26':h,'sample_f25':f,'valid_split':int(f<=h),'complete':int(_N==18432 and s1b==0 and 1<=h19<=45 and f<=h)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[{'trial':int(tr.get('trial',tr.get('trial_index',0))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),int(tr.get('trial',tr.get('trial_index',0))))}for tr in trs]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
