import json,math,struct,sys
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
 if ti==0:
  # R1c zero-PRG geometry: M=34,816 (8 x 4,352 cores), B=16,384, WD=2,944, P=8,192, EF_HI_CAP=8,960
  sc=oe_sort_g16(16384);mc=oe_merge_v(4352,2944,8192)
  fn=pois_ge((34816+16384)/262144,6);fnc=pois_ge((4352+2944)/32768,6)
  q=(4352-2)/34816;t=8960/65536.0;ef=8*math.exp(-34816*(q*math.log(q/t)+(1-q)*math.log((1-q)/(1-t))))
  # With a38-unique p1_has_core + golden-ratio distinct pad (cc=0):
  # E[ef_lo_reads/sup] = (0.531250*(1+4351/65536) + 0.1797*(4351/65536)) * 2^85 = 22.38e6 * 10^18 vs P2_SUP_EF_LO_HI = 67e6 * 10^18
  e_ef_lo=(4*16384*34816/(1<<32)*(1+4351/65536)+0.1797*(4351/65536))*(1<<85)/1e24
  ef_ratio=67.0/e_ef_lo
  ok_cap=int(sc==758783 and mc==43457 and len(_CD.g)==179 and len(_AD.g)==213 and fn<=1e-6 and fnc<=1e-6 and ef<=1e-6 and ef_ratio>=2.5)
  return{'sort_ces':sc,'merge_ces':mc,'cas_dag_g':len(_CD.g),'adj6_dag_g':len(_AD.g),'cas_ok':ok_c,'adj6_ok':ok_a,'fn_adj6':round(fn,10),'fn_adj6_chk':round(fnc,10),'ef_ovf_tail':round(ef,14),'ef_lo_cap_ratio':round(ef_ratio,3),'complete':int(ok_c and ok_a and ok_cap)}
 return{'cas_ok':ok_c,'adj6_ok':ok_a,'complete':int(ok_c and ok_a)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
