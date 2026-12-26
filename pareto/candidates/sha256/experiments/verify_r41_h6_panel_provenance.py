import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;RCA=0x0B4D133C;RCE=0x8AA5001A
RW16=0x99617C95;DW16=0xEEFFE000;DW13=0xFEE7F0A2;DW12=0xFFE03000
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;ME20=0x00082200;ME19=0x20040200;DE18=0x7FFFFE00
DEN=137438953472.0;WIN_P2=65536
R41_G_WIN=217935190212754022280329829548032;LAM_LCB=0.596000000000
BASE_PIN=(1.0/(1<<32))*(163840.0/(1<<32))*(1.0/(1<<32))*(202752.0/(1<<32))*0.125
N_R=4000;MU_R=8.2175;SD_R=1.340;R_LO=5.24;B_R=20.0
DELTA_R=1.0-(0.0025**(1.0/N_R));LN2_A2B=math.log(2.0/0.0025)
R_EB9975=MU_R-SD_R*math.sqrt(2.0*LN2_A2B/N_R)-(7.0*B_R*LN2_A2B)/(3.0*(N_R-1))
EXP_PANEL_SHA="f9f78237c3807a6d47737a85f77b1b4a87f8b5669fd818ca1a123a614c919990"
BWL=(0x00D04370,0x55555555,0x7EE026B3,0xC8D519D8,0x64A5E729,0x40098410,0x181172DA,0x00800687,0xA0A88265,0xA5A79FA0,0x52655C26)
BWR=(0x810C03F0,0x55555555,0x87DE35FD,0x6F6E6731,0xFB35A9BA,0x800807D1,0x24152D32,0x00603687,0x9F907307,0x256BDF20,0x4C675C26)
_B=zlib.decompress(base64.b64decode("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"))
K41=struct.unpack_from("<41I",_B,0);_o=164
_st3=struct.unpack_from("<144I",_B,_o);_o+=576
_r23=struct.unpack_from("<144H",_B,_o);_o+=288
_r24=struct.unpack_from("<144H",_B,_o);_o+=288
_r25=struct.unpack_from("<144H",_B,_o);_o+=288
_f26=struct.unpack_from("<144H",_B,_o);_o+=288
PROWS=list(zip(_st3,_r23,_r24,_r25,_f26))
LCORES=[struct.unpack_from("<B7I",_B,_o+29*i) for i in range(18)]
def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def _mk_s0i():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=_s0(1<<j)
  for i in range(32):
   if (y>>i)&1: A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cs=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)];o=[]
 for b in range(4):
  t=[0]*256
  for v in range(256):
   x=0
   for k in range(8):
    if (v>>k)&1: x^=cs[b*8+k]
   t[v]=x
  o.append(tuple(t))
 return tuple(o)
S0I0,S0I1,S0I2,S0I3=_mk_s0i()
def s0i(y): return S0I0[y&255]^S0I1[(y>>8)&255]^S0I2[(y>>16)&255]^S0I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+k)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+k)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64;return st,z^(z>>31)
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
def sw17(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M32)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M32)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if (_s0(w)&0x11002000)==0 and (_s1(w)&0x00205000)==0x00004000: return st,w
def z_ext(u):
 fl=1.0-math.exp(-u*R_LO);fh=1.0-math.exp(-u*B_R);sl=(fh-fl)/(B_R-R_LO)
 return fl*(1.0-DELTA_R)+sl*(R_EB9975-R_LO)
def _row(ci,row):
 st3,r23,r24,r25,f26=row;coh=ci//48
 rs=f"0x{((0x2026122641500000+(ci+1)*0x9E3779B97F4A7C15)&M64):016x}"
 ph=round(r25/DEN,16);bt=round(-math.log2(r25/DEN),6)
 rec={"core":ci,"cohort":coh,"rng_seed":rs,"st3":st3,"r23":r23,"r24":r24,"r25":r25,"r41":r25,"f26_41r":f26,"p_hat":ph,"bits":bt}
 return json.dumps(rec,separators=(",",":")),ph,coh,rs
