import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**.5)%1)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1/3))%1)*(1<<32))for p in _P[:42])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r_rng(st,W,lo,hi):
 for r in range(lo,hi):st=stp(st,W[r],r)
 return st
def exp40(b):
 W=list(b)
 for t in range(16,40):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 return W
def compress_r(cv,blk,nr):
 W=list(blk)
 for t in range(16,nr):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 s=r_rng(cv,W,0,nr);return tuple((cv[i]+s[i])&M for i in range(8))

rotl=lambda x,n:((x<<n)|(x>>(32-n)))&M
def qr(s,a,b,c,d):
 s[a]=(s[a]+s[b])&M;s[d]=rotl(s[d]^s[a],16);s[c]=(s[c]+s[d])&M;s[b]=rotl(s[b]^s[c],12)
 s[a]=(s[a]+s[b])&M;s[d]=rotl(s[d]^s[a],8);s[c]=(s[c]+s[d])&M;s[b]=rotl(s[b]^s[c],7)
def chacha20_block(kb,cw):
 st=[0x61707865,0x3320646e,0x79622d32,0x6b206574]+list(struct.unpack('<8I',kb))+list(cw);x=st[:]
 for _ in range(10):
  qr(x,0,4,8,12);qr(x,1,5,9,13);qr(x,2,6,10,14);qr(x,3,7,11,15)
  qr(x,0,5,10,15);qr(x,1,6,11,12);qr(x,2,7,8,13);qr(x,3,4,9,14)
 return[(x[i]+st[i])&M for i in range(16)]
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
def derive_key(sb):
 if len(sb)==32:return sb
 raw=(sb*(32//max(1,len(sb))+1))[:32]
 return struct.pack('<8I',*chacha20_block(raw,(0x42690001,0,0,0))[:8])

RFC_KEY=bytes(range(32));RFC_NONCE=bytes.fromhex('000000090000004a00000000');RFC_W0=0xE4E7F110
PM=[4206714581, 1645544000, 1455275964, 1610945024, 1073811968, 1073807360];PV=[2988269121, 33620032, 336666376, 1610879488, 1073742336, 0]
S0I=(0x185744e9,0x30ae89d2,0x615d13a4,0xdaed63a1,0x9cd03a8e,0x08fdcc39,0x11fb9872,0x23f730e4,0x5fb92521,0xbf724a42,0x57ee6948,0xafdcd290,0x76b358ec,0xf531f531,0xc36917ae,0xb78f9679,0x4615d13e,0x947ce695,0x19a4740f,0x2b1facf7,0x4e681d07,0x84877ee7,0x385344eb,0x70a689d6,0xf91a5745,0xc36917af,0xb78f967b,0x4615d13a,0x8c2ba274,0x290afdcd,0x4a42bf73,0x94857ee6)
def s0inv(y):
 x=0
 for j in range(32):
  if(y>>j)&1:x^=S0I[j]
 return x
def unpack_b5(z0,z1,z2,z3):
 u0=((((z0>>0)&1)<<1)|(((z0>>1)&1)<<3)|(((z0>>2)&1)<<5)|(((z0>>3)&1)<<8)|(((z0>>4)&1)<<13)|(((z0>>5)&1)<<15)|(((z0>>6)&1)<<17)|(((z0>>7)&1)<<22)|(((z0>>8)&1)<<24)|(((z0>>9)&1)<<26))|0xb21d5e41
 u1=(((z0>>10)&0x3f)|(((z0>>16)&3)<<7)|(((z0>>18)&0x3f)<<10)|(((z0>>24)&1)<<17)|(((z0>>25)&1)<<19)|(((z0>>26)&0xf)<<21)|(((z0>>30)&3)<<26)|((z1&1)<<28)|(((z1>>1)&1)<<31))|0x02010040
 u2=(((z1>>2)&3)|(((z1>>4)&1)<<6)|(((z1>>5)&1)<<14)|(((z1>>6)&1)<<17)|(((z1>>7)&1)<<22)|(((z1>>8)&1)<<24)|(((z1>>9)&1)<<27)|(((z1>>10)&1)<<29)|(((z1>>11)&1)<<31))|0x14111f08
 u3=(((z1>>12)&0x1ff)|(((z1>>21)&3)<<10)|(((z1>>23)&7)<<13)|(((z1>>26)&1)<<17)|(((z1>>27)&0x1f)<<19)|((z2&0x1f)<<24)|(((z2>>5)&1)<<31))|0x60041200
 u4=(((z2>>6)&0x1ff)|(((z2>>15)&3)<<10)|(((z2>>17)&7)<<13)|(((z2>>20)&0xfff)<<17)|((z3&1)<<29)|(((z3>>1)&1)<<31))|0x40000200
 u5=(((z3>>2)&0xffff)|(((z3>>18)&0x1fff)<<17)|(((z3>>31)&1)<<31))
 return u0,u1,u2,u3,u4,u5
def init_b0(c0,c1,c2):
 w11=c0&M;w12=s0inv((c1-w11)&M);w13=c2&M;w14=B31
 w5=(-w14)&M;w4=(-w13-s0(w5))&M;w3=(-w12-s0(w4))&M;w2=(-w11-s0(w3))&M;w1=(-s0(w2))&M;w0=(-s1(w14)-s0(w1))&M
 return[w0,w1,w2,w3,w4,w5,0,0,0,0,0,w11,w12,w13,w14,0]
def pcorr(xs,ys):
 n=len(xs);mx=sum(xs)/n;my=sum(ys)/n;dx=[x-mx for x in xs];dy=[y-my for y in ys]
 vx=sum(x*x for x in dx);vy=sum(y*y for y in dy)
 return sum(dx[i]*dy[i]for i in range(n))/math.sqrt(vx*vy)if vx>0 and vy>0 else 0.0
def rt(sb,ti):
 ok_kat=int(chacha20_block(RFC_KEY,(1,)+struct.unpack('<3I',RFC_NONCE))[0]==RFC_W0)
 cw14=struct.unpack('<I',sb[:4])[0];w14_p2=((cw14<<1)|1)&M
 ok_dom=int((w14_p2&1)==1 and(w14_p2&0x1FF)!=0x1EA)
 key=derive_key(sb);coins=struct.unpack('<8I',key)
 cb=chacha20_block(key,(ti&M,1,0,0))
 n_out=8 if ti==0 else 2;ones=m0=m1=jn=mbad=0;prev_b=None;lag_eq=0;tot_b=0
 for half in(0,8):
  ks=krey32_init(cb[half:half+4],cb[half+4:half+8])
  for _ in range(n_out):
   zs=[krey32_step(ks)for _ in range(4)];u=unpack_b5(*zs)
   if any((u[i]&PM[i])!=PV[i]for i in range(6)):mbad+=1
   for z in zs:
    ones+=bin(z).count('1');f0=int((z&3)==0);f1=int(((z>>2)&3)==0);m0+=f0;m1+=f1;jn+=(f0&f1)
    for b in range(32):
     cur=(z>>b)&1
     if prev_b is not None:lag_eq+=int(cur==prev_b);tot_b+=1
     prev_b=cur
 b0=init_b0(ti^coins[0],coins[1],coins[2]);dom_bad=int((b0[14]&0x1FF)!=0 or(b0[14]&0x1FF)==0x1EA)
 s15=r_rng(IV,b0,0,15);nd=16 if ti==0 else 8;cv0=[];cv4=[];cbits=0;herr=0
 for j in range(nd):
  bj=b0[:];bj[15]=j;W=exp40(bj);cv=compress_r(IV,tuple(bj),40)
  sh=r_rng(s15,W,15,40);cvh=tuple((IV[k]+sh[k])&M for k in range(8))
  if cvh!=cv:herr+=1
  cv0.append(cv[0]/2**32);cv4.append(cv[4]/2**32)
  for w in cv:cbits+=bin(w).count('1')
 kr_bal=ones/(n_out*256.0);cv_bal=cbits/(nd*256.0);c04=pcorr(cv0,cv4)
 ok=int(ok_kat and ok_dom and mbad==0 and dom_bad==0 and herr==0 and(ti>0 or(0.38<=kr_bal<=0.62 and 0.38<=cv_bal<=0.62)))
 return{'rfc8439_ok':ok_kat,'domain_disjoint':ok_dom,'n_krey_words':n_out*8,'ones_cnt':ones,'marg0_lo2':m0,'marg1_lo2':m1,'joint_lo2':jn,'kr_ones_frac':round(kr_bal,5),'kr_lag1_eq':round(lag_eq/max(1,tot_b),4),'kr_mask_bad':mbad,'n_cv1':nd,'cv1_ones_frac':round(cv_bal,5),'cv1_c04_corr':round(c04,4),'dom_bad':dom_bad,'hoist_err':herr,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
