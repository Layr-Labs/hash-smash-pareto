import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;D11=0xEBFBCAA8;D12=0xFFDFB000;D24=0x06020000
D16=(0,0,0,0,0,0,0,0,0x80000000,0xEF002000,0x80000000,D11,D12,0,0,0)
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e]
A4,A5,A6,A7=0xD614219A,0x1FEA9E05,0xD736B916,0xF0B4F3E8
E8,E9,E10,E11=0xD2B083B0,0xB2D3F140,0x78C59F89,0xD1BDDB6A
W12,W13,W14,W15=0xF2A6D7E0,0xE425557C,0xC9A01073,0xA7212FDC
SL=[0xc23b42b3,0xcd420365,0x16dfa319,0x305a4209,0xa43dfa5c,0x64ada895,0x2d879805,0xab3e0ba8]
SR=[0xc23b42b3,0xc7400365,0x36d3a159,0xb0524249,0xa538c25f,0x64adaa95,0x0d879805,0xab3e0ba9]
DS=[(0x40017cbf,0x3ffe7cbf),(0x40027cbf,0x3ffd7cbf),(0x40017bbf,0x3ffe7bbf),(0x40027bbf,0x3ffd7bbf)]
DB='089`Ppmn=AI`YXQ4fqJcB4HO*^mV}6D;2D5#DoR(sM0+&c}#zbAv;S@)5j0HFNNT!A!gPREP#frD-iAejoRAPCA=RPKix&|$yf<9k9EQAq0D?~7peg`%z95uN7t>|S3jHH_=NrU#0wLaq#>t~O{KxZ$r<o#J;d&6S1fa={mVg}{x=&WEZt*ea!76|m0bGt0ffbsjBPb~CkP-~<tA_~cu$>C#!Y1~-hpP<MeTO0RbToDaCz5p-e1@Md}Wq8+B-BtB;zxkEM@&cN9u~hT_y=g=n}ZHaBaKx11^67HKk+CA`ZnwA)Bo(7M>LN<$CX@7Va+J7WD@BVHMsNF?~0CKc4J0oC8FEMg?zdY{~;}##im2eZ)D3HCQMmoZxO<?;#XW8T;IK;9u0Iy!R%RPAnG6g#o?WM`K&OvP~T+2_$Shyqj2>>;MXWNU<c847N<*^=>Z$SMn+d`n!GqylbE&ZYiJIh&aq`-L_Ss?7Eo+#d_`W#L0qqHjc<T$lic!qn^0~pw{0?$hx%rQ|sMW?)5giihvAYH*dh)esoPHYrIy2t7n2pTJo=A5$%HF5!1iE%`uGeSZR0kRSN+#_;|yk`Kw)DEM9$TMb68CRKNDoT^jcHF%h4j%=39C%Z>}$WhArE2)%v5K9iKtwl^;x6x!kaCMq4Lm;%-n!;ILy=L4+!;{n~T4m*9xO%kiMsU!dJlw@@z1IV1#Y7g#!<|GambX;EcuBkoeU0CW9+md+e_m*xn!JgCj$FAIsr+bY-<wsWkR)9=N@ai8AU30ErWEsQ6x%=1z4gh{15AQ7L98SM>N2d;7wW|l{zfSp>J;~+LV`?Lj$&^H03v*Y8Ch<Z_L6#0>%Bx=&SGJMfU-BQ|?=_O$?@HblR%5l_-H(L6hd^^wVz#n(!Op@<)nTgN9zT*e%j5Dn@`VymmFYY!FhbaR+_LXk)7hx8JSn#7pd)n;TY<F#hwYXiy3zI_77@7!YYnU#d(+!<bcI^HS?F@0Aqh1qn0g8^A!={q!BN=2!aR3{P_QHTp&iDP4QMx&wUE>iye9RV94nRxp|?)*hqQaS_#55@$1lW9sZ?M0#92#-+%)H3Zq|Zzqs;Qa+IUYqyPcHSW~zZh_m9|XjQeRG`2>8n8LwJcy@Ahwjf^0vT9R@zBv4N77Hx_Za;;dXmj}y8ywrZ;p=4is@Ha0V+u+d)@o>wwArA&l3^qg$uNcm-cSIw^RGCT^E{$VXU)7twft&Jla{8OeG{<||E<yN>)jr$^vCm*A*xpe`i2VmwEpaOO+riBsn?gD351C0(2&wzQK%f>`&^NL61}12vql<vV@lm*gUVge+_lwq4;Bd{nP$$Do8*Ng#e*!XDg5#9yu3(77kNN`_ed{Y|T;2VdSkf0pFwo{|Z|!K7X1`I@p7v#PP6Ai9CfzR5BNHHctS4$3^xR5b&j)G`5bruXZz(B0kUx&%nM8w`l}+M#E;KCGuhlXJ^-vQ1+GAq+mOeZ^>-m`zW_n3L#vu--ENPfIM6O=-HnN_4mM(*t%G@R>jM2|WBS-<9b`glzA{+K#u0Hdom1e_Rab$BD>yBV!UEvsaFFq+`0<PvEL>$tH0+-5HFZQy^Ba!JI4*Lqm-tnDRNM2+4#|>oY;TJn7hEu<%JMaW0qp!G@g`lVu!!33SM)otl#htK^fpTkWLQ@SEve?Q^J|;$Mw`xb(>n@7vF(cx>p=$5IsJ;Vad+Ht7UJNXdg}<ya1tmEsnQmN!j6Dr6`D0!T=P@t<uJXJ<fFy&t!ruyLN1_4w2s&;SEf_YO9DjJv)jzuNCUv~@G-4aA(JqfS#qOr3DVa;Fs|cTcCJPTi7~;!jR9M%oy507wDENy<Psc4^BgQI~OA~SCr?|tI6*7SGNmg)<sh*`e1GA!)9^K|O1)+<MEGYVaD><Q+?0kI>2{&dDjEAkzffMYi94Z<BeKAf$`CMWMdMkD66D@7j&xWTK)$Pn;cS21X&&8!gE_^{OQ7{>ao9Z1KtQ0&59f-neV>5M%0K_HrH4^wa4FhVWft<nyYfA~C;$k~;g^n-C5Q5<2BKvmIW{KTyEFA6MN&$*w`&{#7f6b*u16fKquqlx_W3bOkgurU<fwG8+PCHe>m_O-uB8dDK=NX~M=Cv!DTo4F6U-6Nnv{;^o$8CYs<1vZGm`}OvLBL*|;X!l;lqa#_ZJ(%j#6RCtd@PY}Y+75e7uk@k;0iB^3Hht$H!wHi*4szi=t6=sPF0^H=T&&@EEwR7UXc)jyWFA;1CIe5C%K+B-FD2GqiW=O?mhBEMQvMcgHmG)C&>qrH^1->lQD1a<fw!Xg}B&wo@9Q1Lp*$D2Em*Kz=h+!mUB6Z2}xa^A2gLhBI#B|oOI#<XE<Ijx~%jgG<;(x#uWP4a9Nsf&F7t?NOY^H$Q<x`Y_-9Hv0sK07oO4<fhMXkn`IANezmBSHUIqNu~<Ra0X8COeQyJn>j2y*r84@}pYRUP>w&tieETRahICPU22DTf6w;+hX|n5}pj|6+`Xikvyg$kyx%O3}C50r5UEkgay^g)4+E!r?@+;CF!coK3u<tq+o6nM5xT)}D7DK*qx--o)IONYXhuJ(^!HAU+qb?m31c6WXiY?$guOMX)$COx6nXYUP{K1s+r1ov!uKW<vvd9qn-6UW1G6B??y|8z0-RpX~z;;3J^qxlgKM#*Mk8;#)VOn6dofrGk`TXgJaAZQKSX-U?KIZgi^e^AD@4z_WbS)oAlo=puUa;DEq?*%Z`$n}Xby$&bQbNG?&a;G`_bCu3mL_6~0i#WCJD5ryK^38kA5c$ATU~-qHsSvAm+GF1p|hU){)p*NANWZZ+4PF<?>Zlr&ChpbGm*+L-9@mc7}yo6k{&%C)`J+zjumQPVW7bQu9qRalEr|WooiV8dN%vukRYi~1ZCgnt`qmqt^!W=Le~lmMdD!EvP&wJ<Ee|+IznWMN^M_f7Iu*xl-P$!%X^$lBSWHmrby0e;Xf}5<$hII+IwT4g*TCLcx;J!Y+B)DxmXgAH%@9nfhg#3=W23GQ}fG~<~OXrH8t5CC+N)Y??#Z@6QEfvkGcG3P}Vpn&04WNp>!L}Z}Yd8Rdq^?QWs~mM4J6b1L~0D2474(dq|OB+}AnOve~W3$R@ynm}m7s^ZhNfgkjq4YZ%W4TA@csLFxaI<=~9ew3vcL-vM)CNLuDShfG(q;l%J|#(fMVdx*nMB=s<_ug{l79gHil(|?O#LLwn0=Uq55%HKmS;!kt3#s*hUPm7xw$3L+$h^$r5d6lLB*CHPG3^sAF%EsU<;d8}Q6+ISZ9eFzdA+u>TMqdK4UiWa;PN+1C+sFc@iER>V#D@0f4XspUpXVcFT;+zzRI!gdIfr`ANms;~v_BbF(&buqyD<xF5uc*kC+`v+=TM>Nz=U0ah&-NQCS&XCD$wRf<H;H~eX<}t^wPevkt9}|Kp50?SuISRQc}G0d9NSUsG6Sn1nKlE$BDAeo4}cuZcWTi1QW*Vj(&FY#t41!CIhO(tx+7D1~(*FNQ~|y0Ex%9<R=+m$cJ6oug28(yI&9-{?HUn6O*pa`+8|jv&k4TvdX!j{MzEAt`PrMD5RqzFsy%ibqbc3r5FWcB_keYq42Vo@&s0^Zb}UKo3_Toyo=PJZvG-thyrU5m!dMki3VR?o->pX`Quw3{=YoF*?PvWFcoum2eQSS3S8KMmQnx-m@|oLqVTs_wrw5b#7M}TRk)2r!op`j`8NM(0xtj'
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:((x&y)^((~x&M)&z))&M
mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
def r39(cv,m16):
 w=list(m16)+[0]*23
 for i in range(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;o={}
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  if r in(17,18,19,20,22,26,38):o[r]=(a,e,[a,b,c,d,e,f,g,h])
 return o,w,[(cv[i]+z)&M for i,z in enumerate((a,b,c,d,e,f,g,h))]
def r26_dp():
 rw=[s1(1<<j)for j in range(17)];rm=[sum(((rw[j]>>k)&1)<<j for j in range(17))for k in range(32)]
 tg=[0xbffe8341,0xc0018341,0xbffd8341,0xc0028341,0xbffe8441,0xc0018441,0xbffd8441,0xc0028441]
 ex=[75,75,43,43,34,34,34,34];cn=[0]*8;mb=[0]*8
 for hi in range(32768):
  xf=s1((((hi+0x301)&0x7FFF)^hi)<<17);sh=s1(hi<<17);fm=xf&0x7FFFFFFF;ix=(~xf)&0x7FFFFFFF
  for i,t in enumerate(tg):
   if (t^xf)&1:continue
   br=t^xf
   if ((br>>1)^br)&ix:continue
   rh=(sh^(br>>1))&fm;ba={};bad=0;mm=fm
   while mm:
    lb=mm&-mm;k=lb.bit_length()-1;mm^=lb;m,c=rm[k],(rh>>k)&1
    while m:
     hb=m.bit_length()-1
     if hb in ba:bm,bc=ba[hb];m^=bm;c^=bc
     else:ba[hb]=(m,c);break
    if m==0 and c:bad=1;break
   if bad:continue
   n=1<<(17-len(ba));cn[i]+=n;m3=rm[31];c3=(sh>>31)&1
   while m3:
    hb=m3.bit_length()-1
    if hb in ba:bm,bc=ba[hb];m3^=bm;c3^=bc
    else:mb[i]+=n>>1;break
   else:
    if c3:mb[i]+=n
 return int(all(cn[i]==ex[i]*131072 and mb[i]==ex[i]*65536 for i in range(8)))
def pc(x,y):
 n=len(x);mx=sum(x)/n;my=sum(y)/n;vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y)
 return 0.0 if vx==0 or vy==0 else sum((a-mx)*(b-my)for a,b in zip(x,y))/math.sqrt(vx*vy)
