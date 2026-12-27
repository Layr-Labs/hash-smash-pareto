import base64 as B,bisect,hashlib as H,json as J,lzma,math as M_,struct as ST,sys,time
M=0xFFFFFFFF;M64=(1<<64)-1;B31=1<<31;EID=b"r43-b31-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW18=0xFD0C39AD;RW17=0x956A1434;RW16=0xE1DE8280
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;ME20=0x00082200;ME19=0x20040200
DEN=float(1<<37);SG=190464.0;GWIN=5028607576524627073624624720487907328;SHA="0a501d2b495bd6d53e0af6c0aac5b393ba7edda3fcfb80e9004ad94eaf5e4c24";PB="{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;0NCZeO&+|6#OXr)Jq?s#1WOhyzw+8C<xr&_<Yxs;V&!<l9$F<6eUCiWzf17!H-bV?ESCfZNJ+GxBF}iKLTVAqbk0p!3+|l#M6g%|ErgLxqoC*Mp?v<sFv$$`C~1+uADG7#{~ieM8m$(sv3WTtFc)>uh9{>-Yb4sLK-w;M&FVle-Z(O`QqqsM-yf2E22o0S_;hmbbeG1yCm!h!8*>1Jwl6(oa<5(ya@XD{tOTlk#E%ALxITNpgRG{iTR$@E>!D=P1aqX@?Nn3L}1{Q5#2^ag=oR;yWE~;m`WGFs}pCXTQIE7_@n?0eZ0dZi!{T8dG3pAw&!tM<&E;*B2z8D{2#q&t2k9={nc&chE&CPv?g_jd&s&N;5$X#!N%2xsS_^4g2JN`R4|9~Wr9hEqrwX&k58D==HakT>k=c?ev9x88csgci?G49-t1=A0WdQaaH2U6Mc41B4l#~*WpT5so_d6h6Uqtyf;c)#MN;uA8|YSDZf1YBG{O`sf|RzMzYV1HwEBtzUY0Z(-A=^TM<xSMHMNJHvdea;;{ZN<-518Uj6ZHNadP&g1Mq9Oj!}1CUG(7<$1*ov6xrZBPD(Y-!lt`M0HD$xZPf9=?Pr!32kV;z1bSQ^AewJ|&INxSJ|8Q*-Pd64!4Q~F;@gP(yh?O^0nWYX)wNDjyoefnTtGiV+TcyR(L9Y_?la(C(WYSKLOsH^Q8X;(LFCsf)#|DWq7v1N$(CN}Q~GB+T#}b2qZ58SFF}U~*MSFoL>q?UkI;M%wX+WxYI5S8Tmh3uCoB_)qZ&TiErv4r!YTswA#VE*U%zRx_0bRfF&Gi&()Rpiq$mV=Y`0NJb`7kGDDBTJ=21Sw6jgC{3_MjxnjuiqqZ<1^jwwg_i^@%+8&fPXU!R~b)4y(pm{p>BK`+QcGcN6ne6E=gW!-H(15ApkR5}*10C%Gx)~9##WmUR0r8rRpFrY!paGME5@4d`8%#Qcw*n3G`kSlhBSQ*hhU*@<-(zEl$iE6APv2_;{H*NWtXsUJ6<{SOhEis)Q*$9}hH(?d5i{v6|f=FQn3$z|YkO9RE9sr4~3oz}x)jr(wCa%C}qvfo09UGxc4}si{s7dIOhPZnwEHbGLGW@{v8I9%()p6Vm>LR`*6fkd@&+)7amPL#`^plisq$*T;H3f#&T<GMm7G&5l%{IWwqTlNytWpy>bj<cAmO!>=uc|7%{jRo#wbRg^oqp%A{w_VEAmXLXQr`8Jbd2@Q07+*$BxB1>KLQ$v!DwqBEr4fY;NS2r=RT5laZ{@JDLveRAWG78dpxtGIlOhJv4eJdP>xdM1}sO4iEeA7R?0`{BQuKz-#)kZSNFD(hk3HXalSY6$m<7nMdL4XddDI&VrS%$FUBoVDM*ZaV7=%`1{hw^m3cb6!mjBYbVr?^moL~#yaR>b{=ycGqLDtZRi{!k5@QGa<}cNeQiFGP-r33$0(QV-(?ooLQ{%=;O?|x%Ex$3^eG>v`Q}#TMI7h7`+AePZx>5Z3h`b1!e9NI^XUnfH`F;OY9g}w**<k!qpErA82$aEW_@L<sPrEdtQEtIaE#zf<?HDsk<<yWJ{D?&fd5Fm&S#k8dY6p6u<hHL#8-?gcQ)qe=aeXKsC3WtuMwxz?$G|#o@kP1TRD|{Dmq-^q);FK-*$L0+QvqGfH8PC?Gzh?wT8`Ak6e8tO(no6%{D5iuc^b1j&JZvaKp;*$k$oJeFM7s8a@2}wUL38PpnitK0D>`nO<iONg>th_G0k0dwf#^>gk6B63u%{dX4>75gGlr{GtGio8>b7_2!?Th<Ngb(-@JWO4`IKnX1tU6-ssUOjoY8<QRC=1nEfk{p#<mnMWoD+2dqZcZ}=*ZFpljPvdba81obn=2T~uo1}HoWS)HD8rE_Qf8aG{EA-X}hl>{U8zjlbZHygw(NEn!j$B+xyJ`q9WySw*Uid7XIyDc15jWa5iWn>m@!IXVj7DkRTqUk(B+i8Bj^kztf!C0oXKCo%tXEr#zyNvj!y_s9hu7G&48xXszT<3G%ez1Hdie@ecEAnSW2WPx*1WcpFv06ToQ@Bc2T+PXQK>>>abUmO#Viycf0wiWLcp0o_m_KHgNKvLfT%^yaz-&pm2-mL2!2`<|00000F0r79NJ@y400Ef|;12)*;!%&>vBYQl0ssI200dcD"
FAC=float(GWIN)*2.0*(18112.0*SG*0.125)/(2.0**128)
K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191))
COH=(0x202612274318C001,0x202612274318C102,0x202612274318C203)
BWL=(0xA322908A,0xD8D92D87,0xAD554C63,0x7FA32723,0x44444447,0x55555555,0x66666666,0xCB5E1680,0x157858D5,0xB772ACAD,0x0617C606,0x3DCAD494,0x4023E0B3,0x04014882,0x804D0DC9,0x8F387479)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+(g^(e&(f^g)))+k+w)&M;return((t1+S0(a)+((a&b)|(c&(a|b))))&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 cL=stp(*L,0,k);cR=stp(*R,0,k);return cL[0]==cR[0] and((cL[4]-cR[4])&M)==te
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def _sg():
 dp=[[0]*4 for _ in range(33)];dp[32]=[1]*4
 for b in range(31,-1,-1):
  ca,ce,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in(0,1):
    sa=ca+u+(s>>1);se=ce+u+(s&1)
    if(not ma or(sa&1)==ma)and(not me or(se&1)==ve):dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;ca,ce,ma,me,ve=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs,ns,ps,ac=[],[],[],0
   for v in range(256):
    sa=ca+v+(s>>1);se=ce+v+(s&1)
    if(sa&ma)==ma and(se&me)==ve:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw19(s):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while 1:
  s,r0=r64(s);s,r1=r64(s);w=q=0
  for ck,rv in((c0,r0&M),(c1,r0>>32),(c2,r1&M),(c3,r1>>32)):t,p,v,n=ck[q];i=br(p,(rv*t)>>32);w|=v[i];q=n[i]
  if(s0(w)&0x11002000)==0 and(s1(w)&0x00205000)==0x00001000:return s,w
def bcore(ci):
 s=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):s,z=r64(s);u.append(z&M)
 A18=(u[0]&(~(CXA|0x58A91495)&M))|(CXA|0x50081084);db=u[1]&(~MA19&M);gb=u[2]&(~(ME20|0x50A11494)&M);hb=u[3]&(~ME19&M);ER16=u[4]|0x40000200
 return(RCA,A18,db|0x02000040,u[5],RCE,gb|0x40001284,hb|ME19,(ER16+0x7FFFFE00)&M),(RCA,A18,db|0x20140200,u[5]^B31,RCE,gb|0x40083084,hb,ER16)
