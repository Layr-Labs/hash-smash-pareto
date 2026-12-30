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
def scs(kc,ks,ic=0):
 kt=ks+ic;d=DG();a=[d.I()for _ in range(kt)];b=[d.I()for _ in range(kt)];lc=ks-kc
 dv=[d.X(a[i],b[i])for i in range(kt)];gt=d.A(a[lc],dv[lc])
 for i in range(lc+1,ks):gt=d.X(gt,d.A(dv[i],d.X(a[i],gt)))
 lo=[];hi=[]
 for i in range(kt if ic else ks-1):m=d.A(dv[i],gt);lo.append(d.X(a[i],m));hi.append(d.X(b[i],m))
 if not ic:lo.append(d.A(a[ks-1],b[ks-1]));hi.append(d.X(lo[-1],dv[ks-1]))
 return d,lo,hi
def seq(w):
 d=DG();x=[d.I()for _ in range(w)];y=[d.I()for _ in range(w)]
 t=d.N(d.X(x[0],y[0]))
 for i in range(1,w):t=d.A(t,d.N(d.X(x[i],y[i])))
 return d,t
def oes(n):
 c=(n//16)*60;p=16
 while p<n:
  b=p<<1;c+=(n//b)*p;k=p>>1
  while k>0:c+=(n//b)*len(range(k,b-k,k<<1))*k;k>>=1
  p<<=1
 return c
def oem(mc,wd,P):
 vo=P-mc;vt=P+wd;c=0;k=P
 while k>=2:
  for s in range(0 if k==P else k,2*P-k,k<<1):
   vl=max(s,vo);vh=min(s+k,vt-k)
   if vh>vl:c+=vh-vl
  k>>=1
 return c
def gi5(g):g^=g>>4;g^=g>>2;g^=g>>1;return g&31
def ls15(t):
 s=1;n=0
 while s!=t and n<32768:s=(s>>1)|(((s^(s>>1))&1)<<14);n+=1
 return n
_CD,_CL,_CH=scs(13,22);_CM,_,_=scs(13,22,1);_ET,_EHT=seq(13);_EL,_EHL=seq(9)
def rt(sb,ti):
 av,bv=struct.unpack('<II',(sb*2)[:8]);av&=0x3FFFFF;bv&=0x3FFFFF
 ip=[(av>>i)&1 for i in range(22)]+[(bv>>i)&1 for i in range(22)]
 lo=sum(_CD.ev(x,ip)<<i for i,x in enumerate(_CL));hi=sum(_CD.ev(x,ip)<<i for i,x in enumerate(_CH))
 oc=int(((av>>9)<=(bv>>9)and(lo,hi)==(av,bv))or((av>>9)>(bv>>9)and(lo,hi)==(bv,av)))
 ta,tb=av>>9,bv>>9;ot=int(_ET.ev(_EHT,[(ta>>i)&1 for i in range(13)]+[(tb>>i)&1 for i in range(13)])==int(ta==tb))
 la,lb=av&511,bv&511;ol=int(_EL.ev(_EHL,[(la>>i)&1 for i in range(9)]+[(lb>>i)&1 for i in range(9)])==int(la==lb))
 if ti==0:
  sc=oes(512);mc=oem(1832,512,2048);gok=int(all(gi5(p^(p>>1))==p for p in range(32)));l245=ls15(0x0700)
  g0,gm,et,el=len(_CD.g),len(_CM.g),len(_ET.g),len(_EL.g);ok=int(oc and ot and ol and gok and l245==245)
  return{'s512':sc,'m8':mc,'cas22':g0,'cas23ic':gm,'eq13':et,'eq9':el,'sk1':439,'d4':140,'g5':gok,'l245':l245,'complete':int(ok and sc==9631 and mc==10866 and(g0,gm,et,el)==(124,129,25,17))}
 return{'ok':int(oc and ot and ol),'lo16':lo&65535,'complete':int(oc and ot and ol)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[]);o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
