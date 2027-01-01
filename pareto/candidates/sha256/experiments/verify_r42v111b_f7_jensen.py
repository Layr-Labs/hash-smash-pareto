import hashlib,json,sys
M,N,D7,D50,D51,D4,D6=0xffffffff,100000000,0x11002000,0x7eabc180,0x7eac3e80,0x1f38115e,0x05fe0000
SB=[67507774,5366640,5381869,26579547,46615273,50207897]
NA=[1300000000,20000000,20000000,20000000,20000000,20000000]
P1=[0.05192905692307692,0.268332,0.26909345,1.32897735,2.33076365,2.51039485]
FK,FW,PP,PC=797002,509605,3.0507979158252115e-38,3.2251738112366622e-37
DM,DB=0x2021210181840421010020242421818181842420202101042421818101002028181242004048084242081818084040404048080818124248080040424248181,(0x80000000,0x8000000,0x3000000,0x200000,0x40000,0x10000,0x2000,0x80,4,2)
DW9=[(0x606b6dc1+sum(((m>>i)&1)*DB[i]for i in range(5))+(((m>>1)^(m>>4))&1)*DB[5]+sum(((m>>i)&1)*DB[i+1]for i in range(5,9)))&M for m in range(512)if(DM>>m)&1]
r_=lambda x,n:((x>>n)|(x<<(32-n)))&M
s_=lambda x:r_(x,7)^r_(x,18)^(x>>3)
t_=lambda m:(((m<<7)|(m>>25))^((m<<18)|(m>>14))^(m<<3))&M
u_=lambda w,d:(s_((w+d)&M)-s_(w))&M
g_=lambda d,x:((d^x)&1)==0 and((((d^x)>>1)^d)&((~x)&0x7fffffff))==0
def _si():
 R=[sum(((s_(1<<j)>>b)&1)<<j for j in range(32))for b in range(32)];I=[1<<b for b in range(32)]
 for k in range(32):
  p=next(b for b in range(k,32)if(R[b]>>k)&1);R[k],R[p]=R[p],R[k];I[k],I[p]=I[p],I[k]
  for b in range(32):
   if b!=k and(R[b]>>k)&1:R[b]^=R[k];I[b]^=I[k]
 return I
IR=_si();ap=lambda y:sum((((IR[b]&y).bit_count())&1)<<b for b in range(32))
def u(R,pv,rh,mv,vv):
 v=vv&1
 for i in range(31,-1,-1):
  if mv&(bm:=1<<i):
   if pv[0]&bm:mv^=R[i];v^=(rh[0]>>i)&1
   else:R[i]=mv;pv[0]|=bm;rh[0]|=bm if v else 0;return 1
 return v==0
def _gy(tg):
 o=[];st=[(0,0,0)]
 while st:
  vl,b,cb=st.pop()
  if b==32:o+=[vl];continue
  tb=(tg>>b)&1;xb=tb^cb;nv=vl|(xb<<b)
  st+=[(nv,32,0)]if b==31 else([(nv,b+1,tb)]if not xb else[(nv,b+1,1),(nv,b+1,0)])
 return o
