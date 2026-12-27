import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r44-p8-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW19=0xFD0C39AD;RW18=0x956A1434;RW17=0xE1DE8280;RW16=0x8F387479
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
DEN=34359738368.0;SG_REF=190464.0
R44_G_WIN=15775852573946394412518193458292227739
LAM_LCB=0.620000
EXP_PANEL_SHA="0d2d5923a33abac1eb9bea052e306cb9be0bef1844055efab3ad542ccf6fabb3"
PANEL_B64="eNotlG1v2lAMhf2pa0kueSWA9uP2rZPaqRMMlZdSoEACCc2gU9cyrer2U/fY7IN1X+xz7GufpC+h3ElD7iWQg7RlJbEspClL7FacTFivxJO9RKyJbFiHxD7hm7GOLSY2jh2xf6WLT3k8KYit8R/ElxzfL0mlIt9WWnA05RW+P2BH7L8SqzkL7nLibsDt2B/x34MZg1lzPnA+WUt+EnfAptSxtjU23i213GAbYpR7JRn8vpRyJi+cHzlX8PfhLVhfyb2SC0xri+WTfKDuDD4Hb8Y+kB6+Jb41+D7nGswba85dgeWWt4MlxIQywP8N/AO8S8ujNcby2fI6cqXEOPrm5BlMSX2P+CtwC0x7dDTuiLc3DDskruL+Fuyl5Uy4c+QJwHaJ8/EFYHR2Z/hi6mzKHLzOQ/t3xfmJuInV3uEuMo4S32/mVrKvwZXsK2J/sJ44FePT1xi+CIvhUa100IHONeM9IXuPvoXkC+i91tPgLc7Oe2Jy+jHgDXOssp44+tNlxg5uj/uUcwRPwnsCzg7dtMG15J21gGPG3SVxNTH6tqlpKLUeaz8HrKqDa+Z4zfn4HzO2N2i+c3InzEZ7HaOz0Hpb2pwi+U78Fr4NsdrDFavqYgp+w33PtBmjKcV58Kg2fTh93qg6z+hNanNfwbvgfsRe+/LFtNxGtxnvPaf+EC7fZqk11XCpHvb0dYoNrScR/Wng11r1jQG+C2oKTCv6Te7It4frmfitaVPvMu5SZuBRi4/uErBtq6W0OaY2gxH2QvydaaVl3//M9KbzVW195FvrgDlpv2cYZ72a0GOtpYBzbv8Rx1tCeLV/ATxNq28P74NpQ7Wm+QLL/w/lt6S/"
FAC=float(R44_G_WIN)*(2.0**52)*(SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274408C001,0x202612274408C102,0x202612274408C203)
BWL8=(4639714,3030130512,2217295640,102221318,1036702868,1076093107,259501196,2152533449)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32;return((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+k)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+k)&M32
 if((ld+lt1-rd-rt1)&M32)!=te:return False
 return((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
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
def sw20(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&0x11002000)==0 and(_s1(w)&0x00205000)==0x00001000:return st,w
def build_core_seed(st):
 u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 A19=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);ER17=u[4];AL17=u[5]
 return(RCA,A19,db|A1_19,AL17,RCE,gb|E1_20,hb|ME19,(ER17+DE18)&M32),(RCA,A19,db|A2_19,AL17^B31,RCE,gb|E2_20,hb,ER17)
def build_core(ci):
 return build_core_seed(COH[ci//96]^(((ci+1)*0xD1B54A32D192ED03)&M64))
def live_r44_pair(bL,bR,st,n0,bf):
 dEt=(0x01F00040,0,0);cur=[];m32=M32;k21=K44[21];k22=K44[22]
 cw7=(RW16+_s0(BWL8[0]))&m32;cw6=BWL8[7];cw5=(_s1(RW19)+BWL8[6])&m32;cw4=(_s1(RW18)+BWL8[5])&m32
 cw3=(_s1(RW17)+BWL8[4])&m32;cw2=(_s1(RW16)+BWL8[3])&m32;cw1=(_s1(BWL8[7])+BWL8[2])&m32;cw0=(_s1(BWL8[6])+BWL8[1])&m32
 for _ in range(n0):
  st,w20=sw20(st);st,z=r64(st);w21=z&m32
  L2=stp((bL[0]+w20)&m32,bL[1],bL[2],bL[3],(bL[4]+w20)&m32,bL[5],bL[6],bL[7],w21,k21)
  R2=stp((bR[0]+w20)&m32,bR[1],bR[2],bR[3],(bR[4]+w20)&m32,bR[5],bR[6],bR[7],w21,k21)
  if chk(L2,R2,k22,dEt[0]):cur.append((L2,R2,w20,w21,0,0))
 for si in(1,2):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K44[21+si],K44[22+si],dEt[si],bf[si]
  for L2,R2,w20,w21,w22,w23 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m32;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w20,w21,w if si==1 else w22,w if si==2 else w23))
  cur=nxt
 hits=berr=0
 for L2,R2,w20,w21,w22,w23 in cur:
  W=[0]*44
  for j in range(8):W[8+j]=BWL8[j]
  W[7]=(w23-_s1(w21)-cw7)&m32;W[6]=(w22-_s1(w20)-cw6-_s0(W[7]))&m32
  W[5]=(w21-cw5-_s0(W[6]))&m32;W[4]=(w20-cw4-_s0(W[5]))&m32
  W[3]=(RW19-cw3-_s0(W[4]))&m32;W[2]=(RW18-cw2-_s0(W[3]))&m32
  W[1]=(RW17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
  for t in range(16,44):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:24]!=[RW16,RW17,RW18,RW19,w20,w21,w22,w23]:berr+=1;continue
  L2=stp(*L2,W[24],K44[24]);R2=stp(*R2,W[24],K44[24])
  if not chk(L2,R2,K44[25],B31):continue
  okt=True
  for rs in(25,26,27):
   L2=stp(*L2,W[rs],K44[rs]);R2=stp(*R2,W[rs],K44[rs])
   if not chk(L2,R2,K44[rs+1],0):okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[28],K44[28]),W[29],K44[29]);R2=stp(*stp(*R2,W[28],K44[28]),(W[29]+B31)&m32,K44[29])
  for rq in range(30,44):L2=stp(*L2,W[rq],K44[rq]);R2=stp(*R2,W[rq],K44[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*bf[1]*bf[2])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr44=tf29=0
 for ci,(r44,f29) in enumerate(prows):
  coh=ci//96;pi=r44/DEN;gi=1.0-math.exp(-FAC*pi);tr44+=r44;tf29+=f29
  cl.append(json.dumps({"core":ci,"cohort":coh,"r44":r44,"f29":f29,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pi));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0);p1h=1.0-math.exp(-LAM_LCB)
 pos=p1h*(1.0-d99)*min(g1s)-5e-5
 pst=p1h*(1.0-d99s)*(sum(min(c) for c in cg)/3.0)-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=p1h*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-5e-5
 cmin=min(p1h*(1.0-d99c)*min(c)-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf29/float(tr44),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f29r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343450414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:bL,bR=build_core(ci);st,hts,ber,ph=live_r44_pair(bL,bR,st,2048,(1,1024,64));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f29_given_44r":f29r,"live_cores":6,"live_r44_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6.0,6),"complete":1}
  else:
   bL,bR=build_core_seed(sd^0x4836523434465245);st,hts,ber,ph=live_r44_pair(bL,bR,sd^0x483652343450414F,128,(1,256,64))
   obs={"fresh_core_idx":ti,"N0_live":128,"r44_hits_live":hts,"p_hat_live_e9":round(1e9*ph,6),"biject_err":ber,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r44_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
