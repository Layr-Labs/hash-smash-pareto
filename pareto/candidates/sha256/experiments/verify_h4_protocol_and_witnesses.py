import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
IM=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
CA,CE,W6,W5,W4_,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D5,D4_,D3,D2,D1,D0,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
XA,ME,VE,M9,A1,A2,M0,E1,E2,N9,DE=0xA2140240,0x200C2000,0x20040000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
G0,V0,G2,V2,G4=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
ES="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";XX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1fv*BV7OjBWq<;{4bwa>@w=;ohw9w8}_dlv$muvfZ527W$%DO$<UZg+&tC;pZxv@wBySm$RZJp&0O#&sfS%9LK?4Udt|d5a7v1BVI`{|C(_Ck?7+kK5%wgiPklwQyoHjNTnrKD2P%`cMj#VmiN|v5OrbciCd@ipsGa|^NdMV1$AcfU<7}%TY)l<UBicz5bi#cUjX)LcBT!)>fh=+?shnvPPv3e$uw7E0Xx8)~-eQf_c&6TB$LNyZ=0MudA0{+QNBoqaV$wLpUPu=v5iLlaGXUl^WWixYD#YADVZ#@X4kpQkdEW3DwU(QNp*Sc`2;(}RpiFgs+y|yv{~%?+zbv~~XMI-?y*fbypLvK1n}4n!(7#NOCeTW2td2ySM+m<{?jv!+=1b}pL(m!S)vpo<6|s@W--A55hyUls1{wY!r*tGmV@OBnFwD)!Av0Ba9_YG-+Ys<uhi(z<C~LDMcev^DqwYavq?`}L*E-w|U;<n4%}EiVYM8wNvXj{ghj~F~ta}%5@5fnR&1N3WBf(Ey@4eOA34?*&?px@#cHN*0N7-m2XxLrh(H1N2QtNCt-B+9y$IEj>3Dv#u<7~|^sd%-RK%wMj5OTHn!)`4BQ?~~m26n<H<C%RV!tC)$0pB|j6qDBcLsYUzl?nD32GxlV)hvkQmyyQP1+k@|)k@DZ6s2V>?b6;6YFDn1U7u5ljze)-sII{RFk{>D3t)Xf>M<}7w@TJv*u)k|ZCYrPmIrhGrxThbH$-m6jTGh0o{#(fF`n^O9QILAyLr33yjy2u;BPOYQw5uutnH2Z);s#3%2qJ8&zqS|w$_@!<K&`fQqno%I?GRUVw<T`AkD!~8!K>b7S;i{Ay}DY_Z`~T1f!c9LXUNE5E&GA56r{8;Eii%!#FPAP*hK<;?JLA*$n&^4gb`=fBL*40$Uyk?uklJKk_LC$uGR3jb(kt`0OVtxU{%v;+5U1)kL$U-{&%apu3Z-;=h$wg^9f-Vj%8we9jD2a%)TPAJni3&E6pzL7F_PQUJVBiJO<I&>rTXBoJeDa;v5trd8D8M;Dfi2q}|110?xCMR>l)tY(3P_Fp<EcXLaprq-^5zBd1AyQI>>!R0*f_g@R#Ff}DE_pp{I7g;(Thu7{r-yIR^rsMwCZyN&DDu#q@6hn8*l9Qudqwl@~W}W#bTc`q?cP@=V5@rlC4Q2XT!$b~@AY?d1`J)XRYn;jeP&<qkdBJyn>d6Hr2qo;R+T8*xgJDVaS4%gw^{UA_&ir)q{*K2g&XY1&^C>9Z==W>+xsco8t_eyb_9Q~1S^r5<bAD_a6PjRCHb-YCAau^*mmOa*GhH2{Zs>Qa6F#lXZp>OTEVYOtq16Wh_IM069E8VO&x?Hy3svtjAeM$<!8cxE7J}fM{x3fd-3sAdZ2MPe;|+$(+J$HXqYmQxW<Y0LiI-Gj=fz)r{Ef{^s`aSY@`e#0e>vL~rE&vx6U1nCb>&g_z1ft4RgvC4y;b$#K*xUoq3pZ<%GZRKe@V{V=2($l%G$xh+59eZ6ZgfQlKxA75sJcvLn@hwzIwM%jHs*Fc%;SmmLZ57S1F!?oP3sa5kG3bAnums)?X<@w3PSz)wJ7n{Jailo$+P@*eexv^`NBHCm!X^6)${Nb>P$bKt1vf^N!*$p9l;oE#f4017qD2qC#Ds4@s1I&7jIu9B~TzPO2%k#(I76$yJ2ts>UkIBzHGuK!wd*kHb&rJuiY^U(zT2QBJjU;yETZUNO8P$Ngo&08*1*>~__fdxmB~*VB1W(6S=jLhbE9kNd_+o0ftHJ|KIg2-VFcJA5(^;D4xnTg4yy$q};;V<cpDn?ix`KJ()LdMS4!-<In}LyvLFeHE5ij?Zd@$^Bj{Vve4t95>xA!w8tN@2GxFxPL)qzRwvK7pndkxnpPRg`avXuzN*xQ9hS&5NH#oP6KKl>$}Y1F?u!XS0BHk6^*jlj08xD=gYI{6TpQlSV5n$G?~;e!g!7_v7<RMOl*1tjSZJB0Ay_=jcFLf@_xcaYVN-w7qdunj@-5xAsdnJlKLm<WtO>cDqxerO?ViyKAqU|;xO`H$LM{Ff0GG4!UB7!qAgGcirTevR)UGKcjIrUOlO_b3Rj_W5jocPbd&byLB_&FMQF2=yJwPL`oT_nx4=fAk(^dNFn^Q@<5z^%UgbD)j-co9dyNJ-vN2SuD}+yAKT@db;KmM8;THDS-t`Y+j8E}M6#>gaka6g^vq>URSR#$svW(tqyNt^2?Ryp-AmPeUpUSPNcp~njNDZn%AZ_|~il_@HlO+G5UGEi|1Ar!~)m|_1_}(RQXIHnmeHv)`H8i+}Ap@0@|MI_5eex{j$hXYQAN&3`OzgxLd+2NtxaRU-SN6QV%dpi#6r(@J;A(pshw@XfBL~FNE$}-t7`6ylakw!qY3NDD=vO$hI$#t(>7szMkrS{`WD)BV*<-^%mk2PP+yltJHI<&-+WL8Zgjwt_MJIwvzp}iw@!dzO0T}jV^hw;+j70IxvfI8jghSv#?%;}h!guF($j5DZdAY8|K(pUMBsg2+l_a$*PblW=@f86x$h_XTvTAO%a8#RIS!fw-(J*&^&i$?_33hVd^;dCd-7cev#5=gMs>q^sknQcM9+r>Z)9Q)NAYrH|(iT_NNqar7vCmZJa`Q#^kd$o~^#A|>ud9J`man(-00F-c$|e8+&(;}jvBYQl0ssI200dcD"));nw=_B[0];o=1;RW=(D9,D0,D1,D2,D3);R3=range(32);H=hashlib.sha256;U=struct.unpack_from
PW=[(v[:8],(0,)*4+(W4,1431655765,0)+v[8:15]+(W4_,W5),(0,)*4+((W4+D4)&M,)+v[15:19]+tuple((v[10+j]+RW[j])&M for j in range(5))+((W4_+D4_)&M,(W5+D5)&M)) for v in (U("<19I",_B,o+76*i) for i in range(nw))];o+=76*nw
ns=_B[o];o+=1;sc=[]
for cf in "BBQQQQQQQQQQQQQQQQBB":sz=ns*(8 if cf=="Q" else 1);sc.append(U(f"<{ns}{cf}",_B,o));o+=sz
SH=list(zip(*sc));_D=json.loads(_B[o:].decode());XR,RS=_D["e"],_D["r"]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c);d0=lambda w,d:(s0((w+d)&M)-s0(w))&M
def sm(x):z=(x+0x9E3779B97F4A7C15)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return(z^(z>>31))&N
def st(s,w,k):a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(A,E,w,k):t=(A[3]-S0(A[2])-MJ(A[2],A[1],A[0]))&M;A.insert(0,(E[3]-t)&M);E.insert(0,(t-S1(E[2])-CH(E[2],E[1],E[0])-k-w)&M);return t
def vw(wt):
 S4,WL,WR=wt;L=R=S4
 for r in range(4,16):L=st(L,WL[r],K[r]);R=st(R,WR[r],K[r])
 L=st(L,W6,K[16]);R=st(R,(W6+D)&M,K[16])
 if not((L[0],L[1],L[4])==(R[0],R[1],R[4]) and (L[0]&XA)==XA and (L[1]&(XA|G0))==(XA|V0) and (L[4]&ME)==VE and (L[5]&G2)==V2 and (R[7]&G4)==G4 and (L[2]&M9)==A1 and (R[2]&M9)==A2 and (L[2]^R[2],L[3]^R[3],L[5]^R[5],L[6]^R[6],(L[7]-R[7])&M)==(M9,D,M0,N9,DE) and ((L[0]-W6)&M,(L[4]-W6)&M)==(CA,CE)):return 0
 y=(d0(WL[12],D2)+D1)&M;return int(((d0(WL[13],D3)+D2)&0x7C)==0 and any(((y+im)&15)==0 for im in IM))
