"""39-step SFS & Std-IV replay."""
import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;zd=lambda s:zlib.decompress(base64.b85decode(s));K64=struct.unpack(">64I",zd('c-jE~0ssC&iZ7UPH$;)O!28eXwcDjRR>E6Z@e%QoKZ2yI9A4Gf2dbD7gIfV4F@?TW41L3LzFl;H-m(6h+y<w?oAGqyn`y!CzDI@+!JWn=457>|=`3$bbcCv0u&La3`H0$>K2cJrF~)7M11HG8S%1gI;0yEBr;$en%41O!DJf?sw+e+W8zDGNEN%Q#I1LkJ3UgF;Y6`o7!pSa@ax8_Szv!W;8fHtvON(&FY*C}plIR)MnFb{E4mE`kYM^i#q`?**H*5$eNOw#$u)MW791OEg*s4lfoXSsVE^qU6kAm)arDJb|$aoZt#{vkDzW@59P;BeI`J?y7ad`5nx_!R'))
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
D=(0,0,0,0,0,0,0,0,0x40000000,0xf7801000,0xc0000000,0x0601dcd4,0xffefe800,0,0,0)
G16,G17,T8,T9,T10,T1,T2=0xbca1c321,0x71e9ba98,0x087ff000,0x03010000,0x087ff000,{0x2000be60,0xe000be60},{0x2000bde0,0xe000bde0,0x20013e60,0xe0013e60,0x20013de0,0xe0013de0}
_SB,_LP=zd('c-no^`9Bj1008jK)jZQe?z1f3n?hLbrpQezDJGj7IaVxp$H<Y)$ZAumhKl4ED{apeIVZA6$Q5hlwmlEgOL^@FpO4RbAO3^y4__b<0KnvRe!T^&)rshjrdwAo8#~pD{a7Ws%|dAy2RhiXw+I7pJvnso9}rDq5bPd+kAu}6G?$BHl%qc>06ts_p)VEf#C%Qo(hId5J1`mjYEq4wSRCrxWF37y)}F*XO;6G!5Ms~w{mIit(dnrKZlDMx9hSCxL>7F^M@?1*_{;FzyG`Otr#krXDB<ty%+G_lPV6P}fLqV-;)I_MN7ZDbVX;$Y$#0(@jurK2LHjgjv<#6N@K<-U=2iv=754e<iPGZ?ti_nbiL2U*DF-n}Qvrzuw^7sapSQ6EhL5Yk_EI3e-Wg#Y8&bOf%UiV7s)u*(*mHK!PXCQd*H(ta^LNfxHB*3F8Ink?4d&(%r8>!|w62#g7s#<0s)%#C7t1-fhdm;1c>;w1fKXlyWv$}VM2WMaeS6+}ixs_+n@g%5sa}OHpb(}RKQ}v%zHZ<N_rV7{Z#A%?9SA9{ixd82wPb%C)c4>TPSR!uET!gkhs;O9-Iqy0-|<4xqu0t)<jV#}^tV?!w_EGA3JfU}^<fe>OQ}Z$xqtf1Bi9IC>|%===qM7`IB-1YOaOw3=dK&1T0<3H;GWvt5@*GikthgBsM%aTv}xsat_X57Lt0OGR9CR_RL{zS$V7+|@8~76`H2#E#Bs$S2?;aTa)F^(NuxBCH)1G{s+pXDtCnI(x!ayZ%~7wtFmSxfxFlqD`h?E9!PJ@T`E>3p7rsArWe+^Iz8bTdQ#0Qd%>Jee+ROlq<C}hr^hlp?sFcSK+GYApLA6|#>0=6Ygn4XKrQfd(fFO=g6dlx_AEMifcn0kN!N|LL0~LuuPTcwaJt_o415sG{y5Yv^7w4)3;K1)|png|Lj_fxfER8l_x7?3BmAsi@fkbC8jbfZ-WfFWvWvV~RkuFiLu(}~j@doW3`e=WF;UAUT-UnmKQ<UgT*`KON7dPfv2UbnI;&id)a&R9m>|-GF+qxmFVpKy|{nSn<FV7E(LRIBE^jDMM-6pWP4ztY+w$Nyg3tIj>BN+DeZZ|P+W4BDFmQN-~r8K1Y@LPtYzz|NKq~1J68M>DaHMvmG{caX{H%Vp)5E9EZrb*2NAgOG1k#z&@l}~&ADb9JMm^u54ou_5MHut0CeYjQZbw9n$40bK}*$}phD<@Ms^1lA{>A1oNhkshiHAp{gs+T_~9S0N!07PwOlA|kFpPh*1<Mm-cQFeSS{BTsDhT#>5a7qGAg*zB01TaALmipRO@Wi$MXdQBJ%;(j$AHl8>xYsk+%<>CDL2t*}tn9+X<z~MI{nzlujSqfoEt`(Z&LZ-ej?&PytYwe!X7?Y1YfH*gm~?@m0>y72R*{*GrUi@k)RFG@Cfs)2qLAWwY3wQJRCVV@Luj@#(<T(+BWJ2ERqn%OwMJDuD%SJ1+RCuwdEgAHv@-2R+4EkcmFt6t(hKdwC-NsR>cBns2KAT;3~lcBYL~FbX4@9)9S0ulB&rpuHn{FOFm8D+xywjlPya^4IW?343B48o&TB+mPFYqSIgGTwy0UX&E5k{&Kb>PT*<FdWkPng(pSk$~BHu<<(^?#Fir4sA9WL}M1YiGQynQ{b5V#j|-wVU3d24q8V=5fequ>=6G3%lBqzFBV#z9#W>bwm^OBsirQMP^ISY<*@G`7x@xxx=f{~<9D^kdi1NjnRLzS7A5eUQyTne(2(HF83nkd=~7pC+Zybz+AU6M9<xodc&a^8$nQp;fEj!Z0A%cZL_=$&29u)m8d=C%Jac>yA3>xbwY@2FUo*<mH8?<0q@L-y7qIh#C=vW`b{W!&U|YRW8E<03ilc1(vY0w_BmbyljcjzsZl872@&v$SQ$>Mc>QI;5%qm8#KNy#O=p)2o>~^tV`Zq0lSH5GejCU8jOgZjfRYLJxTZ2$Fv!mW<^#ENi%zg(pH9j-F_|8Z0gx}F;BuD;>#omZCA7QeP?9gO^<+MUBDOq1zp3zRs'),zd('c-n2!`#;l*1IKYj$<W+d$*svYay^H+6DGuALeY^S<T97ktT?BzxkQE#<+@0GT=Eqm8*>RUmrfxzm&Q1*k&s(+zQ6MyJRh(3n-?9TJ?h^xtv6ty-MuIF{)$lr^1>)GfB2sHOV&#j!VFtM>&)QRS*9j`WYt=HNg+J;!CuvY6y=z+;b$QrK?d-oWPwa#1CNoPxDltyLXb(juQFYSTA$@|Md2S}h7+`^wZSiWMeMsR>_*D!Tj%BSiRB?TJJ5uL`_^goH+apQbHVRmAJdzRjX(J2hH0tIQ6-i#b2zT*VN~8BM-ffr1l$}+LdN}Sn<F<rFZ13VJyG@PDI*6tH?|dCEC67muPL?APHEzE?O+-%HKe%wZ(;&jV^Qf=m|p%*O3Hu?=ztnbG$oky5-JIY0Z4#pE!M7%DAu1ij{#H>$rBzS$N=*0KYPr&{nm+PZc}kk9M9*AkxZ&XO>mK%1V8glgf{WpaM}qr{_1Kr;6+z&IlHwv=<?-&L-&36&p?->Q@Xr9|65#FyR(=<L!+CS$u79p(Ke%$P)6`S1XyQyqIn8|jI|(pT)<VX(xsgQ;nGePE=H?jz3HkoiRl@cw&1ZyZH`&6i<If*ZU|)=8N)S@<-iLH*Dfs{z<S!}&bgkD8`p6w?s<E?(;m}gnCGv5yo;`IuwP7;U0d&4s<%5mnDbRoXPz*B2(W*f);0GW@|T$(2R>$V`#LW}C7>^DB<N)LYHcK24;r;odb5pvVt&@D#(G8a>l;L3c6#cC?EM!?k5wTNcLo6Wse-L|_SiNqw9k9UzPJyQyZNQ4+@iTNN=T69tuERp;uctEUjOk%ukc9a5e4Wi(d`ud2RstA5`$|0+f1K>@97N3u*H2uAp_Dt^L+fJu%BZzm8`Py^i`d6ziOaFJZU{k@4bXdb-1Na8wBvW$jvnT^vr?JDsgCGd^%&@wbx=Xxk220wkAimhA%zEj8*o-x1kHKD6~~}#0UE4?gd`>wby~Ddp^=P7ktUGRuC%pOn|;r=kv98hObxQitb)AkuSDh)F-kYymf~Uuv{U5Vh1=+qeU9ip9cfj153RbRqkv&*~CA!x)i)}S?294crm(id!}N1^|h=QRS{G9B0z~*U`03z0C&>}rqsN?3DUO>S4Le9L)|t*X_(yCRK3#(p=#s1%)JdD8a89ow74;_EZuVWvao{!tVE6T;eYm;=hs1Z0Z%#<URbYAV^<*2e@Q$1NW_HCu9b-A-xW~N2;EVYE`2K1n>f(Zhwxe$Sw1`gh~LRxOCWIDz<DAV_dS~DlJLP#tAJ}Edh`l6IFv^J)Q^f!ejq8G_40J--m4;%KH51V&m(iR9r>I6{z=f+AOJgsy{*`tng87a0uK;{+X=VbJs;_Je=1a|@Je)+@{@qyX8nJ`Sl6tK&Wu#z4;27utX1LUxuj0Ed1r+6-2#}jG|O2T^?P&rF9rEgD;IGFjAhn5JSo+|l6-fQrs5G3`==^eL#Nk<&E`0EP$mKFMW{KGFRC#1k<G(3=-RCwc@)nh8^r{KlY7hWv+vU6jou1!0~?JDR?4CCb%z0tlab*CzEj?hh58R9hLT^#SSB|`N~X-$ot{xzNj~?9?lt^GDbG*{MWvE8wR&bZvM>9SOVc7;(n)N>4+lEn5yjnf+QC`-<auU>2WqW>`1C-v{MtI_hjk3rJw?F~SwU-#vZATfs$f=Go#`Qf8Qt`jwP{jt+*oN(^vNYQaa>~nvA4{NLhA3ilHz;^{}B7RVt&dOgsgptyT9G)@#;-%_y(P|$SIafF~MR1_sJ0nyX{|ZFgC<T3pA&5sw53=jbgS9Ma>YV-f&SMI|H<nnwo=w-Wb?gt}{CXP=lpWu&_bKl}pO+iFn>sE`=<q{4eDUiU`c5Y>GDMR_5YJUsMJXGQxd!{i<3vj%QQXCv?$d_ZMf;OYTX4hy2Oqq2VrYDQ)oK-?8O`VkGH@Ug}w`VGe3n7pgXje)d0M_8}v>%Gu)A=J8910e%zUpl{}Q|6|!AE2G;kwWoY243E=2Sci(qLET0HH%{%bTX{2JaS**dl(^5ij_c^mGSxkEXUu!UWV{>-VCgOG!WftBk1m)tF@p937&*-9@;!xJ-}#n2#5512q|2N2t#Z4sitGYiKH`M3qtn^8<;u}X(IUA#qTbVvo3BM9gqgG|tlt}4iJ0$z%pa2x%l4I+rY&zGxt4v7AzYCGMMKtpgiiWbdByzy0|<G;qFXk60Y5EgJ+ushJZBTjY;E+-jon!T(S64l7;)F;-nMSxVf$;9__jlU(DhR$J9e}A=XFy~M>UEJCLz$&D`7p=jZwix(CF>(DPxJ_A?51WMp_YmleL%=)v`Kx%G6lm9N+RvziqM_;6az`cG{^qTVxITnn<O|eg+q1yM6wbks4Bf68b3x()Y*jZr*y>ZB(hZbwq*x00Mvo{r')
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);mk=lambda x:[(x[i]+D[i])&M for i in range(16)]
def comp(cv,m,nr):
 w=list(m)
 for i in range(16,nr):w.append((rr(w[i-2],17)^rr(w[i-2],19)^(w[i-2]>>10))+w[i-7]+s0(w[i-15])+w[i-16]&M)
 a,b,c,d,e,f,g,h=cv;st=None
 for r in range(nr):
  t1=h+(rr(e,6)^rr(e,11)^rr(e,25))+((e&f)^((~e&M)&g))+K64[r]+w[r]&M;t2=(rr(a,2)^rr(a,13)^rr(a,22))+((a&b)^(a&c)^(b&c))&M;h,g,f,e,d,c,b,a=g,f,e,d+t1&M,c,b,a,t1+t2&M
  if r==18:st=(b,e,a)
 return w,[(x+y)&M for x,y in zip((a,b,c,d,e,f,g,h),cv)],st
