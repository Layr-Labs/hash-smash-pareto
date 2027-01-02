import hashlib,json,math,sys
M=0xffffffff
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:r_(x,7)^r_(x,18)^(x>>3)
s1=lambda x:r_(x,17)^r_(x,19)^(x>>10)
S0=lambda x:r_(x,2)^r_(x,13)^r_(x,22)
S1=lambda x:r_(x,6)^r_(x,11)^r_(x,25)
CH=lambda x,y,z:((x&y)^((~x&M)&z))&M
MAJ=lambda x,y,z:((x&y)^(x&z)^(y&z))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M
ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
MX=[0xc03e003c,0xc01e003c,0xc03d003c,0xc01d003c,0xc03c803c,0xc01c803c,0xc03e803c,0xc01e803c,0xc87c953c,0xc85c953c,0xc87e953c,0xc85e953c,0xc87d153c,0xc85d153c,0xc87f153c,0xc85f153c,0xc0be008c,0xc09e008c,0xc0bd008c,0xc09d008c,0xc0bc808c,0xc09c808c,0xc0be808c,0xc09e808c,0xc8fc958c,0xc8dc958c,0xc8fe958c,0xc8de958c,0xc8fd158c,0xc8dd158c,0xc8ff158c,0xc8df158c,0xc0000034,0xc0200034,0xc8601534,0xc8401534,0xc0800084,0xc0a00084,0xc8e01584,0xc8c01584,0x003e0038,0x001e0038,0x003d0038,0x001d0038,0x003c8038,0x001c8038,0x003e8038,0x001e8038,0x087c9538,0x085c9538,0x087e9538,0x085e9538,0x087d1538,0x085d1538,0x087f1538,0x085f1538,0x00be0088,0x009e0088,0x00bd0088,0x009d0088,0x00bc8088,0x009c8088,0x00be8088,0x009e8088,0x08fc9588,0x08dc9588,0x08fe9588,0x08de9588,0x08fd1588,0x08dd1588,0x08ff1588,0x08df1588,0x00800090,0x00a00090,0x08e01590,0x08c01590]
WB,W19,A19,E19,C0V,C2V,C4V,DF,DM4=0x448f88a1,0xd2221ae6,0xad57e708,0x9301260f,0x10880084,0x00800084,0x40000200,0x00008320,0x1f38115e
DK=0x80000000;S0D=S0(DK);S1D=S1(DK);S11D=S1(S1D);R11D=r_(DK,11)
ME20=S11D;E1_20=S11D&S0D;E2_20=S11D&(~S0D&M);DE16=DK^E1_20;APM=DK|S0D|S1D
A1_19=S1D&(~R11D&M);A2_19=S0D|R11D;E1_19=S0D;KW19L=(K[19]+W19)&M;KW19R=(KW19L+DK)&M
S20L=[2952725186,3210148852,2449578205,624596956,3796320856,1803984542,1052078612,2841716897]
S20R=[2952725186,3210148852,2954205853,2772080604,3796320856,1804516510,514945044,694233761]
WL20=[2690472789,4260768009,1517249400,2565012250,4037325412,256448534,440954198,1272327183,4243761756,3395099311,2274660416,3887765304,369393469,2357943348,4023505798,2317514505,3293194872,502880835,727162755,818081901,626878110,3648656963,1626284263]
S43=[2942689617,1864108931,2950556939,2247612468,1322475890,2038667138,284421718,3971292761]
DS20=[(S20R[k]-S20L[k])&M for k in range(8)]
D4=[0x001fb000,0x001fd000,0x00203000,0x00205000]
def rnd(s,w,k):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def c43(m):
 w=list(m)
 for i in range(16,43):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 s=IV[:]
 for i in range(43):s=rnd(s,w[i],K[i])
 return[(IV[i]+s[i])&M for i in range(8)]
def unpack(r0,r1):
 return(0xb29c0ae4|((r0&1)<<1)|(((r0>>1)&1)<<3)|(((r0>>2)&3)<<13)|(((r0>>4)&1)<<24)|(((r0>>5)&1)<<26),
  0x40010000|((r0>>6)&0x3f)|(((r0>>12)&3)<<7)|(((r0>>14)&0x3f)<<10)|(((r0>>20)&1)<<17)|(((r0>>21)&1)<<19)|(((r0>>22)&0xf)<<21)|(((r0>>26)&7)<<26)|(((r0>>29)&1)<<31),
  0x00140028|((r0>>30)&3)|(((r0>>32)&1)<<6)|(((r0>>33)&1)<<11)|(((r0>>34)&1)<<14)|(((r0>>35)&1)<<24)|(((r0>>36)&1)<<29)|(((r0>>37)&1)<<31),
  0x00001400|((r0>>38)&0x1ff)|(((r0>>47)&1)<<11)|(((r0>>48)&7)<<13)|(((r0>>51)&1)<<17)|(((r0>>52)&0x3ff)<<19)|(((r0>>62)&1)<<31),
  0x40000200|((r0>>63)|((r1&0xff)<<1))|(((r1>>8)&1)<<11)|(((r1>>9)&7)<<13)|(((r1>>12)&0x1fff)<<17)|(((r1>>25)&1)<<31),
  ((r1>>26)&0xffff)|(((r1>>42)&0x1fff)<<17)|(((r1>>55)&1)<<31))