def er(eq,cp=64,mt=4096):
 a1,a2,a3,a4,e1,e2,e3,e4,C1,C2,E1_,E2_,R=eq;vs=(C1,C2,E1_,E2_,R,a1&a2,a1^a2,a3&a4,a3^a4,e1&e2,M^e1,e3&e4,M^e3)
 rc=[set() for _ in range(33)];rc[0].add(2);tr=[{} for _ in range(32)]
 for b in range(32):
  b1,b2,q1,q2,br,g1,h1,g2,h2,j1,k1,j2,k2=((v>>b)&1 for v in vs);tb=tr[b];r1=rc[b+1]
  for s in rc[b]:
   ed=[]
   for u in (0,1):
    sa1,sa2,se1,se2=b1+u+((s>>5)&1),b2+u+((s>>4)&1),q1+u+((s>>3)&1),q2+u+((s>>2)&1);sm_=(g1^(h1&(sa1&1)))+(j2^(k2&(se2&1)))-(g2^(h2&(sa2&1)))-(j1^(k1&(se1&1)))-br+(s&3)-2
    if not(sm_&1):ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm_>>1)+2)&3);r1.add(ns);ed.append((u,ns))
   if ed:tb[s]=ed
 if not rc[32]:return []
 vd=[set() for _ in range(33)];vd[32]=set(rc[32])
 for b in range(31,-1,-1):vd[b]={s for s,ed in tr[b].items() if any(ns in vd[b+1] for _,ns in ed)}
 if 2 not in vd[0]:return []
 ot=[];sk=[(0,2,0,0)];it=0
 while sk and it<mt and len(ot)<cp:
  it+=1;b,s,i,ac=sk.pop()
  if b==32:ot.append((-ac)&M);continue
  ed=tr[b].get(s,())
  if i<len(ed):
   sk.append((b,s,i+1,ac));u,ns=ed[i]
   if ns in vd[b+1]:sk.append((b+1,ns,0,(ac>>1)|(u<<31)))
 return ot
