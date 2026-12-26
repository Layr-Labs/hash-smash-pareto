import hashlib,json,struct,sys
M=4294967295;N=(1<<64)-1;D=2147483648;W16=2664586116;PAD=(D,)+14*(0,)+(1024,);_u=lambda h:struct.unpack(f'>{len(h)//8}I',bytes.fromhex(h));P=[p for p in range(2,175) if all((p%d for d in range(2,p)))]
IV=tuple((int(p**0.5%1*(1<<32)) for p in P[:8]));K=tuple((int(p**(1/3)%1*(1<<32)) for p in P));ML=_u('f834226021955b932e98c415a7ef0a47a1004f89336e04dd463ad6c44f95310fa2ae75bf8b6c26306cc2c8cb1dbb434ef69f1c2d4ede3148ea045ba53f397eab')
MR=_u('f834226021955b932e98c415a7ef0a4724041109336e04dd6c9ec2cbfed8efb07045574ecb6daa6f78c682631d9b734ef894ba59cbda6fc8f4065ba52e395eab');SL=_u('aa1f6ec0b77d36cb526bdcc130bf25dc29775b9e9435dee83aae236467f1158e')
SR=_u('aa1f6ec0b77d36cb707fde81b0bf25dc29775b9e943dfce81aaa2164e7f1178e');rr=lambda x,n:(x>>n|x<<32-n)&M;s0=lambda x:rr(x,7)^rr(x,18)^x>>3;s1=lambda x:rr(x,17)^rr(x,19)^x>>10;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);ch=lambda e,f,g:e&f^~e&M&g;mj=lambda a,b,c:a&b^a&c^b&c
def sf(k,w,r):
 a,b,c,d,e,f,g,h=k;i=h+S1(e)+ch(e,f,g)+K[r]+w&M;j=S0(a)+mj(a,b,c)&M;return (i+j&M,a,b,c,d+i&M,e,f,g)
def sb(j,w,r):
 h,a,b,c,i,e,f,g=j;d=h-S0(a)-mj(a,b,c)&M;return (a,b,c,i-d&M,e,f,g,d-S1(e)-ch(e,f,g)-K[r]-w&M)
def ex(m):
 W=list(m)
 for t in range(16,40):
  W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 return W
def c40(b,a):
 W=ex(a);s=b
 for r in range(40):
  s=sf(s,W[r],r)
 return tuple((b[i]+s[i]&M for i in range(8)))
def sm(x):
 x=x+11400714819323198485&N;x=(x^x>>30)*13787848793156543929&N;x=(x^x>>27)*10723151780598845931&N;return (x^x>>31)&N
def red(G,A,I):
 k=G^6212233362292946481;w={}
 for i in range(4):
  k=sm(k);q=(k&3)<<2|i;p=[]
  for _ in range(4):
   k=sm(k);p.append(k&M)
  w[q]=tuple(p)
 o=[]
 for _ in range(15):
  k=sm(k);o.append(k&M)
 k=sm(k);H=k&M;m=IV
 for r in range(15):
  m=sf(m,o[r],r)
 F=(1<<A)-1;u=t=0
 for j in range(I):
  t+=1;n=H+j&M;W=ex(o+[n]);s=m
  for r in range(15,40):
   s=sf(s,W[r],r)
  l=tuple((IV[i]+s[i]&M for i in range(8)));q=l[0]&15
  if q in w:
   u+=1;a,b,c,d,e,f,g,h=l;x=[];p=w[q]
   for r in range(4):
    B=S0(a)+mj(a,b,c)&M;v=p[3-r]-B&M;x.append(v-h-S1(e)-ch(e,f,g)-K[r]&M);a,b,c,d,e,f,g,h=(v+B&M,a,b,c,d+v&M,e,f,g)
   y=tuple(x)+ML[4:];z=tuple(x)+MR[4:];C=c40(c40(l,y),PAD);E=c40(c40(l,z),PAD)
   if (C[7]^E[7])&F==0:
    return (struct.pack('>32I',*o+[n],*y).hex(),struct.pack('>32I',*o+[n],*z).hex(),{'reduced_mask_bits':A,'p2_draws':t,'p2_prefix_hits':u,'backsolve_s4_ok':int((a,b,c,d)==p),'mask_hit_ok':1})
 return (None,None,{'reduced_mask_bits':A,'p2_draws':t,'p2_prefix_hits':u,'backsolve_s4_ok':0,'mask_hit_ok':0})
cp=lambda WL,WR:int(WL[:4]==WR[:4] and WL[5]==WR[5] and (WL[16]==W16) and (WR[16]-WL[16]&M==D) and (WR[25]-WL[25]&M==D) and (WL[17:25]==WR[17:25]))
def main():
 k=json.loads(sys.stdin.read());q=k.get('event',{});v=8
 if isinstance(q,dict) and q.get('kind')=='digest-xor-mask':
  w=int(q['mask_hex'],16);v=bin(w).count('1') if w else 8
 c=ex(ML);p=s1(c[25]+D&M)-s1(c[25])&M;h=[]
 for o in k.get('trials',[]):
  i=int(o.get('trial',o.get('trial_index',0)))
  if i==0:
   a=c;b=ex(MR);C=int(cp(a,b) and a[26:40]==b[26:40]);L=sb(SL,a[16],16);R=sb(SR,b[16],16);t=int(sf(L,a[16],16)==SL and sf(R,b[16],16)==SR);l=m=n=0
   for r in range(16,40):
    if r==18:
     l=int(L[0]-R[0]&M==D and L[4]==R[4])
    if r==25:
     m=int(tuple((L[j]-R[j]&M for j in range(8)))==(0,0,0,0,0,0,0,D))
    L=sf(L,a[r],r);R=sf(R,b[r],r)
    if r==25:
     n=int(L==R)
   e={'fips_sched_dw_ok':C,'s16_backsolve_ok':t,'s18_r17_det_ok':l,'s25_only_h_msb':m,'s26_r25_cancel_eq':n,'s40_quiet_tail_eq':int(L==R)}
  else:
   z,E,F=struct.unpack_from('<3I',hashlib.sha256(f"{o['seed']}:{i}".encode()).digest(),0);d=list(ML);g=list(MR);d[1]=g[1]=z;d[2]=g[2]=E;d[3]=g[3]=F;d[0]=g[0]=W16-s1(d[14])-d[9]-s0(z)&M;a=ex(d);b=ex(g);x=cp(a,b);y=int(a[26:40]==b[26:40])
   f=int(s1(a[25]+D&M)-s1(a[25])&M==p);e={'prefix_dw_0_25_ok':x,'in_f25':f,'tail_26_39_ok':y,'f25_iff_tail_ok':int(x and y==f)}
  u=int.from_bytes(hashlib.sha256(bytes.fromhex(o['seed'])).digest()[:8],'big');A,s,B=red(u,v,1536 if i==0 else 384 if i<16 else 16);e.update(B);h.append({'trial':i,'message_a_hex':A,'message_b_hex':s,'observations':e})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':h},separators=(',',':'))+'\n')
if __name__=='__main__':
 main()
