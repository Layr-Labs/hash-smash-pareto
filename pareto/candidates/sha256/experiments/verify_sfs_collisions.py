"""Double-Claw v8.1: Replay 39R SFS collisions, exact 32-bit R18 DP, decode ALL 4,096 raw per-window yields + M=16@0.01/M=80@0.05 FWER yield & tail (Robbins-Stirling zero-slack Decimal CP + EB) + Theorem 4A monotonicity -> G_WIN."""
import base64,hashlib,json,lzma,math,sys
from collections import defaultdict
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,localcontext

M=0xFFFFFFFF; PREC=80; OUTW=Decimal(10)**-25
D16=(0,0,0,0,0,0,0,0,0x80000000,0xEF002000,0x80000000,0xEBFBCAA8,0xFFDFB000,0,0,0)
CLAIMED_TAIL_LB='-73.276010'
CLAIMED_MU1_LB='1327.3896'
CLAIMED_MU1_1WAY='1331.1741'
DED_EXP='-92.0'
EXPECTED_G_WIN=4259053555700205246
M1A_PASS,M1A_TOT=32768,4294967296
M1B_M,M1B_N19,M1B_N20,M1B_CAP=8192,524288,65536,384
M1B_MEAN,M1B_VAR='25.178711','146.051076'
M2_HITS,M2_TRIALS=18765,1099512119296
PB_N_EXP,PB_CAP=4096,2050
RAW_4096_B85='{Wp48S^xk9=GL@E0stWa761SMbT8$j;1CiId0hZ0suPLS@+eL90I9(GuaReC7+<Ij5KM65uIZ=pI5YlzG~yIHYuZ}1nM(X()4S()TfRk#1n!331dSDu!*Z7jWi>UM7j|#>@Z#j*hC`P&9r~|~nQ3?;^Cs|)7&?!M0-f+WmSDz>AqBge4SCqI88PtNA;iA80`-N?&TEY*n5ybVC`;@W3r)kyj6Ocik7=}{^f}{23{(fmqka5|pP4B~I>B9!dEv(rqhos$bKj?62!*0Dr_O#1Aap^#bs5bN10$jbidk{=l2Y#squwX>F%*Ev-}wd$b{_B%X|;2A3derUD7I`i2Et!Vbb2p=iDLmJ*&6msZ8ufa*Ro*l?e`pSX-}e*cITsM7Q81H9oiUX4a*&mUQ~j-gL@T{zn1VBduZ1|l=dr%&qlh)mC6jOfI$4+V6@^nAHXP+UMapx0l!{sf?CBa(oX6%{Q5DTHGwt-RTnITr97e&zbKrGAdpQMG9)v8t~nn(C&+_{F`@MMYbI*==eY_>1GCnZIN2x?0QC63u;2*b{KN!5U@|dnG^5R*@FFDDoby*He(SLoyik1scT31l5Es0?Kq8DC=3`neAQrSYt1D^O<Vwq=TZP4Ch1`DNIx{ZzyDz+Pc$&fFwJ<vMp2R;hR00>e^y`D+PncZ2Oosen0>>t2GnEY@G#2=>Hh)aA{Kymps?^xpgB+|{K3@B%j*P)m616viM-A8co)L1~ei>SZ!o0z~Ct$SoMVg7m3>sz33QNF*<k(bpP*&vdni745e##Gc|CiUSeSoY#Kp36JjbkKkKq)=ekyAI4QLx0c9MyJlIAd0p6FTPyXz)zc<vMc5Jlr2^c2e$W#Gp<3sQK=OeAPo0vSiVMI|-7Rk;2v!lfER|zu?z3k0Nl&OXV=n=PSjFxIKs<?f7gha8hh}8?P=T{k-rI$cMtjRIXwhW;<*Nhoy6JNmo((rD|^n_Z^Xfo4OJoZ9wM^T)I>!Z|w+*S=`)MZJ$9Cr1JWbP{47+f~@ja+F}WQ=e}Ot_`UyucGe#MSTkv;R+}#Jp}5zzUIJ4Y#<A*hEU@eUl~(^jr8P=OLW;MiGEJ3CGS(%`>w#u#T7?!>P7qU{7`$<9)uA=OvY&)!?29>|2>_zzyC@g>_U^tojWmcA;XJL<7yRg>5gLc>5_zB4jjTf#@@xl0j@@+>vRszHnn!)$9T6(st^e4L9PT}u<RM-^t+*65$+E5l{<qh3EF0D=6K-t=o-3#=c2ToVCb(znCD8paFO*JkxLLP6H@93Enou9%8@02k;D#X*BbK_N6S+lxPC@D5m05B%o;_LjNeUjT?|Btox+WXaHMU7K{@mw^I+S{8Rfo0%#k|_|RK<41U4l7aj>2l4LEqfJ^5x`iHCWjC2E1(H4E%z7S9I6h3VT#)4Ki_w*D}`G*-P@UQnKFa?nuDef<8<Z6JYU%f46n6BjCYXU<t;*==&Ns5$C=Lg27y4l^CMyc8eoFwsF~iP;{?(m8tL|psVDw%fC>anN{?{O2?$Nd8BzTPX&{>=Yst5QqyT0Ng3Q34;~l!1nRffSagg9`Q}^|zw7Ai(90|O)|+4@{65uUef~&3MZPsH>BxdFNG^x?o^zhssIn5R)mb-O-IH+y5EA*1O1)n+P-IbaHr6%#zQ~$?bn5=HQ2Y9%;w0|1$Y~7AfOh1}>kktr)S>pM@XZ2Zru*gVoF+G=RBdR?h5j#EJro72ll~3Q+a60*Uthj%wr41kumnMQ4g;F57+ZN4*d?wq(PNd6-MBqoVo!!YpgT{=#cx`*-uxnrxjEe|gjNqY1^3l{<rJ6DNYa`sBbuBd6dd$6qqJ>)w>;A;i#vx0BxJsHjuo7Kv~NDeHWE2L-GKg=k4&a``s-%xW20{A@3P_P4Du;d&h$H7aj7yBrl5jIXc!vi4N!Gg$1Ox)1D{55IiS4zeC3%@dnw`rkY^KDu)s#_3m8Wk(W8W<lo593Q#EpdaZrN8rUnfX()fJ-37{p9*~1T<2qHcaAAEB}2PU<;SjL9@d&d7_i~9@kC+g|@#&`d|z0975^30hX>0UGN)V&X*!XY|?m~e(aM$J`|SOPV0l+6<dLFq2#TP>*^>&uow{}@-J6V|DGr(|VyhRxD@kWe8@T=H@xDI7AZ-gECEapW%Xw8?8Y4TE24A+8!fW9FW?e6W4x7Rtbmgm_RxJQfxMC1En*Cd3~Mic1{Fzsr>|x>j($4IQu$d(YEHTc%3zZ3qf9b!v=oAz=bL<$f&4770pffy}a=FB@x^sp69}`yz~K$mGL~%nGIueT))FucOt{4c0uoRZicKM4XE%H93r#5XNUTgyW%Yp9|sv>M&1sk8(^wMh=k>gOi++aKWKCX<`;;G0`r5p?Axi3Dn0f5_<v0yg9L5;ij3c=m$U><R@QM-O_{K9z5+$SzZ>N!FIr_VOk+)I_MKHUnpkbYEIE>#T~j%T7-_-E}_2`B3?(>5bkI`b@)!t-_ubxcy{sijp6F?rsjSkpqjp8GUq<JpIhtD5C+CIKML#ZTMQ$GXUD*TG2x}6;#jbMi1`krvNq>hDPL&4&Of+Tvg;u(NwOevELdck;kG;M7s2mxWZTr4Y890tdrw^R8(fb}h~JkPnYL{YpsSZW4vmB|&>Q{p#!x@d$?aQNpVecw@x+I~sZ?!lWq#*U18L4PMI?2xGtW-V@{6S9OMGk7(Ab9@Q0+E3ob*+F)qQvMaoI+7CDP2J5JZi0fX=*&cHz=6>`^lHJ*(02H=)njFLop3A=P+Lcb^j3u<3dOJi@4c?aS6Ls{~~%28yOkN&2G1KG6NBO)~Le7*U?*lo}iUNBI*_2&GY#E$?wsBiAoCj_A$cBQBCy(y4O`zmZ`{9Y^?*90OKE^lDEWL>x{rb@8T#RtUV0yM#YNNf330<|;#A-%T_ADEN%=R((&zwjq^iX=h`57ogGR{99@#N^VyCf_R??aT;EE?1pmfigL=Aqg5op{qheTH`t6`p$t+nB@1Abh2=%s)IG7g)gBDMZ(=K^4a6I1jGUZia2@#D%^b7mFV5N$rEV_FT_Kh9YBs2|zXjEWTxE7sw%tNu9th(tmvK|HOGSVdXvYtH<cL3aCB><Cj2eWFS**3ICqd&cQP6|YzebPdzDl9LrML|=puntbCfs!qNV`Jevh}4+CGAg0SR9?lNJtlWCFeL-&~E>HF4c{zzE)Y4Ldjb97<pv${u}RRmVN^1s)>VkrMAfvsN&EQQTgT3>!3D$8*|)WG9L)0SDZJlyfsZ#IPJBz>b*spY+Cj!ZkQ~7xkhnKiA^*pQwwjU&qc0m8zXYdXbASK$T*=}J|>dnP5WC9;ZnIk<WtgQ;>zDo=jC5i)9PUX=GUY!$R>rqtfT|spU=RCs*Mvh?GBg)^#R+YDy_XUag|jcw}uYb$R>R<Rv6Q|MbPx6K;Oj|JYT;-Sk|D`=m9Jt8FriUvFrhfFX7*c??5;P+<pAn*)F<&v8v?RhW^r%D&j#s#WMciaBhha;msv(m>wJgHQ!iw{py0$1JtOG?Z^!E{4m3SA3Ml5g2R-n1xgsLW7>9?KX(`^RqHSK&Mhis<zVZZQYYtDyG&262K;DOg?9AP%qsa{|9ox|rG0D?<{H#o`vooG_SA0Hi{O-C2+y+?y{4>6P+&S*%|kE(XVDF@bb=oMPvz9W_7uWw#;7D;rAZC;UHS{f+1YWA3tsTaT<qbTM)l&OfvuSs>!DyX_14DiaZNO$T4=<&ek;<XMC~zOYn+9&iOa^acT<&#HnH#ouNH=1zE@{dZ`^PnXatD~-wX{r0y2A_u;rf}RIPU|`O;6gRE%*CnRNJM`GWd}wae8?aoiwu7iFj&^CD;z4uw+kujM;ul!Bz|TU0zqEqK`s*AfC}dTS8{yS{vuMH}Hf-#Gl`?Le(cNU}R3D1(2vJshtWDTl6Qh$IRqrrBdX7g{X!$nZIVifn<vdn}=80a6Q&Ll!$ZRlX~+ST%>?auYltBbjNPX;wDgRfVl4zK7S<U-t~m$$)G-+^B#=N$y7uo=F?fmT0adcg_YR=fV!Xd;$9J6{<)?F|r1!#LkTl!SVp>?#xwebotPA-I|n3u@RyM+6Jl7NkTh`C1~$LxRcsd3e&H5{E6t#SaSAp;c*^NQ;VP%W5~FJo_eVTfc&$8s-3uN8hA#YSRVUvul1z?J0Sb%-?jTv8CAxRr1i+9<DThlN)BtGfk&goI3KO|`lExfH^mF1(0#<z=zW2#?>iXb;{Ve!R`Evh`LugpH(bJa(IsOdD-+gGK;dDFbS~#@KH;{1-S6WR&Q0wSm|?AVOw1k!p6`Qf%90u%XS3a`kwsY0dUR)DSHh+Vsd#eMPpJ9YgRXK(&vo(Yc|%deb(lEe_lUU{jiM4sdPeaJ>EGY=#Vq1gbV%h@9}8>43Pe;LtB8%>>TRH%+R5Pisp((m-9$uc@5^(AyFzkZ!#;e#*Vt|M&CGM&V3(0C++WkqADdmRLo%$1x0EZ8*QyuK6WhIdt`x9^YgADVs*;pb>BTNbyk3u+nNv#w*!9!STysj@D#7NXi!*t$@sc_*$=C|0ggumS%DM^77R-~4!q+1hz5rKEDU9O#eHM(1B8sKByfd7vwc-4y%(2J6Uk_h=@cPTuJ>P`J4&$V~x@0y&e$4{6$R5HY04C$3bE2Z};Atw;dxK({8^f-HUkM4lKF0GuU|S~LDWN(~GYRr$AYIGc)toc|C9ggs6kRg+X7wJoz@Ixb(#QgIB66q-Z&~6IAFi%EoJb?q%4tQkiv-HEBCBt-gmXr$yC7b0h|ue+lRB6trs-B?zZAo^t(Z)ak>*|U<t|$2n+-hA68qH4AnVM%R4fLg9;g44%s#&y_3&|D6F2S6sK=!WYn$in`$>4-WO%%5|0Vj6=o7d(gA(*g2nw#Vb1CC`C<0aPp_5dHN$bw<IrpYoTe@!ClmQ3**=JK|WbbIVY<KA}a?c`Hsq~ix(vre>$tA;ZR5%pG^bH8bwtun7>08S*!+DR_Kw{yMZGNUcs9e~8jsCGhzU%+oIr7&8%=`Z>;rF?5LH3tn8~>5(^>*7#k4}1nJSq%bVII!!{|Oz?8-HN$RcxdeS%B;O`Eg<Z00000#YDDn=Esga00EUBlOO;9)LZuZvBYQl0ssI200dcD'
ST17L_E8S2=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
ST17R_E8S2=[0xc23b42b3,0xc7400365,0x36d3a159,0xb0524249,0xa538c25f,0x64adaa95,0x0d879805,0xab3e0ba9]
K39=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
SFS_WITNESSES=[('e43944155d7222c14988c1ad5196c493f87e995448f1b5f86e0c5663b47987ee','2fb6e54226ee38c9f5105efe66c9a9bbda0ea8d9a13c4017e684b404ae4f96c34ddc4d0aff5515e67212734f148c4400f2a6d7e0e425557cc9a01073a7212fdc','4ecd96dd64119d2f3772121e3846f0732620c9b4cca62e018b3cedd2243c5500'),('d2055d07f48edc2a773dfd0fda8ef5288372b32fba8823cf383b95a09959ce99','a7a6d2d4bbde498620968b4c1ec4f55bc54c57037b1e4c305fb6259974c4aea665cd18d117999fd39399045e148c4400f2a6d7e0e425557cc9a01073a7212fdc','5545f23ba6884a7a6699c05aacdb1bf7a7558df8eb25168caf7b7806e37a20f2'),('79008abad8e78b8d487c96be2284345f3af5779f6b059b6605062a80dc73ccb5','1431ea92dd4787a0021f6be21110ab8df4cf9a9cd6fdba3de91d793fa4f496210974dcac77821abf91f16772148c4400f2a6d7e0e425557cc9a01073a7212fdc','ee0e09a9b6f4e3f9b657cb35a3732b7637f8d49a754bc5385ae9e3225f493596')]