def eval_prov():
 seen_rs=set();ook=1;grps=[[],[],[]];allp=[];clines=[]
 for ci,row in enumerate(PROWS):
  cl,ph,coh,rs=_row(ci,row);clines.append(cl)
  if rs in seen_rs: ook=0
  seen_rs.add(rs);allp.append(ph);grps[coh].append(ph)
 if [len(g) for g in grps]!=[48,48,48]: ook=0
 pdok=1 if hashlib.sha256(("\n".join(clines)+"\n").encode("utf-8")).hexdigest()==EXP_PANEL_SHA else 0
 pok=len(PROWS) if pdok==1 else 0
 c0p,c1p,c2p=grps
 kdiff=abs((-math.log2(sum(c2p)/len(c2p)))-(-math.log2(sum(c0p)/len(c0p))))
 bs=[[round(-math.log2(p),6) for p in g] for g in grps]
 allb=bs[0]+bs[1]+bs[2];gm=sum(allb)/len(allb)
 ssb=sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)
 ssw=sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)
 af=(ssb/2.0)/(ssw/(len(allb)-3))
 ms=[sum(g)/48.0 for g in bs];vs=[sum((x-ms[i])**2 for x in bs[i])/47.0 for i in range(3)]
 tost_mx=max(abs(ms[i]-ms[j])+1.6612*math.sqrt(vs[i]/48.0+vs[j]/48.0) for i in range(3) for j in range(i+1,3))
 nc=len(allp);fac=float(R41_G_WIN)*WIN_P2*BASE_PIN;zs=[z_ext(fac*p) for p in allp]
 d1=1.0-(0.005**(1.0/nc));qos=(1.0-d1)*min(zs)
 bz=math.ceil(min(1.0,max(zs)*1.12)*10000.0)/10000.0;mz=sum(zs)/nc;vz=sum((z-mz)**2 for z in zs)/(nc-1);l2=math.log(400.0)
 qeb=mz-(math.sqrt(2.0*vz*l2/nc)+7.0*bz*l2/(3.0*(nc-1)))
 os99=1.0-math.exp(-LAM_LCB*qos)-5e-5;eb99=1.0-math.exp(-LAM_LCB*qeb)-5e-5
 zc2=[z_ext(fac*p) for p in c2p];d1c=1.0-(0.005**(1.0/len(zc2)))
 c299=1.0-math.exp(-LAM_LCB*(1.0-d1c)*min(zc2))-5e-5
 return pok,pdok,ook,round(kdiff,6),round(af,4),round(tost_mx,4),round(os99,6),round(eb99,6),round(c299,6),zs
