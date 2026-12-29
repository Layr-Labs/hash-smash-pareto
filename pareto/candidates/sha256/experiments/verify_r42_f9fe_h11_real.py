import hashlib as H,json as J,struct as S,sys
M=4294967295;M64=0xffffffffffffffff;B31=2147483648;EID=b"r42-s7f-h11-real"
RCA=3965507724;RCE=3543513684;l=3525450470;D=2290909891;C=3430354585
G=1078214832;F=2420339480;af=285220864;ae=4194172928;ad=2160870016;ac=523767650;DW6=2125184640
CXA=RAPM=2719220288;MA19=571736640;A1_19=33554496;A2_19=538182144
ME20=532992;E1_20=512;E2_20=532480;ag=537133568;DE18=2147483136
C0M=1487475861;C0V=277348480;C2M=1352733844;C2V=8388736;C4V=1073742336
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
IV=tuple(int((p**0.5%1)*(1<<32))for p in _P[:8]);K=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
X=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(X(x,2)^X(x,13)^X(x,22))&M;S1=lambda x:(X(x,6)^X(x,11)^X(x,25))&M
s0=lambda x:(X(x,7)^X(x,18)^(x>>3))&M;s1=lambda x:(X(x,17)^X(x,19)^(x>>10))&M
CH=lambda e,f,g:((e&f)^((~e&M)&g))&M;MJ=lambda a,b,c:((a&(b|c))|(b&c))&M
def Q(s):
 s=(s+0x9e3779b97f4a7c15)&M64;z=((s^(s>>30))*0xbf58476d1ce4e5b9)&M64;z=((z^(z>>27))*0x94d049bb133111eb)&M64
 return s,z^(z>>31)
def o(O,A3,E3,V,U,ab,aa,R,dw6):
 A=[list(A3[0]),list(A3[1])];E=[list(E3[0]),list(E3[1])];T=[[],[]]
 KW=((K[18]+V[0]&M,K[18]+V[1]&M),(K[17]+U[0]&M,K[17]+U[1]&M))
 for k in 0,1:
  a,e,t=A[k],E[k],T[k];A18,E18=O[k]
  for r in range(7):
   tr=((A18 if r==0 else a[r-1])-S0(a[r])-MJ(a[r],a[r+1],a[r+2]))&M;t.append(tr)
   if r<6:a.append(((E18 if r==0 else e[r-1])-tr)&M)
   if r<2:e.append((tr-S1(e[r])-CH(e[r],e[r+1],e[r+2])-KW[r][k])&M)
 x=[(T[k][2]-S1(E[k][2])-CH(E[k][2],E[k][3],E[k][4])-K[16]-ab[k])&M for k in(0,1)]
 y=[(x[k]-T[k][6])&M for k in(0,1)]
 b=[(T[k][3]-S1(E[k][3])-CH(E[k][3],E[k][4],x[k])-K[15]-aa[k])&M for k in(0,1)]
 t=[(A[k][6]-S0(A[k][7])-MJ(A[k][7],A[k][8],y[k]))&M for k in(0,1)]
 C2=[(T[k][4]-S1(E[k][4])-K[14])&M for k in(0,1)];T2=[(A[k][7]-S0(A[k][8]))&M for k in(0,1)]
 rh=(dw6-C2[1]+C2[0]+((R[1]-R[0])&M)+T2[1]-T2[0])&M
 B=(MJ(A[1][8],y[1],(b[1]-t[1])&M)-MJ(A[0][8],y[0],(b[0]-t[0])&M)+CH(E[0][4],x[0],b[0])-CH(E[1][4],x[1],b[1])-rh)&M
 return B,(y[0]-IV[0])&M,y,x,b,[(b[k]-t[k])&M for k in(0,1)]