def _cd(dw,T,yr,er,e5,el,cr,cl):
 K=((dw^(dw>>1))&0x7fffffff)|((dw<<31)&M);cm,c1,e1,c2,e2=(cr-dw)&M,el&e5,(~el)&M,er&e5,(~er)&M;vs=set();wk=wf=0
 for rm,rv,x,y in yr:
  if(K&rm)!=rv:continue
  R=[0]*32;pv=[0];rh=[0];cx=(dw^x)>>1;cy=(T^y)>>1;ok=1
  for i in range(31):
   bm=1<<i
   if(x&bm)and not u(R,pv,rh,bm,(cx>>i)&1)or(y&bm)and not u(R,pv,rh,t_(bm),(cy>>i)&1):ok=0;break
  if not ok:continue
  fb=[i for i in range(32)if not((pv[0]>>i)&1)]
  if len(fb)>12:continue
  for mm in range(1<<len(fb)):
   w=sum(1<<fbj for j,fbj in enumerate(fb)if(mm>>j)&1)
   for i in range(32):
    if(pv[0]>>i)&1:w|=(((rh[0]>>i)&1)^(((R[i]&((1<<i)-1))&w).bit_count()&1))<<i
   wf+=1;wk+=u_(w,dw)==T;vs.add(((c2^(e2&((cm-w)&M)))-(c1^(e1&((cl-w)&M)))-T)&M)
 return len(vs),wf,wk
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
    if(vl&bm)and not u(R,pv,rh,bm,(cx>>i)&1)or(y&bm)and not u(R,pv,rh,t_(bm),(cy>>i)&1):return
   cs.append((pv[0],[(R[i]&((1<<i)-1),(rh[0]>>i)&1)if(pv[0]>>i)&1 else(0,0)for i in range(32)]));return
  tb=(dW>>b)&1;xb=tb^cb;nv=vl|(xb<<b)
  if b==31:df(32,0,nv)
  elif not xb:df(b+1,tb,nv)
  else:df(b+1,0,nv);df(b+1,1,nv)
 df(0,0,0);cm,c1,e1,c2,e2,o=(CR-dW)&M,EL&E5,(~EL)&M,ER&E5,(~ER)&M,(K8+T)&M
 def st(i,s,wb):
  a=((cm>>i)&1)-wb-((s>>2)&1);b=((CL>>i)&1)-wb-((s>>1)&1);c=(((c2>>i)&1)^(((e2>>i)&1)&(a&1)))-(((c1>>i)&1)^(((e1>>i)&1)&(b&1)))-(s&1)
  return(c&1)==((o>>i)&1),(((a&M)>>31)<<2)|(((b&M)>>31)<<1)|((c&M)>>31)
 dp=[1]
 for i in range(32):
  nx=0
  for s in range(8):
   if(dp[-1]>>s)&1:
    for wb in(0,1):
     ok,ns=st(i,s,wb)
     if ok:nx|=1<<ns
  if not nx:return 0,0
  dp+=[nx]
 dv=[0]*33;dv[32]=dp[32]
 for i in range(31,-1,-1):
  dv[i]=sum(1<<s for s in range(8)if(dp[i]>>s)&1 and any(ok and(dv[i+1]>>ns)&1 for wb in(0,1)for ok,ns in[st(i,s,wb)]))
 fd=[0];wk=[0];sn=[0]
 def jd(pm,rl,b,s,w):
  if fd[0]>=32 or sn[0]>=4096:return
  sn[0]+=1
  if b==32:wk[0]+=u_(w,dW)==T;fd[0]+=1;return
  for wb in((rl[b][1]^((rl[b][0]&w).bit_count()&1),)if(pm>>b)&1 else(0,1)):
   ok,ns=st(b,s,wb)
   if ok and(dv[b+1]>>ns)&1:jd(pm,rl,b+1,ns,w|(wb<<b))
 for pm,rl in cs:jd(pm,rl,0,0,0)
 return fd[0],wk[0]
def d5ok():
 W=(0x50c27a0a,0x50c07a0a,0xd0c07e02,0xd0027e02,0x50c07a0a,0x50027a0a,0xd0027e02,0xd0007e02)
 d13=(0x205000,0x203000,0x1fd000,0x1fb000);sn=set();vm=bad=0
 for b0 in(0,1):
  c0=W[0]^0x20801 if(W[0]&1)^b0 else W[0]
  for b2 in(0,1):
   c2=c0^0x40060204 if((c0>>2)&1)^b2 else c0;fd=c2^W[0]
   for gp in(0,1):
    cg=W[2]^fd if gp else c2
    for b7 in(0,1):
     c7=cg^0x80 if((cg>>7)&1)^b7 else cg;a0,a1,wb0,wb1=(W[2],W[3],W[6],W[7])if gp else(W[0],W[1],W[4],W[5]);f7=c7^a0
     for dk in(0,1):
      di=(3 if gp else 2)if dk else(1 if gp else 0);_,wp1=(wb0,wb1)if dk else(a0,a1);cp=wb0^f7 if dk else c7
      for b17 in(0,1):
       cb=wp1^(cp^wb0 if dk else cp^a0)if(di in(0,3)and(b0^b17^1))else cp;c17=cb^0x860000 if((cb>>17)&1)^b17 else cb
       for b18 in(0,1):
        c18=c17^0x440000 if((c17>>18)&1)^b18 else c17;dv=u_(c18,D4)
        bad+=dv not in((0-2*d13[di])&M,(0-d13[di]-(0x205000-(di&1)*0x2000 if dv==((0-d13[di]-(0x205000-(di&1)*0x2000))&M)else 0x1fd000-(di&1)*0x2000))&M)
        sn.add((di,c18));vm|=c18^W[0]
 return int(len(sn)==128 and not bad and vm==0xc0c60e8d)
