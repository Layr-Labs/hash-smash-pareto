"""R42 dW[7]==0 M=101 (CORE_BANK=128, B=128 C=5 O=20, 660 slots) live-slot & bucket-pack guard."""
import hashlib as H,json,struct as S,sys
M=101;B=128;C=5;O=20;SL=660
def rt(sb,ti):
 K=90 if ti==0 else 1+(ti%(M-1));cnt=[0]*B;ovf=0;lv=0;orig={};dh=0;nd=64
 for ci in range(K):
  bk=int.from_bytes(H.sha256(sb+b"ls96"+S.pack(">QI",ti,ci)).digest()[:2],"big")&(B-1)
  if cnt[bk]<C:sl=bk*C+cnt[bk];cnt[bk]+=1
  elif ovf<O:sl=B*C+ovf;ovf+=1
  else:continue
  lv|=1<<sl;orig[sl]=ci
 for j in range(nd):
  hm=int.from_bytes(H.sha256(sb+b"dr96"+S.pack(">QI",ti,j)).digest()[:83],"big")&((1<<SL)-1);ca=hm&lv
  while ca:
   lb=ca&-ca;sl=lb.bit_length()-1;ca^=lb
   if sl not in orig or orig[sl]>=K:dh+=1
 return{"k_retained":K,"slots_packed":len(orig),"ovf_used":ovf,"dummy_slot_hits":dh,"live_guard_ok":int(dh==0 and len(orig)==min(K,SL)),"complete":int(dh==0)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
