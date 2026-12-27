"""Live full-32-bit F_8(W[8], T_8=0x8154c4a0) carry-propagation solver verification for R43 v4 (0 file reads)."""
import hashlib,json,struct,sys
M=0xFFFFFFFF; M31=0x7FFFFFFF; M64=0xFFFFFFFFFFFFFFFF
DW17,DW16,DW15=0x09FE0000,0x7EABBE80,0x20C810A2; T8=0x8154C4A0; EI=b"r43-v4-h4-r8-f8-live"
F15=(0x8F387479,0x8F3874F9,0x8F3A7C78,0x8F3A7CF8,0x8F7C7479,0x8F7C74F9,0x8F7E7C78,0x8F7E7CF8,
       0x8FBC7C78,0x8FBC7CF8,0x8FBE7479,0x8FBE74F9,0x8FF87C78,0x8FF87CF8,0x8FFA7479,0x8FFA74F9,
       0xCF3C7E7C,0xCF3C7EFC,0xCF3E767D,0xCF3E76FD,0xCF787E7C,0xCF787EFC,0xCF7A767D,0xCF7A76FD,
       0xCFB8767D,0xCFB876FD,0xCFBA7E7C,0xCFBA7EFC,0xCFFC767D,0xCFFC76FD,0xCFFE7E7C,0xCFFE7EFC)
