"""R39_DC_H932_D12 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="#{&gQz?H<T;z`VV$q?X9?H1$uwHabXY8D-S_z!NxcTLleZba!2zMV_~o`1kA]88%#((z3qc@ZM^AU3yZyDri$v~O_v1*,E-_^25WkV:80X1-qW7PUXN(q2s0AhjJ<*?ohzso3I@}+Iic1(#b~+eI=Cm{NjL'DQp)#N:nLA{!}E;u'Q=Wntgg3<:Y>B?dkc%HI55_7rKTpwG;27+dh5rlrZua^1xD*>dAqo=?9edoYO?EmEM_@-lRQ4ERMne|^58QPw{87t]+8&BQA@Gg.b[elE#?*-294M9d|Tv^f@c6OSZ<jcwuH'$iKhXcWPjb*U^t?N'Q!~PL5;&qnb9Shg.XJ0bFYIKMW8uqz_Ypcis5M6yZ2~}y4Orwq#.2Kb0*^Ax|twL.CO)nj05@vSb}^mFxU,xR&xcWw'FGp'k}u-,=BH>V+G_[:<LwY|0,U/+#=%%L3vZ&O^;]w!s[5+WUwvHwiqIh4Kqv'd+W1@Ebe@5*geo#_3v|3VAZ$N%Z@#2=3LRna^<1Bx6GS>IpF?iTHSOQ|55XsZS)aE[4^t]mUkwBCy)o7@vh4>6@xRe5db-%ELI$bq]rdo{67~95HTjn~'RWgw&k[uY[/EG~q'e5<4Nu4UbN_/C)kyZaSGk<`E%oTJOj6+I,v-:+sMK:=ENpceFj^S04OcI-xL'[PA10]{mEqzTXkCfNs|QN~v*(}8_$1Pm55dQ'yAm-cz=WooV1>X4x2Sn4RKW#&Q[#1oB+7(%=CQW;>-gXc`MJ::/sb$8WThPAd)HK,Cxa]`ToD$M2$Sn:;OL4C;'4$35|G/Q&[emH11;zsW7dC3m3Eujy:UeHWF,qF&,/S9Ht0{O2d|nTlgi~4T)z!2Tubd)Wk:oP6?K9;VpQIpDh7'9s/vo=OQ/C2)6'glObmj+du%pTVMvW4$lc7q^.cYq?c6eAF*DSw'Q*Y:<DIjXy2{JpT0~*Ia#`-A>gYaGe&gu&(>],g)kd<4V9>h:&r7pJZO0,q}yJo,<dun(Oef7?0Cz'L#z9eR<1nJ,NjHz]!w?G{tvPt+;Z0(}D(tShxNvCV9j{,m)DXR&o::?<FXbYe1?9's?>nl_,R:%;QUTo-(jADD9?:KqDBb4'`+P8<>y?Re*g*~*,6g1vav4{d{C/~aS|9hZq-Vz2.FO)M-[j=h1U)3nwRt3.S4jzo59|t_706H3i;a*+Lly5LBOeWewz%:QRMtxYT^%:@>!*z%>*L3s@EV*i.txu]U<0TrW?f5dj)lj3J}g9_l0XbiA[hd=Q-m5Y{Fw|(NDL9gds+NH$'%Ty`v.aFiB;DL:ok+b8[`<wBI*Mf:&+W<~ywGH?aZ_I4t8s:Fg9iWg6bjmHf#T2h{0WS~_P8JQDOw.-uxU!KE-)BrGk`8{LHp@kYW=bgKr)7l/~6^DkAu|A@^dg_v-IBQaYvwiTP#V[qZl/5*mhzq51YgpntYw[myk%(~b!BMtbJ]s77*X6OmSB_<YBQIxMx'EL^oEzR)`X)k5,)FFKXK]P}(d<F'oPbA!jmHI!i&.2N#Tbq{:}AaKL@TxL/5bl:7!$5EFWzA|u?D1RRGD+OfIY[5;'?%B-/mF,(*U[4dFZ,KJS,c-7cI{V%reX^gqJE?<|Cv;Ij~1H&!'`ZyZdGE)>W^O-^~;<3d*;*?',339:n31DO|`C8yCeTWwwXa}-o[0(29*N.&pufRb~32$j[a~hY2bNh+=e<1F7;;(4W].y!ffy,R=[oKc2`$^U<b.(sz]HB3U{o(p+uove2Xu=&S<MJxcS&7O<$sU'J2@4XC,GGG@w-:g9iS0FX-hqw{,F9e[eBl*~*:HBE0uo@<J-N%7sxl!7?MG]=u=#9%iJETH8D#b2(XhYy`MND46hMV~fo=Jy;<_C`z<Vy(cQ3J,mkY;psd(yM:u_;i#7V!i.ExT8NdtQn&,_jYgUOyM94)@b#<#=YFU4K.Eh7`Kq7uf1Wq[?oLN[Kxo}821?5_j{,3[yBVgb[A.3W$'PK~Zf[s.>dL1?B5k<9S@/#)!@|zRcqQCXj6dh5^3)#&K3(ny$rH*%G,BDqMx2t{Kr52Aa<rg:sA~Z2v~hd?^E&STc9yRO;V'K^8c|2#uSRDx1fm(M}cXuSMF!m<'Ge>EW4r^+1<;c1|jWh)0T&vAE&`8=)v;wUs;/]ali1X0$u[K'{|tYAnsfaVme{0#><:7b/.Kx8)60}y:z=Sa/c2QIBY_5g;$Rl<PXsbS/igmt2AvqRO$}|cGX1*FaQEi'4i45pxl;>DKlW?X|#)c3gA(E|06GUA[vk0K:8'VE6)J+S]nbH,t9P78xIZhmdFG%Pa>&UTYI]X#GsIx^sT,CH$bB7<Le^B$FoH!qz>CM4Q#YR'6+#?6s#:{gcb<$_nVGB}J$vK4~9<7TrlCU<6d:!>r2e;Y<(*79?KT0?FW4d1;|f8,`/qj]izdFc2JLr%_BpM9.4ADh}6lj`hg+8Ozw-`9Cy}DS|sYtp/UR$H,i89y9QZ6$EU???2XtpO;Q-NF,$v/zkJtrj-U**x~x8gj;cI7>&jC2ZMAi):O[;Tiau~x~D/1FrzuWX]|N)0$#<[8WaDh!H8Hxd&:Gk<{SX/`Vo8BG{,wuSXWvkC%n]ai+wb,sG_Ub`,&EdWvS/Wxf.j6w4uy#+C>o$i#G7={=X&GGZd!;z]>]ea)gC;2I<QElXD~7,y8MQ)02vdu'fVm)zbi-IQd7X5dYT{advUt3{]KiyQxX?=>V(0AlXoBH@^wIbYkuZUR|(2kvHZGB2OCt?v45~X<F^p&*1dr+pGOE1|}_,+mn9<jt#Pjav%U^J92n1artd-@RM]F9-'+I@t.*,he:I/:PR;P99/Q_ar$2Rwf/Vv6<y0Pkk0/i-6~4kAt)4-aps--*O2h<<)?[*9O?xQR~BK*[_u#znXjgP3c<K?xw;^=cnlj]9?%D6^XJl_07xYR|MiAM(4Y'p6WlDP7]S-r>%;<_bbA+Na?,cah1Att5?d_7Zpp_Uh{A^X$!Nd6,xxdkCdJ6G'n8P-Qy4J0aIkvuRbCaKM@*=Q,vDpdibcZvmXQ['%}1`PHk:PlQgE7*)nERYXI(obCp>jomjF'c5R4)>%.@ISL~apmGvZ$R5.^A+8/8FU-]@{Tf;tstjfj'C!W(w_75muy)76VWIt^-YaB54bd0%C~[Luao`W3J!gn@{xz_uZu)[450|izWvI3VY@HZW[Kre^uO1T?IKcS&zu:IBf)<]w7fK6m1BB}&a>E~}+tO0&`nIO-En<]25m.4_8?IqJMl=[qioVX+QeT)%l|ysmYzM4:tUF;bU+3dL5I|sY@SdrbD@88Ew.6diNlo+M_%#B}?>URZpv{IfpENI$RZ;Q(:Mt:+6=@pY]@?,2=OXSk[HKCfeiSsN(l!6F/gU2[o/r=Q?ql(Yh9;j&S/*w-hd)VO7b`Ix]<>aD/&&?W,{v^tB&c)l%vwxlE*6u#XQJI,}@Cy~.ihpw'F<>~;x],)a0[:B{g;x4clTQzykuv[NWvUrJ-9esk`XvCR-l-uco.+&Tp9H?fwp36f<Bx#n9.{5__4W/2hRz2_o:/C.1enfl>{?Nj[<:TG+j<94zd+wd]Q41U`U[!?$vqlC!#4QWfpNE!2Qzmj'38,vOS|W.QRJD/j@/Q0F}Slz?cK!m`R-{e#Fw]{;t+!:I%s0YK}c1'NXi2#7A!*6}g{o<Ad_v!o~Fo>l:0Vib5Vq>IrN-<]Ps55BIv6=pNrC^1|nptfgZ}p5{%;i@%]FDHP4Ufik2ii{};UTc6(pxP,y_Vr}u4YQ@`:I@:zeq7vfiPH-XwpkJWGS]0,TfNr;;fO{ORRTr.`-PC%(%?}-f&z-_'9BtZtTSIUbQ.yXNM#iBdiJ~XfCE9c#(:sm3[cM[mNlxh_tu-~{6D~d)r)^zr*#!#,3*Os;kI6jtW{hCB7oNr&>ZEv]EZWp8$`nB)]-'x>:cvxCN$cUXL/JlYCYGN^a2wnS~.yqqzr`_)yfp@'rcQcAlng40N]qV~PVNJ=;U<FPgB8]g~x(tz;6g'>qfoH'oRMhBMO:P-]6zdtm@+GaW$SE;tMi(r_,B-RPe<I0Y.vFj=WpcAb5M-zE!yP~G9mSmiPfJI~tRX4;hQn*F?4{+'IJPEU?PDA/%%iE0K4[E5B<:7=1JE(Cd?x`,H-P(>sYshsZ;N{o?~<WYFD_QZ`1Fo.}?[)*a-3w+lrR_:nHYrr@s^,#iT{$Db%C:j4nj}R3~YWl!%'ruD2)I'%bx2f.~Yv&McoFFMvX37bhch[5Ey-`W~=MDOB?c(O5IvN@0b8uS%?0;93/AF1#K;`m(o/6vJr]{^i~@'DrJ*Q09'IN:@J=9@.-sj]%Zn;qpv2:8j%c|7r'2%G9F0=GlNIA&y;--P?]qB#*n}x[;l+YH)MIfgphWU{;K}mO:-m075LU4`'9iz3Gh!'r:wBbA>u9?a~P{<pQY)3]CkMV&v=QV~BcP6|~*U'YL%{MsqZ%~1$[_'*IgFn{z(^mGBq;@KQk3;cYg`$K;-=@7*[YD9MNk`R4TgYU;#g=Z3_D/'NU_AUJ7^D54b`E0H'0X2I~Bs1nP5f&P%^DugiweEakpk5ZG@947^yjT[[WpX,v1WH_UP$fpkUu>[I561Zu|Vl:VU08Z^/ni({jWfw&zVBcX1>>i)>8vkAg]}|gSY5(,m)by*@hcz]0+cHBZpb<1WLEZg:$3s6)]f$GEsE/pibz9O$b;lk^)Z}[{wx~HHlQW`rzdN,X]4H<(O-JGR6'j`/48,cseuvshOY>c]HlZ'cuv<=rZ};s%V;Z:?[r-5X1E!h2<UqN}J)pi5Q5?SjdCZed0Ty/#ixq&4)BW}AweU^8_rcE|])y(V@AE|cKyMc3GHt2'd@&$aH}w2be(L9(MULk4Gg#gr0SyRpcIa;HsK*H~F@q-a^g]GLCAdYC6W?vVX)jJ|<=w+PXCA,h1c^QqY*0au**A&8e=uv5KgzLduxvL)o#:*kc:b$dlnsvD0o/bZ4SqFH9/Yl2&+/u{OE!~WYK2fPrkzVTYQd_?d6h$NG6=!*wW$e?m!N@kVnQ?@htLZ>(:dD!7Xzq1+^`h7&s0^/cMJGb`Y;`ZJC'sGz=T@bu,*07v*sapW*xaH*u$~M*GJS&7*7w7~ya^q;K_]d%G_*aa9!gzE{g@3`a[6amg]^h|s`R%k2HH-u-XzaxI@u,SYNLX)QguG7k6mIo>r=DEE_/J|Kl(WzsigL{bQ7iSaE9:Ai9/U@Fz-d.n1/?Z8$I-RH!}8<GV/d!Z5LTL,!o|-%:AvLiIlFp}K%[sjr*/<h3.Ga?<u>M450f=wq~V$2T`yP|xztaxu5hCD>go2.D{m_.|(ts+b(pr&_X9tZF!`dxL!qH$/,R&=dwsyx&9$Uh5A6=^H^Y816{{f_}OCB`|,^sje!+/_p$TbS:SVQ|u5.%~ocFs#[&UWX'c2/FWxoaR+|KTKsB@*rH*ejeg`enGd9)%Fc[YP`kN7Xul`f#II3d2{B|HhqTUjj8/H>DQ/tJ:l&@f`O>=Hd)}8Z}ZA>HzeoF7x}#)%!y-cx)?/*[D'?'|b_HL6!|KoTDp:/{6?|2D]zk@!_5SB&Q(FXekR!LGR&Q4BQ/}i}v~N065c8R>Y,P$Rnz=A`<XOLZ']?S7.&UOX`hqVQ|}Y[4)Inn_+X5a4k:<C$`KZL?'V:bp};/W`6/i>23/X~diH6G.LHpue.::@]}ZorloP$}k6-3X4XujJ8E=U!L3_As8.E~^7fi7a(Wp7h_+pUgqa6yH0}G$'gamW!QgzMKrX?VKbl,d9hC*YM.,c9O`:eS(hm`t2}?YoVT6zCCX4+lr:TOD:+i=*M*i%Zi^_]*A*-rG|0R>}$]i6)CJ%*vT_Gy{mrk*-A?PqQBE7NCg5?Y$wq20.lE!.nihRRI?#[)oo4'Qr^[R3x/d7s#?Oq8YMc9n.<_`7n6;51|~Qec.fHA841iW(Xd'+b>l-P,zoI.E?|hz$GLdlK4#*A'bv,/:^)x&fQ]A]x0>c::lo'p@`v%wh-<90=zrICT_)<8xY$^h!nKt%llz`&?E~t'C:OgoI#eLD-,oaB3BQ2v{|E|*E_^Y[Iak;Aw^~O]Kx]?Z/{Wfl=8.,zd5q1!pa{UF&H)5~)Su%#Ug{DFM03M50ooZ_y,3EaX%Hqeb0g/qp<>N.P|N4HH~Hj8jp}`(hvC>k-j^{OC~s'_rVdI:3RwzYVo`3%@~e4.4wEEUAJb2~vezu2PNQWdA3X1='m)HE-HNU`MVF4)^Ub~'`+0HC)juxsj8QOsP|:F'd*)4<!(12[LT*z}xb']dCVNA:G:r&$~ib.wv4`P,d}4p0i^;I23T[)(e{M8fJ*OjOTC8oAUk#B]q*Xf./6'E5%*5Z!PlOlK/49'Eh<Z2_dVVzzL{G>q)IPl^,q(%e0sf6M&$uP{x/Bu-.9`jb!Xrk'vd@h;*.+Gzi]*iq7+l0*a_pxi.E$'?r6-dPfeC`{st&>:g1:CV@]a}S[lJ`^^'7eg*0]U/prrXDNJW/%s](;!tF"
RL,CL,ML,NSW,WM,WNB=5261,5085,5224,2048,120240,3
BWC,TGTC,BPR,GW,CT=213368294218,64,233489716147583165325687552,466675233915270614,"80.482919122087"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="5647ceb434630d11959f4948f8098dc449868fd82c5f4a243287f14f074f57fb"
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
