"""Read-only public check binding the exhibited C99 source to its digest.

The full integrated C KAT is documented in proof.md as participant-run
evidence. This organizer experiment intentionally requires no C compiler.
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


proof = (Path(__file__).resolve().parents[1] / "proof.md").read_text("utf-8")
source = proof.split("## Exact exhibited C99 source", 1)[1].split("```c\n", 1)[1].split("\n```", 1)[0]
expected_sha256 = "2b1bd305fc9c3951660f97ce39e963a536cdd357fa66c49cb7c4e79128e3d291"
assert hashlib.sha256(source.encode("utf-8")).hexdigest() == expected_sha256
assert "r41_b31_routeB_twophase_v5_attack" in source

trials = json.load(sys.stdin).get("trials", [])
json.dump(
    {
        "schema_version": 1,
        "trials": [
            {
                "trial": int(t["trial"]),
                "message_a_hex": None,
                "message_b_hex": None,
                "observations": {
                    "v5_exhibited_source_sha256_ok": 1,
                    "v5_public_compiler_free_check": 1,
                },
            }
            for t in trials
        ],
    },
    sys.stdout,
    separators=(",", ":"),
)
sys.stdout.write("\n")
