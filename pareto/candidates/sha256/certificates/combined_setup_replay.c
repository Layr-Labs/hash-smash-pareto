/* Unpriced replay wrapper: emitter and byte-buffer postpass in one process. */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include "emitter_original.c"
#include "andnot_core.c"

static uint8_t host_code[NREC][4];

int main(int argc, char **argv) {
    if (argc != 2) return 1;
    if (run() != 0 || info.ninst != NREC) return 2;
    memcpy(host_code, code, sizeof code);
    if (rewrite_in_place(host_code) != NREC - 275) return 3;
    FILE *out = fopen(argv[1], "wb");
    if (!out) return 4;
    if (fwrite(host_code, 4, NREC - 275, out) != NREC - 275) return 5;
    if (fclose(out)) return 6;
    return 0;
}
