"""DC-v3 (Double-Claw v3) exact algebraic, 0-op C-vs-Python parity, and 7-carrier SMC verification suite."""
import hashlib
import json
import math
import random
import sys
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
OP_NAME=(
 "bit1", "sel8", "vsh8", "sel16", "ucomp16", "add16", "sel24", "bit32", "eq32", "sel32",
 "ucomp32", "ctz32", "add32", "sel48", "sel64", "sel128", "ucomp128", "add128", "bit256",
 "branch_if", "comp39",
)
EV_BAND=0;EV_SLOW1=1;EV_SLOW2=2;EV_BM1H=3;EV_UTAB=4;EV_CLAW0=5;EV_CLAW1=6;EV_CLAW2=7;EV_S2C=8
EV_KAP=9;EV_F10=10;EV_GOOD=11;N_EV=12
EV_WIN=(1620000,210000,15000,1000000,1580000,12500,12500,12500,505000,33000,1500,80);MEM_WORDS=30400;BM1_BASE=0
UTAB_BASE=8192;K4Q_BASE=29696;A2VAL_BASE=29976;A3TAB_BASE=30296;T5BC_BASE=30344
def ror32(x,k):
 return ((x>>k)|(x<<(32-k)))&M32
def S0(x):
 return ror32(x,2)^ror32(x,13)^ror32(x,22)
def S1(x):
 return ror32(x,6)^ror32(x,11)^ror32(x,25)
def s0(x):
 return ror32(x,7)^ror32(x,18)^(x>>3)
def s1(x):
 return ror32(x,17)^ror32(x,19)^(x>>10)
def CH(e,f,g):
 return ((e&f)^((~e)&g))&M32
def MAJ(a,b,c):
 return (a&b)^(a&c)^(b&c)
def inF8(w):
 return ((s0((w+D8)&M32)-s0(w))&M32)==T8
def inF9(w):
 return ((s0((w+D9)&M32)-s0(w))&M32)==T9
def inF10(w):
 return ((s0((w+D10)&M32)-s0(w))&M32)==T10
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
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,T_A[0],T_A[1],T_A[2],T_A[3],0,0,0,0]
 E=[cv[7],cv[6],cv[5],cv[4],0,0,0,0,0,0,0,0,T_E[0],T_E[1],T_E[2],T_E[3]];M0=[0]*12+list(T_W)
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
   self.mem[T5BC_BASE+tag]=bc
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
    slot_cnt[buck]=sc+1;tag5=(q%31)+1;mem[UTAB_BASE+buck]|=((tag5<<6)|seed6)<<(sc*11);mem[BM1_BASE+(d26>>8)]|=1<<(d26&255);packed+=1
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
     mem[A3TAB_BASE+(f*3+s)*4+ki]=w
  cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6)
  lv=[[[j for j in range(6) if ((cap_c[j]>>s)&1) and cap_a[j]<i<=cap_b[j]] for i in range(33)] for s in range(3)];ta0,te0=T_A[0],T_E[0]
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
  self.sched=[[],[],[]];k4q_wa=K4Q_BASE;a2v_wa=A2VAL_BASE;s1_tw3=s1(T_W[3])
  for c in range(3):
   fib=C26[c]
   for f in range(4):
    WT=[[0]*16384 for _ in range(3)]
    for s in range(3):
     for ki in range(4):
      kap=K30_TAB[f][s]|(ki<<30);K_=(-kap-s1_tw3)&M32
      for a3 in a3s[f][s][ki]:
       E11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;add_weights(WT[s],K_,t16,a3,E11,fib)
    wsum=[WT[0][i]+WT[1][i]+WT[2][i] for i in range(16384)];ord_=[i for i in range(16384) if wsum[i]>0]
    ord_.sort(key=lambda i:(-wsum[i],i));nb=(len(ord_)+255) // 256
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
  assert k4q_wa==A2VAL_BASE and a2v_wa==A3TAB_BASE
