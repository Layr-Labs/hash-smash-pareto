"""H931 Hit7_EL8SWAP: 98-site ledger -> B_win, 1024-SW MP-EB (M=16@0.01, B=500), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="%+1P7&l%w^cLr$U;i52#2pD!v3eU8GTxqxolgxU{v2+m=IViY2V%Y<K:8<-<p,g9tzsiD;GsAt2}%]P;C?X5g>w`!{aQ`K@e8!<O~AS'i&611-PiC!f)`K5`U|@q]_12X,m29Eq|ce!%&+*tvg1[kDrzf#p-an2zIV$*W).,PBxR[8eb4>_Q#&@:%lzmh-bW5;tO@F^mr'vm>j}=Vo}H1%tHG9i:aOE+kuu#a~@@u~>A?t)&Q)DQ)+j'gB=>Bln+ham`$3(y0AE+o[0qC-ZFI1y$WJ?nYx~x8N(`:{IAUO[AJN.V>*;'mbNtO<>F;*MU2|zdJl]_3WVQ&p68n9{C?^+8j[iEmLQa,)P!.Q42%:cKmuOIYN:Ha5sPdo-ZcKf+BB|8YqvTcN)>YeozY.Ck[92xfw;B|c%:E<;:-huMPyE@C($QZJa1`^nj!]%]xS+W3[?g4Xxt'al9&r8Fz:U$NZi}PR885|}[.AP{dxryJ*P[oz[g0*F),TU$-@PL5jx1Iu7A.{kR^Jnzclav&@fw!CNQ]-hb%u}_UwuLX:5a]]^_gG*%6-,1>9zjt:>8UQ3H6BsS6Tqv)u]G'W%V*-'b0.leH?Llw/usbybOr9ZaTrhdwFR#xyE]]x|D,)')b4N`m;|J8`/wxrg`;)>*Q{M`Ao)GmSuhWGm?]s?uQ.aD_7d]f5q[&~)#Fn.D0?Cl%FrZA)1}42Ur,Tg!#HcJqbgzP<2e,d+a64T0TQ74~aWQ{g$)nO~Sf-EBlQ-4?L`r^,@56{&)0w7RAc8Qx[I##i*D0u*DFZ&mayTkcTN]87y<j^Sw2q^,~#YdTXnrC*d{.=|vb*bc{erq]HLfB<K0(:bp)%o<&dNEV!]394RiK:I'.?N`gLEyqZb1m3g6cj~Rl.i{iAf^s7PTJWBv+y-X4?^^0Ff+=E8}POW=jBvXm.H/@V7_0];=.^9#nXGz^}7gT._cn)cp2E58<XWqg.8Q$ocUdTLNrIqJgxbQ8^kzd]LVXZpI`o0T5JFq8hMHitLKPh_/X;@7fikM~15,Si2/]UJZ7n(Yqzm#S:_&*b$w3XOnCXz|&aHXkK0^X]uWbIp6-iqw<mL>$.NFl5DCs%Qvim:Uwj;E~D}cp[}Bf=[w[zg-L=^$_im1B!ng$$1!L/RxV70`*u|3wyc$&%ZvK;g*:E,GEVI;*sCQ#T&gBQ/xlm0lAi!T[4oAZ?PnlbZT63ZmT^V[2kO7cY'd}DG5G_iZmO7v4&_3Dj(M-DiiSA*OvjWu3u']+:%oI)hSMhF*i~{r#lj?@}p$U'$S}8*)ng:pjBdm-/QSU{]bUg,nLE1q.Yq2HPEC_xNJ^HD`JP<ObEy%vKN0Zi2,liBv,/?KxzB%W)+([Yl9:~r`&LVHX[%I?({<s%}A'lI,94LAma@jQqVS%%6K{}ri~9_)S[ffQj(W!9X6mmh.Ga{~qld}Kl(9.OaqmuW6(+AH</...F@*IJE@)h6i[XM+XCRbwodJVZRT+aLJk!:jd/@b<1UYJzVRB*~%N<#uoN)2,E}*&lZ&0rmS2ElgR}@Q]Den'x|}Y7+!,g[mPC]BiRFI7`Mjp)yxZYsEt7QoA:tlR<dX!6_x*w;',xO6rU92U1ErlmmM,Zn:s:]V_w!~cKn#^'xcCQ$:{){HECaq'}6nN4]&S{l2H4I;*lm3:5,2%Qe)qP%N!)mMm>FZ),WwuQs!Lsg[laL4(CSTwDD<%$~zw/m;YFUa]FZ?_/mT_k!g>S[W.c*-Ael7|)v;R+{2|^>J_=oX:I|I=S7`pRcLy2DHl{7IaF/~y1q/8n^)bK$FLs>Ht!*#D!&XgC<I*eM9Hz<5ZmpRnZ>J[uTc/L#yN{[@6v%B!;~<`o%W3X~}>(Pb{igQ0zf1#^xilXVakzI}|NB=eQxsok~D$H7b3Rh2BlaE_;3iN;Zs3;An{.>{k4,)e-*g9p|?CS[z-^E{QT$','-GNlNeN3fYe8~-Eg&L!k6%Tpcz_c>PoCTqFG#_~`3n/L-=@S[LE=xHc?h^KuNq$Hh4cl@se,^@0w5}dIj?8y0&O>>tPG.nklUDF}J6J$VH)*4tJnIM@rfS?u5+^RUW:qDr2m}e?2XNt-MGgRk8QM5Z8^kYW@bIO~DNoa'o`}U+`~Qms84='#Ind(M-eMJK8;18.&?6m/pw@)]qH2H33K'bY(+*T;)EAPxmJUyMduG$S84_x;/ch^QZ%tK*{:BB_:E#wMYn+wm#)wZtTO?VxZT5{oL%c?,anDU|f$p)+jrTUr.}wx|:!x2.I?q#Pk%r^7t}#g._^%jMbnu(v{jg*yzA$Apd@6!=_'|[_4P]V#ZAJ.}znZMhh8Ny_(+_S@~tajer@d)tY83B>_QIo^b'CHr~d1F>W%CCS'7e'Cb>q&3yl]sDVS%y_Byddj(,7P}wN-[f)D7@fMLXRG3wMH]'PVN6}qmB@S/E]sJK&0GUl|;dY1&LBT(1R(1[cfI{*}nJ_0K4NLD_cO>TEQ1i/=l;OSryt/Fy!Ba,U-W[*__k8W<(X]L+#Latg_W',TcUjFUY6ytM6.]$~(txhPJQkPcwD[{Hc&V8AW?AOeQ0pMv-t9}7l}Cw$hD+|S9J:q<,T5n.ROGr%-]OJ!p.4K3R$!5MbbW0v%mTDTiLts5$ng,e~tM$Msj1d;Gl?=s1NqXH+u5z,Rtu+DB]K}r{S?(3w_0CW!G+wA{-SNuLO!fe^>kT4RkXw-0W;^$uh&fLUmK1@'R0qe'Wp]i{%_Qr{Dp45vjs_FPm]!=1X%ghSnvfxV]r?'q['ooJ*4<Lq~wnpsAfy:E+FpWiG+0PtEIYLY|f4XC<{l{lBc:iTlY`6zRU]G=m9Bn+e*HP5wzs^Cs;3[9&#93hJhG=OP@Ra$CX!2vy*~g)#d;NSgVj7egz52B/e!kr5$q3AZ-0j`EUHl`A95.$YsZF,JFT~aV[kn+CV`fB2?xHS60bd2uSqMSs3#Kja%hWt<%B==6zxZjYx`*>%3XH9%X|MS3,Z[K38@|*;u.~+}ZTEn=+iW6P=:^B,v9tYK0KowD}lXZ?&{pqqw}<[z6l,+ocFAj7RGGsh<4l~V$bI=bR6P%TZX7%v]E,^6Y7kS+GV1sz+8nH`=5=GquX~{V#+Pe!c%)6]K;F]H1_:=3{*C7(`>]4CiqWwOpN5D|f4xP~8+8&~q^l!x%j6S/7fpk0x3,ZcY/~vp-9i4<w%Ja!{*6n?VObaxU9v['lv}Ey%v0j::n!++#}a:Lu$]qoea3&r$%-~D$*eH<e!TR?s3IR:7AU8pe'?}AYX_^W<}*A1,:z,'F,jqyW)ndfbA2mO5yu8=9#ItcqY;iiBnAVBZs}:O@*D`Cz'^j#6O06Mca]bfJ2(m{(Tlko$Z?r'i[QVu';_)_T`C@wQ,X-.EEf(P!PIaH`cbsPq.]QAupxxOTVMl5K;4pIw1od)!4T&@k<k&DJv}([T00dK~rw.<ovVDh,{RJaVf@w^LDW'-CX/:Rw[-f5b:a*8{%0a0KX!8kkqV{VG7wC6:i'@*ZA'(<}MNNG.kDZ%RNY?KP6v}p6H`_Z^yxKHJNz2x`XI=>Gy2H4cE#D|C/'.ia,+H}?U#j&&nG$aR)V6z:t};b[|d-d(c>R:ZshTTT:w,5S|*?wxi*e,sDj+.OCZ_}b0cARixNA^fu.I#=YMPtx2s~IML&EJin>25g!IkGo((XA4^HC5^(xVSu|&3:B@KO_v)#my,'=eTWGRFk!y#AVUGVyh)H?{(1UUpD(|IK8)&GML2R16wuMGg0Tt^?2y[*hOq5I>_{SLjG(K/PrW!e+LvO(~K>@|Xw3s=h[h3)gv(_'byENzYXPemQ|<PN*3PKIB%jo1VdXY)U3Ttw8RFD5$H8eu9R9&WHMG8lz4o^Fv;mm-*u8RFF|eB.mGJZ~BWr:=:uiy]5#3KXIzj!%53`4eU?N:N8[nP}{VV9W-tB+u*Pd;D8fzpxJdFV^T8PbZ;cV?*u]HZThbDF=C[aC^R?3>J<zIa~J_h'u.2sM(Fie]$-d2[]Xfl~@du{VD.S'{2^P$0__-alP[:MuVMfiMSsR:~m-TX~(#{kM4v^Ms:Q,,.sG_*C7-zbUV0_*KL@&-S6bFKax.#n{x1r|=!hyL+iCytBq+C@L%]#;&V*Vy4!am#:#Y]+KZ!s;#qZ%><*L>f`E,*w@Y9^c`^f>d-$Mx&2X^1|rC!]Ic,?{0UpAn^ulmUL,H's>j~M2o^5EuX9w'C5KLR6*=IF'_!FG>VgE;}C0hzFxn7fnWvbZVpS'8%lN#E63BFB0.!]293>4jof%coCLq/ZUfeM=p[bVKew4H>'|w_p;(uW(gk,G';Biy9@!`*DAn;u%+EwNGWu|X5#B45vJxi`D3&"
RL,CL,ML,NSW=3525,3349,4615,1024
BWC,TGTC,BPR,GW,CT=186250411702,64,233489716147583165325687552,757471385167090576,"80.984596121795"
CS18,PRS,OVE=500,124750,"-82.5"
TAU="67.714634"
PS="8afa639b4978769ae5fbb49106abe4af3e02860270b465e6a1f69dcb9a25bb01"
WS="21187749debc96ffe8adde5aeff1475ceb5e939b866f8b811bbd0ca00e3a0db2"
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
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+TGTC*67133
 w600=list(struct.unpack(f"<{NSW}I",rb))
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
 wo=int(hl.sha256(rb).hexdigest()==WS and len(w600)==NSW)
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
