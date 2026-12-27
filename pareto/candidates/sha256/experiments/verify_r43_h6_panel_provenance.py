import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r43-b31-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW18=0xFD0C39AD;RW17=0x956A1434;RW16=0xE1DE8280;DW18=0xEEFFE000;DW17=0x09FE0000
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
DEN=137438953472.0;SG_REF=190464.0;F7_C=18112.0
R43_G_WIN=118372654238506613809129998345784262656
LAM_LCB=9.000000
EXP_PANEL_SHA="a55a5fbaeee173cb63a7f5bdfcd8ad0dfc4658e2a546c521cb44e596313e97fa"
PANEL_B64="eNotlFlTU0EQhbsnqCwGFFAg4EZZVlkKiIQlITfLvWELkaBY5U/11XffRMWFUkBAiiDEQAIhGvxmyoepuTO9nNOne25dE1LUeQmZOWk2SXmtT6XPLPA9LcZMyJlOyoF6nLNS0qwc6Yjsa1pumrRcsI+YlNR1QjqNJ+sak2tmRsZNRi6bKWnhu6bj0oZPiNyH+EVMjBXlnJAbxpcH2Grk/QNGSQPZ1GmpsLdhK2pU7sClCyw1FmNWekwgV82QDJpRvj04rrBi0o7/NvgCdpWaOsA+gftjswTOFD5J1jzcJsBJykd4nVD3fbPMmpXvnC+Itxq8w37AuZ8cdZ2BoweHOXgm4O1LA14dnH/i12Py2DLoUGCfR5eUizsi/lgX8cs6HRr41qlxUzPsMTnVvOMUQecqOnY7/WdkQ2dlgPtBsyjnmkLHlHwj7he6dJmXcgUt2qnhFniX8L/rfH2nfUPj0mRsDTn6VgB/lNo82aPOc30uf8HuotYwuW2ee269kDI1RsizDudTHcMWEFsgn+d4t5lJ+pMGJ0CbJ7IDxyK5jrH9UKtrnL4HTpNm+lXjbl99+UofG2Dv4ruPZu/pf4NV1in4L6NVEm0K0muyLv8F/mfY7KztonUZ/E5yfsFm46wGQ3A+YV5+w7OEbxP6FLG1UtceuK3G2sbR1GOOfWp5RlxcbsNxg/gddAoTU+Uu4mLTTpMi5w76+NC8oj+BvOHcz32FPO1mTN5ytvMYRostsFvgUQWvojbXEjxX6IcPdgD/PHOYQ5M4eFFZow/d1FtFhyJ17egwc7kAt5T41H9Ivga2duZ0G46f4D9AHX3w2aLGc2J8dLD1HjFTa/iHsIWZN2V+7DyVNYeGo/IBPrfc28zBMePe3mc3r1Hw8twn4Oyjcwaecd5GVq67t27zTPIuPGYgjv4B8xKFd9ZpVOG7TN9L5F/FbxXMTWa4n773MHMhtHrEXA3//x/E4NZLPTW1cxGg/RizGkcfn7eVpCcxejcn/wB7idpI"
FAC=float(R43_G_WIN)*2.0*(F7_C*SG_REF*0.125)/(2.0**128)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191)
K43=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274307C001,0x202612274307C102,0x202612274307C203)
BWL=(0xA322908A,0xD8D92D87,0xAD554C63,0x7FA32723,0x44444447,0x55555555,0x66666666,0xCB5E1680,0x157858D5,0xB772ACAD,0x0617C606,0x3DCAD494,0x4023E0B3,0x04014882,0x804D0DC9,0x8F387479)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+(g^(e&(f^g)))+k+w)&M32;t2=(_S0(a)+((a&b)|(c&(a|b))))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in(0,1):
    sa=bca+u+ca;se=bce+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+ca;se=ceb+v+ce
    if((sa&mab)==mab) and((se&meb)==veb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw19(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&0x11002000)==0 and(_s1(w)&0x00205000)==0x00001000:return st,w
def build_core(ci):
 st=COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 A18=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);ER16=u[4];AL16=u[5]
 return(RCA,A18,db|A1_19,AL16,RCE,gb|E1_20,hb|ME19,(ER16+DE18)&M32),(RCA,A18,db|A2_19,AL16^B31,RCE,gb|E2_20,hb,ER16)
