"""DC-v3 suite."""
import hashlib,json,math,random,sys
M32=0xFFFFFFFF;M256=(1<<256)-1
IV=(
 0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19,
)
K39=(
 0x428A2F98,0x71374491,0xB5C0FBCF,0xE9B5DBA5,0x3956C25B,0x59F111F1,0x923F82A4,0xAB1C5ED5,0xD807AA98,0x12835B01,0x243185BE,0x550C7DC3,0x72BE5D74,0x80DEB1FE,0x9BDC06A7,0xC19BF174,0xE49B69C1,0xEFBE4786,0x0FC19DC6,0x240CA1CC,0x2DE92C6F,0x4A7484AA,0x5CB0A9DC,0x76F988DA,0x983E5152,0xA831C66D,0xB00327C8,0xBF597FC7,0xC6E00BF3,0xD5A79147,0x06CA6351,0x14292967,0x27B70A85,0x2E1B2138,0x4D2C6DFC,0x53380D13,0x650A7354,0x766A0ABB,0x81C2C92E,
)
CV_PUB=(958857272,0x48B1DB34,710078035,0x3CCEBF95,0x0C46E14C,468090574,0xC419180A,0xD107377E)
M_PUB=(0xE3DA7E02,3300053,0xAC6246B3,0x86B50B22,0xE958B1FE,626885407,0xEF60AA41,863036707,0xF7793B56,5238984,4681481,485413692,0xE80E8582,0xAA6E62C3,0x43768778,0x4890B65C)
T_E=(0x899478A0,0xB227EFF1,0x9E2B27ED,0xFF01B8E4);T_A=(0xD491068F,0x5E52D03D,0x738FA869,0xCAEFBAC9)
T_W=(0xE81E9D82,0xAA6E62C3,0x43768778,0x4890B65C)
KD=(0,0,0,0,0,0,0,0,0x40000000,0xF7801000,0xC0000000,0x0601DCD4,0xFFEFE800,0,0,0);D8,T8=0x40000000,0x087FF000
D9,T9=0xF7801000,0x03010000;D10,T10=0xC0000000,0x087FF000;D11=0x0601DCD4;G16,W17PUB=0xBCA1C321,0x71E9BA98
CB,FC,TC,W2_=0x0C349BC6,0x008D17B4,0x0CC1B37A,0x9343F474;EB1,R2=0x16082201,0x18B81020
C26=(0x008D1814,0x008D17B4,0x008D17F4)
K30_TAB=(
 (0x1A727AEC,0x1A72BAEC,0x1A72FAEC),
 (0x1A72796C,0x1A72B96C,0x1A72F96C),
 (0x1A727AE4,0x1A72BAE4,0x1A72FAE4),
 (0x1A727B64,0x1A72BB64,0x1A72FB64),
)
REC_U6_GATES=216
_BP_G=(
 86082,102481,102480,111057,123330,90226,94418,106769,106768,98865,148002,151842,16384,73856,86320,131472,156240,164464,172688,180912,189136,192817,192816,156433,205570,53312,86336,102768,213808,222032,230256,233473,4096,53376,78112,94528,131488,156240,238384,246704,254928,263152,271376,279600,287824,290841,290832,238741,304258,82128,102768,209312,316608,324832,327817,327808,132389,341266,16384,57456,86304,106848,152080,353616,361840,370064,378288,381153,381152,136689,394722,16384,53360,82208,90448,102768,151968,402224,411184,419408,427632,435856,444080,446713,446704,399093,460514,4096,24656,36976,65744,74000,90432,98672,110992,152048,238384,464192,472864,481088,489312,497536,505760,513984,522208,530432,538656,546880,548897,548896,309377,563314,4096,28768,69888,82208,98656,127376,209488,463776,575664,583888,592112,600336,608560,616784,625008,626841,626832,346549,641442,57552,94528,106896,209424,653792,662016,670240,671905,671904,645729,686674,16400,61568,78112,102736,152064,238176,693776,703136,711360,719584,727808,736032,737457,737456,691041,752466,86080,90224,94416,151840,389648,446880,781200,328816,764736,770048,110672,307232,344208,98576,209216,766352,758176,813984,818208,810032,237584,127072,155952,847008,131200,822336,863424,851152,463104,834448,834704,855184,879872,891968,895552,896304,871696,61440,397712,848272,799136,871328,830528,834688,842896,883904,945712,888000,953808,875792,875824,966224,920944,974496,925136,982592,916960,990752,
)
_BP_U=(
 476,438,379,466,436,114,143,268,380,370,50,472,372,161,307,328,360,480,374,186,219,441,52,376,94,423,382,386,385,463,380,484,
)
O_B1=0;O_S8=1;O_V8=2;O_S16=3;O_U16=4;O_A16=5;O_S24=6;O_B32=7
O_E32=8;O_S32=9;O_U32=10;O_Z32=11;O_A32=12;O_S48=13;O_S64=14;O_S128=15
O_U128=16;O_A128=17;O_B256=18;O_BR=19;O_C39=20;N_OPS=21
OP_CAP=(
 1,24,77,48,61,74,72,32,63,96,125,137,154,144,192,384,509,634,256,192,67133,
)
EV_BAND=0;EV_SLOW1=1;EV_SLOW2=2;EV_BM1H=3;EV_UTAB=4;EV_CLAW0=5;EV_CLAW1=6;EV_CLAW2=7;EV_S2C=8
EV_KAP=9;EV_F10=10;EV_GOOD=11;N_EV=12
EV_WIN=(1670950, 210224, 13488, 1023940, 1617919, 12318, 12270, 12276, 508788, 32821, 2192, 103)
W_TOTAL=278<<60
GB_E=(508881580995967843791634214, 63612927406608136039249200, 3976873557333856449737904, 311116435451444506833952708, 491425984775520951081676799, 3615281905953233835143198, 3615080725091329614295022, 3616119337919044403605492, 151719637583062298530399092, 9483716066692914191826997, 208267498846069878425744, 13578964803121414406247);MEM_WORDS=30400;BM_B=0
UT_B=8192;K4_B=29696;A2V_B=29976;A3T_B=30296;T5_B=30344
def ror32(x,k):return ((x>>k)|(x<<(32-k)))&M32
def S0(x):return ror32(x,2)^ror32(x,13)^ror32(x,22)
def S1(x):return ror32(x,6)^ror32(x,11)^ror32(x,25)
def s0(x):return ror32(x,7)^ror32(x,18)^(x>>3)
def s1(x):return ror32(x,17)^ror32(x,19)^(x>>10)
def CH(e,f,g):return ((e&f)^((~e)&g))&M32
def MAJ(a,b,c):return (a&b)^(a&c)^(b&c)
def inF8(w):return ((s0((w+D8)&M32)-s0(w))&M32)==T8
def inF9(w):return ((s0((w+D9)&M32)-s0(w))&M32)==T9
def inF10(w):return ((s0((w+D10)&M32)-s0(w))&M32)==T10
def inF11(w):
 d=(s0((w+D11)&M32)-s0(w))&M32
 return d==0x2000BE60 or d==0xE000BE60
def comp39(cv,w16):
 w=list(w16)+[0]*23
 for i in range(16,39):w[i]=(w[i-16]+s0(w[i-15])+w[i-7]+s1(w[i-2]))&M32
 a,b,c,d,e,f,g,h=cv
 for r in range(39):
  t1=(h+S1(e)+CH(e,f,g)+K39[r]+w[r])&M32;t2=(S0(a)+MAJ(a,b,c))&M32;h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M32,c,b,a,(t1+t2)&M32
 return [
  (a+cv[0])&M32,(b+cv[1])&M32,(c+cv[2])&M32,(d+cv[3])&M32,
  (e+cv[4])&M32,(f+cv[5])&M32,(g+cv[6])&M32,(h+cv[7])&M32,
 ]
def verify_good_pair_full(cv,a0,a1,a2,a3):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,T_A[0],T_A[1],T_A[2],T_A[3],0,0,0,0];E=[cv[7],cv[6],cv[5],cv[4],0,0,0,0,0,0,0,0,T_E[0],T_E[1],T_E[2],T_E[3]];M0=[0]*12+list(T_W)
 for r in range(12):
  d,f,g,h,e=A[r],E[r],E[r+1],E[r+2],E[r+3]
  if r<8:b=A[r+3];t1=(A[r+4]-S0(b)-MAJ(b,A[r+2],A[r+1]))&M32;E[r+4]=(d+t1)&M32
  else:t1=(E[r+4]-d)&M32
  M0[r]=(t1-f-S1(e)-CH(e,h,g)-K39[r])&M32
 M1=[(M0[i]+KD[i])&M32 for i in range(16)];w0=list(M0)+[0]*4;w1=list(M1)+[0]*4
 for i in range(16,20):
  w0[i]=(w0[i-16]+s0(w0[i-15])+w0[i-7]+s1(w0[i-2]))&M32;w1[i]=(w1[i-16]+s0(w1[i-15])+w1[i-7]+s1(w1[i-2]))&M32
 if w0[16]!=G16 or w0[17]!=W17PUB:return False,M0
 if ((w1[16]-w0[16])&M32)!=0xF7801000 or ((w1[17]-w0[17])&M32)!=0xC0000000:return False,M0
 if not (inF8(M0[8]) and inF9(M0[9]) and inF10(M0[10]) and inF11(M0[11])):return False,M0
 s0s=list(cv);s1s=list(cv)
 for r in range(18):
  t1=(s0s[7]+S1(s0s[4])+CH(s0s[4],s0s[5],s0s[6])+K39[r]+w0[r])&M32;t2=(S0(s0s[0])+MAJ(s0s[0],s0s[1],s0s[2]))&M32
  s0s=[(t1+t2)&M32,s0s[0],s0s[1],s0s[2],(s0s[3]+t1)&M32,s0s[4],s0s[5],s0s[6]];t1=(s1s[7]+S1(s1s[4])+CH(s1s[4],s1s[5],s1s[6])+K39[r]+w1[r])&M32
  t2=(S0(s1s[0])+MAJ(s1s[0],s1s[1],s1s[2]))&M32;s1s=[(t1+t2)&M32,s1s[0],s1s[1],s1s[2],(s1s[3]+t1)&M32,s1s[4],s1s[5],s1s[6]]
  if r==7 and (s0s[0]!=T_A[3] or s0s[1]!=T_A[2] or s0s[2]!=T_A[1] or s0s[3]!=T_A[0]):return False,M0
  if r==11 and (s0s[4]!=T_E[3] or s0s[5]!=T_E[2] or s0s[6]!=T_E[1] or s0s[7]!=T_E[0]):return False,M0
  if r==16 and (((s1s[0]-s0s[0])&M32)!=0xFCFF0000 or ((s1s[4]-s0s[4])&M32)!=0x00000100):return False,M0
  if r==17 and (((s1s[0]-s0s[0])&M32)!=0 or ((s1s[4]-s0s[4])&M32)!=0x807D6401):return False,M0
 return True,M0
def rec_u6_bp(G26,seed6):
 v=[(G26>>(5+i))&1 for i in range(21)]+[(seed6>>i)&1 for i in range(6)]
 for g in _BP_G:
  op=g&3;va=v[(g>>4)&255]^((g>>2)&1);vb=v[g>>12]^((g>>3)&1);v.append((va^vb) if op==0 else ((va&vb) if op==1 else (va|vb)))
 u=0
 for i,e in enumerate(_BP_U):u|=(v[e>>1]^(e&1))<<i
 return u
K4_C11=(T_A[3]-S0(T_A[2])-MAJ(T_A[2],T_A[1],T_A[0]))&M32;K4_CA10=(T_A[2]-S0(T_A[1]))&M32
K4_W11C=(T_E[3]-T_A[3]-K4_C11-S1(T_E[2])-CH(T_E[2],T_E[1],T_E[0])-K39[11])&M32
C_C17=(s1(T_W[3])+T_E[2]-T_A[2]-S1(T_E[1])-K39[10])&M32
def _b8_5_basis():
 rows=[1<<(32+r) for r in range(32)]
 for c in range(32):
  v=s0(1<<c)
  for r in range(32):
   if (v>>r)&1:rows[r]|=1<<c
 for col in range(32):
  piv=col
  while not ((rows[piv]>>col)&1):piv+=1
  rows[col],rows[piv]=rows[piv],rows[col]
  for r in range(32):
   if r!=col and ((rows[r]>>col)&1):rows[r]^=rows[col]
 inv_r=[rows[r]>>32 for r in range(32)]
 def s0_inv(B):
  u=0
  for r in range(32):
   if (B&inv_r[r]).bit_count()&1:u|=1<<r
  return u
 fx=(1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27)|(1<<2)|(1<<10)|(1<<1);B0=(1<<2)|(1<<10);u0=s0_inv(B0);Bv=[];uv=[]
 for b in range(32):
  if not ((fx>>b)&1):
   bv=1<<b
   if b==19:bv|=1<<2
   if b==31:bv|=1<<10
   if b==29:bv|=1<<1
   Bv.append(bv);uv.append(s0_inv(bv))
 rhs0=(B0^u0)&31;dv=[(Bv[i]^uv[i])&31 for i in range(24)];mat=[]
 for r in range(5):
  row=((rhs0>>r)&1)<<24
  for c in range(24):
   if (dv[c]>>r)&1:row|=1<<c
  mat.append(row)
 pivs=[];r=0
 for c in range(24):
  p=-1
  for rr in range(r,5):
   if (mat[rr]>>c)&1:p=rr;break
  if p<0:continue
  mat[r],mat[p]=mat[p],mat[r]
  for rr in range(5):
   if rr!=r and ((mat[rr]>>c)&1):mat[rr]^=mat[r]
  pivs.append(c);r+=1
 free=[c for c in range(24) if c not in pivs];g0=0;B_base=B0;u_base=u0
 for ri,pc in enumerate(pivs):
  if (mat[ri]>>24)&1:g0|=1<<pc;B_base^=Bv[pc];u_base^=uv[pc]
 fg=[];fB=[];fu=[]
 for fc in free:
  gv=1<<fc;bv=Bv[fc];u_=uv[fc]
  for ri,pc in enumerate(pivs):
   if (mat[ri]>>fc)&1:gv|=1<<pc;bv^=Bv[pc];u_^=uv[pc]
  fg.append(gv);fB.append(bv);fu.append(u_)
 return g0,B_base,u_base,fg,fB,fu
