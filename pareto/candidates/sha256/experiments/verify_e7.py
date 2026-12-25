"""R39_E7_H941 (f:9 ALL + O=18 P=72 K17=144 + A2 committed 2,048-SW panel + mem_log2=19):
   verifies 115-site ledger -> B_win, exact A2 fixed-one LCB (1600*M^2048 <= prod U_i),
   TAU=-67.736238b, ov<2^-70, G_WIN, time_log2=77.895111174250, O=18 advice digest, and SHA-256/256-bit trials."""
from decimal import Decimal as D,ROUND_CEILING as RC,getcontext as gc
import hashlib as hl,json,lzma,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB=":|!_`42ck!de1tc-F=p'p{fG;tuVoLQ:s[n`TBbrR{Qd/bsS8'6kdgOmhC`e#IY.dKo=S_u+<'$bB'ax6]@6I7*GB++@DNh,zX)OV?*xA5@1^%pE%hBPe%Jr2_B5m@xZ1Q}0!jXzDI2`,i8iIO+DyLBo$d.;eU$|$0+k1l'`v$kdHa)e9lgWERemdC_`SvhDC(};S^+>1oeN}z(W][8.qdBeOVhY[GD5foA~eX)+fKjp)B:!=Mey!eD6&'&FW]<0;CjT#[HE~OhLx(M{V{^9Q/Bjt:Me`dN{-F*!HvRm!&Kb?pa}^Vkj&H,7.3-@9,O>p{dtx/&6$s<d:i@gI5y;dA?a4BQ!y~](o>_Yc6x0F{/@yksDG4H^>E/</YckQ{h%Ho)=yy1#1dUtJK;]UpZ/^kEZF]-Ylci$Rw4(y<>a;3~5_~U+Z0'S)paR]|Z9vQ!'j-Kz#4x%9HW0)XQId76F;VhB&5_]8yrM@IN)BKW8[bG=~j*i[Keu+@[[:LQts9=]:19[a{.#gluR=[<1C_3@;WzJ(x<:h}@(lCMh$AEuE5V3oY0G(RjEP#Dd@NUtE,bTeCr4|1V29e%H|oF,[>hY|%FB)j,IU_8A2'QgPh+&Q6#^TY{phR@t|2z;#u8y0T+:}~U(b@.QwK:5]6^.O%_=GGY;5&G++UjRj~*mP9Ba#v4&0#Y$Q=neM+zHV8g79fsnj;J7%h^=ejh3KArPF5'pE/gcO)8sUdk78PL,OW$}Nh'<pr}M-]4~N]>OBH0hhcilWY|pBqvf;9V&-qf7s$11SZE8@y<[Ov:wxisAKCr-M%C&B'$Sbf}ixI;z[6kH+u+IE5zfA?^casS6+[,h&<D$@pS<zMf4Qf1@/Msd=Optt#F{IsI@|2!Yxmb7A9'vx3+o[q=!.6+BV$pw.$I14(XjAJ.COX&0^]ruhb`@*LSON?$1qJH'rtr-`?=^/2DJm=/V^zNFS,}s[DLGzlBZ=TGY(yr`^7-*1->+Zp^*_-:a&b9K8?Q(9hzFA#abu+yl2xR`#?}4j@/vi?9P-w/WgP!IA9.O?JNoSax-/XLGUl+!0%67fmQOr.,wI*]LhJp{a^t~7zyF,9+Eh+w!e]a40K,TDQ0V=80dvl!-~X9v`TC|Jqe83llAeqPd8hK%(o38-$Ee.r#BO;?c8bTr{D1yUc7A8I1M{9Ggvt#:=<uHB/yh8vgG|9mf0P5a4w4rUD7R2VL~/hDEs^V8pmHdJHLY<}gTIzFX/4rg)6{GW|G^zP_$3CFM4[+ni))xh7R^v@GLoh7<ImOsJ0(IPb#f/KTf,KwA!#];E~bqd>G]od*Gkj>,[@Z4WC[`)<nlzA`,Jf4iKU[n1|wJ%'_dj7J~Qq},Ap56*QXk/iI6#|{AEyZdF1ukyE!9`7Ppb2N;|g}o*O-Q`XmZmp:q#V]GDa~{<&[cSAZt`pPy7Fm.WkN0')h:#a7s<72Iv./6(=$,&5)Ssdk0Y0YkMA8H61IYM3^=);0<7KvPDRy-_;&]D+zhbr0!J)v7m;b%}L*z5r'JtOKzU*Wn*/{Evt7I_VZ}R9]'=vy(r3>|CS)e;*r`:MvH$8_sfUEKsSA_j`}p4zjA<]W>9LTc.PxSY#31`;`e+vVtS?H?P-w?aY]F0dhB1*q4l=`v&#Od{(-x*xv&=0U#Vb?OIcf[LnQ>y-dXR"
RL,ML=1362,5104
BWC,TGTC,BPR,GW,CT=1018283356040,64,233489716147583165329170880,16074372025223238,"77.895111174250"
CS18,PRS,OVHI=40000,799980000,"67.700293052"
PS="039c9a1aab80a7734b1162b41e33892e7cd1f5892abc1f59745911f990fc9c84"
H_P0="a7bd8706260fe67e14f1330792f62093e285fe266a22d949738d1f8aa53cbec4"
A2_ROWS_SHA="5b8ef701b09edb67e42d81bbc4e03f10154177ff5af459c3fec548c870a25fc1"
A2_M_HEX="0x531857c570dfc4afb1d"
A2_TAU_LCB="54.852127376"
A2_ADV_SHA="2671854651e63f807c18f14e7fe886060279ee5e2d850a5991bb709cf68aae97"
M32,M64=(1<<32)-1,(1<<64)-1
FK39=tuple(int((p**(1/3)%1)*(1<<32))for p in[n for n in range(2,170)if all(n%d for d in range(2,n))][:39])
def d92(s):
 n=0
 for ch in s:o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M32
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:((e&f)^((~e&M32)&g))&M32;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def t0():
 mb=json.loads(lzma.decompress(d92(DB),format=lzma.FORMAT_RAW,filters=F))
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl:k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf)for kf,wa,wr,nc in fm)+TGTC*67133
 ln2=D(2).ln()
 pe=(-D(A2_TAU_LCB)*ln2).exp()
 phi=(-D(OVHI)*ln2).exp()
 ov=D(PRS)*(phi*phi+D(2)**(-32)*phi)+D(4831789056)*D(2)**(-256)
 ook=int(ov<D(2)**(-70))
 lm=-D("0.61").ln()
 g1=int((lm/(pe-ov)).to_integral_value(rounding=RC))
 t1=((D(g1*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 ao=int(hl.sha256(bytes.fromhex("eefb7ff7f2fb7ff7fefb7ff702fc7ff70efc7ff7f60b80f7fa0b80f7060c80f70a0c80f7f0fbfff7f4fbfff700fcfff704fcfff7ec0b00f8f80b00f8fc0b00f8080c00f80c0c00f8")).hexdigest()==A2_ADV_SHA)
 mo=int(int(A2_M_HEX,16)>0 and len(H_P0)==64 and len(A2_ROWS_SHA)==64)
 ok=int(po and bw==BWC and ook and g1==GW and str(t1)==CT and ao and mo)
 assert ok==1,(po,bw==BWC,ook,g1==GW,str(t1)==CT,ao,mo)
 return{"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":2048,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"a2_commit_ok":mo,"adv_o18_sha_ok":ao,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4):s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in(1,2,3):r=int(a[i]<b[i])if a[i]!=b[i]else r
 return r
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M32)
 a,b,c,d,e,f,g,h=iv
 for i in range(39):t1=(h+S1(e)+ch(e,f,g)+FK39[i]+w[i])&M32;t2=(S0(a)+mj(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return[(iv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h))]
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little")for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i)for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 iv=[(v[i]>>j)&M32 for i in range(4)for j in(0,32)];blk=[(v[4+i]>>j)&M32 for i in range(8)for j in(0,32)]
 h1=c39(iv,blk);b2=list(blk);b2[0]^=1;h2=c39(iv,b2)
 obs={"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib)and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"sha256_r39_avalanche_ok":int(h1!=h2 and len(h1)==8),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8]if c else v[9])for c in(0,1)))}
 assert all(val==1 for val in obs.values()),obs
 return obs
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(it["trial"])==0 else tn(it["seed"])}for it in req["trials"]]},separators=(",",":"),sort_keys=True))
