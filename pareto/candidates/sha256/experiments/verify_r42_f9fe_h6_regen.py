import hashlib as H,json as J,math as M,struct as S,sys
j=4294967295;N=0xffffffffffffffff;L=2147483648
RCA=3965507724;RCE=3543513684;y=3525450470
CXA=ae=2719220288;ac=571736640;D=33554496;E=538182144
ad=532992;F=512;G=532480;v=537133568;V=2147483136
C0M=1487475861;C0V=277348480;C2M=1352733844;ai=8388736;C4V=1073742336
I=(4292890624,4292857856)
_P=[p for p in range(2,182)if all(p%d for d in range(2,int(p**.5)+1))]
ak=tuple(int((p**(1/3)%1)*(1<<32))for p in _P)
_S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&j
_S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&j
_s0=lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&j
O=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&j
def ap(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&j)&g))+k+w)&j;t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&j
 return((t1+t2)&j,a,b,c,(d+t1)&j,e,f,g)
def ao(o):
 o=(o+0x9e3779b97f4a7c15)&N;z=((o^(o>>30))*0xbf58476d1ce4e5b9)&N;z=((z^(z>>27))*0x94d049bb133111eb)&N
 return o,z^(z>>31)
def K(u):
 ag=(u[0]&(~(CXA|C0M)&j))|(ae|C0V);db=u[1]&(~ac&j);R=db|D;U=db|E
 gb=u[2]&(~(ad|C2M)&j);Z=gb|(F|ai);ab=gb|(G|ai);hb=u[3]&(~v&j);Y=hb|v;aa=hb
 s=u[4]|C4V;X=(s+V)&j;r=u[5];T=r^L;ah=(RCA+y)&j;aj=(RCE+y)&j
 return(ah,ag,R,r,aj,Z,Y,X),(ah,ag,U,T,aj,ab,aa,s)
def m(sb,ci,C):
 o=int.from_bytes(H.sha256(sb+b"H6-f9fe-pub"+S.pack(">Q",ci)).digest()[:8],"big");u=[]
 for _ in range(6):o,z=ao(o);u.append(z&j)
 L18,R18=K(u);tgt=I[ci&1];q=B=0
 for _ in range(C):
  W=[0]*28
  for k in range(16):o,zw=ao(o);W[k]=zw&j
  for t in range(16,28):W[t]=(O(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&j
  al=ap(*L18,W[19],ak[19]);am=ap(*R18,W[19],ak[19])
  B+=int(((al[0]-am[0])&j)!=L or al[4]!=am[4])
  if((O((W[27]+L)&j)-O(W[27]))&j)==tgt:q+=1
 return q,B
def main():
 trs=J.loads(sys.stdin.read()).get("trials",[]);n=[];l=[[],[],[]];tf=tn=P=0
 for tr in trs:
  Q=int(tr.get("trial",0));sb=bytes.fromhex(str(tr["seed"]));C=32
  q,B=m(sb,Q,C);l[Q%3].append(q/float(C));tf+=q;tn+=C;P+=B;n.append((Q,q,B,C))
 nc=len(n);fr=tf/float(max(tn,1));se=M.sqrt(max(fr*(1.-fr),1e-12)/float(max(tn,1)));A=max(0.,fr-2.326348*se)
 if nc>=6 and all(len(c)>1 for c in l):
  ms=[sum(c)/len(c)for c in l];vs=[sum((x-ms[i])**2 for x in l[i])/(len(l[i])-1)for i in range(3)]
  mg=sum(ms)/3.;af=(sum(len(l[i])*(ms[i]-mg)**2 for i in range(3))/2.)/max(sum((len(l[i])-1)*vs[i]for i in range(3))/(nc-3),1e-12)
 else:af=0.
 an=[]
 for Q,q,B,C in n:
  obs={"regen_cores":nc,"total_r19_fails":P,"live_f27_draws":tn,"live_f27_hits":tf,"live_f27_rate":round(fr,6),"live_f27_lcb99":round(A,6),"live_anova_F":round(af,6),"t0_f27_hits":q,"t0_r19_fails":B,"h6_live_regen_ok":int(P==0 and(tn<512 or A>=0.105))}if Q==0 else{"f27_draws":C,"f27_hits":q,"r19_fails":B}
  an.append({"trial":Q,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(J.dumps({"schema_version":1,"trials":an},separators=(",",":"))+"\n")
if __name__=="__main__":main()