CW6=(BWL[15]+_s0(BWL[7]))&M32;CW5=BWL[14];CW4=(_s1(RW18)+BWL[13])&M32
CW3=(_s1(RW17)+BWL[12])&M32;CW2=(_s1(RW16)+BWL[11])&M32;CW1=(_s1(BWL[15])+BWL[10])&M32;CW0=(_s1(BWL[14])+BWL[9])&M32
def live_r43(ci,st,n0,bf):
 bL,bR=build_core(ci);dEt=(0x01F00040,0,0);cur=[];m=M32;k20=K43[20];k21=K43[21];b31=B31;k43=K43;S0=_S0;S1=_S1
 ba0,ba1,ba2,ba3,be0,be1,be2,be3=bL;ra0,ra1,ra2,ra3,re0,re1,re2,re3=bR
 for _ in range(n0):
  st,w19=sw19(st);st,z=r64(st);w20=z&m
  la=(ba0+w19)&m;le=(be0+w19)&m;ra=(ra0+w19)&m;re=(re0+w19)&m
  lt1=(be3+S1(le)+(be2^(le&(be1^be2)))+k20+w20)&m;na=(lt1+S0(la)+((la&ba1)|(ba2&(la|ba1))))&m;ne=(ba3+lt1)&m
  rt1=(re3+S1(re)+(re2^(re&(re1^re2)))+k20+w20)&m;nra=(rt1+S0(ra)+((ra&ra1)|(ra2&(ra|ra1))))&m;nre=(ra3+rt1)&m
  lt=(be2+S1(ne)+(be1^(ne&(le^be1)))+k21)&m;rt=(re2+S1(nre)+(re1^(nre&(re^re1)))+k21)&m
  if((ba2+lt-ra2-rt)&m)==0x01F00040 and((lt+S0(na)+((na&la)|(ba1&(na|la))))&m)==((rt+S0(nra)+((nra&ra)|(ra1&(nra|ra))))&m):
   cur.append(((na,la,ba1,ba2,ne,le,be1,be2),(nra,ra,ra1,ra2,nre,re,re1,re2),w19,w20,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=k43[20+si],k43[21+si],dEt[si],bf[si]
  for L2,R2,w19,w20,w21,w22 in cur:
   la,lb,lc,ld,le,lf,lg,lh=L2;ra,rb,rc,rd,re,rf,rg,rh=R2
   lt0=(lh+S1(le)+(lg^(le&(lf^lg)))+kw)&m;lt2=(S0(la)+((la&lb)|(lc&(la|lb))))&m
   rt0=(rh+S1(re)+(rg^(re&(rf^rg)))+kw)&m;rt2=(S0(ra)+((ra&rb)|(rc&(ra|rb))))&m
   for _ in range(bi):
    st,z=r64(st);w=z&m;lt1=(lt0+w)&m;rt1=(rt0+w)&m;ne=(ld+lt1)&m;nre=(rd+rt1)&m
    ctL=(lg+S1(ne)+(lf^(ne&(le^lf)))+kc)&m;ctR=(rg+S1(nre)+(rf^(nre&(re^rf)))+kc)&m
    if((lc+ctL-rc-ctR)&m)!=te:continue
    na=(lt1+lt2)&m;nra=(rt1+rt2)&m
    if((ctL+S0(na)+((na&la)|(lb&(na|la))))&m)==((ctR+S0(nra)+((nra&ra)|(rb&(nra|ra))))&m):
     nxt.append(((na,la,lb,lc,ne,le,lf,lg),(nra,ra,rb,rc,nre,re,rf,rg),w19,w20,w if si==1 else w21,w if si==2 else w22))
  cur=nxt
 hits=berr=0
 for L2,R2,w19,w20,w21,w22 in cur:
  W=list(BWL)+[0]*27
  W[6]=(w22-_s1(w20)-CW6)&m;W[5]=(w21-_s1(w19)-CW5-_s0(W[6]))&m;W[4]=(w20-CW4-_s0(W[5]))&m
  W[3]=(w19-CW3-_s0(W[4]))&m;W[2]=(RW18-CW2-_s0(W[3]))&m;W[1]=(RW17-CW1-_s0(W[2]))&m;W[0]=(RW16-CW0-_s0(W[1]))&m
  for t in range(16,43):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m
  if W[16:23]!=[RW16,RW17,RW18,w19,w20,w21,w22]:berr+=1;continue
  okt=True
  for rs in(23,24,25,26):
   L2=stp(*L2,W[rs],k43[rs]);R2=stp(*R2,W[rs],k43[rs]);Lc=stp(*L2,0,k43[rs+1]);Rc=stp(*R2,0,k43[rs+1])
   if rs==23:
    if((Lc[4]-Rc[4])&m)!=b31 or Lc[0]!=Rc[0]:okt=False;break
   else:
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]:okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[27],k43[27]),W[28],k43[28]);R2=stp(*stp(*R2,W[27],k43[27]),(W[28]+b31)&m,k43[28])
  for rq in range(29,43):L2=stp(*L2,W[rq],k43[rq]);R2=stp(*R2,W[rq],k43[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*bf[1]*bf[2])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr43=tf28=0
 for ci,(r43,f28) in enumerate(prows):
  coh=ci//96;pi=r43/DEN;gi=1.0-math.exp(-FAC*pi);tr43+=r43;tf28+=f28
  cl.append(json.dumps({"core":ci,"cohort":coh,"r43":r43,"f28":f28,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pi));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pa=1.0-math.exp(-LAM_LCB)
 pos=pa*(1.0-d99)*min(g1s)-5e-5
 pst=pa*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=pa*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(pa*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf28/float(tr43),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f28r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343350414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:st,hts,ber,ph=live_r43(ci,st,4096,(1,1024,32));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f28_given_43r":f28r,"live_cores":6,"live_r43_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6.0,6),"complete":1}
  else:
   ci=sd%288;st,hts,ber,ph=live_r43(ci,sd^0x483652343350414F,128,(1,512,32))
   obs={"core_id":ci,"N0_live":128,"r43_hits_live":hts,"p_hat_live_e9":round(1e9*ph,6),"biject_err":ber,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r43_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
