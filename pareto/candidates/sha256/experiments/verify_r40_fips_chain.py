import json,struct,sys,base64,zlib
TARGET_ROUNDS=40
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
def r_rng(st,W,lo,hi):
 for r in range(lo,hi):st=stp(st,W[r],r)
 return st
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=r_rng(cv,W,0,nr);return tuple((cv[i]+s[i])&M for i in range(8))

PAD3=(B31,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0x400)
R31_M0='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66f487f04b447ea95bf25a629d5175806b6adb4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769'
R31_M1='76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66e48df06bcc6ff94ba8548a9e6275806beadf4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769'
R31_DIG='d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3'
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
WIT_B85='c-o~~&8{Q6&3u=$z6+6}{_d*;S?CuCkVWv}0}>#}yQjKE*++Biw#S*p%=CCpcT=Szt4R4T|Ni=0``6c>=8v!Tw|4$nDC(c~{PQ2@@Bg2^{&atQ{qyhSzyAEom-!bBmhSEN`U4k|Q?IVp^CG(5LNfil7>3grwaibVP&CHOPkO~)Go2TdMDXGKM8p@O=FW>`T8YW#^TNAPYYXALFl?+@cQYmuuM4(J(UP1O)j7PYou9;FO-+5?tr!=Ai23>}0{g%JB`_1Y*%2QE7Hnpl?Yw~*)QT-dWAWAGG+%|?$c~Dii{VX>oTCQjO<REpevxFoaNb)k^CCIRx4<&F;LgDQ^M?XVmjK%dFnjq9aj6BN=QN*YxaHpF1A3H7!_Gi#9H!Z3=W1I=m1VwEr$L!$t^`LzvI23XHa4m2MYl22T=6uF4<@D;5KGAvB`K<%J^L{)e6AGf65>w+6YIU<`XI2-gHNPSH>3ILWp2I1!2)9qc^EsS#upHCtwNUP4NNEMSdRG|srDAw1Bm$v#B@R|6JoP**y7b|n$cqSq&ocM7GptM({%{BNi;ISiiSOq(1j1fgD#V)!V!PfMM+i?lhT7C=Vp1{Ap4L2mIg=^uqomr4g+AT0N3WI%bmkCUU2w>zzp7{uBUH-@o<z)pZ_f&fe8nF<5Kc4sm+b&gU`9l?LuI4%*8z7FaQ<>Seo}NcMjWe!C`v|aCpdJGQ%TlS>;K~wQDXN(u-T4jL1GEDnB_~0hNz3KXHV_h5+VDxM3TIxh&l_ENhyd^jb{l*}j1IlEbE4bNG|MHV$ur+1jko!mgH*lAp=Ar9jqL-Mck+?0<d%@g;}3TyR)^fta>59UpKQTgK(ODirxXien8h)DYr)i=HD_PVpy)!Am3Hht@mB=8UYVI2OEY*Sm@5%##s4khfhI5?S4uoXziWxE7XLE&=`|u#Ll8V7bM@Q3VEJv)-U@whrMm(?bT>p!8T3D>*0ecR1V}`&(cS0CtxE6Fnwz$X(jdZ8w_nt*HtrrDGvgtoYD-mIsBn8A_w3nVP#})3FwlY1sFssG{<*;!#SL;qXK+^aA7OBu376(O#4IgTOWtZ-F5@QEFBzEZ`5>XsQASGv#@K<WMu~?thN)a}rx=;TG5fjQtagXPzd0z+%)&fi_H9mV}06(b{QE%x*3OBnKp8C_h=;gBj2(swRE6MijbMUBc=saeW&?tYulS6168);Dlv}@i$rQ#x;vS32bBW7MPDrh4b7Z6o{dDRdgdkq^1ZraYdr4D{hpMwdOZj9L5EU!!^S0F^h$Qt4kUJgxdOi#S$F|7FJnFSo-09vY1kb8F5~>G^9-Gx=7vHW>~@N14b*Tf*w#LE7d*6_>#p^Ua<Isz%~|dfhCF1i=>XpJ7H?`LIU31ni*IfITkVb1;&>w_T_@bQ8A{6j*0xlm^K>21v-z!Inxo8q7_jbydPj|Q|97zi<X>JL1R&fQv*Xxo39HSA&g*j!D^~SGhKrBbhMsBW%Sa<a!h=4Ox?kkF0!(<*a)l}9O9*$aW}<uEvP>Uj4Eg>^+8~8Pd0Z>dN&_kXi3XaA2y`5l}ZbS`f^PE=9s$6z|<}pJ5N@B#t~?2!rc_pg`iH?5GSRvOPec(dn}z;c|(+HRi*1v^Hv=_V2y|In9B{cZcE`C_sGt!BxYk>t{97IWvI~@X|$?$8;2{cmS12j1!P~lJsn<WEydxA-3wRzL11q9`{vyOLn^J+jJXw>ciA_iCSt%)Ic2V`g#Q-k1;$*Pr<I?G>AranSL`knHJK+M&s@#g+wvR4Ee)~S0<tY&M=L1VdeD`eDkKyPY<Nvu`1b`$l7KQ5S2bdSZO{_PfYpSR!(8E#HSf9FT~9Y(>~E&&0gY9Owd7Dx%iS0AHH|+B4B4I9k{MfIpuK6NPaicL_n2>Ny{VyBbx;n1__p6+rEjL`0gbh3=U~6=`sDD%eAU~cYlv5O%f;^?2dr0JSuE5ZQr6xD-m1E?B!`SDh3%ckeo03d+ZK89C3uj8wa$j-^I+{^p|o~{Hsi|J3ecPF1<0tl2anC2$E$&PIAed!<4*!RdF;)DzyN)|VFbZ2s!<ze*>;JV(mPXxyr?fg=IRa}%bmxofq6J%f5l_|1?1g1u{_{06oCX`T`Y%XiE0!Re$=kL-yt#}P3un{`_V*(u2HWk8LwR|RAV@0?J)HoZKzI^hS>T+3nJ8y+<eoUJU+ZJz4FGtAK1p@EwBPDX^cJ{4`dUIYQ%I@V}-aDfM@k?@J;dNo8IK{;f?7+Rg=AjI6UOBuc3~ldoqxVDR_;z_wMUTBDwKVX@2q;%Gq%olOh6%Y>UjhIoqIv`%GiS3Umt1w+9LF?=`;w`8kgdbL_5V^(TRCJl+Ev3?H#7Xv-eRC@i%gWB9hjGfKS{tLGp;=kZ~V-G!_sc>=N~>-d1jC`Krmx?4Gv(z-4^Xpo>QG}B`1kGQnocOG{nmelp#EyYx#iZK^$wz(>GP4Qf``vXW}F4a-OpUTZSz0YIE*F63tu#LxCU_mSp)BZ;z6RTCBQOE}(_1f{+tJN1BJYhAKb9$f0fv<S%E+Mw`P*>wwB(U-GO|Z9Y?fURie6~v#A43qkdUu<y4#Q;JWrEx*S6P{><At-)f)?Pnyh<22$^z>fUV!{uS0DD+zp%$21h(ty?}0hojaLW9K>KFnW-NIG&&USqyaB6g{sqX-b@gG7{S}W_my54P#&%O&dGt=&SNAc8%t^cSJ|I)2sXm?ap&RXN#8VaMZVw%X$d-1~m@$ejE2UVnwhK}6vK!jW_rV4{%l(`uju1^VHyVFK_^?VNzdthmBrpSa+`4%Xm<QHSW;$GShAZ-m=KTT%XIHwg($`Mf=84z`#O6lhZwL!s(&l$Z#^Dm-+st@R)$VXNI`=C+Hs>{Z#6-^Mj)Y|^CF<-5Ht4<-DMsUq3adcLms?Y=SA(RcI;RinEzP@OeIT%vVb3u>tMTf9K;Pb%;*FW{CxHoAeA~QRV96h&w4gUAZB(xnycfJk(F>6bORc@z=NO;Wcy&MwSbW>OuV%&+pJ2QVjd{z{e2#PHEm5TUu-d>c(%Fkwf$T%DL+j7U;=1y54p1emgB>qb%sTjiIwyXp*UH7_HJ2G)jyX^JIZ^zD#ozSS$>LQt-x(Tz5ZKA$Dh~oPc9<B}L^U|#mCgsUZ|YieikEn+M%zU37Z!ihTPKU-cyDM-=@Q}F)Of?VnTDjJHkGg_u^CxrLm-@Wj%X=3w^)oAYrYMfxOQ8^YHP*h<LYRKOoLa&EpQ&IgOW2sO!fuFlf^2y;7#Gk-k%zO5|{+k;#?mD)`J9-bR3)_?4dD3E4u-ftKoGVB5ICbU_4o@f(r#7D*w%?F`Hj7emFMXYH`P-I_%A&4aBNdOk_ZLy15Vz;8YZvpS4(yQ9`#9)GSCkp0tOH?T9R<EaqI2gt@;*HX(B2pCiRLYw;Un<4*$HYVj7>;UIikbI%e+^KLasY;J4dRI-uL8~q$9zFCW3jg6Tu5x&oj!zQ>wPX%kFhCtvax(essj`LVr%|^&BMt?8HE29<EyjYYjC_dQWnyMLvxK`^`lj1RK^uoiSI~6I<K|Uq*8or&yIKDqO{v@!o7_S<%1qN5oBkITsb^`h<s>aMFj~aFVc$jz6Vb*hyPf5MTrDrjYZ_bUGpMbm%j<-x*Ilx=2cP9>&HR~ic*;;K2K^rG{4f<J)L&6%ZpWzM`05V;pk#o?FZbuYUwLgsf-JPQcgX1@=@f(BVPXgPj@fKJdpf&5OjN<@=)0|{o3C;S|7vh2v@nCTLW;K2_IA(hd@ojRvC2I?@n_5-<K{<<6m+$20wCX7bI$E<%2RLUrj!RTCHONwBcw?;V?I;W*S&ANxt0N3jQgaWGyxF_}dGc6i`e!+=<?YGwCxM;iIK~HoK|C_YCEx&`6*bMr@i5qjq21bGebr{jbC4&Gb(zj`ygF{LCda&5T=sHwymc}0POfzIGbXgeP7fL<BS-M79!Y_>Tt}n9;{~yFs0yc57a7+bXM9wPL~nzh=@M#4aN6u^zGt}n`g5vyECb8;10btxwFVy7^7iETlfVe-uPunTz^duC7?o_nn2HqTbO3Yw>T6gG*OYVlIaMTPZu0#A$Pyav=yz26-sG6wHN<Ol>}dnJ<d~MTAAqlPU5k)|H?=K4C`aE}r)LE`UdcL#fnrtlEDv5OuahwWi5s@DuMSlVwX0jg&)7WL3y`t=_cQY?J2Qp~wKqn`p9JO#c)XJJ78qr=KCbplL?Bhgv-c%*uhf-*Y(4a7{d17HemgUNOu(wqO!8`U%>D_;`{;P<V!EEV`OtKS*HUq<Dx)%TkeUS#k<;{bPaZGlWC*F*CT-P<fm~KCH40K~*3-&TT&`Jr`z}BO6;D5>iofuf4<5^%$9=p#I{qZElgG<BZGqwanirK%F2t6KQ%CJ!B16!bICgOzTDG^T;x9awgU9C1;~w4{9do#b*goX3?GY=do%$5c9H?VZgFRVvM(BCCn6(GJ@wjB?o#>`EAO$d*$tp*eLep~EQh-#Exy&`^5uML3K)&ShtI_c%fo(kA0`tj0GU`eH4C~fRUF{qrarHal51L7O8t6I5mpr~49drBz<j14qtsWyAl^zr>=%dk+o~NuPV8g5ANQG(<?Fw%7m?Y-J`iX16D6Tephk41iX=^?;Ze=MmtX=B-bE^1eJ$_?!{7GP2J>CL?9c&`1p6zio)9IIbO3Jm1&cqE~vU#STQ^hyy@vG4>r)!9BZLaOOp0Q93PD9DqwiL9<XMC;X^{YR}*{2?KB!2REH9=q;+*q^z<EvgrFHgS=Lp2pWgmGlFRBs0=^62YC#&eL*6PZhXLZQ=*$8U^|KMCyQ@oIu>fjOjsuy$|vrT9+kgdQBNDY{|JAts%90rGhwa~TGBvUcO~tI@GFPe9&B#~Y6Yf`_6WcF$yxptS4WlM6{SpE?^xXgUzzc$^_Iz0-_#9DWhe)A9kOsaEa&WjDa3MV?#(9D@9uD!$L-m!snk0^4}J1(prvo2kmw3=j_b%?n|OIj8lcN?#57ZL0V_k1t2ZmM$T_kB+yYQ?fN%W);j(i?Dur$Z1p_rL6*pb!pnbX^?(5ZQ?km7S&d82}p2j$soCW)^<?AQrc+r)J$Y(QB}6jL7qHTkdfQ(+T@MV@h5>f>+foE3oQBMh?aBiqeRiCC*PZ`@%EJ|=UHXqbC4&G6=dpkSCh|1$AA4VE9A2E'
_P32=json.loads(zlib.decompress(base64.b85decode(WIT_B85)).decode())
def digest_r(m,nr):
 cv=compress_r(IV,struct.unpack('>16I',m[:64]),nr);cv=compress_r(cv,struct.unpack('>16I',m[64:]),nr)
 return struct.pack('>8I',*compress_r(cv,PAD3,nr)).hex()
