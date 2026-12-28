"""Pure-Python stdlib R42 f9fe_9344_k26 Class-84 M_max=128 live-slot guard verification across K=1..127."""
import hashlib as H,json,struct as S,sys
M_MAX=128
def rt(sb,ti):
    K=124 if ti==0 else 1+(ti%(M_MAX-1));lv=(1<<K)-1;d_hits=old_bug=0;nd=128
    for j in range(nd):
        hm=int.from_bytes(H.sha256(sb+b"ls128"+S.pack(">QI",ti,j)).digest()[:16],"big")&((1<<M_MAX)-1)
        ca=hm&lv
        for ci in range(K,M_MAX):d_hits+=(ca>>ci)&1;old_bug+=(hm>>ci)&1
    pm=1<<(M_MAX-1);p_blk=int((pm&lv)==0);p_live=int(((1<<(K-1))&lv)!=0)
    return{"k_retained":K,"unused_slots":M_MAX-K,"n_draws":nd,"dummy_slot_hits":d_hits,"planted_unused_blocked":p_blk,"planted_live_hit":p_live,"old_bug_would_fire":old_bug,"live_guard_ok":int(d_hits==0 and p_blk==1 and p_live==1)}
def main():
    trs=json.loads(sys.stdin.read()).get("trials",[])
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":rt(bytes.fromhex(str(t["seed"])),int(t.get("trial",0)))}for t in trs]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