class Meter:
 __slots__ = ("c", "ev", "oob_ok", "verif_fail", "cap_aborts", "good_pairs")
 def __init__(self):
  self.c=[0]*N_OPS;self.ev=[0]*N_EV;self.oob_ok=1;self.verif_fail=0;self.cap_aborts=0;self.good_pairs=[]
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
 m=Meter();mc=m.c;mem=tbl.mem;lane_p=tbl.lane_p;tag5_mask=tbl.swar_tag5_mask;bit6_mask=tbl.swar_bit6_mask
 def load256(wa):
  mc[O_U16]+=1;mc[O_B1]+=1;mc[O_S16]+=1;ok=1 if wa<MEM_WORDS else 0;m.oob_ok&=ok
  return mem[wa if ok else 0]
 def bit_sel256(w,idx):
  mc[O_S128]+=1;mc[O_S64]+=1;mc[O_S32]+=1;mc[O_S16]+=1;mc[O_S8]+=1;mc[O_V8]+=1
  return (w>>(idx&255))&1
 def bit_sel256_pair2(w,idx):
  mc[O_S128]+=1;mc[O_S64]+=1;mc[O_S32]+=1;mc[O_S16]+=1;mc[O_B1]+=3;mc[O_S8]+=2;mc[O_V8]+=2
  return (w>>(idx&255))&1,(w>>((idx-2)&255))&1
 def mux23_6b(w,slot):
  mc[O_S48]+=2;mc[O_S24]+=1;mc[O_S16]+=1;mc[O_S8]+=1
  return (w>>(slot*11))&63
 def load_a2_14(a2val_base,lane):
  mc[O_A16]+=1;w=load256(a2val_base+(lane>>4));mc[O_S128]+=1;mc[O_S64]+=1;mc[O_S32]+=1;mc[O_S16]+=1
  return (w>>((lane&15)*16))&0x3FFF
 def wire_hit23(hm):
  out=0
  for s in range(23):
   if (hm>>(6+11*s))&1:out|=1<<s
  return out
 def check_ev(ek):
  mc[O_U32]+=1;mc[O_BR]+=1
  if caps is not None and m.ev[ek]>=caps[ek]:
   m.cap_aborts+=1
   return True
  mc[O_A32]+=1;m.ev[ek]+=1
  return False
 def ha_const(a,c,bit):
  mc[O_BR]+=1;mc[O_B256]+=2
  if bit:return (a^c)^M256,a|c
  return a^c,a&c
 def sub_const_from_vec(kbit,a,bw):
  mc[O_BR]+=1;mc[O_B256]+=2
  if kbit:return (a^bw)^M256,a&bw
  return a^bw,a|bw
 def fa(a,b,c):
  mc[O_B256]+=5;t=a^b
  return t^c,(a&b)|(t&c)
 def s1_filter_blk(cv,blk,cw,eb,a_off):
  d,i_,e,j_=cv[0],cv[1],cv[4],cv[5];a_base=0x7FFC0E07|(blk<<15);mc[O_A32]+=15;mc[O_B32]+=7
  diff_lo3=(a_off&7)-7;a0_c=diff_lo3&7;bw3=1 if diff_lo3<0 else 0;a0=[0]*32;k3=(a_off>>3)&1;mc[O_BR]+=2
  if bw3==0:a0[3]=(lane_p[0]^M256) if k3 else lane_p[0];bw=0 if k3 else lane_p[0]
  else:a0[3]=lane_p[0] if k3 else (lane_p[0]^M256);bw=lane_p[0] if k3 else M256
  for b in range(4,9):a0[b],bw=sub_const_from_vec((a_off>>b)&1,lane_p[b-3],bw)
  bw9=bw;v9_0=((a_off>>9)&0xF)-7;v9_1=((a_off>>9)&0xF)-8;bw13_0=1 if v9_0<0 else 0;bw13_1=1 if v9_1<0 else 0
  for b in range(9,13):
   c0=(v9_0>>(b-9))&1;c1=(v9_1>>(b-9))&1;mc[O_B1]+=1;mc[O_BR]+=2;a0[b]=(M256 if c0 else 0) if c0==c1 else (bw9 if c1 else (bw9^M256))
  mc[O_B1]+=1;mc[O_BR]+=2;bw13=(M256 if bw13_0 else 0) if bw13_0==bw13_1 else (bw9 if bw13_1 else (bw9^M256));bw=bw13
  a0[13],bw=sub_const_from_vec((a_off>>13)&1,lane_p[6],bw);a0[14],bw=sub_const_from_vec((a_off>>14)&1,lane_p[7],bw);bw15=bw
  hi0=((a_off>>15)-(a_base>>15))&0x1FFFF;hi1=((a_off>>15)-(a_base>>15)-1)&0x1FFFF
  for b in (15,16,17,22,23,24,25,26):
   sh=b-15;c0=(hi0>>sh)&1;c1=(hi1>>sh)&1;mc[O_B1]+=1;mc[O_BR]+=2;a0[b]=(M256 if c0 else 0) if c0==c1 else (bw15 if c1 else (bw15^M256))
  e0_lo3=a0_c+(eb&7);e0_c=e0_lo3&7;e0=[0]*32;eb3=(eb>>3)&1;mc[O_BR]+=2
  if e0_lo3<8:e0[3]=(a0[3]^M256) if eb3 else a0[3];cy=a0[3] if eb3 else 0
  else:e0[3]=a0[3] if eb3 else (a0[3]^M256);cy=M256 if eb3 else a0[3]
  for b in range(4,15):e0[b],cy=ha_const(a0[b],cy,(eb>>b)&1)
  c15=cy;eb_hi=eb>>15;mc[O_A32]+=4;eh00=(hi0+eb_hi)&0x1FFFF;eh01=(hi0+eb_hi+1)&0x1FFFF
  eh10=(hi1+eb_hi)&0x1FFFF;eh11=(hi1+eb_hi+1)&0x1FFFF;has_f=[0,0,0,0,0];val_f=[0,0,0,0,0]
  for b in (15,25,26,27,28,29):
   sh=b-15;tt=(((eh00>>sh)&1)<<3)|(((eh01>>sh)&1)<<2)|(((eh10>>sh)&1)<<1)|((eh11>>sh)&1);inv=0;mc[O_BR]+=1
   if tt&8:tt^=15;inv=1
   mc[O_B1]+=3;mc[O_BR]+=1
   if tt==0:r=0
   else:
    mc[O_B1]+=3;mc[O_BR]+=1
    if tt==3:r=bw15
    else:
     mc[O_B1]+=3;mc[O_BR]+=1
     if tt==5:r=c15
     else:
      mc[O_BR]+=4;fi=0 if tt==6 else (1 if tt==1 else (2 if tt==7 else (3 if tt==2 else 4)))
      if not has_f[fi]:
       mc[O_B256]+=1
       if fi==0:val_f[0]=bw15^c15
       elif fi==1:val_f[1]=bw15&c15
       elif fi==2:val_f[2]=bw15|c15
       elif fi==3:val_f[3]=bw15&(c15^M256)
       else:val_f[4]=(bw15^M256)&c15
       has_f[fi]=1
      r=val_f[fi]
   mc[O_BR]+=1;e0[b]=(r^M256) if inv else r
  k5=(FC+cw+1+(MAJ(a0_c,d,i_)&7)+(CH(e0_c,e,j_)&7)+((~a0_c)&7))&31;s0v=[0]*5;s1v=[0]*5;mc[O_B256]+=1;s0v[0]=a0[13]^a0[22];mc[O_BR]+=1
  if (a0_c>>2)&1:s0v[0]^=M256
  for b in range(1,5):mc[O_B256]+=2;s0v[b]=a0[b+2]^a0[b+13]^a0[b+22]
  for b in range(5):mc[O_B256]+=2;s1v[b]=e0[b+6]^e0[b+11]^e0[b+25]
  sum0,c1=ha_const(s0v[0],s1v[0],k5&1);t1,c2a=fa(s0v[1],s1v[1],c1);c2b=0;mc[O_BR]+=1
  if (k5>>1)&1:sum1=t1^M256;c2b=t1
  else:sum1=t1
  cols3=[];cols4=[];t2,c3a=fa(s0v[2],s1v[2],c2a);cols3.append(c3a);mc[O_BR]+=1
  if (k5>>1)&1:
   sum2,c3b=ha_const(t2,c2b,(k5>>2)&1);cols3.append(c3b)
  else:
   mc[O_BR]+=1
   if (k5>>2)&1:
    sum2=t2^M256;cols3.append(t2)
   else:sum2=t2
  mc[O_B256]+=2;hit=((sum0^M256)&(sum1^M256))&sum2;cols3.extend((s0v[3],s1v[3],a0[3]^M256));cols4.extend((s0v[4],s1v[4],a0[4]^M256))
  for b in (3,4):
   db=(d>>b)&1;ib=(i_>>b)&1;mc[O_B1]+=1;mc[O_BR]+=2
   if db==ib:
    if db:k5=(k5+(1<<b))&31
   else:
    if b==3:cols3.append(a0[3])
    else:cols4.append(a0[4])
   eb_=(e>>b)&1;jb_=(j_>>b)&1;mc[O_B1]+=1;mc[O_BR]+=2
   if eb_==jb_:
    if eb_:k5=(k5+(1<<b))&31
   else:
    v=e0[b] if eb_ else (e0[b]^M256)
    if b==3:cols3.append(v)
    else:cols4.append(v)
  mc[O_U16]+=1;mc[O_BR]+=1
  while len(cols3)>=3:
   v1=cols3.pop();v2=cols3.pop();v3=cols3.pop();sv,co=fa(v1,v2,v3);cols3.append(sv);cols4.append(co);mc[O_U16]+=1;mc[O_BR]+=1
  mc[O_U16]+=1;mc[O_BR]+=1
  if len(cols3)==2:
   sum3,co=ha_const(cols3[0],cols3[1],(k5>>3)&1);cols4.append(co)
  else:
   mc[O_BR]+=1
   if (k5>>3)&1:
    sum3=cols3[0]^M256;cols4.append(cols3[0])
   else:sum3=cols3[0]
  sum4=cols4[0]
  for k_ in range(1,len(cols4)):mc[O_A16]+=1;mc[O_U16]+=1;mc[O_BR]+=1;mc[O_B256]+=1;sum4^=cols4[k_]
  mc[O_BR]+=1
  if (k5>>4)&1:sum4^=M256
  mc[O_B256]+=2
  return hit&((sum3^M256)&sum4)
 def step_b_dyn(s_bit,r_bit,c_in):
  mc[O_BR]+=1;mc[O_B256]+=2
  if r_bit:return (s_bit^c_in)^M256,(s_bit^M256)|c_in
  return s_bit^c_in,(s_bit^M256)&c_in
 def s2_blk_filter_shared(k4q_wa,w_off,r_claw,k30_list,nsib):
  a2p=[load256(k4q_wa+b) for b in range(14)];mc[O_A16]+=14;y=[0]*25;mc[O_BR]+=1
  if w_off&1:y[0]=a2p[0]^M256;cy=a2p[0]
  else:y[0]=a2p[0];cy=0
  for b in range(1,14):y[b],cy=ha_const(a2p[b],cy,(w_off>>b)&1)
  mc[O_A32]+=1;rx0=(r_claw+k30_list[0])&M32;S=[0]*14;mc[O_BR]+=1
  if rx0&1:S[0]=y[0]^M256;cy=y[0]
  else:S[0]=y[0];cy=0
  for b in range(1,14):S[b],cy=ha_const(y[b],cy,(rx0>>b)&1)
  d14=cy
  for i in range(7):mc[O_B256]+=2;y[18+i]=S[i]^y[i+3]^y[i+7]
  mc[O_B256]+=6;s15=y[18]^y[22]^y[1];s16=y[19]^y[23]^y[2];s17=y[20]^y[24]^y[3];mc[O_B256]+=4;p25=S[7]^y[10];p26=S[8]^y[11];p27=S[9]^y[12];p28=S[10]^y[13]
  mc[O_B256]+=29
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
   mc[O_A32]+=1;rx=(r_claw+k30_list[si])&M32;r14,r15,r16,r17=(rx>>14)&1,(rx>>15)&1,(rx>>16)&1,(rx>>17)&1
   for b14 in (0,1):
    mc[O_BR]+=1
    if b14==r14:
     mc[O_BR]+=1
     if b14==0:b15=(s15^M256) if r15 else s15;c16=(s15^M256) if r15 else 0
     else:b15=s15 if r15 else (s15^M256);c16=M256 if r15 else (s15^M256)
     b16,c17=step_b_dyn(s16,r16,c16);b17,c18=step_b_dyn(s17,r17,c17);mc[O_B256]+=1;ok=(b17^s14_base)^M256
    else:
     b15,c16=step_b_dyn(s15,r15,d14);b16,c17=step_b_dyn(s16,r16,c16);b17,c18=step_b_dyn(s17,r17,c17);mc[O_B256]+=1;ok=b17^s14_base
    cy_c=c18;rb=(rx>>18)&1;mc[O_BR]+=1;mc[O_B256]+=3
    if rb:
     cy_next=y[18]|cy_c;eq=yt[0]^cy_c
     if b14==1:eq^=M256
    else:
     cy_next=y[18]&cy_c;eq=yt[0]^cy_c
     if b14==0:eq^=M256
    ok&=eq;cy_c=cy_next;bs3=(b15,b16,b17)
    for j in (1,2,3):
     rb=(rx>>(18+j))&1;mc[O_BR]+=1;mc[O_B256]+=4
     if rb:cy_next=y[18+j]|cy_c;eq=yt[j]^bs3[j-1]^cy_c
     else:cy_next=y[18+j]&cy_c;eq=(yt[j]^bs3[j-1]^cy_c)^M256
     ok&=eq;cy_c=cy_next
    for j in (4,5,6):
     rb=(rx>>(18+j))&1;mc[O_BR]+=1;mc[O_B256]+=3
     if rb:cy_next=y[18+j]|cy_c;eq=yt[j]^cy_c
     else:cy_next=y[18+j]&cy_c;eq=(yt[j]^cy_c)^M256
     ok&=eq;cy_c=cy_next
    rb=(rx>>25)&1;mc[O_BR]+=1;mc[O_B256]+=3;eq=yt[7]^b17^cy_c
    if (rb^b14)==0:eq^=M256
    ok&=eq
    if b14==0:om0[si]=ok
    else:om1[si]=ok
  return om0,om1
 def solve_y_lane(y14_lo,rx,b14):
  mc[O_A16]+=1;mc[O_B1]+=49;s14_=y14_lo+(rx&0x3FFF);d14=(s14_>>14)&1;s14_&=0x3FFF;y=y14_lo
  for i in range(7):y|=(((s14_>>i)^(y14_lo>>(i+3))^(y14_lo>>(i+7)))&1)<<(i+18)
  s15=((y>>18)^(y>>22)^(y>>1))&1;s16=((y>>19)^(y>>23)^(y>>2))&1;s17=((y>>20)^(y>>24)^(y>>3))&1;r14,r15,r16,r17=(rx>>14)&1,(rx>>15)&1,(rx>>16)&1,(rx>>17)&1
  c15=(b14&r14)|((b14|r14)&d14);b15=s15^r15^c15;c16=(b15&r15)|((b15|r15)&c15);b16=s16^r16^c16;c17=(b16&r16)|((b16|r16)&c16);b17=s17^r17^c17
  y|=(b14<<14)|(b15<<15)|(b16<<16)|(b17<<17)
  for i in range(7,14):y|=(((s14_>>i)^(y>>(i+3))^(y>>(i+7)))&1)<<(i+18)
  return y
 mc[O_A128]+=N_EV;mc[O_U128]+=N_EV;mc[O_BR]+=N_EV;aborted=False
 for ci in range(w_cv):
  mc[O_BR]+=1;mc[O_A32]+=1;mc[O_U32]+=1
  b0=[ci&M32,win_id&M32,(win_id>>32)&M32,0x39DC3003,(win_id>>64)&M32,rho[0]&M32,rho[1]&M32,rho[2]&M32,rho[3]&M32,rho[4]&M32,rho[5]&M32,rho[6]&M32,rho[7]&M32,0,0,0];cv=comp39(IV,b0);mc[O_C39]+=1
  d,i_,o,p,e,j_,k,q=cv;f_=(S0(d)+MAJ(d,i_,o))&M32;eb=(p-f_)&M32;n_=(-f_-q-S1(e)-CH(e,j_,k)-K39[0])&M32;b_=(k+K39[1])&M32;cw=(G16-W2_-TC-n_+b_)&M32
  ca1=(b_-cw)&M32;a_off=(TC-ca1)&M32;mc[O_B32]+=11;mc[O_A32]+=13;done_cv=False
  for blk in range(8):
   if done_cv or aborted:break
   mc[O_BR]+=1;mc[O_A16]+=1;mc[O_U16]+=1;hm=s1_filter_blk(cv,blk,cw,eb,a_off)
   for limb in range(8):
    if done_cv or aborted:break
    w32=(hm>>(32*limb))&M32;mc[O_E32]+=1;mc[O_BR]+=1
    while w32!=0:
     bpos=(w32&-w32).bit_length()-1;w32&=w32-1;mc[O_Z32]+=1;mc[O_A32]+=1;mc[O_B32]+=1;lane=(limb<<5)|bpos
     if check_ev(EV_BAND):aborted=True;break
     A=0x7FFC0E07|((lane&63)<<3)|(((lane>>6)&3)<<13)|(blk<<15);a0=(a_off-A)&M32;e0=(a0+eb)&M32;f_val=(cw+S0(a0)+MAJ(a0,d,i_)+S1(e0)+CH(e0,e,j_)-a0)&M32
     x_val=(f_val+FC)&M32;mc[O_B32]+=11;mc[O_A32]+=11;d26_arr=[(((x_val-C26[c_])&M32)>>5)&0x1FFFFF for c_ in range(3)];hit_arr=[0,0,0]
     bm0=load256(d26_arr[0]>>8);hit_arr[0]=bit_sel256(bm0,d26_arr[0]&255);bm1=load256(d26_arr[1]>>8);mc[O_U16]+=1;mc[O_BR]+=1
     if (d26_arr[1]&15)>=2:hit_arr[1],hit_arr[2]=bit_sel256_pair2(bm1,d26_arr[1]&255)
     else:
      if check_ev(EV_SLOW1):aborted=True;break
      hit_arr[1]=bit_sel256(bm1,d26_arr[1]&255);mc[O_U16]+=1;mc[O_BR]+=1
      if (d26_arr[1]&255)>=2:hit_arr[2]=bit_sel256(bm1,d26_arr[2]&255)
      else:
       if check_ev(EV_SLOW2):aborted=True;break
       bm2=load256(d26_arr[2]>>8);hit_arr[2]=bit_sel256(bm2,d26_arr[2]&255)
     for c_ in range(3):
      if done_cv or aborted:break
      mc[O_BR]+=1
      if not hit_arr[c_]:continue
      if check_ev(EV_BM1H):aborted=True;break
      d26=d26_arr[c_];hi=d26>>10;q_=(hi*195)>>12
      if hi-21*q_>=21:q_+=1
      r_=hi-21*q_;buck=(r_<<10)|(d26&1023);t31=(q_>>5)+(q_&31)
      if t31>=31:t31-=31
      tag5=t31+1;mc[O_A16]+=11;mc[O_A32]+=1;mc[O_U16]+=2;mc[O_S16]+=3;uword=load256(UTAB_BASE+buck);tbc=load256(T5BC_BASE+tag5);mc[O_B256]+=6
      diff=(uword^tbc)&tag5_mask;diff|=diff>>1;diff|=diff>>2;diff|=diff>>4;hm_swar=(diff^M256)&bit6_mask;hit32=wire_hit23(hm_swar);g26=d26<<5
      mc[O_E32]+=1;mc[O_BR]+=1
      while hit32!=0:
       slot=(hit32&-hit32).bit_length()-1;hit32&=hit32-1;mc[O_Z32]+=1;mc[O_A32]+=1;mc[O_B32]+=1
       if check_ev(EV_UTAB):aborted=True;break
       seed6=mux23_6b(uword,slot);u=rec_u6_bp(g26,seed6);mc[O_B1]+=REC_U6_GATES;gu=(s0(u)-u)&M32;mc[O_B32]+=2;mc[O_A32]+=1;mc[O_E32]+=1;mc[O_BR]+=1
       if (gu&0x03FFFFFF)!=g26:
        mc[O_E32]+=1;mc[O_BR]+=1
        continue
       fib_cand=(x_val-gu)&M32;hi6=fib_cand>>26;mc[O_A32]+=1;mc[O_E32]+=2;mc[O_B1]+=1;mc[O_BR]+=1
       if (hi6&0xF)!=0 or (((hi6>>4)^(hi6>>5))&1)!=0:
        mc[O_E32]+=1;mc[O_BR]+=1
        continue
       if check_ev(EV_CLAW0+c_):aborted=True;break
       a1=(f_val+a0+u+ca1)&M32;t1_0=(a0-S0(d)-MAJ(d,i_,o))&M32;e0_r=(p+t1_0)&M32;t1_1=(a1-S0(a0)-MAJ(a0,d,i_))&M32;e1_r=(o+t1_1)&M32
       w_off=(-S0(a1)-MAJ(a1,a0,d)-j_-S1(e1_r)-CH(e1_r,e0_r,e)-K39[2])&M32;r_claw=(W17PUB-u-w_off)&M32;mc[O_B32]+=23;mc[O_A32]+=18
       for fam,nsib,k4q_wa,a2val_wa in tbl.sched[c_]:
        if done_cv or aborted:break
        mc[O_A16]+=1;mc[O_U16]+=1;mc[O_BR]+=1;om0,om1=s2_blk_filter_shared(k4q_wa,w_off,r_claw,K30_TAB[fam],nsib)
        for si in range(nsib):
         if done_cv or aborted:break
         k30=K30_TAB[fam][si];rx=(r_claw+k30)&M32;mc[O_A32]+=1
         for b14 in (0,1):
          if done_cv or aborted:break
          mask=om0[si] if b14==0 else om1[si];mc[O_B32]+=7;mc[O_E32]+=1;mc[O_BR]+=1
          if mask==0:continue
          for lm in range(8):
           if done_cv or aborted:break
           mw=(mask>>(32*lm))&M32;mc[O_E32]+=1;mc[O_BR]+=1
           while mw!=0:
            bp=(mw&-mw).bit_length()-1;mw&=mw-1;mc[O_Z32]+=1;mc[O_A32]+=1;mc[O_B32]+=1;lane2=(lm<<5)|bp
            if check_ev(EV_S2C):aborted=True;break
            a2_14=load_a2_14(a2val_wa,lane2);mc[O_A16]+=1;y14=(a2_14+w_off)&0x3FFF;y_=solve_y_lane(y14,rx,b14);kap_cand=((s0(y_)-y_)-r_claw)&M32
            mc[O_B32]+=2;mc[O_A32]+=3;mc[O_E32]+=1;mc[O_BR]+=1
            if (kap_cand&0x3FFFFFFF)!=k30:
             mc[O_E32]+=1;mc[O_BR]+=1
             continue
            if check_ev(EV_KAP):aborted=True;break
            ki=kap_cand>>30;a2=(y_-w_off)&M32;K_=(-kap_cand-s1(T_W[3]))&M32;w10=(K_-a2)&M32;mc[O_A32]+=6;mc[O_B32]+=4;mc[O_E32]+=1;mc[O_BR]+=1
            if not inF10(w10):
             mc[O_E32]+=1;mc[O_BR]+=1
             continue
            a3w=load256(A3TAB_BASE+(fam*3+si)*4+ki)
            for ai in range(8):
             mc[O_BR]+=1;a3=(a3w>>(32*ai))&M32;e11=(a3+K4_C11)&M32;t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;e10=(a2+t16)&M32
             mc[O_A32]+=4;mc[O_B32]+=11;mc[O_E32]+=2;mc[O_BR]+=2
             if ((e10^e11)&(1<<30))!=0:continue
             if ((MAJ(T_A[0],a3,a2)-CH(T_E[0],e11,e10))&M32)!=fib_cand:continue
             if check_ev(EV_F10):aborted=True;break
             e9=(a1+(T_A[1]-S0(T_A[0])-MAJ(T_A[0],a3,a2)))&M32;e8=(a0+(T_A[0]-S0(a3)-MAJ(a3,a2,a1)))&M32;w8=((T_E[0]-T_A[0])-e8-S1(e11)-CH(e11,e10,e9)-K39[8])&M32
             mc[O_A32]+=13;mc[O_B32]+=19;mc[O_E32]+=1;mc[O_BR]+=1
             if not inF8(w8):continue
             if check_ev(EV_GOOD):aborted=True;break
             mc[O_A32]+=420;mc[O_B32]+=580;mc[O_E32]+=32;mc[O_B1]+=7;mc[O_BR]+=25;mc[O_C39]+=2;ok_v,m0_v=verify_good_pair_full(cv,a0,a1,a2,a3)
             if not ok_v:m.verif_fail+=1
             else:
              m1_v=[(m0_v[i]+KD[i])&M32 for i in range(16)]
              if comp39(cv,m0_v)==comp39(cv,m1_v):s13_write_collision_sram(tbl.mem,b0,m0_v,m1_v)
              m.good_pairs.append((m0_v[8],m0_v[9],m0_v[10],m0_v[11]))
             done_cv=True
             break
            if done_cv or aborted:break
            mc[O_E32]+=1;mc[O_BR]+=1
       if done_cv or aborted:break
       mc[O_E32]+=1;mc[O_BR]+=1
     if done_cv or aborted:break
     mc[O_E32]+=1;mc[O_BR]+=1
  if aborted:break
  mc[O_BR]+=1
  if not m.oob_ok:
   m.cap_aborts+=1
   break
 mc[O_A128]+=N_EV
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
def smc_7car_replay(seed_str,n_part=16,m_tr=64,modes=(0,2),b8_basis=None):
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
 def wd_fn(st,u):
  w,W=st[4],st[5]
  return (s1(W[u-2])-s1(w[u-2])+W[u-7]-w[u-7]+KD[u-16]+s0(W[u-15])-s0(w[u-15]))&M32
 def r0_fn(st,i,a,e,A,E,dd):
  sa,se,sA,sE=st[0],st[1],st[2],st[3];x=(sa[i-4]+se[i-4]+S1(e)+CH(e,se[i-2],se[i-3]))&M32;p=(-sa[i-4]+S0(a)+MAJ(a,sa[i-2],sa[i-3]))&M32
  y=(sA[i-4]+sE[i-4]+S1(E)+CH(E,sE[i-2],sE[i-3]))&M32;r=(-sA[i-4]+S0(A)+MAJ(A,sA[i-2],sA[i-3]))&M32
  return p,x,(y-x+dd)&M32,r
 def c2_fn(st,t):
  i=t+4;dd=wd_fn(st,t);sa,se,sA,sE=st[0],st[1],st[2],st[3];a_,b_,c_,e_=r0_fn(st,i,sa[i-1],se[i-1],sA[i-1],sE[i-1],dd)
  return a_,(b_+K39[t])&M32,c_,(c_+e_-a_)&M32,dd,e_
 def s2_fn(st,t,x):
  a_,b_,c_,_,d_,e_=c2_fn(st,t);i=t+4;st[1][i]=x;st[4][t]=(x-b_)&M32;st[0][i]=(x+a_)&M32;st[3][i]=(x+c_)&M32;st[5][t]=(st[4][t]+d_)&M32;st[2][i]=(st[3][i]+e_)&M32
 def dk_fn(cm,cv,cd,D):
  e=1
  for b in range(32):
   h=0;f=(D>>b)&1;db=(cd>>b)&1;mb=(cm>>b)&1;vb=(cv>>b)&1
   for a in (0,1):
    if ((e>>a)&1) and (f^a)==db:
     for g in (0,1):
      if (not mb) or g==vb:h|=1<<((g&f)|(g&a)|(f&a))
   e=h
   if not e:return False
  return True
 def verify_coll(st,w8,w9,w10,w11):
  x=list(st[4]);x[8],x[9],x[10],x[11]=w8,w9,w10,w11
  for t in range(23,15,-1):x[t-16]=(x[t]-s1(x[t-2])-x[t-7]-s0(x[t-15]))&M32
  A=[0]*20;E=[0]*20
  for j in range(16,20):A[j]=st[0][j];E[j]=st[1][j]
  for r in range(15,-1,-1):
   t_=(A[r+4]-S0(A[r+3])-MAJ(A[r+3],A[r+2],A[r+1]))&M32;A[r]=(E[r+4]-t_)&M32;E[r]=(t_-S1(E[r+3])-CH(E[r+3],E[r+2],E[r+1])-K39[r]-x[r])&M32
  cv=[A[3],A[2],A[1],A[0],E[3],E[2],E[1],E[0]];m0=x[:16];m1=[(m0[i]+KD[i])&M32 for i in range(16)]
  return comp39(cv,m0)==comp39(cv,m1)
 base=([0]*28,[0]*28,[0]*28,[0]*28,[0]*24,[0]*24)
 for j in range(15,20):base[0][j],base[1][j],base[2][j],base[3][j]=ba[j],be[j],ca[j],ce[j]
 for j in range(16):base[4][j]=mx[j];base[5][j]=(mx[j]+KD[j])&M32
 s2_fn(base,16,PN0);s2_fn(base,17,PN1)
 samples = (512,1536,1536,64,256,4); out = {f"mode{m}": {"hits": 0, "vf": 0, "alive_cars": 0, "p": 0.0} for m in modes}
 for si,(_,cg,cn,co,e23m,e23v) in enumerate(CARRIER_SPECS):
  rng = random.Random(f"{seed_str}|c{si}"); o18 = cg & 0x7FFFFFFF; p18 = ((0xC0000000 ^ cg) >> 1) & cg & 0x7FFFFFFF
  o20=cn&0x7FFFFFFF;p20=((0xFCFF0000^cn)>>1)&cn&0x7FFFFFFF;o22=co&0x7FFFFFFF;p22=((0xC0000000^co)>>1)&co&0x7FFFFFFF
  cc={18:(o18,p18,cg),19:(0,0,0),20:(0,0,0),21:(0,0,0),22:(0,0,0),23:(0,0,0)}
  ec={
   18:(0x80839D01,0x00020000,0),
   19:(0x00080020,0x00080000,0x00080020),
   20:(o20,p20,cn),
   21:(0,0,0),
   22:(o22,p22,co),
   23:(e23m,e23v,0),
  };fbits={18:10,19:2,20:o20.bit_count(),21:0,22:o22.bit_count(),23:e23m.bit_count()}
  chk_a17=cg==0x40000000;cur=[tuple([list(arr) for arr in base]) for _ in range(n_part)];log2_w=0.0;dead=False
  for t in range(18,24):
   ns=samples[t-18];nx=t<23;ecm,ecv,ecd=ec[t];ccm,ccv,ccd=cc[t];m_free=(~ecm)&M32;pool=[]
   for pi in range(n_part):
    st=cur[pi];g_,rx_,d_,z_,B_,_=c2_fn(st,t)
    if B_:continue
    if t<22 and ((st[5][t-5]-st[4][t-5]+KD[t-14]+s0(st[5][t-13])-s0(st[4][t-13]))&M32)!=0:continue
    i_=t+4;sa,se,sA,sE=st[0],st[1],st[2],st[3]
    if nx:
     dd1=wd_fn(st,t+1);cd_=(sA[i_-3]+sE[i_-3]-sa[i_-3]-se[i_-3]+dd1)&M32;cn_=(sa[i_-3]-sA[i_-3])&M32
    for _ in range(ns):
     u=(rng.getrandbits(32)&m_free)|ecv;v=(u+d_)&M32
     if (u^v)!=ecd:continue
     p_=(u+g_)&M32
     if (p_&ccm)!=ccv:continue
     q_=(p_+z_)&M32
     if (p_^q_)!=ccd:continue
     if nx:
      du=(cd_+S1(v)+CH(v,sE[i_-1],sE[i_-2])-(S1(u)+CH(u,se[i_-1],se[i_-2])))&M32
      if ((du+S0(q_)+MAJ(q_,sA[i_-1],sA[i_-2])-(S0(p_)+MAJ(p_,sa[i_-1],sa[i_-2]))+cn_)&M32)!=0:continue
     if t==18:
      a17,e17=sa[21],se[21]
      if (((a17^p_)>>16)&1) or (((a17^p_)>>24)&1) or (((a17^p_)>>26)&1):continue
      if chk_a17 and (((a17^p_)>>30)&1):continue
      if (((e17^u)>>5)&1) or (((e17^u)>>19)&1):continue
      if ((p_>>10)^(a17>>21))&1:continue
      if (((p_>>7)^(p_>>19))&1)!=1 or (((p_>>9)^(p_>>18))&1)!=1:continue
     if nx:
      if dd1:continue
      p1,_,c1,r1=r0_fn(st,t+5,p_,u,q_,v,dd1)
      if not dk_fn(cc[t+1][0],cc[t+1][1],cc[t+1][2],(c1+r1-p1)&M32):continue
      if not dk_fn(ec[t+1][0],ec[t+1][1],ec[t+1][2],c1):continue
     pool.append((pi,u))
   if not pool:
    dead=True
    break
   log2_w+=math.log2(len(pool) / (n_part*ns))-fbits[t];nxt=[]
   for _ in range(n_part):
    pi,u=pool[rng.randrange(len(pool))];cp=tuple([list(arr) for arr in cur[pi]]);s2_fn(cp,t,u);nxt.append(cp)
   cur=nxt
  if dead:continue
  for mode in modes:
   mrng = random.Random(f"{seed_str}|c{si}|m{mode}"); rec = out[f"mode{mode}"]; rec["alive_cars"] += 1; hits = 0
   for pi in range(n_part):
    st=cur[pi]
    for _ in range(m_tr):
     w8=p8[mrng.randrange(len(p8))]|(mrng.getrandbits(32)&(~M8_MASK&M32))
     if mode==2:
      idx=mrng.getrandbits(11);A=0x7FFC0E07|((idx&63)<<3)|((idx>>6)<<13)
      if b8_basis is not None:
       B,fB=b8_basis;m19=mrng.getrandbits(19)
       for bi in range(19):
        if (m19>>bi)&1:B^=fB[bi]
      else:
       B=mrng.getrandbits(32)&~((1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27))
       if (((B>>2)^(B>>19))&1)!=1:B^=1<<2
       if (((B>>10)^(B>>31))&1)!=1:B^=1<<10
       if (((B>>1)^(B>>29))&1)!=0:B^=1<<1
      w9=(A-B)&M32
     else:w9=p9[mrng.randrange(len(p9))]|(mrng.getrandbits(32)&(~M9_MASK&M32))
     jw=list(st[4])+[0]*15;lw=list(st[5])+[0]*15;jw[8],jw[9]=w8,w9;lw[8],lw[9]=(w8+D8)&M32,(w9+D9)&M32;a0,b0,c0,d0=st[0][27],st[0][26],st[0][25],st[0][24]
     e0,f0,g0,h0=st[1][27],st[1][26],st[1][25],st[1][24];a1,b1,c1,d1=st[2][27],st[2][26],st[2][25],st[2][24];e1,f1,g1,h1=st[3][27],st[3][26],st[3][25],st[3][24]
     for t in range(24,39):
      jw[t]=(s1(jw[t-2])+jw[t-7]+s0(jw[t-15])+jw[t-16])&M32;lw[t]=(s1(lw[t-2])+lw[t-7]+s0(lw[t-15])+lw[t-16])&M32
      z0=(h0+S1(e0)+CH(e0,f0,g0)+K39[t]+jw[t])&M32;q0=(S0(a0)+MAJ(a0,b0,c0))&M32;h0,g0,f0,e0,d0,c0,b0,a0=g0,f0,e0,(d0+z0)&M32,c0,b0,a0,(z0+q0)&M32
      z1=(h1+S1(e1)+CH(e1,f1,g1)+K39[t]+lw[t])&M32;q1=(S0(a1)+MAJ(a1,b1,c1))&M32;h1,g1,f1,e1,d1,c1,b1,a1=g1,f1,e1,(d1+z1)&M32,c1,b1,a1,(z1+q1)&M32
     if ((a0^a1)|(b0^b1)|(c0^c1)|(d0^d1)|(e0^e1)|(f0^f1)|(g0^g1)|(h0^h1))==0:
      hits+=1
      if not verify_coll(st, w8, w9, mx[10], mx[11]): rec["vf"] += 1
   rec["hits"] += hits; rec["p"] += (hits / (n_part * m_tr)) * (2.0 ** log2_w)
 for m in modes: rec = out[f"mode{m}"]; rec["log2_tail"] = round(math.log2(rec["p"]), 5) if rec["p"] > 0 else -999.0
 return out
