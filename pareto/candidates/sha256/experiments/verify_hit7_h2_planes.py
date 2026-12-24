"""Hit7_EL8SWAP H2 4-plane z-tests + H7 48-pair avalanche."""
import base64,hashlib,json,lzma,math,struct,sys
M,DW9,DW11,DW12,F9T=0xFFFFFFFF,0xEEFFE000,0xEBFBC9A8,0xFFDFD000,0x06020000
D16=(0,0,0,0,0,0,0,0,0x80000000,DW9,0x80000000,DW11,DW12,0,0,0)
PL=(0,0x80000000,0x40000000,0xC0000000)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=struct.unpack('>39I',bytes.fromhex('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e'))
A4,A5,A6,A7=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960
E8,E9,E10,E11=0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100
W12,W13,W14,W15=0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
SB='070U)k+Y<@wO=&US!Cw((andCuyFXINOwLS=BQ81Uvnz(yTgV~e;}$e5gcKN+KkX~vp%fjX^LICld9{?eSC=>GsT(u#JMF-PilNUoOWp)h%Ze)28XE+DNJK93ACHUZhW?KfRxtcL|oVp{4n1QW}~JnYm~Q~F;iBz=p~qEm0eII;09PtKY^J*E+RG|57f-%-FaP&nyeY>ewK#K4B;_EQ!VE|ipH@3TWVh2-F%CFC0t^pw?y=0!Y%TXui|17VmTX!4~otL`>8gHtu^=7EcgIPwJ1`VOth{2(8mC^A6fjj+DBB`fV^3g%{q8?ye*0LO3Vfjt_9Ea`>C$1Wtpf{&c5hvPz}s74a~Cu?izR7IM!=f$0+Ci{snTQY<yyD`-$39aN2bCHfPF}eR{aN2*JTia(4hAHT)W_Jj2g7p3KtRh+t>@p_;q0r7$GNtpe!eiFeKG=WM$iOv|^HhaUBB|0MOkXcQ#0)+kGSf)C-E3B&=WqY&@N_>Ww!{wL?dVZBrCR}J;RI8q7`d_A4bMCv`|s|pFgM$qV+%46DI^VDstQIt+IO+-PeBotlhK@nLDz4{3hzA6M;VsC)xGZ@_77RB~E45+>*mH}2~e>-lA?MFKQQAJc_W3)Qxor;{UKH|nB##W|HtorRCt_Od6$myQ#Y@LL#`P=wH<kT6`)PdYynTrw<arY96<&hF&wpVENU(i4-4#>8om?)g`Jc^9Qq)*8Gai^Y@ILd_eEI4o&-<=&$6apYrkHHR|`%-DP5wFM#WfvM3v0nxa{}~X9W6wtGf5lCYYe<d!d@UzsRbfBMj2f*TIhJ!nh-1TP0%X(kP^!S)v7x>kF5YTFRv%b#V8d9QTkMDc5T2bA=AtpR&S7|0#ZH+!dJ849#qmHH3l~x<+;`CTbDMw8{rEp9!kGPOzp?Sxf>#;vAXN)F!1B*FG^Y!OX=NvZjs{JAux;@h;O~Z1;~lQT8a**cglqX~S<j11vD9nm8zKq<iq%n8c!ZQ+x`-!qP3|&H@uFm8+q^nj=c4nFES@>}TqDSuurXA^eA)y_g8Ai8g7x1N?1FiiD~llXYvcpcNUvxQV#Nv)kwA>j6J2+<-YDwQx(n^U%%!1R@b=aR>n_$7x!^w@$Gf&8@oA}L4|Ci4p%oF$@G&}W75ihDMTTWrY3+%>%oXq_FbbP-+|#9YA;>>V7LUTEwQ@hjJULVTJ7RJXhUpt~Db2(uX^(B~SV%jqd4|b4x7%gF1ujV3+x}@(h9(-@x_0-+6_4i1ieoI__x$(c`vZdZGydJdB+k+<n)evCHp>`T{2v~FtlD|a$UJPK4=BhJmevPe2p7A%Nb5+RuhrVz@ITc3qi5YkZ%f--Wcydnb?<P#F`o)lYWHn|w=vvsO1l$YT={bI35+SYAY-dxVfz!TuIspkSALvlu$wuNT46I<XeH!xE=92ZT2|xy^AW`|Wm!@Hh0uL9vqUFvc&Yt~N*3s@h6aOHK--88GTgxe6dx~Fp3I7OP9`BZD#y(a-sZ7H6nwD_wf6YB-hsU(>{l^`2&kdOW)g@pp<!5?&uzTJ#Ajz>cv6MBuFk&QB!son{bTFtZB$EN90jomJp0H7=L_YnHPfBBUc;>gY0t#QBLWp1<SO`;il~#^F4V@zI?5Y+WzPKp)Nw30fBIW)26YS-*Ouxs!mA93aTr#B^P>h;cM;OR;ugpHnYx{r)@(e3Rx5A)V~!){7XR9J(=IE5RPEtK-kkA0gWW6!MqGApHvy!m&#4$;Ks_PD`_Y;l-ZG=yI+XWqeVR}y<+yA!Db!>uWlvXxq~o|G2iUyR`{1M+2jeF=X~Xg7NoS6ZlpkAW-_#DEsXDscoA$N#+EXZ(lLMoBg~TSp_~Xbru-h_)o{iOlU7*~~muOJ>2)&nJdmC8TGxh5~(g<q@_<o%oz+PabS*HJkm@kaayY|RniC5GZG7E7~ZpuItx+2yrxLUieCTuP7iVzfenk>{NS{NBIk_#qtqK?~g9WSS#V#IjDmmp~!#K7s?4xQe{G7O>8N~}XIvdUXd?Q7OP3h4)kv=<~b+~?G4nj`5*Fys32d<-0G@^mnIxe1Pug_=d~3<xQJi94WhbnX#o+HUImNi~KM-!+`R^fobtxs*}kJw8HfG?|L%v*R!*|H+!3OZrSXg-dmOZA=Q0>PbUGbmtLiHU=WvykEGd7fAEL%^<8-MSZ1LA7QX=E^g0uo&PWhZe5>P4RK%zr4sK1)9ynSmG_K!@l?=GA{g*n@>aIz3G2gF?rF&(G{4hvrY36!wx-FGedF!+CqfzfGTLq&d-3V6Nyx8njGJxDl(@BYAl^}b15wV)bit-Y^BTg3JGida_GbO)!6tEqsvpxVuYdpG)<a|'
_D=lzma.decompress(base64.b85decode(SB),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}])
W8F=struct.unpack_from("<8I",_D,0)
CTXS=(struct.unpack_from("<16I",_D,32),struct.unpack_from("<16I",_D,96))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f9=lambda w:((s0((w+DW9)&M)-s0(w))&M)==F9T
def e39(m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 return w
def r39(cv,m):
 w=e39(m);a,b,c,d,e,f,g,h=cv;o={}
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
  if r in(18,19,20,22,38):o[r]=(a,e)
 return o,[(cv[i]+z)&M for i,z in enumerate((a,b,c,d,e,f,g,h))]
def rec(cv,a0,a1,a2,a3):
 e0=(a0+cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;e1=(a1+cv[2]-S0(a0)-mj(a0,cv[0],cv[1]))&M
 e2=(a2+cv[1]-S0(a1)-mj(a1,a0,cv[0]))&M;e3=(a3+cv[0]-S0(a2)-mj(a2,a1,a0))&M
 e4=(A4+a0-S0(a3)-mj(a3,a2,a1))&M;e5=(A5+a1-S0(A4)-mj(A4,a3,a2))&M
 e6=(A6+a2-S0(A5)-mj(A5,A4,a3))&M;e7=(A7+a3-S0(A6)-mj(A6,A5,A4))&M
 av=(cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7);ev=(cv[7],cv[6],cv[5],cv[4],e0,e1,e2,e3,e4,e5,e6,e7,E8,E9,E10,E11)
 return r39(cv,[(ev[r+4]-av[r]-ev[r]-S1(ev[r+3])-ch(ev[r+3],ev[r+2],ev[r+1])-K[r])&M for r in range(12)]+[W12,W13,W14,W15])[0]
def pc(x,y):
 n=len(x);mx=sum(x)/n;my=sum(y)/n;vx=sum((a-mx)**2 for a in x);vy=sum((b-my)**2 for b in y)
 return 0.0 if not vx or not vy else sum((a-mx)*(b-my)for a,b in zip(x,y))/math.sqrt(vx*vy)
def t0():
 tw={(0x76fa8983+(m3<<12)+(0x20000 if d1 else 0)+(0x800000 if d2 else 0)-(0x2000000 if d3 else 0)-(0x70000000 if dt else 0))&0x7fffffff for m3 in range(3)for d1 in(0,1)for d2 in(0,1)for d3 in(0,1)for dt in(0,1)}
 tw_ok=int(len(tw)==48 and all((f&0x7fffffff)in tw for f in W8F))
 lo5=int(all((((0x76fa8983^p)+S0(0x76fa8983^p))&31)==((0x76fa8983+S0(0x76fa8983))&31)and(((0x76fa8983^p)+S1(0x76fa8983^p))&31)==((0x76fa8983+S1(0x76fa8983))&31)for p in PL))
 el8=int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0 and((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0)
 n=512;hs2=hu2=hs3=hu3=ex=0;tr=hashlib.shake_256(b"h930_h2_t0_tr").digest(n*1024);ct=hashlib.shake_256(b"h930_h2_t0_ct").digest(n*1024);tp=cp=0
 for q in range(n):
  pm=PL[q&3];ws=wu=None
  for _ in range(2048):
   if tp+6>len(tr):break
   i9=int.from_bytes(tr[tp:tp+2],"big")&511;uv=int.from_bytes(tr[tp+2:tp+6],"big");tp+=6
   c=((0x3ffe3c0f|(((i9>>6)&7)<<4)|((i9&7)<<7)|(((i9>>3)&7)<<14)^pm)-s0(uv))&M
   if f9(c):ws=c;break
  for _ in range(2048):
   if cp+4>len(ct):break
   c=int.from_bytes(ct[cp:cp+4],"big");cp+=4
   if f9(c):wu=c;break
  if ws is None or wu is None:ex+=1;continue
  b=CTXS[q&1]
  for tg,wv in((0,ws),(1,wu)):
   mL=list(b);mL[9]=wv;mL[0]=(mL[0]-(wv-b[9]))&M;mR=[(mL[i]+D16[i])&M for i in range(16)]
   wL,wR=e39(mL),e39(mR);e2=((wR[26]-wL[26])&M)==0x80000000;e3=e2 and all(((wR[i]-wL[i])&M)==0 for i in range(27,39))
   if e2:
    if tg:hu2+=1
    else:hs2+=1
   if e3:
    if tg:hu3+=1
    else:hs3+=1
 def zc(a,b):
  ps,pu=a/n,b/n;pp=(a+b)/(2*n);se=(2*pp*(1-pp)/n)**0.5 if 0<pp<1 else 1.0;su=(ps*(1-ps)/n+pu*(1-pu)/n)**0.5
  return(ps-pu)/se,(ps-pu)-2.575829*su
 z2,c2=zc(hs2,hu2);z3,c3=zc(hs3,hu3);h2ok=int(ex==0 and abs(z2)<2.58 and c2>-0.10 and abs(z3)<2.58 and c3>-0.05)
 raw=_D[160:];ns=len(raw)//52
 ps=[(rec(list(u[:8]),u[8],u[9],u[10],u[11]),rec(list(u[:8]),u[8],u[9],u[10],u[12]))for u in(struct.unpack_from("<13I",raw,52*i)for i in range(ns))]
 hd={};rm={}
 for r in(18,19,20,22,38):
  hd[r]=round(sum(((a[r][0]^b[r][0]).bit_count()+(a[r][1]^b[r][1]).bit_count())for a,b in ps)/ns,3)
  rm[r]=round(math.sqrt(sum(v*v for v in(pc([(a[r][k]>>p)&1 for a,b in ps],[(b[r][k]>>p)&1 for a,b in ps])for k in(0,1)for p in range(32)))/64),4)
 bc=int(len({tuple(r39(IV,[i]+[0]*15)[1])for i in range(64)})<64)
 return{"f0_48twin_ok":tw_ok,"lo5_4plane_ok":lo5,"el8_w12_inv_ok":el8,"h2_z_e2":round(z2,4),"h2_ci_e2":round(c2,4),"h2_z_e3":round(z3,4),"h2_ci_e3":round(c3,4),"h2_stat_ok":h2ok,"sib_n":ns,"sib_hd_r18":hd[18],"sib_hd_r20":hd[20],"sib_hd_r38":hd[38],"sib_rmsr_r18":rm[18],"sib_rmsr_r20":rm[20],"b0_cv_colls":bc,"all_trial0_ok":int(tw_ok and lo5 and el8 and h2ok and ns==48 and hd[18]<26 and hd[20]>30 and rm[20]<rm[18]*0.5 and bc==0)}
def tn(sd):
 sb=bytes.fromhex(sd);raw=hashlib.shake_256(sb).digest(96);ws=[int.from_bytes(raw[4*i:4*i+4],"big")for i in range(24)]
 x=ws[0];lo5=int(all((((x^p)+S0(x^p))&31)==((x+S0(x))&31)and(((x^p)+S1(x^p))&31)==((x+S1(x))&31)for p in PL))
 tr=hashlib.shake_256(b"h930_t:"+sb).digest(20480);ct=hashlib.shake_256(b"h930_c:"+sb).digest(20480);tp=cp=0;e1=1;se2=ue2=se3=ue3=ex=0
 for q in range(4):
  pm=PL[q];a=b=None
  for _ in range(1024):
   if tp+6>len(tr):break
   i9=int.from_bytes(tr[tp:tp+2],"big")&511;uv=int.from_bytes(tr[tp+2:tp+6],"big");tp+=6
   c=((0x3ffe3c0f|(((i9>>6)&7)<<4)|((i9&7)<<7)|(((i9>>3)&7)<<14)^pm)-s0(uv))&M
   if f9(c):a=c;break
  for _ in range(1024):
   if cp+4>len(ct):break
   c=int.from_bytes(ct[cp:cp+4],"big");cp+=4
   if f9(c):b=c;break
  if a is None or b is None:ex+=1;continue
  bx=CTXS[q&1]
  for tg,wv in((0,a),(1,b)):
   mL=list(bx);mL[9]=wv;mL[0]=(mL[0]-(wv-bx[9]))&M;mR=[(mL[i]+D16[i])&M for i in range(16)]
   wL,wR=e39(mL),e39(mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
   g1=all(dw[i]==0 for i in range(18,24))and dw[24]==F9T and dw[25]==0
   if not g1:e1=0
   g2=g1 and dw[26]==0x80000000;g3=g2 and all(dw[i]==0 for i in range(27,39))
   if g2:
    if tg:ue2+=1
    else:se2+=1
   if g3:
    if tg:ue3+=1
    else:se3+=1
 bm=ws[:16];cvs=[r39(IV,bm[:15]+[(bm[15]+j)&M])[1]for j in range(8)];bc=int(len({tuple(z)for z in cvs})<8)
 hm=sum((cvs[i][k]^cvs[j][k]).bit_count()for i in range(8)for j in range(i+1,8)for k in range(8))/28.0
 oa=r39(IV,bm[:15]+[ws[16]])[0];ob=r39(IV,bm[:15]+[ws[16]^0x100])[0];sh=lambda r:(oa[r][0]^ob[r][0]).bit_count()+(oa[r][1]^ob[r][1]).bit_count()
 return{"lo5_4plane_ok":lo5,"h2_e1_sched_ok":e1,"h2_rej_ex":ex,"h2_struct_e2":se2,"h2_unif_e2":ue2,"h2_struct_e3":se3,"h2_unif_e3":ue3,"b0_colls":bc,"b0_mean_hd":round(hm,2),"pert_hd_r18":sh(18),"pert_hd_r38":sh(38)}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0()if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
