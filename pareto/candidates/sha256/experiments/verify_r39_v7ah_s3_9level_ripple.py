#!/usr/bin/env python3
"""Verify r4 14b (21844/10922/32766), 4 ROM DAGs (46/14/24/173), d32 adds (93+118), ok19, borrow_lt, 23b force."""
import json,sys
M=0xffffffff
CP=[15,23,24,48,64,71,115,216,301,404,1312,1786,1807,2008,2790,2827,3013,3213,3686,6426,6827,6965,13931,18888,20210,27216,27863,31212,32768,58752,74752,262144,393216,409600,802816,839680,1179648,1192960,1900544,3555328,4947968,6635520,21512192,29278208,29622272,32915456,45727744,46333952,49381376,52658176,60407808,105299968,111869952,114130944,228261888,309477376,331137024,445923328,456523776,511393792,962609152]
O=[4152359918,4152359922,4152359934,4152359938,4152359950,4152364022,4152364026,4152364038,4152364042,4160748528,4160748532,4160748544,4160748548,4160752620,4160752632,4160752636,4160752648,4160752652]
D=[(O[i]-O[i-1])&M for i in range(1,18)]
R=[1073839297,1073644353,1073841345,1073906881,1073904833,1073578817,1073642305,1073576769,1073579073,1073644609,1073577025,1073642561,1073839041,1073841089,1073904577,1073906625]
W=(0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3)
BR=(0,2,4,10,15,16,17,19,23)
def r4(c):
 r=f=a=b=0
 for t in range(1,c+1):
  for j in range(7):
   d=2*j;e=(r>>d)&1;g=(r>>(d+1))&1;f+=1;a+=1;b+=e;r^=(1<<d)|(e<<(d+1))
   if not(e&g):break
  assert f<=(4*t)//3 and a+b<=2*t
 return f,a,b,r
def bl(v,a):
 if a==0:return False
 c=(a&-a).bit_length()-1;b=((v>>c)^1)&1
 for i in range(c+1,32):d=(v>>i)&1;b=(1^(d&(b^1)))&1 if((a>>i)&1)else((d^1)&b)&1
 return bool(b)
def od(G):
 q,B,r,v,o=[(G>>i)&1 for i in range(5)];g=[0]
 def A(x,y):g[0]+=1;return x&y
 def O(x,y):g[0]+=1;return x|y
 e,h,j,k,l=q^1,B^1,r^1,v^1,o^1
 C,a,n,s=A(q,B),A(e,h),A(e,B),A(q,h);m,t,f,u=A(r,v),A(j,k),A(j,v),A(r,k)
 b,c,d=A(a,j),A(n,r),A(q,m)
 p=O(o,A(m,a^1))^1;H=A(l,O(k,b));w=O(O(o,A(r,a^1)),A(a,f))^1;z=O(O(f,A(u,a^1)),A(a,v))
 I=O(O(O(A(e,k),d),o),O(b,c))^1;J=O(O(A(A(q,j),l),c),O(A(e,o),A(h,f)))
 K=O(O(a,A(C,m^1)),O(o,A(h,m)))^1;E=O(O(n,A(s,l)),O(d,A(A(e,t),l)))
 return(H<<1)|((J^1)<<2)|((I^1)<<3)|(K<<4)|(E*0x3e0)|((E^1)<<10)|0x800|(w*0x7ff000)|(z<<23)|(p*0x7000000)|((p^1)<<27)|0xf0000000,g[0]
def dd(n):
 j,k,f,l=[(n>>i)&1 for i in range(4)];g=[0]
 def A(x,y):g[0]+=1;return x&y
 def O(x,y):g[0]+=1;return x|y
 def X(x,y):g[0]+=1;return x^y
 a=A(j,k^1);e=A(a,f);d=A(a,A(f^1,l));b=O(e,d);h=X(f,l)
 m=O(A(A(j,k),h),A(j^1,X(l,A(k,f))^1));c=O(m,e);o=O(c,d)^1
 return(d<<1)|((e^1)<<2)|(c<<3)|(b*0xfe0)|(d*0x7fe000),b|((d^1)<<1),(o,m,e,d,c,b),g[0]
