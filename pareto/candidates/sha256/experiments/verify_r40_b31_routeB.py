import base64,hashlib,json,struct,sys,zlib
M=0xFFFFFFFF;D=0x80000000;N=(1<<64)-1
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
RCA,RCE,RW16,W15,W14=0xB4D133C,0x8AA5001A,0x9ED25B84,0x3B67F581,0x8DF482E9
D15,D14,D13,D12,D11,D10,D9,D4=0xEEFFE000,0x6020000,0x803BC080,0xFF17F0A2,0xFFE03000,0xF4043998,0xBFFD843F,0x7FC43F80
CXA,CME,CVE,M19,A1,A2,M20,E1,E2,ME19,DE18=0xA2140240,0x201C2000,0x20140000,0x22140240,0x2000040,0x20140200,0x82200,0x200,0x82000,0x20040200,0x7FFFFE00
CG0M,CG0V,CG2M,CG2V,CG4M=0x58A91495,0x10291481,0x50A11494,0x10211480,0x40000200
A16,E16=(RCA+RW16)&M,(RCE+RW16)&M
IMG=(0x205000,0x1FD000,0x203000,0x1FB000,0xFFE05000,0xFFDFD000,0xFFE03000,0xFFDFB000)
K6B=(0x80,0x400,0x1000,0x10000,0x800010,0x40200004)
_B=zlib.decompress(base64.b85decode("c-mW|Jjdhz_N0<_i&w(jGZ>VQopk$DvwrKU)h-+IqR%emd=oc8{f5oriL&#IrswntD3qS|zGJkfJNU%^50B?h+`OQ9{xNBr_cyX+|4!lF+}E)n^lB<g-}QMBQ!5>WMUVH+;j7-C4AcJxs(=4M^V#bHZzfJvls&oh^%)lb+b0}L7JZR=;_Jm#B_Vyc>g-0&iT~^tUlq2$ey(ex22B6kHX*Qn>s8t>B|LYXOH|Y06THx2P?`AhSp88;GtSk?kAk~Q?R{*IMOa5fY~RkQ)48M2;1x`NE>ypd>@m+RPm4_q{q_{;*XsV*nYDk_l?S^V4qb7rD&NO+lE;R1{qN(ag@Tu#dVeJ9tpq}U7+C)%Ip6<jW*_X1F8i(c^jXFw;R#=k-eRmjcB18#^2V-hhjLof1aEKIl+<0B#eXMW_W{EF5d9Kvyz9=oGO*1|j7;aMyK3QkMCG67)K6MFa?{ti^-gJ@^jY)p$=Z8Mr#||8p>N5t`-t!h0qc)2_Og{XQhLammh$)B2eG4f_Fr67`uOJj@}JSGPfK*>Un+msny_0}E$!!ZTX(;|-FFHZ_!@TPiy7%;&w9T7^Y==o%kAc_9tV%~8vTB?Y_IUaEW@dZ;>8zkGGEYFS6!#Q+4s+LoBOM3mS&#guCWq3dGXVShntpfnZ+c}bXFkv@xS8ou=IWFe%kGByvknjVCvRgm)IlL-m!BuWS(9y(OV&D!rsX@vI4%(XU_b_sl{0``S5+e(5rtvi`ILc{1h~6hq&R_VkraD8viv1k{E?T9ZNr(NpUO8HJ!Z8w70G6)x5TdfU`cv56W)dS~o*cm+O4)FWc$;&DTzspPZ_8ZENp@GyMB`MPzwC?AMXu@MpWR?PcbY$(x+j7P)({<QK)u^iF<pUTv=3tCev_&aF`md(&v%dNC$UyZv6n;lm-d02@Mi#{"))
S7=tuple(((p[0],p[1],p[2],p[3],42238192,p[4],p[5],p[6],p[7],p[8],p[9],p[10],p[11],p[12],W14,W15),(p[0],p[1],p[2],p[3],(42238192+D4)&M,p[4],p[13],p[14],p[15],(p[8]+D9)&M,(p[9]+D10)&M,(p[10]+D11)&M,(p[11]+D12)&M,(p[12]+D13)&M,(W14+D14)&M,(W15+D15)&M)) for p in (struct.unpack_from("<16I",_B,64*i) for i in range(7)))
U2C=tuple((v[:8],(0,0,0,0,42238192,1431655765,0)+v[8:15]+(W14,W15),(0,0,0,0,(42238192+D4)&M)+v[15:19]+((v[10]+D9)&M,(v[11]+D10)&M,(v[12]+D11)&M,(v[13]+D12)&M,(v[14]+D13)&M,(W14+D14)&M,(W15+D15)&M)) for v in (struct.unpack_from("<19I",_B,448+76*i) for i in range(4)))
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
CH=lambda e,f,g:(e&f)^((~e&M)&g);MJ=lambda a,b,c:(a&b)^(a&c)^(b&c)
d0a=lambda w,d:(s0((w+d)&M)-s0(w))&M;d1a=lambda w,d:(s1((w+d)&M)-s1(w))&M
def stp(s,w,k): a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MJ(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c40(cv,blk):
 W=list(blk)
 for t in range(16,40): W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=cv
 for r in range(40): s=stp(s,W[r],K[r])
 return tuple((cv[i]+s[i])&M for i in range(8))
def v7():
 ok=0
 for wl,wr in S7:
  L,R=list(wl),list(wr)
  for t in range(16,40): L.append((s1(L[t-2])+L[t-7]+s0(L[t-15])+L[t-16])&M);R.append((s1(R[t-2])+R[t-7]+s0(R[t-15])+R[t-16])&M)
  ok+=int([t for t in range(40) if L[t]!=R[t]]==[4,6,7,8,9,10,11,12,13,14,15,16,25] and ((R[16]-L[16])&M)==D and ((R[25]-L[25])&M)==D and L[5]==R[5] and d0a(L[4],D4)==(-D12&M) and d0a(L[16],D)==(-D15&M) and d1a(L[16],D)==(-D11&M))
 return ok
def rk(rows):
 bs=[]
 for v in rows:
  for b in bs: v=min(v,v^b)
  if v: bs.append(v);bs.sort(reverse=True)
 return len(bs)
def pf25():
 lo=s1(D)==0x205000 and s0(D)==0x11002000 and all(s1(1<<j)==s1((1<<j)^D)^0x205000 for j in range(32))
 r1=[sum(((s1(1<<j)>>b)&1)<<j for j in range(32)) for b in (21,14,12)];r0=[sum(((s0(1<<j)>>b)&1)<<j for j in range(32)) for b in (28,24,13)]
 return int(lo and rk(r1)==3 and rk(r1+r0)==6 and {(((1-2*a)<<21)+((1-2*b)<<14)+((1-2*c)<<12))&M for a in (0,1) for b in (0,1) for c in (0,1)}==set(IMG))
def mk(u):
 A15=(u[0]&~(CXA|CG0M)&M)|(CXA|CG0V);db=u[1]&~M19&M;gb=(u[2]&~(M20|CG2M)&M)|CG2V;hb=u[3]&~ME19&M;er=u[4]|CG4M
 return (A16,A15,db|A1,u[5],E16,gb|E1,hb|ME19,(er+DE18)&M),(A16,A15,db|A2,u[5]^D,E16,gb|E2,hb,er)
def chk(sh):
 ws=struct.unpack(">22I",hashlib.shake_256(bytes.fromhex(sh)).digest(88));b0=ws[:16];s15=IV
 for r in range(15): s15=stp(s15,b0[r],K[r])
 W=list(b0);st=stp(s15,W[15],K[15])
 for r in range(16,40): W.append((s1(W[r-2])+W[r-7]+s0(W[r-15])+W[r-16])&M);st=stp(st,W[r],K[r])
 hok=int(tuple((IV[i]+st[i])&M for i in range(8))==c40(IV,b0));u=ws[16:];sw=s1(u[0]);d1=d1a(u[0],D)
 flok=int(d1==((((1-2*((sw>>21)&1))<<21)+((1-2*((sw>>14)&1))<<14)+((1-2*((sw>>12)&1))<<12))&M) and d1 in IMG)
 sL0,sR0=mk(u);sL=stp(sL0,ws[0],K[17]);sR=stp(sR0,ws[0],K[17])
 return hok,int(((S0(sL0[0])+MJ(*sL0[:3]))&M)==((S0(sR0[0])+MJ(*sR0[:3]))&M) and (((sL[4]-sL[0])&M)^((sR[4]-sR[0])&M))==D),flok
def v14c():
 gb=(0x80,0x20801,0x440000,0x840801,0x40040a05);w=0x20108e6c;fs=set()
 for i in range(32):
  if i: w^=gb[[j for j in range(5) if (i>>j)&1][0]]
  y=(d0a(w,D12)+D11)&M
  if any(((y+im)&M)==0 for im in IMG): fs.add(w)
 gok=int(len(fs)==32);k6w=[];w15=W15;tg0=(-D14)&M;tg1=(-D10)&M;bad15=0
 seq=(K6B[0],K6B[1],K6B[0],K6B[2],K6B[0],K6B[1],K6B[0],K6B[3],K6B[0],K6B[1],K6B[0],K6B[2],K6B[0],K6B[1],K6B[0],0)
 for hi in range(4):
  if hi: w15^=K6B[4] if (hi&1) else K6B[5]
  for j in range(16):
   k6w.append(w15)
   if d0a(w15,D15)!=tg0 or d1a(w15,D15)!=tg1: bad15+=1
   if j<15: w15^=seq[j]
 k6ok=int(len(set(k6w))==64 and rk(K6B)==6 and (CG0M&CXA)==0 and (CG2M&M20)==0 and bad15==0)
 uok=0
 for s4,wl,wr in U2C:
  L=R=s4
  for r in range(4,15): L=stp(L,wl[r],K[r]);R=stp(R,wr[r],K[r])
  L17=stp(stp(L,W15,K[15]),RW16,K[16]);R17=stp(stp(R,(W15+D15)&M,K[15]),(RW16+D)&M,K[16])
  ok17=(L17[0]==R17[0] and L17[1]==R17[1] and L17[4]==R17[4] and (L17[1]&CG0M)==CG0V and (L17[5]&CG2M)==CG2V and (R17[7]&CG4M)==CG4M and ((L17[0]-RW16)&M)==RCA and ((L17[4]-RW16)&M)==RCE and (L17[2]^R17[2])==M19 and (L17[5]^R17[5])==M20 and ((L17[7]-R17[7])&M)==DE18)
  v64=0
  for w_ in k6w:
   l16=stp(L,w_,K[15]);r16=stp(R,(w_+D15)&M,K[15])
   if l16[0]==r16[0] and (l16[0]&CXA)==CXA and (l16[4]^r16[4])==M20:
    l17=stp(l16,0,K[16]);r17=stp(r16,D,K[16]);v64+=int(l17[0]==r17[0] and l17[4]==r17[4])
  uok+=int(ok17 and v64==64)
 def xb(fr):
  k=ti=0
  for sp in range(32): ti+=(2 if sp in fr else 3)<<k;k+=sp not in fr
  return ti+(1<<k)
 bp=xb({7,8,12,14,18,19,20,22,23,25,26,27,28,30,31})+xb({7,8,9,12,13,14,18,19,20,22,23,24,25,26,27,30,31});xr5=xb({7,14,18,22,31})
 bt=lambda m:round((2160000000.0-m)**2/(2*(bp*m+bp*(2160000000.0-m)/3)),3)
 return gok,k6ok,uok,bp,xr5,bt(1038500000.0),bt(1.25*1038500000.0),bt(1.5*1038500000.0)
def main():
 req=json.loads(sys.stdin.read());out=[]
 for it in req["trials"]:
  idx=it["trial"];hok,cok,flok=chk(it["seed"])
  if idx==0:
   s7=v7();fok=pf25();gok,k6ok,uok,bp,xr5,b1,b125,b15=v14c()
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok,"sched7_fips40_ok":s7,"f25_partition_ok":fok,"f12_gray32_ok":gok,"k6_gray64_ok":k6ok,"cg25_u2_ok":uok,"b_prime_max":bp,"r5_dfs_max_it":xr5,"bern_tr_1x":b1,"bern_tr_125x":b125,"bern_tr_15x":b15,"all_kat_ok":int(hok==1 and cok==1 and flok==1 and s7==7 and fok==1 and gok==1 and k6ok==1 and uok==4 and bp==2197754 and xr5==806502653 and b1>=200.0 and b125>=100.0 and b15>=40.0)}
  else:
   obs={"hoist_ok":hok,"core17_ok":cok,"f25_linear_law_ok":flok}
  out.append({"trial":idx,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
