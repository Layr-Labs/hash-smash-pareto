import hashlib,json,sys;_a=range;M=0xFFFFFFFF;B=1<<31;N=256;p=32;PS=[]
for fm in(0xBFFFFDFF,0xDFFBFDFF,0xDDEBFDBF,0xAF56C96B,0x0542E92A):
 t=[]
 for b in _a(32):
  if(fm>>b)&1:t.append((p>>5,p&31,b));p+=1
 PS.append(tuple(t))
r=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:r(x,2)^r(x,13)^r(x,22);S1=lambda x:r(x,6)^r(x,11)^r(x,25);CH=lambda e,f,g:(e&f)^((~e)&g&M);MJ=lambda a,b,c:(a&(b|c))|(b&c);sh=lambda x,y:((x>>20)|(y<<12))&M;br=lambda x:int(f"{x:032b}"[::-1],2);tp=lambda h,l,q:((l>>(31-(q&31)))|(h<<((q&31)+1)))&M;bk=lambda A,b,c,d:(A-S0(b)-MJ(b,c,d))&M;ek=lambda T,k,e,f,g:(T-k-S1(e)-CH(e,f,g))&M
def _d(k,j,d,w,n,i,D,C,A,z):v=(0xAA1F6EC0-S0(k)-MJ(k,j,d))&M;c=(0x29775B9E-v)&M;h=ek(v,D,w,n,i);u=bk(k,j,d,c);b=(w-u)&M;g=ek(u,C,n,i,h);t=bk(j,d,c,b);a=(n-t)&M;m=ek(t,A,i,h,g);s=bk(d,c,b,a);f=(i-s)&M;q=bk(c,b,a,f);e=(h-q)&M;y=bk(b,a,f,e);l=(g-y)&M;x=bk(a,f,e,l);o=(m-x)&M;return e,l,o,g,m,q,bk(f,e,l,o),ek(s,z,h,g,m)
up=lambda zs,tb:sum(1<<bo for wi,bi,bo in tb if(zs[wi]>>bi)&1)
def es(g,c,b,u):a=((c[8]>>b)&1)+u+((g>>2)&1);d=((c[9]>>b)&1)+u+((g>>3)&1);e=((c[10]>>b)&1)+u+((g>>4)&1);f=((c[11]>>b)&1)+u+((g>>5)&1);h=(6+(g&3)+(((c[0]>>b)&1)^(((c[1]>>b)&1)&(a&1)))+(((c[6]>>b)&1)^(((c[7]>>b)&1)&(f&1))))-((((c[2]>>b)&1)^(((c[3]>>b)&1)&(d&1)))+(((c[4]>>b)&1)^(((c[5]>>b)&1)&(e&1)))+((c[12]>>b)&1));return 128 if h&1 else(((h>>1)-2)&3)|((a&2)<<1)|((d&2)<<2)|((e&2)<<3)|((f&2)<<4)
def _b(S,k=0):
 l,a,d,n,b,e,o,f,c,j,g,h=S;u,v,w=tp(a,d,65)^tp(a,d,92),tp(b,e,68)^tp(b,e,83),tp(f,c,65)^tp(c,j,110)^g[0];z,q,s,t=u^v^w,u^(tp(a,d,90)&tp(a,d,91))^tp(b,e,77)^h[0],v^(tp(b,e,81)&tp(b,e,82))^tp(f,c,86),w^(tp(c,j,108)&tp(c,j,109))^tp(a,d,68)
 if k:m=1048575;z&=m;q&=m;s&=m;t&=m;S[:]=[sh(l,t),sh(a,l),sh(d,a),sh(n,q),sh(b,n),sh(e,b),sh(o,s),sh(f,o),sh(c,f),sh(j,c),[sh(g[i],g[(i+1)&3])for i in _a(4)],[sh(h[i],h[(i+1)&3])for i in _a(4)]]
 else:S[:]=[t,l,a,q,n,b,s,o,f,c,g[1:]+g[:1],h[1:]+h[:1]]
 return z
def _c(s,b,u,c,f,a):
 if b==32:a[1]+=1;return
 v=u[b]
 for w in((0,1)if v<0 else(v,)):
  a[0]+=1;e=es(s,c,b,w^1)
  if e<128:
   if b==16 and u[27]==-2:d=list(u);d[27]=w^1;d[31]=f^w;_c(e,b+1,d,c,f,a)
   else:_c(e,b+1,u,c,f,a)