CW=(s1(BWL[14])+BWL[9]&M,s1(BWL[15])+BWL[10]&M,s1(RW16)+BWL[11]&M,s1(RW17)+BWL[12]&M,s1(RW18)+BWL[13]&M,BWL[14],BWL[15]+s0(BWL[7])&M)
def live_r43(ci,st,n0,bf):
 bL,bR=bcore(ci);cur=[]
 for _ in range(n0):
  st,w19=sw19(st);st,z=r64(st);w20=z&M
  L2=stp((bL[0]+w19)&M,bL[1],bL[2],bL[3],(bL[4]+w19)&M,bL[5],bL[6],bL[7],w20,K43[20])
  R2=stp((bR[0]+w19)&M,bR[1],bR[2],bR[3],(bR[4]+w19)&M,bR[5],bR[6],bR[7],w20,K43[20])
  if chk(L2,R2,K43[21],0x01F00040):cur.append((L2,R2,w19,w20,0,0))
 for si in(1,2):
  nxt=[];kw,kc,bi=K43[20+si],K43[21+si],bf[si]
  for L2,R2,w19,w20,w21,w22 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&M;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,0):nxt.append((L3,R3,w19,w20,w if si==1 else w21,w if si==2 else w22))
  cur=nxt
 hts=ber=0
 for L2,R2,w19,w20,w21,w22 in cur:
  W=list(BWL)+[0]*27
  W[6]=(w22-s1(w20)-CW[6])&M;W[5]=(w21-s1(w19)-CW[5]-s0(W[6]))&M;W[4]=(w20-CW[4]-s0(W[5]))&M
  W[3]=(w19-CW[3]-s0(W[4]))&M;W[2]=(RW18-CW[2]-s0(W[3]))&M;W[1]=(RW17-CW[1]-s0(W[2]))&M;W[0]=(RW16-CW[0]-s0(W[1]))&M
  for t in range(16,43):W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
  if W[16:23]!=[RW16,RW17,RW18,w19,w20,w21,w22]:ber+=1;continue
  ok=1
  for rs in(23,24,25,26):
   L2=stp(*L2,W[rs],K43[rs]);R2=stp(*R2,W[rs],K43[rs])
   if not chk(L2,R2,K43[rs+1],B31 if rs==23 else 0):ok=0;break
  if not ok:continue
  L2=stp(*stp(*L2,W[27],K43[27]),W[28],K43[28]);R2=stp(*stp(*R2,W[27],K43[27]),(W[28]+B31)&M,K43[28])
  for rq in range(29,43):L2=stp(*L2,W[rq],K43[rq]);R2=stp(*R2,W[rq],K43[rq])
  if L2==R2:hts+=1
 return st,hts,ber,hts/float(n0*bf[1]*bf[2])
