import base64 as B,hashlib as H,json as J,struct as S,sys,zlib as Z;M=4294967295;o=2147483648;_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))];IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P);T=(1704103065,1535974377,1422767453,586603892);L=(4292890624,4292882432,4292857856,4292849664);Y,V=2290909891,1078214832;A,q,l,z,Q,D7,W7=285220864,4194172928,2160870016,201046424,2125184640,67108864,171873498;O=L;X=(o,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1024);_A="76c547d9743caba9d8794b81865ee51107028c1dfbaa0dc3cc72f21b9ac39d8d52f45ef9e8783d28c3f532479b7f3660f31982eb09e631c52bc0818fae897b2d60df17e1ddd8becfa75c4af8207738da47f4ef3b8a66";_B="4a4edd3676f42298ce66e3cd33ae11f9cd51cc8e1bba2769";E=_A+"f487f04b447ea95bf25a629d5175806b6adb"+_B;F=_A+"e48df06bcc6ff94ba8548a9e6275806beadf"+_B;y="d0fe5fc7ef352506bcd371d346b6cec003c0735cf64c367f672cb703975045a3";v="eNpl0ltME1kcx/FpgbFUsS2CoQatMT5g0IpavIJWqS4YApNYlagxXUNWJT4MYZSLlCAUrXjpgLAWg0LrA/V+xJJQSLXKTJe4iBVIUbuURSsY9QH0wdR1gzONZzqG91+++cyZf9PO4uxK4cHpJasv4M/1+jd2U5rFMm7oS9oVJUcirbXmomoSYJQawf6dbvq5ldombwa2ZD323huQWe4OFYS2cxQVjfoIDGipAiQlvI0wxKCdtU8nzL7C39W2+mx260Ja0MRCgQdo3QX87uLOOTV7D+tN7X91ibCkWJTdqluXnJAWz5ICLc3v9hi/HjWS448yrrQVtauThH9Cb1yZIxcQ7n5et8djXBC4TbfI55KdV3W2qpfQKyc2mJhvC/C7ju2Otx/HCWeX9UEX062H3riy9FyAuwOIZ5Tbbo+Wrw2am09vHPBGwy7rbSL++7UrPjhBVCVUDPZh/Xe9DpHl9s83Y7xy4pQJ5FEuzstscZd07dBEr9pzZn48t2W8MrxaEtryur1lA+d0n/PWnbc/uAq3rDehnJ7RPZCgEf1jDjQ2nBu8WKfUWKFXhkdJQDn9gdf1GWyiWfTfa6yqjvpYS8AwDb2N+m4MHKByeF1feQ+S8t1cqRBXOhfW/RG3DnqbC9M9oITOR8Aot01RX8ZtcSNel9OL6mz1edBLFjuljDefe19mi8Wir4bXbGpbXzV8FnZZr7koSIa63H/zjyxAz8ZHpM2983CZ75TOGLsNeo/rEQyoqUPhe/CPCGcvTV42GFjZPk91va15Kgd6vxee9oB8OpPzMttVdTnPshTZzfaM1HidUeiGXryYkgINlcnv2jWCDps2OtkuU9XALustKULJUDfsHcOCeK3P+1qExncbLP3avdAbJCpMjNfN644ltmZJlUA51Bpx7TdMJGyA3in8oQRo6E8879jqrQKh+b2sQZQ4egtuWW+Q+GYKbT3h7Q6xMnl3teotv8t6uS53D356HyqcV9aRrlAvGqm4TK2Ygl68xC0BR6g34Xvw0wNdH25pfKR4uUBxiXmzJ9BbSrhNIJPZ8roxyAVlk7OTorRp/8Mu653CZ3aBCBFUtQm67YLUKEufNh96S4lIE8imenndoEylqs3NwcQepKFG50rVQm/pyY0ksz3G6wbJSTD/ZcbSw4bF+1vqIiPvQ+9x/WYMZNI7wvfrD0omv7y7aBx+YUYaY2CX9ZaeXD+je8gq3nPG0X6D32W9XJfx/gCHuGWM"
D=lambda x,n:((x>>n)|(x<<(32-n)))&M
R=lambda x:(D(x,7)^D(x,18)^(x>>3))&M;N=lambda x:(D(x,17)^D(x,19)^(x>>10))&M
S0=lambda x:(D(x,2)^D(x,13)^D(x,22))&M;S1=lambda x:(D(x,6)^D(x,11)^D(x,25))&M
k=lambda w,d:(R((w+d)&M)-R(w))&M;I=lambda w,d:(N((w+d)&M)-N(w))&M
def u():
 x=Z.decompress(B.b64decode(v));n=[];ok=0
 for p in range(32):di=p&3;c=L[di];m=T[di];j,w6,w8,w9,r,s,t,w,h,i,g=S.unpack_from("<11I",x,44*p);d=(-k(i,l))&M;f=(o-I(j,q))&M;e=(A-I(i,l))&M;W=(q-I(h,d))&M;d8=(-(A+k(w9,W)))&M;ok+=int((g in O)and((k(m,o)+A)&M)==0 and((I(m,o)+c)&M)==0 and((k(j,q)+l)&M)==0 and((-(k(h,d)+c))&M)==g and((k(w,c)+z)&M)==0 and((k(t,z)-(o-f))&M)==0 and((k(s,f)+e)&M)==0 and((k(r,e)+o+W)&M)==0 and((k(w8,d8)+q+D7)&M)==0 and((k(W7,D7)+l+Q)&M)==0 and((k(w6,Q)+d)&M)==0);tL=(w6,W7,w8,w9,r,s,t,w,h,i);ds=(Q,D7,d8,W,e,f,z,c,d,l);n.append((m,j,tL,tuple((a+b)&M for a,b in zip(tL,ds)),g))
 return n,ok
