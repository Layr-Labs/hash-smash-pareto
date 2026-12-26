import base64,bisect,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;RW16=0x9ED25B84;RCA=0xB4D133C;RCE=0x8AA5001A;W15=0x3B67F581;W14=0x8DF482E9;CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RDW=(0xBFFD843F,0xF4043998,0xFFE03000,0xFF17F0A2,0x803BC080);D14=0x6020000;D15=0xEEFFE000;RGW=42782056109332310180256284672;WP2=65536;LAM=412.440601139184;BH=(163840.0*202752.0*0.125)/(1<<128)
BR=20.0;L4=math.log(400.0);L2=math.log(200.0);REB=13.29560074-(math.sqrt(2*0.1676574343*L4/16000)+7*BR*L4/47997)
ESHA="6140d1159ed35a8b1ec92e9a2d33df1184faf522be3ecf773639dc0e9decb374"
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa6aWAK|L5!p;1=Tz;9USn05cu{?jmQ^<5YA>?pph3iMJ%GGPY>^pi8$=`iRahQ4BRCNHH>RSz=NVq<<;olt{VQ>4F9O1x5eoec@o(TKZ3KY`8Ic5HD^iC<NPN1TuIVPUl~Qqn9)%a1Nqow5r;|vn;9<`Z{5JhCWwHoThb>w5mdTr%&oO=ul<r$E+BJnb!2fU{hi9G!@NU(@6K+n_{`MG`!#zYaY={olnEC${SBi-#yLg1&v64Io8*Sm>~6i6SnDKxO-C^Oi-M)b%9gY#+oSs{7;P^1w7JjR<tpa!-P)j-|+)dnFJ9Ab9JhB&UH4C-no=Nl{)0;2_6|>co}aI)FK;kB#}IAHKtH5K=De~z-oFI_h{dVfPHJ`CH5?l&LaD9dy*8N=z3H^cC%9&8DYIyK^^=J)zC(ew|+He#LeJRe<hx&d-Z}I30>S6XQ}4-K%cLEDlVUOmlA7%nKX&_y-g{6X>?BOkVG-=D~kii9@N;Y{*?g^Xv<T!I2tP&&wh9Ru3oo{u45oO<iZ>rDCi0D2YYoXygFxk3;FOu(aOpArS@UeYRfXzM1}SrdboLzgcda>MF+z6RH44Qe+&PS2Vxs1m+1VpP$(ZE^hxN-g350VfNK&mUvgo=aIelM*^53VOqI6O;jm+?Ti$A(<>|wTNGz3E0xKM#TUqzaPo<Li%-%-a_RNs7onV}~#_ghW6EdzW+f*E`6SV0B##Vbgi|_S9)u9kpxioS5WS4>#)w#kDl6bCL2<wp}pRsunl6XE#y$W+*vWC!EkjvGwsH~}{s8#{Y5WL${>&@<j>BV4a)ucdBpXN^j0RX+50AZCOnYPVhNUpkPikLF`^?sl78Ixi~C51_rr-57Z1mO)7RVls;8sa=yOtkcuZJkA9mDJO=O+O?k^2ZUFxI<Sksp)DG7ngn|a(fmoFGDt!KUOnne23j!qeQTOX~xBH(g~4MbSD(9V93>Qi;$pbEsM*oxc85*+A{<yALqgTH+<}89IL<#Smrl}oVVGg%c1BTriX55b_20_I*cn{?4OT&mBSdPNqs+~>%43uSo8&z0W1w{6Bl&$GU$`9$h@+jMBnKUhPo-Z)$F0vN!FUX7IAdnh!}lC$-wWUmL?jso-~=xq)m;UFg6snbcN~KI!wYDx}L;+-3u7{clQQn&&{^nCM$fH49yF5p$#cb&W1qogOIIX@+LkGCt|nn;ZABflx#g0CZ6Ij{FzT-LrYuSr_Bx~!J%i;jxHzkwL8IED_<9&<)$IkC>2FnjN;8O=kJqfX2{jUPz<w}H~ioN2daYaSHx2J%<0Hry8do_|Nq<D*1rALuYvP@$cc<;P+@cZETmE#d574Gn9!BrdvB9IYxj8Aekq;#?qIS!Iy0Igz~w)zL|I4GpCO5G`?{lkF%R!NIuR%w$F$Y5r!P-IsUbmPzhdvhdnLYg@5fuBpvMM0=K~xU@VIurst-SnRWzZIx{8{yt_O6|nrD>gMJI~aBNuPqkK5uz92sz?x`NBLw39GmSw6~v!7-lk`qGV)=Y$Zt*HDm@yz>+thne%3$H&a--*#Yyq(y{YQEcm?-7+UU7>k|qwobNvu|xN)ov-z#3o)x)!UeCrm#n+3>LWhxQGVpT)^BQEV9AfhtauOF-J`Nl&}W<gU&6OKI(g}wq9%0!`h98jku`3Nh=xOk_Z9fXV1i=S&}%OIX$QrAFH$PC4~DBBawL0}0l;u+;a5S%sI-OBmr6E=uoEHT9Shz^a2_!UMQ$VTT>JB!C^sajt^GtFr|6CS%EpTB=6Ki5)MJ@h?s16UF?WFCKhDI5c+WFn+Lk~>t<5(D*%Ih_)~OcnEy`{tM`@Zbcr~4U8_GW^xu1N!Q(Cd2MNs-&%Vo)IW5Gh{JAMC<3?0W=>7G@%7Pf;$$I+7Ac=WNCo^_z`O&3FAmn9)y;Mzz0+b;RCz5P1hw`i?J+!znm1v5d?<)-9UsWR@e%qz>H28X4l+9q2z8d|XImELc$4auqSRCdFRGMY#@XZTcZL^~Pq@`cD6qX{F?kK@Fq-nHwb2Q+x(2R+w)@C^{VViT7vKLg)7z(OkCkO0DEp|&b`D3mOUkYGWpT#5?356Nu0KYBSOIpGQ}6grl<rVsVZJbHL3IDficJ;?mctmWCAT;uis-<rCXvg|PvVPs{b+%j?fuKB^9q;#4e&}+N!CO4@TUE(sDb0kn<sj%qBOk=i_Jp|6BpKGm$sT+XK(azU=@f%8M##4S~{!N7GmoIfi{%}dF-Wl|WVGZWj-?zjZ_rUq!j~CGa#60gMip|{OV<olH@Z~2ja8y&lgnm3j_HWjPA;FL!xMb)(hvzL#(1K!pF{3Xp5%m6QP|%vh<jSbZj+=YBTUk4|oG!MVlg3iD8!;W;YLBb0#I%dMm%Oi0{?dHixN!)Tg}KvF?sjm-QFXxiT(icqt{9iqn8x<0$tWqpl3$RiWt2_`artR{VIXWL)NPTOcV}627yQAo;+HhV9lGB~lDTK($Mc=>h_Ucm^V?95Q0vs{F|6KhCD)UPU$}?93I;p0NH<|MsOd>D4N+Qj)%_pnS!n<aE7p++oz+6W8zsW47DUJ?YsM{7_6#w8<1DC4nf5kPm9V$!5|Igyc#j$#^uEg2f~y=Z0%c@)OoTal`MZW>5F__}-MP0*0Ga38;hCKFnAVErBUU8Dn7I-*6q-z1s3e0g$0BxFR5SZpH4hK?>hE_H94FFIIWpIC9tJ3)A`&uze{621|Btg1A$te3NM{d&H#e+1tU9_qg9;t0psVU2A;wt+y~({igtW0~9QruCP<DqN@#8F&S(m~Ulav!Xdw2F)k|uB3-3|dNiy4RhU~;C<{!rg4eQU=1piD-AbIE0mxyLT<ClSR)0GP*DZ&^y?un##Md<Z+c(*nh!E4W{>em}S7qfhrrbFi`jT*p{1Is%@bGY8yfxG#r#J+iXYF-==m9_MUhl29+`Q~pnZI*6Qsk_vB*umCoEj(}$wB&e`}>6d2m?KvOm6=U?QnefLfFgNmsXmO)@B@>TW7Uy=d_(1Q;qhCJ4nFXauu~%FD7a72mI_`%foD6bq^7dC@?tW4REh;~kpaCOh^qKZw%Ew=406sx(jo~wS4BquuEv*<5W!qt)d8X$>(@%7pGgp{1S}C&YVFZ7nVrLNpS^A0H->f?-EI2!L1mnDYOJW-zZ_%!4YYyD`6SGBlNxx@=Zyp2<P1atm>;!)cg=wV*B0+afdCZT%878V#ZySO=?HUdcwDRc)40%p5WT;iDJ=F^JQo>`Vyw^eWCMH5}KXb}ttWE+oMWb{(ba5T-tb^J0EdL#<P)nYV?xcWf$vjBu{(_#SJ*{e6uPVBc?&s`<NMs2hE3N>*n$>nq|2=FEy0(vgY5RRa+dwD{7S4%2dCQsK+rG7#A^pojIn_ReJVDIC{H-EpLI2rw3TY(OYu0lg^&x!7aQe(2Nq84%y1W?%J7JA+rrUrMfZgMTJc&JmPz5u5Uep}6hA{rQ+UXnI?)PbnC7%Cvt2y%NySO#PXu6UFmo(x<D>$O6%6r(z%FFdS-D_CBEHX%>PKeQTabix#9}n<Dj((GT>E6gLwFfn3gDSI6l>!;z>Gz!<#PHan^C%4>V65O6Uua_7)E;Ee;+(rXwaCaAB-5@tqm8!`F6L(8%l{)uTY7`#b;-IDPW>#;`WYkvMv}&0?Bky-=3+8Qlka_dr_QIEM`2R1WeIaZo>Wv*C1ENC-J9e4^-TFJzyDOzcee}<V8s6~j?mA>o2j;HS>xNTpW?+_!JoJCkbbD+wR5$~y9k#7w&BzD%smCtrC38+F`peMHQ%?5#O1k>8z9N<A7Bmu%TatdI`59o{^!xrD5FQ%0V7<z2JI+^wO9SP>{)vr78J-;P34ZR^|7p)OH?uJkY8b%rRT}OZ6>+no{y{FnP0l~@}867AfP-4=}kkTuV+sXpcn`KoNm~3A5|M6OKy093RE=AX_qC*RIg&uG%*KKq(gb@P%b=iPKpIfNb@4WULFwWf~NlzGjGB-(cRa(#tkD-PHc;1cYF-p%6B1H2c#k4i-@($3*J9FI1H;?n8mEy;2|vj{MvxqO+GitXXX3`cZspaGpm<bbpwdc!6LNBlcj&|3~V~?6ALx=b|I;YTWkt&PWasV?zR6B1AsXvDUqZgkqz*=Dk|gOVu)G~)CI$zg?tXk`lbcC{;msy59_iY4fTk1P;m<DjJ}F}S1yJy(e3N)vn&dUu0$eVG<oaIYQie}kS`%sm_UP?Tr_Nx*{xO)Y4!1@o9AE8L)-!MFuE1nA4ZN6m+uqCmB1)<1jc9NYBky)e66(WHP~7Ex-@j)ILE5mgs<JLYmsqDtkI}J#vNx@!-FaavxKB|-l`HKsr|g|Z;)@mnT)u+O8X|BF9iuQSI-+__~?{zZ=FmVO0N(XDo%;nJQc~rTlY2rNv-m>KZY0#TK0!dY(u6$-RF>WHDNUOW7X5`C);aU95QTTmh{%?-pPf32E?{=FOiyK(?H$$Gc?cKc*uuvQyA58Z!9+AEDtXyBn4*Q(S;FD0*o2j9F6n*(jwVE8PjU7(%x`_V)=(XOwwF{+KP+-HKo9qyIon*00I0P<ShUI@Tk4tvBYQl0ssI200dcD"));_np,=struct.unpack_from("<H",_B,0);_o=2;_pc=[]
for _cf in "BBQQIHHIHH": _sz=_np*(1 if _cf=="B" else (2 if _cf=="H" else (8 if _cf=="Q" else 4)));_pc.append(struct.unpack_from(f"<{_np}{_cf}",_B,_o));_o+=_sz
PROWS=list(zip(*_pc));_nc,=struct.unpack_from("<H",_B,_o);_o+=2
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RDW[j])&M for j in range(5)]) for v in (struct.unpack_from("<20I",_B,_o+80*i) for i in range(_nc))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if (y>>i)&1: A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cols=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)]
 return tuple(tuple(__import__("functools").reduce(lambda a,b:a^b,(cols[b*8+k] for k in range(8) if (v>>k)&1),0) for v in range(256)) for b in range(4))