def ad(x,j,w):
 m,n,k,l,f,h=j;g=[0];o=c=e=0
 def A(u,v):g[0]+=1;return u&v
 def X(u,v):g[0]+=1;return u^v
 for b in range(w):
  a=(x>>b)&1;d=l if(b==1 or 13<=b<=22)else(k^1)if b==2 else f if b==3 else h if 5<=b<=11 else 0;i=(b==w-1)
  if b in(0,4,12)or b>=23:
   if not e:o|=a<<b
   elif i:o|=X(a,c)<<b
   else:o|=X(a,c)<<b;c=A(a,c)
  elif not e:
   o|=X(a,d)<<b
   if not i:c=A(a,d);e=1
  elif i:o|=X(X(a,c),d)<<b
  else:t=X(a,c);o|=X(t,d)<<b;c=X(c,A(t,X(d,c)))
 return o,g[0]
def rd(i):
 p,r,m,n=[(i>>j)&1 for j in range(4)];g=[0]
 def A(x,y):g[0]+=1;return x&y
 def O(x,y):g[0]+=1;return x|y
 c,d,e,a=p^1,r^1,m^1,n^1;q=A(e,n);t=A(r,m);f=A(t,a);b=A(A(c,d),a);h=A(r,e)
 o=O(O(q,A(A(p,d),a)),f);s=O(O(h,q),b);k=O(O(A(c,m),A(h,n)),O(b,f));l=O(O(A(c,e),A(A(p,m),a)),A(A(d,m),n))
 return 0x41|((o^1)<<7)|((s^1)*0x300)|(s<<10)|(k*0x7800)|((k^1)<<15)|(l<<16)|((l^1)<<17)|(o*0x3ffc0000)|((o^1)<<30),g[0]
def wd(r):
 d,e,f,h=[(r>>j)&1 for j in range(4)];g=[0]
 def A(x,y):g[0]+=1;return x&y
 def O(x,y):g[0]+=1;return x|y
 i=[A(d if j&1 else d^1,e if j&2 else e^1)for j in range(4)];l=[A(f if j&1 else f^1,h if j&2 else h^1)for j in range(3)];m=[A(i[k&3],l[k>>2])for k in range(12)];v=0
 for c in range(32):
  a=[k for k in range(12)if(W[k]>>c)&1];b=m[a[0]]
  for k in a[1:]:b=O(b,m[k])
  v|=b<<c
 return v,g[0]
def main():
 w=json.loads(sys.stdin.read());f,h,j,A=r4(16384);assert A==0 and f==21844 and h==21844 and j==10922 and h+j==32766
 for e in range(18):v,N=od(e);assert v==O[e]and N==46
 for e in range(1,18):
  v,Ox,C,P=dd(e);assert v==D[e-1]and Ox==(D[e-1]&-D[e-1]).bit_length()-1 and P==14 and sum(C[:4])==1
  for x in(0,1,0x3fffff,0x7fffff,0xfffffffc,0xffffffff):Rx,S=ad(x,C,22);T,H=ad(x,C,32);assert Rx==(x+v)&0x3fffff and T==(x+v)&M and S==93 and H==118
 for i in range(16):v,E=rd(i);assert v==R[i]and E==24
 for r in range(12):v,Q=wd(r);assert v==W[r]and Q==173
 for b in range(32):
  for Mx in(4,12,0xfe8,0x7fefe6):
   u=(M>>b)&1
   for G in(0,1):
    for s in(0,1):t=G^s;assert(t^u)==((G+u+s)&1)and(s^(t&(u^s)))==((G+u+s)>>1)
 for m in range(64):
  a,n,o,c,p,q=[(m>>i)&1 for i in range(6)]
  assert bool(((a^c)&(1^(n&o)))or((a|c)&(p&q)))==bool(((p&q)&(a|c))|(((n&o)^1)&(a^c)))
 k=0
 for g in CP:
  for d in(-5,-1,0,1,5):v=(g+d)&M;assert bl(v,g)==(v<g);k+=1
 I,J,K,B,l=0x5388f6c6,0x569d0bea,0x479a59f1,0x7f106040,0x14044aa8;y=0
 for b in range(32):
  if b in BR:continue
  assert((l>>b)&1)or((B>>b)&1)or(((K>>b)&1)and((J>>b)&1)!=((I>>b)&1))or(not((K>>b)&1)and((J>>b)&1)==((I>>b)&1));y+=1
 assert y==23
 z={'r4_fires':f,'r4_flips':h+j,'o18_g':46,'d17_g':14,'d32_add_g':211,'r26_g':24,'wk12_g':173,'ok19_64':1,'borrow_chk':k,'forced_bits':y}
 L=[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,"observations":z}for t in w["trials"]]
 sys.stdout.write(json.dumps({'schema_version':1,'trials':L},sort_keys=True,separators=(',',':'))+'\n')
if __name__=='__main__':main()
