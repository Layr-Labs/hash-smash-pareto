import json,math,struct,sys
M=0xFFFFFFFF;B31=0x80000000;D4R=0x8013bf80;DW10=0x14044aa8
D11T=(0xffdfb000,0x00205000,0xffe05000,0x001fb000);T12T=(0x0040a000,0xffbf6000,0x003f6000,0xffc0a000)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M
d13p=lambda p:0x80144080^(0x1f8000 if p&1 else 0)^(0xffe07f00 if p&2 else 0)^(0x7f00 if p&16 else 0)
d9p=lambda p:0xbffd843f^(0x780 if p&4 else 0)^(0xf800 if p&8 else 0)^(B31 if p&16 else 0)
w14pm=lambda p,m:0x8b30c9ea^(0x40600200 if p&1 else 0)^(0xa1914a00 if p&2 else 0)^(0x11000 if p&4 else 0)^(0x40100200 if p&8 else 0)^(0xd000 if p&16 else 0)^(0x2000 if m&1 else 0)^(0x40000 if m&2 else 0)
def did_t(t):
 t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3
 return((t8^t1^p8^t6)<<1)|((t7^t1^t6)^(t8^t1^p8^t6))
def rc_t(t):
 t0=t&1;t1=(t>>1)&1;t2=(t>>2)&1;t3=(t>>3)&1;t4=(t>>4)&1;t5=(t>>5)&1;t6=(t>>6)&1;t7=(t>>7)&1;t8=(t>>8)&1;p8=(t1&t2)^t3;c8=p8^(t1&t2&t3)
 return 4|(t0<<3)|((t0^1)<<4)|(0xE0 if t1 else 0)|(t2<<8)|(t3<<9)|(0xC00 if c8 else 0)|((c8^1)<<12)|(t4<<13)|((t4^1)<<14)|(t5<<16)|(0x60000 if not t5 else 0)|(3<<20)|(0xC00000 if t6 else 0)|((t6^1)<<24)|(0x1E000000 if t7 else 0)|((t7^1)<<29)|(t8<<30)|((t8^1)<<31)
_S=[0]*32;_U=[[]for _ in range(32)];_Z=[[]for _ in range(32)]
for _r in range(32):
 for _c in range(32):
  if(s0(1<<_c)>>_r)&1:_S[_r]|=1<<_c;_U[_r].append(_c);_Z[_c].append(_r)
def cnt_ds0(d,T):
 dd=(d^(d<<1))&M;dt=(T^(T<<1))&M
 def pr(zv,zm,uv,um,zq,uq):
  while zq or uq:
   while zq:
    i=zq.pop();vi=(zv>>i)&1
    if i<31 and not vi:
     j=i+1;b=1<<j;q=(dd>>j)&1
     if zm&b:
      if((zv>>j)&1)!=q:return
     else:zm|=b;zv|=b*q;zq.append(j)
    if i>0 and vi!=((dd>>i)&1):
     j=i-1;b=1<<j
     if zm&b:
      if not(zv&b):return
     else:zm|=b;zv|=b;zq.append(j)
    for ui in _Z[i]:
     ub=1<<ui;a=c=u=0
     for zj in _U[ui]:
      zb=1<<zj
      if zm&zb:a^=(zv>>zj)&1
      else:u=zj;c+=1
     if um&ub:
      a^=(uv>>ui)&1
      if not c:
       if a:return
      elif c==1:zb=1<<u;zm|=zb;zv|=zb*a;zq.append(u)
     elif not c:um|=ub;uv|=ub*a;uq.append(ui)
   while uq:
    i=uq.pop();vi=(uv>>i)&1
    if i<31 and not vi:
     j=i+1;b=1<<j;q=(dt>>j)&1
     if um&b:
      if((uv>>j)&1)!=q:return
     else:um|=b;uv|=b*q;uq.append(j)
    if i>0 and vi!=((dt>>i)&1):
     j=i-1;b=1<<j
     if um&b:
      if not(uv&b):return
     else:um|=b;uv|=b;uq.append(j)
    a=vi;c=u=0
    for zj in _U[i]:
     zb=1<<zj
     if zm&zb:a^=(zv>>zj)&1
     else:u=zj;c+=1
    if not c:
     if a:return
    elif c==1:zb=1<<u;zm|=zb;zv|=zb*a;zq.append(u)
  return zv,zm,uv,um
 def ac(a,x):
  c=a^x
  if c&1:return
  mw=vw=0
  for b in range(31):
   ab=(a>>b)&1;cb=(c>>b)&1;nc=(c>>(b+1))&1
   if ab==cb:
    if nc!=ab:return
   else:mw|=1<<b;vw|=nc<<b
  return mw,vw
 def ga(B,row):
  for c in range(31,-1,-1):
   if(row>>c)&1:
    if c in B:row^=B[c]
    else:B[c]=row;return 1
  return(row>>32)==0
 s=pr(d&1,1,T&1,1,[0],[0])
 if not s:return 0
 sk=[s];tot=0
 while sk:
  zv,zm,uv,um=sk.pop()
  if zm==M:
   if um==M:
    c1=ac(d,zv);c2=ac(T,s0(zv))
    if not c1 or not c2:continue
    mw,vw=c1;mg,vg=c2;B={};ok=1
    for i in range(32):
     if(mw>>i)&1 and not ga(B,(1<<i)|(((vw>>i)&1)<<32)):ok=0;break
    if ok:
     for i in range(32):
      if(mg>>i)&1 and not ga(B,_S[i]|(((vg>>i)&1)<<32)):ok=0;break
    if ok:tot+=1<<(32-len(B))
   continue
  iv=(~zm)&M;pk=(iv&-iv).bit_length()-1;bt=1<<pk
  for v in(0,1):
   ns=pr(zv|(bt*v),zm|bt,uv,um,[pk],[])
   if ns:sk.append(ns)
 return tot
