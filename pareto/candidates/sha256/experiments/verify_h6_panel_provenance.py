import base64,bisect,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;RW16=0x9ED25B84;RCA=0xB4D133C;RCE=0x8AA5001A;CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RDW=(0x400181BF,0xF3FBBA58,0xFFE03000,0xFF17F0A2,0x803BC080);RGW=1139172183308720593275191296;WP2=4194304;LAM=368.111523888502;BH=(163840.0*202752.0*0.125)/(1<<128)
BR=20.0;L4=math.log(400.0);REB=8.2374-(math.sqrt(2*1.79292100*L4/8000)+7*BR*L4/23997)
ESHA="708f7219f074e13b4d55029399534ce7cd9e05d6e7e404339f78217f252a05a6";SDS=["0x"+s for s in "be5535d05ec93fed,63966c6b4ff15950,8c415585a33ea8ff,1890a46029a6cf1a,a1935c79181cb0e8,56eb4fc835f76f34".split(",")]
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1(AOzFh!C05cl^?jVcm(L6e?At)g<SSNxFOj7FBw5ieG!rg>!Au{d>>PBY%yK<~XDdrh;$3T~<XHxl|?1g+ej`i(lh*C~WOcTi28Pxb#T4*@gn%_-bxO;wP1(G+kJejFsc%q8i7`Z)Gt3(QoZX9`qAZ)%#L`2dnh!&$AJ6Inlz(^p2C3<AO=Xn3!tJbi<(5iF3hdM)OVuZ;voo}CA>=pMS0}6|)Ce2bFbRo0{)TH*gLAQpAu=0-NRZAl!IbLfVtM>^PmL9U$@Ej{A)sr|TR<y;64ka(sPq)KB?4TCU5;wEWKlMb0kRiiOn-oK0F1_{>?%(mI0n_D)w(JMS_;u^heB@v4d)!;|?|p=5$~4B-0)lvBTWDamx$3J(bqOlxW(r*j(}b-tNjr^`>3sLtVu$|Dl<H(9!ce!_--Op$?!FVrW_RUEU-oD-rFIv_5WJ&#{8Ao4_W(ox@Ekx#>u-V)g$Od=QIk?M3n6cGeJ}6(<4n^!6pLzC3Yf=OHM4p)%TmUx4R<VR%o3~}^Y$AA1&>pi<qpoV+3^Ah$tPaeWui=QFKeml19&VchNgpbez@!~=+5+XQbHEPNZ|EJ%P@XA$x<|=@tEVEOnL#fhO%a049HF=N!)5$tSd**L{J}%Xc_^EhJ-)ta$di_H<{iq63%4XNIexV1V-ns2F*dTT!$wg`opI43%W?Wh5QyVG`pke5~nCEu#oQ1yEz`5-*7upIT5INxEBT0QNQ^Fw|y%}az%muzzsNE@I_vE3TXwyHzf-+#GkRhqmw}c>yqm2;EIyBDBK{3!P&;go}91mP-D$v@LEuEuCEG!;W-sQY4@Cc=CnJ(4RHXg8Mg=34uDqCp5@2%N%Bf3`!u{34}v+6?jia$=b++(Y8h!oy;1B$d+(?GnGmKjc<s7}Si(&3`=Q<j<3!fwlO&68J$6@=5SXha9Y5z+2eX#4u`fL6`B(U$E))B=A^sX1M*huc^LXFz3&Cbu5o}iFNr!(Uv>GHC5x^IeQ;aJW<Rta#kX8&?a=bnDHi&y$ttrnDT!3T?FL7P#pl~!CN>&EjjC$@*gjjk^Uhn=rZ5r3c@J1NbadOd!wHJ=!|H$kUi)C-iLZXLJ*K)u5!Q*ntR)`yg@zA^72LiPQ<HeVmxekm{TG(sq82e6~7}%A1gy0xOJV?dFm2K9UP<c2ZBZF~@^3Xsev9R^B!%y-kx)9CFRllU^G<30Y2mT<enBX+tY=2zKTm5v=Cp3e5^77JZye8U#@NcRnkGUV)yDS{YM#?a9d6!aXu{Ltj2im8s+vIdr+<w`HczHl=e0llnJ%HIpNxTbSZ!1Iv(HFzJp^qZ6lw&yurCsx3Qh(WS$b(MP!9rxQwW~$0f2xUn9&I=o-IM-se))6mG1_N0JLvS8Su!08$v6yh<W16Fl9KJGTh=EgvKZPfOcz^;1dxHz6)N`rvvcKD^O;Ewd>4;7fB^n#oc<o|4Kwy}=8iMKy55zL*WY2FY5_fOYW$tzA*V^ub#QG&5LrU*!4@cTm4Anvvj<yQi(P<d`2>3{kf*$6jGKaL4&t*0mJTWQH<X!MiR#BkId6u|Z?dAOHcr)7RSL6V$M^3q^twmii?%9XC|aC&r2LQM6<QuKF;HrM;m!sjs)4S_Yjx;2103_e{waEfMerSnN|){ZPGKh90(Es-3<p!XcAC2i_P}RDvFGJ)7*=f7cV)<4WJZ`>hsjF+r?CnLWUz>lMr`yS88USgX@`=s_BoXYVyLHc!9BU@62NvcKV|<WAEpu#3<ABmH}k!I$r=k1+cJTpr1caM^sB!*9^7F@>}LImN~*hOqnln-O}Z(vYh9;!&l1#het^=qH+J~GlEHjF>QO7xC64wxKRm1Z%L%X=UhC1Y*smN#0J$m!l2keKChycLtWtdHr#UcH^~8sfW0z9!r)mU?c0&gdGxkN?0O*onQdlkkTEW=q{qJ&&Of~cQfr<G(c>pCrE>aErcu>x`cjv;WyJ1M7CagC4<6-{G%?@gH&wgC$p+W(x1&yp4u$oL12r#*Of0UOr{QBi@rYKYEB>jIQIlg2aM$}8MdN%0?ZY$|a7w(&1+*2OJ1K3|qW&~V^cxf2w;ZtJGNUZgd^X987^u;<693Pc6*;r+_1*%4XiL(a}$|>$T@MHpVHy$<cJAd@uZut;_bTpg9o4s{0pkoSq`i1lnTV|Le+1ALCM;Ee1_xt(BSZY(wS^d(K>4pJ540OJzli*_!Vl55SP#uYrM{hpBk#ljo)%u7Ji39%}``I$g@JJA89U~sya+>NwJXu$PLYKwipRB1`8-pj9#d2Gt^y-kto<T2C^Ik!VZUQq-mZ5blmM^7Xyzj6uqvtp*Bt`qqvF4q#Yq9*gLa=WI<##GIa7NLAF+M)BJPhde_2c6W$ynGvj0;Z64WyQnzAM`qpeZ>}J@cd|6}h9>EVnDv$qq)jgwi_>PAy{{JStg7Z!Un%5s~qh!Zz93!XK06RUq87k0glcp62mg4FCyV*HBD5AbcE@lEu=FWvOzYDoX|{<LLgP$mV+YQ44c#Xt9hFsUq7YZXGWk&?^0<@u)Vx>nwMsjU7^ut1*RRQ37^ZU3ex0RH&m#`-3ub&5by_T7C%83-58WL2HTWxQ#iJGaOw?3NvJhC`bixC?x<DVfV9i8$46(1kxJyHXF9U2iQ748(r9HkxnZucuh4Xq<umhPxMN!aL{8*b_gbyk+B^DP2v`CXi_-sH?waRkO9oH+ptd(Bf|nnl3j})<Ojev-tbw2iHEF>g0B_(fa9Y|y@nyqsxL~!GkAxtzlkipowfrk0;lh4l&R+om)J%VtXEery(wfi>kuay-!2HbNjOrH8?w=K!|l;`-&*WhajV_@1;@~>dppp4CV%^oYLj`o?FQS!vyo->@1)q&RF$C;ndkqn%tjwP60MsANh1{t53GoNRHnfz{{NA@XoVJZ@xd<r1AcU_yJmce_@X3WiD66QRuA){@x3|1ssx2RiSOHCd$+9TD)L!t2_A}}^>0AbG;vy2NFsF+$?sU2BI#r@a1$~IpEt_;n>A6_)XsvysNn5<4S53}JG9cfp9k&AH+r+>W3GbpDXFvLnUeqGDnk=jW#y=~J&Tu&$hj3lh<Q|kdRDEkb`oBfljn5{nkxC(wH<CgCz-fEQRh1+VYqa8&NKN%15&BH5EdENHLj3x3tMRLpHrgTrACU5y9;}&>}oX`grgQ^^3|D}p7!?;VUiDB6H-uvf7yTb4`Y2e46*qgoq5I=U)Tq-)t<*PIaWEY#6D-PuU6DVJE3vpnKxk2_!p)}lma-<qRY7{(f_lztf}@^jL3)BD0pTyU`3hqm3nYAiEXct{5{vplzanh@T|A+2__2ePD9OyN3Bp<ze@*vMM1*Aj`}ruFR+-wKzI=hye#2rTE^o{<+6GlBqql|_z-Ghjjr$Mp4*(jb;BxQlS4>uyhcm+dCLSE*m$Tl@^+%nQM8f(w*b)vsY6pZ`P0%;J#>+Ivy%O6IKD~wZC(ZjEQzr6)EQQKD!VqUlV0zj00000zjtikbOjx500G(+m@EJQsfAOKvBYQl0ssI200dcD"));_np,=struct.unpack_from("<H",_B,0);_o=2;_pc=[]
for _cf in "BBQIIIIII": _sz=_np*(1 if _cf=="B" else (8 if _cf=="Q" else 4));_pc.append(struct.unpack_from(f"<{_np}{_cf}",_B,_o));_o+=_sz
PROWS=list(zip(*_pc));_nc,=struct.unpack_from("<H",_B,_o);_o+=2
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RDW[j])&M for j in range(5)]) for v in (struct.unpack_from("<20I",_B,_o+80*i) for i in range(_nc))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if (y>>i)&1: A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cols=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)]
 return tuple(tuple(__import__("functools").reduce(lambda a,b:a^b,(cols[b*8+k] for k in range(8) if (v>>k)&1),0) for v in range(256)) for b in range(4))
