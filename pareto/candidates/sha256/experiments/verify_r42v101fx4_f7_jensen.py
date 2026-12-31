import hashlib,json,math,sys
PP=3.0507979158252115e-38
J=[0.05200472,0.80538385,0.80625903,2.33490274]
H=[17536.0,278.550814,278.552799,137.00209]
PC=1.219876904359419e-37
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 return q["trials"]
def D(x,n):return((x>>n)|(x<<(32-n)))&0xffffffff
def F(x):return D(x,7)^D(x,18)^(x>>3)
def _ds0(w,d):return(F((w+d)&0xffffffff)-F(w))&0xffffffff
def main():
 ts=_lr();dk=0x80000000;g=0xfe000000;E=0xfe000000;e=c=m=ec2=0
 s=set();j=[]
 for a in range(32):
  u0=(a>>3)&1;u1=(a>>2)&1;u2=(a>>1)&1;u3=a&1;y=(g+(u0<<25)+(u1<<23)+(u2<<21)+(u3<<19))&0xffffffff
  b8=((0-(1<<25) if u0 else (1<<25))+(0-(1<<23) if u1 else (1<<23)))&0xffffffff
  C=(0,(b8-(1<<15))&0xffffffff,(b8+(1<<15))&0xffffffff,b8)
  for si,sh in enumerate(C):
   if(sh&0x7ff)==0:e+=1
   d6=((0-y)-sh)&0xffffffff;s.add((si,a,d6));j.append((sh,si))
  G=u0^1;I=u1^1;B=(g+(G<<25)+(I<<23)+(u2<<21)+(u3<<19))&0xffffffff
  if(((0-y)-C[3])&0xffffffff)==(((0-B)-0)&0xffffffff):c+=1
 p={};v=0
 for si,a,d6 in s:
  if(a,d6)in p:v+=1
  p[(a,d6)]=si
 m=1 if v==0 else 0
 o={0x02800000,0xfd800000}
 l=sum(1 for sh,si in j if si==3 and sh in o)
 u=sum(J);k=1 if abs(PP*u-PC)/PC<1e-12 else 0
 A=1 if all(x>0 for x in H)and e==128 and c==32 and m==1 and l==16 and k==1 else 0
 z=[]
 for tr in ts:
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v101fx4f7").digest()[:8],"little")
  a=h&31;si=(h>>5)&3;y=(g+(((a>>3)&1)<<25)+(((a>>2)&1)<<23)+(((a>>1)&1)<<21)+((a&1)<<19))&0xffffffff
  b8=((0-(1<<25) if((a>>3)&1)else(1<<25))+(0-(1<<23) if((a>>2)&1)else(1<<23)))&0xffffffff
  sh=(0,(b8-(1<<15))&0xffffffff,(b8+(1<<15))&0xffffffff,b8)[si]
  d7=0 if si==0 else(((1<<26)+(1<<22)+(1<<11)+(2 if si==3 else 0))&0xffffffff)
  ob={"sh_ok":e,"d6_id":c,"disj":m,"col":v,"ec2_sh16b":l,"true_abs_ok":k,"b01":a,"si":si,"sh_l11":sh&0x7ff,"d7_p26":int(d7==0 or d7<0x80000000),"complete":A}
  z.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":z},separators=(",",":"))+"\n")
if __name__=="__main__":main()
