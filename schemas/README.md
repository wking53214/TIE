# Schemas

The exact historical TIE_PACKAGE and EvidenceRecord schemas were not recoverable from the five summaries.

Runtime dataclasses in `src/tie/models/core.py` constitute the reconstructed implementation baseline. They are not represented as exact historical schema recovery.

This folder holds that baseline as a JSON schema, `tie_package.reconstructed.schema.json`. `tests/test_schema_conformance.py` checks that packages TIE builds validate against it and that it rejects a broken package; those tests skip when `jsonschema` is not installed.
