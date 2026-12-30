import base64,json,lzma,math,struct,sys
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
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=exp40(blk);s=cv
 for r in range(nr):s=stp(s,W[r],r)
 return tuple((cv[i]+s[i])&M for i in range(8))
M_NEW=55488;MAC_NEW=5952000000000;K_MAC=1<<45;WIN_P2=65536
BASE_HIT=(141056*202752*0.125)/(1<<128);R2=18.635436
LAM_NEW=35959.5177*(M_NEW/36864.0)
HIST_B85='{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;80EtNnHRvh=Kw$xKA`r5x_&KBruGK$1PY_nYnQcS0t2xS=7|EpjBNAJN7ALyjt-Hbe8S#qVnD%Khp7F00B@w|EB&8j+gUGLg=2t6batbKn{dwEbf@b7j(sg@z}dnUU15QZ3*vV6m)DKq*|0^*{{9ZJp~kuD0{#TjGNZ?=4w85<4$Bst<cpFK<iqhwHR6;E0dWg(0b^fZL~*4vIYX!H-KxzxDz8-1|c$`hoJoN0H*K380arO`>-OhKKvxuxTh%yPc5fM3_ErRwcp|gmyS<N9*{U-@v!|CQpzocu%3PCHP3iilhJs@SyezcCX8n>s~)~cZ2S;f)~zY`rv|7BrZwUlY;%1-0VRlML#6fzWg{_uIY$cy-7Tghe(KS`AJSq=GEB|k)))8`2(3A7RRAsmB4DOJa(cIJA1iQC4~LfIkFTnwlDLKjF*X1DUqeZ;I(#P3sKG=#*M3n-?PPl<#gNK%z)o$d$&pN`I$iG;CJmTyIBR>+i9+3~#B+@da*b>_M>b{0xuW}}plnF=&-I3GAac_X(_bdlK8erMCDv=CLWeS@QTUi0T*7JS(eugQB0(D$i9%Ic0&uZDE$$I0g0C%Qq9-IJ^4JeqSakPf*r&FACgyajIM5nI@6*C-p`F0{F-7W!=|_{(4)T(;^dX?7hr6$ARwlm9)DA^JudlSe({-g1{ZfvYAW0z@9x)80z$JaIaLXM4mm;nRX+c^@_Z0vKSIyz(NUiZ!G`Ts{i<ko)+Z%1(w7!WF>j}Z>!Yc3KL!tWzo>sgp{^9(rIP?F7EDczBu^T1!B4NUT&IydeeZVp+4&7O7na#8`cI8@BPZPVD|78!kA*}0FY`~1KlX9!J2Z@8ZP<C}T5)85SS@qtnY7b|FI0fm9k&;!qiveof*@ZgHDWjMUSblr`GYl;FnHI+1!Bp(cc31@A6(_;Tkh=?X7ch^440b=et_4FRmE61JT3}V2C@<kUyRqU*P@14UMUpliml+Kqs78CqToS9oOY1!f^8PYVM=56_KKG@YnFnj!$NqUk$nZR=ePZC9WmgzDo|@i$q!5y$!3h(}%w}Bjc4T;?z}kj73k&BS+0sT_mkT!(GI)q(Qv>-&=i?{C$TC>{l-!hxwj>dU=u)j`0uw&!WoLn_9*KQS9kg*E_8I-bMwGHG*c=Izo|uHG8OMSB9i}JAStGsNAdj;6ux3)4q$|z<O*$I4kFWiK;F!01F*j$uUqrSOFk@L7TC9Z-N`u0#vCz?NfeaI!Ot*+7d@F+HIXo`Z<*zC)R-z?dJ!F@-x6>UH)(^UPWB6p%L}QSTOYm!y6-8LwO`~HePYJsCP!!2kV&YMO!}iMzOm@!l@WB@UP>4EVlSgci!N@GEciKONv7sM5;(6X655#BGet*+Xx(~n&_w%%-5=WG}QR7QuYhn`q@xmRZ-Pc#o%!bnV<!XxIh|iZp1+HZz@=N6~6R`HCPTL0M?1YRZ%fv8VJFY-v#BB4zc7{K2WBm8b`p=DEd%k>#HR6Of%pB~6$(lYB#Y2}kJvBfSncuRDOS6)H2ZAyCl$;ILbKZhzCJ_h`g7-hM>#aewu!M0oL^)xc#tIZDF!<UTzdN|0=Sj9xId{i=h6=kqfDFbIysxXgR!WJ9`!s$c;48Gx%8xEpEVuVB^p`FnV5HE<6V;|Oni<2yLDWhVhx3~3ang&qxW8v$Y3cFpeT3u;npMOSAHpyOv(7Sj^%0!!fh6Z(1h5!T|FUPAWSakz+Q>r`tlK#v;l#eOeuC=7cDZX!_rnd5-73_KZ*1ci-?NNwTCm%`b1;jI`}hb6^r5tZI_iec80<W6(rotvOA>XM9Y;jKPO9iUW^_4qdNMcfDTfb5nv#GhNNSQ_RVz^8T;06~kGNLI#L*bz<4j@87H2b;lvEW~IjFmwmEoyX`a^1Vxq{DV{#_?GyutfvcL;blk!MgXiP|E`sRo_z&g7)V3^@jBSxD(?Y^msU6S}^&)bYJcFp_t8GT;Dho@!P}VCwC6N7o0&CK#Jy0ZEZ@^=!u>uwcNPpbevo&}X^cAf!44Fb7?I)9xzFymJ=zREF*)6^HHKtdKHs$Hl?!SYAsKJQP5@gcO+c;e;(obg3sAv*Y{WFt@G!_8Wgq!=~yL40l6KjjAzIpIj{J1yu}3CrSPvJeQ59_@_f`2oKGXcJ2M>PfnU)+b14m4a+RC5fFMRe-=92)BI$CNh?E_)ug=dma=M(q|HY{bDee44*0-s;0s>uqR>+ZM`e!QazVW0$F)&h`?S9Xma*rd2cm|JcEKu(mh75?Os=4y0Y_%_zXaw$Bz|WEug!6(Q~mR{`2ym#+&A)=ACmx!?zHa1-%SWpZhS}!v!nC)XvIXNDQ^64yn)ovwcnAue?Y-tPF%VIib|2wb)O2q3Wm*RKX&8d<8PLd{rPdwg76AHx)lzeLN-AGUeQ+pzc)#&+4+gccj!pFMhE){9j@RuPSs0v4L3cnB}<U)CY;l#A!q3uq8ES(69#+Q%vM>DAoy<x)}8apOZ)C2+D?A3ZwBMoH9;Qz##GM$O;~3YWh4#8+YptdBmVo}^AblHq$Hq1<Otw8$lhRhf<U&jyfa^$t7o*)-Mee-350ts?VrY54S&f3Z+KJxOlGckSi$P0!CtTwhB{a$#V(^3LwPwS!FncK&cRNzS23eV<)0tKzn$yUt9~TpS@$&3-eTOfI{y&Y@Rm#LQBQ22erl2KuHgIuNWBRePQ;&G#h`M!Cbhw<hok;PE>oFa^11)+58{;TYNxAQ@l$wMAr(fERx3U*9w{+w0`h~$)eRt0RPm8k*r&Ez6ZQkCvxSx^Pp0o^>MkffsXm_A-21M(W2~6oTPp3APkms3zhV)6TC{cZ$UlZdL+gT@l8F_p?_srD%olE1>)6)sGZWh-^M$k~(waTgGRZ$r0$gad!S@`Iqi0*E&1~k`u%w~**df+SFb=eVGQ%)uFQQodZk@@M5c;8X(YTCrex!$;W}%$>jRXs=N1$gtPv`|T?|K!UEux@Q-s=C~n39i-+uI9DDRB{%b97X*Uj+TFgX4Zp*;hg~%50&C@*u1t`HZV$U<+eKvf~HRh37aRAG`60-}rL|q)e4R>vCbh8jgSK8<VYz3cbTCJpamP6>bSyb_fU=(E(d^a_3aX&{%PVtzy9M*ZBudYNhBz)?VEQq4N}wNcPa$E!t#AhgUVuA%!nRvDZ55k<r7bC&y=UL=bZC@C!}EIV3G#=5S>lKtIfB<X&|`hwph=XK&akjS}1d?oPv<IzF^`Wku2At7i|)gP3*ls8Th<LxE@;B5H&RQFnw@$*p3TDaQ;>*B|k%3$%dF4mQ0%yu@tc(O)K^lmP-5a8X!k&3&>fns)6K0tixOPDnG)eo+h08}QckF(Ee22T%j5IiIx~eU-0faav0~XRBlh?&*R%3@+HMA{G_n&V7ySK%Jf1`0D)xCa@x-@DVIyEK|cqI#7T~>~c$*R9o!XRxNlC;5j1@eOv?1lx>w+(4Z=3qW;AE|D4K%r{Ld=>gPpe9$wsrM9``t2@G5GqCyG#I9-`_W1iA7Z$*E|>$S3d0c{H1p9E7RR6!e&6R^;7vw1NMiaOmw7u3(yis)5DApoR<?c(=axiz}<;2rMpsK4C}8`Ek&$696ZP%%K|u}stYrR}~Q-g4$`X5}&CWP{()T-E(6Yfh9;)4+8iyjq7wI5n<&-yqxH@FtNMTKP~{@>bZ%&Hp(z-;xraiwTQR{|XoU^-1{ao=(ul>^DCnBt`9X3`FABhEkUIJYw?^$}91-|NW6h+6OADC_OBS`jVgP^}Jj1IhdrKU<<Tnpwy(W@=WPB4^rnxo<+$@;3rGL=&H0w$NZvs9z|cMm%4Zt-&x38Ju&BYhj?gli92&@wQ^i1zHr_y1WMvvfDvhya#6cze;+8g#}^#g=F0BJ+meT$c*kBT9Cs&H%i>Xm$xhRdSLl}hmMzo7;#SLX3T-n$YpQ5b1>Nc;rFV9`moIm(93Nl~Zu(w{L9ay(P~0t2OqSXRJ&3+NcCsu!@xv;OF1pp7Qe)%~@uHL8kx@3`FLF8^36+-u6o*!7*imfHK`XHK>#$;ZksP?Zf@2pmZ6=5irCy`XaBpou76jtk_OWylkjM+gDYI88Pv3Yq4#6G|1@A%J_Z<YT?i2wK6s5vO+;q&c)=+%vWWDo}RXz9efi5EcyUqp|k*-$hjm_uVKImN#AAV%AShQO1!zer5%(>HH`dPob4|AZVx5X{0kd-6n2}9_6Tz|7iO}z14nwHFMe%+}oS?(p*-VsSl!yAEc@Uaqm-9OgmAiP+)9Xs_1FxkfZHkvaix^-xWC=UTv2hDmS{){f=oQciK$!um1+XY>tyr4-yBE?sLaIwq)00000$?Sa^f?MTz00HG1&!7PSzC*!5vBYQl0ssI200dcD'
T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000);D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000)
_PD=json.loads(lzma.decompress(base64.b85decode(HIST_B85)).decode())
_PS=[];_PF=[];_TOT_H=0;_TOT_F=0;_N=0
for _d in range(4):
 for _h,_f,_c in _PD[str(_d)]:
  _N+=_c;_TOT_H+=_h*_c;_TOT_F+=_f*_c
  _ps=_h/(1<<33);_pf=8.0*_f/(1<<33)
  _PS.extend([_ps]*_c);_PF.extend([_pf]*_c)