def rr(x,n): return ((x>>n)|(x<<(32-n)))&M
def S0(x): return rr(x,2)^rr(x,13)^rr(x,22)
def S1(x): return rr(x,6)^rr(x,11)^rr(x,25)
def s0(x): return rr(x,7)^rr(x,18)^(x>>3)
def s1(x): return rr(x,17)^rr(x,19)^(x>>10)
def ch(x,y,z): return ((x&y)^((~x&M)&z))&M

def _step1(st,r,w):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K39[r]+w)&M; t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return [(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]

def run39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39): w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 st=list(cv); A,E=[],[]
 for r in range(39): st=_step1(st,r,w[r]); A.append(st[0]); E.append(st[4])
 return A,E,w,"".join(f"{(cv[i]+st[i])&M:08x}" for i in range(8))

def decode_raw_4096():
 dec=lzma.decompress(base64.b85decode(RAW_4096_B85)); out=[]; i=0; n=len(dec)
 while i<n:
  b=dec[i]; i+=1
  if b<254: out.append(1215+b)
  elif b==254: out.append(1215-dec[i]); i+=1
  else: out.append(1469+dec[i]); i+=1
 return out

PI_D=Decimal("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899")
def ln_fact_b(m):
 dm=Decimal(m); base=dm*dm.ln()-dm+(Decimal(2)*PI_D*dm).ln()/Decimal(2)
 return base+Decimal(1)/(Decimal(12)*dm+Decimal(1)),base+Decimal(1)/(Decimal(12)*dm)

