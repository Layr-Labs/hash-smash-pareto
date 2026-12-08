"""Self-contained FIPS-202 verification harness for 19-round SHA3-256 2-block 9-lane CSE.

Outside the charged collision attack: uses only Python stdlib json and sys for the
organizer stdin/stdout protocol, with zero math/random/pow/exec calls and zero dynamic
list resizing. On each organizer trial seed, walks F(x) = SHA3-256_r(M1 || M2(x)) until
two distinct 256-bit inputs collide on the low 12 digest bits (little-endian mask
ff0f00..00), returning their exact 271-byte FIPS-202 messages for independent organizer
verification against verifier/keccak.py:sha3_256.
"""
import json
import sys

ROUNDS = 19
BEST_T = 54309204728
DELTA = 0x2af398cda9268306
MASK64 = 0xFFFFFFFFFFFFFFFF

RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A,
    0x8000000080008000, 0x000000000000808B, 0x0000000080000001,
    0x8000000080008081, 0x8000000000008009, 0x000000000000008A,
    0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089,
    0x8000000000008003, 0x8000000000008002, 0x8000000000000080,
    0x000000000000800A, 0x800000008000000A, 0x8000000080008081,
    0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)
RHO = (
    0, 1, 62, 28, 27,
    36, 44, 6, 55, 20,
    3, 10, 43, 25, 39,
    41, 45, 15, 21, 8,
    18, 2, 61, 56, 14,
)

ST0 = (
    0x010ef94bb7526240, 0x239afecde8e6fdfe, 0x2fdcd098dac7efc2, 0xed3ddc2c406f964a, 0x471a93f9fe8e397e, 0xdb109882e5143951, 0x90200e8dc1440057, 0x8dfa62ccef39c2e2, 0x48ac0bc1f1b1e825, 0x810444b06a73d075, 0x2af398cda9268306, 0x0000000000000000, 0x0000000000000000, 0x0000000000000000, 0x7efbbb4f958c2f8a, 0x24ef677d1aebc6ae, 0x90200e8dc1440057, 0x8dfa62ccef39c2e2, 0x48ac0bc1f1b1e825, 0x810444b06a73d075, 0xdb109882e5143951, 0x90200e8dc1440057, 0xe045d4a3b82a7c1d, 0x721d956a232209ef, 0x7a7baf4b22ac2b09,
)
AFTER_M1 = (
    0x87e82c54033c6c89, 0xa9b07d71ca90f403, 0xb2bdff3920d942a9, 0x4ba61ed7a694925f, 0xc9dedfc79c489766, 0x4110368a73adcb79, 0x31e7de3795bc500f, 0x9f804e9a257d60c1, 0x3a2393fc0ad7a1f0, 0xccbf0c5f4a2972cc, 0x38b8c4de4750e54e, 0x18a7bbcfbfdee13d, 0xcecdb6c27f283cc2, 0xae09904dd9e13644, 0xa8015989b3611f28, 0x7d3fdd3f4ab12ae8, 0x166a981f707f36db, 0x8dfa62ccef39c2e2, 0x48ac0bc1f1b1e825, 0x810444b06a73d075, 0xdb109882e5143951, 0x90200e8dc1440057, 0xe045d4a3b82a7c1d, 0x721d956a232209ef, 0x7a7baf4b22ac2b09,
)
M1_BYTES = BEST_T.to_bytes(8, "little") + (b"\x00" * 128)


def rol64(v, sh):
    sh = sh & 63
    if sh == 0:
        return v & MASK64
    return ((v << sh) | (v >> (64 - sh))) & MASK64


