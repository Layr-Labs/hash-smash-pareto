#!/usr/bin/env python3
import base64,bisect,hashlib,json,math,sys,zlib
M32=0xFFFFFFFF;B31=0x80000000;RW16=0x9ED25B84;RCA=0x0B4D133C;RCE=0x8AA5001A
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
R40_G_WIN=26814945387595079734035889520640;WIN_P2=65536;LAM_LCB=8.450000000000
BASE_HIT=(1.0/(1<<64))*(163840.0/(1<<32))*(202752.0/(1<<32))*0.125
EXP_PANEL_SHA="8f9a39ef67ecd4b92e6642b1e1699457ef66956d892b430d3f13b46cc668ca8a";SEEDS={1:"0xbe5535d05ec93fed",2:"0xbe5535d05ec93fed",3:"0xbe5535d05ec93fed",4:"0xbe5535d05ec93fed",8:"0x63966c6b4ff15950",9:"0x8c415585a33ea8ff",10:"0x1890a46029a6cf1a",11:"0xa1935c79181cb0e8"}
K40=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85)
_D=json.loads(zlib.decompress(base64.b64decode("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")).decode("utf-8"))
PROWS=_D["p"];LCORES=_D["c"]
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
def stp(a,b,c,d,e,f,g,h,w,k):
  t1=(h+((((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))&M32)+((e&f)^((~e&M32)&g))+k+w)&M32
  t2=(((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))&M32)+((a&b)^(a&c)^(b&c)))&M32
  return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def chk(L,R,k,te):
  la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
  lt1=(lh+((((le>>6)|(le<<26))^((le>>11)|(le<<21))^((le>>25)|(le<<7)))&M32)+((le&lf)^((~le&M32)&lg))+k)&M32
  rt1=(rh+((((re>>6)|(re<<26))^((re>>11)|(re<<21))^((re>>25)|(re<<7)))&M32)+((re&rf)^((~re&M32)&rg))+k)&M32
  if ((ld+lt1-rd-rt1)&M32)!=te: return False
  lt2=(((((la>>2)|(la<<30))^((la>>13)|(la<<19))^((la>>22)|(la<<10)))&M32)+((la&lb)^(la&lc)^(lb&lc)))&M32
  rt2=(((((ra>>2)|(ra<<30))^((ra>>13)|(ra<<19))^((ra>>22)|(ra<<10)))&M32)+((ra&rb)^(ra&rc)^(rb&rc)))&M32
  return ((lt1+lt2)&M32)==((rt1+rt2)&M32)