EV_LOOSE=(1<<22,1<<19,1<<16,1<<21,1<<22,1<<15,1<<15,1<<15,1<<20,1<<17,1<<12,1<<8)
H_CAP_P0A=1<<75
H_CAP_P4=105160704
AUX_CAP_P0A=1<<78
AUX_CAP_P0B=1<<50
AUX_CAP_P13=1<<36
AUX_CAP_P4=7000000000000
AUX_CAP_OUT=1024
SCHED_BASE=30376
SCR_BASE=30379
def _rd(mem,wa):return mem[wa if 0<=wa<MEM_WORDS else 0]
def _wr(mem,wa,val):
 if 0<=wa<MEM_WORDS:mem[wa]=val&M256
def _rd32(mem,base,i):return (_rd(mem,base+(i>>3))>>((i&7)<<5))&M32
def _wr32(mem,base,i,v):
 wa=base+(i>>3);sh=(i&7)<<5;_wr(mem,wa,(_rd(mem,wa)&~(M32<<sh))|((v&M32)<<sh))
def _rd64(mem,base,i):return (_rd(mem,base+(i>>2))>>((i&3)<<6))&0xFFFFFFFFFFFFFFFF
def _wr64(mem,base,i,v):
 wa=base+(i>>2);sh=(i&3)<<6;_wr(mem,wa,(_rd(mem,wa)&~(0xFFFFFFFFFFFFFFFF<<sh))|((v&0xFFFFFFFFFFFFFFFF)<<sh))