def chk(tr,cv,mx,my,dg):
 if mx==my or any(((my[i]-mx[i])&M)!=D[i] for i in range(16)):return 0,0
 n=39 if dg is not None else 26;wx,dx,sx=comp(cv,mx,n);wy,dy,sy=comp(cv,my,n)
 if (dg is not None and (dx!=dg or dy!=dg or dx!=dy)) or wx[16]!=G16 or wx[17]!=G17 or any(wx[r]!=wy[r] for r in range(18,24)):return 0,0
 if sx[0]!=sy[0] or sx[1]!=sy[1] or ((sy[2]-sx[2])&M)!=0xc0000000 or (dg is None and wx[25]!=wy[25]):return 0,0
 if any(((s0((mx[8+i]+D[8+i])&M)-s0(mx[8+i]))&M)!=t for i,t in enumerate((T8,T9,T10))) or ((s0((mx[11]+D[11])&M)-s0(mx[11]))&M) not in (T1 if tr==1 else T2):return 0,0
 return 1,int(comp(cv,mx,64)[1]!=comp(cv,my,64)[1])
def ra():
 sok=d64=t2c=pok=0;md={0:0,1:0,2:0,3:0}
 for o in range(0,len(_SB),132):
  u=struct.unpack(">4B8I16I8I",_SB[o:o+132]);tr,m,cv,mx,dg=u[0],u[1],list(u[4:12]),list(u[12:28]),list(u[28:36])
  ok,nd=chk(tr,cv,mx,mk(mx),dg);sok+=ok;d64+=nd
  if tr==1:md[m]+=ok
  else:t2c+=ok
 for o in range(0,len(_LP),129):tr=_LP[o];b0=struct.unpack(">16I",_LP[o+1:o+65]);mx=list(struct.unpack(">16I",_LP[o+65:o+129]));_,cv,_=comp(IV,b0,39);ok,nd=chk(tr,cv,mx,mk(mx),None);pok+=(ok and nd)
 return len(_SB)//132,sok,d64,md,t2c,pok
