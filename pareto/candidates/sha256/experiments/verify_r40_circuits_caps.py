import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251,257,263,269,271,277,281,283,293,307,311)
IV=tuple(int(((p**0.5)%1.0)*(1<<32))for p in _P[:8])
K=tuple(int(((p**(1.0/3.0))%1.0)*(1<<32))for p in _P)
W16T=(0x23c28417,0x23828515,0x23828415,0x23c28517)
S0I=(0x185744e9,0x30ae89d2,0x615d13a4,0xdaed63a1,0x9cd03a8e,0x08fdcc39,0x11fb9872,0x23f730e4,0x5fb92521,0xbf724a42,0x57ee6948,0xafdcd290,0x76b358ec,0xf531f531,0xc36917ae,0xb78f9679,0x4615d13e,0x947ce695,0x19a4740f,0x2b1facf7,0x4e681d07,0x84877ee7,0x385344eb,0x70a689d6,0xf91a5745,0xc36917af,0xb78f967b,0x4615d13a,0x8c2ba274,0x290afdcd,0x4a42bf73,0x94857ee6)
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def s0(x):return(rr(x,7)^rr(x,18)^(x>>3))&M
def s1(x):return(rr(x,17)^rr(x,19)^(x>>10))&M
def S0(x):return(rr(x,2)^rr(x,13)^rr(x,22))&M
def S1(x):return(rr(x,6)^rr(x,11)^rr(x,25))&M
def ch(e,f,g):return g^(e&(f^g))
def mj(a,b,c):return(a&b)^(a&c)^(b&c)
def stp(st,w,r):
 a,b,c,d,e,f,g,h=st
 t1=(h+S1(e)+ch(e,f,g)+K[r]+w)&M;t2=(S0(a)+mj(a,b,c))&M
 return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def inv_stp(st,w,r):
 a1,b1,c1,d1,e1,f1,g1,h1=st
 a,b,c,e,f,g=b1,c1,d1,f1,g1,h1
 t1=(a1-S0(a)-mj(a,b,c))&M
 return(a,b,c,(e1-t1)&M,e,f,g,(t1-S1(e)-ch(e,f,g)-K[r]-w)&M)
def fips_ok():
 w=[B31]+[0]*15
 for t in range(16,64):w.append((s1(w[t-2])+w[t-7]+s0(w[t-15])+w[t-16])&M)
 st=IV
 for r in range(64):st=stp(st,w[r],r)
 return int(tuple((IV[i]+st[i])&M for i in range(8))==(0xe3b0c442,0x98fc1c14,0x9afbf4c8,0x996fb924,0x27ae41e4,0x649b934c,0xa495991b,0x7852b855))
