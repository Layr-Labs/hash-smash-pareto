"""R39_DC_H932_D16 (91f76fda derivative) 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="(W+}KjcpxA$(^5N){[t?tcE;Z4l[9]x6*)P*Ce/%Z=8((tIAI:5pH`;p:W1&lU~E[Mc~py@@3joQaN_{!JWtRlfO,F`#/4;_faIf1+Zf](_QA'Angt-[i`x)(MbK[=[O]'k7d-VTq/k?9S|?g]7crBqd_[M?A,r=VS6Ni`?0q}mLub[?5iTwsY`1jt(TNMAll!1G7?rfZ}Ja3<sNTV-SYi/(3^ge{A5QDq)&Z`:%Z><~!$oqL$d-B3(b>#Huj+bdxe`P17T*C-%fFysDsi7ZhER}ltMr@0Tq6<S?hY~U9LPu~*6neD]ER;otznuDj!=w]T(7*'c+qL#)fM~E>=%p?PS6rpKWvv`tq0X4+sVsxqs6b_K^%umw0Xcc61}mefi*EvkY%~`B2XuyRR&#F,7zZ!vZ.aMa87HE5rgH+SXJ&#1Y$.ww?d[-ytAjxpiZ-dU1g2XPG=-/sZ}PS_R:}hzA(={2on}#PSnbu9Zhb52:jI/La+Cpy{L`_$0UmmQgxPL-uAsMuc*Sa%:9}Q`D{],rBx|_=~S;dx+.E%O@vQ=b}2#`S<qM#,LGox1`EZl&@!t1~CVGxQ4)Qw=Y%C_2VifD5|l!pItVt;$$n~0?X{h>'PUZ:+nggJ$aI2f'(5&MSf|<BS]s[CK&?Lv7D$.t`A20VB!+yG1?KIR-ZUjtncm>oQ|/3lcOf^NA@_Njl.0@zMQdm%~GY>(0)wIsTaU~d<VWMv[:Ue1BVfr[*RG0*u_x]G^,Z*0K;~}0S`C{E@3If'=v?{yeOh=C>2G|5JydXtP-4uU@y2}ylG=wkQ+J{>;D(6o<$!Ml*ioqM}Cy@zARzJwSR_I?DxfH0KKJF1mD_G6v76m[KE>3!)f%U$,d:0r+bJ=5dT|n1<FhZ:kW2+5~t3mbM9$o01TQF'g.H1q<}#&e4e<xn8KBbrVEMJ@?PNkR@c:E&J.*H|)i,dTlbRoq&p5~I1xxg+xqdhs=~+CqEh/FC+9/sh4~EHo5[%#=^mRS'15b]:bJ~@qv!BXNm+Ychqg%;B<)CmH6}bqs*2q_0=|$k7LM696V{N@CU/Tm?R4UmJ3@'WjTfND;-x0$:<B-kyoIOQ9V!-A%y97JNcFUdGcTazIsNAy;D]FHBY?j)Yj5F$s8B$n|qT0<wr/Vs5qor?f^]Q$.begL'}._|f_'}wd:rbS:-aa}t0}O9X.V/BmE.+jG69BO_J&>>yE$94iJUO1hev^YSYdv_6VD'U1wm)XJ2>H?_EY$aWqf}8NPfFa:}^DC.F~+|vRPs]xv2VnwbLXlyR!Q:,*4j*Dm7Vukp7Nm4nCNgv).'-$t7=m3a4YWmu;ch,s|GB6tqnkmQ=<?yC7kRCmXnKj@moPe;`]LPyu2x0iY1uI>.SD,{c$MwP[Cpa)FN4UWI;!<u>I&22zXgvn)H:p50f551P+p,f;Lem!xetzl]^XSgQL#<7$ja8p(}'|p$olu)nZM04Fy:%kw0,4P5hrEt&sWpB!+lD=Y)Bq7@(uvfe'yAW&QR)Et?g6W<X}NHjZ2IugRGetnumGN+XASe%e`.ij#W#;Zxez:$Ph:)TP^3SGa_*D&/VosV(H[^:>v+3x:_xKy@gGxd!BG^<ZnK}{X/{0GYrP5|lPFphdUF)Mf!ze5s6&Dl+1Ex&3csp`M71_$V$!%~/8=x9=02{NMr_[g==|8'$S_$Mg+K:h08/6prUZ:WLV5?dfH$fHmY'Mui3faqG2ND31eDOrE>(+bC0.^bx.o#$innD!I.p%`R+HWD6>q+4|TG13vr]D|k?o.R$4MT'Vye1}c3=iCU]c)BWh;u$gf3T[@qoDYZssxV+U!fvZ+ReDfx@|hk4][$4m![.EL_Za3JFuT?X5~p|qZm{kFq$kLK'2?(lj%lA;W`-c}>I#om:0Gk[>29%:1zOoG]'+l|kViv'<HlGn^UsDZ^Ihk^,2fS47;'4}_Rge5]&?FjegnY<?T3u?Z6mU!y)77]w!IA=7V~NA#e/CV]j-olVRD-.Js:Dw^EK~~)EkRh@o0$SFo@^W9znS|7^z)kyMv&x#I{lfvLb.(k;9(PsVzQ`??DOLQ}VrF]Pw6:6Lv(g8Wm%eK3zlLfi';)70I'HdfEq3[cV{9bo'ettX0`Qg-<9.5m2V=<kSr_xX3i8274LYz#:GhWvkbmwPn[aVq|'^|ZR4~ka#FfOKK#vu//VrTnGfLJkgu^~*oO9q.)JOgxn*SHkj9meH!H%V]w;Ns@Yr7O_:A9Bnf*}fzKV=B-vqD#z%K>G!?L7Zs9rq.Qt.(2NkWLk&Qk8pDO]`.oX4$V}3[F~6+r!-!$t74M#]c(Q1K1HYWlv2SFAayJ=!o,Y.*P+C/#L5sH[EGNAetrGCTVRBRIk+P6`jyjvS(tKIxW50kN']/8L)4BuSn#]Sx`1Mhg>_O2O^y<r~O*f4h%xOjyNDx`8oG$nQ?I,|AkbO5b/}mOX2|JPaF<FuOqvE#m1*ck>ot-~R~y8:G=%%l'%[kB|gL(ZXf}'F.svpKjc~;54S/{*?({11Kd^juOUy:!^f>mfm;sd<3W*oa&>v,~7X[D=n59S2^@K=su2[43<lH+>KbM;>`)mD3_.~._)H<{j_6DP4Kv:rL'>-If7;PAd*8s<A<Z7mK@x`8+otSU'G=7^*b->w3o|-mV>`(yN3&:RUU~k9^T+LiPjw0c+!.P`?]`HaZh$owcBs015/%X6{'o3Y{ULOyzIA*;~Bc74*:mC'V;Jy.$eWn32#-/44xpIK3`{L}:[m~Y=7vFZz$}t1_o>MEkT1P2]'#}/R`xXjuNMXZ]tT)M0+b{]{Ci>Ta=c}J,pwd9i7qP<S0ta`#}r,_]TT|d)eeA$G9}_EkwsFLO]^`jmV;{*]eye1A^%xRM$B#!Qe.d|[b:zW|lOYmJ~}E(T1Em@(L%Iv~LL@31T_?]y`_tkQG3CNi!xC#}Kk^cyH2G]&BNUEPe)}zwmzs.grkPQNGlp*x`2r$Isz?p-?,Y;ztY9?5]e~[B7|vS/#2'3x4EFTsS<nG;{Ov%fd8|DPUTxZCP@Gu:%>qcu^#ur4SA3e3VWI/B6T[uKTnnG+Nyt&1|pMfp>ZyE03C{)LZO~g^qs<}@j[v=)+>T-nc>P.^?2'Iph^Nq*{2,kvw(lOT`XmAF-y)cHlGz8|Q|`^b3SF<`bq*LBH_1]E%=1|REQI<cE8l0Azrm]Q&&@_aOxU|J6-SH*oy;5$?_T:{|mG;hA<~QI1h>;s4OUj:A/G0$zC*u_}>8f|CJWvw.E1,{.%~Pl%DgJ9$AbhG_=FTc}I}O|#8l.f?K$MoJM40u#X.7k]int^Rb*_OV:02ja|f<O$obe#Hk{<Y]^MQLG{2P?ica=Puqp=yaKu@$-6^N{lE_bh<@.W}>Qwq?SwK{5lFHxPr>>Gff7rhUikc1^01I0.|4/mSBVfk)Q:,[j)t|ETA|j;u){:^s</,,W!kwrTGy0cUtp<PLlP.z&P:Ji(3(bY$a.vdruHp/R%DNq[-Rc.CIA#k/BvR{l0,!IL1i$dsUcP{8Ie9887(rnwz7'ZWul&#2Ee3r]^c28/gna{#2/q3(x7!*#}mS;kek,8mf1bH~M5#T^z<Jz&L%?(|.+rS!#;A(Vnm#-c<RsgzRXWMgZYZK62q<t[N#<]3vz,7nd$i*rTE?l5COtK9dhssCC9CK0jKkhgQYYCGy%aimY7Jn,4(YB_con(JLg(DMaKfDsw;tzx%&%co`NP}<N4x.*y/NtsubkGD'Ol879B{kDeN54rIcF%ttC`pk@nn|-YS^nyBp<.<q1#<Xv5b8ZW[oE)-{/sH!U`ErOWwkpnJqJ7Azg,.)Q;FOCj%/fsmiC',Y~,b5PY362~bxzkyOAB'<PNcU<NwjKte~yX??d$gut0[H3,NbT^o]#;NwyH=at8aP)Grf(qXN8p/<K2}BMwexqk%bQ^(Q+%i[DA41H.`,nR%X[140{jt!,epG+zsS7E?c{(KnUr@ltwdMS07;~Q;m3}ExYCEK9u$cgKs<bSZIaXgzw+w179)0f_F#JS/bE#d'Ri{BP%}(6z:6Wr7uH~Jg9#A*qeQAL-z>wp!4D)%8}22e/Hz1)%Qs`{qU]uUIqsFIm,sPdF~T*WdYg+5hijtdxT&SvRzdH9:T^6r$1nXOoz@!v$f42VZ|ox>(gH-uI]_.Peby3bEaYl8S.h&[o?ORXluW.GII|ZJ~U@u~f';6-j1%xCd8D1Exy#dT]_<|=0fI;~2G<kaJdmd8d^{l2?~h}3+v,JOZnr2h4@~UbA>^254$d3=~jgI?Y9|_,f8uL+PC({rBFwPC#&za+KPZ@Mv:Ie9]N{bnrT;;?Np&4z=y2Oy)}CX?bCqk<L/L'Iw5G}:}<$|Q&8g1-bIjT{?Lbv>yRbZJ)b[*2C=g:LY@;B+_&z&Q,t!K+t(5$~eI|#[~KtTGJ.iozFMfS?)%b&O[c7^f_W}6Nazq0@E6HyGU-`?ez;%49LdP)ZfUIYw:{ej7L?H!B?n;8=7+42bURMPA6.R|]'_PLz{{!3B3$ctA{85_I0,)LV<<[q:fUH}N_l%U'ZV0k5v>}~{v0$Ztz4]{}2LY[|J%:HK)gHq%-txD6S7|-(L:U6/q}V9:j:_Om?VxDTa.T#XCL{/LM~p~s;V+o_~PsD{fA#nwvOS-NTCA^hsgM2fH@-G'mA+33C7?uwD1Hkt-(2)X;:QN<oj.JkAKvrZB)M<Q}i!J,%N2K=|;AmYnki|m9@3(sFd]P3z;;LzUxsFDP-}mhnx&j2t'8io;_ZSg5kb)+Voz4~P-V32$]~?SlM/g~62ru)nG!57!<br)bKW>os.4@JF$2M7`]Jt9>`b6b4Dx@MUsrG(6$Jq+{(@{f>i<ZTm*k@]weRn'yC^k-Ia`XiOFMWD`H:<2c^tq1$}~Z}%tL6]!]5`<C]adW.B~IU:GYLf;|/geL1=e-?Xo6kkC,,NE/k>bJ*>C^[Kt/I1^J`Z<zD]-xGUiB[zfonaSs'm4{]Vyr^~FYy^(f0L@.b34O[MjZSjHXKwG):<3H_ZTr*}^e(FQ-:Cu4|@kxeNet]]edaB9!m52sx5t)B9#@ycOXs#t!&#f275dC1YYJ[Ge+Sc:eZXD#E';*(:<Hbx+00=+B-!/FAlokoL`&y{d4T7;;--LKLIBP;h0pOBYw&tg`jyD0s?[a&r~7dqC~8.Va-LZ(FfPa`]tsjr8=A_(b_'jM#1K}kcFnZhD*7/TB[KWM=/1vd/`&SxY,bFJlek9xbHtAk|V}Ni5cKo.>6C>L(IHZ&p`>la#ccVjKq>~+#osjSBWyn{A:n$vt|A;D--9~_lK_vEq;v55?E66%S#D39{~5#iWC+aji?0m#xAYgpWE9VckLl*lQyx-0s(GKE3+NuB9oi33YYg:Z6H3$R)q]hB,%-uE*7]3[-|P8L/xVu^&~;:{&F`0h-Q)Sb;X_'%1+8u!HT7PmNM.bD+{P$};L;s%iao0{cy[~t<cF0~%Rl'r3DOc<+d|HaTu&PM01*dQ`Fd^o_^WPn'~`N7wB}QIM~Dk3{{_6w?/bE!4.=[s$O,=McNl6OS$mgfCB<(&kMB7KY-NSf-fXQM.VBWvES5O/1GXw~D#@m}4v_Y}/SD}fE^[PUn8C'5U]b|Io1J_^PKKJ%x*,&zV(LBFB%^QdGd&?xU!'>d:ij'<Hz[d![~{IFQb1dX+|)OO79rtU:+RZfsE34|5kHGp8'U%y0DKSqN8L~&d}a`t<+@l`/|@5u>0wg`]S=iUr@V>KN5/2#jZS,)D`jJs0qfiYiWB.QPIzBrc8P'1<v0L(X[?3AEoOZEJg/!&_8kBmSmR@1tJ8ZmRy~rC{RI'Q9uI:VjA4aU7Jy^FFx/+k>7'Q=UQ1F({>}'7FYV+$JN>XmHC>Dtc6~'S_%prv-M7L[2G`!p~d9;Iq7L{(cXzDZkLGyW,D+uuWe&U^'=/K^j~#g[hxN/MYWLA>w~og^o}(zj,c+j4Q<%sPIH$W5?pNw>8>5JWeSM!S=er_KXY-0*|]5[6hB>Efxz5>'1i'E/!gr}_2C6NmRiegedn8zB+AMe7t*ITB>[^+%c~AmMO;!7f.i3~Eh{TF27Ge,!{OUP@d(Mltl):B8],VF-|`lFnNZ(IP%'3TTs:&#<PpYgLaqu~cojXiF]QZ72XKKfKWPN>7{1#f2Fc:%LU#(J)Net_pft3Ah2^?5G6i$|R/rJr(>;fX{6'_T?r+]d47CN?Vto/Af6RqyJSQbWZEyrUV(Y:X1dpoCJ-UJsN'srW/8q'WwX'[$!N.`Wq[2?J0&1/tS{1`muq{6T?:`}y?3|9@CZvtb328P3]d8MKO-k,:4S#>t$j/Y;YGG&.~y/t8{zvlkt3F=W*q'X508P.77[jP41CHGb<ri5&J{LC.`M4H-Q8o4f%l&2P>.1&U|-e':l@_3_7.tDO^GCGzD]V5Kg4wK(7tCV!y78XK*JLVsl!-l3p>)AbY6KGw3?lV"
RL,CL,ML,NSW,WM,WNB=5218,5042,4705,2048,120240,3
BWC,TGTC,BPR,GW,CT=200821346911,64,233489716147583165325687552,466675233915270614,"80.395696794114"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="069f4fd922c2ba83bd5d3fe969619cf70af2043408417d41081259b8ee7cc519"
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
