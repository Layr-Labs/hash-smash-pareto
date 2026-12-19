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
_R4=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1+%g`CR}#gM1itgYl;i)PXfLcHqD@S20R=BRlZpK#o(YaAtL*it&hp3*n@)iQh+iW&^}EF8BZS@6H@K-uO8PIZ0`<813u6Q|>BWbZlIV3%xaXI}#s9Ynkz~HsIY#NmGqZQr2_&Au0Zx$d^3Z*NVNbqr?*!1fN-AFDej2d3R+ZZ7nY`ssOmpEA1z-OQ*FyeXe}L4E~ZgY)ZkEycQ#|+ye{PzmJjPp&j<+f!JB@;S8#bbV|jr&DsG}DbeNbqR>1DYE$%iOJaKO`ApftT*nDqx1pa>>+4?8<%W5w<^sxBMa7x)T5`08M~{C=qxEWQ?R>mD1t%=>Sz#a?n)V@`h`29e=8#C0cK47HMevFx@a(-Q2o*`%w1e_NC-u8(7t0_v8g+zP5w^dWQ|ra)TY65Kji=h>TPeyrmv)`)Ot-M{Zj=#MsJdaM{MJYkM<XT{P!KC`+u}DcHR&}6PoknS;o;~Vr7M%8Tiy5I-YL$<9aTO!9fPs}v-}Zn2kJGpYy%(;YZVX1bAOTdnEd5eXC1D}-T>-wP764ow#VR}xm(i*Eu(WQ6}vB`Nr7iHQ|dJUx%&mF4WA^FKz{IX14sYC>${}$p?Vhx3!BRG+uzDgJ?#E4mJTkn4vH6#<Xmj602)%yv{yy_j(2}SIHyBbBiD?Wg>CRU&tkAGIip{ymgVCx_=5h414TRM9j2(~g^kb_VMpDeIno+jpSi!?vmg4Rh%QR~l56WmFy5H+z;QS!NDETlj9qUA6X1-|Sf~8}nlPwYWo&tQd%qdMs@=~t-0=87Sxryx{l^qqrL6wE43R$&KmWs;xxVcrizRHqj)9PJ1f*KNC#ZxNsVR(~pI572EWD@1tZys(i(alb=%srmXR34EnLJA3Li8ggvHKA#wNeporCHl}(tDUWrg1=#2t9%R*S5!k+iE|jT0xAby}OaO{HFKmF=>T-f_Qi;nWu1l7nEQ0Nlu*9eHq38Ng9n}fAsL7#ypxL-UcLD+HoBGP*_%V)S$=PjUj48KQ=ba@{UUvVoq!_c~KC>jON}bk=rkYFDfX<>=Vp!KG9Z5U~9#0(vF2<NguRFAuR|eGyq@rn!kD!hdAD+yNJV(_kSqi5DD9z605vb0@q!s<_&&w!8V;bz%*cDx!xu<*z+>>*;{gFVRSuz$*g@c^Sf~3>q~qU5!_Q7f(Mnc@5G!F!jxi({#GH|)TYJU8Ix;&1D%Xzn;jyQsTwLoP8O5mV)>e$t1K*kyqWcB9Il@Wx1`Krj3}1`A1>a;+-2+01=+y$(=X+Ha)-}KMrf^mQ|vtJbEYtKk8WaT@~UwylL1@G;#86&?~=YzCR8o3zpeQCjX`E_ks6j(HGP`ctf_;%51!a7f&yj43{Z|$1rQJedBfP08W`e{tvr@Eaiw9FVMS#|2f0oh+3^J2Ni3}f#l33A3$p)U8$8T+Wir=otCvGY;+<S#I!loKg*dAA<!Ip!_g;rg`$u{OO6{XAa*^Pe%Q9a@nB)tOv=#c0{=W4#V77mx<|4tUY^K&%6;pI6Y_uqV{YC*WfTmTw5SFEQkixZip+nPN%hIP399ow&7T>7JEa!%whX3tPlpyTu)=QT?ITS#g^&=$YPu$}`6Qb&_t`yl1W>OCs!IjWUn}WZO#&zG)Nb<6_MScF*T)_6x*Q%0RcPg}h>TwVIn)((mqm0qS;eeKsjVGL)O1&1Gk+4&6ub14N3Eq$qAr);;CBd&VF(|DjJ7<r(rAdvkruIX8`O+n&k60D{1U>wOs^sx?*pEJNFXb>RgvhKA2zO^0C`U??w6Lt}<MfOTZg%<I(A)CN1e1y&z_t~+K3A@)SC)cn%IF7yWK(uhGIk?~%z+-BT1Lb~<RIPGAVVHkfmx>%e5XGd5_806Nu;7#k(fzu>W1Bb3Fr2WZ<N^*V#3BK4%$O9uNHB?DV*LKDR#NmFTUE2mtb#d#S{Ia+^^lu*4ULkYp(}-L>C!yg1u15p$kaIGnM?DbHdtAxtQnhS1fH7V(C;0!S9`;5`P`t3#pO)_Li$UEmp*U)o0@RTg-NY##^GHG0*>l^75+29wgIUn3^{Q>JHzp97Jp~WV++YVLLp9;UA7=F=o!<20_n)J5O;2Ck832Qtd57d_9LZ=9?XqN!`!dpYU&*!cYs8j22BHz1@8@5x58+i@}T!oqF9k;%1qQ1%Q_zmyB$EIflAnthaf*?B!ag%pN-UuukKJ!B>-LMNkg^Ktd$#qQD(46tYY3+XFO4g1G(x5)5jc{%fr4_xG9Nh%KtDi2N?}jPuWqRMsWi@n6_#K>d<?9G%S}o2<p1_XTg4e_MUpu{Bcgz%MpEZk}LNenFnRD`jR)7AyOH>pmmd3hs3u2XDm_8nl<Dvw-@7vB5)DmBba%0<jz@0lma~5~Su;34Do;`}7VEY&6s}<23k^=n-ygV%LpWQ4=u_gv3ofq<ajYBP7*YLV;YJ8uA@DFe*`<C_S0Zv2^+%8gP5ci!vcBQfCLzK&u2Cgp1M^g9$Ow*m(p^EX4hGL*HnQTLcCJ(XPa3<vlbM&CU!u7&w_mA|7KHn$PzV5{DDk-He{b_-iZnWHg)meo^p>k=?8;0R>tHEppcD?}t0puK@5q)`-<;eyXh;6l?GIQ4)r=la#yM5ib){A8`zR<(^SmJD*q?*AqHt6s^GvC>O6y5<a3<X4asU{qT2x3cjX&AMlg&yp`NvpaCrZ9>bj4KaP(G$zP~40clLmG{;5zW*5oz+G6mXGejY5SULxmFxX{n31hNXDPXVXZ#-O@ox<DcoLYxL<`Iy=Y{(g9>aq&m`fj<2T6HnrzP3;m)Yw1=hCns$M}+#>5#}4IXnCBu=9jM|f>lvDzSNCX(M^2gqHi;014wqkYAvoYt_1f>1SkwDGz~<pf;h}kakj}V)%X4CQ7Qbr{C*skSIO<UvM#xhblaf>O*Rkmi7T~Tup%b#{}OBPYROWh6gZpY%3sd;MYw(;Ry{=GwR}2O9Uw~*hMQco5}b#e8X5#pcIn#yMn~Z0j~VtheV3@5#6gn<q>9o+9Kd=v0&Qb#NUSxPu%-34PcsW^7$h)C)Kg>NFP>_=if=T?O}Y>)IZZ~Zq_z(7Gbi~Bw)O)M%?|`gHW_Vgffb4|)114y59b)>{7>k9nZV19Jn65#A~1Q^t^81+OpVNY{0tKV?*hM8S(M}|ONKb;G2Y4+k;Y8bH*0L;?rBpYzw{_je=h_9BzO*#{@`Omy;5eu&Ue4H8k+Stb$B^b;){aH5OW%3#t|9NUd+=d+<E>hc0znGsmSy1xonUkN0@LZK&NWcKWoCxpi?;qB;<w!XAED=VL{O@lJ|iei%V=9dzYjnMQyy#xTjdCmJ6;ZC!7~i&@73(-BnpHUB>(!KRBh<y+Dy7@ewCHcv_6Pd?T{VzKV-E4K=9Z4oI}^R0fZkxzTiuBjqM+!cm8ff+?dXmTvwdSgj?-I)00pBu*>uT&M5`sxTN<V`>sVHTO5gzr3=!(qRT|FK*+Jjb|**92$z)r<6aO9412J;6hD}Z}LwIfgqg**9djz{J7VKnk{V}2yFR^T+?kyM434M=PRmI0GTsZ<nlw{N9*)U%NM|<i8Y&$V@sEmbYr|j<+)MO00000!w4XxQoSSm00EU2|11CidWZ~;vBYQl0ssI200dcD"))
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
GH=(902101,63188,14128,2705,709,160,31,14,3,1)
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
 l1,lm8,lm29=grp_mp_lcb(200.0),grp_mp_lcb(1600.0),grp_mp_lcb(1160.0)
 Ng,sg,mg_,ve_=gh_stats()
 z_ok=int(len(g80)==80 and sum(g80[:16])==20967 and sum(g80[16:])==82545 and Ng==80*12288 and sg==sum(g80) and l1>1274.0 and lm8>1269.0 and lm29>1269.0 and max(k for k,n in enumerate(GH) if n)<=16)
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
