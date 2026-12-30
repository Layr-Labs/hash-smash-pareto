import base64 as B,hashlib as H,json as J,struct as S,sys,lzma as Z
M=4294967295;o=1<<31;P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int(p**.5%1*2**32)for p in P[:8]);K=tuple(int(p**(1/3)%1*2**32)for p in P);O=(4292857856,4292849664,4292890624,4292882432);A,q,l,z,Q,Y=285220864,4194172928,2161361280,201046424,2133606016,2290909891;X=(o,)+(0,)*14+(1024,);_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66";_B="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769";E=_A+"f487f04b447ea95bf25a629d5175806b6adb"+_B;F=_A+"e48df06bcc6ff94ba8548a9e6275806beadf"+_B;y="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3";v="/Td6WFoAAATm1rRGAgAhARwAAAAQz1jM4Ab/BUJdAABopK7vwIcxedl/B7bir83bmEQqem8X80UZ/pJXyCuN2o9kE40ftMUCMVJgzh3RDpMbNMmsktNj7ViJ2Omvo/5GW5XvDJ6yhXVQt2ZE4x/FhKVI5iqRzabs8rz1B6l4XR8SbZ0S8A582qOw7crwb/rQVyKvVdI55R0b7yCE3Au5WF1koGOP5kHwBkJp7Gnf738Zrln8r+Q12WWdpkiWcd+TLtCJclQFhetIhpZGYftkdNwzygvaAT2PeLC295Hts9tAPDbHdgO0UN6plpzP9+8QttWnZKHlYjtsLjqg/2NQNY5814qZRwV9e+xXVZCx5eKof3J9M+LsVlItl9NDHHzzJrVn+9iPLvHU+wDAVKKSL+T+r+DZmYLGtNt8r0e3uJdmfKCrvLmZIXtdrYIF3XhSZJVq/UyJ34SM34aNOzoyQxyHxoU9/6QD31iHh3LzL0EE1OobbE95sLyOEb6Z6x6YEaOwszKLBg98MtXUWr0SZ+lqOuRl7bQ+PWPsgw4WJd7FTAw5hs4BEz9DH10MsoVj+T2vDxFC/f+6MxFnJ2jvCTzh+aWqFUVLCkmSTLvovQg1oOQabZGyoj8IJVKsLNxkIGlDrkmWMWIGhdx6fr6qU1sYFXiPO2n9TsFKJjboPE9azAttss6ZQTiWgSgW6YqjXJSUW8TVU0569D5A5K4xVfzEjrYJ3ykrgqpHCriwy1uCkIxWpGpbdxFazUGnD41OWKgA027sdjOMOuVoK257i7j2wbu1XC5GFVu/w5u1m7Agp99ZJMdFmQpbPMGTwiF2w5xYp0mTKbxtKrjC8/FIgVL14Xs8tdn5KPh6m1AYhyQY5QQQldYv2Qn6KchT4AMoM9qS6SMzJrwOcZXw4kXxotZ20nNShrqCmwi5/w/SeFeuTawNWXMBKgWOcTYxTCT0rSgqJdp0TPrpoJBjSsxJSIMxUt7E9181pl98qEN4CScpry79YAZOEU+VTiLM47wAitIlr4zGCxzt/0p6QAZub7zFnapy41k0LlKk9RmG9Ur9YwZc0d/5XLL6GGSg4rRn8s5wG5MSLKQdy+FbB3uLqo1pa14+duTaPencjc0XA82s+HahVKXkUrjq9UnlpuOIm86vu/iVSZCox/VsWc9aWTHSALA1YT/NBdAhLo5TO2kMeg6lpG08f+FQxVK7pwSQrZ/ua2xHol4a9OnnM3/jnaPaM++VYIX4ATig3jdzYfC0X/XTX9JSDmDCAtjF7yAelrronOLDFODFwW8oFOiVo1XLw+CUfsWqXcGllhwtrKdxntM68t/5QpakG3g913vqn5GQM6KxsHa6tA6pSynyGH8ubA/wsRmvX4pjgEJuP8062fM1U+VbpqmaO+YTiz0XhykRMo8F19VJ7KzlIXBf1+c2V2LdOZ0uQ0GMeBSZ4isp/zCKoH9mbM0ahbZsMHYxO7xr1Xvod80LATHSv+Syj61zVMvfOZ00AXPeWricSupYxWhawjdueFNHyRE/g5+4gLk3OGQVxUTTDxK/6eaGUWI/rXLmkOC+8zpWlli10e8U9wbqLK2LyvSdh//SohGk3XBlf5nSOdVfmjOKTAtgNIHLnd6SerSqVPxY2+hfLSq8boTDPnji7LFwgTloY2CljYWQWwBeu6FZA8my0XG4i/VFVPdXU0oTh6OZnyxbdpKApMgTIbFZpupnaPjC6mx0xdxrFuRqMMJjYjCEGmHEDUVtvREyzVwwj85PNwlhAT6Wsb1X8UetCysNBtAt2ouC0lb8Cr8YQrgDM6sSBTR35R20OMXx+2gCgR9Cl+frS7w1AAAAiWubKcmd5qQAAd4KgA4AABIqFkaxxGf7AgAAAAAEWVo="
D=lambda x,n:(x>>n|x<<32-n)&M
R=lambda x:(D(x,7)^D(x,18)^x>>3)&M
N=lambda x:(D(x,17)^D(x,19)^x>>10)&M
S0=lambda x:(D(x,2)^D(x,13)^D(x,22))&M
S1=lambda x:(D(x,6)^D(x,11)^D(x,25))&M
k=lambda w,d:R(w+d&M)-R(w)&M
I=lambda w,d:N(w+d&M)-N(w)&M
def u():
 x=Z.decompress(B.b64decode(v));n=[];ok=0
 for p in range(32):
  fb,j,w6,w8,w9,r,s,t,w,h,i,w16,dd,g=S.unpack_from("<14I",x,56*p);bi=fb&3;db=((bi>>1)<<21)|((bi&1)<<25);dl=l-db&M;dQ=Q+db&M;c=-I(j,o)&M;d1=o-I(w16,q)&M;d0=A-I(i,dl)&M;d9=q-I(h,dd)&M;d8=-A-k(w9,d9)&M;ok+=g in O and k(j,o)+A&M==0 and I(j,o)+c&M==0 and k(w16,q)+dl&M==0 and-k(h,dd)-c&M==g and k(w,c)+z&M==0 and k(t,z)-o+d1&M==0 and k(s,d1)+d0&M==0 and k(r,d0)+o+d9&M==0 and k(w8,d8)+q&M==0 and dl+dQ&M==0 and k(w6,dQ)+dd&M==0;L=(w6,0,w8,w9,r,s,t,w,h,i);n+=[(j,w16,L,tuple(a+b&M for a,b in zip(L,(dQ,0,d8,d9,d0,d1,z,c,dd,dl))),g)]
 return n,ok