def lm(s6,nt=64):
 eh=r3=f3=e2=r2=f2=0;pk=1;A6,E6=(CA+W6)&M,(CE+W6)&M;r0=((16,W6,(W6+D)&M),(15,W5,(W5+D5)&M),(14,W4_,(W4_+D4_)&M),(13,0,D3),*((r,0,0) for r in (12,11,10,9)))
 for td in range(nt):
  bs=s6^((td*0xD1B54A32D192ED03)&N);w0,w1,w2=(sm((bs+k)&N) for k in (1,2,3))
  A5=(w0&M&~(XA|G0))|(XA|V0);db=((w0>>32)&M)&~M9;gb=(w1&M&~(M0|G2))|V2;hb=((w1>>32)&M)&~N9;ER3=(w2&M)|G4;AL3=(w2>>32)&M
  AL=[AL3,db|A1,A5,A6];AR=[AL3^D,db|A2,A5,A6];EL=[(ER3+DE)&M,hb|N9,gb|E1,E6];ER=[ER3,hb,gb|E2,E6];TL={};TR={}
  for r,wl,wr in r0:TL[r]=bk(AL,EL,wl,K[r]);TR[r]=bk(AR,ER,wr,K[r])
  T8L,T8R=(AL[3]-S0(AL[2]))&M,(AR[3]-S0(AR[2]))&M;C8L,C8R=(TL[12]-S1(EL[6])-K[12])&M,(TR[12]-S1(ER[6])-K[12])&M;rh3=(D4-(C8R-C8L-D2)+(T8R-T8L))&M
  rs=er((AR[2],AR[1],AL[2],AL[1],ER[6],ER[5],EL[6],EL[5],(ER[4]-TR[9])&M,(EL[4]-TL[9])&M,ER[4],EL[4],rh3))
  if rs:
   eh+=1;r3+=len(rs);rh2=((AR[2]-AL[2])-(S0(AR[1])-S0(AL[1]))-((TR[11]-TL[11])-(S1(ER[5])-S1(EL[5]))-D1))&M
   for w3 in rs:
    el9,er9=(EL[4]-w3)&M,(ER[4]-w3)&M;al5,ar5=(el9-TL[9])&M,(er9-TR[9])&M
    if ((MJ(AR[2],AR[1],ar5)+CH(EL[6],EL[5],el9)-MJ(AL[2],AL[1],al5)-CH(ER[6],ER[5],er9))&M)!=rh3:pk=0
    f3+=((d0(w3,D3)+D2)&15)==0;t8L,t8R=(T8L-MJ(AL[2],AL[1],al5))&M,(T8R-MJ(AR[2],AR[1],ar5))&M;c8L,c8R=(C8L-CH(EL[6],EL[5],el9))&M,(C8R-CH(ER[6],ER[5],er9))&M
    r2_=er((AR[1],ar5,AL[1],al5,ER[5],er9,EL[5],el9,(c8R-t8R-D2)&M,(c8L-t8L)&M,(c8R-D2)&M,c8L,rh2),32,2048)
    if r2_:
     e2+=1;r2+=len(r2_)
     for w2_ in r2_:y=(d0(w2_,D2)+D1)&M;f2+=any(((y+im)&15)==0 for im in IM)
 return eh,r3,f3,e2,r2,f2,pk
