#!/usr/bin/env python3
import base64,hashlib,json,lzma,sys
R=range
M,DW11,CW11,E7B,CE6=0xFFFFFFFF,0xEBFBC9A8,0xE0C4255C,0x1485AA8D,0xD95B41A8
CA4,CA5,CA6,CE8,CE9,CE10,R2M,R2V=0x5388F6C6,0x569D0BEA,0x9835A0F0,0x8A4D80CB,0x479A59F1,0xB8105C51,0x7F106040,0x4A106040
ST10=(0x202A8F,0x202A8F,0x202A8F,0x202A91,0x202A91,0x202A8D,0x202A6F,0x202A6F,0x202A6F,0x202A6D)
CHK10=(4608,4608,4608,4608,4608,4608,2304,2304,2304,2304)
K10=(0x202A8F,0x002A8F,0x202A8D,0x002A8D,0x202A6F,0x002A6F,0x202A6D,0x002A6D,0x202A91,0x002A91)
K12=K10+(0x202A71,0x002A71)
def rr(x,n):return((x>>n)|(x<<(32-n)))&M
def s0(x):return rr(x,7)^rr(x,18)^(x>>3)
def S1(x):return rr(x,6)^rr(x,11)^rr(x,25)
def ch(x,y,z):return(x&y)^((~x&M)&z)
def mj(x,y,z):return(x&y)^(x&z)^(y&z)
def f8(w):return int(((((w>>20)^(w>>31)^(w>>16))&1)|(((w>>31)^(w>>10)^(w>>27))&1)|(((w>>3)^(w>>14)^(w>>31))&1))==0)
def tier(w):
 d=(s0((w+DW11)&M)-s0(w))&0x7FFFFFFF
 return 1 if d==0x40017CC1 else 2 if d==0x3FFE8341 else 3 if d in(0x400184C1,0x400284C1)else 4 if d==0x40027CC1 else 5 if d in(0x3FFD8341,0x3FFE7B41,0x3FFD7B41)else 0
def f10p(y,ck):
 y7,y18,y3,bor,w,br=rr(y,7),rr(y,18),y>>3,0,{},1
 for i in R(32):
  s=((y7^y18)&1)^((y3&1)if i<29 else 0);c=ck&1
  if i==0:sb=s;bor=(c^1)&sb;wi=0
  else:
   sb=s^bor;wi=c^sb
   if i<31:bor^=(bor^(c^1))&sb
  w[i]=wi
  if i==21:br=wi^1
  elif 22<=i<=26:br&=wi^1
  y7>>=1;y18>>=1;y3>>=1;ck>>=1
 t13,t28=w[20]^w[16],w[3]^w[14]
 o0=int(((t13^w[31])|(w[31]^w[10]^w[27])|(t28^w[31]))==0)
 if not br:return o0,o0
 wb,w3=w[27]^1,w[31]^((w[27]^1)&(w[28]^1)&(w[29]^1)&(w[30]^1))
 return o0,int(((t13^w3)|(w3^w[10]^wb)|(t28^w3))==0)
def ctz_b(x,n):
 xb=[(x>>i)&1 for i in R(n)];g=[0]
 A=lambda a,b:(g.__setitem__(0,g[0]+1),a&b)[1];O=lambda a,b:(g.__setitem__(0,g[0]+1),a|b)[1]
 p=[xb[0]]
 for i in R(1,n-1):p.append(O(p[i-1],xb[i]))
 rem=0
 for i in R(1,n):rem|=A(xb[i],p[i-1])<<i
 if n==8:
  c2=p[3]^1;c1=A(p[1]^1,O(p[3],p[5]^1))
  c0=A(p[0]^1,O(xb[1],A(p[2]^1,O(xb[3],A(p[4]^1,O(xb[5],p[6]^1))))))
  return c0|(c1<<1)|(c2<<2),rem,g[0]
 c4=p[15]^1;c3=A(p[7]^1,O(p[15],p[23]^1))
 c2=A(p[3]^1,O(p[7],A(p[11]^1,O(p[15],A(p[19]^1,O(p[23],p[27]^1))))))
 e=p[29]^1
 for k in R(27,3,-4):e=A(p[k-2]^1,O(p[k],e))
 c1=A(p[1]^1,O(p[3],e));e=p[30]^1
 for k in R(29,0,-2):e=A(p[k-1]^1,O(p[k],e))
 return e|(c1<<1)|(c2<<2)|(c3<<3)|(c4<<4),rem,g[0]