def C(m):
 W=list(m)
 for t in range(16,42):W+=[N(W[t-2])+W[t-7]+R(W[t-15])+W[t-16]&M]
 return W
def U(j,w,r):a,b,c,d,e,f,g,h=j;i=h+S1(e)+(e&f^~e&g)+K[r]+w&M;return(i+S0(a)+(a&b^a&c^b&c)&M,a,b,c,d+i&M,e,f,g)
def cr(b,a,c=42):
 W=C(a);s=b
 for r in range(c):s=U(s,W[r],r)
 return tuple(b[i]+s[i]&M for i in range(8))
def G():
 a,c=bytes.fromhex(E),bytes.fromhex(F);d=lambda b:S.pack(">8I",*cr(cr(cr(IV,S.unpack(">16I",b[:64]),31),S.unpack(">16I",b[64:]),31),X,31)).hex();return int(a!=c and a[:64]==c[:64]and d(a)==d(c)==y)
def main():
 x=J.loads(sys.stdin.read());g=G();t,W=u();m=[]
 for it in x.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"]).encode();e=fh=d=a=0
  for j in range(16):
   ab,p,f,tR,aa=t[i*5+j&31];w3,w4,w5=S.unpack_from(">3I",H.sha256(sd+S.pack(">II",i,j*2)).digest());n=S.unpack_from("<7I",H.sha256(sd+S.pack(">II",i,j*2+1)).digest());w2=ab-N(p)-f[5]-R(w3)&M;w1=Y-N(f[9])-f[4]-R(w2)&M;w0=p-N(f[8])-f[3]-R(w1)&M;ML=(w0,w1,w2,w3,w4,w5)+f;MR=(w0,w1,w2,w3,w4,w5)+tR;s=C(ML);c=C(MR);b=s[27];e+=ML!=MR and ML[:6]==MR[:6]and c[19:27]==s[19:27]and c[27]-b&M==o;sL=U((*n,b),b,27);sR=U((*n,c[27]),c[27],27)
   for r in range(28,42):sL=U(sL,s[r],r);sR=U(sR,c[r],r)
   h=I(b,o)==aa;fh+=h;d+=h and c[28:42]==s[28:42]and sL==sR;a+=not h and c[29]!=s[29]
  w={"n_pairs":16,"pair_k27_ok":e,"f27_hits":fh,"f27_tail42_ok":d,"non_f27_div_ok":a}
  if not i:w.update(t8_4d13_ok=W,r31_cal_wit_ok=g)
  m+=[{"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":w}]
 sys.stdout.write(J.dumps({"schema_version":1,"trials":m},separators=(",",":"))+"\n")
main()
