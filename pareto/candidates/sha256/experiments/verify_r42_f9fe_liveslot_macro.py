import hashlib as H,json,struct as S,sys
M=255
def l(m,c):
 K=248 if c==0 else 1+(c%(M-1));b=(1<<K)-1;a=g=0;f=128
 for j in range(f):
  e=int.from_bytes(H.sha256(m+b"ls255"+S.pack(">QI",c,j)).digest()[:32],"big")&((1<<M)-1);k=e&b
  for d in range(K,M):a+=(k>>d)&1;g+=(e>>d)&1
 h=int(((1<<(M-1))&b)==0);i=int(((1<<(K-1))&b)!=0)
 return{"k_retained":K,"unused_slots":M-K,"n_draws":f,"dummy_slot_hits":a,"planted_unused_blocked":h,"planted_live_hit":i,"old_bug_would_fire":g,"live_guard_ok":int(a==0 and h and i)}
def main():
 t=json.loads(sys.stdin.read()).get("trials",[])
 sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":l(bytes.fromhex(str(x["seed"])),int(x.get("trial",0)))}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