class DC3Tables:
 def __init__(self):
  self.mem=[0]*MEM_WORDS;self.lane_p=[0]*8
  for l in range(256):
   for b in range(8):
    if (l>>b)&1:self.lane_p[b]|=1<<l
  self.swar_tag5_mask=0;self.swar_bit6_mask=0
  for s in range(23):
   self.swar_bit6_mask|=1<<(6+11*s)
   for b in range(6,11):self.swar_tag5_mask|=1<<(b+11*s)
  for tag in range(32):
   bc=0
   for s in range(23):
    for b in range(5):
     if (tag>>b)&1:bc|=1<<(6+b+11*s)
   self.mem[T5_B+tag]=bc
  g0,B_base,u_base,fg,fB,fu=_b8_5_basis();entries=[0]*(1<<19);g=g0;B=B_base;u=u_base
  for k in range(1<<19):
   if k:bit=(k&-k).bit_length()-1;g^=fg[bit];B^=fB[bit];u^=fu[bit]
   G=(B-u)&M32;car=G^u^B
   seed6=(
    ((car>>9)&1)
    | (((car>>12)&1)<<1)
    | (((car>>18)&1)<<2)
    | (((car>>22)&1)<<3)
    | (((u>>10)&1)<<4)
    | (((u>>22)&1)<<5)
   );d26=(G>>5)&0x1FFFFF;gi=g^(g>>16);gi^=gi>>8;gi^=gi>>4;gi^=gi>>2;gi^=gi>>1;entries[k]=(gi<<27)|(d26<<6)|seed6
  entries.sort();self.b8_entries=entries;slot_cnt=bytearray(21504);packed=0;mem=self.mem
  for ent in entries:
   seed6=ent&63;d26=(ent>>6)&0x1FFFFF;hi=d26>>10;q,r_=divmod(hi,21);buck=(r_<<10)|(d26&1023);sc=slot_cnt[buck]
   if sc<23:
    slot_cnt[buck]=sc+1;tag5=(q%31)+1;mem[UT_B+buck]|=((tag5<<6)|seed6)<<(sc*11);mem[BM_B+(d26>>8)]|=1<<(d26&255);packed+=1
  self.packed=packed;c_base=(K4_CA10-C_C17)&M32;a3s=[[[[] for _ in range(4)] for _ in range(3)] for _ in range(4)]
  for f in range(4):
   for s in range(3):
    k30=K30_TAB[f][s];states=[(0,0,0)]
    for i in range(32):
     ta1=(T_A[1]>>i)&1;ta0=(T_A[0]>>i)&1;te1=(T_E[1]>>i)&1;te0=(T_E[0]>>i)&1;kc=(K4_C11>>i)&1;cb=(c_base>>i)&1;kb=(k30>>i)&1;r2b=(R2>>i)&1;eb1b=(EB1>>i)&1;nxt=[]
     for a3,ce,ceq in states:
      for x in (0,1):
       se=x+kc+ce;e11b=se&1;nce=se>>1
       if r2b and e11b!=eb1b:continue
       if i<30:
        mj=(ta1&ta0)^(ta1&x)^(ta0&x);ch=(te1&te0)^((1-te1)&e11b);val=ceq+cb+ch-mj-kb
        if val&1:continue
        nceq=val>>1
       else:nceq=0
       nxt.append((a3|(x<<i),nce,nceq))
     states=nxt
    good_a3=sorted([a for a,_,_ in states if inF11((K4_W11C-a)&M32)])
    for a3 in good_a3:
     E11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;kap=(t16-(C_C17-CH(T_E[1],T_E[0],E11)))&M32;a3s[f][s][kap>>30].append(a3)
  for f in range(4):
   for s in range(3):
    for ki in range(4):
     assert len(a3s[f][s][ki])==8
     w=0
     for j,a3 in enumerate(a3s[f][s][ki]):w|=a3<<(32*j)
     mem[A3T_B+(f*3+s)*4+ki]=w
  cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6);lv=[[[j for j in range(6) if ((cap_c[j]>>s)&1) and cap_a[j]<i<=cap_b[j]] for i in range(33)] for s in range(3)];ta0,te0=T_A[0],T_E[0]
  def add_weights(WT,K_,t16,a3,E11,fib):
   for s in range(3):
    g=s-1;cur={0:[0]}
    for i in range(14):
     lvi=lv[s][i];lvn=lv[s][i+1];kb=(K_>>i)&1;tb=(t16>>i)&1;ab=(a3>>i)&1;eb=(E11>>i)&1;fb_=(fib>>i)&1;ta0b=(ta0>>i)&1;te0b=(te0>>i)&1;nxt={}
     for v,a2l in cur.items():
      cy=v&1;bw=(v>>1)&1;b10=(v>>2)&1;cp=[0]*6
      for k,j in enumerate(lvi):cp[j]=(v>>(3+k))&1
      for x in (0,1):
       Y=tb^x^cy;mj=(ab|x) if ta0b else (ab&x);ch=eb if te0b else Y
       if not (1^mj^ch^bw^fb_):continue
       W=kb^x^b10;ok=True
       for j in lvi:
        if cap_b[j]==i:
         c_=cp[j]
         if j==0 or j==1:want=1^c_
         elif j==2:want=c_
         elif j==3 or j==4:want=c_^g
         else:want=1^c_^g
         if W!=want:
          ok=False
          break
       if not ok:continue
       nv=(
        ((x&cy)|((x|cy)&tb))
        | ((((1^mj)&ch)|((1^mj^ch)&bw))<<1)
        | (((x&b10)|((x|b10)&(1^kb)))<<2)
       )
       for k,j in enumerate(lvn):nv|=(W if cap_a[j]==i else cp[j])<<(3+k)
       if nv in nxt:
        dst=nxt[nv]
        if x:
         b_=1<<i
         for a in a2l:dst.append(a|b_)
        else:dst.extend(a2l)
       else:
        if x:b_=1<<i;nxt[nv]=[a|b_ for a in a2l]
        else:nxt[nv]=list(a2l)
     cur=nxt
     if not cur:break
    if not cur:continue
    layers=[set(cur.keys())];trans=[]
    for i in range(14,32):
     lvi=lv[s][i];lvn=lv[s][i+1];kb=(K_>>i)&1;tb=(t16>>i)&1;ab=(a3>>i)&1;eb=(E11>>i)&1;fb_=(fib>>i)&1;ta0b=(ta0>>i)&1;te0b=(te0>>i)&1;nxt_set=set();tr={}
     for v in layers[-1]:
      cy=v&1;bw=(v>>1)&1;b10=(v>>2)&1;cp=[0]*6
      for k,j in enumerate(lvi):cp[j]=(v>>(3+k))&1
      outs=[]
      for x in (0,1):
       Y=tb^x^cy;mj=(ab|x) if ta0b else (ab&x);ch=eb if te0b else Y
       if not (1^mj^ch^bw^fb_):continue
       W=kb^x^b10;ok=True
       for j in lvi:
        if cap_b[j]==i:
         c_=cp[j]
         if j==0 or j==1:want=1^c_
         elif j==2:want=c_
         elif j==3 or j==4:want=c_^g
         else:want=1^c_^g
         if W!=want:
          ok=False
          break
       if not ok:continue
       if i==30 and (W!=(0 if s else 1) or (Y^eb)!=0):continue
       if i==31 and s and W!=(1 if g else 0):continue
       nv=(
        ((x&cy)|((x|cy)&tb))
        | ((((1^mj)&ch)|((1^mj^ch)&bw))<<1)
        | (((x&b10)|((x|b10)&(1^kb)))<<2)
       )
       for k,j in enumerate(lvn):nv|=(W if cap_a[j]==i else cp[j])<<(3+k)
       outs.append(nv);nxt_set.add(nv)
      if outs:tr[v]=outs
     trans.append(tr);layers.append(nxt_set)
     if not nxt_set:break
    if len(layers)<19 or not layers[-1]:continue
    dp={v:1 for v in layers[-1]}
    for i in range(17,-1,-1):
     tr=trans[i];ndp={}
     for v,outs in tr.items():
      tot=0
      for nv in outs:tot+=dp.get(nv,0)
      if tot:ndp[v]=tot
     dp=ndp
    for v,a2l in cur.items():
     w_=dp.get(v,0)
     if w_:
      for a in a2l:WT[a]+=w_
  self.sched=[[],[],[]];k4q_wa=K4_B;a2v_wa=A2V_B;s1_tw3=s1(T_W[3])
  for c in range(3):
   fib=C26[c]
   for f in range(4):
    WT=[[0]*16384 for _ in range(3)]
    for s in range(3):
     for ki in range(4):
      kap=K30_TAB[f][s]|(ki<<30);K_=(-kap-s1_tw3)&M32
      for a3 in a3s[f][s][ki]:
       E11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;add_weights(WT[s],K_,t16,a3,E11,fib)
    wsum=[WT[0][i]+WT[1][i]+WT[2][i] for i in range(16384)];ord_=[i for i in range(16384) if wsum[i]>0];ord_.sort(key=lambda i:(-wsum[i],i));nb=(len(ord_)+255) // 256
    for b in range(nb):
     es=[0,0,0]
     for k in range(b*256,min((b+1)*256,len(ord_))):
      for s in range(3):es[s]+=WT[s][ord_[k]]
     if es[0]<3200000:break
     nsib=1
     if es[1]>=1800000:nsib=2
     if nsib==2 and es[2]>=1600000:nsib=3
     self.sched[c].append((f,nsib,k4q_wa,a2v_wa))
     for lane in range(256):
      idx=b*256+lane;a2v=ord_[idx] if idx<len(ord_) else ord_[0]
      for bit in range(14):
       if (a2v>>bit)&1:mem[k4q_wa+bit]|=1<<lane
      mem[a2v_wa+(lane>>4)]|=a2v<<((lane&15)*16)
     k4q_wa+=14;a2v_wa+=16
  assert k4q_wa==A2V_B and a2v_wa==A3T_B
class Meter:
 __slots__=("c","ev","oob_ok","verif_fail","cap_aborts","coll_found","good_pairs")
 def __init__(self):
  self.c=[0]*N_OPS;self.ev=[0]*N_EV;self.oob_ok=1;self.verif_fail=0;self.cap_aborts=0;self.coll_found=0;self.good_pairs=[]
 def gates(self):
  tot=0
  for i in range(N_OPS):tot+=self.c[i]*OP_CAP[i]
  return tot
THM41_M=(
 (0,0,0,0,0,0,0,1,8,0,1,1,1,0,0,0,13,25,0,22,0),
 (568,0,0,0,112,72,0,67,64,0,1,0,166,0,0,0,0,0,800,1138,1),
 (5,3,3,4,3,0,0,12,1,2,1,1,13,0,2,2,0,0,0,6,0),
 (0,0,0,1,1,0,0,0,0,1,1,0,1,0,1,1,0,0,0,2,0),
 (1,0,0,1,1,0,0,0,0,0,1,0,1,0,0,0,0,0,0,1,0),
 (2,0,0,5,4,11,0,0,1,0,1,0,2,0,0,0,0,0,6,2,0),
 (217,1,0,1,0,0,1,3,4,0,1,1,4,2,0,0,0,0,0,4,0),
 (98,0,0,98,105,105,0,233,30,0,1,0,56,0,0,0,0,0,1725,594,0),
 (98,0,0,98,105,105,0,219,28,0,1,0,54,0,0,0,0,0,1659,568,0),
 (84,0,0,84,90,90,0,205,26,0,1,0,51,0,0,0,0,0,1488,513,0),
 (50,0,0,2,1,3,0,3,10,1,1,1,5,0,1,1,0,0,0,11,0),
 (1,0,0,1,1,1,0,92,18,0,1,0,39,0,0,0,0,0,0,27,0),
 (0,0,0,0,0,0,0,19,1,0,1,0,14,0,0,0,0,0,0,2,0),
 (7,0,0,0,0,0,0,580,32,0,1,0,421,0,0,0,0,0,0,26,2),
)
def thm41_window_bound(w_cv,ev):
 mults=(1,w_cv)+tuple(ev);ub=[0]*N_OPS
 for r_i,mult in enumerate(mults):
  row=THM41_M[r_i]
  for k in range(N_OPS):ub[k]+=mult*row[k]
 return ub
