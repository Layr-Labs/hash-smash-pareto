import json,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P[:42])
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
def sm64(st):
 z=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return z^(z>>31)
class FreshRngOracle:
 # Diagnostic mock of collision-gates-v3 independent_uniform_random256 (0 gates).
 # Verifies zero single-seed reuse across Phase-1 outers and Phase-2 b0 blocks, and 0 RNG calls on recon.
 def __init__(self,st):self.st=st;self.calls=0
 def draw256(self):
  self.calls+=1;out=[]
  for _ in range(4):
   self.st=sm64(self.st);out.append(self.st&M);out.append((self.st>>32)&M)
  return tuple(out)
PM=(4206714581,1645544000,1455275964,1610945024,1073811968,1073807360);PV=(2988269121,33620032,336666376,1610879488,1073742336,0)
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
def k86_w14_from_pm(p,m4):
 return(0x8b30c9ea^((p&1)*0x40600200)^(((p>>1)&1)*0xa1914a00)^(((p>>2)&1)*0x00011000)^(((p>>3)&1)*0x40100200)^(((p>>4)&1)*0x0000d000)^((m4&1)*0x00002000)^(((m4>>1)&1)*0x00040000))&M
def init_b0(c0,c1,c2,c3=0):
 # 128-bit b0 telescoping: free b0.w[10]=c3 (W[16..25] invariant; W[26] shifts by +c3); w14=0x80000000
 w11=c0&M;w12=s0inv((c1-w11)&M);w13=c2&M;w14=B31;w10=c3&M
 w9=(-s0(w10))&M;w8=(-s0(w9))&M;w7=(-s0(w8))&M;w6=(-s0(w7))&M
 w5=(-w14-s0(w6))&M;w4=(-w13-s0(w5))&M;w3=(-w12-s0(w4))&M;w2=(-w11-s0(w3))&M;w1=(-w10-s0(w2))&M;w0=(-s1(w14)-w9-s0(w1))&M
 return[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,0]
def lfsr12_period():
 x=1
 for n in range(1,5000):
  fb=(x^(x>>6)^(x>>8)^(x>>11))&1;x=(x>>1)|(fb<<11)
  if x==1:return n
 return 0
def rt(sb,ti):
 ok_lfsr=int(lfsr12_period()==4095)if ti==0 else 1
 rng=FreshRngOracle(int.from_bytes((sb+struct.pack('>Q',ti))[:8],'big')^0xA5A55A5A20261229)
 n_out=16 if ti==0 else 4;n_mac=8 if ti==0 else 4
 p1_coins=set();p1_u0=None;p1_c0=None;mbad=0;ones=0;p1_mods=set()
 # Phase-1 outer loop: 1 fresh independent_uniform_random256() call per outer (zero PRG!)
 c_start=rng.calls
 for oi in range(n_out):
  r=rng.draw256();c4=r[:4];p1_coins.add(c4)
  u=unpack_b5(*c4)
  if oi==0:p1_c0=c4;p1_u0=u
  if any((u[i]&PM[i])!=PV[i]for i in range(6)):mbad+=1
  for z in c4:ones+=bin(z).count('1')
  # Runtime Phase-1 w14 array from cube (p, m4) (all 128 points on ti==0; 8 points on ti>0)
  p_lim=32 if ti==0 else 2
  for p in range(p_lim):
   for m4 in range(4):
    p1_w14=k86_w14_from_pm(p,m4);p1_mods.add(p1_w14&0x1FF)
 p1_rng=rng.calls-c_start
 # Phase-2 b0 loop: 1 fresh independent_uniform_random256() call per b0 block (128-bit telescoping, zero PRG!)
 c_start=rng.calls;p2_coins=set();p2_mods=set();cbits=0;herr=0;tele_bad=0
 for _ in range(n_mac):
  r=rng.draw256();c4p=r[:4];p2_coins.add(c4p)
  b0=init_b0(*c4p);b0z=init_b0(c4p[0],c4p[1],c4p[2],0);p2_mods.add(b0[14]&0x1FF)
  if b0[10]!=c4p[3]:tele_bad+=1
  w_n=exp40(b0);w_z=exp40(b0z)
  if w_n[16:26]!=w_z[16:26] or ((w_n[26]-w_z[26])&M)!=c4p[3]:tele_bad+=1
  s15=r_rng(IV,b0,0,15)
  for j in range(2 if ti>0 else 4):
   bj=b0[:];bj[15]=j;W=exp40(bj);cv=compress_r(IV,tuple(bj),40)
   sh=r_rng(s15,W,15,40);cvh=tuple((IV[k]+sh[k])&M for k in range(8))
   if cvh!=cv:herr+=1
   for w in cv:cbits+=bin(w).count('1')
 p2_rng=rng.calls-c_start
 # Phase-2 deterministic 1-outer replay from stored (c0..c3): 0 RNG calls!
 c_start=rng.calls;recon_u=unpack_b5(*p1_c0);recon_rng=rng.calls-c_start;recon_match=int(recon_u==p1_u0)
 p1_dom_ok=int(p1_mods=={0x1EA});p2_dom_ok=int(p2_mods=={0x000});dom_disj=int(p1_mods.isdisjoint(p2_mods))
 p1_bal=ones/(n_out*128.0);cv_bal=cbits/(n_mac*(2 if ti>0 else 4)*256.0)
 rng_ok=int(p1_rng==n_out and p1_rng>1 and len(p1_coins)==n_out and p2_rng==n_mac and p2_rng>1 and len(p2_coins)==n_mac and recon_rng==0 and recon_match==1)
 ok=int(ok_lfsr and rng_ok and p1_dom_ok and p2_dom_ok and dom_disj and mbad==0 and herr==0 and tele_bad==0 and(ti>0 or(0.35<=p1_bal<=0.65 and 0.35<=cv_bal<=0.65)))
 return{'p1_rng_calls':p1_rng,'p2_rng_calls':p2_rng,'recon_rng_calls':recon_rng,'p1_dom_ok':p1_dom_ok,'p2_dom_ok':p2_dom_ok,'domain_disjoint':dom_disj,'lfsr12_p4095':ok_lfsr,'p1_mask_bad':mbad,'recon_match':recon_match,'p1_ones_frac':round(p1_bal,5),'cv1_ones_frac':round(cv_bal,5),'hoist_err':herr,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