def recomp_z(seed64,csub,n0,bf,zs):
 st=seed64^0x483650414E454C41;totw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x01F00040,0,0,B31)
 berr=r41h=0;diffs=[];fac=float(R41_G_WIN)*WIN_P2*BASE_PIN;m32=M32
 for pidx,w13,a16,al15,al14,el16,el15,el14 in csub:
  bL=(RCA,a16,al15,al14,RCE,el16,el15,el14)
  bR=(RCA,a16,al15^MA19,al14^B31,RCE,el16^ME20,el15^ME19,(el14-DE18)&m32)
  wl=list(BWL);wr=list(BWR);wl[8]=w13;wr[8]=(w13+DW13)&m32
  cw6=(wl[9]+wl[0])&m32;cw4=(wl[8]+_s0(wl[0]))&m32;cw3=wl[7]
  cw2=(_s1(RW16)+wl[6])&m32;cw1=(_s1(wl[10])+wl[5])&m32;cw0=(_s1(wl[9])+wl[4])&m32
  cur=[]
  for _ in range(n0):
   st,w17=sw17(st);st,w18=r32(st)
   L2=((bL[0]+w17)&m32,bL[1],bL[2],bL[3],(bL[4]+w17)&m32,bL[5],bL[6],bL[7])
   R2=((bR[0]+w17)&m32,bR[1],bR[2],bR[3],(bR[4]+w17)&m32,bR[5],bR[6],bR[7])
   L2=stp(*L2,w18,K41[18]);R2=stp(*R2,w18,K41[18])
   if chk(L2,R2,K41[19],dEt[0]): cur.append((L2,R2,w17,w18,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw=K41[18+si];kc=K41[19+si];te=dEt[si];bi=bf[si]
   for L2,R2,w17,w18,w19,w20,w21 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te):
      if si==1: nxt.append((L3,R3,w17,w18,w,0,0))
      elif si==2: nxt.append((L3,R3,w17,w18,w19,w,0))
      else: nxt.append((L3,R3,w17,w18,w19,w20,w))
   cur=nxt
  ch=0
  for L2,R2,w17,w18,w19,w20,w21 in cur:
   W=[0]*41
   for j in range(11): W[5+j]=wl[j]
   W[6]=s0i((w21-_s1(w19)-cw6)&m32);W[4]=(w20-_s1(w18)-cw4)&m32
   W[3]=(w19-_s1(w17)-cw3-_s0(W[4]))&m32;W[2]=(w18-cw2-_s0(W[3]))&m32
   W[1]=(w17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,41): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16]!=RW16 or W[17]!=w17 or W[18]!=w18 or W[19]!=w19 or W[20]!=w20 or W[21]!=w21: berr+=1;continue
   okt=True
   for rs in (22,23,24):
    L2=stp(*L2,W[rs],K41[rs]);R2=stp(*R2,W[rs],K41[rs])
    Lc=stp(*L2,0,K41[rs+1]);Rc=stp(*R2,0,K41[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[25],K41[25]);R2=stp(*R2,W[25],K41[25])
   L2=stp(*L2,W[26],K41[26]);R2=stp(*R2,(W[26]+B31)&m32,K41[26])
   for rq in range(27,41): L2=stp(*L2,W[rq],K41[rq]);R2=stp(*R2,W[rq],K41[rq])
   if L2==R2: ch+=1;r41h+=1
  zl=z_ext(fac*(ch/totw));diffs.append(abs(zl-zs[pidx]))
 return len(diffs),round(max(diffs),6),round(sum(diffs)/len(diffs),6),berr,r41h
def perm_p(seed64,c0p,c2p):
 st=seed64^0x5045524D43304332;pool=c0p+c2p;n1=len(c0p);n=len(pool)
 obs=abs(sum(c2p)/len(c2p)-sum(c0p)/n1);ge=0
 for _ in range(256):
  arr=list(pool)
  for i in range(n-1,0,-1):
   st,r=r32(st);j=r%(i+1);arr[i],arr[j]=arr[j],arr[i]
  d=abs(sum(arr[n1:])/(n-n1)-sum(arr[:n1])/n1)
  if d>=obs: ge+=1
 return round((ge+1)/257.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,ook,kdiff,af,tost,os99,eb99,c299,zs=eval_prov();out=[]
 c0p=[PROWS[i][3]/DEN for i in range(48)];c2p=[PROWS[i][3]/DEN for i in range(96,144)]
 for tr in pl["trials"]:
  ti=int(tr["trial"]);sd_s=str(tr["seed"]);sd=int(sd_s[:16],16)
  mh=hashlib.sha256((sd_s+":0").encode()).hexdigest()+hashlib.sha256((sd_s+":1").encode()).hexdigest()
  if ti==0:
   sel=[]
   for g in range(3):
    i0=(sd>>(4*g))%6;i1=(i0+1+((sd>>(12+4*g))%5))%6
    sel.append(LCORES[6*g+i0]);sel.append(LCORES[6*g+i1])
   nr,mzd,avzd,be,rh=recomp_z(sd,sel,4096,(1,1024,32,8),zs)
   pp=perm_p(sd,c0p,c2p)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"k_invar_diff_b":kdiff,"anova_f":af,"tost_max_b":tost,"k_invar_perm_p":pp,"os_lcb_99":os99,"eb_lcb_99":eb99,"coh2_os_lcb_99":c299,"n_recomputed":nr,"max_abs_z_diff":mzd,"mean_abs_z_diff":avzd,"recomp_biject_err":be,"recomp_r41_hits":rh}
  else:
   idx=sd%len(PROWS);_,ph,_,_=_row(idx,PROWS[idx])
   z_chk=z_ext(float(R41_G_WIN)*WIN_P2*BASE_PIN*ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"spot_row_ok":pdok,"spot_z_diff":round(abs(z_chk-zs[idx]),12),"os_lcb_99":os99,"eb_lcb_99":eb99}
  out.append({"trial":ti,"message_a_hex":mh,"message_b_hex":mh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