def l5(s6,np=64):
 rn=s6^0x523546364C495645;tt=bd=k4=k8=0;G=0x9E3779B97F4A7C15
 for S4,WL,WR in PW:
  A0,E3,E2_,E1_,E0=S4[3:];tb=(A0+E0+S1(E3)+CH(E3,E2_,E1_)+K[4])&M;EL4,ER4=(tb+WL[4])&M,(tb+WR[4])&M;d6=(WR[6]-WL[6])&M;ac=EL4^ER4;fm=~ac&M
  rn=(rn+G)&N;E20=sm(rn)&M;rh=(CH(ER4,E3,E20)-CH(EL4,E3,E20))&M;b2=E20&ac
  for _ in range(np):
   rn=(rn+G)&N;e2=b2|(sm(rn)&fm);bd+=((CH(ER4,E3,e2)-CH(EL4,E3,e2))&M)!=rh;er_=(d0((E2_-e2)&M,d6)+D4_)&M;k4+=(er_&15)==0;k8+=(er_&255)==0;tt+=1
 return tt,bd,k4,k8
def wl(xs,ys,ws):
 d=lambda a,b:sum(x*y for x,y in zip(a,b));S0_=sum(ws);Sx,Sy=d(ws,xs),d(ws,ys);Sxx,Sxy=d(ws,[x*x for x in xs]),d(ws,[x*y for x,y in zip(xs,ys)]);dt=S0_*Sxx-Sx*Sx
 return (Sxx*Sy-Sx*Sxy)/dt,(S0_*Sxy-Sx*Sy)/dt
