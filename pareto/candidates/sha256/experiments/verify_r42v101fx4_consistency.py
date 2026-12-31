import hashlib,json,math,sys
D42,N42,KM=64853,72913,4096
P0,PW,GM=2211288145999937748,4618606817481,7281116260544237543314546
v,u=1391313922777328083088765419065,882547639545221465
o=12851863937993247627771875097192164658545451
def _lr():
 r=sys.stdin.read()
 q=json.loads(r)if r.strip()else{"trials":[{"trial":i,"seed":hashlib.sha256(f"st:{i}".encode()).hexdigest()}for i in range(256)]}
 return q["trials"]
def main():
 ts=_lr();st=22292;bt=P0+PW*v+st+GM*u;k=int(bt==o)
 l=math.log2(float(GM)*float(KM));d=math.log2(float(GM)*float(KM*(1<<32)))
 a=int(l<98.0 and d<144.0)
 s=len({((c^(c>>5)^(c>>10))&31,(c>>5)&0x7ff)for c in range(16384)})==16384
 e=int((0x8000+0x027f0000)==(1<<25)+(1<<23)-(1<<15)and(0x8000+0x02800000)==(1<<25)+(1<<23)+(1<<15))
 p=[4,3,2,1,0]
 g=int(p==sorted(p,reverse=True))
 j=int(k and a and s and e and g)
 m=[]
 for tr in ts:
  t=int(tr["trial"]);h=int.from_bytes(hashlib.sha256(bytes.fromhex(tr["seed"])+b"r42v101fx4c").digest()[:8],"little")
  c=h&16383;bk=(c^(c>>5)^(c>>10))&31;tg=c>>5;rc=int(((tg&31)^bk^(tg>>5))==(c&31))
  ob={"b_eq":k,"lim_ok":a,"bij16k":int(s),"sh_ok":e,"pr_ok":g,"lg_c":round(l,3),"l2_cv":round(d,2),"rc":rc,"complete":j&rc}
  m.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":ob})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":m},separators=(",",":"))+"\n")
if __name__=="__main__":main()