def _rd16(mem,base,i):return (_rd(mem,base+(i>>4))>>((i&15)<<4))&0xFFFF
def _wr16(mem,base,i,v):
 wa=base+(i>>4);sh=(i&15)<<4;_wr(mem,wa,(_rd(mem,wa)&~(0xFFFF<<sh))|((v&0xFFFF)<<sh))
def _parity32(x):
 t=x&M32;t^=t>>16;t^=t>>8;t^=t>>4;t^=t>>2;t^=t>>1
 return t&1
def _comp39_sram(mem,cv_wa,m_wa,w_wa,out_wa):
 for i in range(16):_wr32(mem,w_wa,i,_rd32(mem,m_wa,i))
 for i in range(16,39):
  _wr32(mem,w_wa,i,(_rd32(mem,w_wa,i-16)+s0(_rd32(mem,w_wa,i-15))+_rd32(mem,w_wa,i-7)+s1(_rd32(mem,w_wa,i-2)))&M32)
 a=_rd32(mem,cv_wa,0);b=_rd32(mem,cv_wa,1);c=_rd32(mem,cv_wa,2);d=_rd32(mem,cv_wa,3)
 e=_rd32(mem,cv_wa,4);f=_rd32(mem,cv_wa,5);g=_rd32(mem,cv_wa,6);h=_rd32(mem,cv_wa,7)
 for r in range(39):
  t1=(h+S1(e)+CH(e,f,g)+K39[r]+_rd32(mem,w_wa,r))&M32;t2=(S0(a)+MAJ(a,b,c))&M32;h=g;g=f;f=e;e=(d+t1)&M32;d=c;c=b;b=a;a=(t1+t2)&M32
 _wr(mem,out_wa,((a+_rd32(mem,cv_wa,0))&M32)|(((b+_rd32(mem,cv_wa,1))&M32)<<32)|(((c+_rd32(mem,cv_wa,2))&M32)<<64)|(((d+_rd32(mem,cv_wa,3))&M32)<<96)|(((e+_rd32(mem,cv_wa,4))&M32)<<128)|(((f+_rd32(mem,cv_wa,5))&M32)<<160)|(((g+_rd32(mem,cv_wa,6))&M32)<<192)|(((h+_rd32(mem,cv_wa,7))&M32)<<224))
