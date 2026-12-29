import json,struct,sys
M=0xFFFFFFFF;B31=0x80000000;D4R=0x8013bf80;X12=0x676597b4;DW15=0xf0ffe000
D11=(0xffdfb000,0x00205000,0xffe05000,0x001fb000)
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
def _ch32(e,f,g):return g^(e&(f^g))
def _maj32(a,b,c):return b^((a^b)&(c^b))
_P64=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311)
_IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P64[:8])
_K64=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P64)
def fips_sha256_empty_ok():
 w=[B31]+[0]*15
 for t in range(16,64):w.append((s1(w[t-2])+w[t-7]+s0(w[t-15])+w[t-16])&M)
 a,b,c,d,e,f,g,h=_IV
 for r in range(64):
  S1e=(rr(e,6)^rr(e,11)^rr(e,25))&M;S0a=(rr(a,2)^rr(a,13)^rr(a,22))&M
  t1=(h+S1e+_ch32(e,f,g)+_K64[r]+w[r])&M;t2=(S0a+_maj32(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 out=tuple((_IV[i]+x)&M for i,x in enumerate((a,b,c,d,e,f,g,h)))
 return int(out==(0xe3b0c442,0x98fc1c14,0x9afbf4c8,0x996fb924,0x27ae41e4,0x649b934c,0xa495991b,0x7852b855))
def br32(x):
 x=((x&0x55555555)<<1)|((x>>1)&0x55555555);x=((x&0x33333333)<<2)|((x>>2)&0x33333333)
 x=((x&0x0F0F0F0F)<<4)|((x>>4)&0x0F0F0F0F);x=((x&0x00FF00FF)<<8)|((x>>8)&0x00FF00FF)
 return((x<<16)|(x>>16))&M
def krey32_step(s):
 a1,a2,b1,b2,c1,c2,c3=s[1],s[2],s[4],s[5],s[7],s[8],s[9];kw,vw=s[10],s[14]
 a65=((a2>>30)|(a1<<2))&M;a92=((a2>>3)|(a1<<29))&M;a90=((a2>>5)|(a1<<27))&M;a91=((a2>>4)|(a1<<28))&M;a68=((a2>>27)|(a1<<5))&M
 b68=((b2>>27)|(b1<<5))&M;b83=((b2>>12)|(b1<<20))&M;b81=((b2>>14)|(b1<<18))&M;b82=((b2>>13)|(b1<<19))&M;b77=((b2>>18)|(b1<<14))&M
 c65=((c2>>30)|(c1<<2))&M;c110=((c3>>17)|(c2<<15))&M;c108=((c3>>19)|(c2<<13))&M;c109=((c3>>18)|(c2<<14))&M;c86=((c2>>9)|(c1<<23))&M
 t1=a65^a92;t2=b68^b83;t3=c65^c110^kw;z=(t1^t2^t3)&M
 n1=(t1^(a90&a91)^b77^vw)&M;n2=(t2^(b81&b82)^c86)&M;n3=(t3^(c108&c109)^a68)&M
 s[2],s[1],s[0]=s[1],s[0],n3;s[5],s[4],s[3]=s[4],s[3],n1;s[9],s[8],s[7],s[6]=s[8],s[7],s[6],n2
 s[10],s[11],s[12],s[13]=s[11],s[12],s[13],s[10];s[14],s[15],s[16],s[17]=s[15],s[16],s[17],s[14];return z
def krey32_init(kw,vw):
 rk0,rk1,rk2=br32(kw[0]),br32(kw[1]),br32(kw[2]);rv0,rv1,rv2,rv3=br32(vw[0]),br32(vw[1]),br32(vw[2]),br32(vw[3])
 s=[rk0,rk1,rk2&0xFFFFFFF8,rv0,rv1,rv2&0xFFFFF000,((rv2<<20)|(rv3>>12))&M,((rv3<<20)|0xFFFFF)&M,M,0xFFFC0000,kw[0],kw[1],kw[2],kw[3],vw[0],vw[1],vw[2],vw[3]]
 for _ in range(36):krey32_step(s)
 return s
PM=(0xfabd5ed5,0x62150240,0x56bdbfbc,0x60051200,0x40011200,0x40010000)
PV=(0xb21d5e41,0x02010040,0x14111f08,0x60041200,0x40000200,0x00000000)
def unpack_b5(z0,z1,z2,z3):
 u0=((((z0>>0)&1)<<1)|(((z0>>1)&1)<<3)|(((z0>>2)&1)<<5)|(((z0>>3)&1)<<8)|(((z0>>4)&1)<<13)|(((z0>>5)&1)<<15)|(((z0>>6)&1)<<17)|(((z0>>7)&1)<<22)|(((z0>>8)&1)<<24)|(((z0>>9)&1)<<26))|0xb21d5e41
 u1=(((z0>>10)&0x3f)|(((z0>>16)&3)<<7)|(((z0>>18)&0x3f)<<10)|(((z0>>24)&1)<<17)|(((z0>>25)&1)<<19)|(((z0>>26)&0xf)<<21)|(((z0>>30)&3)<<26)|((z1&1)<<28)|(((z1>>1)&1)<<31))|0x02010040
 u2=(((z1>>2)&3)|(((z1>>4)&1)<<6)|(((z1>>5)&1)<<14)|(((z1>>6)&1)<<17)|(((z1>>7)&1)<<22)|(((z1>>8)&1)<<24)|(((z1>>9)&1)<<27)|(((z1>>10)&1)<<29)|(((z1>>11)&1)<<31))|0x14111f08
 u3=(((z1>>12)&0x1ff)|(((z1>>21)&3)<<10)|(((z1>>23)&7)<<13)|(((z1>>26)&1)<<17)|(((z1>>27)&0x1f)<<19)|((z2&0x1f)<<24)|(((z2>>5)&1)<<31))|0x60041200
 u4=(((z2>>6)&0x1ff)|(((z2>>15)&3)<<10)|(((z2>>17)&7)<<13)|(((z2>>20)&0xfff)<<17)|((z3&1)<<29)|(((z3>>1)&1)<<31))|0x40000200
 u5=(((z3>>2)&0xffff)|(((z3>>18)&0x1fff)<<17)|(((z3>>31)&1)<<31))
 return u0,u1,u2,u3,u4,u5
def did_t(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;a=t7^t1^t6;b=t8^t1^p8^t6
 return(b<<1)|(a^b)
def rc_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;c8=p8^(t1&t2&t3)
 return 4|(t0<<3)|((t0^1)<<4)|(0xE0 if t1 else 0)|(t2<<8)|(t3<<9)|(0xC00 if c8 else 0)|((c8^1)<<12)|(t4<<13)|((t4^1)<<14)|(t5<<16)|(0x60000 if not t5 else 0)|(3<<20)|(0xC00000 if t6 else 0)|((t6^1)<<24)|(0x1E000000 if t7 else 0)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)
def vvu_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3
 v=(t0<<2)|((t1^1)<<4)|(t1<<5)|((1^t1^t2)<<7)|(0x300 if not p8 else 0)|(p8<<10)|(t4<<12)|(0x18000 if not t5 else 0)|(t5<<18)|((t6^1)<<21)|(t6<<22)|(0x3000000 if not t7 else 0)|(t7<<26)|((t8^1)<<29)|(t8<<30)
 return(~v)&X12
def chk_t(t):
 d=did_t(t);d11=D11[d];d12=(rc_t(t)-D4R)&M;vv=vvu_t(t)
 t0=t&1;t1=(t>>1)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1
 ub0=(vv&0xB4)|9;ub1=((vv>>8)&0x97)|0x20
 ub2=((vv>>16)&0x65)|((1^t1^t7)<<1)|8|((1^t1^t6)<<4)|((t0^t1^t6^t7)<<7)
 ub3=((vv>>24)&0x67)|((1^t5^t8)<<3)|16|((1^t5^t7)<<7)
 w12=(~(ub0|(ub1<<8)|(ub2<<16)|(ub3<<24)))&M
 return d,int(((s0((w12+d12)&M)-s0(w12)+2*d11)&M)==0)
def chk_w16_cancel(d):
 # Genuine FIPS-pinned SHA-256 s0/s1 differential cancellation on W[16] -> dW[15] & dW[11]
 w16=W16T[d];ok0=((s0((w16+B31)&M)-s0(w16)+DW15)&M)==0;ok1=((s1((w16+B31)&M)-s1(w16)+D11[d])&M)==0
 return int(ok0 and ok1)
def rt(sb,ti):
 fips_ok=fips_sha256_empty_ok()
 t_s=struct.unpack('<H',sb[:2])[0]&511;d_s,ok_s=chk_t(t_s)
 w16_ok=chk_w16_cancel(d_s)
 # Live seeded B5_K20 Phase-1 outer sampling probe (diagnostic only, NOT unbiased estimator of 2^-83!)
 ws=struct.unpack('<8I',(sb*2)[:32]);ks=krey32_init(ws[:4],((ws[4]^ti)&M,ws[5],ws[6],ws[7]))
 n_out=64 if ti==0 else 16;mbad=0;d_hist=[0,0,0,0];parity_hits=0
 for _ in range(n_out):
  zs=[krey32_step(ks)for _ in range(4)];u=unpack_b5(*zs)
  if any((u[i]&PM[i])!=PV[i]for i in range(6)):mbad+=1
  tj=zs[0]&511;dj,pj=chk_t(tj);d_hist[dj]+=1;parity_hits+=pj
  # Also check live W[16] differential cancellation driven by outer's branch
  if not chk_w16_cancel(dj):mbad+=1
 if ti==0:
  cnt=[0,0,0,0];bad=0;wbad=0
  for t in range(512):
   d,ok=chk_t(t);cnt[d]+=1;bad+=1-ok
  for d in range(4):wbad+=1-chk_w16_cancel(d)
  ok_all=int(fips_ok and cnt==[128,128,128,128] and bad==0 and wbad==0 and mbad==0 and parity_hits==n_out and ok_s and w16_ok)
  return{'exploratory_h4_only':1,'fips_empty_ok':fips_ok,'balanced_128':int(cnt==[128,128,128,128]),'parity_bad':bad,'w16_s0s1_cancel_ok':int(wbad==0),'live_outers':n_out,'live_mask_bad':mbad,'live_parity_hits':parity_hits,'live_did_min':min(d_hist),'complete':ok_all}
 ok_all=int(fips_ok and ok_s and w16_ok and mbad==0 and parity_hits==n_out)
 return{'exploratory_h4_only':1,'fips_empty_ok':fips_ok,'t9':t_s,'did':d_s,'parity_ok':ok_s,'w16_s0s1_cancel_ok':w16_ok,'live_outers':n_out,'live_mask_bad':mbad,'live_parity_hits':parity_hits,'complete':ok_all}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
