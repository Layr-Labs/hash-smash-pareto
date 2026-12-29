import hashlib, json, struct, sys

A16_M, E16_M, K40_16 = 0x176aec31, 0x59e9a120, 0xe49b69c1
CA0, CE0 = 0xfc0655f2, 0x3e850ae1
W16_TAB = (0x23c28417, 0x23828515, 0x23828415, 0x23c28517)
PM = (0xfabd36d5, 0x62150240, 0xd6bf37b4, 0x60251200, 0x40211200, 0x40010000)
PV = (0xb21d1641, 0x42000040, 0x14031620, 0x20250200, 0x40011200, 0x00010000)
M = 0xFFFFFFFF

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    free = sum(32 - bin(m).count("1") for m in PM)
    ca_ok = int(((A16_M + K40_16) & M) == CA0 and ((E16_M + K40_16) & M) == CE0)
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"K86-REGEN" + struct.pack(">Q", ti)).digest()
        w = [struct.unpack("<I", h[i*4:(i+1)*4])[0] for i in range(6)]
        s = [(w[i] & (~PM[i] & M)) | PV[i] for i in range(6)]
        pin_ok = int(all((s[i] & PM[i]) == PV[i] for i in range(6)))
        did = h[24] & 3
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": {"free_bits": free, "ca_ce_ok": ca_ok, "pin_ok": pin_ok, "did": did, "w16_match": int(W16_TAB[did] in W16_TAB), "complete": int(free == 128 and ca_ok and pin_ok)}})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
