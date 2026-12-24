"""H932 Hit7_EL8SWAP 16-stream: 112-site ledger -> B_win, 2048-SW MP-EB (M=16@0.01, B=620), exact Fraction P5a cross-check, ov, G_WIN, time_log2, 176B advice SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
from fractions import Fraction as Fr
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="#nKiCJgK+16}$I2wCA'k[fi}d38&4L*pw?ET!6+qTI2M_pgQD/R9.a!V{@.5QX>S[;p_h&4LwQXAKunX6_=0_D:6ZKY&Z5Qz'a,nYsRQSUI)pgTzEpFJP+/&^41n_d>~J3pdx;}X?hvr6K:BAZ92-RfB[A,yIYW|8u?&$5vQ#gtNz!YC6v}d)<^4Qu?M~WFC=k:6MD[pXT.B^4qc/Ue?$(Z{~$gTT</bq>O$kgUdHrcq1t9B5}6_hy=bd,8x7[xaZRC+:>1!!@My}A31SG=Gx^E:pG|Y8,&^3Uj'tYq#.wj:a`mg[E;,y;bh)X^VUGqB^^'nbqM~18:(C[Q>~I{_RfElu;$$ox<_Hv'x,;G!)i+&8^Y=1jtU{{QIDg)mSe81S]R-6J[a}n[$U?4F81b(_s[fcX8skATJgVcRY}_3EXWB[Ik<?.fUBxm.3/'/m+FlA[UfrCA4HyA.oizSBB$ci>9O.@!v:B>4kLZ@~GW?ON>?B}7ncS@;Xp`x&hNpUJ<<T=y$B2`YaQ}90$U?R2NyRD.%(S#g;ON/Rq)djxH:uNF/Tw(%7)z|L?[B%$8vLA5Wcl1NWzWh-UsC>Mkw5ZQhBTF8*Uj$S|-xGiCD<-X+3oPuZ$>9HW@[N|zuW;%_0<=3rfe/&<KcqkDoHE}=+ySi(2tN@!9O#zaQBP<:q)oMTI0;Q!t}Br;?+Vw|^|/.iO(^~3U3_joSzS){J.b#dRM3R9W6J&Z]X&s<3}{]L}DIu$#$w<a}9]6I3{[Q)[3(.Y;:c8|?&HN|B|^GAY}0RnE}GGH.gir,Z37rb0MyQ+|*?BlOj`Km{DW26='v={9@0bTn()7`kg~3N:oBd_=iP^CwuU,Oz52$Q}:Zjqo,Y?viYX}RaZY2/b'T6#OqmZHu*c,W|Iyg43a;Q0%FeUZS2R7Gq:7bC:GnQw;04&4;Z2)<kh]Edl^8?$pqk3`&_smPFp5(no$IWz$J+dE_z^@8l2uTBNY~NDsEOh*G3>ISX^NXD5d+e6b;ud1W5WDfQ'?b-ahPoj]An0YHJ'#m3Jkg;HrP%2r@'x_ZnMAyA^Mv`I+tq1D`1,_%JsfZOOqwVcrFGmA1;Q=yZ<Nt_qt'eD29H1p7ou1M_9(^U@[a@I?<k6DG'4N`i^WY+>S4lB51zrMy==}?3RvH;T[njQ&k-`IWiLXiS{]dsi=ne+L](XXn8'}IG*t@IUGfTYPC3r#|F|9<lWv@7XW,*4Q[]3PHZ>}+.:,RcOlY!+&]|h},ffAIH[0vb!RD2{OhK&wd8]J[.fedoBX@yhRw_jz:C4ISsIqF%*ZkJt!|lIL-_FVgB:%/:2}~OQ1qtNpc3tCfTYruV@,c;fYg2vsB?Tm;q%;4pEf2Lwt,(Be[+lljh_hVpo{SlHd<6~hV1&y1x#J}:iQvMc%{WYoh#/BJ&i).d0TMs#)|%,&$FA#yC_w*BK*/'5-e4dd'p5qN9zULWoSUt+/Eav2;}d)iD*)K`vR`1{4I[y3Rf=EKM=**'A`927r_PZpE:9VS&9j|f<3a/J+,3'Swh0s:FR/>Iz*A;0Ao2~f9u?%<~^`SgJU)ttSNC+YIM~,9l4%8btYMOvpkd1z:JZPOv%8K:<qA:xvhEALOz[a1/f#Pt(wWlU2x)m|}3=Wd=$'g]$Riqh;Bb,iPZx7)2~([FLil0cw{I7U6)[4U=T<w{4}%w!XSD*I6B_6PNExk{M4JuIH`VHLO!:oqqe5Q$uW^sFVd[aj>,vgwPiwt@?W%~|tr<vn$:G8*~o?S/8HEx@s$fgUj@L'%t(!S@cpqZ*ICqW~60R=B|+!i=+SEnO|7rN8%A1_woQcOk~@.`&6LIiel#|=(bP/,O2TycEI;Q-$(XMmDClY!lsvJ_G4{&JQcmW_M<6PZ[DkuzQ;jKttX`yH!:UFXg?$k,qD.vNdBBj}KIV4:OQh4E]~/=YRusLf/hh&Saq-=l&`9{!-Uc}M[+_$<)OV#~?3;a4AewN';pslJgOMo^9'ec'phePr[JGGXZcq<WEMn}>JbS9b#[;L&%Y9z(8Ee&qZcu[ZamiAu7V@TCOQ::{prO$*xv0%w3cVw{9Vhz<7a0G8XOpXCoY-XiO#RtOaB.gH!P#gJTZ]e)IEVwuUBJREt!G3_4p*C,96H&3xR_hNw6Iah1<-Q}.BF<cQk(Y&>um<jRNPdy(yJjPt7V)HHeS4}1IcZ4~<EH,=!-zJN-*#v%i1.LtgT~E}cVSR[HmS'QfLHphd/fZ8!L29rA:A8/b*Rs#+U)dNH}Cwz/ZVJr~wT&E,q7|ilmp$2X;q#V;r{,yV=q[Yk_dZJ|j)TKA3pv/F{&{&U2rnk5LM5@YY/[Wp;z}9Lii88pjzCH-9:Db*J#Ce=+s-U^6QK0CY[n6n^npQZAVc@Kf1,kyHD/N{)D3Odg(:n?]I!tJpn{i!fq9<<@R)V52M[vvp(-X2ei)`TtE-Ix46u'5)o<:w@_.]6=KPzy'~OlU~`'k_xB|CJct*lxC=E^ny`<>.+b1mDcWF[@Yks*]17/`g!`XrI{[CWA!#O$DX#VXUEk}bz_R(n-jMXZPTk,q!>Q=MC.jic{KK.*=pIT&B.>z%PLTwaQQeLQnV@pvPd`s8+TSIwW,r98_t8>5mzJ~:[!?m=qegX7;&}4Pk05eox7s&Uwzk7z0ZQkjVi)71={Fe%,tKmr0Jy)Zq=WN?Y4$N?;MQU^?tmWp%C!r#--61]Kp`aK&ttj/op^iA8m&3o]1muiVk(bufy[!T`&R'={E%J*Ng}]&.mJTqfS)FyqOl$6|$>#37K(M'?Vi)~JhSL0<mmUH2rL3lY7u7QZ34g3#d6VWmBI#Zm6]ty~4nOxuU@i!4T1zDAK|tS0ZMn8'3&vDMG.;Wjb.*#|5Y7#Y*daM`Pgg<DV1,B9'kJL:<,U+M+mVbSW&G,Mb;$YO'M/]HRkvem7`?)!Clc4n}cXxB|>RR@?7[<1=:wF#Q8fRldDztR+:+UHm@!x'u>j14H1=o*0XqNPVVGwx*e]8KI/hot=J<Js*k>`am)Ymq<O~+d4ib)19-c$YM;,,Uw,(vN}?4Znl8Hp|WP*OZ0Vs!'lbUkEi1F_.c-Enpg?Z%8T/$YDPh&B(Y(q@1'Y>/W'v-d(C9z3jseph~1P).N?XfvQ8KzgzeAKdUuRT0nM!JXZ:`FG:wa^7W#/&ym);%v!o)=K7}a@U;*(~8Yisauo:nY9z^r&y7e#zwcv]}|t+xn&0F7Mp/{]4n}HZNjbcY`)IG}xJ~K7r14A`AZ5iUs[,`W/6:}5G%j:uL8tG55K5/NH^^;Yj$Dae7peAI7zQ^<x=tu/O@]%/]gj,]W,s?4S)Bw4BH1@EB%OCg}[[J%t`?ch!cc]Cvcuy)t3-)owPCFLp0bH%{O|/wW7@p7F-[n0DX6WHY=~nv4,//h];=b.DJhJ|`rEosTvha^z+79XOS1hKUn=h.jzeOGb@@?Ln0pK_#;5c>_Yut'+d4v9]p{z)A$B`K#e/*Jr?)@zIHw]62TU]+IOOX%C1|t!)HUiJdV2+#h/pwiv=IUMkE&89#KucB>rFGkNq?*e)J,BtAD<?9g~Lcr8Q,3:~k2w10~/Bmhh/3}!ZE2o}_~2LFwntke%eI`}h|'r'DNrfLP^1H6VDJS$ZTHy'n#We?8P;u$jL8p3^(3G>O)Ci`_]U6peYhrb][c`@!te{I%hG7VGgim|cKG%6XfBJTJ2'LUV0<W>z;mvw-:*&K?#O`((mK0t-^S$-p;~N@^f0q]w&Uc3cFc!vzkt_$8_5Bq~&$2K{DF0H:{[I|:]^vgchwgn*fH6`Oi(:'~~k9LwD~cMa~*/V/2s/wFWG5ftM9dE95V4u7%p{}pKe9&q.pO&H0lTKq/f(IJXAbWmDc'0}Lv].)C3Z3MuIH.Mnx2t(@r~S40ZV!L1xp?;,%<}M*lGz!uH<VxGww-g:XjksBxdfZFNdHPYVHo_Z}gL`{B>7D[<G[u~[5=LS0jI,52nUHb{cok5D[(bzaL|u0=q/-J<fF6Od'=i)%Fa'f}5!rd<?y,VmJyms,JriUo%1VM;hX*V-:rbQ2kG:`R,~qw4FFy]skOQlOEK'mYs<qv(puPBD?gf|y)N+=znh2~BnUFI:YBRCB'},DBDrdwr0fwsf7F5?~:8Rh*XF`)jQF;3<:~C<C*+m;}ZF0~a%PFeeUBP*ZZ5I%[pjBwo6}A/~;a/YMDN6e;M+jqKAU8BqBTY)HBaW}LrVs|$(%D9w==V`YeKARKm`XUo{8rZ@M4b^_s-~|pQGFgNe]:,c<k!.Z-zRhR0{h|lmN7Ur/Wjakk4frEnIQzc_@S&#W/6{`Ma~|wX4S>d<upe]oN-!%H#LtrrL]/Rq}FA.kP6+W2IU6$h0Kx(ZY;;e@~~vrI[y%:^66w`%8V==8i4ikWmM:D%WYWY#r)-2/,}_8u_Oclt.O'w(EchVK3@xfy/`Bdc#9tf+Y}TU-$-sZB?{'(8NtS_`MA~[iO'nx%Dkfe:dp!fxrC;8(Bx%SQ%MbGi-tt/^A,wN.,w4[*|XV.cLtF+~}Ug@vw>U&6+L(Q9*n&niE1ZBxJDXC_xo$$ERS}7(1@aE9=Hog?w=j,pe$TTzGG2jO.Vl}7`Ay:A=df*QAV/U]$_h;BsN7Vd%:|QS4qde>RxI8nelCnWxfmUj83aaK-DF>YCRc07/B|qC#hG]'+7qgzo,Ac1UK&[ukk=^.FdQdac`>CZj,/krRm%yroO.BC2<nTS}:my6UG[,~*>Z&ES;*VumN)yO@;T:5sPj1J~4V|=gI9(6HF*Jaf$BEM4Td;~$s_-#qi6m*J86Io%'Hmw7N5JInBYjn>`jm-0_EfM%|U[]t4lG'fJh/M1H;f{z{-QumjUuB2A61&>AR:x.E*UQ~$/X.jc?*1-3FO%9#{/>U<ot]Isf!H82OEM3v6Ad&2Zm1x#ZhV38ympN'j^bDOt#?ls|.`aqI%)P5EGPbUci;:zj{<K+zERZ9%R'+JJ3l{?Y<XM.r)3Pz@j!6_,F~x_=mc;{e7O'P_wZ.vcxd0+'*2rw[.Wb:#_r]qsB$7cV'X7w|A>&oL05@y'*>8{^1:VAJQ*9o[~j7Rr:3I|iTq)n$]E~z2YFuKjxmI^/LvC+UBQ?=r+`]W~zvag$e<t?DL_aJ$+@+bywHJPnEv]'(xq2x],/i4$7`uzJu7oE-]LnW/]+KNpf,X.1_BWvv^OY.^MlUH*;KDm4W)L]ba]X0':x52*+xkPGk|j{R/zP5XZs/kX=-CFKOXN]}z2!;en76fz@)+`h(w_9`In{qfkV3Sq~HtvCwnBqaQ4-jyMu!)XgqC(q|+jWNpDcF_mxw}^tE3j@HAx$41g+~M>DbM6O!jW3|M8oL$V:PL=!3ys8Df8+@6G^*/H0JpB7SXdfR&fKKjM0Kw'$[{gA2'kys6FH~6)iCp>?hov4EczYJ{v3My'264lD;^[J'}y89Umeff!K)JU@yd<y}jKqg(cFRN(]r!5;}I;Z@6nWI`%$QX)Bb{=p9`}FNLt#xyM+7opp2w(@HZ,:xS3V<#[;%i{]'qVx+F<VnIZO0;bWm&,9B2f)EI<}fmQoaNArOco2F.Dz:wG&]Y%S+>-E:t;`eZHbcH*AGCMKXa>Z7u*xdgPvqygu@{AWT$-OJ*gY3PD|?K4Ecdl/{TZn]dhGz83FM]):hT*:T!kU&o4O2f]FU;BFcXKvm3rS{CzU#oZwcV$rTPoqjL|H9KNF~)cXHs@;ie}:&)jTWCRP:HJ%@5Ox}<P{Y9B*8A3>/t+2SJb$QuA9C7-mnVQ</QU8lYF2L>/o3M{o;/?/q9SsQK>=pkJ?v:O2Gx.Mm-uB*RTMmt6<{U0g1@mq^p2~j_#FG$1|qMiF9P@CgWI!:#y?;I+:{=ui!My-]Bds:J>sL9K`rBZ4m!1mGSDm?ad.wfdB-f;xA]$ATkHi$b:[Upk1G'.J.vVD{/`90ei!Ak*1.d68pR^A4@%RdVF<+Mr(tjQfxh%Ce4y@t%|3&pW']s4Jm}($|W5rSeYyj*we%iu5Y/x]M9MNt9JX$,4}eNxOuA$xH'VxKnG`1N`P-<)otuiJFuLFS}D[Jk-Bk%;[`6E8]SM+8inC;M>Bh7]cuAmb%5&n?a~`zqZ/*{:j2m&h|}mM%5+1twQ1wd_X:+pG?5>y2BxM&,tK4eQG~,,bwioN#_A=(:_,IJA;,g=HZa>bZFeo5m#t^|@;!B#m`MRaD4N{YHL*[57<)hnR!sMUn_^0U'']C8A#!];*5^W+N?#%iCEw^hAEP$+ze>%yvA5vimgL8?v{b3NCpgWk#^'*@TGbnAaCcrj69g@3kIfJptj}Q)sM%ZBV0U,fYQnGzIl}!q:R>EEptoC&{10<8(Kg{-t+OgToB</e[$llAD)h9:?OFIl~HA4zY[1fE5=d-bhE#kUSo0`){uEx@^y3_fOg[ae1Z+L=,$#YEgZZ/]tN&A9Z-Rc7dJJ%|c+tBvo|{)/1i&5(tgD!&~."
RL,CL,ML,NSW,WM,WNB=5230,5054,5179,2048,120240,3
BWC,TGTC,BPR,GW,CT=228804666762,64,233489716147583165325687552,466675233915270614,"80.583462070623"
CS18,PRS,OVE=620,191890,"-82"
TAU="67.714634"
PS="4f337a2f93dc7d9c8796c3b6889ec8662634130e4aefd20f3a14a92edfe37ded"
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