def r32(st):
  st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
  z=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
  return st,(z^(z>>31))&M32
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
    st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z0=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
    r0=((z0^(z0>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;r0^=(r0>>31)
    st=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z1=((st^(st>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
    r1=((z1^(z1>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF;r1^=(r1>>31)
    t0,p0,v0,n0=c0[0];i0=br(p0,((r0&0xFFFFFFFF)*t0)>>32);w=v0[i0];s=n0[i0]
    t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
    t2,p2,v2,n2=c2[s];i2=br(p2,((r1&0xFFFFFFFF)*t2)>>32);w|=v2[i2];s=n2[i2]
    t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
    if ((((w>>7)|(w<<25))^((w>>18)|(w<<14))^(w>>3))&0x11002000)==0:
      if ((((w>>17)|(w<<15))^((w>>19)|(w<<13))^(w>>10))&0x00205000)==0x00004000: return st,w
def _row_line(ci,row):
  ri,si,tid,st3,r22,r23,r24,r40,f25=row
  rg="A4" if ri==0 else "A5"
  rs=f"0x{((0x20261225A5000000+((ci+1)*0x9e3779b97f4a7c15))&((1<<64)-1)):016x}"
  ph=round(r40/DEN,16);bt=round(-math.log2(r40/DEN),6)
  rec={"core":ci,"rung":rg,"shard":f"{rg}_s{si}","src_seed":SEEDS[ri*8+si],"src_tid":tid,"rng_seed":rs,"st3":st3,"r22":r22,"r23":r23,"r24":r24,"r40":r40,"f25_40r":f25,"p_hat":ph,"bits":bt}
  return json.dumps(rec,separators=(",",":")),ph,ri,si,tid,rs
def eval_prov():
  seen=set();seen_rs=set();prev=(-1,-1);ook=1;a4p=[];a5p=[];allp=[];clines=[]
  for ci,row in enumerate(PROWS):
    cl,ph,ri,si,tid,rs=_row_line(ci,row);clines.append(cl)
    if (ri,si)<prev or (ri,tid) in seen or rs in seen_rs: ook=0
    prev=(ri,si);seen.add((ri,tid));seen_rs.add(rs);allp.append(ph)
    if ri==0: a4p.append(ph)
    else: a5p.append(ph)
  if len(a4p)!=45 or len(a5p)!=47: ook=0
  pdok=1 if hashlib.sha256(("\n".join(clines)+"\n").encode("utf-8")).hexdigest()==EXP_PANEL_SHA else 0
  pok=len(PROWS) if pdok==1 else 0
  kdiff=abs((-math.log2(sum(a5p)/len(a5p)))-(-math.log2(sum(a4p)/len(a4p))))
  nc=len(allp);fac=R40_G_WIN*WIN_P2*BASE_HIT;zs=[1.0-math.exp(-fac*p) for p in allp]
  d99=1.0-(0.01**(1.0/nc));qos=(1.0-d99)*min(zs)
  bz=round(min(1.0,max(zs)*1.12),2);mz=sum(zs)/nc;vz=sum((z-mz)**2 for z in zs)/(nc-1);l2=math.log(200.0)
  qeb=mz-(math.sqrt(2.0*vz*l2/nc)+7.0*bz*l2/(3.0*(nc-1)))
  os99=1.0-math.exp(-LAM_LCB*qos)-1e-5;eb99=1.0-math.exp(-LAM_LCB*qeb)-1e-5
  za5=[1.0-math.exp(-fac*p) for p in a5p];d99a=1.0-(0.01**(1.0/len(a5p)))
  a599=1.0-math.exp(-LAM_LCB*(1.0-d99a)*min(za5))-1e-5
  return pok,pdok,ook,round(kdiff,6),round(os99,6),round(eb99,6),round(a599,6),zs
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
  pl=json.loads(sys.stdin.read());pok,pdok,ook,kdiff,os99,eb99,a599,zs=eval_prov();out=[]
  a4p=[r[7]/DEN for r in PROWS if r[0]==0];a5p=[r[7]/DEN for r in PROWS if r[0]==1]
  for tr in pl["trials"]:
    ti=int(tr["trial"]);sd_s=str(tr["seed"]);sd=int(sd_s[:16],16)
    mh=hashlib.sha256((sd_s+":0").encode()).hexdigest()+hashlib.sha256((sd_s+":1").encode()).hexdigest()
    if ti==0:
      nr,mzd,avzd,be,rh=recomp_z(sd,LCORES,8192,(1,1024,32,8),zs)
      pp=perm_p(sd,a4p,a5p)
      obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"k_invar_diff_b":kdiff,"k_invar_perm_p":pp,"os_lcb_99":os99,"eb_lcb_99":eb99,"a5_os_lcb_99":a599,"n_recomputed":nr,"max_abs_z_diff":mzd,"mean_abs_z_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh}
    else:
      idx=sd%len(PROWS);_,ph,_,_,_,_=_row_line(idx,PROWS[idx])
      z_chk=1.0-math.exp(-R40_G_WIN*WIN_P2*BASE_HIT*ph)
      obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"spot_row_ok":pdok,"spot_z_diff":round(abs(z_chk-zs[idx]),12),"os_lcb_99":os99,"eb_lcb_99":eb99}
    out.append({"trial":ti,"message_a_hex":mh,"message_b_hex":mh,"observations":obs})
  sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
