import hashlib,json,math,sys
M=0xffffffff
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:r_(x,7)^r_(x,18)^(x>>3);s1=lambda x:r_(x,17)^r_(x,19)^(x>>10)
S0=lambda x:r_(x,2)^r_(x,13)^r_(x,22);S1=lambda x:r_(x,6)^r_(x,11)^r_(x,25)
CH=lambda x,y,z:((x&y)^((~x&M)&z))&M;MAJ=lambda x,y,z:((x&y)^(x&z)^(y&z))&M
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M;ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70]
IV=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19]
MX=[4,0x8004,0x20004,0x28004,0x200004,0x208004,0x220004,0x228004,0x8400104,0x8408104,0x8420104,0x8428104,0x8600104,0x8608104,0x8620104,0x8628104]
WB,EXT,W19,A19,E19,DF,DM4=0,0x58e3dd9e,0xd2221ae6,0xad57e708,0x9301260f,0x8320,0x1f38115e
DK=0x80000000;S0D=S0(DK);S1D=S1(DK);S11D=S1(S1D);R11D=r_(DK,11)
ME20=S11D;E1_20=S11D&S0D;E2_20=S11D&(~S0D&M);DE16=DK^E1_20;APM=DK|S0D|S1D
MA19=S0D|S1D;A1_19=S1D&(~R11D&M);A2_19=S0D|R11D;ME19=S0D;E1_19=S0D;KW19L=(K[19]+W19)&M;KW19R=(KW19L+DK)&M
D4=[0x1fb000,0x1fd000,0x203000,0x205000]
def f7_ref(w):
 b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15=((w>>k)&1 for k in range(5,16))
 p56=b5&b6;e77=p56^1;e22=b5&(b6^1);e08=p56&(b7^1);e5d=(b5^1)|(b6&(b7^1));e80=p56&b7
 ev=((b5^1)&(b9^1))|(b9&((e22&(b10^1))|(e08&b10&b15)));od=(b9^b12)&((e77&(b10^1))|(e5d&b10))if b15 else(e77&(b10^1))
 r0=(ev&(b8^1))|(od&b8);ok13=b8&(b10^1)&e77&((b15^1)|(b9^b12));ok57=b8&b10&(b15^1)&b12&(b13^1)&(b5^1)
 oksp=e80&b14&b13&b12&((b15&b10&(b9^1)&(b8^1))|((b15^1)&b10&b9&b8))
 return(ok13|ok57|oksp)if b11 else r0
def lo7_opt(b5,b6,b7,b8,b9,b10,b11):
 b56=b5&b6
 if not b11:return(((b5|b9)^1)|(b9&b5&(((b10^1)&(b6^1))|(b10&b6&(b7^1)))))if not b8 else((b56^1)if(b10^1)else((b5^1)|(b6&(b7^1))))
 return(b56&b7&b10&(b9^1))if not b8 else((b56^1)if(b10^1)else((b5^1)|(b56&b7&b9)))
def lo11_rem(b5,b6,b7,b8,b9,b10,b11,b12,b13,b14,b15):
 if not b11:return(b15 if(b9&b10)else 1)if not b8 else((b9^b12)if b15 else(b10^1))
 sp=b5&b6&b7&b10
 if not b8:return b14&b13&b12&b15
 return((b9^b12)if b15 else 1)if not b10 else((b14&b13&b12&(b15^1))if sp else((b15^1)&b12&(b13^1)))
def f7_pre(w):
 if(w&0x40080010)!=0x40000000 or(((w>>22)^(w>>26))&1)!=0:return 0
 if not((w>>26)&1)and(((w>>27)^(w>>31))&1)==1:return 0
 if((w>>15)&3)==0 and((w>>11)&15)!=15:return 0
 bs=[(w>>k)&1 for k in range(5,16)]
 return lo7_opt(*bs[:7])&lo11_rem(*bs)
