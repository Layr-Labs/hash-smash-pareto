import base64,hashlib,json,lzma,math,struct,sys
M=0xFFFFFFFF;R=range
P=[p for p in R(2,312)if all(p%d for d in R(2,p))]
K=[int((p**(1/3)%1)*(1<<32))for p in P]
IV=tuple(math.isqrt(p<<64)&M for p in P[:8])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z)
mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
DW=(0,)*8+(0x80000000,0xef002000,0x80000000,0xebfbcaa8,0xffdfb000,0,0,0)
T1={0x3ffe7cbf,0x3ffe7cc1,0x40017cbf,0x40017cc1,0xbffe7cbf,0xbffe7cc1,0xc0017cbf,0xc0017cc1}
f11=lambda w:int(((s0((w+0xebfbcaa8)&M)-s0(w))&M)in T1)
f8p=lambda w:(lambda t:((t^(w>>20)^(w>>16))&1)==1 and((t^(w>>10)^(w>>27))&1)==0 and((t^(w>>3)^(w>>14))&1)==0)((w>>31)&1)
f9ok=lambda w:((s0((w+0xef002000)&M)-s0(w))&M)==0x06020000
_R4=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1+%g{9OP&gM1itgYl;i)PXfLcHqD@S20R=BRlZpK#o(YaAtL*it&hp3*n@)iQh+iW&^}EF8BZS@6H@K-uO8PIZ0`<813u6Q|>BWbZlIV3%xaXI}#s9Ynkz~HsIY#NmGqZQr2_&Au0Zx$d^3Z*NVNbqr?*!1fN-AFDej2d3R+ZZ7nY`ssOmpEA1z-OQ*FyeXe}L4E~ZgY)ZkEycQ#|+ye{PzmJjPp&j<+f!JB@;S8#bbV|jr&DsG}DbeNbqR>1DYE$%iOJaKO`ApftT*nDqx1pa>>+4?8<%W5w<^sxBMa7x)T5`08M~{C=qxEWQ?R>mD1t%=>Sz#a?n)V@`h`29e=8#C0cK47HMevFx@a(-Q2o*`%w1e_NC-u8(7t0_v8g+zP5w^dWQ|ra)TY65Kji=h>TPeyrmv)`)Ot-M{Zj=#MsJdaM{MJYkM<XT{P!KC`+u}DcHR&}6PoknS;o;~Vr7M%8Tiy5I-YL$<9aTO!9fPs}v-}Zn2kJGpYy%(;YZVX1bAOTdnEd5eXC1D}-T>-wP764ow#VR}xm(i*Eu(WQ6}vB`Nr7iHQ|dJUx%&mF4WA^FKz{IX14sYC>${}$p?Vhx3!BRG+uzDgJ?#E4mJTkn4vH6#<Xmj602)%yv{yy_j(2}SIHyBbBiD?Wg>CRU&tkAGIip{ymgVCx_=5h414TRM9j2(~g^kb_VMpDeIno+jpSi!?vmg4Rh%QR~l56WmFy5H+z;QS!NDETlj9qUA6X1-|Sf~8}nlPwYWo&tQd%qdMs@=~t-0=87Sxryx{l^qqrL6wE43R$&KmWs;xxVcrizRHqj)9PJ1f*KNC#ZxNsVR(~pI572EWD@1tZys(i(alb=%srmXR34EnLJA3Li8ggvHKA#wNeporCHl}(tDUWrg1=#2t9%R*S5!k+iE|jT0xAby}OaO{HFKmF=>T-f_Qi;nWu1l7nEQ0Nlu*9eHq38Ng9n}fAsL7#ypxL-UcLD+HoBGP*_%V)S$=PjUj48KQ=ba@{UUvVoq!_c~KC>jON}bk=rkYFDfX<>=Vp!KG9Z5U~9#0(vF2<NguRFAuR|eGyq@rn!kD!hdAD+yNJV(_kSqi5DD9z605vb0@q!s<_&&w!8V;bz%*cDx!xu<*z+>>*;{gFVRSuz$*g@c^Sf~3>q~qU5!_Q7f(Mnc@5G!F!jxi({#GH|)TYJU8Ix;&1D%Xzn;jyQsTwLoP8O5mV)>e$t1K*kyqWcB9Il@Wx1`Krj3}1`A1>a;+-2+01=+y$(=X+Ha)-}KMrf^mQ|vtJbEYtKk8WaT@~UwylL1@G;#86&?~=YzCR8o3zpeQCjX`E_ks6j(HGP`ctf_;%51!a7f&yj43{Z|$1rQJedBfP08W`e{tvr@Eaiw9FVMS#|2f0oh+3^J2Ni3}f#l33A3$p)U8$8T+Wir=otCvGY;+<S#I!loKg*dAA<!Ip!_g;rg`$u{OO6{XAa*^Pe%Q9a@nB)tOv=#c0{=W4#V77mx<|4tUY^K&%6;pI6Y_uqV{YC*WfTmTw5SFEQkixZip+nPN%hIP39ANfdRxB)M*|hb}FyG=Y#e}6`b^l<FFMQv3Dv@~jvhaFZjFkK3($t<w>b%zL5H4x(T6%V?EgJO1z{qS|0`bt?d*e&%vu}3bGTVe`@g4rGi$tjxATvZwqqmL$>_c5!wg;S~naEfDbsYF9v|uoKR9y~h`atypDh}fi6<546EU9!jYMn0jlqU0RuL%A@U-RdRwcq~&xI*Zj;REb_mgVYWl&j125oW>A3!i75!x#Du<H0{dM;Z#g;M@5Ip3Nx0$Tuo|WgTOhmWBY0Kl?6&<l$VI^4t)R)~OOLHSHB_l{Vh=aOw%jsQX*Ae+9tS=%}9=?+;u)GcK{i#C&qZ>Kp4g#IP9aS8}QmwQ;L6F+Ui0IRHSO5iQ6N6*L#Lo3J=u)AzlO2UXe;Za{7M;nx4PJ@~2*I2xF;5WAU!LPK>_&7BMd@{_{#DwPeF1oz~=4`=5S*j1IWd*LdB*X$ThMTkx#mnvV1ne(0p-Zaxyv#it`(xaJlG`#@~C#gNHW1~>BJ`aGm7^+jvvdf9vb6s-)9zn4gq+6UPGvVL8TFW<fstCggP1NmVr>JNBLyj$`!pPh~+>ke6E*}|GkjN|XCf#z^!Uvt$ztG=9z7s8wrTmWt2;Hy1ry=m~$e(8EFogl>|6a7)B{y)sX^>pB$+H;ls)dkKiVKDRC8{uMMVk@q!iR1fbq;ZMO)BaVS9ET+W#qxxSy=;u%rNP{L{-;Rq$Dcg7fPYWq}WU-aZgp`;O&Q4ub1g3Y^gUQQ=t^${-a-oiYm8a1#TVhrk8l1TlK7Mmvlxfk%m{}0aKpH-Ki?l>}aK8%h<7{K1O~Hwr&bxcJG7s;H|07`9bh=<>a!7o=A7+&rBBP5Y?DX0MBv$@RC~F*=n+Vuv<0cvK#*fj1yO)UgX&<GuyRT0P}bvu2$5Piw%q%bb2!_af}FAskFEv&^tk%%GbaS8sbj5<KQoE03tjeb=GDb3W8ml{e~nSH*&lx8McHnzFbLlh>&C|{HF81Fn{uryj18&US&;Hb3|iYcS$pw0C$0vsm+;iWQHFkmj#`RaCQxk{n~elqIz*T|AB7nG9#YG_(tg~<+H_|z~)BSL7PC|_x-7<vIynI1S#&7*MY+pBL+-MK54o2ku!R4sZTH|4|ZN)Y|d6jia&i!9-<;tJk~+~m4^-!N%Pw>?CQ*(FWCxTaTO;Ux7%#EUhCRpuQTjbQA^|^@|e3*6&(?%0>+#4!l=1+rTG;eoI$wJguGF|@L(UM_9aCMt&0iT_@AFMz^T7-(BP`|w_()RO>8^7zIMI@ya$>}+ik=(Mn6#+mrJQD*k~1VQF7e(QGxHy0<leH9jt;6a`N!u*WlLS|BJOqD_lX9^Nj42eZTxJ?}^9uaU9#1jZjI)g^|41OtCnUoVD4+nt&-KG@Vmv0Rd`6TTN;|G<RG3u^$65+*rsUk<+Pl_Q_Hi`Pvxp_$7Hs1iLIxJ|nZJ)x+69rRXI<{q!wc#OUU?G{AJvV;>TqNPcv0V9vAcD}(om7syH+!>=xb$ESU@2t@K5!>HM|{5jYuh}P*d_6G71{;S<Xyar0cNUjLjWKKgtBHWRD+yY&TQ~ed#>JvX)wiSxlbnfj%anj@^+(xVxd+>>LC<*oBvMNy!Kv;Gx%aUjZQX?^_h(TEhHP<_@=(&7BVludk4+&6W;;pczvE`fow{pDh58-_T-k+kB#@ZK~(uHVCbeOnvWya#A@mAHI9oyCqjrMbQ{OS7~4^vaP+aWKIeD|-i>R^bR7Rc}tR7wT$PQ->kAI1!or>wOni%x~u`7bbwoN6V9o3IkOp1WhM^)@Fu+*c&S=C20vh{N~P&%E3Kb6%Li8VwQ<*V69`^0t%~p>de$=@{GV(e{xER#mLIQwB7(T_e`oKHmW29XSHly<=cCYOhqY5KKA=WW5xmXe*NZk=kFIb55Jlr|{3wSIvo>(Pj_AgN;v)llcsE#C+cu70>3C>PUw?8L{R1wxWvgQ5W{k<)+EWq!8?&gXYr*s%xv$uOxeUH|g2ER!TUxHW-)84$n#$qZ7C&45DTL630;&2UOHt00Ed5|11Ciq??j5vBYQl0ssI200dcD"))
_M4=struct.unpack_from("<I",_R4,0)[0]
D4=json.loads(_R4[4:4+_M4])
W10K_RAW=_R4[4+_M4:]
def c39_st(cv,m,nr=39):
 w=list(m)+[0]*max(0,nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in R(nr):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return tuple((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))),A,E,w