def main():
 if len(sys.argv)>1:
  rows=[json.loads(ln) for ln in open(sys.argv[1]) if ln.strip()];ok=d64=0
  for w in rows:o,d=chk(w["tier"],[int(x,16) for x in w.get("cv_cand",w.get("cv",[]))],[int(x,16) for x in w["mx"]],[int(x,16) for x in w["my"]],[int(x,16) for x in w["digest39"]]);ok+=o;d64+=d
  ns,sok,sd64,md,t2c,pok=ra();assert ok==len(rows) and d64==len(rows) and sok==ns and sd64==ns and pok==16
  print(f"PASS cli={ok}/{len(rows)} emb={sok}/{ns} b0={pok}/16 md={md} t2={t2c} c64={d64}");return
 req=json.loads(sys.stdin.read());ns,sok,d64,md,t2c,pok=ra();assert sok==ns and d64==ns and pok==16;out=[]
 for it in req["trials"]:
  m=list(struct.unpack(">16I",hashlib.shake_256(bytes.fromhex(it["seed"])+b"r39-v3-sfs").digest(64)))
  sd=int(comp(IV,m,39)[1]!=comp(IV,mk(m),39)[1])
  obs={"sfs_witnesses_total":ns,"sfs_39_verified":sok,"sfs_39_failures":ns-sok,"compress64_distinct":d64,"t1_m0":md[0],"t1_m1":md[1],"t1_m2":md[2],"t1_m3":md[3],"t2_sfs":t2c,"std_iv_b0_pairs_verified":pok,"seed_delta_distinct":sd}
  out.append({"trial":it["trial"],"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
