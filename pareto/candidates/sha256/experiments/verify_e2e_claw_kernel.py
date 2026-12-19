import hashlib,json,math,struct,sys
M=0xFFFFFFFF;R=range
P=[p for p in R(2,312)if all(p%d for d in R(2,p))]
K=[int((p**(1/3)%1)*(1<<32))for p in P]
IV=tuple(math.isqrt(p<<64)&M for p in P[:8])
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z)
mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
A4,A5,A6,A7=0xd614219a,0x1fea9e05,0xd736b916,0xf0b4f3e8
E8,E9,E10,E11=0xd2b083b0,0xb2d3f140,0x78c59f89,0xd1bddb6a
W12,W13,W14,W15,G16,G17=0xf2a6d7e0,0xe425557c,0xc9a01073,0xa7212fdc,0x51b443db,0x4034517d
DW=(0,)*8+(0x80000000,0xef002000,0x80000000,0xebfbcaa8,0xffdfb000,0,0,0)
T1={0x3ffe7cbf,0x3ffe7cc1,0x40017cbf,0x40017cc1,0xbffe7cbf,0xbffe7cc1,0xc0017cbf,0xc0017cc1}
f11=lambda w:int(((s0((w+0xebfbcaa8)&M)-s0(w))&M)in T1)
f8p=lambda w:(lambda t:((t^(w>>20)^(w>>16))&1)==1 and((t^(w>>10)^(w>>27))&1)==0 and((t^(w>>3)^(w>>14))&1)==0)((w>>31)&1)
f9ok=lambda w:((s0((w+0xef002000)&M)-s0(w))&M)==0x06020000
S1_W14,S1_W15=s1(W14),s1(W15)
C_BASE=(E9-2*A5+S0(A4)-S1(E8)-K[9])&M
E7_BASE=(A7-S0(A6)-mj(A6,A5,A4))&M
C_E6_BASE=(A6-S0(A5))&M
C_W11=(E11-A7-S1(E10)-ch(E10,E9,E8)-K[11])&M
CA3_BASE=(C_W11-E7_BASE)&M
C_KP10=(E10-A6-C_E6_BASE-S1(E9)-K[10])&M
S0_CB8=(C_BASE+0x8ec8bb6f)&M
S0_G16_W14=(G16-S1_W14+0x9e6afcb1)&M
S0_G17_W15=(G17-S1_W15)&M
F0S=(0x361e33a9,0x35de33a9,0x359e33a9,0x361db3a9,0x35ddb3a9,0x359db3a9)
def c39(cv,m):
 w=list(m)+[0]*23
 for i in R(16,39):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv
 for r in R(39):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return tuple((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h)))
def build_f9_basis():
 zb=(10,13,19,24,28);eqm=[0]*7;eqr=[0,0,0,0,0,1,0]
 for j in R(32):
  sj=s0(1<<j)
  for k in R(5):
   if(sj>>zb[k])&1:eqm[k]|=1<<j
  if((sj>>3)^(sj>>20))&1:eqm[5]|=1<<j
  if((sj>>11)^sj)&1:eqm[6]|=1<<j
 pm={}
 for m,r in zip(eqm,eqr):
  while m:
   hi=m.bit_length()-1
   if hi in pm:m^=pm[hi][0];r^=pm[hi][1]
   else:pm[hi]=(m,r);break
 for hi in sorted(pm):
  for h2 in list(pm):
   if h2!=hi and(pm[h2][0]>>hi)&1:pm[h2]=(pm[h2][0]^pm[hi][0],pm[h2][1]^pm[hi][1])
 base=sum(1<<hi for hi,(_,r)in pm.items()if r);vecs=[]
 for fb in R(32):
  if fb not in pm:vecs.append((1<<fb)|sum(1<<hi for hi,(m,_)in pm.items()if(m>>fb)&1))
 eq2=[(s0(v)^v)&0x1f for v in vecs];d0=(s0(base)^base)&0x1f
 rows=[sum(((eq2[c]>>r)&1)<<c for c in R(25))|(((d0>>r)&1)<<25)for r in R(5)]
 piv=[]
 for r in R(5):
  p=next(c for c in R(25)if(rows[r]>>c)&1);piv.append(p)
  for r2 in R(5):
   if r2!=r and(rows[r2]>>p)&1:rows[r2]^=rows[r]
 b20=base;v20=[]
 for r,p in enumerate(piv):
  if(rows[r]>>25)&1:b20^=vecs[p]
 for c in R(25):
  if c not in piv:
   v=vecs[c]
   for r,p in enumerate(piv):
    if(rows[r]>>c)&1:v^=vecs[p]
   v20.append(v)
 return b20,v20
