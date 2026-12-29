import hashlib, json, struct, sys

def lfsr4(x): return (x >> 1) | (((x ^ (x >> 1)) & 1) << 3)
def lfsr8(x): return (x >> 1) | ((((x ^ (x >> 2) ^ (x >> 3) ^ (x >> 4)) & 1)) << 7)
def lfsr12(x): return (x >> 1) | ((((x ^ (x >> 6) ^ (x >> 8) ^ (x >> 11)) & 1)) << 11)
def period(fn, lim):
    x = 1
    for i in range(1, lim + 2):
        x = fn(x)
        if x == 1: return i
    return -1

def main():
    p4, p8, p12 = period(lfsr4, 15), period(lfsr8, 255), period(lfsr12, 4095)
    ok_p = int(p4 == 15 and p8 == 255 and p12 == 4095)
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-H8" + struct.pack(">Q", ti)).digest()
        c0 = struct.unpack("<I", h[:4])[0]
        # Advance 8 live steps
        x4, x8, x12 = 1, 1, 1
        for _ in range(8): x4 = lfsr4(x4); x8 = lfsr8(x8); x12 = lfsr12(x12)
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"p4": p4, "p8": p8, "p12": p12, "nz_states": int(x4 > 0 and x8 > 0 and x12 > 0), "outer_mix": c0 & 0xFFFF, "complete": ok_p}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