def run_window_py(tbl,win_id,w_cv,caps=None,rho=(0,0,0,0,0,0,0,0)):
 """Exact 0-op Python mirror of dc3_prod_v3.c run_window."""
 m=Meter();C=m.c;mem=tbl.mem;lane_p=tbl.lane_p;tag5_mask=tbl.swar_tag5_mask;bit6_mask=tbl.swar_bit6_mask
 def ld2(wa):
  C[O_U16]+=1;C[O_B1]+=1;C[O_S16]+=1;ok=1 if wa<MEM_WORDS else 0;m.oob_ok&=ok
  return mem[wa if ok else 0]
 def bsel(w,idx):
  C[O_S128]+=1;C[O_S64]+=1;C[O_S32]+=1;C[O_S16]+=1;C[O_S8]+=1;C[O_V8]+=1
  return (w>>(idx&255))&1
 def bsel_p2(w,idx):
  C[O_S128]+=1;C[O_S64]+=1;C[O_S32]+=1;C[O_S16]+=1;C[O_B1]+=3;C[O_S8]+=2;C[O_V8]+=2
  return (w>>(idx&255))&1,(w>>((idx-2)&255))&1
 def mux23_6b(w,slot):
  C[O_S48]+=2;C[O_S24]+=1;C[O_S16]+=1;C[O_S8]+=1
  return (w>>(slot*11))&63
 def la2(a2val_base,lane):
  C[O_A16]+=1;w=ld2(a2val_base+(lane>>4));C[O_S128]+=1;C[O_S64]+=1;C[O_S32]+=1;C[O_S16]+=1
  return (w>>((lane&15)*16))&0x3FFF
 def wh23(hm):
  out=0
  for s in range(23):
   if (hm>>(6+11*s))&1:out|=1<<s
  return out
 def cev(ek):
  C[O_U32]+=1;C[O_BR]+=1
  if caps is not None and m.ev[ek]>=caps[ek]:
   m.cap_aborts+=1
   return True
  C[O_A32]+=1;m.ev[ek]+=1
  return False
 def hac(a,c,bit):
  C[O_BR]+=1;C[O_B256]+=2
  if bit:return (a^c)^M256,a|c
  return a^c,a&c
 def sub_cv(kbit,a,bw):
  C[O_BR]+=1;C[O_B256]+=2
  if kbit:return (a^bw)^M256,a&bw
  return a^bw,a|bw
 def fa(a,b,c):
  C[O_B256]+=5;t=a^b
  return t^c,(a&b)|(t&c)
 def s1_blk(cv,blk,cw,eb,a_off):
  d,i_,e,j_=cv[0],cv[1],cv[4],cv[5];a_base=0x7FFC0E07|(blk<<15);C[O_A32]+=15;C[O_B32]+=7;diff_lo3=(a_off&7)-7;a0_c=diff_lo3&7;bw3=1 if diff_lo3<0 else 0;a0=[0]*32;k3=(a_off>>3)&1;C[O_BR]+=2
  if bw3==0:a0[3]=(lane_p[0]^M256) if k3 else lane_p[0];bw=0 if k3 else lane_p[0]
  else:a0[3]=lane_p[0] if k3 else (lane_p[0]^M256);bw=lane_p[0] if k3 else M256
  for b in range(4,9):a0[b],bw=sub_cv((a_off>>b)&1,lane_p[b-3],bw)
  bw9=bw;v9_0=((a_off>>9)&0xF)-7;v9_1=((a_off>>9)&0xF)-8;bw13_0=1 if v9_0<0 else 0;bw13_1=1 if v9_1<0 else 0
  for b in range(9,13):
   c0=(v9_0>>(b-9))&1;c1=(v9_1>>(b-9))&1;C[O_B1]+=1;C[O_BR]+=2;a0[b]=(M256 if c0 else 0) if c0==c1 else (bw9 if c1 else (bw9^M256))
  C[O_B1]+=1;C[O_BR]+=2;bw13=(M256 if bw13_0 else 0) if bw13_0==bw13_1 else (bw9 if bw13_1 else (bw9^M256));bw=bw13;a0[13],bw=sub_cv((a_off>>13)&1,lane_p[6],bw);a0[14],bw=sub_cv((a_off>>14)&1,lane_p[7],bw);bw15=bw
  hi0=((a_off>>15)-(a_base>>15))&0x1FFFF;hi1=((a_off>>15)-(a_base>>15)-1)&0x1FFFF
  for b in (15,16,17,22,23,24,25,26):
   sh=b-15;c0=(hi0>>sh)&1;c1=(hi1>>sh)&1;C[O_B1]+=1;C[O_BR]+=2;a0[b]=(M256 if c0 else 0) if c0==c1 else (bw15 if c1 else (bw15^M256))
  e0_lo3=a0_c+(eb&7);e0_c=e0_lo3&7;e0=[0]*32;eb3=(eb>>3)&1;C[O_BR]+=2
  if e0_lo3<8:e0[3]=(a0[3]^M256) if eb3 else a0[3];cy=a0[3] if eb3 else 0
  else:e0[3]=a0[3] if eb3 else (a0[3]^M256);cy=M256 if eb3 else a0[3]
  for b in range(4,15):e0[b],cy=hac(a0[b],cy,(eb>>b)&1)
  c15=cy;eb_hi=eb>>15;C[O_A32]+=4;eh00=(hi0+eb_hi)&0x1FFFF;eh01=(hi0+eb_hi+1)&0x1FFFF;eh10=(hi1+eb_hi)&0x1FFFF;eh11=(hi1+eb_hi+1)&0x1FFFF;has_f=[0,0,0,0,0];val_f=[0,0,0,0,0]
  for b in (15,25,26,27,28,29):
   sh=b-15;tt=(((eh00>>sh)&1)<<3)|(((eh01>>sh)&1)<<2)|(((eh10>>sh)&1)<<1)|((eh11>>sh)&1);inv=0;C[O_BR]+=1
   if tt&8:tt^=15;inv=1
   C[O_B1]+=3;C[O_BR]+=1
   if tt==0:r=0
   else:
    C[O_B1]+=3;C[O_BR]+=1
    if tt==3:r=bw15
    else:
     C[O_B1]+=3;C[O_BR]+=1
     if tt==5:r=c15
     else:
      C[O_BR]+=4;fi=0 if tt==6 else (1 if tt==1 else (2 if tt==7 else (3 if tt==2 else 4)))
      if not has_f[fi]:
       C[O_B256]+=1
       if fi==0:val_f[0]=bw15^c15
       elif fi==1:val_f[1]=bw15&c15
       elif fi==2:val_f[2]=bw15|c15
       elif fi==3:val_f[3]=bw15&(c15^M256)
       else:val_f[4]=(bw15^M256)&c15
       has_f[fi]=1
      r=val_f[fi]
   C[O_BR]+=1;e0[b]=(r^M256) if inv else r
  k5=(FC+cw+1+(MAJ(a0_c,d,i_)&7)+(CH(e0_c,e,j_)&7)+((~a0_c)&7))&31;s0v=[0]*5;s1v=[0]*5;C[O_B256]+=1;s0v[0]=a0[13]^a0[22];C[O_BR]+=1
  if (a0_c>>2)&1:s0v[0]^=M256
  for b in range(1,5):C[O_B256]+=2;s0v[b]=a0[b+2]^a0[b+13]^a0[b+22]
  for b in range(5):C[O_B256]+=2;s1v[b]=e0[b+6]^e0[b+11]^e0[b+25]
  sum0,c1=hac(s0v[0],s1v[0],k5&1);t1,c2a=fa(s0v[1],s1v[1],c1);c2b=0;C[O_BR]+=1
  if (k5>>1)&1:sum1=t1^M256;c2b=t1
  else:sum1=t1
  cols3=[];cols4=[];t2,c3a=fa(s0v[2],s1v[2],c2a);cols3.append(c3a);C[O_BR]+=1
  if (k5>>1)&1:
   sum2,c3b=hac(t2,c2b,(k5>>2)&1);cols3.append(c3b)
  else:
   C[O_BR]+=1
   if (k5>>2)&1:
    sum2=t2^M256;cols3.append(t2)
   else:sum2=t2
  C[O_B256]+=2;hit=((sum0^M256)&(sum1^M256))&sum2;cols3.extend((s0v[3],s1v[3],a0[3]^M256));cols4.extend((s0v[4],s1v[4],a0[4]^M256))
  for b in (3,4):
   db=(d>>b)&1;ib=(i_>>b)&1;C[O_B1]+=1;C[O_BR]+=2
   if db==ib:
    if db:k5=(k5+(1<<b))&31
   else:
    if b==3:cols3.append(a0[3])
    else:cols4.append(a0[4])
   eb_=(e>>b)&1;jb_=(j_>>b)&1;C[O_B1]+=1;C[O_BR]+=2
   if eb_==jb_:
    if eb_:k5=(k5+(1<<b))&31
   else:
    v=e0[b] if eb_ else (e0[b]^M256)
    if b==3:cols3.append(v)
    else:cols4.append(v)
  C[O_U16]+=1;C[O_BR]+=1
  while len(cols3)>=3:
   v1=cols3.pop();v2=cols3.pop();v3=cols3.pop();sv,co=fa(v1,v2,v3);cols3.append(sv);cols4.append(co);C[O_U16]+=1;C[O_BR]+=1
  C[O_U16]+=1;C[O_BR]+=1
  if len(cols3)==2:
   sum3,co=hac(cols3[0],cols3[1],(k5>>3)&1);cols4.append(co)
  else:
   C[O_BR]+=1
   if (k5>>3)&1:
    sum3=cols3[0]^M256;cols4.append(cols3[0])
   else:sum3=cols3[0]
  sum4=cols4[0]
  for k_ in range(1,len(cols4)):C[O_A16]+=1;C[O_U16]+=1;C[O_BR]+=1;C[O_B256]+=1;sum4^=cols4[k_]
  C[O_BR]+=1
  if (k5>>4)&1:sum4^=M256
  C[O_B256]+=2
  return hit&((sum3^M256)&sum4)
 def sbd(s_bit,r_bit,c_in):
  C[O_BR]+=1;C[O_B256]+=2
  if r_bit:return (s_bit^c_in)^M256,(s_bit^M256)|c_in
  return s_bit^c_in,(s_bit^M256)&c_in
 def s2_blk(k4q_wa,w_off,r_claw,k30_list,nsib):
  a2p=[ld2(k4q_wa+b) for b in range(14)];C[O_A16]+=14;y=[0]*25;C[O_BR]+=1
  if w_off&1:y[0]=a2p[0]^M256;cy=a2p[0]
  else:y[0]=a2p[0];cy=0
  for b in range(1,14):y[b],cy=hac(a2p[b],cy,(w_off>>b)&1)
  C[O_A32]+=1;rx0=(r_claw+k30_list[0])&M32;S=[0]*14;C[O_BR]+=1
  if rx0&1:S[0]=y[0]^M256;cy=y[0]
  else:S[0]=y[0];cy=0
  for b in range(1,14):S[b],cy=hac(y[b],cy,(rx0>>b)&1)
  d14=cy
  for i in range(7):C[O_B256]+=2;y[18+i]=S[i]^y[i+3]^y[i+7]
  C[O_B256]+=6;s15=y[18]^y[22]^y[1];s16=y[19]^y[23]^y[2];s17=y[20]^y[24]^y[3];C[O_B256]+=4;p25=S[7]^y[10];p26=S[8]^y[11];p27=S[9]^y[12];p28=S[10]^y[13];C[O_B256]+=29
  yt=[
   y[18]^y[21]^y[4]^p25,
   y[19]^y[22]^y[5]^p26,
   y[20]^y[23]^y[6]^p27,
   y[21]^y[24]^y[7]^p28,
   y[22]^p25^S[11]^y[18]^y[8],
   y[23]^p26^S[12]^y[19]^y[9],
   y[24]^p27^S[13]^y[20]^y[10],
   p25^p28^y[0]^y[11],
  ];s14_base=y[21]^y[0]^d14;om0=[0,0,0];om1=[0,0,0]
  for si in range(nsib):
   C[O_A32]+=1;rx=(r_claw+k30_list[si])&M32;r14,r15,r16,r17=(rx>>14)&1,(rx>>15)&1,(rx>>16)&1,(rx>>17)&1
   for b14 in (0,1):
    C[O_BR]+=1
    if b14==r14:
     C[O_BR]+=1
     if b14==0:b15=(s15^M256) if r15 else s15;c16=(s15^M256) if r15 else 0
     else:b15=s15 if r15 else (s15^M256);c16=M256 if r15 else (s15^M256)
     b16,c17=sbd(s16,r16,c16);b17,c18=sbd(s17,r17,c17);C[O_B256]+=1;ok=(b17^s14_base)^M256
    else:
     b15,c16=sbd(s15,r15,d14);b16,c17=sbd(s16,r16,c16);b17,c18=sbd(s17,r17,c17);C[O_B256]+=1;ok=b17^s14_base
    cy_c=c18;rb=(rx>>18)&1;C[O_BR]+=1;C[O_B256]+=3
    if rb:
     cy_next=y[18]|cy_c;eq=yt[0]^cy_c
     if b14==1:eq^=M256
    else:
     cy_next=y[18]&cy_c;eq=yt[0]^cy_c
     if b14==0:eq^=M256
    ok&=eq;cy_c=cy_next;bs3=(b15,b16,b17)
    for j in (1,2,3):
     rb=(rx>>(18+j))&1;C[O_BR]+=1;C[O_B256]+=4
     if rb:cy_next=y[18+j]|cy_c;eq=yt[j]^bs3[j-1]^cy_c
     else:cy_next=y[18+j]&cy_c;eq=(yt[j]^bs3[j-1]^cy_c)^M256
     ok&=eq;cy_c=cy_next
    for j in (4,5,6):
     rb=(rx>>(18+j))&1;C[O_BR]+=1;C[O_B256]+=3
     if rb:cy_next=y[18+j]|cy_c;eq=yt[j]^cy_c
     else:cy_next=y[18+j]&cy_c;eq=(yt[j]^cy_c)^M256
     ok&=eq;cy_c=cy_next
    rb=(rx>>25)&1;C[O_BR]+=1;C[O_B256]+=3;eq=yt[7]^b17^cy_c
    if (rb^b14)==0:eq^=M256
    ok&=eq
    if b14==0:om0[si]=ok
    else:om1[si]=ok
  return om0,om1
 def syl(y14_lo,rx,b14):
  C[O_A16]+=1;C[O_B1]+=49;s14_=y14_lo+(rx&0x3FFF);d14=(s14_>>14)&1;s14_&=0x3FFF;y=y14_lo
  for i in range(7):y|=(((s14_>>i)^(y14_lo>>(i+3))^(y14_lo>>(i+7)))&1)<<(i+18)
  s15=((y>>18)^(y>>22)^(y>>1))&1;s16=((y>>19)^(y>>23)^(y>>2))&1;s17=((y>>20)^(y>>24)^(y>>3))&1;r14,r15,r16,r17=(rx>>14)&1,(rx>>15)&1,(rx>>16)&1,(rx>>17)&1
  c15=(b14&r14)|((b14|r14)&d14);b15=s15^r15^c15;c16=(b15&r15)|((b15|r15)&c15);b16=s16^r16^c16;c17=(b16&r16)|((b16|r16)&c16);b17=s17^r17^c17;y|=(b14<<14)|(b15<<15)|(b16<<16)|(b17<<17)
  for i in range(7,14):y|=(((s14_>>i)^(y>>(i+3))^(y>>(i+7)))&1)<<(i+18)
  return y
 C[O_A128]+=N_EV;C[O_U128]+=N_EV;C[O_BR]+=N_EV;aborted=False
 for ci in range(w_cv):
  C[O_BR]+=1;C[O_A32]+=1;C[O_U32]+=1;b0=[ci&M32,win_id&M32,(win_id>>32)&M32,0x39DC3003,(win_id>>64)&M32,rho[0]&M32,rho[1]&M32,rho[2]&M32,rho[3]&M32,rho[4]&M32,rho[5]&M32,rho[6]&M32,rho[7]&M32,0,0,0];cv=comp39(IV,b0);C[O_C39]+=1
  d,i_,o,p,e,j_,k,q=cv;f_=(S0(d)+MAJ(d,i_,o))&M32;eb=(p-f_)&M32;n_=(-f_-q-S1(e)-CH(e,j_,k)-K39[0])&M32;b_=(k+K39[1])&M32;cw=(G16-W2_-TC-n_+b_)&M32;ca1=(b_-cw)&M32;a_off=(TC-ca1)&M32;C[O_B32]+=11;C[O_A32]+=13;done_cv=False
  for blk in range(8):
   if done_cv or aborted:break
   C[O_BR]+=1;C[O_A16]+=1;C[O_U16]+=1;hm=s1_blk(cv,blk,cw,eb,a_off)
   for limb in range(8):
    if done_cv or aborted:break
    w32=(hm>>(32*limb))&M32;C[O_E32]+=1;C[O_BR]+=1
    while w32!=0:
     bpos=(w32&-w32).bit_length()-1;w32&=w32-1;C[O_Z32]+=1;C[O_A32]+=1;C[O_B32]+=1;lane=(limb<<5)|bpos
     if cev(EV_BAND):aborted=True;break
     A=0x7FFC0E07|((lane&63)<<3)|(((lane>>6)&3)<<13)|(blk<<15);a0=(a_off-A)&M32;e0=(a0+eb)&M32;f_val=(cw+S0(a0)+MAJ(a0,d,i_)+S1(e0)+CH(e0,e,j_)-a0)&M32
     x_val=(f_val+FC)&M32;C[O_B32]+=11;C[O_A32]+=11;d26_arr=[(((x_val-C26[c_])&M32)>>5)&0x1FFFFF for c_ in range(3)];hit_arr=[0,0,0];bm0=ld2(d26_arr[0]>>8);hit_arr[0]=bsel(bm0,d26_arr[0]&255);bm1=ld2(d26_arr[1]>>8);C[O_U16]+=1;C[O_BR]+=1
     if (d26_arr[1]&15)>=2:hit_arr[1],hit_arr[2]=bsel_p2(bm1,d26_arr[1]&255)
     else:
      if cev(EV_SLOW1):aborted=True;break
      hit_arr[1]=bsel(bm1,d26_arr[1]&255);C[O_U16]+=1;C[O_BR]+=1
      if (d26_arr[1]&255)>=2:hit_arr[2]=bsel(bm1,d26_arr[2]&255)
      else:
       if cev(EV_SLOW2):aborted=True;break
       bm2=ld2(d26_arr[2]>>8);hit_arr[2]=bsel(bm2,d26_arr[2]&255)
     for c_ in range(3):
      if done_cv or aborted:break
      C[O_BR]+=1
      if not hit_arr[c_]:continue
      if cev(EV_BM1H):aborted=True;break
      d26=d26_arr[c_];hi=d26>>10;q_=(hi*195)>>12
      if hi-21*q_>=21:q_+=1
      r_=hi-21*q_;buck=(r_<<10)|(d26&1023);t31=(q_>>5)+(q_&31)
      if t31>=31:t31-=31
      tag5=t31+1;C[O_A16]+=11;C[O_A32]+=1;C[O_U16]+=2;C[O_S16]+=3;uword=ld2(UT_B+buck);tbc=ld2(T5_B+tag5);C[O_B256]+=6
      diff=(uword^tbc)&tag5_mask;diff|=diff>>1;diff|=diff>>2;diff|=diff>>4;hm_swar=(diff^M256)&bit6_mask;hit32=wh23(hm_swar);g26=d26<<5;C[O_E32]+=1;C[O_BR]+=1
      while hit32!=0:
       slot=(hit32&-hit32).bit_length()-1;hit32&=hit32-1;C[O_Z32]+=1;C[O_A32]+=1;C[O_B32]+=1
       if cev(EV_UTAB):aborted=True;break
       seed6=mux23_6b(uword,slot);u=rec_u6_bp(g26,seed6);C[O_B1]+=REC_U6_GATES;gu=(s0(u)-u)&M32;C[O_B32]+=2;C[O_A32]+=1;C[O_E32]+=1;C[O_BR]+=1
       if (gu&0x03FFFFFF)!=g26:
        C[O_E32]+=1;C[O_BR]+=1
        continue
       fib_cand=(x_val-gu)&M32;hi6=fib_cand>>26;C[O_A32]+=1;C[O_E32]+=2;C[O_B1]+=1;C[O_BR]+=1
       if (hi6&0xF)!=0 or (((hi6>>4)^(hi6>>5))&1)!=0:
        C[O_E32]+=1;C[O_BR]+=1
        continue
       if cev(EV_CLAW0+c_):aborted=True;break
       a1=(f_val+a0+u+ca1)&M32;t1_0=(a0-S0(d)-MAJ(d,i_,o))&M32;e0_r=(p+t1_0)&M32;t1_1=(a1-S0(a0)-MAJ(a0,d,i_))&M32;e1_r=(o+t1_1)&M32
       w_off=(-S0(a1)-MAJ(a1,a0,d)-j_-S1(e1_r)-CH(e1_r,e0_r,e)-K39[2])&M32;r_claw=(W17PUB-u-w_off)&M32;C[O_B32]+=23;C[O_A32]+=18
       for fam,nsib,k4q_wa,a2val_wa in tbl.sched[c_]:
        if done_cv or aborted:break
        C[O_A16]+=1;C[O_U16]+=1;C[O_BR]+=1;om0,om1=s2_blk(k4q_wa,w_off,r_claw,K30_TAB[fam],nsib)
        for si in range(nsib):
         if done_cv or aborted:break
         k30=K30_TAB[fam][si];rx=(r_claw+k30)&M32;C[O_A32]+=1
         for b14 in (0,1):
          if done_cv or aborted:break
          mask=om0[si] if b14==0 else om1[si];C[O_B32]+=7;C[O_E32]+=1;C[O_BR]+=1
          if mask==0:continue
          for lm in range(8):
           if done_cv or aborted:break
           mw=(mask>>(32*lm))&M32;C[O_E32]+=1;C[O_BR]+=1
           while mw!=0:
            bp=(mw&-mw).bit_length()-1;mw&=mw-1;C[O_Z32]+=1;C[O_A32]+=1;C[O_B32]+=1;lane2=(lm<<5)|bp
            if cev(EV_S2C):aborted=True;break
            a2_14=la2(a2val_wa,lane2);C[O_A16]+=1;y14=(a2_14+w_off)&0x3FFF;y_=syl(y14,rx,b14);kap_cand=((s0(y_)-y_)-r_claw)&M32;C[O_B32]+=2;C[O_A32]+=3;C[O_E32]+=1;C[O_BR]+=1
            if (kap_cand&0x3FFFFFFF)!=k30:
             C[O_E32]+=1;C[O_BR]+=1
             continue
            if cev(EV_KAP):aborted=True;break
            ki=kap_cand>>30;a2=(y_-w_off)&M32;K_=(-kap_cand-s1(T_W[3]))&M32;w10=(K_-a2)&M32;C[O_A32]+=6;C[O_B32]+=4;C[O_E32]+=1;C[O_BR]+=1
            if not inF10(w10):
             C[O_E32]+=1;C[O_BR]+=1
             continue
            a3w=ld2(A3T_B+(fam*3+si)*4+ki)
            for ai in range(8):
             C[O_BR]+=1;a3=(a3w>>(32*ai))&M32;e11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;e10=(a2+t16)&M32;C[O_A32]+=4;C[O_B32]+=11;C[O_E32]+=2;C[O_BR]+=2
             if ((e10^e11)&(1<<30))!=0:continue
             if ((MAJ(T_A[0],a3,a2)-CH(T_E[0],e11,e10))&M32)!=fib_cand:continue
             if cev(EV_F10):aborted=True;break
             e9=(a1+(T_A[1]-S0(T_A[0])-MAJ(T_A[0],a3,a2)))&M32;e8=(a0+(T_A[0]-S0(a3)-MAJ(a3,a2,a1)))&M32;w8=((T_E[0]-T_A[0])-e8-S1(e11)-CH(e11,e10,e9)-K39[8])&M32;C[O_A32]+=13;C[O_B32]+=19;C[O_E32]+=1;C[O_BR]+=1
             if not inF8(w8):continue
             if cev(EV_GOOD):aborted=True;break
             C[O_A32]+=420;C[O_B32]+=580;C[O_E32]+=32;C[O_B1]+=7;C[O_BR]+=25;C[O_C39]+=2;ok_v,m0_v=verify_good_pair_full(cv,a0,a1,a2,a3)
             if not ok_v:m.verif_fail+=1
             else:
              m1_v=[(m0_v[i]+KD[i])&M32 for i in range(16)]
              if comp39(cv,m0_v)==comp39(cv,m1_v):s13_write_collision_sram(tbl.mem,b0,m0_v,m1_v);m.coll_found=1;aborted=True;break
              m.good_pairs.append((m0_v[8],m0_v[9],m0_v[10],m0_v[11]))
             done_cv=True
             break
            if done_cv or aborted:break
            C[O_E32]+=1;C[O_BR]+=1
       if done_cv or aborted:break
       C[O_E32]+=1;C[O_BR]+=1
     if done_cv or aborted:break
     C[O_E32]+=1;C[O_BR]+=1
  if aborted:break
  C[O_BR]+=1
  if not m.oob_ok:
   m.cap_aborts+=1
   break
 C[O_A128]+=N_EV
 return m
