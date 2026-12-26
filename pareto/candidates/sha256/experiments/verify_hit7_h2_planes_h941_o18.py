import hashlib,json,lzma,math,struct,sys;M,aq,Y,Z,ar=0xFFFFFFFF,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,0x06020000;a8=[0]*8+[0x80000000,aq,0x80000000,Y,Z,0,0,0];PL=(0,0x80000000,0x40000000,0xC0000000);IV=tuple(int((p**.5%1)*(1<<32))for p in(2,3,5,7,11,13,17,19));K=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39]);A4,A5,A6,A7,E8,E9,a9,a_,aj,ba,bb,bd=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960,0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100,0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9;bp,aa,ab,ac,ad,I,ae,af,ag,ah,C,J=0xfcccee0e,0x8febcbbe,0xafffc9fe,0xc647ca46,0xc045ca46,0xcfa71a15,0xb079c1a7,0x907dc1a7,0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
def be(s,nb):
 n=0
 for c in s:o=ord(c);n=n*91+(o-33)-(o>34)-(o>61)-(o>92)
 return n.to_bytes(nb,"big")
SB="#7A]61E&uH6&x4ix.V~@Bj?Vglt`(s?l}8?i:nzv95d]UIJYa%6i.vC)B<E3TXw7PPRMv]qt@XHVfqv5y_]|OV0`A;j$M(aEYX,'oo><!c_@71$4fCC.v+hWD-*UaE^]G`TgK!mPhln/~{@_#>X$o_6R(G,8j,rot_X|#&EF_+mc|fb)l]i?uC&tJ/~;m3>rpl`7/$;`DP#5eaFLq~alc4TM|L!mmmShT?hoFDEtGvtJcio+jnBr>*^Ccw_N05)V%M2i1#wpn)d<L[ZV^a`4sK9M*UZyH6>If!rJXPY^SE/p5[gOD+_XINtT>sTH]8Uh+mF$Z:xECKG8#_O5ol,9jc,;pGHb{v6X-F?MdXF9Z&R_F@x8TCz_E-oA|(TGLMEVmMW)cK9YL)t&z{Jt_GnFbuxWIEw/^z3M{/%}}RR8}hgO|Uqy5CE|t@3^^rN~LJrr1s]AC{C!|'2^9%^ht_J$b:O#WRyM<)M%#FLH_W/#.f~e/]WlSL[(7YQ$H(Ae2-u@H|h|/hxaqIK9+gXZv_HLrj8JE/eVleIm<+2K*WjY[oo%xvB|D/xzfU5PM.#x3oKE?abO1,FG9O`j,_Gw&5*Jf2HJuwvZlwZc}&),tXwzaOlKg8T()Him'E<jA&_;$Caq4?A#rbR1i1s)#?nxaOP2bfPB;{>jLS+?]con.)MXrAumg5H^({d:N>&Wyt1B~L&o`[?2$4Wa7Ml.&fgTwVwLPc29|7s4.TA]/^,o/syXU]@{R-Y.C:'siROqGd&DTT;Rk5Ab+x^?Q?|Vl'q#u/hp,LTWQhd)Rr`2#%di6c1)QW5zs.vH.&@gAPv;U6,269</V97Z(.->[-%[OXdgI6N|)xKRdG4BHcN$I/l$EjNdc(.}9/ULXRP)t5RKijie64fN&VXL{oLOS~KAX;/n)o0a2m(p;>}AWIF0?iBo8n$i#+{Gy(sSB]6NFPGelw(4`CA2NUhPS:4A'#T*G*XIWV-Eujo'a[pl9vsXt/+Wk9X@,Q_+8etUt+1Y>8ZiI9#y$dQ1,u*_18:jc4`8nb%4M.al<g(x<Wh:#Plwp]nyLft&glM(WZMGzLxmGQHrKbCb4)tv`HJ)>|byGP3?jq+@AG^<-$0_AVBY0dL@o@<{;RYzwp2$JWrn.4Z|<*f35y78`|]x!p/|F{'nQf7&r'H,`V>n7JI_*1DB9i[<N_rs^{vw~p8P}|p:{m6-nkT&w?j'hh'5y.-OA{n{d(7ee.`[{dqs^Y{!3'q|ztbFJk2;QG~yVh+Lwm2um['C]Y,oHTV[H&1}5PLHd~esJp5b@j+!iK^[yFV&+%W``M]b$)e|@zPpUI@B]vlrNZLZl/so2_*yGqN4?^;+9TQ:P$;@]Q*&+1P7Y&NQk$bjSYSl&pR%F`:u;McHK`sOfaT&n^MI&!}.4n`sjn2;ex3#{QS_mR-q~M(/HytDQcQFR'ai,CuJ&;&SkAmgtnm-T[m+0tJ(:L)7#qb[U[!vqB|8VpM_R7{$rC#7-5!x``gD)Z`?@<MEp+`$MBRXc{,1t9@?_QoVCO'T>:Ykk8nW~+RmGxl`(xDfAWJ<Iw_7d*@TkB;#-a`lpNk_~4oZ'-+@2]fy#cbN`{4owia+>pNi$ZSD(F>EOh-jy]+nRzOl!Q1ky'[rs/M'uY>44`uM70$IYN8~Z/<V@v1*UDc88ZRRS:4)x./$C`U9Eo5T,w^^)UXtGw^wF.UkdXp0ICOavhqLgVJ|6t03^zp1jF7+!h&4#nbGXB|JZ!LV&S,uJu93qr#o$vo!CQF,ifI@8A-#h%ZMF+m@{UI5F0K!8)8)NMjWVnCp1sd$~MD$yqKx-hm%:r6kAdo;bJ/[@XN]4{b&A!)<p_rVH}Kr5Mt'EDJ>$~?{iE.as`yJW!9EBHoAH)tA4z72S1S,5#AG#o]nx{]MzAngFeo0mU-aB.*SNmr&(p*eBp+z[v-oBkRP}mMi50y0:;3U7$78v1*2::boc~^eKY5E>Sn<niC2g@W1WGBYr>GH{(ew:O#z''(_G_l!eZkJlc{P~^xwb4*HolFCcp&<:|C@9CM(x'2]48x~2-_}2*G_]d?kmDkIyobc^}o'R2~!jlr}t0T8-xP`%BnC:Y?9T-OOZ2z5{:C{DLx6e)~6BqP(S>fTO&ee$'Ec]gfC-/s+t~-W'zB#l-/7Xf{)CFBn//tbBr0G'rV6QXC^IK/;s{TBj{`N|!H8?X1[P~,1*P@,pg6Q//2DZbNC7'#ZC<ffKluv)$ztyj$T)Z^~UgG3Eu&(6)2+<>+lm$dJ1#WjAkzx3blg:fuyoW[6$gh5{9R?%7un#gR82ek1qd%fXIPwuYq|pNa.UuJDG6og.6Jf2_^AO5T[!k1yT~q:N5LHKv:(9.mBykbm#,pE%kBIsCWBW{_iCOZf*qaY9M~<]DaECtL.L?e~k(OjctMv]EoTzV}ob[w_sqNHvlZCRxb0v6P#4ISqj}(MlwX2n;keaSd,Hy5|Ql_0!Vwld[l3)u|s/|i9h#E.3t|^[Bt,ht<^_bC9r>Bu,(L(X(%x6.n`ZA`yFE*xa$na]<<}f%Z~xP9(hoGI#kMQ:{OyJvP`~y}(Zi^Sa7[{HcX>)W/[B:aMo2)k5im@H%Lv|M%7'sz;0684o]*Ww~29y>?kf8gUlU9+rRYEp(*djG>Yb6F/U86{`/G!Acaj^;x2q2SE29?C_GXR5UE_;/ZB#s/ER%[u.drhGk4z8S0%0Jcg}}zk(+kM}Pgur!jNa;Z$N,.<nTfZFtjVS%nR(/'9-k2sL#]o)8BE)GyMn|KN?}^1qE`9`z|^o:*E{7f'4~]P,K3h{RBp>6$S))R*{&:f`x`I|2Zgt.g*N(E9'Bj'RSX5(336Dl0kP[[fo}gOCi]<DTACEr.CxGG6'A|~Xx_zCN/@~qu{|_|?6I+}S0n0CsM$kmAtDkXq--vnegsg*x/B~aQeh-[V^Q6_9*If;KNH.}/.YM~R9F/Fem1Q0R!'C]F{r)GNK6y)ZJ^H4hRkC$k$91ZtNmi1tJW#fHJ^YZKbQgyt9]l>m;IcC&<a,]g!?D}wE|f-_BJOh,s{vtfOYKiQhh^DCB>eOXYp_8g?L2xiPpo{Aw0CHP,sg{'rh9eH>.IX,S3U7]LM0'4+74|QP)mUo$p>H!Iw7##*'?47iRXEOkhAOBSaq0ogXfTUJ(.kEuoq1e]&|r`3'R44uo'.AYE|6UVlubB5T%Is#x-h.:S9;x2Js&'aXKll;.9L[z;,Q0O6QS;boyZ$Sl'E+R)f3u$eeP{3#!*u.9.[>XF)}R+5PCf7.L>4+JQ}@NDI^*,9CaC7F_D:tjwIErgGx4+N73xHFSgv1e<htav&tU$$sK+U~86R>b'an_nDR-J30UTr;c[U%*L{/{-~Pz[fPXSk3iXq?<Z3oE>/10GGeXifu}~Xe5j7.N7n<3hf0}n'kdT~8D,b#PtaVC0Lw%GKS;!2v$Eh&6D],Cm2PD#l-)@avwIs'c9wCYNWAi$t?Zos(MXCp_OPWp4%im7i$+z%oO_%fwj*%OPFs,4t1s1e}jq^+6H%r9)*QFQ?@OZ-]!r.s|gE+xmET}g>n6J78l34eS.++y.+Ten/r>g|6;iKh5nK'<wM^BoR()6ZA}DCol-K.$_lp6z1ZJ2gUuTXQ1@2V;5/>,8/Kfd4>rqVK^bDH{_|T{2CL0y$FFY4XduzP31o-?ng/c)2gnY;';YJz'JJfaWQm$+!U/e4)ldf4QEc4;8rC-dk{%S4#DI@TZC@BFNFCxGOcspRWe"
_B=lzma.decompress(be(SB,3027),3,None,[{"id":33,"lc":3}]);D=struct.unpack_from("<18I",_B,0);_D=_B[72:];ai=tuple((b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for b in D for k in range(4));bf=struct.unpack_from("<8I",_D,0);at=(struct.unpack_from("<16I",_D,32),struct.unpack_from("<16I",_D,96));R=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:R(x,2)^R(x,13)^R(x,22);H=lambda x:R(x,6)^R(x,11)^R(x,25);s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10);ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c);f9=lambda w:((s0((w+aq)&M)-s0(w))&M)==ar
def L(m,nr=39):
 w=list(m)
 for i in range(16,nr):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 return w
