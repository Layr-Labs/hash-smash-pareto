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
def syn_cas(kc,ks):
 d=DG();a=[d.I()for _ in range(ks)];b=[d.I()for _ in range(ks)];lc=ks-kc
 dv=[d.X(a[i],b[i])for i in range(ks)];gt=d.A(a[lc],dv[lc])
 for i in range(lc+1,ks):gt=d.X(gt,d.A(dv[i],d.X(a[i],gt)))
 lo=[];hi=[]
 for i in range(ks-1):m=d.A(dv[i],gt);lo.append(d.X(a[i],m));hi.append(d.X(b[i],m))
 lo.append(d.A(a[ks-1],b[ks-1]));hi.append(d.X(lo[-1],dv[ks-1]))
 return d,lo,hi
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
_CDS,_CLS,_CHS=syn_cas(18,27)
_CDM,_CLM,_CHM=syn_cas(19,29)
def rt(sb,ti):
 buf=(sb*2)[:32];av,bv=struct.unpack('<II',buf[:8])
 a27=av&0x07FFFFFF;b27=bv&0x07FFFFFF
 inp=[(a27>>i)&1 for i in range(27)]+[(b27>>i)&1 for i in range(27)]
 lo=sum(_CDS.ev(x,inp)<<i for i,x in enumerate(_CLS));hi=sum(_CDS.ev(x,inp)<<i for i,x in enumerate(_CHS))
 ok_s=int(((a27>>9)<=(b27>>9)and(lo,hi)==(a27,b27))or((a27>>9)>(b27>>9)and(lo,hi)==(b27,a27)))
 a29=a27|((ti&1)<<27)|(((ti>>1)&1)<<28);b29=b27|(((ti>>2)&1)<<27)|(((ti>>3)&1)<<28)
 inp2=[(a29>>i)&1 for i in range(29)]+[(b29>>i)&1 for i in range(29)]
 lo2=sum(_CDM.ev(x,inp2)<<i for i,x in enumerate(_CLM));hi2=sum(_CDM.ev(x,inp2)<<i for i,x in enumerate(_CHM))
 ok_m=int(((a29>>10)<=(b29>>10)and(lo2,hi2)==(a29,b29))or((a29>>10)>(b29>>10)and(lo2,hi2)==(b29,a29)))
 if ti==0:
  sc=oe_sort_g16(16384);mc=oe_merge_v(1156,512,2048)
  lam_p6=(1156+512)/8192.0
  fn_c=sum(math.exp(-lam_p6)*(lam_p6**k)/math.factorial(k)*(k-5)/(k+1)for k in range(6,35))
  fn_p=pois_ge(lam_p6,6)
  lam_d=1156/2048.0;ef=48*pois_ge(1156*math.exp(-15.0*lam_d),7)
  return{'sort_ces':sc,'merge_ces':mc,'cas_sort_g':len(_CDS.g),'cas_mrg_g':len(_CDM.g),'ok_s':ok_s,'ok_m':ok_m,'fn_p6_cond':round(fn_c,10),'fn_p6_pois':round(fn_p,10),'ef_d4_ovf':round(ef,14),'complete':int(ok_s and ok_m and sc==758783 and mc==7909 and len(_CDS.g)==159 and len(_CDM.g)==170 and fn_c<=1e-6 and fn_p<=1e-6 and ef<=1e-6)}
 return{'ok_s':ok_s,'ok_m':ok_m,'complete':int(ok_s and ok_m)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[{'trial':int(tr.get('trial',tr.get('trial_index',0))),'message_a_hex':None,'message_b_hex':None,'observations':rt(bytes.fromhex(str(tr['seed'])),int(tr.get('trial',tr.get('trial_index',0))))}for tr in trs]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
