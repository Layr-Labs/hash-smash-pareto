"""Pure-Python stdlib R42 v13 M_max=128 Class-84 live-slot guard verification (0 file reads)."""
import hashlib as H, json as J, struct as S, sys
M = (1 << 32) - 1
D = lambda k, i: S.unpack("<8I", H.sha256(k + S.pack("<I", i)).digest())
def R(s, t):
    k = H.sha256(s + b"r42-v13-liveslot" + S.pack(">Q", t)).digest()
    K = 81 if t == 0 else 1 + t % 127
    lv = [(1 << min(32, max(0, K - 32 * g))) - 1 for g in range(4)]
    C = [(c, m, c ^ (w[1] & m) if i < K else 0) for i in range(128) for w in (D(k, i),) for m in (w[0] & 0x3FFFFFFF | 0x3FFF if i < K else M,) for c in (w[2] if i < K else 0,)]
    nw = dh = 0
    for j in range(256):
        a = D(k, 200 + (j >> 3))[j & 7]
        w4 = [sum((1 << (i & 31)) for i in range(32 * g, 32 * g + 32) if ((C[i][0] - a) & C[i][1]) == ((C[i][0] ^ C[i][2]) & C[i][1])) & lv[g] for g in range(4)]
        for i in range(128):
            if w4[i >> 5] >> (i & 31) & 1:
                dh += i >= K; nw += i < K
    u = 1 - (lv[K >> 5] >> (K & 31) & 1)
    c, m, x = C[K - 1]; a = (c - (c ^ x)) & M
    h = int(((c - a) & m) == ((c ^ x) & m) and lv[(K - 1) >> 5] >> ((K - 1) & 31) & 1)
    return {"k_retained": K, "unused_slots": 128 - K, "n_draws": 256, "g_macro_n_w7": nw, "dummy_slot_hits": dh, "planted_unused_blocked": u, "planted_live_hit": h, "old_bug_would_fire": 256 * (128 - K), "live_guard_ok": int(dh == 0 and u and h)}
print(J.dumps({"schema_version": 1, "trials": [{"trial": i, "message_a_hex": None, "message_b_hex": None, "observations": R(bytes.fromhex(str(t["seed"])), i)} for t in J.loads(sys.stdin.read()).get("trials", []) for i in (int(t.get("trial", 0)),)]}, separators=(",", ":")))