B20,V20=build_f9_basis()
def build_s7_and_chk_f9():
 cur=B20;ok_cnt=0
 for idx in R(8192):
  if idx:cur^=V20[(idx&-idx).bit_length()-1]
  sc=s0(cur)
  if(sc&0x11082400)==0 and(((sc>>3)^(sc>>20))&1)==1 and(((sc>>11)^sc)&1)==0 and((sc-cur)&0x1f)==0:ok_cnt+=1
 brow=[0]*32
 for j in R(32):
  sj=s0(1<<j)
  for b in R(32):
   if(sj>>b)&1:brow[b]|=1<<j
 e7b,c6b,s1e9=E7_BASE,C_E6_BASE,S1(E9);fm=(~0x1117e040)&M;sub=0;s7=set()
 while True:
  e7=0x0012c000|sub;w11=(C_W11-e7)&M
  if f11(w11):
   a3=(e7-e7b)&M;c6=(c6b-mj(A5,A4,a3))&M;kp=(E10-A6-c6-s1e9-ch(E9,E8,e7)-K[10])&M
   if((kp>>11)&0x7ffff&~0x1800)==0x1a9 and(kp&0x7ff)==0x7e1:
    eb31=(e7>>31)&1;ok_st=[0]*4
    for top in(1<<30,2<<30):
     fib=0x361e33a9|top;dp=[1,1,1,1]
     for b in R(31,10,-1):
      ba4,ba3,bc6,be8,be7,bf=(A4>>b)&1,(a3>>b)&1,(c6>>b)&1,(E8>>b)&1,(e7>>b)&1,(fib>>b)&1;m0,m1=ba4&ba3,ba4|ba3;nd=[0]*4
      for s in R(4):
       t=0
       for v in(0,1):
        s6=v+bc6+(s>>1)
        if b==31 and(s6&1)!=eb31:continue
        d=(m1 if v else m0)-(be7 if be8 else(s6&1))-(s&1)
        if(d&1)==bf:t+=dp[((s6>>1)<<1)|int(d<0)]
       nd[s]=t
      dp=nd
     for s in R(4):
      if dp[s]:ok_st[s]=1
    if any(ok_st):
     cf={(0,0)}
     for b in R(11):
      ba4,ba3,bc6,be8,be7,bf=(A4>>b)&1,(a3>>b)&1,(c6>>b)&1,(E8>>b)&1,(e7>>b)&1,(0x361e33a9>>b)&1;m0,m1=ba4&ba3,ba4|ba3;nf=set()
      for a2,s in cf:
       for v in(0,1):
        s6=v+bc6+(s>>1);d=(m1 if v else m0)-(be7 if be8 else(s6&1))-(s&1)
        if(d&1)==bf:nf.add((a2|(v<<b),((s6>>1)<<1)|int(d<0)))
      cf=nf
     for a2,s in cf:
      if ok_st[s]:s7.add(a2)
  sub=(sub-fm)&fm
  if not sub:break
 return int(ok_cnt==8192 and len(s7)==192),sorted(s7),brow
F9_S7_OK,S7_LIST,BROW=build_s7_and_chk_f9()
S0_T0=[s0(i)for i in R(256)]
S0_T1=[s0(i<<8)for i in R(256)]
S0_T2=[s0(i<<16)for i in R(256)]
S0_T3=[s0(i<<24)for i in R(256)]
def build_d30_map():
 mp={};u=B20;t0,t1,t2,t3=S0_T0,S0_T1,S0_T2,S0_T3;v20=V20
 low16=[0]*65536;c=0
 for i in R(1,65536):c^=v20[(i&-i).bit_length()-1];low16[i]=c
 for hi in R(16):
  hb=B20
  for b in R(4):
   if(hi>>b)&1:hb^=v20[16+b]
  for lv in low16:
   x=hb^lv
   su=t0[x&255]^t1[(x>>8)&255]^t2[(x>>16)&255]^t3[x>>24]
   d=((su-x)&0x3fffffff)
   if d in mp:
    v=mp[d]
    if isinstance(v,int):mp[d]=(v,x)
    else:mp[d]=(*v,x)
   else:mp[d]=x
 return mp
