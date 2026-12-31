import json,struct,sys
M=4294967295;C=2147483648;S=4009746432;T=167641088;U=201049704;V=2438473761;P=2169815936;Y=1163709360;Z=131088;D14_8=tuple((2125742464+((m&1|(m>>1&1)<<2|(m>>2&1)<<4)<<21)&M for m in range(8)));ae=tuple(((75497472 if m&1 else 0)^(536870912 if m&2 else 0)^(2147483648 if m&4 else 0) for m in range(8)));D12_8=tuple(((2076672+(8192 if m&1 else 0)+(32768 if m&2 else 0) if m&4 else-(2076672+(8192 if m&1 else 0)+(32768 if m&2 else 0)))&M for m in range(8)));W17_8=tuple((2836414464^(536870912 if m&1 else 0)^(16777216 if m&2 else 0) if m&4 else(624515241,354822640,1040377356,0)[m] for m in range(8)));K32_ORD=tuple((549982370^(448 if k&1 else 0)^(4262453248 if k&2 else 0)^(1073733632 if k&4 else 0)^(1072700928 if k&8 else 0)^(1040444 if k&16 else 0) for k in range(32)));FB32=tuple((2402974840^(2147550312 if k&1 else 0)^(2130770968 if k&2 else 0)^(2679895048 if k&4 else 0)^(3745122572 if k&8 else 0)^(12644382 if k&16 else 0) for k in range(32)));aB=(4194304,8388608,131072,65536);l=(2719220288,571736640,532992,537133568,512,0);u=(1502342585,1073905664,1454478740,1073807360,1073811456,1073905664)
def rr(x,n):return (x>>n|x<<32-n)&M
def s0(x):return (rr(x,7)^rr(x,18)^x>>3)&M
def s1(x):return (rr(x,17)^rr(x,19)^x>>10)&M
def N(w,d):return s0(w+d&M)-s0(w)&M
def af(w,d):return s1(w+d&M)-s1(w)&M
def ar(m):return ((m<<7|m>>25)^(m<<18|m>>14)^m<<3)&M
def A(d,x):c=(d^x)&M;return c&1==0 and (c>>1^d)&(~x&2147483647)==0
def f(d,x,t0):
 y=s0(x)
 if not A(d,x) or not A(t0,y):return None
 p=[0]*32;W=0;G=0
 def add(mv,vv):
  nonlocal W,G;v=vv&1
  for i in range(31,-1,-1):
   H=1<<i
   if mv&H:
    if W&H:mv^=p[i];v^=G>>i&1
    else:
     p[i]=mv;W|=H
     if v:G|=H
     return True
  return v==0
 cx=(d^x)>>1&M;cy=(t0^y)>>1&M
 for b in range(31):
  H=1<<b
  if x&H and (not add(H,cx>>b&1)):return None
  if y&H and (not add(ar(H),cy>>b&1)):return None
 return (p,W,G)
def R(gf,fb):
 p,W,G=gf;x=fb&(~W&M)
 for i in range(32):
  H=1<<i
  if W&H:
   at=G>>i&1^bin(p[i]&x).count('1')&1
   if at:x|=H
 return x
def q(gf):
 p,W,G=gf;g=list(p);D=G
 for i in range(32):
  if not W&1<<i:continue
  for j in range(i-1,-1,-1):
   if W&1<<j and g[i]&1<<j:
    g[i]^=g[j]
    if D>>j&1:D^=1<<i
 fx=0;aa=0
 for i in range(32):
  H=1<<i
  if W&H and g[i]==H:
   fx|=H
   if D>>i&1==0:aa|=H
 return (fx,aa)