def _xstep(a,b,c,d):
 t=(a^((a<<11)&M32))&M32
 return b,c,d,(d^(d>>19)^t^(t>>8))&M32
def stage0a_sfs_search_sram(mem,max_pairs=0,h_cap=H_CAP_P0A,aux_cap=AUX_CAP_P0A):
 h_cnt=0;aux=0;xs0=0x243F6A88;xs1=0x85A308D3;xs2=0x13198A2E;xs3=0x03707344
 if aux+4096>aux_cap:return 0,h_cnt,aux
 for j in range(4):_wr32(mem,0,8+j,T_A[j]);_wr32(mem,6,8+j,T_A[j]);_wr32(mem,3,12+j,T_E[j])
 for j in range(4):
  t1=(_rd32(mem,3,12+j)-_rd32(mem,0,8+j))&M32;a1=_rd32(mem,0,11+j);_wr32(mem,0,12+j,(t1+S0(a1)+MAJ(a1,_rd32(mem,0,10+j),_rd32(mem,0,9+j)))&M32)
 _wr32(mem,3,11,EB1);_wr32(mem,9,11,EB1);_wr32(mem,3,10,EB1);_wr32(mem,9,10,EB1);_wr32(mem,3,9,0);_wr32(mem,9,9,0)
 for j in range(4):
  b1=_rd32(mem,3,11+j);c1=_rd32(mem,9,11+j);a1=_rd32(mem,6,11+j)
  dt1=(S1(c1)-S1(b1)+CH(c1,_rd32(mem,9,10+j),_rd32(mem,9,9+j))-CH(b1,_rd32(mem,3,10+j),_rd32(mem,3,9+j))+KD[8+j])&M32
  tm=(_rd32(mem,3,12+j)-_rd32(mem,0,8+j)+dt1)&M32;_wr32(mem,9,12+j,(_rd32(mem,6,8+j)+tm)&M32)
  _wr32(mem,6,12+j,(tm+S0(a1)+MAJ(a1,_rd32(mem,6,10+j),_rd32(mem,6,9+j)))&M32)
 for j in range(6):
  rr=12+j;w0=T_W[j] if j<4 else (G16 if j==4 else W17PUB);dw=KD[rr] if j<4 else (D9 if j==4 else D10)
  for ba_b,be_b,wj in ((0,3,w0),(6,9,(w0+dw)&M32)):
   a3=_rd32(mem,ba_b,rr+3);e3=_rd32(mem,be_b,rr+3);t1=(_rd32(mem,be_b,rr)+S1(e3)+CH(e3,_rd32(mem,be_b,rr+2),_rd32(mem,be_b,rr+1))+K39[rr]+wj)&M32
   t2=(S0(a3)+MAJ(a3,_rd32(mem,ba_b,rr+2),_rd32(mem,ba_b,rr+1)))&M32;_wr32(mem,be_b,rr+4,(_rd32(mem,ba_b,rr)+t1)&M32);_wr32(mem,ba_b,rr+4,(t1+t2)&M32)
 aux+=4096;t11=(_rd32(mem,0,15)-S0(_rd32(mem,0,14))-MAJ(_rd32(mem,0,14),_rd32(mem,0,13),_rd32(mem,0,12)))&M32
 bw11=(t11-S1(_rd32(mem,3,14))-CH(_rd32(mem,3,14),_rd32(mem,3,13),_rd32(mem,3,12))-K39[11])&M32
 while True:
  if aux+128>aux_cap:return 0,h_cnt,aux
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);e11=(xs3&(~R2&M32))|(EB1&R2);w11=(bw11-e11)&M32;aux+=128
  if inF11(w11):break
 t10=(_rd32(mem,0,14)-S0(_rd32(mem,0,13))-MAJ(_rd32(mem,0,13),_rd32(mem,0,12),_rd32(mem,0,11)))&M32
 bw10=(t10-S1(_rd32(mem,3,13))-CH(_rd32(mem,3,13),_rd32(mem,3,12),e11)-K39[10])&M32
 while True:
  if aux+128>aux_cap:return 0,h_cnt,aux
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);e10=(xs3&~(1<<30))|(e11&(1<<30));w10=(bw10-e10)&M32;aux+=128
  if inF10(w10):break
 while True:
  if aux+128>aux_cap:return 0,h_cnt,aux
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);w8=xs3;aux+=128
  if inF8(w8):break
 ba18=_rd32(mem,0,18);be18=_rd32(mem,3,18);ba19=_rd32(mem,0,19);be19=_rd32(mem,3,19)
 ba20=_rd32(mem,0,20);be20=_rd32(mem,3,20);a17=_rd32(mem,0,21);e17=_rd32(mem,3,21);ca18=_rd32(mem,6,18);ca19=_rd32(mem,6,19);ce19=_rd32(mem,9,19)
 ca20=_rd32(mem,6,20);ce20=_rd32(mem,9,20);ca21=_rd32(mem,6,21);ce21=_rd32(mem,9,21);rx18=(ba18+be18+S1(e17)+CH(e17,be20,be19)+K39[18])&M32
 g18=(-ba18+S0(a17)+MAJ(a17,ba20,ba19))&M32;z18=(-ca18+S0(ca21)+MAJ(ca21,ca20,ca19)-g18)&M32
 cd19=(ca19+ce19-ba19-be19)&M32;cn19=(ba19-ca19)&M32;m_free=(~0x80839D01)&M32;pairs=0
 while True:
  if max_pairs>0 and pairs>=max_pairs:return 0,h_cnt,aux
  if aux+128>aux_cap:return 0,h_cnt,aux
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);aux+=128;u=(xs3&m_free)|0x00020000;p_=(u+g18)&M32
  if (p_&0x40000000)!=0x40000000:continue
  q_=(p_+z18)&M32
  if (p_^q_)!=0x40000000:continue
  if (((a17^p_)>>16)&1) or (((a17^p_)>>24)&1) or (((a17^p_)>>26)&1) or (((a17^p_)>>30)&1):continue
  if (((e17^u)>>5)&1) or (((e17^u)>>19)&1) or (((p_>>10)^(a17>>21))&1):continue
  if (((p_>>7)^(p_>>19))&1)!=1 or (((p_>>9)^(p_>>18))&1)!=1:continue
  du=(cd19+CH(u,ce21,ce20)-CH(u,e17,be20))&M32
  if ((du+S0(q_)+MAJ(q_,ca21,ca20)-(S0(p_)+MAJ(p_,a17,ba20))+cn19)&M32)!=0:continue
  if h_cnt+2>h_cap or aux+4096>aux_cap:return 0,h_cnt,aux
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);a_i=xs3&0x7FF;A9=0x7FFC0E07|((a_i&63)<<3)|((a_i>>6)<<13)
  xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);B9=xs3&~((1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27))
  if (((B9>>2)^(B9>>19))&1)!=1:B9^=1<<2
  if (((B9>>10)^(B9>>31))&1)!=1:B9^=1<<10
  if (((B9>>1)^(B9>>29))&1)!=0:B9^=1<<1
  _wr32(mem,12,8,w8);_wr32(mem,12,9,(A9-B9)&M32);_wr32(mem,12,10,w10);_wr32(mem,12,11,w11)
  for j in range(4):_wr32(mem,12,12+j,T_W[j])
  _wr32(mem,12,16,G16);_wr32(mem,12,17,W17PUB);_wr32(mem,12,18,(u-rx18)&M32)
  for j in range(19,24):xs0,xs1,xs2,xs3=_xstep(xs0,xs1,xs2,xs3);_wr32(mem,12,j,xs3)
  for t in range(23,15,-1):_wr32(mem,12,t-16,(_rd32(mem,12,t)-s1(_rd32(mem,12,t-2))-_rd32(mem,12,t-7)-s0(_rd32(mem,12,t-15)))&M32)
  for j in range(16,20):_wr32(mem,15,j,_rd32(mem,0,j));_wr32(mem,18,j,_rd32(mem,3,j))
  for rr in range(15,-1,-1):
   a3=_rd32(mem,15,rr+3);e3=_rd32(mem,18,rr+3);t_=(_rd32(mem,15,rr+4)-S0(a3)-MAJ(a3,_rd32(mem,15,rr+2),_rd32(mem,15,rr+1)))&M32
   _wr32(mem,15,rr,(_rd32(mem,18,rr+4)-t_)&M32);_wr32(mem,18,rr,(t_-S1(e3)-CH(e3,_rd32(mem,18,rr+2),_rd32(mem,18,rr+1))-K39[rr]-_rd32(mem,12,rr))&M32)
  for j in range(4):_wr32(mem,30379,j,_rd32(mem,15,3-j));_wr32(mem,30379,4+j,_rd32(mem,18,3-j))
  for j in range(16):mj=_rd32(mem,12,j);_wr32(mem,30380,j,mj);_wr32(mem,30382,j,(mj+KD[j])&M32)
  _comp39_sram(mem,30379,30380,30384,30389);_comp39_sram(mem,30379,30382,30384,30390);h_cnt+=2;aux+=4096;pairs+=1
  if _rd(mem,30389)==_rd(mem,30390):return 1,h_cnt,aux