CARRIER_SPECS=(
 ("C0_40_0301_40", 0x40000000,0x03010000,0x40000000,1 << 30,0),
 ("C1_40_0301_c0", 0x40000000,0x03010000,0xC0000000,0,0),
 ("C2_c0_0301_40", 0xC0000000,0x03010000,0x40000000,1 << 30,0),
 ("C3_40_0701_40", 0x40000000,0x07010000,0x40000000,1 << 30,0),
 ("C4_c0_0301_c0", 0xC0000000,0x03010000,0xC0000000,0,0),
 ("C5_c0_0701_40", 0xC0000000,0x07010000,0x40000000,1 << 30,0),
 ("C6_40_0701_c0", 0x40000000,0x07010000,0xC0000000,0,0),
)
PN0,PN1=0x9776869E,0x771ADF7E;M8_MASK,M9_MASK=0xCC19E60C,0xF9983C0F
def smc_7car_replay(seed_str,n_part=48,m_tr=256,modes=(0,1,2),b8_basis=None,w1011_pairs=None):
 mx=[(M_PUB[i]-KD[i])&M32 for i in range(16)];ba=[0]*24;be=[0]*24;ca=[0]*24;ce=[0]*24
 for j in range(4):ba[j]=ca[j]=CV_PUB[3-j];be[j]=ce[j]=CV_PUB[7-j]
 for r in range(16):
  t1=(be[r]+S1(be[r+3])+CH(be[r+3],be[r+2],be[r+1])+K39[r]+mx[r])&M32;t2=(S0(ba[r+3])+MAJ(ba[r+3],ba[r+2],ba[r+1]))&M32;be[r+4]=(ba[r]+t1)&M32;ba[r+4]=(t1+t2)&M32
  t1=(ce[r]+S1(ce[r+3])+CH(ce[r+3],ce[r+2],ce[r+1])+K39[r]+M_PUB[r])&M32;t2=(S0(ca[r+3])+MAJ(ca[r+3],ca[r+2],ca[r+1]))&M32;ce[r+4]=(ca[r]+t1)&M32;ca[r+4]=(t1+t2)&M32
 p8=[];s_=0
 while True:
  if inF8(s_):p8.append(s_)
  s_=(s_-M8_MASK)&M8_MASK
  if s_==0:break
 p9=[];s_=0
 while True:
  if inF9(s_):p9.append(s_)
  s_=(s_-M9_MASK)&M9_MASK
  if s_==0:break
 def wd_fn(st,u):w,W=st[4],st[5];return(s1(W[u-2])-s1(w[u-2])+W[u-7]-w[u-7]+KD[u-16]+s0(W[u-15])-s0(w[u-15]))&M32
 def r0_fn(st,i,a,e,A,E,dd):
  sa,se,sA,sE=st[0],st[1],st[2],st[3];x=(sa[i-4]+se[i-4]+S1(e)+CH(e,se[i-2],se[i-3]))&M32;p=(-sa[i-4]+S0(a)+MAJ(a,sa[i-2],sa[i-3]))&M32
  y=(sA[i-4]+sE[i-4]+S1(E)+CH(E,sE[i-2],sE[i-3]))&M32;r=(-sA[i-4]+S0(A)+MAJ(A,sA[i-2],sA[i-3]))&M32;return p,x,(y-x+dd)&M32,r
 def c2_fn(st,t):i=t+4;dd=wd_fn(st,t);sa,se,sA,sE=st[0],st[1],st[2],st[3];a_,b_,c_,e_=r0_fn(st,i,sa[i-1],se[i-1],sA[i-1],sE[i-1],dd);return a_,(b_+K39[t])&M32,c_,(c_+e_-a_)&M32,dd,e_
 def s2_fn(st,t,x):a_,b_,c_,_,d_,e_=c2_fn(st,t);i=t+4;st[1][i]=x;st[4][t]=(x-b_)&M32;st[0][i]=(x+a_)&M32;st[3][i]=(x+c_)&M32;st[5][t]=(st[4][t]+d_)&M32;st[2][i]=(st[3][i]+e_)&M32
 def dk_fn(cm,cv,cd,D):
  e=1
  for b in range(32):
   h=0;f=(D>>b)&1;db=(cd>>b)&1;mb=(cm>>b)&1;vb=(cv>>b)&1
   for a in(0,1):
    if((e>>a)&1)and(f^a)==db:
     for g in(0,1):
      if(not mb)or g==vb:h|=1<<((g&f)|(g&a)|(f&a))
   e=h
   if not e:return False
  return True
 def verify_coll(st,w8,w9,w10,w11):
  x=list(st[4]);x[8],x[9],x[10],x[11]=w8,w9,w10,w11
  for t in range(23,15,-1):x[t-16]=(x[t]-s1(x[t-2])-x[t-7]-s0(x[t-15]))&M32
  A=[0]*20;E=[0]*20
  for j in range(16,20):A[j]=st[0][j];E[j]=st[1][j]
  for r in range(15,-1,-1):t_=(A[r+4]-S0(A[r+3])-MAJ(A[r+3],A[r+2],A[r+1]))&M32;A[r]=(E[r+4]-t_)&M32;E[r]=(t_-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K39[r]-x[r])&M32
  cv=[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]];m0=x[:16];m1=[(m0[i]+KD[i])&M32 for i in range(16)];return comp39(cv,m0)==comp39(cv,m1)
 base=([0]*28,[0]*28,[0]*28,[0]*28,[0]*24,[0]*24)
 for j in range(15,20):base[0][j],base[1][j],base[2][j],base[3][j]=ba[j],be[j],ca[j],ce[j]
 for j in range(16):base[4][j]=mx[j];base[5][j]=(mx[j]+KD[j])&M32
 s2_fn(base,16,PN0);s2_fn(base,17,PN1);samples=(512,1536,1536,64,256,4)
 out={f"mode{m}":{"hits":0,"vf":0,"alive_cars":0,"p":0.0}for m in modes}
 lp8=len(p8);lp9=len(p9);m8c=~M8_MASK&M32;m9c=~M9_MASK&M32;K_=K39;M_=M32;s0_,s1_,S0_,S1_=s0,s1,S0,S1
 for si,(_,cg,cn,co,e23m,e23v)in enumerate(CARRIER_SPECS):
  rng=random.Random(f"{seed_str}|c{si}");o18=cg&0x7FFFFFFF;p18=((0xC0000000^cg)>>1)&cg&0x7FFFFFFF;o20=cn&0x7FFFFFFF;p20=((0xFCFF0000^cn)>>1)&cn&0x7FFFFFFF;o22=co&0x7FFFFFFF;p22=((0xC0000000^co)>>1)&co&0x7FFFFFFF
  cc={18:(o18,p18,cg),19:(0,0,0),20:(0,0,0),21:(0,0,0),22:(0,0,0),23:(0,0,0)};ec={18:(0x80839D01,0x00020000,0),19:(0x00080020,0x00080000,0x00080020),20:(o20,p20,cn),21:(0,0,0),22:(o22,p22,co),23:(e23m,e23v,0)}
  fbits={18:10,19:2,20:o20.bit_count(),21:0,22:o22.bit_count(),23:e23m.bit_count()};chk_a17=cg==0x40000000;cur=[tuple([list(arr)for arr in base])for _ in range(n_part)];log2_w=0.0;dead=False
  for t in range(18,24):
   ns=samples[t-18];nx=t<23;ecm,ecv,ecd=ec[t];ccm,ccv,ccd=cc[t];m_free=(~ecm)&M_;pool=[]
   for pi in range(n_part):
    st=cur[pi];g_,rx_,d_,z_,B_,_=c2_fn(st,t)
    if B_:continue
    if t<22 and((st[5][t-5]-st[4][t-5]+KD[t-14]+s0_(st[5][t-13])-s0_(st[4][t-13]))&M_)!=0:continue
    i_=t+4;sa,se,sA,sE=st[0],st[1],st[2],st[3]
    if nx:dd1=wd_fn(st,t+1);cd_=(sA[i_-3]+sE[i_-3]-sa[i_-3]-se[i_-3]+dd1)&M_;cn_=(sa[i_-3]-sA[i_-3])&M_
    for _ in range(ns):
     u=(rng.getrandbits(32)&m_free)|ecv;v=(u+d_)&M_
     if(u^v)!=ecd:continue
     p_=(u+g_)&M_
     if(p_&ccm)!=ccv:continue
     q_=(p_+z_)&M_
     if(p_^q_)!=ccd:continue
     if nx:
      du=(cd_+S1_(v)+CH(v,sE[i_-1],sE[i_-2])-(S1_(u)+CH(u,se[i_-1],se[i_-2])))&M_
      if((du+S0_(q_)+MAJ(q_,sA[i_-1],sA[i_-2])-(S0_(p_)+MAJ(p_,sa[i_-1],sa[i_-2]))+cn_)&M_)!=0:continue
     if t==18:
      a17,e17=sa[21],se[21]
      if(((a17^p_)>>16)&1)or(((a17^p_)>>24)&1)or(((a17^p_)>>26)&1):continue
      if chk_a17 and(((a17^p_)>>30)&1):continue
      if(((e17^u)>>5)&1)or(((e17^u)>>19)&1)or(((p_>>10)^(a17>>21))&1):continue
      if(((p_>>7)^(p_>>19))&1)!=1 or(((p_>>9)^(p_>>18))&1)!=1:continue
     if nx:
      if dd1:continue
      p1,_,c1,r1=r0_fn(st,t+5,p_,u,q_,v,dd1)
      if not dk_fn(cc[t+1][0],cc[t+1][1],cc[t+1][2],(c1+r1-p1)&M_):continue
      if not dk_fn(ec[t+1][0],ec[t+1][1],ec[t+1][2],c1):continue
     pool.append((pi,u))
   if not pool:dead=True;break
   log2_w+=math.log2(len(pool)/(n_part*ns))-fbits[t];nxt=[]
   for _ in range(n_part):pi,u=pool[rng.randrange(len(pool))];cp=tuple([list(arr)for arr in cur[pi]]);s2_fn(cp,t,u);nxt.append(cp)
   cur=nxt
  if dead:continue
  for mode in modes:
   mrng=random.Random(f"{seed_str}|c{si}|m{mode}");rec=out[f"mode{mode}"];rec["alive_cars"]+=1;hits=0;nwp=len(w1011_pairs)if w1011_pairs else 0
   for pi in range(n_part):
    st=cur[pi];st4=st[4];st5=st[5];sa0,sb0,sc0,sd0=st[0][27],st[0][26],st[0][25],st[0][24];se0,sf0,sg0,sh0=st[1][27],st[1][26],st[1][25],st[1][24]
    sa1,sb1,sc1,sd1=st[2][27],st[2][26],st[2][25],st[2][24];se1,sf1,sg1,sh1=st[3][27],st[3][26],st[3][25],st[3][24]
    for _ in range(m_tr):
     w8=p8[mrng.randrange(lp8)]|(mrng.getrandbits(32)&m8c)
     if mode in(1,2):
      idx=mrng.getrandbits(11);A=0x7FFC0E07|((idx&63)<<3)|((idx>>6)<<13);B,fB=b8_basis;m19=mrng.getrandbits(19)
      for bi in range(19):
       if(m19>>bi)&1:B^=fB[bi]
      w9=(A-B)&M_
     else:w9=p9[mrng.randrange(lp9)]|(mrng.getrandbits(32)&m9c)
     if mode==1 and nwp:w10,w11=w1011_pairs[mrng.randrange(nwp)]
     else:w10,w11=mx[10],mx[11]
     jw=st4+[0]*15;lw=st5+[0]*15;jw[8],jw[9],jw[10],jw[11]=w8,w9,w10,w11;lw[8],lw[9],lw[10],lw[11]=(w8+D8)&M_,(w9+D9)&M_,(w10+D10)&M_,(w11+D11)&M_
     a0,b0,c0,d0,e0,f0,g0,h0=sa0,sb0,sc0,sd0,se0,sf0,sg0,sh0;a1,b1,c1,d1,e1,f1,g1,h1=sa1,sb1,sc1,sd1,se1,sf1,sg1,sh1
     for t in range(24,39):
      w0=(s1_(jw[t-2])+jw[t-7]+s0_(jw[t-15])+jw[t-16])&M_;w1=(s1_(lw[t-2])+lw[t-7]+s0_(lw[t-15])+lw[t-16])&M_;jw[t]=w0;lw[t]=w1
      kt=K_[t];z0=(h0+S1_(e0)+((e0&f0)^((~e0)&g0&M_))+kt+w0)&M_;q0=(S0_(a0)+((a0&b0)^(a0&c0)^(b0&c0)))&M_;h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+z0)&M_,c0,b0,a0,(z0+q0)&M_
      z1=(h1+S1_(e1)+((e1&f1)^((~e1)&g1&M_))+kt+w1)&M_;q1=(S0_(a1)+((a1&b1)^(a1&c1)^(b1&c1)))&M_;h1,g1,f1,e1,d1,c1,b1,a1=g1,f1,e1,(d1+z1)&M_,c1,b1,a1,(z1+q1)&M_
     if((a0^a1)|(b0^b1)|(c0^c1)|(d0^d1)|(e0^e1)|(f0^f1)|(g0^g1)|(h0^h1))==0:
      hits+=1
      if not verify_coll(st,w8,w9,w10,w11):rec["vf"]+=1
   rec["hits"]+=hits;rec["p"]+=(hits/(n_part*m_tr))*(2.0**log2_w)
 for m in modes:rec=out[f"mode{m}"];rec["log2_tail"]=round(math.log2(rec["p"]),5)if rec["p"]>0 else -999.0
 return out
