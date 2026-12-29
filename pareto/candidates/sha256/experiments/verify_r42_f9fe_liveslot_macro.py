import hashlib as H,json,struct as S,sys;M=255
def a(l,d):
 K=248 if d==0 else 1+(d%(M-1));c=(1<<K)-1;b=g=0;A=128
 for j in range(A):
  f=int.from_bytes(H.sha256(l+b"ls255"+S.pack(">QI",d,j)).digest()[:32],"big")&((1<<M)-1);k=f&c
  for e in range(K,M):b+=(k>>e)&1;g+=(f>>e)&1
 h=int(((1<<(M-1))&c)==0);i=int(((1<<(K-1))&c)!=0);return{"k_retained":K,"unused_slots":M-K,"n_draws":A,"dummy_slot_hits":b,"planted_unused_blocked":h,"planted_live_hit":i,"old_bug_would_fire":g,"live_guard_ok":int(b==0 and h and i)}
def main():t=json.loads(sys.stdin.read()).get("trials",[]);sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":a(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
