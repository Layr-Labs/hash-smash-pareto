import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;RCA=0xB4D133C;RCE=0x8AA5001A
RW17=0x9F925B84;RW16=0xFD0C39AD;DW16=0xEEFFE000;CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x2000040;A2_19=0x20140200;ME20=0x82200;E1_20=0x200;E2_20=0x82000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50081084;C2M=0x50A11494;C2V=0x40001084;C4V=0x40000200
DEN=137438953472.0;SG_REF=190464.0;F5_C=18112.0;R41_G_WIN=134336490885586375756260747247616;LAM_LCB=1.490000000000
FAC=float(R41_G_WIN)*65536*(F5_C*SG_REF*0.125)/(2.0**128)
EXP_PANEL_SHA="0c02635a563a2d771a3748381d82ee0f6b76469b6afc0738f0839f44a068c9ac"
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179)
K41=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612264106C001,0x202612264106C102,0x202612264106C203)
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004);G5=(0x80,0x20801,0x440000,0x840801,0x40800204)
BWL=(0x3A09687C,0x55555555,0xA73CBF81,0x300684ED,0xE3AF1660,0xCE929A26,0x8DF3F981,0x4A4E6110,0x8F387479,0x79FF8282,0x956A1434)
F13=tuple(sorted(0x8F387479^(G5[0] if m&1 else 0)^(G5[1] if m&2 else 0)^(G5[2] if m&4 else 0)^(G5[3] if m&8 else 0)^(G5[4] if m&16 else 0) for m in range(32)))
_B=zlib.decompress(base64.b64decode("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"))
PROWS=[struct.unpack_from("<IHHHH",_B,12*i) for i in range(288)]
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
K6=tuple(RW16^(B6[0] if j&1 else 0)^(B6[1] if j&2 else 0)^(B6[2] if j&4 else 0)^(B6[3] if j&8 else 0)^(B6[4] if j&16 else 0)^(B6[5] if j&32 else 0) for j in range(64))
LW=24;LM=(1<<LW)-1;XM=tuple(sum(LM<<(LW*p) for p in range(64) if not((p>>k)&1)) for k in range(6))
def _xp(v,pc):
 if v and pc:
  for k in range(6):
   if(pc>>k)&1:m=XM[k];sh=LW<<k;v=((v&m)<<sh)|((v>>sh)&m)
 return v
S0B,S1B=(13,24,28),(12,14,21)
PCOL=tuple(sum((((_s0(1<<b)>>S0B[k])&1)<<k)|(((_s1(1<<b)>>S1B[k])&1)<<(3+k)) for k in range(3)) for b in range(32))
PTGT=sum((((_s0(RW17)>>S0B[k])&1)<<k)|(((_s1(RW17)>>S1B[k])&1)<<(3+k)) for k in range(3))
def sg_dp(CA,CE):
 v0=v1=v2=v3=1<<(LW*PTGT);dp=[None]*33;dp[32]=(v0,v1,v2,v3)
 for b in range(31,-1,-1):
  ca,ce,xa,ap,me,ve=(CA>>b)&1,(CE>>b)&1,(CXA>>b)&1,(RAPM>>b)&1,(CME>>b)&1,(CVE>>b)&1;pc=PCOL[b]
  ov=(v0,v1,v2,v3);pv=(_xp(v0,pc),_xp(v1,pc),_xp(v2,pc),_xp(v3,pc));nv=[0]*4
  for s in range(4):
   sA0=ca+(s>>1);sE0=ce+(s&1);acc=0
   if(not xa or(sA0&1)==ap) and(not me or(sE0&1)==ve):acc+=ov[((sA0>>1)<<1)|(sE0>>1)]
   sA1=sA0+1;sE1=sE0+1
   if(not xa or(sA1&1)==ap) and(not me or(sE1&1)==ve):acc+=pv[((sA1>>1)<<1)|(sE1>>1)]
   nv[s]=acc
  v0,v1,v2,v3=nv;dp[b]=(v0,v1,v2,v3)
 return v0&LM,dp
