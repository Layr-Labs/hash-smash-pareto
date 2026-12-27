import base64,bisect,hashlib,json,math,struct,sys,time,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r42-b31-h6-panel-provenance"
RCA=0x0B4D133C;RCE=0x8AA5001A;RW17=0xFD0C39AD;RW16=0x956A1434;DW17=0xEEFFE000;DW16=0x09FE0000
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
DEN=137438953472.0;SG_REF=190464.0;F6_C=18112.0
R42_G_WIN=10571138234812166835949597733169397760
LAM_LCB=0.557000
EXP_PANEL_SHA="ff2e3e3e9ea3f4b6ceddea783cdd26fd2525d505ce082cf86c1bd9d58c9715e2"
PANEL_B64="eNotk8lPk0EYxp+ZgiIKIpsBiqKiGGVRCy2ULpS2tCxlMVyMBy/e/Lv8Czxw0JioIUZjDEbcKARENrFAFWrYFH9f46GZ+Wbe99nmbYMN67QNqYU1bvs0bVpVawc569OyCavJDuiv6VcrZwcmLrft5TulQ+PXY9Opk/QusS6ZPl0EY974ZGxKzfa2Hppb+maC9CbAS6iO3m3TwTpAzZBG7V3NmIgWTVJPwTsPZ7mNo6VHb+krt0kdmR4VcZbJawhQ26EnJqQUd/OmjZ8fTUE0D3MfUgE6G/h2s/6kp9FGtGBiegTeqmmHL6RKemc4c6OhFk0u260KtC+YXnwF8dTFuU9ZsN+YFrXZEcl26oEdI59uBdF5lX0Ldb/JaBkPRWBssd8xXpXZqArxsAGXk1mS+lJqS8Dcp2bJBLRiuqiL6Cx3ayYKjwddUfACuo+uY+CPo8nFvQusNHpj6BY4z8ikhf0PtObI+Cu9r8g/QV2Wt8mCcZzeavJwoX0fX0dmkHyD+gWOy8Z0Ad+V1tGbhD+iF6YZ7/30xPEfQ3OKugT4Ye3CUWzbVUVPmkyem5voDGmSLC7n58PP2g12D/UenclnHgUnrs/MUx28y9TWU5thneUd5tE+aW6Qk58zD1mN6hp9ZfCeQlcp3KW2//8MRPSSvglmy4uGCrjauHOhqZDaCfjX0JgDc4NcD1hrON8ie5f16joYq8xNDo4TcAjOXTCX4L1nx5kFH3lF82/yiXwK6HHTPwJHjtm27I/AdGawAv5SZsGPl3PsZ5lBB28ZjEvk7fwfDniLKu534F+EJ0OGEeZziLd0/FVbD/474EiRTYxfhDmNMa9BdDgYvfRGtYnnJr7XwK7iPgvXNFivyXkfne/wvW0cb17q+uRj5mvI+jzcOWoW6U+jvwz/e2C8B/+DSfDf8+o7c73J2zTaO3COaY63cHILkG3MjmqdvlW+p+irB3sdTxnePM3ZHHcr8H9ESzHer5DHODUlzO0emg7R05r3McycJMklrD9k6+ZsCt9feP94XmOn/gF0KNmB"
FAC=float(R42_G_WIN//8)*65536.0*(F6_C*SG_REF*0.125)/(2.0**128)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
K42=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612264206C001,0x202612264206C102,0x202612264206C203)
BWL=(0x41D78F0C,0xEED17CA2,0x6A095417,0x33333333,0x44444457,0x55555555,0x00086C30,0x77777777,0x1168D11B,0x5AD2C480,0x1C819E82,0x4002B804,0x04014882,0x191D0CC1,0x8F7E7C78,0xE15D9280)
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def _mk_s0i():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=_s0(1<<j)
  for i in range(32):
   if(y>>i)&1:A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if(A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and((A[r]>>c)&1):A[r]^=A[c];I[r]^=I[c]
 cs=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)];o=[]
 for b in range(4):
  t=[0]*256
  for k in range(8):
   c=cs[b*8+k];s=1<<k
   for v in range(s):t[v|s]=t[v]^c
  o.append(tuple(t))
 return tuple(o)
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
s0i=lambda y:S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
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
def sw18(st):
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
 A17=(u[0]&(~CXA&M32))|RAPM;db=u[1]&(~MA19&M32);gb=u[2]&(~ME20&M32);hb=u[3]&(~ME19&M32);ER15=u[4];AL15=u[5]
 return(RCA,A17,db|A1_19,AL15,RCE,gb|E1_20,hb|ME19,(ER15+DE18)&M32),(RCA,A17,db|A2_19,AL15^B31,RCE,gb|E2_20,hb,ER15)