R32=range(32)
rr=lambda x,n:((x>>n)|(x<<(32 -n)))&M; rl=lambda x,n:((x<<n)|(x>>(32 -n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3); s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ds0=lambda w,d:(s0((w+d)&M)-s0(w))&M; ds1=lambda w,d:(s1((w+d)&M)-s1(w))&M
S0R=tuple(sum(((s0(1<<b)>>r)&1)<<b for b in R32) for r in R32)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def _msb(m):
 p=0
 for s in (16,8,4,2,1):
  if m>>s:m>>=s; p+=s
 return p
def _sw(k,v,m,x):
 if (v^x)&(k&m):return None
 n=m&(~k&M); return (k|n,v|(x&n),1 if n else 0)
def _ad(z,d):
 kx,vx,ky,vy,kd,vd,kc,vc=z; ch=0
 if ((vy^vx^vd)&kx&ky&kd) or ((vc^vd^d)&kc&kd):return None
 for m,x,i in ((kx&ky,vx^vy,2),(kx&kd,vx^vd,1),(ky&kd,vy^vd,0)):
  nm=m&(~(kx,ky,kd)[i]&M)
  if nm:
   ch=1
   if i==0:kx|=nm; vx|=x&nm
   elif i==1:ky|=nm; vy|=x&nm
   else:kd|=nm; vd|=x&nm
 for m,x,g in ((kd,vd^d,1),(kc,vc^d,0)):
  r=_sw(kc,vc,m,x) if g else _sw(kd,vd,m,x)
  if not r:return None
  if g:kc,vc,c=r
  else:kd,vd,c=r
  ch|=c
 d0=kd&(~vd&M)&M31; d1=kd&vd&M31
 for fl,g,mm,vv in ((d0,0,(d0<<1)&M,((d&d0)<<1)&M),
             (d1&(kx&d1),0,((kx&d1)<<1)&M,((vx&kx&d1)<<1)&M),
             ((kc>>1)&d1,1,(kc>>1)&d1,(vc>>1)&d1)):
  if fl:
   r=_sw(kx,vx,mm,vv) if g else _sw(kc,vc,mm,vv)
   if not r:return None
   if g:kx,vx,c=r
   else:kc,vc,c=r
   ch|=c
 cd=(kc>>1)&((vc>>1)^d)&M31
 if cd:
  r=_sw(kd,vd,cd,cd)
  if not r:return None
  kd,vd,c=r; ch|=c; r=_sw(kx,vx,cd,(vc>>1)&cd)
  if not r:return None
  kx,vx,c=r; ch|=c
 f0=((kc>>1)&(~((vc>>1)^d)&M))&(kx&(vx^d))&M31
 if f0:
  r=_sw(kd,vd,f0,0)
  if not r:return None
  kd,vd,c=r; ch|=c
 return (kx,vx,ky,vy,kd,vd,kc,vc),ch
def _ls(ks,vs,kd,vd):
 ch=0; k0,v0,k1,v1,k2,v2=rr(ks,7),rr(vs,7),rr(ks,18),rr(vs,18),(ks>>3)|0xE0000000,vs>>3
 if (v0^v1^v2^vd)&(k0&k1&k2&kd):return None
 r=_sw(kd,vd,k0&k1&k2,v0^v1^v2)
 if r is None:return None
 kd,vd,c=r; ch|=c
 for sh,ka,va,kb,vb,kt in ((7,k1,v1,k2,v2,k0),(18,k0,v0,k2,v2,k1),(-3,k0,v0,k1,v1,k2)):
  dm=ka&kb&kd&(~kt&M)
  if dm:
   vl=(va^vb^vd)&dm
   m2=rl(dm,sh) if sh>0 else (dm<<3)&M
   v2_=rl(vl,sh) if sh>0 else (vl<<3)&M
   r=_sw(ks,vs,m2,v2_)
   if r is None:return None
   ks,vs,c=r; ch|=c
 return ks,vs,kd,vd,ch
def find_f8(dw8):
 if dw8==0:return 0,0,0,0
 stk=[((0,0,0,0,0,0,1,0),(0,0,0,0,0,0,1,0))]; nd=gf=0
 while stk and nd<20000 and gf<512:
  a,b=stk.pop(); ok=ch_=1; pit=0
  while ch_ and ok and pit<32:
   pit+=1; ch_=0; ra=_ad(a,dw8)
   if ra is None:ok=0; break
   a,c1=ra; ch_|=c1; rb=_ad(b,T8)
   if rb is None:ok=0; break
   b,c2=rb; ch_|=c2; la=list(a); lb=list(b)
   for i in (0,2,4):
    rl_=_ls(la[i],la[i+1],lb[i],lb[i+1])
    if rl_ is None:ok=0; break
    la[i],la[i+1],lb[i],lb[i+1],c3=rl_; ch_|=c3
   a,b=tuple(la),tuple(lb)
  if not ok:continue
  uc=(~a[6])&0xFFFFFFFE; uu=(~b[6])&0xFFFFFFFE
  if uc or uu:
   nd+=1; lb=(uc&(-uc)) if uc else (uu&(-uu))
   if uc:stk.append((a[:6]+(a[6]|lb,a[7]|lb),b)); stk.append((a[:6]+(a[6]|lb,a[7]&(~lb&M)),b))
   else:stk.append((a,b[:6]+(b[6]|lb,b[7]|lb))); stk.append((a,b[:6]+(b[6]|lb,b[7]&(~lb&M))))
   continue
  gf+=1; piv={}; okg=1
  for j in R32:
   for m,v in (((1<<j,(a[1]>>j)&1),) if (a[0]>>j)&1 else ())+(((S0R[j],(b[1]>>j)&1),) if (b[0]>>j)&1 else ()):
    while m:
     p=_msb(m)
     if p in piv:pm,pv=piv[p]; m^=pm; v^=pv
     else:piv[p]=(m,v); break
    else:
     if v:okg=0; break
   if not okg:break
  if not okg:continue
  ps=sorted(piv)
  for i,p in enumerate(ps):
   pm,pv=piv[p]
   for q in ps[i+1:]:
    qm,qv=piv[q]
    if (qm>>p)&1:piv[q]=(qm^pm,qv^pv)
  w8=sum(1<<p for p,(_,v) in piv.items() if v)
  if ds0(w8,dw8)==T8:return 1,w8,nd,0
 return 0,0,nd,1 if stk else 0
def _rt(d9,shx,tid):
 st=int.from_bytes(hashlib.sha256(bytes.fromhex(shx)+EI+struct.pack(">Q",tid)).digest()[:8],"big")
 nc=32 if tid==0 else 3
 hits=tot_nd=max_nd=cap_h=bad=0
 for _ in range(nc):
  st,z=r64(st); w9=z&M; j9=(z>>32)&31
  dw8=(-DW17 -ds0(w9,d9[j9]))&M
  ok,w8,nd,ch_=find_f8(dw8); tot_nd+=nd; cap_h+=ch_
  if nd>max_nd:max_nd=nd
  if ok:
   hits+=1
   if ds0(w8,dw8)!=T8:bad+=1
 return {"n_ctx":nc,"f8_hits":hits,"tot_nodes":tot_nd,"max_nodes":max_nd,"cap_hits":cap_h,"bad_f8":bad}
def main():
 rq=json.loads(sys.stdin.read())
 d9=tuple((DW16 -ds1(w,DW15))&M for w in F15)
 ot=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,
           "observations":_rt(d9,it["seed"],int(it["trial"]))} for it in rq.get("trials",[])]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":
 main()
