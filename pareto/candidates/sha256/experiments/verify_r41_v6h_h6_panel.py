import base64,hashlib,json,lzma,math,struct,sys,time
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r41-v6h-h6-panel-sel"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW17=0x9F925B84;RW16=0xFD0C39AD;RW15=0x956A1434;DW16=0xEEFFE000;DW15=0x09FE0000;DW5=0x81544180
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
DEN=137438953472.0;SG_REF=190464.0;F5_C=18112.0;R41_G_WIN=487989120907047840684017975296;LAM_LCB=156.5395;K_CAP=208;BZ_CAP=0.02
EXP_PANEL_SHA="777cbc719dccb7636ba2eebfccced4a3047991c4d01b4c3a45565084d1021cb6"
PANEL_B85=";0=EV!)*Xnhd}@UC;rfRF%9}L1V7%r0Odzw1SybvwTy{naX_<xAF(y9tO$SbUb})mMkl*10aZTU4SiKG24V4}P2_*>i|9LV)t+T0218AQ_v~m*-16o>c0v{Y!R|A?3r5NVIUU0Bi@#JCZv%_z;akI!<DjoR$d6XM#upq-l}4pu$wI=8{Y3liq1YIC*O00?1`B<H-^~PdhH_mUN`D?!4|kEuBVVUhX9Wu&>A{oUCKlCQSF9TRuRX&s(M017(;3;+cP3DRxznr|O+0!oTk1<2#du6e;Nn&OWor&A<yQ>MU5wslDuWCA`1NKWf10HW<OqR{Kg)r3-bSUJuML>;oZe+lUj%1AU58h!C%$PN?_0?aFV`xS2!R)t=!dwa>HeFxCmWo8(~PvulRt{^4rS$<m>_G^be>7*A)5$Wu7|z1j`T`Au{C0<qIh6-z08OTjJBX+<S7joNb0Bn62Vr7&Wgq|tbz^3>I`K4hhCG<0Oby`dv-=m0&onPdNgFIeW8WKf6y*kpxR-xRvNC~tW=PoO^PSjO9u&-gtdl&>x+GJ7bXK$HgVq_R3fcq%x&^tY}hi6pHS&o{z)a4OchQ9>L&9Ks((<wV`Z1Y))mkh;-3ft4zkl6iT<O|)*nChD|^?i&zYtk)<+dLk?@vgH>tZ>0ieo;y8yfvqUN`dsJ3PV#dXfdv23+4&7+9M;({>3M66(2-d_@!=y;r)OS(3(|Ln~div}8~Mh3eueJcMYHt(HaKzP)$tl71XPO&IgEh`)q5)vHY7qct3i3XG?L%zfwf6r^bj7avqJ2!U?s*D^ewgzIjv_6Gn(Zl9X-I3|TGxp(YkndIpPG$2jgXNOmuoC(;bcH=AWnTT)nDL&wGN%T#QvuTkKbUk?Zzf=l-s{pr3IVmDD6$b}$<0Crf-s}-R0pFe*gHgW^s^UzX|~|Ciam?Zo0z)m3DXzOaaJ@P3N96=K`sS=V=gEXJB=C!w)ixgQI1h~-w_%t+N0svAGFnKD$9%cs_F+SztP^avFmaQT`<#S0~k)$gx(p)=&eg_B^QS8lt%mwh2EmxS5cj_rJ(E9jtm&xZ=h!5*jsRA>4I}3y33vqema6_T8ibaxI-Lb!%;}_Fj1`?3Ey(ta~^;{lQ<8N2N@i2=-XhLbRBiQ1T%6j4&8D$d~4IY*_`|e@w8-}R8?~ywHlg%C=-&gSroMZPFS8{C)*X*NqV8{`ua+i%9!z#NDLoUxlyWD)4&7<(S|SH5&LZ=Fh7k3wEg57?l4M`7x$^NCj#P^n>2%FCg4$U+e|dj&&u72vMMwLg)`DcO(M3Qocd7|B4KQr16c{*b_pX(0d#Ci<ofE#U5+k(yV-rCYQcJ3u!t3@OrT}Oumg!t2WR^bpX}`9={z+b+Q7MapdH9t{67TBmRA}`&qh_gE(KVVN)#VfvN}y5=S)dGw%zV9|46tIkc;Qr<BC${{h7u++>TZE+5h0E*ENwa;8^1RnQ8uAEMX$QnAq!~cUXIUp6@(v*7`#58xE)tx$dv_jzWBcI7uAHNxEm-FmpZF|Bwwb#Mljp7H+EL-d1v6ys1<R*weEG(fCHMn988Xjk|^*&m9~+d~ArJ6lrvKK#bN+KBmv<t)^ZM^?64)n$!qjd38kI2a3YN=6SCA2m_ODbipKntv(<W^k${NMc1<CNK@jWKupw+LKfnZfy~<tMfp&vy$wC!=rBLa0;B%<Fg(iEl3T34nP5HefE~HLHkS%pa0yW4(5?n+XF)DkvuHPj(KE(b4vNKJi^wIN1yFdzm?YqeciipLSOT)Fy!|ni(JRja6mPB0x2HM7Gd*JorF!HXT690$QH}wJ*sW6jX5>ygg^x@v1V&ZBDZZ6V?G0X9a(OuB41B<Wu8+dAtJrczp{0FCj;Y<#Wc_97Y|1PQHBfLRj^s}}?`<fiSNr>G=)L)!7o>n9n_|Q->g8H=n(D=pLOX<BpZ;!nPce@NrlfVzeEktO0?)D(M2Dz0-7&D<w_5OizFSBQmiq|vUv2F)jr=@f;`qW3?`Zk#{+o9u+l?>-Y&=iDhA);3mwMS2G3q#S<XN$Hn1P8GCFSPYsKizH{boqvgFf(WXDOOpEwznS9jfA@h+E})R2C@MiUFZ3*(K}Ly51%Y0}wf5w7>{qwO<B=`wmv`a}Sv|Asyid&2L9TYKG&~x&H*l<W0Wx+f^WlWJ>n=n451kyoDx_e4CSxYj_KtZ@u4I9=gp$VQjMs_srFUz}iZ#FwDR2OW{FTXj<PyuOEWR358p`^P|9t!lX2^$iBYD+gHh$NyDO3e;v*KX+;c~EmV%6gHf|?K9$EHT-RDH6_Rda7^+|eP)BJvKo56NJ7^Zfkro!OuOgZ59F=wy9v&)e@En2zroRu>wAC?pU=`QI7FHi^Z)oZfkbapVu%C={;IU(LXHpqbL)*Qmw`=i@i?Y#QNl1@#;)q}h>nz58hPHPAsKAy=C?<a};xb;Q=egG!FLJ*Hi0XTu?n;dB{Mq}~=jZ1S2v2@Qr3J35t{m|SB{Y8NFlJDItuO=92qK&{`dzh{W7%&H_Fw="
FAC=float(R41_G_WIN)*65536.0*(F5_C*SG_REF*0.125)/(2.0**128)
FAC_ARCH=float(173524518968678144974645293481984)*65536.0*(F5_C*SG_REF*0.125)/(2.0**128)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K41=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
COH=(0x202612264106C001,0x202612264106C102,0x202612264106C203)
BWL=(0xBE888BCD,0x60DF6C7F,0x725580A5,0x5C8B7DF7,0x6C0CA3F5,0x3A09687C,0xED180F26,0xA73CBF81,0x300684ED,0xE3AF1660,0xCE929A26,0x8DF3F981,0x4A4E6110,0x8F387479,0x79FF8282,0x956A1434)
_s0= lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1= lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0= lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1= lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32; return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64; return st,z^(z>>31)
def _core_from_u(u):
 A16=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL15=db|A1_19;AR15=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL16=gb|(E1_20|C2V);ER16=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL15=hb|ME19;ER15=hb
 ER14=u[4]|C4V;EL14=(ER14+DE18)&M32;AL14=u[5];AR14=AL14^B31
 A17=(RCA+RW17)&M32;E17=(RCE+RW17)&M32;a17s=(A17-_S0(A16))&M32
 t17L=(a17s-((A16&AL15)^(A16&AL14)^(AL15&AL14)))&M32;t17R=(a17s-((A16&AR15)^(A16&AR14)^(AR15&AR14)))&M32
 AL13=(E17-t17L)&M32;AR13=(E17-t17R)&M32
 EL13=(t17L-_S1(EL16)-((EL16&EL15)^((~EL16&M32)&EL14))-K41[17]-RW17)&M32
 ER13=(t17R-_S1(ER16)-((ER16&ER15)^((~ER16&M32)&ER14))-K41[17]-((RW17+B31)&M32))&M32
 t16L=(A16-_S0(AL15)-((AL15&AL14)^(AL15&AL13)^(AL14&AL13)))&M32;t16R=(A16-_S0(AR15)-((AR15&AR14)^(AR15&AR13)^(AR14&AR13)))&M32
 AL12=(EL16-t16L)&M32;AR12=(ER16-t16R)&M32
 EL12=(t16L-_S1(EL15)-((EL15&EL14)^((~EL15&M32)&EL13))-K41[16]-RW16)&M32
 ER12=(t16R-_S1(ER15)-((ER15&ER14)^((~ER15&M32)&ER13))-K41[16]-((RW16+DW16)&M32))&M32
 L17=(A17,A16,AL15,AL14,E17,EL16,EL15,EL14);R17=(A17,A16,AR15,AR14,E17,ER16,ER15,ER14)
 ck=hashlib.sha256(struct.pack("<8I",AL15,AL14,AL13,AL12,EL15,EL14,EL13,EL12)).digest()[:8]
 return L17,R17,ck,(AL13,AR13,AL12,AR12,EL13,ER13,EL12,ER12)
