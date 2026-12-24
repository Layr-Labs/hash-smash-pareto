"""Hit7_EL8SWAP Step-17 live witnesses + E2E probe."""
import base64,hashlib,json,struct,sys
M=0xFFFFFFFF;DW8,DW9,DW10,DW11,DW12=0x80000000,0xEEFFE000,0x80000000,0xEBFBC9A8,0xFFDFD000
D16=(0,0,0,0,0,0,0,0,DW8,DW9,DW10,DW11,DW12,0,0,0)
IV=(0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19)
K=struct.unpack('>39I',bytes.fromhex('428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e'))
A4,A5,A6,A7=0x5388f6c6,0x569d0bea,0x9835a0f0,0x5e2db960
E8,E9,E10,E11=0x8a4d80cb,0x479a59f1,0xb8105c51,0x5b55a100
W12,W13,W14,W15=0xfe24c323,0x992ddd74,0xe0f43016,0x538d83d9
A16L,A16R,A17=0xc647ca46,0xc045ca46,0xcfa71a15
E16L,E16R,E17L,E17R=0x542b7058,0x542b5258,0xfbcdc570,0xfac58d71
DE15,DA15,DA18,W11M=0xe0040000,0x2013fe40,0x80000000,0x14044AA8
R26={d^s:c for d,c in((0x40017cc1,9830400),(0x3ffe8341,8388608),(0x400184c1,5652480),(0x400284c1,5652480),(0x40027cc1,5636096),(0x3ffd8341,4194304),(0x3ffe7b41,4194304),(0x3ffd7b41,4194304))for s in(0,0x80000000)}
B0P=struct.unpack('>15I',bytes.fromhex('04d27f03b20d37629c36abbd04da0eb92aed8d95a99b38da1b6100229399b64f6c968420e9be7bb293794359f2f1be92fcc69473ecd770d13301ebe7'))
WITS=tuple(struct.unpack_from('>8I',base64.b85decode('JV@<Cc?h~iYXGXXtSPT(HaNLHmIc9)ecL|G0G0p%JV@`GmyAfB(L5EDT!kZ8wh_5H7A(P)pd8;m0G0p%JV@|O+0gQr%6u`ZOv@fAwm7*?76rk9Xki5i0G0p%JV@}R)@R2Yb2<i~u-HdfHTbzcmPNslS(GE%09F71JV^m=#!1xTCcq5m$kEFrHh8&8mBqn@D#NL606+i$JV`2iZ{-ndsN1=TV0IT-ws<)@6~;l8cXeR30Du4hJV{pGRmZD-=BnaE?9o+JHPAUamTp0nfbURs09HT%JV|gs$nCNdW}ak{MAjN!ws<){6~;l407_ig0Du4h'),32*i)for i in range(8))
R=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22);S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s0=lambda x:R(x,7)^R(x,18)^(x>>3);s1=lambda x:R(x,17)^R(x,19)^(x>>10)
ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
f8=lambda w:((s0((w+DW8)&M)-s0(w))&M)==0x11002000
f9=lambda w:((s0((w+DW9)&M)-s0(w))&M)==0x06020000
def c39(iv,m):
 w=list(m)
 for i in range(16,39):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 a,b,c,d,e,f,g,h=iv;A=[];E=[]
 for r in range(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return[(iv[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h))],A,E,w
def bm1(cv,a0,a1,a2,a3):
 c0,c1,c2,c3,c4,c5,c6,c7=cv
 e0=(a0+c3-S0(c0)-mj(c0,c1,c2))&M;e1=(a1+c2-S0(a0)-mj(a0,c0,c1))&M
 e2=(a2+c1-S0(a1)-mj(a1,a0,c0))&M;e3=(a3+c0-S0(a2)-mj(a2,a1,a0))&M
 e4=(A4+a0-S0(a3)-mj(a3,a2,a1))&M;e5=(A5+a1-S0(A4)-mj(A4,a3,a2))&M
 e6=(A6+a2-S0(A5)-mj(A5,A4,a3))&M;e7=(A7+a3-S0(A6)-mj(A6,A5,A4))&M
 return[(e0-c3-c7-S1(c4)-ch(c4,c5,c6)-K[0])&M,(e1-c2-c6-S1(e0)-ch(e0,c4,c5)-K[1])&M,(e2-c1-c5-S1(e1)-ch(e1,e0,c4)-K[2])&M,(e3-c0-c4-S1(e2)-ch(e2,e1,e0)-K[3])&M,(e4-a0-e0-S1(e3)-ch(e3,e2,e1)-K[4])&M,(e5-a1-e1-S1(e4)-ch(e4,e3,e2)-K[5])&M,(e6-a2-e2-S1(e5)-ch(e5,e4,e3)-K[6])&M,(e7-a3-e3-S1(e6)-ch(e6,e5,e4)-K[7])&M,(E8-A4-e4-S1(e7)-ch(e7,e6,e5)-K[8])&M,(E9-A5-e5-S1(E8)-ch(E8,e7,e6)-K[9])&M,(E10-A6-e6-S1(E9)-ch(E9,E8,e7)-K[10])&M,(E11-A7-e7-S1(E10)-ch(E10,E9,E8)-K[11])&M,W12,W13,W14,W15]
def mini_e2e(sd):
 s1_14,C_BASE=s1(W14),(E9-2*A5+S0(A4)-S1(E8)-K[9])&M
 sb=bytes.fromhex(sd);slw=fst=pushes=f9_ok_c=b0_ok=0;tw=set()
 for m3 in range(3):
  for d1 in(0,1):
   for d2 in(0,1):
    for d3 in(0,1):
     for dt in(0,1):
      tw.add((0x76fa8983+(m3<<12)+(0x20000 if d1 else 0)+(0x800000 if d2 else 0)-(0x2000000 if d3 else 0)-(0x70000000 if dt else 0))&0x7fffffff)
 for ci in range(128):
  rb=hashlib.shake_256(b"h930_e2e:"+sb+ci.to_bytes(2,"big")).digest(64)
  cv,_,_,_=c39(IV,[int.from_bytes(rb[4*j:4*j+4],"big")for j in range(16)])
  ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M
  c9=(0x7d7caace-s1_14-cw0)&M;p10=((c9>>10)&1)&((c9>>11)&1)&((c9>>12)&1);a10e=((c9>>10)&15)==15
  p19=((c9>>19)&1)&((c9>>20)&1)&((c9>>21)&1);Sh=((c9>>19)&0x7ff)+((ce0>>19)&0x7ff);lo6=Sh&63
  c1718=((c9>>18)&1)&((c9>>17)&1);pg=(lo6==63)or(c1718 and lo6==62)
  if p10 or a10e or(p19 and c1718)or pg:slw+=1
  else:fst+=1
  ch0=(-cv[6]-K[1])&M;cx0=(c9-C_BASE-ch0)&M
  for k in range(16):
   i9=(ci*13+k*37)&0x1ff;pw=0x3ffe3c0f|(((i9>>6)&7)<<4)|((i9&7)<<7)|(((i9>>3)&7)<<14)
   a0s=(c9-pw)&M;e0s=(a0s+ce0)&M;xv=(cx0+S0(a0s)+mj(a0s,cv[0],cv[1])+S1(e0s)+ch(e0s,cv[4],cv[5])-a0s)&M
   if((xv-0x76fa8983)&31)==0:pushes+=1
  if len(cv)==8:b0_ok+=1
 e2e_w=0
 for b15,a0,a1,a2,a3,w11,w18,rc in WITS:
  cv,_,_,_=c39(IV,list(B0P)+[b15]);mL=bm1(cv,a0,a1,a2,a3)
  ce0=(cv[3]-S0(cv[0])-mj(cv[0],cv[1],cv[2]))&M;cw0=(ce0-cv[3]-cv[7]-S1(cv[4])-ch(cv[4],cv[5],cv[6])-K[0])&M
  c9=(0x7d7caace-s1_14-cw0)&M;pw=(c9-a0)&M;e0=(a0+ce0)&M;s0a=S0(a0);mja=mj(a0,cv[0],cv[1]);s1e=S1(e0);che=ch(e0,cv[4],cv[5])
  ch0=(-cv[6]-K[1])&M;u=(a1-(s0a+mja+s1e+che-ch0))&M;Rv=((pw+s0a+mja+s1e+che-ch0-C_BASE)-(s0(u)-u))&M
  p0=(pw&~((7<<4)|(7<<7)|(7<<14)))&0x3fffffff
  if p0==0x3ffe3c0f and(Rv&0x7fffffff)in tw and f9((pw-s0(u))&M)and f8(mL[8])and f8(mL[10]):e2e_w+=1;f9_ok_c+=1
 return slw,fst,pushes,e2e_w,f9_ok_c,b0_ok
def t0(sd):
 no=ns=nc=nw=nck=0;cls=set();w12=int(((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0);e8=int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0)
 for b15,a0,a1,a2,a3,w11,w18,rc in WITS:
  cv,_,_,_=c39(IV,list(B0P)+[b15]);mL=bm1(cv,a0,a1,a2,a3);mR=[(mL[i]+D16[i])&M for i in range(16)]
  _,AL,EL,wL=c39(cv,mL);_,AR,ER,wR=c39(cv,mR);dw=[(wR[i]-wL[i])&M for i in range(39)]
  p8=all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8))
  s17=(mL[11]==w11 and wL[18]==wR[18]==w18 and AL[16]==A16L and AR[16]==A16R and AL[17]==AR[17]==A17 and EL[16]==E16L and ER[16]==E16R and EL[17]==E17L and ER[17]==E17R and((ER[15]-EL[15])&M)==DE15 and((AR[15]-AL[15])&M)==DA15)
  s18=(((AR[18]-AL[18])&M)==DA18 and ER[18]==EL[18])
  sch=(all(dw[i]==0 for i in range(18,24))and dw[24]==0x06020000 and dw[25]==0 and dw[27]==0)
  rk=R26.get((s0((w11+DW11)&M)-s0(w11))&M,0)
  no+=int(p8 and s17);ns+=int(s18);nc+=int(sch)
  if rk==rc and rc>0:cls.add(rc);nw+=rc
  nck+=int(((w11^(w11+DW11))&M)==W11M)
 slw,fst,pushes,ew,f9c,b0k=mini_e2e(sd)
 return{"std_iv_wits_ok":no,"std_iv_s18_diff_ok":ns,"std_iv_sched_ok":nc,"distinct_r26_cls":len(cls),"r26_sum_div_16384":nw//16384,"w11_carry_kill_ok":nck,"w12_ds0_ok":w12,"e8_s1_ok":e8,"e2e_cvs_tested":b0k,"e2e_s1_slow":slw,"e2e_s1_fast":fst,"e2e_lo5_hits":pushes,"e2e_wit_recall_ok":ew,"all_trial0_ok":int(no==8 and ns==8 and nc==8 and len(cls)==5 and nck==8 and w12 and e8 and b0k==128 and slw+fst==128 and ew==8)}
def tn(sd):
 h=hashlib.shake_256(bytes.fromhex(sd)).digest(96);ws=[int.from_bytes(h[4*i:4*i+4],"big")for i in range(24)]
 w11b=WITS[0][5];rh=0;f8h=0
 for k in range(16):
  wk=(w11b^(ws[k]&0xE8E91000))&M;rh+=int(((s0((wk+DW11)&M)-s0(wk))&M)in R26)
  w8=ws[k]
  for by,bw,tg in((13,20,0),(24,10,0),(28,3,0)):
   if((s0(w8)>>by)&1)!=tg:w8^=1<<bw
  f8h+=int(f8(w8))
 mL=ws[:16];mL[12:16]=[W12,W13,W14,W15];mR=[(mL[i]+D16[i])&M for i in range(16)]
 for idx in(8,10):
  w_=mL[idx]
  for by,bw in((13,20),(24,10),(28,3)):
   if(s0(w_)>>by)&1:w_^=1<<bw
  mL[idx]=w_
 mL[9]=0x13cc642c;mL[11]=w11b
 mL[1]=(0x3b283423-s1(W15)-mL[10]-s0(mL[2]))&M;mL[0]=(0x7d7caace-s1(W14)-mL[9]-s0(mL[1]))&M
 mR=[(mL[i]+D16[i])&M for i in range(16)]
 cv,_,_,_=c39(IV,ws[:16]);_,AL,EL,wL=c39(cv,mL);_,AR,ER,wR=c39(cv,mR)
 dw=[(wR[i]-wL[i])&M for i in range(39)]
 sch_ok=int(dw[23]==0 and dw[24]==0x06020000 and dw[25]==0 and dw[27]==0 and(dw[26]!=0x80000000 or((s1((wL[26]+0x80000000)&M)-s1(wL[26]))&M)!=0x00203000 or all(dw[i]==0 for i in range(28,39))))
 m4=(ws[20]-s1(ws[18])-ws[13]-s0(ws[5]))&M;m3=(ws[19]-s1(ws[17])-ws[12]-s0(m4))&M;m2=(ws[18]-s1(ws[16])-ws[11]-s0(m3))&M
 m1=(ws[17]-s1(ws[15])-ws[10]-s0(m2))&M;m0=(ws[16]-s1(ws[14])-ws[9]-s0(m1))&M
 ww=[m0,m1,m2,m3,m4]+ws[5:16]+[0]*5
 for i in range(16,21):ww[i]=(s1(ww[i-2])+ww[i-7]+s0(ww[i-15])+ww[i-16])&M
 return{"pre8_collide_ok":int(all(AL[r]==AR[r]and EL[r]==ER[r]for r in range(8))),"w12_ds0_ok":int(((s0((W12+DW12)&M)-s0(W12)+DW11)&M)==0),"dw27_38_zero_ok":sch_ok,"w11_free_r26_hits":rh,"f8_forced_hits":f8h,"sfs_bwd5_ok":int(ww[16:21]==ws[16:21]),"e8_s1_ok":int(((S1(E8^0x80000000)-S1(E8))&M)==0x01efffc0)}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0(t["seed"])if int(t["trial"])==0 else tn(t["seed"])}for t in req["trials"]]},separators=(",",":"),sort_keys=True))
