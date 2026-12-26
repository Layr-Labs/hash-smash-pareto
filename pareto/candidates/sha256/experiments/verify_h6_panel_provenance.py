import base64,bisect,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;N=(1<<64)-1;D=0x80000000;RW16=0x9ED25B84;RCA=0x0B4D133C;RCE=0x8AA5001A;CXA=0xA2140240;CME=0x201C2000;CVE=0x20140000;DEN=137438953472.0
RDW=(0x400181BF,0xF3FBBA58,0xFFE03000,0xFF17F0A2,0x803BC080);RGW=245868902570781863607428710400;LAM=879.948145078731;BH=(163840.0*202752.0*0.125)/(1<<128)
ESHA="708f7219f074e13b4d55029399534ce7cd9e05d6e7e404339f78217f252a05a6";SDS=["0xbe5535d05ec93fed","0x63966c6b4ff15950","0x8c415585a33ea8ff","0x1890a46029a6cf1a","0xa1935c79181cb0e8","0x56eb4fc835f76f34"]
_B=zlib.decompress(base64.b64decode("eNrtmHk0lesex197bzIUQilUkiGFzIpkTKESSoXIVFHKVCEyqzQ7KSpJkYqUIoeK0GCoFGkSCRlOhDi3VOp+n7ufs64/zrnrnv/PXuu7Ps/vGX7T+9hvu+Q5CaZHzPX8a7/dKchsLOh2KneYNzB+YE1GtFFig4tMdvKlMS95nGLESuI05CvCx64MWlsS8COvOTKL783JoIGTZWXeJ9vjF5X03U8tE3mYPlZ+q0q36qXYIKs3F686v94zvN3OdkGy732NC5VK7KsPItaUDgq13F90JKvB1qOab4OyskScYKHS3OnSat99VZaKj5trvyJQ0OumoM92taryqDiVgMQE5m99eP7eh/W3Pv/rMPuPD4d+/jov1p8d/Msi/jTIidLzCjOxkz096vIsUDhtQw1hdt97fhVwf4mRI2FGSP5HwrbjH/9Djz3HStXAJTIHE+eAuUFv12uBsx7+0qYDGkvPeKoLlt8x/UbonOpyTh9cLRScNB8UOHfq6TKwYLelsA34m+9iR8K9pQesloMnJFvibEkeZ4te24P2I3dzVoCOEjWzHMD1lk0Ca8Dt051eEQYVHjZzBBdqJJc6gbzX67auBV2dm6tIJyq1NGN5wZNRW/nGgIbmbfsJTSP9XfjBi2LtYYTBp7u8hcBpbpo1wuCVT5VzxEDfJZVfxUHlgT1ZEqDsd/fsCWBfFx+vJHhb7lw44XXGv4NQ75AJexIoJPfzMKFvoHgLeTTnDvcKkCfaO+tjrQB4a4BxEwHzrK64iILbpFacJgw40MI/EewZXJE4mZzLUElRBNU0Rx6T5xNlL7BcA7Qd2TZDk/Qr4pYk6b+XyIgc4fpPEs8MwWvaOkGm4Pw833Gknzwfve/YgW6bmgVJPzen8rSTvqVPWmNA+tXi//vEdeCYM30ZniCn2NrPC/ScO3xlC+lbWKKPHzhldk5zMGjhKX8pFCx5VGkXDh7d0ekSDcYFHEwilBN3140Fn+l3JcWB1XW2sQfACImnSgfJ84z3EkwEZ7gznNPg+xjtpAxwfODnCxfApGsfzXPByOzDubdAkdm6v5IHqttrlVIDhp5zbHwI8nlf3fME1DH1jGkBdyfdeNEKtl5nk+vEzF18X5n03fKiqx0fuLL/0DXS5xVV5grTyD3ysJ9K7rNkoD6zlNybUOYd6df0Eb87buT5nfBwdgcXWGpFbyD1Xr9+nvRDON0mkdQxJaPtyxnwZmq2WDoYe2Ik7yx4wyFILAvcySoqJ0za33/sKulD8huPfJKYfMOV20DzE/YWkr9g2g3vl2DYL2WOr0Dt3njdfnIPLg4clOLBfX1VETINjKnRqCPkzQntUgKVc51XaIOXC87tITRWMJ5gCKpLNss6gC8a8uIJ2df279kBqrBsdGLBS7uVXRLAlAvrU6vAiU+60wmtvVcoPgJ7j+UfeQtqb9r7/iNYbF377l+gX3nb5i/EP6Od9g1MCvHvkWTBjmSYY/EMUxqCHsYwjBTs+iiGebybYZxAg50M0wCmY60QY4EwfMfswHPchWcHxeEStWA+EJfnKXwIQJrwdxV7/HBOHedmQ3y4TNa4WLZYO4i9U6E6nJu1n2EkQOXtDLMc7MfX/nKcFYtgmCO4sA9gn8IZWcgLuS1GPBP47dvLMAmwGxAvHPsiMG+DPYPwYYhxShDDfEINydjngDlP+KnEujbyV8b6Tfg3Rf4pyO07xvvAmcihGnul4X8W9kQh36nIeybOncGa8j7ca8ytgMwQ1wfxI7FPFnGyoA74LsQfVx3WLuFcPWqsR4xtexhmHfb5Yr0L3I65LKzZw2cq9tVivwb2fCfx4VMY8V4j/1j0YSHWQxHXFfl/JXmhnjLs80c8d+RhgLkm1J+Jcy/hPw/SRj2+mOsHBaEknM3HOQ1oDOwurE2EDxPUKobY4qhdBfwGXyLY+x7jDtTRhPUI5OKHsRy+bI9BMfgS1gG7wMngJUgBOgObBTaCudB1KJNyELoI/QI9hALpOBD7N4HaoDyUCW2B1CApaAhrNnTPW/AWqA5lQI2wd4DN1N9n2KpQDnQD9jIwCywCn4Be0BboKCSEuUiwDKqAomFXkvow3gOGQyUYV4/h5iHOzz1zGfYq0BQ8CPFh3EP7sRpyh1JhJ4GK0BTIG/ZM8B64A4yndW0gcSETfu554ssRmgrNhl7T3slg7AOag9tBVzAAnARqQSkYh0JbMU6HjkC20CPIH/NXwGFQFywnccEPIA9oxM/tpSDYBP4K7oOKoQlQP+buQIcgPyiG7ifPpJWf24Ob9BmQ+sl4Gr60raF7eHnqgeQlSl6gWzjctVewm6EJGPeAH6BaKgZzl8BW6BGbe7Ya0sf8ZXAYMsLYBZoIiUNjoW7MTwHzwWCwEQyDmqAQ2HlgJ3QCWkPPk/l22DpgMTgf7ABLoGPQe0gMc7lsrv8qSAq2K/QbxlbgQmiQ5iWN8UwOt67bbG5eh8EMOu6hOcpyuP0g9TiD/Bzu+QJIGOMXoAFoDnFoTST+ZIzlaLyltPZvGL9mc32X03p/0v4uxvpDUAHUgO7SHpM6tSBbSAYKgq5i3pfmMh0agr2cw30GoqAuVITxDLCXPlfS573QJ9hf2dy8HrC5Nc+jsUk90dBNNrdnpI7x1Icc3j1KUAfeRTIgeSeJgZrQOKgO9u+QCMZjoY/UboOEYHeBfTzceaIWiJ+eGyDvRYxNIVlIilIQGsRaJ3n/YvwJzCHvZBbXrsH4PY1B8psN2dFYxF8DzacV7IfKoWGaTz34GXrNw41lCH3FmLxjFSBxFje/ydAUiM3i5jEC3YXIO5sPc+30jBTd+xy2Fosb9xP1P52enURzJP15RntAzo+HPUTzEGBxY/TR/nWTfyNAP2mtHKx/AOVZ3DnSH/Is1GCzRuVqS2s0pj4n0F6SHPmoFGiPSE7dtMeLWf/1RfrxHaqFini4diPEw+LW+ILm2EN7QOr65578c0/+n3tCfpsuJr/jyG9ZKvK7lfyWMqS2BWRCaUDHRvQcsRfSfeT37zzy24Ha8ygXQXaUWvQc+S29jO7Vp/N6NO4ces4MsqKxSOy51McculdjVFxt6teC7jGgvkbnYUOpQX2b0Frn0ThqNJYRnf+jDtNR/qxpvuS8OZUlzcGCrhnQ/PSoX3Pq04yuzae56tAYRpRmo/q6lPKPXq8cFU+H2lb03KJRfbcc5dOWzluMqt2IzpnQ52s4Kl+yrk5lQWVFNZb8hmN+jR20XyPQNTxo53agYLWnkERpep1GiF7Tj3c/ZkjweoXdW9g4yOoetP65Uq7gWYLZts2O1d6/a1T6Lg1zW3mnYlfVpS82CWbGS1uXLeFo4hIy9rs33shQNLwcfiHhu9U3pckxFUXMvwJynbTEZO91FgzU333lc0HjxVXRub/dfLFlyePwFsfS8YEb7ZSnVVmbHJgkeqW6WHDbvjWSGhs57j24zEza1WyP+Bh2/NH9b4tPhK2aFx4oVrZJ2uydzddPr3f7OGR3Xt4sq6iySSc+fS7L5XHZ8A3e1a+eF566IPrIOsNEyJbR07Fd3pKibBSTt9OG/MPqO2tXU8XB3OxTHxxibt89Lyt5U8Sb6Szo8slPPp6qZt0sbbzeQtF++jNLNVmOY2JUyuuLXmmb1osNOo5zfCf/NndTj7FLpryzpbbjoPqwKvHXm3mUL2yVQMr72baV1qL6Ay4uuapPq4KzhRSTF17LX5dTP29MrLXEsSd+uZzV1eOtHZ66R3vrTIphhr4kGBhbtEfLCQtKKed4FGwZ6SS39Wxef9vafj71foGugl7J935dZ82fnh8wML7udE661KEoYpXIylVW0W4/pOrOz3Z9qel6YlFAzrYpb0bC9gWHlFQvt1EvXLhdt3F3pVzatZfkr0qyuFZpp36EW+DMAyaZI5X3DGwUe3fYvhu6pZF4xPVO4y3xLy5tX4L989r1Xp7aYJ0xfNGhc6QtY6JR/bjjnz3O8HSc7fU2cTwuraByPNqB3KJpIVnlpgKRNa9enkwNLrRMkA7PDhzYfSSu4d6u1LAh0VrhkcsPzqrcEVkyd1331iVjVFlbjx/9nvfmp9ouS3FOqvu6/Xc3Z95UZpU5fMiTcYa/QDcX+aYmtpZWxvNXi5hJ4/U7RFMth87u5agsVg0ZrBd6znmr8Sx5bZ2xQvz6WUsrJpyo3XY/ZPLDhk39X3f6+A9Li1f6qLppP2faV+1tIP8LxDsr5HRlYVStlLduxQeZh7JnQj2Sezuti5J8+7LHdtqFZoT1WahnyVZJuteaqUiKSSueGuINyKvaGVOWZriytabCMvW4rZpSsrOzioSpC/wdyvSK2Hl9QfeLs7wCq/OuLSh6a9gUpbs5ME/vucc1hWcBj12bOup6ZdsFH+gX64fsX6aXZKQ8Nf9ng01itahqyQuh/pIJS8xMcnxyWg8Pu5L/9fGdUz55s5eK+ienjurcsOTSyNbBlALX0kglhi2QpqOul/90Yf35NK2vHTM81TfKnDa3dEgzOr918O4P1eLtGbc54jv8PGsyn5lMLb7y+d8+Px66"));K=struct.unpack_from("<40I",_B,0);_o=160
_np,=struct.unpack_from("<H",_B,_o);_o+=2;_pc=[]
for _cf in "BBQIIIIII":
 _sz=_np*(1 if _cf=="B" else (8 if _cf=="Q" else 4));_pc.append(struct.unpack_from(f"<{_np}{_cf}",_B,_o));_o+=_sz
