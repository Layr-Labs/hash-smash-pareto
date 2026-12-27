import bisect,hashlib,json,math,struct,sys,time
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B=0x80000000;I30=0xFFE03000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197)
IV=tuple(int((p**0.5%1)*(1<<32)) for p in _P[:8]);K45=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
RCA=0x0B4D133C;RCE=0x8AA5001A;RW21=0x96CF0708;RW20=0x1108A00A;RW19=0x00030115;RW18=0x1D2A1F94;RW17=4046012389;RW16=1513483012;DW20=0xEEFFE000
CX=0xA2140240;CME=0x200C2000;CVE=0x20040000;MA20=0x22140240;A1=0x02000040;A2=0x20140200
ME21=0x00082200;E1=0x00000200;E2=0x00082000;ME20=0x20040200;DE19=0x7FFFFE00
C0M=0x58A91495;C0V=0x00000000;C2M=0x50A11494;C2V=0x00000000;C4M=0x40000200
B6=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
BWL9=(1480720430,219255957,1296876792,3334537200,1102742133,1058639867,427058017)
RPC=((3510638034,2764133046,3479110444,2161484308,3559573090,2882678077),(2321867549,3283157009,4064743525,3976416274,1928865639,3940234679),(570798253,1610121270,3978311280,2449608440,2075681891,2035815762),(3124789069,2665094794,120943956,3357126458,2776538322,1933649931))
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M
_s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
d1a=lambda w,d:(_s1((w+d)&M)-_s1(w))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&b)^(a&c)^(b&c))&M
def stp(a,b,c,d,e,f,g,h,w,k):t1=(h+_S1(e)+CH(e,f,g)+k+w)&M;t2=(_S0(a)+MJ(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 la,lb,lc,ld,le,lf,lg,lh=L;ra,rb,rc,rd,re,rf,rg,rh=R
 lt=(lh+_S1(le)+CH(le,lf,lg)+k)&M;rt=(rh+_S1(re)+CH(re,rf,rg)+k)&M
 return((ld+lt-rd-rt)&M)==te and((lt+_S0(la)+MJ(la,lb,lc))&M)==((rt+_S0(ra)+MJ(ra,rb,rc))&M)
def c45(cv,blk):
 W=list(blk)
 for t in range(16,45):W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(45):s=stp(*s,W[r],K45[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def r64(s):s=(s+0x9E3779B97F4A7C15)&M64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&M64;z=((z^(z>>27))*0x94D049BB133111EB)&M64;return s,z^(z>>31)
def r32(s):s,z=r64(s);return s,z&M
def _sg(CA,CE):
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ba=(CA>>b)&1;be=(CE>>b)&1;ma=(CX>>b)&1;me=(CME>>b)&1;ve=(CVE>>b)&1
  for s in range(4):
   ca,ce=s>>1,s&1
   for u in(0,1):
    sa=ba+u+ca;se=be+u+ce
    if(ma and(sa&1)!=ma) or(me and(se&1)!=ve):continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch=[]
 for k in range(4):
  sh=8*k;ab=(CA>>sh)&255;eb=(CE>>sh)&255;mb=(CX>>sh)&255;nb=(CME>>sh)&255;vb=(CVE>>sh)&255;ck=[]
  for s in range(4):
   ca,ce=s>>1,s&1;vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=ab+v+ca;se=eb+v+ce
    if((sa&mb)==mb) and((se&nb)==vb):
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct:ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch.append(tuple(ck))
 return tuple(ch)
SGR=_sg(RCA,RCE)
def sw21(st,tab):
 c0,c1,c2,c3=tab;br=bisect.bisect_right
 for _ in range(4096):
  st,r0=r64(st);st,r1=r64(st)
  t0,p0,v0,n0=c0[0];i0=br(p0,((r0&M)*t0)>>32);w=v0[i0];s=n0[i0]
  t1,p1,v1,n1=c1[s];i1=br(p1,((r0>>32)*t1)>>32);w|=v1[i1];s=n1[i1]
  t2,p2,v2,n2=c2[s];i2=br(p2,((r1&M)*t2)>>32);w|=v2[i2];s=n2[i2]
  t3,p3,v3,n3=c3[s];i3=br(p3,((r1>>32)*t3)>>32);w|=v3[i3]
  if(_s0(w)&285220864)==0 and(_s1(w)&2117632)==16384:return st,w
 return st,RW21
def mk20(u):
 a0=(u[0]&(~(CX|C0M)&M))|(CX|C0V);db=u[1]&(~MA20&M);al9=db|A1;ar9=db|A2
 gb=u[2]&(~(ME21|C2M)&M);el0=gb|(E1|C2V);er0=gb|(E2|C2V);hb=u[3]&(~ME20&M);el9=hb|ME20;er9=hb
 er8=u[4]|C4M;el8=(er8+DE19)&M;al8=u[5];ar8=al8^B;a21=(RCA+RW21)&M;e21=(RCE+RW21)&M;as1=(a21-_S0(a0))&M
 tl=(as1-MJ(a0,al9,al8))&M;tr=(as1-MJ(a0,ar9,ar8))&M;al7=(e21-tl)&M;ar7=(e21-tr)&M
 el7=(tl-_S1(el0)-CH(el0,el9,el8)-K45[21]-RW21)&M;er7=(tr-_S1(er0)-CH(er0,er9,er8)-K45[21]-RW21-B)&M
 t0L=(a0-_S0(al9)-MJ(al9,al8,al7))&M;t0R=(a0-_S0(ar9)-MJ(ar9,ar8,ar7))&M;al6=(el0-t0L)&M;ar6=(er0-t0R)&M
 el6=(t0L-_S1(el9)-CH(el9,el8,el7)-K45[20]-RW20)&M;er6=(t0R-_S1(er9)-CH(er9,er8,er7)-K45[20]-RW20-DW20)&M
 return(al9,al8,al7,al6,el9,el8,el7,el6),(ar9,ar8,ar7,ar6,er9,er8,er7,er6)
def fw20(sL,sR,j6):
 w=RW20
 for k in range(6):
  if(j6>>k)&1:w^=B6[k]
 L1=stp(*sL,w,K45[20]);R1=stp(*sR,(w+DW20)&M,K45[20])
 t1=(L1[7]+_S1(L1[4])+CH(L1[4],L1[5],L1[6])+K45[21])&M;ca=(t1+_S0(L1[0])+MJ(L1[0],L1[1],L1[2]))&M;ce=(L1[3]+t1)&M
 return w,ca,ce,(ca,L1[0],L1[1],L1[2],ce,L1[4],L1[5],L1[6]),(ca,R1[0],R1[1],R1[2],ce,R1[4],R1[5],R1[6])
def cp9(k,n):
 if k<=0:return 0.0
 lo,hi=0.0,k/float(n);lg=math.lgamma
 for _ in range(44):
  p=0.5*(lo+hi);lp=math.log(p);lq=math.log(1-p);sm=sum(math.exp(lg(n+1)-lg(i+1)-lg(n-i+1)+i*lp+(n-i)*lq) for i in range(k))
  if 1-sm<0.01:lo=p
  else:hi=p
 return lo
def rsmc(s64):
 st=s64^6002527947696880452;N0=4096;BF=(1,1024,64);TW=float(N0*1024*64);dE=(32505920,0,0);cps=[];tb0=tbe=tr45=tf30=rok=0
 c8=(RW17+_s0(BWL9[0]))&M;c7=RW16;c5=(_s1(RW19)+BWL9[5])&M;c4=(_s1(RW18)+BWL9[4])&M;c3=(_s1(RW17)+BWL9[3])&M;c2=(_s1(RW16)+BWL9[2])&M;c1=(_s1(BWL9[6])+BWL9[1])&M;c0=(_s1(BWL9[5])+BWL9[0])&M
 for ci,u in enumerate(RPC):
  sL,sR=mk20(u);j0=(ci*13+7)&63;tab=None
  for dj in range(64):
   w20,ca,ce,bL,bR=fw20(sL,sR,(j0+dj)&63);tb=SGR if(ca==RCA and ce==RCE) else _sg(ca,ce)
   if tb[0][0][0]>=500000:tab=tb;break
  if tab is None:w20,ca,ce,bL,bR=fw20(sL,sR,0);tab=SGR
  if(bL[1]&CX)==CX and(bL[2]^bR[2])==MA20 and((bL[7]-bR[7])&M)==DE19:rok+=1
  c6=(_s1(w20)+BWL9[6])&M;cur=[];k2,k3=K45[22],K45[23]
  for _ in range(N0):
   st,w1=sw21(st,tab);st,w2=r32(st)
   L=stp((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7],w2,k2)
   R=stp((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7],w2,k2)
   if((L[0]-R[0])&M)!=B or L[4]!=R[4]:tb0+=1;continue
   if chk(L,R,k3,dE[0]):cur.append((L,R,w1,w2,0,0))
  for si in(1,2):
   nx=[]
   if not cur:break
   bf=BF[si];kw,kc,te=K45[22+si],K45[23+si],dE[si]
   for L,R,w1,w2,w3,w4 in cur:
    for _ in range(bf):
     st,w=r32(st);L2=stp(*L,w,kw);R2=stp(*R,w,kw)
     if chk(L2,R2,kc,te):nx.append((L2,R2,w1,w2,w if si==1 else w3,w if si==2 else w4))
   cur=nx
  cr=0
  for L,R,w1,w2,w3,w4 in cur:
   W=[0]*45;W[9:16]=BWL9
   W[8]=(w4-_s1(w2)-c8)&M;W[7]=(w3-_s1(w1)-c7-_s0(W[8]))&M;W[6]=(w2-c6-_s0(W[7]))&M;W[5]=(w1-c5-_s0(W[6]))&M
   W[4]=(w20-c4-_s0(W[5]))&M;W[3]=(RW19-c3-_s0(W[4]))&M;W[2]=(RW18-c2-_s0(W[3]))&M;W[1]=(RW17-c1-_s0(W[2]))&M;W[0]=(RW16-c0-_s0(W[1]))&M
   for t in range(16,45):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M
   if W[16:25]!=[RW16,RW17,RW18,RW19,w20,w1,w2,w3,w4]:tbe+=1;continue
   L=stp(*L,W[25],K45[25]);R=stp(*R,W[25],K45[25])
   if not chk(L,R,K45[26],B):continue
   ok=1
   for rs in(26,27,28):
    L=stp(*L,W[rs],K45[rs]);R=stp(*R,W[rs],K45[rs])
    if not chk(L,R,K45[rs+1],0):ok=0;break
   if not ok:continue
   L=stp(*L,W[29],K45[29]);R=stp(*R,W[29],K45[29])
   if tuple((L[i]-R[i])&M for i in range(8))!=(0,0,0,0,0,0,0,B):continue
   L=stp(*L,W[30],K45[30]);R=stp(*R,(W[30]+B)&M,K45[30])
   if L!=R:continue
   for rq in range(31,45):L=stp(*L,W[rq],K45[rq]);R=stp(*R,W[rq],K45[rq])
   if L==R:cr+=1;tr45+=1;tf30+=int(d1a(W[30],B)==I30)
  cps.append(cr/TW)
 mp=sum(cps)/len(cps) if cps else 0.0
 return{"real_cores_ok":rok,"biject_err":tbe,"smc_bad0":tb0,"smc_r45_eq":tr45,"smc_f30_45r":tf30,"smc_pool_b":round(-math.log2(mp),4) if mp>0 else 99.0}
def rh12(s64,sb):
 st=s64^5202018571989628741;NW=32;SW=1024;ND=NW*SW;cw=cf=cj=0
 cn=list(struct.unpack("<8I",sb[:32] if len(sb)>=32 else hashlib.sha256(sb).digest()))
 tg=(286331153,572662306,858993459,1145324612,1431655765,1717986918,2004318071,2290649224)
 ct=(RW16-_s1(BWL9[5])-BWL9[0])&M;k0,k1=K45[0],K45[1]
 for ci in range(NW):
  cv=c45(IV,cn+[0,0,0,0,0,0,ci,0x52343557]);v0,v1,v2,v3,v4,v5,v6,v7=cv
  t0=(v7+_S1(v4)+CH(v4,v5,v6)+k0)&M;ca=(t0+_S0(v0)+MJ(v0,v1,v2))&M;ce=(v3+t0)&M;cw1=(tg[0]-v6-k1)&M
  for j in range(SW):
   w0=(j<<16)&M;a0=(ca+w0)&M;e0=(ce+w0)&M;w1=(cw1-_S0(a0)-MJ(a0,v0,v1)-_S1(e0)-CH(e0,v4,v5))&M
   ew=((((_s0(w1)+w0)&M)^ct)&7)==0;sa,sb_,sc,sd,se,sf,sg,sh=stp(v0,v1,v2,v3,v4,v5,v6,v7,w0,k0);w8=[w0]
   for r in range(1,9):
    t2=(_S0(sa)+MJ(sa,sb_,sc))&M;t1=(tg[r-1]-t2)&M;w8.append((t1-sh-_S1(se)-CH(se,sf,sg)-K45[r])&M);sh,sg,sf,se,sd,sc,sb_,sa=sg,sf,se,(sd+t1)&M,sc,sb_,sa,tg[r-1]
   W=w8+list(BWL9)
   for t in range(16,31):W.append((_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M)
   e1=int(ew and((W[17]^RW17)&3)==0);e2=int(d1a(W[30],B)==I30);cw+=e1;cf+=e2;cj+=e1&e2
 cv=c45(IV,cn+[0,0,0,0,1,0,NW,0x52343557]);v0,v1,v2,v3,v4,v5,v6,v7=cv;st,t16=r32(st);t16&=0xFFFF;t12=t16&0xFFF
 t0=(v7+_S1(v4)+CH(v4,v5,v6)+k0)&M;ca=(t0+_S0(v0)+MJ(v0,v1,v2))&M;ce=(v3+t0)&M;cw1=(tg[0]-v6-k1)&M
 ab=v0&v1;ax=v0^v1;ef=v4^v5;s24=set();c24=h16=h12=0
 for j in range(65536):
  w0=(j<<16)&M;a0=(ca+w0)&M;e0=(ce+w0)&M;w1=(cw1-_S0(a0)-(ab^(ax&a0))-_S1(e0)-(v5^(e0&ef)))&M;v=(_s0(w1)+w0)&M
  v24=v&0xFFFFFF;h16+=(v&0xFFFF)==t16;h12+=(v&0xFFF)==t12
  if v24 in s24:c24+=1
  else:s24.add(v24)
 return{"h1_col24":c24,"h1_hit16":h16,"h1_hit12":h12,"h2_w1617_cnt":cw,"h2_f30_cnt":cf,"h2_joint_cnt":cj,"h2_exp_prod":round((cw*cf)/float(ND),2),"h2_cp99_rat_lo":round(cp9(cj,ND)*256.0,4),"complete":1}
def main():
 t0=time.perf_counter();req=json.loads(sys.stdin.read());to=[]
 for it in req.get("trials",[]):
  ti=int(it.get("trial",it.get("trial_index",0)));st=int.from_bytes(hashlib.sha256(f"{it['seed']}:{ti}".encode()).digest()[:8],"little")
  if ti==0:obs=rsmc(st);obs.update(rh12(st,bytes.fromhex(str(it["seed"]))))
  else:
   u=[]
   for _ in range(6):st,x=r32(st);u.append(x)
   sL,sR=mk20(u);w20,ca,ce,bL,bR=fw20(sL,sR,0)
   st,w1=sw21(st,SGR);st,w2=r32(st)
   L=stp((bL[0]+w1)&M,bL[1],bL[2],bL[3],(bL[4]+w1)&M,bL[5],bL[6],bL[7],w2,K45[22])
   R=stp((bR[0]+w1)&M,bR[1],bR[2],bR[3],(bR[4]+w1)&M,bR[5],bR[6],bR[7],w2,K45[22])
   obs={"r22_det_ok":int(((L[0]-R[0])&M)==B and L[4]==R[4]),"complete":1}
  to.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":to},separators=(",",":"))+"\n")
 sys.stderr.write(f"[verify_r45_v7_h3_smc_tail] trials={len(to)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
if __name__=="__main__":main()