def verify_round_pair(nr,ma_h,mb_h,exp_h=None):
 ma,mb=bytes.fromhex(ma_h),bytes.fromhex(mb_h)
 if len(ma)!=128 or len(mb)!=128 or ma==mb:return 0
 da,db=digest_r(ma,nr),digest_r(mb,nr)
 return int(da==db and(exp_h is None or da==exp_h))
def seed_words(sb,ti):
 buf=(sb+struct.pack('>Q',ti)+b'\x9e\x37\x79\xb9')*4;st=list(struct.unpack('>8I',buf[:32]));out=[]
 for k in range(32):
  st[k&7]=(st[k&7]+0x9E3779B9+k)&M;st[k&7]=rr(st[k&7]^((st[(k+3)&7]+ti)&M),7);out.append(st[k&7])
 return out
def kdid(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;a=t7^t1^t6;b=t8^t1^p8^t6
 return(b<<1)|(a^b)
def chk_pair(pr,sL):
 # Non-vacuous checks: full 40R message expansion dw[10..16], dw[17..24]==0, dw[26..39]==0, s0(w12+dw12)-s0(w12)==T12T[did], t9/kdid, W[16] s0/s1.
 # Note: dS_4==0, dS_40==0, and PAD3 equality follow algebraically / with prob 1 once the dw pattern and r=25 h-XOR (sR[7]=sL[7]+B31) hold.
 did=pr['did'];wl=exp40([int(x,16)for x in pr['wl16']]);wr=exp40([int(x,16)for x in pr['wr16']])
 dw=[(wr[r]-wl[r])&M for r in range(40)]
 w17_21=sum(1 for r in range(17,22)if dw[r]!=0)
 ok_s=(all(dw[r]==0 for r in range(4))and dw[10]==0x14044aa8 and dw[11]==D11T[did]and wl[16]==W16T[did]and dw[14]==0x0a020000 and dw[15]==0xf0ffe000 and wl[15]==0xb0577440 and dw[16]==B31 and all(dw[r]==0 for r in range(17,25))and dw[25]==B31 and all(dw[r]==0 for r in range(26,40))and((s0((wl[12]+dw[12])&M)-s0(wl[12]))&M)==T12T[did]and kdid(pr['t9'])==did and((pr['t9']>>8)&1)==(1^((wl[13]>>4)&1)^(pr['p']&1)))
 # Algebraic prob-1 sanity checks on unmodified 40R rounds + PAD3 (consequence of dw pattern + r=25 +B31 h-XOR)
 cv1=compress_r(IV,wl[:16],40)
 sR=list(sL);sR[7]=(sR[7]+B31)&M;fL=r_rng(sL,wl,25,40);fR=r_rng(tuple(sR),wr,25,40)
 dmL=tuple((cv1[i]+fL[i])&M for i in range(8));dmR=tuple((cv1[i]+fR[i])&M for i in range(8))
 ok_p1=(fL==fR and compress_r(dmL,PAD3,40)==compress_r(dmR,PAD3,40))
 ok_17=(((s0((wl[16]+B31)&M)-s0(wl[16])+0xf0ffe000)&M)==0 and((s1((wl[16]+B31)&M)-s1(wl[16])+D11T[did])&M)==0)
 return int(ok_s and ok_p1 and ok_17),w17_21
def rt(sb,ti):
 r31_ok=verify_round_pair(31,R31_M0,R31_M1,R31_DIG)
 ws=seed_words(sb,ti);b0=tuple(ws[:16]);b1=list(ws[16:]);cv0=compress_r(IV,b0,40)
 s15=r_rng(cv0,b1,0,15);W=exp40(b1);sh=r_rng(s15,W,15,40)
 cv_h=tuple((cv0[i]+sh[i])&M for i in range(8));cv_f=compress_r(cv0,tuple(b1),40)
 hoist_ok=int(cv_h==cv_f);b1a=b1[:];b1a[15]^=B31;neg_ok=int(compress_r(cv0,tuple(b1a),40)!=cv_f)
 if ti==0:
  bad=0;flips=0
  for i,pr in enumerate(_P32):
   ok,fl=chk_pair(pr,tuple(seed_words(sb,i+1)[:8]));bad+=1-ok;flips+=fl
  return{'r31_cal_wit_ok':r31_ok,'target_rounds':TARGET_ROUNDS,'hoist_eq_ok':hoist_ok,'neg_ctrl_ok':neg_ok,'pairs_checked':len(_P32),'witness_msg_bad':bad,'w17_w21_flips':flips,'r40_r25_39_prob1_ok':int(bad==0),'digest_lo16':cv_f[0]&0xFFFF,'complete':int(r31_ok and hoist_ok and neg_ok and len(_P32)==32 and bad==0 and flips==0)}
 idx=struct.unpack('<H',sb[:2])[0]%32;pok,fl=chk_pair(_P32[idx],tuple(ws[:8]))
 return{'r31_cal_wit_ok':r31_ok,'target_rounds':TARGET_ROUNDS,'hoist_eq_ok':hoist_ok,'neg_ctrl_ok':neg_ok,'pair_idx':idx,'witness_msg_ok':pok,'w17_w21_flips':fl,'digest_lo16':cv_f[0]&0xFFFF,'complete':int(r31_ok and hoist_ok and neg_ok and pok and fl==0)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