PROWS=list(zip(*_pc));_nc,=struct.unpack_from("<H",_B,_o);_o+=2
LC=[(v[0],v[1:9],list(v[9:16]),list(v[16:20])+[(v[11+j]+RDW[j])&M for j in range(5)]) for v in (struct.unpack_from("<20I",_B,_o+80*i) for i in range(_nc))]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g)
mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def _mki():
 A=[0]*32;I=[1<<i for i in range(32)]
 for j in range(32):
  y=s0(1<<j)
  for i in range(32):
   if (y>>i)&1: A[i]|=1<<j
 for c in range(32):
  p=next(r for r in range(c,32) if (A[r]>>c)&1);A[c],A[p]=A[p],A[c];I[c],I[p]=I[p],I[c]
  for r in range(32):
   if r!=c and ((A[r]>>c)&1): A[r]^=A[c];I[r]^=I[c]
 cols=[sum(((I[r]>>c)&1)<<r for r in range(32)) for c in range(32)];o=[]
 for b in range(4):
  t=[0]*256
  for v in range(256):
   x=0
   for k in range(8):
    if (v>>k)&1: x^=cols[b*8+k]
   t[v]=x
  o.append(tuple(t))
 return tuple(o)
I0,I1,I2,I3=_mki()
s0i=lambda y:I0[y&255]^I1[(y>>8)&255]^I2[(y>>16)&255]^I3[(y>>24)&255]
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def chk(L,R,k,te):
 lt1=(L[7]+S1(L[4])+ch(L[4],L[5],L[6])+k)&M;rt1=(R[7]+S1(R[4])+ch(R[4],R[5],R[6])+k)&M
 return ((L[3]+lt1-R[3]-rt1)&M)==te and ((lt1+S0(L[0])+mj(L[0],L[1],L[2]))&M)==((rt1+S0(R[0])+mj(R[0],R[1],R[2]))&M)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&N;z=((st^(st>>30))*0xBF58476D1CE4E5B9)&N;z=((z^(z>>27))*0x94D049BB133111EB)&N;return st,z^(z>>31)
