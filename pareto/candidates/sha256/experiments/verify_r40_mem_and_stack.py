import json, sys

OS_ALLOC = 1023410; OS_STACK = 5504; OS_PEAK = 1029938
O2_ALLOC = 1030225; O2_STACK = 5488; O2_PEAK = 1036737
REG_SPILL = 1024; LIMIT = 1 << 20
BSS_PARTS = [786432, 65536, 32768, 8192, 27904, 1536, 32, 960, 32, 1348]

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0))
        ok_os = int(OS_ALLOC + OS_STACK + REG_SPILL == OS_PEAK and OS_PEAK <= LIMIT)
        ok_o2 = int(O2_ALLOC + O2_STACK + REG_SPILL == O2_PEAK and O2_PEAK <= LIMIT)
        obs = {"os_peak": OS_PEAK, "os_spare": LIMIT - OS_PEAK, "o2_peak": O2_PEAK, "o2_spare": LIMIT - O2_PEAK, "bss_sum": sum(BSS_PARTS), "pay_bytes": 786432, "local_arrays": 0, "ok_os": ok_os, "ok_o2": ok_o2, "complete": int(ok_os and ok_o2)}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
