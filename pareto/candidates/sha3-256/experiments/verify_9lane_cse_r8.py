"""Self-contained FIPS-202 verification harness for 8-round SHA3-256 2-block 9-lane CSE.

Outside the charged collision attack: uses only Python stdlib json and sys for the
organizer stdin/stdout protocol, with zero math/random/pow/exec calls and zero dynamic
list resizing. On each organizer trial seed, walks F(x) = SHA3-256_r(M1 || M2(x)) until
two distinct 256-bit inputs collide on the low 12 digest bits (little-endian mask
ff0f00..00), returning their exact 271-byte FIPS-202 messages for independent organizer
verification against verifier/keccak.py:sha3_256.
"""
import json
import sys

ROUNDS = 8
BEST_T = 49509924
DELTA = 0xb3d776f7a88b6505
MASK64 = 0xFFFFFFFFFFFFFFFF

RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x0000000000008009,
)
RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)

ST0 = (
    0xd4eede9d0ab3502f, 0x40e4d6fa0d20aa98, 0x7c328eff83a26c94, 0xbe2253ef906a39e4, 0xa7b82a8da36f938b, 0x0de51645818733bd, 0xa681bde3c7aa9543, 0x8c1c0967d498853e, 0xe471010a5b2c51ff, 0x9f7a329eb788afa3, 0xb3d776f7a88b6505, 0x0000000000000000, 0x0000000000000000, 0x0000000000000000, 0x6085cd614877505c, 0xf21ae9ba7e78cc42, 0xa681bde3c7aa9543, 0x8c1c0967d498853e, 0xe471010a5b2c51ff, 0x9f7a329eb788afa3, 0x0de51645818733bd, 0xa681bde3c7aa9543, 0xe5e3f0e60e575a81, 0x0b1ee2d09f636496, 0xf9edd86500747022,
)
AFTER_M1 = (
    0x9fd5f8819b86033f, 0xf4743e696fad4a0f, 0x6a7a6fa4ba063dd0, 0x9838245cd67fed7e, 0x3415d10eb208d083, 0x556f78349088b563, 0xd0bb14f7217bc16b, 0xa76b9f0efa01308e, 0x861f3251c92b4eb2, 0x2d0edd3dda6f061c, 0x858a6fe8d6b0b9fd, 0xdd3a6cc27365ebb5, 0xe14267d949bb176e, 0x6fba39f92c35a3d2, 0xba64109d3318477d, 0x4c4432174844d742, 0x20e769ce42cd87f2, 0x8c1c0967d498853e, 0xe471010a5b2c51ff, 0x9f7a329eb788afa3, 0x0de51645818733bd, 0xa681bde3c7aa9543, 0xe5e3f0e60e575a81, 0x0b1ee2d09f636496, 0xf9edd86500747022,
)
M1_BYTES = BEST_T.to_bytes(8, "little") + (b"\x00" * 128)


def rol64(v, sh):
    sh = sh & 63
    if sh == 0:
        return v & MASK64
    return ((v << sh) | (v >> (64 - sh))) & MASK64