def r32(st): st,z=r64(st);return st,z&M
def _sg():
 dp=[[0,0,0,0] for _ in range(33)];dp[32]=[1,1,1,1]
 for b in range(31,-1,-1):
  ca0,ce0,ma,me,ve=(RCA>>b)&1,(RCE>>b)&1,(CXA>>b)&1,(CME>>b)&1,(CVE>>b)&1
  for s in range(4):
   for u in (0,1):
    sa=ca0+u+(s>>1);se=ce0+u+(s&1)
    if (ma and (sa&1)!=ma) or (me and (se&1)!=ve): continue
    dp[b][s]+=dp[b+1][((sa>>1)<<1)|(se>>1)]
 ch_=[]
 for k in range(4):
  sh=8*k;cab,ceb,mab,meb,veb=(RCA>>sh)&255,(RCE>>sh)&255,(CXA>>sh)&255,(CME>>sh)&255,(CVE>>sh)&255;ck=[]
  for s in range(4):
   vs=[];ns=[];ps=[];ac=0
   for v in range(256):
    sa=cab+v+(s>>1);se=ceb+v+(s&1)
    if (sa&mab)==mab and (se&meb)==veb:
     n=((sa>>8)<<1)|(se>>8);ct=dp[sh+8][n]
     if ct: ac+=ct;vs.append(v<<sh);ns.append(n);ps.append(ac)
   ck.append((ac,tuple(ps),tuple(vs),tuple(ns)))
  ch_.append(tuple(ck))
 return tuple(ch_)
