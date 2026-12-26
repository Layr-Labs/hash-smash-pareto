import base64,bisect,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW16=0x99617C95;DW16=0xEEFFE000;DW13=0xFEE7F0A2;DW12=0xFFE03000;DW5=0x803BC080
CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;MA19=0x22140240;A119=0x02000040;A219=0x20140200
ME20=0x00082200;E120=0x00000200;E220=0x00082000;ME19=0x20040200;E119=0x20040200;DE18=0x7FFFFE00
BWL=(0x00D04370,0x55555555,0x7EE026B3,0xC8D519D8,0x64A5E729,0x40098410,0x181172DA,0x00800687,0xA0A88265,0xA5A79FA0,0x52655C26)
BWR=(0x810C03F0,0x55555555,0x87DE35FD,0x6F6E6731,0xFB35A9BA,0x800807D1,0x24152D32,0x00603687,0x9F907307,0x256BDF20,0x4C675C26)
EX_S5=(0x5F2FC60B,0x8D993376,0x0E830E42,0x1CB15299,0x805C4800,0x00808600,0x1BC92FC7,0xCD6C2FDB)
_B=zlib.decompress(base64.b64decode("eNoBFAHr/pgvikKRRDdxz/vAtaXbtelbwlY58RHxWaSCP5LVXhyrmKoH2AFbgxK+hTEkw30MVXRdvnL+sd6Apwbcm3Txm8HBaZvkhke+78adwQ/MoQwkbyzpLaqEdErcqbBc2oj5dlJRPphtxjGoyCcDsMd/Wb/zC+DGR5Gn1VFjygZnKSkUhQq3JzghGy78bSxNEw04U1RzCmW7Cmp2LsnCgYUscpKh6L+iZIosoHk6l/d7ZcubouN5W6HTtcensz+kk+mYReSKLKDMXrfm6YCgUn0pTCztzhCXSgr/qYzCCNFhgCjgUVc8onFAIsbprZvmE59HlOj+FPMSg8gC4YAo4FFPX/trrIND+yQPcwBWcsdvbjwjIg0nRuDhiQQ="))
K41=struct.unpack_from("<41I",_B,0)
RPC=[struct.unpack_from("<7I",_B,164+28*i) for i in range(4)]
def _s0(x): return (((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
def _s1(x): return (((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
def _S0(x): return (((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
def _S1(x): return (((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def d0a(w,d): return (_s0((w+d)&M32)-_s0(w))&M32
def d1a(w,d): return (_s1((w+d)&M32)-_s1(w))&M32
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
def chk(L,R,kc,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt1=(lh+_S1(le)+((le&lf)^((~le&M32)&lg))+kc)&M32;rt1=(rh+_S1(re)+((re&rf)^((~re&M32)&rg))+kc)&M32
 if ((ld+lt1-rd-rt1)&M32)!=te: return False
 return ((lt1+_S0(la)+((la&lb)^(la&lc)^(lb&lc)))&M32)==((rt1+_S0(ra)+((ra&rb)^(ra&rc)^(rb&rc)))&M32)
def c41(cv,blk):
 W=list(blk)
 for t in range(16,41): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
 a,b,c,d,e,f,g,h=cv
 for r in range(41): a,b,c,d,e,f,g,h=stp(a,b,c,d,e,f,g,h,W[r],K41[r])
 return tuple((cv[i]+x)&M32 for i,x in enumerate((a,b,c,d,e,f,g,h)))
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
def mcs(st):
 st,u0=r32(st);st,u1=r32(st);st,u2=r32(st);st,u3=r32(st);st,u4=r32(st);st,u5=r32(st)
 a16=(u0&(~CXA&M32))|CXA;db=u1&(~MA19&M32);gb=u2&(~ME20&M32);hb=u3&(~ME19&M32)
 return st,(RCA,a16,db|A119,u5,RCE,gb|E120,hb|E119,(u4+DE18)&M32),(RCA,a16,db|A219,u5^B31,RCE,gb|E220,hb,u4)
def rsmc(s64):
 st=s64^0x534D433431434F52;N0=4096;BF=(1,1024,32,8);TW=float(N0*1024*32*8)
 dEt=(0x01F00040,0,0,B31);cps=[];tb0=tbe=ts26=ts27=tr41=tf26=rok=0;m32=M32
 for w13,a16,al15,al14,el16,el15,el14 in RPC:
  bL=(RCA,a16,al15,al14,RCE,el16,el15,el14);bR=(RCA,a16,al15^MA19,al14^B31,RCE,el16^ME20,el15^ME19,(el14-DE18)&m32)
  if (a16&CXA)==CXA and (bL[2]^bR[2])==MA19 and ((bL[7]-bR[7])&m32)==DE18: rok+=1
  wl=list(BWL);wr=list(BWR);wl[8]=w13;wr[8]=(w13+DW13)&m32;f26t=(-(d0a(w13,DW13)+DW12))&m32
  cw6=(wl[9]+wl[0])&m32;cw4=(wl[8]+_s0(wl[0]))&m32;cw3=wl[7]
  cw2=(_s1(RW16)+wl[6])&m32;cw1=(_s1(wl[10])+wl[5])&m32;cw0=(_s1(wl[9])+wl[4])&m32
  cur=[];k18=K41[18];k19=K41[19]
  for _ in range(N0):
   st,w17=sw17(st);st,w18=r32(st)
   L=((bL[0]+w17)&m32,bL[1],bL[2],bL[3],(bL[4]+w17)&m32,bL[5],bL[6],bL[7])
   R=((bR[0]+w17)&m32,bR[1],bR[2],bR[3],(bR[4]+w17)&m32,bR[5],bR[6],bR[7])
   L=stp(*L,w18,k18);R=stp(*R,w18,k18)
   if ((L[0]-R[0])&m32)!=B31 or L[4]!=R[4]: tb0+=1;continue
   if chk(L,R,k19,dEt[0]): cur.append((L,R,w17,w18,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   bf=BF[si];kw=K41[18+si];kc=K41[19+si];te=dEt[si]
   for L,R,w17,w18,w19,w20,w21 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te):
      if si==1: nxt.append((L2,R2,w17,w18,w,0,0))
      elif si==2: nxt.append((L2,R2,w17,w18,w19,w,0))
      else: nxt.append((L2,R2,w17,w18,w19,w20,w))
   cur=nxt
  cr41=0
  for L,R,w17,w18,w19,w20,w21 in cur:
   W=[0]*41
   for idx in range(11): W[5+idx]=wl[idx]
   W[6]=s0i((w21-_s1(w19)-cw6)&m32);W[4]=(w20-_s1(w18)-cw4)&m32
   W[3]=(w19-_s1(w17)-cw3-_s0(W[4]))&m32;W[2]=(w18-cw2-_s0(W[3]))&m32
   W[1]=(w17-cw1-_s0(W[2]))&m32;W[0]=(RW16-cw0-_s0(W[1]))&m32
   for t in range(16,41): W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&m32
   if W[16]!=RW16 or W[17]!=w17 or W[18]!=w18 or W[19]!=w19 or W[20]!=w20 or W[21]!=w21: tbe+=1;continue
   okt=True
   for rs in (22,23,24):
    L=stp(*L,W[rs],K41[rs]);R=stp(*R,W[rs],K41[rs])
    Lc=stp(*L,0,K41[rs+1]);Rc=stp(*R,0,K41[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L=stp(*L,W[25],K41[25]);R=stp(*R,W[25],K41[25])
   if tuple((L[i]-R[i])&m32 for i in range(8))==(0,0,0,0,0,0,0,B31): ts26+=1
   L=stp(*L,W[26],K41[26]);R=stp(*R,(W[26]+B31)&m32,K41[26])
   if L==R: ts27+=1
   for rq in range(27,41): L=stp(*L,W[rq],K41[rq]);R=stp(*R,W[rq],K41[rq])
   if L==R:
    cr41+=1;tr41+=1
    if d1a(W[26],B31)==f26t: tf26+=1
  cps.append(cr41/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return {"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_s26_eq":ts26,"smc_s27_eq":ts27,"smc_r41_eq":tr41,"smc_f26_41r":tf26,"smc_pool_b":round(-math.log2(mp),4) if mp>0.0 else 99.0}
def rh12(s64):
 st=s64^0x48314832454D5041;NW=16;SW=128;cf5=cw16=cf26=cj=0
 a8,a7,a6,a5,e8,e7,e6s,e5s=EX_S5
 a4=(e8-a8+_S0(a7)+((a7&a6)^(a7&a5)^(a6&a5)))&M32
 f26t=(-(d0a(BWL[8],DW13)+DW12))&M32
 for _ in range(NW):
  pf=[]
  for _ in range(15): st,x=r32(st);pf.append(x)
  st,w15b=r32(st)
  for j in range(SW):
   cv1=c41(IV,pf+[(w15b+j)&M32])
   a3,a2,a1=cv1[0],cv1[1],cv1[2]
   e5=(a1+a5-_S0(a4)-((a4&a3)^(a4&a2)^(a3&a2)))&M32
   e6=(a2+a6-_S0(a5)-((a5&a4)^(a5&a3)^(a4&a3)))&M32
   w5p=(BWL[0]+e5s+((e8&e7)^((~e8&M32)&e6s))-e5-((e8&e7)^((~e8&M32)&e6)))&M32
   w6p=(BWL[1]+e6s-e6)&M32
   sa,sb,sc,sd,se,sf,sg,sh=cv1;w04=[]
   for r,tg in enumerate((a4,a5,a6,a7,a8)):
    t1=(tg-(_S0(sa)+((sa&sb)^(sa&sc)^(sb&sc))))&M32
    wr=(t1-sh-_S1(se)-((se&sf)^((~se&M32)&sg))-K41[r])&M32
    w04.append(wr);sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K41[r])
   W=w04+[w5p,w6p]+list(BWL[2:])
   for t in range(16,27): W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32)
   ef5=1 if (((d0a(w5p,DW5)+DW13)&0xF)==0) else 0
   ew16=1 if (((W[16]^RW16)&0x3)==0 and (((RCA+W[17])&0x00000240)==0x00000240) and (((RCE+W[17])&0x00042000)==0x00040000)) else 0
   ef26=1 if (d1a(W[26],B31)==f26t) else 0
   cf5+=ef5;cw16+=ew16;cf26+=ef26
   if ef5 and ew16 and ef26: cj+=1
 m=M32;k15=K41[15];ks=K41[16:];c24=h16=h20=0;NW1=1
 for _ in range(NW1):
  p65=[]
  for _ in range(15): st,x=r32(st);p65.append(x)
  st,wb=r32(st);st,t20=r32(st);t20&=0xFFFFF;t16=t20&0xFFFF
  a15,b15,c15,d15,e15,f15,g15,h15=IV
  for r in range(15): a15,b15,c15,d15,e15,f15,g15,h15=stp(a15,b15,c15,d15,e15,f15,g15,h15,p65[r],K41[r])
  W=p65+[0]*26;W[16]=(_s1(W[14])+W[9]+_s0(W[1])+W[0])&m;P0=[(_s0(W[r+1])+W[r]+(W[r+9] if r<6 else 0))&m for r in range(1,14)];s24=set();k16=ks[0];ks1=ks[1:]
  for cvi in range(65536):
   a,b,c,d,e,f,g,h=a15,b15,c15,d15,e15,f15,g15,h15;w15=(wb+cvi)&m;W[15]=w15
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k15+w15)&m
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m
   a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+k16+W[16])&m
   t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m
   a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   for r in range(1,25):
    x=W[r+14]
    if r<6: wn=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+P0[r-1])&m
    elif r<14: wn=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[r+9]+P0[r-1])&m
    else: y=W[r+1];wn=((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[r+9]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[r])&m
    W[r+16]=wn
    t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+(g^(e&(f^g)))+ks1[r-1]+wn)&m
    t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)|(c&(a|b))))&m
    a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
   v=a&0xFFFFFF;h16+=(a&0xFFFF)==t16;h20+=(a&0xFFFFF)==t20
   if v in s24: c24+=1
   else: s24.add(v)
 return {"h1_wins":NW1,"h1_col24":c24,"h1_hit16":h16,"h1_hit20":h20,"h2_f5_cnt":cf5,"h2_w16_sg_cnt":cw16,"h2_f26_cnt":cf26,"h2_joint4_cnt":cj}
def main():
 req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  tid=int(it.get("trial",it.get("trial_index",0)))
  st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{tid}".encode("utf-8")).digest()[:8],"little")
  if tid==0:
   obs=rsmc(st);obs.update(rh12(st))
  else:
   st,bL,bR=mcs(st);st,w17=sw17(st)
   L=((bL[0]+w17)&M32,bL[1],bL[2],bL[3],(bL[4]+w17)&M32,bL[5],bL[6],bL[7])
   R=((bR[0]+w17)&M32,bR[1],bR[2],bR[3],(bR[4]+w17)&M32,bR[5],bR[6],bR[7])
   st,w18=r32(st);L=stp(*L,w18,K41[18]);R=stp(*R,w18,K41[18])
   obs={"r18_det_ok":1 if (((L[0]-R[0])&M32)==B31 and L[4]==R[4]) else 0}
  to.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
if __name__=="__main__": main()