def rip_lo8_hi(s,w):
 nw=min(w,8)
 for k in R(nw):
  bi=(s>>k)&1;s^=1<<k
  if not bi:return s,0,3*(k+1),0
 if w<=8:return s,1,3*nw,0
 for k in R(8,w):
  bi=(s>>k)&1;s^=1<<k
  if not bi:return s,0,3*8+5*(k-7),1
 return s,1,3*8+5*(w-8),1
def v_rip():
 te=0
 for w in (6,7):
  lim=1<<w
  for cap in R(1,lim):
   s0i=lim-(cap+1);s=s0i;g=0
   for k in R(1,cap+2):s,co,dg,hi=rip_lo8_hi(s,w);g+=dg;assert co==(1 if k==cap+1 else 0)and hi==0;te+=1
   assert s==0 and g<=6*(cap+1)+3*s0i.bit_count()
 w20=(6,7,13,14,15,16,17,19,22,23,25,26,27,28,29,30,31,32,33,34)
 for ww in w20:
  mw=1<<ww
  for c in(1,17,26)+((513,) if ww>=13 else ()):
   s0i=mw-(c+1);s=s0i;tg=nhi=0
   for k in R(1,c+2):s,co,dg,hi=rip_lo8_hi(s,ww);tg+=dg;nhi+=hi;assert co==(1 if k==c+1 else 0)
   exp_hi=0 if ww<=8 else ((s0i&255)+c+1)//256
   assert s==0 and nhi==exp_hi and tg<=6*(c+1)+3*(s0i&255).bit_count()+10*exp_hi+5*(s0i>>8).bit_count()
 W,CAP=34,8870262372;MK=1<<W;s0i=MK-(CAP+1);assert s0i+CAP+1==MK
 s=s0i;gl=hl=0
 for k in R(1,1025):s,co,dg,hi=rip_lo8_hi(s,W);gl+=dg;hl+=hi;assert co==0 and s==s0i+k
 assert hl==((s0i&255)+1024)//256 and gl<=6*1024+3*(s0i&255).bit_count()+10*hl+5*(s0i>>8).bit_count()
 s=MK-1025;gh=hh=0
 for k in R(1,1026):s,co,dg,hi=rip_lo8_hi(s,W);gh+=dg;hh+=hi;assert co==(1 if k==1025 else 0)
 assert s==0 and hh==(((MK-1025)&255)+1025)//256 and gh<=6*1025+3*((MK-1025)&255).bit_count()+10*hh+5*((MK-1025)>>8).bit_count()
 assert len(w20)==20;return te
