# Offline reorg and gate-ledger provenance

This branch carries only what production needs: the gate-ledger engine, judge stage
and cap table, the frozen-result lookup, the inactive switch and its activation
artifact. The research history behind them is excluded. It stays reachable at the
source commits below and is identified here by hash.

## Source commits

| Source | Branch | Commit |
| --- | --- | --- |
| A: offline reorg consolidation and rebind | `bb/offline-reorg-integrate-and-stage-validation-dry-thr_hyqe2q9skf` | `0cdd7b3be085bc36be0428b08f4b1f969ba69e80` |
| B: new-submission gate-ledger scoring | `bb/new-submission-gate-ledger-scoring-thr_pyenhg8bc7` | `7700509f0b7e43f293265e8c2a66cad5b22009d3` |

Both descend from `master` `845d9566` and share history up to `e6565198`. Every file
retained from them is byte-identical to its source version, except the files changed
for integration, which are listed in the merge PR.

## Excluded from this branch

| Material | Identity at both A and B |
| --- | --- |
| `reorg/dry-runs/` (3,380 files of staged requests, responses and admissions) | tree `56bb74d41069b43bb12236b6162fb1f890ceeeca` |
| `reorg/historical-artifacts/` (1,453 files of case dumps) | tree `0fc6b1d42683302f7a0f44118e0ca88ae0872cff` |

There are 166 further files that B added and this branch omits. They fall into four
groups:

- the score-only v1–v5 judge machinery: `judge/prompts/score-only-*.md`,
  `schemas/review-score-only-v*.schema.json`, `scoring-policies/hashsmash-score-only-*`
  except the historical constant registries, and `reorg/inputs/`;
- superseded identities and docs: the gate-ledger v1 schema, prompt and policy, prompt v2,
  `hashsmash-gate-tm-v1`, `pareto/LEGACY_GATE_CONVERSION.md`, `pareto/ONLINE_GATE_ACCOUNTING_V3.md`
  and B's base-envelope `pareto/tests/test_gate_accounting.py` (ported to
  `tests/test_gate_ledger_activation.py`);
- the one-off preparation, runner, pricing and recovery scripts for the paid dry runs
  and offline rebuilds (`prepare_*`, `run_*`, `execute_*`, `recover_*`,
  `reconcile_*`, `aws_bedrock_pricing_*`, `rebuild_historical_evidence.py`,
  `build_valid_floors_frontier.py`, `build_round2_candidates.py`,
  `export_historical_corpus_inventory.py`), with their tests and run reports;
- `reorg/*-registry.json`, and caps v4/v5 that nothing retained reads.

The list and its digest are reproducible from this branch:

```sh
git diff --name-only 845d9566 7700509f -- . ':(exclude)reorg/dry-runs' ':(exclude)reorg/historical-artifacts' \
  | while read f; do git cat-file -e HEAD:"$f" 2>/dev/null || echo "$(git rev-parse 7700509f:"$f") $f"; done \
  | sha256sum   # c644b5853ad29bbf183f8adfb7ab5cbef825b074987e3727657053a1aeedd7e3
```

These 14 files keep their `master` bytes here instead of B's versions:
`judge/{rescore,output,prompts,schema_validation,bedrock_adapter,openai_adapter}.py`,
`scripts/hashsmash_pipeline.py`, `pareto/{benchmark.json,targets.py}`,
`pareto/tests/test_{normalized_scoring,pareto,solver_packet}.py`, `docs/RESCORING.md` and
`.github/workflows/pareto-poseidon.yml`. B's versions of them (`<blob> <path>` lines in
`git diff` order) have digest
`0026e945e1c30a06b6717a048776e22a7724d813f3da5d47501f75e362c9517b`.
`judge/provider_adapter.py` takes only B's `ReviewResult.parsed_review` field.

## What the score-only machinery was for

