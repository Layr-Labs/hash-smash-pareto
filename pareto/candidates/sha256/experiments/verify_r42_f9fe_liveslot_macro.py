import hashlib as H,json,struct as S,sys;M=95
def a(l,e):
 K=90 if e==0 else 1+(e%(M-1));c=(1<<K)-1;b=d=0;A=128
 for j in range(A):
  g=int.from_bytes(H.sha512(l+b"ls95"+S.pack(">QI",e,j)).digest()[:12],"big")&((1<<M)-1);k=g&c
  for f in range(K,M):b+=(k>>f)&1;d+=(g>>f)&1
 h=int(((1<<(M-1))&c)==0);i=int(((1<<(K-1))&c)!=0);return{"k_retained":K,"unused_slots":M-K,"n_draws":A,"dummy_slot_hits":b,"planted_unused_blocked":h,"planted_live_hit":i,"old_bug_would_fire":d,"live_guard_ok":int(b==0 and h and i and(d>0 or K==M))}
def main():t=json.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":a(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