P2_SHA,PA_SHA="022d1ab9d8b41803fd877264d96a3916de5b68149cc6b29fe7bf0c97141de581","b3a4eb3ef5b312bb00846e60e445a7547ab62932441d347663247c6e6ebf9940"
PP_B85="06ChB&EZrJ{y-JAO!8ro#{_sdH$mptjn0R}9=Jt&D9h_ZV;jTy86YRKSKzV6gf?BBm1oTwlc)^bF`tM2%wW&(8+s;OP#IY#OOH(x%OtmKk7(v@Y@L}8T-l=i;Y4W5ieBh}2IpA=_LQd7>!AVRttRuD4zxr#1ZzUV&%G%4W4jAKr20|}Gh%-Ei!nTGU9PA{px1~*HiJUVk=1a*{6pFL={V}03~Do_)m4o3gY<%vIE`5$55|Ie2woMTRn-m~H<cT{MD+za5Rn&wVj3e4Rh|;X<IprQV)Y1$09kw&Bsybz50Gd_%EU<=xn{n<#{${P13=p+WV2I<wnqW{|Gs2S0A8tBRP}9BL6AFhiYH6xHrw9XZ8L}xfO39H3~Ix(jD-IQSguQuzThIt+)F9cW@kX(9+d8i84Z4Y#xlF@lsBd{yIXJ|%HFKD&LlP0m)i<W)w~#nG`j6Iw7IS?L9|NHitA?`{k?)C=hgH8kitx|A%Yy-W3c!;y4$I$5bZv_uC0$2W!~35QB3v}1<3-U1J+Cjrz=J?iHL@ra`B}<yn%%HW42tAe9e@QRN)RZO+mx*9Iy57mONAZ%(_Fe0J^}@EM#450v-1&POdIsqQvCew5uanZge$IOv^DyNsHas&TE0YT*LG{vW9KC4{Givu#XX9w(cc3P(6qc8Mk5v=wJT^^j}OBGFIBEZ=|^E<6dmiRHSghvWyUZf$bIF$A2-|nUCT)xBBP3vy3wiD1<H989adoC8K?r4&hWtRwEp~X@5@%9yJmA$$&W(0sy>;Xmh&<MXBm_^DXh?GFf)``UWMT_~S$=3R@W(J-05+Y>sCv_SyYD9a$AkDTCf<O1#9Syp29CLyw($dPdoT{;hEbY%zQohPe*KlrbC<dfA{Ej{PEJaZxVZLslh5f3PiLD15P*Z$OrZ_7N3Evp-8LB%f7!HVjVf@C?dD#W&fP!KP>Ui9zcr<Sw>}J-cr^qOq!fVpNAx9^LL{8&Ji0_aSaF(XQV>wMMKWOr*aEsVza;Bvxfz;&;GCAEb=t;>{{{7+&Q2DO`$Yj!8)YMTg{A@NEVtaB*C8OwpUYyn}wrS8l?%_iz^;-2(+UqVCgjRvgxJL}_YH`P?m=`ZdJYM7+Wtwo;$|fQSDzR7<6XkO0H`Py7#xIlq#4uabL@BjAep&Se^)kLUJ(3@FP(dSrJQ+=gw8q`gdQR|rwSk`<p-QPPhJ=H_lAnhQOvf4<AS)BHFvVtzjq7OEJ`C#yVL55~DR?F-2l8)!G}QO#G3W`!Uiooj`*84q;-X^wYO<}vYi=*O&=Io97rtga{%mAP#iR&xtyxp<&vJYYx{Lb(xV;3gstmDR&qZZ>F`FQe!6sZj>unXTj%&FR#^5(vDQ;X*0?1HC*Pxl9D-2=o=$4EXXm-~ah9haC"
def v_p1024():
 g,a=lzma.decompress(base64.b85decode(PP_B85),format=lzma.FORMAT_RAW,filters=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]).split(b"\x00",1)
 assert hashlib.sha256(g).hexdigest()==P2_SHA and hashlib.sha256(a).hexdigest()==PA_SHA
 gl,al=g.decode().splitlines(),a.decode().splitlines();assert len(gl)==len(al)==5
 gh,ah=gl[0].split(","),al[0].split(",");assert len(gh)==73 and gh[6]=="fnv64";del gh[6];assert gh==ah and len(ah)==72
 df=0
 for r1,r2 in zip(gl[1:],al[1:]):
  c1,c2=r1.split(","),r2.split(",");del c1[6];df+=sum(x!=y for x,y in zip(c1,c2))
 assert df==0 and[int(x.split(",")[0])for x in al[1:]]==[2,3,4,5];return 4,72,df
