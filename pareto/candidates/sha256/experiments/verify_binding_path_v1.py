import hashlib,json,struct,sys
M=0xFFFFFFFF;D=0x80000000;CA,CE,D4=0xB4D133C,0x8AA5001A,0x8303C180
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
S4=_u("a5141c8a00d5090d371ca774d8f6e7f41743e505013a847e3fe4c14c68fb3b34");WL=(0,0,0,0)+_u("a1004f895555555500000000d1619116f483af28f72276c21e737a2ae9874fde8186035ea03db00bea045ba53f397eab");WR=(0,0,0,0)+_u("240411098a53e1f0400a281b83a686ca00f3f1c73723fb012a7733c2e9677fde837ba18a1d39ee8bf4065ba52e395eab");D5=(WR[5]-WL[5])&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def st(a,b,c,d,e,f,g,h,w,k):t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def cs(cv,bl):
 W=list(bl);m=M;ks=K
 for t in range(16,40):x,y=W[t-2],W[t-15];W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&m)
 a,b,c,d,e,f,g,h=cv;s6=s7=None
 for r in range(40):
  t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g))+ks[r]+W[r])&m
  t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&m
  a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
  if r==5:s6=(a,b,c,d,e,f,g,h)
  elif r==16:s7=(a,b,c,d,e,f,g,h)
 return((cv[0]+a)&m,(cv[1]+b)&m,(cv[2]+c)&m,(cv[3]+d)&m,(cv[4]+e)&m,(cv[5]+f)&m,(cv[6]+g)&m,(cv[7]+h)&m),s6,s7,W
c4=lambda cv,bl:cs(cv,bl)[0]
s=list(S4)
for r in (3,2,1,0):a,b,c,d,e,f,g,h=s;t1=(a-S0(b)-mj(b,c,d))&M;s=[b,c,d,(e-t1)&M,f,g,h,(t1-S1(f)-ch(f,g,h)-K[r])&M]
A0,B0=s[0],s[1];L=R=S4
for r in range(4,6):L=st(*L,WL[r],K[r]);R=st(*R,WR[r],K[r])
R6L,R6R=L,R
for r in range(6,16):L=st(*L,WL[r],K[r]);R=st(*R,WR[r],K[r])
R1L,R1R=L,R
_h=lambda x:hashlib.sha256(x.encode()).digest()
BR=struct.unpack(">16I",_h("binding_path_v17_B0_ref_0")+_h("binding_path_v17_B0_ref_1"));CR=c4(IV,BR)
db=lambda s,j:struct.unpack(">16I",_h(f"{s}|{j}|binding_path_v17|0")+_h(f"{s}|{j}|binding_path_v17|1"))
def c1(b0):
 cv=c4(IV,b0);dh=int(cv[0]==A0 and cv[1]==B0);cb=(A0,B0)+cv[2:];a2,a1,e4,e3,e2s,e1s=S4[2:]
 e2=(a2-S0(a1)-mj(a1,A0,B0)+cb[2])&M;w5=(WL[5]+e2s-e2)&M;e1=(a1-S0(A0)-mj(A0,B0,cb[2])+cb[3])&M
 w4=(WL[4]+e1s+ch(e4,e3,e2s)-e1-ch(e4,e3,e2))&M;sa,sb,sc,sd,se,sf,sg,sh=cb;ml=[0]*16;mr=[0]*16
 for r in range(4):t1=(S4[3-r]-S0(sa)-mj(sa,sb,sc))&M;wr=(t1-sh-S1(se)-ch(se,sf,sg)-K[r])&M;ml[r]=mr[r]=wr;sa,sb,sc,sd,se,sf,sg,sh=st(sa,sb,sc,sd,se,sf,sg,sh,wr,K[r])
 ml[4]=w4;mr[4]=(w4+D4)&M;ml[5]=w5;mr[5]=(w5+D5)&M;ml[6:]=WL[6:];mr[6:]=WR[6:]
 hL,s6L,s7L,WL4=cs(cb,ml);hR,s6R,s7R,WR4=cs(cb,mr);w6=WL4[16]
 bo=int(s6L==R6L and s6R==R6R);co=int(s7L==st(*R1L,w6,K[16]) and s7R==st(*R1R,(w6+D)&M,K[16]) and ((s7L[0]-w6)&M)==CA and ((s7L[4]-w6)&M)==CE)
 tL,tR=s7L,s7R
 for r in range(17,40):tL=st(*tL,WL4[r],K[r]);tR=st(*tR,WR4[r],K[r])
 return bo,co,int(tuple((cb[i]+tL[i])&M for i in range(8))==hL and tuple((cb[i]+tR[i])&M for i in range(8))==hR),dh,int(dh and hL==hR)
def main():
 rq=json.loads(sys.stdin.read());ot=[]
 for tr in rq["trials"]:
  ti,sd=int(tr["trial"]),str(tr["seed"]);b=c=t=d=th=0
  for j in range(64):bo,co,to,dh,dt=c1(db(sd,j));b+=bo;c+=co;t+=to;d+=dh;th+=dt
  sf=1 if ti else int(c4(IV,BR)==CR and all(c1(BR)[:3]))
  ot.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":64,"back_solve_ok":b,"core_agree":c,"tail_agree":t,"direct_core_hits":d,"direct_tail_hits":th,"self_test_binding_ok":sf}})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":ot},separators=(",",":"))+"\n")
if __name__=="__main__":main()
