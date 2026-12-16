/* Bounded three-pass rewrite of the fixed OS7 4-byte body record stream.
 * op=4 means a & ~b; caller charges NOT at zero under the gate policy.
 * Compile freestanding or native; no heap allocation or recursion.
 */
#include <stdint.h>
#include <string.h>
#include <limits.h>

enum { N = 43541, R = 1024 };
static int32_t ain[N], bin[N], current[R];
static uint32_t use[N], replacement[N];
static uint8_t opcode[N], remove_pc[N];

static uint32_t word(const uint8_t p[4]) {
    return (uint32_t)p[0] | (uint32_t)p[1]<<8 | (uint32_t)p[2]<<16 | (uint32_t)p[3]<<24;
}
static void bytes(uint32_t w, uint8_t p[4]) {
    p[0]=(uint8_t)w; p[1]=(uint8_t)(w>>8); p[2]=(uint8_t)(w>>16); p[3]=(uint8_t)(w>>24);
}
static uint32_t enc(unsigned op, unsigned d, unsigned a, unsigned b) {
    return (op-1u) | (d<<2) | (a<<12) | (b<<22);
}
static void reset_regs(void) {
    for(int i=0;i<R;i++) current[i]=INT32_MIN;
    for(int i=256;i<512;i++) current[i]=-1-i;
}
static int try_arm(int pc, unsigned d, int child, int other,
                   unsigned xreg, uint8_t body[N][4], int *nfound) {
    if(child<0 || child>=pc || opcode[child]!=2 || use[child]!=1) return 0;
    int32_t va=ain[child], vb=bin[child];
    if(other!=va && other!=vb) return 0;
    uint32_t cr=word(body[child]);
    unsigned areg=(cr>>12)&1023u, breg=(cr>>22)&1023u;
    unsigned yreg=other==va ? breg : areg;
    int32_t yver=other==va ? vb : va;
    if(current[yreg]!=yver) return 0;
    if(remove_pc[child] || replacement[pc]) return -1;
    remove_pc[child]=1;
    replacement[pc]=enc(4,d,xreg,yreg);
    ++*nfound;
    return 1;
}
/* The charged postpass is this fixed-array, fixed-trip-count function. */
int rewrite_in_place(uint8_t body[N][4]) {
    reset_regs();
    for(int pc=0;pc<N;pc++) {
        uint32_t w=word(body[pc]);
        unsigned op=(w&3u)+1u, d=(w>>2)&1023u, a=(w>>12)&1023u, b=(w>>22)&1023u;
        if(op>3 || current[a]==INT32_MIN || current[b]==INT32_MIN) return 6;
        opcode[pc]=(uint8_t)op;
        ain[pc]=current[a]; bin[pc]=current[b];
        if(ain[pc]>=0) ++use[ain[pc]];
        if(bin[pc]>=0) ++use[bin[pc]];
        current[d]=pc;
    }
    for(int r=256;r<512;r++) if(current[r]>=0) ++use[current[r]];
    reset_regs();
    int nfound=0;
    for(int pc=0;pc<N;pc++) {
        uint32_t w=word(body[pc]);
        unsigned op=(w&3u)+1u, d=(w>>2)&1023u, a=(w>>12)&1023u, b=(w>>22)&1023u;
        if(op==1) {
            int rc=try_arm(pc,d,current[a],current[b],b,body,&nfound);
            if(rc<0) return 8;
            if(rc==0) {
                rc=try_arm(pc,d,current[b],current[a],a,body,&nfound);
                if(rc<0) return 9;
            }
        }
        current[d]=pc;
    }
    if(nfound!=275) return 10;
    int written=0;
    for(int pc=0;pc<N;pc++) {
        if(remove_pc[pc]) continue;
        bytes(replacement[pc] ? replacement[pc] : word(body[pc]), body[written++]);
    }
    if(written!=N-275) return 14;
    return written;
}

/* Caller passes the emitter's existing 4-byte record buffer in place. */
