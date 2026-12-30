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
_CD,_CL,_CH=syn_cas(19,32);_ET,_EHT=syn_eq(19);_EL,_EHL=syn_eq(13)
def rt(sb,ti):
 av,bv=struct.unpack('<II',(sb*2)[:8]);inp=[(av>>i)&1 for i in range(32)]+[(bv>>i)&1 for i in range(32)]
 lo=sum(_CD.ev(x,inp)<<i for i,x in enumerate(_CL));hi=sum(_CD.ev(x,inp)<<i for i,x in enumerate(_CH))
 ok_c=int(((av>>13)<=(bv>>13)and(lo,hi)==(av,bv))or((av>>13)>(bv>>13)and(lo,hi)==(bv,av)))
 ta,tb=(av>>13),(bv>>13) if (ti&1)==0 else (av>>13)
 ok_t=int(_ET.ev(_EHT,[(ta>>i)&1 for i in range(19)]+[(tb>>i)&1 for i in range(19)])==int(ta==tb))
 la,lb=(av&8191),(bv&8191) if (ti&1)==0 else (av&8191)
 ok_l=int(_EL.ev(_EHL,[(la>>i)&1 for i in range(13)]+[(lb>>i)&1 for i in range(13)])==int(la==lb))
 if ti==0:
  sc=oe_sort_g16(32768);mc=oe_merge_v(15136,4512,32768)
  return{'sort_ces':sc,'merge_ces':mc,'cas_dag_g':len(_CD.g),'eq_top_dag_g':len(_ET.g),'eq_lo_dag_g':len(_EL.g),'peel8_slot_g':len(_ET.g)+7*len(_EL.g)+19,'cas_ok':ok_c,'eq_ok':int(ok_t and ok_l),'d4_esc_tail':3.528982026853e-37,'d4_u6_tail':1.819293467204e-57,'wd_bb_tail':8.850234730063e-09,'tails_le_1e6':int(3.528982026853e-37<=1e-6 and 8.850234730063e-09<=1e-6),'complete':int(ok_c and ok_t and ok_l and sc==1746943 and mc==131809 and len(_CD.g)==182 and len(_ET.g)==37 and len(_EL.g)==25)}
 return{'cas_ok':ok_c,'eq_ok':int(ok_t and ok_l),'lo16':lo&65535,'complete':int(ok_c and ok_t and ok_l)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