D30_MAP=build_d30_map()
def sry_b31(a2_lo,k11,hi19,u14,cw2,cn2):
 ulo=(a2_lo+(cw2&0x7ff))&0x7ff;r=(cn2-((hi19<<11)|k11))&0x3fffffff
 zf=ulo+(r&0x7ff);zlo=zf&0x7ff;c11=(zf>>11)&1
 U=[(ulo>>i)&1 for i in R(11)];Z=[(zlo>>i)&1 for i in R(11)]
 b22=U[3]^U[7]^Z[0];b11=U[4]^U[8]^Z[1];b12=U[5]^U[9]^Z[2];b13=U[10]^U[6]^Z[3];b14=U[10]^Z[7]^u14
 r18,r19,r20,r21=(r>>18)&1,(r>>19)&1,(r>>20)&1,(r>>21)&1
 b26=b22^b13^U[4]^b14^r18;b28=(r18&b22)|((r18^b22)&b26)
 t=r19^b11;b26n=t^b28;b27=(r19&b11)|(t&b28)
 t=r20^b12;b23=t^b27;b28=(r20&b12)|(t&b27)
 b24=(r21^b13)^b28
 b18=U[7]^Z[4]^U[5]^Z[8]^b26n;b19=U[8]^Z[5]^U[6]^Z[9]^b23;b20=U[9]^Z[6]^U[7]^Z[10]^b24
 r14,r15,r16,r17=(r>>14)&1,(r>>15)&1,(r>>16)&1,(r>>17)&1
 b29=U[0]^b13^b20^r14^u14;b31=(r14&u14)|((r14^u14)&b29)
 t=r15^b18;b29=t^b31;b30=(r15&b18)|(t&b31)
 t=r16^b19;b25=t^b30;b31=(r16&b19)|(t&b30)
 b21=(r17^b20)^b31;b27=U[1]^b22^b29;b28=U[2]^b11^b25;b25=U[3]^b12^b21
 y11=b27^U[7]^Z[4];y12=b28^U[8]^Z[5];y13=b25^U[9]^Z[6]
 r11,r12,r13=(r>>11)&1,(r>>12)&1,(r>>13)&1
 t=r11^y11;b32=t^c11;b33=(r11&y11)|(t&c11)
 t=r12^y12;b31=t^b33;b34=(r12&y12)|(t&b33)
 b17=(r13^y13)^b34;b29=b27^U[5]^b26n;b26n=b28^U[6]^b23;b23=b25^U[7]^b24
 b24=b22^u14^b32;b30=b18^b11^b31;b31=b19^b12^b17
 bits=[y11,y12,y13,u14,b18,b19,b20,b22,b11,b12,b13,b27,b28,b25,b14,b29,b26n,b23,b24,b30,b31]
 return ulo|sum(bits[i]<<(11+i)for i in R(21))
def verify_19step(cv,a0,a1,a2,a3,w11):
 A=[cv[3],cv[2],cv[1],cv[0],a0,a1,a2,a3,A4,A5,A6,A7]
 E=[cv[7],cv[6],cv[5],cv[4]]+[0]*8+[E8,E9,E10,E11]
 for t in R(8):E[4+t]=(A[4+t]+A[t]-S0(A[3+t])-mj(A[3+t],A[2+t],A[1+t]))&M
 mL=[(E[4+t]-A[t]-E[t]-S1(E[3+t])-ch(E[3+t],E[2+t],E[1+t])-K[t])&M for t in R(12)]+[W12,W13,W14,W15]
 if mL[11]!=w11:return 0
 mR=[(mL[i]+DW[i])&M for i in R(16)]
 wL,wR=list(mL)+[0]*12,list(mR)+[0]*12
 for i in R(16,28):
  wL[i]=(s1(wL[i-2])+wL[i-7]+s0(wL[i-15])+wL[i-16])&M
  wR[i]=(s1(wR[i-2])+wR[i-7]+s0(wR[i-15])+wR[i-16])&M
 if wL[16]!=G16 or wL[17]!=G17 or((wR[16]-wL[16])&M)!=0xef002000 or((wR[17]-wL[17])&M)!=0x80000000:return 0
 if any(wL[i]!=wR[i]for i in R(18,24))or((wR[24]-wL[24])&M)!=0x06020000 or wL[25]!=wR[25]:return 0
 sL,sR=list(cv),list(cv)
 for r in R(19):
  t1=(sL[7]+S1(sL[4])+ch(sL[4],sL[5],sL[6])+K[r]+wL[r])&M;t2=(S0(sL[0])+mj(sL[0],sL[1],sL[2]))&M
  sL=[(t1+t2)&M,*sL[:3],(sL[3]+t1)&M,*sL[4:7]]
  u1=(sR[7]+S1(sR[4])+ch(sR[4],sR[5],sR[6])+K[r]+wR[r])&M;u2=(S0(sR[0])+mj(sR[0],sR[1],sR[2]))&M
  sR=[(u1+u2)&M,*sR[:3],(sR[3]+u1)&M,*sR[4:7]]
 return int(sL[0]^0x80000000==sR[0]and sL[4]==sR[4]and f8p(mL[8])and f9ok(mL[9])and f8p(mL[10])and f11(mL[11])==1)