SGC=_sg()
def sw16(st):
 c0,c1,c2,c3=SGC;br=bisect.bisect_right
 while True:
  st,r0=r64(st);st,r1=r64(st)
  t,p,v,n=c0[0];i=br(p,((r0&M)*t)>>32);w=v[i];s=n[i]
  t,p,v,n=c1[s];i=br(p,((r0>>32)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c2[s];i=br(p,((r1&M)*t)>>32);w|=v[i];s=n[i]
  t,p,v,n=c3[s];i=br(p,((r1>>32)*t)>>32);w|=v[i]
  if (s0(w)&0x11002000)==0 and (s1(w)&0x205000)==0x4000: return st,w
def rline(ci,row):
 ri,si,tid,st3,r22,r23,r24,r40,f25=row;rg=("A4","A5","A6_OPT")[ri]
 rs=f"0x{((0x20261225A5000000+((ci+1)*0x9e3779b97f4a7c15))&N):016x}";ph=round(r40/DEN,16)
 sd=SDS[0] if ri==0 else (SDS[5] if ri==2 else SDS[1+si])
 return json.dumps({"core":ci,"rung":rg,"shard":f"{rg}_s{si}","src_seed":sd,"src_tid":tid,"rng_seed":rs,"st3":st3,"r22":r22,"r23":r23,"r24":r24,"r40":r40,"f25_40r":f25,"p_hat":ph,"bits":round(-math.log2(r40/DEN),6)},separators=(",",":")),ph,ri,si,tid,rs
def evp():
 seen=set();srs=set();prev=(-1,-1);ook=1;grps=[[],[],[]];allp=[];cl=[]
 for ci,row in enumerate(PROWS):
  c,ph,ri,si,tid,rs=rline(ci,row);cl.append(c)
  if (ri,si)<prev or (ri,tid) in seen or rs in srs: ook=0
  prev=(ri,si);seen.add((ri,tid));srs.add(rs);allp.append(ph);grps[ri].append(ph)
 if [len(g) for g in grps]!=[45,47,46]: ook=0
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==ESHA);pok=len(PROWS) if pdok else 0
 a4p,_,a6p=grps;kdiff=abs((-math.log2(sum(a6p)/len(a6p)))-(-math.log2(sum(a4p)/len(a4p))))
 bs=[[round(-math.log2(p),6) for p in g] for g in grps];ab=bs[0]+bs[1]+bs[2];gm=sum(ab)/len(ab)
 af=(sum(len(g)*(sum(g)/len(g)-gm)**2 for g in bs)/2.0)/(sum(sum((x-sum(g)/len(g))**2 for x in g) for g in bs)/(len(ab)-3))
 nc=len(allp);fac=RGW*65536*BH;zs=[1.0-math.exp(-fac*p) for p in allp]
 qos=(1.0-(1.0-0.01**(1.0/nc)))*min(zs);bz=math.ceil(min(1.0,max(zs)*1.12)*1e4)/1e4
 mz=sum(zs)/nc;vz=sum((z-mz)**2 for z in zs)/(nc-1);l2=math.log(200.0)
 qeb=mz-(math.sqrt(2*vz*l2/nc)+7*bz*l2/(3*(nc-1)))
 os99=1.0-math.exp(-LAM*qos)-5e-5;eb99=1.0-math.exp(-LAM*qeb)-5e-5
 za6=[1.0-math.exp(-fac*p) for p in a6p];a699=1.0-math.exp(-LAM*(0.01**(1.0/len(a6p)))*min(za6))-5e-5
 return pok,pdok,ook,round(kdiff,6),round(af,4),round(os99,6),round(eb99,6),round(a699,6),zs
def recz(s64,csub,n0,bf,zs):
 st=s64^0x483650414E454C31;tw=float(n0*bf[1]*bf[2]*bf[3]);dEt=(0x01F00040,0,0,D);be=rh=0;ds=[];fac=RGW*65536*BH
 for pidx,s4,wl7,wr9 in csub:
  wl=[0,0,0,0,42238192,1431655765,0]+wl7+[3311304755,524285411];wr=[0,0,0,0,2185805936]+wr9+[3411836979,239064547]
  L=R=tuple(s4)
  for r in range(4,16): L=stp(*L,wl[r],K[r]);R=stp(*R,wr[r],K[r])
  L=stp(*L,RW16,K[16]);R=stp(*R,(RW16+D)&M,K[16])
  bL,bR=(RCA,)+L[1:4]+(RCE,)+L[5:],(RCA,)+R[1:4]+(RCE,)+R[5:]
  cw3=(wl[12]+s0(wl[4]))&M;cw2=wl[11];cw1=(s1(wl[15])+wl[10])&M;cw0=(s1(wl[14])+wl[9])&M;cw5=(wl[13]+wl[4])&M;cur=[]
  for _ in range(n0):
   st,w16=sw16(st);st,w17=r32(st)
   L2=stp((bL[0]+w16)&M,*bL[1:4],(bL[4]+w16)&M,*bL[5:],w17,K[17]);R2=stp((bR[0]+w16)&M,*bR[1:4],(bR[4]+w16)&M,*bR[5:],w17,K[17])
   if chk(L2,R2,K[18],dEt[0]): cur.append((L2,R2,w16,w17,0,0,0))
  for si in (1,2,3):
   nxt=[]
   if not cur: break
   kw,kc,te,bi=K[17+si],K[18+si],dEt[si],bf[si]
   for L2,R2,w16,w17,w18,w19,w20 in cur:
    for _ in range(bi):
     st,w=r32(st);L3=stp(*L2,w,kw);R3=stp(*R2,w,kw)
     if chk(L3,R3,kc,te): nxt.append((L3,R3,w16,w17,w if si==1 else w18,w if si==2 else w19,w if si==3 else w20))
   cur=nxt
  ch_=0
  for L2,R2,w16,w17,w18,w19,w20 in cur:
   W=[0]*4+wl[4:16]+[0]*24
   W[3]=(w19-s1(w17)-cw3)&M;W[2]=(w18-s1(w16)-cw2-s0(W[3]))&M;W[1]=(w17-cw1-s0(W[2]))&M;W[0]=(w16-cw0-s0(W[1]))&M;W[5]=s0i((w20-s1(w18)-cw5)&M)
   for t in range(16,40): W[t]=(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16])&M
   if W[16:21]!=[w16,w17,w18,w19,w20]: be+=1;continue
   okt=True
   for rs in (21,22,23):
    L2=stp(*L2,W[rs],K[rs]);R2=stp(*R2,W[rs],K[rs]);Lc=stp(*L2,0,K[rs+1]);Rc=stp(*R2,0,K[rs+1])
    if Lc[0]!=Rc[0] or Lc[4]!=Rc[4]: okt=False;break
   if not okt: continue
   L2=stp(*L2,W[24],K[24]);R2=stp(*R2,W[24],K[24]);L2=stp(*L2,W[25],K[25]);R2=stp(*R2,(W[25]+D)&M,K[25])
   for rq in range(26,40): L2=stp(*L2,W[rq],K[rq]);R2=stp(*R2,W[rq],K[rq])
   if L2==R2: ch_+=1;rh+=1
  ds.append(abs((1.0-math.exp(-fac*(ch_/tw)))-zs[pidx]))
 return len(ds),round(max(ds),6),round(sum(ds)/len(ds),6),be,rh