EV_LOOSE=(1<<22,1<<19,1<<16,1<<21,1<<22,1<<15,1<<15,1<<15,1<<20,1<<17,1<<12,1<<8)
H_CAP_P0A=1<<75
H_CAP_P4=102760448
AUX_CAP_P0A=1<<78
AUX_CAP_P0B=1<<50
AUX_CAP_P13=1<<36
AUX_CAP_P4=8000000000000
AUX_CAP_OUT=1024
SCHED_BASE=30376
SCR_BASE=30379
_T21_D=(19<<22,692683787,0x40040020,268828960,0x44C20000,708614920,0,1<<28,83951616,0,256,0x80829C01)
_T21_C=(1<<30,1<<30,M32,1<<30,0,0,M32,0,0,0,M32,0,0,0,M32,0,0,0,M32,0,0,0,M32,0)
_T21_E=(0x80839D01,131072,M32,0,524320,524288,M32,524320,50397184,50397184,M32,50397184,0,0,M32,0,1<<30,1<<30,M32,1<<30,1<<30,0,M32,0)
def _rd(mem,wa):return mem[wa if 0<=wa<MEM_WORDS else 0]
def _wr(mem,wa,val):
 if 0<=wa<MEM_WORDS:mem[wa]=val&M256
def _rd32(mem,base,i):return(_rd(mem,base+(i>>3))>>((i&7)<<5))&M32
def _wr32(mem,base,i,v):wa=base+(i>>3);sh=(i&7)<<5;_wr(mem,wa,(_rd(mem,wa)&~(M32<<sh))|((v&M32)<<sh))
def _rd64(mem,base,i):return(_rd(mem,base+(i>>2))>>((i&3)<<6))&0xFFFFFFFFFFFFFFFF
def _wr64(mem,base,i,v):wa=base+(i>>2);sh=(i&3)<<6;_wr(mem,wa,(_rd(mem,wa)&~(0xFFFFFFFFFFFFFFFF<<sh))|((v&0xFFFFFFFFFFFFFFFF)<<sh))
def _rd128(mem,base,i):return(_rd(mem,base+(i>>1))>>((i&1)<<7))&0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF
def _wr128(mem,base,i,v):wa=base+(i>>1);sh=(i&1)<<7;_wr(mem,wa,(_rd(mem,wa)&~(0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF<<sh))|((v&0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF)<<sh))
def _rd16(mem,base,i):return(_rd(mem,base+(i>>4))>>((i&15)<<4))&0xFFFF
def _wr16(mem,base,i,v):wa=base+(i>>4);sh=(i&15)<<4;_wr(mem,wa,(_rd(mem,wa)&~(0xFFFF<<sh))|((v&0xFFFF)<<sh))
def _parity32(x):t=x&M32;t^=t>>16;t^=t>>8;t^=t>>4;t^=t>>2;t^=t>>1;return t&1
def _comp39_sram(mem,cv_wa,m_wa,w_wa,out_wa):
 for i in range(16):_wr32(mem,w_wa,i,_rd32(mem,m_wa,i))
 for i in range(16,39):_wr32(mem,w_wa,i,(_rd32(mem,w_wa,i-16)+s0(_rd32(mem,w_wa,i-15))+_rd32(mem,w_wa,i-7)+s1(_rd32(mem,w_wa,i-2)))&M32)
 a=_rd32(mem,cv_wa,0);b=_rd32(mem,cv_wa,1);c=_rd32(mem,cv_wa,2);d=_rd32(mem,cv_wa,3);e=_rd32(mem,cv_wa,4);f=_rd32(mem,cv_wa,5);g=_rd32(mem,cv_wa,6);h=_rd32(mem,cv_wa,7)
 for r in range(39):t1=(h+S1(e)+CH(e,f,g)+K39[r]+_rd32(mem,w_wa,r))&M32;t2=(S0(a)+MAJ(a,b,c))&M32;h=g;g=f;f=e;e=(d+t1)&M32;d=c;c=b;b=a;a=(t1+t2)&M32
 _wr(mem,out_wa,((a+_rd32(mem,cv_wa,0))&M32)|(((b+_rd32(mem,cv_wa,1))&M32)<<32)|(((c+_rd32(mem,cv_wa,2))&M32)<<64)|(((d+_rd32(mem,cv_wa,3))&M32)<<96)|(((e+_rd32(mem,cv_wa,4))&M32)<<128)|(((f+_rd32(mem,cv_wa,5))&M32)<<160)|(((g+_rd32(mem,cv_wa,6))&M32)<<192)|(((h+_rd32(mem,cv_wa,7))&M32)<<224))