def q(j):
 st=[[Q(j+8*k+i)[1]&M for i in range(8)]for k in(0,1)];j=Q(j+16)[0]
 R=(F,(F+ac)&M);aa=(G,(G+ad)&M);ab=(C,(C+ae)&M);U=(D,(D+af)&M);V=(l,(l+B31)&M)
 W=[[0]*19,[0]*19]
 for r in 11,12,13:
  for k in 0,1:j,z=Q(j);W[k][r]=z&M
 for r,wp in zip(range(14,19),(R,aa,ab,U,V)):W[0][r],W[1][r]=wp
 a6=[st[k][4]-(st[k][0]-S0(st[k][1])-MJ(st[k][1],st[k][2],st[k][3]))&M for k in(0,1)]
 s=[tuple(st[0]),tuple(st[1])];a8_0=(s[0][2],s[1][2]);a7_0=(s[0][3],s[1][3]);dw6=(a6[1]-a6[0])&M;L=[0,0];N=[0,0]
 for r in range(11,19):
  for k in 0,1:
   a,b,c,d,e,f,g,h=s[k]
   t1=(h+S1(e)+CH(e,f,g)+K[r]+W[k][r])&M;t2=(S0(a)+MJ(a,b,c))&M
   s[k]=((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
   if r==11:L[k]=s[k][4]
   if r==12:N[k]=s[k][4]
 O=((s[0][0],s[0][4]),(s[1][0],s[1][4]));A3=((s[0][1],s[0][2],s[0][3]),(s[1][1],s[1][2],s[1][3]));E3=((s[0][5],s[0][6],s[0][7]),(s[1][5],s[1][6],s[1][7]))
 B,_,y,x,e11b,a7b=o(O,A3,E3,V,U,ab,aa,R,dw6)
 return j,int(B==0 and tuple(y)==a8_0 and tuple(x)==tuple(N)and tuple(e11b)==tuple(L)and tuple(a7b)==a7_0)
def m(u):
 A17=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);gb=u[2]&(~(ME20|C2M)&M);hb=u[3]&(~ag&M);e5=u[4]|C4V;a5=u[5]
 AE=((RCA+l&M,RCE+l&M),(RCA+l&M,RCE+l&M))
 B,ak,_,_,_,_=o(AE,((A17,db|A1_19,a5),(A17,db|A2_19,a5^B31)),((gb|E1_20|C2V,hb|ag,(e5+DE18)&M),(gb|E2_20|C2V,hb,e5)),(l,(l+B31)&M),(D,(D+af)&M),(C,(C+ae)&M),(G,(G+ad)&M),(F,(F+ac)&M),DW6)
 return B,ak
def I(w):
 W=list(w)
 for i in range(16,42):W.append((s1(W[i-2])+W[i-7]+s0(W[i-15])+W[i-16])&M)
 a,b,c,d,e,f,g,h=IV
 for i in range(42):
  t1=(h+S1(e)+CH(e,f,g)+K[i]+W[i])&M;t2=(S0(a)+MJ(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M
 return a
def rt(sb,ti):
 j=int.from_bytes(H.sha256(sb+EID+S.pack(">QQ",ti,0)).digest()[:8],"big")
 j,Y=q(j);nw=8;ns=16;P=[];v=[]
 for _ in range(nw):
  c=0
  for _ in range(ns):
   u=[]
   for _ in range(6):j,z=Q(j);u.append(z&M)
   B,ak=m(u)
   if(B&31)==0:c+=1;v.append(ak)
  P.append(c)
 mw=sum(P)/float(nw);vw=sum((x-mw)**2 for x in P)/float(nw-1)
 disp=round(vw/mw,4)if mw>0 else 0.;kcol=len(v)-len(set(v))
 Z=32;b8={}
 for ak in v:k8=ak&255;b8[k8]=b8.get(k8,0)+1
 ah=ovl=0;w=[]
 for _ in range(16):j,z=Q(j);w.append(z&M)
 for _ in range(Z):
  w[15]=(w[15]+1)&M;cnt=b8.get(I(w)&255,0)
  if cnt>=1:ah+=1
  if cnt>=2:ovl+=1
 p1=len(b8)/256.;eth=round(Z*p1,4);pu=round(1.-(1.-p1)**Z,6)if b8 else 0.
 return{"h11_sym_fwd_ok":Y,"h11_wins":nw,"h11_arr_sum":len(v),"h11_disp":disp,"h11_key_col":kcol,"h11_bank_uniq8":len(b8),"h11_p2_draws":Z,"h11_p2_hits":ah,"h11_exp_hits":eth,"h11_p2_ovl":ovl,"h11_p_union_th":pu}
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(J.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