def rec(cv,a0,a1,a2,a3):
 e0=(a0+cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;e1=(a1+cv[2]-S0(a0)-mj(a0,cv[0],cv[1]))&M
 e2=(a2+cv[1]-S0(a1)-mj(a1,a0,cv[0]))&M;e3=(a3+cv[0]-S0(a2)-mj(a2,a1,a0))&M
 e4=(A4+a0-S0(a3)-mj(a3,a2,a1))&M;e5=(A5+a1-S0(A4)-mj(A4,a3,a2))&M
 e6=(A6+a2-S0(A5)-mj(A5,A4,a3))&M;e7=(A7+a3-S0(A6)-mj(A6,A5,A4))&M
 av=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7];ev=[cv[7],cv[6],cv[5],cv[4],e0,e1,e2,e3,e4,e5,e6,e7,E8,E9,E10,E11]
 return r39(cv,[(ev[r+4]-av[r]-ev[r]-S1(ev[r+3])-ch(ev[r+3],ev[r+2],ev[r+1])-K[r])&M for r in range(12)]+[W12,W13,W14,W15])[0]
def t0():
 raw=lzma.decompress(base64.b85decode(DB),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]);s4=0
 for j in range(4):
  u=struct.unpack_from(">28I",raw,112*j);cv=list(u[:8]);mL=list(u[8:20])+[W12,W13,W14,W15];eh=list(u[20:28]);mR=[(mL[i]+D16[i])&M for i in range(16)]
  oL,wL,hL=r39(cv,mL);oR,wR,hR=r39(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
  s4+=int(mL!=mR and (s0(wR[11])-s0(wL[11]))&M in DS[j] and hL==hR==eh and oL[17][2]==SL and oR[17][2]==SR and (oL[18][1]&0x01153A43)==0x00140040 and all(dw[i]==0 for i in range(18,24)) and dw[24]==D24 and dw[25]==0 and dw[26]==0x80000000 and all(dw[i]==0 for i in range(27,39)))
 r26=r26_dp();w27=int((s0((W12+D12)&M)-s0(W12)+D11)&M==0 and (s1(0x80000000)-s1(0)+D12)&M==0)
 os=[(((1 if a==0 else -1)<<14)+((1 if b==0 else -1)<<12)+((1 if c==0 else -1)<<21))&M for a in(0,1)for b in(0,1)for c in(0,1)]
 h28=int(len(set(os))==8 and os.count(0x205000)==1);sb=raw[448:];n=len(sb)//52;ps=[]
 for i in range(n):
  u=struct.unpack_from("<13I",sb,52*i);ps.append((rec(list(u[:8]),u[8],u[9],u[10],u[11]),rec(list(u[:8]),u[8],u[9],u[10],u[12])))
 hd={};rm={}
 for r in(18,19,20,22,26,38):
  hd[r]=round(sum(((a[r][0]^b[r][0]).bit_count()+(a[r][1]^b[r][1]).bit_count())for a,b in ps)/n,3)
  rs=[pc([(a[r][k]>>p)&1 for a,b in ps],[(b[r][k]>>p)&1 for a,b in ps])for k in(0,1)for p in range(32)]
  rm[r]=round(math.sqrt(sum(v*v for v in rs)/64),4)
 bc=int(len({tuple(r39(IV,[i]+[0]*15)[2])for i in range(64)})<64)
 return {"sfs_4class_ok":s4,"row26_gf2_ok":r26,"w27_38_ok":w27,"h3_w28_1of8_ok":h28,"sib_n":n,"sib_hd_r18":hd[18],"sib_hd_r19":hd[19],"sib_hd_r20":hd[20],"sib_hd_r22":hd[22],"sib_hd_r38":hd[38],"sib_rmsr_r18":rm[18],"sib_rmsr_r19":rm[19],"sib_rmsr_r20":rm[20],"sib_rmsr_r38":rm[38],"b0_cv_colls":bc,"all_trial0_ok":int(s4==4 and r26 and w27 and h28 and n==48 and hd[18]<26 and hd[20]>30 and rm[20]<rm[18]*0.5 and bc==0)}
def tn(sd):
 raw=hashlib.shake_256(bytes.fromhex(sd)).digest(320);ws=[int.from_bytes(raw[4*i:4*i+4],"big")for i in range(64)]
 tg=[(0xbffe8341,0xc0018341),(0xbffd8341,0xc0028341),(0xbffe8441,0xc0018441),(0xbffd8441,0xc0028441)];rc=[0]*4;w28=0
 for w in ws:
  d=(s1((w+D24)&M)-s1(w))&M
  for c in range(4):rc[c]+=int(d in tg[c])
  w28+=int((s1((w+0x80000000)&M)-s1(w))&M==0x205000)
 bm=[int.from_bytes(raw[256+4*i:260+4*i],"big")for i in range(16)]
 cvs=[r39(IV,bm[:15]+[(bm[15]+j)&M])[2]for j in range(8)];bc=int(len({tuple(x)for x in cvs})<8)
 hsm=sum((cvs[i][k]^cvs[j][k]).bit_count()for i in range(8)for j in range(i+1,8)for k in range(8))/28.0
 oa=r39(IV,bm[:15]+[ws[0]])[0];ob=r39(IV,bm[:15]+[ws[0]^0x100])[0];sh=lambda r:(oa[r][0]^ob[r][0]).bit_count()+(oa[r][1]^ob[r][1]).bit_count()
 return {"r26_t1":rc[0],"r26_c1":rc[1],"r26_c2":rc[2],"r26_c0":rc[3],"w28_hit_cnt":w28,"b0_colls":bc,"b0_mean_hd":round(hsm,2),"pert_hd_r18":sh(18),"pert_hd_r20":sh(20),"pert_hd_r38":sh(38)}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])}for it in req["trials"]]},separators=(",",":"),sort_keys=True))