def sg_draw(dp,CA,CE,st):
 st,z=r64(st);pk=z%(dp[0][0]&LM);cs=par=w=0
 for b in range(32):
  ca,ce,xa,ap,me,ve=(CA>>b)&1,(CE>>b)&1,(CXA>>b)&1,(RAPM>>b)&1,(CME>>b)&1,(CVE>>b)&1
  sA0=ca+(cs>>1);sE0=ce+(cs&1);ns0=((sA0>>1)<<1)|(sE0>>1)
  w0=((dp[b+1][ns0]>>(LW*par))&LM) if((not xa or(sA0&1)==ap) and(not me or(sE0&1)==ve)) else 0
  if pk<w0:cs=ns0
  else:pk-=w0;w|=1<<b;sA1=sA0+1;sE1=sE0+1;cs=((sA1>>1)<<1)|(sE1>>1);par^=PCOL[b]
 return st,w
def build_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 A16=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL15,AR15=db|A1_19,db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL16,ER16=gb|(E1_20|C2V),gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL15,ER15=hb|ME19,hb
 ER14=u[4]|C4V;EL14=(ER14+DE18)&M32;AL14=u[5];AR14=AL14^B31;A17,E17=(RCA+RW17)&M32,(RCE+RW17)&M32
 a17s=(A17-_S0(A16))&M32;mj=lambda a,b,c:(a&b)^(a&c)^(b&c);ch=lambda e,f,g:(e&f)^((~e&M32)&g)
 t17L,t17R=(a17s-mj(A16,AL15,AL14))&M32,(a17s-mj(A16,AR15,AR14))&M32;AL13,AR13=(E17-t17L)&M32,(E17-t17R)&M32
 EL13=(t17L-_S1(EL16)-ch(EL16,EL15,EL14)-K41[17]-RW17)&M32;ER13=(t17R-_S1(ER16)-ch(ER16,ER15,ER14)-K41[17]-((RW17+B31)&M32))&M32
 t16L,t16R=(A16-_S0(AL15)-mj(AL15,AL14,AL13))&M32,(A16-_S0(AR15)-mj(AR15,AR14,AR13))&M32;AL12,AR12=(EL16-t16L)&M32,(ER16-t16R)&M32
 EL12=(t16L-_S1(EL15)-ch(EL15,EL14,EL13)-K41[16]-RW16)&M32;ER12=(t16R-_S1(ER15)-ch(ER15,ER14,ER13)-K41[16]-((RW16+DW16)&M32))&M32
 return(AL15,AL14,AL13,AL12,EL15,EL14,EL13,EL12),(AR15,AR14,AR13,AR12,ER15,ER14,ER13,ER12),F13[ci&31]
