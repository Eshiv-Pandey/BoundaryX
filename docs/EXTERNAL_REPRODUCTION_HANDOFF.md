# External reproduction handoff

**Purpose:** give an outside researcher a reproducible path to independently check the source-checkout evidence and the held-out v3 exploratory deterministic-reference run.

**Status:** prepared; no outside researcher has run it yet. A hash-manifested source overlay is available at `results/development/external-repro-source-overlay-001.zip`, based on commit `8ce2cd11f81e9fdd633b47112c9379fbf914f5a1`. Do not describe this handoff as an external reproduction.

**Source availability:** the current workspace contains uncommitted changes. The base commit alone is not the source snapshot used for the v3 review runner and run. Share the overlay archive with an outside researcher and have them verify its manifest, check out the exact base commit, apply the tracked patch, and extract the `files/` overlay. Do not ask a reproducer to run the old base commit alone and compare it to newer local results.

## Before starting

The researcher needs access to the private BoundaryX repository and the exact source snapshot containing `scripts/run_heldout_protocol_v1.mjs`, `benchmarks/heldout/v3/`, and the documented runner fixes. Record the source commit and any supplied patch/snapshot hash before execution; do not rely on a moving branch name. Run in a clean checkout on a separately managed machine. Keep every output path fresh.

Record OS/version, Python and Node versions, commit/source-snapshot SHA-256, commands, stdout/stderr, exit codes, and all result manifests. Do not expose credentials or unrelated machine configuration. This procedure makes no LLM calls.

## Prepare the checkout

Follow the pinned dependency installation and build commands in [REPRODUCIBILITY.md](REPRODUCIBILITY.md), including building both bridges. For the held-out run, use the just-built mgcrea bundle before running `restore_pinned_builds.py`; the held-out runner captures the generated bundle hash in its source receipt. Keep pinned-build restoration for the historical reproduction below.

## Reproduce the held-out deterministic-reference run

Only after verifying that the frozen v3 task hash is `1f1f860386848e73256af362588b4bfca4d6d2a6b2769c286931554515f0ce6d`, use a new allocation:

```powershell
node scripts/run_heldout_protocol_v1.mjs --ai-gold-exploratory --output results/development/external-heldout-v3-ai-exploratory-001
python -B scripts/boundaryx.py manifest results/development/external-heldout-v3-ai-exploratory-001
```

The reference run records an outcome for each of 20 tasks across four route labels (80 cells). The existing local run reports 80 pass, zero failures and zero execution errors. A reproducer must report their observed result, including mismatches and errors, rather than assume this output. The typed and raw mgcrea labels share one bridge implementation.

## Reproduce the existing project evidence

After preserving the independent held-out allocation, restore the pinned mgcrea build using [REPRODUCIBILITY.md](REPRODUCIBILITY.md) and run in the clean checkout:

```powershell
python -B scripts/boundaryx.py check-history --output results/development/external-history-001
python -B scripts/boundaryx.py reproduce --output results/development/external-reproduction-001 --protocols
python -B scripts/boundaryx.py verify-independent --diagnostics results/development/external-reproduction-001/pipeline/fresh-diagnostics --protocol results/development/external-reproduction-001/pipeline/fresh-protocol --artifacts results/development/external-reproduction-001/pipeline/fresh-artifacts --output results/development/external-independent-verification-001.json
```

On a non-Windows host, use its native `python3`/`npm` command names where required by the environment. The test output must preserve failures and platform-specific outcomes; do not edit vendor tests to make the run green.

## Return package and claim limits

The outside researcher should return the allocation and result bundles, manifests, full command/output receipts, source snapshot identifier, and a short note describing deviations. Compare results only after preserving the independent run as received. Do not use held-out results to alter the implementation or task/gold definitions and then report the same bank as untouched.

This handoff checks reproducibility of finite deterministic evidence. It does not create human-approved gold, live-LLM results, production validation, or general scientific replication. Human review of the current v3 gold remains waived for internal work and is not converted by an external run.
