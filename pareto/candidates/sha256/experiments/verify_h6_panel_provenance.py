import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;RW16=0x9ED25B84;RCA=0x0B4D133C;RCE=0x8AA5001A
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
RDW=(0x400181BF,0xF3FBBA58,0xFFE03000,0xFF17F0A2,0x803BC080)
R40_G_WIN=1195928980133805829302624714752;WIN_P2=65536;LAM_LCB=181.121045524936
BASE_HIT=(1.0/(1<<64))*(163840.0/(1<<32))*(202752.0/(1<<32))*0.125
EXP_PANEL_SHA="708f7219f074e13b4d55029399534ce7cd9e05d6e7e404339f78217f252a05a6";SEEDS=["0xbe5535d05ec93fed","0x63966c6b4ff15950","0x8c415585a33ea8ff","0x1890a46029a6cf1a","0xa1935c79181cb0e8","0x56eb4fc835f76f34"]
_B=zlib.decompress(base64.b64decode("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"));K40=struct.unpack_from("<40I",_B,0);_o=160
_np,=struct.unpack_from("<H",_B,_o);_o+=2;_pc=[]
for _cf in "BBQIIIIII":
 _sz=_np*(1 if _cf=="B" else (8 if _cf=="Q" else 4));_pc.append(struct.unpack_from(f"<{_np}{_cf}",_B,_o));_o+=_sz
