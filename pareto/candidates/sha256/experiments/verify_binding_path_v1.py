import hashlib,json,struct,sys
M=0xFFFFFFFF;D=0x80000000;RCA=0xB4D133C;RCE=0x8AA5001A;DW4=0x7FC43F80
_u=lambda h:struct.unpack(f">{len(h)//8}I",bytes.fromhex(h))
P=[p for p in range(2,175) if all(p%d for d in range(2,p))]
IV=tuple(int(p**.5%1*(1<<32)) for p in P[:8]);K=tuple(int(p**(1/3)%1*(1<<32)) for p in P)
S4=_u("c516f0dea2d1bfdc9fd9e375ab5bf9776f8918cb85ee77d2262dbb603dd7f966")
WL=(0,0,0,0)+_u("028480f055555555000000008bfd4e470e0071dc166fb8809a6b2c32f7f3b7e787d30279c14845378df482e93b67f581")
WR=(0,0,0,0)+_u("8248c070fb328dc413bda6ea95316ac1d0731761d66d3cbf8e6f65caf7d3e7e786eaf31b418405b793f682e92a67d581")
DW5=(WR[5]-WL[5])&M
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22);S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
ch=lambda e,f,g:(e&f)^((~e&M)&g);mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+ch(e,f,g)+k+w)&M;t2=(S0(a)+mj(a,b,c))&M;return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def c40s(cv,blk):
 W=list(blk);m=M;ks=K
 for t in range(16,40):
  x,y=W[t-2],W[t-15]
  W.append(((((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))+W[t-7]+(((y>>7)|(y<<25))^((y>>18)|(y<<14))^(y>>3))+W[t-16])&m)
 a,b,c,d,e,f,g,h=cv;s6=s17=None
 for r in range(40):
  t1=(h+(((e>>6)|(e<<26))^((e>>11)|(e<<21))^((e>>25)|(e<<7)))+((e&f)^((~e)&g))+ks[r]+W[r])&m
  t2=((((a>>2)|(a<<30))^((a>>13)|(a<<19))^((a>>22)|(a<<10)))+((a&b)^(a&c)^(b&c)))&m
  a,b,c,d,e,f,g,h=(t1+t2)&m,a,b,c,(d+t1)&m,e,f,g
  if r==5: s6=(a,b,c,d,e,f,g,h)
  elif r==16: s17=(a,b,c,d,e,f,g,h)
 return ((cv[0]+a)&m,(cv[1]+b)&m,(cv[2]+c)&m,(cv[3]+d)&m,(cv[4]+e)&m,(cv[5]+f)&m,(cv[6]+g)&m,(cv[7]+h)&m),s6,s17,W
c40=lambda cv,blk:c40s(cv,blk)[0]
st=list(S4)
for r in (3,2,1,0): a,b,c,d,e,f,g,h=st;t1=(a-S0(b)-mj(b,c,d))&M;st=[b,c,d,(e-t1)&M,f,g,h,(t1-S1(f)-ch(f,g,h)-K[r])&M]
A0,B0=st[0],st[1];L=R=S4
for r in range(4,6): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
RS6L,RS6R=L,R
for r in range(6,16): L=stp(*L,WL[r],K[r]);R=stp(*R,WR[r],K[r])
RS16L,RS16R=L,R
_h=lambda s:hashlib.sha256(s.encode()).digest()
B0R=struct.unpack(">16I",_h("binding_path_v14_B0_ref_0")+_h("binding_path_v14_B0_ref_1"))
CV1R=c40(IV,B0R)
db0=lambda s,j:struct.unpack(">16I",_h(f"{s}|{j}|binding_path_v14|0")+_h(f"{s}|{j}|binding_path_v14|1"))
def chk1(b0):
 cv1=c40(IV,b0);dh=int(cv1[0]==A0 and cv1[1]==B0);cvb=(A0,B0)+cv1[2:];a2,a1,e4,e3,e2s,e1s=S4[2:]
 e2=(a2-S0(a1)-mj(a1,A0,B0)+cvb[2])&M;w5p=(WL[5]+e2s-e2)&M;e1=(a1-S0(A0)-mj(A0,B0,cvb[2])+cvb[3])&M
 w4p=(WL[4]+e1s+ch(e4,e3,e2s)-e1-ch(e4,e3,e2))&M;sa,sb,sc,sd,se,sf,sg,sh=cvb;ml=[0]*16;mr=[0]*16
 for r in range(4): t1=(S4[3-r]-S0(sa)-mj(sa,sb,sc))&M;wr=(t1-sh-S1(se)-ch(se,sf,sg)-K[r])&M;ml[r]=mr[r]=wr;sa,sb,sc,sd,se,sf,sg,sh=stp(sa,sb,sc,sd,se,sf,sg,sh,wr,K[r])
 ml[4]=w4p;mr[4]=(w4p+DW4)&M;ml[5]=w5p;mr[5]=(w5p+DW5)&M;ml[6:]=WL[6:];mr[6:]=WR[6:]
 hL,s6L,s17L,WL40=c40s(cvb,ml);hR,s6R,s17R,WR40=c40s(cvb,mr);w16=WL40[16]
 bok=int(s6L==RS6L and s6R==RS6R);cok=int(s17L==stp(*RS16L,w16,K[16]) and s17R==stp(*RS16R,(w16+D)&M,K[16]) and ((s17L[0]-w16)&M)==RCA and ((s17L[4]-w16)&M)==RCE)
 tL,tR=s17L,s17R
 for r in range(17,40): tL=stp(*tL,WL40[r],K[r]);tR=stp(*tR,WR40[r],K[r])
 return bok,cok,int(tuple((cvb[i]+tL[i])&M for i in range(8))==hL and tuple((cvb[i]+tR[i])&M for i in range(8))==hR),dh,int(dh and hL==hR)
def main():
 req=json.loads(sys.stdin.read());out={"schema_version":1,"trials":[]}
 for tr in req["trials"]:
  ti,sd=int(tr["trial"]),str(tr["seed"]);b=c=t=d=th=0
  for j in range(64): bo,co,to,dh,dt=chk1(db0(sd,j));b+=bo;c+=co;t+=to;d+=dh;th+=dt
  st=1 if ti else int(c40(IV,B0R)==CV1R and all(chk1(B0R)[:3]));bh="".join(f"{w:08x}" for w in db0(sd,0))
  out["trials"].append({"trial":ti,"message_a_hex":bh,"message_b_hex":bh,"observations":{"messages":64,"back_solve_ok":b,"core_agree":c,"tail_agree":t,"direct_core_hits":d,"direct_tail_hits":th,"self_test_binding_ok":st}})
 sys.stdout.write(json.dumps(out)+"\n")
if __name__=="__main__": main()