def verify_stdiv_2blk(b0,m1):
 cv,_,_,_=c39_st(IV,b0,39)
 m2=[(m1[i]+DW[i])&M for i in R(16)]
 _,aL,eL,wL=c39_st(cv,m1,28);_,aR,eR,wR=c39_st(cv,m2,28)
 core_ok=(aL[4:8]==[0xd614219a,0x1fea9e05,0xd736b916,0xf0b4f3e8]and eL[8:12]==[0xd2b083b0,0xb2d3f140,0x78c59f89,0xd1bddb6a])
 sched_ok=(wL[16]==0x51b443db and wL[17]==0x4034517d and((wR[16]-wL[16])&M)==0xef002000 and((wR[17]-wL[17])&M)==0x80000000 and wL[18:24]==wR[18:24]and((wR[24]-wL[24])&M)==0x06020000 and wL[25]==wR[25])
 s18_ok=(aL[17]==aR[17]and eL[18]==eR[18]and(aL[18]^0x80000000)==aR[18])
 pred_ok=(f8p(m1[8])and f9ok(m1[9])and f8p(m1[10])and f11(m1[11])==1)
 return cv,int(core_ok and sched_ok and s18_ok and pred_ok and b0[8:15]==[0]*7)
GH=(902101,61211,15189,3377,1079,66,13,3,1)
def gh_stats():
 N=sum(GH);s=sum(k*n for k,n in enumerate(GH));mg=s/N
 ve=sum(n*(k-mg)**2 for k,n in enumerate(GH))/(N-1)
 return N,s,mg,ve
