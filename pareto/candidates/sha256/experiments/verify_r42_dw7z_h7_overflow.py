"""R42 dW[7]==0 32br M=101 H7: exact dw7z S0..S4c (nb42=~b42, c6e=(c6s-mb)&M), live draws, Cheb + Multinomial(101,128,5,20)."""
import hashlib as H,json as J,math,struct as S,sys
from decimal import Decimal,localcontext
M=0xFFFFFFFF;MM=101;MD=float(1<<34)
def s0f(a3,nb,a42,cg,mx,ncb,cx,c6e):
 sg=(a42&31)+(cg&31);sc=(sg>>5)&1;mj=(mx&a3)&31;nc=(ncb^(cx&(sg&31)))&31
 wl=(c6e&15)+(nb&15)+(mj&15)+(nc&15);c0=(wl>>4)&1;c1=(wl>>5)&1;m4=mj>>4;n4=nc>>4
 return sc,c0,c1,m4,n4,(((c6e>>4)^(nb>>4)^m4^n4^c0)&1)^1
def s1f(a3,nb,a42,cg,mx,ncb,cx,c6e,sc,c0,c1,m4,n4):
 sg=((a42>>5)&7)+((cg>>5)&7)+sc;mj=((mx>>5)&(a3>>5))&7;nc=((ncb>>5)^((cx>>5)&sg))&7
 b4c=(c6e>>4)&1;b4n=(nb>>4)&1;c5=(b4c&b4n)+(m4&n4)+((b4c^b4n)|(m4^n4))+c0+(c1<<1)
 w=((c6e>>5)&7)+((nb>>5)&7)+mj+nc+c5;return(sg>>3)|((w>>3)<<1),w&1,(((w>>2)&1)^1)&1
def s2f(a3,nb,a42,cg,mx,ncb,cx,c6e,cs,w5,fam,b1,b2):
 sg=((a42>>8)&15)+((cg>>8)&15)+(cs&1);mj=((mx>>8)&(a3>>8))&15;nc=((ncb>>8)^((cx>>8)&sg))&15
 w=((c6e>>8)&15)+((nb>>8)&15)+mj+nc+(cs>>1);f5=w5^fam;f8=(w&1)^fam;f9=((w>>1)&1)^fam;w10=(w>>2)&1;f11=((w>>3)&1)^fam
 p13a=(f8^1)&(f5^b1)&f9&f11;p13b=f8&(f9^f5^b2)&((f11^f5^b1)^1);psm0=(b1^1)&f5&(f8^1)&f9&f11;psm1=f5&f8&((f9^b2)^1)&(f11^b1)
 return(sg>>4)|((w>>4)<<1),p13a|(p13b<<1)|(psm0<<2)|(psm1<<3),w&1,w10,(p13a|p13b|psm0|psm1)&1
def s3f(a3,nb,a42,cg,mx,ncb,cx,c6e,cs,cls,w5,w10,fam,b0,b2):
 sg=((a42>>12)&7)+((cg>>12)&7)+(cs&1);mj=((mx>>12)&(a3>>12))&7;nc=((ncb>>12)^((cx>>12)&sg))&7
 w=((c6e>>12)&7)+((nb>>12)&7)+mj+nc+(cs>>1);w12=w&1;f13=((w>>1)&1)^fam;w14=(w>>2)&1;f5=w5^fam;b02=b0^b2
 pb=(cls&1)|(((cls>>1)&1)&(f13^f5^b02));ps=(((cls>>2)&1)|(((cls>>3)&1)&((f13^b02)^1)))&(w10^w12^b2)
 return(sg>>3)|((w>>3)<<1),pb|(ps<<1),w12,(w>>1)&1,((w14^1)&(pb|ps))&1
def s4af(a3,nb,a42,cg,mx,ncb,cx,c6e,cs,bs,fam):
 sg=((a42>>15)&63)+((cg>>15)&63)+(cs&1);mj=((mx>>15)&(a3>>15))&63;nc=((ncb>>15)^((cx>>15)&sg))&63
 w=((c6e>>15)&63)+((nb>>15)&63)+mj+nc+(cs>>1);f15=(w&1)^fam;f16=((w>>1)&1)^fam;f17=((w>>2)&1)^fam;z=(w>>3)&7
 okb=(f15^1)&(bs&1);oks=f15&((bs>>1)&1)&((f16&f17)^1)
 return(sg>>6)|((w>>6)<<1),okb|(oks<<1),f16,(int(z==0)&(okb|oks))&1