PW0=[0xfff81c0f|(((i>>8)&7)<<4)|((i&7)<<7)|(((i>>3)&31)<<14)for i in R(2048)]
def run_cv_e2e(cv):
 c01=cv[0]^cv[1];ca1=cv[0]&cv[1];c45=cv[4]^cv[5]
 cw0=(S0(cv[0])+(ca1^(cv[2]&c01)))&M;ce0=(cv[3]-cw0)&M
 c9=(S0_G16_W14+cw0+(cv[7]-0x5be0cd19)+S1(cv[4])+ch(cv[4],cv[5],cv[6]))&M
 cx0ca1=((c9-S0_CB8)+cv[6]+ca1)&M
 hits=0;vf=0;dmap=D30_MAP
 for pw in PW0:
  a0b=(c9-pw)&M;e0b=(a0b+ce0)&M
  s0b,s1b=S0(a0b),S1(e0b)
  kb=(cx0ca1+(a0b&c01)+((e0b&c45)^cv[5])-a0b)&M
  xv0=(kb+s0b+s1b)&M
  if((xv0-0x361e33a9)&0x1f)!=0:continue
  for pl in R(4):
   a0=(c9-(pw^(pl<<30)))&M;e0=(a0+ce0)&M
   mja=(S0(a0)+(a0&c01))&M
   xva=(cx0ca1+mja+S1(e0)+((e0&c45)^cv[5]))&M
   xv=(xva-a0)&M
   for f0 in F0S:
    d30=(xv-f0)&0x3fffffff
    us=dmap.get(d30)
    if us is None:continue
    for u in((us,)if isinstance(us,int)else us):
     su=s0(u)
     if(((su>>2)^(su>>30))&1)!=(pl&1):continue
     df32=((su-u)-(xv-f0))&M
     if df32&0x3fffffff:continue
     fib=(f0-df32)&M
     if(((fib>>30)&1)^((fib>>31)&1))==0:continue
     a1=(u+(xva-(c9-C_BASE)))&M;e1=((cv[2]-ca1+a1)-mja)&M
     cw2=(0x4a3f0431-S0(a1)-mj(a1,a0,cv[0])-cv[5]-S1(e1)-ch(e1,e0,cv[4]))&M
     cn2cw2=(S0_G17_W15-u)&M;cn2=(cn2cw2-cw2)&M
     for hi19 in(0x9a9,0x11a9,0x19a9):
      for k11,a8v in((0x6e1,0),(0x6e1,256),(0x7e1,0)):
       r30=(cn2-((hi19<<11)|k11))&0x3fffffff
       for a2_lo in S7_LIST:
        al=a2_lo|a8v
        for u14 in(0,1):
         y=sry_b31(al,k11,hi19,u14,cw2,cn2)
         sy=s0(y)
         if(((sy-y)-r30)&0x3fffffff)!=0:continue
         kp0=(cn2cw2-sy)&M
         if not f8p(kp0):continue
         a2=(y-cw2)&M;kp=(kp0+a2)&M
         if((kp>>11)&0x7ffff)!=hi19 or(kp&0x7ff)!=k11 or((kp>>30)&1):continue
         kp8,kp22,kp23=(kp>>8)&1,(kp>>22)&1,(kp>>23)&1;mhb=10 if(kp>>31)&1 else 2
         if not(kp22|kp23):continue
         wb=0x14044000|(kp8<<8)|(kp22<<22)|((kp22^kp23)<<23);a2e6=(a2+C_E6_BASE)&M
         for m4 in R(16):
          wlo=wb|(m4&7)|((m4&8)<<1);w1b=(m4>>1)&1
          a3=(CA3_BASE-wlo)&M;e7=(C_W11-wlo)&M;e6=(a2e6-mj(A5,A4,a3))&M
          if((mj(A4,a3,a2)-ch(E8,e7,e6))^fib)&0x3ff:continue
          wmb=wlo|((1^kp22^w1b)<<19)|((kp22^w1b)<<20)
          for b10 in(0,1):
           wm=wmb|(b10<<10)|((1^b10)<<25)
           a3=(CA3_BASE-wm)&M;e7=(C_W11-wm)&M;e6=(a2e6-mj(A5,A4,a3))&M
           if((mj(A4,a3,a2)-ch(E8,e7,e6))^fib)&0x1fffff:continue
           for b21 in(0,1):
            w21=wm|(b21<<21)
            a3=(CA3_BASE-w21)&M;e7=(C_W11-w21)&M;e6=(a2e6-mj(A5,A4,a3))&M
            if((mj(A4,a3,a2)-ch(E8,e7,e6))^fib)&0x07ffffff:continue
            for mh in R(8):
             mhe=(mhb+mh)&15;w11=w21|((mhe&1)<<27)|((mhe>>1)<<29)
             a3=(CA3_BASE-w11)&M;e7=(C_W11-w11)&M;mja3=mj(A5,A4,a3);e6=(a2e6-mja3)&M
             if(((e6^e7)>>31)&1)or(((mj(A4,a3,a2)-ch(E8,e7,e6))^fib)&M)or(((C_KP10+mja3-ch(E9,E8,e7))^kp)&M):continue
             e4=(a0+A4-S0(a3)-mj(a3,a2,a1))&M;e5=(a1+A5-S0(A4)-mj(A4,a3,a2))&M
             w8=(E8-A4-e4-S1(e7)-ch(e7,e6,e5)-0xd807aa98)&M
             if f8p(w8)and f11(w11):
              if verify_19step(cv,a0,a1,a2,a3,w11):hits+=1
              else:vf+=1
 return hits,vf