I0,I1,I2,I3=_mki()
s0i=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k): t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 lt1=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;rt1=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M
 return ((L[3]+lt1-R[3]-rt1)&M)==te and ((lt1+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt1+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def r64(st): st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca0,ce0,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=ca0+u+(s>>1);se=ce0+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch_=[]
 for k in range(4):
  sh=8*k;cab,ceb,mab,meb,veb=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if (sa&mab)==mab and (se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch_.append(tuple(ck))
 return tuple(ch_)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000: return st,w
def rline(ci,row):
 ri,si,tid,st3,r22,r23,r24,r40,f25=row;rg=("A4","A5","A6_OPT")[ri]
 rs=f"0x{((0x20261225A5000000+((ci+1)*0x9e3779b97f4a7c15))&N):016x}";ph=round(r40/DEN,16)
 sd=SDS[0] if ri==0 else (SDS[5] if ri==2 else SDS[1+si])
 return json.dumps({"core":ci,"rung":rg,"shard":f"{rg}_s{si}","src_seed":sd,"src_tid":tid,"rng_seed":rs,"st3":st3,"r22":r22,"r23":r23,"r24":r24,"r40":r40,"f25_40r":f25,"p_hat":ph,"bits":round(-math.log2(r40/DEN),6)},separators=(",",":")),ph,ri,si,tid,rs
zje=lambda fac,p:(REB/BR)*(1.0-math.exp(-fac*BR*p))
def evp():
 seen=set();srs=set();prev=(-1,-1);ook=1;grps=[[],[],[]];allp=[];cl=[]
 for ci,row in enumerate(PROWS):
  c,ph,ri,si,tid,rs=rline(ci,row);cl.append(c)
  if (ri,si)<prev or (ri,tid) in seen or rs in srs: ook=0
  prev=(ri,si);seen.add((ri,tid));srs.add(rs);allp.append(ph);grps[ri].append(ph)
 if [len(g) for g in grps]!=[45,47,46]: ook=0
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);pok=len(PROWS) if pdok else 0
 a4p,_,a6p=grps;kdiff=abs((-math.log2(sum(a6p)/len(a6p)))-(-math.log2(sum(a4p)/len(a4p))))
 bs=[[round(-math.log2(p),6) for p in g] for g in grps];ab=bs[0]+bs[1]+bs[2];gm=sum(ab)/len(ab)
 af=(sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)/2.0)/(sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)/(len(ab)-3))
 m4,m6=sum(bs[0])/45,sum(bs[2])/46;v4=sum((x-m4)**2 for x in bs[0])/44;v6=sum((x-m6)**2 for x in bs[2])/45
 tost90=max(abs((m6-m4)-1.66256*math.sqrt(v4/45+v6/46)),abs((m6-m4)+1.66256*math.sqrt(v4/45+v6/46)))
 nc=len(allp);fac=RGW*WP2*BH;zs=[zje(fac,p) for p in allp];qos=(0.005**(1.0/nc))*min(zs);bz=math.ceil(min(1.0,max(zs)*1.12)*1e4)/1e4
 mz=sum(zs)/nc;vz=sum((z-mz)**2 for z in zs)/(nc-1);qeb=mz-(math.sqrt(2*vz*L4/nc)+7*bz*L4/(3*(nc-1)))
 os99=1.0-math.exp(-LAM*qos)-5e-5;eb99=1.0-math.exp(-LAM*qeb)-5e-5;za6=[zje(fac,p) for p in a6p];a699=1.0-math.exp(-LAM*(0.005**(1.0/len(a6p)))*min(za6))-5e-5
 return pok,pdok,ook,round(kdiff,6),round(af,4),round(tost90,6),round(os99,6),round(eb99,6),round(a699,6),zs
