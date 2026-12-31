import hashlib,json,struct,sys
MASK=0xFFFFFFFF
IV=(0x6A09E667,0xBB67AE85,0x3C6EF372,0xA54FF53A,0x510E527F,0x9B05688C,0x1F83D9AB,0x5BE0CD19)
K=struct.unpack(">41I",bytes.fromhex("428a2f9871374491b5c0fbcfe9b5dba53956c25b59f111f1923f82a4ab1c5ed5d807aa9812835b01243185be550c7dc372be5d7480deb1fe9bdc06a7c19bf174e49b69c1efbe47860fc19dc6240ca1cc2de92c6f4a7484aa5cb0a9dc76f988da983e5152a831c66db00327c8bf597fc7c6e00bf3d5a7914706ca63511429296727b70a852e1b21384d2c6dfc53380d13650a7354766a0abb81c2c92e92722c85a2bfe8a1"))
DW17,DW16,DW15,DW13,DW11=0x80000000,0xEEFFE000,0x09FE0000,0x20C810A2,0x0C03B9A8
DW12_4=(0xFFDFD000,0xFFE05000,0xFFE03000,0xFFDFB000)
BWL5=struct.unpack(">11I",bytes.fromhex("3a09687c55555555a73cbf81300684ede3af1660ce929a268df3f9814a4e61108f38747979ff8282956a1434"))
BWR5=struct.unpack(">11I",bytes.fromhex("bb5da9fc55555555cb8d7ab46f071cd03b1ef8f08e91166799f7b3294a2e3110b000851bf8ab41029f681434"))
F13_REPS=(0x8FBC7C78,0x8F387C78,0x0F3A7870,0x0FBE7870)
IMG_TGT=DW12_4
DS0_W12_TGT,B7_RW16,B7_A18,B7_E18=0xF3FC4658,0xFD0C39AD,0xAADF6EC0,0x2A375B9E
POP8=bytes(bin(i).count("1")for i in range(256))
def s0(x):return(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&MASK
def s1(x):return(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&MASK
def S0(x):return(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&MASK
def S1(x):return(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&MASK
def ch(e,f,g):return g^(e&(f^g))
def maj(a,b,c):return b^((a^b)&(c^b))
def sf(q,w,k):
 a,b,c,d,e,f,g,h=q;t1=(h+S1(e)+ch(e,f,g)+k+w)&MASK;t2=(S0(a)+maj(a,b,c))&MASK
 return((t1+t2)&MASK,a,b,c,(d+t1)&MASK,e,f,g)
def _exp(w,hi=41):
 f0=s0;f1=s1;M=MASK
 for i in range(16,hi):w[i]=(f1(w[i-2])+w[i-7]+f0(w[i-15])+w[i-16])&M
def _cr(cv,w,lo,hi,wk=False):
 a,b,c,d,e,f,g,h=cv;M=MASK;Kw=PAD_WK if wk else K;f1=S1;f0=S0
 for i in range(lo,hi):
  t1=(h+f1(e)+(g^(e&(f^g)))+Kw[i]+(0 if wk else w[i]))&M
  t2=(f0(a)+(b^((a^b)&(c^b))))&M
  h=g;g=f;f=e;e=(d+t1)&M;d=c;c=b;b=a;a=(t1+t2)&M
 return a,b,c,d,e,f,g,h
def c4(cv,blk):
 w=list(blk)+[0]*25;_exp(w);a,b,c,d,e,f,g,h=_cr(cv,w,0,41)
 return((cv[0]+a)&MASK,(cv[1]+b)&MASK,(cv[2]+c)&MASK,(cv[3]+d)&MASK,(cv[4]+e)&MASK,(cv[5]+f)&MASK,(cv[6]+g)&MASK,(cv[7]+h)&MASK)
PAD_W=[0x80000000]+[0]*14+[1024]+[0]*25;_exp(PAD_W)
PAD_WK=tuple((K[i]+PAD_W[i])&MASK for i in range(41))
def _b1_pad_h(c1,w,s,x):
 w[15]=x;_exp(w);t=_cr(s,w,15,41);m=MASK;c2=tuple((c1[i]+t[i])&m for i in range(8))
 return(c2[7]+_cr(c2,None,0,41,True)[7])&0xFF
def _init_kat():
 tb0=[(0x11111111*(i+1))&MASK for i in range(16)];tb1=[(0x01020304+i)&MASK for i in range(16)]
 cv1=c4(IV,tb0);td=c4(c4(cv1,tb1),PAD_W[:16]);ws=tb1+[0]*25;s15=_cr(cv1,ws,0,15)
 pk_ok=(_b1_pad_h(cv1,ws,s15,tb1[15])==(td[7]&0xFF))and all(PAD_WK[i]==((K[i]+PAD_W[i])&MASK)for i in range(41))
 pop_ok=all(POP8[i]==bin(i).count("1")for i in range(256))
 return 1 if(td[0]==0xB185CBEA and td[1]==0xEBAA49E5 and td[7]==0xDC5B686A and pk_ok and pop_ok)else 0
FIPS_KAT_OK=_init_kat()
def _w12_cws(dw12):
 tgt=DS0_W12_TGT;out=[];stk=[(0,0,0)]
 while stk:
  b,cw,d=stk.pop()
  if b==32:
   sd=s0(d);cx=sd^tgt
   if(cx&1)==0 and(((~sd)&(cx^(cx>>1)))&0x7FFFFFFF)==0:
    cm=(cw^dw12)&0x7FFFFFFF;cv=(cw>>1)&cm;sm=sd&0x7FFFFFFF;sv=(cx>>1)&sm;piv={};ok=1;tmp=sm
    while tmp:
     lb=tmp&-tmp;k=lb.bit_length()-1;tmp^=lb
     rm=(1<<((k+7)&31))|(1<<((k+18)&31))|((1<<(k+3))if k<29 else 0)
     rhs=((sv>>k)&1)^(bin(rm&cm&cv).count("1")&1);rm&=~cm
     while rm:
      hb=1<<(rm.bit_length()-1)
      if hb in piv:pm,pr=piv[hb];rm^=pm;rhs^=pr
      else:piv[hb]=(rm,rhs);break
     if rm==0 and rhs==1:ok=0;break
    if ok:
     eqs=[]
     for hk in sorted(piv):
      pm,pr=piv[hk]
      for h2,(p2,r2)in eqs:
       if pm&h2:pm^=p2;pr^=r2
      eqs.append((hk,(pm,pr)))
     out.append((cm,cv,tuple((hk,pm^hk,pr)for hk,(pm,pr)in eqs)))
   continue
  dwb=(dw12>>b)&1;bm=1<<b
  if b<12:opts=(0,)
  else:
   pc=(cw>>(b-1))&1;pd=(dw12>>(b-1))&1;opts=(pc,)if pc==pd else(0,1)
  for cb in opts:stk.append((b+1,cw|(bm if cb else 0),d|(bm if(cb^dwb)else 0)))
 return tuple(out)
W12_SPEC=tuple(_w12_cws(d)for d in DW12_4)
def _samp_w12(di,ru):
 sp=W12_SPEC[di];cm,cv,piv=sp[ru()%len(sp)];w=(ru()&~cm)|cv
 for hk,rem,pr in piv:
  if((bin(w&rem).count("1")&1)^pr):w|=hk
  else:w&=~hk
 return w
def _run8(c0,c1,c2,c3,c4v,c5,c6,c7,w0,w1,w2,w3,w4,w5,w6,w7):
 return _cr((c0,c1,c2,c3,c4v,c5,c6,c7),(w0,w1,w2,w3,w4,w5,w6,w7),0,8)
def run_trial(seed_hex):
 z=int.from_bytes(hashlib.sha256(seed_hex.encode("utf-8")).digest()[:8],"big");M=MASK;M64=0xFFFFFFFFFFFFFFFF
 def ru():
  nonlocal z
  z=(z+0x9E3779B97F4A7C15)&M64;t=z
  t=((t^(t>>30))*0xBF58476D1CE4E5B9)&M64;t=((t^(t>>27))*0x94D049BB133111EB)&M64
  return(t^(t>>31))&M
 fk=FIPS_KAT_OK;d5=0x81544180
 s5=(ru(),ru(),ru(),ru(),ru(),ru(),ru(),ru());w5,w6,w7,dw7=ru(),ru(),ru(),ru()
 s6=sf(s5,w5,K[5]);s6p=sf(s5,(w5+d5)&M,K[5]);s7=sf(s6,w6,K[6]);s7p=sf(s6p,w6,K[6])
 s8=sf(s7,w7,K[7]);s8p=sf(s7p,(w7+dw7)&M,K[7])
 a7,a6,a5,a4,e7,e6,e5,e4=s7;a7p,a6p,a5p,a4p,e7p,e6p,e5p,e4p=s7p
 d6ok=1 if(((ch(e6p,e5,e4)-ch(e6,e5,e4))&M)==(((e7p-e7)-(S1(e6p)-S1(e6)))&M)and a5==a5p and a4==a4p and e5==e5p and e4==e4p)else 0
 t1_6=(a7-(S0(a6)+maj(a6,a5,a4)))&M;a3=(e7-t1_6)&M
 t1_5=(a6-(S0(a5)+maj(a5,a4,a3)))&M;a2=(e6-t1_5)&M
 a1=(S0(a4)+maj(a4,a3,a2)-(a5-e5))&M;a0=(S0(a3)+maj(a3,a2,a1)-(a4-e4))&M
 cv1_syn=(a0,ru(),ru(),ru(),ru(),ru(),ru(),ru());A0,B0,C0,D0,E0,F0,G0,H0=cv1_syn
 E3=(a3+B0-(S0(a2)+maj(a2,a1,A0)))&M;E2=(a2+C0-(S0(a1)+maj(a1,A0,B0)))&M;E1=(a1+D0-(S0(A0)+maj(A0,B0,C0)))&M
 bw=(((E1-D0)-H0-S1(E0)-ch(E0,F0,G0)-K[0])&M,((E2-C0)-G0-S1(E1)-ch(E1,E0,F0)-K[1])&M,((E3-B0)-F0-S1(E2)-ch(E2,E1,E0)-K[2])&M,((e4-A0)-E0-S1(E3)-ch(E3,E2,E1)-K[3])&M,((e5-a1)-E1-S1(e4)-ch(e4,E3,E2)-K[4])&M,(t1_5-S1(e5)-ch(e5,e4,E3)-K[5]-E2)&M,(t1_6-S1(e6)-ch(e6,e5,e4)-K[6]-E3)&M,w7)
 bsok=1 if(_run8(*cv1_syn,*bw)==s8 and _run8(*cv1_syn,bw[0],bw[1],bw[2],bw[3],bw[4],(bw[5]+d5)&M,bw[6],(w7+dw7)&M)==s8p)else 0
 u=(ru(),ru(),ru(),ru(),ru(),ru())
 A16=(u[0]&(~(0xA2140240|0x58A91495)&M))|(0xA2140240|0x50081084)
 db=u[1]&(~0x22140240&M);gb=u[2]&(~(0x00082200|0x50A11494)&M);hb=u[3]&(~0x20040200&M);er14=u[4]|0x40000200
 S18=(B7_A18,A16,db|0x02000040,u[5],B7_E18,gb|0x40001284,hb|0x20040200,(er14+0x7FFFFE00)&M)
 S18p=(B7_A18,A16,db|0x20140200,u[5]^DW17,B7_E18,gb|0x40083084,hb,er14)
 w18=ru();S19=sf(S18,w18,K[18]);S19p=sf(S18p,w18,K[18])
 s19ok=1 if(((S19[0]-S19p[0])&M)==DW17 and S19[4]==S19p[4])else 0
 s26=(ru(),ru(),ru(),ru(),ru(),ru(),ru(),ru());s26p=s26[:7]+(s26[7]^DW17,);w26=ru()
 s27=sf(s26,w26,K[26]);s27p=sf(s26p,w26^DW17,K[26])
 s27ok=1 if s27==s27p else 0
 qt,qtp=s27,s27p
 for r in range(27,41):wr=ru();qt=sf(qt,wr,K[r]);qtp=sf(qtp,wr,K[r])
 s41ok=1 if qt==qtp else 0
 dk=0;wl=[0]*41;wr=[0]*41
 for di in range(4):
  dw12=DW12_4[di];it=IMG_TGT[di]
  for j in range(5):wl[j]=wr[j]=ru()
  for j in range(11):wl[5+j]=BWL5[j];wr[5+j]=BWR5[j]
  w12=_samp_w12(di,ru)
  if((s0((w12+dw12)&M)-s0(w12))&M)!=DS0_W12_TGT:continue
  wl[12]=w12;wr[12]=(w12+dw12)&M;wl[13]=F13_REPS[di];wr[13]=(F13_REPS[di]+DW13)&M
  nd16=(-DW16)&M;nd12=(-dw12)&M
  while True:
   w17=ru();wx=w17^DW17
   if((s0(wx)-s0(w17))&M)==nd16 and((s1(wx)-s1(w17))&M)==nd12:break
  v1=(w17-s1(wl[15])-wl[10]-s0(wl[2]))&M;wl[1]=wr[1]=v1
  v0=(B7_RW16-s1(wl[14])-wl[9]-s0(v1))&M;wl[0]=wr[0]=v0
  while True:
   wl[4]=wr[4]=ru();_exp(wl,27)
   if((s1(wl[26]^DW17)-s1(wl[26]))&M)==it:break
  _exp(wl,41);_exp(wr,41)
  if(((wr[16]-wl[16])&M)==DW16 and((wr[17]-wl[17])&M)==DW17 and wr[19]==wl[19]and((wr[26]-wl[26])&M)==DW17 and all(wl[t]==wr[t]for t in range(20,26))and all(wl[t]==wr[t]for t in range(27,41))):dk+=1
 wn=256;wb=0;wp=0;ws_=set();wx=0;ep=ru()&1
 k0,k1,k2,k3,k4,k5,k6=K[0],K[1],K[2],K[3],K[4],K[5],K[6];p8=POP8;fS0=S0;fS1=S1
 q2=fS0(a2);q1=fS0(a1);q0=fS0(a0);r4=fS1(e4);r5=fS1(e5)
 c1_6=(t1_6-fS1(e6)-(e4^(e6&(e5^e4)))-k6)&M;c1_5=(t1_5-r5-k5)&M;w7p=(w7+dw7)&M
 for _ in range(wn):
  B,C,D,E,F,G,H=ru(),ru(),ru(),ru(),ru(),ru(),ru()
  e3=(a3+B-(q2+(a1^((a2^a1)&(a0^a1)))))&M
  e2=(a2+C-(q1+(a0^((a1^a0)&(B^a0)))))&M
  e1=(a1+D-(q0+(B^((a0^B)&(C^B)))))&M
  x0=((e1-D)-H-fS1(E)-(G^(E&(F^G)))-k0)&M
  x1=((e2-C)-G-fS1(e1)-(F^(e1&(E^F)))-k1)&M
  x2=((e3-B)-F-fS1(e2)-(E^(e2&(e1^E)))-k2)&M
  x3=((e4-a0)-E-fS1(e3)-(e1^(e3&(e2^e1)))-k3)&M
  x4=((e5-a1)-e1-r4-(e2^(e4&(e3^e2)))-k4)&M
  x5=(c1_5-(e3^(e5&(e4^e3)))-e2)&M;x6=(c1_6-e3)&M
  if _run8(a0,B,C,D,E,F,G,H,x0,x1,x2,x3,x4,x5,x6,w7)!=s8 or _run8(a0,B,C,D,E,F,G,H,x0,x1,x2,x3,x4,(x5+d5)&M,x6,w7p)!=s8p:wb+=1
  wp+=p8[x5&255]+p8[(x5>>8)&255]+p8[(x5>>16)&255]+p8[x5>>24]
  ws_.add(x5&0xFF)
  if((x5>>16)^(H>>16)^ep)&1:wx+=1
 b0=[ru()for _ in range(16)];b1_base=[ru()for _ in range(16)]
 cv1=c4(IV,b0);ws=b1_base+[0]*25;s15=_cr(cv1,ws,0,15);o15=b1_base[15];seen={};msg_a=None;msg_b=None;draws=0
 for ctr in range(64):
  draws+=1;key=_b1_pad_h(cv1,ws,s15,(o15^ctr)&M)
  if key in seen and seen[key]!=ctr:
   b1_base[15]=(o15^seen[key])&M;msg_a=struct.pack(">32I",*(b0+b1_base)).hex()
   b1_base[15]=(o15^ctr)&M;msg_b=struct.pack(">32I",*(b0+b1_base)).hex()
   break
  seen[key]=ctr
 o={"fips_kat_ok":fk,"s5_s8_dw6_ok":d6ok,"backsolve_s5_ok":bsok,"s19_det_ok":s19ok,"s27_cancel_ok":s27ok,"s41_quiet_ok":s41ok,"dw12_sched_ok":dk,"w5_match_n":wn,"w5_bs_bad":wb,"w5_bit_mean":round(wp/256.0,4),"w5_lo8_uniq":len(ws_),"w5_indep_frac":round(wx/256.0,4),"mask_bits":8,"draws_used":draws,"mask_hit_ok":1 if msg_a is not None else 0}
 all_ok=1 if(fk and d6ok and bsok and s19ok and s27ok and s41ok and dk==4 and wb==0 and 14.5<=o["w5_bit_mean"]<=17.5 and o["w5_lo8_uniq"]>=135 and 0.35<=o["w5_indep_frac"]<=0.65 and o["mask_hit_ok"]==1)else 0
 o["all_ok"]=all_ok
 return(msg_a if all_ok else None),(msg_b if all_ok else None),o
def main():
 req=json.loads(sys.stdin.read());out=[{"trial":it["trial"],"message_a_hex":r[0],"message_b_hex":r[1],"observations":r[2]}for it in req["trials"]for r in(run_trial(it["seed"]),)]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