def sm(s):
 s=(s+0x9e3779b97f4a7c15)&0xffffffffffffffff;z=s;z=((z^(z>>30))*0xbf58476d1ce4e5b9)&0xffffffffffffffff;z=((z^(z>>27))*0x94d049bb133111eb)&0xffffffffffffffff;return s,(z^(z>>31))&0xffffffffffffffff
def main():
 r=sys.stdin.read();ts=(json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"4269:{i}".encode()).hexdigest()}for i in range(256)]})["trials"]
 sd=set();cl=0;sn={}
 for e in range(32):
  fm,u0,u1,u2,u3=(e>>4)&1,(e>>3)&1,(e>>2)&1,(e>>1)&1,e&1;g=((D51 if fm else D50)+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M;b8=((0-(1<<25)if u0 else 1<<25)+(0-(1<<23)if u1 else 1<<23))&M
  for si,sh in enumerate((0,0x7ff0000 if fm else 0x8010000,0xf7ff0000 if fm else 0xf8010000,(b8-0x8000)&M,(b8+0x8000)&M,b8,((0-(1<<25)if u0 else 1<<25)+(0-(1<<16)if fm else 1<<16))&M)):
   d6=((0-g)-sh)&M;sd.add((si,e,d6));cl+=(e,d6)in sn;sn[(e,d6)]=si
 iv=int(all(s_(ap(1<<b))==(1<<b)for b in range(32)));rw=int(all(abs(SB[i]/NA[i]-P1[i])<1e-12 for i in range(6)));po=int(abs(PP*(FK/FW)*sum(P1)-PC)/PC<1e-9);d5=d5ok();T0=(0-D6)&M
 yr0=[((~(x:=ap(y))&0x7fffffff)|0x80000000,((x>>1)&(~x&0x7fffffff))|((x<<31)&M),x,y)for y in _gy(T0)]
 wo=int(iv and rw and len(sd)==224 and not cl and po and d5);out=[];tw=(0-D4)&M
 for tr in ts:
  ti=int(tr["trial"]);hb=hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v111bh4").digest();ws=[int.from_bytes(hb[4*i:4*i+4],"little")for i in range(8)]
  e=ws[0]&31;si=(ws[0]>>5)%7;fm,u0,u1,u2,u3=(e>>4)&1,(e>>3)&1,(e>>2)&1,(e>>1)&1,e&1;g=((D51 if fm else D50)+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&M;b8=((0-(1<<25)if u0 else 1<<25)+(0-(1<<23)if u1 else 1<<23))&M
  shs=(0,0x7ff0000 if fm else 0x8010000,0xf7ff0000 if fm else 0xf8010000,(b8-0x8000)&M,(b8+0x8000)&M,b8,((0-(1<<25)if u0 else 1<<25)+(0-(1<<16)if fm else 1<<16))&M)
  fd,wk=_cf(((0-g)-shs[si])&M,tw,ws[1],ws[2],ws[3],ws[4],ws[5],ws[6]);st_=int.from_bytes(hb[:8],"little");nd=4096 if ti==0 else 8;hd=tv=wf=ko=0
  for k in range(nd):
   st_,q1=sm(st_);st_,q2=sm(st_);st_,q3=sm(st_);b01=(q1>>32)&31;el=q2&M;dw8=(0-D7-u_(q1&M,DW9[k%96]))&M
   d15=((D51 if(b01>>4)&1 else D50)+(((b01>>3)&1)<<25)+(((b01>>2)&1)<<23)+(((b01>>1)&1)<<21)+((b01&1)<<19))&M
   nv,f_,k_=_cd(dw8,T0,yr0,(el+(0-d15))&M,(q2>>32)&M,el,((q3&M)+dw8)&M,q3&M);hd+=bool(nv);tv+=nv;wf+=f_;ko+=k_
  ph=tv/nd;fo=int(u_(0x50c0720b,D4)in((0-0x40a000)&M,(0-0x402000)&M)and len(DW9)==96)
  out+=[{"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"s0inv_ok":iv,"raw_cnt_ok":rw,"arms224_ok":int(len(sd)==224 and not cl),"dc5_128_ok":d5,"p_core_ok":po,"ch8_n":nd,"ch8_fd":hd,"ch8_v":tv,"ch8_p1_hat":round(ph,5),"ch8_wk_ok":int(wk==fd and ko==wf),"f13_ok":fo,"adds_statistical_power":0,"complete":int(wo and wk==fd and ko==wf and fo and(0<=ph<=1.5 if ti==0 else 1))}}]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