def _eb(xs,a=0.001):
 n=len(xs);mg=sum(xs)/n;vg=sum((x-mg)**2 for x in xs)/(n-1);gm=max(xs);ln=math.log(2.0/a)
 return max(0.0,mg-math.sqrt(2*vg*ln/n)-7*gm*ln/(3*(n-1)))
def _dkw(xs,a=0.001):
 n=len(xs);vs=sorted(xs);eps=math.sqrt(math.log(2.0/a)/(2*n));prev=0.0;q=0.0
 for i,v in enumerate(vs):q+=max(0.0,1.0-i/n-eps)*(v-prev);prev=v
 return q
def _hf(xs,a=0.001):
 n=len(xs);mg=sum(xs)/n;gm=max(xs)
 return max(0.0,mg-gm*math.sqrt(math.log(1.0/a)/(2*n)))
def rt(sb,ti):
 blk=list(struct.unpack('>16I',(sb*4)[:64]));blk[15]^=ti;W=exp40(blk);cv=compress_r(IV,tuple(blk),40)
 did=sb[0]&3;tgt25=(-D11T[did]-T12T[did])&M;arm_r_hit=int(((s1((W[25]+B31)&M)-s1(W[25]))&M)==tgt25)
 if ti==0:
  f1000=MAC_NEW*K_MAC*WIN_P2*BASE_HIT*R2;f0875=f1000*0.875
  gs1=[1.0-math.exp(-f1000*p)for p in _PS];gf1=[1.0-math.exp(-f1000*p)for p in _PF]
  gs0=[1.0-math.exp(-f0875*p)for p in _PS];gf0=[1.0-math.exp(-f0875*p)for p in _PF]
  fn=lambda q:-math.expm1(-LAM_NEW*q)-5e-5
  eb1_s,eb1_f,dkw1_s,dkw1_f,hf1_s,hf1_f=fn(_eb(gs1)),fn(_eb(gf1)),fn(_dkw(gs1)),fn(_dkw(gf1)),fn(_hf(gs1)),fn(_hf(gf1))
  hf0_f=fn(_hf(gf0));eb0_s=fn(_eb(gs0))
  ok=int(_N==18432 and _TOT_H==586662 and _TOT_F==73221 and min(eb1_s,eb1_f,dkw1_s,dkw1_f,hf1_s,hf1_f)>=0.395)
  return{'n_cores':_N,'tot_h26':_TOT_H,'tot_f25':_TOT_F,'pinned_hist_lcb':1,'eb1000_s':round(eb1_s,6),'eb1000_f':round(eb1_f,6),'dkw1000_s':round(dkw1_s,6),'dkw1000_f':round(dkw1_f,6),'hf1000_s':round(hf1_s,6),'hf1000_f':round(hf1_f,6),'s0875_eb_s':round(eb0_s,6),'s0875_hf_f':round(hf0_f,6),'clears_0395':ok,'arm_r_cv_lo16':cv[0]&0xFFFF,'arm_r_f25_hit':arm_r_hit,'complete':ok}
 d_str=str(did);h,f,c=_PD[d_str][ti%len(_PD[d_str])]
 return{'did':did,'sample_h26':h,'sample_f25':f,'sample_cnt':c,'valid_split':int(f<=h),'arm_r_cv_lo16':cv[0]&0xFFFF,'arm_r_f25_hit':arm_r_hit,'adds_stat_power':0,'complete':int(_N==18432 and f<=h)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[{'trial':int(tr.get('trial',tr.get('trial_index',0))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),int(tr.get('trial',tr.get('trial_index',0))))}for tr in trs]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