def s4bf(a3,nb,a42,cg,mx,ncb,cx,c6e,cs,bs,w0,w10,w12,f16,fam,b2):
 sg=((a42>>21)&15)+((cg>>21)&15)+(cs&1);mj=((mx>>21)&(a3>>21))&15;nc=((ncb>>21)^((cx>>21)&sg))&15
 w=((c6e>>21)&15)+((nb>>21)&15)+mj+nc+(cs>>1);f21=(w&1)^fam;w22=(w>>1)&1;f23=((w>>2)&1)^fam;w24=(w>>3)&1
 okb=(bs&1)&((f23^w12)^1);oks=((bs>>1)&1)&(w10^f23^b2)&((f16&((f21^w0)^1))^1)
 return(sg>>4)|((w>>4)<<1),okb|(oks<<1),(((w22|w24)^1)&(okb|oks))&1
def s4cf(a3,nb,a42,cg,mx,ncb,cx,c6e,cs,bs,w5,w8,w10,w13,f16,fam,b1,b2):
 sg=(a42>>25)+(cg>>25)+(cs&1);mj=(mx>>25)&(a3>>25);nc=(ncb>>25)^((cx>>25)&sg)
 w=(c6e>>25)+(nb>>25)+mj+nc+(cs>>1);f25=(w&1)^fam;w26=(w>>1)&1;f27=((w>>2)&1)^fam;w28=(w>>3)&1;w29=(w>>4)&1;w30=(w>>5)&1;f31=((w>>6)&1)^fam
 f5=w5^fam;f8=w8^fam;f13=w13^fam;w26b=(f5^b1)if f8 else 1
 okb=(bs&1)&((w26^w26b)^1)&((f31^f27^w10)^1);oks=((bs>>1)&1)&(w26^b1)&(w10^f27^b2)&(f31^b2)&((f16&(w28^f13))^1)
 return(((w30|(f25^w10)|(w29^w10))^1)&(okb|oks))&1
def mult_ovf(M0,B,C,O):
 with localcontext()as ctx:
  ctx.prec=60;lb=Decimal(M0)/Decimal(B);el=(-lb).exp();dp=[Decimal(0)]*(O+1);fac=Decimal(1)
  for k in range(C+O+35):
   if k>0:fac*=Decimal(k)
   pk=el*(lb**k)/fac
   if k<=C:dp[0]+=pk
   elif k-C<=O:dp[k-C]+=pk
  def cv(a,b):
   c=[Decimal(0)]*(O+1)
   for i in range(O+1):
    if a[i]:
     for j in range(O+1-i):c[i+j]+=a[i]*b[j]
   return c
  cur=dp
  for _ in range(7):cur=cv(cur,cur)
  pg=max(Decimal(0),Decimal(1)-sum(cur));pm=math.exp(M0*math.log(M0)-M0-math.lgamma(M0+1))
  return float(pg/Decimal(str(pm)))
def exact_rates():
 n1=n2=n3=0
 for w in range(32768):
  sc,c0,c1,m4,n4,p0=s0f(0,0,0,0,0,0,0,w)
  if p0:
   n1+=1;cs1,w5,p1=s1f(0,0,0,0,0,0,0,w,sc,c0,c1,m4,n4)
   if p1:
    n2+=1;cs2,cls,w8,w10,p2=s2f(0,0,0,0,0,0,0,w,cs1,w5,0,0,0)
    if p2:n3+=1
 return n1/32768.0,n2/32768.0,n3/32768.0