def _e(e,f,c):
 g,a,h,i,j=f&1,(f>>1)&1,(f>>2)&1,(f>>6)&1,(f>>8)&1;d=[0,0];x=[0]*12+[1,-1,0,-1,-1,-1,1,-1,a^1,i^1,a^1,j,1,-1,0,-2,g,a,-1,-2];y=list(x);y[12:15]=0,1,1;y[17],y[30]=g^1,h;z=list(y);z[13],z[14],z[16],z[25],z[27],z[31]=0,a^1,a^1,a,a,1;_c(e,12,x,c,a,d);d[0]+=1;b=es(e,c,12,1)
 if b<128:_c(b,13,y,c,a,d);_c(b,13,z,c,a,d)
 return d[0],d[1]
def rt(sd):
 d=hashlib.sha256(b"r40-ch35-h8-krey:"+bytes.fromhex(sd)).digest();kw=[int.from_bytes(d[i*4:i*4+4],"little")for i in _a(4)];vw=[int.from_bytes(d[16+i*4:20+i*4],"little")for i in _a(4)];Y,l=[br(w)for w in kw],[br(w)for w in vw];S=[Y[0],Y[1],Y[2]&(M-7),l[0],l[1],l[2]&(M-4095),((l[2]<<20)|(l[3]>>12))&M,((l[3]<<20)|1048575)&M,M,0xFFFC0000,list(kw),list(vw)]
 for _ in _a(36):_b(S)
 b1=b2=b4=b6=o=A=h=z=g=D=C=W=v=0;ok=1
 for _ in _a(N):
  j=(_b(S),_b(S),_b(S),_b(S),_b(S,1));A5=up(j,PS[4])|0xB23D16C1;db=up(j,PS[2]);L4,R4=db|0x2000040,db|0x20140200;gb=up(j,PS[3])|0x10211480;U,V=gb|0x200,gb|0x82000;hb=up(j,PS[1]);R,T=hb|0x20040200,hb;t=up(j,PS[0])|0x40000200;Q=t^0x80000200;L3,R3=j[0],j[0]^B;L8,G,L6,a,O,I,K,m=_d(A5,L4,L3,U,R,Q,0x836DC545,0x00D3701F,0x85E0624C,0x80DEB1FD);R8,H,R6,e,P,J,L,n=_d(A5,R4,R3,V,T,t,0x036DC545,0xEFD3501F,0x8FE2624C,0xFDDB0E7D);rh=(0x84F95FAC-J+S1(e)+I-S1(a)+R8-S0(H)-L8+S0(G))&M;c=(H&R6,H^R6,G&L6,G^L6,e&P,(~e)&M,a&O,(~a)&M,(n-L)&M,(m-K)&M,n,m,rh);q=[(es(2,c,0,u),u^1)for u in(0,1)];q=[x for x in q if x[0]<128]
  if not q:continue
  b1+=1;F=E=k=0
  for b,f in((1,-1),(2,-1),(3,1),(4,-1),(5,2),(6,-1),(7,0),(8,-1),(9,0),(10,0),(11,0)):
   X=[]
   for s,w in q:
    if f<0:
     F+=1
     for u in(0,1):
      y=es(s,c,b,u)
      if y<128:X.append((y,w|((u^1)<<b)))
    else:
     E+=1;u=((w>>1)&1)if f==1 else((((w>>1)&1)^1)if f==2 else 0);y=es(s,c,b,u)
     if y<128:X.append((y,w|((u^1)<<b)))
   q=X
   if not q:break
   if b==1:b2+=1
   elif b==3:b4+=1
   elif b==5:b6+=1
   elif b==11:o+=1
  for Z,wl in q:dh,df=_e(Z,wl,c);k+=dh;v+=df
  A+=F;h=max(h,F);z+=E;g=max(g,E);D+=k;C+=k*k;W=max(W,k)
  if F>62 or E>248 or k>67584:ok=0
 return{"n":N,"nb1":b1,"nb2":b2,"nb4":b4,"nb6":b6,"nb12":o,"nlo2":A,"max_nlo2":h,"nlo1":z,"max_nlo1":g,"hi20":D,"hi20_2":C,"max_hi20":W,"f13":v,"det_ok":ok}
json.dump({"schema_version":1,"trials":[{"trial":int(c["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":rt(c["seed"])}for c in json.load(sys.stdin).get("trials",[])]},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