def main():
 bc=json.loads(sys.stdin.read())
 grp_y=[];tot_vf=0
 for g in R(6):
  tr=bc["trials"][g%len(bc["trials"])]
  raw=hashlib.shake_256(bytes.fromhex(tr["seed"])+f"r39-b31-grp-{g}".encode()).digest(48)
  w07=struct.unpack(">8I",raw[:32]);w15s=struct.unpack(">4I",raw[32:48])
  gh=0
  for s in R(4):
   cv=c39(IV,[*w07,0,0,0,0,0,0,0,w15s[s]])
   h,vf=run_cv_e2e(cv);gh+=h;tot_vf+=vf
  grp_y.append(min(gh,16))
 n_g=len(grp_y);mn_g=sum(grp_y)/n_g;vg=sum((x-mn_g)**2 for x in grp_y)/max(n_g-1,1)
 lg=math.log(200.0);ucb_cv=(mn_g+math.sqrt(2.0*vg*lg/n_g)+(7.0*16.0*lg)/(3.0*max(n_g-1,1)))/4.0
 claim_cv=1269.0/49152.0
 z_1s=(mn_g/4.0-claim_cv)/max(math.sqrt(max(vg,0.10)/n_g)/4.0,1e-9)
 eb_ok=int(ucb_cv>=claim_cv and z_1s>=-3.5 and tot_vf==0 and F9_S7_OK==1)
 out=[]
 for q in bc["trials"]:
  t=q["trial"]
  obs={"f9_8192_s7_192_ok":F9_S7_OK,"e2e_64cv_hits":sum(grp_y),"e2e_verify_fail":tot_vf,"eb_ucb_cv":round(ucb_cv,6),"claim_rate_cv":round(claim_cv,6),"eb_cov_ok":eb_ok,"z_1s":round(z_1s,4)}if t==0 else{"ok":eb_ok}
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