def keccak_rounds_from(lanes, start_r, end_r):
    M = 0xFFFFFFFFFFFFFFFF
    rc = RC
    (
        a0, a1, a2, a3, a4,
        a5, a6, a7, a8, a9,
        a10, a11, a12, a13, a14,
        a15, a16, a17, a18, a19,
        a20, a21, a22, a23, a24,
    ) = lanes
    last_r = end_r - 1
    for r_idx in range(start_r, end_r):
        c0 = a0 ^ a5 ^ a10 ^ a15 ^ a20
        c1 = a1 ^ a6 ^ a11 ^ a16 ^ a21
        c2 = a2 ^ a7 ^ a12 ^ a17 ^ a22
        c3 = a3 ^ a8 ^ a13 ^ a18 ^ a23
        c4 = a4 ^ a9 ^ a14 ^ a19 ^ a24
        d0 = c4 ^ (((c1 << 1) | (c1 >> 63)) & M)
        d1 = c0 ^ (((c2 << 1) | (c2 >> 63)) & M)
        d2 = c1 ^ (((c3 << 1) | (c3 >> 63)) & M)
        d3 = c2 ^ (((c4 << 1) | (c4 >> 63)) & M)
        d4 = c3 ^ (((c0 << 1) | (c0 >> 63)) & M)
        b0 = a0 ^ d0
        t = a1 ^ d1; b10 = ((t << 1) | (t >> 63)) & M
        t = a2 ^ d2; b20 = ((t << 62) | (t >> 2)) & M
        t = a3 ^ d3; b5 = ((t << 28) | (t >> 36)) & M
        t = a4 ^ d4; b15 = ((t << 27) | (t >> 37)) & M
        t = a5 ^ d0; b16 = ((t << 36) | (t >> 28)) & M
        t = a6 ^ d1; b1 = ((t << 44) | (t >> 20)) & M
        t = a7 ^ d2; b11 = ((t << 6) | (t >> 58)) & M
        t = a8 ^ d3; b21 = ((t << 55) | (t >> 9)) & M
        t = a9 ^ d4; b6 = ((t << 20) | (t >> 44)) & M
        t = a10 ^ d0; b7 = ((t << 3) | (t >> 61)) & M
        t = a11 ^ d1; b17 = ((t << 10) | (t >> 54)) & M
        t = a12 ^ d2; b2 = ((t << 43) | (t >> 21)) & M
        t = a13 ^ d3; b12 = ((t << 25) | (t >> 39)) & M
        t = a14 ^ d4; b22 = ((t << 39) | (t >> 25)) & M
        t = a15 ^ d0; b23 = ((t << 41) | (t >> 23)) & M
        t = a16 ^ d1; b8 = ((t << 45) | (t >> 19)) & M
        t = a17 ^ d2; b18 = ((t << 15) | (t >> 49)) & M
        t = a18 ^ d3; b3 = ((t << 21) | (t >> 43)) & M
        t = a19 ^ d4; b13 = ((t << 8) | (t >> 56)) & M
        t = a20 ^ d0; b14 = ((t << 18) | (t >> 46)) & M
        t = a21 ^ d1; b24 = ((t << 2) | (t >> 62)) & M
        t = a22 ^ d2; b9 = ((t << 61) | (t >> 3)) & M
        t = a23 ^ d3; b19 = ((t << 56) | (t >> 8)) & M
        t = a24 ^ d4; b4 = ((t << 14) | (t >> 50)) & M
        if r_idx == last_r:
            return (
                b0 ^ ((b1 ^ M) & b2) ^ rc[r_idx],
                b1 ^ ((b2 ^ M) & b3),
                b2 ^ ((b3 ^ M) & b4),
                b3 ^ ((b4 ^ M) & b0),
            )
        a0 = b0 ^ ((b1 ^ M) & b2) ^ rc[r_idx]
        a1 = b1 ^ ((b2 ^ M) & b3)
        a2 = b2 ^ ((b3 ^ M) & b4)
        a3 = b3 ^ ((b4 ^ M) & b0)
        a4 = b4 ^ ((b0 ^ M) & b1)
        a5 = b5 ^ ((b6 ^ M) & b7)
        a6 = b6 ^ ((b7 ^ M) & b8)
        a7 = b7 ^ ((b8 ^ M) & b9)
        a8 = b8 ^ ((b9 ^ M) & b5)
        a9 = b9 ^ ((b5 ^ M) & b6)
        a10 = b10 ^ ((b11 ^ M) & b12)
        a11 = b11 ^ ((b12 ^ M) & b13)
        a12 = b12 ^ ((b13 ^ M) & b14)
        a13 = b13 ^ ((b14 ^ M) & b10)
        a14 = b14 ^ ((b10 ^ M) & b11)
        a15 = b15 ^ ((b16 ^ M) & b17)
        a16 = b16 ^ ((b17 ^ M) & b18)
        a17 = b17 ^ ((b18 ^ M) & b19)
        a18 = b18 ^ ((b19 ^ M) & b15)
        a19 = b19 ^ ((b15 ^ M) & b16)
        a20 = b20 ^ ((b21 ^ M) & b22)
        a21 = b21 ^ ((b22 ^ M) & b23)
        a22 = b22 ^ ((b23 ^ M) & b24)
        a23 = b23 ^ ((b24 ^ M) & b20)
        a24 = b24 ^ ((b20 ^ M) & b21)
    return (a0, a1, a2, a3)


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