def _arch_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return _core_from_u(u)
def _rt_core(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ci in range(1,65):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M32)
  L17,R17,ck,(AL13,AR13,AL12,AR12,EL13,ER13,EL12,ER12)=_core_from_u(u)
  AL15,AL14,EL15,EL14=L17[2],L17[3],L17[6],L17[7]
  AR15,AR14,ER15,ER14=R17[2],R17[3],R17[6],R17[7]
  T15L=(AL15-_S0(AL14)-((AL14&AL13)^(AL14&AL12)^(AL13&AL12)))&M32;T15R=(AR15-_S0(AR14)-((AR14&AR13)^(AR14&AR12)^(AR13&AR12)))&M32
  AL11=(EL15-T15L)&M32;AR11=(ER15-T15R)&M32
  EL11=(T15L-_S1(EL14)-((EL14&EL13)^((~EL14&M32)&EL12))-K41[15]-RW15)&M32
  ER11=(T15R-_S1(ER14)-((ER14&ER13)^((~ER14&M32)&ER12))-K41[15]-DW15-RW15)&M32
  if(((AL11-AR11)^(EL11-ER11))&0xF)==0:return ci,0,L17,R17,ck
 return 64,1,None,None,None
def _eval_out(sb,ti,sl,L17,R17,ck,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-v1"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 g8=t8=fail=0
 for _ in range(nd):
  L=L17;R=R17;W=list(BWL)+[0]*25
  for k in range(5):st,z=r64(st);W[k]=z&M32
  for t in range(16,41):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L18=stp(*L,W[18],K41[18]);R18=stp(*R,W[18],K41[18])
  if((L18[0]-R18[0])&M32)!=B31 or L18[4]!=R18[4]:fail+=1
  L=L18;R=R18
  for r in range(19,26):L=stp(*L,W[r],K41[r]);R=stp(*R,W[r],K41[r])
  if(((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
  L=stp(*L,W[26],K41[26]);R=stp(*R,(W[26]+B31)&M32,K41[26])
  for r in range(27,41):L=stp(*L,W[r],K41[r]);R=stp(*R,W[r],K41[r])
  if((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,t8,fail
def _etr(x):
  mu=LAM_LCB;s=0.0;cum=0.0;lm=math.log(mu)
  for n in range(K_CAP):
   pn=math.exp(-mu+n*lm-math.lgamma(n+1));cum+=pn;s+=pn*(1.0-x)**n
  return s+max(0.0,1.0-cum)*(1.0-x)**K_CAP
def eval_panel():
 raw=lzma.decompress(base64.b85decode(PANEL_B85),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA2,"dict_size":4096,"lc":1,"lp":2,"pb":2}])
 prows=[struct.unpack_from("<IHHHH",raw,12*i)for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr41=tf26=0;rs=[]
 for ci,(sg64,pr,pf26,fr,ff26)in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pfl=fr/DEN;pr_=Rc*pfl;gi=1.0-math.exp(-FAC*2.0*pr_);gi_a=1.0-math.exp(-FAC_ARCH*pr_);tr41+=fr;tf26+=ff26;rs.append(2.0*Rc)
  cl.append(json.dumps({"core":ci,"cohort":coh,"valid_w16":64,"sum_sg_64":sg64,"R_core":round(Rc,8),"pin_r41":pr,"pin_f26":pf26,"fl_r41":fr,"fl_f26":ff26,"fl_p":round(pfl,16),"prod_i":round(pr_,16),"g1_i":round(gi_a,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pr_));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=1.0-_etr((1.0-d99)*min(g1s))-8e-5
 ys=[min(x,BZ_CAP)for x in g1s];ym=sum(ys)/288.0;yv=sum((x-ym)**2 for x in ys)/287.0
 peb=1.0-_etr(max(0.0,ym-(math.sqrt(2.0*yv*l200/288.0)+7.0*BZ_CAP*l200/(3.0*287.0))))-8e-5
 cmin=min(1.0-_etr((1.0-d99c)*min(c))-8e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0)for i in range(3)for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf26/float(tr41),6),round(sum(rs)/288.0,6)
def _tail2q(sb,ti):
 global RCA,RCE,RW17
 o={};sv=(RCA,RCE,RW17)
 for fam,e in(("1q",0xA557D53A),("2q",0xA547D53A)):
  RW17=0x742C1F64;RCA=(0xBE7EF372-RW17)&M32;RCE=(e-RW17)&M32;g8=t8=fl=0
  for i in range(16):
   st=int.from_bytes(hashlib.sha256(sb+b"2q-tail-v1"+struct.pack(">QQ",ti,i)).digest()[:8],"big");u=[]
   for _ in range(6):st,z=r64(st);u.append(z&M32)
   L17,R17,ck,_=_core_from_u(u);a,b,c=_eval_out(sb,ti*100000+i,0,L17,R17,ck,8);g8+=a;t8+=b;fl+=c
  o["tail_g8_"+fam]=g8;o["tf"]=o.get("tf",0)+fl
 RCA,RCE,RW17=sv
 return o
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,peb,cmin,af,t90,f26r,rmean=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  ag8=at8=ad=rg8=rt8=rd=rc=rn=fl=0
  for sl in(0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-v1"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   L17,R17,ck,_=_arch_core(aid);g8,t8,f0=_eval_out(sb,ti,sl,L17,R17,ck,16);ad+=16;ag8+=g8;at8+=t8;fl+=f0
   c1,nc,rL,rR,rck=_rt_core(sb,ti,sl);rc+=c1;rn+=nc
   if not nc:
    g8,t8,f1=_eval_out(sb,ti,sl,rL,rR,rck,16);rd+=16;rg8+=g8;rt8+=t8;fl+=f1
  if ti==0:
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_1f":pos,"p_eb99_1f":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f26_given_41r":f26r,"R_mean":rmean,"a_g8":ag8,"r_g8":rg8,"r_nocore":rn,"fail_cnt":fl,"complete":1}
   tq=_tail2q(sb,ti);obs["fail_cnt"]+=tq.pop("tf");obs.update(tq)
  else:
   obs={"a_draws":ad,"a_g8":ag8,"a_tail8":at8,"r_cands":rc,"r_nocore":rn,"r_draws":rd,"r_g8":rg8,"r_tail8":rt8,"fail_cnt":fl,"complete":1}
   tq=_tail2q(sb,ti);obs["fail_cnt"]+=tq.pop("tf");obs.update(tq)
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r41_v6h_h6_panel] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