def _bwd_sram(mem,ba_b,be_b,w_b,A_b,E_b,e_off,k_off):
 for i in range(4):_wr32(mem,A_b,e_off+i,_rd32(mem,ba_b,i));_wr32(mem,E_b,e_off+i,_rd32(mem,be_b,i))
 r=e_off+3
 while r>=4:
  q=_rd32(mem,A_b,r-1);x=(_rd32(mem,E_b,r)-_rd32(mem,A_b,r)+S0(q)+MAJ(q,_rd32(mem,A_b,r-2),_rd32(mem,A_b,r-3)))&M32;_wr32(mem,A_b,r-4,x);y=_rd32(mem,E_b,r-1)
  _wr32(mem,E_b,r-4,(_rd32(mem,E_b,r)-x-S1(y)-CH(y,_rd32(mem,E_b,r-2),_rd32(mem,E_b,r-3))-K39[r-4+k_off]-_rd32(mem,w_b,r-4))&M32);r-=1
def _fwd1_sram(mem,A_b,E_b,w_b,r,k_off):
 q=_rd32(mem,E_b,r+3);p=_rd32(mem,A_b,r+3);t1=(_rd32(mem,E_b,r)+S1(q)+CH(q,_rd32(mem,E_b,r+2),_rd32(mem,E_b,r+1))+K39[r+k_off]+_rd32(mem,w_b,r+k_off))&M32
 _wr32(mem,E_b,r+4,(_rd32(mem,A_b,r)+t1)&M32);_wr32(mem,A_b,r+4,(t1+S0(p)+MAJ(p,_rd32(mem,A_b,r+2),_rd32(mem,A_b,r+1)))&M32)
def _fixe_sram(mem,A_b,E_b,w_b,r,k_off,v):
 q=_rd32(mem,E_b,r+3);t=(_rd32(mem,A_b,r)+_rd32(mem,E_b,r)+S1(q)+CH(q,_rd32(mem,E_b,r+2),_rd32(mem,E_b,r+1))+K39[r+k_off])&M32;_wr32(mem,w_b,r+k_off,(v-t)&M32)
def stage0a_sfs_search_sram(mem,oracle,j_lim=1<<40,k_lim=1<<65,h_cap=H_CAP_P0A,aux_cap=AUX_CAP_P0A):
 h_cnt=0;aux=0;f=0;ok1a=0
 while f<j_lim:
  if aux+4096>aux_cap:return 0,h_cnt,aux
  x=oracle.getrandbits(256);y=oracle.getrandbits(256)
  for i in range(4):
   sh=i<<5;u=(x>>sh)&M32;v=(x>>(sh+128))&M32;w=(y>>sh)&M32;_wr32(mem,0,i,u);_wr32(mem,4,i,u^_T21_D[i]);_wr32(mem,2,i,v);_wr32(mem,6,i,v^_T21_D[4+i]);_wr32(mem,8,12+i,w);_wr32(mem,11,12+i,(w+KD[12+i])&M32)
  for j in range(2):
   v_p=PN0 if j==0 else PN1;_fixe_sram(mem,0,2,8,j,16,v_p);_wr32(mem,11,16+j,(_rd32(mem,8,16+j)+(D9 if j==0 else D10))&M32);_fwd1_sram(mem,0,2,8,j,16);_fwd1_sram(mem,4,6,11,j,16)
  aux+=4096
  if(_rd32(mem,0,4)^_rd32(mem,4,4))==_T21_D[8]and(_rd32(mem,0,5)^_rd32(mem,4,5))==_T21_D[9]and(_rd32(mem,2,4)^_rd32(mem,6,4))==_T21_D[10]and(_rd32(mem,2,5)^_rd32(mem,6,5))==_T21_D[11]:ok1a=1;break
  f+=1
 if not ok1a:return 0,h_cnt,aux
 for i in range(4):
  while True:
   if aux+128>aux_cap:return 0,h_cnt,aux
   w=oracle.getrandbits(32);aux+=128
   if(inF8(w)if i==0 else inF9(w)if i==1 else inF10(w)if i==2 else inF11(w)):_wr32(mem,8,8+i,w);break
 f=0
 while f<k_lim:
  if aux+16384>aux_cap or h_cnt+2>h_cap:return 0,h_cnt,aux
  x=oracle.getrandbits(256);ok=1
  for j in range(6):
   k=2+j;o=j<<2;q=k+4;v=((x>>(j<<5))&(~_T21_E[o]&M32))|_T21_E[o+1];_fixe_sram(mem,0,2,8,k,16,v&M32);_wr32(mem,11,18+j,_rd32(mem,8,18+j));_fwd1_sram(mem,0,2,8,k,16);_fwd1_sram(mem,4,6,11,k,16)
   ax=_rd32(mem,0,q);ay=_rd32(mem,4,q);ex=_rd32(mem,2,q);ey=_rd32(mem,6,q)
   if(ax&_T21_C[o])!=_T21_C[o+1]or((ax^ay)&_T21_C[o+2])!=_T21_C[o+3]or(ex&_T21_E[o])!=_T21_E[o+1]or((ex^ey)&_T21_E[o+2])!=_T21_E[o+3]:ok=0
  aux+=8192
  if ok:
   t=23
   while t>=16:_wr32(mem,8,t-16,(_rd32(mem,8,t)-s1(_rd32(mem,8,t-2))-_rd32(mem,8,t-7)-s0(_rd32(mem,8,t-15)))&M32);t-=1
   _bwd_sram(mem,0,2,8,14,17,16,0)
   for i in range(4):_wr32(mem,30379,i,_rd32(mem,14,3-i));_wr32(mem,30379,4+i,_rd32(mem,17,3-i))
   for i in range(16):mj=_rd32(mem,8,i);_wr32(mem,30380,i,mj);_wr32(mem,30382,i,(mj+KD[i])&M32)
   _comp39_sram(mem,30379,30380,30384,30389);_comp39_sram(mem,30379,30382,30384,30390);h_cnt+=2;aux+=8192
   if _rd(mem,30389)==_rd(mem,30390):return 1,h_cnt,aux
  f+=1
 return 0,h_cnt,aux
def stage0b_id351_derive_sram(mem,oracle,nt=2,ne=9216,aux_cap=AUX_CAP_P0B):
 aux=256;best_w=0;best_eb=0;best_r2=0;d=0
 while d<nt:
  if aux+16384>aux_cap:return best_eb,best_r2,best_w,aux
  r0=0 if d==0 else oracle.getrandbits(128)
  for j in range(4):v=_rd32(mem,8,12+j)if d==0 else((r0>>(j<<5))&M32);_wr32(mem,9,j,v);_wr32(mem,10,j,(v+KD[12+j])&M32)
  _bwd_sram(mem,0,2,9,11,13,4,12);_bwd_sram(mem,4,6,10,15,17,4,12);l=_rd32(mem,13,0);t=_rd32(mem,13,1);e2=_rd32(mem,13,2);e3=_rd32(mem,13,3);f0=_rd32(mem,17,0);J=_rd32(mem,17,1);f2=_rd32(mem,17,2);aux+=4096
  if((l>>30)&1)==0 and f0==(l^KD[8])and J==((t-S1(l)+S1(f0)+KD[9])&M32):
   n=(t^J)&M32;pc=0
   for k in range(32):pc+=(n>>k)&1
   if pc==8:
    tc=((f2-e2)-(S1(J)-S1(t))-KD[10])&M32;fo=0;u=0;eb=0
    while True:
     if((CH(J,f0,u)-CH(t,l,u))&M32)==tc:eb=u;fo=1;break
     u=(u-n)&n
     if u==0:break
    aux+=8192
    if fo:
     for j in range(3,-1,-1):_wr32(mem,11,j+4,_rd32(mem,11,j))
     for j in range(3,-1,-1):q=_rd32(mem,11,j+3);_wr32(mem,11,j,(_rd32(mem,13,j)-_rd32(mem,11,j+4)+S0(q)+MAJ(q,_rd32(mem,11,j+2),_rd32(mem,11,j+1)))&M32)
     a0=_rd32(mem,11,0);a1=_rd32(mem,11,1);a2=_rd32(mem,11,2);a3=_rd32(mem,11,3);c1=(a3-S0(a2)-MAJ(a2,a1,a0))&M32;wc=(e3-a3-c1-S1(e2)-CH(e2,t,l)-K39[11])&M32;K_=n^M32;st=(0x9E3779B9&K_)|(K_&(-K_));w_cnt=0;fv=0;i=0
     while i<ne:
      if aux+256>aux_cap:return best_eb,best_r2,best_w,aux
      x=((fv|eb)-c1)&M32
      if inF11((wc-x)&M32):w_cnt+=1
      fv=((fv|n)+st)&K_;aux+=256;i+=1
     if w_cnt>best_w:
      best_w=w_cnt;best_eb=eb;best_r2=n
      for j in range(4):_wr32(mem,30379,j,_rd32(mem,9,j));_wr32(mem,30379,4+j,_rd32(mem,11,j));_wr32(mem,30380,j,_rd32(mem,13,j))
      _wr32(mem,30380,4,eb);_wr32(mem,30380,5,n);_wr32(mem,30380,6,w_cnt)
  d+=1
 return best_eb,best_r2,best_w,aux
def _step_1cls_sram(s,i,v,x,K_,t16,a3,E11,fib):
 cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6);cy=v&1;bw=(v>>1)&1;b10=(v>>2)&1;g=s-1;cp0=cp1=cp2=cp3=cp4=cp5=0;k=0
 for j in range(6):
  if((cap_c[j]>>s)&1)and cap_a[j]<i<=cap_b[j]:
   b_=(v>>(3+k))&1;k+=1
   if j==0:cp0=b_
   elif j==1:cp1=b_
   elif j==2:cp2=b_
   elif j==3:cp3=b_
   elif j==4:cp4=b_
   else:cp5=b_
 kb=(K_>>i)&1;tb=(t16>>i)&1;ab=(a3>>i)&1;eb=(E11>>i)&1;Y=tb^x^cy;mj=(ab|x)if((T_A[0]>>i)&1)else(ab&x);ch=eb if((T_E[0]>>i)&1)else Y
 if not(1^mj^ch^bw^((fib>>i)&1)):return -1
 W=kb^x^b10
 for j in range(6):
  if((cap_c[j]>>s)&1)and cap_b[j]==i:
   c_=cp0 if j==0 else(cp1 if j==1 else(cp2 if j==2 else(cp3 if j==3 else(cp4 if j==4 else cp5))));want=(1^c_)if(j==0 or j==1)else(c_ if j==2 else((c_^g)if(j==3 or j==4)else(1^c_^g)))
   if W!=want:return -1
 if i==30 and(W!=(0 if s else 1)or(Y^eb)!=0):return -1
 if i==31 and s and W!=(1 if g else 0):return -1
 nv=((x&cy)|((x|cy)&tb))|((((1^mj)&ch)|((1^mj^ch)&bw))<<1)|(((x&b10)|((x|b10)&(1^kb)))<<2);k=0
 for j in range(6):
  if((cap_c[j]>>s)&1)and cap_a[j]<i+1<=cap_b[j]:c_=W if cap_a[j]==i else(cp0 if j==0 else(cp1 if j==1 else(cp2 if j==2 else(cp3 if j==3 else(cp4 if j==4 else cp5)))));nv|=c_<<(3+k);k+=1
 return nv
def _lv_cnt(s,i):
 cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6);c=0
 for j in range(6):
  if((cap_c[j]>>s)&1)and cap_a[j]<i<=cap_b[j]:c+=1
 return c