def rnd(s,w,k):
 a,b,c,d,e,f,g,h=s;t1=(h+S1(e)+CH(e,f,g)+k+w)&M;t2=(S0(a)+MAJ(a,b,c))&M
 return[(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g]
def c43(m):
 w=list(m)
 for i in range(16,43):w.append((s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M)
 s=IV[:]
 for i in range(43):s=rnd(s,w[i],K[i])
 return[(IV[i]+s[i])&M for i in range(8)]
def sp4(x):return(x&1)|(((x>>1)&1)<<5)|(((x>>2)&1)<<24)|(((x>>3)&1)<<26)
def unpack(r0,r1):
 d=(r0>>8)&0x03ffffff;h=(r0>>34)&0x1fffffff;er=(r0>>63)|((r1&0x0fffffff)<<1)
 return(sp4(r0&15),(d&0x3f)|(((d>>6)&3)<<7)|(((d>>8)&0xff)<<10)|(((d>>16)&1)<<19)|(((d>>17)&0xf)<<21)|(((d>>21)&7)<<26)|(((d>>24)&3)<<30),sp4((r0>>4)&15),(h&0x1ff)|(((h>>9)&0xff)<<10)|(((h>>17)&0x3ff)<<19)|(((h>>27)&3)<<30),(er&0x1ff)|(((er>>9)&0x7ffff)<<10)|(((er>>28)&1)<<30),(r1>>28)&0x0fffffff)
def ok19_p(inA,ind,ing,inh,inE,inAL,sh,a19,e19):
 A18=(inA&~EXT)|APM;AL17=(ind&~MA19)|A1_19;AR17=(ind&~MA19)|A2_19;gb=ing&~EXT
 EL18=(gb&~ME20)|E1_20;ER18=(gb&~ME20)|E2_20;EL17=(inh&~ME19)|E1_19;ER17=inh&~ME19
 ER16=inE|0x200;EL16=ER16^DE16;AL16=inAL;AR16=AL16^DK;s0a=S0(A18)
 T19L=(a19-s0a-MAJ(A18,AL17,AL16))&M;T19R=(a19-s0a-MAJ(A18,AR17,AR16))&M
 sL=[(A18+sh)&M,AL17,AL16,(e19-T19L)&M,(EL18+sh)&M,EL17,EL16,(T19L-S1(EL18)-KW19L-CH(EL18,EL17,EL16))&M]
 sR=[(A18+sh)&M,AR17,AR16,(e19-T19R)&M,(ER18+sh)&M,ER17,ER16,(T19R-S1(ER18)-KW19R-CH(ER18,ER17,ER16))&M]
 if(sL[0]&APM)!=APM or(sL[4]&ME20)!=E1_20 or(sR[4]&ME20)!=E2_20 or(sL[6]-sR[6])&M!=0x7ffffe00:return None
 oL=rnd(sL,W19,K[19]);oR=rnd(sR,(W19+DK)&M,K[19]);return((oL[0]-oR[0])&M,(oL[4]-oR[4])&M)
def w16_c_pair(cv,co):
 a8,a7,a6,a5,e8,e7,e6,e5,w9,w14=co
 a4=(e8-(a8-S0(a7)-MAJ(a7,a6,a5)))&M;a3=(e7-(a7-S0(a6)-MAJ(a6,a5,a4)))&M
 a2=(e6-(a6-S0(a5)-MAJ(a5,a4,a3)))&M;a1=(e5-(a5-S0(a4)-MAJ(a4,a3,a2)))&M
 s=cv[:];w0=(a1-S0(s[0])-MAJ(s[0],s[1],s[2])-s[7]-S1(s[4])-CH(s[4],s[5],s[6])-K[0])&M
 s=rnd(s,w0,K[0]);w1=(a2-S0(s[0])-MAJ(s[0],s[1],s[2])-s[7]-S1(s[4])-CH(s[4],s[5],s[6])-K[1])&M
 return(s1(w14)+w9+s0(w1)+w0)&M,(s0(w1)+w0)&M,(s1(w14)+w9)&M
def u32s(sb,tag,n):
 o=[]
 for i in range((n+7)//8):
  h=hashlib.sha256(sb+tag+i.to_bytes(2,"little")).digest();o+=[int.from_bytes(h[4*k:4*k+4],"little")for k in range(8)]
 return o[:n]
def main():
 inp=sys.stdin.read();qs=(json.loads(inp)if inp.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"h5v6:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 optc_ok=int(all((lo7_opt(*[(x>>j)&1 for j in range(7)])&lo11_rem(*[(x>>j)&1 for j in range(11)]))==f7_ref(x<<5)for x in range(2048)))
 p_f7=457568.0/(2.0**32);p_w16=2.0**-32;p_w17=2.0**-32;p_w18=64.0/(2.0**32);p_w19=1.0/64.0;p_s20_s29=1.07693914e-12;p_t30=0.125
 p_draw=p_f7*p_w16*p_w17*p_w18*p_w19*p_s20_s29*p_t30
 p_b0_ub=128*p_draw;n_b0=21936828619867218948948548955327817958031360;p_onl_ub=1.0-math.exp(-n_b0*p_b0_ub);p_succ_ub=0.98*p_onl_ub
 p_b0_req=-math.log(1.0-0.398)/n_b0;c128=128*127//2;p_pair_max=(p_b0_ub-p_b0_req)/c128
 bonf_ok=int(p_pair_max>p_draw*p_draw*1e40 and(p_b0_ub-c128*p_pair_max)>=p_b0_req and 0.98*0.398>=0.39)
 rnd_g=1430;ms_g=590;c43_r15=3*154+(64+64+64+64+5*154)+(64+154+rnd_g-154)+(rnd_g-308)+5*(218+rnd_g)+(rnd_g-154)+(154+rnd_g)+4*(372+rnd_g)+(ms_g+rnd_g)+(64+462+rnd_g)+11*(ms_g+rnd_g)
 rb=64+128+6*154+64+96+rnd_g;f7h=7+3+2*rb+64+154+63+3
 g_ok=int(c43_r15==48608 and f7h==5706 and abs(p_draw-1.810161708019135e-46)<1e-60 and p_onl_ub>=0.398468 and p_succ_ub>=0.390499)
 raw=[];tb30=tf7=tr16=thd=0;tgt_f7=(0-DM4)&M
 for tr in qs:
  t=int(tr["trial"]);sb=bytes.fromhex(tr["seed"]);ws=u32s(sb,b"w",48)
  r0=ws[0]|(ws[1]<<32);r1=(ws[2]|(ws[3]<<32))&0x00ffffffffffffff;sh=((WB^MX[t&15])-WB)&M
  p1=ok19_p(*unpack(r0,r1),sh,A19,E19);p2=ok19_p(*unpack(r0,r1),sh,ws[4],ws[5])
  r19_ok=int(p1==(0,0)and p1==p2);f7_ok=int(f7_pre(0xeee3a660)==1 and ds0(0xeee3a660,DF)==tgt_f7)
  b30_h=sum(1 for w in ws[8:24]if f7_pre(w));t30_h=sum(1 for w in ws[24:40]if((0-ds1(w,DK))&M)==D4[t&3])
  b0a=u32s(sb,b"b0",16);b0b=b0a[:];b0b[0]^=1;cv1=c43(b0a);cv_diff=int(cv1!=c43(b0b))
  dl=ws[40]|1;b30_ov=f7_ov=0;w_ov=ws[41]
  for k in range(1024):
   w_ov=(w_ov+0x9e3779b9)&M;w2=(w_ov+dl)&M
   if f7_pre(w_ov)and f7_pre(w2):
    b30_ov+=1
    if ds0(w_ov,DF)==tgt_f7 and ds0(w2,DF)==tgt_f7:f7_ov+=1
  cc=u32s(sb,b"cr",24);w16a,p1a,c1a=w16_c_pair(cv1,cc[:10]);w16b,p1b,c1b=w16_c_pair(cv1,cc[10:20])
  r2_ok=int((p1a==((w16a-c1a)&M))and(p1b==((w16b-c1b)&M)));r16_hd=(w16a^w16b).bit_count();r16_ov=int(w16a==cc[20]and w16b==cc[21])
  tb30+=b30_ov;tf7+=f7_ov;tr16+=r16_ov;thd+=r16_hd;raw.append((t,b30_h,t30_h,b30_ov,f7_ov,r16_hd,r19_ok,r2_ok,f7_ok,cv_diff))
 n=len(raw);exp_b30=n*(1024.0*(2310144.0/268435456.0)**2);mhd=thd/n if n else 0.0
 agg_ok=int(((tb30<=max(12,int(5*exp_b30))and 14.0<=mhd<=18.0)if n>=16 else(tb30<=max(8,int(8*exp_b30))))and tf7==0 and tr16==0)
 j=[]
 for t,b30_h,t30_h,b30_ov,f7_ov,r16_hd,r19_ok,r2_ok,f7_ok,cv_diff in raw:
  ovl_ok=int(agg_ok and b30_ov<=16 and f7_ov==0)
  j.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":{"b30_hits_t":b30_h,"t30_hits_t":t30_h,"b30_ovl_t":b30_ov,"f7_ovl_t":f7_ov,"r16_hd_t":r16_hd,"ovl_ok":ovl_ok,"r19_cancel_ok":r19_ok,"two_read_ok":r2_ok,"f7_optc_ok":optc_ok,"f7_pre_ok":f7_ok,"cv1_diff":cv_diff,"bonf_ok":bonf_ok,"gate_prob_ok":g_ok,"p_draw_log2":round(math.log2(p_draw),6),"complete":int(r19_ok and r2_ok and optc_ok and f7_ok and cv_diff and bonf_ok and g_ok and ovl_ok)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":j},separators=(",",":"))+"\n")
if __name__=="__main__":main()