def stage0b_id351_derive_sram(mem,a3_start=0,max_a3=1<<24,aux_cap=AUX_CAP_P0B):
 aux=512;_wr(mem,18818,0);_wr(mem,18819,0);_wr(mem,18820,0);_wr(mem,30397,0);_wr(mem,30398,0)
 for f in range(4):
  f3=(f<<1)+f
  for s in range(3):_wr32(mem,30397,f3+s,K30_TAB[f][s])
 k4c11=(T_A[3]-S0(T_A[2])-MAJ(T_A[2],T_A[1],T_A[0]))&M32;k4ca10=(T_A[2]-S0(T_A[1]))&M32;k4w11c=(T_E[3]-T_A[3]-k4c11-S1(T_E[2])-CH(T_E[2],T_E[1],T_E[0])-K39[11])&M32
 cc17=(s1(T_W[3])+T_E[2]-T_A[2]-S1(T_E[1])-K39[10])&M32;_wr(mem,30379,k4c11|(k4ca10<<32)|(k4w11c<<64)|(cc17<<96));eb1_r2=EB1&R2;nf=0
 for b in range(32):
  if not ((R2>>b)&1):_wr16(mem,30380,nf,b);nf+=1
  aux+=32
 valid_cnt=0;k30_hits=0;i=a3_start;end_i=a3_start+max_a3
 while i<end_i:
  if aux+1024>aux_cap:return valid_cnt,k30_hits,aux
  e11=eb1_r2
  for j in range(24):
   if (i>>j)&1:e11|=1<<_rd16(mem,30380,j)
  a3=(e11-k4c11)&M32
  if inF11((k4w11c-a3)&M32):
   t16=(k4ca10-MAJ(T_A[1],T_A[0],a3))&M32;kap=(t16-(cc17-CH(T_E[1],T_E[0],e11)))&M32;k30=kap&0x3FFFFFFF;ki=kap>>30;valid_cnt+=1
   for f in range(4):
    f3=(f<<1)+f
    for s in range(3):
     if k30==_rd32(mem,30397,f3+s):
      sl=((f3+s)<<2)+ki;_wr16(mem,18818,sl,_rd16(mem,18818,sl)+1);k30_hits+=1
  aux+=1024;i+=1
 _wr(mem,30390,valid_cnt);aux+=32
 return valid_cnt,k30_hits,aux
def _step_1cls_sram(s,i,v,x,K_,t16,a3,E11,fib):
 cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6);cy=v&1;bw=(v>>1)&1;b10=(v>>2)&1;g=s-1;cp0=cp1=cp2=cp3=cp4=cp5=0;k=0
 for j in range(6):
  if ((cap_c[j]>>s)&1) and cap_a[j]<i<=cap_b[j]:
   b_=(v>>(3+k))&1;k+=1
   if j==0:cp0=b_
   elif j==1:cp1=b_
   elif j==2:cp2=b_
   elif j==3:cp3=b_
   elif j==4:cp4=b_
   else:cp5=b_
 kb=(K_>>i)&1;tb=(t16>>i)&1;ab=(a3>>i)&1;eb=(E11>>i)&1;Y=tb^x^cy;mj=(ab|x) if ((T_A[0]>>i)&1) else (ab&x);ch=eb if ((T_E[0]>>i)&1) else Y
 if not (1^mj^ch^bw^((fib>>i)&1)):return -1
 W=kb^x^b10
 for j in range(6):
  if ((cap_c[j]>>s)&1) and cap_b[j]==i:
   c_=cp0 if j==0 else (cp1 if j==1 else (cp2 if j==2 else (cp3 if j==3 else (cp4 if j==4 else cp5))))
   want=(1^c_) if (j==0 or j==1) else (c_ if j==2 else ((c_^g) if (j==3 or j==4) else (1^c_^g)))
   if W!=want:return -1
 if i==30 and (W!=(0 if s else 1) or (Y^eb)!=0):return -1
 if i==31 and s and W!=(1 if g else 0):return -1
 nv=((x&cy)|((x|cy)&tb))|((((1^mj)&ch)|((1^mj^ch)&bw))<<1)|(((x&b10)|((x|b10)&(1^kb)))<<2);k=0
 for j in range(6):
  if ((cap_c[j]>>s)&1) and cap_a[j]<i+1<=cap_b[j]:
   c_=W if cap_a[j]==i else (cp0 if j==0 else (cp1 if j==1 else (cp2 if j==2 else (cp3 if j==3 else (cp4 if j==4 else cp5)))));nv|=c_<<(3+k);k+=1
 return nv
def _lv_cnt(s,i):
 cap_a=(2,9,15,3,10,16);cap_b=(13,26,19,14,27,20);cap_c=(7,7,7,6,6,6);c=0
 for j in range(6):
  if ((cap_c[j]>>s)&1) and cap_a[j]<i<=cap_b[j]:c+=1
 return c