def live_jc(ci,st,n0,bf):
 SL16,SR16,w13=build_core(ci);vld=tot=0;cdf=[];dps=[];bLs=[];bRs=[]
 for w16 in K6:
  L=stp(*SL16,w16,K41[16]);R=stp(*SR16,(w16+DW16)&M32,K41[16])
  if L[0]!=R[0] or(L[0]&CXA)!=RAPM or(L[4]^R[4])!=ME20:continue
  L=stp(*L,0,K41[17]);R=stp(*R,B31,K41[17])
  if L[0]!=R[0] or L[4]!=R[4]:continue
  vld+=1;t_,dp=sg_dp(L[0],L[4]);tot+=t_;cdf.append(tot);dps.append((dp,L[0],L[4],w16));bLs.append(L);bRs.append(R)
 R_lv=tot/SG_REF;wl=list(BWL);wl[8]=w13;cw6=(wl[9]+wl[0])&M32;cw4=(wl[8]+_s0(wl[0]))&M32;cw3=wl[7];cw1=(_s1(wl[10])+wl[5])&M32;cw0=(_s1(wl[9])+wl[4])&M32
 dEt=(0x1F00040,0,0,B31);cur=[];m32=M32;br=bisect.bisect_right
 for _ in range(n0):
  st,z=r64(st);mi=br(cdf,z%tot);dp,ca,ce,w16=dps[mi];st,w17=sg_draw(dp,ca,ce,st);st,z=r64(st);w18=z&m32;bL,bR=bLs[mi],bRs[mi]
  L2=stp((bL[0]+w17)&m32,bL[1],bL[2],bL[3],(bL[4]+w17)&m32,bL[5],bL[6],bL[7],w18,K41[18])
  R2=stp((bR[0]+w17)&m32,bR[1],bR[2],bR[3],(bR[4]+w17)&m32,bR[5],bR[6],bR[7],w18,K41[18])
  if chk(L2,R2,K41[19],dEt[0]):cur.append((L2,R2,w16,w17,w18,0,0,0))
 for si in(1,2,3):
  nxt=[]
  if not cur:break
  kw,kc,te,bi=K41[18+si],K41[19+si],dEt[si],bf[si]
  for L2,R2,w16,w17,w18,w19,w20,w21 in cur:
   for _ in range(bi):
    st,z=r64(st);w=z&m32;L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
    if chk(L3,R3,kc,te):nxt.append((L3,R3,w16,w17,w18,w if si==1 else w19,w if si==2 else w20,w if si==3 else w21))
  cur=nxt
 hits=berr=0
 for L2,R2,w16,w17,w18,w19,w20,w21 in cur:
  W=[0]*5+wl+[0]*25;cw2=(_s1(w16)+wl[6])&m32
  W[6]=s0i((w21-_s1(w19)-cw6)&m32);W[4]=(w20-_s1(w18)-cw4)&m32;W[3]=(w19-_s1(w17)-cw3-_s0(W[4]))&m32
  W[2]=(w18-cw2-_s0(W[3]))&m32;W[1]=(w17-cw1-_s0(W[2]))&m32;W[0]=(w16-cw0-_s0(W[1]))&m32
  for t in range(16,41):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
  if W[16:22]!=[w16,w17,w18,w19,w20,w21]:berr+=1;continue
  okt=True
  for rs in(22,23,24):
   L2=stp(*L2,W[rs],K41[rs]);R2=stp(*R2,W[rs],K41[rs]);Lc=stp(*L2,0,K41[rs+1]);Rc=stp(*R2,0,K41[rs+1])
   if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]:okt=False;break
  if not okt:continue
  L2=stp(*stp(*L2,W[25],K41[25]),W[26],K41[26]);R2=stp(*stp(*R2,W[25],K41[25]),(W[26]+B31)&m32,K41[26])
  for rq in range(27,41):L2=stp(*L2,W[rq],K41[rq]);R2=stp(*R2,W[rq],K41[rq])
  if L2==R2:hits+=1
 ph=hits/float(n0*bf[1]*bf[2]*bf[3]);return st,vld,tot,R_lv,hits,berr,ph,R_lv*ph