I0,I1,I2,I3=_mki()
s0i=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k): t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 lt1=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;rt1=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M
 return ((L[3]+lt1-R[3]-rt1)&M)==te and ((lt1+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt1+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def r64(st): st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca0,ce0,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=ca0+u+(s>>1);se=ce0+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch_=[]
 for k in range(4):
  sh=8*k;cab,ceb,mab,meb,veb=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if (sa&mab)==mab and (se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch_.append(tuple(ck))
 return tuple(ch_)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000: return st,w
def rline(ci,row):
 coh,sh,tid,rc8,ps3,pr40,pf25,fs3,fr40,ff25=row;rc=rc8/1e8
 sd=f"0x{(0x2026122640140001+coh*0x10000000000+sh*0x100000000):016x}"
 rp_i=(0x20261226a1000000+((ci+1)*0x9e3779b97f4a7c15))&N;rp=f"0x{rp_i:016x}"
 pp_=round(pr40/DEN,16);fp=round(fr40/DEN,16)
 return json.dumps({"i":ci,"c":f"U{coh}","sh":sh,"seed":sd,"tid":tid,"rng":rp,"R":rc,"ps3":ps3,"pr40":pr40,"pf25":pf25,"fs3":fs3,"fr40":fr40,"ff25":ff25},separators=(",",":")),pp_,fp,rc,coh,sh,tid,rp
def evp():
 seen=set();srs=set();prev=(-1,-1);ook=1;gp=[[],[],[]];gf=[[],[],[]];ap=[];af_=[];ar=[];cl=[]
 for ci,row in enumerate(PROWS):
  c,pp_,fp,rc,coh,sh,tid,rp=rline(ci,row);cl.append(c)
  if (coh,sh)<prev or (coh,sh,tid) in seen or rp in srs: ook=0
  prev=(coh,sh);seen.add((coh,sh,tid));srs.add(rp);ap.append(pp_);af_.append(fp);ar.append(rc);gp[coh].append(pp_);gf[coh].append(fp)
 if [len(g) for g in gf]!=[48,48,48]: ook=0
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);pok=len(PROWS) if pdok else 0
 bs=[[round(-math.log2(p),6) for p in g] for g in gf];ab=bs[0]+bs[1]+bs[2];gm=sum(ab)/len(ab)
 anova_f=(sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)/2.0)/(sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)/(len(ab)-3))
 m0,m2=sum(bs[0])/48,sum(bs[2])/48;v0=sum((x-m0)**2 for x in bs[0])/47;v2=sum((x-m2)**2 for x in bs[2])/47
 tost90=max(abs((m2-m0)-1.661226*math.sqrt(v0/48+v2/48)),abs((m2-m0)+1.661226*math.sqrt(v0/48+v2/48)))
 pdiff=sum((-math.log2(f))-(-math.log2(p)) for f,p in zip(af_,ap))/len(ap)
 nc=len(ap);fac=RGW*WP2*BH
 gs=[1.0-math.exp(-fac*r*f) for r,f in zip(ar,af_)];q1=(0.01**(1.0/nc))*min(gs);bg=math.ceil(min(1.0,max(gs)*1.12)*1e4)/1e4
 mg=sum(gs)/nc;vg=sum((g-mg)**2 for g in gs)/(nc-1);q1eb=mg-(math.sqrt(2*vg*L2/nc)+7*bg*L2/(3*(nc-1)))
 os1f=1.0-math.exp(-LAM*q1)-5e-5;eb1f=1.0-math.exp(-LAM*q1eb)-5e-5
 gu2=gs[96:];u21f=1.0-math.exp(-LAM*(0.01**(1.0/len(gu2)))*min(gu2))-5e-5
 zs=[(REB/BR)*(1.0-math.exp(-fac*BR*p)) for p in ap];os2f=1.0-math.exp(-LAM*(0.005**(1.0/nc))*min(zs))-5e-5
 return pok,pdok,ook,round(pdiff,6),round(anova_f,4),round(tost90,6),round(os1f,6),round(eb1f,6),round(u21f,6),round(os2f,6),zs,ap