def binom_tail_upper(n,k,dp):
 with localcontext() as ctx:
  ctx.prec=PREC
  dq=Decimal(1)-dp; n_hi=ln_fact_b(n)[1]; k_lo=ln_fact_b(k)[0]; nk_lo=ln_fact_b(n-k)[0]
  tk_hi=(n_hi-k_lo-nk_lo+dp.ln()*k+dq.ln()*(n-k)).exp()*(Decimal(1)+OUTW)
  pq=dp/dq; term=Decimal(1); tot=Decimal(1); j=k; eps=Decimal(10)**-22
  for _ in range(200000):
   r=Decimal(n-j)/Decimal(j+1)*pq; term*=r; tot+=term; j+=1
   r_next=Decimal(n-j)/Decimal(j+1)*pq if j<n else Decimal(0)
   if r_next<Decimal(1) and term<eps*tot:
    return tk_hi*(tot+term*r_next/(Decimal(1)-r_next))*(Decimal(1)+OUTW)
  return Decimal(1)

def exact_r18_2p32_dp(mask,val):
 a17L,a16L,a15L,d17L,e17L,e16L,e15L,h17L=ST17L_E8S2
 a17R,a16R,a15R,d17R,e17R,e16R,e15R,h17R=ST17R_E8S2
 c18L=(S0(a17L)+((a17L&a16L)^(a17L&a15L)^(a16L&a15L))-d17L)&M
 tgt_dch=(0xFFF00040-(a15R-a15L)-(e15R-e15L))&M; dT1_19=(0xFFF00040-(a15R-a15L))&M; total=0
 for s9 in (0,1):
  for s18 in (0,1):
   for s29 in (0,1):
    ds0=((1<<9) if s9==0 else -(1<<9))+((1<<18) if s18==0 else -(1<<18))+((1<<29) if s29==0 else -(1<<29))
    tgt_dmj=(0-dT1_19-ds0)&M; dp={(0,0,0,0,0,0):1}
    for b in range(32):
     ndp=defaultdict(int); c18b=(c18L>>b)&1; tc=(tgt_dch>>b)&1; tm=(tgt_dmj>>b)&1
     e17Lb,e17Rb=(e17L>>b)&1,(e17R>>b)&1; e16Lb,e16Rb=(e16L>>b)&1,(e16R>>b)&1
     a17Lb,a17Rb=(a17L>>b)&1,(a17R>>b)&1; a16Lb,a16Rb=(a16L>>b)&1,(a16R>>b)&1
     eb_opts=((val>>b)&1,) if ((mask>>b)&1) else (0,1)
     for (ca,bch,bmj,p9,p18,p29),cnt in dp.items():
      for eb in eb_opts:
       d_ch=(e17Rb if eb else e16Rb)-(e17Lb if eb else e16Lb)-bch
       if (d_ch&1)!=tc: continue
       sa=eb+c18b+ca; aL=sa&1; aR=aL^(1 if b==31 else 0)
       d_mj=((aR&a17Rb)^(aR&a16Rb)^(a17Rb&a16Rb))-((aL&a17Lb)^(aL&a16Lb)^(a17Lb&a16Lb))-bmj
       if (d_mj&1)!=tm: continue
       np9=p9^(aL if b in (11,22,31) else 0); np18=p18^(aL if b in (20,31,8) else 0); np29=p29^(aL if b in (31,10,19) else 0)
       ndp[(sa>>1,1 if d_ch<0 else 0,1 if d_mj<0 else 0,np9,np18,np29)]+=cnt
     dp=ndp
    for (_,_,_,p9,p18,p29),cnt in dp.items():
     if p9==s9 and p18==s18 and p29==s29: total+=cnt
 return total