The score-only v1–v5 contracts (`lane_score_only*` stages in B's `judge/rescore.py`
and `scripts/hashsmash_pipeline.py`, and prompts up to `score-only-v5-gate-caps-v9`)
produced the historical score-only judgments of the paid dry runs. Those runs led to
the offline evidence rebuild, verified tightening ledgers and conservative floors that
the frozen results now carry. Nothing retained here imports or calls that machinery:
not the live gate-ledger path, the frozen-result lookup, the workflows or the tests.
The only retained references are hash-only identities in the never-activated v8
switch file and the per-round constant registries
`hashsmash-score-only-v5-historical-{source-normalizers-v2,target-conversions-v1,target-conversions-v2}`,
which the pinned d23bcbe8 engine primitives and the cap generators read.

## Frozen results

The frozen results are offline engine outputs on verified ledgers or conservative
floors. No provider call or participant execution produced them.

| Item | SHA-256 |
| --- | --- |
| `pareto/frozen-results/sha256.json` (490 entries) | `ad9a69a79c4c27dc15bd22e1ae1482f66826f2fd9e35505ec197227575886608` |
| `pareto/frozen-results/sha3-256.json` (208 entries) | `b9b6f8f18e0a5e7e864856a0c5ab54bb4803cf591b090ecda8a040b1efb30e7f` |
| `pareto/frozen-results/blake3.json` (102 entries) | `ba7dfcc1f5ccf25a56413f93fa6f8823100689bb95b19a02c76f250dff6fd7cf` |
| `pareto/frozen-results/offline-ledger-basis-v1.json` | `c7c287d0bb3fe94c2316a260af657ac3212d080de71333e313f7c802bee6470e` |
| `scripts/conservative_reorg_engine_v2.py` | `fc750fae13590ebc84b748dfef01ea1b04a6f1a9ed3a0837e52cda657a46414d` |
| `scripts/conservative_reorg_engine.py` (d23bcbe8 primitives) | `f52ca9da1f29a9c5c3e973ecd5338063ba1c3d1c97d0087ae24f2c64364be7fb` |
| `scripts/consolidate_offline_reorg.py` (recorded in the basis) | `6e8828a2cabb394ab10f8524206d62bad155f30ec185bddd8ba7f003a69223d3` |
| consolidated `final-results-v1.json` (organizer storage) | `fab2c78fef5259d43d0e0d280d2a36eea8a92f68e877e2b7ea7cf1bceaab1818` |
| consolidated `relabel-proof-v1.json` (organizer storage) | `05f30b41fcc31c52ca67429b3b9c6eb90a0060df90aa3f2ab85cee50fc9e7f68` |
| release snapshot `releases.json` (organizer storage) | `f31a7064377837b8c35667ccf296994e36cee3674ca8a417872d3d46296d9140` |

The record ZIPs and per-release manifests are fetched at lookup time from the private
`Layr-Labs/hash-smash-reorg-records` releases and are not committed:

| Release | ID | Manifest SHA-256 |
| --- | ---: | --- |
| `reorg-records-sha256-v1` | 463680287 | `ae87682265e071912f3c9acd347376d59045d1694036000b33ca0b3360c95ea8` |
| `reorg-records-sha3-256-v1` | 463680307 | `263d3748ec3ea244c609e31099676ea51f0709da7c1ecb7e903240ecc4eccf10` |
| `reorg-records-blake3-v1` | 463680333 | `08dc4830653a2c415a00e4bc63a5d179b2d5b78b2ae3d46d2585ad8ca90d3a85` |

## Accounting judge qualification

The 39-case dry run `gate-ledger-verify-dryrun-39-sol32768-r5` used prompt
`gate-ledger-verify-v3` (SHA-256 `b180302350cdc44fff641f29e664b44edf211d0fabd4f289a859e54f3ccb76ac`)
from B. Its manifest SHA-256 is
`1fe2db97939a4d853c6f107c555df409b9e92690ddb3b7c952c348ac92d12020` and its execution
reconciliation SHA-256 is
`dfa433250ed448d4003144465f05edb289c1cd18cd878f542210edc3138ff95a`. Replaying its
saved responses through this branch's validator and host cross-check gives the same
39 verdicts (7 accept, 32 reject); the cross-check converts none of them. This branch also reproduces all 39 request bodies byte for byte. The
staging and runner scripts are excluded with the other dry-run tooling.