def ok19_pair(inA,ind,ing,inh,inE,inAL,sh,a19,e19):
 A18=(inA&~0x428120)|0x20|APM|C0V;AL17=ind|A1_19;AR17=ind|A2_19
 gb=ing&~0x8420000;EL18=gb|E1_20|C2V;ER18=gb|E2_20|C2V
 EL17=inh|E1_19;ER17=inh;ER16=(inE&~0xa0000000)|C4V;EL16=ER16^DE16;AL16=inAL;AR16=AL16^DK;s0a=S0(A18)
 T19L=(a19-s0a-MAJ(A18,AL17,AL16))&M;T19R=(a19-s0a-MAJ(A18,AR17,AR16))&M
 sL=[(A18+sh)&M,AL17,AL16,(e19-T19L)&M,(EL18+sh)&M,EL17,EL16,(T19L-S1(EL18)-KW19L-CH(EL18,EL17,EL16))&M]
 sR=[(A18+sh)&M,AR17,AR16,(e19-T19R)&M,(ER18+sh)&M,ER17,ER16,(T19R-S1(ER18)-KW19R-CH(ER18,ER17,ER16))&M]
 if(sL[0]&APM)!=APM or(sL[4]&ME20)!=E1_20 or(sR[4]&ME20)!=E2_20:return None
 oL=rnd(sL,W19,K[19]);oR=rnd(sR,(W19+DK)&M,K[19])
 return((oL[0]-oR[0])&M,(oL[4]-oR[4])&M)
def w16_of_core(cv,co):
 a8,a7,a6,a5,e8,e7,e6,e5,w9,w14=co
 a4=(e8-(a8-S0(a7)-MAJ(a7,a6,a5)))&M;a3=(e7-(a7-S0(a6)-MAJ(a6,a5,a4)))&M
 a2=(e6-(a6-S0(a5)-MAJ(a5,a4,a3)))&M;a1=(e5-(a5-S0(a4)-MAJ(a4,a3,a2)))&M
 s=cv[:];w0=(a1-S0(s[0])-MAJ(s[0],s[1],s[2])-s[7]-S1(s[4])-CH(s[4],s[5],s[6])-K[0])&M
 s=rnd(s,w0,K[0]);w1=(a2-S0(s[0])-MAJ(s[0],s[1],s[2])-s[7]-S1(s[4])-CH(s[4],s[5],s[6])-K[1])&M
 return(s1(w14)+w9+s0(w1)+w0)&M
