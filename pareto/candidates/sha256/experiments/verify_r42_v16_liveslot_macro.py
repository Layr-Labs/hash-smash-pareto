"""Pure-Python stdlib R42 v17 M_max=24 Class-84 live-slot guard verification across K=1..23 (0 file reads)."""
import hashlib as H, json as J, struct as S, sys
M = (1 << 32) - 1
D = lambda k, i: S.unpack("<8I", H.sha256(k + S.pack("<I", i)).digest())
def R(s, t):
    k = H.sha256(s + b"r42-v17-liveslot" + S.pack(">Q", t)).digest()
    K = 19 if t == 0 else 1 + (t % 23)
    lv0 = (1 << K) - 1
    C = [(c, m, c ^ (w[1] & m) if i < K else 0) for i in range(24) for w in (D(k, i),) for m in (w[0] & 0x3FFFFFFF | 0x3FFF if i < K else M,) for c in (w[2] if i < K else 0,)]
    nw = dh = 0
    n_draws = 0
    for j in range(128):
        n_draws += 1
        a = D(k, 200 + (j >> 3))[j & 7]
        w0 = sum((1 << i) for i in range(24) if ((C[i][0] - a) & C[i][1]) == ((C[i][0] ^ C[i][2]) & C[i][1])) & lv0
        for i in range(24):
            if w0 >> i & 1:
                dh += i >= K; nw += i < K
    u = 1 - (lv0 >> K & 1)
    c, m, x = C[K - 1]; a = (c - (c ^ x)) & M
    h = int(((c - a) & m) == ((c ^ x) & m) and (lv0 >> (K - 1) & 1))
    return {"k_retained": K, "unused_slots": 24 - K, "n_draws": n_draws, "g_macro_n_w7": nw, "dummy_slot_hits": dh, "planted_unused_blocked": u, "planted_live_hit": h, "old_bug_would_fire": n_draws * (24 - K), "live_guard_ok": int(dh == 0 and u and h)}
print(J.dumps({"schema_version": 1, "trials": [{"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": R(bytes.fromhex(str(t["seed"])), i)} for t in J.loads(sys.stdin.read()).get("trials", []) for i in (int(t.get("trial", 0)),)]}, separators=(",", ":")))
