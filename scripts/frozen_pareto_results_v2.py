#!/usr/bin/env python3
"""Frozen Pareto reorg lookup under the gate-ledger evaluator switch.

This reuses every v1 validator and the private-records fetch unchanged
(scripts/frozen_pareto_results.py stays byte-for-byte). Only the policy envelope
and the frozen-entry policy binding come from
pareto/reorg-policies/hashsmash-gate-ledger-v1-retained-v1.json.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys
import tempfile
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from pareto.gate_ledger import FAMILIES, active_evaluation_policies, switch_policy  # noqa: E402
from scripts import frozen_pareto_results as v1  # noqa: E402
from verifier.io import atomic_write_json  # noqa: E402

FrozenResultError = v1.FrozenResultError
RESULTS_ROOT = v1.RESULTS_ROOT
TOKEN_ENV = v1.TOKEN_ENV
DEFAULT_API_BASE = v1.DEFAULT_API_BASE


def classify_evaluation(raw: str | None = None, *, family: str) -> bool:
    value = v1.load_evaluation(raw)
    if "retained_result" not in value:
        return False
    if value["fields"] != {"scores": True, "validity": False}:
        v1._fail("$.fields", "a retained result requires scores=true and validity=false")
    if value.get("policies") != active_evaluation_policies(family):
        v1._fail("$.policies", "does not match the gate-ledger evaluator switch for this family")
    v1.validate_descriptor(value["retained_result"])
    return True


def validate_policy_binding(entry: dict[str, Any]) -> None:
    frozen = switch_policy().get("frozen_result_scoring")
    if not isinstance(frozen, dict):
        raise FrozenResultError("evaluator switch omits the frozen-result binding")
    expected = {
        "scoring_policy_id": frozen["scoring_policy"]["id"],
        "scoring_policy_sha256": frozen["scoring_policy"]["sha256"],
        "prompt_id": frozen["prompt"]["id"],
        "prompt_sha256": frozen["prompt"]["sha256"],
    }
    if entry["policy"] != expected:
        raise FrozenResultError("frozen entry does not match the pinned prompt and scoring policy")


def execute_lookup(family: str, results_path: Path, record_destination: Path, *,
                   token: str, api_base: str = DEFAULT_API_BASE) -> dict[str, Any]:
    raw = os.environ.get("YUKON_EVALUATION")
    if not classify_evaluation(raw, family=family):
        raise FrozenResultError("retained lookup requires a descriptor-bearing evaluation")
    descriptor = v1.validate_descriptor(v1.load_evaluation(raw)["retained_result"])
    results = v1.load_results(results_path, expected_track=family)
    entry = v1.select_entry(results, descriptor)
    validate_policy_binding(entry)
    record = v1.fetch_record(results, entry, token=token, api_base=api_base)
    if record_destination.exists():
        raise FrozenResultError("record destination already exists")
    record_destination.mkdir(parents=True)
    with tempfile.NamedTemporaryFile(dir=record_destination, delete=False) as temporary:
        temporary.write(record)
        temporary.flush()
        os.fsync(temporary.fileno())
        temporary_path = Path(temporary.name)
    shutil.move(temporary_path, record_destination / entry["record_asset"]["name"])
    result = v1.score_result(entry, descriptor)
    atomic_write_json(ROOT / f"pareto/.yukon/scores/{family}.json", result)
    return result


def main(argv: list[str] | None = None) -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    classify = sub.add_parser("classify")
    classify.add_argument("--family", required=True)
    classify.add_argument("--github-output", type=Path)
    lookup = sub.add_parser("lookup")
    lookup.add_argument("--family", required=True)
    lookup.add_argument("--results", type=Path)
    lookup.add_argument("--record-destination", type=Path, required=True)
    lookup.add_argument("--api-base-url", default=DEFAULT_API_BASE)
    args = parser.parse_args(argv)
    try:
        if args.command == "classify":
            retained = classify_evaluation(family=args.family)
            gated = not retained and args.family in FAMILIES and \
                v1.load_evaluation().get("policies") == active_evaluation_policies(args.family)
            # gate_ledger=true selects the accounting job; otherwise it is skipped entirely.
            line = (f"retained={'true' if retained else 'false'}\n"
                    f"gate_ledger={'true' if gated else 'false'}\n")
            if args.github_output:
                with args.github_output.open("a", encoding="utf-8") as output:
                    output.write(line)
            else:
                print(line, end="")
            return 0
        token = os.environ.get(TOKEN_ENV)
        if not token:
            raise FrozenResultError(f"{TOKEN_ENV} is required")
        execute_lookup(args.family, args.results or RESULTS_ROOT / f"{args.family}.json",
                       args.record_destination, token=token, api_base=args.api_base_url)
        return 0
    except (FrozenResultError, OSError, ValueError) as exc:
        print(f"Frozen Pareto result failure: {exc}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())