def stage123_build_tables_sram(mem,p1_lim=1<<24,p2_start=0,p2_lim=1<<24,p3_a3_lim=1152,aux_cap=AUX_CAP_P13,keep_a3tab=0):
 aux=0
 for w in range(30397):
  if aux+16>aux_cap:return 0,0,aux
  if keep_a3tab and A3TAB_BASE<=w<T5BC_BASE:
   aux+=16;continue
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
   if not ((R2>>b)&1):_wr16(mem,18816,nf,b);nf+=1
   aux+=32
  i=p2_start;end_i=p2_start+p2_lim
  while i<end_i:
   if aux+1024>aux_cap:return 0,p2_found,aux
   e11=eb1_r2
   for j in range(24):
    if (i>>j)&1:e11|=1<<_rd16(mem,18816,j)
   a3=(e11-K4_C11)&M32
   if inF11((K4_W11C-a3)&M32):
    t16=(K4_CA10-MAJ(T_A[1],T_A[0],a3))&M32;kap=(t16-(C_C17-CH(T_E[1],T_E[0],e11)))&M32;k30=kap&0x3FFFFFFF;ki=kap>>30
    for f in range(4):
     f3=(f<<1)+f
     for s in range(3):
      if k30==_rd32(mem,30397,f3+s):
       sl=((f3+s)<<2)+ki;cnt=_rd16(mem,18818,sl)
       if cnt<8:
        _wr32(mem,A3TAB_BASE+sl,cnt,a3);_wr16(mem,18818,sl,cnt+1);p2_found+=1
   aux+=1024;i+=1
 k4q_wa=K4Q_BASE;a2v_wa=A2VAL_BASE;done_a3=0;s1_tw3=s1(T_W[3])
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
     kap=_rd32(mem,30397,f3+s_idx)|(ki<<30);K_=(-kap-s1_tw3)&M32;a3w=_rd(mem,A3TAB_BASE+((f3+s_idx)<<2)+ki)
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
         for x in (0,1):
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
         for x in (0,1):
          nv=_step_1cls_sram(cls,bi,cv_,x,K_,t16,a3,e11,fib)
          if nv>=0 and nn<4096:_wr32(mem,17280,nn,((ca_|(x<<bi))<<16)|nv);nn+=1
        for k_ in range(nn):_wr32(mem,16768,k_,_rd32(mem,17280,k_))
        aux+=cost_n;nc=nn
       cost_c=nc<<7
       if aux+cost_c>aux_cap:return 0,p2_found,aux
       for k_ in range(nc):
        pk=_rd32(mem,16768,k_);av=pk>>16;bwv=_rd64(mem,16640,pk&0xFFFF);_wr64(mem,ws_base,av,_rd64(mem,ws_base,av)+bwv);_wr64(mem,0,av,_rd64(mem,0,av)+bwv)
       aux+=cost_c
      done_a3+=1
   if ran_fam:
    blk=0
    while blk<16 and k4q_wa+14<=A2VAL_BASE and a2v_wa+16<=A3TAB_BASE:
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
     nsib=3 if (es1>=1800000 and es2>=1600000) else (2 if es1>=1800000 else 1);_wr32(mem,SCHED_BASE+c_idx,nsched_c,f|(nsib<<4)|(k4q_wa<<8)|((a2v_wa-A2VAL_BASE)<<23))
     nsched_c+=1;a2_0=_rd16(mem,17792,0)
     for lane in range(256):
      if aux+512>aux_cap:return 0,p2_found,aux
      a2v=_rd16(mem,17792,lane) if lane<n_got else a2_0
      for bit in range(14):
       if (a2v>>bit)&1:_wr(mem,k4q_wa+bit,_rd(mem,k4q_wa+bit)|(1<<lane))
      _wr16(mem,a2v_wa,lane,a2v);aux+=512
     k4q_wa+=14;a2v_wa+=16;blk+=1
 for w in range(K4Q_BASE):
  if aux+16>aux_cap:return 0,p2_found,aux
  mem[w]=0;aux+=16
 if aux+524288>aux_cap:return 0,p2_found,aux
 for tag in range(32):
  bc=0
  for s in range(23):
   s11=(s<<3)+(s<<1)+s
   for b in range(5):
    if (tag>>b)&1:bc|=1<<(6+b+s11)
    aux+=8
  _wr(mem,T5BC_BASE+tag,bc);aux+=16
 for r in range(32):_wr64(mem,30379,r,1<<(32+r))
 for c in range(32):
  v=s0(1<<c)
  for r in range(32):
   if (v>>r)&1:_wr64(mem,30379,r,_rd64(mem,30379,r)|(1<<c))
   aux+=16
 for col in range(32):
  piv=col
  while not ((_rd64(mem,30379,piv)>>col)&1):piv+=1;aux+=16
  t_=_rd64(mem,30379,col);_wr64(mem,30379,col,_rd64(mem,30379,piv));_wr64(mem,30379,piv,t_);pc=_rd64(mem,30379,col)
  for r in range(32):
   if r!=col and ((_rd64(mem,30379,r)>>col)&1):_wr64(mem,30379,r,_rd64(mem,30379,r)^pc)
   aux+=24
 for r in range(32):_wr32(mem,30387,r,_rd64(mem,30379,r)>>32)
 fx=(1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27)|(1<<2)|(1<<10)|(1<<1);B=(1<<2)|(1<<10);u=0
 for r in range(32):
  if _parity32(B&_rd32(mem,30387,r)):u|=1<<r
  aux+=24
 bi_=0
 for b in range(32):
  if not ((fx>>b)&1):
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
  if idx>0:
   bit=((g^pg)&-(g^pg)).bit_length()-1;B^=_rd32(mem,30391,bit);u^=_rd32(mem,30394,bit)
  pg=g;G=(B-u)&M32;aux+=64
  if (G&31)==0:
   car=G^u^B;seed6=(((car>>9)&1)|(((car>>12)&1)<<1)|(((car>>18)&1)<<2)|(((car>>22)&1)<<3)|(((u>>10)&1)<<4)|(((u>>22)&1)<<5))
   d26=(G>>5)&0x1FFFFF;hi=d26>>10;t_=hi+(hi<<1);q=((t_<<6)+t_)>>12;q21=(q<<4)+(q<<2)+q
   if hi-q21>=21:q+=1;q21+=21
   r_=hi-q21;buck=(r_<<10)|(d26&1023);uw=_rd(mem,UTAB_BASE+buck);sc=0
   while sc<23 and ((uw>>(((sc<<3)+(sc<<1)+sc)+6))&31)!=0:sc+=1
   if sc<23:
    t31=(q>>5)+(q&31)
    if t31>=31:t31-=31
    ent=((t31+1)<<6)|seed6;_wr(mem,UTAB_BASE+buck,uw|(ent<<((sc<<3)+(sc<<1)+sc)));_wr(mem,BM1_BASE+(d26>>8),_rd(mem,BM1_BASE+(d26>>8))|(1<<(d26&255)));packed+=1
   aux+=512
  idx+=1
 return packed,p2_found,aux
def stage4_dev_cal_sram(tbl,n_dev=128,w_cv=24576,h_cap=H_CAP_P4,aux_cap=AUX_CAP_P4):
 mem=tbl.mem;h_cnt=0;aux=64;_wr(mem,30379,0);_wr(mem,30380,0);w=0
 while w<n_dev:
  if h_cnt+w_cv+(EV_LOOSE[EV_GOOD]<<1)>h_cap or aux+1800000000>aux_cap:break
  m=run_window_py(tbl,w,w_cv,EV_LOOSE);h_cnt+=m.c[O_C39]
  for k in range(N_OPS):
   if k!=O_C39:aux+=m.c[k]
  for k in range(N_EV):
   cur_m=_rd32(mem,30379,k)
   if m.ev[k]>cur_m:_wr32(mem,30379,k,m.ev[k])
   aux+=32
  w+=1
 caps_ok=1
 for k in range(N_EV):
  if _rd32(mem,30379,k)>=EV_WIN[k]:caps_ok=0
  _wr32(mem,30391,k,EV_WIN[k]);aux+=32
 return h_cnt,aux,caps_ok
def s13_write_collision_sram(mem,b0,m0,m1,aux_cap=AUX_CAP_OUT):
 aux=0;wa=30392
 for blk in (b0,m0,b0,m1):
  for half in (0,8):
   if aux+96>aux_cap:return aux
   word=0
   for j in range(8):word|=(blk[half+j]&M32)<<(224-(j<<5))
   _wr(mem,wa,word);wa+=1;aux+=96
 return aux