def vs():
 so=all(H(lb.encode()).hexdigest()[:16]==eh for lb,eh in RS);cl=[];co=1;ag=[[0]*4 for _ in range(7)]
 KS="shard,rung,masks,seed,start_tid,end_tid,N,eq13,vis13,f13,eq12,vis12,f12,vis11,f11,eq10,vis10,f10,cores,dist_tids,sum_c2,completed_fixed_N,cap_fails".split(",")
 for row in SH:
  ri,si,st_,N_=row[:4];rg="A6_OPT" if ri==6 else f"A{ri}";sd="0x"+(RS[12][1] if ri==6 else RS[5+si if ri==5 else ri][1])
  cl.append(json.dumps(dict(zip(KS,(f"{rg}_s{si}",rg,MS[ri],sd,st_,st_+N_,*row[3:]))),separators=(",",":")))
  if row[18]!=1 or row[19]!=0:co=0
  for j,v in enumerate((N_,row[15],row[16],row[17])):ag[ri][j]+=v
 dk=H(("\n".join(cl)+"\n").encode()).hexdigest()==ES;ys=[];se_=[];xs=[];mr=0.0
 for ri in range(7):
  N_,c_,dt,sc2=ag[ri];ey,ese,eN,ec,edt,es2=XR[ri]
  if (N_,c_,dt,sc2)!=(eN,ec,edt,es2):mr=999.0
  y=math.log2(N_/c_);se=math.sqrt(sc2)/(c_*math.log(2.0));mr=max(mr,abs(y-ey),abs(se-ese));xs.append(XX[ri]);ys.append(y);se_.append(se)
 ws=[1.0/(s*s) for s in se_];al,bt=wl(xs,ys,ws);c2=sum(w*(y-(al+bt*x))**2 for w,x,y in zip(ws,xs,ys))
 a5,b5=wl(xs[:-1],ys[:-1],ws[:-1]);a6=ys[6]-(a5+b5*xs[6])
 mu=31665.0/40000.0;ve=(893903.0-31665.0*mu)/39999.0;lg=math.log(80.0);s3=-math.log2(mu-(math.sqrt(2*ve*lg/40000.0)+7*64*lg/119997.0))
 return (len(SH) if (so and co and dk and mr<1e-8) else 0),round(mr,12),round(a6,4),round(c2,4),round(s3,6),round(abs(s3-0.501692),12)
def main():
 rq=json.loads(sys.stdin.read());ot=[]
 for it in rq["trials"]:
  ix=int(it["trial"]);s6=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f3,e2,r2,f2,pk=lm(s6,64);r5n,r5b,fk4,fk8=l5(s6,64)
  if ix==0:
   sv,mr,bt,c2,uc,ge=vs();pw=sum(vw(w) for w in PW)
   ob={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f3,"eq12_hits":e2,"f12_k4_pass":f2,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pk,"shards_verified":sv,"max_rate_err":mr,"a6_oos_miss_b":bt,"h4_chi2_recomp":c2,"s3_eb975_ucl_b":uc,"s3_eb975_err":ge,"partial_wits_ok":pw}
  else:ob={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f3,"eq12_hits":e2,"eq12_roots":r2,"f12_k4_pass":f2,"swar_dfs_parity_ok":pk,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  ot.append({"trial":ix,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":main()
