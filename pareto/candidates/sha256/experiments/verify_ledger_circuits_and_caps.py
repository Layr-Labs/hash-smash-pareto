import json,math,struct,sys
class DG:
 def __init__(s):s.g=[];s.n=0
 def I(s):s.n+=1;return('I',s.n)
 def X(s,a,b):s.g.append(('X',a,b));return('G',len(s.g)-1)
 def A(s,a,b):s.g.append(('A',a,b));return('G',len(s.g)-1)
 def ev(s,node,inp):
  memo={}
  def f(x):
   t=x[0]
   if t=='I':return inp[x[1]-1]
   i=x[1]
   if i not in memo:
    op,a,b=s.g[i];va,vb=f(a),f(b);memo[i]=(va^vb)if op=='X'else(va&vb)
   return memo[i]
  return f(node)
def syn_cas(kc,ks,key_bits=None):
 d=DG();a=[d.I()for _ in range(ks)];b=[d.I()for _ in range(ks)]
 kb=list(range(ks-kc,ks)) if key_bits is None else key_bits
 assert len(kb)==kc
 dv=[d.X(a[i],b[i])for i in range(ks)];gt=d.A(a[kb[0]],dv[kb[0]])
 for i in kb[1:]:gt=d.X(gt,d.A(dv[i],d.X(a[i],gt)))
 lo=[];hi=[]
 msb_is_key=((ks-1)==kb[-1])
 top=ks-1 if msb_is_key else ks
 for i in range(top):m=d.A(dv[i],gt);lo.append(d.X(a[i],m));hi.append(d.X(b[i],m))
 if msb_is_key:lo.append(d.A(a[ks-1],b[ks-1]));hi.append(d.X(lo[-1],dv[ks-1]))
 return d,lo,hi
def oe_sort_g16(n):
 c=(n//16)*60;p=16
 while p<n:
  b=p<<1;c+=(n//b)*p;k=p>>1
  while k>0:c+=(n//b)*len(range(k,b-k,k<<1))*k;k>>=1
  p<<=1
 return c
def oe_merge_v(mc,wd,P):
 vo=P-mc;vt=P+wd;c=max(0,vt-P-vo);k=P>>1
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
def ch_drop_tab(C=48,mg=0.04):
 B=16384;thr=math.log(2.0*C/1e-9)
 def kl(a,pv):
  if a<=0.0:return -math.log(1.0-pv)
  if a>=1.0:return -math.log(pv)
  return a*math.log(a/pv)+(1.0-a)*math.log((1.0-a)/(1.0-pv))
 ds=[]
 for ch in range(C):
  a_lo=ch/C;a_hi=(ch+1)/C
  if ch==0:lo_q=0
  else:
   lp,hp=0.0,a_lo
   for _ in range(40):
    mid=0.5*(lp+hp)
    if mid>0.0 and B*kl(a_lo,mid)>thr:lp=mid
    else:hp=mid
   lo_q=int(lp*(1<<18))
  if ch==C-1:hi_q=(1<<18)-1
  else:
   lp,hp=a_hi,1.0
   for _ in range(40):
    mid=0.5*(lp+hp)
    if mid<1.0 and B*kl(a_hi,mid)>thr:hp=mid
    else:lp=mid
   hi_q=min((1<<18)-1,int(math.ceil(hp*(1<<18))))
  ds.append(min(4,max(0,18-(lo_q^hi_q).bit_length())))
 return ds
def lin_qlo3_gates():
 M=0xFFFFFFFF;rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
 s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
 def vec(q):
  w17=s1(q);w19=s1(w17);w21=s1(w19);w23=s1(w21);w24=(w17<<1)&M;w25=s1(w23)
  return[w17,w19,w21,w23,w25,s1(w24),s1(w25),s0(q),s0(w17),s0(w19),s0(w21),s0(w23)]
 bs=[vec(1<<(26+i))for i in range(3)];nz=0
 for fi in range(12):
  for b in range(32):
   if ((bs[0][fi]>>b)&1)|((bs[1][fi]>>b)&1)|((bs[2][fi]>>b)&1):nz+=1
 return 4+nz
_CDS,_CLS,_CHS=syn_cas(18,27,list(range(9,27)))
_CDM={d:syn_cas(19-d,29,list(range(9,27-d))+[27])for d in range(5)}
_QLO3=lin_qlo3_gates()
_DS=ch_drop_tab(48,0.04)
def rt(sb,ti):
 buf=(sb*2)[:32];av,bv=struct.unpack('<II',buf[:8])
 a27=av&0x07FFFFFF;b27=bv&0x07FFFFFF
 inp=[(a27>>i)&1 for i in range(27)]+[(b27>>i)&1 for i in range(27)]
 lo=sum(_CDS.ev(x,inp)<<i for i,x in enumerate(_CLS));hi=sum(_CDS.ev(x,inp)<<i for i,x in enumerate(_CHS))
 ok_s=int(((a27>>9)<=(b27>>9)and(lo,hi)==(a27,b27))or((a27>>9)>(b27>>9)and(lo,hi)==(b27,a27)))
 d=ti%5;cdm,clm,chm=_CDM[d]
 a29=a27|((ti&1)<<27)|(((ti>>1)&1)<<28);b29=b27|(((ti>>2)&1)<<27)|(((ti>>3)&1)<<28)
 inp2=[(a29>>i)&1 for i in range(29)]+[(b29>>i)&1 for i in range(29)]
 lo2=sum(cdm.ev(x,inp2)<<i for i,x in enumerate(clm));hi2=sum(cdm.ev(x,inp2)<<i for i,x in enumerate(chm))
 sh=9;msk=((0x07FFFE00>>d)&0x07FFFE00)|0x08000000
 ok_m=int((((a29&msk)>>sh)<=((b29&msk)>>sh)and(lo2,hi2)==(a29,b29))or(((a29&msk)>>sh)>((b29&msk)>>sh)and(lo2,hi2)==(b29,a29)))
 if ti==0:
  sc=oe_sort_g16(16384);mc=oe_merge_v(1186,512,2048)
  lam_p6=(1186+512)/(262144.0/48.0)
  fn_c=sum(math.exp(-lam_p6)*(lam_p6**k)/math.factorial(k)*(k-5)/(k+1)for k in range(6,35))
  fn_p=pois_ge(lam_p6,6)
  lam_d=1186/2048.0;ef=48*pois_ge(1186*math.exp(-15.0*lam_d),7)
  cg={dd:len(_CDM[dd][0].g)for dd in range(5)}
  return{'sort_ces':sc,'merge_ces':mc,'cas_sort_g':len(_CDS.g),'cas_mrg_d0_g':cg[0],'cas_mrg_d4_g':cg[4],'lin_qlo3_g':_QLO3,'avg_drop':round(sum(_DS)/48.0,4),'ok_s':ok_s,'ok_m':ok_m,'fn_p6_cond':round(fn_c,10),'fn_p6_pois':round(fn_p,10),'ef_d4_ovf':round(ef,14),'complete':int(ok_s and ok_m and sc==758783 and mc==8480 and len(_CDS.g)==159 and cg[0]==171 and cg[4]==159 and _QLO3==200 and fn_c<=1e-6 and fn_p<=2e-6 and ef<=1e-6)}
 return{'ok_s':ok_s,'ok_m':ok_m,'complete':int(ok_s and ok_m)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[{'trial':int(tr.get('trial',tr.get('trial_index',0))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),int(tr.get('trial',tr.get('trial_index',0))))}for tr in trs]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
