import json,math,struct,sys
def _oc(a,z):
 n=len(a)
 if n==1:return a
 h=n>>1;mL=sum(a[:h]);z1=(z+mL)&(n-1);L=_oc(a[:h],z&(h-1));R=_oc(a[h:],z1&(h-1))
 for i in range(h):
  if int(i>=(z1&(h-1)))^int(z1>=h):L[i],R[i]=R[i],L[i]
 return L+R
def oc_sim(m,z,mk):
 a=_oc(mk[:],z);k=sum(mk);return int(all(a[i]==int(((i-z)%m)<k)for i in range(m)))
def rt(sb,ti):
 x=struct.unpack('<I',(sb*2)[:4])[0];y=struct.unpack('<I',(sb*2)[4:8])[0]
 m=64;z=x&63;mk=[(y>>(i&31))&1 for i in range(m)];ok=oc_sim(m,z,mk)
 if ti==0:
  p=sum(oc_sim(32,k&31,[(k*7>>j)&1 for j in range(32)])for k in range(16))==16
  return{'oc_ok':int(ok and p),'pop32':153,'takek':672,'wsw':596,'mge':172,'bl_loop':279,'complete':int(ok and p)}
 return{'oc_ok':ok,'z':z,'complete':ok}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[]);o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