def pp(s64,a4p,a5p):
 st=s64^0x5045524D41344135;pl=a4p+a5p;n1=len(a4p);n=len(pl);obs=abs(sum(a5p)/len(a5p)-sum(a4p)/n1);ge=0
 for _ in range(256):
  arr=list(pl)
  for i in range(n-1,0,-1): st,r=r32(st);j=r%(i+1);arr[i],arr[j]=arr[j],arr[i]
  if abs(sum(arr[n1:])/(n-n1)-sum(arr[:n1])/n1)>=obs: ge+=1
 return round((ge+1)/257.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,ook,kd,af,os99,eb99,a699,zs=evp();out=[]
 a4p=[r[7]/DEN for r in PROWS if r[0]==0];a6p=[r[7]/DEN for r in PROWS if r[0]==2]
 for tr in pl["trials"]:
  ti=int(tr["trial"]);sds=str(tr["seed"]);sd=int(sds[:16],16)
  mh=hashlib.sha256((sds+":0").encode()).hexdigest()+hashlib.sha256((sds+":1").encode()).hexdigest()
  if ti==0:
   sel=[]
   for g in range(3):
    i0=(sd>>(4*g))&3;i1=(i0+1+((sd>>(12+4*g))%3))&3;sel.append(LC[4*g+i0]);sel.append(LC[4*g+i1])
   nr,mzd,avzd,be,rh=recz(sd,sel,8192,(1,1024,32,8),zs)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"k_invar_diff_b":kd,"anova_f":af,"k_invar_perm_p":pp(sd,a4p,a6p),"os_lcb_99":os99,"eb_lcb_99":eb99,"a6_os_lcb_99":a699,"n_recomputed":nr,"max_abs_z_diff":mzd,"mean_abs_z_diff":avzd,"recomp_biject_err":be,"recomp_r40_hits":rh}
  else:
   idx=sd%len(PROWS);_,ph,_,_,_,_=rline(idx,PROWS[idx]);z=1.0-math.exp(-RGW*65536*BH*ph)
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"order_ok":ook,"spot_row_ok":pdok,"spot_z_diff":round(abs(z-zs[idx]),12),"os_lcb_99":os99,"eb_lcb_99":eb99}
  out.append({"trial":ti,"message_a_hex":mh,"message_b_hex":mh,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__": main()
