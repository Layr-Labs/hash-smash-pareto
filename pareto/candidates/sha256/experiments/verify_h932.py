"""H932 Hit7_EL8SWAP 16-stream: 113-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="'}YjUsk;XvY#_Thg16ffw#?=IBAm(>R-SNO_6-_nT2r3:Q*,PZAltbMe|*l5f{E^uW;J%un^Sszpx:V{Ubt_ABNN|lZIaP{c_?o/LOt>lv0W~)N7!<YwreNCFm+:R}ClVEov_M$:,ucn@;,X985.YZj#90rf_i-yX#wQ%t9(5;cIMqP!/4l(AZx$*ySJSE1k5KV2>)}Si^U8(~v<V|3N/Q;)P3*x_d?;p=iXP7#2%!3^%O*PLa#(k*h-`8bAok^S$%0>QH5_F5j{)Uq*sDfx9*N-SMk%Cok&wu-]RpGx|L_7w/Ht3cL/cK.GwBD*Cns?l}cNhC_}Y2GTga?yT.]#KjSy*0,2Eywsw$tUBEO7t&~E{;GA78(hLhHH;Xc/zIQLP3x6|3<^`SMHd?0/VFw,PFk%$gi$b0%x42OB0b7K%3oxXfT]6c#=kgtp<+-aJ9Qy>Sosr2|v0h)s,rY}aqt{#+bS'^;OqMq$K@v`if%BX2>OWB|-:KbSa|>R5;7jt]$2x2<Y}+ZUXCY:7om|B2*4{OIP#lq]lzlJ4pA_v7fH)R9rR9@8BuEBx<xdpeHW%D8/#=%ui+`YBqIMi4)t^N2iV~-j/bpm)'F8_e4iaTY_L6F|x&Yn7c*qjHtld(RnCJR86?$f{oz*We8sKkK4@2(Iaw>3{zowso=V#B}Ab0$blTn$yrHxRZZ[ZJ8MUoBk<Yt/p#z~0Lldg{!0jHs2B'tR<tmbk<vxVH)%h['iY(bbdMHsLOjuS,`mF9UUh|cjAsus2(.:S^5B;1t;0xUxC<EGk[/u)oT`^{6TTu.I(`Zwy-;efb.B*7rmg+dX_];hEy8_Mr|S9un?%pNlF_c`M0R^2Q;C~?1)+A*1~*AtxB~)iOA`)%7g<P{Qcz}sm}<.aHVG;h_XPo!bD-92BxNiRg7#9zL,_F:#)4ZVtSQ2KCwXnS1QkEX6}]4.L2}+YCCiDB=k@q]Ir5`pN.bq@u*<xac.<Nq(GdH*<]IIdbMJ;r5>G8(nYt/KtLoas9f#iLj^?dnk]aK,aH*)blOBWQk*oS*]kEaeu;O[a7K9QX&mQxA~Tn)NMjjs6>W]PIKlD@y#6%=>flU/54QDLWzfCEEIw~Vqhep|TcsY!Y:n'xZa4ZPWO:*es**vuY+NKR-L8qKZX3}uYr/fEx?07]W;cX~woxZk$+Jh_opc>y~`qX{oZL:1__MHeHc/}M7rg*/d#-]^2VlB8*~^jd]R[N](Ob[G9M<rW5MH#(]?akhui}{C%;r_9J^CrP*TT~H~[71<6qP(r[F;QO,a&o0x-'hBfd'}d!IF2i6*K2eqn~OP9mu&h%67,JEXq*O0J]D7:*FoELH,g_A/[tx{5,aU*C<yJP5k0<s>N>iMsm=*fZt7Z~NjHB[cg&}CB[J9xSb`B!{eq[/Z]tJz9y&(|<1X=<093QMw)D(Amk]6lIiJ-^FgCf*UFFg<0cf7)/k*GV|iO0|Yj>uN70-vWF(yr4F-_7>4IrN10Ds^jsc^A@mTqh2^,QI.=5o5%9R,91pt2l~Wj's:iy[R[%OX19F)i]TFL7|RL-Xt,ji2ri,OI7[hVy@.XhmN$A.Wa+y'BTdcC5$sM,j_a($^Xl<N2Jb=ivqC.~7ggzBo0Y!VCH9vt=FZQsN`%Suq%P<Qc4QCK}E[taHQAM<,f<mr.)miwi4~~[-!_GWe%-7I(.N{zb/(|Ms&DX$3Pv9A<3<-'Oe6Rz!Wq;tm6EXouuc{X<?P(UCp~Ai9Tpwn_oOW~jU@<($,DcPzuyQ>~,{TW2y!w$BRW1zW@37d#%}YZ`mDgGQZkXFgaa<|+;*70Qoe%75s3MHLL<iu!%sl)>M'KvS3uq'NrUNfU,XeIW0ksB>SBwBKg^<Rcq09(l)!St)[ElLZ@7lq=_;L6U*K.jEL1O#=kTtwKV_-IQOo41o]&d9F&er&xnTt4>_O6xV$m9.sL-.SGnyIiiN2s_JEM|pZ$-:'>}SQ6]UPkreoeHBN$H.(%o+*S;nr?F,WvIBTrwYXYB]'b07wZ1xz33,DtE(n7j`OwF_TevI:Bpe;RMNb?|l(yz;$8EfhV^7p%^<[FD;T!>=EBG[Z#Vp<3WaDo=[1oP#}xiM`2oX;HREx>.OLmoS`3X`lXvycgUsr{+a;oNdY(Q:Et)~.1)hMzv6U=Dxe/cPHd`AJEsOH~>NwJUQ`A$/h$&',KgdJ&3O0sb;-R-q?<XCPf&:[W=o<qO.[1<+ZvDRq6_@e(j?m7Ma+p]avt`K3J!0+9$R:{b8U%U^Kc6icOg;IcKQgJE&_<cp_uh:t<g.2D%VP.?>Dk]$N>/4;TlDZbZx~b%<1Lp`w`DgDZW_Q7pB@[2@+$XE=`f0#^BcplhknHC_tJWj7DUL=<o0+B`oy2$&{+B$?6P)SA?K4SbEy@~wz0HFktcLw#tZA@?,_Rx~qriwUp|`4=Th:'_[ZRXBqsrlwj6=d0)>%}TV~kA|Na@MY;F2mAjFH@1)%bC/cfptM@<!BomQCk!QautS#z:SY&,eroAA.+J3C5PUEk1Wg0Zr<>OLV:)c3)u+s}8rS,B8l@0u1VNT?Ko$I#le/[&5wJ:juu&OA0S/Qr7+MDj|pQ)p>{O8c/nit^fOVmQch4Fh?Boi#lnwJ4cFS2QWw)`eXo'qe{Ah3pCDYR:/8LMk:Q(RVq.k%)Duu}[<KE&-ypfp}KVCY4l8}&',=Jco)J0'U'U^4n.qUd9t4`LAW>:8ur;rSmAg#V%^a|<N)akmbrhmvKchEa*,xU+(J-*$v5bL%tl^bzsniCJ!rqkO!7JUYJv+xBVtajpemPk4gkK*zol2{tBpF^OF)W4@4?3!A2#O8R)S%]*E<1(/T*WoCCcQ6uPTM:p8A.vC]@1T7WyUlj^7DY!*I55Jirj,&L3S'apBk*Cx$(eV/[M/i%5]$k/ExN^OpdJfYJ-i<LF*GO1_3OZKW!:AVUN(-<tTfT9+;s$K?/:IQ~cl/*l=s>zcmm#,YC$~aP5C-dJoCuASL!bY<xpkfycv2rGC/d.GLyODjx6~1Qp+[*yRZErAQmZ!yn>,s(3l8Gp_*2Yk[py[3VWP''*'ZONc5St#,A2d}V!>_isdKAiV{B)VyM],+X.4pMHu.x9X4.C0hjUy.~BHQmUMuye>MW%^ed>3s=18Z*:16WA,J~](l9|nJhv+n}e}_~@QoCQl>|pYM@_Wo#cJ&7AmwICPzP'HRYN'&'6NyIrUSH]tB@oj&/POUD`#iRpbER!yzN3O_L:'S=XeBq^Mx:;Y9iiA':<@suX-3rj_0YOP90yYAGKfUfe4<OSAIUQQvIzT;:]5|Q@Ua-MlRQ3$Po-t=X)Gs_y`v5w@k!`RB4!@gTecO_|BgVQc/PkQA7CAO6AQaQu90b|=XMe-f;iq{zN*~{@e3]{RxVV@wX(W7=*Ceog=?8s*yH1L|05y$/r,OnD3g)ju.%Ix>yZW^DzELIB$*c1(#uNAIae@:PX'j>f/uZqT4br<jJ{Amt(y5yI}ayUNuD9EZ#NTO*O,T9iw_(/BDdX$P!~?)uMw7I(|>3@bpr#M'lw3vOl6`gy>tT`Tw[%r&$P?r*<m/mTQvCz:vVZ'e~ApNjUL~+Z[rXW_|BV>jfD)K:I(V)u93-r=WlK&UI,}/Lnm#&s3#j0!F8gANH`Q>{fQp*n)4VKw>P8x*Jt7}rw=!;dBrM<j}+!;=0_'lT;+jtuXjb[~LP4#`BPJi9LfP*SYdGn9UL.9{n_>C)3QEG!@DrjP=5se*a}{5vQydo+zadkotu1_RO-<IQb;EDnO&9)4ld0qvjXVt_D'zV-={.2IuzY39S`$u'd*6/FeAXB|vOF5z#>@oFuhRE?3FL6]Y2w5s4]rA!>H-My}%[vyqU(p$b<{t#%<XhHtm7yE[+;2y)wt0gWGc~UJ83PeUNyslO{:%5p|s5ydUDs;2wyH6X5VdtZPPS6^4e+rB>-m~z+7{(.67'Ltv!pq$Orj]t98Z.'7a%g=Jz)+aDULj[UKAVeLo`}#+F{9xec6g5c=`P5p+L(:hkIlKn~'PLwe%XUzYS[Q.O3+9j,x/)TT`O.#5$~]G8Ox[51'v(6f&^5#wF6Mh20)!(Tk_EfIn?oj9(_&M/2W>yZ^+Ag&01nseovvmNr&~](!/5A=&gY>C;N.,hr2vK:opC_[E0q^perBT>{9sV{PF|<]v)ck$`@u~~@6Vj]=7EKaYWyU2qD.d)#w!YZ.y<6(-#A:^v:'*%c^;J*hSxxw=Gnbfy]Sx630i05T(2;N)wTd+2qw4[Pk@.^HdoSBJ;p<l1[h*U17rmuL_ir:h,b':*#O4Euvevm^c@}hV83=_!{ra^%6hJ$l$#&snOA$}+_ru!B~DXL$$2t%E+y!z3I.2<&O0*8Y!fP'f-_@)#R]nZ5PGi/RfFQfhkkBg(vGo!9L=^BsqAd%^ro1{/dQo00/@~`bQiQq5bVz)#aJPtiXWi)3G}?n?z6`8!-Bq]CW2lCVc'0eZgJlZS_)vj-~BQi]B(*!>G)L{zUx}eWOqN.2*yWh'fEZ&@mG+@iI26D?-v7+QY6Hh`>5Q$x0]s'72(lx3<FBiqA!fLyQe;O&v^c&g'52H|kL2l,=o'xBx}dxJw(`>xhzi/k-_]*nqO/uNDfB[VC&@t#'u~vOh2DC-[ql7't|L!Gk,{S>2t)jF{ZXQh9G,dUPhj|t{:b-S4LZd-@fhCnYF?hG^`H^b1<L3^DxVB'QpZ5ulR]^}NJ]_Rf3[!YbN/cc*0k1*E9E6Zq!3$N-ncS:!?Lx9?[g<Y;/wI^Hj^RgyP[V_Fun[(v;.<-N?T@8=dK5Tx`Vd%[[;M!q%+Q>4keZw'2?XTPk+KPesZEH[:oK|vEQ$4tS9o|u=!T%$PfD;,LFDx'bGPPP-uoG|i~EC=&X'|a'q>dTjkMh4u]H_NuO=+5rcLg?XS._wKk0Zisj~V!_)v]3NHLDv]qr#,6P3RSRv+kuA$=xITt;oa683tw`p7Yc2UlMj<UKDYEsNaF/4zG*Z;X{o'ppk|kP7K>&K8v->n4WgRb#,&K(0(Yxa*=+,T}'W`|=1M/+AXK1wi17.&hYDaiKvW^1*9JR,ejRwLCVQ)V8Yvc4]u~Mrha)%&W!OJctU~%d5WmGs!h*&GrOmh,JmFLu^C$.o!teO-`q[(T#.Bu[Dg~$P]XiEnEZe.&_U{<oo3thvDfCVRc!6&|hV/f`!?~DWg}R34lGS%^YzarJ[s.dyT}Yqb8`UuJ+<>LQ$4UQOfo%xbTw34OT]f~T$SVw3(|2,]d?2ImDdvvuXWZ{|Sr-Wx/rsin%^sPagV0WwsR`dLnM&}!(8:lDPwT_ncL>nU+!s*fZkRo9aj`GW/-'/WTSK)&z8vuFH0q5~P:&V2fZrj|A#LT<g:_h!>>dm]Yu{dDI#9K[fwxeh;m3@Kv#kWeQz[M=1=X#+P#hw))K)U-sD5Iku>^_Zw9DP*+jDY,^e_cg]!U42D0rG46!(bJRi0@ilxot$U.3q9vx$KT##XB$d,;&J$m^Z*ZR/hukS&!^pBhU2[nMlBU'.l><I-)IpeZ7+b:p39?N(mAVEK8wp|}c-W<K6mH$vd+i'4OEDzy37Bz9O.kP:%e!S40rWnv8yg#4um(oUG%{5Ag(%AJ}NdT8d{Q}K4ITi$S=d@O!Og[aji&hJ];(*$lW,';7At6Viq;IfVo;N7b[%KzG2r+E!?m}Y[sr,?a0J{*tA#pB#dm{h|us|'T1>Qk'7!^x?IB{dtw~`yr_j3_LC;E!!X40><oUhi~kk>:20O&hI0Z@fkdbfV;S,2^bDBk67CMIjw%A+qQJ':BtdqWQA0Dk'}W.D{6[X5d>$chd,^{;F*j$B>i=PzOc'pk$&`MTIW$y~'OJ$:+i$a|(T>s[NW^tXu*+:aLZ?lfo7ifO;;&IxHNxP'/+S6`uu8?@6SGc=U<j6E*piM)m:~4r)<vf/um&lA8Zvci(qB^_-e~$=='m%QCrW0[yT0YU6zfL~RjGr#k9KStLX$0qe^,6cS`}Qr8NiEAA#(A>PBa^)H?B;-=m,SQEFk9]79>245}#-H3F>X>HKA]0#Yw#s%^P#^YV/}*L<?G%qYwJCAObq}RV:XnG%I#W9W39~)r6F&1M&!Iq+M*XmbYx0=]b7[s?@<:#-<-E4Mg6!YBh_M_ZY[7A7q{I$xO9vVl]%%YI3Zn-ga<o`UDW@j3DV2INPunovU0f1#FcD?U^m_#t1V='.7vgu^II4@OnIV,W|pAo@7<[r{}cc9z_c+fua1cnnsaz,1bN$h5STlCF7*/>~rY[beVwwS_WZ:GKVqN&B4[mUD|WDS)$4$ntE~bEs-Bt!=ib)y`_dk_qBS^,m^rw_45ed@aUZ9]XbY4;28+s2!A)O`oVW/y1msma^xt&jrW'p6[e3`Zob9u%Yr$gKXB*4?fkR9s-IcUq0][fJ($IpL_+'=4#r%PxJoLu=?/cTDvOZkgG;,LyX.o1?UoAh?cXH+#A5L?H8trml:_|,j9-->"
RL,CL,ML,NSW,WM,WNB=5240,5064,5222,2048,120240,3
BWC,TGTC,BPR,GW,CT=228809177226,64,233489716147583165325687552,466675233915270614,"80.583490448374"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="cd6a69493180c8efa8cf100043c28f028a1055598c2d663618295bd1e19c22d8"
WS="9c7a187a195ec923d228aa29c111c1460e7d6376e6593fccfc69bbf5085cc24e"
AS="c6641e451ca52ec811048acfa2f3800cd73a2defc7f9ad45a49e8371d5a4dd8c"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e)
def d92(s):
 n=0
 for ch in s: o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def eb(xs,dl,B):
 n=len(xs);m=sum(xs)/D(n);v=sum((x-m)**2 for x in xs)/D(n-1);L=(D(2)/dl).ln()
 return m,v.sqrt(),m-(D(2)*v*L/D(n)).sqrt()-(D(7)*D(B)*L)/(D(3)*D(n-1))
def rr(x,n): return ((x>>n)|(x<<(32-n)))&M32
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def ch(e,f,g): return ((e&f)^((~e&M32)&g))&M32
def maj(a,b,c): return ((a&b)^(a&c)^(b&c))&M32
def t0():
 raw=d92(DB);dc=lzma.decompress(raw[:CL],format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);rb=dc[ML:];adv=raw[CL:]
 assert len(rb)==NSW*WNB,len(rb)
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=[WM+int.from_bytes(rb[i::NSW],"little") for i in range(NSW)]
 wraw=struct.pack(f"<{NSW}I",*w600)
 xs=[D(v)/D(600) for v in w600];wm,sd,l16=eb(xs,D("0.01")/16,CS18);_,_,l1w=eb(xs,D("0.005"),CS18)
 mu=l16.quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 w64=struct.unpack("<22Q",adv)
 de15,da15=w64[0]>>32,w64[0]&M32
 e8,w12,dw11,dw12=(w64[3]>>32)&M32,(w64[5]>>32)&M32,(w64[15]>>32)&M32,w64[15]&M32
 al15,ar15=w64[8]>>32,w64[8]&M32;al16,ar16=w64[9]>>32,w64[9]&M32
 a17,el15=w64[10]>>32,w64[10]&M32;er15,el16=w64[11]>>32,w64[11]&M32
 er16,el17=w64[12]>>32,w64[12]&M32;er17,e18b=w64[13]>>32,w64[13]&M32
 a18b=w64[14]>>32;em,ev=w64[16]>>32,w64[16]&M32
 K18=(a18b-e18b)&M32;al14=(S0(a17)+maj(a17,al16,al15)-K18)&M32
 el14=(e18b-al14-S1(el17)-ch(el17,el16,el15)-0x0fc19dc6)&M32
 dT18=(0x00000018+S1(er17)-S1(el17)+ch(er17,er16,er15)-ch(el17,el16,el15))&M32
 dE18=(0x80000040+dT18)&M32;dA18=(dT18+maj(a17,ar16,ar15)-maj(a17,al16,al15))&M32
 s18_ok=int(dE18==0 and dA18==0x80000000 and al14==0xfcccee0e and el14==0x907c348b and ((er15-el15)&M32)==de15 and ((ar15-al15)&M32)==da15)
 a_alg=int(s18_ok and em==0x01186a41 and ev==0x00082040 and (((s0((w12+dw12)&M32)-s0(w12)+dw11)&M32)==0) and (((S1(e8^0x80000000)-S1(e8))&M32)==0x01efffc0) and dw12==0xffdfd000 and w64[18]==0x76fa89833ffe3c0f and w64[19]==0x00070c050000028f and w64[20]==0x000710050000026f and w64[21]==0x00070bc506020000)
 ao=int(hl.sha256(adv).hexdigest()==AS and a_alg)
 p5a=Fr(43908997970958825,1<<123);p5a_d=D(p5a.numerator)/D(p5a.denominator);l2p=p5a_d.ln()/ln2
 tok=int(str((-l2p).quantize(D("1e-6"),rounding=RC))==TAU)
 pt=(-D(TAU)*ln2).exp();ov=(D(OVE)*ln2).exp();lm=-D("0.61").ln()
 ov_ex=D(PRS)*(p5a_d*p5a_d+D(2)**(-32)*p5a_d)+D(4831789056)*D(2)**(-256)
 ook=int(ov_ex<ov and D(1)-D(CS18-1)*D(2)**(-24)-D(CS18-1)/2*D(2)**(-32)>0)
 def sc(m):
  pw=m*pt-ov;g=int((lm/pw).to_integral_value(rounding=RC));assert D(g)*pw>=lm
  return g,((D(g*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 g1,t1=sc(mu);_,t1w=sc(l1w.quantize(D("1e-6"),rounding=RF))
 wo=int(hl.sha256(wraw).hexdigest()==WS and len(w600)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 assert ok==1,(po,bw==BWC,tok,ook,g1==GW,str(t1)==CT,ao,wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"p5a_exact_ok":tok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"time_mpeb1w_x1e9":int(t1w*10**9),"w600_sha_ok":wo,"adv_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4): s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3): r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39): w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):
  t1=(h+S1(e)+((e&f)^((~e&M32)&g))+FK39[i]+w[i])&M32;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M32
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4) for j in (0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8) for j in (0,32)]
 h1=c39(iv,blk);blk2=list(blk);blk2[0]^=1;h2=c39(iv,blk2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
