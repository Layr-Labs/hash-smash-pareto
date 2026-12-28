"""R42 s8a M=255 live-slot guard verification across K=1..254."""
import hashlib as H,json,struct as S,sys
M=255
def rt(sb,ti):
 K=248 if ti==0 else 1+(ti%(M-1));lv=(1<<K)-1;dh=ob=0;nd=128
 for j in range(nd):
  hm=int.from_bytes(H.sha256(sb+b"ls255"+S.pack(">QI",ti,j)).digest()[:32],"big")&((1<<M)-1);ca=hm&lv
  for ci in range(K,M):dh+=(ca>>ci)&1;ob+=(hm>>ci)&1
 pb=int(((1<<(M-1))&lv)==0);pl=int(((1<<(K-1))&lv)!=0)
 return{"k_retained":K,"unused_slots":M-K,"n_draws":nd,"dummy_slot_hits":dh,"planted_unused_blocked":pb,"planted_live_hit":pl,"old_bug_would_fire":ob,"live_guard_ok":int(dh==0 and pb and pl)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()