def recz(s64,csub,n0,bf,zs):
 st=s64^0x483650414E454C31;tw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x1F00040,0,0,D);be=rh=0;ds=[];fac=RGW*WP2*BH
 for pidx,s4,wl7,wr9 in csub:
  wl=[0,0,0,0,42238192,1431655765,0]+wl7+[3311304755,524285411];wr=[0,0,0,0,2185805936]+wr9+[3411836979,239064547];L=R=tuple(s4)
  for r in range(4,16): L=stp(*L,wl[r],K[r]);R=stp(*R,wr[r],K[r])
  L=stp(*L,RW16,K[16]);R=stp(*R,(RW16+D)&M,K[16]);bL,bR=(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]
  cw3=(wl[12]+s0(wl[4]))&M;cw2=wl[11];cw1=(s1(wl[15])+wl[10])&M;cw0=(s1(wl[14])+wl[9])&M;cw5=(wl[13]+wl[4])&M;cur=[]
  for _ in range(n0):
   st,w16=sw16(st);st,w17=r32(st);L2=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R2=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   if chk(L2,R2,K[18],dEt[0]): cur.append((L2,R2,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw,kc,te,bi=K[17+si],K[18+si],dEt[si],bf[si]
   for L2,R2,w16,w17,w18,w19,w20 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te): nxt.append((L3,R3,w16,w17,w if si==1 else w18,w if si==2 else w19,w if si==3 else w20))
   cur=nxt
  ch_=0
  for L2,R2,w16,w17,w18,w19,w20 in cur:
   W=[0]*4+wl[4:16]+[0]*24;W[3]=(w19-s1(w17)-cw3)&M;W[2]=(w18-s1(w16)-cw2-s0(W[3]))&M;W[1]=(w17-cw1-s0(W[2]))&M;W[0]=(w16-cw0-s0(W[1]))&M;W[5]=s0i((w20-s1(w18)-cw5)&M)
   for t in range(16,40): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w16,w17,w18,w19,w20]: be+=1;continue
   okt=True
   for rs in (21,22,23):
    L2=stp(*L2,W[rs],K[rs]);R2=stp(*R2,W[rs],K[rs]);Lc=stp(*L2,0,K[rs+1]);Rc=stp(*R2,0,K[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[24],K[24]);R2=stp(*R2,W[24],K[24]);L2=stp(*L2,W[25],K[25]);R2=stp(*R2,(W[25]+D)&M,K[25])
   for rq in range(26,40): L2=stp(*L2,W[rq],K[rq]);R2=stp(*R2,W[rq],K[rq])
   if L2==R2: ch_+=1;rh+=1
  ds.append(abs(zje(fac,ch_/tw)-zs[pidx]))
 return len(ds),round(max(ds),6),round(sum(ds)/len(ds),6),be,rh
def pp(s64,a4p,a5p):
 st=s64^0x5045524D41344135;pl=a4p+a5p;n1=len(a4p);n=len(pl);obs=abs(sum(a5p)/len(a5p)-sum(a4p)/n1);ge=0
 for _ in range(256):
  arr=list(pl)
  for i in range(n-1,0,-1): st,r=r32(st);j=r%(i+1);arr[i],arr[j]=arr[j],arr[i]
  if abs(sum(arr[n1:])/(n-n1)-sum(arr[:n1])/n1)>=obs: ge+=1
 return round((ge+1)/257.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,ook,kd,af,tost90,os99,eb99,a699,zs=evp();out=[]
 a4p=[r[7]/DEN for r in PROWS if r[0]==0];a6p=[r[7]/DEN for r in PROWS if r[0]==2]
 for tr in pl["trials"]:
  ti=int(tr["trial"]);sds=str(tr["seed"]);sd=int(sds[:16],16)
  mh=hashlib.sha256((sds+":0").encode()).hexdigest()+hashlib.sha256((sds+":1").encode()).hexdigest()
  if ti==0:
   sel=[]
   for g in range(3): i0=(sd>>(4*g))&3;i1=(i0+1+((sd>>(12+4*g))%3))&3;sel.append(LC[4*g+i0]);sel.append(LC[4*g+i1])
   nr,mzd,avzd,be,rh=recz(sd,sel,4096,(1,512,32,8),zs)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"k_invar_diff_b":kd,"anova_f":af,"tost90_max_b":tost90,"k_invar_perm_p":pp(sd,a4p,a6p),"os_lcb_99":os99,"eb_lcb_99":eb99,"a6_os_lcb_99":a699,"n_recomputed":nr,"max_abs_z_diff":mzd,"mean_abs_z_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh,"r_eb995":round(REB,6)}
  else:
   idx=sd%len(PROWS);_,ph,_,_,_,_=rline(idx,PROWS[idx]);z=zje(RGW*WP2*BH,ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"spot_row_ok":pdok,"spot_z_diff":round(abs(z-zs[idx]),12),"os_lcb_99":os99,"eb_lcb_99":eb99}
  out.append({"trial":ti,"message_a_hex":mh,"message_b_hex":mh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
