import json,math,struct,sys
class DG:
 def __init__(s):s.g=[];s.n=0
 def I(s):s.n+=1;return('I',s.n)
 def X(s,a,b):s.g.append(('X',a,b));return('G',len(s.g)-1)
 def A(s,a,b):s.g.append(('A',a,b));return('G',len(s.g)-1)
 def N(s,a):return('N',a)
 def ev(s,node,inp):
  memo={}
  def f(x):
   t=x[0]
   if t=='I':return inp[x[1]-1]
   if t=='N':return f(x[1])^1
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
def syn_eq(w):
 d=DG();x=[d.I()for _ in range(w)];y=[d.I()for _ in range(w)]
 t=d.N(d.X(x[0],y[0]))
 for i in range(1,w):t=d.A(t,d.N(d.X(x[i],y[i])))
 return d,t
def oe_sort_g16(n):
 c=(n//16)*60;p=16
 while p<n:
  b=p<<1;c+=(n//b)*p;k=p>>1
  while k>0:c+=(n//b)*len(range(k,b-k,k<<1))*k;k>>=1
  p<<=1
 return c
def oe_merge_v(mc,wd,P):
 vo=P-mc;vt=P+wd;c=0;k=P
 while k>0:
  for s in range(0 if k==P else k,2*P-k,k<<1):
   vl=max(s,vo);vh=min(s+k,vt-k)
   if vh>vl:c+=vh-vl
  k>>=1
 return c
def _sf(m):
 c=a=0
 for i in range(32):
  if(m>>i)&1:c+=(0 if i>30 else 1)if not a else(6 if i<31 else 1);a=1
  elif a:c+=3 if i<31 else 1
 return c
_CD,_CL,_CH=syn_cas(18,32);_C17,_,_=syn_cas(17,32);_C16,_,_=syn_cas(16,32)
_ET,_EHT=syn_eq(18);_EL,_EHL=syn_eq(14)
def rt(sb,ti):
 av,bv=struct.unpack('<II',(sb*2)[:8]);ip=[(av>>i)&1 for i in range(32)]+[(bv>>i)&1 for i in range(32)]
 lo=sum(_CD.ev(x,ip)<<i for i,x in enumerate(_CL));hi=sum(_CD.ev(x,ip)<<i for i,x in enumerate(_CH))
 oc=int(((av>>14)<=(bv>>14)and(lo,hi)==(av,bv))or((av>>14)>(bv>>14)and(lo,hi)==(bv,av)))
 ta,tb=av>>14,bv>>14;ot=int(_ET.ev(_EHT,[(ta>>i)&1 for i in range(18)]+[(tb>>i)&1 for i in range(18)])==int(ta==tb))
 la,lb=av&16383,bv&16383;ol=int(_EL.ev(_EHL,[(la>>i)&1 for i in range(14)]+[(lb>>i)&1 for i in range(14)])==int(la==lb))
 if ti==0:
  sc=oe_sort_g16(16384);mc=oe_merge_v(7232,2336,8192);sf=(_sf(0x19800600),_sf(0x33000c00),_sf(0x66001800));k5=_sf(0x82100040)+_sf(0xa2140240)+3
  return{'sort_ces':sc,'merge_ces':mc,'cas18':len(_CD.g),'cas17':len(_C17.g),'cas16':len(_C16.g),'eq18':len(_ET.g),'eq14':len(_EL.g),'peel8':len(_ET.g)+7*len(_EL.g)+19,'sf0':sf[0],'sf1':sf[1],'sf2':sf[2],'k5':k5,'qlo3':200,'ok':int(oc and ot and ol),'complete':int(oc and ot and ol and sc==758783 and mc==59441 and len(_CD.g)==179 and len(_C17.g)==176 and len(_C16.g)==173 and len(_ET.g)==35 and len(_EL.g)==27 and sf==(80,77,74) and k5==172)}
 return{'ok':int(oc and ot and ol),'lo16':lo&65535,'complete':int(oc and ot and ol)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