def run_algebra(req):
 tbl=DC3Tables();m0_sfs=[(M_PUB[i]-KD[i])&M32 for i in range(16)];sfs_ok=int(comp39(CV_PUB,m0_sfs)==comp39(CV_PUB,M_PUB));disjoint_pairs=0
 for a in range(7):
  for b in range(a+1,7):
   if CARRIER_SPECS[a][1:4]!=CARRIER_SPECS[b][1:4]:disjoint_pairs+=1
 assert sfs_ok==1 and disjoint_pairs==21
 assert tbl.packed==470371 and sum([len(s) for s in tbl.sched])==20
 trials=[]
 for t in req["trials"]:
  idx = t["trial"]; obs = None
  if idx==0:
   rng = random.Random(f"alg|{t['seed']}"); f9_ok = 0
   for _ in range(4096):
    a_idx=rng.getrandbits(11);A=0x7FFC0E07|((a_idx&63)<<3)|((a_idx>>6)<<13);B=rng.getrandbits(32)&~((1<<9)|(1<<12)|(1<<18)|(1<<23)|(1<<27))
    if (((B>>2)^(B>>19))&1)!=1:B^=1<<2
    if (((B>>10)^(B>>31))&1)!=1:B^=1<<10
    if (((B>>1)^(B>>29))&1)!=0:B^=1<<1
    if inF9((A-B)&M32):f9_ok+=1
   rec_ok=0
   for _ in range(4096):
    ent=tbl.b8_entries[rng.randrange(len(tbl.b8_entries))];d26=(ent>>6)&0x1FFFFF;seed6=ent&63;u=rec_u6_bp(d26<<5,seed6)
    if (((s0(u)-u)&0x03FFFFFF)==(d26<<5)):rec_ok+=1
   swar_ok=0
   for _ in range(1024):
    buck=rng.randrange(21504);tag5=1+rng.randrange(31);uw=tbl.mem[UTAB_BASE+buck]
    tbc=tbl.mem[T5BC_BASE+tag5];diff=(uw^tbc)&tbl.swar_tag5_mask;diff|=diff>>1;diff|=diff>>2;diff|=diff>>4;hm=(diff^M256)&tbl.swar_bit6_mask;got=0;exp=0
    for s in range(23):
     if (hm>>(6+11*s))&1:got|=1<<s
     if ((uw>>(11*s+6))&31)==tag5:exp|=1<<s
    if got==exp:swar_ok+=1
   assert f9_ok==4096 and rec_ok==4096 and swar_ok==1024
   sram_buf=[0]*MEM_WORDS
   for j in range(8):_wr32(sram_buf,30379,j,CV_PUB[j])
   for j in range(16):_wr32(sram_buf,30380,j,m0_sfs[j]);_wr32(sram_buf,30382,j,M_PUB[j])
   _comp39_sram(sram_buf,30379,30380,30384,30389);_comp39_sram(sram_buf,30379,30382,30384,30390);sfs_sram_ok=int(_rd(sram_buf,30389)==_rd(sram_buf,30390))
   _,p0a_h,p0a_aux=stage0a_sfs_search_sram(sram_buf,max_pairs=1,h_cap=H_CAP_P0A,aux_cap=AUX_CAP_P0A)
   p0a_cv=[_rd32(sram_buf,30379,j) for j in range(8)];p0a_m0=[_rd32(sram_buf,30380,j) for j in range(16)];p0a_m1=[_rd32(sram_buf,30382,j) for j in range(16)]
   fa=[0]*23;fe=[0]*23;fA=[0]*23;fE=[0]*23
   for j in range(4):fa[j]=fA[j]=p0a_cv[3-j];fe[j]=fE[j]=p0a_cv[7-j]
   wm0=list(p0a_m0)+[0]*3;wm1=list(p0a_m1)+[0]*3
   for tt in range(16,19):
    wm0[tt]=(s1(wm0[tt-2])+wm0[tt-7]+s0(wm0[tt-15])+wm0[tt-16])&M32;wm1[tt]=(s1(wm1[tt-2])+wm1[tt-7]+s0(wm1[tt-15])+wm1[tt-16])&M32
   for rr in range(19):
    t1=(fe[rr]+S1(fe[rr+3])+CH(fe[rr+3],fe[rr+2],fe[rr+1])+K39[rr]+wm0[rr])&M32;t2=(S0(fa[rr+3])+MAJ(fa[rr+3],fa[rr+2],fa[rr+1]))&M32
    fe[rr+4]=(fa[rr]+t1)&M32;fa[rr+4]=(t1+t2)&M32
    t1=(fE[rr]+S1(fE[rr+3])+CH(fE[rr+3],fE[rr+2],fE[rr+1])+K39[rr]+wm1[rr])&M32;t2=(S0(fA[rr+3])+MAJ(fA[rr+3],fA[rr+2],fA[rr+1]))&M32
    fE[rr+4]=(fA[rr]+t1)&M32;fA[rr+4]=(t1+t2)&M32
   p0a_diff_ok=int(fa[8:12]==list(T_A) and fe[12:16]==list(T_E) and wm0[16]==G16 and wm0[17]==W17PUB and ((fA[20]-fa[20])&M32)==0xFCFF0000 and ((fE[20]-fe[20])&M32)==0x100 and fA[21]==fa[21] and ((fE[21]-fe[21])&M32)==0x807D6401 and (fa[22]^fA[22])==0x40000000 and fe[22]==fE[22] and inF8(p0a_m0[8]) and inF9(p0a_m0[9]) and inF10(p0a_m0[10]) and inF11(p0a_m0[11]))
   p0b_cnt,p0b_k30,p0b_aux=stage0b_id351_derive_sram(sram_buf,a3_start=1580340,max_a3=256,aux_cap=1<<22)
   _,p2_hits,p2_aux=stage123_build_tables_sram(sram_buf,p1_lim=0,p2_start=1580340,p2_lim=256,p3_a3_lim=0,aux_cap=1<<24,keep_a3tab=0)
   for sl in range(48):sram_buf[A3TAB_BASE+sl]=tbl.mem[A3TAB_BASE+sl]
   p13_pk,_,p13_aux=stage123_build_tables_sram(sram_buf,p1_lim=2048,p2_lim=0,p3_a3_lim=96,aux_cap=AUX_CAP_P13,keep_a3tab=1)
   sched_ok=all([_rd32(sram_buf,SCHED_BASE,bi)==(tbl.sched[0][bi][0]|(tbl.sched[0][bi][1]<<4)|(tbl.sched[0][bi][2]<<8)|((tbl.sched[0][bi][3]-A2VAL_BASE)<<23)) for bi in range(3)])
   p3_k4q_ok=int(sched_ok and all([sram_buf[K4Q_BASE+b]==tbl.mem[K4Q_BASE+b] for b in range(42)]) and all([sram_buf[A2VAL_BASE+w]==tbl.mem[A2VAL_BASE+w] for w in range(48)]))
   p1_match=0
   for e_i in range(p13_pk):
    ent=tbl.b8_entries[e_i];d26=(ent>>6)&0x1FFFFF;hi=d26>>10;q=hi//21;bk=((hi-21*q)<<10)|(d26&1023);tg=(((q%31)+1)<<6)|(ent&63);uw=sram_buf[UTAB_BASE+bk]
    if ((sram_buf[BM1_BASE+(d26>>8)]>>(d26&255))&1) and any([((uw>>(11*s))&0x7FF)==tg for s in range(23)]):p1_match+=1
   p4_h,p4_aux,p4_ok=stage4_dev_cal_sram(tbl,n_dev=1,w_cv=8,h_cap=H_CAP_P4,aux_cap=AUX_CAP_P4)
   s13_aux=s13_write_collision_sram(sram_buf,[0]*16,m0_sfs,list(M_PUB),aux_cap=AUX_CAP_OUT)
   cv_w0=comp39(IV,[0,0,0,0x39DC3003,0,0]+[0]*10);cv_w64=comp39(IV,[0,0,0,0x39DC3003,1,0]+[0]*10);cv_r1=comp39(IV,[0,0,0,0x39DC3003,0,1]+[0]*10)
   assert sfs_sram_ok==1 and p0a_h==2 and p0a_diff_ok==1 and p0a_aux<=AUX_CAP_P0A and p0b_cnt>=4 and p0b_k30>=4 and p2_hits>=4 and p3_k4q_ok==1 and p1_match==p13_pk and sram_buf[T5BC_BASE+1]==tbl.mem[T5BC_BASE+1] and sram_buf[T5BC_BASE+31]==tbl.mem[T5BC_BASE+31] and p4_ok==1 and p4_h>=8 and p4_aux<=AUX_CAP_P4 and s13_aux<=AUX_CAP_OUT and cv_w0!=cv_w64 and cv_w0!=cv_r1
   obs={"sfs_collision":sfs_ok,"sfs_sram_ok":sfs_sram_ok,"p0a_diff_ok":p0a_diff_ok,"disjoint_pairs_21":disjoint_pairs,"packed_utab":tbl.packed,"mem_bytes":MEM_WORDS*32,"f9_checked_4096":f9_ok,"rec_u6_checked_4096":rec_ok,"swar_checked_1024":swar_ok,"p0b_k30_hits":p0b_k30,"p2_a3_hits":p2_hits,"p3_k4q_match":p3_k4q_ok,"p1_utab_match":p1_match,"p13_aux_bounded":p13_aux,"p4_caps_ok":p4_ok,"s13_aux":s13_aux}
  trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None} | ({"observations": obs} if obs else {}))
 return trials
C_REF_EV=(65522,8077,489,40129,63458,436,473,465,18884,1357,29,1)
C_REF_OPS=(
 15544288,260024,196566,700760,611874,691500,63458,1424351,584425,158005,200344,147864,1529843,126916,158005,158005,12,24,3209136,2541232,1026,
)
def run_parity(req):
 tbl=DC3Tables();trials=[]
 for t in req["trials"]:
  idx = t["trial"]; obs = None
  if idx==0:
   m=run_window_py(tbl,10000,1024,EV_WIN);ub=thm41_window_bound(1024,m.ev);viol=sum([1 for k in range(N_OPS) if m.c[k]>ub[k]])
   cdiff=sum([abs(m.c[k]-C_REF_OPS[k]) for k in range(N_OPS)])
   ediff=sum([abs(m.ev[k]-C_REF_EV[k]) for k in range(N_EV)]);ub_g=sum([ub[k]*OP_CAP[k] for k in range(N_OPS)])
   assert viol==0 and cdiff==0 and ediff==0 and m.verif_fail==0 and m.cap_aborts==0
   obs={"win_id":10000,"n_cvs":1024,"cdiff_l1":cdiff,"ediff_l1":ediff,"thm41_viol":viol,"verif_fail":m.verif_fail,"aborts":m.cap_aborts,"gates":m.gates(),"thm41_ub":ub_g}
  elif idx==1:
   wid = int(hashlib.sha256(str(t["seed"]).encode("ascii")).hexdigest()[:12], 16)
   m1=run_window_py(tbl,wid,32,EV_WIN);ub1=thm41_window_bound(32,m1.ev)
   v1=sum([1 for k in range(N_OPS) if m1.c[k]>ub1[k]]);tight=(500,100,10,400,500,10,10,10,200,20,5,5)
   m2=run_window_py(tbl,wid,32,tight);ub2=thm41_window_bound(32,m2.ev);v2=sum([1 for k in range(N_OPS) if m2.c[k]>ub2[k]])
   cap_ok=int(all([m2.ev[k]<=tight[k] for k in range(N_EV)]))
   assert v1==0 and v2==0 and m1.verif_fail==0 and m2.verif_fail==0 and m2.cap_aborts==1 and cap_ok==1
   obs={"seed_wid":wid,"n_cvs":32,"band_hits":m1.ev[EV_BAND],"claws":m1.ev[EV_CLAW0]+m1.ev[EV_CLAW1]+m1.ev[EV_CLAW2],"thm41_viol":v1,"tight_aborts":m2.cap_aborts,"tight_cap_ok":cap_ok,"tight_thm41_viol":v2}
  trials.append({"trial": idx, "message_a_hex": None, "message_b_hex": None} | ({"observations": obs} if obs else {}))
 return trials
def run_smc(req):
 eid=req["experiment_id"];trials=[];_,B_base,_,_,fB,_=_b8_5_basis()
 for t in req["trials"]:
  idx=t["trial"];obs=None
  if idx==0:
   res=smc_7car_replay(f"{eid}|{t['seed']}",n_part=32,m_tr=128,modes=(0,2),b8_basis=(B_base,fB))
   assert res["mode0"]["vf"]==0 and res["mode2"]["vf"]==0 and res["mode0"]["alive_cars"]>=1 and res["mode2"]["alive_cars"]>=1
   obs={"disjoint_carriers":7,"m0_hits":res["mode0"]["hits"],"m0_vf":res["mode0"]["vf"],"m0_alive":res["mode0"]["alive_cars"],"m0_log2_tail":res["mode0"]["log2_tail"],"m2_hits":res["mode2"]["hits"],"m2_vf":res["mode2"]["vf"],"m2_alive":res["mode2"]["alive_cars"],"m2_log2_tail":res["mode2"]["log2_tail"]}
  trials.append({"trial":idx,"message_a_hex":None,"message_b_hex":None}|({"observations":obs} if obs else {}))
 return trials
def main():
 req = json.load(sys.stdin); eid = req["experiment_id"]
 if eid == "r39-dc3-algebra": trials = run_algebra(req)
 elif eid == "r39-dc3-parity": trials = run_parity(req)
 else:trials=run_smc(req)
 print(json.dumps({"schema_version": 1, "trials": trials}, sort_keys=True, separators=(",", ":")))
if __name__ == "__main__": main()