def rt(sb,ti):
 p=sb[0]&31;m=sb[1]&3;t9=(sb[2]|(sb[3]<<8))&511;did=did_t(t9)
 d13=d13p(p);w14=w14pm(p,m);d12=(rc_t(t9)-D4R)&M;d11=D11T[did]
 w13=struct.unpack('<I',(sb*4)[:4])[0];w4=struct.unpack('<I',(sb*4)[4:8])[0]
 ds0_13=(s0((w13+d13)&M)-s0(w13))&M;d13_lsb_ok=int((d13&0xFF)==0x80)
 w4_r=(w4-d13)&M;d4_ok=int(((w4-w4_r)&M)==d13 and w4_r!=w4)
 dom_ok=int(all((w14pm(p,mm)&0x1FF)==0x1EA for mm in range(4))and((((w13<<1)|1)&1)==1)and((((w13<<1)|1)&0x1FF)!=0x1EA))
 dw14_ok=int(((w14+0x0a020000)&0x1FF)==0x1EA)
 f13=cnt_ds0(d13,(-d12)&M);f12=cnt_ds0(d12,T12T[did]);f11=cnt_ds0(d11,(-DW10)&M);f10=cnt_ds0(DW10,(-d9p(p))&M);f4=cnt_ds0((-d13)&M,d12)
 fok=int(f13>=141056 and f12==512 and f11>=1271808 and f10>=131072 and f4>=141056)
 if ti==0:
  f11a=[cnt_ds0(D11T[j],(-DW10)&M)for j in range(4)];f10a=[cnt_ds0(DW10,(-d9p(j))&M)for j in range(32)]
  a11=sum(f11a)//4;m10=min(f10a);a10=sum(f10a)//32;ok0=int(a11==1350016 and m10==131072 and a10==134596 and fok)
  return{'p':p,'m4':m,'d13_lsb_ok':d13_lsb_ok,'ds0_13_nz':int(ds0_13!=0),'d4_cancel_ok':d4_ok,'dom_disjoint':int(dom_ok and dw14_ok),'f13_live':f13,'f12_live':f12,'f11_live':f11,'f10_live':f10,'f4_live':f4,'f11_avg_4b':a11,'f10_min_32b':m10,'f10_avg_32b':a10,'f13_per_o_nom':round(128*512*f13/(1<<32),4),'complete':int(d13_lsb_ok and d4_ok and dom_ok and dw14_ok and ok0)}
 return{'p':p,'m4':m,'t9':t9,'d13_lsb_ok':d13_lsb_ok,'ds0_13_nz':int(ds0_13!=0),'d4_cancel_ok':d4_ok,'dom_disjoint':int(dom_ok and dw14_ok),'f13_live':f13,'f12_live':f12,'f11_live':f11,'f10_live':f10,'f4_live':f4,'complete':int(d13_lsb_ok and d4_ok and dom_ok and dw14_ok and fok)}
def main():
 trs=json.loads(sys.stdin.read()).get('trials',[])
 o=[]
 for tr in trs:
  ti=int(tr.get('trial',tr.get('trial_index',0)));sb=bytes.fromhex(str(tr['seed']))
  o.append({'trial':ti,'message_a_hex':None,'message_b_hex':None,'observations':rt(sb,ti)})
 sys.stdout.write(json.dumps({'schema_version':1,'trials':o},separators=(',',':'))+'\n')
if __name__=='__main__':main()
