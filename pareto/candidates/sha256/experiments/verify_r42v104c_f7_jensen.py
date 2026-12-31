import hashlib,json,sys
M,N=0xffffffff,100000000
D15_B0,D15_B1,D14=0x7eabc180,0x7eac3e80,0x1f38115e
SB=[5200472, 26878916, 26955087, 131996593, 233490274, 251110720]
P1=[0.05200472, 0.26878916, 0.26955087, 1.31996593, 2.33490274, 2.5111072]
F13_W6,F13_K76=509605,797002
PP=3.0507979158252115e-38
PC=3.223661426134678e-37
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s_=lambda x:r_(x,7)^r_(x,18)^(x>>3)
t_=lambda m:(((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3))&M
u_=lambda w,d:(s_((w+d)&M)-s_(w))&M
g_=lambda d,x:((d^x)&1)==0 and((((d^x)>>1)^d)&((~x)&0x7fffffff))==0
def _si():
 R=[0]*32
 for j in range(32):
  c=s_(1<<j)
  for b in range(32):R[b]|=((c>>b)&1)<<j
 I=[1<<b for b in range(32)]
 for k in range(32):
  p=next(b for b in range(k,32)if(R[b]>>k)&1);R[k],R[p]=R[p],R[k];I[k],I[p]=I[p],I[k]
  for b in range(32):
   if b!=k and(R[b]>>k)&1:R[b]^=R[k];I[b]^=I[k]
 return I
IR=_si();ap=lambda y:sum((((IR[b]&y).bit_count())&1)<<b for b in range(32))
def u(R,pv,rh,mv,vv):
 v=vv&1
 for i in range(31,-1,-1):
  bm=1<<i
  if mv&bm:
   if pv[0]&bm:mv^=R[i];v^=(rh[0]>>i)&1
   else:R[i]=mv;pv[0]|=bm;rh[0]|=bm if v else 0;return 1
 return v==0
def _cf(dW,T,ER,E5,EL,CR,CL,K8):
 cs=[]
 def df(b,cb,vl):
  if len(cs)>=64:return
  if b==32:
   y=s_(vl)
   if not g_(dW,vl)or not g_(T,y):return
   R=[0]*32;pv=[0];rh=[0];cx=(dW^vl)>>1;cy=(T^y)>>1
   for i in range(31):
    bm=1<<i
    if(vl&bm)and not u(R,pv,rh,bm,(cx>>i)&1):return
    if(y&bm)and not u(R,pv,rh,t_(bm),(cy>>i)&1):return
   cs.append((pv[0],[(R[i]&((1<<i)-1),(rh[0]>>i)&1)if(pv[0]>>i)&1 else(0,0)for i in range(32)]));return
  tb=(dW>>b)&1;xb=tb^cb;nv=vl|(xb<<b)
  if b==31:df(32,0,nv)
  elif xb==0:df(b+1,tb,nv)
  else:df(b+1,0,nv);df(b+1,1,nv)
 df(0,0,0);cm,c1,e1,c2,e2,o=(CR-dW)&M,EL&E5,(~EL)&M,ER&E5,(~ER)&M,(K8+T)&M
 def st(i,s,wb):
  a=((cm>>i)&1)-wb-((s>>2)&1);b=((CL>>i)&1)-wb-((s>>1)&1)
  c=(((c2>>i)&1)^(((e2>>i)&1)&(a&1)))-(((c1>>i)&1)^(((e1>>i)&1)&(b&1)))-(s&1)
  return(c&1)==((o>>i)&1),(((a&M)>>31)<<2)|(((b&M)>>31)<<1)|((c&M)>>31)
 dp=[1]
 for i in range(32):
  cu=dp[-1];nx=0
  for s in range(8):
   if(cu>>s)&1:
    for wb in(0,1):
     ok,ns=st(i,s,wb)
     if ok:nx|=1<<ns
  if not nx:return 0,0
  dp.append(nx)
 dv=[0]*33;dv[32]=dp[32]
 for i in range(31,-1,-1):
  cu=dp[i];vn=dv[i+1];v=0
  for s in range(8):
   if(cu>>s)&1:
    for wb in(0,1):
     ok,ns=st(i,s,wb)
     if ok and(vn>>ns)&1:v|=1<<s;break
  dv[i]=v
 fd=[0];wk=[0];sn=[0]
 def jd(pm,rl,b,s,w):
  if fd[0]>=32 or sn[0]>=4096:return
  sn[0]+=1
  if b==32:wk[0]+=int(u_(w,dW)==T);fd[0]+=1;return
  for wb in((rl[b][1]^((rl[b][0]&w).bit_count()&1),)if(pm>>b)&1 else(0,1)):
   ok,ns=st(b,s,wb)
   if ok and(dv[b+1]>>ns)&1:jd(pm,rl,b+1,ns,w|(wb<<b))
 for pm,rl in cs:jd(pm,rl,0,0,0)
 return fd[0],wk[0]
def dc5_128_ok():
 w00,w01,w10,w11,w20,w21,w30,w31=0x50c27a0a,0x50c07a0a,0xd0c07e02,0xd0027e02,0x50c07a0a,0x50027a0a,0xd0027e02,0xd0007e02
 d13=[0x00205000,0x00203000,0x001fd000,0x001fb000]
 im0=[0x00205000,0x00203000,0x00205000,0x00203000];im1=[0x001fd000,0x001fb000,0x001fd000,0x001fb000]
 seen=set();vm=0;bad=0
 for br0 in(0,1):
  cw0=w00^0x00020801 if(w00&1)else w00;c0=cw0^0x00020801 if br0 else cw0
  cw2=c0^0x40060204 if((c0>>2)&1)else c0
  for br2 in(0,1):
   c2=cw2^0x40060204 if br2 else cw2;fd=c2^w00
   for grp in(0,1):
    cg=w10^fd if grp else c2;cw7=cg^0x80 if((cg>>7)&1)else cg
    for br7 in(0,1):
     c7=cw7^0x80 if br7 else cw7
     da,db=(1,3)if grp else(0,2);wa0,wa1,wb0,wb1=(w10,w11,w30,w31)if grp else(w00,w01,w20,w21);f07=c7^wa0
     for dk in(0,1):
      di=db if dk else da;wp0,wp1=(wb0,wb1)if dk else(wa0,wa1);cp=wb0^f07 if dk else c7;fdd=cp^wp0
      for br17 in(0,1):
       pk=(br0^br17^1)if di in(0,3)else 0;cb=wp1^fdd if pk else cp
       c17=cb^0x00860000 if(((cb>>17)&1)!=br17)else cb;cw18=c17^0x00440000 if((c17>>18)&1)else c17
       for br18 in(0,1):
        c18=cw18^0x00440000 if br18 else cw18;dv=u_(c18,D14)
        t0=(0-d13[di]-im0[di])&M;t1=(0-d13[di]-im1[di])&M
        if dv not in(t0,t1):bad+=1
        seen.add((di,c18));vm|=(c18^w00)
 cu_set={0,2,3,7,9,10,11,17,18,22,23,30,31}
 cu_ok=all((((vm>>b)&1)!=0)==(b in cu_set)for b in range(32))
 return int(len(seen)==128 and bad==0 and cu_ok and vm==0xc0c60e8d)
def main():
 r=sys.stdin.read();ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 sd=set();cl=0;sn={}
 for e in range(32):
  fm,u0,u1,u2,u3=(e>>4)&1,(e>>3)&1,(e>>2)&1,(e>>1)&1,e&1
  g=((D15_B1 if fm else D15_B0)+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M
  b8=((0-(1<<25)if u0 else 1<<25)+(0-(1<<23)if u1 else 1<<23))&M
  shs=(0,0x07ff0000 if fm else 0x08010000,0xf7ff0000 if fm else 0xf8010000,(b8-(1<<15))&M,(b8+(1<<15))&M,b8,((0-(1<<25)if u0 else 1<<25)+(0-(1<<16)if fm else 1<<16))&M)
  for si,sh in enumerate(shs):
   d6=((0-g)-sh)&M;sd.add((si,e,d6))
   if(e,d6)in sn:cl+=1
   sn[(e,d6)]=si
 iv=int(all(s_(ap(1<<b))==(1<<b)for b in range(32)))
 rw=int(all(abs(SB[i]/N-P1[i])<1e-12 for i in range(6)))
 tp=sum(P1);f13_r=F13_K76/F13_W6;po=int(abs(PP*f13_r*tp-PC)/PC<1e-9);d5=dc5_128_ok()
 wo=int(iv and rw and len(sd)==224 and cl==0 and po and d5);out=[];tw=(0-D14)&M
 for tr in ts:
  hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v104bf7").digest();ws=[int.from_bytes(hb[4*i:4*i+4],"little")for i in range(8)]
  e=ws[0]&31;si=(ws[0]>>5)%7;fm,u0,u1,u2,u3=(e>>4)&1,(e>>3)&1,(e>>2)&1,(e>>1)&1,e&1
  g=((D15_B1 if fm else D15_B0)+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M
  b8=((0-(1<<25)if u0 else 1<<25)+(0-(1<<23)if u1 else 1<<23))&M
  shs=(0,0x07ff0000 if fm else 0x08010000,0xf7ff0000 if fm else 0xf8010000,(b8-(1<<15))&M,(b8+(1<<15))&M,b8,((0-(1<<25)if u0 else 1<<25)+(0-(1<<16)if fm else 1<<16))&M)
  fd,wk=_cf(((0-g)-shs[si])&M,tw,ws[1],ws[2],ws[3],ws[4],ws[5],ws[6])
  out.append({"trial":int(tr["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":{"s0inv_ok":iv,"raw_cnt_ok":rw,"arms224_ok":int(len(sd)==224 and cl==0),"dc5_128_ok":d5,"p_core_ok":po,"ch8_fd":fd,"ch8_wk_ok":int(wk==fd),"complete":wo&int(wk==fd)}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
