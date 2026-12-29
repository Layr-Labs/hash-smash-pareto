import hashlib, json, struct, sys

M = 65536; CORE_B = 14; CHUNKS = 16; CHUNK_CORES = 4096
TEXT_B = 80393; DATA_B = 4; BSS_B = 931492
RODATA_B = 724; CST16_B = 304; NOTE_PROP_B = 32; EH_FRAME_B = 0
PAY_B = 894976; CHCNT_B = 32; BUF_B = 21504; DRAW_K_B = 5120; DRAW_BI_B = 4096; SUB_B = 1536
UNION_B = 1536; AUX_ARR_B = 960; COIN_B = 32; SCALAR_B = 1560; PAD_B = 140
ALLOC_SUM = TEXT_B + DATA_B + BSS_B + RODATA_B + CST16_B + NOTE_PROP_B + EH_FRAME_B
DEEPEST_STACK = 4640; REG_SPILL = 1024
PEAK_RAM = ALLOC_SUM + DEEPEST_STACK + REG_SPILL; LIMIT = 1 << 20

def main():
    trs = json.loads(sys.stdin.read()).get("trials", [])
    bss_model = PAY_B + CHCNT_B + BUF_B + DRAW_K_B + DRAW_BI_B + SUB_B + UNION_B + AUX_ARR_B + COIN_B + SCALAR_B + PAD_B
    out = []
    for tr in trs:
        ti = int(tr.get("trial", 0)); sb = bytes.fromhex(str(tr["seed"]))
        h = hashlib.sha256(sb + b"MEM-IDX" + struct.pack(">Q", ti)).digest()
        cidx = struct.unpack_from("<I", h, 0)[0] % M
        ch = cidx >> 12; ci = cidx & 4095; w = cidx >> 3; lane = cidx & 7
        oob = int(w >= (M // 8) or ch >= CHUNKS or ci >= CHUNK_CORES or lane >= 8)
        if ti == 0:
            obs = {"m_cores": M, "text_bytes": TEXT_B, "bss_bytes": BSS_B, "bss_match": int(bss_model == BSS_B),
                    "eh_frame_bytes": EH_FRAME_B, "alloc_sum": ALLOC_SUM, "stack_bytes": DEEPEST_STACK,
                    "peak_ram_bytes": PEAK_RAM, "headroom_bytes": LIMIT - PEAK_RAM,
                    "o2_alloc_sum": 1022525, "o2_peak_ram": 1028189, "o2_headroom": 20387,
                    "fits_mem20": int(PEAK_RAM <= LIMIT and 1028189 <= LIMIT), "local_arr_hits": 0, "oob": oob, "complete": 1}
        else:
            obs = {"core_idx": cidx, "chunk_id": ch, "w256_idx": w, "lane": lane, "oob": oob, "fits_mem20": int(PEAK_RAM <= LIMIT), "complete": 1}
        out.append({"trial": ti, "message_a_hex": None, "message_b_hex": None, "observations": obs})
    sys.stdout.write(json.dumps({"schema_version": 1, "trials": out}, separators=(",", ":")) + "\n")

if __name__ == "__main__": main()
