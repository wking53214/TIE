# Build Status

## Corpus

Five user-supplied TIE forensic summaries reconciled as one corpus.

## Current implementation classification

- Repository structure: RECONSTRUCTED
- Runtime models: NEW IMPLEMENTATION FROM RECOVERED SPECIFICATION
- Tests: RECONSTRUCTED TESTS FROM RECOVERED INVARIANTS
- JSON schema: RECONSTRUCTED / IMPLEMENTATION BASELINE
- Historical source code: NOT RECOVERED
- Historical exact package contract: NOT RECOVERED (information contract and EvidenceRecord field names recovered as prompt text, see `prompts/README.md`)
- Historical production prompt: candidate v1.0 text RECOVERED FROM CHAT HISTORY (`prompts/recovered/`)
- Historical exact test results: NOT RECOVERED

## Actual execution

Measured 2026-12-09 at commit `2e7a297` (`tests/` and `src/` are unchanged on branch `claude/circuit-validation-benchmark-8nelby` since; later commits touch only `README.md` and `BUILD_STATUS.md`; the both-installed run was repeated at `d8cce3c`: 414 passed), Python 3.13.18, `python -m pytest tests -q`:

- CNS 4.4.0 importable, `jsonschema` not installed: 408 passed, 1 skipped (the schema conformance tests).
- `jsonschema` installed, no CNS: 281 passed, 2 skipped (the CNS connector and intake gate tests).
- Neither installed: 275 passed, 3 skipped.
- Both installed, with `TIE_REQUIRE_CNS=1`: 414 passed, none skipped.
- The CI matrix (3.11, 3.12, 3.13, with and without CNS) runs the same suites; each commit's result is on its Actions page. These counts grow as tests are added, so they are true at that commit only.
- The `cns` extra in `pyproject.toml` pins CNS v5.0.0 (it was v4.5.1 until 2026-12-30, v4.4.0 until 2026-12-23, v4.3.0 until 2026-12-02, and v4.2.0 until 2026-11-29). The runs above used 4.4.0, the pin then.

Static checks at the same commit (pinned ruff 0.16.9 and mypy 2.3.1): ruff 68 findings and mypy 7 findings, all recorded in `tools/lint_baseline.json`; `python tools/lint_baseline.py check ruff` and `check mypy` both report nothing above the baseline (three ruff baseline entries can be tightened: RUF022 and UP045 in `src/tie/cns_connector.py`, RUF100 in `tests/test_schema_conformance.py`). CI fails on any finding above that baseline; it does not fix or hide the existing ones.

These are measurements of this reconstructed implementation. They are not historical TIE test results. An earlier run recorded 9 tests. The historical TIE source code remains NOT RECOVERED.