def C(m):
 W=list(m)
 for t in range(16,42):W.append((N(W[t-2])+W[t-7]+R(W[t-15])+W[t-16])&M)
 return W
def U(j,w,r):a,b,c,d,e,f,g,h=j;i=(h+S1(e)+((e&f)^((~e&M)&g))+K[r]+w)&M;m=(S0(a)+((a&b)^(a&c)^(b&c)))&M;return((i+m)&M,a,b,c,(d+i)&M,e,f,g)
def cr(b,a,c=42):
 W=C(a);s=b
 for r in range(c):s=U(s,W[r],r)
 return tuple((b[i]+s[i])&M for i in range(8))
def G():
 a,c=bytes.fromhex(E),bytes.fromhex(F)
 if a==c or a[:64]!=c[:64]:return 0
 d=lambda b:S.pack(">8I",*cr(cr(cr(IV,S.unpack(">16I",b[:64]),31),S.unpack(">16I",b[64:]),31),X,31)).hex()
 return int(d(a)==d(c)==y)
def main():
 x=J.loads(sys.stdin.read());g=G();t,W=u();m=[]
 for it in x.get("trials",[]):
  i=int(it.get("trial",it.get("trial_index",0)));sd=str(it["seed"]).encode();NS=16;e=fh=d=a=0
  for j in range(NS):
   ab,p,f,tR,aa=t[(i*5+j)&31];d0=H.sha256(sd+S.pack(">II",i,j*2)).digest();d1=H.sha256(sd+S.pack(">II",i,j*2+1)).digest();w3,w4,w5=S.unpack_from(">3I",d0,0);n=S.unpack_from("<7I",d1,0);w2=(ab-N(p)-f[5]-R(w3))&M;w1=(Y-N(f[9])-f[4]-R(w2))&M;w0=(p-N(f[8])-f[3]-R(w1))&M;ML=(w0,w1,w2,w3,w4,w5)+f;MR=(w0,w1,w2,w3,w4,w5)+tR;s=C(ML);c=C(MR);b=s[27];e+=int(ML!=MR and ML[:6]==MR[:6]and c[19:27]==s[19:27]and((c[27]-b)&M)==o);sL=U((*n,b),b,27);sR=U((*n,c[27]),c[27],27)
   for r in range(28,42):sL=U(sL,s[r],r);sR=U(sR,c[r],r)
   h=int(((N(c[27])-N(b))&M)==aa);fh+=h
   if h:d+=int(c[28:42]==s[28:42]and sL==sR)
   else:a+=int(c[29]!=s[29])
  w={"n_pairs":NS,"pair_k27_ok":e,"f27_hits":fh,"f27_tail42_ok":d,"non_f27_div_ok":a,"t8_4d13_ok":W,"r31_cal_wit_ok":g}if i==0 else{"n_pairs":NS,"pair_k27_ok":e,"f27_hits":fh,"f27_tail42_ok":d,"non_f27_div_ok":a};m.append({"trial":i,"message_a_hex":None,"message_b_hex":None,"observations":w})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":m},separators=(",",":"))+"\n")
if __name__=="__main__":main()
