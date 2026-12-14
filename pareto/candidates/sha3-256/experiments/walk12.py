"""Self-contained benchmark message map with the zero first block and all-ones targets."""
def encode(x: int) -> bytes:
    if not 0 <= x < 1 << 256:
        raise ValueError("expected 256-bit integer")
    mask = (1 << 64) - 1
    def left(t, distance):
        distance %= 64
        return ((t << distance) | (t >> (64 - distance))) & mask

    initial = (
        0x4089b1d2ef5d3a26, 0x8409f6c9be239ecb, 0x12657d5a4568ead5,
        0x4d9f3e32387e66d3, 0x3be7f6680bb1c847, 0x61ed7fb0ce6ca6af,
        0x3671348a3fbd6487, 0x81e9f633f01dcf03, 0xab5eefa38e5546d9,
        0x8298d4e430062494, 0x3229e84a8e1704c2, 0x56f221867a1b3140,
        0xdb7043cf08757bb2, 0x52de6de69935b888, 0x98a1c2d38194eda1,
        0x9af85d4549fb53c7, 0x667e09de6b59e740,
    )
    delta = (
        0x8845250402bc29fd, 0xe05eccd646c387a0, 0xc751eba520041f93,
        0xc992ae9b4470f79e, 0xbc7c9755f70e95ab,
    )
    rho = (0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25, 39, 41, 45)
    b = [0] * 25
    for j in range(3):
        b[2 + 5*j] = (x >> (64*j)) & mask
    for j, slot in enumerate((1, 6, 11, 16, 21, 8, 23)):
        b[slot] = left((x >> (192 + 8*j)) & 255, 58)
    b[17] = (x >> 248) << 6
    b[0] = left(b[7], -3) ^ left(b[16], -36) ^ left(b[23], -41) ^ 0x626d2c211ff6a6ce
    b[5] = left(b[12], 3) ^ left(b[21], -27) ^ 0xe5f92fb87358d8dc
    b[20] = left(b[2], -45) ^ left(b[11], -8) ^ 0x216cc5529f18cb68
    t = b[2] ^ b[7] ^ b[12]
    h = (b[8] & 0xa7fffffffffffffc) ^ (b[23] & 0xc3fffffffffffffe)
    rhs = (b[0] ^ b[5] ^ b[20] ^ left(t, -12) ^ left(h, -12)
           ^ left(b[1], -43) ^ left(b[8], -44) ^ left(b[6], 7)
           ^ 0x6cdf27d57be72606)
    for z in range(2, 58):
        bit = ((rhs >> z) ^ (b[17] >> ((z+9) % 64))) & 1
        b[17] |= bit << ((z+12) % 64)
    b[22] = t ^ b[17] ^ h ^ 0xdb501df2aae6c4c5
    b[10] = left(b[17], -9) ^ left(b[1], -43) ^ left(b[8], -44) ^ 0x70ac5a99fbe11f57
    b[15] = left(b[22], -12) ^ left(b[6], 7) ^ 0x74812a400a35ac06
    out = bytearray(136)
    for i in range(17):
        y, j = divmod(i, 5)
        slot = y + 5*((2*j + 3*y) % 5)
        lane = initial[i] ^ delta[j] ^ left(b[slot], -rho[i])
        out.extend(lane.to_bytes(8, "little"))
    if out[-1] != 0x86:
        raise AssertionError("bad padding")
    return bytes(out[:-1])

# Independent, ordinary prefix-12 sponge computation. Uses the entire rate input.
import json
import sys
import struct

MASK = (1 << 64) - 1
RC = (1,0x8082,0x800000000000808a,0x8000000080008000,0x808b,
      0x80000001,0x8000000080008081,0x8000000000008009,
      0x8a,0x88,0x80008009,0x8000000a)
RHO = (0,1,62,28,27,36,44,6,55,20,3,10,43,25,39,41,45,15,21,8,18,2,61,56,14)
ROUTES = [(i,i%5,i//5+5*((2*(i%5)+3*(i//5))%5),RHO[i]) for i in range(25)]

def permute(a):
    b=[0]*25
    for round_constant in RC:
        p=[a[i]^a[i+5]^a[i+10]^a[i+15]^a[i+20] for i in range(5)]
        d=[p[i-1]^(((p[(i+1)%5]<<1)&MASK)|(p[(i+1)%5]>>63)) for i in range(5)]
        for i,x,j,n in ROUTES:
            v=a[i]^d[x]
            b[j]=((v<<n)|(v>>(64-n)))&MASK
        for j in range(0,25,5):
            w,x,y,z,t=b[j:j+5]
            a[j]=w^(~x&y)
            a[j+1]=x^(~y&z)
            a[j+2]=y^(~z&t)
            a[j+3]=z^(~t&w)
            a[j+4]=t^(~w&x)
        a[0]^=round_constant
    return a

FIRST=permute([0]*25)
def digest(m):
    assert len(m)==271 and m[:136]==bytes(136)
    a=FIRST.copy()
    for i,w in enumerate(struct.unpack('<17Q',m[136:]+b'\x86')):
        a[i]^=w
    # Invert the input selection using the actual post-absorption theta.
    p=[a[i]^a[i+5]^a[i+10]^a[i+15]^a[i+20] for i in range(5)]
    b=[0]*25
    for i,x,j,n in ROUTES:
        v=a[i]^p[x-1]^(((p[(x+1)%5]<<1)&MASK)|(p[(x+1)%5]>>63))
        b[j]=((v<<n)|(v>>(64-n)))&MASK
    got=b[2]|(b[7]<<64)|(b[12]<<128)|(((b[17]>>6)&255)<<248)
    for j,slot in enumerate((1,6,11,16,21,8,23)):
        got|=(((b[slot]>>58)|(b[slot]<<6))&255)<<(192+8*j)
    out=permute(a)
    return got, sum(out[i]<<(64*i) for i in range(4))

def trial(t):
    state=int(t['seed'],16)
    seen={}
    for it in range(1,97):
        m=encode(state)
        got,next_state=digest(m)
        assert got==state
        state=next_state
        key=state&4095
        if key in seen:
            other=seen[key]
            break
        if it==1: other=m
        seen[key]=m
    if other==m:
        return dict(trial=t['trial'],message_a_hex=None,message_b_hex=None)
    return dict(trial=t['trial'],message_a_hex=other.hex(),message_b_hex=m.hex(),
                observations={'outputs':it})

request=json.load(sys.stdin)
print(json.dumps({'schema_version':1,'trials':[trial(t) for t in request['trials']]},
                 separators=(',',':')))
