#!/usr/bin/env python3
"""Verify dual LFSR-10 (0x240), msb_one_hot, borrow_lt, and cached+replay stackless DFS."""
import json, sys

CAPS = [212992, 13312, 75776, 458752, 60474, 9216, 1280, 32]

def lfsr_step(x):
    return (x >> 1) ^ (0x240 if (x & 1) else 0)

def lfsr_period():
    x = 1
    for step in range(1, 2048):
        x = lfsr_step(x)
        if x == 1: return step
    return -1

def lfsr_max_ticks(blk_cap):
    blk = 0; x = 1; n = 0
    while True:
        n += 1
        x = lfsr_step(x)
        if x == 1:
            if blk >= blk_cap: return n
            blk += 1

def msb_one_hot(x):
    t = x
    t |= t >> 1; t |= t >> 2; t |= t >> 4; t |= t >> 8; t |= t >> 16
    return t ^ (t >> 1)

def borrow_lt(v, cap):
    if cap == 0: return False
    tz = (cap & -cap).bit_length() - 1
    b = ((v >> tz) ^ 1) & 1
    for i in range(tz + 1, 32):
        vi = (v >> i) & 1
        if (cap >> i) & 1: b = (1 ^ (vi & (b ^ 1))) & 1
        else:              b = ((vi ^ 1) & b) & 1
    return bool(b)

def step_carry(c_in, b, ab, rule):
    # Deterministic state-carrying predicate matching w2_stage3_check's carry-chain structure
    nxt_c = (c_in * 3 + (ab << 1) + ((rule >> (b & 7)) & 1) + (b & 1)) & 3
    ok = (not ((rule >> b) & 1)) or (((ab ^ c_in ^ (b & 1)) & 1) == 0)
    return ok, nxt_c

def ref_dfs(rule, bits):
    sols = []
    def rec(b, acc, c_in):
        if b == bits: sols.append((acc, c_in)); return
        for ab in (0, 1):
            ok, nc = step_carry(c_in, b, ab, rule)
            if ok: rec(b + 1, acc | (ab << b), nc)
    rec(0, 0, 0)
    return sols

def bm_dfs_cached_replay(rule, bits, nblk_cap=60474, rblk_cap=60474):
    sols = []
    cur = 0; bm = 0; bp = 1; b = 0; c_in = 0
    # 1-slot register cache matching w2_stage3_check (c_pos, c_a3, c_state)
    c_pos = 0; c_a3 = 0; c_st = 0; c_b = 0
    nlfsr = 1; nblk = 0; rlfsr = 1; rblk = 0
    bt_hits = 0; bt_misses = 0; rep_steps = 0; aborted = False
    while True:
        nlfsr = lfsr_step(nlfsr)
        if nlfsr == 1:
            if nblk >= nblk_cap: aborted = True; break
            nblk += 1
        hits = []
        for ab in (0, 1):
            ok, nc = step_carry(c_in, b, ab, rule)
            if ok: hits.append((ab, nc))
        if hits:
            if b == bits - 1:
                for ab, nc in hits: sols.append(((cur & (bp - 1)) | (ab << b), nc))
                hits = []
            else:
                if len(hits) == 2:
                    bm |= bp
                    c_pos = bp; c_a3 = cur; c_st = hits[1][1]; c_b = b + 1
                ab0, nc0 = hits[0]
                cur = (cur | bp) if ab0 else (cur & ~bp)
                c_in = nc0; b += 1; bp <<= 1
        if not hits:
            if not bm: break
            hi = msb_one_hot(bm); bm ^= hi
            if hi == c_pos:
                bt_hits += 1
                cur = (c_a3 & (hi - 1)) | hi
                c_in = c_st; b = c_b; bp = hi << 1; c_pos = 0
            else:
                bt_misses += 1
                cur = (cur & (hi - 1)) | hi
                # Bit-0 carry replay loop guarded by second LFSR-10 (rlfsr/rblk)
                kb = 0; kp = 1; c_in = 0
                while True:
                    rlfsr = lfsr_step(rlfsr)
                    if rlfsr == 1:
                        if rblk >= rblk_cap: aborted = True; break
                        rblk += 1
                    rep_steps += 1
                    a3k = 1 if kp == hi else (1 if (cur & kp) else 0)
                    _, c_in = step_carry(c_in, kb, a3k, rule)
                    kb += 1
                    if kp == hi: b = kb; bp = kp << 1; break
                    kp <<= 1
                if aborted: break
    return sols, bt_hits, bt_misses, rep_steps, aborted

def main():
    req = json.loads(sys.stdin.read())
    per = lfsr_period()
    assert per == 1023
    mx = lfsr_max_ticks(60474)
    assert mx == 61865925 and mx <= 61865984
    mx0 = lfsr_max_ticks(0)
    assert mx0 == 1023
    for x in range(1, 256):
        assert msb_one_hot(x) == (1 << (x.bit_length() - 1))
    s = 0x123456789abcdef1
    for _ in range(1024):
        s = (s * 6364136223846793005 + 1442695040888963407) & 0xffffffffffffffff
        v = (s >> 32) or 1
        assert msb_one_hot(v) == (1 << (v.bit_length() - 1))
    checked = 0
    for cap in CAPS:
        for d in (-5, -1, 0, 1, 5, 1023, -1023):
            v = (cap + d) & 0xffffffff
            assert borrow_lt(v, cap) == (v < cap)
            checked += 1
        for v in (0, 1, 0x7fffffff, 0xffffffff):
            assert borrow_lt(v, cap) == (v < cap)
            checked += 1
    tot_hits = 0; tot_misses = 0; tot_rep = 0
    rs = 0x9e3779b97f4a7c15
    for idx in range(64):
        rs = (rs * 6364136223846793005 + 1442695040888963407) & 0xffffffffffffffff
        rule = (rs >> 20) & 0xfff
        r_sols = sorted(ref_dfs(rule, 12))
        b_sols, bh, bm_m, rp, ab = bm_dfs_cached_replay(rule, 12)
        assert not ab and sorted(b_sols) == r_sols
        tot_hits += bh; tot_misses += bm_m; tot_rep += rp
    assert tot_hits > 0 and tot_misses > 0 and tot_rep > 0
    # Verify second LFSR-10 replay abort path fires cleanly at rblk_cap=0
    _, _, _, rp0, ab0 = bm_dfs_cached_replay(0x000, 12, nblk_cap=60474, rblk_cap=0)
    assert ab0 and rp0 == 1022
    obs = {
        "lfsr_period": per, "max_ticks": mx, "borrow_checks": checked,
        "dfs_trees_ok": 64, "bt_hits": tot_hits, "bt_misses": tot_misses,
        "replay_steps": tot_rep, "rep_abort_ticks": rp0,
    }
    out = {"schema_version": 1, "trials": [{"trial": t["trial"], "message_a_hex": None, "message_b_hex": None, "observations": obs} for t in req["trials"]]}
    sys.stdout.write(json.dumps(out, sort_keys=True, separators=(",", ":")) + "\n")

if __name__ == "__main__":
    main()
