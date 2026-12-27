"""Compile and replay the exact exhibited R41 v5 C99 KAT on a small census."""
from __future__ import annotations
import os
import json
import hashlib
import shutil
import textwrap
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
proof = (ROOT / "proof.md").read_text("utf-8")
def exhibit(heading: str, fence: str = "c") -> str:
    tail = proof.split(heading, 1)[1]
    return tail.split(f"```{fence}\n", 1)[1].split("\n```", 1)[0]
source = exhibit("## Exact exhibited C99 source")
harness = textwrap.dedent(proof.split("## V5 integrated KAT harness",1)[1].split("## Machine-readable",1)[0]).strip() + "\n"
expected_sha256 = "2b1bd305fc9c3951660f97ce39e963a536cdd357fa66c49cb7c4e79128e3d291"
assert hashlib.sha256(source.encode("utf-8")).hexdigest() == expected_sha256
if shutil.which("gcc"):
  with tempfile.TemporaryDirectory(prefix="r41v5kat-") as td:
    exe = Path(td) / "kat"
    out = Path(td) / "census.json"
    (Path(td) / "r41_b31_routeB_twophase_v5.c").write_text(source, "utf-8")
    src = Path(td) / "kat_and_h8_r41_v5.c"
    src.write_text(harness, "utf-8")
    subprocess.run(["gcc", "-O3", "-std=gnu99", "-Wall", "-Wextra", "-Wno-misleading-indentation", "-Werror", "-fopenmp", f"-I{td}", str(src), "-o", str(exe), "-lm"], check=True, timeout=40)
    env = dict(os.environ, OMP_NUM_THREADS="2")
    p = subprocess.run([str(exe), str(out), "65536", "2"], check=True, text=True, capture_output=True, timeout=30, env=env)
    assert "LIVE_V5_KAT_AND_H8_PASS" in p.stdout
    assert "fips41_diff=0" in p.stdout and "hoist_err=0" in p.stdout
trials = json.load(sys.stdin).get("trials", [])
json.dump({"schema_version":1,"trials":[{"trial":int(t["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":{"v5_exhibited_source_sha256_ok":1,"v5_integrated_kat_executed":1 if shutil.which("gcc") else 0}} for t in trials]},sys.stdout,separators=(",",":"))
sys.stdout.write("\n")