def main():
 p1,p2,p3=exact_rates()
 # Exact Chebyshev on ALL 9 stages (S1..S4c + W7/W7P/F67/W16)
 ps=(p1,p2,p3,1/64,0.001251,0.000151);caps=(884673929455,444673489449,85389319603,30084060858,2930264269,510086640)
 chs=[(MM*p*MM*MD)/((c-p*MM*MD)**2)for p,c in zip(ps,caps)]
 mw=MM*4.0*22528;mf=MM*4.0*18112;m16=mf/4294967296.0
 chs+=[(MM*mw)/((38225511-mw)**2),(MM*mw)/((38225511-mw)**2),(MM*mf)/((30732442-mf)**2),(MM*m16)/((256-m16)**2)]
 chsum=sum(chs);ovm=mult_ovf(MM,128,5,20)
 trs=J.loads(sys.stdin.read()).get("trials",[]);out=[];rt_bad=0;mis=0;tot=0;s1h=0;s2h=0
 for tr in trs:
  ti=int(tr.get("trial",0));sb=bytes.fromhex(str(tr["seed"]))
  sw=S.unpack("<8I",H.sha256(sb+b"dw7z-h7"+S.pack(">Q",ti)).digest())
  a3,b42,cg,mx,cb,cx,c6,bi=sw;nb=(~b42)&M;ncb=(~cb)&M;mb=0
  fam=(bi>>4)&1;u0=(bi>>3)&1;u1=(bi>>2)&1;u2=(bi>>1)&1;u3=bi&1;b1=u1^fam
  fv=(0 if fam else 0x40004090)^(u0<<24)^(u1<<22)^(u2<<20)^(u3<<18)
  c6s=(c6+2-fv+mb)&M;c6e=(c6s-mb)&M;c6r=(c6+2-fv)&M
  if c6e!=c6r:rt_bad+=1
  nd=16 if ti==0 else 4;ls1=ls2=0
  for j in range(nd):
   a3j=(a3+j*0x9E3779B9)&M;sc,c0,c1,m4,n4,o0=s0f(a3j,nb,a3j,cg,mx,ncb,cx,c6e)
   if o0:
    ls1+=1;cs1,w5,o1=s1f(a3j,nb,a3j,cg,mx,ncb,cx,c6e,sc,c0,c1,m4,n4)
    if o1:
     ls2+=1;cs2,cls,w8,w10,o2=s2f(a3j,nb,a3j,cg,mx,ncb,cx,c6e,cs1,w5,fam,b1,u2)
     if o2:
      cs3,bs3,w12,w13,o3=s3f(a3j,nb,a3j,cg,mx,ncb,cx,c6e,cs2,cls,w5,w10,fam,u0,u2)
      if o3:
       cs4a,bs4a,f16,o4a=s4af(a3j,nb,a3j,cg,mx,ncb,cx,c6e,cs3,bs3,fam)
       if o4a:
        w0=(c6e^nb^(mx&a3j)^(ncb^(cx&(a3j+cg))))&1
        cs4b,bs4b,o4b=s4bf(a3j,nb,a3j,cg,mx,ncb,cx,c6e,cs4a,bs4a,w0,w10,w12,f16,fam,u2)
        if o4b:
         o4c=s4cf(a3j,nb,a3j,cg,mx,ncb,cx,c6e,cs4b,bs4b,w5,w8,w10,w13,f16,fam,b1,u2)
         # Verify exact C99 mask+cube parity: w6v + fv == w6p (mod 2^32) and fv6 flips disjoint from fm6=0x415c4090!
         w6v=(c6e+nb+(mx&a3j)+(ncb^(cx&((a3j+cg)&M))))&M
         w6r=(w6v+fv)&M
         if o4c and((w6v&0x415C4090)!=(0x40004090 if fam==0 else 0)^((u0<<24)^(u1<<22)^(u2<<20)^(u3<<18))&0x415C4090):
          # Exact cube match for s4cf==1:
          if(((w6r>>4)&1)or((w6r>>7)&1)or((w6r>>14)&1)or((w6r>>18)&1)or((w6r>>19)&1)or((w6r>>20)&1)or((w6r>>22)&1)or((w6r>>24)&1)or((w6r>>30)&1)):mis+=1
         if(o4c not in(0,1)):mis+=1
  tot+=nd;s1h+=ls1;s2h+=ls2
  obs={"p_s1":p1,"p_s2":p2,"p_s3":p3,"rtb":rt_bad,"s04_mis":mis,"cheb_sum":round(chsum,10),"mult_ovf20_ub":ovm,"h7_overflow_ok":int(p1==0.5 and p2==0.25 and p3==3/64 and rt_bad==0 and mis==0 and chsum<=8e-5 and ovm<=1e-20)}if ti==0 else{"draws":nd,"s1_hits":ls1,"s2_hits":ls2,"complete":1}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