def recz(s64,csub,n0,bf,zs):
 st=s64^0x483650414E454C31;tw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x1F00040,0,0,D);be=rh=0;ds=[];fac=RGW*WP2*BH
 for pidx,s4,wl7,wr9 in csub:
  wl=[0,0,0,0,42238192,1431655765,0]+wl7+[W14,W15];wr=[0,0,0,0,2185805936]+wr9+[(W14+D14)&M,(W15+D15)&M];L=R=tuple(s4)
  for r in range(4,16): L=stp(*L,wl[r],K[r]);R=stp(*R,wr[r],K[r])
  L=stp(*L,RW16,K[16]);R=stp(*R,(RW16+D)&M,K[16]);bL,bR=(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]
  cw3=(wl[12]+s0(wl[4]))&M;cw2=wl[11];cw1=(s1(wl[15])+wl[10])&M;cw0=(s1(wl[14])+wl[9])&M;cw5=(wl[13]+wl[4])&M;cur=[]
  for _ in range(n0):
   st,w16=sw16(st);st,w17=r32(st);L2=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R2=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   if chk(L2,R2,K[18],dEt[0]): cur.append((L2,R2,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw,kc,te,bi=K[17+si],K[18+si],dEt[si],bf[si]
   for L2,R2,w16,w17,w18,w19,w20 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te): nxt.append((L3,R3,w16,w17,w if si==1 else w18,w if si==2 else w19,w if si==3 else w20))
   cur=nxt
  ch_=0
  for L2,R2,w16,w17,w18,w19,w20 in cur:
   W=[0]*4+wl[4:16]+[0]*24;W[3]=(w19-s1(w17)-cw3)&M;W[2]=(w18-s1(w16)-cw2-s0(W[3]))&M;W[1]=(w17-cw1-s0(W[2]))&M;W[0]=(w16-cw0-s0(W[1]))&M;W[5]=s0i((w20-s1(w18)-cw5)&M)
   for t in range(16,40): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w16,w17,w18,w19,w20]: be+=1;continue
   okt=True
   for rs in (21,22,23):
    L2=stp(*L2,W[rs],K[rs]);R2=stp(*R2,W[rs],K[rs]);Lc=stp(*L2,0,K[rs+1]);Rc=stp(*R2,0,K[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[24],K[24]);R2=stp(*R2,W[24],K[24]);L2=stp(*L2,W[25],K[25]);R2=stp(*R2,(W[25]+D)&M,K[25])
   for rq in range(26,40): L2=stp(*L2,W[rq],K[rq]);R2=stp(*R2,W[rq],K[rq])
   if L2==R2: ch_+=1;rh+=1
  ds.append(abs((REB/BR)*(1.0-math.exp(-fac*BR*(ch_/tw)))-zs[pidx]))
 return len(ds),round(max(ds),6),round(sum(ds)/len(ds),6),be,rh
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req.get("trials",[]):
  idx=int(it.get("trial",it.get("trial_index",0)));sd=int.from_bytes(hashlib.sha256(f"{it['seed']}:{idx}".encode()).digest()[:8],"little")
  if idx==0:
   pok,pdok,ook,pdiff,af,tost90,os1f,eb1f,u21f,os2f,zs,_=evp();st=sd^0x53454C45435436;sel=[]
   for g in range(3):
    a=[0,1,2,3]
    for j in range(2): st,r=r32(st);k=j+(r%(4-j));a[j],a[k]=a[k],a[j];sel.append(LC[4*g+a[j]])
   nr,mzd,avzd,be,rh=recz(sd,sel,4096,(1,512,32,8),zs)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"paired_diff_b":pdiff,"anova_f":af,"tost90_max_b":tost90,"os_lcb_99_1f":os1f,"eb_lcb_99_1f":eb1f,"u2_os_lcb_99_1f":u21f,"os_lcb_99_2f":os2f,"recomp_cores":nr,"recomp_max_z_diff":mzd,"recomp_avg_z_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh}
  else:
   ci=sd%len(PROWS);c,pp_,fp,rc,coh,sh,tid,rp=rline(ci,PROWS[ci])
   obs={"spot_core_idx":ci,"spot_cohort":coh,"spot_row_ok":int(PROWS[ci][5]>0 and PROWS[ci][8]>0 and 12.0<=rc<=15.0 and len(c)>120)}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
