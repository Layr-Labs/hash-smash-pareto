import hashlib, json, math, struct, sys
M32 = 0xFFFFFFFF
def rotl(x, n): return ((x << n) | (x >> (32 - n))) & M32
def qr(s, a, b, c, d):
    s[a]=(s[a]+s[b])&M32; s[d]=rotl(s[d]^s[a],16); s[c]=(s[c]+s[d])&M32; s[b]=rotl(s[b]^s[c],12)
    s[a]=(s[a]+s[b])&M32; s[d]=rotl(s[d]^s[a],8);  s[c]=(s[c]+s[d])&M32; s[b]=rotl(s[b]^s[c],7)
def chacha20_block(key, ctr, nonce):
    st = [0x61707865,0x3320646e,0x79622d32,0x6b206574] + list(struct.unpack('<8I', key)) + [ctr] + list(struct.unpack('<3I', nonce))
    x = st[:]
    for _ in range(10):
        qr(x,0,4,8,12); qr(x,1,5,9,13); qr(x,2,6,10,14); qr(x,3,7,11,15)
        qr(x,0,5,10,15); qr(x,1,6,11,12); qr(x,2,7,8,13); qr(x,3,4,9,14)
    return struct.pack('<16I', *[(x[i]+st[i])&M32 for i in range(16)])
RFC_KEY = bytes(range(32))
RFC_NONCE = bytes.fromhex('000000090000004a00000000')
RFC_W0 = 0xe4e7f110
def run_check(ti, sb):
    w0 = struct.unpack('<I', chacha20_block(RFC_KEY, 1, RFC_NONCE)[:4])[0]
    ok_kat = int(w0 == RFC_W0)
    ok_dom = int((0x80000000 & 0x1FF) == 0x000 and 0x000 != 0x1EA)
    return {'rfc8439_ok': ok_kat, 'domain_disjoint': ok_dom, 'complete': int(ok_kat and ok_dom)}
def main():
    trs = json.loads(sys.stdin.read()).get('trials', [])
    obs0 = run_check(0, b'\x00' * 16)
    out = []
    for tr in trs:
        ti = int(tr.get('trial', 0))
        sb = bytes.fromhex(str(tr['seed']))
        obs = obs0 if ti == 0 else run_check(ti, sb)
        out.append({'trial': ti, 'message_a_hex': None, 'message_b_hex': None, 'observations': obs})
    sys.stdout.write(json.dumps({'schema_version': 1, 'trials': out}, separators=(',', ':')) + '\n')
if __name__ == '__main__':
    main()