def sm64(st):
 z=(st+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
 z=((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF
 return z^(z>>31)
def s0i(y):
 x=0
 for j in range(32):
  if(y>>j)&1:x^=S0I[j]
 return x
def init_b0(c0,c1,c2,c3):
 w11=c0&M;w12=s0i((c1-w11)&M);w13=c2&M;w14=B31;w10=c3&M
 w9=(-s0(w10))&M;w8=(-s0(w9))&M;w7=(-s0(w8))&M;w6=(-s0(w7))&M
 w5=(-w14-s0(w6))&M;w4=(-w13-s0(w5))&M;w3=(-w12-s0(w4))&M;w2=(-w11-s0(w3))&M;w1=(-w10-s0(w2))&M;w0=(-s1(w14)-w9-s0(w1))&M
 return[w0,w1,w2,w3,w4,w5,w6,w7,w8,w9,w10,w11,w12,w13,w14,0]
def p2_a38(st15,b0,w15):
 W=list(b0);W[15]=w15
 for t in range(16,39):W.append((s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M)
 a,b,c,d,e,f,g,h=st15
 for r in range(15,39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+W[r])&M;t2=(S0(a)+mj(a,b,c))&M
  a,b,c,d,e,f,g,h=(t1+t2)&M,a,b,c,(d+t1)&M,e,f,g
 return a
def unpack_b5(z0,z1,z2,z3):
 u0=((((z0>>0)&1)<<1)|(((z0>>1)&1)<<3)|(((z0>>2)&1)<<5)|(((z0>>3)&1)<<8)|(((z0>>4)&1)<<13)|(((z0>>5)&1)<<15)|(((z0>>6)&1)<<17)|(((z0>>7)&1)<<22)|(((z0>>8)&1)<<24)|(((z0>>9)&1)<<26))|0xb21d5e41
 u1=(((z0>>10)&0x3f)|(((z0>>16)&3)<<7)|(((z0>>18)&0x3f)<<10)|(((z0>>24)&1)<<17)|(((z0>>25)&1)<<19)|(((z0>>26)&0xf)<<21)|(((z0>>30)&3)<<26)|((z1&1)<<28)|(((z1>>1)&1)<<31))|0x02010040
 u2=(((z1>>2)&3)|(((z1>>4)&1)<<6)|(((z1>>5)&1)<<14)|(((z1>>6)&1)<<17)|(((z1>>7)&1)<<22)|(((z1>>8)&1)<<24)|(((z1>>9)&1)<<27)|(((z1>>10)&1)<<29)|(((z1>>11)&1)<<31))|0x14111f08
 u3=(((z1>>12)&0x1ff)|(((z1>>21)&3)<<10)|(((z1>>23)&7)<<13)|(((z1>>26)&1)<<17)|(((z1>>27)&0x1f)<<19)|((z2&0x1f)<<24)|(((z2>>5)&1)<<31))|0x60041200
 u4=(((z2>>6)&0x1ff)|(((z2>>15)&3)<<10)|(((z2>>17)&7)<<13)|(((z2>>20)&0xfff)<<17)|((z3&1)<<29)|(((z3>>1)&1)<<31))|0x40000200
 u5=(((z3>>2)&0xffff)|(((z3>>18)&0x1fff)<<17)|(((z3>>31)&1)<<31))
 return u0,u1,u2,u3,u4,u5
def k86_w14(p,m4):
 return(0x8b30c9ea^((p&1)*0x40600200)^(((p>>1)&1)*0xa1914a00)^(((p>>2)&1)*0x00011000)^(((p>>3)&1)*0x40100200)^(((p>>4)&1)*0x0000d000)^((m4&1)*0x00002000)^(((m4>>1)&1)*0x00040000))&M
def w15_of(k):
 k&=0xFFFF;return((k>>14)<<16)|(((k>>6)&0xFF)<<18)|((k&0x3F)<<26)
def sim_dedup_pad(raw_keys,m_sim,golden=True):
 # Mirrors p1_has_core + phase1_sort_and_pack_ef in r40_k86_r1d_w1.c
 kept=[]
 for x in raw_keys:
  if x not in kept and len(kept)<m_sim:kept.append(x)
 if golden:
  pad=0x9E3779B9;rem=m_sim
  while len(kept)<m_sim:
   while rem>0 and(pad in kept):pad=(pad+1)&M;rem-=1
   kept.append(pad);pad=(pad+0x9E3779B9)&M
 else:
  while len(kept)<m_sim:kept.append(kept[0])
 kept.sort();return sum(1 for i in range(len(kept)-1)if kept[i]==kept[i+1])
def a38_diag(sb,ti):
 # Live H2 diagnostic: unmodified 39R Phase-2 a38 uniformity, intra-b0 independence,
 # draw_t8 collision ratio, a38-only dedup + 0x9E3779B9 pad (cc=0), and B5_K20-shaped core check.
 f_ok=fips_ok()
 bk=init_b0(0x11223344,0x55667788,0x99aabbcc,0xddeeff01);sk=IV
 for r in range(15):sk=stp(sk,bk[r],r)
 kat_ok=int(p2_a38(sk,bk,0)==0x7d83db17 and p2_a38(sk,bk,0x10000)==0x8a5fac4e)
 st=int.from_bytes((sb+struct.pack('>Q',ti))[:8],'big')^0x9E3779B920261229
 c4=[]
 for _ in range(2):st=sm64(st);c4.append(st&M);c4.append((st>>32)&M)
 b0=init_b0(*c4);dom_ok=int((b0[14]&0x1FF)==0x000)
 st15=IV
 for r in range(15):st15=stp(st15,b0[r],r)
 st=sm64(st);base=st&0xFFFF;n=256
 ws=[w15_of(base+i)for i in range(n)]
 seq=[p2_a38(st15,b0,w)for w in ws]
 bc=[0]*32;bsum=0;blo=[0]*64;bhi=[0]*64;t8=[0]*256
 for x in seq:
  bsum+=bin(x).count('1');blo[x&63]+=1;bhi[(x>>26)&63]+=1;t8[x&0xFF]+=1
  for b in range(32):bc[b]+=(x>>b)&1
 bmean=bsum/float(n);bdev=max(abs(c/float(n)-0.5)for c in bc)
 strides=(1,2,4,8,16,32,64,128);px=0
 for d in strides:
  for i in range(n):px+=bin(seq[i]^seq[i^d]).count('1')
 pxm=px/float(n*len(strides))
 hx=0
 for hd in(1<<16,1<<24):
  for i in range(32):hx+=bin(seq[i]^p2_a38(st15,b0,ws[i]^hd)).count('1')
 hxm=hx/64.0
 lag=sum(32-bin(seq[i]^seq[i+1]).count('1')for i in range(n-1))/float((n-1)*32)
 bm=n/64.0;vlo=sum((c-bm)**2 for c in blo)/63.0/bm;vhi=sum((c-bm)**2 for c in bhi)/63.0/bm;bvm=max(vlo,vhi)
 mbkt=max(max(blo),max(bhi))
 col_r=sum(c*(c-1)//2 for c in t8)/(n*(n-1)/512.0);dups32=n-len(set(seq))
 # B5_K20-endpoint-shaped retained-core A38_cv targets (w14&0x1FF==0x1EA, w15=0xb0577440, w16=W16T[did],
 # S_16 from unpack_b5 + A16_M/E16_M inverted r=16..0 with random w[4..13]; not full 2^-83 M_L||M_R pairs).
 m=128;cores=[];ct8=[0]*256;cbits=0;p1_dom=1
 for _ in range(m):
  zs=[]
  for _ in range(2):st=sm64(st);zs.append(st&M);zs.append((st>>32)&M)
  A15,AL14,EL15,EL14,ER13,AL13=unpack_b5(*zs);EL13=(ER13+0x7ffffe00)&M
  st=sm64(st);did=st&3;p=(st>>2)&31;m4=(st>>7)&3;w16=W16T[did];w14=k86_w14(p,m4)
  if(w14&0x1FF)!=0x1EA:p1_dom=0
  s=((0x9e3abecc+K[16]+w16)&M,A15,AL14,AL13,(0xe1796865+K[16]+w16)&M,EL15,EL14,EL13)
  s=inv_stp(s,w16,16);s=inv_stp(s,0xb0577440,15);s=inv_stp(s,w14,14)
  for r in range(13,-1,-1):
   if(r&1)==1:st=sm64(st);wr=st&M
   else:wr=(st>>32)&M
   s=inv_stp(s,wr,r)
  a38c=(s[1]-IV[1])&M;cores.append(a38c);ct8[a38c&0xFF]+=1;cbits+=bin(a38c).count('1')
 cmean=cbits/float(m)
 chits=sum(ct8[x&0xFF]for x in seq)/(n*m/256.0)
 cxor=sum(bin(seq[i]^cores[i%m]).count('1')for i in range(n))/float(n)
 # Live a38-only dedup + 0x9E3779B9 golden-ratio pad (with 1 injected duplicate core) + slot-0 negative control
 raw=cores[:64]+[cores[0]];cc_dups=sim_dedup_pad(raw,128,True);neg_dups=sim_dedup_pad(raw,128,False)
 ok=int(f_ok and kat_ok and dom_ok and p1_dom and 14.8<=bmean<=17.2 and bdev<=0.19 and 14.5<=pxm<=17.5 and 13.5<=hxm<=18.5 and 0.45<=lag<=0.55 and 0.30<=vlo<=2.25 and 0.30<=vhi<=2.25 and mbkt<=18 and 0.45<=col_r<=1.65 and dups32<=1 and 14.2<=cmean<=17.8 and 0.45<=chits<=1.65 and 14.8<=cxor<=17.2 and cc_dups==0 and neg_dups>0)
 return{'fips_ok':f_ok,'bmean':round(bmean,4),'bdev':round(bdev,4),'pxm':round(pxm,4),'hxm':round(hxm,4),'lag':round(lag,4),'bvm':round(bvm,4),'col_r':round(col_r,4),'cc_dups':cc_dups,'chits':round(chits,4),'cxor':round(cxor,4),'ok':ok}
class DG:
 def __init__(s):s.g=[];s.n=0
 def I(s):s.n+=1;return('I',s.n)
 def X(s,a,b):s.g.append(('X',a,b));return('G',len(s.g)-1)
 def A(s,a,b):s.g.append(('A',a,b));return('G',len(s.g)-1)
 def O(s,a,b):s.g.append(('O',a,b));return('G',len(s.g)-1)
 def N(s,a):return('N',a)
 def ev(s,node,inp):
  memo={}
  def f(x):
   t=x[0]
   if t=='I':return inp[x[1]-1]
   if t=='N':return f(x[1])^1
   i=x[1]
   if i not in memo:
    op,a,b=s.g[i];va,vb=f(a),f(b);memo[i]=(va^vb)if op=='X'else((va&vb)if op=='A'else(va|vb))
   return memo[i]
  return f(node)
def syn_cas(kc,ks):
 d=DG();a=[d.I()for _ in range(ks)];b=[d.I()for _ in range(ks)];lc=ks-kc
 dv=[d.X(a[i],b[i])for i in range(ks)];gt=d.A(a[lc],dv[lc])
 for i in range(lc+1,ks):gt=d.X(gt,d.A(dv[i],d.X(a[i],gt)))
 lo=[];hi=[]
 for i in range(ks-1):m=d.A(dv[i],gt);lo.append(d.X(a[i],m));hi.append(d.X(b[i],m))
 lo.append(d.A(a[ks-1],b[ks-1]));hi.append(d.X(lo[-1],dv[ks-1]))
 return d,lo,hi
def syn_adj6(kc=18,sh=14,am=6):
 d=DG()
 def eqk(x,y):
  t=d.N(d.X(x[0],y[0]))
  for i in range(1,len(x)):t=d.A(t,d.N(d.X(x[i],y[i])))
  return t
 tops=[[d.I()for _ in range(kc)]for _ in range(am+1)];los=[[d.I()for _ in range(sh)]for _ in range(am+1)]
 ts=[d.I()for _ in range(am-1)]+[eqk(tops[am-1],tops[am])];sb=ts[0];hit=d.A(sb,eqk(los[0],los[1]))
 for j in range(1,am):sb=d.A(sb,ts[j]);hit=d.O(hit,d.A(sb,eqk(los[0],los[j+1])))
 return d,hit
def oe_sort_g16(n):
 c=(n//16)*60;p=16
 while p<n:
  b=p<<1;c+=(n//b)*p;k=p>>1
  while k>0:c+=(n//b)*len(range(k,b-k,k<<1))*k;k>>=1
  p<<=1
 return c
def oe_merge_v(mc,wd,P):
 vo=P-mc;vt=P+wd;c=vt-P-vo;k=P>>1
 while k>0:
  for s in range(k,2*P-k,k<<1):
   vl=max(s,vo);vh=min(s+k,vt-k)
   if vh>vl:c+=vh-vl
  k>>=1
 return c
def pois_ge(l,k):
 s=0.0;t=math.exp(-l)
 for i in range(k):s+=t;t*=l/(i+1)
 return 1.0-s
_CD,_CL,_CH=syn_cas(18,32);_AD,_AH=syn_adj6(18,14,6)
def rt(sb,ti):
 buf=(sb*2)[:32]
 av,bv=struct.unpack('<II',buf[:8]);inp=[(av>>i)&1 for i in range(32)]+[(bv>>i)&1 for i in range(32)]
 lo=sum(_CD.ev(x,inp)<<i for i,x in enumerate(_CL));hi=sum(_CD.ev(x,inp)<<i for i,x in enumerate(_CH))
 ok_c=int(((av>>14)<=(bv>>14)and(lo,hi)==(av,bv))or((av>>14)>(bv>>14)and(lo,hi)==(bv,av)))
 ks=sorted(struct.unpack('<7I',buf[:28]))
 if ti&1:ks[(ti%6)+1]=ks[0];ks.sort()
 ti_b=[int((ks[j]>>14)==(ks[j+1]>>14))for j in range(5)]
 ain=[b for j in range(7)for b in((ks[j]>>(14+i))&1 for i in range(18))]+[b for j in range(7)for b in((ks[j]>>i)&1 for i in range(14))]+ti_b
 ok_a=int(_AD.ev(_AH,ain)==int(any(ks[0]==ks[j]for j in range(1,7))))
 d=a38_diag(sb,ti)
 if ti==0:
  sc=oe_sort_g16(16384);mc=oe_merge_v(4352,2944,8192)
  fn=pois_ge((34816+16384)/262144,6);fnc=pois_ge((4352+2944)/32768,6)
  q=(4352-2)/34816;t=8960/65536.0;ef=8*math.exp(-34816*(q*math.log(q/t)+(1-q)*math.log((1-q)/(1-t))))
  e_ef_lo=(4*16384*34816/(1<<32)*(1+4351/65536)+0.1797*(4351/65536))*(1<<85)/1e24
  ef_ratio=67.0/e_ef_lo
  ok_cap=int(sc==758783 and mc==43457 and len(_CD.g)==179 and len(_AD.g)==213 and fn<=1e-6 and fnc<=1e-6 and ef<=1e-6 and ef_ratio>=2.5)
  return{'sort_ces':sc,'merge_ces':mc,'cas_dag_g':len(_CD.g),'adj6_dag_g':len(_AD.g),'cas_ok':ok_c,'adj6_ok':ok_a,'fn_adj6':round(fn,10),'fn_adj6_chk':round(fnc,10),'ef_ovf_tail':round(ef,14),'ef_lo_cap_ratio':round(ef_ratio,3),'a38_bit_mean':d['bmean'],'a38_pair_xor_mean':d['pxm'],'a38_bkt_vm':d['bvm'],'a38_core_hit_ratio':d['chits'],'a38_ok':d['ok'],'complete':int(ok_c and ok_a and ok_cap and d['ok'])}
 return{'cas_ok':ok_c,'adj6_ok':ok_a,'fips_ok':d['fips_ok'],'a38_bit_mean':d['bmean'],'a38_bit_max_dev':d['bdev'],'a38_pair_xor_mean':d['pxm'],'a38_hi_xor_mean':d['hxm'],'a38_lag1_agree':d['lag'],'a38_bkt_vm':d['bvm'],'a38_col_ratio':d['col_r'],'a38_cc_dups':d['cc_dups'],'a38_core_hit_ratio':d['chits'],'a38_core_xor_mean':d['cxor'],'a38_ok':d['ok'],'complete':int(ok_c and ok_a and d['ok'])}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
