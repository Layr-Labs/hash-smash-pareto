import base64,hashlib,json,math,struct,sys,lzma
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;F4=0xFFFF
P=[p for p in range(2,175) if all(p%d for d in range(2,p))];K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
RCA,RCE,RW16,W15,W14,W4=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3F397EAB,0xEA045BA5,0xA1004F89
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0xA020000,0x7CFC3E80,0x1F59E2C,0xFFE03000,0xC03B998,0x4001843F,0x8303C180
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x201C2000,0x20140000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
CG0M,CG0V,CG2M,CG2V,CG4M=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
ESHA="e97d214c2c9191e29f8b06e7c73d941955fe1c04d7e4d9face2ad57dda1f1b1e";XEX=(0.0,3.646273,8.471336,13.887872,20.096863,22.997003,25.419568)
MS=tuple(",".join([f"{v:08x}"]*4) for v in (0,3,15,63,255,511))+("00000fff,000001ff,000003ff,000003ff",)
_B=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;1fv*BV7OjBWq<;{4bwa>@w=;ohw9w8}_dlv$muvfZ527W$%DO$<UZg+&tC;pZxv@wBySm$RZJp&0O#&sfS%9LK?4Udt|d5a7v1BVI`{|C(_Ck?7+kK5%wgiPklwQyoHjNTnrKD2P%`cMj#VmiN|v5OrbciCd@ipsGa|^NdMV1$AcfU<7}%TY)l<UBicz5bi#cUjX)LcBT!)>fh=+?shnvPPv3e$uw7E0Xx8)~-eQf_c&6TB$LNyZ=0MudA0{+QNBoqaV$wLpUPu=v5iLlaGXUl^WWixYD#YADVZ#@X4kpQkdEW3DwU(QNp*Sc`2;(}RpiFgs+y|yv{~%?+zbv~~XMI-?y*fbypLvK1n}4n!(7#NOCeTW2td2ySM+m<{?jv!+=1b}pL(m!S)vpo<6|s@W--A55hyUls1{wY!r*tGmV@OBnFwD)!Av0Ba9_YG-+Ys<uhi(z<C~LDMcev^DqwYavq?`}L*E-w|U;<n4%}EiVYM8wNvXj{ghj~F~ta}%5@5fnR&1N3WBf(Ey@4eOA34?*&?px@#cHN*0N7-m2XxLrh(H1N2QtNCt-B+9y$IEj>3Dv#u<7~|^sd%-RK%wMj5OTHn!)`4BQ?~~m26n<H<C%RV!tC)$0pB|j6qDBcLsYUzl?nD32GxlV)hvkQmyyQP1+k@|)k@DZ6s2V>?b6;6YFDn1U7u5ljze)-sII{RFk{>D3t)Xf>M<}7w@TJv*u)k|ZCYrPmIrhGrxThbH$-m6jTGh0o{#(fF`n^O9QILAyLr33yjy2u;BPOYQw5uutnH2Z);s#3%2qJ8&zqS|w$_@!<K&`fQqno%I?GRUVw<T`AkD!~8!K>b7S;i{Ay}DY_Z`~T1f!c9LXUNE5E&GA56r{8;Eii%!#FPAP*hK<;?JLA*$n&^4gb`=fBL*40$Uyk?uklJKk_LC$uGR3jb(kt`0OVtxU{%v;+5U1)kL$U-{&%apu3Z-;=h$wg^9f-Vj%8we9jD2a%)TPAJni3&E6pzL7F_PQUJVBiJO<I&>rTXBoJeDa;v5trd8D8M;Dfi2q}|110?xCMR>l)tY(3P_Fp<EcXLaprq-^5zBd1AyQI>>!R0*f_g@R#Ff}DE_pp{I7g;(Thu7{r-yIR^rsMwCZyN&DDu#q@6hn8*l9Qudqwl@~W}W#bTc`q?cP@=V5@rlC4Q2XT!$b~@AY?d1`J)XRYn;jeP&<qkdBJyn>d6Hr2qo;R+T8*xgJDVaS4%gw^{UA_&ir)q{*K2g&XY1&^C>9Z==W>+xsco8t_eyb_9Q~1S^r5<bAD_a6PjRCHb-YCAau^*mmOa*GhH2{Zs>Qa6F#lXZp>OTEVYOtq16Wh_IM069E8VO&x?Hy3svtjAeM$<!8cxE7J}fM{x3fd-3sAdZ2MPe;|+$(+J$HXqYmQxW<Y0LiI-Gj=fz)r{Ef{^s`aSY@`e#0e>vL~rE&vx6U1nCb>&g_z1ft4RgvC4y;b$#K*xUoq3pZ<%GZRKe@V{V=2($l%G$xh+59eZ6ZgfQlKxA75sJcvLn@hwzIwM%jHs*Fc%;SmmLZ57S1F!?oP3sa5kG3bAnums)?X<@w3PSz)wJ7n{Jailo$+P@*eexv^`NBHCm!X^6)${Nb>P$bKt1vf^N!*$p9l;oE#f4017qD2qC#Ds4@s1I&7jIu9B~TzPO2%k#(I76$yJ2ts>UkIBzHGuK!wd*kHb&rJuiY^U(zT2QBJjU;yETZUNO8P$Ngo&08*1*>~__fdxmB~*VB1W(6S=jLhbE9kNd_+o0ftHJ|KIg2-VFcJA5(^;D4xnTg4yy$q};;V<cpDn?ix`KJ()LdMS4!-<In}LyvLFeHE5ij?Zd@$^Bj{Vve4t95>xA!w8tN@2GxFxPL)qzRwvK7pndkxnpPRg`avXuzN*xQ9hS&5NH#oP6KKl>$}Y1F?u!XS0BHk6^*jlj08xD=gYI{6TpQlSV5n$G?~;e!g!7_v7<RMOl*1tjSZJB0Ay_=jcFLf@_xcaYVN-w7qdunj@-5xAsdnJlKLm<WtO>cDqxerO?ViyKAqU|;xO`H$LM{Ff0GG4!UB7!qAgGcirTevR)UGKcjIrUOlO_b3Rj_W5jocPbd&byLB_&FMQF2=yJwPL`oT_nx4=fAk(^dNFn^Q@<5z^%UgbD)j-co9dyNJ-vN2SuD}+yAKT@db;KmM8;THDS-t`Y+j8E}M6#>gaka6g^vq>URSR#$svW(tqyNt^2?Ryp-AmPeUpUSPNcp~njNDZn%AZ_|~il_@HlO+G5UGEi|1Ar!~)m|_1_}(RQXIHnmeHv)`H8i+}Ap@0@|MI_5eex{j$hXYQAN&3`OzgxLd+2NtxaRU-SN6QV%dpi#6r(@J;A(pshw@XfBL~FNE$}-t7`6ylakw!qY3NDD=vO$hI$#t(>7szMkrS{`WD)BV*<-^%mk2PP+yltJHI<&-+WL8Zgjwt_MJIwvzp}iw@!dzO0T}jV^hw;+j70IxvfI8jghSv#?%;}h!guF($j5DZdAY8|K(pUMBsg2+l_a$*PblW=@f86x$h_XTvTAO%a8#RIS!fw-(J*&^&i$?_33hVd^;dCd-7cev#5=gMs>q^sknQcM9+r>Z)9Q)NAYrH|(iT_NNqar7vCmZJa`Q#^kd$o~^#A|>ud9J`man(-00F-c$|e8+&(;}jvBYQl0ssI200dcD"));_nw=_B[0];_o=1;RDW=(D9,D10,D11,D12,D13)
PMW=[(v[:8],(0,0,0,0,W4,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,(W4+D4)&M)+v[15:19]+tuple((v[10+j]+RDW[j])&M for j in range(5))+((W14+D14)&M,(W15+D15)&M)) for v in (struct.unpack_from("<19I",_B,_o+76*i) for i in range(_nw))];_o+=76*_nw
_ns=_B[_o];_o+=1;_sc=[]
for _cf in "BBQQQQQQQQQQQQQQQQBB": _sz=_ns*(8 if _cf=="Q" else 1);_sc.append(struct.unpack_from(f"<{_ns}{_cf}",_B,_o));_o+=_sz
SH=list(zip(*_sc));_D=json.loads(_B[_o:].decode());EXR,RS=_D["e"],_D["r"]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c);d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M
def sm64(x): z=(x+0x9E3779B97F4A7C15)&N;z=((z^(z>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return (z^(z>>31))&N
def stp(s,w,k): a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def bk(A,E,w,k): t=(A[3]-S0(A[2])-MJ(A[2],A[1],A[0]))&M;A.insert(0,(E[3]-t)&M);E.insert(0,(t-S1(E[2])-CH(E[2],E[1],E[0])-k-w)&M);return t
def vwit(wit):
 S4,WL,WR=wit;L=R=S4
 for r in range(4,16): L=stp(L,WL[r],K[r]);R=stp(R,WR[r],K[r])
 L=stp(L,RW16,K[16]);R=stp(R,(RW16+D)&M,K[16])
 if not (L[0]==R[0] and L[1]==R[1] and L[4]==R[4] and (L[0]&CXA)==CXA and (L[1]&CXA)==CXA and (L[1]&CG0M)==CG0V and (L[4]&CME)==CVE and (L[5]&CG2M)==CG2V and (R[7]&CG4M)==CG4M and (L[2]&M19)==A1 and (R[2]&M19)==A2 and (L[2]^R[2])==M19 and (L[3]^R[3])==D and (L[5]^R[5])==M20 and (L[6]^R[6])==ME19 and ((L[7]-R[7])&M)==DE18 and ((L[0]-RW16)&M)==RCA and ((L[4]-RW16)&M)==RCE): return 0
 y12=(d0a(WL[12],D12)+D11)&M
 return int(((d0a(WL[13],D13)+D12)&0x7C)==0 and any(((y12+im)&0xF)==0 for im in IMG))
def er(eq,cap=64,mit=4096):
 a1,a2,a3,a4,e1,e2,e3,e4,C1,C2,E1,E2,R=eq;m1,x1,m2,x2,c1,z1,c2,z2=a1&a2,a1^a2,a3&a4,a3^a4,e1&e2,~e1&M,e3&e4,~e3&M
 rc=[set() for _ in range(33)];rc[0].add(2);tr=[{} for _ in range(32)]
 for b in range(32):
  ba1,ba2,be1,be2,br,m1b,m1x,m2b,m2x,c1b,c1e,c2b,c2e=((v>>b)&1 for v in (C1,C2,E1,E2,R,m1,x1,m2,x2,c1,z1,c2,z2));tb=tr[b];rb1=rc[b+1]
  for s in rc[b]:
   ca1,ca2,ce1,ce2,cq=(s>>5)&1,(s>>4)&1,(s>>3)&1,(s>>2)&1,(s&3)-2;ed=[]
   for u in (0,1):
    sa1,sa2,se1,se2=ba1+u+ca1,ba2+u+ca2,be1+u+ce1,be2+u+ce2;sm=(m1b^(m1x&(sa1&1)))+(c2b^(c2e&(se2&1)))-(m2b^(m2x&(sa2&1)))-(c1b^(c1e&(se1&1)))-br+cq
    if (sm&1)==0: ns=((sa1>>1)<<5)|((sa2>>1)<<4)|((se1>>1)<<3)|((se2>>1)<<2)|(((sm>>1)+2)&3);rb1.add(ns);ed.append((u,ns))
   if ed: tb[s]=ed
 if not rc[32]: return []
 vd=[set() for _ in range(33)];vd[32]=set(rc[32])
 for b in range(31,-1,-1):
  vb1,vb=vd[b+1],vd[b]
  for s,ed in tr[b].items():
   if any(ns in vb1 for _,ns in ed): vb.add(s)
 if 2 not in vd[0]: return []
 out=[];stk=[(0,2,0,0)];it=0
 while stk and it<mit and len(out)<cap:
  it+=1;b,s,i,ac=stk.pop()
  if b==32: out.append((-ac)&M);continue
  ed=tr[b].get(s,())
  if i<len(ed):
   stk.append((b,s,i+1,ac));u,ns=ed[i]
   if ns in vd[b+1]: stk.append((b+1,ns,0,(ac>>1)|(u<<31)))
 return out
def lmc(s64,nt=64):
 eh=r13=f13=e12=r12=f12=0;pok=1;A16,E16=(RCA+RW16)&M,(RCE+RW16)&M
 rs0=((16,RW16,(RW16+D)&M),(15,W15,(W15+D15)&M),(14,W14,(W14+D14)&M),(13,0,D13),(12,0,0),(11,0,0),(10,0,0),(9,0,0))
 for tid in range(nt):
  bs=s64^((tid*0xD1B54A32D192ED03)&N);w0,w1,w2=sm64((bs+1)&N),sm64((bs+2)&N),sm64((bs+3)&N)
  A15=(w0&M&~(CXA|CG0M))|(CXA|CG0V);db=((w0>>32)&M)&~M19;gb=(w1&M&~(M20|CG2M))|CG2V;hb=((w1>>32)&M)&~ME19;ER13=(w2&M)|CG4M;AL13=(w2>>32)&M
  AL=[AL13,db|A1,A15,A16];AR=[AL13^D,db|A2,A15,A16];EL=[(ER13+DE18)&M,hb|ME19,gb|E1,E16];ER=[ER13,hb,gb|E2,E16];TL={};TR={}
  for r,wl,wr in rs0: TL[r]=bk(AL,EL,wl,K[r]);TR[r]=bk(AR,ER,wr,K[r])
  T8L,T8R=(AL[3]-S0(AL[2]))&M,(AR[3]-S0(AR[2]))&M;C8L,C8R=(TL[12]-S1(EL[6])-K[12])&M,(TR[12]-S1(ER[6])-K[12])&M;rhs13=(D4-(C8R-C8L-D12)+(T8R-T8L))&M
  eq13=(AR[2],AR[1],AL[2],AL[1],ER[6],ER[5],EL[6],EL[5],(ER[4]-TR[9])&M,(EL[4]-TL[9])&M,ER[4],EL[4],rhs13)
  rs=er(eq13,64,4096)
  if rs:
   eh+=1;r13+=len(rs);rhs12=(((AR[2]-AL[2])-(S0(AR[1])-S0(AL[1])))-((TR[11]-TL[11])-(S1(ER[5])-S1(EL[5]))-D11))&M
   for w13 in rs:
    if (((MJ(AR[2],AR[1],(ER[4]-TR[9]-w13)&M)+CH(EL[6],EL[5],(EL[4]-w13)&M)-MJ(AL[2],AL[1],(EL[4]-TL[9]-w13)&M)-CH(ER[6],ER[5],(ER[4]-w13)&M))&M)!=rhs13): pok=0
    f13+=int(((d0a(w13,D13)+D12)&15)==0);el9,er9=(EL[4]-w13)&M,(ER[4]-w13)&M;al5,ar5=(el9-TL[9])&M,(er9-TR[9])&M
    t8L,t8R=(T8L-MJ(AL[2],AL[1],al5))&M,(T8R-MJ(AR[2],AR[1],ar5))&M;c8L,c8R=(C8L-CH(EL[6],EL[5],el9))&M,(C8R-CH(ER[6],ER[5],er9))&M
    eq12=(AR[1],ar5,AL[1],al5,ER[5],er9,EL[5],el9,(c8R-t8R-D12)&M,(c8L-t8L)&M,(c8R-D12)&M,c8L,rhs12)
    rs2=er(eq12,32,2048)
    if rs2:
     e12+=1;r12+=len(rs2)
     for w12 in rs2: y12=(d0a(w12,D12)+D11)&M;f12+=int(any(((y12+im)&15)==0 for im in IMG))
 return eh,r13,f13,e12,r12,f12,pok
def lr5(s64,np=64):
 rng=s64^0x523546364C495645;tot=bad=k4=k8=0
 for S4,WL,WR in PMW:
  A0s,E3,E2,E1,E0=S4[3:];tb=(A0s+E0+S1(E3)+CH(E3,E2,E1)+K[4])&M;EL4,ER4=(tb+WL[4])&M,(tb+WR[4])&M;dW6=(WR[6]-WL[6])&M;act=EL4^ER4;fm=~act&M
  rng=(rng+0x9E3779B97F4A7C15)&N;E20=sm64(rng)&M;rhss=(CH(ER4,E3,E20)-CH(EL4,E3,E20))&M;be2=E20&act
  for _ in range(np):
   rng=(rng+0x9E3779B97F4A7C15)&N;e2=be2|(sm64(rng)&fm);bad+=int(((CH(ER4,E3,e2)-CH(EL4,E3,e2))&M)!=rhss)
   err=(d0a((E2-e2)&M,dW6)+D14)&M;k4+=int((err&15)==0);k8+=int((err&255)==0);tot+=1
 return tot,bad,k4,k8
def wls(xs,ys,ws):
 S0v=sum(ws);Sx=sum(w*x for w,x in zip(ws,xs));Sy=sum(w*y for w,y in zip(ws,ys));Sxx=sum(w*x*x for w,x in zip(ws,xs));Sxy=sum(w*x*y for w,x,y in zip(ws,xs,ys));dt=S0v*Sxx-Sx*Sx
 return (Sxx*Sy-Sx*Sxy)/dt,(S0v*Sxy-Sx*Sy)/dt
def vsag():
 sok=int(all(hashlib.sha256(lb.encode()).hexdigest()[:16]==eh for lb,eh in RS));cl=[];cok=1;agg=[[0,0,0,0] for _ in range(7)]
 for row in SH:
  ri,si,st,N_,e13,v13,f13,e12,v12,f12,v11,f11,e10,v10,f10,co,dt,sc2,comp,cf=row
  rg="A6_OPT" if ri==6 else f"A{ri}";sd="0x"+(RS[12][1] if ri==6 else RS[5+si if ri==5 else ri][1])
  cl.append(json.dumps({"shard":f"{rg}_s{si}","rung":rg,"masks":MS[ri],"seed":sd,"start_tid":st,"end_tid":st+N_,"N":N_,"eq13":e13,"vis13":v13,"f13":f13,"eq12":e12,"vis12":v12,"f12":f12,"vis11":v11,"f11":f11,"eq10":e10,"vis10":v10,"f10":f10,"cores":co,"dist_tids":dt,"sum_c2":sc2,"completed_fixed_N":comp,"cap_fails":cf},separators=(",",":")))
  if comp!=1 or cf!=0: cok=0
  for j,v in enumerate((N_,co,dt,sc2)): agg[ri][j]+=v
 dok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);ys=[];ses=[];xs=[];mre=0.0
 for ri in range(7):
  N_,c,dt,sc2=agg[ri];ey,ese,eN,ec,edt,esc2=EXR[ri]
  if (N_,c,dt,sc2)!=(eN,ec,edt,esc2): mre=999.0
  y=math.log2(N_/c);se=math.sqrt(sc2)/(c*math.log(2.0));mre=max(mre,abs(y-ey),abs(se-ese));xs.append(XEX[ri]);ys.append(y);ses.append(se)
 ws=[1.0/(s*s) for s in ses];al,bt=wls(xs,ys,ws);chi2=sum(w*(y-(al+bt*x))**2 for w,x,y in zip(ws,xs,ys))
 a5,b5=wls(xs[:-1],ys[:-1],ws[:-1]);a6m=ys[6]-(a5+b5*xs[6])
 mu=31665.0/40000.0;ve=(893903.0-31665.0*mu)/39999.0;lg=math.log(80.0);s3cp=-math.log2(mu-(math.sqrt(2*ve*lg/40000.0)+7*64*lg/119997.0))
 return (len(SH) if (sok and cok and dok and mre<1e-8) else 0),round(mre,12),round(a6m,4),round(chi2,4),round(s3cp,6),round(abs(s3cp-0.501692),12)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=int(it.get("trial",it.get("trial_index",0)));s64=int.from_bytes(hashlib.sha256(bytes.fromhex(it["seed"])).digest()[:8],"big")
  eh,rn,f13,e12,r12,f12,pok=lmc(s64,64);r5n,r5b,fk4,fk8=lr5(s64,64)
  if idx==0:
   sv,mre,bt,c2,ucl,ge=vsag();pw=sum(vwit(w) for w in PMW)
   obs={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"f12_k4_pass":f12,"r5_live_bad":r5b,"f6_live_k4":fk4,"swar_dfs_parity_ok":pok,"shards_verified":sv,"max_rate_err":mre,"a6_oos_miss_b":bt,"h4_chi2_recomp":c2,"s3_eb975_ucl_b":ucl,"s3_eb975_err":ge,"partial_wits_ok":pw}
  else: obs={"mini_tids":64,"eq13_hits":eh,"eq13_roots":rn,"f13_k4_pass":f13,"eq12_hits":e12,"eq12_roots":r12,"f12_k4_pass":f12,"swar_dfs_parity_ok":pok,"r5_live_roots":r5n,"r5_live_bad":r5b,"f6_live_k4":fk4,"f6_live_k8":fk8}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