def grp_mp_lcb(inv_d):
 N_grp,s,mg,ve=gh_stats();vg=max(ve,0.175);lg=math.log(inv_d)
 return 12288.0*(mg-math.sqrt(2.0*vg*lg/N_grp)-(7.0*16.0*lg)/(3.0*(N_grp-1)))
def main():
 bc=json.loads(sys.stdin.read())
 prims=D4["prims"];cs=[0]*len(prims);tot_g=0
 for mult,ops in D4["sites"]:
  for pi,cnt in ops:cs[pi]+=mult*cnt;tot_g+=mult*cnt*prims[pi][2]
 unp=sum(1 for i,(ob,ch_v,_)in enumerate(prims)if ob>ch_v or ch_v!=cs[i])
 op_ok=int(len(D4["sites"])==31 and len(prims)==43 and unp==0 and tot_g==729499485437)
 g80=D4["g1_80"]
 l1,lm8,lm29=grp_mp_lcb(200.0),grp_mp_lcb(1600.0),grp_mp_lcb(58.0/0.036)
 Ng,sg,mg_,ve_=gh_stats()
 z_ok=int(len(g80)==80 and sum(g80[:16])==21519 and sum(g80[16:])==84954 and Ng==80*12288 and sg==sum(g80) and l1>1274.0 and lm8>1269.0 and lm29>1269.0 and max(k for k,n in enumerate(GH) if n)<=16)
 wraw=W10K_RAW;p_ok=0;cvs=set()
 for i in R(16):
  u=struct.unpack_from("<32I",wraw,i*128)
  cv,ok=verify_stdiv_2blk(list(u[:16]),list(u[16:32]))
  if ok:p_ok+=1;cvs.add(cv)
 all_ok=int(op_ok and z_ok and p_ok==16 and len(cvs)==16)
 s1w14=s1(0xc9a01073);cb=(0xb2d3f140-2*0x1fea9e05+S0(0xd614219a)-S1(0xd2b083b0)-K[9])&M;g16w=(0x51b443db-s1w14+0x9e6afcb1)&M
 out=[]
 for q in bc["trials"]:
  t=q["trial"];sd=hashlib.shake_256(bytes.fromhex(q["seed"])+b"r39-b31-std").digest(64)
  if t<240:
   w07=struct.unpack(">8I",sd[:32]);w15,idx=struct.unpack(">IH",sd[32:38])
   cv,_,_,_=c39_st(IV,[*w07,0,0,0,0,0,0,0,w15],39)
   cw0=(S0(cv[0])+mj(cv[0],cv[1],cv[2]))&M;c9=(g16w+cw0+(cv[7]-0x5be0cd19)+S1(cv[4])+ch(cv[4],cv[5],cv[6]))&M
   pw=0xfff81c0f|(((idx>>8)&7)<<4)|((idx&7)<<7)|(((idx>>3)&31)<<14)
   a0=(c9-pw)&M;e0=(a0+((cv[3]-cw0)&M))&M
   lo5=int((((((c9-(cb+0x8ec8bb6f))+cv[6]+(cv[0]&cv[1])+(a0&(cv[0]^cv[1]))+((e0&(cv[4]^cv[5]))^cv[5])-a0+S0(a0)+S1(e0))&M)-0x361e33a9)&0x1f)==0)
   f8chk=int(all(f8p(w)==(((s0(w^0x80000000)-s0(w))&M)==0x10ffe000)for w in struct.unpack(">4I",sd[40:56])))
  else:lo5=0;f8chk=1
  obs={"op_audit_ok":op_ok,"unpriced_ops":unp,"b_win_43":tot_g,"mp_80w_ok":z_ok,"zw_mp_lcb_1way":round(l1,4),"zw_eb_m8":round(lm8,4),"zw_eb_m29":round(lm29,4),"sel_m29_ok":int(lm8>1269.0 and lm29>1269.0),"live16_stdiv_2blk_ok":int(p_ok==16 and len(cvs)==16),"f8_w31_ok":f8chk,"grp_var_emp":round(ve_,6),"grp_max":max(k for k,n in enumerate(GH) if n)}if t==0 else{"ok":int(all_ok and f8chk),"f8":f8chk,"lo5":lo5}
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