CW7=(BWL[15]+BWL[6])&M32;CW5=(BWL[14]+_s0(BWL[6]))&M32;CW4=BWL[13]
CW3=(_s1(RW17)+BWL[12])&M32;CW2=(_s1(RW16)+BWL[11])&M32;CW1=(_s1(BWL[15])+BWL[10])&M32;CW0=(_s1(BWL[14])+BWL[9])&M32
def live_r42(ci,st,n0,bf):
 bL,bR=build_core(ci);dEt=(0x01F00040,0,0,B31);cur=[];m32=M32;k19=K42[19];k20=K42[20]
 for _ in range(n0):
  st,w18=sw18(st);st,z=r64(st);w19=z&m32
  L2=stp((bL[0]+w18)&m32,bL[1],bL[2],bL[3],(bL[4]+w18)&m32,bL[5],bL[6],bL[7],w19,k19)
  R2=stp((bR[0]+w18)&m32,bR[1],bR[2],bR[3],(bR[4]+w18)&m32,bR[5],bR[6],bR[7],w19,k19)
  if chk(L2,R2,k20,dEt[0]):cur.append((L2,R2,w18,w19,0,0,0))
 for si in(1,2,3):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K42[19+si],K42[20+si],dEt[si],bf[si]
  for L2,R2,w18,w19,w20,w21,w22 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m32;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w18,w19,w if si==1 else w20,w if si==2 else w21,w if si==3 else w22))
  cur=nxt
 hits=berr=0
 for L2,R2,w18,w19,w20,w21,w22 in cur:
  W=list(BWL)+[0]*26
  W[7]=s0i((w22-_s1(w20)-CW7)&m32);W[5]=(w21-_s1(w19)-CW5)&m32;W[4]=(w20-_s1(w18)-CW4-_s0(W[5]))&m32
  W[3]=(w19-CW3-_s0(W[4]))&m32;W[2]=(w18-CW2-_s0(W[3]))&m32;W[1]=(RW17-CW1-_s0(W[2]))&m32;W[0]=(RW16-CW0-_s0(W[1]))&m32
  for t in range(16,42):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:23]!=[RW16,RW17,w18,w19,w20,w21,w22]:berr+=1;continue
  okt=True
  for rs in(23,24,25):
   L2=stp(*L2,W[rs],K42[rs]);R2=stp(*R2,W[rs],K42[rs]);Lc=stp(*L2,0,K42[rs+1]);Rc=stp(*R2,0,K42[rs+1])
   if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]:okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[26],K42[26]),W[27],K42[27]);R2=stp(*stp(*R2,W[26],K42[26]),(W[27]+B31)&m32,K42[27])
  for rq in range(28,42):L2=stp(*L2,W[rq],K42[rq]);R2=stp(*R2,W[rq],K42[rq])
  if L2==R2:hits+=1
 return st,hits,berr,hits/float(n0*bf[1]*bf[2]*bf[3])
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<HH",raw,4*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr42=tf27=0
 for ci,(r42,f27) in enumerate(prows):
  coh=ci//96;pi=r42/DEN;gi=1.0-math.exp(-FAC*pi);tr42+=r42;tf27+=f27
  cl.append(json.dumps({"core":ci,"cohort":coh,"r42":r42,"f27":f27,"p_pin":round(pi,16),"g1_i":round(gi,10)},separators=(",",":")))
  g1s.append(gi);cb[coh].append(-math.log2(pi));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99s=1.0-(0.01/3.0)**(1.0/96.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=1.0-math.exp(-LAM_LCB*(1.0-d99)*min(g1s))-5e-5
 pst=1.0-math.exp(-LAM_LCB*(1.0-d99s)*(sum(min(c) for c in cg)/3.0))-5e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=1.0-math.exp(-LAM_LCB*(gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0))))-5e-5
 cmin=min(1.0-math.exp(-LAM_LCB*(1.0-d99c)*min(c))-5e-5 for c in cg)
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(pst,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf27/float(tr42),6)
def main():
 t0=time.perf_counter();pl=json.loads(sys.stdin.read());pok,pdok,pos,pst,peb,cmin,af,t90,f27r=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  sd=int.from_bytes(hashlib.sha256(sb+EID+struct.pack(">QQ",ti,0)).digest()[:8],"big")
  if ti==0:
   st=sd^0x483652343250414E;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   rh=rb=0;ps=[]
   for ci in sel:st,hts,ber,ph=live_r42(ci,st,1536,(1,1024,32,8));rh+=hts;rb+=ber;ps.append(ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pst,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f27_given_42r":f27r,"live_cores":6,"live_r42_hits":rh,"live_biject_err":rb,"live_p_mean_e9":round(1e9*sum(ps)/6.0,6),"complete":1}
  else:
   ci=sd%288;st,hts,ber,ph=live_r42(ci,sd^0x483652343250414F,96,(1,256,32,8))
   obs={"core_id":ci,"N0_live":96,"r42_hits_live":hts,"p_hat_live_e9":round(1e9*ph,6),"biject_err":ber,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r42_h6_panel_provenance] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