def eval_panel():
 cl,Rs,pfs,prs,g1s,fb,dfs=[],[],[],[],[],[[],[],[]],[]
 for ci,(sg,pr,pf26,fr,ff26) in enumerate(PROWS):
  coh=ci//96;Rc=sg/SG_REF;fp=fr/DEN;pp=pr/DEN;pri=Rc*fp;gi=1.0-math.exp(-FAC*pri)
  cl.append(json.dumps({"core":ci,"cohort":coh,"valid_w16":64,"sum_sg_64":sg,"R_core":round(Rc,8),"pin_r41":pr,"pin_f26":pf26,"fl_r41":fr,"fl_f26":ff26,"fl_p":round(fp,16),"prod_i":round(pri,16),"g1_i":round(gi,10)},separators=(",",":")))
  Rs.append(Rc);pfs.append(fp);prs.append(pri);g1s.append(gi);fb[coh].append(-math.log2(fp));dfs.append((-math.log2(fp))-(-math.log2(pp)))
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1-0.01**(1/288);d99c=1-0.01**(1/96);l200=math.log(200);gm=sum(g1s)/288;gv=sum((x-gm)**2 for x in g1s)/287
 pos=1-math.exp(-LAM_LCB*(1-d99)*min(g1s))-5e-5;peb=1-math.exp(-LAM_LCB*(gm-(math.sqrt(2*gv*l200/288)+7*l200/(3*287))))-5e-5
 cmin=min(1-math.exp(-LAM_LCB*(1-d99c)*min(g1s[96*g:96*g+96]))-5e-5 for g in range(3))
 Rm,pm,prm=sum(Rs)/288,sum(pfs)/288,sum(prs)/288;Rsd=math.sqrt(sum((x-Rm)**2 for x in Rs)/287);psd=math.sqrt(sum((x-pm)**2 for x in pfs)/287)
 rfl=sum((Rs[i]-Rm)*(pfs[i]-pm) for i in range(288))/(287*Rsd*psd);rl99=math.tanh(math.atanh(rfl)-2.3263478740408408/math.sqrt(285))
 sf100=(Rm*pm-Rsd*psd)/prm;pc100=1-math.exp(-LAM_LCB*(1-d99)*min(1-math.exp(-FAC*p*sf100) for p in prs))-5e-5
 ms=[sum(g)/96 for g in fb];vs=[sum((x-ms[i])**2 for x in fb[i])/95 for i in range(3)]
 tfl=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96) for i in range(3) for j in range(i+1,3))
 return 288 if pdok else 0,pdok,round(pos,6),round(peb,6),round(cmin,6),round(rfl,6),round(rl99,6),round(pc100,6),round(sum(dfs)/288,6),round(tfl,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,pos,peb,cmin,rfl,rl99,pc100,pdf,tfl=eval_panel();out=[]
 for tr in pl["trials"]:
  ti=int(tr["trial"]);sd=int(str(tr["seed"])[:16],16)
  if ti==0:
   st=sd^0x48394A4F494E5430;sel=[96*g+(sd>>(7*g))%96 for g in range(3)]+[96*g+((sd>>(7*g))%96+1+(sd>>(21+7*g))%95)%96 for g in range(3)]
   vtot=rmx=rh=0;Rs=[];ps=[]
   for ci in sel:
    st,vld,tot,R_lv,hts,_,ph,pr=live_jc(ci,st,1536,(1,1024,32,8))
    vtot+=vld;rmx=max(rmx,abs(tot-PROWS[ci][0]));rh+=hts;Rs.append(R_lv);ps.append(pr)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_1f":pos,"p_eb99_1f":peb,"coh_min_p_os99":cmin,"pearson_r_fl":rfl,"fisher_r_l99":rl99,"p_cauchy_rm100":pc100,"paired_diff_b":pdf,"tost_fl_b":tfl,"live_cores":6,"live_valid_w16":vtot,"live_R_mean":round(sum(Rs)/6,6),"live_R_max_err":rmx,"live_r41_hits":rh,"live_prod_e8":round(1e8*sum(ps)/6,6)}
  else:
   ci=sd%288;st,vld,tot,R_lv,hts,ber,ph,pr=live_jc(ci,sd^0x48394A4F494E5431,96,(1,256,32,8))
   obs={"core_id":ci,"valid_w16":vld,"sum_sg_64":tot,"R_live":round(R_lv,6),"R_abs_err":abs(tot-PROWS[ci][0]),"N0_live":96,"r41_hits_live":hts,"p_hat_live_e9":round(1e9*ph,6),"prod_live_e8":round(1e8*pr,6),"biject_err":ber}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