def u32s(sb,tag,n):
 o=[]
 for i in range((n+7)//8):
  h=hashlib.sha256(sb+tag+i.to_bytes(2,"little")).digest()
  o+=[int.from_bytes(h[4*k:4*k+4],"little")for k in range(8)]
 return o[:n]
def main():
 inp=sys.stdin.read();qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h3v4m:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 p_f7=457568.0/(2.0**32);p_w16=2.0**-32;p_w17=2.0**-32
 p_w18=((52*16+24*8)/76.0)/(2.0**32);p_w19=1.0/64.0
 p_s20_s29=3.357422e-13;p_t30=0.125
 p_draw=p_f7*p_w16*p_w17*p_w18*p_w19*p_s20_s29*p_t30
 p_b0_ub=256*p_draw;n_b0=170706893434775956182171934436108166003425280;p_onl_ub=1.0-math.exp(-n_b0*p_b0_ub);p_succ_ub=0.98*p_onl_ub
 p_b0_req=-math.log(1.0-0.398)/n_b0;c256=256*255//2
 p_pair_max=(p_b0_ub-p_b0_req)/c256
 bonf_ok=int(p_pair_max>p_draw*p_draw*1e40 and(p_b0_ub-c256*p_pair_max)>=p_b0_req and 0.98*0.398>=0.39)
 rnd_g=64+96+64+128+7*154;ms_g=64+64+3*154;c43_r15=28*rnd_g+27*ms_g+8*154
 f7_unc=154+2+1+1+3;t64=63+253+1+314+192+96+96;t128=63+253+1+314+127+314+253+2+1+2*192+2*96;t192=63+253+1+314+127+314+127+314+253+3+1+3*192+2*96
 f7_b30=t192+436+63+1+3;f7_hit=t192+3+63+3+4*(64+128+308)+7*(64+128+154+5*154+64+96+rnd_g)+ms_g+63+3
 w16_g=t128+154+436+63+3+ms_g+63+3
 w17_g=t128+ms_g+2*436+2*154+2*63+1+3+154+2*154+2*32+2*63+1+3+ms_g+9*154+26*rnd_g+4*154+2*63+1+3
 w18_g=t64+2*436+2*154+2*63+1+3
 cmp_g=2*t64+8*32+7*32+9*32+8*32+2*63+1+65*96+96
 rg_256_32=3*32*(256-1);subword=4*314+4*253+4*6137+6*256+4*256+4*1532
 g_ok=int(c43_r15==57202 and f7_unc==161 and f7_b30==3041 and f7_hit==24205 and w16_g==3216 and w17_g==44362 and w18_g==2325 and cmp_g==9517 and rg_256_32==24480 and subword==35504)
 p_ok=int(abs(p_draw-1.188060439332087e-47)<1e-60 and p_onl_ub>=0.405 and p_succ_ub>=0.395)
 gp_ok=int(g_ok and p_ok)
 tL=S20L[:];tR=S20R[:]
 for r in range(20,43):
  wl=WL20[r-20];wr=(wl+DK)&M if r==28 else wl
  tL=rnd(tL,wl,K[r]);tR=rnd(tR,wr,K[r])
 tail_ok=int(tL==tR and tL==S43)
 raw=[];tb30=tf7=tr16=thd=0;tgt_f7=(0-DM4)&M
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"])
  ws=u32s(sb,b"w",48);r0=ws[0]|(ws[1]<<32);r1=(ws[2]|(ws[3]<<32))&0x00ffffffffffffff
  sh=((WB^MX[t%76])-WB)&M
  p1=ok19_pair(*unpack(r0,r1),sh,A19,E19);p2=ok19_pair(*unpack(r0,r1),sh,ws[4],ws[5])
  r19_ok=int(p1==(0,0));ae_ok=int(p1==p2 and p1 is not None)
  cv0=ws[6];cw7=(cv0+0xeee3a660)&M;w7=(cw7-cv0)&M
  f7_ok=int((w7&0x40080010)==0x40000000 and(((w7>>22)^(w7>>26))&1)==0 and ds0(w7,DF)==tgt_f7)
  b30_h=sum(1 for w in ws[8:24]if(w&0x40080010)==0x40000000 and(((w>>22)^(w>>26))&1)==0)
  t30_h=sum(1 for w in ws[24:40]if((0-ds1(w,DK))&M)==D4[t&3])
  b0a=u32s(sb,b"b0",16);b0b=b0a[:];b0b[0]^=1;cv1=c43(b0a);cv_diff=int(cv1!=c43(b0b))
  dl=ws[40]|1;b30_ov=f7_ov=0;w_ov=ws[41]
  for k in range(1024):
   w_ov=(w_ov+0x9e3779b9)&M;w2=(w_ov+dl)&M
   if(w_ov&0x40080010)==0x40000000 and(((w_ov>>22)^(w_ov>>26))&1)==0:
    if(w2&0x40080010)==0x40000000 and(((w2>>22)^(w2>>26))&1)==0:
     b30_ov+=1
     if ds0(w_ov,DF)==tgt_f7 and ds0(w2,DF)==tgt_f7:f7_ov+=1
  cc=u32s(sb,b"cr",24)
  w16a=w16_of_core(cv1,cc[:10]);w16b=w16_of_core(cv1,cc[10:20])
  r16_hd=(w16a^w16b).bit_count();r16_ov=int(w16a==cc[20] and w16b==cc[21])
  tb30+=b30_ov;tf7+=f7_ov;tr16+=r16_ov;thd+=r16_hd
  s2r=u32s(sb,b"s2",128);r21_h=0
  for k in range(16):
   sL=s2r[8*k:8*k+8];sR=[(sL[i]+DS20[i])&M for i in range(8)]
   r21_h+=int(rnd(sL,0,K[20])[0]==rnd(sR,0,K[20])[0])
  raw.append((t,b30_h,t30_h,r21_h,b30_ov,f7_ov,r16_hd,r19_ok,ae_ok,f7_ok,cv_diff))
 n=len(raw);exp_b30=4.0*n;mhd=thd/n if n else 0.0
 agg_ok=int((0.65*exp_b30<=tb30<=1.35*exp_b30 and 14.0<=mhd<=18.0)if n>=16 else(tb30<=max(20,int(5*exp_b30))))
 agg_ok=int(agg_ok and tf7==0 and tr16==0)
 j=[]
 for t,b30_h,t30_h,r21_h,b30_ov,f7_ov,r16_hd,r19_ok,ae_ok,f7_ok,cv_diff in raw:
  ovl_ok=int(agg_ok and b30_ov<=96 and f7_ov==0)
  comp=int(r19_ok and ae_ok and f7_ok and tail_ok and cv_diff and bonf_ok and gp_ok and ovl_ok)
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b30_hits_t":b30_h,"t30_hits_t":t30_h,"r21_hits_t":r21_h,"b30_ovl_t":b30_ov,"f7_ovl_t":f7_ov,"r16_hd_t":r16_hd,"ovl_ok":ovl_ok,"r19_ok":r19_ok,"ae_cancel_ok":ae_ok,"f7_wit_ok":f7_ok,"s20_s43_ok":tail_ok,"cv1_diff":cv_diff,"bonf_ok":bonf_ok,"gate_prob_ok":gp_ok,"p_draw_log2":round(math.log2(p_draw),6),"complete":comp}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
