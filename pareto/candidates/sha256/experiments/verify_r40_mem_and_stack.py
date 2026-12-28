import json

M = 61440; CORE_B = 16; CHUNKS = 15; CHUNK_CORES = 4096
PAY_BYTES = 4 * (M // 8) * 32          # g_pay0..3[7680] blk8_u32_t = 983,040 B
BUF_BYTES = (CHUNK_CORES + 2560) * 4   # g_buf[6656] = 26,624 B (aliased sort+merge!)
DRAW_K_BYTES = 2560 * 4                # g_draw_k[2560] = 10,240 B
DRAW_BI_BYTES = 4096 * 2               # g_draw_bi[4096] u16 = 8,192 B
SUB_BYTES = 128 * (4 + 2)              # g_sub_k[128] + g_sub_bi[128] = 768 B
UNION_BYTES = 1024 + 512               # g_r11_r10_union + g_s3_union = 1,536 B
AUX_OBJ_BYTES = 928 + 1432             # ext/f6/out arrays (928 B) + structs/scalars (1,432 B)
ALIGN_PAD_BYTES = 140                  # 32B alignment padding inside .bss
BSS_MODEL = PAY_BYTES + BUF_BYTES + DRAW_K_BYTES + DRAW_BI_BYTES + SUB_BYTES + UNION_BYTES + AUX_OBJ_BYTES + ALIGN_PAD_BYTES
BSS_MEASURED = 1032900
DATA_MEASURED = 4
RODATA_MEASURED = 352 + 288
# Deepest static/bounded call chain from gcc -Os -ffreestanding -fstack-usage:
# attack(16)+phase2(32)+sw(464)+batch(272)+ch(192)+verify_pair(144)+chk2(240)+recon(16)+p1(1064)+hi20(432)+on_f13(320)+close(704)+confirm(608)+c40(152)
DEEPEST_STACK = 16 + 32 + 464 + 272 + 192 + 144 + 240 + 16 + 1064 + 432 + 320 + 704 + 608 + 152
PEAK_RAM = DATA_MEASURED + BSS_MEASURED + RODATA_MEASURED + DEEPEST_STACK
LIMIT_2P20 = 1 << 20
obs = {
    "core_bytes_each": CORE_B,
    "m_cores": M,
    "pay_bytes": PAY_BYTES,
    "buf_and_draw_bytes": BUF_BYTES + DRAW_K_BYTES + DRAW_BI_BYTES + SUB_BYTES,
    "bss_model_bytes": BSS_MODEL,
    "bss_exact_match": int(BSS_MODEL == BSS_MEASURED),
    "bss_measured_bytes": BSS_MEASURED,
    "data_bytes": DATA_MEASURED,
    "rodata_bytes": RODATA_MEASURED,
    "deepest_stack_bytes": DEEPEST_STACK,
    "peak_ram_bytes": PEAK_RAM,
    "headroom_bytes": LIMIT_2P20 - PEAK_RAM,
    "fits_mem20": int(PEAK_RAM <= LIMIT_2P20),
    "advice_bytes": 0,
}
import sys as _sys
_req = json.loads(_sys.stdin.read() or "{}")
_trs = _req.get("trials") or [{"trial": 0}]
_out = [{"trial": int(_t.get("trial", _i)), "message_a_hex": None, "message_b_hex": None, "observations": obs} for _i, _t in enumerate(_trs)]
_sys.stdout.write(json.dumps({"schema_version": 1, "trials": _out}, separators=(",", ":")) + "\n")