def stage123_build_tables_sram(mem,p1_lim=1<<24,p2_start=0,p2_lim=1<<24,p3_a3_lim=1152,aux_cap=AUX_CAP_P13,keep_a3tab=0):
 aux=0
 for w in range(30397):
  if aux+16>aux_cap:return 0,0,aux
  if keep_a3tab and A3T_B<=w<T5_B:aux+=16;continue
  mem[w]=0;aux+=16
 if _rd32(mem,30397,0)==0:
  for f in range(4):
   f3=(f<<1)+f
   for s in range(3):_wr32(mem,30397,f3+s,K30_TAB[f][s])
  aux+=512
 p2_found=0
 if not keep_a3tab:
  eb1_r2=EB1&R2;nf=0
  for b in range(32):
   if not((R2>>b)&1):_wr16(mem,18816,nf,b);nf+=1
   aux+=32
  i=p2_start;end_i=p2_start+p2_lim
  while i<end_i:
   if aux+1024>aux_cap:return 0,p2_found,aux
   e11=eb1_r2
   for j in range(24):
    if(i>>j)&1:e11|=1<<_rd16(mem,18816,j)
   a3=(e11-K4_C11)&M32
   if inF11((K4_W11C-a3)&M32):
    t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;kap=(t16-(C_C17-CH(T_E[1],T_E[0],e11)))&M32;k30=kap&0x3FFFFFFF;ki=kap>>30
    for f in range(4):
     f3=(f<<1)+f
     for s in range(3):
      if k30==_rd32(mem,30397,f3+s):
       sl=((f3+s)<<2)+ki;cnt=_rd16(mem,18818,sl)
       if cnt<8:_wr32(mem,A3T_B+sl,cnt,a3);_wr16(mem,18818,sl,cnt+1);p2_found+=1
   aux+=1024;i+=1
 k4q_wa=K4_B;a2v_wa=A2V_B;done_a3=0;s1_tw3=s1(T_W[3])
 for c_idx in range(3):
  fib=C26[c_idx];nsched_c=0
  for f in range(4):
   if done_a3>=p3_a3_lim:break
   if aux+262144>aux_cap:return 0,p2_found,aux
   ran_fam=0;f3=(f<<1)+f
   for w in range(16384):_wr(mem,w,0)
   aux+=262144
   for s_idx in range(3):
    ws_base=4096+(s_idx<<12)
    for ki in range(4):
     kap=_rd32(mem,30397,f3+s_idx)|(ki<<30);K_=(-kap-s1_tw3)&M32;a3w=_rd(mem,A3T_B+((f3+s_idx)<<2)+ki)
     for aj in range(8):
      if done_a3>=p3_a3_lim:break
      a3=(a3w>>(aj<<5))&M32;e11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;ran_fam=1
      for cls in range(3):
       if aux+16384>aux_cap:return 0,p2_found,aux
       for v in range(512):_wr64(mem,16384,v,1 if v<8 else 0)
       aux+=16384
       for bi in range(31,13,-1):
        lim=8<<_lv_cnt(cls,bi);cost_l=(lim<<9)+(lim<<7)
        if aux+cost_l>aux_cap:return 0,p2_found,aux
        for v in range(lim):
         sm=0
         for x in(0,1):
          nv=_step_1cls_sram(cls,bi,v,x,K_,t16,a3,e11,fib)
          if nv>=0:sm+=_rd64(mem,16384,nv)
         _wr64(mem,16512,v,sm)
        for v in range(lim):_wr64(mem,16384,v,_rd64(mem,16512,v))
        aux+=cost_l
       if aux+16384>aux_cap:return 0,p2_found,aux
       for v in range(8<<_lv_cnt(cls,14)):_wr64(mem,16640,v,_rd64(mem,16384,v))
       aux+=16384;nc=1;_wr32(mem,16768,0,0)
       for bi in range(14):
        nn=0;cost_n=(nc<<9)+(nc<<7)
        if aux+cost_n>aux_cap:return 0,p2_found,aux
        for k_ in range(nc):
         pk=_rd32(mem,16768,k_);cv_=pk&0xFFFF;ca_=pk>>16
         for x in(0,1):
          nv=_step_1cls_sram(cls,bi,cv_,x,K_,t16,a3,e11,fib)
          if nv>=0 and nn<4096:_wr32(mem,17280,nn,((ca_|(x<<bi))<<16)|nv);nn+=1
        for k_ in range(nn):_wr32(mem,16768,k_,_rd32(mem,17280,k_))
        aux+=cost_n;nc=nn
       cost_c=nc<<7
       if aux+cost_c>aux_cap:return 0,p2_found,aux
       for k_ in range(nc):pk=_rd32(mem,16768,k_);av=pk>>16;bwv=_rd64(mem,16640,pk&0xFFFF);_wr64(mem,ws_base,av,_rd64(mem,ws_base,av)+bwv);_wr64(mem,0,av,_rd64(mem,0,av)+bwv)
       aux+=cost_c
      done_a3+=1
   if ran_fam:
    blk=0
    while blk<16 and k4q_wa+14<=A2V_B and a2v_wa+16<=A3T_B:
     es0=es1=es2=0;n_got=0
     for lane in range(256):
      if aux+393216>aux_cap:return 0,p2_found,aux
      best_i=-1;best_w=0
      for ii in range(16384):
       wv=_rd64(mem,0,ii)
       if wv>best_w:best_w=wv;best_i=ii
      aux+=393216
      if best_i<0:break
      _wr64(mem,0,best_i,0);_wr16(mem,17792,lane,best_i);n_got+=1;es0+=_rd64(mem,4096,best_i);es1+=_rd64(mem,8192,best_i);es2+=_rd64(mem,12288,best_i)
     if n_got==0 or es0<3200000:break
     nsib=3 if(es1>=1800000 and es2>=1600000)else(2 if es1>=1800000 else 1);_wr32(mem,SCHED_BASE+c_idx,nsched_c,f|(nsib<<4)|(k4q_wa<<8)|((a2v_wa-A2V_B)<<23));nsched_c+=1;a2_0=_rd16(mem,17792,0)
     for lane in range(256):
      if aux+512>aux_cap:return 0,p2_found,aux
      a2v=_rd16(mem,17792,lane)if lane<n_got else a2_0
      for bit in range(14):
       if(a2v>>bit)&1:_wr(mem,k4q_wa+bit,_rd(mem,k4q_wa+bit)|(1<<lane))
      _wr16(mem,a2v_wa,lane,a2v);aux+=512
     k4q_wa+=14;a2v_wa+=16;blk+=1
 for w in range(K4_B):
  if aux+16>aux_cap:return 0,p2_found,aux
  mem[w]=0;aux+=16
 if aux+524288>aux_cap:return 0,p2_found,aux
 for tag in range(32):
  bc=0
  for s in range(23):
   s11=(s<<3)+(s<<1)+s
   for b in range(5):
    if(tag>>b)&1:bc|=1<<(6+b+s11)
    aux+=8
  _wr(mem,T5_B+tag,bc);aux+=16
 for r in range(32):_wr64(mem,30379,r,1<<(32+r))
 for c in range(32):
  v=s0(1<<c)
  for r in range(32):
   if(v>>r)&1:_wr64(mem,30379,r,_rd64(mem,30379,r)|(1<<c))
   aux+=16
 for col in range(32):
  piv=col
  while not((_rd64(mem,30379,piv)>>col)&1):piv+=1;aux+=16
  t_=_rd64(mem,30379,col);_wr64(mem,30379,col,_rd64(mem,30379,piv));_wr64(mem,30379,piv,t_);pc=_rd64(mem,30379,col)
  for r in range(32):
   if r!=col and((_rd64(mem,30379,r)>>col)&1):_wr64(mem,30379,r,_rd64(mem,30379,r)^pc)
   aux+=24
 for r in range(32):_wr32(mem,30387,r,_rd64(mem,30379,r)>>32)
 fx=(1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27)|(1<<2)|(1<<10)|(1<<1);B=(1<<2)|(1<<10);u=0
 for r in range(32):
  if _parity32(B&_rd32(mem,30387,r)):u|=1<<r
  aux+=24
 bi_=0
 for b in range(32):
  if not((fx>>b)&1):
   bv=1<<b
   if b==19:bv|=1<<2
   if b==31:bv|=1<<10
   if b==29:bv|=1<<1
   _wr32(mem,30391,bi_,bv);u_=0
   for r in range(32):
    if _parity32(bv&_rd32(mem,30387,r)):u_|=1<<r
    aux+=24
   _wr32(mem,30394,bi_,u_);bi_+=1
 pg=0;packed=0;idx=0
 while idx<p1_lim:
  if aux+640>aux_cap:return packed,p2_found,aux
  g=idx^(idx>>1)
  if idx>0:bit=((g^pg)&-(g^pg)).bit_length()-1;B^=_rd32(mem,30391,bit);u^=_rd32(mem,30394,bit)
  pg=g;G=(B-u)&M32;aux+=64
  if(G&31)==0:
   car=G^u^B;seed6=(((car>>9)&1)|(((car>>12)&1)<<1)|(((car>>18)&1)<<2)|(((car>>22)&1)<<3)|(((u>>10)&1)<<4)|(((u>>22)&1)<<5));d26=(G>>5)&0x1FFFFF;hi=d26>>10;t_=hi+(hi<<1);q=((t_<<6)+t_)>>12;q21=(q<<4)+(q<<2)+q
   if hi-q21>=21:q+=1;q21+=21
   r_=hi-q21;buck=(r_<<10)|(d26&1023);uw=_rd(mem,UT_B+buck);sc=0
   while sc<23 and((uw>>(((sc<<3)+(sc<<1)+sc)+6))&31)!=0:sc+=1
   if sc<23:
    t31=(q>>5)+(q&31)
    if t31>=31:t31-=31
    ent=((t31+1)<<6)|seed6;_wr(mem,UT_B+buck,uw|(ent<<((sc<<3)+(sc<<1)+sc)));_wr(mem,BM_B+(d26>>8),_rd(mem,BM_B+(d26>>8))|(1<<(d26&255)));packed+=1
   aux+=512
  idx+=1
 return packed,p2_found,aux
def stage4_sel_sram(tbl,n_sel=4096,w_cv=24576,h_cap=H_CAP_P4,aux_cap=AUX_CAP_P4):
 mem=tbl.mem;h_cnt=0;aux=64
 for wa in range(30379,30393):_wr(mem,wa,0)
 w=0
 while w<n_sel:
  if h_cnt+w_cv+(EV_LOOSE[EV_GOOD]<<1)>h_cap or aux+1800000000>aux_cap:break
  m=run_window_py(tbl,w,w_cv,EV_LOOSE);h_cnt+=m.c[O_C39]
  for k in range(N_OPS):
   if k!=O_C39:aux+=m.c[k]
  for k in range(N_EV):
   evk=m.ev[k]
   if evk>_rd32(mem,30379,k):_wr32(mem,30379,k,evk)
   _wr64(mem,30381,k,_rd64(mem,30381,k)+evk);aux+=64
  w+=1
 for k in range(N_EV):
  mx=_rd32(mem,30379,k);sm=_rd64(mem,30381,k);u=mx+(mx>>4)+32;num=sm+(sm>>9)+(u<<5)+4096;gb=(((num<<8)+(num<<4)+(num<<2)+(num<<1))<<48)+u;_wr32(mem,30391,k,u);_wr128(mem,30385,k,gb);aux+=64
 return h_cnt,aux
def s13_write_collision_sram(mem,b0,m0,m1,aux_cap=AUX_CAP_OUT):
 aux=0;wa=30392
 for blk in(b0,m0,b0,m1):
  for half in(0,8):
   if aux+96>aux_cap:return aux
   word=0
   for j in range(8):word|=(blk[half+j]&M32)<<(224-(j<<5))
   _wr(mem,wa,word);wa+=1;aux+=96
 return aux
def dc3_drive_sram(tbl,oracle,nw=0,w_cv=24576,ev_win=EV_WIN,gbe=GB_E):
 mem=tbl.mem;nw=nw or W_TOTAL
 for k in range(N_EV):_wr128(mem,30379,k,0);_wr128(mem,30385,k,gbe[k]);_wr32(mem,30391,k,ev_win[k])
 w=0;coll=0;halted_cap=0
 while w<nw:
  over=0
  for k in range(N_EV):
   if _rd128(mem,30379,k)+_rd32(mem,30391,k)>_rd128(mem,30385,k):over=1;break
  if over:halted_cap=1;break
  rw=oracle.getrandbits(256);_wr(mem,30395,rw);r0=rw&M32;r1=(rw>>32)&M32;r2=(rw>>64)&M32;r3=(rw>>96)&M32;r4=(rw>>128)&M32;r5=(rw>>160)&M32;r6=(rw>>192)&M32;r7=(rw>>224)&M32;m=run_window_py(tbl,w,w_cv,ev_win,rho=(r0,r1,r2,r3,r4,r5,r6,r7))
  if m.coll_found:coll=1;break
  for k in range(N_EV):_wr128(mem,30379,k,_rd128(mem,30379,k)+m.ev[k])
  w+=1
 return coll,w,halted_cap