def main():
 req=json.load(sys.stdin)
 for v in R(16):a,b=v&1,(v>>1)&1;assert(a^(a&b))==(a&(b^1))
 for c in R(16):
  for d in R(16):assert(c^(c&d))==(c&(~d&15))
 for v in R(8):o,n,e=v&1,(v>>1)&1,(v>>2)&1;assert(o^(e&(n^o)))==(n if e else o)
 for x in R(1,256):c,r,g=ctz_b(x,8);assert c==(x&-x).bit_length()-1 and r==(x&(x-1))and g==21
 for i in R(32):
  for j in R(32):x=(1<<i)|(1<<j);c,r,g=ctz_b(x,32);assert c==(x&-x).bit_length()-1 and r==(x&(x-1))and g==113
 lf=0x9E3779B9
 for k in R(256):
  lf=(lf^((lf<<13)&M))&M;lf=(lf^(lf>>17))&M;lf=(lf^((lf<<5)&M))&M;x=lf|(1<<(k&31))
  c,r,g=ctz_b(x,32);assert c==(x&-x).bit_length()-1 and r==(x&(x-1))and g==113
 for s in R(32):x=(0xFFFFFFFF<<s)&M;c,r,g=ctz_b(x,32);assert c==s and r==(x&(x-1))and g==113
 re_=v_rip()
 ka={kh for kh in R(256)if((kh-0xE1)&~5)==0};kb={kh for kh in R(256)if((kh-0xE2)&~5)==0}
 assert(ka&kb)=={0xE2,0xE6}and len(ka|kb)==6
 lf=0x243F6A88
 for k in R(1024):
  lf=(lf^((lf<<13)&M))&M;lf=(lf^(lf>>17))&M;lf=(lf^((lf<<5)&M))&M;y=lf;cn=(lf*0x9E3779B1)&M
  if k<128:cn=(s0(y)&0x07E00000)|(cn&0xF81FFFFF)
  assert f10p(y,cn)==(f8((cn-s0(y))&M),f8(((cn-0x200000)-s0(y))&M))
 b1=b0=bx=s10=s12=ms=0;k10,k12=set(K10),set(K12);ckp=(CE10-CA6-S1(CE9)-0x243185BE)&M
 for l12 in R(4096):
  if tier((CW11-(0x4A166000|l12))&M)==0:continue
  i6=bool(l12&0x40)
  for b15 in R(4):
   for b19 in R(2):
    for b21 in R(2):
     for b22 in R(4):
      for b31 in R(2):
       e7=0x4A166000|l12|(b15<<15)|(b19<<19)|(b21<<21)|(b22<<22)|(b31<<31)
       if not i6:b0+=1;bx+=int((e7&0xFF0)==0x390);assert(e7&R2M)!=R2V;continue
       assert(e7&R2M)==R2V;b1+=1
       kp=(ckp-ch(CE9,CE8,e7)-((CE6-mj(CA5,CA4,(e7-E7B)&M))&M))&M;k22=kp&0x3FFFFF
       if k22 not in k12:continue
       s12+=1;s10+=int(k22 in k10);kh=(kp>>22)&0x1FF;ib=((k22>>21)&1)==0;sl=(kh-(0xE2 if ib else 0xE1))&M
       ok=(sl&~5)==0;i6x=(k22&0xE0)==0x60;i91=(k22&0xFF)in(0x91,0x71);ixd=(k22&0xFE)in(0x8C,0x6C)
       eb=((0x4A1663C0 if ib else 0x4A3663C0)|(kp&0x80000000)|((3-((sl&1)|((sl>>1)&2)))<<22))^(0x10 if i6x else 0)
       ds=(5,9)if i91 else(8,12)if ixd else(6,7,10,11);ht=0
       if ok:
        for dd in ds:
         for o15 in(0,0x8000,0x10000):
          for o19 in(0,0x80000):
           if(eb|dd|o15|o19)==e7:ht=1
       ms+=int(not ht)
 for tr in req["trials"]:
  x=int(tr["seed"][:8],16);y=int(tr["seed"][8:16],16);s=(x&1)^1;p=x&1;gc=0
  for i in R(1,31):bi=(x>>i)&1;s|=(bi^p)<<i;p&=bi;gc+=2
  s|=(((x>>31)&1)^p)<<31;gc+=1;assert s==((x+1)&M)and gc==61
  assert f10p(y,x)==(f8((x-s0(y))&M),f8(((x-0x200000)-s0(y))&M))
 assert b1+b0==8192 and b1==4096 and ms==0;pr,pc,pd=v_p1024()
 obs0={"ctz8_gates":21,"ctz32_gates":113,"rip_lo67_ex_calls":re_,"sc_streams":len(ST10),"sc_chk_per_cl":sum(CHK10),"twin_union_buckets":2*len(ka|kb),"f10_probes_ok":1024,"hit7_leaves_total":b1+b0,"b6_1_leaves":b1,"b6_0_excluded":b0,"sc_10_leaves":s10,"sc_12_leaves":s12,"s3_misses":ms,"p1024_rows":pr,"p1024_common_cols":pc,"p1024_diffs":pd}
 assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values())
 json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