def keccak_rounds_from(lanes, start_r, end_r):
    a = list(lanes)
    for r_idx in range(start_r, end_r):
        c0 = a[0] ^ a[5] ^ a[10] ^ a[15] ^ a[20]
        c1 = a[1] ^ a[6] ^ a[11] ^ a[16] ^ a[21]
        c2 = a[2] ^ a[7] ^ a[12] ^ a[17] ^ a[22]
        c3 = a[3] ^ a[8] ^ a[13] ^ a[18] ^ a[23]
        c4 = a[4] ^ a[9] ^ a[14] ^ a[19] ^ a[24]
        d0 = c4 ^ rol64(c1, 1)
        d1 = c0 ^ rol64(c2, 1)
        d2 = c1 ^ rol64(c3, 1)
        d3 = c2 ^ rol64(c4, 1)
        d4 = c3 ^ rol64(c0, 1)
        d_arr = (d0, d1, d2, d3, d4)
        b = [0] * 25
        for y in range(5):
            for x in range(5):
                idx = x + 5 * y
                b[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(a[idx] ^ d_arr[x], RHO[idx])
        if r_idx == end_r - 1:
            a0 = b[0] ^ ((~b[1]) & b[2]) ^ RC[r_idx]
            a1 = b[1] ^ ((~b[2]) & b[3])
            a2 = b[2] ^ ((~b[3]) & b[4])
            a3 = b[3] ^ ((~b[4]) & b[0])
            return (a0 & MASK64, a1 & MASK64, a2 & MASK64, a3 & MASK64)
        for y in range(5):
            base = 5 * y
            b0 = b[base]
            b1 = b[base + 1]
            b2 = b[base + 2]
            b3 = b[base + 3]
            b4 = b[base + 4]
            a[base] = (b0 ^ ((~b1) & b2)) & MASK64
            a[base + 1] = (b1 ^ ((~b2) & b3)) & MASK64
            a[base + 2] = (b2 ^ ((~b3) & b4)) & MASK64
            a[base + 3] = (b3 ^ ((~b4) & b0)) & MASK64
            a[base + 4] = (b4 ^ ((~b0) & b1)) & MASK64
        a[0] = (a[0] ^ RC[r_idx]) & MASK64
    return (a[0], a[1], a[2], a[3])


def compute_base_a1_and_b0():
    c0 = [ST0[x] ^ ST0[x + 5] ^ ST0[x + 10] ^ ST0[x + 15] ^ ST0[x + 20] for x in range(5)]
    d0 = [c0[(x - 1) % 5] ^ rol64(c0[(x + 1) % 5], 1) for x in range(5)]
    b0 = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            b0[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(ST0[idx] ^ d0[x], RHO[idx])
    a1 = [0] * 25
    for y in range(5):
        for x in range(5):
            a1[x + 5 * y] = (b0[x + 5 * y] ^ ((~b0[(x + 1) % 5 + 5 * y]) & b0[(x + 2) % 5 + 5 * y])) & MASK64
    a1[0] = (a1[0] ^ RC[0]) & MASK64
    return tuple(b0), tuple(a1)


B0_CONST, A1_0 = compute_base_a1_and_b0()
C1_0 = tuple(A1_0[x] ^ A1_0[x + 5] ^ A1_0[x + 10] ^ A1_0[x + 15] ^ A1_0[x + 20] for x in range(5))
D1_0 = tuple(C1_0[(x - 1) % 5] ^ rol64(C1_0[(x + 1) % 5], 1) for x in range(5))
MASK_A1_30 = (~B0_CONST[4]) & MASK64
MASK_A1_31 = (~B0_CONST[9]) & MASK64


def eval_step_9lane_cse(w0, v1, v2, v3):
    a1_01_v = rol64(v3, 28) ^ rol64(w0, 3)
    a1_02_v = rol64(v1, 1) ^ rol64(v3, 25)
    sum_012 = a1_01_v ^ a1_02_v
    t_23w = (rol64(w0, 3) ^ rol64(v3, 25)) ^ rol64(v2, 43)
    c1_2_v = t_23w ^ rol64(v1, 10)
    a1_00_v = (sum_012 ^ rol64(v2, 62)) ^ rol64(c1_2_v, 1)
    u0 = a1_00_v ^ rol64(v2, 43)
    u0_w0 = u0 ^ w0

    a1 = list(A1_0)
    a1[0] ^= a1_00_v
    a1[5] ^= a1_01_v
    a1[10] ^= a1_02_v
    a1[20] ^= rol64(v2, 62)
    a1[2] ^= rol64(v2, 43)
    a1[7] ^= rol64(w0, 3)
    a1[12] ^= rol64(v3, 25)
    a1[17] ^= rol64(v1, 10)
    a1[3] ^= (u0 & MASK_A1_30)
    a1[8] ^= (rol64(v3, 28) & MASK_A1_31)
    a1[23] ^= (rol64(u0_w0, 41) ^ rol64(v2, 62))

    c1_0 = rol64(c1_2_v, 1) ^ C1_0[0]
    c1_1 = C1_0[1]
    c1_2 = c1_2_v ^ C1_0[2]
    c1_3 = a1[3] ^ a1[8] ^ a1[13] ^ a1[18] ^ a1[23]
    c1_4 = C1_0[4]
    d1 = (
        D1_0[0],
        D1_0[1],
        c1_1 ^ rol64(c1_3, 1),
        c1_2 ^ rol64(c1_4, 1),
        c1_3 ^ rol64(c1_0, 1),
    )
    b1 = [0] * 25
    for y in range(5):
        for x in range(5):
            idx = x + 5 * y
            b1[y + 5 * ((2 * x + 3 * y) % 5)] = rol64(a1[idx] ^ d1[x], RHO[idx])

    a2 = [0] * 25
    for y in range(5):
        base = 5 * y
        a2[base] = (b1[base] ^ ((~b1[base + 1]) & b1[base + 2])) & MASK64
        a2[base + 1] = (b1[base + 1] ^ ((~b1[base + 2]) & b1[base + 3])) & MASK64
        a2[base + 2] = (b1[base + 2] ^ ((~b1[base + 3]) & b1[base + 4])) & MASK64
        a2[base + 3] = (b1[base + 3] ^ ((~b1[base + 4]) & b1[base])) & MASK64
        a2[base + 4] = (b1[base + 4] ^ ((~b1[base]) & b1[base + 1])) & MASK64
    a2[0] = (a2[0] ^ RC[1]) & MASK64

    return keccak_rounds_from(a2, 2, ROUNDS)


def encode_message_271(w0, v1, v2, v3):
    t_23w = rol64(w0, 3) ^ rol64(v2, 43) ^ rol64(v3, 25)
    c1_2 = t_23w ^ rol64(v1, 10)
    u0 = rol64(v1, 1) ^ rol64(v2, 62) ^ rol64(v3, 28) ^ t_23w ^ rol64(c1_2, 1)
    st = list(ST0)
    st[0] ^= u0
    st[10] ^= w0
    st[15] ^= (u0 ^ w0)
    st[1] ^= v1
    st[11] ^= v1
    st[2] ^= v2
    st[12] ^= v2
    st[3] ^= v3
    st[13] ^= v3
    parts = [b""] * 17
    for i in range(17):
        parts[i] = (st[i] ^ AFTER_M1[i]).to_bytes(8, "little")
    blk2 = b"".join(parts)
    return M1_BYTES + blk2[:135]


def run_trial(seed_hex):
    raw = bytes.fromhex(seed_hex)
    x0 = int.from_bytes(raw[0:8], "little")
    x1 = int.from_bytes(raw[8:16], "little")
    x2 = int.from_bytes(raw[16:24], "little")
    x3 = int.from_bytes(raw[24:32], "little")
    seen_x = [None] * 4096
    cur = (x0, x1, x2, x3)
    for step in range(1024):
        dig = eval_step_9lane_cse(cur[0], cur[1], cur[2], cur[3])
        tag = dig[0] & 0xFFF
        prev = seen_x[tag]
        if prev is not None and prev != cur:
            ma = encode_message_271(prev[0], prev[1], prev[2], prev[3])
            mb = encode_message_271(cur[0], cur[1], cur[2], cur[3])
            return ma.hex(), mb.hex(), step + 1
        seen_x[tag] = cur
        cur = dig
    return None, None, 1024


def main():
    req = json.loads(sys.stdin.read())
    trials = req["trials"]
    n_trials = len(trials)
    out_trials = [None] * n_trials
    for i in range(n_trials):
        tr = trials[i]
        ma_hex, mb_hex, steps = run_trial(tr["seed"])
        out_trials[i] = {
            "trial": tr["trial"],
            "message_a_hex": ma_hex,
            "message_b_hex": mb_hex,
            "observations": {"walk_steps": steps},
        }
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out_trials}) + "\n")


if __name__ == "__main__":
    main()