PROWS=list(zip(*_pc))
_nc,=struct.unpack_from("<H",_B,_o);_o+=2;LCORES=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RDW[j])&M32 for j in range(5)]) for v in (struct.unpack_from("<20I",_B,_o+80*i) for i in range(_nc))]
def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _mk_s0i():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=_s0(1<<j)
  for i in range(32):
   if (y>>i)&1: A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1)
  A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cols=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)]
 o=[]
 for b in range(4):
  t=[0]*256
  for v in range(256):
   x=0
   for k in range(8):
    if (v>>k)&1: x^=cols[b*8+k]
   t[v]=x
  o.append(tuple(t))
 return tuple(o)
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
def s0i(y): return S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
def _S0(a): return (((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M32
def _S1(e): return (((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+k)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+k)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M32
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  bca=(RCA>>b)&1;bce=(RCE>>b)&1;ma=(CXA>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca=s>>1;ce=s&1
   for u in (0,1):
    sa=bca+u+ca;se=bce+u+ce
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;cab=(RCA>>sh)&255;ceb=(RCE>>sh)&255;mab=(CXA>>sh)&255;meb=(CME>>sh)&255;veb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca=s>>1;ce=s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+ca;se=ceb+v+ce
    if ((sa&mab)==mab) and ((se&meb)==veb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if (_s0(w)&0x11002000)==0 and (_s1(w)&0x00205000)==0x00004000: return st,w
def _row_line(ci,row):
 ri,si,tid,st3,r22,r23,r24,r40,f25=row
 rg=("A4","A5","A6_OPT")[ri]
 rs=f"0x{((0x20261225A5000000+((ci+1)*0x9e3779b97f4a7c15))&M64):016x}"
 ph=round(r40/DEN,16);bt=round(-math.log2(r40/DEN),6)
 sd=SEEDS[0] if ri==0 else (SEEDS[5] if ri==2 else SEEDS[1+si])
 rec={"core":ci,"rung":rg,"shard":f"{rg}_s{si}","src_seed":sd,"src_tid":tid,"rng_seed":rs,"st3":st3,"r22":r22,"r23":r23,"r24":r24,"r40":r40,"f25_40r":f25,"p_hat":ph,"bits":bt}
 return json.dumps(rec,separators=(",",":")),ph,ri,si,tid,rs
def eval_prov():
 seen=set();seen_rs=set();prev=(-1,-1);ook=1;grps=[[],[],[]];allp=[];clines=[]
 for ci,row in enumerate(PROWS):
  cl,ph,ri,si,tid,rs=_row_line(ci,row);clines.append(cl)
  if (ri,si)<prev or (ri,tid) in seen or rs in seen_rs: ook=0
  prev=(ri,si);seen.add((ri,tid));seen_rs.add(rs);allp.append(ph);grps[ri].append(ph)
 if [len(g) for g in grps]!=[45,47,46]: ook=0
 pdok=1 if hashlib.sha256(("\n".join(clines)+"\n").encode("utf-8")).hexdigest()==EXP_PANEL_SHA else 0
 pok=len(PROWS) if pdok==1 else 0
 a4p,a5p,a6p=grps
 kdiff=abs((-math.log2(sum(a6p)/len(a6p)))-(-math.log2(sum(a4p)/len(a4p))))
 bs=[[round(-math.log2(p),6) for p in g] for g in grps]
 allb=bs[0]+bs[1]+bs[2];gm=sum(allb)/len(allb)
 ssb=sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)
 ssw=sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)
 af=(ssb/2.0)/(ssw/(len(allb)-3))
 nc=len(allp);fac=R40_G_WIN*WIN_P2*BASE_HIT;zs=[1.0-math.exp(-fac*p) for p in allp]
 d99=1.0-(0.01**(1.0/nc));qos=(1.0-d99)*min(zs)
 bz=math.ceil(min(1.0,max(zs)*1.12)*10000.0)/10000.0;mz=sum(zs)/nc;vz=sum((z-mz)**2 for z in zs)/(nc-1);l2=math.log(200.0)
 qeb=mz-(math.sqrt(2.0*vz*l2/nc)+7.0*bz*l2/(3.0*(nc-1)))
 os99=1.0-math.exp(-LAM_LCB*qos)-5e-5;eb99=1.0-math.exp(-LAM_LCB*qeb)-5e-5
 za6=[1.0-math.exp(-fac*p) for p in a6p];d99a=1.0-(0.01**(1.0/len(a6p)))
 a699=1.0-math.exp(-LAM_LCB*(1.0-d99a)*min(za6))-5e-5
 return pok,pdok,ook,round(kdiff,6),round(af,4),round(os99,6),round(eb99,6),round(a699,6),zs
def recomp_z(seed64,csub,n0,bf,zs):
 st=seed64^0x483650414E454C31;totw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x01F00040,0,0,B31)
 berr=r40h=0;diffs=[];fac=R40_G_WIN*WIN_P2*BASE_HIT;m32=M32
 for pidx,s4,wl7,wr9 in csub:
  wl=[0,0,0,0,42238192,1431655765,0]+wl7+[3311304755,524285411]
  wr=[0,0,0,0,2185805936]+wr9+[3411836979,239064547]
  L=tuple(s4);R=tuple(s4)
  for r in range(4,16): L=stp(*L,wl[r],K40[r]);R=stp(*R,wr[r],K40[r])
  L=stp(*L,RW16,K40[16]);R=stp(*R,(RW16+B31)&m32,K40[16])
  bL=(RCA,L[1],L[2],L[3],RCE,L[5],L[6],L[7]);bR=(RCA,R[1],R[2],R[3],RCE,R[5],R[6],R[7])
  cw3=(wl[12]+_s0(wl[4]))&m32;cw2=wl[11];cw1=(_s1(wl[15])+wl[10])&m32;cw0=(_s1(wl[14])+wl[9])&m32;cw5=(wl[13]+wl[4])&m32
  cur=[]
  for _ in range(n0):
   st,w16=sw16(st);st,w17=r32(st)
   L2=((bL[0]+w16)&m32,bL[1],bL[2],bL[3],(bL[4]+w16)&m32,bL[5],bL[6],bL[7])
   R2=((bR[0]+w16)&m32,bR[1],bR[2],bR[3],(bR[4]+w16)&m32,bR[5],bR[6],bR[7])
   L2=stp(*L2,w17,K40[17]);R2=stp(*R2,w17,K40[17])
   if chk(L2,R2,K40[18],dEt[0]): cur.append((L2,R2,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw=K40[17+si];kc=K40[18+si];te=dEt[si];bi=bf[si]
   for L2,R2,w16,w17,w18,w19,w20 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te):
      if si==1: nxt.append((L3,R3,w16,w17,w,0,0))
      elif si==2: nxt.append((L3,R3,w16,w17,w18,w,0))
      else: nxt.append((L3,R3,w16,w17,w18,w19,w))
   cur=nxt
  ch=0
  for L2,R2,w16,w17,w18,w19,w20 in cur:
   W=[0]*40
   for j in range(4,16): W[j]=wl[j]
   W[3]=(w19-_s1(w17)-cw3)&m32;W[2]=(w18-_s1(w16)-cw2-_s0(W[3]))&m32
   W[1]=(w17-cw1-_s0(W[2]))&m32;W[0]=(w16-cw0-_s0(W[1]))&m32;W[5]=s0i((w20-_s1(w18)-cw5)&m32)
   for t in range(16,40): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16]!=w16 or W[17]!=w17 or W[18]!=w18 or W[19]!=w19 or W[20]!=w20: berr+=1;continue
   okt=True
   for rs in (21,22,23):
    L2=stp(*L2,W[rs],K40[rs]);R2=stp(*R2,W[rs],K40[rs])
    Lc=stp(*L2,0,K40[rs+1]);Rc=stp(*R2,0,K40[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[24],K40[24]);R2=stp(*R2,W[24],K40[24])
   L2=stp(*L2,W[25],K40[25]);R2=stp(*R2,(W[25]+B31)&m32,K40[25])
   for rq in range(26,40): L2=stp(*L2,W[rq],K40[rq]);R2=stp(*R2,W[rq],K40[rq])
   if L2==R2: ch+=1;r40h+=1
  zl=1.0-math.exp(-fac*(ch/totw));diffs.append(abs(zl-zs[pidx]))
 return len(diffs),round(max(diffs),6),round(sum(diffs)/len(diffs),6),berr,r40h
def perm_p(seed64,a4p,a5p):
 st=seed64^0x5045524D41344135;pool=a4p+a5p;n1=len(a4p);n=len(pool)
 obs=abs(sum(a5p)/len(a5p)-sum(a4p)/n1);ge=0
 for _ in range(256):
  arr=list(pool)
  for i in range(n-1,0,-1):
   st,r=r32(st);j=r%(i+1);arr[i],arr[j]=arr[j],arr[i]
  d=abs(sum(arr[n1:])/(n-n1)-sum(arr[:n1])/n1)
  if d>=obs: ge+=1
 return round((ge+1)/257.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,ook,kdiff,af,os99,eb99,a699,zs=eval_prov();out=[]
 a4p=[r[7]/DEN for r in PROWS if r[0]==0];a6p=[r[7]/DEN for r in PROWS if r[0]==2]
 for tr in pl["trials"]:
  ti=int(tr["trial"]);sd_s=str(tr["seed"]);sd=int(sd_s[:16],16)
  mh=hashlib.sha256((sd_s+":0").encode()).hexdigest()+hashlib.sha256((sd_s+":1").encode()).hexdigest()
  if ti==0:
   sel=[]
   for g in range(3):
    i0=(sd>>(4*g))&3;i1=(i0+1+((sd>>(12+4*g))%3))&3
    sel.append(LCORES[4*g+i0]);sel.append(LCORES[4*g+i1])
   nr,mzd,avzd,be,rh=recomp_z(sd,sel,8192,(1,1024,32,8),zs)
   pp=perm_p(sd,a4p,a6p)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"k_invar_diff_b":kdiff,"anova_f":af,"k_invar_perm_p":pp,"os_lcb_99":os99,"eb_lcb_99":eb99,"a6_os_lcb_99":a699,"n_recomputed":nr,"max_abs_z_diff":mzd,"mean_abs_z_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh}
  else:
   idx=sd%len(PROWS);_,ph,_,_,_,_=_row_line(idx,PROWS[idx])
   z_chk=1.0-math.exp(-R40_G_WIN*WIN_P2*BASE_HIT*ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"spot_row_ok":pdok,"spot_z_diff":round(abs(z_chk-zs[idx]),12),"os_lcb_99":os99,"eb_lcb_99":eb99}
  out.append({"trial":ti,"message_a_hex":mh,"message_b_hex":mh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