def eval_p():
 r=lzma.decompress(B.b85decode(PB));cl=[];g1=[];cb=[[],[],[]];cg=[[],[],[]];tf=t28=0;rs=[]
 for i in range(288):
  ssg=2495884+r[i]+(r[288+i]<<8)+(r[576+i]<<16);fl=432+r[864+i];f28=r[1152+i];pn=438+r[1440+i];p28=r[1728+i]
  c=i//96;rc=ssg/SG;pf=fl/DEN;pr=rc*pf;gi=1.0-M_.exp(-FAC*pr);tf+=fl;t28+=f28;rs.append(rc);g1.append(gi);cb[c].append(-M_.log2(pr));cg[c].append(gi)
  cl.append('{"core":%d,"cohort":%d,"valid_w18":64,"sum_sg_64":%d,"R_core":%.8f,"pin_r43":%d,"pin_f28":%d,"fl_r43":%d,"fl_f28":%d,"fl_p":%.16e,"prod_i":%.16e}' % (i,c,ssg,rc,pn,p28,fl,f28,pf,pr))
 ok=int(H.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==SHA)
 d99=1-0.01**(1/288);d99s=1-(0.01/3)**(1/96);d99c=1-0.01**(1/96);l2=M_.log(200.0);pa=1-M_.exp(-9.0)
 pos=pa*(1-d99)*min(g1)-5e-5;pst=pa*(1-d99s)*(sum(min(c)for c in cg)/3)-5e-5;gm=sum(g1)/288;gv=sum((x-gm)**2 for x in g1)/287
 peb=pa*(gm-(M_.sqrt(2*gv*l2/288)+7*l2/(3*287)))-5e-5;cm=min(pa*(1-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95 for i in range(3)];mg=sum(ms)/3
 af=(sum(96*(m-mg)**2 for m in ms)/2)/(sum(95*v for v in vs)/285)
 t90=max(abs(ms[i]-ms[j])+1.652913*M_.sqrt((vs[i]+vs[j])/96)for i in range(3)for j in range(i+1,3))
 return 288 if ok else 0,ok,round(pos,6),round(pst,6),round(peb,6),round(cm,6),round(af,6),round(t90,6),round(t28/float(tf),6),round(sum(rs)/288,6)
def main():
 t0=time.perf_counter();pl=J.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cm,af,t90,f28,rm=eval_p();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(H.sha256(sb+EID+ST.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   s=sd^0x483652343350414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:s,h,be,ph=live_r43(ci,s,4096,(1,1024,32));rh+=h;rb+=be;ps.append(ph)
   o={"prov_ok":pok,"panel_digest_ok":pdok,"R_mean":rm,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cm,"anova_F":af,"tost90_b":t90,"f28_given_43r":f28,"live_cores":6,"live_r43_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6,6),"complete":1}
  else:
   ci=sd%288;s,h,be,ph=live_r43(ci,sd^0x483652343350414F,128,(1,512,32))
   o={"core_id":ci,"N0_live":128,"r43_hits_live":h,"p_hat_live_e9":round(1e9*ph,6),"biject_err":be,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":o})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r43_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