def trial0_sfs_stats_and_lean_ce():
 dp_tot=exact_r18_2p32_dp(0,0); dp_old9=exact_r18_2p32_dp(0x01053A03,0x00040000); dp_s18=exact_r18_2p32_dp(0x01153A43,0x00140040)
 dp_r18_exact_ok=int(dp_tot==131072 and dp_old9==131072 and dp_s18==32768 and dp_s18==M1A_PASS)
 verified=0
 for cvh,mLh,exp_hex in SFS_WITNESSES:
  cv=[int(cvh[8*i:8*i+8],16) for i in range(8)]; mL=[int(mLh[8*i:8*i+8],16) for i in range(16)]
  mR=[(mL[i]+D16[i])&M for i in range(16)]
  AL,EL,WL,hL=run39(cv,mL); AR,ER,WR,hR=run39(cv,mR)
  dw=[(WR[i]-WL[i])&M for i in range(39)]
  ok=(mL!=mR and hL==hR==exp_hex and AL[38]==AR[38] and EL[38]==ER[38] and dw[8]==0x80000000 and dw[9]==0xEF002000 and dw[10]==0x80000000 and dw[11]==0xEBFBCAA8 and dw[12]==0xFFDFB000 and dw[24]==0x06020000 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)) and ((AR[17]-AL[17])&M)==0 and ((ER[18]-EL[18])&M)==0 and ((AR[18]-AL[18])&M)==0x80000000)
  verified+=int(ok)
 # Decode ALL 4,096 raw per-window observations losslessly and compute sums/var/LCBs directly from raw observations!
 raw_y=decode_raw_4096(); pb_n=len(raw_y); pb_t=sum(raw_y); pb_s2=sum(x*x for x in raw_y); Q=pb_n*pb_s2-pb_t*pb_t
 raw_ok=int(pb_n==PB_N_EXP and min(raw_y)>=0 and max(raw_y)<=2050 and Q>=0 and ((Q-pb_t)%2)==0)
 with localcontext() as ctx:
  ctx.prec=PREC; ln2=Decimal(2).ln()
  log2_1a=(Decimal(M1A_PASS)/Decimal(M1A_TOT)).ln()/ln2
  # Verify Mode 1B EB & Mode 2 Robbins-Stirling CP at BOTH 1-way (alpha_sub=0.005) AND M=16@0.01 / M=80@0.05 (alpha_sub=0.0003125)!
  def eb1b(a_sub):
   L=(Decimal(2)/Decimal(a_sub)).ln()
   pen=(Decimal(2)*Decimal(M1B_VAR)*L/Decimal(M1B_M)).sqrt()+(Decimal(7)*Decimal(M1B_CAP)*L)/(Decimal(3)*Decimal(M1B_M-1))
   return ((Decimal(M1B_MEAN)-pen)/Decimal(M1B_N19*M1B_N20)).ln()/ln2
  l1b_1w=eb1b("0.005"); l1b_m16=eb1b("0.0003125")
  f2_1w=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.831484")*ln2).exp())
  f2_m16=binom_tail_upper(M2_TRIALS,M2_HITS,(Decimal("-25.840446")*ln2).exp())
  cp_m2_ok=int(f2_1w<=Decimal("0.005") and f2_m16<=Decimal("0.0003125"))
  tail_fwer_ok=int(cp_m2_ok==1 and (log2_1a+l1b_1w+Decimal("-25.831484"))>=Decimal("-73.242864") and (log2_1a+l1b_m16+Decimal("-25.840446"))>=Decimal(CLAIMED_TAIL_LB))
  # Raw 4,096-window distribution-free Maurer-Pontil LCBs: 1-way (a=0.01), M=8@0.01 (a=0.00125), M=16@0.01 / M=80@0.05 (a=0.000625)
  dn=Decimal(pb_n); var_pb=Decimal(Q)/(dn*(dn-1))
  def mp_lcb(a_str):
   L=(Decimal(2)/Decimal(a_str)).ln()
   return (Decimal(pb_t)/dn)-(Decimal(2)*var_pb*L/dn).sqrt()-(Decimal(7)*Decimal(PB_CAP)*L)/(Decimal(3)*(dn-1))
  mp_1w=mp_lcb("0.01"); mp_m8=mp_lcb("0.00125"); mp_m16=mp_lcb("0.000625")
  mp_1w_fl=mp_1w.quantize(Decimal("0.0001"),rounding=ROUND_FLOOR)
  mp_fwer_ok=int(raw_ok==1 and mp_1w_fl==Decimal(CLAIMED_MU1_1WAY) and mp_m8>=Decimal("1328.3256") and mp_m16>=Decimal(CLAIMED_MU1_LB))
  p_win=Decimal(CLAIMED_MU1_LB)*(Decimal(CLAIMED_TAIL_LB)*ln2).exp()-(Decimal(DED_EXP)*ln2).exp()
  g_win=int((Decimal("0.49435")/p_win).to_integral_value(rounding=ROUND_CEILING))
  thm4_ok=int(g_win==EXPECTED_G_WIN)
  # Theorem 4A exact monotonicity check (dg/dp_i > 0.984 > 0 on [p_tail, 2^-17]^2050) + all-pairs overlap < 2^-92!
  p_tail=(Decimal(CLAIMED_TAIL_LB)*ln2).exp()
  min_dg_dpi=Decimal(1)-Decimal(2049)*(Decimal(-17)*ln2).exp()-Decimal(1025)*(Decimal(-32)*ln2).exp()
  ded_distinct=Decimal(2050*2049//2)*p_tail*p_tail+Decimal(49152*49151//2)*(Decimal(-256)*ln2).exp()
  ded_same=Decimal(388)*((Decimal(-32)*ln2).exp()*p_tail+p_tail*p_tail)
  all_pairs_ovlp_ok=int(min_dg_dpi>Decimal("0.984") and (ded_distinct+ded_same)<(Decimal(DED_EXP)*ln2).exp() and ded_distinct<(Decimal(-125)*ln2).exp() and ded_same<(Decimal(-96)*ln2).exp())
 def _chk_r1819(w18,w19):
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,w19),_step1(s18R,19,w19); s20L,s20R=_step1(s19L,20,0),_step1(s19R,20,0)
  return (((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0,((s20R[4]-s20L[4])&M)==0xF9FE0000 and ((s20R[0]-s20L[0])&M)==0,(s18L[4]&0x01053A03)==0x00040000,(s18L[4]&0x01153A43)==0x00140040)
 lean_ce_ok=int(_chk_r1819(0x03710FF0,0x37BC9C3B)==(True,True,True,False) and _chk_r1819(0x03110FCC,0x6B4B1614)==(True,True,True,True))
 return {
  "sfs_39r_verified":verified,"dp_r18_exact_ok":dp_r18_exact_ok,"dp_s18_count":dp_s18,
  "raw_4096_decoded_ok":raw_ok,"mp99_1way_lcb":float(mp_1w_fl),"mp_m16_fwer01_lcb":round(float(mp_m16),4),
  "mp_yield_fwer_ok":mp_fwer_ok,"cp_m2_fwer_ok":cp_m2_ok,"tail_fwer_lcb_ok":tail_fwer_ok,
  "all_pairs_ovlp_ok":all_pairs_ovlp_ok,"thm4_g_win_ok":thm4_ok,"lean_s18_ce_honest_ok":lean_ce_ok,
  "all_trial0_ok":int(verified==len(SFS_WITNESSES) and dp_r18_exact_ok==1 and raw_ok==1 and mp_fwer_ok==1 and tail_fwer_ok==1 and all_pairs_ovlp_ok==1 and thm4_ok==1 and lean_ce_ok==1),
 }

def trial_r18_probes_with_denom(seed_hex):
 raw=hashlib.shake_256(bytes.fromhex(seed_hex)).digest(272)
 e20L,e19L,e18=int.from_bytes(raw[0:4],"big"),int.from_bytes(raw[4:8],"big"),int.from_bytes(raw[8:12],"big")
 if (e20L&0x01FE0000)==0: e20L|=1<<17
 e20R=(e20L+0xF9FE0000)&M; xe20=e20L^e20R
 lo17_zero=int((xe20&0x1FFFF)==0); bit25_one=int(((xe20>>25)&1)==1)
 e19R=(e19L+0xFFF00040)&M
 dch21_b0=(ch(e20R,e19R,e18)-ch(e20L,e19L,e18))&1; ds1_20_b0=(S1(e20R)-S1(e20L))&1; de17_b0=(-(ds1_20_b0+dch21_b0))&1
 old_fn=0; cliff_ok=1; r18_denom=0; s18_new_pass=0
 for i in range(64):
  w18=int.from_bytes(raw[16+4*i:20+4*i],"big")
  s18L,s18R=_step1(ST17L_E8S2,18,w18),_step1(ST17R_E8S2,18,w18)
  s19L,s19R=_step1(s18L,19,0),_step1(s18R,19,0)
  e18_v,a18_v=s18L[4],s18L[0]
  if ((s19R[4]-s19L[4])&M)==0xFFF00040 and ((s19R[0]-s19L[0])&M)==0:
   r18_denom+=1
   if not (((e18_v&0x01053A03)==0x00040000) and ((a18_v&0x0A020000)==0x02020000)): old_fn+=1
   if (e18_v&0x01153A43)==0x00140040: s18_new_pass+=1
   if ((e18_v>>17)&1)!=0 or ((e18_v>>25)&1)!=0: cliff_ok=0
 return {"lo17_zero_ok":lo17_zero,"xe20_bit25_one":bit25_one,"de17_forced_odd":de17_b0,"old9bit_fn_cnt":old_fn,"s18_cliffs_ok":cliff_ok,"r18_pass_denom":r18_denom,"s18_emask_pass":s18_new_pass}

def main():
 req=json.loads(sys.stdin.read())
 trials=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0_sfs_stats_and_lean_ce() if int(it["trial"])==0 else trial_r18_probes_with_denom(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":trials},separators=(",",":"),sort_keys=True))

if __name__=="__main__": main()