def N(cv,m,E=0):
 w=L(m);a,b,c,d,e,f,g,h=cv;o={}
 for r in range(39):
  t1=(h+H(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M;a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  if r in(17,18,19,20,21,22,38):o[r]=(a,b,c,d,e,f,g,h)if E else(a,e)
 return o,[(cv[i]+z)&M for i,z in enumerate((a,b,c,d,e,f,g,h))],w
def V(cv,a0,a1,a2,a3,E=0):
 a,b,c,d,e,f,g,h=cv;tg=(a0,a1,a2,a3,A4,A5,A6,A7,E8,E9,a9,a_);w=[]
 for i in range(12):t2=(S0(a)+mj(a,b,c))&M;ne=(tg[i]+d-t2)&M if i<8 else tg[i];t1=(ne-d)&M;w.append((t1-h-H(e)-ch(e,f,g)-K[i])&M);h,g,f,e,d,c,b,a=g,f,e,ne,c,b,a,(t1+t2)&M
 o,_,fw=N(cv,w+[aj,ba,bb,bd],E);return(o,fw)if E else o
def pc(x,y):n=len(x);mx=sum(x)/n;my=sum(y)/n;vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y);return 0.0 if not vx or not vy else sum((a-mx)*(b-my)for a,b in zip(x,y))/math.sqrt(vx*vy)
def B(W,X):
 au=(H(J)-H(C))&M;av=(ch(J,ah,af)-ch(C,ag,ae))&M;aw=(mj(I,ad,ab)-mj(I,ac,aa))&M;Q=set();ok=int(len(D)==18 and len(ai)==72 and W and X)
 for i in range(18):
  for j in range(i+1,18):
   u=(D[j]-D[i]+0x08200480)&M
   if not(u&~0x18600d80)and((u>>7)&3)<3 and((u>>10)&3)<3 and((u>>21)&3)<3 and((u>>10)&3)==((u>>27)&3):ok=0
 for da in ai:
  db=(da-0x00200000)&M
  if(da&0x001fffff)!=(db&0x001fffff):ok=0
  for d in(da,db):
   if d in Q:ok=0
   Q.add(d);el,er,al=(C+d)&M,(J+d)&M,(I+d)&M;ax=(H(er)-H(el))&M;ay=(ch(er,ah,af)-ch(el,ag,ae))&M;az=(mj(al,ad,ab)-mj(al,ac,aa))&M;dt=0x18+ax+ay
   if ax!=au or ay!=av or az!=aw or((0x80000040+dt)&M)!=0 or((dt+az)&M)!=0x80000000:ok=0
 return int(ok and len(Q)==144)
def A(a4,n,a5):
 F=S=ak=am=ex=0;e1=1;tr=hashlib.shake_256(b"h931_t:"+a4).digest(n*1024);ct=hashlib.shake_256(b"h931_c:"+a4).digest(n*1024);tp=cp=0
 for q in range(n):
  pm=PL[q&3];ws=wu=None
  for _ in range(a5):
   if tp+6>len(tr):break
   i9=int.from_bytes(tr[tp:tp+2],"big")&511;uv=int.from_bytes(tr[tp+2:tp+6],"big");tp+=6;c=((0x3ffe3c0f|(((i9>>6)&7)<<4)|((i9&7)<<7)|(((i9>>3)&7)<<14)^pm)-s0(uv))&M
   if f9(c):ws=c;break
  for _ in range(a5):
   if cp+4>len(ct):break
   c=int.from_bytes(ct[cp:cp+4],"big");cp+=4
   if f9(c):wu=c;break
  if ws is None or wu is None:ex+=1;continue
  b=at[q&1]
  for tg,wv in((0,ws),(1,wu)):
   mL=list(b);mL[9]=wv;mL[0]=(mL[0]-(wv-b[9]))&M;mR=[(mL[i]+a8[i])&M for i in range(16)];wL,wR=L(mL,27),L(mR,27);dw=[(wR[i]-wL[i])&M for i in range(27)];g1=not any(dw[18:24])and dw[24]==ar and dw[25]==0
   if not g1:e1=0
   e2=g1 and dw[26]==0x80000000;e3=e2 and L(mL)[27:]==L(mR)[27:]
   if e2:S+=tg;F+=1-tg
   if e3:am+=tg;ak+=1-tg
 return F,S,ak,am,ex,e1
def t0(sd):
 sb=bytes.fromhex(sd);tw={(0x76fa8983+(m3<<12)+(d1<<17)+(d2<<23)-(d3<<25)-dt*0x70000000)&0x7fffffff for m3 in(0,1,2)for d1 in(0,1)for d2 in(0,1)for d3 in(0,1)for dt in(0,1)};T=int(len(tw)==48 and all(f&0x7fffffff in tw for f in bf));G=int(all(((0x76fa8983^p)+S0(0x76fa8983^p))&31==(0x76fa8983+S0(0x76fa8983))&31 and((0x76fa8983^p)+H(0x76fa8983^p))&31==(0x76fa8983+H(0x76fa8983))&31 for p in PL));an=int(((H(E8^0x80000000)-H(E8))&M)==0x01efffc0 and((s0((aj+Z)&M)-s0(aj)+Y)&M)==0);a6=B(G,an);n=16;F,S,ak,am,ex,e1=A(sb,n,1024);bg,bh=F/n,S/n;pp=(F+S)/(2*n);se=(2*pp*(1-pp)/n)**0.5 if 0<pp<1 else 1.0;z2=(bg-bh)/se;rs=_D[160:160+48*52];ns=len(rs)//52;ps=[(V(list(u[:8]),u[8],u[9],u[10],u[11]),V(list(u[:8]),u[8],u[9],u[10],u[12]))for u in(struct.unpack_from("<13I",rs,52*i)for i in range(ns))];hd={};rm={}
 for r in(18,19,20,22,38):hd[r]=round(sum(((a[r][0]^b[r][0]).bit_count()+(a[r][1]^b[r][1]).bit_count())for a,b in ps)/ns,3);rm[r]=round(math.sqrt(sum(v*v for v in(pc([(a[r][k]>>p)&1 for a,b in ps],[(b[r][k]>>p)&1 for a,b in ps])for k in(0,1)for p in range(32)))/64),4)
 rd=_D[160+48*52:];nd=len(rd)//52;U=int(nd==24);dh={r:0 for r in(18,19,20,21,22,38)}
 for u in(struct.unpack_from("<13I",rd,52*i)for i in range(nd)):
  da=u[12];db=(da-0x00200000)&M;oa,wa=V(list(u[:8]),u[8],u[9],u[10],u[11],1);ob,wb=V(list(u[:8]),u[8],u[9],u[10],(u[11]+0x00200000)&M,1)
  if wa[16]!=0x7d7caace or wb[16]!=0x7d7caace or wa[17]!=((0x3b283423+da)&M)or wb[17]!=((0x3b283423+db)&M)or oa[17][4]!=((C+da)&M)or ob[17][4]!=((C+db)&M):U=0
  for r in dh:dh[r]+=sum((oa[r][k]^ob[r][k]).bit_count()for k in range(8))
 a7={r:round(dh[r]/nd,3)for r in dh};ao=int(U and all(l<a7[r]<h for r,l,h in((18,24,38),(19,52,78),(20,82,108),(21,110,136),(22,114,142),(38,114,142))));bc=int(len({tuple(N(IV,[i]+[0]*15)[1])for i in range(64)})<64);a0=int(T and G and an and a6 and e1 and ex==0 and ns==48 and ao and hd[18]<26 and hd[20]>30 and rm[20]<rm[18]*0.5 and bc==0);assert a0==1;return{"f0_48twin_ok":T,"lo5_4plane_ok":G,"el8_w12_inv_ok":an,"s17_o18_p72_inv_ok":a6,"h2_e1_sched_ok":e1,"h2_s_e2":F,"h2_z_e2":round(z2,4),"sib_n":ns,"sib_hd_r18":hd[18],"sib_hd_r20":hd[20],"sib_hd_r38":hd[38],"sib_rmsr_r18":rm[18],"sib_rmsr_r20":rm[20],"dt_n":nd,"dt_hd_r22":a7[22],"all_trial0_ok":a0}
def tn(sd):sb=bytes.fromhex(sd);bi=hashlib.shake_256(sb).digest(96);ws=[int.from_bytes(bi[4*i:4*i+4],"big")for i in range(24)];x=ws[0];G=int(all(((x^p)+S0(x^p))&31==(x+S0(x))&31 and((x^p)+H(x^p))&31==(x+H(x))&31 for p in PL));bj,bk,bl,bn,ex,e1=A(sb,16,1024);bm=ws[:16];ap=[N(IV,bm[:15]+[bm[15]+j&M])[1]for j in range(8)];bc=int(len({tuple(z)for z in ap})<8);hm=sum((ap[i][k]^ap[j][k]).bit_count()for i in range(8)for j in range(i+1,8)for k in range(8))/28.0;oa=N(IV,bm[:15]+[ws[16]])[0];ob=N(IV,bm[:15]+[ws[16]^0x100])[0];sh=lambda r:(oa[r][0]^ob[r][0]).bit_count()+(oa[r][1]^ob[r][1]).bit_count();assert G==1 and e1==1 and bc==0;return{"lo5_4plane_ok":G,"h2_e1_sched_ok":e1,"h2_rej_ex":ex,"h2_struct_e2":bj,"h2_unif_e2":bk,"h2_struct_e3":bl,"h2_unif_e3":bn,"b0_colls":bc,"b0_mean_hd":round(hm,2),"pert_hd_r18":sh(18),"pert_hd_r38":sh(38)}
bo=json.loads(sys.stdin.read());sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in bo["trials"]]},separators=(",",":"),sort_keys=True))