def run_algebra(req):
 tbl=DC3Tables();m0_sfs=[(M_PUB[i]-KD[i])&M32 for i in range(16)];sfs_ok=int(comp39(CV_PUB,m0_sfs)==comp39(CV_PUB,M_PUB));disjoint_pairs=0
 for a in range(7):
  for b in range(a+1,7):
   if CARRIER_SPECS[a][1:4]!=CARRIER_SPECS[b][1:4]:disjoint_pairs+=1
 assert sfs_ok==1 and disjoint_pairs==21 and tbl.packed==470371 and sum([len(s)for s in tbl.sched])==20
 trials=[]
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   rng=random.Random(f"alg|{t['seed']}");f9_ok=0
   for _ in range(4096):
    a_idx=rng.getrandbits(11);A=0x7FFC0E07|((a_idx&63)<<3)|((a_idx>>6)<<13);B=rng.getrandbits(32)&~((1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27))
    if(((B>>2)^(B>>19))&1)!=1:B^=1<<2
    if(((B>>10)^(B>>31))&1)!=1:B^=1<<10
    if(((B>>1)^(B>>29))&1)!=0:B^=1<<1
    if inF9((A-B)&M32):f9_ok+=1
   rec_ok=0
   for _ in range(4096):
    ent=tbl.b8_entries[rng.randrange(len(tbl.b8_entries))];d26=(ent>>6)&0x1FFFFF;seed6=ent&63;u=rec_u6_bp(d26<<5,seed6)
    if(((s0(u)-u)&0x03FFFFFF)==(d26<<5)):rec_ok+=1
   swar_ok=0
   for _ in range(1024):
    buck=rng.randrange(21504);tag5=1+rng.randrange(31);uw=tbl.mem[UT_B+buck];tbc=tbl.mem[T5_B+tag5];diff=(uw^tbc)&tbl.swar_tag5_mask;diff|=diff>>1;diff|=diff>>2;diff|=diff>>4;hm=(diff^M256)&tbl.swar_bit6_mask;got=0;exp=0
    for s in range(23):
     if(hm>>(6+11*s))&1:got|=1<<s
     if((uw>>(11*s+6))&31)==tag5:exp|=1<<s
    if got==exp:swar_ok+=1
   assert f9_ok==4096 and rec_ok==4096 and swar_ok==1024
   sb=[0]*MEM_WORDS
   for j in range(8):_wr32(sb,30379,j,CV_PUB[j])
   for j in range(16):_wr32(sb,30380,j,m0_sfs[j]);_wr32(sb,30382,j,M_PUB[j])
   _comp39_sram(sb,30379,30380,30384,30389);_comp39_sram(sb,30379,30382,30384,30390);sfs_sram_ok=int(_rd(sb,30389)==_rd(sb,30390));_,p0a_h,p0a_aux=stage0a_sfs_search_sram(sb,rng,j_lim=1,k_lim=2,h_cap=H_CAP_P0A,aux_cap=AUX_CAP_P0A)
   ba=[0]*20;be=[0]*20;ca=[0]*20;ce=[0]*20
   for j in range(4):ba[j]=ca[j]=CV_PUB[3-j];be[j]=ce[j]=CV_PUB[7-j]
   for rr in range(16):
    t1=(be[rr]+S1(be[rr+3])+CH(be[rr+3],be[rr+2],be[rr+1])+K39[rr]+m0_sfs[rr])&M32;t2=(S0(ba[rr+3])+MAJ(ba[rr+3],ba[rr+2],ba[rr+1]))&M32;be[rr+4]=(ba[rr]+t1)&M32;ba[rr+4]=(t1+t2)&M32
    t1=(ce[rr]+S1(ce[rr+3])+CH(ce[rr+3],ce[rr+2],ce[rr+1])+K39[rr]+M_PUB[rr])&M32;t2=(S0(ca[rr+3])+MAJ(ca[rr+3],ca[rr+2],ca[rr+1]))&M32;ce[rr+4]=(ca[rr]+t1)&M32;ca[rr+4]=(t1+t2)&M32
   for j in range(4):_wr32(sb,0,j,ba[16+j]);_wr32(sb,2,j,be[16+j]);_wr32(sb,4,j,ca[16+j]);_wr32(sb,6,j,ce[16+j]);_wr32(sb,8,12+j,m0_sfs[12+j])
   p0b_eb,p0b_r2,p0b_w,p0b_aux=stage0b_id351_derive_sram(sb,rng,nt=2,ne=4096,aux_cap=AUX_CAP_P0B)
   p0b_ok=int(p0b_r2==R2 and(p0b_eb&R2)==(EB1&R2)and all([_rd32(sb,30379,j)==T_W[j]and _rd32(sb,30379,4+j)==T_A[j]and _rd32(sb,30380,j)==T_E[j]for j in range(4)])and p0b_w>=1)
   _,p2_hits,p2_aux=stage123_build_tables_sram(sb,p1_lim=0,p2_start=1580340,p2_lim=256,p3_a3_lim=0,aux_cap=1<<24,keep_a3tab=0)
   for sl in range(48):sb[A3T_B+sl]=tbl.mem[A3T_B+sl]
   p13_pk,_,p13_aux=stage123_build_tables_sram(sb,p1_lim=2048,p2_lim=0,p3_a3_lim=96,aux_cap=AUX_CAP_P13,keep_a3tab=1)
   sched_ok=all([_rd32(sb,SCHED_BASE,bi)==(tbl.sched[0][bi][0]|(tbl.sched[0][bi][1]<<4)|(tbl.sched[0][bi][2]<<8)|((tbl.sched[0][bi][3]-A2V_B)<<23))for bi in range(3)])
   p3_k4q_ok=int(sched_ok and all([sb[K4_B+b]==tbl.mem[K4_B+b]for b in range(42)])and all([sb[A2V_B+w]==tbl.mem[A2V_B+w]for w in range(48)]));p1_match=0
   for e_i in range(p13_pk):
    ent=tbl.b8_entries[e_i];d26=(ent>>6)&0x1FFFFF;hi=d26>>10;q=hi//21;bk=((hi-21*q)<<10)|(d26&1023);tg=(((q%31)+1)<<6)|(ent&63);uw=sb[UT_B+bk]
    if((sb[BM_B+(d26>>8)]>>(d26&255))&1)and any([((uw>>(11*s))&0x7FF)==tg for s in range(23)]):p1_match+=1
   p4_h,p4_aux=stage4_sel_sram(tbl,n_sel=1,w_cv=8,h_cap=H_CAP_P4,aux_cap=AUX_CAP_P4);p4_ok=int(all([_rd32(tbl.mem,30391,k)>=32 and _rd128(tbl.mem,30385,k)>_rd32(tbl.mem,30391,k)for k in range(N_EV)]))
   s13_aux=s13_write_collision_sram(sb,[0]*16,m0_sfs,list(M_PUB),aux_cap=AUX_CAP_OUT);cv_w0=comp39(IV,[0,0,0,0x39DC3003,0,0]+[0]*10);cv_w64=comp39(IV,[0,0,0,0x39DC3003,1,0]+[0]*10);cv_r1=comp39(IV,[0,0,0,0x39DC3003,0,1]+[0]*10)
   assert sfs_sram_ok==1 and p0a_aux<=20480 and p0b_ok==1 and p2_hits>=4 and p3_k4q_ok==1 and p1_match==p13_pk and sb[T5_B+1]==tbl.mem[T5_B+1]and sb[T5_B+31]==tbl.mem[T5_B+31]and p4_ok==1 and p4_h>=8 and p4_aux<=AUX_CAP_P4 and s13_aux<=AUX_CAP_OUT and cv_w0!=cv_w64 and cv_w0!=cv_r1
   obs={"sfs_collision":sfs_ok,"sfs_sram_ok":sfs_sram_ok,"p0a_aux":p0a_aux,"p0b_ok":p0b_ok,"disjoint_pairs_21":disjoint_pairs,"packed_utab":tbl.packed,"mem_bytes":MEM_WORDS*32,"f9_checked_4096":f9_ok,"rec_u6_checked_4096":rec_ok,"swar_checked_1024":swar_ok,"p2_a3_hits":p2_hits,"p3_k4q_match":p3_k4q_ok,"p1_utab_match":p1_match,"p13_aux_bounded":p13_aux,"p4_sel_ok":p4_ok,"s13_aux":s13_aux}
  trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None}|({"observations":obs}if obs else{}))
 return trials
C_REF_EV=(65522,8077,489,40129,63458,436,473,465,18884,1357,29,1)
C_REF_OPS=(15544288,260024,196566,700760,611874,691500,63458,1424351,584425,158005,200344,147864,1529843,126916,158005,158005,12,24,3209136,2541232,1026)
def run_parity(req):
 tbl=DC3Tables();trials=[]
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   m=run_window_py(tbl,10000,1024,EV_WIN);ub=thm41_window_bound(1024,m.ev);viol=sum([1 for k in range(N_OPS)if m.c[k]>ub[k]]);cdiff=sum([abs(m.c[k]-C_REF_OPS[k])for k in range(N_OPS)]);ediff=sum([abs(m.ev[k]-C_REF_EV[k])for k in range(N_EV)]);ub_g=sum([ub[k]*OP_CAP[k]for k in range(N_OPS)])
   assert viol==0 and cdiff==0 and ediff==0 and m.verif_fail==0 and m.cap_aborts==0
   obs={"win_id":10000,"n_cvs":1024,"cdiff_l1":cdiff,"ediff_l1":ediff,"thm41_viol":viol,"verif_fail":m.verif_fail,"aborts":m.cap_aborts,"gates":m.gates(),"thm41_ub":ub_g}
  elif idx==1:
   wid=int(hashlib.sha256(str(t["seed"]).encode("ascii")).hexdigest()[:12],16);rng=random.Random(f"drv|{t['seed']}")
   m1=run_window_py(tbl,wid,32,EV_WIN);ub1=thm41_window_bound(32,m1.ev);v1=sum([1 for k in range(N_OPS)if m1.c[k]>ub1[k]])
   tight=(500,100,10,400,500,10,10,10,200,20,5,5);m2=run_window_py(tbl,wid,32,tight);ub2=thm41_window_bound(32,m2.ev);v2=sum([1 for k in range(N_OPS)if m2.c[k]>ub2[k]]);cap_ok=int(all([m2.ev[k]<=tight[k]for k in range(N_EV)]))
   _,dw1,dh1=dc3_drive_sram(tbl,rng,nw=2,w_cv=8,ev_win=EV_WIN,gbe=GB_E);tight_gbe=tuple([EV_WIN[k]+100 for k in range(N_EV)]);_,dw2,dh2=dc3_drive_sram(tbl,rng,nw=4,w_cv=16,ev_win=EV_WIN,gbe=tight_gbe)
   g_ok=int(all([_rd128(tbl.mem,30379,k)<=tight_gbe[k]for k in range(N_EV)]))
   assert v1==0 and v2==0 and m1.verif_fail==0 and m2.verif_fail==0 and m2.cap_aborts==1 and cap_ok==1 and dw1==2 and dh1==0 and dh2==1 and g_ok==1
   obs={"seed_wid":wid,"n_cvs":32,"band_hits":m1.ev[EV_BAND],"thm41_viol":v1,"tight_aborts":m2.cap_aborts,"tight_cap_ok":cap_ok,"tight_thm41_viol":v2,"drv_wins":dw1,"drv_gcap_halt":dh2,"drv_gcap_ok":g_ok}
  trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None}|({"observations":obs}if obs else{}))
 return trials
def _gen_both_inF11(seed_str):
 rng=random.Random(f"f11|{seed_str}");ba=[0]*20;be=[0]*20
 for j in range(4):ba[8+j]=T_A[j];be[12+j]=T_E[j]
 for j in range(4):t1=(be[12+j]-ba[8+j])&M32;ba[12+j]=(t1+S0(ba[11+j])+MAJ(ba[11+j],ba[10+j],ba[9+j]))&M32
 t11=(ba[15]-S0(ba[14])-MAJ(ba[14],ba[13],ba[12]))&M32;bw11=(t11-S1(be[14])-CH(be[14],be[13],be[12])-K39[11])&M32;t10=(ba[14]-S0(ba[13])-MAJ(ba[13],ba[12],ba[11]))&M32;b0=[];b1=[]
 while len(b0)<8 or len(b1)<8:
  e11=(rng.getrandbits(32)&(~R2&M32))|(EB1&R2);w11=(bw11-e11)&M32;d11=(s0((w11+D11)&M32)-s0(w11))&M32
  if(d11==0x2000BE60 and len(b0)<8)or(d11==0xE000BE60 and len(b1)<8):
   bw10=(t10-S1(be[13])-CH(be[13],be[12],e11)-K39[10])&M32
   while True:
    e10=(rng.getrandbits(32)&~(1<<30))|(e11&(1<<30));w10=(bw10-e10)&M32
    if inF10(w10):(b0 if d11==0x2000BE60 else b1).append((w10,w11));break
 return b0+b1
def run_smc(req):
 eid=req["experiment_id"];trials=[];_,B_base,_,_,fB,_=_b8_5_basis();md=(0,1)if eid=="r39-dc3-smc-01"else(1,2)
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   sd=f"{eid}|{t['seed']}";w1011=_gen_both_inF11(sd);bb=(B_base,fB);res=smc_7car_replay(sd,32,160,md,bb,w1011);ma,mb=f"mode{md[0]}",f"mode{md[1]}"
   for att in range(1,4):
    assert res[ma]["vf"]==0 and res[mb]["vf"]==0
    rem=tuple(m for m in md if res[f"mode{m}"]["hits"]==0)
    if not rem:break
    res.update(smc_7car_replay(f"{sd}|r{att}",32,160,rem,bb,w1011))
   assert res[ma]["vf"]==0 and res[mb]["vf"]==0 and res[ma]["hits"]>=1 and res[mb]["hits"]>=1
   obs={"disjoint_carriers":7,"ma":md[0],"ma_hits":res[ma]["hits"],"ma_vf":res[ma]["vf"],"ma_log2_tail":res[ma]["log2_tail"],"mb":md[1],"mb_hits":res[mb]["hits"],"mb_vf":res[mb]["vf"],"mb_log2_tail":res[mb]["log2_tail"],"alive_min":min(res[ma]["alive_cars"],res[mb]["alive_cars"])}
  trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None}|({"observations":obs}if obs else{}))
 return trials
def main():
 req=json.load(sys.stdin);eid=req["experiment_id"]
 if eid=="r39-dc3-algebra":trials=run_algebra(req)
 elif eid=="r39-dc3-parity":trials=run_parity(req)
 else:trials=run_smc(req)
 print(json.dumps({"schema_version":1,"trials":trials},sort_keys=True,separators=(",",":")))
if __name__=="__main__":main()