def al(sb,ti):au=(sb+struct.pack('>Q',ti)+b'K2\x00A')*4;s=struct.unpack('>Q',au[:8])[0]^0x4269003200000041;return [s if s else 0x9e3779b97f4a7c15]
def am(st):st[0]=st[0]+0x9e3779b97f4a7c15&0xffffffffffffffff;z=st[0];z=(z^z>>30)*0xbf58476d1ce4e5b9&0xffffffffffffffff;z=(z^z>>27)*0x94d049bb133111eb&0xffffffffffffffff;return (z^z>>31)&0xffffffffffffffff
def rt(sb,ti):
 st=al(sb,ti);B=0;E=0
 for i in range(6):
  if l[i]&u[i]!=0:E+=1
  B+=32-bin(l[i]|u[i]).count('1')
 Q=int(B==127 and all(N(V^qx,S)==-T&M and af(V^qx,S)==-dd&M and N(V^qx^0x40200000,S)==0x06020000 and af(V^qx^0x40200000,S)==-dd&M for qx,dd in((0,U),(0x200000,0xBFBB668),(0x8000,0xEBFBC6A8),(0x208000,0xEBFBB6A8))));r=0
 for j in range(8):
  if N(W17_8[j],C)!= -S&M or af(W17_8[j],C)!= -D12_8[j]&M:r+=1
 I=set();o=0
 for m in range(8):
  w=Z^ae[m]
  for ac in (0,67178496,32768,1048576):
   wf=w^ac
   if N(wf,T)!= -D14_8[m]&M:o+=1
   ag=C-af(wf,T)&M
   if (ag>>8^ag>>7)&1:o+=1
   if ac in (0,67178496,32768,1048576):I.add(ag)
 a=0;F=0;J=0;t=0;K=0
 for m in range(8):
  m0,m1,m2=(m&1,m>>1&1,m>>2&1)
  for k in range(32):
   O,u4,sg,c9,b2=(k&1,k>>1&1,k>>2&1,k>>3&1,k>>4&1);gf=f(D14_8[m],P,-K32_ORD[k]&M)
   if gf is None:a+=1;continue
   fx,aa=q(gf);X=1141146272^(1048576 if m0 else 0)^(4194336 if m1 else 0)^(16777216 if m2 else 0)^(16 if u4 else 0)^(524288 if u4^b2 else 0)^(1073741856 if sg else 0)^(67108864 if c9 else 0)
   if fx!=Y or aa!=X:a+=1;continue
   g1=f((D14_8[m]-557056)&M,P,-(K32_ORD[k]^0xc0000000)&M)
   if g1 is None:a+=1;continue
   f1,a1=q(g1)
   if f1!=Y or (a1^aa)!=0x4404c020:a+=1;continue
   w=R(gf,am(st)&M)
   if N(w,D14_8[m])!= -K32_ORD[k]&M:a+=1
   if N((w^128)&M,D14_8[m])== -K32_ORD[k]&M:a+=1
   if (w>>23^w>>12^O)&1!=0:a+=1
   if (w>>25^w>>10^O^1)&1!=0:a+=1
   if (w>>29^w>>10^O^sg^c9^1)&1!=0:a+=1
   if (w>>31^w>>27^w>>10^u4^sg^c9^1)&1!=0:a+=1
   av,an,ab=(w>>10&1,w>>12&1,w>>13&1);aw,ao,ax,ay=(w>>16&1,w>>17&1,w>>21&1,w>>27&1);rA=an^ax==O^m1^m2
   if N(w,D14_8[m])== -K32_ORD[k+1&31]&M:a+=1
   rD=ao==(0 if an and (not ab) else 1-aw);rB=ao^ay^av==m2^O^c9^1
   if rA:
    F+=1
    if ab==0 and (w>>17^w>>31)&1==1^m2^O^u4^sg:J+=1
    if rB!=((w>>17^w>>31)&1!=1^m2^O^u4^sg):a+=1
    if rD and (ab==1 or rB):t+=1
    if rD and rB if ab==0 else not rB if not rD else True:K+=1
 e=0
 for m in range(8):
  az=m&1|(m>>1&1)<<2|(m>>2&1)<<4
  if 2125742464+(az<<21)&M!=D14_8[m]:e+=1
  ah=1141146272^(1048576 if m&1 else 0)^(4194336 if m&2 else 0)^(16777216 if m&4 else 0);ap=2076672+(8192 if m&1 else 0)+(32768 if m&2 else 0)
  if (ap if m&4 else-ap&M)!=D12_8[m]:e+=1
  ai=2836414464^(536870912 if m&1 else 0)^(16777216 if m&2 else 0) if m&4 else(624515241,354822640,1040377356,0)[m]
  if ai!=W17_8[m]:e+=1
  if q(f(D14_8[m],P,-K32_ORD[0]&M))[1]!=ah:e+=1
 for k in range(32):
  dk=549982370^(448 if k&1 else 0)^(4262453248 if k&2 else 0)^(1073733632 if k&4 else 0)^(1072700928 if k&8 else 0)^(1040444 if k&16 else 0);fb=2402974840^(2147550312 if k&1 else 0)^(2130770968 if k&2 else 0)^(2679895048 if k&4 else 0)^(3745122572 if k&8 else 0)^(12644382 if k&16 else 0)
  if dk!=K32_ORD[k] or fb!=FB32[k]:e+=1
 h=0;L=0
 for k in range(32):
  ad=k>>2&1;aj=D12_8[6 if ad else 2];ak=4292857856 if ad else 2076672;yk=N(FB32[k],K32_ORD[k])+aj&M
  if yk!=ak:h+=1
  else:L+=1
 return{'b5k20_f128_ok':int(E==0 and Q),'d12_8_ok':int(r==0),'fam0_d10_ok':int(o==0),'n_distinct_d10':len(I),'all256_w14_ok':int(a==0),'alg_r41b1_ok':int(e==0),'qft_ga_pass':F,'qft_gb_drop':J,'qft_j28_pass':t,'qft_j32_pass':K,'live_j28_ret':round(t/max(1,F),4),'fb32_canon_ok':int(h==0),'fb32_matched':L,'complete':int(E==0 and Q and int(r==0) and int(o==0) and int(a==0) and int(e==0) and int(h==0))}
def main():
 aA=json.loads(sys.stdin.read());aq=[]
 for tr in aA.get('trials',[]):ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']));aq.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':aq},separators=(',',':'))+'\n')
if __name__=='__main__':main()
